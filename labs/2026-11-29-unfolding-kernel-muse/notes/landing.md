# Landing: the unfolding kernel

## Start here

STREAM claims a small fixed reader can learn its vocabulary from the
record — proposal, check, activation — and that six stored bits can
recover the full 128-position context of an entry. This Lab tests both
claims against a real 75-entry corpus, honestly, and reports what fails.

Read this first if you are new: the question is the whole Lab. Everything
in it is an attempt to answer it, and the answer is mostly "not as
claimed" — which is the useful result.

## What we found

- **Full position: 75/75.** Every corpus entry decodes to its position.
- **Round-trip: 74/75.** The one exception is conformance case 04,
  non-canonical by design, not a failure.
- **Context derivation is NOT runnable.** There is no `derive_context`
  function. The best candidate recovers 6 of 75 contexts. The stored form
  is really "6 bits + a verb table" — the no-label-lookup constraint has
  to go if the 6-bit claim is kept. Do not freeze the 6-bit wire form.
- **Two readers, one separation.** Reader A (finite relational closure)
  admits a second delegator; Reader B (forest traversal) refuses it.
  On forest-shaped data they agree everywhere; recursive branching
  delegation is the discriminator.
- **Direction has no uniform meaning.** No candidate passes all five
  observables. Per-relation D1b and Option 9 (2-bit mode) both score 4/5,
  failing on different evidence. The corpus and the v0.1 preset genuinely
  disagree on the ACT end — that is left undecided, both readings kept.
- **Decisions recorded here:** F/S/O meaning undecided (both readings
  kept until the corpus is re-read); Books key is (boundary, kind),
  approved; the mirror check is a consistency check, not conservation.

## A path through the Lab

1. **Stage C report** (10 minutes) — the headline numbers and the one
   honest failure. Start here.
2. **derive_context v2** — why context recovery scores 6/75, and the four
   lemmas that say why. The code and its run table are beside the report.
3. **Readers A/B and the discriminator** — the two reader designs, the
   comparison, and the 14-probe test that separates them.
4. **Direction bit + Option 9** — the five observables, the candidates,
   and why 4/5 is the ceiling.
5. **Decisions from chat** — what the owner decided, what is proposed,
   what stays open.

## Exhibits — open these first

- **Stage C report + table** (`evidence/STAGE-C-REPORT.md`,
  `evidence/stage-c-table.csv`) — the numbers, and the run that produced
  them.
- **derive_context v2** (`evidence/stage-d/DERIVE-CONTEXT-V2-REPORT.md`,
  `derive_context.py`) — the failing test, run honestly.
- **Readers** (`evidence/stage-d/READERS-COMPARISON.md`,
  `READERS-DISCRIMINATOR-REPORT.md`) — A vs B, and the probe that
  separates them.
- **Direction** (`evidence/stage-d/DIRECTION-BIT-REPORT.md`,
  `OPTION9-REPORT.md`) — the 4/5 ceiling, twice.

This Lab has no interactive HTML artifacts of its own. Its exhibits are
the reports. The interactive pages from the same exploration live beside
it on the site: the 128-positions explorer, the Genesis narrative, and
the kernel companion — linked from the landing page.

## Where this touches the standard

See `standard-footprint.md` in this folder: the Lab tests the standard's
own question `relations-and-matrix-can-the-stored-bits-recover-the-context`
verbatim, and tests `relations-and-matrix-earn`,
`unfolding-kernel-finite-closure`, `unfolding-kernel-supplied`, while
using the Books and the kernel identity.
