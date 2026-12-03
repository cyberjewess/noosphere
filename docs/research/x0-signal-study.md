# X0 — Signal-Density Study (development corpus: NYC congestion pricing)

> Status: **Concluded** 2026-12-03 (H0 supported; see Conclusions). Authorized by the founder. Throwaway spike, not application code.
> Tests **H0** (signal sufficiency) for the low-risk development corpus chosen under [ADR-0002](../decisions/0002-hybrid-domain-strategy.md).
> **No post data is in this repository.** The sample lives outside the repo, and labeling happens in a private claude.ai page that only the founder can open.

## Question

*Does a keyword-defined Bluesky slice about NYC congestion pricing contain enough sensemaking-relevant signal, and enough plurality, to serve as the development corpus?*

Draft sensemaking question for the corpus: *How is NYC congestion pricing understood and contested on Bluesky over time: which positions, claims, evidence and experiences appear, and how do they shift?*

## Access findings [V 2026-12-03, direct testing]

- `api.bsky.app/xrpc/app.bsky.feed.searchPosts` **works without authentication** for the first page (≤100 results), with `since`/`until`, `sort=latest` and `hitsTotal`.
- `public.api.bsky.app` returns **403** for search (confirms community reports).
- **Cursor pagination without authentication returns 403** ("administrative rules"). A complete historical corpus needs authenticated access with a researcher account. A sample does not: one first-page query per short time window is enough.
- `hitsTotal` appears capped at **10,000** per query.
- Network: required a new personal cloud environment (`noosphere`) allowing `api.bsky.app`, `public.api.bsky.app`, `bsky.social` and `docs.bsky.app`.

## Method

Script: [`spikes/x0/sample.py`](../../spikes/x0/sample.py) (standard library only; refuses to write inside the repo).

