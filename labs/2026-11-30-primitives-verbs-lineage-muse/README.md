# Primitives, verbs and lineage

## Question

Can the 128 positions be asked afresh as universal verbs, and what does
the lineage of the core concepts actually rest on — resonance or direct
influence?

## What was done

Two threads, both from 2026-11-29–30, gathered here on 2026-12-01:

**1. The verb question, asked afresh.** The 128 positions were re-asked
one by one — "what universal verb or action makes the most sense here?" —
in batches (0–3, 4–11, 12–63, 64–127), each compared against the existing
ZAKO/proposed name (agree / differ / rename / split / fills open), each
with an earning behaviour, a human scene, and a draft orchestration rule.
The two editable halves were merged into one 128-row table
(`artifacts/verb-table-0-127.html`). Totals: Agree 51, Fills open 65,
Differ 7, Split 3, Rename 2. Mirror verdict: same verb different voice
19, different verb 45, inverse 0 — the F bit never inverts; inversion is
the D bit's job. Landmarks: c=64 CAPTURE (OPEN creates the boundary,
CAPTURE fills it); c=72 JOIN (confirms the batch 4–11 prediction);
c=76–77 ALLOW/BAR (twins of GRANT/REVOKE); c=79 SEND (neither DISBURSE
nor ACK). The primitives restatement (`notes/primitives-and-first-four.md`)
states the step 4 finding (count forced, naming interpretive) and the
step 11 → 12 gap (12's combine is not a consequence of 11's cross),
neither smoothed.

**2. Lineage, with provenance.** The lineage assessment
(`notes/lineage-assessment.md`) checked ~30 candidates: 9 genuinely
apply, ~12 partial, 3 do not apply. Two cuts: the fold is event sourcing
(Greg Young / Fowler 2005), not a STREAM idea; Books conservation's
closer ancestor is a conservative Petri net, not linear logic. The
Lineage of Core Concepts folder (`notes/CHARTER.md`,
`notes/provenance-log.md`, `notes/purview-timeline.md`, `data/lineage.csv`)
tracks every connection with dates on both sides, so nothing can be
projected backward: STIT, dynamic logic, and Kleene were NOT in purview
during STREAM's early development (Morgen, 2026-11-30). Seed rows: 24 —
17 retrospective resonance, 1 direct lineage (Laws of Form, the repo
names it), 1 independent reinvention (event sourcing / the fold),
3 rhyme only, 1 not assessed (ZAKO, origin unknown), 1 unearned
projection kept on record as retracted (the fold as a STREAM invention).

Also in this Lab: Claude's 2026-11-30 update on the logic giving shape
to the 128 (table page + diagram — PROPOSED, not adopted), and the
Sumerian bullae / Unicode record grammar, v1 and v2 (v1 carries a
corrected S-bit error in its pasted examples; v2 is a proposed complete
record grammar with 17 slots).

## What was learned

- The stored form is "6 bits + a verb table" unless the construction-order
  reading holds (see the old Lab's construction-order test, restored to
  `2026-11-29-unfolding-kernel-muse` — it lives there, not here).
- The lineage is mostly resonance. The folder exists so that balance can
  never quietly invert.
- Six forced re-asks of frame twins remain open (c=8 ADMIT, c=6 ACCEPT,
  c=9 RELEASE, c=21 EXPIRE vs c=53 LAPSE, c=38 CHARGE, c=7 SPEND) and
  three homonym-vs-one-act decisions (ADMIT, ACCEPT, RELEASE).

## Status of this package

DRAFT lab-ready package, assembled 2026-12-01. `lab.json` here is a
DRAFT in the spec §8 shape — `record.py lab new` must generate the real
one when a healthy checkout exists. `engages` is empty: engages are added
through `record.py lab engage` after creation, against indexes this
package cannot resolve. `evidence/` is empty: no `lab test` run has been
recorded for this Lab yet. `files/` holds only `.gitkeep`: this Lab's
new files are carried in `notes/` (prose), `artifacts/` (HTML pages) and
`data/` (the lineage CSV/XLSX) in this package; their repo paths on
publication are for the owner to confirm. `data/lineage.xlsx` is
provisional — binary, so lab-check rule 6 cannot verify it by reading;
the CSV is the filed record.
Status: `open`. Nothing here is marked accepted or rejected.
