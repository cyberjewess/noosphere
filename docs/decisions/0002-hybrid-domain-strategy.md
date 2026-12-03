# ADR-0002: Hybrid domain strategy (develop on low-risk data, evaluate on the target domain later)

- Status: accepted
- Date: 2026-12-03
- Decided by: founder
- Resolves: OQ-1 (strategy only; the specific development corpus remains open)
- Reversibility: easy

## Context
The founder's target domain is **international antizionist Jewish organizing**, their own vantage point. It is the best evaluation fit (insider judgment) and the highest-risk domain (doxxing, blacklisting, state and employer retaliation). Early engine versions will have bugs, including in privacy-critical paths such as deletion propagation. See the OQ-1 analysis in [open-questions](../planning/open-questions.md).

## Options considered
- **A.** Use the target domain from the start under a strict protocol.
- **B.** Use only a low-risk domain and defer the target domain to a later, community-governed deployment.
- **C. Hybrid:** develop and debug on a low-risk public corpus, then evaluate on the target domain under the sensitive-domain protocol once the privacy machinery is proven.

## Decision
**C, hybrid.**

## Rationale
Sensitive data should not pass through unproven privacy machinery. The hybrid keeps the founder's evaluation advantage for the experiment that matters. Revisit if the low-risk corpus proves too different from the target domain for lessons to transfer.

## Consequences
- A low-risk development corpus must be chosen (candidates are in OQ-1).
- Gate before any target-domain data is ingested: the sensitive-domain protocol (OQ-4) is decided, **and** the injected-deletion test (X6) passes on the development corpus.
- The engine must stay **domain-agnostic** in code. Nothing about the target domain goes in the public repo beyond what these docs already say.
- Community acceptability of AI processing becomes an explicit question (OQ-12).
