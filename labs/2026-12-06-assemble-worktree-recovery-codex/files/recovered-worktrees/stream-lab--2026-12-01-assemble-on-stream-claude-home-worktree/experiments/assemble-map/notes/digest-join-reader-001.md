# Digest → Join → staged review → Store promotion

## MAKE contract under study

Source: MAKE `f670eb4`, `assembly/pipeline.py` and the Returns Console and
local-pipeline contracts. `receive` verifies the frozen Dispatch and returned
manifest, creates an in-review Digest, and binds the manifest hash. `review`
pins `reviewed_sha256`; acceptance is a separate immutable decision. A
`join_request` is available only after the Digest is accepted and is explicitly
`propose-only`; record-level decisions remain separate. `propose_join` checks
the proposal's Digest, Dispatch and request hash. `release` requires both the
Digest and exact proposal accepted and authorizes a staged-bay destination
only. S1 production promotion has its own plan, review and Store grant; the
current MAKE path does not require J1's optional c80 stage receipt.

The fixture's files, hashes, process events, recorder assurance and service
outcomes are synthetic. The Python v0.1b Reader executes record acceptance,
continuation checks, authority, `ev` links, and Register projection; no MAKE
command, Mach process, cryptographic verifier, or Pack ran.

## Composed Reader path

- c64 CAPTURE receives a return at the intake boundary and names its selected
  worker as `src`. This preserves an asserted source; it does not prove which
  process produced the bytes.
- A nested process lifecycle is recorded separately from the outer Run:
  c98 establishes the owned resource's `underway` property, and c99 cites and
  undoes that same fact. Both are instantaneous facts; c98 XOR c99 = 1, so
  only D changes. A nonzero process exit still earns c99 with `outcome=failed`;
  success/failure is not encoded by the coordinate.
- The event IDs, Run/step/invocation IDs, host/PID, event integrity and
  artifact-to-invocation mapping are in a canonical external correlation
  envelope because v0.1b refuses arbitrary body keys. Its hash is recorded as
  c66 report and c2 identity; c2 `ev.records`-links c66 (F alone changes).
  The envelope carries the c64/c98/c99 record positions and per-file producer
  mapping. A Genero Pack/service guard validates that cross-record predicate;
  the generic Reader does not.
- c2 records the Digest manifest hash. c66 records the same hash as a
  world-side observation with `src`. Both are kept because they have different
  F natures; the name JOURNAL does not turn c66 into c2.
- c10 attests the exact manifest hash by citing c2. This continuation changes
  O only and is accepted under a bounded reviewer c12. A c10 that instead
  cites c66 is refused 601: c66→c10 changes F, which is outside v0.1b's
  continuation bits.
- MAKE's accepted status and reviewed-hash equality gate creation of the
  proposal-only Join request. J1 then records the request hash, proposal hash
  and Store baseline as separate c2 facts. Two c10 claims cite the exact
  proposal and baseline facts. In one atomic batch, root grants c12 authority
  for c80 staging. The Join service records c80 as possible placement in the
  isolated bay; actual production membership remains unchanged.
- S1 builds a separate plan hash, c2 plan fact, c10 reviewer claim and c12
  Store grant for c72. The effect batch records c72 production membership,
  c3 withdrawal of the old Store standing and c2 assertion of the new hash.
  The Reader Register ends at that new hash. The c80 receipt is present in
  this demonstration but is not a prerequisite for S1.

The full natures checked are:

- c2: `frame · sign · fact · self · is · into`
- c3: `frame · sign · fact · self · is · out of`
- c10: `frame · sign · fact · other · is · into`
- c12: `frame · sign · fact · other · may · into`
- c64: `world · sign · fact · self · in · into`
- c66: `world · sign · fact · self · is · into`
- c72: `world · sign · fact · other · in · into`
- c80: `world · sign · possible · self · in · into`

All tested positions retain their six-bit nature. The verb labels do not
change those coordinates.

## Two composition limits found in the Reader

1. **c10 cannot directly continue c66.** The reviewer claim must continue the
   frame-side c2 manifest fact. The c66 world observation is a separate
   record and cannot be the target of that continuation (601). A focused
   follow-up shows c10 may instead carry a separate `ev.records` link to c66
   while continuing c2, because the frame/world polarity and S/R axes fit.
   That structural link does not check hash equality: a mismatched c10 hash
   is accepted, so Pack/service must bind the reviewed hash to its target.
   See `notes/frame-world-records-link-001.md` and
   `traces/frame-world-records-link-001.json`.
2. **c66 cannot `records`-link to c64.** v0.1b `records` requires a
   frame-side entry to point to a world-side entry with the same R and S.
   Both c64 and c66 are world-side, so the polarity is wrong; their R axes
   also differ (`in` versus `is`). The attempted link is refused 610.
   Therefore MAKE/Pack must bind the manifest to the c64 receipt by hashes or
   another domain contract; the generic Reader supplies no direct link
   between these two entries.

The proposal-level links and current-plan checks are also Pack/service rules:
the Reader does not know that a Digest was accepted, that two c10 claims and
one stage c12 form a valid J1 review, or that the c10/c12 batch id encodes the
exact plan hash. MAKE continues to enforce those state transitions in its own
services.

Evidence: `traces/digest-join-reader-001/results.json` and
`digest_join_reader_composition_test.py`; integrated process/Digest/Join pass
`20261204T093551473810Z` (earlier Digest/Join-only pass
`20261204T053936203859Z`). Earlier recorded failures are retained: they showed
the test setup first granted writer access to a different boundary, and then
attempted an unsupported c66→c64 `records` link. Neither is a MAKE runtime
failure.
