# Cross-modal supervision, distillation and self-supervision for RF human sensing: what a "radar teaches WiFi" method must improve on

State of knowledge as of 13 October 2026. Reading-depth tags used on every item:

- **[FULL]** I read the paper text myself (PDF pages) this session.
- **[HTML]** Full-text HTML was fetched but passed through an automatic summariser; details are probably right but were not read line by line. Long pages were truncated at about 100k characters.
- **[ABS]** Abstract only (arXiv API or abstract page).
- **[SNIPPET]** Search-engine summary only; treat numbers as unverified.
- **[RECALL]** Recalled from prior knowledge, not re-fetched this session. The link is to the canonical record; verify numbers before quoting.

Tooling note: OpenAlex and Semantic Scholar APIs returned HTTP 429 for almost every query, so coverage relies on the arXiv API plus web search. Negative findings ("no paper found") are therefore weaker than they would be with a full scholarly-index sweep.

Two corrections to the brief's "known context":

1. The "lose about half their accuracy within minutes" claim traces to Matey-Sanz et al., IPIN 2023: a **52% relative** accuracy loss 10 minutes after training, for ESP32 activity recognition with a CNN. It is a relative loss, for HAR, from one study; I could only confirm it at abstract level.
2. OpenCSI's 56 links per room is confirmed (8 nodes, 56 directed links). But its static result is empty-versus-static in single 12-minute scripted sessions with no multi-day test and no independent ground truth, so it is not strong evidence that static presence is solved even at 56 links.

---

## 1. Teacher-student and cross-modal supervision in RF sensing

### Takeaway
Camera-to-RF supervision is a mature, eight-year-old line (pose, segmentation, localisation, fall detection) and camera-to-radar and LiDAR-to-radar are equally established; radar-to-WiFi exists in exactly one clear instance that I could find (WiFi2Radar, IEEE IoT-J 2024), which uses a bench-grade radar and Intel 5300 CSI for Doppler translation and gesture recognition, trained offline. I found no published work where a cheap radar module continuously labels ESP32 CSI for presence, zone or count, and no cross-modal RF paper that evaluates the student across days with the teacher still in the loop, apart from one single-author camera-teacher preprint (maxVSTAR).

### Cited Findings

