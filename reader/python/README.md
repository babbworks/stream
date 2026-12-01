# v0.1b reference reader (lab build)

A complete v0.1b kernel, a terminal, and a local web reader with a composer and a paced opening window. Python 3, standard library only. Written against `spec/spec-v0.1b.md` (copied from lab `2026-11-30-v0-1b-direction-claude`; hashes in `spec/SOURCES.sha256`).

## Run it

```sh
python3 -I terminal.py init shop.log --root actor:owner --log-name log:shop
python3 -I terminal.py serve shop.log            # then open http://127.0.0.1:8765/
python3 -I terminal.py add shop.log '{"R":"to","D":0,"M":0,"phase":"instant","rec":"actor:owner","s":"outside:EUR","o":"book:till","k":"EUR","m":"500.00"}'
python3 -I terminal.py show shop.log             # every entry in every view, with what it did
python3 -I terminal.py state shop.log            # books, grants, open items, members, values
python3 -I terminal.py seal shop.log             # seal the segment
python3 -I terminal.py --help                    # all commands
```

You never choose F, S or O: the kernel works them out from the source, the subject's kind and its owner, and writes them into the header.

## Checks

- `python3 -I run_vectors.py`: the 24 shared conformance vectors. **24 of 24 pass.**
- `python3 -I -m unittest discover -s tests`: **33 tests**: header codec (short and extended), canonical JSON, names, start-up laws, views, every vector, and the full kernel (seals and tampering, refused positions on replay, time anchors and validity windows, packs: policy tightening, aliases, workbook-invalid forms, refusal to loosen; issuer books; every evidence kind; use counts; grant chains and cascading revocation; batches; absences; derived bits), plus paced = unpaced.

## What's here

| File | What it does |
|---|---|
| `stream01b/kernel.py` | the kernel: framing lines, seals and chain, time anchors, GENESIS, packs, births, derivation, continuation and evidence links, retire, guards, effects, batches, trace |
| `stream01b/header.py` | the 30-bit header and the extended header (absence codes, index, XOR check) in the T1 alphabet |
| `stream01b/logfile.py` | a log on disk with its policy pack and adopted packs; append, preview (dry run), batch, anchor, seal, bind; fills in F, S, O |
| `stream01b/model.py`, `labels.json` | everything a reader shows; the first label pack (8 roots, inflections, the fresh table's idioms) |
| `stream01b/views.py` | compact and complete text, glyph Set A, Braille Set B, plain reading |
| `stream01b/server.py`, `web/index.html` | the local reader: binds to 127.0.0.1; every API request must carry the page's per-session token and come from the same host and origin, so other web pages and DNS rebinding can't reach the log |
| `stream01b/pacing.py` | the paced opening: the kernel waits at every trace event until the window asks for the next |
| `stream01b/cli.py`, `terminal.py` | the terminal |

## The web reader

- **Log:** every position, filterable by relation, result, phase, mood, reported, undo, or text. Selecting an entry shows its seven bits, slots, actor and recorder, links both ways, what it did, every header view, and the stored line.
- **State:** books (balance, reserved, available, observed, drift), memberships, open items, values, grants (with chains and liveness), readings, names.
- **People:** the notifications each principal gets, by kind.
- **128 positions:** the whole matrix as Braille cells and glyphs, shaded by how many phases have been logged; each position can be read or composed.
- **Compose:** any of the 512 forms. Choose the act; fill the slots (with absences if needed); add links, evidence and extras; the kernel previews every keystroke (position, derived bits, births, accepted or the exact refusal). Batches are all-or-nothing. "Next unlogged form" steps through every permutation not yet in the log.
- **Integrity:** kernel and chain, policies and packs (adopt a pack), seals, the full trace.
- **Opening ⌐:** watch the kernel open the log, one step at a time, with the animation leading the pace.

## Decisions made while building (for the spec)

1. **Header check bits** (open, spec §10 item 11): built with the 14-bit delta and no short-header check.
2. **Reported entries aren't balance-checked:** guards read the authoritative state, so a report can show a book going below zero in the observed state.
3. **Issuer books** are declared by an `is` entry on the book: property `issuer`, value `"true"`, by the owner or a root. Resource units can never have an issuer.
4. **Packs** are JSON objects: `pack` (name), `policy` (tighten-only), `aliases` (canonical name to canonical name), `classes` (kind to record/resource), `invalid` (a list of [position, phase]). They are stored beside the log by hash.
5. **Grant chains:** a grant made by a non-root, non-owner records the grant it was made under; revoking that parent ends the child (the chain is traced under the step limit). Validity windows use the log's time; use counts are spent by acts marked `under`, or by pulls.
6. **Batches** are read in order on a working copy and committed all or nothing. That matches "typed against the state before the batch" for every case except ownership changes inside a batch, which v0.1b has no operation for yet.
7. **Several entries appended together** get a shared batch id automatically.
8. **Authority on the target, not the holder** (security fix): granting always needs authority over what is granted over, even when the holder is the actor (O = 0); putting anything into someone else's boundary needs that boundary's authority; only the granter, the owner or a root may revoke. The rule that O flips when the other party records applies to settlements only.
9. **Time:** time anchors can't go backwards (log error 203), and a grant with a validity window is not live until the log knows the time.
10. A name is a principal because of its slot; `outside` is a reserved kind (both already folded into the spec in round 11).

## Not built

A faster second implementation; indexes and checkpoints at seals; `ownership.for-without-grant = offer` (treated as refuse); delegation depth as a field (chains are traced instead); a static, shareable export of the reader.
