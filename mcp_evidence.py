"""MCP server: lets an AI agent retrieve, inspect and verify the Seed's signed records.

    uv run --with "mcp<2" --with cryptography mcp_evidence.py          (speaks MCP on stdin/stdout)

Environment: SENSING_RUN (default events/seed/seed1), SENSING_PUBKEY (default <run dir>/receiver_public_key.hex).
The public key is read once at start and never taken from the records themselves.

Tools
  list_recording()                   what period the records cover
  get_events(start, seconds)         the records that cover a time interval
  inspect_evidence(seq)              re-check the saved packets behind one record
  verify_records()                   re-check every record's signature, hash and chain link
  was_occupied(start, seconds)       the full answer, refused if any check fails
"""

import io
import os
import time

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from mcp.server.fastmcp import FastMCP

import evidence_query as eq

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.environ.get("SENSING_RUN", os.path.join(HERE, "events/seed/seed1"))
PUBKEY = os.environ.get("SENSING_PUBKEY", os.path.join(os.path.dirname(RUN), "receiver_public_key.hex"))
PUB = Ed25519PublicKey.from_public_bytes(bytes.fromhex(open(PUBKEY).read().strip()))
KEYS = {int(f[4:-4]): bytes.fromhex(open(os.path.join(eq.KEY_DIR, f)).read().strip())
        for f in sorted(os.listdir(eq.KEY_DIR)) if f.startswith("node") and f.endswith(".key")}

mcp = FastMCP("sensing-evidence")


def _t(s):
    return time.mktime(time.strptime(s, "%Y-%m-%d %H:%M:%S"))


def _stamp(t):
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(t))


def _brief(e):
    return {"seq": e["seq"], "from": _stamp(e["t_start"]), "to": _stamp(e["t_end"]), "decision": e["decision"],
            "board_scores_p": {n: v["p"] for n, v in e["nodes"].items()},
            "frames_per_board": {n: v["frames"] for n, v in e["nodes"].items()},
            "boards_left_out": e["excluded"], "packets_rejected": e["rejected"],
            "packets_saved": e["evidence"]["packets"], "evidence_sha256": e["evidence"]["sha256"],
            "model": e["model"], "calibration": e["calibration"], "policy": e["policy"]}


@mcp.tool()
def list_recording() -> dict:
    """Say what period the signed records cover and how many there are. Call this first to learn the valid times."""
    ev = eq.load(RUN)
    return {"records": len(ev), "from": _stamp(ev[0]["t_start"]), "to": _stamp(ev[-1]["t_end"]),
            "seconds_per_record": 2, "time_format": "YYYY-MM-DD HH:MM:SS (local time)"}


@mcp.tool()
def get_events(start: str, seconds: float = 30) -> dict:
    """Return the signed records that cover the interval starting at `start` (YYYY-MM-DD HH:MM:SS, local time)
    and lasting `seconds`. Each record is one 2-second decision by the Seed. Not yet verified: use
    verify_records and inspect_evidence, or was_occupied, before trusting them."""
    t0 = _t(start)
    sel, gap = eq.retrieve_events(eq.load(RUN), t0, t0 + seconds)
    return {"records": [_brief(e) for e in sel], "seconds_not_covered": round(gap, 1)}


@mcp.tool()
def inspect_evidence(seq: int) -> dict:
    """Re-check the saved packets behind record number `seq`: do they still match the record's digest, is every
    packet correctly signed by the board it claims to come from, and does it answer the right challenge?"""
    ev = eq.load(RUN)
    if not 0 <= seq < len(ev):
        return {"error": f"no record {seq}; valid numbers are 0 to {len(ev) - 1}"}
    per_node, problems = eq.inspect_evidence(RUN, ev[seq], KEYS)
    return {"seq": seq, "packets_ok_per_board": {str(n): c for n, c in sorted(per_node.items())},
            "problems": problems, "evidence_ok": not problems}


@mcp.tool()
def verify_records() -> dict:
    """Re-check every record: the Seed's signature (with the pinned public key), the hash, and the link to the
    previous record. Any edited, deleted or reordered record shows up as a problem."""
    ev = eq.load(RUN)
    fails = eq.verify_chain(ev, PUB)
    return {"records_checked": len(ev), "problems": fails[:10], "problem_count": len(fails), "records_ok": not fails}


@mcp.tool()
def was_occupied(start: str, seconds: float = 30) -> dict:
    """Answer "was the room occupied in this interval, and what evidence supports that?". Runs all checks
    (records, coverage, saved packets). The verdict is "cannot be verified" if any check fails.
    `start` is local time, YYYY-MM-DD HH:MM:SS."""
    t0 = _t(start)
    buf = io.StringIO()
    res = eq.answer(RUN, PUB, KEYS, t0, t0 + seconds, out=lambda s: buf.write(s + "\n"))
    res["report"] = buf.getvalue()
    return res


if __name__ == "__main__":
    mcp.run()
