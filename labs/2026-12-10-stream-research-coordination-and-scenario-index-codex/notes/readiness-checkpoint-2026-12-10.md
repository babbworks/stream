# Research setup readiness checkpoint — 2026-12-10

This records the closeout pass for setup steps 1–6. It is a work handoff, not a conclusion about STREAM's design, an approval of any lab, or a claim that the goal is complete.

## Branch and checkout reconciliation

- Reviewed base: `main` / `origin/main` at `eb09c645c84736b9d76dbc216797555382d1f8ae`.
- Logic lane: `research/stream-logic-verification` at `68fbe060d0f152e4bb2687176c9b7bfe8492b0de`, tracking `origin/research/stream-logic-verification`.
- Organization lane: `research/stream-organization-unfolding` at `dcb0028a15c65d083ad3b8168a4f21d170c029ec`, tracking `origin/research/stream-organization-unfolding`.
- Both lanes are based on the same reviewed `main`. The organization lane includes the Lean audit commit `fd4e72f` and contains the Lean opening-status row added by `68fbe06`; it does not contain that status-only commit in its ancestry. The row is represented by content, so no synthetic merge was made solely to change ancestry.
- The primary checkout has unrelated and research-related staged, modified and untracked files. These were not reset, stashed, staged, or overwritten. Research sources were reconciled by reviewing the dedicated worktrees; the pushed lane remains the curated copy until a later review integrates it with main.
- Worktree roles: primary checkout (`main`); Lean lane (`research/stream-logic-verification`); organization lane (`research/stream-organization-unfolding`). All task worktrees follow the repository's `~/work/` convention.

## Working model and scenario map

- The research method now explicitly describes the two lanes, the role of the organization lane as the current integration lane, layer-transition gates, and the distinction between lane-local evidence and material on `main`.
- H-ORG-01 remains an open owner-stated hypothesis. Sole-proprietor and partnership origins are the deep starting families; parent-created undertakings, federations, machines and agent-assisted work are later challenge cases.
- Six stable scenarios are indexed: `SC-S01`, `SC-S02`, `SC-P01`, `SC-P02`, `SC-P03`, `SC-X01`. Twelve manual links connect these scenarios to test claims. They are cross-references, not semantic proofs.
- The organization and test-results ODS workbooks remain the editing masters; XLSX files are counterparts. Workbook modifications must be serialized by one integrator and rebuilt from the ODS sources. The spec-register Backlog remains the action backlog.
- Qualified row identities and criteria-tree IDs depend on scoped-concordance support in the organization lane. They must not be treated as globally unique short IDs or assumed to work on `main` before integration.

## Branch practice

Use the two durable research lanes as reviewed integration lanes. Use task worktrees under `~/work/` for individual labs. The organization lane currently carries connected scenario, workbook and concordance work; the logic lane carries the Lean-specific line. Cross-lane integrations must name the exact common base and commits. Keep main as the shared reviewed baseline. Do not remove branches or worktrees based only on age or cleanliness; first audit provenance and uncommitted state. Do not merge binary workbooks independently.

## Checks and publication status

- Lean `lake build` passed in the logic lane.
- The repository's documented design suite passed: 132 tests, using the bundled Python runtime at `/tmp/stream-python-20261210`.
- The scenario-link checker passed: six scenarios, twelve links, referenced claims resolved, the selected scenario/link cells match between ODS and XLSX, and both referenced Lean evidence files exist. This is a referential consistency check, not a semantic proof.
- `design/tools/concordance.py check` passed after adding Q15–Q22: 2,405 elements, zero errors and zero warnings. The generated concordance CSV/XLSX and ODS counterpart were refreshed.
- The lab integrity check passed with zero failures and three warnings; the warnings identify earlier lab runs that tested prior file states.
- A broader test discovery run found one existing data issue: `spec/versions/proposals.csv` rows 20–21 are marked adopted without evidence. This run also showed that system Python lacks `openpyxl`; the bundled runtime has it. The required documented suite passed under the bundled runtime. No unrelated proposal rows were changed.
- Rust `cargo test` remains unavailable because rustup has no default toolchain configured, as recorded in the prior checkpoint.
- The scenario checker initially returned a usage error because it requires the register directory argument; rerunning with `design/registers` passed. No source or workbook was changed by these checks.

At 2026-12-10 21:37 UTC, `git ls-remote` and `git push` in the restricted session failed with `Could not resolve host: github.com`. The push was retried with network access and succeeded. Subsequent `git ls-remote` checks confirmed `main` at `eb09c645c84736b9d76dbc216797555382d1f8ae`, the logic lane at `68fbe060d0f152e4bb2687176c9b7bfe8492b0de`, and the organization lane at `dcbeda2951f6af394b608dd9c955ebe469f44677`. The organization lane was clean and tracking its verified remote tip after publication.

No spec version, kernel rule, lab status, or owner decision was changed in this closeout. No pull request was created; no work was merged to `main`.

## First investigation after closeout

The owner asked to pause before treating inherited scenarios as the first line of inquiry. Start with the metaphysical and meta-conceptual questions below. `SC-S01` and `SC-S02`, plus the partner/assistant contrasts, are candidate branches to use only after a distinguishing consequence is clear. They are not a required sequence.

## Foundational-question review — owner direction, 2026-12-10

The existing `Questions` sheet is the dedicated home for this question type. It held `Q01`–`Q14`; `Q15`–`Q18` now record proposed origin prompts: initial conditions, what counts as beginning, an observable B/P distinction, and what an eventual trace must preserve. `Q19`–`Q22` record proposed meta-conceptual prompts: the nature of action, what individuates an endeavour, agency and attribution, and what makes an arrangement binding or consequential. These are candidate questions with no adopted order. The ODS master and XLSX counterpart have matching question values. The scenario IDs remain candidate evidence branches, not a mandated sequence.

Owner hypothesis H-ORG-02: careful philosophical inquiry into action and endeavour may identify irreducible elements of enterprise initiation, in a way methodologically analogous to the inquiry that identified irreducible beginnings in STREAM's unfolding logic. This is an open hypothesis, not a finding that irreducibles exist or that the two inquiries have the same structure. A future test must define “irreducible,” state what explanatory or representational work each candidate element does, and try to decompose or remove it without losing the relevant distinctions.

Four additional questions are proposed to precede or overlap the origin prompts: Q19, what an action is; Q20, what individuates an endeavour; Q21, how agency and attribution differ; Q22, what makes an arrangement binding or consequential. These prompts hold intention, event, commitment, causation, recognition, authority and record separate until a useful account is argued.

## Routine and lab hygiene review — 2026-12-10

No new tracker or per-question lab routine was added. The organization workbook's `Questions` sheet is the single prompt index. The existing scenario crosswalk checker tests scenario-to-claim/evidence links and matching workbook cells; concordance check tests qualified IDs and references; lab check tests lab integrity. These have distinct scopes. Scoped-concordance unit tests cover parser behavior, not scenario data. The older one-off organization probes test distinct constructions; use the prepared scenario explorer for new kernel-trace variants where it expresses the contrast, and do not rerun old probes without a new question. For this workbook-only update, focused crosswalk, concordance, and lab-integrity checks are sufficient; no new general suite or standalone checker was introduced.

## Still unfinished

1. Review lane contents against main before opening an integration PR; do not copy the dirty primary checkout wholesale.
2. Start the bounded L0 origin/first-transition comparison from `SC-S01` and `SC-S02`, then contrast C as assistant versus partner. Record the supplied conditions, first observable transition, expected/refused/undecided outcomes, and evidence layer before promotion.
