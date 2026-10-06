# 30 — Presence detection with a Cognitum Seed: how it is actually done (RuView / wifi-densepose)

Compiled 2026-10-06 from the `ruvnet/RuView` repository, its issue tracker and its GitHub releases.
Nothing in this file comes from probing the Seed at `169.254.42.1`; that is covered elsewhere.

**Repository snapshot:** `ruvnet/RuView` at commit `0b15c0ebc94766f5394f14e7f000d3b6b7e50fed` (committed 2026-10-05),
shallow clone at `/Users/sanjib/codes/cognitum/docs/raw/github/RuView`. All `path:line` citations refer to that snapshot.

**How to read the citations.** `README.md:118` means line 118 of that file in the clone. `#351` means GitHub issue or PR 351 in `ruvnet/RuView`.
Where I adapted a Windows command to macOS, or drew a conclusion by reading code rather than quoting a document, the text says so explicitly
("macOS adaptation", "code reading, not tested on hardware"). Nothing here was run against hardware: the user owns no ESP32 yet.

---

## 0. The bottom line first

1. **The Seed does not sense people.** In the RuView design, an ESP32-S3 board captures WiFi Channel State Information (CSI), decides
   presence on the ESP32 itself with a variance threshold, and sends one 48-byte "feature vector" per second over UDP to a laptop.
   A Python script on the laptop (`scripts/seed_csi_bridge.py`) forwards those vectors to the Seed over HTTPS. The Seed stores them,
   answers nearest-neighbour queries, computes a "fragility" score and keeps a hash chain. (`docs/adr/ADR-069-cognitum-seed-csi-pipeline.md:63-135`)
2. **With only a Seed and a MacBook, the RuView pipeline cannot produce presence.** The minimum extra purchase is one ESP32-S3 board with
   8 MB flash and a USB data cable (the tutorial uses two boards). (`docs/tutorials/cognitum-seed-pretraining.md:36-44`)
3. **Presence on the ESP32 is a heuristic, not a trained classifier.** The firmware README says so in those words and warns it
   "will false-positive" under RF interference. (`firmware/esp32-csi-node/README.md:18`, `:260`, `:280-284`)
4. **The Seed gives you no presence boolean.** What the RuView code reads back from the Seed is: vector counts, kNN neighbours and
   distances, a boundary "fragility score", a coherence profile, and witness-chain validity. A presence yes/no has to be read either
   from dimension 0 of the vectors, or from the ESP32's own vitals packet (flags bit 0), or from the separate RuView sensing server.
5. **The planned ground-truth check against the Seed's PIR sensor is blocked.** The PIR endpoint returned 404 during the vendor's own
   validation and the ADR marks that phase "BLOCKED". (`docs/adr/ADR-069-cognitum-seed-csi-pipeline.md:304`, `:326-334`)
6. **The main tutorial contains at least two errors that will bite on first use**: wrong flash offsets (section 9.1) and a wrong
   normalisation divisor for dimension 0 (section 9.2). Both are resolved below from the release artefacts and firmware source.

---

## 1. How presence sensing works end to end

### 1.1 WiFi CSI as RuView describes it

- RuView "turns ordinary WiFi into a contactless sensor. A $9 ESP32 board reads the radio reflections off the people in a room".
  (`README.md:100`)
- CSI versus RSSI: "Consumer WiFi exposes only RSSI (one number per access point), not CSI (56+ complex subcarrier values per frame).
  RSSI supports coarse presence and motion detection." (`docs/user-guide.md:2894`)
- The ESP32 captures "Per-subcarrier I/Q capture over UDP", "Radio-dependent cadence with a 20 packets-per-second hardware acceptance
  floor, ADR-018 binary format". (`firmware/esp32-csi-node/README.md:15`)
- The router is the signal source: the hardware list for the mesh says "A WiFi router (the CSI source)". (`docs/user-guide.md:1909`)
  On a quiet network the firmware generates its own traffic: Kconfig `CSI_SELF_PING_HZ`, default 50, "Rate of the one-byte ICMP probes
  used to create a stable OFDM CSI source on quiet networks." (`firmware/esp32-csi-node/main/Kconfig.projbuild:64-72`)
- Presence indicator method: "Phase variance + adaptive threshold (60 s ambient learning)". (`firmware/esp32-csi-node/README.md:18`)

### 1.2 The pipeline

Verbatim from the user guide (`docs/user-guide.md:597-603`):

```
ESP32-S3 ($9)  ──UDP:5006──>  Host (bridge)  ──HTTPS──>  Cognitum Seed ($15)
  CSI @ 100 Hz                seed_csi_bridge.py           RVF vector store
  Features @ 1 Hz            Batches, validates            kNN graph + boundary
  Vitals @ 1 Hz              NaN rejection                 Witness chain
                              Source IP filtering           114-tool MCP proxy
```

The full ADR-069 diagram (`docs/adr/ADR-069-cognitum-seed-csi-pipeline.md:67-135`):

```
┌──────────────────────────┐
│     ESP32-S3 (COM9)      │
│     node_id=1            │
│     192.168.1.105        │
│     Firmware v0.5.2      │
│ ┌──────────────────────┐ │
│ │ Core 0: WiFi + CSI   │ │
│ │   100 Hz capture     │ │
│ │   ADR-018 framing    │ │
│ ├──────────────────────┤ │
│ │ Core 1: Edge DSP     │ │
│ │   Phase extraction   │ │
│ │   Subcarrier select  │ │
│ │   Vital signs (HR/BR)│ │
│ │   Presence/fall det. │ │
│ │   Feature vector     │ │◄── 8-dim feature extraction
│ └──────────┬───────────┘ │
│            │ UDP          │
└────────────┼─────────────┘
             │ Port 5005 (raw CSI, magic 0xC5110001)
             │ + Port 5006 (vitals 0xC5110002 + features 0xC5110003)
             ▼
┌────────────────────────────────────────────┐
│   Host Laptop (192.168.1.20)               │
│   Bridge script (Python)                   │
│ ┌────────────────────────────────────────┐ │
│ │  Stage 1: CSI Receiver                 │ │
│ │    UDP listener on port 5006           │ │
│ │    Parses 0xC5110003 feature packets   │ │
│ │    (also accepts 0xC5110001/0002)      │ │
│ │    Batches 10 vectors per ingest       │ │
│ └──────────┬─────────────────────────────┘ │
└────────────┼───────────────────────────────┘
             │ HTTPS POST (bearer token)
             ▼
┌────────────────────────────────────────────┐
│         Cognitum Seed (Pi Zero 2 W)        │
│         169.254.42.1 / 192.168.1.109       │
│         Firmware v0.8.1                    │
│ ┌────────────────────────────────────────┐ │
│ │  Stage 2: RVF Ingest                   │ │
│ │    POST /api/v1/store/ingest           │ │
│ │    Content-addressed vector ID         │ │
│ │    Metadata: node_id, timestamp, type  │ │
│ │    Witness chain entry per batch       │ │
│ ├────────────────────────────────────────┤ │
│ │  Stage 3: Cognitive Analysis           │ │
│ │    kNN graph rebuild (every 10s)       │ │
│ │    Boundary analysis (fragility)       │ │
│ │    Temporal coherence (phase detect)   │ │
│ │    Reflex rules (alarm triggers)       │ │
│ ├────────────────────────────────────────┤ │
│ │  Existing Sensors                      │ │
│ │    BME280 → temp/humidity/pressure     │ │
│ │    PIR → motion ground truth           │ │
│ │    Reed switch → door/window state     │ │
│ │    ADS1115 → analog inputs             │ │
│ └────────────────────────────────────────┘ │
│                                            │
│  Outputs:                                  │
│    • /api/v1/store/query — kNN search      │
│    • /api/v1/boundary — fragility score    │
│    • /api/v1/coherence/profile — phases    │
│    • /api/v1/cognitive/snapshot — graph     │
│    • /api/v1/custody/attestation — signed  │
│    • MCP proxy — 114 tools for AI agents   │
└────────────────────────────────────────────┘
```

Key facts about the path:

- **The ESP32 sends to the laptop, not to the Seed.** "The `--target-ip` is your **host laptop**, not the Seed. The bridge script runs
  on your laptop and forwards vectors to the Seed via HTTPS." (`docs/tutorials/cognitum-seed-pretraining.md:245-247`;
  ADR Known Issue 4, `docs/adr/ADR-069-cognitum-seed-csi-pipeline.md:302`)
- **The firmware has exactly one UDP destination** (one IP, one port) for every packet type. `stream_sender_init_with(g_nvs_config.target_ip,
  g_nvs_config.target_port)` (`firmware/esp32-csi-node/main/main.c:435`); raw CSI, vitals, fused vitals and feature packets all call
  `stream_sender_send` (`csi_collector.c:369`, `edge_processing.c:987`, `:990`, `:1055`). The ADR diagram's "Port 5005 … + Port 5006" split
  does not exist in the firmware; see contradiction 9.6.
- **The laptop must stay on and the bridge must keep running** for anything to reach the Seed. There is no documented way to run the
  bridge on the Seed itself; the ADR says the host bridge "adds a hop but avoids running a UDP listener on the Pi Zero 2 W" (`ADR-069:302`).

### 1.3 Packets the ESP32 emits

Wire protocol table from the firmware README (`firmware/esp32-csi-node/README.md:298-302`):

```
| Magic | Name | Rate | Size | Contents |
|-------|------|------|------|----------|
| `0xC5110001` | CSI Frame (ADR-018) | ~20 Hz | Variable | Raw I/Q per subcarrier per antenna |
| `0xC5110002` | Vitals Packet | 1 Hz | 32 bytes | Presence, breathing BPM, heart rate, fall flag, occupancy |
| `0xC5110004` | WASM Output | Event-driven | Variable | Custom events from WASM modules (u8 type + f32 value) |
```

That README table omits the feature packet. The firmware header defines it (`firmware/esp32-csi-node/main/edge_processing.h:228-240`):

```c
/* ---- ADR-069: CSI Feature Vector packet (48 bytes, wire format) ---- */
#define EDGE_FEATURE_MAGIC  0xC5110003  /**< Feature vector packet magic. */

typedef struct __attribute__((packed)) {
    uint32_t magic;          /**< EDGE_FEATURE_MAGIC = 0xC5110003. */
    uint8_t  node_id;        /**< ESP32 node identifier. */
    uint8_t  reserved;       /**< Alignment padding. */
    uint16_t seq;            /**< Sequence number. */
    int64_t  timestamp_us;   /**< Microseconds since boot. */
    float    features[8];    /**< 8-dim normalized feature vector. */
} edge_feature_pkt_t;

_Static_assert(sizeof(edge_feature_pkt_t) == 48, "feature packet must be 48 bytes");
```

Feature packet layout as the tutorial prints it (`docs/tutorials/cognitum-seed-pretraining.md:650-661`):

```
Offset  Size  Type     Field
------  ----  -------  ----------------
0       4     uint32   magic (0xC5110003)
4       1     uint8    node_id
5       1     uint8    reserved
6       2     uint16   sequence number
8       8     int64    timestamp (microseconds since boot)
16      32    float[8] feature vector (8 x 4 bytes)
------  ----
Total: 48 bytes
```

Vitals packet, 32 bytes (`firmware/esp32-csi-node/README.md:329-343`):

```
Offset  Size  Field
0       4     Magic: 0xC5110002
4       1     Node ID
5       1     Flags (bit0=presence, bit1=fall, bit2=motion)
6       2     Breathing rate (BPM * 100, fixed-point)
8       4     Heart rate (BPM * 10000, fixed-point)
12      1     RSSI (i8)
13      1     Number of detected persons
14      2     Reserved
16      4     Motion energy (f32)
20      4     Presence score (f32)
24      4     Timestamp (ms since boot)
28      4     Reserved
```

Raw CSI frame, ADR-018 (`firmware/esp32-csi-node/README.md:306-320`):

```
Offset  Size  Field
0       4     Magic: 0xC5110001
4       1     Node ID
5       1     Number of antennas
6       2     Number of subcarriers (LE u16)
8       4     Frequency MHz (LE u32)
12      4     Sequence number (LE u32)
16      1     RSSI (i8)
17      1     Noise floor (i8)
18      1     PPDU type (ADR-110; zero when tagging is disabled)
19      1     Flags: bit0=40 MHz, bit2=STBC, bit4=sync valid,
              bit5=invalid first CSI word zeroed by firmware
20      N*2   I/Q pairs (n_antennas * n_subcarriers * 2 bytes)
```

Other magics defined in the firmware header: `0xC5110004` fused vitals when an mmWave radar is attached (48 bytes,
`edge_processing.h:242-269`), `0xC5110005` compressed frame (`edge_processing.h:29`). A script comment gives `0xC5110006` as
`rv_feature_state`, 60 bytes (`scripts/c6-presence-watcher.py:11-28`). The three sources disagree on what `0xC5110004` and
`0xC5110006` mean; see contradiction 9.7.

Feature and vitals packets are sent together at the vitals interval, default 1000 ms (`edge_processing.c:1257-1264`,
`Kconfig.projbuild:88-91`). At edge tier 0 there is no DSP task at all ("Edge tier 0: raw passthrough (no DSP task)",
`edge_processing.c:1464-1465`), so no vitals and no feature vectors: **the node must be at tier 1 or 2** (default 2).

### 1.4 How presence is decided on the ESP32

From `firmware/esp32-csi-node/main/edge_processing.c:1174-1208` (quoted, trimmed to the presence path):

```c
    /* --- Step 8: Motion energy (variance of recent phases) --- */
    if (s_history_len >= 10) {
        float sum = 0.0f, sum2 = 0.0f;
        uint16_t window = (s_history_len < 20) ? s_history_len : 20;
        ...
        float mean = sum / (float)window;
        s_motion_energy = (sum2 / (float)window) - (mean * mean);
        if (s_motion_energy < 0.0f) s_motion_energy = 0.0f;
    }

    /* --- Step 9: Presence detection --- */
    s_presence_score = s_motion_energy;

    /* Adaptive calibration: learn ambient noise level from first N frames. */
    if (!s_calibrated && s_cfg.presence_thresh == 0.0f) {
        calibration_update(s_motion_energy);
    }

    float threshold = s_cfg.presence_thresh;
    if (threshold == 0.0f && s_calibrated) {
        threshold = s_adaptive_threshold;
    } else if (threshold == 0.0f) {
        threshold = 0.05f;  /* Default until calibrated. */
    }
    ...
    s_presence_detected = presence_flag_update(s_presence_detected,
                                               s_presence_score, threshold,
                                               &s_presence_below_count);
```

What that means, in order:

1. **Motion energy** is the variance of the last up-to-20 phase samples.
2. **The presence score is the same number as the motion energy** (`s_presence_score = s_motion_energy;`, line 1190). The ADR's
   validation table notes this too: "Motion energy | 1.41 -- 14.92 | … | Same raw value as presence score" (`ADR-069:287`).
3. **Calibration.** For the first `EDGE_CALIB_FRAMES` = 1200 frames ("~60s at 20 Hz") the firmware accumulates the ambient level,
   then sets `threshold = mean + 3 * sigma`, floor 0.01 (`edge_processing.h:137-138`, `edge_processing.c:540-563`). This runs only
   when the configured presence threshold is 0 (auto). **The room should be empty during that first minute after boot**; the README's
   remedy for ghost detections is "re-calibrate by power-cycling in an empty room" (`firmware/esp32-csi-node/README.md:283-284`).
4. **Hysteresis.** Presence asserts when score > threshold, holds while score >= 0.5 × threshold, and clears only after 5 consecutive
   frames below the low threshold (`edge_processing.h:147-163`, `edge_processing.c:505-535`). Added for issue #996.

### 1.5 The 8 dimensions: what each means and how it is computed

This is the firmware source, which is the authority (`firmware/esp32-csi-node/main/edge_processing.c:998-1056`):

```c
static void send_feature_vector(void)
{
    edge_feature_pkt_t pkt;
    memset(&pkt, 0, sizeof(pkt));

    pkt.magic = EDGE_FEATURE_MAGIC;
    pkt.node_id = csi_collector_get_node_id();  /* #390: defensive copy */
    pkt.reserved = 0;
    pkt.seq = s_feature_seq++;
    pkt.timestamp_us = esp_timer_get_time();

    /* Dim 0: Presence score (0.0-1.0, normalized from raw score) */
    float p = s_presence_score;
    pkt.features[0] = p > 10.0f ? 1.0f : (p < 0.0f ? 0.0f : p / 10.0f);

    /* Dim 1: Motion energy (normalized, 0-1 range) */
    float m = s_motion_energy;
    pkt.features[1] = m > 10.0f ? 1.0f : (m < 0.0f ? 0.0f : m / 10.0f);

    /* Dim 2: Breathing rate (BPM / 30, 0-1 range) */
    pkt.features[2] = s_breathing_bpm > 0.0f
        ? (s_breathing_bpm / 30.0f > 1.0f ? 1.0f : s_breathing_bpm / 30.0f)
        : 0.0f;

    /* Dim 3: Heart rate (BPM / 120, 0-1 range) */
    pkt.features[3] = s_heartrate_bpm > 0.0f
        ? (s_heartrate_bpm / 120.0f > 1.0f ? 1.0f : s_heartrate_bpm / 120.0f)
        : 0.0f;

    /* Dim 4: Phase variance mean (top-K subcarriers) */
    float var_mean = 0.0f;
    if (s_top_k_count > 0) {
        float var_sum = 0.0f;
        uint8_t k = s_top_k_count < EDGE_TOP_K ? s_top_k_count : EDGE_TOP_K;
        for (uint8_t i = 0; i < k; i++) {
            var_sum += (float)welford_variance(&s_subcarrier_var[s_top_k[i]]);
        }
        var_mean = var_sum / (float)k;
    }
    pkt.features[4] = var_mean > 1.0f ? 1.0f : (var_mean < 0.0f ? 0.0f : var_mean);

    /* Dim 5: Person count (n_persons / 4, 0-1 range) */
    uint8_t n_active = 0;
    for (uint8_t i = 0; i < EDGE_MAX_PERSONS; i++) {
        if (s_persons[i].active) n_active++;
    }
    pkt.features[5] = (float)n_active / 4.0f;
    if (pkt.features[5] > 1.0f) pkt.features[5] = 1.0f;

    /* Dim 6: Fall risk (0.0 or 1.0 based on recent detection) */
    pkt.features[6] = s_fall_detected ? 1.0f : 0.0f;

    /* Dim 7: RSSI normalized ((rssi + 100) / 100, 0-1 range) */
    pkt.features[7] = ((float)s_latest_rssi + 100.0f) / 100.0f;
    if (pkt.features[7] > 1.0f) pkt.features[7] = 1.0f;
    if (pkt.features[7] < 0.0f) pkt.features[7] = 0.0f;

    stream_sender_send((const uint8_t *)&pkt, sizeof(pkt));
}
```

