# Brief 001 — Issue inventory

**Status: brief, issued by the owner 2026-12-03.** The complete list of
issues and opportunities the two agents analyse. Tracked in
`traces/brief-issues.csv` (same ids). Sources: the vectors critique
(`notes/vectors-critique-001.md`), the zone map
(`notes/zone-map-001.md`, `notes/zones-001.md`), the hardware line
(`notes/hardware-line-001.md`), the launch-paths CSV
(`traces/launch-paths.csv`), the principles (`notes/principles-001.md`),
and the owner's decisions (`notes/brief-001-decisions.md`). Each issue
carries the question to answer and what "done" looks like. An issue is
closed only by the owner, on the comparison's evidence — never by an agent
on its own say-so.

## Family V — the 27 vectors (from the critique)

### V-A1 Placeholders: vectors are not self-contained
Source: `reader/python/spec/core-v0.1b.jsonl` (seed `<K>` everywhere);
G04, B02 (policy names that exist only in the harness). Question: how
should a vector carry its policy and seed — embedded in the vector, naming
a spec-defined profile, or runner-supplied defaults with explicit
override? What breaks in each design? Done: a recommendation with the
trade-offs stated, and the exact files that would change.

### V-A2 The GENESIS tax
Source: the same 8-field genesis body in 21 core vectors + 3 hardening;
the 500.00 intake line in 15 vectors; the record-grant line in 7. Question:
design the runner-supplied default genesis and the "funded log" fixture.
What must stay overridable (G02/G03/G04)? What is the measured size saving?
Done: a fixture design and a count of lines saved, with the harness files
named.

