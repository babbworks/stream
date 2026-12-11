# Lean v0.1c verification preparation

## Question

What existing Lean work applies to v0.1c and what is needed to verify its kernel?

## What was done

Reviewed the v0.1c spec, the existing Lean seed project and its handover. Prepared `notes/lean-verification-brief.md`, a proposed scope and handoff rooted in the unfolding and the 128, 512 and 768 counts. Ran the existing Python move-law check and attempted a Lean build through the lab evidence runner.

## What was learned

The existing Lean files state the seed and finite move properties but were previously unbuilt and do not formalize the full kernel. The Python law check passed. The Lean attempt failed with exit 127 because `lake` is unavailable; no Lean proof has been verified in this lab. The failed build was invoked at the lab root, but executable lookup failed before directory or project selection mattered. Once installed, run `lake build` from `kernel/v0.1c2/lean`. See the brief for scope, trust boundaries, and the distinction between proof, specification correspondence and implementation conformance.

## Installation and first build, 2026-12-09

Lean 4.15.0 and Lake were installed. The first project build failed because the Lake target `Stream` conflicts with an existing Lean declaration. In the lab working copy the target was renamed `StreamSeed` while keeping `Stream` as its root module. The recorded second build succeeded and built S0–S9 and Names. The fix is saved in this lab, not adopted into the standing spec. The compiled finite checks include `native_decide`; this is not a proof of the full kernel or of correspondence to the spec.

## Continuation audit and shared-record candidates

`Stream/ContinuationAudit.lean` independently encodes the v0.1b §5.5 / v0.1c §13.5 position-level condition and checks it against the eight generated maps on all 16,384 ordered position pairs. The build succeeds using `native_decide` (compiled evaluation). Stateful guards are outside this theorem. `notes/shared-record-candidates.md` sets out candidate arrangements and explicit follow-on traces and proof obligations; none is yet established by the theorem. An initial shell invocation used a duplicated path and did not write the intended source; the corrected exploratory build succeeded, and the saved version was tested through the lab runner.

## First shared-record probes

Added `experiments/shared-record-probes/probe.py` and recorded run `20261210T033119523455Z`. Native-kernel assertions pass for a scoped single-book transfer, P-actor book ownership with and without an employee record-for grant, and two separately owned status records in both batch modes and with both owners acting. See `notes/shared-record-candidates.md` for exact observations and limits. An initial run failed because the script was written in the parent worktree rather than the lab worktree; it was moved into the lab and subsequent runs were recorded successfully. A later invocation from the lab worktree did not locate its metadata; running the record tool from the parent worktree fixed the invocation. These are executable examples, not Lean proofs of all cases.

## Results and criteria index, 2026-12-10

The primary checkout's living `design/registers/stream-test-results.ods` and `.xlsx` contain TR07/TR08, Claims index, Criteria tree, and Criteria links. The criteria navigation is not an exhaustive or approved master ontology: links support branching and convergence, with rule standing and proposed goals distinguished. See the index section in `notes/shared-record-candidates.md`. The workbook was already modified in the primary checkout; its existing rows were retained. Its repository-relative references to this lab resolve in this worktree until integration into the primary checkout.
