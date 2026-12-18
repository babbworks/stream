# STREAM gen-spec-2 lab kernel v2 — staged local, not pushed

Lab/proposal only. Nothing adopted; gen-spec-2 adoption remains gated
AUD-01..09 or named waiver. No speed/byte/population claims (Q49:
bounds and candidate-set distribution come before any such claim).
Centre is a discrimination-evidence bet only (Q51). Genero stays
outside the kernel; its contracts are spec work, not implemented
here (Q52).

Copied from `gen-spec-2-code/` (v1, 1,039-line kernel, 31 tests,
4/4 mutants) and fixed against the 2026-12-17 deep-analysis defects
and answers Q42–Q57. **PR #128 clause core was not read** (AUD-08
independence preserved); vector replay denominator remains **0/52**.

## What v2 fixes (attack refused / legal path accepted, per defect)

- **Projected stratum leak (Q44).** Every state-changing kind is
  enacted-only; projected/reported `auto_accept`/`initiate`/`grant`/
  `post`/… refuse 701 and mint/create nothing. Non-enacted `act`
  records only: no effect, no use consumed. The only crossing is a
  fresh enacted act citing the projection (`cites` + `projection_cite`
  = act digest); citation confers no authority. Marker-only
  `promote_stratum` is abolished and refuses 701, existent target or not.
- **Owner superuser (Q47).** No owner bypass anywhere. Opening must
  declare `owner_grant` (actions/scope/placement explicit, scope
  boundary = the board); GENESIS/INITIATE mint it, and every later
  act — owner included — needs a live covering grant. Revoked,
  narrowed, or exhausted owner grant ⇒ owner acts refuse 702.
- **Stranger close-refuse/end.** Both require grants; `end` also
  requires interval opener or an explicit `end` grant. Offer/interval
  survive the refused attack.
- **Self-severance.** Successor = self refuses 706, books intact;
  successor must be open; profile continuity checked unless
  `profile_severance` is explicitly declared with the genealogy.
- **No-profile child escape (Q37).** Child of a profiled parent with
  no profile refuses 707; same-or-narrower accepted.
- **Expiry enforced.** Grant `scope.expiry` (last valid board-clock
  tick) refuses 705 at the effect moment, incl. auto-accept consent
  and delegation widening. `horizon_deadline` is explicit at opening
  (int tick or OPEN; bounded/instant + OPEN refuses); acts past the
  deadline refuse 705, closure/sever/anchor still legal.
- **Bridge compilation (Q46).** `BRIDGE` table compiles every purpose
  kind to coordinate + phase + roles + grant action, with declared
  loss where verb connotation does not carry the meaning (e.g.
  `close_accept`→ACCEPT typed-zero, `sever`→RELEASE since
  SPLIT/UNNEST are unreachable). Verb/phase mismatch refuses 600.
  `sample` (a phase) and `promote_stratum` are unmappable and refuse.
- **Clause precedence (Q45).** `PRECEDENCE` is a total 14-stage order
  (bridge-form → canonical → duplicate → reachable → roles/typed/form
  → strata → board/state/horizon → derivation → interval/citation →
  authority → books → profile → contact → lifecycle-completion);
  first violation wins, validate-all-then-commit, no half-apply.
- **Incremental digest (Q48).** History digest is a hash chain,
  `hₙ = sha256(hₙ₋₁ ‖ canonical(actₙ))`, O(act) per accepted act,
  O(1) read/seal. Snapshot/restore with digest verification (Q50);
  snapshot + tail replay = full replay.
- **Typed values (Q53/Q57).** `m` is `{type: text|digest|enum|
  ordinal|void|quantity}`; void is the explicit zero shape.
  is-relation requires typed `m` (OPEN refuses), to-relation requires
  quantity (typed zero legal, bare zero/text/OPEN refuse), may-limit
  and in-`m` may be explicit-open.
- **Outside issuance (Q55).** Posting from `outside:<source>` needs a
  grant covering both `post`/`reserve` and `issue`, scope matching
  source and kind. Canonical unit must be declared (built-in table
  or opening `units`); undeclared kind refuses 710.
- **Closure disposition (Q56).** With books present, disposition is a
  dict covering exactly every `(boundary,kind)` book — zero, negative
  outside, and reserve books included; `release` stated for reserve
  books and executed on close. New `reserve_release` kind.
- Also: profile frozen by deepcopy + hash cached at opening (Q50),
  added refusals evaluated (unknown/unbound names refuse), address
  monoid defined (segment tuples, concatenation, identity `()`, Q43),
  purpose declared at INITIATE (Q42), delegation narrows
  actions/scope/uses/expiry.

## Layout / results

- `stream_kernel/kernel.py` — stdlib only (line count in report).
- `tests/test_kernel.py` — v1's 31 tests, updated to v2 rules
  (owner-grant opening, typed `m`, bridge verb/phase).
- `tests/test_defects_v2.py` — 28 defect counterexample tests.
- `mutation_check.py` — 18 mutants, one per defect guard.
- `python3 -m unittest discover -s tests` → **59 tests OK**
- `python3 mutation_check.py` → **18/18 mutants killed**
- A07 scope shape still passes exactly **1/27**; FND-159 still pinned
  as expected break (d-113 O=0 accepts, legacy O=1 refuses 500).

## Limits / gaps (named, not hidden)

- Vector corpus replay 0/52; no differential fuzz vs PR #128 (AUD-08).
- Per-verb signature census not done (Q54): relation-pattern +
  typed-`m` rules only; SEND/QUERY quantity and friends await census.
- Actor is still a bare string: grants bind names, nothing
  authenticates them. GENESIS root trust is stipulated, not derived
  (Q42 front matter is spec work; kernel only enforces its shape).
- Bridge covers kernel purpose kinds only; no Genero operation has a
  normative compilation yet (Q46/Q52). Declared losses are labels,
  not proofs.
- Effect digest is cached/invalidated, recomputed O(state) on query
  after mutation — not incremental. Grant lookup is a linear scan.
  No population bounds, index, snapshot pruning, or wire format.
- Homomorphism and narrower-profile checks are citation/mechanical
  subset, not preservation proofs. Anchor rate/max-jump and consent
  numerics are profile territory, unmodelled here.
- Explicit-open remains powerful when declared: an owner grant with
  OPEN actions/scope is broad by declaration, visible in history and
  revocable/narrowable, but not least-privilege by construction.
- Refusal taxonomy still partial (codes in `CODES`); AUD-01/02/05
  census and check-order derivation remain audit work — the
  precedence above is this lab's stated order, not yet spec-owned.

Staged local only. No push, no repo bundle in v2.
