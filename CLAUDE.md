# CLAUDE.md — Agent orientation for Noosphere

**Noosphere** (working name) is an experimental research project. It asks whether distributed human expression can become **cumulative, inspectable, plural, provenance-preserving** collective understanding. It is a knowledge *engine*, not a social network, chatbot or search engine.

## Current phase: Stage 1 — Discovery & specification

- **Do not implement the application, scaffold code, install dependencies or pick a tech stack** until the [readiness gate](docs/planning/roadmap.md#implementation-readiness-gate) passes *and* the founder explicitly authorizes it. Throwaway research spikes (X0, X1) also need explicit authorization.
- You may create and revise Markdown docs.

## Start here

1. [docs/log.md](docs/log.md): latest session summary and next steps.
2. [docs/planning/open-questions.md](docs/planning/open-questions.md): prioritized question queue and decision register.
3. [docs/charter.md](docs/charter.md): problem, vision, principles, scope.
4. Then as needed: [research/](docs/research/) (handoff-review, landscape, feasibility, hypotheses), [architecture/conceptual-model.md](docs/architecture/conceptual-model.md), [product/mvp-spec.md](docs/product/mvp-spec.md), [evaluation/methodology.md](docs/evaluation/methodology.md), [planning/](docs/planning/) (roadmap, risks), [decisions/](docs/decisions/README.md), [glossary.md](docs/glossary.md).

## Working conventions

- **Challenge, don't just elaborate.** The founder wants assumptions tested, including their own and yours.
- **Label evidence:** **[V]** verified against a source this session (give the date), **[B]** background knowledge not re-checked, **[I]** interpretation. Never present [B] or [I] as [V]. Use primary sources where possible, and don't claim novelty without investigation.
- **Status line** at the top of each doc: Draft / Candidate / Decided, plus a date.
- **Consequential decisions belong to the founder.** For each one: explain why it matters → give the alternatives → state the consequences → give a provisional recommendation → ask. Then record it as an ADR ([decisions/README.md](docs/decisions/README.md)) and update open-questions. Don't ask a pile of questions at once; follow the queue.
- **Routine and reversible choices** (doc organization, research tactics) are yours. Just do them.
- **Keep uncertainty visible.** Don't delete open questions or negative findings to make docs look finished.
- **Don't create empty files or bureaucracy.** Add a doc only when it has content that a future session needs.
- **End of substantial session:** add a [log](docs/log.md) entry (learned / assumptions changed / remaining / next / process notes).

## Hard constraints (from the charter)

- Pipelines must never depend on consumer-subscription credentials. Use API keys for unattended inference.
- Privacy: local-only data, honor source deletions end-to-end (including derived knowledge), no per-person profiles, no sensitive-attribute inference, no corpus redistribution.
- **The repo is public (MIT, [ADR-0001](docs/decisions/0001-public-repo-mit-license.md)).** Never commit corpus data, derived outputs containing source text, or credentials. Don't quote identifiable non-consenting people in docs.
- Do not put model identifiers in commit messages or other pushed artifacts, except where the docs legitimately discuss model options and pricing.

## Environment notes

Cloud sessions are ephemeral, so commit and push work to the designated branch. The founder's `noosphere` cloud environment allows `api.bsky.app`, `public.api.bsky.app`, `bsky.social` and `docs.bsky.app`. Other hosts (bsky.network, atproto.com, docs.typesafe.ai) may be unreachable; GitHub-hosted sources often work as a substitute. Spike code goes in `spikes/` (stdlib, throwaway); **spike data never goes in the repo**.
