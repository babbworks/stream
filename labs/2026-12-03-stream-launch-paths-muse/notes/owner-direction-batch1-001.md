# Owner direction — Batch 1, first two elements (2026-12-03)

Owner reviewed the top of the Batch 1 findings (V-A1, V-A2 and the start
of the names discussion) and directed the following. The rest of Batch 1
(V-A3 down to X-CS-3/F44) has NOT been reviewed yet; when each point is
visited individually in depth, the findings are to be restated and
expanded there.

## 1. The 500 EUR at GENESIS — rejected as not universal enough

The arbitrary `500.00 EUR` intake that funds the test logs is not
universal enough. What is load-bearing and what is arbitrary (per the
Batch 1 analysis the owner was reacting to): the amount must sit in the
range the tests force — at least the largest accepted movement (T01,
120.00) and below the overdraw test (T02, 600.00) — so any value in
[120, 600) behaves identically; EUR itself is fully arbitrary, and the
specific choice of 500 inside the range is arbitrary.

Open questions for the owner: parameterise the fixture (unit + amount as
fixture parameters, default documented with its constraint) and change
the default unit to a neutral one (proposed `unit:u`, amounts unchanged —
the test logic is untouched, T1 regenerates mechanically); or seed
initial balances in GENESIS instead (a spec change, no funding line at
all). The parameterised-fixture route is the minimal universal fix; the
GENESIS-seeding route is the deep alternative.

## 2. Design 3 for V-A1 — sensible

Design 3 (name a spec-defined profile: GENESIS keeps a placeholder, but
the profile is defined in the spec or in build-specs.md moved onto main)
is sensible. It depends on the build-specs home question (F44): the
profile definition needs a canonical home, and build-specs.md has none
today.

## 3. Dense, simplified, standardised naming — requested

The `"<starter-profile>"` placeholder prompted the question: can elements
be named more densely, in a standardised way, across the code? The
owner's examples: the start of things could be a letter or a symbol;
profile could be `"pr"` or something similarly dense; or go further into
bitpacking in these instructions as well, so instructions, hex codes and
the rest almost collapse and simplify processing. This touches V-A2 (the
fixture is where the verbose naming concentrates) and Track B (the dense
instruction word).

Observations for the design (not decided): the entry objects are already
dense (single-letter keys D, M, R, k, m, o, s); the GENESIS object and
the fixture/placeholder names are the verbose outliers — densifying them
brings the vector file into the same style. A dense scheme needs a single
canonical token table (a legend) so a token means the same thing
everywhere and collisions are caught by construction; `"c"` is already
taken by the verb code, so a genesis token cannot be `"c"`. The deep
version — dense keys in the canonical JSON wire bodies, bitpacked
instructions — is a spec change (reader, writer, T1, packs) and is a
separate decision from the fixture-layer version.

Open questions for the owner: scope — fixture/placeholder layer only
(cheap, contained in the vector-format work) or wire-deep (spec round)?
And the actual tokens (`"pr"` for profile is the owner's suggestion;
genesis token undecided).
