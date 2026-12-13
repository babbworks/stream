# Wire sequence F1 F2

## Question

What do complete sequences, initiation-centred encodings and replay costs require?

## What was done

Partial, open investigation at base 7f0a3e0. `files/experiments/wire-sequence/` contains a reproducible hypothetical action-cost ledger, tests, generated results, the constraints on the model, and a proposed replay benchmark. Run it through `record.py lab open` and the commands in that experiment's README. It is not a STREAM encoder or execution of the sector corpus.

## What was learned

A unique shared-fold target can save one illustrative byte per continuation relative to a short explicit target, but focus setup and fallback consume that saving. The prior depth-1–4 envelope model costs 12/15/18/21 bytes with short recorder and time fields, excluding setup and security. Neither calculation establishes legality or complete sequence cost. Stored F costs no additional byte in the two-byte aligned header. In-rule C and contact can require consent and grants; those must be priced in actual sequences. Global replay, authority, contact, seal, Reader and fallback costs require independent measurements.

## Handoff to Claude and driver

The F1 sector corpus has not been encoded and no A/B verdicts, byte savings or illegal-shape counts have been measured. F2 horizon, pace, reason and suspension ablations have not been run. The proposed benchmark has not been implemented or timed. The eight schematic traces omit payloads and cannot serve as comparable outcomes. Complete these against pinned semantics and independent implementations before applying the F1/F2 settling criteria; unsupported is not agreement. The experiment README gives a candidate measurement contract and known gaps. Nothing here changes a decision or claims adoption.
