"""Signed-link receiver: challenges the boards, checks every packet, decides, signs a chain of events.

    # 1. record an empty-room calibration (leave the room for the whole time)
    uv run --with cryptography link_receiver.py --calibrate 120
    # 2. run: one decision every 2-second window, signed and chained
    uv run --with cryptography link_receiver.py --name run1

Every 2 s it sends each board a challenge (window ID + random nonce, HMAC'd with that board's
key). Boards stamp every packet with the latest challenge and sign it (firmware signed_link.c).
A packet is ACCEPTED only if: the trailer is present, the node is registered, the HMAC is valid,
it carries this session's challenge for a window that was really issued, it arrives before that
window's deadline, and its (boot, counter) was not seen before. Everything else is counted by reason.

For every window the receiver writes one event to events/<name>.events.jsonl holding: the decision
of the protected baseline (policy C) and of the proposed policy (policy D), per-node scores, what
was excluded and why, rejection counts, versions, the SHA-256 of the exact accepted packet bytes
(kept in events/<name>.evidence.bin), the previous event's hash, and an Ed25519 signature.
`unknown` is a signed decision too; a window with no usable data is never written as empty.

Keys: board keys in ~/.config/cognitum-sensing/keys/node<N>.key (from provision_signed.py);
the receiver's own Ed25519 key in ~/.config/cognitum-sensing/receiver_ed25519.key (created on first
run). Its public key is written to events/receiver_public_key.hex for the verifier to pin.
This is a software-held key: no secure element or hardware attestation is claimed.

Fast sampling (bounded action for the live agent). A board may process 50 frames per second, and normally only
about half of them are router frames. A local command (UDP 127.0.0.1:5008, see live_control.py) asks for fast
sampling on some boards for at most FAST_MAX_WINDOWS windows; each board is limited to FAST_BUDGET_WINDOWS per
minute. The request travels inside the signed challenge, the board answers with a flag inside its signed
packets, and the signed event records both. While a board is in fast sampling its window is also scored in
two 1-second halves ("half"), so the agent gets readings twice as often.
"""

import argparse
import collections
import hashlib
import hmac
import json
import os
import secrets
import select
import socket
import struct
import sys
import time

import math
import statistics
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

CFG_DIR = os.path.expanduser(os.environ.get("COGNITUM_CFG", "~/.config/cognitum-sensing"))  # override for tests
RAW = 0xC5110001
TRAILER = 72
WINDOW_S = 2.0
GRACE_S = 0.5            # a packet for window w is accepted until challenge w+1 was issued + GRACE_S
MIN_FRAMES = 20          # router frames a node needs in a window to be usable
CONTROL_PORT = 5008      # local commands only (bound to 127.0.0.1)
FAST_MAX_WINDOWS = 5     # one request: at most 5 windows = 10 s
FAST_BUDGET_WINDOWS = 10 # per board, in any 60 s
POLICY_VERSION = "C:mean(lo,hi)|D:+min_nodes,loo_max v2"
MODEL_VERSION = "shift-logistic v1"


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()


def load_board_keys(key_dir):
    keys = {}
    for f in sorted(os.listdir(key_dir)) if os.path.isdir(key_dir) else []:
        if f.startswith("node") and f.endswith(".key"):
            with open(os.path.join(key_dir, f)) as fh:
                keys[int(f[4:-4])] = bytes.fromhex(fh.read().strip())
    return keys


def receiver_key():
    path = os.path.join(CFG_DIR, "receiver_ed25519.key")
    if not os.path.exists(path):
        os.makedirs(CFG_DIR, mode=0o700, exist_ok=True)
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "wb") as f:
            f.write(Ed25519PrivateKey.generate().private_bytes(
                serialization.Encoding.Raw, serialization.PrivateFormat.Raw, serialization.NoEncryption()))
    with open(path, "rb") as f:
        return Ed25519PrivateKey.from_private_bytes(f.read())


def csi_amplitude(payload):
    """128-subcarrier amplitude profile (list) and RSSI of a raw CSI frame, or None. Pure Python (runs on the Seed)."""
    if len(payload) < 20 or struct.unpack_from("<I", payload)[0] != RAW:
        return None
    n_sub = struct.unpack_from("<H", payload, 6)[0]
    if n_sub != 128 or len(payload) < 20 + 2 * n_sub:
        return None
    iq = struct.unpack_from(f"<{2 * n_sub}b", payload, 20)
    return [math.hypot(iq[i], iq[i + 1]) for i in range(0, 2 * n_sub, 2)], struct.unpack_from("<b", payload, 16)[0]


