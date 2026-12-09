# Practical feasibility: cheap mmWave radar as teacher for ESP32 WiFi CSI sensing, with a Pi Zero 2 W class edge memory (state of knowledge: 13 October 2026)

Source tags used below. **[MFR]** manufacturer or seller claim. **[DOC]** open firmware or library documentation. **[IND]** independent hobby review, forum report or blog (not peer reviewed). **[PR]** peer reviewed. **[PP]** preprint. **[SNIP]** taken from a search-result summary only; the page itself was not opened by me, so treat as a lead to verify. Dates are publication dates where the source gave one.

Research limits that apply to every section: arXiv, OpenAlex and Semantic Scholar API queries from the shell returned empty results or HTTP 429 during this session, so the "no peer-reviewed evaluation found" statements rest on web search only (about 20 queries). Hi-Link's own PDF datasheets were not opened; module figures come from ESPHome docs, library docs and review sites that restate them.

---

## 1. Cheap radar modules as a label source: what they output, at what rate, range, field of view, price, and how well they are tested

### Takeaway
The cheap modules split into three kinds: gate-energy presence sensors with no angle information (LD2410 family, LD2412, LD2420), a 3-target x/y tracker that is weak on motionless people (LD2450), and 60 GHz short-range vital-sign kits (MR60BHA2). I found no peer-reviewed or camera-referenced accuracy test of any of them; every accuracy statement available is a manufacturer figure or a hobbyist impression.

### Cited Findings

