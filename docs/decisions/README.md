# Decision Records

Architecture Decision Records (ADRs) for **consequential** decisions that have actually been made. Questions still open live in [open-questions](../planning/open-questions.md). Routine, easily reversed choices need no ADR.

## Conventions

- File name: `NNNN-short-title.md` (e.g., `0001-mvp-target-corpus.md`). Numbers are never reused.
- An ADR is never edited after it is accepted, except to change its status. To change a decision, write a new ADR that **supersedes** the old one, and link the two in both directions.
- Record **who decided**. Most decisions are the founder's. An agent may *propose* (`Status: proposed`), but only the founder accepts.
- Keep it short. One page is plenty.

## Template

```markdown
# ADR-NNNN: <title>

- Status: proposed | accepted | superseded by ADR-XXXX | deprecated
- Date: YYYY-MM-DD
- Decided by: <name/role>
- Resolves: OQ-n
- Reversibility: easy | moderate | hard

## Context
What forces are at play; link the evidence.

## Options considered
Short list with consequences.

## Decision
What we chose.

## Rationale
Why, including what evidence would make us revisit it.

## Consequences
What changes; follow-up work; new open questions.
```

## Index

| ADR | Title | Status | Date |
|---|---|---|---|
| [0001](0001-public-repo-mit-license.md) | Public repository, MIT license | accepted | 2026-12-03 |
| [0002](0002-hybrid-domain-strategy.md) | Hybrid domain strategy | accepted | 2026-12-03 |
| [0003](0003-model-access-and-budget.md) | Model access via API key, capped budget | accepted | 2026-12-03 |
