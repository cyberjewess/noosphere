# X0 — Signal-Density Study (development corpus: NYC congestion pricing)

> Status: **In progress**, started 2026-12-03. Authorized by the founder. Throwaway spike, not application code.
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

*Pending founder labeling.*

## Data handling

- Sample and volume files are kept outside the repository, in this session's scratchpad, and deleted when the study concludes. Only aggregate numbers go into this document.
- Labeling page: a private claude.ai artifact (owner-only) holding post text, with labels stored in its database. To be deleted, or emptied of post text, when the study concludes.
