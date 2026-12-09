"""Offline decision replay: compare policy C (protected baseline) and policy D on identical windows.

    uv run --with numpy --with cryptography offline_eval.py --dev esp32/sessions/placement1 --test esp32/sessions/interleave1

For each labelled session: calibrate on the first part of its first empty period (exactly as
link_receiver.py --calibrate does), cut the rest into 2-second windows, score every node with the
receiver's own feature/score code, and decide with both policies. Ground truth comes from the
keypress labels; windows within --margin s of a label change, and the calibration windows, are not
scored. Then the same windows are re-scored with one node faulty (copies, never the original):

  liar     node reports its empty-room data with a valid key (authenticated false report)
  stuck    node repeats one old reading (stale data that still passes as current)
  dropout  node sends nothing usable

Metrics per policy (plan section 7): coverage = definite answers / windows; error = wrong definite
answers / definite answers; also occupied recall (unknown counts as a miss) and still-person recall.
"""

import argparse
import collections
import csv
import struct

import numpy as np

import link_receiver as lr


def load(path):
    out = []
    with open(path, "rb") as f:
        while hdr := f.read(10):
            t, n = struct.unpack("<dH", hdr)
            out.append((t, f.read(n)))
    return out


def truth_segments(labels_path, margin):
    with open(labels_path) as f:
        marks = [(float(r["time"]), r["label"]) for r in csv.DictReader(f) if not r["label"].startswith(("channel", "fault"))]
    segs = []
    for (t0, a), (t1, b) in zip(marks, marks[1:]):
        lab = "empty" if a == "transition" and b == "transition" else a
        if lab in ("empty", "still", "moving"):
            segs.append((t0 + margin, t1 - margin, lab))
    return segs


def calibrate(frames_by_node, t_end_s, t0):
    """Same math as link_receiver.calibrate, on frames recorded before t_end_s."""
    cal = {}
    for node, fr in frames_by_node.items():
        fr = [(a, r) for t, a, r in fr if t - t0 < t_end_s]
        if not fr:
            continue
        mode = collections.Counter(r for _, r in fr).most_common(1)[0][0]
        rows = [a for a, r in fr if abs(r - mode) <= 4]
        if len(rows) < 4 * lr.MIN_FRAMES:
            continue                       # too little data to calibrate (as in link_receiver.calibrate)
        A = np.vstack(rows)
        mean = A.mean(axis=0)
        active = mean > 0.2 * np.median(mean[mean > 0])
        An = A[:, active] / np.maximum(A[:, active].mean(axis=1, keepdims=True), 1e-6)
        half = len(An) // 2
        ref = An[:half].mean(axis=0)
        k = max(lr.MIN_FRAMES, int(len(An) / (t_end_s / lr.WINDOW_S)))
        shifts = [float(np.linalg.norm(An[i:i + k].mean(axis=0) - ref) / np.linalg.norm(ref))
                  for i in range(half, len(An) - k, k)]
        thr = lr.node_threshold(shifts)
        cal[node] = {"rssi_mode": mode, "active": active, "ref": An.mean(axis=0).tolist(), "threshold": thr}
    return cal


def windows(path, margin, cal_seconds):
    pk = load(path + ".bin")
    t0 = pk[0][0]
    frames = collections.defaultdict(list)
    for t, d in pk:
        d = d[:-lr.TRAILER] if d[-lr.TRAILER:-lr.TRAILER + 4] == b"SIG1" else d
        a = lr.csi_amplitude(d)
        if a is not None:
            frames[d[4]].append((t, a[0], a[1]))
    segs = truth_segments(path + ".labels.csv", margin)
    e0 = next(s for s in segs if s[2] == "empty")
    cal_end = max(e0[0], t0) - t0 + cal_seconds   # a recording may start after the first label
    cal = calibrate(frames, cal_end, t0)
    out = []
    for a, b, lab in segs:
        for w in np.arange(a, b - lr.WINDOW_S + 1e-9, lr.WINDOW_S):
            if w - t0 < cal_end:
                continue                                   # never score calibration data
            nodes = {}
            for node, fr in frames.items():
                if node not in cal:
                    continue
                sel = [(amp, r) for t, amp, r in fr if w <= t < w + lr.WINDOW_S]
                n, shift, motion = lr.node_features(sel, cal[node])
                if shift is not None:
                    nodes[node] = (lr.score(shift, cal[node]["threshold"]), min(1.0, n / 60))
            out.append((w - t0, lab, nodes))
    return out, cal


def fault(wins, kind, node):
    """Copy of the windows with `node` faulty."""
    empty_ps = [ws[node][0] for _, lab, ws in wins if lab == "empty" and node in ws]
    stuck = next((ws[node] for _, lab, ws in wins if node in ws), None)
    out = []
    for i, (t, lab, ws) in enumerate(wins):
        ws = dict(ws)
        if node in ws:
            if kind == "liar":
                ws[node] = (empty_ps[i % len(empty_ps)], ws[node][1])
            elif kind == "stuck":
                ws[node] = stuck
            elif kind == "dropout":
                del ws[node]
        out.append((t, lab, ws))
    return out


