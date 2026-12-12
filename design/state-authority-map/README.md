# State and authority map

Baseline map of STREAM state and authority as evidenced on
2026-12-12: what state objects exist, how entries transition them,
which invariants are claimed or measured, who may do what, where
refusals sit, and what remains unknown or unprobed. Owner direction
2026-12-12: state and authority groundwork in parallel with verb
signatures batch 3 and the adaptive-networks comparison, after the
mathematical atlas, so design choices rest on a mapped state machine
rather than on scattered rules.

Standing: **map, not spec.** Nothing here changes the spec, adopts a
verb name, affirms Verb Table v1, or dispositions a finding. Where
spec, native kernel, atlas probes and dataset disagree, the map
records the disagreement and points at the finding row; it does not
pick a winner. v0.1c is draft, not frozen.

Regenerate the CSVs:

```sh
python3 design/state-authority-map/scripts/build_map.py
```

The script holds the curated evidence tables. It is not a kernel and
runs no probes; measured claims cite the atlas batch, signature batch
or dataset row that measured them.

## Evidence base

- Spec: `spec/versions/v0.1c.md`, especially wire and contexts
  (section 2), identities and Register (section 3), compound groups
  (section 4), stored/derived bits (section 5), anchors, amendment
  and deference (section 6), units (section 8), refusal codes
  (section 9), conformance end state (section 10), kernel
  (section 13) and views (section 14).
- Native kernel: `kernel/v0.1c/kernel/kernel01c.py` state fields,
  guard order, authority helpers and effects. Kernel field names in
  `state-objects.csv` are this implementation's names, used as
  evidence of state shape, not as affirmed schema.
- Mathematical atlas: `design/mathematical-atlas/` batches 1-3 —
  continuation locality, F/S/O census, quantity conservation,
  refusal coverage and crash/dead sites, grant chains, amend,
  validity, uses, entity contact and replay independence.
- Verb table: `design/verb-table/` draft 128 rows with signatures
  batches 1-3 (c0-95) defined-proposed;
  c96-127 reported-resource signatures still undefined, so transition rows are
  relation/phase/M/D level, not verb level (FND-020).
- Dataset: `design/dataset/` three-layer base — Reader-study
  correctness seed with anchor reversal, workshop/handoffs
  scale/contact shape, gap scenarios expected-not-measured.
- Findings Register: `design/registers/findings.csv`. Every minute
  finding from assembling this map is a row there in the same pass
  (FND-055 to FND-060); no finding lives only in this folder.

## Contents and counts

| File | Rows | What it maps |
|---|---:|---|
| `state-objects.csv` | 19 | log/GENESIS, Register/symbols, kinds, principals, memberships, property register, books, reserved holds, units/steps, grants, items, contexts, anchors/clock, packs/peers, issuers, evidence use, verdicts/warnings, batches/segments/seals, views |
| `transitions.csv` | 87 | 64 relation x phase x M x D rows (`in/is/may/to` x instant/begin/end/sample x pending x direction) plus 23 special transitions: GENESIS, context define/use, bookkeeping, amend, retire, settle, undo, evidence links, compound, batches, seal, refusal journal |
| `invariants.csv` | 24 | identity, Register, derivation, continuation, phase, atomicity, membership, property, quantity, authority, time, context, chain, evidence, views, verdict and replay invariants with status |
| `authority.csv` | 23 | root, record, record-for, ownership, boundary, grant, re-grant, revoke, amend narrow/widen, validity, uses, reach, deference, anchor, anchor reversal, bind, peer, issuer, retire, pull, under, acknowledges |
| `refusal-families.csv` | 47 | 30 native-kernel refusal codes with atlas semantic families, plus 17 spec/wire codes and deference warnings 950-952 |
| `gaps.csv` | 20 | unknown, unprobed or divergent areas with next check and finding rows |

## Headline map

