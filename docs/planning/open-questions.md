# Open Questions & Decision Register

> The working queue of consequential questions, **in priority order**. We work through it a few items at a time.
>
> - When a question is **decided**, record the decision as an ADR in [decisions/](../decisions/README.md) and link it here.
> - When a question is **deferred**, say why and until when.
> - Routine, reversible choices (doc layout, research tactics) don't belong here.
>
> Status values: `open` · `discussing` · `decided (ADR-n)` · `deferred`.

## Priority queue

### OQ-1 — What phenomenon, corpus and question does the MVP target? `discussing` ★ highest priority

**Founder's candidate (2026-12-03):** *"What is happening in the grassroots organizing space in NYC?"*

Assessment so far [I]:
- **Strengths:** the founder has domain knowledge and can judge quality, which is the scarcest input. It is local, plural (many issues, groups and tactics), and close to the Dandelion motivation.
- **Breadth is fine as a domain but too broad as a question.** Emergence within a broad domain is what H1 tests. Evaluation, though, needs specific task questions and at least one thread with known developments for retrospective scoring.
- **Signal risk (H0):** a lot of NYC organizing probably happens on Instagram, Signal/WhatsApp, X and in person. The Bluesky slice may be thin or skewed toward journalists and politically engaged commentators. X0 must check this.
- **Safety risk (highest):** an aggregated, persistent, inspectable map of who is organizing what, where, is a surveillance asset. It could serve police, immigration enforcement, counter-movements or doxxers. The populations involved (immigrant rapid-response networks, protest organizers, tenants in disputes with landlords) face real retaliation risk. The topic-centric design, pseudonymization and local-only rules help but may not be enough.
- **Candidate narrowing:**
  - *Source:* public organizational accounts, local media and public officials (institutional speech), rather than individuals.
  - *Content:* discourse about issues and positions, not operational details (no extraction of people, times or places of actions).
  - *Shape:* a two-tier question. A broad landscape question ("what issues are NYC grassroots groups mobilizing around, and how do they shift?") for emergence, plus one issue deep dive with dated milestones (e.g., housing and the annual Rent Guidelines Board cycle [B]) for plurality and temporal evaluation.
- **Open sub-questions for the founder:** your vantage point (which parts of the space you can judge); where NYC organizing discourse actually lives online; your comfort with the narrowing above.

**Founder's refinement (2026-12-03):** narrow to **international antizionist Jewish organizing**, the founder's own vantage point. There is "a decent amount" on Bluesky (also X and Instagram). The founder wants to sense from **individual posts** (anonymized), plus news and organizations. Code would be domain-agnostic and public. Test runs would be private. Knowledge would be public eventually, "but it has to be developed first." The founder notes that groups in this space "wouldn't appreciate an AI synthesis of their goings on."

Assessment [I]:
- **Strongest evaluation fit so far:** an insider can judge accuracy, plurality and usefulness. The space has real internal plurality (strategy, tactics, tradition, coalition questions) and dated events for retrospective evaluation.
- **Highest-risk domain we could have picked.** Activists in this space face organized doxxing and blacklisting, employer and university retaliation, government scrutiny (including immigration consequences for non-citizens in the US), and harassment from several directions. A persistent, clustered, searchable synthesis of the movement's discourse is exactly what those adversaries want. This threat model is concrete, not hypothetical.
- **"It's public data" is legally true and ethically insufficient.** As far as we know, Bluesky has no private or protected accounts. All posts are public, and the logged-out visibility setting only affects web display [B, verify]. That cuts both ways: people *cannot* opt out, so the collector carries more of the ethical burden. Under contextual integrity, aggregation changes what information means and what it can do, even when each piece is public.
- **Pseudonymizing authors is mostly cosmetic** against a motivated adversary, because any quoted text can be searched back to its post. Real protection comes from **not producing or sharing person-level or operational aggregates**, and from controlling where the derived knowledge goes.
- **"Engine public" and "knowledge about this movement public" are separate decisions.** Under P7, knowledge about a community should be governed by that community. The right end state may be *movement-held* knowledge with selective publication, not public knowledge.
- **A constructive reframing:** treat this as a prototype of *movement-internal* sensemaking, built from the inside. Run it privately. If it works, offer it to organizations to run on their own terms. That is the local-autonomy vision in miniature.
- **Third-party disclosure:** every hosted model (Claude API, Jev) that processes the corpus is a disclosure to a third party. Local models reduce this. Corpus data must never enter cloud agent sessions or this public repository.

