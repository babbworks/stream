# Conformance vectors, v0.1b (draft, round 8)

`core-v0.1b.jsonl`: one vector per line. Each has an `id`, a `title`, the `lines` of a log written **structurally** (the fields before encoding), the `expect`ed result per position (accepted, or refused with a code from `build-specs.md` §4) and, where useful, the expected `state` after the log.

- Line 1 (the preamble) is implied in every vector; positions count from GENESIS = 1.
- `<K>` is the hash of `kernel-descriptor-v0.1b.txt`; `<starter-profile>` is the reader's starter policy pack (`build-specs.md` §6). Variants are named in place.
- `stored` gives the F, S, O bits the writer put in the header; the reader derives its own and compares (code 500 on disagreement).
- `m: null` means the measure slot is absent (its absence code is not-applicable).
- Expected state hashes, T1 encodings and the expected glyph renderings (T4, compact T5) are added once the reference reader produces them; until then, vectors state plain values.

These 24 vectors cover: GENESIS rules, births and strict mode, names, transfers (send, overdraw, hold and post, reverse, pull without mandate, zero and scale), derivation mismatch, request and grant, attenuation, begin and end, recording a reported line, a missing source, a resource in two places, and delta overflow.