def metrics(wins, policy, params):
    n = definite = wrong = occ = occ_hit = still = still_hit = empty = false_occ = 0
    for _, lab, ws in wins:
        dc, dd, _, _ = lr.decide(ws, *params)
        d = dc if policy == "C" else dd
        truth = "empty" if lab == "empty" else "occupied"
        n += 1
        if d != "unknown":
            definite += 1
            wrong += d != truth
        if truth == "occupied":
            occ += 1
            occ_hit += d == "occupied"
        else:
            empty += 1
            false_occ += d == "occupied"
        if lab == "still":
            still += 1
            still_hit += d == "occupied"
    nan = float("nan")
    return {"coverage": definite / n if n else nan, "error": wrong / definite if definite else nan,
            "occ_recall": occ_hit / occ if occ else nan, "still_recall": still_hit / still if still else nan,
            "false_occ": false_occ / empty if empty else nan}


LOS = (0.05, 0.1, 0.15, 0.2, 0.25, 0.3)
HIS = (0.2, 0.25, 0.3, 0.35, 0.4, 0.5, 0.6, 0.7)
GRID = {"C": [(lo, hi, 0, 9.0) for lo in LOS for hi in HIS if hi > lo],
        "D": [(lo, hi, mn, loo) for lo in LOS for hi in HIS if hi > lo for mn in (2, 3) for loo in (0.2, 0.3, 0.4, 0.5)]}


def tune(wins, policy, min_cov):
    """Lowest error with coverage >= min_cov on the development windows (ties: higher coverage)."""
    best = None
    for params in GRID[policy]:
        m = metrics(wins, policy, params)
        if m["coverage"] >= min_cov and m["error"] == m["error"]:
            key = (m["error"], -m["coverage"])
            if best is None or key < best[0]:
                best = (key, params)
    return best[1] if best else GRID[policy][0]


def faults(wins, nodes):
    yield "clean", wins
    for k in ("liar", "stuck", "dropout"):
        for n in nodes:
            yield f"{k} node {n}", fault(wins, k, n)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dev", required=True, help="development session: thresholds are chosen here")
    ap.add_argument("--test", required=True, help="held-out session: results are reported here")
    ap.add_argument("--margin", type=float, default=5)
    ap.add_argument("--cal-seconds", type=float, default=40)
    ap.add_argument("--min-coverage", type=float, default=0.6)
    args = ap.parse_args()

    dev, _ = windows(args.dev, args.margin, args.cal_seconds)
    test, cal = windows(args.test, args.margin, args.cal_seconds)
    nodes = sorted(cal)
    chosen = {pol: tune(dev, pol, args.min_coverage) for pol in ("C", "D")}
    print(f"dev {args.dev}: {len(dev)} windows   test {args.test}: {len(test)} windows "
          f"{dict(collections.Counter(lab for _, lab, _ in test))}")
    for pol, prm in chosen.items():
        print(f"  policy {pol} chosen on dev (min coverage {args.min_coverage}): lo={prm[0]} hi={prm[1]}"
              + (f" min_nodes={prm[2]} loo_max={prm[3]}" if pol == "D" else ""))

    print(f"\nTEST, chosen settings     {'pol':3} {'coverage':>8} {'error':>6} {'occ rec':>7} {'still rec':>9} {'false occ':>9}")
    rows = collections.defaultdict(list)
    for name, ws in faults(test, nodes):
        for pol in ("C", "D"):
            m = metrics(ws, pol, chosen[pol])
            rows[(name.split(" ")[0], pol)].append(m)
            print(f"  {name:24} {pol:3} {m['coverage']:8.2f} {m['error']:6.2f} {m['occ_recall']:7.2f}"
                  f" {m['still_recall']:9.2f} {m['false_occ']:9.2f}")
    print("\nTEST, averaged over the faulty node   pol coverage  error")
    for (kind, pol), ms in rows.items():
        print(f"  {kind:34} {pol:3} {np.mean([m['coverage'] for m in ms]):8.2f} {np.nanmean([m['error'] for m in ms]):6.2f}")

    print("\nTEST, matched coverage (descriptive): lowest error each policy reaches at coverage >= X")
    for name in ("clean", "liar"):
        sets = [ws for nm, ws in faults(test, nodes) if nm.startswith(name)]
        line = []
        for x in (0.5, 0.6, 0.7, 0.8, 0.9):
            cell = []
            for pol in ("C", "D"):
                errs = [np.nanmean([metrics(ws, pol, prm)["error"] for ws in sets]) for prm in GRID[pol]
                        if np.mean([metrics(ws, pol, prm)["coverage"] for ws in sets]) >= x]
                cell.append(f"{min(errs):.2f}" if errs else "  - ")
            line.append(f"cov>={x}: C {cell[0]} D {cell[1]}")
        print(f"  {name:6} " + " | ".join(line))


if __name__ == "__main__":
    main()
