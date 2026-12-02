# Bundy interval reconstruction

## Question

How should Bundy pair interval boundaries and report run time, actor time, wall coverage, concurrency, and incomplete evidence reproducibly?

## Working documents

- [Projection experiment](files/experiments/bundy-projection/README.md) — a narrow v0.1b reader adapter and tested calculations.
- [Question register](notes/question-register.md) — status, evidence and next steps.
- [Candidate lens design template](notes/lens-design-template.md) — reusable questions tested through Bundy.
- [Initial comparison](notes/initial-comparison.md) — historical methods as optional design evidence.

## What was done

Compared the candidate draft with the Workwarrior Operations method and the Rust span fold. See [initial comparison](notes/initial-comparison.md).

## What was learned

Open-span inclusion and duplicate-begin recovery differ across the sources. These differences require explicit method identities and distinguishing fixtures before a compatibility claim.

## Current direction

STREAM and its reader mappings guide the method. Workwarrior is optional prior art, not a compatibility target. The lab will examine underway work, lens controls, reproducibility, composition and resource costs alongside interval semantics.

## First reader experiment

The lab now replays a hand-worked fixture and two synthetic logs, then projects explicit `is`/`activity` boundaries into candidate interval measures. The hand case matches its independent answer key. This is not an adopted method. A first test-discovery attempt ran from the wrong directory and is retained as failed evidence; the corrected recorded test passes.

## Prefix and composition investigation

The experiment now checks fixed single-journal prefixes and records a candidate reader/lens boundary, composition questions and resource observation in [design notes](files/experiments/bundy-projection/design-notes.md). Batches and refusal framing are deliberately unsupported for prefix queries. No owner decision or method version is implied.

## Incremental investigation

A restricted incremental adapter and full-replay comparisons are documented in [incremental notes](files/experiments/bundy-projection/incremental-notes.md). It blocks unsupported cases and retains full reader state; it is not an approved method or a bounded-memory implementation. A first measurement attempt targeted the wrong working directory and remains recorded as a failed run; the corrected run passed.

## Round 2: the open questions worked (2026-12-02, Muse)

All ten Open questions (BQ-01, 04, 05, 08, 12, 14, 18, 19, 20, 22) were
worked to Exploring with evidence and stated proposals; see
[round-2 notes](notes/bq-round-2.md). The headline findings: cites
pairing is exact, so duplicate begins are two in-progress items, not an
ambiguity; the Bundy actor is the kernel-derived actor, authority-backed
by the 706 grant check; reported (F=1) boundaries are silently included
today and the method has not yet declared which part it reads; and the
adapter silently dropped zero-length intervals and open spans outside
the window — both fixed, with a uniform disposition rule (every begin
past the actor filter lands in exactly one of intervals, open spans,
excluded) and a `summary` of counts. Seven new tests (suite now 21, all
passing); baseline refreshed. New notes: the round-2 write-up, the first
filled template instance ([method record](notes/bundy-method-record.md)),
and a worked saved-view descriptor
([example](notes/saved-view-example.json)). Nothing in the round decides
anything: the zero-length rule, the selector set, the basis-part
declaration, the descriptor fields, and the method-versioning path are
the owner's.

## Round 3: per-position refusal handling (2026-12-02, Muse)

BQ-03's proposed fix, implemented: `project()` no longer refuses a
whole log that contains a refused entry. Refused positions are listed in
a new top-level `refused` list — position, code, reason, digest — and
the rest of the log still projects; `summary` gains a `refused` count.
Prefix replay accepts refusal framing (a refusal line stands in for the
refused entry and advances the prefix counter to its position), while
still refusing prefixes inside an atomic batch. Four new tests (suite
now 25, all passing). One honest limit, found while building it: a
journaled refusal carries code and digest only — the reason exists only
at submission time, because the refusal line does not record it.
Details: [round-3 note](notes/bq03-refusals.md). Adopting the handling
as the method is still the owner's decision; the `records` promotion
path and the basis-part declaration are still open.
