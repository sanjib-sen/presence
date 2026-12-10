# When Wi-Fi presence sensors disagree: can an AI agent find out why?

Four low-cost Wi-Fi boards sense whether a person is in a room. Each board senses only the area near its own signal
path, so the boards often disagree. This project asks who should investigate such a disagreement: a fixed rule, a
small learned policy, or an LLM agent that chooses its own next measurement. All three were tested on recordings and
on live hardware.

Course project for Research Method, Texas A&M University-Corpus Christi.

## Documents

| Document | What it is |
|---|---|
| [`Research/paper/paper.pdf`](Research/paper/paper.pdf) | The paper (ACM two-column format, 9 pages). LaTeX source is next to it. |
| [`Research/Agentic Sensing.pptx`](Research/Agentic%20Sensing.pptx) and [`.pdf`](Research/Agentic%20Sensing.pdf) | The presentation (24 slides, with speaker notes in the `.pptx`). |
| [`Research/2026-12-07-LLM-fault-diagnosis-report.md`](Research/2026-12-07-LLM-fault-diagnosis-report.md) | The full project report with every table, worked examples and the commands to repeat each step. |
| [`reports/`](reports/) | Literature reviews written for the project. |

## Results in short

| | Fixed rule | LLM agent | Learned policy |
|---|---|---|---|
| Right cause, 146 cases from recordings | 103 (71%) | 97 (66%) | 78 (53%) |
| Right cause, 63 live cases | 50 (79%) | 51 (81%) | 36 (57%) |
| Calls per live case | 3.9 | 4.8 | 3.2 |
| Seconds from flag to answer, live | 4.3 | 13.3 | 3.7 |
| Healthy boards called faulty, of 37 live cases | 1 | 0 | 3 |

- The agent was as accurate as the fixed rule, but not more efficient: more calls and about three times the time.
- The agent never cited a number that no tool had returned.
- The rule is misled when two boards give a false reading at the same moment (7 of 18 brief-noise cases wrong).
- The agent believes a board that looks healthy and confident (11 of 12 physically disturbed boards wrong).
- The learned policy did not carry over to a session it had not seen.
- Signing works: 342 attack packets and 49,210 replayed packets were all rejected. A signature does not prove that a
  reading is true: a board with a broken antenna kept sending correctly signed packets.

One room, one person, six runs. The numbers show where each method fails. They are not general accuracy figures.
The limits are listed in the paper and in the report.

## Hardware