Summary table (firmware-native packet `0xC5110003`):

| Dim | Name | Formula in firmware | Meaning and caveat |
|---|---|---|---|
| 0 | Presence score | `s_presence_score / 10`, clamp 0..1 | Raw score is the phase variance (same value as dim 1). **Not** the boolean presence flag. |
| 1 | Motion energy | `s_motion_energy / 10`, clamp 0..1 | Variance of the last up-to-20 phase samples. |
| 2 | Breathing rate | `bpm / 30`, clamp, 0 when no estimate | Zero-crossing BPM on a 0.1–0.5 Hz band. Firmware accepts 6–40 BPM (`edge_processing.c:1169-1170`). |
| 3 | Heart rate | `bpm / 120`, clamp, 0 when no estimate | Autocorrelation periodicity; firmware accepts 40–180 BPM (`edge_processing.c:1167-1171`). Above 120 BPM saturates at 1.0. |
| 4 | Phase variance | mean Welford variance of top-K (K ≤ 8) subcarriers, clamp 0..1 | No scaling divisor. |
| 5 | Person count | `n_active / 4`, clamp | Slot heuristic, max 4 (`EDGE_MAX_PERSONS`, `edge_processing.h:96`). See section 5.5. |
| 6 | Fall | 1.0 or 0.0 | Phase-acceleration threshold, 3 consecutive frames, 5 s cooldown (`edge_processing.h:141-142`). |
| 7 | RSSI | `(rssi + 100) / 100`, clamp | −100 dBm → 0.0, 0 dBm → 1.0. |

**Consequence of dims 0 and 1 being the same raw number:** in the firmware-native packet, dimensions 0 and 1 carry identical values.
(Code reading: `edge_processing.c:1010-1015` with `:1190`. Not tested on hardware.)

The tutorial's version of this table, verbatim (`docs/tutorials/cognitum-seed-pretraining.md:615-624`), for comparison:

```
| Dim | Name | Raw Source | Normalization | Range | Example Values |
|-----|------|-----------|---------------|-------|----------------|
| 0 | Presence score | `presence_score` | `/ 15.0`, clamped | 0.0 -- 1.0 | Empty: 0.01-0.05, Occupied: 0.19-1.0 |
| 1 | Motion energy | `motion_energy` | `/ 10.0`, clamped | 0.0 -- 1.0 | Still: 0.05-0.15, Walking: 0.3-0.8 |
| 2 | Breathing rate | `breathing_bpm` | `/ 30.0`, clamped | 0.0 -- 1.0 | Normal: 0.5-0.8 (15-24 BPM), At rest: 0.67-1.0 (20-34 BPM observed) |
| 3 | Heart rate | `heartrate_bpm` | `/ 120.0`, clamped | 0.0 -- 1.0 | Resting: 0.50-0.67 (60-80 BPM), Active: 0.63-0.83 (75-99 BPM observed) |
| 4 | Phase variance | Welford variance | Mean of top-K subcarriers | 0.0 -- 1.0 | Stable: 0.1-0.3, Disturbed: 0.5-0.9 |
| 5 | Person count | `n_persons / 4.0` | Clamped to [0, 1] | 0.0 -- 1.0 | 0 people: 0.0, 1 person: 0.25, 2 people: 0.5 |
| 6 | Fall detected | Binary flag | 1.0 if fall, else 0.0 | 0.0 or 1.0 | Normal: 0.0, Fall event: 1.0 |
| 7 | RSSI | `(rssi + 100) / 100` | Clamped to [0, 1] | 0.0 -- 1.0 | Close: 0.57-0.66 (-43 to -34 dBm), Far: 0.28-0.40 (-72 to -60 dBm) |
```

The `/ 15.0` in row 0 is what the **bridge's vitals fallback** does, not what the firmware does (contradiction 9.2).

### 1.6 What the bridge does with packets

`scripts/seed_csi_bridge.py` accepts three packet types and turns **each one** into an 8-dim vector (`scripts/seed_csi_bridge.py:184-195`):

```python
def parse_packet(data: bytes) -> dict | None:
    """Try all packet formats."""
    if len(data) < 4:
        return None
    magic = struct.unpack_from("<I", data)[0]
    if magic == MAGIC_FEATURES:
        return _validate_features(parse_feature_packet(data))
    elif magic == MAGIC_VITALS:
        return _validate_features(parse_vitals_packet(data))
    elif magic == MAGIC_CSI_RAW:
        return _validate_features(parse_raw_csi_packet(data))
    return None
```

Struct formats (`scripts/seed_csi_bridge.py:53-67`):

```python
# Packet magic numbers
MAGIC_CSI_RAW   = 0xC5110001  # ADR-018 raw CSI frame
MAGIC_VITALS    = 0xC5110002  # ADR-039 vitals packet
MAGIC_FEATURES  = 0xC5110003  # ADR-069 feature vector (new)

# Feature vector packet: 4 + 1 + 1 + 2 + 8 + 32 = 48 bytes
FEATURE_PKT_FMT = "<IBBHq8f"
FEATURE_PKT_SIZE = struct.calcsize(FEATURE_PKT_FMT)  # 48

# Vitals packet (edge_processing.h edge_vitals_pkt_t, 32 bytes):
#   magic(4) + node_id(1) + flags(1) + breathing_rate(2) +
#   heartrate(4) + rssi(1) + n_persons(1) + reserved(2) +
#   motion_energy(4) + presence_score(4) + timestamp_ms(4) + reserved2(4)
VITALS_PKT_FMT = "<IBBHIbBxxffII"
VITALS_PKT_SIZE = 32
```

**Path A, feature packet `0xC5110003`:** the 8 floats are passed through unchanged; the packet is dropped if any float is NaN or inf
(`scripts/seed_csi_bridge.py:73-90`).

**Path B, vitals packet `0xC5110002` (fallback):** the bridge builds its own vector (`scripts/seed_csi_bridge.py:129-141`):

```python
    # Normalize to 0.0-1.0 range for 8-dim RVF vector.
    # Live readings show presence_score in 0-15 range and motion_energy in 0-10 range,
    # so divide by their respective maxima before clamping.
    features = [
        max(0.0, min(1.0, presence_score / 15.0)),               # dim 0: presence score (raw 0-15)
        max(0.0, min(1.0, motion_energy / 10.0)),                # dim 1: motion level (raw 0-10)
        max(0.0, min(1.0, br_bpm / 30.0)) if br_bpm > 0 else 0.0,  # dim 2: breathing rate
        max(0.0, min(1.0, hr_bpm / 120.0)) if hr_bpm > 0 else 0.0, # dim 3: heart rate
        0.5,                                                      # dim 4: phase variance (future)
        float(n_persons) / 4.0 if n_persons <= 4 else 1.0,      # dim 5: person count
        1.0 if fall else 0.0,                                     # dim 6: fall detected
        max(0.0, min(1.0, (rssi + 100) / 100.0)),               # dim 7: RSSI normalized
    ]
```

Note that the boolean flags are decoded (`presence = (flags & 0x01) != 0`, `scripts/seed_csi_bridge.py:125-127`) but the presence
boolean is **not** put into the vector; only the fall flag is used.

**Path C, raw CSI frame `0xC5110001`:** a placeholder vector (`scripts/seed_csi_bridge.py:150-167`):

```python
def parse_raw_csi_packet(data: bytes) -> dict | None:
    """Parse an ADR-018 raw CSI frame and extract basic features."""
    if len(data) < 8:
        return None
    magic = struct.unpack_from("<I", data)[0]
    if magic != MAGIC_CSI_RAW:
        return None
    # Extract node_id (byte 4) and RSSI (byte 5, signed)
    node_id = data[4] if len(data) > 4 else 0
    rssi = struct.unpack_from("b", data, 5)[0] if len(data) > 5 else -70
    # Minimal feature vector from raw CSI -- mostly placeholder
    features = [0.5, 0.5, 0.0, 0.0, 0.5, 0.5, 0.0, max(0.0, min(1.0, (rssi + 100) / 100.0))]
```

**Important consequences, from reading the code (not tested on hardware):**

1. Because the firmware has one UDP destination (section 1.2) and sends raw CSI frames regardless of edge tier
   (`csi_collector.c:361-372`), a node pointed at the bridge delivers raw CSI frames to the bridge port as well. The bridge will
   turn every one of them into a placeholder vector with **presence = 0.5** and ingest it. The vendor's own validation capture shows the
   ratio: "211 packets captured in 15 seconds: 196 raw CSI frames … 15 vitals frames" (`ADR-069:272-274`).
2. In that placeholder path the bridge reads "RSSI" from byte 5, but ADR-018 byte 5 is "Number of antennas" and RSSI is at byte 16
   (layout above). So dim 7 of those placeholder vectors is not RSSI.
3. Each second, each node also yields **two** real vectors (one from the vitals packet via Path B, one from the feature packet via Path A),
   with different dim 0 scaling (/15 versus /10) and dim 4 = 0.5 in the vitals-derived one.
4. The bridge has no flag to restrict ingestion to feature packets. The repository does not document a workaround.
5. If an mmWave radar is attached, the vitals packet is replaced by the fused `0xC5110004` packet (`edge_processing.c:940-991`), which the
   bridge does not parse (it returns `None` for unknown magics). The feature packet is still sent.

This does not match the tutorial's expected numbers ("`Total vectors` should grow by ~2 per second (1 per node per second)",
`docs/tutorials/cognitum-seed-pretraining.md:546`); see contradiction 9.5.

**Vector IDs.** The Seed deduplicates by content-addressed ID, so the bridge generates its own
(`scripts/seed_csi_bridge.py:198-207`):

```python
def _make_vector_id(node_id: int, timestamp_us: int, seq_counter: int) -> int:
    key = f"{node_id}:{timestamp_us}:{seq_counter}".encode()
    digest = hashlib.sha256(key).digest()
    # Take first 4 bytes as unsigned 32-bit int
    return struct.unpack("<I", digest[:4])[0]
```

Background: "Similar feature vectors hash to the same ID, causing the Seed to silently drop duplicates. **Fixed in bridge**"
(`ADR-069:300`). The node id is used only to build the hash; **no node id, timestamp or packet type is sent to the Seed as metadata**
(the ingest body is only `{"vectors": [...]}`, section 4.2), so vectors in the Seed cannot be attributed to a node or a time by the
RuView bridge.

**Batching.** Flush when the batch reaches `--batch-size` (default 10) or `--flush-interval` seconds (default 10) have passed; one retry
after 2 s on failure, then the batch is dropped and counted as an error (`scripts/seed_csi_bridge.py:290-316`, `:475-487`).

### 1.7 What the Seed does with the vectors

Everything in this subsection is **as described by RuView's ADR-069**. The Seed's own firmware source is not in this repository, so
none of it can be confirmed from code here.

Seed capabilities listed (`docs/adr/ADR-069-cognitum-seed-csi-pipeline.md:18-29`):

```
2. **Cognitum Seed** (USB / 169.254.42.1 / 192.168.1.109) — A Pi Zero 2 W edge intelligence appliance running firmware v0.8.1. It provides:
   - **RVF vector store** — Append-only binary format with content-addressed IDs, kNN queries (cosine/L2/dot), and kNN graph with boundary analysis
   - **Witness chain** — SHA-256 tamper-evident audit trail for every write operation
   - **Ed25519 custody** — Device-bound keypair for cryptographic attestation
   - **Sensor pipeline** — 5 sensors (reed switch, PIR, vibration, ADS1115 4-ch ADC, BME280), 13 drift detectors, anti-spoofing
   - **Cognitive container** — Spectral graph analysis with Stoer-Wagner min-cut fragility scoring
   - **MCP proxy** — 114 tools via JSON-RPC 2.0 for AI assistant integration
   - **Thermal governor** — DVFS management with zone-based frequency scaling
   - **Temporal coherence** — Phase boundary detection across vector store evolution
   - **Swarm sync** — Epoch-based delta replication between peers
   - **Reflex rules** — 3 rules (fragility alarm, drift cutoff, HD anomaly indicator)
   - **98 HTTPS API endpoints** with per-client bearer token authentication
```

Stage 3, verbatim (`ADR-069:192-215`):

```
1. **kNN Graph** — Rebuilt every 10 seconds. Similar sensing states cluster together. Anomalous states (intruder, fall, unusual breathing) appear as outliers.

2. **Boundary Analysis** — Stoer-Wagner min-cut computes a fragility score (0.0–1.0). High fragility indicates the vector space is splitting — a regime change in the environment (door opened, person entered/left, HVAC state change).

3. **Temporal Coherence** — Phase boundary detection across the vector store timeline identifies when the environment transitions between states (occupied → empty, day → night, normal → abnormal).

4. **Reflex Rules** — Three pre-configured rules fire automatically:
   - `fragility_alarm` (threshold 0.3) → relay actuator for presence alert
   - `drift_cutoff` (threshold 1.0) → cutoff when sensor drift detected
   - `hd_anomaly_indicator` (threshold 200) → PWM brightness for anomaly severity

5. **Sensor Fusion** — The Seed's BME280 (temperature/humidity/pressure) and PIR sensor provide environmental ground truth that correlates with CSI features:
   - PIR motion validates CSI presence detection
   - Temperature changes correlate with occupancy
   - Humidity changes correlate with breathing detection fidelity
```

Witness chain: "Each ingest automatically appends a witness entry, providing a tamper-evident record of all sensing data. The epoch
increments monotonically, and the SHA-256 chain can be verified at any time via `POST /api/v1/witness/verify`." (`ADR-069:190`)

How the tutorial tells you to interpret the outputs (`docs/tutorials/cognitum-seed-pretraining.md:545-551`, `:578-579`, `:706-708`):

- "`Valid: True` on the witness chain means no data tampering"
- "`Fragility score` rises during transitions and drops during stable scenarios"
- "`phase_count` should roughly correspond to the number of distinct scenarios the Seed has observed"
- "Low distances (< 0.1) indicate the query vector is similar to stored vectors"
- "A `fragility_score` above 0.3 indicates the environment is in or near a transition state. The `boundary_count` roughly corresponds
  to the number of distinct "states" (scenarios) the Seed has observed."

Storage budget (`ADR-069:244-254`):

```
| Timeframe | Vectors/node | 4 nodes | RVF size | RAM |
|-----------|-------------|---------|----------|-----|
| 1 hour | 3,600 | 14,400 | ~580 KB | ~6 MB |
| 24 hours | 86,400 | 345,600 | ~14 MB | ~140 MB |
| 7 days | 604,800 | 2,419,200 | ~97 MB | exceeds |

**Compaction policy:** Run `POST /api/v1/store/compact` daily at 03:00, retaining only the last 24 hours of vectors. Archive older vectors to USB drive via `POST /api/v1/store/export` before compaction.

**Dimension reduction:** For deployments exceeding 100K vectors, reduce feature extraction rate to 0.1 Hz (one vector per 10 seconds) or increase compaction frequency.
```

(Those budgets assume 1 vector per node per second. With the raw-CSI placeholder behaviour in section 1.6 the real rate would be much
higher; that is my inference from the code.)

### 1.8 A second, different path: the ESP32 posting straight to the Seed (ADR-066 "swarm bridge")

The firmware also contains `swarm_bridge.c`, enabled by provisioning `--seed-url`. It does **not** send the presence feature vector.
It POSTs a "happiness" vector (ADR-065 hotel-guest mood scoring) and only when the presence flag is set
(`firmware/esp32-csi-node/main/swarm_bridge.c:313-330`). Status of ADR-066: "Proposed" (`docs/adr/ADR-066-esp32-swarm-seed-coordinator.md:3`).

This path is currently **not usable against a Seed over HTTPS**: issue #1001 (open) reports that the Seed's "Cognitum Device CA" has a
critical Name Constraints extension with `iPAddress` subtrees that mbedTLS on the ESP32 cannot parse, and that the Seed is
"**TLS 1.3-only**" while the default firmware build is TLS 1.2-only. Maintainer, 2026-07-18: "This remains blocked by the upstream
Cognitum Seed certificate chain". The reporter's working fallback is the laptop bridge: "OpenSSL/Python support IP name constraints,
so the host bridge connects fine." (#1001; earlier stack overflow in the same task, #949, fixed in PR #975.)

**Conclusion for this user: use the laptop bridge path (ADR-069), not `--seed-url`.**

Sources for section 1: `docs/adr/ADR-069-cognitum-seed-csi-pipeline.md`; `docs/tutorials/cognitum-seed-pretraining.md`;
`scripts/seed_csi_bridge.py`; `firmware/esp32-csi-node/main/edge_processing.c`, `edge_processing.h`, `csi_collector.c`, `main.c`,
`swarm_bridge.c`, `Kconfig.projbuild`; `firmware/esp32-csi-node/README.md`; issues #1001, #949, #996.

---

## 2. Hardware

### 2.1 Boards supported and not supported

