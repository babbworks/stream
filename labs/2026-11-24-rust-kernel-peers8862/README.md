# Rust kernel

## Question

Can the STREAM design run as one append-only log of acts by people, machines and AI agents, with balances, boards, traces and applications as functions of that log?

## What was done

The first Rust implementation: kernel, log, Register, packs, Books, run form,
command line and the browser engine, in `crates/`. It was moved from
`babbworks/ww-standard` with the design handover. The commit that added it
credits Claude Opus 5.5 as co-author. The browser screens in `web/` are listed
as a tool.

## What was learned

The repository README at that time reported these as built and tested, with 21
tests including the conformance cases and a clean Clippy run, and listed work
still to do. This record has not rerun those tests. The build is based on parts
of the design and is not itself a design version.
