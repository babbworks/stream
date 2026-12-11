# Focus-family and position map: first pass

**Date:** 2026-12-11 · **Standing:** Exploratory mapping. No verb signature or focus ontology is adopted.

## What was computed

The seed source yields 128 position labels, including position 117 with no verb label. Each position decodes as `c = 64F + 32S + 16M + 8O + 2R + D`; `R` selects `in`, `is`, `may`, or `to`. Joining the nine user-facing focus families with those positions gives exactly 1,152 focus-position pairs. These are candidate intersections, not 1,152 supported actions.

The workbook at `design/focus-verb-map/focus-verb-map.xlsx` contains source CSV sheets:

- **Questions**: 12 unresolved questions for this mapping round.
- **Focus relations**: the 9 × 4 first-pass relation fit table, including candidate operand roles and reasons.
- **Positions**: every position, its current mnemonic verb and stem labels, and the six decoded coordinates.
- **Focus positions**: the 1,152 Cartesian pairs, relation-level candidate fit, candidate role, and per-position constraints.
- **Seed kind probes**: nine kernel replay outcomes with fixture and policy hashes.
- **Relation probes**: accepted and near-neighbor-refused traces for `is`, `in`, `may`, and `to` under sole-owner and two-root GENESIS setups.
- **Deep relation probes**: reported-source, boundary-authority, bounded delegation, and pending-transfer lifecycle traces under both setups.

The workbook is generated from the CSV files; rerun `python3 design/focus-verb-map/build_focus_matrix.py`, `python3 design/focus-verb-map/run_seed_kind_probe.py`, `python3 design/focus-verb-map/run_relation_probes.py`, `python3 design/focus-verb-map/run_deep_relation_probes.py`, then `mach sheets build design/focus-verb-map` after changing sources.

## What v0.1c settles technically

The exact relation slot signatures come from v0.1c §2.6: `in` has member, boundary, member kind, and location; `is` has bearer, property, value kind, and typed value; `may` has holder, governed target, action list, and optional limit; `to` has source book, destination book, unit, and positive quantity. The kernel derives F from `src`, S from the subject's fixed resource/record class, and O from actor ownership. Thus a focus-family button cannot choose F/S/O by itself. D=1 is an undo/continuation shape, and end-phase entries must cite a matching open begin. These conditions are repeated in the 1,152-row sheet so they remain visible beside each candidate.

The seed's English verb names are currently labels attached to positions. The v0.1c spec does not give each named verb its own argument signature. Therefore the current map assigns compatibility at the relation-family level and exposes the exact verb-position labels for further analysis; it does not claim, for example, that every `is` verb is supported by every `is` focus candidate.

## First-pass findings

The strongest early routes are `is` for claims, information, events, people, groups, machines, and things as typed assertions; `in` for membership/containment when the focus is paired with a boundary; and `may` for authority only when a principal holder, governed target, action list, and applicable limits are explicit. `to` is narrowly quantitative: a focus can participate as an endpoint only when it is actually a book/account, with a unit and positive quantity. It does not currently encode a machine reading, document transfer, or general purpose/telos.

Time appears across several mechanisms, not as one universal focus type: phase opens/closes an activity; anchors move the authority clock; grant validity windows constrain permission; `horizon` is required for `anticipates`; `to` remains quantitative. A “time span” menu choice therefore needs a specified fact shape before it can be mapped to a dedicated identity.

The nine in-memory seed-kind probes all replayed as accepted. They try one `is` assertion per family over the fictional Reader fixture: people/groups use candidate principal kind 0, machines/things use resource kind 7 (`item`), places use boundary kind 1, and information/claims/events/time use generic thing kind 5. The subject class determines c=2 for record-class subjects or c=34 for resource-class subjects. All nine are accepted under the same root actor, same new-property shape, same value kind, and same text-value form. This confirms only that those selected kinds can enter this narrow assertion shape under the fixture policy. The kind assignments are researcher choices; in particular, generic thing kind 5 does not make a time span temporal, and accepting an `is` assertion does not validate each category's meaning.

The first relation traces confirm expected small compositions for one-root and two-root GENESIS setups: a root and a delegate with log-write permission can record `is`; both roots can join a boundary while a resource's second placement is refused; `may` grants `record` on the log but a delegate cannot re-grant it without `grant`; and `to` transfers an outside-funded balance, including a second-root transfer from the first root's book, while refusing an overdraw. The 23 verdicts, reasons, and prefix hashes are in `relation_scenario_probes.csv`; see `docs/creation/process/2026-12-11-relation-signature-probes.md`. Two roots remain independently powerful under the current kernel, so these traces do not enforce a two-person approval rule.

The deeper replay adds 40 outcomes (20 cases per setup) across the two setups. A reported resource assertion (`F=1,S=1`) is accepted with a principal `src` and refused 701 when only that source is removed. A non-root with log-write permission cannot join a boundary until it receives a grant over that boundary for the exact `in` cell. In the bounded chain, a root gives A three uses over the log, including `grant` and the reported-`is` cell; A gives B one use; B's first reported assertion under that grant succeeds, and a second attempt is refused 610 because `under` itself requires a live grant. A then cannot allocate three child uses: refused 707 because only two parent uses remain. For `to`, an outside-funded book supports pending reservation, full settlement, and a second pending transfer; a changed amount is refused 601 without both `adjust` and `reason`, succeeds with both, and can be reversed once (a second reversal is 602). The full results and refusal reasons are in `deep_relation_probes.csv`; see `docs/creation/process/2026-12-11-deep-relation-probes.md`.

These are executable examples, not independent proofs of every grant composition. One nuance to pursue is how `under` selects a single live grant when log-write permission and target authority come from different grants; the present bounded probe deliberately makes one grant cover both recording and the tested reported-`is` action.

The current UI composer remains narrower still: every family label is submitted through the same generic thing-kind `is` path, with the family and focus name embedded in the text. Its category selection is currently discoverability and commentary, not a distinct STREAM type or a verb selector. The prototype is kernel-replayable but should not be described as full focus-to-verb mapping.

## How to read the fit codes

`D` means a direct relation-structure candidate; `C` means a complementary operand or explicit kind/profile is required; `H` flags a hypothesis that diverges from current semantics; `N` means no generic fit is established. These codes describe interface/research candidates, not kernel acceptance. `D*` is restricted to books/accounts with unit/quantity conditions. A candidate can still fail replay due to class derivation, missing `src`, phases, authority, state, limits, or other guards.

## Next study unit

Do not expand the composer to offer the 128 verbs as if they were independent buttons. The next deepening probes are `is` with reported F=1 and a source; `in` with a non-root trying to join without boundary authority; `may` with a bounded grant-of-grant chain; and `to` with pending reservation, partial settlement, and reversal. Each signature should state subject/object roles and accepted identity classes; required/optional slots; phase and M/D conditions; F/source and actor/for requirements; derived S/O consequences; authority target; quantity/value shape; links/evidence; and refusal or warning expectations. Then judge which patterns support the first sole-proprietorship and partnership scenarios and update the question status. Keep organizational profile rules separate from kernel enforcement.
