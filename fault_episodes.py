"""Build fault-diagnosis episodes from the recorded sessions (natural + injected), with ground truth.

    uv run --with numpy --with cryptography fault_episodes.py

For every session, each node gets per-2-second-window features (same code as the receiver):
  p       occupancy score 0..1          shift   distance from empty-room profile (x1000)
  motion  frame-to-frame change (x1000) rssi    median router signal (dBm)
  frames  router frames in the window
A deterministic detector flags a node at window t when it disagrees with the others
(LONE: only it is active; SILENT: it is quiet while 2+ others are active) or its health is
abnormal (very weak signal, too few frames). An episode = that node + all nodes over windows
t-2..t+3 (stage 1 shows t-2..t0; stage 2 adds t+1..t+3, the "hold until the next interval").

Ground truth comes only from the keypress labels and conditions known independently of the data
(which board was broken when), never from the detector's own outcome:
  real_person        lone node active and a person really was in the room
  not_in_view        silent node while a person was in the room, node healthy (normal)
  transient_noise    lone node active, room empty, node not known to be faulty
  faulty_hardware    node known broken in that period (drift / reboot shift / no antenna)
  stuck_or_replayed  (injected) node repeats one old reading
  false_report       (injected) healthy-looking node reports empty-room data while a person is present
Injected episodes modify COPIES of real windows; originals are never changed.
Writes episodes/episodes.jsonl.
"""

import collections
import csv
import json
import os
import random
import struct

import numpy as np

import link_receiver as lr
import offline_eval as oe

SESSIONS = {
    # name: (packets file, labels file, faulty periods {node: (from_s, to_s)} in seconds from start)
    "placement1": ("esp32/sessions/placement1.bin", "esp32/sessions/placement1.labels.csv",
                   {4: (345, 1e9)}),            # node 4 unplugged ~307-350 s, profile shifted after reboot
    "interleave1": ("esp32/sessions/interleave1.bin", "esp32/sessions/interleave1.labels.csv",
                    {4: (330, 1e9)}),           # node 4 drift + tripled noise from ~330 s (loose antenna)
    "live1": ("events/live1.evidence.bin", "events/live1.labels.csv",
              {4: (0, 1e9)}),                   # node 4 antenna connector broken off (-77 dBm)
    "seed1": ("events/seed/seed1.evidence.bin", "events/seed/seed1.labels.csv",
              {4: (0, 1e9)}),                   # receiver on the Cognitum Seed; node 4 still without antenna
}
NATURAL_ONLY = {"seed1"}                        # no injected faults: a fully real session
# Session notes (observed independently of any method): while the person sat still at spot 2 in seed1,
# node 2 produced almost no usable frames, and it was normal before and after -> the person blocked its link.
KNOWN_EVENTS = {"seed1": [(2, 1796705140.1, 1796705211.7, "real_person")]}
CAUSES = ["real_person", "not_in_view", "transient_noise", "faulty_hardware", "stuck_or_replayed", "false_report"]
FAULTY = {"faulty_hardware", "stuck_or_replayed", "false_report"}
ACTIVE, QUIET = 0.5, 0.15


def session_windows(name):
    path, labels, faulty = SESSIONS[name]
    pk = oe.load(path)
    t0 = pk[0][0]
    frames = collections.defaultdict(list)
    for t, d in pk:
        d = d[:-lr.TRAILER] if d[-lr.TRAILER:-lr.TRAILER + 4] == b"SIG1" else d
        a = lr.csi_amplitude(d)
        if a is not None:
            frames[d[4]].append((t, a[0], a[1]))
    segs = oe.truth_segments(labels, 3)
    e0 = next(s for s in segs if s[2] == "empty")
    cal_end = max(e0[0], t0) - t0 + 40            # a recording may start after the first label
    cal = oe.calibrate(frames, cal_end, t0)
    wins = []
    for a, b, lab in segs:
        for w in np.arange(a, b - lr.WINDOW_S + 1e-9, lr.WINDOW_S):
            ts = w - t0
            if ts < cal_end:
                continue
            nodes = {}
            for node, fr in frames.items():
                sel = [(amp, r) for t, amp, r in fr if w <= t < w + lr.WINDOW_S]
                if node not in cal:              # never calibrated: no usable data
                    nodes[node] = {"p": None, "shift": None, "motion": None,
                                   "rssi": float(np.median([r for _, r in sel])) if sel else None, "frames": len(sel)}
                    continue
                rssi = float(np.median([r for _, r in sel])) if sel else None
                n, shift, motion = lr.node_features(sel, cal[node])
                if shift is None:
                    nodes[node] = {"p": None, "shift": None, "motion": None, "rssi": rssi, "frames": n}
                else:
                    nodes[node] = {"p": round(lr.score(shift, cal[node]["threshold"]), 3),
                                   "shift": round(1000 * shift, 1), "motion": round(1000 * motion, 1),
                                   "rssi": None if rssi is None else round(rssi, 1), "frames": n}
            known_faulty = {n for n, (fa, fb) in faulty.items() if fa <= ts < fb}
            known = {n: c for n, a, b, c in KNOWN_EVENTS.get(name, []) if a <= w and w + lr.WINDOW_S <= b}
            wins.append({"t": round(ts, 1), "label": lab, "nodes": nodes, "known_faulty": known_faulty, "known": known})
    return wins


