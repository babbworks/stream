# A-067 — O working decision and coordinate coverage reconciliation

## Question

What do the archived O/F/S probes establish after the A-065 ledger was written, and what is the exact remaining step-9 coverage?

## Source findings

1. `o-rule-accepted-001.md` records an owner decision accepting the per-act O rule as the **working O function**, not as a spec adoption. It defines O-relevant principal per act against the owner boundary, including a legs-crossing rule for TO and beneficiary for MAY. The note explicitly says correctness is not proved.
2. `derive-function-o-64pair-results-001.md` reports 64/64 constructed `(R,D,M,phase)` self/other pairs with different consequences: 52 strong state/authority results and 12 weaker record-side results. It also reports only 16/64 distinct `(F,S,M,R,D)` coordinate pairs, each represented at four phases. It expressly says step 9 is not established for the full coordinate grid; 48 coordinate pairs remain.
3. The archived B probe results say Architecture B remains a leaning, not a decision. The strict honest run recovered 0/75; the H-prime control recovered 6/75; a verb-keyed ceiling recovered 15/75 while refusing 60/75, all on O. The ceiling is not evidence for honest B because it uses verb-keyed tables. The follow-on design note argues the old corpus must be rebuilt with missing roles/fields; that is a proposal, not test evidence that the redesign works.
4. The older per-act O result and later owner directions have limits: all 128 constructed entries use a root actor; the IN consequence model differs from the reader guard; TO nonposting cases use record-side as their consequence; M=1/end is under-specified; and the test's consequence rules are authored with the O rule, not an independent oracle.

## Coverage calculation

The target coordinate pairs are all values of `(F,S,M,R,D)`, giving `2×2×2×4×2=64`. For each, O=0 and O=1 differ by eight in the candidate coordinate formula. Phase is outside the coordinate and has four values, so a phase-expanded discriminator contains 256 coordinate/phase pairs (512 individual O-side entries).

The archived result CSV contains 128 entries. Grouping by `(exp_F, exp_S, M, R, D, phase)` and requiring both O values produces 64 passing coordinate/phase pairs covering 16 distinct coordinates. The generated coverage file enumerates all 256 targets: 64 prior probe cases and 192 unrepresented cases (48 distinct coordinate pairs × four phases). The coordinate arithmetic is mechanical; semantic witnesses for the missing combinations are not supplied by this enumeration.

## Decision and implications

- Update the status: O has a working owner decision; full semantic correctness and spec adoption remain open.
- Preserve step 9's source grade as promising for the complete 64-coordinate claim. The archived probe supports 64/64 of its own `(R,D,M,phase)` construction grid and only 16/64 of the derivation's coordinate pairs.
- Do not label the generated 48 missing pairs as failures or passes. F/S are coupled to R in the prior templates; the source does not provide a validated witness crosswalk for all combinations. The entry grammar/F/S derivation and independent consequence oracles are prerequisites.
- Keep Architecture B as owner-leaning, not selected. Its old-corpus probe results establish missing-input gaps under those tested formulations; they do not prove a redesigned corpus or architecture impossible.

## Next research

For each missing `(F,S,R)` combination, identify a domain-valid fact kind and anchor-relation whose typed meanings independently yield that F/S pair, while holding M/R/D and the O pair structure fixed. Then execute all four phase variants under the same explicit state/evidence fixture; separate derived coordinate checks from a consequence oracle; record any cell that cannot be meaningfully constructed as invalid/open rather than filling it. Resolve the competing S sources (effect class keyed by act versus kind definition/conserved-unit property) before claiming any generated witness satisfies Architecture B.

## Files and limits

`experiments/context_probe/build_o_coordinate_coverage.py` reads the archived 64-pair results as evidence and emits `experiments/context_probe/o_step9_coordinate_coverage.csv`. It does not rerun the archived probe. This is a coverage inventory, not an implementation or conformance test. The archive is preserved research, and owner decisions stated there are reported with their recorded scope.

The first generator invocation failed with `FileNotFoundError` because its archive root was resolved one parent too low (`.../experiments/research-archive/...`). No output file was produced. The root path was corrected to the worktree root; the failed lookup is retained in the A-067 audit log.
