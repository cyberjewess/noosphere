# Research Landscape

> Status: **First pass**, 2026-12-03. Broad and shallow. Deeper dives are queued at the end.
>
> **Evidence labels:**
> - **[V]** checked against a source during a research session (date given). Secondary sources are noted as such.
> - **[B]** background knowledge from the literature, not re-checked this session. Check it before relying on it.
> - **[I]** our interpretation or opinion.
>
> This environment could not reach `docs.bsky.app`, `bsky.network`, `atproto.com` or `dzone.com`, so some Bluesky facts come from GitHub sources or secondary quotes.

## Summary (for the impatient) [I]

None of the projects reviewed does what Noosphere proposes. **Every component has substantial prior art:**

| Noosphere ambition | Closest prior art | What it lacks relative to Noosphere |
|---|---|---|
| Emergent structure from free text | Topic modeling (BERTopic), Talk to the City, Jigsaw Sensemaker | Batch/one-shot; no persistence, revision, or provenance granularity |
| Incremental accumulation | LLM Wiki pattern; Graphiti; story-detection systems | Single perspective; no plurality model; weak provenance |
| Plurality / disagreement | Polis, Community Notes (bridging), Wikidata ranks, ACH | Requires solicited input or human curation; not synthesis over unsolicited streams |
| Provenance | Nanopublications, W3C PROV | Representation only; no engine |
| Revision / dependency tracking | Truth maintenance systems, incremental view maintenance | Not applied to LLM-derived plural knowledge |
| Open social substrate | AT Protocol / Jetstream | Ingestion only |

**Plausible area of novelty [I]:** the *combination* of (a) continuous, incremental synthesis over **unsolicited** expression, (b) **plurality preservation as a measured property**, (c) **provenance-driven invalidation** (deletion, correction) of derived knowledge, and (d) auditable revision history with human contestation. This is a hypothesis about novelty, not a claim. Deeper review is required, especially of (1) computational journalism and OSINT tooling, (2) intelligence-analysis software, and (3) recent "living review" and "living evidence synthesis" systems in science.

---

## A. Sensemaking and intelligence analysis

**Pirolli & Card (2005), "The Sensemaking Process and Leverage Points for Analyst Technology."** [B]
- *Problem:* how intelligence analysts turn raw data into understanding.
- *Approach:* two nested loops. A **foraging loop** (search, filter, read, extract into an "evidence file") and a **sensemaking loop** (schematize, build a case, tell a story). Bottom-up (data → theory) and top-down (theory → data) processes interleave.
- *Relevance [I]:* a ready-made conceptual model for the engine's lifecycle (observations → evidence → schemas → hypotheses → presentation). It also shows that **top-down questions drive foraging**, which challenges a purely bottom-up "emergence" framing (see [handoff-review §1](handoff-review.md)).

**Klein et al., Data/Frame theory of sensemaking (2006–07).** [B] Sensemaking means fitting data to frames *and* revising frames when data don't fit. *Relevance [I]:* "frame questioning" is a precise name for what we call knowledge revision. Contradiction detection is the trigger.

**Heuer, Analysis of Competing Hypotheses (ACH).** [B] Analysts list every plausible hypothesis and score each piece of evidence for consistency with each one, focusing on *disconfirming* evidence. *Relevance [I]:* a concrete, proven structure for **plural accounts**: a matrix of evidence × hypotheses with consistency relations. It may be close to the minimum structure needed to represent "competing explanations" (H-plurality). *Limitation:* designed for a single analyst with a bounded hypothesis set.

**Weick, *Sensemaking in Organizations* (1995).** [B] Sensemaking is social, retrospective and driven by plausibility more than accuracy. *Relevance [I]:* a caution that "understanding" produced by the engine is **plausible narrative**, and that is how it will be read.

## B. Deliberation and collective intelligence platforms

**Pol.is** [B] (open source, Computational Democracy Project). Participants submit short statements and vote agree/disagree/pass. PCA plus clustering reveals **opinion groups** and **consensus statements across groups**. Used in vTaiwan. *Relevance [I]:* the canonical example of a system that makes *disagreement structure* visible instead of averaging it away. *Limitation:* requires solicited, structured participation (votes). Noosphere's inputs are unsolicited and carry no votes. *Challenge to our assumptions:* Polis gets plurality from the **vote matrix**, which is human judgment. We would need to infer stance from text, which is much less reliable.

**Opportunities and Risks of LLMs for Scalable Deliberation with Polis** (Small et al., 2023, arXiv 2306.11932). [V 2026-12-03, search result] Explores LLMs for summarizing Polis conversations and lays out risks. Worth reading in full.

