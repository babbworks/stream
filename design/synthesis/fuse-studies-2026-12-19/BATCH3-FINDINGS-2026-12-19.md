# Fuse Batch 3 — findings (staged locally, nothing adopted, nothing pushed)

Date: 2026-12-19. Owner tapped Batch 3. Main is now `90e9449` (tablet
lab PR #197); gen-spec-2 text verified unchanged (SHA-256
`e1e5531a…3758ef7`, 1,750 lines), so all section citations stand.
Items: C016 genesis honesty, C024 estimate discipline, C029 local/global
hardness. Probe: `batch3-framing-fence-probe.py`, output
`batch3-probe-results.json.txt`, assertions pass.

## C016 — genesis honesty: the spec already passes its own audit

What it asks: GENESIS is an authored, forced first distinction — a policy
act with content — never presented as spontaneous emergence, mixture, or
automatic empty bottom. The wording audit over the full spec text found
the honest markers all present and spontaneity language absent:

- §0 states the origin honestly, steps graded FORCED / CHOSEN /
  STIPULATED, "nothing presented as derived where it is stipulated", and
  no later section may cite the front matter as proof of a stipulation.
- Five minimized stipulations named at the joints; axis minimality
  stated unproved; kind trees "authored vocabulary… they are not
  derived"; purpose explicitly not in the mark, entering once at
  INITIATE.
- Root trust: GENESIS self-authorising but bounded in the same breath —
  principal and owner boundary "taken as given, authenticated outside
  the kernel"; kernel derives everything after GENESIS and nothing
  before it; second GENESIS refuses.
- GENESIS/opening field list (F5, §3.2): owner, boundary, profile hash
  and parameters, centre fields, placement, kind roots, initial grants
  — all explicit, "no field supplied by default; omission refuses".
- Zero hits for spontaneous / emergent / self-organising / for-free.
  "Bottom" appears 15 times, always permission-order language (grant
  uses = 0, born-empty bottom authorising nothing, §5.2), never attached
  to GENESIS itself.

Residual risks, wording only: "self-authorising" could be misread as
spontaneous authority if quoted without its bounding clause;
"generative unfolding" and "draw a distinction" name no drawer, answered
honestly by grading the mark STIPULATED. Recommendation: C016 is
realisation-complete at spec level; remaining work is keeping public/
site copy to the same standard (genesis prose audit, STMT-312) and
anchor-shape display in the Reader (genesis provenance). No spec change
needed; this item can close in the adoption batch as *already satisfied
by §0/§3.2*, with the audit as evidence. Cost: genesis validation only,
author declares once — already paid.

## C024 — estimate discipline: fence strong, estimate itself undefined

What it asks: an estimate is labelled an estimate; a sample observes and
changes nothing; probability lives in views and never leaks into enacted
state, authority, balance, or the authority clock.

The fence around strata is genuinely strong law (§6): enacted / reported
/ projected with F tag stored and checked; reported or projected grants,
balances, initiations never act as enacted fact; projected material
never promotes and never crosses — the only crossing is a fresh enacted
act citing the projection, checked in full as if the projection did not
exist, citation as provenance not authority; reported crosses only by
promotion with authority, same relation/class, adjust + reason, once;
sample purity strict in every stratum (posts nothing, settles nothing,
consumes no grant use); approximants labelled (§7.1); Reader labelling
required for stratum and approximant (§12); time enters only through
anchors (§9), so cadence-derived time cannot move the authority clock.

The gap is the estimate itself. The word "estimate" occurs exactly twice
in the spec: the §14 fuse list, and the ESTIMATE verb at position c82 in
Appendix B. "Probability" occurs zero times. So there is an ESTIMATE
position but no estimate discipline clause: nothing requires an estimate
to carry source, method, or horizon (the labels the fuse dialogue
specified), and two leak paths are open in the model:

1. **Estimate as measure.** An estimate entered as the measure `m` of an
   enacted act is indistinguishable from a measured value. The fence
   guards strata, but an enacted estimate never enters a non-enacted
   stratum to be fenced.
2. **Estimate summed in a view.** §12 requires labelling, but no rule
   forbids a Reader view summing labelled estimates into an enacted
   total. Labelling is necessary, not sufficient.

Recommendation, accumulated not patched: estimate discipline clause
candidate — estimate acts/fields carry source + method + horizon labels;
estimate measures are typed distinct from measured (approximant label
mandatory, §7.1 already requires the label, this names its content);
views never sum across the estimate/enacted boundary into one total;
STMT-092 cadence test as vector. Cost: local stratum/sample check,
author declares estimate basis where a profile requires it, metadata
bytes on estimate acts only, Reader labels. Medium invariant risk until
then, precisely at the two leak paths. This is a genuine candidate for
the adoption batch, unlike C016.

## C029 — local/global: three global questions named, hardness parked

What it asks: per-act guards are cheap local arithmetic; global
questions may be hard or invisible locally, and their costs must be
priced separately, never hidden inside per-act numbers. Settling test:
name one global question precisely, or park.

Three named precisely, each already partly priced in law:

- **GQ-A, candidate-set size.** How large is the signifier candidate set,
  per board/family/depth/kind, in a stated corpus? §13.1 already calls
  this "the missing input to any two-byte claim" and requires bounds +
  distribution before any byte/speed/address claim; exceeding declared
  population bounds refuses fail-closed. Local act judging is O(1)-ish;
  resolving a two-byte signifier scans a whole-board candidate set. Toy
  scan timings in probe output illustrate linear growth; real numbers
  need a corpus, which is the owed evidence.
- **GQ-B, canonical reorder cost.** History digest is over canonical
  order of independent acts (§10.1a); appending is no longer O(1) by
  construction. Legality of one act is local; digest maintenance is a
  global sort/conflict-graph property. Priced where? Not yet — owed a
  cost statement with bounds, same discipline as §13.1.
- **GQ-C, closure completeness.** Closure must enumerate every
  (boundary, kind) book including zero/negative (§4.4); omitting one
  refuses. Completeness is whole-board, invisible from any single act,
  priced at closure rather than per act — correctly, and already law.

Hardness proper: no easy-to-state, hard-to-decide, locally-invisible
question was exhibited. State explosion (STMT-219) is permanent —
exhaustive exploration only for the small fixed kernel, not log state —
and is managed by bounds, not solved. Recommendation: keep the
priced-global-costs discipline (already §13/§13.1 law), record GQ-A/B/C
as the named global questions with GQ-A corpus measurement and GQ-B cost
statement owed, and park the hardness remainder with STMT-390's honest
note standing: such a question may not yet have been asked. Cost:
sender/receiver + kernel at setup/sync/closure, 0 on ordinary acts.

## Batch 3 summary, and the whole sweep

- C016: close as already satisfied by §0/§3.2, audit as evidence; site
  copy held to same standard.
- C024: real candidate clause (estimate labels, typed measure, view
  no-sum rule) for the adoption batch; two leak paths named.
- C029: discipline already law; three global questions named, two
  measurements owed, hardness remainder parked.

All three batches are now done. The fourteen items, accumulated:
Batch 1 views (C007/C011/C012 distinctions real at fixture strength,
C017 usefulness gate, C030 naming-only evidence); Batch 2 (C010 benign-
race gap + framing owed, C014 defer corrected, C044 ripest, C037 stages
assigned, C006 adopt-or-close); Batch 3 above. C040 parked untouched
throughout. Nothing adopted, nothing pushed; ledger carries evidence
columns for all three batches. The ripe next move is one landing batch
(evidence + ledger currency pass) and/or the two owner decision cards
(benign race, C006 adopt-or-close), each on your tap.
