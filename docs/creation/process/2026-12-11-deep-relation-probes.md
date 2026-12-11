# Deep relation probes: first pass

**Date:** 2026-12-11 · **Standing:** Exploratory kernel replay in memory. No spec rule or organizational governance rule is adopted.

## Question and method

Deepen the focus-first relation signatures under two starting conditions: a sole-owner GENESIS (`owner`) and a partnership-shaped GENESIS with two roots (`owner`, `partner`). The probes append entries to in-memory logs and replay them through the native v0.1c kernel. The machine-readable record is `design/focus-verb-map/deep_relation_probes.csv`, included as the **Deep relation probes** sheet in `design/focus-verb-map/focus-verb-map.xlsx`.

## Observations

- **Reported `is`:** a resource-class subject with `F=1,S=1` and an explicit principal `src` was accepted. Removing only `src` was refused 701. This confirms the source guard for this tested shape.
- **Boundary authority:** a non-root principal with `record` permission over the log was refused 705 when joining a boundary it did not control. Granting that principal action cell `c=0` over the named boundary made the same membership entry acceptable. Log-write permission and target authority are separate in this construction.
- **Bounded delegation:** the root granted A three uses over the log for `record`, `grant`, and reported-`is` cell 98. A granted B one use from that allowance. B's first reported assertion with an `under` link to the child grant succeeded. A second attempt naming that now-exhausted grant was refused 610 at the live-grant requirement for `under`. A later attempt to allocate three child uses was refused 707 because only two remained in the parent grant. These are observed behaviors for one grant chain, not a complete account of all grant combinations.
- **Pending `to`:** an outside-funded Ops book supported a 200.00 pending transfer and full settlement. A second 100.00 pending amount could not be settled at 80.00 without both `adjust` and `reason` (601); with both, 80.00 posted and the full reservation was released. A `mu` reversal succeeded once; repeating it was refused 602. The same lifecycle replayed under both root configurations, with the second root settling in the partnership trace.

## Nuances and limits

The bounded probe gives the same grant both log-write permission and the specific reported-`is` action, so it does not settle how `under` should compose with distinct grants for recording and target authority. The exhausted-grant attempt gets 610 because the cited `under` grant must be live before later guards run; this is earlier than a 709 log-write refusal. The transfer facts were grouped in one mode-1 batch segment so move citations and born-identity references remained in the same encoded batch; entries stand independently, including the expected refusals.

Both setups replayed the same 20 relation cases, for 40 rows total. Two-root acceptance shows that each root can participate in the exercised construction; it does not imply a quorum or two-person approval requirement. These are executable confirmations of selected paths, not Lean theorems and not independent discoveries of new STREAM semantics.

## Follow-up

1. Design a minimal test where `under` names a target-authority grant while a separate grant supplies log-write authority; decide whether the spec intentionally requires one grant to cover both or whether the implementation's selection rule needs revision.
2. Extend bounded delegation across different target scopes and test amendment, revocation, and later widening without conflating inherited grant limits with actor identity.
3. Connect these evidence rows to the corresponding sole-owner and partnership scenario IDs in the organization-unfolding map once those IDs are finalized.

The replay script is `design/focus-verb-map/run_deep_relation_probes.py`. Regenerate the results and workbook using the commands in `design/focus-verb-map/README.md`.
