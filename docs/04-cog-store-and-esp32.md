# Cognitum Seed: Cog Store and ESP32 sensor setup

"Cogs" are installable application modules that run on the Seed and consume its sensor stream. This file documents the Cog Store page served by the device (`/store`), the catalog embedded in it, the cog API, and the ESP32 setup wizard that the same page contains. Captured from firmware 0.22.5 on 2026-10-06.

## What matters for presence detection

- **Nearly every cog needs an ESP32-S3.** Of the 80 catalog entries, 70 list `ESP32-S3` as required hardware; 10 need none (they work on the vector store or network).
- **Cogs are downloaded from the cloud**, so the Seed must be on WiFi first. On this device `POST /apps/install` returned 503 because it has no internet.
- **The cog to use is `presence-field`, not `presence`.** The catalog embedded in the device page has 80 entries and the live cloud registry has 107 (`https://storage.googleapis.com/cognitum-apps/app-registry.json`, saved in `docs/raw/website/gcs/`). Neither contains the ID `presence`, although the API explorer's install example and the wizard text both use it. The live registry does contain `presence-field` v0.1.1; its entry is reproduced below.
- **No cog is installed on this device** (`GET /apps` returns an empty list).

## The `presence-field` cog (from the live registry)

Registry version `2.3.2`, updated `2026-07-31`, 107 cogs. This entry is not in the catalog embedded in firmware 0.22.5's store page.

- **Name:** Presence Field, version 0.1.1, category `presence`, difficulty medium
- **Binary:** 471,156 bytes, SHA-256 `4d4fda0af110e39f1bb08ff3168dd2013839c8713c21f6c963e85b9deeaac208`
- **CSI packet types consumed:** raw
- **Description:** Multi-node WiFi-CSI presence via field-model residual (ADR-151). Learns an empty-room baseline per node, then detects a person as the residual after projecting out environmental modes, maxed across nodes. Owns UDP 5006 and relays vitals/feature packets to a loopback port so vitals cogs coexist.

| Key | Label | Type | Default | Range | Description |
|---|---|---|---|---|---|
| `thresh` | Presence threshold | number | 4.0  | 1.0 to 100.0 | Residual energy multiple over the empty-room floor required to declare a person present. On-seed testing read lower than the 4.0 default, so this is tunable per site. |
| `quorum` | Node quorum | integer | 1  | 1 to 8 | Number of nodes whose residual must exceed the threshold to declare presence (multi-node fusion). 1 = any node; 2+ = robust medical-grade N-of-M gate that rejects a single through-wall node. |
| `modes` | Environmental modes | integer | 8  | 1 to 32 | Number of top environmental eigenmodes projected out of the signal, per node. |
| `hold` | Presence hold | integer | 5 seconds | 1 to 120 | Seconds to keep presence latched true after the last detection. |
| `interval` | Evaluation interval | integer | 1 seconds | 1 to 60 | Seconds between presence evaluations. |

Other presence-related IDs in the live registry: `occupancy-zones`, `hvac-presence`, `parking-occupancy`.

The full 107-cog registry with every config schema is reproduced in `10-website-seed-product.md` (Appendix K). Field reports and the cog's design notes are in `22-support-firmware-plugin-cogs.md`.

## Cog API

| Method | Path | Purpose | Observed on this device |
|---|---|---|---|
| GET | `/api/v1/apps` | List installed cogs with status and PID | `{"installed":[],"count":0}` |
| GET | `/api/v1/apps/available` | Browse the cloud registry | `{"error":"could not fetch registry"}` (offline) |
| POST | `/api/v1/apps/install` | Install by ID, body `{"id":"<cog id>"}`. Saved to `/var/lib/cognitum/apps/{id}/` | 503, `binary:false`, DNS failure for `storage.googleapis.com` |
| POST | `/api/v1/apps/{id}/start` | Start an installed cog | 404 `cog 'presence' not installed` |
| POST | `/api/v1/apps/{id}/stop` | Stop a running cog | 200 `{"id":"presence","status":"not_running"}` |
| GET | `/api/v1/apps/{id}/config` | Effective configuration | `{"id":"presence","interval":10,"threshold":2.5,"enabled":true}` (same defaults for any ID) |
| PUT | `/api/v1/apps/{id}/config` | Write configuration (from MCP tool `seed.cogs.config_set`) | not called |
| GET | `/api/v1/apps/{id}/logs` | Recent stdout/stderr lines | `{"errors":[],"id":"presence","output":[]}` |
| POST | `/api/v1/apps/{id}/console` | Run an `allowed_commands` entry (from MCP tool `seed.cogs.console`) | not called |
| DELETE | `/api/v1/apps/{id}` | Uninstall | not called |
| GET | `/api/v1/csi/nodes` | ESP32 CSI nodes seen by the Seed (polled by the wizard) | 404 on this firmware |

The same operations exist as MCP tools `seed.cogs.list`, `available`, `install`, `start`, `stop`, `logs`, `config_get`, `config_set`, `console`, `uninstall`.

Install logic in the page script, in order: (1) refuse if the ID is not in the registry, (2) check `/api/v1/wifi/status` and warn "WiFi required to install cogs" if not connected, (3) `POST /apps/install`, (4) treat `binary: false` or a non-200 status as failure and show the device's `error` and `reason`.

Source code link pattern used by the page: `https://github.com/<repo>/tree/main/src/cogs/<id>` (all entries use repo `cognitum-one/cogs`).

## Featured cogs on the store page

