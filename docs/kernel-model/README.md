# Kernel model

A proposed model for STREAM's kernel, derived from one primitive (a boundary)
and tested against real entries. It is a design inquiry, not yet part of the
Rust kernel.

| File | What it is |
|---|---|
| [`OVERVIEW.md`](OVERVIEW.md) | How the design evolved: five arcs, 26 phases, and version tables |
| [`DIAGRAMS.md`](DIAGRAMS.md) | Mermaid diagrams of v1, the node tree, the zero-byte design and the current model, plus a comparison chart |
| [`DIGEST.md`](DIGEST.md) | The critical material: primitives, derivation, the 128 positions, roles, the seed and unfolding, test results |
| [`test/model.py`](test/model.py) | The model: positions, phases, fact bundles; encode and decode |
| [`test/test_roundtrip.py`](test/test_roundtrip.py) | Converts every entry in the corpus and back, byte for byte |
| [`test/test_books.py`](test/test_books.py) | Rebuilds the Books from flow facts alone and compares with today's rules |
| [`test/corpus.json`](test/corpus.json) | 75 real entries: engine demo, conformance logs, packs, the first real log |
| [`test/demo.json`](test/demo.json) | The engine-generated demo log used by the Books test |
| [`test/gen.mjs`](test/gen.mjs) | Regenerates `demo.json` with the browser engine |

## Running the tests

```sh
cd docs/kernel-model/test
python3 test_roundtrip.py      # expect 74 identical, 1 not (conformance case 04, invalid by design)
python3 test_books.py          # expect identical: True
```

To regenerate the demo log (needs Node and `web/stream.wasm`):

```sh
node docs/kernel-model/test/gen.mjs "$PWD/web" > docs/kernel-model/test/demo.json
```

`corpus.json` was assembled from the demo log, `spec/conformance/`, `packs/`
and ten lines of the owner's first browser log. Rebuild it by hand if those
change.
