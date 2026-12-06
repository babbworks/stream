# Genero architecture from the Assemble study

## Purpose and status

Genero is the codename for a work system designed around Stream. Stream remains
the record system. This is a candidate architecture and build direction,
grounded in Assemble source and synthetic compositions; it is not an approved
Stream standard, a deployed system, or a claim that existing Assemble services
already consume Stream.

The evidence favors a Stream-centered coordination and evidence layer with
effect-owning services, not an immediate replacement of every native store by
one log. That is a staged conclusion: the tested Join and Store boundaries
show why a log entry cannot itself perform a service effect or prove its
completion. Whether some authoritative stores should later move into Stream
remains a deliberate architectural decision after operational evidence.

## Architecture

1. **System manifest.** A Genero system selects versioned Packs, services,
   Lenses and Views. Its dependency closure is content-addressed and replayable.
   Selecting or loading a System does not grant authority or execute work.
2. **Packs.** A Pack belongs to a System or reusable collection and declares
   domain terms, schemas, operation contracts, dependencies and predicates over
   record history. Multiple required Packs compose conjunctively. Pack identity
   is exact bytes plus version; a changed Pack is an explicit upgrade. Current
   Pack evaluation in this study is a candidate Genero adapter contract, not
   Stream runtime behavior.
3. **Stream.** Stream records typed claims, requests, authority, links and
   observations under the fixed 128-position calculus. A coordinate's bits
   determine its nature; its proposed name is a lookup label. Compositions test
   how positions relate through operands and evidence, not whether a workflow
   can rename a position.
4. **Trusted writer boundary.** Every Genero write passes through an
   authenticated adapter. It derives `rec` and `for`, applies pinned Pack
   rules against the prior log prefix, and keeps Stream log-write permission
   (709), record-for permission (706), and business authority as separate
   checks. The synthetic rehearsal demonstrates the contract and the direct
   Reader bypass; it does not supply production authentication.
5. **Effect-owning services.** Join, Store, Publish or their Genero successors
   validate exact native inputs, perform the effect, and own durable receipts
   and recovery. A Stream request or possible record is not the effect. An
   observation is appended only after the service's outcome is verified.
6. **Reader.** A Reader validates and replays records and the pinned Pack
   closure to derive deterministic state. Conditional Genero predicates must
   be enforced on every accepted write and replay path. The current v0.1b
   Reader does not enforce c24-before-c8, so a trusted boundary is required
   until runtime Pack semantics exist. Product, shell and interactive Reader
   design stay deferred.
7. **Lenses.** A Lens is an attributed, named analysis of records and their
   relationships. It emits a reproducible projection with its author,
   definition/version and input prefix. It does not authenticate, authorize,
   route commands or perform effects.
8. **Views.** A View is a user interface or workspace frame. It combines
   selected Lens outputs and records, presents uncertainty and provenance, and
   submits explicit commands to the owning service. It does not become a Lens
   or gain service authority by displaying an action.
9. **Learning and change.** Observed outcomes can produce proposed changes to
   Packs, Lenses, service contracts or Views. Genero records the evidence and
   comparison; a named owner reviews and activates a new version. The system
   must not silently rewrite the rules by which it judges its own prior work.

## Tested compositions that shape the design

| Seam | Candidate positions and fixed natures | What the relationship establishes | What still owns the decision/effect |
|---|---|---|---|
| System admission | c2 `frame/sign/fact/self/is/into`; c10 `frame/sign/fact/other/is/into`; c12 `frame/sign/fact/other/may/into`; c24 `frame/sign/possible/other/in/into`; c8 `frame/sign/fact/other/in/into` | Exact release identity and approval, scoped action grant, invitation, then membership; c24 XOR c8 = 16 (M alone changes). | The Genero adapter checks prefix predicates. Generic Reader accepts direct c8 without c24. |
| Join staging | c10 `frame/sign/fact/other/is/into`; c12 `frame/sign/fact/other/may/into`; c80 `world/sign/possible/self/in/into`; then c64 `world/sign/fact/self/in/into` for the verified receipt | A review and scoped stage grant precede a possible bay; a receipt settles it after the service effect. c80 XOR c64 = 16. | MAKE Join owns exact authorization, isolated-bay creation and receipt. Owner merge/publication remain separate. |
| Store promotion | c10 `frame/sign/fact/other/is/into`; c12 `frame/sign/fact/other/may/into`; c80 `world/sign/possible/self/in/into`; c72 `world/sign/fact/other/in/into`; c3 `frame/sign/fact/self/is/out of` | Exact-plan approval and separate scoped authority precede the possible promotion; c72/c3 report the committed database membership and standing change. A verified c64 receipt can settle c80. | MAKE Store owns the database transaction and recovery; CSV/Git export is a separate recoverable step. J1 staging is not required by current S1 behavior. |
| Publish | Provenance and draft-build composition tested; external delivery remains a separate candidate protocol | A reviewed build receipt can preserve exact input provenance and output hashes without asserting delivery. | Current Publish builds an unpublished draft; an external provider owns delivery and its receipt/retry contract. |

