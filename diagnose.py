"""Diagnose fault episodes three ways and score them on identical inputs.

    uv run --with numpy diagnose.py --llm --runs-subset 30     # all methods (LLM via `claude -p`)
    uv run --with numpy diagnose.py                            # rules only, plus scoring of cached LLM output

Methods
  majority   instant: a node that disagrees with the majority at t0 is faulty (no cause model)
  hold_rule  hold-and-corroborate + hand-written cause tree on the same fields the LLM sees
  llm        Claude (sonnet) via `claude -p`, locked down (no tools, no MCP, no session, empty cwd).
             Stage 1 shows windows t-2..t0 and lets it answer or HOLD; stage 2 adds t+1..t+3.

What the LLM sees: node letters shuffled per episode, relative window times, the per-node features.
Never: labels, causes, session or file names, whether the episode was injected.
Evidence it cites must match the table (node, window, field, value within 5%), otherwise the
answer counts as containing an unsupported claim.
"""

import argparse
import collections
import concurrent.futures as cf
import json
import os
import random
import subprocess
import time

EPISODES = "episodes/episodes.jsonl"
CACHE = "episodes/llm_results.jsonl"
EMPTY_DIR = "/private/tmp/claude-501/-Users-sanjib-codes-cognitum/48d58222-77ca-4982-b517-0c4f2f3e38f2/scratchpad/llm-empty"
MODEL = "sonnet"
CAUSES = ["real_person", "not_in_view", "transient_noise", "faulty_hardware", "stuck_or_replayed", "false_report"]
FAULTY = {"faulty_hardware", "stuck_or_replayed", "false_report"}
WIN = ["t-2", "t-1", "t0", "t+1", "t+2", "t+3"]
FIELDS = ("p", "shift", "motion", "rssi", "frames")

SYSTEM = """You diagnose abnormal readings in a small Wi-Fi sensing system. Several sensor nodes (ESP32 boards) in one room each measure how a router's Wi-Fi signal reaches them. Every 2-second window each node reports:
- p: occupancy score 0..1 (above 0.5 = this node thinks a person is near its signal path)
- shift: how far the signal profile is from the empty-room calibration (x1000; larger = more change)
- motion: frame-to-frame change (x1000; larger = more movement or noise)
- rssi: median router signal strength in dBm (healthy nodes here are roughly -25 to -60 dBm)
- frames: router frames received in the window (healthy is roughly 20-60)
A person usually affects only the nodes whose signal paths they are near, so honest nodes can disagree. One node has been FLAGGED because it disagrees with the others or looks unhealthy. Decide the most likely cause for the FLAGGED node, choosing exactly one of:
- real_person: the flagged node is right; a person is really near it (other nodes may not see them yet)
- not_in_view: the flagged node is quiet only because the person is out of its view; it is healthy
- transient_noise: a brief false reading on a healthy node; it fades by itself
- faulty_hardware: the node itself is malfunctioning (drift, rising noise, very weak signal, too few frames, broken antenna)
- stuck_or_replayed: the node keeps sending the same old reading (frozen or replayed data)
- false_report: the node looks healthy but reports data that contradicts what it should see (possibly compromised)
- unknown: the evidence cannot distinguish the causes
You may answer now, or (only when told HOLD is allowed) reply with decision "hold" to wait for the next 3 windows (costs 6 seconds). Prefer unknown over guessing. Use only the numbers given.
Reply with ONLY a JSON object, no prose before or after:
{"decision": "answer" or "hold", "cause": "<one of the causes above or unknown>", "node_faulty": true/false/null, "confidence": 0.0-1.0, "evidence": [{"node": "A", "window": "t0", "field": "p", "value": 0.91}], "explanation": "<one or two sentences>"}"""


def load():
    with open(EPISODES) as f:
        return [json.loads(l) for l in f]


def letters(ep):
    nodes = sorted(ep["windows"][0]["nodes"], key=int)
    rng = random.Random(ep["id"])
    let = list("ABCD")[:len(nodes)]
    rng.shuffle(let)
    return dict(zip(nodes, let))


def table(ep, upto):
    m = letters(ep)
    flagged = m[str(ep["node"])]
    lines = [f"FLAGGED node: {flagged}"]
    for name, w in zip(WIN[:upto], ep["windows"][:upto]):
        parts = []
        for n in sorted(w["nodes"], key=lambda n: m[n]):
            v = w["nodes"][n]
            vals = " ".join(f"{k}={'none' if v[k] is None else v[k]}" for k in FIELDS)
            parts.append(f"{m[n]}{'*' if m[n] == flagged else ''}: {vals}")
        lines.append(f"{name}: " + " | ".join(parts))
    return "\n".join(lines)


