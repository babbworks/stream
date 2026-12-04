# Genero operation contracts and effect ownership

## Purpose and status

This note draws an operational architecture from the source-grounded
Question-to-Publish study and the native MAKE promotion probe. It is a design
hypothesis for Genero, not an adopted Stream rule or a claim that MAKE consumes
Stream records. The published 128-position candidate table remains the primary
calculus under study. Every positioned record keeps its exact F/S/M/O/R/D
nature; protocol fields and service effects do not rewrite those bits.

The central design rule is that a Stream composition describes a typed,
identity-bound operation, while the service named by the contract performs
the effect and remains authoritative for its result. A Reader or Lens may
derive state from records. Neither performs an external effect. A View may
submit a command, but only to the service that owns that effect.

## Evidence that constrains the architecture

| Boundary | Source-grounded evidence | Consequence for Genero |
| --- | --- | --- |
| Join staging | MAKE `services.join.integration.stage` validates exact accepted proposal/review, target boundary, lineage and output hashes; it creates a separate staged bay and receipt. It does not append or consume Stream records. | A Genero adapter must bind its c12/c80 composition to the native stage authorization and returned receipt. The record is not the stage command. |
| Store promotion | MAKE `assembly.promote.apply_plan` consumes an accepted Join from the native record root plus a separately hashed plan. It does not consume the stage bay or stage receipt. | Promotion is a distinct operation with its own c12 authority, exact plan/baseline/ordered Join identity, and receipt. Requiring prior stage is an optional Genero policy that adds a gate absent from current MAKE behavior. |
| Reviewer identity | The native Store CLI resolves an enrolled full local principal and refuses a mismatched account claim. The persisted promotion row stores account label and a verified flag, but no separate pre-effect plan-approval record. | Keep reviewer identity, service writer identity, and subject owner distinct. A c10 claim and c12 authority need an adapter-enforced binding to the native principal and plan. |
| Interrupted promotion | SQLite commits before export/Git. Actual `store sync --apply` recovers the pending export; replayed sync is a no-op. The Stream candidate's c80 remains live until a separate c64 receipt is appended. | Service recovery and Stream observation are separate steps. A receipt must be derived from durable native evidence and must not be invented from the grant or request. |
| Publish | Existing P1 evidence models c12 authorization, c64 arrival, c10 acknowledgement, and provider receipt lookup after a lost reply. It is a synthetic protocol model, not a live Publish integration. | Idempotency key, provider receipt lookup, and changed-payload conflict belong to the effect contract. The coordinate sequence alone does not provide exactly-once delivery. |

The Store probe is `notes/store-promotion-stream-contract-001.md` and
`traces/store-promotion-stream-contract-001.json` (pass
`20261204T072341423496Z`). The Join stage/promotion separation is compared in
`notes/stage-promotion-composition-001.md` and
`notes/s1-stage-scope-reconciliation-001.md`. The P1 provider-recovery model is
in `notes/genero-record-calculus-001.md` and the publish receipt traces.

## A reusable contract shape, not a universal verb sequence

Every Genero operation declaration should state these fields explicitly:

1. **Operation identity:** stable request/operation key and protocol version.
2. **Typed inputs:** exact record identities and content hashes, target,
   boundary, and the prior-state/baseline identity the service will compare.
3. **Three identity roles:** authenticated recorder (`rec`), human or service
   actor on whose behalf a claim is made (`for`), and owner of the target
   subject. Equality between them must be explicit, never inferred.
4. **Authority:** the exact grant record, scope, action, target, validity/use
   count, and Stream log write authority. A business grant does not imply
   recorder permission; system or Pack membership grants neither.
5. **Service contract:** owning service and version, accepted command shape,
   transaction boundary, validation rules, and the data store authoritative
   for the effect.
6. **Effect and receipt:** effect result identity, canonical receipt fields,
   receipt hash, and which source can attest the effect. An absent receipt is
   pending/unknown, not proof that the effect failed.
