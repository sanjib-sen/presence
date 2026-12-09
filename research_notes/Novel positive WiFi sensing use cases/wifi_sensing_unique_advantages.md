# Where device-free WiFi sensing genuinely beats low-cost competing sensors, and what ESP32-class CSI can reliably do (state of knowledge: 13 October 2026)

Reading notes for the report writer:

- Evidence grades used below: **[PR]** peer-reviewed paper; **[PP]** preprint or poster (not fully reviewed); **[V]** vendor or standards-body marketing; **[H]** hobby, forum, blog or tech press.
- Several facts came only from search-result summaries, not from the full text. These are marked "(snippet only)". Treat them as leads to verify, not as settled numbers.
- Roughly 25 tool calls were used. Several well-known papers in this field (Wi-Vi, WiFall, FallDeFi, Widar, WiTrack, FarSense, and the ESP32 CSI Toolkit) were **not** retrieved in this session, so they appear only in Gaps, uncited.
- The most important honest finding: I found **no peer-reviewed head-to-head in which WiFi CSI beats mmWave radar on accuracy for any task**. Every advantage of WiFi that is supported by evidence is a *deployment-geometry* advantage (where the sensor can sit, how much space one link covers, what hardware is reused), not an accuracy advantage.

## 1. Physical and deployment properties: through-wall, sensing a space with no device in it, coverage, infrastructure reuse

### Takeaway
Through-wall and multi-room sensing at 2.4 GHz is the one physical property that is demonstrated on the exact chip family the student owns (ESP32-S3, through 25 cm brick walls over an 18 m span), though only with directional antennas, a dedicated transmitter and no cross-day test. Most other claimed properties (steam, smoke, dust, paint-over immunity, metal and glass behaviour) had no direct experimental evidence in the sources I reached.

