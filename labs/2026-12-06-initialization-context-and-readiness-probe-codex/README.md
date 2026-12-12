# Initialization context and readiness probe

## Question

Can typed context inference and ambiguity handling be specified and tested as a sound first step toward STREAM initialization, and what further contracts remain necessary for the intended operational breadth?

## What was done

*Preservation note (2026-12-12, landing Batch A): the two sections below were
empty in the preserved lab. They are filled minimally from this lab's own
`files/README.md` scope and standing text, without adding findings. The
narrative and review package for this work is the following lab,
`labs/2026-12-07-initialization-research-roundup-codex/` — read that first.*

This is an open research lab based on the 6 December `origin/main` snapshot.
It tests one bounded part of initialization: the candidate `F` (frame/world)
and `S` (sign/substance) context coordinates, and the candidate 128-cell
address arithmetic. The working snapshot is in `files/` (context, activation,
self-other, role-binding, replay, operator-matrix and is-transition probes
under `files/experiments/context_probe/`, with notes in `files/notes/`), and
run evidence is in `evidence/`.

## What was learned

Per `files/README.md`: the context/coordinate and candidate-O checks passed in
run `20261206T092557714493Z`, and the final expanded probe and corpus-audit
tests passed 25 methods in run `20261206T093351978094Z`. Those checks cover
the four explicit `(F,S)` pairs mapping to distinct local positions,
type-inferred positions equalling their explicit counterparts, raw values
alone not supplying a context, missing or conflicting axes staying ambiguous,
contradictory or stale-authority evidence being refused, and the candidate
full-coordinate equation round-tripping all 128 combinations.

Standing, as recorded in `files/README.md`: this is finite arithmetic and
behaviour of this probe only. It is not an approved specification, canonical
implementation, or claim that the candidate mapping is uniquely derived, that
all 128 cells have distinct useful behaviour, that the coordinate axes are
forced, or that an entry is admissible. Stage C remains partial. The full
account, findings and caveats are in the Dec 7 roundup lab named above.
