# Kernel v0.1c

**State on 8 December 2026:** every choice in the v0.1c draft is decided (d-059 to d-091; the
owner accepted the round-2 review pack). The native kernel passes all 52 vectors, and a Rust port (`crates/stream-v01c`) reproduces its verdicts and end states. For the current
picture, how to run everything and what comes next, read
[`docs/creation/HANDOVER-2026-12-08.md`](../../docs/creation/HANDOVER-2026-12-08.md). The text
below is the earlier record and is kept as written.

| Path | What it is |
|---|---|
| `wire/` | Codec (`stream_wire.py`), vector maker, byte walkthrough |
| `kernel/kernel01c.py` | The native kernel: bytes in, verdicts out, no names |
| `kernel/stream01c.py` | The bridge kernel (v0.1b Reader over the v0.1c wire) |
| `bridge/v01b_bridge.py` | Re-encodes v0.1b vectors in v0.1c and compares verdicts and state |
| `reader/view.py` | The reference view and label packs |
| `cli/stream` | `stream init`, `view`, `verify` |
| `vectors/` | Wire, re-encoded v0.1b, anchors, step-2, step-3, coverage and move-record vectors; `native-v0.1c.jsonl` fixtures for other kernels |
| `bridge/export_native.py` | Writes the fixtures: each vector's bytes, verdicts and whole end state |
| `tests/` | `test_wire`, `test_wire_fuzz`, `test_bridge`, `test_kernel_native`, `test_view`, `test_cli`, `test_laws` |

**Scope redefined by the owner on 2026-12-08 (decision d-039).** v0.1c is now the next iteration
of the kernel: it implements the decisions of the 6-8 December review, d-040 to d-056 in
`spec/decisions/decisions.csv`. Among them: binary as the hashed form (d-046), identity paths
(d-047), compound groups (d-044), sequential batch checking (d-048), 8 roots and 16 stems (d-041),
setup policies written into GENESIS by the Reader (d-050). The working register is
`design/registers/stream-spec-register`. The hardening work below carries into v0.1c unchanged;
most of it was already adopted into v0.1b@13-14.

The five prerequisites were written on 2026-12-08 in lab `2026-12-08-v0-1c-prerequisites-claude`
(choices proposed, not adopted; reasoning in the lab's `notes/WORKLOG.md`):

| File | What it is |
|---|---|
| `spec/versions/v0.1c.md` | The v0.1c draft, round 1: wire format, identity paths, compound groups, stored bits, time anchors |
| `wire/stream_wire.py` | Reference encoder, decoder and resolver for the wire format |
| `wire/make_vectors.py` | Regenerates the wire vectors from the codec |
| `vectors/wire-v0.1c.jsonl` | 9 log vectors and 11 error vectors |
| `tests/test_wire.py` | Runs the wire vectors (`python3 -I kernel/v0.1c/tests/test_wire.py`) |

Next: the kernel text itself (guards and effects over identities and facts), and v0.1b's kernel
vectors re-encoded in the v0.1c wire format.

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
