# Project Charter

> Status: **Draft v0.1** (2026-12-03). Problem statement, vision and principles come from the founding handoff; scope and audience are proposed and still need decisions (see [open-questions](planning/open-questions.md)).
> "Noosphere" is a working name.

## 1. Problem statement

People produce a great deal of information about their shared environments: conversations, posts, reporting, research, organizational records and lived experience. The systems that carry this information are built for **communication, distribution, retrieval and engagement**. They are poor at **accumulating** many scattered observations into understanding that is coherent, persistent, inspectable and governed by the people who use it.

Social media shows that people can spot problems, build shared narratives and mobilize at scale. But the understanding this produces is ephemeral, fragmented, driven by virality, and held by private platforms. Nothing keeps it, nobody can audit it, and no community can revise it.

## 2. Research question

> Can distributed human expression become **cumulative, inspectable, plural** understanding, without asking people to change how they communicate?

The question narrows into four claims we can test (see [hypotheses](research/hypotheses.md)):

1. Useful knowledge structures can **emerge** from unstructured expression, with no imposed taxonomy.
2. Understanding can be maintained **incrementally** and improve as evidence arrives, instead of being rebuilt from scratch.
3. Machine-derived understanding can be made **traceable, contestable and correctable** through provenance and versioning.
4. This can be done **without collapsing disagreement** into a manufactured consensus.

## 3. Vision (long-term, not MVP)

Noosphere is an open, federated **knowledge engine**: infrastructure that other applications and institutions can build on. It is not a social network, chatbot, search engine or political platform. Communities and organizations would run their own engines under their own policies and share selected findings across a network with no single authoritative root.

Relationship to Dandelion (provisional): Noosphere handles collective *understanding* and Dandelion handles collective *agency*. Problem threads are one possible structure that emerges between them. Noosphere has to be useful on its own, and Dandelion integration is not an MVP dependency.

## 4. Principles

These are the handoff's principles, condensed. Each has a short **design consequence** where we have drawn one; those are our interpretation and can be revised.

| # | Principle | Design consequence (provisional) |
|---|---|---|
| P1 | **Design for emergence.** Build the conditions for structure to arise, not a taxonomy. | Every pipeline still carries an *implicit* ontology in its prompts and schemas. Make that minimal ontology explicit, small and versioned instead of pretending it isn't there. |
| P2 | **Low-friction expression.** Contributors never need to understand the engine. | Complexity sits in the engine and in the researcher-facing inspection layer, never in the contribution path. |
| P3 | **Knowledge accumulates.** | Persistent derived state, maintained incrementally. **But** derived text must never be the only carrier of evidence (see P4/P5). |
| P4 | **Knowledge is plural.** Disagreement, uncertainty and minority views are legitimate knowledge. | Competing accounts are first-class objects on the main line, not merge conflicts or branches. Plurality must be *measured*, not just intended. |
| P5 | **Provenance is foundational.** | Every derived object links back to the observations it came from and records how it was derived (model, prompt version, inputs, human actions). |
| P6 | **Knowledge is versioned.** | Version history for derived knowledge, Git-*inspired* but not Git. Deletion and correction are first-class operations, so history must support redaction. |
| P7 | **Local epistemic autonomy.** | Policies (ingestion, models, access, publication) are explicit configuration per engine, even when there is only one engine. |
| P8 | **Federation and multiscale intelligence.** | *Later.* For now, use identifiers and provenance that would survive federation: content addressing and global IDs. |
| P9 | **Resource-bounded intelligence.** | Measure cost from day one. The scarcest resource at MVP scale is likely the **researcher's attention**, not compute. |
| P10 | **Human governance.** Models propose and humans decide. | Model judgments and human judgments are recorded differently. Nothing model-generated is presented as settled. |
| P11 | **Privacy and epistemic safety shape the architecture from the start.** *(Added: the handoff states this in §9 but not among its principles.)* | Data minimization, deletion that propagates to derived knowledge, no profiling of individuals. |

## 5. Initial audience

**Proposed:** the primary user of the MVP is **the researcher**, the project founder, running a bounded experiment. A secondary audience, later, is a small number of people who know the chosen domain and can judge whether the output is useful.

Ordinary contributors, organizations and the general public are **not** MVP audiences.

## 6. Scope (MVP-level)

In scope: one engine, one bounded corpus, a local research instrument, a serious evaluation against simpler baselines. Details in the [MVP spec](product/mvp-spec.md).

Out of scope: see [MVP non-goals](product/mvp-spec.md#14-non-goals).

## 7. Research goals for the first cycle

1. Find out whether incremental, provenance-preserving synthesis beats simpler baselines on usefulness, grounding and plurality.
2. Measure what it costs in compute and in researcher time.
3. Produce a reusable evaluation harness and an honest written account of the results, including negative ones.

## 8. Boundaries we commit to

- No implementation until the [readiness gate](planning/roadmap.md#implementation-readiness-gate) passes and the founder authorizes it.
- No novelty claims until the [landscape review](research/landscape.md) supports them.
- No unattended automation that depends on consumer-subscription credentials (see [feasibility §2](research/feasibility.md#2-claude-access-subscription-vs-api)).
- No publication of derived knowledge about identifiable individuals.
