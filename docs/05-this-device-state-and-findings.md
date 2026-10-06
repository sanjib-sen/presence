# Cognitum Seed: state of this unit, test log and findings

What this particular Seed looked like on 2026-10-06, what was done to it while documenting the API, and what the
tests showed. Every value below was read from the device over USB (`https://169.254.42.1:8443`). Raw captures are in
`docs/raw/`.

## 1. Bottom line for presence detection

1. **The Seed is working and reachable.** USB networking, HTTPS API, HTTP API, MCP endpoint, SSH port and the
   `COGNITUM` USB drive are all present.
2. **It is not sensing anything.** Every sample in `/sensor/stream` is labelled `"sensor": "synthetic"` (the device's
   built-in sine-plus-noise test signal). The configured PIR, reed switch, vibration, ADC and BME280 entries are
   configuration only: `/sensor/latest/pir-motion` returns 404 and only `synthetic` resolves.
3. **No ESP32 is attached.** `/sensor/coprocessor/status` reports `connected: false`, and the coprocessor is disabled
   in `/sensor/config`.
4. **No cog is installed and none can be installed yet.** Cogs download from the cloud, and the Seed is not on WiFi
   (`/network/internet-check` reports `reachable: false`). `POST /apps/install` returned 503.
5. **The vector store holds no sensor data.** Of 1,753 vectors, 1,653 are all-zero bookkeeping entries written by the
   cognitive container and 100 are random demo vectors.

So the two blockers are hardware (an ESP32-S3 running the CSI firmware, or a physical sensor on the GPIO header) and
network (WiFi for the Seed, so it can fetch cogs).

## 2. Identity and software

| Item | Value | Source |
|---|---|---|
| Device ID | `7935e77c-d7dc-4a68-8dad-60cc8eae4682` | `/identity` |
| Hostname | `cognitum-cfe3` (`cognitum-cfe3.local`, also answers `cognitum.local`) | STATUS.txt, mDNS |
| CPU serial | `000000000215cfe3` | STATUS.txt |
| Firmware | `0.22.5`, build target `arm-unknown-linux-gnueabihf` | `/identity`, `/upgrade/status` |
| Agent binary | `/opt/cognitum/cognitum-agent`, 7,015,752 bytes, SHA-256 `61b504cd...5acc` | `/boot/measurements` |
| Kernel | `6.12.47+rpt-rpi-v7`, `armv7l` (32-bit) | STATUS.txt |
| Memory | 474 MB | STATUS.txt |
| Storage | 14 GB card, 4.2 GB used (32%) | STATUS.txt |
| Provisioned | 2026-05-14 15:12:53 UTC | STATUS.txt |
| Roles | `custody`, `optimizer`, `delivery` | `/status` |
| Identity public key (PEM) | decodes to `92e26622c64e1e0f6b51d9ed613b9278cf0af8b030e4363a850d81d262f100f5` | `/identity` |
| Custody signing key (hex) | `5d92072a9222d5e464c69e48f3951f59b4bbb20b98c89ff8b44d093f4ef0c396` | `/custody/sign`, `/custody/attestation` |
| TLS fingerprint | `E4:DD:E4:CC:2E:FA:65:DF:13:5A:BC:34:55:A5:91:AC:D7:AF:8A:23:7F:45:73:37:9F:00:7E:47:A9:3C:12:AA` | STATUS.txt |
| Mesh overlay IP | `100.107.34.160`, registration `Failed` | `/mesh/status` |

The identity key and the custody key are different keys. A signature from `/custody/sign` verifies against the
custody key, not the PEM in `/identity`.

## 3. Hardware (as the device describes itself)

| Component | Specification | Source |
|---|---|---|
| Board | Raspberry Pi Zero 2 W, SoC BCM2710A1 | MCP `seed.guide.overview` |
| CPU | Quad-core ARM Cortex-A53, 1 GHz | same |
| RAM | 512 MB LPDDR2 | same |
| WiFi | 2.4 GHz 802.11 b/g/n | User Guide |
| Bluetooth | BLE 4.2 | User Guide |
| USB | 1x Micro-USB OTG (data), 1x Micro-USB (power only) | User Guide |
| GPIO | 40-pin header (I2C, SPI, UART) | User Guide |
| Storage | microSD | User Guide |