| Cog | Description shown |
|---|---|
| Swarm Mesh Manager (`swarm-mesh-manager`) | Discover, configure, and monitor seed mesh peers |
| RuView WiFi DensePose (`ruview-densepose`) | See through walls with WiFi. 17-keypoint pose estimation, vital signs, no cameras. |
| Neural Trader (`neural-trader`) | Edge market analysis with temporal pattern recognition and signal fusion. |
| Health Monitor (`health-monitor`) | Contactless vital signs: breathing, heart rate, sleep apnea, fall detection. |

## Catalog embedded in the page (80 entries)

The page header says "88 cogs" for the cloud registry and "Showing 66 cogs" in its static markup; the embedded array has 80 entries, with `occupancy-zones` appearing twice (versions 2.1.0 and 1.8.0).

### Health & Medical (9)

| ID | Name | Version | Size (KB) | Difficulty | Hardware | Input | Events emitted | Description |
|---|---|---|---|---|---|---|---|---|
| `sleep-apnea` | Sleep Apnea Detector | 1.2.0 | 24 | Medium | ESP32-S3 | CSI breathing | `apnea_event`, `breathing_cessation`, `ahi_score` | Monitors breathing patterns during sleep to detect obstructive and central sleep apnea events. Uses CSI amplitude variance to identify cessation periods. |
| `cardiac-arrhythmia` | Cardiac Arrhythmia | 1.1.0 | 28 | Hard | ESP32-S3 | CSI micro-motion | `arrhythmia_detected`, `tachycardia`, `bradycardia`, `heart_rate` | Detects cardiac rhythm anomalies through micro-motion analysis of chest wall movements captured via WiFi CSI. |
| `respiratory-distress` | Respiratory Distress | 1.0.1 | 22 | Hard | ESP32-S3 | CSI breathing | `respiratory_distress`, `tachypnea`, `cheyne_stokes`, `breathing_rate` | Identifies respiratory distress patterns including tachypnea, labored breathing, and Cheyne-Stokes respiration through CSI breathing analysis. |
| `gait-analysis` | Gait Analysis | 1.3.0 | 32 | Hard | ESP32-S3 | CSI motion, presence | `gait_score`, `fall_risk`, `asymmetry_detected`, `parkinsonian_gait` | Analyzes walking patterns to detect Parkinsonian gait, post-stroke asymmetry, and generates fall-risk scores using temporal gait parameters. |
| `seizure-detect` | Seizure Detection | 1.0.0 | 20 | Hard | ESP32-S3 | CSI motion | `seizure_detected`, `seizure_ended`, `alert` | Detects tonic-clonic seizures through analysis of rhythmic involuntary motion patterns in CSI data. Triggers immediate alerts. |
| `vital-trend` | Vital Trend | 1.1.0 | 18 | Medium | ESP32-S3 | CSI vitals | `vital_trend`, `news2_score`, `trend_alert` | Tracks breathing and heart rate over extended periods, computing NEWS2 early warning scores for clinical deterioration prediction. |
| `dream-stage` | Dream Stage | 0.9.0 | 26 | Hard | ESP32-S3 | CSI motion, breathing | `sleep_stage`, `rem_detected`, `deep_sleep`, `sleep_quality` | Classifies sleep stages including REM, NREM, and deep sleep using motion density and breathing rate patterns captured through WiFi CSI. |
| `breathing-sync` | Breathing Sync | 0.8.0 | 20 | Medium | ESP32-S3 | CSI breathing | `sync_detected`, `sync_ratio`, `person_count` | Detects breathing synchronization between multiple people in a room, useful for meditation groups, therapy sessions, and research. |
| `health-monitor` | Health Monitor | 2.2.0 | 32 | Medium | ESP32-S3 | CSI vitals | `breathing_rate`, `heart_rate`, `apnea_event`, `fall_detected`, `vital_alert` | Comprehensive contactless health monitoring suite. Tracks breathing rate, heart rate, detects sleep apnea events, and provides fall detection with automatic alerting. |

### Security & Safety (8)

| ID | Name | Version | Size (KB) | Difficulty | Hardware | Input | Events emitted | Description |
|---|---|---|---|---|---|---|---|---|
| `intrusion` | Intrusion Detection | 2.0.0 | 16 | Easy | ESP32-S3 | CSI presence | `intrusion_detected`, `zone_breach`, `alert` | Detects unauthorized human entry into monitored zones using CSI presence detection with configurable sensitivity and zone boundaries. |
| `perimeter-breach` | Perimeter Breach | 1.5.0 | 22 | Medium | ESP32-S3 | CSI presence, motion | `perimeter_breach`, `approach_detected`, `direction`, `zone_id` | Monitors multiple perimeter zones with directional detection to identify approach direction and breach attempts. |
| `weapon-detect` | Weapon Detection | 0.7.0 | 30 | Hard | ESP32-S3 | CSI amplitude | `metallic_anomaly`, `amplitude_spike`, `alert` | Detects metallic objects through CSI amplitude anomaly analysis. Experimental capability for security screening augmentation. |
| `tailgating` | Tailgating | 1.2.0 | 18 | Medium | ESP32-S3 | CSI presence, motion | `tailgate_detected`, `person_count`, `passage_interval` | Detects tailgating at access points by identifying multiple persons passing in rapid succession through a monitored doorway. |
| `loitering` | Loitering | 1.0.0 | 14 | Easy | ESP32-S3 | CSI presence | `loitering_detected`, `dwell_time`, `zone_id` | Detects prolonged stationary presence in monitored zones, triggering alerts when configurable dwell time thresholds are exceeded. |
| `panic-motion` | Panic Motion | 1.1.0 | 16 | Medium | ESP32-S3 | CSI motion | `panic_detected`, `energy_level`, `motion_pattern`, `alert` | Identifies high-energy erratic movement patterns indicative of panic, fights, or emergency situations requiring immediate response. |
| `prompt-shield` | Prompt Shield | 1.0.0 | 20 | Hard | ESP32-S3 | CSI raw | `integrity_violation`, `replay_detected`, `injection_attempt` | Verifies CSI signal integrity to detect replay attacks and injection attempts that could fool other cogs into false readings. |
| `behavioral-profiler` | Behavioral Profiler | 0.9.0 | 26 | Hard | ESP32-S3 | CSI presence, motion | `anomaly_score`, `routine_deviation`, `profile_update` | Builds behavioral baselines and scores anomalies based on deviation from learned routine patterns over time. |

