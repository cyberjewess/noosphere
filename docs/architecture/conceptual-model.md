# Conceptual Architecture

> Status: **Candidate design v0.1**, 2026-12-03. Technology-independent. **Nothing here is decided.** Items needing a decision link to [open-questions](../planning/open-questions.md). Rationale draws on [handoff-review](../research/handoff-review.md) and [landscape](../research/landscape.md).

## 1. Core idea

> **Observations are the ground truth of the engine. Everything else is a derived, versioned, regenerable view over them, with recorded justifications.**

This one commitment addresses several principles at once:

- **Accumulation without erosion (P3 + P4).** Syntheses are regenerated from evidence and are never only edited copies of earlier syntheses. This guards against the recursive-summarization erasure documented in the literature.
- **Provenance and deletion (P5 + P11).** Every derived object records which observations and which other derived objects it depends on (its *justifications*). Withdrawing a source marks its dependents stale, as in a truth maintenance system.
- **Versioning (P6).** Derived objects have revision histories. Observations are immutable but can be *tombstoned*.
- **Plurality (P4).** Competing interpretations are sibling derived objects over shared evidence, not branches to be merged.

The closest analogies are **incremental view maintenance** (derived state as materialized views over a log), **truth maintenance systems** (justification-based retraction and multiple contexts), and **Graphiti's bi-temporal "invalidate, don't delete"** model. LLM-derived views are not deterministic functions, so these analogies hold only partially.

## 2. Responsibilities

| # | Responsibility | Typical layer |
|---|---|---|
| R1 | **Intake:** fetch from sources under an ingestion policy; normalize; dedupe; assign IDs | System 0 |
| R2 | **Withdrawal sync:** apply source deletions and account deactivations; propagate invalidation | System 0 |
| R3 | **Annotation:** embeddings, language, near-duplicates, conversation structure; claim and stance extraction | System 0 / 1 (claim extraction may need a cheap LLM) |
| R4 | **Association:** link new observations to existing structures; detect novelty | System 0 (ANN) → System 1 (typed relation judgments) |
| R5 | **Attention and scheduling:** decide what deserves expensive reasoning, within a budget | System 0 policy + System 1 signals |
| R6 | **Synthesis:** (re)generate views (accounts, open questions, disagreements) from evidence | System 2 |
| R7 | **Verification:** check every synthesized statement against cited evidence; check plurality coverage | System 1 (+ sampled human review) |
| R8 | **Revision recording:** record inputs, activity, outputs and diffs | System 0 |
| R9 | **Review and contestation:** human judgments on any object, fed back as inputs | Human |
| R10 | **Inspection:** let the researcher navigate state, provenance, history, cost and triggers | UI |
| R11 | **Measurement:** cost, latency, quality metrics, baseline comparisons | System 0 |

## 3. Information flow

```mermaid
flowchart LR
  S[Sources<br/>e.g. Jetstream slice] -->|ingestion policy| I[Intake &<br/>dedupe]
  I --> OL[(Observation log<br/>immutable, tombstonable)]
  S -->|deletes| W[Withdrawal sync]
  W --> OL
  OL --> A[Annotation<br/>embed / extract claims]
  A --> AS[Association<br/>ANN + typed relations]
  AS --> G[(Evidence graph<br/>observations, claims, relations, topics)]
  G --> SCH{Attention &<br/>scheduling}
  SCH -->|trigger + budget| SY[Synthesis<br/>System 2]
  G -->|evidence sample| SY
  SY --> V[Verification<br/>grounding + plurality]
  V --> R[(Derived objects<br/>versioned views)]
  R --> RQ[Review queue]
  RQ -->|human judgments| G
  W -.->|invalidate dependents| R
  R --> UI[Inspection UI]
  G --> UI
```

## 4. Minimal foundational ontology (candidate)

This is the explicit "minimal ontology" P1 allows. Richer structure should *emerge as instances*, not be added as new types. **→ OQ-2.**

