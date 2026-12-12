# Assemble on Stream

## Question

What would Assemble's services record in Stream logs, how much would that be, which parts of the Stream standard does that exercise or strain, and what should each Assemble service change to use Stream well?

## What was done

- Built `assemble-128-crosswalk.csv` and a readable browser view covering 24 Assemble seam events: 17 candidate positions and 7 explicit gaps. Each candidate shows F/S/M/O/R/D and its proposed meaning; phase remains a separate field. A generator verifies the full 128-row coordinate encoding.
- Reframed the primary view as `view/matrix.html`: a 16-by-8 grid of all 128 coordinate combinations, grouped by F/S/M/O and then R×D. Relation questions and the independent fact/possible and direction axes are visible; proposed verb names are faint lookup references. Assemble events annotate candidate cells, while unassigned cells remain blank.
- Reconciled the crosswalk with the owner's confirmed gap compositions. The new `assemble-128-compositions.csv` and `view/compositions.html` show six confirmed compositions as position sequences plus domain rules; X1 remains the only domain-contract gap. The crosswalk now marks 14 single-position candidates, 7 composition parts, 6 composed seam events and 1 domain gap. The matrix links all position parts to their composition records.
- Wrote `proposed-128-002/assemble-proposed-128.jsonl` as a synthetic record-level thought experiment. It tests revision-bound review and keeps STAGE (possible, membership unchanged) separate from the unmodelled promotion decision. It is not an implementation of a Stream reader or approved pack.
- Tested the Preparation → Dispatch boundary with two controlled coordinate contrasts: c24→c8 changes only M (possible invitation to actual membership), and c8→c10 changes only R (membership to property claim). The record trace confirms exact question and bundle reviews are independent; changed question content stales the question snapshot/review, and refreshing the composition requires a new bundle review. Evidence run: `20261202T064114138230Z`.
- Tested Dispatch assignment against Mach's execution gate. c8→c12 holds F/S/M/O/D fixed and changes only R (assignment membership to scoped permission). The synthetic record checks refuse execution for assignment alone, a waiting or terminal run, and a mismatched run; exact active approval passes, without conferring Join authority. Evidence run: `20261202T064410620212Z`.
- Tested the frozen Dispatch transfer envelope against recipient, file hashes and retries. The synthetic record reuses one receipt for the same execution identity/payload, refuses a wrong recipient and tampered bytes, and rejects changed content under the same identity. The worker captures a verified arrival at c64 with a `records` provenance link to the frozen Dispatch; the physical copy is outside the log, and idempotency remains a domain contract. Evidence run: `20261202T133558271109Z` (the first pass is preserved as `20261202T132712713765Z`).
- Exercised the owner-confirmed Join composition at its baseline guard: c10 claim + c12 grant scoped to proposal/baseline hashes, then c80 isolated staging. Matching hashes create one stage record; stale baseline, changed proposal, missing claim or missing grant refuse without an additional stage. Production remains separate. Evidence run: `20261202T133824181661Z`.
- Worked through the seven crosswalk gaps (2026-12-02, by muse, at the owner's request; analysis in `notes/gaps-001.md`, record test `experiments/assemble-map/traces/gaps_test.py`, evidence run `20261202T070221603374Z`). Six resolve as typed compositions of existing positions plus a domain rule: Q2 approval is ATTEST c10 + GRANT c12 scoped to the revision hash; B1 hash binding is CREATE c2 + ADMIT c8 per member + SUPERSEDE c3; D1 transport is CAPTURE c64 + a `records` link to the Dispatch; J1 Join approval is ATTEST c10 + GRANT c12 scoped to proposal hash + baseline hash, with the baseline check as a Join-service commit rule; S1 promotion is GRANT c12 + JOIN c72 + SUPERSEDE c3, with cross-store atomicity named as a domain protocol, not a kernel guarantee; P1 delivery is GRANT c12 + CAPTURE c64 + the r3 `acknowledges` kind. X1 (identical retry) is a confirmed gap: it needs a domain contract (stable key, replay, conflict), not a position; the kernel supplies only the 611 exact-duplicate refusal. The six compositions were confirmed as correct by the owner on 2026-12-02; each still needs its Pack rule written before it can be claimed to run.
- Probed P1 as a repeatable record contract in `experiments/assemble-map/traces/publish-delivery-001/`: GRANT c12 scopes release to the exact artifact hash and destination; CAPTURE c64 records the matching arrival with a provenance link; the harness uses an ATTEST c10 carrier for the `acknowledges` evidence kind, without assigning that evidence kind a coordinate. Four deliberate mutations (wrong destination, tampered hash, wrong request id, wrong acknowledgement target) were refused. Evidence run: `20261202T155811765418Z`. That harness is a domain-level check; direct r3 reader conformance is separately recorded below. A-089 needs a precise effect/receipt contract, and Publish currently only builds unpublished drafts.
- Drafted six coordinate-based Pack rules and a separate X1 retry contract in `notes/pack-rules-001.md`. Each draft names coordinates, operands, required evidence, authority scope and domain guards; open implementation limits stay explicit. They are not adopted or executable.
- Probed B1 and S1 in `experiments/assemble-map/traces/bundle-promotion-001/`: B1 hashes the full canonical document, preserves member order, changes hash after member mutation/reorder (staling review), and refuses duplicate question IDs, matching the checked Preparation implementation. S1 models the documented database commit plus recoverable CSV/Git export state and repeats sync idempotently. It does not execute Store Promote/Sync/Rollback; Plan 29 records AT8 pending-export recovery and AT9 rollback passing on a rehearsal clone. Current evidence run: `20261202T160912469305Z`.
- The first S1 harness attempt (`20261202T160717898586Z`) failed because the mock sync equated database state with the CSV/Git representation. The corrected model keeps each materialization distinct and tests repeated sync; `20261202T160747465128Z` passes. This was a test-harness mismatch, not evidence of an Assemble service failure.
- Derived per-seam record formulas from the six owner-confirmed compositions, with source-required bundle review and X1 kept outside confirmed totals. `log-volume-001.csv` and `view/log-volume.html` distinguish confirmed coordinates from evidence-only rows and expose JOIN aggregation as an open volume variable. The page also counts rows in four saved synthetic probes as a calibration; these are test fixture sizes, not observed Assemble usage or byte volumes. Evidence run: `20261202T162407790530Z`.
- Compared a shared log and two owner-scoped logs for the same three synthetic Preparation → worker-arrival events. Both retain the same event bodies and count; shared gives one explicit total order and points to `(assemble-shared, e0001)`, while the scoped case uses local sequences and points to `(make-preparation, dispatch-1)`. This is a shape probe only, not a topology recommendation or a concurrency/durability test. Corrected evidence run: `20261202T162712367412Z`.
- Checked P1 against Stream main's current reader r3 at `0a26d6c25a8579cb57e16969f0564df8c49bc1f6`. The archived reader passes 27/27 vectors and 46 tests; the synthetic arrival is c64, the `acknowledges` carrier is c10 and points to arrival entry #5, and a duplicate acknowledgement is refused with 611. Final evidence run: `20261202T163939830848Z`; rendered at `view/publish-delivery-r3.html`. No external Publish effect occurred. The first attempt (`20261202T163507220773Z`) confused entry sequence (`pos`) with matrix coordinate (`c`) and is retained.
- Extended P1 r3 checks: a non-party with log and receipt-property grants is refused as acknowledger (610), while a sourced c64 naming an unapproved destination and synthetic wrong-bytes record is accepted only in observed membership. r3 does not verify release scope, source authenticity, destination or artifact hash; those remain adapter/service guards. Run: `20261202T174840742290Z`; updated view: `view/publish-delivery-r3.html`.
- Extended the same r3 probe with c72: the reader accepted the sourced membership report at entry #8 and updated observed membership while leaving authoritative membership unchanged. This directly supports the c72 boundary reading in the S1 composition; it does not run Store Promote or prove a production effect. Evidence run: `20261202T165521637325Z`.
- Added a separate synthetic B1 reader fixture: c2 question identity, c12 log-append and bundle-membership grants, c8 member admission and cited c3 property withdrawal are accepted at entries #2–#7. It confirms generic reader effects; full bundle-hash, order, duplicate-member and review-freshness rules remain Preparation contract responsibilities. Final reader run: `20261202T170412069405Z`; audit table regenerated in `20261202T170418002509Z`.
- The first B1 reader attempts are retained: `170225` omitted log-append permission (709); `170246` lacked the citation required by a c3 undo (600); `170300` expected c3 to erase a property key, while r3 retains it with an undefined value. The fixture now grants append permission, cites the original property entry and checks the reader's actual undefined-state behavior.
- Built a seven-seam contract/enforcement coverage matrix that distinguishes owner-confirmed position relationships, r3 reader behavior, synthetic domain probes and the next service-level evidence. It makes c72's report timing relative to Store's authoritative DB commit/unfinished exports an explicit question and keeps X1's concurrent effect/retry gap visible. Evidence runs: `20261202T170748408720Z` (matrix) and `20261202T170801951823Z` (architecture map index link). See `notes/contract-enforcement-001.md`.
- Directly tested D1's owner-confirmed c64 + `records(Dispatch)` form against the archived current r3 reader. It is refused with 610 because `records` requires reported→enacted polarity with matching relation/class, while c64 is F=world. A c64 with `acknowledges(Dispatch)` is accepted under a party grant, but it records acknowledgement, not provenance, so it is not a replacement. The confirmed composition remains unchanged and is now flagged for owner review before any D1 Pack rule is called r3-compatible. Evidence run: `20261202T172003587125Z`; see the D1 addendum in `notes/gaps-001.md` and updated coverage view.
- Exercised Q2 and J1's exact c10+c12 coordinate pair against r3 using matching and deliberately mismatched candidate revision/grant-boundary identifiers. Both matching and mismatched pairs were accepted; r3 stores the positions but does not relate or validate the identifier labels. A first attempt to carry a hash in c12 `m` was refused with 710 because c12 is S=sign and `m` is a quantity. Hash scope therefore needs an explicit identity/evidence representation and a Pack/service comparison rule. This run did not exercise the Join c80 stage or a live review/Join command. Corrected reader run: `20261202T173242125230Z`; the prior invalid c12 `m` attempt is preserved as `20261202T172824272217Z`. See the expanded coverage table and Pack caveats.
- Extended the r3 probe to c80: it is accepted as a possible/pending entry and leaves both observed and authoritative membership unchanged. This checks the coordinate's state effect only; it does not connect the exact c10/c12 grant to the stage entry or run Join's baseline guard. The visual page and coverage matrix now separate those claims. Evidence run: `20261202T173411136775Z`.
- Connected a synthetic J1 c10 claim, c12 grants and c80 under-grant entry. r3 accepted c80 even when `under` cited a live grant for a different boundary and action 10, rather than 80; it stayed pending and changed neither membership projection. This establishes that `under` checks live grant ownership but does not join the proposal, baseline, action and boundary semantics. The Join service must enforce them before treating c80 as an accepted stage. Run: `20261202T174431677496Z`; see the Q2/J1 r3 browser view.
- Added an S1 failure-order trace for the owner-confirmed c12 → c72 → c3 sequence. It captures synthetic crash points before DB commit, after DB commit but before the Stream batch, and after the batch while exports are pending; stable-promotion reconciliation and repeated sync are idempotent in the model. Read-only source inspection of MAKE `assembly/promote.py` confirms SQLite commit precedes export/Git work. No service test ran because the available acceptance harness uses real company proposals, and MAKE `AGENTS.md` prohibits using real company research for tests. The one-log fixture shows order only and makes no topology recommendation. Final trace run: `20261202T171659430453Z`; see `notes/store-promotion-lifecycle-001.md`.
- Audited the full dimensions of each position in the six confirmed compositions, plus c80 as a separate Join-stage trace position. This surfaced that c72's F=world combination reports resulting membership after Store Promote; it cannot itself perform the DB/CSV/Git effect. The approved c12+c72+c3 sequence is unchanged, with the interpretation refinement documented for Pack review. Evidence run: `20261202T164751108596Z`; rendered at `view/position-enforcement.html`.
- The first attempt to rebuild the HTML map with the volume link (`20261202T162141133070Z`) failed because the architecture CSV path was resolved from the isolated lab working folder. Rerunning with the sibling-worktree relative path succeeded (`20261202T162201202821Z`). The failed attempt is retained; it was a path error, not a map-data failure.
- The first coordinate-audit build (`20261202T164707869302Z`) failed because it assumed c80 was part of the confirmed J1 composition. The register contains c10 + c12 plus a service guard; c80 appears in the separate stage trace. The corrected generator keeps c80 separate (`20261202T164751108596Z`).
- Tested the frozen Dispatch payload and transfer envelope (`experiments/assemble-map/traces/dispatch_payload_test.py`, evidence run `20261202T184805440885Z`). The chain: CREATE c2 freezes the identity (DP id + manifest SHA, and the record carries no permission to run); a revised manifest is SUPERSEDE c3, not a re-freeze; GRANT c12 gates the exact manifest + executor (H010); ASSIGN c124 is the possible invitation (shares R and O with the grant, differs in F/S/M); CAPTURE c64 + a `records` link carries the envelope, the DP id stable across the transfer and no `to` used; a tampered envelope is rejected on arrival, not captured. The manifest SHA is the thread through all four acts. Two failed runs are kept in evidence: the first caught a wrong claim about GRANT vs ASSIGN (they share O, other — the difference is F/S/M), the second a wrong field name in the thread check.
- Formulated the minimum Publish receipt contract (P1) in `notes/publish-receipt-contract-001.md` (2026-12-02, by muse): delivery is the destination holding a verifiable copy (bytes present, hash verified, arrival recorded); the receipt IS the acknowledgement entry (request id, artifact hash, destination, receipt id, outcome, source, arrival position); five adapter guards G1–G5 run before c64; c10 is adopted as the Pack carrier form (proposed) and the acknowledgement party is tightened to the destination owner (proposed). The record test `experiments/assemble-map/traces/publish_receipt_test.py` checks nine adapter-guard refusals and runs the contract's record form through r3 (release grant c12, arrival c64, ack c10, duplicate refused 611, non-party refused 610). Evidence run: `20261202T193023618326Z`. Four failed runs are kept in evidence: a missing `ev` key, a string `valid.until` (must be whole seconds), and two that caught real reader behavior — the release grant naming the artifact flips the arrival's O bit (c64 → c72), and a windowed grant is dead without a time anchor (705).
- Expanded the paired topology trace into the proposed lifecycle under failure (ASM-003) in `notes/log-topology-failure-001.md` (2026-12-02, by muse): the P1 delivery and S1 promotion lifecycles run under one shared log and under grouped/owner-scoped logs across all ten failure cases (causal cuts, duplicate and out-of-order delivery, coordinator crash, unavailable service, effect committed before acknowledgement, replay, revoked authority, schema changes, partial access). The record test `experiments/assemble-map/traces/log_topology_failure_test.py` compares coordination cost and resultant views per case per topology. Evidence run: `20261202T194406176590Z`. The first run (`log-topology-failure-001/`) is kept, superseded — its `coordinator-crash` case recorded the `indistinguishable` flag asymmetrically; the substance is unchanged.
## What was learned

- The first persistent seam experiment (`seams-001`) failed its authorization assertion because the worker created a previously unknown decision object. The log is preserved. `seams-002` first creates the decision as the owner and tests the resulting refusal and reported claim. These are synthetic, asserted identities; see `notes/seams-and-verbs.md`.
- Crosswalk validation caught a mistaken one-bit treatment of relation: the proposed coordinate formula gives relation four values (`in/is/may/to`) and direction one bit. The generator now checks all 128 full headers. The failed first record attempt is retained in evidence run `20261202T063057129735Z`; the corrected proposed-position record test passed as `20261202T063131019913Z`.
- The first matrix-view test (`20261202T063616430717Z`) failed because its generator counted CSV fields instead of positions. That invalid assertion was removed; the generator checks the 128 distinct coordinate keys and emits exactly 128 cells.
- Working the seven gaps showed a pattern: an approval is a claim plus a scoped permission (ATTEST c10 + GRANT c12), because the claim (`is`) and the permission (`may`) are different relations and no single position carries both. The same shape holds for question review (Q2) and Join approval (J1), with J1 adding the baseline hash to the grant's scope. A copy is not a conserved quantity, so transport and delivery record arrivals (CAPTURE c64), not sendings — no `to` is used. Promotion's recovery comes from SUPERSEDE (c3): the old production standing stays and can be restored.
- The Dispatch payload test showed the manifest SHA is the thread through freeze, gate, assignment and capture — and that a grant and an assignment are closer than they look: both are `may` for `other`, and the difference is F/S/M (fact/frame/sign permission vs possible/world/substance invitation). The first failed run caught exactly that mistake. The test was re-run 2026-12-02 (evidence run `20261202T190447021302Z`) with the D1 r3 caveat in its results text: r3 refuses the c64 + `records` form with 610, and the composition is kept as the record form with the reader gap noted, per the owner's decision.
- The Pack rules review (`notes/pack-rules-review-001.md`, 2026-12-02) checked the six draft Pack rules against the r3 findings. It holds as a draft: B1 holds most fully, Q2/J1/S1 hold as shapes with service guards, X1 holds as a domain contract. The corrections are to claims, not compositions: reader acceptance is not binding, a hash never goes in c12 `m`, reader acceptance is not staging acceptance or delivery proof. One correction fell out of it: the B1 composition hash is the hash of the full canonical bundle document, not merely a hash of member hashes (corrected in `notes/gaps-001.md`).
- Writing the P1 receipt contract caught two r3 facts that change the record form. First, the earlier C-P1 draft's arrival cites its release grant with `records`, but r3 refuses that with 610 — same polarity class as D1 — so the arrival carries no log link to the grant; the grant is the adapter's check. Second, the release grant as a log entry must have the destination boundary (not the artifact) as its object: naming the artifact in the grant makes the owner its first-namer and flips the arrival's O bit (c64 → c72), because O is derived from whether the recorder owns the subject. A third fact: a validity window is only checkable once the log has time — without an anchor the windowed grant is dead and the arrival is refused 705 (the F3 dead zone, applied to P1).
- Comparing log topologies under failure showed the two layouts are indistinguishable in exactly one of the ten cases — duplicate delivery, where detection is local to the log holding the original arrival and the 611 refusal applies within a log either way. They differ in the other nine, in three patterns: shared makes a fault visible to every reader at once while scoped shows it only to a reader holding the right logs (causal cut, unavailable service, effect-before-acknowledgement, partial access); scoped adds one coordination step where shared already has the ordering (coordinator crash +1 lookup, replay +1 cross-log idempotency lookup, revoked authority +1 reconciliation, schema change +1 per-log version check); and out-of-order delivery moves ordering work from the log to the read index in scoped. Partial access cuts both ways: scoped gives least-privilege access but references into unheld logs dangle by access, not absence; shared gives a complete view but no per-owner privacy boundary. Event counts are identical under either topology (the formula model), so count alone cannot choose one.

## Next

### Current checkpoint — 2026-12-02

- D1's owner-confirmed `c64 + records(Dispatch)` composition is preserved, but
  current r3 rejects it with 610. `acknowledges` parses as a different
  relationship and cannot replace provenance. **Owner decision 2026-12-02:
  keep c64 + `records` as the record form and note the reader gap.** D1 is
  not r3-compatible; the D1 Pack rule is written as a record-form rule, not a
  reader rule. See `notes/gaps-001.md` (D1 r3 addendum) and
  `notes/pack-rules-review-001.md`.
- Q2/J1 c10+c12 pairs parse as r3 records, but matching versus mismatched
  revision/grant-boundary labels produce the same acceptance. Hash binding is
  outside the generic reader. c12 `m` is a quantity and cannot directly carry
  the hash. Candidate identity encoding and its service check still need
  explicit validation. c80 accepts a possible entry under `under` even when
  the live grant has another boundary and action; Join's commit guard remains
  the authority for proposal and baseline matching.
- The minimum Publish receipt contract is formulated
  (`notes/publish-receipt-contract-001.md`): delivery, receipt fields,
  adapter guards G1–G5, c10 carrier and destination-owner party (both
  proposed for owner adoption), and the r3/adapter boundary stated plainly.
- ASM-003 is done (`notes/log-topology-failure-001.md`): the P1 and S1
  lifecycles under failure in both topologies, ten cases, one
  indistinguishable (duplicate delivery), nine differing in three
  patterns. No topology is chosen. Next: ASM-004 — prepare the authority
  decision (rebuildable derived index vs coordination journal vs
  authoritative consolidated ledger) on this evidence.
- Durability addendum: the archived Python `LogFile` validates the full batch
  before writing, but its append loop writes each line separately without an
  explicit transaction or `fsync`. The supplemental c72-only prefix model
  confirms why recovery should inspect present promotion members and append
  only missing ones. This is a source-path observation and injected cut, not a
  durability guarantee or a second ASM-003 topology comparison; see
  `notes/store-promotion-lifecycle-001.md` and runs
  `20261203T021953616561Z`, `20261203T022027045991Z`,
  `20261203T022031246063Z`.
- Drafted ASM-004's authority options in
  `experiments/assemble-map/notes/authority-boundary-001.md` and the linked
  review page `view/authority-boundary.html`. It distinguishes a rebuildable
  derived index, a coordination journal, and an authoritative consolidated
  ledger; applies each to S1 and P1; and records the owner questions, source
  gaps, and operational evidence needed before a writer moves. It makes no
  authority or topology choice. The Assemble task register remains the status
  authority; this draft is ready for review.
- Preserve the D1 and hash-binding conflicts as owner decisions; do not edit
  `notes/gaps-001.md`'s original owner-confirmed resolutions to hide them.

- **Genero** is the confirmed codename for the alternative work system;
  **Stream** remains the record system. The first Genero composition program
  is in `notes/genero-record-calculus-001.md`. It treats the proposed 128
  positions as typed relations whose meaning depends on operands, definitions,
  frame, evidence and phase, then lays out a full work-cycle test corpus. Only
  the six existing compositions are owner-confirmed; uncovered Dispatch,
  execution and Digest/review mappings remain explicit candidates or gaps.
  The note also frames system-scoped Packs as a Genero proposal based on
  current hash-addressed Stream Packs and unbuilt Loom proposals. Reader and
  system-interface architecture are deliberately deferred until the record
  compositions are tested.
- Ran `experiments/assemble-map/traces/genero_record_calculus_test.py` over a
  synthetic full-cycle trace (`genero-work-cycle-001`). It verifies all 128
  coordinate round trips and one-axis contrasts, plus hash-bound question
  review, frozen-Dispatch arrival, Join baseline, and release/receipt guards.
  The full trace now composes Dispatch membership c8 with a c12 execution
  grant bound to the exact Run and frozen Dispatch. These positions match on
  F/S/M/O/D and differ only on R; assignment alone does not start execution,
  and the grant does not confer Join authority. The native Mach Run lifecycle
  remains unpositioned. One nested provider-process lifecycle is now modeled
  as candidate c98 START → c99 FINISH, with the same process ID and only D
  changing; success and failure remain separate outcomes. Digest/review
  events remain unpositioned. Source review now identifies c66 JOURNAL as a
  candidate for MAKE's own immutable Digest report and c10 ATTEST as a
  candidate for a reviewer's claim about another owner's exact Digest, subject
  to proving ownership and reviewer identity. Neither is assigned: a receipt
  may not earn JOURNAL's standing-fact nature. The Returns Console authenticates
  an enrolled local Unix principal and binds it through preview/apply; the
  lower-level `pipeline.review` API only checks a nonempty reviewer string.
  Review outcome also remains distinct from later
  authority; acceptance permits only proposal-mode Join, so no J1 stage c12
  follows from Digest review alone.
  The harness binds receipt to run, Dispatch, returned bytes and typed-return
  schema, then review to exact Digest hash; changed content or unsupported
  schema is refused, and review is not a claim that returned facts are true.
  A focused candidate test now supplies ownership and authenticated-reviewer
  operands: grounded in v0.1b §5.2, O compares the subject owner to the actor
  (`for`, otherwise `rec`); the fixture keeps recorder and actor separate.
  c66's `self` requires the Digest-report actor to own the subject; c10's
  `other` requires a distinct reviewer actor. Accept/rework/reject fit as decision
  operands, with five mutation refusals. The composed c10 review additionally
  requires two setup c12 grants for a non-root recorder: log write (709) and
  record-for reviewer (706). These differ from J1's scoped stage grant.
  Stream `rec`/`for` and subject-owner
  mapping remain open. Both positions remain candidates, not assignments;
  source-traced evidence `20261203T052844995628Z` uses the documented
  `unix:host:uid:login` identity form but does not run a live session. The
  Digest → Join fixture now shows that accepted Digest enables only a
  hash-bound proposal-only request; the separate J1 c10+c12 composition uses
  a Join-service guard to compare the exact proposal and baseline before
  isolated-bay staging. Reusing that stage grant for S1 production Store
  promotion is refused because its action scope is staging. S1 has separate
  c12 authority for Store actions; its plan binding belongs to a Pack/service
  guard, since the plan hash is not a native c12 body field. Current MAKE does
  not require a c80 receipt before S1. Seven
  mutation/refusal cases; updated evidence `20261203T054035790210Z` (prior
  corrected pass `20261203T053649259116Z`; earlier five-case pass
  `20261203T052854324541Z`). Phase is displayed separately from the position
  bits. A source-grounded follow-up classifies the four c10/c12 grant and
  attestation entries as proposed `instant` events; grant validity is a
  separate authority window, and the isolated-bay service effect remains
  unpositioned and unphased. Evidence runs `20261203T061003743248Z` and
  `20261203T061013432981Z`; stable combined rerun:
  `20261203T061231252746Z`. Readable page:
  `experiments/assemble-map/view/digest-join-composition.html` (built in
  `20261204T021639640853Z`, with the source-grounded Pack/bootstrap boundary).
  The fixtures are synthetic; no live Join, Store,
  Reader or Pack ran. Source review shows `writer_host=deb` is only a host
  gate, while the supported reviewer path pins an enrolled `unix:host:uid:login`
  principal. MAKE does not yet declare a Stream writer principal or the
  subject-owner mappings for Digest/Join in the Register; these three roles
  remain separate adapter contracts. Current Stream Packs accept CREATE
  declarations only, so the 706/709 recorder grants must be separate,
  explicitly authorized entries once the referenced identities exist. Reader
  and View architecture remains deferred. The current Rust authority test
  passes a `record-for` case but also accepts `MEASURE` from an ungranted
  `scale:s1`; the implementation has no 709 log-write guard. Focused run
  `20261204T021117073209Z` passed. Its first attempt
  (`20261204T011021174963Z`) failed before compilation because Cargo DNS was
  unavailable. A Rust Pack probe confirms `CREATE` declarations parse and a
  valid `GRANT` row is refused; the existing BIND/Register scenario also
  passes (`20261204T021429392551Z`, `20261204T021441677645Z`). Thus current
  Packs establish declarations, not authority, and 709 remains a Stream-core
  gap before non-root Genero writes. The new probe source is
  `experiments/assemble-map/traces/pack-bootstrap-probe/`.
  Publish's c12 grant now leads into an unpositioned
  retry protocol: the simulated provider applies once, loses its reply,
  recovers the same receipt after restart, and that receipt flows into c64
  arrival and the unpositioned acknowledgement reference. Promotion now
  models a committed Store DB effect followed by a lost Stream report; stable
  Store history repairs c72 then c3 without duplicates, with CSV/Git sync
  remaining a separate retryable step. This is a domain harness, not Stream
  Reader conformance or a real external effect.
  Each positioned row also carries the exact candidate name and verdict from
  the fresh 128 table, beside its bit-derived F/S/M/O/R/D nature. The names
  remain proposed labels, not adopted semantics. Latest evidence:
  `20261203T052101397692Z` for the spec-grounded Digest position probe;
  `20261203T050532803035Z` for the 28-row trace; prior 26-row pass:
  `20261203T043330322446Z`; prior promotion-recovery pass:
  `20261203T043109705394Z`; prior Publish-recovery pass:
  `20261203T042744584346Z`; prior Digest-bound pass:
  `20261203T042518039871Z`; initial Digest-bound pass:
  `20261203T042352743249Z`; Dispatch-only integration evidence:
  `20261203T042007243823Z`;
  earlier trace evidence is `20261203T034715686856Z`. The first harness run
  (`20261203T034655428623Z`) failed because the test supplied axis weights
  instead of axis values; the corrected coordinate fixture passed.
- Strengthened the full-cycle harness to decode F/S/M/O/R/D directly from each
  positioned record's coordinate and assert all six header facets match. This
  checks the bit nature on the actual composed rows as well as the complete
  128-coordinate round trip; it does not establish that candidate prose
  semantically earns those facets. Evidence: `20261203T045314258211Z`.
- Source-grounded a nested provider-process lifecycle in Assemble: active,
  exact-run native approval precedes the process's c98 START; c99 FINISH is
  the same process ending, with its succeeded/failed outcome carried
  separately. The outer native Mach Run remains unpositioned. The fixture
  refuses start without the exact grant/active status and refuses finish
  before start or for a different process identity. Evidence:
  `20261203T050345946193Z` and `20261203T050532803035Z`; focused records are in
  `experiments/assemble-map/traces/run-lifecycle-001/`. The primary Mach event
  schema is not in the local checkout, so its field details are backed by the
  source map's D2-067 row and remain a limitation.
- Regenerated `experiments/assemble-map/view/genero-work-cycle.html` with 28
  rows. Positioned entries show
  `instant` as the default phase; unpositioned domain/service steps show no
  assigned phase. The page now shows c98/c99 with the full six-facet header.
  The main architecture map links to it. Build evidence:
  `20261203T050759887884Z`.
- Reproduced a Stream Pack replay-integrity defect with an isolated Rust probe:
  after changing a valid Pack blob's bytes while leaving it at the original
  SHA-256 filename, `Log::open` rebuilt the Register from the substituted
  declaration and `verify()` reported no segment errors; the probe confirms
  the substituted bytes' SHA-256 differs from the referenced blob name.
  Evidence: `20261203T045125672109Z` (initial reproduction:
  `20261203T044806258911Z`); probe source:
  `experiments/assemble-map/traces/pack-hash-replay-probe/`. The first run
  (`20261203T044739982522Z`) only exposed that Cargo treated the probe as part
  of the parent workspace; adding an isolated `[workspace]` fixed the harness.
  This finding is now a reproduced Stream-core integrity defect, separate from
  the Genero Pack/system design.
- Verified the vocabulary baseline against the fetched refs and published
  labs. The freshest complete re-asking found is
  `2026-11-30-primitives-verbs-lineage-muse`'s 128-row candidate table
  (51 agree, 65 fill open, 7 differ, 3 split, 2 rename). It is published but
  still open and not owner-adopted; six frame/world re-asks and three
  homonym decisions remain open. The registered `DIGEST.md` table is earlier.
  Candidate names and earning rules remain proposals; the tests preserve the
  bit-derived header nature and compare exact coordinates, while the six
  owner-confirmed compositions retain their separate crosswalk. Details and
  table provenance are in `notes/genero-record-calculus-001.md`.
- Reconciled all 13 positioned rows in the six owner-confirmed compositions
  against the published table's candidate verbs and checked every position
  string against its numeric F/S/M/O/R/D coordinate: 128/128 match. Of the 13
  composition rows, 10 are `Agree`, one (`c8 ADMIT`) fills an open cell, and
  two (`c3 SUPERSEDE`) carry the table's unresolved `Split` verdict against
  AMEND. The owner-confirmed coordinate decisions are preserved. P1's
  `acknowledges` evidence kind remains unpositioned; the c10 carrier in an
  earlier standalone Reader probe is not elevated into a verb mapping. The
  reconciliation generator, table, and result are in
  `experiments/assemble-map/traces/reconcile_genero_128_table.py` and
  `genero-work-cycle-001/`. Evidence: `20261203T035610658363Z`.
- Checked one-bit candidate contrasts for each axis: OPEN→CAPTURE (F),
  CAPTURE→ACT (S), CAPTURE→STAGE (M), CAPTURE→JOIN (O), CAPTURE→JOURNAL (R),
  and CREATE→SUPERSEDE (D). Each pair differs in only the stated coordinate
  and has a distinct candidate earning description. This validates the
  table's internal alignment and makes the intended differences inspectable;
  it does not by itself prove the proposed operation meanings. Current run:
  `20261203T040147371505Z`.
- Exercised c2/c3 as a candidate state operation: AMEND = CREATE a successor
  plus SUPERSEDE the current claim. New identity, one-current-value,
  subject/property, stale-target and retained-history guards pass; replay
  rebuilds the same standing. A no-successor c3 is explored as candidate
  WITHDRAW, still open. The injected between-step failure returns no partial
  group in the domain harness, but this does not prove Stream storage atomicity;
  the Pack/service grouping boundary remains an open contract. Phase stays
  unassigned. Evidence: `20261203T040655901083Z`; first guard-order attempt is
  retained at `20261203T040630693582Z`.
- Exercised X1 external-effect retry and recovery with a stable request key.
  A lost acknowledgement is recovered from a provider receipt after restart;
  a changed payload or destination under the same key conflicts. A provider
  without idempotency or lookup leaves an explicit uncertain/manual-reconcile
  outcome. This is an in-memory protocol model, not evidence from a real
  provider or atomic request store. Exactly-once behavior depends on provider
  guarantees. Evidence: `20261203T041052938104Z`.
- Joined the simulated provider recovery to the P1 `c12 → c64 → c10` Publish
  receipt example. After a lost reply, restart lookup recovers the same
  provider receipt; its ID and artifact identity bind the domain arrival and
  acknowledgement. The r3 record form still passes 27/27 vectors and 46 Reader
  unit tests. Retry state and the `acknowledges` evidence kind remain
  unpositioned. This is cross-layer synthetic evidence, not a real Publish
  effect or provider guarantee. Evidence: `20261203T041749292987Z`.

## Remaining investigation and work after it

The present investigation closes when the owner can review the native architecture map, confirmed composition register, source-backed seam probes, volume formulas, and paired topology trace together. It does not choose a log topology or claim a production Stream deployment.

The Assemble repository's task register remains the authority for project status. This lab now has a reviewable ASM-003 comparison and an ASM-004 authority-options brief; neither changes the register or makes an owner decision. The current review package is source-grounded but still identifies the open evidence below.

1. **ASM-007 — finish source completeness.** Check remote-only and other-machine records without importing native or personal data. This pass fetched Assemble `main` (`6582fd6`) and `study/stream-reader` (`0de5399`), and Stream `main` (`0a26d6c`). The imported Assemble source remains the same; the new main commit records ASM-001 completion. Keep exact revisions and distinguish source claims from implementation checks.
2. **Genero record-calculus corpus (active).** The 128-position candidate names and full header nature align across all 128 table rows; six owner-confirmed compositions are reconciled. The c2/c3 candidate state contract passes in a domain harness, including replay and refusal cases, while atomicity remains unproved. X1 stable retry identity, changed-payload conflict, restart recovery, and weak-provider uncertainty pass in a synthetic protocol harness. P1 now composes c12 authorization, recovered provider receipt, c64 arrival and c10 acknowledgement, with the same artifact/receipt identity carried through the r3 record-form check. Next, extend authority, partial-effect and recovery cases across the remaining Question → Preparation → Dispatch → Run → Digest/review → Join → promotion stages. Preserve unresolved table decisions and thin corpus evidence. See `notes/genero-record-calculus-001.md`.
3. **ASM-002 — reconcile semantics and service contracts.** Complete the coverage/enforcement gap matrix and both lifecycle experiments. Use the six owner-confirmed coordinate compositions as typed relationships with separate phase, operands, authority, evidence and domain transition rules. Keep the 64 verbs as history; test the 128 combinations themselves. The Round 14 r3 reader now directly accepts the P1 c64→c10 `acknowledges` test, but directly rejects D1's confirmed c64 + `records` link and does not enforce Q2/J1 hash scope; these remain visible review/Pack contract gaps. A Publish effect still does not exist.
4. **ASM-003 — topology under failure.** The lab now compares ten failure cases and identifies the conditions that distinguish shared from grouped/owner-scoped logs. It does not choose a topology. A representative measured workflow, append concurrency, durability, availability and restore evidence remain open.
5. **ASM-004 — authority decision.** The lab now has a three-option decision brief and a readable page. Owner decisions remain open: which record classes Stream may own, what readers should show during disagreement, and what operational evidence is required before a writer changes.
6. **ASM-005 — Reader and View Pack with Sitesical.** Deferred until after the record-calculus and composition corpus. Then test a declaration-driven application/view path, distinguishing a simple log Reader from a malleable user-facing system interface. Specify projections, navigation, freshness, provenance, visibility, forms/actions, service command routing, errors and version compatibility. Treat Muse's unmerged time-series Reader-demand analysis (`75e6147`) as a candidate input, not a current standard requirement.
7. **ASM-006 — Stream adapter and Autos boundary.** Name source-model versus adapter-output responsibilities, compatibility behavior, kernel/service installation, model activation and authority assignment. Defer integration until a compatible Stream version is ready.
8. **Owner review and reversible pilot.** Present the evidence and decision points before selecting one or several production logs, changing master-record authority, or moving service writes. If approved later, pilot a bounded workflow with a rollback and reconciliation path; keep that deployment decision outside this investigation.

### Active checkpoint — 2026-12-04

- The proposed 128 table remains Genero's primary calculus. Every positioned
  composition must preserve the complete F/S/M/O/R/D nature encoded by its
  coordinate; phase is separate. Structural decoding confirms all 128
  candidate rows match their bit facets. It does not prove every proposed
  verb's earning behavior, and the candidate table is not owner-adopted.
- A synthetic recorder identity contract now checks c66 Digest reporting and
  c10 human review against the table's exact candidate facets. Eleven cases
  record the separate `rec`, authenticated `for`, Register subject owner, 709
  log-write authority, and 706 record-for authority; refusal cases expose
  missing owners, impersonation, changed host, and missing or revoked grants.
  A shared Unix account remains one account identity, not proof of one
  individual reviewer. Evidence: `20261204T023700860797Z`.
- Source inspection still shows `writer_host=deb` is a host gate, not a Stream
  recorder principal, and the current Rust append path lacks 709 enforcement.
  The Rust 706 path checks `actor`, while v0.1b specifies `for`; equivalence is
  unproven. The candidate identity probe is not live MAKE or Stream behavior.
- The Digest → Join review page now shows the bootstrap sequence as distinct
  steps and displays c12's full candidate nature for both setup grants. It
  keeps root/admin BIND, process authentication, 709, 706, c10 review, J1
  staging and S1 promotion separate. The workflow now also shows c64 CAPTURE,
  c2 CREATE, c66 JOURNAL and c10 ATTEST as distinct candidate steps. Latest
  build: changed-output `20261204T025932742213Z`; stable rerun
  `20261204T025946213379Z`.
- A source-grounded synthetic Digest sequence now tests c64 CAPTURE → c2
  CREATE → c66 JOURNAL → c10 ATTEST, with the two c12 setup grants carried
  separately. CAPTURE records a world-sourced arrival but creates no Digest;
  CREATE creates MAKE's self-owned Digest identity; JOURNAL places the
  source-backed manifest hash on that identity; ATTEST records an other-actor
  review of the exact hash. c64/c66 differ only in R (`in`/`is`); c2/c66
  differ only in F (frame/world). Stable full-composition run:
  `20261204T030139695815Z` (prior four-position pass
  `20261204T025826059862Z`).
  MAKE binds the return to Dispatch and verifies bytes, but does not
  authenticate the actual worker source. Three earlier fixture failures are
  retained: `20261204T025148667197Z`, `20261204T025215144432Z`,
  `20261204T025234911382Z`.
- The Pack BIND → separate 709/706 grant sequence is tested as a target
  contract, but is not executable end-to-end in the current Rust build: 709
  enforcement is absent and 706's `actor`/`for` compatibility is unproven.
  MAKE source now shows an exact pre-run gate: route-pinned Dispatch, tool,
  machine and actor are compared with the actual Mach Run before execution.
  Mach's child-process events carry `run_ref`, `activity_ref`, provider CLI
  tool and `system_observed`; append failure remains best-effort. MAKE's later
  `receive` validates Dispatch and returned bytes but does not join those
  activity events into the Digest. The Digest is therefore a byte-integrity
  receipt, not proof of which child process produced the return.
- A source-grounded synthetic target-contract composition now links c98 START
  → c99 FINISH → c64 CAPTURE → c2 CREATE → c66 JOURNAL through a single
  Dispatch, Run, child activity and manifest hash. It checks mismatched tool,
  machine, Run, Dispatch, process ID, launch failure, recorder loss, nonzero
  completion and missing/stale return links. All five positions retain their
  complete encoded nature. Evidence: `20261204T031733957992Z`.
  The c98/c99 O=self fit depends on explicitly treating the assigned work
  instance as owned by the route's `agent:<tool>` actor. The source identifies
  the provider CLI and process separately; this ownership interpretation and
  the best-effort recorder's authority remain open. It proves neither a
  human identity nor returned-content truth.
- Next: test invalid combinations and recovery across Digest review, Join
  proposal, staging and promotion, preserving each position's exact bits and
  keeping service effects separate. Resolve service-principal credentials and
  subject ownership before proposing any activation or write migration.
  Reader and View architecture remains deferred until that composition work is
  complete.
- MAKE's production promotion source commits each Join in its own transaction
  inside an ordered batch. A crash can leave a committed prefix; replaying the
  whole batch is refused, and the remaining Joins need a fresh plan against
  the new Store state. The first synthetic composition tested per-Join c12s;
  source review then corrected it to one c12 for MAKE's single verified review
  of the ordered plan, followed by a fresh c12 only when partial completion
  requires a new remainder plan. The refreshed trace tests stale-plan and
  in-transaction baseline refusal, enrolled-reviewer identity, seeded-copy
  authority refusal, Store-history repair of per-Join c72 → c3 reports, no
  duplicate reports after export sync, old-plan refusal, and continuation under
  a fresh remainder plan. c12/c72/c3 retain their full coordinates. Current
  evidence: `20261204T041147039979Z`; previous batch-scoped pass:
  `20261204T041030032452Z`; earlier source-based test:
  `20261204T033442211940Z`. The existing single-Join lifecycle fixture keeps
  the Store-generated promotion ID out of the prior c12 grant, evidence
  `20261204T033453051048Z`. Failed fixture attempts remain recorded:
  `20261204T032821871756Z`, `20261204T032848098429Z` (effect-row filters
  included c12 grants), and `20261204T033027213340Z` (one partial-prefix fixture
  retained the old export field name).
- Source detail changes an earlier assumption: MAKE assigns the numeric
  promotion ID inside the Store transaction (`lastrowid`), so a pre-effect
  c12 grant cannot bind that result ID. The c12 gives native authority for
  Store actions; a separate plan record or Pack/service check must bind the
  verified review to the plan hash and ordered Join/proposal/predecessor
  states. The generated promotion ID belongs in result evidence. Export
  completion is separate mutable service state; the position for recording it
  remains open.
- A source-grounded J1 stage recovery probe now composes c10 ATTEST + c12
  GRANT → c80 STAGE, preserving each full bit nature and keeping phase
  separate. MAKE derives the release artifact from the accepted native review,
  stages into a temporary tree, records authorization/proposal/output hashes,
  then atomically exposes the bay. Failure before rename leaves no visible bay;
  interruption after rename permits exact receipt replay; changed source,
  authorization, or proposal bytes are refused at their respective gates. The
  first two harness runs (`20261204T033940612205Z` and
  `20261204T034010852922Z`) exposed expectation mismatches in the model; the
  corrected source-grounded pass is `20261204T034119090780Z`. SIGKILL cleanup
  of leftover temporary directories remains unspecified. Details:
  `files/experiments/assemble-map/notes/join-stage-recovery-001.md`.
- Source review falsified the assumed c80→S1 dependency: `store promote`
  builds from an accepted Join proposal and current Store snapshot; the plan
  contains no bay or `join-receipt.json` input. The S1 Pack must therefore bind
  the verified review to the exact plan hash, starting Store state, ordered
  Join IDs, and proposal hashes through a separate plan identity/service guard;
  those hashes are not native c12 body fields. c80 remains a separate optional staging/review effect
  unless a future service contract requires it. The synthetic plan-input
  comparison preserves c12/c72/c3 full bit nature and shows that proposal,
  baseline, or Join-order changes alter plan identity, while adding a stage
  receipt does not. Evidence: `20261204T034614074832Z`; details:
  `files/experiments/assemble-map/notes/promotion-stage-independence-001.md`.
- Composed the two source-supported paths from one accepted Join. Direct S1 is
  c12→c72→c3. Optional J1 staging adds c10→c12→c80, then requires a distinct
  c12 for the same S1 plan; the stage receipt does not enter the promotion
  plan. The synthetic trace keeps the S1 record slice identical across both
  paths and retains the full coordinate nature of every position. Evidence:
  `20261204T034906345032Z`; the earlier
  `20261204T034830323460Z` caught a path-local comparison and an operand
  assertion error. Read the [HTML comparison](files/experiments/assemble-map/view/stage-promotion.html)
  and [source-grounded note](files/experiments/assemble-map/notes/stage-promotion-composition-001.md).
- Source reconciliation now checks the implementation path in
  `assembly/promote.py` and `docs/store.md`: `store promote` can build and apply
  an S1 plan directly from accepted Join proposals and the current Store
  snapshot. It does not consume a J1 bay, stage receipt, authorization hash, or
  staged-output hash. The S1 Pack must associate its c12 with the exact plan,
  baseline, ordered Join IDs, and proposal hashes through a separate
  identity-bearing plan record or service guard; those hashes are not native
  c12 body fields. The candidate c12 roles name the Store service, production
  Store, and actions `[3,72]`, matching the actor on c72/c3. The
  Store-generated promotion ID is result-only.
  J1 c80 remains separately guarded and optional unless a future Genero
  contract deliberately makes staging a prerequisite.
  Earlier stage-bound S1 fixtures are retained as historical stricter variants
  and reconciled in `notes/s1-stage-scope-reconciliation-001.md`.
- Refreshed the single-promotion lifecycle, full Genero cycle, Digest→Join
  composition, gap reconciliation, direct-versus-staged bundle comparison,
  and generated composition catalogue. The focused runs pass at
  `20261204T035903940611Z`, `20261204T035916723752Z`,
  `20261204T035929022941Z`, `20261204T040002870186Z`,
  `20261204T040015556439Z`, and `20261204T040026411200Z`. The full-cycle
  assertion verifies that c12 has no stage-receipt operand and that the
  generated promotion ID appears only in post-commit c72/c3 reports. The first
  gap rerun failed because its output directory already existed; its evidence
  remains recorded at `20261204T035940949658Z`.
- Multi-Join recovery is now source-grounded in `join-promotion-batch-001.md`.
  The corrected trace models the enrolled local reviewer as actor; a typed
  name without enrolled identity is refused, and even a valid c12 cannot
  override `seeded-copy` Store authority. The log-level permission is still a
  Genero proposal, and the probe did not execute MAKE's enrollment resolution,
  authority migration, Store, or Stream. Run
  `20261204T041147039979Z` passed with the exact c12/c72/c3 bit natures and
  phase stored separately.
- The latest batch trace now spells the candidate slot roles as well as the
  six-bit positions. c72 includes `src` for F=world and places a Join record in
  the Store boundary; c3 withdraws the prior Store standing value; c12 uses
  native `may` roles `s/o/k`. It derives O from `owner(s) != (for or rec)` and
  separates the recorder adapter from the accountable actor. Its c12 holder is
  now `service:store`, matching the actor authorized for c72/c3. The source
  calculus checks pass in `20261204T043203580953Z`, including role-presence,
  `src`, ownership, actor identity, and exact c12/c72/c3 natures. The
  reference-reader probe derives F/S/O for all three shapes and rejects a
  one-bit O mismatch with 500 in `20261204T043214683992Z`. These probes do not
  accept a full promotion or validate recorder grants. The first updated batch
  run `20261204T043144511609Z` caught a mismatch between c12's subject and its
  `s` slot; the fixture now keeps both equal to the Store service. Subject-owner
  assignments and the adapter's right to record for those actors remain Pack
  assumptions.
- A complete synthetic Genesis log now passes through the v0.1b reference
  Reader with separate reviewer/Join/Store actors, adapter recorder grants,
  scoped c12 authority, c72 membership, and c3 standing withdrawal. Run
  `20261204T044341862810Z` accepts the full sequence with c12, c72, and c3 at
  their exact six-bit natures; details and the machine-readable trace are in
  `notes/join-promotion-genesis-001.md` and
  `traces/join-promotion-genesis-001/results.json`. The failed setup runs are
  retained. They revealed that the Join record must already be owned by the
  Join service for Store's report to be c72 (O=other); if Store first creates
  that subject, the Reader derives O=self and the candidate is c64. The passing
  log is synthetic and does not run MAKE, enrolled-reviewer resolution, or
  bind the exact plan hash into native c12 roles.
- A second probe tests a plan-hash-derived holder identity in c12:
  `service:store-promote-<digest>` receives c72 authority, and a changed plan
  identity has no matching grant (705). c12/c72 retain their exact positions;
  c72 still reports `src=service:store`. This binds the grant to a plan identity
  without adding a field or changing bit nature, but changes the actor model
  and still requires Pack/service checks that each c72 Join and baseline belong
  to the ordered plan. Evidence and trade-offs are in
  `notes/promotion-plan-identity-001.md` and
  `traces/promotion-plan-identity-001/results.json`.
- A stronger binding candidate now composes c2 plan hash → c10 reviewer
  attestation → c12 Store grant in one atomic c10/c12 batch, then c72 cites
  c12 with `under` and consumes a one-use grant; c3 withdraws the prior Store
  standing and a new c2 writes the post-promotion standing hash. The c72/c3/c2
  effect rows share one atomic batch. The full reference-reader slice passes
  with stable `service:store`, the Reader register ends at the new hash, and a
  replay under the exhausted c12 is refused (705).
  Deliberately wrong c10 hash and split c10/c12 batch are accepted by the
  generic Reader but refused by the modeled Pack guard; a bad c12 actor makes
  the whole batch refuse. This separates kernel behavior from the required
  Pack contract. Findings are in `notes/review-plan-binding-001.md`; run
  `20261204T050907676128Z`.
- The first multi-Join partial-commit trace checks the complete Store effect
  projection: c72 reports committed Join membership, c3 withdraws the prior
  current-promotion hash, and c2 establishes the new hash. Recovery repairs a
  c72-only prefix with c3 and c2. c12 scopes c72 only; the adapter has a
  separate `record` grant for the Store-authored c3/c2 rows. See
  `notes/join-promotion-batch-001.md`; run `20261204T052827679875Z`.
- The integrated reference-Reader probe composes exact-plan c2→c10→c12 review,
  a two-Join c12 (`uses=2`), a committed A with missing Stream reports,
  Store-history recovery as c72→c3→c2, c13 revocation of the remaining stale
  grant, and fresh c2/c10/c12 review before B. It confirms the generic Reader
  accepts B under the old grant if the Pack guard is bypassed: use count does
  not encode Join identity/order. The guarded path revokes that remainder and
  reaches the final standing hash. Exact six-bit nature is checked for c2,
  c3, c10, c12, c13 and c72. See
  `notes/plan-bound-promotion-recovery-001.md` and
  `traces/plan-bound-promotion-recovery-001/results.json`; passing run
  `20261204T052835922885Z`.
- A new end-to-end reference-Reader trace composes c64 return, c2 Digest hash,
  c66 world journal, c10 Digest review, a hash-bound proposal-only request,
  J1 proposal/baseline c2/c10 review, c12/c80 isolated staging, then a distinct
  S1 plan c2/c10/c12 and c72/c3/c2 Store effect. The Register ends at the new
  Store hash; J1 c80 leaves production membership unchanged. Run
  `20261204T053936203859Z`; see `notes/digest-join-reader-001.md`.
- That Reader pass sharpens the earlier `genero-record-calculus-001.md`
  candidate sequence: c10 can continue the frame-side c2 hash claim, but
  cannot cite world-side c66 (601). c66 also cannot `records`-link to c64
  (610): `records` points from a frame-side entry to a world-side entry, but
  both here are world-side; their relation axes also differ (`is`/`in`).
  MAKE/Pack must bind those artifacts by hash; Stream's Reader does not supply
  that direct link. The six-bit nature remains fixed for every
  accepted coordinate.
- The six-composition audit is complete in
  `files/experiments/assemble-map/notes/composition-enforcement-audit-001.md`.
  It separates Reader-enforced structure from Pack/service contracts and
  preserves D1's owner-confirmed `c64 + records` form alongside the v0.1b
  refusal. Reader and View product architecture remain deferred.

### Current checkpoint — 2026-12-04

- The owner reaffirmed that every one of the 128 positions keeps its full
  six-bit nature: F frame/world, S sign/substance, M fact/possible, O
  self/other, R relation, and D into/out-of. Verb names and Genero workflow
  readings must fit those bits; they cannot redefine them. The published
  table's coordinate decoder matches all 128 displayed nature strings.
- The six-composition enforcement audit is saved and pushed. New work derives
  exact one-axis relationships across source-grounded compositions:
  c10/c12 differs only on R, c2/c3 only on D, c8/c12 only on R, c64/c72 only
  on O, and c64/c66 only on R. Evidence is in
  `files/experiments/assemble-map/notes/composition-axis-calculus-001.md`
  and `traces/composition-axis-calculus-001.json`; run
  `20261204T055804751654Z`.
- These are typed contrasts, not arithmetic transitions: a shared or
  one-axis-adjacent coordinate does not establish that one record produces
  another. Pack/service contracts still bind the operands, evidence, exact
  identities, permissions, and effects. Next, use these contrasts to tighten
  workflow input/output signatures and invalid-composition cases. The new Run
  lifecycle source review finds that Mach writes `running` before checking
  provider availability, while `agent_start`/`agent_end` bracket only the
  provider call and later approval can keep the Run open. Keep the outer Run
  unpositioned; c98/c99 remain candidates for a specifically evidenced
  execution interval, subject to proving O=self. See
  `files/experiments/assemble-map/notes/run-lifecycle-position-assessment-001.md`.
  Reconcile identity, authority, evidence, phase, and effect/recovery rules
  across the source-grounded work cycle. Reader and View architecture follow
  that composition review.
- A focused Reader probe now earns a concrete F/R link consequence: c10 may
  continue frame-side c2 and separately use `ev.records` to a world-side c66
  with the same S/R. Direct c10 continuation to c66 fails 601; the same
  `records` link to c64 fails 610 because R differs. A mismatched hash still
  passes the structural link, so exact identity remains a Pack/service guard.
  See `files/experiments/assemble-map/notes/frame-world-records-link-001.md`,
  run `20261204T060813893106Z`. D1's `c64 + records` form remains incompatible
  with v0.1b and unchanged.
- The S contrast c96 ACT / c64 CAPTURE is now exercised against the Run-to-
  return source contract. An invocation can occur without a verified arrival;
  MAKE can verify an arrival without validated process attribution. Keep the
  work, artifact receipt, and their correlation distinct. c96 remains a
  candidate because its O=self owner mapping is unresolved. See
  `files/experiments/assemble-map/notes/sign-substance-earning-001.md` and
  `traces/sign-substance-earning-001.json`; run
  `20261204T061213284396Z`.
- The M contrast now has a controlled Reader comparison: with F/S/O/R/D,
  subject, boundary, grant, source, and phase fixed, world-side c64 enters the
  `obs` membership projection while c80 stays pending and enters no membership
  projection. The first assertion checked only `auth` and failed; the corrected
  fixture checks every partition. This confirms an observable fact/possible
  difference for the tested composition, while leaving the c80 name and
  Join/Pack identity guards open. See
  `files/experiments/assemble-map/notes/fact-possible-projection-001.md` and
  `traces/fact-possible-projection-001.json`; pass
  `20261204T061653521830Z`, failed attempt
  `20261204T061608141271Z`.
- All 128 coordinates remain nature-bearing headers: F frame/world, S
  sign/substance, M fact/possible, O self/other, R relation, D into/out-of.
  The bit values are the constraint on each record's nature; a proposed verb
  label, workflow gloss, phase, or service effect cannot change those bits.
- Wrote `files/experiments/assemble-map/notes/workflow-signatures-001.md` to
  make the source-grounded flow explicit as typed inputs, positioned records,
  separate service effects, and Pack/service guards from bundle preparation
  through Publish receipt. It preserves owner-confirmed composition status and
  marks other entries as candidates. A header audit checks every positioned
  signature mention against all six columns in the 128-row table; current pass
  `20261204T062236418844Z`. The first three checks are retained:
  `20261204T062130506102Z` caught the hyphen spelling of `out-of`, and
  `20261204T062156716388Z` / `20261204T062217640416Z` caught trailing
  `acknowledges` evidence-kind text being included in the c10 nature parse.
  These were audit-parser assumptions. The corrected audit checks c98/c99 as
  `world/substance/fact/self/is/into` and
  `world/substance/fact/self/is/out of`. A later checkpoint typo called these
  `frame`; the source table and trace have always encoded `world`, and that
  typo is now corrected against the published coordinate decoder.
  Next, use the signatures for a source-grounded Pack/adapter boundary check.
- Consolidated the existing negative evidence in
  `files/experiments/assemble-map/notes/invalid-composition-boundaries-001.md`:
  fact/possible substitution changes projection; Reader-accepted c80 with a
  wrong action/subject/boundary needs a Join/Pack guard; D1 `records` polarity
  is a Reader refusal; hash equality, exact Run scope, partial-commit plan
  identity, and provider attribution sit outside generic record shape. The
  c80 operand mutations and MAKE stage-service checks now have focused probes.
  A lab-only candidate Pack guard has since exercised the bridge; production
  integration is still absent.
- Ran the focused c80 operand mutation set in
  `files/experiments/assemble-map/notes/stage-operand-mutations-001.md` and
  `traces/stage-operand-mutations-001.json`. With only action list, proposal
  subject, or baseline-bearing target boundary changed, the Reader still
  accepts c80 as pending. With the same `[64,80]` grant and every operand fixed,
  changing only M from c80 to c64 creates `obs` membership. Run
  `20261204T062704591805Z`. The first attempt
  (`20261204T062633390357Z`) was refused at authorization because its grant
  allowed only action 80; the corrected fact/possible pair keeps authority
  identical. The Reader does not refuse the wrong action, subject, or target;
  a candidate Pack guard is tested in the follow-up below.
- Exercised MAKE's actual `services.join.integration.stage` at source commit
  `f670eb493f848a8aa4b121b7f294b97a4cc2cc9c` with entirely invented IDs,
  bytes, CSV rows, and temporary folders. It requires exact accepted proposal
  review, `staged-bay-only` destination, proposal/request/result hashes,
  Dispatch and Digest lineage, source workspace hashes, and output hashes.
  Valid staging creates a separate receipted bay and an identical retry
  returns it; five mutations refuse before a bay appears. Run
  `20261204T063209305633Z`; see
  `files/experiments/assemble-map/notes/make-join-stage-contract-001.md`.
  The service does not read Stream c12/c80, so the Genero adapter must bind
  its native authorization to those record identities and the resulting
  receipt. The meaning and timing of c80 relative to the stage effect remain
  open. No Make code or real research data was changed or used.
- Extended that probe with a lab-only Stream-to-MAKE bridge. The v0.1b Reader
  accepts c2/c10/c12/c80 with exact nature strings from the 128 table; a
  candidate Pack guard binds review hashes, baseline, reviewer, c12 action and
  target, c80 subject and grant link to MAKE's exact authorization, then calls
  the real stage service only on a matching case. It passes one synthetic
  stage and refuses six one-at-a-time mutations before service execution.
  c80 is pending while MAKE creates a real isolated test bay and receipt.
  The same native stage authorization replays to the same receipt hash. A
  post-effect c64 (`world/sign/fact/self/in/into`) with a separate action-64
  grant carries that receipt hash, cites and realizes c80, and settles it.
  The c80/c64 XOR is 16, so M alone changes; the resulting membership is in
  `obs`, not `auth`. This is a candidate post-effect composition and payload
  binding, not generic Reader receipt semantics or a deployed adapter. Latest
  run `20261204T065542018876Z`; the pre-receipt bridge run
  `20261204T064620647040Z`; the initial bridge attempt
  `20261204T064350747060Z` exposed a shared-path reporting flaw and a missing
  reviewer record-for setup grant, both corrected in the final isolated cases.
  The bridge remains test-only; MAKE source does not consume Stream records.
  One failed recorder invocation (`20261204T065353264615Z`) did not pass the
  MAKE source environment into its child command; rerunning through `bash -lc`
  with that source path explicit passed. The next composition question is the
  separate owner merge/promotion effect: its authorization and receipt must
  not be implied by this staging fact.
- Made the Genero vocabulary boundary explicit in
  `files/experiments/assemble-map/notes/genero-lens-view-reader-boundaries-001.md`:
  Lenses are attributed analyses/projections whose inventor/engineer and
  historical concept require source-backed provenance; Views are user-facing
  workspaces that may compose Lens results and submit commands to the service
  owning each effect. Lenses do not route actions. The simple log Reader and a
  reusable Reader core for a responsive Genero interface remain separate open
  questions after composition work; no Reader/View product design is selected.
- Followed the isolated Join stage with a distinct native Store promotion probe.
  MAKE's `assembly.promote.apply_plan` consumes an accepted Join from the
  native record root and an exact hashed store plan; it does not consume the
  isolated bay produced by `services.join.integration.stage`. A disposable
  synthetic Join was actually promoted in a rehearsal store, recording a
  promotion row and export commit. Candidate c10/c12/c80 records bind the
  proposal, reviewer claim, permission, and plan hash; changing only c80's
  plan hash remains Reader-valid but is refused by the Pack guard before the
  service call. After the native effect, c64 carries a deterministic hash of
  the persisted promotion row and commit and realizes c80. It changes only M
  (c80 XOR c64 = 16), retaining `world/sign/fact/self/in/into`; c64 enters
  observed membership, while the MAKE store and its commit remain authoritative.
  All five coordinates' complete natures are checked against the 128 table.
  The CLI derives verified status from the enrolled local principal
  (`unix:<host>:<uid>:<username>`), while the persisted promotion row stores
  the account label and a verified flag; MAKE does not persist a separate
  plan-approval record before applying. The final probe now runs the actual
  `store.command` handler and `identity.resolve` with a synthetic enrollment
  provider: the exact full principal applies; a mismatched claim is refused
  with zero promotion rows. It does not read real machine configuration or
  enrollment. The Stream-to-MAKE identity mapping remains synthetic; no
  deployed adapter or durable native promotion receipt exists. See
  `files/experiments/assemble-map/notes/store-promotion-stream-contract-001.md`
  and trace `store-promotion-stream-contract-001.json`; recovery/replay pass
  `20261204T072341423496Z`. The probe interrupts after SQLite commit but
  before export, then recovers with the actual `store sync --apply`; repeated
  sync is idempotent and leaves HEAD unchanged. c80 remains open until a
  separate c64 capture. The next design work must bridge identity/session,
  exact plan approval, canonical receipt, and production recovery for this separate
  effect; the stage c64 must not imply store promotion. The code's enrolled
  reviewer gate conflicts with stale `docs/store.md` text saying a typed
  reviewer is unverified. Intermediate probe failures remain in evidence and
  are explained in the note; the last refinement made the mismatched-hash
  Reader acceptance an explicit assertion.
- Synthesized the source-grounded seams into
  `files/experiments/assemble-map/notes/genero-operation-boundaries-001.md`.
  It defines a reusable operation-contract shape (stable identity, exact input
  hashes, recorder/reviewer/subject-owner identities, scoped authority,
  service-owned effect, durable receipt, and recovery) without prescribing one
  verb sequence for every service. It explicitly reconciles the old full-cycle
  wording: native Store promotion consumes the accepted Join and exact plan,
  not the isolated stage receipt; a Genero system may add that gate as policy.
  This moves the architecture toward a concrete operational boundary while
  keeping Stream as the shared record calculus, service stores authoritative
  for effects, attributed Lenses analytical, and Views presentational. Reader
  architecture remains deferred. Lab check: zero failures; 308 historical
  earlier-state warnings. Next: close the production identity/receipt/log-write
  contract around the first activation slice, then test the failure and replay
  edges across the distinct stage, promotion, and Publish protocols.
- Compared that contract across Join stage, Store promotion, and Publish in a
  field-by-field evidence matrix in the same note. Stable identities, exact
  inputs, explicit actor roles, service-owned effects, receipts, and recovery
  are reusable requirements; native authority, receipt source, retry meaning,
  and accurate Stream positions remain protocol-specific. Strong evidence is
  unequal: stage/promotion run real MAKE code with synthetic inputs, while
  Publish recovery remains a simulated provider. After native sync finishes,
  the promotion probe now reopens the Stream log and Store, rebuilds c64 from
  the persisted promotion row and Git commit, and appends it. A second c64 is
  refused with Reader code 602 after c80 is closed. This is a simulated
  restart, not a process-kill integration test. Run
  `20261204T073545141231Z` passes; the prior assertion attempt
  `20261204T073424463101Z` showed that 602 (closed pending item), not 611, is
  the Reader's duplicate-settlement refusal. Next, test unavailable receipt
  history and changed-plan conflict without repeating an uncertain effect.
- The recovered-Store scenario now retries the native promote command before
  receipt capture. MAKE refuses it as already promoted, with exactly one
  applied promotion row; Genero must look up the durable result and capture its
  receipt instead of rerunning the effect. This gives a concrete future Lens
  projection—effect committed, Stream receipt missing—while any recovery action
  stays in the owning service behind a View. Run `20261204T073836541510Z`
  passes.
- Added an unavailable-history case to the synthetic restart trace. When a
  Store-history read fails, c80 remains live, c64 remains absent, and the
  fixture labels the outcome unresolved/no-retry. This records the proposed
  adapter policy; it does not claim a production Genero adapter already
  enforces it. Run `20261204T074026918320Z` passes. Next encode that policy in
  an adapter contract test and exercise changed-plan refusal at the native plan
  gate.
- The updated Store probe now builds two actual native plans differing in the
  `include_unreviewed` operand and confirms their hashes differ. Applying the
  changed plan with the old hash through MAKE's real CLI handler is refused
  before any promotion row exists. This complements the c80 mutation: the Pack
  guard binds Stream's possible record, and the service independently enforces
  its exact plan hash. Run `20261204T074433451764Z` passes. Remaining adapter
  gaps are production principal mapping and receipt capture/recovery; the
  synthetic unavailable-history decision is not yet executable policy.
- Added a concrete S1 adapter contract to
  `files/experiments/assemble-map/notes/genero-operation-boundaries-001.md`.
  It specifies c10 exact-plan claim, c12 Store grant, c80 possible promotion,
  native enrolled-principal resolution, separate log-write authority, durable
  promotion-row lookup, canonical receipt contents, and c64
  `world/sign/fact/self/in/into` settlement (M-only difference, XOR 16). Its failure table
  separates changed-plan refusal, pending export, restart recovery, unavailable
  history, and duplicate capture. This remains a contract sketch; a production
  principal bridge, 709 enforcement, durable adapter, and process-kill test are
  still missing.
- Re-fetched Stream refs and verified the table baseline from the remote bytes:
  `origin/main` is `0a26d6c`; the 128-position artifact's last content commit
  is `ab658595`; its SHA-256 matches the published manifest exactly. No later
  table appeared in fetched refs. The published candidate lab remains open,
  so its names/earning rules are primary proposals for this study, not adopted
  Stream definitions; the older 64 list is not used as the Genero verb baseline.
- Clarified the Lens evidence limit in
  `files/experiments/assemble-map/notes/lens-effect-receipt-evidence-001.md`.
  A Stream-only Lens can report c80 unsettled in the observed prefix; it cannot
  infer a committed Store effect from absent c64. A View may show a live query
  separately, and only a verified service observation recorded to Stream lets
  a Lens conclude effect/receipt mismatch. This preserves the separation
  between attributed analysis, user interface, and service action. Lens
  attribution and service-observation record form remain open.
- Refreshed MAKE remote refs: `origin/main` remains at
  `f670eb493f848a8aa4b121b7f294b97a4cc2cc9c`, the service source used by the
  stage/promotion probes. No newer MAKE main changes alter those findings; the
  two pre-existing local documentation edits remain untouched.
- Added a Genero log-scope hypothesis in
  `files/experiments/assemble-map/notes/genero-log-topology-001.md`: begin with
  one collaboration-scoped coordination log, retain native service stores and
  private artifacts as authorities, and defer company-wide or per-service
  Stream partitioning until access, cross-log references, and operational
  measurements justify them. This draws on the earlier synthetic topology
  failure model plus the now-real native Store recovery probe; it is not an
  owner-approved topology. Cross-log references and a trusted causal index
  remain absent, while a single log still cannot make Store and Stream atomic.
  Any early use is gated on authenticated recorder identity and 709 enforcement.
- Owner confirmed the fixed-nature rule for the 128 table: every coordinate's
  bits continue to define its header nature (frame/world and the other axes);
  proposed names and workflow labels cannot reinterpret that nature, and phase
  remains separate. The primary calculus note now records this confirmation.
  Continue the source-grounded composition/invalid-composition work from the
  S1 operation contract; keep Reader architecture deferred.
- Extended the System membership probe with direct c8 admission and a second
  release under the same collaboration-scoped c12. The generic Reader accepts
  both, so invitation and exact-release consent are Genero policy guards rather
  than c8 nature changes. Run `20261204T084020701645Z` passes, the note and
  trace are committed, and branch `lab/assemble-study` is pushed at
  `506717c`. Next continue composition cases where fixed header nature
  combines with operand constraints and authority policy; leave Reader
  architecture deferred.
- Checked the guard boundary against the v0.1b Pack implementation and added a
  second trace. A Stream Pack can invalidate all c8 `instant` entries, but
  cannot condition c8 on a cited c24 or one manifest hash; the coarse rule
  blocks even the invited release. Passing run `20261204T084531066984Z` proves
  that limitation. Earlier run `20261204T084506412538Z` caught a test-harness
  mismatch: refusal results expose code and reason, not the requested
  coordinate; the assertion now checks the actual Reader result. The next
  design requirement is an operand-sensitive enforcement contract, either
  declared by Genero Packs and enforced by a specified runtime or implemented
  in a Genero preflight layer. Current Stream BIND doesn't provide it.
- Prototyped that conditional contract for System admission. c2 pins a release
  and digest, c10 records the collaboration owner's approval of that exact
  release, c12 grants action 8 over the collaboration, c24 invites it, and c8
  settles that invite. The matching case passes; v0.1b Reader also accepts a
  missing invite, an unapproved release, and a mismatched manifest digest, all
  rejected by the candidate guard. Run `20261204T085119569454Z` passes and
  keeps c24→c8 as M-only (XOR 16); this is a lab guard prototype, not deployed
  Pack enforcement. See `system-admission-guard-contract-001.md`. Next specify
  how such operand-sensitive Pack contracts are declared and enforced, then
  compare that reusable contract against the source-grounded Join, Store, and
  Publish bridges. Reader architecture stays deferred.
- Consolidated the reusable declaration and enforcement boundary in
  `genero-operation-contract-schema-001.md`. It
  distinguishes the generic header/authority checks, Pack predicate
  evaluation, adapter identity/receipt work, and service-owned effects. The
  Loom source proposes in-log rule checks but says enforcement is not built;
  any canonical Genero membership rule must run on all accept/replay paths, not
  only in a View. Compared System admission, Join stage, Store promotion, and
  Publish, while preserving their different effect and recovery contracts.
  Next compare Dispatch/Run and Digest/Join, then close production identity and
  receipt gaps before returning to Reader architecture.
- Reconciled Dispatch/Run/Digest against current MAKE `f670eb4` and Mach
  `c8f1e90`; fetched `origin/main` matches both, and Stream `origin/main` is
  unchanged. MAKE pins Dispatch/route and native Run ID at submission, checks
  the exact active approved Run, and validates returned bytes before Digest
  review. Current Mach writes Run-level `agent_start` before `Popen`, records
  no child PID/invocation ID, and `tee_exec` can return 127 when no process was
  created; multi-step flows overwrite those Run-level timestamps. The Digest
  does not bind the Mach Run or child process. MAKE's sealed execution report
  separately binds its task/action journal, Dispatch hash and artifact hashes,
  but carries no Mach Run or child-process identity. The earlier `ea804d6` synthetic
  event contract is therefore future requirements, not current Mach telemetry.
  c98/c99 remain unassigned to the outer Run and unearned for an invocation.
  See `dispatch-run-digest-current-contract-001.md`; next resolve how a
  process-attributed result can be evidenced without treating byte integrity
  or a Run status as process proof.
- Added cumulative evidence grades G0 byte-verified, G1 Dispatch-bound, G2
  Run-bound, G3 process-attributed, and optional G4 provider-correlated. The
  source-grounded assessment says the current Digest is Dispatch-bound (G1)
  and byte-verified, but lacks persisted Run linkage (G2), per-invocation
  process attribution (G3), or provider correlation (G4). Review and business
  acceptance do not upgrade provenance; a failed process may still be
  attributed as failed, while launch failure earns no c98/c99. The synthetic
  grade probe passed nine thresholds/refusal cases and checked all 128 fixed
  coordinate natures in run `20261204T091205942419Z`. See
  `process-attribution-evidence-grades-001.md` and
  `traces/attribution-grades-001/results.json`. This is a candidate Genero
  contract, not current service behavior; Reader architecture remains deferred.
- Specified the per-invocation evidence envelope and extended the real v0.1b
  Reader composition through c98/c99 → c64 → c66/c2 → c10 → J1 stage → S1
  promotion. c98 establishes an owned resource's `underway` property; c99
  cites and undoes that fact, changing only D (`98 XOR 99 = 1`). Both phases
  are `instant`; nonzero exit still earns c99 with `outcome=failed`. The
  Reader refuses unlinked c99, duplicate c99, and c99 for a different subject.
  Current v0.1b refuses arbitrary `run_id`/PID/event fields in entry bodies
  (101), so those details live in a canonical external envelope whose hash is
  carried by c66 and c2. The c2 `ev.records` link to c66 changes only F;
  Pack/service logic checks the envelope's cross-links to c98/c99/c64 and each
  returned file hash. c10 review and Join guards remain independent of grade.
  Current MAKE remains G1; synthetic exact evidence reaches G3. Final Reader
  pass: `20261204T093551473810Z`. It verifies all 11 coordinates' full
  nature and the complete Digest/Join/Store composition. Recorded harness
  failures remain: `20261204T092236311456Z` found unsupported ad hoc body keys;
  `20261204T092749742225Z` found a test helper omitting link output;
  `20261204T092812286398Z` found record position confused with coordinate c;
  `20261204T093511378586Z` found a test variable shadowed the file list. Each
  was corrected; no current service code was changed. See
  `process-invocation-evidence-envelope-001.md` and the updated
  `digest-join-reader-001.md`. Reader product architecture remains deferred.
- Expanded the same Reader composition to a source-shaped two-artifact
  Digest. `packets/packet.json` (role `packet`) is tied to the synthetic
  process envelope at G3; `mapping.json` (role `mapping`) is Dispatch-bound at
  G1. Tampering the mapping hash makes that file unverified without changing
  the packet's grade. MAKE's `verify_result` checks every file hash, while
  `services.join.integration.verify_request` selects only role `packet` as
  Join input. A candidate Join Pack rule requiring G3 for consumed packet
  inputs passes here, ignores the non-consumed G1 mapping, and refuses if the
  packet grade drops to G1. Current MAKE has no process-grade gate or persisted
  grade-vector field; this is a candidate Genero policy. Reader run
  `20261204T095125985584Z` passes. Rechecked current MAKE/Mach `origin/main`
  refs and live GitHub `main` source for `assembly/pipeline.py`,
  `assembly/regional_route.py`, and `lib/mach_exec.py`; the sources still show
  no Run/process ID bound to MAKE's Digest and Mach's `agent_start` preceding
  process creation. See `process-invocation-evidence-envelope-001.md` and
  `process-attribution-evidence-grades-001.md`.
- Followed packet provenance through Join and Store. MAKE's packet-stage
  manifest maps each packet hash to generated record IDs; its Join proposal
  hashes packet-stage/workspace inputs and exact output writes; the Store plan
  pins the proposal hash, and `_promotions` retains proposal/plan, Digest and
  Dispatch identities. The candidate Genero transform envelope adds each
  consumed packet's grade, Stream refs, packet-stage hash and row-to-packet
  links; the proposal hash then carries it into the S1 plan hash. The reference
  Reader accepts a c66 proposal report → c2 proposal assertion → c10 review,
  followed by the existing c12/c80 and S1 compositions. Changing the packet
  grade changes envelope, proposal and plan hashes. Current MAKE has no grade
  or row-provenance fields in its Join/Store records, so this remains a
  Genero contract proposal. Run `20261204T100106586615Z` passes. Failed run
  `20261204T095942605561Z` showed that c66 cannot be linked a second time by
  c10 after c2 has already consumed it (Reader refusal 611); citing c2 in c10
  gives the valid chain. See
  `join-store-provenance-continuity-001.md`. Reader architecture remains
  deferred.
- Continued Store provenance through the current Publish draft/build boundary.
  Publish regenerates the reviewed MAKE edition, checks its fingerprint and
  output hashes, emits an unpublished channel artifact, and binds a build
  receipt; it does not perform external release. The simulated P1
  release/delivery protocol is now explicitly a separate future operation.
  The synthetic Reader trace binds private row/input provenance to that build
  receipt with c66/c2 (`66 XOR 2 = 64`), then projects provenance grade,
  A/E/D review, editorial eligibility, publication lifecycle, and external
  delivery as distinct Lens fields. Downgrading G3 to G1 changes only the
  provenance field; the Lens routes no action and no release is modeled.
  Run `20261204T101418813211Z` passes. An initial lab check without the
  configured `STREAM_LAB_WORK` used the default `~/work` copy and reported a
  files/work-folder mismatch; rerunning save/index/check with the configured
  working-copy path passed with zero failures and historical snapshot warnings.
- Began deterministic Pack replay work in System admission. The candidate
  guard now sees only the prior log prefix: a c10 approval appended after c8
  is accepted by the generic Reader but cannot retroactively authorize that
  admission in Genero. Reader run `20261204T101941650514Z` passes, and reopened
  log replay reproduces the same verdict/reason in `20261204T102255408012Z`.
  Two attempts to add a c2 release declaration after c8 were refused by the Reader with
  707, even after adding a candidate grant; those failed runs are preserved and
  do not count as a late-c2 test. The exact prefix rule is recorded in
  `system-admission-guard-contract-001.md`. A pure evaluator vector then pins
  two synthetic Pack hashes to two BIND positions: an earlier c8 keeps its v1
  verdict after v2 is adopted, while later c8 entries use v2's approval rule.
  Reopen replay is identical, and retrospective v2 analysis is labeled
  separately. Run `20261204T102617853752Z` passes; it does not execute actual
  Stream BIND or Pack enforcement. JSON Pack declarations and shared
  history/vectors now drive both the Python candidate evaluator
  (`20261204T103655091913Z`) and an independent JavaScript evaluator
  (`20261204T103733143084Z`); they agree on exact-byte Pack hashes, prefix
  evidence and all three accept/refuse outcomes. A draft-07 schema validates
  the declarations and rejects an unknown field. Pack v2 names the version it
  supersedes. This is cross-language candidate-evaluator evidence, not Stream
  runtime conformance. The first ESM Ajv import failed in run
  `20261204T103708834193Z`; loading the installed module via `createRequire`
  fixed it. Next test duplicate rules, multiple-Pack conflicts and authority
  mutations. Runs `20261204T104247248487Z` (Python) and
  `20261204T104258103810Z` (JavaScript) exercise eight altered operands:
  release, manifest, invitation link, grant holder/scope/action, approval
  owner and operator. Both refuse each altered case. Follow-up
  `genero-pack-set-composition-001` splits admission authority and release
  integrity into two simultaneously active Packs. Runs
  `20261204T104938798092Z` (Python) and `20261204T105022785909Z` (JavaScript)
  agree: both Packs must pass, a c10 approval-owner mutation blocks the c8
  membership projection even while the admission Pack passes, and a missing
  required Pack refuses the incomplete profile. The test rechecks fixed table
  natures and preserves BIND addresses. This is candidate set-composition
  semantics with a synthetic unpositioned profile, not Stream runtime
  enforcement. The profile and c12 grant are not authenticated records. Runs
  `20261204T105358679735Z` (Python) and `20261204T105409970256Z` (JavaScript)
  reject same-name, same-version changed-hash forks and duplicate rule IDs.
  Runs `20261204T110115187888Z` (Python) and `20261204T110127294392Z`
  (JavaScript) additionally accept an explicit v1→v2 Pack upgrade that tightens
  the c10 approval to the exact manifest digest, refuse a mismatched digest,
  and preserve the earlier c8 verdict under its v1 Pack. When c12 and c10
  operands both fail, both refusals appear in stable Pack-name order. These
  remain candidate semantics, not Stream runtime enforcement. For activation,
  the existing source-grounded authority probe requires pinning the exact
  writer/Reader contract, authenticating the submitter in a trusted adapter,
  and separately checking log-write 709, record-for 706, and the business
  grant (`20261204T082338502163Z`). Next resolve that writer contract and
  authority lineage; Reader product architecture remains deferred. The
  proposed near-term operating boundary is consolidated in
  `genero-interim-activation-boundary-001.md`: Stream supplies replayable
  coordination evidence, a trusted adapter enforces Genero's conditional
  Pack rules, and effect-owning services perform work and provide receipts.
  Its immediate gate is an end-to-end c24→c8 writer rehearsal with authenticated
  `rec`/`for`, separate 709/706/business grants, and identical reopen/replay
  projections. Rechecked the published candidate table at
  `labs/2026-11-30-primitives-verbs-lineage-muse/artifacts/verb-table-0-127.html`:
  run `20261204T110642192612Z` confirms all 128 rows match
  `c = 64F + 32S + 16M + 8O + 2R + D`, including relation's two-bit coding,
  with all six single-axis contrasts intact. This verifies table encoding;
  proposed verb meanings and names remain open for owner adoption.
- Completed the next interim activation probe with a synthetic trusted-writer
  adapter against the Python v0.1b reference Reader. Evidence run
  `20261204T112219277171Z` (first complete run:
  `20261204T112049001475Z`) passes c2 CREATE → c10 ATTEST → c24 INVITE → c8
  ADMIT with separate c12 GRANT; the table's six-bit nature is derived from
  Stream operands and stays fixed. It refuses caller-supplied `rec`/`for`,
  distinguishes Reader-enforced 709 and 706 from the business grant, and
  reproduces the conditional Pack projection after reopen. Direct generic
  Reader append accepts c8 without c24, proving the adapter must be an
  unavoidable write boundary. The authenticator is a synthetic token map,
  Pack profile is adapter configuration rather than BIND, and no production
  identity or service effect was tested. See
  `experiments/assemble-map/notes/genero-interim-activation-boundary-001.md`,
  `experiments/assemble-map/notes/genero-next-checkpoint-001.md`, and
  `experiments/assemble-map/traces/genero-trusted-writer-rehearsal-001/results.json`.
  Next: source-ground one real service-owned operation through authority,
  Pack predicates, effect and receipt/recovery; Reader product architecture
  stays deferred.
- Completed the Genero architecture synthesis in
  `experiments/assemble-map/notes/genero-architecture-001.md` with a browser
  view at `experiments/assemble-map/view/genero-architecture.html`. It brings
  together the tested System admission, Join stage, Store promotion and
  Publish draft/provenance compositions; preserves each coordinate's
  six-bit header nature; and separates Packs, the trusted writer, effect
  services, Reader, attributed Lenses and UI Views. The current design
  direction is Stream-centered coordination/evidence with service-owned
  effects, while later state-ownership changes remain open. The updated next
  checkpoint names the bounded pilot sequence: production identity and
  exclusive writer, one effect adapter with recovery, then Lens and View.
- Created the integrated Genero study page at
  `experiments/assemble-map/view/genero-study.html`. It brings the system
  architecture, the six header axes and fixed 128-position nature, the tested
  admission/Join/Store/Publish compositions, identity and Pack boundaries,
  Assemble design implications, activation gates and source evidence into
  one searchable, section-filtered page. Inline SVG illustrations keep the
  diagrams available offline. The page is linked from the architecture map;
  its workflow cards can be filtered independently.

## Landing note — 2026-12-12

Preserved from branch `lab/assemble-study` into main as a lab entry.
Standing unchanged: the six compositions are owner-confirmed readings,
not an adopted Verb Pack; each still needs its Pack rule written. X1
identical retry remains a confirmed gap needing a domain contract. The
P1 receipt contract remains a draft for owner review. Work predates
v0.1c (r3/v0.1b-era reader checks); re-verification against v0.1c is
future work, not claimed here. The branch's root `experiments/`
duplicate was not landed: `files/experiments/assemble-map/` inside
this lab supersedes it. Preservation is not adoption.