### Smart Building (6)

| ID | Name | Version | Size (KB) | Difficulty | Hardware | Input | Events emitted | Description |
|---|---|---|---|---|---|---|---|---|
| `occupancy-zones` | Occupancy Zones | 2.1.0 | 18 | Easy | ESP32-S3 | CSI presence | `zone_occupancy`, `total_count`, `utilization_pct` | Maps occupancy at zone level for space utilization analytics. Supports multiple zones per seed with configurable boundaries. |
| `hvac-presence` | HVAC Presence | 1.4.0 | 16 | Easy | ESP32-S3 | CSI presence | `presence_changed`, `arrival_predicted`, `departure_predicted`, `hvac_signal` | Integrates with HVAC systems to optimize heating/cooling based on presence detection with arrival and departure prediction. |
| `lighting-zones` | Lighting Zones | 1.2.0 | 14 | Easy | ESP32-S3 | CSI presence | `light_on`, `light_off`, `dim_level`, `zone_id` | Controls zone lighting based on presence with configurable dimming profiles, timeout periods, and ambient light awareness. |
| `elevator-count` | Elevator Count | 1.0.0 | 16 | Medium | ESP32-S3 | CSI presence | `occupant_count`, `capacity_warning`, `door_event` | Counts occupants in elevator cabs in real-time for capacity management and compliance with load limits. |
| `meeting-room` | Meeting Room | 1.3.0 | 18 | Easy | ESP32-S3 | CSI presence | `room_state`, `utilization`, `no_show`, `meeting_end` | Tracks meeting room state (empty, occupied, in-meeting) with utilization analytics and no-show detection. |
| `energy-audit` | Energy Audit | 1.0.0 | 22 | Medium | ESP32-S3 | CSI presence | `schedule_learned`, `energy_recommendation`, `occupancy_pattern` | Learns occupancy schedules over time to generate energy optimization recommendations and integrate with BMS systems. |

### Retail & Hospitality (5)

| ID | Name | Version | Size (KB) | Difficulty | Hardware | Input | Events emitted | Description |
|---|---|---|---|---|---|---|---|---|
| `queue-length` | Queue Length | 1.1.0 | 18 | Medium | ESP32-S3 | CSI presence, motion | `queue_length`, `wait_time`, `service_rate`, `alert` | Estimates queue length and predicts wait times using Little's Law applied to CSI presence and motion data at service points. |
| `dwell-heatmap` | Dwell Heatmap | 1.0.0 | 20 | Medium | ESP32-S3 | CSI presence | `dwell_time`, `zone_heatmap`, `engagement_score` | Generates dwell time heatmaps per zone to analyze customer engagement patterns and optimize store layouts. |
| `customer-flow` | Customer Flow | 1.5.0 | 16 | Easy | ESP32-S3 | CSI presence, motion | `entry_count`, `exit_count`, `net_occupancy`, `peak_detected` | Counts foot traffic bidirectionally at entry/exit points with time-series data for peak analysis and conversion tracking. |
| `table-turnover` | Table Turnover | 1.0.0 | 14 | Easy | ESP32-S3 | CSI presence | `table_state`, `turnover_rate`, `occupancy_pct`, `avg_duration` | Tracks restaurant table states (empty, seated, eating, waiting for check) with turnover rate analytics. |
| `shelf-engagement` | Shelf Engagement | 0.8.0 | 22 | Medium | ESP32-S3 | CSI presence, motion | `shelf_interaction`, `browse_time`, `reach_event`, `engagement_score` | Detects customer interaction with product shelves including browsing duration, reach events, and engagement scoring. |

### Industrial (5)

| ID | Name | Version | Size (KB) | Difficulty | Hardware | Input | Events emitted | Description |
|---|---|---|---|---|---|---|---|---|
| `forklift-proximity` | Forklift Proximity | 2.0.0 | 18 | Medium | ESP32-S3 | CSI presence, motion | `proximity_warning`, `danger_zone`, `alert`, `distance` | LIFE SAFETY system: Alerts when pedestrians enter proximity zones around forklifts. Configurable warning and danger zones. |
| `confined-space` | Confined Space | 1.2.0 | 24 | Hard | ESP32-S3 | CSI presence, breathing | `worker_present`, `vital_alert`, `entry`, `exit`, `breathing_rate` | Monitors worker presence and vital signs in confined spaces per OSHA requirements. Tracks entry/exit and breathing patterns. |
| `clean-room` | Clean Room | 1.0.0 | 14 | Easy | ESP32-S3 | CSI presence | `personnel_count`, `limit_warning`, `compliance_status` | Counts personnel in cleanroom environments for ISO 14644 compliance. Alerts when maximum occupancy limits are approached. |
| `livestock-monitor` | Livestock Monitor | 0.9.0 | 20 | Medium | ESP32-S3 | CSI presence, breathing | `animal_present`, `breathing_anomaly`, `escape_detected`, `count` | Monitors livestock presence, breathing patterns for health, and detects escape events in agricultural settings. |
| `structural-vibration` | Structural Vibration | 0.7.0 | 26 | Hard | ESP32-S3 | CSI phase | `vibration_detected`, `resonance_alert`, `magnitude`, `frequency` | Detects structural vibrations including seismic activity and mechanical resonance using CSI phase variance analysis. |

