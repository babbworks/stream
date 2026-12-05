# Spec revision snapshots: plan

Status: **proposed**, waiting for the owner to approve
[the design](../specs/2026-12-01-lab-revisions-design.md). No task starts before that. Labs, their freeze checks and the reader register are not touched.

## Tasks, in order

- [ ] 1. Owner decides the open points in design section 6.
- [ ] 2. Tests first, in `design/tests/`: a version with a `revisions` list is accepted; a bad hash, a commit not on `main`, a gap in numbers, an unknown proposal, and an adopted proposal missing from its revision are each refused.
- [ ] 3. `spec_register.py`: the `revisions` field, `snapshot`, and the checks in design section 5.
- [ ] 4. Snapshot the current `v0.1b` text as `v0.1b@1` and list the proposals it contains (p-001 to p-005 for the round-12 text).
- [ ] 5. `scripts/babb-home`: the Spec page revision picker, whole text, diff and proposals, with the usual review gate.
- [ ] 6. Amend `spec/versions/README.md` and `design/README.md` as listed in design section 7.

## Not in this plan

The time-header change (proposals p-011 to p-013 and lab `2026-12-01-reader-time-header-claude`), the kernel hardening items F3 and F4, and GitHub issue integration.