### Cited Findings
- [PP, Jan 2024] TU Wien (Strohmayer and Kampel) used ESP32-S3-DevKitC-1 boards, ESP-NOW link, 100 Hz packets, across five adjacent rooms of about 3.5 x 6.0 m separated by **25 cm brick walls** along an 18 m span, with activity zones at 1.8, 5.4, 9.4, 13.0 and 16.6 m from the receiver. Three classes: walking, walking plus arm-waving, no presence. — [arXiv 2401.01388](https://arxiv.org/html/2401.01388v1)
- [PP, Jan 2024] Same study, accuracy: NLOS 92.0 +/- 3.5 % with an external biquad antenna (10 to 12 dBi, about 70 degree beamwidth) and 86.8 +/- 4.7 % with the built-in PIFA plus a 123 x 123 mm copper plane reflector; LOS 89.4 +/- 2.3 % and 90.2 +/- 4.3 % respectively. Dataset is 1,806 spectrograms, one building, EfficientNetV2 trained from scratch. — [arXiv 2401.01388](https://arxiv.org/html/2401.01388v1)
- [PP, Jan 2024] Same study, caveats: the unmodified built-in PIFA antenna showed frequent packet loss at 18 m NLOS; no cross-day or cross-environment generalisation test was done and the authors list it as an open problem; "no presence" is one of three classes, so presence accuracy is not reported separately. — [arXiv 2401.01388](https://arxiv.org/html/2401.01388v1)
- [PR, 2023, snippet only] An earlier paper by the same group (ICVS 2023) used a biquad antenna and CNNs over an 18.5 m five-room setup with 392 LOS and 384 NLOS spectrograms in three classes, and states that the results demonstrate the feasibility of long-range through-wall presence detection and activity recognition. — [TU Wien repositum](https://repositum.tuwien.at/handle/20.500.12708/190653)
- [PR, 2023, snippet only] A study of the through-wall sensing mechanism found that a wall changes the distribution of Fresnel zones (a "squeeze effect") and that respiration detection stayed accurate while the subject was less than 200 cm from the line joining the transceivers. — [NWPU research portal](https://pure.nwpu.edu.cn/en/publications/understanding-the-mechanism-of-through-wall-wireless-sensing/)
- [PR, snippet only] WiBorder uses antenna diversity to amplify through-wall amplitude attenuation so that a wall becomes a sensing *boundary*; its intrusion detection reported a 99.4 % detection rate and 0.68 % false alarm rate in real-life scenarios. (Requires multiple receive antennas; hardware not confirmed; the HAL page blocked retrieval.) — [HAL hal-03363352](https://hal.archives-ouvertes.fr/hal-03363352)
- [V, undated] Origin Wireless (a WiFi sensing vendor, later bought by ADT) argues that radar is line-of-sight, so more devices are needed to cover an area than with WiFi sensing, and that for radar fall detection the person has to fall in front of the device. — [Origin Wireless](https://www.originwirelessai.com/wifi-sensing-vs-radar-coverage-cost-and-connectedness)
- [V, undated] Espressif states that all ESP32 series (ESP32, S2, C3, S3, C5, C6, C61) expose CSI, that CSI can sense "subtle actions in a static environment, such as breathing and chewing", and that an external IPEX antenna performs better than the PCB antenna. The README makes no through-wall claim of its own and gives no accuracy figures. — [espressif/esp-csi](https://github.com/espressif/esp-csi)
- [V, undated] Espressif lists three link topologies: (a) one ESP32 pings the router and reads CSI from the reply (depends on router location and protocol support); (b) ESP32s receive each other's pings (less dependent on router placement); (c) a dedicated broadcasting sender, described as the most accurate and reliable but adding cost. — [espressif/esp-csi](https://github.com/espressif/esp-csi)
- [H, 2026] Maker reports say the 24 GHz HLK-LD2410 also "senses through thin walls" out to roughly 6 m, and that movement behind thin walls or doors is a listed false-trigger source. — [atomic14 LD2410 notes](https://www.atomic14.com/esp32/sensors/hlk-ld2410/); [esp32.co.uk LD2410 tuning guide](https://esp32.co.uk/ld2410-tuning-false-presence-esphome-sensitivity-guide/)
- [H, Aug 2026] A Hackaday commenter on an ESP32-S3 presence project raised the mirror-image problem for WiFi: someone on the other side of a wall could trigger lights in the wrong room. — [Hackaday, 15 Aug 2026](https://hackaday.com/2026/08/15/scanning-for-lifesigns-with-esp32-and-raspberry-pi-now-open-source/)

### Inferences
- "Through-wall" is not unique to WiFi against 24 GHz radar for thin partitions; hobby evidence says an LD2410 leaks through thin walls and doors. The defensible WiFi claim is narrower: **2.4 GHz crosses several structural (25 cm brick) walls over about 18 m**, which is the only regime in these sources where radar has no reported equivalent. Whether 24/60 GHz radar fails through brick was not sourced here; it is physically expected but is my inference.
- Through-wall penetration cuts both ways: the same property that lets the sensor sit outside a room destroys room-level specificity. Any use case built on it must either want "anything moving in this wing" or use a link geometry that confines the sensitive volume.
- The student's setup (router as transmitter, built-in or small antenna) is Espressif's topology (a), the one Espressif itself describes as most dependent on router placement and protocol. The TU Wien result used a dedicated ESP-NOW transmitter and directional antennas, so it does not transfer directly.
- "No device inside the sensed space" is the genuinely distinctive property: a link whose two ends are both outside a room (either side of it, or one in a ceiling void and one in a corridor) senses the room's interior. A radar must have a view into the room, and a PIR needs an optical window. No source here tested the sealed-enclosure or above-ceiling case explicitly.

### Gaps
- **Steam, smoke, dust, darkness:** no source found that tests CSI sensing in steam, smoke or dust. Darkness is trivially irrelevant to RF but that also applies equally to radar, so it is not a WiFi advantage over radar (only over cameras).
- **Covered, painted over, blinded:** no source found testing sensors behind paint, plaster or tamper covers for either WiFi or radar.
- **Metal, water, glass:** no measurements found. Expected behaviour (metal blocks and reflects, water absorbs, low-E coated glass attenuates) is textbook RF and is uncited here.
- **Whole-home coverage per node:** only vendor claims found; no independent measurement of area covered per link.
- Wi-Vi (MIT, 2013) and the "WiFiLeaks" paper named in the brief were not retrieved; I cannot confirm their ranges or wall types.
- The 2023 ICVS paper's exact accuracy and the WiBorder venue, hardware and wall types were not confirmed from full text.

## 2. Comparative studies: WiFi CSI versus mmWave radar, PIR, thermal, CO2; radar's weaknesses

### Takeaway
The only same-scenario peer-reviewed comparison found has radar beating WiFi CSI by a wide margin (97.78 % versus 65.09 % on seven activities; fall recall 1.00 versus 0.52). Radar's documented weaknesses are about deployment (roughly 120 degree field of view, one room per device, false presence from fans, curtains and HVAC, careful tuning, constant power), not about sensitivity.

### Cited Findings
- [PR, 2024] "Comparison Between Wi-Fi-CSI and Radar-based HAR" (Dahal, Biswas, S. Gurbuz, A. Gurbuz; IEEE Radar Conference 2024, DOI 10.1109/RADARCONF2458775.2024.10548515): 77 GHz FMCW radar (INRAS Radarbook2, 76 to 80 GHz, one TX-RX pair used) versus Raspberry Pi 3B+ with Nexmon CSI at 5 GHz, 80 MHz, 256 subcarriers. Seven activities (fall, lie down, pick up, run, sit down, stand up, walk), 700 samples, 5 subjects, subject 2 m in front of the radar, 80/20 split within subjects. Test accuracy: **radar 97.78 %, WiFi 65.09 %**. — [NSF PAR copy](https://par.nsf.gov/servlets/purl/10574359)
- [PR, 2024] Same paper, confusion matrices: WiFi classified a fall correctly 52 % of the time and confused 37 % of falls with lying down; radar classified falls correctly 100 %. WiFi did best on walk (0.91) and run (0.84). WiFi phase was discarded as too noisy from synchronisation issues, so only amplitude was used. The authors note a controlled laboratory setting. — [NSF PAR copy](https://par.nsf.gov/servlets/purl/10574359)
- [PR, 2020] A UCL and Bristol study comparing WiFi CSI with passive WiFi radar (PWR, not mmWave) found CSI performs better in line-of-sight configurations and PWR better in bistatic configurations. — [UCL Discovery](https://discovery-pp.ucl.ac.uk/10110406/1/Li%282020%29_A%20Taxonomy%20of%20WiFi%20Sensing%20CSI%20vs%20Passive%20WiFi.pdf)
- [PP, 2025, snippet only] A review of in-cabin presence detection states WiFi is more cost-effective than mmWave radar, but that some WiFi presence systems need a 20-second window to detect a sleeping child, which misses Euro NCAP's 10-second requirement. — [arXiv 2504.00678](https://ar5iv.arxiv.org/html/2504.00678)
- [PR, snippet only] A Virginia Tech study of Doppler radar and infrared thermal array occupancy sensors reported about 84.3 % and 86 % accuracy with thresholds and 98.9 % (radar) and 99.96 % (thermal array) with deep networks, and describes both as low-cost and privacy-preserving. — [NSF PAR 10039574](https://par.nsf.gov/servlets/purl/10039574)
- [PR, snippet only] A Nottingham qualitative review of domestic occupancy measurement found CO2 and PIR "very limited", with windows and occupants' metabolic rates strongly affecting reliability, and saw more potential in signal-based device-free localisation while calling for more research. — [Nottingham repository](https://nottingham-repository.worktribe.com/output/1096769/three-unobtrusive-domestic-occupancy-measurement-technologies-under-qualitative-review)
- [PR, 2017, snippet only] A Sustainable Buildings study found WiFi *connection counts* (device counting, not CSI sensing) predicted occupancy more accurately than CO2 concentration. — [DOAJ record](https://doaj.org/article/38f406af3e294b0db450e2f573dc3f3e)
- [PR, snippet only] CO2-based occupancy estimation has a time delay that prevents real-time counts. — [ISARC 2019 paper 218](https://www.iaarc.org/publications/fulltext/ISARC_2019_Paper_218.pdf)
- [V] PIR weakness: a person sitting still at a desk for an extended period can produce a false "vacant" signal. — [PointGrab comparison](https://pointgrab.com/?p=1238)
- [H, 2026] LD2410 weakness: fans, curtains and HVAC cause false positives out of the box and need per-gate sensitivity tuning; the sensor classifies radar energy per distance gate as moving or still and does not identify people, so anything above threshold counts as presence. — [atomic14](https://www.atomic14.com/esp32/sensors/hlk-ld2410/); [esp32.co.uk](https://esp32.co.uk/ld2410-tuning-false-presence-esphome-sensitivity-guide/)
- [H] Home Assistant forum users reported wind through an open window or a robot vacuum triggering LD2410 presence, and proposed pairing it with PIR to confirm events. — [Home Assistant community thread](https://community.home-assistant.io/t/ld2410-esphome-tips/477058?page=15)
- [V/H] Aqara FP2 (mmWave): advertised 120 degree field of view, up to about 8 m range over a 6 m wide area; separates up to five people with positions. — [MacStories](https://club.macstories.net/posts/presence-based-automations-with-the-aqara-fp2); [iphone-ticker](https://www.iphone-ticker.de/aqara-anwesenheitssensor-fp2-neue-firmware-verspricht-weitere-verbesserungen-216571/)
- [H] Aqara FP2 reviews: placement matters a lot (moving it slightly can require remapping), it needs constant power, and it needs interference zones to avoid ghost detections; once tuned it "works like magic" and replaces multiple PIRs. — [smarthomecompared FP2 review](https://smarthomecompared.com/presence-sensors/aqara-presence-sensor-fp2)
- [H, anecdote] A forum user who studied CSI fall detection said they abandoned CSI because of noise and switched to FMCW radar, which worked well. — [Lemmy thread](https://lemmy.manganiello.tech/post/422164/479105)

### Inferences
- For **still-person presence, fall detection, fine activity classes, vital signs and per-person position inside one room**, radar wins and the student should eliminate those use cases. The fall result is decisive: WiFi's 52 % fall recall came from better hardware than an ESP32 (5 GHz, 80 MHz, 256 subcarriers versus ESP32 at 2.4 GHz, 20 or 40 MHz).
- The comparison was run in radar's best case: one room, subject 2 m away, in the field of view, line of sight. It says nothing about occluded, multi-room or behind-wall cases, which is exactly where WiFi's claimed advantage lies. **No study found tests that regime head-to-head**, so the advantage is plausible but unproven.
- Radar's weaknesses that a WiFi use case can exploit: (1) limited field of view and one room per unit; (2) needs mains power and a mounting position with a view; (3) false presence from fans and curtains (WiFi shares this weakness, see section 3); (4) per-room tuning effort. Cost at scale is weak as an argument when modules cost 3 to 6 USD.
- Device-count-based WiFi occupancy (counting associated phones) is a different technique from CSI sensing and should not be cited as evidence for CSI.

### Gaps
- No head-to-head of WiFi CSI versus LD2410-class 24 GHz modules, versus PIR, or versus thermal arrays was found for presence, counting or zone detection.
- No measured data on furniture occlusion for mmWave presence sensors was found.
- Regulatory limits on 60 GHz and 24 GHz radar (regional band rules) and privacy-perception studies comparing radar with WiFi were not researched; no sources.
- No independent cost-at-scale analysis found; only vendor statements.

## 3. What is robust on ESP32-class single-antenna CSI

### Takeaway
Robustly supported on ESP32: coarse motion detection (the student has already reproduced it) and, in one preprint, three-class through-wall motion classification with directional antennas. Everything finer is either shown on better hardware (Intel 5300, three antennas, 1000 Hz), not tested across days, or shown to collapse over time: one peer-reviewed ESP32-S2 study lost 52 % relative accuracy only 10 minutes after training.

### Cited Findings
- [PR, 2023] "Temporal Stability on Human Activity Recognition based on Wi-Fi CSI" (Matey-Sanz, Torres-Sospedra, Moreira; IPIN 2023, DOI 10.1109/IPIN57070.2023.10332214): ESP32-S2 CSI, CNN, localised activity recognition; a model evaluated on data collected **10 minutes** after its training data showed a **52 % relative loss in accuracy**. Full text is access-restricted; only abstract-level figures confirmed. — [UJI repository](https://repositori.uji.es/xmlui/handle/10234/207262)
- [PP, 2023 poster] WiCross (UbiComp/ISWC 2023 poster track, arXiv 2503.20331): detects whether a person crosses the line between transmitter and receiver placed on opposite sides of a doorway, and distinguishes a true crossing from approach-and-turn-back using phase statistics. 816 trials (409 crossing; 407 non-crossing, of which 209 approach-and-return and 198 walking near the door): accuracy 0.957, false alarm rate 4.9 %; 0.94 to 0.96 across four volunteers. No model training or per-user calibration claimed. — [ar5iv 2503.20331](https://ar5iv.labs.arxiv.org/html/2503.20331)
- [PP, 2023 poster] WiCross hardware is **not ESP32**: two mini-PCs with Intel 5300 cards, one TX antenna and **three RX antennas**, 5.24 GHz, 40 MHz, **1000 Hz** CSI, devices at 1.1 m height, MATLAB processing. It does not output in/out direction, reports no multi-day test and no through-wall test; accuracy drops with longer line-of-sight distance. — [ar5iv 2503.20331](https://ar5iv.labs.arxiv.org/html/2503.20331)
- [PR, May 2026] WiCrossing (Niu, Su, Zhang; IEEE Internet of Things Journal 13(9), pp. 19712 to 19733, DOI 10.1109/JIOT.2026.3665708): detects crossing of the **first Fresnel zone** in three stages (enter FFZ, cross LOS, exit FFZ), works at **low sampling rates such as 50 Hz**, and uses CSI frequency diversity to tell entering from exiting. The authors note prior methods need about 1000 Hz, which can severely impact WiFi communication. The abstract gives no numeric accuracy and names no hardware model. — [IP Paris research portal](https://researchportal.ip-paris.fr/en/publications/wicrossing-the-first-fresnel-zone-crossing-detection-using-commod/)
- [PP, 2024] Through-wall three-class recognition on ESP32-S3 at 100 Hz: 86.8 to 92.0 % NLOS (details in section 1); no cross-day test. — [arXiv 2401.01388](https://arxiv.org/html/2401.01388v1)
- [Dataset, snippet only] WiCount: ESP32-S3, one transmitter and multiple receivers, indoor meeting room, 0 to 3 people; the description mentions no separate recording days. — [Hugging Face WiCount](https://huggingface.co/datasets/RS2002/WiCount/blob/refs%2Fpr%2F2/README.md)
- [H, snippet only] A research note in the RuView project on RSSI-based person counting describes its own evidence as a single room, single operator, single 30-minute recording, and calls for K-fold and multi-room replication. — [RuView release notes](https://newreleases.io/project/github/ruvnet/RuView/release/v1041)
- [PR, snippet only] An academic study used a single ESP32 transmitter-receiver pair and CSI amplitude to estimate the respiration rate of a stationary subject by selecting the most variable subcarriers. — [J. Computational Design and Engineering 9(3):992](https://academic.oup.com/jcde/article/9/3/992/6590610)
- [H, 2026] A hobbyist using a single ESP32 pair reported a narrow detection "line" rather than a room-wide field: standing two metres behind the receiver or sitting on the floor went undetected. — [Electronics For You](https://www.electronicsforu.com/news/open-source-wifi-project-detects-breathing-through-walls)
- [H, Aug 2026] Hackaday on "wifisense-pi" (ESP32-S3 sampling about 100 times per second, Raspberry Pi 4 processing, passive on existing 2.4 GHz traffic): claims detection of a motionless person via breathing and through walls, but no accuracy figures and no test of the through-wall claim; it cannot give position, cannot reliably separate multiple people, and cannot tell a human from a large animal. Commenters questioned whether the project is real. — [Hackaday, 15 Aug 2026](https://hackaday.com/2026/08/15/scanning-for-lifesigns-with-esp32-and-raspberry-pi-now-open-source/)
- [H, 2026] ESPectre: open-source ESP32 CSI motion detection for Home Assistant via ESPHome, statistics-based with no machine learning, S3 and C6 recommended, appears as a binary motion sensor, does not distinguish people from pets; about 7.2k GitHub stars, last push 4 May 2026 (third-party listing). — [gittrend listing](https://gittrend.io/repo/francescopace/espectre); [Seeed wiki, XIAO ESP32 with ESPectre](https://wiki.seeedstudio.com/xiao-esp32--series-espresense/)
- [H, 2026] A RuView guide says a single ESP32 node is not suited to high-precision indoor 3D localisation and is not a finished system that sees through walls out of the box. — [knightli.com RuView guide](https://knightli.com/en/2026/05/17/ruview-wifi-sensing-platform/)
- [V] Espressif's esp-radar demo offers "motion and human presence detection" with on-site training and tuning, and recommends testing in an unoccupied environment because other people's activity affects results. — [espressif/esp-csi](https://github.com/espressif/esp-csi)

### Inferences
Capability ladder for the student's hardware, combining the above with the student's own measurements (walking at about 2x empty-room level, still person not detected, unstable baseline):

| Capability | Evidence on ESP32-class | Held across days? | Verdict |
|---|---|---|---|
| Coarse motion (someone walking) | Student's own data; ESPectre; Espressif demo | Not formally tested; threshold methods need rebaselining | Works; not novel; PIR does it for less |
| Through-wall motion, 3 classes | One preprint, directional antenna, dedicated TX | Not tested | Promising; the best-supported differentiator |
| Line or doorway crossing (yes/no) | Shown on Intel 5300 at 1000 Hz with 3 antennas; not on ESP32 | Not tested | Plausible; unproven on ESP32; a real gap |
| Crossing direction (in/out) | WiCrossing 2026 at 50 Hz via frequency diversity; hardware unknown | Unknown | Most ESP32-compatible design in principle; unverified |
| Counting 0/1/2/3 | Dataset exists (WiCount); no cross-day result found | Not shown | Unproven; treat as high-risk |
| Activity classes | 52 % relative accuracy loss after 10 minutes on ESP32-S2 | **No** | Eliminate unless drift is the research topic |
| Still person / breathing | One paper with subject on or near the link; hobby claims | Unknown | Radar wins outright |
| Position within a room | Hobby sources say not feasible with one node | n/a | Eliminate |

- WiCross relies on phase statistics from a three-antenna Intel 5300. A single-antenna ESP32 has no antenna pair to cancel random phase offsets, so a direct port is unlikely to work; WiCrossing's amplitude-and-frequency-diversity approach at 50 Hz looks far more portable. This is my inference; neither paper tests an ESP32.
- The 10-minute degradation result matches the student's "unstable baseline" observation. Trained classifiers are the fragile part; training-free physical-model methods (Fresnel-zone crossing) are the designs explicitly built to avoid calibration.
- A reproducible, multi-day, ESP32 evaluation of line-crossing with direction appears to be an open contribution, since the two crossing papers found do not report one.

### Gaps
- No ESP32 implementation of WiCross or WiCrossing found; WiCrossing's hardware, link distance and accuracy numbers were not confirmed (abstract only).
- No cross-day ESP32 people-counting result found. An unsourced blog figure of "80 to 95 % for up to 5 to 10 people" was seen and deliberately excluded.
- Zone-level or room-level localisation and near-link hand gestures on ESP32: no sources retrieved.
- The IPIN 2023 full text (other time gaps, mitigation) is paywalled.
- The ESP32 CSI Toolkit paper (Hernandez and Bulut) and ESP32 fall or gesture papers were not retrieved.

## 4. Link-centric sensing: applications that exploit "the volume between two devices"

### Takeaway
The link-centric property is real and well-modelled: sensitivity concentrates in the first Fresnel zone around the transmitter-receiver line, which makes a link a virtual tripwire whose position is set by where the two endpoints are, including across a wall. Peer-reviewed demonstrations exist for doorway crossing, intrusion boundaries and respiration within about 2 m of a through-wall link, but none on ESP32.

### Cited Findings
- [PP, 2023] WiCross places transceivers on opposite sides of a doorway so the line of sight equals the doorway; the application is crossing detection that rejects turn-backs, which earlier signal-strength approaches misclassified as crossings. — [ar5iv 2503.20331](https://ar5iv.labs.arxiv.org/html/2503.20331)
- [PR, 2026] WiCrossing names intrusion detection and visitor counting as applications of first-Fresnel-zone crossing detection, and determines entering versus exiting the zone. — [IP Paris research portal](https://researchportal.ip-paris.fr/en/publications/wicrossing-the-first-fresnel-zone-crossing-detection-using-commod/)
- [PR, snippet only] WiBorder turns a wall into a precise sensing boundary using through-wall attenuation, with a 99.4 % detection rate and 0.68 % false alarm rate for intrusion detection. — [HAL hal-03363352](https://hal.archives-ouvertes.fr/hal-03363352)
- [PR, 2023, snippet only] Through a wall, respiration sensing stayed accurate with the subject under 200 cm from the transceiver connection line. — [NWPU research portal](https://pure.nwpu.edu.cn/en/publications/understanding-the-mechanism-of-through-wall-wireless-sensing/)
- [Patent] US 11475748 describes an RF tripwire with nodes spaced so a Fresnel zone lies between them, triggering when received signal strength leaves a quiescent range (signal strength, not CSI). — [Google Patents US11475748](https://patents.google.com/patent/US11475748)
- [H, 2026] Field observation consistent with this: a single ESP32 pair forms a "line" of detection, not a "field". — [Electronics For You](https://www.electronicsforu.com/news/open-source-wifi-project-detects-breathing-through-walls)

### Inferences
- Link-centric sensing converts the student's main weakness (a single link does not cover a room) into the design principle: place the endpoints so the link passes through exactly the thing of interest.
- What a link can do that a radar module cannot do as easily: (1) define a boundary with **no hardware at the boundary** (endpoints can be metres away, in adjacent rooms, or behind walls); (2) span a doorway or corridor from concealed positions; (3) be re-aimed by moving one cheap node; (4) with N nodes, give N(N-1)/2 links (15 links from six boards), a mesh of tripwires for one hardware purchase. Point 4 is arithmetic, not a cited result.
- A bed or chair "zone" defined by a link passing through it is supported only indirectly (respiration within 2 m of a through-wall link). With the student's finding that a motionless person is not detected, bed-occupancy-by-stillness is not viable; **bed exit or entry as a crossing event** is the version compatible with their data.
- Honest counterpoint: a doorway break-beam (IR or time-of-flight) sensor does doorway crossing and direction for very little money when it can be mounted in the doorway. The link-based approach only wins where nothing may be mounted at the boundary or the boundary is not a physical opening.

### Gaps
- No source found for chair or bed zones defined by an ESP32 link, nor for corridor monitors on ESP32.
- No measured first-Fresnel-zone width or detection range for a 2.4 GHz ESP32 link in a real room was retrieved (it is computable from geometry, but that is not a citation).
- No evidence on how a virtual tripwire behaves with two people, pets or a door swinging.

## 5. Sensing with devices people already own (router, phone, laptop, smart speaker)

### Takeaway
Infrastructure reuse is commercially real at scale as of 2026: Comcast runs motion sensing on its existing gateways, and IEEE 802.11bf is reported finalised in 2025. The academic route to unmodified devices is beamforming feedback information (BFI), which is sent unencrypted and can be captured passively. I found no evidence that a phone or smart speaker has been shown as a deliberate sensing endpoint with an ESP32.

### Cited Findings
- [H/V, 2025 to 2026] Comcast's "WiFi Motion" detects movement from signal changes between existing Xfinity gateways (XB7 and newer) and connected devices; Comcast says it turns tens of millions of routers into camera-free motion sensors, spent three years refining the algorithms, and that it cannot identify who is in a room. — [TechSpot](https://www.techspot.com/news/113538-comcast-adds-home-motion-sensing-millions-xfinity-routers.html); [The Next Web](https://thenextweb.com/news/comcast-xfinity-shield-wifi-motion-privacy)
- [H] Critics note Comcast stores motion event data in the cloud, making it available to law enforcement under court order. — [TidBITS Talk](https://talk.tidbits.com/t/comcast-turns-wi-fi-gateways-into-motion-detectors/34114)
- [H] Other deployments per a Kaspersky summary: Origin Wireless sold Hex Home plug-in pods and was acquired by ADT; Linksys discontinued its sensing feature in 2024; Deutsche Telekom announced a similar feature; 802.11bf was finalised in 2025 with chipmakers including Qualcomm and MediaTek reportedly building it into newer chips. — [Kaspersky blog](https://kaspersky.com/blog/wifi-sensing-motion-detection-howto/53851)
- [PP, 2026] Raw CSI normally needs modified drivers or firmware, whereas BFI enables standards-compliant sensing on unmodified devices; BFI is a compressed form of CSI (the V matrix from SVD) standardised in 802.11ac/ax/be and returned in unencrypted management frames, so a nearby passive observer can capture it. — [arXiv 2601.12980](https://arxiv.org/pdf/2601.12980); [arXiv 2605.04570](https://arxiv.org/pdf/2605.04570)
- [PP, 2024] BFI and CSI were found to have comparable sensing capability; feature selection halves the features with only slightly higher positioning error. — [arXiv 2406.05671](https://arxiv.org/html/2406.05671v1)
- [PR, 2024 review] BFI has been validated as extractable from heterogeneous chipsets (for example Qualcomm, Broadcom) without modification. — [PMC11597943](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11597943/)
- [V] Espressif's simplest topology has a single ESP32 pinging the home router and reading CSI from the reply, so the router is the unmodified transmitter. — [espressif/esp-csi](https://github.com/espressif/esp-csi)
- [H, Aug 2026] wifisense-pi watches existing 2.4 GHz WiFi traffic passively rather than emitting its own signal. — [Hackaday](https://hackaday.com/2026/08/15/scanning-for-lifesigns-with-esp32-and-raspberry-pi-now-open-source/)

### Inferences
- "Reuses existing infrastructure" is a true and commercially validated advantage, but it belongs to ISPs with firmware control of the gateway. For the student it reduces to: the router is a free transmitter, and each additional sensing link costs one board. That is a modest saving against a 3 to 6 USD radar.
- The stronger angle for a student is that **any WiFi device that transmits regularly is an illuminator**. An ESP32 in promiscuous mode can in principle take CSI from frames sent by a smart speaker, TV or plug, giving a link whose far end is an appliance already in the room. No source confirmed this specific setup, so it is a hypothesis to test, not a result.
- BFI capture needs a multi-antenna beamforming exchange (802.11ac or later, typically 5 GHz), which a single-antenna 2.4 GHz ESP32-S3 is poorly placed to exploit. This is my inference from the cited descriptions.
- Commercial deployments confirm that the mass-market capability is **coarse motion**, not still presence or identity, consistent with the student's findings.

### Gaps
- No source found showing a phone, laptop or smart speaker used as the transmitter for ESP32 CSI sensing, nor the frame rates such devices provide when idle.
- Cognitive Systems (WiFi Motion technology supplier) and 802.11bf technical details were not confirmed from primary sources; the 802.11bf date rests on a security-vendor blog.
- No independent accuracy evaluation of Comcast WiFi Motion found.

## 6. Enclosed and hostile environments where radar or cameras struggle

### Takeaway
Evidence exists for two enclosed settings only: vehicle cabins (child presence detection, strong results on commercial WiFi chipsets) and bathrooms (peer-reviewed danger-pose and fall work motivated by camera privacy). For psychiatric anti-ligature rooms, prison cells, cold rooms, clean rooms, MRI or shielded rooms, containers, lifts, tents and industrial enclosures I found no device-free WiFi sensing evidence at all.

### Cited Findings
- [PP, 2025] RapidPD: in-vehicle presence detection on commercial WiFi chipsets, 99.05 % accuracy and 99.32 % true positive rate within a 1-second window at a 20 Hz sampling rate, tested in real vehicles with data from 10 living organisms. — [arXiv 2504.00678](https://ar5iv.arxiv.org/html/2504.00678)
- [V] Wi-Fi Alliance describes a child presence detection demo by Murata, NXP and Origin Wireless that processes CSI from existing WiFi transmissions and detected a wrapped doll's simulated breathing on the back seat and on the floor. Vendor demonstration, not independent testing. — [Wi-Fi Alliance](https://www.wi-fi.org/node/38885)
- [PR, 2019] A Sensors paper detects danger poses in bathrooms with commodity WiFi, motivated by camera privacy and by the bathroom's higher accident probability (slippery floor, temperature change); it uses anomaly detection so that no data from dangerous conditions is needed for training. — [PMC6412933](https://pmc.ncbi.nlm.nih.gov/articles/PMC6412933)
- [PR, 2022] An International Journal of Sensor Networks paper on CSI fall detection states that WiFi works even in private areas such as a bathroom. — [Inderscience](https://inderscience.com/offer.php?id=127111)
- [PR, 2021 to 2022, reference list only] The radar-comparison authors cite their own work on real-time location fingerprinting for mobile devices in an indoor **prison** setting (SPIE 11756, 2021). That is device-based fingerprinting, not device-free sensing. — [NSF PAR copy](https://par.nsf.gov/servlets/purl/10574359)

### Inferences
- The vehicle result is in a small metal cabin, where a sealed reflective enclosure makes the channel highly sensitive to any internal motion. That is a physical hint that **small sealed metal-walled spaces** (lifts, containers, cold rooms, cabinets) are favourable to WiFi sensing when both endpoints are inside. Vehicles are excluded by the brief, and no source tested these other enclosures, so this is extrapolation.
- A metal enclosure blocks a link whose endpoints are outside it. So the "no device inside the space" advantage and the "metal enclosure" advantage are mutually exclusive: for a cold room or container at least one node must be inside, or the link must pass through a door seal or window.
- Bathrooms are the best-evidenced indoor niche, but the argument there is privacy versus cameras. A radar module also works in the dark with no optics and is sold for bathroom fall detection, so WiFi's distinct bathroom advantage reduces to "nothing electrical inside the wet zone; sensor outside the room". That specific claim is untested in the sources found.
- Anti-ligature rooms and cells have a real requirement (no protruding fittings, tamper resistance) that maps naturally onto behind-wall sensing, but in a life-safety setting the missing still-person detection is disqualifying on its own. A motion or crossing sensor would be at best an adjunct.

### Gaps
- No sources found for steam or humidity effects on CSI in bathrooms.
- No sources found for WiFi sensing in psychiatric anti-ligature rooms, prison cells (device-free), cold rooms or freezers, clean rooms, MRI or shielded rooms, shipping containers, lifts, tents or industrial enclosures. This absence is itself a signal: either unexplored or unpublished.
- No sources found on radar or PIR failure modes in those environments (condensation on radomes, PIR at ambient near body temperature, thermal arrays in steam), so the "where radar struggles" half of the question is unanswered.

## 7. Power and cost: running ESP32 CSI nodes on a power bank

### Takeaway
An always-listening ESP32-S3 CSI node draws on the order of 100 mA, so a common USB power bank gives days, not weeks; no source measured power for CSI firmware specifically, and duty-cycling conflicts with the continuous sampling that motion and crossing detection need.

### Cited Findings
- [Datasheet-derived, snippet only] ESP32-S3 receive current is about 88 mA for 802.11b/g/n HT20; transmit peaks about 283 to 340 mA at 100 % duty; light sleep about 380 microamps (snippet figure); deep sleep with RTC timer about 7 to 8 microamps. — [Deneyap Kart ESP32-S3 power page](https://deneyapkart.org/en/docs/guc-tuketimi-esp32-s3)
- [Board-level, snippet only] Seeed XIAO ESP32S3 Sense: about 110 mA with WiFi active, about 44 mA modem sleep, about 5 mA light sleep, about 3 mA deep sleep at 3.8 V (figures include the Sense expansion board). — [Elektor product page](https://elektor.nl/products/seeed-studio-xiao-esp32s3-sense)
- [PR, 2026] Low-rate operation is an active research goal: WiCrossing targets 50 Hz because 1000 Hz sampling can severely impact WiFi communication. — [IP Paris research portal](https://researchportal.ip-paris.fr/en/publications/wicrossing-the-first-fresnel-zone-crossing-detection-using-commod/)
- [PP, 2025] In-vehicle presence detection was achieved at a 20 Hz sampling rate with a 1-second window. — [arXiv 2504.00678](https://ar5iv.arxiv.org/html/2504.00678)
- [H] Aqara FP2 (mmWave) needs constant power. — [smarthomecompared FP2 review](https://smarthomecompared.com/presence-sensors/aqara-presence-sensor-fp2)

### Inferences
- Rough runtime (my arithmetic, not a measurement): a 10,000 mAh power bank holds about 37 Wh at 3.7 V; a node drawing about 110 mA at 5 V uses about 0.55 W; allowing roughly 15 to 20 % conversion loss gives on the order of 55 hours, a little over two days. A 20,000 mAh bank gives roughly four to five days. Adequate for a student field trial, not for a product.
- Many power banks switch off when the load is very low; this is commonly reported but uncited here, and it is another reason deep-sleep duty-cycling on a power bank can backfire. Verify on the actual bank.
- Duty-cycling options, in decreasing power: continuous receive (about 100 mA); modem sleep between packets (about 44 mA board-level, only if packet timing is predictable); burst sampling, for example 1 second at 20 to 50 Hz every N seconds (suits slow presence questions, misses brief crossings); wake on a cheap trigger such as PIR then sample CSI (cheapest, but concedes that PIR is the primary sensor).
- Power is **not** a WiFi advantage. A PIR sensor runs for years on a coin cell and wins any battery-powered motion task. Radar and WiFi are both mains or USB class. The only power-related WiFi argument is that reused devices (router, plugged-in appliances) are already powered.

### Gaps
- No bench measurement of ESP32-S3 current while capturing CSI at a stated packet rate was found.
- No published duty-cycled CSI sensing design for ESP32 was found.
- LD2410 or LD2450 current draw was not retrieved, so no cited radar versus WiFi power comparison is possible.

## 8. Summary: decision table and conditions under which WiFi sensing is the uniquely right choice

### Takeaway
On evidence available in October 2026, radar or PIR wins every "what is happening inside this one room" task, and WiFi sensing is justified only when the sensor cannot be in or have a view of the space, when a boundary must be defined without hardware at the boundary, or when existing transmitters are being reused. The best-supported positive direction for two to six ESP32-S3 boards is a training-free, link-centric crossing or through-wall motion sensor evaluated honestly across days.

### Cited Findings
- [PR, 2024] Radar beat WiFi CSI 97.78 % to 65.09 % on seven activities in the same scenario; WiFi fall recall was 0.52. — [NSF PAR copy](https://par.nsf.gov/servlets/purl/10574359)
- [PR, 2023] ESP32-S2 activity models lost 52 % relative accuracy 10 minutes after training. — [UJI repository](https://repositori.uji.es/xmlui/handle/10234/207262)
- [PP, 2024] ESP32-S3 classified walking, arm-waving and absence through 25 cm brick walls over an 18 m five-room span at 86.8 to 92.0 % (directional antennas, no cross-day test). — [arXiv 2401.01388](https://arxiv.org/html/2401.01388v1)
- [PP 2023; PR 2026] Line-of-sight and first-Fresnel-zone crossing detection is training-free, about 95.7 % accurate with 4.9 % false alarms on Intel 5300, and in the 2026 journal version works at 50 Hz with enter versus exit discrimination. — [ar5iv 2503.20331](https://ar5iv.labs.arxiv.org/html/2503.20331); [IP Paris research portal](https://researchportal.ip-paris.fr/en/publications/wicrossing-the-first-fresnel-zone-crossing-detection-using-commod/)
- [H] mmWave presence sensors have about a 120 degree field of view, need constant power and tuning, and false-trigger on fans and curtains. — [smarthomecompared](https://smarthomecompared.com/presence-sensors/aqara-presence-sensor-fp2); [esp32.co.uk](https://esp32.co.uk/ld2410-tuning-false-presence-esphome-sensitivity-guide/)
- [H/V] Coarse whole-home motion from existing gateways is deployed at ISP scale. — [TechSpot](https://www.techspot.com/news/113538-comcast-adds-home-motion-sensing-millions-xfinity-routers.html)

### Inferences

**Decision table (task versus best low-cost sensor).** Verdicts are my synthesis of the cited findings above; cells marked (uncited) rest on general knowledge and were not sourced in this session.

| Task | Best choice | Why | WiFi CSI verdict |
|---|---|---|---|
| Still person in a known room, in view | 24 or 60 GHz radar | Detects stillness; student's WiFi does not | Eliminate |
| Motion in one room, battery powered | PIR | Years on a coin cell (uncited), trivial cost | Eliminate |
| Fall detection | Radar (or wearable) | Radar fall recall 1.00 versus WiFi 0.52 | Eliminate |
| Fine activity or gesture classes | Radar | 97.78 % versus 65.09 %; WiFi models drift in minutes | Eliminate |
| Vital signs | Radar at close range | WiFi needs the subject on or near the link | Eliminate |
| Per-person position, multi-person tracking in a room | Multi-target radar (LD2450, FP2 class) or UWB tags (uncited) | FP2 separates up to five people | Eliminate |
| Headcount for ventilation | CO2 (slow) or thermal array or radar | CO2 lags; thermal array 99.96 % with DNN in one study | Eliminate; WiFi counting unproven across days |
| Identity, rich scene understanding | Camera (uncited) | Nothing else gives identity | Eliminate |
| Doorway crossing with direction, sensor allowed in the doorway | IR break-beam or ToF pair (uncited) | Cheap and deterministic | Eliminate |
| Crossing a boundary where nothing can be mounted at the boundary | **WiFi link** | Endpoints sit away from, or behind walls from, the line | Candidate |
| Motion somewhere in a multi-room wing behind structural walls from one concealed pair | **WiFi link** | 2.4 GHz through 25 cm brick over 18 m on ESP32-S3 | Candidate (best evidenced) |
| Sensing a room with no device, wiring or optical window inside it | **WiFi link** | Both endpoints outside; radar needs a view | Candidate (plausible, untested) |
| Coarse whole-home "any motion" using hardware already present | **WiFi (router plus existing devices)** | Zero added hardware; deployed commercially | Candidate, but not novel |
| Many virtual tripwires from few nodes | **WiFi mesh** | Six nodes give up to 15 links | Candidate (hypothesis) |

**Conditions under which WiFi sensing is the uniquely right tool.** At least one must hold, and none of the disqualifiers below may apply.

1. No sensor can be placed in, or given a view into, the sensed space (tamper, hygiene, aesthetics, heritage fabric, wet zone, tenant restrictions), but devices can sit on either side of it.
2. The quantity of interest is a **transition or motion event**, not static presence: someone crossed this line, someone is moving in that wing.
3. The region of interest is naturally a line or thin volume between two points (doorway, corridor, bedside edge, threshold between zones) rather than a whole room.
4. Several rooms or structural walls must be covered by one pair, and "which room exactly" does not matter.
5. Transmitters already exist (router, mains-powered appliances), so the marginal cost is one receiver, or zero.
6. Nothing optical is acceptable and even a visible radar puck is unacceptable; the sensor must be fully concealed behind non-metallic building fabric.

**Disqualifiers (use radar or PIR instead).**

- A still or sleeping person must be detected (life-safety, occupancy-hold lighting).
- Per-room specificity is required and walls are thin: WiFi leaks between rooms.
- The space is enclosed in metal and no node can be inside.
- A long-lived battery node is required.
- The result must be stable for weeks without rebaselining and uses a trained classifier.

**Suggested positive direction for the student (hypotheses, not findings).**

- Reproduce first-Fresnel-zone crossing with direction on two XIAO ESP32-S3 boards at 50 to 100 Hz, training-free, and report true and false positive rates **across multiple days**. No ESP32 or multi-day result for this was found, so an honest evaluation is itself a contribution.
- Extend to the case radar cannot do: both nodes outside the monitored space or behind a wall, so the tripwire exists where no hardware is.
- With six boards, test a mesh of links for coarse zone transitions (which link was crossed, in which order), which sidesteps the unstable absolute baseline because crossing is a transient signature rather than a level.
- Treat baseline drift as a design constraint: prefer event-shaped, self-normalising detectors over absolute thresholds or trained classifiers.

### Gaps
- The central claim that WiFi beats radar in occluded or multi-room deployments has **no head-to-head experimental support** in the sources found; it rests on physics, one ESP32 through-wall preprint, and vendor statements.
- No evidence found for any of the hostile indoor enclosures listed in the brief other than bathrooms.
- No ESP32 line-crossing, direction, counting or zone result validated across days was found.
- Costs of thermal arrays, UWB, ultrasonic and CO2 sensors, and the capabilities of wearables and ultrasonic sensors, were not researched; the table rows for them are uncited.
- Recommended follow-ups if more research time is available: full text of WiCrossing (IEEE IoT Journal 2026) and WiBorder; the ESP32 CSI Toolkit papers; LD2410 and LD2450 datasheets for field of view, current and wall penetration; any 2025 to 2026 ESP32 multi-day CSI stability studies.