USB presents three things to the Mac: a network adapter (`en9`, "Cognitum Seed", Mac side `169.254.42.2`, Seed side
`169.254.42.1`), the `COGNITUM` FAT32 drive, and mDNS names.

### GPIO: two sources that conflict

| GPIO | User Guide hardware table | `/sensor/config` on this unit |
|---|---|---|
| 2, 3 | I2C SDA/SCL (sensor expansion) | I2C bus 1: ADS1115 at `0x48`, BME280 at `0x76` |
| 5 | not listed | `reed-switch` input, both edges, 50 ms debounce |
| 6 | not listed | `pir-motion` input, rising edge, 200 ms debounce |
| 13 | not listed | `vibration` input, both edges, 10 ms debounce |
| 14, 15 | UART TX/RX (serial console / coprocessor) | coprocessor expected on `/dev/ttyACM0` (USB serial, not these pins) |
| 17 | Status LED (heartbeat) | relay output `fragility-cutoff` |
| 27 | Factory reset button (hold 10 s wipes data) | relay output `alarm` |
| 10, 9, 11, 8 | SPI (sensor expansion) | not configured |

Because GPIO 27 appears both as the factory-reset input and as a relay output, no actuator endpoint was fired during
testing. Resolve this with Cognitum before wiring anything to GPIO 17 or 27.

The MCP GPIO policy on this unit has an empty allowlist (`"gpioPins": []`), so `seed.sensor.gpio_read` and
`gpio_write` would be refused for every pin.

## 4. Sensor pipeline configuration

Full `/sensor/config` is saved in `docs/raw/api2/_api_v1_sensor_config.body`. Key settings:

| Setting | Value |
|---|---|
| Sampling | 10 Hz, window 100 ms, overlap 0.5 |
| Channels produced | 6 (`ch0` to `ch5`, all `synthetic`); `total_channels` reported as 10 |
| Embedding | 45 dimensions from 6 channels (5 statistics per channel + 15 pairwise correlations) |
| Embedding features enabled | `basic`, `temporal`; `cross_channel` and `spectral` are off |
| Normalisation | `ema_zscore`, alpha 0.1, 50 warm-up samples |
| HD gate | 1024-bit hash, threshold 128 |
| Anti-spoofing | enabled, action `warn`, minimum entropy 0.5 bits, streak 3 |
| Store dimension | 8 |
| Coprocessor | `/dev/ttyACM0`, 115200 baud, **disabled**, 0 expected channels |
| ADS1115 channels | `current-sense` (A), `voltage-monitor` (V), `light-level` (lux), `soil-moisture` (%) |
| GPIO inputs | `reed-switch` (5), `pir-motion` (6), `vibration` (13) |
| Outputs | relays `fragility-cutoff` (17), `alarm` (27); PWM `indicator-brightness` 1 kHz |
| Reflex rules | `fragility_alarm` (fragility > 0.3, fires `alarm`), `drift_cutoff` (drift > 1.0, fires `fragility-cutoff`), `hd_anomaly_indicator` (HD distance > 200, PWM 0.8) |

The store dimension (8) does not match the sensor embedding dimension (45). The User Guide says that when these differ,
"sensor embeddings won't be stored". That is consistent with the store containing no sensor vectors.

Drift detection is active on the synthetic channels: 13 detectors, 9,640 detections in about 32 minutes of uptime,
almost all `PageHinkley`. `drifting` was `false` at the time of reading. Drift on synthetic data says nothing about a
room.

## 5. Vector store

| Item | Value |
|---|---|
| Total vectors | 1,753 at first read (1,754 at the end; see section 9) |
| Dimension | 8 |
| Epoch | 3,651 at first read |
| Witness chain length | 1,758 at first read |
| File size | 349,683 bytes logical, 588,962 bytes on disk |
| Deleted (tombstoned) | 0 |
| kNN graph | 1,755 nodes, 800 edges, 1,653 orphans, 100 core nodes |
| Boundary | fragility 0.0, cut value 0.0, 101 nodes analysed |
| Temporal coherence | 1.0, no phase boundaries, profile still `is_partial` |
| Cognitive container | 65 ticks, decision `inconclusive`, spectral score 0.0, chain valid |
| Witness verification | `verified: true`, "full SHA-256 chain replay verified" |

