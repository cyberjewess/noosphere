# Staged Roadmap

> Status: **Draft v0.1**, 2026-12-03. Stages are ordered by dependency, not by calendar. Each stage has **observable exit outcomes**. A stage may end in a decision to change direction.

## Working sequence for Stages 1–2 (proposed)

The order of work comes from the dependencies between open questions:

1. **OQ-1 target** (founder discussion). Everything else depends on it.
2. **OQ-4 ethics posture** for that target, plus primary-source checks of the Bluesky guidelines.
3. **X0 signal study** on a small sample of the target (needs a capture spike → authorization).
4. **Targeted deep dives** for that target: Talk to the City / Sensemaker internals, plurality metrics, Graphiti data model.
5. **X1 erosion pilot.** It decides how much of the anti-erosion architecture (OQ-2) is justified.
6. **OQ-2 / OQ-5 / OQ-6 / OQ-7** decisions → ADRs.
7. **OQ-8 thresholds** and the final MVP spec.
8. Readiness gate review.

## Stage 1 — Discovery and research *(current)*

- [x] Founding knowledge base established
- [x] First-pass landscape, feasibility and handoff review
- [ ] Deeper-dive queue ([landscape](../research/landscape.md#deeper-dive-queue)), prioritized by open questions
- [ ] Decide OQ-1 (target phenomenon / corpus / question)

**Exit:** OQ-1 decided; the landscape is good enough to choose baselines; no unexamined high-impact assumptions left in [handoff-review](../research/handoff-review.md).

## Stage 2 — Specification and architectural decisions

- Decide OQ-2 … OQ-8 (or explicitly defer them with a recorded rationale).
- **Pre-implementation spikes (allowed only with explicit authorization; throwaway code, not the application):**
  - **X0** signal-density study on the chosen corpus (mostly manual labeling).
  - **X1** erosion pilot (recursive summary vs. evidence-resampled regeneration) on a small corpus.
- Complete [mvp-spec](../product/mvp-spec.md) with thresholds (OQ-8).
- Write ADRs for the decisions made.

**Exit:** the [readiness gate](#implementation-readiness-gate) passes.

## Stage 3 — Minimal single-engine experiment

Suggested build order (each step usable on its own):
1. Frozen-corpus capture + replay + deletion sync (System 0 only).
2. Embeddings, relevance (System 1) and topic formation; baselines B0/B2.
3. Synthesis with citations, versioning and provenance; grounding verification.
4. Inspection UI and review queue.
5. Remaining baselines (B3, B4), measurement and blind comparison.
6. Invalidation propagation (X6).

**Exit:** MVP acceptance criteria AC-1 … AC-5 met.

## Stage 4 — Evaluation and iteration

- Run X2–X7 and the main experiment X4.
- Results memo (AC-6): each hypothesis supported / not supported / inconclusive.
- Iterate on the weakest dimension, or reconsider architecture per the [negative-results triggers](../evaluation/methodology.md#negative-results).

**Exit:** a written, evidence-backed answer to "does incremental, provenance- and plurality-preserving synthesis beat simpler approaches here, and at what cost?"

## Stage 5 — Independent engines and federation experiments *(contingent on Stage 4)*

- X8: two engines over overlapping or disjoint corpora, exchanging syntheses.
- Measure duplicate-evidence amplification, provenance survival, correction/deletion propagation across engines, and compression quality (H5, H6).
- Only then consider shared formats (possibly AT Protocol lexicons).

## Stage 6 — Directions contingent on evidence

Possible directions, depending on results: a governance experiment with a real community and voluntary contributions; a Dandelion bridge (problem threads as an emergent structure); scaling studies for H3; publication of methods and datasets (subject to ethics); an institutional form. None are planned yet.

---

## Implementation readiness gate

Implementation of the application (Stage 3) begins only when **all** of the following are true **and the founder explicitly authorizes it**:

| # | Question | Where answered |
|---|---|---|
| G1 | **What** are we building? (one paragraph that a newcomer understands) | [mvp-spec §1](../product/mvp-spec.md#1-objective) |
| G2 | **Why**: which hypotheses does it test? | [hypotheses](../research/hypotheses.md) |
| G3 | What will it **not** do? | [mvp-spec §14](../product/mvp-spec.md#14-non-goals) |
| G4 | **Which corpus and which question?** (OQ-1) with a documented sampling rule and H0 evidence (X0) | mvp-spec §4 + X0 results |
| G5 | **How will we evaluate it?** Baselines chosen, metrics defined, thresholds pre-registered | [methodology](../evaluation/methodology.md) + OQ-8 |
| G6 | **What assumptions** does it rely on, and which are untested? | [mvp-spec §15](../product/mvp-spec.md#15-dependencies-and-assumptions) |
| G7 | **Privacy and ethics policy** decided (OQ-4); all Resolve-first risks resolved | [risks](risks.md) |
| G8 | **Model access and budget** decided (OQ-6) | ADR |
| G9 | **Which questions are deliberately deferred**, with rationale? | [open-questions](open-questions.md) |
| G10 | **Initial tech-stack choices** recorded as reversible ADRs | [decisions](../decisions/README.md) |

Not required: resolving every research question, final data model, federation design.
