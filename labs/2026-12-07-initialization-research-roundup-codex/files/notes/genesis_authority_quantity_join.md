# A-096 — Join Genesis authority milestones to initial-quantity routes

## Question

Which A-092 UnitRef/quantity routes could supply the pre-state for a first ordinary Plan 12 TO when combined with the conditional Genesis-prefixed authority trace A-090? Does A-090's protected move already establish accounting readiness?

## Evidence and result

A-090 ends its semantic authority sequence at logical outcome L:18 (spent/stale refusal; its same-key retry adds no position). Its L:17 protected move consumes a membership occurrence and grant and emits a new parent relation. It is a topology/membership action, not the Plan 12 Books TO. The trace expressly includes no initial Book quantity or first-TO accounting.

Joined all nine A-092 prefix/quantity cases to that A-090 boundary in experiments/context_probe/genesis_authority_quantity_join.csv. The join keeps the seed-UnitRef/Genesis-balance route, later Unit definition route, future-created reference, pending amount, Genesis source account, post-IS issue, KindRef sort mismatch, seed handoff and zero-start TO separate. No route becomes source-selected or fully executable from the join. The four conditional typed routes (Genesis root-book balance, Genesis source account, post-IS issue, seed handoff) each need additional schema, source and authority rules; the remaining paths are prefix-invalid, untyped, sort-invalid, or insufficient to create net quantity.

## Considerations and decisions

1. A-090's G4 RootId adapter and bootstrap authority do not supply a UnitRef, initial amount, root Book, issue authority, or ordinary TO authorization.
2. A first accounting TO could be appended after A-090's L:18 prefix in a semantic candidate without shifting its existing positions. That placement alone does not make the Unit definition, TO rule, authority, source or balance prefix-valid. Inserting events earlier would require recalculating A-090 addresses as it already records.
3. Seed-known UnitRef plus later description is distinct from a UnitRef first created by a future IS. Only the former can potentially be named at Genesis under a K/S bridge; no such bridge has been selected.
4. A Genesis source account and a root-book opening balance differ in accounting boundary and TO operands. A seed handoff additionally needs once-only cross-boundary conservation.
5. Post-IS issuance can avoid a Genesis forward reference, but is a separate source/issue effect and cannot be represented as internal TO without violating the intended conservation account.
6. A membership move cannot be counted as a TO or as a source of conserved quantity merely because both are colloquially called “moves.”

**Decision:** Preserve A-090 as authority/claim/topology evidence and A-091/A-092 as separate quantity/type evidence. Use the row-level join as a dependency crosswalk only. Do not claim that any first-TO route is integrated, and do not select one.

## Validation and limits

Parsed nine unique unit-case rows and checked their IDs against unit_identity_quantity_prefix_matrix.csv. Verified A-090's L:17 effect is the membership/parent transition and L:18 is the refusal, and reconciled the zero-start total with A-091's exact vector. No tests or readers were run.

This is a conditional evidence join, not a complete Genesis-to-first-TO transcript, authority policy, or canonical replay. Stage D remains partial.
