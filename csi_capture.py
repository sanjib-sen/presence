"""Capture every UDP packet the ESP32 sends for N seconds, then analyse it.

    uv run --with numpy csi_capture.py --seconds 60 --out esp32/capture1
    uv run --with numpy csi_capture.py --analyse esp32/capture1.bin   # re-run the analysis only

Writes <out>.bin (every packet, with arrival time) and prints a report.
Packet layouts are from the RuView firmware source (csi_collector.c, edge_processing.h,
rv_feature_state.h) and scripts/seed_csi_bridge.py.
"""

import argparse
import collections
import socket
import struct
import time

import numpy as np

RAW, VITALS, FEATURES, FSTATE, SYNC, MESH = 0xC5110001, 0xC5110002, 0xC5110003, 0xC5110006, 0xC511A110, 0xC5118100
NAMES = {RAW: "raw CSI frame", VITALS: "vitals (1/s summary)", FEATURES: "8-number feature vector",
         FSTATE: "feature state", SYNC: "sync", MESH: "mesh"}
VITALS_FMT = "<IBBHIbBxxffII"
FSTATE_FMT = "<IBBHQ9fHHI"


def capture(port: int, seconds: float, path: str) -> None:
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 1 << 20)
    sock.bind(("0.0.0.0", port))
    sock.settimeout(0.5)
    end = time.time() + seconds
    n = 0
    with open(path, "wb") as f:
        while time.time() < end:
            try:
                data, _ = sock.recvfrom(4096)
            except socket.timeout:
                continue
            f.write(struct.pack("<dH", time.time(), len(data)) + data)
            n += 1
    print(f"captured {n} packets to {path}")


def load(path: str):
    buf = open(path, "rb").read()
    i, out = 0, []
    while i + 10 <= len(buf):
        t, ln = struct.unpack_from("<dH", buf, i)
        out.append((t, buf[i + 10:i + 10 + ln]))
        i += 10 + ln
    return out


