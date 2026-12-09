"""Live diagnosis: watch the Seed's signed records as they are made, and investigate a board when it is flagged.

    uv run live_agent.py --name live2                  # start it after the receiver on the Seed (live_start.sh)
    uv run live_agent.py --name live2 --no-llm         # only the rule and the learned policy (free)
    uv run live_agent.py --name live2 --force 3        # test: investigate board 3 once, flagged or not

What it does
  1. Copies the Seed's records to events/live/<name>.events.jsonl while they are written (ssh, tail).
  2. For every new 2-second record it runs the same flag rule that picked the 146 recorded test cases.
  3. For a flagged board it starts the LLM agent (Claude Sonnet via `claude -p`) with ONLY the live tools of
     mcp_live.py: the four tools of the recorded test plus request_fast_sampling. Budget: 6 tool calls.
  4. On the same six readings (t-2 .. t+3) it also runs the hand-written rule (diagnose.hold_rule) and the learned
     policy (episodes/learned_policy.json), so the three methods can be compared on identical live cases.
  5. Every investigation is written to events/live/<name>.diagnoses.jsonl. Score them with live_score.py.

Limits (bounded actions): at most --parallel investigations at once, one per board per --cooldown seconds
(--health-cooldown for a board without usable data, which is flagged in every reading), at most --max in total.
"""

import argparse
import json
import os
import queue
import subprocess
import threading
import time

import diagnose as dg
import diagnose_agent as da
import learned_policy as lp
import live_common as lc

REPO = os.path.dirname(os.path.abspath(__file__))
TOOLS = da.TOOLS + ["request_fast_sampling"]
SYSTEM = da.SYSTEM.replace(
    "At the start only readings",
    "- request_fast_sampling(node, seconds): make one node (or \"all\") sample fast for 2 to 10 seconds and get one reading "
    "per second, named f1, f2, ... (once; it costs that waiting time plus about 5 seconds)\n"
    "The nodes are running now and the tools return live measurements. At the start only readings")
assert SYSTEM != da.SYSTEM


