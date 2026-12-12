# A-097 — Possible-mode IN membership review vectors

## Question and source basis

What does the candidate IN family do when crossed with possible modality, and can a planned membership or future-effective actual membership affect actual membership/authority?

Plan 12 §4.1 says factual claims enter the actual-state projection while possible claims enter planning/forecast state and do not silently change actual balances or authority. The candidate Plan 12 §4 direction mapping says IN into opens membership and IN out closes a matching membership. Note 19 §7 keeps future-effective actual records distinct from possible claims. Note 16's protected-move example checks a named live membership occurrence. The current matrix marks both possible-IN instant cells as candidate defaults, but does not supply family-specific actual/possible vectors or a realization rule.

## Vectors and findings

The five row-level cases are in experiments/context_probe/in_possible_mode_vectors.csv:

1. A possible IN-into may be represented in planning state while actual membership remains absent.
2. A possible IN-out may plan a closure of a named live occurrence while leaving that actual occurrence live.
3. A possible close without an exact target has no selected refusal/unknown oracle.
4. A protected action requiring a live actual membership cannot rely on a possible-only occurrence under the candidate separation rule and Note 16 guard.
5. An actual membership with a future effective time remains actual modality; whether it is currently active before that time is a separate unresolved time-projection rule.

## Decisions and open work

**Decision:** Keep modality and effective time as separate axes. Possible-mode membership does not mutate actual membership or authority. Preserve exact-target behavior and possible-to-actual realization as open policy.

**Not decided:** Whether possible IN-out requires an actual live occurrence or a planned occurrence; whether its planning effect is a close, an alternative world, or a forecast; missing-target outcome; planning namespace; realization/approval transition; clock and endpoint rules for actual future-effective membership.

These are review vectors, not normative semantics or executable conformance. They supply candidate expected projection distinctions where the source gives them and explicitly leave open outcomes unresolved. IN and MAY remain unimplemented in the candidate transition probes; Stage A remains partial.

## Validation and limits

Parsed five unique vector IDs and verified that each row states both an actual-projection outcome and an unresolved/evidence grade. Cross-checked Plan 12 §4.1, Note 19 §7, Note 16's live-membership guard and the two possible-IN instant matrix cells. No tests or readers were run.
