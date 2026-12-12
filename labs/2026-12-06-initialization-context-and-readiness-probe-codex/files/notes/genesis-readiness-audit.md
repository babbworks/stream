# Genesis and first-entry readiness: current implementation audit

## Scope and source version

This is a read-only comparison of the checked-in Rust v1 log reader, its
structural entry validator, the v0.1b draft contract, and the proposed kernel
plan. It does not modify canonical code or make a version/status decision. The
main checkout was at `b9dce8da7625809a7daff2e1b6f496133f125ae6` when inspected.

The sources represent different claims. The v0.1b draft says Genesis is the
first entry, includes seed and policy hashes, requires the seed to match the
reader, and requires the policy pack to state every policy. The stronger
kernel plan calls Genesis an atomic constructor that establishes boundary,
roots, clock provenance/timezone, initial administration, and seed/policy
versions; it says there is no later replacement Genesis. The Rust v1
implementation provides a narrower normal-path initializer and a replay
reader. The draft `kernel/v0.1c` uses seed and policy fields in vectors but is
not adopted as the v1 Rust reader.

## Direct code evidence

1. `Log::init_store` refuses a non-empty first segment, builds an `OPEN
   kind=genesis` entry, runs its structural check, and appends the preamble
   followed by Genesis. The scenario test confirms the generated first entry
   has address `(1,1)`.
2. Before constructing that entry, `init_store` reads `g.roots[0]` to populate
   `rec`. An empty roots slice therefore panics before the entry validator can
   return its documented empty-roots error. This is a constructor-path defect
   inferred directly from source order; this audit did not trigger the panic.
3. `Entry::check` requires `log`, `clock`, and `tz`, a non-empty list of
   string roots, and `rec == roots[0]`. It does not require seed or policy
   hashes; the Rust `Genesis` struct has no fields for them.
4. Normal `submit` rejects every user-submitted `OPEN`, so the public API
   cannot append a second Genesis through the ordinary submission path.
5. `open_store` reconstructs any parsed entries in order and only rejects an
   empty `entries` vector. It does not require the first reconstructed entry
   to be Genesis. `apply` assigns `log_id` and `roots` whenever it encounters
   `OPEN kind=genesis`, with no first-address or already-initialized guard.
   A replayed later Genesis therefore replaces the active root list.
6. `verify` checks entry syntax, seal body hashes, entry counts, and chains.
   It does not check the unique-first-Genesis lifecycle invariant. Thus the
   normal initializer is safer than replay validation: direct submission is
   blocked, but a crafted segment may still replay into a state with missing
   or replaced root metadata.
7. The v1 Rust Genesis `apply` branch sets only `log_id` and `roots`. It does
   not materialize the proposed initial membership, identity, clock, policy,
   and authority facts as ordinary `IN`/`IS`/`MAY` projections. Current code
   has its own root and authority fields; this is a design divergence rather
   than a claim that those fields are unusable for v1.
8. `is_root` treats every listed root as a full root. The payload contains no
   threshold or other root-selection policy. The kernel plan explicitly says
   the seed must state single-root or threshold policy.

The checked-in `spec/conformance/EXPECTED` cases cover valid minimal/sealed
logs, tampering, noncanonical form, an unknown kernel, and a broken segment
chain. They do not cover missing, late, or repeated Genesis. The current
`crates/stream-log/tests/scenario.rs` has a positive constructor assertion;
it does not test the replay attacks above. The known issues are also listed in
`docs/kernel-model/DIGEST.md` §8.

## Candidate vector matrix

[`genesis_readiness_cases.csv`](../experiments/context_probe/genesis_readiness_cases.csv)
records eleven positive, negative, and open-policy cases. Expected behavior
comes from the identified v0.1b draft and kernel-plan clauses, not a claim
that those drafts are ratified or implemented. The table keeps these separate:

- expected candidate behavior;
- actual v1 code path or source evidence;
- implementation gap versus unresolved policy;
- a follow-up question when the sources do not determine a unique answer.

The highest-priority replay vectors are a non-Genesis first entry, Genesis
after an ordinary entry, and a second Genesis after valid Genesis. The empty
root constructor path should also have a non-panic refusal vector. Tests must
exercise both constructor and file-replay paths because the current code
guards them differently. Seed/policy hash checks and atomic projection
lowering belong to the proposed v0.1b/next-kernel contract, not the narrower
current Rust `Genesis` shape.

## Executable lifecycle slice

`genesis_lifecycle.py` adds an immutable candidate state transition for the
minimum lifecycle that the cited sources determine:

- no Genesis inside construction Segment 0;
- working-log Genesis only at address `1:1`, before any other entry;
- non-empty root list and a recorder named as a root;
- an exact seed hash match and an available policy-pack hash;
- later ordinary entries require initialized state and increasing addresses;
- a later Genesis is refused without changing identity or roots.

This slice deliberately supports exactly one root. The proposed plan calls for
an explicit single-root or threshold policy, but the sources do not define
threshold authorization or authenticated multi-root assent. Supporting an
arbitrary root list here would silently decide that policy, so multi-root
input is `UNSUPPORTED`. Root names and hashes are already parsed values; this
helper does not verify canonical bytes or compute the policy content hash.
The available-policy set is trusted input. It does not authenticate the root,
validate completeness of the policy pack, lower Genesis into `IN`/`IS`/`MAY`
projections, persist entries, or replay real segments. It is a constructor and
lifecycle prototype, not a working reader.

Tests cover successful initialization, Segment 0 exclusion, address errors,
ordinary input before Genesis, later/repeated Genesis, empty roots, recorder
membership, seed mismatch, policy absence, multi-root refusal, and state
preservation on refusals.

## What this establishes

Normal `Log::init` expresses one valid happy path but is not evidence that any
replayed log satisfies the same lifecycle invariant. The readiness gate stays
partial: the broader kernel contract is not implemented end to end, and the
current reader's replay rules do not enforce the intended first-only Genesis
invariant. This is not a reason to edit current Rust in this lab; it identifies
specific conformance vectors and implementation decisions for owner review.