### Research & Exotic (10)

| ID | Name | Version | Size (KB) | Difficulty | Hardware | Input | Events emitted | Description |
|---|---|---|---|---|---|---|---|---|
| `emotion-detect` | Emotion Detection | 0.6.0 | 30 | Hard | ESP32-S3 | CSI motion, breathing | `emotion_state`, `arousal_level`, `stress_score`, `valence` | Infers emotional states (arousal, stress, calm) from combined gait analysis and breathing pattern features. Experimental. |
| `gesture-language` | Gesture Language | 0.5.0 | 28 | Hard | ESP32-S3 | CSI motion | `gesture_recognized`, `confidence`, `template_id` | Recognizes sign language gestures using DTW template matching against WiFi CSI motion signatures. |
| `music-conductor` | Music Conductor | 0.4.0 | 24 | Hard | ESP32-S3 | CSI motion | `bpm`, `dynamics`, `beat`, `gesture_type` | Recognizes conductor gestures to extract BPM, dynamics (forte/piano), and beat patterns for music performance applications. |
| `plant-growth` | Plant Growth | 0.5.0 | 18 | Medium | ESP32-S3 | CSI amplitude | `growth_rate`, `circadian_phase`, `presence`, `height_estimate` | Monitors plant presence and estimates growth rate through CSI signal changes. Tracks circadian rhythm phases. |
| `ghost-hunter` | Ghost Hunter | 0.3.0 | 22 | Medium | ESP32-S3 | CSI raw | `anomaly_detected`, `deviation_score`, `baseline_shift` | Detects environmental anomalies by building attractor-based baselines and flagging deviations. Entertainment/research use. |
| `rain-detect` | Rain Detection | 0.6.0 | 16 | Medium | ESP32-S3 | CSI amplitude | `rain_onset`, `rain_intensity`, `rain_cessation` | Detects rainfall through CSI signal analysis of environmental reflections. Classifies intensity and detects cessation. |
| `time-crystal` | Time Crystal | 0.2.0 | 32 | Hard | ESP32-S3 | CSI raw | `period_doubling`, `symmetry_break`, `temporal_pattern` | Detects period-doubling phenomena and temporal symmetry breaking patterns in CSI time series. Theoretical physics research tool. |
| `hyperbolic-space` | Hyperbolic Space | 0.4.0 | 28 | Hard | ESP32-S3 | CSI spatial | `embedding_updated`, `hierarchy_detected`, `curvature` | Maps spatial relationships into hyperbolic (Poincare ball) space for hierarchical embedding of room topology and motion paths. |
| `happiness-score` | Happiness Score | 0.3.0 | 24 | Hard | ESP32-S3 | CSI motion, breathing | `happiness_score`, `gait_energy`, `affect_state`, `wellbeing` | Computes a composite happiness/well-being score from gait energy, movement fluidity, and breathing-based affect inference. |
| `ruview-densepose` | RuView WiFi DensePose | 2.0.0 | 48 | Hard | ESP32-S3 (2+ recommended) | CSI dense | `pose_keypoints`, `vital_signs`, `activity`, `person_count`, `fall_detected` | Full-body 17-keypoint pose estimation through walls using WiFi CSI. Includes vital signs monitoring, activity recognition, and multi-person tracking. No cameras, no wearables, complete privacy preservation. |

### Signal Intelligence (6)

| ID | Name | Version | Size (KB) | Difficulty | Hardware | Input | Events emitted | Description |
|---|---|---|---|---|---|---|---|---|
| `flash-attention` | Flash Attention | 1.0.0 | 20 | Hard | ESP32-S3 | CSI subcarriers | `attention_map`, `focus_zone`, `snr_improvement` | Applies flash attention mechanisms to subcarrier groups for spatial focusing, improving signal-to-noise ratio in dense environments. |
| `temporal-compress` | Temporal Compress | 1.1.0 | 16 | Medium | ESP32-S3 | CSI raw | `compression_event`, `tier_promotion`, `storage_saved` | Compresses temporal CSI history using multi-tier storage: raw (recent), summarized (medium), statistical (long-term). |
| `coherence-gate` | Coherence Gate | 1.0.0 | 18 | Hard | ESP32-S3 | CSI phase | `coherence_score`, `gate_state`, `filtered_pct` | Gates CSI data through coherence scoring, filtering unreliable subcarriers and adapting thresholds to environmental conditions. |
| `sparse-recovery` | Sparse Recovery | 0.8.0 | 24 | Hard | ESP32-S3 | CSI raw | `recovery_complete`, `subcarriers_recovered`, `quality_score` | Recovers lost or corrupted subcarrier data using compressed sensing techniques for improved signal reliability. |
| `person-matching` | Person Matching | 0.9.0 | 26 | Hard | ESP32-S3 | CSI motion | `person_matched`, `identity_score`, `graph_partition` | Matches person identities across sessions using minimum-cut graph partitioning of CSI motion signatures. |
| `optimal-transport` | Optimal Transport | 0.7.0 | 22 | Hard | ESP32-S3 | CSI motion | `wasserstein_distance`, `distribution_shift`, `motion_similarity` | Uses Wasserstein (Earth Mover) distance for geometric comparison of motion distributions across time windows. |

