# Lens evidence boundary for service effects and Stream receipts

## Finding

The native promotion recovery probe demonstrates a state that matters to
Genero: the Store has completed a promotion while Stream still has a live c80
and no c64 receipt. But this fact is only knowable because the experiment can
inspect both durable sources. A Lens whose input is only a Stream prefix cannot
infer the Store state from the absence of c64.

The exact table natures stay fixed:

| Record | Candidate role | Full nature |
| --- | --- | --- |
| c80 | possible promotion request | `world/sign/possible/self/in/into` |
| c64 | post-effect observed receipt | `world/sign/fact/self/in/into` |

The c80 → c64 contrast changes only M (XOR 16). Until c64 is in the observed
prefix, the Reader keeps c80 pending. That state means the Stream lifecycle is
unsettled. It does not mean the native effect failed, is absent, or is still
safe to execute.

## Three distinct evidence surfaces

1. **Stream-only Lens:** consumes an identified log prefix and active
   definitions. It can report c80 pending, c64 absent from that prefix, and
   the effect identity/receipt evidence that is actually recorded. It must say
   “unsettled in this prefix,” not “promotion failed” or “promotion completed.”
2. **Live service check in a View:** the View may present a Store query result
   beside Lens output, clearly labeled with service identity, query time,
   coverage, and freshness. That is a live service result, not a Lens result.
3. **Recorded service observation:** an authorized adapter can verify durable
   Store history and append a receipt-bearing Stream fact. After that, a Lens
   can project the recorded join between c80, the receipt identity, and the
   service result. Its exact coordinate and evidence-link form must be earned
   against the 128 table; do not assign c64 to an unavailable/error response or
   treat a live query as an already-recorded fact.

```mermaid
sequenceDiagram
  participant L as Stream log
  participant R as Reader
  participant X as Stream-only Lens
  participant V as View
  participant S as MAKE Store service
  L->>R: c80 possible; no c64 in prefix
  R->>X: pending projection at prefix P
  X->>V: unsettled in P; effect outcome unknown
  V->>S: query exact plan / Join history
  S-->>V: applied row + export commit, or unavailable/conflict
  V->>S: request authorized receipt recovery, if selected
  S-->>L: adapter records verified service observation
  L->>R: append receipt-bearing record
  R->>X: c80 settled; observed receipt in later prefix
```

The Lens does not query Store, invoke recovery, or route commands. The View
does not become the authority for Store state. The service adapter verifies
the exact plan and native promotion row before writing a Stream observation.
If history is unavailable, the View may show that unavailable response;
Stream remains unsettled until better evidence is recorded. If history
conflicts with the plan or receipt, the adapter refuses to manufacture a
success fact.

## Lens input and output contract (candidate)

To make a reconciliation projection reproducible, a future attributed Lens
definition would bind:

- Lens identifier/version and source-backed inventor/engineer attribution;
- Stream log identity, exact prefix or watermark, and active Pack hashes;
- the operation identity fields to join (plan hash, Join ID, Store ID,
  promotion ID, and receipt hash, as available);
- the service-observation record type and its trust/verification contract;
- query coverage/time when rendering a separate live View panel;
- output status and provenance for every compared record or missing link.

Possible outputs are **unsettled in observed prefix**, **service effect
observed and receipt captured**, **service source unavailable**, and **identity
or hash conflict**. These are Lens result labels, not new 128 positions or
Stream lifecycle states. “Effect committed, Stream receipt missing” is valid
only when a verified service observation exists in the Lens input and its
operation identity matches the still-unsettled c80. Absence of a result is
never enough without an explicit coverage claim.

Attribution remains open: this note does not assign the Lens to a historical
inventor or school. The author, engineer, or historical concept must be
researched and cited before Genero names or presents it as an attributed Lens.

## Evidence and limits

- MAKE's native promotion, export recovery, restart reconstruction, replay
  refusal, and c80/c64 record are exercised in
  `notes/store-promotion-stream-contract-001.md` and
  `traces/store-promotion-stream-contract-001.json`; final pass
  `20261204T074026918320Z`.
- The unavailable Store connection is a synthetic fixture. It demonstrates
  the expected unresolved/no-retry result while c80 stays live and c64 absent;
  no deployed Genero adapter or production Lens exists.
- The evidence source itself still needs a bounded, authorized, repeatable
  query contract. This note does not choose a coordinate for service-health or
  reconciliation failures, nor a View design.

## Next work

Specify and test the adapter contract that turns a durable native promotion
row into a receipt-bearing Stream observation, including unavailable history,
changed plan, already-promoted Join, and duplicate-capture refusal. Then
research attribution for the proposed Lens concept. Keep the Reader and View
implementation decisions deferred until operation composition and evidence
contracts are settled.
