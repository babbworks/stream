# Lineage of Core Concepts — Charter

**Status:** working record, local-only. Created 2026-11-30.
**Purpose:** track, for every claimed connection between STREAM and an earlier
tradition, *what kind of connection it is* and *when it entered the picture* —
so the standard never claims an influence that did not happen.

## The anti-projection rule

1. **No connection is called lineage without evidence.** A plausible resemblance
   is not evidence. A shared word is not evidence.
2. **Everything starts as resonance until proven otherwise.** A new connection
   enters `lineage.csv` as RETROSPECTIVE RESONANCE (or RHYME ONLY, or
   NOT ASSESSED) by default. It moves up only on evidence, never on
   plausibility.
3. **Only Morgen can move a connection from resonance to in-purview.**
   Only he knows what was in his purview when each STREAM element was made.
   No one else may assign DIRECT LINEAGE or IN PURVIEW.
4. **Dates decide what lineage cannot be.** If the source postdates the STREAM
   element, the connection cannot be lineage — the arithmetic forbids it,
   whatever the resemblance. `lineage.csv` carries both dates on every row so
   this check is mechanical.
5. **Retractions stay on the record.** An unearned projection that was made
   and withdrawn is logged in `provenance-log.md` and kept as a row with
   status `retracted`. It is never deleted, so it cannot quietly be re-made.

## Relationship taxonomy

Every row in `lineage.csv` carries exactly one relationship:

| Relationship | Meaning |
|---|---|
| DIRECT LINEAGE | Documented influence: cited in a repo/design doc at the time, or a dated note showing the source was read before the element was written. Evidence required. |
| IN PURVIEW | Morgen knew the source at the time, but it is not demonstrably the source of the element. Plausible influence, marked as such. Assigned by Morgen only. |
| RETROSPECTIVE RESONANCE | Discovered after the fact. The STREAM element was built independently; the earlier work clarifies or corroborates but did not cause it. |
| INDEPENDENT REINVENTION | The same result reached independently, with the earlier statement noted and dated. |
| RHYME ONLY | A shared word or shape with no substantive connection. Recorded precisely so it is not upgraded later. |
| UNEARNED PROJECTION | A claim that was made and retracted. Kept, not erased. |
| NOT ASSESSED | No verdict yet — origin unknown, or the source not yet checked. |

## Hard vs soft correlation to the living standard

- **Hard correlation** — DIRECT LINEAGE or IN PURVIEW. It *constrains* what
  the standard may claim about its own origins. A hard correlation is a fact
  about the standard's history.
- **Soft correlation** — RETROSPECTIVE RESONANCE, INDEPENDENT REINVENTION, or
  RHYME ONLY. It may *clarify* the standard (a better vocabulary, a sharper
  test, a prior-art warning) but it never justifies a claim about where the
  standard came from.

Nothing in this folder changes the standard itself. A hard correlation may
constrain a claim the standard makes; a soft correlation may inform a design
decision; neither edits the standard without a separate decision.

## Source of truth

`lineage.csv` is the source of truth. The spreadsheet (`lineage.xlsx`) is a
view of the same data, generated from the same rows. Any HTML lineage page is
*generated from the CSV* — a page may never claim more than the CSV allows.
If a page and the CSV disagree, the CSV wins and the page is wrong.

## Location

This folder stays local in the workspace — **not in the `babbworks/stream`
repo** — until the purview timeline is filled in and the rows are settled.
It is about the standard's own history, and it needs Morgen's purview input
before it is fit to sit next to the standard.

## How to add or change a row

- New connection: add a row as RETROSPECTIVE RESONANCE (or RHYME ONLY /
  NOT ASSESSED) with `status` open, `claim_date` today, and the evidence
  that supports even that much. Log it in `provenance-log.md`.
- Upgrade (resonance → in-purview / direct lineage): only on evidence named
  in the `evidence` column, and only by Morgen for IN PURVIEW. Log it.
- Retraction: set `status` to `retracted`, keep the row, add a
  provenance-log entry stating what was claimed, why it was withdrawn, and
  what replaces it. Never edit an old log entry — append a new one.

## Dates in `stream_first_seen_date`

That column means *first attested in the record available to Muse*, not
necessarily the date the element was created. Elements that live in repo
design docs predate the 2026-11-26 study that first read them; those rows
are marked `c. 2026-11-26 (uncertain)` rather than given false precision.
