"""Tool-using agent: the LLM starts with NO readings and must call MCP tools (mcp_diagnose.py) to investigate.

    uv run --with numpy diagnose_agent.py --run            # run the agent on episodes not yet cached
    uv run --with numpy diagnose_agent.py                  # score cached results against the rule and the one-shot LLM

The agent (Claude Sonnet via `claude -p`) has no built-in tools, only the four sensing tools, and a budget of
6 tool calls per case. The instruction below was written once, before any result, and not changed.
An answer is "unsupported" if it cites a number that is wrong OR that no tool call had shown it.
"""

import argparse
import collections
import concurrent.futures as cf
import json
import os
import random
import subprocess
import time
from math import comb

import diagnose as dg

REPO = os.path.dirname(os.path.abspath(__file__))
OUT = "episodes/agent_results.jsonl"
WORK = "/private/tmp/claude-501/-Users-sanjib-codes-cognitum/48d58222-77ca-4982-b517-0c4f2f3e38f2/scratchpad/agent"
BUDGET = 6
TOOLS = ["compare_sensors", "get_recent_evidence", "check_sensor_health", "request_observation_window"]

SYSTEM = dg.SYSTEM.split("You may answer now")[0] + f"""You start with NO readings. To see any number you must call a tool:
- compare_sensors(): score p of every node, for the readings that exist so far
- get_recent_evidence(node): all five numbers of one node
- check_sensor_health(node): rssi, frames and exact repeats of one node
- request_observation_window(): wait 6 seconds so that readings t+1, t+2, t+3 exist (once; then call the other tools again to see them)
At the start only readings t-2, t-1 and t0 exist. You have a budget of {BUDGET} tool calls in total, and every call costs time, so choose the calls that best separate the possible causes and stop when you have enough. Prefer unknown over guessing. Cite only numbers that a tool has shown you.
When you are done, reply with ONLY a JSON object, no prose before or after:
{{"cause": "<one of the causes above or unknown>", "node_faulty": true/false/null, "confidence": 0.0-1.0, "evidence": [{{"node": "A", "window": "t0", "field": "p", "value": 0.91}}], "explanation": "<one or two sentences>"}}"""


def run_one(ep):
    os.makedirs(WORK, exist_ok=True)
    os.makedirs(os.path.join(WORK, "empty"), exist_ok=True)
    safe = ep["id"].replace("/", "_")
    log, cfg = os.path.join(WORK, safe + ".log"), os.path.join(WORK, safe + ".json")
    if os.path.exists(log):
        os.remove(log)
    with open(cfg, "w") as f:
        json.dump({"mcpServers": {"sensing": {
            "command": "uv", "args": ["run", "-q", "--with", "mcp<2", "--with", "numpy", "python", os.path.join(REPO, "mcp_diagnose.py")],
            "env": {"EPISODE": ep["id"], "TOOL_LOG": log, "TOOL_BUDGET": str(BUDGET)}}}}, f)
    flagged = dg.letters(ep)[str(ep["node"])]
    nodes = sorted(dg.letters(ep).values())
    prompt = f"Nodes: {', '.join(nodes)}. FLAGGED node: {flagged}. Investigate with the tools and give your diagnosis."
    t = time.time()
    r = subprocess.run(["claude", "-p", "--tools", "", "--allowedTools", ",".join("mcp__sensing__" + x for x in TOOLS),
                        "--mcp-config", cfg, "--strict-mcp-config", "--no-session-persistence", "--model", dg.MODEL,
                        "--output-format", "json", "--system-prompt", SYSTEM],
                       input=prompt, capture_output=True, text=True, cwd=os.path.join(WORK, "empty"), timeout=420)
    d = json.loads(r.stdout)
    txt = d.get("result") or ""
    s, e = txt.find("{"), txt.rfind("}")
    try:
        ans = json.loads(txt[s:e + 1])
    except Exception:
        ans = {"cause": "unknown", "parse_error": txt[:300]}
    calls = []
    if os.path.exists(log):
        with open(log) as f:
            calls = [json.loads(l) for l in f]
    if not calls:
        raise RuntimeError("the agent made no tool call (tools not connected?): " + txt[:120])
    return {"id": ep["id"], "answer": ans, "calls": calls, "secs": time.time() - t, "cost": d.get("total_cost_usd", 0.0),
            "turns": d.get("num_turns"), "model": list((d.get("modelUsage") or {}).keys())}


