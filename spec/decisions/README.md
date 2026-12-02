# The Decisions log

The connective layer between the four things that make up the spec's record:

- **the current spec text** — what a reader must do;
- **past versions** (`spec/versions/`) — frozen, readable;
- **research** (`labs/`) — what was tried, with evidence, frozen;
- **decisions** (this folder) — what was chosen, from which options, by whom, when, and what was set aside.

The spec's §10 table records conclusions. The promotion queue (`spec/versions/proposals.csv`) is a pipeline: a row moves proposed → queued → adopted, and once adopted the options that were weighed are not in the row. A lab's `exchanges.md` records one lab's questions and outcomes, but it lives inside that frozen lab and is not queryable across the project. This log is where a choice and its alternatives live together, so a later lab can reopen the decision from the actual options instead of reconstructing them.

## Two dimensions

A decision — and each of its options — carries two independent facts, and the log holds them apart. Collapsing them is what made "§5.6.1 is unadopted" ambiguous: the version is a draft (one axis) while the §10.1 items inside it are undecided (another).

**Dimension 1 — verdict.** What happened to it.

A decision is `open`, `decided`, or `superseded` (replaced by a later decision, which it names).

An option is one of:

| status | meaning |
|---|---|
| `proposed` | on the table, not yet decided |
| `selected` | the decision picked it |
| `set-aside` | evaluated, not picked, kept for revisiting — **not** rejected |
| `rejected` | evaluated, ruled out, with the reason in `note` |
| `superseded` | replaced by a newer option |
| `withdrawn` | the proposer withdrew it |

`set-aside` and `rejected` are different on purpose. Set aside means "not now, may revisit"; rejected means "ruled out". A future lab that finds a reason to reopen a decision starts from the set-aside options.

**Dimension 2 — grounding.** What the option rests on.

| grounding | meaning |
|---|---|
| `possible` | conceivable; named as a possibility, no argument yet |
| `potential` | there is an argument for it; worth considering |
| `supported` | evidence exists — a lab run, a vector, a probe |
| `established` | tested and passing, or owner-accepted on evidence |

Verdict and grounding are independent: an option can be selected but only potential (a provisional choice), or set aside but established (a good option, wrong time). Both facts are recorded, so neither is lost when the other changes.

## The files

`decisions.csv` — one row per decision. Columns:

`id, date, question, target, status, decided_by, decided_in, supersedes, superseded_by, proposal, note`

- `id` is `d-001`, `d-002`, … in the order decisions were first recorded.
- `target` is where the decision lands: `spec:<version>[#section]`, `reader:<variant>`, or `lab:<lab-id>`.
- `decided_by` is the author id; only the owner (`peers8862`) can decide. `decided_in` is `<version>@<revision>` (or `r<n>` for a reader), or the literal `pre-v0.1b` for a decision made before the version register.
- `proposal` is the promotion-queue row this decision tracks, when there is one.

`options.csv` — one row per option. Columns:

`decision, option, date, status, grounding, summary, evidence, note`

- `option` is a letter (`a`, `b`, `c`, …) within its decision.
- `evidence` names the lab run, vector, probe or spec section behind the option, `;`-separated. Empty means no evidence is on record.
- `note` carries the reason an option was set aside or rejected, or the trade-off in one line. Set-aside and rejected options must have one.

## Rules

- **Append-only.** Every change is a new row; the latest row for an id is its state. Never rewrite or delete a row. A decision is revisited by appending a row with a new status, and a superseding decision names the one it replaces in `supersedes`.
- **Only the owner decides.** A `decided` row must name `peers8862` as `decided_by`. A `decided` decision has exactly one `selected` option.
- **Record options only where the record names them.** An option goes in the log when a lab, the spec, or the owner identified it. A decision with a single option means the alternatives are not on record — not that there were none. Do not invent strawman alternatives to fill the table.
- **The spec cites the log.** The spec's §10 and §10.1 tables cite decision ids in their notes, so a reader can follow a choice to its options. The promotion queue's `proposal` column links the other way. This log is also the decision half of the planned register in `design/README.md` (`attribution.csv`: who asserted, proposed and approved, per element) — that table is still to be built; this log does not replace it.

## Checking

    python3 design/tools/decision_register.py check [repository-root]

Exit 0 when the log is sound. The checker enforces the columns, the status and grounding vocabularies, the decided/superseded/open rules, the back-links between superseding decisions, the proposal and lab references, and that set-aside and rejected options carry a reason.

## What is seeded here

The v0.1b decisions as of 2026-12-02: the ten §10 choices (accepted by the owner 2026-12-01), the §10.1 authority rules (items 12–16) and the F1/F2 rules with their vectors (accepted by the owner 2026-12-02 — written into the spec as the baseline in round 12, implemented in the reference reader, passing), and the direction lab's §14–15 decisions. Open: item 11 (check bits), F3 (the authority clock), F4 (the other-side double-post), and the trait set (Q3). v0.1b itself remains a draft: accepting these rules adopts them into the draft at revision 13, not the version.