**Camera to RF (FMCW radio)**
- RF-Pose (Zhao et al., CVPR 2018) is the origin of the pattern: a vision pose network run on synchronised video produces keypoint confidence maps, and an RF network is trained to regress them from horizontal and vertical FMCW heatmaps with a per-pixel cross-entropy loss; the camera is dropped at inference, including through walls. **[RECALL]** Recalled figures, to be verified: student AP about 62 versus about 69 for the vision teacher in visible scenes, and about 58 through walls where the teacher cannot operate. — [CVF open access](https://openaccess.thecvf.com/content_cvpr_2018/html/Zhao_Through-Wall_Human_Pose_CVPR_2018_paper.html)
- RF-Pose3D (Zhao et al., SIGCOMM 2018) extends this to 3D skeletons, with labels from a calibrated multi-camera rig triangulating 2D pose; centimetre-scale keypoint error. **[RECALL]** — [ACM DL](https://dl.acm.org/doi/10.1145/3230543.3230579)

**Camera to WiFi CSI**
- Person-in-WiFi (Wang et al., ICCV 2019; arXiv 2019) shows body segmentation and pose from two sets of three off-the-shelf WiFi antennas, supervised by vision-model annotations. **[ABS]** — [arXiv 1904.00276](https://arxiv.org/abs/1904.00276)
- WiPose (Jiang et al., MobiCom 2020) reconstructs 3D skeletons from CSI with motion-capture (VICON) supervision and a skeleton-structure prior. **[RECALL]** — [ACM DL](https://dl.acm.org/doi/10.1145/3372224.3380900)
- DensePose from WiFi (Geng, Huang, De la Torre; arXiv preprint, Dec 2022) maps CSI amplitude and phase to UV coordinates over 24 body regions, claims performance "comparable" to image-based approaches for multiple subjects. **[ABS]** Preprint, not peer reviewed to my knowledge. — [arXiv 2301.00250](https://arxiv.org/abs/2301.00250)
- MetaFi (Yang et al., 2022; arXiv, 6-page conference paper) explicitly calls its training "cross-modal supervision": a CNN maps CSI to pose landmarks and is "enforced to learn the annotations from the accurate computer vision model"; PCK@50 of 95.23% in-domain. **[ABS]** — [arXiv 2208.10414](https://arxiv.org/abs/2208.10414)
- CSI-Former (Sensors, 2023) uses an AlphaPose video teacher and a CSI student. **[SNIPPET]** — [PMC9858036](https://pmc.ncbi.nlm.nih.gov/articles/PMC9858036)
- A 2025 overview of multi-modal WiFi sensing (Zhao, arXiv preprint) splits the area into cross-modal knowledge distillation, where a strong modality is the teacher, and direct label generation. Its listed teacher-to-WiFi works are all vision (or vision plus audio, or RTT ranging): XFall (2024, MSE soft loss, fall detection), MuAt-Va (2023), AutoDLAR (2024, soft losses only, no hard label), FallDewideo (2023, auto-labelling from synchronised video), LoFi (2024, YOLO detection plus pixel-to-world mapping gives localisation labels, error under 20 cm), Hori et al. (2024, vision and audio teacher, 28% improvement over WiFi-only). **The overview contains no radar-teacher paper**; its only radar-plus-WiFi entry (Chen et al., 2025) is feature fusion with DANN, not supervision. **[HTML]** — [arXiv 2505.06682](https://arxiv.org/abs/2505.06682)
- The same overview lists as open problems: students over-fitting to the teacher's source domain, only modest in-domain gains from multi-modal training, lack of frame-level time and space alignment in datasets, poor reproducibility, and that adding a camera undermines WiFi's privacy argument. **[HTML]** — [arXiv 2505.06682](https://arxiv.org/abs/2505.06682)
- "Cross-Modal Knowledge Distillation from Video to WiFi CSI for Multi-User Human Activity Recognition" appeared at ICASSP 2026. **[SNIPPET]** (title and venue from Semantic Scholar only) — [DOI 10.1109/icassp55912.2026.11463422](https://doi.org/10.1109/icassp55912.2026.11463422)

**Camera teacher with closed-loop adaptation on an edge CSI model (closest in spirit to the student's idea, with a different teacher)**
- maxVSTAR (Kexing Liu, arXiv preprint, Oct 2025, single author) uses a YOLO-based vision model as a live supervisory signal to fine-tune a lightweight GRU-based CSI HAR model (STAR) online at the edge. Reported: accuracy fell from 93.52% to 49.14% on "uncalibrated hardware", and one vision-guided adaptation cycle restored it to 81.51%, still about 12 points below the original. **[ABS]** — [arXiv 2510.26146](https://arxiv.org/abs/2510.26146); companion model paper [arXiv 2510.26148](https://arxiv.org/abs/2510.26148)

**Radar to WiFi**
- WiFi2Radar (Nirmal, Khamis, Hassan, Hu, Li, Kalyanaraman; IEEE Internet of Things Journal 11(9), May 2024) states: "We present the first attempt of using radar as a training aid to learn high-precision motion features from a single pair of commodity WiFi devices." **[FULL, pages 1 to 9 of 17]** — [author PDF](https://avinashkalyanaraman.github.io/papers/wifi2radar.pdf)
  - Hardware: TI IWR1443 FMCW radar (77 to 81 GHz, 4 GHz bandwidth, one frame every 125 ms) between two laptops with Intel 5300 NICs on 5 GHz, 40 MHz, 1 Tx by 3 Rx antennas, 200 packets per second. This is not ESP32-class CSI: it uses conjugate multiplication across two receive antennas to cancel phase offsets, which a single-antenna ESP32 cannot do.
  - Synchronisation: NTP between the receiver laptop and the radar.
  - Label type: the radar's range-Doppler matrix collapsed over range into a Doppler spectrogram; the WiFi input is a CSI Doppler spectrogram (band-pass 2 to 60 Hz, PCA, STFT).
  - Losses: a U-Net translator trained with per-pixel binary cross-entropy against the radar spectrogram (L_t), an orientation discriminator with gradient reversal (L_d), and an activity classifier with cross-entropy (L_a); total L = αL_t + βL_a + λL_d with α = β = 1.
  - Data: 3 rooms, 12 orientations at 20 degree spacing, 4 subjects plus 2 extra test subjects, about 1800 minutes, 27,041 paired spectrograms, collection spread over several days and work versus after hours, with a follow-up round three months later for unseen subjects and transceiver placements.
  - Results: 80.53% leave-one-orientation-out accuracy on room R1 (Table I), "up to 91%" overall, 19% above the adversarial baseline EI; a classifier trained and tested on radar reaches 97%, described as the upper limit; "negligible performance decrease (less than 4%)" for unseen subjects and environments.
  - Failure evidence: translation quality collapses on unseen orientations without the adversarial component (SSIM 0.87/0.88/0.77 in-distribution versus 0.19/0.23/0.15 unseen), and optimising for spectrogram fidelity hurts the task (pre-trained translator: SSIM 0.77 but 67% accuracy; joint training: SSIM 0.42 but 80.53%).
  - Scope: moving gestures only (push-pull, leg swing, swipe, clap, circle, sit/stand). No presence, no static person, no zone or count, no online adaptation, radar removed after training.
- The CST 2026 generalisability survey lists WiFi2Radar as its only radar-related cross-modal WiFi method, alongside WiDeo (WiFi plus video embeddings) and Wi-Fringe (WiFi plus text embeddings). **[HTML, truncated]** — [arXiv 2503.08008](https://arxiv.org/abs/2503.08008)
- An extended web search for "mmWave radar as teacher or automatic label source for WiFi presence, localisation, pose" returned no matching paper beyond WiFi2Radar. **[SNIPPET-level negative result]** — search run 13 Oct 2026; nearest hits were [arXiv 2505.06682](https://arxiv.org/abs/2505.06682) and [MM-Fi](https://arxiv.org/abs/2305.10345)

**Shared-embedding and multi-modal datasets that include both mmWave and WiFi (alignment, not radar-supervises-WiFi)**
- MM-Fi (Yang et al., NeurIPS 2023 Datasets and Benchmarks) has over 320k synchronised frames of RGB, depth, LiDAR, mmWave point clouds and WiFi CSI from 40 subjects and 27 actions. **[ABS]** — [arXiv 2305.10345](https://arxiv.org/abs/2305.10345)
- X-Fi (ICLR 2025) is a modality-invariant transformer that accepts any combination of modalities without retraining. **[ABS]** — [arXiv 2410.10167](https://arxiv.org/abs/2410.10167)
- Babel (SenSys 2025) aligns six sensing modalities (Wi-Fi, mmWave, IMU, LiDAR, video, depth) by chaining pairwise alignments, to cope with partially paired data. **[ABS]** — [arXiv 2407.17777](https://arxiv.org/abs/2407.17777)
- Purify-then-Align (CVPR 2026 Workshop) distils from a "noisy multimodal teacher": meta-learned weights down-weight low-quality modalities, then a diffusion-based distillation aligns each single-modality student to the purified consensus. **[ABS]** — [arXiv 2604.05584](https://arxiv.org/abs/2604.05584)
- The generalisability survey also lists XRF55 (mmWave, RFID, RGB+D+IR alongside WiFi) and OPERAnet (Kinect, UWB, passive WiFi radar). **[HTML]** — [arXiv 2503.08008](https://arxiv.org/abs/2503.08008)

**Camera to mmWave radar, LiDAR to radar**
- RODNet (Wang et al., WACV 2021) trains radar object detection on range-azimuth maps from annotations "generated automatically by a novel 3D localization method using a camera-radar fusion strategy" instead of human labels; introduces the CRUW dataset. **[ABS]** — [arXiv 2003.01816](https://arxiv.org/abs/2003.01816)
- HuPR (Lee et al., 2022; WACV 2023) trains radar pose estimation on 2D keypoints "systematically generated from the pre-trained 2D pose estimation network" on a cross-calibrated monocular camera. **[ABS]** — [arXiv 2210.12564](https://arxiv.org/abs/2210.12564)
- Pearce et al. (Sensors, 2022) use a camera to auto-label mmWave data for tracking and classifying walking, running and falling. **[SNIPPET]** — [PMC9697550](https://pmc.ncbi.nlm.nih.gov/articles/PMC9697550/)
- milliMap (Lu et al., MobiSys 2020) reconstructs dense indoor maps from single-chip mmWave radar using "cross-modal supervision from a co-located lidar during training"; error under 0.2 m. **[ABS]** — [arXiv 1911.00398](https://arxiv.org/abs/1911.00398)
- RadarHD (Prabhakara et al., ICRA 2023) trains on raw radar I/Q paired with LiDAR point clouds to produce LiDAR-like point clouds, including in scenes unseen in training. **[ABS]** — [arXiv 2206.09273](https://arxiv.org/abs/2206.09273)

**Loss functions, synchronisation and label types, summarised across the above**
- Label types in use: keypoint confidence heatmaps (RF-Pose), 2D/3D skeleton coordinates (WiPose, MetaFi, HuPR), segmentation masks and dense UV maps (Person-in-WiFi, DensePose from WiFi), world-frame positions (LoFi), event labels (FallDewideo), full signal representations for translation (WiFi2Radar, RadarHD, milliMap). Sources as cited above.
- Losses in use: per-pixel cross-entropy on heatmaps or spectrograms (RF-Pose **[RECALL]**, WiFi2Radar **[FULL]**), MSE or soft-label distillation (XFall, AutoDLAR **[HTML]**), adversarial domain or orientation discriminators with gradient reversal (WiFi2Radar **[FULL]**). — [WiFi2Radar](https://avinashkalyanaraman.github.io/papers/wifi2radar.pdf); [arXiv 2505.06682](https://arxiv.org/abs/2505.06682)
- Synchronisation in use: NTP between hosts (WiFi2Radar **[FULL]**; the Dilution study's ESP32-CAM labels, "sub-second" **[HTML]**). — [WiFi2Radar](https://avinashkalyanaraman.github.io/papers/wifi2radar.pdf); [arXiv 2602.10823](https://arxiv.org/abs/2602.10823)

### Inferences
- Student-to-teacher ratio in the only radar-to-WiFi paper is roughly 83% to 94% of the teacher (80.5 to 91 versus 97) for moving gestures on a 3-antenna, 40 MHz, 200 Hz NIC. An ESP32 student (1 antenna, 20 MHz, AGC-unstable amplitude) should be expected to do worse on comparable tasks, and static presence is a harder target than gestures because there is no Doppler to translate.
- The claim "first to use radar to teach WiFi" is not available; WiFi2Radar holds it and says so. What remains unclaimed, as far as I could find: (a) presence/zone/count labels rather than Doppler translation, (b) ESP32-class single-antenna multi-link CSI as the student, (c) a cheap presence radar module (noisy, narrow field of view) rather than a TI evaluation radar as teacher, (d) the teacher staying in the loop for drift correction, (e) an instance-based student.
- WiFi2Radar's finding that fidelity to the teacher signal and task accuracy trade off (SSIM 0.77 at 67% versus 0.42 at 80.5%) argues for label-level supervision rather than signal translation when the task is coarse, which supports the student's design choice.
- Most cross-modal papers report same-campaign test splits. Only WiFi2Radar among those I read reports a later collection round (three months), and it does not report a clean before/after number for time alone.

### Gaps
- I could not confirm the absence of radar-to-WiFi presence work in IEEE Xplore or ACM DL directly (scholarly APIs rate-limited). A targeted search of IEEE Xplore for "mmWave" AND "CSI" AND ("ground truth" OR "label") is still needed, because many WiFi sensing papers quietly use a radar or PIR as ground truth without framing it as supervision.
- Exact student/teacher numbers for RF-Pose, RF-Pose3D and WiPose were recalled, not re-read.
- I found no cross-modal RF paper that reports student accuracy as a function of days since the teacher was removed. This is a real gap in the literature, not only in my search.
- maxVSTAR's hardware, dataset and whether the adaptation was evaluated on later held-out data were not available at abstract level.

---

## 2. Self-supervised and foundation-model approaches for WiFi CSI

### Takeaway
Between 2024 and 2026 CSI pre-training moved from small contrastive studies to corpora of 1 to 9 million samples, and it clearly reduces label needs (tens of labels per class become useful) and improves cross-domain accuracy by 2 to 16 points, but frozen-encoder probing still underperforms supervised training across domains, cross-environment shift stays the hardest case, and none of the foundation-model papers I examined evaluates cross-day drift or shows on-device operation.

### Cited Findings
- SenseFi (Yang et al., Patterns/Cell Press 2023) is the standard benchmark and model zoo; it compares models on accuracy, size, compute, feature transferability and "adaptability of unsupervised learning". **[ABS]** — [arXiv 2207.07859](https://arxiv.org/abs/2207.07859)
- A systematic study of SSL for CSI HAR (Xu et al., 2023 preprint) inventories contrastive, generative and other SSL families, motivated by label scarcity. **[ABS]** — [arXiv 2308.02412](https://arxiv.org/abs/2308.02412)
- Self-supervised contrastive learning across synchronised receivers as views gave a 17.7% macro-F1 increase and helped one- and few-shot settings (Lau et al., 2021 preprint). **[ABS]** — [arXiv 2104.09072](https://arxiv.org/abs/2104.09072)
- AutoFi (Yang et al., IEEE IoT-J 2022) learns from randomly captured, unsegmented, unlabelled CSI with a geometric self-supervised objective and then transfers to user-defined tasks with few labels. **[ABS]** — [arXiv 2205.01629](https://arxiv.org/abs/2205.01629)
- CAPC (2024 preprint) combines contrastive predictive coding with Barlow Twins for temporal and contextual consistency. **[ABS]** — [arXiv 2410.01825](https://arxiv.org/abs/2410.01825)
- CIG-MAE (IEEE IoT-J early access, 2025) argues that contrastive augmentations "conflict with the physical semantics of radio signals" and need large batches; it reconstructs amplitude and phase with information-guided masking instead. **[ABS]** — [arXiv 2512.04723](https://arxiv.org/abs/2512.04723)
- "Scale What Counts, Mask What Matters" (arXiv preprint, Nov 2025): MAE pre-training on 14 datasets, about 1.32M samples, 4 device families, 2.4/5/6 GHz, 20 to 160 MHz. **[HTML, truncated]** — [arXiv 2511.18792](https://arxiv.org/abs/2511.18792)
  - Held-out-domain accuracy improves by 2.2 to 15.7 points over supervised training, but absolute cross-environment numbers stay low: WiMANS 37.7% to 47.3%, XRF55 6.8% to 19.8%, Widar 3.0 33.5% to 41.2%, GaitID 50.4% to 66.1%.
  - Linear probing of the frozen encoder is worse than supervised training in cross-domain tests, sometimes by more than 20 points.
  - Gains are log-linear in pre-training data; at 0.1% of the corpus the pre-trained model is 5.5 points below the supervised baseline. ViT-Small to ViT-Base adds under 1 point: data, not capacity, is the bottleneck.
  - The paper's "zero-shot" still fine-tunes on a labelled training split of the held-out domain. Phase is discarded. No temporal-drift analysis and no ESP32 data.
- AM-FM (arXiv preprint, Feb 2026): pre-trained on about 9.2M unlabelled CSI samples collected over 439 days from 20 device types in 11 homes, with contrastive, masked-reconstruction and autocorrelation-prediction objectives; models of 2M, 5M and 12M parameters; ESP32-S3 is among the collection devices. **[HTML, truncated]** — [arXiv 2602.11200](https://arxiv.org/abs/2602.11200)
  - Occupancy AUROC 0.989 with bottleneck adaptation on CSI-Bench.
  - Label efficiency is reported per K labelled samples per class: fall detection AUROC 0.822 at K=25; user ID 0.797 at K=25 and 0.858 at K=50; localisation 0.488 at K=25, 0.616 at K=50 and 0.925 at K=500, while training from scratch stays near 0.27.
  - Despite 439 days of data, no cross-day or drift experiment is reported in the portion read, and no on-device latency or memory.
- CSI-JEPA (arXiv preprint, May 2026): latent-prediction pre-training with a frozen encoder and lightweight adapters across seven tasks; up to 10.64 points mean accuracy gain over a supervised transformer and "matched-budget label savings of up to 98.0%". Cross-day results not stated in the abstract. **[ABS]** — [arXiv 2605.14171](https://arxiv.org/abs/2605.14171)
- "The Universal Language of CSI" (arXiv preprint, June 2026) uses dataset-specific adapters to tokenise heterogeneous CSI into a shared vocabulary for one self-supervised transformer backbone. **[ABS]** — [arXiv 2607.09727](https://arxiv.org/abs/2607.09727)
- CSI crowd counting with contrastive pre-training and adapters (arXiv preprint, Jan 2026) reports MAE 0.44 in a 10-shot setting "where supervised baselines fail". **[ABS]** — [arXiv 2601.02203](https://arxiv.org/abs/2601.02203)
- MU-SHOT-Fi (IEEE IoT-J early access, 2026) does source-free unsupervised domain adaptation for multi-user sensing with occupancy-weighted information maximisation to prevent collapse onto the dominant class. **[ABS]** — [arXiv 2605.01369](https://arxiv.org/abs/2605.01369)
- CSI-Bench (NeurIPS 2025) provides 461 hours of in-the-wild CSI from commercial edge devices in 26 environments with 35 users; it was motivated by "fragmented, session-based recordings that fail to reflect continuous daily activity". **[ABS]** — [arXiv 2505.21866](https://arxiv.org/abs/2505.21866)

### Inferences
- Foundation models have not solved the student's problem. They reduce labels per new domain but still need some, and they are evaluated on cross-environment and cross-subject shift, not on within-deployment drift over days. A radar that supplies labels for free removes the label bottleneck these models are designed around, so the relevant comparison is "pre-trained encoder plus K radar labels" versus "hand features plus K radar labels", which nobody has run on ESP32.
- A 2M to 12M parameter transformer is out of reach for a Pi Zero-class always-on loop without measurement; no paper read here reports that. A frozen small encoder producing embeddings for a nearest-neighbour store is a plausible hybrid, but the linear-probe result above (frozen features worse than supervised across domains) is a warning that frozen embeddings may not be drift-invariant.
- The CIG-MAE critique of augmentations applies directly to ESP32: augmentations that rescale amplitude are safe (AGC already does that), while those that permute subcarriers or time are not physically neutral.

### Gaps
- Whether any CSI foundation model has been tested on ESP32 multi-link presence with a temporal split: not found.
- AM-FM and "Scale What Counts" pages were truncated at 100k characters; later sections may contain limitations or drift results I did not see.
- All of the 2025 to 2026 foundation-model items except CIG-MAE, MU-SHOT-Fi and CSI-Bench are preprints.

---

## 3. Learning from noisy or imperfect teachers; partial field-of-view supervision

### Takeaway
General machine learning has well-developed tools for noisy labels (small-loss selection with two networks, mixture-model sample division, class-conditional noise estimation) and for teachers with privileged inputs (generalised distillation, modality hallucination), but I found almost nothing in the RF sensing literature that models the teacher's error structure, and nothing at all on a teacher that observes only part of the student's coverage area. This is the least-served question in the brief and the most promising place for a contribution.

### Cited Findings
- Co-teaching (Han et al., NeurIPS 2018) trains two networks that each select small-loss samples for the other, exploiting the tendency of deep networks to fit clean labels before noisy ones. **[ABS]** — [arXiv 1804.06872](https://arxiv.org/abs/1804.06872)
- DivideMix (Li et al., ICLR 2020) fits a mixture model to per-sample loss to split data into clean (labelled) and noisy (treated as unlabelled) sets, then trains semi-supervised with two diverged networks to avoid confirmation bias. **[ABS]** — [arXiv 2002.07394](https://arxiv.org/abs/2002.07394)
- Confident learning (Northcutt et al., JAIR 2021) estimates the joint distribution of given and true labels under a class-conditional noise assumption, is model-agnostic, and prunes or re-weights likely errors. **[ABS]** — [arXiv 1911.00068](https://arxiv.org/abs/1911.00068)
- Generalised distillation (Lopez-Paz et al., ICLR 2016) unifies Hinton-style distillation with Vapnik's learning using privileged information: a teacher with access to extra inputs at training time supervises a student that lacks them at test time. **[ABS]** — [arXiv 1511.03643](https://arxiv.org/abs/1511.03643)
- Cross-modal distillation for supervision transfer (Gupta, Hoffman, Malik, CVPR 2016) uses representations from a labelled modality as the training target for a paired unlabelled modality. **[ABS]** — [arXiv 1507.00448](https://arxiv.org/abs/1507.00448)
- Modality hallucination (Hoffman, Gupta, Darrell, CVPR 2016) trains a network branch to mimic mid-level features of a modality that is absent at test time. **[RECALL]** — [CVF open access](https://openaccess.thecvf.com/content_cvpr_2016/html/Hoffman_Learning_With_Side_CVPR_2016_paper.html)
- CoTTA (Wang et al., CVPR 2022) documents the failure mode most relevant to a continuously self-updating student: under continual shift "pseudo-labels become unreliable" and "noisy pseudo-labels can further lead to error accumulation and catastrophic forgetting"; its remedies are weight-averaged teacher predictions and stochastic restoration of source weights. **[ABS]** — [arXiv 2203.13591](https://arxiv.org/abs/2203.13591)
- In human sensing, Purify-then-Align (CVPR 2026 Workshop) is the one paper found that names a "contamination effect from low-quality modalities" and learns per-modality weights before distilling. **[ABS]** — [arXiv 2604.05584](https://arxiv.org/abs/2604.05584)
- xMOD (CVPR 2025) argues that a modality gap between teacher and student "reduces the risk of confirmation bias" in cross-modal distillation with noisy pseudo-labels. **[SNIPPET]** — [arXiv 2503.15022](https://arxiv.org/abs/2503.15022)
- Drive&Segment (ECCV 2022) trains from pseudo-labels that are explicitly "partial and noisy", refining them with teacher-smoothed predictions. **[SNIPPET]** — [arXiv 2203.11160](https://arxiv.org/abs/2203.11160)
- In WiFi practice, label confidence is occasionally recorded but rarely used: the Dilution study tagged 65% of camera-derived labels as high confidence and 35% as medium (inferred from entry and exit events), with no further noise handling. **[HTML]** — [arXiv 2602.10823](https://arxiv.org/abs/2602.10823)
- The teacher itself is imperfect on exactly the hard class. Low-cost radar struggles with static people: mmCounter (EWSN 2025) notes mmWave radars "struggle to detect or count individuals in dense, static groups due to limitations in spatial resolution and reliance on movement" and needs sub-1 Hz breathing and micro-motion extraction to reach 87% average F1; RASSO (arXiv preprint, Jan 2026) needs Doppler-axis warping around zero velocity to detect lying, sitting or standing-still people with a 1Tx-3Rx FMCW radar (AUC 0.981 on a nursing-home dataset). **[ABS]** — [arXiv 2512.10357](https://arxiv.org/abs/2512.10357); [arXiv 2601.17721](https://arxiv.org/abs/2601.17721)
- Search for RF-specific work on "noisy teacher, limited field of view, automatic labels" returned only vision and audio-visual papers. **[SNIPPET-level negative result]** — search run 13 Oct 2026; nearest hit [arXiv 2503.15022](https://arxiv.org/abs/2503.15022)

### Inferences
- A cheap presence radar's errors are not class-conditional random noise, which is what co-teaching, DivideMix and confident learning assume. They are structured: false positives correlated with fans and curtains (periodic micro-Doppler), false negatives correlated with long stillness and range, and total absence of information outside the beam. Structured noise is correlated with the input, so small-loss selection can learn the teacher's bias rather than reject it. A defensible method needs an explicit teacher-error model, not an off-the-shelf noisy-label loss.
- Partial field of view makes this a "selective labels" or positive-unlabelled problem: radar "present" inside the beam is a reliable positive; radar "absent" means "nobody in the beam", which is not the same as "room empty". The student sees a larger volume. Treating radar-negative frames as empty-room labels will poison the empty class with out-of-beam occupants. I found no RF sensing paper that addresses this; the relevant theory (positive-unlabelled learning, covariate shift from labelled to unlabelled region) is from general ML and is noted here from prior knowledge without a fetched source.
- The modality gap is an asset. Radar and WiFi fail for different physical reasons (a fan moves the radar's Doppler but barely changes a 2.4 GHz multipath channel; AGC steps corrupt WiFi but not radar), so disagreement between teacher and student is informative. Bidirectional checking (student vetoes teacher when radar fires but no link shows any perturbation over a long window) is in the spirit of xMOD and joint-modal denoising but has not been done for radar and WiFi as far as I could find.
- Since the teacher is weakest on motionless people, and the student is also weakest there (Section 6), the pair has correlated blind spots on the single most valuable class. Temporal logic (a person who was seen entering and not seen leaving is still present) is likely needed as a third label source; the Dilution study's "inferred from entry/exit events" tier is a precedent.

### Gaps
- No source found for transfer from a supervised region to an unsupervised region in device-free RF sensing. This is a genuine literature gap as far as this search can tell.
- No quantified false-trigger or miss rates for the specific cheap radar modules the student would use (for example 24 GHz presence modules); manufacturer claims were out of scope and not searched.
- Learning-using-privileged-information variants specific to RF sensing: none found.

---

## 4. Instance-based and prototype-based learning for sensing on tiny devices

### Takeaway
Metric and prototype classifiers are well established for WiFi few-shot adaptation (FewSense, ReWiS, RF-Net, CrossFi, prototypical networks as a standard baseline), and WiFi continual learning exists but is class-incremental and largely exemplar-free; what I could not find is a peer-reviewed study of a drift-aware exemplar memory (which vectors to keep, how to age them, how to balance classes) for CSI on microcontroller or Pi Zero-class hardware, or a controlled kNN-versus-neural comparison on ESP32 presence under temporal splits.

### Cited Findings
- Prototypical networks (Snell et al., NeurIPS 2017) classify by distance to class-mean prototypes in a learned metric space. **[ABS]** — [arXiv 1703.05175](https://arxiv.org/abs/1703.05175)
- ProtoNN (Gupta et al., ICML 2017) is a compressed kNN designed for kilobyte-scale devices: it jointly learns a sparse low-dimensional projection and a small set of prototypes with label vectors. **[RECALL]** — [PMLR v70](https://proceedings.mlr.press/v70/gupta17a.html); described as "a lightweight kNN classifier" in a TinyML survey **[SNIPPET]** — [arXiv 2205.14550](https://arxiv.org/abs/2205.14550)
- FewSense (Yin et al., IEEE TMC 2022): pre-trained feature extractor, fine-tuned with a few target samples, inference by cosine similarity, optional fusion across receivers. **[ABS]** for method. Five-shot cross-domain accuracy about 90.3% on SignFi, 96.5% on Widar, 82.7% on Wiar; one-shot on Wiar scenarios as low as 31.0% and 57.9%. **[SNIPPET]** for numbers; the journal and arXiv versions differ on SignFi (93.9% versus 90.3%). — [arXiv 2203.02014](https://arxiv.org/abs/2203.02014)
- ReWiS (Bahadori et al., 2022 preprint) uses few-shot learning as the inference engine with multi-antenna, multi-receiver CSI for environment-independent sensing. **[ABS]** — [arXiv 2201.00869](https://arxiv.org/abs/2201.00869)
- RF-Net (Ding et al., SenSys 2020; arXiv 2021) is a meta-learning framework for one-shot RF activity recognition. **[ABS, title and first lines]** — [arXiv 2111.04566](https://arxiv.org/abs/2111.04566)
- CrossFi (2024 preprint) is a siamese-network framework covering in-domain, few-shot, zero-shot and new-class settings; 91.72% one-shot cross-domain gesture accuracy reported. **[ABS]** for method, **[SNIPPET]** for the number. — [arXiv 2408.10919](https://arxiv.org/abs/2408.10919)
- WiGr (dual-path prototypical network) reports 83.5% to 93% cross-domain gesture accuracy with four shots. **[SNIPPET]** — [author PDF](https://zhang-xie.github.io/papers/WiGr_zhang.pdf)
- DASECount (2022 preprint) applies few-shot meta-learning to cross-domain crowd counting with "very limited data samples in new domains". **[ABS]** — [arXiv 2211.10040](https://arxiv.org/abs/2211.10040)
- CSI-Agent (arXiv preprint, Sept 2026, submitted to INFOCOM) uses a 1-shot prototypical network as its fixed baseline on four public datasets; average macro-F1 about 0.489 across five target splits, and it argues that "different classes may fail in different ways under the same domain shift". **[ABS]** for framing, **[SNIPPET]** for the number. — [arXiv 2609.31990](https://arxiv.org/abs/2609.31990)
- A zero-shot prototypical network for CSI HAR (2023 preprint) carries an arXiv comment that "the authors have identified a significant error in the neural network configuration"; do not rely on its results. **[ABS]** — [arXiv 2312.07076](https://arxiv.org/abs/2312.07076)
- iCaRL (Rebuffi et al., CVPR 2017) is the reference exemplar-memory method: a fixed budget of stored exemplars per class chosen by herding toward the class mean, classified by nearest mean of exemplars. **[ABS]**, herding detail **[RECALL]**. — [arXiv 1611.07725](https://arxiv.org/abs/1611.07725)
- SAM-kNN (Losing, Hammer, Wersing, ICDM 2016) is a kNN with self-adjusting short-term and long-term memories built for heterogeneous concept drift in streams; the short-term window size is adapted and consistent old instances are compressed into long-term memory. **[RECALL]** — [DOI 10.1109/ICDM.2016.0040](https://doi.org/10.1109/ICDM.2016.0040)
- Class-balancing reservoir sampling (Chrysakis and Moens, ICML 2020) addresses memory population under imbalanced streams. **[RECALL]** — [PMLR v119](https://proceedings.mlr.press/v119/chrysakis20a.html)
- WiFi continual learning to date is class-incremental: ConSense (2025 preprint) is an exemplar-free transformer method and states that "storing historical exemplar is impractical for WiFi-based HAR due to privacy concerns and limited storage capacity of edge devices". **[ABS]** — [arXiv 2502.17483](https://arxiv.org/abs/2502.17483)
- The same line observes that Learning-without-Forgetting-style distillation "does not fare well in dynamically changing environments" and that synthetic replay "fails to accurately capture the true characteristics of CSI". **[SNIPPET]** — [arXiv 2502.17483](https://arxiv.org/abs/2502.17483)
- The CST 2026 survey lists replay-based class and domain incremental methods CCS (Fu et al., 2024) and CSI-ARIL (Zhang et al., 2023), and online or user-in-the-loop methods FewCS, WiDrive, M-WiFi and RISE (which uses anomaly detection to flag likely errors). **[HTML]** — [arXiv 2503.08008](https://arxiv.org/abs/2503.08008)
- Evidence on simple versus neural models under shift is mixed and thin. OpenCSI found a 100-tree random forest on four per-window summary features transferred across rooms (F1 0.978 on A to B) where a 64-64 MLP on the same features did not (0.675). **[HTML]** — [arXiv 2607.26665](https://arxiv.org/abs/2607.26665). The Dilution study found the spread between logistic regression, random forest, gradient boosting, SVM and MLP was 0.012 AUC, 2.7 times smaller than the effect of link selection. **[HTML]** — [arXiv 2602.10823](https://arxiv.org/abs/2602.10823). Unreviewed hobby write-ups report kNN at 70.4% versus a neural network at 84.8% for ESP32 presence. **[SNIPPET, anecdotal]** — [project page](https://sanaullahshaheer.is-a.dev/projects/G2DingeSKZGyRujvXFeZ)
- A posture study (2024 preprint) found models at 85% or more in the training room dropped to about 30% in a different room, for both a Naive Bayes-SVM and a deep model. **[ABS]** — [arXiv 2409.07495](https://arxiv.org/abs/2409.07495)

### Inferences
- An instance store with radar-supplied labels is, structurally, few-shot recalibration run forever. The WiFi few-shot literature supports the premise that tens of labelled samples per class restore usable accuracy in a new domain for motion tasks; it does not show this for static presence or for drift within a deployment.
- ConSense's privacy objection to exemplar storage does not apply to short per-link statistical feature vectors for presence, which carry far less identifying information than raw CSI windows; this is worth stating explicitly when positioning.
- The available evidence says classifier family matters little compared with features and link choice. So the argument for an instance-based student should not be "more accurate" but "cheap to update without gradient steps, no catastrophic forgetting by construction, inspectable, and age-aware". Its accuracy against a tiny MLP must be measured, not assumed.
- The open design problem is memory policy under a noisy teacher: an instance store amplifies label noise because one wrong stored vector affects every nearby query. Editing rules (drop exemplars that disagree with their neighbours), per-exemplar confidence from radar signal strength, time-decayed voting, and per-class quotas (empty-room samples will dominate the stream) are all borrowed ideas that have not been evaluated on CSI.

### Gaps
- No peer-reviewed kNN/ProtoNN versus CNN comparison on ESP32 CSI under a temporal split was found.
- No paper found on exemplar ageing or drift-aware memory for WiFi sensing specifically.
- ProtoNN, SAM-kNN and class-balancing reservoir details are from recall; verify before citing specifics.

---

## 5. Domain adaptation and continual learning under temporal drift

### Takeaway
Temporal drift in CSI is real, documented at scales from 10 minutes to weeks, and worst for tasks that depend on the static channel (which includes detecting a motionless person); published mitigations are noise augmentation, unsupervised test-time adaptation, periodic baseline rebuilds and one camera-in-the-loop preprint. No source found states how many labelled samples restore accuracy on a new day for presence sensing.

### Cited Findings
- Matey-Sanz, Torres-Sospedra and Moreira (IPIN 2023) collected ESP32 CSI in several runs spaced in time and report that a CNN "evaluated with data collected 10 minutes after the data used for training showed a 52% relative loss in the accuracy". **[SNIPPET of the abstract; full text is access-restricted]** — [UJI repository](https://repositori.uji.es/xmlui/handle/10234/207262)
- A further figure of 73% loss at 90 minutes appears in a search summary of a citing paper but could not be confirmed from the IPIN abstract. **[SNIPPET, unverified]** — [arXiv 2511.20456](https://arxiv.org/abs/2511.20456) is one of the candidate citing sources returned by that search
- "Time matters" (Brunello et al., Internet of Things vol. 32, 2025): tasks that rely on reflections from static objects, such as indoor positioning, "are severely impacted by disturbances that accumulate over time, also in the absence of physical modifications of the environment", whereas tasks relying on moving reflectors, such as HAR, "face fewer challenges". It releases a temporal-stability dataset of 5,769,240 CSI samples collected continuously for more than three weeks in a 30 m² laboratory. **[SNIPPET of the abstract; publisher page returned 403]** — [UJI portal record](https://portalcientific.uji.es/documentos/6844b0f9e2a55c4fb915bb25); [dataset on Zenodo](https://zenodo.org/records/14212401)
- An IEEE study of long-term concept drift measured a static environment over seven days and found noise-based augmentation during training mitigates the degradation. **[SNIPPET; page body not retrievable]** — [IEEE Xplore 10975920](https://ieeexplore.ieee.org/document/10975920/)
- A CSI fingerprinting paper notes magnitude "can vary significantly over days" while phase varies within seconds. **[SNIPPET]** — [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0957417424026691)
- The Dilution study (arXiv preprint, Feb 2026; 9 ESP32-C3 nodes, 72 links, 12 days, one home) found the best-performing link changed among four physical links roughly every three days, attributed to environmental drift and weekday/weekend behaviour, and recommends periodic (perhaps weekly) recalibration. **[HTML]** — [arXiv 2602.10823](https://arxiv.org/abs/2602.10823)
- OpenCSI (arXiv preprint, July 2026) quantifies baseline staleness: substituting a pooled baseline from another deployment dropped F1 from 0.98 to 0.25 with empty-class recall of 0.5%; rebuilding the baseline from 30 s of fresh quiet data restored 0.98 (15 s gave 0.976). The method needs a 120 s empty-room bootstrap, and "slow large-object motion can be absorbed into the baseline". Multi-day stability and run-to-run variance are listed as not evaluated. **[HTML]** — [arXiv 2607.26665](https://arxiv.org/abs/2607.26665)
- DATTA (Strohmayer et al., WACV 2026) combines domain-adversarial training, test-time adaptation and random weight resetting to prevent forgetting; 8.1% higher F1 than a video-derived TTA variant combined with WiFi adversarial training; real-time; evaluated on public data (Widar 3.0 per a reproduction repository). No labels at test time. **[ABS]** — [arXiv 2411.13284](https://arxiv.org/abs/2411.13284); [WACV open access](https://openaccess.thecvf.com/content/WACV2026/html/Strohmayer_DATTA_Domain-Adversarial_Test-Time_Adaptation_for_Cross-Domain_WiFi-Based_Human_Activity_Recognition_WACV_2026_paper.html)
- Tent (Wang et al., ICLR 2021) is the base unsupervised method: entropy minimisation updating normalisation statistics and affine parameters online. **[ABS]** — [arXiv 2006.10726](https://arxiv.org/abs/2006.10726)
- maxVSTAR recovers from 49.14% to 81.51% with one supervised adaptation cycle from a camera teacher (original 93.52%). **[ABS]** — [arXiv 2510.26146](https://arxiv.org/abs/2510.26146)
- Receiver effects are a separate confound from time: Portner et al. (IEEE IoT-J 13(10), May 2026) find the dominant cross-device differences come from AGC and consistent subcarrier non-linearities, and a simple gain-alignment step recovers up to 75% of the lost HAR accuracy. **[ABS]** — [arXiv 2605.26836](https://arxiv.org/abs/2605.26836)
- Label requirements where stated: Brinke and Meratnia (2019) found fine-tuning with 20% of target-domain data best; AM-FM needs 25 to 50 labels per class for moderate AUROC on fall detection and user ID and 500 per class for localisation. **[HTML]** — [arXiv 2503.08008](https://arxiv.org/abs/2503.08008); [arXiv 2602.11200](https://arxiv.org/abs/2602.11200)
- The CST 2026 generalisability survey (over 200 papers) does not treat temporal drift as a dedicated topic in the portion read; the nearest material is its continual-learning subsection. **[HTML, truncated]** — [arXiv 2503.08008](https://arxiv.org/abs/2503.08008)

### Inferences
- The "Time matters" split between static-reflector tasks and moving-reflector tasks is the key framing for this project: motion detection is drift-tolerant because it uses short-window variance, while static presence is a positioning-like task that compares the current channel to a remembered empty channel, and that memory goes stale. This predicts that the radar teacher adds little for the "moving" class and potentially a lot for "still person" versus "empty".
- OpenCSI shows that fresh empty-room data alone (30 s) fixes baseline staleness. A radar can certify "room is empty now" far more safely than it can certify "a still person is present". So the cheapest defensible use of the radar is as an automatic empty-room certifier that triggers baseline rebuilds; richer supervision must show gains over that baseline, which is a strong and simple competitor.
- Unsupervised test-time adaptation is the other mandatory baseline. Its known failure (error accumulation from self-generated pseudo-labels, per CoTTA) is exactly what an external teacher fixes, so the comparison is well motivated.
- No one has reported the curve the student most needs: accuracy versus number of teacher labels per hour, per class, over days.

### Gaps
- How many labelled samples restore accuracy after a day or a week for presence/zone/count: no source found.
- Full text of the IPIN 2023, "Time matters" and seven-day concept-drift papers could not be retrieved; their numbers beyond the abstract are unknown here. "Time matters" is reported as open access and should be read in full, and its Zenodo dataset is a candidate public testbed.
- Whether drift is dominated by hardware (temperature, AGC state, re-association) or by the environment is not resolved by anything read here.

---

## 6. Robust CSI features on ESP32 and honest evidence on static presence

### Takeaway
The robust features on single-antenna ESP32 are per-link, self-normalised temporal statistics (variance or deviation relative to a link's own quiet baseline), which detect motion well and static presence only relative to a fresh empty baseline; the peer-reviewed and preprint evidence for detecting a motionless person with 2 to 15 links is weak to negative, and the one strong static result uses 56 links in scripted single sessions.

### Cited Findings
- OpenCSI (arXiv preprint, July 2026, v2 Aug 2026): 8 ESP32 nodes per room in a perimeter layout, 56 directed links, 20 Hz, three rooms plus a same-room chip swap (S3, C3, C6; HT20 with 52 subcarriers and HE20 with 246). **[HTML]** — [arXiv 2607.26665](https://arxiv.org/abs/2607.26665)
  - Feature: per-link unsigned z = |Ā − μ| / σ with μ and σ from a running (Welford) accumulator over quiet frames; amplitude and phase z-scores blended by an SNR sigmoid; per-window vector of max, mean and std of z across links plus the count of links above a threshold.
  - Empty-versus-static F1 across rooms: 0.986 (A to B), 0.987 (B to A), but 0.717 (A to C6); empty-versus-moving 0.964, 0.959, 0.611. Binary F1 up to 0.99 versus 0.87 for standard normalisation.
  - Protocol: single 12-minute sessions (5 min quiet, 3 min static, 2 min moving, 2 min empty); labels are the protocol phase timestamps; no radar or camera ground truth; adjacent-room occupancy uncontrolled.
  - Stated limits: static-versus-moving discrimination, counting and localisation are "outside the abstraction's reach" because the normalisation removes absolute magnitude; one transfer direction fails (C to B, F1 0.524); multi-day stability not evaluated.
- "Less is More: The Dilution Effect" (arXiv preprint, Feb 2026): in a 12-day naturalistic residential deployment with 72 links at 1.4 Hz per link, a single well-placed link beat fusion of all 72 (AUC 0.541 versus 0.489), and random single-link selection matched optimised selection (p = 0.35). **[ABS]** — [arXiv 2602.10823](https://arxiv.org/abs/2602.10823)
  - Detection by state: empty rooms 98%, motion 100%, **stationary presence 38%**; sedentary activities (reading, TV) 38%. **[HTML]**
  - Per-link median AUC 0.633; 20% of link-days exceed 0.7 and 11% fall below chance. **[HTML]**
  - Caveats: 1.4 Hz is far below typical sensing rates; one room, apparently one occupant; AGC never addressed; the summariser flagged internal inconsistencies (window size, MLP shape, "all 10 folds" versus "7 of 10", occupancy hours). Treat as suggestive, not definitive. **[HTML]**
- AGC is the dominant receiver artefact. Portner et al. (IEEE IoT-J, 2026) identify AGC and subcarrier non-linearities as the main cross-device differences and show gain alignment recovers most lost accuracy. **[ABS]** — [arXiv 2605.26836](https://arxiv.org/abs/2605.26836)
- A practitioner field report (GitHub issue, Sept 2026, 4 ESP32-S3 nodes) observed per-frame mean CSI amplitude swinging from about 10 to 290 on one node while RSSI stayed at −50 to −55 dBm; after AGC cancellation, empty-room energy (about 170) was higher than seated-occupied energy (about 75), so absolute thresholds could not separate them; the adaptive floor absorbed a seated person within minutes; neither a breathing channel nor an eigenvalue path detected a still person; the breathing detector reported plausible rates in an empty home. A maintainer confirmed the last point on uncalibrated nodes. **[HTML; not peer reviewed, single rig]** — [RuView issue 1804](https://github.com/ruvnet/RuView/issues/1804)
- Community firmware handles gain by locking it: the ESPectre ESPHome component exposes a `gain_lock` option. **[SNIPPET; not peer reviewed]** — [Seeed wiki](https://wiki.seeedstudio.com/xiao-esp32--series-espresense/)
- Single-antenna ratio features exist: SA-WiSense (2025 preprint) proves that a cross-subcarrier CSI ratio cancels random phase offsets on a single antenna, for respiration sensing. **[ABS]** — [arXiv 2507.17623](https://arxiv.org/abs/2507.17623)
- By contrast, the classic CSI-ratio and conjugate-multiplication methods need two receive antennas on one NIC, as used by WiFi2Radar on the Intel 5300. **[FULL]** — [WiFi2Radar](https://avinashkalyanaraman.github.io/papers/wifi2radar.pdf)
- A Sensors 2025 review-plus-experiment on embedded WiFi sensing reports ESP32 practical limits: 64 subcarriers at 20 MHz reduced to 52 usable, 8-bit I/Q, usable receive rate up to about 182 estimates per second at a configured 200 (the watchdog triggers above that), serial output saturating near 30 packets per second in ASCII and 85 in binary; it uses amplitude only, does not discuss AGC, and does not evaluate static presence. **[HTML]** — [PMC12526573](https://pmc.ncbi.nlm.nih.gov/articles/PMC12526573/)
- Variance-based selection of a single subcarrier gave 92.43% activity accuracy at 232 ms latency on an ESP32-S3 in that study (motion activities, one link, in-domain). **[HTML]** — [PMC12526573](https://pmc.ncbi.nlm.nih.gov/articles/PMC12526573/)
- ESP32 limits appear in other tasks too: a systematic ESP32 study of multi-person gait identification found 39% to 56% accuracy across six separation methods and argues for a hardware sensing ceiling rather than an algorithmic one. **[ABS]** — [arXiv 2601.02177](https://arxiv.org/abs/2601.02177)
- An unreviewed project with three ESP32-S3 boards claims about 99.8% presence and about 93% for a three-state empty/static/moving cascade on a held-out subject. **[SNIPPET; anecdotal, same-environment]** — [GitHub project](https://github.com/Tahmid-Mahmud-Fahim/esp32-based-presence-and-motion-detection-using-wifi-csi)

### Inferences
- Honest reading: with 2 to 15 ESP32 links, motion is reliably detectable; a motionless person is detectable only as a displacement of the static channel from a recent, trusted empty baseline, and that displacement is of the same order as AGC steps and slow drift. The 56-link OpenCSI number and the 38% stationary detection in the 72-link low-rate study bracket the uncertainty; neither is a clean answer for 2 to 15 links at 20 Hz or more over multiple days. This is an open empirical question the student could answer with a radar as arbiter, and a careful negative result would itself be publishable.
- OpenCSI's own limitation is the student's opening: its normalisation deliberately discards magnitude, so it cannot do static-versus-moving, zones or counts. A labelled instance store keeps per-link structure (which links are perturbed, by how much, in what sign) and could in principle recover zone and count, but only if gain is controlled first. Per-frame gain normalisation (divide by frame mean or median across subcarriers), cross-subcarrier ratios, or firmware gain lock are prerequisites, not options.
- The dilution result warns against naive concatenation or averaging across links. A nearest-neighbour student over a concatenated all-links vector will suffer the same dilution; per-link experts with learned or radar-validated link weights, or link subsets per zone, are more defensible.
- A static-presence feature should be signed and structured (shape change across subcarriers per link), since OpenCSI's unsigned scalar z-score is what loses the information needed beyond binary presence.

### Gaps
- No peer-reviewed study found that reports static-person detection as a function of link count (2, 4, 8, 15) on ESP32 with a multi-day temporal split.
- Whether ESP-IDF exposes receive gain for compensation on each chip variant was not verified against Espressif documentation in this pass (one hobby source says the classic ESP32 does not expose it).
- Evidence for breathing-band detection of still people on ESP32 is anecdotal in what I found, with at least one report of false breathing rates in an empty home.

---

## 7. Evaluation practice

### Takeaway
The documented pitfalls are random window-level splits that leak subject or session identity, same-session train and test, and ignoring time; the careful recent papers use forward-chaining splits by day, held-out environments and hardware, and paired statistics. For a radar-taught model there is an additional, specific trap: scoring the student against the same radar that taught it.

### Cited Findings
- Re-evaluations of published WiFi HAR results show leakage inflates accuracy: with a correct subject-wise split, models reach only 63% to 72% of originally reported accuracy. **[SNIPPET]** — [Sensors 2024, PMC11679234](https://pmc.ncbi.nlm.nih.gov/articles/PMC11679234/); [Sensors 2024, PMC11124867](https://pmc.ncbi.nlm.nih.gov/articles/PMC11124867/)
- "Why Partitioning Matters" (Signals, 2025) attributes inflated results to random splitting without subject separation and recommends assigning each person's recordings wholly to train or test. **[SNIPPET]** — [MDPI Signals 6(4):59](https://www.mdpi.com/2624-6120/6/4/59)
- "Time matters" (Internet of Things, 2025) states that many works "focus on laboratory settings disregarding temporal generalization" and that "future research must consider time as a crucial factor both in the development and test of approaches". **[SNIPPET]** — [UJI portal record](https://portalcientific.uji.es/documentos/6844b0f9e2a55c4fb915bb25)
- The Dilution study is the best protocol example found for a multi-day ESP32 deployment: nested cross-validation with day-level forward chaining (expanding window, test days 2 to 12 never trained on), link rankings computed on training data only, ROC AUC with paired t-test, Wilcoxon signed-rank, Cohen's d and 10,000-iteration bootstrap confidence intervals, per-state detection rates (empty, motion, stationary), and labels with confidence tiers. **[HTML]** — [arXiv 2602.10823](https://arxiv.org/abs/2602.10823)
- OpenCSI shows both good and weak practice: a full train-by-test transfer matrix across rooms and chips including a same-room chip swap to separate hardware from geometry, and an abstention signal (maturity) for unreliable baselines; but in-session diagonal cells score 1.000 for both methods (uninformative), sessions are single recordings, labels are scripted phases, and it acknowledges that room and chip are confounded for one environment. **[HTML]** — [arXiv 2607.26665](https://arxiv.org/abs/2607.26665)
- Portner et al. isolate receiver effects by sending identical precoded signals to several receivers at once, which is the clean way to separate hardware variability from environment. **[ABS]** — [arXiv 2605.26836](https://arxiv.org/abs/2605.26836)
- WiFi2Radar reports a teacher-as-upper-bound number (97% radar-only) next to the student's, and leave-one-domain-out testing. **[FULL]** — [WiFi2Radar](https://avinashkalyanaraman.github.io/papers/wifi2radar.pdf)
- CSI-Bench was built because "fragmented, session-based recordings" do not reflect continuous daily activity, and reports substantial out-of-distribution drops across users, environments and hardware. **[ABS and SNIPPET]** — [arXiv 2505.21866](https://arxiv.org/abs/2505.21866)
- A practitioner observation consistent with these: an ESP32 classifier at about 80% on held-out captures from the same layout fell to about 29% in a cross-layout test. **[SNIPPET; anecdotal]** — [Medium post](https://medium.com/@nirmalvenkumar/esp32-wi-fi-csi-experiments-dfa0aad12d87)

### Inferences
Recommended protocol for a radar-taught WiFi model, derived from the above (my synthesis, not a published standard):

- **Independent ground truth.** Score against a third source the teacher never sees: a camera with manual or pose-model labels for an evaluation subset, pressure mat or door contact logs, or a scripted diary. Report teacher-versus-truth, student-versus-truth and student-versus-teacher separately. Agreement with the teacher alone measures imitation, including imitation of the radar's errors.
- **Prequential (test-then-train) evaluation.** For an online learner, predict each window before its label is admitted to the store; never shuffle. Insert a purge gap at least as long as the feature window plus any overlap between the last training sample and the first test sample.
- **Forward chaining by day**, with whole days held out, plus results reported as a function of time since last teacher label (minutes, hours, days) with the teacher switched off. This "teacher-off decay curve" is the direct measure of the claimed benefit and I found no paper reporting it.
- **Label-budget curves.** Accuracy versus teacher labels per class per hour, and versus memory size, so the result is comparable to few-shot work.
- **Mandatory baselines.** (a) Frozen model, never updated. (b) OpenCSI-style quiet-baseline rebuild only, triggered by a schedule. (c) The same, triggered by radar-certified emptiness. (d) Unsupervised test-time adaptation. (e) Best single link (the Dilution baseline). (f) Radar alone inside its field of view. (g) Oracle: retrain daily on true labels.
- **In-beam versus out-of-beam reporting.** Evaluate separately where the radar can see and where it cannot; the second number is the scientifically interesting one.
- **Per-state metrics.** Report empty, moving and still separately (macro-F1, per-class recall, false alarms per day on empty-house periods, missed-still-person duration). A single accuracy figure hides the still-person failure, as the 98%/100%/38% breakdown shows.
- **Confound logging.** Record AGC or gain state if exposed, RSSI, packet rate, temperature, re-association and channel-change events and device reboots; exclude or separately analyse windows around re-association, since a link that re-associates changes its channel estimate for reasons unrelated to people. Run empty-house controls across full day/night cycles to estimate drift with nobody present.
- **Furniture-move and fan tests.** Deliberate interventions: move a chair, open a door, run a fan in the radar beam with the room empty (teacher false positive), have a person sit still outside the beam (teacher false negative).
- **Statistics.** Multiple days and at least two rooms; paired comparisons across days with bootstrap confidence intervals; report run-to-run variance (which OpenCSI lists as missing).

### Gaps
- Link re-association artefacts: I found no paper that characterises them for ESP32 CSI; the recommendation above is from first principles.
- I did not find a published evaluation standard for teacher-in-the-loop sensing; the protocol above is assembled from adjacent practice.
- The data-leakage papers were read only as search summaries.

---

## 8. What would count as a real technical contribution; open problems

### Takeaway
"Radar labels WiFi" as a headline is not new (WiFi2Radar, 2024) and "an auxiliary sensor auto-labels and re-adapts an edge CSI model" has a camera precedent (maxVSTAR, 2025 preprint); a real contribution has to come from what those do not do: a noisy, partial-view, low-cost teacher; ESP32-class multi-link CSI; the static-presence class; continuous correction with a measured decay curve; and a memory-managed instance store.

### Cited Findings
- Prior claim to "first attempt of using radar as a training aid" for commodity WiFi belongs to WiFi2Radar; it covers Doppler translation for moving gestures on Intel 5300, offline. **[FULL]** — [WiFi2Radar](https://avinashkalyanaraman.github.io/papers/wifi2radar.pdf)
- The 2025 multi-modal WiFi overview lists no radar-teacher work and names teacher over-fitting and time/space alignment as open. **[HTML]** — [arXiv 2505.06682](https://arxiv.org/abs/2505.06682)
- Closed-loop teacher-driven adaptation of an edge CSI model exists with a camera teacher, recovering most but not all lost accuracy. **[ABS]** — [arXiv 2510.26146](https://arxiv.org/abs/2510.26146)
- OpenCSI states static-versus-moving, counting and localisation are beyond its abstraction and multi-day stability is untested. **[HTML]** — [arXiv 2607.26665](https://arxiv.org/abs/2607.26665)
- Multi-link fusion can hurt, and stationary presence was detected 38% of the time in a 72-link, 12-day deployment at 1.4 Hz. **[HTML]** — [arXiv 2602.10823](https://arxiv.org/abs/2602.10823)
- Static-channel tasks degrade over time even without physical changes. **[SNIPPET]** — [UJI portal record](https://portalcientific.uji.es/documentos/6844b0f9e2a55c4fb915bb25)
- Foundation models leave cross-environment accuracy low in absolute terms and do not report drift. **[HTML]** — [arXiv 2511.18792](https://arxiv.org/abs/2511.18792); [arXiv 2602.11200](https://arxiv.org/abs/2602.11200)

### Inferences

**Already solved, or close enough that claiming it is not defensible**
- Using another modality to label RF data instead of humans (2018 onward).
- Radar as a training-time aid for WiFi motion features (2024).
- Binary empty-versus-occupied on dense ESP32 meshes within a session, and zero-shot transfer of that across rooms with self-normalised z-scores (2026 preprint).
- Few-shot recalibration of WiFi models for motion and gesture tasks with a handful of samples per class.
- Motion detection on ESP32.

**What the evidence says is hard**
- A motionless person on single-antenna 20 MHz links, over days, with few links.
- Anything needing absolute amplitude under uncontrolled AGC.
- Cross-environment generalisation, even with million-sample pre-training.
- Keeping an online self-updating model from accumulating its own errors.

**Specific open technical problems a thesis could own**
1. **Teacher-error-aware supervision for structured, input-correlated noise.** Model the radar's false positives (fans, curtains), false negatives (stillness, range) and abstentions, and show a student trained with that model beats one trained with generic noisy-label methods (co-teaching, DivideMix) and naive trust.
2. **Partial field-of-view supervision.** Formalise radar-negative as "unknown outside the beam" and learn zone-level presence where no teacher label ever exists, using link geometry (which links cross which zones) to transfer. Measure out-of-beam accuracy against independent truth. Nothing found in RF sensing addresses this.
3. **Teacher-off decay and label-budget curves.** The first quantitative answer to "how often must the radar speak, and how fast does the student rot when it stops" for presence on ESP32, across days. This is a measurement contribution that the literature lacks.
4. **Radar as empty-room certifier versus radar as full labeller.** Show whether rich labels add anything over automatic baseline rebuilds triggered by certified emptiness. If they do not, that negative result redirects the field; if they do, it justifies the method.
5. **Drift-aware exemplar memory for CSI.** Admission, ageing, class balancing and editing rules for a small vector store under a noisy teacher, with accuracy per kilobyte and per millijoule against a tiny MLP with replay and against prototypes. Include the dilution problem: per-link or per-zone stores versus one concatenated vector.
6. **Static presence on few links, honestly measured.** Detection of a still person versus link count (2 to 15), with gain normalisation variants, using the radar plus an independent sensor as arbiters and a multi-day forward-chained split. A well-powered negative result is a contribution.
7. **Gain-robust, magnitude-preserving features.** OpenCSI buys robustness by discarding magnitude; find a representation that survives AGC yet keeps the per-link, per-subcarrier structure needed for still-versus-moving, zone and count (signed, shape-based, cross-subcarrier-ratio features).
8. **Mutual correction.** Use the modality gap in both directions: the WiFi student flags radar false triggers (radar fires, no link perturbed over a long window), giving a system more reliable than either alone inside the beam.
9. **Abstention.** A calibrated "don't know" for the student when its store is stale, extending OpenCSI's maturity idea from baselines to labelled memories.
10. **A public, multi-day, multi-link ESP32 dataset with synchronised radar and independent ground truth.** None of the datasets found (MM-Fi, XRF55, OPERAnet, CSI-Bench, the Dilution release, the "Time matters" Zenodo set) combines ESP32 multi-link CSI, a low-cost radar and multi-day continuous recording.

**Positioning advice**
- Cite WiFi2Radar as the direct ancestor and differentiate on label type, hardware class, teacher quality, online operation and the static class. Cite maxVSTAR as the closed-loop precedent with a privacy-invasive teacher, and argue the radar keeps the privacy property the camera gives up (the overview paper raises exactly this objection to camera teachers).
- Do not claim accuracy gains from the instance-based student without measuring them; claim update cost, absence of forgetting and inspectability, and report accuracy against a tiny neural baseline.
- Lead with problems 2, 3 and 6: they are the ones where the literature search came back empty and where the result is informative whichever way it goes.

### Gaps
- Novelty statements here rest on arXiv and web search with rate-limited scholarly indexes. Before a paper claims "first", run IEEE Xplore, ACM DL and Google Scholar queries for radar or PIR used as label sources for WiFi occupancy, and check patents (one patent on weakly supervised multi-modal sensing with machine-generated noisy labels surfaced in search: [US 11580421](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11580421), **[SNIPPET]**).
- Commercial systems (for example, radar-plus-WiFi presence products) were out of scope and may embody unpublished versions of these ideas.
- Several 2026 sources are preprints with no peer review (OpenCSI, Dilution, AM-FM, CSI-JEPA, CSI-Agent, maxVSTAR); the Dilution preprint in particular shows internal inconsistencies and its headline AUCs are near chance, so its strongest claims should be treated as hypotheses.