| Object | What it is | Mutable? |
|---|---|---|
| **Observation** | A unit of source expression (a post) with source metadata, event time, ingest time, author reference (pseudonymized in outputs), and context links (reply/quote parents) | Immutable; can be **tombstoned** (content erased, ID and dependency edges kept) |
| **Annotation** | Any derived statement about one or more objects: embedding, language, extracted claim, stance, label | New versions supersede old ones |
| **Claim** *(a kind of annotation)* | An atomic proposition **attributed** to an observation: "O asserts P", never just "P" | Versioned |
| **Relation** | Typed edge between objects: `supports`, `contradicts`, `elaborates`, `duplicates`, `about`, `asks`, `answers` | Versioned; carries a producer and confidence |
| **Topic** | An emergent grouping of observations about a common concern. Membership changes; lineage recorded on merge or split | Versioned |
| **Synthesis** | A view over a topic's evidence: what is observed, competing **accounts** (interpretations/explanations) with supporting and contradicting evidence, open questions, notable minority observations, uncertainty. Every statement cites evidence | Versioned |
| **Judgment** | An evaluative act on any object (accept, flag unsupported, correct, contest, merge, split) by a **human** or a **model**. Actor type is always explicit | Append-only |
| **Revision** | A record that an object changed: parents, inputs (by ID), activity (model ID, prompt/policy version, parameters, cost), trigger reason, diff | Append-only (content redactable) |
| **Policy** | Versioned configuration: ingestion filters, models, prompts and schemas, trigger thresholds, retention | Versioned |

### Epistemic metadata: separate axes, not one list

The handoff's list (observation, attributed assertion, corroborated evidence, inference, hypothesis, interpretation, model synthesis, human-reviewed conclusion) mixes several independent dimensions. We propose recording them separately:

| Axis | Values (draft) |
|---|---|
| **Origin** | `observed` (source content) · `extracted` (derived from one source) · `inferred` (derived from several) · `authored` (written by a human reviewer) |
| **Producer** | `system0` · `model:<id>` · `human:<id>` |
| **Attribution** | Whose assertion it is: the source author, the engine, or a reviewer |
| **Support** | `unsupported` · `single-source` · `multi-source (independent)` · `multi-source (possibly dependent)` · `contested` |
| **Review** | `unreviewed` · `accepted` · `disputed` · `corrected` |
| **Kind** | `report` · `claim` · `question` · `interpretation` · `hypothesis` · `testimony/experience` · `other` |

**Lessons from X0 labeling (2026-12-03, [x0-signal-study](../research/x0-signal-study.md)) [I]:**
- **`about` ≠ `mentions`.** Many posts mention a topic in passing. Topic membership should use `about`; `mentions` is a weaker, separate relation.
- **Author stance ≠ evidence direction.** A neutral news share can carry evidence that supports a claim. Record the author's stance (an annotation on the observation) separately from `supports`/`contradicts` relations between content and claims.
- **Linked documents are evidence.** On social media the substance is often in a linked article. An observation can reference external documents (title, source, and possibly content), attributed as "shared by", not "asserted by".
- **Kind over "informativeness".** Classify observations by kind (report, argument, experience, question, reaction/joke). A binary "adds something" label proved unreliable.

"Independent" needs explicit evidence of independence. Reposts, quote chains, near-duplicates and coordinated posting are **dependent**.

## 5. Knowledge lifecycle

1. **Arrival.** The observation passes the ingestion policy, is deduplicated and logged.
2. **Annotation.** It is embedded; claims, stance and kind are extracted (the cheap path).
3. **Association.** Nearest topics are found by ANN, and System 1 judges the relation (`about`, `supports`/`contradicts` claim X, `duplicates`). If no topic fits, the observation goes to a **novelty buffer**, which is clustered periodically to propose new topics (classic TDT-style first-story detection).
4. **Accumulation of change.** Each topic accumulates "pressure": volume of new evidence weighted by novelty, newly detected contradictions, staleness, invalidations, researcher requests.
5. **Trigger.** When pressure crosses a policy threshold and budget allows, a synthesis job is scheduled. The trigger reason is recorded (**→ "why was this synthesized?" in the UI**).
6. **Synthesis.** The model receives (a) the previous synthesis version (for stability and diffing), (b) new evidence, and (c) a **stratified evidence sample** from the topic's full history, covering every known position/cluster. That third input is the anti-erosion mechanism. It outputs a new version with statement-level citations.
7. **Verification.** Every statement is checked against its citations (grounding). Position coverage is compared with the topic's stance distribution (plurality). Failures are flagged or the job is retried.
8. **Commit.** A new version and a revision record are written, with a diff against the previous version.
9. **Review.** Sampled or flagged items go to the researcher's queue. Judgments are recorded and become inputs for the next synthesis.
10. **Invalidation.** A source deletion or correction marks every dependent annotation, relation and synthesis stale. Stale syntheses are regenerated *without* the withdrawn evidence, and the content of their older versions is redacted.
11. **Drift audit (periodic).** A from-scratch synthesis of a topic is compared with its incrementally maintained version. Divergence is a measured quantity (H2).