Composition, from `/sync/delta`: 1,653 vectors are `[0,0,0,0,0,0,0,0]` with metadata field 255 holding
`cognitive:epoch=N,hash=...`. These are the cognitive container's cross-references into the store. The other 100
(IDs 45000 to 45099) are random vectors from an earlier `POST /demo/ingest-sample`.

## 6. Network state

| Item | Value |
|---|---|
| USB | connected, `169.254.42.1` |
| WiFi | `wlan0` disconnected; saved networks `Islander_Admin`, `Islander_Guest` |
| Internet | not reachable (DNS and HTTP both fail) |
| Setup access point | not active |
| Local WiFi mesh | auto-mesh off, no password, 0 peers |
| Overlay mesh | enabled, registration failed, 0 peers, relay configured, **remote access enabled** |
| Swarm / cluster | 0 peers, discovery inactive, auto-sync interval 60 s |
| Open TCP ports on USB | 22 (SSH), 80 (HTTP), 8443 (HTTPS) |

A WiFi scan from the Seed found 9 networks, all on 2.4 GHz. Neither saved network was among them, which is why the
Seed is offline at this location.

## 7. Firmware, updates and boot

| Item | Value |
|---|---|
| Active slot | `a` (`/dev/mmcblk0p2`); slot `b` does not exist |
| Boot count / max attempts | 0 / 3; no rollback pending |
| dm-verity | not configured (`/security/status` says "configured"; `/firmware/status` says `dm_verity_configured: false`) |
| Auto-update | **enabled**, channel `stable`, every 21,600 s (6 h), never checked (`last_check_epoch: 0`) |
| Update manifest | `https://storage.googleapis.com/cognitum-apps/firmware/latest.json` |
| Build key | not configured, so `signed_required: false` |
| Measured boot | kernel and agent binary hashed; `rootfs_slot_a` not measured (file missing); no expected hashes available |
| Silicon characterisation | not run |
| OTA log | empty |

Once the Seed gets internet access it will check for and apply firmware updates on its own. If you need the firmware
version to stay fixed during an experiment, turn that off first:
`POST /api/v1/ota/config` with `{"enabled": false}`.

## 8. Thermal state

Idle at 600 MHz, about 39 °C, zone `Cool`, no throttling, no under-voltage events. Frequency steps are
600/700/800/900/1000 MHz. Two turbo bursts had completed before testing.

## 9. What was done to the device, and what is left behind

**Read-only calls:** all 88 documented GET endpoints, the MCP handshake, `tools/list` at three scopes,
`resources/read` for all 9 resources, `prompts/get` for all 3 prompts, and 72 read-only MCP tools.

**Write calls made (31 endpoints: 24 POST, 5 PUT, 2 DELETE), all reversible or harmless:**

| Action | Result | Cleaned up? |
|---|---|---|
| Opened a pairing window and paired a client named `claude-docs` | token issued | Yes: unpaired; client list is back to the original 4 |
| Ingested 3 test vectors (IDs 990001, 990002 and one content-hash ID) | accepted | Yes: deleted and compacted |
| Set a metadata label on vector 990001 | accepted | Yes: vector deleted |
| `POST /custody/witness` with a test payload | one witness entry | Not removable (the chain is append-only) |
| `POST /custody/sign` and `/custody/verify` | signature produced and verified | Nothing stored |
| `POST /optimize/trigger`, `/boundary/recompute`, `/cognitive/tick` | no-op, queued, one extra cognitive receipt | Not removable. One bookkeeping vector was added during the session (1,753 to 1,754), from this tick or a scheduled one |
| Re-sent current values to `/coherence/config`, `/thermal/config`, `/cognitive/config`, `/framework/settings`, `/ota/config` | accepted, values unchanged | Nothing to undo |
| `POST /thermal/boost` | one 120-second turbo burst | Ended on its own |
| `POST /store/sync` with empty lists | accepted | A peer entry named `docs-test` now appears in `/sync/stats` |
| `POST /demo/ingest-sample` | added 100 random vectors | Yes: those 100 deleted and compacted |
| `POST /store/delete` of a non-existent ID (123456789) | counted as deleted | Tombstone removed by compaction |
| `POST /store/compact` (twice) | reported success | **See section 13: the store failed its integrity check on the next restart and was emptied** |
| `POST /store/export`, `/store/import`, `/apps/install`, `/apps/presence/start`, `/sync/delta`, `/peers/sync` | all failed with errors (documented) | Nothing changed |

