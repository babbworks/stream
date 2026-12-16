# Claude lane handoff: Reader topology

- EXT-WORK-060 is represented as an experimental derived Reader view on base `f0a3096`; no decision or kernel mutation is made.
- Verb Table v1 supplies 128 names and positions. Seven one-bit neighbours are coordinate adjacency, not eligibility. R is shown as two bits.
- PR #128's phase-law relation supplies 8 states and 384 state/event trials. The model has 35 unreachable ordered state pairs and two states (`Rt`, `U`) with only sample continuations. The reversal interval and other kernel checks are outside this phase model.
- The prototype replays 72 non-batch frozen vectors: 325 accepted, 55 refused, 41 unmodelled entries. KB01/KB02 are excluded because this view does not flatten atomic batches. Refusal and unmodelled edges are distinct; observed-prefix graph gaps and terminal prefixes are not kernel impossibility results.
- Prefix identity includes all prior entries, verdicts, clauses and taint, rather than merging by effect digest alone. PR #132 notes that absolute positions influence candidate end-state/2 digests; the view makes no claim that distinct prefixes with equal business effects are equivalent.
- The 96-input phase behavioural pseudodistance depends only on M and D and yields four classes. It does not account for F/S/O/R or full authority/effect semantics. Character-name similarity is an independent string measure. No universal semantic-distance stability or usefulness conclusion is established.
- Findings FND-152 and FND-153 record the bounded observations; registration is not adoption. Driver routes.
