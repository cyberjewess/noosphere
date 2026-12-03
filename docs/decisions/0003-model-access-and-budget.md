# ADR-0003: Model access via API key, with a capped budget

- Status: accepted
- Date: 2026-12-03
- Decided by: founder
- Resolves: OQ-6
- Reversibility: easy

## Context
Experiments from X1 onward need automated model calls. The Claude Pro subscription covers interactive use. The consumer terms bar automated access except via an API key or explicit permission ([feasibility §2](../research/feasibility.md#2-claude-access-subscription-vs-api)). X1 is estimated at $5–20.

## Decision
- **Pipelines and experiment scripts use a pay-as-you-go Anthropic API key.** The subscription is used only for interactive Claude Code work.
- **The key lives on the founder's Mac**, outside any repository. It is loaded per process, never exported in a shell profile (an exported key can make Claude Code bill the API instead of the subscription), and never pasted into chat.
- **Budget:** a **$25 cap for X1**, enforced in the script and also set as a spend limit in the Claude Console.
- **Models for X1:** Claude Sonnet 5.5 for synthesis, inventory and judging; Claude Haiku 5.5 for per-post annotation. Server-side refusal fallback is enabled on Sonnet calls.
- **Data:** sending *public, low-risk* corpus text (the congestion-pricing development corpus) to the API is acceptable. Target-domain data requires a separate decision (OQ-4, [ADR-0002](0002-hybrid-domain-strategy.md)).

## Rationale
Complies with the terms, gives reproducible model IDs in provenance, and the cost is small. Sonnet balances cost and quality for a pilot. Revisit if X1 results suggest model capability is the limiting factor (re-run with Opus 5.5).

## Consequences
- The X1 script records model, tokens and cost per call (`costs.jsonl`).
- Future budgets are set per experiment in its design doc.
