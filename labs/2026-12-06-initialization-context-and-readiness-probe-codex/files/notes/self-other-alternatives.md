# Self/other: role and anchor alternatives

## Source constraints

The initialization handoff calls self/other the next coordinate to study. The
candidate full position assigns it weight 8 in
`c = 64F + 32S + 16M + 8O + 2R + D`, but says the two choices must still be
supplied or derived. The generative-world-model review ties the distinction to
a named ownership/responsibility boundary and membership at the effective
prefix. It gives internal allocation versus exchange across declared parties
as a possible calculable consequence and flags multiple owners or unknown
membership as sources of ambiguity.

Those statements constrain candidate meanings but do not define the subject
whose relation to the boundary is encoded for every fact. The one-bit coordinate
cannot be derived rigorously until this role is explicit.

## Competing candidate functions

| Candidate | Proposed input | `self` case | `other` case | Main unresolved issue |
|---|---|---|---|---|
| Principal membership | A selected principal and a selected agency boundary at the entry's effective prefix | Principal is a member of the boundary | Principal is outside it | Which role supplies the principal: actor, subject, owner, or counterpart? |
| Effect locality | The effect's relevant endpoints and one selected responsibility/ownership boundary | Effect is wholly internal to the boundary | Effect crosses or is allocated outside it | Does an effect with both endpoints external count as other or remain unclassified? |
| Actor/recorder identity | Authenticated actor and recorder identities | Same identity | Different identities | This is attribution/provenance and can disagree with ownership or effect scope; source does not define it as O. |
| Subject/counterpart relation | Relation-specific subject and object against an explicit anchor | Subject is the anchor/self-side | Object or affected party is on the other side | Which family-specific operand is normative, especially for multi-party facts? |

These are hypotheses for comparison, not four accepted meanings. Direction
(`D`) already records polarity in some candidate relation contracts; `O` must
add an independent distinction rather than duplicate into/out-of or
plus/minus direction.

## Discriminating cases to test

1. **Ordinary self-action:** actor, recorder and affected principal are all
   members of one declared agency boundary. Candidates may all return self;
   this is a baseline, not a distinguishing proof.
2. **Delegated action:** actor is a member, recorder is the owner, and the
   effect affects a counterpart outside the boundary. Principal, actor/recorder
   and effect-locality readings can disagree.
3. **Internal transfer:** both endpoints are inside one agency boundary but
   the recorder is an external system. Effect-locality and actor/recorder
   readings diverge.
4. **External exchange:** one endpoint is inside and one outside. Test the
   declared boundary and preserve the transfer direction separately.
5. **External-to-external effect:** neither endpoint is in the selected
   boundary. The intended O value is not established by the current sources.
6. **Multiple owners/boundaries:** a principal is inside one boundary and
   outside another. Without an explicit anchor-selection rule, return
   ambiguous rather than selecting the most convenient boundary.
7. **Unknown or changing membership:** missing membership or a later change
   must be evaluated at the historical prefix that governs the fact. Missing
   history or unavailable definitions must not be replaced by current state.
8. **Non-transfer facts:** claims, permissions and memberships may have no
   obvious pair of effect endpoints. The O input role may need a distinct
   signature per relation family or an explicit “not applicable”/unknown rule.

## Decision before implementation

Do not choose among these functions by intuition or by the full matrix's
cardinality. The next evidence should include the intended role and anchor
definition, a relation-by-relation application table, and counterexamples
showing where candidate functions differ. If the owner/source cannot select a
total mapping, retain explicit O or an unresolved outcome in the reference
model and do not claim the compact stored representation is lossless.

## Later archived owner decision and probe coverage (A-067)

The later archived `o-rule-accepted-001.md` records an owner decision accepting
the per-act O-relevant-principal rule against the Genesis owner boundary as a
**working O function**, not a spec adoption. This supersedes the earlier
pre-implementation posture above for the selected working rule. It does not
prove the rule correct. The per-act rule selects the O-relevant party by
operation; TO uses whether its legs cross the boundary, and MAY uses the
beneficiary/holder.

The archived 64-pair test passed 64/64 cases in its `(R,D,M,phase)` construction
grid, but represented only 16 of the 64 `(F,S,M,R,D)` derivation coordinates.
The other 48 coordinates were not tested because the fixture tied F/S to R.
The result included 52 state/authority consequences and 12 weaker record-side
consequences. It used a root actor, authored the consequence rules in the same
probe effort, and did not independently establish all reader guards. Thus the
working O rule is the current direction; full bit-earning coverage, correctness,
and spec adoption remain open.

The separate B probe keeps F/S/O derived from roles as an owner **leaning**, not
a final decision: old-corpus results were 0/75 for strict B, 6/75 in the
H-prime control, and 15/75 in a verb-keyed ceiling. The ceiling's verb-keyed
tables make it unsuitable as proof of honest B. The owner's forward-design
response calls for rebuilding the corpus with the required roles/fields; that
redesign remains untested. See `notes/o_rule_and_coordinate_coverage_reconciliation.md`
and `experiments/context_probe/o_step9_coordinate_coverage.csv`.

## Coverage denominator correction (A-112)

The archived “64-pair” O test's 64 construction cases are `(R,D,M,phase)`;
the 64 base pairs whose O sides form the proposed 128-coordinate space are
`(F,S,M,R,D)`. It represents 16 of the latter; 48 have no archived witness.
The coordinate proposal allows restricted admissibility but requires an
inhabitant for every position if claiming all 128 as usable. Thus neither
“the O bit is proved for all 128” nor “the 48 pairs are invalid” follows from
the current test. The current research leaves the breadth target explicit:
either supply valid witnesses for the full 64 base pairs, or specify a
restricted admitted set and its invalid/unknown rules, then test O for that
set. See [the denominator audit](o_coordinate_denominator_audit.md) and
generated [64-pair crosswalk](../experiments/context_probe/o_coordinate_pair_denominators.csv).
