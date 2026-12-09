# Exact-concept database search: poisoning a model by physically tampering with the scene in front of its labelling (teacher) sensor

Search date: 13 October 2026. Sources queried programmatically: Semantic Scholar Graph API (bulk search, title match, citations), DBLP SPARQL, Crossref, arXiv (API failed; website abstract search used instead). OpenAlex failed. 307 logged queries; full log at the end of the Verdict section.

Reading-depth labels used throughout: **[FT-part]** = part of full text read; **[ABS]** = abstract read; **[TITLE]** = title only.

## Key question 1: Exact-concept search. What is found?

### Takeaway
No paper was found that poisons a model by physically manipulating the scene in front of a *labelling / teacher sensor* in a cross-modal or auto-labelling pipeline. However, the broader claim "poisoning via the physical world with no access to device, network or dataset" is NOT new: at least three prior works do exactly that for other pipelines (Bait and Switch, 2020; Biometric Backdoors, EuroS&P 2020; Ino et al., Sensors 2024), and the earlier project reviews missed all three.

### Cited Findings

**Direct precedents for "physical-only attacker poisons a learning system" (all found by this search, none in the earlier reviews)**

- **Patel, Krishnamurthy, Garg, Khorrami, "Bait and Switch: Online Training Data Poisoning of Autonomous Driving Systems", arXiv preprint, Nov 2020 [FT-part, pages 1 to 4].** Attacker: an outsider who controls parts of the physical environment where an autonomous car is fine-tuned online (installs or rents electronic billboards near traffic lights). Controls: physical scene only; the paper states the attacker "only makes physical modifications to the training environment" and has no digital access to the training set. Timing: training time (online fine-tuning), exploited at test time. Poisoned: a DNN traffic-light classifier learns a spurious billboard-to-light correlation. Labels: come from an honest human labeller and stay correct (clean-label). Evaluation: CARLA simulator only, not real hardware; accuracy falls from 98.25% to as low as 63 to 77% depending on the fraction of poisoned lights. — [arXiv 2011.04065](https://arxiv.org/abs/2011.04065)
- **Lovisotto, Eberz, Martinovic, "Biometric Backdoors: A Poisoning Attack Against Unsupervised Template Updating", IEEE EuroS&P 2020 [ABS].** Attacker: has "physical limitations (no digital access to the sensor)" and zero knowledge of training data. Controls: what is physically presented to the face-recognition sensor. Timing: training/update time, because the system self-updates its template with no human check. Poisoned: the user's biometric template, by incremental samples, until the attacker is accepted. Over 70% success in under ten attempts white-box, about 15% black-box. — [arXiv 1905.09162](https://arxiv.org/abs/1905.09162)
- **Ino et al., "Data Poisoning Attack against Neural Network-Based On-Device Learning Anomaly Detector by Physical Attacks on Sensors", Sensors (MDPI) 2024 [ABS; full text blocked, HTTP 403].** Attacker: someone physically near an edge device. Controls: the sensor signal, by acoustic injection into a MEMS accelerometer. Timing: on-device training time. Poisoned: an autoencoder-style anomaly detector with concept-drift handling; after learning the falsified vibration data "the abnormal state could not be detected". No labels and no second sensor are involved (unsupervised). The abstract says few such risk assessments have been reported. — [doi 10.3390/s24196416](https://doi.org/10.3390/s24196416)
- **Same group, "A Feasibility Study of Data Poisoning against On-device Learning Edge AI by Physical Attack against Sensors", Journal of Signal Processing 2024 [ABS].** Earlier version: accelerometer on a cooling fan, acoustic wave injection, autoencoder that learned tampered data failed to detect abnormal fan vibration. — [doi 10.2299/jsp.28.107](https://doi.org/10.2299/jsp.28.107)

**Exact phrasings that returned nothing relevant**

- Semantic Scholar bulk search for the quoted phrases "physical-world data poisoning", "physical data poisoning", "physical poisoning attack(s)", "physical-world poisoning", "physically poisoning", "physical-domain poisoning": 1 hit, a chemistry paper. arXiv abstract search for the same four phrases: 0 each. DBLP title regex `physical.*poison`: 0. — [Semantic Scholar bulk search](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%22physical-world+data+poisoning%22), [arXiv search](https://arxiv.org/search/?query=%22physical+data+poisoning%22&searchtype=abstract), [DBLP SPARQL](https://sparql.dblp.org/)
- Auto-labelling: S2 `("auto-labeling" | "auto-labelling" | "automatic labeling" | ... ) + (poisoning | backdoor | "adversarial attack" | spoofing)` gave 10 hits, none about attacking an auto-labelling pipeline (audio spoof detection, forensics, MNIST label flipping). arXiv `poisoning AND "auto-labeling"`, `poisoning AND "auto-labelling"`, `backdoor AND "auto-labeling"`: 0 each; `"auto-labeling" AND attack`: 1 irrelevant. DBLP `(auto.?label|pseudo.?label).{0,50}(attack|poison|adversar|secur|backdoor)` and the reverse order: 17 each, all using "adversarial" in the GAN/domain-adaptation sense. — [Semantic Scholar bulk search](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%22auto-labeling%22+%2B+poisoning), [DBLP SPARQL](https://sparql.dblp.org/)
- Cross-modal supervision: S2 `("cross-modal supervision" | "cross-modal distillation" | ...) + (poisoning | backdoor)` gave 2 hits, both vision-language (BadCM, IEEE TIP 2024; "Cross-Modal Backdoors in Multimodal LLMs", arXiv 2026). arXiv `poisoning AND "cross-modal supervision"`, `poisoning AND "cross-modal distillation"`, `backdoor AND "cross-modal distillation"`, `"cross-modal" AND "poisoning" AND "sensor"`: 0 each. — [BadCM, arXiv 2410.02182](https://arxiv.org/abs/2410.02182)
- Teacher sensor: S2 `("teacher sensor" | "teacher modality" | "labeling sensor" | "supervisory sensor" | "teacher model" ...) + (spoofing | "physical attack" | ...) + (poisoning | training)` gave 8 hits, all anti-spoofing distillation for faces, speech or fingerprints. S2 `(poisoning) + (radar | LiDAR | camera) + (teacher | pseudo-label | auto-label | cross-modal) + (spoofing | physical | "sensor attack")`: 0. arXiv `poisoning AND teacher AND student AND sensor`: 0; `"teacher" AND "spoofing" AND "LiDAR"`: 0. — [Semantic Scholar bulk search](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%22teacher+sensor%22)
- RF cross-modal sensing security: S2 `("cross-modal" | "cross-modality") + (supervision | distillation | pseudo-label | teacher) + (WiFi | CSI | RF | radar | mmWave) + (security | attack | adversarial | robustness | spoofing | poisoning | trust)` gave 99 hits; scanning all titles and abstracts for attack vocabulary found zero papers that study an attack on the supervision path (the four keyword matches use "security" as an application). S2 `(radar + WiFi | mmWave + CSI) + (cross-modal | supervision | teacher) + (attack | security | poisoning ...)`: 2, both irrelevant. — [Semantic Scholar bulk search](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%22cross-modal%22+%2B+teacher+%2B+radar+%2B+attack)
- LiDAR spoofing as a training-time vector: S2 `"LiDAR spoofing" + ("training data" | poisoning | "data collection" | "training set" | retraining)`: 0. arXiv `LiDAR AND spoofing AND poisoning`: 0; `LiDAR AND spoofing AND "training data"`: 0. — [Semantic Scholar bulk search](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%22LiDAR+spoofing%22+%2B+poisoning)
- Data engine / fleet learning: S2 `("data engine" | "data flywheel" | "fleet learning" | "shadow mode" | ...) + (poisoning | backdoor)`: 2 hits, neither on topic (TrapVLA uses "data engine" for its own synthesis tool; KPI poisoning in Open RAN). arXiv: 0 for each of three phrasings. — [TrapVLA, arXiv 2608.26578](https://arxiv.org/abs/2608.26578)
- Self-supervised robot learning: S2 `"self-supervised" + (robot | robotic | robotics) + (poisoning | backdoor)`: 3 irrelevant. arXiv: 0.
- Online adaptation: S2 `("online adaptation" | "test-time adaptation" | "continual learning" | "online learning" | "on-device learning" ...) + poisoning + ("physical world" | physically | "sensor spoofing" | "physical attack(s)")`: 2 hits, exactly the two Ino et al. papers above. S2 `(online learning | online training | continual) + poisoning + ("physical environment" | "physical scene" | "physical objects" | "environmental perturbations")`: 3 hits, of which the only relevant one is Bait and Switch.
- Label noise through sensors: S2 `("label noise" | "label flipping" | ...) + ("sensor spoofing" | "physical attack" | "physical-world" | "spoofing attack")`: 3 hits, none where a spoofed sensor produces the labels. arXiv `"label noise" AND "sensor spoofing"`: 0. S2 `"ground truth" + (spoofing | spoofed) + poisoning + (sensor | sensors)`: 0.
- "Perfectly secure device still poisoned" framing: S2 `("sensor attestation" | "trusted sensor" | "attested sensor" | "data provenance" ...) + poisoning + (physical | analog)`: 4 irrelevant. arXiv `poisoning AND attested AND sensor`, `poisoning AND attestation AND sensor`, `poisoning AND "trusted hardware" AND sensor`: 0 each.
- Reflector / fan specifics: S2 `"data poisoning" + physical + (reflector | fan | metasurface | RIS | "corner reflector")`: 1 hit, the JSP 2024 paper (its victim is a cooling fan). arXiv `poisoning AND reflector`: 1 irrelevant.

**Nearest hits in the application domain of the planned demonstration (mmWave / WiFi sensing)**

- **Bi et al., "Physical Backdoor Attacks against mmWave-based Human Activity Recognition", IEEE ICDCS 2025 [ABS; PDF could not be retrieved].** Claims the "first physical backdoor attack for mmWave-based HAR", "utilizing passive metal reflectors". The abstract does not say whether poisoned samples are injected into the training set by an attacker with data access. — [doi 10.1109/ICDCS63083.2025.00079](https://doi.org/10.1109/ICDCS63083.2025.00079)
- **Singha et al., "Securing Contrastive mmWave-based HAR against Adversarial Label Flipping", ACM WiSec 2024 [ABS].** Three label-flipping attacks on supervised contrastive mmWave HAR; labels are flipped directly. — [doi 10.1145/3643833.3656123](https://doi.org/10.1145/3643833.3656123)
- **Akinwale et al., "Practical Reflection Manipulation on mmWave-Based Physical Intrusion Detection", IEEE CNS 2025 [ABS].** Under-100-USD rotating corner-reflector array hides an intruder by manipulating the CFAR threshold. Inference-time evasion of a radar; no learning is poisoned. Shows cheap passive reflectors reliably fool commodity mmWave radar. — [doi 10.1109/CNS66487.2025.11194981](https://doi.org/10.1109/CNS66487.2025.11194981)
- **"Evaluating the Impact of Noisy Point Clouds on Wireless Gesture Recognition Systems", ACM MobiHoc 2023 [ABS].** Mentions "real-time spoofing to data poisoning attacks" as motivation but only stages four simple synthetic noising scenarios at training time. — [doi 10.1145/3565287.3617626](https://doi.org/10.1145/3565287.3617626)
- **"RF Sensing Security and Malicious Exploitation: A Comprehensive Survey", arXiv preprint 2025 [ABS].** Lists signal spoofing, adversarial perturbations and model poisoning as separate system-level vulnerabilities; the abstract does not combine them. — [arXiv 2504.10969](https://arxiv.org/abs/2504.10969)
- **"Poison to Cure: Privacy-preserving Wi-Fi Multi-User Sensing via Data Poisoning", ACM MobiCom 2025 [TITLE].** Uses poisoning defensively for privacy; not an attack on a labelling sensor. — [DBLP SPARQL](https://sparql.dblp.org/)

**Other close-but-different hits**

- **"Policy Poisoning in Batch Learning for Linear Quadratic Control Systems via State Manipulation", CISS 2023 [ABS].** Treats "state manipulation, also known as sensor spoofing" as the poisoning channel for a batch-learning controller, but the attack is an optimisation over the batch data, with no physical realisation. — [arXiv 2304.03815](https://arxiv.org/abs/2304.03815)
- **"Adversarial Trust Poisoning in Vehicular Collaborative Perception" (TrustFlip), arXiv preprint, May 2026 [ABS].** "Instead of injecting false data into the collaboration pipeline, it deploys physical adversarial objects that are genuine but induce inconsistent observations", so a consistency-based defence down-weights an honest vehicle. Physical-only attacker corrupting an online trust estimate, not model training. Closest 2026 preprint in spirit to "honest devices faithfully record misleading physics". — [arXiv 2605.22122](https://arxiv.org/abs/2605.22122)
- **"Risks of using network intrusion detection systems as a source of training labels for neural networks", conference paper (Ukraine), 2026 [ABS].** Non-physical analogue of the agenda's structural point: an automatic labeller (signature NIDS) causes "one-sided labeling bias, error self-amplification in continuous learning environments, and vulnerability to adversarial data poisoning". — [doi 10.34185/1991-7848.itmm.2026.01.069](https://doi.org/10.34185/1991-7848.itmm.2026.01.069)
- **"Adversarial Attacked Teacher for Domain Adaptive Object Detection Under Poor Visibility Conditions", IEEE IV 2025 [ABS].** Deliberately attacks the teacher to improve pseudo-labels; a training trick, not a threat study, but it documents that teacher pseudo-labels are sensitive to adversarial input. — [doi 10.1109/IV64158.2025.11097815](https://doi.org/10.1109/IV64158.2025.11097815)

### Inferences
- The specific combination (teacher sensor is the attack surface; labels become wrong while every device is honest; cross-modal student) returned zero matches across four databases and about 20 phrasings. That is a real null for the narrow concept.
- The agenda's headline sentence, as currently worded in the brief ("the poisoning literature mostly assumes the attacker edits training data or labels directly ... attacker has NO access to device, network or dataset"), describes a threat model that Bait and Switch and Biometric Backdoors already state almost word for word. The novelty must be claimed at the level of *which sensor is attacked and what goes wrong* (the label channel), not at the level of "physical-only poisoning".
- Ino et al. is the nearest thing to "poisoning via a physically attacked sensor", but the attacked sensor is the model's own input, the model is unsupervised, and the mechanism is transducer injection (acoustic resonance) and not scene manipulation.
- Bait and Switch leaves labels intact and attacks the student's input; the agenda does the reverse (student input intact, labels corrupted). These are complementary, which is a defensible positioning.

### Gaps
- The ICDCS 2025 mmWave backdoor paper's threat model (does the attacker need to insert samples into the training set, or only stand in the scene during data collection?) could not be verified: the author-hosted PDF returned HTML and the DOI page was not fetched. This matters because it is the closest paper in the demonstration domain.
- Full texts were read for only one paper (Bait and Switch, partly). All other characterisations rest on abstracts.
- Ino et al. full text (MDPI) returned HTTP 403, so its related-work section, which might list further physical-sensor poisoning papers, was not read.

## Key question 2: Forward-citation checks

### Takeaway
Scanning 2,138 citing-paper records across 21 seed papers found no work that matches the labelling-sensor concept; the forward-citation graphs of the two closest precedents (Bait and Switch, 16 citers; Ino et al., 5 citers) are small and contain no follow-up that extends them to label or teacher sensors.

### Cited Findings
Counts are Semantic Scholar citation-graph counts on 13 October 2026 (lower than Google Scholar). "Filter" = regex on title, plus abstract where present.

- **Cao et al., LiDAR spoofing (CCS 2019): 693 citers; 18 passed a training/poisoning/label filter.** Relevant ones are digital LiDAR backdoors (BadLiDet, TrustCom 2023; "Towards Backdoor Attacks against LiDAR Object Detection in Autonomous Driving", SenSys 2022; dynamic backdoors on LiDAR segmentation, TrustCom 2023). None uses LiDAR spoofing to corrupt training data or auto-labels. — [S2 citations, arXiv 1907.06826](https://api.semanticscholar.org/graph/v1/paper/ARXIV:1907.06826/citations?fields=title,year,venue)
- **Carlini, "Poisoning the Unlabeled Dataset of Semi-Supervised Learning" (USENIX Security 2021): 87 citers; 3 passed a physical/sensor filter.** "Collision Mesh Poisoning" (arXiv 2026, simulator asset supply chain) and "Rethinking the trigger of backdoor attacks: Towards physical backdoor threats" (Pattern Recognition 2026). Neither is sensor-mediated. — [S2 citations, arXiv 2105.01622](https://api.semanticscholar.org/graph/v1/paper/ARXIV:2105.01622/citations?fields=title,year,venue)
- **Cong et al., "Test-Time Poisoning Attacks Against Test-Time Adaptation Models" (IEEE S&P 2024): 14 citers; 0 passed.** — [Semantic Scholar title match](https://api.semanticscholar.org/graph/v1/paper/search/match?query=Test-Time+Poisoning+Attacks+Against+Test-Time+Adaptation+Models)
- **Wu et al., "Uncovering Adversarial Risks of Test-Time Adaptation" (ICML 2023): 15 citers; 0 passed.** — [S2 citations, arXiv 2301.12576](https://api.semanticscholar.org/graph/v1/paper/ARXIV:2301.12576/citations?fields=title,year,venue)
- **WiFi2Radar (IEEE IoT-J 2024): 12 citers, all read by title.** All are sensing/generalisation papers; none on security. — [Semantic Scholar title match](https://api.semanticscholar.org/graph/v1/paper/search/match?query=WiFi2Radar)
- **maxVSTAR (arXiv 2510.26146): 0 citers.** — [S2 citations](https://api.semanticscholar.org/graph/v1/paper/ARXIV:2510.26146/citations?fields=title,year,venue)
- **WiSec 2024 mmWave label flipping: 5 citers, all read by title.** Two privacy papers (RFInv, IEEE TMC 2026; membership inference on mmWave, 2025), the CNS 2025 reflector paper, and the ICDCS 2025 physical backdoor paper. No sensor-mediated label attack. — [doi 10.1145/3643833.3656123](https://doi.org/10.1145/3643833.3656123)
- **Wenger et al., physical backdoors (CVPR 2021): 281 citers; 52 passed.** A large family of physical-trigger backdoors (traffic signs, lanes, pedestrians, skeleton action, modulation classification, mmWave HAR, robot manipulation, DVS cameras, depth estimation). Also sensor-level trigger papers: fault injection on the MIPI image-sensor interface (ASHES@CCS 2021) and an EMI-induced image-distortion trigger (Journal of Computer Security 2026). In the abstracts read, the backdoor is planted by adding poisoned samples to the training set. — [S2 citations, arXiv 2006.14580](https://api.semanticscholar.org/graph/v1/paper/ARXIV:2006.14580/citations?fields=title,year,venue)
- **PyCRA (CCS 2015): 176 citers; 2 passed a training/poisoning filter; neither relevant** (one is decentralised learning robust to poisoning, CDC 2022). — [doi 10.1145/2810103.2813679](https://doi.org/10.1145/2810103.2813679)
- **Ino et al. (Sensors 2024): 5 citers, all read by title.** A risk-assessment framework (Applied Soft Computing 2026), a data-cleansing defence for wireless sensor systems (IET WSS 2026), and three generic security papers. No follow-up attack. — [doi 10.3390/s24196416](https://doi.org/10.3390/s24196416)
- **JSP 2024 feasibility study: 2 citers** (the Sensors paper and the same risk framework). — [doi 10.2299/jsp.28.107](https://doi.org/10.2299/jsp.28.107)
- **Bait and Switch (2020): 16 citers, all read by title.** Surveys (data poisoning in Internet-of-Vehicles, IEEE TII 2023), generic backdoor papers (Universal Backdoor Attacks, ICLR), and "Mirage: a Clean-Label Backdoor against LiDAR 3D Object Detection" (arXiv 2026), which "injects a small number of label-consistent poisoning samples into the training set" [ABS], so it assumes dataset access. No citer extends the physical-environment idea to a label source. — [arXiv 2011.04065](https://arxiv.org/abs/2011.04065), [Mirage, arXiv 2606.20752](https://arxiv.org/abs/2606.20752)
- **Baracaldo et al., provenance defence (AISec 2017): 131 citers; 13 passed; none relevant** (IoT poisoning detection, telemetry authentication). — [doi 10.1145/3128572.3140450](https://doi.org/10.1145/3128572.3140450)
- **Kloft and Laskov, "Online Anomaly Detection under Adversarial Impact": 161 citers; 9 passed; none sensor-mediated.** — [Semantic Scholar title match](https://api.semanticscholar.org/graph/v1/paper/search/match?query=Online+Anomaly+Detection+under+Adversarial+Impact)
- **ANTIDOTE (IMC 2009): 432 citers; 18 passed; none sensor-mediated.** — [Semantic Scholar title match](https://api.semanticscholar.org/graph/v1/paper/search/match?query=ANTIDOTE+understanding+and+defending+against+poisoning+of+anomaly+detectors)
- **Kravchik et al., poisoning online anomaly detectors in ICS (Computers & Security 2022): 24 citers; 4 passed; none relevant.** — [doi 10.1016/j.cose.2022.102901](https://doi.org/10.1016/j.cose.2022.102901)
- **ICDCS 2025 mmWave physical backdoor: 1 citer** (a membership-inference paper). — [doi 10.1109/ICDCS63083.2025.00079](https://doi.org/10.1109/ICDCS63083.2025.00079)
- **"An Incremental Gray-box Physical Adversarial Attack on Neural Network Training" (IEEE ICC 2023): 7 citers; none relevant.** Despite its title, the abstract describes poisoning in-memory "intermediate data structures that retain the training instances between training epochs", so it is a system-level attack, not a physical-scene one. — [arXiv 2303.01245](https://arxiv.org/abs/2303.01245)
- **Wenger et al., "Finding Naturally Occurring Physical Backdoors in Image Datasets" (NeurIPS 2022): 29 citers; 6 passed; all physical-trigger backdoors.** — [Semantic Scholar title match](https://api.semanticscholar.org/graph/v1/paper/search/match?query=Finding+Naturally+Occurring+Physical+Backdoors+in+Image+Datasets)
- **"Poisoning Online Learning Filters by Shifting on the Move" (DSN 2023): 1 citer.** The paper itself poisons online DDoS filters with generated traffic [ABS]; network domain. — [doi 10.1109/DSN58367.2023.00033](https://doi.org/10.1109/DSN58367.2023.00033)
- **Lovisotto et al., Biometric Backdoors (EuroS&P 2020): 46 citers, all read by title.** Follow-ups stay in biometrics: "Beware the Doppelgänger: Attacks against Adaptive Thresholds in Facial Recognition Systems" (ARES 2023), LOPA against adaptive fingerprint authentication (Computers & Security 2020), poisoning of keystroke authentication (2020), behavioural biometrics (IFIP Networking 2026). None generalises to sensor-labelled learning. — [arXiv 1905.09162](https://arxiv.org/abs/1905.09162)

### Inferences
- The two lines the agenda would join (sensor spoofing: Cao 2019, PyCRA; and poisoning of self-labelling learners: Carlini 2021, TTA poisoning) do not cite into each other in any way the filters could detect. Spoofing papers are almost entirely inference-time; poisoning-of-unlabelled-data papers are almost entirely digital.
- The closest precedents are little cited (16, 46 and 5 citers), which explains why earlier reviews missed them and suggests reviewers may also not know them; they should be cited proactively.

### Gaps
- Citation filters were keyword regexes; a citing paper that describes the concept in unusual words would be missed. For the 693 Cao citers and 432 ANTIDOTE citers only filtered subsets were read.
- Semantic Scholar counts look low for some seeds (for example 14 for the S&P 2024 paper), so recent citers may be missing from the graph.
- Google Scholar "cited by" was not queried.

## Key question 3: Adjacent concepts that may already cover the idea under another name

### Takeaway
Three adjacent lines substantially cover the "physical-only poisoning" half of the idea (physical-environment online poisoning, biometric template-update poisoning, transducer-injection poisoning of on-device learners); none covers the "labelling sensor in a cross-modal pipeline" half. Physical backdoors, crowdsensing poisoning, fingerprint-database poisoning and spectrum-sensing falsification are related but assume data or device access.

### Cited Findings

**Physical backdoor attacks. Closeness: medium. Difference: the trigger is physical, but the poison still enters as dataset samples.**
- Wenger et al., "Backdoor Attacks Against Deep Learning Systems in the Physical World", CVPR 2021 [TITLE in this run]. The later clean-label paper summarises the line: "existing physical backdoor attacks are dirty-label, meaning that attackers must change the labels of poisoned inputs". — [arXiv 2006.14580](https://arxiv.org/abs/2006.14580), [arXiv 2407.19203](https://arxiv.org/abs/2407.19203)
- Dao et al., "Clean-Label Physical Backdoor Attacks with Data Distillation", arXiv 2024, listed by DBLP at AAAI 2026 [ABS]. Removes label manipulation but "the attacker injects imperceptible perturbations into a small number of target class samples", so digital dataset access is still required. — [arXiv 2407.19203](https://arxiv.org/abs/2407.19203)
- DBLP title regex `physical.{0,20}backdoor`: 36 titles from 2021 to 2026 (traffic signs, lane detection, temperature/thermal triggers at CVPR 2024, audio at USENIX Security 2024, laser, fluorescence, modulation classification, mmWave HAR). S2 phrase search: 43. arXiv abstract search `"physical backdoor"`: 19. — [DBLP SPARQL](https://sparql.dblp.org/)
- Sensor-level triggers: "Backdoor Attack on DNNs Triggered by Fault Injection Attack on Image Sensor Interface", ASHES@CCS 2021 [ABS]: trigger is injected electrically on the MIPI lane at inference; the adversary separately "mixes poison data" into training. — [doi 10.1145/3474376.3487287](https://doi.org/10.1145/3474376.3487287)
- Environmental triggers: "Hidden in Plain Sound: Environmental Backdoor Poisoning Attacks on Whisper", arXiv 2024 [ABS], maps environmental sounds to target phrases "during the fine-tuning phase" via dataset poisoning; "Scenedoor: An Environmental Backdoor Attack for Face Recognition", VCIP 2024 [ABS], blends a 3D scene into images digitally. — [arXiv 2409.12553](https://arxiv.org/abs/2409.12553), [doi 10.1109/VCIP63160.2024.10849843](https://doi.org/10.1109/VCIP63160.2024.10849843)
- LiDAR and robotics: MOBA material-oriented LiDAR backdoor (AAAI 2026) [TITLE]; "Goal-oriented Backdoor Attack against VLA Models via Physical Objects", arXiv 2025 [ABS], where attackers inject "physical objects as triggers into the training dataset"; "State Backdoor", arXiv 2026 [ABS]; "When Backdoors Meet Partial Observability", arXiv 2026 [ABS], which notes that with physical triggers "auxiliary states such as LiDAR and odometry signals remain uncontrollable"; "Dataset Poisoning Attacks on Behavioral Cloning Policies", arXiv 2025 [ABS]. All assume the attacker contributes or edits demonstration data. — [arXiv 2510.09269](https://arxiv.org/abs/2510.09269), [arXiv 2601.04266](https://arxiv.org/abs/2601.04266), [arXiv 2601.14104](https://arxiv.org/abs/2601.14104), [arXiv 2511.20992](https://arxiv.org/abs/2511.20992)

**Physical-environment poisoning of online learners. Closeness: high. Difference: attacks the student's input scene with honest labels; no teacher sensor.**
- Bait and Switch (2020), described under Key question 1. — [arXiv 2011.04065](https://arxiv.org/abs/2011.04065)

**Self-updating biometric systems. Closeness: high on threat model, low on domain. Difference: single sensor, self-labelling by the model's own acceptance decision, authentication goal.**
- Biometric Backdoors (EuroS&P 2020), described under Key question 1. — [arXiv 1905.09162](https://arxiv.org/abs/1905.09162)

**Poisoning of online anomaly detectors and adaptive baselines ("boiling frog"). Closeness: medium. Difference: the attacker shapes the detector's input stream (network traffic or already-compromised sensor values); the physical route and the label channel are not the focus.**
- Kravchik et al., "Can't Boil This Frog: Robustness of Online-Trained Autoencoder-Based Anomaly Detectors to Adversarial Poisoning Attacks", arXiv 2020 [ABS]. "First study focused on poisoning attacks on online-trained autoencoder-based attack detectors" for industrial control; poison samples are computed (interpolation and back-gradient), evaluated on synthetic and SWaT data. Journal version: Computers & Security 2022 [TITLE]. — [arXiv 2002.02741](https://arxiv.org/abs/2002.02741), [doi 10.1016/j.cose.2022.102901](https://doi.org/10.1016/j.cose.2022.102901)
- "Adversarial Habituation Attack: A Psychological Extension and Re-framing of Boiling Frog Attack", CCS 2025 poster [TITLE]; "The Boiling Frog Threshold: Criticality and Blindness in World Model-Based Anomaly Detection Under Gradual Drift", arXiv 2026 [TITLE]. — [DBLP SPARQL](https://sparql.dblp.org/)
- Ino et al. (Sensors 2024) is the physical instantiation of this line: acoustic injection poisons an on-device anomaly detector. — [doi 10.3390/s24196416](https://doi.org/10.3390/s24196416)
- "Impact of Slow Data Poisoning Attacks on Smart Traffic Light Control Systems", ICAIII 2026 [ABS]: gradual manipulation of lane features in SUMO simulation "without directly modifying the physical infrastructure". — [doi 10.1109/ICAIII69475.2026.11521586](https://doi.org/10.1109/ICAIII69475.2026.11521586)

**Crowdsourced / participatory sensing poisoning. Closeness: low to medium. Difference: malicious participants submit false reports, so the attacker owns a reporting device.**
- DBLP `poison.{0,40}(crowdsens|crowdsourc|participatory|truth discovery)`: 12 titles, including "Towards Data Poisoning Attacks in Crowd Sensing Systems" (MobiHoc 2018), "Data Poisoning Attacks and Defenses to Crowdsourcing Systems" (WWW 2021), "Black-Box Data Poisoning Attacks on Crowdsourcing" (IJCAI 2023) [all TITLE]. — [DBLP SPARQL](https://sparql.dblp.org/)
- "Black-box backdoor attack with everyday physical object in mobile crowdsourcing", Expert Systems with Applications 2025 [TITLE; no abstract in Semantic Scholar]. Possibly a physical object in the scene of crowdsourced photos; not verified. — [doi 10.1016/j.eswa.2024.125892](https://doi.org/10.1016/j.eswa.2024.125892)

**WiFi / indoor-localisation fingerprint database poisoning. Closeness: low to medium. Difference: federated clients or data contributors are malicious.**
- S2 `poisoning + ("indoor localization" | "indoor positioning" | "fingerprint database" | "radio map" ...)`: 11 hits; the relevant ones are federated (SAFELOC, DATE 2025; ARMOR, Pervasive and Mobile Computing 2026) [TITLE]. — [SAFELOC, arXiv 2411.09055](https://arxiv.org/abs/2411.09055)
- "Exploring Adversarial Attacks on Learning-based Localization", WiseML@WiSec 2023 [ABS]: adversaries "may poison or spoof sensor data" for a CNN transmitter localiser; modelled as perturbed RSS values, not physically realised. — [doi 10.1145/3586209.3591398](https://doi.org/10.1145/3586209.3591398)

**Learning thermostats / smart-home automation. Closeness: unknown, effectively a null.**
- S2 `(poisoning | "adversarial manipulation") + ("smart home" | thermostat | "home automation" | "occupancy detection" | "smart building")`: 77 hits, dominated by federated intrusion detection and chemistry noise; no paper on physically fooling a learning thermostat or occupancy learner into a wrong schedule. arXiv `poisoning AND thermostat`: 0. DBLP `(learning|adaptive).{0,20}thermostat`: 17 titles, none on attacks. — [Semantic Scholar bulk search](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=poisoning+%2B+thermostat)
- Nearest: "Causative Cyberattacks on Online Learning-Based Automated Demand Response Systems", IEEE Trans. Smart Grid 2021 [ABS], which tampers with incentive and response data over "open communication channels". Network access, not physical. — [doi 10.1109/TSG.2021.3067896](https://doi.org/10.1109/TSG.2021.3067896)

**Federated learning with clients whose sensors are manipulated. Closeness: low. Null for the specific variant.**
- S2 `"federated learning" + poisoning + ("sensor spoofing" | "manipulated sensor" | "physical attack" | "false data injection" | "physical trigger" ...)`: 11 hits, all assuming malicious or compromised clients or fabricated telemetry. arXiv `poisoning AND "federated learning" AND "physical attack"`: 0. — [Semantic Scholar bulk search](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%22federated+learning%22+%2B+poisoning+%2B+%22sensor+spoofing%22)
- "Physics-Attested Federated Learning", arXiv preprint 2026 [ABS]: uses process invariants as an admission gate because "model updates derived from fabricated telemetry remain indistinguishable from honest contributions". A defence relevant to the agenda (physics-consistency checks), but the adversary fabricates telemetry digitally. — [arXiv 2609.34804](https://arxiv.org/abs/2609.34804)

**Sensor data falsification in cooperative spectrum sensing. Closeness: low. Difference: Byzantine secondary users send false reports; the fusion rule, not a trained model, is the victim in most papers.**
- DBLP `(spectrum sensing).{0,40}(falsification|poison)`: 31 titles from 2012 to 2025. S2 with learning terms added: 8 hits, all about detecting falsifying users with ML. — [DBLP SPARQL](https://sparql.dblp.org/)

**Poisoning of pseudo-label / domain-adaptation / semi-supervised learners (digital). Closeness: medium on mechanism. Difference: attacker inserts crafted unlabeled samples.**
- Carlini, USENIX Security 2021 [TITLE in this run]; "Label-Free Poisoning Attack Against Deep Unsupervised Domain Adaptation", IEEE TDSC 2024 [ABS], which "injects poisoning data into the training data to mislead adaptation ... the pseudo-labels are used to approximate the ground-truth"; BadMDA, ACM MM 2025 [ABS], clean-label backdoor during domain adaptation in multi-agent 3D perception; "Phantom: Untargeted Poisoning Attacks on Semi-Supervised Learning", CCS 2024 [TITLE]; DBLP lists 27 titles for `(poison|backdoor).{0,40}semi.?supervised`. — [arXiv 2105.01622](https://arxiv.org/abs/2105.01622), [doi 10.1109/TDSC.2023.3286608](https://doi.org/10.1109/TDSC.2023.3286608), [doi 10.1145/3746027.3754780](https://doi.org/10.1145/3746027.3754780)
- Poisoned or backdoored teachers in knowledge distillation: DBLP `(poison|backdoor).{0,40}(distillation|teacher)`: 35 titles, for example "Revisiting Data-Free Knowledge Distillation with Poisoned Teachers" (ICML 2023) and "How to Backdoor the Knowledge Distillation" (arXiv 2025) [TITLE]. The teacher is a compromised model, not an honest sensor seeing a staged scene. — [DBLP SPARQL](https://sparql.dblp.org/)

### Inferences
- "Environment poisoning" is an established term, but in reinforcement learning it means altering simulator dynamics or rewards (DBLP: 11 titles such as "Policy Teaching via Environment Poisoning", ICML 2020); it should not be reused loosely for the agenda.
- The honest-labeller assumption in Bait and Switch and the compromised-teacher assumption in the distillation-backdoor line bracket the agenda: nobody has studied an honest but physically deceived teacher.
- A reviewer from the biometric security community would probably view template-update poisoning by presentation as the same idea in a single-sensor setting.

### Gaps
- Crowdsourcing-with-physical-object paper (ESWA 2025) could not be read; if its attacker only places an object in scenes photographed by honest workers, it would be another physical-only precedent.
- No source was found for adversarial manipulation of learning thermostats. This is a null from three databases, not proof of absence; the HCI and building-systems literature is weakly indexed by the queries used.
- Classical "boiling frog" seed papers (ANTIDOTE, Kloft and Laskov) were used only as citation seeds; their own text was not re-read here.

## Key question 4: 2025 and 2026 preprints and conference papers that could scoop the agenda

### Takeaway
No 2025 or 2026 paper or preprint found matches the agenda. The nearest recent items are a mmWave physical-backdoor paper (ICDCS 2025), a physical-object trust-poisoning preprint for collaborative perception (May 2026), and several robotics supply-chain poisoning preprints, all with different attack surfaces.

### Cited Findings
- arXiv abstract search, sorted newest first, across 104 flat AND queries: the 2025 to 2026 items containing poisoning plus physical/sensor terms were surveys (world-model embodied AI security, arXiv 2607.28226; RF sensing security, arXiv 2504.10969; latency attacks, arXiv 2609.36732), TrustFlip (arXiv 2605.22122), MOBA (arXiv 2511.09999), Mirage (arXiv 2606.20752), FIGhost fluorescent-ink traffic-sign backdoor (arXiv 2505.12045), physical backdoor on modulation classification (arXiv 2603.25304), and "Dynamic Black-box Backdoor Attacks on IoT Sensory Data" (arXiv 2511.14074). None manipulates a labelling sensor. — [arXiv search](https://arxiv.org/search/?query=poisoning+AND+physical+AND+sensor&searchtype=abstract&order=-announced_date_first)
- "Security of World-Model-Based Embodied AI: A Lifecycle of Threats, Defenses, and Evaluation", arXiv, July 2026 [ABS]. Says compromise "can propagate from data, sensors, prompts, or feedback into physical action" and lists poisoning and sensor spoofing as attack families, but as separate items in a taxonomy. — [arXiv 2607.28226](https://arxiv.org/abs/2607.28226)
- "Targeting World Models to Compromise Robot Learning Pipelines", arXiv, June 2026 [ABS]. Poisons robot policies "despite training on seemingly safe ground truth training data" by hiding payloads that activate when data pass through a world model. An automated-pipeline poisoning idea, but digital. — [arXiv 2606.09499](https://arxiv.org/abs/2606.09499)
- "'Your Robot Was Trained on a Lie': Collision Mesh Poisoning Attacks on Robotic Manipulation", arXiv, Sept 2026 [ABS]. Supply-chain poisoning of simulator assets. — [arXiv 2609.18122](https://arxiv.org/abs/2609.18122)
- DBLP venue listing, 2024 onward: USENIX Security, IEEE S&P, CCS and NDSS titles matching a broad sensor/poison/label regex: 285 titles, of which 7 combine a learning term with a physical/sensor term and none matches the concept ("Persistent Backdoor Attacks in Continual Learning", USENIX Security 2025; "Devil in the Room: Triggering Audio Backdoors in the Physical World", USENIX Security 2024; "Test-Time Poisoning Attacks Against Test-Time Adaptation Models", S&P 2024). NDSS 2026 sensor papers are inference-time or vulnerability discovery ("SoK: Understanding the Fundamentals and Implications of Sensor Out-of-band Vulnerabilities"; "PhyFuzz"; "FlyTrap"; "The Heat is On") [all TITLE]. — [DBLP SPARQL](https://sparql.dblp.org/)
- DBLP, CVPR/ICCV/NeurIPS/ICML/ICLR/CoRL 2024 onward, titles with poison or backdoor: 205; none describes physical-scene or sensor-mediated training corruption. Closest titles: "On the Adversarial Risk of Test Time Adaptation: An Investigation into Realistic Test-Time Data Poisoning" (ICLR 2025); "Phantom: Physical Object Interactions as Dynamic Triggers for NMS-Exploited Backdoors" (CVPR 2026); "Adversarial Backdoor Attack by Naturalistic Data Poisoning on Trajectory Prediction in Autonomous Driving" (CVPR 2024) [all TITLE]. — [DBLP SPARQL](https://sparql.dblp.org/)
- DBLP, 22 systems/sensing/security venues (MobiCom, SenSys, MobiSys, WiSec, IPSN, AsiaCCS, ACSAC, RAID, EuroS&P, SaTML, AISec, IMWUT, INFOCOM, ICRA, IROS, RSS, DSN, ESORICS, TIFS, TDSC, TMC, IoT-J), 2024 onward, poison or backdoor in title: 338; none sensor-mediated. Closest: "Flashy Backdoor: Real-world Environment Backdoor Attack on SNNs with DVS Cameras" (ACSAC 2025); "Label-Free Poisoning Attack Against Deep Unsupervised Domain Adaptation" (TDSC 2024). — [DBLP SPARQL](https://sparql.dblp.org/)
- A TechRxiv preprint titled "A Critical Survey of Backdoor and Data-Poisoning Training-Time Attacks in Robotic and AI-CPS" (2025) exists [TITLE]; not read. It is the most likely place for an existing taxonomy entry covering sensor-mediated poisoning. — [doi 10.36227/techrxiv.176422296.61396514/v1](https://doi.org/10.36227/techrxiv.176422296.61396514/v1)

### Inferences
- The topic is not crowded as of October 2026, but adjacent activity is rising fast in two places: physical attacks on mmWave sensing (ICDCS 2025, CNS 2025, same author cluster as WiSec 2024) and training-pipeline poisoning in embodied AI (many 2025 to 2026 preprints). The author cluster behind the WiSec 2024 label-flipping and ICDCS 2025 reflector papers (a web search lists Purdue, UNC Charlotte, UMass Lowell and Arizona State affiliations for the ICDCS paper, with overlapping authors) is the most plausible source of a scoop.
- Surveys now list "sensor spoofing" and "poisoning" side by side for embodied AI; a taxonomy-level mention of their combination may exist in full texts that were not read.

### Gaps
- DBLP had not yet indexed USENIX Security 2026 or CCS 2026 (counts returned only for 2024 and 2025), nor CoRL 2025 or NeurIPS 2026. These proceedings were therefore not checked.
- arXiv was searched through the website's abstract field with flat AND queries only; category-restricted and date-restricted API queries all failed with HTTP 429.
- Under-review and non-arXiv manuscripts are invisible to this search.

## Key question 5: Verdict

### Takeaway
The narrow agenda (poison a continually learning student by physically deceiving the honest sensor that labels its data, demonstrated on mmWave-radar-labelled WiFi CSI) appears new; the broad framing ("an attacker with no device, network or dataset access poisons a model through the physical world") is not new and must be credited to Bait and Switch (2020), Biometric Backdoors (2020) and Ino et al. (2024). Confidence in the narrow null is moderate to high for indexed English-language titles and abstracts, and lower for claims buried in full texts.

### Cited Findings

**Closest prior works and exact differences**

| Prior work | What it already does | How the agenda differs |
|---|---|---|
| Bait and Switch, arXiv 2020 [FT-part] | Physical-only attacker, no dataset access, poisons online fine-tuning by modifying the environment | Attacks the student's input with honest (human) labels; simulator only; no sensor-as-labeller; vision only |
| Biometric Backdoors, EuroS&P 2020 [ABS] | Physical-only attacker, "no digital access to the sensor", poisons a self-updating system with no human check | Single sensor and single model; self-labelling by own decision; biometric impersonation goal |
| Ino et al., Sensors 2024 and JSP 2024 [ABS] | Physical attack on a sensor poisons on-device learning; real hardware | Unsupervised input sensor, no label channel; transducer injection (acoustic) not scene staging; attacker described as having physical access to the device vicinity |
| ICDCS 2025 mmWave physical backdoor [ABS] | Passive metal reflectors manipulate mmWave HAR; real prototype | Radar is the victim model's input, not a teacher; whether dataset access is needed is unverified |
| WiSec 2024 mmWave label flipping [ABS] | Label poisoning of mmWave HAR | Labels flipped directly, not via a sensor |
| Carlini 2021; TTA poisoning S&P 2024; LFPA TDSC 2024 | Poisoning of pseudo-label / unlabeled / adaptive pipelines with no human check | Attacker injects crafted digital samples |
| Poisoned-teacher distillation line (ICML 2023 and others) [TITLE] | Wrong lessons flow from teacher to student | Teacher model is compromised; in the agenda the teacher is honest and the scene lies |
| TrustFlip, arXiv 2026 [ABS] | Genuine physical objects make honest devices produce misleading data that an online estimator absorbs | Corrupts trust scores, not model training; vehicles |

Sources: [arXiv 2011.04065](https://arxiv.org/abs/2011.04065); [arXiv 1905.09162](https://arxiv.org/abs/1905.09162); [doi 10.3390/s24196416](https://doi.org/10.3390/s24196416); [doi 10.1109/ICDCS63083.2025.00079](https://doi.org/10.1109/ICDCS63083.2025.00079); [doi 10.1145/3643833.3656123](https://doi.org/10.1145/3643833.3656123); [arXiv 2105.01622](https://arxiv.org/abs/2105.01622); [doi 10.1109/TDSC.2023.3286608](https://doi.org/10.1109/TDSC.2023.3286608); [arXiv 2605.22122](https://arxiv.org/abs/2605.22122)

**Elements that are NOT new**
- Poisoning with no access to device, network or dataset, purely by changing the physical world: stated explicitly in Bait and Switch and Biometric Backdoors. — [arXiv 2011.04065](https://arxiv.org/abs/2011.04065), [arXiv 1905.09162](https://arxiv.org/abs/1905.09162)
- Physically attacking a sensor so that a continually learning edge model trains on false data: Ino et al. — [doi 10.3390/s24196416](https://doi.org/10.3390/s24196416)
- Fooling cheap mmWave radar with passive reflectors: CNS 2025 and ICDCS 2025. — [doi 10.1109/CNS66487.2025.11194981](https://doi.org/10.1109/CNS66487.2025.11194981)
- Vulnerability of pseudo-label, semi-supervised, test-time-adaptation and continual learners to poisoning in general: a large literature (DBLP: 27 semi-supervised titles, 53 continual/online/TTA titles). — [DBLP SPARQL](https://sparql.dblp.org/)
- The observation that automatic labellers inject systematic, self-amplifying label errors exploitable by an adversary: stated for NIDS-as-labeller in a 2026 conference paper. — [doi 10.34185/1991-7848.itmm.2026.01.069](https://doi.org/10.34185/1991-7848.itmm.2026.01.069)

**Elements for which no prior work was found**
- The labelling / teacher sensor as the attack surface (0 relevant hits for every teacher-sensor, auto-label, cross-modal-supervision phrasing in S2, arXiv, DBLP and Crossref).
- Label corruption that arises with every device honest, as distinct from clean-label input poisoning (Bait and Switch) and from direct label flipping (WiSec 2024).
- Any security analysis at all of radar-supervised WiFi sensing or other RF cross-modal supervision (0 of 99 S2 hits; 0 of 12 WiFi2Radar citers; maxVSTAR has no citers).
- The explicit argument that attestation, signing and secure hardware do not help (0 hits for attestation/trusted-sensor plus poisoning queries). Bait and Switch and Biometric Backdoors imply it but do not frame it that way in the text read.

**Query log (source, query, hit count, note). "FAILED" rows are failures, not nulls.**

*Semantic Scholar bulk search (title+abstract; syntax + AND, | OR)* — [S2bulk endpoint](https://api.semanticscholar.org/graph/v1/paper/search/bulk) — 53 queries, 0 failed

- `"physical-world data poisoning" | "physical world data poisoning" | "physical data poisoning" | "physical poisoning attack" | "physical poisoning attacks" | "physical-world poisoning" | "physically poisoning" | "physical-domain poisoning"` → 1
- `poisoning + ("sensor spoofing" | "spoofed sensor" | "sensor manipulation" | "physical attacks on sensors" | "signal injection" | "sensor attack" | "sensor tampering")` → 22
- `("auto-labeling" | "auto-labelling" | "automatic labeling" | "auto labeling" | "autolabeling" | "automatic annotation" | "auto-annotation") + (poisoning | backdoor | "adversarial attack" | spoofing)` → 10
- `("pseudo-label" | "pseudo-labels" | "pseudo label" | "pseudo labels" | "pseudo-labeling") + (poisoning | backdoor) + (physical | sensor | LiDAR | radar | "autonomous driving")` → 2
- `("cross-modal supervision" | "cross-modal distillation" | "cross-modal knowledge distillation" | "cross-modality supervision" | "cross-modal learning" | "cross-modal transfer") + (poisoning | backdoor)` → 2
- `("teacher sensor" | "teacher modality" | "labeling sensor" | "labelling sensor" | "supervisory sensor" | "teacher network" | "teacher model") + (spoofing | "physical attack" | "physical adversarial") + (poisoning | "training")` → 8
- `"self-supervised" + (robot | robotic | robotics) + (poisoning | backdoor)` → 3
- `("online adaptation" | "test-time adaptation" | "continual learning" | "online learning" | "lifelong learning" | "incremental learning" | "on-device learning") + poisoning + ("physical world" | "physical-world" | physically | "sensor spoofing" | "physical attack" | "physical attacks")` → 2
- `"LiDAR spoofing" + ("training data" | poisoning | "data collection" | "training set" | retraining)` → 0
- `("data engine" | "data flywheel" | "fleet learning" | "shadow mode" | "data closed loop" | "closed-loop data" | "data loop") + (poisoning | backdoor) ` → 2
- `"environmental poisoning" + (learning | model) | "environment poisoning" | "poisoning through the environment" | "environmental backdoor" | "poisoning the environment"` → 171
- `("label noise" | "label corruption" | "label manipulation" | "label poisoning" | "label flipping" | "label-flipping") + ("sensor spoofing" | "physical attack" | "physical-world" | "physical world" | "spoofing attack")` → 3
- `"clean-label" + (backdoor | poisoning) + ("physical world" | "physical-world" | "physical trigger" | "physical triggers" | "physical object")` → 9
- `(poisoning | backdoor) + ("WiFi sensing" | "Wi-Fi sensing" | "channel state information" | "wireless sensing" | mmWave | "millimeter wave" | "millimeter-wave" | "RF sensing") + (sensing | "activity recognition" | "gesture")` → 10
- `poisoning + ("anomaly detector" | "anomaly detection") + ("on-device" | "online learning" | adaptive | retraining | "concept drift") + (physical | sensor | sensors)` → 37
- `"boiling frog" | "boiling-frog" | "frog-boiling" | "frog boiling"` → 143
- `poisoning + ("indoor localization" | "indoor positioning" | "fingerprint database" | "radio map" | "fingerprinting localization")` → 11
- `(poisoning | "adversarial manipulation") + ("smart home" | thermostat | "home automation" | "occupancy detection" | "smart building")` → 77
- `"federated learning" + poisoning + ("sensor spoofing" | "manipulated sensor" | "physical attack" | "sensor attack" | "false data injection" | "physical-world" | "physical world" | "physical trigger")` → 11
- `poisoning + ("no access" | "without access" | "without accessing" | "without any access") + ("physical world" | "physical environment" | "physical scene" | physically | "physical objects")` → 37
- `("causative attack" | "causative attacks" | "training-time attack" | "training-time attacks") + ("physical world" | "physical-world" | sensor | sensors | "cyber-physical")` → 3
- `("weak supervision" | "weakly supervised" | "distant supervision" | "programmatic labeling" | "labeling function" | "labeling functions") + (poisoning | backdoor)` → 22
- `"label spoofing" | "label spoofing attack" | "spoofed labels" | "spoofed label" | "poisoned labels from"` → 9
- `(poisoning | backdoor) + ("imitation learning" | "learning from demonstration" | "robot learning" | "behavior cloning" | "behavioral cloning") + (physical | "real-world" | "real world")` → 6
- `poisoning + "autonomous driving" + ("online training" | "online learning" | "continual" | "fleet" | "crowdsourced" | "data collection")` → 4
- `poisoning + (crowdsensing | "crowd sensing" | "participatory sensing" | "mobile crowdsourcing") + (physical | spoofing | "sensor")` → 7
- `("pseudo-label" | "pseudo-labels" | "pseudo label" | "pseudo labels" | "auto-label" | "auto-labels") + ("adversarial attack" | "adversarial attacks" | spoofing) + (LiDAR | "3D object detection" | "autonomous driving" | radar)` → 2
- `"ground truth" + (spoofing | spoofed) + poisoning + (sensor | sensors)` → 0
- `poisoning + perception + ("physical world" | "physically realizable" | "physical-world") + (training | "training data")` → 3
- `"untrusted teacher" | "malicious teacher" | "compromised teacher" | "poisoned teacher" | "adversarial teacher" | "backdoored teacher"` → 73
- `("sensor attestation" | "trusted sensor" | "trusted sensing" | "signed sensor" | "attested sensor" | "data provenance") + (poisoning) + (physical | "analog")` → 4
- `("transduction attack" | "transduction attacks" | "out-of-band signal injection" | "analog sensor" | "sensor spoofing") + ("training data" | "data poisoning" | "poisoning attack" | "model training" | "training phase" | "training time")` → 10
- `("self-training" | "self training" | "domain adaptation" | "source-free") + (poisoning | backdoor) + (physical | sensor | LiDAR | "autonomous driving" | "physical world")` → 5
- `("radar" + "WiFi" | "radar" + "Wi-Fi" | mmWave + "CSI") + ("cross-modal" | "cross-modality" | supervision | "teacher") + (attack | security | poisoning | adversarial | spoofing)` → 2
- `"physical backdoor" | "physical backdoors" | "physical-world backdoor" | "physical world backdoor" | "physical backdoor attack"` → 43
- `(poisoning | backdoor) + (LiDAR | "point cloud" | radar) + (physical | "real-world" | "real world") + ("training" | "data collection")` → 14
- `"data poisoning" + "physical" + ("reflector" | "reflectors" | "fan" | "metasurface" | "intelligent reflecting surface" | "RIS" | "corner reflector")` → 1
- `("adversarial" | attack) + ("multi-modal" | multimodal | "cross-modal" | "sensor fusion") + ("self-supervised" | "self-supervision" | "co-training" | "mutual learning") + poisoning + (sensor | sensors)` → 0
- `"online" + "poisoning" + ("drift" | "adaptation") + ("spoofing" | "physical attack" | "sensor")  + ("cyber-physical" | "IoT" | "robot")` → 0
- `("human activity recognition" | "activity recognition" | "HAR") + (poisoning | backdoor) + (physical | "label" | sensor)` → 27
- `("streetview" | "map" | "HD map" | "crowdsourced map" | "SLAM") + "data poisoning" + (physical | "sensor" | spoofing)` → 7
- `"adversarial" + "environment" + ("label" | "supervision") + ("automatically labeled" | "automatically labelled" | "automatic labels" | "self-labeling" | "self-labelling" | "self-labeled")` → 5
- `poisoning + ("reinforcement learning") + ("physical world" | "physical-world" | "physical environment" | "physically") + (robot | sensor | "autonomous")` → 1
- `("model poisoning" | "data poisoning" | "poisoning attack") + ("physical layer" | "over-the-air" | "over the air") + (sensing | "training")` → 12
- `poisoning + ("template update" | "template updating" | "self-update" | "template poisoning") + (physical | presentation | sensor)` → 2
- `(poisoning | "poisoned") + (radar | LiDAR | camera) + ("teacher" | "pseudo-label" | "pseudo-labels" | "auto-label" | "cross-modal") + (spoofing | physical | "sensor attack")` → 0
- `"physical" + "poisoning" + ("training-time" | "training time" | "training phase" | "learning phase") + (sensor | sensors) + (attacker | adversary)` → 0
- `("online learning" | "online training" | "fine-tuned online" | "continual") + poisoning + ("physical environment" | "physical scene" | "physical objects" | "environmental perturbations")` → 3
- `("cross-modal" | "cross-modality") + ("supervision" | "distillation" | "pseudo-label" | "teacher") + ("WiFi" | "Wi-Fi" | CSI | RF | radar | mmWave) + (security | attack | adversarial | robustness | spoofing | poisoning | trust)` → 99
- `"sensor" + ("labels" | "labeling" | "annotation") + "automatically" + ("spoofing" | "adversary" | "tamper" | "manipulate") + "training" + (poisoning | "poisoned")` → 0
- `("spectrum sensing") + ("data falsification" | Byzantine) + ("learning-based" | "machine learning" | "deep learning") + (training | poisoning)` → 8
- `("learning thermostat" | "smart thermostat" | "occupancy") + (poisoning | adversarial) + (learning | schedule) + attack + (physical | sensor)` → 4
- `("data poisoning" | "poisoning attack") + sensor + physical + (acoustic | laser | electromagnetic | ultrasound | infrared | magnetic) + (training | "on-device" | retraining | "online learning")` → 2

*arXiv website search, abstract field, newest first* — [arXiv-web(abstract field) endpoint](https://arxiv.org/search/) — 106 queries, 0 failed

- `poisoning AND "physical environment"` → 5
- `poisoning AND ("physical environment" OR "physical scene")` → INVALID ; parenthesised OR not supported by arXiv simple search; zero is an artefact, not a null
- `"physical-world data poisoning"` → 0
- `"physical data poisoning"` → 0
- `"physical poisoning"` → 0
- `"physical-world poisoning"` → 0
- `poisoning AND "sensor spoofing"` → 4
- `poisoning AND "physical attack" AND sensor` → 2
- `poisoning AND "physical attacks" AND sensors` → 2
- `poisoning AND "signal injection"` → 0
- `poisoning AND "auto-labeling"` → 0
- `poisoning AND "auto-labelling"` → 0
- `backdoor AND "auto-labeling"` → 0
- `poisoning AND "automatic labeling"` → 1
- `poisoning AND "pseudo-label" AND physical` → 0
- `poisoning AND "pseudo-labels" AND sensor` → 0
- `poisoning AND "pseudo-labels" AND LiDAR` → 0
- `poisoning AND "cross-modal supervision"` → 0
- `poisoning AND "cross-modal distillation"` → 0
- `backdoor AND "cross-modal distillation"` → 0
- `poisoning AND "cross-modal" AND sensor AND supervision` → 0
- `poisoning AND teacher AND student AND sensor` → 0
- `spoofing AND teacher AND student AND sensor` → 1
- `poisoning AND "self-supervised" AND robot` → 0
- `poisoning AND "test-time adaptation" AND physical` → 0
- `poisoning AND "online adaptation"` → 1
- `poisoning AND "continual learning" AND "physical world"` → 0
- `poisoning AND "continual learning" AND sensor` → 1
- `poisoning AND "online learning" AND physical AND sensor` → 0
- `poisoning AND "on-device learning"` → 1
- `LiDAR AND spoofing AND poisoning` → 0
- `LiDAR AND spoofing AND "training data"` → 0
- `poisoning AND "data engine"` → 0
- `poisoning AND "data flywheel"` → 0
- `poisoning AND "fleet learning"` → 0
- `"environmental poisoning"` → 0
- `"environment poisoning"` → 5
- `poisoning AND "through the environment"` → 0
- `"label noise" AND "sensor spoofing"` → 0
- `"label flipping" AND "physical attack"` → 0
- `poisoning AND "physical scene"` → 1
- `poisoning AND "physical world" AND "data collection"` → 0
- `backdoor AND "physical world" AND "data collection"` → 0
- `poisoning AND "without access" AND physical` → 0
- `poisoning AND "no access" AND physical` → 10
- `"clean-label" AND backdoor AND "physical"` → 8
- `poisoning AND "Wi-Fi sensing"` → 0
- `poisoning AND "WiFi sensing"` → 0
- `poisoning AND "channel state information"` → 1
- `backdoor AND "channel state information"` → 0
- `poisoning AND mmWave AND sensing` → 0
- `backdoor AND mmWave` → 0
- `poisoning AND radar AND training AND physical` → 0
- `"boiling frog"` → 5
- `poisoning AND "indoor localization"` → 2
- `poisoning AND "smart home"` → 4
- `poisoning AND thermostat` → 0
- `poisoning AND "federated learning" AND "sensor spoofing"` → 2
- `poisoning AND "federated learning" AND "physical attack"` → 0
- `poisoning AND crowdsensing` → 2
- `poisoning AND "imitation learning" AND physical` → 0
- `poisoning AND "autonomous driving" AND "online"` → 1
- `"physical backdoor"` → 19
- `poisoning AND attested AND sensor` → 0
- `poisoning AND attestation AND sensor` → 0
- `poisoning AND "trusted hardware" AND sensor` → 0
- `poisoning AND "untrusted" AND "teacher"` → 1
- `"sensor spoofing" AND "training"` → 1
- `"transduction" AND attack AND "training data"` → 1
- `poisoning AND reflector` → 1
- `poisoning AND "physical" AND "anomaly detection" AND "online"` → 0
- `poisoning AND "self-training" AND physical` → 0
- `poisoning AND "domain adaptation" AND physical` → 0
- `poisoning AND "human activity recognition"` → 6
- `poisoning AND "weak supervision"` → 1
- `poisoning AND "labeling function"` → 3
- `poisoning AND "adversary" AND "physical environment"` → 3
- `"training-time" AND "physical" AND "sensor" AND attack AND spoofing` → 0
- `poisoning AND "camera" AND "LiDAR" AND label` → 1
- `adversarial AND "pseudo-labels" AND spoofing` → 1
- `poisoning AND "physical" AND "perfectly"` → 0
- `poisoning AND "ground truth" AND sensor AND spoof` → 0
- `poisoning AND "supervisory signal"` → 1
- `poisoning AND "learned from" AND "physical" AND "scene"` → 0
- `"cross-modal" AND "WiFi" AND radar AND attack` → 0
- `poisoning AND "embodied" AND "physical world" AND training` → 0
- `"data poisoning" AND "sensor" AND "physical" AND "retraining"` → 0
- `"data poisoning" AND "cyber-physical" AND "sensor" AND "online"` → 0
- `poisoning AND physical AND sensor` → 14
- `poisoning AND "physical world" AND training AND sensor` → 1
- `poisoning AND "template update"` → 1
- `poisoning AND spoofing AND label AND sensor` → 1
- `"poisoning" AND "labels" AND "radar"` → 2
- `"poisoning" AND "labels" AND "LiDAR"` → 2
- `poisoning AND "physically" AND "training data" AND attacker AND environment` → 1
- `backdoor AND "physical trigger" AND "data collection"` → 2
- `"self-supervised" AND "cross-modal" AND attack AND sensor AND spoofing` → 0
- `poisoning AND "without" AND "digital access"` → 0
- `"auto-labeling" AND attack` → 1
- `"pseudo-labels" AND "physical" AND attack AND adversary` → 0
- `poisoning AND "physical" AND "continual" ` → 9
- `poisoning AND "real-world" AND "online learning" AND sensor` → 0
- `"sensor" AND "poisoning" AND "adaptive" AND "physical" AND "spoofing"` → 1
- `"teacher" AND "spoofing" AND "LiDAR"` → 0
- `"cross-modal" AND "poisoning" AND "sensor"` → 0
- `poisoning AND "integrity" AND "physical" AND "sensing" AND "learning" AND "attestation"` → 0

*DBLP SPARQL, title regex, year >= 2012* — [DBLP endpoint](https://sparql.dblp.org/) — 64 queries, 0 failed

- `physical.{0,30}poison [>= 2012]` → 0
- `poison.{0,40}physical [>= 2012]` → 2
- `sensor.{0,20}poison [>= 2012]` → 1
- `poison.{0,30}sensor [>= 2012]` → 0
- `spoof.{0,40}(training|poison|label) [>= 2012]` → 18
- `(auto.?label|pseudo.?label).{0,50}(attack|poison|adversar|secur|backdoor) [>= 2012]` → 17
- `(attack|poison|adversar|backdoor).{0,50}(auto.?label|pseudo.?label) [>= 2012]` → 17
- `cross.?modal.{0,40}(poison|backdoor) [>= 2012]` → 5
- `(poison|backdoor).{0,40}cross.?modal [>= 2012]` → 3
- `(poison|backdoor).{0,40}(distillation|teacher) [>= 2012]` → 35
- `(self.?supervis).{0,40}(poison|backdoor) [>= 2012]` → 3
- `(poison|backdoor).{0,40}self.?supervis [>= 2012]` → 48
- `(test.?time adaptation|online adaptation|continual).{0,40}(poison|backdoor|attack) [>= 2012]` → 18
- `(poison|backdoor|attack).{0,40}(test.?time adaptation|continual learning|online learning) [>= 2012]` → 53
- `physical.{0,20}backdoor [>= 2012]` → 36
- `backdoor.{0,40}physical [>= 2012]` → 14
- `LiDAR.{0,40}(poison|backdoor) [>= 2012]` → 0
- `(poison|backdoor).{0,40}(LiDAR|point cloud|radar|mmWave|millimeter) [>= 2012]` → 35
- `(radar|mmWave|millimeter).{0,40}(poison|backdoor) [>= 2012]` → 0
- `(wi-?fi|CSI|wireless sensing).{0,40}(poison|backdoor) [>= 2012]` → 1
- `(poison|backdoor).{0,40}(wi-?fi|CSI|wireless sensing|human activity) [>= 2012]` → 7
- `environment.{0,20}poison [>= 2012]` → 11
- `poison.{0,30}environment [>= 2012]` → 8
- `boiling frog [>= 2012]` → 4
- `(fingerprint|localization|localisation).{0,40}poison [>= 2012]` → 3
- `poison.{0,40}(fingerprint|localization|localisation) [>= 2012]` → 2
- `(crowdsens|crowdsourc|participatory).{0,40}poison [>= 2012]` → 1
- `poison.{0,40}(crowdsens|crowdsourc|participatory|truth discovery) [>= 2012]` → 12
- `(spectrum sensing).{0,40}(falsification|poison) [>= 2012]` → 31
- `(smart home|thermostat|IoT).{0,40}poison [>= 2012]` → 11
- `poison.{0,40}(smart home|thermostat|IoT) [>= 2012]` → 32
- `poison.{0,50}(autonomous driving|autonomous vehicle|robot) [>= 2012]` → 11
- `(autonomous driving|autonomous vehicle|robot).{0,50}poison [>= 2012]` → 5
- `data engine [>= 2012]` → 300
- `label.{0,20}(spoof|tamper) [>= 2012]` → 5
- `(semi.?supervised).{0,40}(poison|backdoor) [>= 2012]` → 2
- `(poison|backdoor).{0,40}semi.?supervised [>= 2012]` → 27
- `unlabeled.{0,30}(poison|backdoor) [>= 2012]` → 5
- `sensor.{0,30}(supervis|label).{0,40}(attack|adversar) [>= 2012]` → 0
- `poison.{0,40}(trajectory|map|SLAM|occupancy) [>= 2012]` → 2
- `(physical|real.world).{0,30}(data poisoning|clean.label) [>= 2012]` → 0
- `out.of.band.{0,30}(signal|attack) [>= 2012]` → 12
- `(poison|backdoor).{0,40}(imitation|behavior cloning|behaviour cloning|vision-language-action|VLA|embodied) [>= 2012]` → 19
- `(knowledge distillation).{0,40}(attack|poison|backdoor) [>= 2012]` → 19
- `cyber-physical.*poison [>= 2012]` → 0
- `poison.*cyber-physical [>= 2012]` → 1
- `physical.{0,15}(domain|world|layer|realiz).*poison [>= 2012]` → 0
- `poison.*(physical world|physical domain|real world|in the wild) [>= 2012]` → 2
- `training.{0,30}(spoof|sensor attack) [>= 2012]` → 15
- `label.{0,25}(sensor|radar|lidar).{0,40}(attack|spoof|poison|adversar) [>= 2012]` → 4
- `(attack|spoof|adversar).{0,40}(labeling|labelling|annotation|ground.truth) [>= 2012]` → 56
- `(poison|backdoor).*(perception|object detection|3D) [>= 2012]` → 90
- `on-device learning.*(attack|poison) [>= 2012]` → 1
- `(attack|poison).*on-device learning [>= 2012]` → 1
- `(learning|adaptive).{0,20}thermostat [>= 2012]` → 17
- `poison.*(anomaly detect|intrusion detect).*(online|adaptive|sensor) [>= 2012]` → 1
- `(online|adaptive|incremental).*(anomaly|intrusion).*poison [>= 2012]` → 2
- `poison.*(wearable|activity recognition|gesture|sensing) [>= 2012]` → 19
- `physical.*(adversarial|attack).*(training|learning phase|data collection) [>= 2012]` → 5
- `(supervis|teacher).{0,20}(radar|lidar|camera|sensor).*(attack|poison|spoof) [>= 2012]` → 7
- `(mislead|fool|deceiv).*(auto.?label|pseudo.?label|teacher|supervis) [>= 2012]` → 7
- `sensor.*(spoof|inject).*(learn|train|adapt) [>= 2012]` → 2
- `(learn|train|adapt).*(sensor spoof|signal injection) [>= 2012]` → 6
- `wi-?fi.*radar|radar.*wi-?fi [>= 2012]` → 58

*DBLP SPARQL, venue listings* — [DBLP-venue endpoint](https://sparql.dblp.org/) — 5 queries, 0 failed

- `venues=USENIX Security Symposium/SP/CCS/NDSS year>=2024 title~/poison|backdoor|spoof|sensor|physical|lidar|radar|label|mmwave|wi-?fi|autonomous|percept|injection|camera|drone|robot|adaptation|continual|distill|teacher|supervis/` → 285
- `venues=CVPR/ICCV/NeurIPS/ICML/ICLR/CoRL year>=2024 title~/poison|backdoor/` → 205
- `venues=CVPR/ICCV/NeurIPS/ICML/ICLR/CoRL year>=2024 title~/spoof|physical.{0,25}(attack|advers)|(attack|advers).{0,40}physical/` → 29
- `venues=MobiCom/SenSys/MobiSys/WISEC/IPSN/AsiaCCS/ACSAC/RAID/EuroS&P/SaTML/AISec@CCS/Proc. ACM Interact. Mob. Wearable Ubiquitous Technol./INFOCOM/ICRA/IROS/RSS/DSN/ESORICS/IEEE Trans. Inf. Forensics Secur./IEEE Trans. Dependable Secur. Comput./IEEE Trans. Mob. Comput./IEEE Internet Things J. year>=2024 title~/poison|backdoor/` → 338
- `venues=MobiCom/SenSys/MobiSys/WISEC/IPSN/AsiaCCS/ACSAC/RAID/EuroS&P/SaTML/AISec@CCS/Proc. ACM Interact. Mob. Wearable Ubiquitous Technol./INFOCOM/ICRA/IROS/RSS/DSN/ESORICS/IEEE Trans. Inf. Forensics Secur./IEEE Trans. Dependable Secur. Comput./IEEE Trans. Mob. Comput./IEEE Internet Things J. year>=2024 title~/spoof.{0,60}(learn|train|label|model)|physical.{0,25}(attack|advers)|(pseudo|auto).?label|cross.?modal/` → 176

*Crossref query.bibliographic, from 2012, top 15 inspected (count = total matches, mostly noise)* — [Crossref endpoint](https://api.crossref.org/works) — 30 queries, 0 failed

- `physical-world data poisoning attack training sensor` → 5244630
- `data poisoning by physical attack on sensors` → 3685774
- `sensor spoofing poisoning machine learning training` → 3285872
- `poisoning via sensor on-device learning` → 3687076
- `auto-labeling pipeline attack poisoning` → 218171
- `auto-labelling security adversarial pseudo-label LiDAR` → 856023
- `pseudo-label poisoning physical` → 1371705
- `cross-modal supervision attack poisoning` → 854972
- `teacher sensor spoofing student model` → 2981352
- `poisoning cross-modal knowledge distillation` → 1421626
- `self-supervised robot learning poisoning` → 3297981
- `poisoning online adaptation physical world` → 3322733
- `LiDAR spoofing training data poisoning` → 2638894
- `camera LiDAR auto-label attack` → 287570
- `data engine poisoning autonomous driving` → 2482890
- `poisoning continual learning physical world sensor` → 4934643
- `environmental poisoning machine learning physical environment attacker` → 5903822
- `poisoning through the environment training data physical` → 5798860
- `label noise attack sensor spoofing` → 677502
- `online training data poisoning autonomous driving physical` → 4763535
- `physical adversarial attack on neural network training` → 3152557
- `boiling frog poisoning online anomaly detector` → 942622
- `poisoning WiFi fingerprint database indoor localization attack` → 464097
- `adversarial manipulation learning thermostat occupancy` → 2370133
- `WiFi CSI mmWave radar cross-modal supervision security attack` → 1531982
- `physical backdoor mmWave radar human activity recognition reflector` → 4039909
- `poisoning crowdsourced sensing physical spoofing` → 1765107
- `trusted sensor attestation does not prevent physical data poisoning` → 4018286
- `clean-label backdoor physical object placed in scene data collection` → 3762030
- `poisoning imitation learning robot physical environment demonstration` → 4508657

*Semantic Scholar citations endpoint (count = citing papers retrieved)* — [S2cit endpoint](https://api.semanticscholar.org/graph/v1/paper/) — 21 queries, 0 failed

- `Cao2019 LiDAR spoofing (CCS19)` → 693
- `Carlini2021 Poisoning unlabeled SSL (USENIX21)` → 87
- `Cong2024 Test-time poisoning TTA (S&P24)` → 14
- `Wu2023 Uncovering adversarial risks of TTA (ICML23)` → 15
- `WiFi2Radar (IoT-J 2024)` → 12
- `maxVSTAR (arXiv 2510.26146)` → 0
- `WiSec24 mmWave label flipping` → 5
- `Wenger2021 physical backdoor (CVPR21)` → 281
- `PyCRA (CCS15)` → 176
- `Ino2024 Sensors physical attacks on sensors poisoning` → 5
- `JSP2024 feasibility on-device learning poisoning physical` → 2
- `Bait and Switch 2020` → 16
- `Baracaldo2017 provenance defence (AISec17)` → 131
- `Kloft&Laskov online anomaly detection under adversarial impact` → 161
- `ANTIDOTE (IMC09)` → 432
- `Kravchik2022 poisoning online anomaly detectors ICS` → 24
- `ICDCS25 physical backdoor mmWave HAR` → 1
- `ICC23 incremental gray-box physical adversarial attack on NN training` → 7
- `Wenger2022 natural physical backdoors (NeurIPS22)` → 29
- `DSN23 poisoning online learning filters` → 1
- `Lovisotto2020 Biometric Backdoors (EuroS&P20)` → 46

*Semantic Scholar title match (used to resolve seed and candidate papers)* — [S2match endpoint](https://api.semanticscholar.org/graph/v1/paper/search/match) — 24 queries, 2 failed

- `Test-Time Poisoning Attacks Against Test-Time Adaptation Models` → 1 ; matched: Test-Time Poisoning Attacks Against Test-Time Adaptation Models (2023) cites=14
- `WiFi2Radar: Orientation-Independent Single-Receiver WiFi Sensing via WiFi to Radar Translation` → 1 ; matched: WiFi2Radar: Orientation-Independent Single-Receiver WiFi Sensing via WiFi to Radar Translation (2024) cites=12
- `Securing Contrastive mmWave-based Human Activity Recognition against Adversarial Label Flipping` → 1 ; matched: Securing Contrastive mmWave-based Human Activity Recognition against Adversarial Label Flipping (2024) cites=5
- `Bait and Switch: Online Training Data Poisoning of Autonomous Driving Systems` → 1 ; matched: Bait and Switch: Online Training Data Poisoning of Autonomous Driving Systems (2020) cites=16
- `Online Anomaly Detection under Adversarial Impact` → 1 ; matched: Online Anomaly Detection under Adversarial Impact (2010) cites=161
- `ANTIDOTE: understanding and defending against poisoning of anomaly detectors` → 1 ; matched: ANTIDOTE: understanding and defending against poisoning of anomaly detectors (2009) cites=432
- `Physical Backdoor Attacks against mmWave-based Human Activity Recognition` → 1 ; matched: Physical Backdoor Attacks against mmWave-based Human Activity Recognition (2025) cites=1
- `An Incremental Gray-box Physical Adversarial Attack on Neural Network Training` → 1 ; matched: An Incremental Gray-Box Physical Adversarial Attack on Neural Network Training (2023) cites=7
- `Finding Naturally Occurring Physical Backdoors in Image Datasets` → 1 ; matched: Finding Naturally Occurring Physical Backdoors in Image Datasets (2022) cites=29
- `Poisoning Online Learning Filters by Shifting on the Move` → 1 ; matched: Poisoning Online Learning Filters by Shifting on the Move (2023) cites=1
- `An Incremental Gray-box Physical Adversarial Attack on Neural Network Training` → 1 ; matched: An Incremental Gray-Box Physical Adversarial Attack on Neural Network Training (2023) cites=7
- `Poisoning Online Learning Filters by Shifting on the Move` → 1 ; matched: Poisoning Online Learning Filters by Shifting on the Move (2023) cites=1
- `Can't Boil This Frog: Robustness of Online-Trained Autoencoder-Based Anomaly Detectors to Adversarial Poisoning Attacks` → 1 ; matched: Can't Boil This Frog: Robustness of Online-Trained Autoencoder-Based Anomaly Detectors to Adversarial Poisoning Attacks (2020) cites=2
- `Black-box backdoor attack with everyday physical object in mobile crowdsourcing` → 1 ; matched: Black-box backdoor attack with everyday physical object in mobile crowdsourcing (2024) cites=3
- `Context-Aware Spatiotemporal Poisoning Attacks on Wearable-Based Activity Recognition` → 1 ; matched: Context-Aware Spatiotemporal Poisoning Attacks on Wearable-Based Activity Recognition (2024) cites=4
- `A Critical Survey of Backdoor and Data-Poisoning Training-Time Attacks in Robotic and AI-CPS` → FAILED ; http 404
- `Hidden in Plain Sound: Environmental Backdoor Poisoning Attacks on Whisper, and Mitigations` → 1 ; matched: Hidden in Plain Sound: Environmental Backdoor Poisoning Attacks on Whisper, and Mitigations (2024) cites=4
- `State Backdoor: Towards Stealthy Real-world Poisoning Attack on Vision-Language-Action Model in State Space` → 1 ; matched: State Backdoor: Towards Stealthy Real-world Poisoning Attack on Vision-Language-Action Model in State Space (2026) cites=11
- `Label-Free Poisoning Attack Against Deep Unsupervised Domain Adaptation` → 1 ; matched: Label-Free Poisoning Attack Against Deep Unsupervised Domain Adaptation (2024) cites=5
- `Towards Clean-Label Backdoor Attacks in the Physical World` → FAILED ; http 404
- `Biometric Backdoors: A Poisoning Attack Against Unsupervised Template Updating` → 1 ; matched: Biometric Backdoors: A Poisoning Attack Against Unsupervised Template Updating (2019) cites=46
- `Adversarial Trust Poisoning in Vehicular Collaborative Perception` → 1 ; matched: Adversarial Trust Poisoning in Vehicular Collaborative Perception (2026) cites=0
- `BadMDA: Towards Backdoor Injection during Domain Adaptation to Collapse Multi-Agent Perception` → 1 ; matched: BadMDA: Towards Backdoor Injection during Domain Adaptation to Collapse Multi-Agent Perception (2025) cites=2
- `Causative Cyberattacks on Online Learning-Based Automated Demand Response Systems` → 1 ; matched: Causative Cyberattacks on Online Learning-Based Automated Demand Response Systems (2021) cites=19

*arXiv API (all failed)* — [arXiv endpoint](https://export.arxiv.org/api/query) — 4 queries, 4 failed

- `all:"physical-world data poisoning" OR all:"physical data poisoning" OR all:"physical poisoning"` → FAILED ; http 429
- `abs:poisoning AND abs:"sensor spoofing"` → FAILED ; http 429
- `abs:poisoning AND (abs:"physical attack" OR abs:"physical attacks") AND (abs:sensor OR abs:sensors)` → FAILED ; http 429
- `(abs:"auto-labeling" OR abs:"auto-labelling" OR abs:"automatic labeling" OR abs:"auto labeling") AND (abs:poisoning OR abs:backdoor OR abs:spoofing)` → FAILED ; http 429

*OpenAlex* — [OpenAlex endpoint](https://api.openalex.org/works) — 1 query (`physical backdoor attack`), FAILED, HTTP 429 "Insufficient budget"; not retried.

*General web search (sanity check only)* — 2 queries: one on the ICDCS 2025 paper's threat model (no detail found), one on the exact concept (closest result: Bait and Switch).

### Inferences
- Recommended honest positioning: "physical-world poisoning of online learners is known for a model's own inputs (Patel 2020; Lovisotto 2020; Ino 2024); we show the supervision channel is a distinct and so far unstudied surface, where the attacker never touches the student's modality". Claiming to be first at "poisoning a perfectly secure device" would be overstated.
- The first demonstration should be distinguished from ICDCS 2025 on two axes: the radar is the teacher, not the victim input; and the damage appears in a different modality (WiFi CSI) that the attacker never touches.
- The null result is robust to phrasing (about 20 distinct phrasings, four indexes) but not to depth: only titles and abstracts were matched, so a paragraph-level mention in an autonomous-driving auto-labelling paper or a survey could exist.

### Gaps
- OpenAlex: every request failed (HTTP 429, free daily budget exhausted); no OpenAlex results at all.
- arXiv API: all 4 attempted queries failed with HTTP 429; the remaining 33 planned API queries were abandoned and replaced by 104 website abstract-field queries. One parenthesised-OR website query returned an artefactual zero and is marked INVALID in the log; three earlier WebFetch-based website queries with nested parentheses also returned artefactual zeros and were discarded.
- Semantic Scholar: bulk search matches title and abstract only; the relevance-ranked endpoint was not used; 2 of 24 title matches failed (the TechRxiv survey and "Towards Clean-Label Backdoor Attacks in the Physical World").
- DBLP: title-only regex; a first run of 44 regexes returned all zeros because of a faulty year filter and was discarded and rerun (the log shows the rerun). Several regex result sets hit the display limit and were read through keyword filters.
- Crossref: only the top 15 results per query were inspected, out of result sets in the thousands to millions, so Crossref contributes little to the null.
- Not searched: Google Scholar, IEEE Xplore and ACM DL full text, patents, theses, non-English venues, automotive industry white papers on auto-labelling security.
- Unverified details that could change the verdict: ICDCS 2025 threat model; the ESWA 2025 crowdsourcing physical-object backdoor; the TechRxiv 2025 robotics/CPS training-time attack survey; Ino et al. related work.
