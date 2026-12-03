# Technical Feasibility Notes

> Status: **First pass**, 2026-12-03. Evidence labels as in [landscape](landscape.md): [V] verified this session, [B] background knowledge, [I] interpretation. Prices and policies change often, so re-check before relying on any number here.

## 1. System 1 candidates, including Jev

### 1.1 TypeSafe AI — Jev

Sources [V 2026-12-03]: community-maintained [awesome-typesafe-jev](https://github.com/AbdelStark/awesome-typesafe-jev) (explicitly unaffiliated with TypeSafe), a detailed community [reference gist](https://gist.github.com/pjburnhill/adf8d28efcad9df037bfdece178ef965) (its author notes the examples "were not run against a live TypeSafe account"), and arXiv search results. **We did not read TypeSafe's own docs** (docs.typesafe.ai). That is required before any adoption decision.

**What it is.** A hosted "System One" decision model. It returns **typed probabilistic answers** to questions about a text "state". It does not generate text.

| Primitive | Input | Output |
|---|---|---|
| **Noul** | yes/no question (+ optional true/false criteria) | P(yes) |
| **Choice** | question + up to 255 named options with descriptions | distribution over options, argmax, confidence |
| **Score** | question + ordered scale of 2–10 described levels | probability-weighted position, distribution, confidence |

Several questions can share one state in a single request. Endpoint: `POST https://api.typesafe.ai/v1/systemone` (per gist). Also offered through Cloudflare Workers AI, OpenRouter, Vercel and Netlify gateways.

**Vendor-reported claims (unverified):**
- About $0.042 per million input tokens; output tokens free (as of 2026-10-09).
- Rate limits 100k input tokens/s, 80 requests/s.
- Latency roughly 70–500 ms ("indicative, not guaranteed").
- Budget of 64k tokens per request and 32k per question. Text only.
- Trained with "Reinforcement Learning for Calibrated Decisions (RLCD)". Weights and training are undisclosed.
- Publicly introduced 2026-09-15 (early access). Versions 1.13.x–1.14.x.

**Vendor-documented limitations:** weak on multi-step reasoning, negation and multi-hop; unreliable for numbers and dates; sensitive to large irrelevant state **and to adversarial instructions embedded in state**; option order affects Choice; no explanations; "confidence" measures how concentrated the distribution is, not correctness.

**Independent findings (small studies, author-run):** position bias (in one dice test, 82.9% of mass went to the first option); about 95% "unknown" on ambiguous bias items when offered, and **overconfidence on contested items**; ties at high probability that hurt ranking; a prompt-injection guard built on Jev "can be swayed by adversarial transcript content"; exact version is opaque through some gateways. One 111-case action-gating study found Jev roughly on par with Claude (100 vs 102 labels matched).

**Assessment [I]:**
- **Interface: excellent fit.** Noul/Choice/Score is very close to the minimal set of *typed semantic operations* the handoff asks for. **We should adopt the interface shape regardless of backend.**
- **Model: promising, unproven for our use.** Our inputs are informal, contested and sometimes adversarial social text, which is the territory where independent studies found weaknesses. Hosted-only and closed means reproducibility depends on a young vendor's versioning.
- **Economics: very cheap, but cheap is not the binding constraint** at MVP scale (§4).
- **Recommendation:** treat Jev as one backend in a System 1 benchmark (Experiment X2 in [methodology](../evaluation/methodology.md)), alongside local NLI/cross-encoders and Claude Haiku 5.5. Decide on our own labeled data.

### 1.2 Alternatives [B unless noted]

| Option | Strengths | Weaknesses |
|---|---|---|
| Embeddings (local: sentence-transformers family, e.g., BGE/GTE/Nomic/Qwen3-Embedding) | Free locally; fast; relevance, dedup, clustering, novelty | Similarity ≠ relationship; no stance/contradiction |
| Cross-encoder rerankers | Better pairwise relevance | Pairwise cost; O(n) per query |
| NLI models (DeBERTa-v3 MNLI/ANLI) | Local entailment/contradiction | Brittle on informal text; 3-way labels are coarse |
| MiniCheck-class grounding checkers [V] | Cheap, strong claim-vs-document support | English-centric; document grounding only |
| Small local LLMs (e.g., 1–8B instruct) | Flexible, private, free per call | Slower on CPU; quality variance; ops burden |
| **Claude Haiku 5.5** [V pricing] | $0.10/$0.50 per M tokens (≤100k-token prompts); strong instruction following; structured outputs | Hosted; per-call latency; costs more than Jev |
| Conventional statistics | Free; interpretable (burst detection, TF-IDF, co-occurrence) | Shallow |

## 2. Claude access: subscription vs API

**Verified 2026-12-03:**
- **Consumer Terms** (effective 2025-10-08) prohibit accessing the services "through automated or non-human means, whether through a bot, script, or otherwise", *except* "when you are accessing our Services via an Anthropic API Key or where we otherwise explicitly permit it."
- **Help center article "Use the Claude Agent SDK with your Claude plan"** (updated 2026-10-30): when signed in with a Claude plan, the Agent SDK and `claude -p` "still draw from your subscription limits." A previously announced change was paused in June 2026. Max, Ultra and Team plans now include monthly API credits usable with an API key. **Pro is not listed** for those credits.
- Policy changed several times during 2026, and secondary sources disagree about whether subscription OAuth credentials may be used *inside other tools or products*.

**Interpretation [I]:**
- **Allowed and sensible:** interactive Claude Code use for research, writing docs, and building and debugging the engine. Possibly occasional *researcher-initiated* `claude -p` runs for personal analysis.
- **Not appropriate:** a long-running ingestion or synthesis daemon authenticated with the Pro subscription. It risks violating terms, depends on small rolling limits, and records no stable model version in provenance.
- **Recommended:** a pay-as-you-go **API key** with a hard monthly spend cap for every pipeline call. Use the **Batch API (50% discount)** for non-urgent synthesis and prompt caching for shared prefixes. Record exact model IDs. Total MVP cost is likely tens of dollars per month (§4).

## 3. AT Protocol / Bluesky as a data source

### 3.1 Jetstream [V 2026-12-03, from github.com/bluesky-social/jetstream docs]

- Converts the CBOR repository firehose into **JSON events**. The current API is v2 (`network.bsky.jetstream.subscribeEvents`). The legacy v1 `/subscribe` is still served, with different parameter names (`wantedCollections`, `wantedDids`).
- **Filters (v2):** `kinds` (commit / identity / account / sync), `dids`, `collections` (e.g., `app.bsky.feed.post`). They combine with AND.
- **Events:** commits carry `did`, `rev`, `operation` (create/update/delete), `collection`, `rkey`, `cid`, `record` (absent on delete) and a timestamp. **Deletes and account deactivations arrive as events, and consumers are responsible for applying them.**
- **Cursor:** instance-local sequence number or a unix-microsecond timestamp. Inclusive and at-least-once delivery, so **consumers must deduplicate**.
- **Replay window: short**, roughly 36 hours by default per the docs (configurable per instance). Bluesky-hosted HTTP replay endpoints are reportedly metered and need an API key [V, search snippet; not confirmed].
- **Not signed.** Jetstream drops repository signatures. Verification is possible only by re-fetching from the PDS. Fine for research.

### 3.1a Reconstructing a historical timeline

Jetstream replays only about 36 hours, so a retrospective corpus has to be rebuilt from search or from repositories.
- **Search (`app.bsky.feed.searchPosts`)** [V 2026-12-03, tested directly in X0]: `api.bsky.app` serves the first page (≤100) **without authentication**, including `since`/`until`, `sort=latest` and `hitsTotal` (capped at about 10k). `public.api.bsky.app` returns 403, and **unauthenticated cursor pagination returns 403**. So sampling works without login, but a complete corpus needs a researcher account. See [x0-signal-study](x0-signal-study.md).
- **Repository export (`com.atproto.sync.getRepo`)** [B]: the full record history for a given account, as a CAR file. Complete per account, but it collects *everything* a person posted, so filter by topic immediately and discard the rest (data minimization). Best suited to **public institutional accounts** (advocacy orgs, agencies, officials, outlets).
- **Ordering** [B]: posts carry a client-asserted `createdAt` (can be wrong or backdated). Post record keys are TIDs that encode a timestamp, which gives a sanity check. The AppView also reports `indexedAt`. Threads can be rebuilt from reply and quote references.

**Pitfalls for retrospective evaluation [I]:**
- **Leakage from the future.** Like, repost and reply counts, labels, profile bios and account status are *as of collection time*. A replay must not show any of these as if they were known at the post's time. Record collection time and strip or quarantine as-of-now metadata.
- **Survivorship bias.** Deleted posts and departed accounts are missing. This is ethically correct (deletions already applied) but makes the corpus a biased record of what was said at the time.
- **Keyword selection bias.** Search finds posts containing the terms and misses posts that are related but phrased differently, which is exactly the "superficially unrelated" signal H1 hopes to find. Mitigation: combine keyword search with full timelines of seed institutional accounts and thread expansion.

### 3.2 Volume [V, secondary]
Bluesky reported about 1.41B posts in 2025, an average of about 3.9M per day. A narrow topical or community slice is likely 10³–10⁵ posts per day, which a laptop handles easily.

### 3.3 Policy and ethics [mixed]
- **Developer guidelines** reportedly require "a method for deleting content a user has requested to be deleted" [V, second-hand quote; primary page unreachable from this environment, **must verify**].
- **User Intents (proposal 0008)** [V]: a *draft* `org.user-intents.declaration` record with four intents. Undefined is the default. There is no research exemption for `syntheticContentGeneration`. The bulk-dataset intent covers *publicly redistributed* snapshots, not restricted research datasets. Good-faith norms only.
- **Community expectations:** the November 2024 Hugging Face dataset of one million posts was withdrawn after backlash over consent and traceable identifiers [V].
- **Self-labels:** Bluesky has an account-level preference discouraging display to logged-out users (`!no-unauthenticated`) [B, **must verify**]. Honoring it is a cheap good-faith filter.

**Interpretation [I]:** Bluesky is workable for a **local, non-redistributed research instrument** that (1) honors deletions end-to-end, *including derived knowledge*; (2) respects any declared user intents and logged-out-visibility preferences; (3) never publishes derived knowledge naming or profiling individuals; (4) never redistributes the corpus; and (5) documents its sampling and retention. Whether output from such an instrument can *ever* be published is a separate question (OQ-4).

### 3.4 Alternatives and complements [I]
- **Voluntary contributions** (the founder's own notes, a consenting group's messages): best ethics and a real user, but small and private.
- **Public institutional text** (council minutes, public-comment dockets, local news): clearer norms, often better signal, slower.
- **Existing research datasets with ground truth** (e.g., StreamBench): best for evaluating reproducibly, but not "distributed human expression".
- A **mixed corpus** (Bluesky slice + local news + public records about the same phenomenon) would test cross-source sensemaking, at the cost of complexity.

## 4. Rough cost envelope

Assumptions, for illustration only: a slice of 10k posts/day, about 60 tokens of text per post, a 30-day experiment window.

| Operation | Tool | Tokens/day | Approx. $/day |
|---|---|---|---|
| Embeddings | local | – | ~0 (CPU) |
| Per-post triage/annotation (prompt overhead ~400 tok) | Haiku 5.5 | ~5M in, ~0.5M out | ~$0.75 |
| same | Jev | ~5M in | ~$0.21 |
| Synthesis/revision, 50 triggers/day × 20k in / 2k out | Opus 5.5 ($4/$20) | 1M in, 0.1M out | ~$6 (≈$3 batch) |
| same | Sonnet 5.5 ($2/$10) | | ~$3 (≈$1.5 batch) |
| Long-context baseline, weekly full-window run (~4M tok, needs chunking) | Opus 5.5 | | ~$16/run |

[V] prices from Anthropic's current model table (cached 2026-11-03): Opus 5.5 $4/$20, Sonnet 5.5 $2/$10, Haiku 5.5 $0.10/$0.50 per M tokens; Batch API 50% off. [I] for everything else.

**Conclusion [I]:** total MVP compute is likely **$50–250/month** depending on synthesis frequency and model choice. That is meaningful for a self-funded project but not prohibitive. The binding constraints are **the founder's time** and **the quality of evaluation**. H3 (selectivity) becomes economically decisive only at much larger scale or with many engines.

## 5. Local-first stack considerations (not decisions)

- Everything except hosted model calls can run on one laptop: SQLite or DuckDB, a local vector index, local embeddings, a small web UI. [I]
- A frozen corpus of about 300k short posts is around 100–300 MB including embeddings. Trivial. [I]
- **Language choice, storage engine and framework are explicitly undecided** (see [decisions](../decisions/README.md)).