def analyse(path: str, bin_s: float, node: int | None = None) -> None:
    pk = load(path)
    if not pk:
        print("no packets")
        return
    if node is None:
        nodes = sorted({d[4] for _, d in pk if len(d) >= 20 and struct.unpack_from("<I", d)[0] == RAW})
        if len(nodes) > 1:                      # several boards on one port: report each on the same time axis
            for n in nodes:
                analyse(path, bin_s, n)
            return
    else:
        pk = [(t, d) for t, d in pk if len(d) > 4 and d[4] == node]
        print(f"\n################ node {node} ################")
    t0, t1 = pk[0][0], pk[-1][0]
    dur = max(t1 - t0, 1e-9)
    print(f"\n=== {path}: {len(pk)} packets over {dur:.1f} s, start {time.strftime('%H:%M:%S', time.localtime(t0))} ===")

    kinds = collections.Counter()
    for _, d in pk:
        kinds[(struct.unpack_from("<I", d)[0] if len(d) >= 4 else 0, len(d))] += 1
    print("\nPacket types:")
    for (m, ln), c in kinds.most_common():
        print(f"  {NAMES.get(m, hex(m)):26} {ln:4} bytes  {c:5} packets  {c / dur:5.1f}/s")

    # ---- raw CSI frames
    ts, seqs, rssi, noise, amps = [], [], [], [], []
    for t, d in pk:
        if len(d) >= 20 and struct.unpack_from("<I", d)[0] == RAW:
            n_sub = struct.unpack_from("<H", d, 6)[0]
            iq = np.frombuffer(d, dtype=np.int8, offset=20, count=min(len(d) - 20, 2 * n_sub)).astype(np.float32)
            if len(iq) < 2 * n_sub:
                continue
            ts.append(t - t0)
            seqs.append(struct.unpack_from("<I", d, 12)[0])
            rssi.append(struct.unpack_from("<b", d, 16)[0])
            noise.append(struct.unpack_from("<b", d, 17)[0])
            amps.append(np.hypot(iq[0::2], iq[1::2]))
    if amps:
        ts, seqs, rssi, noise = map(np.array, (ts, seqs, rssi, noise))
        sizes = collections.Counter(len(x) for x in amps)
        main = sizes.most_common(1)[0][0]         # frames come in more than one width; analyse the commonest
        keep = np.array([len(x) == main for x in amps])
        print("\nFrame widths (subcarriers: frames): " + ", ".join(f"{k}: {v}" for k, v in sizes.most_common())
              + f". Amplitude analysis uses the {main}-subcarrier frames.")
        all_seqs, seqs = seqs, seqs[keep]
        A = np.vstack([x for x in amps if len(x) == main])   # frames x subcarriers
        ts, rssi, noise = ts[keep], rssi[keep], noise[keep]
        # Frames arrive from several transmitters. Keep those within 4 dB of the commonest signal
        # strength, which isolates the strongest steady source (the router).
        mode = collections.Counter(rssi.tolist()).most_common(1)[0][0]
        near = np.abs(rssi - mode) <= 4
        print(f"Signal strength of analysed frames: commonest {mode} dBm; {int(near.sum())} of {len(rssi)} frames "
              f"within 4 dB of it are kept, the rest (other transmitters) are dropped.")
        A, ts, rssi, noise, seqs = A[near], ts[near], rssi[near], noise[near], seqs[near]
        freq = struct.unpack_from("<I", next(d for _, d in pk if struct.unpack_from("<I", d)[0] == RAW), 8)[0]
        gaps = np.diff(all_seqs)
        lost = int(np.clip(gaps - 1, 0, None).sum())
        span = int(all_seqs[-1] - all_seqs[0] + 1)
        print(f"Raw CSI: {len(all_seqs)} frames in total ({len(all_seqs) / dur:.1f}/s); {len(ts)} analysed, "
              f"{A.shape[1]} subcarriers, {freq} MHz")
        print(f"  sequence numbers {all_seqs[0]}..{all_seqs[-1]}: {lost} of {span} not received by the Mac "
              f"({100 * lost / max(span, 1):.0f}%)")
        dt = np.diff(ts)
        print(f"  gap between frames: median {1000 * np.median(dt):.0f} ms, 95th pct {1000 * np.percentile(dt, 95):.0f} ms, "
              f"max {1000 * dt.max():.0f} ms")
        print(f"  RSSI: mean {rssi.mean():.1f} dBm, min {rssi.min()}, max {rssi.max()}, std {rssi.std():.2f}")
        print(f"  noise floor: mean {noise.mean():.1f} dBm, min {noise.min()}, max {noise.max()}")
        mean_amp = A.mean(axis=0)
        active = mean_amp > 0.2 * np.median(mean_amp[mean_amp > 0]) if (mean_amp > 0).any() else mean_amp > 0
        print(f"  subcarriers carrying signal: {int(active.sum())} of {A.shape[1]}; "
              f"mean amplitude {mean_amp[active].mean():.1f} (range {mean_amp[active].min():.1f}..{mean_amp[active].max():.1f}, int8 units)")
        # normalise each frame by its own mean so automatic gain changes do not look like motion
        An = A[:, active] / np.maximum(A[:, active].mean(axis=1, keepdims=True), 1e-6)
        print(f"\n  Per-{bin_s:g}s window (variation = std over time of gain-normalised amplitude, averaged over subcarriers):")
        print("    t(s)   frames  rssi   amp_mean  variation  variation_raw")
        rows = []
        for a in np.arange(0, dur, bin_s):
            m = (ts >= a) & (ts < a + bin_s)
            if m.sum() < 5:
                continue
            v = float(An[m].std(axis=0).mean())
            vr = float((A[m][:, active].std(axis=0) / np.maximum(A[m][:, active].mean(axis=0), 1e-6)).mean())
            rows.append((a, v))
            print(f"    {a:4.0f}-{a + bin_s:<4.0f} {int(m.sum()):5}  {rssi[m].mean():6.1f}  {A[m][:, active].mean():7.2f}  {v:8.4f}  {vr:8.4f}")
        vs = np.array([v for _, v in rows])
        if len(vs):
            print(f"  variation across windows: min {vs.min():.4f}, median {np.median(vs):.4f}, max {vs.max():.4f}, "
                  f"max/min {vs.max() / max(vs.min(), 1e-9):.1f}x")

    # ---- firmware's own summaries
    v = [(t - t0,) + struct.unpack_from(VITALS_FMT, d) for t, d in pk
         if len(d) >= struct.calcsize(VITALS_FMT) and struct.unpack_from("<I", d)[0] == VITALS]
    if v:
        score = np.array([x[9] for x in v]); motion = np.array([x[8] for x in v])
        flags = np.array([x[3] for x in v]); persons = np.array([x[7] for x in v])
        print(f"\nFirmware vitals packets: {len(v)}")
        print(f"  presence score: median {np.median(score):.2f}, mean {score.mean():.2f}, min {score.min():.2f}, max {score.max():.2f}")
        print(f"  identical to motion energy in {int((score == motion).sum())} of {len(v)} packets")
        print(f"  flagged present {100 * (flags & 1).mean():.0f}%, motion flag {100 * ((flags >> 2) & 1).mean():.0f}%, "
              f"fall flag {100 * ((flags >> 1) & 1).mean():.0f}%, person count values {sorted(set(persons.tolist()))}")
        print(f"  breathing {np.median([x[4] / 100 for x in v]):.1f} bpm (median), heart {np.median([x[5] / 10000 for x in v]):.1f} bpm (median)")
        print(f"\n  Per-{bin_s:g}s window: firmware presence score")
        tv = np.array([x[0] for x in v])
        for a in np.arange(0, dur, bin_s):
            m = (tv >= a) & (tv < a + bin_s)
            if m.any():
                print(f"    {a:4.0f}-{a + bin_s:<4.0f} median {np.median(score[m]):6.2f}  max {score[m].max():6.2f}  present {100 * (flags[m] & 1).mean():3.0f}%")

    fs = [struct.unpack_from(FSTATE_FMT, d) for _, d in pk
          if len(d) >= struct.calcsize(FSTATE_FMT) and struct.unpack_from("<I", d)[0] == FSTATE]
    if fs:
        names = ["motion_score", "presence_score", "respiration_bpm", "respiration_conf", "heartbeat_bpm",
                 "heartbeat_conf", "anomaly_score", "env_shift_score", "node_coherence"]
        print(f"\nFirmware feature-state packets: {len(fs)} (scores are 0..1)")
        for i, nme in enumerate(names):
            col = np.array([x[5 + i] for x in fs])
            print(f"  {nme:17} median {np.median(col):7.3f}  min {col.min():7.3f}  max {col.max():7.3f}")
        q = collections.Counter(x[14] for x in fs)
        bits = ["presence_valid", "respiration_valid", "heartbeat_valid", "anomaly", "env_shift", "degraded", "calibrating", "recommend_recal"]
        for val, c in q.most_common(4):
            print(f"  quality flags {val:#06x} x{c}: " + (", ".join(b for k, b in enumerate(bits) if val >> k & 1) or "none"))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=5006)
    ap.add_argument("--seconds", type=float, default=60)
    ap.add_argument("--out", default="esp32/capture")
    ap.add_argument("--bin", type=float, default=5, help="analysis window in seconds")
    ap.add_argument("--analyse", help="analyse an existing .bin instead of capturing")
    a = ap.parse_args()
    path = a.analyse or a.out + ".bin"
    if not a.analyse:
        capture(a.port, a.seconds, path)
    analyse(path, a.bin)
