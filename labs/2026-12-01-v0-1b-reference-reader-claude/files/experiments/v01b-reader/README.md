# v0.1b reference reader (lab build)

Python, standard library only, written against `spec/spec-v0.1b.md` (copied from lab `2026-11-30-v0-1b-direction-claude`; hashes in `spec/SOURCES.sha256`).

- `python3 -I run_vectors.py`: runs the 24 conformance vectors. **24 of 24 pass.**
- `python3 -I -m unittest discover -s tests`: unit tests (header round-trip, canonical JSON, names, start-up laws and trace, views, vectors).
- `python3 -I terminal.py init|add|show|trace LOG`: a small terminal; `show` prints each line as Set B cells, Set A glyphs, compact text and its reading; `trace` prints the kernel's event trace.

## Findings from building (for the spec)

1. **Header bit count.** With the 14-bit delta the header fields fill all 30 bits of the 5 T1 symbols, so spec §3.2's two check bits don't fit (§3.1 also says 28). This build has no short-header check (as in v0.1; the seal detects damage). Owner to choose: keep the 14-bit delta and drop the check, or 12-bit delta plus check.
2. `outside` should be listed as a reserved kind (a book kind owned by the roots).
3. A name is a principal because of the slot it fills (holder, recorder, source), not its prefix (`actor:` is a kind name). The spec should say so.
4. After reopening a log, refusal framing lines must count as positions (spec §2.3). **Fixed:** replay now advances to the refused position.

## Built since the first commit

- `retire`: closes a pending or in-progress item with the same position (releases a hold's reservation); a second retire is refused 602.

## Not built yet

Batches, the extended header, seal and segment verification, evidence kinds other than `records` (checked only loosely), delegation depth, issuer declarations, policy packs by BIND, the paced runner (the trace exists).
