"""Play back recorded CSI as signed boards (same wire format as firmware signed_link.c), optionally attacking.

    COGNITUM_CFG=/tmp/testcfg uv run --with numpy simulate_boards.py esp32/sessions/interleave1 \\
        --start 6 --seconds 60 [--attack modify,replay,delay,duplicate,forge] [--lie-node 4]

Each recorded board becomes a simulated board: it listens for the receiver's challenges on
UDP 5007 (verifying their HMAC with its key), stamps every packet with the latest challenge,
signs it, and sends it to the receiver at the recorded pace. Used to test the receiver,
verifier and attacks end to end without hardware. Board keys are read from (or created in)
$COGNITUM_CFG/keys.

Attacks (each about every 5 s, counted and printed at the end):
  modify     flip one byte of a signed packet in transit           -> expect bad_mac
  replay     resend a packet captured ~6 s earlier                  -> expect duplicate/late/wrong_challenge
  delay      hold a packet 4 s, then deliver it                     -> expect late
  duplicate  send the same packet twice                             -> expect duplicate
  forge      a packet signed with a wrong key                       -> expect bad_mac
--lie-node N: board N holds its real key but sends packets from the EMPTY part of the recording
  (an authenticated false report). Every protocol check passes; only the decision policy can react.
"""

import argparse
import collections
import hashlib
import hmac
import os
import secrets
import socket
import struct
import threading
import time

CFG = os.path.expanduser(os.environ.get("COGNITUM_CFG", "~/.config/cognitum-sensing"))


def load(path):
    out = []
    with open(path, "rb") as f:
        while hdr := f.read(10):
            t, n = struct.unpack("<dH", hdr)
            out.append((t, f.read(n)))
    return out


def key_for(node):
    d = os.path.join(CFG, "keys")
    os.makedirs(d, mode=0o700, exist_ok=True)
    p = os.path.join(d, f"node{node}.key")
    if not os.path.exists(p):
        with open(p, "w") as f:
            f.write(secrets.token_hex(32))
        os.chmod(p, 0o600)
    return bytes.fromhex(open(p).read().strip())


class Board:
    def __init__(self, node, key):
        self.node, self.key = node, key
        self.session, self.window, self.nonce = 0, 0, bytes(16)
        self.boot, self.counter = secrets.randbits(32), 0
        self.lock = threading.Lock()
        self.fast_until, self.fast_rssi, self.last_router = 0.0, 0, None

    def adopt(self, chl):
        if len(chl) != 64 or chl[:4] != b"CHL1" or chl[4] != self.node:
            return
        if not hmac.compare_digest(hmac.new(self.key, chl[:32], hashlib.sha256).digest(), chl[32:]):
            return
        s, w = struct.unpack_from("<II", chl, 8)
        with self.lock:
            if s != self.session or w > self.window:
                self.session, self.window, self.nonce = s, w, chl[16:32]
                # fast sampling, as in firmware signed_link.c: set by each challenge, expires after 3 s
                self.fast_until = time.time() + 3 if chl[5] == 1 else 0.0
                self.fast_rssi = struct.unpack_from("<b", chl, 6)[0]

    def fast_payload(self, payload):
        """What the board sends in fast sampling. A real board hears MORE router frames then; a recording cannot
        give more, so the simulator re-sends the latest router frame in place of each non-router frame."""
        if time.time() >= self.fast_until or len(payload) < 20:
            return payload
        if abs(struct.unpack_from("<b", payload, 16)[0] - self.fast_rssi) <= 4:
            self.last_router = payload
            return payload
        return self.last_router

    def wrap(self, payload, key=None):
        with self.lock:
            self.counter += 1
            t = b"SIG1" + bytes([self.node, 1, 1 if time.time() < self.fast_until else 0, 0]) + struct.pack("<II", self.session, self.window) \
                + self.nonce + struct.pack("<II", self.boot, self.counter)
        return payload + t + hmac.new(key or self.key, payload + t, hashlib.sha256).digest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("session")
    ap.add_argument("--start", type=float, default=0, help="seconds into the recording")
    ap.add_argument("--seconds", type=float, default=60)
    ap.add_argument("--target", default="127.0.0.1:5006")
    ap.add_argument("--attack", default="")
    ap.add_argument("--lie-node", type=int)
    ap.add_argument("--offset-file", help="write (time now - recorded time) here when playback starts")
    ap.add_argument("--lie-from", type=float, default=6, help="recording time of the empty data the liar replays")
    args = ap.parse_args()
    host, port = args.target.split(":")
    dest = (host, int(port))

    pk = load(args.session + ".bin")
    t0 = pk[0][0]
    by_node = collections.defaultdict(list)
    for t, d in pk:
        if d[-72:-68] == b"SIG1":          # a recording of signed packets: the simulated board signs them again
            d = d[:-72]
        if len(d) > 4:
            by_node[d[4]].append((t - t0, d))
    boards = {n: Board(n, key_for(n)) for n in by_node}

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    chl = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    chl.bind(("0.0.0.0", 5007))

    def listen():
        while True:
            data, _ = chl.recvfrom(256)
            if len(data) >= 5 and data[4] in boards:
                boards[data[4]].adopt(data)
    threading.Thread(target=listen, daemon=True).start()

    # merged playback schedule: (recording time, node, payload)
    sched = sorted((t, n, d) for n, lst in by_node.items() for t, d in lst
                   if args.start <= t < args.start + args.seconds)
    liar = {}
    if args.lie_node is not None:      # the liar replays its own empty-room packets, re-signed
        lst = [d for t, d in by_node[args.lie_node] if args.lie_from <= t < args.lie_from + 60]
        liar = {"src": lst, "i": 0}

    attacks = [a for a in args.attack.split(",") if a]
    history, delayed, counts = collections.deque(maxlen=4000), [], collections.Counter()
    real0, last_attack = time.time(), time.time()
    if args.offset_file:               # replay clock minus recording clock, for moving the labels
        with open(args.offset_file, "w") as f:
            f.write(repr(real0 - (t0 + args.start)))
    for t, node, payload in sched:
        wait = (t - args.start) - (time.time() - real0)
        if wait > 0:
            time.sleep(wait)
        if node == args.lie_node:
            payload = liar["src"][liar["i"] % len(liar["src"])]
            liar["i"] += 1
        payload = boards[node].fast_payload(payload)
        if payload is None:
            continue
        pkt = boards[node].wrap(payload)
        sock.sendto(pkt, dest)
        history.append((time.time(), pkt))
        now = time.time()
        for when, p in [x for x in delayed if x[0] <= now]:
            sock.sendto(p, dest)
            delayed.remove((when, p))
        if attacks and now - last_attack >= 5:
            last_attack = now
            a = attacks[counts.total() % len(attacks)]
            if a == "modify":
                bad = bytearray(pkt); bad[30] ^= 0x01
                sock.sendto(bytes(bad), dest)
            elif a == "replay":
                old = [p for ts, p in history if now - ts > 6]
                if not old:
                    continue
                sock.sendto(old[-1], dest)
            elif a == "delay":
                delayed.append((now + 4, boards[node].wrap(payload)))
            elif a == "duplicate":
                sock.sendto(pkt, dest)
            elif a == "forge":
                sock.sendto(boards[node].wrap(payload, key=secrets.token_bytes(32)), dest)
            counts[a] += 1
    print(f"played {len(sched)} packets from {len(boards)} boards; attacks sent: {dict(counts) or 'none'}")


if __name__ == "__main__":
    main()
