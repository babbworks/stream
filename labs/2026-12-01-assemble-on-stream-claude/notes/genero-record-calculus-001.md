# Genero record calculus — first composition program

Date: 2026-12-02
Status: working analysis; not a Stream design decision, Pack implementation, or owner-approved architecture.

## Naming and scope

**Genero** is the codename for the alternate work system. **Stream** remains
the name of the record system. Genero is being explored as a system whose
operational core is Stream's proposed 128-position relation table, evaluated
through typed operands and compositions. The table is proposed design work;
the current 24 November Rust build does not implement its 128 positions.

This inquiry asks how operations can be calculated from record relations and
how compositions preserve identity, authority, evidence, and effects. It does
not assign a business verb to every cell. The Stream design explicitly says a
coordinate is not enough to determine meaning: operands, active definitions,
frame, and evidence contribute. Phase remains separate from F/S/M/O/R/D.

## Which 128 table is the current comparison baseline?

The latest complete re-asking found in the fetched local Stream refs is the
published lab `2026-11-30-primitives-verbs-lineage-muse`, especially
`artifacts/verb-table-0-127.html` and `notes/verb-batch-4-11.md`,
`notes/verb-batch-12-63.md`, and `notes/verb-batch-64-127.md`. It asks each of
the 128 coordinate positions afresh, with a candidate verb, earning behaviour,
scene, and draft orchestration rule. Its verdict totals are 51 agree, 65 fill
open, 7 differ, 3 split, and 2 rename. The lab remains **open**: these names
are proposals, not owner-adopted Stream definitions. It records six unresolved
frame/world re-asks and three homonym-versus-one-act decisions. Its stated
empirical support is thin (only two GRANT and one ACK frame-half entries in
the corpus; no world-half verb in the corpus).

The registered design page's `DIGEST.md` table is an earlier baseline (51
ZAKO verbs at positions, 35 names proposed there, 42 open). The new lab's
freshly re-asked table is the better primary candidate vocabulary for Genero
analysis, while the DIGEST table remains lineage and comparison evidence. The
coordinate system itself is shared; names, status, and orchestration rules
must be taken from the chosen table revision. The candidate names have now
been joined to the confirmed composition coordinates, with open verdicts and
unresolved decisions preserved. Testing the earning behavior and complete
operation signatures remains ahead.

Fresh remote check on 2026-12-04 confirms this remains the latest published
128-position artifact in the fetched refs: `origin/main` is at `0a26d6c`, the
table's last content commit is `ab658595d8930323bd07739d543817326f494ad1`,
and the remote file SHA-256 matches `published.json` exactly
(`5d37379c234f01fd6ad3d4136396242f1fd462c1bd51052a0d3afcc3a4fb001f`). The
published lab is still open; its proposals are not owner-adopted. The earlier
64-position table is retained only as a related phase/lineage reference, not
as Genero's candidate vocabulary baseline.

### Reconciliation against the confirmed Assemble positions

The follow-up reconciliation parses all 128 candidate rows and recomputes
each row's expected frame/world, sign/substance, fact/possible, self/other,
relation, and direction from its numeric coordinate. All 128 position strings
match the encoded bits. This verifies that the published table retains the
header nature for every candidate; it does not prove each proposed behavior
earns those bits. A further six-pair probe checks that a single-axis change
has a different candidate and earning description: F c0 OPEN → c64 CAPTURE;
S c64 CAPTURE → c96 ACT; M c64 CAPTURE → c80 STAGE; O c64 CAPTURE → c72 JOIN;
R c64 CAPTURE → c66 JOURNAL; and D c2 CREATE → c3 SUPERSEDE. Each pair differs
in exactly the named coordinate bit. These are reviewable candidate
distinctions, not proof that the proposed meanings are formally sufficient.

**Owner-confirmed invariant for every 128 position (2026-12-04):** its
candidate verb and any Genero composition must preserve the complete
F/S/M/O/R/D nature encoded by its coordinate. The bit assignments are the
stipulated header conventions; once those conventions are fixed, they
constrain what an operation can mean. They are not decorative labels that can
be overridden by a convenient business interpretation. A candidate whose
earning behavior contradicts its position is a mismatch to resolve. The
operation's operands, evidence, and composition must earn every axis it
claims; a correct displayed bit string alone does not prove that. Phase
remains separate from these six axes. This preserves the user's explicit
requirement that the 128 positions remain the primary calculus for Genero.

The 28-row synthetic work-cycle now independently decodes the header facets
from each positioned coordinate and asserts that each trace row preserves
all six exact values, in addition to checking the 128-coordinate round trip
and the candidate label/verdict. This is a structural invariant test; it
does not prove that the proposed earning prose or a real workflow behavior
semantically earns those facets. Evidence: `20261203T045314258211Z`.

Across the 13 positioned rows in the six owner-confirmed Assemble compositions,
the candidate vocabulary aligns as follows: 10 `Agree`, 1 `Fills open`, and 2
`Split`. c2 CREATE, c10 ATTEST, c12 GRANT, c64 CAPTURE, and c72 JOIN are all
`Agree`; c8 ADMIT fills a formerly open position; c3 SUPERSEDE is marked
`Split` against AMEND. That split is useful for Genero: it proposes that a
claim leaving current standing is a pure supersession, while AMEND may combine
SUPERSEDE with CREATE. The owner's confirmed c3 mapping stays the study's
confirmed coordinate composition; the candidate table's `Split` verdict is
kept visible and is not resolved here.

### Candidate operation contract: CREATE + SUPERSEDE

The next domain harness tests the c2/c3 split. They share F/S/M/O/R and differ
only in D (into versus out of). The fresh candidate table reads c2 as a new
identity with properties and c3 as an existing claim leaving current standing.
It proposes AMEND as their composition; WITHDRAW is a still-open c3 reading
when no successor exists.

