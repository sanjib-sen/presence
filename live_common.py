"""Shared by the live scripts (live_agent.py, mcp_live.py, live_score.py). Standard library only."""

import json
import os
import subprocess

SEED = os.environ.get("SEED_SSH", "genesis@169.254.42.1")
SEED_DIR = os.environ.get("SEED_DIR", "sensing")
LIVE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "events", "live")
WORK = os.path.expanduser("~/.cache/cognitum-live")          # tool logs, MCP configs, and an empty folder for the LLM
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=5", "-o", "ControlMaster=auto",
       "-o", "ControlPath=~/.ssh/cognitum-%r@%h", "-o", "ControlPersist=120"]
ACTIVE, QUIET = 0.5, 0.15


def ssh(command, timeout=20):
    """Run one command on the Seed; returns its output as text. SEED_SSH=local runs it on this machine (replay)."""
    if SEED == "local":
        return subprocess.run(command, shell=True, capture_output=True, text=True, timeout=timeout).stdout
    return subprocess.run(SSH + [SEED, command], capture_output=True, text=True, timeout=timeout).stdout


def window_of(e):
    """One signed record -> the five numbers per board, in the same form and units as the 146 test cases
    (shift and motion x1000). A board with no usable data keeps p, shift, motion = None."""
    nodes = {}
    for n, h in e["health"].items():
        v = e["nodes"].get(n)
        rssi = None if h["rssi"] is None else round(float(h["rssi"]), 1)
        if v is None:
            nodes[n] = {"p": None, "shift": None, "motion": None, "rssi": rssi, "frames": h.get("frames", h["packets"])}
        else:
            nodes[n] = {"p": round(v["p"], 3), "shift": round(1000 * v["shift"], 1), "motion": round(1000 * v["motion"], 1),
                        "rssi": rssi, "frames": v["frames"]}
    return {"seq": e["seq"], "window": e["window"], "t": e["t_start"], "nodes": nodes}


def flags(win):
    """Which boards to investigate at this window: [(node, kind)]. The same rule that picked the 146 test cases
    (fault_episodes.flags): health = no usable data or signal below -70 dBm; lone = the only board above 0.5;
    silent = below 0.15 while two or more others are above 0.5."""
    ns = win["nodes"]
    usable = {n: v for n, v in ns.items() if v["p"] is not None}
    out = [(n, "health") for n, v in ns.items() if v["p"] is None or (v["rssi"] is not None and v["rssi"] < -70)]
    act = [n for n, v in usable.items() if v["p"] > ACTIVE]
    if len(act) == 1 and len(usable) >= 3:
        out.append((act[0], "lone"))
    if len(act) >= 2:
        out += [(n, "silent") for n, v in usable.items() if v["p"] < QUIET]
    return out


def read_events(path):
    """All complete records in a (possibly growing) file, by record number."""
    out = {}
    if os.path.exists(path):
        with open(path) as f:
            for line in f:
                if line.endswith("\n"):
                    try:
                        e = json.loads(line)
                    except ValueError:
                        continue
                    out[e["seq"]] = e
    return out
