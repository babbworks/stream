# STREAM: first activation and kind — working logic

Working document, 2026-12-04. This is a living analysis and review aid, not an adopted specification or an implementation. It synthesizes the discussion through the hour/minute example. Owner-stated directions are identified separately from candidate mechanisms and conditional results. Refer to `STREAM-logic-log.md` for the exploration trail, and `stream-init-ledger.ods` for the detailed ledger and calculations.

## Objective and reading convention

Develop a continuous or stepped account, suitable for gradual whiteboard construction, from submitting initialization through a kernel and log being ready to accept a first arbitrary entry. Each step should eventually show inputs, operation, result, retained information, the next consumer and any supplied premise. Early candidates may be recombined; no single unbroken derivation is claimed today.

Classifications are **given**, **calculated**, **recorded**, **interpreted**, **checked**, and **unresolved**. These can apply to different aspects of the same step. Separately record evidence and owner status: a finite test, a proof under assumptions, a working direction and an approved standard are different things.

## 1. Layers and starting boundary

Three related layers must not be silently merged:

1. A **host execution** supplies a machine or runtime in which operations can occur. Its exact instruction and memory sequence depends on implementation.
2. A **formal seed** identifies the smallest useful starting conditions, distinguishability, available operations and sequencing/evaluation rules. Its minimality is an investigation, not an established theorem.
3. **Unfolding and record state** comprise the relations and values formed as those operations take effect, plus whatever is recorded or can be regenerated.

An unmarked formal starting state is a defined modeling condition, not a claim about literal nothing. A first activation has no earlier log to replay. A future reader can reconstruct subsequent state only if it has the required starting conditions, records, rules and relevant external inputs or references.

## 2. Whiteboard spine — candidate with open joins

```text
host capability + seed contract
  → S₀
  → S₁ = mark(S₀)
  → T₁ = (S₀, mark, S₁)                    [description of a transition]
  → recognize / compare aspects              [how?]
  → form / identify first kind κ             [which path?]
  → first is fact and Register view          [bootstrap rule?]
  → operations + monoid through unfolding    [construction and order?]
  → 16 → 32 → 64 → 128 positions              [staged structure; semantic tests]
  → encode positions + phase                 [representation]
  → first recorded acts / folded views        [record and recovery contract]
  → ready(state, rules, storage?)             [predicate still to define]
  → accept or refuse first arbitrary entry
```

This is a map, not a proof that each arrow follows from the preceding line. The linear display does not settle whether operation rules and the monoid are available before, after, or alongside the mark. The owner-confirmed direction recorded in Muse's `monoid-steps-laws-128-001.md` is mark → operations → monoid → steps → laws and 128 together → table → encoding. A distinction between an available operation and the later result of applying it may help reconcile runtime prerequisites with that direction; it remains to be demonstrated.

## 3. Candidate first transition

The initial two-state probe uses distinguishable conditions `x₀` and `x₁`, initial state `S₀=x₀`, a candidate mark rule `mark(x₀)=x₁`, and equality/comparison. Thus:

```text
S₁ = mark(S₀) = x₁
S₁ ≠ S₀
T₁ = (S₀, mark, S₁)
before(T₁) = S₀
operation(T₁) = mark
after(T₁) = S₁
```

The tuple is a mathematical description; it does not demand three files, three physical allocations or three units. Its fields describe a transition only if a supplied or derived application rule connects them. `x₀`, `x₁`, `T₁` and `mark` are explanatory symbols, not already the final header or its bit assignments. Sequence position may identify an occurrence if its identity and persistence rules are specified; equal state values alone cannot count repeated applications.

### Marking and crossing in a small probe

One *candidate* sets `mark(x₁)=x₁`, so `mark(mark(x))=mark(x)` on the two-state domain. This is idempotence: repeating the operation leaves the state result unchanged. Another candidate operation `cross(x)=1−x` under the representation `x∈{0,1}` gives `cross(cross(x))=x`.

In this probe `mark(cross(x))=1`, but `cross(mark(x))=0`; these two chosen operations do not commute. That is a counterexample to assuming arbitrary operations commute. It is not a contradiction of the separate tested `μ,ν,σ` link monoid: no identity between those generators and this probe's mark/cross has been established. Idempotence is a hypothesis here, not a proven requirement of the first Stream mark. An invocation may be a distinct occurrence even when it produces no state change.

