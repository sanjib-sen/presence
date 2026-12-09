"""Independently verify a receiver's signed event chain.

    uv run --with cryptography verify_events.py events/run1 --pubkey <hex or path to pinned key>

Checks, for every event: the Ed25519 signature under the PINNED public key (never a key
shipped with the records), the event hash, the link to the previous event, sequence
continuity, and that the evidence bytes on disk still hash to what the event recorded.
With --checkpoint SEQ:HASH it also checks the chain still contains that earlier checkpoint
(so an older or rewritten log cannot be substituted).
Prints a summary and every failure; exits 1 if anything fails.
"""

import argparse
import collections
import hashlib
import json
import os
import sys

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run", help="path without extension, e.g. events/run1")
    ap.add_argument("--pubkey", required=True, help="pinned receiver public key: hex, or a file holding it")
    ap.add_argument("--checkpoint", help="SEQ:HASH recorded earlier on this laptop")
    args = ap.parse_args()

    pk_hex = open(args.pubkey).read().strip() if os.path.exists(args.pubkey) else args.pubkey
    pub = Ed25519PublicKey.from_public_bytes(bytes.fromhex(pk_hex))
    evid_path = args.run + ".evidence.bin"
    evid = open(evid_path, "rb").read() if os.path.exists(evid_path) else None

    fails, decisions, prev, n, count = [], collections.Counter(), "0" * 64, 0, 0
    hashes = {}
    with open(args.run + ".events.jsonl") as f:
        for line_no, line in enumerate(f, 1):
            ev = json.loads(line)
            sig, h = bytes.fromhex(ev.pop("sig")), ev.pop("hash")
            body = canonical(ev)
            where = f"line {line_no} (seq {ev.get('seq')})"
            try:
                pub.verify(sig, body)
            except InvalidSignature:
                fails.append(f"{where}: BAD SIGNATURE")
            if hashlib.sha256(body).hexdigest() != h:
                fails.append(f"{where}: hash does not match content")
            if ev["seq"] != n:
                fails.append(f"{where}: sequence gap (expected {n})")
            if ev["prev_hash"] != prev:
                fails.append(f"{where}: chain broken (prev_hash does not match the previous event)")
            e = ev["evidence"]
            if evid is None:
                fails.append(f"{where}: evidence file missing")
            elif hashlib.sha256(evid[e["offset"]:e["offset"] + e["length"]]).hexdigest() != e["sha256"]:
                fails.append(f"{where}: evidence bytes changed or missing")
            hashes[ev["seq"]] = h
            decisions[ev["decision"]] += 1
            count += 1
            prev, n = h, ev["seq"] + 1          # resynchronise after a gap: report it once

    if args.checkpoint:
        seq, ch = args.checkpoint.split(":")
        if hashes.get(int(seq)) != ch:
            fails.append(f"checkpoint {seq} not found with that hash: log replaced or rewritten")

    print(f"{count} events, decisions {dict(decisions)}, last {n - 1}:{prev}")
    print("verified OK" if not fails else f"{len(fails)} FAILURE(S):")
    for x in fails[:30]:
        print("  " + x)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