The harness assumes the design page's candidate Register rule: one current
value per property, retained history, supersession rather than deletion. Under
that proposed contract, AMEND must target the current claim, preserve its
subject/property, introduce a new claim identity/value, and move current
standing to the successor while retaining the prior claim and link. A CREATE
for a different property succeeds independently; a competing value for an
already-current property is refused outside the replacement composition.
Missing or stale targets, mismatched subject/property, and duplicate successor
identity refuse without changing state. The no-successor case is exercised as
candidate WITHDRAW only; no adopted name or contract is inferred.

The grouped c2+c3 operation replays from the same prefix to the same standing.
An injected failure between its constituents returns no partial group in the
harness. This is a required Pack or service composition rule, **not** evidence
that Stream's current storage appends the two entries atomically. Their visible
prefix and storage guarantees remain open. Phase is left unassigned. Evidence:
`20261203T040655901083Z`; source and records are in
`experiments/assemble-map/traces/candidate_state_calculus_test.py` and
`candidate-state-ops-001/`. The first run (`20261203T040630693582Z`) exposed
guard-order ambiguity; the corrected model checks target signature before
current-standing status.

### X1: retries across an external effect

The next synthetic service/provider harness uses the owner-confirmed X1 gap,
which remains a domain contract with no coordinate assignment. A stable key
binds the destination and canonical payload hash. After a provider applies an
effect but its acknowledgement is lost, a restarted service looks up the
provider's durable receipt before any re-application. An identical request
returns that receipt; changed payload or destination under the same key is a
conflict. If the provider supports neither idempotency nor lookup, the safe
result is an unresolved/manual-reconciliation state rather than another
attempt. The experiment yields one effect under lookup support and stops with
an explicit uncertainty under a weak provider.

This is a single-threaded in-memory protocol model. It does not prove atomic
request persistence, concurrent check-and-append, or a real provider's receipt
durability. Exactly-once external behavior depends on provider contracts; no
Stream verb supplies it. Evidence `20261203T041052938104Z`; see
`experiments/assemble-map/traces/external_effect_retry_test.py` and
`external-effect-retry-001/`.

### P1 composed with provider recovery

The P1 receipt experiment now joins that retry seam to the published c12 →
c64 → c10 composition. The c12 grant binds destination, artifact hash, and
request key. A simulated provider applies once and loses its reply; service
restart recovers the provider receipt by the same key. Its provider reference
then supplies the receipt ID carried in the domain c64 arrival and c10
acknowledgement. The same receipt and artifact identity are used in the r3 log
form, which still passes 27/27 conformance vectors and 46 Reader unit tests.
Retry bookkeeping stays unpositioned; the evidence kind `acknowledges` remains
an unpositioned link to the c64 arrival. Evidence:
`20261203T041749292987Z`; outputs are in
`experiments/assemble-map/traces/publish-receipt-001/`.

This composition proves consistency across the synthetic provider contract,
domain receipt guards, and the exercised r3 record form. It does not prove a
real Publish effect, provider idempotency, atomic service persistence, or
end-to-end execution by Assemble. In particular, the Reader validates the
entry shape and link, while the grant and payload-hash binding remain service
checks. The original proof of arrival still comes from the destination-side
receipt contract, not from the coordinate alone.

### Dispatch membership and execution permission in the full trace

The full synthetic work-cycle now carries the source-described distinction
between Dispatch assignment and Mach's native run gate. It records membership
at c8, leaves the Run lifecycle itself unpositioned, then records a c12 grant
bound to the exact Run ID, recipient, frozen Dispatch hash, `execute` action,
and one-run validity. A Run is represented as waiting after assignment and
active only after that scoped grant. Wrong Run and Dispatch bindings refuse;
the execution grant carries no Join permission.

c8 and c12 preserve F/S/M/O/D exactly; their only difference is R (`in`
membership versus `may` permission). Thus membership does not imply authority,
and permission is a distinct relationship to a specific execution. This is a
candidate Genero mapping grounded in the source-described Assemble/Mach
contract, not an owner-confirmed mapping of every Dispatch operation or a live
Mach API result. Evidence `20261203T042007243823Z`; the earlier composed 20-row trace
is in `experiments/assemble-map/traces/genero-work-cycle-001/`.

### Nested provider-process lifecycle: candidate c98 → c99

The next source-backed seam is narrower than the native Run lifecycle.
Assemble's `make/docs/regional-routing.md` says the applied route creates an
actual Mach Run and stops at its before-run gate; the approval check requires
that exact native Run to be active and running, and the immutable submission
receipt's cached `waiting-approval` status is not current authority. The
architecture map's D2-067 record says Mach separately emits
`agent.process.started` and `.completed` or `.failed` events, each with an
event ID, Run ID, and opaque process ID. The primary Mach event-schema source
was not present in the local checkout, so those process-event fields remain
source-map-backed rather than independently reverified here.

The harness therefore leaves the outer native Run lifecycle unpositioned and
models one provider process nested within that Run. After the exact c12 grant
and active native Run observation, the process starts at candidate c98 START;
the same process ID finishes at c99 FINISH. Both are instant lifecycle claims
in this candidate table. Their full nature is `world · substance · fact · self
· is · into` and `world · substance · fact · self · is · out of`: only D
changes, moving this process from underway to ended. The parent Run ID and
Dispatch hash remain attached as operands. A failed process also reaches c99,
with `outcome=failed`; FINISH records that the process ended, not that the
research objective succeeded or the returned evidence was accepted. The
separate phase field remains explicit as `instant`; interval begin/end phases
are not inferred from START/FINISH.

The transition fixture refuses process start without the exact approved
grant or before native Run status is active, refuses finish before start or
for a different process ID, and distinguishes succeeded from failed terminal
outcomes at the same c99. This is a candidate mapping, not an owner-adopted
definition or real Mach trace. The Run, Digest receipt, and Digest review
remain separate lifecycle/contract questions. Evidence:
`20261203T050345946193Z` and `20261203T050532803035Z`; the focused branch
fixture is `experiments/assemble-map/traces/run-lifecycle-001/`.

