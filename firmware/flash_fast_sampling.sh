#!/bin/sh
# Put the fast-sampling firmware on ONE board over USB. Only the program is replaced: the board keeps its Wi-Fi
# settings, node number and key, so it needs no new provisioning.
#
#   ls /dev/cu.usbmodem*                                   (find the port after plugging the board in)
#   firmware/flash_fast_sampling.sh /dev/cu.usbmodem1101
#   firmware/flash_fast_sampling.sh /dev/cu.usbmodem1101 firmware/signed-csi-node-v1.bin     (go back to the old one)
set -e
PORT=${1:?give the serial port, for example /dev/cu.usbmodem1101}
cd "$(dirname "$0")"
BIN=${2:-signed-csi-node-v2-fast.bin}
[ -f "$BIN" ] || BIN="../$2"
uv run -q --with "esptool>=5.0" python -m esptool --chip esp32s3 --port "$PORT" --baud 460800 write-flash 0x20000 "$BIN"
echo "Done. Unplug the board and put it back on its power supply."
