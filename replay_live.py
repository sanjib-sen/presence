"""Replay a recorded session as if it were happening now, and run the live agent on it. No boards needed.

    uv run --with cryptography --with numpy replay_live.py --name replay1                 # the Seed session, 10 minutes
    uv run --with cryptography --with numpy replay_live.py --name r2 --seconds 120 --no-llm

Simulated boards (simulate_boards.py) send the recorded packets at the recorded pace, signed again, to a receiver
(link_receiver.py) that runs on this machine with the calibration of the original session. live_agent.py follows
its records exactly as it follows the Seed's. At the end the recorded key-press labels are moved to the replay
clock and live_score.py scores the three methods.

This is a replay: the measurements are old, only their arrival is live. Fast sampling gives no real information
here, because a recording does not contain the extra router frames (the simulator repeats frames instead).
"""

import argparse
import csv
import os
import shutil
import subprocess
import sys
import time

REPO = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("--session", default="events/seed/seed1", help="recording: <session>.evidence.bin, .labels.csv, .calibration.json")
ap.add_argument("--name", required=True)
ap.add_argument("--seconds", type=float, default=10 ** 6)
ap.add_argument("--start", type=float, default=0, help="seconds into the recording to start from")
ap.add_argument("--faulty", type=int, nargs="*", default=[4], help="boards known broken in that session")
ap.add_argument("--known", nargs="*", default=["2:1796705140.1:1796705211.7:real_person"],
                help="BOARD:FROM:TO:CAUSE in the recording's clock (default: the Seed session's blocked board 2)")
ap.add_argument("agent_args", nargs="*", help="after --, passed to live_agent.py (for example --no-llm)")
args, extra = ap.parse_known_args()

work = os.path.expanduser(f"~/.cache/cognitum-live/replay-{args.name}")
shutil.rmtree(work, ignore_errors=True)
os.makedirs(os.path.join(work, "cfg"))
os.makedirs(os.path.join(work, "events"))
shutil.copy(os.path.join(REPO, args.session + ".calibration.json"), os.path.join(work, "cfg", "calibration.json"))
shutil.copy(os.path.join(REPO, "live_control.py"), work)
env = dict(os.environ, COGNITUM_CFG=os.path.join(work, "cfg"), SEED_SSH="local", SEED_DIR=work, PYTHONUNBUFFERED="1")
os.chdir(REPO)

sim = subprocess.Popen([sys.executable, "simulate_boards.py", args.session + ".evidence", "--seconds", str(args.seconds), "--start", str(args.start),
                        "--offset-file", os.path.join(work, "offset")], env=env,
                       stdout=open(os.path.join(work, "sim.log"), "w"), stderr=subprocess.STDOUT)
time.sleep(1.5)                      # the boards exist and their keys are written before the receiver starts
rx = subprocess.Popen([sys.executable, "link_receiver.py", "--name", args.name, "--out", os.path.join(work, "events")],
                      env=env, stdout=open(os.path.join(work, "rx.log"), "w"), stderr=subprocess.STDOUT)
try:
    ag = subprocess.Popen([sys.executable, "live_agent.py", "--name", args.name] + args.agent_args + extra, env=env)
    sim.wait()
    time.sleep(6)                    # let the last windows be decided
    rx.send_signal(2)
    ag.wait()
finally:
    for p in (sim, rx):
        if p.poll() is None:
            p.kill()

offset = float(open(os.path.join(work, "offset")).read())
with open(os.path.join(REPO, args.session + ".labels.csv")) as f, open(os.path.join(work, "events", args.name + ".labels.csv"), "w") as g:
    g.write("time,label\n")
    for r in csv.DictReader(f):
        g.write(f"{float(r['time']) + offset:.3f},{r['label']}\n")
known = []
for k in args.known:
    n, a, b, c = k.split(":")
    known.append(f"{n}:{float(a) + offset}:{float(b) + offset}:{c}")
subprocess.run([sys.executable, "live_score.py", "--name", args.name, "--faulty", *map(str, args.faulty),
                "--known", *known, "--pubkey", os.path.join(work, "events", "receiver_public_key.hex")], env=env)
print(f"logs: {work}")