### AI & Learning (11)

| ID | Name | Version | Size (KB) | Difficulty | Hardware | Input | Events emitted | Description |
|---|---|---|---|---|---|---|---|---|
| `dtw-gesture-learn` | DTW Gesture Learn | 1.2.0 | 20 | Medium | ESP32-S3 | CSI motion | `gesture_learned`, `template_updated`, `recognition_event` | Learns custom gesture templates online through user enrollment. Uses DTW for template matching and adaptation. |
| `anomaly-attractor` | Anomaly Attractor | 0.9.0 | 28 | Hard | ESP32-S3 | CSI raw | `anomaly_detected`, `lyapunov_exponent`, `attractor_state` | Builds attractor models of normal behavior and detects anomalies using Lyapunov exponent analysis for chaos quantification. |
| `meta-adapt` | Meta Adapt | 0.8.0 | 22 | Hard | ESP32-S3 | CSI raw | `param_adjusted`, `performance_score`, `adaptation_event` | Meta-learning system that automatically adjusts algorithm parameters based on environment changes and performance feedback. |
| `ewc-lifelong` | EWC Lifelong | 0.7.0 | 24 | Hard | ESP32-S3 | CSI raw | `weight_consolidated`, `task_learned`, `fisher_updated` | Implements Elastic Weight Consolidation to prevent catastrophic forgetting when learning new tasks on-device. |
| `pagerank-influence` | PageRank Influence | 0.6.0 | 18 | Medium | ESP32-S3 | CSI motion | `influence_score`, `rank_changed`, `interaction_graph` | Applies PageRank-style influence scoring to multi-person interaction graphs derived from CSI motion patterns. |
| `micro-hnsw` | Micro HNSW | 1.0.0 | 12 | Medium | ESP32-S3 | CSI fingerprint | `fingerprint_matched`, `location_estimate`, `index_updated` | Hierarchical Navigable Small World graph for on-device WiFi fingerprinting. Only 11.8 KB memory footprint. |
| `spiking-tracker` | Spiking Tracker | 0.5.0 | 26 | Hard | ESP32-S3 | CSI motion | `spike_event`, `track_updated`, `person_id`, `energy_saved` | Implements spiking neural network for energy-efficient person tracking using temporal spike coding of CSI events. |
| `pattern-sequence` | Pattern Sequence | 0.8.0 | 18 | Medium | ESP32-S3 | CSI events | `pattern_detected`, `routine_match`, `sequence_score` | Detects recurring routines and behavioral patterns using Longest Common Subsequence analysis on event streams. |
| `temporal-logic` | Temporal Logic Guard | 0.6.0 | 20 | Hard | ESP32-S3 | CSI events | `property_violated`, `property_satisfied`, `guard_state` | Applies Linear Temporal Logic verification on event streams to enforce safety and liveness properties. |
| `goap-autonomy` | GOAP Autonomy | 0.5.0 | 30 | Hard | ESP32-S3 | CSI state | `goal_set`, `plan_generated`, `action_executed`, `goal_achieved` | Implements Goal-Oriented Action Planning for autonomous decision-making based on environmental state from CSI. |
| `neural-trader` | Neural Trader | 1.5.0 | 36 | Hard | ESP32-S3 | Market data stream | `signal_generated`, `pattern_detected`, `anomaly_score`, `trade_recommendation` | On-device market analysis using temporal pattern recognition, multi-timeframe signal fusion, and anomaly-based trade signal generation. |

### Developer Tools (9)

| ID | Name | Version | Size (KB) | Difficulty | Hardware | Input | Events emitted | Description |
|---|---|---|---|---|---|---|---|---|
| `gesture` | Gesture | 2.0.0 | 16 | Easy | ESP32-S3 | CSI motion | `gesture_match`, `confidence`, `template_id` | Core gesture recognition engine using Dynamic Time Warping. Provides template management, matching, and confidence scoring. |
| `coherence` | Coherence | 1.5.0 | 14 | Medium | ESP32-S3 | CSI phase | `coherence_score`, `quality_report` | Library for computing multi-subcarrier phase coherence. Foundation for environment quality assessment and signal gating. |
| `adversarial` | Adversarial | 1.0.0 | 18 | Medium | ESP32-S3 | CSI raw | `anomaly_detected`, `consistency_score`, `integrity_alert` | Detects signal consistency anomalies that may indicate adversarial interference, replay attacks, or hardware faults. |
| `rag-local` | RVF | 1.3.0 | 12 | Easy | ESP32-S3 | RVF data | `rvf_packed`, `rvf_unpacked`, `validation_result` | Utilities for working with the RVF (RuVector Format) container format. Pack, unpack, validate, and stream RVF data. |
| `occupancy-zones` | Occupancy | 1.8.0 | 14 | Easy | ESP32-S3 | CSI presence, motion | `occupancy_count`, `room_state`, `confidence` | Estimates room occupancy count by fusing presence detection and motion analysis data from CSI. |
| `quantum-coherence` | Quantum Coherence | 0.4.0 | 24 | Hard | ESP32-S3 | CSI phase | `state_vector`, `bloch_coords`, `coherence_length` | Models CSI signal states as quantum states on the Bloch sphere for novel analysis approaches. Research/experimental. |
| `interference-search` | Interference Search | 0.3.0 | 20 | Hard | ESP32-S3 | CSI features | `hypothesis_found`, `search_iterations`, `amplitude` | Applies Grover-inspired amplitude amplification for parallel hypothesis testing on CSI feature spaces. |
| `psycho-symbolic` | Psycho-Symbolic | 0.5.0 | 32 | Hard | ESP32-S3 | CSI events | `inference_result`, `graph_updated`, `reasoning_path` | Knowledge graph reasoning engine supporting 14+ inference styles for complex environmental understanding. |
| `self-healing-mesh` | Self-Healing Mesh | 1.0.0 | 22 | Medium | ESP32-S3 (multiple) | CSI + mesh | `node_joined`, `node_lost`, `route_repaired`, `mesh_health` | Provides mesh networking resilience for multi-ESP32 deployments with automatic node recovery and route repair. |

