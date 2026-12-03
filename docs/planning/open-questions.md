# Open Questions & Decision Register

> The working queue of consequential questions, **in priority order**. We work through it a few items at a time.
>
> - When a question is **decided**, record the decision as an ADR in [decisions/](../decisions/README.md) and link it here.
> - When a question is **deferred**, say why and until when.
> - Routine, reversible choices (doc layout, research tactics) don't belong here.
>
> Status values: `open` · `discussing` · `decided (ADR-n)` · `deferred`.

## Priority queue

### OQ-1 — What phenomenon, corpus and question does the MVP target? `open` ★ highest priority
- **Why it matters:** every other choice depends on it, including sampling, evaluation tasks, ethics, H0, baselines and the reviewer. See [handoff-review §1](../research/handoff-review.md#1-the-mvp-has-no-sensemaking-question-and-no-one-for-whom-it-is-useful).
- **Options:**
  - (a) A **Bluesky topical slice** about a developing phenomenon, defined by keywords, feeds or lists.
  - (b) A **Bluesky community slice**: a defined set of accounts or community feeds, optionally opt-in.
  - (c) A **frozen historical corpus with known outcomes** (retrospective).
  - (d) **Voluntary contributions** from the founder's own network or organization.
  - (e) A **mixed-source corpus** about one phenomenon (Bluesky + local news + public records).
- **Provisional recommendation:** a *frozen, replayable* Bluesky slice (a or b) about a phenomenon in a domain the founder knows well. Choose one where part of the outcome is already known, so retrospective evaluation is possible. Live ingestion is a secondary mode.
- **Needs from founder:** candidate domains or phenomena; your judgment on what you can evaluate credibly.

### OQ-2 — What is the ground layer and minimal ontology? `open`
- **Why it matters:** this determines provenance, plurality, invalidation and cost.
- **Options:** event log + materialized views (recommended); graph DB; documents in Git; claim network. Sub-question: are competing *accounts* separate versioned objects or sections of a synthesis?
- **Provisional recommendation:** observations as atoms, claims as optional annotations, syntheses as regenerable views ([conceptual-model](../architecture/conceptual-model.md)). Validate the anti-erosion premise with X1 before committing.

### OQ-3 — Live stream, frozen corpus, or both? `open`
- **Provisional recommendation:** frozen corpus + replay is **required** for evaluation (reproducibility and baselines). Live mode is optional.

### OQ-4 — Privacy, ethics and publication policy `open`
- **Includes:** consent posture for public posts; honoring user-intents and logged-out preferences; retention period; pseudonymization; what may ever be published (aggregates, paraphrase, quotes?); whether to seek informal ethics review (e.g., an academic collaborator's IRB).
- **Provisional recommendation:** MVP is local-only, with no redistribution, no publication of derived knowledge, and full deletion propagation. Decide the publication policy before any result leaves the machine.

### OQ-5 — System 1 backend strategy `open`
- **Provisional recommendation:** adopt typed operations (Noul/Choice/Score-shaped) as the interface; choose backends per operation through X2 (local NLI/cross-encoder vs Haiku 5.5 vs Jev). Don't depend on any single vendor.

### OQ-6 — Model access, budget and credentials `open`
- **Provisional recommendation:** API key with a hard monthly cap (proposed starting envelope: about $100/month during active experiments) for all pipeline calls; Batch API for synthesis; the Claude subscription only for interactive work. Record model IDs.
- **Needs from founder:** acceptable monthly budget; willingness to set up an API account.

### OQ-7 — Versioning mechanics `open`
- Snapshots vs. patches; redaction method; proposed-revision workflow. **Can be deferred** until OQ-2 is decided. Snapshot + revision record is the default.

### OQ-8 — Evaluation thresholds and the founder's time budget `open`
- Pre-registered success thresholds per hypothesis; hours available per checkpoint; whether a second reviewer is available.

### OQ-9 — Implementation stack `deferred`
- Deferred until the readiness gate. Language, storage engine and UI form will be chosen as *reversible* ADRs.

### OQ-10 — Does Noosphere ever publish into AT Protocol (custom lexicons)? `deferred`
- Deferred to Stage 5+. Not relevant before federation experiments.

### OQ-11 — Institutional form, naming, license `deferred`
- Not a current priority (per handoff). The license for docs and code should be chosen before the repository is made public. **Flag: repository visibility unknown.**

## Recently decided

*(none yet)*
