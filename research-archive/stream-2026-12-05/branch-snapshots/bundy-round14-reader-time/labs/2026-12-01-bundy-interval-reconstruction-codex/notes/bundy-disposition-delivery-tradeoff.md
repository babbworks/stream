# Bundy disposition delivery: full ledger or queryable provenance? (BQ-55)

This is a service/result-shape analysis, not a Reader API or implementation
proposal. It compares two ways to make source-level explanation available
without confusing a compact lens result with complete source coverage.

## The choice is not “audit or no audit”

The hand-case walkthrough showed seven accepted records outside Bundy's
current `is/activity` selector. Their absence from the interval result is
expected, but the current output does not explain that absence by itself. A
consumer could inspect the log separately, but must know which exact prefix,
Reader, method, selector, evidence scope and visibility policy to replay.
The actual design question is where per-position explanations live and how
much of them each query returns.

## Delivery options

| Shape | What the caller receives | Cost that grows with | Strength | Main risk |
| --- | --- | --- | --- | --- |
| Full disposition ledger | One row for every position in declared query scope, with Reader and lens state/reason | All scanned positions `N`, plus serialized fields | One response can be audited offline and exported directly | Large response, client memory, network cost and sensitive detail exposure; may duplicate source records |
| Compact result only | Aggregates and selected intervals, with a few source references | Selected output size `K` | Small dashboard response | An omitted row is ambiguous: ineligible, unselected, hidden, unsupported or never scanned |
| Compact result plus queryable provenance | Aggregates, coverage/counts and contributing refs inline; a pinned cursor/query returns detailed rows when requested | Summary `K` plus only requested page `P`; optional scan/index cost | Fast default view with drill-down and paginated export | Requires an exact immutable basis, permission continuity, pagination and service availability; second query may cost CPU/I/O |
| Full ledger streamed by cursor | All dispositions, delivered incrementally in pages | Total transfer `N`; bounded client page `P` | Full audit with bounded client memory | Still spends full response/transfer; cursor must not skip/repeat under append or policy change |

Here `N` is the number of source positions examined, `K` selected interval
rows, and `P` one detail page. A compact result does **not** imply sublinear
computation: computing exact selector and coverage counts may still scan all
`N` positions unless a replay-equivalent shared projection/index exists. The
resource savings are primarily output size and retained per-query detail;
query time and indexes are separate decisions.

## Resource and operational implications

### Full ledger

- Materializing `N` detail rows costs memory proportional to the returned
  metadata and often more if full record bodies are copied.
- Serializing and sending the ledger multiplies work by the number of
  dashboard consumers unless the service shares a response cache.
- If each response retains all source fields, the result can duplicate a log
  already held by the Reader and increase privacy/access-scope pressure.
- Streaming avoids requiring the client to hold all rows, but not total disk
  reads, CPU classification, or network bytes.
- It supports offline audit if every row carries enough interpretation and
  source basis, but a mutable “latest” prefix makes a downloaded ledger hard
  to reproduce unless pinned.

### Compact result with queryable detail

- Keep aggregate values, coverage status/counts and selected begin/end
  addresses in the immediate result. Do not copy complete source bodies when
  stable address + digest + exact basis can resolve the same source later.
- A detail page should bind to the immutable log/prefix vector, Reader/spec
  identity, method/version, selector, evidence scope and visibility policy.
  A moving head creates a new result identity, not a continuation of the old
  query.
- Use a stable cursor over the chosen order. An append after pinned prefix P
  must not move records across an existing page boundary. A visibility/grant
  change must re-check authorization and invalidate or narrow the affected
  detail access.
- The response must distinguish `not in searched scope` from `searched and
  ineligible`; hidden positions cannot be counted as absent. Counts are
  meaningful only with a declared completeness and source-coverage basis.
- A full export remains possible as a streamed/page sequence over the same
  pinned basis. Compact default output is not an audit restriction.

