# Master initialization ledger and readiness-gate crosswalk

## Scope

Read-only comparison of the initialization handoff's master workbook pair and a crosswalk of its final ledger rows against the candidate first-entry readiness gates. This does not edit either workbook or decide the candidate seed.

## Workbook pair comparison

The handoff says the ODS and XLSX are independent saved files, not automatically synchronized. Both source files have the same recorded modification time (2026-12-06 04:09:43 local) but different file hashes, as expected for different container formats. The XLSX has 38 worksheets.

To check saved cell content, the ODS was converted to a temporary XLSX with LibreOffice headless. The original XLSX and converted XLSX were parsed as OOXML: worksheet names, nonblank cell values, formulas and cached values were compared by cell address. All 38 sheet names matched and there were zero nonblank cell differences. Differences were limited to blank-cell representation in three sheets. The check does not compare visual formatting, comments, charts, drawings, named ranges, or other workbook metadata. It establishes same saved cell content for this snapshot, not future synchronization or complete file equivalence.

## Readiness and capability boundary

The master workbook's `Operation ledger` has 47 operation rows. Its final first-log/readiness sequence is:

- H01 first log boundary: open design;
- H02 initial authority: open design;
- H03 first state value: working direction, details open;
- H04 append first act: open design;
- H05 first assertion: proposed sequence;
- H06 first transfer: conditional example;
- H07 first grant: conditional example;
- H08 readiness predicate: open;
- H09 later reopen/replay: implementation option.

The candidate `first_entry_readiness.csv` has eleven gates, none verified. Its gates assess whether there is a fixed reader, canonical input contract, initialized state, deterministic accepted/refused outcome, durable retention and replay sufficient to process a first arbitrary input. That is a processing-readiness question. It is not a demonstration that the supported semantic operation families are complete or that an ordinary first assertion, transfer, or grant can be executed from that state.

H01, H02, H04, H08 and H09 overlap the initialization gates. H03 and H05–H07 extend the inquiry into the first actual domain state and first operations. They should remain distinct: making all those operations prerequisites for parsing any first arbitrary entry would overstate readiness, while omitting them from a full-capability assessment would understate the design's intended breadth.

## Priority finding

The most consequential unresolved dependency at the first-operation boundary is authority: H02 asks whether initial authority is required or can be deferred; H07 asks whether a grant is necessary before the first ordinary entry. The candidate seed assumes initial stewardship as an explicit trust premise, while the codeable plan requires Genesis/root policy and authenticated authority. A-089 now traces the source distinctions between (a) a conditional first assertion without an explicit grant guard, (b) the first scoped grant, and (c) the protected action that consumes it. This does not establish a grant-free claim policy or supply a complete canonical first-grant transcript. The next investigation is to compose the addressed semantic path with a Genesis prefix and verify root-to-steward mapping, shifted activation/fresh addresses, and replay; retain local-use alternatives and never treat a root name as authentication.

## Evidence files and hashes

- `labs/2026-12-05-initialization-synthesis-and-session-robotics-codex/artifacts/stream-init-ledger.ods` SHA-256 `168f944d2c7825175fd31a165d27eaa5b1308901100deeb82b6d146275c5d5f3`
- `labs/2026-12-05-initialization-synthesis-and-session-robotics-codex/artifacts/stream-init-ledger.xlsx` SHA-256 `500479ef4bcf5c39764abc525ad17ac6bfdcb8259e318ee93ce171c8a5d27d9d`
- `labs/2026-12-06-initialization-context-and-readiness-probe-codex/experiments/context_probe/first_entry_readiness.csv`
- `docs/creation/review/15-candidate-seed-language-and-activation.md`
- `docs/creation/review/12-codeable-unfolding-kernel-plan.md`

## Status

Saved-content consistency is demonstrated for the workbook pair at this snapshot. The wider readiness/capability distinction and first-authority path remain design/research questions. No owner decision or standard change is made.
