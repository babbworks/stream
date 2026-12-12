# Stream Alpha: Kernel Hardening & Reader Experience

## Question

Can the v0.1b kernel be hardened into v0.1c, with evidence that ships beside it (vectors, law tests, contract table), without enlarging the fixed core or weakening the 8-element link monoid?

## What was done

Handoff for the next agent. The lab is open and unpublished; its work is already on `main`.

- **Fixed (F1):** an other-side continuation skipped the authority guard. Removed the exemption in `reader/python/stream01b/kernel.py`.
- **Fixed (F2):** `under` replaced the authorising grant. `_holds` now draws authority only from the cited grant; recorder rights are checked separately.
- **Evidence shipped:** `kernel/v0.1c/` holds `HARDENING.md` (every finding and its state), `vectors/hardening-v0.1c.jsonl` (H01-H03, each fails on v0.1b), and `tests/test_laws.py` (the monoid laws, standard library only). The reader copies the vectors into `reader/python/spec/` with a hash.
- **Reader:** revision `r2` in `reader/index.json`, with a recorded conformance run (27 of 27 vectors, 44 tests). `r1` is superseded.
- **Queue:** proposals p-006 to p-010 in `spec/versions/proposals.csv`, all `proposed`.

Run everything: `python3 -I kernel/v0.1c/tests/test_laws.py`, then in `reader/python`: `python3 -I run_vectors.py` and `python3 -I -m unittest discover -s tests`. Then `record.py reader check`, `proposal check`, `lab check`.

### Evidence contract follow-up

The lab overlay consolidates all five evidence contracts into one table. The reader tests enumerate
the 16,384 ordered header pairs and replay one accepted same-target example each for `realises`
and `under`. Both examples also passed before the refactor. See
[`HARDENING.md`](files/kernel/v0.1c/HARDENING.md#evidence-contracts) for the results and the
limits of the header-only counts. This work is available for review through the lab. The reader
register still identifies r2 as the current revision.

**Landing note (2026-12-12).** This follow-up was preserved from the
`lab/evidence-contracts` branch into this lab; preservation is not adoption,
and no main kernel, reader or spec file changes with it. It predates reader
r3: the table covers the five v0.1b evidence kinds and not `acknowledges`,
and the r2 statement above is historical. The shared-target question in
item 2 below remains open for the owner; promoting the table into a living
kernel would need the sixth kind added and re-verification against v0.1c.

### Still to do, in this order

1. **Owner decisions needed before code:** F3 (recorder-chosen time deltas move the authority clock; options in `HARDENING.md`) and F4 (does an authorised other-side line post again or only acknowledge; probe in `evidence/notes.jsonl`). Do not change the kernel for either until the owner decides.
2. **Decide whether shared targets need a spec rule.** The evidence contract table and tests are in the lab overlay. The tests show that `realises` and `under` can share a target with `cites` today. Both checks run, and the field names make the two roles explicit.
3. **Another review pass** over guards, effects and batches: authority, accounting and replay determinism. Write the failing test and a vector first, as for F1 and F2.
4. **Associativity tests** for the register's override maps; needs segment summaries, which do not exist yet.
5. **Unbuilt:** checkpoints at seals; `ownership.for-without-grant = offer`.
6. When the work changes what a conforming reader must do, offer it with `record.py lab promote`; only the owner adopts. A kernel change after r2 means reader `r3`.

Rules to keep: work in the lab working folder (`record.py lab open`), never edit `evidence/` by hand, keep the fixed core small, and keep the link monoid at 8 elements.

## What was learned

- The three security findings were all in the ordered, stateful guards, not in the monoid check. The monoid needs no extension.
- The continuation rule equals the image of the 8 maps exactly (768 of 16,384 ordered pairs); a flip of F would double that and let a fact "continue" its own report.