This shape needs a way to revisit provenance after the first query, but not
necessarily a durable per-position cache. The service could replay the pinned
prefix, use an optional disposable index, or retain a bounded detail page
cache. Those paths should be equivalent under the same semantic basis; cache
retention and query service are separate from the lens result contract.

## Visibility and information leakage

Reader access policy is not a Bundy user filter. If a caller can see only
some records:

- report visibility scope and coverage as visible-to-this-query, not as a
  claim that hidden positions do not exist;
- do not return a global disposition count or aggregate that reveals hidden
  rows unless the authorization policy permits that inference;
- include the effective scope or a privacy-safe stable scope identity in the
  cache/result basis;
- re-evaluate permissions when a later provenance page is requested; a
  cursor must not act as a permanent access grant;
- separate “not returned due to selection” from “not visible to caller.”

The exact privacy-safe scope identity is unresolved (BQ-45). Merely hashing a
policy may still reveal equivalence or encode sensitive structure; avoid
assuming the result needs to expose raw grant details.

## Fit across consumers and lens families

- **Bundy dashboard:** likely needs four measure values, selected interval
  rows and open-span summary immediately; an operator can request detail for
  one actor, subject or source range. Whether the dashboard also needs counts
  of all accepted-but-ineligible records is a method/product question.
- **Bundy offline audit/headless use:** can request a full paginated or
  streamed disposition export pinned to the same result basis. This avoids
  making every interactive refresh pay the transfer and memory cost.
- **Burroughs:** the lens itself is a source listing, so selected records and
  their source references are the main result; pagination/streaming is a
  natural normal mode rather than optional drill-down.
- **Hollerith:** aggregate cells are compact; cells containing event IDs have
  higher provenance cost. A detail query on the exact source cut can support
  drill-down, while empty cells need declared coverage before “zero” is
  meaningful.
- **Pacioli / time-series / process lenses:** compact balances or statistics
  still need contribution provenance and coverage. Per-contribution history
  can be fetched when explaining a point or change, subject to exact prefix,
  unit, baseline and visibility basis.
- **Board / Sessions:** current open items or inferred groups may be a modest
  result in a small installation but can grow with actors, keys and retained
  history. The same cursor and coverage distinctions apply.

This supports a common delivery capability—bounded query and stable source
provenance—without forcing every lens to materialize a universal per-position
ledger. The lens declares whether its primary output is itself a listing,
summary or group; the Reader can serve source detail under the requested
basis.

## Candidate compromise to test, not select

For a future exact result, consider returning:

1. the measure/summary payload and explicit exact/partial/unsupported status;
2. the immutable input cut and method/Reader/spec/control identity;
3. coverage counts by distinct Reader and lens disposition for the declared
   visible query scope, where policy permits those counts;
4. source addresses/digests for contributing pairs and any exceptions that
   changed the result;
5. a stable, permission-checked cursor for optional disposition detail or
   full export.

Do not claim a count over all positions if the reader path considered only
selected starts. Report the denominator actually scanned and whether refused
and inaccessible positions were in scope. If the cost or permissions prevent
complete accounting, expose partial coverage instead of inventing a zero.

## Distinguishing experiments and questions

1. At the same immutable prefix and visibility scope, compare full replay,
   compact summary and paged detail for identical disposition counts and
   selected intervals.
2. Append after the pinned prefix between page requests; verify the old
   cursor stays stable and a new-prefix query gets a new basis.
3. Change actor selection, evidence scope and window; confirm the counts say
   which stage was scanned and which stage filtered each candidate.
4. Revoke access between summary and detail request; verify no stale page
   leaks source fields and coverage changes are visible.
5. Measure scan/replay cost separately from result serialization, network
   bytes, per-client retained memory, shared cache memory and paged detail
   lookup.
6. Compare a dashboard request with a headless full export; both should refer
   to the same method and source cut even though their returned detail differs.

No endpoint, schema, cache policy, or Bundy output rule is chosen here.
