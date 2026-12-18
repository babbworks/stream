# gen-spec-2 adoption pack — 2026-12-18, staged local, no push

**Status: ADOPTED by Morgen, 2026-12-18.** This pack README is the
pre-adoption record; the adoption record, final hash, evidence, and
named residual waivers are in `../FREEZE.md`.
Amended spec: `gen-spec-2-adoption-candidate.md`, 1,284 lines
(was 884 before F1–F6; 825 on main db8cc1b). F1–F6 owner decisions
(2026-12-18) applied to the candidate text only: Appendix B Verb
Table/signature census (128 rows, hash-bound), §1.6 amended clause
order + §10.4 refusal-code table, duplicate/posting/centre/
self-consent-anchor-revoke-uses rules (§§3–8), gates/open items/
trace updated (§16.3, §17, Appendix A). Scorecard and waivers
below predate F1–F6 and are not updated by this status line.

## Plain explanations Morgen asked for

**Extended companion** (`gen-spec-2-extended.md`, 1,381 lines, local
only): the long builder-facing version — full Verb Table 128 rows,
worked examples, systems guidance, glossary. Point: other agent
systems / implementers need signatures and examples the 825-line
constitution deliberately omits. It is stale (pre-Q42). See diff
list below. It is not spec; if it disagrees, spec wins.

**Centre discrimination:** centre = fields written at board opening
(horizon+reason kernel; purpose+pace annotation). Question: does a
field earn kernel place? Q51 answer: only if changing it changes a
legality verdict in a named probe (e.g. expired horizon refuses).
Byte savings / check counts do not settle it. Evidence so far
synthetic (F1 pricing proxies, PR #137/#138): horizon+reason
discriminate, purpose+pace look annotation. Gate open until real
discriminating probes / pilot corpus.

**Reader implementation:** Reader = derived, disposable, labelled
fold view (balances, genealogy, unsupported marks, contact history).
Kernel verdicts are truth; Reader can be rebuilt from log and must
never mint authority. No production Reader exists yet — labs have
fold fragments only. Gate open.

**Benchmark / parity:** benchmark = fold speed/size claims;
parity = serialisation forms compared on matched sequences only
(Q27/Q49). Existing numbers are v0.1c lab proxies (~43µs/entry,
canonical JSON ~90% cost), not gen-spec-2, not network, no
candidate-set distribution for two-byte encoding. No speed/byte
claim may be made until matched-corpus parity run. Gate open.

## Gates scorecard AUD-01..09 — honest

| Gate | Status | Evidence / blocker |
|---|---|---|
| AUD-01 census | PARTIAL | texts inventoried; contradictions→findings incomplete; Claude relay unconfirmed |
| AUD-02 matrices | PARTIAL | authority matrix in spec §5.1; FND-157 seven attacks refused in labs; full act×actor×state not run |
| AUD-03 omission | PARTIAL | explicit-open §8.6, scope fix 74/74+216/216 (PR #138); full sweep owed |
| AUD-04 interleavings | OPEN | bounded-exhaustive not run; fuzz 2,000 postings conservation held (lab) |
| AUD-05 clause probes | PARTIAL | O twins 38, F1 inventory pricing-proxy only, mutation kills in labs; F1 legal replay unmodelled |
| AUD-06 trace | PARTIAL | vectors 52/52 traced, 74/74; 3 check gaps (statement/counterexample rows) |
| AUD-07 parity/benchmark | OPEN | lab proxy only, see above |
| AUD-08 2nd impl/fuzz | PARTIAL | kernel v2/v3 statements-first 81 tests; vector replay 0/52; differential fuzz vs PR #128 not run |
| AUD-09 gates map | THIS PACK | scorecard here; waivers below |
| Signature census Q54 | PARTIAL | relation-level 128 rows; per-verb exceptions zero evidenced |
| Centre Q51 | OPEN | discrimination synthetic only |
| Decisions/naming | DONE | Q1–Q57, Verb Table 128/128 |
| Owner adoption | MORGEN TAP | this pack |

## Waivers needed to adopt now (named, Q29: item+reason+revisit)

Adopting today requires Morgen waiving, by name:
1. AUD-01/02/04 full runs — revisit at first pilot board.
2. AUD-07 benchmark/parity — no speed/byte claims until parity run.
3. AUD-08 vector replay 0/52 + differential fuzz — revisit before
   any second implementation claims conformance.
4. Centre discrimination empirical — horizon+reason kernel stands
   as Q3 choice, revisit at pilot.
5. Per-verb signature exceptions — relation-level census stands,
   exceptions added only with discriminating vectors.
6. Category gaps §8.8 (post_pair bridge kind, pair in digest,
   debit-positive convention) — revisit with factory-math pilot.
No waiver = adoption waits for audit. Waiver ≠ evidence pass.

## Extended companion stale diff vs Q42–Q57 + tonight

Missing/stale in 1,381-line companion:
- §0 derivation front matter, five stipulations, purpose at INITIATE (Q42)
- Formal monoid §2.6 (Q43); projected permanent/fresh-act (Q44)
- Clause precedence §1.6 (Q45); bridge compiles-or-refuses (Q46)
- Owner under grants (Q47); incremental digest (Q48)
- Bounds/distribution (Q49); profile frozen/snapshot (Q50)
- Centre discrimination-only (Q51); Genero contracts (Q52)
- Typed values (Q53); signature census gate (Q54)
- Outside issuance (Q55); closure all books (Q56); m shapes (Q57)
- FND-159/160 resolved declared break (PR #138) — companion warns do-not-build
- §8.7 book birth, §8.8 category algebra, kernel v2/v3, AG sheets
- Decision trace stops Q41; needs Q42–Q57 + adoption candidate status
Fix = regenerate companion from amended spec, not patch. Owed work,
not done in this pack.

## Next
Morgen tap: adopt with named waivers / adopt after audit / hold.
Push only while watching.