### Digest receipt and review

The Assemble worked-path note says MAKE verifies the returned package and
records a separate package review; it calls for checking file bytes and typed
returns, while distinguishing receipt validity from factual acceptance
(`notes/release-note-model.md`). The full synthetic trace now represents those
as two unpositioned records. The receipt binds the exact Run, frozen Dispatch,
artifact bytes hash, typed-return hash, and schema version. The review binds
the complete Digest hash and records `accepted-for-Join`, a downstream
eligibility decision rather than a claim that every returned fact is true.
Join's proposal hash must equal the reviewed Digest hash.

The harness refuses a different Run, changed typed return, unsupported return
schema, and review of a changed Digest. These are candidate service/Pack
guards; the 128 table has not supplied a confirmed coordinate composition for
Digest receipt or package review, so both remain unpositioned. It uses
synthetic bytes and hashes and does not run MAKE or authenticate the reviewer.

#### Candidate placements checked against the source contract

Every candidate placement must preserve the full bit-defined F/S/M/O/R/D
nature, including who owns the subject. A useful workflow label or a matching
verb name cannot compensate for an axis mismatch.

MAKE's `receive` verifies the frozen Dispatch and returned result, creates an
immutable Digest manifest, and updates its native control records. The
manifest is authored by MAKE about its own intake and verification work. This
makes c66 JOURNAL (`world · sign · fact · self · is · into`) a plausible
candidate for the service-authored Digest report. It is not the external
returned artifact, whose arrival is already modeled at c64 CAPTURE. Whether
the Digest has JOURNAL's “standing until superseded” character, or is better
understood as an immutable receipt/event requiring another position or an
unpositioned service object, remains open. The source establishes immutable
bytes and replay binding, but does not settle the table's earning rule.

The new composed fixture sharpens this candidate to `c64 CAPTURE → c2 CREATE
→ c66 JOURNAL → c10 ATTEST`. MAKE's `receive` verifies a returned package,
creates/uses one Digest control identity per Dispatch attempt, then writes an
immutable manifest and binds its exact hash; review records
`reviewed_sha256` against that manifest. The modeled c64 step captures the
world-sourced return in MAKE's intake boundary but creates no Digest identity.
c2 creates that new MAKE-owned identity (frame, with no `src`); c66 writes the
source-backed manifest-hash report on the same self-owned subject (world,
with the selected worker actor in `src`); c10 records the authenticated
account's separate review of the exact hash (other). c2 and c66 differ only
in F, while c64 and c66 differ only in R (`in` versus `is`); the operations
also have different typed subjects, so this coordinate contrast does not
claim that CAPTURE directly writes a property. The two c12 setup grants
appear before the service records: 709 scopes the writer to this log, and
706 scopes it to the authenticated reviewer. They remain distinct from J1
stage and S1 promotion grants.

This remains a candidate composition, not an adopted mapping. MAKE's
`verify_result` binds the return to the Dispatch and checks every file hash,
but it does not prove that the selected tool/machine actually produced the
result. The c66 `src` in the fixture is therefore a declared source from the
frozen Dispatch, with authentication explicitly unestablished. This limits
what the source-backed report can assert even when its six position facets
are preserved. The harness checks all six exact nature values for c64, c2,
c66, c10, and both c12 grants; it covers missing arrival/identity/source,
wrong owner, changed return or manifest, self-review, forged reviewer, hash
mismatch, and missing 706/709. Latest evidence: stable full-composition rerun
`20261204T030139695815Z` (prior four-position pass `20261204T025826059862Z`;
earlier three-position pass `20261204T025254275145Z`); the three earlier fixture failures are
kept as `20261204T025148667197Z` (grant row omitted `holder`),
`20261204T025215144432Z` (expected refusal prefix was stale), and
`20261204T025234911382Z` (same assertion-order issue for the forged reviewer).
They exposed test-fixture mismatches, not Stream or MAKE behavior. Source:
`experiments/assemble-map/traces/digest_identity_journal_composition_test.py`.

MAKE's `review` records a named reviewer, a decision, and the exact Digest
hash reviewed. That resembles c10 ATTEST (`frame · sign · fact · other · is ·
into`) if the reviewer asserts a fact about a Digest owned by another actor,
with the hash as evidence. This is only a candidate: the reviewer-to-Digest
ownership relation must be explicit before `other` is earned. The supported
Returns Console path gets the reviewer from `review_requests.auth.session`,
which validates an enrolled local Unix account, binds it into the previewed
plan, and rechecks it on apply (`assembly/returns_console.py`,
`assembly/review_requests.py`). Its identity is account-bound; people or
processes sharing that OS account share the trust boundary. The lower-level
`pipeline.review` API only requires a nonempty reviewer string, so the
authentication guarantee belongs to the call path, not that function. Also,
`accept`, `rework`, and `reject` are workflow outcomes. c10
could carry an attributed review claim, but cannot by itself define the
status transition or authorize a later effect. An accepted Digest enables a
proposal-only Join request; it does not approve individual facts or grant
Store writes, so this source does not justify adding c12 GRANT to the review
composition.

The operand-level fixture supplies `rec`, `for`/actor, subject owner,
authenticated reviewer, exact evidence hash, and outcome. The Stream kernel
defines actor as `for`, else `rec`, and O as whether `owner(s) != actor`
(`spec/versions/v0.1b.md` §5.2; owner decision d-029). Thus c66's `self` bit
requires the actor performing the Digest report to own its subject; c10's
`other` bit requires the review actor to differ from that owner. Recorder and
actor are represented separately in the fixture. Accept, rework, and reject
all pass the candidate c10 shape as attributed review claims, with required
reasons on rework/reject kept as decision operands. Five mutations refuse:
unauthenticated reviewer, self-review, changed Digest bytes, reasonless
rejection, and c66 actor not equal to owner. The first fixture pass
(`20261203T051822930731Z`) tested the comparisons without explicit `rec` and
actor fields; the corrected, spec-grounded pass is
`20261203T052101397692Z`, rerun after tracing the supported account-bound
Returns Console path as `20261203T052844995628Z`. The latter uses the
documented `unix:host:uid:login` identity shape but does not exercise a live
session. Records and results are in
`experiments/assemble-map/traces/digest-review-position-001/`, with the
fixture at `experiments/assemble-map/traces/digest_review_position_test.py`.

