# Temporal membership identity and topology audit

## Question and status

Does candidate BKL-04 define a sufficiently precise identity model for temporal membership, structural containment, close/reopen, and historical rollups? This is a requirements audit, not a normative rule or implementation.

## Source evidence

- Plan 12 §4 gives the candidate IN operation an effective interval and provenance, requires a close to match an opening, and conditions cycle/overlap behavior on declared kind policy.
- Plan 12 BKL-04 proposes separate structures for (1) structural containment edges and (2) temporal intervals `[t_open,t_close)`. It says close preserves edge identity/history and calls for point-in-time queries and historical rollups. Its acceptance line names close/reopen, nested membership, cycles, and historical rollups.
- Note 16's structural move retires exact current parent occurrences and emits a new parent occurrence. It preserves old occurrence history. Its computed `in` closure and deltas describe a particular current forest transition; they do not define a general interval or historical-query model.
- Note 18 says its single-parent forest candidate is transcript-specific and leaves multiple-parent membership/arbitrary graph reachability as extension pressure. Note 19 names IN's declared topology, interval rules, scope, and historical membership as distinct obligations.

## Finding: acceptance outcomes lack identity/query oracles

BKL-04 points toward at least three concepts, but does not fully specify their mappings:

1. **Topology identity:** the structural relation between a member and boundary, perhaps with an edge identity.
2. **Membership interval occurrence:** a particular effective-time interval with open/close provenance, perhaps linked to a topology edge.
3. **Membership at time:** the query result derived by applying the kind's topology and interval policy at a requested effective time.

The text does not settle whether reopening creates a fresh interval occurrence under the same persistent edge identity, reactivates the old edge occurrence, or creates a new edge identity. It also does not define how a close names the interval when a member/boundary pair has repeated or overlapping openings; how a structural parent move relates to closing the old membership and opening the new one; or whether cycle detection uses all historical edges, currently effective edges, or a separate structural graph.

The statement that point-in-time queries use intervals while rollups use the declared structural graph plus effective time leaves a consequential query rule implicit: whether the graph traversed for a rollup is filtered by membership effective at that time, and how interval membership composes with transitive containment. Without that rule, the named acceptance condition cannot have unique expected results for all cases.

This is an incompleteness finding, not a contradiction. BKL-04 is explicitly a backlog proposal, while the base IN row is also a candidate default.

## Competing interpretations retained

| Question | Candidate interpretation A | Candidate interpretation B | Evidence needed before selection |
|---|---|---|---|
| Reopen | New interval occurrence, same enduring topology edge | New edge occurrence (old history remains) | Stable identity and query vectors for repeated open/close |
| Close target | Exact interval/open occurrence address | Pair plus policy-selected live interval | Multiple-open and concurrent-close vectors |
| Cycle check | Current effective membership graph | Persistent structural topology regardless of intervals | Kind-specific definition of “cycle” and historical query cases |
| Historical rollup | Traverse edges effective at query time | Traverse persistent graph, qualify contribution by intervals | Expected rollup for closed intermediate and nested edges |
| Parent move | Close old parent membership and open a new one | Retire/replace one structural edge with separate interval record | Crosswalk from note-16 parent rewrite into BKL-04's two structures |

These alternatives are questions, not an endorsed A/B design space; additional models may exist.

## Decision record

- **Decision:** Treat BKL-04's acceptance list as a test-topic checklist, not a complete executable oracle.
- **Why:** It does not define edge/interval identity linkage, reopen identity, close targeting under repeated opens, or historical rollup traversal/filter semantics.
- **Not decided:** Any row in the alternatives table, including whether topology persists through all interval closures.
- **Confidence:** High that the candidate text leaves these rules open; no claim that all underlying source materials lack an intended answer.
- **Next evidence:** Search the source corpus and ledger for explicit identity/query conventions; if none, draft owner-reviewable vectors with explicit assumptions and keep them non-normative until selected.

## Sources

- `docs/creation/review/12-codeable-unfolding-kernel-plan.md` §4 and BKL-04.
- `docs/creation/review/16-seed-dependencies-and-bootstrap-transcript.md` §§6–7.
- `docs/creation/review/18-seed-reduction-against-the-transcript.md` §§6, 8–9.
- `docs/creation/review/19-generative-world-model-and-matrix.md` §§3–4.

## Corpus-search qualification (2026-12-06)

A wider search found relevant prior material that narrows, but does not close, the gap above:

- `docs/creation/analysis/05-lineage-concepts-bundy-to-pacioli.md` states that an interval receives its identity when it begins, specifically so overlapping intervals pair correctly.
- The Bundy interval reconstruction lab's BQ-02/BQ-06 and round-2 notes specify a reader-resolved `cites` target for interval pairing. Two begins on one subject can remain independently open; an end citing one closes that exact begin and leaves the other open. The lab distinguishes this from a separate identity-pairing method and records proposals/questions as unresolved absent owner decision.

This is candidate evidence for an interval-occurrence identity and exact close-target mechanism. It corrects the broad statement above: there is source material for these ideas. Scope remains limited: the Bundy lens pairs begin/end spans for its queries; that does not by itself specify the general IN operation's canonical reference syntax, how an interval occurrence maps to persistent structural-edge identity, how parent moves affect both records, or how effective-time historical rollups traverse a graph. The cited Bundy lab labels its method and proposals as exploratory, not adopted IN semantics.

**Refined status:** interval identity-at-begin and exact cites pairing are plausible, source-backed candidates in a separate lens context. The BKL-04-to-general-IN mapping and historical topology/query rules remain open. No contradiction or general resolution is claimed.
