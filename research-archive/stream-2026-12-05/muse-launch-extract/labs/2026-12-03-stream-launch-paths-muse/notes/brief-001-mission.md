# Brief 001 — Deep analysis of the launch-paths issues and opportunities

**Status: brief, issued by the owner 2026-12-03. Not a design decision.**
This is the prep package for a three-agent operation: **Muse**, **Claude**
(the agent who authored labs `2026-11-30-v0-1b-direction-claude` and
`2026-12-01-assemble-on-stream-claude`) and **Codex** analyse the same
issues in parallel, from the same brief and the same references, and their
findings are then compared. The comparison is a separate phase, run by the
owner with Muse's help — no agent merges another's work.

## The mission

The launch-paths lab (`2026-12-03-stream-launch-paths-muse`) has produced,
in one morning, a survey of existing indexes, ten draft principles, a
24-row path map, a zone map (5 zones, 38 sub-zones, 7 granularity levels),
a hardware dividing line, and a critical reading of the 27 conformance
vectors. That work surfaced more issues and opportunities than it closed.
The mission is to analyse each one deeply — weak assumptions, consolidation
candidates, coverage gaps, open design questions — and to return findings
that are checkable: every claim tied to a file and a line, every
recommendation separated from what was measured, every disagreement with
this brief stated plainly.

The output of this operation is not a decision. Only the owner decides.
The output is the material a decision can be made from.

## Scope — what is in, what is out

**In:** the issue inventory in `notes/brief-001-issues.md` (tracked in
`traces/brief-issues.csv`) — the vectors critique (weak assumptions A1–A8,
consolidation candidates, coverage gaps C1–C11), the launch-paths open
questions (law-check failure, item 11, d-038, zone questions Q-Z1–Q-Z4,
profiles, identity gate, body spellings, instruction word), the zone-map
findings, the hardware return addresses, and the case-sensitivity decision
and its blast radius.

**Out:** implementing any of it. No spec changes, no reader changes, no
vector rewrites, no merges, no pushes. Analysis only. A finding that says
"do X" is a recommendation attached to evidence, not an instruction to do
X. The Assemble lab's open items (ASM-002/004/005, X1, A-089, S1 timing)
are out of scope unless an issue in the inventory touches them — they
belong to that lab.

**The three tracks that structure the work** (from the fresh-design plan):

- **Track A — body spellings.** JSON optionality; BitPads as the dense,
  integrity-carrying spelling; a minimal binary. The oracle test: the same
  entry in every spelling gives the same position and the same state hash
  across the 27 vectors.
- **Track B — dense instruction word and zones.** A short packed word in
  the header's 64-symbol alphabet naming an opening profile; decode in Z1
  (stateless, bounded, no I/O); the zone map as the cost model.
- **Track C — launch contract and profiles.** Exhaustive (today's default,
  now an option), verified, fast, minimal — each with cost and risk in
  writing; the identity gate as an interface to the other conversation's
  authority/identity design.

## The questions each agent must answer

For every issue in the inventory, each agent answers, in its own findings
file:

1. Is the issue real? Verify it against the cited source — read the file,
   do not trust the brief's summary of it.
2. How bad is it? Use the severity scale in `notes/brief-001-method.md`.
3. What exactly would fix it, and what would the fix cost (in spec words,
   in code, in vectors, in test time)?
4. What does it interact with? Name the other issues it touches.
5. What is still unknown after your analysis, and what would settle it?

Plus three questions that cut across the inventory:

6. Is there anything in the inventory that is **not** an issue — a
   finding that does not survive being checked? Say so, with evidence.
7. Is there an issue the inventory **missed**? Add it, with the same
   treatment.
8. Of the consolidation candidates, which ones lose something real if
   taken (diagnosability, a code, a property) — and is the loss worth it?

## Deliverables (per agent)

- **Findings note:** `<agent>-findings-001.md` in this lab's `notes/`,
  one section per issue id, following the method in
  `notes/brief-001-method.md`.
- **Findings table:** `<agent>-findings-001.csv` in this lab's `traces/`,
  one row per finding, same columns as the method specifies.
- **Nothing else.** No changes to the brief files, no changes to each
  other's files, no changes outside this lab.

## Ground rules (the operation's discipline)

- **Draw from indexes by reference, never copy them.** A reference names
  the file and the exact place (file + line or section). A copy drifts;
  this operation exists to prevent drift.
- **Read the source, not the summary.** The brief's account of an issue is
  a pointer, not evidence. Every finding cites the file and line it was
  checked against.
- **Separate measured, inferred and proposed.** A measured claim comes
  from running code or reading a file. An inferred claim follows from
  measured claims — say so. A proposal is a recommendation — label it.
- **A difference is a finding.** Where the spec's story and the code's
  behaviour disagree, record the disagreement; do not smooth it over.
- **Only the owner decides.** Do not mark anything adopted, accepted,
  rejected or decided unless the owner decided it. The standing decisions
  are in `notes/brief-001-decisions.md`; everything else is open.
- **Record failed attempts.** A check that did not work, and what it
  showed, belongs in the findings note.
- **No secrets, personal data or machine paths in the lab.**
- **No shared files.** Each agent works in its own branch and working
  copy (see "Parallel-work rules" below). The merge happens only in the
  comparison phase.

## Parallel-work rules (learned from the Assemble lab)

Two agents worked the Assemble lab in parallel on one branch and the
result was a rebase with conflicts in README.md, evidence/runs.jsonl and
lab.json. This operation is designed so that cannot happen again:

- Each agent works on **its own branch** off the same base (`0a26d6c`):
  Muse on `lab/launch-vectors-muse`, Claude on
  `lab/launch-vectors-claude`, Codex on `lab/launch-vectors-codex`. No
  agent fetches, merges or rebases another's branch.
- Each agent writes **only its own findings files**
  (`<agent>-findings-001.md`, `<agent>-findings-001.csv`). The brief
  files (`brief-001-*.md`, `brief-issues.csv`) are read-only for all three
  agents. If the brief is wrong, say so in your findings — do not edit it.
- The lab's `evidence/` is never hand-edited by either agent. Any test
  run goes through `record.py lab test <id> --by <agent> -- <command>`.
- If the two agents need to share a fact mid-operation, they do it through
  the owner, not through each other's files.

## The comparison phase (after all three findings land)

1. Muse prepares a **merge table**: one row per finding, columns for each
   agent's verdict — agree / disagree / unique-to-one — with the evidence
   each side cited.
2. Disagreements are stated as disagreements, with all sides' evidence
   quoted. They are not resolved by averaging.
3. Findings unique to one agent are kept, flagged as single-sourced, and
   the other agents are asked (by the owner) whether it stands on
   re-checking.
4. The owner decides what becomes a decision, a spec proposal, or further
   work. The merged findings file is written only after that.
5. The comparison does not re-open issues both agents agreed are not
   issues.

## What the owner needs to do

Hand this brief to Claude and Codex (Muse cannot reach them directly —
the handoff is the owner's step, as with the Assemble lab). The brief is
self-contained: the mission, the issues, the references, the method and
the standing decisions are all in this lab's `notes/brief-001-*.md`. When
all three findings files exist, say so and the comparison phase starts.
