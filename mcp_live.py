"""MCP server: the tools an agent uses to investigate ONE flagged board while the boards are running.

Started by live_agent.py, once per investigation. Environment:
  LIVE_EVENTS  local copy of the Seed's signed records, growing while the session runs
  FLAG_SEQ     record number of the reading that was flagged (called t0)
  INV_ID       name of this investigation (also fixes how boards are renamed to letters)
  TOOL_LOG     every call is written here with the numbers it showed
  TOOL_BUDGET  number of calls allowed (default 6)

Tools. The first four are the same as in the recorded test (mcp_diagnose.py); the data is now live.
  compare_sensors()                 score p of every board, for the readings available so far
  get_recent_evidence(node)         all five numbers of one board
  check_sensor_health(node)         signal strength, frame count, exact repeats
  request_observation_window()      really wait until three more readings (t+1, t+2, t+3) have arrived
  request_fast_sampling(node, s)    make one board (or "all") sample fast for up to 10 s, and return 1-second readings
At the start only t-2, t-1 and t0 can be seen, as in the recorded test.
"""

import json
import os
import random
import time

from mcp.server.fastmcp import FastMCP

import live_common as lc

EVENTS = os.environ["LIVE_EVENTS"]
T0 = int(os.environ["FLAG_SEQ"])
LOG = os.environ["TOOL_LOG"]
BUDGET = int(os.environ.get("TOOL_BUDGET", "6"))
WIN = ["t-2", "t-1", "t0", "t+1", "t+2", "t+3"]
FIELDS = ("p", "shift", "motion", "rssi", "frames")
STATE = {"upto": 3, "calls": 0, "fast_done": False}

_nodes = sorted(lc.window_of(lc.read_events(EVENTS)[T0])["nodes"], key=int)
_let = list("ABCDEFGH")[:len(_nodes)]
random.Random(os.environ["INV_ID"]).shuffle(_let)
LET = dict(zip(_nodes, _let))                # real board number (text) -> letter
NODE = {v: k for k, v in LET.items()}

mcp = FastMCP("sensing")


def _log(tool, arg, revealed, **extra):
    with open(LOG, "a") as f:
        f.write(json.dumps({"t": time.time(), "tool": tool, "arg": arg, "upto": STATE["upto"],
                            "revealed": revealed, **extra}) + "\n")


def _gate(tool, arg):
    if STATE["calls"] >= BUDGET:
        _log(tool, arg, [], refused="budget")
        return {"error": f"budget of {BUDGET} tool calls is used up. Give your final answer now."}
    STATE["calls"] += 1
    return None


def _left():
    return {"tool_calls_left": BUDGET - STATE["calls"], "readings_available": WIN[:STATE["upto"]]}


def _letter(x):
    x = (x or "").strip().upper().rstrip("*")
    return x if x in NODE else None


def _windows():
    """[(name, window)] for the readings that may be seen now."""
    ev = lc.read_events(EVENTS)
    return [(name, lc.window_of(ev[T0 - 2 + i])) for i, name in enumerate(WIN[:STATE["upto"]]) if T0 - 2 + i in ev]


def _wait_for(test, timeout):
    end = time.time() + timeout
    while time.time() < end:
        ev = lc.read_events(EVENTS)
        if test(ev):
            return ev
        time.sleep(0.25)
    return None


@mcp.tool()
def compare_sensors() -> dict:
    """Score p (0 to 1, above 0.5 = "a person is near me") of EVERY board for each reading available so far.
    Use it to see who agrees with the flagged board. Gives p only, not the other numbers."""
    err = _gate("compare_sensors", None)
    if err:
        return err
    out, rev = {}, []
    for name, w in _windows():
        out[name] = {LET[n]: v["p"] for n, v in sorted(w["nodes"].items(), key=lambda kv: LET[kv[0]])}
        rev += [[LET[n], name, "p", v["p"]] for n, v in w["nodes"].items()]
    _log("compare_sensors", None, rev)
    return {"p": out, **_left()}


@mcp.tool()
def get_recent_evidence(node: str) -> dict:
    """All five numbers (p, shift, motion, rssi, frames) of ONE board, for each reading available so far.
    `node` is the board's letter, for example "A"."""
    err = _gate("get_recent_evidence", node)
    if err:
        return err
    letter = _letter(node)
    if letter is None:
        _log("get_recent_evidence", node, [])
        return {"error": f"unknown board {node!r}. Boards are {sorted(NODE)}", **_left()}
    out, rev = {}, []
    for name, w in _windows():
        v = w["nodes"][NODE[letter]]
        out[name] = {k: v[k] for k in FIELDS}
        rev += [[letter, name, k, v[k]] for k in FIELDS]
    _log("get_recent_evidence", letter, rev)
    return {"node": letter, "readings": out, **_left()}


@mcp.tool()
def check_sensor_health(node: str) -> dict:
    """Health of ONE board: its signal strength (rssi), frame count, whether it delivered usable data, and
    whether its readings repeat exactly (a sign of frozen or replayed data). `node` is the board's letter."""
    err = _gate("check_sensor_health", node)
    if err:
        return err
    letter = _letter(node)
    if letter is None:
        _log("check_sensor_health", node, [])
        return {"error": f"unknown board {node!r}. Boards are {sorted(NODE)}", **_left()}
    rows, rev, vals = {}, [], []
    for name, w in _windows():
        v = w["nodes"][NODE[letter]]
        rows[name] = {"rssi": v["rssi"], "frames": v["frames"], "has_usable_data": v["p"] is not None}
        rev += [[letter, name, "rssi", v["rssi"]], [letter, name, "frames", v["frames"]]]
        vals.append((v["p"], v["shift"], v["motion"]))
    repeats = sum(1 for a, b in zip(vals, vals[1:]) if a == b and a[0] is not None)
    _log("check_sensor_health", letter, rev)
    return {"node": letter, "readings": rows, "exact_repeats_in_a_row": repeats,
            "healthy_ranges": {"rssi": "-25 to -60 dBm", "frames": "20 to 60 (more during fast sampling)"}, **_left()}


