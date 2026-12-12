# Gen-spec examination 2 — variant boards and homomorphism

Research guidance, never normative. Owner-queued 2026-12-12.
Related: KEX-Q005, KEX-Q001, KEX-Q002, stream-irl.

## Rule

An opening move may declare a variant board only with a homomorphism
h from variant positions/moves to base 128/512 preserving:
composition (legal sequences map to legal sequences), conservation
(quantities balance in image), refusal (illegal variant move maps to
illegal or unformable base move, never silently legal), phase
(sample/begin/end/instant preserved), strata (no crossing in image
without PROMOTE).

Parent reads child at base resolution: lossy, coherent. Variant
without h is a fork; contact moves refuse.

## Constructed example (manufacturing cell)

Variant positions: cell states idle/setup/running/hold/scrap/rework
as declared kinds over base resource cube. h maps setup->begin
reserve, running->begin use, hold->sample with reserve held,
scrap->end with quantity to scrap book, rework->amend re-running
creation guards. Forbidden marking (two jobs one machine) maps to
one-place violation in image: illegal in both. Quality hold maps to
suspension (examination 3), not closure.

## Fork example

Variant inventing a position meaning "probably shipped" with no
base image, or mapping projected shipment to enacted transfer.
h fails strata preservation; contact refuses; goods cannot leave
the fork into base books. This is fragmentation refused at contact,
not punished after.

## F-bit question (open)

Strata as boards: F currently splits enacted/reported inside c;
projected cannot fit one bit. Options: (a) stratum to board path
like phase, F re-derived or freed; (b) F stays, projected board-
level only. Mechanical test on fence vectors decides; unrun.
Variant homomorphism must state which option it assumes.

## Settling tests

Construct h for one real sector process with practitioner (KEX-Q002
gate); prove preservation on generated sequences; fork-refusal
vectors. Unrun; no pilot named yet.
