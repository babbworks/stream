# F1/F2 + F-bit test design (driver lane, 2026-12-13)
Proposal only, nothing adopted. Main db4794c.

## F1 centre vs annotation
Question: does initiation as opening move (child board, purpose/horizon/pace)
change verdicts/outcomes vs purpose as annotation on alpha entries?
Corpus: construct 3 sector scenarios (manufacturing cell, research dispatch,
money settlement) each 50-100 acts, spawning, suspension, closure, contact.
Encode A gen-spec-1 initiation-centre, B alpha + purpose annotation fields.
Measure: verdict divergences, entries to same outcome, bytes (Codex pricing),
author steps, illegal shapes representable in B but refused in A and vice versa.
Settling: if A refuses >=1 material illegal shape B accepts, or saves
>=20% entries/bytes at equal verdicts, centre earns. If annotation matches
everywhere cheaper, centre is vocabulary.

## F2 spawning/pace/horizon load
Question: do horizon/pace do work or decorate?
Same corpus, ablate horizon, pace, reason relation one at a time.
Measure verdict changes: suspend-while-consuming expiry, pace-mismatch
buffer/sample/gate, closure-as-offer propagation.
Settling: each field must change >=1 verdict in realistic scenario or be
demoted to annotation. No field survives on elegance.

## F-bit redundancy under strata-as-boards
Variants: F stored+checked (500), F derived from board/stratum, F dropped.
Over corpora + phase probes: verdict divergences, O-style consequence count,
checks per act, bytes, attack: cross-stratum act with forged F.
Settling: if derived matches stored everywhere and forged-F attack refused
by stratum clause, F is redundant cache, keep only as transmission check.
If divergence exists, F earns bit, name positions.

## Execution split
Claude: F-bit variants in Legal() lab after in-rule return.
Codex: F1/F2 byte/entry pricing over constructed corpus after wire-sequence.
Muse: corpus scenarios + reconciliation, decision card to owner.
