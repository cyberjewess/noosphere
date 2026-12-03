# MVP Specification

> Status: **Outline + partial draft v0.1**, 2026-12-03. Sections marked **[BLOCKED: OQ-n]** depend on open decisions. Requirement IDs are stable once assigned; do not renumber.
>
> Requirement language: **MUST** = needed to test the primary hypotheses; **SHOULD** = expected unless there is a recorded reason not to; **MAY** = optional.

## 1. Objective

Build a **local, single-engine research instrument** that ingests a bounded stream of textual observations about one phenomenon, incrementally maintains provenance-preserving and plurality-preserving derived knowledge, and lets the researcher inspect, correct and evaluate it against simpler baselines.

The MVP succeeds as **research** if it produces a credible answer, positive or negative, to the primary hypotheses. Producing an impressive artifact is not the test.

## 2. Research questions

Primary: H1, H2, H4, H7, H8. Secondary: H3 (measure only), H9. Precondition: H0. Definitions in [hypotheses](../research/hypotheses.md).

## 3. Users and workflows

**Primary user:** the researcher (the founder). **Secondary (optional, Stage 4):** one or two domain-knowledgeable reviewers.

Workflows:
- **W1 Configure experiment:** choose corpus/slice, question, policies, models and budget; record them as a versioned experiment config.
- **W2 Run (live or replay):** ingest observations in time order; the engine processes them incrementally. A **replay mode over a frozen corpus is required** for reproducibility.
- **W3 Inspect:** browse topics and syntheses; follow any statement to its evidence; view history and diffs; see why each synthesis ran and what it cost.
- **W4 Review:** work through a queue of sampled and flagged items; accept, flag, correct, contest, merge or split.
- **W5 Evaluate:** run baselines on the same corpus and time checkpoints; run blind comparisons; compute metrics.
- **W6 Withdraw:** apply a source deletion (real or injected) and verify propagation.

## 4. Input sources and constraints  **[BLOCKED: OQ-1, OQ-3]**

Draft constraints that hold whichever source is chosen:
- IN-1 MUST ingest **text only**. Media is ignored and referenced, never downloaded.
- IN-2 MUST define the corpus by a **documented, reproducible sampling rule** (e.g., keyword/feed/account list + time window + language), versioned in the experiment config.
- IN-3 MUST store, per observation: stable ID (source URI + content hash), source, event time, ingest time, author reference, text, reply/quote parent references, and applicable policy flags.
- IN-4 MUST support **replay** of a frozen corpus in event-time order at configurable speed.
- IN-5 (Bluesky) MUST process delete and account-deactivation events and SHOULD periodically re-check that sampled sources still exist before evaluation or export.
- IN-6 (Bluesky) SHOULD exclude accounts that have declared reuse objections (user-intents, if present) or logged-out-visibility restrictions. **Verify the mechanism first.**
- IN-7 MUST NOT redistribute the corpus.

## 5. Functional requirements

### Intake and storage
- FR-1 MUST deduplicate exact duplicates and record near-duplicate groups (dependency, not independence).
- FR-2 MUST keep an append-only log of intake events, with redactable content.

### Annotation and association
- FR-3 MUST compute embeddings for every observation.
- FR-4 MUST classify observation relevance to the experiment question (System 1) and record the probability.
- FR-5 SHOULD extract attributed claims and observation kind for relevant observations.
- FR-6 MUST associate each relevant observation with zero or more topics, or with the novelty buffer.
- FR-7 MUST create candidate topics from the novelty buffer without a predefined taxonomy, and record topic lineage (create, merge, split).
- FR-8 SHOULD classify typed relations (supports/contradicts/elaborates/duplicates) between new and existing claims within a topic.

