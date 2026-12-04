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
| Publish draft projection/build | Current Publish adapter regenerates the MAKE edition, checks matching input fingerprint/output hashes, projects only reviewed/editorially eligible records, and builds an unpublished channel output with a receipt binding manifest, baseline, renderer and outputs. | Candidate private c66/c2 evidence hash can bind provenance to the draft build receipt; it does not grant release authority. The tested Genero envelope is synthetic and absent from current Publish. |
| External release/delivery | Existing P1 trace models c12 authorization, c64 provider arrival, c10 acknowledgement, and provider receipt lookup after a lost reply. It is a synthetic future protocol, not a current Publish effect. | Idempotency key, provider receipt lookup, and changed-payload conflict belong to that distinct effect contract. The coordinate sequence alone does not provide exactly-once delivery. |

The Store probe is `notes/store-promotion-stream-contract-001.md` and
`traces/store-promotion-stream-contract-001.json` (pass
`20261204T072341423496Z`). The Join stage/promotion separation is compared in
`notes/stage-promotion-composition-001.md` and
`notes/s1-stage-scope-reconciliation-001.md`. Current Publish draft/build
behavior and the candidate private provenance envelope are in
`notes/publish-provenance-lens-boundary-001.md`; the P1 provider-recovery model
is separate, in `notes/genero-record-calculus-001.md` and the publish receipt
traces.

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

## Cross-protocol field audit

The same operation-contract fields were compared against the three available
examples. This tests whether the proposed contract is reusable without
flattening their distinct service protocols.

| Contract field | Join stage | Store promotion | Publish delivery |
| --- | --- | --- | --- |
| Stable operation identity | Native stage authorization plus exact proposal/request lineage; same authorization replays to the same receipt | Hashed plan identifies the ordered Join set; promotion row allocates a native promotion ID | Stable request key binds destination and canonical artifact payload hash |
| Exact input set | Reviewed proposal, source hashes, Dispatch/Digest lineage, output hashes | Accepted native Join plus exact plan and Store baseline | Artifact bytes/hash, destination, request key |
| Human/service identities | Native reviewer in the acceptance; deployed Stream writer mapping absent | Enrolled OS principal is verified by `identity.resolve`; candidate Stream principal mapping is synthetic | Destination owner acknowledges; publisher/provider roles are synthetic in the model |
| Authority | Native `staged-bay-only` authorization; candidate c12/c80 bridge is lab-only | Verified enrolled invocation of `store promote --apply --plan-sha256`; candidate c10/c12/c80 bridge is lab-only | Candidate c12 release grant plus service-side guard; no live Publish execution |
| Effect owner/result | Join integration owns bay creation and `join-receipt.json` | Store owns SQLite promotion; Git export follows commit | External destination/provider owns delivery and provider receipt |
| Recovery evidence | Identical retry returns and verifies the same bay/receipt | `store sync --apply` repairs export after DB commit; after adapter restart, a repeated native promotion is refused as already promoted with no second row, then the probe reopens Stream and Store, rebuilds the receipt from persisted promotion history, and appends c64 | Model restarts, looks up the provider key after lost reply, and reuses receipt |
| Positioned candidate form | c12 grant → c80 possible stage → c64 observed receipt | c10 exact-plan claim + c12 promotion grant + c80 possible promotion → separate c64 receipt | c12 release grant → c64 arrival → c10 acknowledgement with `acknowledges` evidence |
| Evidence grade | Native service executed with synthetic inputs; bridge is prototype only | Native CLI, identity resolver, transaction, and sync executed with patched synthetic enrollment; Stream bridge is prototype only | Simulated provider plus exercised r3 record form; no live delivery |

**Reusable:** exact input identity, explicit roles and authority, service
ownership, canonical receipt, replay/conflict behavior, and refusal/recovery
visibility. **Protocol-specific:** which native state is authoritative, how
the service proves an effect, what retry means, and which Stream positions
accurately represent the operation. Promotion recovery now covers two cuts:
DB commit followed by export interruption, and adapter restart after native
sync completes but before c64 append. At the second cut, the probe reopens the
Stream Reader, reconnects to Store, derives a receipt from its persisted
promotion row and Git commit, and then appends c64. A second c64 attempting to
realize the same c80 is refused by the Reader with 602 because the pending item
is already closed. A repeated native promote command is also refused as
already promoted, leaving one applied promotion row; the adapter must query
durable history and recover the prior result instead of retrying the effect.
Before any effect, changing the native plan's `include_unreviewed` operand
changes the plan hash; applying that changed plan with the earlier hash is
refused by the real `store.command` path before a promotion row is written.
This exercises the service's exact-plan gate independently of the candidate
Pack's c80 hash guard.
When a simulated Store history connection is unavailable, the fixture keeps
c80 live and c64 absent, classifying the outcome as unresolved/no-retry. This
is an explicit candidate adapter policy recorded by the harness; no production
Genero adapter currently enforces it.
This models a process-restart boundary but does not kill a production adapter.
It implies a useful Lens projection only after source-backed service
reconciliation evidence has itself been recorded in Stream. Without that
evidence, a Stream-only Lens can report only “c80 unsettled in this observed
prefix”; it cannot know that the native Store effect committed. A View may
separately present a live Store query and its source/time. Any receipt-capture
command remains a View-to-service action; the Lens only explains recorded
evidence. The Publish model covers lost acknowledgement/provider
lookup, but not durable atomic request persistence or a real provider. These
limits need separate probes; a single generic retry rule would overstate the
evidence.