**Net change:** the epoch moved from 3,651 to 3,665, the store has one extra bookkeeping vector, the witness chain has
new entries, and `/sync/stats` lists a `docs-test` peer. The final witness verification passed.

**Not mine:** a paired client named `api-doc-test` (created about 100 seconds before the first call in this session)
was already present, along with three `guide-user` entries.

**22 endpoints were not called** because over USB they would have taken effect without any authentication check:
firmware and OTA updates, build-key provisioning, overclock characterisation, WiFi connect/disconnect, mesh and
access-point toggles, sensor pipeline and reflex-rule rewrites, actuator firing, profile creation, and cog
configuration/removal. They are listed with reasons at the end of `01-device-rest-api-reference.md`.

## 10. Security observations

These are properties of the device as shipped, relevant if it will sit on a lab network.

- **USB means full control.** Any machine the Seed is plugged into can call every write endpoint with no token,
  including firmware replacement. The vendor documents this as intended ("USB interface is implicitly trusted").
- **SSH is open with a documented default password** (`genesis` / `cognitum`, per the User Guide). Not tested.
- **Remote shell through the mesh overlay is enabled by default** (`remote_access_enabled: true`). The guide rates this
  "High" risk and gives the flag `--no-remote` to turn it off.
- **Firmware updates are not signature-enforced** on this unit because no build key is provisioned.
- **Auto-update is on.**
- **CORS allows any origin** (`Access-Control-Allow-Origin: *`) on the API. The MCP endpoint is documented as
  validating `Origin`.
- **Proof verification is a stub**: every ingest response says `"verified": false`.

## 11. Checks prompted by the GitHub research

The support repository and issue tracker make claims that could be tested on this unit:

| Claim | Source | Result on this device (firmware 0.22.5) |
|---|---|---|
| An OpenAPI spec is served at `/openapi.json` or `/.well-known/openapi.json` | support `docs/api.md`, issue #47 | Both return 404. `/api/v1/openapi.json`, `/api/openapi.json` and `/api/v1/docs` also return 404. No OpenAPI spec is served. |
| `/api/v1/sensor/stream` serves synthetic samples | maintainer comment, June 2026 | Confirmed: every sample is `synthetic`. |
| HTTPS on 8443 may be down until a certificate is provisioned after WiFi setup | support issue #14 | Not the case here: 8443 answers with a certificate from the device's local fallback CA. |
| `DELETE /pair/{name}` revokes the caller's own token | maintainer, firmware 0.22.7 | Consistent: the call needed a token and removed the client that owned it. Whether the name is ignored was not tested. |
| The recommended cog is `presence-field` | support PR #66 | `GET /api/v1/apps/presence-field/config` returns the same default object as any other ID; the cog is not installed and the registry is unreachable offline. |
| The SDK authenticates with an `X-Pairing-Token` header | SDK source | Cannot be tested over USB, where no token is checked. |

## 12. What to do next

1. **Get the Seed onto WiFi** (2.4 GHz only): `POST /api/v1/wifi/connect` with `{"ssid": "...", "password": "..."}`,
   or the WiFi section of `http://169.254.42.1/guide`. Decide first whether to disable auto-update.
2. **Check the live cog registry** once online: `GET /api/v1/apps/available`. Confirm whether a `presence` cog exists
   and what it needs.
3. **Get an ESP32-S3** (the wizard names ESP32-S3-DevKitC-1 N8R8 and ESP32-S3-WROOM-1; non-S3 boards do not work) and
   flash `cognitum-esp32s3-v0.6.3.bin`. See `04-cog-store-and-esp32.md` and `30-presence-detection-ruview.md`.
4. **Ask Cognitum** how the ESP32 should connect to a single Seed whose only data USB port is in use, and about the
   GPIO 17/27 conflict.
5. **Re-run the health check**: `uv run seed_check.py` from `/Users/sanjib/codes/cognitum`. When real data arrives,
   `/sensor/stream` will show a sensor name other than `synthetic` and `/sensor/coprocessor/status` will show
   `connected: true`.

## 13. Update, later on 2026-10-06: store loss after restart, and first real data

