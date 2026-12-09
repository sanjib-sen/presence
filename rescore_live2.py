"""Score the re-analysis of the live session of 8 December (live2), replayed in two parts with corrected calibrations.

    uv run rescore_live2.py

Why: in the live run the calibration started while the experimenter was still leaving, so the empty room read as
occupied. The recorded packets were replayed (replay_live.py) with a calibration made from a clean empty-room
stretch of the same recording: part a (live2ra) uses the stretch 70 to 125 s after the first key press, part b
(live2rb) the stretch 25 to 75 s after the experimenter left the second time.
Truth (events/live2r/*.labels.csv): the key presses, except that
  - "empty" counts only inside those two clean stretches and the last time outside,
  - a board on which a fault was caused counts as faulty from that key press to the end (its readings never came back),
  - board 4 (no antenna, -82 dBm) is faulty for the whole session.
Writes events/live/live2_reanalysis.json.
"""

import collections
import json
import os
import sys

sys.argv = sys.argv[:1]
import live_common as lc
import live_score as ls

rows = []
for part in ("live2ra", "live2rb"):
    base = os.path.join(lc.LIVE_DIR, part)
    segs, faults = ls.load_labels(base + ".labels.csv")
    with open(base + ".diagnoses.jsonl") as f:
        for r in map(json.loads, f):
            r["part"] = part
            r["truth"], r["why"] = ls.truth_of(r, segs, faults, {"4"})
            r["fault_key"] = r["truth"] == "faulty_hardware" and r["node"] != 4
            rows.append(r)


def cause(r, m):
    if m == "agent":
        a = (r.get("agent") or {}).get("answer") or {}
        return a.get("cause") if a.get("cause") in ls.CAUSES else "unknown"
    return r[m]["cause"]


def blamed(r, m):
    if m == "agent":
        return ((r.get("agent") or {}).get("answer") or {}).get("node_faulty") is True
    return r[m]["node_faulty"] is True


# The empty-room run made afterwards (empty1): a live run, not a replay. Its last minute is left out, because the
# readings rose about 50 s before the "I am back" key press (records 150 and later).
base = os.path.join(lc.LIVE_DIR, "empty1")
segs, faults = ls.load_labels(base + ".labels.csv")
with open(base + ".diagnoses.jsonl") as f:
    for r in map(json.loads, f):
        r["part"] = "empty1"
        r["truth"], r["why"] = ls.truth_of(r, segs, faults, {"4"})
        if r["seq"] + 3 >= 150:
            r["truth"], r["why"] = None, "last minute of the empty-room run (the experimenter was coming back)"
        r["fault_key"] = False
        rows.append(r)

scored = [r for r in rows if r["truth"] and "rule" in r]
print(f"{len(rows)} investigations, {len(scored)} scored; not scored:", dict(collections.Counter(r["why"] for r in rows if not r["truth"])))
groups = {"all": scored, "board 4 (no antenna)": [r for r in scored if r["node"] == 4],
          "faults caused on boards 1-3": [r for r in scored if r["fault_key"]],
          "healthy boards": [r for r in scored if r["truth"] != "faulty_hardware"],
          "replayed session only": [r for r in scored if r["part"] != "empty1"],
          "empty-room run only (live)": [r for r in scored if r["part"] == "empty1"]}
out = {"investigations": len(rows), "scored": len(scored), "groups": {}}
M = ("rule", "policy", "agent")
for g, sel in groups.items():
    out["groups"][g] = {"n": len(sel), **{m: sum(cause(r, m) == r["truth"] for r in sel) for m in M}}
    print(f"{g:30s} n={len(sel):3d}  " + "  ".join(f"{m} {out['groups'][g][m]}" for m in M))
out["by_cause"] = {}
for c in ls.CAUSES:
    sel = [r for r in scored if r["truth"] == c]
    if sel:
        out["by_cause"][c] = {"n": len(sel), **{m: sum(cause(r, m) == c for r in sel) for m in M}}
        print(f"  {c:18s} n={len(sel):3d}  " + "  ".join(f"{m} {out['by_cause'][c][m]}" for m in M))
fine = [r for r in scored if r["truth"] not in ls.FAULTY]
faulty = [r for r in scored if r["truth"] in ls.FAULTY]
out["blame"] = {m: {"faults_found": sum(blamed(r, m) for r in faulty), "of_faulty": len(faulty),
                    "fine_blamed": sum(blamed(r, m) for r in fine), "of_fine": len(fine)} for m in M}
print("blame:", out["blame"])
out["confusion"] = {m: {t: dict(collections.Counter(cause(r, m) for r in scored if r["truth"] == t)) for t in out["by_cause"]} for m in M}
print("confusion:", json.dumps(out["confusion"]))
ag = [r for r in rows if (r.get("agent") or {}).get("answer")]
out["agent"] = {"n": len(ag), "seconds_mean": ls.mean(r["agent"]["secs"] for r in ag),
                "seconds_max": round(max(r["agent"]["secs"] for r in ag), 1),
                "tool_calls_mean": ls.mean(len(r["agent"]["calls"]) for r in ag),
                "waited": sum(any(c["tool"] == "request_observation_window" and c["arg"] is None for c in r["agent"]["calls"]) for r in ag),
                "unsupported": sum(bool(r["agent"].get("unsupported")) for r in ag),
                "unknown": sum(cause(r, "agent") == "unknown" for r in ag),
                "cost": round(sum(r["agent"].get("cost") or 0 for r in ag), 2)}
out["calls_mean"] = {"rule": ls.mean(r["rule"]["calls"] for r in scored), "policy": ls.mean(r["policy"]["calls"] for r in scored),
                     "agent": ls.mean(len(r["agent"]["calls"]) for r in scored if r.get("agent", {}).get("answer"))}
out["seconds_mean"] = {"rule": ls.mean(r["rule"]["secs"] for r in scored), "policy": ls.mean(r["policy"]["secs"] for r in scored),
                       "agent": ls.mean(r["agent"]["secs"] for r in scored if r.get("agent", {}).get("answer"))}
print("agent:", out["agent"], "\ncalls:", out["calls_mean"], "\nseconds:", out["seconds_mean"])
ok = {m: [cause(r, m) == r["truth"] for r in scored] for m in M}
out["mcnemar"] = {}
for a, b in (("rule", "agent"), ("rule", "policy"), ("agent", "policy")):
    n01, n10, p = ls.mcnemar(ok[a], ok[b])
    out["mcnemar"][f"{a} vs {b}"] = [n01, n10, round(p, 4)]
    print(f"only {a} right {n01} | only {b} right {n10} | luck {p:.4f}")
with open(os.path.join(lc.LIVE_DIR, "live2_reanalysis.json"), "w") as f:
    json.dump(out, f, indent=1)