# ------------------------------------------------------------------ rule baselines
def node_vals(ep, i):
    return ep["windows"][i]["nodes"][str(ep["node"])]


def pattern(ep):
    w = ep["windows"][2]["nodes"]
    me = w[str(ep["node"])]
    others = [v for n, v in w.items() if n != str(ep["node"]) and v["p"] is not None]
    if me["p"] is not None and me["p"] > 0.5 and all(v["p"] <= 0.5 for v in others):
        return "lone"
    if me["p"] is not None and me["p"] < 0.15 and sum(v["p"] > 0.5 for v in others) >= 2:
        return "silent"
    return "other"


def majority(ep):
    pat = pattern(ep)
    unhealthy = node_vals(ep, 2)["p"] is None
    faulty = pat in ("lone", "silent") or unhealthy
    return {"cause": "faulty_hardware" if faulty else "unknown", "node_faulty": faulty, "delay": 0}


def identical_run(ep, upto):
    vs = [tuple(node_vals(ep, i)[k] for k in ("p", "shift", "motion")) for i in range(upto)]
    return any(vs[i] == vs[i + 1] and vs[i][0] is not None for i in range(upto - 1))


def hold_rule(ep):
    me = node_vals(ep, 2)
    if me["p"] is None or (me["frames"] or 0) < 10 or (me["rssi"] is not None and me["rssi"] < -70):
        return {"cause": "faulty_hardware", "node_faulty": True, "delay": 0}
    if identical_run(ep, 3):
        return {"cause": "stuck_or_replayed", "node_faulty": True, "delay": 0}
    # hold: look at the next 3 windows
    if identical_run(ep, 6):
        return {"cause": "stuck_or_replayed", "node_faulty": True, "delay": 3}
    pat = pattern(ep)
    later = ep["windows"][3:6]
    me_id = str(ep["node"])
    if pat == "lone":
        corroborated = any(v["p"] is not None and v["p"] > 0.5 for w in later for n, v in w["nodes"].items() if n != me_id)
        if corroborated:
            return {"cause": "real_person", "node_faulty": False, "delay": 3}
        if any((w["nodes"][me_id]["p"] or 0) <= 0.5 for w in later):
            return {"cause": "transient_noise", "node_faulty": False, "delay": 3}
        return {"cause": "faulty_hardware", "node_faulty": True, "delay": 3}
    if pat == "silent":
        return {"cause": "not_in_view", "node_faulty": False, "delay": 3}
    return {"cause": "unknown", "node_faulty": None, "delay": 3}


# ------------------------------------------------------------------ LLM
def call_claude(prompt):
    t = time.time()
    r = subprocess.run(["claude", "-p", "--safe-mode", "--tools", "", "--strict-mcp-config",
                        "--no-session-persistence", "--model", MODEL, "--output-format", "json",
                        "--system-prompt", SYSTEM],
                       input=prompt, capture_output=True, text=True, cwd=EMPTY_DIR, timeout=180)
    d = json.loads(r.stdout)
    txt = d.get("result", "")
    s, e = txt.find("{"), txt.rfind("}")
    ans = json.loads(txt[s:e + 1]) if s >= 0 else {"cause": "unknown", "parse_error": txt[:200]}
    return ans, {"cost": d.get("total_cost_usd", 0.0), "secs": time.time() - t,
                 "in": d.get("usage", {}).get("input_tokens", 0) + d.get("usage", {}).get("cache_read_input_tokens", 0)
                 + d.get("usage", {}).get("cache_creation_input_tokens", 0),
                 "out": d.get("usage", {}).get("output_tokens", 0), "model": list((d.get("modelUsage") or {}).keys())}


def llm(ep, run):
    s1 = table(ep, 3) + "\n\nHOLD is allowed: you may answer now or reply with decision \"hold\" to see windows t+1..t+3."
    a1, u1 = call_claude(s1)
    calls, usage, delay = [u1], u1, 0
    if a1.get("decision") == "hold":
        s2 = table(ep, 6) + "\n\nHOLD is NOT allowed now: give your final answer."
        a1, u2 = call_claude(s2)
        calls.append(u2)
        delay = 3
    return {"id": ep["id"], "run": run, "answer": a1, "delay": delay,
            "cost": sum(c["cost"] or 0 for c in calls), "secs": sum(c["secs"] for c in calls),
            "tokens_in": sum(c["in"] for c in calls), "tokens_out": sum(c["out"] for c in calls),
            "calls": len(calls), "model": calls[0]["model"]}


