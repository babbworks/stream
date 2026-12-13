# F1/F2 sector encoding and lifecycle pricing

Lab work in progress. The comparison is experimental: neither the byte layout nor the implementation below is an adopted Stream encoding or a legality proof. The intended authoritative context is main `e82d49bcfdb100be7ac858701d269d79080c4c74`. The local lab base is `687a14b61fda1ca9142261b49f78de6f4c657fe6` because direct GitHub DNS is unavailable; the later context was read via the connected GitHub service. A publication branch must use the later base.

The source corpus gives scenario outlines, not 50–100 executable events per scenario. `corpus.py` expands them into named synthetic events and short numeric fields; these are **pricing fixtures, not demonstrated legal Stream traces**. Eight different production batches, sources or invoices supply repeated shapes but are introduced by this experiment, not observed data. Quantity values are encoded for stock transfers; manifests, conditions and detailed grant scopes are not represented. The F1 settling bar cannot yet be applied to these totals because full legality and equivalent Stream outcomes have not been demonstrated.

Gen-spec-1 specifies horizon expiration and promotion boundaries, but does not define an executable pace-mismatch rule or an implementation of closure offers, and the owner's auto-acceptance note explicitly says that mechanism is not adopted. `probes.py` lists every source illegal probe, its cited basis, and the results of isolated *assumed* guards. `unknown` means the needed guard is not specified by the supplied context. A guard-level pass is not acceptance of a complete move. Passive and enforced annotation differ by hypothesis in whether the horizon guard is applied; enforcement is not an inherent limitation of annotation. The hypothetical horizon ablation changes its guard result; pace and reason remain unknown and cannot be demoted from this experiment.

`probe_matrix.py` provides a second, fully specified hypothetical policy for all 17 probes with each pre-state and guard verdict in its recorded output. With enforcement shared by both forms, the candidate model refuses 6/6 S1, 5/5 S2, and 6/6 S3 probes under both A and B. If B's horizon annotation is made passive, the two S1 expiry guards pass; the other 15 isolated guards still refuse. These are consequences of the stipulated policy, not evidence that annotation must be passive, that a whole move would be accepted, or that either encoding is a legal Stream execution. In particular, retry identity, no-supremum handling, forced-closure and the holding clock are model choices. `probes.py` remains the source-based account of which guards are unspecified.

For each probe the same script emits the candidate bytes and framed total for the complete scenario fixture plus that attempted act, for centre, separate and inline annotation. The attempt is appended for accounting; its hypothetical pre-state is **not** asserted to occur at the endpoint of the legal fixture. Its small pre-state fields are explicitly charged in the attempt, even though a future shared-fold encoding might derive them. Centre totals range S1 1,018 bytes, S2 979–981, S3 996–998; separate-annotation totals are S1 1,071, S2 1,063–1,065, S3 1,049–1,051; inline totals match centre in this layout. Full per-probe values, attempted bytes, and isolated guard outcomes are in the recorded output. Framing and snapshot choices make these sensitivity figures rather than spec wire lengths.

## Experimental byte accounting

`pricing.py` encodes each candidate entry as a selector, short parent-relative board path triplets, synthetic operation/signifier, time delta, extras mask and recorder reference, and varint tagged numeric fields. The recorder is explicit on every record. Each sequence includes the four-byte `F1P1` marker, varint entry count, and a varint length before every entry; the script decodes the entire frame and verifies each recovered record. All totals below include this **experimental framing** once per sequence. This is not v0.1c bytes or a gen-spec encoding. It assumes pre-shared numeric dictionaries and short values; dictionary distribution, board genesis, complete payloads, authentication and shared-state synchronization are not charged. No accounting below is an authenticated wire size. The parent/child tuples are assumptions, not proven genealogies.

An initiation-centre opening puts metadata in one entry; `alpha-separate` uses one alpha entry and one metadata entry per board; `alpha-inline` stores the identical metadata on its alpha entry. Each entry is charged as one *proxy* author step. Actual interface gestures are unmeasured. Under these stated assumptions, encoded sizes are:

| Scenario | Centre entries / bytes / steps | Alpha separate | Alpha inline |
|---|---:|---:|---:|
| S1 manufacturing | 53 / 998 / 53 | 57 / 1,051 / 57 | 53 / 998 / 53 |
| S2 research | 51 / 959 / 51 | 57 / 1,043 / 57 | 51 / 959 / 51 |
| S3 settlement | 50 / 978 / 50 | 54 / 1,031 / 54 | 50 / 978 / 50 |

`corpus.py` records each event name and entry hex in the test stdout. S2 charges the replacement correction as a depth-three opening, with the local numeric reason value 3 meaning `replaces`; it does not treat that spawn as a regular act. The metadata placement assumption completely determines the entry advantage in this proxy. There is no demonstrated >=20% byte or entry saving here, and no valid settling conclusion.

Against the separately encoded annotation alternative, the centre saves 7.0% of entries and 5.0% of bytes in S1, 10.5% and 8.1% in S2, and 7.4% and 5.1% in S3. Against inline annotation it saves 0% in all three. These are conditional on the modeled metadata placement and omitted costs; the independent equal-verdict/equal-outcome premise has not been established.

## Lifecycle prices in the centre model

These are sums of experimental entry encodings, inclusive of the listed setup entries and recorder fields, with the same omissions above. They are not exhaustive end-to-end costs or proven legal sequences. The price depends on the fields, length of identifiers, amount and path depth.

