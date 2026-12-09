# Device-free indoor localisation of people with WiFi (CSI/RSSI), with emphasis on 4 to 6 ESP32 nodes

Notes compiled 13 October 2026. Reading conventions:

- **[PR]** peer-reviewed; **[PP]** preprint, not peer-reviewed (arXiv/ResearchGate); **[HOB]** hobbyist/open-source; **[VEN]** vendor or press.
- "Abstract/snippet only" means I did not read the full text; the number comes from an abstract or a search summary. Several publisher pages (ResearchGate, Wiley, MDPI) returned HTTP 403, so those entries are snippet-level.
- Anything I recall but could not source in this session is in a Gaps list, labelled as unverified recollection. Do not cite those without checking.

## 1. Foundational and recent works: RTI, CSI fingerprinting, model-based methods

### Takeaway
Device-free localisation (DFL) is a mature, heavily published field (2009 onwards): RTI with dozens of RSSI nodes reaches roughly sub-metre to 1 m, and CSI model-based or fingerprint systems on Intel 5300 class hardware report roughly 0.5 to 1 m median with only a few links. "Compare live signal with an empty-room baseline, then localise geometrically or by fingerprint" is the standard formulation of the field, not a new idea.

### Cited Findings
**Radio tomographic imaging (RSSI, many nodes)**
- [PR/PP] Wilson and Patwari, "Through-Wall Motion Tracking Using Variance-Based Radio Tomography Networks" (arXiv 29 Sep 2009): uses motion-induced RSS variance in a peer-to-peer network plus a Kalman filter; experiment with a 34-node through-wall system covering 780 sq ft. The method keys on motion-induced variance, i.e. it is designed for moving targets. — [arXiv 0909.5417](https://arxiv.org/abs/0909.5417)
- [VEN/press, 2009] Coverage of the same tests says moving objects were located "to within a meter or so". — [MIT Technology Review](https://www.technologyreview.com/2009/10/01/29714/wireless-network-modded-to-see-through-walls/)
- [HOB, secondary citation] A 2026 hobby repo summarises Patwari and Wilson (IEEE TMC 2010) as about 0.9 m through-wall error with signal-strength-only radios. Secondary; verify in the paper. — [wisent README](https://github.com/jussi-modernpath/wisent)
- [PR] Wilson and Patwari, "Radio Tomographic Imaging with Wireless Networks": linear model mapping RSS attenuation on many links to an image; the authors note a person reflects and scatters as well as attenuates, their line-of-sight model ignores multipath, and they derive mean-squared-error bounds that depend on node geometry. — [SPAN lab PDF](https://span.ece.utah.edu/uploads/RTI_version_3.pdf)
- [PR] Zhao, Patwari, Phillips, Venkatasubramanian, "Radio tomographic imaging and tracking of stationary and moving people via kernel distance" (IPSN, 8 to 11 April 2013): states that many RTI systems cannot locate stationary people; proposes comparing a long-term RSS histogram (link unobstructed) with a short-term histogram using kernel distance, locating stationary or moving people without an explicit empty-room calibration; five experiments, outperforming prior systems in non-line-of-sight settings. — [IEEE Xplore](https://ieeexplore.ieee.org/document/6917565); [author PDF](https://www-old.cs.utah.edu/~jeffp/papers/RTI+KD-ipsn13.pdf)
- [PR, 2026, snippet only] Jabbar et al., "Deep Learning-Based Passive Localization System Using Radio Tomography Images and Wi-Fi RSSI" (Int. J. Distributed Sensor Networks, Wiley, 2026): mesh of 14 ESP32 transceiver nodes, multipath-sensitive RTI model plus a deep CNN. Its related-work reportedly cites a prior system with mean error under 78 cm in a 5 x 5 m testbed with 20 nodes (that prior work used 800/900 MHz to reduce multipath). — [Wiley](https://onlinelibrary.wiley.com/doi/10.1155/dsn/1877891)
- [PP, 2023] "Reconciling Radio Tomographic Imaging with Phaseless Inverse Scattering" uses SparkFun ESP32 Thing boards at 2.4 GHz with 6.6 dBi Yagi antennas, nodes 1.2 m above floor (RTI on ESP32 with RSSI is established). — [arXiv 2311.09633](https://arxiv.org/pdf/2311.09633)

**Model-based CSI (Fresnel, AoA, Doppler)**
- [PR] LiFS (Wang et al., "Low human-effort device-free localization with fine-grained subcarrier information"): median 0.5 m line-of-sight and 1.1 m non-line-of-sight, without knowing most transceiver locations. — [Princeton record](https://collaborate.princeton.edu/en/publications/low-human-effort-device-free-localization-with-fine-grained-subca/)
- [PP, 2017] MFDL (multicarrier Fresnel penetration model, commodity WiFi cards): with only three transceivers, median error as low as 45 cm in an outdoor 36 m^2 area; notes a Fresnel zone is a few centimetres wide at 5 GHz so decimetre accuracy is plausible if the model holds. Note: outdoor, i.e. low multipath. — [arXiv 1707.07514](https://arxiv.org/html/1707.07514v1)
- [PR] Widar2.0 (MobiSys 2018): median location error 75 cm with a single link over a 6 m x 5 m area (per the authors' slides, via search summary; the slides host did not resolve when I tried to fetch). — [Widar2.0 slides](https://ct.cswu.me/papers/mobisys18_widar2.0_slides.pdf)
- [PP, 2021] A later passive-tracking paper characterises the lineage: Widar and IndoTrack are Doppler-frequency-shift methods whose tracking error accumulates over time; Widar2.0 removes random phase by cross-antenna CSI correlation; fingerprint approaches need a costly database. These are tracking systems for moving people. — [arXiv 2109.06006](https://arxiv.org/pdf/2109.06006)
- [PP, 2025] Multi-link MIMO DFL in distributed antenna networks: a two-node point-to-point setup shows large localisation error, i.e. one link alone is insufficient. — [arXiv 2505.04085](https://arxiv.org/pdf/2505.04085)

**CSI fingerprinting (device-free)**
- [PR] Pilot (Xiao et al.): described in reviews as the first passive device-free CSI fingerprinting system, exploiting temporal stability and frequency diversity of CSI. The author's thesis abstract claims CSI beats RSS for both device-based and device-free localisation by over 75 percent. — [Sensors 2019 review text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6679537/); [HKUST thesis abstract](https://cse.hkust.edu.hk/pg/defenses/S14/jxiao-07-03-2014.html)
- [PR] DeepFi (Wang et al., 2016) stores trained deep-network weights as fingerprints and uses an RBF-based probabilistic method online. Important: DeepFi is device-based (locates a WiFi device), not device-free. — [arXiv 1603.07080](https://arxiv.org/abs/1603.07080)
- [PR, 2019] "A Device-Free Indoor Localization Method Using CSI with Wi-Fi Signals" (Sensors 19(14):3233) reports decimetre-level device-free accuracy (snippet level). — [PMC6679537](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6679537/)
- [PP, 2020] CoMuTe: CNN-based device-free multiple-target localisation from CSI (multi-target has been attempted with fingerprints). — [arXiv 2003.05734](https://arxiv.org/pdf/2003.05734)

### Inferences
- The project's two candidate methods map directly onto two long-established families: baseline-subtraction RTI (2009 to 2013) and passive CSI fingerprinting (Pilot, about 2013). Neither the baseline idea nor nearest-neighbour matching is novel in itself.
- Headline accuracies come from very different regimes: RTI results use 20 to 34 nodes forming hundreds of crossing links; the 0.5 to 0.75 m few-link results rely on multi-antenna Intel 5300 NICs with phase/AoA/Doppler and mostly moving targets. Neither regime matches 4 to 6 single-antenna ESP32s observing one router.

### Gaps
- Unverified recollection (not sourced this session, check before citing): the original Wilson and Patwari RTI paper (IEEE TMC 2010) used 28 nodes around a roughly 21 ft square; MonoPHY (Abdel-Nasser et al., 2013) reported about 1.36 m median with a single stream; IndoTrack (IMWUT 2017) about 35 cm median trajectory error; MaTrack (UbiComp 2016) about 0.6 m median; DeepFi about 0.9 to 1.8 m (device-based). I could not confirm any of these figures from a primary source here.
- Exact node counts and error values for the kernel-distance RTI paper were not retrievable (ResearchGate 403); the author PDF linked above should contain them.
- Pilot's own error distances not found.

## 2. ESP32 CSI and other sub-10-dollar hardware for device-free localisation or zone detection

### Takeaway
ESP32-based device-free localisation and zone occupancy have already been done, including with 3 to 5 nodes, but the evidence is thin and low-grade: mostly 2025 to 2026 preprints, one or two journal papers, and hobby repos, each in a single room with short-term evaluation. The closest prior art to this project is hobbyist (wisent, 5 ESP32-S3, stationary person, 0.75 m median leave-one-out) and uses node-to-node links rather than a home router.

### Cited Findings
- [PP, appears 2026, abstract only, venue unknown] "Device-Free Indoor Localization with ESP32 Wi-Fi CSI Fingerprints: Grid-Based Regression, Feature Modeling, and Multi-Link Experiments": three ESP32 transceivers around a 6 m x 4 m lab, CSI at 100 Hz, 35 grid points, two occupants; median error 0.45 m, 90th percentile under 0.9 m; compared against a kNN baseline; studies grid resolution and link count; sub-10 ms inference on a Raspberry Pi 4 edge node. — [ResearchGate 400251069](https://www.researchgate.net/publication/400251069_Device-Free_Indoor_Localization_with_ESP32_Wi-Fi_CSI_Fingerprints_Grid-Based_Regression_Feature_Modeling_and_Multi-Link_Experiments)
- [PP, appears 2026, abstract only] "Room-Level Occupancy Estimation via Wi-Fi CSI on ESP32 Nodes: A Multi-Zone Experimental Study": occupancy as multi-class over zones; for binary occupancy (zones 1 and 2 merged) XGBoost gets zone-averaged macro F1 of about 0.96; the three-class zone figure was not visible. — [ResearchGate 400250338](https://www.researchgate.net/publication/400250338_Room-Level_Occupancy_Estimation_via_Wi-Fi_Channel_State_Information_on_ESP32_Nodes_A_Multi-Zone_Experimental_Study_with_Formal_CSI-Occupancy_Modeling)
- [PR, 2025, snippet only] "From CSI to Coordinates: An IoT-Driven Testbed for Individual Indoor Localization" (Future Internet 17(9):395): ESP32 modules as fixed anchors, single access point, 2.4 GHz; more than 65% of positions classified with over 80% accuracy; corner and peripheral positions worst. This is the nearest peer-reviewed match to "ESP32 anchors plus one AP". — [MDPI](https://www.mdpi.com/1999-5903/17/9/395)
- [PR, 2026, snippet only] 14 ESP32 nodes in a mesh, RSSI-based RTI plus CNN (Jabbar et al.). — [Wiley](https://onlinelibrary.wiley.com/doi/10.1155/dsn/1877891)
- [HOB, secondary] The wisent author cites a 2025 Scientific Reports paper using a 14-node ESP32 setup with 92.5% localisation accuracy as the benchmark. Not verified by me; may be related to the Jabbar et al. line of work. — [wisent README](https://github.com/jussi-modernpath/wisent)
- [HOB, paused 30 Jul 2026] wisent: five single-antenna ESP32-S3 boards (about $8 each), node-to-node ESP-NOW mesh with TDM rounds at 50 Hz, 10 links (20 directed), in a furnished home. Stationary person, gain-calibrated, leave-one-out over five dwell positions: median 0.75 m, 5/5 quadrants correct; uncalibrated 3.05 m, 2/5 quadrants. Walking person: 2.7 to 2.8 m median, described as unsolved. Calibration: ten per-link gains and a geometry exponent fitted on four 20-second labelled dwells per deployment. No blind test against frozen calibration; drift over days not addressed. — [wisent README](https://github.com/jussi-modernpath/wisent)
- [HOB] wisent documented failures relevant to this project: (a) an ESP32 per-block LTF amplitude scaling toggle caused 92.9% empty-room false alarms until corrected (0.0% after, on one capture); (b) 3,442 beacons from consumer mesh APs yielded zero CSI because beacons go out at the 1 Mbps DSSS basic rate, so passively listening to router beacons gives no OFDM CSI; (c) signed per-link Doppler unusable on hardware. — [wisent README](https://github.com/jussi-modernpath/wisent)
- [HOB] IALR csi-motion-detection: ESP32-S3 motion detection, 95.54% leave-one-session-out; a two-node "which half of the room" feature exists but is explicitly unproven with no real-data accuracy. — [GitHub](https://github.com/IALR/csi-motion-detection)
- [PP, 2 Mar 2026] Khamaisi and Rodrigues, "Less is More: The Dilution Effect in Multi-Link Wireless Sensing": 9 ESP32-C3 nodes, full node-to-node graph of 72 directed links, TDMA at 1.4 Hz, 5 x 4 m living room, 12 days (2 to 13 Jan 2026), binary occupancy only. All-72-link ROC AUC 0.489; best single SNR-selected link 0.541; detection rates: empty 98%, motion 100%, stationary presence 38%. — [arXiv 2602.10823](https://arxiv.org/html/2602.10823v2)
- [PP, 29 Jul 2026] OpenCSI (Khamaisi, Sigg, Rodrigues): per-link dimensionless Z-score against that link's own quiet-period standard deviation, learned from a short empty-room bootstrap, with a maturity tag for drift/abstention; ESP32-S3, C3, C6; three rooms; binary occupancy F1 up to 0.99 zero-shot across rooms/chips vs 0.87 or failure for per-session normalisation. Stated limit: binary presence only; temporal-std normalisation removes the absolute magnitude needed to separate static from moving. — [arXiv 2607.26665](https://arxiv.org/abs/2607.26665)
- [PR/tool, 2020] Wi-ESP: a tool for CSI-based device-free WiFi sensing on ESP32 (enabling tooling has existed since about 2020). — [ResearchGate](https://www.researchgate.net/publication/341446512_Wi-ESP-A_tool_for_CSI-based_Device-Free_Wi-Fi_Sensing_DFWS)
- [HOB] ESPectre (francescopace): ESP32 CSI motion detection for Home Assistant on C6/C5/C3/S3/S2/classic ESP32; outputs motion and a movement score; documentation says it does not identify or count people or prove a room is empty, and advises one board per room. No zone or position output. — [GitHub](https://github.com/francescopace/espectre)
- [VEN/press, 2026] A MakeUseOf article claims only ESP32-C5 and C6 can detect stationary presence while the original ESP32, C3, S2 and S3 are limited to motion. Press claim, not verified against Espressif documentation; partially contradicted by wisent's stationary localisation on S3 and by the 38% stationary detection on C3 above. — [MakeUseOf](https://www.makeuseof.com/wi-fi-weird-new-smart-home-use-case-detecting-people/); contrast [wisent](https://github.com/jussi-modernpath/wisent)

### Inferences
- Well-trodden as of October 2026: ESP32 CSI motion/presence detection; ESP32 fingerprint localisation in one room with 3 nodes (preprint level); ESP32 RTI with about 14 nodes.
- Less well covered, on the evidence found: rigorous (multi-day, blind, frozen-calibration) evaluation of stationary-person zone classification with 4 to 6 ESP32-S3 nodes all sensing one unmodified home router. I found no peer-reviewed paper with exactly that configuration and evaluation protocol. This is a gap in evaluation rigour and configuration, not in concept.
- A zone-level target (e.g. 4 to 6 zones) is consistent with what low-cost hardware has shown: wisent got 5/5 quadrants but only with per-deployment calibration and in-sample-style evaluation.
- Practical prerequisite: the nodes must elicit OFDM frames from the router (e.g. ping replies or other traffic); beacon sniffing alone gave no CSI in the hobby report.

### Gaps
- Full texts of the two ResearchGate preprints, the MDPI paper and the Wiley paper were not accessible; authors, exact dates, whether subjects were stationary, and test protocols are unconfirmed.
- The "2025 Scientific Reports, 14 ESP32 nodes, 92.5%" paper was not located directly.
- No source found for ESP32-S3 specifically versus C5/C6 on stationary sensitivity beyond the press claim.

## 3. Link topology: star from one access point versus mesh of crossing links

### Takeaway
I found no paper that quantifies the localisation penalty of a single-AP star topology against a crossing-link mesh with the same node count. What the literature does establish is that RTI accuracy is bounded by node geometry, that links whose Fresnel zones miss the occupied area add noise, and that low-cost systems reporting localisation almost all use node-to-node links.

### Cited Findings
- [PR] RTI error bounds depend on node geometry; the imaging model assumes many links crossing each pixel. — [Wilson and Patwari RTI](https://span.ece.utah.edu/uploads/RTI_version_3.pdf)
- [PP, 2026] In a 9-node/72-link ESP32 mesh, concatenating all links performed no better than chance for occupancy (AUC 0.489) while the best single link reached 0.541; per-link median AUC 0.633, about 20% of link-days above 0.7 and about 11% below chance. The authors attribute this to links whose Fresnel zones miss activity regions ("dilution") but did not isolate the mechanism; the Top-1 vs All-72 difference is not significant (Wilcoxon p = 0.053). They claim link placement mattered 2.7x more than classifier choice (a figure in the paper says 6.5x, an internal inconsistency). — [arXiv 2602.10823](https://arxiv.org/html/2602.10823v2)
- [PP, 2026] The same paper proposes a first-Fresnel-radius check, r1 = sqrt(lambda d1 d2 / (d1 + d2)) with lambda about 0.125 m at 2.4 GHz, to predict informative links. Caution: it states about 0.5 m at the midpoint of a 4 m link, but its own formula gives about 0.35 m. — [arXiv 2602.10823](https://arxiv.org/html/2602.10823v2)
- [Review] Fresnel zones are ellipsoids with foci at transmitter and receiver, widest at the midpoint, where a person affects the link most. — [Application of Fresnel Zone Model in Wireless Sensing](https://www.researchgate.net/publication/387063588_Application_of_Fresnel_Zone_Model_in_Wireless_Sensing_Field)
- [PP, 2017] Three transceivers sufficed for 45 cm median with a Fresnel penetration model, outdoors. — [arXiv 1707.07514](https://arxiv.org/html/1707.07514v1)
- [PP, 2023] A through-wall presence paper notes that needing two APs per room is impractical for households, motivating single-AP designs. — [arXiv 2304.13105](https://arxiv.org/pdf/2304.13105)
- [HOB, 2026] Workaround demonstrated: ESP-NOW node-to-node TDM mesh gives 10 undirected links from 5 ESP32-S3 boards at about 59 frames/s per link; weak nodes (-77 dBm) starved under MCS5 backhaul. — [wisent](https://github.com/jussi-modernpath/wisent)
- [PP, 2026] Workaround demonstrated: server-assigned TDMA node-to-node sensing among 9 ESP32-C3; full cycle 720 ms (1.4 Hz), which the authors say is too slow for some motion. — [arXiv 2602.10823](https://arxiv.org/html/2602.10823v2)
- [PP, 2019] Zero-calibration DFL using participatory sensing (other devices' transmissions as extra links) exists as an idea for increasing link diversity. — [arXiv 1909.03551](https://arxiv.org/pdf/1909.03551)

### Inferences
- With N receivers and one router there are N links, all sharing a focus at the router; with N nodes meshed there are N(N-1)/2 links (10 for 5 nodes, 15 for 6). For attenuation/RTI-style geometry, star links fan out and never cross away from the router, so range along a ray is poorly constrained. This is my geometric reasoning, consistent with RTI theory, not a cited measurement.
- Fingerprinting does not need crossing lines: it only needs different zones to produce separable vectors across the N links x subcarriers, and indoor multipath helps with that. So the star concern applies strongly to the geometric method and weakly to the fingerprint method.
- A direct A/B comparison (same room, same nodes: star-to-router versus ESP-NOW mesh versus both, zone accuracy for a stationary person) appears to be unpublished at the 4 to 6 ESP32 scale. This would be a modest but real, evidence-supported contribution.
- "More links" is not automatically better: link selection or weighting is needed.

### Gaps
- No quantitative star-versus-mesh penalty found in the literature, after targeted searches.
- No source found on deliberately exploiting multipath/reflections to recover geometric diversity in single-AP ESP32 setups.

## 4. Stationary versus moving person

### Takeaway
Stationary people are the known hard case: variance and Doppler methods see only motion, and a still person can look like an empty room. Solutions exist (baseline/attenuation comparison, kernel-distance histograms, breathing detection, fingerprints), but on ESP32-class hardware reported stationary performance ranges from poor (38% detection) to promising but weakly evaluated (0.75 m leave-one-out).

### Cited Findings
- [PR, 2013] Many RTI systems cannot locate stationary people; kernel-distance RTI handles both stationary and moving. — [IEEE Xplore 6917565](https://ieeexplore.ieee.org/document/6917565)
- [PP, 2009] Variance-based RTI relies on motion-induced RSS variance. — [arXiv 0909.5417](https://arxiv.org/abs/0909.5417)
- [PP, 2023] A stationary person standing in a corner may not significantly disturb the channel, making CSI similar to an empty room, worse in non-line-of-sight; existing approaches typically need scenario-specific calibration of a human-free profile. — [arXiv 2304.13105](https://arxiv.org/pdf/2304.13105)
- [PR, 2015] DeMan (Wu et al., IEEE JSAC): uses breathing as the indicator of stationary presence; about 95% detection for both moving and stationary people, claimed about 30% better than prior methods; this is detection, not localisation, on Intel-class hardware. — [DeMan paper](https://ct.cswu.me/papers/JSAC15_Deman_paper.pdf)
- [PR] CSI-phase breathing-frequency estimation for static human detection: above 95% detection, 89.8% average evaluation accuracy. — [BIT publication record](https://pure.bit.edu.cn/en/publications/channel-state-information-based-device-free-stationary-human-dete)
- [PP, 2021] Doppler-based trackers (Widar, IndoTrack) accumulate error and are tracking systems for moving people. — [arXiv 2109.06006](https://arxiv.org/pdf/2109.06006)
- [PP, 2026] ESP32-C3 mesh: motion detected 100%, stationary presence 38%, at 1.4 Hz sampling. — [arXiv 2602.10823](https://arxiv.org/html/2602.10823v2)
- [PP, 2026] OpenCSI's temporal-standard-deviation normalisation cannot distinguish static from moving because it discards absolute magnitude. — [arXiv 2607.26665](https://arxiv.org/abs/2607.26665)
- [HOB, 2026] wisent reversed the usual pattern: stationary 0.75 m median (calibrated, leave-one-out), walking 2.7 to 2.8 m and unsolved; breathing estimates of 10 to 12 bpm had no ground truth and one earlier result was a filter artefact. — [wisent](https://github.com/jussi-modernpath/wisent)

### Inferences
- A stationary person must be located from the static (mean amplitude) change relative to an empty baseline, which is exactly the component most exposed to hardware gain changes (AGC, the LTF scaling toggle) and environmental drift. So stationary localisation and baseline drift are one coupled problem.
- The project's choice of stationary-person zone detection is the harder, less saturated end of the ESP32 literature; published ESP32 work is dominated by motion.
- Evaluation must include the "person in a zone that barely touches any link" case, which is where single-AP star geometry will fail.

### Gaps
- No peer-reviewed ESP32 result found that reports zone accuracy for stationary people with train and test separated by days.
- Whether ESP32-S3 CSI amplitude is stable enough (after gain correction) for multi-day static baselines is not established in sources found.

## 5. Fingerprint staleness and recalibration

### Takeaway
Staleness is acknowledged everywhere but rarely measured for device-free CSI; the few data points suggest degradation on the scale of days (room-level still working after four days while fine positioning fails; best link changing roughly every three days). Adaptation methods (few-shot transfer, MMD-based reconstruction, crowdsourced self-calibration, per-link online normalisation) exist, mostly validated on device-based localisation or binary presence.

### Cited Findings
- [PR, snippet] CSI magnitude can vary significantly over days while phase varies in seconds; a room classifier still worked four days after site survey but fine-grained positioning did not. — [PMC8513089](https://pmc.ncbi.nlm.nih.gov/articles/PMC8513089/)
- [PR, 2024/2025] "Wi-Fi CSI fingerprinting-based indoor positioning using deep learning and vector embedding for temporal stability" (Expert Systems with Applications): site survey weeks before testing, dataset over about 12 months; states most DNN-based CSI systems are not proven temporally stable. Device-based. — [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0957417424026691)
- [PR, 2024] Ada-LT IP: adaptive long-term WiFi localisation in evolving environments (device-based, RSS-oriented). — [PMC11398148](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11398148/)
- [PR, 2026] 5G CSI shows better long-term feature stability; WiFi CSI better short-term discriminability. — [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0925231226005114)
- [PP, 2026] Device-free ESP32: over 12 days the top-performing link changed among 4 links, shifting roughly every 3 days; suggested causes include multipath drift, temperature, houseplant growth and small furniture moves; authors recommend weekly recalibration. Binary occupancy only. — [arXiv 2602.10823](https://arxiv.org/html/2602.10823v2)
- [PP, Jan 2022] Chen and Chang, "Few-Shot Transfer Learning for Device-Free Fingerprinting Indoor Localization": notes fingerprint databases go stale and need periodic updating; a GNN-based few-shot method matches a CNN baseline with about 40x fewer labelled samples. — [arXiv 2201.12656](https://arxiv.org/pdf/2201.12656)
- [PP, 2019] CRISLoc: reconstructs a CSI fingerprint database from outdated fingerprints plus a few fresh measurements using maximum-mean-discrepancy transfer; about 0.29 m mean error in a 6 x 8 m lab. Device-based (smartphone). — [arXiv 1910.06895](https://arxiv.org/pdf/1910.06895)
- [WiP] DR-FSL: few-shot with fingerprint and distribution graphs reusing other scenes. — [CEUR-WS Vol-3581](https://ceur-ws.org/Vol-3581/91_WiP.pdf)
- [PP, 2021] Self-calibrating localisation with crowdsourced fingerprints and transfer learning. — [arXiv 2101.10527](https://ar5iv.labs.arxiv.org/html/2101.10527)
- [PP, 2026] OpenCSI: online per-link baseline from a short empty-room bootstrap, with maturity tags so downstream logic can abstain when baselines are unreliable. — [arXiv 2607.26665](https://arxiv.org/abs/2607.26665)
- [PR, 2013] Kernel-distance RTI avoids explicit empty-room calibration by maintaining a long-term histogram online. — [IEEE Xplore 6917565](https://ieeexplore.ieee.org/document/6917565)
- [PR, 2025] The generalisability survey lists domain adaptation, meta-learning, metric learning, augmentation, federated and continual learning as the technique families. — [arXiv 2503.08008](https://arxiv.org/abs/2503.08008v4)

### Inferences
- A longitudinal study (weeks) of stationary-person zone fingerprints on ESP32-S3, reporting accuracy versus fingerprint age and after deliberate furniture changes, would fill a gap the searches support: I found no such device-free measurement.
- The empty-room baseline is the cheapest thing to refresh automatically (e.g. whenever another sensor or a schedule indicates the room is empty). A natural, literature-suggested design is: refresh the baseline often, store fingerprints as deviations from baseline per link, and test whether that extends fingerprint life. Whether it actually works is an open empirical question, not something the sources demonstrate.
- A nearest-neighbour store makes incremental update trivial (append/expire vectors, no retraining), which fits few-shot recalibration; metric learning from the survey literature is the standard way to make such neighbours robust.

### Gaps
- No study found that directly measures device-free CSI localisation accuracy decay over days to weeks; evidence is device-based or presence-only.
- No source quantifying the effect of specific furniture changes on passive CSI fingerprints.

## 6. Comparison with similar-cost alternatives

### Takeaway
For zone-level location of a still person, cheap mmWave radar is the practical incumbent: the LD2450 class gives X/Y for up to three targets and the Aqara FP2 gives many zones with multi-person support. I found no independent head-to-head test against ESP32 CSI zone localisation, and nearly all comparative numbers are vendor or hobbyist claims.

### Cited Findings
- [HOB, guide] LD2450: tracks up to three targets with X/Y position, suited to zones such as desk versus sofa; weak on motionless bodies, so often paired with an LD2410 or LD2412. Aqara FP2: 30 zones plus multi-person over WiFi, at higher cost and with vendor firmware. — [atomic14 presence sensor guide](https://www.atomic14.com/esp32/sensors/presence-sensors/)
- [HOB, review] Aqara FP2 can run locally with Home Assistant after initial setup following a firmware update. — [SmartHomeScene review](https://smarthomescene.com/reviews/aqara-fp2-human-presence-sensor-review/)
- [HOB] ESPectre: about $7 of hardware, motion/presence only, environment-specific tuning, no zones. — [ESPectre GitHub](https://github.com/francescopace/espectre); [TeachMeMicro tutorial](https://www.teachmemicro.com/espectre-tutorial-motion-detection-using-wi-fi-signals-esp32-home-assistant/)
- [VEN] PIR: about $0.5 to 2 per component, $10 to 30 retail, binary, misses still people. 60 GHz presence sensors: $50 to 150 retail. — [presencesensor.com guide](https://presencesensor.com/blog/presence-detection-sensor-guide/)
- [VEN] PIR often misses still occupants; mmWave suits headcounts in meeting rooms; WiFi-based estimation is coarse (crowd size per floor, not reliably per room). — [Occuspace](https://www.occuspace.com/blog/6-workplace-occupancy-sensors-and-the-best-use-for-each)
- [VEN] Thermal sensing described as zone-level at desk granularity and approximate for counting. — [PointGrab](https://pointgrab.com/occupancy-sensor-technologies-compared/)
- [VEN] UWB radar can sense through light obstructions with high precision. — [RF Wireless World](https://www.rfwireless-world.com/terminology/uwb-radar-vs-passive-ir-vs-mmwave-radar-comparison)
- [PR/PP] UWB has a spectrum-coexistence issue relative to WiFi CSI sensing. — [SoK: Secure Human-centered Wireless Sensing](https://arxiv.org/pdf/2211.12087)

### Inferences
- On cost alone, 4 to 6 ESP32-S3 boards plus a Pi Zero cost more than a single LD2450-class radar that already outputs coordinates. WiFi CSI's defensible advantages are through-obstacle/non-line-of-sight coverage, no dedicated emitter, and reuse of existing radios, not accuracy or cost per room.
- An honest project should include a cheap mmWave radar as a baseline and/or as the automatic label source for fingerprints (radar-supervised CSI), which also addresses calibration cost.
- BLE (ESPresense-style) is device-based: it locates a carried beacon/phone, so it is not a like-for-like competitor for device-free sensing. (General knowledge; no source fetched this session.)

### Gaps
- No peer-reviewed or independent benchmark comparing WiFi CSI zone localisation with LD2450/FP2, thermal arrays (e.g. Grid-EYE/MLX90640) or PIR arrays at matched cost was found.
- LD2450/FP2 quantitative accuracy and current prices were not obtained from primary datasheets.
- ESPresense was not researched in this session.

## 7. Vector databases / ANN indexes for CSI fingerprints, and matching on edge hardware

### Takeaway
kNN and weighted-kNN matching against stored fingerprints is the classical online stage of fingerprinting, and retrieval-framed localisation is appearing in 2026 preprints. I found no work that stores device-free CSI fingerprints in a vector database or ANN index (FAISS/HNSW) on Pi Zero or microcontroller hardware; at this project's scale, though, exact brute-force kNN is sufficient, so an ANN index is engineering packaging rather than a research contribution.

### Cited Findings
- [PR] AmpFi-style systems use CSI amplitude fingerprints offline and improved weighted kNN online; kNN matching is standard. — [PMC10346970 review](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10346970/)
- [PP, Dec 2024] BiCSI: binary encoding plus fingerprint matching for WiFi positioning, CSI amplitudes captured on a Raspberry Pi 4B (compact codes for matching; device-based). — [arXiv 2412.02260](https://arxiv.org/pdf/2412.02260)
- [PP, 6 Mar 2026] "A Retrieval-Assisted Framework for Wireless Localization": a reference database of CSI fingerprints; channel charting embeds CSI in a low-dimensional latent space to retrieve nearby reference points, then a graph attention network estimates position. Abstract does not name a vector index, hardware, or whether it is device-free. — [arXiv 2603.06158](https://arxiv.org/abs/2603.06158)
- [PR, 2024/2025] Vector embedding of CSI used for temporal stability in device-based positioning. — [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0957417424026691)
- [PP, appears 2026] ESP32 three-link device-free fingerprinting with a kNN baseline and sub-10 ms inference on a Raspberry Pi 4. — [ResearchGate 400251069](https://www.researchgate.net/publication/400251069_Device-Free_Indoor_Localization_with_ESP32_Wi-Fi_CSI_Fingerprints_Grid-Based_Regression_Feature_Modeling_and_Multi-Link_Experiments)
- [HOB] kNN WiFi (RSSI, device-based) localisation implemented from scratch directly on an ESP32 with training data compiled into a header. — [GitHub joaocarvalhoopen](https://github.com/joaocarvalhoopen/Indoor_WiFi_Localization_in_ESP32_using_Machine_Leaning/blob/master/README.md)
- [HOB/manuscript] TinyML CSI activity recognition on a PSRAM-less classic ESP32: tiny networks use 8 to 13 kB arena, 9 to 68 ms per inference at 240 MHz (classification, not retrieval). — [GitHub esp32-csi-har-frontier](https://github.com/ahmadshahbazzz/esp32-csi-har-frontier)

### Inferences
- With, say, 6 zones x a few hundred stored vectors of a few hundred dimensions, exhaustive search is thousands of distance computations per query, trivial on a Pi Zero. ANN indexing solves a scale problem this project does not have; claiming novelty for "vector database" would not survive scrutiny.
- What the vector-store framing can legitimately offer: incremental add/expire of fingerprints without retraining, per-vector metadata (timestamp, baseline version) enabling age-aware matching, and distance-to-nearest-neighbour as an abstain/"unknown or stale" signal. Those are testable design hypotheses.
- The absence of a found paper on "ANN/vector DB for device-free CSI on edge hardware" is weak evidence of a gap, and more likely reflects that nobody needs it at room scale.

### Gaps
- Targeted searches for FAISS/HNSW with CSI returned nothing; absence of evidence, not proof of absence.
- Full text of the retrieval-assisted paper not read; index type and hardware unknown.

## 8. Open problems identified by surveys

### Takeaway
The dominant open problem is generalisation: models degrade across environments, devices, people and time, which translates into calibration cost. Multi-person sensing and long-term deployment remain unsolved in practice, particularly on single-antenna low-cost hardware.

### Cited Findings
- [PR, 2025; reported as IEEE Communications Surveys and Tutorials] "A Survey on Wi-Fi Sensing Generalizability" reviews 200+ papers since 2015: performance degrades for new users, devices or environments due to domain shift, driven by device heterogeneity, human body diversity and environmental diversity; future directions are large-scale pretraining, multimodal foundation models and continual deployment. — [arXiv 2503.08008](https://arxiv.org/abs/2503.08008v4)
- [PR, 2019] "Wi-Fi Sensing: Applications and Challenges" is an earlier general survey of the area. — [arXiv 1901.00715](https://arxiv.org/pdf/1901.00715)
- [PP, 2021] Fingerprint approaches need a costly database build. — [arXiv 2109.06006](https://arxiv.org/pdf/2109.06006)
- [PP, 2023] Stationary-person detection usually needs scenario-tailored empty-room calibration, and multi-AP-per-room requirements are impractical for homes. — [arXiv 2304.13105](https://arxiv.org/pdf/2304.13105)
- [PP] Multi-target device-free localisation is an active topic with dedicated methods, e.g. CoMuTe (CNN, CSI, 2020) and TimeSense (WiFi RTT, 2024). — [arXiv 2003.05734](https://arxiv.org/pdf/2003.05734); [arXiv 2409.00030](https://arxiv.org/pdf/2409.00030)
- [PP, 2026] Low-cost multi-link evidence: naive fusion of many links can be no better than chance, link quality rankings drift over days, and single-room validation is the norm (the authors leave cross-environment validation to others). — [arXiv 2602.10823](https://arxiv.org/html/2602.10823v2)
- [HOB, 2026] IEEE 802.11bf (WLAN sensing) is reported as ratified in September 2025; secondary mention only. — [wisent](https://github.com/jussi-modernpath/wisent)

### Inferences
Evidence-supported positioning for the student project:
- **Not novel:** device-free WiFi localisation; empty-room baseline comparison; RTI; passive CSI fingerprinting with kNN; ESP32 CSI presence/motion; ESP32 fingerprint localisation in a single room; running the matcher on a Pi.
- **Plausibly under-explored (modest, honest contributions):** (1) controlled star-versus-mesh comparison at 4 to 6 ESP32 nodes for stationary-person zones; (2) multi-week fingerprint ageing curves for stationary-person zones with frozen calibration and blind tests; (3) baseline-refresh plus age-aware nearest-neighbour store as a low-cost recalibration scheme; (4) honest head-to-head against a cheap mmWave radar; (5) reporting negative results under a rigorous protocol, which existing low-cost work largely lacks.
- **Design ideas the literature suggests for this setup:** add ESP-NOW node-to-node links alongside router links; select or weight links by a Fresnel-coverage check instead of concatenating all; normalise per link against its own quiet-period statistics but keep absolute amplitude for stationary sensing; correct ESP32 gain/LTF scaling before any baseline subtraction; generate router OFDM traffic deliberately; use kernel-distance style long-term versus short-term histograms as a calibration-light alternative; use nearest-neighbour distance as an abstain signal; scope to one person and state multi-person as out of scope.

### Gaps
- I did not find or read a survey dedicated specifically to device-free localisation (as opposed to WiFi sensing in general) from 2024 to 2026; the open-problems list is assembled from a generalisability survey plus individual papers.
- Multi-person limits for ESP32-class hardware are not quantified in any source found.
- 802.11bf status rests on a hobbyist README; not verified against IEEE.