- **State is partitioned only in part.** Books, memberships and the
  property register split into `auth` (enacted) and `obs` (reported)
  partitions. Grants, reserved holds, items, Register, anchors and
  evidence use are single. The observation partition has no balance
  guard by design, fenced by reported-not-owned labelling in views
  (FND-001). Signatures batch 3 measured the leak: reported `may` grant
  appended live globally and reported pending `to` reserve blocks
  enacted posting (FND-051, FND-057).
- **Items are the continuation spine.** Every accepted entry leaves
  an item with kind (genesis, context, bookkeeping, amend, retire,
  pending, inprogress, reading, establishment) and state (live,
  done, settled, undone, retired). Settle, undo, end, retire and
  anchor reversal are transitions on cited items. Compound entries
  are atomic, but native-kernel item state is keyed by entry
  position and overwritten per fact, although links may target
  `pos.fact` (FND-058).
- **Phase and pending decide effect timing.** Instant/end committed
  facts apply relation effects; begin opens in-progress; sample is a
  gauge reading that posts nothing; M=1 opens pending and, for `to`,
  reserves quantity. M=1 D=1 shapes were unreachable in signature
  probes (600/602/601), pending begin cannot be ended (603), and a
  D=1 sample citing an establishment marks it undone in the kernel
  shape (FND-037).
- **Authority is a chain computation, not a stored permission bit.**
  A grant is live only if its live flag stands, uses are nonzero,
  its validity window contains the anchor clock, and every parent
  is live. Effective actions are the intersection along the chain;
  effective limit is the minimum in one unit, and mixed units cover
  nothing. Creation and re-grant attenuation measured sound
  (45/45 chain probes); amend is the weak joint — third-party
  widening, ignored `valid`/c/phase/o fields, exhausted-grant
  resurrection (FND-023). Uses consumption is phase-shaped and
  partly surprising (FND-024); validity is anchor-shaped and
  measured (FND-025).
- **Two spec authority features have no native-kernel state.**
  Grant `reach` (holder/direct/transitive, d-055) is not stored in
  the grant dict and `_holds` checks holder only (FND-056).
  Deference `acknowledge` keeps an act pending in spec, but the
  kernel records warnings 950-952 only, with no pending
  acknowledgement lifecycle; spec guards 700 (workbook validity)
  and 800 (policy) have no native-kernel raise sites (FND-060).
- **Contexts are wire state with a kernel shadow.** Segment-local
  context tables resolve header, values, mask, cadence and recorder
  in the wire reader; the kernel records a context item with empty
  slots and its context branch does not call the guard-rights check
  although spec says a context entry needs the write right
  (FND-059).
- **Refusals are pipeline-ordered and semantically remapped.**
  Semantic families do not follow hundred-families: only 6 of 11
  7xx kernel codes are authority (FND-011). All 30 kernel codes
  were reached in atlas probes; crash shapes and dead/shadowed
  sites remain open dispositions (FND-019, FND-021, FND-022,
  FND-047).
- **Time is anchor state, not entry delta.** The authority clock
  moves only by anchor entries, is monotonic, may be grant-limited
  (715), and reversal rewinds it while the Reader marks dependent
  entries unsupported rather than refusing them retroactively.
  Bind/pin reversal remains open (d-093).

## Gaps

`gaps.csv` is the honest remainder: canonical end-state schema,
context authority, grant reach, compound item keying, deference
lifecycle, 700/800 guards, amend and uses disposition, crash and
dead sites, pending-reverse/sample shapes, membership scope,
reported-partition interactions, outside identity, evidence
repeatability, fixed owner/kind/unit, multi-journal state,
generated replay probes, view composition/hiding, and reported-resource
verb signatures. Each gap names its next check and finding row.
Parked and staged are first-class; a gap row is not a queue.

## Standing

This map adopts nothing. Results bearing on the spec enter the
Backlog or Decisions log only through the owner gate. Minute
findings, unprobed areas and design questions from this pass are
FND-055 to FND-060 in the Findings Register; earlier findings are
cited by bare id where the map places them.
