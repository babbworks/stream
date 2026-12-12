# Stream research checkpoint — 2026-12-10

This is a handoff at a natural pause, not a statement that the research goal or the next Stream version is complete. The owner affirmed the layered research workflow and asked for a deep, patient comparison of sole proprietorship and partnership, with results and unfinished intentions retained.

## Working baseline and branches

- The original common base was main commit `eb09c645c84736b9d76dbc216797555382d1f8ae` and the v0.1c working draft. No v0.1d has been created or adopted.
- Local `research/stream-logic-verification` contains the Lean audit, lab and preserved opening status (`fd4e72f`, `68fbe06`). Its result is the finite position-level correspondence, checked with `native_decide`; it is not a proof of stateful authority or the implementation.
- `research/stream-organization-unfolding` incorporates the earlier logic-lane commit `fd4e72f` as a dependency and carries the research method, scenario workbooks, organizational lab, scoped concordance and coordination labs. Its status row for the Lean lab is present even though the later status-only logic commit is a separate descendant.
- The primary main checkout already contained substantial unrelated staged, modified and untracked work before this task. The Lean and coordination labs, method pointer and updated workbooks also exist there as uncommitted working copies. They have not been merged into main. Do not reset, stash indiscriminately, or overwrite these materials when integrating the branch.
- This checkpoint was written before publishing the local branches. Verify remote branch tips separately; a local commit does not establish that a push succeeded.

## What is recorded and checked

- `design/RESEARCH-METHOD.md` records the agreed working method: revisit generative questions, stay within a layer long enough to test alternatives, make assumptions and transitions explicit, join evidence by stable IDs, and distinguish proof, implementation, interpretation and owner decisions.
- The organization workbook contains six scenario IDs (`SC-S01`, `SC-S02`, `SC-P01`–`SC-P03`, `SC-X01`). The test-results workbook carries twelve scenario-to-claim links, alongside its existing claims and criteria. Their ODS masters and XLSX counterparts were checked for the indexed rows. These links are maintained explicitly; they do not prove semantic entailment.
- `notes/first-distinction-study.md` and `notes/first-transition-cards.md` preserve the initial L0 inquiry. H-ORG-01, the potential generative sufficiency of sole-proprietor and partnership relationships, remains an owner-stated hypothesis with no claimed universality proof.
- The scoped-concordance lab preserves local research labels through workbook-and-sheet-qualified IDs without adding new globally shared short IDs. Synthetic tests cover unique global IDs, scoped IDs, missing sources and multi-step trace grouping. The actual lane check found 2,397 elements, zero errors and zero warnings. The generated concordance and its ODS counterpart are included.
- The lane's Python design suite passed 132 tests when the bundled interpreter was invoked through a temporary path. A prior run from its home-directory path had two evidence-redaction test failures; this difference is explained in the scoped-concordance lab. Historical lab-run warnings remain because prior runs tested earlier states.
- `lake build` passed on the logic lane. The repository's Rust `cargo test` could not run: rustup is installed but no Rust toolchain is configured. Do not silently mark this check as passed or install a large toolchain without checking available disk and intended environment.

## Intended next work

1. Verify the pushed branches and reconcile their commits with the dirty primary checkout through a controlled integration. Preserve each existing staged and untracked item. Refresh the local lane dependency so the final Lean opening-status commit is represented by ancestry as well as content, if needed during integration.
2. Keep the two research lanes close to the reviewed baseline. Use task-specific worktrees and labs; serialize changes to shared ODS masters through an integrator and regenerate XLSX counterparts. Preserve the organization and test workbook sources, status, aliases and citations.
3. Continue the L0 contrast between B acting personally and a distinct undertaking P, then compare adding C as assistant versus partner. Define one observable consequence at a time; keep concern, ownership, decision, representation, authority and continuity separate until the evidence supports a relationship.
4. Specify the selected transition and its expected/refused cases before encoding it. Use the existing P-owned-book and independent-root results only within their stated scopes. Formalize a suitable lower-layer property in Lean only after naming its assumptions and mapping.
5. Define target classes and semantics-preserving mappings before testing H-ORG-01 as a sufficiency conjecture; actively seek counterexamples. Parent-created undertakings and cross-log behavior remain later challenges, not already solved extensions.
6. Route any proposed rule changes through the existing promotion queue and review process. Prepare a future v0.1d only as a coherent owner-reviewed version package with compatibility, vectors, implementations, Lean assumptions and known gaps recorded.

## Interpretation boundaries

The successful P-actor probe does not prove a full sole proprietorship, a partnership, quorum or external legal/bank authority. The status-record batch probe does not prove linked financial mirroring, later correction or cross-log atomicity. A branch, label, test pass or organizational scenario does not adopt a spec rule. A generated concordance is an index of marked and scoped sources, not a complete semantic graph; the scenario crosswalk is still a separately checked, manually maintained relationship table.
