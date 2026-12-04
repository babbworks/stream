# Genero interim activation boundary

## Recommendation

For an early usable Genero system, use Stream as the append-only coordination
and evidence log, with a trusted Genero writer/service boundary enforcing
Genero's conditional contracts. Do not claim that the current Stream Reader or
Pack BIND alone enforces Genero admission policy. Keep effect-owning services
responsible for their native operations and receipts. Lenses analyze recorded
facts; Views present that analysis and submit commands to the responsible
service; neither a Lens nor a View authenticates a writer or proves an effect.

This is an interim architecture proposal derived from the current source and
lab tests. It keeps Stream as the record-system name and leaves Reader product
architecture deferred.

## Why this boundary is needed now

The v0.1b membership lifecycle test confirms that c24 INVITE followed by a
cited c8 ADMIT settles membership, and that c24 XOR c8 is 16 (M changes only).
It also demonstrates that the generic Reader accepts a direct c8 without c24.
The same test shows that a coarse Stream Pack invalidation of c8 blocks the
record even when the c24 invite is valid. It cannot express “accept c8 only
when it cites this c24 for this exact release.” See
`system-membership-lifecycle-001/results.json` and run
`20261204T084531066984Z`.

The candidate Genero guard supplies the missing operand conditions: release
identity at c2, exact approval at c10, collaboration action grant at c12,
invitation at c24, and admission at c8. It checks the prefix before c8 and
replays the same verdict after reopening. Those are lab guards, not current
Stream runtime rules. Runs `20261204T085119569454Z`,
`20261204T101941650514Z`, and `20261204T102255408012Z` cover the guard cases,
late evidence and replay.

Authority adds another independent boundary. The source-grounded reference
Reader probe requires three c12 grants with different holder/target/action
operands: writer log access (709), record-for permission (706), and the
service's business action. Each is independently required; none substitutes
for another (run `20261204T082338502163Z`). The Stream v0.1b Python contract
and the 24 November Rust v0a path differ, and both trust a supplied principal
string rather than authenticating the live process. See
`log-write-authority-contract-001.md`.

## Minimum boundary before live Genero use

1. Pin the exact Stream Reader/writer implementation and version. Treat 709,
   706, `for`, and `actor` semantics as versioned contract terms.
2. Put a trusted adapter before all log writes. Authenticate the human or
   service process there; derive `rec` internally; validate and derive any
   `for` actor separately; reject caller overrides.
3. Have the adapter resolve the System's exact required Pack closure, verify
   hashes and evaluator versions, and run the Pack-set rules against the
   append prefix before admitting a Genero c8. Missing Packs, stale versions,
   ambiguous authority, or failed predicates must refuse the projection.
4. Make the same deterministic evaluator define the reopened/replayed Genero
   projection. A preflight-only View check is insufficient; every writer and
   every canonical projection path must use the pinned contract.
5. Route external work to its effect-owning service. Record the request and
   later record the source-backed receipt; keep the service's idempotency,
   retry, reconciliation and recovery contract authoritative for the effect.

The adapter may initially be one trusted process for a pilot, but that is a
deployment constraint, not an authority property of Stream's current log
format. If any unguarded writer can append to the same Genero log, the
conditional policy is bypassable. This boundary has now been rehearsed against
the Python v0.1b reference Reader; the rehearsal demonstrates the bypass and
does not claim a production authenticator or deployed service.

## What this enables

This gives Genero a near-term path to operate with current Stream components:
the log provides ordered, replayable collaboration evidence; Packs identify
the versioned rule set; the adapter enforces the conditional admission and
identity policy; native services perform work; receipts return as evidence;
Lenses derive operator understanding; and Views make that understanding and
the service commands usable. It does not pretend that a log append is a Store
promotion, Publish delivery, code installation, or system activation.

The multi-Pack experiment `genero-pack-set-composition-001` provides the
candidate rule-set example: admission authority and release integrity compose
over one c8, explicit Pack upgrades pin exact hashes, and any refusal blocks
membership. It still uses a synthetic unpositioned system profile and does
not authenticate its c12 grant. Its semantics need a runtime implementation
and an end-to-end adapter test before they can be treated as operational
behavior. The new writer-boundary rehearsal adds an adapter-shaped synthetic
path through c2 CREATE → c10 ATTEST → c24 INVITE → c8 ADMIT, with a separate
c12 GRANT. It confirms that Stream's derived six-bit nature places each record
at its table coordinate; the verb labels do not set or alter those bits. It
also shows that the generic Reader accepts direct c8 without c24, while the
candidate adapter refuses that prefix. See
`traces/genero-trusted-writer-rehearsal-001/results.json` and evidence run
`20261204T112049001475Z`.

This rehearsal is not the production gate: `FixtureAuthenticator` uses
synthetic tokens, the Pack profile is trusted adapter configuration rather
than a BIND record, and no service effect or real installation occurs. It
does verify that caller-supplied `rec`/`for` fields are rejected, the adapter
derives those fields from its authenticator, the Reader separately enforces
709 log-write and 706 record-for grants, the business c12 action grant is a
third condition, and the same c24→c8 policy result is reproduced after
reopening the log. A subsequent activation test must replace the fixture with
the actual authenticated identity boundary and bind it to a real service
operation plus its receipt/recovery contract.

## Immediate next study slice

The synthetic writer-boundary rehearsal is complete. The next study slice is
to specify and source-ground one real service-owned operation (Join, Store
promotion, or Publish build) through the same separation of identity,
Stream's 709/706/business authority, Pack prefix predicates, native effect,
and receipt/recovery. Keep every position's six header bits fixed and treat
the 128 names as labels for their bit-defined nature. Revisit Reader product
architecture only after these composed contracts are proven.