| Board | Status | Source |
|---|---|---|
| **ESP32-S3, 8 MB flash** | Supported, production target. "Any ESP32-S3 with 8 MB flash works". Recommended boards: "ESP32-S3-DevKitC-1, XIAO ESP32-S3". | `firmware/esp32-csi-node/README.md:204-209` |
| ESP32-S3, 4 MB flash (e.g. "ESP32-S3 SuperMini 4MB") | Supported with the 4 MB bundle and partition table. | `docs/user-guide.md:1938`; `firmware/esp32-csi-node/partitions_4mb.csv` |
| ESP32-S3 with 16 MB flash + 8 MB PSRAM ("N16R8-class") | A user ran the 8 MB image on it: "The 8 MB image runs fine here". Not an official statement. | #949 |
| ESP32-C6 | "research target" (Wi-Fi 6 / 802.15.4). Single-core 160 MHz, no PSRAM. Separate C6 bundle. | `firmware/esp32-csi-node/README.md:5`; `docs/user-guide.md:1898-1899` |
| Original ESP32, ESP32-C3 | **Not supported** "(single-core, insufficient for CSI DSP)". | `README.md:776`; tutorial `:40` |
| ESP8266 | **Not supported**: "does not expose WiFi Channel State Information (CSI) through its SDK". | `docs/user-guide.md:2916-2917` |
| Coin-sized S3 clones (ESP32-S3-Zero, SuperMini, similar) | Work, but a **thermal warning**: "in at least one field report, boards that ran hot during a session failed to power on afterward (regulator damage suspected". | `firmware/esp32-csi-node/README.md:213` |

Firmware README hardware table, verbatim (`firmware/esp32-csi-node/README.md:202-209`):

```
| Component | Specification | Notes |
|-----------|---------------|-------|
| **SoC** | ESP32-S3 (QFN56) | Dual-core Xtensa LX7, 240 MHz |
| **Flash** | 8 MB | ~943 KB used by firmware |
| **PSRAM** | 8 MB | 640 KB used for WASM arenas |
| **USB bridge** | Silicon Labs CP210x | Install the [CP210x driver](https://www.silabs.com/developers/usb-to-uart-bridge-vcp-drivers) |
| **Recommended boards** | ESP32-S3-DevKitC-1, XIAO ESP32-S3 | Any ESP32-S3 with 8 MB flash works |
| **Deployment** | 3-6 nodes per room | Multistatic mesh for 360-degree coverage |
```

**Caveat about display-less boards such as the DevKitC-1.** The same README says: "**Display-less boards (ESP32-S3-DevKitC-1 and
similar):** build with the `sdkconfig.defaults.devkitc` overlay instead — the default build compiles display support in, and the
runtime panel probe false-positives on boards with no panel, which disables the RuView#893 MGMT+DATA CSI upgrade and collapses CSI
yield to 0 pps." (`firmware/esp32-csi-node/README.md:122-128`; overlay header `firmware/esp32-csi-node/sdkconfig.defaults.devkitc:1-17`.)
The repository does not say which configuration the pre-built release bundles were built with, so it does not say whether a pre-built
bundle works on a bare DevKitC-1 without rebuilding. See gap G6. This sits awkwardly beside the DevKitC-1 being a "recommended board".

**Which USB port.** "On most ESP32-S3-DevKitC boards, the left port is the USB-to-UART bridge (CP2102/CH340) used for flashing and
serial monitor. The right port is the native USB (USB-JTAG) which requires different drivers and isn't used by the RuView firmware."
(`docs/TROUBLESHOOTING.md:107-111`)

### 2.2 Quantity

- Tutorial: **2** ESP32-S3 boards. (`docs/tutorials/cognitum-seed-pretraining.md:40`)
- ADR-069 validation and its bill of materials: **1** ESP32-S3. (`ADR-069:260-266`, `:354-361`)
- Firmware README: "A single node is mainly useful for presence and motion along one RF link. Three or more spatially separated links
  improve geometry and track separation." Deployment "3-6 nodes per room". (`firmware/esp32-csi-node/README.md:209-211`)
- Seed capacity claim: "One Seed manages up to 20 ESP32 nodes." (`examples/happiness-vector/README.md:59`); "adequate for 20 nodes but
  not 100+" (`ADR-066:265`).

For presence only, one board is the documented minimum.

### 2.3 Cost: the documents disagree

| Item | Price stated | Source |
|---|---|---|
| ESP32-S3 (8 MB) | ~$9 | tutorial `:40`; `ADR-069:358` |
| ESP32-S3 dev board | ~$8 | `docs/user-guide.md:1908` |
| ESP32-S3 "QFN56 (4MB flash, 2MB PSRAM)" | ~$4 | `examples/happiness-vector/README.md:55` |
| "$7 microcontroller" | $7 | `firmware/esp32-csi-node/README.md:3` |
| Cognitum Seed | ~$15 | tutorial `:41`; `ADR-069:359`; `docs/user-guide.md:543` |
| Cognitum Seed | ~$20 | `examples/happiness-vector/README.md:56` |
| Cognitum Seed | $131 | `docs/readme-details.md:135`, `:283`, `:928` |
| USB-C data cable | ~$3 each | tutorial `:42` |
| Tutorial total (2 ESP32 + Seed + 3 cables) | "~$36" | tutorial `:44` |
| ADR-069 total (1 ESP32 + Seed + 1 cable) | "~$27" | `ADR-069:361` |
| "ESP32 + Cognitum Seed" | "~$140" | `README.md:172`, `:200` |

`docs/readme-details.md` even prints both Seed prices nine lines apart: "($131)" at line 928 and "Cognitum Seed ($15)" at line 931.

### 2.4 Cables

"USB-C data cables | 3 | ~$3 each | Must be **data** cables, not charge-only" (tutorial `:42`). Three = one per ESP32 plus one for the Seed.
The repository does not state which connector the Seed has, nor which connector any particular ESP32 board has.

### 2.5 Placement and distances

Tutorial layout, verbatim (`docs/tutorials/cognitum-seed-pretraining.md:100-121`):

```
  ┌─────────────────────────────────────────────────┐
  │                    Room                          │
  │                                                  │
  │  [ESP32 #1]                       [ESP32 #2]    │
  │   node_id=1                        node_id=2    │
  │   on shelf                         on desk      │
  │   ~1.5m high                       ~0.8m high   │
  │                                                  │
  │           3-5 meters apart                       │
  │                                                  │
  │            [Cognitum Seed]                       │
  │             on table, USB to laptop              │
  │                                                  │
  │            [Host Laptop]                         │
  │             running bridge script                │
  └─────────────────────────────────────────────────┘
```

"Place the two ESP32 nodes 3-5 meters apart at different heights. This gives the multi-node pipeline spatial diversity".

Other placement and range statements:

- Vital signs: "Subject within ~3-5 meters of an access point (up to ~8 m with multistatic mesh)"; "Relatively stationary subject".
  (`docs/user-guide.md:1328-1331`)
- "Presence detection range | Reliable at 3 m through walls" in a table headed "Measured on hardware". (`docs/readme-details.md:866`)
- "Each node covers ~10m radius through walls." (`examples/happiness-vector/README.md:59`)
- "If WiFi won't connect … Move the ESP32 closer to the access point" (tutorial `:769`).
- Thermal: give compact boards airflow, "don't stack or enclose them" (`firmware/esp32-csi-node/README.md:213`).

The repository gives no placement guidance for a single-node presence setup (where to put the one ESP32 relative to the router and the
monitored area). See gap G7.

### 2.6 Router / WiFi requirements

- "All devices must be on the same WiFi network." (tutorial `:79`)
- "Make sure you are on a 2.4 GHz network (ESP32 does not support 5 GHz)". (tutorial `:768`)
- The laptop must be reachable from the ESP32 on UDP 5006: "Check your firewall -- UDP port 5006 must be open for inbound traffic"
  (tutorial `:785`).
- The ADR validation used channel 5 on a network named `ruv.net`. (`ADR-069:264`)
- The firmware keeps the radio awake (`WIFI_PS_NONE`) and by default pings the gateway at 50 Hz to generate CSI
  (`Kconfig.projbuild:64-72`). Issue #978 attributes home-WiFi degradation to many such nodes on one 2.4 GHz channel ("N always-on
  radios occupying one channel with no power-save") and recommends a dedicated SSID/AP for a fleet. One or two nodes are not what that
  issue was about, but the mechanism is the same.
- Contradiction: `provision.py --channel` accepts "36-177 for 5GHz" and the CI matrix has a "`5ghz-channel` … 5 GHz CSI collection"
  case (`firmware/esp32-csi-node/provision.py:615`; `firmware/esp32-csi-node/README.md:772`), while the tutorial and #978 say the
  ESP32 is 2.4 GHz only. See contradiction 9.11.

### 2.7 Shopping list for this user

| # | Item | Quantity | Why | Source |
|---|---|---|---|---|
| 1 | ESP32-S3 dev board, **8 MB flash**, full-size (DevKitC-1 or XIAO ESP32-S3 class) | 1 minimum, 2 to follow the tutorial | CSI capture and presence heuristic | tutorial `:40`; firmware README `:204-209` |
| 2 | USB-C **data** cable | one per ESP32, plus one for the Seed if not already owned | Flashing, provisioning, power | tutorial `:42` |
| 3 | A 2.4 GHz WiFi network the Mac and the ESP32 can both join | existing | CSI source and UDP path | tutorial `:79`, `:768` |
| 4 | USB power source for each ESP32 once deployed | one per ESP32 | The repo does not specify a power supply; boards are USB-powered in the tutorial | not stated in repo |

Avoid: original ESP32, ESP32-C3, ESP8266 (unsupported); coin-sized S3 clones for unattended use (thermal warning). Prefer a board
whose flash size is printed in the listing; "Never write [the 8 MB bundle] to an ESP32-C6 or a 4 MB S3" (bundle `FLASHING.md`).

Optional, not needed for presence: Seeed MR60BHA2 60 GHz radar (~$15) or HLK-LD2410 24 GHz radar (~$3), section 6.2.

Sources for section 2: files cited inline; issues #949, #978.

---

## 3. Step-by-step setup on macOS

The tutorial was written with Windows `COM` ports. Every place I changed something for macOS, zsh or `uv` is marked
**[macOS adaptation]**. Those adaptations are mine, are not in the repository, and are untested.

### 3.0 Prerequisites on the Mac

Tutorial, verbatim (`docs/tutorials/cognitum-seed-pretraining.md:50-60`):

```bash
# Python 3.10 or later
python --version
# Expected: Python 3.10.x or later

# esptool for flashing firmware
pip install esptool

# pyserial for serial monitoring (optional but useful)
pip install pyserial
```

`provision.py` states its own requirements (`firmware/esp32-csi-node/provision.py:13-15`):

```
Requirements:
    pip install 'esptool>=5.0' esp-idf-nvs-partition-gen
    (or use the nvs_partition_gen.py bundled with ESP-IDF)
```

**[macOS adaptation]** with `uv`, no global installs. `provision.py` calls `sys.executable -m esptool` and
`sys.executable -m esp_idf_nvs_partition_gen` (`provision.py:345-351`, `:507-513`), so both packages must be importable by the same
interpreter that runs the script; `uv run --with` provides that:

```bash
cd /Users/sanjib/codes/cognitum/docs/raw/github/RuView

# flashing
uv run --with 'esptool>=5.0' python -m esptool version

# provisioning (esptool + NVS generator in the same environment)
uv run --with 'esptool>=5.0' --with esp-idf-nvs-partition-gen \
  python firmware/esp32-csi-node/provision.py --help

# the bridge uses only the Python standard library (imports at scripts/seed_csi_bridge.py:32-44)
uv run python scripts/seed_csi_bridge.py --help
```

"You do not need the Rust toolchain for this tutorial." (tutorial `:62-64`)

Driver: the firmware README says to install the Silicon Labs CP210x driver for boards with that bridge
(`firmware/esp32-csi-node/README.md:207`). The repository does not say whether current macOS needs it.

### 3.1 Find the Mac's WiFi IP address

Tutorial (`docs/tutorials/cognitum-seed-pretraining.md:86-92`):

```bash
# Windows
ipconfig | findstr "IPv4"

# macOS / Linux
ip addr show | grep "inet " | grep -v 127.0.0.1
```

**[macOS adaptation]** macOS has no `ip` command by default. Use:

```bash
ipconfig getifaddr en0          # WiFi interface is usually en0
ifconfig | grep "inet " | grep -v 127.0.0.1
```

This address is what the ESP32 is told to send to. If DHCP changes it, the ESP32 must be re-provisioned.

### 3.2 Connect and check the Seed (documented here; **do not run in this task**, device access is handled elsewhere)

Tutorial step 2.1 (`docs/tutorials/cognitum-seed-pretraining.md:123-149`): plug the Seed in with a USB data cable, "Wait 30-60 seconds
for it to boot", then:

```bash
curl -sk https://169.254.42.1:8443/api/v1/status
```

Expected output "(abbreviated)":

```json
{
  "device_id": "ecaf97dd-fc90-4b0e-b0e7-e9f896b9fbb6",
  "total_vectors": 0,
  "epoch": 1,
  "dimension": 8,
  "uptime_secs": 45
}
```

"You can also open `https://169.254.42.1:8443/guide` in a browser (accept the self-signed certificate warning) to see the Seed's setup
guide." Issue #351 adds: "**API Explorer:** https://169.254.42.1:8443/ (USB connection)".

The store dimension must be 8 for these vectors ("This maps directly to the Seed's store dimension of 8", `ADR-069:152`). The repository
does not say what happens if the Seed's store has a different dimension or already contains other vectors.

Checking the USB network interface, tutorial (`:839-845`):

```bash
# Windows
ipconfig | findstr "169.254"

# macOS / Linux
ip addr show | grep "169.254"
```

**[macOS adaptation]** `ifconfig | grep "169.254"`.

### 3.3 Pair with the Seed to get a bearer token

Tutorial step 2.2 (`docs/tutorials/cognitum-seed-pretraining.md:151-180`):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/pair \
  -H "Content-Type: application/json" \
  -d '{"client_name": "wifi-densepose-tutorial"}'
```

Expected output:

```json
{
  "token": "seed_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
  "expires": null,
  "permissions": ["read", "write", "admin"]
}
```

```bash
export SEED_TOKEN="seed_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
```

"Pairing can only be initiated from the USB interface (169.254.42.1), not from WiFi -- this is a security feature."

**The user guide and the v0.5.4 release notes add a step the tutorial omits**: open a pairing window first
(`docs/user-guide.md:558-562`; v0.5.4-esp32 release notes):

```bash
# 2. Pair your client (opens a 30-second window, USB-only for security)
curl -sk -X POST https://169.254.42.1:8443/api/v1/pair/window
curl -sk -X POST https://169.254.42.1:8443/api/v1/pair \
  -H 'Content-Type: application/json' -d '{"client_name":"my-laptop"}'
# Save the returned token — it is shown only once
```

A third variant exists in the happiness example, over plain HTTP on port 80 with a different field name
(`examples/happiness-vector/README.md:86-92`):

```bash
# Via USB (link-local, no token needed)
curl -X POST http://169.254.42.1/api/v1/pair/window
curl -X POST http://169.254.42.1/api/v1/pair -H "Content-Type: application/json" \
  -d '{"name":"esp32-swarm"}'
# Save the token from the response
```

Which request body the Seed accepts (`client_name` versus `name`), and whether `/pair/window` is required, must be settled against the
device. See contradiction 9.8. In zsh, `export SEED_TOKEN=...` works as written; to keep it across terminals put it in a file you
source, and "Do not commit it to git" (tutorial `:179-180`).

### 3.4 Get the firmware binaries

**What the tutorial says** (`docs/tutorials/cognitum-seed-pretraining.md:66-75`): "Download the v0.5.4 firmware binaries from the
GitHub releases page":

```
esp32-csi-node.bin          -- Main firmware (8MB flash)
bootloader.bin              -- Bootloader
partition-table.bin         -- Partition table
ota_data_initial.bin        -- OTA data
```

**What exists in releases now** (`gh release list -R ruvnet/RuView`, 2026-10-06):

| Tag | Date | Status | Assets |
|---|---|---|---|
| `v0.8.13-esp32` | 2026-09-29 | **Pre-release**; "Tested on one ESP32-C6 board"; "The ESP32-S3 builds are compiled and CI-tested, but not hardware-tested with this change." | `esp32-csi-node-firmware-8mb.tar.gz` (804,683 B), `esp32-csi-node-firmware-4mb.tar.gz` (630,585 B), `esp32-csi-node-firmware-c6-4mb.tar.gz` (653,325 B), `SHA256SUMS.txt` |
| `v0.8.8-esp32` | 2026-08-31 | **Latest non-pre-release firmware** | `esp32-csi-node-v0.8.8-s3-8mb-flash-bundle.zip` (778,550 B), `…-s3-4mb-flash-bundle.zip` (627,559 B), `…-c6-4mb-flash-bundle.zip` (675,373 B), app-only `…-s3-8mb.bin` (1,127,104 B), `…-s3-4mb.bin`, `…-c6-4mb.bin`, `SHA256SUMS.txt` |
| `v0.5.4-esp32` | 2026-04-02 | The tutorial's version, "Cognitum Seed Integration" | `bootloader.bin` (18,880 B), `esp32-csi-node.bin` (864,048 B), `ota_data_initial.bin` (8,192 B), `partition-table.bin` (3,072 B), `SHA256SUMS.txt` |

Full list of `-esp32` firmware tags, newest first: v0.8.13 (pre), v0.8.8, v0.8.4, v0.8.3, v0.8.2, v0.8.1, v0.8.0, v0.7.1, v0.7.0, v0.6.9,
v0.6.8, v0.6.7, v0.6.6, v0.6.5, v0.6.4, v0.6.3, v0.6.2, v0.6.1, v0.6.0, v0.5.5, v0.5.4, v0.5.3, v0.5.2, v0.5.1, v0.5.0, v0.4.3.1,
v0.4.3, v0.4.2, v0.4.1, v0.4.0-alpha (pre), v0.3.0-alpha (pre), v0.2.0, v0.1.0.

Do not confuse these with the many `vNNNN` releases (for example `v3060`, marked "Latest" by GitHub): "The repository's automated
`vNNNN` server releases (for example `v2655`) are not firmware tags; do not use their presence or absence of assets as firmware
provenance." (`firmware/esp32-csi-node/README.md:380-384`)

**Does current firmware still send the Seed feature vector?** Yes. `send_feature_vector()` is present and called at the
`v0.8.8-esp32` tag (`edge_processing.c:998`, `:1263` at that tag, checked via the GitHub API) and at `v0.5.4-esp32` (`:644`, `:858`).

**Which version to flash.** The firmware README's own quick start says "Download the 0.8.8 release"
(`firmware/esp32-csi-node/README.md:70-84`), and 0.8.8 contains fixes that matter for presence (presence flicker #996, phantom
person count #998, "An empty-room decision can no longer carry a nonzero person count"). v0.5.4 is the only version the Seed
tutorial was written against. The repository contains no statement that the Seed bridge was re-validated on any firmware after
v0.5.4/v0.5.5. See gap G5.

**[macOS adaptation]** download with the GitHub CLI and verify:

```bash
mkdir -p ~/ruview-fw && cd ~/ruview-fw
gh release download v0.8.8-esp32 -R ruvnet/RuView \
  -p "esp32-csi-node-v0.8.8-s3-8mb-flash-bundle.zip" -p SHA256SUMS.txt
