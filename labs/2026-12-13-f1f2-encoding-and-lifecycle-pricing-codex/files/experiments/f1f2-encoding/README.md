# F1/F2 sector encoding and lifecycle pricing

Lab work in progress. The comparison is experimental: neither the byte layout nor the implementation below is an adopted Stream encoding or a legality proof. The intended authoritative context is main `e82d49bcfdb100be7ac858701d269d79080c4c74`. The local lab base is `687a14b61fda1ca9142261b49f78de6f4c657fe6` because direct GitHub DNS is unavailable; the later context was read via the connected GitHub service. A publication branch must use the later base.

The source corpus gives scenario outlines, not 50–100 executable events per scenario. `corpus.py` expands them into named synthetic events and short numeric fields; these are **pricing fixtures, not demonstrated legal Stream traces**. Eight different production batches, sources or invoices supply realistic repeated shapes but are introduced by this experiment, not observed data. Amounts, manifests, conditions and detailed grants are not represented. The F1 settling bar cannot yet be applied to these totals because legality and equal outcomes have not been demonstrated.

Gen-spec-1 specifies horizon expiration and promotion boundaries, but does not define an executable pace-mismatch rule or an implementation of closure offers, and the owner's auto-acceptance note explicitly says that mechanism is not adopted. `probes.py` lists every source illegal probe, its cited basis, and the results of isolated *assumed* guards. `unknown` means the needed guard is not specified by the supplied context. A guard-level pass is not acceptance of a complete move. Passive and enforced annotation differ by hypothesis in whether the horizon guard is applied; enforcement is not an inherent limitation of annotation. The hypothetical horizon ablation changes its guard result; pace and reason remain unknown and cannot be demoted from this experiment.

## Experimental byte accounting

`pricing.py` encodes each candidate entry as a selector, short parent-relative board path triplets, synthetic operation/signifier, time delta, extras mask and recorder reference, and varint tagged numeric fields. The recorder is explicit on every record. It decodes each record and verifies equality to the input. This is an experimental record grammar, not v0.1c bytes or a gen-spec encoding. It assumes pre-shared numeric dictionaries and short values; dictionary distribution, board genesis, complete payloads, authentication, per-record transport framing and shared-state synchronization are not charged. No accounting below is an authenticated wire size. The parent/child tuples are assumptions, not proven genealogies.

An initiation-centre opening puts metadata in one entry; `alpha-separate` uses one alpha entry and one metadata entry per board; `alpha-inline` stores the identical metadata on its alpha entry. Each entry is charged as one *proxy* author step. Actual interface gestures are unmeasured. Under these stated assumptions, encoded sizes are:

| Scenario | Centre entries / bytes / steps | Alpha separate | Alpha inline |
|---|---:|---:|---:|
| S1 manufacturing | 53 / 922 / 53 | 57 / 971 / 57 | 53 / 922 / 53 |
| S2 research | 51 / 894 / 51 | 56 / 956 / 56 | 51 / 894 / 51 |
| S3 settlement | 50 / 871 / 50 | 54 / 920 / 54 | 50 / 871 / 50 |

`corpus.py` records each event name and entry hex in the test stdout. The metadata placement assumption completely determines the entry advantage in this proxy. There is no demonstrated >=20% byte or entry saving here, and no valid settling conclusion.

## Lifecycle prices in the centre model

These are sums of experimental entry encodings, inclusive of the listed setup entries and recorder fields, with the same omissions above. They are not exhaustive end-to-end costs or proven legal sequences. The price depends on the fields, length of identifiers, amount and path depth.

| Isolated sequence and assumptions | Entries | Bytes |
|---|---:|---:|
| Initiate one child | 1 | 23 |
| Initiate, suspend consuming, resume before expiry | 3 | 49 |
| Initiate, suspend holding, resume | 3 | 49 |
| Record an observation then promote | 2 | 32 |
| Send a closure offer (no response assumed) | 1 | 15 |
| Cross-owner C: request, manual grant, admission | 3 | 41 |
| Cross-owner C: create auto grant, request, explicit auto-accept receipt, admission | 4 | 55 |
| Cross-owner C: admission with existing standing grant | 1 | 17 |

The auto-acceptance row is a proposed design, not an adopted grant kind; an implementation might not have a separate receipt. The standing-grant row assumes pre-existing sufficient scope and does not amortise its creation. The observation/promote row does not establish preservation of subject/object/kind or the guard's outcome. Full hex and alternative-alpha prices appear in the recorded output.

## Evidence and open work

`pricing.py` tests varint boundaries and per-entry round trips. `corpus.py` verifies the synthetic fixture lengths and emits all encoded records. `probes.py` emits the guard-isolation table; it is not a semantic test. A first corpus test failed because S3 had 49 entries; a counterparty-contact event was then added to the hypothetical settlement scenario, and the rerun passed. That 50-entry minimum is a size requirement, not evidence of legality. Tests and failures are preserved in the lab evidence.

Still needed: independent stateful legal transition and replay checks, explicit amounts and metadata necessary to establish same outcomes, executable verdicts for every illegal probe, and sufficient semantics to exercise pace and reason ablations. The present lifecycle rows also need a validated alpha mapping and true end-to-end transport costs before they answer the requested sequence comparison.

## Recorder and authority handoff to Claude lane

- Preserve actual recorder fields in every priced act: FND-113 found that a bare settlement was refused by the v0.1c kernel. A candidate gen-spec recorder inheritance rule is not established.
- In-act C requires authority over both the boundary and member. Missing cross-owner consent, partial consent, standing grants and an explicit request/grant flow must be distinguished. Scoped auto-acceptance is a design question, not an adopted mechanism.
- This lane needs an independently executable eligibility and transition model for the selected corpus. Record, for each probe, the pre-state, operation, actor, target, exact guards and typed refusal; absent rules should be marked unknown rather than treated as an acceptance.
- State whether horizon, pace and reason metadata in an alpha annotation are semantically enforced. Passive annotations and enforced annotations are distinct alternatives; charging one while judging the other would bias the comparison.

## Source and reporting boundaries

Compare each S1–S3 scenario separately, preserve identical intended outcomes, and charge setup, recorder, request/grant and other additional entries. Specify how board paths, identifiers, values, timing, framing and inherited metadata are encoded and count actual bytes. Dictionary/bootstrap and authentication costs omitted from a proxy must be visible. For F2, report which test changes when each attribute is removed and identify semantics stipulated by the experiment. The settling bar is a question for the driver, not an adoption.