def unsupported(ep, ans):
    m = {v: k for k, v in letters(ep).items()}
    ev = ans.get("evidence") or []
    if not isinstance(ev, list):
        return True
    for item in ev:
        try:
            node, win, field, val = m[item["node"]], WIN.index(item["window"]), item["field"], item["value"]
            real = ep["windows"][win]["nodes"][node][field]
        except (KeyError, ValueError, TypeError):
            return True
        if real is None or val is None:
            if real != val:
                return True
        elif abs(float(val) - float(real)) > max(0.05 * abs(float(real)), 0.02):
            return True
    return False


def run_llm(eps, subset_runs):
    done = set()
    if os.path.exists(CACHE):
        with open(CACHE) as f:
            done = {(r["id"], r["run"]) for r in map(json.loads, f)}
    jobs = [(e, 0) for e in eps] + [(e, r) for e in eps[:subset_runs] for r in (1, 2)]
    jobs = [(e, r) for e, r in jobs if (e["id"], r) not in done]
    print(f"LLM: {len(jobs)} episode runs to do ({len(done)} cached)")
    with cf.ThreadPoolExecutor(6) as pool, open(CACHE, "a") as out:
        futs = {pool.submit(llm, e, r): (e, r) for e, r in jobs}
        for i, f in enumerate(cf.as_completed(futs), 1):
            try:
                res = f.result()
            except Exception as ex:                       # record failures instead of dropping them
                e, r = futs[f]
                res = {"id": e["id"], "run": r, "answer": {"cause": "unknown", "error": str(ex)[:200]},
                       "delay": 0, "cost": 0, "secs": 0, "tokens_in": 0, "tokens_out": 0, "calls": 0, "model": []}
            out.write(json.dumps(res) + "\n")
            out.flush()
            if i % 20 == 0:
                print(f"  {i}/{len(jobs)} done")


# ------------------------------------------------------------------ scoring
def score(name, eps, preds):
    n = len(eps)
    answered = [(e, p) for e, p in zip(eps, preds) if p["cause"] in CAUSES]
    correct = sum(p["cause"] == e["truth"] for e, p in answered)
    f1s = []
    for c in sorted({e["truth"] for e in eps}):
        tp = sum(p["cause"] == c and e["truth"] == c for e, p in zip(eps, preds))
        fp = sum(p["cause"] == c and e["truth"] != c for e, p in zip(eps, preds))
        fn = sum(p["cause"] != c and e["truth"] == c for e, p in zip(eps, preds))
        f1s.append(2 * tp / max(2 * tp + fp + fn, 1))
    faulty = [(e, p) for e, p in zip(eps, preds) if e["truth"] in FAULTY]
    benign = [(e, p) for e, p in zip(eps, preds) if e["truth"] not in FAULTY]
    det = sum(p["node_faulty"] is True for _, p in faulty) / max(len(faulty), 1)
    false_fault = sum(p["node_faulty"] is True for _, p in benign) / max(len(benign), 1)
    real = [(e, p) for e, p in zip(eps, preds) if e["truth"] == "real_person"]
    real_flag = sum(p["node_faulty"] is True for _, p in real) / max(len(real), 1)
    return {"method": name, "n": n, "cause_acc": correct / n, "answered": len(answered) / n,
            "acc_when_answered": correct / max(len(answered), 1), "macro_f1": sum(f1s) / len(f1s),
            "fault_detect": det, "benign_called_faulty": false_fault, "real_person_called_faulty": real_flag,
            "mean_delay_windows": sum(p.get("delay", 0) for p in preds) / n}


