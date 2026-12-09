"""Measure what signing and freshness checking cost on the receiver (run this ON the Seed).

    python3 overhead_bench.py micro events/seed1        # replay real recorded packets, time each step
    python3 overhead_bench.py live-plain 60             # ordinary logging: receive, decide, write. No checks, no signatures
    python3 overhead_bench.py live-signed 60            # the full signed receiver (link_receiver.py) for the same time

"micro" times each step on packets that were really received, so the numbers do not depend on the boards.
The two "live" modes measure the whole process (CPU seconds used / wall seconds) with the boards sending.
"""

import collections
import hashlib
import hmac
import json
import os
import resource
import socket
import statistics
import struct
import subprocess
import sys
import time

import link_receiver as lr

T = lr.TRAILER


def read_raw(path, limit=None):
    out = []
    with open(path, "rb") as f:
        while limit is None or len(out) < limit:
            h = f.read(10)
            if len(h) < 10:
                break
            t, n = struct.unpack("<dH", h)
            out.append((t, f.read(n)))
    return out


def timed(fn, items, repeat=3):
    """Best-of-N wall time per item, in microseconds."""
    best = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        for it in items:
            fn(it)
        dt = time.perf_counter() - t0
        best = dt if best is None else min(best, dt)
    return 1e6 * best / len(items)


