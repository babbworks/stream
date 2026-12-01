# v0.1b reference reader

## Question

Does a small Python reference reader, written against spec-v0.1b.md, pass the 24 v0.1b conformance vectors, and what does building it reveal about the spec?

## What was done

- 2026-12-01: a Python reference reader in `experiments/v01b-reader/` (codec, names, kernel pipeline, views, terminal, trace). All 24 v0.1b vectors pass; unit tests pass.

## What was learned

- The spec's header doesn't add up: a 14-bit delta fills all 30 bits, leaving no room for the two check bits. See `experiments/v01b-reader/README.md` for this and three smaller findings.