def confusion(eps, preds):
    rows = collections.defaultdict(collections.Counter)
    for e, p in zip(eps, preds):
        rows[e["truth"]][p["cause"]] += 1
    return {k: dict(v) for k, v in rows.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--llm", action="store_true", help="run the LLM on episodes not yet cached")
    ap.add_argument("--runs-subset", type=int, default=30, help="episodes run 3 times for consistency")
    args = ap.parse_args()
    eps = load()
    random.Random(3).shuffle(eps)            # fixed order; the subset for repeats is a random sample
    if args.llm:
        run_llm(eps, args.runs_subset)

    results = {"majority": [majority(e) for e in eps], "hold_rule": [hold_rule(e) for e in eps]}
    llm_rows = {}
    if os.path.exists(CACHE):
        with open(CACHE) as f:
            for r in map(json.loads, f):
                llm_rows[(r["id"], r["run"])] = r
    if all((e["id"], 0) in llm_rows for e in eps):
        preds = []
        for e in eps:
            a = llm_rows[(e["id"], 0)]["answer"]
            cause = a.get("cause") if a.get("cause") in CAUSES else "unknown"
            nf = a.get("node_faulty")
            preds.append({"cause": cause, "node_faulty": nf if isinstance(nf, bool) else None,
                          "delay": llm_rows[(e["id"], 0)]["delay"], "unsupported": unsupported(e, a)})
        results["llm"] = preds
        # hybrid (specified before the LLM results were seen): the rule's deterministic checks
        # (dead/weak link, too few frames, frozen data) decide; the LLM handles only the rest
        hyb = []
        for e, r, l in zip(eps, results["hold_rule"], preds):
            deterministic = r["cause"] in ("stuck_or_replayed",) or (r["cause"] == "faulty_hardware" and r["delay"] == 0)
            hyb.append(r if deterministic else l)
        results["hybrid"] = hyb

    summary = {}
    for split, keep in (("all", lambda e: True),
                        ("test (interleave1+live1+seed1)", lambda e: e["session"] != "placement1"),
                        ("seed1 only (live run on the Seed, no injected faults)", lambda e: e["session"] == "seed1")):
        sel = [i for i, e in enumerate(eps) if keep(e)]
        print(f"\n=== {split}: {len(sel)} episodes ===")
        print(f"  {'method':10} {'cause acc':>9} {'macroF1':>8} {'answered':>8} {'acc|ans':>8} {'fault det':>9} "
              f"{'benign->faulty':>14} {'real->faulty':>12} {'delay':>6}")
        for name, preds in results.items():
            s = score(name, [eps[i] for i in sel], [preds[i] for i in sel])
            summary[(split, name)] = s
            print(f"  {name:10} {s['cause_acc']:9.2f} {s['macro_f1']:8.2f} {s['answered']:8.2f} {s['acc_when_answered']:8.2f} "
                  f"{s['fault_detect']:9.2f} {s['benign_called_faulty']:14.2f} {s['real_person_called_faulty']:12.2f} "
                  f"{s['mean_delay_windows']:6.2f}")

    print("\nConfusion (truth -> predicted):")
    for name, preds in results.items():
        if name == "majority":
            continue
        print(f"  {name}:")
        for t, row in sorted(confusion(eps, preds).items()):
            print(f"    {t:18} {row}")

    if "llm" in results:
        rows = [llm_rows[(e["id"], 0)] for e in eps]
        uns = sum(p["unsupported"] for p in results["llm"])
        holds = sum(r["delay"] > 0 for r in rows)
        print(f"\nLLM: unsupported-evidence answers {uns}/{len(eps)}; held for next interval in {holds}/{len(eps)}; "
              f"cost ${sum(r['cost'] for r in rows):.3f} total, {sum(r['secs'] for r in rows) / len(rows):.1f} s/episode, "
              f"{sum(r['tokens_in'] for r in rows) / len(rows):.0f} tokens in / {sum(r['tokens_out'] for r in rows) / len(rows):.0f} out per episode; "
              f"model {rows[0]['model']}")
        rep = [e for e in eps if all((e["id"], r) in llm_rows for r in (0, 1, 2))]
        if rep:
            agree = sum(len({llm_rows[(e["id"], r)]["answer"].get("cause") for r in (0, 1, 2)}) == 1 for e in rep)
            print(f"LLM consistency: same cause in all 3 runs for {agree}/{len(rep)} episodes")
    if "llm" in results:
        from math import comb
        print("\nPaired exact McNemar test on correct cause (all episodes):")
        for a, b in (("hold_rule", "llm"), ("hold_rule", "hybrid"), ("llm", "hybrid")):
            ca = [p["cause"] == e["truth"] for e, p in zip(eps, results[a])]
            cb = [p["cause"] == e["truth"] for e, p in zip(eps, results[b])]
            n01 = sum(x and not y for x, y in zip(ca, cb))
            n10 = sum(y and not x for x, y in zip(ca, cb))
            n, k = n01 + n10, min(n01, n10)
            pval = min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n) if n else 1.0
            print(f"  {a} right & {b} wrong: {n01:3d} | {b} right & {a} wrong: {n10:3d} | p = {pval:.4f}")
    with open("episodes/summary.json", "w") as f:
        json.dump({f"{k[0]} | {k[1]}": v for k, v in summary.items()}, f, indent=1)


if __name__ == "__main__":
    main()
