# v0.1b reference reader

## Question

Does a small Python reference reader, written against spec-v0.1b.md, pass the 24 v0.1b conformance vectors, and what does building it reveal about the spec?

## What was done

- 2026-12-01: a Python reference reader in `experiments/v01b-reader/` (codec, names, kernel pipeline, views, terminal, trace). All 24 v0.1b vectors pass; unit tests pass.

- 2026-12-01 (second build): the kernel completed against the spec (framing, seals and chain, time, packs, issuers, every evidence kind, grant chains, batches, absences, extended header); a local web reader (log, state, people, the 128 positions, a composer for every form, integrity) and a paced opening window in which the kernel waits for each animation. 28 unit tests and 24 of 24 vectors pass.

## What was learned

- Reported entries must not be balance-checked: the guards read the authoritative state only.
- The spec's header doesn't add up: a 14-bit delta fills all 30 bits, leaving no room for the two check bits. See `experiments/v01b-reader/README.md` for this and three smaller findings.
