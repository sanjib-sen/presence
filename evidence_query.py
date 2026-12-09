"""Answer "was the room occupied between time A and time B, and what evidence supports that?"
from the Seed's signed records, checking everything again on the laptop.

    uv run --with cryptography evidence_query.py events/seed/seed1 \
        --pubkey events/seed/receiver_public_key.hex --from "2026-12-07 22:43:15" --seconds 30

It does three things, which are also the three tools an AI agent would get:
  verify_chain()      every record: signature under the pinned Seed key, hash, link to the previous record
  retrieve_events()   the records that cover the asked time interval, and whether any are missing
  inspect_evidence()  for each of those records: do the saved packets still match the record's digest,
                      and is every packet correctly signed by the board it claims to come from
The answer is refused ("cannot be verified") if any of these checks fails.
A valid answer still only says what the sensors and the decision rule reported. It is not proof that a person was there.
"""

import argparse
import collections
import hashlib
import hmac
import json
import os
import struct
import sys
import time

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

TRAILER = 72
WINDOW_S = 2.0
KEY_DIR = os.path.expanduser("~/.config/cognitum-sensing/keys")


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()


def clock(t):
    return time.strftime("%H:%M:%S", time.localtime(t))


def load(run):
    with open(run + ".events.jsonl") as f:
        return [json.loads(l) for l in f]


def verify_chain(events, pub):
    """Check every record. Returns a list of problems (empty = all good)."""
    fails, prev = [], "0" * 64
    for i, full in enumerate(events):
        ev = dict(full)
        sig, h = bytes.fromhex(ev.pop("sig")), ev.pop("hash")
        body = canonical(ev)
        try:
            pub.verify(sig, body)
        except InvalidSignature:
            fails.append(f"record {ev.get('seq')}: signature is not from the Seed's key")
        if hashlib.sha256(body).hexdigest() != h:
            fails.append(f"record {ev.get('seq')}: content does not match its hash")
        if ev.get("seq") != i:
            fails.append(f"record at position {i} has number {ev.get('seq')}: a record is missing or out of order")
        if ev.get("prev_hash") != prev:
            fails.append(f"record {ev.get('seq')}: link to the previous record is broken")
        prev = h
    return fails


def retrieve_events(events, t0, t1):
    """Records whose 2-second window overlaps [t0, t1), plus the seconds inside the interval that no record covers."""
    sel = [e for e in events if e["t_end"] > t0 and e["t_start"] < t1]
    covered = sum(min(e["t_end"], t1) - max(e["t_start"], t0) for e in sel)
    return sel, max(0.0, (t1 - t0) - covered)


def inspect_evidence(run, ev, keys):
    """Re-check the packets behind one record. Returns per-board packet counts and a list of problems."""
    e, problems, per_node = ev["evidence"], [], collections.Counter()
    with open(run + ".evidence.bin", "rb") as f:
        f.seek(e["offset"])
        blob = f.read(e["length"])
    if hashlib.sha256(blob).hexdigest() != e["sha256"]:
        return per_node, [f"record {ev['seq']}: saved packets do not match the record's digest"]
    pos, n = 0, 0
    while pos < len(blob):
        t, ln = struct.unpack_from("<dH", blob, pos)
        pkt = blob[pos + 10:pos + 10 + ln]
        pos += 10 + ln
        n += 1
        tr = pkt[-TRAILER:]
        node = tr[4]
        key = keys.get(node)
        if key is None or not hmac.compare_digest(hmac.new(key, pkt[:-TRAILER] + tr[:40], hashlib.sha256).digest(), tr[40:]):
            problems.append(f"record {ev['seq']}: a packet is not correctly signed by board {node}")
            continue
        if tr[16:32].hex() != ev["challenge_nonce"]:
            problems.append(f"record {ev['seq']}: a packet from board {node} answers a different challenge (not fresh)")
            continue
        if not (ev["t_start"] - 0.01 <= t <= ev["t_end"] + WINDOW_S + 0.5):
            problems.append(f"record {ev['seq']}: a packet from board {node} arrived outside the allowed time")
            continue
        per_node[node] += 1
    if n != e["packets"]:
        problems.append(f"record {ev['seq']}: {n} packets saved but the record says {e['packets']}")
    return per_node, problems


