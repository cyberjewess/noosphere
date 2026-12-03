# Research Hypotheses

> Status: **Refined draft v0.1**, 2026-12-03. Starts from the handoff's H1–H7. The changes are explained in [handoff-review](handoff-review.md). Each hypothesis states a **comparison**, because a hypothesis without a baseline cannot fail.

## Summary

| ID | Short name | MVP? | Role |
|---|---|---|---|
| H0 | Signal sufficiency | **Pre-MVP** | Precondition: the corpus contains sensemaking-relevant signal |
| H1 | Emergent structure beats clustering | **MVP (primary)** | |
| H2 | Cumulative understanding | **MVP (primary)** | |
| H4 | Inspectable knowledge | **MVP (primary)** | |
| H8 | Plurality preservation *(new)* | **MVP (primary)** | |
| H7 | Human usefulness | **MVP (primary, as the umbrella outcome)** | |
| H3 | Computational selectivity | MVP (secondary, measure only) | Full test needs scale |
| H9 | Correctable provenance *(new)* | MVP (secondary) | Deletion/correction propagation |
| H5 | Federated intelligence | Later (Stage 5) | |
| H6 | Semantic compression | Later (Stage 5) | |

## Statements

### H0 — Signal sufficiency (precondition)
*A bounded corpus can be defined in which a meaningful share of observations bear on a sensemaking question the researcher cares about.*
- **Test:** manually label a random sample of about 200 observations from the candidate corpus as relevant or irrelevant to the question, and informative or not.
- **Fails if:** the relevant share is so low that even a perfect engine has little to work with. In that case, change the corpus or the question, not the architecture.

### H1 — Emergent structure (comparative)
*Structures the engine derives (accounts, claims, relations, questions, disagreements) help a domain-knowledgeable reader understand the phenomenon better than conventional topic clusters over the same corpus, with no domain taxonomy supplied.*
- **Baselines:** BERTopic (dynamic or online), embedding clustering with LLM labels.
- **Measure:** blind pairwise preference plus task-based questions (see [methodology](../evaluation/methodology.md)). Also: structure stability under small prompt changes (are we observing the corpus or the prompt?).

### H2 — Cumulative understanding
*Over a time-ordered replay, the engine's state at time t is more accurate, complete and useful than at t−k. It reaches the quality of a from-scratch synthesis over all data up to t at lower marginal cost, without degrading over long horizons.*
- **Baselines:** periodic one-shot synthesis over the full window (the long-context baseline); LLM Wiki-style recursive page editing.
- **Fails if:** quality plateaus or declines with accumulation (drift, bloat, erosion) relative to the one-shot baseline.

### H3 — Computational selectivity (secondary in MVP)
*Cheap semantic operations can decide when expensive reasoning is warranted, reducing expensive calls by a large factor with small quality loss compared with synthesizing on every change.*
- **MVP scope:** log every routing decision and its cost. Run one ablation: trigger policy vs. "synthesize on every batch".
- **Full test:** later, at scale or across engines.

### H4 — Inspectable knowledge
*For any statement in any derived object, the researcher can quickly see the supporting observations, how the statement was produced, and its revision history, and can correct it, with the correction recorded and taking effect.*
- **Measure:** time and steps per audit; grounding precision (share of synthesis statements supported by their cited evidence); share of corrections that persist across later revisions.

### H8 — Plurality preservation *(new)*
*When syntheses are regenerated from a persistent evidence layer, the engine keeps distinct positions (including minority ones) at a significantly higher rate than recursive summarization or one-shot summarization of the same corpus.*
- **Why new:** recent literature shows LLM summarization erases minority positions and recursion makes it worse (see [landscape §D](landscape.md#d-summarization-plurality-and-erasure)). This is a direct test of P4 and possibly the project's most distinctive claim.
- **Measure:** position recall against a reference set of positions annotated on a subsample; "planted minority" survival tests; distribution comparison between corpus stance shares and synthesis coverage.

### H9 — Correctable provenance *(new)*
*When a source is deleted or a claim is corrected, every dependent derived object can be identified and invalidated or regenerated, and no derived output keeps content traceable only to deleted sources.*
- **Measure:** deletion-propagation completeness on injected deletions (target: 100%); cost of regeneration.

### H7 — Human usefulness (umbrella outcome)
*For a defined sensemaking task, the engine reduces the researcher's effort, or surfaces something they would otherwise have missed or found later, compared with search, feeds and one-shot summaries.*
- **Measure:** task-based evaluation, including **retrospective "what could we have known, when?"** on a phenomenon whose later development is known.

### H5 — Federated intelligence (later)
*Two independently operated engines exchanging derived objects produce insights neither produces alone.*

### H6 — Semantic compression (later)
*Exchanged derived objects reduce downstream processing cost compared with exchanging raw observations, without unacceptable loss of evidence, disagreement or uncertainty, and without counting duplicated evidence as independent corroboration.*

## Things we are *not* hypothesizing (yet)
- That the engine discovers *truth*. It organizes evidence and interpretations. Verification is a separate, harder problem.
- That outputs generalize beyond the corpus population.
- That the System 0/1/2 split is the right decomposition. It is a working architecture to be judged by H3.