class Session:
    def __init__(self, args):
        self.args = args
        os.makedirs(lc.LIVE_DIR, exist_ok=True)
        os.makedirs(os.path.join(lc.WORK, "empty"), exist_ok=True)
        self.mirror = os.path.join(lc.LIVE_DIR, args.name + ".events.jsonl")
        self.out = os.path.join(lc.LIVE_DIR, args.name + ".diagnoses.jsonl")
        self.windows = {}                     # record number -> window
        self.arrived = {}                     # record number -> local time it arrived
        self.cond = threading.Condition()
        self.last = {}                        # board -> time of its last investigation
        self.running, self.started, self.cost = 0, 0, 0.0
        self.lock = threading.Lock()
        with open(lp.POLICY) as f:
            self.tree = json.load(f)["tree"]
        self.done_ids = set()
        if os.path.exists(self.out):
            with open(self.out) as f:
                self.done_ids = {json.loads(l)["id"] for l in f}

    # ------------------------------------------------------------ copying the records
    def follow(self, q):
        have = len(lc.read_events(self.mirror))
        remote = f"{lc.SEED_DIR}/events/{self.args.name}.events.jsonl"
        cmd = f"tail -n +{have + 1} -F {remote} 2>/dev/null"
        self.tail = subprocess.Popen(["sh", "-c", cmd] if lc.SEED == "local" else lc.SSH + [lc.SEED, cmd],
                                     stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL,
                                     text=True, bufsize=1)
        p = self.tail
        with open(self.mirror, "a") as f:
            for line in p.stdout:
                if not line.endswith("\n"):
                    continue
                f.write(line)
                f.flush()
                q.put(json.loads(line))
        q.put(None)

    def wait_for(self, seq, timeout):
        with self.cond:
            self.cond.wait_for(lambda: seq in self.windows, timeout)
            return seq in self.windows

    # ------------------------------------------------------------ one investigation
    def agent(self, inv, seq, node):
        log = os.path.join(lc.WORK, inv + ".log")
        cfg = os.path.join(lc.WORK, inv + ".json")
        if os.path.exists(log):
            os.remove(log)
        with open(cfg, "w") as f:
            json.dump({"mcpServers": {"sensing": {
                "command": "uv", "args": ["run", "-q", "--with", "mcp<2", "python", os.path.join(REPO, "mcp_live.py")],
                "env": {"LIVE_EVENTS": self.mirror, "FLAG_SEQ": str(seq), "INV_ID": inv, "TOOL_LOG": log,
                        "TOOL_BUDGET": str(self.args.budget), "SEED_SSH": lc.SEED, "SEED_DIR": lc.SEED_DIR}}}}, f)
        nodes = sorted(self.windows[seq]["nodes"], key=int)
        let = list("ABCDEFGH")[:len(nodes)]
        import random
        random.Random(inv).shuffle(let)                      # the same renaming as in mcp_live.py
        letters = dict(zip(nodes, let))
        prompt = (f"Nodes: {', '.join(sorted(letters.values()))}. FLAGGED node: {letters[node]}. "
                  f"Investigate with the tools and give your diagnosis.")
        t = time.time()
        r = subprocess.run(["claude", "-p", "--tools", "", "--allowedTools", ",".join("mcp__sensing__" + x for x in TOOLS),
                            "--mcp-config", cfg, "--strict-mcp-config", "--no-session-persistence", "--model", self.args.model,
                            "--output-format", "json", "--system-prompt", SYSTEM],
                           input=prompt, capture_output=True, text=True, cwd=os.path.join(lc.WORK, "empty"), timeout=300)
        secs = time.time() - t
        try:
            d = json.loads(r.stdout)
        except ValueError:
            return {"error": (r.stderr or r.stdout)[:300], "secs": secs, "calls": [], "letters": letters}
        txt = d.get("result") or ""
        s, e = txt.find("{"), txt.rfind("}")
        try:
            ans = json.loads(txt[s:e + 1])
        except ValueError:
            ans = {"cause": "unknown", "parse_error": txt[:300]}
        calls = []
        if os.path.exists(log):
            with open(log) as f:
                calls = [json.loads(l) for l in f]
        return {"answer": ans, "calls": calls, "secs": secs, "cost": d.get("total_cost_usd", 0.0), "letters": letters,
                "model": list((d.get("modelUsage") or {}).keys()), "unsupported": unsupported(ans, calls),
                **({} if calls else {"error": "the agent made no tool call"})}

    def investigate(self, seq, node, kind):
        inv = f"{self.args.name}-s{seq}-n{node}"
        t_flag = self.arrived[seq]
        row = {"id": inv, "seq": seq, "node": int(node), "flag": kind, "t0_start": self.windows[seq]["t"]}
        box = {}
        th = None
        if not self.args.no_llm:
            th = threading.Thread(target=lambda: box.update(agent=self.agent(inv, seq, node)))
            th.start()
        if self.wait_for(seq + 3, 25):                         # the rule and the policy need at most t+3
            ep = {"id": inv, "node": int(node), "flag": kind,
                  "windows": [{"t": self.windows[s]["t"], "seq": s, "nodes": self.windows[s]["nodes"]}
                              for s in range(seq - 2, seq + 4)]}
            waited = self.arrived[seq + 3] - t_flag
            r = dg.hold_rule(ep)
            cause, calls = lp.run_policy(self.tree, lp.features(ep))
            row["episode"] = ep
            row["rule"] = {"cause": r["cause"], "node_faulty": r["node_faulty"], "calls": da.rule_calls(ep),
                           "secs": waited if r["delay"] else 0.0}
            row["policy"] = {"cause": cause, "node_faulty": cause in dg.FAULTY, "calls": len(calls),
                             "secs": waited if "W" in calls else 0.0}
        else:
            row["error"] = "the next three readings did not arrive"
        if th:
            th.join()
            row["agent"] = box.get("agent", {"error": "agent thread failed"})
        with self.lock:
            self.running -= 1
            self.cost += (row.get("agent") or {}).get("cost") or 0
            with open(self.out, "a") as f:
                f.write(json.dumps(row) + "\n")
            a = row.get("agent") or {}
            ans = a.get("answer") or {}
            tools = " > ".join(c["tool"].replace("request_", "").replace("_sensors", "").replace("get_recent_", "")
                               .replace("check_sensor_", "") for c in a.get("calls", []))
            print(f"[{time.strftime('%H:%M:%S')}] record {seq} board {node} ({kind})"
                  f"\n    rule   : {row.get('rule', {}).get('cause')}"
                  f"\n    policy : {row.get('policy', {}).get('cause')}"
                  + (f"\n    agent  : {ans.get('cause')}  in {a.get('secs', 0):.0f} s, {len(a.get('calls', []))} calls ({tools})"
                     f"\n             {str(ans.get('explanation', a.get('error', '')))[:230]}" if th else ""), flush=True)

    # ------------------------------------------------------------ main loop
    def run(self):
        q = queue.Queue()
        threading.Thread(target=self.follow, args=(q,), daemon=True).start()
        print(f"waiting for records of '{self.args.name}' from {lc.SEED} ... (Ctrl-C to stop)")
        forced, seen = self.args.force, 0
        while True:
            try:
                e = q.get(timeout=30 if seen else 600)
            except queue.Empty:
                print("no new record for 30 s: the receiver has stopped.")
                break
            if e is None:
                break
            if "health" not in e:
                raise SystemExit("these records were made by an older receiver (no 'health' field): copy the new "
                                 "link_receiver.py to the Seed (live_start.sh does it)")
            w = lc.window_of(e)
            with self.cond:
                self.windows[w["seq"]] = w
                self.arrived[w["seq"]] = time.time()
                self.cond.notify_all()
            seen += 1
            if seen == 1:
                print(f"first record {w['seq']}; boards {sorted(w['nodes'], key=int)}")
            line = "  ".join(f"n{n}:{'  - ' if v['p'] is None else format(v['p'], '.2f')}" for n, v in sorted(w["nodes"].items()))
            fl = lc.flags(w)
            if not self.args.quiet:
                print(f"  #{w['seq']:4d} {e['decision']:8s} {line}" + (f"   flag {fl}" if fl else ""), flush=True)
            if forced is not None and seq_ok(self.windows, w["seq"]):
                fl, forced = [(str(forced), "forced")], None
            now = time.time()
            for node, kind in fl:
                if not seq_ok(self.windows, w["seq"]) or f"{self.args.name}-s{w['seq']}-n{node}" in self.done_ids:
                    continue
                cool = self.args.health_cooldown if kind == "health" or int(node) in self.args.slow else self.args.cooldown
                if kind != "forced" and now - self.last.get(node, 0) < cool:
                    continue
                with self.lock:
                    if self.running >= self.args.parallel or self.started >= (1 if self.args.once else self.args.max):
                        continue
                    self.running += 1
                    self.started += 1
                self.last[node] = now
                threading.Thread(target=self.investigate, args=(w["seq"], node, kind)).start()
            if self.args.once and self.started and not self.running:
                break
        while self.running:
            time.sleep(0.5)
        print(f"{self.started} investigations written to {self.out}   LLM cost ${self.cost:.2f}")
        self.close()

    def close(self):
        """Stop the copying, here and on the Seed."""
        if getattr(self, "tail", None):
            self.tail.kill()
        try:
            lc.ssh(f"pkill -f '^tail -n .* -F {lc.SEED_DIR}/events/{self.args.name}.events.jsonl'", timeout=8)
        except Exception:                                   # noqa: BLE001
            pass


