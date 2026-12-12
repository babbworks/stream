# Genero log scope for an early activation

## Recommendation as a working hypothesis

For an early Genero activation, use **one Stream coordination log per shared
work collaboration**, not one company-wide log and not a separate Stream log
for every service. Keep substantive native stores and large/private artifacts
under their current service owners while the coordination log carries
cross-service identity, review, authority, state evidence, and receipt links.

This is a reversible study recommendation, not a topology decision or a
production deployment claim. It follows from current composition and failure
evidence: cross-service records need a causally inspectable chain, while the
native service remains authoritative for each effect. A single log per
collaboration gives the Stream Reader a local ordered prefix for that chain
without turning Stream into a single company-wide database.

## What the evidence establishes

- The shared-versus-owner-scoped failure model finds one shared sequence
  simpler for causal cuts, revocation order, replay lookup, and seeing an
  effect before its receipt. Owner-scoped logs add one merge/lookup or index
  responsibility in most cases, but provide stronger writer/access
  partitioning. These are model counts, not measured latency or throughput;
  all records in that study are synthetic (`notes/log-topology-failure-001.md`).
- Current Stream Reader contracts and file references are log-local. A
  position reference resolves within one Reader/log; there is no tested
  compound cross-log reference or trusted multi-log causal index. Moving every
  service to a separate Stream log now would require additional semantics.
- The actual MAKE Store probe shows that even a single Stream log cannot make
  the Store transaction atomic with the c64 append. The native Store commits
  first; recovery needs its promotion history and sync. A shared log makes the
  gap visible to its readers once the effect evidence is recorded, but cannot
  infer the effect from missing c64 (`notes/lens-effect-receipt-evidence-001.md`).
- Current Pack ownership and the mapping identify distinct native writers,
  stores, and private exchange payloads. The Stream record should carry stable
  identities, hashes, authority, and source links; it need not copy all
  underlying content (`notes/architecture/ARCHITECTURE-MAP.md`,
  `notes/authority-boundary-001.md`).

## Candidate boundary

```mermaid
flowchart LR
  Manifest[Genero system manifest] --> WorkLog[Collaboration Stream log]
  WorkLog --> Lens[Attributed Lens over declared prefix]
  Lens --> View[View for this collaboration]
  View -->|command| Service[Owning MAKE or Publish service]
  Service --> Native[Authoritative store / destination]
  Native -->|verified receipt and source identity| WorkLog
  Service --> Detail[Private artifacts and detailed native history]
  Detail -->|hash / durable identifier| WorkLog
```

The coordination log uses the published 128-position candidate table with
each position's fixed header nature. For Store promotion, the candidate
composition is c10 exact-plan claim (`frame/sign/fact/other/is/into`), c12
Store authority (`frame/sign/fact/other/may/into`), c80 possible promotion
(`world/sign/possible/self/in/into`), then c64 verified post-effect receipt
(`world/sign/fact/self/in/into`). c80 → c64 changes only M. The c72/c3
owner-confirmed Store relationship may still report observed membership and
replace prior standing; the records describe distinct aspects of the same
native effect, and the Pack contract must bind them to the same promotion ID
and plan. None performs the Store transaction.

The log is scoped to actors who are permitted to share those coordination
facts. It records exact plan and artifact hashes, not unnecessary contents.
If a worker, recipient, or service may not see the shared coordination
history, do not silently omit references or create a partial-looking Lens.
Introduce a separate owner-scoped log only with explicit log IDs, cross-log
reference semantics, access/completeness reporting, causal merge rules,
replay/revocation behavior, and tested Reader support.

## Why these two alternatives are not the first choice

| Shape | Good fit | Cost / risk shown by current evidence |
| --- | --- | --- |
| One company-wide shared log | Complete global prefix and one reference namespace | Too broad a coordination/access boundary for all service and company records; no concurrency or availability evidence justifies making it universal |
| One log per service/owner | Distinct writer and access boundaries | Cross-service links, causal order, duplicate detection, revocation, and missing-versus-unavailable interpretation move into a multi-log index that the current Reader does not implement |
| One collaboration log plus native service stores | Early cross-service visibility with service-owned effects and detailed records | Shared log readers must be authorized for the coordination facts; no single transaction spans Stream and the native stores; 709 write authorization and production identity are unresolved |

This scope is a middle-sized coordination boundary, not a claim that every
workflow needs the same log. A project with a distinct privacy boundary may
need a separate collaboration log. Cross-project coordination then requires
stable work IDs and an explicit federated view; it must not pretend the logs
have a global total order.

## Activation sequence implied by the evidence

1. Fix/enforce Stream log-write authority (709) and establish authenticated
   recorder identities before any service writes coordination records.
2. Run one reversible nonproduction pilot with synthetic or explicitly
   approved low-risk data in a collaboration-scoped log. Keep native service
   stores authoritative and record exact source IDs, plan/input hashes,
   permission, and verified receipts using the tested composition.
3. Build a pure Lens over one explicit log prefix. It may say “unsettled in
   this prefix”; it must not infer native completion from an absent receipt.
4. Put live service checks and authorized recovery commands in the View through
   the owning service. Record verified outcomes back to Stream.
5. Measure actual workflow event counts, append contention, restore/replay,
   access needs, and effect-to-receipt gaps. Only those measurements can justify
   a wider shared log, owner-scoped logs, or a federated Reader/index.

The existing volume formula is unchanged by topology, but this candidate
promotion composition may add records beyond the owner-confirmed c12 → c72 →
c3 form. Update volume estimates only after deciding whether c10/c80/c64 are
required for this effect, rather than counting candidate records as adopted
behavior.

## Limits and next decision

No topology has been owner-approved. There are no production service
integrations, append-concurrency measurements, access-control tests for a
collaboration log, or live volume samples. Stream is not yet the Store
authority. The first activation gate is identity plus 709 and a durable
receipt-recovery adapter, not the number of logs. The owner should review this
scope hypothesis after the S1 adapter contract and the current cross-log
reference limitations are checked against the desired collaboration boundary.

