# Genero operation contract: reusable declaration and enforcement boundary

## Purpose and status

This note turns the source-grounded operation comparisons into a candidate
declaration shape for Genero Packs. It is a study artifact, not a standard,
deployed Pack format, or Reader design. It preserves the rule that every
position carries its fixed 128-table nature; phase is a separate field.

## Candidate declaration shape

Each operation contract should declare these fields, whether the operation is
a Stream-level membership decision or a service-owned external effect:

| Field | Contract content |
|---|---|
| `identity` | Stable operation key, contract version, and the hash inputs that make a retry the same request |
| `inputs` | Typed record identities, exact content hashes, target/boundary, and prior state or baseline to compare |
| `actors` | Authenticated writer (`rec`), actor on whose behalf a record is made (`for`), subject owner, reviewer, service principal, and recipient where applicable; equality must be declared |
| `authority` | Exact Stream grant, action, holder, scope, target, use/validity limits, plus independent log-write and record-for authority |
| `records` | Each role's coordinate, fixed full nature, separate phase, typed operands, and links to prior records or grants |
| `guards` | Predicate, inputs read, required enforcement layer, refusal result, and whether the check runs on append, replay/fold, command, or effect |
| `effect` | Owning service/version, command schema, authoritative state, transaction boundary, and native authorization it independently checks |
| `receipt` | Durable source, receipt identity/content, canonicalization and hash, and the Stream position used to report the result |
| `recovery` | Lookup key, safe retry behavior, partial-effect reconciliation, changed-input conflict, and unresolved/no-retry outcome |
| `evidence` | Source revision, trace/test IDs, execution grade, synthetic inputs, and untested or production gaps |

This is a schema for explicit relationships, not a universal verb sequence.
For every `records` member, `position` and `nature` are bound together and
validated from the proposed table. A label cannot override the coordinate's
F/S/M/O/R/D bits. If a transition is a fact/possible pair, its expected XOR is
declared and checked; the contract does not infer phases or application
meaning from that XOR.

## Enforcement must match the claim

The evidence separates four kinds of check:

| Layer | Checks it can own | Evidence boundary |
|---|---|---|
| Stream Reader/kernel | Header derivation, fixed position, basic record shape, supported links, grant liveness/ownership, and built-in projections | Current Reader accepts some compositions that are structurally valid but violate a Genero-specific cross-record condition |
| Pack rule evaluator | Pack-declared predicates joining multiple records, hashes, roles, and transitions | The Loom proposal recommends in-log submission rules and identical checks across implementations, but also says rule enforcement is not built; v0.1b Stream Packs cannot enforce the candidate guard |
| Adapter | Authenticate/map principals, assemble exact command inputs, call the owning service, recover the result, and report a source-backed receipt | Must not be the only check if callers can bypass it and still create a record treated as accepted Genero state |
| Owning service | Validate current native state, enforce native authorization, perform its transaction/effect, and provide durable recovery evidence | Stream grants and records do not replace service authorization or make external effects atomic with the log |

A conditional rule that determines whether a record counts as Genero membership
or another canonical Genero state must run wherever that state is accepted and
replayed. A View-only preflight is insufficient. If a generic Stream Reader
accepts c8 without the required invitation and folds it into `auth` membership,
but Genero considers it invalid, the system must specify which projection is
canonical and make every Genero interpreter enforce the same Pack rule. A
command adapter can prevent its own invalid writes, but cannot by itself
protect against another authorized writer or replay path.

The closest existing design direction is Stream's Loom proposal: rules would be
compiled into Packs and evaluated at submission by the log, and a screen-only
rule is explicitly considered bypassable. The same proposal states that
current Packs contain declarations and that nothing yet enforces rules. So
the contract requirement is clear while its implementation remains open: the
rule must be part of every canonical accept/replay path, whether that becomes a
Stream submission capability or a required Genero interpreter. This study
does not select a Reader product architecture.

For service effects, the owning service remains the final native authority.
The adapter's composition guard relates Stream records to the service's
authorization and receipt; it does not turn the log into the service's
transaction manager.

## Operation profiles compared

