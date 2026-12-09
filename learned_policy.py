"""A learned action-selection policy for diagnosing a flagged board. Pure Python, small enough for the Seed.

    python3 learned_policy.py            # cross-validate, compare with the rule / LLM / agent, save the final policy
    python3 learned_policy.py --time     # only time the saved policy (for the Seed)

What is learned: a decision tree in which every question needs a tool call. The tools are the same four the
LLM agent has (mcp_diagnose.py). While the tree is grown from training cases, a question is only chosen if what
it gains is worth more than the tool calls it costs (COST per call). So the tree is a policy: at each step it
says which tool to call next, and when to stop and answer. Nothing in it is written by hand except the list of
numbers each tool returns.

Tools and what they cost:
  H   check_sensor_health(flagged)      1 call
  E   get_recent_evidence(flagged)      1 call
  C   compare_sensors()                 1 call
  W   request_observation_window()      1 call, needed once before any of H2, E2, C2
  H2, E2, C2   the same three tools called again after waiting, 1 call each

Test: every case is predicted by a policy that never saw its session (leave one session out), and also by
10-fold cross-validation repeated 20 times. With 146 cases this is exploratory.
"""

import argparse
import collections
import json
import os
import random
import sys
import time
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
EPISODES = os.path.join(HERE, "episodes/episodes.jsonl")
POLICY = os.path.join(HERE, "episodes/learned_policy.json")
CAUSES = ["real_person", "not_in_view", "transient_noise", "faulty_hardware", "stuck_or_replayed", "false_report"]
FAULTY = {"faulty_hardware", "stuck_or_replayed", "false_report"}
COSTS = [0.0, 0.005, 0.01, 0.02, 0.03, 0.05]
MIN_LEAF, MAX_DEPTH = 3, 6
MISSING = None            # a number the tool could not give (the board had no usable data)
SENTINEL = False          # first version: missing numbers were stored as -999, which always went to the "low" side


def load():
    with open(EPISODES) as f:
        return [json.loads(l) for l in f]


# ------------------------------------------------------------------ what each tool returns, as numbers
def features(ep):
    """{feature name: value}. The name's prefix says which tool call reveals it."""
    me = str(ep["node"])
    wins = ep["windows"]
    f = {}

    def num(x):
        return MISSING if x is None else float(x)

    def fix(d):
        return {k: (-999.0 if v is None else v) for k, v in d.items()} if SENTINEL else d

    for tag, sel in (("", wins[:3]), ("2", wins[3:6])):
        mine = [w["nodes"][me] for w in sel]
        others = [[v for n, v in w["nodes"].items() if n != me] for w in sel]
        ps = [v["p"] for v in mine if v["p"] is not None]
        rs = [v["rssi"] for v in mine if v["rssi"] is not None]
        # health tool: signal strength, frames, usable data, exact repeats
        f[f"H{tag}.rssi_min"] = min(rs) if rs else MISSING
        f[f"H{tag}.frames_min"] = float(min((v["frames"] or 0) for v in mine))
        f[f"H{tag}.usable_readings"] = float(len(ps))
        seq = [(v["p"], v["shift"], v["motion"]) for v in (wins[:3] if not tag else wins)[:] for v in [v["nodes"][me]]]
        f[f"H{tag}.exact_repeats"] = float(sum(1 for a, b in zip(seq, seq[1:]) if a == b and a[0] is not None))
        # evidence tool: the flagged board's own five numbers
        f[f"E{tag}.p_last"] = num(mine[-1]["p"])
        f[f"E{tag}.p_mean"] = sum(ps) / len(ps) if ps else MISSING
        f[f"E{tag}.p_min"] = min(ps) if ps else MISSING
        f[f"E{tag}.p_max"] = max(ps) if ps else MISSING
        f[f"E{tag}.p_spread"] = (max(ps) - min(ps)) if ps else MISSING
        sh = [v["shift"] for v in mine if v["shift"] is not None]
        mo = [v["motion"] for v in mine if v["motion"] is not None]
        f[f"E{tag}.shift_mean"] = sum(sh) / len(sh) if sh else MISSING
        f[f"E{tag}.shift_growth"] = (sh[-1] / max(sh[0], 1e-6)) if len(sh) >= 2 else MISSING
        f[f"E{tag}.motion_mean"] = sum(mo) / len(mo) if mo else MISSING
        # compare tool: score p of every board
        op = [[v["p"] for v in row if v["p"] is not None] for row in others]
        flat = [p for row in op for p in row]
        f[f"C{tag}.others_max"] = max(flat) if flat else MISSING
        f[f"C{tag}.others_mean"] = sum(flat) / len(flat) if flat else MISSING
        f[f"C{tag}.others_above_last"] = float(sum(p > 0.5 for p in op[-1]))
        f[f"C{tag}.others_above_any"] = float(max((sum(p > 0.5 for p in row) for row in op), default=0))
        f[f"C{tag}.others_with_data"] = float(len(op[-1]))
        f[f"C{tag}.mine_p_last"] = num(mine[-1]["p"])
        f[f"C{tag}.mine_minus_others"] = (num(mine[-1]["p"]) - max(op[-1])) if (mine[-1]["p"] is not None and op[-1]) else MISSING
        f[f"C{tag}.mine_above_count"] = float(sum(p > 0.5 for p in ps))
    return fix(f)