### Swarm (11)

| ID | Name | Version | Size (KB) | Difficulty | Hardware | Input | Events emitted | Description |
|---|---|---|---|---|---|---|---|---|
| `swarm-mesh-manager` | Swarm Mesh Manager | 1.0.0 | 12 | Easy | None (WiFi only) | Network | `peer_discovered`, `peer_online`, `peer_offline`, `mesh_configured` | Complete mesh management: auto-discover peers on the network, configure mesh passwords, monitor peer health, view sync status. Dashboard shows all seeds in your swarm. |
| `swarm-delta-sync` | Swarm Delta Sync | 1.0.0 | 8 | Medium | None (WiFi only) | Vector store | `sync_started`, `sync_complete`, `conflict_resolved`, `vectors_synced` | Continuous delta sync between mesh peers. Only sends changed vectors since last sync epoch. Conflict resolution, bandwidth optimization, configurable sync interval. |
| `swarm-distributed-store` | Distributed Vector Store | 1.0.0 | 14 | Hard | None (WiFi only) | Vector store | `shard_assigned`, `query_distributed`, `rebalance_started`, `rebalance_complete` | Distributed vector store using consistent hashing. Query any seed, get results from all peers. Automatic shard rebalancing when seeds join/leave. |
| `swarm-cluster-monitor` | Cluster Health Monitor | 1.0.0 | 6 | Easy | None (WiFi only) | Network | `seed_online`, `seed_offline`, `threshold_exceeded`, `health_report` | Monitor all seeds: uptime, vector count, CPU temperature, WiFi signal, disk usage, installed cogs. Alerts when a seed goes offline or exceeds thresholds. |
| `swarm-deploy` | Swarm Deploy | 1.0.0 | 10 | Medium | None (WiFi only) | Cog Store API | `deploy_started`, `seed_updated`, `deploy_complete`, `rollback_triggered` | Deploy cogs to the entire swarm with one click. Staged rollout with health checks between batches. Rollback if any seed fails. |
| `swarm-witness-federation` | Witness Chain Federation | 1.0.0 | 12 | Hard | None (WiFi only) | Witness chain | `witness_federated`, `tamper_detected`, `chain_verified`, `attestation_complete` | Cross-seed witness chain attestation. Every mutation on any seed is witnessed by peers. Tamper detection across the entire swarm. Distributed audit trail. |
| `swarm-load-balancer` | Swarm Load Balancer | 1.0.0 | 10 | Medium | None (WiFi only) | API queries | `query_routed`, `failover_triggered`, `load_rebalanced` | Smart query routing across mesh peers. Routes based on current CPU load, network latency, and vector count. Automatic failover if a seed goes down. |
| `swarm-backup-restore` | Swarm Backup & Restore | 1.0.0 | 8 | Easy | None (WiFi only) | Vector store | `backup_started`, `backup_complete`, `restore_initiated`, `restore_complete` | Continuous backup of vector store to peer seeds. Configurable redundancy (2x, 3x). One-click restore from any peer. Never lose data even if a seed dies. |
| `swarm-consensus` | Swarm Consensus | 1.0.0 | 16 | Hard | None (WiFi only) | Consensus protocol | `leader_elected`, `quorum_reached`, `write_committed`, `split_brain_detected` | Raft-based leader election with Byzantine fault tolerance. Quorum-based writes ensure consistency across the swarm. Split-brain protection. |
| `swarm-edge-orchestrator` | Edge Orchestrator | 1.0.0 | 14 | Hard | ESP32-S3 (multiple) | CSI nodes | `node_assigned`, `load_balanced`, `firmware_updated`, `coverage_optimized` | Assign ESP32 CSI nodes to seeds, balance CSI processing load, manage ESP32 firmware updates over-the-air across the entire mesh. |
| `swarm-mqtt-bridge` | MQTT Bridge | 1.0.0 | 6 | Easy | None (WiFi only) | Events | `message_bridged`, `topic_subscribed`, `broker_connected` | Subscribe to events from any seed in the mesh. Topic-based routing and filtering. Bridge to external MQTT brokers for smart home integration. |

## Cog configuration fields

The "Configure Cog" dialog offers a fixed set of fields per category (from the page script):

### Health & Medical

| Key | Label | Type | Options / range | Default |
|---|---|---|---|---|
| `sensitivity` | Sensitivity | select | low, medium, high | medium |
| `alert_enabled` | Alerts Enabled | toggle |  | True |
| `threshold` | Threshold | range | 1 to 100 step 1 | 50 |
| `report_interval` | Report Interval (sec) | range | 10 to 600 step 10 | 60 |

