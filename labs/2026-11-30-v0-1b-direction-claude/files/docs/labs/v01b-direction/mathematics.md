# STREAM v0.1b: the mathematics

**Lab:** `2026-11-30-v0-1b-direction-claude` · **Date:** 2026-12-01 · **Status:** working draft. Sets out the formal model behind `master-design-note.md`. Proofs are sketches; making them complete is work package WP22 in `technical-work-plan.md`.

---

## 1. Notation

| Symbol | Meaning |
|---|---|
| B = {0, 1} | bits |
| ⊕, ∧, ¬ | XOR, AND, NOT on bit vectors |
| ⊥ | undefined (never set). Distinct from 0, ∅, and `w` (withdrawn). |
| e, eₙ | an entry; the entry at position n |
| Sₙ | the state after entries 1…n; S₀ is the initial state |
| H | SHA-256 |
| ‖ | byte concatenation |

---

## 2. The position space

### 2.1 Positions are 7-bit vectors

```
C = B⁷        c = 64F + 32S + 16M + 8O + 2R + D,   R = 2r₁ + r₀
bit i of c:   6:F  5:S  4:M  3:O  2:r₁  1:r₀  0:D
```

C is the 7-dimensional cube: 128 vertices; two positions are neighbours when they differ in one bit. Read as a vector space over GF(2) (the two-element field), ⊕ is vector addition.

### 2.2 Filters are subcubes

A filter fixes some bits: `(c ∧ m) = v` with mask m and value v (v ⊆ m). Fixing k bits selects a subcube of 2^(7−k) positions.

| Filter | m | v | Positions |
|---|---|---|---|
| all transfers (R = to) | 0000110 | 0000110 | 32 |
| all pending (M = 1) | 0010000 | 0010000 | 64 |
| pending transfers | 0010110 | 0010110 | 16 |
| all undos (D = 1) | 0000001 | 0000001 | 64 |
| world, resource | 1100000 | 1100000 | 32 |

- The intersection of two filters is a filter (combine masks; it is empty if they fix one bit to two values). So any conjunction of conditions on bits is one mask test.
- A union of filters is not a single filter in general. It needs a small set of masks, or a lookup table of 128 bits.
- **Testing one line against any filter costs one AND and one compare.**

### 2.3 Distances between related positions

| Relation | Bit change | Hamming distance |
|---|---|---|
| a line and its undo | bit 0 | 1 |
| a pending line and its outcome, same actor | bit 4 | 1 |
| a pending line and its outcome, counterparty | bits 4 and 3 | 2 |

---

### 2.4 Phase, and 512 against 128

*Iteration 4.* Phase is a second, separate space: P = B², read as (opens, closes).

| (opens, closes) | phase |
|---|---|
| (0, 0) | sample |
| (1, 0) | begin |
| (0, 1) | end |
| (1, 1) | instant |

Ordered by bits, P is a lattice with join ∨: `begin ∨ end = instant`, and sample is the bottom. The end of a begun act is `p ⊕ 11`.

- **C (128)** is what gets named: the verbs.
- **C × P (512)** is every way a line can be typed: each position in each of four aspects. As a query key it is a 9-bit value, and filters over it are still one AND.
- **Valid forms: all 512 in the kernel.** *(Iteration 5 corrected iteration 4, which marked 96 `may` forms invalid.)* The Stage A workbook may mark individual cells invalid; there is no blanket rule per relation.
- **Stored:** c in one byte and phase in a second byte with role presence (4) and estimate (1); the high bits of the two bytes carry the change and extended-follows flags (design note §1.3.1). 16 bits plus a 12-bit time delta = 28 bits, against v0.1's 30. The 9-bit (c, phase) value is never stored as one field.
- μ, ν, σ act on C only; phase is unchanged by them.

## 3. The three operations and their monoid

```
μ(c) = c ⊕ 0000001     (flip D)       undo
ν(c) = c ⊕ 0001000     (flip O)       the other side's record
σ(c) = c ∧ ¬0010000    (clear M)      settle
```

- μ and ν are translations of the cube: bijections, each its own inverse.
- σ is a linear projection over GF(2): σ(a ⊕ b) = σ(a) ⊕ σ(b), and σ∘σ = σ. It is not invertible: it merges each pending position with its fact twin.
- Each acts on a different bit, so all three commute.