### The first one

Given an identifiable first occurrence or result and the collection/count rules, `|{T₁}|=1`. This is a conditional count of one transition. A comparison such as `[S₀ ≠ S₁]=1` uses `1` as a truth indicator and is a different calculation. Neither alone proves that the value is a conserved book balance, a unit named cross, or a complete definition of kind.

The owner direction is **one unit of kind** as the starting point, with the first `is` establishing the anchoring kind in the Register. Whether the occurrence, result or whole transition is that unit, and whether the one/unit/kind are aspects of a single construction, remain to be formalized. Muse's more specific `cross` and root-book readings are interpretations, not settled decisions.

## 4. Recognition and kind

An operational kind is tentatively a reusable classification: a stated rule distinguishes what it applies to, and some operation can use that distinction. This is deliberately provisional. Kinds can concern courses, buildings, occurrences, quantities, units and relationships. Specific facts—who owns, maintains, operates or updates an instance—form a web of relations; a class label does not itself determine their answers.

Compare the three candidate selections using a possible transition `T`:

```text
K1(T) = [operation(T) = operation(T₁)]
K2(T) = [after(T) = after(T₁)]
K3(T) = [before(T)=before(T₁) ∧ operation(T)=operation(T₁)
         ∧ after(T)=after(T₁)]
```

Brackets denote a truth value, not a retained record. K1 recognizes an operation reference; K2 recognizes an exactly equal result; K3 recognizes an exact before/operation/after pattern. These are different comparison criteria, and no second actual transition is required to define them. Their interpretation as operational kinds needs an identity/reference, an applicability rule, a useful consequence and a reproducibility account. Generalization beyond exact equality needs an additional specified rule.

### Same example, different results

Using candidate states `0,1`, let `mark(x)=1` and, only for comparison, `cross(x)=1−x`:

```text
A = (0, mark,  1)   first transition
B = (1, mark,  1)   hypothetical repeated mark
C = (0, cross, 1)   hypothetical alternative operation
```

| Compared with A | K1 operation | K2 exact result | K3 exact pattern |
|---|---:|---:|---:|
| A | same | same | same |
| B | same | same | different |
| C | different | same | different |

`B` and `C` are counterfactual examples, not additional events in the first activation. They show K1 and K2 are not equivalent in this model: the same result need not imply the same operation. K3 as written is only exact structural equality. A broader pattern kind must say which differences it ignores; the table does not establish that every comparison criterion should become a system kind.

### Kind identity and generality

Two open paths: use the selected form itself as a reference (`kind₁(T)=operation(T)`), or establish a separate identity (`κ₁=kind-from-operation(mark)`). The second may support independent definitions and relations, but its extra construction needs justification. A proposed general `form_kind` must be unpacked into selection, equality or other comparison, identity, applicability and any resulting rule; it cannot be treated as a self-explanatory primitive.

K1, K2 and K3 may be compatible forms rather than mutually exclusive alternatives. The kind may be calculated as a view, recorded as a fact, cached, or a combination. None is selected yet.

## 5. Example: an hour has 60 minutes

This is an **illustrative conventional unit relation**, not a claim that wall-clock hours cannot behave differently at timezone transitions, nor a derivation from the mark. Define two unit identities and a conversion relation:

```text
minute and hour: units of duration
1 hour = 60 minutes
minutes = hours × 60
hours   = minutes ÷ 60
```

For `h=2`, the calculation gives `2×60=120` minutes. The value `60` is a stipulated conversion relationship, not the quantity of a specific event and not derived from Stream's first mark. A particular lesson lasting 2 hours would be an instance-level fact; `1 hour=60 minutes` is a reusable relationship between units. Timezone display, calendars and wall-clock adjustments are separate matters.

This illustrates how a kind or unit can be useful through related information: a duration kind, an hour unit, a minute unit, the conversion rule, and an instance's measured duration. Whether those are `is`, `to`, or other Stream acts, and which are stored or derived, is an unresolved mapping. A record can be counted or have sizes/measurements; resource is not a synonym for “anything with a unit.” Conservation and availability are separate applicable laws.

## 6. The known finite coordinate model

The labs develop an internally coherent progression through 64 and then a self/other distinction toward 128; the derivation's assumptions and semantic coverage are under review, not erased. In the existing seven-bit coordinate model:

