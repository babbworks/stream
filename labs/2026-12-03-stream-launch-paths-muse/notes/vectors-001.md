# The 27 vectors — what they are, and what they are for

**Status: draft, proposed for owner review. Nothing here is adopted.**
Written 2026-12-03 in answer to the owner's question: should we be spending
time pouring over these vectors? They seem like base assumptions and truths
that shape all else.

## The short answer

Yes — but not by reading them. They are the ground truth, not reading
material. Each vector is a frozen decision in executable form, and the time
is well spent using them as an **oracle** for the new work, not re-reading
them line by line.

## What each family encodes

A vector is a behaviour the kernel must exhibit — or a refusal it must
produce. The family a vector sits in names the decision behind it:

- **G01–G04** — genesis: what a log's birth must be, and what it cannot be.
- **B01–B02, N01** — births and names: first mention, strict mode,
  case-sensitivity.
- **T01–T07** — transfers: conservation, holds, reversal, authority over
  another's book, scale.
- **D01** — the Dec 1 decision: stored F/S/O are checked against derived
  (refusal 500).
- **P01–P03** — the authority rules (§5.6.1, §10): grants, continuation
  arithmetic, the cap on what a granter may grant.
- **H01–H02 (core)** — time: begin then end, and an end with no begin.
- **E01–E02** — evidence: a reported line recorded once, and a report
  without a source.
- **R01** — resources: one resource, one place.
- **X01** — the delta limit: overflow is unencodable (302). The only
  vector that touches item 11's territory.
- **H01–H03 (hardening)** — the F1/F2 fixes: no other-side authority
  bypass, no grant spent without being spent.

If a vector is wrong, the spec is wrong in exactly that place — and
everything built on it (the reader, the packs, the Assemble compositions,
the launch profiles) inherits the error. That is what "base assumptions
and truths that shape all else" means in practice.

## The honest limit

The vectors test that the kernel behaves as the spec says. They do **not**
prove the derivation is forced. Steps 6–9 of the derivation are graded
strong (6–8) and promising (9), not forced — and no vector covers that
grading. The vectors are ground truth about behaviour, not about necessity.
Do not lean on them for the derivation's justification; that lives in the
direction lab's grading (`design/stream/relations-and-matrix.md`).

## The time, well spent — three ways

1. **As the oracle for the new tracks.** Track A (body spellings): the
   same entry in JSON, BitPads and minimal binary must give the same
   position and the same state hash across all 27. Track C (launch
   profiles): a cheaper opening must still catch what the vectors catch —
   the profile's risk is exactly the vectors it stops checking. Track B
   (instruction word): the word's decode must not break any vector's
   assumptions. A probe that runs the 27 is the test; the vectors are the
   expected answers.
2. **Fix the known defect in the set itself.** Core H01/H02 and hardening
   H01/H02 are different vectors sharing ids; the T1 file disambiguates
   by `source`, but the collision is a defect in the set, not a feature.
   Renaming is a spec change — a proposal for the owner, not a unilateral
   fix.
3. **Write the missing vectors, in the same format.** The set is
   incomplete for what the launch lab is now designing: there are no
   vectors for opening/sealing profiles (the 6 conformance cases in
   `spec/conformance/` are v0a-era), none for body spellings, none for the
   instruction word. The most valuable vector work now is writing those,
   so the fresh design gets the same kind of ground truth the kernel
   already has.

## The time, wasted

Re-reading all 27 line by line as a study exercise. Their content is
already decided and already implemented; the reader passes them 27/27
with 46 tests. What the vectors need now is use (as the oracle) and
extension (the missing vectors), not re-reading.