**Options:**
- **(A) Use this domain from the start** under a strict sensitive-domain protocol (see OQ-4).
- **(B) Develop on a low-sensitivity domain.** Keep this domain as the motivating target for a later, community-governed deployment.
- **(C) Hybrid:** build and debug the engine on a low-sensitivity public corpus until the privacy machinery (deletion propagation, X6) is proven, then run the evaluation on this domain under the strict protocol.

**Provisional recommendation: C.** Early systems leak and have bugs, so sensitive data should not pass through unproven privacy machinery. C keeps the founder's evaluation advantage for the experiment that matters.

**Decided: C (hybrid), [ADR-0002](../decisions/0002-hybrid-domain-strategy.md).** Still open: **which low-risk development corpus.**

**Criteria for the development corpus:** public, with clear norms; low harm to individuals; no vulnerable or targeted populations; genuine plurality and disagreement; develops over time with known milestones (for retrospective evaluation); enough volume; structurally similar to movement discourse (organizations plus individuals, strategy disputes, coalitions and splits), so lessons transfer; the founder can roughly judge it.

**Brainstormed candidates [I]:**

| Candidate | Why it fits | Concerns |
|---|---|---|
| **Polis open data** (published, consented deliberation datasets with votes [B, verify availability and license]) | Consented for research. **Vote-derived opinion groups give ground truth for plurality**: can text-only synthesis recover the groups the votes reveal? Timestamps allow replay | Not social-media text; solicited input; smaller volume |
| **Open-source governance fights on Bluesky** (license changes, forks, foundation disputes) | Large tech presence on Bluesky; organizations plus individuals; splits and coalitions mirror movement dynamics; known timelines; low harm | Founder may not be able to judge it; jargon-heavy |
| **Urbanism and transit policy** (e.g., congestion pricing, bike lanes, zoning) | Active Bluesky community; clear stakeholder plurality; dated milestones; NYC-local option | Some heated local politics, but low risk to individuals |
| **AT Protocol / Bluesky governance debates** (moderation, data reuse, verification) | Very on-topic; high volume on Bluesky; dogfooding | The people most likely to object to being analyzed; reputational risk for the project |
| **Public comment dockets** (regulations.gov, city public comments) | Submitted *for public consideration*, the clearest consent norms; plural | Not conversational; form-letter campaigns (useful for testing duplicate detection) |
| **Benchmark corpora** (e.g., StreamBench) | Ground-truth event labels; reproducible | Not plural opinion; news, not discourse |
| **Entertainment or sports** (a TV season, a trade deadline) | High volume, known outcomes, zero stakes | Little sensemaking substance; debugging only |
| **Founder's own notes** | Fully consented | Tiny; single perspective |

**Leading idea [I]:** pair **Polis open data** (plurality ground truth) with **one Bluesky public-policy or open-source slice** (realistic streaming social text). The founder chooses the slice by interest and ability to judge.

**Founder's leaning (2026-12-03): transit/urbanism.** Open source is a possible second option; the founder is a software engineer but not an open-source insider. Candidate focus: **NYC congestion pricing**, a long-running, contested policy with dated milestones (launched January 2025 after years of debate; federal efforts to block it and litigation followed [B, verify the timeline]).