**Presentation:**
```
⟨ μ, ν, σ  |  μ² = 1,  ν² = 1,  σ² = σ,  μν = νμ,  μσ = σμ,  νσ = σν ⟩
```

**Elements:** {1, μ, ν, μν} × {1, σ}, eight in all. These are distinct: σ ≠ 1 because it changes every position with M = 1. The monoid is the direct product of the Klein four-group {1, μ, ν, μν} and the two-element semilattice {1, σ}.

**Consequence:** every legal link between two lines (undo, settle, counterparty settle, and their combinations) is one of eight maps, each computed with at most two bit operations. The start-up self-check (note §11, 0.3) verifies the six defining relations on all 128 positions: 768 comparisons.

**Parallel with Laws of Form:** μ and ν are involutions, like crossing (cross twice = return). σ is idempotent, like calling (call twice = once). This is a structural parallel; nothing here derives the kernel from those axioms.

---

### 3.1 Reading the monoid in plain terms

*Iteration 6.* Each element is a way one line may point back at another to continue the same act:

| Element (u, v, s) | Link | Example |
|---|---|---|
| 1 = (0,0,0) | same act, same side | an end and its begin |
| μ = (1,0,0) | undo | SEND 6 → REVERSE 7 |
| ν = (0,1,0) | the other party's record of the same act | ATTEST 10 ↔ DECLARE 2 |
| μν = (1,1,0) | the other party undoes it | DECLARE 2 → DISPUTE 11 |
| σ = (0,0,1) | I settle my pending line | HOLD 22 → SEND 6 |
| σν = (0,1,1) | the other party settles my pending line | REQUEST 20 → GRANT 12 |
| σμ, σμν | a pending line answered by an undo | legal, rare |

Combining: undo and view by XOR, settle by OR. The monoid is the direct product of the Klein four-group {1, μ, ν, μν} (reversible moves, like crossing) and the semilattice {1, σ} (an idempotent move, like calling).

**Citation check.** For b citing a as a continuation, with d = c_a ⊕ c_b: legal iff (d ∧ ¬0011001) = 0, and if bit 16 is in d then a is pending and b committed. F, S and R can't change across a continuation.

### 3.2 Evidence links: a second, different structure

*Iteration 6.* Links between *different* acts (records, actuates, anticipates, realises, senses, under: design note §3.7) don't form a monoid of moves:

- **They don't commute.** Sensing after acting and acting after sensing can lead to different states (note 19 §9).
- **They are many-to-many.** A web of support (a directed acyclic graph over positions), not a chain of continuations.
- **They are reusable**, except where a kind says otherwise (`records` once per book, `actuates` once per intent).
- **Each has a bit constraint, not a bit move.** For example, `records` requires F(a) = 1, F(b) = 0, same R and S.

**Why not extend the monoid.** Adding φ (flip F) gives (Z₂)³ × {1, σ}, 16 elements. Anticipation needs τ (set M), making M's part {1, σ, τ} and the whole 24. `under` would need moves on R. Each addition weakens the legality check, and every element of a commutative monoid commutes, which crossings don't. φ remains useful as a **filter**: the drift pair of a position c is c ⊕ 64.

## 4. Stored and derived bits

### 4.1 The derivation functions

Let E be the set of entries and 𝒮 the set of states.

```
F : E → B                F(e) = [ source ∈ roles(e) ]
S : E × 𝒮 → B           S(e, s) = [ class_s(kind_s(affected(e))) = resource ]
O : E × 𝒮 → B           O(e, s) = [ owner_s(affected(e)) ≠ actor(e) ]
c(e, s) = 64F(e) + 32S(e,s) + 16M(e) + 8O(e,s) + 2R(e) + D(e)
```

`s` here is the state before e, plus e's own births (§7).

### 4.2 What "derived" means, precisely

Given the line and the state, F, S and O carry no further information: H(F, S, O | e, s) = 0. Storing them adds nothing a reader with the state doesn't already have. Storing them anyway turns them into a check: stored = derived, or refuse. **That is the default from iteration 3** (7 bits checked), because it keeps filtering on every bit possible from the header alone (§2.2) without any state.

### 4.3 Why the earlier attempt could not work

