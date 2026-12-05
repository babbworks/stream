# Brief 001 — Reference: agent memory as an event log (Arjun, 2026-12-03)

**Status: reference only. This note changes nothing about how the operation
executes.** It does not add issues, change the mission, amend the method,
or decide anything. The mission (`brief-001-mission.md`), the issue
inventory (`brief-001-issues.md`, `traces/brief-issues.csv`), the method
(`brief-001-method.md`) and the standing decisions
(`brief-001-decisions.md`) stand exactly as briefed. Both agents may read
this note and cite it where it bears on an issue; neither is required to
act on it.

## Provenance

Source: a post by Arjun (arjunmrm) on X, status
2128150195246661867, shared by the owner 2026-12-03. Muse's browser could
not fetch it (X returned HTTP 403 with no challenge on both cloud
environments); the text was read from the owner's pasted excerpt. The
excerpt covers the introduction, the information-theoretic framing, the
encoding/consolidation survey (Mem0, Supermemory, Mastra, Claude, Codex,
Letta) and the Codex `/memories` design — and ends mid-diagram, before the
benchmark results. This reading therefore covers the argument and the
survey, not the evidence for the benchmark claims.

## What the article says

- **The Memento frame.** Models have anterograde amnesia; memory systems
  maintain context across sessions by encoding and retrieving past
  experience. Memory is information from the past that reduces uncertainty
  about the future.
- **The Bitter Lesson (Sutton).** General methods (search and learning)
  outperform systems built with human domain knowledge. Applied to memory:
  allowing an agent to run SQL queries and search over its own event log
  beats or matches specialised memory systems on all major memory
  benchmarks and scales with model intelligence.
- **The compression claim.** Memory systems lose valuable task-relevant
  information during compression at ingest time. Agentic search over an
  event log defers compression until query time.
- **The proposal.** Maximise the epistemic value of searching past events,
  using a hierarchy of derived views over an immutable event log.
- **The survey.** Encoding: open-loop extraction (Mem0 distils atomic
  facts into a vector store; Supermemory batches turns into temporal
  graphs) vs closed-loop updates (the agent writes through tool calls) vs
  the hybrid Claude/Codex/Letta use (small closed-loop updates in-loop,
  deeper open-loop consolidation in idle time). Consolidation: sleep-time
  compute / dreaming (Letta, Claude) and Codex's `/memories` directory —
  `memory_summary.md` always loaded, `rollout_summaries/` linked to raw
  transcripts in `sessions/*.jsonl`, grep/read with cites only when a
  summary misses detail.

## The reading in light of STREAM

**STREAM already is what the article proposes.** An immutable, append-only,
sealed, hash-chained event log, with derived views over it (the reader's
folded state, `model.py`, `views.py`, packs, the web app's screens). The
article's hierarchy of derived views is STREAM's architecture, stated in
the field's terms.

**Leonard's system fails twice, and STREAM answers both.** His notes are
lossy (the article's complaint) *and* unauthenticated — Teddy writes on
the polaroids and Leonard cannot tell. The article covers the first half
only. A memory system for an agent that can be lied to needs the seal, not
just the log: the chain, the segment hash, the 610/611 refusals. The
article's event log is immutable by convention; STREAM's is immutable by
construction. The article assumes the log stays intact; STREAM proves it.

**Deferring compression to query time is STREAM's replay, taken
literally.** The reader rebuilds all state by folding the whole log on
every command — no stored state, no summary that could lose anything.
The cost is the one the launch lab named this morning: every `add` pays a
full replay before it writes one line, every `show` pays another. The
article's hierarchy is the middle path STREAM has not built: seal indexes
and checkpoints sit on the reader's not-built list. The profiles are that
hierarchy in STREAM's terms — fast (preamble + genesis + last seal) is the
Codex summary, verified is the session summaries, exhaustive is the raw
transcripts. The article does not solve the cost problem; it moves it.
STREAM's experience is the concrete form of that cost.

**The Bitter Lesson cuts for the derivation and against the verb table.**
The 128 positions forced by the math path are the general method; the verb
table is the handcrafted domain knowledge (51 ZAKO verbs placed, 35
proposed names, 42 open, six forced re-asks, three homonym decisions).
The article predicts the table is where the friction lives, and that it
will never feel "done" the way the derivation does. The lesson does not
apply cleanly to the kernel itself: "scales with model intelligence" is
about retrieval *by a model*, and STREAM's replay is deterministic and
needs no model. The article is about agent memory; STREAM's kernel is a
record and a verifier, not a memory system. STREAM is the substrate the
article's memory system would sit on, not the system itself.

**Encoding maps tightly.** STREAM's admission pipeline is closed-loop in
the strongest sense: eight stages, and a refusal is itself journaled with
a position and a digest. The seal is consolidation that does not destroy
the source — a hash over a segment, and the segment is still there.
Sleep-time compute is Muse's own system: the nightly alignment synthesis,
MEMORY.md, and the compaction summary that opens a resumed conversation —
exactly the lossy compression the article warns about. The mitigation is
the standing discipline: raw logs kept, the summary treated as a derived
view, recover from source when it matters. The Decisions log is the
STREAM-side version of that rule: the decision lives in the log, not just
in a summary of it.

**The case-sensitivity decision (2026-12-03) is a test of the article's
framing.** Memory is information that reduces uncertainty about the future.
A distinction that *increases* uncertainty — which book did you mean,
`book:Ops` or `book:ops`? — is anti-memory. Dropping it is the article's
principle applied to names.

## Where it bears on the issue inventory (for citation only)

- **L-PROF, O-3, O-5:** frame the profiles as the hierarchy of derived
  views; the cost model is the article's cost, stated per zone.
- **O-4:** the multi-language contract is the article's design stated as
  a contract (pipeline + refusal vocabulary + trace events, vectors as the
  test).
- **V-C2, V-C3:** the framing-line and polarity gaps are places where the
  log's completeness is untested — the article's argument for keeping the
  log complete rather than summarising it.
- **CS-1:** the folding rule, under the article's uncertainty framing
  above.

None of the above adds an issue or changes a method. If an agent finds the
reference does not bear on an issue, it says so and moves on.
