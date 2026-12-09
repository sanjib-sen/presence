"""Score a live session: fetch the Seed's files, verify the signed records, and compare the three methods.

    uv run --with cryptography live_score.py --name live2 [--faulty 4] [--no-fetch]

Truth for each investigated board comes only from what the experimenter pressed during the session
(labels: e empty, s still, m moving, t transition, 1-9 fault on that board) and from --faulty (boards known
to be broken for the whole session, for example a board without antenna). It never comes from a method's answer.
The rules are the ones used for the recorded test cases (fault_episodes.natural_truth):
  board marked faulty                          -> faulty_hardware
  the only board above 0.5, person in the room -> real_person
  the only board above 0.5, room empty         -> transient_noise
  quiet while 2+ others are high, person in    -> not_in_view
  anything else, or a label change inside the six readings (t-2 .. t+3) -> not scored
Writes events/live/<name>.live_summary.json.
"""

import argparse
import collections
import csv
import json
import os
import subprocess
import sys
from math import comb

import live_common as lc

CAUSES = ["real_person", "not_in_view", "transient_noise", "faulty_hardware", "stuck_or_replayed", "false_report"]
FAULTY = {"faulty_hardware", "stuck_or_replayed", "false_report"}
MARGIN = 3.0          # seconds around a key press that are not trusted (as in the recorded test)


def fetch(name):
    base = f"{lc.SEED_DIR}/events/" if lc.SEED == "local" else f"{lc.SEED}:{lc.SEED_DIR}/events/"
    files = [f"{base}{name}.{ext}" for ext in ("events.jsonl", "evidence.bin", "labels.csv")]
    r = subprocess.run((["cp"] if lc.SEED == "local" else ["scp", "-q"]) + files + [lc.LIVE_DIR + "/"], capture_output=True, text=True)
    if r.returncode:
        print("fetch:", r.stderr.strip()[:300])


def load_labels(path):
    """-> (presence segments [(from, to, label)], fault periods {board: [(from, to)]})."""
    if not os.path.exists(path):
        return [], {}
    with open(path) as f:
        marks = [(float(r["time"]), r["label"]) for r in csv.DictReader(f)]
    end = marks[-1][0] if marks else 0
    pres = [(t, l) for t, l in marks if not l.startswith("fault")]
    segs = []
    for (t0, a), (t1, b) in zip(pres, pres[1:]):
        lab = "empty" if a == "transition" and b == "transition" else a      # leaving ... coming back = empty room
        if lab in ("empty", "still", "moving"):
            segs.append((t0 + MARGIN, t1 - MARGIN, lab))
    faults, on = collections.defaultdict(list), {}
    for t, l in marks:
        if l.startswith("fault"):
            node, state = l[5:].split(":")
            if state == "on":
                on[node] = t
            elif node in on:
                faults[node].append((on.pop(node), t))
    for node, t in on.items():
        faults[node].append((t, end))
    return segs, faults


def truth_of(row, segs, faults, always_faulty, known=()):
    """(cause or None, why not scored)."""
    ep = row.get("episode")
    if ep is None:
        return None, "the next readings did not arrive"
    a, b = ep["windows"][0]["t"], ep["windows"][-1]["t"] + 2.0
    node = str(row["node"])
    in_fault = [f for f in faults.get(node, []) if f[0] < b and a < f[1]]
    for n, f0, f1, c in known:
        if n == node and f0 <= a and b <= f1:
            return c, None
    if node in always_faulty or any(f[0] <= a and b <= f[1] + MARGIN for f in in_fault):
        return "faulty_hardware", None
    if in_fault:
        return None, "a fault key was pressed inside the six readings"
    lab = next((l for s, e, l in segs if s <= a and b <= e), None)
    if lab is None:
        return None, "no steady label over the six readings"
    present = lab in ("still", "moving")
    if row["flag"] == "lone":
        return ("real_person" if present else "transient_noise"), None
    if row["flag"] == "silent" and present:
        return "not_in_view", None
    return None, f"flag '{row['flag']}' with label '{lab}' has no defined truth"


def mcnemar(a, b):
    n01 = sum(x and not y for x, y in zip(a, b))
    n10 = sum(y and not x for x, y in zip(a, b))
    n, k = n01 + n10, min(n01, n10)
    return n01, n10, (min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n) if n else 1.0)


