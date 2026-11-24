# How the design was reasoned out

STREAM came out of one long design conversation (2026-11-22 to 2026-11-24) that began as an inquiry into Workwarrior's Stream log and the ZAKO work. These documents follow that reasoning step by step, in the order it happened.

Each document records:
- **the question,** as the owner put it;
- **the reasoning,** as it was given;
- **what was decided or found;**
- **what later steps changed.**

Later steps sometimes supersede earlier ones. Where that happened, the earlier document says so instead of being rewritten, so the path stays visible.

| # | Step | Outcome |
| --- | --- | --- |
| [01](01-origin.md) | The starting inquiry | What Workwarrior's Stream, ZAKO, BitPads and BitLedger each contribute, and the gaps between them |
| [02](02-journal-draft-and-trial.md) | A first journal draft and a trial | The log as a system of record, tested; two bugs found in the existing code; rejections must be journaled |
| [03](03-the-act-and-the-byte-budget.md) | The smallest act, and where the bytes go | The op letter is 1.5% of a line; context said once is the saving; an act is an interval with a resource vector; depth and remainders |
| [04](04-verbs-as-the-type.md) | ZAKO's verbs as the record's type | The meaning stack; a type is verb + phase in one byte |
| [05](05-lineage-concepts-bundy-to-pacioli.md) | Do the named concepts change how records are made? | One obligation each from Hollerith, Bundy, Frick, Pacioli and Dey |
| [06](06-lineage-concepts-burroughs-to-lovelace.md) | The remaining names, and the cost of balances | Base versions, class of resource, Lovelace's rules; movements never balances; Close by hash |
| [07](07-traceability.md) | Tracing every change to its source | Lineage of terms and of how records are coded, checked by machine |
| [08](08-single-letters-and-profiles.md) | What the single letters are for now | New candidate families; letters become profiles |
| [09](09-ascii-and-control-characters.md) | ASCII, control characters and split bytes | 95 printable characters for content, 33 controls for the wire; three conflicting C0 definitions found |
| [10](10-verbs-and-phases.md) | The 6-bit and 2-bit split | A reference for the type byte |
| [11](11-formulas.md) | The system as a formula | From a set of rules to one master formula; why it stays fast |
| [12](12-the-books.md) | The Books in detail | Implied postings, units versus prices, capacity, allotment |
| [13](13-relativity-of-data.md) | A general theory of data relativity? | Postulates, the analogy, and what would prove it wrong |
| [14](14-everything-is-an-entry.md) | Only a log, views and caches | The kernel, packs, recording views; nothing changeable outside the log is authoritative |
| [15](15-language-choice.md) | Which language to build it in | Rust, with WebAssembly for views, after comparing seven alternatives |
| [16](16-first-implementation.md) | The first Rust build | What was built, what building it found, decisions made in code |
| [17](17-interface-design.md) | Interface design from the primitives | Phase decides the control; the 8×8 palette; one grammar for people and agents |

**Related records in this repository:**
- [`../HANDOVER.md`](../HANDOVER.md): the state at the end of the conversation.
- [`../LINEAGE.md`](../LINEAGE.md): every change traced to the line it changes.
- [`../../overview/`](../../overview/): the documents the conversation produced.

**Where the earlier material lives.** The first drafts, the Python trial and the lineage tooling are on branch `claude/logging-standard-inquiry-ogvzkw` of `babbworks/ww-standard`, in `proposals/stream-journal/`. Proposal issue: https://github.com/babbworks/ww-standard/issues/1.
