# A-068 — Sign/substance source fork

## Question

What typed source determines S in the role-derived/Architecture B candidate, and can that rule support the missing F/S coordinate witnesses without importing a verb lookup?

## Source chronology

1. The archived `derive-function-b-001.md` is explicitly a **draft probe spec, not decided**. It defines S from an effect class keyed by fact-kind/act, rather than entity kind. Its rationale is that entity-kind presence does not classify what an act does; it expects the act definition to say representation versus conserved effect.
2. The associated B results distinguish strict, H-prime, and ceiling runs: strict (no act table) gives 0/75 fully correct; H-prime, which replicates the prior entity-kind table, gives 6/75; and the verb-keyed ceiling gives 15/75 but is not honest evidence for B because it keys values from verb names. C2 makes the distinction concrete: an ACT on a conserved unit with `kind=unit` is expected substance; the H-prime entity-kind table returns sign on that case.
3. `owner-direction-batch1-004.md` records an owner **leaning** toward B, with S described as “kind has a conserved unit → substance.” `owner-direction-batch1-005.md` is a forward-design direction after the probe: S should come from the entry's `k` plus its Register kind definition, not an act table. It describes the kind as the honest source and R as the four-operation act. The same note leaves the derive function and B open; it is not a spec adoption.

These are not interchangeable lookup contracts. A property attached to an entity/value kind and an effect class attached to an act can be correlated in a fixture but disagree on a counterexample. The later owner direction points toward the kind-definition candidate, but the record remains a leaning/forward design pending a precise predicate, key domain, and discriminating run. A relation-wise source crosswalk now shows why the entry field `k` cannot yet be treated as one uniform S input: the candidate fact signature has no `kind` role for IN, IS uses `k` as an observation predicate, MAY uses it in capability/transition typing, and TO uses kind and measure for quantity effects. This crosswalk is candidate/source comparison, not an adopted fact grammar. The kind-definition proposal is therefore a candidate to test relation by relation; the current sources support its relevance most directly for conserved TO effects, not as a total S function for all four relations.

## Candidate rules and discriminators

``experiments/context_probe/sign_substance_source_fork.csv` makes the rule keys and test cases explicit; `experiments/context_probe/sign_substance_relation_crosswalk.csv` maps candidate `kind` roles and S limits by relation. The highest-value pair is:

- **Same R/act, different k definitions:** if one kind denotes a conserved quantity and another denotes a representation, does S follow k or remain fixed by the act effect class?
- **Same k, different acts:** does a single kind retain one S classification, or can separate acts over it be sign and substance?

The old B probe does not decide these: H-prime tests an entity-kind effect-class table, not the later “kind has a conserved unit” predicate; strict B tests the absence of the proposed act table; the ceiling uses verb-keyed values. The note's C2 is a falsifier for kind-field-presence shortcuts, but it does not alone falsify a well-defined `has_conserved_unit(k)` property.

## Constraints for the missing step-9 grid

The 48 uncovered `(F,S,M,R,D)` pairs require valid typed inputs. A kind-derived S rule needs a relation-specific definition of which operand/schema role `k` denotes, whether it has any S-bearing property, whether each R admits both S classes, and what absent/unknown definitions mean. The current candidate role signatures differ by R, so requiring a `k` value uniformly would itself be an ungrounded design choice. Under act-effect S, an explicit versioned act-class definition is needed, and its relationship to the four R operations must be specified without a hidden verb-name lookup. Until a candidate defines these inputs, the grid records missing witnesses; coordinate arithmetic cannot create semantic inhabitants.

For either rule, the minimum discriminator should hold anchor/F, M, R, D, O side, and phase fixed while varying only the relevant S source; then hold the S source fixed while varying act/class. Compare derived S and an independently defined operation/evidence consequence. A conclusion that S differs only because the fixture changes the verb label or writes a different S bit is circular.

## Decision and limits

Retain `k`'s kind definition as a later owner-directed research candidate, but require relation-specific semantics before treating it as an S input; current evidence most directly supports kind/unit relevance for conserved TO effects. Keep it unselected and underspecified. Preserve act-effect-class as a competing draft model and H-prime as a historical control. Do not extend the 48-coordinate O probe until valid S witnesses and the separate consequence oracle are specified. No implementation, spec change, or final owner decision is made here.
