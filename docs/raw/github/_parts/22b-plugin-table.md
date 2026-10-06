| Cog id (directory) | Plugin name | Version | Category | Description (from `plugin.json`) | Config knobs listed in the command file (default) | In marketplace.json |
|---|---|---|---|---|---|---|
| `adversarial` | `cog-adversarial` | 1.2.0 | developer | Adversarial Detection. Detects tampered or spoofed sensor signals | `interval`=10 | yes |
| `air-quality-index` | `cog-air-quality-index` | 1.2.0 | health | Air Quality Monitor. Track indoor air quality with CO2 and particle sensors | `interval`=30 | yes |
| `anomaly-attractor` | `cog-anomaly-attractor` | 1.2.0 | ai | Anomaly Attractor. Learns what's normal and catches anything weird | `interval`=10 | yes |
| `audit-logger` | `cog-audit-logger` | 1.2.0 | security | Audit Trail Logger. Record every action for compliance — tamper-proof log | `interval`=5, `cloud`= | yes |
| `baby-cry` | `cog-baby-cry` | 1.0.0 | health | Baby Cry Detection. Sustained mid-band energy detector for nursery / infant monitoring. Audio-only, no camera | `interval`=1, `cry_z`=2.5, `cry_min_secs`=2, `cooldown`=15 | yes |
| `beehive-monitor` | `cog-beehive-monitor` | 1.0.0 | building | Beehive Monitor. Acoustic hive state classifier. Detects healthy / chaotic / queenless / swarming / robbing via hum-band energy + chaos + piping autocorr | `interval`=10, `chaos_z`=1.5, `robbing_z`=3.0 | yes |
| `behavioral-profiler` | `cog-behavioral-profiler` | 1.2.0 | security | Behavioral Profiler. Learns normal behavior and flags anything unusual | `interval`=5 | yes |
| `breathing-sync` | `cog-breathing-sync` | 1.2.0 | health | Breathing Sync. Detects when two people breathe in sync | `interval`=10 | yes |
| `cardiac-arrhythmia` | `cog-cardiac-arrhythmia` | 1.2.0 | health | Cardiac Arrhythmia. Spots irregular heartbeats and abnormal heart rhythms | `interval`=5 | yes |
| `clean-room` | `cog-clean-room` | 1.2.0 | industrial | Clean Room. Enforces max headcount in controlled environments | `interval`=3, `max_occupancy`=4 | yes |
| `coherence` | `cog-coherence` | 1.2.0 | developer | Coherence Monitor. Monitors signal quality across multiple channels | `interval`=10 | yes |
| `coherence-gate` | `cog-coherence-gate` | 1.2.0 | signal | Coherence Gate. Filters out noisy signals and keeps clean ones | `interval`=10, `threshold`=0.7 | yes |
| `confined-space` | `cog-confined-space` | 1.2.0 | industrial | Confined Space. Monitors workers in tight spaces for safety | `interval`=2 | yes |
| `cough-detect` | `cog-cough-detect` | 1.0.0 | health | Cough Detection. Acoustic transient + spectral cough detector with 30s cluster aggregation. Early-warning signal for respiratory illness | `interval`=1, `transient_z`=3.0, `cluster_window`=30, `alert_count`=3 | yes |
| `customer-flow` | `cog-customer-flow` | 1.2.0 | retail | Customer Flow. Counts foot traffic in and out of each entrance | `interval`=5 | yes |
| `dream-stage` | `cog-dream-stage` | 1.2.0 | health | Dream Stage. Tracks your sleep stages — light, deep, and dreaming | `interval`=60 | yes |
| `dtw-gesture-learn` | `cog-dtw-gesture-learn` | 1.2.0 | ai | DTW Gesture Learn. Teach custom hand gestures by showing examples | `interval`=10 | yes |
| `dwell-heatmap` | `cog-dwell-heatmap` | 1.2.0 | retail | Dwell Heatmap. Shows where customers spend the most time | `interval`=5 | yes |
| `elevator-count` | `cog-elevator-count` | 1.2.0 | building | Elevator Count. Counts how many people are in an elevator | `interval`=5 | yes |
| `emotion-detect` | `cog-emotion-detect` | 1.2.0 | research | Emotion Detection. Reads stress and calm from body language and breathing | `interval`=10 | yes |
| `energy-audit` | `cog-energy-audit` | 1.2.0 | building | Energy Audit. Learns your schedule and cuts wasted energy | `interval`=60 | yes |
| `energy-harvester` | `cog-energy-harvester` | 1.2.0 | research | Energy Harvester. Optimize solar and battery for off-grid seed deployment | `interval`=10 | yes |
| `ewc-lifelong` | `cog-ewc-lifelong` | 1.2.0 | ai | EWC Lifelong. Learns new things without forgetting old lessons | `interval`=10 | yes |
| `fall-detect` | `cog-fall-detect` | 1.0.0 | health | Fall Detection. Two-stage impact + stillness fall detector over ambient feature stream (ESP32 motion / mic). Optional ruview-mode for CSI-based pose reinforcement | `interval`=1, `impact_threshold`=6.0, `stillness_window`=8, `cooldown`=30, `ruview_mode`=False | yes |
| `federated-learning` | `cog-federated-learning` | 1.2.0 | ai | Federated Learning. Train AI across seeds without sharing raw data | `interval`=30 | yes |
| `flash-attention` | `cog-flash-attention` | 1.2.0 | signal | Flash Attention. Focuses sensing on specific areas for better accuracy | `interval`=10, `top_k`=4 | yes |
| `fleet-auth` | `cog-fleet-auth` | 1.2.0 | security | Fleet Authentication. Manage device certificates and access across all seeds | `interval`=30 | yes |
| `forklift-proximity` | `cog-forklift-proximity` | 1.2.0 | industrial | Forklift Proximity. Warns if a forklift gets too close to workers | `interval`=1 | yes |
| `frost-warning` | `cog-frost-warning` | 1.0.0 | building | Frost Warning. Predicts frost 6 hours ahead via temperature trend + dewpoint-depression gate. Field/orchard agriculture | `interval`=10, `frost_threshold`=2.0, `projection_hours`=6, `dewpoint_min_depression`=3.0 | yes |
| `gait-analysis` | `cog-gait-analysis` | 1.2.0 | health | Gait Analysis. Detects walking problems and scores fall risk | `interval`=10 | yes |
| `gesture` | `cog-gesture` | 1.2.0 | developer | Gesture Recognition. Core gesture recognition building block for cogs | `interval`=5 | yes |
| `gesture-language` | `cog-gesture-language` | 1.2.0 | research | Gesture Language. Recognizes sign language gestures in real time | `interval`=10 | yes |
| `ghost-hunter` | `cog-ghost-hunter` | 1.2.0 | research | Ghost Hunter. Finds unexplained environmental anomalies — for fun | `interval`=10 | yes |
| `glass-break` | `cog-glass-break` | 1.0.0 | security | Glass-Break Detection. Two-phase bang + shatter acoustic detector. Distinguishes glass break from ordinary impulse noise | `interval`=1, `bang_z`=5.0, `shatter_window_ms`=500, `cooldown`=30 | yes |
| `goap-autonomy` | `cog-goap-autonomy` | 1.2.0 | ai | GOAP Autonomy. Plans and executes goals on its own | `interval`=10 | yes |
| `gunshot-detect` | `cog-gunshot-detect` | 1.0.0 | security | Gunshot Detection. Saturating peak + exponential decay acoustic detector with optional ruview CSI motion-drop reinforcement | `interval`=1, `peak_threshold`=0.95, `decay_frames`=4, `cooldown`=30, `ruview_mode`=False | yes |
| `happiness-score` | `cog-happiness-score` | 1.2.0 | research | Happiness Score. Estimates well-being from movement and mood signals | `interval`=10 | yes |
| `health-monitor` | `cog-health-monitor` | 1.2.0 | health | Health Monitor. Contactless heart rate, breathing, sleep, and fall alerts | `interval`=10 | yes |
| `hvac-presence` | `cog-hvac-presence` | 1.2.0 | building | HVAC Presence. Turns heating and cooling on when you arrive | `interval`=10 | yes |
| `hyperbolic-space` | `cog-hyperbolic-space` | 1.2.0 | research | Hyperbolic Space. Maps data into curved space for tree-like structures | `interval`=10 | yes |
| `interference-search` | `cog-interference-search` | 1.2.0 | developer | Interference Search. Searches many possibilities at once for fast answers | `interval`=10 | yes |
| `intrusion` | `cog-intrusion` | 1.2.0 | security | Intrusion Detection. Alerts when an unauthorized person enters a room | `interval`=3, `arm_after`=60, `detection_threshold`=3.0, `trigger_count`=2 | yes |
| `intrusion-detect-ml` | `cog-intrusion-detect-ml` | 1.2.0 | security | ML Intrusion Detection. Detect network attacks using machine learning | `interval`=3 | yes |
| `lighting-zones` | `cog-lighting-zones` | 1.2.0 | building | Lighting Zones. Turns lights on and off as people move between rooms | `interval`=5 | yes |
| `livestock-monitor` | `cog-livestock-monitor` | 1.2.0 | industrial | Livestock Monitor. Monitors animals for distress, escape, or illness | `interval`=5 | yes |
| `loitering` | `cog-loitering` | 1.2.0 | security | Loitering Detection. Alerts when someone lingers too long in one spot | `interval`=10, `loiter_time`=120 | yes |
| `meeting-room` | `cog-meeting-room` | 1.2.0 | building | Meeting Room. Shows if a meeting room is free or occupied | `interval`=10 | yes |
| `meta-adapt` | `cog-meta-adapt` | 1.2.0 | ai | Meta Adapt. Automatically tunes itself for best performance | `interval`=10 | yes |
| `micro-hnsw` | `cog-micro-hnsw` | 1.2.0 | ai | Micro HNSW. Fast on-device fingerprinting and classification | `interval`=10 | yes |
| `music-conductor` | `cog-music-conductor` | 1.2.0 | research | Music Conductor. Reads a conductor's gestures for tempo and dynamics | `interval`=10, `sample_rate`=100.0 | yes |
| `network-firewall` | `cog-network-firewall` | 1.2.0 | security | Network Firewall. Block unauthorized network access per cog | `interval`=10 | yes |
| `neural-trader` | `cog-neural-trader` | 1.2.0 | ai | Neural Trader. Spot market patterns and trends from live data | `interval`=60 | yes |
| `occupancy-zones` | `cog-occupancy-zones` | 1.2.0 | building | Occupancy Zones. Counts people in each room through walls | `interval`=5 | yes |
| `optimal-transport` | `cog-optimal-transport` | 1.2.0 | signal | Optimal Transport. Measures motion using shape-aware signal comparison | `interval`=10 | yes |
| `package-detect` | `cog-package-detect` | 1.0.0 | retail | Package Arrival Detection. Sustained CSI-shift detector for porch / loading bay package arrivals and departures. Requires ESP32 CSI ruview input | `interval`=2, `persistence`=30, `shift_z`=2.5 | yes |
| `pagerank-influence` | `cog-pagerank-influence` | 1.2.0 | ai | PageRank Influence. Finds the most influential person in a group | `interval`=10 | yes |
| `panic-motion` | `cog-panic-motion` | 1.2.0 | security | Panic Motion. Detects sudden panicked or erratic movement | `interval`=1 | yes |
| `parking-occupancy` | `cog-parking-occupancy` | 1.0.0 | retail | Parking Occupancy. Per-zone parking occupancy via ESP32 CSI subcarrier-amplitude shift. Tracks utilization and churn-per-hour. Requires ruview | `interval`=5, `zones`=4, `threshold`=0.4 | yes |
| `pattern-sequence` | `cog-pattern-sequence` | 1.2.0 | ai | Pattern Sequence. Detects daily routines and repeated habits | `interval`=60 | yes |
| `perimeter-breach` | `cog-perimeter-breach` | 1.2.0 | security | Perimeter Breach. Guards multiple zones and shows entry direction | `interval`=2, `threshold`=3.0 | yes |
| `person-matching` | `cog-person-matching` | 1.2.0 | signal | Person Matching. Tells apart multiple people in the same room | `interval`=10, `max_people`=5 | yes |
| `plant-growth` | `cog-plant-growth` | 1.2.0 | research | Plant Growth. Tracks plant growth rate and day/night cycles | `interval`=300 | yes |
| `ppe-compliance` | `cog-ppe-compliance` | 1.0.0 | industrial | PPE Compliance. Cog-composition layer: alerts when ruview-densepose detects presence in a restricted zone without an accompanying PPE-camera-cog confirmation vector | `interval`=5, `zone`=restricted, `confirmation_window`=60 | yes |
| `predictive-maintenance` | `cog-predictive-maintenance` | 1.0.0 | building | Predictive Maintenance. Vibration harmonic analyzer for rotating equipment. Tracks F1 / 2×F1 / high-order / sideband energy to score degradation severity | `interval`=1, `baseline_mins`=5, `severity_warn`=0.4, `severity_alarm`=0.7 | yes |
| `prompt-shield` | `cog-prompt-shield` | 1.2.0 | security | Prompt Shield. Blocks signal replay and injection attacks on the seed | `interval`=2 | yes |
| `psycho-symbolic` | `cog-psycho-symbolic` | 1.2.0 | developer | Psycho-Symbolic. Reasons over knowledge graphs with multiple styles | `interval`=10 | yes |
| `quantum-coherence` | `cog-quantum-coherence` | 1.2.0 | developer | Quantum Coherence. Quantum-inspired model for advanced signal states | `interval`=10 | yes |
| `queue-length` | `cog-queue-length` | 1.2.0 | retail | Queue Length. Estimates line length and wait time | `interval`=5 | yes |
| `rag-local` | `cog-rag-local` | 1.2.0 | ai | Local RAG Engine. Search your documents using AI — runs on the seed | `interval`=10 | yes |
| `rain-detect` | `cog-rain-detect` | 1.2.0 | research | Rain Detection. Detects when rain starts, stops, and how heavy it is | `interval`=30 | yes |
| `respiratory-distress` | `cog-respiratory-distress` | 1.2.0 | health | Respiratory Distress. Alerts when breathing becomes labored or dangerously fast | `interval`=5 | yes |
| `ruview-densepose` | `cog-ruview-densepose` | 1.2.0 | research | RuView WiFi DensePose. Full body pose tracking from WiFi — no cameras needed | `interval`=1 | yes |
| `seizure-detect` | `cog-seizure-detect` | 1.2.0 | health | Seizure Detection. Recognizes seizures and sends immediate alerts | `interval`=3 | yes |
| `self-healing-mesh` | `cog-self-healing-mesh` | 1.2.0 | developer | Self-Healing Mesh. Keeps sensor mesh running even when nodes drop out | `interval`=10 | yes |
| `shelf-engagement` | `cog-shelf-engagement` | 1.2.0 | retail | Shelf Engagement. Detects when customers interact with products | `interval`=5 | yes |
| `sleep-apnea` | `cog-sleep-apnea` | 1.2.0 | health | Sleep Apnea Detector. Detects when someone stops breathing during sleep | `interval`=5 | yes |
| `slip-fall-zone` | `cog-slip-fall-zone` | 1.0.0 | industrial | Slip / Wet-Floor Zone. Pre-fall risk detector. Fires when motion-variance drop, splash audio, and optional cautious-gait CSI all signal elevated slip risk | `interval`=1, `motion_drop_z`=1.5, `splash_z`=3.0, `cooldown`=600, `ruview_mode`=False | yes |
| `smoke-fire` | `cog-smoke-fire` | 1.0.0 | building | Smoke / Fire Detection. Multi-signal smoke and fire detector. Fuses acoustic crackle, thermal drift proxy, and optional ruview CSI plume signature. Not a UL-listed replacement for code-required smoke alarms | `interval`=1, `crackle_z`=2.5, `thermal_drift_z`=1.5, `cooldown`=60, `ruview_mode`=False | yes |
| `snore-monitor` | `cog-snore-monitor` | 1.0.0 | health | Snore Monitor. Periodic low-band energy tracker for sleep-quality / apnea-risk trending. Companion to sleep-apnea cog | `interval`=1, `burst_z`=2.0, `minimum_rate_hz`=1.5, `maximum_rate_hz`=4.0 | yes |
| `sound-classifier` | `cog-sound-classifier` | 1.2.0 | research | Sound Classifier. Identify sounds like glass break, alarm, or baby cry | `interval`=5 | yes |
| `sparse-recovery` | `cog-sparse-recovery` | 1.2.0 | signal | Sparse Recovery. Recovers missing signal data from partial readings | `interval`=10 | yes |
| `spiking-tracker` | `cog-spiking-tracker` | 1.2.0 | ai | Spiking Tracker. Brain-inspired tracker that runs on tiny hardware | `interval`=10 | yes |
| `structural-vibration` | `cog-structural-vibration` | 1.2.0 | industrial | Structural Vibration. Detects dangerous vibrations in buildings or machines | `interval`=1, `threshold`=50.0 | yes |
| `swarm-backup-restore` | `cog-swarm-backup-restore` | 1.2.0 | swarm | Swarm Backup & Restore. Auto-backup data to other seeds — one-click restore | `interval`=120, `peer`=169.254.42.1, `mode`=backup | yes |
| `swarm-cluster-monitor` | `cog-swarm-cluster-monitor` | 1.2.0 | swarm | Cluster Health Monitor. Live dashboard of every seed's health and status | `interval`=15, `peers`= | yes |
| `swarm-consensus` | `cog-swarm-consensus` | 1.2.0 | swarm | Swarm Consensus. Seeds vote before making critical changes together | `interval`=60, `peers`=, `propose`= | yes |
| `swarm-delta-sync` | `cog-swarm-delta-sync` | 1.2.0 | swarm | Swarm Delta Sync. Auto-sync data between seeds — only sends changes | `interval`=60, `peer`=169.254.42.1 | yes |
| `swarm-deploy` | `cog-swarm-deploy` | 1.2.0 | swarm | Swarm Deploy. Install or remove cogs on all seeds at once | `peers`=, `install`=, `uninstall`= | yes |
| `swarm-distributed-store` | `cog-swarm-distributed-store` | 1.2.0 | swarm | Distributed Vector Store. Spread data across seeds and search them all at once | `interval`=10, `peers`= | yes |
| `swarm-edge-orchestrator` | `cog-swarm-edge-orchestrator` | 1.2.0 | swarm | Edge Orchestrator. Manage all ESP32 sensor nodes from one place | `interval`=2, `udp_port`=5005 | yes |
| `swarm-load-balancer` | `cog-swarm-load-balancer` | 1.2.0 | swarm | Swarm Load Balancer. Spread queries across seeds so no single one overloads | `interval`=5, `peers`= | yes |
| `swarm-mesh-manager` | `cog-swarm-mesh-manager` | 1.2.0 | swarm | Swarm Mesh Manager. Find, connect, and monitor all seeds on your network | `interval`=30 | yes |
| `swarm-mqtt-bridge` | `cog-swarm-mqtt-bridge` | 1.2.0 | swarm | MQTT Bridge. Share events between seeds over MQTT messaging | `interval`=5, `peers`= | yes |
| `swarm-witness-federation` | `cog-swarm-witness-federation` | 1.2.0 | swarm | Witness Chain Federation. Share tamper-proof audit trails across seeds | `interval`=30, `peers`= | yes |
| `table-turnover` | `cog-table-turnover` | 1.2.0 | retail | Table Turnover. Tracks which restaurant tables are free or occupied | `interval`=10 | yes |
| `tailgating` | `cog-tailgating` | 1.2.0 | security | Tailgating Detection. Catches when someone sneaks in behind a badge holder | `interval`=1 | yes |
| `temporal-compress` | `cog-temporal-compress` | 1.2.0 | signal | Temporal Compress. Shrinks old data to save memory without losing meaning | `interval`=10 | yes |
| `temporal-logic` | `cog-temporal-logic` | 1.2.0 | ai | Temporal Logic Guard. Enforces safety rules on live event streams | `interval`=5 | yes |
| `time-crystal` | `cog-time-crystal` | 1.2.0 | research | Time Crystal. Experiments with repeating time-pattern symmetry | `interval`=10 | yes |
| `time-series-forecast` | `cog-time-series-forecast` | 1.2.0 | ai | Time Series Forecast. Predict sensor trends using historical patterns | `interval`=10 | yes |
| `vital-trend` | `cog-vital-trend` | 1.2.0 | health | Vital Trend. Tracks breathing and heart rate trends over weeks | `interval`=10, `breathing_low`=0.1, `breathing_high`=0.5, `hr_low`=0.8, `hr_high`=2.0, `tachypnea_threshold`=30.0, `tachycardia_threshold`=100.0 | yes |
| `water-leak` | `cog-water-leak` | 1.0.0 | building | Water Leak Detection. Persistent low-amplitude hiss + periodic drip acoustic detector with multi-minute persistence gate. Two-stage likely → confirmed | `interval`=2, `hiss_z`=1.5, `persistence`=300 | yes |
| `weapon-detect` | `cog-weapon-detect` | 1.2.0 | security | Weapon Detection. Detects concealed metal objects on a person | `interval`=1 | yes |
