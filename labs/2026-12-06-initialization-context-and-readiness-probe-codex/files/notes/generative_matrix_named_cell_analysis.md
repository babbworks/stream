# Review 19 named-cell examples against the O coverage grid

## Question

Do the concrete coordinate examples in generative matrix review 19 §8 add
typed witnesses for any of the 48 base coordinate pairs missing from the
archived O probe, and do they fit the current candidate operator signatures?

## Method and finding

Decoded the nine explicitly named hexadecimal cells in review 19 §8 using its
coordinate formula and relation order, then joined each `(F,S,M,R,D)` tuple to
the archived O-pair coverage table. The output is
`experiments/context_probe/generative_matrix_named_cells.csv`; its generator
is `experiments/context_probe/generative_matrix_named_cell_audit.py`.

Three named examples map to base pairs with no archived O-profile witness:

| Coordinate | Label | Candidate tuple | Review 19's interpretation | Principal open issue |
|---|---|---|---|---|
| `2E` | DRAW | `F0/S1/M0/O1/TO/D0` | Frame/substance/actual/other incoming effect | Could fit a strict conserved TO if endpoints, quantity, unit and boundary are typed; this is not specified as an executable event |
| `4F` | SEND | `F1/S0/M0/O1/TO/D1` | World/sign/actual/other outgoing effect | Message/artifact transfer is not established by Plan 12's account-to-account conserved TO; recipient, copy, delivery and receipt semantics are needed |
| `5E` | QUERY | `F1/S0/M1/O1/TO/D0` | World/sign/possible/other incoming effect | The possible information request is broader than strict conserved TO and needs respondent, request, fulfillment and outcome semantics |

The other six examples land on base pairs already represented in the archived
profile, but that does not validate these specific `OPEN`, `GRANT`, `PROPOSE`,
`PAY`, `INVOICE`, or `QUOTE` meanings. The archived O fixture supplies
different typed templates and consequences; coverage of an equal coordinate
tuple is not transfer of witness semantics to a new label.

## Contract tension exposed

Review 19 §3 describes TO broadly as evaluating a transition from `S` to
`S'`, then calls paired conserved-resource transfer a STREAM specialization.
Its §4 requires that specialization's exact units, paired effects and
boundary-accounting obligations. Plan 12 §4 directly gives TO an
account/counterpart/unit/quantity signature and balanced postings. SEND and
QUERY therefore expose a real scope fork: are the four relation families a
general generative basis whose specializations can include non-resource
transitions, or is this candidate TO specifically the conserved-transfer
operator? This audit does not select either reading.

F/S also remain independently underdetermined. For example, the three named
cells vary S or F from the archived TO template, but the labels alone do not
define role-level inference, operation admissibility, authority input, or an
independent O consequence. The kind-property versus act-effect-class fork
and relation-specific candidate signatures in A-068 still apply.

## Decision

Credit the three cells as **textual candidate interpretations** that make
specific F/S cross-products reviewable. Do not upgrade them to typed or
executed witnesses, add them to the O pass count, or infer that the other
missing pairs are invalid. The next rigorous discriminator needs (a) an
explicit scope for TO across the generative and codeable proposals, (b) a
relation-valid F/S derivation from available typed roles, and (c) matched
self/other cases with a separately specified consequence. Keep the full
128-position capability target visible; a restricted profile is a separate
owner decision, not an automatic response to missing cases.

## Evidence limits

This is static transcription and coordinate arithmetic over three named
examples plus the six other §8 entries. The generator validates decoding and
joins coverage status; it does not run a reader, infer semantic roles, or test
admissibility. Review 19 is itself a foundational proposal, not an adopted
specification.
