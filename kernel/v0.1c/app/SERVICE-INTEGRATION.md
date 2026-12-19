# Service-menu integration, 2026-12-19

Qualification pins: Stream `b364e2e`, Assemble `c7ade4c`, Bonjour `0d63fa7`.
This branch carries the Stream main changes and the existing polish files; it
has not been merged. Frozen variants are untouched.

Start the app with `STREAM_ASSEMBLE_PROVIDER` set to the absolute path of the
trusted Assemble `provider/provider.py`. The app passes its own local Writer
URL, token and workspace to that one-shot provider. Without configuration the
tabs say unmapped. Only the explicitly listed Dispatch, Returns, Review,
Publishing and Filing paths are forwarded; Genero remains paused under
Assemble issue #5. Calls run outside the app lock, because the provider must
call back into the Writer. Provider process failure or timeout is `unknown`,
not a refusal; reconcile using the same request key.

Dispatch/Returns/Review support the provider's plan, externally sign, call
contract. The app displays the exact planned envelope; the user must obtain a
Bonjour claim separately and paste it. Facet acts are separate and remain
label-only. Review.list is unmapped. Private-board provider folds need a
signed owner viewer envelope bound to `export-assemble`; the local transport
token is not viewer authentication. The app does not yet produce either
claim or viewer envelope for the user.

Publishing/Filing offer a request review and explicit call, not a provider
plan/sign flow; the current provider does not expose one for these operations.
Publishing is limited by the configured destination adapter; set
`ASSEMBLE_PUBLISHING_DIR` only to a destination the owner has approved. The
local-folder adapter can write before the Writer append, so a later failure
needs reconciliation. No destination or real data was used in this work.
The Stream registry does not yet declare these two services, so their tab
standing remains partial rather than inferred from provider discovery.

## Verification

- Assemble `provider/tests`: 63 passed against the combined real Writer.
- Assemble `test_publishing_filing*.py`: 13 passed against the real Writer.
- App: signed plan/call and private list authorization through the actual
  subprocess provider passed on a disposable board; unknown/paused paths
  refused. Viewer-authorization tests include the added act-detail and refusal
  endpoints. App, case-folding, viewer authorization and canvas tests passed.
- Screenshots were taken for each service tab on a disposable demo workspace.

Remaining: richer form controls and data-driven per-operation fields, automated
Bonjour signing/viewer-claim creation, verified negative coverage and real
end-to-end app tests for every individual operation, publication transaction
reconciliation, and coordination with the separate app-depth branch. The UI
uses JSON inputs rather than claiming those pieces are finished.
