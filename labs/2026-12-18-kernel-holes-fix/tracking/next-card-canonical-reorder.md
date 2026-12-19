# Card 2 — Canonical reorder / digest: is history order the truth?

**Status: undecided. Recommendation below; Morgen decides. Park is a
real option.** Baseline: gen-spec-2 adopted incl. secondary-32, main
`ddc0655`, plus staged holes-fix + boundary pin (PIN-01) + born-empty
(EMPTY-01) bundle, not yet pushed. Prepared 2026-12-18 after card
1A/1B decisions; compiled from owner-cards card 2, not re-authored.

## The question, plainly

Two acts that do not depend on each other can be recorded in either
order and the board ends up in the same state — but the history
digest (the hash chain over the log) differs, because the chain
records the order they arrived in. Should Stream define a **canonical
reorder** — one official sorted order for independent acts — so that
equivalent histories have equal digests? Or is the order acts actually
happened in the truth, digest and all, with any tidier order being
only a Reader's way of *showing* the log?

Terms: **independent** acts are acts whose footprints (board, profile,
clock, registry, grants, uses, books, members, history, claim,
pending, assertion, placement, interval, offer, seen, gaps) do not
interact, so swapping them changes no verdict and no effect.
**Effect-equal** means same resulting state. **Digest-equal** means
same history hash — the stronger claim, and the one that currently
never holds across a permutation.

## Context — what the probes found

