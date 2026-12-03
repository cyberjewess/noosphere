# Review of the Founding Handoff

> Status: **Analysis**, 2026-12-03. A critical reading of the founding handoff: where it is strong, ambiguous, or possibly wrong. This document is meant to be argued with. Items marked **→ OQ-n** are tracked in [open-questions](../planning/open-questions.md).

The handoff is unusually careful. It already flags most of its suggestions as hypotheses, and its non-goals are good. The weaknesses below are mostly about **what is missing between the vision and an experiment that can be run**.

---

## 1. The MVP has no sensemaking *question* and no one for whom it is useful

**The issue.** The handoff names a substrate (Bluesky), a mechanism (System 0/1/2) and an output (emergent knowledge). It does not name **what we want to understand, for whom**. Sensemaking is always about something. Without a question:

- "Usefulness" (H7) cannot be evaluated, because useful is always useful *for a task*.
- Sampling cannot be defended, because what counts as representative depends on the phenomenon.
- The output risks being a nice-looking map of whatever Bluesky happened to discuss.

**The challenge to an assumption.** The handoff treats ingesting a stream as the starting point and assumes understanding will follow. Sensemaking research (Pirolli & Card's sensemaking loop, Klein's data/frame theory; see [landscape](landscape.md#a-sensemaking-and-intelligence-analysis)) suggests the opposite: **frames and questions drive foraging**. An engine with no question has no basis for deciding what is significant.

**Recommendation.** Make the MVP target a **bounded phenomenon in a domain where the founder can judge quality**: a local issue, a developing public event, or an area of the founder's organizing experience. The engine should still discover structure *within* that domain without a taxonomy. Emergence and bounding are compatible. **→ OQ-1 (highest priority).**

## 2. "Emergence without taxonomy" hides an ontology in the prompts

Every LLM pipeline decides what counts as a claim, an entity, a relationship and a contradiction. Those decisions live in prompts and output schemas, and they shape what can emerge as much as a taxonomy would. P1 is still right. Its practical form is:

- Keep the **foundational ontology minimal, explicit and versioned**. A first proposal is in [conceptual-model](../architecture/conceptual-model.md).
- Treat prompts and schemas as **policy artifacts** recorded in provenance, not as hidden implementation details.
- Measure how sensitive the emergent structure is to prompt and schema changes. If small prompt edits reshape the structure, we are observing the prompt, not the corpus. This is a useful experiment in itself.

## 3. H1 as written is close to already confirmed, so the comparison is where the test lies

Topic models (BERTopic, LDA) and LLM clustering pipelines (Talk to the City, Jigsaw Sensemaker) already find concepts in unstructured text with no predefined taxonomy. A falsifiable H1 has to be **comparative**: are the engine's structures *more useful or more meaningful* than topic clusters or a one-shot LLM summary? The [hypotheses](hypotheses.md) doc reframes it this way.

## 4. Long-context models are a serious baseline the handoff does not consider

Current frontier models have 1M-token context windows (verified for Claude Opus 5.5 / Sonnet 5.5; see [feasibility](feasibility.md)). That is roughly 20–40k short posts. **An MVP-scale corpus may fit in a single prompt.** The strongest baseline is therefore not keyword search but "give the whole window to a frontier model and ask the same question."

Consequences:

- At MVP scale the engine has to justify itself on **inspectability, provenance, plurality preservation, revision behaviour and amortized cost over time**, not on raw insight alone.
- The incremental architecture's advantage should *grow* with corpus size and time span. The evaluation should cover at least one regime where the corpus does *not* fit in context.
- If the long-context baseline matches the engine on everything we measure, that is an important negative result, not a failure (see [methodology](../evaluation/methodology.md#negative-results)).

## 5. Incremental summarization is recursive summarization, which is known to erase minority views

P3 (accumulate) and P4 (plural) conflict if accumulation means repeatedly revising a synthesis text. Recent work finds:

- Repeated LLM transformations measurably narrow political diversity, with most of the loss in the first few rounds (EMNLP 2026; see [landscape](landscape.md#d-summarization-plurality-and-erasure)).
- LLM deliberation summaries systematically under-represent minority stances (arXiv 2510.05154, 18 LLMs tested).
- In the Habermas Machine study, AI statements were rated better at stating the *majority* position but no better at including the minority position.

**Design consequence (candidate, important):** syntheses should be **regenerable views over a persistent evidence layer** (observations plus extracted claims and relations). They should not be the system's memory. Never summarize summaries without access to the underlying evidence. This is the incremental-view-maintenance framing in [conceptual-model](../architecture/conceptual-model.md). **→ OQ-2.**

## 6. The Git analogy works for workflow, not for plurality

- **Branches are the wrong primitive for competing interpretations.** Git branches imply a later merge or abandonment. Plural accounts should **coexist on the main line** as first-class objects with their own evidence. Branch-like constructs fit better for *proposed revisions under review*, like pull requests.
- **Immutable history conflicts with deletion.** An author's deletion must propagate into derived knowledge *and its history*. That needs redaction-capable history (tombstones, crypto-shredding, or regenerating affected derived objects), not an append-only Merkle DAG of raw content.
- **Reproducibility is limited.** With nondeterministic, deprecating hosted models, "reproducible" realistically means **auditable**: we record exactly what went in and came out, and we cannot always re-derive the same output.

## 7. System 1 does not require a new kind of model, and Jev is not yet established

The three-layer architecture is reasonable as a *cost hierarchy*. But:

- Most named System 1 operations (relevance, novelty, entailment, contradiction, routing) already have cheap established tools: embeddings, cross-encoders, NLI models, and grounding checkers such as MiniCheck (770M parameters, reported GPT-4-level on its authors' benchmark).
- **Jev** (TypeSafe AI) is real, inexpensive and has a clean interface. Its *typed primitives* (yes/no, choice, score) are a good model for a System 1 interface. But it is hosted-only and closed, publicly introduced in September 2026, and **independent evaluations report** position bias, overconfidence on contested items, and susceptibility to adversarial content in its input. The last two matter a lot for social-media input, which is adversarial and contested by nature. Details in [feasibility §1](feasibility.md#1-system-1-candidates-including-jev).
- **The cost gap is smaller than the framing suggests.** Claude Haiku 5.5 costs $0.10/M input tokens and Jev about $0.042/M. At MVP volume, every option costs dollars per day (see [feasibility §4](feasibility.md#4-rough-cost-envelope)). **H3 (selectivity) is a scale hypothesis.** The MVP should *measure* routing decisions, not optimize them.

**Recommendation:** define System 1 as a small set of **typed semantic operations** (the interface), with interchangeable backends (local NLI or cross-encoder, Haiku, Jev) benchmarked on our own labeled data. Do not commit to a backend. **→ OQ-5.**

## 8. Bluesky is a good *technical* substrate with ethical and statistical problems

Strengths: open, real-time, structured public records, easy filtered access through Jetstream, and deletion events in the stream.

Problems the handoff underweights:

- **Consent and governance.** The vision says communities govern their own knowledge. The people whose posts we ingest are **not** that community and did not consent to being synthesized. Public visibility is not consent: see the November 2024 Hugging Face dataset backlash, and Bluesky's draft "user intents" proposal, which has no research exemption for generative-AI use.
- **Deletion propagation is a hard requirement.** Bluesky's developer guidelines (quoted second-hand; we could not fetch the page from this environment) require services to delete content when users ask. For us, this means **derived knowledge built on a deleted post must be invalidated or regenerated**. That is a provenance-driven dependency problem, essentially a truth-maintenance problem, and it belongs in the core architecture.
- **Replay is short.** Jetstream keeps a short replay window (about 36 hours by default, per the repository docs). Reproducible experiments therefore need **our own frozen corpus**, which brings our own retention and deletion-sync duties.
- **Representativeness.** Bluesky users are not a representative sample of any population, and keyword-defined slices add selection bias. Findings describe *the discourse in the slice*, not the world.
- **Signal density.** A random firehose sample is mostly personal chatter. A useful slice depends on the question (§1).

**→ OQ-1, OQ-3, OQ-4.**

## 9. The Claude Pro subscription cannot power an unattended pipeline

Verified 2026-12-03: Anthropic's consumer terms prohibit automated access "through a bot, script, or otherwise" **except** via an API key or where Anthropic explicitly permits it. Anthropic's help centre currently says `claude -p` and the Agent SDK draw from subscription limits. That permission was revised several times during 2026 and is intended for personal use. Pro limits are also small and reset on rolling windows, and Claude Code's model can change underneath us.

**Recommendation:** use the subscription for **interactive** work: research, development, and *researcher-driven* analysis sessions. Use a **pay-as-you-go API key** with a budget cap for any pipeline component (batch where possible). Record model IDs in provenance. **→ OQ-6.**

## 10. Federation (H5/H6) is correctly deferred, but its cheapest proxy is not identified

Federation can be studied cheaply on one machine: **two engine instances over overlapping or disjoint corpora**, exchanging derived objects. This tests duplicate-evidence amplification and provenance survival without any protocol work. This belongs in Stage 5 of the [roadmap](../planning/roadmap.md). The MVP needs only stable, content-addressed identifiers.

## 11. The scarce resource is the researcher's attention

Compute at MVP scale is cheap. Human evaluation is not. A solo researcher with a full-time job may have a few hours a week. This should shape the design:

- Evaluation protocols sized to **tens of judgments per iteration**, not thousands.
- Automated checks (grounding classifiers, LLM judges) **calibrated against a small human-labeled set**, never trusted blindly.
- An inspection UI that is mostly a **review queue**, not a dashboard.

## 12. Smaller ambiguities

- **"Observation" vs. "assertion" vs. "claim".** The handoff's §3.5 list mixes epistemic status (corroborated, hypothesis) with production process (model-generated, human-reviewed). These are **orthogonal** and should be separate fields. See [conceptual-model](../architecture/conceptual-model.md).
- **"Independently corroborated."** Corroboration needs *independence*. Reposts, quote chains and coordinated accounts are not independent. Even in one engine, duplicate-evidence detection matters, not just in federation.
- **Non-propositional expression.** Many posts are questions, jokes, feelings or testimony, not claims. Turning everything into claims loses affect and lived experience. The atom should be the observation, with claims as one derived annotation.
- **"Human-reviewed conclusions."** Reviewed by whom, with what authority? In the MVP the only reviewer is the founder, and the governance mechanisms that would generalize this are research questions.
- **Multimodality.** Images and video are excluded from the MVP by implication. That should be stated explicitly.