def micro(base):
    keys = lr.load_board_keys(os.path.join(lr.CFG_DIR, "keys"))
    pkts = [p for _, p in read_raw(base + ".raw.bin", 60000)][30000:]
    signed = [p for p in pkts if len(p) > T + 8 and p[-T:-T + 4] == b"SIG1" and p[-T + 4] in keys]
    good = [p for p in signed
            if hmac.compare_digest(hmac.new(keys[p[-T + 4]], p[:-T] + p[-T:-T + 40], hashlib.sha256).digest(), p[-T + 40:])]
    sizes = [len(p) for p in good]
    print(f"packets loaded {len(pkts)}, correctly signed {len(good)}")
    print(f"packet size: median {statistics.median(sizes):.0f} bytes, of which signature trailer {T} bytes "
          f"({100 * T / statistics.median(sizes):.1f}% of the packet)")

    # ---- per packet
    t_parse = timed(lambda p: lr.csi_amplitude(p[:-T]), good)

    def hm(p):
        t = p[-T:]
        hmac.compare_digest(hmac.new(keys[t[4]], p[:-T] + t[:40], hashlib.sha256).digest(), t[40:])
    t_hmac = timed(hm, good)

    def make_rx():
        rx = lr.Receiver.__new__(lr.Receiver)
        rx.keys, rx.addr = keys, {}
        rx.seen = collections.defaultdict(set)
        rx.issued = {}
        rx.session = collections.Counter(struct.unpack_from("<I", p, len(p) - T + 8)[0] for p in good).most_common(1)[0][0]
        for p in good:                                  # the challenges these packets answered
            t = p[-T:]
            s, w = struct.unpack_from("<II", t, 8)
            if s == rx.session:
                rx.issued.setdefault(w, (t[16:32], 0.0))
        return rx
    best = None
    for _ in range(3):                                  # fresh receiver each time, so nothing is a duplicate
        rx = make_rx()
        t0 = time.perf_counter()
        res = collections.Counter()
        for p in good:
            w, what = rx.check(p, "0.0.0.0", 0.0)
            res["accepted" if w is not None else what] += 1
        dt = time.perf_counter() - t0
        best = dt if best is None else min(best, dt)
    t_check = 1e6 * best / len(good)
    print(f"\nper packet (microseconds, best of 3 over {len(good)} real packets):")
    print(f"  read the signal data out of the packet (needed by any system)   {t_parse:8.1f}")
    print(f"  signature check only (HMAC-SHA-256)                             {t_hmac:8.1f}")
    print(f"  all link checks (signature, session, challenge, deadline, copy) {t_check:8.1f}   {dict(res)}")

    # ---- per 2-second window
    sk = lr.receiver_key()
    per_win = 300
    wins = [good[i:i + per_win] for i in range(0, len(good) - per_win, per_win)][:60]
    t_ev, t_sha, t_sign, t_sync = [], [], [], []
    path = base + ".bench.tmp"
    with open(path, "ab") as f:
        for wpk in wins:
            t0 = time.perf_counter()
            evidence = b"".join(struct.pack("<dH", 0.0, len(p)) + p for p in wpk)
            t1 = time.perf_counter()
            digest = hashlib.sha256(evidence).hexdigest()
            t2 = time.perf_counter()
            body = lr.canonical({"seq": 1, "evidence": {"sha256": digest, "length": len(evidence)}, "prev_hash": "0" * 64,
                                 "nodes": {str(n): {"frames": 30, "shift": 0.01, "motion": 0.04, "p": 0.5, "q": 0.5} for n in (1, 2, 3)}})
            h = hashlib.sha256(body).hexdigest()
            sig = sk.sign(body)
            t3 = time.perf_counter()
            f.write(evidence + h.encode() + sig)
            f.flush()
            os.fsync(f.fileno())
            t4 = time.perf_counter()
            t_ev.append(t1 - t0); t_sha.append(t2 - t1); t_sign.append(t3 - t2); t_sync.append(t4 - t3)
    os.remove(path)
    ms = lambda xs: 1000 * statistics.median(xs)
    print(f"\nper 2-second window of {per_win} packets (milliseconds, median of {len(wins)} windows):")
    print(f"  pack the evidence bytes                      {ms(t_ev):7.2f}")
    print(f"  hash the evidence (SHA-256)                  {ms(t_sha):7.2f}")
    print(f"  build, hash and sign the record (Ed25519)    {ms(t_sign):7.2f}")
    print(f"  write evidence and record to disk and sync   {ms(t_sync):7.2f}")
    rate = per_win / lr.WINDOW_S
    link_ms = (t_check) * per_win / 1000
    rec_ms = ms(t_sha) + ms(t_sign)
    print(f"\nat {rate:.0f} packets per second:")
    print(f"  link checks        {link_ms:6.2f} ms of CPU per 2-second window = {100 * link_ms / 2000:.2f}% of one core")
    print(f"  signed record      {rec_ms:6.2f} ms of CPU per 2-second window = {100 * rec_ms / 2000:.2f}% of one core")
    print(json.dumps({"mode": "micro", "packets": len(good), "pkt_bytes": statistics.median(sizes), "trailer": T,
                      "us_parse": round(t_parse, 1), "us_hmac": round(t_hmac, 1), "us_check": round(t_check, 1),
                      "ms_evidence_hash": round(ms(t_sha), 2), "ms_sign": round(ms(t_sign), 2), "ms_sync": round(ms(t_sync), 2)}))