With F, S, O fixed per verb, the map from stored bits to context was not a function: two lines with equal stored bits needed different context (lemma L1). That is a pigeonhole failure: 16 stored type cells (R, D, M) cannot name 86 distinct named positions without more information. Under v0.1b the extra information is the line's roles and the state, and the map becomes a function by construction.

### 4.4 Totality

The derivation is total on admitted lines when:
1. every kind has a class (guaranteed: seed kinds are classed; a new kind's class is fixed at birth);
2. every affected object has an owner (guaranteed: births assign one);
3. `affected(e)` names a role that is present, or the line is refused (an absence code on the affected role, other than "not-applicable", is a refusal).

---

## 5. State algebra

The state is a product: `S = Struct × Reg × Auth × Books × Open × Sym`. Each part has its own algebra, and that algebra decides how fast it can be read.

### 5.1 Books: an abelian group

Index books by pairs (book, unit). A frame transfer t = (f, g, q, u) is the vector

```
δₜ ∈ ℤ^(Books×Units),   δₜ[f, u] = −q,   δₜ[g, u] = +q,   0 elsewhere
```

(Quantities are integers at the unit's declared scale.)

- **Zero sum:** Σ_b δₜ[b, u] = 0 for every u. So δₜ lies in the subgroup Z₀ of vectors that sum to zero per unit.
- **Closure:** Z₀ is closed under addition and negation.
- **Conservation (theorem):** the balance vector after n entries, β = Σ δₜ over accepted frame transfers, lies in Z₀. Proof: induction on n; β₀ = 0 ∈ Z₀; each step adds an element of Z₀.
- **Reversal is the inverse:** δ_{μ(t)} = −δₜ.
- **Order doesn't matter for sums:** addition is commutative, so the balance after any set of transfers is independent of their order. Per-segment sums combine in any grouping.

**Holds.** A reservation vector ρ ≥ 0 sits beside β:
```
hold(f, q):          ρ[f] += q
post(hold):          ρ[f] −= q;  β += δ
void / timeout:      ρ[f] −= q
available = β − ρ
```

**The one ordered check.** For books that are neither issuer nor `outside`: available ≥ 0 after every line. The set {x ≥ 0} is not a subgroup (it isn't closed under negation), so this check depends on order and runs line by line. It is the only Books check that does.

**Balances at any position.** Keep a Fenwick tree (binary indexed tree) per (book, unit) over positions: update O(log n), prefix sum O(log n). Or keep per-segment totals: O(number of segments) + O(segment).

### 5.2 Register and membership: last-writer-wins maps

A Register update is a one-key map {k ↦ v}. Define override: (a ⊳ b)(k) = b(k) if k ∈ dom(b), otherwise a(k).

- ⊳ is **associative**: (a ⊳ b) ⊳ c = a ⊳ (b ⊳ c). The empty map is its identity. So (maps, ⊳) is a monoid.
- ⊳ is **not commutative**: later writes win.
- Consequence: per-segment summaries (the map of last writes in a segment) combine in a tree, and the Register at any position = checkpoint ⊳ (replay of at most one segment).

**Value domain:** V⊥ = V ∪ {⊥, w}. ⊥ is "key absent" and is never written; w (withdrawn) is a written value that overrides. So "never set" and "removed" stay distinct.

**Membership:** per (member, boundary), a state in {⊥, in, out} under the same override monoid. A resource adds a constraint: at most one boundary with state `in` per member. Like non-negativity, this is checked line by line.

### 5.3 Authority: base facts and a least fixed point

Base facts are grants, each live or revoked, held in an override map by grant id. Authority is a derived relation:

```
can(x, a)    ⇐  root(x)
can(x, a)    ⇐  grant(y, x, g) ∧ covers(g, a) ∧ held(y, g)
held(y, g)   ⇐  root(y)
held(y, g)   ⇐  grant(z, y, g′) ∧ g ⪯ g′ ∧ held(z, g′)
```

`covers(g, a)` holds when the act a (its position, object and time) falls within g's actions, scope and validity. `held(y, g)` says y holds at least g, so y may grant it.

**The order ⪯ on permissions:** g ⪯ g′ when actions ⊆, scope ⊆, validity ⊆, and depth strictly less. It is a partial order (a product of subset orders and the order on ℕ). Depth strictly decreases along a delegation chain, so every chain has length at most the root depth. That bounds every walk.

**Fixed point.** The immediate-consequence operator T of the rules is monotone on sets of facts within each stratum. By the Knaster–Tarski theorem it has a least fixed point, reached by iterating T from ∅. On a finite domain that takes at most |facts| iterations. With stratified negation (§6), strata are computed in order, each reaching its own least fixed point.

**Cost.** Evaluating the full closure per query is what makes Reader A expensive (294 rule applications per `can` query in the discriminator). Goal-directed evaluation (the magic-sets transformation, or tabling) computes only facts relevant to the query: O(V + E) for reachability, about the cost of Reader B's walk, with A's semantics (branching delegation included).

**Incremental upkeep.** Adding grants: semi-naive evaluation (only new consequences). Revoking: delete-and-rederive (DRed) or counting, because removing a base fact can remove derived facts that had other support.

### 5.4 Open items: a use-once set

Open is a set of positions. Establishing or opening a pending item inserts; undoing, settling or closing deletes. **Use-once invariant:** each element is deleted at most once. A second consumption finds the element absent and is refused. This is the same structure as unspent outputs in a UTXO ledger.

### 5.5 The four effect laws

*Iteration 3.* Each relation is the effect of one operation, and each operation satisfies one law. These are the algebraic facts of §5.1–5.4 restated as the defining property of each relation:

| Relation | Operation | Law | Algebraic statement |
|---|---|---|---|
| in | enclose | transitive, irreflexive | containment is a strict partial order on live memberships |
| is | call | idempotent | {k ↦ v} ⊳ {k ↦ v} = {k ↦ v} |
| to | cross | involution, zero sum | δ_{μ(t)} = −δₜ; Σ_b δₜ[b, u] = 0 |
| may | self-application | least fixed point | Auth = lfp(T); every derivation ends at a root |

**The 2×2 as properties.** in and may build relations whose chains compose (transitive closure). is and to attach values to keys that fold (override, sum). in and is relate a thing to its place or value; may and to relate two parties. So the grid is: {closure, fold} × {one thing, two parties}.

**Self-check.** At start-up and in conformance, each law is tested on a fixed sample state: set twice = set once; post then reverse = no change, and legs sum to zero; enclose a in b and b in c implies a in c, never a in a; the authority closure equals one more application of the rules to itself, and every chain ends at a root.

**Partitions.** The state is split by F into authoritative (frame) and observed (world) parts with the same structure. Guards read the authoritative part. Drift for a property p of x is the pair (authoritative(x, p), observed(x, p)) when they differ.

### 5.6 The fold

```
step : 𝒮 × E → 𝒮 × Result
Sₙ = π₁(step(Sₙ₋₁, eₙ))
```

`step` is total: it returns either an accepted state change or a refusal receipt (which also advances n). The log acts on states as a sequence; it is not a group action, because guards make some lines inapplicable in some states.

---

## 6. Logic of the seed language

- **Positive rules** with every variable bound and no `fresh` inside rules: least-fixed-point semantics; polynomial in the size of the data; always terminates.
- **v0.1b adds stratified negation** over each entry's own finite set of roles (needed for F = "no source role") and the built-in ≠ (needed for O). Stratified programs have a unique perfect model and still terminate.
- **Time-indexed facts:** ownership and class are read "as of position n". Either the closure is evaluated over Sₙ₋₁ (the proposed pipeline), or position is an explicit argument of every predicate.
- **Step limits:** each evaluation runs under a fixed budget. Exceeding it is a refusal, so no line can stall the reader.

---

## 7. Births and the symbol table

- **Ids are birth ordinals:** the k-th name ever born gets id k. The map name → id is injective, and only grows.
- **Resolution:** one hash of the canonical name and one probe: expected O(1). A miss is a birth.
- **Provisional births:** for line e, s⁺ = s ⊕ births(e, s). If e is refused, s⁺ is discarded. So births happen exactly for accepted lines.
- **Counts:** the number of things of each kind is a counter updated at birth.
- **Large tables:** with a Bloom filter of m bits, k hash functions and n names, the false-positive rate is about (1 − e^(−kn/m))^k. At m/n = 10 and k = 7 it is about 0.8%. There are no false negatives, so "the filter says absent" means "definitely new": a birth with no disk read. Only false positives cost a lookup.

---

## 8. Kind traits

A kind's traits form a bitset T ∈ B⁹ (note §7.4). At each accepted line, T ← T ∨ t(e), where t(e) is the trait bits the line exercises.

- T only grows. Traits form the lattice (B⁹, ⊆), and the update is a join.
- A class of kinds (book, place, item, principal…) is a mask pattern on T. Testing it is one AND.
- A conflict is a forbidden pair of bits (for example a resource placed in two boundaries at once). Detecting it is one AND against a conflict mask.

---

## 9. The hash chain

```
seg_hashₖ = H(bytes of segment k before its seal line)
hₖ        = H( hex(hₖ₋₁) ‖ hex(seg_hashₖ) ),    h₀ = 0²⁵⁶
```

Changing any byte of segment k changes seg_hashₖ (unless an attacker finds a SHA-256 collision), and so changes hₖ and every later h. Verification recomputes every segment hash: O(total bytes).

A checkpoint at seal k records hₖ and a root hash of the state. Because the state is a deterministic function of the prefix, anyone who replays segment k from checkpoint k−1 can confirm checkpoint k.

---

## 10. Header arithmetic

The v0.1 short header is 30 bits (five 6-bit characters).

The default from iteration 3 is the 7-bit checked form.

| Type encoding | Type bits | Freed | Time delta bits | Range (units) | At 1 s per unit |
|---|---|---|---|---|---|
| v0.1 (Position 7 + Phase 2 + Modality 1 + Direction 1) | 11 | 0 | 12 | 0–4,095 | about 68 minutes |
| v0.1b, 7 bits checked (c + phase) | 9 | 2 | 14 | 0–16,383 | about 4.5 hours |
| v0.1b, 6 bits (R, D, M, phase) | 6 | 5 | 17 | 0–131,071 | about 36 hours |
| v0.1b two-byte form (iteration 5): byte 1 change + c; byte 2 ext + phase + roles + estimate | 9 | 2 | 12 (or 14) | 0–4,095 (or 16,383) | 68 min (or 4.5 h) |

The freed bits could go elsewhere; giving them to the delta answers most of the X06 overflow question.

---

## 11. Proof obligations, with sketches

| # | Claim | Sketch |
|---|---|---|
| P1 | **Determinism:** two readers with the same kernel and log reach the same Sₙ | Induction on n. step reads only Sₙ₋₁ and eₙ, and uses no clock, randomness, floating point or hash-map order. |
| P2 | **Conservation** | §5.1. |
| P3 | **Use-once** | §5.4: deletion from a set succeeds once. |
| P4 | **Links are well-typed** | Every accepted undo has c = μ(c_t); every accepted settlement has c ∈ {σ(c_t), νσ(c_t)}; both are checked before the guards. |
| P5 | **Totality of derivation** | §4.4. |
| P6 | **Termination** | Closure: §5.3 and §6. Every other step is bounded by the line's size. |
| P7 | **Replay = submission** | The same function step runs in both cases (note §4). |
| P8 | **Packs can't grant authority** | Packs add conjuncts to guards and tighten policies. `can` reads only grant facts. Adding a conjunct can only turn an acceptance into a refusal. |
| P9 | **Bit laws** | Exhaustive check at start-up over all 128 positions (§3). |

---

## 12. Cost summary

| Operation | Cost | Why |
|---|---|---|
| filter a line on header bits | O(1) | §2.2: one AND, one compare |
| check a link (undo, settle) | O(1) | §3: one or two bit operations, one set lookup |
| check an evidence link | O(1) per link; O(k) for a forecast citing k facts | §3.2: one header lookup, one XOR and one AND, plus a used-set lookup for `records` and `actuates` |
| resolve or birth a name | O(1) expected | §7 |
| derive F, S, O | O(1) after resolution | §4 |
| guards other than authority | O(1) | lookups and compares |
| authority check | O(depth) on forests; O(V + E) worst case | §5.3 |
| balance at any position | O(log n) | §5.1 |
| Register at any position | O(one segment) from a checkpoint | §5.2 |
| verify the chain | O(total bytes) | §9 |