| Profile | Candidate record relationship | Domain guard joins | Effect and authority owner | Receipt/recovery | Evidence grade |
|---|---|---|---|---|---|
| System admission | c2 release identity; c10 exact-release approval; c12 action 8; c24 invite → c8 admit (`c24 XOR c8 = 16`, M only) | Release ID to declared manifest digest; c10 approval to that exact release and collaboration; c8 to same-subject/same-boundary c24 and action-8 c12 | No external service effect is tested. c8 changes the generic Reader's membership projection; System resolution/loading/activation remain separate | c8 is the membership observation; dependency resolution and activation receipt are not modeled | Python v0.1b Reader executed; Genero guard is a lab prototype; no Pack runtime/load |
| Join stage | c10 review claim + c12 action 80 + c80 possible stage; c64 receipt observation | Reviewer, proposal hash, baseline, Dispatch lineage, exact stage boundary, c12 holder/action/target; receipt hash and c80 identity | MAKE `services.join.integration.stage`; it checks native accepted proposal/review and output hashes, stages an isolated bay, and returns a receipt | Same native authorization retries to the same bay/receipt; c64 only follows receipt verification | Real MAKE stage code with synthetic artifacts; Stream↔MAKE guard is test-only |
| Store promotion | c10 exact-plan claim + c12 action 80 + c80 possible promotion; c64 post-effect receipt | Exact plan/hash, ordered Join set, baseline, reviewer-to-native principal map, store boundary, receipt provenance | MAKE's Store command and SQLite transaction own promotion; export/Git has a later recovery edge | Query durable promotion history, recover export with Store sync, rebuild receipt from persisted row and commit; no blind effect retry | Real MAKE CLI/identity/Store paths with synthetic enrollment and disposable Store; bridge remains prototype |
| Publish draft projection/build (current source) | Candidate c66 report + c2 hash assertion for a private evidence envelope; F changes only (`66 XOR 2 = 64`). No c12 release grant is implied. | Regenerated input fingerprint/output hashes; A/E/D review, eligible editorial status, explicit public copy, safe source URL; private row/input provenance bound to sanitized manifest and channel receipt | Publish adapter projects the reviewed MAKE bay and builds an unpublished channel artifact. This is the current source-backed effect; it is not external delivery. | Rebuild and compare exact input fingerprint/output hashes; channel receipt binds manifest, baseline, renderer and output hashes | Publish source inspected at `432f3e1`; c66/c2 composition executed by v0.1b Reader run `20261204T100703732108Z`; no live Genero integration |
| Publish external release/delivery (future protocol) | Candidate c12 release permission; c64 destination/provider arrival; c10 destination acknowledgement using `acknowledges` evidence | Exact artifact bytes/hash, stable request key, approved recipient, destination owner, provider receipt and duplicate/payload conflict | External provider/destination owns delivery; current Publish code does not execute this protocol | Query provider receipt by stable key after a lost reply; reuse same receipt; changed payload conflicts | Simulated provider protocol plus exercised v0.1b Reader relationships; no live delivery |

Join staging and Store promotion are current MAKE operations with distinct
transaction and recovery semantics. Publish draft projection/build is a
current deterministic transformation that remains unpublished. External
delivery is a separate future protocol whose only evidence here is simulated.
The System-admission profile changes a Stream membership projection but proves
no service load or activation. Treating these as one `c12 → c80 → c64`
sequence would erase their effect owners and falsely imply one authority or
recovery rule.

## Exact table relationships that matter

- **c8 vs c12:** both are `frame/sign/fact/other/…/into`; only R changes
  (`in` versus `may`). A membership record does not grant its actor permission.
- **c24 vs c8:** only M changes; the Reader can settle an explicitly cited
  invitation, but direct c8 is valid to the generic Reader unless a Genero
  domain guard makes the c24 prerequisite mandatory.
- **c80 vs c64:** both are `world/sign/…/self/in/into`; only M changes. The
  possible record is not the service effect; the factual observation requires
  source-backed receipt verification.
- **c64 vs c10:** the receipt report and the reviewer/destination claim have
  different F/S/M/O/R/D nature. An acknowledgement link is evidence relating
  records, not another coordinate or an effect.

The c24/c8 and c80/c64 contrasts are arithmetic checks on fixed positions.
The action, identity, receipt, and recovery predicates are additional typed
relationships; XOR does not create them.

## Evidence references

- System admission and guard cases: `notes/system-admission-guard-contract-001.md`,
  base operand guard run `20261204T085119569454Z`; prefix and reopened-log
  replay runs `20261204T101941650514Z` and `20261204T102255408012Z`.
- MAKE Join stage: `notes/make-join-stage-contract-001.md`, native stage run
  `20261204T063209305633Z`; integrated Stream/MAKE candidate bridge run
  `20261204T065542018876Z`.
- MAKE Store promotion: `notes/store-promotion-stream-contract-001.md`, run
  `20261204T072341423496Z`.
- Publish draft projection/build: `notes/publish-provenance-lens-boundary-001.md`
  and `traces/digest-join-reader-001/results.json`, Reader run
  `20261204T100703732108Z`; no Genero adapter is implemented.
- Future external delivery: `traces/publish-receipt-001/results.json` and
  `traces/r3-publish-ack-001/results.json`, simulated-provider run
  `20261203T041749292987Z`; the provider itself was not live.
- Pack/rule implementation boundary: `design/stream/authority-and-packs.md`,
  `design/stream/loom.md`, and `docs/loom/LOOM-DESIGN-v0.1.md`.

## Remaining work before Reader architecture

1. Define the Pack declaration grammar and deterministic evaluation semantics
   for cross-record predicates, including pinned Pack/evaluator versions and
   historical BIND behavior. The candidate prior-prefix/reopen rule is in
   `notes/genero-pack-rule-replay-contract-001.md`; BIND-version replay is not
   yet exercised.
2. Specify how Genero handles a Stream-valid but Pack-invalid record without
   letting competing Readers disagree about canonical Genero state.
3. Resolve the current Dispatch/Run/Digest attribution gap described in
   `notes/dispatch-run-digest-current-contract-001.md`: unique per-invocation
   identity, positive process-start evidence, terminal outcome, and ownership
   mapping must precede any c98/c99 assignment.
4. Close production identity and receipt gaps for an activation slice; retain
   the evidence grade for every profile so simulations are not mistaken for
   live integrations.

Only after these composition, authority, evidence, effect, and recovery
semantics are settled should the simple log-viewing Reader and the broader
Genero interface questions be revisited.
