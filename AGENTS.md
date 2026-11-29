# Notes for agents working on STREAM

## Where things are

- `design/` is the versioned, ongoing record of the whole standard: elements,
  relationships, status, attribution and earlier designs. Read
  [`design/README.md`](design/README.md) before changing anything about the
  standard's content or status.
- `spec/`, `docs/`, `crates/`, `packs/`, `web/` and `experiments/` hold the
  source material that `design/` points to.
- `babbworks/babb-home` renders copies of `design/` on the website. Edit here,
  never in those copies.

## Labs

Work that tries something out goes in a lab: `python3 design/tools/record.py lab
new …`, then follow the `AGENTS.md` it writes. See the Labs section of
`design/README.md`.

## Rules

- Only the owner changes a version or a state.
- Do not remove or hide earlier designs.
- A build or experiment is not a design version.
- Do not mark anything as approved by the owner unless the owner approved that
  item.
- Link to files on the default branch unless the owner asks for a fixed commit.
- Element ids are public link targets on the website. Do not rename them.

## Checks

```sh
python3 -m unittest design.tests.test_design design.tests.test_inventory \
  design.tests.test_elements design.tests.test_labs design.tests.test_working \
  design.tests.test_engage design.tests.test_evidence design.tests.test_status \
  design.tests.test_publish
python3 design/tools/record.py elements check
python3 design/tools/record.py lab check
cargo test
```
