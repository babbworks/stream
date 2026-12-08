# v0.1c prerequisites

## Question

What wire format, identity and batch grammar, compound-group rules, stored-bit rule and time-anchor authority does kernel v0.1c need before its text can be written?

## What was done

The owner set v0.1c's scope on 2026-12-08 (d-039) and asked for the five prerequisites to be carried out on delegation. This lab writes them:

- `spec/versions/v0.1c.md`: the v0.1c draft, round 1: wire format (§2), identity paths and batch references (§3), compound groups (§4), stored and derived bits (§5), time anchors (§6), units and steps (§8), refusal codes (§9), conformance (§10), and the choices made (§11, C1-C13, all proposed).
- `kernel/v0.1c/wire/stream_wire.py`: reference encoder, decoder and resolver (standard library only).
- `kernel/v0.1c/wire/make_vectors.py` and `kernel/v0.1c/vectors/wire-v0.1c.jsonl`: 9 log vectors and 11 error vectors.
- `kernel/v0.1c/tests/test_wire.py`: runs the vectors against the codec.

The reasoning for every choice is in `notes/WORKLOG.md`.

## What was learned

- A settlement of a pending payment is 4 bytes as a move record; a reading under shared batch context is 5 bytes; a grant is 14 bytes; GENESIS is 91 bytes.
- Storing all seven bits of c costs nothing in a byte-aligned header, so d-045's "derive instead of store" saves no space; inheritance of whole headers is where the saving is.
- Values carried by a move record can only be decoded once the cited entry's relation is known, so decoding must resolve as it goes. This is a second reason, beside single-pass replay, for references to point back only.

## Failed attempts

1. A two-pass decoder (read, then resolve) could not decode values carried by move records. Replaced by one resolving pass.
2. Error vector E05 first carried a header without role `s`, so it tested 123 instead of 125. Corrected.
3. **Fuzzing found an unprotected preamble (2026-12-08, later the same day).** `tests/test_wire_fuzz.py` flipped 3,000 random bits in 30 generated logs; 146 flips went undetected, all inside the preamble's kernel hash. The codec started the first segment's seal at the segment-open record, while the spec (§2.8) says the first seal covers the preamble. The codec now matches the spec; the vectors were regenerated; an exhaustive check of all 67,448 single-bit flips in 10 logs now finds every one.
