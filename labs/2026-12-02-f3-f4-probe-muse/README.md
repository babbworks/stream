# F3/F4 probe

## Question

For F3, what breaks under each authority-clock option — and for F4, what does a non-posting acknowledgement look like in a log — so the owner can decide both from evidence rather than argument?

## What was done

- 2026-12-02: three probe hooks in the working folder's copy of the reader
  (`reader/python/stream01b/kernel.py`, each marked PROBE HOOK): `time.clock`
  / `time.max-delta` (F3), the `acknowledges` evidence kind (F4), and the
  idempotent other-side check (F4, d-021c). All three are inert unless a
  log's policy names them or an entry uses them. They are not a reader
  change: the reader tests still pass (44 tests, run
  `20261202T063226967108Z`, exit 0), and the hooks go nowhere unless the
  owner adopts one of the options they probe.
- `experiments/f3-f4-probe/f3_clock.py`: F3 probes, one per option, against
  a 100-second validity window (alice holds a transfer grant over book:ops
  valid until 1,000,100; the log opens at 1,000,000). Run
  `20261202T063325195634Z`, exit 0.
- `experiments/f3-f4-probe/f4_ack.py`: F4 probes -- the double-post
  reproduced, then three acknowledgement forms plus the idempotent re-post.
  Run `20261202T063434311250Z`, exit 0.
- `experiments/f3-f4-probe/t1_encodings.py`: the §9 expected T1 encodings
  and state hashes, produced from the reference reader (r2) for all 27
  vectors (24 core + 3 hardening), 0 failures. Output
  `experiments/f3-f4-probe/t1-expected.jsonl`. Run `20261202T063503179256Z`,
  exit 0. Adding it to §9 is a spec change and goes through the promotion
  queue, not this lab.

## What was learned

### F3: the clock (d-020)

Setup: alice's window is 100 seconds (until 1,000,100). Every number below
was measured, not argued.

- **Option (c), as built: one accepted entry expires the window.** An entry
  with delta=200 moves the clock to 1,000,200 and alice's next act is
  refused 705. The largest single jump is the 14-bit delta cap: 16,383
  seconds (~4.5 hours) in one entry; delta=16384 is refused 302. One
  anchor line (`STREAM/1 time t=2000000`) does the same. A refused entry
  does not move the clock on replay -- its refusal line carries no delta --
  so the attack needs an *accepted* entry (any principal who can post one).
