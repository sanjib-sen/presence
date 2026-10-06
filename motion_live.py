"""Live motion readout from ESP32-S3 boards running RuView CSI firmware.

Each board sends raw WiFi signal frames to this Mac. This script measures how much the
router's signal shape changes from one frame to the next. A still room gives about 0.045;
a person moving gives about 0.15 to 0.35 (measured on 2026-10-06, see docs/05).

    uv run --with numpy motion_live.py                  # live readout, Ctrl-C to stop
    uv run --with numpy motion_live.py --seconds 90     # stop after 90 s
    uv run --with numpy motion_live.py --csv run.csv    # also log one row per board per second

It detects movement. A person sitting still reads the same as an empty room.
"""

import argparse
import collections
import csv
import socket
import struct
import time

import numpy as np

RAW_MAGIC = 0xC5110001
FRAME_BYTES = 276            # 20-byte header + 128 subcarriers x (I, Q) int8
WINDOW_S = 3.0               # the measure is the median over this many seconds
RSSI_BAND_DB = 4             # keep frames within this of the commonest signal strength (the router)


def change_score(frames):
    """Median frame-to-frame change of the router's gain-normalised amplitude profile, or None."""
    if len(frames) < 12:
        return None, 0
    rssi = np.array([f[1] for f in frames])
    mode = collections.Counter(rssi.tolist()).most_common(1)[0][0]
    keep = np.abs(rssi - mode) <= RSSI_BAND_DB
    amp = np.vstack([f[2] for f in frames])[keep]
    if len(amp) < 8:
        return None, int(mode)
    mean = amp.mean(axis=0)
    live = mean > 0.2 * np.median(mean[mean > 0])      # ignore unused subcarriers
    norm = amp[:, live] / np.maximum(amp[:, live].mean(axis=1, keepdims=True), 1e-6)
    return float(np.median(np.abs(np.diff(norm, axis=0)).mean(axis=1))), int(mode)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=5006)
    ap.add_argument("--seconds", type=float, default=0, help="stop after this long (0 = until Ctrl-C)")
    ap.add_argument("--on", type=float, default=0.10, help="score above this switches to ACTIVE")
    ap.add_argument("--off", type=float, default=0.07, help="score below this switches back to quiet")
    ap.add_argument("--csv", help="write one row per board per second to this file")
    args = ap.parse_args()

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 1 << 20)
    sock.bind(("0.0.0.0", args.port))
    sock.settimeout(0.2)
    out = csv.writer(open(args.csv, "w", newline="")) if args.csv else None
    if out:
        out.writerow(["time", "elapsed_s", "node", "score", "state", "frames", "router_rssi"])

    frames = collections.defaultdict(collections.deque)   # node -> (arrival time, rssi, amplitudes)
    active = collections.defaultdict(bool)
    start = next_tick = time.time()
    print(f"Listening on UDP {args.port}. quiet < {args.off} < (hold) < {args.on} < ACTIVE. Ctrl-C to stop.")
    try:
        while not args.seconds or time.time() - start < args.seconds:
            try:
                data, _ = sock.recvfrom(4096)
                now = time.time()
                if len(data) == FRAME_BYTES and struct.unpack_from("<I", data)[0] == RAW_MAGIC:
                    iq = np.frombuffer(data, dtype=np.int8, offset=20).astype(np.float32)
                    frames[data[4]].append((now, struct.unpack_from("<b", data, 16)[0], np.hypot(iq[0::2], iq[1::2])))
            except socket.timeout:
                now = time.time()
            if now < next_tick:
                continue
            next_tick += 1.0
            parts = []
            for node in sorted(frames):
                q = frames[node]
                while q and q[0][0] < now - WINDOW_S:
                    q.popleft()
                score, rssi = change_score(q)
                if score is None:
                    parts.append(f"node{node} --        no data")
                    continue
                if score > args.on:
                    active[node] = True
                elif score < args.off:
                    active[node] = False
                state = "ACTIVE" if active[node] else "quiet "
                bar = "#" * min(20, int(score * 60))
                parts.append(f"node{node} {state} {score:.3f} {bar:<20} {rssi:4d}dBm")
                if out:
                    out.writerow([time.strftime("%H:%M:%S", time.localtime(now)), round(now - start, 1), node,
                                  round(score, 4), state.strip(), len(q), rssi])
            if parts:
                print(f"{time.strftime('%H:%M:%S', time.localtime(now))} +{now - start:4.0f}s  " + "   ".join(parts), flush=True)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