| Item | Detail |
|---|---|
| Router | A home Wi-Fi router on 2.4 GHz, channel 1 |
| 4 sensing boards | Seeed XIAO ESP32-S3 (8 MB flash) with external antenna, running the signed firmware in `firmware/` |
| Hub | Cognitum Seed (Raspberry Pi Zero 2 W class), firmware 0.22.5, reached over USB at `169.254.42.1` |
| Laptop | macOS with [`uv`](https://docs.astral.sh/uv/). Runs the labels, the LLM agent and the checks. |

The boards do not work without their external antennas. Node 4's antenna connector broke during the project. It was
kept as a real example of a faulty board.

## How it fits together

```
[router] ~~ Wi-Fi ~~ [4 ESP32-S3 boards]   each packet signed with the board's key and a fresh challenge
                            | UDP
                            v
                    [Seed: link_receiver.py]   checks every packet, decides every 2 seconds,
                            |                  writes one signed, hash-chained record per decision
                            | records copied as they are written
                            v
                    [Laptop: live_agent.py]    flags a board that disagrees or looks unhealthy, then asks
                                               the fixed rule, the learned policy and the LLM agent
                                               (the agent calls the tools in mcp_live.py)
```

## Scripts

**Sensing, signing and checking**

| Script | Purpose |
|---|---|
| `link_receiver.py` | The receiver on the Seed. Checks packets, calibrates, decides, writes signed records, grants fast sampling. |
| `verify_events.py` | Rechecks every record's signature, hash and chain link. |
| `evidence_query.py`, `mcp_evidence.py` | Answers "was the room occupied from A to B, and what supports it?" from verified records. The second file offers this as MCP tools. |
| `attack_live.py` | Sends changed, forged, copied, replayed and delayed packets to test the link. |
| `replay_systems.py` | Replays one recorded session through three receivers: ordinary logging, signed, signed with consistency check. |
| `overhead_bench.py` | Measures what the checks cost on the Seed. |

**Building and scoring the test cases from recordings**

| Script | Purpose |
|---|---|
| `record_session.py`, `analyse_session.py`, `offline_eval.py` | Record a session with key-press labels and evaluate it. |
| `fault_episodes.py` | Picks every reading in which a board is flagged and builds the 146 test cases (`episodes/`). |
| `diagnose.py` | The fixed rule, majority vote, and the first LLM version without tools. |
| `mcp_diagnose.py`, `diagnose_agent.py` | The four tools on recorded cases, and the LLM agent that uses them. |
| `learned_policy.py` | Trains and tests the cost-aware decision tree. |

**Live agent**

| Script | Purpose |
|---|---|
| `live_start.sh` | Copies the receiver to the Seed and starts a labelled session. |
| `live_agent.py` | Follows the Seed's records and starts an investigation when a board is flagged. |
| `mcp_live.py` | The five live tools, including `request_fast_sampling`. |
| `live_control.py` | Sends a fast-sampling request to the receiver (runs on the Seed). |
| `live_score.py`, `rescore_live2.py` | Verify the records of a live run and score the three investigators. |
| `simulate_boards.py`, `replay_live.py` | Replay a recorded session at its recorded pace as if it were live. |

**Earlier work (October)**: `seed_check.py`, `motion_live.py`, `presence_live.py`, `occupancy_log.py`,
`csi_capture.py`. These use the original unsigned firmware in `esp32/`.

## Repeating the main results

```bash
uv sync

# 146 recorded cases: build them, then score the rule, the saved LLM answers and the learned policy
uv run --with numpy --with cryptography fault_episodes.py
uv run --with numpy diagnose.py
python3 learned_policy.py

# 63 live cases: rescore from the saved records
uv run --with numpy --with cryptography rescore_live2.py

# check the signed records of a run
uv run --with cryptography verify_events.py events/live/empty1 --pubkey events/seed/receiver_public_key.hex
```

The LLM runs (`diagnose_agent.py`, `live_agent.py`) need the `claude` command line tool and an account. The exact
commands for every step, including a live session on the boards, are in section 16 of the report.

## Firmware

`firmware/signed-csi-node/` is the board firmware. It started from the open-source RuView CSI firmware (version
0.8.8) and adds per-board signing, the challenge from the Seed, and fast sampling.

```bash
cd firmware/signed-csi-node
docker run --rm -v "$(pwd):/project" -w /project espressif/idf:v5.4 bash -c "idf.py build"
../flash_fast_sampling.sh /dev/cu.usbmodemXXXX        # writes the app only, keeps Wi-Fi settings and key
```

`firmware/provision_signed.py` writes the Wi-Fi settings, the node number and the board's secret key. Keys are stored
outside this repository.

## Repository layout

| Path | Contents |
|---|---|
| `Research/` | Paper, presentation, report, earlier updates, slide build scripts |
| `events/` | Signed records, saved packets, labels and results of the Seed and live runs |
| `episodes/` | The 146 recorded test cases, the learned policy file and all results on them |
| `esp32/sessions/` | Raw recordings of the first sessions |
| `firmware/` | Signed board firmware, built images, flashing and provisioning scripts |
| `reports/`, `research_notes/` | Literature reviews and the notes behind them |
| `docs/` | Reference material on the Seed and on the original firmware (API, findings, setup) |

## Warnings

- **Do not call `POST /api/v1/store/compact` on Seed firmware 0.22.5.** After a compaction the Seed's store failed its
  integrity check at the next restart and was emptied. This happened twice. See `docs/05`, section 13.
- **The Seed ships with a published default password and applies no authentication over USB.** Change the password.
- **The Seed has no clock battery.** Set its clock from the laptop before each run.
- **Calibrate with the room truly empty.** A calibration that includes a person makes every later score wrong.
- **Never commit Wi-Fi passwords or board keys.** Provisioning reads them from files outside this repository.