def _mean_rows(rows):
    n = len(rows)
    return [sum(col) / n for col in zip(*rows)]


def _normalised(rows, active):
    """Keep the active subcarriers and divide each frame by its own mean (cancels gain changes)."""
    idx = [i for i, a in enumerate(active) if a]
    out = []
    for r in rows:
        sub = [r[i] for i in idx]
        m = max(sum(sub) / len(sub), 1e-6)
        out.append([v / m for v in sub])
    return out


def _rel_distance(profile, ref):
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(profile, ref))) / math.sqrt(sum(b * b for b in ref))


def node_features(frames, cal):
    """frames: list of (amplitude, rssi). Returns (n_router_frames, shift, motion) using the node's calibration."""
    rows = [a for a, r in frames if abs(r - cal["rssi_mode"]) <= 4]
    if len(rows) < MIN_FRAMES:
        return len(rows), None, None
    An = _normalised(rows, cal["active"])
    shift = _rel_distance(_mean_rows(An), list(cal["ref"]))
    motion = statistics.median(sum(abs(x - y) for x, y in zip(a, b)) / len(a) for a, b in zip(An, An[1:]))
    return len(rows), float(shift), float(motion)


def score(shift, thr):
    """Occupancy score 0..1: 0.5 at the node's threshold, logistic in log(shift)."""
    z = -4 * (math.log(max(shift, 1e-6)) - math.log(thr))
    return 1 / (1 + math.exp(min(z, 700)))


def node_threshold(empty_shifts):
    """Per-node threshold from empty-room calibration windows only (no occupied data needed)."""
    return 2.0 * float(statistics.median(empty_shifts))


# Decision settings, chosen on the development session (placement1) with offline_eval.py --tune
LO, HI, MIN_NODES, LOO_MAX = 0.05, 0.25, 2, 0.3


def decide(scores, lo=None, hi=None, min_nodes=None, loo_max=None):
    """scores: {node: (p, q)}. Returns (decision_C, decision_D, p_bar, loo).

    C (protected baseline): weighted mean score p_bar; below lo -> empty, above hi -> occupied, else unknown.
    D (proposed): C, plus unknown when fewer than min_nodes sensors are usable, or when removing any
    single sensor would move p_bar by more than loo_max (one sensor alone drives the answer)."""
    lo = LO if lo is None else lo
    hi = HI if hi is None else hi
    min_nodes = MIN_NODES if min_nodes is None else min_nodes
    loo_max = LOO_MAX if loo_max is None else loo_max
    if not scores:
        return "unknown", "unknown", None, None
    w = {n: q for n, (p, q) in scores.items()}
    pbar = sum(p * w[n] for n, (p, _) in scores.items()) / sum(w.values())
    dec_c = "empty" if pbar < lo else "occupied" if pbar > hi else "unknown"
    loo = 0.0
    if len(scores) >= 2:
        for j in scores:
            rest = {n: v for n, v in scores.items() if n != j}
            pj = sum(p * w[n] for n, (p, _) in rest.items()) / sum(w[n] for n in rest)
            loo = max(loo, abs(pbar - pj))
    dec_d = dec_c
    if len(scores) < min_nodes:
        dec_d = "unknown"            # too few usable sensors
    elif loo > loo_max:
        dec_d = "unknown"            # one sensor alone would change the answer
    return dec_c, dec_d, pbar, loo


