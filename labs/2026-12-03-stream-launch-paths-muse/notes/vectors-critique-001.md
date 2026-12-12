# The 27 vectors, read critically — weak assumptions and consolidation

**Status: draft, proposed for owner review. Nothing here is adopted.**
Written 2026-12-03 in answer to the owner's question: what in the list of
27 seems to rest on weak assumptions, or could be consolidated? Method: all
27 vectors read in full — `reader/python/spec/core-v0.1b.jsonl` (24) and
`kernel/v0.1c/vectors/hardening-v0.1c.jsonl` (3) — plus the T1 file
(`spec/conformance/t1-expected.jsonl`, 27 rows). Claims below cite the
vector ids; check them against those files.

## A. Weak assumptions

**A1. Placeholders: the vectors are not self-contained.** Four placeholders
carry meaning that lives in the test harness, not in the vectors:

- the seed is `<K>` in every genesis (21 of the 24 core vectors, plus all
  3 hardening vectors) — a stand-in, not the real descriptor hash. The
  most identity-critical check in the system (200, "seed is this kernel")
  is tested with a substitute the runner must inject.
- the policy is `<starter-profile>` in 21 core vectors, and two more
  placeholders name policies that do not exist in the file:
  `<starter-profile-missing-births.books>` (G04) and `<starter-profile
  with births.objects=declare-first>` (B02). G04 and B02 test the kernel's
  enforcement of policies the vector does not contain.

A vector should carry its policy, or name a profile defined in the spec —
not one defined in the test harness's registry. As written, you cannot
read a vector and know what it tests without the harness.

**A2. The GENESIS tax: setup repeated 24 times.** The same 8-field genesis
body appears in 21 core vectors (G03 carries it twice) and all 3 hardening
vectors. The 500.00 intake line (`outside:EUR` → `book:ops`) appears in
15 vectors. The record-grant line appears in 7. Roughly 40% of the set is
repeated setup. If the genesis format changed, 24 lines need editing. The
fix is a harness change, not a vector change: the runner supplies the
standard genesis unless the vector overrides it (G02/G03/G04 override),
and a "funded log" fixture serves the transfer family. That is the single
biggest size win available.

**A3. N01 proves case-sensitivity indirectly.** `book:Ops` vs `book:ops`
is tested by a send from `book:Ops` that fails with 703 (insufficient
balance — because `book:Ops` was born empty). The signal is two steps
removed from the rule: it assumes the balance rule (703) is correct in
order to test the name rule. A cleaner vector would assert the birth of
`book:Ops` as a separate empty book. If both rules were broken in a
correlated way, this vector could pass while the name rule failed.

**Owner decision 2026-12-03 (supersedes the above as a live question):**
names must not be case-sensitive — "it's a trap". N01 is the vector to
remove or rework, not to clean up as a case-sensitivity test. See brief
issue V-A3 / CS-1–CS-4 (`notes/brief-001-issues.md`). The header
alphabet's case distinction is unaffected (it is the code, not names).

**A4. D01 tests the 500 check for one bit of three.** The single most
important vector (stored-vs-derived, the Dec 1 decision) stores O wrong
and expects 500. No vector stores F wrong, none stores S wrong. If the F
or S derivation were broken, no vector would catch it. (F is tested via
701 in E02, not via 500; S is never tested wrong at all.)

**A5. H02 (core) cites itself.** "An end with no begin" is written as an
end at position 2 citing position 2 — itself. The refusal (603) works
because the cited entry is an end, not an open begin, but the
self-citation is a degenerate way to write it. A cleaner vector cites a
position that holds no open begin, or none at all.

**A6. H03 never says what action 14 is.** The longest vector (8 lines,
the most thorough — the only one with an accepted entry after a refusal)
grants `k: [14]` and tests `under` against it, but nowhere explains that
14 is the other-side transfer position (a `to` with O=1). The note
explains the *finding* (F2) but not the *mechanism*. The most complex
vector in the set is the least self-explanatory.

**A7. T07 assumes its starting scale.** The first amount (`500.00`) is
taken to set the scale at 2; the vector then asserts scale 3 after
`0.001`. The starting scale is inferred, never stated, and nothing tests
that the scale persists or that a later 2-decimal send still works.

**A8. B01 asserts three births at once.** Subject, property and kind
(`thing:mug-01`, `thing:colour`, `kind:text`) are born in one entry. The
kind birth is a side effect of the `k` field, and the property name
becoming a thing is a design decision (properties are things) smuggled in
as a birth. A reader cannot tell which births are load-bearing.

## B. Consolidation candidates

The runner already supports multiple expects per vector, and T05 and H03
already combine an accept path with a refusal in one vector — so the
one-rule-per-vector shape is a convention, not a constraint. Candidates,
in order of strength:

