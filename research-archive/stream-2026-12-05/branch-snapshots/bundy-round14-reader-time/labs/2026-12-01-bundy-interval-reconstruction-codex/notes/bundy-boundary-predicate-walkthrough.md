# Boundary predicate walkthrough: hand answer-key fixture (BQ-54)

This is a hand-ledger of the existing 15-position synthetic answer-key case
through `bundy-boundary-predicate-sketch.md`. It is not a new replay, test, or
general conformance vector. Fixture authoring and its answer key report that
the reference Reader accepted the records and resolved the three cited
activity closes. The workload's cross-domain “assignment” and “parent” prose
is scenario annotation, not validated delegation.

## Declared query basis in the existing answer key

- Log: `log:answer-key`; full input digest
  `bd3418f9d492a9d39ff84ba303a05f36d2c8745f65cd2c75510a23878c96b46a`.
- Full prefix through position 15; stated cutoff offset 116 seconds.
- Window `[0,120)` relative to 2026-01-01T00:00:00Z; evaluation at 120.
- Candidate selector: `is/activity` begin records; actor filter unset.
- Four closed-only outputs: run time 130 s, actor time 130 s, wall coverage
  90 s, peak concurrency 3. Machine begin position 12 is open, age 40 s.
- All four actors are declared roots in the fixture. Reported/source (`F=1`)
  boundaries, refusal positions, retirement and inaccessible evidence do not
  occur in this example.

The saved-view descriptor names position 15 but leaves `prefix_sha256` as
“see project() basis.” The log digest pins these exact full-file bytes, but
the saved descriptor does not itself carry the replay-prefix digest that the
projection result claims to include. This is a provenance completeness gap
in the example descriptor, not a claim that the digest cannot be computed.

## Position ledger

The fixture has 15 entry positions including GENESIS. “Outside selector”
below means accepted source evidence that the current `is/activity` method
does not treat as a work boundary; it is not a Reader refusal.

| Position | Source event | Reader/source state in fixture | Bundy stage under current candidate | Result consequence |
| ---: | --- | --- | --- | --- |
| 1 | GENESIS | Accepted initialization | Not an ordinary candidate boundary | Supplies log identity, roots, clock/tz and policy context |
| 2 | Queue/membership begin (`in`) | Accepted | Outside `is/activity` selector | Not included as a work interval; no Bundy disposition row today |
| 3 | Queue/membership end (`in`), cites 2 | Accepted close | Target is not an eligible Bundy begin | Queue interval is not counted; no Bundy disposition row today |
| 4 | Human activity begin, actor human, subject human-case | Accepted, eligible | Pairs to end 11; actor and subject match | Closed `[10,70)`, 60 s |
| 5 | Human assignment property (`is`, `o=assignment`) | Accepted | Outside selected property/phase | No Bundy output or ineligibility reason today |
| 6 | Agent activity begin, actor agent, subject agent-case | Accepted, eligible | Pairs to end 15; actor and subject match | Closed `[40,100)`, 60 s |
| 7 | Agent parent property (`is`, `o=parent`) | Accepted | Outside selected property/phase | No Bundy output or ineligibility reason today |
| 8 | Tool activity begin, actor tool, subject tool-case | Accepted, eligible | Pairs to end 12; actor and subject match | Closed `[50,60)`, 10 s |
| 9 | Tool parent property (`is`, `o=parent`) | Accepted | Outside selected property/phase | No Bundy output or ineligibility reason today |
| 10 | Tool activity end, cites 8 | Accepted close | Found by exact target; actor/subject match | Closes position 8 |
| 11 | Human activity end, cites 4 | Accepted close | Found by exact target; actor/subject match | Closes position 4 |
| 12 | Machine activity begin, no end by P=15 | Accepted, eligible and live at P | No matching accepted end; window/evaluation rule includes it | Open span, age 40 s; separate from completed totals |
| 13 | Agent activity end, cites 6 | Accepted close | Found by exact target; actor/subject match | Closes position 6 |
| 14 | Credit intake (`to`) | Accepted resource transfer | Outside `is/activity` selector | Resource analysis belongs to another method; not a refusal |
| 15 | Credit transfer (`to`) | Accepted resource transfer | Outside `is/activity` selector | Not counted by Bundy |

