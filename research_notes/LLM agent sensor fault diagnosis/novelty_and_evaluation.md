# LLM agent for multi-node Wi-Fi CSI sensor fault vs real-event diagnosis: novelty and evaluation

Scope: 3-4 ESP32-S3 CSI nodes, authenticated per-interval summaries to an edge hub (Cognitum Seed, Pi Zero 2 W class). The hub holds a disagreeing node's reading and waits for corroboration over later intervals. An LLM explains the likely cause (real localized person, interference, stale/replay, hardware fault, drift, compromised node) and may abstain.

Search date: 2026-12-06. About 16 web searches and fetches (WebSearch "extended" mode covers general web plus arXiv; Google Scholar and Semantic Scholar were not queried directly). Treat "not found" as "not found in this search", not as proof of absence. arXiv IDs 26xx.xxxxx are 2026 preprints. All arXiv items below are preprints unless marked peer-reviewed.

## Q1. Has this combination been published? Closest prior work and how ours differs

### Takeaway
No paper was found that combines (i) an LLM diagnosing node faults vs real events in a multi-node Wi-Fi/CSI sensing system, (ii) a hold-and-corroborate decision over intervals, (iii) an agent choosing extra sensing actions, and (iv) live low-cost CSI hardware. Each piece exists separately: classic WSN event-vs-fault work is 20+ years old, LLM fault explanation exists in industrial and network operations, LLM agents exist for CSI activity sensing and RF spectrum sensing, and acquire/hand-off/abstain policies exist for IoT without LLMs. The novelty is the combination and the setting, not any single mechanism. The paper must say this plainly.

### Cited Findings

