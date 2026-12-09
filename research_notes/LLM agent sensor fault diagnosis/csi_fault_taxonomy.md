# Fault and Anomaly Taxonomy for ESP32 Wi-Fi CSI Sensing Nodes, plus LLM + Wi-Fi/CSI Sensing Survey

Scope note: about 20 tool calls; several source pages (ESP-IDF CSI docs, Ni et al. 2009 full text, Wi-Chat full text) could only be read in part. Source type is labelled throughout: [PR] = peer-reviewed, [PP] = preprint (arXiv), [VD] = vendor documentation or code, [FO] = forum or community (not reviewed). arXiv IDs starting 26xx are 2026 preprints.

## Q1. CSI-specific nuisance factors and faults: causes, signatures, local vs common-cause, detection

### Takeaway
On ESP32 receivers, the main per-node nuisance is **automatic gain control (AGC)**. It acts as a near-global amplitude scale factor per packet. On ESP32 it looks like random noise rather than clean steps, and it can be compensated (Espressif `esp_csi_gain_ctrl`) or removed by per-packet normalisation. The next most important causes are **slow drift of the static channel** (minutes to days; a 52% relative accuracy loss after only 10 minutes on an ESP32-S2) and **environment and multipath changes** (furniture). Most "one node disagrees" causes are *local to one link*: AGC, antenna, the node's own position relative to a person, local multipath, packets from a different transmitter. A few are *common-cause*: AP channel or bandwidth change, AP re-association, traffic-rate changes from the shared transmitter, building-wide temperature. That split is the main tool for diagnosis.