The coordinates and names above are the candidate table entries. Their
positions, not the words “CREATE,” “GRANT,” “STAGE,” or “JOIN,” carry the
six-bit natures. Phase remains separate from those bits. The end-to-end test
also caught why O must be earned from actual subject ownership: in Stream
v0.1b a subject first born under another actor changes which coordinate is
derived. An adapter cannot choose O to make a desired verb fit.

## Design decisions for an early Genero pilot

- Keep source documents and service-specific data in their current owning
  services initially; use Stream to coordinate identity, review, authority,
  lineage and verified outcome. Do not duplicate a native effect as though a
  Stream append had committed it.
- Make the trusted writer the only route into the pilot log. Authenticate the
  human or service through a real identity provider, map it to a canonical
  principal, derive `rec` and `for`, and refuse caller override.
- Pin a System's exact Pack closure. A missing Pack, changed hash, stale
  prefix, wrong grant scope or conflicting evidence refuses the operation.
- Give every effect a stable operation identity, exact input/baseline hashes,
  owning service, durable receipt, recovery lookup and changed-input conflict
  behavior. “Exactly once” must be earned through service idempotency and
  reconciliation, not inferred from a Stream coordinate.
- Keep Reader replay deterministic, Lenses attributed and observational, and
  Views interactive but non-authoritative. These are distinct parts of the
  system contract.

## Build sequence

1. **Pilot writer and one System.** Implement real authentication, canonical
   `rec`/`for`, separate 709/706/business authorization, a pinned Pack set,
   prefix checks and reopen/replay equality. Close the direct-writer bypass.
2. **One operation adapter.** Start with MAKE Join stage or Store promotion;
   bind exact native hashes and identities, invoke the native service, recover
   from interruption by querying its durable history, then record its receipt.
   Do not make staging an implicit prerequisite for promotion.
3. **Operator Lens.** Define one attributed projection over request, review,
   possible effect, service receipt and unresolved recovery. Keep its output
   reproducible and make it clear which facts come from Stream and which from
   a live service query.
4. **Operator View.** Present that Lens and source records in an actionable
   workspace. Commands call the service that owns the effect; the View does
   not perform the Lens calculation or impersonate the service.
5. **Recursive improvement.** Compare expected and actual outcomes, propose
   Pack/Lens/service/View revisions, and require owner review before activation.
6. **Reconsider state ownership.** With multiple real operations and recovery
   evidence, decide which native state should remain in services, which should
   become Stream-derived projections, and whether any bounded authority should
   move into Stream. Avoid a ground-up rewrite until these comparisons show
   where it improves correctness, recovery or operator awareness.

## Open gates

The first live pilot still needs a production authentication bridge, an
unavoidable writer path, a runtime contract for conditional Pack evaluation,
and a real effect/receipt recovery rehearsal. Python v0.1b and Rust v0a
authority behavior differ; neither current path in this study establishes the
entire Genero contract. Pack hash replay integrity and durable/atomic log batch
append also need resolution before Stream is trusted as the sole authoritative
system of record. These gates do not block using it as an explicitly bounded
coordination and evidence layer with service-owned effects.

## Source and evidence index

- Stream table audit and writer rehearsal: `genero_trusted_writer_rehearsal_test.py`,
  `genero-trusted-writer-rehearsal-001/results.json`, run
  `20261204T112219277171Z`.
- Candidate multi-Pack composition and replay: `genero-pack-set-composition-001.md`.
- Join native effect/receipt and Stream bridge: `make-join-stage-contract-001.md`.
- Direct and staged promotion paths: `stage-promotion-composition-001.md`.
- Native Store authorization and recovery: `store-promotion-stream-contract-001.md`.
- Lens/View/Reader distinctions: `genero-lens-view-reader-boundaries-001.md`.
