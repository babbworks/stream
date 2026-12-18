# 32 secondary positions — staged amendment, 2026-12-18

Local staged only. Nothing pushed. Adopted gen-spec-2 amended in
place (dated amendment, §2.8), not a separate version.

## Law in plain terms
- 96 positions initiable. 32 M=1,D=1 secondary-reachable.
- Direct initiation refuses 600 clause 3.
- Secondary act: generic act/begin/end, data.secondary_cite =
  digest of live pending antecedent c-1 (same F/S/O/R, M=1,D=0),
  listed in cites, same board/stratum, roles s/o/k match, m per
  relation (is equal, may not widen, to quantity <= pending).
- Phase: enacted instant closes+consumes; enacted begin claims+
  opens secondary interval; enacted end completes it; end without
  secondary begin 603. Sample/reported/projected record-only,
  clauses 1-7 only, no consumption/effect/grant use.
- Single-use enacted: reuse 602; wrong pair/roles 601;
  unresolved 603; no cite 600; duplicate 611 unchanged.
- Authority clause 10: live grant naming verb or OPEN; standing
  antecedent actor/owner/grant holder; no bypass.
- Effect by relation closes pending situation only: in ends
  pending membership situation (no admit/remove), is ends pending
  assertion, may ends permission situation and revokes named
  target_grant under revoke standing, to releases pending
  quantity (remainder recorded), posts no books.

## Evidence
- Kernel + second implementation implemented.
- Tests: 180 OK (176 prior + 4 secondary; all 32 positive,
  direct-refusal, single-use/record-only).
- Vectors: conformance/secondary32-vectors.jsonl, 96 rows.
- Phase2: matrix 9,720/9,720, omission 278/278, probes 27/27,
  interleavings 32,768 + 2,000 seeded clean, mutants 12/12.
- Phase3 independent: 55,000/55,000 agree. Sequential:
  61,228/61,500 (99.56%), 272 cascade divergences (pre-existing).
- Declared break SEC-01 in conformance/declared-breaks.csv.

## Staged files to land (owner watching)
See UPDATES.md for spec/FREEZE/README/manifest/census/statements/
declared-breaks/conformance README. Plus kernel:
stream_kernel/kernel.py, second_kernel.py, tests/test_secondary32.py
(+ updated test_kernel.py/test_f1f6.py), conformance vectors,
audit runners/results. Regenerate pack MANIFEST at landing;
assign statement IDs in main tracker; confirm spec rename
gen-spec-2-frozen-candidate.md -> gen-spec-2.md in repo.

## Owner choices remaining
1. Land staged amendment + kernel to repo/pack (watching) or hold.
2. Spec filename rename in repo, yes/no.
3. Statement IDs/tracker entry at landing.