**Store loss.** After the Seed was power-cycled, it booted with 0 vectors and epoch 0 and rejected every write:
`witness chain corrupted at entry id=10302729586686596762 ... Writes are gated until operator confirms via POST
/api/v1/store/truncate-confirm`. The stored head hash was the one returned by the last `POST /store/compact` made
during API testing, so that compaction is the likely cause; an unclean power-off may have contributed. What was lost:
1,653 bookkeeping entries and 100 random demo vectors. No sensor data had been stored. Pairing, identity and settings
were unaffected. The device's integrity report is saved in `docs/raw/incident-2026-10-06/`.

**Recovery, with the owner's approval:** `POST /store/truncate-confirm` re-enabled writes. Verification then failed
on the first new entry until one `POST /store/compact`, after which it passed. Whether the store survives the next
restart has not been tested.

**Guidance:** on firmware 0.22.5, do not compact a store whose contents matter, and pull a copy with
`GET /api/v1/store/sync` before any restart. This endpoint (`/store/truncate-confirm`) is not in the explorer or the
guide; it is now in `01-device-rest-api-reference.md`, which lists 142 endpoints.

**First real data.** An ESP32-S3 (8 MB flash, 8 MB PSRAM, MAC `44:b1:76:ae:c2:b8`) was flashed with RuView firmware
v0.8.8 and provisioned to send to the Mac on UDP 5006. Findings:

- The board's radio receives about 40 dB weaker than the Mac's (measured with a MicroPython scan). It could not see
  the network `Midtown` at all and only joined `SENYARDS`, whose router is very close.
- Once joined it measured about 31 to 34 CSI frames per second. The pre-built v0.8.8 image runs correctly on this
  display-less board (it detects the missing display and continues).
- `presence_live.py` decodes the once-per-second packets on the Mac. With `--seed` it stores each 8-number feature
  vector on the Seed: 19 vectors were stored in a 20-second run and the witness chain verified.
- The presence output has not been calibrated or validated. In the first uncalibrated run the state flipped between
  present and empty, the score ranged from about 1 to 22, and the person count read 0, 3 or 4.
- Files: original firmware backup `esp32/backup/original-firmware-44b176aec2b8.bin`; firmware bundle `esp32/s3-8mb/`.

## 14. Update, 2026-10-06: antennas, second board, first motion detection

**The boards are Seeed Studio XIAO ESP32-S3, and they need an external antenna.** Photos (`esp32/Images/`) show the
model label and an empty U.FL antenna socket. Without the antenna both boards received 40 to 50 dB weaker than the Mac:

| | Board 1 (`44:b1:76:ae:c2:b8`, node 1) | Board 2 (`68:ee:8f:50:e0:c0`, node 2) |
|---|---|---|
| Router signal without antenna | -58 to -69 dBm | -71 to -73 dBm |
| Router signal with antenna, beside the router | -19 dBm | -24 dBm |
| Frame rate without / with antenna | about 30 / 44 per second | 5 to 17 / 43 per second |
| Could see the network `Midtown` without antenna | no | no |

Without antennas, two tests showed no response to movement (a hand waved between router and board; a person leaving
and re-entering the room). Section 13's statement that the radio was weak is explained by this.

**Setup used for the result below.** Both boards flashed with RuView v0.8.8 and provisioned onto the home network
`SENYARDS` (2.4 GHz, channel 11), sending to the Mac on UDP 5006. One board was moved a few metres from the router;
the router read about -45 dBm on node 1 and -41 dBm on node 2. Original firmware of both boards is backed up in
`esp32/backup/`.

> **Correction (see section 16).** The size of the effect reported in this section is overstated. A later run showed
> board 2 reading about 0.25 on this measure in an empty room, the same level called "movement" below. Part of the
> 0.15 to 0.35 seen here was therefore an artifact of mixed frame types, not movement. The dependable figure is from
> section 16: on board 1, movement reads about 2 times the empty-room level. The order of events in the table below
> still matched what the person did.

**Result: movement is detected; a still person is not.** In a 90-second capture (`esp32/capture2.bin`) the measure
"median frame-to-frame change of the router's gain-normalised amplitude profile" took two distinct levels: about
0.045 when nothing moved and 0.15 to 0.35 during movement, a 5 to 7 times difference, on both boards.

