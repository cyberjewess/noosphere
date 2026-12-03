# ADR-0001: Public repository, MIT license

- Status: accepted
- Date: 2026-12-03
- Decided by: founder
- Resolves: OQ-11 (license and visibility; naming and institutional form remain deferred)
- Reversibility: moderate. Code released under MIT stays MIT, but future releases can change license.

## Context
The repository is public. A license was needed before any code exists. The project aims to be public-benefit infrastructure that others can build on.

## Options considered
- **MIT:** maximally permissive and simple; allows proprietary reuse.
- **Apache-2.0:** permissive with an explicit patent grant.
- **AGPL/GPL:** copyleft; keeps derivatives open, which matters for a network service, but deters some adopters.
- **Separate docs license (CC BY 4.0):** sometimes used for prose.

## Decision
MIT for the repository (code and docs). The `LICENSE` file names "Noosphere contributors" as copyright holder.

## Rationale
Simplicity and adoption: Noosphere is meant as infrastructure for others, and the network gains from scale and interconnection.

We considered AGPL, which would keep hosted forks' modifications open. The founder judged adoption more valuable. A related idea [I]: **inspectability can be enforced at the protocol layer rather than through the license.** Engines can be designed to accept or weight exchanged findings only when they carry inspectable provenance and synthesis-policy metadata. A closed fork could still run, but its opaque outputs would carry less weight in the network. This is a Stage 5 research question, not a commitment.

**Revisit before the first code release or the first external contribution**, whichever comes first. Until then the founder is sole copyright holder and can relicense freely. Specific triggers: (a) contributors with patent-sensitive employers join (consider Apache-2.0); (b) proprietary capture of hosted engines becomes a concrete concern (consider copyleft for server components).

## Consequences
- **Everything committed is public and permanently in Git history.** This makes the privacy constraints concrete:
  - corpus data, derived knowledge, experiment outputs containing source text, and API keys must **never** be committed;
  - experiment data lives outside the repo or in git-ignored paths (to be set up with the first spike);
  - research notes must not quote identifiable non-consenting individuals.
- Docs may be read by the people and projects they describe. Keep assessments fair and sourced. This already matches the evidence-labeling convention.
- The copyright line can be changed to the founder's name if preferred.