- **Option (a), anchors only: the trust moves, it does not disappear.**
  Deltas stop moving the clock (delta=200 leaves time at 1,000,000 and
  alice's window live). But two things follow. First, the dead zone: with
  no anchor at all, a windowed grant is dead from birth (the window cannot
  be checked without the log's time), so alice is refused 705 until the
  first anchor, which then makes the grant live. Second, anchors jump
  without bound and name no recorder: the framing line carries no `rec`
  and the reader applies no authority check to framing lines, so a
  low-privilege recorder's anchor (mallory, holding only "record") moves
  the clock to 2,000,000 and expires the window in one line. Option (a)
  only means something with an anchor-authority rule, which is not in the
  option as written.
- **Option (b), max-delta 60: a rate limit, not a fix.** A delta of 200 is
  refused (probe code 204, not a spec code yet). Expiring the window takes
  two 60-second entries instead of one. And the bound covers deltas only:
  one anchor still expires the window in a single line. The bound slows
  the attack; it does not stop it, and it leaves the anchor path open.

### F4: the acknowledgement (d-021)

- **The double-post is real and exact.** Owner moves 10.00 (ops 490,
  acme 10); acme, holding a pull grant over book:ops, records the same
  transfer citing it as the other side; it is accepted with link
  "other side" and posts again: ops 480, acme 20 after one logical
  transfer.
- **Form 1, a report (F=1): works, with a trap.** Acme reports the
  transfer instead of posting it: auth books stay 490/10, and the report
  lands in the obs books as an observation (ops -10, acme +10 -- the obs
  books are a separate ledger, not a copy of auth). The trap: recording
  that report into auth (ev `records`) moves the books again (480/20),
  and only the second recording is refused (611). So form 1 works as an
  acknowledgement only with a rule: never record a report of a transfer
  that is already in auth.
- **Form 2, a framing line: posts nothing, and leaves no state.** An
  `STREAM/1 ack pos=2 by=actor:acme` line is traced by the reader, not
  refused, and the fold ignores it -- auth unchanged, no item, no position.
  It is the lightest form and the least queryable: the acknowledgement is
  in the file and nowhere in the state.
- **Form 3, ev `acknowledges` (probe hook): posts nothing and is recorded
  once.** Acme acknowledges with an `is` entry carrying
  `ev: {acknowledges: [2]}`: accepted, auth unchanged (490/10), the
  acknowledgement is an item in the fold (a fact about a thing). A second
  ack of the same entry is refused 611; a non-party's ack (mallory) is
  refused 610. The contract as probed is loose -- any grant over the cited
  entry's s or o qualifies as "a party" -- and tightening it (to the
  destination's owner, or to a pull grant) is part of the decision, not
  the probe. Note the first version of the contract (destination's owner)
  failed: the destination book `book:acme` is owned by whoever first named
  it (the owner), not by acme -- see Failed attempts.
- **Option (c), idempotent re-post: the cap, not a fix.** The first
  other-side line still double-posts (480/20); a second identical one is
  refused 611 and the books do not move again. And the dedup is by exact
  legs only: the continuation rule checks s/o/k, not the amount, so a
  different amount (5.00) citing the same entry is accepted and posts
  another 5.00 (ops 475, acme 25).

### Recommendation (not a decision)

- **F3:** option (a) is the only one that changes the shape of the trust,
  and it needs an anchor-authority rule to mean anything; option (b) is a
  rate limit that leaves the anchor path open; option (c) is honest about
  trusting the recorder. If the owner wants the clock hardened, (a) plus
  an anchor rule is the direction; if the owner wants the spec to stay
  small, (c) with the trust stated is the honest choice.
- **F4:** form 3 (`acknowledges`) is the only one that records the
  acknowledgement in the fold without moving the books. Form 1 works but
  needs the never-record rule; form 2 is too thin to query. Option (c)
  caps the damage at one double-post and does not prevent it -- it is not
  a substitute for choosing the acknowledgement form.

## What this lab does not decide

F3 and F4 are the owner's decisions (d-020, d-021). This lab offers
evidence and a recommendation; it changes no spec text, no reader on
main, and no decision status. The probe hooks are not proposals: the
204 refusal code, the `acknowledges` kind, and the idempotence check exist
only in this lab's working folder.

## Failed attempts

- `f3_clock.py` first run (20261202T063315011354Z, exit 1): `ModuleNotFoundError`
  -- the script's `sys.path` pointed at `experiments/` instead of the repo
  root. Fixed; the passing run is 20261202T063325195634Z.
- `f4_ack.py`, form 1: the first check expected the obs books to read
  490/10 (a copy of auth). They read ops -10, acme +10: the obs books are
  a separate ledger of observations, and the funding transfer was auth
  only. The check was corrected, not the kernel.
- `f4_ack.py`, form 3, first contract: "the acknowledger owns the cited
  entry's destination" failed with 610 -- `book:acme` is owned by the
  owner, who first named it, not by acme. The contract was widened to
  "actor, or holder of a grant over s or o" and the looseness recorded
  above as part of the decision.
- `f4_ack.py`, idempotence: the first check expected a different amount
  citing the same entry to be refused 601. It was accepted: the
  continuation rule checks s/o/k, not m. The check was corrected to state
  the dedup's actual scope (exact legs only).

## Loose ends

- **`reader-python/r1` tag:** not created here. The reader README
  prescribes it, and it is what lets anyone re-verify the H01-H03
  failing-first claim. It is created once the lab's work is on main.
- **§9 T1 encodings and state hashes:** produced
  (`experiments/f3-f4-probe/t1-expected.jsonl`, 27 vectors, 0 failures).
  One vector, X01, has no T1 line: it is the delta-overflow vector and
  its line is unencodable (302), which the output records as a marker.
  The state-hash definition is in `t1_encodings.py` (lab-local, offered
  for the spec addition).
- **Stale `build-specs.md` §0 line:** the direction lab's frozen
  `build-specs.md` still says "28 header bits ... 2 spare bits carry a
  header check"; the canonical spec says 30 bits, no room. The file
  cannot be edited; see `notes/stale-build-specs.md`.