### Security & Safety

| Key | Label | Type | Options / range | Default |
|---|---|---|---|---|
| `alert_level` | Alert Level | range | 1 to 5 step 1 | 3 |
| `zone_count` | Zone Count | range | 1 to 8 step 1 | 4 |
| `cooldown_seconds` | Cooldown (sec) | range | 10 to 300 step 10 | 60 |
| `armed` | Armed | toggle |  | True |

### Smart Building

| Key | Label | Type | Options / range | Default |
|---|---|---|---|---|
| `occupancy_threshold` | Occupancy Threshold | range | 1 to 50 step 1 | 20 |
| `hvac_delay_minutes` | HVAC Delay (min) | range | 1 to 30 step 1 | 5 |
| `lighting_fade_seconds` | Lighting Fade (sec) | range | 5 to 60 step 5 | 15 |

### Retail & Hospitality

| Key | Label | Type | Options / range | Default |
|---|---|---|---|---|
| `queue_alert_threshold` | Queue Alert Threshold | range | 1 to 20 step 1 | 8 |
| `dwell_zone_grid` | Dwell Zone Grid | select | 2x2, 3x3, 4x4 | 3x3 |
| `flow_direction` | Flow Direction | select | in, out, both | both |

### Industrial

| Key | Label | Type | Options / range | Default |
|---|---|---|---|---|
| `proximity_meters` | Proximity (meters) | range | 1 to 10 step 1 | 3 |
| `compliance_mode` | Compliance Mode | select | osha, iso, custom | osha |
| `shift_hours` | Shift Hours | select | 8, 10, 12 | 8 |

### Research & Exotic

| Key | Label | Type | Options / range | Default |
|---|---|---|---|---|
| `learning_rate` | Learning Rate | range | 0.001 to 0.1 step 0.001 | 0.01 |
| `export_interval` | Export Interval (sec) | range | 60 to 3600 step 60 | 300 |
| `model_complexity` | Model Complexity | select | simple, standard, complex | standard |

### Signal Intelligence

| Key | Label | Type | Options / range | Default |
|---|---|---|---|---|
| `attention_heads` | Attention Heads | select | 2, 4, 8 | 4 |
| `compression_tiers` | Compression Tiers | select | 2, 3, 4 | 3 |
| `gate_threshold` | Gate Threshold | range | 0.1 to 0.9 step 0.05 | 0.5 |

### AI & Learning

| Key | Label | Type | Options / range | Default |
|---|---|---|---|---|
| `learning_rate` | Learning Rate | range | 0.001 to 0.1 step 0.001 | 0.01 |
| `ewc_lambda` | EWC Lambda | range | 0.1 to 100 step 0.1 | 5 |
| `max_templates` | Max Templates | range | 10 to 1000 step 10 | 100 |

### Developer Tools

| Key | Label | Type | Options / range | Default |
|---|---|---|---|---|
| `log_level` | Log Level | select | debug, info, warn, error | info |
| `benchmark_mode` | Benchmark Mode | toggle |  | False |
| `profiling` | Profiling | toggle |  | False |

## ESP32 Hardware Setup wizard (verbatim from the store page)

The wizard has five steps: Hardware, Download, Install tools, Flash, Verify. Firmware links in the page:

- 8 MB boards: <https://storage.googleapis.com/cognitum-apps/firmware/esp32/v0.6.3/cognitum-esp32s3-v0.6.3.bin>
- 4 MB boards: <https://storage.googleapis.com/cognitum-apps/firmware/esp32/v0.6.3/cognitum-esp32s3-4mb-v0.6.3.bin>
- Browser flasher: <https://espressif.github.io/esptool-js/>
- Upstream source: <https://github.com/ruvnet/RuView>

The device's MCP resource `cognitum://firmware/esp32/latest` returns:

```json
{
  "latest": "https://storage.googleapis.com/cognitum-apps/firmware/esp32/cognitum-esp32s3-latest.bin",
  "sha256_url": "https://storage.googleapis.com/cognitum-apps/firmware/esp32/v0.6.3/cognitum-esp32s3-v0.6.3.bin.sha256",
  "upstream": "ruvnet/RuView v0.6.3-esp32 (mirrored — SPI cache crash fix)",
  "url": "https://storage.googleapis.com/cognitum-apps/firmware/esp32/v0.6.3/cognitum-esp32s3-v0.6.3.bin",
  "version": "0.6.3"
}
```

Wizard text:

ESP32 Hardware Setup

×

1. Hardware

2. Download

3. Install tools

4. Flash

5. Verify

You'll need an **ESP32-S3** dev board with USB-C (the dev kit DevKitC-1 N8R8 or similar). Single chip — no breakouts required.

**What this firmware does:** the ESP32 runs in WiFi promiscuous mode and ships every CSI (channel state info) frame it sees over UART (115200 baud) to the host (this seed). The seed then forwards them as the sensor stream consumed by 88 DSP cogs.

Already flashed?

Skip ahead — click step **5. Verify** at the top of this wizard. If the ESP32 is already connected to the seed, you'll see it under `/api/v1/csi/nodes`.

Tested boards: ESP32-S3-DevKitC-1, ESP32-S3-WROOM-1. Other S3 variants should work; non-S3 ESP32 boards do not — they lack the IRAM headroom needed by the v0.6.3 firmware.

Latest Cognitum-pinned firmware for the ESP32-S3 CSI node:

⬇ cognitum-esp32s3-v0.6.3.bin (846 KB)