shasum -a 256 esp32-csi-node-v0.8.8-s3-8mb-flash-bundle.zip
# expected (from the release notes):
# 132d3d4fe3f23625eccbf6b4c2f404b31cb94f754bb2638d98cf2d0f65f8de46
unzip esp32-csi-node-v0.8.8-s3-8mb-flash-bundle.zip -d s3-8mb
```

I downloaded that bundle on 2026-10-06 and its SHA-256 matched the value above. Bundle contents: `bootloader.bin` (18,880 B),
`partition-table.bin` (3,072 B), `ota_data_initial.bin` (8,192 B), `esp32-csi-node.bin` (1,127,104 B), `FLASHING.md`, `README.md`,
`RELEASE_NOTES.md`, `SHA256SUMS.txt`, `version.txt` (`0.8.8`).

Checksums for v0.5.4 (its `SHA256SUMS.txt`):

```
cbb8e3badac535103fd7dbbba06d2f3a5e5cbd9e332b4f5679b4c605c489acc0 *bootloader.bin
cf05de2bb71f583faa439bf6d8f3394acbdd9d1f3dacf5936f21c85b08426797 *esp32-csi-node.bin
7d2c7ac4888bfd75cd5f56e8d61f69595121183afc81556c876732fd3782c62f *ota_data_initial.bin
4c2cc4ffd52641e23b779bd57b3908014083ac3c1aab395756478c89e70d81f0 *partition-table.bin
```

Binaries are also committed in the repository at `firmware/esp32-csi-node/release_bins/` (`bootloader.bin`, `partition-table.bin`,
`partition-table-4mb.bin`, `ota_data_initial.bin`, `esp32-csi-node.bin`, `esp32-csi-node-4mb.bin`); `release_bins/version.txt` says
`0.6.7`, built 2026-06-02, "display-less boards capture DATA frames (CSI yield 0pps fix); hardware-verified on ESP32-C6".
The source tree's `firmware/esp32-csi-node/version.txt` says `0.8.12`, but there is no `v0.8.12-esp32` release or tag.

### 3.5 Find the ESP32's serial port on macOS

The repository gives four different macOS answers:

| Source | macOS port |
|---|---|
| Tutorial `:191-192` | `ls /dev/tty.usb*` |
| `firmware/esp32-csi-node/README.md:416` | `/dev/cu.SLAB_USBtoUART` |
| Issue #34 (pinned ESP32 tutorial) | "`ls /dev/cu.usbserial*` or `ls /dev/cu.SLAB_USBtoUART`" |
| v0.8.8 bundle `FLASHING.md` | `/dev/cu.usbmodemXXXX` |

**[macOS adaptation]** list everything and pick the one that appears when the board is plugged in:

```bash
ls /dev/cu.*
# or, with pyserial, the tutorial's cross-platform command:
uv run --with pyserial python -m serial.tools.list_ports
```

Which name you get depends on the board's USB chip (native USB shows as `usbmodem`, a CP210x or CH340 bridge as `SLAB_USBtoUART` or
`usbserial`); that mapping is general knowledge, not from the repository. Below, `/dev/cu.usbmodemXXXX` stands for whatever you found.

### 3.6 Flash the firmware

**The tutorial's command has the wrong offsets. Do not use it as written.** Tutorial (`docs/tutorials/cognitum-seed-pretraining.md:200-207`):

```bash
esptool.py --chip esp32s3 --port COM9 --baud 460800 \
  write_flash \
  0x0     bootloader.bin \
  0x8000  partition-table.bin \
  0xd000  ota_data_initial.bin \
  0x10000 esp32-csi-node.bin
```

Every other source, including the v0.5.4 release notes themselves, uses `0xf000` and `0x20000`. I parsed the `partition-table.bin`
shipped in the v0.5.4 release; it defines:

```
nvs        type=1 subtype=0x02 offset=0x9000 size=0x6000
otadata    type=1 subtype=0x00 offset=0xf000 size=0x2000
phy_init   type=1 subtype=0x01 offset=0x11000 size=0x1000
ota_0      type=0 subtype=0x10 offset=0x20000 size=0x1d0000
ota_1      type=0 subtype=0x11 offset=0x1f0000 size=0x1d0000
```

So OTA data belongs at `0xf000` and the application at `0x20000`. The tutorial's `0xd000` would land inside the NVS partition
(`0x9000`–`0xf000`), and `0x10000` is not where the partition table says the app lives. Current source agrees:
"Offsets must match `partitions_display.csv` (8 MB) or `partitions_4mb.csv` (4 MB): `bootloader=0x0`, `partition-table=0x8000`,
`otadata=0xf000`, `app (ota_0)=0x20000`." (`firmware/esp32-csi-node/README.md:132-133`)

**Correct command, from the v0.8.8 S3 8 MB bundle's `FLASHING.md` (already written for macOS):**

```bash
python3 -m esptool --chip esp32s3 --port /dev/cu.usbmodemXXXX --baud 460800 write_flash \
  0x0000 bootloader.bin \
  0x8000 partition-table.bin \
  0xf000 ota_data_initial.bin \
  0x20000 esp32-csi-node.bin
```

The bundle's notes: "Use this bundle only with an ESP32-S3 whose physical flash is 8 MB. Never write it to an ESP32-C6 or a 4 MB S3."
"These four files do not include an NVS image, so this command preserves the existing NVS region." "Do not erase flash if you want to
retain the node's WiFi and RuView settings."

**[macOS adaptation]** the same with `uv`, run inside the extracted bundle directory:

```bash
cd ~/ruview-fw/s3-8mb
uv run --with 'esptool>=5.0' python -m esptool --chip esp32s3 \
  --port /dev/cu.usbmodemXXXX --baud 460800 write_flash \
  0x0000 bootloader.bin \
  0x8000 partition-table.bin \
  0xf000 ota_data_initial.bin \
  0x20000 esp32-csi-node.bin
```

Variants printed elsewhere in the repository:

```bash
# firmware/esp32-csi-node/README.md:89-94  (8 MB S3, explicit flash mode/size)
python -m esptool --chip esp32s3 --port COM7 --baud 460800 \
  write_flash --flash_mode dio --flash_size 8MB \
  0x0     bootloader.bin \
  0x8000  partition-table.bin \
  0xf000  ota_data_initial.bin \
  0x20000 esp32-csi-node.bin
```

```bash
# docs/user-guide.md:1931-1936  (hyphenated esptool v5 spelling)
python -m esptool --chip esp32s3 --port COM7 --baud 460800 \
  write-flash --flash-mode dio --flash-size 8MB --flash-freq 80m \
  0x0 bootloader.bin 0x8000 partition-table.bin \
  0xf000 ota_data_initial.bin 0x20000 esp32-csi-node.bin
```

```bash
# docs/user-guide.md:1940-1945  (4 MB boards)
python -m esptool --chip esp32s3 --port COM7 --baud 460800 \
  write-flash --flash-mode dio --flash-size 4MB --flash-freq 80m \
  0x0 bootloader.bin 0x8000 partition-table-4mb.bin \
  0xF000 ota_data_initial.bin 0x20000 esp32-csi-node-4mb.bin
```

Tutorial's expected tail of output (`:211-217`):

```
Writing at 0x000f4000... (100 %)
Wrote 978432 bytes (...)
Hash of data verified.
Leaving...
Hard resetting via RTS pin...
```

Building from source is optional and Docker-based ("Docker -- the only reliable method"), `firmware/esp32-csi-node/README.md:112-120`:

```bash
# From the repository root:
MSYS_NO_PATHCONV=1 docker run --rm \
  -v "$(pwd)/firmware/esp32-csi-node:/project" -w /project \
  espressif/idf:v5.4 bash -c \
  "rm -rf build sdkconfig && idf.py set-target esp32s3 && idf.py build"
```

For a display-less board, the overlay build command is in `firmware/esp32-csi-node/sdkconfig.defaults.devkitc:10-15`:

```bash
#   MSYS_NO_PATHCONV=1 docker run --rm \
#     -v "$(pwd)/firmware/esp32-csi-node:/project" -w /project \
#     espressif/idf:v5.4 bash -c \
#     "rm -rf build sdkconfig && idf.py -DSDKCONFIG_DEFAULTS='sdkconfig.defaults;sdkconfig.defaults.devkitc' set-target esp32s3 && idf.py -DSDKCONFIG_DEFAULTS='sdkconfig.defaults;sdkconfig.defaults.devkitc' build"
```

(`MSYS_NO_PATHCONV=1` is a Git-Bash-on-Windows guard; harmless on macOS.)

### 3.7 Provision the ESP32 (WiFi, target, node id)

Tutorial step 2.4 (`docs/tutorials/cognitum-seed-pretraining.md:223-231`):

```bash
python firmware/esp32-csi-node/provision.py \
  --port COM9 \
  --ssid "YourWiFi" \
  --password "YourPassword" \
  --target-ip 192.168.1.20 \
  --target-port 5006 \
  --node-id 1
```

The current script warns against `--password` and offers a file instead (`firmware/esp32-csi-node/README.md:170-179`):

```bash
# Keep the WiFi password in an owner-only file, not on the command line.
printf '%s\n' 'YourPass' > ~/.wifi-pass && chmod 600 ~/.wifi-pass
python firmware/esp32-csi-node/provision.py --port COM7 \
  --ssid "YourSSID" --password-file ~/.wifi-pass --target-ip 192.168.1.20
```

**[macOS adaptation]** combined for the Seed bridge (replace the IP with the Mac's WiFi address from 3.1):

```bash
cd /Users/sanjib/codes/cognitum/docs/raw/github/RuView
printf '%s\n' 'YourWiFiPassword' > ~/.wifi-pass && chmod 600 ~/.wifi-pass
uv run --with 'esptool>=5.0' --with esp-idf-nvs-partition-gen \
  python firmware/esp32-csi-node/provision.py \
  --port /dev/cu.usbmodemXXXX \
  --ssid "YourWiFi" \
  --password-file ~/.wifi-pass \
  --target-ip 192.168.1.20 \
  --target-port 5006 \
  --node-id 1
```

Do **not** pass `--seed-url` / `--seed-token` (section 1.8).

Expected output. Tutorial (`:240-243`):

```
Writing NVS partition (24576 bytes) at offset 0x9000...
Provisioning complete. Reset the device to apply.
```

The script actually prints different text (`firmware/esp32-csi-node/provision.py:563-565`, `:854`): `Board MAC: …`,
`Building NVS configuration:` and the values, `Flashing NVS partition (24576 bytes) to <port> (chip=<chip>)...`,
`NVS provisioning complete!`, `State persisted to <path>`.

How it works: it builds an NVS CSV for namespace `csi_cfg`, generates a 0x6000-byte NVS image and writes it at offset `0x9000` with
esptool (`provision.py:61-65`, `:433-438`, `:548-567`). "No firmware recompilation needed — the `stream_sender` module reads target
IP/port from NVS at boot." (`ADR-069:231`)

#### Every `provision.py` flag (`firmware/esp32-csi-node/provision.py:570-648`)

| Flag | Type / default | Help text from the script | NVS key written |
|---|---|---|---|
| `--port` | required | "Serial port (e.g. COM7, /dev/ttyUSB0)" | none |
| `--chip` | default `auto` | "esptool target: auto (default), esp32s3, esp32c6, ... (must match connected chip)" | none |
| `--baud` | int, default 460800 | "Flash baud rate (default: 460800)" | none |
| `--ssid` | string | "WiFi SSID" | `ssid` |
| `--password` | string | "WiFi password. Visible in ps and shell history; prefer --password-file." | `password` |
| `--password-file PATH` | mutually exclusive with `--password` | "Read the WiFi password from PATH (one trailing newline is dropped). The file must not be readable by group or others." | `password` |
| `--allow-insecure-password-file` | switch | "Accept a --password-file that group or others can read, with a warning (e.g. a read-only 0444 secrets mount)." | none |
| `--target-ip` | string | "Aggregator host IP (e.g. 192.168.1.20)" | `target_ip` |
| `--target-port` | int | "Aggregator UDP port (default: 5005)" | `target_port` (u16) |
| `--node-id` | int | "Node ID 0-255 (default: 1)" | `node_id` (u8) |
| `--tdm-slot` | int | "TDM slot index for this node (0-based)" | `tdm_slot` (u8) |
| `--tdm-total` | int | "Total number of TDM nodes in mesh" | `tdm_nodes` (u8) |
| `--edge-tier` | 0, 1 or 2 | "Edge processing tier: 0=off, 1=stats, 2=vitals" | `edge_tier` (u8) |
| `--pres-thresh` | int | "Presence detection threshold (default: 50)" | `pres_thresh` (u16) |
| `--fall-thresh` | int | "Fall detection threshold in milli-units (value/1000 = rad/s²). Default: 15000 → 15.0 rad/s². Raise to reduce false positives in high-traffic areas." | `fall_thresh` (u16) |
| `--vital-win` | int | "Phase history window in frames (default: 300)" | `vital_win` (u16) |
| `--vital-int` | int | "Vitals packet interval in ms (default: 1000)" | `vital_int` (u16) |
| `--subk-count` | int | "Top-K subcarrier count (default: 32)" | `subk_count` (u8) |
| `--channel` | int | "CSI channel (1-14 for 2.4GHz, 36-177 for 5GHz). Overrides auto-detection from connected AP." | `csi_channel` (u8) |
| `--filter-mac` | `AA:BB:CC:DD:EE:FF` | "MAC address to filter CSI frames (AA:BB:CC:DD:EE:FF)" | `filter_mac` (blob) |
| `--hop-channels` | e.g. `1,6,11` | "Comma-separated channel list for hopping (e.g. '1,6,11')" | `hop_count`, `chan_list`, `dwell_ms` |
| `--hop-dwell` | int, default 200 | "Dwell time per channel in ms (default: 200)" | `dwell_ms` (u32) |
| `--seed-url` | string | "Cognitum Seed base URL (e.g. http://10.1.10.236)" | `seed_url` |
| `--seed-token` | string | "Seed Bearer token (from pairing)" | `seed_token` |
| `--zone` | string | "Zone name for this node (e.g. lobby, hallway)" | `zone_name` |
| `--swarm-hb` | int | "Swarm heartbeat interval in seconds (default 30)" | `swarm_hb` (u16) |
| `--swarm-ingest` | int | "Swarm vector ingest interval in seconds (default 5)" | `swarm_ingest` (u16) |
| `--dry-run` | switch | "Generate NVS binary but don't flash" | none |
| `--force-partial` | switch | "[deprecated since #391/#574] Suppress the missing-WiFi-trio error when no prior state file exists. The script now merges with prior state by default, so this flag is rarely needed." | none |
| `--reset` | switch | "Ignore this machine's per-port state file when merging; it is replaced after a successful flash. Use for first-time provisioning of a recycled board where previously-staged keys should NOT be re-applied." | none |
| `--state-dir` | path | "Override the per-user state directory (default: per-OS user config dir)." | none |
| `--mac` | `AA:BB:CC:DD:EE:FF` | "Board MAC (AA:BB:CC:DD:EE:FF) whose state to use. Normally read from the chip with esptool; --state and --dry-run never open the port, so pass it there to pick a board." | none |
| `--state` | switch | "Print the merged state that WOULD be flashed for this port and exit. … The WiFi password and seed token are shown as (set)/(empty)." | none |
| `--show-secrets` | switch | "With --state, print the WiFi password and seed token in clear." | none |

Behaviour worth knowing:

- **Merge, not replace.** The script merges CLI flags with state it saved earlier on this Mac, keyed by the board's MAC
  (`provision.py:17-44`). On macOS the state directory is `~/.config/wifi-densepose/esp32-provision-state` (or under
  `$XDG_CONFIG_HOME`), mode 0700, files 0600, and **it stores the WiFi password and seed token in cleartext**
  (`provision.py:122-143`).
- After merging, `--ssid`, a password and `--target-ip` must all be present or the script errors (`provision.py:735-754`).
- `--tdm-slot` and `--tdm-total` must be given together (`provision.py:762-766`).
- If you give `--ssid` without a password on a terminal, it prompts (`provision.py:716-720`).
- Defaults in the help text disagree with the firmware README's NVS table (README: `fall_thresh` 2000, `vital_win` 256, `subk_count` 8,
  `pres_thresh` auto; `firmware/esp32-csi-node/README.md:491-497`) and with Kconfig (`EDGE_FALL_THRESH` default 15000, `EDGE_TOP_K`
  default 8; `Kconfig.projbuild:95-117`). See contradiction 9.10.
- The user guide documents a `--mesh-key` flag (`docs/user-guide.md:1961-1963`) that this script does not have.
- A second, older script `scripts/provision.py` exists with a different flag set (`--vital-window`, `--vital-interval`, `--wasm-verify`,
  `--no-wasm-verify`, `--wasm-pubkey`; no Seed, channel or state flags). Use `firmware/esp32-csi-node/provision.py`.

**Alternative for firmware 0.8.12 and later:** a "RuView macOS Add Sensor workflow" over USB serial (ADR-363, status "Accepted and
physically qualified … through an unsigned Mac Catalyst development build. Signed distribution remains a release gate.";
`firmware/esp32-csi-node/README.md:22-35`, `docs/adr/ADR-363-native-macos-usb-node-onboarding.md:3-7`). No 0.8.12 firmware release
exists and no signed Mac app is referenced, so this is not a usable path today as far as the repository shows.

### 3.8 Verify the ESP32 is streaming

Tutorial step 2.5, verbatim (`docs/tutorials/cognitum-seed-pretraining.md:254-276`). It is plain Python and works unchanged on macOS;
**[macOS adaptation]** run it as `uv run python -c "…"` or `python3 -c "…"`:

```bash
python -c "
import socket, struct
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(('0.0.0.0', 5006))
sock.settimeout(10)
print('Listening on UDP 5006 for 10 seconds...')
count = 0
try:
    while True:
        data, addr = sock.recvfrom(2048)
        magic = struct.unpack_from('<I', data)[0]
        names = {0xC5110001: 'CSI_RAW', 0xC5110002: 'VITALS', 0xC5110003: 'FEATURES'}
        name = names.get(magic, f'UNKNOWN(0x{magic:08X})')
        count += 1
        if count <= 5:
            print(f'  Packet {count}: {name} from {addr[0]} ({len(data)} bytes)')