def mean(xs):
    xs = list(xs)
    return round(sum(xs) / len(xs), 2) if xs else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True)
    ap.add_argument("--faulty", type=int, nargs="*", default=[], help="boards known to be broken for the whole session")
    ap.add_argument("--known", nargs="*", default=[], metavar="BOARD:FROM:TO:CAUSE",
                    help="a cause known independently of the data, for one board between two times (seconds, clock of the records)")
    ap.add_argument("--no-fetch", action="store_true", help="do not copy the files from the Seed again")
    ap.add_argument("--pubkey", default=os.path.join(os.path.dirname(lc.LIVE_DIR), "seed", "receiver_public_key.hex"))
    args = ap.parse_args()
    base = os.path.join(lc.LIVE_DIR, args.name)
    if not args.no_fetch:
        fetch(args.name)

    print("== 1. Are the signed records intact? ==")
    v = subprocess.run([sys.executable, os.path.join(os.path.dirname(lc.LIVE_DIR), "..", "verify_events.py"), base,
                        "--pubkey", args.pubkey], capture_output=True, text=True)
    print("  " + (v.stdout.strip().splitlines() or [v.stderr.strip()[:300]])[-1])
    verified = v.returncode == 0

    events = lc.read_events(base + ".events.jsonl")
    fast = [e for e in events.values() if e.get("fast_asked")]
    fast_stats = {}
    if fast:
        print("\n== 2. Fast sampling ==")
        norm = collections.defaultdict(list)
        for e in events.values():
            for n, x in e["nodes"].items():
                if int(n) not in e.get("fast_asked", []):
                    norm[n].append(x["frames"])
        for n in sorted({str(n) for e in fast for n in e["fast_asked"]}):
            fr = [e["nodes"][n]["frames"] for e in fast if int(n) in e["fast_asked"] and n in e["nodes"]]
            pk = sum(e["health"][n]["packets"] for e in fast if int(n) in e["fast_asked"])
            fp = sum(e["health"][n]["fast_packets"] for e in fast if int(n) in e["fast_asked"])
            halves = [h for e in fast if int(n) in e["fast_asked"] for h in e["health"][n].get("half", [])]
            fast_stats[n] = {"windows": len(fr), "router_frames_per_window_fast": mean(fr),
                             "router_frames_per_window_normal": mean(norm[n]), "packets": pk, "packets_marked_fast": fp,
                             "one_second_readings": len(halves), "usable_one_second_readings": sum(h["p"] is not None for h in halves)}
            s = fast_stats[n]
            print(f"  board {n}: {s['windows']} fast windows; router frames per 2 s: {s['router_frames_per_window_fast']} fast "
                  f"against {s['router_frames_per_window_normal']} normal; the board marked {fp} of {pk} packets as fast; "
                  f"{s['usable_one_second_readings']} of {s['one_second_readings']} one-second readings usable")

    rows = []
    if os.path.exists(base + ".diagnoses.jsonl"):
        with open(base + ".diagnoses.jsonl") as f:
            rows = [json.loads(l) for l in f]
    segs, faults = load_labels(base + ".labels.csv")
    always = {str(n) for n in args.faulty}
    known = [(k.split(":")[0], float(k.split(":")[1]), float(k.split(":")[2]), k.split(":")[3]) for k in args.known]
    print(f"\n== 3. Investigations: {len(rows)} ==")
    if not segs and not always:
        print("  no labels found: the methods cannot be scored, only compared with each other")
    scored, skipped = [], collections.Counter()
    for r in rows:
        t, why = truth_of(r, segs, faults, always, known)
        r["truth"] = t
        if t is None:
            skipped[why] += 1
        elif "rule" in r:
            scored.append(r)
    for why, n in skipped.items():
        print(f"  not scored: {n}  ({why})")

    def cause(r, m):
        if m == "agent":
            a = (r.get("agent") or {}).get("answer") or {}
            return a.get("cause") if a.get("cause") in CAUSES else "unknown"
        return r[m]["cause"]

    def blamed(r, m):
        if m == "agent":
            return ((r.get("agent") or {}).get("answer") or {}).get("node_faulty") is True
        return r[m]["node_faulty"] is True

    methods = ["rule", "policy"] + (["agent"] if any("agent" in r for r in rows) else [])
    summary = {"name": args.name, "records": len(events), "records_verified": verified, "fast_sampling": fast_stats,
               "investigations": len(rows), "scored": len(scored), "not_scored": dict(skipped), "methods": {}}
    with_agent = [r for r in rows if (r.get("agent") or {}).get("answer")]
    if with_agent:
        calls = [len(r["agent"]["calls"]) for r in with_agent]
        tools = collections.Counter(c["tool"] for r in with_agent for c in r["agent"]["calls"])
        used_fast = [r for r in with_agent if any(c["tool"] == "request_fast_sampling" and c.get("granted") for c in r["agent"]["calls"])]
        summary["agent_all_investigations"] = {
            "n": len(with_agent), "seconds_mean": mean(r["agent"]["secs"] for r in with_agent),
            "seconds_max": round(max(r["agent"]["secs"] for r in with_agent), 1), "tool_calls_mean": mean(calls),
            "tools": dict(tools), "waited": sum(any(c["tool"] == "request_observation_window" and c["arg"] is None for c in r["agent"]["calls"]) for r in with_agent),
            "used_fast_sampling": len(used_fast), "unsupported_conclusions": sum(bool(r["agent"].get("unsupported")) for r in with_agent),
            "answered_unknown": sum(cause(r, "agent") == "unknown" for r in with_agent),
            "cost_total": round(sum(r["agent"].get("cost") or 0 for r in with_agent), 2)}
        print("  agent, all investigations:", json.dumps(summary["agent_all_investigations"]))
    agree = collections.Counter((cause(r, "rule"), cause(r, "agent")) for r in with_agent if "rule" in r)
    if agree:
        same = sum(n for (a, b), n in agree.items() if a == b)
        summary["rule_and_agent_same_answer"] = [same, sum(agree.values())]
        print(f"  rule and agent gave the same cause in {same} of {sum(agree.values())}")

    if scored:
        n = len(scored)
        print(f"\n== 4. Right cause, of {n} scored investigations ==")
        ok = {}
        for m in methods:
            sel = [r for r in scored if m != "agent" or (r.get("agent") or {}).get("answer")]
            ok[m] = [cause(r, m) == r["truth"] for r in scored]
            faulty = [r for r in scored if r["truth"] in FAULTY]
            fine = [r for r in scored if r["truth"] not in FAULTY]
            summary["methods"][m] = {
                "right": sum(ok[m]), "of": n, "unknown": sum(cause(r, m) == "unknown" for r in scored),
                "by_cause": {c: [sum(cause(r, m) == c for r in scored if r["truth"] == c), sum(r["truth"] == c for r in scored)]
                             for c in CAUSES if any(r["truth"] == c for r in scored)},
                "faults_found": [sum(blamed(r, m) for r in faulty), len(faulty)],
                "fine_boards_blamed": [sum(blamed(r, m) for r in fine), len(fine)],
                "tool_calls_mean": mean(len(r["agent"]["calls"]) if m == "agent" else r[m]["calls"] for r in sel),
                "seconds_mean": mean(r["agent"]["secs"] if m == "agent" else r[m]["secs"] for r in sel)}
            s = summary["methods"][m]
            print(f"  {m:7s} right {s['right']:3d} of {n}   unknown {s['unknown']:2d}   faults found {s['faults_found'][0]}/{s['faults_found'][1]}"
                  f"   fine boards blamed {s['fine_boards_blamed'][0]}/{s['fine_boards_blamed'][1]}   calls {s['tool_calls_mean']}   seconds {s['seconds_mean']}")
            print("          by cause: " + "  ".join(f"{c} {a}/{b}" for c, (a, b) in s["by_cause"].items()))
        summary["mcnemar"] = {}
        for a in methods:
            for b in methods:
                if a < b:
                    n01, n10, p = mcnemar(ok[a], ok[b])
                    summary["mcnemar"][f"{a} vs {b}"] = [n01, n10, round(p, 4)]
                    print(f"  only {a} right {n01} | only {b} right {n10} | chance of this by luck {p:.3f}")
    with open(base + ".live_summary.json", "w") as f:
        json.dump(summary, f, indent=1)
    print(f"\nsummary written to {base}.live_summary.json")


if __name__ == "__main__":
    main()
