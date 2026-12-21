# RESEARCH_GAPS.md

**This is an automated triage of a literature sample, not a set of findings.** Each claim is the first sentence of an abstract — often background rather than the paper's result, so read the source before running anything. “Corroborating” and “contradicting” mean another abstract's sentences on a shared subject lean for or against it — cross-reading, not replication. Every entry is a starting point someone with a lab, data, or a desk can pick up.

_Regenerated 2026-12-21 by `scripts/hypothesis_engine.py` (stage 8). Format: `RESEARCH_RENDER.md` §3. Ids are permanent: a gap that drops out keeps its id and moves to **Retired ids**; ids are never renumbered._

**Classes:** EMPIRICAL — a measurement nobody has made · METHODOLOGICAL — a procedure nobody has defined.  
**Knowledge states:** `UNDER_STUDY` sources disagree, value provisional · `UNDEFINED` no agreed falsifier · `UNMEASURED` no value.

**To pick one up:** choose a gap, open its source, run the protocol it names, and report the result against the gap id (an issue titled with the id is enough).

## Contents

- [calibration and falsifiability of LLM agents](#calibration-and-falsifiability-of-llm-agents) · `CFA` · 47 open gaps · 5 untested markers
- [hidden variable detection / causal discovery from residuals](#hidden-variable-detection-causal-discovery-from-residuals) · `HVD` · 9 open gaps · 2 untested markers
- [causal states and statistical complexity](#causal-states-and-statistical-complexity) · `CSS` · 1 open gap · 0 untested markers
- [requisite variety and cybernetic regulation](#requisite-variety-and-cybernetic-regulation) · `RVC` · 7 open gaps · 0 untested markers
- [engineering-grade derivation of decision cuts (binary sweep, owner 2026-12-08)](#engineering-grade-derivation-of-decision-cuts-binary-sweep-owner-2026-12-08) · `EGD` · 23 open gaps · 7 untested markers
- [Protocols](#protocols) · [Retired ids](#retired-ids)

## Protocols

Each gap names one. The steps are shared; what differs per gap is the claim, its sources and its record.

<a id="protocol-r"></a>

### Protocol R — Replication split (EMPIRICAL, `UNDER_STUDY`)

**Method:**
1. Read the source and every cross-read source in full, not the abstract.
2. Tabulate per source: data, scale, metric, setting, assumptions.
3. Find the condition that differs between corroborating and contradicting sources.
4. Replicate the source once under its own stated conditions.
5. Replicate again varying only the separating condition.

**Your own data:** rerun the stated method, data or benchmark under the source's own conditions  
**Someone's hands:** the authors of the source and of the cross-read sources  
**Expected deliverable:** A condition table across sources plus one replication under the stated conditions.  
**Falsifier:** The replication under stated conditions fails to reproduce the reported result (claim refuted as stated); or it reproduces and varying the separating condition changes nothing (the split came from the reading, not the world).  
**What it opens:** A separating condition is a hidden-variable candidate for the topic — stake it as a claim. A claim that holds becomes an anchor other claims can be tested against.

<a id="protocol-m"></a>

### Protocol M — Operationalise (METHODOLOGICAL, `UNDEFINED`)

**Method:**
1. List every operational term in the claim.
2. For each, find whether the field has an agreed measurement protocol.
3. Write the claim's falsifier in measured terms.
4. Test the rewritten claim once against existing data.

**Your own data:** operational definitions for each term the claim relies on  
**Someone's hands:** the source's authors; practitioners who measure its key terms  
**Expected deliverable:** An operational definition and a falsifiable restatement — or a documented finding that none exists yet.  
**Falsifier:** A measurable falsifier is written and existing data can evaluate it (gap closes). If no term can be operationalised, the claim stays a marker and that is the recorded result.  
**What it opens:** A falsifiable restatement re-enters the claim tree and is tested like any other claim.

<a id="protocol-h"></a>

### Protocol H — Driver check (EMPIRICAL, `UNMEASURED`)

**Method:**
1. Place the topic's claims and the candidate on one shared time grid.
2. Control for elapsed time.
3. Test on a held-out later window.
4. Look for a mechanism in the literature.

**Your own data:** the candidate series and the claims on one time grid  
**Someone's hands:** researchers who track the candidate quantity  
**Expected deliverable:** A held-out test with time controlled, and a mechanism search.  
**Falsifier:** The association vanishes on the held-out window or after controlling for time.  
**What it opens:** A surviving driver becomes a scoped claim; a vanished one is retracted — logged, never deleted.

<a id="calibration-and-falsifiability-of-llm-agents"></a>

## calibration and falsifiability of LLM agents (`CFA`)

### CFA_019 · EMPIRICAL · `UNDER_STUDY` — TapGuard: Temperature-Calibrated Execute–Confirm–Block Routing for LLM-Powered Mobile Agents

**Gap:** the sample splits on this claim — 6 corroborating / 2 contradicting readings, beta 0.70.

**Question:** does the result in “TapGuard: Temperature-Calibrated Execute–Confirm–Block Routing for LLM-Powered Mobile Agents” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Large language model-powered mobile agents can compose messages, manage files, operate financial applications, and act on content from other applications.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [TapGuard: Temperature-Calibrated Execute–Confirm–Block Routing for LLM-Powered Mobile Agents](https://www.semanticscholar.org/paper/455aff2b876a266a14e412f4d4ff3071da1bb7d3)
- cross-read: [Caging the Agents: A Zero Trust Security Architecture for Autonomous AI in Healthcare](http://arxiv.org/abs/2603.17419v1)
- cross-read: [Hallucination as output-boundary misclassification: a composite abstention architecture for language models](http://arxiv.org/abs/2604.06195v1)
- cross-read: [Hallucination Detection and Confidence Calibration for Large Language Model Outputs: Reproducible Experiments on HaluEval](https://doi.org/10.69987/aimlr.2025.60401)
- cross-read: [Demystifying Multi-Agent Debate: The Role of Confidence and Diversity](https://www.semanticscholar.org/paper/73d2d6732aa4f9e6f7589ce17d07b77201eb340a)
- cross-read: [Hallucination Detection and Confidence Calibration for Large Language Model Outputs: Reproducible Experiments on HaluEval](https://www.semanticscholar.org/paper/5fc6a54544f6b704a9fdcfabfae4ec5d2220c7f7)
- cross-read: [Mitigating Multimodal Hallucination via Phase-wise Self-reward](http://arxiv.org/abs/2604.17982v1)
- … 2 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### CFA_040 · EMPIRICAL · `UNDER_STUDY` — Cryptographically verifiable authorization for autonomous AI agents: a falsifiable hypothesis and proof of con

**Gap:** the sample splits on this claim — 5 corroborating / 2 contradicting readings, beta 0.67, reformulated 2×.

**Question:** does the result in “Cryptographically verifiable authorization for autonomous AI agents: a falsifiable hypothesis and proof of concept” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Autonomous AI agents increasingly execute actions, invoke tools, and operate on protected resources with limited human oversight.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Cryptographically verifiable authorization for autonomous AI agents: a falsifiable hypothesis and proof of concept](https://doi.org/10.3389/fcomp.2026.1966725)
- cross-read: [Cryptographically verifiable authorization for autonomous AI agents: A falsifiable hypothesis and proof-of-concept](http://arxiv.org/abs/2607.21325v2)
- cross-read: [From Calibrated Confidence to Calibrated Reliance: Human-Aware Confidence Communication for AI-Assisted Decision Making](https://doi.org/10.1145/3843742)
- cross-read: [Cryptographically verifiable authorization for autonomous AI agents: A falsifiable hypothesis and proof-of-concept](https://www.semanticscholar.org/paper/42bfa454a0008fa4d9181b287677f76421917c94)
- cross-read: [FinPersona-Bench: A Benchmark for Longitudinal Psychometric Stability of Autonomous Financial Agents](https://www.semanticscholar.org/paper/317d2659a28f8444d297f5020315bcdfc2509ab1)
- cross-read: [EviGraph: Evidence-Guided Autonomous Research Agents](https://www.semanticscholar.org/paper/84171611669441638d18bf3266065b796ed5cd5d)
- cross-read: [Cryptographically verifiable authorization for autonomous AI agents: a falsifiable hypothesis and proof of concept](https://www.semanticscholar.org/paper/42bfa454a0008fa4d9181b287677f76421917c94)
- … 12 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### CFA_041 · EMPIRICAL · `UNDER_STUDY` — Cryptographically verifiable authorization for autonomous AI agents: a falsifiable hypothesis and proof of con

**Gap:** the sample splits on this claim — 5 corroborating / 2 contradicting readings, beta 0.67, reformulated 2×.

**Question:** does the result in “Cryptographically verifiable authorization for autonomous AI agents: a falsifiable hypothesis and proof of concept” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Autonomous AI agents increasingly execute actions, invoke tools, and operate on protected resources with limited human oversight.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Cryptographically verifiable authorization for autonomous AI agents: a falsifiable hypothesis and proof of concept](https://www.semanticscholar.org/paper/42bfa454a0008fa4d9181b287677f76421917c94)
- cross-read: [Cryptographically verifiable authorization for autonomous AI agents: A falsifiable hypothesis and proof-of-concept](http://arxiv.org/abs/2607.21325v2)
- cross-read: [From Calibrated Confidence to Calibrated Reliance: Human-Aware Confidence Communication for AI-Assisted Decision Making](https://doi.org/10.1145/3843742)
- cross-read: [FinPersona-Bench: A Benchmark for Longitudinal Psychometric Stability of Autonomous Financial Agents](https://www.semanticscholar.org/paper/317d2659a28f8444d297f5020315bcdfc2509ab1)
- cross-read: [EviGraph: Evidence-Guided Autonomous Research Agents](https://www.semanticscholar.org/paper/84171611669441638d18bf3266065b796ed5cd5d)
- cross-read: [Cryptographically verifiable authorization for autonomous AI agents: a falsifiable hypothesis and proof of concept](https://doi.org/10.3389/fcomp.2026.1966725)
- cross-read: [Caging the Agents: A Zero Trust Security Architecture for Autonomous AI in Healthcare](http://arxiv.org/abs/2603.17419v1)
- … 11 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### CFA_054 · EMPIRICAL · `UNDER_STUDY` — Cryptographically verifiable authorization for autonomous AI agents: a falsifiable hypothesis and proof of con

**Gap:** the sample splits on this claim — 5 corroborating / 2 contradicting readings, beta 0.67, reformulated 2×.

**Question:** does the result in “Cryptographically verifiable authorization for autonomous AI agents: a falsifiable hypothesis and proof of concept” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Autonomous AI agents increasingly execute actions, invoke tools, and operate on protected resources with limited human oversight.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Cryptographically verifiable authorization for autonomous AI agents: a falsifiable hypothesis and proof of concept](http://arxiv.org/abs/2607.21325v3)
- cross-read: [Cryptographically verifiable authorization for autonomous AI agents: A falsifiable hypothesis and proof-of-concept](http://arxiv.org/abs/2607.21325v2)
- cross-read: [Cryptographically verifiable authorization for autonomous AI agents: A falsifiable hypothesis and proof-of-concept](https://www.semanticscholar.org/paper/42bfa454a0008fa4d9181b287677f76421917c94)
- cross-read: [FinPersona-Bench: A Benchmark for Longitudinal Psychometric Stability of Autonomous Financial Agents](https://www.semanticscholar.org/paper/317d2659a28f8444d297f5020315bcdfc2509ab1)
- cross-read: [EviGraph: Evidence-Guided Autonomous Research Agents](https://www.semanticscholar.org/paper/84171611669441638d18bf3266065b796ed5cd5d)
- cross-read: [Cryptographically verifiable authorization for autonomous AI agents: a falsifiable hypothesis and proof of concept](https://www.semanticscholar.org/paper/42bfa454a0008fa4d9181b287677f76421917c94)
- cross-read: [Cryptographically verifiable authorization for autonomous AI agents: a falsifiable hypothesis and proof of concept](https://doi.org/10.3389/fcomp.2026.1966725)
- … 12 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### CFA_039 · EMPIRICAL · `UNDER_STUDY` — MICE for CATs: Model-Internal Confidence Estimation for Calibrating Agents with Tools

**Gap:** the sample splits on this claim — 4 corroborating / 2 contradicting readings, beta 0.62.

**Question:** does the result in “MICE for CATs: Model-Internal Confidence Estimation for Calibrating Agents with Tools” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Tool-using agents that act in the world need to be both useful and safe.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [MICE for CATs: Model-Internal Confidence Estimation for Calibrating Agents with Tools](https://www.semanticscholar.org/paper/4f9ea82e5eccb871f3fc2907485d0e087044b2e3)
- cross-read: [An Explainable Agentic AI Framework for Uncertainty-Aware and Abstention-Enabled Acute Ischemic Stroke Imaging Decisions](http://arxiv.org/abs/2601.01008v1)
- cross-read: [TapGuard: Temperature-Calibrated Execute–Confirm–Block Routing for LLM-Powered Mobile Agents](https://www.semanticscholar.org/paper/455aff2b876a266a14e412f4d4ff3071da1bb7d3)
- cross-read: [Confidence and Calibration of Activation Oracles for Reliable Interpretation of Language Model Internals](http://arxiv.org/abs/2605.26045v3)
- cross-read: [Agentic Confidence Calibration](http://arxiv.org/abs/2601.15778v1)
- cross-read: [Planning Falsifiable Confirmatory Research](https://doi.org/10.31234/osf.io/pu2xy)
- cross-read: [Safer On-Premise Medical AI: A Hybrid Framework for Hallucination Detection in Local LLMs](https://www.semanticscholar.org/paper/5832716185ac71ef543ed2fd51f4c8ffd4951457)

**Run:** [Protocol R — Replication split](#protocol-r)

### CFA_021 · EMPIRICAL · `UNDER_STUDY` — Calibrated Per-Carrier Confidence and Certified Pruning for Gaussian-Splat Assets

**Gap:** the sample splits on this claim — 3 corroborating / 2 contradicting readings, beta 0.57, reformulated 2×.

**Question:** does the result in “Calibrated Per-Carrier Confidence and Certified Pruning for Gaussian-Splat Assets” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** A 3D Gaussian-splatting asset ships millions of primitives, each carrying a per-primitive confidence — a view count, an opacity — that downstream pruning, streaming, and level-of-detail decisions consume as if it meant something.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Calibrated Per-Carrier Confidence and Certified Pruning for Gaussian-Splat Assets](https://doi.org/10.31224/7689)
- cross-read: [Learning From Failure: Integrating Negative Examples when Fine-tuning Large Language Models as Agents](http://arxiv.org/abs/2402.11651v2)
- cross-read: [Agents: An Open-source Framework for Autonomous Language Agents](http://arxiv.org/abs/2309.07870v3)
- cross-read: [Calibrating the Confidence of Large Language Models by Eliciting Fidelity](http://arxiv.org/abs/2404.02655v2)
- cross-read: [Agentic Confidence Calibration](http://arxiv.org/abs/2601.15778v1)
- cross-read: [Retrospex: Language Agent Meets Offline Reinforcement Learning Critic](http://arxiv.org/abs/2505.11807v2)
- cross-read: [Establishing Shared Query Understanding in an Open Multi-Agent System](http://arxiv.org/abs/2305.09349v1)
- … 19 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### CFA_023 · EMPIRICAL · `UNDER_STUDY` — A measurement substrate for agentic Kubernetes operations: Methodology and a case study in retrieval-compoundi

**Gap:** the sample splits on this claim — 1 corroborating / 2 contradicting readings, beta 0.40, reformulated 2×.

**Question:** does the result in “A measurement substrate for agentic Kubernetes operations: Methodology and a case study in retrieval-compounding falsification” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Empirical claims about autonomous Kubernetes operations agents are largely unfalsifiable.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [A measurement substrate for agentic Kubernetes operations: Methodology and a case study in retrieval-compounding falsification](https://www.semanticscholar.org/paper/08649f99062f1d9624ec0c9017c4666b6ab3e5ad)
- cross-read: [Agentic Confidence Calibration](http://arxiv.org/abs/2601.15778v1)
- cross-read: [Calibrated Per-Carrier Confidence and Certified Pruning for Gaussian-Splat Assets](https://doi.org/10.31224/7689)
- cross-read: [Semantic Validation Gates: A Computable, Statistically Calibrated Framework for Runtime Verification of Language-Model Outputs](https://doi.org/10.2139/ssrn.7157718)
- cross-read: [Caging the Agents: A Zero Trust Security Architecture for Autonomous AI in Healthcare](http://arxiv.org/abs/2603.17419v1)
- cross-read: [I-CALM: Incentivizing Confidence-Aware Abstention for LLM Hallucination Mitigation](http://arxiv.org/abs/2604.03904v1)
- cross-read: [Auditability Before Ontology: Operational Gates for Subjecthood Claims A Falsifiable Framework for Stakebearing Identity and Governance](https://doi.org/10.2139/ssrn.6181600)
- … 7 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### CFA_024 · EMPIRICAL · `UNDER_STUDY` — Large Language Model Evaluation Via Multi AI Agents: Preliminary results

**Gap:** the sample mostly contradicts this claim — 0 corroborating / 2 contradicting readings, beta 0.25, reformulated 2×.

**Question:** does the result in “Large Language Model Evaluation Via Multi AI Agents: Preliminary results” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** As Large Language Models (LLMs) have become integral to both research and daily operations, rigorous evaluation is crucial.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Large Language Model Evaluation Via Multi AI Agents: Preliminary results](http://arxiv.org/abs/2404.01023v1)
- cross-read: [Learning From Failure: Integrating Negative Examples when Fine-tuning Large Language Models as Agents](http://arxiv.org/abs/2402.11651v2)
- cross-read: [How do language models learn facts? Dynamics, curricula and hallucinations](http://arxiv.org/abs/2503.21676v2)
- cross-read: [Agents: An Open-source Framework for Autonomous Language Agents](http://arxiv.org/abs/2309.07870v3)
- cross-read: [Calibrating the Confidence of Large Language Models by Eliciting Fidelity](http://arxiv.org/abs/2404.02655v2)
- cross-read: [Agentic Confidence Calibration](http://arxiv.org/abs/2601.15778v1)
- cross-read: [Retrospex: Language Agent Meets Offline Reinforcement Learning Critic](http://arxiv.org/abs/2505.11807v2)
- … 24 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### CFA_027 · EMPIRICAL · `UNDER_STUDY` — MameLoshnLM: Yiddish Language Model and Evaluation Benchmark

**Gap:** the sample mostly contradicts this claim — 0 corroborating / 2 contradicting readings, beta 0.25, reformulated 2×.

**Question:** does the result in “MameLoshnLM: Yiddish Language Model and Evaluation Benchmark” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** We present MameLoshnLM, the first open-source 8B-parameter language model built specifically for Yiddish.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [MameLoshnLM: Yiddish Language Model and Evaluation Benchmark](http://arxiv.org/abs/2608.05850v2)
- cross-read: [Agentic Confidence Calibration](http://arxiv.org/abs/2601.15778v1)
- cross-read: [Caging the Agents: A Zero Trust Security Architecture for Autonomous AI in Healthcare](http://arxiv.org/abs/2603.17419v1)
- cross-read: [Multi-agent Reinforcement Learning for Cooperative Lane Changing of Connected and Autonomous Vehicles in Mixed Traffic](http://arxiv.org/abs/2111.06318v2)
- cross-read: [Agents of Context: A Methodological Critique and Counter-Evidence Analysis of Adversarial Red-Teaming Claims for Autonomous AI Agents](https://doi.org/10.65737/airjir2026369)
- cross-read: [Hallucination Detection and Confidence Calibration for Large Language Model Outputs: Reproducible Experiments on HaluEval](https://doi.org/10.69987/aimlr.2025.60401)
- cross-read: [MameLoshnLM: Yiddish Language Model and Evaluation Benchmark](http://arxiv.org/abs/2608.05850v1)
- … 10 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### CFA_006 · METHODOLOGICAL · `UNDEFINED` — I-CALM: Incentivizing Confidence-Aware Abstention for LLM Hallucination Mitigation

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Large language models (LLMs) frequently produce confident but incorrect answers, partly because common binary scoring conventions reward answering over honestly expressing uncertainty.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [I-CALM: Incentivizing Confidence-Aware Abstention for LLM Hallucination Mitigation](http://arxiv.org/abs/2604.03904v1)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_007 · METHODOLOGICAL · `UNDEFINED` — Deception and Communication in Autonomous Multi-Agent Systems: An Experimental Study with Among Us

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** As large language models are deployed as autonomous agents, their capacity for strategic deception raises core questions for coordination, reliability, and safety in multi-goal, multi-agent systems.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Deception and Communication in Autonomous Multi-Agent Systems: An Experimental Study with Among Us](http://arxiv.org/abs/2603.26635v1)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_059 · METHODOLOGICAL · `UNDEFINED` — Comparative Evaluation of Confidence Calibration and Selective Abstention Across Heterogeneous Security Decisi

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Abstract Security decision systems increasingly combine machine-learning scores with domain-specific integrity evidence, yet raw confidence values are often used without checking whether they remain reliable under operating variation.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Comparative Evaluation of Confidence Calibration and Selective Abstention Across Heterogeneous Security Decision Tasks](https://doi.org/10.21203/rs.3.rs-11802873/v1)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_060 · METHODOLOGICAL · `UNDEFINED` — Safer On-Premise Medical AI: A Hybrid Framework for Hallucination Detection in Local LLMs

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** LLMs (Large Language Models) are increasingly integrated into medical workflows to provide decision-making support, for example as Question Answering (QA) systems.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Safer On-Premise Medical AI: A Hybrid Framework for Hallucination Detection in Local LLMs](https://www.semanticscholar.org/paper/5832716185ac71ef543ed2fd51f4c8ffd4951457)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_029 · METHODOLOGICAL · `UNDEFINED` — DiscoUQ: Structured Disagreement Analysis for Uncertainty Quantification in LLM Agent Ensembles

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Multi-agent LLM systems, where multiple prompted instances of a language model independently answer questions, are increasingly used for complex reasoning tasks.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [DiscoUQ: Structured Disagreement Analysis for Uncertainty Quantification in LLM Agent Ensembles](https://www.semanticscholar.org/paper/21e2855510b09e9f548010b7dfba81dd579e87d4)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_008 · METHODOLOGICAL · `UNDEFINED` — Agents of Context: A Methodological Critique and Counter-Evidence Analysis of Adversarial Red-Teaming Claims f

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** The recent paper Agents of Chaos (Shapira et al., 2026) reports an exploratory red-teaming study of six autonomous language-model-powered agents, documenting eleven vulnerability case studies including unauthorized compliance, sensitive data disclosure, identity spoofing, and multi-agent vulnerability propagation.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Agents of Context: A Methodological Critique and Counter-Evidence Analysis of Adversarial Red-Teaming Claims for Autonomous AI Agents](https://doi.org/10.65737/airjir2026369)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_009 · METHODOLOGICAL · `UNDEFINED` — Explicit Abstention Knobs for Predictable Reliability in Video Question Answering

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** High-stakes deployment of vision-language models (VLMs) requires selective prediction, where systems abstain when uncertain rather than risk costly errors.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Explicit Abstention Knobs for Predictable Reliability in Video Question Answering](http://arxiv.org/abs/2601.00138v2)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_061 · METHODOLOGICAL · `UNDEFINED` — XChronos OS as a Temporal-operating Layer: Architecture, Falsifiable Hypotheses, and an Experimental Program f

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Recent progress in language-model-based agents has shifted part of the artificial-intelligence problem from isolated models toward architectures that preserve memory, context, tools, goals, and state across time.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [XChronos OS as a Temporal-operating Layer: Architecture, Falsifiable Hypotheses, and an Experimental Program for Persistent Memory and Agents](https://doi.org/10.2139/ssrn.7517899)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_045 · METHODOLOGICAL · `UNDEFINED` — MameLoshnLM: Yiddish Language Model and Evaluation Benchmark

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** We present MameLoshnLM, the first open-source 8B-parameter language model built specifically for Yiddish.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [MameLoshnLM: Yiddish Language Model and Evaluation Benchmark](http://arxiv.org/abs/2608.05850v1)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_030 · METHODOLOGICAL · `UNDEFINED` — Calibrating the Confidence of Large Language Models by Eliciting Fidelity

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Large language models optimized with techniques like RLHF have achieved good alignment in being helpful and harmless.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Calibrating the Confidence of Large Language Models by Eliciting Fidelity](http://arxiv.org/abs/2404.02655v2)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_062 · METHODOLOGICAL · `UNDEFINED` — Efficiency Hallucination: Formalizing and Measuring Behavioral Calibration in LLM-Based Code Optimization

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** The integration of Large Language Models (LLMs) into automated code optimization introduces a critical reliability risk we term the Efficiency Hallucination: an LLM's tendency to issue non-functional mutations with unsubstantiated performance claims on already-optimized code.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Efficiency Hallucination: Formalizing and Measuring Behavioral Calibration in LLM-Based Code Optimization](https://www.semanticscholar.org/paper/062743e52f4e4403c1eda0591ef11ead6aabbbef)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_046 · METHODOLOGICAL · `UNDEFINED` — Cost-Calibrated Escalation: Learning Confidence-to-Tier Routing Policies for LLM-Assisted SOC Triage Under SLA

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Large language model (LLM) triage agents in security operations centres (SOCs) are evaluated on verdict accuracy.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Cost-Calibrated Escalation: Learning Confidence-to-Tier Routing Policies for LLM-Assisted SOC Triage Under SLA Constraints](https://www.semanticscholar.org/paper/e1442988917859798b9c8966dd7c08531ae7387e)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_031 · METHODOLOGICAL · `UNDEFINED` — SAVOR: Self-Aware Visual Grounding via Confidence-Calibrated Reinforcement Learning for Multimodal Hallucinati

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Multimodal large language models (MLLMs) have made strong progress on visual question answering and image captioning, yet they still produce fluent claims about objects, attributes, or relations that are not grounded in the image.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [SAVOR: Self-Aware Visual Grounding via Confidence-Calibrated Reinforcement Learning for Multimodal Hallucination Mitigation](https://www.semanticscholar.org/paper/304c3fc9ade77a8b94d4ef788f563648fa2577a1)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_063 · METHODOLOGICAL · `UNDEFINED` — From Calibrated Confidence to Calibrated Reliance: Human-Aware Confidence Communication for AI-Assisted Decisi

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** As AI systems increasingly support consequential human decisions, the confidence they display shapes whether users accept or override their recommendations.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [From Calibrated Confidence to Calibrated Reliance: Human-Aware Confidence Communication for AI-Assisted Decision Making](https://doi.org/10.1145/3843742)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_064 · METHODOLOGICAL · `UNDEFINED` — Operationalizing Serendipity: Multi-Agent AI Workflows for Enhanced Materials Characterization with Theory-in-

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** The history of science is punctuated by serendipitous discoveries, where unexpected observations, rather than targeted hypotheses, opened new fields of inquiry.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Operationalizing Serendipity: Multi-Agent AI Workflows for Enhanced Materials Characterization with Theory-in-the-Loop](https://www.semanticscholar.org/paper/5b014f349a093bc770a18858d8afbb21290bfce3)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_065 · METHODOLOGICAL · `UNDEFINED` — The Calibration Gap: Model-Specific Confidence Thresholds for Reliable Customer Service LLMs

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Every automated reply in customer service is a bet on a model's self-belief.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [The Calibration Gap: Model-Specific Confidence Thresholds for Reliable Customer Service LLMs](https://www.semanticscholar.org/paper/234b078f2646d8e90d5823b0c5aefb0c22d9c125)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_057 · METHODOLOGICAL · `UNDEFINED` — Confidence Composition for Multiagent Language Model Systems

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Multiagent language model systems, such as collaborative reasoning and debate, produce multiple correlated candidate answers and confidence signals.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Confidence Composition for Multiagent Language Model Systems](https://www.semanticscholar.org/paper/35bcf942450e50382abea4f20844bf5c4adb2c2c)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_066 · METHODOLOGICAL · `UNDEFINED` — On Verbalized Confidence Scores for LLMs

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** The rise of large language models (LLMs) and their tight integration into our daily life make it essential to dedicate efforts towards their trustworthiness.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [On Verbalized Confidence Scores for LLMs](https://www.semanticscholar.org/paper/4fd8ded3fd8942fb9e8a557ac37722b9f7add8b8)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_067 · METHODOLOGICAL · `UNDEFINED` — Mathematical Analysis of Hallucination Dynamics in Large Language Models: Uncertainty Quantification, Advanced

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Large Language Models (LLMs) are powerful linguistic engines but remain susceptible to hallucinations: plausible-sounding outputs that are factually incorrect or unsupported.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Mathematical Analysis of Hallucination Dynamics in Large Language Models: Uncertainty Quantification, Advanced Decoding, and Principled Mitigation](https://www.semanticscholar.org/paper/55fc275598aa95cff62e1c0246a7c3c0faaeb8a1)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_058 · METHODOLOGICAL · `UNDEFINED` — Confidence Comes from Experience: Experiential Confidence Estimation from Reasoning to Agents

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Reliable confidence estimation is increasingly central to the trustworthy deployment of language models: a calibrated estimate of the probability that an output is correct decides what to ship, what to escalate, and what to retry.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Confidence Comes from Experience: Experiential Confidence Estimation from Reasoning to Agents](https://www.semanticscholar.org/paper/a4eadda8b5fa6316b0b0ef5d60c40ea021835f59)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_032 · METHODOLOGICAL · `UNDEFINED` — S-AI-ANTI HALLUCINATION: A BIO-INSPIRED AND CONFIDENCE-AWARE SPARSE AI FRAMEWORK FOR RELIABLE GENERATIVE SYSTE

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Large Language Models (LLMs) exhibit impressive generative capabilities but remain prone to hallucinations — plausible yet false statements produced with high confidence.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [S-AI-ANTI HALLUCINATION: A BIO-INSPIRED AND CONFIDENCE-AWARE SPARSE AI FRAMEWORK FOR RELIABLE GENERATIVE SYSTEMS](https://www.semanticscholar.org/paper/5f6f3a7c94113257fe8e6b0736e2918621dbf403)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_010 · METHODOLOGICAL · `UNDEFINED` — Mitigating Multimodal Hallucination via Phase-wise Self-reward

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Large Vision-Language Models (LVLMs) still struggle with vision hallucination, where generated responses are inconsistent with the visual input.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Mitigating Multimodal Hallucination via Phase-wise Self-reward](http://arxiv.org/abs/2604.17982v1)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_033 · METHODOLOGICAL · `UNDEFINED` — Condence, Calibration, and Abstention in Small Open-Weight Language Models on Psychiatric Knowledge Questions:

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Abstract Small, locally deployable language models are increasingly proposed for psychiatric clinical decision support on privacy and compute grounds; two contemporaneous 2026 systems (ClinMPO; PKFAR) report accuracy or reasoning-quality gains from augmenting such models, and a 120-study taxonomy of LLMs in mental heal

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Condence, Calibration, and Abstention in Small Open-Weight Language Models on Psychiatric Knowledge Questions: A Cross-Domain Replication](https://doi.org/10.21203/rs.3.rs-11012222/v1)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_068 · METHODOLOGICAL · `UNDEFINED` — SearchJev: A Calibrated System-1 Model for Search Agents

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Search agents repeatedly make short decisions about relevance, evidence sufficiency, and search actions.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [SearchJev: A Calibrated System-1 Model for Search Agents](https://www.semanticscholar.org/paper/fe0e5cd06e1323b137c04fdb00f17b043419ee18)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_011 · METHODOLOGICAL · `UNDEFINED` — Caging the Agents: A Zero Trust Security Architecture for Autonomous AI in Healthcare

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Autonomous AI agents powered by large language models are being deployed in production with capabilities including shell execution, file system access, database queries, and multi-party communication.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Caging the Agents: A Zero Trust Security Architecture for Autonomous AI in Healthcare](http://arxiv.org/abs/2603.17419v1)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_069 · METHODOLOGICAL · `UNDEFINED` — APEX-EM: Non-Parametric Online Learning for Autonomous Agents via Structured Procedural-Episodic Experience Re

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** LLM agents rerun full reasoning for every task, even one they solved moments earlier.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [APEX-EM: Non-Parametric Online Learning for Autonomous Agents via Structured Procedural-Episodic Experience Replay](https://www.semanticscholar.org/paper/16c110756c0f0395fe9cc9568434d9e5621cd464)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_012 · METHODOLOGICAL · `UNDEFINED` — Semantic Validation Gates: A Computable, Statistically Calibrated Framework for Runtime Verification of Langua

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** As language models and autonomous agents produce long reasoning chains and consequential decisions, deployment requires a verification layer that converts qualitative judgments-wellformed, factual, consistent, safe, on-task-into calibrated, auditable measurements.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Semantic Validation Gates: A Computable, Statistically Calibrated Framework for Runtime Verification of Language-Model Outputs](https://doi.org/10.2139/ssrn.7157718)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_013 · METHODOLOGICAL · `UNDEFINED` — Hallucination as output-boundary misclassification: a composite abstention architecture for language models

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Large language models often produce unsupported claims.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Hallucination as output-boundary misclassification: a composite abstention architecture for language models](http://arxiv.org/abs/2604.06195v1)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_034 · METHODOLOGICAL · `UNDEFINED` — FinPersona-Bench: A Benchmark for Longitudinal Psychometric Stability of Autonomous Financial Agents

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Large Language Models (LLMs) are increasingly deployed as autonomous financial agents initialized with explicit behavioral mandates such as"preserve capital"or"avoid speculative bets"that are meant to govern every decision throughout deployment.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [FinPersona-Bench: A Benchmark for Longitudinal Psychometric Stability of Autonomous Financial Agents](https://www.semanticscholar.org/paper/317d2659a28f8444d297f5020315bcdfc2509ab1)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_014 · METHODOLOGICAL · `UNDEFINED` — Demystifying Multi-Agent Debate: The Role of Confidence and Diversity

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Multi-agent debate (MAD) is widely used to improve large language model (LLM) performance through test-time scaling, yet recent work shows that vanilla MAD often underperforms simple majority vote despite higher computational cost.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Demystifying Multi-Agent Debate: The Role of Confidence and Diversity](https://www.semanticscholar.org/paper/73d2d6732aa4f9e6f7589ce17d07b77201eb340a)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_015 · METHODOLOGICAL · `UNDEFINED` — Hallucination Detection and Confidence Calibration for Large Language Model Outputs: Reproducible Experiments 

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Large language models (LLMs) can generate fluent yet unsupported content (“hallucinations”), which undermines trust and complicates downstream decision making.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Hallucination Detection and Confidence Calibration for Large Language Model Outputs: Reproducible Experiments on HaluEval](https://doi.org/10.69987/aimlr.2025.60401)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_016 · METHODOLOGICAL · `UNDEFINED` — Cryptographically verifiable authorization for autonomous AI agents: A falsifiable hypothesis and proof-of-con

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Autonomous AI agents increasingly execute actions, invoke tools, and operate on protected resources with limited human oversight.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Cryptographically verifiable authorization for autonomous AI agents: A falsifiable hypothesis and proof-of-concept](https://www.semanticscholar.org/paper/42bfa454a0008fa4d9181b287677f76421917c94)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_070 · METHODOLOGICAL · `UNDEFINED` — Auditing the Auditor: Extraction Accuracy, Hallucination, and Abstention in Open-Weight LLMs for ESG Reporting

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Abstract Corporate sustainability auditing increasingly relies on Large Language Models (LLMs) to extract verified quantitative metrics from lengthy Environmental, Social, and Governance (ESG) reports.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Auditing the Auditor: Extraction Accuracy, Hallucination, and Abstention in Open-Weight LLMs for ESG Reporting A Longitudinal Empirical Benchmark Across 518 Corporate Disclosures (2010–2026)](https://doi.org/10.21203/rs.3.rs-11610550/v1)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_017 · METHODOLOGICAL · `UNDEFINED` — Digital Identity for Agentic Systems: Toward a Portable Authorization Standard for Autonomous Agents

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Enterprise AI is shifting from copilots to autonomous agents capable of executing workflows, negotiating outcomes, and making decisions with limited human oversight.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Digital Identity for Agentic Systems: Toward a Portable Authorization Standard for Autonomous Agents](https://www.semanticscholar.org/paper/5d53c3bc3d0b798bd09c2da38d15bd6c72ba261f)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_035 · METHODOLOGICAL · `UNDEFINED` — Herd Behavior: Investigating Peer Influence in LLM-based Multi-Agent Systems

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Recent advancements in Large Language Models (LLMs) have enabled the emergence of multi-agent systems where LLMs interact, collaborate, and make decisions in shared environments.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Herd Behavior: Investigating Peer Influence in LLM-based Multi-Agent Systems](https://www.semanticscholar.org/paper/1b645935ae20e2fb21aad6aac5dc0d95bb500a36)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_047 · METHODOLOGICAL · `UNDEFINED` — From Sampling to Cognition: Modeling Internal Cognitive Confidence in Language Models for Robust Uncertainty C

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Large Language Models (LLMs) have demonstrated remarkable performance across a wide range of tasks, yet they generally lack self-awareness, often displaying overconfidence when confronted with questions beyond their knowledge boundaries.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [From Sampling to Cognition: Modeling Internal Cognitive Confidence in Language Models for Robust Uncertainty Calibration](https://www.semanticscholar.org/paper/65ce1fc3a07d73774872ac573cc567435474a2d8)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_018 · METHODOLOGICAL · `UNDEFINED` — Calibrated Language Models and How to Find Them with Label Smoothing

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Recent advances in natural language processing (NLP) have opened up greater opportunities to enable fine-tuned large language models (LLMs) to behave as more powerful interactive agents through improved instruction-following ability.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [Calibrated Language Models and How to Find Them with Label Smoothing](https://www.semanticscholar.org/paper/4c04624c0a0c0c5c45a67a85829db08818ac03bb)

**Run:** [Protocol M — Operationalise](#protocol-m)

### CFA_071 · METHODOLOGICAL · `UNDEFINED` — SearchJev: A Fast and Calibrated System-1 Model for Search Agents

**Gap:** failed, was reformulated, failed again until it left the tree — no fixed falsifier held. reformulated 3x without surviving a test

**Question:** what measurement would make this claim falsifiable — what result would count against it?

**Claim as extracted:** Search agents repeatedly make short decisions about relevance, evidence sufficiency, and search actions.

**Disciplines:** machine learning, statistics (calibration, forecasting), philosophy of science

**Existing record:**
- source: [SearchJev: A Fast and Calibrated System-1 Model for Search Agents](https://www.semanticscholar.org/paper/25c97215ea9ab363eec9d30543fa28b985f1b246)

**Run:** [Protocol M — Operationalise](#protocol-m)

#### Markers — untested in this sample

No source in the sample spoke to these. That is a fact about the sample, not about the claim.

- Agent-ToM: Learning to Monitor Autonomous LLM Agents via Theory-of-Mind Reasoning — [source](https://www.semanticscholar.org/paper/42d39b83a9f9f4ee96c62134afffe83cc28699e1)
- Confidence and Calibration of Activation Oracles for Reliable Interpretation of Language Model Internals — [source](http://arxiv.org/abs/2605.26045v3)
- Portable Crop Recommendation System with Probability Calibration and Abstention — [source](https://doi.org/10.58346/jowua.2026.i3.183)
- Uncertainty-Gated Intent Estimation with Calibrated Confidence for Human-Robot Collaboration — [source](https://doi.org/10.68226/hwgs7m46)
- VLMs Need Words: Vision Language Models Ignore Visual Detail In Favor of Semantic Anchors — [source](http://arxiv.org/abs/2604.02486v3)

<a id="hidden-variable-detection-causal-discovery-from-residuals"></a>

## hidden variable detection / causal discovery from residuals (`HVD`)

### HVD_002 · EMPIRICAL · `UNDER_STUDY` — Causal discovery from time-series discrete data in the presence of latent confounders.

**Gap:** the sample splits on this claim — 6 corroborating / 2 contradicting readings, beta 0.70.

**Question:** does the result in “Causal discovery from time-series discrete data in the presence of latent confounders.” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Learning causal structures from discrete time series data presents significant challenges, particularly in the presence of unobserved variables, or latent confounders, which are frequently encountered in real-world scenarios.

**Disciplines:** causal inference, statistics, econometrics, climate and earth-system science

**Existing record:**
- source: [Causal discovery from time-series discrete data in the presence of latent confounders.](https://www.semanticscholar.org/paper/c1cc59c9eae56b382d6b533dc76b6ec45c16ba20)
- cross-read: [Mitigating Hidden Confounding by Progressive Confounder Imputation via Large Language Models](http://arxiv.org/abs/2507.02928v1)
- cross-read: [Causal discovery of linear non-Gaussian acyclic models in the presence of latent confounders](http://arxiv.org/abs/2001.04197v4)
- cross-read: [Score matching through the roof: linear, nonlinear, and latent variables causal discovery](http://arxiv.org/abs/2407.18755v2)
- cross-read: [Using Domain Knowledge to Overcome Latent Variables in Causal Inference from Time Series](https://www.semanticscholar.org/paper/1c20be6817e06988735c30cb9eecaf05e0c21c9a)
- cross-read: [Use of prior knowledge to discover causal additive models with unobserved variables and its application to time series data](https://www.semanticscholar.org/paper/d426a88c16e45e1fe0c56056534b897b53f6dd31)
- cross-read: [Nonlinear Causal Discovery in Time Series](https://www.semanticscholar.org/paper/53c4012d8f70b8cd28980d7e7ee96be911aeaaad)
- … 2 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### HVD_005 · EMPIRICAL · `UNDER_STUDY` — Causal discovery for time series with latent confounders

**Gap:** the sample splits on this claim — 4 corroborating / 2 contradicting readings, beta 0.62.

**Question:** does the result in “Causal discovery for time series with latent confounders” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Reconstructing the causal relationships behind the phenomena we observe is a fundamental challenge in all areas of science.

**Disciplines:** causal inference, statistics, econometrics, climate and earth-system science

**Existing record:**
- source: [Causal discovery for time series with latent confounders](https://www.semanticscholar.org/paper/b6d7bb52558a5ff924fdb995c7f849e5c7feb65b)
- cross-read: [Mitigating Hidden Confounding by Progressive Confounder Imputation via Large Language Models](http://arxiv.org/abs/2507.02928v1)
- cross-read: [Causal discovery of linear non-Gaussian acyclic models in the presence of latent confounders](http://arxiv.org/abs/2001.04197v4)
- cross-read: [Nonlinear Causal Discovery in Time Series](https://www.semanticscholar.org/paper/53c4012d8f70b8cd28980d7e7ee96be911aeaaad)
- cross-read: [LNML-based Causal Discovery with Latent Confounders: Theory and Experiments](http://arxiv.org/abs/2607.04133v2)
- cross-read: [Score matching through the roof: linear, nonlinear, and latent variables causal discovery](http://arxiv.org/abs/2407.18755v2)
- cross-read: [Using Domain Knowledge to Overcome Latent Variables in Causal Inference from Time Series](https://www.semanticscholar.org/paper/1c20be6817e06988735c30cb9eecaf05e0c21c9a)

**Run:** [Protocol R — Replication split](#protocol-r)

### HVD_003 · EMPIRICAL · `UNDER_STUDY` — High-recall causal discovery for autocorrelated time series with latent confounders

**Gap:** the sample splits on this claim — 4 corroborating / 2 contradicting readings, beta 0.62.

**Question:** does the result in “High-recall causal discovery for autocorrelated time series with latent confounders” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** We present a new method for linear and nonlinear, lagged and contemporaneous constraint-based causal discovery from observational time series in the presence of latent confounders.

**Disciplines:** causal inference, statistics, econometrics, climate and earth-system science

**Existing record:**
- source: [High-recall causal discovery for autocorrelated time series with latent confounders](https://www.semanticscholar.org/paper/311c8cc775770257d43b6e4e26f6b6470d0cb02a)
- cross-read: [Mitigating Hidden Confounding by Progressive Confounder Imputation via Large Language Models](http://arxiv.org/abs/2507.02928v1)
- cross-read: [Causal discovery of linear non-Gaussian acyclic models in the presence of latent confounders](http://arxiv.org/abs/2001.04197v4)
- cross-read: [Score matching through the roof: linear, nonlinear, and latent variables causal discovery](http://arxiv.org/abs/2407.18755v2)
- cross-read: [Using Domain Knowledge to Overcome Latent Variables in Causal Inference from Time Series](https://www.semanticscholar.org/paper/1c20be6817e06988735c30cb9eecaf05e0c21c9a)
- cross-read: [Nonlinear Causal Discovery in Time Series](https://www.semanticscholar.org/paper/53c4012d8f70b8cd28980d7e7ee96be911aeaaad)
- cross-read: [LNML-based Causal Discovery with Latent Confounders: Theory and Experiments](http://arxiv.org/abs/2607.04133v2)

**Run:** [Protocol R — Replication split](#protocol-r)

### HVD_009 · EMPIRICAL · `UNDER_STUDY` — LNML-based Causal Discovery with Latent Confounders: Theory and Experiments

**Gap:** the sample splits on this claim — 3 corroborating / 2 contradicting readings, beta 0.57.

**Question:** does the result in “LNML-based Causal Discovery with Latent Confounders: Theory and Experiments” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Causal discovery with nonlinear mechanisms and latent confounders remains challenging.

**Disciplines:** causal inference, statistics, econometrics, climate and earth-system science

**Existing record:**
- source: [LNML-based Causal Discovery with Latent Confounders: Theory and Experiments](http://arxiv.org/abs/2607.04133v2)
- cross-read: [Mitigating Hidden Confounding by Progressive Confounder Imputation via Large Language Models](http://arxiv.org/abs/2507.02928v1)
- cross-read: [Score matching through the roof: linear, nonlinear, and latent variables causal discovery](http://arxiv.org/abs/2407.18755v2)
- cross-read: [Nonlinear Causal Discovery in Time Series](https://www.semanticscholar.org/paper/53c4012d8f70b8cd28980d7e7ee96be911aeaaad)
- cross-read: [Causal discovery from nonstationary subsample time series.](https://www.semanticscholar.org/paper/6913e14057b29808d2a46c9b40aed62194883717)
- cross-read: [Causal discovery of linear non-Gaussian acyclic models in the presence of latent confounders](http://arxiv.org/abs/2001.04197v4)

**Run:** [Protocol R — Replication split](#protocol-r)

### HVD_004 · EMPIRICAL · `UNDER_STUDY` — Causal Discovery for time series from multiple datasets with latent contexts

**Gap:** the sample splits on this claim — 2 corroborating / 2 contradicting readings, beta 0.50.

**Question:** does the result in “Causal Discovery for time series from multiple datasets with latent contexts” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Causal discovery from time series data is a typical problem setting across the sciences.

**Disciplines:** causal inference, statistics, econometrics, climate and earth-system science

**Existing record:**
- source: [Causal Discovery for time series from multiple datasets with latent contexts](https://www.semanticscholar.org/paper/a36cefa2643a9bfa3a40c4543a2ffee3cbfc117e)
- cross-read: [Use of prior knowledge to discover causal additive models with unobserved variables and its application to time series data](https://www.semanticscholar.org/paper/d426a88c16e45e1fe0c56056534b897b53f6dd31)
- cross-read: [Nonlinear Causal Discovery in Time Series](https://www.semanticscholar.org/paper/53c4012d8f70b8cd28980d7e7ee96be911aeaaad)
- cross-read: [Using Domain Knowledge to Overcome Latent Variables in Causal Inference from Time Series](https://www.semanticscholar.org/paper/1c20be6817e06988735c30cb9eecaf05e0c21c9a)
- cross-read: [Mitigating Hidden Confounding by Progressive Confounder Imputation via Large Language Models](http://arxiv.org/abs/2507.02928v1)

**Run:** [Protocol R — Replication split](#protocol-r)

### HVD_010 · EMPIRICAL · `UNDER_STUDY` — Learning Kernelized Hypothesis for Hidden Confounder Detection

**Gap:** the sample splits on this claim — 2 corroborating / 1 contradicting readings, beta 0.60.

**Question:** does the result in “Learning Kernelized Hypothesis for Hidden Confounder Detection” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Detecting hidden confounding is crucial for reliable causal analysis from observational data, directly determining which downstream causal inference method to be deployed.

**Disciplines:** causal inference, statistics, econometrics, climate and earth-system science

**Existing record:**
- source: [Learning Kernelized Hypothesis for Hidden Confounder Detection](https://www.semanticscholar.org/paper/c06977bd0c67e2417773881919f1669845c25522)
- cross-read: [Mitigating Hidden Confounding by Progressive Confounder Imputation via Large Language Models](http://arxiv.org/abs/2507.02928v1)
- cross-read: [Using Domain Knowledge to Overcome Latent Variables in Causal Inference from Time Series](https://www.semanticscholar.org/paper/1c20be6817e06988735c30cb9eecaf05e0c21c9a)
- cross-read: [LNML-based Causal Discovery with Latent Confounders: Theory and Experiments](http://arxiv.org/abs/2607.04133v2)

**Run:** [Protocol R — Replication split](#protocol-r)

### HVD_006 · EMPIRICAL · `UNDER_STUDY` — Using Domain Knowledge to Overcome Latent Variables in Causal Inference from Time Series

**Gap:** the sample splits on this claim — 2 corroborating / 1 contradicting readings, beta 0.60.

**Question:** does the result in “Using Domain Knowledge to Overcome Latent Variables in Causal Inference from Time Series” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Increasingly large observational datasets from healthcare and social media may allow new types of causal inference.

**Disciplines:** causal inference, statistics, econometrics, climate and earth-system science

**Existing record:**
- source: [Using Domain Knowledge to Overcome Latent Variables in Causal Inference from Time Series](https://www.semanticscholar.org/paper/1c20be6817e06988735c30cb9eecaf05e0c21c9a)
- cross-read: [Mitigating Hidden Confounding by Progressive Confounder Imputation via Large Language Models](http://arxiv.org/abs/2507.02928v1)
- cross-read: [Latent-Y: A Lab-Validated Autonomous Agent for De Novo Drug Design](http://arxiv.org/abs/2603.29727v2)
- cross-read: [Nonlinear Causal Discovery in Time Series](https://www.semanticscholar.org/paper/53c4012d8f70b8cd28980d7e7ee96be911aeaaad)

**Run:** [Protocol R — Replication split](#protocol-r)

### HVD_011 · EMPIRICAL · `UNDER_STUDY` — SeiAttentionNet: An Epilepsy Detection Model Using Attention-based Graph Convolutional Network

**Gap:** the sample splits on this claim — 1 corroborating / 1 contradicting readings, beta 0.50.

**Question:** does the result in “SeiAttentionNet: An Epilepsy Detection Model Using Attention-based Graph Convolutional Network” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Accurate and timely prediction of epileptic seizures is crucial in preventing unintended harm to patients.

**Disciplines:** causal inference, statistics, econometrics, climate and earth-system science

**Existing record:**
- source: [SeiAttentionNet: An Epilepsy Detection Model Using Attention-based Graph Convolutional Network](https://www.semanticscholar.org/paper/bc0c288a855fcc5e4b403500b2d88fb3dc20f4c2)
- cross-read: [Nonlinear Causal Discovery in Time Series](https://www.semanticscholar.org/paper/53c4012d8f70b8cd28980d7e7ee96be911aeaaad)
- cross-read: [Research based on improved DE-YOLOv8 helmet wear detection model](https://www.semanticscholar.org/paper/25d7fb9c55205b2e2591fc3756b9d09dcf7baf7e)

**Run:** [Protocol R — Replication split](#protocol-r)

### HVD_008 · EMPIRICAL · `UNDER_STUDY` — Causal Discovery with Inverted Self-attention for Multivariate Time Series

**Gap:** the sample mostly contradicts this claim — 0 corroborating / 2 contradicting readings, beta 0.25.

**Question:** does the result in “Causal Discovery with Inverted Self-attention for Multivariate Time Series” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Causal discovery in multivariate time series data is challenging due to complex interactions, high dimensionality, and nonlinear dependencies among variables.

**Disciplines:** causal inference, statistics, econometrics, climate and earth-system science

**Existing record:**
- source: [Causal Discovery with Inverted Self-attention for Multivariate Time Series](https://www.semanticscholar.org/paper/6f9d1f3c3fbf4751b3402e7a4ff4899b148570a2)
- cross-read: [Using Domain Knowledge to Overcome Latent Variables in Causal Inference from Time Series](https://www.semanticscholar.org/paper/1c20be6817e06988735c30cb9eecaf05e0c21c9a)
- cross-read: [Nonlinear Causal Discovery in Time Series](https://www.semanticscholar.org/paper/53c4012d8f70b8cd28980d7e7ee96be911aeaaad)

**Run:** [Protocol R — Replication split](#protocol-r)

#### Markers — untested in this sample

No source in the sample spoke to these. That is a fact about the sample, not about the claim.

- Addressing Information Asymmetry: Deep Temporal Causality Discovery for Mixed Time Series — [source](https://www.semanticscholar.org/paper/8fc7bfbf9fb6b19ef772e6328959e253795ecce7)
- Research based on improved DE-YOLOv8 helmet wear detection model — [source](https://www.semanticscholar.org/paper/25d7fb9c55205b2e2591fc3756b9d09dcf7baf7e)

<a id="causal-states-and-statistical-complexity"></a>

## causal states and statistical complexity (`CSS`)

### CSS_001 · EMPIRICAL · `UNDER_STUDY` — Entropy Rate Estimation for English via a Large Cognitive Experiment Using Mechanical Turk

**Gap:** the sample splits on this claim — 3 corroborating / 1 contradicting readings, beta 0.67.

**Question:** does the result in “Entropy Rate Estimation for English via a Large Cognitive Experiment Using Mechanical Turk” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** The entropy rate h of a natural language quantifies the complexity underlying the language.

**Disciplines:** computational mechanics, information theory, dynamical systems

**Existing record:**
- source: [Entropy Rate Estimation for English via a Large Cognitive Experiment Using Mechanical Turk](https://www.semanticscholar.org/paper/166b53765f33d7e5881e7dc73ae481c65fcf6bdc)
- cross-read: [Quantitative probing: Validating causal models using quantitative domain knowledge](http://arxiv.org/abs/2209.03013v1)
- cross-read: [Corrections to Bekenstein-Hawking entropy --- Quantum or not-so quantum?](http://arxiv.org/abs/1101.0030v1)
- cross-read: [A Decision Support System for Prediction of Paroxysmal Atrial Fibrillation based on Heart Rate Variability Metrics](https://www.semanticscholar.org/paper/3825f009d6a2f32ec89bf76f584414ed440f7836)
- cross-read: [Statistical Learning under Heterogeneous Distribution Shift](https://www.semanticscholar.org/paper/8ca566b647af7544080f0a942fc72f1716013787)

**Run:** [Protocol R — Replication split](#protocol-r)

<a id="requisite-variety-and-cybernetic-regulation"></a>

## requisite variety and cybernetic regulation (`RVC`)

### RVC_004 · EMPIRICAL · `UNDER_STUDY` — Auditing World-Model Explanations in Retail Forecasting: Faithfulness, Accuracy and Causal Validity

**Gap:** the sample splits on this claim — 4 corroborating / 2 contradicting readings, beta 0.62.

**Question:** does the result in “Auditing World-Model Explanations in Retail Forecasting: Faithfulness, Accuracy and Causal Validity” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Retail forecasting models that see the price and promotion plan can explain each forecast as a baseline, what would sell with nothing planned, plus the lift each part of the plan adds.

**Disciplines:** cybernetics, control theory, systems engineering

**Existing record:**
- source: [Auditing World-Model Explanations in Retail Forecasting: Faithfulness, Accuracy and Causal Validity](https://doi.org/10.2139/ssrn.7627720)
- cross-read: [What-If World: A Causal Benchmark for General World Models in Embodied Scenarios](http://arxiv.org/abs/2605.27589v1)
- cross-read: [From Causal Factor Investing to Causal Factor Discovery: Evolving a Neuro-symbolic World Model of the Market](https://doi.org/10.2139/ssrn.7216139)
- cross-read: [ForeTime-VLA: Causal Future-Token Distillation from a World Action Model for Conveyor-Belt Manipulation](http://arxiv.org/abs/2608.20735v1)
- cross-read: [ForeTime-VLA: Causal Future-Token Distillation from a World Action Model for Conveyor-Belt Manipulation](http://arxiv.org/abs/2608.20735v2)
- cross-read: [The Good Algorithmic Regulator Theorem: Model It, Transmit It, or Leave It in the World](https://doi.org/10.3390/e28111182)
- cross-read: [Multi-Domain Causal Discovery in Bijective Causal Models](http://arxiv.org/abs/2504.21261v1)

**Run:** [Protocol R — Replication split](#protocol-r)

### RVC_005 · EMPIRICAL · `UNDER_STUDY` — Requisite Variety For Ai Security

**Gap:** the sample splits on this claim — 3 corroborating / 2 contradicting readings, beta 0.57, reformulated 1×.

**Question:** does the result in “Requisite Variety For Ai Security” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Enterprises are deploying large language models and autonomous AI agents into operational control loops-security operations, quality assurance, procurement, infrastructure management-where these systems make thousands of consequential decisions with tool access, external data ingestion, and limited human oversight.

**Disciplines:** cybernetics, control theory, systems engineering

**Existing record:**
- source: [Requisite Variety For Ai Security](https://doi.org/10.2139/ssrn.6255362)
- cross-read: [Incorporating AI incident reporting into telecommunications law and policy: Insights from India](http://arxiv.org/abs/2509.09508v2)
- cross-read: [Data-Dependent Goal Modeling for ML-Enabled Law Enforcement Systems](http://arxiv.org/abs/2601.06237v1)
- cross-read: [D'Zilva's Addition to Ashby's Law of Requisite Variety](https://doi.org/10.2139/ssrn.6452601)
- cross-read: [What-If World: A Causal Benchmark for General World Models in Embodied Scenarios](http://arxiv.org/abs/2605.27589v1)
- cross-read: [WorldGym: World Model as An Environment for Policy Evaluation](http://arxiv.org/abs/2506.00613v3)
- cross-read: [Multi-Domain Causal Discovery in Bijective Causal Models](http://arxiv.org/abs/2504.21261v1)
- … 7 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### RVC_002 · EMPIRICAL · `UNDER_STUDY` — What-If World: A Causal Benchmark for General World Models in Embodied Scenarios

**Gap:** the sample splits on this claim — 2 corroborating / 2 contradicting readings, beta 0.50, reformulated 1×.

**Question:** does the result in “What-If World: A Causal Benchmark for General World Models in Embodied Scenarios” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Video generation models are increasingly used as world simulators for tasks like driving and robotic manipulation.

**Disciplines:** cybernetics, control theory, systems engineering

**Existing record:**
- source: [What-If World: A Causal Benchmark for General World Models in Embodied Scenarios](http://arxiv.org/abs/2605.27589v1)
- cross-read: [Data-Dependent Goal Modeling for ML-Enabled Law Enforcement Systems](http://arxiv.org/abs/2601.06237v1)
- cross-read: [D'Zilva's Addition to Ashby's Law of Requisite Variety](https://doi.org/10.2139/ssrn.6452601)
- cross-read: [Requisite Variety For Ai Security](https://doi.org/10.2139/ssrn.6255362)
- cross-read: [WorldGym: World Model as An Environment for Policy Evaluation](http://arxiv.org/abs/2506.00613v3)
- cross-read: [Multi-Domain Causal Discovery in Bijective Causal Models](http://arxiv.org/abs/2504.21261v1)
- cross-read: [From Causal Factor Investing to Causal Factor Discovery: Evolving a Neuro-symbolic World Model of the Market](https://doi.org/10.2139/ssrn.7216139)
- … 4 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### RVC_003 · EMPIRICAL · `UNDER_STUDY` — From Causal Factor Investing to Causal Factor Discovery: Evolving a Neuro-symbolic World Model of the Market

**Gap:** the sample splits on this claim — 2 corroborating / 2 contradicting readings, beta 0.50, reformulated 1×.

**Question:** does the result in “From Causal Factor Investing to Causal Factor Discovery: Evolving a Neuro-symbolic World Model of the Market” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Quantitative factor strategies routinely excel in backtests and disappoint in production: the flagship live multifactor index earned a Sharpe ratio statistically indistinguishable from zero over seventeen years.

**Disciplines:** cybernetics, control theory, systems engineering

**Existing record:**
- source: [From Causal Factor Investing to Causal Factor Discovery: Evolving a Neuro-symbolic World Model of the Market](https://doi.org/10.2139/ssrn.7216139)
- cross-read: [Data-Dependent Goal Modeling for ML-Enabled Law Enforcement Systems](http://arxiv.org/abs/2601.06237v1)
- cross-read: [D'Zilva's Addition to Ashby's Law of Requisite Variety](https://doi.org/10.2139/ssrn.6452601)
- cross-read: [Requisite Variety For Ai Security](https://doi.org/10.2139/ssrn.6255362)
- cross-read: [What-If World: A Causal Benchmark for General World Models in Embodied Scenarios](http://arxiv.org/abs/2605.27589v1)
- cross-read: [WorldGym: World Model as An Environment for Policy Evaluation](http://arxiv.org/abs/2506.00613v3)
- cross-read: [Multi-Domain Causal Discovery in Bijective Causal Models](http://arxiv.org/abs/2504.21261v1)
- … 4 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### RVC_006 · EMPIRICAL · `UNDER_STUDY` — A Capacity-Based Theory of Complexity Control in Megaprojects: Structural Demands, Regulatory Capacity, and As

**Gap:** the sample splits on this claim — 3 corroborating / 1 contradicting readings, beta 0.67, reformulated 1×.

**Question:** does the result in “A Capacity-Based Theory of Complexity Control in Megaprojects: Structural Demands, Regulatory Capacity, and Ashby's Law of Requisite Variety” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Megaproject research has shown repeatedly that large, technologically demanding, and politically exposed projects are prone to cost escalation, delay, and governance breakdown.

**Disciplines:** cybernetics, control theory, systems engineering

**Existing record:**
- source: [A Capacity-Based Theory of Complexity Control in Megaprojects: Structural Demands, Regulatory Capacity, and Ashby's Law of Requisite Variety](https://doi.org/10.31235/osf.io/3hdn5_v1)
- cross-read: [Incorporating AI incident reporting into telecommunications law and policy: Insights from India](http://arxiv.org/abs/2509.09508v2)
- cross-read: [Data-Dependent Goal Modeling for ML-Enabled Law Enforcement Systems](http://arxiv.org/abs/2601.06237v1)
- cross-read: [D'Zilva's Addition to Ashby's Law of Requisite Variety](https://doi.org/10.2139/ssrn.6452601)
- cross-read: [Requisite Variety For Ai Security](https://doi.org/10.2139/ssrn.6255362)
- cross-read: [What-If World: A Causal Benchmark for General World Models in Embodied Scenarios](http://arxiv.org/abs/2605.27589v1)
- cross-read: [WorldGym: World Model as An Environment for Policy Evaluation](http://arxiv.org/abs/2506.00613v3)
- … 4 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### RVC_007 · EMPIRICAL · `UNDER_STUDY` — ForeTime-VLA: Causal Future-Token Distillation from a World Action Model for Conveyor-Belt Manipulation

**Gap:** the sample splits on this claim — 1 corroborating / 1 contradicting readings, beta 0.50, reformulated 1×.

**Question:** does the result in “ForeTime-VLA: Causal Future-Token Distillation from a World Action Model for Conveyor-Belt Manipulation” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Manipulating moving objects requires a policy to anticipate contact events, yet vision-language-action (VLA) policies are commonly fine-tuned from the current observation alone.

**Disciplines:** cybernetics, control theory, systems engineering

**Existing record:**
- source: [ForeTime-VLA: Causal Future-Token Distillation from a World Action Model for Conveyor-Belt Manipulation](http://arxiv.org/abs/2608.20735v2)
- cross-read: [Incorporating AI incident reporting into telecommunications law and policy: Insights from India](http://arxiv.org/abs/2509.09508v2)
- cross-read: [Data-Dependent Goal Modeling for ML-Enabled Law Enforcement Systems](http://arxiv.org/abs/2601.06237v1)
- cross-read: [D'Zilva's Addition to Ashby's Law of Requisite Variety](https://doi.org/10.2139/ssrn.6452601)
- cross-read: [Requisite Variety For Ai Security](https://doi.org/10.2139/ssrn.6255362)
- cross-read: [What-If World: A Causal Benchmark for General World Models in Embodied Scenarios](http://arxiv.org/abs/2605.27589v1)
- cross-read: [WorldGym: World Model as An Environment for Policy Evaluation](http://arxiv.org/abs/2506.00613v3)
- … 6 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### RVC_008 · EMPIRICAL · `UNDER_STUDY` — The Good Algorithmic Regulator Theorem: Model It, Transmit It, or Leave It in the World

**Gap:** the sample mostly contradicts this claim — 0 corroborating / 2 contradicting readings, beta 0.25, reformulated 1×.

**Question:** does the result in “The Good Algorithmic Regulator Theorem: Model It, Transmit It, or Leave It in the World” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** The idea that successful regulation requires an internal world model helps motivate both the generative models of active inference and the modeling engine of Kolmogorov Theory's algorithmic agent.

**Disciplines:** cybernetics, control theory, systems engineering

**Existing record:**
- source: [The Good Algorithmic Regulator Theorem: Model It, Transmit It, or Leave It in the World](https://doi.org/10.20944/preprints202609.1967.v1)
- cross-read: [Data-Dependent Goal Modeling for ML-Enabled Law Enforcement Systems](http://arxiv.org/abs/2601.06237v1)
- cross-read: [Requisite Variety For Ai Security](https://doi.org/10.2139/ssrn.6255362)
- cross-read: [ForeTime-VLA: Causal Future-Token Distillation from a World Action Model for Conveyor-Belt Manipulation](http://arxiv.org/abs/2608.20735v1)
- cross-read: [ForeTime-VLA: Causal Future-Token Distillation from a World Action Model for Conveyor-Belt Manipulation](http://arxiv.org/abs/2608.20735v2)
- cross-read: [The Good Algorithmic Regulator Theorem: Model It, Transmit It, or Leave It in the World](https://doi.org/10.3390/e28111182)
- cross-read: [Autonomous discovery of new structure-plausibility laws for explainable and rapid crystal diagnosis and screening](http://arxiv.org/abs/2609.01209v2)
- … 3 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

<a id="engineering-grade-derivation-of-decision-cuts-binary-sweep-owner-2026-12-08"></a>

## engineering-grade derivation of decision cuts (binary sweep, owner 2026-12-08) (`EGD`)

### EGD_004 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), Mixture polarization in inter-rater agreement analysis: a Bayesian nonparametric index

**Gap:** the sample splits on this claim — 5 corroborating / 2 contradicting readings, beta 0.67.

**Question:** does the result in “owner 2026-12-08), Mixture polarization in inter-rater agreement analysis: a Bayesian nonparametric index” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** In several observational contexts where different raters evaluate a set of items, it is common to assume that all raters draw their scores from the same underlying distribution.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), Mixture polarization in inter-rater agreement analysis: a Bayesian nonparametric index](http://arxiv.org/abs/2309.15076v1)
- cross-read: [Measurement Uncertainty and Information Enabled Decision Making](https://www.semanticscholar.org/paper/bbcf06f78e79dee15739bdb8bdfd9d1cf309878e)
- cross-read: [Critical slowing down at the neuromuscular junction: an early-warning framework for amyotrophic lateral sclerosis](https://doi.org/10.21203/rs.3.rs-10642034/v1)
- cross-read: [Implications of Inter-Rater Agreement on a Student Information Retrieval Evaluation](http://arxiv.org/abs/1010.1824v1)
- cross-read: [Investigation of the Inter-Rater Reliability between Large Language Models and Human Raters in Qualitative Analysis](http://arxiv.org/abs/2508.14764v2)
- cross-read: [Early warning in egg production curves from commercial hens: A SVM approach](http://arxiv.org/abs/1904.03987v1)
- cross-read: [Re-feeding Is Not Replaying: Measuring Replay Noise in Counterfactual Token-Credit Estimation](https://www.semanticscholar.org/paper/5db9e3b246c8f97c80559d86313422cc727abd41)
- … 1 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_005 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), Measuring agreement among several raters classifying subjects into one or more (hierarchica

**Gap:** the sample splits on this claim — 4 corroborating / 2 contradicting readings, beta 0.62.

**Question:** does the result in “owner 2026-12-08), Measuring agreement among several raters classifying subjects into one or more (hierarchical) categories: A generalization of Fleiss' kappa” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Cohen's and Fleiss' kappa are well-known measures of inter-rater agreement, but they restrict each rater to selecting only one category per subject.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), Measuring agreement among several raters classifying subjects into one or more (hierarchical) categories: A generalization of Fleiss' kappa](http://arxiv.org/abs/2303.12502v2)
- cross-read: [A Review of Measurement System Uncertainty Handoffs Across the Manufacturing Decision Lifecycle](http://arxiv.org/abs/2611.11743v1)
- cross-read: [Measurement Uncertainty and Information Enabled Decision Making](https://www.semanticscholar.org/paper/bbcf06f78e79dee15739bdb8bdfd9d1cf309878e)
- cross-read: [Early warning of road icing from antecedent meteorological conditions without consistent critical slowing down](http://arxiv.org/abs/2609.33528v1)
- cross-read: [Investigation of the Inter-Rater Reliability between Large Language Models and Human Raters in Qualitative Analysis](http://arxiv.org/abs/2508.14764v2)
- cross-read: [Re-feeding Is Not Replaying: Measuring Replay Noise in Counterfactual Token-Credit Estimation](https://www.semanticscholar.org/paper/5db9e3b246c8f97c80559d86313422cc727abd41)
- cross-read: [Q-SDL Technical Report 2026-01: A shot-noise normalizer near zero at sparsity s ≥ 2: tail blow-up of a normalized reconstruction proxy, and a Hadamard-test normalizer that kept the tails bounded](https://www.semanticscholar.org/paper/172d700ab0a3202b186358ec6b4fff28fa2916cc)

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_010 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), Critical speeding up as an early warning signal of regime switching

**Gap:** the sample splits on this claim — 3 corroborating / 2 contradicting readings, beta 0.57.

**Question:** does the result in “owner 2026-12-08), Critical speeding up as an early warning signal of regime switching” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** The use of critical slowing down as an early warning indicator for regime switching in observations from stochastic environments and noisy dynamical models has been widely studied and implemented in recent years.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), Critical speeding up as an early warning signal of regime switching](http://arxiv.org/abs/1901.08084v1)
- cross-read: [Early warning of road icing from antecedent meteorological conditions without consistent critical slowing down](http://arxiv.org/abs/2609.33528v1)
- cross-read: [Early warning signals: The charted and uncharted territories](http://arxiv.org/abs/1305.6700v1)
- cross-read: [Critical Slowing Down and Defect Formation](http://arxiv.org/abs/hep-ph/9902363v1)
- cross-read: [Re-feeding Is Not Replaying: Measuring Replay Noise in Counterfactual Token-Credit Estimation](https://www.semanticscholar.org/paper/5db9e3b246c8f97c80559d86313422cc727abd41)
- cross-read: [Q-SDL Technical Report 2026-01: A shot-noise normalizer near zero at sparsity s ≥ 2: tail blow-up of a normalized reconstruction proxy, and a Hadamard-test normalizer that kept the tails bounded](https://www.semanticscholar.org/paper/172d700ab0a3202b186358ec6b4fff28fa2916cc)

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_006 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), Statements of conformity provided by laboratories

**Gap:** the sample splits on this claim — 2 corroborating / 2 contradicting readings, beta 0.50.

**Question:** does the result in “owner 2026-12-08), Statements of conformity provided by laboratories” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** When required to provide a statement of conformity, the laboratory shall agree with its customer on the specification and decision rule to be applied.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), Statements of conformity provided by laboratories](https://www.semanticscholar.org/paper/471a20ee383db63d47d49af8d1e4120c63422b4d)
- cross-read: [Measurement Uncertainty and Compliance Evaluation Applied to Natural Gas Moisture](https://www.semanticscholar.org/paper/e0607bdf59a68f84543167d05101e4af6eec309e)
- cross-read: [Multivariate Guard-Bands and Total Risk Assessment on Multiparameter Evaluations with Correlated and Uncorrelated Measured Values](https://www.semanticscholar.org/paper/b3f7dd26c0a052cff026bbb5670f66fb8ac45cdf)
- cross-read: [AQbD-Based HPLC Method Development, LC-MS/MS Characterization, and Bivariate Conformity Assessment for Estradiol Valerate and Norethisterone Enanthate in Injectable Contraceptives](https://www.semanticscholar.org/paper/98ccba99ecba5f1f85cb44626e8944f66de8b4b1)
- cross-read: [PRACTICAL APPROACH TO CALCULATING PROBABILITY OF FALSE ACCEPT FOR DECISION RULES IN CONFORMITY ASSESSMENT](https://doi.org/10.21474/ijar01/22669)

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_018 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), Critical Slowing Down and Defect Formation

**Gap:** the sample splits on this claim — 3 corroborating / 1 contradicting readings, beta 0.67.

**Question:** does the result in “owner 2026-12-08), Critical Slowing Down and Defect Formation” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** The formation of topological defects in a second order phase transition in the early universe is an out-of-equilibrium process.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), Critical Slowing Down and Defect Formation](http://arxiv.org/abs/hep-ph/9902363v1)
- cross-read: [Early warning of road icing from antecedent meteorological conditions without consistent critical slowing down](http://arxiv.org/abs/2609.33528v1)
- cross-read: [Early warning signals: The charted and uncharted territories](http://arxiv.org/abs/1305.6700v1)
- cross-read: [Re-feeding Is Not Replaying: Measuring Replay Noise in Counterfactual Token-Credit Estimation](https://www.semanticscholar.org/paper/5db9e3b246c8f97c80559d86313422cc727abd41)
- cross-read: [Single-Defect-Trained PRPD CNN for Multi-Label Diagnosis of Coexisting Partial Discharge Defects in Gas-Insulated Switchgear](https://www.semanticscholar.org/paper/4d9d8ccff0e85608c06ad52b6d704dfa9c8b7d50)

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_008 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), Conformity assessment of processes and lots in the framework of JCGM 106:2012

**Gap:** the sample splits on this claim — 3 corroborating / 1 contradicting readings, beta 0.67.

**Question:** does the result in “owner 2026-12-08), Conformity assessment of processes and lots in the framework of JCGM 106:2012” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** ISO/IEC 17000:2020 defines conformity assessment as an "activity to determine whether specified requirements relating to a product, process, system, person or body are fulfilled".

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), Conformity assessment of processes and lots in the framework of JCGM 106:2012](http://arxiv.org/abs/2409.11912v1)
- cross-read: [A Review of Measurement System Uncertainty Handoffs Across the Manufacturing Decision Lifecycle](http://arxiv.org/abs/2611.11743v1)
- cross-read: [The importance of measurement uncertainty during gauge block calibration in determining compliance with specifications](https://www.semanticscholar.org/paper/ceeef58e7fdfa4789c3f733fc01062e1ed1e24ce)
- cross-read: [AQbD-Based HPLC Method Development, LC-MS/MS Characterization, and Bivariate Conformity Assessment for Estradiol Valerate and Norethisterone Enanthate in Injectable Contraceptives](https://www.semanticscholar.org/paper/98ccba99ecba5f1f85cb44626e8944f66de8b4b1)
- cross-read: [PRACTICAL APPROACH TO CALCULATING PROBABILITY OF FALSE ACCEPT FOR DECISION RULES IN CONFORMITY ASSESSMENT](https://doi.org/10.21474/ijar01/22669)

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_009 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), Modeling and Detection of Critical Slowing Down in Epileptic Dynamics

**Gap:** the sample splits on this claim — 3 corroborating / 1 contradicting readings, beta 0.67.

**Question:** does the result in “owner 2026-12-08), Modeling and Detection of Critical Slowing Down in Epileptic Dynamics” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Epilepsy is a common neurological disorder characterized by abrupt seizures.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), Modeling and Detection of Critical Slowing Down in Epileptic Dynamics](http://arxiv.org/abs/2411.06808v1)
- cross-read: [Managing Uncertainty in Rule Based Cognitive Models](http://arxiv.org/abs/1304.1083v1)
- cross-read: [Early warning signals: The charted and uncharted territories](http://arxiv.org/abs/1305.6700v1)
- cross-read: [Critical Slowing Down and Defect Formation](http://arxiv.org/abs/hep-ph/9902363v1)
- cross-read: [Critical slowing down at the neuromuscular junction: an early-warning framework for amyotrophic lateral sclerosis](https://doi.org/10.21203/rs.3.rs-10642034/v1)

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_015 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), Multivariate Guard-Bands and Total Risk Assessment on Multiparameter Evaluations with Corre

**Gap:** the sample splits on this claim — 3 corroborating / 1 contradicting readings, beta 0.67.

**Question:** does the result in “owner 2026-12-08), Multivariate Guard-Bands and Total Risk Assessment on Multiparameter Evaluations with Correlated and Uncorrelated Measured Values” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** The quality, efficacy, and safety of medicines are usually verified by analytical results.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), Multivariate Guard-Bands and Total Risk Assessment on Multiparameter Evaluations with Correlated and Uncorrelated Measured Values](https://www.semanticscholar.org/paper/b3f7dd26c0a052cff026bbb5670f66fb8ac45cdf)
- cross-read: [Measurement Uncertainty and Information Enabled Decision Making](https://www.semanticscholar.org/paper/bbcf06f78e79dee15739bdb8bdfd9d1cf309878e)
- cross-read: [Measurement Uncertainty and Compliance Evaluation Applied to Natural Gas Moisture](https://www.semanticscholar.org/paper/e0607bdf59a68f84543167d05101e4af6eec309e)
- cross-read: [AQbD-Based HPLC Method Development, LC-MS/MS Characterization, and Bivariate Conformity Assessment for Estradiol Valerate and Norethisterone Enanthate in Injectable Contraceptives](https://www.semanticscholar.org/paper/98ccba99ecba5f1f85cb44626e8944f66de8b4b1)
- cross-read: [Re-feeding Is Not Replaying: Measuring Replay Noise in Counterfactual Token-Credit Estimation](https://www.semanticscholar.org/paper/5db9e3b246c8f97c80559d86313422cc727abd41)

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_019 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), A Review of Measurement System Uncertainty Handoffs Across the Manufacturing Decision Lifec

**Gap:** the sample splits on this claim — 2 corroborating / 1 contradicting readings, beta 0.60.

**Question:** does the result in “owner 2026-12-08), A Review of Measurement System Uncertainty Handoffs Across the Manufacturing Decision Lifecycle” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Measurement systems generate uncertain information that downstream manufacturing decisions often consume as if fixed.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), A Review of Measurement System Uncertainty Handoffs Across the Manufacturing Decision Lifecycle](http://arxiv.org/abs/2611.11743v1)
- cross-read: [An automated differential-pressure tester for medical face masks: measurement model, uncertainty budget and conformity decision rules](https://doi.org/10.2139/ssrn.7611596)
- cross-read: [Uncertainty aware BIM and extended reality construction quality inspection using Monte Carlo conformity assessment](https://www.semanticscholar.org/paper/38c6495e3dca24fd6f377ea1116034948d121875)
- cross-read: [Re-feeding Is Not Replaying: Measuring Replay Noise in Counterfactual Token-Credit Estimation](https://www.semanticscholar.org/paper/5db9e3b246c8f97c80559d86313422cc727abd41)

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_020 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), The importance of measurement uncertainty during gauge block calibration in determining com

**Gap:** the sample splits on this claim — 1 corroborating / 2 contradicting readings, beta 0.40, reformulated 1×.

**Question:** does the result in “owner 2026-12-08), The importance of measurement uncertainty during gauge block calibration in determining compliance with specifications” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** This article deals with selected problems related to the calibration of gauge blocks.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), The importance of measurement uncertainty during gauge block calibration in determining compliance with specifications](https://www.semanticscholar.org/paper/ceeef58e7fdfa4789c3f733fc01062e1ed1e24ce)
- cross-read: [Measurement Uncertainty and Information Enabled Decision Making](https://www.semanticscholar.org/paper/bbcf06f78e79dee15739bdb8bdfd9d1cf309878e)
- cross-read: [Measurement Uncertainty and Compliance Evaluation Applied to Natural Gas Moisture](https://www.semanticscholar.org/paper/e0607bdf59a68f84543167d05101e4af6eec309e)
- cross-read: [An automated differential-pressure tester for medical face masks: measurement model, uncertainty budget and conformity decision rules](https://doi.org/10.2139/ssrn.7611596)
- cross-read: [Uncertainty aware BIM and extended reality construction quality inspection using Monte Carlo conformity assessment](https://www.semanticscholar.org/paper/38c6495e3dca24fd6f377ea1116034948d121875)
- cross-read: [Multivariate Guard-Bands and Total Risk Assessment on Multiparameter Evaluations with Correlated and Uncorrelated Measured Values](https://www.semanticscholar.org/paper/b3f7dd26c0a052cff026bbb5670f66fb8ac45cdf)
- cross-read: [PRACTICAL APPROACH TO CALCULATING PROBABILITY OF FALSE ACCEPT FOR DECISION RULES IN CONFORMITY ASSESSMENT](https://doi.org/10.21474/ijar01/22669)
- … 3 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_021 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), Uncertainty aware BIM and extended reality construction quality inspection using Monte Carl

**Gap:** the sample splits on this claim — 2 corroborating / 1 contradicting readings, beta 0.60, reformulated 1×.

**Question:** does the result in “owner 2026-12-08), Uncertainty aware BIM and extended reality construction quality inspection using Monte Carlo conformity assessment” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Building Information Modeling (BIM) can connect construction components, responsibilities, inspection criteria, and quality records, but augmented and mixed reality overlays introduce spatial uncertainty that may alter conformity decisions.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), Uncertainty aware BIM and extended reality construction quality inspection using Monte Carlo conformity assessment](https://www.semanticscholar.org/paper/38c6495e3dca24fd6f377ea1116034948d121875)
- cross-read: [Managing Uncertainty in Rule Based Cognitive Models](http://arxiv.org/abs/1304.1083v1)
- cross-read: [A Review of Measurement System Uncertainty Handoffs Across the Manufacturing Decision Lifecycle](http://arxiv.org/abs/2611.11743v1)
- cross-read: [Measurement Uncertainty and Information Enabled Decision Making](https://www.semanticscholar.org/paper/bbcf06f78e79dee15739bdb8bdfd9d1cf309878e)
- cross-read: [Measurement Uncertainty and Compliance Evaluation Applied to Natural Gas Moisture](https://www.semanticscholar.org/paper/e0607bdf59a68f84543167d05101e4af6eec309e)
- cross-read: [An automated differential-pressure tester for medical face masks: measurement model, uncertainty budget and conformity decision rules](https://doi.org/10.2139/ssrn.7611596)
- cross-read: [Multivariate Guard-Bands and Total Risk Assessment on Multiparameter Evaluations with Correlated and Uncorrelated Measured Values](https://www.semanticscholar.org/paper/b3f7dd26c0a052cff026bbb5670f66fb8ac45cdf)
- … 5 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_017 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), Rater Agreement – Weighted Kappa

**Gap:** the sample splits on this claim — 2 corroborating / 1 contradicting readings, beta 0.60.

**Question:** does the result in “owner 2026-12-08), Rater Agreement – Weighted Kappa” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Abstract One of the characteristics of Cohen's kappa (κ) is that any discrepancy between raters is equally weighted as zero.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), Rater Agreement – Weighted Kappa](https://doi.org/10.1002/9781118445112.stat06162)
- cross-read: [Critical Slowing Down in the Geomagnetic Ap Index as an Early Warning Signal for Major Geomagnetic Storms](https://doi.org/10.5194/egusphere-2026-1716)
- cross-read: [Investigation of the Inter-Rater Reliability between Large Language Models and Human Raters in Qualitative Analysis](http://arxiv.org/abs/2508.14764v2)
- cross-read: [Re-feeding Is Not Replaying: Measuring Replay Noise in Counterfactual Token-Credit Estimation](https://www.semanticscholar.org/paper/5db9e3b246c8f97c80559d86313422cc727abd41)

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_011 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), Critical slowing down at the neuromuscular junction: an early-warning framework for amyotro

**Gap:** the sample splits on this claim — 2 corroborating / 1 contradicting readings, beta 0.60.

**Question:** does the result in “owner 2026-12-08), Critical slowing down at the neuromuscular junction: an early-warning framework for amyotrophic lateral sclerosis” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Abstract Objective.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), Critical slowing down at the neuromuscular junction: an early-warning framework for amyotrophic lateral sclerosis](https://doi.org/10.21203/rs.3.rs-10642034/v1)
- cross-read: [Early warning of road icing from antecedent meteorological conditions without consistent critical slowing down](http://arxiv.org/abs/2609.33528v1)
- cross-read: [Early warning signals: The charted and uncharted territories](http://arxiv.org/abs/1305.6700v1)
- cross-read: [Critical Slowing Down and Defect Formation](http://arxiv.org/abs/hep-ph/9902363v1)

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_012 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), Wealth Thermalization Phase Transition Early-Warning Signals of Critical Slowing Down: Theo

**Gap:** the sample splits on this claim — 2 corroborating / 1 contradicting readings, beta 0.60.

**Question:** does the result in “owner 2026-12-08), Wealth Thermalization Phase Transition Early-Warning Signals of Critical Slowing Down: Theory, Quantification, and an Actionable Dashboard-An Econophysics Perspective” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** The extreme inequality of wealth distribution has become a core manifestation of global systemic risk.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), Wealth Thermalization Phase Transition Early-Warning Signals of Critical Slowing Down: Theory, Quantification, and an Actionable Dashboard-An Econophysics Perspective](https://doi.org/10.2139/ssrn.6652299)
- cross-read: [Early warning of road icing from antecedent meteorological conditions without consistent critical slowing down](http://arxiv.org/abs/2609.33528v1)
- cross-read: [Early warning signals: The charted and uncharted territories](http://arxiv.org/abs/1305.6700v1)
- cross-read: [Critical Slowing Down and Defect Formation](http://arxiv.org/abs/hep-ph/9902363v1)

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_022 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), Application of the Bayesian Conformity Assessment Framework from JCGM 106:2012 for Lot Insp

**Gap:** the sample splits on this claim — 2 corroborating / 1 contradicting readings, beta 0.60, reformulated 1×.

**Question:** does the result in “owner 2026-12-08), Application of the Bayesian Conformity Assessment Framework from JCGM 106:2012 for Lot Inspection on the Basis of Single Items” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** The ISO 2859 and ISO 3951 series provide acceptance sampling procedures for lot inspection, allowing both sample size and acceptance rule to be determined, starting from a specific value either for the consumer or producer risk.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), Application of the Bayesian Conformity Assessment Framework from JCGM 106:2012 for Lot Inspection on the Basis of Single Items](https://doi.org/10.20944/preprints202206.0032.v1)
- cross-read: [Measurement Uncertainty and Information Enabled Decision Making](https://www.semanticscholar.org/paper/bbcf06f78e79dee15739bdb8bdfd9d1cf309878e)
- cross-read: [The importance of measurement uncertainty during gauge block calibration in determining compliance with specifications](https://www.semanticscholar.org/paper/ceeef58e7fdfa4789c3f733fc01062e1ed1e24ce)
- cross-read: [Measurement Uncertainty and Compliance Evaluation Applied to Natural Gas Moisture](https://www.semanticscholar.org/paper/e0607bdf59a68f84543167d05101e4af6eec309e)
- cross-read: [An automated differential-pressure tester for medical face masks: measurement model, uncertainty budget and conformity decision rules](https://doi.org/10.2139/ssrn.7611596)
- cross-read: [Conformity assessment of processes and lots in the framework of JCGM 106:2012](http://arxiv.org/abs/2409.11912v1)
- cross-read: [Uncertainty aware BIM and extended reality construction quality inspection using Monte Carlo conformity assessment](https://www.semanticscholar.org/paper/38c6495e3dca24fd6f377ea1116034948d121875)
- … 8 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_013 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), Conformity Assessments and Post-market Monitoring: A Guide to the Role of Auditing in the P

**Gap:** the sample splits on this claim — 2 corroborating / 1 contradicting readings, beta 0.60.

**Question:** does the result in “owner 2026-12-08), Conformity Assessments and Post-market Monitoring: A Guide to the Role of Auditing in the Proposed European AI Regulation” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** The proposed European Artificial Intelligence Act (AIA) is the first attempt to elaborate a general legal framework for AI carried out by any major global economy.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), Conformity Assessments and Post-market Monitoring: A Guide to the Role of Auditing in the Proposed European AI Regulation](http://arxiv.org/abs/2111.05071v1)
- cross-read: [Measurement Uncertainty and Information Enabled Decision Making](https://www.semanticscholar.org/paper/bbcf06f78e79dee15739bdb8bdfd9d1cf309878e)
- cross-read: [Uncertainty aware BIM and extended reality construction quality inspection using Monte Carlo conformity assessment](https://www.semanticscholar.org/paper/38c6495e3dca24fd6f377ea1116034948d121875)
- cross-read: [AQbD-Based HPLC Method Development, LC-MS/MS Characterization, and Bivariate Conformity Assessment for Estradiol Valerate and Norethisterone Enanthate in Injectable Contraceptives](https://www.semanticscholar.org/paper/98ccba99ecba5f1f85cb44626e8944f66de8b4b1)

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_023 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), Understanding the Ramifications of Important Proposed Changes to Decision Rules in Three St

**Gap:** the sample splits on this claim — 2 corroborating / 1 contradicting readings, beta 0.60, reformulated 1×.

**Question:** does the result in “owner 2026-12-08), Understanding the Ramifications of Important Proposed Changes to Decision Rules in Three Standrads within ISO and ASME” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Decision rules define how measurement uncertainty is used (in conjunction with measured values and specification zones) to make acceptance or rejection decisions of products.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), Understanding the Ramifications of Important Proposed Changes to Decision Rules in Three Standrads within ISO and ASME](https://www.semanticscholar.org/paper/c196ed6582ad19e827570cab6e4ef411aa68d1a4)
- cross-read: [A Review of Measurement System Uncertainty Handoffs Across the Manufacturing Decision Lifecycle](http://arxiv.org/abs/2611.11743v1)
- cross-read: [Measurement Uncertainty and Information Enabled Decision Making](https://www.semanticscholar.org/paper/bbcf06f78e79dee15739bdb8bdfd9d1cf309878e)
- cross-read: [The importance of measurement uncertainty during gauge block calibration in determining compliance with specifications](https://www.semanticscholar.org/paper/ceeef58e7fdfa4789c3f733fc01062e1ed1e24ce)
- cross-read: [Measurement Uncertainty and Compliance Evaluation Applied to Natural Gas Moisture](https://www.semanticscholar.org/paper/e0607bdf59a68f84543167d05101e4af6eec309e)
- cross-read: [An automated differential-pressure tester for medical face masks: measurement model, uncertainty budget and conformity decision rules](https://doi.org/10.2139/ssrn.7611596)
- cross-read: [Multivariate Guard-Bands and Total Risk Assessment on Multiparameter Evaluations with Correlated and Uncorrelated Measured Values](https://www.semanticscholar.org/paper/b3f7dd26c0a052cff026bbb5670f66fb8ac45cdf)
- … 7 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_014 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), Critical Slowing Down in the Geomagnetic Ap Index as an Early Warning Signal for Major Geom

**Gap:** the sample splits on this claim — 2 corroborating / 1 contradicting readings, beta 0.60.

**Question:** does the result in “owner 2026-12-08), Critical Slowing Down in the Geomagnetic Ap Index as an Early Warning Signal for Major Geomagnetic Storms” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Abstract.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), Critical Slowing Down in the Geomagnetic Ap Index as an Early Warning Signal for Major Geomagnetic Storms](https://doi.org/10.5194/egusphere-2026-1716)
- cross-read: [Early warning of road icing from antecedent meteorological conditions without consistent critical slowing down](http://arxiv.org/abs/2609.33528v1)
- cross-read: [Early warning signals: The charted and uncharted territories](http://arxiv.org/abs/1305.6700v1)
- cross-read: [Critical Slowing Down and Defect Formation](http://arxiv.org/abs/hep-ph/9902363v1)

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_016 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), Early warning in egg production curves from commercial hens: A SVM approach

**Gap:** the sample splits on this claim — 1 corroborating / 1 contradicting readings, beta 0.50.

**Question:** does the result in “owner 2026-12-08), Early warning in egg production curves from commercial hens: A SVM approach” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Artificial Intelligence allows the improvement of our daily life, for instance, speech and handwritten text recognition, real time translation and weather forecasting are common used applications.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), Early warning in egg production curves from commercial hens: A SVM approach](http://arxiv.org/abs/1904.03987v1)
- cross-read: [Early warning of road icing from antecedent meteorological conditions without consistent critical slowing down](http://arxiv.org/abs/2609.33528v1)
- cross-read: [Early warning signals: The charted and uncharted territories](http://arxiv.org/abs/1305.6700v1)

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_024 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), Single-Defect-Trained PRPD CNN for Multi-Label Diagnosis of Coexisting Partial Discharge De

**Gap:** the sample splits on this claim — 1 corroborating / 1 contradicting readings, beta 0.50.

**Question:** does the result in “owner 2026-12-08), Single-Defect-Trained PRPD CNN for Multi-Label Diagnosis of Coexisting Partial Discharge Defects in Gas-Insulated Switchgear” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Phase-resolved partial discharge (PRPD) analysis is widely used to diagnose insulation defects in gas-insulated switchgear (GIS).

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), Single-Defect-Trained PRPD CNN for Multi-Label Diagnosis of Coexisting Partial Discharge Defects in Gas-Insulated Switchgear](https://www.semanticscholar.org/paper/4d9d8ccff0e85608c06ad52b6d704dfa9c8b7d50)
- cross-read: [An automated differential-pressure tester for medical face masks: measurement model, uncertainty budget and conformity decision rules](https://doi.org/10.2139/ssrn.7611596)
- cross-read: [Re-feeding Is Not Replaying: Measuring Replay Noise in Counterfactual Token-Credit Estimation](https://www.semanticscholar.org/paper/5db9e3b246c8f97c80559d86313422cc727abd41)

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_025 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), Critical slowing down in hive temperature does not provide actionable early warnings of hon

**Gap:** the sample splits on this claim — 1 corroborating / 1 contradicting readings, beta 0.50, reformulated 1×.

**Question:** does the result in “owner 2026-12-08), Critical slowing down in hive temperature does not provide actionable early warnings of honey bee colony collapse” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Early warning signals (EWS) based on critical slowing down (CSD) have been proposed as model-independent indicators of approaching ecological regime shifts and may help anticipate honeybee colony collapse.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), Critical slowing down in hive temperature does not provide actionable early warnings of honey bee colony collapse](http://arxiv.org/abs/2611.27766v1)
- cross-read: [Measurement Uncertainty and Information Enabled Decision Making](https://www.semanticscholar.org/paper/bbcf06f78e79dee15739bdb8bdfd9d1cf309878e)
- cross-read: [Early warning of road icing from antecedent meteorological conditions without consistent critical slowing down](http://arxiv.org/abs/2609.33528v1)
- cross-read: [Early warning signals: The charted and uncharted territories](http://arxiv.org/abs/1305.6700v1)
- cross-read: [Early warning in egg production curves from commercial hens: A SVM approach](http://arxiv.org/abs/1904.03987v1)
- cross-read: [Critical Slowing Down and Defect Formation](http://arxiv.org/abs/hep-ph/9902363v1)
- cross-read: [Critical Slowing Down in the Geomagnetic Ap Index as an Early Warning Signal for Major Geomagnetic Storms](https://doi.org/10.5194/egusphere-2026-1716)
- … 3 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_026 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), An automated differential-pressure tester for medical face masks: measurement model, uncert

**Gap:** the sample splits on this claim — 1 corroborating / 1 contradicting readings, beta 0.50, reformulated 1×.

**Question:** does the result in “owner 2026-12-08), An automated differential-pressure tester for medical face masks: measurement model, uncertainty budget and conformity decision rules” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Breathability, the differential pressure across a defined test area at a controlled air flow, is a mandatory characteristic of medical face masks in EN 14683 and TIS 2424-2562, and the 2025 revision imposes explicit accuracy requirements on its instrumentation for the first time.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), An automated differential-pressure tester for medical face masks: measurement model, uncertainty budget and conformity decision rules](https://doi.org/10.2139/ssrn.7611596)
- cross-read: [Measurement Uncertainty and Information Enabled Decision Making](https://www.semanticscholar.org/paper/bbcf06f78e79dee15739bdb8bdfd9d1cf309878e)
- cross-read: [The importance of measurement uncertainty during gauge block calibration in determining compliance with specifications](https://www.semanticscholar.org/paper/ceeef58e7fdfa4789c3f733fc01062e1ed1e24ce)
- cross-read: [Measurement Uncertainty and Compliance Evaluation Applied to Natural Gas Moisture](https://www.semanticscholar.org/paper/e0607bdf59a68f84543167d05101e4af6eec309e)
- cross-read: [Uncertainty aware BIM and extended reality construction quality inspection using Monte Carlo conformity assessment](https://www.semanticscholar.org/paper/38c6495e3dca24fd6f377ea1116034948d121875)
- cross-read: [Multivariate Guard-Bands and Total Risk Assessment on Multiparameter Evaluations with Correlated and Uncorrelated Measured Values](https://www.semanticscholar.org/paper/b3f7dd26c0a052cff026bbb5670f66fb8ac45cdf)
- cross-read: [AQbD-Based HPLC Method Development, LC-MS/MS Characterization, and Bivariate Conformity Assessment for Estradiol Valerate and Norethisterone Enanthate in Injectable Contraceptives](https://www.semanticscholar.org/paper/98ccba99ecba5f1f85cb44626e8944f66de8b4b1)
- … 4 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

### EGD_027 · EMPIRICAL · `UNDER_STUDY` — owner 2026-12-08), How uncertain can (geometric) measurements be for a conformity and non-conformity assessmen

**Gap:** the sample mostly contradicts this claim — 0 corroborating / 2 contradicting readings, beta 0.25, reformulated 1×.

**Question:** does the result in “owner 2026-12-08), How uncertain can (geometric) measurements be for a conformity and non-conformity assessment?” hold under its stated conditions, and which condition separates the sources that disagree?

**Claim as extracted:** Abstract The document JCGM 106:2012 outlines two probability-based approaches for evaluate the conformity or non-conformity of a measured value with a specification in Chapters 7 and 8.

**Disciplines:** metrology, measurement uncertainty, engineering standards, reliability engineering

**Existing record:**
- source: [owner 2026-12-08), How uncertain can (geometric) measurements be for a conformity and non-conformity assessment?](https://www.semanticscholar.org/paper/20dfe96cae243c1cb4d09657dc48026926431bd6)
- cross-read: [A Review of Measurement System Uncertainty Handoffs Across the Manufacturing Decision Lifecycle](http://arxiv.org/abs/2611.11743v1)
- cross-read: [Measurement Uncertainty and Information Enabled Decision Making](https://www.semanticscholar.org/paper/bbcf06f78e79dee15739bdb8bdfd9d1cf309878e)
- cross-read: [The importance of measurement uncertainty during gauge block calibration in determining compliance with specifications](https://www.semanticscholar.org/paper/ceeef58e7fdfa4789c3f733fc01062e1ed1e24ce)
- cross-read: [Measurement Uncertainty and Compliance Evaluation Applied to Natural Gas Moisture](https://www.semanticscholar.org/paper/e0607bdf59a68f84543167d05101e4af6eec309e)
- cross-read: [An automated differential-pressure tester for medical face masks: measurement model, uncertainty budget and conformity decision rules](https://doi.org/10.2139/ssrn.7611596)
- cross-read: [Uncertainty aware BIM and extended reality construction quality inspection using Monte Carlo conformity assessment](https://www.semanticscholar.org/paper/38c6495e3dca24fd6f377ea1116034948d121875)
- … 6 more in `data/findings_log.jsonl`

**Run:** [Protocol R — Replication split](#protocol-r)

#### Markers — untested in this sample

No source in the sample spoke to these. That is a fact about the sample, not about the claim.

- owner 2026-12-08), An investigation on using measurement uncertainty as decision rule for statement of conformity — [source](https://doi.org/10.11144/javeriana.sc26-2.aiou)
- owner 2026-12-08), Assessment of conformity, decision rules and risk analysis — [source](https://doi.org/10.1515/teme-2014-1007)
- owner 2026-12-08), Early warning of road icing from antecedent meteorological conditions without consistent critical slowing down — [source](http://arxiv.org/abs/2609.33528v1)
- owner 2026-12-08), Measurement Uncertainty and Information Enabled Decision Making — [source](https://www.semanticscholar.org/paper/bbcf06f78e79dee15739bdb8bdfd9d1cf309878e)
- owner 2026-12-08), Minibatch Heavy-Ball SGD at Finite Dimension: Exact Threshold, Rate and Critical Slowing Down — [source](https://doi.org/10.20944/preprints202611.0867.v1)
- owner 2026-12-08), PRACTICAL APPROACH TO CALCULATING PROBABILITY OF FALSE ACCEPT FOR DECISION RULES IN CONFORMITY ASSESSMENT — [source](https://doi.org/10.21474/ijar01/22669)
- owner 2026-12-08), Risk analysis in conformity assessment of positive displacement flowmeter — [source](https://www.semanticscholar.org/paper/f0504493ba3399115048935dfa1a2a29edaf022a)

<a id="retired-ids"></a>

## Retired ids

Ids that no longer qualify as open (claim resolved, retired off-scope, or re-staked). Kept so a citation never points at a reused id.

- `CFA_001` · contested · last seen 2026-12-07 · On Verbalized Confidence Scores for LLMs
- `CFA_002` · contested · last seen 2026-10-08 · DiscoUQ: Structured Disagreement Analysis for Uncertainty Quantification in LLM Agent Ensembles
- `CFA_003` · contested · last seen 2026-10-08 · Calibrating the Confidence of Large Language Models by Eliciting Fidelity
- `CFA_004` · contested · last seen 2026-10-08 · Herd Behavior: Investigating Peer Influence in LLM-based Multi-Agent Systems
- `CFA_005` · contested · last seen 2026-11-02 · MameLoshnLM: Yiddish Language Model and Evaluation Benchmark
- `CFA_020` · contested · last seen 2026-12-07 · From Calibrated Confidence to Calibrated Reliance: Human-Aware Confidence Communication for AI-Assisted Decisi
- `CFA_022` · contested · last seen 2026-12-07 · APEX-EM: Non-Parametric Online Learning for Autonomous Agents via Structured Procedural-Episodic Experience Re
- `CFA_025` · contradicted · last seen 2026-11-02 · From Sampling to Cognition: Modeling Internal Cognitive Confidence in Language Models for Robust Uncertainty C
- `CFA_026` · contradicted · last seen 2026-11-16 · The Calibration Gap: Model-Specific Confidence Thresholds for Reliable Customer Service LLMs
- `CFA_028` · contradicted · last seen 2026-12-07 · Agent-ToM: Learning to Monitor Autonomous LLM Agents via Theory-of-Mind Reasoning
- `CFA_036` · contradicted · last seen 2026-11-02 · Cost-Calibrated Escalation: Learning Confidence-to-Tier Routing Policies for LLM-Assisted SOC Triage Under SLA
- `CFA_037` · contested · last seen 2026-11-30 · Confidence Comes from Experience: Experiential Confidence Estimation from Reasoning to Agents
- `CFA_038` · contested · last seen 2026-11-16 · Confidence and Calibration of Activation Oracles for Reliable Interpretation of Language Model Internals
- `CFA_042` · contradicted · last seen 2026-11-16 · Hallucination Detection and Confidence Calibration for Large Language Model Outputs: Reproducible Experiments 
- `CFA_043` · contradicted · last seen 2026-11-16 · On Verbalized Confidence Scores for LLMs
- `CFA_044` · contradicted · last seen 2026-11-30 · Confidence Composition for Multiagent Language Model Systems
- `CFA_048` · contested · last seen 2026-12-07 · Hallucination Detection and Confidence Calibration for Large Language Model Outputs: Reproducible Experiments 
- `CFA_049` · contested · last seen 2026-12-07 · The Calibration Gap: Model-Specific Confidence Thresholds for Reliable Customer Service LLMs
- `CFA_050` · contested · last seen 2026-12-07 · XChronos OS as a Temporal-operating Layer: Architecture, Falsifiable Hypotheses, and an Experimental Program f
- `CFA_051` · contested · last seen 2026-12-07 · SearchJev: A Fast and Calibrated System-1 Model for Search Agents
- `CFA_052` · contested · last seen 2026-12-07 · Mathematical Analysis of Hallucination Dynamics in Large Language Models: Uncertainty Quantification, Advanced
- `CFA_053` · contested · last seen 2026-12-07 · Efficiency Hallucination: Formalizing and Measuring Behavioral Calibration in LLM-Based Code Optimization
- `CFA_055` · contested · last seen 2026-12-07 · Comparative Evaluation of Confidence Calibration and Selective Abstention Across Heterogeneous Security Decisi
- `CFA_056` · contested · last seen 2026-12-07 · SearchJev: A Calibrated System-1 Model for Search Agents
- `EGD_001` · contested · last seen 2026-12-15 · owner 2026-12-08), Minibatch Heavy-Ball SGD at Finite Dimension: Exact Threshold, Rate and Critical Slowing Do
- `EGD_002` · contested · last seen 2026-12-15 · owner 2026-12-08), Early warning of road icing from antecedent meteorological conditions without consistent cr
- `EGD_003` · contested · last seen 2026-12-15 · owner 2026-12-08), Effect of rate of change of parameter on early warning signals for critical transitions
- `EGD_007` · contested · last seen 2026-12-15 · owner 2026-12-08), No evidence for critical slowing down prior to human epileptic seizures
- `HVD_001` · contested · last seen 2026-12-07 · Causal Discovery in High-Dimensional Time Series with Latent Confounders via Score-Based Diffusion Models
- `HVD_007` · contradicted · last seen 2026-12-07 · Addressing Information Asymmetry: Deep Temporal Causality Discovery for Mixed Time Series
- `RVC_001` · contested · last seen 2026-12-07 · The Good Algorithmic Regulator Theorem: Model It, Transmit It, or Leave It in the World
