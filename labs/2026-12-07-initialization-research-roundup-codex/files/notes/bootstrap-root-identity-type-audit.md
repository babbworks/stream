# Bootstrap root identity type audit

## Question

What is the type and binding of a Genesis root, relative to the candidate seed's authenticated `Credential` and later domain `principal(Ref)`?

## Evidence

- Kernel plan 12 §3.3 gives Genesis a `roots` parameter, says it establishes root principal(s) and initial administration, and requires the first recorder to be one of those roots. It says root trust is a convention declared at the seed boundary and Genesis lowers to ordinary `in`, `is`, and `may` projections. It does not give a type or cryptographic binding for each root value in this constructor signature.
- Candidate seed 15 §2 says initial stewardship is an explicit trust premise and governance parameters/trusted bootstrap evidence must be identified by the seed/log profile. §3 distinguishes `Ref` (prior record/definition and committed entity/fact occurrence addresses) from `Credential` (opaque identity authenticated by the envelope). It says that storing a Credential value alone does not authenticate a request. §3 also says a domain predicate named `principal` need not exist yet.
- Candidate seed 15 §§8.5–8.6 introduces `principal(Ref)` only as a later derived domain predicate from `entity(x)` and protected `binding_verified(x,c)` evidence. Section 11 identifies principal/grant/role as definable domain structures.
- The candidate MAY signature in plan 12 §4 treats its subject as a principal; the plan does not spell out how the bootstrap root identity is related to the later domain principal operand.

## Finding

The source documents do not say whether Genesis roots are `Credential` values, `Ref` values, key identifiers bound to `Credential`, or a seed-level authority type. This is not an established contradiction: the terms may refer to distinct layers. It is a type/binding gap with a potential cycle if Genesis must name a domain `principal(Ref)` before the seed has activated the predicate and recorded trusted binding evidence.

A non-circular model can keep the initial root in a seed-defined authenticated identity domain, then establish a versioned binding from that identity to a domain `Ref` before relying on `principal(Ref)` in ordinary grants. Alternatively, Genesis could create a root entity and binding as explicit initial state, but then it must specify the evidence and validation rule that make that binding trusted. These are alternatives, not choices made by the sources.

## Required contract

Specify distinct types for root identifier, authenticated caller credential, domain referent, and domain principal status; state which are equal or mapped; define where the mapping is authenticated and versioned; specify whether a root can administer before it has a domain principal; and show a complete Genesis-to-first-grant transcript plus wrong-type, unbound-root, and non-root-first-recorder refusals. The mapping must replay identically and must not derive authenticity merely from a name or stored claim.

## Status

Potential initialization cycle isolated to missing identity typing/binding. No contradiction or policy is asserted; no owner decision or implementation change is made.

## Current Rust v1 implementation cross-check

The checked-in v1 implementation has a concrete but narrower representation:

- `crates/stream-log/src/lib.rs` defines `Genesis.roots` as `&[&str]`, writes the root values into string payload fields, and sets the initial recorder to `roots[0]`.
- `crates/stream-kernel/src/entry.rs` structurally checks that the root list is nonempty and that its first string equals `rec`.
- `Log::submit` accepts `submitter: &str`, places that string into `rec`, and the authority path tests root membership by string equality in `is_root`; `admin` means root or matching grant.
- No credential object, signature check, or `Ref`-to-credential binding appears in this Rust API path. This means the crate takes a submitter label as input; any authentication would have to be supplied by a caller outside this interface. The audit does not claim that every possible application wrapper is unauthenticated.
- The distinct v0.1b draft describes roots as owners with initial permissions and the first recorder as a root, but it is a different contract generation from the later candidate `Credential` and `principal(Ref)` model.

This comparison strengthens the version boundary: the current reader's actor strings do not demonstrate the candidate seed's root identity typing, authenticated envelope, cryptographic binding, or later domain-principal lifecycle. Nor does the candidate's typed model by itself upgrade the current reader.

The browser wrapper makes this boundary visible. `crates/stream-wasm/src/lib.rs` accepts `init.root` as text and `submit.as` as text, then passes that value to the same `Genesis`/`Log::submit_line` API. In `web/app.js`, `me` is loaded from a local preference, selected from the actors already in the log, and stored again; `web/storage.js` uses `localStorage` for that preference. `web/setup.js` starts from a hardcoded root label and creates the actors and grant. `web/README.md` describes this as a local working browser demo. Thus the current demo models actor selection and log authorization, not proof of the human's identity. The finding is an explicit demo boundary, not a defect claim against its stated local purpose.

## Later-source qualification: candidate note 16

The source set also contains `docs/creation/review/16-seed-dependencies-and-bootstrap-transcript.md`, an extension to note 15 that the initial root audit had not yet included. It explicitly resolves the *semantic type distinction within that candidate*: §1 says initial administrative trust does not depend on domain principalhood and that a credential is not an entity reference; §3 supplies a trusted steward credential `C0`; §4 declares `binding_verified(Ref,Credential)` and derives `principal(Ref)` later. Its addressed L:1–L:16 sequence demonstrates how C0 can activate a foundation bundle, create referents, establish a binding, activate principalhood, issue a grant, and invoke a protected move.

This materially narrows the earlier finding. It is no longer accurate to say that the candidate design has no way to keep bootstrap identity distinct from later `principal(Ref)`: note 16 supplies one coherent candidate way. However, it does not expressly type or map the `roots` field of Genesis in plan 12 to C0. Its transcript assumes log identity L and trusted credential C0 in the reader/profile, then starts with a proposal at L:1; it has no explicit Genesis record or canonical Genesis bytes. It is an addressed *semantic* transcript, says it is not frozen canonical encoding, and has no implementation or conformance test. Note 18 explicitly remains candidate analysis and says initial steward authentication is supplied.

Revised status: the credential-versus-domain-principal distinction is specified at candidate semantic level in note 16. Integration with plan 12's Genesis root field, envelope authentication, and canonical working-log initialization remains open. The earlier statement of a missing type distinction is superseded by this qualification; the exact Genesis-to-C0 binding is still a gap.