except socket.timeout:
    pass
sock.close()
print(f'Received {count} packets total')
"
```

Tutorial's expected output (`:280-288`):

```
Listening on UDP 5006 for 10 seconds...
  Packet 1: VITALS from 192.168.1.105 (32 bytes)
  Packet 2: FEATURES from 192.168.1.105 (48 bytes)
  Packet 3: VITALS from 192.168.1.105 (32 bytes)
  Packet 4: FEATURES from 192.168.1.105 (48 bytes)
  Packet 5: VITALS from 192.168.1.105 (32 bytes)
Received 20 packets total
```

Expect `CSI_RAW` packets too and a much higher total (section 1.6; the ADR's own capture was 196 raw of 211 packets).

Serial monitor (`firmware/esp32-csi-node/README.md:429-441`), with the macOS port substituted **[macOS adaptation]**:

```bash
uv run --with pyserial python -m serial.tools.miniterm /dev/cu.usbmodemXXXX 115200
```

Expected boot lines (README example, older version string):

```
I (396) csi_collector: Early capture node_id=1 (before WiFi init, #232/#390)
I (406) main: ESP32-S3 CSI Node (ADR-018) -- v0.6.5 -- Node ID: 1
I (566) main: WiFi STA initialized, connecting to SSID: wifi-densepose
I (1023) main: Connected to WiFi
I (1025) main: CSI streaming active -> 192.168.1.100:5005 (edge_tier=2, OTA=ready, WASM=ready)
```

Useful later lines: `Adaptive calibration complete: mean=… sigma=… threshold=… (from 1200 frames)` (`edge_processing.c:559-562`) and,
every 200 frames, `Vitals: br=… hr=… motion=… pres=YES|no fall=… persons=…` (`edge_processing.c:1266-1274`). Stop the serial monitor
before flashing or provisioning again ("Stop any serial monitor or RuView process using the port", bundle `FLASHING.md`).

**Leave the room empty for the first ~60 s after the ESP32 boots** so the adaptive threshold learns an empty baseline (section 1.4).

For a second board repeat 3.5–3.8 with `--node-id 2` (tutorial `:292-324`).

### 3.9 Run the bridge

Tutorial "Basic Start" (`docs/tutorials/cognitum-seed-pretraining.md:336-342`):

```bash
python scripts/seed_csi_bridge.py \
  --seed-url https://169.254.42.1:8443 \
  --token "$SEED_TOKEN" \
  --udp-port 5006 \
  --batch-size 10
```

Expected output (`:346-351`):

```
12:00:01 [INFO] Connected to Seed ecaf97dd — 0 vectors, epoch 1, dim 8
12:00:01 [INFO] Listening on UDP port 5006 (batch size: 10, flush interval: 10s)
12:00:11 [INFO] Ingested 10 vectors (epoch=2, witness=a3b7c9d2e4f6...)
12:00:21 [INFO] Ingested 10 vectors (epoch=3, witness=f1e2d3c4b5a6...)
```

**[macOS adaptation]**:

```bash
cd /Users/sanjib/codes/cognitum/docs/raw/github/RuView
uv run python scripts/seed_csi_bridge.py \
  --seed-url https://169.254.42.1:8443 \
  --token "$SEED_TOKEN" \
  --udp-port 5006 \
  --bind-addr 0.0.0.0 \
  --batch-size 10 \
  --allowed-sources "192.168.1.105"
```

Why `--bind-addr 0.0.0.0`: the default `auto` finds the local address by opening a UDP socket towards the hard-coded address
`192.168.1.1` and falls back to `0.0.0.0` on error (`scripts/seed_csi_bridge.py:394-403`). On a Mac with both a WiFi interface and the
Seed's USB link-local interface, binding all interfaces removes the guesswork. The tutorial never mentions `--bind-addr`.

#### Every bridge flag (`scripts/seed_csi_bridge.py:589-666`)

| Flag | Default | Help text from the script |
|---|---|---|
| `--seed-url` | `https://169.254.42.1:8443` | "Cognitum Seed HTTPS URL (default: https://169.254.42.1:8443)" |
| `--token` | `$SEED_TOKEN` | "Bearer token from Seed pairing (or set SEED_TOKEN env var)". Required: "--token is required (or set SEED_TOKEN environment variable)". |
| `--udp-port` | `5006` | "UDP port to listen on (default: 5006)" |
| `--bind-addr` | `auto` | "Bind address for UDP listener (default: auto-detect WiFi IP; use 0.0.0.0 for all interfaces)" |
| `--batch-size` | `10` | "Vectors per ingest batch (default: 10)" |
| `--flush-interval` | `10` (float) | "Max seconds between flushes (default: 10)" |
| `-v`, `--verbose` | off | "Log every received packet" (sets log level to DEBUG) |
| `--validate` | off | "After each batch, query kNN and compare with PIR sensor" |
| `--stats` | off | "Print Seed stats (vectors, boundary, coherence, graph) and exit" |
| `--compact` | off | "Trigger store compaction and exit" |
| `--allowed-sources` | none | "Comma-separated list of allowed source IPs for UDP packets (e.g. '192.168.1.105,192.168.1.106'). Packets from other IPs are dropped." |

Mode precedence: `--stats`, else `--compact`, else the bridge loop (`scripts/seed_csi_bridge.py:661-666`). The tutorial's flag table
(`docs/tutorials/cognitum-seed-pretraining.md:355-366`) omits `--bind-addr`.

Runtime behaviour (`scripts/seed_csi_bridge.py:367-517`):

- On start it calls `GET /api/v1/status`; on failure it logs "Cannot connect to Seed at …" and exits with code 1.
- TLS verification is disabled (`ssl.CERT_NONE`, `:216-219`) because of the self-signed certificate.
- Every 30 s it logs `Stats: received=%d ingested=%d batches=%d errors=%d`.
- On Ctrl-C it flushes the remaining batch, prints final stats, then calls `POST /api/v1/witness/verify` and logs
  `Witness chain: VALID|INVALID (length=N)`.

**Validation mode** (`--validate`), tutorial (`:373-388`):

```bash
python scripts/seed_csi_bridge.py \
  --seed-url https://169.254.42.1:8443 \
  --token "$SEED_TOKEN" \
  --udp-port 5006 \
  --batch-size 10 \
  --validate
```

```
12:00:11 [INFO] Ingested 10 vectors (epoch=2, witness=a3b7c9d2...)
12:00:11 [INFO] Validation: kNN distance=0.000000 (exact match)
12:00:11 [INFO] PIR=LOW CSI_presence=0.14 (absent) -- agreement 100.0% (1/1)
```

What `--validate` really checks (`scripts/seed_csi_bridge.py:323-364`): (a) it queries the Seed with the **vector it just ingested**
and counts an "exact match" if the nearest distance is ≤ 0.01. That proves storage and retrieval, not sensing accuracy. (b) It reads
`GET /api/v1/sensor/gpio/read?pin=6`, treats `value` as the PIR state, and compares it with `features[0] > 0.3`. If that endpoint
returns 404 the PIR line is silently skipped, and the ADR records that it did return 404 (`ADR-069:304`). So the tutorial's
"PIR=LOW … agreement 100.0%" line should not be expected. The "100% kNN validation" numbers quoted in the changelog and issue #351 are
this self-match test.

### 3.10 Collect labelled scenarios (tutorial protocol)

"Collect 6 scenarios, 5 minutes each, for a total of 30 minutes of data." (`docs/tutorials/cognitum-seed-pretraining.md:407-489`).
The shell snippets are only timers; they do not label anything in the Seed:

```bash
echo "=== SCENARIO 1: EMPTY ROOM ==="
echo "Leave the room now. Data collection starts in 10 seconds."
sleep 10
echo "Recording for 5 minutes... ($(date))"
sleep 300
echo "Done. You may re-enter the room."
```

```bash
echo "=== SCENARIO 2: 1 PERSON STATIONARY ==="
echo "Sit at a desk or chair. Stay still. Breathe normally."
sleep 300
echo "Done."
```

```bash
echo "=== SCENARIO 3: 1 PERSON WALKING ==="
echo "Walk around the room at a normal pace."
sleep 300
echo "Done."
```

```bash
echo "=== SCENARIO 4: 1 PERSON VARIED ==="
echo "Move around: stand, sit, wave arms, turn in place."
sleep 300
echo "Done."
```

```bash
echo "=== SCENARIO 5: TWO PEOPLE ==="
echo "Two people in the room, both moving around."
sleep 300
echo "Done."
```

```bash
echo "=== SCENARIO 6: TRANSITIONS ==="
echo "Enter and exit the room repeatedly."
sleep 300
echo "Done."
```

Expected volume (`:495-501`):

```
| Metric | Expected |
|--------|----------|
| Total time | 30 minutes |
| Vectors per node | ~1,800 |
| Total vectors (2 nodes) | ~3,600 |
| RVF store size | ~150 KB |
| Witness chain entries | ~360+ |
```

For a research record, write down the wall-clock start and end of each scenario yourself: the bridge sends no timestamp or label to
the Seed (section 1.6).

### 3.11 Read stats, query, boundary, witness, export, compact

Stats (`docs/tutorials/cognitum-seed-pretraining.md:512-543`):

```bash
python scripts/seed_csi_bridge.py --token "$SEED_TOKEN" --stats
```

```
=== Seed Status ===
  Device ID:      ecaf97dd-fc90-4b0e-b0e7-e9f896b9fbb6
  Total vectors:  3612
  Epoch:          362
  Dimension:      8
  Uptime:         3845s

=== Witness Chain ===
  Valid:          True
  Chain length:   1747
  Head:           a3b7c9d2e4f6g8h1i2j3k4l5m6n7...

=== Boundary Analysis ===
  Fragility score: 0.42
  Boundary count:  6

=== Coherence Profile ===
  phase_count: 6
  current_phase: 5
  coherence: 0.87

=== kNN Graph Stats ===
  nodes: 3612
  edges: 18060
  avg_degree: 5.0
```

(The example "Head" contains the letters g–n, which are not hexadecimal: it is an illustration, not captured output.)

kNN query for "someone present" (`:558-562`) and expected reply (`:566-576`):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/query \
  -H "Authorization: Bearer $SEED_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"vector": [0.8, 0.5, 0.5, 0.6, 0.5, 0.25, 0.0, 0.6], "k": 5}'
```

```json
{
  "results": [
    {"id": 2847193655, "distance": 0.023},
    {"id": 1038476291, "distance": 0.031},
    {"id": 3719284651, "distance": 0.045},
    {"id": 928374651, "distance": 0.052},
    {"id": 1847293746, "distance": 0.068}
  ]
}
```

"One person sitting quietly" and "empty room" (`:675-688`):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/query \
  -H "Authorization: Bearer $SEED_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"vector": [0.8, 0.1, 0.6, 0.6, 0.5, 0.25, 0.0, 0.5], "k": 10}'
```

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/query \
  -H "Authorization: Bearer $SEED_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"vector": [0.05, 0.02, 0.0, 0.0, 0.3, 0.0, 0.0, 0.5], "k": 10}'
```

The results contain only `id` and `distance`. They do not say when a vector was recorded or from which node, and the IDs are hashes,
so a kNN answer cannot by itself tell you "the room is occupied now". The repository does not show a query that returns the latest
vector.

Boundary (`:695-704`):

```bash
curl -sk https://169.254.42.1:8443/api/v1/boundary
```

```json
{
  "fragility_score": 0.42,
  "boundary_count": 6
}
```

Witness chain (`:586-599`):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/witness/verify \
  -H "Authorization: Bearer $SEED_TOKEN"
```

```json
{
  "valid": true,
  "chain_length": 1747,
  "head": "a3b7c9d2e4f6..."
}
```

"If `valid` is `false`, the witness chain has been broken. This means data was modified outside the normal ingest path. Discard the
dataset and re-collect." (`:601-603`)

Export (`:714-722`):

```bash
curl -sk https://169.254.42.1:8443/api/v1/store/export \
  -H "Authorization: Bearer $SEED_TOKEN" \
  -o pretrain-vectors.rvf
```

"The exported `.rvf` file contains the raw vector data and can be loaded by the Rust training pipeline (`wifi-densepose-train` crate)
or converted to NumPy arrays for Python-based training." The repository gives no converter script and no `.rvf` layout for the Seed
export (gap G9). Note the ADR calls this endpoint `POST /api/v1/store/export` (`ADR-069:252`); the tutorial uses GET.

Compaction (`:729-740`):

```bash
python scripts/seed_csi_bridge.py --token "$SEED_TOKEN" --compact
```

```
Triggering store compaction...
Compaction result: {
  "vectors_before": 3612,
  "vectors_after": 3200,
  "bytes_freed": 16544
}
```

The user guide describes compaction as "reclaim disk space from deleted vectors" (`docs/user-guide.md:578`) while the ADR describes
it as "retaining only the last 24 hours of vectors" (`ADR-069:252`). What compaction actually removes is not specified.

Token check (`:799-800`):

```bash
curl -sk -H "Authorization: Bearer $SEED_TOKEN" \
  https://169.254.42.1:8443/api/v1/store/graph/stats
```

### 3.12 Reading a live presence value on the Mac (what the documents offer)

The repository documents three places a live presence value exists. None of them is the Seed.

1. **The vitals packet from the ESP32**, flags bit 0 = presence, plus `presence_score` at offset 20 (layout in section 1.3). The
   listener in 3.8 shows how to receive the packets; decoding uses `VITALS_PKT_FMT = "<IBBHIbBxxffII"` (section 1.6).
2. **The feature packet**, dim 0, with the bridge's own rule of thumb `csi_present = csi_presence > 0.3  # threshold for "someone
   present"` (`scripts/seed_csi_bridge.py:343-344`). That 0.3 is a constant in the validation code, not a calibrated value.
3. **The RuView sensing server** (a separate Rust program on the Mac, which wants the ESP32 pointed at UDP 5005, not 5006): its update
   message has `classification: { motion_level, presence, confidence }` and `estimated_persons`
   (`v2/crates/wifi-densepose-sensing-server/src/types.rs:119-180`), served at `GET /api/v1/sensing/latest` and WebSocket
   `/ws/sensing` (`docs/user-guide.md:609-617`, `:770-776`). Start command: `./target/release/sensing-server --source esp32
   --udp-port 5005 --http-port 3000 --ws-port 3001` (`docs/user-guide.md:367-369`).

Because the ESP32 has a single UDP target, feeding both the Seed bridge (5006) and the sensing server (5005) from one node at the same
time is not supported by the firmware as provisioned; the repository has relay scripts (`scripts/csi-udp-relay.py`,
`scripts/udp-relay.py`) but they forward to one port, they do not duplicate. See gap G8.

Sources for section 3: files cited inline; release assets and notes for `v0.5.4-esp32`, `v0.8.8-esp32`, `v0.8.13-esp32`; issues #34, #351.

---

## 4. Every Seed API call the RuView code makes

Base URL in the bridge: `https://169.254.42.1:8443` (default of `--seed-url`). TLS certificate verification is turned off by every
RuView client. "All write operations require the pairing token. Token stored as SHA-256 hash on device." (`ADR-069:347`)

### 4.1 Calls made by `scripts/seed_csi_bridge.py` (the presence bridge)

Common request construction (`scripts/seed_csi_bridge.py:221-243`): header `Content-Type: application/json` on every request;
header `Authorization: Bearer <token>` unless the call passes `auth=False`; non-2xx raises; the response must be JSON.

| # | Method and path | Auth header sent | Timeout | Request body | Response fields the code reads | Code |
|---|---|---|---|---|---|---|
| 1 | `GET /api/v1/status` | no | 5 s | none | `device_id`, `total_vectors`, `epoch`, `dimension`, `uptime_secs` | `:257-259`, `:373-380`, `:527-532` |
| 2 | `POST /api/v1/store/ingest` | yes | 10 s | `{"vectors": [[id, [f0..f7]], ...]}` | `count`, `new_epoch`, `witness_head` | `:245-247`, `:297-307` |
| 3 | `POST /api/v1/store/query` | yes | 10 s | `{"vector": [f0..f7], "k": k}` | `results[]`, each with `distance` | `:249-251`, `:327-338` |
| 4 | `POST /api/v1/store/compact` | yes | 10 s | none (no body) | whole JSON printed | `:253-255`, `:577-586` |
| 5 | `GET /api/v1/boundary` | no | 5 s | none | `fragility_score`, `boundary_count`, any other keys printed | `:261-263`, `:549-554` |
| 6 | `GET /api/v1/coherence/profile` | no | 5 s | none | all keys printed | `:265-267`, `:560-563` |
| 7 | `GET /api/v1/store/graph/stats` | no | 5 s | none | all keys printed | `:269-271`, `:569-572` |
| 8 | `GET /api/v1/sensor/gpio/read?pin=6` | no | 5 s | none | `value` (truthy = PIR HIGH); 404 → treated as "not available" | `:273-283`, `:346-348` |
| 9 | `POST /api/v1/witness/verify` | yes | 10 s | none (no body) | `valid`, `chain_length`, `head` | `:285-287`, `:510-515`, `:539-542` |

Exact code for the ingest and query bodies:

```python
    def ingest(self, vectors: list[tuple[int, list[float]]]) -> dict:
        """Ingest vectors into the RVF store."""
        return self._request("POST", "/api/v1/store/ingest", {"vectors": vectors})

    def query(self, vector: list[float], k: int = 5) -> dict:
        """Query kNN for a vector."""
        return self._request("POST", "/api/v1/store/query", {"vector": vector, "k": k})
```

A serialized ingest body therefore looks like `{"vectors": [[2847193655, [0.99, 0.47, 0.67, 0.63, 0.5, 0.25, 0.0, 0.57]], ...]}`
(IDs are unsigned 32-bit hashes). The ADR's curl example adds a `metadata` object that the bridge does not send (`ADR-069:173-186`):

```bash
# Ingest a feature vector with metadata
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/ingest \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "vectors": [[0, [0.85, 0.3, 0.52, 0.65, 0.4, 0.78, 0.1, -0.45]]],
    "metadata": {
      "node_id": 1,
      "type": "csi_feature",
      "timestamp": 1775166970
    }
  }'
```

Note that the bridge sends `GET` requests for status, boundary, coherence, graph stats and the PIR read **without** the bearer token,
while the tutorial's curl example for `graph/stats` does send it. Whether the Seed requires a token for those reads over USB is for the
device probe to confirm.

Expected responses documented for these calls: status (section 3.2), ingest log line `Ingested 10 vectors (epoch=2, witness=…)`
(section 3.9), query, boundary, witness verify, compaction (section 3.11). No sample JSON is given for `coherence/profile` or
`store/graph/stats` beyond the key names in the `--stats` example (`phase_count`, `current_phase`, `coherence`; `nodes`, `edges`,
`avg_degree`).

### 4.2 Calls documented as curl commands (tutorial, user guide, release notes)

| Method and path | Headers | Body | Expected response | Source |
|---|---|---|---|---|
| `GET /api/v1/status` | none | none | `device_id`, `total_vectors`, `epoch`, `dimension`, `uptime_secs` | tutorial `:130-143` |
| `POST /api/v1/pair/window` | none | none | not shown; comment says "opens a 30-second window, USB-only for security" | `docs/user-guide.md:558-559` |
| `POST /api/v1/pair` | `Content-Type: application/json` | `{"client_name": "wifi-densepose-tutorial"}` | `token`, `expires` (null), `permissions` (`["read","write","admin"]`) | tutorial `:158-170` |
| `POST /api/v1/store/query` | bearer + JSON | `{"vector": [...8 floats...], "k": 5}` | `results[]` of `{id, distance}` | tutorial `:558-576` |
| `POST /api/v1/witness/verify` | bearer | none | `valid`, `chain_length`, `head` | tutorial `:587-598` |
| `GET /api/v1/boundary` | none | none | `fragility_score`, `boundary_count` | tutorial `:695-704` |
| `GET /api/v1/store/export` | bearer | none | binary `.rvf` file | tutorial `:715-717` |
| `GET /api/v1/store/graph/stats` | bearer | none | not shown | tutorial `:799-800` |
| Browser: `https://169.254.42.1:8443/guide` and `/` | none | none | Seed setup guide; API explorer | tutorial `:148-149`; #351 |

### 4.3 Calls made by the firmware's swarm bridge (`swarm_bridge.c`, ADR-066)

One endpoint only: `POST {seed_url}/api/v1/store/ingest`, headers `Content-Type: application/json` and, if a token is provisioned,
`Authorization: Bearer <seed_token>`; HTTP timeout 3000 ms; one retry (`firmware/esp32-csi-node/main/swarm_bridge.c:38-44`, `:157-188`,
`:215-240`). Bodies (`:255-262`, `:300-306`, `:319-325`):

```c
    /* Seed ingest format: {"vectors":[[u64_id, [f32; dim]]]} */
        /* ID scheme: node_id * 1000000 + type_code (0=reg, 1=hb, 2=happiness) */
        uint32_t reg_id = (uint32_t)s_node_id * 1000000U;
            "{\"vectors\":[[%lu,[0,0,0,0,0,0,0,0]]]}",
```

```c
            /* Heartbeat ID: node_id * 1000000 + 100000 + ts_sec */
            uint32_t hb_id = (uint32_t)s_node_id * 1000000U + 100000U + (uptime_s % 100000U);
                "{\"vectors\":[[%lu,[%.4f,%.4f,%.4f,%.4f,%.4f,%.4f,%.4f,%.4f]]]}",
```

```c
                /* Happiness ID: node_id * 1000000 + 200000 + ts_sec */
                uint32_t h_id = (uint32_t)s_node_id * 1000000U + 200000U + (ts / 1000U % 100000U);
```

Registration is an all-zero vector once at boot; a heartbeat every `swarm_hb` s (default 30) carrying the happiness vector; a happiness
vector every `swarm_ingest` s (default 5) only when the presence flag is set. No response body is parsed; only the HTTP status is
checked. Blocked over HTTPS by #1001 (section 1.8).

### 4.4 Calls made by other RuView scripts (not part of the presence bridge)

| Script | Method and path | Body / notes | Code |
|---|---|---|---|
| `examples/happiness-vector/seed_query.py` | `GET /api/v1/status` | reads `device_id`, `total_vectors`, `dimension`, `epoch`, `file_size_bytes`, `uptime_secs`, `witness_chain_length` | `:47-59` |
| same | `GET /api/v1/sensor/drift/status` | reads `drifting`, `current_drift_score`, `detectors_active`, `detections_total` | `:61-67` |
| same | `POST /api/v1/store/search` | `{"vector": [...], "k": k}`; reads `neighbors` or `results`, each `id`, `distance`/`dist`, `vector`/`values` | `:87-106` |
| same | `GET /api/v1/custody/epoch` | reads `epoch`, `witness_head` | `:113-117` |
| same | `GET /api/v1/cognitive/status` | reads `chain_valid.{valid, chain_length, first_epoch, last_epoch}` | `:119-124` |
| `examples/ruview_live.py` | `POST /api/v1/store/ingest` | `{"vector": [...], "metadata": {...}}` (singular `vector`), **no auth header**, errors silently ignored | `:332-348` |
| same | `GET /api/v1/sensor/drift/status` | no auth | `:350-364` |
| `scripts/train-camera-free.js` | `GET /api/v1/sensor/list` | probe for reachability | `:228-242` |
| same | `GET /api/v1/sensor/embedding/latest` | "latest 45-dim sensor embedding" | `:234-237` |
| same | `GET /api/v1/boundary`, `GET /api/v1/coherence/profile`, `GET /api/v1/sensor/drift/status`, `GET /api/v1/cognitive/snapshot` | bearer if token set | `:244-267` |
| same | `POST /api/v1/store/query` | `{ embedding, k }` (key `embedding`, not `vector`) | `:259-262` |
| same | `POST /api/v1/boundary/recompute` | `{}` | `:269-272` |
| same | `GET /api/v1/sensor/stream` | Server-Sent Events, lines starting `data: `; code reads `pir`, `temp`, `reed` fields from events | `:278-300`, `:919`, `:939`, `:1058` |
| `scripts/csi-spectrogram.js` | `POST /v1/vectors/upsert` | `{store: 'csi-spectrograms', vectors: [{id, values, metadata}]}`, 128-dim; a path used nowhere else | `:372-400` |
| HOMECORE UI | `POST /api/v1/store/compact`, `POST /api/v1/witness/verify` | UI buttons; `seed-detail.js:82` only logs the call | `docs/adr/ADR-131-homecore-ui-operational-dashboard.md:122-123` |

Seed endpoints that appear only in ADR text (no RuView code calls them): `/api/v1/custody/attestation`, MCP tool `seed.memory.query`
(`ADR-069:128-133`, `:212-215`); `/api/v1/peers`, `/api/v1/delta/pull`, `/api/v1/delta/push`, `/api/v1/sensor/reflex/rules`,
`/api/v1/sensor/actuators`, `/api/v1/cognitive/tick` (`ADR-066:13-19`); `/api/v1/drift/check`, `/api/v1/drift/configure`,
`/api/v1/witness/append`, `/api/v1/sensors/bme280`, `/api/v1/sensors/pir` (`ADR-065:206-213`, status Proposed);
`/api/v1/ask` (issue #835, a community demo on `cognitum-agent` v0.22.7).

**The RuView clients do not agree with each other on the ingest and query request shapes** (five different shapes for ingest); see
contradiction 9.9.

Sources for section 4: `scripts/seed_csi_bridge.py`; `firmware/esp32-csi-node/main/swarm_bridge.c`; `examples/happiness-vector/seed_query.py`;
`examples/ruview_live.py`; `scripts/train-camera-free.js`; `scripts/csi-spectrogram.js`; ADR-065, ADR-066, ADR-069, ADR-131; tutorial; user guide.

---

## 5. Capability claims, with the project's numbers and caveats

The repository's own rule: "Never present WiFi sensing as camera-grade. Accuracy/performance statements must be tagged `MEASURED`
(with a reproducer), `CLAIMED`, or `SYNTHETIC`." (`CLAUDE.md`, "Non-negotiable rules"). The Status column below is my summary of what the
documents say, using their words where possible.

### 5.1 Presence

| Statement | Number | Source |
|---|---|---|
| Method on the ESP32 | "Phase variance + adaptive threshold (60 s ambient learning)"; "Fast local indicator; strong RF interference can cause false positives" | `firmware/esp32-csi-node/README.md:18` |
| Nature | "Heuristic, not a learned classifier"; "It does **not** run a trained neural model." | `firmware/esp32-csi-node/README.md:260`, `:267` |
| Failure mode | "will false-positive under strong RF interference from non-human sources (fans near the antenna, microwave duty cycles, neighbouring AP power swings) without re-running the 60-second ambient calibration" | `firmware/esp32-csi-node/README.md:280-284` |
| Latency | "< 1 ms, ~30 s ambient calibration" | `README.md:120` |
| Range | "Presence detection range: Reliable at 3 m through walls" (table headed "Measured on hardware") | `docs/readme-details.md:866` |
| Trained presence head | "v2 encoder = 82.3% held-out temporal-triplet acc". Temporal-triplet accuracy is an embedding-quality metric, not a presence detection accuracy. | `README.md:100`, `:120` |
| Retracted | "the older "100% presence" figure was measured on a single-class recording and has been retracted"; changelog: "one sleeping person, 6,062/6,063 frames "present"" | `README.md:100`; `CHANGELOG.md:618` |
| Stale copy still in the docs | "`presence-head.json` \| 2.6 KB \| 100% accurate presence detection head" | `docs/readme-details.md:113` |
| Seed-side validation | "100% kNN validation" is a storage self-match (section 3.9). PIR comparison was not achieved: "PIR GPIO read returned 404 … Ground-truth validation against PIR is deferred to Phase 3"; Phase 3 "BLOCKED". | `ADR-069:304`, `:326-334` |
| Field reports | #996 (closed): presence flag flickered with a stationary person at ~50 cm, score 2.6–26.7; fixed by hysteresis in PR #1060. #1759 (open): a completed calibration "emits no `calibrated_presence_evidence` on any endpoint". | #996, #1759 |
| Pets | "the code has no way to distinguish a pet (or any small/animal-scale motion) from a person" (sensing-server calibration path) | `docs/calibration-guide.md:153-157` |

**Status: working as an uncalibrated heuristic on real hardware. No measured presence accuracy (true/false positive rate against
ground truth) is published anywhere in the repository.**

### 5.2 Motion

"Motion-band power + phase acceleration", "Real-time" (`README.md:123`). On the ESP32 it is the phase variance of the last ≤ 20
samples (section 1.4), the same number as the presence score. Vitals flag bit 2 "motion" is set when `s_motion_energy > 0.01`
(`edge_processing.c:916`). **Status: working signal, no accuracy figure.**

### 5.3 Breathing rate

| Statement | Source |
|---|---|
| "Bandpass 0.1–0.5 Hz on wrapped phase, circular variance, zero-crossing BPM", "6–30 BPM, real-time" | `README.md:118` |
| "Experimental 6-30 BPM output; calibrate against a reference before use" | `firmware/esp32-csi-node/README.md:16` |
| "Subject within ~3-5 meters of an access point (up to ~8 m with multistatic mesh)"; "Relatively stationary subject (large movements mask vital sign oscillations)" | `docs/user-guide.md:1328-1331` |
| Observed in the Seed validation: "19.8 -- 33.5 BPM … Plausible but slightly high" (no reference device) | `ADR-069:288` |
| Server smoothing: outlier rejection, 21-frame trimmed mean, EMA α=0.02; "vital signs take ~5 seconds to stabilize" | `docs/user-guide.md:1333`, `:2827` |
| Multi-node jitter: "BR CV 23.3% → 12.6%" after a fix | `docs/TROUBLESHOOTING.md:42-50` |
| Method description differs: user guide says "Bandpass filter + FFT peak", README and firmware say zero-crossing | `docs/user-guide.md:1323-1326` |

**Status: experimental. No accuracy against a reference is published.**

### 5.4 Heart rate

| Statement | Source |
|---|---|
| "Bandpass 0.8–2.0 Hz, zero-crossing BPM", "40–120 BPM, real-time" | `README.md:119` |
| "Experimental 40-120 BPM output; not a medical measurement" | `firmware/esp32-csi-node/README.md:17` |
| Firmware accepts 40–180 BPM and uses autocorrelation with breathing-harmonic rejection | `edge_processing.c:1164-1171` |
| Observed: "75.3 -- 99.1 BPM … Plausible range" (no reference device) | `ADR-069:289` |
| "Firmware 0.8.8 does not prove medical-grade vital signs, accurate person counting, identity, dense pose, through-wall video, or room separation." | v0.8.8-esp32 release notes |
| "These are pre-screening tools, not medical devices." | `docs/user-guide.md:2396` |

**Status: experimental. No accuracy against a reference is published.** With a 60 GHz radar attached the firmware weights radar
80 % / CSI 20 % because "mmWave is more accurate" (`edge_processing.c:957-962`).

### 5.5 Person count

| Statement | Source |
|---|---|
| On the ESP32: "This is a **slot-capacity heuristic**, not a learned counter — the reported count tracks subcarrier diversity, not actual occupancy." | `firmware/esp32-csi-node/README.md:262` |
| Seed validation: "n_persons \| 4 \| 1 \| **Miscalibrated**"; "the raw edge count is unreliable" | `ADR-069:292`, `:298` |
| #997/#998 (closed): one person, "`persons=4` on every frame over a 14 s capture" on v0.7.1; gates added, with the caveat "true count accuracy vs ground truth remains data-gated" | #998; `edge_processing.h:112-131` |
| 0.8.8: empty → zero, "This is a consistency fix, not proof that the heuristic can count multiple people accurately." | v0.8.8-esp32 release notes |
| Sensing server: "`estimated_persons` = 6-8 for 5 bodies (3 humans + 2 dogs). Overcounts because the sum/3 dedup factor is a guess." | `docs/TROUBLESHOOTING.md:38` |
| "Person counting \| **24/24 correct** (MinCut)" for the host script `mincut-person-counter.js` | `docs/readme-details.md:271`; `CHANGELOG.md:634` |
| Learned counter `cog-person-count` ships "`training_class1_accuracy = 0.343`" | `docs/adr/ADR-159-cognitum-appliance-beyond-sota.md:30-32` |
| FAQ: "Each access point can distinguish ~3-5 people with 56 subcarriers." | `docs/user-guide.md:2907-2908` |
| "Multi-person counting is hard." | `docs/proof-of-capabilities.md:195-197` |

One more detail from the code: in the feature packet, dim 5 uses the raw active-slot count and is not passed through the
`edge_evidence_person_count()` presence gate that the vitals packet uses (`edge_processing.c:1039-1045` versus `:930`). Slots are reset
when presence is false (`:1245-1249`), so the two should agree in practice; this is code reading only.

**Status: unreliable on the ESP32. Do not use dim 5 as a head count.**

### 5.6 Fall detection

"Phase-acceleration threshold + 3-frame debounce + 5 s cooldown", "< 200 ms" (`README.md:124`); "Configurable sensitivity"
(`firmware/esp32-csi-node/README.md:19`). "Always use **v0.4.3.1 or later**. Earlier versions have false fall detection alerts"
(`docs/user-guide.md:1928`). The Seed validation only showed no false alarm: "Fall detected \| No … Correct (no falls occurred)"
(`ADR-069:291`). QEMU tests use a synthetic "Fall event" scenario (`firmware/esp32-csi-node/README.md:749`). An earlier
"96.5% fall sensitivity" headline is listed among claims that "had no trained weights or evaluation behind them" and "are gone"
(`docs/proof-of-capabilities.md:21-23`, `:47`). **Status: threshold heuristic; no measured sensitivity or specificity.**

### 5.7 Pose (17 keypoints)

| Statement | Source |
|---|---|
| Live on-device model: "PCK@20 = 3.0% / PCK@50 = 18.5% on a 217-sample holdout — below the ADR-079 target of ≥ 35%"; its runtime path "is still a centred-skeleton **stub returning `confidence=0`**" | `README.md:298` |
| "No measured claim currently shows a 3-node ESP32 mesh reliably tracking 17 keypoints." "the viewer's live skeleton is a heuristic placeholder" | `docs/user-guide.md:2896-2901` |
| ESP32 firmware "does **not** run pose estimation"; without a model the server "drives the on-screen skeleton from signal-based heuristics" | `firmware/esp32-csi-node/README.md:271-279` |
| Benchmark only: "82.69% torso-PCK@20" on the public MM-Fi dataset, "not a live ESP32 result" | `README.md:256`; `docs/user-guide.md:2896-2897` |
| "Camera-free pose accuracy is limited (PCK@20 ≈ 2.5% with proxy labels)" | `README.md:778` |
| Still in the docs: "Pose keypoints \| 17 COCO keypoints \| Full body pose, no camera required" | `docs/readme-details.md:278` |

**Status: not working live on ESP32. Benchmark result on a public dataset only.**

### 5.8 Through-wall

| Statement | Source |
|---|---|
| "Fresnel-zone geometry + multipath modeling", "Up to ~5 m, signal-dependent" | `README.md:127` |
| "Yes. WiFi signals penetrate non-metallic materials (drywall, wood, concrete up to ~30cm). Metal walls/doors significantly attenuate the signal. With a single AP the effective through-wall range is approximately 5 meters. With a 3-6 node multistatic mesh (ADR-029) … ~8 meters through standard residential walls." | `docs/user-guide.md:2904-2905` |
| "Reliable at 3 m through walls" | `docs/readme-details.md:866` |
| "Each node covers ~10m radius through walls." | `examples/happiness-vector/README.md:59` |
| 0.8.8 "does not prove … through-wall video, or room separation" | v0.8.8-esp32 release notes |

The four range figures (3 m, 5 m, 8 m, 10 m) are not reconciled and no through-wall test protocol or dataset is cited for any of them.
**Status: claimed.**

### 5.9 Rates and latencies quoted

| Quantity | Values found | Sources |
|---|---|---|
| CSI capture rate | "100 Hz" | tutorial `:609-610`; `ADR-069:16` |
| | "~20 Hz" | `firmware/esp32-csi-node/README.md:241`, `:300`; `docs/user-guide.md:365` |
| | "28 Hz raw frames"; "28.5 Hz (channel 5, BW20)"; "28.03 pps" measured on an S3 | v0.5.4 notes; `docs/readme-details.md:863`; v0.8.8 notes |
| | "~100 fps" | `examples/happiness-vector/README.md:145` |
| DSP sample rate | 20 Hz on S3, 8 Hz on C6 (default) | `Kconfig.projbuild:102-106` |
| Feature vector rate | 1 Hz | `ADR-069:167` |
| "UDP latency" | "< 1 ms on local network" | `docs/readme-details.md:865` |
| Seed kNN | "kNN queries in 85ms for 20k vectors" | `ADR-069:39` |
| | "< 1 ms" to "< 10 ms" for 1–20 nodes | `ADR-066:220-225` |
| Seed kNN graph rebuild | every 10 s | `ADR-069:196` |
| Bridge batch latency | up to 10 s (batch of 10 or flush interval 10 s) | `scripts/seed_csi_bridge.py:69-70` |

End to end, a state change reaches the Seed's analysis no faster than the 1 Hz vector rate plus up to 10 s of batching plus the 10 s
graph rebuild. That sum is my arithmetic from the figures above; the repository does not state an end-to-end latency.

### 5.10 What the Seed integration validation actually covered

"Live hardware test performed 2026-04-02" with one ESP32-S3 (8 MB, firmware v0.5.2) and a Seed on firmware v0.8.1 (`ADR-069:256-266`):

- "20 vitals packets … converted to 8-dim feature vectors via the bridge's `parse_vitals_packet()` fallback path, ingested in 4 batches
  of 5 vectors each". "The native `0xC5110003` feature packet path is implemented in firmware but was not exercised in this validation
  run". (`ADR-069:276`)
- "All 20 vectors accepted by Seed. Epochs advanced 88 to 91. Witness chain verified valid (193 entries, SHA-256 chain intact)."
- Later numbers quoted for the same integration: 339 vectors (`CHANGELOG.md:639`); 941 vectors and 1,325 witness entries (#351, PR #350,
  v0.5.4 notes); 1,605 vectors and 2,547 witness entries (#351 comment, 2026-04-03); 1,747 witness entries (`docs/readme-details.md:239`).
  PR #350 states the feature packet was then seen at "1 Hz, 8-dim [0,1], seq monotonic".

None of these runs reports presence accuracy. They report transport, storage and hash-chain integrity.

Sources for section 5: files cited inline; release notes `v0.5.4-esp32`, `v0.8.8-esp32`; issues #351, #996, #997, #998, #1759; PR #350.

---

## 6. Getting presence into a Seed without ESP32 CSI: what the documents mention

### 6.1 The Seed's own sensors (PIR on GPIO 6)

ADR-069 lists sensors as "Seed Sensors (included)" (`docs/adr/ADR-069-cognitum-seed-csi-pipeline.md:363-371`):

```
| Sensor | Interface | Channels | Purpose |
|--------|-----------|----------|---------|
| Reed switch | GPIO 5 | 1 | Door/window state |
| PIR motion | GPIO 6 | 1 | Motion ground truth |
| Vibration | GPIO 13 | 1 | Structural vibration |
| ADS1115 | I2C 0x48 | 4 | Analog inputs (extensible) |
| BME280 | I2C 0x76 | 3 | Temperature, humidity, pressure |
```

and reports for the author's unit: "BME280, PIR, reed switch, ADS1115, vibration sensor all present and healthy" (`ADR-069:280`). The
user guide repeats the pin mapping (`docs/user-guide.md:2142-2151`).

What the repository does **not** establish:

- Whether a retail Seed ships with a PIR sensor physically attached, or whether these are pin assignments for sensors the owner wires
  up. "included" is the only word used. No part number, wiring diagram or connector is given.
- A working endpoint for reading the PIR. `GET /api/v1/sensor/gpio/read?pin=6` "returned 404. The PIR endpoint may require a different
  pin number or endpoint format." (`ADR-069:304`). ADR-065 (status "Proposed") lists `GET /api/v1/sensors/pir`
  (`docs/adr/ADR-065-happiness-scoring-seed-bridge.md:213`). `scripts/train-camera-free.js` reads `pir`, `temp` and `reed` fields from
  events on `GET /api/v1/sensor/stream` and probes `GET /api/v1/sensor/list` (`:228-242`, `:278-300`, `:919`).
- A procedure for using the PIR as the presence source. RuView treats it only as "ground truth" to validate CSI, and that validation
  is blocked.

A related warning from the issue tracker: #937 (closed as off-topic for this repo) reports that on a Cognitum image the
`cognitum-csi-capture` unit ran with `--simulate` and "Seed `GET /api/v1/sensor/stream` returns samples tagged `"sensor":"synthetic"`".
If sensor data is read from that stream, check for that tag.

For the colleague probing the device, the endpoints worth checking are therefore `/api/v1/sensor/list`, `/api/v1/sensor/stream`,
`/api/v1/sensor/gpio/read?pin=6`, `/api/v1/sensors/pir` and the `/guide` page. This is a pointer, not a claim that they work.

### 6.2 mmWave radar (still needs an ESP32)

ADR-063, status "Proposed" (`docs/adr/ADR-063-mmwave-sensor-fusion.md:3`): "Seeed MR60BHA2 (60 GHz, heart rate + breathing + presence)"
~$15 and "HLK-LD2410 (24 GHz, presence + distance)" ~$3, attached by UART to an ESP32, auto-detected at boot
(`firmware/esp32-csi-node/main/mmwave_sensor.h:1-12`; `ADR-063:150-155`). Shipped since firmware v0.5.0 ("mmWave sensor fusion
(MR60BHA2/LD2410 auto-detect), 48-byte fused vitals", `docs/user-guide.md:1922`). When a radar is detected the node sends the fused
packet `0xC5110004` with flag bit 3 = `mmwave_present` (`edge_processing.h:242-269`).

There is no documented path from the radar to the Seed: the Seed bridge does not parse `0xC5110004` (section 1.6), and the 8-dim
feature vector contains no radar field. `scripts/mmwave_fusion_bridge.py` reads two serial ports and prints fused values; it does not
talk to a Seed. Known radar issues fixed along the way: phantom LD2410 detection (v0.8.2, #1135), mmWave false-detect (v0.8.1, #1107).

### 6.3 RSSI-only sensing on the Mac itself ($0, does not reach the Seed)

"**Any WiFi** \| Windows, macOS, or Linux laptop \| $0 \| No \| RSSI-only: coarse presence and motion" (`README.md:206`). macOS path
(`docs/user-guide.md:342-354`):

```bash
# Compile the Swift helper (once)
swiftc -O archive/v1/src/sensing/mac_wifi.swift -o mac_wifi

# Run natively
./target/release/sensing-server --source wifi --http-port 3000 --ws-port 3001 --tick-ms 500
```

"macOS Sonoma 14.4+ redacts real BSSIDs; the adapter generates deterministic synthetic MACs so the multi-BSSID pipeline still works."
ADR-025 status: "Proposed", with a 2026-10-01 amendment: "macOS 27 also redacts SSID without Location Services"
(`docs/adr/ADR-025-macos-corewlan-wifi-sensing.md:5-7`). This needs the Rust sensing server built from source and produces output in
the sensing server, not in the Seed. No documented script forwards it to a Seed. "RSSI-only mode … does not have sufficient resolution
for vital signs" (`docs/user-guide.md:2825`).

### 6.4 Simulated data (no hardware, not real presence)

`docker run … ruvnet/wifi-densepose:latest` "runs with simulated data for evaluation" (`README.md:142-148`, `:194`); a synthetic UDP
generator `scripts/synth-csi-udp.py` exists. These exercise software only.

### 6.5 Other sensing hardware mentioned (none has a documented Seed path)

Intel 5300 / Atheros AR9580 research NICs ("Linux only", `docs/user-guide.md:85`); MediaTek router CSI on OpenWrt ("Experimental",
"uncalibrated heuristics", `docs/user-guide.md:426-434`); Raspberry Pi nexmon CSI via rvCSI (`README.md`, documentation table);
Qualcomm and vendor providers ("Simulator now; hardware adapter gated", `README.md:204-205`); ESP32-C6 research node
(`README.md:202`).

**Summary: the repository documents no working way to get presence into a Seed without an ESP32. The only non-ESP32 candidate is the
Seed's own PIR input, for which the repository gives pin numbers but no working read call and no usage procedure.**

Sources for section 6: ADR-063, ADR-065, ADR-069, ADR-025; `docs/user-guide.md`; `README.md`; `scripts/train-camera-free.js`;
`firmware/esp32-csi-node/main/mmwave_sensor.h`; issue #937.

---

## 7. Troubleshooting and known issues

### 7.1 From the Seed tutorial (`docs/tutorials/cognitum-seed-pretraining.md:759-867`)

| Symptom | Fixes given |
|---|---|
| **ESP32 won't connect to WiFi**: "No packets received, ESP32 serial output shows repeated "WiFi: Connecting..." messages." | 1. Verify SSID and password (re-provision). 2. "Make sure you are on a 2.4 GHz network (ESP32 does not support 5 GHz)". 3. Move closer to the access point. 4. Serial monitor; "Look for lines like `wifi:connected` or `wifi:reason 201` (wrong password)." |
| **Bridge shows 0 packets**: "Bridge starts but never logs "Ingested" messages." | 1. `--target-ip` must match the laptop's IP. 2. `--target-port` must match `--udp-port` (5006). 3. "Check your firewall -- UDP port 5006 must be open for inbound traffic". 4. Run the UDP listener test. 5. If using `--allowed-sources`, list the ESP32 IPs. |
| **Seed returns 401 Unauthorized**: "Bridge logs `HTTP Error 401` on ingest." | 1. `echo $SEED_TOKEN`. 2. Re-pair. 3. Test the token with the `graph/stats` curl. |
| **NaN values in features**: "Bridge logs `Dropping feature packet: features[X]=nan (NaN/inf)`." | "expected during the first few seconds after ESP32 boot while the DSP pipeline initializes"; "If NaN persists beyond 10 seconds, reflash the firmware". |
| **ENOMEM on ESP32 boot**: "`E (xxx) heap: alloc failed` or `ENOMEM` errors." | 1. On a 4 MB board use the 4 MB partition table and `sdkconfig.defaults.4mb`. 2. Provision `--edge-tier 1`. |
| **Seed not reachable at 169.254.42.1**: curl times out. | 1. Use a **data** USB cable. 2. "Wait 60 seconds after plugging in". 3. Check the USB network interface appeared. 4. If the Seed is on WiFi use its WiFi IP: `--seed-url https://192.168.1.109:8443`. |
| **Bridge ingest failures (connection reset)**: "Periodic `Ingest failed` messages, then recovery." | "The bridge retries once automatically (2-second delay). Occasional failures are normal when the Seed is rebuilding its kNN graph." If more than 10 % of batches fail, raise `--batch-size` to 20. |

The ENOMEM fix as printed (`:824-827`), with a macOS port substituted **[macOS adaptation]**. From code reading, only tier 0 skips the DSP task
(`edge_processing.c:1464-1465`), so tier 1 should still send vitals and feature packets; this was not tested:

```bash
python firmware/esp32-csi-node/provision.py \
  --port /dev/cu.usbmodemXXXX --edge-tier 1 \
  --ssid "YourWiFi" --password "YourPassword" \
  --target-ip 192.168.1.20 --node-id 1
```

**[macOS adaptation]** for the firewall item: the tutorial only says the port must be open. On macOS the application firewall (System
Settings, Network, Firewall) may ask whether to allow incoming connections for the Python binary. That is general macOS behaviour, not
from the repository.

### 7.2 From the firmware README (`firmware/esp32-csi-node/README.md:925-936`)

```
| Symptom | Cause | Fix |
|---------|-------|-----|
| No serial output | Wrong baud rate | Use `115200` in your serial monitor |
| WiFi won't connect | Wrong SSID/password | Re-run `provision.py` with correct credentials |
| No UDP frames received | Firewall blocking | Allow inbound UDP on port 5005 (see below) |
| `idf.py` fails on Windows | Git Bash/MSYS2 incompatibility | Use Docker -- this is the only supported build method on Windows |
| CSI callback not firing | Promiscuous mode issue | Verify `esp_wifi_set_promiscuous(true)` in `csi_collector.c` |
| WASM upload rejected | Signature verification | Disable with `wasm_verify=0` via NVS for development, or sign with Ed25519 |
| High frame drop rate | Ring buffer overflow | Reduce `edge_tier` or increase `dwell_ms` |
| Vitals readings unstable | Calibration period | Wait 60 seconds for adaptive threshold to settle |
| OTA update fails | Binary too large | Check binary is < 1 MB; current headroom is ~6% |
| Docker path error on Windows | MSYS path conversion | Prefix command with `MSYS_NO_PATHCONV=1` |
```

Also: ghost presence detections → "re-calibrate by power-cycling in an empty room" (`:283-284`); display-less board with 0 pps → build
with the devkitc overlay (`:122-128`); compact boards overheating (`:213`).

### 7.3 From `docs/TROUBLESHOOTING.md` (items relevant to an ESP32 node)

- **Node associates with WiFi but sends no CSI** (§1): "After USB flash, the node enters a limping state where WiFi associates but the
  UDP CSI sender silently fails." Fix: "Power cycle the node (unplug USB, wait 2s, replug)." "Firmware 0.8.0+ includes a watchdog that
  detects zero CSI frames for 30s and triggers a software reset automatically."
- **Wrong USB-C port** (§8): use the left port on DevKitC boards.
- **Boot loop on `--edge-tier 1` or `2`** (§11): affected build `v0.4.3.1-esp32-3-g66e2fa083-dir`; "Flash the v0.4.3.1-esp32 release or
  later".
- **Person count stuck at 1 / overcount** (§2) and **HR/BR jitter** (§3): sensing-server issues, quoted in section 5.

### 7.4 From the user guide (`docs/user-guide.md:2776-2834`)

- "**ESP32: "CSI not enabled in menuconfig"** — Firmware versions prior to v0.4.1 had `CONFIG_ESP_WIFI_CSI_ENABLED` disabled".
- "**ESP32: No data arriving**": firmware v0.4.1+; same WiFi network; target IP matches the receiving machine; UDP port not blocked;
  "Test with: `nc -lu 5005` (Linux) or similar UDP listener".
- "**Vital signs show 0 BPM**": needs CSI hardware; "vital signs take ~5 seconds to stabilize".
- "**Vital signs jumping around**": keep the subject still; check `signal_quality > 0.4`.
- Docker on macOS: datagrams arrive from the Docker bridge gateway, so an allowlist naming the LAN subnet "drops every frame"
  (`docs/user-guide.md:391-401`). Only relevant if the sensing server is run in Docker.

### 7.5 Known issues from the issue tracker

| Issue | State | What it means for this setup |
|---|---|---|
| #1001 "ESP32 TLS to Seed fails: Device CA Name Constraints use iPAddress subtrees (mbedTLS -0x2562)" | **Open** | Direct ESP32 → Seed HTTPS (`--seed-url`) cannot complete a TLS handshake. Fix belongs in the Seed's PKI ("cognitum-one/seed#197"). The Seed is "TLS 1.3-only". Use the laptop bridge. Unanswered in the thread: whether regenerating the CA invalidates pairing tokens or touches the witness chain. |
| #949 "stack overflow in swarm task during Seed TLS init" (v0.6.5) | Closed, fixed in PR #975 | Same path; the reporter's workaround was the host-side bridge. |
| #574 "mDNS discovery for seed_url + provisioning UX fixes" | **Open** | "A real customer spent 4+ hours on what should have been a "flash and go" ESP32 ↔ Seed integration." Phase 1 (additive `provision.py`) shipped; mDNS discovery and USB pairing not done. It also references "a separate seed-side issue … for the cog fan-out gap that made the data invisible even after Brian got it flowing — `cognitum-one/seed#166`". |
| #391 "provision.py: esptool v5 incompat + NVS partition wipes existing keys when partial update" | Closed | Fixed by the merge-with-saved-state behaviour (section 3.7). The plugin skill text still describes the old full-replace behaviour (`plugins/ruview/skills/ruview-hardware-setup/SKILL.md`, "Gotcha (issue #391)"). |
| #996 presence flag flickers at close range | Closed, PR #1060 | Fixed by hysteresis; needs firmware newer than v0.7.1. |
| #997 / #998 `n_persons` reports 4 with one person | Closed, PR #1060 | Gates added; accuracy still "data-gated". |
| #521 "All ESP32-S3 nodes report motion=0.00 presence=0.00 yield=0pps despite correct setup" | Closed | Cause: WiFi modem sleep starving the CSI callback; fix `esp_wifi_set_ps(WIFI_PS_NONE)` in `csi_collector_init()`. Related later fix RuView#893 for display-less boards. |
| #390 node_id clobbered to 1; LoadProhibited panic loop | Closed | Fixed by defensive copies (v0.6.1+). With an old firmware two nodes could both report node 1. |
| #505 "v0.6.3-esp32 release ships a binary that internally identifies as 0.6.2" | Closed | Version strings in boot logs were unreliable around v0.6.3. |
| #978 WiFi network disruption when a cluster and its ESP32 nodes are powered on | Closed | Many always-on 2.4 GHz nodes plus 50 Hz self-ping degrade the home network. |
| #1759 calibration emits no `calibrated_presence_evidence` | **Open** | Sensing-server calibrated presence output missing; does not affect the ESP32's own flag. |
| #909 "Cognitum Seed Questions" | Closed | Maintainer: the Seed "is **not required** for basic WiFi sensing". The two maintainer replies describe the Seed differently (a "coordination endpoint" versus "the AI inference and orchestration backend"); the second commenter was never given a link to the `cognitum-v0` software (#1303, closed without links). |
| #937, #935 Cognitum `csi-capture --simulate` default; `cognitum-agent 0.22.7` mesh panics | Closed as off-topic | Seed-side software problems are not tracked in this repository. |
| #835 Siri → Seed demo | Closed | Shows a Seed running `cognitum-agent v0.22.7`, "bind: 0.0.0.0:8443", "tls: enabled", reachable as `cognitum-XXXX.local`; unrelated to presence. |

Known issues recorded in ADR-069 itself (`:294-304`): presence score exceeding 1.0 in the vitals fallback (bridge now divides by 15);
`n_persons = 4` with one person; content-addressed ID deduplication (fixed in the bridge); bridge must run on the host; PIR read 404.

Risks listed in ADR-069 (`:375-381`): "Pi Zero thermal throttling at sustained ingest" (Medium), "RVF store exceeds RAM at high vector
count" (Medium, "OOM"; mitigations compaction and daily export), "Bearer token exposure", "ESP32 NVS corruption".

Sources for section 7: files cited inline and the issues listed.

---

## 8. Shortest credible path for this user

1. Buy one (preferably two) full-size ESP32-S3 dev boards with 8 MB flash and USB-C data cables (section 2.7).
2. On the Mac: `uv`, the RuView clone (already at `docs/raw/github/RuView`), the `v0.8.8-esp32` S3 8 MB bundle (section 3.4).
3. Flash with the bundle's four offsets `0x0000 / 0x8000 / 0xf000 / 0x20000` (section 3.6). Not the tutorial's offsets.
4. Provision with the Mac's WiFi IP, `--target-port 5006`, `--node-id 1`, no `--seed-url` (section 3.7).
5. Power the node in an empty room for the first minute; confirm packets with the UDP listener (section 3.8).
6. Pair with the Seed over USB to get `SEED_TOKEN` (section 3.3); run the bridge with `--bind-addr 0.0.0.0` (section 3.9).
7. Check `--stats`, a kNN query, `/api/v1/boundary`, and `/api/v1/witness/verify` (section 3.11).
8. For an actual presence yes/no, read the vitals packet flag or dim 0 on the Mac (section 3.12), and record your own ground truth.

What this yields: a presence heuristic computed on the ESP32, mirrored into the Seed as vectors with a tamper-evident chain. What it
does not yield: a validated presence accuracy figure, a presence boolean from the Seed, or per-vector timestamps in the Seed.

---

## 9. Contradictions between documents

| # | Topic | Version A | Version B | Resolution, if any |
|---|---|---|---|---|
| 9.1 | Flash offsets | Tutorial: `0xd000 ota_data_initial.bin`, `0x10000 esp32-csi-node.bin` (`docs/tutorials/cognitum-seed-pretraining.md:201-206`, `:298-303`) | Everything else: `0xf000`, `0x20000` (v0.5.4 release notes; firmware README `:89-94`, `:132-133`; user guide `:1931-1936`; `README.md:152-154`; bundle `FLASHING.md`) | The v0.5.4 `partition-table.bin` itself places otadata at `0xf000` and `ota_0` at `0x20000`. **B is correct.** |
| 9.2 | Dim 0 divisor | Tutorial: `presence_score / 15.0` (`:617`) | ADR-069 `:143`, user guide `:586`, firmware source at v0.5.4 and v0.8.8: `/ 10.0` | Firmware uses `/10`. `/15` is the bridge's vitals fallback only (`scripts/seed_csi_bridge.py:133`). The ADR also says in one place that dim 0 "clamps without scaling" (`:296`), which the changelog says was fixed (`CHANGELOG.md:648`). |
| 9.3 | Dim 4 | Tutorial table: "Welford variance … Stable: 0.1-0.3, Disturbed: 0.5-0.9" (`:621`) | Tutorial worked example: "**0.50** (dim 4, phase variance) -- Placeholder (future use)" (`:640`) | Both are true for different paths: native feature packet computes it; vitals fallback hard-codes 0.5. |
| 9.4 | Seed price | "~$15" (tutorial `:41`; ADR-069 `:359`; user guide `:543`) | "$131" (`docs/readme-details.md:135`, `:283`, `:928`); "~$20" (`examples/happiness-vector/README.md:56`); total "$140" (`README.md:200`) | Not resolved in the repository. |
| 9.5 | Vectors per second | Tutorial: "~2 per second (1 per node per second)", 3,612 vectors in 30 min for 2 nodes (`:546`, `:495-501`) | Bridge code ingests one vector per feature packet **and** per vitals packet **and** per raw CSI frame (`scripts/seed_csi_bridge.py:184-195`) | Code reading suggests far more than 1 per node per second. Untested. |
| 9.6 | UDP ports | ADR diagram: "Port 5005 (raw CSI …) + Port 5006 (vitals … + features …)"; "ESP32 still sends to port 5005" (`ADR-069:87-88`, `:400`) | Firmware has one target IP and port (`main.c:435`); tutorial provisions only 5006 | Firmware: single destination. |
| 9.7 | Magic numbers | Firmware README: `0xC5110004` = "WASM Output" (`:302`). Changelog: `0xC5110004` WASM events, `0xC5110006` fused vitals (`CHANGELOG.md:657`) | Firmware header: `0xC5110004` = fused vitals (`edge_processing.h:243`). Script: `0xC5110006` = `rv_feature_state` (`scripts/c6-presence-watcher.py:11`) | The header is the code. The docs are stale. |
| 9.8 | Pairing | Tutorial: one call, `POST /api/v1/pair` with `{"client_name": …}` on HTTPS 8443 (`:158-160`) | User guide and v0.5.4 notes: `POST /api/v1/pair/window` first, "30-second window" (`docs/user-guide.md:558-562`). Happiness example: HTTP port 80, body `{"name": …}`, "no token needed" over USB (`examples/happiness-vector/README.md:86-92`; `seed_query.py:10`) | Not resolved; check on the device. |
| 9.9 | Ingest / query request shape | Bridge: `{"vectors": [[id, [floats]]]}`; query `{"vector", "k"}` at `/api/v1/store/query` | ADR-066: `{"vectors": [{"id": "node-1-reg", "values": […], "metadata": {…}}]}` (`:67-85`). `ruview_live.py`: `{"vector": […], "metadata": {…}}`. `csi-spectrogram.js`: `/v1/vectors/upsert` with `store`. `train-camera-free.js`: query key `embedding`. `seed_query.py` and ADR-066: `/api/v1/store/search`. | The bridge and `swarm_bridge.c` agree on the tuple form, and the firmware comment says "Seed ingest format: {"vectors":[[u64_id, [f32; dim]]]}". The others are unverified. |
| 9.10 | Provisioning defaults | `provision.py` help: fall threshold default 15000, vital window 300, top-K 32, presence threshold 50 (`:607-613`) | Firmware README NVS table: 2000, 256, 8, auto (`:491-497`). Kconfig: fall 15000, top-K 8 (`Kconfig.projbuild:95-117`). Header `EDGE_TOP_K 8` (`edge_processing.h:35`) | Not fully resolved; the help strings are documentation, the firmware defaults come from Kconfig/NVS. |
| 9.11 | 5 GHz | "ESP32 does not support 5 GHz" (tutorial `:768`); "ESP32 is 2.4 GHz-only" (#978) | `--channel` "36-177 for 5GHz" (`provision.py:615`); CI case "5 GHz CSI collection" (firmware README `:772`); "Automatic 2.4/5 GHz band cycling" (`docs/user-guide.md:419`) | Not resolved. |
| 9.12 | CSI rate | 100 Hz (tutorial, ADR-069) | ~20 Hz (firmware README, user guide); 28 Hz measured (v0.5.4 and v0.8.8 notes) | Measured values are 28–36 pps. |
| 9.13 | Validation counts | 20 vectors, 193 witness entries (ADR-069) | 339 (changelog); 941 / 1,325 (#351, PR #350); 1,605 / 2,547 (#351 comment); 1,747 witness entries (readme-details) | Different runs on different days; none is a presence accuracy test. |
| 9.14 | Compaction | "retaining only the last 24 hours of vectors" (`ADR-069:252`) | "reclaim disk space from deleted vectors" (`docs/user-guide.md:578`); "The Seed's optimizer runs automatic compaction in the background" and "storage lasts 250+ days before compaction is needed" (`ADR-066:227`) versus "Daily compaction is required" (`ADR-069:188`) | Not resolved. |
| 9.15 | Export method | `GET /api/v1/store/export` (tutorial `:715`) | `POST /api/v1/store/export` (`ADR-069:252`) | Not resolved. |
| 9.16 | Witness chain crypto | "SHA-256 hash chain" (tutorial `:583`; ADR-069) | "Ed25519 witness chain" (`README.md:98`; `examples/happiness-vector/README.md:32`) | ADR-069 separates them: SHA-256 chain plus Ed25519 device attestation. |
| 9.17 | Seed required? | "paired with a Cognitum Seed for persistent memory" (`README.md:96`); "ESP32 + Cognitum Seed (recommended)" (`README.md:200`) | "It is **not required** for basic WiFi sensing" (#909); "No Cognitum Seed? The ESP32 firmware works exactly as before" (v0.5.4 notes) | The Seed is storage and analysis, not the sensor. |
| 9.18 | Seed firmware version | "firmware v0.8.1" (ADR-069); "firmware 0.7.0" (ADR-066) | `cognitum-agent v0.22.7` (#835, #935) | Different dates or different version schemes; not explained. |
| 9.19 | Breathing method | "zero-crossing BPM" (`README.md:118`; firmware README) | "Bandpass filter + FFT peak" (`docs/user-guide.md:1323-1326`) | ESP32 uses zero-crossing; the server path uses FFT (`docs/TROUBLESHOOTING.md:50`). |
| 9.20 | Presence accuracy | "100% accurate presence detection head" (`docs/readme-details.md:113`) | Retracted everywhere else (`README.md:100`; `CHANGELOG.md:618`) | Retraction is authoritative. |
| 9.21 | Recommended firmware | "v0.5.0 … **Stable (S3 mesh, recommended)**"; "v0.7.0 … **Latest**" (`docs/user-guide.md:1914-1922`) | Firmware README: "Download the 0.8.8 release" (`:70`); tutorial: v0.5.4 (`:68`) | The firmware README is the most recent. |
| 9.22 | Provision output text | "Provisioning complete. Reset the device to apply." (tutorial `:242`) | Script prints "NVS provisioning complete!" (`provision.py:565`) | Script is the code. |
| 9.23 | Display-less boards | DevKitC-1 is a "Recommended board" (firmware README `:208`) | Default build yields "0 pps" on display-less boards unless built with the devkitc overlay (firmware README `:122-128`) | Not resolved for pre-built bundles (gap G6). |
| 9.24 | HuggingFace repository | `ruvnet/wifi-densepose-pretrained` (`README.md:100`) | `ruv/ruview` "(primary)" (`docs/readme-details.md:104`; #351 closing comment) | Not resolved; irrelevant to the Seed bridge. |

---

## 10. Gaps / not found

- **G1. The website `https://cognitum.one/ruview`.** Fetched with `curl -sL -A "Mozilla/5.0"`: 27,684 bytes of JavaScript application
  shell, title "Cognitum.One — Intelligence Where the Physical World Happens", no page content in the HTML. Skipped as instructed.
- **G2. Seed API documentation.** The repository quotes "98 HTTPS API endpoints" and "114 tools" but contains no endpoint reference, no
  OpenAPI file and no response schemas beyond the handful of examples reproduced above. The authoritative sources named are on the
  device: `https://169.254.42.1:8443/` (API explorer) and `/guide`.
- **G3. Seed internals.** No Seed firmware source is in this repository. kNN metric used by default, graph construction, how
  "fragility" maps to presence, what `coherence/profile` returns, and reflex-rule configuration are described only in ADR prose.
  Seed-side issues are tracked in `cognitum-one/seed` (#166, #197 are referenced), which was not in scope and may not be public.
- **G4. PIR on the Seed.** No statement of whether a retail Seed includes a PIR sensor, no wiring, no working read endpoint, no
  procedure for presence from PIR. The one endpoint tried returned 404.
- **G5. Bridge compatibility with current firmware.** No document states that `seed_csi_bridge.py` was re-tested with firmware later
  than v0.5.5, or with Seed firmware later than v0.8.1. The feature packet code is still present at v0.8.8 (verified in source).
- **G6. Pre-built bundles on display-less boards.** Not stated whether release bundles include the display-less fix or need the
  devkitc overlay build.
- **G7. Single-node placement for presence.** No guidance on where to put one ESP32 relative to the router and the monitored area, on
  router model, channel width, or minimum signal strength. The only numbers are the two-node tutorial layout and vital-sign distances.
- **G8. Feeding the Seed bridge and the sensing server at once.** Not documented. The firmware has one UDP target; no script
  duplicates packets to two listeners.
- **G9. `.rvf` export format and conversion.** The tutorial says the export "can be … converted to NumPy arrays" but gives no tool or
  format description for the Seed's export. The `cargo run -p wifi-densepose-train -- --data pretrain-vectors.rvf` command
  (`docs/tutorials/cognitum-seed-pretraining.md:911-917`) was not verified.
- **G10. Per-vector metadata in the Seed.** The bridge sends none (no node id, timestamp or label). Whether the Seed records an
  ingest time per vector is not stated.
- **G11. Token lifetime and revocation.** The pairing example shows `"expires": null`. Rotation and revocation are mentioned only as
  a planned UI action (ADR-131 §4.10).
- **G12. Seed over WiFi.** The tutorial mentions using the Seed's WiFi IP (`https://192.168.1.109:8443`) but the repository does not
  document how to join the Seed to WiFi.
- **G13. Presence accuracy.** No confusion matrix, false-positive rate, or detection-range test for the ESP32 presence heuristic
  exists anywhere in the repository or issue tracker.
- **G14. macOS specifics.** Apart from the bundle's `FLASHING.md` (`/dev/cu.usbmodemXXXX`) and the port-name hints, there is no macOS
  walkthrough of the Seed pipeline. The tutorial's "macOS / Linux" `ip addr` commands do not exist on stock macOS. CP210x driver
  needs on current macOS are not stated.
- **G15. Discussions.** GitHub Discussions were not searched separately; issue and PR searches for "cognitum" and "seed" returned the
  items cited above. Issue #34 (44 KB) and #521 (25 KB) were read selectively for macOS and root-cause content, not line by line.
- **G16. Documents not read in full.** `docs/user-guide.md` (2,933 lines) and `docs/readme-details.md` (1,868 lines) were read by
  section (data sources, Seed integration, REST API, WebSocket, vital signs, hardware setup, camera-free training, pre-trained models,
  troubleshooting, FAQ). The two unrelated tutorials (`pi5-cluster-cognitive-rf-observer.md`, a 4-node Raspberry Pi 5 + Hailo build,
  and `coherent-rf-tomography-backprojection.md`, a simulation walkthrough) were skimmed and contain no Seed presence procedure.
  Of the 281 files mentioning "cognitum", most concern Cognitum Spaces, OAuth, cogs and HOMECORE and were not read.
- **G17. Nothing was executed against hardware.** All commands marked "[macOS adaptation]" are untested. Observations labelled "code
  reading" (sections 1.5, 1.6, 5.5) are inferences from source, not measurements.

---

## 11. Source index

Repository files read in full: `docs/tutorials/cognitum-seed-pretraining.md`; `docs/adr/ADR-069-cognitum-seed-csi-pipeline.md`;
`docs/adr/ADR-066-esp32-swarm-seed-coordinator.md`; `scripts/seed_csi_bridge.py`; `firmware/esp32-csi-node/README.md`;
`firmware/esp32-csi-node/provision.py`; `firmware/esp32-csi-node/main/swarm_bridge.c`; `docs/TROUBLESHOOTING.md`;
`docs/proof-of-capabilities.md`; `examples/happiness-vector/README.md`, `seed_query.py`, `provision_swarm.sh`;
`firmware/esp32-csi-node/partitions_display.csv`, `partitions_4mb.csv`, `partitions_16mb.csv`.

Read in part: `README.md` (lines 90–310, 755–790); `docs/user-guide.md` and `docs/readme-details.md` (sections listed in G16);
`firmware/esp32-csi-node/main/edge_processing.c` (500–565, 890–1275), `edge_processing.h`, `csi_collector.c`, `stream_sender.c`,
`main.c`, `nvs_config.[ch]`, `mmwave_sensor.h`, `Kconfig.projbuild`; `firmware/esp32-csi-node/sdkconfig.defaults.devkitc`,
`sdkconfig.defaults.4mb`; `docs/calibration-guide.md`; `CHANGELOG.md` (605–660); ADR-025, ADR-063, ADR-065, ADR-116, ADR-131, ADR-159,
ADR-363; `examples/ruview_live.py`; `scripts/train-camera-free.js`; `scripts/csi-spectrogram.js`; `scripts/mmwave_fusion_bridge.py`;
`scripts/c6-presence-watcher.py`; `scripts/csi-udp-relay.py`; `scripts/udp-relay.py`; `scripts/provision.py`;
`plugins/ruview/skills/ruview-hardware-setup/SKILL.md`; `v2/crates/wifi-densepose-sensing-server/src/types.rs`.

GitHub: issues #351, #909, #1001, #949, #574, #996, #997, #998, #937, #935, #978, #1303 (full); #835, #1759, #629, #34, #521, #391, #390
(partial); PR #350; release list; release notes and assets for `v0.5.4-esp32`, `v0.8.8-esp32`, `v0.8.13-esp32`; source at tags
`v0.5.4-esp32` and `v0.8.8-esp32` for `edge_processing.c`.

Release artefacts downloaded and inspected (not flashed): `v0.5.4-esp32` `partition-table.bin` and `SHA256SUMS.txt`;
`v0.8.8-esp32` `esp32-csi-node-v0.8.8-s3-8mb-flash-bundle.zip` (SHA-256 verified).
