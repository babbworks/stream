# First post-Genesis entry and readiness contract

## Scope

This source reconciliation follows the Handoff's first-entry readiness frontier beyond the existing Genesis lifecycle audit. It distinguishes the first working-log record from the first post-Genesis machine operation, the first domain definition, the first quantity transition, and the first application claim. These are separate readiness milestones.

## Source-derived prefix constraints

1. Proposed kernel plan 12 makes Segment 0 precede a working log and requires Genesis as the log's only first entry. Genesis establishes log identity/boundary, roots, clock, initial administration, and seed/policy versions. It lowers into IN/IS/MAY projections; its declared constructor shape has no explicit amount/unit field and does not list TO lowering.
2. Owner direction 006 focuses first kernel activation on the 1-unit-of-kind start. It says Genesis is followed by first `is` entries that define kind `kind` and kind `cross`; it also says the root book holds one unit of kind `cross`. The note explicitly leaves open whether this interpretation is the owner's intended meaning. Its consequences are not a ratified syntax or transition contract.
3. Workshop answer 001 Q1 records the owner's agreement that kind `kind` enters the Register at the first `is`, not Genesis. Its accompanying interpretation says the first `to` places the initial quantity from Genesis into a book. The document labels the elaboration as the author's thoughts, not adopted design.
4. Workshop answer 002 is explicitly not adopted. Its root-book interpretation says Genesis holds the first unit and the first `to` moves it out, while counts are computed from the Register. That differs from answer 001 on the first `to`'s role.
5. Candidate seed language 15's first ordinary creation action requires activated entity/boundary definitions; its first `assert_claim` requires “admissible references.” The existing protected-action transcript does not start with Genesis and never invokes `assert_claim`; the first-kind worksheet selects no identity/admissibility rule.

## Readiness finding

Only the outer order is stable across the examined candidates: a seed/reader must exist before a working-log Genesis; ordinary operations need a defined prefix-effective interpretation. The first post-Genesis accepted operation is not established as a complete contract. Kind-kind self-typing, kind-cross identity, initial quantity existence, root-book identity, root-to-administration mapping, and the first TO effect depend on unresolved choices. The sources contain both an IS-before-TO construction direction and different accounts of whether the first TO places the quantity into the root book or moves it out.

This is not merely a missing payload field. If Genesis creates or holds a conserved quantity, the contract needs a typed unit and initial accounting state before the Register entries that name/define them. If a later TO creates/places it, the source quantity and its valid kind must already exist without violating TO's conservation rule. If the seed supplies a primitive kind or initial condition, that seed stipulation and its identity must be explicit and cross-reader stable. No source examined chooses among these bootstrap contracts.

## Minimum candidate transcript, still open

The next reviewable transcript should state, for every prefix: active seed definitions K, domain state S, stable identity of kind/unit/book/root, authenticated actor and authority, accepted entry or refusal, and exact delta. At minimum it must cover:

- Genesis with its exact initial state and root-to-steward adapter;
- first definition of kind-kind and its type/signature without circular lookup;
- definition of kind-cross and whether it is a kind, unit, or both;
- initial quantity creation/holding and root-book identity;
- first TO under the selected source/target and conservation rule;
- one first application claim plus unknown/wrong-sort/inactive-reference refusals;
- replay of each prefix under the same selected seed.

These requirements form a discriminator, not an adopted sequence. Do not mark application readiness from a syntactic Genesis, from the v1 happy-path initializer, or from the addressed protected-action trace alone.

## Status and limits

Source-bounded analysis of plan 12, notes 15/16, archived owner direction 006, workshop answers 001/002, and current first-kind/readiness audits. Owner-direction and workshop material are preserved research, not spec adoption. No new initialization rule, root-book policy, kind identity, or quantity semantics is selected. The machine-readable step table is `experiments/context_probe/first_post_genesis_readiness.csv`.
