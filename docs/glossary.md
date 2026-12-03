# Glossary

> Provisional working vocabulary. Terms marked *(candidate)* are part of the proposed data model in [conceptual-model](architecture/conceptual-model.md) and may change. Prefer these words in docs to keep the corpus consistent.

| Term | Meaning |
|---|---|
| **Engine** | One running instance of Noosphere with its own corpus, policies and derived knowledge. |
| **Observation** *(candidate)* | A single unit of source expression (e.g., a post), stored immutably with metadata. The atom of evidence. |
| **Tombstone** | What remains of an observation after withdrawal: its ID and dependency edges, without its content. |
| **Annotation** *(candidate)* | Any derived statement about objects: embedding, label, extracted claim, stance. |
| **Claim** *(candidate)* | An atomic proposition *attributed* to an observation ("O asserts P"). |
| **Relation** *(candidate)* | A typed edge such as supports, contradicts, elaborates, duplicates, about. |
| **Topic** *(candidate)* | An emergent, versioned grouping of observations about a shared concern. |
| **Synthesis** *(candidate)* | A versioned, regenerable view over a topic's evidence: accounts, open questions, minority observations, uncertainty, all with citations. |
| **Account** | One interpretation or explanation of a topic, with its supporting and contradicting evidence. Several accounts can coexist. |
| **Judgment** *(candidate)* | An evaluative act (accept, flag, correct, contest, merge, split) by a human or a model. The actor type is always recorded. |
| **Revision** *(candidate)* | A record of one change to a derived object: parents, inputs, activity, trigger, cost, diff. |
| **Policy** *(candidate)* | Versioned configuration: ingestion, models, prompts, triggers, retention. |
| **Provenance** | The traceable history of where an object came from and how it was produced. |
| **Justification** | A dependency edge from a derived object to what it was derived from. Used for invalidation (as in truth maintenance systems). |
| **Invalidation** | Marking derived objects stale because something they depended on was withdrawn or corrected. |
| **Plurality** | Keeping multiple positions, interpretations and uncertainty, especially minority ones, without collapsing them into consensus. |
| **Erosion** | Loss of positions, qualifications or minority views through repeated summarization. |
| **System 0 / 1 / 2** | Informal cost tiers: conventional computation / fast typed semantic judgments / deliberative model reasoning. Not standard terminology. |
| **Typed semantic operation** | A System 1 call with a typed output (bool / choice / ordinal score + probability), e.g., `relation(a,b)`. |
| **Trigger / pressure** | Accumulated change signal on a topic that, past a policy threshold, schedules synthesis. |
| **Drift audit** | Comparing an incrementally maintained synthesis with a from-scratch regeneration. |
| **Replay** | Feeding a frozen corpus to the engine in event-time order to simulate a stream reproducibly. |
| **Checkpoint** | A point in a replay where engine and baselines are snapshotted and evaluated. |
| **Baseline** | A simpler comparison system run on the same data (see [methodology](evaluation/methodology.md#baselines)). |
| **Jetstream** | Bluesky's JSON event stream derived from the AT Protocol firehose. |
| **Dandelion** | The broader parent concept concerned with collective agency; not an MVP dependency. |
| **Problem thread** | A Dandelion concept: an evolving object linking a problem to observations, explanations and action. A possible *emergent* structure, never an imposed input. |