7. **Recovery:** stable-key lookup or idempotent replay, partial-effect
   reconciliation, changed-input conflict, and the operator-visible
   unresolved state when the provider cannot establish what happened.
8. **Stream composition:** the exact 128-table positions and full nature
   strings used to describe request, permission, possible effect, observed
   result, or acknowledgement. Phase is stated separately. Each composition
   names which checks belong to the Reader, Pack, or service.

The contract does not prescribe one sequence such as c12 → c80 → c64 for every
effect. Staging, promotion, and delivery have different native inputs and
recovery semantics. Their Pack rules choose compositions from the table and
bind them to their actual services. A coordinate-nearby record cannot stand in
for a missing plan hash, identity, permission, or receipt.

## Resulting Genero architecture

```mermaid
flowchart LR
  Sys[Genero system manifest] --> Pack[Versioned Packs and dependencies]
  Pack --> Contract[Typed operation contract]
  Contract -->|positions + exact operands + authority| Stream[Stream log]
  Contract --> View[User View submits command]
  View --> Service[Owning service]
  Service --> Effect[Authoritative store or external provider]
  Effect --> Receipt[Durable receipt / recovery lookup]
  Receipt -->|verified outcome record| Stream
  Stream --> Reader[Reader validates and folds]
  Reader --> Lens[Attributed Lens projection]
  Lens --> View
```

- **System manifest:** selects compatible Pack hashes, service interfaces,
  Lens definitions, and View declarations. It records a versioned dependency
  closure; selecting a system does not execute services or grant authority.
- **Packs:** define domain identities, schemas, operation contracts, and
  composition guards. Pack adoption/activation cannot grant its own write or
  business authority. Stream's current BIND and proposed 128-table ACCEPT stay
  distinct unless a typed composition earns their relationship.
- **Services:** own commands and effects. They check authoritative current
  state, perform transactions, expose durable receipts, and define recovery.
  Genero may replace or split a service when a better contract warrants it;
  preserving a historical Assemble boundary is not itself a requirement.
- **Stream:** records typed claims, authority, evidence links, and observations
  under the fixed table nature. Its kernel validates the record calculus and
  derives projections; it does not claim an unobserved service effect occurred.
- **Lenses:** attributed, versioned analyses of a declared log prefix and
  scope. They return projections and provenance, not commands.
- **Views:** user workspaces that compose Lens output and present commands.
  They submit to owning services and show pending, confirmed, refused, or
  unresolved outcomes.
- **Reader:** remains an implementation question. A minimal inspection tool
  and a reusable interpretation core could share parsing/fold/Pack resolution;
  neither needs to be designed before operation contracts and effects are
  settled.

This makes Stream the common record and projection substrate without turning
it into a universal transaction manager or making Pack names executable
authority. The services can evolve independently while records preserve exact
inputs, authority, effect evidence, and recovery lineage.

## Immediate activation implication

The promotion probe demonstrates a useful first integration shape: preserve
MAKE's native store as authority while a Genero adapter validates Stream
identity, plan-bound authority, and receipt binding around the real native
command. It does not establish that this is the best first production slice.
Before activation, the adapter still needs a production principal mapping, a
durable canonical promotion receipt, Stream writer identity and log-write
authorization, and a transaction/recovery policy for failures between the
native effect and its Stream observation. These are concrete interface gaps,
not Reader or View design questions.

## Remaining validation

- Exercise the same contract tuple against staging, promotion, and Publish;
  report which fields are truly common and which must stay protocol-specific.
- Test restart after effect commit but before receipt append, including an
  unavailable receipt source and a changed plan under the same request key.
- Resolve stream-recorder credentials and Register ownership from source or
  explicit owner decisions; the current identity bridge is synthetic.
- Keep phase separate from coordinate meaning and review every candidate
  operation's full six-bit nature against the published table.
- Reconcile the older full-cycle narrative where it says Store promotion
  consumes a stage receipt; the newer source check shows this is not a MAKE
  input, though a Genero policy may choose to require it.

