"""Score a labelled session: can each board tell empty / still / moving apart?

    uv run --with numpy analyse_session.py esp32/sessions/placement1

Reads <name>.bin and <name>.labels.csv from record_session.py. Splits the raw CSI of
each board into 2-second windows and computes two features per window:

  motion  = median frame-to-frame change of the gain-normalised amplitude profile
            (moves when something in the room moves)
  shift   = distance of the window's average profile from the empty-room average
            (can move when a person is present but still, if the channel is stable)

The empty-room average comes from the first half of the empty period only, and the
scores use the second half, so a window is never compared with itself.
Windows within --margin seconds of a label change are dropped (people were moving
between states). AUC = chance that a random window of the second state scores higher
than a random window of the first: 0.5 = no separation, 1.0 = perfect.
"""

import argparse
import collections
import csv
import struct

import numpy as np

RAW = 0xC5110001


def load(path):
    out = []
    with open(path, "rb") as f:
        while hdr := f.read(10):
            t, n = struct.unpack("<dH", hdr)
            out.append((t, f.read(n)))
    return out


def frames(pk, node):
    ts, rssi, amps = [], [], []
    for t, d in pk:
        if len(d) >= 20 and d[4] == node and struct.unpack_from("<I", d)[0] == RAW:
            n_sub = struct.unpack_from("<H", d, 6)[0]
            if n_sub != 128 or len(d) < 20 + 2 * n_sub:
                continue
            iq = np.frombuffer(d, dtype=np.int8, offset=20, count=2 * n_sub).astype(np.float32)
            ts.append(t)
            rssi.append(struct.unpack_from("<b", d, 16)[0])
            amps.append(np.hypot(iq[0::2], iq[1::2]))
    ts, rssi, A = np.array(ts), np.array(rssi), np.vstack(amps)
    mode = collections.Counter(rssi.tolist()).most_common(1)[0][0]
    keep = np.abs(rssi - mode) <= 4                      # the router's frames, not other transmitters
    ts, A = ts[keep], A[keep]
    mean = A.mean(axis=0)
    active = mean > 0.2 * np.median(mean[mean > 0])
    An = A[:, active] / np.maximum(A[:, active].mean(axis=1, keepdims=True), 1e-6)
    return ts, An


def auc(neg, pos):
    neg, pos = np.asarray(neg), np.asarray(pos)
    if not len(neg) or not len(pos):
        return float("nan")
    return float(((pos[:, None] > neg[None, :]).mean() + 0.5 * (pos[:, None] == neg[None, :]).mean()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("session", help="path without extension, e.g. esp32/sessions/placement1")
    ap.add_argument("--win", type=float, default=2.0)
    ap.add_argument("--margin", type=float, default=5.0)
    args = ap.parse_args()

    pk = load(args.session + ".bin")
    with open(args.session + ".labels.csv") as f:
        marks = [(float(r["time"]), r["label"]) for r in csv.DictReader(f)]
    marks = [(t, lab) for t, lab in marks if not lab.startswith("channel_change")]
    # the stretch between two consecutive "transition" marks is the empty room (person outside)
    segs = []
    for (t0, a), (t1, b) in zip(marks, marks[1:]):
        lab = "empty" if a == "transition" and b == "transition" else a
        if lab in ("empty", "still", "moving"):
            segs.append((t0 + args.margin, t1 - args.margin, lab))
    start = pk[0][0]
    print("Segments used (s from start): " + ", ".join(f"{lab} {a - start:.0f}-{b - start:.0f}" for a, b, lab in segs))

    nodes = sorted({d[4] for _, d in pk if len(d) >= 20 and struct.unpack_from("<I", d)[0] == RAW})
    summary = {}
    for node in nodes:
        ts, An = frames(pk, node)
        diff = np.abs(np.diff(An, axis=0)).mean(axis=1)
        rows = []
        for a, b, lab in segs:
            for w in np.arange(a, b - args.win + 1e-9, args.win):
                m = (ts >= w) & (ts < w + args.win)
                if m.sum() < 20:                         # board unplugged or too few frames
                    continue
                idx = np.where(m)[0]
                rows.append((w, lab, float(np.median(diff[idx[idx < len(diff)]])), An[m].mean(axis=0)))
        empty = [r for r in rows if r[1] == "empty"]
        half = len(empty) // 2
        ref = np.mean([r[3] for r in empty[:half]], axis=0)
        test = [r for r in rows if not (r[1] == "empty" and r in empty[:half])]
        feats = collections.defaultdict(lambda: {"motion": [], "shift": []})
        for _, lab, mo, prof in test:
            feats[lab]["motion"].append(mo)
            feats[lab]["shift"].append(float(np.linalg.norm(prof - ref) / np.linalg.norm(ref)))
        print(f"\n=== node {node}: {len(ts)} router frames ===")
        print("  state    windows   motion (median, IQR)        shift x1000 (median, IQR)")
        for lab in ("empty", "still", "moving"):
            f = feats[lab]
            if not f["motion"]:
                continue
            mo, sh = np.array(f["motion"]), 1000 * np.array(f["shift"])
            print(f"  {lab:8} {len(mo):5}     {np.median(mo):.4f} ({np.percentile(mo, 25):.4f}-{np.percentile(mo, 75):.4f})"
                  f"     {np.median(sh):6.1f} ({np.percentile(sh, 25):.1f}-{np.percentile(sh, 75):.1f})")
        res = {}
        for feat in ("motion", "shift"):
            for a, b in (("empty", "moving"), ("empty", "still"), ("still", "moving")):
                res[(feat, a, b)] = auc(feats[a][feat], feats[b][feat])
        summary[node] = res
        print("  AUC          empty→moving  empty→still  still→moving")
        for feat in ("motion", "shift"):
            print(f"  {feat:8}     {res[(feat, 'empty', 'moving')]:8.2f}    {res[(feat, 'empty', 'still')]:8.2f}"
                  f"    {res[(feat, 'still', 'moving')]:8.2f}")


if __name__ == "__main__":
    main()