## Concrete S1 Store-promotion adapter contract (candidate)

The adapter composes Stream authorization with MAKE's exact native plan but
does not pass Stream coordinates to MAKE. Its request is:

| Adapter input | Required binding |
| --- | --- |
| Native command | Store identity, ordered accepted Join IDs, resolutions, `include_unreviewed`, and the previewed plan SHA-256 |
| Stream claim | c10 `frame/sign/fact/other/is/into`, with reviewer identity, exact plan hash, and citation to the accepted proposal fact |
| Stream authority | c12 `frame/sign/fact/other/may/into`, with action 80 granted to the Store service at the exact Store boundary |
| Stream possible operation | c80 `world/sign/possible/self/in/into`, keyed to the exact promotion-plan boundary/hash and under the matching c12 |
| Native principal | Full enrolled principal resolved by MAKE (`unix:<host>:<uid>:<login>`); the Stream principal-to-OS-principal mapping must be verified by the adapter |
| Stream write authority | Independent log-scoped writer grant (candidate 709) and, if writing for another actor, record-for authority (706); neither follows from the Store promotion grant |

The native `store.command` handler independently resolves and verifies its
enrolled reviewer, rebuilds the plan, and compares the exact hash before its
transaction. The candidate Pack must first bind c10/c12/c80 and their operands
to the same plan and native principal. After commit, the adapter reads the
durable `_promotions` row. If export is pending, it runs/reconciles Store sync
and waits for `export_state=done` plus the Git commit before generating the
candidate receipt. It canonicalizes a versioned receipt containing promotion
ID, Join/Digest/Dispatch IDs, proposal and plan hashes, reviewer label and
verified flag, export status, Git commit, and applied status. The API currently
does not return a separate receipt file, so this canonicalization is a Genero
adapter contract, not a native MAKE artifact.

The success observation is c64 `world/sign/fact/self/in/into`, carrying the
canonical receipt hash, citing and realizing that exact c80. `c80 XOR c64 =
16`, so M alone changes from possible to fact; the Reader settles c80 and
places c64 in observed membership, while MAKE's Store/Git remain authoritative.

| Failure cut | Candidate adapter response | Stream implication |
| --- | --- | --- |
| Changed plan after c10/c12 review | Native service refuses the stale hash before commit; require a fresh review/grant for the new plan | Do not change c80's hash in place or alias it to the new plan; preserve the old pending item and conflict evidence |
| DB committed, export pending | Recover through native `store sync --apply`; do not claim completed promotion receipt while export remains pending | c80 stays live; do not append the success c64 |
| Export committed, adapter restarts before c64 | Reopen Stream and Store, find the applied promotion row, rebuild the same receipt, and append c64 | c80 stays live until exact receipt capture; a repeated native promote is refused as already promoted |
| Store history unavailable | Stop with unresolved status; do not retry the effect and do not fabricate c64 | c80 remains live; a View may display source failure separately |
| Same c64 receipt attempted after c80 settled | Treat Reader 602 as already settled; query the existing observation rather than append again | One c64 observation remains in the log |

The latest lab probe exercises these success/refusal paths with synthetic
records, principals, and Stores. It does not implement the adapter or fill the
current Rust append path's missing 709 enforcement. Consequently this is a
reviewable activation contract, not production-ready logging. A production
activation still needs credentials for the Stream recorder, log-scope write
authorization, durable adapter state, deployment version identity, and a
recovery integration test that terminates and restarts the actual adapter.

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

- Preserve the distinction between current Publish draft generation and the
  future external release/delivery protocol; they have different authority,
  effect owners, and receipt semantics.
- Replace the simulated unavailable-history branch with an adapter contract
  test, and test plan mutation under the same request key through the native
  plan gate. Define Lens evidence for effect/receipt mismatch before designing
  any recovery command or View.
- Resolve stream-recorder credentials and Register ownership from source or
  explicit owner decisions; the current identity bridge is synthetic.
- Keep phase separate from coordinate meaning and review every candidate
  operation's full six-bit nature against the published table.
- Reconcile the older full-cycle narrative where it says Store promotion
  consumes a stage receipt; the newer source check shows this is not a MAKE
  input, though a Genero policy may choose to require it.

