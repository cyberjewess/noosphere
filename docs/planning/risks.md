# Feasibility and Risk Assessment

> Status: **Draft v0.1**, 2026-12-03.
>
> **Gate** column:
> - **Resolve-first**: must be resolved before implementation starts.
> - **Investigate**: the MVP exists to investigate this.
> - **Monitor**: watch it and act if it materializes.
>
> L/I = likelihood / impact (H/M/L).

## Research uncertainty

| ID | Risk | L/I | Gate | Mitigation |
|---|---|---|---|---|
| R-R1 | Engine adds little over the long-context one-shot baseline at MVP scale | M/H | Investigate | Include B3; design an over-context regime; treat parity as a result |
| R-R2 | "Emergent" structure is mostly prompt artifact | M/M | Investigate | X7 perturbation test; explicit minimal ontology |
| R-R3 | Plurality erodes despite the design | M/H | Investigate | X1 pilot early; plurality metrics at every checkpoint |
| R-R4 | No defensible way to measure usefulness for a solo researcher | M/H | **Resolve-first** (protocol design) | Task questions + retrospective evaluation, written before the run |
| R-R5 | Chosen corpus has too little signal | M/H | **Resolve-first** (X0) | Signal-density study before building |

## Engineering complexity

| ID | Risk | L/I | Gate | Mitigation |
|---|---|---|---|---|
| R-E1 | Dependency graph and invalidation are more complex than expected | M/M | Investigate | Keep derived objects coarse; batch invalidation; accept bounded staleness |
| R-E2 | Topic merge/split lineage becomes a rabbit hole | H/M | Monitor | Start with append-only topics plus manual merge; automate later |
| R-E3 | Over-abstraction before workloads are known | M/M | Monitor | Typed-operations list is the only abstraction; ADR required to add more |
| R-E4 | Solo maintainer time-boxing; the project stalls | H/H | Monitor | Small stages with observable outcomes; X0/X1 deliver value early |

## Computational requirements and model dependency

| ID | Risk | L/I | Gate | Mitigation |
|---|---|---|---|---|
| R-C1 | API cost exceeds budget | L/M | Monitor | Hard cap; Batch API; Sonnet/Haiku where measured adequate |
| R-C2 | Model deprecation or behaviour changes mid-experiment | M/M | Monitor | Pin model IDs; cache outputs by input hash; finish experiments within one model generation |
| R-C3 | Jev (or another young vendor) changes, reprices or disappears | M/L | Monitor | Backend-agnostic typed operations; never a sole dependency |
| R-C4 | Hidden dependence on subscription-only access | L/H | **Resolve-first** | NFR-7: API keys only for pipelines (decide OQ-6) |

## Data access constraints

| ID | Risk | L/I | Gate | Mitigation |
|---|---|---|---|---|
| R-D1 | Jetstream endpoint or API changes | M/L | Monitor | Thin adapter; frozen corpus decouples experiments from live access |
| R-D2 | Bluesky policy tightens on research or AI use | M/M | Monitor | Local-only, no redistribution, honor intents and deletions |
| R-D3 | Short replay window loses data during outages | H/L | Monitor | Accept gaps in live mode; experiments run on frozen corpora |

## Privacy risks

| ID | Risk | L/I | Gate | Mitigation |
|---|---|---|---|---|
| R-P1 | Ingesting non-consenting people's posts into persistent synthesized knowledge | H/H | **Resolve-first** (OQ-4 policy) | Local-only; pseudonymize; deletion propagation; no profiles; publication rules |
| R-P2 | Derived knowledge enables surveillance (e.g., who said what about whom) | M/H | **Resolve-first** | Topic-centric design; forbid sensitive-attribute inference; no per-person queries in UI |
| R-P3 | Deletion leaks via history, caches or exports | M/H | Investigate | Content-addressed redaction; X6 test |
| R-P4 | Sensitive content (self-harm, harassment, doxxing) in the corpus | H/M | **Resolve-first** | Exclusion filters; never surface as synthesis evidence without review |
| R-P5 | Targeted-community domain (e.g., activist movements): derived knowledge useful to doxxers, blacklisters, employers or state actors | H/H if such a domain is chosen | **Resolve-first** (OQ-1/OQ-4) | Sensitive-domain protocol; hybrid development (OQ-1 option C); no operational extraction |
| R-P6 | Corpus leaks via cloud agent sessions, the public repo, or hosted-model providers | M/H | **Resolve-first** | Corpus only on the founder's machine; git-ignored data paths; minimal text to hosted models; local models where adequate |
| R-P7 | The public engine code is reused by adversaries against the same communities | M/M | Monitor | Marginal uplift is low (mature commercial tools exist). Keep harmful capabilities (person-level profiling) out of the codebase entirely |

## Epistemic risks

| ID | Risk | L/I | Gate | Mitigation |
|---|---|---|---|---|
| R-K1 | Synthesis reads as authoritative and launders rumour into "knowledge" | H/H | Investigate | Attribution-first claims; epistemic labels; support axis; no publication |
| R-K2 | Coordinated campaigns or bots appear as independent corroboration | M/H | Investigate | Dependency detection; support levels distinguish possible dependence |
| R-K3 | Researcher's own frame biases evaluation | H/M | Investigate | Blind comparisons; pre-registered questions; optional second reviewer |
| R-K4 | Prompt injection via post text alters synthesis | M/M | Investigate | Treat source text as data; schema-constrained outputs; adversarial test items |
| R-K5 | Concentration of epistemic power (long-term) | – | Later | Governance research in later stages; open methods |

## Operational limitations

| ID | Risk | L/I | Gate | Mitigation |
|---|---|---|---|---|
| R-O1 | Researcher review capacity is the bottleneck | H/H | Investigate | Small sampled protocols; calibrated automation; review-speed-first UI |
| R-O2 | Ephemeral cloud sessions lose context or state | M/M | Monitor | Knowledge base in the repo; commit often; session log |

## Cost and time

Compute: likely **$50–250/month** during active experiments ([feasibility §4](../research/feasibility.md#4-rough-cost-envelope)). Time: the critical path is the founder's evaluation hours. We give no calendar estimates because research uncertainty dominates.