This strengthens the candidate composition but does not establish its
semantic earning rule or assign either position. The supported Console call
path authenticates the reviewer as an enrolled local Unix account and binds
that principal through preview and apply; it does not identify individual
people behind a shared account. The Stream adaptation still needs a precise
mapping from the native writer to `rec`, the authenticated reviewer to `for`,
and the Digest subject's owner in the Register. The fixture also does not
decide whether an immutable Digest manifest earns JOURNAL's proposed
standing-fact behavior, and it does not model a Stream Reader or Pack. Keep
receipt/review unpositioned in the composed cycle until those actors and the
candidate earning rules are reviewed. No J1 stage c12 is inferred: acceptance
only enables a proposal-mode Join request, not authority to stage, write the
Store or factually accept each return. Independent c12 grants that let the service
write to Stream and record for the authenticated actor are recorder
prerequisites, not authority to stage or promote business data.

**Checkpoint:** the Pack BIND → separate 709/706 setup sequence and the
Digest `c64 → c2 → c66 → c10` candidate composition are now exercised in
synthetic fixtures and shown in the review page. They do not make the current
Rust path safe for a non-root recorder: 709 enforcement is absent and the
`actor`/`for` mapping is unresolved. The owner still needs to choose a
service-principal credential model and declare Digest/Join subject owners.
Next independent work: extend the source-grounded Run → return arrival chain
with executor identity, authentication limits, partial receipt, replay and
recovery. Keep setup grants separate from J1/S1 business grants. Reader and
View architecture stays deferred.

### Digest → Join → staged bay → production boundary

MAKE's `pipeline.join_request` requires an accepted Digest and emits a
hash-bound handoff with `mode=propose-only` and a reminder that existing
record decisions remain required. `propose_join` verifies that the proposal
references the same Digest, Dispatch, and digest hash, then registers the
Join proposal `in-review`; its preview reports proposed writes without
applying them. `review` separately checks the Join proposal bytes and that the
Digest remains accepted. `release` requires both reviews and the exact
proposal hash, then emits authorization for `staged-bay-only`; its returned
contract says production merge is a separate owner action. The route stage
then calls Join to populate its isolated bay. These operations are in
`make/assembly/pipeline.py` and `make/assembly/regional_route.py`; the
source-level boundary is also stated in `make/docs/local-pipeline.md`.

The test preserves the two decision subjects: the Digest review c10 is only a
candidate placement and enables proposal generation; J1's owner-confirmed
c10 is a separate claim about the exact Join proposal. It also applies the
Stream v0.1b recorder guards: a non-root service recorder needs c12 authority
to write to the log (709), and a distinct c12 `record` grant over the named
`for` actor (706). Those setup grants are separate from J1's c12 stage grant.
J1's grant scope binds the exact proposal hash and baseline hash; its holder
is the subject and a distinct grant actor preserves c12's full
`frame · sign · fact · other · may · into` nature. The c10 review retains
`frame · sign · fact · other · is · into`. Seven refusal cases cover an
unaccepted Digest, stale reviewed bytes, missing or mismatched stage
authority, stage-grant reuse for production, and missing log-write or
record-for rights. Corrected evidence:
`20261203T054035790210Z` (prior corrected pass
`20261203T053649259116Z`); records and
results are in `experiments/assemble-map/traces/digest-join-composition-001/`,
with the fixture at `experiments/assemble-map/traces/digest_join_composition_test.py`.
The earlier five-refusal pass remains `20261203T052854324541Z`.

### Phase assessment for the Digest → Join composition

Phase remains independent of F/S/M/O/R/D. The fixture now carries a separate
`phase=instant` field, marked **proposed**, on each of its four positioned
rows. This is a semantic classification for Genero, not a claim that the
current 64-verb kernel implements the proposed 128-position table or its
header layout. Stream v0.1b §3.1 defines phase separately from `c`; §5.7 says
`is` sets or withdraws a property at an instant and `may` opens or closes a
grant at an instant or end. For these new factual claims and grants, the
candidate phase is instant.

The 706/709 recorder grants and J1's stage grant each describe a discrete
permission event. A grant's `valid` window constrains how long its authority
is live; it does not make the grant entry itself a begin/end interval. The
c10 proposal attestation is likewise a point claim about an exact proposal,
not the duration of the human review process. If review duration matters, it
belongs to a separately modelled activity; the attestation remains its own
instant claim. The 128-table batch notes also suggest that a sample-phase c10
could be called VERIFY. That is not this operation: these entries assert one
decision, rather than record a repeated verification series.

The actual isolated-bay staging effect remains a service boundary without a
positioned Stream record in this fixture; it remains unphased. No phase is
inferred from the verb label or coordinate bits. The trace stores
`phase_status=proposed` and each row's source-based rationale so the proposal
is visible apart from its bit-defined position. Final stable rerun:
`20261203T061231252746Z` (composition plus HTML generation; exit 0 with no
lab-file changes). The bootstrap/authority panel was later added to the same
HTML; its stable combined rerun is `20261204T021639640853Z`. Initial
edit-and-build runs, whose output changed the lab, are retained as historical
evidence:
`20261203T061003743248Z` (composition) and `20261203T061013432981Z`
(readable page).

### Identity mapping: current MAKE evidence