def flags(win):
    """Deterministic detector at one window: [(node, kind)]."""
    ns = win["nodes"]
    usable = {n: v for n, v in ns.items() if v["p"] is not None}
    out = []
    for n, v in ns.items():
        if v["p"] is None or (v["rssi"] is not None and v["rssi"] < -70):
            out.append((n, "health"))
    act = [n for n, v in usable.items() if v["p"] > ACTIVE]
    if len(act) == 1 and len(usable) >= 3:
        out.append((act[0], "lone"))
    if len(act) >= 2:
        out += [(n, "silent") for n, v in usable.items() if v["p"] < QUIET]
    return out


def natural_truth(win, node, kind):
    present = win["label"] in ("still", "moving")
    if node in win["known_faulty"]:
        return "faulty_hardware"
    if node in win.get("known", {}):
        return win["known"][node]
    if kind == "lone":
        return "real_person" if present else "transient_noise"
    if kind == "silent" and present:
        return "not_in_view"
    return None


def build(seed=7):
    rng = random.Random(seed)
    episodes = []
    for name in SESSIONS:
        wins = session_windows(name)
        last = collections.defaultdict(lambda: -99)
        for i in range(2, len(wins) - 3):
            ctx = wins[i - 2:i + 4]
            if any(abs(ctx[k + 1]["t"] - ctx[k]["t"] - 2) > 0.2 for k in range(5)):
                continue                       # episode must not span a label change
            for node, kind in flags(wins[i]):
                if i - last[node] < 5:          # one episode per node per 10 s: limits correlation
                    continue
                truth = natural_truth(wins[i], node, kind)
                if truth is None:
                    continue
                last[node] = i
                episodes.append({"id": f"{name}-t{wins[i]['t']:.0f}-n{node}", "session": name, "source": "natural",
                                 "node": node, "flag": kind, "truth": truth,
                                 "windows": [{"t": w["t"], "nodes": w["nodes"]} for w in ctx]})
        if name in NATURAL_ONLY:
            continue
        # injected faults on copies of real windows (healthy nodes only)
        healthy = sorted({n for w in wins for n in w["nodes"]} - set(SESSIONS[name][2]))
        idx_empty = [i for i in range(2, len(wins) - 3) if all(w["label"] == "empty" for w in wins[i - 2:i + 4])]
        idx_occ = [i for i in range(2, len(wins) - 3) if all(w["label"] != "empty" for w in wins[i - 2:i + 4])]
        for kind in ("stuck_or_replayed", "false_report", "faulty_hardware"):
            pool = idx_occ if kind == "false_report" else idx_empty
            made = 0
            for i in rng.sample(pool, len(pool)):
                if made >= 6:
                    break
                node = rng.choice(healthy)
                ctx = json.loads(json.dumps([{"t": w["t"], "nodes": {str(k): v for k, v in w["nodes"].items()}}
                                              for w in wins[i - 2:i + 4]]))
                k = str(node)
                if kind == "stuck_or_replayed":     # freeze the node on one old 'active' reading
                    src = [w["nodes"][node] for w in wins if node in w["nodes"] and (w["nodes"][node]["p"] or 0) > 0.6]
                    if not src:
                        continue
                    frozen = rng.choice(src)
                    for w in ctx:
                        w["nodes"][k] = dict(frozen)
                elif kind == "false_report":         # node really saw the person: replace with empty-room data
                    if not all((w["nodes"].get(k, {}).get("p") or 0) > 0.5 for w in ctx[1:4]):
                        continue
                    src = [w["nodes"][node] for w in wins if w["label"] == "empty" and node in w["nodes"]
                           and w["nodes"][node]["p"] is not None]
                    for w, v in zip(ctx, rng.sample(src, len(ctx))):   # distinct windows, never repeated
                        w["nodes"][k] = dict(v)
                else:                                # drift ramp: shift and noise grow on one node
                    for j, w in enumerate(ctx):
                        v = w["nodes"][k]
                        if v["p"] is None:
                            break
                        v["shift"] = round(v["shift"] * (2 + j), 1)
                        v["motion"] = round(v["motion"] * (1.5 + 0.5 * j), 1)
                        v["p"] = round(min(0.99, 0.35 + 0.12 * j + v["p"] / 4), 3)
                    else:
                        pass
                    if any(w["nodes"][k]["p"] is None for w in ctx):
                        continue
                made += 1
                episodes.append({"id": f"{name}-inj-{kind}-{made}-n{node}", "session": name, "source": "injected",
                                 "node": node, "flag": "injected", "truth": kind,
                                 "windows": [{"t": w["t"], "nodes": {int(a): b for a, b in w["nodes"].items()}}
                                             for w in ctx]})
    return episodes


def cap(eps, per_group=12, seed=11):
    """At most per_group episodes per (session, truth), chosen at random, so one easy case cannot dominate."""
    rng = random.Random(seed)
    groups = collections.defaultdict(list)
    for e in eps:
        groups[(e["session"], e["truth"])].append(e)
    out = []
    for k in sorted(groups):
        g = groups[k]
        out += g if len(g) <= per_group else rng.sample(g, per_group)
    return out


def main():
    eps = cap(build())
    os.makedirs("episodes", exist_ok=True)
    with open("episodes/episodes.jsonl", "w") as f:
        for e in eps:
            f.write(json.dumps(e) + "\n")
    c = collections.Counter((e["session"], e["truth"]) for e in eps)
    print(f"{len(eps)} episodes -> episodes/episodes.jsonl")
    for s in SESSIONS:
        print(f"  {s:12} " + "  ".join(f"{t}: {c[(s, t)]}" for t in CAUSES if c[(s, t)]))
    print("  by truth: " + str(dict(collections.Counter(e["truth"] for e in eps))))


if __name__ == "__main__":
    main()