| Merge | Why | Saves | Cost |
|---|---|---|---|
| T03 + T04 → one vector ("Hold, post, post again") | T04's log is T03's log + one identical posting line, refused 602 | One full 4-line setup | None — T05 already does accept+refusal in one vector |
| Hardening H01 + H02 → one vector ("F1, two relations") | Same rule (F1), two relations (`to`, `is`); also removes half the id collision | One full setup | Renaming is a spec/record change — owner decision |
| D01 → three cases in one vector | One vector, three entries: wrong F, wrong S, wrong O, each refused 500 | — | None — this is consolidation *and* a coverage fix (A4) |
| P01 + P02 + P03 → one vector ("The grant lifecycle") | P02's log is P01's log + one line; P03 shares the first 3 lines. One log can run: request, grant, transfer-citing-request (601), over-grant (707) | Two full setups | Diagnosability: one failing vector, three rules |
| E01 + E02 → one vector | E02's src-less reported line can sit in E01's log as an additional refused line (701) | One setup | None — the two behaviours are already adjacent |
| T01 + T02 → one vector | Intake, send-120-accept, send-600-refuse-703 in one log | One setup | None — same pattern as T05 |
| Shared genesis fixture (harness) | Runner supplies the standard genesis unless overridden (G02/G03/G04 override); a "funded log" fixture for the transfer family | ~24 genesis lines + ~15 intake lines | Harness change, not a vector change |

Net shape if all of these were taken: **27 → ~20 vectors**, without losing
a refusal code or a behaviour — and D01's expansion *adds* coverage. The
H01/H02 (hardening) merge and the D01 expansion are the strongest moves:
they consolidate and fix something at the same time.

## C. Coverage gaps — what the set does not test

The other side of "weak": the set is not complete, and the gaps cluster
exactly where the new work is.

- **No vector tests `acknowledges`.** The F4 evidence kind (round 14,
  §5.5, d-021) has no conformance vector. The probe lab tested it; the
  set does not.
- **No vector tests the anchors-only clock (d-020).** No vector contains a
  `STREAM/1 time` anchor line at all. No vector contains *any* framing
  line — seal, segment, time, bind are tested (if at all) by the 6
  conformance *cases* (01-minimal, 02-sealed, 03-tampered, 04-not-canonical,
  05-unknown-kernel, 06-broken-chain), not by the 27 vectors. The anchor
  rule lives in the gap between the two suites.
- **No vector tests the `records` polarity (610).** E01 tests `records`
  with matching relation and class. The D1 finding — c64 + `records`
  refused 610 — has no vector. The Assemble lab found it; the set does
  not cover it.
- **No vector tests batches.** All-or-nothing batch submission is
  untested.
- **No vector tests `actuates`, `anticipates`, `realises`.** Only
  `records` (E01) and `under` (H03) among the evidence links are covered.
- **Continuation (601) tested for R differing only** (P02). F or S
  differing are untested.
- **F1 tested for `to` and `is` only** (hardening H01/H02). `in` and `may`
  continuations skipping the guard are untested.
- **707 tested for amount only** (P03). The uses cap and the validity cap
  are untested.
- **The phase machine is thin** (core H01/H02): begin→end, and
  end-without-begin. Double-begin, begin-with-no-end, wrong outcome are
  untested.
- **Only H03 has an accepted entry after a refusal.** Every other vector
  ends on its refusal. In a real log a refused entry is journaled and the
  log continues — the set almost never tests what comes after.
- **X01 is the only item-11-adjacent vector**, and it tests the delta
  boundary at exactly one point (16384 refused; 16383 accepted is
  untested; no anchor path is shown — wall without door, same as R01's
  missing legal move and N01's missing birth assertion).

## D. What not to consolidate

- **G02 / G03 / G04.** Three different codes (210/211/213) for three
  different genesis failures. Merging them would lose a code. Keep.
- **G01.** It is the minimal log. Its role is to be the smallest valid
  log; folding it into T01 (whose log contains G01's) would lose that
  property.
- **B01 / B02.** Different policies (different genesis) — they cannot
  share a log.
- **The P01+P02+P03 merge, if diagnosability matters more than brevity.**
  Three rules in one vector means one failing vector names three suspects.
  The current split is a legitimate choice; the merge is a judgement call,
  not a clear win.

## E. Bottom line

The set is a good oracle but it is neither minimal nor complete. The
weaknesses are of three kinds: placeholders that put meaning in the
harness (A1), indirect or partial tests (A3–A7), and repetition (A2). The
consolidations worth doing are the ones that also fix something — D01's
three bits, the hardening H01+H02 merge (which also heals half the id
collision) — plus the shared-genesis harness change. And the gaps in
section C are the more important work: the set does not cover the
round-14 features (`acknowledges`, anchors-only), the framing lines, the
D1 polarity, or batches. Writing those vectors matters more than trimming
the ones that exist.
