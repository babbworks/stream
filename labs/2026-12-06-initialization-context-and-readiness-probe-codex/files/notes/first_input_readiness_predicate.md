# A layered first-input readiness predicate

## Question and scope

The white paper asks for a first-entry readiness predicate but warns against
assuming that a particular CLI, descriptor, registry, book, or file layout is
necessary. This note gives a profile-parametric contract skeleton from the
source obligations. It separates the ability to produce a deterministic
outcome from the ability to accept a particular domain operation. The layers
are candidate definitions for review, not adopted kernel rules.

## State and profile parameters

Let `P` be the selected immutable profile: seed/reader identity, grammar and
canonicalization rules, activation evaluator, and policy/version identities.
Let `L≤n` be the accepted canonical log prefix through address `n`, with
prefix-effective knowledge `K_n`, interpreted domain state `S_n`, and
authenticated authority context `A_n`. An attempted raw submission `x` may
fail before it becomes a delimited candidate entry; a delimited candidate is
`e`.

Do not assume `K_n`, `S_n`, and `A_n` must be stored separately. They are
semantic values a reader must be able to derive or obtain from the selected
profile and prefix.

## Four distinct predicates

### 1. Parse-ready

`ParseReady(P, x)` means the input can be deterministically classified as
either (a) one delimited candidate entry with a canonical interpretation, or
(b) a specific framing/decoding rejection. If rejection bytes are not
delimitable as an attempt, the transport contract must say whether and where
that failure is retained. Parsing readiness does not imply a valid fact.

### 2. Evaluation-ready

`EvalReady(P, L≤n, e)` holds only if:

- the profile and grammar are identified and valid for this log;
- `L≤n` replays to one deterministic prefix state, including the active
  knowledge and applicable policy versions;
- the candidate has a deterministic next-address/attempt identity rule;
- every reference, role, context coordinate, evidence item and authority
  lookup required to *decide* the candidate is available at the relevant
  prefix, or has a deterministic unknown/ambiguous/refusal result;
- operation dispatch and refusal precedence are defined for the candidate's
  signature.

This does not require every referenced object to exist or every guard to
pass. A missing object can be an evaluated refusal when the rule is defined.

### 3. Outcome-ready

`OutcomeReady(P, L≤n, e)` holds when `EvalReady` holds and the same input at
the same prefix produces exactly one deterministic outcome:

```text
Accept(e) -> canonical accepted record + defined state/knowledge delta
Refuse(e) -> defined refusal result + explicitly specified retained state
```

Both outcomes must have declared address/digest coverage, durable append or
non-append behavior, retry/duplicate semantics, and replay results. Refusal
must not accidentally advance domain state; any audit or attempt state that
does advance must be specified. The predicate concerns determinism, not
success.

### 4. Operation-ready

`OperationReady(P, L≤n, e)` means the profile and prefix make acceptance of
this specific operation possible: its references and types are active and
admissible, authority and evidence pass, and all domain invariants (for
example, balance/conservation) hold. It is operation-specific. It implies
outcome readiness only if the outcome contract itself is complete; it is not
implied by Genesis or by the ability to refuse an input deterministically.

## First-input milestones

The terms “first input” and “ready” otherwise hide materially different
claims:

| Milestone | Candidate criterion | What it does not establish |
|---|---|---|
| First raw submission classifiable | `ParseReady(P,x)` | A canonical entry, address, or semantic outcome |
| First candidate entry decidable | `EvalReady(P,L≤n,e)` | Acceptance |
| First attempt processable | `OutcomeReady(P,L≤n,e)` | A successful domain transition |
| First accepted machine operation | `OperationReady` plus accepted outcome | Application claim readiness |
| First application claim accepted | Claim-specific types, admissibility, authority/evidence and claim policy all pass | Protected-action readiness |
| First protected action accepted | Claim/principal/binding/grant/topology/scope and atomic delta requirements pass | General support for all operators |

The Genesis-to-first-claim and protected-action traces in the existing lab
remain conditional semantic traces, not canonical executed evidence. They
support keeping these milestones distinct.

## Dependency placement

`ParseReady` primarily depends on R01/R05. `EvalReady` additionally depends
on R02/R04/R06/R07/R08. `OutcomeReady` additionally depends on R09/R10/R11.
Operation-specific readiness depends on the selected rules and evidence for
that operator, including initial identity/quantity contracts where relevant.
The dependency names are a crosswalk, not a claim that those gates are
complete or sufficient in their present form.

Current evidence classifications remain separate: some profile elements are
given in candidate documents; address and finite-case results are calculated
under assumptions; archive entries and prefixes are recorded; assigning F/S/O
or application roles is interpreted; probes check only their declared cases;
the selected canonical profile and complete first-input contract remain
unresolved.

## Discriminating acceptance/refusal pair

A future conformance profile should include two submissions at the same
known prefix: one candidate whose operation-specific guards pass, and one
with a single deliberately failing precondition (such as an unknown
reference). The reader must show the exact input bytes, canonical candidate
or decode refusal, prefix/address, outcome, retained audit/retry state,
domain delta, and replay result. Repeat the refusal at a second reader and
compare outcomes. These vectors cannot be made normative until address,
refusal-record, and retry contracts are selected.

## Limits

This is a necessary-contract decomposition from the white paper's readiness
questions, R01–R11, and the existing milestone traces. It is not a proof that
the conditions are sufficient, an implementation, a conformance suite, or a
selection of persistence and transport behavior. Stage D and R11 remain
partial; no complete canonical accepted/refused first-submission trace exists.
