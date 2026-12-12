# pairs and flow archetypes crosswalk

## Question

How do the exact versioned BitLedger account pairs, Pairs phrases, and universal flow archetypes map to STREAM v0.1c relations, entries, book effects, units, and kernel rules?

## What was done

- Read the exact 28 pair rows and 56 phrase rows from the master `.ods` without editing it.
- Located the Pairs application, its account-type inference helper, and the cited financial-pair and universal-domain tables in the local archived checkouts; recorded exact commit snapshots in the proposed crosswalk.
- Compared those tables with v0.1c, the Python and Rust kernels, the Reader name map, the glossary, the kernel vectors and the earlier STREAM reviews.
- Wrote Markdown and HTML editions of crosswalk 0.1 in `files/notes/`.
- No tests were run; no code, spec, decision log, glossary or workbook was changed.

## What was learned

- The Pairs application has 14 codes with 42 named normal/reversal/edge descriptions; the STREAM workbook has 28 account-category pairs and 56 directional phrases; BitLedger Universal Domain has 16 archetypes. These are separate models. The O-rule probe's 52 strong consequences and the kernel's 52 vectors are separate counts again.
- A candidate financial adapter could express each phrase as a signed `to` posting from a credit-side account to a debit-side account. This requires an explicit account-polarity convention; when a credit-side book goes below zero, v0.1c requires issuer permission for a record-class unit. This may connect d-090 to accounting profiles, but it is not an accepted mapping.
- The universal archetypes mix flow patterns with obligations, reservations, snapshots, corrections and a cross-record continuation marker. They need distinct translations; numeric code equality is not a mapping.
- Resource inflow/loss scenarios need explicit boundary identities and resource-class vectors. Distribution, aggregation and transformation need per-unit and whole-state fixtures after the owner approves a profile.
- Claude's glossary gap is confirmed. The Reader's built-in identity table omits seed Register 12; it falls back to a generic kind/register name instead of `kernel:issuer`.

## Failed attempts and limits

- One shell inspection command had an unbalanced backtick quote and did not run; it was corrected without changing files.
- An initial patch targeted a guessed path ending in `-codex`, while the generated worktree used that suffix in a different component. It created only a temporary untracked directory; the note was copied into the correct worktree, and the path issue is recorded here.
- The first `lab save` call was made from the working folder, where the lab registry is unavailable; it reported `no lab`. The save was rerun from the STREAM repository root and captured both files.
- The BitLedger documents came from an archived local checkout at commit `b67042390de2cb60d70f7cc6d41786ad1d50e92a`, dated 2026-06-10 and 24 commits behind its configured `origin/main`. The crosswalk does not claim that snapshot is current upstream.
- The Pairs application was read at commit `f35a069004766baeb83817b9047194a484bec11a` (2026-08-05) on branch `fix/journal-naming-resolution`; unrelated working-tree changes existed outside the inspected pair and inference files. No Pairs repository files were edited.
- The external BitLedger source files are not tracked in STREAM. The crosswalk therefore records their repository, filenames, sections and exact snapshot, and leaves adoption/version confirmation open.

## What was learned