def answer(run, pub, keys, t0, t1, out=print):
    events = load(run)
    out(f"Question: was the room occupied from {clock(t0)} to {clock(t1)} ({t1 - t0:.0f} seconds)?")
    out(f"Records on file: {len(events)}, covering {clock(events[0]['t_start'])} to {clock(events[-1]['t_end'])}")

    chain = verify_chain(events, pub)
    out(f"\n1. Record check (all {len(events)} records): " + ("signatures, hashes and links are all correct" if not chain else f"{len(chain)} PROBLEM(S)"))
    for c in chain[:5]:
        out("     " + c)

    sel, gap = retrieve_events(events, t0, t1)
    out(f"2. Records covering the interval: {len(sel)} (numbers {sel[0]['seq']} to {sel[-1]['seq']})" if sel else "2. Records covering the interval: none")
    if gap > 0.5:
        out(f"     {gap:.1f} seconds of the interval are not covered by any record")

    out("3. Evidence behind each record:")
    out("     rec   time      decision   board scores p                 packets re-checked (per board)   rejected at the time")
    ev_problems, total_pk = [], collections.Counter()
    for ev in sel:
        per_node, probs = inspect_evidence(run, ev, keys)
        ev_problems += probs
        total_pk.update(per_node)
        scores = "  ".join(f"n{n}={v['p']:.2f}" for n, v in sorted(ev["nodes"].items()))
        pk = "  ".join(f"n{n}:{c}" for n, c in sorted(per_node.items()))
        out(f"     {ev['seq']:3d}   {clock(ev['t_start'])}  {ev['decision']:9s}  {scores:29s}  {pk:31s}  {ev['rejected'] or '-'}")
    out("     " + (f"all {sum(total_pk.values())} packets match their record's digest, carry a valid board signature and the right challenge"
                   if not ev_problems else f"{len(ev_problems)} PROBLEM(S)"))
    for p in ev_problems[:5]:
        out("     " + p)

    dec = collections.Counter(e["decision"] for e in sel)
    boards = sorted({n for e in sel for n in e["nodes"]})
    ex = collections.defaultdict(collections.Counter)
    for e in sel:
        for n, why in e["excluded"].items():
            ex[n][why.split(" (")[0]] += 1
    excluded = [f"node {n} in {sum(c.values())} of {len(sel)} records ({', '.join(c)})" for n, c in sorted(ex.items())]
    versions = sorted({(e["model"], e["calibration"], e["policy"]) for e in sel})
    rejected = collections.Counter()
    for e in sel:
        rejected.update(e["rejected"])
    out("\nAnswer:")
    if chain or ev_problems or not sel or gap > 0.5:
        verdict = "cannot be verified"
        out("  CANNOT BE VERIFIED. The records or their evidence failed a check, or do not cover the whole interval.")
    else:
        occ = dec.get("occupied", 0)
        if occ == len(sel):
            verdict = "occupied"
            out(f"  OCCUPIED for the whole interval: all {len(sel)} records say \"occupied\".")
        elif occ == 0 and dec.get("empty", 0) == len(sel):
            verdict = "empty"
            out(f"  EMPTY for the whole interval: all {len(sel)} records say \"empty\".")
        elif occ == 0:
            verdict = "not occupied"
            out(f"  NOT OCCUPIED in any record: {dict(dec)} out of {len(sel)} records. "
                "\"unknown\" means the Seed did not have enough agreement to say \"empty\".")
        else:
            verdict = "mixed"
            out(f"  MIXED: {dict(dec)} out of {len(sel)} records. The records do not support one answer for the whole interval.")
        out(f"  Boards that contributed: {', '.join('node ' + b for b in boards) or 'none'}. Left out: {', '.join(excluded) or 'none'}.")
        out(f"  Packets rejected by the Seed during the interval: {dict(rejected) or 'none'}.")
        for m, c, p in versions:
            out(f"  Decision method: model \"{m}\", calibration {c}, policy \"{p}\".")
        out("  What this proves: the records are the Seed's own, unchanged and complete, and the packets behind them came from our boards and were fresh.")
        out("  What it does not prove: that the decision is right. It is the sensors' reading, not a camera.")
    return {"verdict": verdict, "records": len(sel), "decisions": dict(dec), "chain_problems": len(chain),
            "evidence_problems": len(ev_problems), "packets_checked": sum(total_pk.values()), "uncovered_seconds": round(gap, 1)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run", help="path without extension, e.g. events/seed/seed1")
    ap.add_argument("--pubkey", required=True, help="the Seed's public key: hex, or a file holding it")
    ap.add_argument("--from", dest="start", required=True, help='local time, "YYYY-MM-DD HH:MM:SS"')
    ap.add_argument("--seconds", type=float, default=30)
    args = ap.parse_args()
    pk_hex = open(args.pubkey).read().strip() if os.path.exists(args.pubkey) else args.pubkey
    pub = Ed25519PublicKey.from_public_bytes(bytes.fromhex(pk_hex))
    keys = {}
    for f in sorted(os.listdir(KEY_DIR)):
        if f.startswith("node") and f.endswith(".key"):
            with open(os.path.join(KEY_DIR, f)) as fh:
                keys[int(f[4:-4])] = bytes.fromhex(fh.read().strip())
    t0 = time.mktime(time.strptime(args.start, "%Y-%m-%d %H:%M:%S"))
    res = answer(args.run, pub, keys, t0, t0 + args.seconds)
    print("\n" + json.dumps(res))
    sys.exit(0 if res["verdict"] != "cannot be verified" else 1)


if __name__ == "__main__":
    main()
