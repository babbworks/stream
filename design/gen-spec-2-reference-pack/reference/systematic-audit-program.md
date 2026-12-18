# Systematic STREAM audit program — Dec 16, 2026

**Status:** proposal for Morgen's approval. Nothing adopted. No spec text changed.
**Trigger:** Codex draft PR #138 found seven authority cases PR #137's lifecycle model wrongly accepts, and the auto-acceptance scope fix breaks 3 of 74 frozen vectors (A07, C02, C03) because they froze absence-as-wildcard. The adversarial hunt then found twelve ranked issue families, all in three shapes: authority assumed instead of checked, absence treated as permission, and unmodelled work counted near agreement.

**Decision this program encodes:** we have been auditing lane-wise — each lab checks what its lane built. Before writing a new spec version, the audit must be census-wise and interlinked: every statement, every act, every actor class, every omission, every interleaving that matters, checked against every implementation, with denominators stated. A new spec draft is blocked until this program is adopted and its baseline (Phase 0–1) is complete, so the draft is written against a known-complete inventory instead of chasing findings. Spec *adoption* is blocked until the full program passes or Morgen explicitly waives a named item.

---

## 1. Principles

1. **Census, not sample.** Where a population is enumerable (statements, positions, phases, vectors, checks, refusal codes), audit all of it and state the denominator. Sampling is allowed only where the space is genuinely unbounded (fuzzing, interleavings beyond a stated bound), and then the bound and seed set are part of the result.
2. **Fail closed.** Absence is refusal; explicit-open is a value that must be written down. Any field whose omission widens authority, validity, scope, or effect is a defect until proven declared.
3. **Authority is checked, never assumed.** Every act names who may do it, under what grant, checked at the moment the act takes effect — not only when it was created.
4. **Right verdict, right clause.** A probe passes only if the refusal code/clause is the intended one. Right verdict for the wrong reason hides a missing check (already observed in PR #132 stratum probes).
5. **Unmodelled is open, never agreement.** Every report states modelled/total. Digests equal by construction (e.g. openings dropped) are not discriminators.
6. **Trace or it doesn't ship.** Every shipped check traces to a pure statement + decision id; every shipped test traces to a statement, names its counterexample, and mutation-kills the rule (check discipline, PR #125). DC1 restatement record is parked by Morgen's decision; trace completeness is therefore the only guard and must be mechanical, not review-only.
7. **Independence is evidence.** A model checking its own clause core proves consistency, not correctness. Adoption requires a second implementation written from statements, not from code, plus differential fuzzing.
8. **Declared breaks, never silent change.** Any verdict change against v0.1c or frozen vectors is a named declared-break row with migration consequence, or it is a defect.
9. **Registration is not adoption.** Audit findings enter the findings register (bare FND ids, sequential, renumber on collision); fixes land as labs/proposals; Morgen disposes.

## 2. The interlinked audit map

Each workstream feeds the next; none is optional decoration.

| ID | Workstream | Consumes | Produces for |
|---|---|---|---|
| AUD-01 | Statement census | statements register, decisions d-001…d-113, gen-spec-1, alpha/beta texts, fuse statements | AUD-02…AUD-09 (the claims being checked) |
| AUD-02 | Act × actor × state matrices | AUD-01 authority statements, Verb Table v1, phase model | AUD-05 probes, AUD-08 second implementation |
| AUD-03 | Omission sweep | AUD-01 field/absence statements, d-112, d-113 | AUD-05, declared-break register |
| AUD-04 | Interleavings: revoke / expiry / replay / retry | AUD-02, d-096, d-103, d-112, card 13 | AUD-05, AUD-08 |
| AUD-05 | Clause-asserting probe corpus | AUD-02/03/04 matrices | AUD-06 traces, AUD-08 differential corpus, gates |
| AUD-06 | Trace completeness | AUD-01, AUD-05, check tables, vector `covers` | gate evidence, CI-style lab check |
| AUD-07 | Serialisation + benchmark parity | end-state/2, wire labs, PR #113 benchmark | gates 5–6, migration report |
| AUD-08 | Second implementation + differential fuzz | AUD-01 statements only, AUD-05 corpus | gate 3 (Legal executable), adoption |
| AUD-09 | Gates evidence map + scorecard | AUD-01…AUD-08 outputs | Morgen's adoption decision |

Dependency rule: a downstream workstream may start on a frozen snapshot of its inputs, but its result is only final against the final upstream version. Every report names the main commit and input versions it audited.

## 3. Workstreams in detail

### AUD-01 — Statement census
- Inventory every normative claim: pure-statement tracker (322 statements at last count — recount live), decisions register, gen-spec-1 owner-decisions section, fuse statements (C006 candidate; C007/C010/C011/C012/C014/C016/C017/C024/C029/C030/C037/C044 fuse-approved; C040 parked), check-discipline rule, Reader minimum, notification-parameters proposal.
- Classify each: adopted / adopted-in-part / candidate / parked / rejected / proposal-only, with decision id where one exists. Flag claims with no decision and no marker — those are the restatement risk.
- For each adopted statement, name its enforcement point (kernel check, vector, Reader rule, or explicitly unenforced-with-reason). An adopted statement with no enforcement point and no reason is a finding.
- Reconcile contradictions between texts (alpha vs beta-one vs beta-two vs gen-spec-1) as findings, not silent preference. Beta-two centre claims stay candidate until the centre gate settles.
- **Done:** census table with denominator; zero unmarked normative claims; every adopted statement has enforcement point or named gap; contradictions listed with disposition owner.

### AUD-02 — Act × actor × state matrices
- **Stranger-matrix:** every act class (128 positions grouped by stem/relation, lifecycle acts mapped per PR #137 mapping, grant/amend/revoke/anchor/promote/transfer/place/suspend/resume/close spectrum) × actor {owner, grantee-in-scope, grantee-out-of-scope, stranger, revoked grantee, expired grantee, delegated holder} × board state {live, suspended-consuming, suspended-holding, closed, exhausted}. Expected verdict per cell derived from AUD-01 statements *before* running the model.
- **Phase matrix:** finish phase pairings for all 48 coordinates (37/48 done in PR #121; 11 remain), including sample 00 terminal/purity shapes and strict-Legal rows r4b/r5b.
- **Closure matrix:** pending {reserve, grant, child board, consent request, standing auto-accept} × closure path {offer+accept, offer+refuse, carry-out under grant, scoped force + typed reason, no authority}. Books must settle, transfer, or become typed gaps; digest accounts for every unit.
- **Stratum matrix:** {enacted, reported, projected} × {grant, reserve, act, promote, sample}; promotion the only crossing, with authority and source.
- **Anchor matrix:** anchor acts × {root, delegated-in-scope, delegated-over-rate, delegated-over-jump, wrong board, backward, post-reversal}.
- **Done:** matrices published as tables with expected verdict + clause per cell; every cell either probed (AUD-05) or explicitly waived with reason; the seven PR #138 holes appear as cells and refuse.

### AUD-03 — Omission sweep
- For every optional field in every act/grant/entry shape, delete it one at a time from a legal log: scope (counterparty/kind/boundary), validity, uses, horizon, reason, owner (O derivation, d-113), source (F-bit stratum), expiry, rate limits, notification parameters.
- Verdict must refuse, or the field's explicit-open value must be present. Silent widening = defect. Each confirmed widening gets a declared-break row if legacy logs relied on it (A07/C02/C03 pattern).
- Include name/identity omissions and case variants: names must not be case-sensitive; case-folding/d-039 renumbering is open and must be probed, not assumed.
- **Done:** omission table field × verdict × clause; zero silent widenings; legacy reliance listed with migration consequence.

### AUD-04 — Interleavings: revoke, expiry, replay, retry
- Revoke/expire/amend × {offer, accept, pending, settle, suspend, resume, close}: no pending act completes on dead authority; no completed act is undone; amend-after-revoke never resurrects (d-096); one-use grants cannot double-spend across boards; refused acts do not consume uses.
- Replay/retry: duplicate every entry of F1 S1–S3 at each position; identical retry, retry with new recorder/time, rival merge, replay across board-path prefix, replay after seal. Digest equals single-run or typed refusal; rival = no-supremum gap, never silent winner (card 13).
- Order independence at scale: contact-disconnected swaps beyond the narrow 20/20 evidence; equivalence = verdicts + end state (card 6).
- **Done:** interleaving matrix with stated bound; all cells probed or waived; retry/rival shapes modelled (they were unmodelled in PR #132) or explicitly declared unmappable with reason.

### AUD-05 — Clause-asserting probe corpus
- Convert AUD-02/03/04 matrices into executable probes. Each probe asserts verdict **and** refusal code/clause. Each probe traces to statement + decision (AUD-06) and names the counterexample it kills.
- F1 original fixtures replayed as written — not translated projections — or each unmappable entry named with reason (PR #132: 20/44/15 unmodelled; that denominator must shrink to named exceptions only).
- O-rule pinning vectors (d-113): grant over own book, auditor NOTE F=1/O=0, unnamed-owner refusal, `to`/`is`/`in` controls; declared-break row vs v0.1c.
- Mapping validation depth: every mapped lifecycle act validated by roles + phase + authority + continuations, not name/coordinate agreement alone (PR #138 README limit). Balance/genealogy/rival stay unmappable derived views unless Morgen decides otherwise.
- **Done:** probe corpus frozen as conformance vectors; modelled/total stated; zero right-verdict-wrong-clause passes; mutation check: disabling each guard fails at least one probe.

### AUD-06 — Trace completeness
- Backfill the 27/52 ported vectors with empty `covers` traces; every vector names the statements it covers.
- Mechanical check (lab-check style): vector without covers, shipped check without statement+decision, test without counterexample — fails. Review-only enforcement is what let scope absence through; DC1 is parked, so this is the guard.
- Restatement spot-audit repeated on the census (AUD-01) rather than a 24-pair sample: statement-to-check pairs classified same / restated-with-evidence / restated-without-record; the third class must be zero or each instance declared.
- **Done:** 100% trace coverage with denominator; mechanical check running; restated-without-record count zero or declared-break rows filed.

### AUD-07 — Serialisation and benchmark parity
- Canonical-or-refused encoding; end-state/2 history/effect digests split lossless on all vectors, re-verified against AUD-05 corpus.
- Wire parity: gen-spec envelope vs v0.1c wire over matched legal sequences (initiate/suspend/resume/promote/close/consent), depth 1–4 board paths, unique-target fallback and focus ambiguity rates priced on sequences, not entries. Experimental lengths labelled; no byte claim without matched legality.
- Migration: old-log replay under new rules with loss report; legacy unscoped grants, case variants, declared breaks enumerated. Never silent reinterpretation.
- Benchmark: measured replay beyond the v0.1c lab proxy (PR #113) — gen-spec prototype, stated workload/hardware, warmup/repeat discipline, verdicts/digests checked outside the timed interval. No speed claim before this (card 8).
- Axis-deletion probe (bulk branch starter): delete F/S/M/O/R/D one at a time, measure refusal/topology collapse; keep F/O per d-111/d-113 evidence, test S hardest. Result feeds generator gate, not spec text directly.
- **Done:** round-trip parity on corpus; migration loss report; benchmark report with limits; axis verdicts per axis with evidence.

### AUD-08 — Second implementation and differential fuzzing
- Second implementation of Legal()/kernel clauses written from AUD-01 statements only — not from PR #128 code, which shares the Legal() clause core and therefore cannot independently confirm it.
- Differential fuzzing: generated logs (legal-biased and adversarial mutations: stranger actors, omitted fields, revoked grants, stratum flips, clock jumps) run through both implementations plus PR #137/#138 lifecycle model where applicable; divergences classified same / declared break / defect.
- Fault determinism: crash/half-apply points, seal prefix integrity, replay determinism (extend PR #128's 1,900 fault points to lifecycle acts).
- **Done:** second implementation passes AUD-05 corpus; fuzz campaign with stated seeds/bounds reports zero undeclared divergences; divergences found become findings + probes before fixes.

### AUD-09 — Gates evidence map
- Map every audit output to the 10 adopted adoption gates (PR #124): 1 decisions, 2 centre F1/F2, 3 Legal executable, 4 generator/axes, 5 serialisation/conformance/migration, 6 benchmark, 7 naming, 8 open holes, 9 Reader minimum, 10 owner adoption.
- Centre gate: after AUD-02/05 authority evidence, Morgen's decision card — recommendation on record is horizon + reason-relation as kernel candidates, purpose + pace as annotation, pending PR #138 fixes. Computable monoid-managed addresses remain a hard requirement; any centre choice that demotes the 128 must price that explicitly.
- Scorecard updated per phase; a gate is "passed" only with named evidence, never by accumulation of lab merges.
- **Done:** evidence map current; each gate passed / open-with-named-blocker / waived-by-Morgen; adoption act is Morgen's alone.

## 4. Lane assignments

**Codex** (continues draft PR #138, branch `lab/lifecycle-validation-o-scope`):
- Fix the seven authority holes as guards + frozen counterexamples; stranger-matrix and omission sweep for lifecycle/grant acts (AUD-02/03 lifecycle slice).
- Scope fail-closed + A07/C02/C03 declared-break update + compatibility report (AUD-03).
- F1 original fixture replay, probe/mapping validation at roles+phase+authority depth, O pinning vectors + declared-break row (AUD-05 slice).
- Mark ready only when complete; if GitHub access fails, finish locally and report commit SHA + exact error. DC1 untouched.

**Claude** (kernel/statement lane):
- Statement census AUD-01 with enforcement points; restatement classification over census (AUD-06 input).
- Second implementation from statements + differential fuzz harness (AUD-08) — explicitly not reusing PR #128 clause core.
- Phase pairings completion (11 remaining coordinates), stratum/anchor clause-asserting probes (AUD-02/05 slices).
- Check-discipline table per new guard: statement, decision, counterexample, cost, what it removes.

**Muse** (driver lane):
- Own this program, gates evidence map and scorecard (AUD-09); merge returns on Morgen's instruction, reconcile divergences, renumber finding collisions.
- Trace backfill bulk + mechanical trace check proposal (AUD-06); modelled/total reporting rule in every lab README template.
- Bulk branch (`design/bulk-centre-axis-serialisation`, pushed `0fd6101`): create PR when Morgen is watching; centre card skeleton, axis-deletion starter, serialisation-parity starter feed AUD-07/09.
- Centre decision card preparation; regular-spec outline only after Phase 0–1 exit and Morgen's go.

**Morgen:** adopts/waives program items, disposes centre card and any declared-break that changes meaning, adoption act. Decisions as clickable choices, one at a time, explained plainly.

## 5. Order and phase exits

- **Phase 0 — Adopt program.** Morgen approves scope/order or amends. Exit: program recorded in repo (proposal text below), lanes assigned. *Spec draft remains blocked.*
- **Phase 1 — Baseline census.** AUD-01 census + AUD-02 matrices defined with expected verdicts + AUD-06 trace denominator. Exit: denominators published; zero unmarked claims. *Spec outline may start only after this exit and Morgen's go; spec draft text still blocked until Phase 2 evidence lands, unless Morgen waives.*
- **Phase 2 — Authority and absence.** AUD-02/03/04 probes executed (Codex #138 completion + Claude slices); seven holes refused; omission sweep clean or declared. Exit: AUD-05 corpus frozen for these matrices, clause-asserting, mutation-checked.
- **Phase 3 — Interleavings and strata.** AUD-04 replay/retry, anchor/stratum/closure matrices complete. Exit: modelled/total with named exceptions only.
- **Phase 4 — Parity.** AUD-07 serialisation/migration/benchmark/axis verdicts. Exit: loss report + measured claims only.
- **Phase 5 — Independence.** AUD-08 second implementation + differential fuzz zero undeclared divergences. Exit: gate 3 evidence independent of shared core.
- **Phase 6 — Decision.** AUD-09 evidence map, centre card, gates scorecard; Morgen disposes. Only then: spec draft written against audited statements, or adoption of an existing candidate if gates pass.

Parallelism: AUD-06 trace backfill and AUD-07 starters run alongside Phases 1–3. Nothing downstream claims finality against an upstream snapshot that later changes; re-run deltas are reported, not hidden.

## 6. What this program does not do
- Does not adopt any spec, centre choice, mapping, or notification parameter.
- Does not revive DC1 (parked), harmonization scenario choice (not re-raised unasked), manufacturing pilot running (standard only, card 14), or Telux/Outstack sequencing (independent inquiries, non-blocking).
- Does not land the five licence-unknown visual scans or delete Dec 11 branches; that awaits Morgen's plain-words go for the checkout/git lane.
- Outside sources: summary-level registration only unless Morgen explicitly asks for full analysis.

## 7. Bottom line
The issues are not seven holes; they are three shapes repeating. This program hunts the shapes census-wise, interlinks statements → matrices → probes → traces → second implementation → gates, and keeps the spec draft blocked until the inventory it would be written from is known-complete. Lab work continues throughout; adoption waits for evidence.

---

## Appendix — repo-ready proposal text

The text below is ready to land as `design/sessions/2026-12-16-systematic-audit-program.md` on a branch + PR when Morgen gives the watching go. It is also saved separately as `stream-systematic-audit-program-repo-proposal-2026-12-16.md` beside this doc. Proposal only; nothing adopted by landing it.

```markdown
# Systematic audit program — proposal (2026-12-16)

Status: proposal. Nothing adopted. Registration is not adoption.
Trigger: draft PR #138 (FND-157 seven authority cases PR #137 model wrongly
accepts; FND-158 scope absence-as-wildcard, frozen corpus 71/74) and the
2026-12-16 adversarial hunt (twelve issue families; shapes: authority assumed,
absence-as-wildcard, unmodelled counted near agreement).

Rule proposed: no new spec version draft until this program is adopted and
Phase 0-1 (statement census + matrices with expected verdicts + trace
denominator) is complete. No adoption until all phases pass or the owner
waives a named item. Computable monoid-managed addresses remain a hard
requirement. DC1 restatement record remains parked; trace completeness is
the guard and must be mechanical.

Workstreams (interlinked; each names input versions and modelled/total):
- AUD-01 statement census: all normative claims classified
  adopted/partial/candidate/parked/rejected/proposal, enforcement point or
  named gap per adopted statement, contradictions as findings.
- AUD-02 act x actor x state matrices: stranger-matrix, phase pairings
  48/48, closure-pending, stratum, anchor; expected verdict + clause per
  cell derived from statements before running models.
- AUD-03 omission sweep: delete each optional field; refuse or explicit-
  open value, never silent widening; legacy reliance = declared-break rows.
- AUD-04 interleavings: revoke/expire/amend x offer/accept/pending/settle/
  close; replay/retry/rival duplicate-entry probes; order independence at
  scale. Rival = no-supremum gap, never silent winner.
- AUD-05 clause-asserting probe corpus: verdict + refusal clause asserted;
  F1 fixtures as written or named unmappable exceptions; O pinning vectors
  (d-113); mapping validated by roles+phase+authority+continuations;
  mutation check per guard.
- AUD-06 trace completeness: backfill 27/52 empty vector covers; mechanical
  check fails vector without covers / check without statement+decision /
  test without counterexample; restatement classification over census.
- AUD-07 serialisation + benchmark parity: canonical-or-refused,
  end-state/2 lossless, matched-sequence wire pricing depth 1-4, migration
  loss report, measured benchmark with stated workload/hardware, axis-
  deletion verdicts (keep F/O, test S).
- AUD-08 second implementation from statements only (not PR #128 shared
  clause core) + differential fuzzing, zero undeclared divergences.
- AUD-09 gates evidence map: outputs mapped to the 10 adopted gates;
  centre card after authority evidence (recommendation on record:
  horizon + reason-relation kernel candidates, purpose + pace annotation,
  pending PR #138 fixes); scorecard per phase.

Lanes: Codex continues PR #138 (authority guards, scope declared break,
F1 replay, O vectors); Claude census + second implementation + phase/
stratum/anchor probes; Muse driver, trace bulk, gates map, centre card.
Owner disposes centre, meaning-changing declared breaks, waivers, adoption.

Phases: 0 adopt program; 1 baseline census; 2 authority/absence;
3 interleavings/strata; 4 parity; 5 independence; 6 decision.
Lab work continues throughout; spec draft blocked per rule above.
```
