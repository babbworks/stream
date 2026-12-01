# v0.1b reader authority fix

## Question

Does checking authority on the target (not the holder), together with stricter time rules, close the self-grant bypass found in the published v0.1b reference reader without breaking its vectors?

## What was done

- Fixed an authorization bypass found by automated security review of the published reader (lab `2026-12-01-v0-1b-reference-reader-claude`): O is derived from the holder, so a recorder granting a permission to itself (O = 0) skipped the authority check and could give itself rights over another's book. Granting now always needs authority over what is granted over; joining another's boundary needs that boundary's authority; only the granter, the owner or a root may revoke.
- Time anchors may not go backwards (log error 203); a grant with a validity window is not live until the log knows the time.
- The rule that O flips when the other party records now applies to settlements only (it had blocked legitimate revocations by an owner or root).
- `retire` now requires the subject to match the item it closes and checks authority against that item (a second automated finding: it had checked the new entry's own subject).
- A third round of automated findings, all fixed: an undo or settlement must name the same parties and unit as the entry it cites (a settlement posts the held amount); revoking checks authority against the revoked grant; reversing a transfer needs authority over the book money leaves; only a root may declare an issuer; re-granting needs the grant action (12 or `grant`) and is capped by the parent's remaining uses, limit and validity; `uses` and `valid` are type-checked.
- A fourth round: a reversal authorised by a grant spends one of its uses, and re-granting carves the child's uses out of the parent, so uses can never be multiplied by delegating.
- `experiments/v01b-reader/stream01b/kernel.py`, `tests/test_kernel_full.py` (12 new tests), `README.md`. 40 tests and 24 of 24 vectors pass.

## What was learned

- Deriving O from the holder is right for the meaning of a line, but authority must be checked against the object the act targets, independently of O. The spec's guard for `may` should say so.