### Cited Findings
**AGC and gain**
- [PP, 2026] Portner, Gringoli, Hollick, Asadi, "Same Signal, Different Story: Demystifying Receiver Effects in Wi-Fi CSI" (arXiv 2605.26836, May 2026). "Dominant cross-device differences arise from Automatic Gain Control." ASUS routers show large, infrequent amplitude steps and Intel NICs smaller, more frequent steps. **ESP32 and QCA gain changes look almost random and are indistinguishable from noise** — [arXiv 2605.26836](https://arxiv.org/html/2605.26836)
- Same paper: AGC acts roughly as one global amplitude factor across subcarriers. ℓ1 normalisation per packet recovers up to 75% of the cross-device HAR accuracy loss. RSSI-based rescaling only partly helps because "RSSI is itself receiver-dependent" and coarse — [arXiv 2605.26836](https://arxiv.org/html/2605.26836)
- Same paper, ESP32 noise numbers: amplitude noise SD 0.035–0.037 (two ESP32 units) vs 0.003 for a USRP x310 and 0.013–0.017 for Intel 5300, QCA and ASUS. Phase noise SD up to 0.052 on ESP32. ESP32 deviates more at edge and DC subcarriers, operates only at 20 MHz / 2.4 GHz with a single antenna, and two "identical" ESP32 units differ: ESP1 underperforms ESP2, with 3–5% loss when transferring between ESP units. Without AGC removal, Doppler velocity IQR on ESP32 reached 0.6 m/s — [arXiv 2605.26836](https://arxiv.org/html/2605.26836)
- Same paper: static per-subcarrier amplitude and phase distortion profiles (receiver "fingerprint") are very stable day to day, with cosine similarity 0.99966–0.99998 over 5 days. So the hardware profile itself is not the drift source — [arXiv 2605.26836](https://arxiv.org/html/2605.26836)
- [VD] Espressif component `esp_csi_gain_ctrl`. It records AGC/FFT gain samples to build a baseline, computes a compensation factor from (current gain − baseline), and can force a fixed gain (passing 0/0 restores AGC). Supports ESP32, S2, S3, C3, C5, C6, C61; requires ESP-IDF ≥ 4.4.1 — [Espressif component registry](https://components.espressif.com/components/espressif/esp_csi_gain_ctrl/versions/0.1.5/readme)
- [FO] ESP32 forum: a model that worked on its training batch failed on a later batch from the same hardware, and a reply blames AGC and recommends fixing the AGC value — [esp32.com](https://esp32.com/viewtopic.php?p=149983). [Community project] espectre 2.2.0 locks AGC during a calibration phase to remove AGC-driven amplitude variation (not available on original ESP32/S2) — [release notes](https://newreleases.io/project/github/francescopace/espectre/release/2.2.0)

**Phase offsets (CFO / STO / SFO / CSD)**
- [PP, 2026] Linear phase terms come from sampling time offset, carrier frequency offset and cyclic shift diversity, and are removed with a least-squares linear fit across subcarriers. The paper does not separately treat SFO — [arXiv 2605.26836](https://arxiv.org/html/2605.26836)
- [VD] ESP-IDF: for STBC packets CSI is reported per space-time stream *without* cyclic shift delay, and only the first stream's CSD angle is stored (11 bits, −π..π) — [ESP-IDF Wi-Fi vendor features, ESP32-S3](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/wifi-driver/wifi-vendor-features.html)

**Frame type, bandwidth and channel changes (packet-format faults)**
- [VD] ESP-IDF: CSI is estimated whenever packets are received from the transmitter. The LTF fields present (LLTF, HT-LTF, STBC-HT-LTF) depend on frame type (non-HT, HT, STBC), and the buffer length varies from 128 to 612 bytes by packet type. Subcarrier ordering changes with bandwidth and secondary channel (e.g. LLTF 20 MHz: indices 0..31 then −32..−1; 40 MHz: 0..63 then −64..−1). Metadata `rx_ctrl` carries `sig_mode`, `cwb` (bandwidth), `secondary_channel`, `stbc`, plus RSSI, RF noise floor, receive timestamp and antenna — [ESP-IDF vendor features](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/wifi-driver/wifi-vendor-features.html)
- [VD] ESP32-S3 hardware limitation: when `first_word_invalid` is true, the first 4 bytes of CSI are invalid — [ESP-IDF vendor features](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/wifi-driver/wifi-vendor-features.html)
- [VD] ESP-IDF: a disconnected station receives no packets, and sniffer/promiscuous mode is suggested to collect more CSI — [ESP-IDF vendor features](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/wifi-driver/wifi-vendor-features.html)
- [VD] ESP-CSI repo: CSI quality "depends on the router, such as the location of the router, the supported Wi-Fi protocol." In the broadcast method, "the packet sending device continuously switches channels" — [espressif/esp-csi](https://github.com/espressif/esp-csi)

**Antenna and RSSI**
- [VD] ESP-CSI: "The effect of external IPEX antenna is better than PCB antenna, PCB antenna has directivity." Recommends testing in an unmanned environment because CSI is "very sensitive to environmental changes" — [espressif/esp-csi](https://github.com/espressif/esp-csi)
- [VD] Espressif: "RSSI is sensitive to multipath effects, interference, and noise," and only gives power, not channel detail — [ESP-CSI Wireless indicators doc](https://github.com/espressif/esp-csi/blob/master/docs/en/Wireless-indicators-CSI-and-RSSI.md)

**Temporal drift of the static channel (ESP32-specific numbers)**
- [PR, IPIN 2023] Matey-Sanz, Torres-Sospedra, Moreira, "Temporal Stability on HAR based on Wi-Fi CSI" (router TX → SparkFun ESP32-S2 RX). A CNN at about 88% (10-fold CV) dropped to 40.38% accuracy on data 10 min later (52.57% relative drop), 39.22% at 30 min (53.94%), and 22.45% at 90 min (73.64%). The authors cite prior ESP32 work assuming that CSI changes with temperature and interference — [IPIN 2023 PDF](https://repositorium.uminho.pt/server/api/core/bitstreams/133497d4-c128-4f86-8e05-d0eb8893ad78/content) (DOI 10.1109/IPIN57070.2023.10332214)
- [PR, 2025] Brunello, Montanari, Montoliu, Moreira, Saccomanno, Sansano-Sansano, Torres-Sospedra, "Time matters: Empirical insights into the limits and challenges of temporal generalization in CSI-based Wi-Fi sensing," *Internet of Things* (Elsevier) 101634, DOI 10.1016/j.iot.2025.101634. Companion dataset: an ESP32-S2 sniffer for the positioning set, and a temporal-stability set of 5,769,240 CSI samples over more than 3 weeks in a 30 m² lab (workdays, weekends, holidays) with outdoor temperature from a weather station. I could not get the paper's degradation numbers or the hardware for the temporal set — [Zenodo 14212401](https://zenodo.org/records/14212401)

**Environment and multipath changes (furniture, doors)**
- [PR] Anti-Fall (Wang et al.; arXiv 1507.01057, published IEEE TMC). Moving a sofa raised the false-positive rate from 9% to 34% and cut detection from 83% to 76%. Opening doors or switching lights had little effect — [arXiv 1507.01057](https://arxiv.org/pdf/1507.01057)
- [PR, 2024, TU Chemnitz] Environmental "microchanges" study: CSI differed between nights in the same office with no furniture moved. Small temperature and humidity shifts are listed as candidate causes — [TU Chemnitz PDF](https://tu-chemnitz.de/informatik/CAS/publications/pdfs/Environmental2024.pdf)
- [PR, 2021] RISE (Zhai et al.): moving or adding furniture shifts the multipath distribution (data drift). Proposes classification with rejection to flag drift at deployment — [White Rose PDF](https://eprints.whiterose.ac.uk/177285/6/main.pdf)

**Cross-device and self-calibration**
- [PP, 2026] OpenCSI (arXiv 2607.26665): a self-calibration layer that normalises CSI per link across heterogeneous ESP32-S3/C3/C6 mesh nodes so models transfer across rooms — [arXiv 2607.26665](https://arxiv.org/pdf/2607.26665)

### Fault table (synthesis; each row draws on the sources above unless marked *inference*)

| # | Cause | Signature in data (amplitude / RSSI / noise floor / packet rate / metadata) | Local or common-cause? | Detection hint |
|---|---|---|---|---|
| 1 | AGC gain change | Near-uniform scale jump across all subcarriers. On ESP32 it is noise-like jitter rather than clean steps. RSSI may barely move. Logged AGC/FFT gain changes | Local (each receiver has its own AGC) | Log gain via `esp_csi_gain_ctrl` and compensate or force a fixed gain. Compare raw vs ℓ1-normalised amplitude: if the disagreement disappears after normalisation, it was gain |
| 2 | Channel or bandwidth or frame-format change | CSI length changes (128–612 B), subcarrier count or order shift, `cwb` / `secondary_channel` / `sig_mode` / `stbc` change, discontinuity in the amplitude profile | Common-cause if the AP changed channel (all nodes on that AP). Local if one node's config or traffic source differs | Assert on `rx_ctrl` fields and CSI length per packet. Reject or segment on any change |
| 3 | Router re-association / disconnect | Gap in packets (STA receives nothing while disconnected), then new baseline. Possible channel change | Common if the AP rebooted; local if only one node dropped | Packet-gap detector plus Wi-Fi event log on the node (*inference*) |
| 4 | Packet-rate change / traffic burst | Rate jumps or bursts. Windowed variance and Doppler features change because sampling is non-uniform | Common if driven by the shared transmitter; local if one node's sniffer filter or CPU load differs | Track inter-arrival times per node and compare across nodes. Resample to a fixed rate before features (*inference*) |
| 5 | Mixed transmitters (frames from other devices) | Bimodal amplitude profile and RSSI, alternating per packet. Different source MAC | Local (depends on each node's filter and position) | Filter by source MAC. Cluster per-packet profiles and flag more than one cluster when the room is static (*inference*; ESP-IDF only says CSI comes from any received packet) |
| 6 | Antenna disconnected, weak or misoriented | Persistently low RSSI, low SNR (RSSI near noise floor), higher amplitude variance, edge/DC subcarrier distortion. PCB antennas are directional | Local | RSSI − noise-floor margin vs node history and peers. Sudden RSSI step at constant room state |
| 7 | Phase offsets (CFO/STO/SFO, CSD) | Random linear phase slope or offset per packet. Raw phase is unusable | Every receiver has them, but they are independent per link, so they do not cause *systematic* disagreement unless one node skips sanitisation | Linear-fit removal; check residual phase variance per node |
| 8 | Static-channel drift (time, temperature, humidity, unknown) | Slow baseline amplitude drift over minutes to days. Classifier accuracy collapses (52% relative drop at 10 min on ESP32-S2) | Partly common (room temperature), partly local (per-link multipath sensitivity) | Rolling baseline / drift detector. Correlate with temperature log. Check whether all nodes drift together |
| 9 | Furniture or door moved | Step change in the static profile on affected links, then a new stable level. Higher false-positive rate (sofa move: 9%→34%) | Usually affects a subset of links (those whose paths cross the object) | Step followed by stable plateau, with no motion energy afterwards → re-baseline. Distinguish from a person (who keeps producing motion variance) |
| 10 | Fan or other moving object | Persistent periodic or high-variance motion signature with no human-like pattern | Local to links near the object | Spectral peak at a constant frequency; persists when room known empty (*inference*) |
| 11 | Person near only one link (Fresnel-zone effect) | Strong variance on one link only; others quiet | Local but *legitimate* | Not a fault. Check geometry and whether the "anomaly" moves between links as the person moves (*inference*; no Fresnel source fetched) |
| 12 | Unit-to-unit hardware variation | Different noise level and subcarrier distortion between "identical" ESP32s (amplitude SD 0.035 vs 0.037; ESP1 worse than ESP2) | Local, persistent | Per-node calibration profile. The profile is stable day to day (cos sim >0.9996), so deviation from it is meaningful |
| 13 | ESP32-S3 first-word invalid / firmware artefacts | Garbage in the first 4 bytes (first subcarriers) | Local to S3 nodes | Honour the `first_word_invalid` flag |

### Inferences
- For the "one of 3–4 nodes disagrees" problem, a useful first split is: (a) metadata-visible causes (rows 2, 3, 4, 5, 13), checked deterministically from `rx_ctrl`, CSI length, MAC and packet timing; (b) gain and antenna causes (1, 6), checked from RSSI, noise floor and AGC logs; (c) physical-environment causes (8–11), which need temporal shape (step vs drift vs periodic) and cross-node correlation; (d) security causes (Q3).
- Because ESP32 AGC looks like noise rather than steps, step detectors may miss it. Logging gain directly is more reliable than inferring it.
- A person standing near one link (row 11) is the main *legitimate* reason for single-node disagreement. A diagnosis agent must not label it a fault.

### Gaps
- I could not read the full ESP-IDF CSI configuration text (`channel_filter_en`, `manu_scale`, `shift`, `ltf_merge_en`). Their effect on amplitude scaling is unverified.
- No source found quantifying CSI drift per °C on ESP32, or SFO/CFO magnitudes for ESP32 specifically.
- No fetched source quantifies packet-rate effects, mixed-transmitter contamination or Fresnel-zone single-link effects on ESP32. Rows 4, 5, 10, 11 are partly inference.
- I did not fetch "Time matters" degradation numbers, RuView issues or ESP-CSI GitHub issues.

## Q2. General sensor-fault taxonomies mapped to CSI nodes

### Takeaway
The classic data-centric fault classes are SHORT/spike, NOISE, CONSTANT/stuck-at, plus drift and calibration offset (Ni et al. 2009; Sharma et al. 2010). Each maps cleanly onto CSI node behaviour, and their simple rule-based detectors (window SD, rate of change, SD = 0) port directly to CSI streams. Prevalence in real deployments varies by more than three orders of magnitude between datasets.

### Cited Findings
- [PR] Ni et al., "Sensor network data fault types," *ACM Transactions on Sensor Networks* 5(3), 2009, DOI 10.1145/1525856.1525863. Gives a unified taxonomy with real deployment examples; fault types include outliers, stuck-at, calibration errors and excessive noise — [eScholarship](https://escholarship.org/uc/item/1rb4285n); [academia.edu copy](https://www.academia.edu/79115196/Sensor_network_data_fault_types). (Definitions come from secondary snippets: outlier = isolated out-of-range reading; stuck-at = near-zero variation for longer than expected. Full text not read.)
- [PR] Sharma, Golubchik, Govindan, "Sensor faults: Detection methods and prevalence in real-world datasets," *ACM TOSN* 2010 — [PDF](https://qed.usc.edu/papers/SharmaGG10.pdf):
  - Definitions: **CONSTANT** = constant value for many successive samples, very high or low vs the expected range; **SHORT** = sharp change between two successive points; **NOISE** = variance increases over many successive samples. SHORT/NOISE follow Ramanathan et al. 2006.
  - Causes: damaged sensors, short circuits, **low battery (→ NOISE + CONSTANT)**, calibration errors (constant offset), and software errors in communication and logging (→ SHORT).
  - Detectors: NOISE rule = window SD above threshold; CONSTANT = window SD = 0; SHORT rule = rate of change above threshold; plus estimation (LLSE across correlated sensors), time-series forecasting (ARIMA) and learning (HMM) methods. Rule-based catches more SHORT faults; estimation is intermediate; time-series catches low-intensity SHORT but with high false positives.
  - Prevalence: under 0.01% of samples faulty in one 6-month dataset vs close to 20% in a 3-month dataset; in one dataset 15–35% of samples were affected by NOISE + CONSTANT across nodes; SHORT faults about once in two days in one dataset.

### Mapping to CSI nodes (synthesis)
| Classic class | CSI-node manifestation |
|---|---|
| SHORT / outlier | Single-packet spikes: AGC jump on one packet, corrupted packet, wrong-format packet (HT vs non-HT), packet from a foreign transmitter, invalid first word on S3 |
| NOISE | Low SNR from a weak or disconnected antenna, interference, brown-out or low supply voltage, fan or moving object near one link |
| CONSTANT / stuck-at | Firmware hang re-sending the last CSI frame, buffer not refreshing, node replaying old data; zero variance while peers show motion |
| Drift | Static-channel drift (temperature, time), slow AGC baseline drift |
| Calibration / offset | Per-unit hardware distortion profile, antenna orientation, gain offset vs peers, stale baseline after furniture move |
| Byzantine / malicious | Compromised node sending plausible but false CSI/presence (see Q3) |

### Inferences
- Sharma et al.'s "estimation" detector, which predicts one sensor from correlated neighbours, is the natural fit for a 3–4 node room. But correlation between CSI links is lower than between, say, co-located temperature sensors, so residual thresholds must be learned per room.
- The CONSTANT detector (window SD = 0) is a cheap, strong test for a frozen or replaying ESP32: real CSI amplitude never has zero variance (noise SD ≈ 0.035 per [arXiv 2605.26836](https://arxiv.org/html/2605.26836)).

### Gaps
- I did not read the Ni et al. 2009 full text, so its exact sub-categories (e.g. "data-centric vs system-centric" views) are not quoted here.

## Q3. Security-related abnormalities: replay, injection, spoofing, compromised node

### Takeaway
Attacks on Wi-Fi sensing fall into physical/signal-layer spoofing (transmit-power manipulation, preamble/pilot perturbation, full-duplex or metasurface "physical deepfakes") and algorithmic adversarial perturbations. Several attacks reach 90%+ success on commodity hardware. Detecting an authenticated-but-compromised node comes from the WSN literature on malicious data injection and Byzantine sensors, which relies on cross-node consistency. Detection gets hard when compromised nodes collude or imitate plausible failures.

### Cited Findings
- [PR, 2025] Wi-Spoof (*Journal of Information Security and Applications*, Elsevier): manipulates Wi-Fi transmit power with a pseudo-PWM scheme to inject controlled adversarial CSI. Achieved **93% targeted-misclassification success** on a SOTA HAR system with commodity hardware — [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2214212625000894)
- [PR, ACM MobiCom 2024] "Practical Adversarial Attack on WiFi Sensing Through Unnoticeable Communication Packet Perturbation": perturbs packet preamble/pilots at the transmitter to shift receiver CSI without disrupting communication. Evaluated on HAR and user authentication with 35 participants — [ACM DL](https://dl.acm.org/doi/10.1145/3636534.3649367)
- [PP] Over-the-air adversarial attacks on CSI-fingerprinting localisation (FooLoc line) — [arXiv 2301.03760](https://arxiv.org/pdf/2301.03760). WiAdv gesture spoofing with full-duplex radios is cited in [arXiv 2511.20456](https://arxiv.org/pdf/2511.20456)
- [PP, 2026] Metasurface-based "physical deepfakes" spoof wireless sensing independently of the features the model uses — [arXiv 2611.32386](https://arxiv.org/pdf/2611.32386)
- [PP, 2025] "Towards Trustworthy Wi-Fi CSI-based Sensing" groups threats into inference attacks, signal-injection attacks and digital/adversarial perturbations — [arXiv 2511.20456](https://arxiv.org/pdf/2511.20456)
- [PP] Surveys: "RF Sensing Security and Malicious Exploitation" ([arXiv 2504.10969](https://arxiv.org/html/2504.10969v1)); "A Survey of Wireless Sensing Security from a Role-Based View: Victim, Weapon, and Shield" ([arXiv 2412.03064](https://arxiv.org/pdf/2412.03064)). Spoofing targets physical and signal layers; adversarial attacks target the algorithmic layer.
- [PR] Illiano & Lupu, "Detecting Malicious Data Injections in Wireless Sensor Networks: A Survey" (ACM Computing Surveys, 2015). Detection is harder when sensors collude and mimic plausible failures — [Imperial Spiral](https://spiral.imperial.ac.uk/entities/publication/5ab44d91-c262-4a52-b844-c47bd26a303e)
- [PR, Sensors 2023] Collusive false-data-injection diagnosis among adjacent compromised sensors, framed as a diagnosis problem — [PMC10346937](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10346937/)
- [PP] Byzantine data falsification in distributed detection, with reputation-based mitigation — [arXiv 1410.5904](https://arxiv.org/pdf/1410.5904); Byzantine attacks in cooperative spectrum sensing survey — [arXiv 1504.01185](https://arxiv.org/pdf/1504.01185)

### Security fault rows (synthesis / inference)
| Cause | Signature | Local or common | Detection hint |
|---|---|---|---|
| Replay of old CSI/reports | Valid-looking data uncorrelated with peers' current motion; repeated sequence numbers or timestamps; possibly exact repeats (CONSTANT-like periodicity) | Local (one node) | Nonces, monotonic counters, signed timestamps; cross-correlate with peers; look for exact duplicate windows |
| Fabricated data injection from a compromised node (authenticated) | Plausible statistics but inconsistent with peers and with physical constraints (e.g. motion on only that node for long periods, RSSI inconsistent with CSI energy) | Local | Cross-node consistency or estimation residual; metadata consistency (RSSI, noise floor, rate vs CSI); reputation over time |
| RF spoofing (power modulation, preamble perturbation, external transmitter) | Abnormal per-packet power or AGC modulation patterns, unusual source MAC or transmitter fingerprint, or energy on links near an attacker | May hit one or several links depending on geometry | Transmitter fingerprinting, AGC and RSSI pattern analysis, MAC filtering; physical attacks can make the data look real |
| Jamming / interference | Raised noise floor, packet loss, lower rate | Often common to nearby nodes | Noise-floor and loss correlation across nodes |

### Inferences
- With only 3–4 nodes, Byzantine-tolerance bounds (e.g. 2k+1 connectivity to identify k Byzantine nodes, per a NIDS source in the search results that I did not verify) leave room for at most one malicious node, and only if the others are trusted and correlated.
- A compromised but authenticated node is the hardest case. Metadata consistency (data vs node's own RSSI, noise floor, gain, packet timing) is one of few signals the node must fake consistently.

### Gaps
- I found no paper specifically on replay or false-data attacks against *networks of ESP32 CSI sensing nodes* (as opposed to attacks on the RF channel or ML model).

## Q4. LLMs applied to Wi-Fi/CSI sensing (2023–2026)

### Takeaway
LLM + CSI work is small and recent (2025–2026). It targets zero-shot or few-shot HAR, cross-domain adaptation and interpretability: LLMs reading CSI-derived descriptions, adapters that map CSI to language-model tokens, and LLMs acting as planners over deterministic signal-processing tools. **I found no paper using an LLM to diagnose sensor faults or abnormal nodes in Wi-Fi sensing.** This looks like an open gap the project could fill.

### Cited Findings
- [PP → PR] **Wi-Chat**, Zhang, Ren, Yuan, Zhang, Shen. arXiv 2502.12421 (Feb 2025); an ACM DL entry exists (DOI 10.1145/3742460.3742979), which search snippets attribute to MobiSys '25, likely a workshop or companion proceedings (not verified). Raw CSI plus Wi-Fi sensing physical principles go in the prompt, and the LLM infers activities zero-shot. A survey describes it as giving GPT-4o natural-language descriptions of signal patterns for walking, falling, no-event and breathing. Snippets say supervised CNNs reach about 98% but cannot work zero-shot; the authors list latency and long, high-frequency sequences as open challenges — [arXiv](https://arxiv.org/abs/2502.12421); [ACM DL](https://dl.acm.org/doi/10.1145/3742460.3742979); [generalizability survey, arXiv 2503.08008](https://arxiv.org/html/2503.08008v2)
- [PP, 2026] **WirelessSenseLLM** (arXiv 2605.14070): zero-shot human motion understanding from unsegmented CSI via a CSI-to-language adapter trained with synchronised video and a fine-tuned Vicuna-7B — [arXiv](https://arxiv.org/html/2605.14070)
- [PP, 2026] **CSI-Agent** (arXiv 2609.31990): an LLM acts as a *planner* for few-shot cross-domain adaptation. Deterministic tools do the signal processing, the LLM does not classify CSI directly, and main experiments use Qwen3.5-9B. This is the closest architectural match to "edge hub + LLM agent" — [arXiv](https://arxiv.org/html/2609.31990v1)
- [PR, IEEE CHASE 2026] "Uncertainty Aware and Scalable WiFi CSI Sensing with Large Language Models": functional data analysis features plus a lightweight LLM backbone with uncertainty awareness, for activity and identity recognition — [IEEE CSDL](https://www.computer.org/csdl/proceedings-article/chase/2026/075200a230/2joOCmdatq0)
- [PP, 2024] **WirelessLLM** (arXiv 2405.17053): an agenda paper on empowering LLMs for wireless intelligence — [arXiv](https://arxiv.org/pdf/2405.17053)
- [PP, 2025] "Generative AI Meets Wireless Sensing: Towards Wireless Foundation Model" (arXiv 2509.15258) notes the approach of tokenising CSI into a "wireless language" for LLMs — [arXiv](https://arxiv.org/pdf/2509.15258)
- Related foundation-model (non-LLM) work: CSI-JEPA ([arXiv 2605.14171](https://arxiv.org/pdf/2605.14171)); zero-shot cross-domain foundation-model evaluation ([arXiv 2511.18792](https://arxiv.org/pdf/2511.18792)). Paper list: [NTUMARS Awesome-WiFi-CSI-Sensing](https://github.com/NTUMARS/Awesome-WiFi-CSI-Sensing)
- [PP, 2025] LLMs for wireless *network management* survey (not sensing) — [arXiv 2509.05946](https://arxiv.org/pdf/2509.05946)

### Inferences
- The CSI-Agent pattern (LLM plans and explains; deterministic tools compute features, AGC/metadata checks and cross-node residuals) fits a fault-explanation agent better than Wi-Chat-style raw-CSI prompting. Wi-Chat's authors themselves report latency and long sequences as challenges.
- Uncertainty awareness (CHASE 2026) is relevant: the agent should be able to say "insufficient evidence" between, e.g., a person near one link and a faulty antenna.

### Gaps
- I found no LLM paper on fault, abnormality or root-cause diagnosis for Wi-Fi sensing nodes. Search was limited (about 2 queries), so related work in generic IoT/LLM anomaly explanation was not covered here.
- Quantitative zero-shot accuracies for Wi-Chat and WirelessSenseLLM were not extracted (full texts not read).

## Q5. Documented ESP32 CSI stability problems, with numbers

### Takeaway
The best numbers: a 52.6% / 53.9% / 73.6% relative accuracy drop at 10 / 30 / 90 minutes on ESP32-S2 (IPIN 2023). ESP32 amplitude noise SD ≈ 0.035–0.037, roughly 10× a USRP and 2–3× Intel/QCA/ASUS. ESP32 AGC is noise-like. Two identical ESP32s are measurably different. Per-receiver static distortion profiles are stable over 5 days. A 3-week ESP32-S2 temporal-stability dataset ("Time matters", IoT journal 2025) is available for drift experiments.

### Cited Findings
- 10-fold CV ≈ 88% → 40.38% (10 min later), 39.22% (30 min), 22.45% (90 min); router TX, ESP32-S2 RX — [Matey-Sanz et al., IPIN 2023](https://repositorium.uminho.pt/server/api/core/bitstreams/133497d4-c128-4f86-8e05-d0eb8893ad78/content)
- Amplitude SD ESP1 0.035, ESP2 0.037 (x310 0.003, ax210 0.004, iwl5300 0.013, qca 0.015, asus 0.015–0.017). Phase SD up to 0.052. AGC noise-like. Without preprocessing, a model trained on x310 dropped to 20% accuracy on ESP1 — [arXiv 2605.26836](https://arxiv.org/html/2605.26836)
- Dataset: 5,769,240 samples over more than 3 weeks with temperature log — [Zenodo 14212401 / Brunello et al. 2025](https://zenodo.org/records/14212401)
- [FO] Same-hardware train/test failure attributed to AGC — [esp32.com](https://esp32.com/viewtopic.php?p=149983)
- [Thesis, TU Wien 2025] Strohmayer, "WiFi-Based Person-Centric Sensing" (ESP32-based work) surfaced in search but was not read — [repositUM](https://repositum.tuwien.at/bitstream/20.500.12708/222429/1/Strohmayer%20Julian%20-%202025%20-%20WiFi-Based%20Person-Centric%20Sensing.pdf)

### Inferences
- Since accuracy collapses within 10 minutes on ESP32, "node disagrees with peers" should be judged on short rolling baselines and cross-node relations, not against a fixed calibration taken hours earlier.

### Gaps
- "Time matters" quantitative findings, RuView issues and ESP-CSI GitHub issue threads were not retrieved.
- No numbers found on ESP32 CSI packet-loss rates or temperature-induced drift per °C.