def tool_of(name):
    return name.split(".")[0]                     # H, E, C, H2, E2, C2


def extra_calls(tool, used):
    """How many new tool calls a question needs, given the calls already made on this path."""
    if tool in used:
        return 0
    return 1 + (1 if tool.endswith("2") and "W" not in used else 0)


# ------------------------------------------------------------------ growing the tree
def gini(labels):
    n = len(labels)
    if n == 0:
        return 0.0
    c = collections.Counter(labels)
    return 1.0 - sum((k / n) ** 2 for k in c.values())


def grow(rows, used, cost, n_total, depth=0):
    """rows: list of (features, cause). Returns a tree node (dict)."""
    labels = [y for _, y in rows]
    counts = collections.Counter(labels)
    leaf = {"answer": sorted(counts.items(), key=lambda kv: (-kv[1], CAUSES.index(kv[0])))[0][0], "n": len(rows),
            "counts": dict(counts)}
    if depth >= MAX_DEPTH or len(counts) == 1 or len(rows) < 2 * MIN_LEAF:
        return leaf
    base = gini(labels) * len(rows)
    best = None
    for name in sorted(rows[0][0]):
        known = [(x[name], y) for x, y in rows if x[name] is not None]
        miss = [y for x, y in rows if x[name] is None]
        vals = sorted({v for v, _ in known})
        need = extra_calls(tool_of(name), used)
        for a, b in zip(vals, vals[1:]):
            thr = (a + b) / 2
            lo = [y for v, y in known if v <= thr]
            hi = [y for v, y in known if v > thr]
            # a missing number goes to the side that separates the training cases best;
            # if this node has no missing numbers, it goes to the side with more cases
            sides = ("low", "high") if miss else (("low",) if len(lo) >= len(hi) else ("high",))
            for side in sides:
                left = lo + miss if side == "low" else lo
                right = hi + miss if side == "high" else hi
                if len(left) < MIN_LEAF or len(right) < MIN_LEAF:
                    continue
                gain = (base - gini(left) * len(left) - gini(right) * len(right)) / n_total
                net = gain - cost * need * len(rows) / n_total      # every case reaching this node pays the calls
                if best is None or net > best[0] + 1e-12:
                    best = (net, name, thr, side)
    if best is None or best[0] <= 0:
        return leaf
    _, name, thr, side = best

    def goes_low(x):
        return (side == "low") if x[name] is None else x[name] <= thr
    tool = tool_of(name)
    new_used = set(used) | {tool} | ({"W"} if tool.endswith("2") else set())
    return {"ask": name, "threshold": round(thr, 4), "missing": side, "n": len(rows), "fallback": leaf["answer"],
            "low": grow([(x, y) for x, y in rows if goes_low(x)], new_used, cost, n_total, depth + 1),
            "high": grow([(x, y) for x, y in rows if not goes_low(x)], new_used, cost, n_total, depth + 1)}


def run_policy(tree, x):
    """Follow the tree for one case. Returns (answer, list of tool calls made)."""
    calls, used, node = [], set(), tree
    while "ask" in node:
        tool = tool_of(node["ask"])
        if tool not in used:
            if tool.endswith("2") and "W" not in used:
                calls.append("W")
                used.add("W")
            calls.append(tool)
            used.add(tool)
        v = x[node["ask"]]
        low = (node["missing"] == "low") if v is None else v <= node["threshold"]
        node = node["low"] if low else node["high"]
    return node["answer"], calls


def describe(node, indent=0, out=None):
    out = [] if out is None else out
    pad = "  " * indent
    if "ask" not in node:
        out.append(f"{pad}ANSWER {node['answer']}   ({node['n']} training cases: {node['counts']})")
        return out
    out.append(f"{pad}{node['ask']} <= {node['threshold']} ?   ({node['n']} cases; no value counts as {'yes' if node['missing'] == 'low' else 'no'})")
    out.append(f"{pad} yes:")
    describe(node["low"], indent + 2, out)
    out.append(f"{pad} no:")
    describe(node["high"], indent + 2, out)
    return out


