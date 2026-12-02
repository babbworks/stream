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
