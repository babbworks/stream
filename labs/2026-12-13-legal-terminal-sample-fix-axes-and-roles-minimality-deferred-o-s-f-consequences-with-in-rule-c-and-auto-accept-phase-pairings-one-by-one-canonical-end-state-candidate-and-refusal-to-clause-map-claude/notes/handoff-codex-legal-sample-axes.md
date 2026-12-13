# Handoff for the wire-pricing lane (facts, parameters, divergences, file references)

Facts for the driver to route; not instructions. Registration is not adoption; nothing here is adopted.

## Facts

- 32 of the 128 positions (M=1, D=1) are dead; the 96 live ones show only 17 distinct behaviours at one act and 30 with a follow-up (undo or settlement, and a repeated placement). A format that gives every position its own code prices distinctions the tested behaviour does not use; the extra distinctions rest on deferred consequences (settlement for `is` and `to`, in-rule C consent) and on the laws.
- The candidate end-state serialisation splits history (grows only) from effect (moves). Hashing them separately lets a conformance check say which part differs; an effect digest is the instrument for "a sample posts nothing".
- Init sketch (`design/init-sketch/stream.c`) gives one refusal code per clause; v0.1c shares 601, 603 and 703 across clauses (47%, 77%, 39% on the sketch's clause), so a typed-refusal wire table needs those split or a clause field.
- Refusal codes: 40; 16 map to one Legal() clause, 4 split, 9 are never judged by Legal(), 11 never replayed (wire codes 110, 120 to 128, and 710). A wire refusal table cannot yet be checked against Legal() for those.

## Parameters

- An end-state record needs, in the effect section, only NON-LIVE item states (live is the default), balances and reserves that are non-zero, membership, registry values (a withdrawn value distinct from absent), the clock, and per grant its actions, limit, uses, validity and liveness.
- Auto-acceptance as an ordinary standing `may` grant over the member: scope is (holder, member, named act cells, uses); a pending admission needs BOTH the pending cell and the settling cell named; revocation leaves completed admissions and removes pending ones. Counterparty, kind, expiry of a request and rate limit are not expressible.

## Divergences recorded (declared, undeclared, v0.1c bug candidate)

- Declared breaks 822 to 774 with the terminal-sample fix; 32 undeclared (v0.1c refuses 602 on a sample reading alpha allows; proposed row 8.3-r5b).
- 50 accepted samples (M=0) change effect state (pending settled; one grant use): v0.1c bug candidates (proposed row 8.3-r4b).
- Legal() was looser than the phase laws on 124 probes in five coordinates (pending sample 64, begin-settlement of a pending 16, reversal interval 44); the reversal interval is not in the laws.

## Not evidence

- No beta-two layout used or invented. The init sketch and the fuse decisions were not read. The behaviour battery is coarse and cannot see deferred consequences.

## File references (in this lab, `files/experiments/legal-sample-axes/`)

`sample_fix.py`, `end_state_v2.py`, `coords_one_by_one.py`, `refusal_map.py` and `refusal-to-clause.csv`, `axes_minimal.py`, `deferred.py`, `legal_core.py` (SAMPLE_ON_TERMINAL, STRICT_COORDINATES, PROPOSE_R5B), `legal-sample-axes-results.json`; `notes/proposed-register-rows.csv`.
