#!/bin/sh
# Start a live session on the Seed. Run it in a terminal of its own; it stays in front and takes your key presses.
#
#   ./live_start.sh live2            (60 s empty-room calibration first)
#   ./live_start.sh live2 90         (90 s calibration)
#
# Then, in a SECOND terminal:   uv run live_agent.py --name live2
# Keys here: t (then leave the room for the calibration), e empty, s still, m moving, t entering/leaving,
#            1-4 = "I am causing a fault on that board now" (press again when it is over), Ctrl-C to stop.
set -e
NAME=${1:?give a run name, for example live2}
CAL=${2:-60}
SEED=${SEED_SSH:-genesis@169.254.42.1}
cd "$(dirname "$0")"
scp -q link_receiver.py live_control.py "$SEED:sensing/"
exec ssh -t "$SEED" "cd sensing && python3 link_receiver.py --name $NAME --calibrate-first $CAL --labels"
