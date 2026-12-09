"""Attack a running link_receiver with real captured traffic (run in a second terminal).

    uv run attack_live.py events/run1 --seconds 120

Plays an outsider on the network who can capture and send packets but does NOT know the board
keys. Every --every seconds it takes packets from the receiver's own capture (<run>.raw.bin) and
sends one of these to the receiver (UDP 127.0.0.1:5006), in rotation:
  modify     a just-captured packet with one byte changed      -> expect bad_mac
  replay     a packet captured about 6 s ago, resent unchanged  -> expect late / duplicate
  delay      a just-captured packet held 4 s, then resent       -> expect late / duplicate
  duplicate  a just-captured packet resent at once              -> expect duplicate
  forge      a packet re-signed with a made-up key              -> expect bad_mac
Writes <run>.attacks.csv (time, kind) so results can be matched to the receiver's rejection counts.
"""

import argparse
import hashlib
import hmac
import os
import secrets
import socket
import struct
import time


def tail_packets(path, max_bytes=400_000):
    size = os.path.getsize(path)
    with open(path, "rb") as f:
        f.seek(max(0, size - max_bytes))
        data = f.read()
    # resynchronise: records are <double time><u16 len><bytes>; find a run of plausible headers
    out, i = [], 0
    while i + 10 <= len(data):
        t, n = struct.unpack_from("<dH", data, i)
        if 1.6e9 < t < 2.2e9 and 0 < n < 2000 and i + 10 + n <= len(data):
            out.append((t, data[i + 10:i + 10 + n]))
            i += 10 + n
        else:
            i += 1
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("--seconds", type=float, default=120)
    ap.add_argument("--every", type=float, default=3)
    ap.add_argument("--target", default="127.0.0.1:5006")
    args = ap.parse_args()
    host, port = args.target.split(":")
    dest = (host, int(port))
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    kinds = ["modify", "replay", "delay", "duplicate", "forge"]
    held, log, i = [], open(args.run + ".attacks.csv", "a"), 0
    end = time.time() + args.seconds
    while time.time() < end:
        time.sleep(args.every)
        pk = tail_packets(args.run + ".raw.bin")
        signed = [(t, p) for t, p in pk if len(p) > 80 and p[-72:-68] == b"SIG1"]
        if not signed:
            print("no signed packets captured yet")
            continue
        now = time.time()
        for when, p in [h for h in held if h[0] <= now]:
            sock.sendto(p, dest)
            held.remove((when, p))
        kind = kinds[i % len(kinds)]
        i += 1
        t_last, last = signed[-1]
        if kind == "modify":
            bad = bytearray(last)
            bad[30] ^= 0x01
            sock.sendto(bytes(bad), dest)
        elif kind == "replay":
            old = [p for t, p in signed if now - t > 6]
            if not old:
                continue
            sock.sendto(old[-1], dest)
        elif kind == "delay":
            held.append((now + 4, last))
        elif kind == "duplicate":
            sock.sendto(last, dest)
        elif kind == "forge":
            body = last[:-32]
            sock.sendto(body + hmac.new(secrets.token_bytes(32), body, hashlib.sha256).digest(), dest)
        log.write(f"{now:.3f},{kind}\n")
        log.flush()
        print(f"{time.strftime('%H:%M:%S')}  sent {kind}")


if __name__ == "__main__":
    main()
