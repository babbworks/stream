# Service-menu integration, 2026-12-19 (updated same day: main merge + tracking/genero)

Qualification pins: Stream main `1a6c2d1`+ (merged into this branch as
`b235893`), Assemble main `18293f0`+ (fast-forwarded locally; includes
tracking, genero, publishing/filing, and the compatibility-fixes commit
`07afa03`), Bonjour `0d63fa7`. This branch now carries Stream main
(gen-spec-2 reference pack, case-folding D-131, viewer authorization) merged
in, plus this branch's service-menu work. Frozen variants are untouched.
The merge itself fixed one unrelated regression it exposed: `catalog.py`'s
`PK03`/`PK07` comparisons still used upper-case ids after main's case-fold
change lower-cased the catalog keys (caught by
`test_cli.py::test_catalog_in_terminal`).

Start the app with `STREAM_ASSEMBLE_PROVIDER` set to the absolute path of the
trusted Assemble `provider/provider.py`. The app passes its own local Writer
URL, token and workspace to that one-shot provider. Without configuration the
tabs say unmapped. Calls run outside the app lock, because the provider must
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
plan/sign flow; **the current provider still does not expose one for these
operations** (checked against Assemble `18293f0`+: no `plan` handling
anywhere in `provider/publishing.py`). This is the exact, confirmed blocker
for item 2 of today's scope: there is no seam to replace the review-submit
workaround with; it stays until Assemble adds a plan/sign contract for
publish/file/retract/move. Publishing is limited by the configured
destination adapter; set `ASSEMBLE_PUBLISHING_DIR` only to a destination the
owner has approved. The local-folder adapter can write before the Writer
append, so a later failure needs reconciliation. No destination or real data
was used in this work. Publishing and Filing are still not declared in the
Stream registry (unlike Tracking, added today); their tab standing is forced
into the menu rather than registry-driven (`loadServiceMenu`'s
`id==='publishing'||id==='filing'` fallback), a pre-existing hack this work
did not change.

**Filing has its own, separately discovered blocker**, found while writing
today's end-to-end test: a freshly provisioned board has no `filing` (or
`publication`) kind declared, and nothing reachable through the app seam
declares one. `/api/writer/provision` takes no kinds/template override, and
`provider/provider.py`'s publishing-route handling never calls
`WriterLog.ensure_kinds` the way its tracking-route handling does. Assemble's
own `test_publishing_filing_real.py` only passes because it calls
`ensure_kinds` directly on a Python `WriterLog`, a path this app's HTTP seam
does not expose. `filing.file` therefore refuses with writer code 712
("undeclared kind 'filing'") for every caller going through this seam today.

## Tracking (new)

`service/tracking` is now declared in `registry/declarations.json`
(status partial), driving its own tab honestly from the registry — unlike
Publishing/Filing's hack above. Scope is decision-act only, per today's
instruction: `tracking.decide` is wired (`PROVIDER_OPS.tracking=['decide']`),
`list`/`item`/`awaiting`/`export` are declared `unmapped` and never called by
the app, because they trust a caller-asserted `viewer_is_owner` body flag
with no signed owner viewer session to verify it (see
`tracking.py`'s `list_items`/`item`/`awaiting`). `tracking.decide` has no
plan/sign contract either, so it reuses the same review-submit shape as
Publishing/Filing (`staged` set in `renderProvider`) rather than the
plan-then-sign pattern used for Dispatch/Returns/Review. It needs no Bonjour
claim: `ATTEST c10` is written directly from `principal`/`request_key`.

## Genero (seam-verified, no tab — per instruction, do not unpause)

`service/genero` is also now declared in the registry (status partial,
honest about being seam-only). `ASSEMBLE_ROUTES` in `server.py` now forwards
all eight `/api/genero/*` paths, so a direct `/api/assemble/call` reaches the
provider instead of being refused at the app layer as unmapped — verified by
`test_genero_seam_reachable_without_tab`. `loadServiceMenu` explicitly
filters `genero` out of the tab list even though it is declared
(`ids=ids.filter(id=>id!=='genero')`), so there is still no Genero tab and no
Bonjour command surface. This matches the instruction precisely: the Genero
app tab and Bonjour commands remain paused under Assemble issue #5; this
work only proves the seam, never unpauses the tab.

## Verification

- Assemble `provider/tests`+`tests` at `18293f0`: 126 passed with
  `STREAM_REPO` pointed at this (merged) branch — includes the new
  `test_genero_real.py`, `test_publishing_filing_real.py`,
  `test_tracking_real.py` real-Writer proofs.
- Stream `kernel/v0.1c/tests`: 129 passed, 4 skipped (the 4 are
  `test_assemble_app.py`'s `ASSEMBLE_PROVIDER_DIR`-gated tests, run
  separately below), `test_canvas.js` passed.
- App seam, `test_assemble_app.py` (real subprocess provider, real Writer,
  disposable workspace), 4/4 passed, one test per item in scope:
  - `test_private_board_plan_sign_assign_and_list` — dispatch (pre-existing).
  - `test_dispatch_return_review_publish_file_track_lifecycle` — one pass
    through dispatch, return, review, publish, file, tracking decide.
    Dispatch/Returns/Review succeed via plan-sign-call. Publishing honestly
    refuses (`rule: sensitivity`) because the review act was never asserted
    public — proving the fail-closed safety behaviour end to end, not a
    workaround. Filing honestly refuses with the undeclared-kind blocker
    above. Tracking decides on the review act and succeeds.
  - `test_genero_seam_reachable_without_tab` — genero reaches the provider
    (service/writer-layer refusal, not app-layer unmapped) and there is no
    tab in `index.html`.
  - `test_unmapped_path_refuses_at_app` — `/api/writer/submit` (never in
    `ASSEMBLE_ROUTES`) still refuses at the app layer.
- Screenshots: only the tab that changed this session (Tracking, new) was
  captured, per today's quota instruction, via `tests/variant_shots.py`'s
  existing harness (given a new `--only` filter today so a single tab can be
  shot without retaking the rest): once unconfigured (honest unmapped state)
  and once with `STREAM_ASSEMBLE_PROVIDER` set (decide-only form, operation
  locked to `decide`, list hidden, status line showing `decide: partial` and
  `list/item/awaiting/export: unmapped`). Dispatch/Returns/Review/Publishing/
  Filing/Registry are unchanged from the prior session's screenshots and were
  not retaken.

Remaining, honestly unchanged from before: richer form controls and
data-driven per-operation fields, automated Bonjour signing/viewer-claim
creation, a plan/sign contract for Publishing/Filing/Tracking from Assemble,
a verified owner-viewer session for Tracking's read operations, a way to
declare Publishing/Filing's kinds through the app seam, and coordination with
the separate app-depth branch. The UI uses JSON inputs rather than claiming
those pieces are finished.
