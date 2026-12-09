"""Compare three receivers on the SAME recorded packets (the Seed session, attacks included).

    uv run --with numpy --with cryptography replay_systems.py

  System 1  ordinary logging: every packet that can be read is used. No signature or freshness check.
            Decision = average of the boards' scores (rule C).
  System 2  signing + freshness: only packets that pass the link checks are used. Decision = rule C.
  System 3  signing + freshness + consistency: same packets as system 2. Decision = rule D
            (needs 2 boards, and says "unknown" if one board alone would change the answer).

The packets are replayed from <run>.raw.bin, which the Seed wrote BEFORE any checking, with the
arrival time of each packet. The challenges come from the signed records. Nothing here is live.

Tests:
  A  the traffic exactly as recorded (it contains our 147 test attacks)
  B  an attacker WITHOUT a key resends old recorded packets of the opposite room state (replay flood)
  C  one board WITH a valid key sends readings of the opposite room state (wrong but correctly signed)
"""

import collections
import hashlib
import hmac
import json
import os
import random
import struct
import sys

import link_receiver as lr
import offline_eval as oe

T = lr.TRAILER
RUN = "events/seed/seed1"
MARGIN = 5.0


def read_raw(path):
    out = []
    with open(path, "rb") as f:
        while True:
            h = f.read(10)
            if len(h) < 10:
                break
            t, n = struct.unpack("<dH", h)
            out.append((t, f.read(n)))
    return out


_amp = {}


def amplitude(pkt):
    """Signal data of a packet (cached). Works with or without the signature trailer."""
    k = id(pkt)
    if k not in _amp:
        payload = pkt[:-T] if len(pkt) > T and pkt[-T:-T + 4] == b"SIG1" else pkt
        _amp[k] = (payload[4] if len(payload) > 4 else 0, lr.csi_amplitude(payload))
    return _amp[k]


def decide_window(pkts, calib):
    """Features and both decisions for one window from a list of packets."""
    per_node = collections.defaultdict(list)
    for p in pkts:
        node, a = amplitude(p)
        if a is not None:
            per_node[node].append(a)
    scores = {}
    for node, frames in per_node.items():
        if node not in calib:
            continue
        n, shift, motion = lr.node_features(frames, calib[node])
        if shift is None:
            continue
        scores[node] = (lr.score(shift, calib[node]["threshold"]), min(1.0, n / 60))
    dec_c, dec_d, pbar, loo = lr.decide(scores)
    return dec_c, dec_d, {n: round(s[0], 3) for n, s in scores.items()}


class Link:
    """The receiver's link checks, replayed with recorded challenges and arrival times."""

    def __init__(self, events, keys):
        self.rx = lr.Receiver.__new__(lr.Receiver)
        self.rx.keys, self.rx.addr = keys, {}
        self.rx.seen = collections.defaultdict(set)
        self.rx.session = int(events[0]["session"], 16)
        self.rx.issued = {e["window"]: (bytes.fromhex(e["challenge_nonce"]), e["t_start"]) for e in events}

    def check(self, pkt, t):
        return self.rx.check(pkt, "0.0.0.0", t)


def classify_attacks(raw, keys):
    """Which recorded packets were sent by our attacker? Found from the bytes alone:
    a wrong signature (modify, forge) or an exact copy of an earlier packet (duplicate, replay, delay)."""
    seen, kinds = set(), {}
    for i, (t, p) in enumerate(raw):
        if len(p) <= T or p[-T:-T + 4] != b"SIG1":
            continue
        tr = p[-T:]
        key = keys.get(tr[4])
        ok = key is not None and hmac.compare_digest(hmac.new(key, p[:-T] + tr[:40], hashlib.sha256).digest(), tr[40:])
        if not ok:
            fixed = bytearray(p)
            fixed[30] ^= 1
            f_ok = key is not None and hmac.compare_digest(
                hmac.new(key, bytes(fixed[:-T]) + tr[:40], hashlib.sha256).digest(), tr[40:])
            kinds[i] = "modify" if f_ok else "forge"
        elif p in seen:
            kinds[i] = "copy"                      # duplicate, replay or delay: the same bytes sent again
        seen.add(p)
    return kinds


def resign(payload, like, key):
    """A correctly signed packet: new payload, link fields copied from a real packet of the same board."""
    t = like[-T:-T + 40]
    return payload + t + hmac.new(key, payload + t, hashlib.sha256).digest()