The source inspection narrows the open question. MAKE configures
`writer_host=deb` and a `native_writer` boolean, then gates the integration by
host name. This is a machine-level permission check, not an identity for the
process that records Stream entries. No dedicated writer actor or OS service
account is declared by `regional_route.configure`; the fixture's
`service:make-writer` is synthetic and must not be treated as source evidence.

The supported Returns Console has a stronger reviewer identity: it derives
`unix:<host>:<uid>:<login>` from the authenticated local OS account, checks
that identity against the enrolled reviewer list, pins it in the previewed
request, and rechecks both the session and exact request at apply. This is a
sound candidate for Stream's `for` actor. Shared Unix accounts still share
the trust boundary. The request separately stores `writer=writer_host`, which
confirms that the current writer field is only `deb`, not the recorder's
principal.

The source does not declare Stream identities or Register ownership for the
Digest and Join proposal subjects. Therefore three identities must stay
separate in the Genero adapter contract: the stable Stream writer principal
(`rec`), the authenticated reviewer (`for`), and the declared owner of the
subject whose claim is being made. The 706 `record for` grant binds the
writer to the reviewer; 709 grants that writer permission on the log. Neither
is implied by `writer_host`, by successful local authentication, or by a
J1/S1 business grant. The identity-binding contract is now specified and
exercised synthetically; remaining decisions are the service-principal
credential model and Register ownership declarations. Source inspected at
MAKE `f670eb493f848a8aa4b121b7f294b97a4cc2cc9c`: `assembly/regional_route.py`
(`configure`, `check_writer`), `assembly/review_requests.py`
(`principal`, `enrolled`), `assembly/returns_console.py` (`preview`, `apply`),
and `assembly/question_requests.py` (`check_writer`).

#### Recorder identity contract probe

The synthetic candidate adapter contract now checks this identity split
against the published 128-position candidate table. MAKE-authored Digest
report c66 accepts only when the authenticated service recorder is also the
Register owner of the Digest subject and world-side source evidence is
present. Reviewer claim c10 accepts only when `for` matches the authenticated
account principal, that principal differs from the Digest owner, and the
recorder has a separate active 706 right to record for it. Both require an
active 709 right for the exact log. The test reads c10 and c66 facets from
`positions-128.csv` and checks all six values, so these identity rules cannot
quietly change their F/S/M/O/R/D nature.

Eleven cases cover the two candidate successes; missing Register ownership;
ownership that conflicts with c66's `self`; a changed native-writer host;
the `writer_host` string without a separately authenticated recorder;
missing or revoked 709; forged `for`; revoked 706; and two people behind one
Unix account. The shared-account case is deliberately reported as a limit,
not refused: MAKE authenticates `unix:<host>:<uid>:<login>`, so the source
contract proves an account, not an individual person. Evidence:
`20261204T023700860797Z`; source:
`experiments/assemble-map/traces/recorder_identity_contract_test.py`.

This is a proposed adapter contract exercised with synthetic identities, not
a live Stream write or MAKE integration. The source-derived host gate currently
allows native writing only on `deb`; it does not mint or authenticate a Stream
`rec`. The current Rust append path also lacks 709 enforcement, as noted above.
The probe therefore shows the contract Genero needs and the exact gaps before
it can be executed end-to-end. It does not resolve whether the owner wants a
host-bound service principal or a portable service principal with separately
authenticated deployment credentials; either choice must keep `rec`, `for`,
subject owner, and log identity explicit.

The current Rust authority boundary was checked separately. The existing
`authority_retries_and_gaps` test grants one host a `record-for agent:*` right,
then accepts two `MEASURE` entries from `scale:s1`, which has no grant in that
log. `check_entry` enforces admin authority for administrative verbs and checks
`record` only when an entry names a different `actor`; it has no 709 guard for
the writer's right to append to the log. Focused run:
`20261204T021117073209Z` (pass). The first attempt,
`20261204T011021174963Z`, failed before compilation because Cargo could not
resolve its crate download host; the retry with network access passed. This is
evidence about the current Rust API path, not a claim about a future v0.1b
reader or the proposed 128-position implementation.

The v0.1b guard names the actor in `for`, while this Rust path checks the
separate entry field `actor`. The source audit does not establish that those
forms are interchangeable; keep the current behavior and proposed 706 contract
as separate compatibility findings.

The Pack boundary was also exercised against the current parser: a Pack with
an actor `CREATE` declaration parses, while an otherwise valid `GRANT` line is
refused with `packs hold CREATE entries only` (`20261204T021429392551Z`, stable
rerun). The existing `packs_register_and_conflicts` scenario passed as
`20261204T021441677645Z`, confirming that valid declarations enter the
Register through BIND. These are 24 November Rust-build behaviors, not proof
of a Genero activation system. Together they support a bootstrap boundary:
Pack BIND establishes declarations; separately authorized log entries
establish recorder rights. Since 709 is absent from the current append guard,
the proposed two-grant setup is not yet executable end-to-end in that build.

The result is a proposed-bay stage only. It carries no production Store-write
authority and performs no write. S1 remains a distinct promotion contract.
The early hypothesis that its grant must bind the stage receipt is superseded
by the source reconciliation below: current MAKE promotion consumes an
accepted Join and exact Store plan, not the isolated stage bay. A Genero policy
may add staging as a prerequisite, but that would be an additional gate. The
existing Assemble route code itself does not append Stream c10/c12 entries;
this fixture tests the candidate composition against native service
boundaries. It is not a deployed Join, Store, Reader, or Pack adapter.

Source check: the MAKE code was inspected at `f670eb493f848a8aa4b121b7f294b97a4cc2cc9c`.
`assembly/pipeline.py` implements accepted-Digest `join_request`, exact-hash
`propose_join`, separate review, and `release`; `assembly/regional_route.py`
invokes Join staging only after release. `assembly/returns_console.py` and
`assembly/review_requests.py` authenticate and pin the local reviewer on the
supported returns path. The Join staging composition and the S1 Store promotion
composition remain distinct, as listed in `notes/gaps-001.md` §§4–5.

