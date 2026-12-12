# Remote branch evidence review

## Snapshot

After fetching `origin`, local `main` and `origin/main` both resolve to
`b9dce8da7625809a7daff2e1b6f496133f125ae6`, with zero commits ahead or
behind. The fetched `origin/HEAD` points to
`origin/claude/stream-logging-handover-5juejo` (`f1c829b`); that head and
`origin/claude/logging-standard-inquiry-ogvzkw` (`47091f2`) are ancestors of
`origin/main`. Their design/analysis material is therefore already in main.

## Unmerged research refs inspected

- `origin/docs/bundy-round14-reader-time` (`290b697`): interval, Reader–Lens,
  and time-query research. Its latest owner-review worksheet is decision-
  neutral. It reports a round-14 occurrence-time interface gap and leaves
  method choices open. This is useful downstream BKL-04/Reader evidence, not
  an owner-selected replacement for the initialization or IN contract.
- `origin/lab/evidence-contracts` (`614ac7d`): a preserved v0.1c hardening
  lab overlay with reader vectors/tests. Its README states F3 (authority
  clock behavior) and F4 (other-side posting versus acknowledgement) still
  need owner decisions. The lab snapshot is not the canonical root reader or
  proof of current-spec adoption.
- `origin/docs/compact-header-labs` has no commits ahead of `origin/main`.

## Decision and limit

Use main as the current canonical design base; cite unmerged branch material
as separately scoped research where relevant. Do not merge or copy branch
content as part of this initialization audit. The branch review is limited to
the listed refs and files; it is not a full GitHub PR or issue audit.
