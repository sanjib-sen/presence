"""Live presence readout from an ESP32-S3 running RuView CSI firmware.

The ESP32 sends UDP packets to this Mac. This script decodes the once-per-second
summary packets and prints presence, motion and vitals. With --seed it also stores
each 8-number feature vector on the Cognitum Seed.

    uv run presence_live.py                 # live readout
    uv run presence_live.py --seed          # also store vectors on the Seed
    uv run presence_live.py --seconds 60    # stop after 60 s
    uv run presence_live.py --csv log.csv   # also write a CSV log
"""

import argparse
import csv
import socket
import struct
import time

import httpx

SEED_API = "https://169.254.42.1:8443/api/v1"
MAGIC_RAW, MAGIC_VITALS, MAGIC_FEATURES = 0xC5110001, 0xC5110002, 0xC5110003
# Layouts from RuView scripts/seed_csi_bridge.py
VITALS_FMT = "<IBBHIbBxxffII"   # magic node flags breathing*100 heart*10000 rssi persons motion presence ts_ms reserved
FEATURE_FMT = "<IBBHq8f"        # magic node _ seq ts 8 floats


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=5006)
    ap.add_argument("--seconds", type=float, default=0, help="stop after this long (0 = run until Ctrl-C)")
    ap.add_argument("--seed", action="store_true", help="store feature vectors on the Seed")
    ap.add_argument("--csv", help="write one row per vitals packet to this file")
    args = ap.parse_args()

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(("0.0.0.0", args.port))
    sock.settimeout(1.0)
    http = httpx.Client(verify=False, timeout=5) if args.seed else None  # Seed uses a self-signed cert
    out = csv.writer(open(args.csv, "w", newline="")) if args.csv else None
    if out:
        out.writerow(["time", "node", "present", "motion_flag", "fall", "presence_score", "motion_energy",
                      "breathing_bpm", "heart_bpm", "persons", "rssi", "raw_fps"])

    print(f"Listening on UDP {args.port}. Ctrl-C to stop.")
    start = time.time()
    raw_count, stored, last_state = 0, 0, None
    try:
        while not args.seconds or time.time() - start < args.seconds:
            try:
                data, addr = sock.recvfrom(4096)
            except socket.timeout:
                continue
            if len(data) < 4:
                continue
            magic = struct.unpack_from("<I", data)[0]
            if magic == MAGIC_RAW:
                raw_count += 1
            elif magic == MAGIC_VITALS and len(data) >= struct.calcsize(VITALS_FMT):
                _, node, flags, br, hr, rssi, persons, motion, score, _ts, _ = struct.unpack_from(VITALS_FMT, data)
                present, fall, moving = bool(flags & 1), bool(flags & 2), bool(flags & 4)
                now = time.strftime("%H:%M:%S")
                mark = "  <-- changed" if last_state is not None and present != last_state else ""
                print(f"{now} node{node} {'PRESENT' if present else 'empty  '} score={score:6.2f} "
                      f"motion={motion:5.2f}{'*' if moving else ' '} breath={br / 100:5.1f} heart={hr / 10000:5.1f} "
                      f"persons={persons} rssi={rssi} raw={raw_count}/s{' FALL' if fall else ''}{mark}", flush=True)
                if out:
                    out.writerow([now, node, int(present), int(moving), int(fall), round(score, 3), round(motion, 3),
                                  br / 100, hr / 10000, persons, rssi, raw_count])
                last_state, raw_count = present, 0
            elif magic == MAGIC_FEATURES and len(data) >= struct.calcsize(FEATURE_FMT) and http:
                _, node, _, _seq, _ts, *feat = struct.unpack_from(FEATURE_FMT, data)
                vec_id = (node << 48) | int(time.time() * 1000)  # unique per node and millisecond
                r = http.post(f"{SEED_API}/store/ingest", json={"vectors": [[vec_id, [float(x) for x in feat]]]})
                stored += r.status_code == 200
    except KeyboardInterrupt:
        pass
    if http:
        print(f"Stored {stored} vectors on the Seed.")


if __name__ == "__main__":
    main()