### V-A3 N01 — ANSWERED by owner decision, now a rework task
Source: N01 in `reader/python/spec/core-v0.1b.jsonl`; critique §A3. The
owner decided 2026-12-03 that names must not be case-sensitive ("it's a
trap"). N01's indirect proof (a 703 balance refusal) is now beside the
point: the vector must be removed or rewritten, and the names rule needs a
replacement (see CS-1). Question: what should replace N01 — a vector that
proves folding (e.g. `book:Ops` and `book:ops` are the same book, one
balance), or no vector at all? Done: a draft replacement vector (not a
committed change) and the list of files it touches.

### V-A4 D01 tests the 500 check for one bit of three
Source: D01 (`reader/python/spec/core-v0.1b.jsonl`). Question: expand to
three cases in one vector (wrong F, wrong S, wrong O, each refused 500)?
Verify the F and S derivations independently — are they actually computed
the way the spec says? Done: the expanded vector drafted, and a verdict on
whether the F and S derivations are correct as implemented.

### V-A5 Core H02 cites itself
Source: core H02. Question: rewrite the vector so the end cites a position
holding no open begin (or none at all). Does the refusal code stay 603?
Done: a clean rewrite drafted, with the code verified.

### V-A6 H03 never says what action 14 is
Source: hardening H03 (`kernel/v0.1c/vectors/hardening-v0.1c.jsonl`).
Question: document the mechanism — what is action 14, and where is the
action-code vocabulary defined? Is there a registry, or is 14 an
unwritten convention? Done: the mechanism written down, and a verdict on
whether action codes need a registry.

### V-A7 T07 assumes its starting scale
Source: T07. Question: state the scale rule explicitly — where does the
starting scale come from, does it persist, does a later 2-decimal send
still work after widening? Done: the rule stated and tested (by running
the reader, not by asserting).

### V-A8 B01 asserts three births at once
Source: B01. Question: separate the births — is the kind birth and the
property-as-thing birth a kernel rule or a profile rule? Which births are
load-bearing? Done: a verdict per birth, with the code cited.

### V-B1 T03 + T04 merge
Source: T03, T04. T04's log is T03's log + one identical posting line
(refused 602). Question: merge into one vector ("Hold, post, post again")?
Done: a verdict — the merge is safe (T05 already does accept+refusal in
one vector) or a reason it is not.

### V-B2 Hardening H01 + H02 merge
Source: hardening H01, H02. Same rule (F1), two relations (`to`, `is`).
Question: merge into one vector, and what id does it take? The merge also
heals half the id collision. Done: a verdict and a proposed id, noting
that renaming is a spec/record change needing the owner.

### V-B3 D01 expansion
Same as V-A4 (kept as a separate row because it is a consolidation *and*
a coverage fix). Question: as V-A4. Done: as V-A4.

### V-B4 P01 + P02 + P03 merge
Source: P01, P02, P03. One log could run request, grant,
transfer-citing-request (601), over-grant (707). Question: merge, and is
the diagnosability loss (one failing vector, three suspects) worth the
two saved setups? Done: a verdict with the trade-off stated, not smoothed
over.

### V-B5 E01 + E02 merge
Source: E01, E02. E02's src-less reported line can sit in E01's log as an
additional refused line (701). Question: merge? Done: a verdict.

### V-B6 T01 + T02 merge
Source: T01, T02. Intake, send-120-accept, send-600-refuse-703 in one log.
Question: merge? Done: a verdict.

### V-B7 Shared genesis fixture
Same as V-A2 (kept as a separate row because it is a harness change, not a
vector change). Question: as V-A2. Done: as V-A2.

### V-C1 No vector tests `acknowledges`
Source: the round-14 evidence kind (§5.5, d-021). The probe lab tested it;
the conformance set does not. Question: draft the vector(s) — accept,
double-ack refused 611, non-party refused 610, and the loosened contract
(actor-or-grant-holder). Done: drafted vectors, not committed changes.

### V-C2 No vector tests the anchors-only clock; no framing in any vector
Source: d-020; `spec/conformance/` cases 01–06. No vector contains a
`STREAM/1 time` line, or any framing line. Question: draft vectors for
the anchor rule (a windowed grant dead without an anchor; live after one;
an anchor expiring it; a backwards anchor as a log error 203) — and decide
whether framing belongs in the vector format at all, or stays in the
conformance cases. Done: drafted vectors and a verdict on where framing
tests live.

### V-C3 No vector tests the D1 `records` polarity (610)
Source: the Assemble lab's D1 finding. E01 tests `records` with matching
relation and class. Question: draft the vector (c64 + `records` refused
610, and whatever the correct provenance form is once D1's Pack rule is
written). Done: drafted vector(s), noting the D1 decision (keep c64 +
`records` as the record form, note the reader gap).

### V-C4 No vector tests batches
Source: `submit_batch` (all-or-nothing on a deep copy). Question: draft
the vector(s) — a batch with one bad entry refuses all, with the first bad
entry's code. Done: drafted vectors.

### V-C5 No vector tests `actuates`, `anticipates`, `realises`
Source: the evidence links in §5.5. Only `records` (E01) and `under`
(H03) are covered. Question: draft the vectors, or establish that these
links need none (and say why). Done: drafted vectors or a reasoned "none
needed".

### V-C6 Continuation (601) tested for R differing only
Source: P02. Question: draft vectors for F differing and S differing
under continuation. Done: drafted vectors, with the codes verified.

### V-C7 F1 tested for `to` and `is` only
Source: hardening H01, H02. Question: draft vectors for `in` and `may`
continuations skipping the guard. Done: drafted vectors, or a reasoned
case that two relations suffice.

### V-C8 707 tested for amount only
Source: P03. Question: draft vectors for the uses cap and the validity
cap (a child grant outlasting the parent's validity). Done: drafted
vectors.

### V-C9 The phase machine is thin
Source: core H01, H02. Only begin→end and end-without-begin. Question:
draft vectors for double-begin, begin-with-no-end (state, not refusal),
and wrong outcome. Done: drafted vectors.

### V-C10 Only H03 has an entry after a refusal
Source: all 27 vectors' expects. Question: draft at least one vector
where valid entries follow a refused one, proving the log continues
correctly after a journaled refusal. Done: drafted vector(s).

### V-C11 X01 tests the delta boundary at one point
Source: X01. 16384 refused; 16383 accepted untested; no anchor path
shown. Question: draft the boundary vectors (16383 accepted, 16384
refused, the anchor path that makes a large gap legal). Done: drafted
vectors. Note: X01 has no T1 line (unencodable 302) — the drafts must say
which of them are encodable.

### V-D1 What not to consolidate — confirm
Source: critique §D. G02/G03/G04 (different codes), G01 (the minimal log),
B01/B02 (different policies). Question: confirm each non-merge, with the
reason. Done: confirmation or a correction.

### V-ID The H01/H02 id collision
Source: core H01/H02 vs hardening H01/H02; `spec/conformance/
t1-expected.jsonl` (`source` disambiguates). Question: propose the rename
— which side moves, what the new ids are, and every file that must change
(T1 file, vector files, the reader register, the hardening record, the
labs that cite them). Done: a rename proposal (not a rename — a spec
change needs the owner).

## Family CS — case sensitivity (owner decision 2026-12-03)

### CS-1 The folding rule
The owner decided names must not be case-sensitive. Question: fold at
parse (names stored lowercase, as NFC normalisation already does for
Unicode equivalence) or compare-folded (names keep original case, compare
after folding)? Analyse both: which is simpler, which preserves
information, which breaks fewer existing logs, what happens to a log
written before the change that contains both `book:Ops` and `book:ops` as
separate books? Done: a recommendation with the migration question
answered, not deferred.

### CS-2 Blast radius
Source: `reader/python/stream01b/names.py` ("compared exactly"), spec
§5.1, build-specs §2, N01 + its T1 row, reader tests, packs/labels, the
Assemble lab, the direction lab's 128 table. Question: enumerate every
place that assumes case-sensitive names, and what each one becomes. Done:
a complete list with file + line for each, and the change each needs.

### CS-3 The alphabet distinction
The header alphabet's case distinction (A–Z vs a–z are different symbols,
64 symbols) is load-bearing and is NOT part of this decision. Question:
confirm the distinction is real and record it so no future "fix" touches
the alphabet. Done: confirmation with the code cited (`header.py`
`ALPHABET`, `_symbols`).

### CS-4 Decisions-log entry + spec-round proposal
The decision needs a Decisions-log entry (d-039 candidate: "Names fold
case") and a spec-round proposal. Question: draft both — the decision row
(verdict, grounding, reversibility, revisit condition) and the spec-round
text — as proposals for the owner, not as committed changes. Done:
drafts, filed as proposals.

## Family L — launch paths and zones (open questions)

### L-L01 Law-check failure has no refusal code
Source: launch-paths row L0.1; zones Q-Z1; zone-map finding F-Z2. A
construction-time law-check failure raises `AssertionError`. Question:
which zone owns that failure, and what is its record? (Z2 has no log to
write to yet.) Done: a proposal — a code, a journaling place, or a reasoned
case that it needs neither.

### L-ITEM11 Check bits (d-011)
Source: spec item 11; `header.py` docstring (the `_check` parity function
exists but the short header carries no check bits). Question: 14-bit delta
with no short-header check (as built) vs 12-bit delta + two parity bits —
analyse the trade: what the parity bits would catch, what the 2 lost delta
bits cost, and what happens to existing vectors (X01's boundary moves).
Done: an analysis with numbers, not a preference.

### L-D038 Who may write a time anchor?
Source: d-038 (open). Options in the log: (a) only roots, (b) anchors
need a grant over the log, (c) any recorder (current behaviour). Question:
analyse each option against the anchor's role (the only thing that moves
the authority clock) and the F3 findings (one anchor can expire a window).
Done: an analysis per option, with the failure each one permits.

### L-QZ2 The derive probe as a zone (Z4.0 candidate)
Source: zones Q-Z2; zone-map Z4.0. `complete()` runs derive on a deep copy
of the reader — a replay in miniature inside submit. Question: its own
zone or part of Z4? What changes in the cost model either way? Done: a
verdict with the cost implication stated.

### L-QZ3 Serve replay caching
Source: zones Q-Z3; `reader/python/stream01b/server.py` (not yet read).
Question: read `server.py` — in a long-lived process, is the replay cached
or re-run per request? What does that cost, and what would caching change?
Done: a report from the code.

### L-QZ4 Step.limit 708 enforcement
Source: zones Q-Z4. The `step.limit` policy (refusal 708, "step limit
reached") is a zone cost cap of some kind. Question: where is it enforced,
and against which zone's steps? Done: a traced answer from the code.

### L-PROF The profiles
Source: principles P6/P7; the fresh-design plan (Track C). Exhaustive
(today's default, now an option), verified (seal/chain only), fast
(preamble + genesis + last seal), minimal (preamble only). Question: define
each profile exactly — which sub-zones run, which are deferred, what each
deferral costs and risks, and which vectors each profile still catches.
Done: a profile table, per sub-zone, with the vector coverage per profile.

### L-IDENT The identity gate (interface)
Source: the fresh-design plan (Track D). The other conversation owns
authority/identity design; this lab specifies only the gate's shape.
Question: specify the gate — its trigger (which profiles require affirmed
identity), its admission-rule slot, and what an unaffirmed opening records
in its framing lines. Done: the gate specification, with the content left
to the identity design by reference.

### L-SPELL Body spellings (Track A)
Source: the fresh-design plan; zone Z1.4. Question: design the probe —
the same entries in JSON, BitPads and minimal binary, compared across the
27 vectors for identical position and state hash. Which entries, which
vectors, what counts as a pass, what counts as a failure of a spelling?
Done: the probe design (the probe itself is the next piece of work, not
this operation).

### L-WORD Dense instruction word (Track B)
Source: the fresh-design plan; zones Z1, Z0. Question: design the word —
alphabet (the header's 64 symbols), fields (profile, checks, store, time
source, cost budget), decode (fixed-field, total, bounded, no I/O) — and
prove the decode belongs in Z1 by costing it. Done: the word design and
its cost.

### L-ZF Zone findings
Source: zone-map findings F-Z1 (parity defined but unused), F-Z3 (no UTF-8
handling in `lines()`), F-Z4.11 (no fsync, no locking), F-Z1.2
(one-symbol lookahead), F-Z2.6 (chain starts as 64 zero hex characters).
Question: for each finding, is it a defect, a deliberate choice, or a
deferred decision — and what would change it? Done: a verdict per finding.

### L-HW Hardware return addresses
Source: `notes/hardware-line-001.md`. Z4.11+Z4.12 durability first, then
Z3.1 read path, Z2.2 SHA-256 cost, Z1.3 bit order vs little-endian, Z0.2
interpreter start. Question: for each address, which hardware facts change
a launch profile's choices and which are invisible above L4? Apply the
decision rule (a fact enters the contract only if it changes a profile's
choices). Done: a per-address verdict.

### L-CASES The two conformance suites do not overlap
Source: `spec/conformance/` (6 cases, v0a-era) vs the 27 vectors. The cases
test logs (sealed, tampered, broken chain); the vectors test entries. The
anchor rule lives in the gap. Question: should the suites merge, or stay
separate with a named interface? Done: a verdict with the shape of the
interface if they stay separate.

## Family O — opportunities (not just issues)

### O-1 The vectors as oracle for Tracks A/B/C
Source: `notes/vectors-001.md`. Question: for each track, write the exact
oracle test — which vectors, which assertions, what a pass looks like.
Done: three oracle specifications.

### O-2 New vectors for the new work
Source: `notes/vectors-001.md`. Launch profiles, body spellings,
instruction word — in the same vector format as the 27. Question: draft
the vector sets (ids, logs, expects), or establish the format cannot carry
them (and say what format can). Done: drafts or a reasoned "the format
cannot carry this".

### O-3 The cost model (P6)
Source: principles P6; the zone map. Question: build the cost model on the
zones — per-zone cost in steps and compute, per-profile totals, and the
parameters that vary per machine (SHA-256 acceleration, page cache, disk).
Done: a cost table with the varying parameters named.

### O-4 The multi-language contract (P8)
Source: principles P8. Question: what must every init utility and reader,
in every language, satisfy — stated as the spec's pipeline + refusal
vocabulary + trace events, with the conformance vectors as the test? Done:
the contract's contents listed, with the open parts named.

### O-5 The launch contract as the new centre
Source: `notes/parts-001.md`. Question: what does the launch contract
contain — profiles, admission rules, deferrals, the identity gate, the
cost model — and what is its file? Done: the contract's table of contents
and the file it lives in.
