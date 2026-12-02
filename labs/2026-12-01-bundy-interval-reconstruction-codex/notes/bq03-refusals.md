# BQ-03, round 3: per-position refusal handling (2026-12-02, Muse)

Follows the round-2 proposal in `notes/bq-round-2.md` (BQ-03, part b).
Implemented in the experiment; not adopted as a method. The question stays
Exploring: the implementation is evidence, and adopting it as the method
is the owner's decision. **Tentatively accepted by the owner 2026-12-02
— the approach may still change.**

## What changed

`project()` no longer refuses a whole log that contains a refused entry.
It reports refused positions in a new top-level `refused` list —
`{position, code, reason, digest}` — and projects the rest of the log.
`summary` gains a `refused` count. Prefix replay accepts refusal
framing: a refusal line stands in for the refused entry, so it advances
the prefix counter to its recorded position, and a prefix that ends
before the refusal does not see it.

## Why this shape

- A refused begin is not a selected begin: it has no actor, subject, or
  time in the replayed items, so it belongs in `refused`, not in
  `excluded`. Exclusion stays for selected begins that could not be
  reported.
- A refused end leaves its begin open, as it should — the end did not
  happen.
- A failed batch refuses every entry with the first failing entry's
  code (spec §2.4); each is listed at its own position.
- A refusal line in the file carries code and digest only. The reason is
  empty on replay: the journal does not record it. The reason exists
  only at submission time (the reader's `Result`). That is a property of
  the log format, not of this experiment — recovering reasons from the
  file would need a format change, which is out of scope here.
- Prefix replay still refuses atomic batches: a prefix inside a batch is
  not observable (BQ-16). That restriction is unchanged.

## Evidence

Four new tests in `test_bundy.py` (suite now 25, all passing; recorded
runs 20261202T071838402654Z and 20261202T071850657564Z):

- `test_refused_begin_is_listed_and_rest_projects`: a delta-overflow
  begin (302) is listed with position, code, empty reason, and a 64-hex
  digest; the valid begin/end after it still projects (20 s).
- `test_refused_end_leaves_begin_open`: an end citing GENESIS is refused
  603; the begin stays open (age 110); the refusal is listed.
- `test_failed_batch_refuses_every_entry`: both batch entries refused
  603; no interval is ever opened.
- `test_prefix_with_refusal_inside_and_outside`: a refusal at position
  16 is absent from the prefix-15 result, present in the prefix-16 and
  full results, and changes no interval in any of them.

Lab check: 0 failures.

## Still open in BQ-03

- The `records` promotion path: a reported entry recorded into the
  authoritative part is not yet honored (the adapter does not look at
  `ev.records`). Test it next.
- The basis-part declaration (auth by default, observed under its own
  method identity) is still a proposal, not implemented.
- Whether the method adopts per-position handling is the owner's call.