```text
c = 64F + 32S + 16M + 8O + 2R + D
F,S,M,O,D ∈ {0,1}; R ∈ {0,1,2,3}
```

Bit weights are positional. `O` has weight 8 because it occupies bit 3: with the remaining fields fixed, the two O choices differ by 8. This is distinct from `F`, the frame/world bit of weight 64. There are `2×2×2×2×4×2=128` addresses; address uniqueness does not by itself prove 128 independently meaningful behaviors.

The tested link moves are `μ(c)=c XOR 1`, `ν(c)=c XOR 8`, `σ(c)=c AND NOT 16`. On the supplied finite domain, the tests yield eight maps and 768 distinct source/destination pairs. These moves preserve F, S and R, so the image from c=0 alone cannot reach c=2. That is a reachability observation about this link model; it does not mean all independent acts must be continuations. How an earlier abstract monoid through the unfolding constructs the position space remains a central open bridge.

Muse's O probe reports 64 act/phase cells with consequences, while covering 16 of 64 coordinate self/other pairs. The remaining 48 are a specific test obligation; the first 64's already developed structure should not be dismissed.

## 7. Header and Braille

The existing position is seven bits and phase adds two: `7+2=9` bits, or `128×4=512` position/phase combinations. The direction lab's two-byte layout separates **what** `[change | c:7]` and **shape** `[extended | opens | closes | roles:4 | estimate]`; the time delta is additional. The example bytes `22` and `126` map to Braille patterns `⠖⡾` using U+2800 + byte value. This is a view mapping, not proof that the future kernel must use it. Two Unicode Braille characters normally take six bytes in UTF-8, even though they depict two underlying byte values. The tested reader's 30-bit / five-symbol T1 form is a separate representation.

## 8. Views, storage and readiness

Structure, Register, Books and Authority are potential projections of initial and later acts. They do not each require a separate file. For an ordered log and fixed applicable rules:

```text
state₀ = specified starting condition
stateₙ₊₁ = apply(stateₙ, entryₙ₊₁)
view = projection(stateₙ)
```

If cached views are saved, recovery must identify the matching log prefix, rules and inputs; the cache does not create the fact it depicts. First activation has no earlier log to replay. A process-local calculation becomes replayable only if it is reproducible from the specified seed and inputs, or enough of it is recorded. The exact bridge from initial computations to acts is open.

`ready` is not yet a defined predicate. It must eventually name what information, rule version, state and durable data—if any—are necessary for a first arbitrary entry to be parsed, checked, applied or refused, and retained.

## 9. Path and evidence management

Use stable path IDs and separate decision area, approach, prerequisites, compatibility, owner review status, evidence status, formulas and open tests. Suggested, under investigation, approved for comparison, selected within a stated scope, rejected and superseded are distinct review states. Parallel approved-for-comparison paths are allowed; no approval is implied by recording an option. “Candidate interpretation” describes meaning; “path” describes an approach or sequence.

Current focal paths in the workbook: P-001 result as first referent; P-002 occurrence as first referent; P-003 one transition with related aspects; P-004/005 possible kind mechanisms; P-006/007 first-value routes. P-003 is a working exploration, not a final rejection of the others. The branch-specific evidence is in `stream-init-ledger.ods`, `Path register` and `Questions and evidence`.

## 10. Expression and cumulative bucket paths — update 2026-12-04

The owner proposed that an evolving expression or “bucket” might pass only the results and relationships needed by the next operation, perhaps avoiding a separate log or persistent history during initialization. This is a working inquiry, not a claim of memory-free computation or guaranteed privacy. A running process requires working physical state; a result may leak information, and operating systems or other observers may retain traces.

### Expression alternatives

`E₁ = mark(S₀)` may be an inspectable application expression, while `evaluate(E₁)=S₁` is its result. Three compatible research paths: P-EX1 executes the first rule then describes or reconstructs the application if needed; P-EX2 constructs an inspectable expression and evaluates it; P-EX3 treats expression/application and result as aspects of one transition and leaves access/reconstruction open. An expression can describe a possible application without proving it occurred. Rewriting `mark(mark(S₀))` to `mark(S₀)` may preserve value while discarding evidence of a second syntactic application; actual occurrence identity is separate.

