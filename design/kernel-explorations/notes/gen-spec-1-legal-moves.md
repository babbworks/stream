# Gen-spec examination 1 — legal-moves-only, formally

Research guidance, never normative. Owner-queued 2026-12-12.
Categories: gen-spec faithful to v0.1c geometry; free-spec departs
from generative unfolding 128. Related: KEX-Q003, KEX-Q004.

## Claim

Legality is a total function of (board path, position c, phase,
board state). A move either exists from that state or it does not;
illegal moves are named by typed-absence class. Refusal is the
report of non-existence, not a post-hoc guard failure.

## Formal shape

- State: fold of accepted moves on a board. No other state.
- Move: (c, phase, roles, quantity?, citation?) claimed by sender.
- Legal(state, move) iff all hold:
  1. Address computes: stored F/S/O equals derived (else 500 class).
  2. Roles present for the position's signature (else absent-role,
     704 class — all phases incl. sample 00).
  3. Phase sequence legal from cited item's lifecycle: sample 00
     gauge, begin 10, end 01, instant 11; end without begin, sample
     undoing, cross-frame undo are non-moves (603/601 classes).
  4. Authority: live grant covers actor, scope, uses remaining;
     exhausted/expired/revoked grant = move does not exist.
  5. Stratum: move stays on its board; crossing only by PROMOTE
     with same s/o/k once (fence classes).
  6. Conservation: quantity moves balance per book per unit;
     insufficient balance, one-place violation = non-move.
  7. Amend re-runs creation guards; exhausted/closed items have no
     amend/resume move (no resurrection).
- Typed absence names which clause failed; classes incomparable,
  no bottom, no default repair.

## Test against findings

- Crash shapes (absent-role KeyError x3): dissolved — clause 2
  checked before any guard/effect; crash is unrepresentable.
- Frame fence leaks (reported grant/reserve governing enacted):
  clause 5 makes reported authority a different board's move;
  leak requires a PROMOTE that does not exist in the log.
- Phase pairing defects (state/effect split, 3,392 probes):
  clause 3 two-axis lifecycle; illegal sequences are non-moves.
- Amend resurrection, uses-exhaustion, validity windows: clauses
  4 and 7.
- Wire shadowing/unformable codes: decode layer, separate from
  legality; unformable (124/122/125) vs kernel-refused (601/602/703).

## Verdict

Not vocabulary. Alpha/beta-one refuse after the fact per guard;
legal-moves-only makes the guard set one total legality function,
enumerable per state, which is what lets sender and receiver both
hold the fold and agree on the next legal signifiers — the two-byte
case. Settling test: implement Legal() over dataset tiers and the
52 vectors; every historical refusal must map to exactly one clause,
every acceptance to all clauses. Unrun.