(a) LLM-based fault/anomaly diagnosis for multi-node wireless or Wi-Fi sensing
- A search for "LLM sensor fault diagnosis wireless sensor network" returned only non-LLM methods: belief rule bases, random forests, decision trees, HMM plus neural network ensembles, extremely randomized trees. Faults covered include gain, offset, spike, data loss, out-of-bounds and stuck-at. — [BRB power set, PMC9557909](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9557909/); [Random forest WSN, PMC6480196](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6480196/); [HMM ensemble, PMC7038388](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7038388/)
- **Closest Wi-Fi + LLM + fault work, but about the network, not sensing:** "Toward Realistic Wi-Fi Fault Diagnosis: A Multi-Modal Benchmark" (Zhang, Deng, Li, Zhao, Tang, Kato). arXiv preprint 2605.22008, v1 21 May 2026, v2 25 Nov 2026, no venue listed. Campus Wi-Fi testbed with automated fault injection and over 10,000 fault samples. It evaluates LLM-based diagnosis and checks whether the LLM's analyses agree with the actual network conditions. It covers network operations and maintenance faults, not CSI sensing nodes. — [arXiv 2605.22008](https://arxiv.org/abs/2605.22008)
- **LLMs for CSI sensing (activity recognition, not faults):** Wi-Chat (arXiv 2502.12421, Feb 2025) prompts an LLM with CSI plus a description of the physics and gets chain-of-thought justifications for activity labels. — [Wi-Chat](https://www.alphaxiv.org/abs/2502.12421). WirelessSenseLLM (arXiv 2605.14070, 2026) handles zero-shot activity understanding on unsegmented CSI streams. — [arXiv 2605.14070](https://arxiv.org/pdf/2605.14070)
- **CSI-Agent** (Zhao, Liu, Wang). arXiv 2609.31990, 25 Sep 2026, submitted to INFOCOM, not yet accepted. An LLM planner reads structured diagnostics and decides per class whether to keep a default or invoke a specialised adaptation action, with deterministic verification. Evaluated on four public datasets under 1-shot cross-domain splits, with about 16% Macro-F1 gain reported. It covers domain adaptation only: no sensor faults, no multi-node disagreement, no abstention, no hardware named. — [arXiv 2609.31990](https://arxiv.org/abs/2609.31990)
- **LLM fault explanation in other domains:**
  - Nuclear/industrial: an LLM agent explains a physics-based diagnostic tool's (PRO-AID) fault calls and can query sensor history. — [arXiv 2402.06695](https://arxiv.org/html/2402.06695v1); [NEI magazine summary](https://www.neimagazine.com/analysis/llms-and-fault-diagnosis/)
  - Production networks: LLM-based failure localization. — [SIGCOMM 2025 paper (peer-reviewed)](https://cs.nju.edu.cn/tianchen/lunwen/2025/sigcomm25-chenxu.pdf)
  - AgentRCA (arXiv 2607.22385, 2026): a digital twin trained only on normal data plus a tool-using LLM that weighs competing fault hypotheses. The authors warn that a mischaracterised transient spike or a failed sensor can make the agent confidently deduce a plausible but incorrect root cause. — [arXiv 2607.22385](https://arxiv.org/html/2607.22385v1)
  - AgenticTwin (arXiv 2608.11679): multi-agent LLM with a digital twin for anomaly diagnosis. — [arXiv 2608.11679](https://arxiv.org/pdf/2608.11679)
- **LLM measurement credibility:** "LLM-Guided Measurement Credibility Correction" (Zong, Jia, He). arXiv 2607.06111, 7 Jul 2026. The LLM turns process documents into semantics used to cross-check measurements against independent references and correct local conflicts. Industrial soft sensing, measured by MAE; this is not an event-vs-fault classification. — [arXiv 2607.06111](https://arxiv.org/abs/2607.06111)
- **Classic non-LLM event-vs-fault disambiguation (the core logic of this project):**
  - Krishnamachari and Iyengar, "Distributed Bayesian Algorithms for Fault-Tolerant Event Region Detection in Wireless Sensor Networks", IEEE Trans. Computers 2004, peer-reviewed. Uses neighbour spatial correlation and reports reducing measurement faults by 85-95% for fault rates up to 10%. — [USC PDF](https://ceng.usc.edu/~bkrishna/research/papers/KrishnamachariIyengarBayesianEventDetectionTC03.pdf)
  - Ding/Cheng et al., INFOCOM 2005, peer-reviewed: "by exploring the correlation among neighboring sensors, our work can tell faulty sensors from event sensors". — [GWU PDF](https://www2.seas.gwu.edu/~cheng/Publications/Conferences/Boundary-INFOCOM2005.pdf)
  - Later extensions add spatio-temporal correlation, which is the nearest classic analogue to hold-and-corroborate. — [KSII 2015](https://koreascience.kr/article/JAKO201536553238872.pdf); [SAGE 2014](https://journals.sagepub.com/doi/10.1155/2014/632397)
  - An IoT outlier survey states the core ambiguity directly: "the detected outlier can be a result of the occurrence of an actual event". — [ResearchGate survey](https://www.researchgate.net/publication/340067841_Detecting_Sensor_Faults_Anomalies_and_Outliers_in_the_Internet_of_Things_A_Survey_on_the_Challenges_and_Solutions)

(b) Deferred / hold-and-corroborate plus an LLM explainer
- Not found. The closest is a 2026 manufacturing framework (Springer, Int J Adv Manuf Technol, peer-reviewed). It keeps the LLM diagnosis and a deterministic verifier separate and sends disagreements to human review. It does not defer over time intervals. — [Springer 2026](https://link.springer.com/article/10.1007/s00170-026-19043-z)

(c) Agents choosing extra sensing actions for disambiguation
- Guo et al., arXiv 2610.35344, 26 Oct 2026, preprint. IoT sensing agents choose between accept, request a sensor to reacquire data, or hand off, using a calibrated risk/cost utility, under seven degradation conditions including sensor faults and communication loss. Unsafe acceptance fell from 33.0% to 13.8%. It uses **no LLM**, no Wi-Fi/CSI, and no multi-node disagreement, and was evaluated on a logistics activity dataset plus a wind-turbine study. — [arXiv 2610.35344](https://arxiv.org/abs/2610.35344)
- RF-Agent (Zhang, ..., Debbah). arXiv 2610.05485, 4 Oct 2026, preprint. A hierarchical language-agent for active spectrum sensing with acquisition bounds. Reports joint success of 66.6% vs 9.17% for direct-action control at budget three, and 12.3% fewer RF acquisitions than an initial-state planner, at higher inference cost. This is spectrum sensing, not CSI fault diagnosis. — [arXiv 2610.05485](https://arxiv.org/abs/2610.05485)
- A survey of IoT foundation models names "active sensing" (querying devices when context is insufficient) as a gap for LLMs. — [arXiv 2506.12263](https://arxiv.org/html/2506.12263v1)
- "Agentic Abstention: Do Agents Know When to Stop Instead of Act?" (NeurIPS 2026, per the author's site; venue not independently verified). — [PDF](https://www.llwang.net/assets/pdf/2026_luo_agenticabstention_neurips.pdf)

(d) Live low-cost CSI hardware
- No academic paper found with LLM fault diagnosis on ESP32 CSI nodes. Community ESP32 CSI work shows these faults are real and common:
  - RuView issue #1440 reports raw-CSI presence at chance (AUC about 0.58) once time-of-day is controlled. — [RuView #1440](https://github.com/ruvnet/RuView/issues/1440)
  - A 3-node ESP32-S3 build had one node scoring a "perfect" 1.0, traced to a roughly 28 dB RSSI shift from re-association, not a person. — [RuView discussion #1416](https://github.com/ruvnet/RuView/discussions/1416)
  - The RuView firmware README warns of false positives from fans, microwaves and neighbouring AP power swings. Its ADR-012 lists clock drift across nodes as a fusion risk. — [RuView firmware](https://github.com/ruvnet/RuView/tree/main/firmware/esp32-csi-node); [ADR-012](https://github.com/ruvnet/RuView/blob/main/docs/adr/ADR-012-esp32-csi-sensor-mesh.md)
  - The XIAO room-presence example already uses "at least two links" voting, which is the majority-vote baseline. — [XIAO_esp-csi](https://github.com/limengdu/XIAO_esp-csi/tree/master/examples/room_presence_detection)
  - "Why Commodity WiFi Sensors Fail at Multi-Person Gait Identification: A Systematic Analysis Using ESP32" (arXiv 2601.02177). — [arXiv 2601.02177](https://arxiv.org/pdf/2601.02177)
  - These are self-reported community threads, not peer-reviewed.
- Security context for the replay / compromised-node classes:
  - Forged "phantom CSI" cut detection rates of wireless liveness systems to 4.4% (video) and 0 (voice). — [NSF PAR 10488196](https://par.nsf.gov/servlets/purl/10488196)
  - Per-transmission PHY tags against replay in 802.11bf sensing (arXiv 2609.33539, 2026). — [arXiv 2609.33539](https://arxiv.org/pdf/2609.33539)
  - Wireless sensing security survey. — [arXiv 2412.03064](https://arxiv.org/pdf/2412.03064)

### Inferences
- A defensible novelty claim, as narrow as it needs to be: "first study, to our knowledge, of an LLM explainer with abstention over authenticated multi-node CSI summaries, where decisions are deferred across intervals for spatial corroboration, evaluated with injected faults on live low-cost hardware against non-LLM baselines." Do not claim novelty for event-vs-fault disambiguation itself (Krishnamachari 2004, Ding 2005) or for deferral (see Q4).
- Reviewers will ask why an LLM is needed when the classic spatial-correlation rule already separates events from faults. The answer has to be empirical (Q2). Plausible LLM-only value: naming the cause (replay vs drift vs missing antenna vs interference) from heterogeneous metadata (sequence numbers, RSSI, timestamps, MAC counters) and explaining it in readable language. Detection itself should probably stay deterministic, an architecture that both the Springer 2026 work and AgentRCA's failure mode support.
- Risk: arXiv is producing many 2026 agentic-sensing preprints (CSI-Agent, RF-Agent, 2610.35344). A close competitor could appear before submission, so re-search right before submitting.

### Gaps
- Google Scholar and Semantic Scholar were not queried directly, and IEEE Xplore/ACM DL full-text search was not done. A non-arXiv workshop paper could have been missed.
- Fault types and metrics of 2605.22008 were not read (abstract only).
- Did not verify whether Wi-Chat or WirelessSenseLLM were later accepted at a venue.
- "Context-Aware LLM Reasoning for Real-Time IoT Anomaly Interpretation" and "Adaptive and Explainable AI Agents ... LLM-Enhanced Contextual Reasoning" (ResearchGate, 2025) appeared in search but were not read. Venue and quality are unknown. — [RG 396651223](https://www.researchgate.net/publication/396651223_Context-Aware_Large_Language_Model_Reasoning_for_Real-Time_IoT_Anomaly_Interpretation); [RG 396250986](https://www.researchgate.net/publication/396250986_Adaptive_and_Explainable_AI_Agents_for_Anomaly_Detection_in_Critical_IoT_Infrastructure_using_LLM-Enhanced_Contextual_Reasoning)

## Q2. What makes the contribution defensible (baselines, does the LLM add anything)

### Takeaway
The LLM has to beat, or add something orthogonal to, strong non-LLM baselines on identical injected faults. Evidence so far is that LLMs are weak raw anomaly detectors and can over-trust the wrong source. The defensible framing is "deterministic detector plus LLM cause attribution and abstention", tested with ablations that show what the LLM adds beyond a fixed rule.

### Cited Findings
- Zhou and Yu, "Can LLMs Understand Time Series Anomalies?", ICLR 2025, peer-reviewed. LLMs catch trivial anomalies, but there is "no evidence" they detect subtle real-world ones. Explicit reasoning prompts did not help. Image input beat text input. Results varied widely across models. Code and prompts are public (Rose-STL-Lab/AnomLLM). — [arXiv 2410.05440](https://arxiv.org/html/2410.05440v3); [ICLR 2025](https://iclr.cc/virtual/2025/poster/30008)
- Contrasting preprint: GPT-4 is competitive with baselines when given in-context examples and chain-of-thought. — [arXiv 2408.03475](https://arxiv.org/html/2408.03475v1)
- AAD-LLM and RAAD-LLM (arXiv 2411.00914, 2503.02800) map LLM output to {0,1} on the SKAB benchmark, an example of scoring an LLM as a detector against standard baselines. — [AAD-LLM](https://arxiv.org/pdf/2411.00914); [RAAD-LLM](https://arxiv.org/html/2503.02800v3)
- "Authority Inversion in LLM-Mediated Ubiquitous Systems" (arXiv 2605.23938, 2026): LLMs can trust user claims over correct sensor data when the two conflict. This failure mode matters directly for a "compromised node" that sends persuasive metadata. — [arXiv 2605.23938](https://arxiv.org/html/2605.23938v1)
- AgentRCA reports confident wrong root causes when a tool mischaracterises a transient or a sensor fails. — [arXiv 2607.22385](https://arxiv.org/html/2607.22385v1)
- "We Need to Rethink Benchmarking in Anomaly Detection" (arXiv 2507.15584) is a general caution on anomaly-detection benchmarks. — [arXiv 2507.15584](https://arxiv.org/pdf/2507.15584)
- Baseline concepts: majority / k-of-n voting, which ESP32 community projects already use ([XIAO_esp-csi](https://github.com/limengdu/XIAO_esp-csi/tree/master/examples/room_presence_detection)); Bayesian neighbour-correlation fault-tolerant event detection ([Krishnamachari & Iyengar 2004](https://ceng.usc.edu/~bkrishna/research/papers/KrishnamachariIyengarBayesianEventDetectionTC03.pdf)); and SPRT/CUSUM sequential tests (citations in Q4).

### Inferences
Baseline ladder. Run all on identical windows and identical injected faults with the same seeds:
1. **B0 instant majority vote** (k-of-n per interval, no hold).
2. **B1 instant single-node threshold** (trust any node).
3. **B2 deterministic hold-and-corroborate rule**: the same deferral logic as the proposed system, but the cause is chosen by a hand-written decision tree over the same summary fields. For example: sequence-number gap or repeated hash means stale/replay; zero variance means stuck; RSSI step means re-association/antenna; slow mean shift means drift; neighbours change within N intervals means real person. **This is the key baseline.** If the LLM does not beat B2 on cause accuracy or calibrated abstention, the LLM adds nothing.
4. **B3 per-node CUSUM or SPRT** on the node score, with a neighbour-corroboration gate (classical sequential detection).
5. **B4 Bayesian neighbour correlation** (Krishnamachari-style) as the classic event-vs-fault baseline.
6. **System S = B2 detector + LLM explainer**, plus ablations: S without deferral, LLM-only without the rule detector, LLM with metadata fields removed, LLM with abstention disabled, and a smaller local model vs an API model.
- Report the LLM's added value separately on (i) detection (expect roughly none over B2/B3) and (ii) cause attribution and abstention quality (where it might help). Run a pre-registered "no-LLM-gain" null test, e.g. McNemar on paired per-episode correctness, S vs B2.
- The proposed agent actions (longer window, re-check a neighbour) need a fixed-policy baseline too: "always wait k intervals" vs "LLM decides when to wait". Report delay vs accuracy curves, not single points.

### Gaps
- Found no published head-to-head of an LLM vs CUSUM/SPRT on multi-node sensor fault attribution. That would be new evidence either way.

## Q3. Credible minimal evaluation: one night vs full study

### Takeaway
Tonight: offline replay of the existing labelled recordings with programmatic fault injection, comparing B0/B2/B3 against S on the same windows, with the LLM blind to labels and injection metadata. Report detection rate, false alarms, delay in intervals, cause accuracy, abstention and unsupported claims, with confidence intervals and honest small-n caveats. Full study: multiple rooms and days, physical faults (antenna removed, node moved, real interference), more participants, pre-registration and held-out sessions.

### Cited Findings
- The repository already has three labelled sessions (`esp32/sessions/{placement1,interleave1,test1}.bin` with `.labels.csv` keypress labels). `offline_eval.py` already replays them in 2-second windows. It calibrates on the first empty period, excludes windows within a margin of label changes, and injects **liar** (authenticated empty-room replay), **stuck** (repeats an old reading) and **dropout**. It reports coverage, error on definite answers, occupied recall, and still-person recall. `simulate_boards.py` and `attack_live.py` replay sessions as live authenticated boards with `--attack`/`--lie-node`. (Local files, inspected 2026-12-06.)
- Fault taxonomy used in WSN literature: gain, offset, spike, data loss, out-of-bounds, stuck-at. — [PMC7038388](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7038388/)
- Real ESP32 confounds to control for: time-of-day confound (AUC fell to about 0.58 when controlled) and RSSI shifts from re-association. — [RuView #1440](https://github.com/ruvnet/RuView/issues/1440); [RuView #1416](https://github.com/ruvnet/RuView/discussions/1416)
- Selective-prediction metrics: coverage vs risk (error on accepted decisions) is the standard pair. — [Geifman & El-Yaniv, NeurIPS 2017, arXiv 1705.08500](https://arxiv.org/abs/1705.08500) (from background knowledge; not fetched this session)
- Wi-Fi fault benchmark practice: check whether LLM diagnostic text agrees with actual conditions, i.e. a reasoning-consistency check, not just a label match. — [arXiv 2605.22008](https://arxiv.org/abs/2605.22008)

### Inferences

**Fault injection design (applied to copies of real summaries, one node at a time, at a random onset interval, seeded):**

| Fault | Injection | Expected signature | Cause label |
|---|---|---|---|
| Real localized person | real label segments where only 1 node changes first and others follow | neighbours corroborate within N intervals | real_person |
| Replay / stale | resend earlier empty-room summary with valid MAC; variant with valid fresh sequence number | old content, timestamp/sequence mismatch or exact repeat | replay_stale |
| Stuck-at | freeze the node's score at its last value | zero variance | hardware/stuck |
| Noise / interference | add Gaussian or bursty noise to one node's score/features | variance up, no neighbour corroboration | interference |
| Drift | linear ramp on baseline over M intervals | slow mean shift | drift |
| Dropout | delete intervals (random and burst) | missing data | dropout/link |
| Authenticated false node | valid key, reports "present" while room empty (or "empty" while occupied) | persistent single-node disagreement, plausible metadata | compromised |
| Antenna missing (full study) | physically remove antenna, or emulate with RSSI drop plus attenuation | RSSI step down, lower SNR | hardware/antenna |

**Ground truth for "real localized person" vs fault:** use keypress labels plus a scripted walk (stand near node k for T s, then walk into the room centre) so that real single-node-first episodes exist with known timing. Faults are only ever injected, so their labels are known by construction. Do not use the system's own output as ground truth.

**Metrics (per episode, then per interval):**
- Fault detection rate (recall on injected-fault episodes) and false alarm rate (fault declared on clean or real-person episodes; real-person episodes flagged as fault are the critical error).
- Detection delay in intervals from onset, as median and 90th percentile.
- Cause accuracy among definite answers (macro-F1 over cause classes), plus a confusion matrix.
- Abstention rate and selective risk (error | answered). Plot the risk-coverage curve if the LLM gives a confidence.
- Unsupported-claim rate: fraction of explanation sentences citing a field/value not present in the input, or contradicting it. Check automatically by matching cited numbers and field names, and hand-audit a random sample.
- Cost: tokens in/out per decision, wall-clock latency (API vs on-Pi), decisions per hour, and cost per day.
- Detection metrics for the baselines too, on the same windows.

**One night (doable with existing data):**
- 3 sessions × 4 nodes × ~7 fault types × several onsets/seeds gives roughly 100-300 injected episodes plus clean episodes. That is enough for 95% Wilson CIs of about ±6-10 points on rates. It is not enough for fine cause-class comparisons. Say so.
- Real localized-person episodes are probably few (whatever the labels contain). Report them separately and do not pool them.
- Run B0, B2, B3 (CUSUM is about 20 lines) and S. Run one LLM at temperature 0, 3 repeats, and report variance.
- Freeze prompts on one session (dev, e.g. placement1) and report only on the others (offline_eval.py already has --dev / --test).

**Full study:**
- ≥3 rooms, ≥5 days each including night/day (the time-of-day confound), ≥5 participants, physical faults (antenna removed, node moved or rotated, microwave/fan interference, power brown-out, firmware reboot), and live authenticated attackers.
- Pre-registered metrics and held-out rooms. Compare against a second LLM family and a local small model on the Pi.
- Inter-rater-labelled explanation quality on a sample (2 raters, Cohen's kappa).
- Power analysis: to detect a 10-point gain in cause accuracy (e.g. 70%→80%) with paired McNemar at α=0.05 and power 0.8, plan a few hundred paired episodes. This is an inference to be computed properly, not a cited number.

**Pitfalls:**
- **Label/injection leakage:** never pass `fault_type`, injection flags, file names like `stuck_node2`, session names, or keypress labels into the prompt. Strip or rename node IDs per episode if fault position correlates with node ID.
- **Signature giveaways:** if injected replay is a byte-exact repeat, any rule catches it trivially. Include harder variants (replay with fresh sequence numbers, noisy replay) so the evaluation is not easy by construction.
- **Prompt tuning on test data:** freeze prompt and rules before scoring the test sessions, and log prompt hashes.
- **Cherry-picking explanations:** report all outputs, and pick qualitative examples at random (seeded).
- **Overlapping windows:** they inflate n. Count episodes, not windows, for confidence intervals.
- **Real vs simulated:** injected faults on replayed data are not the same as physical faults. State this as a limitation.
- **Over-trusting a persuasive node:** an LLM may believe a compromised node's metadata ([authority inversion, arXiv 2605.23938](https://arxiv.org/html/2605.23938v1)). Include an adversarial-metadata case.
- **Non-determinism and model updates:** record the model ID, date and temperature.

### Gaps
- No published standard benchmark exists for fault-vs-event in CSI sensing (not found). The fault set above is a proposal assembled from WSN fault taxonomies, not an established protocol.
- I did not count how many real "single-node-first" person episodes exist in the existing label files. Check before claiming that class can be evaluated tonight.

## Q4. Is "hold the decision until the next interval" a recognised concept?

### Takeaway
Yes. It sits where several established ideas meet: sequential hypothesis testing (Wald's SPRT: keep sampling until evidence crosses a threshold), quickest change detection (CUSUM), classification with a reject option / selective prediction (Chow; Geifman & El-Yaniv), learning to defer, early classification of time series with a reject/wait option, and spatio-temporal fault-tolerant event detection in WSNs. Calling it "hold-and-corroborate" is fine, but present it as an instance of these, not as a new concept.

### Cited Findings
- Early time-series classification with a reject option: the system can "express doubt" and wait for more data, and the cost of rejection includes the cost of waiting. — [arXiv 1312.3989](https://arxiv.org/pdf/1312.3989)
- Early classification survey/benchmark: the "Reject" method uses ensemble consensus as a confidence measure at each time step. — [arXiv 2406.18332](https://arxiv.org/pdf/2406.18332)
- Early classification review: non-myopic methods estimate the best future time at which a reliable prediction can be made, the closest formal match to "wait-and-see". — [arXiv 2005.02595](https://arxiv.org/pdf/2005.02595)
- A survey frames abstention, deferral to another model, deferral to a human (learning to defer) and informing the user as consequences of uncertainty awareness. — [AAAI survey](https://ojs.aaai.org/index.php/AAAI/article/download/35094/37249)
- Selective prediction applied to time series. — [arXiv 2205.13532](https://arxiv.org/pdf/2205.13532.pdf)
- Spatio-temporal correlation for WSN fault-tolerant event detection. — [KSII 2015](https://koreascience.kr/article/JAKO201536553238872.pdf)
- IoT sensing agents with accept / reacquire / hand-off and "conservative deferral" (no LLM). — [arXiv 2610.35344](https://arxiv.org/abs/2610.35344)
- Canonical references, cited from background knowledge (DOIs/URLs not fetched in this session; verify before citing):
  - Wald, "Sequential Tests of Statistical Hypotheses", Annals of Mathematical Statistics 16(2), 1945 (SPRT). — [doi:10.1214/aoms/1177731118](https://doi.org/10.1214/aoms/1177731118)
  - Page, "Continuous Inspection Schemes", Biometrika 41, 1954 (CUSUM). — [doi:10.1093/biomet/41.1-2.100](https://doi.org/10.1093/biomet/41.1-2.100)
  - Chow, "On Optimum Recognition Error and Reject Tradeoff", IEEE Trans. Information Theory 16(1), 1970. — [doi:10.1109/TIT.1970.1054406](https://doi.org/10.1109/TIT.1970.1054406)
  - Geifman & El-Yaniv, "Selective Classification for Deep Neural Networks", NeurIPS 2017. — [arXiv 1705.08500](https://arxiv.org/abs/1705.08500)
  - Madras, Pitassi & Zemel, "Predict Responsibly: Improving Fairness and Accuracy by Learning to Defer", NeurIPS 2018. — [arXiv 1711.06664](https://arxiv.org/abs/1711.06664)

### Inferences
- The most precise framing: per-node **sequential test with a spatial corroboration statistic** (an SPRT between H_event "neighbours will show change within N intervals" and H_fault "only this node deviates"). The deferral horizon N is the speed-accuracy knob, as in quickest change detection. The LLM's abstention is **selective prediction** over cause labels. These are two separate mechanisms and should be reported with separate metrics: detection delay for the deferral, risk-coverage for the abstention.
- The SPRT/CUSUM framing gives a principled non-LLM baseline (B3) for free, and lets the paper state the expected delay trade-off analytically.

### Gaps
- Found no work that explicitly calls cross-node temporal corroboration "wait-and-see" in sensor networks. The term appears loosely in event detection, but no canonical citation was found.
- Did not verify whether "learning to defer" has been applied to multi-node sensor fusion specifically (not found).