def run_all(eps, limit):
    done = set()
    if os.path.exists(OUT):
        with open(OUT) as f:
            done = {json.loads(l)["id"] for l in f}
    jobs = [e for e in eps if e["id"] not in done][:limit]
    print(f"agent: {len(jobs)} episodes to run ({len(done)} cached)")
    with cf.ThreadPoolExecutor(6) as pool, open(OUT, "a") as out:
        futs = {pool.submit(run_one, e): e for e in jobs}
        for i, f in enumerate(cf.as_completed(futs), 1):
            try:
                res = f.result()
            except Exception as ex:
                print("  failed:", futs[f]["id"], str(ex)[:120])
                continue                                   # not cached: it will be retried on the next run
            out.write(json.dumps(res) + "\n")
            out.flush()
            if i % 10 == 0:
                print(f"  {i}/{len(jobs)} done")


def unsupported(ep, row):
    """True if a cited number is wrong, or was never shown by a tool call."""
    ans = row["answer"]
    shown = {tuple(x) for c in row["calls"] for x in c["revealed"]}
    m = {v: k for k, v in dg.letters(ep).items()}
    ev = ans.get("evidence") or []
    if not isinstance(ev, list):
        return True
    for item in ev:
        try:
            letter = str(item["node"]).rstrip("*")
            node, win, field, val = m[letter], dg.WIN.index(item["window"]), item["field"], item["value"]
            real = ep["windows"][win]["nodes"][node][field]
        except (KeyError, ValueError, TypeError):
            return True
        if (letter, item["window"], field) not in shown:
            return True
        if real is None or val is None:
            if real != val:
                return True
        elif abs(float(val) - float(real)) > max(0.05 * abs(float(real)), 0.02):
            return True
    return False


def rule_calls(ep):
    """The fixed procedure written as tool calls: health -> evidence -> wait -> evidence -> compare."""
    r = dg.hold_rule(ep)
    if r["delay"] == 0:
        return 1 if r["cause"] == "faulty_hardware" else 2
    return 4 if r["cause"] == "stuck_or_replayed" else 5


def mcnemar(a, b):
    n01 = sum(x and not y for x, y in zip(a, b))
    n10 = sum(y and not x for x, y in zip(a, b))
    n, k = n01 + n10, min(n01, n10)
    return n01, n10, (min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n) if n else 1.0)


