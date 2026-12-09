"""Record a labelled sensing session: every ESP32 UDP packet plus your keypress labels.

    uv run record_session.py --name pilot1

While it runs, press a key whenever the room changes:
    e = empty room      s = someone sitting still      m = someone moving
    t = someone entering or leaving (transition)       q = stop and save

Writes esp32/sessions/<name>.bin (same packet format as csi_capture.py, so
`csi_capture.py --analyse` works on it) and esp32/sessions/<name>.labels.csv.
Packets and labels share one clock (this laptop's), so they line up exactly.
Every 5 s it prints how many packets each board sent and the Wi-Fi channel, so you can
see they are alive; a channel change is flagged on screen and written into the labels file.
"""

import argparse
import collections
import os
import select
import socket
import struct
import sys
import termios
import threading
import time
import tty

LABELS = {"e": "empty", "s": "still", "m": "moving", "t": "transition"}


RAW = 0xC5110001


def channel(freq):
    return (freq - 2407) // 5 if 2412 <= freq <= 2472 else (14 if freq == 2484 else freq)


def receive(sock, out, counts, chans, stop):
    while not stop.is_set():
        try:
            data, (ip, _) = sock.recvfrom(4096)
        except socket.timeout:
            continue
        out.write(struct.pack("<dH", time.time(), len(data)) + data)
        # byte 4 of every RuView packet is the node ID
        node = data[4] if len(data) > 4 else ip
        counts[node] += 1
        # raw CSI frames carry the radio frequency at byte 8: log the Wi-Fi channel
        if len(data) >= 20 and struct.unpack_from("<I", data)[0] == RAW:
            chans[node] = channel(struct.unpack_from("<I", data, 8)[0])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True, help="session name, e.g. pilot1")
    ap.add_argument("--port", type=int, default=5006)
    args = ap.parse_args()

    os.makedirs("esp32/sessions", exist_ok=True)
    base = f"esp32/sessions/{args.name}"
    if os.path.exists(base + ".bin"):
        sys.exit(f"{base}.bin already exists; pick another --name")

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 1 << 20)
    sock.bind(("0.0.0.0", args.port))
    sock.settimeout(0.5)

    counts = collections.Counter()
    chans = {}
    seen = set()
    stop = threading.Event()
    with open(base + ".bin", "wb") as out, open(base + ".labels.csv", "w") as lab:
        lab.write("time,label\n")
        t = threading.Thread(target=receive, args=(sock, out, counts, chans, stop), daemon=True)
        t.start()
        print(f"Recording to {base}.bin   keys: e empty, s still, m moving, t transition, q stop")
        print("Press the key for the CURRENT room state now.\r")

        old = termios.tcgetattr(sys.stdin)
        tty.setcbreak(sys.stdin.fileno())
        start = last = time.time()
        current = "none"
        try:
            while True:
                if select.select([sys.stdin], [], [], 0.2)[0]:
                    k = sys.stdin.read(1).lower()
                    if k == "q":
                        break
                    if k in LABELS:
                        current = LABELS[k]
                        lab.write(f"{time.time():.3f},{current}\n")
                        lab.flush()
                        print(f"  {time.time() - start:7.1f} s  label -> {current}")
                if time.time() - last >= 5:
                    last = time.time()
                    rate = "  ".join(f"node {n}: {c / 5:.0f}/s" for n, c in sorted(counts.items(), key=str))
                    now = set(chans.values())
                    if now:
                        rate += f"  channel {','.join(map(str, sorted(now)))}"
                        if seen and now - seen:
                            rate += "   <<< CHANNEL CHANGED - note it; this part may be unusable"
                            lab.write(f"{time.time():.3f},channel_change_{'_'.join(map(str, sorted(now)))}\n")
                        seen |= now
                    print(f"  {last - start:7.1f} s  [{current}]  {rate or 'NO PACKETS - check boards / Wi-Fi'}")
                    counts.clear()
        finally:
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old)
            lab.write(f"{time.time():.3f},end\n")
            stop.set()
            t.join(1)
    print(f"Saved {base}.bin and {base}.labels.csv   Wi-Fi channel(s) seen: {sorted(seen) or 'none'}")


if __name__ == "__main__":
    main()
