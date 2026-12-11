# Reader crosswalk completion

## Question

What exact source-by-source Money Lens and Flow/System Lens mapping, evidence, effect, Reader wording and fixture status should guide implementation of the v0.1c Reader?

## What was done

- Completed crosswalk edition 0.2 as a Reader implementation handoff in `files/notes/crosswalk-v0.2-2026-12-09.md`.
- Extracted all 28 pair rows and 56 directional phrases from the master `.ods`, preserving exact pair/phrase IDs, text, debit/credit sides, workbook effects, examples, cues, and frequency judgments.
- Added independent Flow/System Lens guidance for all 16 Universal Domain archetypes, with explicit identity/unit/effect/evidence/display requirements and candidate fixture or unmapped/open status.
- Kept the Money Lens, Flow/System Lens, and Pairs application's 14-code snapshot distinct. No cross-lens mapping, spec change, decision, kernel edit, or workbook edit was made.
- Isolated this work in a new lab because the earlier crosswalk lab worktree had an unrelated Reader implementation in progress; that code was not captured or modified.

## What was learned

- The Reader needs an explicit Money Profile for account identity/category, currency unit, step, class, balance convention, and evidence. v0.1c label packs name identities but do not assign accounting categories.
- A generic Money Lens `to` candidate can show book postings, while the workbook's account-category effects remain a separate interpretation. Economic events such as accrual/payment, obligation/settlement, stock movement/write-off, netting, close, and correction may need distinct facts.
- The Flow/System Lens can show the 16 archetypes independently. Several are not direct kernel relations; `may` is authority rather than debt, and compound entries, batches, and citations must not be substituted for the Universal Domain's 1111 marker.
- No row-specific Money Lens or archetype-specific kernel vectors exist. The note names proposed Reader fixtures and separates them from actual kernel conformance vectors such as KI01/KI02 and KM01–KM03.
- A document completeness check found all 28 pair IDs and all 16 archetype IDs, with no trailing whitespace. No implementation tests were run.
