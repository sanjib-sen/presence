"""MCP server: the measurement tools an agent can use to investigate ONE flagged board.

    EPISODE=<episode id> TOOL_LOG=<file> uv run --with "mcp<2" mcp_diagnose.py

The data comes from one recorded test case (episodes/episodes.jsonl). Boards appear as shuffled letters.
At the start only the readings t-2, t-1, t0 exist. The readings t+1, t+2, t+3 exist only after
request_observation_window(), which stands for waiting 6 seconds.

Every call is written to TOOL_LOG, with exactly which numbers it revealed. There is a budget of calls.

Tools
  compare_sensors()               score p of every board, for the readings that exist
  get_recent_evidence(node)       all five numbers of one board
  check_sensor_health(node)       signal strength, frame count, and whether readings repeat exactly
  request_observation_window()    wait 6 seconds for three more readings (once)
"""

import json
import os
import time

from mcp.server.fastmcp import FastMCP

import diagnose as dg

os.chdir(os.path.dirname(os.path.abspath(__file__)))     # the episode file path is relative to the project
BUDGET = int(os.environ.get("TOOL_BUDGET", "6"))
EP = next(e for e in dg.load() if e["id"] == os.environ["EPISODE"])
LOG = os.environ["TOOL_LOG"]
LET = dg.letters(EP)                       # real node id (str) -> letter
NODE = {v: k for k, v in LET.items()}      # letter -> real node id
STATE = {"upto": 3, "calls": 0}

mcp = FastMCP("sensing")


def _log(tool, arg, revealed):
    with open(LOG, "a") as f:
        f.write(json.dumps({"t": time.time(), "tool": tool, "arg": arg, "upto": STATE["upto"], "revealed": revealed}) + "\n")


def _gate(tool, arg):
    """Count the call. Returns an error dict if the budget is used up."""
    if STATE["calls"] >= BUDGET:
        _log(tool, arg, [])
        return {"error": f"budget of {BUDGET} tool calls is used up. Give your final answer now."}
    STATE["calls"] += 1
    return None


def _left():
    return {"tool_calls_left": BUDGET - STATE["calls"], "readings_available": dg.WIN[:STATE["upto"]]}


def _node(letter):
    letter = (letter or "").strip().upper().rstrip("*")
    return letter if letter in NODE else None


@mcp.tool()
def compare_sensors() -> dict:
    """Score p (0 to 1, above 0.5 = "a person is near me") of EVERY board for each reading that exists so far.
    Use it to see who agrees with the flagged board. Gives p only, not the other numbers."""
    err = _gate("compare_sensors", None)
    if err:
        return err
    out, rev = {}, []
    for name, w in zip(dg.WIN[:STATE["upto"]], EP["windows"][:STATE["upto"]]):
        out[name] = {LET[n]: v["p"] for n, v in sorted(w["nodes"].items(), key=lambda kv: LET[kv[0]])}
        rev += [[LET[n], name, "p"] for n in w["nodes"]]
    _log("compare_sensors", None, rev)
    return {"p": out, **_left()}


@mcp.tool()
def get_recent_evidence(node: str) -> dict:
    """All five numbers (p, shift, motion, rssi, frames) of ONE board, for each reading that exists so far.
    `node` is the board's letter, for example "A"."""
    err = _gate("get_recent_evidence", node)
    if err:
        return err
    letter = _node(node)
    if letter is None:
        _log("get_recent_evidence", node, [])
        return {"error": f"unknown board {node!r}. Boards are {sorted(NODE)}", **_left()}
    out, rev = {}, []
    for name, w in zip(dg.WIN[:STATE["upto"]], EP["windows"][:STATE["upto"]]):
        v = w["nodes"][NODE[letter]]
        out[name] = {k: v[k] for k in dg.FIELDS}
        rev += [[letter, name, k] for k in dg.FIELDS]
    _log("get_recent_evidence", letter, rev)
    return {"node": letter, "readings": out, **_left()}


@mcp.tool()
def check_sensor_health(node: str) -> dict:
    """Health of ONE board: its signal strength (rssi), frame count, whether it delivered usable data, and
    whether its readings repeat exactly (a sign of frozen or replayed data). `node` is the board's letter."""
    err = _gate("check_sensor_health", node)
    if err:
        return err
    letter = _node(node)
    if letter is None:
        _log("check_sensor_health", node, [])
        return {"error": f"unknown board {node!r}. Boards are {sorted(NODE)}", **_left()}
    rows, rev, vals = {}, [], []
    for name, w in zip(dg.WIN[:STATE["upto"]], EP["windows"][:STATE["upto"]]):
        v = w["nodes"][NODE[letter]]
        rows[name] = {"rssi": v["rssi"], "frames": v["frames"], "has_usable_data": v["p"] is not None}
        rev += [[letter, name, "rssi"], [letter, name, "frames"]]
        vals.append((v["p"], v["shift"], v["motion"]))
    repeats = sum(1 for a, b in zip(vals, vals[1:]) if a == b and a[0] is not None)
    _log("check_sensor_health", letter, rev)
    return {"node": letter, "readings": rows, "exact_repeats_in_a_row": repeats,
            "healthy_ranges": {"rssi": "-25 to -60 dBm", "frames": "20 to 60"}, **_left()}


@mcp.tool()
def request_observation_window() -> dict:
    """Wait 6 seconds so that three more readings (t+1, t+2, t+3) of every board exist. Can be used once.
    It returns no numbers itself: call the other tools again afterwards to see the new readings."""
    err = _gate("request_observation_window", None)
    if err:
        return err
    if STATE["upto"] == 6:
        _log("request_observation_window", "again", [])
        return {"error": "the extra readings already exist; there is nothing more to wait for", **_left()}
    STATE["upto"] = 6
    _log("request_observation_window", None, [])
    return {"waited_seconds": 6, **_left()}


if __name__ == "__main__":
    mcp.run()