@mcp.tool()
def request_observation_window() -> dict:
    """Wait until three more readings (t+1, t+2, t+3) of every board have arrived (about 6 seconds). Can be used
    once. It returns no numbers itself: call the other tools again afterwards to see the new readings."""
    err = _gate("request_observation_window", None)
    if err:
        return err
    if STATE["upto"] == 6:
        _log("request_observation_window", "again", [])
        return {"error": "the extra readings are already available; there is nothing more to wait for", **_left()}
    t = time.time()
    ok = _wait_for(lambda ev: T0 + 3 in ev, 20)
    if ok is None:
        _log("request_observation_window", "timeout", [])
        return {"error": "no new readings arrived within 20 seconds (has the receiver stopped?)", **_left()}
    STATE["upto"] = 6
    _log("request_observation_window", None, [], waited=round(time.time() - t, 2))
    return {"waited_seconds": round(time.time() - t, 1), **_left()}


@mcp.tool()
def request_fast_sampling(node: str, seconds: float = 6) -> dict:
    """Make ONE board (its letter) or every board ("all") sample fast for `seconds` (2 to 10), then return what it
    measured, one reading PER SECOND instead of one per 2 seconds. In fast sampling a board spends all of its 50
    frames per second on the router's signal, about twice as many as normal, so each reading is steadier.
    Costs the waiting time (`seconds` plus about 5 s). Can be used once. Each board is limited to 20 s per minute.
    The fast readings are named f1, f2, ... and have p, shift, motion and frames (no rssi)."""
    err = _gate("request_fast_sampling", node)
    if err:
        return err
    if STATE["fast_done"]:
        _log("request_fast_sampling", "again", [])
        return {"error": "fast sampling was already used in this investigation", **_left()}
    want = sorted(NODE) if (node or "").strip().lower() == "all" else [_letter(node)]
    if want == [None]:
        _log("request_fast_sampling", node, [])
        return {"error": f"unknown board {node!r}. Boards are {sorted(NODE)}, or \"all\"", **_left()}
    seconds = max(2.0, min(10.0, float(seconds)))
    t = time.time()
    try:
        reply = json.loads(lc.ssh(f"cd {lc.SEED_DIR} && python3 live_control.py fast "
                                  f"{' '.join(NODE[x] for x in want)} --seconds {seconds}"))
    except (ValueError, OSError, Exception) as ex:          # noqa: BLE001  (any failure is reported to the agent)
        _log("request_fast_sampling", node, [], failed=str(ex)[:200])
        return {"error": "the Seed did not answer the request", **_left()}
    granted = reply.get("granted") or {}
    refused = {LET[n]: why for n, why in (reply.get("refused") or {}).items() if n in LET}
    if not granted:
        _log("request_fast_sampling", node, [], refused=refused, reply=reply)
        return {"error": "fast sampling was refused", "refused": refused or reply.get("error"), **_left()}
    STATE["fast_done"] = True
    last = max(g["last_window"] for g in granted.values())
    ev = _wait_for(lambda ev: any(e["window"] >= last for e in ev.values()), 40)
    if ev is None:
        _log("request_fast_sampling", node, [], granted=granted, failed="records did not arrive")
        return {"error": "the fast readings did not arrive within 40 seconds", **_left()}
    by_window = {e["window"]: e for e in ev.values()}
    out, rev, confirmed = {}, [], {}
    for n, g in granted.items():
        letter, i, pk, fp = LET[n], 0, 0, 0
        out[letter] = {}
        for w in range(g["first_window"], g["last_window"] + 1):
            h = (by_window.get(w) or {"health": {}})["health"].get(n) or {}
            pk, fp = pk + h.get("packets", 0), fp + h.get("fast_packets", 0)
            for half in h.get("half") or [None, None]:
                i += 1
                r = {"p": None, "shift": None, "motion": None, "frames": 0} if half is None else {
                    "p": None if half["p"] is None else round(half["p"], 3),
                    "shift": None if half["shift"] is None else round(1000 * half["shift"], 1),
                    "motion": None if half["motion"] is None else round(1000 * half["motion"], 1), "frames": half["frames"]}
                out[letter][f"f{i}"] = r
                rev += [[letter, f"f{i}", k, v] for k, v in r.items()]
        confirmed[letter] = {"packets": pk, "packets_marked_fast_by_the_board": fp, "board_switched_to_fast": pk > 0 and fp >= 0.8 * pk}
    if T0 + 3 in ev:
        STATE["upto"] = 6                      # that much time has passed: t+1..t+3 can now be seen too
    _log("request_fast_sampling", node, rev, granted=granted, refused=refused, confirmed=confirmed,
         waited=round(time.time() - t, 2))
    return {"fast_readings_one_per_second": out, "board_confirmation": confirmed, "refused": refused,
            "note": "a reading needs 20 frames; p is null when a board gave fewer. If board_switched_to_fast is false "
                    "the board did not change its sampling and these are ordinary frames.",
            "waited_seconds": round(time.time() - t, 1), **_left()}


if __name__ == "__main__":
    mcp.run()
