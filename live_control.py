"""Ask the running receiver (link_receiver.py, same machine) for fast sampling. Run it on the Seed.

    python3 live_control.py fast 3 --seconds 6        # board 3 samples fast for the next 6 s
    python3 live_control.py fast 1 2 3 --seconds 10

Prints the receiver's JSON reply: which boards were granted (and for which windows) and which were refused.
The receiver enforces the limits (10 s per request, 20 s per board per minute); this script only asks.
"""

import argparse
import json
import socket

ap = argparse.ArgumentParser()
ap.add_argument("cmd", choices=["fast"])
ap.add_argument("nodes", type=int, nargs="+")
ap.add_argument("--seconds", type=float, default=6)
ap.add_argument("--port", type=int, default=5008)
args = ap.parse_args()
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.settimeout(3)
s.sendto(json.dumps({"cmd": args.cmd, "nodes": args.nodes, "seconds": args.seconds}).encode(), ("127.0.0.1", args.port))
try:
    print(s.recv(4096).decode())
except socket.timeout:
    print(json.dumps({"error": "no reply: is the receiver running?"}))