**Talk to the City (AI Objectives Institute).** [V 2026-12-03, secondary sources] Open-source LLM pipeline: extract arguments from free-text input → cluster and sub-cluster → generate labeled reports with quotes linked back to sources. Used in Taiwan and Japan (e.g., public comments on AI and copyright). Its own process documentation describes results as "accurate but not precise representations" of beliefs. *Relevance [I]:* **the most directly comparable existing pipeline.** It is a strong candidate baseline and a source of reusable prompts and design. *Limitations:* batch and one-shot over a bounded consultation; no incremental update, versioning or revision model. *Action:* read the repository (`tttc-light-js`) before designing extraction.

**Jigsaw Sensemaker / sensemaking-tools (Google Jigsaw).** [V 2026-12-03] Open-source toolkit: topic identification, statement categorization, and summarization including **agreement/disagreement from votes**. Used in Bowling Green, KY (2025). Runs on Vertex AI but is model-configurable. Describes itself as a proof of concept. *Relevance [I]:* second candidate baseline; its methods for summarizing consensus vs. disagreement are directly relevant. *Limitation:* batch, and relies on votes for the agreement signal.

**Habermas Machine (Tessler, Summerfield et al., *Science*, 2024).** [V 2026-12-03, secondary summaries] LLM mediator that drafts group statements. AI statements were preferred over human mediators' statements 56% of the time and reduced disagreement. **They were not better at including minority positions**, and critics note the statements tend toward compromise between positions. *Relevance [I]:* direct evidence that LLM synthesis optimizes for broad endorsement, which is in tension with P4. *Challenge:* if a mediator *designed* for deliberation tends toward compromise, our synthesis will too unless plurality is structurally enforced and measured.

**Community Notes (X; adopted by others).** [V 2026-12-03] Notes are shown only when rated helpful by raters who usually disagree ("bridging-based ranking" via matrix factorization; Wojcik et al. 2022). LLM note-writers have been allowed since 2025; an R Street study (June 2026) analyzed seven months of AI-writer data, and arXiv 2506.24118 proposes LLM writers with humans keeping rating authority. *Relevance [I]:* (1) a working model of **"models propose, humans decide"** at scale; (2) **bridging** as an alternative to majority consensus. *Limitation:* depends on a large rater population.

**Decidim, Consider.it** [B] Participatory democracy platforms (proposals, pro/con lists). *Relevance [I]:* low. Both assume explicit, structured participation, which is the friction Noosphere avoids. Useful as references for governance UX later.

**Wikipedia's NPOV policy** [B] "Represent fairly, proportionately … all significant views published by reliable sources." *Relevance [I]:* a mature, tested human norm for plurality. "Proportionately" and "significant" are exactly the judgment calls our synthesis will make implicitly.

## C. Knowledge representation, provenance and versioning

**Wikidata** [B] Statements carry **qualifiers**, **references** and **ranks** (preferred/normal/deprecated). Conflicting values can coexist, each with its own sources. *Relevance [I]:* a proven data model for **plural, sourced assertions**: "X according to S" rather than "X". *Limitation:* entity-centric; poor fit for narratives and interpretations.

**Semantic MediaWiki** [B] Typed annotations inside wiki pages. *Relevance [I]:* shows a hybrid of document and structured data. Low priority.

**Nanopublications** [V 2026-12-03] The smallest publishable unit of knowledge: an **assertion** graph, a **provenance** graph (W3C PROV: `prov:wasDerivedFrom`, `prov:wasAttributedTo`) and a **publication-info** graph, all signed and content-addressed. A 2025 paper argues nanopubs cannot represent assertions derived from *multiple* sources and proposes PROV-K. *Relevance [I]:* the closest existing model for our "knowledge object + provenance" pair. Its multi-source limitation is exactly our case (syntheses).

**W3C PROV-O** [B] Standard vocabulary: Entity, Activity, Agent; `wasGeneratedBy`, `used`, `wasDerivedFrom`, `wasAttributedTo`. *Relevance [I]:* use its *concepts* for our provenance model. We do not need RDF.

**Truth maintenance systems** (Doyle 1979 JTMS; de Kleer 1986 ATMS) [B] Record justifications for each belief. When a premise is retracted, everything that depended on it is retracted automatically. The **ATMS** maintains many consistent *contexts* (assumption sets) simultaneously. *Relevance [I]:* **highly relevant and under-explored by LLM systems.** (1) Deletion and correction propagation is justification-based retraction. (2) ATMS contexts are a formal model of **plural interpretations over shared evidence**. We probably don't want a full ATMS, but its justification graph is the right shape.

