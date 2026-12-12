# Unit identity and opening quantity: prefix compatibility

## Question

Can a quantity be present at Genesis before its unit's first Register definition, and when is that prefix-valid versus a forward reference, deferred type, or sort error?

## Type and state distinction

A per-unit Books record needs at least `Balance(BookRef, UnitRef, Rational)`. Three facts are separate:

1. a **sort** exists in the reader/seed (the parser knows what a `UnitRef` is);
2. a particular **UnitRef identity** exists and is stable;
3. a domain **definition** for that unit is active in the Register at a historical prefix.

Having a later `IS` activate a descriptive definition does not necessarily imply that the UnitRef identity was created at that later position. A seed could, as an added rule, allocate the UnitRef first and let IS later bind its name/definition. Conversely, if the first IS creates the identity itself, a Genesis balance cannot silently refer to it before that IS under prefix-effective reading.

The quantity is separate too: an amount may be typed in Genesis, be an explicitly typed source account, be a seed balance handed into Genesis, be issued after a UnitRef becomes active, or remain an unresolved pending amount. “The mark creates 1” does not by itself establish which representation holds it.

## Compatibility cases

The machine-readable matrix is `experiments/context_probe/unit_identity_quantity_prefix_matrix.csv`. It tests nine narrow combinations rather than declaring one profile:

| Case | Unit identity/definition timing | Quantity timing | Prefix result |
|---|---|---|---|
| Seed UnitRef + Genesis balance | Sort and identity exist in K before Genesis; domain definition may be later | Typed root balance at Genesis | Coherent only with a canonical seed UnitRef, Genesis balance constructor, and fixed later binding |
| Seed UnitRef + later IS definition | Stable identity exists in K; definition activates in S later | Typed balance at Genesis | Potentially prefix-valid under explicit K/S bridging; no source currently establishes this bridge |
| Future IS creates UnitRef + Genesis balance | UnitRef absent until a later IS | Genesis claims that identity earlier | Invalid under historical-prefix rules unless a new forward-reference/deferred-validation rule is added |
| Pending amount + future unit assignment | Neither UnitRef nor unit definition exists at Genesis | Untyped amount at Genesis; later IS binds U | Not a per-unit balance; needs a stable placeholder and replay-safe assignment rule |
| Seed UnitRef + Genesis source account | Unit sort/identity available in K | Typed source account has 1 at Genesis | Can transfer conservatively if source is in the accounting boundary; otherwise explicit boundary-flow semantics are needed |
| Post-IS issue | First IS makes U active before issuance | Separate authorized event creates +1 | Acyclic and prefix-valid under a new issue/source rule; ordinary TO later preserves the issued total |
| KindRef used as UnitRef | Kind exists; Unit is a distinct sort | Balance indexed by KindRef | Sort error unless an explicit typed adapter/equality or revised TO signature is selected |
| Seed balance handoff | UnitRef and balance exist in seed state | Genesis commits seed balance into root Book | Conditional if source state, handoff, replay and no-duplication invariant are explicit |
| Internal TO from zero | Any valid U | No opening quantity | TO yields (-1,+1), total 0; cannot create net unit. Nonnegative refusal is separate from conservation. |

## Source-specific result

- Owner direction 004 corrects the prior Kind/Unit conflation: `kind` and `unit` are different levels, with candidate chain `kind → unit → UnitRef(cross)`. It leaves the exact genesis unit identity/member-vs-primitive question open.
- Owner direction 006 later says to start from “1 unit of kind” and its author-interpreted consequence reads `cross` as a kind. The interpretation is explicitly left for owner confirmation; it cannot be treated as a selected UnitRef mapping that supersedes direction 004.
- Workshop answer 001 says the mark creates amount 1 and the first IS supplies the unit name, while the first TO moves from Genesis/log boundary. This gives quantity timing without a stable UnitRef/source-account contract.
- Workshop answer 002 places `1 unit:cross` in a root Book at Genesis, then has the first TO move it out. This is a coherent transfer vector only if cross is valid at Genesis and the root balance is part of the initial state; the answer is explicitly not adopted.
- Plan 12 separates active interpretation knowledge K from domain state S and requires historical-prefix interpretation. Its Genesis signature lists no amount/unit field; its internal TO pairs postings and cannot change per-unit total. A seed-known UnitRef plus later Register activation is logically possible but remains an additional contract, not an existing rule.

## Decision

Do not infer that a later first IS can type an earlier Genesis balance. Keep identity availability, definition activation, and balance initialization as separate prefix conditions. The cleanest conditional type path is a seed-defined UnitRef identity with an explicit K-to-S binding at a later IS, but that path adds a seed primitive and Genesis constructor and is not source-selected. Keep post-IS issuance and seed handoff as alternatives; reject only the net-mint-by-internal-TO claim. Do not infer nonnegative account policy from the conservation equation.

## Validation and limits

Parsed all nine matrix rows for unique IDs and consistent columns, and reconciled the case labels with the vector audit and source models. This is a dependency/compatibility analysis, not an owner choice, type checker, executed replay, or normative definition. No tests were run.
