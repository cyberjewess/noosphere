# Project Log

> One entry per substantial working session, newest first. Each entry: what was done, what we learned, which assumptions changed, what remains, what to do next, and process improvements. Keep entries short and link out for detail.

---

## 2026-12-03 — Session 1: Founding discovery

**Done**
- Read the founding handoff and set up the knowledge base: charter, glossary, research (handoff review, landscape, feasibility, hypotheses), architecture (conceptual model), product (MVP spec outline and draft), evaluation methodology, planning (risks, roadmap, open questions), decision-record conventions.
- First research pass: Jev / TypeSafe AI, Jetstream, Bluesky user-intents and deletion norms, Claude subscription vs API terms, deliberation tools (Talk to the City, Sensemaker, Habermas Machine, Community Notes), graph/temporal RAG (GraphRAG, Graphiti, LLM Wiki), streaming topic and story detection, grounding checkers, summarization-erasure literature.

**Learned**
- **Jev exists and is cheap.** Its typed primitives are a good interface model. It is hosted-only and closed, about three months old, and independent studies report position bias, overconfidence on contested items and injection susceptibility. Use it as a benchmark candidate only.
- **Compute is not the binding constraint at MVP scale.** Haiku 5.5 and Jev make per-post judgments cost cents per day. The scarce resource is the founder's evaluation time.
- **Long-context models are a serious baseline.** An MVP-sized corpus may fit in one 1M-token prompt.
- **Recursive LLM summarization measurably erases minority views.** This makes "syntheses as regenerable views over persistent evidence" the core architectural bet, and it can be tested cheaply (X1).
- **Truth maintenance systems** (justifications, ATMS contexts) and **Graphiti's bi-temporal invalidation** are strong precedents for deletion propagation and plural interpretations.
- Consumer terms bar automated access except via an API key or explicit permission. Subscription-backed `claude -p` is currently allowed but intended for personal use, and the policy has changed repeatedly. Pipelines should use an API key.
- Jetstream's replay window is short (about 36 h by default), so reproducible experiments need a frozen local corpus, which carries deletion-sync obligations.

**Assumptions changed**
- From "ingest a stream and structure emerges" to "**a bounded question and domain drive the corpus**; structure emerges within it."
- From "System 1 needs a new class of model" to "**System 1 is an interface** (typed operations); backends are an empirical choice."
- From "Git-like branches for interpretations" to "**plural accounts coexist on the main line**; branch-like review is for *proposed revisions*; history must be redactable."
- H1 reframed as comparative. Added H0 (signal), H8 (plurality preservation) and H9 (correctable provenance).

**Decided:** [ADR-0001](decisions/0001-public-repo-mit-license.md): public repository, MIT license. Experiment data must therefore stay out of Git.

**Remains open:** everything else in [open-questions](planning/open-questions.md). The most important is **OQ-1 (target phenomenon / corpus / question)**.

**Later in session:** the founder proposed NYC grassroots organizing, then narrowed it to **international antizionist Jewish organizing** (their own vantage point), sensing from individual posts. This is the best evaluation fit and the highest-risk domain. Analysis and options A/B/C are recorded under OQ-1, and a draft sensitive-domain protocol under OQ-4. A new landscape section covers existing sensemaking-at-scale (platforms, social listening, OSINT): the same machine, serving institutions. That makes governance, not technology, Noosphere's distinguishing property. Process issue: commits after the first were repeatedly blocked by the session's auto-mode permission check, even after the founder approved them in chat.

**X0 started (authorized):**
- The development corpus is **NYC congestion pricing** on Bluesky ([ADR-0002](decisions/0002-hybrid-domain-strategy.md) hybrid).
- Unauthenticated search works for sampling. Pagination needs authentication.
- About 46k+ matching posts over 30 months, bursty around policy milestones.
- 200-post blind sample; the founder labels it in a private claude.ai page.
- Details: [x0-signal-study](research/x0-signal-study.md).

**Next most valuable activity:** decide OQ-1 with the founder, then OQ-4 (ethics posture), then the X0 signal study and the X1 erosion pilot as authorized spikes.

**Process notes**
- This environment cannot reach `docs.bsky.app`, `bsky.network`, `atproto.com`, `dzone.com` or `docs.typesafe.ai`. Primary-source verification of the Bluesky developer guidelines and TypeSafe docs is still outstanding.
- Evidence labels ([V]/[B]/[I]) are working well for keeping fact and interpretation apart. Keep using them.
- No hooks, skills or scripts are needed yet.