def score(eps):
    rows = {}
    with open(OUT) as f:
        for l in f:
            r = json.loads(l)
            rows[r["id"]] = r
    one = {}
    with open(dg.CACHE) as f:
        for r in map(json.loads, f):
            if r["run"] == 0:
                one[r["id"]] = r
    eps = [e for e in eps if e["id"] in rows]
    n = len(eps)
    print(f"scored {n} episodes")
    ag = []
    for e in eps:
        a = rows[e["id"]]["answer"]
        cause = a.get("cause") if a.get("cause") in dg.CAUSES else "unknown"
        nf = a.get("node_faulty")
        ag.append({"cause": cause, "node_faulty": nf if isinstance(nf, bool) else None})
    rule = [dg.hold_rule(e) for e in eps]
    llm = []
    for e in eps:
        a = one[e["id"]]["answer"]
        nf = a.get("node_faulty")
        llm.append({"cause": a.get("cause") if a.get("cause") in dg.CAUSES else "unknown", "node_faulty": nf if isinstance(nf, bool) else None})
    ok = {name: [p["cause"] == e["truth"] for e, p in zip(eps, preds)] for name, preds in (("rule", rule), ("llm", llm), ("agent", ag))}
    summary = {"n": n, "right": {k: sum(v) for k, v in ok.items()}}
    print("right cause:", summary["right"])

    by_cause, by_sess = {}, {}
    for key, store in (("truth", by_cause), ("session", by_sess)):
        for v in sorted({e[key] for e in eps}):
            idx = [i for i, e in enumerate(eps) if e[key] == v]
            store[v] = {"n": len(idx), **{k: sum(ok[k][i] for i in idx) for k in ok}}
            print(f"  {key} {v:18s} n={len(idx):3d}  rule {store[v]['rule']:3d}  llm {store[v]['llm']:3d}  agent {store[v]['agent']:3d}")
    summary["by_cause"], summary["by_session"] = by_cause, by_sess

    conf = collections.defaultdict(collections.Counter)
    for e, p in zip(eps, ag):
        conf[e["truth"]][p["cause"]] += 1
    summary["agent_confusion"] = {k: dict(v) for k, v in conf.items()}
    print("agent confusion:", summary["agent_confusion"])

    faulty = [i for i, e in enumerate(eps) if e["truth"] in dg.FAULTY]
    fine = [i for i, e in enumerate(eps) if e["truth"] not in dg.FAULTY]
    blocked = {e["id"] for e in eps if e["truth"] == "real_person" and e["windows"][2]["nodes"][str(e["node"])]["p"] is None}
    real = [i for i, e in enumerate(eps) if e["truth"] == "real_person" and e["id"] not in blocked]
    blame = {}
    for name, preds in (("rule", rule), ("llm", llm), ("agent", ag)):
        blame[name] = {"faults_found": sum(preds[i]["node_faulty"] is True for i in faulty), "of_faulty": len(faulty),
                       "fine_blamed": sum(preds[i]["node_faulty"] is True for i in fine), "of_fine": len(fine),
                       "real_person_blamed": sum(preds[i]["node_faulty"] is True for i in real), "of_real": len(real),
                       "blocked_blamed": sum(preds[i]["node_faulty"] is True for i, e in enumerate(eps) if e["id"] in blocked),
                       "of_blocked": len(blocked)}
        print(f"  blame {name:6s} {blame[name]}")
    summary["blame"] = blame

    ncalls = [len(rows[e["id"]]["calls"]) for e in eps]
    waited = [any(c["tool"] == "request_observation_window" and c["arg"] is None for c in rows[e["id"]]["calls"]) for e in eps]
    tools = collections.Counter(c["tool"] for e in eps for c in rows[e["id"]]["calls"])
    first = collections.Counter(rows[e["id"]]["calls"][0]["tool"] if rows[e["id"]]["calls"] else "none" for e in eps)
    over = sum(any(not c["revealed"] and c["tool"] != "request_observation_window" for c in rows[e["id"]]["calls"]) for e in eps)
    rc = [rule_calls(e) for e in eps]
    uns = sum(unsupported(e, rows[e["id"]]) for e in eps)
    summary["agent"] = {"tool_calls_mean": sum(ncalls) / n, "tool_calls_dist": dict(sorted(collections.Counter(ncalls).items())),
                        "waited": sum(waited), "tools": dict(tools), "first_tool": dict(first), "unsupported": uns,
                        "unknown": sum(p["cause"] == "unknown" for p in ag), "wasted_or_over_budget_cases": over,
                        "secs_mean": sum(rows[e["id"]]["secs"] for e in eps) / n,
                        "cost_total": sum(rows[e["id"]]["cost"] or 0 for e in eps),
                        "right_when_waited": sum(o for o, w in zip(ok["agent"], waited) if w),
                        "right_when_not_waited": sum(o for o, w in zip(ok["agent"], waited) if not w)}
    summary["rule"] = {"tool_calls_mean": sum(rc) / n, "tool_calls_dist": dict(sorted(collections.Counter(rc).items())),
                       "waited": sum(r["delay"] > 0 for r in rule)}
    summary["llm_one_shot"] = {"waited": sum(one[e["id"]]["delay"] > 0 for e in eps),
                               "secs_mean": sum(one[e["id"]]["secs"] for e in eps) / n,
                               "cost_total": sum(one[e["id"]]["cost"] for e in eps)}
    print("agent:", json.dumps(summary["agent"]))
    print("rule :", json.dumps(summary["rule"]))
    print("llm  :", json.dumps(summary["llm_one_shot"]))
    summary["mcnemar"] = {}
    for a, b in (("rule", "agent"), ("llm", "agent"), ("rule", "llm")):
        n01, n10, p = mcnemar(ok[a], ok[b])
        summary["mcnemar"][f"{a} vs {b}"] = [n01, n10, p]
        print(f"  only {a} right {n01:3d} | only {b} right {n10:3d} | chance of this by luck {p:.4f}")
    with open("episodes/agent_summary.json", "w") as f:
        json.dump(summary, f, indent=1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--limit", type=int, default=10 ** 6)
    args = ap.parse_args()
    eps = dg.load()
    random.Random(3).shuffle(eps)
    if args.run:
        run_all(eps, args.limit)
    if os.path.exists(OUT):
        score(eps)


if __name__ == "__main__":
    main()
