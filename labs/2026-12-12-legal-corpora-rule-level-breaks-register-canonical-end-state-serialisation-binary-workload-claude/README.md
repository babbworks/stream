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

**Stage 1 (done): Legal() over the remaining probe corpora** (`legal_core.py` v2, `classify_corpora.py`,
`test_classify_corpora.py`). Legal() judges authority, amend, fence, promotion, reserves and
recorder rights independently of the kernel, each refusal tagged with the alpha rule it applies.
An observer records every log the probe drivers submit (1,043 distinct logs, 0 observer errors; the
repo files are not modified). Each last entry is judged against v0.1c's own pre-state, so only the
first divergence in a log is exact. Result by corpus (same / declared break / declared relaxation /
same verdict other clause / not modelled / undeclared):

| corpus | same | declared break | relaxation | other clause | not modelled | undeclared |
|---|---|---|---|---|---|---|
| authority | 72 | 4 | 0 | 0 | 7 | 0 |
| authority-sweep | 63 | 0 | 0 | 0 | 0 | 0 |
| conservation | 20 | 1 | 0 | 0 | 1 | 0 |
| crash | 6 | 11 | 0 | 1 | 2 | 0 |
| derivation | 144 | 0 | 0 | 0 | 0 | 0 |
| fence | 19 | 8 | 1 | 1 | 3 | 0 |
| refusal | 87 | 3 | 0 | 2 | 26 | 0 |
| signatures | 493 | 33 | 34 | 0 | 1 | 0 |

Not-modelled entries (40 in all) are never counted as agreement; refusal has the most (26). The
first pass showed 2 undeclared divergences in authority: a grant whose validity outlasts or starts
before its granter's (v0.1c refuses 707). The shared text states it ("a grant never exceeds,
outlasts or out-uses its granter", alpha 5.1, from v0.1c 13.4), so it was a gap in Legal(), not a
break; modelled under rule 5.1 and the two now agree. Divergences by rule: declared break 4.2 (12),
4.3 (2), 6.2 (4), 6.8 (1), 7.2 (3), 7.4 (4), 8.1 (2), 8.3 rule 3 (32); declared relaxation 7.2 (3),
8.3 rule 1 (32). The phase probe corpus (3,192 candidates) still has 0 undeclared.

**Stage 2 (done): declared-breaks register at rule level** (`declared_breaks.py`,
`declared-breaks.csv`): the 17 alpha section 1 rows, a stance against gen-spec-1, 12 gen-spec
departures, and 24 rule rows citing alpha headings (verified to exist). The `in`-act authority row
(both boundary and member) stays OPEN: not in gen-spec-1 text or the Decisions log yet.

**Tests recorded:** test_legal_core, test_declared_breaks, test_classify_corpora, test_end_state,
test_workload (see the lab's test records).

## What was learned
- A Legal() built independently surfaced a rule the first draft missed (grant validity nesting);
  corpora counts depend on every alpha rule being modelled, so the not-modelled column is the
  honest limit of the 0-undeclared result.
- The bare W02 settlement is not kernel-valid (FND-113); the kernel-valid form is bare + 2 bytes.
