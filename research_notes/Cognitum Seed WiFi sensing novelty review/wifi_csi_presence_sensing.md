# WiFi CSI sensing for human presence, occupancy and motion on commodity (ESP32-class) hardware: state of the art as of October 2026

Notes compiled 13 October 2026. Evidence grades used below:

- **[PR]** peer-reviewed paper (venue named)
- **[PP]** preprint, not confirmed as peer-reviewed
- **[V]** vendor documentation or vendor claim
- **[P]** open-source project or hobbyist claim, self-reported
- **(snippet)** I saw this only in a search-result summary and did not open the full text; treat the number as needing a check before it is quoted in a report

Several full texts could not be opened (PDF binaries, HTTP 403/404). Where that happened it is listed under Gaps rather than filled in from memory.

---

## 1. Landmark and recent papers on device-free WiFi CSI presence/occupancy detection, and their reported accuracy and conditions

### Takeaway
Device-free presence detection with commodity WiFi CSI has been published since at least 2015, with detection rates of roughly 92-95% reported for both moving and stationary people in controlled tests. Presence detection as a concept is therefore well established and is not novel; the reported numbers come from specific rooms, link geometries and mostly non-ESP32 hardware.

### Cited Findings
- **[PR, 2015]** DeMan (Wu, Yang, Zhou, Liu, Liu, Cao; IEEE JSAC vol. 33 no. 11, 2015) is a unified scheme for detecting both moving and stationary people on commodity WiFi. Its abstract reports a detection rate of "around 95%" for both moving and stationary people, and states that it needs no scenario-specific calibration (snippet for the 95% figure). — [CityU scholars record](https://scholars.cityu.edu.hk/en/publications/non-invasive-detection-of-moving-and-stationary-human-with-wifi/); [author PDF](https://cswu.me/papers/JSAC15_Deman_paper.pdf)
- **[PR, 2018]** PCA-Kalman (EURASIP Journal on Wireless Communications and Networking, 2018) applies PCA to CSI for indoor human detection in line-of-sight, non-line-of-sight and through-wall settings, and reports about 92% detection for both moving and stationary people (snippet). — [Springer](https://link.springer.com/article/10.1186/s13638-018-1230-2)
- **[PR, 2020]** M-WiFi (Soltanaghaei et al., ACM BuildSys 2020) is a domain-adaptive edge-learning model stated to detect stationary occupancy such as long periods of sleeping and to separate humans from pets (snippet). — [author PDF](https://elahe.web.illinois.edu/Elahe%20Soltan_files/papers/Buildsys20_MWiFi_CameraReady.pdf)
- **[PP, 2022]** CRONOS (arXiv 2211.10354) addresses device-free non-line-of-sight presence detection with contrastive learning; the search summary quotes it as saying that neither phase difference nor raw phase data helps to distinguish among static cases (snippet; accuracy figures not retrieved). — [arXiv](https://arxiv.org/pdf/2211.10354)
- **[PP, 2023]** "Time-Selective RNN for Device-Free Multi-Room Human Presence Detection Using WiFi CSI" exists as a multi-room learning-based presence paper (title only; results not retrieved). — [arXiv](https://arxiv.org/pdf/2304.13107)
- **[PR, date not confirmed]** WiFiLeaks detects stationary human presence through a wall from the CSI of indoor WiFi devices using commodity mobile devices; it relies on correlation among subcarriers, which its authors argue is more distinguishable than the temporal variation of a subcarrier (snippet). — [WHU-hosted PDF](https://datasec.whu.edu.cn/wp-content/uploads/2024/06/WiFiLeaks_Exposing_Stationary_Human_Presence_Through_a_Wall_With_Commodity_Mobile_Devices.pdf)
- **[PP, March 2026]** "Human Presence Detection via Wi-Fi Range-Filtered Doppler Spectrum on Commodity Laptops" uses a laptop's built-in NIC monostatically; its slow-motion tests include a user stationary and breathing normally 3 m from the laptop (snippet). — [arXiv 2603.10845](https://arxiv.org/html/2603.10845v2)
- **[PP, July 2026]** OpenCSI (Khamaisi, Sigg, Rodrigues; University of St. Gallen; arXiv 29 Jul 2026) evaluates empty-vs-occupied detection on ESP32 meshes of eight nodes (56 directed links) per environment. Reported calibrated F1: empty vs static 0.986 / 0.987, empty vs moving 0.964 / 0.959, empty vs all occupied 0.982 / 0.978 (cross-environment A to B / B to A). — [arXiv 2607.26665](https://arxiv.org/html/2607.26665v1)

### Inferences
- The oldest strong claim (DeMan, 2015) already covers the project's hardest target, a motionless person, at about 95%. A project that only shows "walking is detectable, empty reads empty" reproduces a result that is more than ten years old.
- The best recent ESP32 result (OpenCSI) uses 56 links per room. The project has 2 links. Link count is a large uncontrolled difference between the literature's headline numbers and this project's setup.
- Most headline accuracies are on Intel 5300 or Atheros NICs with multiple antennas, which give phase-coherent antenna pairs that a single-antenna ESP32 does not have (see question 3).

### Gaps
- I could not open the DeMan, M-WiFi, CRONOS or PCA-Kalman full texts, so room sizes, TX-RX distances and link counts for those papers are not recorded here. The percentages above come from abstracts via search summaries.
- I found no single table comparing presence accuracy across papers under matched conditions; none may exist.
- A ResearchGate item titled "Room-Level Occupancy Estimation via Wi-Fi Channel State Information on ESP32 Nodes: A Multi-Zone Experimental Study with Formal CSI-Occupancy Modeling" reportedly describes a 21-day ESP32 deployment with stable performance, but its venue and peer-review status are unknown and the page returned HTTP 403. — [ResearchGate](https://www.researchgate.net/publication/400250338_Room-Level_Occupancy_Estimation_via_Wi-Fi_Channel_State_Information_on_ESP32_Nodes_A_Multi-Zone_Experimental_Study_with_Formal_CSI-Occupancy_Modeling)

---

## 2. How a stationary / motionless person is detected, and the reported limits and failure modes

### Takeaway
Three families exist: (i) look for the periodic breathing signature (DeMan, PhaseBeat, FarSense), (ii) compare against a calibrated empty-room profile (OpenCSI-style Z-scores, static-profile methods), and (iii) train a classifier with an explicit "static" class. Breathing-based detection is position-dependent at centimetre scale, and baseline-comparison methods fail when the baseline is stale; both failure modes are documented.

### Cited Findings

**Breathing-based**
- **[PR, 2015]** DeMan treats breathing as an intrinsic indicator of stationary presence: it models the wave-like pattern that chest motion leaves on CSI and searches for a periodic signal at breathing frequencies. — [CityU scholars record](https://scholars.cityu.edu.hk/en/publications/non-invasive-detection-of-moving-and-stationary-human-with-wifi/)
- **[PR, 2016]** UbiComp 2016 work on "Human respiration detection with commodity WiFi devices: do user location and body orientation matter?" relates breathing depth, location and orientation to detectability using the Fresnel zone model. A companion demo reports that a centimetre-scale position change affects respiration detection, and that moving closer to the line of sight does not always improve it (snippet). — [ACM DOI 10.1145/2968219.2971394](https://www.doi.org/10.1145/2968219.2971394); [IP Paris record](https://researchportal.ip-paris.fr/en/publications/human-respiration-detection-with-commodity-wifi-devices-do-user-l/)
- **[PR, 2021]** A book chapter on WiFi CSI vital-signs monitoring explains, with Fresnel reflection and diffraction models, why "blind spots" occur when CSI amplitude alone is used (snippet). — [IP Paris record](https://researchportal.ip-paris.fr/en/publications/wifi-csi-based-vital-signs-monitoring/)
- **[PR, 2019]** FarSense (UbiComp/IMWUT 2019) divides the CSI of two receive antennas. The ratio cancels most of the noise common to both antennas and makes phase usable; combining amplitude and phase of the ratio reduces blind spots. It reports respiration sensing with the person 8 m from the transceiver pair (stated as more than a 100% range increase) and through a wall. It states that earlier approaches degrade significantly when the target is far from the transceivers. — [arXiv 1907.03994](https://arxiv.org/abs/1907.03994)
- **[PR, 2020]** PhaseBeat (ACM Transactions on Computing for Healthcare) first decides the person is stationary (sitting, standing, sleeping) and then uses CSI phase difference between antennas to estimate breathing and heart rate. — [ACM](https://dl.acm.org/doi/fullHtml/10.1145/3377165)

**Empty-room baseline comparison**
- **[PP, July 2026]** OpenCSI expresses each link as a Z-score: amplitude deviation from a quiet-period mean divided by that link's quiet-period temporal standard deviation. It assumes the first 120 s after power-on are an empty room, then gates later "quiet" frames using temporal variance and spectral entropy, and buckets baselines by packet rate and time of day. — [arXiv 2607.26665](https://arxiv.org/html/2607.26665v1)
- **[PP, July 2026]** OpenCSI's stated limits: the bootstrap needs a known-empty room; slow large-object motion can be absorbed into the baseline; multi-day stability is not bounded; adjacent-room occupancy was not controlled. Its normalisation removes absolute magnitude, so the authors restrict their transfer claim to presence thresholding and exclude static-vs-moving discrimination; three-class (empty/static/moving) macro F1 falls below the binary result across environments. — [arXiv 2607.26665](https://arxiv.org/html/2607.26665v1)

**Learning-based**
- **[P, student project]** A BUET course project (EEE 416) with three ESP32-S3 boards reports 99.82% window accuracy for presence and 93.14% for a three-state cascade (empty / static / moving) on one held-out person (snippet; self-reported, not peer-reviewed). — [GitHub](https://github.com/Tahmid-Mahmud-Fahim/esp32-based-presence-and-motion-detection-using-wifi-csi)
- **[P, July 2026]** An independent hobbyist test of the same firmware family this project uses (3x ESP32-S3, RuView firmware v0.6.7, raw passthrough) found that amplitude window statistics did not separate a sleeping occupant from an empty room once drift was controlled: per-node AUC 1.000 / 0.607 / 0.581 and 0.576 for all three nodes combined. The server's adaptive classifier scored 0.45 training accuracy on four classes and labelled a known-empty room "present" in 31 of 31 frames. — [RuView Discussion #1416](https://github.com/ruvnet/RuView/discussions/1416)

### Inferences
- The project's negative result (motionless person not detected from amplitude statistics on 2 to 3 ESP32-S3 links) matches at least one independent public report on the same firmware (Discussion #1416). It is a replication of a known failure, not a new finding, although careful documentation of it still has value.
- Every breathing-based success above used either antenna pairs on one receiver (phase difference, CSI ratio) or placement inside a favourable Fresnel-zone position. A single-antenna ESP32 using amplitude only is in the worst case the literature describes: blind spots with no second antenna to fill them.
- Two ESP32 boards are not a substitute for two antennas on one receiver: they have independent oscillators and independent gain control, so a cross-board CSI ratio would not cancel common-mode noise the way FarSense does. I found no source testing this directly.
- OpenCSI's high empty-vs-static F1 (0.986) and Discussion #1416's near-chance AUC (0.576) differ in link count (56 vs 3), per-link baseline normalisation, and AGC inversion. Which of these factors accounts for the difference is not established by either source.

### Gaps
- No source found states a minimum number of links, or a maximum person-to-link distance, at which static presence becomes reliable on ESP32.
- OpenCSI does not describe what the "static" subjects were doing (seated and fidgeting vs asleep), which matters a great deal for whether its result applies to a truly motionless person. I did not see this in the extracted text.
- I did not retrieve failure-rate figures for breathing-based presence when the person is in a blind spot.

---

## 3. CSI baseline drift and environmental non-stationarity, and the methods that handle it

### Takeaway
Automatic gain control is the dominant known cause of amplitude instability on commodity receivers, and on ESP32 it looks nearly random; per-packet gain normalisation or gain locking is the standard fix. Slow drift of the empty-room baseline over hours is well recognised in practice, but I found no peer-reviewed study that measures ESP32 baseline stability over seconds to days or isolates temperature and humidity effects.

### Cited Findings

**AGC and receiver effects**
- **[PP, May 2026]** "Same Signal, Different Story" (Portner, Gringoli, Hollick, Asadi; arXiv 26 May 2026) fed the same signal through a power splitter to eight receivers including two ESP32-S3 boards (20 MHz, 2.4 GHz). AGC was the main cross-device difference; ESP32 and Qualcomm Atheros gain behaviour "looks almost random", while ASUS routers show large infrequent gain steps and Intel cards smaller frequent ones. — [arXiv 2605.26836](https://arxiv.org/html/2605.26836v1)
- **[PP, May 2026]** Same paper: RSSI-based rescaling reduces gain mismatch but leaves substantial variation because RSSI is itself receiver-dependent. Per-frame l1 normalisation followed by feature-wise standardisation performed best of the preprocessing methods tested. — [arXiv 2605.26836](https://arxiv.org/html/2605.26836v1)
- **[PP, May 2026]** Same paper, quantitative: without gain correction, Doppler estimates on ESP32 showed interquartile ranges up to 0.6 m/s against a 1 m/s ground truth; after l1 normalisation all medians were within 2 mm/s. Cross-device activity-recognition accuracy fell below 60% (about 20% on one ESP32) and recovered to above 82% in all pairs after normalisation. The two ESP32-S3 units differed from each other, one performing worse. — [arXiv 2605.26836](https://arxiv.org/html/2605.26836v1)
- **[PP, May 2026]** Same paper: every device has a static, subcarrier-dependent amplitude and phase profile that is stable day to day (stability scores 0.99966 to 0.99998 over five days). Temperature was not studied, and drift of the static channel itself was not measured. — [arXiv 2605.26836](https://arxiv.org/html/2605.26836v1)
- **[V / community]** An esp-csi issue states that ESP32 CSI output does not include AGC information, unlike the Atheros CSI tool; an esp-idf feature request asks for the AGC value to be exposed (snippets). — [esp-csi issue #185](https://github.com/espressif/esp-csi/issues/185); [esp-idf issue #16850](https://github.com/espressif/esp-idf/issues/16850)
- **[V, secondary summary]** A third-party summary of Espressif's esp-csi says the framework can sample gain over the first 100 CSI packets and then fix AGC and FFT gain, and that an optional `esp-csi-gain-ctrl` component exists for gain compensation (snippet from an auto-generated wiki, not from Espressif's own page). — [DeepWiki](https://deepwiki.com/espressif/esp-csi/2.1-csi-data-acquisition-and-processing)
- **[PP, July 2026]** OpenCSI inverts the per-packet gain factor using received-state metadata, removes a fitted linear phase trend, and discards packets more than 3 sigma from the short-term amplitude median. — [arXiv 2607.26665](https://arxiv.org/html/2607.26665v1)

**Baseline drift and staleness**
- **[PP, July 2026]** OpenCSI: using the wrong (pooled, other-room) baseline drops binary F1 from 0.98 to 0.25, with empty-class recall of 0.5%. Rebuilding the baseline from 30 s of fresh quiet data restores F1 to 0.98; 15 s gives 0.976. — [arXiv 2607.26665](https://arxiv.org/html/2607.26665v1)
- **[P, July 2026]** Discussion #1416: an overnight occupied window compared with a later empty window gave one node AUC 0.963; when an occupied window recorded 37 minutes after the empty one was used instead, the same node fell to 0.581. The author attributes the difference to time-of-day channel drift. — [RuView Discussion #1416](https://github.com/ruvnet/RuView/discussions/1416)
- **[P, July 2026]** Same discussion: one node's perfect AUC of 1.000 coincided with RSSI of -59 dBm when empty and -87 dBm when occupied, which the author read as a link re-association artefact and not a person. — [RuView Discussion #1416](https://github.com/ruvnet/RuView/discussions/1416)
- **[P / blog]** Practitioner write-ups report that moving the router, closing a door, or rearranging furniture or windows shifts the empty-room baseline enough to need recalibration (snippets; the first source is a blog associated with the RuView project). — [ruview.blog](https://ruview.blog/wifi-motion-detection/); [Hackster](https://www.hackster.io/limengdu0117/esp-csi-diy-wifi-human-presence-detection-f80508)

**Antenna-pair cancellation**
- **[PR, 2019]** FarSense's CSI ratio of two antennas on one receiver cancels most common noise and yields usable phase. — [arXiv 1907.03994](https://arxiv.org/abs/1907.03994)
- **[PR, CST 2026]** The generalisability survey notes that handcrafted phase-based indicators are sensitive to chipset-specific phase noise. — [arXiv 2503.08008](https://arxiv.org/html/2503.08008v3)

**Mixed frame types**
- **[PP, Dec 2025]** FuseFi addresses combining irregularly sampled CSI from diverse communication packets and frequency bands, i.e. the literature treats mixed packet sources as a distinct problem needing explicit handling (title-level evidence; details not retrieved). — [arXiv 2512.22143](https://arxiv.org/pdf/2512.22143)
- **[V]** Espressif's docs note that a connected station receives CSI only from packets from its AP unless sniffer mode is enabled, and that LLTF and HT-LTF are reported as separate field types with different subcarrier layouts. — [ESP-IDF Wi-Fi Vendor Features](https://docs.espressif.com/projects/esp-idf/en/v6.0/esp32s3/api-guides/wifi-driver/wifi-vendor-features.html)

### Inferences
- The project's "baseline unstable over seconds" is most plausibly AGC plus mixed frame types (beacons, data, ACKs, possibly different PHY formats and different transmit power or beamforming states from the router), not the room. The May 2026 paper's "almost random" ESP32 gain behaviour is direct support for the AGC part. This should be tested before it is described as environmental drift: filter to one frame type and one source MAC, apply per-frame l1 (or mean) normalisation, and re-measure the baseline variance.
- Per-frame normalisation removes the overall level. If the project's "2x empty-room level" motion metric is itself a level or a variance of unnormalised amplitude, part of that margin could be gain fluctuation. The margin should be recomputed after normalisation.
- The drift-control design in Discussion #1416 (occupied / empty / occupied again within tens of minutes) is a simple, strong experimental control that the project can adopt. An interleaved A-B-A-B schedule is the natural extension.
- Seconds-scale and hours-scale instability are different phenomena with different fixes (gain normalisation vs baseline refresh). The literature I found treats them separately, and no source quantifies both on one ESP32 dataset.

### Gaps
- No peer-reviewed measurement found of ESP32 empty-room CSI stability as a function of time (Allan-variance-style or similar), temperature or humidity. The May 2026 receiver-effects paper explicitly did not study temperature.
- I could not confirm from Espressif's own documentation which chips support gain locking or how the gain-control API behaves on ESP32-S3; the only evidence is a third-party summary.
- I found no source that measures how much of ESP32 CSI variance comes from mixed frame types or router-side behaviour (rate adaptation, beamforming, transmit power control).
- CSI conjugate multiplication across antennas was listed in the brief; I found no source applying it on single-antenna ESP32, which is consistent with it being inapplicable there, but that is an absence of evidence.

---

## 4. What has been demonstrated specifically on ESP32 / ESP32-S3 CSI

### Takeaway
On ESP32, motion detection is mature and shipped in open-source tools; binary presence has been shown in preprints with dense meshes; respiration rate has peer-reviewed support under controlled conditions. Static presence with one or two links, heart rate, and anything resembling pose are not supported by independent evidence.

### Cited Findings

**Espressif (vendor)**
- **[V]** Espressif's esp-csi repository states that all ESP32 series chips support CSI (ESP32, S2, C3, S3, C5, C6, C61) and ships `csi_recv_router` (ESP32 pings the router to trigger CSI), device-to-device examples, and an `esp-radar` set including a `wifi_sensing_demo` for motion and presence detection with on-site training. — [espressif/esp-csi](https://github.com/espressif/esp-csi)
- **[V]** The same page says CSI can sense large movements and also "subtle actions in a static environment, such as breathing and chewing". This is a general statement about CSI, not a measured result for the demos. — [espressif/esp-csi](https://github.com/espressif/esp-csi)
- **[V]** Espressif notes that an external IPEX antenna performs better than the PCB antenna, that router-based capture depends on router location and protocol support, and that testing should be done in an unoccupied environment. — [espressif/esp-csi](https://github.com/espressif/esp-csi)
- **[V]** ESP-IDF documentation for classic ESP32 lists 64 subcarrier indices for LLTF and for HT-LTF on 20 MHz channels (0 to 31, -32 to -1), each stored as two signed bytes (imaginary, real). The ESP32-C5 page lists HT-LTF 20 MHz as indices -28 to +28 (57 total, 56 usable). — [ESP-IDF ESP32](https://docs.espressif.com/projects/esp-idf/en/v6.0/esp32/api-guides/wifi-driver/wifi-vendor-features.html); [ESP-IDF ESP32-C5](https://docs.espressif.com/projects/esp-idf/en/v6.0/esp32c5/api-guides/wifi-driver/wifi-vendor-features.html)
- **[PP, July 2026]** OpenCSI reports 52 subcarriers for ESP32-S3 in 802.11n HT20 and 246 for ESP32-C6 in 802.11ax HE20 at 2.4 GHz. — [arXiv 2607.26665](https://arxiv.org/html/2607.26665v1)

**ESPectre (open-source project)**
- **[P, 2026]** ESPectre detects changes in the radio environment caused by movement and reports motion and a movement score, processed on-device, one board per area. Its README states it "does not identify people, count them, prove that a room is empty, or replace a safety-certified security, medical, or emergency system." It supports ESP32-C6, C5, C3, S3, S2 and classic ESP32 on 2.4 GHz 802.11n. About 9.6k GitHub stars and 836 commits at time of access. — [francescopace/espectre](https://github.com/francescopace/espectre)
- **[P / secondary]** ESPectre's method, as described by tutorials: per-packet "spatial turbulence" (standard deviation of amplitude across selected subcarriers), then moving variance over a circular buffer (Moving Variance Segmentation), an adaptive threshold from calibration-time baseline noise, and NBVI-based subcarrier selection; no ML training needed (snippet). — [teachmemicro tutorial](https://www.teachmemicro.com/espectre-tutorial-motion-detection-using-wi-fi-signals-esp32-home-assistant/)
- **[V / secondary]** Seeed Studio's wiki documents ESPectre on XIAO ESP32 boards and recommends keeping the sensor about 3 to 8 m from the router (snippet). — [Seeed wiki](https://wiki.seeedstudio.com/xiao-esp32--series-espresense/)
- **[P]** An Adafruit port's code header claims roughly 97% accuracy under optimal conditions (snippet; unverified project claim). — [Adafruit guide](https://learn.adafruit.com/espectre-human-detector-for-feather?view=all)
- **[P]** A fork, `esphome-wifi-csi`, advertises presence, motion and breathing-rate detection with pairwise sensing and multi-node ML fusion (title-level; no measurements retrieved). — [PeterkoCZ91/esphome-wifi-csi](https://github.com/PeterkoCZ91/esphome-wifi-csi)

**RuView / wifi-densepose (the firmware this project uses)**
- **[P]** RuView's own headline claim is 92.9% PCK@20 pose accuracy in v0.7.0; secondary coverage says this is unverified outside the developer's tests (snippet from secondary blogs). — [pebblous analysis](https://blog.pebblous.ai/project/WiFiDensePose/wifi-densepose-ruview/ko/)
- **[P, March 2026]** GitHub issue #230, "There hasn't been a successful running video of this project been published yet", opened 11 March 2026 and closed as "not planned" the same day. The reporter states they ran it on several ESP32-S3 boards and got "pure random output". One commenter says they have it working on six devices in a TDM mesh but supplies no output or measurements. The maintainer declined to provide video. The thread contains no independent evidence confirming or refuting presence, breathing or pose capability. — [RuView issue #230](https://github.com/ruvnet/RuView/issues/230)
- **[P, July 2026]** Discussion #1416 verified by packet capture that real CSI flows from the ESP32-S3 nodes (not simulation), then found the adaptive classifier unusable (empty room read "present" 31/31) and the pretrained encoder to be an 8-to-64-to-128 MLP over 8 summary features, which the author judged a representation model and not a presence classifier. No maintainer reply as of the last comment (27 Aug 2026). — [RuView Discussion #1416](https://github.com/ruvnet/RuView/discussions/1416)

**Academic ESP32 CSI**
- **[PP, May 2026]** On the ARIL activity-recognition task with same-device training, ESP32-S3 modules lagged Intel 5300, Atheros and ASUS receivers by roughly 2 to 4 percentage points (those reach about 95%). — [arXiv 2605.26836](https://arxiv.org/html/2605.26836v1)
- **[PP, 2025]** ESP32 CSI has been used for person identification with six individuals in static orientations (snippet). — [arXiv 2507.12854](https://arxiv.org/pdf/2507.12854)
- **[PR, MDPI 2025]** An ESP32-based IoT testbed for individual indoor localisation from CSI exists (title-level). — [Future Internet 17(9):395](https://www.mdpi.com/1999-5903/17/9/395)
- **[P]** A hobbyist four-device ESP32 build reports about 80% agreement with a commercial 24 GHz mmWave radar and argues that more receivers bring diminishing returns; another project's neural-network presence classifier reports 85.3% test accuracy on a small dataset (snippets; I could not tell which linked page each figure comes from, so both need a check before use). — [sanaullahshaheer project page](https://sanaullahshaheer.is-a.dev/projects/G2DingeSKZGyRujvXFeZ); [Michdo93/esp32-csi-presence-sensor](https://github.com/Michdo93/esp32-csi-presence-sensor)

### Inferences
- The most widely used ESP32 CSI tool (ESPectre) deliberately limits its claim to motion and explicitly disclaims proving a room is empty. That is an informative signal about what experienced practitioners believe single-link ESP32 CSI can do.
- The project's finding that "the firmware's own presence score was useless" agrees with two independent public reports about RuView (issue #230 and Discussion #1416). It is corroborated, and it is not new.
- The project's choice to bypass the firmware's inference and analyse raw amplitude on a laptop is the same route the Discussion #1416 author took.
- Expected ESP32-S3 HT20 frames should have 52 usable data subcarriers out of 64 reported indices. If the project sees frames with differing lengths or layouts, that is consistent with mixed LLTF / HT-LTF / other frame types and should be filtered.

### Gaps
- No frame-rate figures for ESP32 CSI were found in a citable source. Rates near 100 Hz are commonly mentioned, but I could not source that.
- I could not open ESPectre's algorithm or performance documents (HTTP 404 at the guessed paths), so its measured recall/precision, gain-lock handling and packet rate are not recorded here.
- The well-known academic "ESP32 CSI Tool" (Hernandez and Bulut) did not surface in searches; I have no sourced details for it.
- No independent, quantitative evaluation of RuView's pose or vital-sign claims was found, positive or negative. Coverage of a community "debunking" exists only in secondary blogs that I did not verify.

---

## 5. Breathing and heart-rate sensing with WiFi CSI: required conditions, ESP32 evidence, and comparison with mmWave radar

### Takeaway
Respiration rate from ESP32 CSI is realistic and has peer-reviewed support, but only with a still subject in a favourable position relative to a dedicated link, typically while lying or sleeping. Heart rate on ESP32 is not established; even on multi-antenna NICs it depended on directional antennas. mmWave radar is the stronger tool for vital signs.

### Cited Findings

**ESP32 respiration**
- **[PR, 2024]** An Applied Sciences paper (July 2024) built a low-cost ESP32 system estimating respiratory rate from CSI during sleep, positioned as an alternative to Intel 5300 setups, using Hampel, Gaussian and Butterworth filtering and z-score anomaly detection to reject body movement; tested with normal, fast and slow breathing (snippet). — [MDPI Applied Sciences 14(15):6458](https://www.mdpi.com/2076-3417/14/15/6458)
- **[PR, 2024]** An IEEE Access study validated ESP32 CSI respiration rate against a respiration belt for older adults in care; Bland-Altman limits were reported as about 1.29 and 1.06 breaths per minute over a 12 to 28 breaths-per-minute range, and a public dataset is on IEEE DataPort (snippet). — [IEEE DataPort](https://ieee-dataport.org/documents/respiration-rate-measurement-validity-and-repeatability-ubiquitous-non-contact-wi-fi); [DOAJ record](https://doaj.org/article/af6425956d774801bfa35efac1f160c1)
- **[PR, 2022]** COVID-Beat (Journal of Computational Design and Engineering) reports 91% to 99% breathing-monitoring accuracy with subcarrier selection and fusion (snippet; the search summary grouped it with ESP32 studies, hardware not confirmed by me). — [KIST record](https://pubs.kist.re.kr/handle/201004/115206)
- **[PR, 2023]** An IEEE Access "digital twin" pipeline on ESP32 CSI estimates breaths per minute and classifies breathing patterns using PCA, SVM and EMD (snippet). — [KFUPM record](https://pure.kfupm.edu.sa/en/publications/a-novel-digital-twin-dt-model-based-on-wifi-csi-signal-processing/)

**Conditions and limits (any hardware)**
- **[PR, 2016]** Respiration detectability depends on location, orientation and breathing depth; centimetre-scale position changes move a subject between detectable and undetectable regions predicted by the Fresnel zone model. — [ACM DOI 10.1145/2968219.2971394](https://www.doi.org/10.1145/2968219.2971394)
- **[PR, 2019]** Without antenna-ratio processing, respiration sensing works only when the person is close to the transceivers; FarSense reached 8 m using the two-antenna CSI ratio. — [arXiv 1907.03994](https://arxiv.org/abs/1907.03994)
- **[PR, 2020]** PhaseBeat reported median errors of 0.25 breaths per minute and 1.19 beats per minute with a directional antenna; with an omnidirectional antenna the heart-rate error rose to 4.82 beats per minute while breathing barely changed. The authors attribute lower heart-rate accuracy to the much weaker heart signal (snippet). — [ACM](https://dl.acm.org/doi/fullHtml/10.1145/3377165)

**mmWave radar**
- **[PR]** A multi-person mmWave study reports mean absolute error of 1.37 breaths per minute and 2.56 beats per minute with five people present (snippet). — [ACM DOI 10.1145/3787219](https://dl.acm.org/doi/10.1145/3787219)
- **[PP]** Search summaries report an FMCW radar at 94% breathing-rate and 80% heart-rate accuracy at 1.7 m, and note that most radar vital-sign studies use 77 GHz FMCW (snippet; which of the two linked papers each statement comes from was not verified). — [arXiv 2509.11767](https://arxiv.org/html/2509.11767); [arXiv 2311.11275](https://arxiv.org/pdf/2311.11275)

### Inferences
- "Breathing was not achieved" in the project is the expected outcome for the project's setup: a home router as an uncontrolled transmitter, single-antenna amplitude, an unstable baseline, and no control over where the subject sits relative to the Fresnel zones. It does not contradict the ESP32 respiration literature, which used controlled sleeping or seated subjects.
- A realistic and well-precedented test is: subject lying or seated still within roughly 1 m of the direct path between an ESP32 and the transmitter, steady packet rate, per-frame gain normalisation, band-pass 0.1 to 0.5 Hz per subcarrier, pick the subcarriers with the strongest periodicity, and compare against a chest belt or manual count. Success would reproduce known work; it would not be novel.
- Heart rate on single-antenna ESP32 should be treated as out of reach for this project. The best sub-7 GHz result found needed a directional antenna and inter-antenna phase difference.
- The physics favours radar for vital signs: millimetre wavelengths make chest displacement a large fraction of a wavelength, and FMCW gives range gating. I state this as background reasoning; no head-to-head WiFi-vs-60 GHz study was found.

### Gaps
- No head-to-head comparison of WiFi CSI against 60 GHz radar for heart rate was found; radar results retrieved were mostly 77 to 80 GHz and from different protocols, so figures are not directly comparable.
- I could not open the ESP32 respiration papers (HTTP 403), so TX-RX distance, subject distance, sampling rate and subject counts are not recorded. These are the conditions the report writer most needs; they must be read from the papers before being quoted.
- No peer-reviewed ESP32 heart-rate result was found. Absence in my searches is not proof none exists.

---

## 6. IEEE 802.11bf (WLAN sensing) and how it changes the landscape

### Takeaway
IEEE 802.11bf-2025 is a published standard (approved May 2025, published September 2025) that defines how stations negotiate and report sensing measurements. It standardises the plumbing, not the detection algorithms, and nothing found indicates it changes what an ESP32-S3 can do today.

### Cited Findings
- **[Standard, 2025]** IEEE Std 802.11bf-2025, "Amendment 4: Enhancements for Wireless LAN Sensing", is listed as current by standards resellers. A third-party-hosted copy of the front matter gives IEEE SA Standards Board approval on 28 May 2025 and publication on 26 September 2025. — [ANSI webstore](https://webstore.ansi.org/standards/ieee/ieee80211bf2025); [front-matter copy (third-party host, authenticity not checked against IEEE Xplore)](https://people.freebsd.org/~adrian/net80211/80211bf-2025.pdf)
- **[Standard, 2025]** It amends IEEE 802.11-2024 (as amended by 802.11bh-2024, 802.11be-2024, 802.11bk-2025), modifying the MAC, the service interface of the HE and EHT PHYs, and the DMG and EDMG PHYs, for sensing in licence-exempt bands between 1 and 7.125 GHz and above 45 GHz. — [front-matter copy](https://people.freebsd.org/~adrian/net80211/80211bf-2025.pdf)
- **[PP, 2022, pre-standard]** Du et al.'s overview covers the task-group timeline, the sub-7 GHz and 60 GHz (DMG) sensing procedures, candidate features (waveform, feedback, quantisation), and security and privacy. It describes work in progress, not the final text. — [arXiv 2207.04859](https://arxiv.org/pdf/2207.04859)
- **[PR-affiliated]** A NIST-affiliated paper describes the draft as supporting bistatic and multistatic sensing in licence-exempt bands below 7 GHz (2.4, 5, 6 GHz) (snippet). — [NIST](https://www.nist.gov/node/1742991)
- **[PP, May 2026]** The receiver-effects paper recommends that 802.11bf standardise CSI reporting, including normalised value ranges and explicit AGC reporting, as future work. This implies the published amendment does not currently solve the receiver-gain problem. — [arXiv 2605.26836](https://arxiv.org/html/2605.26836v1)

### Inferences
- For this project the standard is context, not a tool. The practical problems measured (gain instability, uncontrolled router frames) are exactly what a negotiated sensing session with dedicated sounding frames would address, but only on hardware and routers that implement it.
- The amendment's HE/EHT PHY scope suggests that 802.11n-only chips such as ESP32-S3 are outside the natural target; Wi-Fi 6 chips (ESP32-C6/C5) are closer. I found no statement from Espressif on 802.11bf support.

### Gaps
- No source found on shipping consumer routers or chipsets with 802.11bf sensing as of October 2026, or on Espressif's plans.
- The final standard text was not read; the scope statement comes from a third-party copy.

---

## 7. Critical and sceptical sources: reproducibility, overclaiming, environment dependence, benchmarks and cross-environment failures

### Takeaway
The field's own surveys identify poor cross-environment, cross-device and cross-person generalisation as the central weakness, and a 2026 measurement study shows that receiver hardware alone can collapse accuracy. The specific firmware the project uses has drawn public scepticism and has no independent validation.

### Cited Findings
- **[PR, IEEE Communications Surveys & Tutorials, accepted 2026]** "A Survey on Wi-Fi Sensing Generalizability" names three factors that hinder generalisation: device heterogeneity (protocol, channel, bandwidth, antennas, chipset), human body diversity, and environmental diversity (layout, wall materials, furniture, device placement). It notes a gap between research prototypes and practical systems caused by domain shift. — [arXiv 2503.08008](https://arxiv.org/html/2503.08008v3)
- **[PP, May 2026]** Training on one receiver and testing on another, with raw CSI, dropped activity-recognition accuracy below 60%, and to about 20% on one ESP32; even after the best normalisation, worst-case drops of 10 to 15% remained. — [arXiv 2605.26836](https://arxiv.org/html/2605.26836v1)
- **[PP, 2023]** ARC-Fi argues that contrastive learning on raw CSI tends to learn a "static shortcut", memorising the room's signature and not the activity dynamics (snippet). — [arXiv 2310.06328](https://arxiv.org/pdf/2310.06328)
- **[PP, Feb 2026]** "Rethinking RSSI for WiFi Sensing" reports that under a change of location, receiver and environment all methods drop substantially; the best CSI method reached 0.767 accuracy (snippet). — [arXiv 2602.14004](https://arxiv.org/pdf/2602.14004)
- **[PR, MDPI Symmetry 2026]** WiPure reports 78.5% and 76.0% in its two cross-environment directions without fine-tuning, against 82.6% leave-one-subject-out (snippet). — [MDPI](https://www.mdpi.com/2073-8994/18/10/1701)
- **[PR, NeurIPS 2025 Datasets and Benchmarks]** CSI-Bench is a large in-the-wild multi-task dataset that defines cross-user, cross-environment and cross-device out-of-distribution splits (snippet; numbers not retrieved). — [NeurIPS proceedings](https://proceedings.neurips.cc/paper_files/paper/2025/file/f7c68372b3d39e8d7a093eb2edaaad87-Paper-Datasets_and_Benchmarks_Track.pdf)
- **[PP, 2025]** A self-supervised-learning tutorial-survey lists poor generalisation, scarcity of accessible datasets, and very few cross-device datasets as current problems (snippet). — [arXiv 2506.12052](https://arxiv.org/html/2506.12052v1)
- **[Survey, 2026]** "A Survey on CSI-based Wi-Fi Sensing Datasets and Models with a Focus on Reproducibility" exists (title only; page returned HTTP 403). — [ResearchGate](https://www.researchgate.net/publication/401244480_A_Survey_on_CSI-based_Wi-Fi_Sensing_Datasets_and_Models_with_a_Focus_on_Reproducibility)
- **[PP, Nov 2025]** A systematic evaluation of adversarial robustness of CSI sensing exists, indicating trustworthiness is an active concern (title-level). — [arXiv 2511.20456](https://arxiv.org/pdf/2511.20456)
- **[P, 2026]** RuView specifically: issue #230 (random output on ESP32-S3, no demonstration video, closed "not planned"); Discussion #1416 (classifier labels an empty room "present" 31/31; unanswered). Secondary blogs describe a community "debunking" reaction after the repository passed 50,000 stars and reviewers calling it more conceptual than functional; critics distinguish RuView from the legitimate underlying research such as CMU's 2023 "DensePose from WiFi" (secondary sources, not verified by me). — [RuView issue #230](https://github.com/ruvnet/RuView/issues/230); [RuView Discussion #1416](https://github.com/ruvnet/RuView/discussions/1416); [pebblous analysis](https://blog.pebblous.ai/project/WiFiDensePose/wifi-densepose-ruview/ko/)
- **[P, July 2026]** Discussion #1416 documents two concrete ways a naive presence evaluation overstates performance: time-of-day drift (AUC 0.963 falling to 0.581 under control) and a link re-association that shifted RSSI by 28 dB (AUC 1.000 from an artefact). — [RuView Discussion #1416](https://github.com/ruvnet/RuView/discussions/1416)

### Inferences
- A single scripted run on one board with a 2x margin is, by the standards these sources set, an anecdote. The documented failure modes (drift confound, link artefact, room memorisation) each could produce a 2x difference without a person being the cause. The minimum credible evidence is repeated, interleaved, blinded-order trials across days, with RSSI logged alongside.
- The project's honest negative results on the firmware are consistent with the public record and can be stated with citation to the two GitHub threads. They should be framed as "consistent with other users' reports", not as a first exposure.
- Evidence about RuView is thin in both directions. Two users reporting failure and one asserting success without data does not establish that the firmware cannot work; it establishes that no public validation exists.

### Gaps
- Cross-environment numbers for the classic datasets named in the brief (Widar 3.0, UT-HAR, NTU-Fi, SignFi) and for SenseFi were not retrieved. The CST survey's dataset table lies beyond the portion of the page I could read.
- The reproducibility survey's findings (share of papers releasing code or data) were not accessible.
- No peer-reviewed critique of RuView / wifi-densepose was found.

---

## 8. Open problems listed by recent surveys, where genuine gaps remain, and ideas for this project

### Takeaway
Surveys list generalisation, data scarcity, cross-device heterogeneity, lightweight models and deployment as open. For this project's niche, the gaps with the best evidence are: quantified ESP32 baseline stability over time and temperature, static presence with very few links, and honest low-link-count negative results; none of the project's current positive results is novel.

### Cited Findings

**Open problems named by surveys and recent papers**
- **[PR, CST 2026]** Future directions: large-scale data collection ("Data, Data, Data"), Wi-Fi sensing foundation-model pre-training, integration with large multimodal models, and continual / system deployment. The simulation-to-real gap remains unresolved even with ray-traced CSI (the latter point from a search summary). — [arXiv 2503.08008](https://arxiv.org/html/2503.08008v3)
- **[PP, 2025]** Poor generalisation, scarce accessible datasets, lightweight model design, multi-modal learning, and lack of cross-device recordings. — [arXiv 2506.12052](https://arxiv.org/html/2506.12052v1)
- **[PR, 2025]** A Computers, Materials & Continua review lists domain generalisation, multi-user interference and limited data, and proposes lightweight deployment, multimodal fusion and semantic-level sensing (snippet). — [CMC review PDF](https://cdn.techscience.cn/files/cmc/2025/TSP_CMC-86-1/TSP_CMC_71047/TSP_CMC_71047.pdf)
- **[PR, ACM, 2025]** A brief survey of Wi-Fi sensing for activity recognition covers challenges and research directions including cross-environment and cross-device generalisation (title-level). — [ACM DOI 10.1145/3705893](https://dl.acm.org/doi/10.1145/3705893)
- **[PP, May 2026]** Unstudied or unresolved at receiver level: temperature effects; drift of the static channel; standardised AGC reporting; residual 10 to 15% cross-device loss. — [arXiv 2605.26836](https://arxiv.org/html/2605.26836v1)
- **[PP, July 2026]** Unresolved for ESP32 presence: multi-day baseline stability is not bounded; a known-empty bootstrap window is required; static-vs-moving discrimination does not transfer; slow large-object motion is absorbed into the baseline; adjacent-room occupancy uncontrolled; multi-person counting and localisation not evaluated. — [arXiv 2607.26665](https://arxiv.org/html/2607.26665v1)
- **[P, July 2026]** Questions a practitioner posed publicly and that remain unanswered: whether phase adds anything over amplitude on ESP32-S3, how to sanitise phase, how placement affects presence, and whether longer windows or breathing-band spectral features rescue static presence. — [RuView Discussion #1416](https://github.com/ruvnet/RuView/discussions/1416)

**Already well established (not novel)**
- Motion detection from ESP32 CSI amplitude variance: shipped in ESPectre and Espressif's esp-radar. — [francescopace/espectre](https://github.com/francescopace/espectre); [espressif/esp-csi](https://github.com/espressif/esp-csi)
- Static-person detection via breathing on multi-antenna NICs: published 2015. — [CityU scholars record](https://scholars.cityu.edu.hk/en/publications/non-invasive-detection-of-moving-and-stationary-human-with-wifi/)
- Respiration rate from ESP32 CSI under controlled conditions: peer-reviewed 2023 to 2024. — [IEEE DataPort](https://ieee-dataport.org/documents/respiration-rate-measurement-validity-and-repeatability-ubiquitous-non-contact-wi-fi)
- AGC as the main amplitude confounder and per-frame normalisation as the fix: shown on ESP32-S3 in 2026. — [arXiv 2605.26836](https://arxiv.org/html/2605.26836v1)
- Empty-room Z-score baselines with refresh: shown on ESP32 meshes in 2026. — [arXiv 2607.26665](https://arxiv.org/html/2607.26665v1)
- RuView's presence output being unreliable: reported publicly in March and July 2026. — [RuView issue #230](https://github.com/ruvnet/RuView/issues/230); [RuView Discussion #1416](https://github.com/ruvnet/RuView/discussions/1416)

### Inferences

**Where a gap looks genuine, and the evidence for it**
1. *Time-resolved stability of the ESP32 empty-room baseline.* The May 2026 receiver study says temperature was not studied and static-channel drift was not measured; OpenCSI says multi-day stability is not bounded; my searches found no peer-reviewed ESP32 drift measurement. A careful characterisation (variance vs averaging time from seconds to days, with room temperature, RSSI, frame type and router state logged, before and after gain normalisation) would be a modest but real contribution. Caveat: absence in about 25 searches is not proof of absence.
2. *Static presence at very low link count (1 to 3 links, one ordinary router).* The positive evidence uses 56 links; the low-link evidence is one hobbyist's negative result. A rigorous detectability curve as a function of link count, person-to-link distance and stillness, using the drift-controlled design, is not something I found published.
3. *Decomposing seconds-scale instability into causes on a real home router* (AGC vs frame-type mix vs router transmit behaviour vs true channel change). I found no source that does this for ESP32 on an uncontrolled router.
4. *Honest, reproducible negative results with released data.* Surveys repeatedly cite scarce data and weak reproducibility; a small, well-labelled ESP32-S3 dataset with empty / still / walking and a documented protocol would have some value. This is a contribution of rigour, not of method.

**What is not a gap:** detecting walking; showing empty reads empty; observing that the firmware score is useless; observing that amplitude alone misses a still person; observing that the baseline wanders.

**Concrete ideas the literature suggests for this project (cheap nodes, one router, laptop analysis, 2x margin)**
- Filter frames first: keep one source MAC and one frame type / PHY format with a fixed subcarrier layout; log RSSI and any gain fields per frame. (Basis: Espressif field-type docs; Discussion #1416's RSSI artefact.)
- Apply per-frame l1 or mean amplitude normalisation, then per-subcarrier standardisation, and recompute both the baseline stability and the 2x motion margin. (Basis: arXiv 2605.26836.)
- Try gain locking if the ESP-IDF build exposes it, and compare against software normalisation. (Basis: third-party esp-csi summary; needs checking in Espressif's own docs.)
- Replace the raw level metric with a baseline-relative Z-score per link, with a quiet-period mean and standard deviation, refreshed from 15 to 30 s of known-quiet data. (Basis: OpenCSI.)
- Use ESPectre-style features as a motion baseline to beat or match: cross-subcarrier standard deviation per packet, then moving variance, with subcarrier selection. Report the margin with confidence intervals over many trials. (Basis: ESPectre.)
- Control the transmitter: have each ESP32 ping the router at a fixed rate (Espressif's `csi_recv_router` pattern), or better, use one ESP32 as a dedicated sender to the other so that frame type, rate and transmit power are fixed. Two boards as one TX-RX pair may be worth more than two independent receivers of router traffic. (Basis: Espressif examples; the last sentence is my judgement.)
- Use the A-B-A drift control (occupied, empty, occupied within tens of minutes), interleave and randomise conditions, repeat across days, and treat any classifier that separates conditions recorded hours apart with suspicion. (Basis: Discussion #1416; ARC-Fi's "static shortcut".)
- For a still person, test the breathing band directly: 0.1 to 0.5 Hz spectral peak or autocorrelation periodicity per subcarrier on normalised amplitude, with the subject near the direct path, and expect position-dependent blind spots. Record success against position to show the Fresnel dependence. (Basis: DeMan; UbiComp 2016 Fresnel work.)
- Consider subcarrier-correlation features, not only temporal variance, for static presence. (Basis: WiFiLeaks.)
- If the goal is reliable static presence or vital signs and not WiFi research as such, a 24 or 60 GHz radar module is the better-supported tool; one useful design is to use radar as ground truth for labelling CSI. (Basis: radar accuracy figures in question 5; a hobbyist build already used 24 GHz radar as reference.)
- External antennas may help; Espressif says IPEX antennas outperform PCB antennas, and a commenter on Discussion #1416 raised the same question without an answer. — [espressif/esp-csi](https://github.com/espressif/esp-csi)

### Gaps
- The full open-problem list in the CST 2026 survey (its Section IV) was beyond the portion of the page I could read; only headings were captured.
- I did not find the 2019 ACM Computing Surveys paper's challenge list in readable form, though it is the standard older reference. — [ACM DOI 10.1145/3310194](https://dl.acm.org/doi/fullHtml/10.1145/3310194)
- Whether gaps 1 to 3 above are truly unaddressed needs a targeted database search (IEEE Xplore, ACM DL, Google Scholar) that I could not run; my evidence is web search plus explicit "not studied" statements in two 2026 preprints.
- Whether Discussion #1416's author is connected to this project is unknown. The setups are strikingly similar (ESP32-S3, RuView raw passthrough, amplitude analysis off-device, same failures). If they are independent, it is prior public documentation of the project's main negative findings, dated 24 July 2026.
