# Kernel holes fix — 2026-12-18

Baseline: gen-spec-2 adopted + secondary-32 amendment, main `ddc0655`
(PR #144 adoption, #145 secondary, #146 support docs). Morgen directed
"fix holes, be sure to document". Landed via the holes-fix PR from main `ddc0655` (Morgen watching);
findings FND-162..167, statements STMT-438..450.

Plain version: the adopted spec was right and the kernel was wrong in six
places found by the outside-comparisons deepenings. Each is fixed to spec,
with an attack test (refused) and a legal test (accepted).

## The six holes

1. **`data.action` spoof (HOLE-01).** A grant for `post` plus
   `data.action="post"` authorised RETRACT. Authority now comes from the
   verb (generic acts also accept bridge `act`/`begin`/`end`; secondary
   acts verb-or-OPEN only). `data.action` is record data, never authority.
   Spoof refuses 702.
2. **Profile `narrower_than` unsound, 6/6 widenings (HOLE-02, Q37).**
   Omitting a parent min/max, adding `open_ok`, changing unit, widening a
   pace bound 5→999, or adding a parameter dimension all judged "narrower".
   Now: exact schema keys, type/unit identical, `open_ok` only if parent
   permits, parent bounds never omitted or widened, promotions retained
   with bound no wider, added refusals superset.
3. **Secondary pending liveness / closure / m-bound (HOLE-03, §2.8/§4.4).**
   Antecedent interval ended, pending fold entry gone, consumed antecedent
   cited by record-only form, absent role filled, and `in`/`may`/`to`
   m-widening could accept; closure ignored live pending. Now: not-live
   601, claimed/reuse 602, end-without-begin 603 in every stratum, exact
   s/o/k identity, m bounds per relation, `may` target grant live and
   inside covering scope, claimed pair/category on secondary 712,
   closure/sever requires `pending_disposition` (settle/transfer/typed-gap)
   else 704. Secondary `in`/`is` no longer deletes placement/assertion.
   Verdict change: sample after consumption accept → 601.
4. **Coordinate O unchecked (HOLE-04, §2.5/d-113).** The coordinate O bit
   was never compared. Derived O (effect-location role) is now compared
   to both `declared_o` and the coordinate O bit where the principal
   resolves; mismatch 500. **S residual:** adopted text gives no S
   derivation rule, so S is identity/pairing only (secondary c−1 pairing
   enforces S equality). No rule invented; named spec gap.
5. **F4 posting scope (HOLE-05, §8.7).** Grant scope was judged on
   `from_boundary` only, so plant→bob under counterparty=plant accepted.
   Destination boundary is now judged (issuance: source). Out-of-scope
   destination refuses 702.
6. **Record-only clause order (HOLE-06, §1.6 clause 7).** The record-only
   exit sat after clause 9, so a sample past horizon refused 705. Sample /
   non-enacted generic acts and secondary begin/end passing clauses 1–7
   now exit at clause 7; clauses 8–13 are not evaluated and must not be
   claimed as passed. Enacted past horizon still refuses 705.

## Evidence

- Unit tests: **194 OK** (180 baseline + 9 attack/legal in
  `tests/test_holes_fix.py` + 1 vector runner executing all 96
  secondary vectors, previously declarative only).
- Phase 2 rerun (`audit/run_phase2.py`, generators extended):
  matrix 9,720/9,720 verdict+code, omission 278/278, probes 27/27,
  interleavings 32,768 exhaustive + 2,000 seeded clean,
  **secondary matrix 768/768** (32 verbs × 6 cite variants × 4 phases),
  **mutants 16/16 killed** (M13–M16 new: secondary single-use,
  data.action, narrower bound omission, coordinate O).
- Phase 3 rerun (`audit/fuzz_harness.py`, generator emits cited
  secondary pairs with lockstep cite→digest translation):
  independent **55,000/55,000 agree (100%)**, 1,992 secondary emitted,
  both-refused clause-mapped 44,105/51,833 (85.1%, clause-identity
  waiver stands); sequential 63,579/63,716 (99.78%), 137 divergences
  classified authority-state cascade, 2,316 secondary emitted.
  Sequential denominator grew because secondary pairs add antecedents;
  not comparable to the pre-secondary 61,500.
- Second implementation (`second_kernel.py`) aligned on all six holes
  plus suspended-board and strict-phase end; `narrower_than` dict form
  added. It remains statements-derived, updated from spec/report text.
- Consistency checker: support-docs checker ALL CONSISTENT against
  staged overlay; local holes checks (declared HOLE-01..06, vectors 96,
  census 128/32 secondary, conformance README not stale, Phase 2/3
  counts) ALL CONSISTENT.

## Declared breaks / tracking

- `conformance/declared-breaks.csv`: HOLE-01..06 appended as bug-fix
  rows (kernel to adopted spec; verdict changes named per row).
- `tracking/findings-additions.csv`: HOLE-01..06 as landed FND-162..167.
- Statements: secondary 8 + holes 5 appended as STMT-438..450.
- `tracking/tracking-updates.csv`: landing checklist. FREEZE/README/MANIFEST regenerated in the same PR.

## Residuals, honestly

- S derivation: no rule in adopted text; identity/pairing only.
- Coordinate O where principal fields absent: Appendix B does not
  require them, so derivation cannot always run; declared O still
  checked, unresolvable declared O refuses 500.
- Outside-issuance grant naming unit/maximum/expiry (§8.5) vs OPEN
  owner grant: not silently widened; source/kind/post+issue coverage
  checked, naming requirement residual.
- Hardcoded canonical units can birth books without prior `is`
  definition in some paths (§8.7 kind-defined precondition): residual.
- Category second implementation, centre/suspension vocabulary codes,
  clause-identity 85.1%, sequential cascade: waivers attacked, none
  retired by this bulk.

## Landing

Landed in this lab folder plus reference-pack kernel/second/tests/
conformance/FREEZE/README/MANIFEST updates; statement IDs
STMT-438..450 and finding IDs FND-162..167 assigned in registers.

## Boundary pin + no syntactic join — amendment 2026-12-18 (card 1A, PIN-01)

Owner decision: pin grant boundary to the board and forbid combining
grants by syntactic join. Applied staged local with this bundle, no push.
Spec §5.2 dated amendment (1628 lines, SHA-256 `2e3cf4b73163e318768d2f401d5c8f1aa1a60a72cd22ae19c34fd3666a160ac5`); kernel
`_narrows` drops boundary from comparison (admission/placement/F4
destination scope untouched); second implementation gains grant-nesting
comparison with boundary pinned. Tests: `tests/test_boundary_pin.py`
4 attack/legal (chained widening 702, cross-term join 702,
boundary-different mint legal, transitivity property, second agrees);
suite **194 OK**. Phase 2 rerun: matrix 9,720/9,720, omission 278/278,
probes 27/27, interleavings 32,768 + 2,000 seeded clean, secondary
768/768, mutants 16/16. Phase 3 rerun: independent 55,000/55,000,
clause-mapped 44,105/51,833 (85.1% waiver stands); sequential
63,589/63,716 (99.80%, 127 cascade, was 137). Declared break PIN-01;
finding FND-168; statements STMT-451/452 adopted. Decision register
row d-116 in bundle spec/decisions/decisions.csv.

## Born-empty grant — amendment 2026-12-18 (sub-card 1B, EMPTY-01)

Owner decision: allow minting a born-empty grant that authorises
nothing, as the bottom of the permission order. Applied staged
local with this bundle, no push. Spec §5.2 dated amendment (1663
lines, SHA-256 `b1875de07eba3ec32456c7fd9fcea296a40f2253ba9c94d61f7531bb3427bc48`), superseding F6 uses>=1 creation
rule: explicit empty actions and/or uses=0 mint the recorded
bottom, narrower than every grant whatever its stated scope;
every act standing on it refuses 702 (post/grant/delegate/admit/
anchor/generic, holder amend/delegate standing); omission/null
still 704, negative uses 710; minting judged under granter's own
covering grant; amend to bottom legal, widening back refuses;
granter/root revoke is cleanup under granter standing; consent
uses=0 recorded, admits nobody. Kernel: scope uses>=0, empty
action set legal form, bottom not live, `_narrows` bottom inside
every parent. Second implementation aligned (uses>=0, empty
actions authorise nothing, bottom narrowing). Tests:
`tests/test_born_empty.py` 5 attack/legal; suite **199 OK**.
Phase 2 rerun: matrix 9,720/9,720, omission 278/278, probes
27/27, interleavings 32,768 + 2,000 seeded clean, secondary
768/768, mutants **17/17** (M17 born-empty-as-wildcard killed;
M8 anchor updated for bottom-not-live). Phase 3 rerun:
independent **55,000/55,000**, 1,992 secondary emitted,
clause-mapped 43,911/51,639 (85.0%, waiver stands); sequential
63,587/63,716 (99.80%, 129 cascade). Declared break EMPTY-01;
finding FND-169; statements STMT-453/454 adopted; decision d-117.

## Canonical reorder law — amendment 2026-12-18 (card 2, CANON-01)

Owner decision, contrary to the Reader-view recommendation: make
canonical reorder of independent acts the law, digest computed
over canonical order. Applied staged local with this bundle, no
push. Spec §10.1a dated amendment (1730 lines, SHA-256
`30bb829c2811871c03268560ea2385655f45ea509654e85b0f7d199b4ba90226`): footprint read/write resources derived only from the
recorded history (opening/mint context; unknown degrades
conservative), conflict = write vs read/write with append/set-add
write/write excepted, dependency DAG edges earlier->later for
conflicting pairs, canonical order = lexicographically smallest
topological order tie-break (act digest, canonical bytes), history
digest = hash chain over canonical order from
H0=sha256("stream:canonical-history:v1:empty"). Independent
permutations digest-equal; dependent relative order preserved;
seal binds canonical prefix and is a barrier; snapshot carries
canonical prefix except across a seal. Kernel: `act_footprint` /
`acts_conflict` / `canonical_order` / `canonical_history_digest`,
lazy cached digest. Second implementation aligned (dict-act
footprint, same DAG/tie-break/chain). Tests:
`tests/test_canonical_reorder.py` 6 (24 independent permutations
digest+effect equal, dependent same-book order preserved and
digest differs, mint naming + finite-use conflicts, seal prefix
order-invariant, empty/snapshot, second agrees); suite **205 OK**.
Phase 2 rerun: matrix 9,720/9,720, omission 278/278, probes
27/27, interleavings 32,768 + 2,000 seeded clean, secondary
768/768, mutants **18/18** (M18 arrival-order digest killed).
Phase 3 rerun: independent **55,000/55,000**, 1,992 secondary
emitted, clause-mapped 43,911/51,639 (85.0%, waiver stands);
sequential 63,587/63,716 (99.80%, 129 cascade, unchanged — verdict
fuzz; canonical digest does not retire the cascade waiver).
Declared break CANON-01; finding FND-170; statements
STMT-455/456/457 adopted; decision d-118. Risks/costs, plainly:
arrival order of independent acts (who acted first, audit
sequence) is no longer digest-attested; footprint definition is
now normative law — a footprint gap is a digest-identity bug, and
every implementation must reproduce it bit-identically; criterion
sufficient-not-necessary, so commuting-but-conflicting pairs
(same-book additions, grant mints) stay ordered; Q48 O(1) append
superseded, reference recompute O(n^2) footprint pairs cached,
snapshot/pruning heavier except across seal barriers; every
pre-amendment history/seal digest changes meaning. Next owner
card prepared: Bonjour registry
(`tracking/next-card-bonjour-registry.md`), undecided.