**Incremental view maintenance / differential dataflow** (e.g., McSherry et al.; DBSP, 2023) [B] Maintain query results under input changes without recomputing from scratch. *Relevance [I]:* framing "accumulated knowledge" as **materialized views over evidence** gives us clear semantics for incremental update and invalidation. LLM-derived views are not deterministic functions, so the analogy is partial.

**Event sourcing** [B] State is a fold over an append-only event log. *Relevance [I]:* natural fit for the observation log and audit trail. Conflicts with deletion unless events carry references to redactable content and not the content itself.

**Versioned databases (Dolt, TerminusDB)** [B] Git-like branch, merge and diff over tables or graphs. *Relevance [I]:* possible implementation substrates. Their merge semantics assume convergence, which conflicts with P4. Evaluate later; not an MVP dependency.

## D. Summarization, plurality and erasure

[V 2026-12-03, search results; papers not yet read in full]
- **"Can AI Truly Represent Your Voice in Deliberations?"** (arXiv 2510.05154): benchmark of 18 LLMs summarizing deliberations; systematic under-representation of minority viewpoints, with the minority-bias metric about 34× a random-sampling baseline.
- **EMNLP 2026** (aclanthology 2026.emnlp-main.876): repeated, recursive LLM transformations narrow political diversity, mostly in the first few rounds.
- **TransTrace** (IJCNLP–AACL 2025): chained summarization accumulates omissions and reinterpretations.
- **Fair Abstractive Summarization of Diverse Perspectives** (arXiv 2311.07884): fairness metrics for perspective coverage. **Candidate source of plurality metrics.**
- **Information fidelity in LLM-compressed financial analysis** (arXiv 2606.29251): summaries can be grounded yet still change decisions by dropping scope qualifiers.

*Relevance [I]:* these papers are the strongest evidence that **P3 and P4 conflict unless the architecture prevents recursive summarization**, and they give us metrics to borrow.

## E. Graph-based retrieval and agent memory

**Microsoft GraphRAG** [V 2026-12-03, secondary] LLM extracts an entity/relation graph, runs community detection, and pre-generates hierarchical community summaries. Expensive indexing up front, cheap queries. Updates historically required substantial recomputation. *Relevance [I]:* "community summaries" are a precedent for emergent derived structure. A possible baseline. Not designed for plurality or provenance.

**LightRAG** [V, secondary] Cheaper graph extraction without community summaries. Incremental behaviour not verified.

**Graphiti (Zep)** [V 2026-12-03, secondary] Temporal knowledge graph for agent memory. New data ("episodes") is integrated incrementally. **Bi-temporal** edges carry validity intervals (`t_valid`, `t_invalid`), and conflicting facts are *invalidated, not deleted*. *Relevance [I]:* **the most mature incremental design we found.** Bi-temporality (when something was true vs. when we learned it) and invalidate-don't-delete are both directly applicable. *Limitation:* assumes a single-truth world (contradiction leads to invalidation). Plural accounts would need a different conflict policy.

**Temporal GraphRAG (TG-RAG, arXiv 2510.13590)** [V, search] Incremental temporal graph with reports regenerated only for new time nodes and their ancestors. A precedent for **localized regeneration**.

**Karpathy's "LLM Wiki" pattern (gist, April 2026)** [V 2026-12-03, secondary] An LLM incrementally "compiles" sources into a persistent, interlinked Markdown wiki in a Git repository. Ingesting a source updates pages, flags contradictions and strengthens links. *Relevance [I]:* **the clearest articulation of H2** and very close to our "accumulate" principle. It is also cheap to prototype, which makes it a **strong baseline candidate**. *Limitations:* single perspective, page-level provenance only, and recursive rewriting of pages (see §D).

## F. Streaming topic and event detection

**Topic Detection and Tracking (TDT, DARPA 1990s)** [B] Detecting new events in news streams and tracking them. *Relevance [I]:* decades of evaluation methodology for **novelty detection** and **first story detection**.

**BERTopic** [V 2026-12-03] Embeddings → UMAP → HDBSCAN → class-based TF-IDF labels. Supports `partial_fit` online learning with compatible components, and dynamic topics over time. Known issue: incremental runs produce many hard-to-interpret topics. **BERTrend** (arXiv 2411.05930) merges per-period models to detect emerging trends. *Relevance [I]:* **the obvious "conventional topic clustering" baseline**, and possibly System 0 machinery.

**LLM-assisted story detection** [V, search] SCStory (online story discovery with continual learning), Škvorc et al. 2025 (real-time story identification), **StreamBench** (arXiv 2603.19250, 2026: 605 events, 15k documents; LLMs still struggle with event-boundary detection). *Relevance [I]:* StreamBench may be **usable as an evaluation dataset** with ground-truth event labels. To investigate.