The readable sequence and position table are generated at
`experiments/assemble-map/view/digest-join-composition.html` by
`view/build_digest_join_composition.py` (current stable generation
`20261204T025946213379Z`; changed-output build `20261204T025932742213Z`). The
page lays out c64 return capture, c2 Digest identity creation, c66
source-backed manifest report, c10 exact-hash review, Pack BIND,
authenticated identity, Register owner lookup, separate 709/706 c12 setup
grants, and the distinct J1/S1 business grants. Earlier combined generation:
`20261204T025430418526Z`; earlier phase-only builds:
`20261203T061231252746Z` and `20261203T054047099791Z`. The native local
account principal is a candidate Stream `for` actor. `writer_host=deb` is only
a machine gate, not a Stream `rec` identity; the native writer needs a
separately declared, authenticated recorder principal. Register ownership for
the Digest and Join proposal is also undefined. The account-session path
authenticates an OS account, not an individual behind a shared login.

The full trace then carries Publish through the uncertain external-effect
boundary: the c12 grant scopes the destination, artifact hash, and request
identity; the service records the stable key and payload hash; a simulated
provider applies once but loses its reply; restart lookup recovers the same
provider reference; and c64 arrival records that receipt. The `acknowledges`
reference points to the arrival and carries the same receipt ID without
assigning a position to the evidence relation. Changed payload under the same
key conflicts; the separate X1 probe covers providers that cannot support
safe lookup or idempotency. This is still an in-memory protocol model, not a
real Publish effect or provider guarantee.

The 28-row trace models Store promotion recovery with a separate c12 grant
bound to the plan, baseline, and ordered Join identity; it does not include the
stage receipt as a native input. Its simulated database effect commits before
the Stream report, leaving exports pending; Store history repairs missing c72
and c3 reports in order. c72 reports the committed database result (it does
not perform the Store write), and c3 updates prior standing. Replaying the
repair creates no duplicates, a changed plan conflicts, and CSV/Git sync
completes separately. This is a protocol model. The later actual Store probe
in `files/experiments/assemble-map/notes/store-promotion-stream-contract-001.md`
executes native promotion, sync recovery, and receipt reconstruction; its
current evidence still uses synthetic Stream/identity binding and does not
establish a deployed adapter.

Each positioned row now carries its exact candidate name and verdict from the
reconciled `positions-128.csv` beside the six bit-derived header facets. This
makes the current proposal vocabulary visible in the composition without
turning an open name into an adopted operation definition. The underlying
published table remains `2026-11-30-primitives-verbs-lineage-muse`.

Current 28-row trace evidence: `20261203T050532803035Z` (prior 26-row trace:
`20261203T043330322446Z`; prior promotion
recovery pass: `20261203T043109705394Z`; prior Publish recovery pass:
`20261203T042744584346Z`; prior Digest-bound pass:
`20261203T042518039871Z`; initial Digest-shape pass:
`20261203T042352743249Z`).

For review, `experiments/assemble-map/view/genero-work-cycle.html` renders the
28 steps as a six-lane causal diagram and searchable table, with coordinate,
candidate label/verdict, full header nature, phase, operands, and evidence.
The main architecture map links to it. The standalone builder and latest
generation run are `view/build_genero_work_cycle.py` and
`20261203T050759887884Z`.

P1's `acknowledges` remains an unpositioned evidence kind in the confirmed
composition. The c10 row in P1 is the acknowledgement fact/carrier; the
`acknowledges` link from it to the exact c64 arrival stays in evidence, not a
coordinate of its own. The combined Genero trace keeps that reference
unpositioned too. See
`experiments/assemble-map/traces/genero-work-cycle-001/candidate-mapping.csv`
and its test result.

## Working system model

- A **Genero system** is an identified, versioned collection of compatible
  domain definitions, Packs, services, and presentation declarations. It has
  explicit dependencies and authority boundaries; it is not itself one Pack.
- A **Pack** is an immutable, hash-identified unit of declarations and, when
  the relevant language/runtime exists, rules and other definitions. Packs
  declare which system and capability set they belong to, their dependencies,
  compatibility, and activation conditions. A system can compose multiple
  Packs; a Pack can be reused only where its declared compatibility permits.
- **Stream** records adoption/activation and the work whose meaning those
  definitions govern. The exact record shape for system membership, Pack
  dependency, version selection, and activation must be tested rather than
  assumed from the current BIND mechanism.
- A **Reader** loads and interprets the active declarations for reading. It
  should not be treated as a service that executes arbitrary Pack code. The
  current Rust Reader folds the log and adopted declarations; Loom's language
  and runtime are proposals, not built behavior.
- **Lenses** are attributed projections or analyses of records. **Views** are
  user-facing workspaces that can compose Lens results and present controls.
  A command from a View is submitted to the service that owns the effect; the
  Lens does not own or route the action.
- A simple log-reading Reader and a responsive, malleable system interface
  could share the same parsing, validation, fold, and Pack-resolution core.
  Whether the latter is an extension, a separate shell, or a fork is a later
  architecture decision. Reader/interface design is deliberately deferred
  until the high-priority record compositions have been exercised.

This is a proposed Genero architecture, not a claim about current Stream Pack
semantics. Current packs are hash-addressed declaration files adopted by a
log; Loom's proposed application language compiles to Packs but is not built.

## First end-to-end composition to test

Use one synthetic work item with stable identities and content hashes. Carry
its causal links from an exact question revision through a delivered artifact.
For each step, record the candidate coordinate, phase, operands, input prefix,
authority, evidence, expected state change, refusal cases, and external effect
boundary.