## 6. Typed semantic operations (System 1 interface, candidate)

Following the Noul/Choice/Score shape (see [feasibility §1](../research/feasibility.md#1-system-1-candidates-including-jev)), System 1 is a small set of **typed judgments** with interchangeable backends:

| Operation | Type | Example |
|---|---|---|
| `is_relevant(obs, question)` | bool + p | Is this post about the target phenomenon? |
| `relation(a, b)` | choice over {supports, contradicts, elaborates, duplicates, unrelated} + p | |
| `kind(obs)` | choice over observation kinds + p | |
| `stance(obs, claim)` | choice over {agree, disagree, neutral, unclear} + p | |
| `is_supported(statement, evidence[])` | bool + p | Grounding check |
| `novelty(obs, topic)` | score (ordinal) | |
| `significance(change, topic)` | score (ordinal) | Input to attention |

Each call is logged with its backend, version, input hash, output and cost, so the benchmark (X2) can be replayed on any backend. **Do not build more abstraction than this list until workloads demand it.**

## 7. Versioning model (candidate) **→ OQ-7**

- **Derived objects:** store a full snapshot per version (they are small) plus a revision record. Diffs are computed when needed.
- **Content separate from history:** revision records reference content by hash. Redaction deletes the content blob and keeps a tombstone, so history survives without retaining withdrawn text.
- **Proposed revisions:** a pending version can be reviewed before it becomes current. This is the pull-request-like part of the Git analogy and the right place for "branches".
- **Plural accounts are not branches.** They coexist inside the current synthesis (or as sibling objects; **→ OQ-2**).
- **Reproducibility is auditable, not exact.** Exact model ID, prompt version, inputs and outputs are recorded. Bit-identical regeneration is not promised.

## 8. Representation alternatives **→ OQ-2**

| Option | Pros | Cons | Fit |
|---|---|---|---|
| **A. Event log + materialized relational/graph views** | Clear provenance and audit; supports invalidation and replay; easy to measure | More design up front | **Recommended starting point** [I] |
| B. Property graph database | Natural for relations and traversal | Versioning and redaction are awkward; ops burden | Possible later for views |
| C. Markdown documents in Git (LLM Wiki-style) | Simplest; human-readable; diffable | Page-level provenance only; recursive rewriting erodes content; deletion conflicts with Git history | **Baseline**, and a possible *export* format |
| D. Pure claim network (argument map) | Precise; plurality-native | Over-structures non-propositional expression; extraction errors compound | Claims as one annotation within A |

## 9. Federation-readiness (no federation work in the MVP)

- Content-addressed observation IDs plus source URIs (AT-URI, CID). Engine-scoped IDs for derived objects with an engine identifier.
- Provenance that can cross boundaries: "derived from engine E's synthesis S@v3, which cites observations [...]".
- Duplicate-evidence detection in a single engine (dependency between sources) is the same problem as cross-engine evidence amplification, so solving it locally first is useful.

## 10. Known tensions and risks in this design

- **Claim extraction quality** sets a ceiling on everything downstream. Mitigation: keep observations as atoms and treat claims as optional annotations.
- **Topic granularity**: too coarse makes syntheses vague, too fine fragments them. Merge and split lineage is a research problem.
- **Stratified evidence sampling** needs a stance or position structure to stratify over, which is itself model-derived (circular). Combine model positions with System 0 clusters.
- **Stability vs. responsiveness**: giving the model its previous version stabilizes output but can anchor it to it. The drift audit (lifecycle step 11) is the check.
- **Cost of invalidation**: one popular deleted post could trigger many regenerations. Batch them and accept bounded staleness, recorded explicitly.