| What the person did (hand-timed) | What the boards showed |
|---|---|
| Starting the stopwatch at the desk, 0 s | node 2 active 0 to 6 s |
| Walked away, about 11 to 15 s | both active 6 to 18 s |
| Away, 15 to 30 s | both quiet 18 to 33 s |
| Came back and walked, 30 to 60 s | node 2 active from 33 s, node 1 from 42 s |
| Sat down at 60 s, still to 90 s | both quiet from 69 s to the end |

Limits of this result:
- One run, timed with a stopwatch. The end of the walking phase is about 9 s later in the data than in the account.
- A person sitting still (69 to 90 s) is indistinguishable from an empty room (18 to 33 s) with this measure.
- Network traffic bursts could also change the signal shape; this has not been ruled out as a contributor.
- About a quarter to 45% of frames come from other transmitters on the channel. They are removed by keeping frames
  within 4 dB of the commonest signal strength.

**The firmware's own outputs are not usable in this setup.** Across all runs its presence score ranged over about
1 to 30 with no relation to occupancy; it equals the motion-energy value in every packet; the motion score is pinned
at 1.0; the person count read 0, 2, 3 or 4 with one person; the presence flag was set 5 to 7% of the time with a
person in the room. The flag reads "present" during the first minute after power-up only because the threshold starts
at zero while the baseline is learned.

**Tools written** (project root):

| Script | Purpose |
|---|---|
| `motion_live.py` | Live quiet/ACTIVE readout per board, one line per second, optional CSV log |
| `csi_capture.py` | Record every packet for N seconds and report link health, per-window variation and the firmware's numbers, per board |
| `presence_live.py` | Decode the firmware's once-per-second packets; `--seed` stores the 8-number vectors on the Seed |
| `seed_check.py` | Seed health check |

**Seed status.** The store was emptied again on the next restart, with the on-disk head hash equal to the one
returned by the compaction done during recovery. This supports the explanation in section 13: after a compaction,
later writes are not reflected in what the Seed checks at boot. The Seed is currently in the write-blocked state and
has been left that way. The clean fix is the store reset in the User Guide ("How-To: Change Vector Dimension", steps
1 to 4), which needs SSH access and has not been done.

**Open questions.**
1. Confirm the motion result with a second, clock-timed run.
2. Detecting a still person. Breathing-scale analysis of the same raw frames is the next thing to try.
3. Whether to keep the Mac in the loop or move the processing to the Seed.

## 15. Update, 2026-10-06: Seed store reset, and a signed occupancy log on the Seed

**Store reset.** With the owner's approval the Seed's store was reset using the procedure in its own User Guide, over
SSH with the documented default login (`genesis`): stop `cognitum-agent`, delete
`/var/lib/cognitum/rvf-store/memopt.rvf`, start the agent. `sudo` needed no password. The damaged file was kept first:
on the Seed as `/home/genesis/memopt.corrupt-2026-10-06.rvf` and on the Mac in `docs/raw/incident-2026-10-06/`
(17,494 bytes, SHA-256 `2098f4d1...a3b6`).

**Result of the reset.**

| Check | Result |
|---|---|
| Fresh store | 0 vectors, epoch 0, writes allowed, witness chain verifies |
| Ingest 3 vectors, then restart the agent (no compaction) | all 3 present, chain verifies |
| Store 3 occupancy events, then restart the agent (no compaction) | all 3 present, chain verifies, signatures valid |

So on firmware 0.22.5 a store that has never been compacted survives an agent restart. This supports compaction as the
cause of the two earlier losses. A full power cycle (unplugging the Seed) has not been tested since the reset.
**Rule: do not call `POST /store/compact` on this firmware.** Deletions leave tombstones; leave them.

**Occupancy log (`occupancy_log.py`).** The Mac reads both ESP32 boards, decides when the room is occupied, and writes
each change to the Seed:

- A visit starts after 2 consecutive seconds of movement on any board, and ends after `--hold` seconds (default 60)
  with no movement on any board.
- Each event (`occupied_start`, `occupied_end`, or `logger_stopped`) is stored as an 8-number vector whose metadata
  field 0 holds the event as JSON and field 1 holds the label `occupancy`. Storing it adds entries to the Seed's
  witness chain.
