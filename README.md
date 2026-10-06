# Cognitum Seed presence research

Camera-free occupancy sensing with ESP32-S3 WiFi sensors, recorded with proof on a Cognitum Seed.

Two ESP32-S3 boards measure how the WiFi signal from a router changes when a person moves. A computer analyses those
measurements, decides when the room is occupied, and writes each event to a Cognitum Seed, which chains and signs it
so the log can be verified later.

## Status (2026-10-06)

| Capability | Status |
|---|---|
| Empty room reads as empty | Shown in one scripted run |
| A person walking is detected | Shown in one scripted run, on one of two boards |
| Occupancy events stored on the Seed, signed and verifiable | Working |
| A person sitting still is detected | Not shown yet |
| Breathing, heart rate, person count | Not achieved |

No accuracy figures exist yet. The latest research update is in [`Research/`](Research/).

## Research scope

| Direction | Question |
|---|---|
| A. Provable, camera-free occupancy | Can occupancy evidence be produced that a third party can verify, with the Seed signing what was actually measured? |
| B. The Seed's analytics as a change detector | Do the Seed's built-in structure and drift measures track real changes in a room? |
| C. An agent that wakes on anomalies | Can a small on-device detector decide when a large language model is worth calling? |
| D. Locating a person by zone | With 4 to 6 boards, can comparison with the empty room tell which part of the room a person is in? |

Details, status and next steps for each are in the latest file under [`Research/`](Research/).

## Hardware

| Item | Detail |
|---|---|
| Cognitum Seed | Raspberry Pi Zero 2 W based, firmware 0.22.5, reached over USB at `169.254.42.1` |
| 2 sensor boards | Seeed XIAO ESP32-S3 (8 MB flash), RuView CSI firmware v0.8.8, external antenna attached |
| Router | Any 2.4 GHz WiFi network the boards and the computer can join |
| Computer | macOS with [`uv`](https://docs.astral.sh/uv/) |

The boards do not work without their external antennas.

## How it fits together

```
[router] ~~ WiFi ~~ [ESP32 node 1] ──┐
         ~~ WiFi ~~ [ESP32 node 2] ──┤ UDP port 5006
                                      ▼
                               [computer]  motion analysis, occupancy decision
                                      │ HTTPS over USB
                                      ▼
                              [Cognitum Seed]  stores, chains and signs each event
```

## Quick start

```bash
uv sync                               # install dependencies

uv run seed_check.py                  # is the Seed connected and healthy?
uv run motion_live.py                 # live quiet / ACTIVE readout for each board

# occupancy log: leave the room empty for the first 60 s so it can calibrate
uv run occupancy_log.py --calibrate 60 --hold 60
uv run occupancy_log.py --read        # list the events stored on the Seed
uv run occupancy_log.py --verify      # check the Seed's chain and every signature
```

## Scripts

| Script | Purpose |
|---|---|
| `seed_check.py` | Health report for the Seed: identity, sensors, whether data is real or synthetic |
| `motion_live.py` | One line per second per board: motion score and quiet/ACTIVE state |
| `occupancy_log.py` | Occupancy logger. Calibrates in an empty room, then writes signed start/end events to the Seed |
| `csi_capture.py` | Records every packet for N seconds and reports link health and signal variation per board |
| `presence_live.py` | Decodes the firmware's own once-per-second summary packets (its presence score is not reliable here) |

## Setting up a sensor board

1. Attach the external antenna to the board's U.FL socket.
2. Flash the firmware bundle in `esp32/s3-8mb/` (commands are in `esp32/s3-8mb/FLASHING.md`).
3. Write the WiFi settings and the collector's address with RuView's `provision.py`
   (see `docs/raw/github/SOURCES.md` for where to get it):

   ```bash
   printf '%s' 'wifi-password' > ~/.esp32_wifi_pass && chmod 600 ~/.esp32_wifi_pass
   uvx --with esptool --with esp-idf-nvs-partition-gen --with pyserial python provision.py \
     --port /dev/cu.usbmodemXXXX --chip esp32s3 --ssid "network-name" \
     --password-file ~/.esp32_wifi_pass --target-ip <collector-ip> --target-port 5006 --node-id 1
   ```
4. Power it from USB. It joins the WiFi and starts sending on its own.

Placement advice and how many boards to use: [`docs/06-what-wifi-sensing-can-detect.md`](docs/06-what-wifi-sensing-can-detect.md).

## Warnings

- **Do not call `POST /api/v1/store/compact` on Seed firmware 0.22.5.** After a compaction the Seed's store failed its
  integrity check at the next restart and was emptied. This happened twice. See `docs/05`, section 13.
- **Over USB the Seed applies no authentication** to write endpoints. Anything plugged into it has full control.
- **The Seed's clock is not synchronised.** Event times in this project come from the collecting computer.
- **A person sitting still longer than the hold time is logged as a vacancy.**
- **Never commit WiFi passwords.** The provisioning step reads the password from a file outside this repository.

## Repository layout

| Path | Contents |
|---|---|
| `Research/` | Dated research updates |
| `docs/00-README.md` | Index to the documentation set and a summary of where things stand |
| `docs/01` to `docs/06` | Seed REST API reference (142 endpoints), on-device guide, MCP reference, cog store, findings, sensing guide |
| `docs/10` to `docs/12` | What Cognitum's website says |
| `docs/20` to `docs/22` | Python SDK, architecture and protocol, firmware releases, issues, cogs |
| `docs/30` | How RuView WiFi sensing works and how to set it up |
| `docs/raw/` | Captured API responses, device pages, website extracts, incident files |
| `docs/tools/` | Scripts that generated `docs/01` to `docs/04` |
| `esp32/` | Firmware bundle, original firmware backups, raw captures (`*.bin`), run logs, board photos |

Third-party repositories used as sources are not stored here; `docs/raw/github/SOURCES.md` lists them with the exact
commits read.

## Documentation

Start with [`docs/00-README.md`](docs/00-README.md), then
[`docs/05-this-device-state-and-findings.md`](docs/05-this-device-state-and-findings.md) for what was tested and found.
