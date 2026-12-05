# Spec revision snapshots: design

Status: **proposed**. Drafted 2026-12-01 from the owner's (`peers8862`) statements
in conversation, and trimmed on 2026-12-02 after the proposals queue and the
reader register landed on `main`. The owner has not yet approved this text.
Nothing here is built.
File name kept from the first draft, which also proposed lab revisions; see
section 2 for why those were dropped.
Plan: [`design/plans/2026-12-01-lab-revisions.md`](../plans/2026-12-01-lab-revisions.md).
Builds on [`spec/versions/README.md`](../../spec/versions/README.md) and
[`reader/README.md`](../../reader/README.md).

Marks: **(decided)** the owner said so; **(proposed)** the drafter's call;
**(open)** needs the owner's answer.

## 1. What this is for

A version's text evolves in place. Its steps are noted on the `Version` line
("revised round 12") and kept in git. Nothing lets a reader see the whole spec
as it stood at one step, or tie a step to the proposals it contains. This design
adds that, for spec versions only.

## 2. Decided on 2026-12-01

- **(decided)** A sealed lab does not change. No lab gains a `revisions/` folder
  and the freeze checks are not touched.
- **(decided)** Snapshots come from git and do not pin links.
- **(decided)** Where the older versioning text does not provide for revisions
  that support experiments, the newer design governs.

## 3. What the repository already has, so is not built here

| Need | Already on `main` |
|---|---|
| Gather the labs that continue a sealed lab | A lab's `base.from`; each reader revision and each version lists its `labs` |
| Lineage from a finding to the spec | `spec/versions/proposals.csv` (`lab promote`, `proposal state`), with `adopted_in` |
| Which reader passes which spec | `reader/index.json`: `targets` pin a spec sha256, `conformance` names a recorded run |
| Past reader revisions | git tags `reader-<variant>/<id>`, plus the register entry |

So the lab-aggregation register proposed in the first draft is dropped. A sealed
lab's sub-labs are already findable through those links, and a new numbered
table would repeat them.

## 4. Names (decided by what the tools enforce)

| Thing | Id | Form |
|---|---|---|
| Spec revision | `v0.1b@1` | `proposals.csv` `adopted_in` already requires `<version>@<n>` |
| Reader revision | `r2` within a variant, `reader-python/r2` as a tag | `reader/index.json` |
| Display label for a spec revision | `v0.1b-r1` | text only |

The two `-r<n>` readings are told apart by the prefix: `v0.1b-r1` is a spec
revision and `reader-python/r1` or `python-r1` is a reader revision.

## 5. Spec revisions and snapshots

### Register

Each version entry in `spec/versions/index.json` gains `revisions`, in order:

| Field | Meaning |
|---|---|
| `id` | `v0.1b@<n>` |
| `date`, `summary` | when, and what changed in plain words |
| `commit` | the git commit that holds this text on `main` |
| `sha256` | of the snapshot (equal to the blob at that commit) |
| `vectors_sha256` | of the conformance vectors it was checked with |
| `proposals` | the `proposals.csv` ids this text contains |

The first revision is the text on `main` when the register entry is made
(`v0.1b@1`), with round numbers kept as history on the `Version` line. Its
`proposals` list holds what that text already contains; their `adopted_in` stays
the owner's to set.

### Snapshots without pinned links

`spec_register.py snapshot <version> --commit <sha>` reads
`git show <commit>:<source>` and writes `spec/versions/snapshots/<n>.md` on the
default branch under the version's folder. Links point at that path. The commit
and hash are recorded for checking, not for linking, which keeps the rule that
links do not pin old commits. `spec_register.py check` also confirms that the
snapshot hash equals the recorded one and the blob at the commit, that the
commit is on `main`, that numbers ascend, that every listed proposal exists, and
that every proposal whose `adopted_in` names a revision is listed in it.

### Going forward

A commit that changes a version's text names the proposals it incorporates.
Earlier commits can only be reconstructed, as `fix-batches.md` in the
authority-fix lab does for RA-1 to RA-4 (its fixes map to p-001 to p-005).

### Website

`scripts/babb-home sync stream` builds the pages from the register and the
snapshots: a revision picker, the whole text at that revision, a diff from the
previous revision, and the proposals behind each change.

## 6. Open points

1. **(open)** Whether a change that alters the kernel descriptor, and so the
   kernel's hash, is a revision or a new subversion. The time-header proposals
   (p-011 to p-013) are the first case: the descriptor's header and delta lines
   change. The owner has said revisions govern where the older text differs; this
   is recorded here so the owner can confirm it for a kernel-identity change.
2. **(open)** Whether snapshots are also written for earlier rounds that can be
   recovered from git.
3. **(open)** A release pins a spec revision.

## 7. Documentation to change when built

`spec/versions/README.md` (the Revision row and the subversion rule),
`spec_register.py` and its tests, the Spec page generator in `babb-home`, and
`design/README.md`'s Versions section.
