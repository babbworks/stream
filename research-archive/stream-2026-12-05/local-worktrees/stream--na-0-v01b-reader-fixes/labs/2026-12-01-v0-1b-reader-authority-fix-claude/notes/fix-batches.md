# Fix batches RA-1 to RA-4: the exact alterations to the v0.1b reference reader

This file fixes, in the record, what changed between the published reader and the reader with its authority fixes, so each change can be found, studied or unrolled.

## Lineage anchors

| Item | Value |
|---|---|
| Spec the published reader was written against | `spec/spec-v0.1b.md` inside lab `2026-12-01-v0-1b-reference-reader-claude`, sha256 `236431cb48a4b4f2e677a2cd519f331ff977ef11171808855c7195cd4835f200` |
| Spec in the direction lab (later, includes the reader's findings, round 11) | `labs/2026-11-30-v0-1b-direction-claude/files/docs/labs/v01b-direction/spec-v0.1b.md`, sha256 `f3be9777b9f68a1e24463031d97b158169c5a86ef6f183b4609dc4d1fcaf9da5` |
| Conformance vectors (24, unchanged by every batch) | `core-v0.1b.jsonl`, sha256 `020a69916d02eeefcc461b8c5309eb3c7caaae6730dfafcd90620147d55717f2` |
| Base reader (the published lab, on `main` at `131880b`) | `kernel.py` `5dfa2e69…`, `test_kernel_full.py` `7b1d4fef…` (full hashes in `batches/SHA256SUMS`) |
| Note on `lab.json` | its `base.commit` `588886f` does not contain the reader's files, so the base is identified by the file hashes above, not by that commit |

No batch changed the spec. When the batches were made, the spec stated none of the fixes except RA-3.6 in part (register column `in_spec_at_fix`). The rules were then written into the spec text in one commit, `6160397` (PR #16; `spec/versions/v0.1b.md` sha256 `332fc38b89e1b0375ab3a724c7b1a8b6aa4b2560ea49a935d2044dd727c4f6cc`; §5.6.1, §2.1 and the Retire bullet; column `spec_home_on_main`). That commit says only "revised round 12". Nothing else in the record ties a spec revision to the batches it contains; this file and the register are that tie for RA-1 to RA-4.

## Batches

A batch is a contiguous run of commits, named `RA-<n>` (reader authority, round n, the rounds in this lab's README). Each has one patch of exactly two files, `kernel.py` and `tests/test_kernel_full.py`, with paths `a/experiments/v01b-reader/...`. Patches are cumulative: RA-n applies to the state after RA-(n-1).

| Batch | Name | Commits | Fixes | Reader after (tests / vectors) |
|---|---|---|---|---|
| RA-1 | target-authority | `eeede0e` | 1.1 to 1.6 | 33 / 24 |
| RA-2 | retire-subject | `8fef512` | 2.1 | 34 / 24 |
| RA-3 | cited-entry-and-delegation | `0497466`, `6dccb78` (test setup only) | 3.1 to 3.8 | 39 / 24 |
| RA-4 | grant-uses-ledger | `39728db` | 4.1, 4.2 | 40 / 24 |

Counts after RA-1 and RA-4 are from commit messages and a run of the combined tree (28 tests before, 40 after, 24 of 24 vectors both times). The counts after RA-2 and RA-3 are inferred from the new tests per batch (+1, +5) and match the RA-3 commit message (39).

`fix-register.csv` has one row per fix: the rule, refusal code, test, whether v0.1b states it, and any later fix that revises it. One revision exists: RA-3.3 corrects RA-1.3 (revoke was first checked against the revoke entry's own object, then against the revoked grant's).

## Verify and unroll

```sh
sh notes/batches/verify.sh <path to>/labs/2026-12-01-v0-1b-reference-reader-claude/files/experiments/v01b-reader
```

It applies RA-1 to RA-4 to a copy, checks the sha256 of both files after each batch against `batches/SHA256SUMS`, then unrolls RA-4 to RA-1 with `patch -R` and checks the base again. To study one batch, apply the patches up to it; to remove one batch and keep earlier ones, unroll from RA-4 down to it.

## Adding a batch

Name it `RA-<next>-<slug>`, add its patch (diff of the two files against the previous state), its two `state:` lines and its `patch:` line to `SHA256SUMS`, its rows to `fix-register.csv`, and a row above. Never edit an existing patch or row; a correction is a new fix that names the one it revises.
