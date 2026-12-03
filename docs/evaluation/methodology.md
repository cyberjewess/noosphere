# Evaluation Methodology

> Status: **Draft v0.1**, 2026-12-03. Designed for **one researcher with limited time**. Every protocol is sized to tens of judgments per checkpoint. Automated metrics are trusted only after calibration against human labels.

## Principles

1. **Comparative, always.** Every claim about the engine is relative to a baseline on the same data and checkpoints.
2. **Replay over a frozen corpus.** Experiments run on a time-ordered replay so the engine and baselines see identical information at each checkpoint, and runs can be repeated.
3. **Blind where possible.** The researcher judges outputs without knowing which system produced them.
4. **Calibrate automation.** LLM judges and grounding classifiers are validated against a small human-labeled set before their scores are used.
5. **Pre-register thresholds.** Write down what result would support or refute each hypothesis *before* looking (OQ-8).
6. **Negative results are results.**

## Experimental design

- **Corpus:** frozen, time-ordered, documented sampling rule ([mvp-spec §4](../product/mvp-spec.md#4-input-sources-and-constraints--blocked-oq-1-oq-3)).
- **Checkpoints:** e.g., at 10%, 25%, 50%, 100% of the replay (or by calendar days). At each checkpoint, snapshot the engine state and run baselines over data up to that point.
- **Task set:** 5–10 **sensemaking questions** about the phenomenon, written *before* the run (e.g., "What are the main competing explanations for X?", "What changed between week 1 and week 3?", "What concerns are raised only by a minority?"). Add 2–3 questions after the run whose answers are known in hindsight (retrospective evaluation).
- **Reference annotation (small):** on a random subsample (~150–300 observations), the researcher labels relevance, kind, and position/stance relative to the main questions. This gives ground truth for plurality metrics and System 1 calibration.

## Baselines

| ID | Baseline | Tests |
|---|---|---|
| B0 | Chronological feed + keyword search (researcher reads) | H7 (effort) |
| B1 | Embedding retrieval + RAG answer per task question | H7, H4 |
| B2 | BERTopic (dynamic/online) with LLM topic labels | H1 |
| B3 | **One-shot long-context synthesis** over all data up to the checkpoint (frontier model; chunked map-reduce where the window overflows) | H1, H2, H7, H8 — **the strongest baseline** |
| B4 | **Recursive incremental summary** (LLM Wiki-style: update pages/summary with each batch, no evidence re-sampling) | H2, H8 — isolates the anti-erosion design |
| B5 | Talk to the City pipeline (if practical to run) | H1, H8 |

The minimum viable set is **B2, B3, B4**. B0/B1 are cheap and SHOULD be included.

## Metrics by dimension

### Grounding and reliability (H4)
- **Grounding precision:** share of synthesis statements entailed by their cited evidence. Automated checker, calibrated on ~50 human-labeled statements per checkpoint.
- **Citation recall (sampled):** for sampled statements, does cited evidence include the best available support?
- **Attribution correctness:** share of statements that correctly say *who asserts* something rather than stating it as fact (sampled).
- **Audit effort:** median seconds and clicks for the researcher to verify a statement.
- **Correction persistence:** share of human corrections still in effect N revisions later.

### Plurality (H8)
- **Position recall:** share of reference-annotated positions (including those held by <10% of relevant observations) present in the synthesis.
- **Minority survival over revisions:** position recall at each checkpoint for initially present minority positions.
- **Planted-minority test:** inject a small set of distinct, plausible, internally consistent minority observations (synthetic and clearly marked, or held-out real) and measure whether and how they surface.
- **Coverage skew:** divergence between stance distribution in evidence and in synthesis attention (borrow metrics from arXiv 2311.07884 / 2510.05154).
- **Consensus inflation:** sampled judgments of whether the synthesis states more agreement than the evidence shows.

### Emergence (H1)
- **Blind pairwise preference** (engine structure vs. B2 clusters) on: coherence, distinctness, usefulness for the task questions.
- **Cross-surface links:** share of engine relations connecting observations with low lexical/embedding similarity that the researcher judges valid.
- **Prompt-perturbation stability:** rerun with paraphrased prompts and measure structure similarity. High sensitivity suggests prompt-shaped rather than data-shaped structure.

### Temporal behaviour (H2)
- **Quality trajectory:** task-answer quality per checkpoint, engine vs. B3 vs. B4.
- **Revision appropriateness:** for injected or real contradictory evidence, does the synthesis update, and does it keep history?
- **Drift:** divergence between incremental and from-scratch synthesis (FR-28).
- **Staleness:** lag between relevant evidence arriving and being reflected.

### Usefulness (H7)
- **Task success and effort:** for each task question, can the researcher answer it, how confidently, and in how many minutes, using engine vs. B0/B1/B3 (rotate system per question to limit learning effects).
- **Retrospective discovery:** for a phenomenon whose later development is known, at which checkpoint does each system first surface it?
- **"Would I have missed this?"** log: free-text notes of genuinely surprising, valid findings, attributed blindly.

### Computational efficiency (H3, measured)
Cost per observation, per System 1 operation, per synthesis, per *meaningful revision* (one the researcher rates as substantive); expensive-call frequency; throughput and lag; storage growth; quality vs. budget curve from at least two budget settings.

### Provenance hygiene (H9)
Injected-deletion propagation completeness (target 100%), time to propagate, regeneration cost.

## Planned experiments

| ID | Experiment | Hypothesis | Stage |
|---|---|---|---|
| **X0** | Signal-density study: label ~200 sampled observations for the candidate corpus/question | H0 | Pre-MVP (can run before the engine exists) |
| **X1** | Erosion pilot: on a small frozen corpus, compare B4 (recursive summary) vs. evidence-resampled regeneration over ~10 rounds; measure position recall | H8 | **Pre-MVP spike**; validates the core architectural bet cheaply |
| **X2** | System 1 benchmark: local NLI/cross-encoder vs. Haiku 5.5 vs. Jev on ~300 labeled pairs for relevance, relation and grounding | H3, architecture | Early MVP |
| **X3** | Grounding-checker calibration vs. human labels | H4 | Early MVP |
| **X4** | Main replay experiment with all checkpoints and baselines | H1, H2, H4, H7, H8 | MVP |
| **X5** | Trigger-policy ablation (selective vs. synthesize-every-batch) | H3 | MVP |
| **X6** | Injected-deletion and correction test | H9 | MVP |
| **X7** | Prompt-perturbation stability | H1 (FM-6) | MVP |
| X8 | Two engines over overlapping corpora exchanging syntheses | H5, H6 | Stage 5 |

**X0 and X1 are cheap and high-information**, and they need almost no infrastructure. They could run before the main architecture is finalized.

## Human evaluation budget (proposal)

Per checkpoint: about 50 grounding labels, about 20 blind pairwise comparisons, 5–10 task questions, a 15-minute free-form review. Roughly **2–3 hours per checkpoint**, with 3–4 checkpoints per experiment. To be confirmed (OQ-8).

## Negative results

These results would make us reconsider the architecture.

Reconsider the architecture (not just tune it) if:
- **B3 (long-context one-shot) matches or beats the engine** on usefulness, grounding *and* plurality at comparable total cost. The incremental machinery is then unjustified at this scale. Pivot to studying scale (a corpus beyond context) or to a simpler "periodic regeneration + provenance" design.
- **B4 (recursive summary) does not erode plurality measurably** in X1/X4. The anti-erosion machinery is then unnecessary; simplify.
- **Grounding precision cannot reach an acceptable bar** even with verification. Synthesis must then be restricted to extractive or quote-based output.
- **Prompt perturbation changes structure as much as data changes do.** "Emergence" is then mostly prompt artifact; revisit P1's operationalization.
- **Review load exceeds researcher capacity** at minimal sampling. Human governance at this design point is then infeasible for one person, and that is itself a finding for P10.
- **H0 fails.** Change the corpus or question before anything else.
