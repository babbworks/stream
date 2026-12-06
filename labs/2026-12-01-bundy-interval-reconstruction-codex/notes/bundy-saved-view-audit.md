# Audit of the Bundy saved-view example (BQ-12/57)

**Status:** review of `saved-view-example.json`, not a replacement descriptor
or a schema decision. The JSON remains unchanged.

## What is reproducible now

The example pins the hand-case input digest, source position 15, a fixed
evaluation instant, a half-open window, and no actor filter. Replaying prefix
15 with the Reader bundled at commit `2e8acaecd5c1be37bdad68f303e6ff434b730042`
reproduces the expected historical experiment output:

| Field | Replayed value at the pinned historical base |
|---|---|
| Full log SHA-256 | `bd3418f9d492a9d39ff84ba303a05f36d2c8745f65cd2c75510a23878c96b46a` |
| Prefix position | 15 |
| Prefix SHA-256 | `bd3418f9d492a9d39ff84ba303a05f36d2c8745f65cd2c75510a23878c96b46a` |
| Dispositions | 3 closed, 1 open, 0 excluded, 0 refused |
| Measures | run 130 s, actor 130 s, wall 90 s, peak 3 |
| Open span | begin position 12, age 40 s |

The prefix digest matches the file digest here because prefix position 15 is
the final position in the supplied answer-key file. The digest is
reproducible for that exact input and prefix; the current descriptor's
placeholder could be replaced after owner review, but this audit does not
edit it.

## What is historical-only or unresolved

1. **Time compatibility:** replaying the same prefix with current round-14
   Reader r3 preserves the structural counts (3 closed / 1 open), but returns
   0 run, actor and wall seconds, peak 0, and open age 120 s. `Item.time` is
   the authority anchor for every item, not the candidate occurrence-time
   coordinate used by the historical result. The expected durations/age are
   historical experiment outputs, not current round-14 results.
2. **Reader/spec pin:** the descriptor names Reader commit
   `2e8acaecd5c1be37bdad68f303e6ff434b730042` and a spec path, but does not
   pin the exact spec content digest. It needs the method, Reader and spec
   interpretation tied to one reproducible basis.
3. **Method version wording:** `candidate_version: "0.1"` sits beside
   `version: "unversioned"`. The prose also calls it a proposal. Consumers
   cannot tell whether `0.1` is a method version, a draft label or a
   candidate revision.
4. **Visibility:** no caller or permitted-source scope is represented. This
   is harmless for the local complete fixture but insufficient to claim a
   user-facing result covers all evidence the user may inspect.
5. **Execution evidence:** expected values are useful as an answer key, but
   the descriptor has no run ID tying them to a command, tool version and
   exact output. Re-running the method is the needed check.

The input identity, prefix, query window/evaluation and actor filter are
largely clear. The unresolved parts concern semantic support and provenance,
not the existence of the larger fixtures.

## Minimum review basis before calling it reproducible

This is a checklist, not a proposed field layout:

- immutable full input identity and exact source cut/prefix identity;
- exact STREAM spec and Reader interpretation used for the expected result;
- named Bundy method state (draft/unversioned or owner-approved version),
  with selectors and result-changing controls;
- frozen window, evaluation instant and time coordinate/unit;
- effective visibility scope or an explicit statement that this is a
  complete local-fixture query;
- per-output support state, especially whether occurrence-time measures are
  supported, partial or unavailable;
- expected values plus a reference run/output when used as executable
  evidence.

The current example satisfies some of these and intentionally leaves others
open. It remains a useful historical hand-answer, but is not evidence of
round-14 time compatibility or a finalized user view.