The three eligible closes are the result rows `4→11`, `6→13`, and `8→10`.
The order of ends in the log is not pairing order; citation targets are.
The machine at position 12 remains open at this prefix even though it has
later unrelated events in the log only if the prefix advances; in this
15-position case there are no later events at all. Its age is query-time
evaluation minus begin occurrence time, not evidence of liveness.

## Hand recomputation from the selected rows

Closed spans are human `[10,70)`, agent `[40,100)`, and tool `[50,60)`.

- **Run time:** `60 + 60 + 10 = 130 s`.
- **Actor time:** each actor has one selected interval here, so the per-actor
  unions sum to `60 + 60 + 10 = 130 s`.
- **Wall coverage:** tool is inside the human interval; human and agent union
  to `[10,100)`, so `90 s`.
- **Peak interval concurrency:** human, agent and tool overlap on `[50,60)`,
  so peak `3`.
- **Open machine:** begin at 80, evaluation 120, age `40 s`; contributes zero
  to these four completed-only outputs under the current candidate.

The accepted queue span at positions 2–3 lasts 10 seconds but is outside the
Bundy selector. This is a helpful demonstration that an accepted interval in
the substrate need not be an eligible work interval. The credit movements at
14–15 likewise remain valid Reader evidence but belong to another calculation.

## What the walkthrough exposes in current output

The hand arithmetic agrees with the recorded answer key, but current output
does not return a complete boundary ledger:

1. The four eligible begins are reported as three closed rows and one open
   row; their source positions are present. Refusals and retired starts have
   separate handling, but this fixture has neither.
2. Accepted records outside the selector—positions 2, 3, 5, 7, 9, 14 and
   15—are not returned as ineligible. They are indistinguishable from records
   the caller never selected unless the caller also inspects source history.
3. No aggregate count says how many source entries were considered,
   ineligible, hidden, or skipped by a user filter. The `summary` counts
   closed/open/excluded/refused but does not count selector-ineligible source
   records.
4. Output interval rows contain actor, subject, begin/end positions and
   clipped endpoints. They do not include per-boundary recorder, `for`/`rec`
   derivation, source address/digest, property/kind/value, source (`src`) or
   original unclipped times. Those can be recovered from the named log only
   when it remains accessible and the Reader version is known.
5. The result basis names log digest, prefix position/digest, selector,
   window, evaluation, actors, method id, Reader/spec labels and time unit.
   The method remains unversioned, and the answer-key's saved-view example
   omits the actual prefix digest value.
6. The fixture's matching actor, subject, property and values demonstrate
   only this case. No controlled contrast says which of these should be a
   required Bundy equality, and round-14 Reader time compatibility remains
   unresolved.

Therefore the current experiment can calculate this case, but it cannot
explain every nonselected source record within its result or prove that its
boundary predicate generalizes. A durable view may prefer compact summary
output plus a queryable per-position provenance endpoint, rather than
duplicating whole records in every result. That design is still open.

## Questions sharpened by this case

- Should method results account for every visible source position as
  eligible, ineligible, refused, retired, unselected, or irrelevant, or only
  report queried boundary candidates and coverage counts?
- What minimum source reference lets a result be re-opened under the same
  visibility policy without embedding the whole record?
- Does the common result basis include the exact prefix digest inline in every
  saved descriptor/export, even when a full log digest is present?
- Which unsupported time and evidence cases should fail the query versus
  return a partial result with explicit coverage?
- How are unrelated but accepted interval families (queue membership,
  permission, transfer, work activity) discoverable without Bundy claiming
  them as work?

No method, output schema, or Reader change is selected by this walkthrough.