| Stage | Current Assemble seam | Candidate Stream operation(s) | Contract or test obligation |
|---|---|---|---|
| Define intent | Question revision | c2 CREATE; c3 SUPERSEDE on revision | Stable question identity; exact revision hash |
| Approve intent | Question review | c10 ATTEST + c12 GRANT | Both records bind the same exact revision hash and reviewer scope |
| Compose work | Preparation bundle | c2 CREATE + c8 ADMIT per member; c3 SUPERSEDE on changed composition | Canonical member identity/order; old approval becomes stale after change |
| Authorize dispatch | Dispatch membership and native Run gate | candidate c8 membership, then c12 permission scoped to exact Run, recipient, and frozen Dispatch | Assignment is not execution authority by itself; enforce active grant and exact target |
| Execute and observe | Run/worker lifecycle | Run waiting/active transitions remain unpositioned | Distinguish request, attempt, tool outcome, observed result, and accepted result; test phases independently |
| Transfer result | Worker arrival | c64 CAPTURE + provenance link to frozen Dispatch | Verify recipient, bytes/hash, request identity, retry key, and receipt |
| Summarize and review | Digest/review | Exploratory c2 CREATE → c66 JOURNAL → c10 ATTEST; none is owner-confirmed | Preserve sources and uncertainty; review exact Digest content; keep declared worker source distinct from authenticated reviewer and resolve subject owner |
| Propose integration | Join proposal and review | c10 ATTEST + c12 GRANT scoped to proposal and baseline + c80 STAGE | Join commit rule must compare proposal hash, baseline hash, live grant, and isolated stage |
| Promote | Store promotion | c12 GRANT + c72 JOIN + c3 SUPERSEDE | JOIN membership/effect and prior standing are separate; cross-store atomicity needs a recovery protocol |
| Release and receipt | Publish | c12 GRANT + c64 CAPTURE + acknowledgement evidence | Exact artifact, destination, request, arrival, and acknowledgement linkage; external effect is not a log append |

The table combines the six compositions confirmed by the owner with additional
candidate seams that remain unconfirmed. Confirmed coordinates do not imply
that a current Pack enforces their domain contract. Dispatch membership and
execution permission now have a source-grounded candidate composition. Digest
receipt/review have candidate placements and identity guards, but remain open
because MAKE's Stream recorder and Register subject ownership are undeclared.
Run lifecycle remains a visible gap rather than being filled by analogy.

## Calculus test method

For each composition, model a state as a verified log prefix plus active
definitions, authority, and external-effect receipts. Define each operation as
a typed guard and update:

```text
op(state, operands, evidence) =
  refuse(reason)                         if guard fails
  accept(entry, next_state, effects)     if guard passes
```

Composition `B ∘ A` is valid only when A's typed output satisfies B's input
signature and B's preconditions hold against the resulting state. The test
corpus should include:

1. A valid trace through the full work cycle, with a source link at every
   service boundary and exact identities/hashes carried forward.
2. One-coordinate-at-a-time contrasts for F, S, M, O, R, and D. Each contrast
   must show a calculable consequence or record the bit as not yet earned for
   that operation; a changed label alone is not evidence.
3. Phase contrasts for instant, begin, end, and sample where applicable,
   separate from matrix coordinates.
4. Near-miss mutations: stale question, reordered bundle, wrong recipient,
   reused idempotency key with changed payload, expired/wrong-scope grant,
   mismatched Join baseline, partial Store promotion, wrong destination, and
   acknowledgement of another artifact.
5. Replay and prefix-cut checks. Replaying records may rebuild projections;
   it must not repeat effects. Recovery after a partial external effect must
   reconcile by stable identity and receipt.
6. Explicit unknown, conflict, refusal, and missing-evidence results. Lack of
   a record is not proof of a negative unless the scope is declared complete.

The first pass will use small synthetic fixtures derived from the existing
confirmed-composition probes, then extend them to the uncovered workflow
stages. A successful fixture demonstrates only its stated domain rule; it
does not prove universal 128-cell coverage or production readiness.

## Order of work

1. Complete the composition corpus and typed operation signatures for
   question, Preparation, Dispatch, run, Digest/review, Join, promotion, and
   release/receipt. Preserve the six owner decisions and mark every new mapping
   proposed until reviewed.
2. Test the relational/mathematical consequences of the 128 coordinates and
   phase, including combinations and invalid compositions. Do not optimize for
   labels or visual table coverage.
3. Tighten identity, authority, evidence, idempotency, effect receipts, replay,
   and recovery rules exposed by the corpus. Keep Stream-core requirements
   separate from Genero Pack contracts and service adapter responsibilities.
4. Revisit Genero's Pack/system model and log scope against the now-tested
   compositions and failure cases.
5. Only then scope the simple log Reader and the more adaptable system
   interface. They may share a Reader engine; user interface composition and
   Pack activation are separate questions.

## Genero system and Pack boundary (source-grounded hypothesis)

