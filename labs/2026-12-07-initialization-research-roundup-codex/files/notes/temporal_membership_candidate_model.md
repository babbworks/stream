# A-098 — Execute a bounded BKL-04 membership candidate

## Question and evidence boundary

Can the existing BKL-04 review scaffolds be exercised in a small candidate model that preserves structural edge identity when temporal membership closes, without treating the Note 16 parent forest as the general IN contract?

Plan 12 §4 supplies candidate IN direction (into opens, out closes a matching membership) and requires declared overlap/cycle policies. BKL-04 calls for separate structural edges and temporal intervals [t_open,t_close), with close/reopen history retained and historical queries evaluated at effective time. The existing six TM vectors were review scaffolds, not executed. This experiment implements only IN/into/out/actual/instant under a bounded policy input.

## Candidate model

The model in experiments/context_probe/temporal_membership_model.py stores:

- persistent topology edges with edge identities;
- append-only interval events with separate interval, open/close event, source and recorder fields;
- half-open effective intervals;
- direct membership, immediate-parent-at-time and transitive-within-at-time queries.

Open and close operations require exact occurrence identities. The kind policy takes explicit overlap and structural-acyclicity values; an undeclared policy yields ambiguity only when the operation reaches that policy question. A close appends a close event and never deletes its topology edge. The probe uses integer effective-time ticks, supplied symbolic identities and simple profile guards. It does not authenticate actors, assign canonical addresses, record durable refusals, implement possible/begin/end/sample cells, support concurrent arrivals, or join the model to the candidate entry parser.

## Executed candidate scenarios

The probe generator and seven result rows are experiments/context_probe/temporal_membership_candidate_probe.py and experiments/context_probe/temporal_membership_candidate_results.csv:

- TM-01: opening at 1 and closing at 3 gives membership at 1 and 2 but not at 3; the edge identity remains.
- TM-02: with overlap explicitly allowed, closing one of two concurrent interval occurrences leaves the pair query true through the other occurrence.
- TM-03: reopening the same structural edge after close yields a second interval identity and preserves three append-only events.
- TM-04: time-filtered rollup is true only while both path intervals are active.
- TM-05: moving a parent at time 5 retains both structural edge identities and changes the time-indexed parent query at the half-open boundary.
- TM-06: under the selected candidate profile, acyclicity applies to persistent topology, so a cycle remains refused after one interval closes. This is one policy branch; cycle checking against only active intervals remains an alternative.
- TM-07: a missing or already-closed interval target refuses; first close succeeds and repeated close does not mutate state.

## Decisions and unresolved questions

**Decision:** Keep topology identity separate from temporal membership occurrences. Preserve closed edges in structural history. Keep interval identity explicit so close and reopen can target and distinguish exact occurrences. Implement the half-open boundary only as the Plan 12 BKL-04 candidate.

**Profile assumptions exercised:** integer ticks; exact interval target; explicit overlap policy; explicit structural-acyclicity policy; time-filtered historical rollup. These are probe inputs, not universal owner-selected rules. The model does not impose a blanket self-membership ban: a self-loop is handled by the declared acyclicity policy, consistent with cycle constraints applying only where declared.

**Still open:** How source identities map to edge and interval IDs; whether reopening reuses an edge or creates a new edge occurrence; overlap cardinality and existential pair-query semantics; whether cycle checks use persistent topology or active intervals; relation of Note 16 parent moves to general IN interval updates; time representation, backdated/concurrent close handling, recorder authority, refusal records, and all possible/begin/end/sample behavior.

## Validation and limits

Ran the candidate probe generator to produce seven result rows. Its observed operation outcomes were: TM-01 through TM-05 accepted as modeled; TM-06 base edges accepted and both cycle attempts refused under the declared persistent-topology policy; TM-07 missing/repeated closes refused while the first close was accepted. The rows show the queried historical membership/rollup results and whether topology persisted. No test suite or reader was run.

The first TM-07 draft mistakenly labeled the first close as a repeated close. The output exposed the vector setup error; the scenario now performs a first successful close followed by a retry. No model rule changed. The model is an executable candidate slice, not a conformance claim or full IN implementation. BKL-04 remains partial.
