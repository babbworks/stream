# TO direction, phase, and settlement audit

## Question and status

Do the candidate TO direction and separate phase axes define when a paired quantity effect occurs, what begin/end/sample means, and whether a transfer is settled? This audit compares design generations and localizes remaining rules; it does not select a settlement model.

## Source evidence and generation boundaries

- Plan 12 §4 defines TO direction relative to the subject anchor: `out` posts subject→object and `into` posts object→subject. It specifies exact nonnegative `q`, paired signed postings, per-transaction/book/unit balance, and explicit boundary source/sink or conversion.
- Plan 12 §4.1 makes phase temporal shape separate from direction and modality, defines sample as point observation in an ongoing series, and requires a legality rule for every coordinate/phase combination.
- Note 19 §4 describes TO broadly as evaluating a transition with a directed effect, then treats paired conserved quantity transfer as a STREAM specialization. It explicitly says a present obligation can concern future settlement and that this must remain distinct from hypothetical modality.
- Note 18 §8 gives a concrete paired balance rewrite for distinct accounts with `q > 0`, exact compatible scale, authority and sufficient funds where overdraft is forbidden. It leaves reservations, conversions, partial settlement, losses and external flows to further conventions.
- Current v1 `design/stream/the-books.md` distinguishes explicit transfer postings from implied postings derived when an activity span closes with `use` and `pool`; that end-phase case posts resource consumption from pool to activity. It does not define the unfolding TO/end cell.
- Current lab `to_transition.py` implements only TO/out/instant with caller-supplied accounts/units and rejects `q <= 0`. This is one prototype choice matching note 18's strict-positive example, not a resolution of plan 12's nonnegative signature.

## Direction × phase cross-product

The companion `experiments/context_probe/to_phase_crossproduct.csv` lists the eight direction × phase cases and links each to the two modality rows in the full operator matrix. Key conclusions:

- **Instant:** both directions have candidate paired postings. The TO/out/actual/instant lab transition covers only one local shape. Actual/possible separation does not itself say whether the external exchange settled.
- **Begin/end:** no general candidate effect is selected. Begin could denote a transfer process, a commitment, or a reservation; end could close that process, record settlement, or merely mark its activity boundary. No one is inferred. Current v1's end-phase `use` posting is version-specific evidence for an implied Books effect, not a general TO mapping.
- **Sample:** a point observation may describe quantity/flow, but the source does not say whether/how it changes a balance. It must not be silently treated as a transfer posting.
- **Future settlement vs possible:** an actual obligation with a due/future settlement can belong to actual state. A merely possible transfer belongs in planning. These must not be collapsed into phase or settlement status.

## Quantity-domain discrepancy

There is a concrete candidate mismatch: plan 12 §4 allows exact `q >= 0`; note 18 §8 assumes `q > 0`; the current prototype enforces finite positive `q`. The available sources do not say whether zero is a valid no-op, a refused transfer, or a sign of an invalid request. Do not report the prototype's stricter guard as the plan's general rule. Partial quantity, rounding/scale, overdraft, self-transfer, conversion, external boundaries, loss, fees, and reversal/correction also remain policy or encoding obligations.

## Decision record

- **Decision:** Keep TO direction, phase, actual/possible modality, effective time, and evidence/settlement status distinct in analysis.
- **Decision:** Preserve current instant paired-posting cells as candidate only; keep begin/end/sample open. Do not infer TO/end from v1 activity-use postings.
- **Decision:** Mark the `q >= 0` versus `q > 0` discrepancy as unresolved; do not silently broaden the positive-only prototype or narrow the plan signature.
- **Not decided:** Whether TO begin reserves, whether TO end settles, whether sample can affect Books, endpoint/clock semantics, zero-quantity behavior, or required evidence for “settled”.
- **Reason:** Sources treat transfer direction, phase, future obligation, modality, measurement evidence and settlement as distinct concepts but do not give their full cross-product.
- **Confidence:** High for the generation/scoping distinctions and the explicit quantity wording mismatch; low/undetermined for intended TO phase semantics.
- **Next:** Build conditional TO vectors for zero quantity, internal/external boundary, possible vs actual future obligation, and begin/settle lifecycle. Add owner-approved semantics before changing the prototype or promoting these cells.

## Sources

- `docs/creation/review/12-codeable-unfolding-kernel-plan.md` §§4–4.2.
- `docs/creation/review/18-seed-reduction-against-the-transcript.md` §8.
- `docs/creation/review/19-generative-world-model-and-matrix.md` §§4–6.
- `design/stream/the-books.md` §§“Two kinds of movement” and “Spans, remainders and ratios”.
- `design/stream/verbs-and-phases.md` “Why the phase earned its own dimension”.
- Current lab `experiments/context_probe/to_transition.py`, `operator_matrix.csv`, and `typed-transition-cross-family-audit.md`.

## Review vector file

`experiments/context_probe/to_effect_vectors.csv` provides eight conditional cases covering a positive internal transfer, zero amount, possible-mode isolation, actual future obligation versus hypothetical transfer, begin/end lifecycle, external boundary crossing, partial settlement, and sampled quantity. The oracle status distinguishes candidate calculations from questions that still lack a unique answer. None is an executable or normative conformance test.