def live_plain(seconds, out="events/ovh_plain"):
    """Ordinary event logging: same receive, same features, same decision, same files. No checks, no signatures."""
    with open(os.path.join(lr.CFG_DIR, "calibration.json")) as f:
        cal = json.load(f)
    calib = {int(n): c for n, c in cal["nodes"].items()}
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 1 << 21)
    sock.bind(("0.0.0.0", 5006))
    sock.settimeout(0.05)
    for ext in (".events.jsonl", ".evidence.bin", ".raw.bin"):
        if os.path.exists(out + ext):
            os.remove(out + ext)
    ev_f, evid_f, raw_f = open(out + ".events.jsonl", "a"), open(out + ".evidence.bin", "ab"), open(out + ".raw.bin", "ab")
    r0, t0 = resource.getrusage(resource.RUSAGE_SELF), time.time()
    nxt, buf, n_pk, n_ev = t0 + lr.WINDOW_S, [], 0, 0
    while time.time() < t0 + seconds:
        now = time.time()
        if now >= nxt:
            nxt += lr.WINDOW_S
            evidence = b"".join(struct.pack("<dH", t, len(p)) + p for t, p in buf)
            evid_f.write(evidence)
            per_node = collections.defaultdict(list)
            for _, p in buf:
                node = p[-T + 4] if len(p) > T and p[-T:-T + 4] == b"SIG1" else 0   # trusts whatever the packet says
                a = lr.csi_amplitude(p[:-T])
                if a is not None:
                    per_node[node].append(a)
            scores, nodes = {}, {}
            for node, frames in per_node.items():
                if node not in calib:
                    continue
                n, shift, motion = lr.node_features(frames, calib[node])
                if shift is None:
                    continue
                p_ = lr.score(shift, calib[node]["threshold"])
                scores[node] = (p_, min(1.0, n / 60))
                nodes[str(node)] = {"frames": n, "shift": round(shift, 5), "motion": round(motion, 5), "p": round(p_, 4)}
            dec_c, dec_d, pbar, loo = lr.decide(scores)
            ev_f.write(json.dumps({"seq": n_ev, "t_end": round(now, 3), "decision": dec_d, "nodes": nodes,
                                   "packets": len(buf)}, sort_keys=True) + "\n")
            ev_f.flush(); evid_f.flush(); os.fsync(ev_f.fileno())
            n_ev += 1
            buf = []
        try:
            pkt, _ = sock.recvfrom(4096)
        except socket.timeout:
            continue
        now = time.time()
        raw_f.write(struct.pack("<dH", now, len(pkt)) + pkt)
        buf.append((now, pkt))
        n_pk += 1
    r1, wall = resource.getrusage(resource.RUSAGE_SELF), time.time() - t0
    cpu = (r1.ru_utime - r0.ru_utime) + (r1.ru_stime - r0.ru_stime)
    report("live-plain", wall, cpu, n_pk, n_ev, r1.ru_maxrss)


def live_signed(seconds, name="ovh_signed"):
    for ext in (".events.jsonl", ".evidence.bin", ".raw.bin", ".labels.csv"):
        p = os.path.join("events", name + ext)
        if os.path.exists(p):
            os.remove(p)
    t0 = time.time()
    subprocess.run([sys.executable, "link_receiver.py", "--name", name, "--seconds", str(seconds)],
                   stdout=subprocess.DEVNULL, check=True)
    wall = time.time() - t0
    r = resource.getrusage(resource.RUSAGE_CHILDREN)
    n_pk = len(read_raw(os.path.join("events", name + ".raw.bin")))
    evs = [json.loads(l) for l in open(os.path.join("events", name + ".events.jsonl"))]
    rej = collections.Counter()
    for e in evs:
        rej.update(e["rejected"])
    report("live-signed", wall, r.ru_utime + r.ru_stime, n_pk, len(evs), r.ru_maxrss,
           {"accepted": sum(e["evidence"]["packets"] for e in evs), "rejected": dict(rej),
            "decisions": dict(collections.Counter(e["decision"] for e in evs))})


def report(mode, wall, cpu, n_pk, n_ev, rss_kb, extra=None):
    d = {"mode": mode, "wall_s": round(wall, 1), "cpu_s": round(cpu, 2), "cpu_percent_of_one_core": round(100 * cpu / wall, 2),
         "packets": n_pk, "packets_per_s": round(n_pk / wall, 1), "events": n_ev,
         "cpu_us_per_packet": round(1e6 * cpu / max(n_pk, 1), 1), "max_memory_mb": round(rss_kb / 1024, 1)}
    d.update(extra or {})
    print(json.dumps(d))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "micro":
        micro(sys.argv[2])
    elif mode == "live-plain":
        live_plain(float(sys.argv[2]))
    elif mode == "live-signed":
        live_signed(float(sys.argv[2]))