def seq_ok(windows, seq):
    return seq - 1 in windows and seq - 2 in windows


def unsupported(ans, calls):
    """True if the answer cites a number that no tool call showed, or cites it wrongly (more than 5% off)."""
    shown = {}
    for c in calls:
        for letter, win, field, val in c["revealed"]:
            shown[(letter, win, field)] = val
    ev = ans.get("evidence") or []
    if not isinstance(ev, list):
        return True
    for item in ev:
        try:
            key = (str(item["node"]).rstrip("*"), item["window"], item["field"])
            val = item["value"]
        except (KeyError, TypeError):
            return True
        if key not in shown:
            return True
        real = shown[key]
        if real is None or val is None:
            if real != val:
                return True
        else:
            try:
                if abs(float(val) - float(real)) > max(0.05 * abs(float(real)), 0.02):
                    return True
            except (TypeError, ValueError):
                return True
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True, help="the run name given to the receiver on the Seed")
    ap.add_argument("--no-llm", action="store_true", help="only the rule and the learned policy")
    ap.add_argument("--model", default=dg.MODEL)
    ap.add_argument("--budget", type=int, default=da.BUDGET, help="tool calls per investigation")
    ap.add_argument("--cooldown", type=float, default=20, help="seconds between two investigations of the same board")
    ap.add_argument("--health-cooldown", type=float, default=120, help="the same, for a board without usable data")
    ap.add_argument("--parallel", type=int, default=3)
    ap.add_argument("--slow", type=int, nargs="*", default=[], help="boards known to be broken: investigate them only "
                    "once per --health-cooldown, whatever the flag")
    ap.add_argument("--max", type=int, default=200, help="stop starting investigations after this many")
    ap.add_argument("--no-fast", action="store_true", help="do not offer request_fast_sampling (for replays: a recording "
                    "cannot give real fast readings)")
    ap.add_argument("--force", type=int, help="test: investigate this board once, at the first possible record")
    ap.add_argument("--once", action="store_true", help="with --force: stop after that investigation")
    ap.add_argument("--quiet", action="store_true", help="do not print every record")
    args = ap.parse_args()
    if args.no_fast:                 # the four tools and the instruction of the recorded test, nothing else
        global TOOLS, SYSTEM
        TOOLS, SYSTEM = da.TOOLS, da.SYSTEM
    sess = Session(args)
    try:
        sess.run()
    except KeyboardInterrupt:
        print("\nstopped. Investigations that were still running are not saved.")
        sess.close()
        os._exit(0)


if __name__ == "__main__":
    main()