class Receiver:
    def __init__(self, args):
        self.args = args
        self.keys = load_board_keys(os.path.join(CFG_DIR, "keys"))
        if not self.keys:
            sys.exit("no board keys in ~/.config/cognitum-sensing/keys (run firmware/provision_signed.py)")
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 1 << 21)
        self.sock.bind(("0.0.0.0", args.port))
        self.sock.settimeout(0.05)
        self.session = secrets.randbits(32) or 1   # new session on every start
        self.window = 0
        self.issued = {}                 # window -> (nonce, issued_at)
        self.addr = {}                   # node -> board IP (learned from HMAC-valid packets only)
        self.seen = collections.defaultdict(set)    # node -> {(boot, counter)}
        self.accepted = collections.defaultdict(list)   # window -> [(arrival, node, packet bytes)]
        self.rejected = collections.defaultdict(collections.Counter)  # window -> reason counts
        self.raw = None
        self.labels = None
        self.next_ch = None
        self.got_t = False
        self.fault_on = set()
        self.ctl = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.ctl.bind(("127.0.0.1", args.control_port))
        self.ctl.setblocking(False)
        self.rssi_target = {}            # node -> router signal strength from the calibration (set by serve)
        self.fast_last = {}              # node -> last window that is to be sampled fast
        self.fast_grants = collections.defaultdict(list)   # node -> [(time, windows)]
        self.mode = {}                   # window -> {node: 1} boards asked to sample fast in that window

    # -------------------------------------------------------------- link checks
    def send_challenges(self):
        self.window += 1
        nonce = secrets.token_bytes(16)
        self.issued[self.window] = (nonce, time.time())
        for node, ip in self.addr.items():
            fast = self.window <= self.fast_last.get(node, 0) and node in self.rssi_target
            if fast:
                self.mode.setdefault(self.window, {})[node] = 1
            body = (b"CHL1" + bytes([node, 1 if fast else 0, self.rssi_target[node] & 0xFF if fast else 0, 0])
                    + struct.pack("<II", self.session, self.window) + nonce)
            self.sock.sendto(body + hmac.new(self.keys[node], body, hashlib.sha256).digest(), (ip, 5007))

    def check(self, pkt, ip, now):
        """Return (window, node) if accepted, else (None, reason)."""
        if len(pkt) < TRAILER + 8 or pkt[-TRAILER:-TRAILER + 4] != b"SIG1":
            return None, "unsigned"
        payload, t = pkt[:-TRAILER], pkt[-TRAILER:]
        node = t[4]
        key = self.keys.get(node)
        if key is None:
            return None, "unknown_node"
        if not hmac.compare_digest(hmac.new(key, payload + t[:40], hashlib.sha256).digest(), t[40:]):
            return None, "bad_mac"
        self.addr[node] = ip                          # authentic: safe to send challenges here
        session, window = struct.unpack_from("<II", t, 8)
        boot, counter = struct.unpack_from("<II", t, 32)
        if session == 0:
            return None, "no_challenge_yet"
        if session != self.session:
            return None, "old_session"
        ch = self.issued.get(window)
        if ch is None or not hmac.compare_digest(ch[0], t[16:32]):
            return None, "wrong_challenge"
        nxt = self.issued.get(window + 1)
        if nxt is not None and now > nxt[1] + GRACE_S:
            return None, "late"
        if (boot, counter) in self.seen[node]:
            return None, "duplicate"
        self.seen[node].add((boot, counter))
        return window, node

    # -------------------------------------------------------------- local commands
    def poll_control(self):
        try:
            data, src = self.ctl.recvfrom(1024)
        except (BlockingIOError, InterruptedError):
            return
        try:
            cmd = json.loads(data)
            if cmd.get("cmd") == "fast":
                reply = self.grant_fast([int(n) for n in cmd["nodes"]], float(cmd.get("seconds", 6)))
            else:
                reply = {"error": "unknown command"}
        except (ValueError, KeyError, TypeError) as ex:
            reply = {"error": f"bad command: {ex}"}
        reply.update({"session": f"{self.session:08x}", "window": self.window, "fast_until": dict(self.fast_last)})
        self.ctl.sendto(json.dumps(reply).encode(), src)

    def grant_fast(self, nodes, seconds):
        """Fast sampling for the next windows. Bounded per request and per board per minute."""
        now = time.time()
        want = max(1, min(FAST_MAX_WINDOWS, math.ceil(seconds / WINDOW_S)))
        granted, refused = {}, {}
        for node in nodes:
            if node not in self.rssi_target:
                refused[str(node)] = "board is not calibrated"
                continue
            if node not in self.addr:
                refused[str(node)] = "board is not sending"
                continue
            self.fast_grants[node] = [(t, w) for t, w in self.fast_grants[node] if now - t < 60]
            left = FAST_BUDGET_WINDOWS - sum(w for _, w in self.fast_grants[node])
            n = min(want, left)
            if n <= 0:
                refused[str(node)] = f"limit reached: {FAST_BUDGET_WINDOWS * WINDOW_S:.0f} s of fast sampling per minute"
                continue
            first = max(self.window, self.fast_last.get(node, 0)) + 1
            self.fast_last[node] = first + n - 1
            self.fast_grants[node].append((now, n))
            granted[str(node)] = {"first_window": first, "last_window": first + n - 1, "seconds": n * WINDOW_S}
            print(f"  fast sampling: node {node}, windows {first} to {first + n - 1}")
        return {"granted": granted, "refused": refused}

    # -------------------------------------------------------------- main loop
    def poll_keys(self):
        if self.labels is None or not select.select([sys.stdin], [], [], 0)[0]:
            return
        k = sys.stdin.read(1).lower()
        lab = {"e": "empty", "s": "still", "m": "moving", "t": "transition"}.get(k)
        if k in "123456789":                 # a fault the experimenter causes on board k (press again when it is over)
            self.fault_on ^= {int(k)}
            lab = f"fault{k}:{'on' if int(k) in self.fault_on else 'off'}"
        if lab == "transition":
            self.got_t = True
        if lab:
            self.labels.write(f"{time.time():.3f},{lab}\n")
            self.labels.flush()
            print(f"  label -> {lab}")

    def run(self, on_window):
        print(f"session {self.session:08x}  boards with keys: {sorted(self.keys)}  listening on UDP {self.args.port}")
        next_ch = self.next_ch or time.time()     # keep the 2 s rhythm when calibration hands over to the run
        while True:
            now = time.time()
            if now >= next_ch:
                self.send_challenges()
                next_ch += WINDOW_S
                self.next_ch = next_ch
                done = self.window - 2       # its deadline (issue of done+1, plus grace) has passed
                if done >= 1 and done in self.issued and not on_window(done):
                    return
            self.poll_keys()
            self.poll_control()
            try:
                pkt, (ip, _) = self.sock.recvfrom(4096)
            except socket.timeout:
                continue
            now = time.time()
            if self.raw:
                self.raw.write(struct.pack("<dH", now, len(pkt)) + pkt)
            w, what = self.check(pkt, ip, now)
            if w is None:
                self.rejected[self.window][what] += 1
            else:
                self.accepted[w].append((now, what, pkt))


