# Legal corpora, rule-level breaks register, canonical end-state serialisation, binary workload

## Question

Over the remaining probe corpora (authority, fence, amend, conservation), where does gen-spec legality diverge from v0.1c and is each divergence declared at alpha 8.3 rule level; what is a canonical end-state serialisation of the v0.1c kernel state; and what does a generated binary workload in the v0.1c wire format look like for transport pricing?

## What was done

Standing: lab, not kernel. Research guidance; nothing adopted. Assignment from the driver lane
(2026-12-12): Legal() over the remaining probe corpora; the declared-breaks register at alpha 8.3
rule level (the `in`-rule row stays OPEN); a canonical end-state serialisation, then a binary
workload in the v0.1c wire format for transport pricing; no may/to O slices until serialisation
lands. Order taken: serialisation and workload first, because Codex's pricing waits on them.

This lab starts from the previous lab's code (`2026-12-12-laws-first-generator-on-seed-a1-...`,
merged in PR #96), copied into `experiments/laws-first-generator/`.

**Stage 3 (done): canonical end-state serialisation** (`end_state.py`, tests `test_end_state.py`,
`end-state-digests.csv`). A stated, sorted, byte-stable encoding of the native kernel's whole end
state ("stream-end-state/1": canonical JSON, schema in the module docstring), with a state digest, a
verdict digest and a combined conformance digest for each of the 52 vectors. It closes the gaps the
existing fixture (`export_native.py`) leaves against beta-one section 14: the registry keeps its
value (the fixture keeps only "is set"), a withdrawn value is distinct from a key never set, items
keep cell, phase, actor, recorder, link, target, amount, anchor and grant, grants keep their
validity window and their frame. It is a test artefact, not a wire format. Tests: the canonical form
loses nothing the fixture holds (projection equal on all 52), stable across hash seeds, zero
balances and insertion order do not change the digest, each of 22 state components changes it,
withdrawn differs from absent, verdicts are a separate digest, golden digests match the saved file.
39 distinct end states among the 52 vectors (vectors that mostly refuse end alike).

**Stage 4 (done): binary workload in the v0.1c wire format** (`workload.py`, tests
`test_workload.py`, five logs and manifests in `workloads/`). Seeded generator of a small ledger
(funding, instant payments, pending payments settled by move records) encoded with the repository's
own codec, replayed through the native kernel (all entries accepted), measured per entry from the
encoder. Presets: explicit, context, mixed, no-time, long-lag. Same board only; the manifest carries
`board_selector: null` for the transport contract to fill. Assumptions: one root recorder, one unit,
amounts small against balances, settlement lag uniform over open pendings.

Measured: explicit payment 11 to 12 bytes, payment inheriting its header from a context 4 to 5,
context entry 12; **settlement as a move record: 6 bytes with a time delta, 5 without, 7 when the
cited distance exceeds 127** (15 of 34 in the long-lag preset). The bare wire form of W02
(lead, move, distance, time delta: 4 bytes; 3 without the delta) is **refused 403 by the native
kernel in 99 of 99 cases**: every entry must name its recorder and a move record cannot inherit one
(the kernel's own move vectors carry the recorder extra). That is FND-113. Codex's pricing used
the four-byte wire form; the kernel-valid form is 2 bytes larger.

## What was learned