### Attention and synthesis
- FR-9 MUST maintain a per-topic change signal and trigger synthesis by an explicit, versioned policy (thresholds plus budget).
- FR-10 MUST record each synthesis trigger reason, inputs (by ID), model ID, prompt/policy version, token counts and cost.
- FR-11 MUST generate syntheses whose every statement carries citations to observations (or to claims traceable to observations).
- FR-12 MUST give synthesis inputs a **stratified evidence sample** spanning the topic's known positions, not only new evidence plus the prior synthesis.
- FR-13 MUST represent **competing accounts**, **open questions** and **notable minority observations** as distinct parts of a synthesis, with their own evidence.
- FR-14 MUST label every derived statement on the epistemic axes (origin, producer, support, review). See [conceptual-model §4](../architecture/conceptual-model.md#epistemic-metadata-separate-axes-not-one-list).
- FR-15 SHOULD support on-demand synthesis requested by the researcher (recorded as such).

### Verification
- FR-16 MUST run an automated grounding check on every synthesis statement against its cited evidence and store the result.
- FR-17 SHOULD compute a plurality-coverage indicator per synthesis (positions present in evidence vs. positions represented).

### Versioning and provenance
- FR-18 MUST version every derived object; each version links to its parent(s) and revision record.
- FR-19 MUST produce human-readable diffs between versions.
- FR-20 MUST maintain the dependency (justification) graph from derived objects to the observations and derived objects they used.
- FR-21 MUST, on withdrawal of an observation, mark all transitive dependents stale, exclude the observation from future synthesis, regenerate affected current syntheses, and redact its content from stored history.

### Review
- FR-22 MUST provide a review queue fed by random sampling plus verification flags.
- FR-23 MUST record human judgments as first-class objects, separate from model judgments, and use them as inputs to later synthesis (e.g., a correction persists).

### Measurement and baselines
- FR-24 MUST log cost (tokens, $, wall time) per operation and aggregate per observation, per synthesis and per revision.
- FR-25 MUST run the selected baselines (see [baselines](../evaluation/methodology.md#baselines)) over the same corpus and checkpoints.
- FR-26 MUST support blind side-by-side presentation of engine vs. baseline output.
- FR-27 MUST export experiment results (metrics, configs, judgments) in a form a later session can analyze.

### Drift audit
- FR-28 SHOULD periodically regenerate a topic synthesis from scratch and record divergence from the incremental version.

## 6. Nonfunctional requirements

- NFR-1 **Local-first:** runs on one laptop-class machine. Only model inference may be remote.
- NFR-2 **Budgeted:** a hard spend cap per experiment, enforced in code. Degrade by deferring synthesis, never by silently skipping verification.
- NFR-3 **Auditable:** every model call is reconstructable from logs (inputs by reference, outputs, model ID).
- NFR-4 **Replay determinism:** System 0 is deterministic given the same inputs and config. Model calls MAY be cached by input hash for re-runs.
- NFR-5 **Throughput:** keep up with the chosen slice in live mode. Replay runs at least 10× faster than real time, excluding System 2 latency. *(Provisional numbers.)*
- NFR-6 **Model-agnostic interfaces:** System 1 and System 2 backends swappable by config.
- NFR-7 **Credentials:** pipeline inference uses API keys, never consumer-subscription credentials.
- NFR-8 **Simplicity:** no distributed infrastructure, no multi-user auth.

## 7. Knowledge lifecycle

See [conceptual-model §5](../architecture/conceptual-model.md#5-knowledge-lifecycle). The MVP implements all eleven steps. Step 11 (drift audit) is a SHOULD.

## 8. Expected outputs

- Per topic: the current synthesis (accounts, open questions, minority observations, uncertainty) with citations; history and diffs; lineage.
- Per experiment: metric reports, cost reports, baseline comparisons, judgment logs, and a written results memo.

## 9. Inspection interface

Minimal local UI (form undecided: web, TUI or notebook). MUST provide:
- UI-1 Observation stream view with filters (time, topic, relevance, kind).
- UI-2 Topic list with activity, lineage and pending pressure.
- UI-3 Synthesis view where **every statement expands to its evidence** and epistemic labels.
- UI-4 Version history with diffs, and per-version "why did this run / what did it cost".
- UI-5 Review queue with one-keystroke judgments.
- UI-6 Blind comparison view.
- UI-7 Cost dashboard.

Polish is a non-goal. Speed of review is the goal.

## 10. Provenance and revision behaviour

FR-10, FR-14, FR-18–21, FR-23 plus [conceptual-model §7](../architecture/conceptual-model.md#7-versioning-model-candidate--oq-7).

## 11. Privacy and data retention  **[partly BLOCKED: OQ-4]**

- PR-1 MUST store data only locally; no public hosting of the corpus or derived knowledge during the MVP.
- PR-2 MUST honor source deletions end-to-end (FR-21) within a stated bound (proposed: next processing cycle, at most 24 h).
- PR-3 MUST NOT build per-person profiles. Analysis is about topics, not individuals. Author references in UI and exports are pseudonymized by default.
- PR-4 MUST NOT infer sensitive attributes of individuals (health, sexuality, religion, politics, immigration status, etc.). Prompts must forbid it and verification should flag it.
- PR-5 MUST define a retention period for the frozen corpus (proposed: experiment duration + analysis window, then delete or reduce to IDs only).
- PR-6 MUST keep secrets (API keys) out of the repository and the corpus.
- PR-7 Any publication of results (memos, papers, screenshots) MUST use aggregate findings or paraphrase. No verbatim quotes of non-consenting individuals without review. **Policy to be decided under OQ-4.**

## 12. Failure modes (to detect and measure, not just prevent)

| ID | Failure mode | Detection |
|---|---|---|
| FM-1 | Unsupported statements in syntheses | Grounding check + sampled review |
| FM-2 | Minority-position erasure over revisions | Plurality coverage; planted-minority test |
| FM-3 | False corroboration from duplicated or coordinated sources | Near-dup groups; dependency labels |
| FM-4 | Topic fragmentation or over-merging | Lineage stats; reviewer merge/split rate |
| FM-5 | Semantic drift and anchoring on prior versions | Drift audit |
| FM-6 | Prompt-shaped "emergence" | Prompt-perturbation stability test |
| FM-7 | Prompt injection from source text | Adversarial test items; output schema validation |
| FM-8 | Deletion leakage into derived outputs | Injected-deletion test |
| FM-9 | Runaway cost | Budget cap; cost per revision tracked |
| FM-10 | Review overload (queue grows faster than human capacity) | Queue metrics |

## 13. Acceptance criteria  **[draft; thresholds to be set under OQ-8]**

The MVP is *complete* (not necessarily *successful*) when:
- AC-1 A full replay of the chosen corpus runs end-to-end within budget, with every derived object versioned and traceable.
- AC-2 All selected baselines run on the same corpus and checkpoints.
- AC-3 The injected-deletion test shows 100% propagation (no derived output retains withdrawn content).
- AC-4 Grounding precision, plurality coverage, drift and cost metrics are computed for engine and baselines.
- AC-5 The human evaluation protocol has been run at least once at each planned checkpoint.
- AC-6 A results memo states, for each primary hypothesis: supported / not supported / inconclusive, with evidence.

## 14. Non-goals

Carried over from the handoff unless discovery finds a compelling reason otherwise: no new social network; no user acquisition; no global or firehose-wide ingestion; no universal real-time synthesis; no comprehensive taxonomy; no production or distributed infrastructure; no federation protocol; no voting or decision platform; no campaign automation; no tokens or crypto; no monetization; no mobile app; no production auth or multitenancy; no custom model training (unless a specific experiment needs it).

**Added:**
- No multimodal ingestion (images, video, audio).
- No claim of *truth*: the engine organizes evidence and interpretations; it does not adjudicate facts.
- No per-person analysis or profiles.
- No publication of derived knowledge during the MVP.
- No Dandelion or problem-thread integration.

## 15. Dependencies and assumptions

| ID | Assumption | Status |
|---|---|---|
| A-1 | A bounded corpus with sufficient signal exists for the chosen question | Untested (H0) |
| A-2 | Jetstream (or another source) remains accessible for the experiment period | Likely; record the endpoint and version |
| A-3 | API model access within a budget of roughly $50–250/month | Founder to confirm (OQ-6) |
| A-4 | The founder can spend about N hours per checkpoint on evaluation | Founder to confirm (OQ-8) |
| A-5 | An automated grounding checker can be calibrated against human labels well enough to scale review | Untested (X3) |
| A-6 | A frozen corpus can be held locally under the stated privacy rules | Depends on OQ-4 |
