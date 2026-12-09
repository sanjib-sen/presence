# LLMs and LLM Agents for Sensor / Time-Series Anomaly Detection, Fault Diagnosis and Root-Cause Explanation

Notes compiled 2026-12-06. Peer-reviewed vs preprint status is marked [PR] / [Preprint]. Items marked "(not verified this session)" come from background knowledge and were not confirmed against a fetched source.

## 1. Zero-shot / prompted LLM anomaly detection on time series vs classical baselines

### Takeaway
Across the best-documented studies, prompted LLMs used directly as time-series anomaly detectors lose to simple statistical baselines such as ARIMA, Matrix Profile and thresholds. They are also expensive and produce many false positives. LLMs do better as forecasters scored on their residuals, or when the data is first decomposed or summarised. Even then, the best result is roughly parity with simple methods, not superiority.

### Cited Findings
- **SigLLM (Alnegheimish et al., "Large language models can be zero-shot anomaly detectors for time series?")** [PR: IEEE DSAA 2024; arXiv May 2024, v3 Oct 2024]. The paper tests two pipelines on 11 datasets: "Prompter" asks the LLM to list anomalous values, and "Detector" uses the LLM to forecast, then flags large residuals. The authors write that state-of-the-art deep learning models perform "30% better than large language models". — [arXiv abs](https://arxiv.org/abs/2405.14755)
- SigLLM average F1 over 11 datasets (Table 5): AER 0.753, LSTM-DT 0.649, **ARIMA 0.582**, **Matrix Profile 0.570**, Anomaly Transformer 0.467, **Moving Average 0.458**, MS Azure 0.243. The LLM pipelines scored **Detector 0.525**, **Prompter (Mistral-7B) 0.223** and **Prompter (GPT-3.5) 0.133**. Detector was about 10.9% below ARIMA and about 14.6% above moving average. It beat ARIMA on only 4 of 11 datasets. Both Prompter variants scored below every baseline on average. — [arXiv HTML v3](https://arxiv.org/html/2405.14755v3)
- SigLLM failure modes. Prompter had many false positives (average precision 0.219) and flagged locally extreme values while missing global outliers. Detector struggled with non-stationary trends because of its limited context window (140). On runs of identical values, especially in the NASA data, GPT returned "repetitive prompt" errors that affected up to 85% of windows in some signals. — [arXiv HTML v3](https://arxiv.org/html/2405.14755v3)
- SigLLM cost and latency. Prompter cost about $834 in total, roughly $1.69 per signal. Detector cost roughly $4.30 per signal on a 5% sample and took about 2x longer than Prompter. Offline runs took 0.5 to 2 hours per signal, about 5 s per window. — [arXiv HTML v3](https://arxiv.org/html/2405.14755v3)
- **"Can LLMs Understand Time Series Anomalies?" (Zhou & Yu)** [Preprint: arXiv Oct 2024, v3 Mar 2025]. The study tests GPT-4o-mini, Gemini-1.5-Flash, Qwen-VL-Chat and InternVL2-76B with 21 prompt variants each on synthetic point, range, frequency and trend anomalies and on Yahoo S5. Its findings:
  - Plots work better than text input.
  - Chain-of-thought prompting steadily *lowers* affinity-F1 across all models and anomaly types.
  - LLMs' performance does not come from arithmetic skill. An intervention that dropped Gemini's 5-digit addition accuracy from 100% to 12% left detection mostly unchanged.
  - Shortening series from 1000 to 300 points improved text-mode performance.
  - The authors write that "we have no evidence that they can understand more subtle real-world anomalies".

  — [arXiv abs](https://arxiv.org/abs/2410.05440); [arXiv HTML v3](https://arxiv.org/html/2410.05440v3)
- In the same paper's out-of-range example, thresholding with expert knowledge gave the best result. Isolation Forest had many false positives but still a higher F1 than the LLMs. — [arXiv HTML v3](https://arxiv.org/html/2410.05440v3)
- **Park et al., "Delving into LLMs for Effective Time-Series Anomaly Detection"** [PR: NeurIPS 2025 main track]. The authors state that earlier LLM approaches to time-series anomaly detection "often perform[ed] worse than even simple methods". They name two core weaknesses: modelling temporal dynamics and localising anomalies. Their fix combines statistical decomposition with index-aware prompting. It gives up to +66.6% F1 over 21 prior prompting strategies on the AnomLLM benchmark. They also compare against 16 non-LLM baselines on TSB-AD and highlight cases where contextual reasoning helps. I did not retrieve their TSB-AD numbers. — [NeurIPS 2025 abstract](https://papers.neurips.cc/paper_files/paper/2025/hash/950a34c7b107111570077078e1b5b8ef-Abstract-Conference.html)
- **TSB-AD (Liu & Paparrizos)** [PR: NeurIPS 2024 Datasets & Benchmarks]. The benchmark covers 35 detectors and finds that "simpler architectures and statistical methods often yield better performance". Foundation models are "promising" but carry a data-contamination caveat. — [search summary of TSB-AD/related papers](https://neurips.cc/virtual/2024/poster/97690)
- A 2026 preprint reports that a simple statistical pipeline with LLM-*generated features* reaches 0.529 VUS-PR on TSB-AD-U. That is above the best neural (0.45) and statistical (0.44) leaderboard entries and within 0.06 of the best pretrained foundation model. This points to the LLM as a feature designer rather than a detector. [Preprint, unreviewed] — [arXiv 2609.21801](https://arxiv.org/pdf/2609.21801)
- **Tan et al., "Are Language Models Actually Useful for Time Series Forecasting?"** [PR: NeurIPS 2024 Spotlight]. Removing the LLM from three popular LLM-based forecasters, or replacing it with a basic attention layer, "does not degrade" results and often improves them. Pretrained LLMs do no better than models trained from scratch, do not help in few-shot settings, and need orders of magnitude more compute. This is relevant because forecasting-based LLM anomaly detection depends on forecasting quality. — [NeurIPS proceedings](https://proceedings.neurips.cc/paper_files/paper/2024/hash/6ed5bf446f59e2c6646d23058c86424b-Abstract.html); [arXiv](https://arxiv.org/abs/2406.16964)
- LLMTime (Gruver et al., NeurIPS 2023) introduced zero-shot forecasting by tokenising digit strings. SigLLM's Detector is built on this idea. (not verified this session) — [arXiv 2310.07820](https://arxiv.org/abs/2310.07820)

### Inferences
- For a 3-4 node Wi-Fi sensing system, detecting that one node is abnormal should be done by classical statistics: per-node z-scores or robust MAD, cross-node residuals, and change-point tests. Using an LLM as the detector is unlikely to beat these and would add false positives. The defensible role for the LLM is *explaining* or *triaging* an anomaly that a statistical layer has already flagged.
- Raw numeric windows in the prompt are the worst-performing representation. Decomposed or summarised features are the most promising.
- Chain-of-thought should not be assumed to help numeric pattern judgement. One study found it hurts.

### Gaps
- I did not retrieve the TSB-AD tables showing exactly where LLM methods rank, or Park et al.'s TSB-AD numbers.
- AnomalyLLM (knowledge-distillation approach) was not reviewed in this session.
- I found no study on Wi-Fi CSI or RSSI-type sensing anomalies with LLMs.

## 2. LLM agents for root-cause analysis (AIOps) and industrial fault diagnosis

### Takeaway
On realistic, telemetry-heavy RCA benchmarks, LLM agents are weak. OpenRCA's best original result was about 11% exact-match accuracy, and the dominant failures are hallucinated data interpretation and incomplete exploration. Industrial deployments that report high accuracy (about 0.77) depend heavily on curated handlers, historical incidents and retrieval. Fault-classification studies on sensor data show high recall but low precision, meaning the models over-diagnose faults.

### Cited Findings
- **OpenRCA (Xu et al.)** [PR: ICLR 2025]. The benchmark has 335 failure cases from three enterprise systems, with logs, metrics and traces. A case counts as correct only if all predicted root-cause elements match the ground truth: component, time and reason. **Claude 3.5 Sonnet with the paper's RCA-agent reached 11.34%**. Without the agent, the paper reports about 5.37% with oracle KPIs and about 3.88% with sampled telemetry; these two figures come via secondary coverage. — [ICLR 2025 poster](https://iclr.cc/virtual/2025/poster/32093); [mlanthology](https://mlanthology.org/iclr/2025/xu2025iclr-openrca); [36kr coverage](https://www.36kr.com/p/3261133011681417)
- A self-reported leaderboard entry lists Claude Opus 4.6 at 0.349 on OpenRCA. It is a single, unverified entry. — [llm-stats](https://llm-stats.com/benchmarks/openrca)
- **"Why Do AI Agents Systematically Fail at Cloud Root Cause Analysis?" (Kim et al.)** [Preprint, Feb/Mar 2026]. The authors made 1,675 agent runs on OpenRCA across 5 LLMs and defined 12 pitfall types. The most prevalent are **"hallucinated data interpretation and incomplete exploration"**. These persist across all capability tiers, which the authors attribute to the agent architecture rather than the model. Prompt engineering did not fix them. Richer inter-agent communication cut communication failures by up to 15 percentage points. — [arXiv 2602.09937](https://arxiv.org/abs/2602.09937)
- **RCACopilot (Microsoft; Chen et al.)**. The system was evaluated on a year of real Microsoft cloud incidents and reached **RCA accuracy up to 0.766**. It relies on predefined incident handlers that collect diagnostic data, plus retrieval of historical incidents, and was integrated only with GPT models. Its capability is limited when monitors miss an incident or no handler exists. Venue: EuroSys 2024 (not verified this session). — [arXiv 2305.15778](https://arxiv.org/abs/2305.15778v1); [MSR page](https://www.microsoft.com/en-us/research/publication/automatic-root-cause-analysis-via-large-language-models-for-cloud-incidents)
- **RCAgent (Alibaba Cloud)** is a tool-augmented autonomous agent on an internally deployed LLM. It reports consistent superiority over ReAct on root cause, solution, evidence and responsibility prediction, by automated metrics and human evaluation. I did not obtain a single headline accuracy. Venue: CIKM 2024 (not verified this session). — [arXiv 2310.16340](https://arxiv.org/pdf/2310.16340)
- **Hitachi "Exploring LLM-based Frameworks for Fault Diagnosis"** [Preprint, Sep 2025]. The study used GPT-4.1-nano and GPT-4o on simulated multi-sensor HVAC-style data. — [arXiv 2509.23113](https://arxiv.org/html/2509.23113v1)
  - **Detection:** the best LLM configuration (statistics input plus statistics reference) reached F1 0.84 (P 0.73, R 0.99). The **rule-based baseline got F1 0.85**, so there was no gain over rules.
  - **Fault classification:** GPT-4o reached F1 about 0.58-0.59 with precision about 0.46-0.49. GPT-4.1-nano with multiple LLMs had precision 0.28-0.29.
  - **Failure modes:** false positives from statistical over-reliance and missing domain or causal context. For example, an airflow spike during expected peak demand was flagged as a fault. Recall consistently exceeded precision. During continual learning the models showed a persistent "fault bias", predicting faults in fault-free periods.
  - **Not measured:** explanations were not formally evaluated, and cost and latency were not measured.
- Other industrial work found in search but not read in detail:
  - FD-LLM: multi-class fault classification with 4 open LLMs. — [arXiv 2412.01218](https://arxiv.org/html/2412.01218v1)
  - PRO-AID (2024): constrains LLM output to curb hallucination; tested on a faulty sensor in a molten-sodium facility. — [arXiv 2402.06695](https://arxiv.org/pdf/2402.06695)
  - S2S-FDD (2026): converts signals into natural-language trend and deviation summaries for zero-shot diagnosis. — [arXiv 2603.08048](https://arxiv.org/html/2603.08048)
  - FailureSensorIQ: reported as a benchmark on which large and small LLMs perform poorly, according to a secondary citation. — [arXiv 2607.24824](https://arxiv.org/pdf/2607.24824)

### Inferences
- The proposed diagnosis task chooses among five classes: person present, interference, stale data, hardware fault, compromised node. Evidence predicts two LLM tendencies: over-attributing to fault-type causes, and hallucinating interpretations of numbers it did not compute. A closed label set, required evidence fields and an "uncertain" option are essential.
- High-accuracy industrial RCA systems succeed through deterministic handlers and data collection plus retrieval, with the LLM summarising on top. The analogue here is deterministic checks for each hypothesis, with the LLM integrating and explaining their results. Example checks:
  - timestamp age or sequence gaps → stale data
  - cross-node correlation of a disturbance → interference vs local person
  - sensor saturation or constant values → hardware fault
  - inconsistency with neighbours or with physical plausibility → compromise
- Exact-match accuracy is the honest metric. Partial-credit or LLM-judge metrics inflate apparent performance.

### Gaps
- I did not get the per-model OpenRCA table or the frequency of each of Kim et al.'s 12 pitfalls.
- I did not find RCA work in which a "compromised or adversarial sensor" is a candidate cause alongside benign faults. Adversarial attribution appears understudied.

## 3. LLMs reasoning over IoT / physical sensor data

### Takeaway
Demonstrations on real sensor data exist: activity recognition, occupancy and dementia screening, mostly at about 70-80% accuracy with GPT-class models. Almost all are preprints, use small datasets, and often lack strong trained baselines. Summarising traces before reasoning consistently helps.

### Cited Findings
- **Penetrative AI (Xu, Han, Yang, Li, Srivastava)** [PR: Findings of ACL 2024, pp. 7324-7341; the author version also cites HotMobile 2024]. The paper explores LLMs comprehending the physical world at two levels: textual signals and raw digital signals. — [ACL Anthology](https://aclanthology.org/2024.findings-acl.437); [arXiv 2310.09605](https://arxiv.org/abs/2310.09605v3)
- **HARGPT (Ji, Zheng, Wu)** [Preprint, Mar 2024]. Fed raw IMU data, GPT-4 achieved an average of about **80% accuracy** for zero-shot human activity recognition on unseen data from two public datasets. — [arXiv 2403.02727](https://arxiv.org/pdf/2403.02727)
- **LLMSense (Ouyang & Srivastava, UCLA)** [Preprint, Mar 2024]. The study ran LLaMA2-13B, LLaMA2-70B and GPT-3.5 zero-shot on two tasks, with five runs per sample. — [arXiv 2403.19857](https://arxiv.org/html/2403.19857v1)
  - **Tasks:** dementia diagnosis (16 elders over 4 weeks) and occupancy tracking (80 office days).
  - **Accuracy:** GPT-3.5 reached 76% on dementia and 72.08% on occupancy. Selective history inclusion raised occupancy to 87.5%. The abstract claims ">80%", but the body does not show this for dementia. Trained baselines are described as "comparable" without numbers.
  - **Summarisation:** summarising long traces before reasoning (2-4 weeks of traces exceed 5k tokens) improved accuracy and consistency. Adding more raw history sometimes hurt because it added noise.
  - **Deployment:** cloud GPT-3.5 gave lower latency and higher accuracy than edge LLaMA2-13B. A hybrid that summarises at the edge and reasons in the cloud trades accuracy against privacy.
- **SensorLLM (Li et al.)** [Preprint, arXiv 2410.10624, several versions]. It aligns motion-sensor data with a frozen LLM using channel tokens and auto-generated trend descriptions, and reports HAR performance on par with or better than state-of-the-art models. — [arXiv 2410.10624](https://arxiv.org/html/2410.10624v4)
- **IoT-LLM** [Preprint, arXiv 2410.02429]. It adds IoT-specific preprocessing, retrieval augmentation and chain-of-thought, and reports a 49.4% average improvement for GPT-4o-mini over previous methods across five IoT tasks. — [arXiv 2410.02429](https://arxiv.org/html/2410.02429v4)

### Inferences
- The strongest pattern in this literature is to preprocess or summarise first and then reason. That supports feeding interval summaries rather than raw CSI.
- No reviewed work explains anomalies across multiple Wi-Fi sensing nodes. The proposed project would be novel but lacks a direct precedent to benchmark against.

### Gaps
- I did not find a peer-reviewed smart-home anomaly-explanation study with quantitative ground truth.
- I did not retrieve zero-shot GPT-4 HAR numbers from SensorLLM or IoT-LLM.

## 4. Numeric reasoning limits and good practice (summaries, tools, structured output, abstention)

### Takeaway
Evidence consistently favours summarised statistical features over raw numeric tables. Shorter inputs help. CoT does not reliably help numeric pattern detection. Detection accuracy appears to be driven by pattern perception, not arithmetic, so precise computations should be offloaded to code or tools.

### Cited Findings
- Hitachi study: "LLM systems perform most effectively when provided with summarized statistical inputs." Raw-only inputs were consistently lowest (raw/raw F1 0.79, accuracy 0.67, versus F1 0.84 with statistics). — [arXiv 2509.23113](https://arxiv.org/html/2509.23113v1)
- Zhou & Yu: plots beat text, shortening series from 1000 to 300 points improved text performance, CoT reduced F1, and arithmetic ability was not the driver. — [arXiv 2410.05440](https://arxiv.org/html/2410.05440v3)
- LLMSense: summarisation before reasoning improved accuracy and reduced uncertainty. — [arXiv 2403.19857](https://arxiv.org/html/2403.19857v1)
- Park et al.: statistical decomposition plus index-aware prompting gave up to +66.6% F1. This means explicit index labels fix localisation errors. — [NeurIPS 2025](https://papers.neurips.cc/paper_files/paper/2025/hash/950a34c7b107111570077078e1b5b8ef-Abstract-Conference.html)
- SigLLM: GPT failed on repeated identical values with "repetitive prompt" errors. This failure mode is relevant to "stale data", where a node keeps sending the same value. — [arXiv 2405.14755v3](https://arxiv.org/html/2405.14755v3)
- OpenRCA failure analysis: hallucinated data interpretation is the top pitfall. — [arXiv 2602.09937](https://arxiv.org/abs/2602.09937)
- PRO-AID constrains output format to reduce hallucination. — [arXiv 2402.06695](https://arxiv.org/pdf/2402.06695)

### Inferences
- Recommended design for the proposed system:
  1. Compute per-node statistics and cross-node comparisons in code, then pass them as a compact labelled table. Precomputed features include delta from baseline, z-score, correlation with other nodes, data age and sequence gaps, variance collapse, and signature or integrity checks.
  2. Force structured JSON output: one label from the closed set plus "unknown", the evidence fields cited, and a confidence value.
  3. Validate that cited evidence values actually exist in the input, as a faithfulness check.
  4. Allow abstention.
- Identical repeated values (stale data) should be detected deterministically, not left to the LLM.

### Gaps
- I found no study directly measuring calibration or abstention quality of LLM explanations on sensor anomalies.

## 5. How papers evaluate explanation / root-cause correctness

### Takeaway
The credible approach is ground-truth labelled or injected faults scored by exact match on a closed set, as in OpenRCA. Many sensor and industrial papers use only anecdotal examples, and industrial RCA work also relies on human ratings. Faithfulness of the stated reasoning is rarely measured.

### Cited Findings
- OpenRCA scores a case correct only if every predicted element (component, time, reason) matches the ground truth. It reports average accuracy over cases. — [36kr summary of OpenRCA](https://www.36kr.com/p/3261133011681417); [ICLR 2025](https://iclr.cc/virtual/2025/poster/32093)
- RCAgent combines automated metrics with human evaluation of root cause, solution, evidence and responsibility. — [arXiv 2310.16340](https://arxiv.org/pdf/2310.16340)
- The network-domain RCACopilot (IEEE ICC 2025) proposes evaluating with semantic similarity plus classification scores. — [arXiv 2507.03224](https://arxiv.org/pdf/2507.03224)
- The Hitachi framework did not formally evaluate explanations, only presenting anecdotal true-positive and false-positive examples. — [arXiv 2509.23113](https://arxiv.org/html/2509.23113v1)
- Kim et al. use process-level failure taxonomies over agent trajectories, labelling *why* the agent failed rather than only whether it did. — [arXiv 2602.09937](https://arxiv.org/abs/2602.09937)

### Inferences
- For the proposed project, inject each cause class under controlled conditions:
  - a person standing near node X
  - a nearby interfering transmitter
  - replayed or frozen frames (stale data)
  - unplugged or degraded antenna (hardware fault)
  - spoofed or manipulated reports (compromised node)
- Then score exact-match cause accuracy, a confusion matrix, abstention rate, and an evidence-faithfulness rate. Compare against a hand-written rule-based classifier over the same features. That baseline is the comparison prior work suggests is hardest to beat.

### Gaps
- I found no standardised metric for explanation faithfulness in sensor RCA.

## 6. Cost / latency of local small LLMs (laptop vs Raspberry Pi)

### Takeaway
On a Raspberry Pi 5 CPU, a 3B model decodes at about 4.6-4.9 tokens/s and a 7-8B Q4 model at roughly 1-3 tokens/s. A 200-token structured explanation therefore takes about 40 s on a 3B model and minutes on a 7-8B model. Laptop and Apple-silicon GPUs are about 10x faster (around 40-60 tokens/s for 3B). Cloud APIs are cheap per call but cost dollars per signal at the scale of streaming time-series detection.

### Cited Findings
- Jeff Geerling's benchmarks for Llama 3.2 3B (quantisation not stated): — [geerlingguy/ai-benchmarks](https://github.com/geerlingguy/ai-benchmarks)

  | Device | Tokens/s | Peak power |
  |---|---|---|
  | Pi 5 8GB, CPU | 4.61 | 13.9 W |
  | Pi 5 16GB, CPU | 4.88 | 11.9 W |
  | Pi 400, CPU | 1.60 | — |
  | M4 Mac mini | 41.31 | 30.1 W |
  | M1 Max Mac Studio | 59.38 | — |
  | Pi 5 + external AMD GPU (Vulkan) | 40-56 | — |
- Arm's rule of thumb: decode tokens/s ≈ memory bandwidth / bytes read per token. With about 11.8 GB/s measured on a Pi 5, a model that reads 2 GB per token runs at about 6 tokens/s. This implies about 2-3 tokens/s for a Q4 7B model (about 4.5 GB). — [Arm learning path](https://learn.arm.com/learning-paths/cross-platform/llm-decode-roofline/threads-and-size/)
- Other reports:
  - Qwen2.5 3B Q4_K_M on a Pi 5 reached about 5.2 tokens/s. — [Stratosphere docs](https://stratospherelinuxips.readthedocs.io/en/develop/immune/research_rpi_llm_performance.html)
  - A blog estimates 2-5 tokens/s for 3B models and under 1 token/s for 7B models at aggressive quantisation, with llama.cpp 10-20% faster than Ollama. — [tinyweights.dev](https://tinyweights.dev/posts/run-llms-raspberry-pi-5/)
  - One site claims 28 tokens/s for a 3B model and 14 tokens/s for a 7B model on a Pi 5. These figures are implausible given bandwidth limits and should be treated as unreliable. — [specpicks](https://specpicks.com/reviews/raspberry-pi-5-local-llm-llama-cpp-tokens-per-second-2026)
- Cloud LLM cost at time-series scale: SigLLM cost about $1.69 to $4.30 per signal, with offline runs of 0.5-2 h per signal. — [arXiv 2405.14755v3](https://arxiv.org/html/2405.14755v3)
- LLMSense reports that cloud GPT-3.5 had lower latency and higher accuracy than an edge LLaMA2-13B. — [arXiv 2403.19857](https://arxiv.org/html/2403.19857v1)

### Inferences
- If the LLM runs only on flagged events, with a few per hour and about 1-2k input tokens of summaries, a laptop running a 7-8B Q4 model is practical at a few seconds per explanation. A Pi 5 is feasible only with 1-3B models and latencies of tens of seconds, plus slow prompt processing for long inputs. Do not put the LLM in the per-interval detection loop.
- The edge-summarise, cloud-reason split from LLMSense maps directly onto this setup: nodes or a Pi produce summaries, and the laptop or cloud explains.

### Gaps
- I found no primary llama-bench figures for Qwen2.5-7B, Llama 3.1-8B or Phi on a Pi 5, or for prompt-processing (prefill) speed, which dominates when inputs are long summaries.
- I found no published accuracy comparison between small local models (3-8B) and frontier models on sensor anomaly explanation. The Hitachi study (GPT-4.1-nano vs GPT-4o) found the smaller model's fault-classification precision much worse (0.28 vs about 0.47).