### Bucket alternatives and information boundaries

Let `d₁ = different(S₀,S₁)`. Under a specified interpretation and available rules, explore:

| Bucket | Carries | Can recover / limitation |
|---|---|---|
| A: `S₁` | Current result | Enough for a current-result inquiry; not generally enough to determine prior value or operation. |
| B: `(S₁,d₁)` | Result and a computed difference | Answers a chosen same/different question. Previous value is reconstructible only with further assumptions, such as this exact binary domain. |
| C: `(mark(S₀),S₁)` | Inspectable application and result | Can expose operation and input if representation supports inspection; expression alone need not prove execution. |
| D: `(S₁,operation-ID)` | Result and selected operation distinction | Can identify an operation only under an available mapping and sufficient encoding. It does not by itself prove execution or carry the prior value. |

Repeated steps can be written as `Bₙ₊₁ = step(Bₙ, operation)`. This is a fold-like recurrence and does not inherently require a log. Seed-defined rules must still be available, and backward reconstruction works only to the extent that the passed representation and rules preserve enough information. Result-only is a possible deliberate information boundary, not a confidentiality guarantee.

### Binary worked slice

For the intentionally limited candidate `s∈{0,1}`, `mark(0)=1`, `mark(1)=1`, and `d = before XOR after`:

```text
step 1: before 0 → after 1; d=1; bucket=(1,1)
step 2: before 1 → after 1; d=0; bucket=(1,0)
```

Within this binary model, `before = after XOR d`. This recovers only the immediately previous value when the reference and meanings are known; it does not recover arbitrary history. `d=0` means a comparison found equality, not that the comparison lacked a prior value. A completed idempotent act can have `d=0`; operation completion and state difference must remain distinct.

## 11. Reference, crossing and first membership

At `S₀=0 → S₁=1 → S₂=0`, `different(S₁,S₂)=1` while `different(S₀,S₂)=0`. A common comparison function can serve previous, initial or passed references, but each reference-selection path needs the reference to be available, reproducible or carried. Equal values at different sequence positions do not make those occurrences identical. At the first step, previous and initial happen to refer to `S₀`; at the second they can diverge.

The owner observed that the two orientations of one boundary may themselves express the mark. Candidate:

```text
one distinction: 0 | 1
candidate crossing: X(0)=1; X(1)=0; X(X(x))=x
orientations: 0→1 and 1→0
```

A difference bit alone is symmetric and does not distinguish these orientations. An ordered pair or, conditionally in the two-state model, `(after,difference)` preserves/reconstructs the immediately prior value. A transition form does not itself prove a crossing actually occurred.

Reference alternatives: M-1 mark supplies distinction and a later selection chooses a side; M-2 mark supplies a distinguished side; M-3 first crossing's destination supplies a reference. M-3a holds the first destination fixed; M-3b resets to the latest destination. They can agree on a test while requiring different information and may diverge later; none is selected. If the reference is always defined as the current destination, testing it against itself returns true and may be uninformative.

For a small **candidate membership** witness, choose the marked reference `B={1}`, first result `s₁=1`, and `in(x,B)=[x∈B]`. Then `in(s₁,B)=1`; if a later crossing yields `s₂=0` while B remains fixed, `in(s₂,B)=0`. With B={1} on the two-value domain the predicate is numerically `in(x,B)=x`; with B={0}, it is `1−x`. This works only under the chosen binary model, selected reference and comparison; it does not prove a general object-inside-boundary or nested-containment implementation. A false membership result is not the same as an unavailable or undefined reference.

The candidate `evaluate(P(M,M),context)=in(s₁,B)` needs a role rule for each occurrence of M, access to B and s₁, and membership semantics. A static `P(M,M)` does not on its own determine changing answers without context or an evolving form. The earlier finite probe maps this form to `in` by a candidate interpretation; the exact bridge is open.

## 12. Direction, assertion, call and combine

The repo's `docs/creation/process/seed-workbook.md` and `probes/finite_seed_enumerator.py` construct syntax with M (mark), X (cross), C (call), P (ordered product), using `X(X(x))=x` and `C(C(x))=C(x)`. They form `M,C(M)` in an assertion role and `M,X(M)` in a direction role, yielding four products and eight crossed/uncrossed normal forms under the limited rewrite rules. The model's expression distinction does not by itself establish semantic negation, directional meanings, a unique mapping to relations, or that syntactically different terms are always behaviorally different in every model.

