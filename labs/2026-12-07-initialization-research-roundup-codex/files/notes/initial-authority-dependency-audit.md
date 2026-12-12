# Initial authority dependency audit

## Question

What authority is required before the first accepted ordinary operation, and is that authority necessarily an explicit `MAY` grant record?

## Source trace

### Codeable kernel plan (12)

Section 3.3 defines Genesis as the first entry. It atomically establishes the log boundary, root principal(s), clock provenance, initial capability to administer, and seed/policy versions. Root trust is a declared seed-boundary convention, not a theorem. The first recorder must be one of the stated roots. Genesis is lowered into ordinary `in`, `is`, and `may` projections. Sections 5 and 6 require accepted/refused operation outcomes, authority/evidence inputs, canonical records, and replay.

### Candidate seed language (15)

Sections 2–3 say governance parameters and trusted bootstrap evidence belong in the seed/log profile; a supplied human-readable name is not a credential; initial stewardship is an explicit trust premise; and caller credential authenticity comes from an authenticated envelope, not from a stored credential value.

The examples then imply different requirements for different operations:

- **First ordinary domain operation (8.1):** the entity/boundary creation action has guard `@caller = @steward`; it does not consult an explicit `MAY` fact. This is a direct bootstrap-steward check.
- **Attributed claim (8.4):** the `says` action emits an author from `@caller` and checks that subject/kind references are admissible. No grant guard is specified in this example. This does not mean the claim is unauthenticated: the source requires an authenticated envelope.
- **Grant issuance (8.7):** a steward-only action issues a one-use, nondelegable grant to a principal for an active action and scope. Principal identity and boundaries are prerequisites.
- **Protected move (8.8):** the action requires `binding_verified`, `principal`, a live named grant, a live membership occurrence, and source/destination scope checks. The explicit grant is necessary for this example's protected transition.

Section 11 says MAY combines authenticated actor binding, active capability, and scope conditions. Sections 12–13 still identify authentication/admission, exact grammar, and several authority policies as substantial/open.

### Cross-version distinction

The Genesis plan's claim that initial administrative capability is lowered into `MAY` projections is compatible with an implicit root rule only if the seed defines how root authority is represented and evaluated. The example entity-creation action instead compares the authenticated caller directly with `@steward`. The reviewed sources do not state whether this comparison is an implementation-level bootstrap exception, shorthand for a `MAY` check, or a lasting parallel authority path. `docs/creation/review/17-conversation-coverage-and-open-obligations.md` lists seed contents and authority as cross-generation reconciliation questions.

## Finding

The candidate sources support this provisional dependency statement, not a normative rule:

1. Some bootstrap trust and authenticated identity mechanism is needed before governance-controlled definitions can be activated. An explicit *stored grant record* is not shown as necessary for every ordinary operation.
2. A first claim may be accepted under the example's active action and authenticated caller without a prior explicit grant, once its subject and kind are admissible. The source does not supply the complete transcript that would establish those prerequisites.
3. The protected move example explicitly depends on a grant occurrence and authenticated binding; that is a later capability case, not a proof that grants must precede the first ordinary fact.
4. The operational relation between the seed's `@steward` guard and the kernel plan's initial `MAY` projection remains unresolved.

## Alternatives to preserve

- Root authority is a seed-level rule and Genesis projects it into ordinary `MAY` state for later uniform evaluation.
- A narrowly scoped bootstrap-steward comparison is allowed only during construction, then replaced by `MAY` evaluation.
- Root/threshold authority is represented only as explicit `MAY` facts from Genesis, and examples using `@steward` are shorthand for those facts.
- A deliberately local profile permits an authenticated single writer with no transferable grants, while the distributed/governed profile requires explicit authority. Such profiles would need distinct identities and conformance behavior; the source has not specified this split.

These are candidate readings, not selected designs.

## Evidence required to settle it

A canonical first transcript must show: Genesis trust inputs and cryptographic binding; the first definition proposal/check/affirmation/activation; creation or admissibility of the first subject and kind; an accepted attributed claim without a prior grant or the exact rule that refuses it; then grant issuance and a protected action. It must name the authority predicate used at each step, show its provenance and effective address, include negative cases for unauthenticated caller and unauthorized activation, and replay identically under the candidate seed. The normative grammar and record interface are still open (see `bootstrap-record-interface-audit.md`).

## Status

Source-audited. The distinction between bootstrap authority, authentication, and ordinary grants is clarified, but the `@steward`/`MAY` representation and full first-operation transcript remain unresolved. No implementation or owner decision is made.

## Later-source qualification: candidate C0 profile

Note 16 (§§1, 3–5) goes beyond the earlier note 15 examples: it supplies a trusted steward credential C0 as a profile premise, explicitly separates C0 from the later domain `principal(Ref)`, and uses C0 for proposal/activation and named bootstrap actions. This provides a coherent candidate account of initial semantic authority and confirms that the first grant can be later than the first machine-level definitions and referent creation. It still does not connect C0 to an encoded Genesis `roots` field, authenticate C0 in a concrete envelope, or execute the `assert_claim` action. The distinction between initial admin policy and the ordinary MAY projection in plan 12 remains an integration question.
