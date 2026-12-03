# Brief 001 — Working method and comparison protocol

**Status: brief, issued by the owner 2026-12-03.** How each agent works,
what it delivers, and how the two findings sets are compared. Both agents
follow the same method so the findings are comparable.

## The findings format

Each agent delivers two files in this lab:

- `<agent>-findings-001.md` in `notes/` — one section per issue id.
- `<agent>-findings-001.csv` in `traces/` — one row per finding.

`<agent>` is `muse`, `claude`, or `codex`. The CSV columns, in order:

`finding_id, issue_id, agent, severity, claim, evidence, recommendation, status`

- `finding_id`: `<agent>-F<number>`, numbered in the order written.
- `issue_id`: the id from `traces/brief-issues.csv` (or a new id you
  created for an issue the inventory missed, prefixed `X-`).
- `severity`: one of `blocks` (the design cannot proceed soundly until
  this is settled), `major` (a real defect or gap with a concrete fix),
  `minor` (a wart, a wart worth fixing, or a small gap),
  `note` (an observation that changes no decision), `not-an-issue` (the
  inventory's claim does not survive checking).
- `claim`: one sentence, the finding itself.
- `evidence`: file + line (or section) for every measured claim; "inferred
  from <finding_id>" for inferred claims; "proposed" for recommendations.
  No claim without evidence.
- `recommendation`: what should be done, or `none` if the finding needs
  no action.
- `status`: `open` (everything starts open), `owner-decided` only if the
  standing decisions already cover it.

The note carries the same findings in prose: per issue, the verification
(what you read and ran), the finding, the severity, the recommendation,
what is still unknown, and what would settle it. Keep failed attempts in
the note — a check that did not work, and what it showed.

## Evidence rules

- **Read the source, not the summary.** The brief's account of an issue
  is a pointer. Verify it against the cited file before writing a finding
  about it. If the brief is wrong, the finding is "the brief is wrong
  here", with the file and line.
- **Run code where the claim is about behaviour.** A claim that the reader
  does X is measured by running the reader (through `record.py lab test
  <id> --by <agent> -- <command>`), not by reading the code alone. State
  which you did.
- **Separate measured, inferred and proposed.** Measured: from running
  code or reading a file. Inferred: follows from measured claims — name
  the claims it follows from. Proposed: a recommendation — label it as
  such. A finding that mixes the three without marking them is not a
  finding.
- **A difference is a finding.** Where the spec's story and the code's
  behaviour disagree, record the disagreement with both sides cited. Do
  not smooth it over, and do not pick a side without saying so.
- **Quote, don't paraphrase, where the wording matters.** A refusal code,
  a rule, a decision — quote it exactly, with its source.

## The severity scale, applied

- `blocks`: the design cannot proceed soundly until settled. Examples in
  this inventory: the D1 polarity has no vector (V-C3) only if the launch
  contract depends on it; the law-check failure having no record (L-L01)
  only if a profile must survive it. Use sparingly — most things are not
  `blocks`.
- `major`: a real defect or gap with a concrete fix. Most of family V-C
  (the missing vectors), the placeholders (V-A1), the D01 one-bit coverage
  (V-A4).
- `minor`: a wart with a small fix. The self-citing H02 (V-A5), the
  unexplained action 14 (V-A6), the assumed scale (V-A7).
- `note`: an observation that changes no decision. The chain starting as
  64 zero hex characters (F-Z2.6); the one-symbol lookahead (F-Z1.2).
- `not-an-issue`: the inventory's claim does not survive checking. Say so
  with the evidence — this is as valuable as a confirmed finding.

## What each agent must not do

- Do not edit the brief files (`brief-001-*.md`, `brief-issues.csv`).
  If the brief is wrong, say so in your findings.
- Do not edit the other agent's files, branch, or working copy.
- Do not edit anything outside this lab. No spec changes, no reader
  changes, no vector rewrites, no merges, no pushes. Analysis only.
- Do not mark anything adopted, accepted, rejected or decided. Only the
  owner decides. The standing decisions are in
  `notes/brief-001-decisions.md`.
- Do not hand-edit `evidence/`. Every test run goes through `record.py
  lab test <id> --by <agent> -- <command>`.
- Do not put secrets, personal data or machine paths in the lab.

## New issues

If the inventory missed an issue, add it: give it an id (`X-<agent>-<n>`),
write it up in your findings note with the same treatment as an inventory
issue (source, question, verification, finding, recommendation), and add
a row for it in your findings CSV. Do not edit `brief-issues.csv` — the
comparison phase folds new issues into the merge table.

## The comparison phase (after all three findings land)

Run by the owner with Muse's help. No agent runs it on another's work.

1. **Merge table.** One row per finding, columns: finding, Muse's verdict,
   Claude's verdict, Codex's verdict, verdict (agree / disagree /
   unique-to-one), evidence each side cited. Prepared by Muse from the
   three findings CSVs.
2. **Agreements** stand as agreed findings, with all three agents'
   evidence cited.
3. **Disagreements** are stated as disagreements, with all sides'
   evidence quoted. They are not resolved by averaging, and not resolved
   by any agent alone. The owner decides, or asks for a further check.
4. **Unique findings** (one agent only) are kept, flagged single-sourced,
   and the other agents are asked (by the owner) whether it stands on
   re-checking.
5. **Not-an-issue verdicts**: if all three agents agree an inventory item is
   not an issue, it is struck from the inventory with the evidence cited.
   If they disagree, it stays open.
6. **The merged findings file** is written only after the owner decides
   what becomes a decision, a spec proposal, or further work. The merge
   table is the record of the comparison; the merged file is the record of
   the owner's decisions on it.