def main():
    events = [json.loads(l) for l in open(RUN + ".events.jsonl")]
    cal = json.load(open(RUN + ".calibration.json"))
    assert cal["version"] == events[0]["calibration"], "calibration file does not match the records"
    calib = {int(n): c for n, c in cal["nodes"].items()}
    keys = lr.load_board_keys(os.path.expanduser("~/.config/cognitum-sensing/keys"))
    raw = read_raw(RUN + ".raw.bin")
    t_first, t_last = events[0]["t_start"], events[-1]["t_end"]
    win_of = {e["window"]: e for e in events}
    starts = [(e["t_start"], e["window"]) for e in events]

    def arrival_window(t):
        w = None
        for ts, wn in starts:
            if ts <= t:
                w = wn
            else:
                break
        return w

    # ---- truth per window from the key presses
    segs = oe.truth_segments(RUN + ".labels.csv", MARGIN)
    truth = {}
    for e in events:
        for a, b, lab in segs:
            if a <= e["t_start"] and e["t_end"] <= b:
                truth[e["window"]] = "empty" if lab == "empty" else "occupied"
    n_emp = sum(v == "empty" for v in truth.values())
    n_occ = sum(v == "occupied" for v in truth.values())

    attack_kind = classify_attacks(raw, keys)
    in_range = [(i, t, p) for i, (t, p) in enumerate(raw) if t_first <= t < t_last + lr.WINDOW_S + lr.GRACE_S]

    def run(packets, label):
        """packets: list of (t, pkt, is_attack). Returns per-window decisions for the three systems and link stats."""
        link = Link(events, keys)
        plain, signed = collections.defaultdict(list), collections.defaultdict(list)
        st = collections.Counter()
        reasons = collections.Counter()
        for t, p, atk in sorted(packets, key=lambda x: x[0]):
            w_arr = arrival_window(t)
            readable = amplitude(p)[1] is not None
            if w_arr is not None and readable:
                plain[w_arr].append(p)
                st["plain_used_attack" if atk else "plain_used_real"] += 1
            w, what = link.check(p, t)
            if w is None and what == "wrong_challenge" and not atk and \
                    struct.unpack_from("<I", p, len(p) - T + 12)[0] not in link.rx.issued:
                st["outside"] += 1                 # answers a challenge from before or after the recorded records
                continue
            if w is None:
                reasons[("attack " if atk else "real ") + what] += 1
                st["signed_rejected_attack" if atk else "signed_rejected_real"] += 1
            else:
                signed[w].append(p)
                st["signed_used_attack" if atk else "signed_used_real"] += 1
            st["attack" if atk else "real"] += 1
        dec = {}
        for e in events:
            w = e["window"]
            c1, _, _ = decide_window(plain.get(w, []), calib)
            c2, d3, sc = decide_window(signed.get(w, []), calib)
            dec[w] = (c1, c2, d3, sc, len(signed.get(w, [])))
        return dec, st, reasons

    def accuracy(dec, only=None):
        out = []
        for k in range(3):
            c = collections.Counter()
            for w, tr in truth.items():
                if only and tr != only:
                    continue
                d = dec[w][k]
                c["right" if d == tr else "unknown" if d == "unknown" else "wrong"] += 1
            out.append(c)
        return out

    def show(title, dec, st=None, reasons=None):
        nonlocal n_occ, n_emp
        print(f"\n=== {title}")
        if st:
            print(f"  packets: {st['real']} real, {st['attack']} attack")
            print(f"  system 1 used {st['plain_used_attack']} of {st['attack']} attack packets, and {st['plain_used_real']} of {st['real']} real packets")
            print(f"  systems 2 and 3 used {st['signed_used_attack']} of {st['attack']} attack packets, "
                  f"rejected {st['signed_rejected_real']} of {st['real']} real packets")
            print(f"  rejection reasons: {dict(sorted(reasons.items()))}")
        rows = {}
        for only in ("occupied", "empty"):
            acc = accuracy(dec, only)
            n = n_occ if only == "occupied" else n_emp
            print(f"  truth {only:8s} ({n} windows):  " + "   ".join(
                f"S{k + 1} right {a['right']:3d} wrong {a['wrong']:3d} unknown {a['unknown']:3d}" for k, a in enumerate(acc)))
            rows[only] = [dict(a) for a in acc]
        return rows

    results = {"windows": {"occupied": n_occ, "empty": n_emp}}
    print(f"records {len(events)}, labelled windows: {n_occ} occupied, {n_emp} empty (margin {MARGIN:.0f} s around each key press)")

    # ---------------------------------------------------------------- A: as recorded
    base = [(t, p, i in attack_kind) for i, t, p in in_range]
    dec, st, reasons = run(base, "A")
    # fidelity: the replay must reproduce what the Seed itself recorded
    same_pk = sum(dec[e["window"]][4] == e["evidence"]["packets"] for e in events)
    same_c = sum(dec[e["window"]][1] == e["decision_C"] for e in events)
    same_d = sum(dec[e["window"]][2] == e["decision"] for e in events)
    print(f"replay check against the Seed's own records: same packet count in {same_pk}/{len(events)} windows, "
          f"same decision C in {same_c}/{len(events)}, same decision D in {same_d}/{len(events)}")
    kinds = collections.Counter(attack_kind[i] for i, t, p in in_range if i in attack_kind)
    print(f"attack packets found in the recording: {dict(kinds)}")
    periods = []
    for a, b, lab in segs:
        ws = [e["window"] for e in events if a <= e["t_start"] and e["t_end"] <= b]
        if ws:
            c = collections.Counter(dec[w][1] for w in ws); d = collections.Counter(dec[w][2] for w in ws)
            periods.append({"label": lab, "windows": len(ws), "C": dict(c), "D": dict(d)})
            print(f"  period {lab:7s} {len(ws):3d} windows   rule C {dict(c)}   rule D {dict(d)}")
    results["periods"] = periods
    results["A"] = {"stats": dict(st), "reasons": {k: v for k, v in reasons.items()}, "acc": show("A. Traffic as recorded (with our test attacks)", dec, st, reasons),
                    "fidelity": [same_pk, same_c, same_d, len(events)], "attack_kinds": dict(kinds)}

    # pools of real, accepted packets per board and room state (for tests B and C)
    link = Link(events, keys)
    pool = {"empty": collections.defaultdict(list), "occupied": collections.defaultdict(list)}
    real_by_window = collections.defaultdict(list)
    for i, t, p in in_range:
        if i in attack_kind:
            continue
        w, what = link.check(p, t)
        if w is None:
            continue
        real_by_window[w].append((t, p))
        if w in truth:
            pool[truth[w]][what].append((win_of[w]["t_start"], p))
    rng = random.Random(3)

    # ---------------------------------------------------------------- B: replay flood, no key
    for factor in (1, 3):
        extra, no_material = [], set()
        for w, tr in truth.items():
            other = "empty" if tr == "occupied" else "occupied"
            e = win_of[w]
            for node in (1, 2, 3):
                n_real = sum(1 for t, p in real_by_window[w] if p[-T + 4] == node)
                src = [q for ts, q in pool[other][node] if ts <= e["t_start"] - 6]   # only packets recorded earlier
                if not src:
                    no_material.add(w)
                    continue
                for _ in range(factor * n_real):
                    extra.append((e["t_start"] + rng.random() * lr.WINDOW_S, rng.choice(src), True))
        dec, st, reasons = run([b for b in base if not b[2]] + extra, "B")
        full_truth = dict(truth)
        for w in no_material:                       # the attacker had nothing recorded yet for these windows
            del truth[w]
        n_occ, n_emp = sum(v == "occupied" for v in truth.values()), sum(v == "empty" for v in truth.values())
        print(f"\n(test B: {len(no_material)} windows left out, the attacker had no earlier packets of the opposite state; "
              f"{n_occ} occupied and {n_emp} empty windows attacked)")
        results[f"B{factor}"] = {"stats": dict(st), "reasons": {k: v for k, v in reasons.items()},
                                 "acc": show(f"B. Attacker without a key resends old packets of the opposite state, {factor}x the real rate", dec, st, reasons),
                                 "windows": {"occupied": n_occ, "empty": n_emp}}
        truth.clear(); truth.update(full_truth)
        n_occ, n_emp = sum(v == "occupied" for v in truth.values()), sum(v == "empty" for v in truth.values())

    # ---------------------------------------------------------------- C: one board, valid key, wrong readings
    results["C"] = {}
    for node in (1, 2, 3):
        pk = [b for b in base if not b[2]]
        swapped = []
        for t, p, atk in pk:
            if len(p) > T and p[-T:-T + 4] == b"SIG1" and p[-T + 4] == node:
                w = struct.unpack_from("<I", p, len(p) - T + 12)[0]
                if w in truth:
                    other = "empty" if truth[w] == "occupied" else "occupied"
                    donor = rng.choice(pool[other][node])[1]
                    p = resign(donor[:-T], p, keys[node])
            swapped.append((t, p, False))
        dec, st, reasons = run(swapped, "C")
        results["C"][str(node)] = {"rejected_real": st["signed_rejected_real"],
                                   "acc": show(f"C. Node {node} sends correctly signed readings of the opposite state", dec, st, reasons)}

    with open("episodes/three_systems.json", "w") as f:
        json.dump(results, f, indent=1)
    print("\nsaved episodes/three_systems.json")


if __name__ == "__main__":
    main()
