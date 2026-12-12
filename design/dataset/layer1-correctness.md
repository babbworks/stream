# Layer 1 — correctness (curated)

Best correctness seed in the repo; small and handcrafted by design.
Labels in `correctness-labels.csv`; provenance and counts in
`manifest.json`.

## Reader study, 33 entries, v0.1c

`kernel/v0.1c/examples/reader-study/log.stream` with its named
local policy and label pack. Fictional company log: operator,
order, task, machine, inspection, reported observation, pending
and settled movements, handoff, in-progress act, compound
inspection/comment, location hierarchy workshop machine to
production zone to workshop building.

Recorded verdicts: 32 accepted, 1 refused — entry 8, code 500,
intentional. Entry 30 reverses the later time anchor, giving a
time-sensitive support test. Entries 9-11 are text-valued `is`
notes; the journal-note label is an unbound local preview label,
not a kernel journal type. Three sealed segments.

Limits: one refusal only, one code; no delegation chain depth, no
batch boundary stress, no multi-journal. It pins Reader-visible
behaviour, not refusal coverage.

## Native vectors, 52 vectors, v0.1c

`kernel/v0.1c/vectors/native-v0.1c.jsonl`: 52 short handcrafted
rule-pinning vectors, 213 entries, 48 refused verdicts, covering
18 of 30 kernel refusal codes. Uncovered by the vectors: 102,
200, 212, 400, 403, 501, 600, 603, 610, 704, 706, 708 — all 12
reached separately by atlas batch 3 targeted probes with
qualifications (FND-002, FND-021, FND-022); probe reach is not
vector coverage and the two must not be conflated.

Replay independence on this corpus: tier-B contact-disconnected
adjacent swaps 20/20 preserve verdicts including warnings and
canonical end state; tier A 35/51; strict actor-disconnected 0
pairs (FND-028). Evidence narrow: root rec/actor, `may` grants,
all-accepted originals.

## What layer 1 is for

Regression floor: any kernel, Reader or encoding change replays
these first and explains every verdict change. It is not a scale
corpus and not a contact corpus; layers 2 and 3 exist because
layer 1 cannot carry those questions.