| Area | Current Stream evidence | Genero implication / open work |
|---|---|---|
| Pack identity | Pack bytes have a SHA-256 identity; the Pack header name is descriptive. The Rust parser accepts declaration CREATE rows, and `Log::adopt` stores the bytes then appends a BIND naming the hash. | A Genero system manifest should reference exact Pack hashes, versions, and dependency constraints, never names alone. |
| Adoption vs activation | BIND imports declarations at one log position and requires root/admin authority. It does not select a working system, resolve a full dependency closure, or activate executable behavior. | Specify a separately reviewable system manifest and activation transition after required Pack hashes and compatibility checks are satisfied. Keep activation's 128 coordinate unassigned until composition work earns it. |
| Pack vs authority | Current Pack parser accepts CREATE declarations only; GRANT/REVOKE are not Pack rows. BIND requires root/admin, while grants are separately authorized log entries. | A Genero system Pack or collection may declare identities and contracts, but cannot grant its own 706/709 write rights. Bootstrap must explicitly bind trusted declarations, then issue independently reviewed recorder grants; no authority is implied by Pack membership or activation. |
| 709 compatibility | v0.1b §5.6 specifies a write-right-to-log guard before append; current Rust `check_entry` checks admin operations and a `record` grant only when `actor != rec`. Its passing scenario accepts `MEASURE` from `scale:s1` without any grant. | Treat 709 as an uncovered Stream-core requirement for this implementation. Before a non-root Genero writer is trusted, bind authenticated `rec` to a log-scoped write grant, retain 706 as the separate `for`-actor grant, and add conformance cases for missing, wrong-scope, and revoked log rights. |
| Atomicity | A single Pack's declarations are applied through one BIND. Several independently adopted Packs create several positions; no all-or-none multi-Pack activation contract has been demonstrated. | Test interrupted installation and recovery. A single meta-Pack makes adoption atomic but reduces independent reuse; multiple Packs need a dependency closure and a distinct activation boundary. |
| Declarations vs behavior | Current Pack rows are declarations (units, profiles, views). Loom's rules/acts/screens remain proposals and the current log does not enforce them. | Pack presence must not imply that a service, rule, Lens, or screen is running. Define which service owns each effect and how its version/configuration is bound. |
| Lenses and Views | Built-in Books are pure folds. View declaration activation/registry and general execution are not established by current code. | Keep Lenses as attributed, versioned analyses/projections with method identity, input scope/prefix, parameters, and interpretation. Views are user-facing workspaces that may compose Lens outputs and offer commands; command execution still belongs to the authorized service. Reader implementation remains deferred. |
| Identity integrity | An isolated probe verified the stored blob filename equals the original Pack hash, substituted different valid bytes whose SHA-256 does not match that filename, then reopened the log. `Log::open` rebuilt the Register from the substituted declaration, while `verify()` returned no segment errors. | This is a reproduced Stream-core integrity defect: BIND replay does not verify that fetched bytes hash to the BIND's requested hash, and segment verification does not cover Pack blobs. Require hash equality on every Pack read, report missing/mismatched referenced blobs from `verify()`, and add conformance cases for substituted, missing, and malformed blobs. Evidence: `20261203T045125672109Z` (initial reproduction `20261203T044806258911Z`); probe source is `experiments/assemble-map/traces/pack-hash-replay-probe/`. |

Do not equate current kernel **BIND** with proposed 128-table c6 **ACCEPT**.
The candidate table labels c6 `ACCEPT` (verdict `Rename` from existing BIND)
and describes taking an offered quantity inside. Pack BIND is specifically a
hash-addressed declaration-bundle adoption and carries no such quantity. The
128 table is Genero's primary candidate calculus, so kernel bootstrap BIND
and c6 must remain distinct until a typed composition genuinely earns c6's
frame/world and other header axes. No Pack operation is assigned c6 by name
similarity.

This boundary note is based on `design/stream/authority-and-packs.md`,
`design/stream/one-log.md`, `crates/stream-log/src/pack.rs`,
`crates/stream-log/src/lib.rs`, `crates/stream-log/tests/scenario.rs`,
`spec/versions/v0.1b.md` §§3.1, 5.6, and 5.7,
the published 128-position candidate table,
and its coordinate decoder. The hash-mismatch result is specifically a
reproduced behavior of the current Rust implementation under the isolated
fixture, not merely a document claim. The probe does not test concurrent
mutation or establish a broader storage threat model.

## Source basis and limits

- Stream `design/stream/relations-and-matrix.md`: six coordinate axes, phase,
  operand/definition/frame/evidence interpretation, and open proof obligations.
- Stream published lab `2026-11-30-primitives-verbs-lineage-muse`: freshest
  full 128-position re-asking located so far; complete as a candidate table,
  open and not owner-adopted. `origin/main`'s DIGEST is older vocabulary.
- Stream `spec/versions/v0.1b.md` §§3.1 and 5.7: current 64-verb phase
  reference used to assess discrete claims and grants; it is not an
  implementation of the proposed 128-position header.
- Stream published 128-table candidate, `notes/verb-batch-4-11.md`: its c10
  discussion names VERIFY as a possible sample-phase interpretation; this is
  a candidate distinction, not an adopted phase mapping.
- Stream `design/stream/authority-and-packs.md`, current Rust Pack code, and
  `docs/loom/README.md`: current hash-addressed declaration Packs and BIND
  adoption versus proposed Loom language/runtime.
- Assemble lab `notes/gaps-001.md`, `notes/pack-rules-001.md`,
  `notes/contract-enforcement-001.md`, and the six owner-confirmed compositions.
- Assemble lab `notes/log-boundaries-and-volume-001.md` and
  `notes/log-topology-failure-001.md`: candidate boundaries, unresolved
  topology, failure cases, and absent representative production-volume data.

All mappings beyond the six confirmed compositions remain candidates. No
production authority, topology, service migration, or Reader architecture is
chosen here.

## S1 scope reconciliation (2026-12-04)

Earlier wording in this note proposed binding S1's c12 to a c80 stage receipt.
That is an optional stricter Genero policy, not current MAKE behavior. Source review of MAKE's current
`assembly.promote.build_plan` and `plan_join` shows that `store promote` reads
accepted Join proposals against the Store snapshot and has no bay or stage
receipt input. Native c12 grants Store actions; it cannot itself carry the
exact plan hash, Store baseline, and ordered Join/proposal hashes as generic
body fields. The Genero Pack must bind the verified review to a separate
identity-bearing plan record or enforce that binding at the service boundary.
The Store-generated promotion ID appears only after commit. The owner-confirmed
coordinate relationship c12→c72→c3 is unchanged. A requirement that J1 c80
must precede S1 is a separate Pack/service-policy choice that would add a gate
to current MAKE behavior. The two alternatives are compared in
`files/experiments/assemble-map/notes/stage-promotion-composition-001.md`; the
current-source reconciliation is in
`files/experiments/assemble-map/notes/s1-stage-scope-reconciliation-001.md`.
