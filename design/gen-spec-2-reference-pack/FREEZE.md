# Freeze / adoption record — gen-spec-2 reference pack v2026-12-18, amended 2026-12-18 (secondary-reachable)

Status: **ADOPTED by Morgen, 2026-12-18, as amended 2026-12-18
(secondary-reachable).** Morgen adopted the frozen
version for Assembly/Codex design and as the gen-spec-2 constitution;
the dated amendment amends that same gen-spec-2 in place (spec §2.8),
it is not a separate version. No push was made as part of this
adoption/amendment record; any repo push is a separate step while
Morgen is watching. This staged pack copy has not replaced the
original pack or repo files.

Adopted spec as amended: `spec/gen-spec-2.md`, **1,596 lines**,
SHA-256 `f28e99225fbb25204a5960a39fb8066322f2742609204b7bbc0399c9e014cdab`.
Pre-amendment adopted spec: `spec/gen-spec-2-frozen-candidate.md`,
1,340 lines, SHA-256
`e413ed955484d6c42d0ba86cb311c7b64eb73af6397e7d1fc0424b22049850e4`;
the amendment is a declared break against it (declared-breaks
SEC-01, spec §15). Appendix B canonical table hash as amended:
`9c68d02c1add031c877b5beb35655cb4e0632921589d7e9b9ccdfb002c006e99`
(reachability `cont-only` -> `secondary` on the 32 M=1,D=1 rows
only; census CSV updated in step).
The pre-adoption frozen candidate Morgen tapped on was 1,339 lines,
SHA-256 `000284f43ff6233ee5e8d1b9e26d2e689424374a099ecabb70d7bd56e8a6ff97`;
the adopted file differs by the adoption status/header record and
Appendix A/§17 status wording only. Appendix B Verb Table/signature
census and the refusal-code table are inside the adopted spec.
Hashes for every pack file are in `MANIFEST.sha256`.

Evidence at adoption:
- Decisions Q1–Q57, F1–F6, and G1–G3 applied in the adopted text.
- Phase 1: purpose vector 173/173 modelled, 52/52 full, under
  adapter stipulations S1–S7; KG04 declared break.
- Phase 2 exit met: matrix 9,720/9,720 verdict+code, omission
  278/278, probes 27/27, interleavings 32,768 exhaustive plus
  2,000 seeded clean, mutants 12/12.
- Phase 3 exit met on the independent primary metric: second
  implementation from spec text, 55,000 entries, agree 100.00%,
  divergent 0. Census references resolve; Q1–Q57 traced.
- Reference kernel: 176 tests OK; mutant sets killed as recorded
  in `audit/rerun-G1G3-README.md`.

Named residual waivers / open items at adoption (Q20/Q29: named item,
reason, revisit; a waiver is not an evidence pass and waives no
other gate):
1. **Vector F4 declared break** — old ported vectors replay purpose
   127/173; all 46 misses are F4 admitted-boundary refusals (702)
   because the vectors carry no ADMIT facts. Revisit: add ADMIT-bearing
   vectors or rewrite the corpus under a new hash; do not tune an
   adapter to invent admission facts.
2. **Sequential cascade** — sequential differential run agrees
   99.56% with 272 cascade divergences; not the Phase 3 exit metric.
   Revisit when sequential/stateful conformance is claimed.
3. **Clause identity** — both-refused clause-mapped agreement is
   85.2%; verdict equivalence is exact on the independent run, clause
   identity is not. Revisit before claiming verdict+clause equivalence
   across implementations generally.
4. **Centre pilot** — horizon+reason kernel standing is Q3/Q51 law;
   empirical discrimination remains synthetic/lab evidence. Revisit
   at a real pilot board / discriminating probe corpus.
5. **Parity / benchmark** — no matched-corpus parity rerun against
   the final kernel; no speed or byte-size claim stands. Revisit
   before any performance or two-byte-encoding claim.
6. **Category conventions** — debit-positive convention is assumed,
   compound entries over two legs have no pair class, and category
   mode is not recorded in the log. Revisit with factory-math /
   financial-profile pilot; a convention flip is a declared break.
7. **Reader / benchmark gates** — no production Reader implementation
   and no gen-spec-2 benchmark gate pass; Reader remains derived,
   disposable, and labelled, never truth. Revisit before production
   Reader or performance claims.
8. **32 M=1,D=1 positions — SUPERSEDED by amendment 2026-12-18.**
   Was: tentative, not directly reachable, no continuation path
   defined, all 32 refuse 600. Now (spec §2.8): secondary-reachable,
   never initiable — direct initiation still refuses 600; generic
   act/begin/end citing a live pending antecedent at c−1 may close
   the pending situation, single-use, verb/OPEN grant + standing,
   record-only outside enacted F=0. Declared break SEC-01.
   Replacement open item: implementation evidence is owed —
   discriminating vectors per relation/phase, kernel and
   second-implementation agreement, Phase 2/3-style reruns
   (spec §16.3). Existing kernels still refuse all 32 with 600;
   that is pre-amendment behaviour until implemented and rerun.

Assembly use: design against `spec/` + `conformance/`; bridge every
Assembly operation to coordinate+phase+roles+grant or refuse by name;
name traps QUESTION/COMPLETE/CANCEL/UNASSIGN/BUDGET are M=1,D=1
secondary positions: never initiate them, and use them only in
generic secondary form citing a live c−1 antecedent (spec §2.8) —
no purpose-kind bridge to a secondary position exists yet. New
Assembly conformance vectors should carry ADMIT facts and state
verdict+clause; secondary vectors additionally state the
antecedent digest, pair identity, and expected 600/601/602/603/
611/702 clause where refusing.
