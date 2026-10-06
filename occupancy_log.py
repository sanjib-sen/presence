"""Room occupancy log: ESP32 motion sensing on the Mac, signed records on the Cognitum Seed.

The room is "occupied" from the first confirmed movement until no board has seen movement
for --hold seconds. Each start and end is written to the Seed as:
  * a vector in its store, with the event as searchable metadata (field 0 = event JSON,
    field 1 = "occupancy"), which also adds entries to the Seed's witness chain;
  * an Ed25519 signature over the event JSON from the Seed's custody key.
A local copy with the signatures goes to --out (JSON lines).

    uv run --with numpy occupancy_log.py                  # run until Ctrl-C, 60 s hold
    uv run --with numpy occupancy_log.py --hold 10        # shorter hold, for demos
    uv run --with numpy occupancy_log.py --read           # print the log stored on the Seed
    uv run --with numpy occupancy_log.py --verify         # check signatures and the witness chain

It detects movement only: a person sitting still for longer than the hold reads as "vacant".
Do not run POST /store/compact on Seed firmware 0.22.5 (see docs/05, section 13).
"""

import argparse
import collections
import datetime
import json
import math
import socket
import struct
import time

import httpx
import numpy as np

from motion_live import FRAME_BYTES, RAW_MAGIC, WINDOW_S, change_score

SEED_API = "https://169.254.42.1:8443/api/v1"
FIELD_EVENT, FIELD_KIND, KIND = 0, 1, "occupancy"


def seed() -> httpx.Client:
    return httpx.Client(base_url=SEED_API, verify=False, timeout=8)  # Seed uses a self-signed certificate


def iso(t: float) -> str:
    return datetime.datetime.fromtimestamp(t).astimezone().isoformat(timespec="seconds")


def event_vector(ev: dict, t: float) -> list[float]:
    """8 numbers so that similar events sit near each other in the Seed's store."""
    hour = datetime.datetime.fromtimestamp(t).hour + datetime.datetime.fromtimestamp(t).minute / 60
    return [
        1.0 if ev["event"] == "occupied_start" else 0.0,
        min(ev.get("peak_score", 0.0), 1.0),
        min(ev.get("mean_score", 0.0), 1.0),
        min(ev.get("duration_s", 0.0) / 3600, 1.0),
        len(ev.get("nodes", [])) / 8,
        math.sin(2 * math.pi * hour / 24),
        math.cos(2 * math.pi * hour / 24),
        datetime.datetime.fromtimestamp(t).weekday() / 7,
    ]


def record(http: httpx.Client, ev: dict, t: float, out) -> None:
    """Store one event on the Seed and append it, with its signature, to the local file."""
    text = json.dumps(ev, sort_keys=True, separators=(",", ":"))
    vec_id = int(time.time() * 1000)   # unique per record; the event's own time is inside the JSON
    line = {"id": vec_id, "event": ev, "event_json": text}
    if http is None:
        print("    -> dry run, not sent to the Seed", flush=True)
        return
    try:
        r = http.post("/store/ingest", json={"vectors": [[vec_id, event_vector(ev, t)]]})
        r.raise_for_status()
        http.put(f"/store/vectors/{vec_id}/metadata", json={"metadata": [
            {"field_id": FIELD_EVENT, "value": {"String": text}},
            {"field_id": FIELD_KIND, "value": {"String": KIND}}]}).raise_for_status()
        sig = http.post("/custody/sign", json={"data": text})
        sig.raise_for_status()
        line.update(signature=sig.json()["signature"], public_key=sig.json()["public_key"],
                    seed_epoch=r.json().get("new_epoch"), stored=True)
    except httpx.HTTPError as e:
        line.update(stored=False, error=str(e)[:200])
    out.write(json.dumps(line) + "\n")
    out.flush()
    print(f"    -> Seed: {'stored and signed, id ' + str(vec_id) if line['stored'] else 'NOT stored: ' + line['error']}", flush=True)


