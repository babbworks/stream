# Typed product-state candidate for the unfolding kernel

## Purpose and evidence grade

This is a formalization scaffold for A-121's working product-state hypothesis.
It composes the source's local requirements enough to expose shared inputs,
projection ownership, and order effects. It is not a selected or implemented
state model. The [component ledger](../experiments/context_probe/operator_product_state_components.csv)
marks each proposed component and its evidence grade.

## Candidate state boundary

Separate the semantic projections from the append-only submission journal:

```text
State = (prefix, active_rules, accepted_history, projections, outcome_journal)
projections = (Structure, Register, Capabilities, Books, Planning, EvidenceLinks)
step(State, Submission)
    -> Accepted(State', typed_delta, receipt)
     | Refused(State_semantic_same, durable_outcome, receipt)
```

`accepted_history` is authoritative for semantic replay; specialized projections
are derived, rebuildable views. A refusal does not add the rejected semantic
Fact to that history or mutate the domain projections, but does append an
outcome record. This split follows Plan 12 §5's distinction between semantic
state and durable accepted/refused submission outcomes. It avoids the incorrect
claim that the *entire* state is unchanged on refusal.

`prefix` and `active_rules` are included because the same payload can be
interpreted differently after activation. An addressed target must resolve
under a declared prefix rule. A “current view” cannot replace deterministic
replay of the exact historical prefix.

## Typed local transitions

The component boundaries suggest, but do not select, these signatures:

```text
step      : State × Submission -> Outcome
in_step   : Structure × INFact -> AcceptedDelta | Refused
is_step   : Register × ISFact -> AcceptedDelta | Refused
may_step  : Capabilities × MAYFact -> AcceptedDelta | Refused
to_step   : Books × TOFact -> AcceptedDelta | Refused
```

Each family also needs access to shared immutable inputs:
active definitions, the current prefix, recorder/actor attribution, evidence
links and policy. A generic dispatcher therefore cannot be just
`relation_tag -> callback`: it must validate the typed fact, run the cell guard,
produce an effect owned by the relevant projection, and commit the fact plus
delta atomically with the outcome record.

Local laws remain conditional and separate. IN inclusion laws hold only if
entities are represented as forms or an edge relation is constrained to match
that order. IS partition behavior applies only to declared single-valued
kinds. MAY has no general transitivity. TO conserves only compatible quantities
inside the stated closed boundary. At minimum Plan 12 says possible-mode TO
must not mutate actual Books; it does not thereby settle isolation rules for
all other projections.

## Conditional order discriminator

Assume (for analysis only) a principal needs an active grant to transfer unit
`u`, account `a` holds 1u, and account `b` holds 0u.

```text
prefix A: Cap(p, transfer-u) = false; Books(a)=1u; Books(b)=0u
G:        admit grant(p, transfer-u)
T:        admit transfer(a -> b, 1u) only when Cap(p, transfer-u)

G ; T  => grant active, then balances (0u, 1u)
T ; G  => T refused with Books unchanged, then grant active; balances (1u, 0u)
```

The difference follows if authorization is prefix-effective and refusal blocks
the semantic TO effect. Those are the source's candidate control-flow ideas,
but this exact principal/scope/quantity trace is an illustrative composition,
not an executable or owner-approved vector. It shows why cross-projection
order and the refusal journal cannot be modeled as commutative Boolean form
operations.

A second dependency is kind activation: if `k` becomes usable only after an
activation prefix, an IS claim typed by `k` before that prefix and after it
cannot be judged by a timeless unary operation. It needs active-rule and
prefix inputs. Exact refusal/status behavior remains open.

## Composition obligations

Before this is a usable algebra, specify:

- all sorts and equality relations, including Ref vs address vs occurrence vs
  form vs unit;
- the canonical `Fact` input and relation/direction/modality/phase dispatch;
- entry atomicity when facts target several projections or one fact has several
  effects;
- cell guards, authority/evidence inputs and exact refusal behavior;
- effect delta type and invariants per projection;
- cross-projection dependencies and noncommuting operation pairs;
- actual/possible isolation beyond the explicit TO/Books constraint;
- durable outcome, retry-key, receipt and replay semantics;
- a proof that incremental projection updates equal the fold of accepted
  history at every prefix.

These obligations connect Stage B (typed algebra and composition), Stage A
(operator-cell definitions), and Stage D (reader/journal/replay). A candidate
with only local signatures still fails the user's required breadth until the
cross-links and prefix behaviors are specified.

## Limits

No runtime, test, or reader was run. The candidate does not establish the
intended common carrier or prove operator laws; its order discriminator assumes
a grant guard and a single internal TO and is not a conformance vector. It
selects no refusal code, link schema, initial quantity, or owner policy.