def calibrate(args, rx=None, seconds=None):
    """Collect accepted frames for `seconds` (room empty) and save/return the calibration.
    With rx given (--calibrate-first), it reuses the running receiver and session."""
    seconds = seconds or args.calibrate
    rx = rx or Receiver(args)
    frames = collections.defaultdict(list)
    end = time.time() + seconds
    print(f"CALIBRATING for {seconds:.0f} s: the room must be EMPTY the whole time.")

    def on_window(w):
        for _, node, pkt in rx.accepted.pop(w, []):
            a = csi_amplitude(pkt[:-TRAILER])
            if a is not None:
                frames[node].append(a)
        rej = rx.rejected.pop(w, {})
        print(f"  window {w}: accepted so far " + "  ".join(f"node {n}: {len(v)}" for n, v in sorted(frames.items()))
              + (f"  rejected {dict(rej)}" if rej else ""))
        return time.time() < end

    rx.run(on_window)
    cal = {"created": time.time(), "nodes": {}}
    for node, fr in sorted(frames.items()):
        rssi = [r for _, r in fr]
        mode = collections.Counter(rssi).most_common(1)[0][0]
        A = [a for a, r in fr if abs(r - mode) <= 4]
        if len(A) < 4 * MIN_FRAMES:
            print(f"node {node}: only {len(A)} router frames - too few to calibrate, left out (it will show as 'not calibrated')")
            continue
        mean = _mean_rows(A)
        med = statistics.median([m for m in mean if m > 0])
        active = [m > 0.2 * med for m in mean]
        An = _normalised(A, active)
        half = len(An) // 2
        ref = _mean_rows(An[:half])                   # reference from the first half ...
        k = max(MIN_FRAMES, int(len(An) / (seconds / WINDOW_S)))
        shifts = [_rel_distance(_mean_rows(An[i:i + k]), ref)
                  for i in range(half, len(An) - k, k)]   # ... empty-room spread from the second half
        if not shifts:
            print(f"node {node}: not enough data to measure its empty-room spread, left out")
            continue
        thr = node_threshold(shifts)
        cal["nodes"][str(node)] = {"rssi_mode": int(mode), "active": active,
                                   "ref": _mean_rows(An), "threshold": thr,
                                   "empty_shift_median": float(statistics.median(shifts)), "frames": len(An)}
        print(f"node {node}: {len(An)} router frames, empty shift median {1000 * statistics.median(shifts):.1f}, "
              f"threshold {1000 * thr:.1f} (x1000)")
    cal["version"] = hashlib.sha256(canonical(cal["nodes"])).hexdigest()[:12]
    path = os.path.join(CFG_DIR, "calibration.json")
    with open(path, "w") as f:
        json.dump(cal, f)
    print(f"calibration {cal['version']} saved to {path}")
    return cal