def run(args) -> None:
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 1 << 20)
    sock.bind(("0.0.0.0", args.port))
    sock.settimeout(0.2)
    http, out = (None if args.dry_run else seed()), open(args.out, "a")
    trace = open(args.trace, "w") if args.trace else None
    if trace:
        trace.write("time,elapsed_s,node,score,occupied\n")
    frames = collections.defaultdict(collections.deque)
    start = next_tick = time.time()
    occupied, since, last_motion, streak = False, 0.0, 0.0, 0
    scores, nodes_seen = [], set()
    quiet, limit = collections.defaultdict(list), {}
    if args.calibrate:
        print(f"Calibrating for {args.calibrate:g} s: the room must be EMPTY.", flush=True)
    print(f"Occupancy log running. Movement on any board for {args.confirm} s starts a visit; "
          f"{args.hold:g} s without movement ends it. Ctrl-C to stop.", flush=True)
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
            moving = {}
            for node, q in sorted(frames.items()):
                while q and q[0][0] < now - WINDOW_S:
                    q.popleft()
                score, _ = change_score(q)
                if trace and score is not None:
                    trace.write(f"{iso(now)},{now - start:.1f},{node},{score:.4f},{int(occupied)}\n")
                    trace.flush()
                if score is None:
                    continue
                if now - start < args.calibrate:          # room is empty: learn this board's quiet level
                    quiet[node].append(score)
                elif score > limit.get(node, args.on):
                    moving[node] = score
            if args.calibrate and not limit and now - start >= args.calibrate:
                for node, v in sorted(quiet.items()):
                    limit[node] = max(1.3 * float(np.percentile(v, 95)), 0.05)
                    print(f"  board {node}: quiet level median {np.median(v):.3f}, 95th pct {np.percentile(v, 95):.3f} "
                          f"-> movement threshold {limit[node]:.3f}", flush=True)
                print(f"{iso(now)}  calibration finished, logging starts", flush=True)
            streak = streak + 1 if moving else 0
            if moving:
                last_motion = now
                if occupied:
                    scores.extend(moving.values())
                    nodes_seen.update(moving)
            if not occupied and streak >= args.confirm:
                occupied, since, scores, nodes_seen = True, now, list(moving.values()), set(moving)
                ev = {"event": "occupied_start", "time": iso(now), "nodes": sorted(moving),
                      "peak_score": round(max(moving.values()), 3)}
                print(f"{iso(now)}  OCCUPIED  (boards {sorted(moving)}, score {ev['peak_score']})", flush=True)
                record(http, ev, now, out)
            elif occupied and now - last_motion >= args.hold:
                occupied = False
                ev = {"event": "occupied_end", "time": iso(last_motion), "started": iso(since),
                      "duration_s": round(last_motion - since, 1), "nodes": sorted(nodes_seen),
                      "peak_score": round(max(scores), 3), "mean_score": round(float(np.mean(scores)), 3)}
                print(f"{iso(now)}  vacant    (visit lasted {ev['duration_s']:.0f} s, last movement {ev['time'][11:19]})", flush=True)
                record(http, ev, last_motion, out)
    except KeyboardInterrupt:
        pass
    if occupied:   # do not leave a visit open in the log when the logger stops
        now = time.time()
        ev = {"event": "logger_stopped", "time": iso(now), "started": iso(since), "duration_s": round(now - since, 1),
              "nodes": sorted(nodes_seen), "peak_score": round(max(scores), 3), "mean_score": round(float(np.mean(scores)), 3)}
        print(f"{iso(now)}  logger stopped while occupied (visit so far {ev['duration_s']:.0f} s)", flush=True)
        record(http, ev, now, out)


def stored_events(http: httpx.Client) -> list[dict]:
    """All occupancy events on the Seed, oldest first, read back from the store's metadata."""
    out = []
    for v in http.get("/sync/delta").json().get("vectors", []):
        meta = {m["field_id"]: m["value"].get("String") for m in v.get("metadata", [])}
        if meta.get(FIELD_KIND) == KIND and meta.get(FIELD_EVENT):
            out.append({"id": v["id"], "event_json": meta[FIELD_EVENT], "event": json.loads(meta[FIELD_EVENT])})
    return sorted(out, key=lambda e: e["id"])


def read(args) -> None:
    http = seed()
    evs = stored_events(http)
    st = http.get("/store/status").json()
    print(f"{len(evs)} occupancy events on the Seed (store: {st['total_vectors']} vectors, epoch {st['epoch']}, "
          f"witness chain {st['witness_chain_length']})")
    for e in evs:
        ev = e["event"]
        extra = f"  duration {ev['duration_s']:.0f} s, mean score {ev['mean_score']}" if "duration_s" in ev else ""
        print(f"  {ev['time']}  {ev['event']:<15} boards {ev['nodes']}  peak {ev['peak_score']}{extra}")


def verify(args) -> None:
    http = seed()
    chain = http.post("/witness/verify").json()
    print(f"Witness chain: verified={chain.get('verified')}, length {chain.get('chain_length')}, {chain.get('note') or chain.get('error')}")
    on_seed = {e["id"]: e["event_json"] for e in stored_events(http)}
    ok = bad = missing = 0
    for line in open(args.out):
        rec = json.loads(line)
        if not rec.get("stored"):
            continue
        valid = http.post("/custody/verify", json={"data": rec["event_json"], "signature": rec["signature"]}).json().get("valid")
        same = on_seed.get(rec["id"]) == rec["event_json"]
        ok += bool(valid and same)
        bad += not valid
        missing += bool(valid and not same)
    print(f"Local file {args.out}: {ok} events with a valid Seed signature and an identical copy on the Seed; "
          f"{bad} with an invalid signature; {missing} signed but not found unchanged on the Seed.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=5006)
    ap.add_argument("--hold", type=float, default=60, help="seconds without movement before the room counts as vacant")
    ap.add_argument("--confirm", type=int, default=2, help="consecutive seconds of movement needed to start a visit")
    ap.add_argument("--on", type=float, default=0.10, help="motion score above this counts as movement")
    ap.add_argument("--seconds", type=float, default=0, help="stop after this long (0 = until Ctrl-C)")
    ap.add_argument("--out", default="occupancy_log.jsonl", help="local copy of events with signatures")
    ap.add_argument("--calibrate", type=float, default=0,
                    help="first measure each board's quiet level for this many seconds (room empty) and set thresholds from it")
    ap.add_argument("--dry-run", action="store_true", help="do not write to the Seed")
    ap.add_argument("--trace", help="also write the per-second motion score of every board to this CSV file")
    ap.add_argument("--read", action="store_true", help="print the log stored on the Seed and exit")
    ap.add_argument("--verify", action="store_true", help="check signatures and the witness chain, then exit")
    a = ap.parse_args()
    (read if a.read else verify if a.verify else run)(a)
