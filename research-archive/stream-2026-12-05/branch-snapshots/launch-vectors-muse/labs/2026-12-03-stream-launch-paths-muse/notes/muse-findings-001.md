# Brief 001 — Muse findings (all 50 issues)

**Agent:** muse. **Base:** main `0a26d6c`. **Date:** 2026-12-03.
**Scope:** the 50 issues in `traces/brief-issues.csv` (V 28, CS 4, L 13, O 5),
plus new issues found during the work (X- ids, family-prefixed).
**Status:** findings, not decisions. Only the owner decides.

## How this file was assembled

Four family reports (V, CS, L, O) were produced in parallel from the same
brief and assembled here by the parent. Finding ids are global, in brief
order: **V = muse-F1–F30, CS = muse-F31–F44, L = muse-F45–F80,
O = muse-F81–F107.** The families' own numbers were offset (CS +30,
L +44, O +80); cross-references inside the text use the global numbers.
The families each invented their own X-muse- ids, which collided, so new
issues are renamed by family: X-CS-1–3, X-L-1–2, X-O-1–8. Where two
families reached the same finding independently, both are kept and the
overlap is noted in the cross-cutting section — that is agreement, not
duplication.

**What the assembler verified independently** (not taken on the families'
word): 27/27 vectors pass and 46 reader tests pass (run from
`reader/python`); the trace vocabulary is 28 fixed `_ev` names in
`kernel.py` and `chain.check` appears 0 times there; the refusal codes are
35 distinct `Refusal(` sites plus 301/302 via `HeaderError`, `LogError`
102/200/201/202/203, and `Refusal(800` nowhere; `STARTER` is identical in
`logfile.py` and `vectors.py` (13 keys — see the correction below);
conformance case 01 is v0a (kernel `fed5b36e…`, `OPEN` line format); spec
§2.4's batch sentence reads verbatim "Each entry in a batch is typed
against the state before the batch"; the law checks are bare `assert`
statements; `names.py` says "compared exactly" and its NFC rule is a gate
(rejects non-NFC, does not normalise); `test_reader.py:44` pins the
case-sensitive behaviour. Two probes were reproduced: the one-line
fold-at-parse patch passes 18/27 vectors, with exactly the 8 spelling-only
failures the CS family lists plus the N01 inversion; the V family's merged
T03T04 and expanded D01 drafts run through the real runner with 0
failures.

**Corrections found during assembly:** (1) `STARTER` has **13** keys, not
14 — the V report says 14 in one place; the O report says 13, and the
assembler's own check confirms 13. (2) The CS family's "8 fail" means 8
spelling-only failures; N01 is a 9th failure — the intended inversion, not
a spelling mismatch. (3) The L and O cost measurements agree in magnitude
but differ in method (L: interpreter start ~110 ms wall; O: Z0 77 ms) —
the cost model should carry ranges, not single constants. (4) The V
family's V-A2 setup counts were re-measured during assembly (script over
both vector files, entry JSON plus its list separator): setup is **48/91
lines (52.7%), 7,740/21,700 bytes (35.7%)**, and **45 lines** collapse to
the fixture — not 50 lines / 8,050 bytes / 47 lines as the V report
said. The note's V-A2 section carries the corrected numbers; the CSV's
muse-F2 row records the verification.

**Verification corrections (Batch 1, 2026-12-03, by muse — independent
re-runs).** Baseline re-run: 27/27 vectors pass, 46 reader tests pass
(0.489s). (1) muse-F2 numbers corrected: setup is **48/91 lines (52.7%),
7,740 bytes**, not 50/91 (54.9%), 8,050 — the note counted 16
intake-as-setup lines where 14 are setup (E01 contributes 3 lines, all
test; E02's, G02's and X01's are the test); collapsible is **45 lines**
(24 standard geneses excluding G03's duplicate test genesis + 14 intake
+ 7 record-grants), not 47. Byte totals are 21,700 raw vs the note's
21,673 (27 bytes = trailing newlines, accounting). The headline survives:
setup is about half the file; a fixture collapses about half the lines.
(2) muse-F3: the draft fails with the quoted pos-3 703 **plus the 2
end-state cascade lines (3 failures total)**, not 1. (3) muse-F37
qualified: the si-units pack today holds **no case-colliding pairs**
(B, J, L, USD, h, kWh, kg, m, s, xs — no lowercase b, no mW/MW); the
B/b, mW/MW point is about SI generally. (4) muse-F40 citation: ALPHABET
is `header.py:12`, not :15 (line 15 is PHASES). (5) muse-F32's (c) "only
N01 changes" and muse-F33's migration arithmetic were **not** re-run (no
(c) implementation exists; no old log with both spellings exists) — the
note already flags (c) as inferred; the mechanism behind F33 is confirmed.
(6) The 5,000-case header round-trip in muse-F40 was not re-run. CSV:
`traces/muse-findings-001.csv` currently carries Batch 1's 18 findings
(muse-F1–F4, muse-F31–F44); it grows per batch.

Labels used throughout: *measured* = from running code or reading a file
(with file:line); *inferred* = follows from named measured claims;
*proposed* = recommendation, owner decides. Severities: blocks / major /
minor / note / not-an-issue. Every finding's status is `open` unless the
standing decisions already cover it.

---

# Family V — the 27 vectors

## V-A1 — Placeholders: vectors are not self-contained

**muse-F1 (major).** The three placeholder policies and the seed
placeholder live only in the runner; the T1 file's policy hashes are
derived from the harness's `STARTER`, and `build-specs.md` (cited as
normative) is not on main.

**Verification (measured).** The three placeholder policies are defined
only in the runner: `vectors.py:_packs()` (lines 21–27) maps
`<starter-profile>`, `<starter-profile-missing-births.books>`, and
`<starter-profile with births.objects=declare-first>` to policy dicts.
`run_vector` substitutes the live `reader.K` for `<K>`, the policy
placeholder with its hash, and adds `rec` = first root to genesis lines.
`reader.K` = `40e3d2d0…63708`, matching the T1 file's seed. The three
policy hashes computed from the runner's `STARTER` match the T1 file
(`<starter-profile>` → `sha256:fdf62358…`, missing-births.books →
`aa168770…`, declare-first → `8918597d…`). So the T1 file is not a
standalone artifact either — its policy hashes are derived from the
harness's `STARTER`, not from anything in the vector files. The `STARTER`
dict is duplicated verbatim in `logfile.py:22–27` and
`vectors.py:15–21` (verified identical, 13 keys — the assembler corrects
the V report's "14 keys" here). And the spec cites `build-specs.md` as
normative source 3 (starter profile, §6), but no `build-specs.md` exists
on main — only the lab copy
(`labs/2026-11-30-v0-1b-direction-claude/files/docs/labs/v01b-direction/
build-specs.md`).

**The three designs, with what breaks in each:**

1. **Keep placeholders + pin the policy hash in the vector file.** Each
   vector's genesis carries `"policy": "sha256:<hex>"` (the hash as
   computed today) and the runner keeps a resolver for substitution.
   Breaks: the hash is opaque — a reader of the vector cannot see the
   policy; a policy change requires re-hashing every vector; but nothing
   structural changes and the T1 file becomes derivable from the vectors
   alone. Smallest change.
2. **Inline the starter policy into every genesis line.** Vectors become
   fully self-contained (no harness lookup). Breaks: each genesis line
   gains a 14-key policy object (~600 bytes × 27 lines ≈ +16 KB, roughly
   doubling the vector files); G04/B02's overrides become diffs against
   the inlined policy, which is harder to read than a named placeholder;
   and the policy is then duplicated 27 times instead of twice — strictly
   worse drift surface than today.
3. **Name a spec-defined profile.** Genesis carries `"policy":
   "<starter-profile>"` and the profile is defined in the spec itself (or
   in `build-specs.md`, moved onto main). Breaks: requires the spec (or
   build-specs) to actually carry the profile definition — today it does
   not on main; the runner still needs a resolver, but the resolver's
   source becomes a spec file instead of a hardcoded dict. This is the
   only design in which the placeholder is a real reference rather than a
   harness secret.

**Recommendation (proposed):** design 3, in two steps: (a) move
`build-specs.md` onto main (it is already cited as normative — its
absence is the deeper defect); (b) define the starter profile there and
keep the `<…>` placeholder form, with the runner resolving from that file.
In the same pass, de-duplicate `STARTER` (single source, imported by both
`vectors.py` and `logfile.py`). Files that would change: `spec/`
(build-specs.md added), `reader/python/stream01b/vectors.py`,
`reader/python/stream01b/logfile.py`. No vector content changes.

**Owner direction (2026-12-03, `notes/owner-direction-batch1-001.md`
§2):** Design 3 is sensible. It depends on the build-specs home question
(muse-F44): the profile definition needs a canonical home, and
build-specs.md has none today.

**Still unknown:** whether the owner wants the profile in the spec or in
build-specs.md. What would settle it: the owner's call on where normative
policy definitions live.

## V-A2 — The GENESIS tax

**muse-F2 (major).** Setup is 48/91 lines (52.7%) and 7,740/21,700 bytes
(35.7%) of the vector files; a named funded fixture collapses 45 lines to
one definition. (Numbers as re-measured during assembly — see the
correction note in the header. Entry bytes count each entry's JSON plus
its list separator.)

**Verification (measured, script over both vector files).** 91 lines total,
21,700 bytes. Genesis: 27 lines in 26 vectors (G02 has none; G03 has
two), 29.7% of lines, 4,186 bytes (19.3%). Of those, 25 are the standard
genesis (in 24 vectors: 21 core + 3 hardening); 2 are non-standard (G04's
`<starter-profile-missing-births.books>`, B02's
`births.objects=declare-first`). Intake-as-setup: 14 lines in 14 vectors
(G01, N01, T01–T07, D01, P02, P03, H01, H03-hardening). Record-grant
lines: 7 (4 core: T06, P01, P02, P03; 3 hardening). Setup total: **48/91
lines (52.7%), 7,740/21,700 bytes (35.7%)**. Lines shaped exactly like
the intake anywhere: 20 (E01 contributes 3, and E02's, G02's and X01's
one each is the test itself, not setup).
(Correction to the critique: "roughly 40%" was close by bytes (35.7%) and
understated by lines; "24 lines need editing" is actually 27 genesis
lines in 26 vectors; "intake in 15 vectors" is 14 vectors as pure setup —
18 vectors carry an intake-shaped line, 20 lines in all.)

**Fixture design (proposed).** A named fixture expanded by the runner
before the vector's own lines; positions in `expect` count from the
expanded log, so no existing position numbers change; the T1 file still
records the fully expanded wire lines. One fixture definition in the
vector file (or a `fixtures.jsonl` beside it):

```json
{"fixture": "funded",
 "genesis": {"clock": "ntp", "log": "log:test", "policy": "<starter-profile>", "roots": ["actor:owner"], "seed": "<K>", "time-unit": "1s", "tz": "UTC"},
 "intake": {"D": 0, "M": 0, "R": "to", "k": "EUR", "m": "500.00", "o": "book:ops", "phase": "instant", "rec": "actor:owner", "s": "outside:EUR", "stored": {"F": 0, "O": 0, "S": 0}},
 "record_for": "<holder>"}
```

Expansion rule: a vector with `"fixture": "funded"` gets the genesis +
intake lines prepended; if it also names `"record_for": "actor:alice"`, a
record-grant line (`may ["record"]` over `log:test` for that holder) is
appended after the intake. Vectors declare the fixture instead of
repeating the lines.

**What must stay overridable:** G02 (no genesis at all — it must not use
the fixture), G03 (two geneses — the second is the test), G04
(non-standard policy genesis), B02 (non-standard policy genesis).
Everything else can use the fixture. G01 (minimal log: genesis + intake)
becomes the fixture's canonical example and should keep its inline lines
as the fixture's documentation, or be rewritten as `"fixture": "funded"`
with no further lines — either way it stays the minimal log.

**Measured saving:** 45 lines collapse to one fixture definition (24
standard geneses + 14 intake-as-setup + 7 record-grants), i.e. 49% of the
file's lines; 7,226 bytes, ≈33% of the file's bytes. Without the
parameterised record-grant (if vectors keep their own record-grant lines),
38 lines / ≈6,050 bytes. Harness files named:
`reader/python/stream01b/vectors.py` (`run_vector` expansion + fixture
loading); the vector files themselves (mechanical rewrite, no semantic
change — every vector's expanded log is byte-identical to today's).

**Owner direction (2026-12-03, `notes/owner-direction-batch1-001.md`
§1, §3):** the 500 EUR funding line is rejected as not universal enough —
the amount is forced only into [120, 600) by T01/T02 and EUR is fully
arbitrary. Open: parameterise the fixture (unit + amount as fixture
parameters, proposed neutral default `unit:u`, amounts unchanged) vs seed
initial balances in GENESIS instead (a spec change, no funding line at
all). Dense, simplified, standardised naming is also requested (profile
`"pr"` suggested; the genesis token undecided; scope — fixture layer
only vs wire-deep — open). The fixture design above is therefore the
shape, not the final tokens.

**Still unknown:** whether the fixture lives in the vector file or a
separate file. What would settle it: the owner's preference; the design
works either way.

## V-A3 — N01 rework (owner decision: names must not be case-sensitive)

**muse-F3 (major).** Replace N01 with a vector that proves folding (a
`book:Ops` send draws from `book:ops` — one balance), not no vector at
all. A no-vector option would leave the decided rule unpinned.

**Verification (measured).** `names.py` compares exactly today.
`test_reader.py:44` asserts the case-sensitive behaviour
(`names.canonical("Book:Ops", "book") == "book:Book:Ops"`) — this test
must change under folding. N01 and G01 share state_hash `af27a1e7…` in the
T1 file (a refused entry leaves state unchanged — the old N01's 703 is
consistent with that). The draft below was run against the current
(case-sensitive) reader and fails exactly as predicted: `N01 pos 3:
expected accept, got refusal 703 (book:Ops has 0 available, less than
1.00)` — proving it only passes once folding lands.

**Draft replacement N01 (verified to fail on the current reader, as it
must until folding is implemented):**

```json
{"id": "N01", "title": "Names fold case: book:Ops is book:ops",
 "lines": [
  {"genesis": {"clock": "ntp", "log": "log:test", "policy": "<starter-profile>", "roots": ["actor:owner"], "seed": "<K>", "time-unit": "1s", "tz": "UTC"}},
  {"D": 0, "M": 0, "R": "to", "k": "EUR", "m": "500.00", "o": "book:ops", "phase": "instant", "rec": "actor:owner", "s": "outside:EUR", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "k": "EUR", "m": "1.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:Ops", "stored": {"F": 0, "O": 0, "S": 0}}],
 "expect": [{"accept": true, "c": 6, "pos": 3}],
 "state": {"books": {"book:acme/EUR": "1.00", "book:ops/EUR": "499.00", "outside:EUR/EUR": "-500.00"}}}
```

Notes on the draft: the wire line keeps the author's spelling `book:Ops`
(the fold canonicalises at read, it does not rewrite the wire); the books
assertion is the folding proof (ops 499.00 — the send drew from
`book:ops`). The draft's T1 row (wire line + state_hash) cannot be
produced until folding is implemented — it must be generated from the
folding reader, not hand-written. Files it touches:
`reader/python/spec/core-v0.1b.jsonl` (replace N01),
`spec/conformance/t1-expected.jsonl` (replace N01's row once folding
lands), `reader/python/stream01b/test_reader.py:44` (the case-sensitive
assertion must change), plus the folding implementation itself (CS-1 —
fold-at-parse vs compare-folded is still open, and this draft is
compatible with either).

**Still unknown:** the folding design (CS-1). What would settle it: the
CS-1 analysis and the owner's decision.

## V-A4 — D01 tests the 500 check for one bit of three

**muse-F4 (minor).** The 500 check is verified for all three bits (F, S,
O); the expanded D01 passes through the runner with 0 failures; the F and
S derivations are correct as implemented. (V-B3 is the same work.)

