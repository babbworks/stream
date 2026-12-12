# MAY direction, phase, and grant-validity audit

## Question and status

How do MAY's issue/restrict/consume/revoke operations combine with the separate instant/begin/end/sample phase axis and a grant's validity interval? This audit maps the candidate meanings and their mismatches; it does not select a rule.

## Source evidence

- Plan 12 §4 defines MAY `into` as grant and `out` as revoke a named grant, with delegability, scope, expiry, root path, no implicit transitivity, and explicit descendant behavior after revocation. Its §4.1 keeps phase separate from modality and requires all direction/modality/phase combinations to be specified.
- Plan 12 BKL-03 represents each grant with `valid_from`, `valid_until`, delegation depth, and parent grant; expiry and revocation descendants require replay-deterministic rules.
- Candidate seed 15 §§8.7–8.8 issues a one-use grant without silently supplying expiration/delegation rules, then consumes the exact grant occurrence as part of an authorized move. Its guard is evaluated on the pre-state; the new grant cannot authorize its own use.
- Note 19 §4 calls MAY operations “issue, restrict, consume or revoke” and distinguishes future effective time from hypothetical modality. This is broader than the single `into=grant/out=revoke` signature in plan 12 and the protected-move consumption example.
- Current v1 authority docs use instant GRANT/REVOKE entries, not the unfolding MAY relation/phase cross-product. That is a different generation and cannot fill the candidate table directly.

## Direction × phase cross-product

| Direction | Phase | Source-backed candidate | Open semantic question |
|---|---|---|---|
| into | instant | Issue/grant a named capability. | Is the grant effective at the entry's effective time, at its append position, or via a separate validity start? What is the exact issuance identity? |
| out | instant | Revoke a named grant (plan 12); consume/restrict may be additional MAY effects (note 19 / seed 15). | Is this one operation with policy-selected modes, or several distinct typed effects? Does consumption differ from revocation in descendant handling and replay state? |
| into | begin | No direct rule. | Does phase begin start a grant's validity interval, start a durative act of granting, or record a grant with a start boundary? |
| out | begin | No direct rule. | What is the meaning of beginning a revoke/restriction/consumption operation? |
| into | end | No direct rule. | Does a grant become effective at the end of a durative issuance, or does this close another interval? |
| out | end | No direct rule. | Does end mark the effective revocation boundary, or completion of a durative operation? |
| into | sample | No direct rule. | Is this an observation of a capability's active state, or a state-changing grant event? |
| out | sample | No direct rule. | Is this an observed revocation/restriction, a sampled capability state, or invalid? |

As with IN, the listed cases are the relation × direction × phase cells before crossing actual/possible modality. The candidate matrix currently marks non-instant MAY cells unsupported/open; its no-state-change behavior is a probe placeholder, not a final kernel refusal contract.

## Do not conflate three time/operation concepts

1. **Log position:** when a record is ordered and which prior state its authorization guard reads.
2. **Phase:** the entry's temporal shape as defined by the selected profile/operator semantics.
3. **Grant validity:** the authority interval (`valid_from`, `valid_until`, expiry) during which the capability can be exercised.

The sources do not state that phase begin/end encodes grant validity. A grant issued instantaneously may carry a future validity window; a begin/end record may instead describe a durative administrative act. The same timestamp cannot be assumed to answer all three questions. This distinction also matters for possible-mode grants: the matrix places them only in planning state, so they must not authorize an actual operation unless a later explicit transition realizes them.

## Mismatches and evidence limits

- Plan 12's binary direction signature (`into=grant`, `out=revoke`) is narrower than note 19's issue/restrict/consume/revoke vocabulary.
- Seed 15's consumed grant occurrence is retired by the protected move action; the source does not say that consumption is encoded as a general `MAY out` event.
- BKL-03 gives a validity tuple but leaves endpoint inclusivity, clock basis, expiry processing, and interaction with revoke/consume open.
- A grant can be used for a future-effective action or be merely possible; sources require those notions to remain distinct but do not completely specify their cross-product.
- No source reviewed here defines general MAY begin/end/sample effects, a canonical reference payload for the named grant, or an independent expected-state vector for all these cells.

## Decision record

- **Decision:** Preserve MAY direction, phase, and grant validity as separate axes/concepts in the audit and Stage A table.
- **Decision:** Keep non-instant cells open/unsupported; keep instant grant/revoke cells candidate pending effect subtype, validity, root path, and refusal details.
- **Not decided:** Whether consume/restrict are MAY direction modes, whether validity is represented by phase or grant fields, any endpoint convention, sample semantics, or possible-mode realization.
- **Reason:** The candidate sources have different scopes, and the current signature does not reconcile all source-named capability effects.
- **Confidence:** High that these contracts are not jointly frozen in the reviewed sources; no claim that no owner-authored decision exists elsewhere.
- **Next work:** Add the candidate effect distinctions and open cells to the machine-readable operator matrix, then produce owner-reviewable cases for grant issuance, future validity, expiration, exact revocation, consumption, delegation, descendant revocation, and possible-to-actual realization. Do not mark cases normative before policy selection.

## Sources

- `docs/creation/review/12-codeable-unfolding-kernel-plan.md` §§4–4.1 and BKL-03.
- `docs/creation/review/15-candidate-seed-language-and-activation.md` §§8.7–8.8, 11–13.
- `docs/creation/review/19-generative-world-model-and-matrix.md` §§3–6.
- `design/stream/authority-and-packs.md` §§authority, Register, and open questions.
- Current lab `experiments/context_probe/operator_matrix.csv` and `notes/initial-authority-dependency-audit.md`.