**HLK-LD2410 / LD2410B / LD2410C (24 GHz FMCW, presence + distance, no angle)**
- [DOC] Outputs over UART: moving-target distance (cm), still-target distance (cm), moving energy (0 to 100), still energy (0 to 100), detection distance. In "engineering mode" it also reports moving and still energy for each of 9 gates (G0 to G8) and a light value (0 to 255). — [ESPHome LD2410](https://esphome.io/components/sensor/ld2410/)
- [DOC] Gate size is 0.75 m by default or 0.2 m (firmware 2.04 or later on B/C; the fine setting limits range to 1.6 m). Maximum range stated as 6 m, detection angle plus or minus 60 degrees. — [aio-ld2410 concepts](https://aio-ld2410.readthedocs.io/en/v1.0.0/start/concepts.html)
- [DOC] Report rate: status reports arrive over serial "at a typical rate of about 10 per second". Reports stop while the module is in configuration mode. — [aio-ld2410 concepts](https://aio-ld2410.readthedocs.io/en/v1.0.0/start/concepts.html)
- [DOC] UART default 256000 baud, parity none, 1 stop bit; a hardware UART is recommended. ESPHome's default filters throttle sensors to one update per 1000 ms and apply a 1000 ms settle filter to binary sensors; presence stays on for a default 5 s timeout after the target leaves. — [ESPHome LD2410](https://esphome.io/components/sensor/ld2410/)
- [DOC] Detection logic: a target is declared in a gate when that gate's energy exceeds its threshold. Default thresholds (moving/still): G0 and G1 50/none, G2 40/40, G3 30/40, G4 20/30, G5 15/30, G6 to G8 15/20. — [aio-ld2410 concepts](https://aio-ld2410.readthedocs.io/en/v1.0.0/start/concepts.html); [ESPHome LD2410](https://esphome.io/components/sensor/ld2410/)
- [IND] 5 V supply, 3.3 V logic, about 80 mA continuous; street price roughly 3 to 6 USD; B has Bluetooth for the config app, C is the cheaper pin-header version with the same radar, S is a battery-oriented variant. "Clone risk is medium. Firmware differs by batch." — [atomic14 LD2410 page](https://www.atomic14.com/esp32/sensors/hlk-ld2410/)
- [IND, June 2024] Review list gives LD2410/B/C as 8 m motion / 5 m presence, 60 x 60 degree field of view, 5 to 12 V; LD2410S as the same range at 3 to 3.6 V, "extremely low power", no ESPHome support at that date. — [SmartHomeScene module list](https://smarthomescene.com/blog/the-ultimate-list-of-mmwave-radar-sensor-modules/)
- CONFLICT on range: 5 m rated with 0.75 m resolution ([esp32.co.uk, 18 Aug 2026](https://esp32.co.uk/ld2410-vs-ld2450-vs-ld2420-vs-rd-03d-best-mmwave-sensor/)), 6 m ([aio-ld2410](https://aio-ld2410.readthedocs.io/en/v1.0.0/start/concepts.html)), 8 m motion / 5 m presence ([SmartHomeScene](https://smarthomescene.com/blog/the-ultimate-list-of-mmwave-radar-sensor-modules/)). Nine gates of 0.75 m give 6.75 m at most.
- [SNIP] The LD2410 has no angular resolution, so several people in the same distance gate appear as one reading; it cannot count people or give coordinates. — [Industrial Monitor Direct knowledge base](https://industrialmonitordirect.com/blogs/knowledgebase/hlk-ld2410-mmwave-radar-multi-target-counting-limitations)
- [SNIP] Hi-Link's manual derives distance accuracy from the 0.75 m resolution and says real-world accuracy fluctuates with body shape and target state. — [Hi-Link LD2410 manual V1.03 (mirror)](https://seengreat.com/upload/file/86/HLK+LD2410+Life+Presence+Sensor+Module+Manual+V1.03(220629).pdf)

**HLK-LD2450 (24 GHz, up to three targets with x/y)**
- [DOC] Per target (up to 3): x in mm from -3000 to +3000, y in mm from 0 to 6000, speed in mm/s, angle, distance, "resolution", and a direction text (Stationary / Moving away / Approaching). Counts: total, still and moving target counts, also per zone for up to 3 rectangular zones. UART fixed at 256000 baud by default. ESPHome requires module firmware V2.02.23090617 or later. Default ESPHome filters again throttle to 1000 ms. — [ESPHome LD2450](https://esphome.io/components/sensor/ld2450/)
- [IND, 21 Sep 2026] 24.00 to 24.25 GHz FMCW, about 6 m, plus or minus 60 degrees azimuth, 3 targets, 10 frames per second, 5 V supply, "more than 200 mA". — [StudioPieters LD2450 guide](https://www.studiopieters.nl/the-complete-guide-to-the-hlk-ld2450-24ghz-multi-target-tracking-radar-module/)
- [MFR, SNIP] An Amazon listing gives distance accuracy 0.15 m and 10 Hz refresh. — [Amazon listing](https://www.amazon.com/JMT-HLK-LD2450-Trajectory-Induction-Measurement/dp/B0CGNMCTRC)
- [IND, June 2024, replies to April 2025] Listed as 6 m motion / 3 m presence, 60 x 60 degrees, annotated "Mediocre static presence detection performance." The site author states (28 Apr 2025) that LD2450 static performance drops off beyond about 2 m while the LD2410/LD2420 work to about 6 m, and (25 Apr 2025) that two radars are best if both tracking and static presence are needed. — [SmartHomeScene module list and comments](https://smarthomescene.com/blog/the-ultimate-list-of-mmwave-radar-sensor-modules/)
- [IND, 18 Aug 2026] Rated "Good, but micro-motion dependent" for static detection, against "Excellent" for LD2410 and "Very good" for LD2420. Ai-Thinker RD-03D V2 (8 m, 3 targets, x/y) is rated "Poor; cannot detect non-moving targets". — [esp32.co.uk comparison](https://esp32.co.uk/ld2410-vs-ld2450-vs-ld2420-vs-rd-03d-best-mmwave-sensor/)
- [SNIP] Troubleshooting guides say a completely stationary person may not register in the coordinate output, that coordinate jitter grows with distance, and that mirrors, metal walls and large glass create multipath "ghost targets". One open project builds an 80 x 80 background grid of static reflectors to suppress ghosts (a workaround, not a measurement). — [componentindex LD2450](https://componentindex.net/components/ld2450/); [PeterkoCZ91/HLK-LD2450-security](https://github.com/PeterkoCZ91/HLK-LD2450-security/blob/main/README.md)

**HLK-LD2412 and HLK-LD2420 (24 GHz gate-energy presence sensors)**
- [IND, June 2024] LD2412: 9 m motion / 6 m presence, 75 x 75 degrees, 3.3 to 5 V. LD2420: 8 m / 5 m, 60 x 60 degrees, 3 to 3.6 V. — [SmartHomeScene module list](https://smarthomescene.com/blog/the-ultimate-list-of-mmwave-radar-sensor-modules/)
- [IND, 18 Aug 2026] LD2420 outputs presence, moving distance and per-gate energy; about 9 m recommended (gate 15 is about 12 m with weaker accuracy); baud 256000 before firmware 1.5.3 and 115200 from 1.5.3. — [esp32.co.uk comparison](https://esp32.co.uk/ld2410-vs-ld2450-vs-ld2420-vs-rd-03d-best-mmwave-sensor/)
- [DOC, SNIP] ESPHome has a native `ld2412` platform; its docs give 115200 as the module's default baud. One review site states 256000 for the LD2412. CONFLICT; check the module. — [ESPHome LD2412](https://esphome.io/components/sensor/ld2412/); [atomic14 LD2412](https://www.atomic14.com/esp32/sensors/hlk-ld2412/)
- [IND, SNIP] Street prices: LD2412 about 5 to 8 USD (one EU shop 5.37 EUR before VAT), LD2420 about 2 to 3 USD. — [atomic14 LD2412](https://www.atomic14.com/esp32/sensors/hlk-ld2412/); [atomic14 LD2420](https://www.atomic14.com/esp32/sensors/hlk-ld2420/); [smarthomeshop.io LD2412](https://smarthomeshop.io/en/products/hlk-ld2412-24ghz-mmwave)

**Seeed MR60BHA2 (60 GHz breathing and heartbeat kit, includes a XIAO ESP32-C6)**
- [MFR] Breathing and heart rate are detected within 1.5 m; static human presence from 1.5 m up to 6 m. Arduino API outputs: breath rate, heart rate, distance, presence flag, phase values (total, breath, heart), and per-person target info (x/y, Doppler index, cluster ID). Firmware 1.6.4 added detection of up to three people within 6 m. UART 115200 baud. — [Seeed wiki, MR60BHA2 kit](https://wiki.seeedstudio.com/getting_started_with_mr60bha2_mmwave_kit/)
- [MFR] Seeed states the breath and heart functions are for sleep use and warns of significant inaccuracy when the person is seated at a desk or exercising. Within 1.5 m the module switches to vital-sign mode, which can reduce human-detection sensitivity. Recommended sleep mounting: about 1 m above the head of the bed, tilted 45 degrees, chest within 1.5 m. Keep away from other radars, moving curtains or plants, running water, large metal or mirrors, vibration and poor power supplies. — [Seeed wiki, MR60BHA2 kit](https://wiki.seeedstudio.com/getting_started_with_mr60bha2_mmwave_kit/)
- [MFR] No numeric accuracy is published. The wiki's own firmware notes say release 1.6.12 did not improve breathing and heart-rate accuracy. Power: about 0.5 W standby, 0.8 W active, 5 V input. — [Seeed wiki, MR60BHA2 kit](https://wiki.seeedstudio.com/getting_started_with_mr60bha2_mmwave_kit/)
- [MFR] The radar firmware is closed; Seeed allows radar customisation only for commercial customers, and radar firmware updates go over USB. — [Seeed wiki (pt-br), Home Assistant with MR60BHA2](https://wiki.seeedstudio.com/pt-br/ha_with_mr60bha2/)
- [MFR] Price shown on the Seeed store page: 26.99 USD (the page labelled this a 10+ price; no single-unit price was visible). MR60FDA2 fall-detection kit: 26.90 USD. — [Seeed store, MR60BHA2](https://www.seeedstudio.com/MR60BHA2-60GHz-mmWave-Sensor-Breathing-and-Heartbeat-Module-p-5945.html)
- [IND] Forum reports of missing heart-rate and respiration entities in Home Assistant with the stock kit. — [Seeed forum](https://forum.seeedstudio.com/t/mr60bha2-with-xia-esp32-c6-on-ha-esphome-missing-entities/292098)

**Seeed MR24HPC1, MR60FDA1/2, MR60BHA1**
- [IND, June 2024] MR24HPC1: 24 GHz, 5 m motion / 4 m presence, 90 x 60 degrees, 4.5 to 6 V. MR60BHA1: 60 GHz, 0.5 m / 1.5 m, 20 x 20 degrees. MR60FDA1: 60 GHz, 6 m / 3 m, 60 x 60 degrees. — [SmartHomeScene module list](https://smarthomescene.com/blog/the-ultimate-list-of-mmwave-radar-sensor-modules/)
- [DOC, claims only] RuView's ADR-063 lists approximate prices: MR60BHA2 about 15 USD, MR60FDA1 about 15, MR24HPC1 about 10 (presence, sleep stage, distance), LD2410 about 3, LD2450 about 5. The 15 USD MR60BHA2 figure conflicts with Seeed's 26.99 store price above. — [RuView ADR-063](https://github.com/ruvnet/RuView/blob/main/docs/adr/ADR-063-mmwave-sensor-fusion.md); [Seeed store](https://www.seeedstudio.com/MR60BHA2-60GHz-mmWave-Sensor-Breathing-and-Heartbeat-Module-p-5945.html)

**Failure modes reported for the cheap modules**
- [IND, 18 Aug 2026] False detections from thin walls, ceiling fans, curtains, moving doors, vibrating equipment and activity outside the intended room; furniture reflections at close gates; a radar can detect through a thin wall. Suggested tuning: ignore near gates and disable the gates that cover the far side of a thin wall. Fields of several radars should not overlap. — [esp32.co.uk comparison](https://esp32.co.uk/ld2410-vs-ld2450-vs-ld2420-vs-rd-03d-best-mmwave-sensor/); [esp32.co.uk LD2410 tuning guide](https://esp32.co.uk/ld2410-tuning-false-presence-esphome-sensitivity-guide/)
- [IND, SNIP] Home Assistant forum: a ceiling fan near an LD2410B gave "an almost continuous moving target peaking at about 4 m" that the user could not filter out; another user saw storm-driven triggers through windows; another saw "no presence" reported while still-gate energy was above threshold; a user with brick walls reports the radar goes through walls, "especially wooden, thin ones". — [HA community, "LD2410 esphome tips"](https://community.home-assistant.io/t/ld2410-esphome-tips/477058?page=33)
- [DOC, March 2026] RuView ADR-063 states mmWave needs line of sight and has about 3 m useful range in a roughly 120 degree cone for its fusion purpose. Its only recorded live capture shows respiration 22 and heart rate 92 bpm reported at the same time as distance 0 cm, target count 0, person state OFF, an internal inconsistency the ADR does not discuss. — [RuView ADR-063](https://github.com/ruvnet/RuView/blob/main/docs/adr/ADR-063-mmwave-sensor-fusion.md)

**Independent accuracy tests**
- I found none that used a reference instrument. Two extended searches for peer-reviewed or camera-referenced evaluations of LD2410 or LD2450 returned only vendor pages, tutorials (for example [DroneBot Workshop LD2410C](https://dronebotworkshop.com/ld2410c-human-sensor/), [how2electronics](https://how2electronics.com/ld2410-sensor-with-esp32-human-presence-detection/)) and qualitative comparisons. — [esp32.co.uk comparison](https://esp32.co.uk/ld2410-vs-ld2450-vs-ld2420-vs-rd-03d-best-mmwave-sensor/)

### Inferences
- What each module can honestly label:

| Label wanted | LD2410 / LD2412 / LD2420 | LD2450 | MR60BHA2 |
|---|---|---|---|
| Empty vs occupied (person moving) | Yes, within cone and range | Yes | Yes |
| Empty vs motionless person | Best of the cheap options by reviewer consensus; unmeasured | Weak beyond about 2 m | Claimed 1.5 to 6 m; unmeasured |
| Still vs moving | Yes (separate energies) | Yes (speed, direction text) | Partly |
| Distance (range) | Yes, 0.75 m bins (0.2 m to 1.6 m) | Yes | Yes |
| x/y position | No | Yes, up to 3 targets, about 10 Hz | Target x/y in API; unmeasured |
| Count 1 to 3 | No | Nominally up to 3; ghosts and dropped still targets | Up to 3 claimed (fw 1.6.4) |
| Breathing / heart rate | No | No | Yes within 1.5 m, lying still only |

- Reviewer agreement that the LD2410 holds a still person better than the LD2450 is consistent across four independent hobby sources but rests on no numbers. For a thesis it is a hypothesis to test in week 1, not a fact.
- The LD2450 is a tracker: when a person stops moving it may drop the target, so "count = 0" from an LD2450 is not evidence of an empty room. A pairing of LD2450 (position, count while moving) with LD2410 or LD2412 (still presence) is what hobby builders converge on, and it is the natural teacher configuration.
- The radar sees a cone of about 120 degrees out to 5 or 6 m from one wall; a WiFi link is sensitive along and around its path, including behind furniture and partly through walls. The two sensors do not cover the same volume. Labels are only valid where the radar cone and the links' sensitive regions overlap, and both can be triggered from the neighbouring room through a thin wall, in different places.
- Per-gate energies in LD2410 engineering mode are a richer teaching signal than the binary flag: they allow a soft or confidence-weighted label and allow the student to discard low-confidence windows.

### Gaps
- No camera-, mocap- or pressure-mat-referenced accuracy figure exists in what I found for any LD24xx or Seeed MR module (sensitivity and specificity for a motionless person, count accuracy for 1 to 3 people, position error in metres). This is the largest evidence gap in the whole project, and a small one that the student could fill.
- Hi-Link datasheet values not verified at source: LD2450 average current (one blog says more than 200 mA; I recall a lower datasheet figure but could not confirm it), LD2412 and LD2420 report rates, LD2410S specifications and output format, minimum detection distance and recommended mounting height for each module.
- MR60FDA2 and MR24HPC1 output formats and rates were not retrieved in detail. Andreas Spiess video tests were not located by search.
- Pet behaviour (cats and dogs as targets) was not found in any source with data.

---

## 2. Is a cheap radar good enough to be "ground truth"? What researchers use as reference

### Takeaway
No. Published multi-modal datasets and radar evaluations use cameras with pose estimation, depth cameras, LiDAR or motion capture as reference, and even the far more capable TI IWR6843 radar is documented to lose motionless people. A cheap radar is defensible as a "noisy teacher" or "weak label source", provided the thesis measures the teacher's own error against a better reference on a subset.

### Cited Findings
- [PR, NeurIPS 2023] MM-Fi annotates with 2D/3D pose derived from RGB-D (Intel RealSense D435) and uses LiDAR (Ouster OS1) alongside; radar is a sensed modality, not the reference. The paper notes the mmWave point cloud is sparse and sometimes returns an empty frame. — [MM-Fi paper](https://arxiv.org/pdf/2305.10345)
- [PR, NeurIPS 2025] OctoNet uses a professional motion-capture system for 3D pose labels across 12 modalities, 41 participants. — [OctoNet, NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/14950adea25005f89545688fe97fe5ea-Abstract-Datasets_and_Benchmarks_Track.html)
- [PR] XRF55 pairs Wi-Fi, RFID and mmWave with synchronised Azure Kinect RGB, depth and IR video. — [XRF55 project page](https://aiotgroup.github.io/XRF55/)
- [PP, Jan 2024] A smart-building people-counting system with three TI IWR6843 radars used two tripod cameras with PoseNet detection and re-identification at 2 fps as ground truth. The authors state that the radars report almost no points without motion, so stationary people lose their tracks after a long enough interval; multipath creates false detections; each wall radar has a blind zone nearest to it. Only four people were tested; no numeric accuracy is given. Data: Zenodo 10.5281/zenodo.10572015. — [arXiv 2401.17949](https://arxiv.org/html/2401.17949v1)
- [PR, SNIP, 2023] Li and Hishiyama: a single-chip mmWave radar reached 83.5 % overall counting accuracy for walking people with 0.17 m median position error against two-camera tracking; about 93 % with cameras added as sub-sensors. — [ResearchGate record](https://www.researchgate.net/publication/375856905_An_Indoor_People_Counting_and_Tracking_System_using_mmWave_sensor_and_sub-sensors)
- [PR, SNIP, 2026] A 60 GHz radar plus ResNet-50 reports 98.86 % counting accuracy for 0 to 3 people; the same paper notes a prior camera-assisted approach fell from 89 % to 71 % when the radar was moved to different positions and angles. — [Sensors 26(4):1289](https://doi.org/10.3390/s26041289)
- [PR, 2024, from earlier project notes] ESP32 CSI respiration rate was validated against a respiration belt (Bland-Altman limits about 1.29 and 1.06 breaths per minute). — [IEEE DataPort record](https://ieee-dataport.org/documents/respiration-rate-measurement-validity-and-repeatability-ubiquitous-non-contact-wi-fi)
- [IND, July 2026] The wisent ESP32 hobby project used self-cued, self-scored dwell positions (voice and on-screen prompts at measured spots); no camera or radar. — [wisent README](https://github.com/jussi-modernpath/wisent)
- [PP, Feb 2026] The nine-node ESP32-C3 dataset describes its labels only as "semi-automatic ground truth labels for presence, activity, and occupancy count". — [Zenodo 10.5281/zenodo.18486250](https://zenodo.org/record/18486250)
- [DOC, March 2026] RuView's ADR-063 itself proposes "mmWave vitals serve as ground truth for CSI model training and calibration"; status is Proposed, with no test data. — [RuView ADR-063](https://github.com/ruvnet/RuView/blob/main/docs/adr/ADR-063-mmwave-sensor-fusion.md)

### Inferences
- Reference hierarchy the thesis can state honestly, strongest first: (1) manual protocol with a logged schedule (person told where to be and when; door contact confirms an empty room), which is exact for empty/occupied and zone; (2) camera with pose estimation or a depth camera for position and count, used on a subset because of privacy; (3) cheap radar for continuous unattended labelling. The radar's value is scale and privacy, not accuracy.
- The first experiment should be a teacher audit: one or two days of scripted sessions where the radar label is compared with the script (and optionally a webcam running an off-the-shelf pose model on a laptop, frames discarded after pose extraction). Report the teacher's confusion matrix for empty / still / moving, and position error for the LD2450. Student accuracy can then be reported both against the radar and against the script, which separates "student copies teacher errors" from "student is wrong".
- Empty-room labels are the cheapest to make trustworthy without any sensor: a door contact (reed switch, a few dollars) plus "nobody home" gives certain negatives. Certain negatives matter more than certain positives for a drift detector that uses an empty-room baseline.
- What a cheap radar cannot label at all: anything outside its cone or beyond about 5 to 6 m, people behind furniture or other people, more than three people, identity, posture, activity class, and (for LD24xx) breathing. A motionless sleeper under a duvet at 4 m is exactly the case where both teacher and student are weakest, so agreement between them there is weak evidence.

### Gaps
- No source compares a cheap radar module against a camera, depth camera, motion capture or floor pressure sensor for presence or position. Floor pressure mats and door sensors as occupancy references were not found in the sources retrieved.
- Aqara FP2 (uses a TI IWR6843-class chip according to a SmartHomeScene comment) or similar consumer radars have no independent accuracy study in what I found.

---

## 3. Time synchronisation and data collection: radar on an ESP32 UART alongside CSI capture

### Takeaway
Wiring an LD2410 or MR60BHA2 to a CSI node is supported in RuView firmware (auto-detect, fused packet since v0.5.0), but that path fuses radar and CSI inside the firmware and is documented as "Proposed" with no validation; for teacher-student work the radar stream should be logged raw and separately. Radar frame rates (about 10 Hz, 1 Hz for vitals) and hold timers set the label time resolution, not the CSI rate.

### Cited Findings
- [DOC, 15 Mar 2026] ADR-063 (status Proposed): at boot the firmware probes the configured UART pins (example TX 17, RX 18), identifies the sensor family, and emits a fused vitals packet with magic `0xC5110004`, described as 48 bytes, containing fused breathing and heart rate, presence score, motion energy, person count, mmWave type, raw mmWave HR/BR, mmWave distance, target count and confidences. The listed fields sum to 44 bytes, not 48. Fusion modes: kalman, vote, mmwave-primary, csi-primary. mmWave vitals input is 1 Hz. All implementation phases are estimates; none is marked complete. The ESP32-C6 is described as unable to run the full CSI pipeline and serves only as a radar bridge. Radar adds about 15 mA per node (ADR's figure). — [RuView ADR-063](https://github.com/ruvnet/RuView/blob/main/docs/adr/ADR-063-mmwave-sensor-fusion.md)
- [DOC, SNIP] RuView release v0.8.2-esp32 fixed phantom LD2410 detection: the probe matched only the 4-byte header `0xF4F3F2F1`, so line noise at 256000 baud on an unconnected UART could "detect" a sensor and start a UART task; the fix requires a full validated report frame. The MR60BHA2 probe got the same check in v0.8.1. — [RuView v0.8.2-esp32 release notes](https://newreleases.io/project/github/ruvnet/RuView/release/v0.8.2-esp32)
- [DOC, SNIP] A packaged RuView "mmwave" skill describes a host script `scripts/mmwave_fusion_bridge.py` that bridges radar HR/BR and CSI, and states the C6 "is not a WiFi-CSI node (use an ESP32-S3 for CSI)". — [RuView mmwave skill listing](https://tessl.io/registry/skills/github/ruvnet/RuView/ruview-mmwave)
- [Project's own code reading, docs/30-presence-detection-ruview.md, Oct 2026] When a radar is detected the fused packet replaces the vitals packet; with a 60 GHz radar the firmware weights radar 80 % and CSI 20 %; the Cognitum Seed bridge does not parse `0xC5110004` and the Seed's 8-dimensional feature vector has no radar field; the fusion bridge script reads two serial ports and prints values, it does not talk to a Seed. — [RuView firmware source tree](https://github.com/ruvnet/RuView/tree/main/firmware/esp32-csi-node/main)
- [DOC] ESPHome has native components for LD2410, LD2450, LD2412 (and LD2420 per reviews); all need hardware UART, 8N1; LD2410/LD2450 at 256000 baud. Default filters reduce output to 1 update per second unless overridden with `filters: []`. LD2450's `on_data` trigger fires after each radar report. — [ESPHome LD2410](https://esphome.io/components/sensor/ld2410/); [ESPHome LD2450](https://esphome.io/components/sensor/ld2450/); [ESPHome LD2412](https://esphome.io/components/sensor/ld2412/)
- [DOC] LD2410 presence has a configurable hold timeout (default 5 s) after the target leaves; engineering mode "uses more resources and should only be enabled when needed"; Bluetooth is on by default on B/C. — [ESPHome LD2410](https://esphome.io/components/sensor/ld2410/)
- [DOC] Running the vendor phone app and a serial library at the same time causes conflicting requests; reports stop in configuration mode. — [aio-ld2410 concepts](https://aio-ld2410.readthedocs.io/en/v1.0.0/start/concepts.html)
- [PR] For scale: MM-Fi synchronises all sensors through one mini-PC running ROS, picks the nearest-timestamp frame per modality, and reports synchronisation error within 25 ms; fused data are at about 10 Hz. — [MM-Fi paper](https://arxiv.org/pdf/2305.10345)

### Inferences
- Recommended capture design: timestamp both streams at one clock. Either (a) radar on a second UART of a CSI node, both stamped with the node's microsecond timer and sent in separate UDP packets, or (b) radar on its own ESP32 or USB-serial adapter into the same logging host, stamped at arrival. For presence labels, alignment within 100 to 200 ms is enough because the radar itself updates at 10 Hz and windows are seconds long; the MM-Fi 25 ms figure is a ceiling nobody needs here.
- Do not train on RuView's fused packet. It mixes teacher and student (80/20) before logging, which makes teacher-student evaluation circular. Log raw radar frames and raw CSI (`0xC5110001`) and fuse offline.
- Label lag is asymmetric: radar presence turns on within a fraction of a second but turns off only after its hold timer (5 s default, often set to tens of seconds in home use). Windows within the hold time after an exit are mislabelled "occupied". Set the timer to the minimum for data collection and drop or relabel transition windows.
- LD2410B/C Bluetooth advertises in the 2.4 GHz band the CSI links use; turning it off removes one avoidable interferer. The 24 GHz and 60 GHz radar emissions themselves are far from 2.4 GHz and should not disturb CSI. (Reasoned, not sourced.)
- The stock MR60BHA2 kit is a separate WiFi device (ESP32-C6 with ESPHome). It adds its own 2.4 GHz traffic to the room and its timestamps come through Home Assistant at about 1 Hz; reading its UART directly from a logger gives cleaner timing.
- ESP32-S3 has spare hardware UARTs, so one LD2410 per CSI node is electrically simple; the practical risk is the CSI callback and a 256000-baud UART competing on one core at high packet rates. Test dropped radar frames and CSI frame rate with the radar attached versus detached.

### Gaps
- No source measures radar-to-CSI timing offset on an ESP32, or CSI packet loss with a radar UART active.
- RuView's user guide section on mmWave and the firmware files were not fetched by me in this session; statements about them come from ADR-063, release notes, a skill listing and the project's earlier local code reading.
- Whether the Espressif esp-csi examples have any radar hook was not checked (I expect not).

---

## 4. Public datasets with both mmWave radar and WiFi CSI, and ESP32 CSI datasets with presence labels

### Takeaway
Datasets that record radar and WiFi CSI together exist (MM-Fi, XRF55, OctoNet), but all use multi-antenna 5 GHz NICs or routers and a research-grade TI radar, contain only action clips with a person always present, and are non-commercial; none has an empty-room or presence task. For presence, the usable public data are ESP32-only (OpenCSI, "Less is More", Strohmayer and Kampel), without radar. I found no public dataset pairing ESP32 CSI with a cheap radar, which is itself a gap the thesis could fill.

### Cited Findings

**Radar + WiFi CSI recorded together**

| Dataset | WiFi side | Radar | Size and tasks | Empty / presence? | Licence |
|---|---|---|---|---|---|
| MM-Fi (NeurIPS 2023) | Two TP-Link N750 APs, Atheros CSI Tool, 5 GHz, 40 MHz, 114 subcarriers per antenna pair, 1 TX antenna x 3 RX antennas, about 100 Hz | TI IWR6843 60 to 64 GHz point cloud | 40 subjects, 4 environments, 27 action classes (14 daily, 13 rehabilitation), 1080 sequences, 320.76k frames; pose and action labels; subject about 3 m from platform | No empty or presence class listed | CC BY-NC 4.0 |
| XRF55 | Intel 5300, 5.64 GHz (channel 128), 1 TX, 3 receivers x 3 antennas, 30 subcarriers, 200 packets/s | TI IWR6843ISK with DCA1000 raw capture, 20 frames/s | 39 subjects, 55 action classes, about 42.9K five-second samples, 4 scenes; plus RFID and Azure Kinect | None | CC BY-NC 4.0; mmWave raw-data link reported expired on the project page |
| OctoNet (NeurIPS 2025) | Wi-Fi (chipset not confirmed by me) | 5 FMCW + 1 SFCW mmWave, plus UWB | 41 participants, 12 modalities, 3 scenes, 5 sensing nodes, motion-capture pose labels | Not confirmed | Older HF release says research/educational use only, "as is" |

  Sources: [MM-Fi paper](https://arxiv.org/pdf/2305.10345); [MM-Fi repository](https://github.com/ybhbingo/MMFi_dataset); [XRF55 project page](https://aiotgroup.github.io/XRF55/); [OctoNet NeurIPS page](https://neurips.cc/virtual/2025/poster/121376); [OctoNet earlier HF release](https://huggingface.co/datasets/hku-aiot/OctoNet-previous)
- [PR] MM-Fi raw RGB, infrared and depth images are not public; 17 keypoints from a pose model are provided instead. Download is via Google Drive or Baidu. — [MM-Fi repository](https://github.com/ybhbingo/MMFi_dataset)
- [PP/PR] OPERAnet combines WiFi CSI, passive WiFi radar, UWB and Kinect (no mmWave); about 8 hours from 6 participants with 6 activities per its paper, and a survey describes background and crowd-counting segments. The two descriptions differ in detail. — [OPERAnet paper](https://arxiv.org/pdf/2110.04239); [WiFi generalisability survey](https://arxiv.org/pdf/2503.08008)
- [PP, SNIP] XRF V2 (IMWUT 2025): Wi-Fi (1 TX, 3 RX at 5.64 GHz, 200 packets/s) with IMUs and RGB+D+IR video, 16 volunteers, 3 home-like scenes, 16 h 16 min; no radar. — [XRF V2 paper](https://arxiv.org/html/2501.19034v1)
- [PP, SNIP] CSI-Bench (2025) is a large in-the-wild WiFi benchmark whose hard tier includes ESP32-based CSI; no mmWave modality. — [CSI-Bench](https://arxiv.org/html/2505.21866v1)
- [PP, SNIP] mmHSense (2025) is a 60 GHz ISAC dataset with Kinect ground truth; its "CSI" is from a 60 GHz testbed, not 2.4 GHz WiFi. — [mmHSense](https://arxiv.org/pdf/2509.21396)
- [PP, Jan 2024] Radar-only with camera reference: three IWR6843 radars and two cameras, people counting, open data. — [arXiv 2401.17949](https://arxiv.org/html/2401.17949v1)

**ESP32 CSI datasets with presence, empty-room or multi-day content (no radar)**
- [PP, 4 Feb 2026] "Less is More: The Dilution Effect in Multi-Link Wireless Sensing" dataset: nine-node ESP32-C3 mesh, 5 x 4 m residential room, 72 directed links, over 300 hours continuous, 1.6 million time windows, 52 complex subcarriers per sample, semi-automatic labels for presence, activity and occupancy count; two archives covering 1 to 13 January, 45.7 GB; CC BY 4.0; a newer version of the record exists. The Zenodo text says about 10 Hz per link, whereas the paper (per earlier project notes) describes a 720 ms TDMA cycle, about 1.4 Hz. CONFLICT to check. — [Zenodo 10.5281/zenodo.18486250](https://zenodo.org/record/18486250); [arXiv 2602.10823](https://arxiv.org/html/2602.10823v2)
- [PR-accepted per Zenodo, 28 Apr 2026] OpenCSI LCN 2026 dataset: raw CSI and per-trial calibration state from four ESP32 deployments, four 12-minute protocol sessions across three rooms, three chip variants (S3, C3, C6), four board batches; 723.8 MB; CC BY 4.0; code at github.com/sensing-group/OpenCSI. — [Zenodo 10.5281/zenodo.19861032](https://zenodo.org/records/19861032)
- [PR, ICVS 2023] Strohmayer and Kampel, ESP32 presence and activity datasets: DP_LOS (1 room, 392 samples) and DP_NLOS (5 rooms through walls, 384 samples) with classes "no presence" and "presence in room 1 to 5"; activity sets with no activity / walking / walking + arm-waving; each sample is 4 s at 100 Hz; one person; 14.8 MB. Zenodo lists CC BY 4.0, while the description says non-commercial research only. Presence here means a walking person. — [Zenodo 10.5281/zenodo.8021099](https://zenodo.org/records/8021099)
- [SNIP, from Zenodo API listing] RF_ESP32_Dataset v1.0.1 (30 Sep 2026): 192 sessions (71 human activity, 63 metal object, 58 environment with metal), 2.4 GHz, 20 MHz, 64 subcarriers, CC BY 4.0. — [Zenodo 10.5281/zenodo.23053384](https://doi.org/10.5281/zenodo.23053384)
- [SNIP, from Zenodo API listing] WiFi-Wild (HAR under everyday life changes, 6 Nov 2025, 2.4 GB, CC BY 4.0); hardware not confirmed by me. — [Zenodo 10.5281/zenodo.18431784](https://doi.org/10.5281/zenodo.18431784)
- [PR, 2024, from earlier project notes] ESP32 CSI respiration with a respiration-belt reference, public on IEEE DataPort. — [IEEE DataPort](https://ieee-dataport.org/documents/respiration-rate-measurement-validity-and-repeatability-ubiquitous-non-contact-wi-fi)

**Transferability evidence**
- [PP, May 2026, from earlier project notes] Training on one receiver type and testing on another with raw CSI dropped activity-recognition accuracy below 60 % (about 20 % on one ESP32); per-frame normalisation recovered above 82 %, with residual 10 to 15 % worst-case loss. Two ESP32-S3 units differed from each other. — [arXiv 2605.26836](https://arxiv.org/html/2605.26836v1)
- [PR] MM-Fi's own authors point out that earlier methods handled only 30 subcarriers while MM-Fi has 114 per antenna pair. — [MM-Fi paper](https://arxiv.org/pdf/2305.10345)

### Inferences
- MM-Fi and XRF55 can test the method ("radar-derived label supervises a CSI model") only in the form "radar point cloud to coarse label (distance, lateral position, motion energy) to CSI regressor". They cannot test presence, empty-room baselines, motionless people, or drift over days, because every clip has an active person at about 3 m in a short session.
- Transfer to single-antenna 2.4 GHz ESP32 is poor on every axis: 5 GHz vs 2.4 GHz, 40 MHz vs 20 MHz, 114 or 30 subcarriers vs 52, three receive antennas (phase differences available) vs one, a 60 GHz TI radar with raw or point-cloud output vs a module that emits three numbers. A crude emulation is possible (keep one RX antenna, amplitude only, subsample to 52 subcarriers, reduce the radar cloud to centroid range and count), and results should be presented as a method sanity check, not as a performance forecast.
- The honest pre-build test plan uses two different public resources for two different questions: (i) MM-Fi or XRF55 for "can a radar-derived coarse label train a CSI model at all"; (ii) OpenCSI and "Less is More" for "how much presence signal do ESP32 links carry, and how fast does it drift", with dataset labels standing in for the radar. Injecting synthetic label noise shaped like radar errors (missed still person, hold-timer lag) into (ii) estimates how much teacher noise the student tolerates.
- Non-commercial licences on MM-Fi and XRF55 are fine for a thesis but would block reuse in a product such as the Seed.
- Absence of any public ESP32-CSI + cheap-radar dataset means a released, well-documented multi-day recording of that kind would be a contribution in its own right.

### Gaps
- OctoNet's WiFi hardware, band, licence of the current release and whether any no-person recordings exist were not confirmed. Its repository (github.com/aiot-lab/OctoNet) was not opened.
- MM-Fi's 27 action names were not extracted; whether any action is "standing still" is unknown to me. No empty-room recordings are mentioned in the paper text I searched.
- Whether the OpenCSI dataset README defines what "static" subjects did (seated, lying, asleep) is unknown; the Zenodo page defers to README.md and DATASHEET.md inside the archive.
- Scholarly API searches failed this session (arXiv returned empty feeds, Semantic Scholar 429, OpenAlex empty), so 2025 to 2026 datasets combining ESP32 CSI with any radar may exist and have been missed. A manual check of Google Scholar, IEEE DataPort and Hugging Face for "ESP32 CSI radar dataset" is advised.

---

## 5. What signal is actually available: motionless-person detection with single-antenna ESP32 CSI versus link count and geometry

### Takeaway
Evidence is split and the split lines up with link count, geometry and transmitter control: 56 node-to-node links per room with per-link baseline normalisation gave empty-vs-static F1 about 0.99 (OpenCSI), 72 links at 1.4 Hz without that care gave 38 % stationary detection and chance-level fusion ("Less is More"), and 3 links to a home access point gave near-chance AUC for a sleeper (RuView discussion #1416). Positive ESP32 breathing results all come from a dedicated transmitter-receiver pair with the person on or near the link.

### Cited Findings
- [PP, 29 Jul 2026; dataset labelled IEEE LCN 2026] OpenCSI: ESP32 meshes of eight nodes (56 directed links) per environment; chips S3, C3, C6. Calibrated cross-environment F1: empty vs static 0.986 / 0.987, empty vs moving 0.964 / 0.959, empty vs all occupied 0.982 / 0.978. Method: per-link Z-score against a quiet-period baseline, gain-factor inversion, linear phase detrend, outlier rejection. Using a wrong baseline drops F1 from 0.98 to 0.25; 30 s of fresh quiet data restores it. Stated limits: needs a known-empty bootstrap, multi-day stability not bounded, static-vs-moving discrimination does not transfer, adjacent-room occupancy uncontrolled. — [arXiv 2607.26665](https://arxiv.org/html/2607.26665v1); [OpenCSI dataset](https://zenodo.org/records/19861032)
- [PP, 2 Mar 2026] "Less is More" (Khamaisi and Rodrigues): 9 ESP32-C3, 72 directed node-to-node links, TDMA at about 1.4 Hz, 5 x 4 m living room, 12 days (2 to 13 Jan 2026). Detection rates: empty 98 %, motion 100 %, stationary presence 38 %. All-72-link ROC AUC 0.489; best SNR-selected single link 0.541; per-link median AUC 0.633, about 20 % of link-days above 0.7 and about 11 % below chance. The best link changed about every 3 days among 4 links; the authors recommend weekly recalibration and a first-Fresnel-zone check for choosing links. — [arXiv 2602.10823](https://arxiv.org/html/2602.10823v2)
- [IND, 24 Jul 2026] RuView discussion #1416 (author bcarpio): 3 ESP32-S3-DevKitC-1, RuView firmware v0.6.7 raw passthrough, all nodes associated to the same access point, nodes about 4 m apart in one bedroom and not placed to the guide's recommendations. Sleeping occupant (5.9 h) vs empty room, amplitude window features. Drift-controlled AUC (occupied window 37 min after the empty one): node1 1.000, node2 0.607, node3 0.581, all three 0.576. Node1's 1.000 coincided with RSSI about -59 dBm empty and about -87 dBm occupied, read by the author as a re-association artefact. Node3 fell from 0.963 (confounded with time of day) to 0.581 (controlled). The server classifier labelled a known-empty room "present" 31 of 31 frames. One reply (27 Aug 2026) asks about external antennas; unanswered. Radar is not mentioned. — [RuView discussion #1416](https://github.com/ruvnet/RuView/discussions/1416)
- [IND, SNIP, 2026] RuView issue #1440 reports the same pattern on three nodes: real CSI, but two apparent presence breakthroughs "collapsed under a same-time-of-day control"; cites #1401 (flickers present in an empty room) and #1422 (breathing extractor pins to 30 BPM in an empty room). — [RuView issue #1440](https://github.com/ruvnet/RuView/issues/1440)
- [IND, paused 30 Jul 2026] wisent: five single-antenna ESP32-S3 (about 8 USD each) in an ESP-NOW node-to-node TDM mesh, 10 node pairs (20 directed links), rounds at 50 Hz, about 59 frames/s per link, one USB cable to a gateway node. Stationary person, gain-calibrated, leave-one-out over five dwell positions: median error 0.75 m, 5 of 5 quadrants; uncalibrated 3.05 m, 2 of 5. Walking tracking unsolved (2.7 to 2.8 m). Breathing 10 to 12 bpm "plausible" with no ground truth, and an earlier reading was a filter artefact. An ESP32 per-packet scaling of channel-estimate blocks caused 92.9 % empty-room false alarms until normalised (0.0 % after, same capture). No blind test; drift over days not addressed. — [wisent README](https://github.com/jussi-modernpath/wisent)
- [IND, July 2026] wisent on routers: of 3,442 beacons from consumer mesh access points, none yielded CSI, because beacons go out at the 1 Mbps DSSS rate and ESP32 CSI comes only from OFDM training fields. A node at -77 dBm received 5.6 of 58 frames/s under MCS5 backhaul; MCS0 fixed that at the cost of airtime. A half-wall cost 14.8 dB at floor level and about 0 dB when nodes were raised. — [wisent README](https://github.com/jussi-modernpath/wisent)
- [MFR/DOC] Espressif's esp-csi describes three ways to obtain CSI: from router ping replies (depends on router placement and protocol support), device-to-device via the router, and from a dedicated packet-sending device, which it says is unaffected by the router and has "the highest detection accuracy and reliability". It also states an external IPEX antenna performs better than the PCB antenna. — [espressif/esp-csi](https://github.com/espressif/esp-csi)
- [PP, Jul 2025] SA-WiSense: respiration sensing on single-antenna ESP32 hardware, 91.2 % detection rate at up to 8 m by its abstract; framed as removing the "blind spots" that single-antenna devices suffer. — [arXiv 2507.17623](https://arxiv.org/abs/2507.17623)
- [PP, Oct 2025, SNIP] PulseFi: two single-antenna ESP32s as a transmitter-receiver pair at 80 Hz, seven participants, cardiopulmonary monitoring. — [arXiv 2510.24744](https://arxiv.org/pdf/2510.24744)
- [PR, 2022, SNIP] One ESP32 transmitter-receiver pair estimating breathing rate of a stationary subject with Hampel filtering and the five most variable subcarriers. — [JCDE 9(3):992](https://academic.oup.com/jcde/article/9/3/992/6590610)
- [PR, 2024, SNIP] ESP32 respiratory-rate estimation during sleep with normal, fast and slow breathing. — [Applied Sciences 14(15):6458](https://www.mdpi.com/2076-3417/14/15/6458)
- [PR, 2016, from earlier project notes] Respiration detectability with WiFi depends on location and orientation relative to Fresnel zones; centimetre-scale position changes move a subject between detectable and undetectable. — [ACM DOI 10.1145/2968219.2971394](https://www.doi.org/10.1145/2968219.2971394)
- [PP, May 2026, from earlier project notes] ESP32 AGC behaviour "looks almost random"; per-frame l1 normalisation followed by feature standardisation was the best preprocessing tested. — [arXiv 2605.26836](https://arxiv.org/html/2605.26836v1)
- [Press, 2026, from earlier project notes] A MakeUseOf article claims only ESP32-C5/C6 can detect stationary presence; this is contradicted by OpenCSI (S3 and C3 included) and wisent (S3). — [MakeUseOf](https://www.makeuseof.com/wi-fi-weird-new-smart-home-use-case-detecting-people/)

### Inferences
- Summary table of the evidence:

| Source | Nodes / links | Transmitter | Still-person result |
|---|---|---|---|
| OpenCSI (Jul 2026) | 8 / 56 directed | Node-to-node mesh | F1 about 0.99 empty vs static, short sessions, fresh baseline |
| Less is More (Mar 2026) | 9 / 72 directed, 1.4 Hz | Node-to-node TDMA | 38 % stationary detection; fusion of all links at chance |
| wisent (Jul 2026) | 5 / 20 directed, 50 Hz | ESP-NOW mesh | 0.75 m median stationary localisation, in-sample style |
| RuView #1416 (Jul 2026) | 3 / 3 | Home access point | AUC 0.58 to 0.61, chance-level |
| ESP32 breathing papers | 2 / 1 | Dedicated pair | Works with subject on or near the link |

- A project with 4 to 6 XIAO boards in a full node-to-node mesh gets 6 to 15 node pairs (12 to 30 directed links). That is between wisent (10 pairs, positive) and OpenCSI (28 pairs, positive), and well above the 3 access-point links that failed. Link count alone does not rescue it: "Less is More" had the most links and a poor still-person result, at a very low sampling rate and with naive fusion.
- A dedicated transmitter or node-to-node ESP-NOW links matters, for four separate reasons each supported above: (1) router beacons give no CSI at all; (2) an access point re-association produced a 28 dB RSSI step that looked like perfect detection; (3) packet rate and frame type are under the experimenter's control; (4) Espressif itself ranks the dedicated-transmitter mode highest. A home router as the only transmitter is the configuration with the negative evidence.
- The decisive design levers, in likely order of effect: person inside the first Fresnel zone of at least one link (about 0.35 m radius at the midpoint of a 4 m link at 2.4 GHz, by the formula in the "Less is More" paper), a fresh empty-room baseline per link, per-packet gain normalisation, link selection rather than concatenation, then link count. A thesis can test these as factors.
- The Seed's 8-dimensional vector is a tight budget for 10 or more links. One baseline-relative Z-score per selected link (as in OpenCSI) fits 8 links in 8 dimensions; raw amplitude statistics do not.
- For a motionless person the teacher (LD2410 still-energy) and the student (CSI baseline deviation) measure different physics: radar sees chest micro-motion in its cone, CSI sees a static change of the multipath pattern relative to an empty baseline. The student can therefore keep working when the person is outside the radar cone, and can fail when furniture is moved even though the radar is unaffected. That asymmetry is where drift detection earns its place.

### Gaps
- No controlled study varies link count on single-antenna ESP32 for motionless-person detection while holding everything else fixed. The comparison above is across different homes, firmware, rates and methods.
- OpenCSI sessions are 12 minutes; nothing published bounds how long its baseline stays valid in a lived-in home. Its "static" behaviour definition was not found.
- SA-WiSense's hardware arrangement (number of nodes, subject position) and the meaning of "detection rate" were taken from the abstract only.
- I found no published test of external antennas versus the XIAO's supplied antenna for presence.

---

## 6. Compute and memory on a Pi Zero 2 W: nearest-neighbour search, small-network inference, on-device training, continual updates

### Takeaway
The workload is far below the hardware's limit: tens of thousands of low-dimensional vectors and a small network are easy on a quad-core Cortex-A53 with 512 MB, and the binding constraint is memory shared with whatever else the Seed runs. Published numbers for the Zero 2 W specifically are scarce; one paper reports under 5 ms inference for a small LSTM model in TFLite and an out-of-memory failure on a large one.

### Cited Findings
- [PP, 2026] Raspberry Pi Zero 2 W (quad-core 64-bit Cortex-A53 at 1 GHz, 512 MB, about 15 USD in 2026) ran small mixture-density RNN models (for example 2 layers of 64 LSTM units) at under 5 ms per prediction; TFLite was faster than native Keras on all platforms; the 512-unit model ran out of memory on the Zero 2 W; boot to first output took 114 s (Pi 4: 78 s, Pi 5: 38 s). Models were trained on a laptop, not on the device. — [arXiv 2604.23583](https://arxiv.org/html/2604.23583)
- [PP, Nov 2024, SNIP] A comparison of graph-based approximate nearest-neighbour search on edge devices found FAISS not supported on the Raspberry Pi 3 and Pi Zero in its setup, built indexes on a server and copied them over, and used product quantisation to fit memory. The Zero 2 W was not tested. — [arXiv 2411.14006](https://arxiv.org/pdf/2411.14006)
- [PP, 2026, from earlier project notes] ESP32 three-link fingerprint localisation with a kNN baseline reports sub-10 ms inference on a Raspberry Pi 4 edge node. — [ResearchGate 400251069](https://www.researchgate.net/publication/400251069_Device-Free_Indoor_Localization_with_ESP32_Wi-Fi_CSI_Fingerprints_Grid-Based_Regression_Feature_Modeling_and_Multi-Link_Experiments)
- [IND, from earlier project notes] A 135M-parameter language model occupies about 300 to 350 MB on a Pi Zero 2 W under llama.cpp, most of the 512 MB. — [ravijo/pi-llm](https://github.com/ravijo/pi-llm)
- [PP, SNIP] TFLite without the XNNPACK delegate can be slow on ARM and quantised models can be slower than float without it (measured on Cortex-A72, not A53). — [arXiv 2207.08820](https://arxiv.org/pdf/2207.08820)
- [SNIP] The ONNX Runtime Raspberry Pi tutorial publishes no timing numbers. — [ONNX Runtime IoT tutorial](https://onnxruntime.ai/docs/tutorials/iot-edge/rasp-pi-cv.html)

### Inferences
- Arithmetic for the stated store: 20,000 vectors x 8 dimensions x 4 bytes = 640 kB, and an exact scan is 160,000 multiply-adds per query. Native code on a Cortex-A53 should do that in well under a millisecond, so the reported figure of about 85 ms per query must be dominated by something other than distance arithmetic (HTTP/JSON handling, storage format, witness-chain bookkeeping, or an unoptimised path). The thesis should measure where the 85 ms goes; a native ARM app with its own in-memory copy would remove most of it. This is reasoning from operation counts, not a measurement.
- Scaling by the same arithmetic: 100,000 x 64-dimensional float32 vectors is 25.6 MB and 6.4 million multiply-adds per exact query (order of 10 ms native, single core); 1,000,000 x 64 is 256 MB and does not fit comfortably beside the OS. Exact search is adequate up to roughly 10^5 vectors at up to about 64 dimensions; an approximate index (HNSW-type) is unnecessary at project scale and costs extra memory.
- Data volume check: one labelled vector per second is 86,400 per day. A 20,000-vector store holds under six hours at that rate, so the memory must be a curated exemplar set (per-class prototypes, reservoir or coreset sampling, time-stratified retention), not a log. Exemplar selection and forgetting policy are a real research question for this design and tie directly to drift.
- Small-network inference is not a constraint: under 5 ms for a 2 x 64 LSTM implies a small MLP or 1-D CNN over a few hundred inputs runs in about a millisecond or less.
- On-device training of a small MLP (thousands to tens of thousands of parameters) on tens of thousands of samples is cheap in principle on four A53 cores with plain numpy or a hand-written native loop. Full PyTorch is the risk, not the arithmetic: its import footprint is a large share of 512 MB, and the one sourced data point shows an out-of-memory failure for a larger model. Preferable options are training on a laptop with export to TFLite or ONNX, or an incremental learner that needs no framework (nearest-neighbour with exemplar replacement, nearest class mean, incremental logistic regression).
- Continual updates are practical for kNN, since an update is an insert plus an eviction. The cost is the trust question (the teacher can inject wrong labels continuously), not compute.
- Boot time near two minutes and SD-card wear from frequent writes are practical nuisances; batch writes and keep the working set in RAM.

### Gaps
- No benchmark found for hnswlib, usearch, FAISS, scikit-learn kNN, ONNX Runtime or PyTorch (inference or training) on a Pi Zero 2 W specifically. All sizing above beyond the single TFLite data point is arithmetic and must be measured.
- The 85 ms at 20,000 x 8-dimensional figure comes from the task brief; I found no public breakdown of it.
- Thermal throttling of a Zero 2 W under sustained four-core load in an enclosure was not researched.

---

## 7. Power: runtime of ESP32-S3 CSI nodes and radar modules on USB power banks

### Takeaway
A CSI node draws about half a watt and a node with an LD2410 about one watt, so a 10,000 mAh power bank lasts roughly one to two-and-a-half days; this is fine for recording sessions and impractical for multi-week deployment, where USB wall chargers are the answer. The specific hazard is power banks switching off under low load.

### Cited Findings
- [MFR, from earlier project notes, snippet] XIAO ESP32S3 Sense: about 110 mA with WiFi active, about 44 mA modem sleep, about 5 mA light sleep at 3.8 V (figures include the Sense expansion board). — [Elektor product page](https://elektor.nl/products/seeed-studio-xiao-esp32s3-sense)
- [MFR, SNIP] XIAO ESP32-S3 WiFi-enabled active consumption about 100 mA. — [Ameridroid XIAO ESP32-S3 page](https://ameridroid.com/products/xiao-esp32-s3)
- [Datasheet-derived, from earlier project notes, snippet] ESP32-S3 receive current about 88 mA for 802.11 b/g/n HT20; transmit peaks about 283 to 340 mA at 100 % duty. — [Deneyap Kart ESP32-S3 power page](https://deneyapkart.org/en/docs/guc-tuketimi-esp32-s3)
- [IND] LD2410: about 80 mA continuous at 5 V; "not battery-viable because of continuous draw". — [atomic14 LD2410](https://www.atomic14.com/esp32/sensors/hlk-ld2410/)
- [IND, 21 Sep 2026] LD2450: 5 V, "more than 200 mA" (unverified against the datasheet). — [StudioPieters LD2450 guide](https://www.studiopieters.nl/the-complete-guide-to-the-hlk-ld2450-24ghz-multi-target-tracking-radar-module/)
- [MFR] MR60BHA2 kit (radar + XIAO ESP32-C6): about 0.5 W standby, 0.8 W active. — [Seeed wiki, MR60BHA2 kit](https://wiki.seeedstudio.com/getting_started_with_mr60bha2_mmwave_kit/)
- [IND, SNIP] Many power banks shut down automatically when the load falls below a threshold, often around 50 to 200 mA; one forum user's bank cut out below 100 to 150 mA; keep-alive modules that pulse a 70 to 100 mA load are sold as a workaround. — [0110.be, powering low-current projects with power banks](https://0110.be/posts/Powering_low_current_electronics_projects_with_power_banks); [Electrokit keep-alive device](https://electrokit.com/en/powerbank-keep-alive-device); [EEVblog forum](https://eevblog.com/forum/projects/usb-battery-bank-auto-shutoff)
- [IND, July 2026] wisent's remote nodes need only power (USB chargers); CSI is relayed over ESP-NOW to one gateway on USB. — [wisent README](https://github.com/jussi-modernpath/wisent)

### Inferences
- Rough runtime, assuming a 10,000 mAh (37 Wh at 3.7 V) bank delivering about 80 % of that at 5 V, so about 30 Wh usable. These are estimates, not measurements:

| Load | Assumed draw at 5 V | Power | Estimated runtime |
|---|---|---|---|
| XIAO ESP32-S3 CSI receiver, continuous | about 100 mA | about 0.5 W | about 55 to 60 h |
| CSI node that also transmits at 50 to 100 packets/s | about 120 to 150 mA | 0.6 to 0.75 W | about 40 to 50 h |
| CSI node + LD2410 | about 180 to 230 mA | 0.9 to 1.15 W | about 26 to 33 h |
| CSI node + LD2450 (if 200 mA is right) | about 300 mA or more | 1.5 W or more | about 20 h or less |
| MR60BHA2 kit alone | 0.8 W active | 0.8 W | about 37 h |

- A CSI-only node at about 100 mA sits inside the range where power banks switch off. Test each bank for an hour before a long recording, prefer banks with an always-on or low-current mode, or simply use wall chargers.
- Power-supply noise is called out by Seeed as a radar error source, and CSI amplitude is known to depend on receiver gain state; a sagging bank near empty is a plausible hidden drift source. Log supply voltage or at least battery swap times so drift can be attributed.
- Multi-day and multi-week recordings (needed for the drift question) should be mains-powered. Batteries are for short placement experiments.
- CSI sensing cannot use deep sleep without giving up continuous labels, so the low-power modes quoted above do not apply during recording.

### Gaps
- No measured current for a XIAO ESP32-S3 running esp-csi or RuView firmware at a given packet rate was found; the table uses generic WiFi-active figures.
- LD2412, LD2420, LD2410S and LD2450 currents were not verified against Hi-Link datasheets.

---

## 8. Bill of materials (approximate 2026 prices) and risk register

### Takeaway
The whole rig costs roughly 120 to 220 USD excluding a Cognitum Seed, so hardware cost is not a risk. The project-level risks are that single-antenna CSI carries too little still-person signal in the student's geometry, that the cheap teacher is wrong in the same cases, and that time-of-day drift masquerades as learning; each can be exposed by a scripted test in the first month.

### Cited Findings (prices)
- XIAO ESP32-S3: about 6.74 to 7.49 USD at a distributor feed (late 2025); 10.95 USD at one US reseller; 16.99 USD on Amazon US (lowest recorded 13.90); a 3-pack at 26.99 USD from a third-party seller (27 Jun 2026). — [Elecena price feed](https://elecena.pl/product/27036715/rss); [Ameridroid](https://ameridroid.com/collections/all?page=48); [pricehistory.app](https://pricehistory.app/p/seeed-studio-xiao-esp32s3-2-4ghz-wi-Vstacsmb); [camelcamelcamel](https://camelcamelcamel.com/product/B0DJ6NQFKX)
- wisent's builder paid about 8 USD per ESP32-S3 board (2026). — [wisent README](https://github.com/jussi-modernpath/wisent)
- LD2410B/C: about 3 to 6 USD street. — [atomic14 LD2410](https://www.atomic14.com/esp32/sensors/hlk-ld2410/)
- LD2412: about 5 to 8 USD; LD2420: about 2 to 3 USD (snippets). — [atomic14 LD2412](https://www.atomic14.com/esp32/sensors/hlk-ld2412/); [atomic14 LD2420](https://www.atomic14.com/esp32/sensors/hlk-ld2420/)
- LD2450: about 5 USD according to RuView's ADR-063 (March 2026; unverified against a shop). — [RuView ADR-063](https://github.com/ruvnet/RuView/blob/main/docs/adr/ADR-063-mmwave-sensor-fusion.md)
- Seeed MR60BHA2 kit: 26.99 USD; MR60FDA2 kit: 26.90 USD (Seeed store, October 2026 fetch). — [Seeed store](https://www.seeedstudio.com/MR60BHA2-60GHz-mmWave-Sensor-Breathing-and-Heartbeat-Module-p-5945.html)
- Raspberry Pi Zero 2 W: about 15 USD (2026, per a paper); 3,520 JPY in Japan with a five-unit purchase limit and unstable supply noted in March 2026, and a retailer notice of 2026 price rises linked to memory costs. — [arXiv 2604.23583](https://arxiv.org/html/2604.23583); [Switch Science](https://www.switch-science.com/collections/%E5%85%A8%E5%95%86%E5%93%81)

### Inferences

**Suggested bill of materials** (estimates assembled from the prices above; items without a cited price are marked "est.")

| Item | Qty | Unit (USD) | Subtotal | Purpose |
|---|---|---|---|---|
| Seeed XIAO ESP32-S3 (with supplied external antenna) | 6 | 7.5 to 17 | 45 to 102 | CSI mesh nodes; one spare is wise |
| HLK-LD2410C (or LD2412 for larger rooms) | 2 | 3 to 8 | 6 to 16 | Still/moving presence + distance teacher |
| HLK-LD2450 | 1 | about 5 | 5 | Position and count teacher (while moving) |
| Seeed MR60BHA2 kit (optional) | 1 | 27 | 27 | Breathing reference in bed, within 1.5 m |
| Raspberry Pi Zero 2 W + SD card (if not using an existing Seed) | 1 | 15 + 8 est. | 23 | Edge memory stand-in for development |
| USB wall chargers and cables | 6 | 3 to 5 est. | 18 to 30 | Continuous power |
| 10,000 mAh power banks (optional) | 2 | 12 to 20 est. | 24 to 40 | Placement experiments |
| Door reed switch, jumper wires, mounts, tripods or tape | - | 10 to 20 est. | 10 to 20 | Empty-room confirmation, repeatable mounting |
| USB webcam (optional; many students own one) | 1 | 20 to 30 est. | 0 to 30 | Teacher audit with pose estimation |

  Approximate total: 120 to 220 USD without the optional items at the high end adding more; a Cognitum Seed itself is extra and its price was outside this research.

- Buying advice that follows from section 1: buy LD2410C or LD2412 as the primary teacher, add one LD2450 only for position and count experiments, and treat the MR60BHA2 as optional because its vital signs work only within 1.5 m of a person lying still. Buy radar modules from the official Hi-Link store and record firmware versions, since batches differ.

**Risk register** (my assessment; ordered by how likely each is to sink the project, with a first-month test for each)

| # | Risk | Evidence it is real | Early test (weeks 1 to 4) | Kill or pivot criterion |
|---|---|---|---|---|
| 1 | Single-antenna CSI has too little signal for a motionless person in this home and geometry | #1416: AUC 0.58 with 3 access-point links; Less is More: 38 % stationary detection | Week 1 to 2: scripted empty / seated-still / empty / lying-still blocks of 5 to 10 min, interleaved, with 4 to 6 nodes in ESP-NOW mesh. Compute per-link AUC with fresh baseline and gain normalisation | If no link exceeds AUC about 0.8 with the person seated on a link path, narrow the thesis to motion, zone and drift, and report the negative result |
| 2 | Time-of-day drift is mistaken for presence (or for learning) | #1416: 0.963 fell to 0.581 under control; #1440 same; best link changed about every 3 days in Less is More | From day 1: A-B-A-B interleaving within tens of minutes; evaluate only across blocks, never train and test within one block; repeat on 3 different days | Any result that does not survive the interleaved control is discarded |
| 3 | The teacher is wrong where it matters (still person dropped, ghosts, fan, through-wall) | No independent accuracy data exist; LD2450 weak on static beyond about 2 m; fan and thin-wall reports | Week 1: teacher audit against a script and a webcam pose model: 30 min empty with fan on and off, person still at 1, 2, 3, 4, 5 m and at 0, 30, 60 degrees off axis, person in the next room | If still-person recall is under about 90 % inside the planned zone, shrink the zone or change module (LD2412) or mounting before collecting any training data |
| 4 | Teacher and student do not cover the same space | Radar cone about 120 degrees and 5 to 6 m; links sense along paths and through walls | Week 2: walk a grid; map where the radar reports and where each link responds; mark the overlap | Train and evaluate only inside the overlap; state coverage honestly |
| 5 | Home router as transmitter gives unusable or unstable CSI | wisent: 0 of 3,442 beacons gave CSI; #1416 re-association artefact; esp-csi ranks dedicated transmitter highest | Week 1: bring up node-to-node ESP-NOW (or one dedicated transmitter) on a fixed channel; log frames/s and RSSI per link for 24 h | If the mesh cannot hold about 20 frames/s or more per link with stable RSSI, fix that before any sensing work |
| 6 | Firmware path is unreliable (RuView fusion is "Proposed", presence output reported useless, phantom radar detection) | ADR-063 status and packet-size inconsistency; issue #230 and #1416; v0.8.2 phantom-detect fix | Week 1: decide to log raw CSI and raw radar frames separately; verify with a packet capture that CSI is real and that radar frames parse | If RuView costs more than a week, fall back to esp-csi examples plus a small custom radar UART logger |
| 7 | AGC and per-packet scaling artefacts create false motion | wisent: 92.9 % empty-room false alarms until normalised; arXiv 2605.26836 | Week 2: record 1 h empty room; false-alarm rate before and after per-frame normalisation | Must reach a low, stable empty-room false-alarm rate before labelled training |
| 8 | Label timing and hold timers corrupt transitions | ESPHome default 5 s timeout and 1 s throttle | Week 2: enter and leave on a script 20 times; measure radar on and off latency against door switch | Set minimum hold time; exclude transition windows of measured length |
| 9 | Results do not last: baseline valid for minutes, not days | OpenCSI: multi-day stability not bounded; weekly recalibration advised in Less is More | Weeks 3 to 4: leave the rig running 7 to 10 days on mains; train on day 1, test on days 2 to 10 with and without radar-driven updates | This is the thesis experiment; if radar-driven refresh does not beat a frozen model, that is still a reportable finding |
| 10 | 8-dimensional vector and 20,000-vector budget are too small for the link count and duration | Section 6 arithmetic: under 6 h at one vector per second | Week 3: offline, compare 8-d (one Z-score per selected link) against richer features with kNN; test exemplar selection policies | If 8-d loses much accuracy, keep the full features in a native app and store only a compressed form on the Seed |
| 11 | Privacy and ethics approval for a camera reference in a home | General | Week 1: ask the supervisor; plan pose-only logging with frames discarded, or scripted protocol only | Without approval, rely on scripted protocol and door switch |
| 12 | Supply and compatibility surprises (module clones, baud differences, Pi supply) | atomic14 clone warning; LD2412 and LD2420 baud conflicts; Pi supply limits in 2026 | Order in week 0; test each radar with the vendor tool before integration | Keep one spare of each cheap part |

- The single most informative early experiment combines risks 1, 2 and 3: one evening of interleaved empty / still / moving blocks with a script as the reference, the radar logging raw, and 4 to 6 nodes in an ESP-NOW mesh with the person seated on a link path. It yields the teacher's confusion matrix, the per-link student AUC, and a first drift-controlled estimate, before any learning system is built.

### Gaps
- Prices are a mix of distributor feeds, a store page and review-site estimates from 2025 to October 2026; shipping, tax and regional availability were not researched. LD2450 price was not confirmed at a shop.
- The Cognitum Seed's own price and whether a native app may hold an in-memory vector set beside the built-in store were outside the sources retrieved here.
- The risk ranking is my judgement from the evidence above; no source ranks failure causes for this kind of project.