- The Seed signs the event JSON with its custody key (`POST /custody/sign`). The signature is saved with the event in
  a local JSON-lines file.
- `--read` lists the events held on the Seed. `--verify` replays the witness chain, checks every signature with
  `POST /custody/verify`, and confirms the Seed's copy of each event is identical to the local one.

Trial on 2026-10-06: 3 events stored, read back and verified, before and after an agent restart
(`esp32/occupancy_trial.jsonl`). Those 3 trial events are still in the Seed's store.

**What the log does and does not show.** It records when movement was sensed, using the Mac's clock (the Seed's own
clock is wrong because it has no internet). The signature shows that this Seed signed that exact text and the chain
shows the store was not altered afterwards. Neither shows that the sensing was correct, and a person sitting still for
longer than the hold period is logged as a vacancy.

**How the Seed's features are used here.**

| Seed feature | Used for |
|---|---|
| Vector store with metadata | Holding each occupancy event; filter by label `occupancy` |
| Witness chain | Tamper-evidence for the sequence of stored events |
| Ed25519 custody signing | A portable proof per event that can be checked later |
| kNN search | Available over the event vectors (time of day, duration, strength); not yet used |
| Cogs, MCP, mesh, WiFi | Not used |

## 16. Update, 2026-10-06: occupancy logger trials with empty-room calibration

**First trial, fixed threshold 0.10 (11:24, `esp32/occupancy_run1*`): failed.** The logger recorded two blips of 0 s
and 1 s and missed the person's entry, exit and return. Movement scores stayed mostly under 0.10. On board 1 the
median was 0.078 while the person moved and 0.044 while they were away; board 2 showed 0.059 against 0.052. A bug was
also found and fixed: a visit of 0 s gave its start and end records the same ID, so one overwrote the other on the
Seed; the verify step reported the mismatch.

**Change made.** `occupancy_log.py --calibrate N` now measures each board's score for N seconds in an empty room and
sets that board's threshold to 1.3 times the 95th percentile (minimum 0.05).

**Second trial, calibrated (11:41, `esp32/occupancy_run2*`): the three transitions were logged.** The person followed
a fixed script and reports their timing as accurate to within 2 to 5 seconds.

| Event | Script time | Logged | Difference |
|---|---|---|---|
| Enters and walks | 11:42:55 | occupied at 11:43:08 | 13 s late |
| Leaves | 11:43:45 | last movement 11:43:46 | 1 s |
| Vacancy declared (20 s hold) | 11:44:05 | 11:44:06 | 1 s |
| Returns and walks | 11:44:45 | occupied at 11:44:51 | 6 s late |

Board 1, which produced all of these:

| Condition | Score |
|---|---|
| Empty room, 60 s calibration | median 0.038, 95th percentile 0.043 |
| Empty room, later stretches | never above 0.045 |
| Person walking | 0.06 to 0.14 |
| Threshold it set | 0.056 |

So movement reads roughly 2 times the empty-room level on board 1. The margin is consistent but small. Detection of
entry lagged by 6 to 13 s: the first seconds of walking did not cross the threshold for 2 consecutive seconds.

**Board 2 is not usable with the current analysis.** With the room empty it read a median of 0.254, and through the
run it stepped between about 0.05, 0.155 and 0.25 at times unrelated to the person (for example it held 0.155 from
11:43:29 to 11:44:50, across the person's exit). Its calibrated threshold was 0.355 and it never triggered. The cause
is not established; the working guess is that it receives two kinds of frame at similar signal strength, which the
signal-strength filter cannot separate. Locking each board to the router's address (`provision.py --filter-mac`) or
grouping frames by shape are the candidate fixes.

**Seed side.** All four events of the second trial were stored, signed and verified; the witness chain verified at
213 entries. The Seed's log also holds the records of the earlier trial runs and of two attempts that were interrupted
(11:19 and 11:21).

**Status of the claims.**

| Claim | Status |
|---|---|
| A person walking in the room is detected by board 1 | Shown in one scripted run, with delays of up to 13 s |
| An empty room reads as vacant | Shown: no false occupancy in about 150 s of empty room in that run |
| A person sitting still is detected | Not shown; expected to fail with this measure |
| Board 2 adds anything | No, not until its artifact is understood |
| Accuracy over hours, with other people, pets, or doors | Not measured |

