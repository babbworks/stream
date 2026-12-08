# Kernel v0.1c

**Scope redefined by the owner on 2026-12-08 (decision d-039).** v0.1c is now the next iteration
of the kernel: it implements the decisions of the 6-8 December review, d-040 to d-056 in
`spec/decisions/decisions.csv`. Among them: binary as the hashed form (d-046), identity paths
(d-047), compound groups (d-044), sequential batch checking (d-048), 8 roots and 16 stems (d-041),
setup policies written into GENESIS by the Reader (d-050). The working register is
`design/registers/stream-spec-register`. The hardening work below carries into v0.1c unchanged;
most of it was already adopted into v0.1b@13-14.

Before the kernel text can be written, v0.1c still needs: the byte-layout spec and its test
vectors (d-046), the identity path and batch-reference grammar (d-047, d-048), the compound group
edge rules (d-044), the per-form stored-bit rule (d-045), and decision d-038.

## Original scope (2026-12-01)

v0.1c was first defined as the v0.1b kernel hardened. The kernel text does not grow: the fixed core stays small
and the 8-element link monoid stays at 8 (see `HARDENING.md`, "Why the monoid stays at eight").
What changes is that rules which v0.1b left to the reader's good behaviour are now stated, tested
and shipped with evidence.

**State:** draft, in lab `2026-12-01-stream-alpha-kernel-hardening-reader-experience-claude`.
Nothing here is adopted into the spec until the owner decides each proposal
(`spec/versions/proposals.csv`).

| Path | What it is |
|---|---|
| `HARDENING.md` | Every finding: what was wrong, the evidence, the fix, and what is still open |
| `vectors/hardening-v0.1c.jsonl` | Conformance vectors for the findings. Any implementation can run them; each one fails on the v0.1b kernel |
| `tests/test_laws.py` | The monoid laws and the exact continuation rule, checked on all 128 positions and every ordered pair. Standard library only, no reader code |

The Python reader runs the vectors from `reader/python/spec/` (a hashed copy) with
`python3 -I run_vectors.py`.

## Running the evidence

```sh
python3 -I kernel/v0.1c/tests/test_laws.py
cd reader/python && python3 -I run_vectors.py && python3 -I -m unittest discover -s tests
```

## Adding evidence to this version

A finding gets a failing test first, a vector that fails on the previous kernel, a fix, and a row in
`HARDENING.md`. Anything that changes what a conforming reader must do is also offered with
`record.py lab promote`; it is not a rule until the owner adopts it.