## G. Grounding, NLI and fast semantic judgment ("System 1")

**MiniCheck** (Tang, Laban, Durrett, EMNLP 2024) [V 2026-12-03] Small fact-checkers (best: 770M Flan-T5) for "is this sentence supported by this document"; reported at GPT-4 level on LLM-AggreFact at about 400× lower cost. Authors' own benchmark. *Relevance [I]:* **a candidate grounding checker** for every synthesis claim → cited evidence. See the LLM-AggreFact leaderboard for current alternatives (AlignScore, HHEM, etc. — not checked).

**NLI cross-encoders (e.g., DeBERTa-v3 fine-tuned on MNLI/ANLI)** [B] Cheap local entailment/contradiction classification. Weak on informal social-media text and out-of-domain inputs.

**TypeSafe AI — Jev** [V 2026-12-03] See [feasibility §1](feasibility.md#1-system-1-candidates-including-jev).

## H. AT Protocol and Bluesky ecosystem

See [feasibility §3](feasibility.md#3-at-protocol--bluesky-as-a-data-source) for technical and ethical details.
- **Jetstream** [V, GitHub repo docs]: filtered JSON stream of repository events; v2 API; short replay window.
- **User Intents proposal (0008)** [V, GitHub]: draft lexicon for per-account reuse preferences (`syntheticContentGeneration`, `bulkDataset`, `protocolBridging`, `publicAccessArchive`); undefined by default; no research exemption for generative AI; good-faith norms only.
- **Permissioned data proposal (0016)** [V, title only]: not yet read; possibly relevant to future non-public engines.
- **Research datasets** [V, search]: PolitiSky24 (arXiv 2506.07606) with explicit ethics statement; a 235M-post dataset (PMC11537377); the 2024 Hugging Face dataset withdrawal after backlash.
- **ActivityPub/Mastodon** [B]: an alternative substrate with stronger community norms against data collection and weaker streaming access. Not recommended for the MVP.

## I. Existing large-scale sensemaking over social media (the dual-use mirror)

Raised by the founder: platforms such as X already have sensemaking capabilities at their core. That's right, and it matters for positioning. [B] unless noted; not yet researched.
- **Platform-native:** trending topics; X's AI-generated summaries of trending stories (Grok-based); Community Notes (§B).
- **Commercial "social listening"** (e.g., Brandwatch, Meltwater, Talkwalker): topic, sentiment and narrative tracking for brands and PR.
- **OSINT / threat-intelligence platforms** (e.g., Dataminr, Babel Street): real-time event detection and narrative monitoring, sold to governments, security teams and newsrooms.
- **Influence-operations research** (e.g., academic disinformation labs; Graphika-style network analysis).

*Relevance [I]:* **today's large-scale sensemaking over public posts is done *on* people *for* institutions** (platforms, marketers, security services). Technically, Noosphere is the same kind of machine. What distinguishes it has to be **who it serves and who governs it**: sensemaking *by and for* communities, with provenance, plurality and contestability. That is a governance property, not a technical one. **The dual-use risk is central, not peripheral.** *Action:* research these systems' capabilities and published methods. They are also implicit baselines for "what can already be done."

## J. Candidate baselines and reusable components (summary) [I]

| Use | Candidates |
|---|---|
| Baseline: chronological/keyword | trivial |
| Baseline: embedding retrieval / RAG | sentence-transformers + vector index |
| Baseline: topic clustering | BERTopic (online or dynamic) |
| Baseline: one-shot LLM report | Talk to the City pipeline; long-context frontier model over the full window |
| Baseline: incremental wiki | LLM Wiki pattern |
| Grounding check | MiniCheck-class models; LLM judge (calibrated) |
| Plurality metrics | arXiv 2311.07884, 2510.05154 |
| Event ground truth | StreamBench; retrospective events |
| Provenance concepts | W3C PROV, nanopublications |
| Temporal / invalidation | Graphiti bi-temporal model; TMS justifications |

## Deeper-dive queue

1. Read the Talk to the City (`tttc-light-js`) and Jigsaw `sensemaking-tools` source: extraction prompts, output schema, provenance handling.
2. Read arXiv 2510.05154 and 2311.07884 fully and extract plurality metrics.
3. Read Graphiti's data model docs (episodes, edges, invalidation).
4. Search: "living systematic review" automation; computational journalism and OSINT stream tools (e.g., Bellingcat tooling, Media Cloud, GDELT); argument mining on social media; claim-matching (fact-checking literature).
5. Read the Bluesky developer guidelines and community guidelines directly (host blocked from this environment).
6. Read the StreamBench paper for dataset licensing and fit.
7. Look for prior "plurality-preserving summarization" systems explicitly designed against consensus collapse.