What's in v0.6.3

SPI flash cache crash fixed (S3 no longer locks up after ~2400 CSI callbacks under load). MGMT-only promiscuous filter, 50 Hz callback rate gate, and esptool v5 compatibility for `provision.py`. Validated as 3000 callbacks / 0 crashes during a 4-min soak.

Also available — for boards with 4 MB flash: cognitum-esp32s3-4mb-v0.6.3.bin

Source: ruvnet/RuView v0.6.3-esp32, mirrored under Cognitum branding (same bytes, Cognitum-pinned distribution path). SHA256 sidecar at `/sha256sums.txt` alongside the binary.

You need Python 3 and `esptool`. Pick your OS:

Windows
macOS
Linux
Web (no install)

Install Python 3 from python.org (tick "Add to PATH"). Then in PowerShell:

```bash
py -m pip install --upgrade esptool pyserial
```

Plug in the ESP32 over USB. Open **Device Manager → Ports (COM & LPT)** to find the COM port (e.g. `COM3`, `COM7`). If the board doesn't appear, install the CP210x or FTDI VCP driver depending on your board.

Install via Homebrew:

```bash
brew install esptool
```

Or via pip (if you prefer):

```bash
python3 -m pip install --upgrade esptool pyserial
```

Find the serial device with `ls /dev/cu.usbserial-* /dev/cu.usbmodem*`. On Apple Silicon, esptool runs natively under `arch -arm64`; no Rosetta required.

Most distros ship Python 3. Install esptool with pip:

```bash
python3 -m pip install --user --upgrade esptool pyserial
```

Add yourself to the `dialout` group so you can open the serial port without sudo:

```bash
sudo usermod -aG dialout $USER # log out and back in
```

Find the device with `ls /dev/ttyUSB* /dev/ttyACM*`. If the board's CDC chip needs a kernel module, dmesg will tell you.

Skip the local install — flash directly from your browser using **esptool-js** (Web Serial API). Works in Chrome and Edge on desktop.

🔗 Open esptool-js (browser flasher)

Pick **ESP32-S3**, set the file at offset **0x0** to the .bin you downloaded above, baud 460 800. Hold BOOT, tap RESET, release BOOT, then click Program. No drivers needed on Chromium browsers.

Put the board into download mode (hold BOOT, tap RESET, release BOOT) before running the flash command. Some boards do this automatically.

Windows
macOS
Linux

From PowerShell, in the directory where you saved `cognitum-esp32s3-v0.6.3.bin`:

```bash
esptool --chip esp32s3 --port COM3 --baud 460800 write\_flash 0x0 cognitum-esp32s3-v0.6.3.bin
```

Replace **COM3** with your port. If you see `could not open port`, close any open serial monitor (e.g. PuTTY, Arduino IDE Serial Monitor) and retry.

```bash
esptool --chip esp32s3 --port /dev/cu.usbserial-\* --baud 460800 write\_flash 0x0 cognitum-esp32s3-v0.6.3.bin
```

If multiple serial devices match the wildcard, replace it with the exact path. `/dev/cu.usbmodem*` for native USB-C boards.

```bash
esptool --chip esp32s3 --port /dev/ttyUSB0 --baud 460800 write\_flash 0x0 cognitum-esp32s3-v0.6.3.bin
```

If you get `permission denied`, you skipped the `dialout` group step (see Install tools tab) — fix it with `sudo chmod a+rw /dev/ttyUSB0` as a one-shot, or re-run the usermod command and re-login.

Expected output

`Hash of data verified.` followed by `Hard resetting via RTS pin...`. After that the board reboots and starts streaming CSI frames.

After flashing, the ESP32 reboots and immediately begins streaming CSI frames over UART. Connect it to a USB port on the seed (or pipe over the network with `esp32-uart-to-udp-bridge.py` for development).

🔍 Check Connection

Troubleshooting

- **0 nodes detected.** The ESP32 is not connected to the seed. Plug it into a USB port on the seed; or run the dev bridge from your laptop: `python scripts/esp32-uart-to-udp-bridge.py --port COM3 --seed 169.254.42.1`.
- **Frames detected, no cog data.** Install a cog from the catalog (e.g. `presence`, `sleep-apnea`) and start it.
- **Board boot-loops.** Wrong chip — confirm **ESP32-S3**, not original ESP32 / S2 / C3. The v0.6.3 firmware is S3-only.

Previous
Next


## How the ESP32 reaches the Seed

Three settings on the device describe the intended data path:

- The wizard: the ESP32 "ships every CSI frame it sees over UART (115200 baud) to the host (this seed)"; "Connect it to a USB port on the seed (or pipe over the network with `esp32-uart-to-udp-bridge.py` for development)".
- `GET /api/v1/sensor/config` on this unit: `"coprocessor":{"baud_rate":115200,"device":"/dev/ttyACM0","enabled":false,"expected_channels":0}`.
- `GET /api/v1/framework/settings`: `"sensor_source":"auto"` ("probe UDP, fall back to seed-stream") and `"esp32_udp_port":5006`.

Practical consequence: the Seed (a Pi Zero 2 W) has one data USB port, and that port is the one plugged into your Mac. Attaching the ESP32 to the Seed's USB port therefore conflicts with using USB networking at the same time; the alternatives the device text gives are the UDP path on port 5006 or running the Seed over WiFi. Port 5006 was closed over TCP on the USB interface (UDP was not probed). Which arrangement Cognitum intends for a single-Seed setup is not stated on the device.