def serve(args):
    cal_path = os.path.join(CFG_DIR, "calibration.json")
    if not args.calibrate_first and not os.path.exists(cal_path):
        sys.exit("No calibration yet: run with --calibrate 120 first (room empty), or use --calibrate-first 120.")
    rx = Receiver(args)
    sk = receiver_key()
    os.makedirs(args.out, exist_ok=True)
    pub = sk.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw).hex()
    with open(os.path.join(args.out, "receiver_public_key.hex"), "w") as f:
        f.write(pub + "\n")
    base = os.path.join(args.out, args.name)
    if os.path.exists(base + ".events.jsonl"):
        sys.exit(f"{base}.events.jsonl exists; pick another --name")
    ev_f = open(base + ".events.jsonl", "a")
    evid_f = open(base + ".evidence.bin", "ab")
    rx.raw = open(base + ".raw.bin", "ab")
    old_tty = None
    if args.labels and sys.stdin.isatty():
        import termios, tty
        old_tty = termios.tcgetattr(sys.stdin)
        tty.setcbreak(sys.stdin.fileno())
        rx.labels = open(base + ".labels.csv", "w")
        rx.labels.write("time,label\n")
        print("keys: e empty, s still, m moving, t transition (leaving/entering); 1-9 = I am causing a fault on that "
              "board (press again when it is over); Ctrl-C to stop")
    if args.calibrate_first:
        try:
            if rx.labels is not None:           # the clock starts at the key press, not when the program starts
                print("Ready. Press t at the moment you start to LEAVE THE ROOM.")

                def wait_t(w):
                    rx.accepted.pop(w, None)
                    rx.rejected.pop(w, None)
                    return not rx.got_t
                rx.run(wait_t)
            print(f"LEAVE THE ROOM now. Calibration starts in {args.leave_seconds:.0f} s and runs for "
                  f"{args.calibrate_first:.0f} s. Stay out for at least {args.leave_seconds + args.calibrate_first + 40:.0f} s.")
            grace_end = time.time() + args.leave_seconds

            def discard(w):                 # time to walk out: packets are checked and kept, but not used
                rx.accepted.pop(w, None)
                rx.rejected.pop(w, None)
                return time.time() < grace_end
            rx.run(discard)
            cal = calibrate(args, rx, args.calibrate_first)
        except KeyboardInterrupt:
            if old_tty is not None:
                import termios
                termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_tty)
            sys.exit("stopped during calibration")
        if not cal["nodes"]:
            sys.exit("calibration got no usable data from any node - check the boards")
        print("Calibration done - signed decisions start now.")
    else:
        with open(cal_path) as f:
            cal = json.load(f)
    calib = {int(n): c for n, c in cal["nodes"].items()}
    rx.rssi_target = {n: int(c["rssi_mode"]) for n, c in calib.items()}
    state = {"seq": 0, "prev": "0" * 64, "stop": time.time() + args.seconds if args.seconds else None}

    def on_window(w):
        nonce, t0 = rx.issued[w]
        pkts = rx.accepted.pop(w, [])
        rej = dict(rx.rejected.pop(w, {}))
        evidence = b"".join(struct.pack("<dH", t, len(p)) + p for t, _, p in sorted(pkts, key=lambda x: x[0]))
        off = evid_f.tell()
        evid_f.write(evidence)
        per_node = collections.defaultdict(list)       # node -> [(amplitude, rssi)]
        arrival = collections.defaultdict(list)        # node -> [arrival time], same order
        health = {str(n): {"packets": 0, "fast_packets": 0, "rssi": None} for n in sorted(rx.keys)}
        for t, node, pkt in pkts:
            h = health.setdefault(str(node), {"packets": 0, "fast_packets": 0, "rssi": None})
            h["packets"] += 1
            h["fast_packets"] += pkt[-TRAILER + 6] == 1      # the board itself says (signed) it is sampling fast
            a = csi_amplitude(pkt[:-TRAILER])
            if a is not None:
                per_node[node].append(a)
                arrival[node].append(t)
        for node, fr in per_node.items():
            health[str(node)]["rssi"] = statistics.median(r for _, r in fr)
        asked_fast = rx.mode.pop(w, {})
        nodes, scores, excluded = {}, {}, {}
        for node in sorted(set(rx.keys) | set(per_node)):
            if node not in calib:
                excluded[str(node)] = "not calibrated"
                continue
            n, shift, motion = node_features(per_node.get(node, []), calib[node])
            if node in asked_fast:                      # also score the two 1-second halves of the window
                halves = []
                for a, b in ((t0, t0 + WINDOW_S / 2), (t0 + WINDOW_S / 2, float("inf"))):
                    hn, hs, hm = node_features([f for f, t in zip(per_node[node], arrival[node]) if a <= t < b], calib[node])
                    halves.append({"frames": hn, "shift": None, "motion": None, "p": None} if hs is None else
                                  {"frames": hn, "shift": round(hs, 5), "motion": round(hm, 5),
                                   "p": round(score(hs, calib[node]["threshold"]), 4)})
                health[str(node)]["half"] = halves
            if shift is None:
                excluded[str(node)] = f"too few accepted frames ({n})"
                health[str(node)]["frames"] = n
                continue
            p = score(shift, calib[node]["threshold"])
            q = min(1.0, n / 60)
            scores[node] = (p, q)
            nodes[str(node)] = {"frames": n, "shift": round(shift, 5), "motion": round(motion, 5),
                                "p": round(p, 4), "q": round(q, 3)}
        dec_c, dec_d, pbar, loo = decide(scores)
        event = {
            "seq": state["seq"], "session": f"{rx.session:08x}", "window": w,
            "t_start": round(t0, 3), "t_end": round(t0 + WINDOW_S, 3), "challenge_nonce": nonce.hex(),
            "decision": dec_d, "decision_C": dec_c,
            "p_bar": None if pbar is None else round(pbar, 4), "loo": None if loo is None else round(loo, 4),
            "nodes": nodes, "excluded": excluded, "rejected": rej,
            "health": health, "fast_asked": sorted(asked_fast),
            "model": MODEL_VERSION, "calibration": cal["version"], "policy": POLICY_VERSION, "policy_params": [LO, HI, MIN_NODES, LOO_MAX],
            "evidence": {"file": os.path.basename(base) + ".evidence.bin", "offset": off,
                         "length": len(evidence), "sha256": hashlib.sha256(evidence).hexdigest(),
                         "packets": len(pkts)},
            "prev_hash": state["prev"],
        }
        body = canonical(event)
        event["hash"] = hashlib.sha256(body).hexdigest()
        event["sig"] = sk.sign(body).hex()
        ev_f.write(json.dumps(event, sort_keys=True) + "\n")
        ev_f.flush(); evid_f.flush(); os.fsync(ev_f.fileno())  # committed before the next window
        state["seq"] += 1
        state["prev"] = event["hash"]
        line = "  ".join(f"n{n}:{v['p']:.2f}" for n, v in nodes.items())
        print(f"#{event['seq']:5d} w{w:5d}  D={dec_d:8s} C={dec_c:8s}  {line}"
              + (f"  excluded {excluded}" if excluded else "") + (f"  rejected {rej}" if rej else "")
              + ("  FAST " + " ".join(f"n{n}:{health[str(n)]['fast_packets']}/{health[str(n)]['packets']}" for n in sorted(asked_fast))
                 if asked_fast else ""), flush=True)
        return state["stop"] is None or time.time() < state["stop"]

    try:
        rx.run(on_window)
    except KeyboardInterrupt:
        pass
    finally:
        if old_tty is not None:
            import termios
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_tty)
        if rx.labels:
            rx.labels.write(f"{time.time():.3f},end\n")
            rx.labels.close()
    print(f"\n{state['seq']} signed events in {base}.events.jsonl   last hash {state['prev'][:16]}…")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=5006)
    ap.add_argument("--calibrate", type=float, help="record an empty-room calibration for this many seconds")
    ap.add_argument("--name", help="run name (events/<name>.*)")
    ap.add_argument("--seconds", type=float, help="stop after this many seconds (default: until Ctrl-C)")
    ap.add_argument("--out", default="events")
    ap.add_argument("--calibrate-first", type=float, help="with --name: calibrate for this many seconds (room empty) at the start of the run")
    ap.add_argument("--leave-seconds", type=float, default=20, help="with --calibrate-first: time to walk out before calibration starts")
    ap.add_argument("--control-port", type=int, default=CONTROL_PORT, help="local UDP port for fast-sampling commands")
    ap.add_argument("--labels", action="store_true", help="read e/s/m/t keypresses into <name>.labels.csv")
    args = ap.parse_args()
    if args.calibrate:
        calibrate(args)
    elif args.name:
        serve(args)
    else:
        ap.error("give --calibrate SECONDS or --name NAME")


if __name__ == "__main__":
    main()
