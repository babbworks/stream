# IN direction × phase cross-product audit

## Question and status

Do the candidate relation-direction rules and separate phase axis jointly define the meaning of all eight `IN × direction × phase` combinations? This source audit localizes the gap; it does not declare any combination valid or invalid.

## Source evidence

- Plan 12 §4 says the relation family chooses the operation and the direction bit is interpreted by family. Its IN candidate maps `into` to open membership and `out` to close a matching membership.
- Plan 12 §4.1 separately defines phase as temporal shape (`instant/begin/end/sample`), with sample a point observation in an ongoing series. It explicitly requires a legality matrix for every `relation × direction × modality × phase` combination, or neutral semantics for uncommon cells.
- Note 19 §§5–6 states that direction (`into/out`) is part of the 128-position coordinate while two phase bits sit beside that coordinate. Its family labels repeat IN+ as establish/open and IN− as close. That establishes separate axes, not the operation for their cross-product.
- `design/stream/verbs-and-phases.md` says phase distinguishes beginning/ending an act from instant lifecycle claims, such as ATTEND begin/end versus FINISH. This is a v1 verb model and does not define IN-direction semantics for the newer candidate operator.
- The Bundy interval sources support begin/end pairing for a time-spanning lens method. They do not establish that `IN into/out` should be paired or composed with begin/end in the unfolding kernel.

## Matrix: no general-IN oracle in reviewed sources

| Direction | Phase | Explicit candidate text | Unresolved cross-product question |
|---|---|---|---|
| into | instant | Opens membership | Is this an instantaneous opening event with membership active thereafter, and what effective-time rule applies? |
| out | instant | Closes a matching membership | Is this a point event closing an existing interval at the event time, and which exact opening is targeted? |
| into | begin | No specific rule | Does begin qualify the open-membership action, open a duration of an action that changes membership, or have another meaning? |
| out | begin | No specific rule | What operation can be beginning while its direction says close? |
| into | end | No specific rule | Does an ending-phase entry open membership, end a prior action, or refuse as incompatible? |
| out | end | No specific rule | Is close applied at the end of a close action, or does end denote the membership's end boundary? |
| into | sample | No specific rule | Is this a membership observation/sample or a state-changing opening carrying sample phase? |
| out | sample | No specific rule | Is this a membership observation, a sampled closure, or invalid? |

These questions intentionally avoid inferring validity from the glyph alone. The `instant` pair has candidate directional behavior in plan 12, but effective-time, occurrence matching, and the modality projection still need exact rules for a conformance oracle.

## Consequences for current evidence

1. The earlier six membership vectors cover lifecycle/query topics, not the full direction × phase matrix. They must not be presented as coverage of Stage A.
2. The current operator matrix's 48 non-instant cells being open/unsupported is consistent with the source gap. Even a “candidate instant” label does not itself freeze all operand, time, and refusal details.
3. Reusing Bundy begin/end pairing for IN would be a candidate mapping across design layers. It needs explicit rules for how phase selects the interval boundary, how direction changes state, and whether a `cites` target is encoded in the canonical fact or supplied by a profile.
4. A complete table must also cross actual/possible modality, and explain how sample evidence is represented without silently converting a membership observation into a state mutation.

## Decision record

- **Decision:** Keep direction and phase as independent axes; do not collapse IN+/IN− into begin/end.
- **Decision:** Treat all non-instant IN direction × phase semantics as open until an explicit table or profile defines them. Treat instant cells as candidate, not frozen.
- **Not decided:** Validity of any of the eight cells; interval endpoints; relation to Bundy cites pairing; actual/possible effects; sample semantics.
- **Reason:** Sources explicitly require the cross-product legality table and separately define direction and phase, but no reviewed source supplies these eight IN mappings.
- **Confidence:** High that plan 12's own acceptance gate requires more definition; no claim that no other project file or owner decision could already contain it.
- **Next evidence:** Cross-check all coordinate/phase ledgers and the original relation calculator for an existing binding. If absent, add the eight IN × direction × phase rows to the machine-readable Stage A workbook with explicit open/unsupported state, then request or formulate owner-reviewable semantic alternatives.

## Sources

- `docs/creation/review/12-codeable-unfolding-kernel-plan.md` §§4–4.1, 9.
- `docs/creation/review/19-generative-world-model-and-matrix.md` §§5–6.
- `design/stream/verbs-and-phases.md` §§“Why the phase earned its own dimension” and “Open questions”.
- Bundy lab interval identity and pairing sources, scoped as a separate lens method.

## Cross-check of the current matrix and master ledger (2026-12-06)

The current lab's `operator_matrix.csv` confirms the proposed status split specifically for IN: four `candidate-instant-default` cells (into/out × actual/possible) and twelve `unsupported-open` cells (into/out × actual/possible × begin/end/sample). The instant rows remain provisional with domain guards, evidence, time, matching, and refusal details open. The 12 non-instant rows explicitly keep state unchanged in this probe; that is a probe placeholder for unsupported behavior, not a selected kernel refusal contract.

The current `candidate_cell_coverage.csv` reports legacy position hits for some IN cells. The actual `IN into begin/end` hits are old corpus rows whose example verbs are `ACT`; the row-level audit says their relation/context values come from legacy verb/phase position lookup and that no context derivation consumes typed operands. They show that positions were assigned in that model, not that the candidate operator means “open membership at begin” or any other IN rule. The legacy instant hits similarly include `OPEN` and `COMMIT` position labels while their main signatures are incomplete. Position occupancy is not a semantic oracle.

The saved master ledger cross-check found:

- `Relation calculator` is a crossing/reference binary witness with an explicitly interpretive mapping to relation labels and no permission/transfer derivation. It does not encode phase or define IN lifecycle cells.
- `Derivation 0-13` counts four phase combinations and states they are independent of coordinate `c` in the current model, while unique derivation from re-entry is unestablished.
- `Verb candidates` contains candidate `INVITE` and `JOIN` interpretations at IN/into positions, explicitly marked not adopted. Their descriptions distinguish an invitation from accepted membership in one candidate context, but do not define their phase combinations.
- The handoff's saved XLSX has the same nonblank cell content as its ODS counterpart for the captured snapshot (A-039), so this cross-check is against that audited snapshot, not a live synchronized workbook.

**Refined result:** the master workbook reinforces that phase is an independent axis and offers candidate IN/into interpretations, but does not close the direction × phase gap. The legacy corpus provides position assignments only. The current lab matrix accurately labels non-instant cells open, and its instant cells remain candidate defaults rather than frozen semantics.
