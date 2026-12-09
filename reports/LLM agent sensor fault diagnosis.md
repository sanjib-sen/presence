# Let rules detect, let the LLM explain

The new plan is a real research topic only in a narrow form. The core idea is to hold a lone dissenting node's reading and wait for neighbours to corroborate it, so that a person can be told apart from a faulty node. That idea is about 20 years old in wireless sensor networks. It is also a textbook instance of sequential testing and selective prediction. Using an LLM as the anomaly detector is a weak approach, because published studies show prompted LLMs losing to ARIMA, moving averages and hand-written rules. What the notes did not find is any published work in which an LLM names the *cause* of a node disagreement in a multi-node Wi-Fi CSI system and is allowed to abstain. The intended set-up has authenticated per-node summaries, decisions deferred across intervals, live low-cost ESP32 hardware, and comparison against non-LLM baselines. That combination is the honest contribution: an evaluation of whether an LLM adds cause attribution and calibrated abstention on top of a deterministic hold-and-corroborate rule. It is not a new detection method. The project's own data (one room, one person, small sample) already shows why the question is interesting: the simple "wait 6 s and see if neighbours agree" rule fails in both directions. In one session it cleared 21 drift windows because another node happened to give a false positive. In another it would have flagged 7 of 30 real lone-node person windows as faults. And a node with no antenna never disagreed at all. A demonstration with a report and slides is feasible by tomorrow if it is scoped as offline replay of the three recorded sessions plus `live1`, with injected faults, a frozen prompt, and a deterministic baseline scored on the same episodes. It should not claim the LLM beats rules. With this little data it cannot show that either way.

## The mechanism is old; the evaluation question is open

### What is already established

The rule "a reading that only one node sees is probably a fault" is the founding result of fault-tolerant event detection in sensor networks. Krishnamachari and Iyengar (IEEE Transactions on Computers, 2004) model faults as uncorrelated Bernoulli errors and events as spatially correlated. They prove that the optimal policy is to **accept a node's own reading if and only if at least half its neighbours agree**. In simulation this corrects **85–95% of faults at fault rates up to 10%** ([Krishnamachari & Iyengar](https://ceng.usc.edu/~bkrishna/research/papers/KrishnamachariIyengarBayesianEventDetectionTC03.pdf)). Ding, Cheng and colleagues stated the same goal at INFOCOM 2005: "by exploring the correlation among neighboring sensors, our work can tell faulty sensors from event sensors" ([Ding et al.](https://www2.seas.gwu.edu/~cheng/Publications/Conferences/Boundary-INFOCOM2005.pdf)). Time has been added since then, in several forms:

- **Time redundancy** to tolerate transient faults ([Lee & Choi 2008](https://www.bohrium.com/paper-details/fault-detection-of-wireless-sensor-networks/811913396025819136-2622)).
- A **moving-average confirmation window**, so that transient faults are filtered "unless they occur repeatedly within the window" ([Yim & Choi 2010](https://pmc.ncbi.nlm.nih.gov/articles/PMC3264482)). Yim and Choi also pause confidence updates while an event is in progress, which is already a form of deferral.
- **Spatio-temporal fusion** ([STFTED, 2015](https://ideas.repec.org/a/sae/intdis/v11y2015i10p643570.html)).
- **Sequential hypothesis testing** to flag compromised nodes "with few samples" ([ZoneTrust, IEEE TDSC 2012](https://dblp.org/rec/journals/tdsc/HoWD12)).

In decision-theory terms, "hold the reading until the next interval" combines established ideas:

- Wald's SPRT ([Wald 1945](https://doi.org/10.1214/aoms/1177731118)): keep sampling until the evidence crosses a threshold.
- CUSUM change detection ([Page 1954](https://doi.org/10.1093/biomet/41.1-2.100)).
- Chow's reject option ([Chow 1970](https://doi.org/10.1109/TIT.1970.1054406)).
- Selective prediction ([Geifman & El-Yaniv](https://arxiv.org/abs/1705.08500)).
- Early time-series classification with a wait option, where "the cost of rejection includes the cost of waiting" ([arXiv 1312.3989](https://arxiv.org/pdf/1312.3989)).

A 2026 non-LLM preprint already gives IoT sensing agents an accept / reacquire / hand-off choice under sensor faults, and cuts unsafe acceptance from **33.0% to 13.8%** ([Guo et al., arXiv 2610.35344](https://arxiv.org/abs/2610.35344)). The project must not claim the hold-and-corroborate idea, or event-versus-fault disambiguation, as new.

LLMs are also not new to either half of the problem. On the sensing side:

- Wi-Chat prompts an LLM with CSI plus physics to recognise activities zero-shot ([arXiv 2502.12421](https://arxiv.org/abs/2502.12421)).
- WirelessSenseLLM does zero-shot motion understanding on unsegmented CSI ([arXiv 2605.14070](https://arxiv.org/html/2605.14070)).
- CSI-Agent uses an LLM as a *planner* over deterministic signal-processing tools for cross-domain adaptation ([arXiv 2609.31990](https://arxiv.org/html/2609.31990v1)).

On the fault side, LLMs already explain faults in other domains:

- Nuclear plant sensors ([PRO-AID, arXiv 2402.06695](https://arxiv.org/html/2402.06695v1)).
- HVAC-style multi-sensor systems ([Hitachi, arXiv 2509.23113](https://arxiv.org/html/2509.23113v1)).
- Cloud incidents ([RCACopilot](https://arxiv.org/abs/2305.15778v1)).
- Wi-Fi *network* faults on a campus testbed with more than 10,000 injected samples ([arXiv 2605.22008](https://arxiv.org/abs/2605.22008)).

The closest neighbour is that Wi-Fi fault benchmark. It diagnoses network operations faults, not sensing nodes.

### What is new, and how to say it

No paper was found that puts these together: an LLM naming the cause of a lone-node disagreement in a multi-node CSI sensing system, deferral across intervals for spatial corroboration, abstention, and live ESP32 hardware ([novelty search notes, arXiv 2609.31990](https://arxiv.org/abs/2609.31990); [arXiv 2605.22008](https://arxiv.org/abs/2605.22008)). These searches were limited (about 16 queries for this question, no direct Google Scholar or IEEE Xplore full-text search), so this is a "not found" claim, not a proof of absence. Several 2026 agentic-sensing preprints appeared within weeks of each other, so the search should be repeated before any submission.

The honest positioning is an evaluation study with a pre-stated null. The proposed wording: *"To our knowledge, the first study of an LLM explainer with abstention over authenticated multi-node CSI summaries, in which decisions on a lone dissenting node are deferred across intervals for spatial corroboration. We evaluate it with real and injected faults on live low-cost hardware against non-LLM baselines."*

The research question that a reviewer will accept is: **"Does an LLM add correct cause attribution or better-calibrated abstention over a deterministic hold-and-corroborate rule, at what latency and cost, and where does it fail?"** "The LLM added nothing over rules" is a publishable answer. That is how SigLLM, Zhou and Yu, and the Hitachi study were all framed.

The project also has an angle no listed competitor has. Its per-node summaries are signed with HMAC-SHA-256, chain-verified and challenge-protected. The LLM can therefore treat the provenance fields as trustworthy inputs, and still has to reason about an *authenticated-but-lying* node. The WSN literature says correlation tests cannot catch such a node if its readings look plausible ([Wagner, SASN 2004](https://www2.cs.arizona.edu/classes/cs645/fall06/cs645-papers/DataAggregation/dataA.pdf); [Vempaty et al.](https://manuscript.isc.ac/Inventory/49/88552.htm)).

## Prior work points to one architecture: deterministic checks, LLM on top

The LLM literature agrees on the architecture more than it disagrees.

**LLMs are weak as raw detectors.** SigLLM tested two set-ups on 11 datasets (average F1):

| Method | Average F1 |
|---|---|
| LLM as forecaster ("Detector") | 0.525 |
| ARIMA | 0.582 |
| Moving average | 0.458 |
| LLM asked to list anomalies ("Prompter", GPT-3.5) | 0.133 |

Prompting also cost about **$1.69 per signal** ([SigLLM, arXiv 2405.14755](https://arxiv.org/html/2405.14755v3)). Zhou and Yu (ICLR 2025) found "no evidence" that LLMs understand subtle real-world anomalies. Chain-of-thought *lowered* F1, and shorter inputs helped ([arXiv 2410.05440](https://arxiv.org/html/2410.05440v3)). Even the NeurIPS 2025 improvement by Park et al. starts by admitting that earlier LLM methods performed "worse than even simple methods" ([Park et al.](https://papers.neurips.cc/paper_files/paper/2025/hash/950a34c7b107111570077078e1b5b8ef-Abstract-Conference.html)).

**Fault diagnosis shows the same pattern:**

- In the Hitachi study, the best LLM detector reached F1 0.84 against a **rule baseline of 0.85**. Fault-classification precision was only about **0.46–0.49**, with a persistent "fault bias" in fault-free periods ([arXiv 2509.23113](https://arxiv.org/html/2509.23113v1)).
- On OpenRCA, Claude 3.5 Sonnet with an agent scaffold reached **11.34%** exact-match root-cause accuracy ([OpenRCA, ICLR 2025](https://iclr.cc/virtual/2025/poster/32093)).
- An analysis of 1,675 agent runs found that the dominant failures are "hallucinated data interpretation and incomplete exploration". They persist across model tiers ([Kim et al., arXiv 2602.09937](https://arxiv.org/abs/2602.09937)).
- Industrial systems that report high accuracy, such as RCACopilot at **0.766**, rely on deterministic handlers that collect evidence before the LLM reasons ([arXiv 2305.15778](https://arxiv.org/abs/2305.15778v1)).

**What helps:**

- Summarised statistics beat raw numbers. In the Hitachi study raw-only input was consistently worst.
- Summarising long traces improved accuracy and consistency in LLMSense ([arXiv 2403.19857](https://arxiv.org/html/2403.19857v1)).
- Constraining the output format reduces hallucination ([PRO-AID](https://arxiv.org/pdf/2402.06695)).

**Two warnings bear directly on this project:**

- LLMs can believe a persuasive source over correct sensor data ([authority inversion, arXiv 2605.23938](https://arxiv.org/html/2605.23938v1)). That is exactly the compromised-node case.
- An agent can confidently produce a plausible but wrong root cause when one of its tools mischaracterises a transient ([AgentRCA, arXiv 2607.22385](https://arxiv.org/html/2607.22385v1)).

**The design that follows:**

- Detection and deferral stay deterministic. A per-node score, a lone-dissenter flag and a k-interval lookahead are computed in code.
- The LLM receives a compact, labelled table of precomputed per-node statistics for the episode.
- It must return one label from a closed set, or "unknown", together with the specific fields and values it relied on. Code then checks that those values exist in the input.

The classic WSN literature also explains why the small room is the hard case. Krishnamachari and Iyengar show that **boundary nodes are "the most likely sites of new errors"** and that small events are the worst case ([preprint](https://ceng.usc.edu/~bkrishna/research/papers/KrishnamachariIyengarBayesianEventDetectionTC03.pdf)). Every scheme assumes faults are independent. With four nodes in one room, a person standing in one zone is a one-node event by geometry, so the whole network is effectively "boundary". One bad neighbour flips any majority, and common-cause effects such as the shared router violate the independence assumption. **Temporal deferral is the only extra lever a four-node network has.** It fails when the event really stays at one node, for example a still person seen only by the nearest link.

## Faults split into local, shared, and legitimate disagreement

For ESP32 CSI nodes, the most useful diagnostic split is whether a cause is **local** to one link or **shared** by all links through the common router, plus a third category: **legitimate local disagreement**, where a person is near only one link. The table combines the literature with the project's own observations, which are marked "project".

| Cause | Signature in the per-window data | Local or shared | How it appears to a lone-dissenter-plus-hold rule | Seen in project data? |
|---|---|---|---|---|
| **Person near one link (legitimate)** | High shift on one node; neighbours flat; may spread when the person moves | Local, *not a fault* | Lone dissenter. Cleared only if the person moves; flagged as a fault if they stay still | Yes. Spot 2: node 2 at 270 vs node 3 at 57 (empty 33–50) |
| **Static-channel drift** (time, temperature, loose antenna) | Empty-room level ramps up over minutes; noise may rise | Mostly local (link-specific multipath), partly shared (room temperature) | Persistent lone dissenter when there is no person, so the rule is correct. Can be wrongly "corroborated" by another node's false positive | Yes. Node 4 empty level 16→36→66→140 over 10 min, noise ×3 |
| **Antenna disconnected or weak** | RSSI far below peers; either noisy or **stuck near zero response** | Local | If the node goes noisy: lone dissenter. If it goes stuck at empty: **never dissents, so it is invisible** and drags fused estimates toward "empty" | Yes. Node 4 in `live1` at −77 dBm vs −26 to −39 dBm, score about 0.01 always |
| **Mixed transmitters** (frames from a second source) | Constant high frame-to-frame variation; bimodal amplitude/RSSI; more than one source MAC | Local (depends on the node's filter and position) | Frequent short lone dissent that fades; looks like noise | Likely. Node 3 frame-to-frame about 0.28 vs 0.04 for the others |
| **AGC gain jitter** | Near-uniform amplitude scale changes; on ESP32 it looks like noise rather than steps ([arXiv 2605.26836](https://arxiv.org/html/2605.26836)) | Local | Transient lone dissent; largely removed by per-frame normalisation (the project's gain normalisation already does this) | Not isolated |
| **Router re-association / RSSI step** | Gap in packets, then a new baseline; RSSI jumps by tens of dB ([RuView #1416](https://github.com/ruvnet/RuView/discussions/1416): about 28 dB) | Shared if the router rebooted, local if one node dropped | Step then plateau: persistent lone dissent, or all nodes jump together (looks like an event) | Not observed |
| **Channel / bandwidth / frame-format change** | CSI length, `cwb`, `sig_mode`, `stbc` change in `rx_ctrl` ([ESP-IDF](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/wifi-driver/wifi-vendor-features.html)) | Shared if the router changed it | All nodes shift together, so the rule sees a "person". Must be caught from metadata, not from scores | Not observed (channel fixed at 1) |
| **Packet-rate change / traffic burst** | Inter-arrival times change; windowed variance changes | Shared if driven by the router | Correlated shift on several nodes | Not measured |
| **Furniture or door moved** | Step on the affected links, then a stable new level with no motion energy; a sofa move took false positives from 9% to 34% ([Anti-Fall](https://arxiv.org/pdf/1507.01057)) | Subset of links | Persistent dissent on 1–2 nodes | Not tested |
| **Fan or moving object** | Persistent periodic variance in an empty room | Local | Persistent lone dissent, so the rule flags a fault (correct for occupancy, wrong as a "node fault") | Not tested |
| **Stuck-at / frozen node** | Zero variance; identical repeated values ([Sharma et al.](https://qed.usc.edu/papers/SharmaGG10.pdf) CONSTANT class) | Local | Dissents only if frozen in a "present" state | Injected (`offline_eval.py` "stuck") |
| **Replay / stale data** | Old content; sequence or timestamp anomalies, or exact repeats | Local | Caught cryptographically if the replay is outside the freshness window; otherwise looks like stuck data | Live attacks: 195 rejected (bad_mac 78, duplicate 39, late 137) |
| **Authenticated lying node** | Valid MAC; values plausible but inconsistent with peers or with its own RSSI | Local | A node that lies "empty" never dissents (silent). A node that lies "present" persists alone and is caught, unless a colluding neighbour corroborates | Injected (`offline_eval.py` "liar") |
| **Shared interference / jamming** | Noise floor up and packet loss on several nodes together | Shared | Several nodes move together, so the rule sees a "person" | Not tested |

The table has three implications for the plan.

**The lone-dissenter rule only sees active, local faults.** Shared causes (router channel change, re-association, interference) move every node together, so they look like an event and need metadata checks. Silent faults (antenna loss leaving a node stuck at empty, a node lying "empty") never dissent. They need a second test that runs in the opposite direction: a node that stays flat while others show a person, together with an RSSI margin check.

**Several causes are indistinguishable from scores alone.** Examples are drift versus a fan, and mixed transmitters versus AGC. Telling them apart needs the metadata the receiver already has or could log: RSSI, frame-to-frame noise, packet count, sequence gaps, source-MAC count, and `rx_ctrl` format fields. This is where an LLM explanation could add value over a two-branch rule. The deterministic tree still needs to be written first, so there is something to compare against.

**The legitimate one-node person is the critical error class.** Flagging a real person as a faulty node is worse than a delayed decision, and still people are exactly the case this hardware already handles worst.

## The project's own data already breaks the simple rule

These are the project's own measurements: one room, one person, four XIAO ESP32-S3 boards, a fixed channel 1 on a home router, a 2-second window per node, "shift" measured against an empty-room reference, and a logistic score centred at 2× the empty-room median. Counts below are 2-second windows, which overlap in time and are not independent episodes, so they illustrate failure modes rather than estimate rates.

**`placement1` (RuView firmware).** Nodes 1 and 2 returned to the empty level (11–26 ×1000) every time the person left, and rose 2–10× when the person was present, including when the person stood still. This is the clean case. Localisation also produced natural disagreement: spot 2 was seen strongly by node 2 (270) and barely by node 3 (57 against an empty level of 33–50).

Applying the rule "a lone node with p > 0.5, then look 3 windows (6 s) ahead" gives:

| Outcome when a real person caused the lone reading | Windows | Rule verdict |
|---|---|---|
| Another node later agreed (corroborated) | 23 | Not a fault (correct) |
| No other node agreed (persists alone) | 7 | Fault (wrong) |

So **7 of 30 real-person lone windows (about 23%) would have been labelled a node fault**. This is the Krishnamachari "boundary" failure appearing in a real room.

**`interleave1`.** Node 4 drifted upward (empty level 16 → 36 → 66 → 140 over about 10 minutes) and its frame-to-frame noise tripled in an empty room, which suggests a loose antenna. Node 3 showed a constant high frame-to-frame value, which suggests frames from a second transmitter. Of 87 lone-dissent windows, mostly from node 4 with nobody present:

| Outcome | Windows | Rule verdict |
|---|---|---|
| Persisted alone | 47 | Fault (correct) |
| "Corroborated" because another node gave a **false positive** | 21 | Not a fault (wrong) |
| Real person present, lone reading persisted | 7 | Fault (wrong) |

The "corroborated" check therefore inherits every false positive in the network. With four noisy nodes, chance corroboration within 6 s is common.

**`live1` (signed firmware).** All 296 signed events verified, and all 195 live attacks were rejected. Node 4 had lost its antenna connector (−77 dBm against −26 to −39 dBm for the others) but kept sending correctly signed packets. Its score stayed at about 0.01, it never disagreed with anyone, and it pulled mean fusion toward "empty". Node 3 was a lone dissenter in 40 windows:

| Outcome | Windows |
|---|---|
| Real person, corroborated | 14 |
| No person, reading faded (transient noise) | 20 |

Policy C (mean fusion) found the still person at the laptop in **23 of 31 windows**, with **2 false alarms in 132 empty windows**. It missed a still person at spot 2 and missed walking. Excluding nodes whose calibrated router RSSI was below −70 dBm raised occupied recall from **0.24 to 0.37**, but false alarms rose to **20/132**. Policy D (minimum usable nodes plus leave-one-out abstention) showed no clear advantage. The authentication layer is solid, but it cannot see a node that is signed, fresh, and physically broken. That is precisely the gap the diagnosis layer is meant to fill.

These results reframe the plan. Within 6 s the hold rule both clears real faults and condemns real people, and it cannot see silent faults. A cause-aware layer is therefore needed. Whether that layer should be an LLM or a 30-line decision tree over RSSI, noise, drift slope and lookahead is the experimental question. These results also show the evidence the layer would need:

- RSSI below −70 dBm marks the antenna-less node.
- A rising empty-room baseline plus tripled noise marks the drifting node.
- A constant high frame-to-frame value marks the probable mixed transmitter.
- Spot-2 geometry explains node 3's legitimate silence.

## Pros and cons of the direction

**For it:**

- **The gap is real but narrow.** The searches found no LLM cause-attribution study for CSI sensing nodes, and the closest work (CSI-Agent, the Wi-Fi network fault benchmark, Guo et al.'s non-LLM deferral) each leaves out a different piece.
- **It reuses what the project already has.** There are labelled sessions, `offline_eval.py` fault injection (liar, stuck, dropout), and signed events with per-node scores. There are also naturally occurring faults: a drifting node, an antenna-less node and a probable mixed transmitter. These are not simulations, and most papers on the topic lack them.
- **It builds on the security work instead of abandoning it.** Authenticated, chain-verified inputs mean the LLM reasons over provenance it can trust. The authenticated liar becomes a named diagnostic class, the case where the WSN literature says correlation tests fail ([Illiano & Lupu](https://spiral.imperial.ac.uk/entities/publication/5ab44d91-c262-4a52-b844-c47bd26a303e)).
- **The output is useful to an operator.** "Node 4's RSSI is −77 dBm, 40 dB below its peers, and its response is flat while three nodes see a person, so the antenna is probably disconnected" is actionable in a way a fault flag is not.
- **A negative result still publishes.** Showing that an LLM adds nothing over rules is consistent with the literature and still informative.

**Against it:**

- **The LLM's added value is unproven and may be zero.** Prompted detection is weak (SigLLM), fault classification over-diagnoses (Hitachi precision about 0.47, fault bias), and agentic root-cause analysis hallucinates data interpretation (Kim et al.). A hand-written decision tree over the same fields is the baseline most likely to win, and the project has to build it anyway.
- **Deferral has a built-in failure case.** A still person seen by only one link stays a lone dissenter forever. The project measured this at 7 of 30 real-person lone windows in `placement1`, and still-person sensing is already the hardware's weakest point.
- **The network is too small.** With four nodes, one bad node is 25% of the network, above the roughly 10% fault rates where the classic schemes work well ([Krishnamachari & Iyengar](https://ceng.usc.edu/~bkrishna/research/papers/KrishnamachariIyengarBayesianEventDetectionTC03.pdf)). Shared-router causes break the independence assumption.
- **Ground truth for cause is thin.** Real faults were observed, not controlled. The node 3 mixed-transmitter explanation is a hypothesis, and node 4's drift cause is suspected rather than confirmed.
- **The Seed cannot run the LLM.** The Seed is a Pi Zero 2 W–class hub. Even a Pi 5 decodes a 3B model at only about **4.6–4.9 tokens/s** ([Geerling benchmarks](https://github.com/geerlingguy/ai-benchmarks)), so the LLM must run on the laptop or in the cloud, and only on flagged episodes.
- **Adversarial risk.** A compromised node that sends persuasive metadata exploits the authority-inversion weakness ([arXiv 2605.23938](https://arxiv.org/html/2605.23938v1)). A deferral rule also gives a two-node attacker a script: inject at one node, then corroborate it from the other.
- **The sensing underneath is fragile.** ESP32-S2 activity accuracy has been reported to fall by **52.57% relative within 10 minutes** ([Matey-Sanz et al., IPIN 2023](https://repositorium.uminho.pt/server/api/core/bitstreams/133497d4-c128-4f86-8e05-d0eb8893ad78/content)). A fault diagnoser can end up "diagnosing" ordinary drift.

On balance the direction is worth taking if the question is "what does an LLM add over rules", and not worth taking if it is "an LLM detects faulty nodes".

## A credible demo by tomorrow, and what it cannot show

A demonstration with a report and slides is feasible by tomorrow from the data already collected. The LLM can be called through the Claude Code CLI in print mode (`claude -p`), which needs no API key, at a few dozen to a few hundred calls. The receiver does not need to move to the Seed for an offline evaluation. The demo should show the pipeline, show the baseline comparison, and report the failure cases honestly. It should not claim an accuracy result.

**Tonight's minimal evaluation**, in order of priority:

**1. Build an episode set.** An episode is a contiguous run of lone-dissent windows on one node, plus the next k windows (k = 3, 6 s; also report k = 1 and k = 5 to show the delay trade-off). Use `placement1`, `interleave1`, `test1` and `live1`. Add a second, **inverse-dissent** detector: a node that stays flat while at least 2 others exceed 0.5, or whose RSSI margin falls below −70 dBm. Without it, the antenna-less node never enters the evaluation.

**2. Label every episode with a ground-truth cause.** The labels come from the keypress labels and known conditions:

- real localised person
- transient noise (fades with no person)
- persistent node fault (node 4 drift in `interleave1`, antenna-less node 4 in `live1`)
- probable mixed transmitter (node 3; label as "suspected", or exclude from scoring)

**3. Add seeded injected faults on copies of the data,** one node at a time and at random onsets:

- the existing liar, stuck and dropout injections
- a linear drift ramp
- a noise burst
- stuck-at-empty, which emulates antenna loss through an RSSI drop and a flat score
- replay with fresh sequence numbers, so the integrity layer alone cannot trivially catch it

Three sessions × four nodes × about seven fault types × a few seeds gives roughly **100–300 injected episodes**. That is enough for 95% intervals of about ±6–10 points on rates, and not enough for fine comparisons between cause classes (a planning estimate, not a cited figure). Report real-person episodes separately, because there are only a few dozen.

**4. Run three baselines on the identical episodes:**

| Baseline | What it does |
|---|---|
| B0 | Instant majority vote |
| B2 | The hold rule plus a hand-written cause tree (RSSI below −70 dBm or a flat response: antenna/silent; empty-level slope: drift; frame-to-frame noise above 3× peers: interference / mixed transmitter; zero variance: stuck; sequence or timestamp anomaly: replay; neighbours rise within k windows: real person; otherwise: unknown) |
| B3 | A per-node CUSUM with a neighbour gate, about 20 lines |

B2 is the comparison that matters.

**5. Run the LLM system S.** S is the B2 detector plus the LLM explainer. The prompt has these properties:

- It gives the k+1 windows of all four nodes as a compact table: shift, p, frame-to-frame noise, RSSI, packet count, sequence gaps, verification status, and empty-level trend.
- It asks for JSON with one label from a closed set or "unknown", the evidence fields cited, and a confidence.
- It is frozen on `placement1`, with only `interleave1`, `test1` and `live1` scored (`offline_eval.py` already supports `--dev`/`--test`).

To avoid leakage, strip session names, fault-type strings, label text and file names from the prompt, and shuffle the node IDs per episode. The CLI may not expose sampling controls, so run each episode three times, report agreement, and record the model ID and date.

**6. Score everything.** Report:

- fault-detection recall and false alarms, with **real-person-labelled-as-fault reported separately** as the critical error
- detection delay in windows
- cause accuracy on definite answers and a confusion matrix
- abstention rate and error on answered episodes (selective risk)
- an unsupported-claim rate: cited numbers or fields that are absent from, or contradict, the input, checked automatically
- tokens and latency per call

Use McNemar's test on paired per-episode correctness for S versus B2, and pre-state the null as "S = B2".

**For the presentation, pick qualitative examples at random with a fixed seed.** Show one of each: an LLM explanation that is correct where B2 also succeeds, one where it adds information, and one where it confidently hallucinates. The three most persuasive slides are already in hand: the 7/30 condemned-person result, the 21 false "corroborations", and the antenna-less node that never dissented. They motivate the problem without any LLM result.

**What tonight cannot establish:**

- Generalisation beyond one room, one person and one router.
- Behaviour under physical faults, since the injected faults are only emulated.
- Any statistically meaningful cause-class comparison.
- Whether the LLM beats B2 at all.

Overlapping windows inflate n, so confidence intervals must be counted over episodes.

**The full study adds:**

- at least 3 rooms and at least 5 days each, covering day and night, to control the time-of-day confound reported in [RuView #1440](https://github.com/ruvnet/RuView/issues/1440)
- at least 5 participants
- a scripted protocol: stand near node k for T seconds, then walk to the centre, which produces known single-node-first episodes
- physical faults: antenna removed, node rotated or moved, fan or microwave interference, router reboot or re-association, brown-out, a second transmitter
- live authenticated liars and a colluding-pair attacker
- a local 7–8B model on the M1 Pro alongside the cloud model
- logged `rx_ctrl` and source-MAC fields
- two raters scoring explanation quality, with Cohen's kappa
- a few hundred paired episodes, enough to detect a 10-point gain in cause accuracy (an estimate to be confirmed by a proper power calculation)

## Conclusion

The defensible contribution is no longer "detect faulty nodes", which the WSN literature solved for large, dense networks and which LLMs do worse than rules. It is a measurement of where spatial-temporal corroboration breaks in a tiny, authenticated CSI network and whether language-level cause attribution repairs any of those breaks. The project's own data already shows three breaks: real localised people condemned, faults cleared by coincidental false positives, and silent faults that never dissent. These are more interesting than the originally imagined fault-detection result, because they hold whichever way the LLM comparison comes out.

The architectural lesson from prior work points the same way. The signed, deterministic layer should decide whether and when to hold a reading, using metadata such as RSSI margin, drift slope, frame-to-frame noise and freshness. The LLM should only be asked "which of these named causes, citing which fields, or unknown". If the LLM cannot beat the hand-written tree on that narrow question tonight, the honest presentation is that the corroboration rule and its metadata carry the system, and that the LLM's role is limited to producing readable explanations.
