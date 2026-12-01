# Provenance Log — Lineage of Core Concepts

**Rule: append-only.** New entries are added at the end with today's date.
Old entries are never edited. A retraction is a new entry stating what was
claimed, why it was withdrawn, and what replaces it — never an edit to the
entry that made the claim.

---

## 2026-11-29 — First-pass lineage page built

**Actor:** Muse (subagent-built web artifact, delivered in the STREAM chat).
**What happened:** "STREAM's Lineage — What the History of Action Logic
Already Established, and What It Didn't" was built as an HTML page
(`workspace/stream-lineage/stream-lineage.html`), with a ten-row table:
STIT, dynamic logic / PDL, Pratt's action logic ACT, deontic logic, Kleene
algebra with tests, linear logic, speech act theory, situation / event
calculus, relation algebra, Laws of Form. Each row gave what the tradition
established, what STREAM takes from it, and what STREAM leaves behind.
**Evidence:** the page itself; sources checked against the 128-position
table, the relations-and-matrix derivation, and the primitives restatement.
Only three links were verified byte-for-byte (SEP Logic of Action, Wikipedia
STIT, Wikipedia dynamic logic); five traditions were marked "standard
reference — verify before citing elsewhere".
**Problem recorded here, not hidden:** the page presented all ten traditions
without provenance distinctions — no row said whether the tradition was in
Morgen's purview during STREAM's creation, a later discovery, or an
independent reinvention. The fold was presented in a way that let it read
as STREAM's own. That is the unearned-projection risk this folder exists
to prevent.

## 2026-11-29 — Lineage assessment written

**Actor:** Muse (subagent research assessment).
**What happened:** `workspace/stream-lineage-assessment/lineage-assessment.md`
(488 lines) assessed ~30 further candidates by web search, ancient and
modern, including ones with unknown creators. Verdict: 9 apply, ~12 partial,
3 do not apply, 1 not assessable (ZAKO), 1 not assessed (Ibn Sina).
**Findings that change the record:**
- The fold is not a STREAM idea: event sourcing states it in the same words
  (Fowler 2005; Greg Young 2010), and category theory gives its formal home
  (a catamorphism). The address system on the folded elements is the
  addition.
- Books conservation has a closer formal ancestor than linear logic: a
  conservative Petri net is defined as token-preserving (Petri 1961–62).
  Linear logic is the weaker rhyme.
- Karma-as-conservation rejected: karma is conditional and non-quantitative;
  STREAM's conservation is mechanical and arithmetical. State the contrast
  or cut it.
- Authorless technologies section: Sumerian bullae, split tallies,
  double-entry (no inventor; 1250–1350, Pacioli 1494 only codified), Roman
  formula — authority from use, not from an author.
**Cuts flagged for any lineage page:** any claim the fold is STREAM's;
linear logic as *the* conservation ancestor; any karma-as-conservation
rhyme; "frame" as a shared word; Duns Scotus, Xunzi, Ibn Sina (until
checked); ZAKO as a historical source.

## 2026-11-30 — Morgen's instruction: STIT, dynamic logic, Kleene not in purview

**Actor:** Morgen Peers.
**What happened:** Before extending the lineage work, Morgen instructed
that it be checked against what was actually in the picture at each point
in the standard's creation, so no backward association is projected that
was not there. Specifically: STIT theory was not actively in his purview
during STREAM early development, nor was dynamic logic, nor Kleene
algebra. He asked for a proposal for tracking the new "Lineage of Core
Concepts" as its own folder of a few documents, including a CSV and a
spreadsheet.
**Evidence:** his message in the STREAM chat, 2026-11-30 08:12 EST.

## 2026-11-30 — This folder created

**Actor:** Muse.
**What happened:** `workspace/stream-lineage-of-core-concepts/` created with
five documents: CHARTER.md (anti-projection rule, relationship taxonomy,
hard vs soft correlation, CSV as source of truth, local-only), lineage.csv
(24 seed rows), lineage.xlsx (same data, three sheets), purview-timeline.md
(stages pre-2026-11-26 through 2026-11-30, with gaps marked TO BE FILLED
BY MORGEN), and this log.
**Seed-row decisions recorded:** the ten first-pass traditions entered as
RETROSPECTIVE RESONANCE except Laws of Form (DIRECT LINEAGE — the repo
names it); STIT, dynamic logic, and Kleene marked "not in purview at time
of element" per Morgen 2026-11-30; the nine assessment applies entered as
RETROSPECTIVE RESONANCE except event sourcing (INDEPENDENT REINVENTION);
three rhymes entered as RHYME ONLY; ZAKO entered as NOT ASSESSED with
origin unknown; the fold-as-STREAM's claim entered as UNEARNED PROJECTION
with status `retracted`.
**Status:** folder is local-only in the workspace, not in the
`babbworks/stream` repo, until the purview timeline is filled in and the
rows are settled.