Our two-value candidate `M↦0; X(0)=1, X(1)=0; C(0)=1, C(1)=1` has `C(M)=X(M)=1` as evaluated values, though X and C have different repeat behavior. Their syntax can differ while values coincide. Ordered roles can preserve a distinction that a bare value alone does not. Another idempotent call, the identity `C(x)=x`, makes `C(M)=M`; thus idempotence alone does not prove two assertion values.

Combine has at least two open readings: COM-1 holds direction and called result of one actual crossing together; COM-2 constructs a possible product of two direction forms and two assertion forms. A product's four possible cells do not imply four acts have occurred, nor that the axes are independent under every interpretation. For example if assertion means only “the actual destination of this crossing,” it is linked to direction in the two-side crossing model.

An exploratory witness selects assertion value `a∈{0,1}` and crossing start/direction value `d∈{0,1}`, with `after=1−d`, `match=[a=after]=a XOR d`. The four input pairs produce four `(after,match)` output pairs, with inverse `d=1−after`, `a=match XOR d`. This is a bijection **conditional on the supplied roles and rules**, not a derivation of in/is/may/to. Match=0 is not automatically refusal; the rule for assertion and acceptance is open.

Call can be investigated as report (read a side), assert (express a proposition), or check (compare proposition and side). The unary equation `C(C(x))=C(x)` only applies when the output of C is a valid input to C. For example, if C takes a mark and returns a predicate, `C(C(M))` requires an additional defined typing/lifting rule. Idempotent resulting state does not erase distinct recorded occurrences.

## 13. First property from the mark — current frontier

Candidate fixed reference `B={1}` gives the property test `k_M(x)=[x∈B]`, so `k_M(0)=0`, `k_M(1)=1`, `k_M(s₁)=1`. One proposed bridge is `C(M)=k_M`; this makes call return a reusable test rather than merely the number 1. It assumes M supplies a recognizable reference and that a rule can form/access the test. The typing of repeated C is open.

In this tiny case, `in(x,B)=k_M(x)` and `is(x,k_M,1)=[k_M(x)=1]` give equal boolean results for x=0,1. That demonstrates shared calculation in the chosen example, not the general equivalence of Stream's `in` and `is` or the creation of a durable assertion. A hypothetical different property can yield a different is-result while B remains fixed. Record/resource classes, units, quantities and applicable laws remain distinct concepts: the mark-derived predicate has not yet been shown to be the first kind, a property of a kind, or merely an operation used to recognize one.

Current next step: compare these three possible roles for **the same** `k_M` rule—(K-PROP1) the kind identity; (K-PROP2) a property belonging to an already identifiable kind; (K-PROP3) an operation recognizing instances of a kind. For each, identify what exists first, the rule's inputs/output, what the next operation can do, whether a separate identity or registry is required, and a counterexample. Keep owner direction of one unit of kind and the first `is`, without declaring the path solved.

## Sources and continuation

- Local lab: `https://github.com/babbworks/stream/tree/lab/launch-vectors-muse/labs/2026-11-30-primitives-verbs-lineage-muse/notes/primitives-and-first-four.md`.
- Earlier finite seed: `https://github.com/babbworks/stream/tree/main/docs/creation/process/seed-workbook.md`, `2026-11-27-finite-seed-model.md`, and `probes/finite_seed_enumerator.py`.
- Local design: `https://github.com/babbworks/stream/tree/main/design/stream/relations-and-matrix.md`.
- Local two-byte and Braille study: `https://github.com/babbworks/stream/tree/main/labs/2026-11-30-v0-1b-direction-claude/files/docs/labs/v01b-direction/glyph-sets.md` and `master-design-note.md`.
- Muse branch `origin/lab/launch-vectors-muse` at `0123a81`: `notes/owner-direction-batch1-006.md`, `unfoldment-workshop-answers-001.md`, `monoid-steps-laws-128-001.md`, `derive-function-o-64pair-results-001.md`.
- Research index: `../artifacts/stream-research-register.ods`; Lamport's book in [the author’s website](https://lamport.azurewebsites.net/tla/book.html).

Continue from section 13. The hour/minute relationship remains a later example; do not import its 60 into the seed.
