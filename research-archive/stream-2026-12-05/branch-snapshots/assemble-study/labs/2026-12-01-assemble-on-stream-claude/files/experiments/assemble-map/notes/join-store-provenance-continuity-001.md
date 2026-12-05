# Join-to-Store provenance continuity

## Status

Candidate Genero composition, checked in the v0.1b Reader as an extension of
`digest-join-reader-001`. MAKE source inspected at `f670eb493f848a8aa4b121b7f294b97a4cc2cc9c`
(`origin/main` locally; key files also fetched from live GitHub `main`). No
MAKE or Stream service implementation changed.

## What the current source carries

1. `services.join.integration.verify_request` checks every result-file hash,
   then selects only role `packet` for Join integration. It requires an
   accepted, hash-bound Digest request.
2. `services.join.stage_packets` copies each packet, records its SHA-256,
   packet/raw paths, source links, and packet-reference-to-generated-record
   IDs in `packet-stage.json`.
3. `services.join.integration.propose` requires the staged packet hashes to
   equal the accepted Digest's packet hashes. Its proposal freezes hashes for
   `packet-stage.json` and the workspace tables, plus exact changed-row writes
   with before/after hashes.
4. `services.join.integration.stage` rechecks those proposal/workspace hashes,
   stages the exact reviewed writes, and receipts the proposal, authorization,
   and output hashes.
5. `assembly.promote.build_plan` binds the exact Join proposal hash and Store
   baseline in the plan. `_promotions` stores proposal hash, plan hash, Digest,
   Dispatch and approval metadata; `_origin` associates each new Store row
   with Join, Digest and Dispatch.

This already gives a content-integrity chain. The missing evidence is the
per-input provenance grade and a direct record of which packet references
produced each Store row. Those details are not fields in the current
`packet-stage.json`/Join proposal schema or `_promotions` row. The Stream log
can anchor the evidence-envelope hash, but the envelope itself must be retained
by the Genero adapter or an immutable artifact store.

## Candidate Genero envelope

The trace composes an external transform envelope containing:

- consumed packet path, hash, role, and grade;
- c98/c99/c64 record positions and the invocation-envelope hash;
- `packet-stage.json` hash and workspace source hashes;
- output file hash and row-level links back to packet references.

Its hash is included in the candidate Join proposal. A c66 report records the
exact proposal hash; a c2 fact asserts the same hash and `ev.records` links c2
to c66 (same nature except F). The reviewer c10 cites that c2. J1's c10/c12
and c80 still authorize only isolated staging. The S1 plan includes the
proposal hash, so its plan hash changes if the transform lineage changes;
current `_promotions` then retains the proposal and plan hashes with the
Digest and Dispatch. The existing c72/c3/c2 operations retain their fixed
header natures and remain separate from proposal review and c12 authority.

The Reader test verified c66/c2 (`66 XOR 2 = 64`), c10 review, J1 stage, and
S1 promotion. Mutating the input grade changes the transform-envelope hash,
the proposal hash, and the Store plan hash. The role-scoped G3 Join guard
passes for the packet and rejects a packet downgraded to G1; the non-consumed
mapping artifact does not enter that operation's threshold.

## Reader constraint found

Run `20261204T095942605561Z` tried to make the c10 reviewer link to the same
c66 proposal report already consumed by c2. v0.1b refused the repeated link
(611). The accepted composition uses c66 → c2 → c10: the frame assertion
records the world report once, and c10 cites the exact c2. The failed run is
preserved; passing run `20261204T100106586615Z` verifies the corrected chain.

## Limits and next question

This is a synthetic target contract, not a deployed provenance feature. The
actual services already bind packet and workspace bytes, but they do not assign
G0–G4, write the transform envelope, or record row-level source grades in
Store. Next determine how a later Publish operation should inherit the
artifact/row provenance vector and whether the current Publish receipt retains
the exact Store/Join lineage or only the rendered artifact hashes. Keep Reader
product architecture deferred.