- **Independence is real and checkable** (EXT-WORK-001+027+014,
  deepenings top-3 #2): 33/33 scenarios; fuzz 3,900 swaps, of which
  **3,143 independent swaps all agreed, 0 soundness violations**.
  Dependent swaps: 757 (180 diverge, 555 agree anyway — the footprint
  criterion is sufficient, not necessary).
- **Independent permutations are effect-equivalent, never
  digest-equal.** History is hash-chained (EXT-WORK-038 invariance:
  consistent relabel and independent reorder preserve verdicts/effect,
  never digests). So today, two boards that did the same independent
  work in different arrival order are provably same-state and provably
  different-history, and the spec does not say which fact governs.
- **The sequential sequential cascade waiver (272 at adoption;
  129 in the born-empty rerun, 63,587/63,716) hangs on this.** In Phase 3
  sequential fuzz, 272 divergences were classified authority-state
  cascade and waived. The independence work can now attribute cascade
  along dependency edges, but *reclassifying* the 272 — retiring the
  waiver — needs a ruling on whether order differences among
  independent acts are divergences at all, plus a second-kernel
  footprint (not done).
- **Compression hangs on it too.** Representation work (057) priced
  binary at 33% of JSON and found secondary acts pay citation twice;
  any canonical-form compression (store the sorted form, derive the
  rest) presupposes a canonical order to compress *to*. Without the
  ruling, compression can only shrink bytes, never normalise history.
- Equivalence law already chosen in consolidation (Q1–Q34):
  equivalence = verdict + clause + split digests + declared loss.
  Canonical reorder would change what the digest half of that
  sentence means.

## Options

### A. Canonical reorder as law
The spec defines one canonical order for independent acts; the digest
is computed over the canonical form. Two histories differing only by
independent permutation are the *same* history, digest-equal, full
stop. Arrival order of independent acts is not recorded truth.

### B. Canonical reorder as Reader view only *(recommended)*
The log and its digest keep arrival order — history order is truth in
the kernel. The Reader may present, compare, and compress using a
canonical ordering of independent acts, **labelled as a view**, with
the independence footprint stated. Equivalence claims made through
the view must name it ("effect-equal under canonical view, digests
differ by independent permutation"), never silently upgrade to
digest-equality.

### C. Refused: history order is truth, no canonical form anywhere
No canonical reorder in kernel or Reader. Permuted histories are
simply different histories that happen to reach the same state;
comparing them is each consumer's own problem, with no shared
footprint definition to compare by.

## Recommendation and dense reasoning

**Option B.** The evidence proves independence is sound (3,143 swaps,
0 violations) — that is exactly strong enough to build a *view* on,
and not yet strong enough to rewrite what a digest means. Three
reasons. First, arrival order carries real information the footprint
does not model: who acted first in wall-clock time, what a human
saw when they decided, the audit imprint Bonjour promises (who asked,
who approved, in what sequence). Canonical-as-law (A) deletes that
from the record's identity permanently; canonical-as-view keeps it
and still gets comparison and compression where they are wanted.
Second, the footprint criterion is sufficient-not-necessary (555
dependent swaps agreed anyway): as law, every gap in the footprint
definition becomes a digest-identity bug — two histories that should
be identical hash differently, or worse, the canonical sort itself
must be reproduced bit-identically by every implementation forever.
As a view, a footprint gap is a labelled approximation that can be
tightened without a declared break. Third, B unblocks the two gated
items at view strength: the cascade can be *attributed* along
dependency edges and reclassified as "independent-permutation
difference" in reporting, and compression can normalise for storage
or transmission while the digest still attests arrival order. If
pilot use shows the view is always taken and never misleading, A
remains available later as a declared break with real usage evidence
— the reverse migration (A back to arrival truth) is impossible once
digests have been issued over canonical forms.
**Weakest point of B, first:** two notions of sameness (digest-equal
vs canonical-view-equal) is a permanent tax on every equivalence
claim, and someone will eventually quote the view's equality as the
kernel's. The labelling rule has to be enforced in Reader output, not
just written in the spec.

## Reasons not to take the recommendation

- If digest-identity across independently-permuted boards is a core
  promise (e.g. two sites syncing by comparing digests and expecting
  convergence), B does not deliver it and A is the honest choice —
  sync would otherwise need the view computed identically on both
  sides anyway, which is A with extra steps.
- B keeps the sequential-cascade waiver technically alive (attributed
  and reclassified in reporting, not retired in law) until a
  second-kernel footprint exists.
- C is simpler than both and matches the current kernel exactly; if
  no consumer actually needs cross-history comparison yet, B builds
  Reader machinery for a hypothetical.

## Cost / checks / bytes / author steps / state

- **A (law):** canonical sort in kernel + second implementation,
  bit-identical; digest definition changes (declared break, every
  existing digest's meaning shifts); property tests over permutations;
  footprint definition becomes normative law. Bytes: potentially
  fewer (canonical compression), at the price of arrival-order
  information. Author steps: none. State: digest no longer attests
  sequence.
- **B (view):** footprint definition + canonical sort in Reader/lab
  only; kernel untouched, no declared break, digests unchanged.
  Checks: view-equality tests against the 3,143-swap corpus;
  labelling tests (view output must state it is a view). Bytes:
  compression available at view layer. Author steps: none. State:
  none new in kernel; Reader carries the footprint version it used.
- **C (refused):** zero build cost. Cost is paid later, per consumer,
  each inventing its own comparison — the exact divergence the
  footprint work just made avoidable.

## What it removes

- B removes the unlabelled middle state where permuted histories are
  "obviously the same" in conversation and provably different in
  digest, with no sanctioned way to say which claim is being made.
- It removes the blocker on attributing/reclassifying cascade 272 in
  reporting, and gives compression a defined normal form to target.
- It does **not** retire the cascade waiver in law, prove footprint
  necessity, or make digests converge across sites. Those need the
  second-kernel footprint and, for convergence, option A.

## Park consequence

Parking keeps today's position by default — arrival order is truth in
practice, canonical reorder is neither law nor sanctioned view — but
without the labelling discipline, so the first tool that needs
comparison will invent it unlabelled. The cascade stays waived and
unattributed in reporting; compression work stays byte-shrinking
only. Nothing breaks; the ambiguity compounds quietly.

## Exact clickable option labels (present verbatim, one tap)

1. `Make canonical reorder of independent acts the law: digest computed over canonical order`
2. `Keep arrival order as kernel truth; canonical reorder is a labelled Reader view only`
3. `Refuse canonical reorder entirely: history order is truth, no canonical form in kernel or Reader`
4. `Park the canonical-reorder question and move to the next card`

## Evidence

EXT-WORK-001+027+014 in `~/workspace/your_files/outside-deepenings-2026-12-18/README.md`
(3,143 independent swaps, 0 violations; effect-equal, never
digest-equal; cascade 272 attribution). EXT-WORK-038 invariance and
057 representation cost in the ranked 4–10 and deepenings READMEs.
Owner queue item 7. Probe evidence, not law; registration ≠ adoption.