| Isolated sequence and assumptions | Entries | Bytes |
|---|---:|---:|
| Initiate one child | 1 | 29 |
| Initiate, suspend consuming, resume before expiry | 3 | 57 |
| Initiate, suspend holding, resume | 3 | 57 |
| Record an observation then promote | 2 | 39 |
| Send a closure offer (no response assumed) | 1 | 21 |
| Cross-owner C: request, manual grant, admission | 3 | 49 |
| Cross-owner C: both owners missing, two requests, two grants, admission | 5 | 75 |
| Cross-owner C: create auto grant, request, explicit auto-accept receipt, admission | 4 | 64 |
| Cross-owner C: pre-existing auto grant, request, explicit receipt, admission | 3 | 49 |
| Cross-owner C: admission with existing standing grant | 1 | 23 |

The auto-acceptance row is a proposed design, not an adopted grant kind; an implementation might not have a separate receipt. The standing-grant row assumes pre-existing sufficient scope and does not amortise its creation. The observation/promote row does not establish preservation of subject/object/kind or the guard's outcome. Full hex and alternative-alpha prices appear in the recorded output.

## Evidence and open work

`pricing.py` tests varint boundaries and per-entry round trips. `corpus.py` verifies the synthetic fixture lengths and emits all encoded records. `replay.py` verifies that the decoded business acts are identical under all three encodings and checks a deliberately narrow business-state model: eight batches shipped, eight findings promoted and contacted for publication, and eight invoices settled with a conserved zero escrow balance. This is a check on the fixture's own business assumptions, not proof of Stream legal state or a complete interpretation of the entries. `probes.py` emits the guard-isolation table; it is not a semantic test. Run `python3 experiments/f1f2-encoding/check_all.py` to execute all ten checks in one pass; run each file separately for detailed output. A first corpus test failed because S3 had 49 entries; a counterparty-contact event was then added to the hypothetical settlement scenario, and the rerun passed. That 50-entry minimum is a size requirement, not evidence of legality. Tests and failures are preserved in the lab evidence.

Still needed: independent stateful legal transition and replay checks, explicit amounts and metadata necessary to establish same outcomes, executable verdicts for every illegal probe, and sufficient semantics to exercise pace and reason ablations. The present lifecycle rows also need a validated alpha mapping and true end-to-end transport costs before they answer the requested sequence comparison.

## Additional executable proxy checks

`attacks.py` mutates the replay fixture and confirms that its narrow business model refuses five named conditions: missing operator grant, promotion without a report, publication without promotion, duplicate settlement and escrow overdraft. These are assertion failures in this model, not native Stream refusal codes or coverage of every F1 probe.

`lifecycle.py` runs an explicitly stipulated clock: with a ten-unit horizon, suspend at time 3 and resume at time 12, consuming mode refuses while holding mode accepts; removing the horizon guard makes consuming mode accept. It also checks promotion-once and a closure offer that leaves the child open. The chosen clock arithmetic, identity semantics and closure behavior are model assumptions. These guard checks are separate from the byte counts above; the traces have not been shown to decode into a native Stream state.

`ablation.py` additionally demonstrates *conditional* pace and reason ablations using two explicitly invented policies: a daily unbuffered-delivery gate and a rule that a contest cannot automatically promote an objection. Each changes an isolated candidate verdict when removed; controls show the hypothetical rules also allow a timely delivery or explicit promotion. Neither policy is specified by gen-spec-1, so these results establish only what those chosen policies would do, not that pace or reason earns its field or that either should be demoted. The pace and reason rows of `probes.py` remain unknown for the supplied specification.

`consent.py` models two independent ownership checks: it refuses either a foreign member or a foreign boundary until the missing owner grants, tests a partial-consent state and a revoked pending grant, and checks that a later revoke leaves an already completed admission recorded. It also exercises same-owner admission. Scope matching, delegation, expiry, signatures and concurrent revocation are omitted. The auto-acceptance entry in `pricing.py` is only a proposed price under the stated hypothetical receipt convention.

`native_c.py` reuses six concrete upstream in-rule lab fixtures against its in-memory C-patched v0.1c kernel and Legal(). Both refuse a foreign member without its grant, a foreign boundary without its grant and two foreign owners with only the boundary grant; both accept each single-foreign-owner case after the matching grant and the two-foreign-owner case after both grants. These are native-kernel checks of authority, not a replay of the proxy byte streams or a test of request or auto-accept transport. The upstream classifier still emits its historical `OPEN-in-C` rule label; the later owner decision adopted C. Its first attempted run from the saved lab copy failed because that copy resolved the seed path as though it were an opened lab; the subsequent run reconstructs the expected folder shape temporarily and passed. Both runs are preserved.

## Recorder and authority handoff to Claude lane

- Preserve actual recorder fields in every priced act: FND-113 found that a bare settlement was refused by the v0.1c kernel. A candidate gen-spec recorder inheritance rule is not established.
- In-act C requires authority over both the boundary and member. Missing cross-owner consent, partial consent, standing grants and an explicit request/grant flow must be distinguished. Scoped auto-acceptance is a design question, not an adopted mechanism.
- This lane needs an independently executable eligibility and transition model for the selected corpus. Record, for each probe, the pre-state, operation, actor, target, exact guards and typed refusal; absent rules should be marked unknown rather than treated as an acceptance.
- State whether horizon, pace and reason metadata in an alpha annotation are semantically enforced. Passive annotations and enforced annotations are distinct alternatives; charging one while judging the other would bias the comparison.

## Source and reporting boundaries

Compare each S1–S3 scenario separately, preserve identical intended outcomes, and charge setup, recorder, request/grant and other additional entries. Specify how board paths, identifiers, values, timing, framing and inherited metadata are encoded and count actual bytes. Dictionary/bootstrap and authentication costs omitted from a proxy must be visible. For F2, report which test changes when each attribute is removed and identify semantics stipulated by the experiment. The settling bar is a question for the driver, not an adoption.
