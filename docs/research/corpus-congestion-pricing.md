# Development corpus: NYC congestion pricing on Bluesky

> Status: **Collected** 2026-12-03, on the founder's Mac (`~/noosphere-data/cp`). **Aggregates only here; no post data in the repository.**
> Collector: [`spikes/corpus/collect.py`](../../spikes/corpus/collect.py). Query `"congestion pricing"`, window 2024-06-01 → 2026-11-30, one authenticated search per day with full pagination. Development corpus under [ADR-0002](../decisions/0002-hybrid-domain-strategy.md).

| Measure | Value |
|---|---|
| Posts (unique URIs) | **45,787** |
| Removed by deletion recheck | 0 (recheck run immediately after collection) |
| Replies | 36.1% (16,531) |
| Distinct authors (salted hashes) | 17,831 (about 2.6 posts per author) |
| Language tags | en 40,939; none 4,367; fr 126; de 100; es 62; 54 distinct tags in all |

**Per month:**

| | J | F | M | A | M | J | J | A | S | O | N | D |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2024 | | | | | | 2,910 | 409 | 373 | 379 | 191 | 1,836 | 1,388 |
| 2025 | 11,164 | 8,941 | 2,671 | 2,577 | 1,946 | 1,248 | 1,048 | 464 | 513 | 386 | 457 | 1,127 |
| 2026 | 1,281 | 365 | 964 | 439 | 373 | 325 | 392 | 375 | 340 | 415 | 490 | |

Notes [I]:
- The total matches X0's `hitsTotal` estimate (~46k). January 2025 (11,164) exceeds the 10k cap seen in unauthenticated search, which confirms the cap was truncating.
- **X1 window (Nov 2024 – Apr 2025): 28,577 posts**, about 25k of them English. X1 samples 4,000 candidates from it.
- Deletion recheck should be re-run before each experiment that uses the corpus, and before any results are shared.
- Collector bug (found by the Mac session through code reading): resume keys were read with `.split()`, so keys containing a space never matched and a resumed run re-fetched every day (output stayed correct because of deduplication). Fixed 2026-12-03 (`.splitlines()`).