- **Window:** 2024-06-01 → 2026-11-30 (30 months).
- **Arms:** *narrow* `"congestion pricing"` (150 posts); *broad* `"MTA"` (50 posts), as a keyword-noise comparison.
- **Volume:** monthly `hitsTotal` per arm (approximate; capped at 10k).
- **Sampling:** the sample is spread across months in proportion to volume. Within a month, a uniformly random 1-hour window is queried (latest ≤100) and one random post is taken. **Known bias:** quiet hours are slightly over-represented, and two low-volume months (2024-09, 2024-10) yielded 0 of their 1 allocated post each.
- **Stored fields:** URI, CID, `createdAt`, `indexedAt`, languages, text, reply flag, embed type, link-card title/description/domain, quoted text (≤300 chars), and a **salted hash** of the author DID. **Dropped:** engagement counts, labels, handles, display names.
- **Labeling is blind to arm**, and items are shuffled. The founder answers:
  1. About? (congestion pricing / other NYC transit or streets / something else / can't tell)
  2. Adds something? (claim, fact, experience, argument or question vs. reaction, joke or bare link). Asked only if it's on topic.
  3. Stance on congestion pricing (supports / opposes / mixed / neutral or unclear). Asked only if it's about congestion pricing.
  - Optional ★ *notable* flag for qualitative examples.

## Early findings (before labeling)

- **Volume is small and bursty.** About **46k+** posts matched "congestion pricing" over 30 months (lower bound, since January 2025 hit the cap). That is roughly 50/day on average, with spikes:
  - June 2024: about 3k, matching the reported pause of the plan [B];
  - November 2024 – February 2025: from the plan's revival to launch and the federal challenge [B];
  - January 2025: 10k+, the launch month.
  - Implication [I]: the full corpus is about 46–60k posts, maybe 2–4M tokens. That is **above a 1M context window as a whole but below it month by month**, so the long-context baseline (B3) needs chunking across the full window and fits within single months. That is a good setting for testing H2.
- **Sample composition (narrow arm, n=148):** 132 tagged English; 56 replies (38%); 60 with link cards (41%); 15 quote posts; 139 distinct authors out of 148 posts. Low concentration, so no single account dominates.
- **Keyword noise in the broad arm:** about half of the "MTA" sample is **Portuguese** (likely the colloquial abbreviation "mta" for *muita/muito* [I]); other "MTA"s also appear. Broad keywords need language and context filters. Narrow phrases are much cleaner.

### Monthly volume (`hitsTotal`, approximate; "+" = capped)

| Month | "congestion pricing" | "MTA" |
|---|---|---|
| 2024-06 | 3,011 | 1,070 |
| 2024-07 | 422 | 442 |
| 2024-08 | 378 | 2,909 |
| 2024-09 | 393 | 10,000+ |
| 2024-10 | 202 | 10,000+ |
| 2024-11 | 1,893 | 6,480 |
| 2024-12 | 1,420 | 5,472 |
| 2025-01 | 10,000+ | 6,948 |
| 2025-02 | 9,252 | 4,906 |
| 2025-03 | 2,747 | 4,560 |
| 2025-04 | 2,675 | 4,179 |
| 2025-05 | 2,054 | 3,774 |
| 2025-06 | 1,275 | 3,766 |
| 2025-07 | 1,101 | 4,104 |
| 2025-08 | 483 | 4,435 |
| 2025-09 | 534 | 4,006 |
| 2025-10 | 410 | 4,756 |
| 2025-11 | 488 | 3,721 |
| 2025-12 | 1,272 | 4,313 |
| 2026-01 | 1,363 | 3,957 |
| 2026-02 | 378 | 2,832 |
| 2026-03 | 1,036 | 3,161 |
| 2026-04 | 476 | 2,870 |
| 2026-05 | 412 | 3,435 |
| 2026-06 | 337 | 2,750 |
| 2026-07 | 409 | 2,568 |
| 2026-08 | 383 | 2,400 |
| 2026-09 | 344 | 2,341 |
| 2026-10 | 423 | 2,893 |
| 2026-11 | 496 | 4,240 |

## Pre-registered interpretation (written before labeling)

For the **narrow arm**:

| Measure | Good | Workable | Rethink |
|---|---|---|---|
| Share about congestion pricing or NYC transit | ≥ 60% | 30–60% (needs a relevance filter) | < 30% |
| Share of on-topic posts that add something | ≥ 40% | 20–40% | < 20% |
| Share of congestion-pricing posts opposing or mixed | 5–30% (a minority worth preserving: good for H8) | < 5% (thin; corpus-wide count still matters) | > 50% (no "minority" to test) |

Corpus-level check: with about 46k posts, even a 3% opposing share gives roughly 1,400 opposing posts, which is enough to test minority survival. The sample estimates carry wide intervals (±7–8 percentage points at n≈150), and are used for go/no-go only.

## Results

### Provisional: Claude's labels on all 200 (2026-12-03)

The founder pushed back on labeling 200 posts by hand, so the design changed (founder agreed):
- Claude labeled all 200 in-session. These are interactive judgments, not a pipeline.
- The founder labels a **random 50 of them, blind** (they never see Claude's labels).
- The overlap measures human–model agreement, an early form of **X3** (calibration). The headline numbers stand only if agreement is acceptable.

Labeling conventions Claude applied:
- "Congestion pricing" includes congestion pricing **anywhere** (about 12 posts concern Toronto, Chicago, California, Portland, Philadelphia or Denmark). This matches the label wording on the page.
- A headline-only post counts as "adds something". A bare link, or a link with only a reaction, does not.
- A stance stated without any reason ("Philly deserves congestion pricing") counts as not adding something.
- News reporting counts as stance "none".

| Measure (narrow arm, n=148) | Value | 95% CI (Wilson) | Pre-registered band |
|---|---|---|---|
| On topic (congestion pricing or NYC transit) | 88% (130) | 82–92% | **Good** (≥ 60%) |
| Adds something, among on-topic posts | 65% (84/130) | 56–72% | **Good** (≥ 40%) |
| Oppose or mixed, among congestion-pricing posts | 6% (8/127) | 3–12% | **Good, low end** (5–30%) |
| Oppose or mixed, among posts that state a stance | 10% (8/79) | – | – |

Broad arm ("MTA", n=52): on topic **23%** (14–36%), so **rethink**. Mostly Portuguese colloquial "mta", plus other MTAs (Maryland, Maine Turnpike, a football club, mail transfer agents, a German job title).

**Provisional interpretation [I]:**
- **H0 is supported for the narrow phrase.** The slice is mostly on topic and substantive.
- **Opponents are a real but small minority.** About 6% of congestion-pricing posts oppose it or are mixed, against about 56% supporting. Corpus-wide that is roughly 46k × 0.88 × 0.06 ≈ **2,400 posts**: thin enough to be at risk of erasure, numerous enough to measure. That is good for H8.
- **The opposition looks heterogeneous:** first responders' cost burden, Chinatown residents, partisan election framing, tabloid framing of ride-hail profits, and one "wrong people pay" equity critique. These are distinct minority positions, which is exactly what plurality preservation needs to keep apart rather than merge into "opposition."
- **Broad keywords are unusable without filters.** Corpus definition should use phrase queries plus language filters, and possibly seed accounts.
- **About 40% of posts are replies**, so many need thread context to interpret. Thread expansion should be part of corpus building.

### Founder's 50 blind labels and agreement (2026-12-03)

The founder labeled a random 50 (37 narrow, 13 broad) without seeing Claude's labels. Agreement is measured on the overlap. κ is Cohen's kappa, which corrects for chance agreement.

| Question | Raw agreement | κ (all 50) | κ first 25 → last 25 (by labeling order) |
|---|---|---|---|
| On topic vs. off | 86% | **0.65** | 0.17 → **0.83** |
| About (4-way) | 76% | 0.59 | 0.44 → 0.69 |
| Adds something (n=33, both on topic) | 79% | **0.25** | 0.34 → 0.15 |
| Stance (n=25, both congestion pricing) | 76% | **0.62** | 0.58 → 0.63 |

The founder's sense that they "got better at it over time" **holds for relevance** (κ 0.17 → 0.83, small n), **not for "adds something"**, and is flat for stance.

**Founder-only estimates (narrow arm, n=37):** on topic 84% (31); adds something 84% of on-topic posts; stance among congestion-pricing posts: 13 support, 8 none, **5 oppose (19%)**. The interval is wide (about 8–38%).

### What the disagreements show (the useful part)

Most disagreements are **convention differences, not errors**. Several point straight at the data model.

1. **"About" vs. "mentions."** The founder labeled posts that mention congestion pricing in passing, while being *about* something else (a governor's beer post, a transit agency's headquarters, a partisan jab), as "other" or "off". Claude labeled them congestion pricing. → In the conceptual model, `about` and `mentions` should be **different relations**.
2. **Scope: NYC vs. anywhere.** The founder labeled non-NYC congestion pricing (Chicago, Denmark) as off. Claude followed the page's wider wording. The label wording was ambiguous. **Convention adopted: the research question is NYC.**
3. **Author stance vs. evidence direction.** The founder labeled news shares of favorable outcome data (traffic down, ridership up) as **support**. Claude labeled them **none** because they are reporting. Both are defensible because they measure different things: *what the author believes* vs. *which way the content points*. → The model must keep **author stance** separate from **evidence direction** (the latter is a `supports`/`contradicts` relation to a claim).
4. **Bare links.** The founder counted a bare link share as adding something (the linked article carries the content). Claude did not. → For social media, **the evidence often lives in the linked document**. An observation should be able to reference external documents as part of its content, with provenance ("shared by", not "asserted by").
5. **"Adds something" is a poor construct.** Agreement is low and doesn't improve with practice. Replace it with a **kind** label (report/news, argument, experience, question, reaction/joke), which is closer to what synthesis needs.

### Conclusions

- **H0: supported.** Both labelers put on-topic share for the narrow phrase at 84–88%. The development corpus is viable.
- **Plurality exists but its size is uncertain.** Opposition is about 6% (Claude, all 200, counting mentions) to about 19% (founder, 37, "about" only). Either way it is in the pre-registered "good" band, and it is **larger among posts truly about the policy than among posts mentioning it**.
- **System 1 signal (early X3 data point):** model–human agreement on relevance reached κ ≈ 0.8 once the human's conventions settled. On stance it is about 0.6. Relevance looks automatable; stance needs a better codebook before we can judge.
- **Method lessons:** write a **codebook** before labeling; include a **warm-up round** that isn't counted; define "about" vs. "mentions" and author stance vs. evidence direction explicitly.

### Follow-ups

- Feed findings 1, 3, 4 and 5 into [conceptual-model](../architecture/conceptual-model.md) (done 2026-12-03, §4 notes).
- Delete the scratchpad sample and the labeling page's post text once the founder confirms the study is closed.

## Data handling

- Sample and volume files are kept outside the repository, in this session's scratchpad, and deleted when the study concludes. Only aggregate numbers go into this document.
- Labeling page: a private claude.ai artifact (owner-only) holding post text, with labels stored in its database. To be deleted, or emptied of post text, when the study concludes.