# ------------------------------------------------------------------ evaluation
def evaluate(train, test, cost):
    tree = grow(train, set(), cost, len(train))
    return [run_policy(tree, x) for x, _ in test]


def pick_cost(train_groups):
    """Choose COST using only training data: leave one training session out, most right, then fewest calls."""
    best = None
    for cost in COSTS:
        right = calls = n = 0
        for g in train_groups:
            tr = [r for h in train_groups if h is not g for r in h]
            for (ans, cl), (_, y) in zip(evaluate(tr, g, cost), g):
                right += ans == y
                calls += len(cl)
                n += 1
        key = (right, -calls)
        if best is None or key > best[0]:
            best = (key, cost)
    return best[1]


def mcnemar(a, b):
    n01 = sum(x and not y for x, y in zip(a, b))
    n10 = sum(y and not x for x, y in zip(a, b))
    n, k = n01 + n10, min(n01, n10)
    return n01, n10, (min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n) if n else 1.0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--time", action="store_true", help="only time the saved policy on all cases")
    ap.add_argument("--first-version", action="store_true", help="reproduce the first version (missing numbers stored as -999)")
    args = ap.parse_args()
    global SENTINEL, POLICY
    if args.first_version:
        SENTINEL = True
        POLICY = POLICY.replace(".json", "_first_version.json")
    eps = load()
    X = [features(e) for e in eps]
    Y = [e["truth"] for e in eps]

    if args.time:
        tree = json.load(open(POLICY))["tree"]
        t0 = time.perf_counter()
        for _ in range(200):
            for e in eps:
                run_policy(tree, features(e))
        per = (time.perf_counter() - t0) / (200 * len(eps))
        print(f"one diagnosis (compute the numbers and follow the policy): {1e6 * per:.0f} microseconds")
        return

    sessions = sorted({e["session"] for e in eps})
    by_sess = {s: [i for i, e in enumerate(eps) if e["session"] == s] for s in sessions}
    res = {"n": len(eps)}

    # ---- A. leave one session out, COST chosen inside the training sessions
    pred, ncalls, chosen = [None] * len(eps), [0] * len(eps), {}
    for s in sessions:
        groups = [[(X[i], Y[i]) for i in by_sess[t]] for t in sessions if t != s]
        cost = pick_cost(groups)
        chosen[s] = cost
        train = [r for g in groups for r in g]
        for i, (ans, cl) in zip(by_sess[s], evaluate(train, [(X[i], Y[i]) for i in by_sess[s]], cost)):
            pred[i], ncalls[i] = ans, len(cl)
    ok = [p == y for p, y in zip(pred, Y)]
    print(f"A. Leave one session out (policy never saw the test session). COST chosen per fold: {chosen}")
    print(f"   right cause {sum(ok)}/{len(eps)} ({100 * sum(ok) / len(eps):.0f}%), tool calls per case {sum(ncalls) / len(eps):.2f}")
    res["loso"] = {"right": sum(ok), "calls_mean": sum(ncalls) / len(eps), "cost_per_fold": chosen,
                   "by_session": {s: [sum(ok[i] for i in by_sess[s]), len(by_sess[s])] for s in sessions},
                   "by_cause": {c: [sum(ok[i] for i in range(len(eps)) if Y[i] == c), Y.count(c)] for c in CAUSES},
                   "calls_dist": dict(sorted(collections.Counter(ncalls).items())),
                   "waited": sum(1 for i in range(len(eps)) if ncalls[i] and "W" in run_policy(
                       grow([(X[j], Y[j]) for t in sessions if t != eps[i]["session"] for j in by_sess[t]], set(),
                            chosen[eps[i]["session"]], len(eps) - len(by_sess[eps[i]["session"]])), X[i])[1])}
    for s in sessions:
        print(f"   session {s:12s} {res['loso']['by_session'][s][0]:3d} of {res['loso']['by_session'][s][1]}")
    for c in CAUSES:
        print(f"   cause {c:18s} {res['loso']['by_cause'][c][0]:3d} of {res['loso']['by_cause'][c][1]}")
    conf = collections.defaultdict(collections.Counter)
    for p, y in zip(pred, Y):
        conf[y][p] += 1
    res["loso"]["confusion"] = {k: dict(v) for k, v in conf.items()}
    fa = [i for i in range(len(eps)) if Y[i] in FAULTY]
    fi = [i for i in range(len(eps)) if Y[i] not in FAULTY]
    blocked = [i for i, e in enumerate(eps) if Y[i] == "real_person" and e["windows"][2]["nodes"][str(e["node"])]["p"] is None]
    real = [i for i in range(len(eps)) if Y[i] == "real_person" and i not in blocked]
    res["loso"]["blame"] = {"faults_found": sum(pred[i] in FAULTY for i in fa), "fine_blamed": sum(pred[i] in FAULTY for i in fi),
                            "real_person_blamed": sum(pred[i] in FAULTY for i in real), "blocked_blamed": sum(pred[i] in FAULTY for i in blocked)}
    print(f"   blame: {res['loso']['blame']}  (of {len(fa)} faulty, {len(fi)} fine, {len(real)} real person, {len(blocked)} blocked)")
    print(f"   calls: {res['loso']['calls_dist']}, waited in {res['loso']['waited']} cases")

    # ---- B. the trade-off: every COST, leave one session out
    print("B. Trade-off between accuracy and tool calls (leave one session out, same COST for every fold):")
    res["tradeoff"] = []
    for cost in COSTS:
        r = c = 0
        for s in sessions:
            train = [(X[i], Y[i]) for t in sessions if t != s for i in by_sess[t]]
            for i, (ans, cl) in zip(by_sess[s], evaluate(train, [(X[i], Y[i]) for i in by_sess[s]], cost)):
                r += ans == Y[i]
                c += len(cl)
        res["tradeoff"].append({"cost": cost, "right": r, "calls_mean": c / len(eps)})
        print(f"   COST {cost:5.3f}: right {r:3d}/{len(eps)}  calls per case {c / len(eps):.2f}")

    # ---- C. 10-fold, repeated 20 times (cases from the same session may be in training)
    rng = random.Random(5)
    rights, callss = [], []
    for rep in range(20):
        idx = list(range(len(eps)))
        rng.shuffle(idx)
        r = c = 0
        for k in range(10):
            te = idx[k::10]
            tr = [(X[i], Y[i]) for i in idx if i not in set(te)]
            for i, (ans, cl) in zip(te, evaluate(tr, [(X[i], Y[i]) for i in te], 0.01)):
                r += ans == Y[i]
                c += len(cl)
        rights.append(r)
        callss.append(c / len(eps))
    print(f"C. 10-fold cross-validation, 20 repeats, COST 0.01: right {sum(rights) / 20:.1f}/{len(eps)} on average "
          f"(lowest {min(rights)}, highest {max(rights)}), calls per case {sum(callss) / 20:.2f}")
    res["tenfold"] = {"right_mean": sum(rights) / 20, "right_min": min(rights), "right_max": max(rights), "calls_mean": sum(callss) / 20}

    # ---- D. compare with the other methods on the same cases (needs diagnose.py results)
    sys.path.insert(0, HERE)
    import diagnose as dg
    rule = [dg.hold_rule(e)["cause"] == e["truth"] for e in eps]
    comp = {"rule": rule}
    for name, path, key in (("llm", "episodes/llm_results.jsonl", lambda r: r.get("run", 0) == 0), ("agent", "episodes/agent_results.jsonl", lambda r: True)):
        p = os.path.join(HERE, path)
        if os.path.exists(p):
            rows = {}
            for l in open(p):
                r = json.loads(l)
                if key(r):
                    rows[r["id"]] = r["answer"].get("cause")
            if all(e["id"] in rows for e in eps):
                comp[name] = [rows[e["id"]] == e["truth"] for e in eps]
    print("D. Same 146 cases: " + ", ".join(f"{k} {sum(v)}" for k, v in comp.items()) + f", learned policy {sum(ok)}")
    res["compare"] = {}
    for k, v in comp.items():
        n01, n10, p = mcnemar(v, ok)
        res["compare"][k] = [sum(v), n01, n10, p]
        print(f"   only {k} right {n01:3d} | only learned policy right {n10:3d} | chance of this by luck {p:.4f}")

    # ---- E. the final policy, trained on all 146 cases with the most often chosen COST
    final_cost = collections.Counter(chosen.values()).most_common(1)[0][0]
    tree = grow(list(zip(X, Y)), set(), final_cost, len(eps))
    fit = [run_policy(tree, x) for x in X]
    print(f"E. Final policy (all 146 cases, COST {final_cost}): fits {sum(a == y for (a, _), y in zip(fit, Y))}/146 of its own training cases, "
          f"{sum(len(c) for _, c in fit) / len(eps):.2f} calls per case")
    print("\n".join("   " + l for l in describe(tree)))
    res["final"] = {"cost": final_cost, "fit": sum(a == y for (a, _), y in zip(fit, Y)), "calls_mean": sum(len(c) for _, c in fit) / len(eps)}
    with open(POLICY, "w") as f:
        json.dump({"cost": final_cost, "tree": tree}, f, indent=1)
    with open(POLICY.replace(".json", "_summary.json"), "w") as f:
        json.dump(res, f, indent=1)
    print(f"saved {POLICY}")


if __name__ == "__main__":
    main()