**Verification (measured).** All three 500 cases confirmed by probe, and
the expanded vector below passes through the real runner (0 failures).
Wrong F: stored F=0 with `src` present → 500 ("header says F=0 S=0 O=0
but the log gives F=1 S=0 O=0"). Wrong S: stored S=0 on a resource `begin`
→ 500. Wrong O: stored O=1 on an owner transfer → 500 (the current D01).
The 500 check is one comparison, `(F, S, O) != (h.F, h.S, h.O)` (kernel
derive section). One asymmetry: the F=1-without-`src` direction is caught
by 701 (E02) before the 500 check, so F's 500 coverage is one-directional
by construction — a stored F=1 with no `src` never reaches the 500
comparison. The assembler reproduced the expanded draft through the runner
independently: 0 failures.

**Verdict on the F and S derivations (measured):** both are computed the
way the spec says. F is derived from `src` presence; S is derived from the
`s` slot's kind-class. The derivations are correct as implemented.

**Draft expanded D01 (verified, 0 failures through `run_vector`):**

```json
{"id": "D01", "title": "Stored bits disagree with derived bits (F, S, O)",
 "lines": [
  {"genesis": {"clock": "ntp", "log": "log:test", "policy": "<starter-profile>", "roots": ["actor:owner"], "seed": "<K>", "time-unit": "1s", "tz": "UTC"}},
  {"D": 0, "M": 0, "R": "to", "k": "EUR", "m": "500.00", "o": "book:ops", "phase": "instant", "rec": "actor:owner", "s": "outside:EUR", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "k": "EUR", "m": "1.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "src": "bank-feed", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "in", "k": "item", "m": "rack-2", "o": "host:b", "phase": "begin", "rec": "actor:owner", "s": "vm-7", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "k": "EUR", "m": "1.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "stored": {"F": 0, "O": 1, "S": 0}}],
 "expect": [{"accept": false, "code": 500, "pos": 3},
            {"accept": false, "code": 500, "pos": 4},
            {"accept": false, "code": 500, "pos": 5}],
 "state": {"books": {"book:ops/EUR": "500.00", "outside:EUR/EUR": "-500.00"}}}
```

**Recommendation (proposed):** replace D01 with the expanded draft. The
three refused entries share one log safely — each is refused, births are
discarded on refusal, and none affects state.

**Still unknown:** nothing material. The F/S derivations are verified.

## V-A5 — Core H02 cites itself

**muse-F5 (note).** Core H02 cites itself, but the 603 fires regardless of
the cited position; all three rewrites give 603.

**Verification (measured).** Core H02 today is GENESIS + an `end` citing
position 2 — itself. All three rewrites give 603: end citing genesis
(pos 1) → 603; end citing nonexistent pos 99 → 603; end citing the intake
(pos 2) with the same c=6 → 603. The 603 check fires regardless of the
cited position — it precedes (or is independent of) the cite-exists check.
So the refusal code stays 603 under any of the rewrites.

**Recommendation (proposed):** rewrite H02 so the end cites the intake —
a live entry holding no open begin. Draft (the end line is the exact line
probed as giving 603):

```json
{"id": "H02", "title": "An end with no begin",
 "lines": [
  {"genesis": {"clock": "ntp", "log": "log:test", "policy": "<starter-profile>", "roots": ["actor:owner"], "seed": "<K>", "time-unit": "1s", "tz": "UTC"}},
  {"D": 0, "M": 0, "R": "to", "k": "EUR", "m": "500.00", "o": "book:ops", "phase": "instant", "rec": "actor:owner", "s": "outside:EUR", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "cites": 2, "k": "EUR", "m": "500.00", "o": "book:ops", "phase": "end", "rec": "actor:owner", "s": "outside:EUR", "stored": {"F": 0, "O": 0, "S": 0}}],
 "expect": [{"accept": false, "code": 603, "pos": 3}],
 "state": {"books": {"book:ops/EUR": "500.00", "outside:EUR/EUR": "-500.00"}}}
```

**Still unknown:** nothing. The 603 is position-independent by
measurement.

## V-A6 — H03 never says what action 14 is

**muse-F6 (minor).** Action 14 is the other-side transfer position (O=1,
R=to(3) → 8+6=14), but there is no action-code registry; `grant`, `pull`,
`bind`, `record` are unwritten conventions.

**Verification (measured).** Action 14 is the other-side transfer
position: c = 64F+32S+16M+8O+2R+D with O=1, R=to(3) → 8+6 = 14. The action
vocabulary is positions 0–127 plus four unenumerated words: `record`
(709/706), `bind` (709), `grant` (re-grant check, `kernel.py:834`),
`pull` (reversal, `kernel.py:850, 867`). No `ACTION_WORDS` set exists
anywhere. The spec mentions action words only as examples in §4.2 (line
131: "action: list of positions (integers) or action words (`record`,
`bind`), sorted") — `grant` and `pull` are not mentioned there at all.
There is no registry: 14 is an unwritten convention, derivable from the
c-formula but nowhere enumerated. Also measured: the `_check` parity
function (`header.py:73`) is defined but used nowhere — it implements the
item-11 alternative (12-bit delta + two parity bits), i.e. dead code for
the unchosen design.

**Verdict:** action codes need a registry (or at minimum an enumeration)
before freeze. A reader of the spec cannot discover that 14 means
"other-side transfer" or that `pull` is a legal grant action — both are
only in code. The F3 probe lab's grant (`f3_clock.py:44`, `may(ALICE,
"book:ops", [14], …)`) is the only place the [14] usage is written down,
and it is a lab, not the spec.

**Recommendation (proposed):** enumerate the four words in spec §4.2 with
their code paths (`record`, `bind`, `grant`, `pull`), and add a positions
table (or a rule stating that a position's meaning is computed from the
c-formula, with 14 worked as the example). Delete or annotate `_check` in
`header.py:73` as the unchosen item-11 alternative. Also see V-C2's C2e
case: no vector tests that a `[6]` grant does not authorise a c=14 act —
the draft for that is in V-C2.

**Still unknown:** whether the owner wants a full positions registry (all
128) or the formula + worked examples. What would settle it: the owner's
call; the formula + examples is the smaller change and is sufficient,
since every position is computable from the formula.

## V-A7 — T07 assumes its starting scale

**muse-F7 (minor).** The scale starts absent, widens to the finest amount
seen, and persists; T07 does not pin the starting scale or persistence.

**Verification (measured).** T07 ("Zero quantity; scale widens") lines:
GENESIS, intake 500.00, send `0` (refused 710), send `0.001` (accepted,
with `"scale": {"EUR": 3}` in the expect). Probe: scales start absent
(`{}` after genesis), become `{'unit:EUR': 2}` after the 500.00 intake, `3`
after 0.001, stay `3` after a later 1.00 send (accepted; books ops
498.999, acme 1.001). Scale widens in `_apply` (`self.scales[unit] =
max(…)`). **The rule, stated:** the scale starts absent, widens to the
finest amount seen, and persists; the "starting scale 2" is inferred from
the first amount, never declared. A later 2-decimal send still works after
widening (measured: the 1.00 send after 0.001 is accepted).

**Correction to the issue's framing:** the scale behaviour *is* pinnable
— the runner supports a per-position `"scale"` expect key (T07 already
uses it at pos 4), so no runner change is needed for that. What T07 does
not pin: the starting scale (the pos-2 intake has no scale assertion) and
persistence (no 2-decimal send after widening).

**Recommendation (proposed):** spec wording fix — state the inference rule
(starts absent, widens to the finest amount seen, persists) and drop or
correct the "starting scale 2" phrasing, which reads as a declaration.
Extend T07 with two additions: a `"scale": {"EUR": 2}` assertion on the
pos-2 intake expect, and a fifth line (a 1.00 send after the 0.001,
accepted) pinning persistence. No runner change needed.

**Still unknown:** nothing material.

## V-A8 — B01 asserts three births at once

**muse-F8 (major, separation verdict).** B01's three births are governed
by different policies (objects vs kinds vs the kernel's property-as-thing
rule); a failure cannot name the axis.

**Verification (measured).** B01's `is` entry (`s: mug-01`, `o: colour`,
`m: blue`, `k: text`) asserts three births at once, governed by different
policies: `thing:mug-01` and `thing:colour` are **births.objects**
(profile rule); `kind:text` is **births.kinds** (profile rule); the
property-as-thing birth — the `is` branch resolving `o` with default kind
`"thing"` — is a **kernel rule**, not a profile rule. Load-bearing: all
three are load-bearing for B01's shape (each tests a different axis), but a
failure cannot name the axis — under `births.objects=declare-first` the
entry is refused 401 (B02's behaviour) and under
`births.kinds=pack-only` the same entry is refused 401 for a different
reason. They should be separated so a failure names the axis.

**Recommendation (proposed):** split B01 into one vector per birth axis
(objects / kinds / property-as-thing), each naming the policy it tests.

**muse-F9 (major, new defect: pack-only makes genesis impossible).**
Under `births.kinds=pack-only`, GENESIS itself is refused 401 ("kind
actor is not declared (births.kinds)") — kinds `actor` and `log` are not
seed kinds and packs can only bind after GENESIS, so no log can start. The
strict end of the births.kinds ladder (spec §6, via build-specs.md) is
unreachable as shipped, and no vector covers it (no vector uses
`births.kinds=pack-only`).

**Recommendation (proposed):** fix the pack-only ladder — either the
starter profile (or the kernel) must declare `actor` and `log` (and
`book`?) as seed kinds so a pack-only log can start, or the genesis check
must exempt the genesis's own kinds. Needs an owner decision (spec + code
change).

**muse-F10 (major, new defect: refused GENESIS partially mutates state).**
After the 401, `self.policy`, `self.roots`, and `self.log` are already
assigned (`_genesis` assigns them before the `_ensure_kind` calls that can
refuse), so the next entry fails 403 ("actor:owner is not known to this
log") instead of 210 ("first entry must be GENESIS"). A wrong-seed GENESIS
(200) leaves nothing — the mutation is specific to the 401 path.

**Recommendation (proposed):** fix the partial mutation — move the
`_ensure_kind` checks before the state assignments in `_genesis`, or roll
back on refusal.

**Still unknown (V-A8):** which seed kinds the pack-only ladder should
carry. What would settle it: the owner's decision on the seed-kind set.

## V-B1 — T03 + T04 merge

**muse-F11 (note).** Merge T03 and T04; T04's log is T03's log plus one
identical posting line (refused 602), so the merge loses nothing.

**Verification (measured).** Merged vector passes through the real
runner, 0 failures (probe 3).

**Recommendation (proposed):** merge. Draft (verified):

```json
{"id": "T03T04", "title": "Hold, post, post again",
 "lines": [GENESIS, INTAKE-500.00,
  {"D": 0, "M": 1, "R": "to", "k": "EUR", "m": "100.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "cites": 3, "k": "EUR", "m": "100.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "cites": 3, "k": "EUR", "m": "100.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "stored": {"F": 0, "O": 0, "S": 0}}],
 "expect": [{"accept": true, "c": 22, "pos": 3, "state": {"reserved": {"book:ops/EUR": "100.00"}}},
            {"accept": true, "c": 6, "link": "sigma", "pos": 4},
            {"accept": false, "code": 602, "pos": 5}],
 "state": {"books": {"book:acme/EUR": "100.00", "book:ops/EUR": "400.00"}, "reserved": {"book:ops/EUR": "0"}}}
```

(GENESIS and INTAKE lines are the standard ones used throughout; written
out in full in the other drafts below.)

## V-B2 — Hardening H01 + H02 merge

**muse-F12 (note).** Merge hardening H01 and H02, and take id **`F1`** —
the merge heals half the id collision (see V-ID), and a finding-based id
is more meaningful than a sequence number. The merged vector is the F1
finding in one log.

**Verification (measured).** Merged vector passes through the real
runner, 0 failures (probe 3). Same rule (F1), two relations (`to`, `is`).
Draft (verified as `H01H02`; only the id changes):

```json
{"id": "F1", "title": "F1: other-side continuations skip no guard (to and is)",
 "lines": [GENESIS, INTAKE-500.00,
  {"D": 0, "M": 0, "R": "may", "k": ["record"], "o": "log:test", "phase": "instant", "rec": "actor:owner", "s": "actor:mallory", "stored": {"F": 0, "O": 1, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "k": "EUR", "m": "10.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "cites": 4, "k": "EUR", "m": "10.00", "o": "book:acme", "phase": "instant", "rec": "actor:mallory", "s": "book:ops", "stored": {"F": 0, "O": 1, "S": 0}},
  {"D": 0, "M": 0, "R": "is", "m": "red", "o": "thing:colour", "phase": "instant", "rec": "actor:owner", "s": "thing:vault", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "is", "cites": 6, "m": "blue", "o": "thing:colour", "phase": "instant", "rec": "actor:mallory", "s": "thing:vault", "stored": {"F": 0, "O": 1, "S": 0}}],
 "expect": [{"accept": true, "pos": 1}, {"accept": true, "pos": 2}, {"accept": true, "pos": 3}, {"accept": true, "pos": 4},
            {"accept": false, "code": 705, "pos": 5},
            {"accept": true, "pos": 6},
            {"accept": false, "code": 705, "pos": 7}],
 "state": {"books": {"book:acme/EUR": "10.00", "book:ops/EUR": "490.00"}, "reg": {"thing:vault/colour": "red"}}}
```

Renaming is a spec/record change needing the owner (see V-ID for the
full file list).

## V-B3 — D01 expansion

**muse-F13 (note).** Same work as V-A4. Covered there; cross-reference.
**Recommendation:** as V-A4 (replace D01 with the expanded draft).

## V-B4 — P01 + P02 + P03 merge

**muse-F14 (note).** Merge P01, P02, P03 into one log that runs request
(accept c=20), grant-settle (accept c=12, link "sigma nu"),
transfer-citing-the-settled-request (refuse 601), over-grant (refuse 707).

**Verification (measured).** Merged vector passes through the real
runner, 0 failures (probe 3).

**The diagnosability trade-off, stated not smoothed over:** merging costs
one failing vector with three suspects instead of three vectors each with
one. The loss is smaller than it looks because the runner reports
per-position failures with expected vs got code — measured: with a
deliberately wrong expect at pos 6 the runner reported `P01P02P03 pos 6:
expected code 602, got 601 (20 and 6 differ in bits a continuation can't
change (0000010))`. What is genuinely lost: the vector id no longer names
which of the three behaviours failed; a reader of a failure must read the
position. The gain: two saved setups (genesis + intake + record-grant, ~3
lines each) and one log that pins the ordering — the transfer citing the
settled request gives 601 because the R-difference check precedes the
settled check, which only a merged log can show. Worth it.

**Recommendation (proposed):** merge. Draft (verified):

```json
{"id": "P01P02P03", "title": "The grant lifecycle: request, grant, wrong settlement, over-grant",
 "lines": [GENESIS, INTAKE-500.00,
  {"D": 0, "M": 0, "R": "may", "k": ["record"], "m": null, "o": "log:test", "phase": "instant", "rec": "actor:owner", "s": "actor:alice", "stored": {"F": 0, "O": 1, "S": 0}},
  {"D": 0, "M": 1, "R": "may", "k": [6], "m": "50.00", "o": "book:ops", "phase": "instant", "rec": "actor:alice", "s": "actor:alice", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "may", "cites": 4, "k": [6], "m": "50.00", "o": "book:ops", "phase": "instant", "rec": "actor:owner", "s": "actor:alice", "stored": {"F": 0, "O": 1, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "cites": 4, "k": "EUR", "m": "1.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "may", "k": [6], "m": "80.00", "o": "book:ops", "phase": "instant", "rec": "actor:alice", "s": "actor:bob", "stored": {"F": 0, "O": 1, "S": 0}}],
 "expect": [{"accept": true, "c": 12, "pos": 3},
            {"accept": true, "c": 20, "pos": 4},
            {"accept": true, "c": 12, "link": "sigma nu", "pos": 5},
            {"accept": false, "code": 601, "pos": 6},
            {"accept": false, "code": 707, "pos": 7}],
 "state": {"grants": [{"actions": [6], "holder": "actor:alice", "limit": "50.00", "over": "book:ops"}],
           "books": {"book:ops/EUR": "500.00", "outside:EUR/EUR": "-500.00"}}}
```

## V-B5 — E01 + E02 merge

**muse-F15 (note).** Merge E01 and E02; E02's src-less reported line sits
in E01's log as an additional refused line (701) with no interference.

**Verification (measured).** Merged vector passes through the real
runner, 0 failures (probe 3). Draft (verified):

```json
{"id": "E01E02", "title": "Record a reported line, not twice; a reported line without a source",
 "lines": [GENESIS,
  {"D": 0, "M": 0, "R": "to", "k": "EUR", "m": "500.00", "o": "book:ops", "phase": "instant", "rec": "actor:owner", "s": "outside:EUR", "src": "bank-feed", "stored": {"F": 1, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "ev": {"records": [2]}, "k": "EUR", "m": "500.00", "o": "book:ops", "phase": "instant", "rec": "actor:owner", "s": "outside:EUR", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "ev": {"records": [2]}, "k": "EUR", "m": "500.00", "o": "book:ops", "phase": "instant", "rec": "actor:owner", "s": "outside:EUR", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "k": "EUR", "m": "500.00", "o": "book:ops", "phase": "instant", "rec": "actor:owner", "s": "outside:EUR", "stored": {"F": 1, "O": 0, "S": 0}}],
 "expect": [{"accept": true, "c": 70, "partition": "observed", "pos": 2},
            {"accept": true, "c": 6, "link": "records", "pos": 3},
            {"accept": false, "code": 611, "pos": 4},
            {"accept": false, "code": 701, "pos": 5}],
 "state": {"books": {"book:ops/EUR": "500.00"}, "observed": {"book:ops/EUR": "500.00"}}}
```

Note: the last line is E02's line — identical to the pos-2 line minus
`src` — which is why it gives 701 rather than being a duplicate.

## V-B6 — T01 + T02 merge

**muse-F16 (note).** Merge T01 and T02, including the V-C10 extension —
one log that also proves the log continues correctly after a journaled
refusal.

**Verification (measured).** Merged vector passes through the real
runner, 0 failures (probe 3); the C10 extension (a valid send after the
refusal) also passes, 0 failures (probe 4). Draft (verified):

```json
{"id": "T01T02", "title": "Send from one's own book; overdraw refused; send again",
 "lines": [GENESIS, INTAKE-500.00,
  {"D": 0, "M": 0, "R": "to", "k": "EUR", "m": "120.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "k": "EUR", "m": "600.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "k": "EUR", "m": "120.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "stored": {"F": 0, "O": 0, "S": 0}}],
 "expect": [{"accept": true, "c": 6, "pos": 3},
            {"accept": false, "code": 703, "pos": 4},
            {"accept": true, "c": 6, "pos": 5}],
 "state": {"books": {"book:acme/EUR": "240.00", "book:ops/EUR": "260.00", "outside:EUR/EUR": "-500.00"}}}
```

## V-B7 — Shared genesis fixture

**muse-F17 (note).** Same work as V-A2. Covered there; cross-reference.
**Recommendation:** as V-A2.

## V-C1 — No vector tests `acknowledges`

**muse-F18 (minor).** The `acknowledges` behaviour is confirmed by probe;
the draft below pins it, and the spec needs the entry-state vocabulary
defined.

**Verification (measured, round 2 + round 4, all through the runner).**
Setup facts the draft must get right: a book named `book:acme` does
**not** birth `actor:acme` — principals are born only by filling a
principal slot, so acme's first ack attempt failed 403 ("actor:acme is not
known to this log"). A pull grant alone does not give the right to write
to the log — acme with a pull grant still failed 709 ("holds no right to
write to this log"). An acknowledger needs **both** a record grant (to
write) **and** a grant over `s` or `o` (to be a party). Alice with record
+ pull over `book:ops` → accept c=2. Mallory with record only → 610 ("not
a party"). Owner acknowledging GENESIS → 610. Second ack of the same
entry → 611 ("#5 is already acknowledged"). Ack of a settled request →
610 (no longer live); ack of a live pending request → accept (see the
critique correction in the V family introduction). One drafting trap,
measured: a refusal case whose `stored` bits are wrong is refused 500
before the intended check runs — mallory's ack with stored O=0 gave 500
("header says F=0 S=0 O=0 but the log gives F=0 S=0 O=1") because she does
not own the receipt; the draft below carries stored O=1 for her ack.

**Recommendation (proposed):** adopt the draft below. One spec sentence is
also needed: define the entry-state vocabulary (live / settled / done /
undone / retired) in §5.5, and state explicitly whether a live pending
item may be acknowledged (the code allows it; the spec's "live
establishment" is ambiguous on the point).

**Draft (verified, 0 failures through `run_vector`):**

```json
{"id": "C1", "title": "Acknowledging a live entry, and the refusals around it",
 "lines": [
  {"genesis": {"clock": "ntp", "log": "log:test", "policy": "<starter-profile>", "roots": ["actor:owner"], "seed": "<K>", "time-unit": "1s", "tz": "UTC"}},
  {"D": 0, "M": 0, "R": "to", "k": "EUR", "m": "500.00", "o": "book:ops", "phase": "instant", "rec": "actor:owner", "s": "outside:EUR", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "may", "k": ["record"], "m": null, "o": "log:test", "phase": "instant", "rec": "actor:owner", "s": "actor:alice", "stored": {"F": 0, "O": 1, "S": 0}},
  {"D": 0, "M": 0, "R": "may", "k": ["pull"], "m": "10.00", "o": "book:ops", "phase": "instant", "rec": "actor:owner", "s": "actor:alice", "stored": {"F": 0, "O": 1, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "k": "EUR", "m": "10.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "is", "ev": {"acknowledges": [5]}, "k": "text", "m": "seen", "o": "thing:ack", "phase": "instant", "rec": "actor:alice", "s": "thing:receipt-5", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "is", "ev": {"acknowledges": [5]}, "k": "text", "m": "seen-again", "o": "thing:ack", "phase": "instant", "rec": "actor:alice", "s": "thing:receipt-5", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "may", "k": ["record"], "m": null, "o": "log:test", "phase": "instant", "rec": "actor:owner", "s": "actor:mallory", "stored": {"F": 0, "O": 1, "S": 0}},
  {"D": 0, "M": 0, "R": "is", "ev": {"acknowledges": [5]}, "k": "text", "m": "seen", "o": "thing:ack", "phase": "instant", "rec": "actor:mallory", "s": "thing:receipt-5", "stored": {"F": 0, "O": 1, "S": 0}},
  {"D": 0, "M": 0, "R": "is", "ev": {"acknowledges": [1]}, "k": "text", "m": "seen", "o": "thing:ack", "phase": "instant", "rec": "actor:owner", "s": "thing:receipt-1", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 1, "R": "may", "k": [6], "m": "50.00", "o": "book:ops", "phase": "instant", "rec": "actor:alice", "s": "actor:alice", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "may", "cites": 11, "k": [6], "m": "50.00", "o": "book:ops", "phase": "instant", "rec": "actor:owner", "s": "actor:alice", "stored": {"F": 0, "O": 1, "S": 0}},
  {"D": 0, "M": 0, "R": "is", "ev": {"acknowledges": [11]}, "k": "text", "m": "seen", "o": "thing:ack", "phase": "instant", "rec": "actor:owner", "s": "thing:receipt-11", "stored": {"F": 0, "O": 0, "S": 0}}],
 "expect": [{"accept": true, "c": 12, "pos": 4},
            {"accept": true, "c": 6, "pos": 5},
            {"accept": true, "c": 2, "pos": 6},
            {"accept": false, "code": 611, "pos": 7},
            {"accept": true, "c": 12, "pos": 8},
            {"accept": false, "code": 610, "pos": 9},
            {"accept": false, "code": 610, "pos": 10},
            {"accept": true, "c": 20, "pos": 11},
            {"accept": true, "c": 12, "link": "sigma nu", "pos": 12},
            {"accept": false, "code": 610, "pos": 13}],
 "state": {"books": {"book:acme/EUR": "10.00", "book:ops/EUR": "490.00", "outside:EUR/EUR": "-500.00"}}}
```

**Still unknown:** whether a live pending item may be acknowledged (spec
wording). What would settle it: one sentence from the owner in §5.5.

## V-C2 — No vector tests the anchors-only clock; no framing in any vector

**muse-F19 (major).** The anchors-only clock (decided round 14) has no
vector; no vector contains any framing line, and the vector format cannot
express one yet.

**Verification (measured, via `Reader.open` with framing lines).**
Grant: `may` to alice over `book:ops`, k=**[14]**, `valid: {until:
2000}`. No anchor, alice acts → 705 (dead zone). Anchor `t=1500` (inside
window) → accept c=14 (books ops 490, acme 10). Anchor `t=2500` (past
`until`) → 705. Anchor exactly `t=2000` (= `until`) → accept (the check
is strict `time > until`). Backwards anchor (`t=2000` then `t=1000`) →
`LogError` 203 — a log error, not an entry refusal; `open()` raises and
stops. Critical subtlety, measured: my first probe used k=**[6]** and all
three cases gave 705 for the wrong reason — a `[6]` grant does not
authorise an other-side act. With a live anchor inside the window, k=[6]
→ 705, k=[14] → accept c=14, k=[6,14] → accept c=14 (verified in a
dedicated probe). The F3 probe lab's grant is k=[14] (`f3_clock.py:44`) —
that is the only place the [14] usage is written down. No vector contains
a `STREAM/1 time` line, or any framing line: `run_vector`
(`vectors.py:39`) writes only the kernel preamble, and all vector lines
are dicts through `writer.line_of`. The conformance cases 01–06 are
v0a-era wire (timestamps + seal segments, kernel `fed5b36e…`) with no
`time t=` lines anywhere — they test framing/sealing, not reader
semantics.

**Verdict on where framing tests live (proposed):** framing belongs in the
vector format, not only in the conformance cases. The anchor rule is a
reader rule (F3, decided round 14); the conformance cases cannot test it
because they predate the v0.1b vector format. Format extension proposed: a
vector line may be a string `"STREAM/1 time t=<n>"`, passed through
verbatim by `run_vector`; framing lines take no position. (Alternative: a
dict `{"framing": "time", "t": 1500}` — the string form is recommended
because it matches the wire exactly, one less translation.)

**Draft vectors (behaviour verified by probe; the vectors themselves need
the format extension above to run):**

- **C2a (dead without an anchor):** GENESIS, intake, record-grant alice,
  windowed grant k=[14] `valid:{until:2000}`, then alice's other-side act
  (10.00 ops→acme) → **705**.
- **C2b (live after one):** same log + framing line `STREAM/1 time
  t=1500` before the act → **accept c=14**.
- **C2c (anchor expiring it):** same log + framing line `STREAM/1 time
  t=2500` → **705**.
- **C2d (boundary):** same log + framing line `STREAM/1 time t=2000`
  (exactly `until`) → **accept c=14**.
- **C2e (the grant must cover action 14):** same log as C2b but the grant
  is k=[6] → **705** (verified). This case is the one that would have been
  missed: a `[6]` grant + live anchor still refuses.
- **C2f (backwards anchor):** a log whose framing lines run `t=2000` then
  `t=1000` → **LogError 203** (a log error, not an entry refusal —
  express it as a conformance-style case, since a vector's expects are
  per-entry).

**Still unknown:** the format-extension decision (string vs dict framing
line). What would settle it: the owner's call; the behaviour is verified
either way.

## V-C3 — No vector tests the D1 `records` polarity (610)

**muse-F20 (major).** The D1 record form (c64 + `records`, decided by the
owner) is refused 610 by r3; the draft pins both the refusal and the
src-less acceptance that bounds the gap.

**Verification (measured).** Dispatch record (reported `in`, no location,
`src: dispatch-source`) → accept c=64. CAPTURE c64 + `records` citing the
dispatch → 610 ("records: turns a reported entry into an enacted one of
the same relation and class"). The `records` contract
(`kernel.py:727–735`) requires tF==1 (cited is reported), F==0 (this entry
is enacted in the log), tR==R, tS==S. The D1 CAPTURE is c64 — F=1
(world/reported, it carries `src: worker-1`) — so it fails the F==0
requirement. Sharp nuance, measured: a **src-less** CAPTURE citing the
same dispatch is **accepted** (c=0, link "records") — all four contract
conditions hold. So the refusal is specific to the c64 (F=1) shape the D1
decision specifies; the gap is exactly the F bit, and the fix (if ever
wanted) is either a src-less CAPTURE or a `records` contract change —
neither is decided, and the D1 decision (keep c64 + `records`, note the
reader gap) stands.

**Recommendation (proposed):** adopt the draft below — it pins both the
refusal (the decided form) and the src-less acceptance (the boundary of
the gap), so a future reader change is caught.

**Draft (verified, 0 failures through `run_vector`):**

```json
{"id": "D1", "title": "A CAPTURE records a Dispatch (and a src-less one does)",
 "lines": [
  {"genesis": {"clock": "ntp", "log": "log:test", "policy": "<starter-profile>", "roots": ["actor:owner"], "seed": "<K>", "time-unit": "1s", "tz": "UTC"}},
  {"D": 0, "M": 0, "R": "in", "o": "boundary:prep", "phase": "instant", "rec": "actor:owner", "s": "thing:dispatch-7", "src": "dispatch-source", "stored": {"F": 1, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "in", "ev": {"records": [2]}, "k": "item", "m": "bay-3", "o": "boundary:worker", "phase": "instant", "rec": "actor:owner", "s": "thing:dispatch-7", "src": "worker-1", "stored": {"F": 1, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "in", "ev": {"records": [2]}, "k": "item", "m": "bay-3", "o": "boundary:worker", "phase": "instant", "rec": "actor:owner", "s": "thing:dispatch-7", "stored": {"F": 0, "O": 0, "S": 0}}],
 "expect": [{"accept": true, "c": 64, "pos": 2},
            {"accept": false, "code": 610, "pos": 3},
            {"accept": true, "c": 0, "link": "records", "pos": 4}],
 "state": {"members": {"boundary:worker": ["thing:dispatch-7"]}}}
```

**Still unknown:** the D1 Pack rule (when it is written, the correct
provenance form may change). What would settle it: the Pack rule; until
then this vector pins the decided form and its gap.

## V-C4 — No vector tests batches

**muse-F21 (major).** Spec/code disagreement — the vector cannot be
finalised until the batch semantics are decided.

**Verification (measured, via `Reader.open`, batch lines sharing a `batch`
id).** Batch [valid 120, overdraw 600] → both refused 703 ("batch refused:
entry 4 (703…)"), state unchanged — the all-or-nothing part works, and
the first bad entry's code is reported. Batch [500 ops→acme, 500
acme→bob] → **both accepted** (books ops 0, acme 0, bob 500) — the second
entry sees the first's effects. Spec §2.4 says "Each entry in a batch is
typed against the state before the batch", but `submit_batch`
(`kernel.py:355–371`) submits sequentially on a deep copy. The code's
behaviour (sequential + atomic rollback on any refusal) is the more useful
of the two; the spec's sentence describes snapshot semantics that do not
exist.

**Recommendation (proposed):** decide the semantics first (owner).
Proposed: adopt the code's behaviour and correct spec §2.4 to describe it
(each entry typed against the state after the previous entry in the batch;
the whole batch rolls back on any refusal, reported with the first bad
entry's code). Then adopt the draft below, which pins exactly that
behaviour. The draft is verified by probe, not by the runner —
`run_vector` submits lines individually and has no batch path; either the
runner gains batch support (lines sharing a `batch` id submitted together)
or the batch vectors live as conformance-style cases.

**Draft (behaviour verified by probe):**

- **Case 1 — one bad entry refuses all:** GENESIS, intake 500.00, then
  batch `b1`: send 120 ops→acme (valid) + send 600 ops→acme (overdraw) →
  both refused 703; final books ops 500, outside −500.
- **Case 2 — a dependent entry sees the first's effects:** GENESIS,
  intake 500.00, then batch `b2`: send 500 ops→acme + send 500 acme→bob
  → both accepted c=6; final books ops 0, acme 0, bob 500. (Under snapshot
  semantics this case would refuse the second entry 703 — that is
  precisely what the vector discriminates.)

**Still unknown:** the semantics decision (sequential vs snapshot) and the
runner path for batch vectors. What would settle them: the owner's
decision on §2.4, then a runner change.

## V-C5 — No vector tests `actuates`, `anticipates`, `realises`

**muse-F22 (minor).** The three remaining evidence links in §5.5 are
verified by probe; the draft pins all three in one log and needs no new
format.

**Verification (measured).** `actuates` accepted (c=70 — a reported `to`
carrying `ev: {actuates: [3]}` and `outcome: completed`), second
`actuates` of the same intent → 611. `anticipates` accepted (c=22 — a
pending `to` with `model` and `horizon`), without model/horizon → 610.
`realises`: the pending item P and the observation Q must be **separate
positions** — my first probe conflated them and got 601; corrected (P at
pos 9, Q at pos 10, settle citing P with `ev: {realises: [10]}`) → accept
c=6, books ops 280 / acme 220, observed ops −200 / acme +200. The draft
below pins all three links in one log; it needs no new format.

**Recommendation (proposed):** adopt the draft. No "none needed" case —
these are evidence links in §5.5 alongside `records` (E01) and `under`
(H03), and only `records`/`under` are covered today.

**Draft (verified, 0 failures through `run_vector`):**

```json
{"id": "C5", "title": "actuates, anticipates, realises",
 "lines": [GENESIS, INTAKE-500.00,
  {"D": 0, "M": 1, "R": "to", "k": "EUR", "m": "100.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "ev": {"actuates": [3]}, "k": "EUR", "m": "100.00", "o": "book:acme", "outcome": "completed", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "src": "bank-feed", "stored": {"F": 1, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "ev": {"actuates": [3]}, "k": "EUR", "m": "100.00", "o": "book:acme", "outcome": "completed", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "src": "bank-feed", "stored": {"F": 1, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "k": "EUR", "m": "120.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 1, "R": "to", "ev": {"anticipates": [6]}, "horizon": "2027-01", "k": "EUR", "m": "50.00", "model": "linear-trend", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 1, "R": "to", "ev": {"anticipates": [6]}, "k": "EUR", "m": "50.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 1, "R": "to", "k": "EUR", "m": "100.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "k": "EUR", "m": "100.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "src": "bank-feed", "stored": {"F": 1, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "cites": 9, "ev": {"realises": [10]}, "k": "EUR", "m": "100.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "stored": {"F": 0, "O": 0, "S": 0}}],
 "expect": [{"accept": true, "c": 22, "pos": 3},
            {"accept": true, "c": 70, "pos": 4},
            {"accept": false, "code": 611, "pos": 5},
            {"accept": true, "c": 6, "pos": 6},
            {"accept": true, "c": 22, "pos": 7},
            {"accept": false, "code": 610, "pos": 8},
            {"accept": true, "c": 22, "pos": 9},
            {"accept": true, "c": 70, "pos": 10},
            {"accept": true, "c": 6, "pos": 11}],
 "state": {"books": {"book:acme/EUR": "220.00", "book:ops/EUR": "280.00", "outside:EUR/EUR": "-500.00"},
           "observed": {"book:acme/EUR": "200.00", "book:ops/EUR": "-200.00"}}}
```

## V-C6 — Continuation (601) tested for R differing only

**muse-F23 (minor).** The F leg of the continuation check is pinnable;
the S leg is structurally unreachable by construction — do not draft it,
note it in the spec instead.

**Verification (measured).** F differing → 601, with the reason naming
the bit ("22 and 70 differ in bits a continuation can't change
(1000000)"). R differing → 601 (already pinned by the merged
P01+P02+P03, pos 6: the transfer citing the settled request). S differing:
**structurally unreachable**, by construction — S is a function of the `s`
slot's kind-class, the class is fixed at birth, and the continuation's
same-slots rule forces the same `s`; and a stored-S lie is caught by the
500 check before the continuation check runs (measured: an S-differing
attempt hit 500 first). So of the 601 check's bits
(`CONTINUATION_BITS = 0b0011001`, i.e. D, O, M are permitted): F and R can
fire, S cannot, D/M/O are allowed by design.

**Recommendation (proposed):** adopt the F-leg draft below; do **not**
draft an S-leg vector (it cannot be written — no construction reaches it);
add a spec note that the S bit in the continuation rule is unreachable by
construction, so a future reader that changes the S derivation knows the
check's S leg is dead.

**Draft (verified, 0 failures through `run_vector`):**

```json
{"id": "C6", "title": "A continuation may not change F",
 "lines": [GENESIS, INTAKE-500.00,
  {"D": 0, "M": 1, "R": "to", "k": "EUR", "m": "100.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "stored": {"F": 0, "O": 0, "S": 0}},
  {"D": 0, "M": 0, "R": "to", "cites": 3, "k": "EUR", "m": "100.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "src": "bank-feed", "stored": {"F": 1, "O": 0, "S": 0}}],
 "expect": [{"accept": false, "code": 601, "pos": 4}],
 "state": {"books": {"book:ops/EUR": "500.00", "outside:EUR/EUR": "-500.00"}, "reserved": {"book:ops/EUR": "100.00"}}}
```

## V-C7 — F1 tested for `to` and `is` only

**muse-F24 (major).** The `in` authority guard and the `may` authority
guard are both unpinned; the check ordering matters (702 preempts 705 for
a different-boundary placement).

**Verification (measured) — `in`.** Relation counts across the 27 vectors:
`to` 41, `may` 14, `in` 5, `is` 4. `in` is covered by R01 (second-place
702) and core H01/H02 (begin/end) — but no vector tests the `in`
authority guard (705). The guard's behaviour, measured: mallory's
`in`-continuation citing the owner's placement → 705; mallory's `in`-entry
with no cites, after the owner's placement → 705 ("actor:mallory has no
authority over host:b"). Two ordering facts, both measured: (a) placing an
already-placed resource into a **different** boundary gives **702** before
the guard is reached ("item:vm-7 is a resource and is already in host:b")
— so the guard is only directly testable via a same-boundary re-placement;
(b) placing one's **own fresh** resource into a fresh boundary is
**accepted** — the placer births both the member and the boundary and owns
both, so no authority is needed (spec §5 line 191: "putting any member
into a boundary the actor does not own needs that boundary's authority" —
here the actor owns the boundary by birthing it). The kernel's boundary
check is `kernel.py:857–862` ("Putting even one's own member into someone
else's boundary needs that boundary's authority").

**Verification (measured) — `may`.** Mallory's `may`-continuation (same
`s` as the cited grant, `s=actor:alice`, cites 4) → 705; her `may` with no
cites → 705 (the may guard fires regardless of link). Note the drafting
trap: a continuation must name the same `s`/`o`/`k` as the cited entry —
my first probe used `s=actor:bob` and got 601, not 705, because the
continuation check fired first.

**Recommendation (proposed):** adopt both drafts. Two relations do not
suffice — `in` and `may` exercise different guards (the boundary check at
`kernel.py:857` and the may guard), and neither is pinned today.

**Draft C7a (verified, 0 failures through `run_vector`):**

```json
{"id": "C7a", "title": "Placing a resource in a boundary one does not control",
 "lines": [GENESIS,
  {"D": 0, "M": 0, "R": "may", "k": ["record"], "m": null, "o": "log:test", "phase": "instant", "rec": "actor:owner", "s": "actor:mallory", "stored": {"F": 0, "O": 1, "S": 0}},
  {"D": 0, "M": 0, "R": "in", "k": "item", "m": "rack-2", "o": "host:b", "phase": "instant", "rec": "actor:owner", "s": "vm-7", "stored": {"F": 0, "O": 0, "S": 1}},
  {"D": 0, "M": 0, "R": "in", "k": "item", "m": "rack-9", "o": "host:c", "phase": "instant", "rec": "actor:mallory", "s": "vm-8", "stored": {"F": 0, "O": 0, "S": 1}},
  {"D": 0, "M": 0, "R": "in", "k": "item", "m": "rack-2", "o": "host:b", "phase": "instant", "rec": "actor:mallory", "s": "vm-7", "stored": {"F": 0, "O": 1, "S": 1}}],
 "expect": [{"accept": true, "c": 12, "pos": 2},
            {"accept": true, "c": 32, "pos": 3},
            {"accept": true, "c": 32, "pos": 4},
            {"accept": false, "code": 705, "pos": 5}],
 "state": {"members": {"host:b": ["item:vm-7"], "host:c": ["item:vm-8"]}}}
```

(Pos 4 pins the birth-ownership rule: mallory may place her own fresh
vm-8 into a boundary she births. Pos 5 pins the guard: the same-boundary
re-placement of another's resource.)

**Draft C7b (verified, 0 failures through `run_vector`):**

```json
{"id": "C7b", "title": "A grant-continuation by a principal with no authority over the book",
 "lines": [GENESIS, INTAKE-500.00,
  {"D": 0, "M": 0, "R": "may", "k": ["record"], "m": null, "o": "log:test", "phase": "instant", "rec": "actor:owner", "s": "actor:mallory", "stored": {"F": 0, "O": 1, "S": 0}},
  {"D": 0, "M": 0, "R": "may", "k": [6], "m": "50.00", "o": "book:ops", "phase": "instant", "rec": "actor:owner", "s": "actor:alice", "stored": {"F": 0, "O": 1, "S": 0}},
  {"D": 0, "M": 0, "R": "may", "cites": 4, "k": [6], "m": "80.00", "o": "book:ops", "phase": "instant", "rec": "actor:mallory", "s": "actor:alice", "stored": {"F": 0, "O": 1, "S": 0}}],
 "expect": [{"accept": true, "c": 12, "pos": 4},
            {"accept": false, "code": 705, "pos": 5}],
 "state": {"grants": [{"actions": [6], "holder": "actor:alice", "limit": "50.00", "over": "book:ops"}],
           "books": {"book:ops/EUR": "500.00", "outside:EUR/EUR": "-500.00"}}}
```

## V-C8 — 707 tested for amount only

**muse-F25 (minor).** The uses cap is pinnable now; the validity cap waits
on the framing format (V-C2).

**Verification (measured) — uses cap.** Child uses=2 from parent uses=1 →
707 ("uses may not exceed the granter's remaining 1"); child uses=None
(unlimited) from parent uses=1 → 707. Both directions confirmed.

**Verification (measured) — validity cap (via `Reader.open` with a time
anchor, since the vector format has no framing).** Parent grant `valid:
{from: 1000, until: 2000}`, uses=None (so the uses check does not
preempt), anchor t=1500: child `until: 3000` → 707 ("validity may not
outlast the granter's"); child `from: 500` → 707 ("validity may not start
before the granter's"); child inside the window → accept c=12; child
`until: 2000` (exactly the parent's) → accept (boundary inclusive).
Drafting trap, measured: with parent uses=5 and a child with no uses, the
uses check fires before the validity check (all variants gave 707 for the
uses reason) — the validity draft must use parent uses=None.

**Recommendation (proposed):** adopt the uses draft now; adopt the
validity draft once the framing format extension (V-C2) lands.

**Draft C8a — uses cap (verified, 0 failures through `run_vector`):**

```json
{"id": "C8a", "title": "A re-grant may not exceed the granter's remaining uses",
 "lines": [GENESIS, INTAKE-500.00,
  {"D": 0, "M": 0, "R": "may", "k": ["record"], "m": null, "o": "log:test", "phase": "instant", "rec": "actor:owner", "s": "actor:alice", "stored": {"F": 0, "O": 1, "S": 0}},
  {"D": 0, "M": 0, "R": "may", "k": [6, 12], "m": "50.00", "o": "book:ops", "phase": "instant", "rec": "actor:owner", "s": "actor:alice", "stored": {"F": 0, "O": 1, "S": 0}, "uses": 1},
  {"D": 0, "M": 0, "R": "may", "k": [6], "m": "50.00", "o": "book:ops", "phase": "instant", "rec": "actor:alice", "s": "actor:bob", "stored": {"F": 0, "O": 1, "S": 0}, "uses": 2},
  {"D": 0, "M": 0, "R": "may", "k": [6], "m": "50.00", "o": "book:ops", "phase": "instant", "rec": "actor:alice", "s": "actor:bob", "stored": {"F": 0, "O": 1, "S": 0}}],
 "expect": [{"accept": true, "c": 12, "pos": 4},
            {"accept": false, "code": 707, "pos": 5},
            {"accept": false, "code": 707, "pos": 6}],
 "state": {"grants": [{"actions": [6, 12], "holder": "actor:alice", "limit": "50.00", "over": "book:ops"}],
           "books": {"book:ops/EUR": "500.00", "outside:EUR/EUR": "-500.00"}}}
```

**Draft C8b — validity cap (behaviour verified by probe; needs the V-C2
framing extension):** GENESIS, intake, record-grant alice, parent grant
k=[6,12] `valid:{from:1000, until:2000}` uses=None, framing line
`STREAM/1 time t=1500`, then: child `valid:{until:3000}` → 707; child
`valid:{from:500, until:2000}` → 707; child `valid:{from:1200,
until:1800}` → accept c=12; child `valid:{until:2000}` → accept c=12.

## V-C9 — The phase machine is thin

**muse-F26 (major).** Double-begin is accepted, a begin with no end leaves
the resource unplaced, and an end with `outcome: "failed"` is accepted and
takes effect — `outcome` is never read by the kernel. Two owner decisions
are needed before the vector can be final.

**Verification (measured).** Core H01 covers begin→end (`outcome:
completed`, accept c=32, members host:b [item:vm-7]); core H02 covers
end-with-no-begin (603). The gaps, all measured: (a) **double-begin is
accepted** — second begin, same member+boundary, accept c=32,
`in_progress` becomes `[2, 3]`; no refusal exists and the spec is silent
on it. (b) **Begin with no end** — `in_progress: [2]`, members only the
root in `log:test` (the resource is not placed until the end). (c) **End
with `outcome: "failed"` is accepted and takes effect** — vm-7 is placed
in host:b; `outcome` is never read by the kernel (grep: only required as a
field for `actuates`, `kernel.py:740–742`). Spec §5 (line 116) defines
`outcome` as `completed` or `failed` on an `end`, but says nothing about
what a failed end does — so the spec defines the field's values but not its
effect, and the kernel ignores it. A failed move currently lands as if it
succeeded.

**Recommendation (proposed):** two owner decisions are needed before the
vector can be final: (1) should a double-begin refuse (and with which
code), or is it allowed? (2) should a failed end take effect, not take
effect, or mark the begin undone? The draft below pins the *current*
behaviour so the decisions are visible as failing vectors when they are
made — adopt it as a pinning vector, not as an endorsement of the
behaviour.

**Draft (verified, 0 failures through `run_vector` — it pins current
behaviour):**

```json
{"id": "H01x", "title": "Begin twice, end failed",
 "lines": [GENESIS,
  {"D": 0, "M": 0, "R": "in", "k": "item", "m": "rack-2", "o": "host:b", "phase": "begin", "rec": "actor:owner", "s": "vm-7", "stored": {"F": 0, "O": 0, "S": 1}},
  {"D": 0, "M": 0, "R": "in", "k": "item", "m": "rack-2", "o": "host:b", "phase": "begin", "rec": "actor:owner", "s": "vm-7", "stored": {"F": 0, "O": 0, "S": 1}},
  {"D": 0, "M": 0, "R": "in", "cites": 2, "k": "item", "m": "rack-2", "o": "host:b", "outcome": "failed", "phase": "end", "rec": "actor:owner", "s": "vm-7", "stored": {"F": 0, "O": 0, "S": 1}}],
 "expect": [{"accept": true, "c": 32, "pos": 2, "state": {"in_progress": [2]}},
            {"accept": true, "c": 32, "pos": 3, "state": {"in_progress": [2, 3]}},
            {"accept": true, "c": 32, "link": "end of 2", "pos": 4}],
 "state": {"members": {"host:b": ["item:vm-7"]}, "in_progress": [3]}}
```

**Still unknown:** the two decisions above. What would settle them: the
owner's call; the draft is written so the pos-3 and pos-4 expects flip to
refusals (or the state changes) when the decisions land.

## V-C10 — Only H03 has an entry after a refusal

**muse-F27 (note).** Covered by folding into the merged T01+T02 (V-B6) —
no separate vector.

**Verification (measured).** Overdraw refused 703, then a valid send
accepted, books correct (ops 380, acme 120). The reader journals refusals
and later entries still submit. The case is covered by folding it into the
merged T01+T02 (V-B6) — the extended draft there (send 120 accept, send
600 refuse 703, send 120 accept; final acme 240, ops 260) passes through
the runner, 0 failures.

**Recommendation (proposed):** no separate vector; the V-B6 draft covers
it. If the merges are rejected, add the third line to T02 instead.

## V-C11 — X01 tests the delta boundary at one point

**muse-F28 (major).** X01's note is wrong as written: delta=16384 raises
302 in the writer **even after a time anchor** — the anchor does not make
a large delta encodable; the delta is only traced, never compared to the
anchor.

**Verification (measured).** Delta=16383 accepted (T1 line `Bn7__
{"k":"EUR","m":"500.00","o":"book:ops","rec":"actor:owner","s":"outside:EUR"}`).
Delta=16384 raises `HeaderError` 302 in the writer **even after a time
anchor** — the anchor does not make a large delta encodable; the delta is
only traced (`self._ev("time", delta=h.delta)`) and never compared to the
anchor. So X01's note ("a time anchor line must come first") describes no
implemented behaviour: there is no anchor path that makes a large gap
legal. X01 has no T1 line (unencodable 302) — correct, and the drafts
below say which are encodable.

**Recommendation (proposed):** correct the X01 note (it is wrong as
written) and adopt the extension below, which adds the 302 at a later
position — pinning that the refusal is position-independent. There is no
anchor-path vector to draft, because no such path exists; if the owner
wants one, it is a kernel change (compare the delta to the anchor), not a
vector.

**Draft (verified, 0 failures through `run_vector`):**

```json
{"id": "X01", "title": "Time delta overflow, at the intake and later",
 "lines": [GENESIS, INTAKE-500.00,
  {"D": 0, "M": 0, "R": "to", "delta": 16384, "k": "EUR", "m": "1.00", "o": "book:acme", "phase": "instant", "rec": "actor:owner", "s": "book:ops", "stored": {"F": 0, "O": 0, "S": 0}}],
 "expect": [{"accept": false, "code": 302, "pos": 3}],
 "state": {"books": {"book:ops/EUR": "500.00", "outside:EUR/EUR": "-500.00"}}}
```

(The 16383-accepted case is encodable and has a T1 line; the 16384 cases
are unencodable and have no T1 lines. The corrected note should read:
"16384 exceeds 14 bits; the writer refuses it (302). A time anchor does
not make a large delta encodable — the delta is traced, never compared to
the anchor.")

**Still unknown:** whether the owner wants the anchor to bound the delta
(a kernel change). What would settle it: the owner's call.

## V-D1 — What not to consolidate — confirm

**muse-F29 (note).** The non-merges hold; each confirmed.

**Verification (measured/confirmed, each non-merge):**

- **G02 / G03 / G04 — do not merge.** Three different refusal codes on
  the genesis path: G02 first entry is not GENESIS (210), G03 second
  GENESIS (211), G04 GENESIS policy pack missing a policy (213). Merging
  would conflate three distinct admission rules into one vector with three
  suspects and no shared setup to save (G02 has no genesis at all; G04's
  genesis is the test). Confirmed.
- **G01 (minimal log) — do not merge.** It is the only vector that is a
  bare GENESIS + intake, and it pins the births (`outside:EUR`,
  `book:ops`, `unit:EUR`) in its expect. It is also the fixture's
  canonical example (V-A2). Confirmed.
- **B01 / B02 — do not merge.** Different policies per log (one policy per
  GENESIS): B01 under the starter profile (allow) asserts three births;
  B02 under `births.objects=declare-first` refuses one. They cannot share
  a log. Confirmed — with the V-A8 caveat that B01's three births should
  be split by axis (that is a split, not a merge).

**Correction to the critique:** none needed here — the non-merges hold.
(The D1 `records` vector itself is in V-C3, not here; the D1 decision —
keep c64 + `records` as the record form, note the reader gap — is the
subject of V-C3's draft.)

## V-ID — The H01/H02 id collision

**muse-F30 (major).** The collision is real and present in the files; the
hardening side should move — merged H01+H02 → **`F1`**, H03 → **`F2`**;
core H01/H02 keep their ids. A spec/record change, needs the owner.

**Verification (measured).** The collision is real and present in the
files, not just the T1 file: `reader/python/spec/core-v0.1b.jsonl`
contains H01 ("A move that takes time: begin, then end", R=`in`) and H02
("An end with no begin", 603); `kernel/v0.1c/vectors/hardening-v0.1c.jsonl`
contains H01 ("Other-side transfer by a principal with no authority",
F1/`to`) and H02 ("Other-side property write by a principal with no
authority", F1/`is`) — different content, same ids (verified:
`core[H01] != hardening[H01]`). The spec itself acknowledges it (§9: "the
ids are not unique across the two files"). The T1 file disambiguates by
`source` but carries both sets of rows.
`reader/python/spec/hardening-v0.1c.jsonl` (the reader's copy) is
byte-identical to the kernel copy (`vectors.py:12` says the canonical copy
is the kernel one) — the duplication is itself a drift risk. No H01/H02
references exist in `test_hardening.py` or `test_laws.py` (verified by
grep).

**Rename proposal (proposed — a spec/record change, needs the owner).
Which side moves:** the hardening side. It is the newer addition (v0.1c)
and the collision is its doing; the core H01/H02 are the begin/end vectors
referenced by the phase-machine work (V-C9). **New ids:** the hardening
vectors are named after the findings they test, so use finding-based ids —
merged hardening H01+H02 → **`F1`** (see V-B2; the merge heals half the
collision), H03 (F2: one-use grant never spent) → **`F2`**. Core H01/H02
keep their ids.

**Every file that must change:**

1. `kernel/v0.1c/vectors/hardening-v0.1c.jsonl` — H01+H02 merge into
   `F1`; H03 → `F2`. (Canonical copy.)
2. `reader/python/spec/hardening-v0.1c.jsonl` — same changes in lockstep;
   better, delete the duplicate and have the runner read the kernel copy
   (the duplication is the same class of defect as the `STARTER`
   duplication in V-A1).
3. `spec/conformance/t1-expected.jsonl` — the hardening rows for
   H01/H02/H03 (identified by `source: hardening-v0.1c`) take the new ids;
   the core H01/H02 rows are untouched.
4. `spec/versions/v0.1b.md` — the three H01/H02 mentions (header line, §9,
   §10.1) become F1/F2.
5. `reader/python/spec/spec-v0.1b.md` — the reader's spec copy, same three
   mentions.
6. `kernel/v0.1c/HARDENING.md` — the F1 row ("vectors H01, H02;
   `test_hardening.OtherSide`") becomes "vector F1".
7. `spec/versions/proposals.csv` — the p-008 rows referencing H01/H02.
8. `spec/decisions/` (`decisions.csv` + `options.csv`) — **do not rewrite
   history.** Rows d-017 ("vectors H01, H02 pass"), d-019 ("Ship hardening
   vectors H01-H03"), options d-017a/d-019a stay as written; add a new
   decision row recording the rename with the old→new id map (F1 = old
   hardening H01+H02; F2 = old hardening H03).
9. `reader/index.json` — check whether it references the ids; update if so
   (not verified to contain them — listed here so the check is not
   dropped).

**Must not change:** lab copies (F3 probe lab, Assemble lab, direction
lab) — they are frozen historical records that cite H01/H02 as they were;
the new Decisions-log row is the mapping, not edits to the labs.
**Verified not synced, no action:** the website — no reference to
`t1-expected` in `scripts/babb-home.py`, and `_data/stream/` holds only
`elements.csv` and `register-index.csv`, so no site file carries the vector
ids.

**Still unknown:** nothing material — the file list above is complete as
far as grep and the runner can show. What would settle the rename: the
owner's approval (it is a spec/record change).

---

# Family CS — case sensitivity (owner decision: names must NOT be case-sensitive)

The CS family's findings are assembled here from its delivered report.
The owner's decision (2026-12-03) stands behind all of them: names must
not be case-sensitive — "it's a trap". The header alphabet's case
distinction is unaffected — it is the code (64 symbols), not names. Two
things the CS agent did **not** do, stated as unknowns: it did not build a
compare-folded (b) prototype, and it did not run the 6 v0a-era
conformance cases under the folded reader.

## CS-1 — The folding rule

**muse-F31 (major).** Fold-at-parse is a one-line change; compare-folded
is strictly more code for identical merge semantics.

**Verification (measured).** All name parsing flows through
`names.split`; `canonical("Book:Ops", "book")` goes `"book:Book:Ops"` →
`"book:ops"`, `canonical("EUR", "unit")` → `"unit:eur"`. The writer does
not canonicalise — disk spelling is the writer's spelling; seals cover
line bytes, unaffected by folding. Compare-folded needs folded comparison
with unfolded storage (a folded-key index, or folding at every lookup
site) — strictly more code for identical merge semantics. The assembler
reproduced the one-line fold-at-parse patch independently: it passes
18/27 vectors, with exactly the 8 spelling-only failures the CS family
lists plus the N01 inversion (9th failure).

**muse-F32 (major).** Recommendation (proposed): option **(c)
fold-except-units**; (a) fold-everything is the simpler fallback. Choice
between them is a judgement call — the owner decides.

- **(a) fold-everything:** one line, friendliest to typos, uniform — but
  destroys the SI case distinction and changes every T1 state hash and 8
  vector expects (spelling only).
- **(c) fold-except-units:** folds every name except kind `unit`
  (`EUR` and `eur` remain different units). Fixes the trap where it lives
  (books, principals, things, boundaries), preserves SI meaning, only N01
  changes among vectors, T1 hashes unchanged except N01's row, `EUR`
  still displays. Costs: the rule is one sentence longer; the fold must
  know whether a name is a unit (implementable in `canonical`, two places
  instead of one); wart: `outside:eur/EUR` display (book folds, unit does
  not).
- **Rejected:** a pure validity gate (refuse uppercase, 400) — every
  existing log uses `EUR`.

**muse-F33 (note).** Migration, measured: old logs replay cleanly under
folding; two books merge (500 + 300 − 1 = 799), totals conserved (−800 +
799 + 1 = 0), a journaled 703 refusal replays as a refusal record; no
`book:Ops` symbol remains. Display changes: the unit shows as `eur`. No
migration step is needed for old logs; the interpretive question is grants
over the merged book. Unknown: whether any real log outside the vectors
holds both spellings with separate balances/grants. Qualification added
during assembly: the merge arithmetic was not independently reproduced —
no old log with both spellings exists outside the vectors to test
against.

**muse-F34 (minor).** Fold-first changes the kind parse: `Book:Ops` →
`book:ops` (an uppercase head becomes a kind after folding),
`Outside:EUR` → `outside:eur` (a roots-owned outside book).
Fold-only-the-local-part is worse (`book:book:ops`). Spec text must state
the order explicitly.

**muse-F35 (major).** N01 replacement draft (same draft as V-A3, muse-F3):
id N01, "Names fold case: book:Ops is book:ops" — GENESIS, intake 500.00
to `book:ops`, send 1.00 from `book:Ops` to `book:acme`, expect accept
c=6, end state ops 499.00 / acme 1.00 / outside −500.00 (under (a), keys
read `…/eur`). Under (c) add a second vector proving units keep case
(a send with `k: "eur"` refused 703). The T1 row must be generated from
the folding reader, not hand-written.

**muse-F36 (minor).** X-CS-1 — the brief's NFC analogy is imprecise:
`names.py:12–13` does **not** normalise to NFC — it *rejects* non-NFC
input. Folding is a rewrite; NFC is a gate. The correction matters because
it opens the gate design.

**muse-F37 (major).** X-CS-2 — SI units are case-significant; this is the
basis for option (c). `packs/si-units@1.pack` read in full; `B`/`b`,
`mW`/`MW` would merge under (a); `€` is unaffected by casefold. If (a)
is chosen, the si-units pack must be re-issued and the SI distinction
loss recorded as a consequence.

## CS-2 — Blast radius

**muse-F38 (major).** Blast radius: 19 places.

- Spec §5.1:146; reader spec copy:146; frozen direction-lab build-specs
  §2:65 + grammar lines 58–60 + units bullet line 68.
- `names.py` docstring + `split` lines 11–14; `test_reader.py:44` (pins
  case-sensitive behaviour).
- N01 + 8 other vector expects under (a) (G01, T01, T03, T05, T07, E01,
  hardening H01, H03 — births `outside:EUR`/`unit:EUR`, book keys
  `…/EUR`, T07 scale lookup; none under (c)).
- T1 hashes (all 27 rows under (a), only N01 under (c); T1 lines
  unchanged either way); `reader/index.json` spec hash.
- Alias lookup (`kernel.py:148, 320–321, 494` — no code change, pack
  authorship rule changes); `_is_issuer` (`kernel.py:532` — works
  unchanged); `model.py:145, 175` display; `vectors.py:101, 106, 126`
  display-only.
- `packs/si-units@1.pack` (11 units: `unit:J`, `unit:B`, `unit:L`,
  `unit:USD`, `unit:kWh` — under (a) spellings fold and the pack SHA-256
  identity changes, re-issue and re-bind; under (c) untouched; no
  case-colliding pairs today); `packs/agent-ops@1.pack` (`profile:R` →
  `profile:r` under both (a) and (c)).
- `proposals.csv` next id p-011; `spec/decisions/` next id d-039 (38
  unique ids, 49 rows — the brief's count confirmed).

**muse-F39 (note).** Verified clear: all 150 element ids are lowercase;
the Assemble lab has no mixed-case names; the 128 verb names are design
labels/pack data, not Stream names; `design/stream/authority-and-packs.md`
states no case rule; `docs/` has no names-rule statement; the web's
`toLowerCase` is a search filter only; `kernel-descriptor-v0.1b.txt` has
no case rule; `crates/` (Rust v0a) has no folding anywhere — out of scope
for v0.1b, must be implemented if Rust is ever brought to v0.1b. Unknown:
whether the 6 v0a-era conformance cases embed uppercase unit spellings
in EXPECTED — not run under the folded reader.

## CS-3 — The alphabet distinction

**muse-F40 (note).** The header alphabet's case distinction is
unaffected by the names decision. `header.py:12` `ALPHABET` has 64
symbols, `A`→0, `a`→26; collapsing case leaves 38 symbols, which cannot
encode 6 bits/symbol; `header_length` reads bit 3 of the 2nd symbol (case
decides it); the XOR-fold 10th symbol depends on exact symbol values;
pinned by `test_reader.py:28–31` (len 64, encode → `"AAAAA"`) and a
5,000-case round-trip. Names live in the JSON body; the header is code;
no header path calls `names.py`, no name path calls the alphabet. A guard
sentence for the spec round is drafted (see muse-F43).

**muse-F41 (note).** The alias mechanism survives, with a narrower job:
aliases are still needed for variants differing by more than case (`€`
vs `EUR`); folding cannot join them. No code change.

## CS-4 — Decisions-log entry + spec-round proposal

**muse-F42 (major, proposed).** Draft d-039 + p-011: d-039 "Names: fold to
a canonical case, or compare folded?", spec:v0.1b#5.1, decided, peers8862,
v0.1b@15 (assumed — round 14 was @14), proposal p-011, reversibility
costly; the note records the owner's 2026-12-03 decision and that (c) is
recommended for selection; the header alphabet is unaffected. Options:
(a) fold at parse — set-aside, supported; (b) compare folded — set-aside,
potential (not prototyped); (c) fold-except-units — selected (proposed),
supported for the mechanism, with the only-N01-changes claim flagged as
inferred from the (a) probe, not run under (c). The p-011 row is drafted.

**muse-F43 (major, proposed).** Spec-round text drafted: spec §5.1
replacement text for both (a) and (c) variants, plus the build-specs §2
replacement, grammar/units bullet changes, the guard sentence, and a
records note on build-specs having no canonical home (see muse-F44).
Alternative shape flagged (not drafted): two decisions, d-039 + d-040.
Spec-round work order proposed: spec → reader → N01 → vector expects →
T1 → packs → register → checks → conformance cases; one round (v0.1b@15)
so no intermediate state has a spec disagreeing with its vectors.

**muse-F44 (major).** X-CS-3 — build-specs has no canonical home: the
only copy is the direction-lab file, frozen and uneditable; the spec cites
it normatively at `v0.1b.md:12, 146, 178, 221, 227`. A spec round cannot
just "edit build-specs §2" — it must either state the names rule fully in
§5.1 (the smaller change) or establish a canonical `build-specs.md` and
re-point the citations. (Agrees with V-A1, muse-F1: the same absence is
the deeper defect behind the placeholder problem.)

---

# Family L — launch paths, profiles, contract

The L family's findings are assembled here from its delivered report.
Costs were measured on this VM (CPython 3.12, 2026-12-03) with scratch
logs built by the r3 reader (GENESIS + one 1,000,000.00 EUR intake + N
simple 1.00 EUR transfers). Measured evidence base (muse-F80, below):
reader construction 0.26 ms (N=100), 0.15–0.41 ms (N=1202); full replay
9.1 ms / 103.7 ms; `model.build` 13.3 ms / 141.1 ms; one `append` 16.8 ms
/ 203.8 ms; derive probe alone 6.9 ms / 104.5 ms; read whole file + SHA-256
(96 KB) 0.6 ms + 0.6 ms; tail read (last ~400 bytes) 0.05 ms; interpreter
start ~110 ms wall. Building the N=1200 bench log took 118 s wall (O(N²)
— each of 1,200 appends replays the whole log); that slowness is itself
evidence for the per-append cost claim, not a measurement problem.

## L-L01 — What happens if the construction-time law check fails

**muse-F45 (major).** A law-check failure raises a bare `AssertionError`
with no message, no refusal code, no journal — and it is a
kernel-integrity failure, not a log-admission failure, so there is no log
to journal in and no position to refuse.

**Verification (measured).** The asserts sit at `kernel.py:175–202`, with
no try/except; the failure propagates out of `LogFile.reader()` and
`model.build()`; `cli.py main()` catches only `LogError` → an unhandled
traceback, exit 1. The checks are input-independent (they test hardcoded
μ/ν/σ and toy examples, touch no descriptor or log line), so there is no
log to journal in and no position to refuse. Zone: Z2, Z2.4/Z2.5.

**Recommendation (proposed):** name it — a `KernelError` exception type,
a documented CLI exit path, and a launch-contract entry stating that a
law-check failure aborts the launch before any log byte is read. Keep the
check at construction (P5; costs ~0.2 ms measured).

**muse-F46 (minor).** In `serve` mode the same failure is worse: an
unhandled per-request exception, the server stays up, every request fails
with a dropped connection and no JSON error. Proposed: add a server handler
returning it as a JSON error.

## L-ITEM11 — Check bits (analysis with numbers, no preference)

**muse-F47 (major).** Parity over 28 payload bits detects 100%
single-bit errors (0/28 missed), 51.9% two-bit (196/378 detected, 182
missed), 100% three-bit, ~50% four-bit; single-symbol corruption detected
~76% (24.4% missed in a 20,000-sample run). The extended header's XOR
fold detects 100% single-symbol (0/20,000 missed) — strictly stronger.

**Verification (measured).** Losing 2 delta bits costs max gap without an
anchor 16,383 → 4,095 (×4): with a 1 s time-unit 4h33m → 1h08m; 1 min
11.4 days → 2.8 days; 1 h 1.87 years → 171 days; logs with gaps
4,095–16,383 need one extra anchor per entry (a sparse log's line count
roughly doubles in that band). X01's boundary moves: 4,096 becomes the
refusal, 4,095 the largest accepted; X01 as written (16,384) would still
refuse but no longer test the boundary — a new boundary-accept vector at
4,095 (encodable, gains a T1 line) and a boundary-refusal at 4,096 are
needed.

**muse-F48 (major).** Parity's marginal value is exactly the bits silent
today in an unsealed segment: `delta` is only emitted in trace events and
never checked; `change` and `estimate` are decoded and stored but no guard
reads them — fully silent; 500 already catches stored-F/S/O corruption,
303 catches role-presence; the seal catches everything but only in a
sealed segment, and the current (open) segment has no seal protection. If
the 14-bit delta stays, record explicitly that unsealed-segment header
corruption in delta/estimate/change is accepted as silent. `_check` is
defined but never called (`header.py:73`) — delete it or mark it as the
unadopted alternative if 14-bit stays, wire it in if 12-bit is chosen.

**muse-F49 (note).** No preference is stated between the 14-bit and
12-bit designs; the numbers above are the decision's inputs. (The item-11
decision, d-011, remains open.)

## L-D038 — Who may write a time anchor

**muse-F50 (major).** Options (a) and (b) are unimplementable as pure
kernel rules, because the anchor line names no one.

**Verification (measured).** The anchor line is `STREAM/1 time
t=<integer>` — no `rec` field; `_framing` parses only `t`, checks only
backwards (203), performs no authority check. Until a mechanism exists,
only (c) is implementable. The decision must also decide a mechanism:
(i) a framing-line format change (add `rec=<name>`, replay checks the
author against folded state), or (ii) an operator-identity mechanism
(identity gate — the author is the opener, checked at Z0 before the line
is written).

**muse-F51 (major).** What (a) and (b) would each need, measured against
the code: (a) only roots — a root can still move the clock arbitrarily
(one anchor expires/activates every windowed grant at once, since
`_grant_live` reads `self.time`); it needs an init-anchor exemption (an
anchor immediately following GENESIS attributed to the genesis root by
position) and "root" = the log's roots. (b) anchors need a grant — needs
an action word (a new word e.g. `anchor`, or reuse `bind`, which conflates
two powers), a bootstrapping exemption (no grant exists at `init`), and
the anchor grant must be windowless (a windowed grant is dead before the
first anchor, `_grant_live` returns False when `self.time is None`). (c)
any recorder (current): anyone with file write access moves the authority
clock; the only trust is filesystem write permission; `LogFile.anchor`
appends with no replay and no check.

**Recommendation (proposed):** the anchor-authority decision should wait
on the identity design's answer, or explicitly choose the format change.

## L-QZ2 — The derive probe as a zone

**muse-F52 (minor).** Verdict: the probe is its own sub-zone (confirm Z4.0
as drafted, not a candidate). It runs before the pipeline (in
`complete()`, called by `append`/`preview` before `submit`); it has a
distinct cost shape (one deep copy of the whole reader state, O(log size),
per submitted entry — measured 6.9 ms at N=100, 104.5 ms at N=1202, equal
to a full replay); a distinct failure mode; and its output (stored F/S/O
bits) feeds line assembly (Z4.10), not any pipeline stage. Cost: an `add`
pays ~2× replay (203.8 ms vs 103.7 ms at N=1202); the probe is half the
cost of every append, paid once per entry in a batch. That is the price of
the Dec 1 stored+checked decision at write time. Follow-up optimisation
(not part of the verdict): the probe computes slots+births and discards
them — passing them into `submit` would save re-computation, but `submit`
re-derives from the line, not from fields, so it is not trivial.

**muse-F53 (minor).** The probe's failure mode is silent: when `derive`
raises `Refusal`/`HeaderError`, `complete()` catches it and returns the
fields unchanged with naive stored bits; the entry is then refused 500 at
submit, but the cause is invisible — the trace shows 500, not the probe's
refusal. Proposed: emit a trace event on probe failure, or carry the
probe's refusal reason into the submit refusal.

## L-QZ3 — Serve replay caching

**muse-F54 (major).** Replay is **not cached; it is re-run per request.**

**Verification (measured, live server on a 100-entry bench log):**
request 1 27.3 ms, request 2 25.2 ms, after an external CLI append request
3 24.0 ms and saw the new entry (positions 103 → 104). `App.__init__`
holds one `LogFile` (paths only); `do_GET /api/model` calls
`model.build(app.log)` per request; each POST calls a `LogFile` method
that calls `self.reader()` (full replay). Cost: `model.build` 141.1 ms at
N=1202 → ~7 `/api/model` requests/second on this VM. The only state held
across requests is the `LogFile` object, a per-session token, and a
`threading.Lock` (serialises in-process, not a file lock).

**Recommendation (proposed):** cache the built model keyed on mtime+size,
invalidated on server writes and external writes; or keep re-replay and
record it as documented behaviour with the measured cost. Either way the
launch contract states it. Existing pattern: `/api/pace/start`
(`PacedOpening`, `pacing.py`) replays once in a background thread and
streams trace events. Failed attempt recorded: the first probe got HTTP
403 because `/api/*` requires a per-session `X-Stream-Token` (embedded in
the served page) — CSRF protection working as designed, not a defect.

**muse-F55 (note).** `/api/anchor` is the exception in the other
direction: it appends a time line with no replay and no verification at
all (no preamble check, no 203 backwards check at write time — the
backwards check happens only on a later replay).

## L-QZ4 — `step.limit` (708)

**muse-F56 (not-an-issue for the premise; major for the defect).**
`step.limit` is **not** a zone cost cap. "Steps" counted are grant-parent
chain depth.

**Verification (measured).** The limit is recursion depth in `_grant_live`
(`kernel.py:550–552`, `limit = int(self.policy.get("step.limit",
100000))`; `if steps > limit: raise Refusal(708,...)`), enforced inside
Z4's guard stage (via `_holds`) and Z5's grant listing (`live_grants()`),
never at launch/construction/per log line. `POLICY_ORDER` has no
`step.limit` entry, so a `bind` pack mentioning it is refused 801 — the
limit is only set by hand-written genesis policy or an `init` override;
`init` writes STARTER's 100000. With the default limit 100000, 708 is
unreachable: a 1,100-deep chain raises `RecursionError` (Python's ~1000
frame limit trips first), not 708; 708 fires only with a hand-written
small limit (measured: limit 5, chain 10 → Refusal 708). A chain deeper
than ~990 grants crashes with an uncaught exception — not a refusal, no
position, no journal. The default 100000 is a placeholder, not a budget.

**Recommendation (proposed):** (a) make the guard reachable — trace the
chain iteratively (or check depth before recursing) so a too-deep chain
raises 708 instead of `RecursionError`; (b) record that 100000 is not a
considered budget. The zone map's Q-Z4 wording must be corrected
(grant-ancestry depth cap, not a zone cap).

## L-PROF — Profiles

**muse-F57 (major).** Four profiles, defined per sub-zone, kernel cost
excluding Z0 (~110 ms interpreter start, which every profile pays).

- **Exhaustive** (today's default): all zones; replay 104 ms,
  `model.build` 141 ms, `append` 204 ms at N=1202; catches 27/27; risk
  none (baseline).
- **Verified** (seal/chain only): Z0, Z2.1–Z2.2 (descriptor+K, P4 never
  optional), Z2.3–Z2.6, Z3.1 full file read, Z3.2 preamble, Z3.3 framing
  dispatch (seal/segment/time/refused; bind — proposed: dispatch it, cheap
  and keeps the policy view honest); defers Z4.1–Z4.8, Z4.0, Z4.9–Z4.12
  except seal verification; cost read+hash 1.2 ms + construction 0.2 ms ≈
  1.4 ms (~75× cheaper than exhaustive in kernel time); catches 0/27
  entry vectors, catches framing 200/201/202/203; risk: everything in the
  open (unsealed) segment is unproven — a log whose entries are all
  invalid but whose seals are intact opens cleanly.
- **Fast** (preamble + genesis + last seal): Z0, Z2, Z3.1 as a **tail
  read** (new — the current `lines()` reads the whole file; fast cannot be
  implemented by stage-skipping alone), Z3.2, Z3.3 for the last segment's
  lines only, Z3.5 for GENESIS only; cost ≈ 0.5 ms; catches G01, G02
  (210), G04 (213), not G03 (the second GENESIS is never submitted, never
  refused), 0 other vectors; risk: all entries after GENESIS unchecked,
  all earlier segments unchecked, the last seal's `prev` trusted not
  verified — an attacker rewriting the whole tail consistently passes.
- **Minimal** (preamble only): Z0, Z2.1–Z2.2, Z3.1 first line only, Z3.2;
  cost ≈ 0.3 ms; catches 0/27, only 200; risk: everything — a file with a
  valid preamble and no GENESIS opens.

Notes: Z2.3–Z2.5 cost ~0.2 ms, are input-independent, and should still run
(P5) unless the profile explicitly names the skip (P7); entry refusals
are journaled, not raised, during replay (a profile's "catch" means
"reports", not "stops the open"; the report for a skipped check is
*absence*).

**muse-F58 (major).** The deferral-record problem: P7 requires a skipped
check to "appear in the record" — but a read-only opening writes nothing
to the log (Z3 never writes; Z5 never writes), so there is nowhere in the
log for the skip to appear. Proposed: the launch contract must name where
a profile's skip is recorded — the trace (a new event e.g.
`profile.skip`, to be added to the §8 vocabulary) plus a framing line on
the next write. Until named, P7 is unimplementable for read-only openings.

**muse-F59 (note).** The same recording question arises for L-IDENT and
L-WORD; the three answers should be one mechanism.

## L-IDENT — The identity gate (interface specification, proposed)

**muse-F60 (major).** Trigger per profile, proposed assignment (owner to
confirm): `minimal` and `fast` require affirmed identity; `verified` and
`exhaustive` do not — reason: in cheap profiles the operator's judgement
substitutes for the kernel's re-proof, so the gate's value is
accountability, not verification; an affirmed identity does **not** verify
the file, only who opened it.

**muse-F61 (major).** Admission-rule slot: Z0 (invocation), at the
Z0→Z1 border, after argv parsing (Z0.4), before construction (Z2) or any
file read (Z3.1); the check runs once per process. Refusal form:
CLI/process-level refusal — a named error, message, non-zero exit code —
**not** a log refusal code (no log position exists yet; same shape as a
word decode failure). What an unaffirmed opening records: (a) a trace
event (new, e.g. `gate.identity`); (b) a framing line on the next write
(new kind, e.g. `STREAM/1 open profile=<name> identity=unaffirmed …`);
(c) nothing in the log for a read-only opening — the record is the trace
plus the operator's shell. Same recording question as L-PROF; the two
answers should be one mechanism. Test requirement: a conformance test — a
profile requiring identity, opened unaffirmed → refused, affirmed →
admitted (O-2 territory). The gate does **not** contain what counts as
"affirmed", how identity is established, or what a coded identity looks
like — that is the other conversation's, referenced not duplicated.

## L-SPELL — Body spellings probe

**muse-F62 (major, design proposed).** The oracle is the T1 file, not
cross-spelling agreement alone (two spellings can agree and both be
wrong); pass per vector per spelling: (1) representable, (2) same
accept/refuse per position with the same refusal code, (3) same positions
(c), (4) same state hash as the T1 row. Entries: all entries of all 27
vectors including GENESIS; framing lines out of scope (already text; the
spelling question is about entry bodies only). Order: the JSON baseline
first (it must pass 27/27 — the probe's own calibration), then the BitPads
legs, then minimal binary.

**muse-F63 (major).** Declaration: the spelling is declared in
genesis/policy under a **new** policy key (e.g. `body.spelling`) — not
`wire.type`, which is already the header's c-field form ("6-bit" compact
vs "7-bit-checked", direction-lab master-design-note). A reader that
cannot read the declared spelling refuses with a named code — unassigned
today; the closest existing code, 101 ("not valid JSON, or an unknown
key"), names JSON; a new code or a widened 101 is a spec decision. **Key
design finding (inferred): BitPads can only be a spelling for the
conserved-quantity legs, not for whole bodies** — a body carries strings
(`m: "blue"`), lists (`k: [6]`), nested objects (`valid`, `ev`) — none fit
a 40-bit record. "BitPads as a body spelling" is really "BitPads as the
quantity sub-spelling inside another spelling": `to` legs in BitPads, the
rest in JSON (or minimal binary), and the state hash must still match T1.
The probe must classify each vector's bodies as representable-or-not
*before* running (inapplicability is a different outcome from a wrong
hash). Minimal binary: the probe defines the test (same position + same
state hash); the encoding is TBD; one requirement is fixed now: a binary
spelling packing bits into bytes directly must name its endianness
deliberately. Z1 constraint: the spelling lives in Z1.4 — its decode must
be stateless, from bytes alone, to the identical canonical form. State
hash includes `time` (§9) — a spelling changing delta encoding changes
time, which changes the hash (minor); X01 has no T1 line — the probe's
X01 arm is "refuses 302 in every spelling that can express delta=16384".
The BitPads field layout must come from the BitPads spec by reference
before the probe runs.

## L-WORD — The dense instruction word

**muse-F64 (major, design proposed).** Length 3 symbols = 18 bits (2
symbols are too tight once version + check bits are included). Proposed
field layout (18 bits, MSB first, fixed fields): version 2 · profile 2
(exhaustive/verified/fast/minimal) · time source 2 (system/NTP/
anchor-only/manual) · identity gate 1 (required/optional) · cost budget 4
(exponent: max lines replayed 2^k for k=0..14, k=15 = unlimited) · store
selector 2 (file/stdin/memory/reserved) · check 2 (even/odd parity over
the other 16 bits, same scheme as item 11's `_check`) · reserved 3 = 18.

**muse-F65 (major).** Decode: fixed-field, total within the version,
bounded (exactly 3 symbols; no loop over unknown input; no I/O; no
allocation beyond a small table), pure arithmetic — ~10 integer ops,
nanoseconds, 6+ orders below interpreter start, 4+ orders below the law
check; it belongs in Z1 by the cost argument, and satisfies Z1's contract
(no folded state, no disk, no clock). Failure form: a CLI-level refusal,
not a log refusal code (no log exists yet when the word is decoded as a
CLI argument, Z0.4); proposed exit 64 with a named message (the v0a
convention; the v0.1b CLI inherits argparse exit 2 — the launch contract
should name the word's code explicitly).

**muse-F66 (major).** Check bits' limit (measured, from the ITEM11
numbers): single-symbol corruption is detected ~76% (24.4% missed in a
20,000-sample run) — a tripwire, not a guarantee; a corrupt word passing
the check decodes to a different (valid) profile; what makes that visible
after the fact is the record (the word recorded as a framing line on the
next write), not the check. Recording: the word is recorded as a framing
line on the next write (a new kind, format for the launch contract,
carrying at least the word + the profile selected); a read-only opening
records the word in the trace only — the same recording question as
L-PROF/L-IDENT, and the three answers should be one mechanism. Budget
breach, open point: when a log exceeds the budget — refuse with a named
code (proposed; degrading silently would violate P7), or degrade to a
cheaper profile? For `minimal`/`fast` the budget is nearly irrelevant
(O(1)/O(segment)); it bites for `exhaustive`/`verified`. Store selector
problem (note): the word cannot name a file path (paths do not fit in 18
bits) — the store must be a CLI argument outside the word, or a named
store profile; the word names a store *kind*, not a location.

## L-ZF — Zone findings verdicts

**muse-F67 (note).** F-Z1 — `_check` defined but unused: a **deferred
decision (d-011 open), not a defect**.

**muse-F68 (minor).** F-Z3 — `lines()` has no UTF-8 handling: **defect**.
A log with byte `0xff` raises an uncaught `UnicodeDecodeError` out of
`LogFile.lines()` (`read_text(encoding="utf-8").splitlines()`), with no
`LogError`, no line number, no refusal; v0a names the same condition
`Corrupt`. Proposed: read line-by-line and raise `LogError(102, "log is
not UTF-8", line_no)` — 102 is the "line not readable" family.

**muse-F69 (minor).** F-Z4.11 — no fsync/locking: a **deferred decision,
not a defect**. The code never promised durability; the single-writer
assumption is documented state; a crash mid-append leaves a partial line,
and the next replay fails loudly (100/101/300) — the failure direction is
safe (refuse, not silent acceptance). Proposed: record per-profile
durability parameters in the launch contract; do not add `fsync`
unconditionally.

**muse-F70 (note).** F-Z1.2 — one-symbol lookahead: **not a defect**.
Correct by construction (the extended-follows bit sits at a fixed
position, bit 8 of the 30-bit field = bit 3 of the 2nd symbol); a corrupt
2nd symbol yields a loud 300, never a silent misread.

**muse-F71 (note).** F-Z2.6 — the chain starts `"0"*64`: **not a defect**.
Specified (§2.2) and consistent (the chain is hex text throughout).

## L-HW — Hardware return addresses (the decision rule applied)

**muse-F72 (major).** Z4.11+Z4.12 durability — **enters the contract**: a
volatile disk write cache changes the `fsync` requirement; it enters as
per-profile parameters (`fsync` required/optional; locking
exclusive/shared/none; crash semantics — the replay must refuse a
truncated tail vs truncate it).

**muse-F73 (note).** Z3.1 read path — **enters the cost model as a
parameter, not profile choices**: cold vs warm page cache changes wall
time but not step count; measured read+SHA-256 of a 1,202-line file 1.2 ms
warm.

**muse-F74 (note).** Z2.2 SHA-256 cost — **cost-model parameter only**:
the descriptor hash is mandatory (P4); acceleration's absence changes no
profile choice, only cost constants.

**muse-F75 (note).** Z1.3 bit order vs little-endian — **does not enter the
contract** (invisible above L4; the ASCII-symbol encoding absorbs it),
**except** through the minimal-binary spelling (which must name its
endianness deliberately).

**muse-F76 (major).** Z0.2 interpreter start — **enters the contract as a
deployment constraint, not a profile parameter**: measured ~110 ms on this
VM, larger than any profile's kernel cost except exhaustive's replay (104
ms at N=1202); it does not change the choice between profiles (a fixed
cost added to all) but changes absolute cost and budget — for a tight cost
budget (deep space, a button press), interpreter start alone can force a
compiled init utility. Proposed: the launch contract carries a
per-deployment start-time budget, with the compiled init utility recorded
as the way to meet it.

## L-CASES — Two conformance suites

**muse-F77 (major).** The 6 cases are **not runnable under v0.1b — v0a
artefacts, not v0.1b tests.** Case logs are v0a line format (e.g.
`1752300000 OPEN log:c1 {"clock":"ntp",...}`) and name the v0a kernel hash
(`sha256:fed5b36e…`); `EXPECTED` uses v0a vocabulary (`verify: seg 1: body
hash mismatch`, `open: not this one`, `verify: seg 2: does not open with
prev = previous chain`); no runner exists — the only conformance runner is
`reader/python/run_vectors.py` (27 vectors); the v0.1b CLI has no `verify`
subcommand (`cli.py`: init/add/show/state/trace/anchor/seal/bind/serve),
while the v0a CLI had `stream verify <dir>`; the v0.1b reader's actual
messages differ (201 "segment {n} hash mismatch", 202 "segment does not
continue the chain", 200 "preamble names another kernel"). Proposed:
rewrite the 6 cases in v0.1b form (a single log file, `STREAM/1` framing
lines, the v0.1b kernel hash, v0.1b messages) — or record them as v0a
history and write 6 new v0.1b cases. **Verdict: stay separate, with a
named interface.** Cases test the opener (Z3: whole-log properties;
framing failure raises `LogError` and *stops* the open), vectors test the
submitter (Z4: per-entry pipeline; a refusal is *journaled* and the open
continues); different failure modes and expectation kinds; merging would
force one format to carry both. Interface: (1) the log file as the shared
artifact (a case is a file; a vector is a list of lines + expects); (2)
the T1 file as the vectors' oracle, the EXPECTED file as the cases'
oracle; (3) the assignment rule — new framing behaviour gets a case, new
entry behaviour gets a vector, behaviour crossing the boundary
(anchors-only clock, D1 polarity, batches) gets both. EXPECTED texts must
match the v0.1b reader's actual messages.

## L-X — New issues found during probing

**muse-F78 (major).** X-L-1 — Spec §8's trace vocabulary does not match
the code. Counted 28 distinct `_ev` names in `kernel.py` (absence, bind,
bytes.check, commit, derive, descriptor.hash, descriptor.load, effect,
framing.refused, genesis, guard, header.decode, laws.moves.check,
laws.ops.check, link.continuation, link.evidence, name.birth,
name.resolve, preamble.check, refuse, retire, scale.widen, seal,
segment.open, state.init, tables.build, time, time.anchor).
`chain.check` appears only in the spec §8 table (both spec copies) — the
code never emits it. The spec omits events the code emits (`time`,
`scale.widen`, `absence`, `retire`, `framing.refused`, `genesis`). The
launch-paths CSV's T1 row says "26 events" — also wrong (28). It matters
because P8 makes the trace part of the launch contract — a contract whose
vocabulary does not match its reference implementation cannot be satisfied
by a second implementation. Proposed: reconcile — the spec's §8 table is
the authority to fix (the code's events are the ones tests and the pacer
rely on, so the table is brought to the code, unless the owner says
otherwise); correct the CSV T1 count to 28 at the same time. (Agrees with
the O family's X-O-6 trace-vocabulary finding, muse-F103.)

**muse-F79 (major).** X-L-2 — The v0.1b CLI has no `verify` subcommand,
but EXPECTED's outcomes are `verify:`-prefixed: even after the cases are
rewritten in v0.1b form, no command produces a `verify:` outcome —
EXPECTED's outcome vocabulary names a command that does not exist.
Proposed: the launch contract decides — either add a `verify` subcommand
(a named opening: preamble + seals + chain — which *is* the `verified`
profile as a command, so this decision and the profile definition are one
decision), or rewrite EXPECTED in terms of existing commands' outcomes
(`show`/`state` exiting "log broken"). The case rewrite cannot be
finished until this is answered.

## L cross-cutting

**muse-F80 (note).** Q6 — one inventory item is not an issue: L-QZ4's
premise (`step.limit` as a zone cost cap) does not survive checking (see
muse-F56); also the CSV T1 count "26 events" is wrong (28 — see
muse-F78). Q7 — two new issues: X-L-1 and X-L-2 above. One further
candidate was folded into L-ITEM11 (F4): the `change`/`estimate` header
bits are never checked by any guard. Q8: the L family has no
consolidation candidates in the inventory.

---

# Family O — oracles, new vectors, cost, multi-language contract, launch contract

The O family's findings are assembled here from its delivered report.
One assembly note: the full texts of the 19 draft vectors in muse-F86
live in the O family report as delivered (section "O-2 draft vectors");
they are not reproduced here, and must be read back from that report
before reuse.

## O-1 — The oracles for Tracks A, B, C

**muse-F81 (major).** Track A oracle: for each spelling S in {JSON,
BitPads, minimal-binary}, encode each of the 27 vectors' lines in S, run
the same pipeline, and assert per-position accept/refuse, refusal code,
c, births, per-position state, scale, end state, and state hash equal to
the vector's T1 row; pass is all 27 × all spellings agreeing with the T1
file. Vector `lines` are spelling-neutral structured fields
(`vectors.py:run_vector` builds lines from field dicts); only
`writer.line_of` is JSON-bound. The T1 file carries per vector `t1`,
`state` (8 keys), `state_hash` (spec §9). Most discriminating vectors:
T07 (decimal strings, scale widening — the spelling must preserve exact
decimal strings, no floats), P01 (`k` as a list), H03 (`ev.under` +
`uses`), E01 (`src` + `ev.records`), core H01 (phase begin/end, `outcome`,
`cites`), X01 (delta 16384 → 302 in every spelling), B01 (`m` as a bare
string `"blue"`), G04/B02 (policy placeholders — spelling-independent).

**Gaps in the oracle itself (measured):** (a) no vector uses `absent` (0
hits) and no T1 line is a 10-symbol extended header — a spelling oracle
running only the 27 cannot test extended-header handling; at least one
added vector with absence is needed (see muse-F107). (b) The spelling
declaration already has a hook — `wire.type` is a policy key (`kernel.py`
POLICIES, POLICY_ORDER `["6-bit", "7-bit-checked"]`, STARTER
`"7-bit-checked"`) — but it is **never enforced**: no code reads
`policy["wire.type"]` outside those lists. A new spelling needs a new
`wire.type` value *and* enforcement. (c) The oracle's clause "a reader
that can't read a spelling refuses with a named code" has no code to
name: the refusal vocabulary has no "unknown spelling" code; a BitPads
body (not JSON) would hit 101 ("body is not JSON") today, misdescribing a
legitimate spelling.

**muse-F82 (major).** Track B oracle: a non-interference test plus decode
properties — for every word in the word-space (or a representative set
covering each profile and each field's boundary values), the 27 vectors'
outcomes under the word's profile equal the exhaustive baseline, except
exactly the vectors in that profile's Track C may-miss set; the decode
must be total, bounded, cheap, stateless; the word recorded in the log
must read back to the same profile. The word is a CLI argument, not a log
entry — no vector mentions it, so no vector tests it directly. Measured:
`header.decode` costs 0.0093 ms — a word decode should be the same order.
Most sensitive vectors: D01 (a word skipping derive changes D01's
outcome), T06 / hardening H01 (authority guards), X01 (the delta
boundary). The framing line recording the word does not exist yet
(proposed: `STREAM/1 open word=<word> profile=<name>`).

**muse-F83 (major).** Track C oracle: the acceptance criterion is the T1
state hash — a profile passes a vector iff replaying that vector's log
under the profile yields the same end state hash as the T1 row (and the
same per-position accept/refuse and codes for the positions it checks).
The vector→stage table predicts each profile's may-miss set; the run
adjudicates — any difference between prediction and run is a finding
about stage dependencies. Table (from the 27 vectors' expects; 1xx→P1,
2xx→P2, 3xx→P3, 4xx→P4, 5xx→P5, 6xx→P6, 7xx→P7): P2: G02 (210), G03
(211), G04 (213); P3: X01 (302); P4: B02 (401); P5: D01 (500), E02 (701);
P6: T04 (602), T05 (602), P02 (601), H02-core (603), E01 (611); P7: N01
(703), T02 (703), T06 (705), T07 (710), P03 (707), R01 (702), hardening
H01/H02/H03 (705); Accepts: G01, B01, T01, T03, P01, H01-core, plus
accepted positions inside refusal vectors. No vector exercises: Z3.3
framing checks (201/202/203), Z2 law checks (no code exists), Z4.11/Z4.12
durability, Z5 rendering. Subtlety (inferred): stages build state that
later stages read (births in P4 feed derive in P5; guards in P7 read
books built in P8 of earlier entries), so skipping a stage can change
vectors whose refusals live in *later* stages — the table predicts, the
run decides.

**muse-F84 (minor).** Spec §9's "X01 has no T1 line" is loose: X01 does
have a T1 row (with a state hash); its second T1 entry is a marker string,
not an encoding — a convention that is undocumented.

**muse-F85 (note).** Oracle inputs pinned by hash:
`reader/python/spec/SOURCES.sha256` pins all four oracle ground-truth
files, and all four verify OK; the hardening copies at
`reader/python/spec/hardening-v0.1c.jsonl` and
`kernel/v0.1c/vectors/hardening-v0.1c.jsonl` are byte-identical today.

## O-2 — New vectors: what the format can and cannot carry

**muse-F86 (major).** The format **can** carry all entry-level new
vectors; 19 drafts verified by running: ACK-01, ACK-02, ACK-03, D1-01,
CON-F01, CON-S01, D01-F, D01-S, X-16383, PH-01, F1-IN01 (undo form),
F1-MAY01, CAP-U01, ACT-01, ACT-02, REA-01, REA-02, ANT-01, ENT-01 — all
pass through the r3 runner. The ack entry form comes from the probe lab
(`f4_ack.py` F4-4): `{"R":"is","s":"thing:receipt-N","o":"thing:acknowledged","m":"true","ev":{"acknowledges":[x]}}`
— books unchanged, a second ack 611, a non-party 610. Note: "posts
nothing" means "does not move the books"; an ack **is** an item in the
fold (it writes `thing:receipt-N · thing:acknowledged = "true"` to the
registry). Proposed: file the 19 drafts as a new entry-level vector set
(with T1 rows generated for each, ids checked against the V-ID
collision). Full texts: in the O family report; read them back before
reuse (see the assembly note at the top of this family).

**muse-F87 (blocks).** Batch vectors are blocked two ways, and the spec
contradicts the code. (a) `vectors.py:run_vector` calls
`reader.submit(line)` per line; `submit_batch` is invoked only from
`kernel.py:open` via `_batch_id` grouping — a vector carrying `"batch"`
fields would run each line separately and never exercise all-or-nothing.
(b) Spec §2.4: "Each entry in a batch is typed against the state before
the batch." Measured: batch [send 100 ops→acme, send 100 acme→bob] — the
second spends money that existed only because of the first — both
accepted, books `book:bob/EUR 100.00`. `submit_batch` submits sequentially
on a deep copy, so entry 2 sees entry 1's effects. The code's reading
("sequential on a copy, all-or-nothing on commit") is the sane one, but
the disagreement must be settled in writing before any batch vector is
drafted. Proposed: settle the typing sentence in the spec first; then
route consecutive same-batch lines through `submit_batch` in the runner.
(Agrees with V-C4, muse-F21 — found independently by two families.)

**muse-F88 (major).** Framing vectors cannot be carried; the format needs
a framing extension. A framing line in a vector's `lines` crashes the
runner with `KeyError: 'M'` (measured: `{"framing": "STREAM/1 time
t=100"}`); the runner opens only the preamble and never `_framing` for
vector lines. This covers V-C2 (the anchors-only clock) and the
validity-cap vector. Proposed: extend the vector format with a `framing`
line kind and a runner hook feeding framing lines through
`open()`/`_framing`, rather than reviving the `spec/conformance/` cases
format — those cases are v0a-era and unusable by v0.1b. One format, one
runner.

**muse-F89 (major).** Profile vectors need a profile field, a runner
parameter, and the profiles themselves. `vectors.py:run_vector`
constructs one `Reader` and submits through the full pipeline; there is no
profile parameter and no `profile` field in the vector schema; the
profiles are undefined (L-PROF). Proposed: add an optional `"profile"`
field per vector (or per run) plus a runner parameter; the expected
outcome is the T1 state hash under that profile, or a named may-miss set.

**muse-F90 (major).** The spelling "vector set" is the 27 themselves,
re-run; no new set is needed. The format is spelling-neutral; only
`writer.line_of` is JSON-bound; the runner needs a spelling parameter and
an alternate line encoder — a runner change, not a format change.

**muse-F91 (major).** The instruction word needs a separate harness, not
the vector format. The vector schema has fields for lines, expects, and
state only; the word's test is the Track B non-interference oracle (CLI
behaviour, not log behaviour). Proposed: a separate harness reusing the
JSONL shape with different fields (`word`, expected profile, expected
decode result, expected 27-outcomes).

**muse-F92 (minor).** X-O-2 — the runner ignores `link` and `partition`
in expects: `_check_pos` checks accept, code, c, births, state, scale
only; `link`/`partition` (e.g. E01's `"link": "records"`,
`"partition": "observed"`) are unchecked annotations. Proposed: either
check them in the runner or drop them from expects.

**muse-F93 (minor).** X-O-3 — the runner silently ignores expects for
positions that never occur: a vector with expect `[{"accept": true,
"pos": 99, "c": 6}]` and 2 lines returned failures `[]`. Proposed: fail
the run on unmatched expects.

**muse-F94 (major).** The 707 validity cap is untestable without anchors:
without a time anchor, a validity-windowed grant is dead, so a re-grant
exceeding its validity fails 705 (no authority) before ever reaching the
707 cap — draft CAP-V01 (parent `valid {until:1000}`, child `valid
{until:2000}`, no anchor) returned 705, not 707.
`kernel.py:_grant_live`: "if v and self.time is None: return False".
Proposed: draft the validity-cap vector only once the framing extension
exists, with a `STREAM/1 time` line first.

**muse-F95 (minor).** Drafting lessons — three first drafts failed for
drafting-rule reasons, not kernel issues: (1) bare names are
role-relative — D01-S first failed because `s:"vm-7"` in an `is` entry
resolves to `thing:vm-7`, a different symbol from the placed `item:vm-7`;
vectors meaning "same thing" across relations must use fully-qualified
names; (2) positions are hand-numbered — ACT-01 first cited the wrong
position (`[3]` instead of `[4]`); (3) an other-side end cannot exist —
F1-IN01's end form failed 603 because an end must carry the same c as its
begin while an other-side end flips O; the working form is the undo
(verified 705). Also CON-S01 is reachable after all: the bit check
precedes the slot-match check, so an S-differing continuation fires 601
before the slot difference is examined. Proposed: record the three as
vector-authoring rules; generate expects from runner results rather than
hand-numbering where possible.

## O-3 — Cost model

**muse-F96 (major).** Per-zone cost table, measured on this VM (CPython
3.12, 2026-12-03): Z0.1 process spawn sub-ms; Z0.2 interpreter start
(`-I`) 25.6 ms median (bare `python3 -I -c pass`); Z0.3 import graph ≈52
ms (77.3 ms with `stream01b.cli` imported, minus 25.6 ms bare); Z0.4 argv
+ dispatch negligible; Z1 per line (`_parse`) 0.0232 ms/line (header
decode 0.0093 ms, canonical JSON parse + shape ≈0.014 ms); Z2 construction
0.319 ms per process (descriptor load + SHA-256 0.0074 ms for 6,134 bytes
+ tables + 768-comparison law check + op laws + state init); Z3.1 file
read + split 0.00012 ms/line; Z3.3 seal verification 0.086 ms per segment
(SHA-256 over 77 KB) + 1 chain hash; Z3 replay 0.078–0.092 ms/line (3
trials, N=1000; one disk-read trial gave 0.040 ms/line — unexplained
variance, reported as a range), of which Z1 ≈0.023, Z4.1–4.8 ≈0.057; Z4.0
derive probe (`complete`) 1.10 ms @ N=10, 7.34 ms @ N=100, 83.1 ms @
N=1000 (≈0.083 ms per state item); Z4.1–4.8 pipeline ≈0.057 ms; Z4.9
journal negligible; Z4.10 line assembly negligible; Z4.11 append ≈0.0007
ms/line (no fsync); Z4.12 seal 0.086 ms per segment + 1 chain hash; Z5.1
render (`model.build`) ≈0.011 ms/entry on top of replay; Z5.4 serve one
full replay + render per GET request (`server.py:80` calls
`model.build(app.log)` per request; no caching). Per-command totals
(exhaustive, measured baseline): `init` ≈78 ms; `add` (1 entry, log of N)
≈77 + 0.16N ms — N=100 → ≈93 ms, N=1000 → ≈237 ms; `show` ≈77 + 0.09N
ms; `state`/`trace` ≈77 + 0.08N ms; `anchor`/`seal`/`bind` ≈77 + 0.08N ms
+ one append/seal hash; `serve` start ≈77 ms, then ≈0.09N ms per request.

**muse-F97 (major).** Z0 dominates every profile: every profile costs
≈77 ms per command because Z0 (interpreter 25.6 ms + imports ≈52 ms)
dominates; the profile choice changes cost only at large N and changes
risk everywhere. Projected per-profile totals (labelled projected — the
non-exhaustive paths do not exist in code): verified ≈77.5 ms, fast
≈77.5 ms, minimal ≈77.4 ms for a 1000-line single-segment log — the four
profiles differ by <1 ms on a short command and by the whole 0.16N ms on
a large log. A compiled init utility changes Z0 entirely — the only thing
moving the ≈77 ms floor. Proposed: state the profile trade-off as
cost-at-N plus risk, not as latency; do not sell profiles as making short
commands faster on CPython. (The L and O cost measurements agree in
magnitude but differ in method — L: interpreter start ~110 ms wall; O:
Z0 77 ms — the cost model should carry ranges, not single constants.)

**muse-F98 (note).** Machine parameters: SHA-256 throughput 845 MB/s
(whether hardware-accelerated is **not** established — the
`algorithms_available` check was inconclusive); page cache warm/cold
(unmeasured — the cold-read cost is unknown; Z3.1 warm read 0.00012
ms/line); disk fsync cost (unmeasurable here — 100 appends with per-line
fsync 0.13 ms vs 0.07 ms without, i.e. noise; `/tmp` is likely tmpfs);
CPU speed and shared-vCPU variance (replay 0.040–0.092 ms/line);
interpreter version (CPython 3.12; the 77 ms startup is version- and
import-dependent); memory (the probe cost scales with state size in RAM).
Proposed: the cost model is the table plus a calibration procedure — a
script measuring six constants on the target machine (Z0, Z2, per-line
replay, per-line parse, per-item probe, per-segment seal) and recording
them — not a set of constants.

**muse-F99 (major).** X-O-1 — the derive probe doubles the per-add cost
at scale, and it is load-bearing: at N=1000 the probe costs 83.1 ms per
add — essentially as much as replaying the whole log — so every `add`
pays roughly twice the replay; the probe cannot be skipped by a profile
without changing who picks F/S/O: `logfile.py:complete` says "a person
never picks them". Proposed: Track C must treat the probe as a fixed cost
of `add`, not a deferrable check — or the spec must change who picks F/S/O
(an owner decision, not a profile choice).

## O-4 — Multi-language contract

**muse-F100 (major).** The 17 items every init utility and reader, in
every language, must satisfy (sources cited in the O family report;
"open" marks unsettled): **1 Identity** (descriptor hash K; preamble
`STREAM/1 kernel=sha256:<K>`; a log naming another kernel is not opened,
200); **2 Pipeline order** (bytes → chain → header → names/births →
derive → links → guards → effect → commit-or-refusal; submission and
replay run the same pipeline, P3); **3 Header** (30-bit layout MSB-first;
T1 alphabet; extended header with XOR fold; delta 14 bits, 302; absence
codes, 301 reserved); **4 Canonical body** (JSON v1; unknown keys refused
101; `sig` reserved); **5 Names** ([kind:]local, NFC, kind regex, local
1–256 bytes, no control/whitespace, 400; births by first mention per
policy, 401; **case-sensitivity DROPPED by the owner decision 2026-12-03**
— the contract must carry the decision, the folding rule open CS-1, not
the spec's old "exact, case-sensitive comparison"); **6 Derivation**
(F=[src], S=[class=resource], O=[owner≠actor]; stored must equal derived,
500); **7 Links** (continuation arithmetic 601/602/603, evidence contracts
per kind 610/611 exactly as in `kernel.py:_entry`, the D1 record-form
decision); **8 Guards in order** — spec §5.6 lists
700·701·702·703·704·705·709·706·707·708·policy(800); the code's order
differs in places (e.g. `_guard_rights` 709/706 runs after the authority
guards; 708 sits inside the `_grant_live` recursion) — the contract must
state the order as implemented or as specified, flagging the difference
rather than picking a side silently. **Open.** **9 Effects** (the
per-phase/relation table; observed vs authoritative partitions;
conservation per (book, unit)); **10 Framing** (six framing lines;
seal/chain §2.2; positions and digests §2.3; batches §2.4 — **with the
batch-typing discrepancy flagged**; unknown framing kinds are traced, not
refused — the contract must say so, or decide otherwise); **11 Refusal
vocabulary** — three kinds, not one (see muse-F102); **12 Trace events**
— the canonical list is the measured 28 fixed names + the `framing.{kind}`
template; pacing is part of the contract; **13 GENESIS and policy** — the
starter profile's 13 policies and values; a policy pack named by hash;
`wire.type` as the spelling hook (currently unenforced — the contract must
define what its values mean); **14 Packs (PACK/1)** — the pack format,
bind admission (213/709/801/402), invalid positions (700); **15 The test**
— (a) pass the 27 vectors with the runner's semantics (including `<K>`
and policy-placeholder resolution, part of the harness and must be
specified, not assumed); (b) reproduce the T1 encodings and state hashes
(27 rows, X01 marker row included); (c) the 6 conformance cases — **which
cannot be run as written**; **16 Versioning** — implementations indexed
against the spec version they work with (P8); a build is not a version;
the descriptor hash is identity; **17 What the contract does not contain**
— the derivation's justification (by reference), the identity design (by
reference to the other conversation — Track D), the packs' contents (by
reference to the pack files). Open parts named: item 11, d-038, the
batch-typing discrepancy, the spelling-refusal code, the identity gate's
content, the profile definitions (L-PROF), the word's framing-line form,
the trace vocabulary's canonical list, code 800 (named, never raised —
what raises it?), the `chain.check` event (named in §8, never emitted —
drop it or implement it?). Proposed: write the contract from this list;
resolve the open parts in order: batch typing, trace list, refusal kinds,
spelling code, then the rest.

**muse-F101 (major).** Trace vocabulary is stale in both directions
(agrees with L X-L-1, muse-F78): spec §8 names 23 events (including
`chain.check`, never emitted) and omits 7 the code emits; the code emits
28 fixed names plus the `framing.{kind}` template; the CSV's "26 events"
matches neither. Spec §8 itself says the vocabulary is "to be finished
with the first build" — it was never finished.

**muse-F102 (major).** The refusal vocabulary conflates three kinds: the
vocabulary as named has 40 codes; as raised it has three kinds the naming
does not distinguish: entry Refusals (37 codes: 35 `Refusal(` sites +
301/302 via `HeaderError`), log LogErrors (102/200/201/202/203),
named-but-unraised (800 — `Refusal(800` appears nowhere in
`reader/python/`). `model.py:REFUSALS` names 40 codes — it adds 201, 202
(raised as LogError, not Refusal) and 800. Spec §5.6's guard order ends
with "policy (800)" — a code no implementation raises. Proposed: the
contract names the three kinds separately with their codes and meanings
(entry-level journaled refusal vs log-level stop vs unraised), and either
assigns 800 a raiser or removes it.

**muse-F103 (major).** The 6 conformance cases are v0a and cannot be run
by a v0.1b implementation (agrees with L, muse-F77): the cases are v0a
logs against the v0a kernel, judged by verbs (`open:`, `verify:`) that do
not exist in the r3 CLI; spec §9's conformance sentence names only the
core vector file while the T1 file covers 27 rows. Proposed: either
rewrite the 6 cases for v0.1b or drop them and fold framing coverage into
the vector format; reword §9 to name both vector files.

## O-5 — Launch contract

**muse-F104 (major).** Contents: 12 sections. Files:
`spec/launch-contract.md` (normative prose, versioned with the spec) plus
machine-readable `spec/launch-profiles.json` (the profile selections the
CLI reads at launch). The launch-paths CSV and zones CSV are the
contract's working indexes, not the contract itself. Table of contents
(proposed): **1 Purpose and scope** (what "launching" means, P1;
operational profiles industrial/agricultural/military/deep space); **2
The math path as the fixed root** (Z2 runs before any log line is read; a
launch that cannot build its tables cannot trust anything it reads, P5;
the derivation itself lives by reference, not in the contract — this
answers parts-001's open question: start from the contract inward, with
the math path as the fixed root the contract builds on); **3 Profiles**
(named selections once L-PROF defines them: per profile, which sub-zones
run, which are deferred, the risk of each deferral); **4 Admission rules**
(per sub-zone, trigger, what it admits, what it refuses, P2; the refusal
vocabulary); **5 Deferrals** (every deferred check named as a path of its
own, with cost and risk, P6; a skipped check is only skipped by naming
the skip, so the skip appears in the record, P7); **6 Identity gate
(interface)** (trigger, admission-rule slot, what an unaffirmed opening
records; content by reference to the other conversation's
authority/identity design, Track D); **7 Cost model** (the O-3 table plus
machine parameters and the calibration procedure); **8 Multi-language
contract** (by reference to O-4's 17 items); **9 Time** (anchors, deltas,
time units, system vs NTP; the anchors-only clock d-020; who may write an
anchor d-038, open); **10 Transport** (how logs move between machines;
the kernel doesn't move logs, something else does — currently unnamed as
a part); **11 Operator** (the human or agent running it, the
approval/attestation path — currently unnamed as a part); **12 Versioning
and indexing** (the contract versioned with the spec it constrains;
implementations indexed against the spec version, P8; the refusal
vocabulary, trace events, and T1 file referenced, never copied, P9).
Proposed: create the two files; the profiles-as-data file is what the CLI
reads at launch, so the contract is executable, not only prose. Unknown:
whether the owner wants profiles as data alongside prose, or prose only.

## O-X — New issues found during probing

**muse-F105 (major).** X-O-4 — `wire.type` is declared but unenforced:
grep finds it only in POLICIES/POLICY_ORDER/STARTER; no code reads
`policy["wire.type"]` outside those lists. Proposed: define what each
value means and enforce it at parse time (Z1.4). (Agrees with muse-F81's
oracle gap (b).)

**muse-F106 (minor).** X-O-5 — two `STARTER` literals:
`logfile.py:STARTER` and `vectors.py:STARTER` are separate dicts with
identical values (13 policies); nothing pins them. Proposed: one canonical
`STARTER` imported by the other, or a check that they agree. (Agrees with
V-A1, muse-F1.)

**muse-F107 (major).** X-O-8 — the extended (10-symbol) header is
untested by the 27 and by the T1 file: grep finds `absent` 0 times in both
vector files; the T1 header lengths are 90× 5-symbol + the X01 marker.
Proposed: at least one absence vector with a T1 row before the spelling
oracle runs.

---

## Cross-cutting: agreements, corrections, consolidation

**Findings reached independently by two families (agreement, not
duplication):** the trace vocabulary mismatch (L X-L-1, muse-F78; O
X-O-6, muse-F101); the 6 conformance cases are v0a-era (L, muse-F77; O,
muse-F103); `wire.type` declared but unenforced (L-SPELL, muse-F63; O
X-O-4, muse-F105); the `STARTER` duplication (V-A1, muse-F1; O X-O-5,
muse-F106); the batch spec/code disagreement (V-C4, muse-F21; O X-O-7,
muse-F87); the build-specs absence (V-A1, muse-F1; CS X-CS-3, muse-F44).

**Corrections to the brief and to the lab's own files:** the CSV's R1
"35 codes" counts only the `Refusal(` sites in `kernel.py` (verified:
35); the full Refusal vocabulary is 37 (plus 301/302 via `HeaderError`);
the named vocabulary is 40 (`model.py:REFUSALS`). The CSV is right on its
own terms; the contract must use the full count. The CSV's T1 "26 events"
is wrong — the code emits 28 fixed names plus the template; spec §8 names
23. Spec §9's "X01 has no T1 line" is loose (see muse-F84). The brief's
O-2 premise ("the format cannot carry them") is half wrong: the format
**can** carry all entry-level new vectors and spelling vectors; the limits
are the runner (framing, batches, profiles) and the subject matter (the
word). `notes/vectors-001.md` says "6 conformance cases are v0a-era" —
verified true, and stronger (they cannot be run at all under v0.1b).

**Consolidation (O side):** two consolidations, neither losing anything:
(1) no separate spelling vector set is needed — the 27 re-run per spelling
**are** the spelling vectors; (2) profile vectors reuse the existing
format with an additive `profile` field rather than a new format. No
diagnosability is lost.

**What is still unknown, across all four families:** V-A1 (where normative
policy definitions live); V-A3/CS-1 (fold-at-parse vs compare-folded, and
(a) vs (c)); V-A8 (the seed-kind set for the pack-only ladder); V-C1
(whether a live pending item may be acknowledged, §5.5 wording); V-C2 /
V-C8b (the framing-line format, string vs dict); V-C4 (batch semantics,
sequential vs snapshot, + the runner path); V-C9 (double-begin and
failed-end decisions); V-C11 (whether the anchor should bound the delta —
a kernel change); V-ID (owner approval for the rename); V-C3 (the D1 Pack
rule); L-D038 (the anchor-authority mechanism — format change vs identity
gate); L-PROF (bind in `verified`, and where the skip is recorded);
L-IDENT (the per-profile trigger flags); L-WORD (the budget-breach
outcome, refuse vs degrade, and the framing-line format); O-5 (profiles
as data vs prose only); the trace-vocabulary reconciliation (spec §8 table
brought to code); the `verify` subcommand (add it, or rewrite EXPECTED);
code 800 (assign a raiser or remove it); the O-2 draft-vector texts (in
the O family report — recover before reuse); whether any real log outside
the vectors holds both spellings of a name with separate balances/grants;
whether the 6 v0a-era conformance cases embed uppercase unit spellings in
EXPECTED.
