# Handoff for the wire-pricing lane (facts, parameters, divergences, file references)

Facts for the driver to route; not instructions. Registration is not adoption; nothing here is adopted. Not a wire format, and no layout is invented.

## Facts

- A gen-spec kernel prototype exists in `files/experiments/gen-spec-kernel/` (1,241 lines: `gen_kernel.py`, `gen_legal.py`, `gen_digest.py`, `gen_model.py`). It imports nothing from the v0.1c kernel. It consumes DECODED entries (the shape the wire bridge produces), so it does not touch the wire.
- `gen-vectors-ported.jsonl` (the 52 vectors, 213 entries) and `gen-vectors-new.jsonl` (18 vectors, 111 steps) are self-contained: decoded entries, frozen verdicts and four digests. `run_vectors.py` replays them with no v0.1c in the loop. A second implementation can be checked against them without v0.1c.
- The conformance digest is over history, effect and verdicts, each with its own SHA-256 (stream-end-state/2). The verdict digest is over (position, accepted, clause, refusal family), not a numeric code.

## Parameters for pricing

- A refusal needs a CLAUSE and a FAMILY, not only a code: v0.1c's 601, 603 and 703 each cover several families (`refusal-families.csv`; 603 is one reason text over phase pairing, stratum and coordinate). A typed refusal on the wire costs the clause (3 bits would hold 6 clauses) plus a family index; the code table is not decided.
- Per act: at most 2 authority-check calls and 8 effect operations (measured over 70 vectors); a standing grant is looked up by scan, linear in the number of grants (8 to 408 grants examined for 0 to 200 unrelated grants). An index by holder and target would change a wire-level lookup cost; not built.
- An auto-acceptance grant carries a scope (counterparty, kind, boundary) beside its actions, uses and validity (d-112). In the prototype it is an extra on the `may` entry; its wire form is not designed.

## Divergences recorded

- 0 undeclared on the vectors, 3,192 probes and 1,043 corpus logs (strict and lenient). Downstream (not independently classified): 352 probes and 50 corpus logs in strict mode. Not modelled: 46, 352, 110.
- v0.1c bug candidate: a sample citing a pending item settles it (S01 shows its consequence: v0.1c then refuses the real settlement 602); proposed row 8.3-r4b.

## Not evidence

- The prototype's clause core is the Legal() lab's; independence is of state and effects. Births policy assumed allow; no clock. No timing was measured, so no cost in time is implied. The init sketch images, PR #119 (F1/F2) and the fuse decisions were not read.

## File references (in this lab, `files/experiments/gen-spec-kernel/`)

`gen_kernel.py`, `gen_legal.py`, `gen_digest.py`, `shadow.py`, `strict_report.py`, `vectors_port.py`, `vectors_new.py`, `run_vectors.py`, `refusal_families.py` and `refusal-families.csv`, `reliability.py`, `gen-spec-kernel-results.json`.
