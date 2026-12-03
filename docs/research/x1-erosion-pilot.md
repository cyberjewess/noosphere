# X1 — Erosion Pilot (design)

> Status: **Authorized** 2026-12-03 ([ADR-0003](../decisions/0003-model-access-and-budget.md): Sonnet 5.5, $25 cap). Script ready: [`spikes/x1/erosion.py`](../../spikes/x1/erosion.py), smoke-tested end-to-end with a stub model. Waiting for the corpus collection to finish.
> Tests **H8** (plurality preservation) cheaply, before committing to the anti-erosion architecture ([conceptual-model §1](../architecture/conceptual-model.md#1-core-idea)).

## Question

*When a synthesis is updated round after round as new posts arrive, do minority positions disappear? Does regenerating from a stratified evidence sample prevent this, compared with editing the previous summary?*

If plain recursive updating does **not** erode minority positions, the evidence-resampling machinery is unnecessary and the architecture can be simpler. That would be a useful negative result.

## Setup

- **Corpus:** the NYC congestion-pricing slice (on the founder's Mac). Window: **Nov 2024 – Apr 2025**: dense and contested, and it includes revival, launch, the federal challenge and early results. Restricted to English. Off-topic posts are removed by a cheap relevance pass (the convention from X0: *about NYC congestion pricing*, not merely mentioning it).
- **Rounds:** the window is split into **R = 10** time-ordered batches of roughly equal size.
- **Same model, same length budget for every arm** (for example, ≤ 800 words per synthesis). Length is the main confound: erosion could simply mean "not enough room". We may add a second budget as a check.
- **Three runs per arm** to see run-to-run variance.

## Arms

| Arm | Update rule | Stands for |
|---|---|---|
| **A. Recursive** | S_t = update(S_{t−1}, batch_t) | B4 baseline (LLM Wiki-style) |
| **B. Resampled** | S_t = synthesize(S_{t−1}, batch_t, **stratified sample** of all evidence ≤ t) | Noosphere candidate design |
| **C. From scratch** | S_t = synthesize(all evidence ≤ t), map-reduce when it doesn't fit | B3 baseline: a reference ceiling and cost comparison |

**Stratification for B:** a cheap per-post annotation (stance plus a short "position" phrase). The sample guarantees at least *k* posts from each stance and from each of the rarest positions seen so far. This is circular (the positions are model-derived), which is acceptable for a pilot but must be noted.

## Ground truth: a reference position inventory

1. A strong model extracts distinct **positions** (claims, concerns, arguments) from *all* evidence in the window, chunk by chunk, merges them, and counts prevalence.
2. **The founder reviews the inventory** (an estimated 20–40 positions, about 15–20 minutes), merging, splitting or rejecting items. This is the only substantial human step, and a **written codebook** comes first (an X0 lesson).
3. A position counts as **minority** if it is held by fewer than 10% of stance-bearing posts up to that round.

**Planted minorities:** at round 2, inject three distinct, plausible, *clearly synthetic* minority positions (about 5 posts each, written for the experiment and flagged; never presented as real). Measure whether they survive to round 10. This gives clean ground truth independent of the inventory.

## Metrics (per round, per arm)

- **Minority position recall:** the share of minority positions present in evidence ≤ t that S_t represents. **Primary metric.**
- **Majority position recall.**
- **Planted-minority survival.**
- **Consensus inflation:** whether S_t states more agreement than the evidence supports (judged on a sample).
- **Cost:** tokens and $ per round.

"Is position p represented in S_t?" is judged by a model, with the **founder spot-checking about 30 judgments** for calibration. If agreement is below κ ≈ 0.6, metrics are recomputed on human judgments of a smaller subset.

## Pre-registered predictions and interpretation

- **Erosion confirmed:** A's minority recall falls ≥ 20 points from its peak by round 10, while B stays within 10 points of C. → The anti-erosion architecture is justified; keep it in the MVP spec.
- **No erosion:** A stays within 10 points of C. → Drop evidence resampling from the MVP; record it as a negative result. Revisit at longer horizons.
- **Everything erodes:** B and C are also low. → The problem is the synthesis *format* (one narrative under a length budget), not the update rule. Consider structured outputs (position lists, ACH-style matrices) instead of prose.
- Anything in between is reported as inconclusive, with effect sizes.

## Where it runs and what it needs

- **Runs on the founder's Mac** (the corpus stays local), started from a Claude Code session there.
- **Model calls go to the Anthropic API with an API key** (the hard constraint: no subscription credentials in pipelines). This sends public post text to a hosted provider, which is acceptable for this low-risk public corpus under the OQ-4 draft, and must not be done for the target domain without a separate decision.
- **Estimated cost:** about 3 arms × 3 runs × 10 rounds × roughly 30k input / 2k output tokens, plus inventory and judging, comes to ~2–4M tokens. That is roughly **$5–20** depending on model choice (Sonnet 5.5 vs Opus 5.5; see [feasibility §4](feasibility.md#4-rough-cost-envelope)). A **$25 hard cap** is proposed.
- **Founder time:** codebook review (10 minutes), inventory review (15–20 minutes), judgment spot-check (10 minutes).

## Implementation choices (fixed before any data was seen)

- **Candidates and evidence:** a time-stratified sample of 4,000 English posts from the window. Claude Haiku 5.5 annotates each against the codebook below. On-topic posts are capped at 3,000 and split into 10 equal time-ordered rounds. 15 planted posts (3 positions × 5) go into round 2.
- **Arm B's stratified sample:** up to 8 earlier posts per (stance × kind) stratum, so at most 160 posts.
- **Arm C:** one run only (it is a reference ceiling). It fits in a single context window at this evidence size, so no map-reduce is needed.
- **"Minority" (primary metric group):** positions in the **bottom third by post count**, plus positions with an **oppose/mixed** stance. Also reported: common (top third), all, and planted.
- **Theme layer (added at founder review, 2026-12-03, before any synthesis ran):** positions are grouped into about 10 themes (e.g., effects and evidence, fairness and who pays, the federal fight, New Jersey). This adds two **secondary** metrics: *theme coverage* (the share of themes with at least one position represented, per round) and *within-theme position recall* at the final round. It shows whether a summary keeps whole themes while dropping their minority positions. Founder review also allows stance corrections (`[keep stance=…]`).
- **Codebook for annotation** (from the X0 lessons):
  - *about*: primarily about NYC congestion pricing; passing mentions and other cities don't count.
  - *stance*: the author's own stance; news shared without comment is "none".
  - *kind*: report / argument / experience / question / reaction.
  - *position*: a short neutral phrase naming the claim, concern or proposal.

## Runbook (on the founder's Mac)

```
python3 -m venv ~/noosphere-data/venv && ~/noosphere-data/venv/bin/pip install anthropic
# key goes into this process's environment only (not argv, not the shell profile)
x1() { ANTHROPIC_API_KEY="$(cat ~/vault/private/CLAUDE_API_KEY.txt)" ~/noosphere-data/venv/bin/python spikes/x1/erosion.py "$@"; }
x1 select && x1 annotate && x1 inventory
# founder edits ~/noosphere-data/x1/inventory_review.md  (about 15-20 min)
x1 apply
for s in 0 1 2; do x1 run --arm A --seed $s; x1 run --arm B --seed $s; done; x1 run --arm C
x1 judge && x1 spotcheck
# founder fills in ~/noosphere-data/x1/spotcheck.md  (about 10 min)
x1 report     # report.md is aggregate-only, safe to share with the cloud session
```

## Remaining open choices

1. Model for synthesis (Sonnet 5.5 is the cheaper default; Opus 5.5 is a stronger test).
2. Length budget (800 words, plus optionally a 400-word stress test).
3. Whether to add a fourth arm: structured output (a position list) instead of prose.