Notes [I]:
- **Bluesky skews pro-transit** (the founder's observation). That makes the slice a test of **minority preservation**: opposing views (drivers from the outer boroughs, small businesses, New Jersey commuters) will be rare. Does the engine keep them? It also means outputs describe *Bluesky discourse*, not public opinion, and the engine should state its coverage. Noosphere cannot represent views absent from its evidence. Broadening coverage means broadening sources (local news, public comment, community board minutes), not cleverer synthesis.
- **Feasibility check for X0:** Jetstream replays only about 36 hours, so a *historical* corpus needs Bluesky's search API or an existing dataset. Verify current search access and rate limits. The fallback is to start a *prospective* capture now and wait.

### OQ-12 — Community acceptability of AI processing `open`
The founder's own community "would really hate" having docs, notes and chats processed by AI. This is a **design requirement, not an obstacle to route around** [I]. The objections are partly reasonable:
- consent and control over one's words;
- movements' history of being surveilled;
- third-party disclosure to model providers;
- AI companies' government and military ties, which are especially salient for antizionist organizers;
- environmental and labour concerns.
- **Implications:** consent-first and opt-in per source; local models wherever possible; the community sees and controls outputs; demonstrate value on non-sensitive material first.
- **Cheap next step:** an informal conversation with 2–3 trusted organizers about what, if anything, would make this acceptable to them. This is participatory design before building, and it is also research data for P10.
- **Why it matters:** every other choice depends on it, including sampling, evaluation tasks, ethics, H0, baselines and the reviewer. See [handoff-review §1](../research/handoff-review.md#1-the-mvp-has-no-sensemaking-question-and-no-one-for-whom-it-is-useful).
- **Options:**
  - (a) A **Bluesky topical slice** about a developing phenomenon, defined by keywords, feeds or lists.
  - (b) A **Bluesky community slice**: a defined set of accounts or community feeds, optionally opt-in.
  - (c) A **frozen historical corpus with known outcomes** (retrospective).
  - (d) **Voluntary contributions** from the founder's own network or organization.
  - (e) A **mixed-source corpus** about one phenomenon (Bluesky + local news + public records).
- **Provisional recommendation:** a *frozen, replayable* Bluesky slice (a or b) about a phenomenon in a domain the founder knows well. Choose one where part of the outcome is already known, so retrospective evaluation is possible. Live ingestion is a secondary mode.
- **Needs from founder:** candidate domains or phenomena; your judgment on what you can evaluate credibly.

### OQ-2 — What is the ground layer and minimal ontology? `open`
- **Why it matters:** this determines provenance, plurality, invalidation and cost.
- **Options:** event log + materialized views (recommended); graph DB; documents in Git; claim network. Sub-question: are competing *accounts* separate versioned objects or sections of a synthesis?
- **Provisional recommendation:** observations as atoms, claims as optional annotations, syntheses as regenerable views ([conceptual-model](../architecture/conceptual-model.md)). Validate the anti-erosion premise with X1 before committing.

### OQ-3 — Live stream, frozen corpus, or both? `open`
- **Provisional recommendation:** frozen corpus + replay is **required** for evaluation (reproducibility and baselines). Live mode is optional.

### OQ-4 — Privacy, ethics and publication policy `open`
- **Includes:** consent posture for public posts; honoring user-intents and logged-out preferences; retention period; pseudonymization; what may ever be published (aggregates, paraphrase, quotes?); whether to seek informal ethics review (e.g., an academic collaborator's IRB).
- **Provisional recommendation:** MVP is local-only, with no redistribution, no publication of derived knowledge, and full deletion propagation. Decide the publication policy before any result leaves the machine.
- **If OQ-1 lands on a sensitive domain, draft a sensitive-domain protocol (to be decided):**
  - Run on the founder's own machine only. Never in cloud agent sessions; never in the repository.
  - Encrypt at rest.
  - Pseudonymize author identifiers at ingest with a secret salt. Strip handles and mentions from anything shown or exported.
  - No extraction of persons, places or times of actions, and no per-person views or queries.
  - Prefer local models. Send hosted models only the minimum text.
  - Outputs seen only by the founder (and, optionally, consenting trusted co-organizers as advisors).
  - Publish nothing from this domain without a separate decision, ideally one made *with* people from the community.
- **Engine vs. knowledge publicity:** the code is public (ADR-0001). Whether *knowledge* about any community is ever public is a separate decision, and P7 suggests the community governs it.

### OQ-5 — System 1 backend strategy `open`
- **Provisional recommendation:** adopt typed operations (Noul/Choice/Score-shaped) as the interface; choose backends per operation through X2 (local NLI/cross-encoder vs Haiku 5.5 vs Jev). Don't depend on any single vendor.

### OQ-6 — Model access, budget and credentials `decided (ADR-0003)`
- X1 needs API calls. Its estimated cost is $5–20, with a proposed $25 cap ([x1-erosion-pilot](../research/x1-erosion-pilot.md)).
- **Provisional recommendation:** API key with a hard monthly cap (proposed starting envelope: about $100/month during active experiments) for all pipeline calls; Batch API for synthesis; the Claude subscription only for interactive work. Record model IDs.
- **Needs from founder:** acceptable monthly budget; willingness to set up an API account.

### OQ-7 — Versioning mechanics `open`
- Snapshots vs. patches; redaction method; proposed-revision workflow. **Can be deferred** until OQ-2 is decided. Snapshot + revision record is the default.

### OQ-8 — Evaluation thresholds and the founder's time budget `open`
- Pre-registered success thresholds per hypothesis; hours available per checkpoint; whether a second reviewer is available.

### OQ-9 — Implementation stack `deferred`
- Deferred until the readiness gate. Language, storage engine and UI form will be chosen as *reversible* ADRs.

### OQ-10 — Does Noosphere ever publish into AT Protocol (custom lexicons)? `deferred`
- Deferred to Stage 5+. Not relevant before federation experiments.

### OQ-11 — Institutional form, naming `deferred`
- Not a current priority (per handoff). The license and visibility part is decided: [ADR-0001](../decisions/0001-public-repo-mit-license.md).

### OQ-13 — Who is this for? Candidate direction: organizational memory `open`
Raised by the founder (2026-12-03), after asking "are we adding anything to the world?":
> "externalizing knowledge, allowing it to be living outside of just people's minds … maybe i just want my org's Google Drive to get a good AI audit."

Notes [I]:
- This names a **real user with a real problem**: an organization whose knowledge is externalized but scattered, so nobody sees the whole. The Bluesky slice has no such user.
- It is the charter's "local engine run by an organization on its own data", with a consent path (members' own documents, an org decision) and insider evaluation.
- **Is AI over a Drive a new risk category?** Not really a new *storage* exposure if the processor is the same provider under the same terms [B, verify account type and terms]. It does create real new risks:
  1. **A new artifact.** A synthesis is more legible, portable and subpoena-able than scattered files.
  2. **Access flattening.** An audit can surface restricted documents to people who couldn't open them.
  3. **Authoritative errors and erased dissent** (the X1 question).
  4. **Legitimacy.** People wrote those docs for a context.
  5. **Vendor politics** (e.g., Google's government contracts) may be part of members' resistance.
- **Designs that answer these:** a *map, not a dossier* (what exists, what's stale, where decisions live, recurring questions, open disagreements, each linked to source docs); respect per-file permissions; opt-in folders; human review before any synthesis is shared; no person-level views.
- **Cheap baseline first:** try an existing tool (e.g., NotebookLM or Gemini in Drive) on a non-sensitive subset, and note what's missing. If nothing important is missing, Noosphere's added value is in doubt.
- **What the founder would want the map to tell them (2026-12-03):** decisions already made **and their reasoning**; who was involved; the projects and workstreams, with **status and gaps**; **recurring friction**.
  - Mapped to candidate objects [I]:
    - **Decision** (what, when, rationale, alternatives, deciding body, sources, superseded-by);
    - **Workstream** (purpose, group, last activity, open questions, stalled/unowned flags);
    - **Recurring issue** (the same question, complaint or disagreement reappearing over time, linked to each occurrence).
  - Sensitivity tiers: workstreams and status are low; decisions and reasoning are medium; **who was involved is high** (prefer roles and committees over names); **friction is highest** (frame it as process friction, not interpersonal conflict, and require human review).
  - What existing tools probably miss [I, to test]: NotebookLM-style Q&A answers questions on demand with citations. It does not *maintain* a living decision register, detect supersession, track status over time, or notice recurrence. Those are exactly H2 (accumulation), H4 (provenance), H8 (plurality) and P6 (versioning).
  - Note: this repository's own `decisions/` and `open-questions.md` are a hand-made version of the decision register and recurring-question tracking the founder wants for the org.
- **The org is "extremely resistant to AI tools"; the founder floated self-hosting (e.g., a Mac mini) (2026-12-03).** Assessment [I]:
  - Self-hosting is a **principled answer**, not a joke. Nothing leaves the org; no AI vendor sees the data; and the org owns and governs the box, which is P7 in practice.
  - **The workload suits local inference:** a few hundred to a few thousand documents, overnight batch jobs, latency irrelevant. Embeddings and System 1 are easy locally. The open question is whether open-weight models are good enough for System 2 synthesis (long context, nuance, plurality) [B: plausible for mid-size models on Apple Silicon with ample unified memory; unverified for this task].
  - **What it does *not* solve:**
    - value objections to AI itself;
    - confident errors becoming "the record";
    - the aggregate artifact, which becomes a *physical* risk (seizure or theft), so it needs full-disk encryption and physical care;
    - maintenance burden, with the founder becoming the single point of failure.
  - Fully open models (open data and weights, e.g., OLMo [B]) may matter to a values-driven org beyond where the weights run.
  - **New hypothesis candidate (H10, local sufficiency):** *open-weight models on consumer hardware produce org-memory outputs (decision log, workstreams, recurring issues) close enough to frontier-model quality to be useful.* Testable cheaply by adding a local-model arm to X1 or to the org-map prototype, on the founder's own laptop before buying hardware.
  - **Don't buy hardware yet.** First ask organizers whether "local, org-owned, opt-in folders, human-reviewed outputs" changes their answer. Their objection may not be about where inference runs.
- **The "Drew pattern" (founder, 2026-12-03): the clearest user story so far.** Something comes up in the group chat, and one long-tenured member says "on the 5/12/26 meeting we actually said xyz." [I]:
  - **The need already exists and is met by a person.** The org relies on someone's memory to retrieve past decisions at the moment they're disputed.
  - **That is fragile and unequal:** a single point of failure, a burnout risk, recall that may be selective, and informal *epistemic power* concentrated in whoever remembers. Newer members can't check it. This is the charter's concentrated-power concern, at the scale of one group.
  - **The design implication is "receipts, not summaries."** The most acceptable first version for an AI-skeptical org may be mostly System 0: find what was actually said and when, show the source note, and keep a decision log that **humans confirm** (the tool only suggests "this looks like a decision"). Generative synthesis comes later, if at all.
  - **Possible honest finding:** part of the need might be met by a *practice* (a decisions section in every meeting note, plus a shared decision log) with little or no AI. That's worth knowing.
  - **Refinement (founder):** Drew *does* cite the meeting-notes document. The bottleneck isn't memory or verifiability. **Nobody else knows the information exists or where it is.** Drew holds the *index* in his head. [I] So the problem is **discoverability and salience at the moment of need**, not storage or recall:
    - Search ("pull") requires knowing there is something to look for. Drew's value is knowing that there is.
    - The minimal artifact is an **org index**: a plain document in the Drive listing decisions and recurring topics, each linked to the meeting note and section where it happened. The tool regenerates it as new notes arrive, and a human checks it. People read an ordinary doc and never interact with AI directly.
    - A stronger version proactively surfaces "this came up before: 5/12 notes, item 3" when a topic recurs. But a bot in the group chat would likely be rejected by an AI-skeptical group. Keep that for later, and only if the group wants it.
  - **Pace (founder):** "for the speed of my org, we don't need to be AI-accelerated." Design constraint [I]: the tool follows the org's rhythm (e.g., the index updates after each meeting) and never pushes pace. Speed is not the value proposition; continuity and shared access are.
  - **Next step: talk to Drew first.** How do they remember? How often does this come up? When is it hard? What would help, and what would they hate? Does a tool threaten or relieve their role?
- **A three-layer reframing (founder, 2026-12-03, late; to revisit with a clear head):**
  1. **Inside the org:** sharpen and build the org's practices, borrowing from software work (decision records, meeting notes with Decisions/Actions sections, proposals with comment periods, *blameless* retros for recurring friction, an org README for newcomers). The tool's job is to keep these findable.
  2. **Between peers:** "what kind of information/learnings do we share with our peers?" Orgs *choose* to publish selected learnings (like public postmortems). That is P7's publication policy and H5/H6 federation, grounded in practice.
  3. **Across the movement:** synthesis over learnings that orgs **deliberately published**. This resolves the Bluesky consent problem, because the material was written to be shared.
- **"People don't read documentation (they do, but they don't), but robots do."** Candidate principle [I]: **humans write, machines read and point back.** AI's role is reading everything and surfacing the right *human-written* passage, with a link, when it's needed. It doesn't write the org's memory. This keeps authorship human (answering "use your brain"), keeps provenance trivial, and fits "receipts, not summaries." The CLAUDE.md and docs in this repo already work this way for agents. Caveat: the goal is to get human words in front of humans, not to replace human reading.
- Relationship to ADR-0002 (hybrid): the org's Drive would be the *target* domain, so it needs the sensitive-domain protocol and the org's consent. Bluesky/X1 remain the low-risk development track.

## Recently decided

- **2026-12-03, [ADR-0003](../decisions/0003-model-access-and-budget.md):** pipelines use a pay-as-you-go API key kept on the founder's Mac; $25 cap for X1; Sonnet 5.5 + Haiku 5.5.
- **2026-12-03, [ADR-0001](../decisions/0001-public-repo-mit-license.md):** the repository is public and MIT-licensed. Consequence: no corpus data, derived outputs or keys in Git, ever.
