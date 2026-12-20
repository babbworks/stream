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

## Security fixes, 2026-12-20

Two automated background security reviews on `6e4d4d4` found 4 issues.
Fixed four, found and fixed one more in the course of fixing the first;
no new features, pushed to both repos, no merge.

1. **Facet-assertion sensitivity fold (fixed).** `questions_service.py`/
   `logger_service.py`'s own `_fold()` set `q[facet] = value` on the
   latest `sensitivity` facet-assertion with no authority check at all —
   any admitted board member could silently overwrite a capture's
   sensitivity from private to public. Fixed by having both services'
   `_fold()` compute `captured_sensitivity`/`facet_history` and call
   `viewer_auth.record_sensitivity(records, rec, owner)` directly —
   the already-correct, already-tested algorithm `act_views.
   effective_sensitivity` also uses (raise from anyone; lower only
   from a verified board-owner or capturing-principal assertion) —
   rather than reimplementing it. Tests: `test_questions_service.py`/
   `test_logger_service.py::test_stranger_facet_assert_cannot_lower_
   private_to_public`.

2. **Operator/principal mismatch in the reused fold (found and fixed,
   not one of the original 4).** A background security review of this
   branch's own commit flagged that `viewer_auth.record_sensitivity`
   (and, on inspection, `act_views.effective_sensitivity`, same bug)
   trusted a facet-assertion's *claimed* envelope principal as the
   assertor without checking it against the Bonjour claim's *verified
   operator*. Since a verified claim only requires the claim's own
   named operator to match the signing key — not the envelope's
   principal — any trusted operator could sign a claim naming the
   envelope principal as the board owner and declassify private
   material under someone else's name. Fixed by requiring
   `authentication.operator == assertor` in both functions, and by
   carrying `operator` into `_facet_history` entries for transparency.
   Tests: `test_viewer_auth.py::test_verified_claim_with_mismatched_
   operator_cannot_declassify` (both `SensitivityRules` and the new
   `EffectiveSensitivity` class).

3. **Tracking's `viewer_is_owner` (fixed, in Assemble).** `tracking.py`'s
   `list_items`/`item`/`awaiting` read `viewer_is_owner` as a raw,
   caller-supplied body flag with nothing behind it. Assemble's
   provider is a one-shot subprocess with no local key material — it
   cannot verify a Bonjour claim itself, and the one backend gate that
   can (`service.load_board`'s private-board export check) only
   engages when Stream's own board-level sensitivity is already
   private, which doesn't cover tracking's independently-tracked
   per-item sensitivity. Building real per-item owner verification
   would mean a new Stream backend route — out of this fix's scope.
   Fixed it the same way `act_views.reveal_decision` already handles
   an unimplemented viewer-authentication path on the Stream side:
   fail closed. `viewer_is_owner` no longer reads the body at all;
   it is always `False` until real verification exists, documented
   in code. Test: `assemble/provider/tests/test_tracking.py::
   test_forged_viewer_is_owner_flag_cannot_reveal_private_title`.

4. **Unsigned Genero writes (tested, not privileged — no fix needed).**
   Checked whether an unsigned `genero.accept`/`submit_return`/
   `review`/`join` could be treated as an authorized sensitivity-
   lowering assertor. Reading the code: none of those four fold or
   check sensitivity at all; only `route()` does, via `self.log.
   sensitivity_of(...)`, which already requires `verified=True` and
   an authorized assertor to lower — exactly the same rule as
   `WriterLog`. Every Genero write through this app seam is unsigned
   today regardless (the Genero tab's Bonjour/plan-sign path is
   paused), so this was already safe. Added the proof as a unit test
   against the real `Genero`/`MemoryLog` fold (not a mock) rather
   than round-tripping the real subprocess: Genero's own receipts
   never surface `authentication` status, so an end-to-end version
   would only re-prove that Stream's Writer marks a claimless
   envelope label-only, which `test_viewer_auth.py` already covers.
   Test: `assemble/provider/tests/test_genero.py::
   test_unverified_declassification_claim_is_ignored_at_route`.

5. **Transport fields reaching the permanent log (fixed, in Assemble).**
   `tracking.py`'s `decide()` built the stored act as `{**body,
   "sensitivity": sens}`, spreading the whole request body —
   `viewer_envelope`, `identity`, `plan` included — into the
   permanent log. Auditing the sibling services found the same
   pattern in `genero.py`'s `route()`, `_cite()` (used by
   `github_event`/`submit_return`/`review`), and `join()`; `publishing.
   py` already builds explicit enumerated act dicts and was already
   clean. Fixed by stripping `viewer_envelope`/`identity`/`plan`
   before any `log.append`/`self._append` call, in both files (a
   small `_TRANSPORT_ONLY`/`_strip_transport` helper, not shared
   across files — each is already self-contained). Tests:
   `test_tracking.py::test_decide_never_stores_transport_only_fields`,
   `test_genero.py::test_route_and_accept_never_store_transport_only_
   fields`.

Verification: every test above plus the full existing suite re-run
green in both repos (Stream `kernel/v0.1c/tests`, one subprocess per
file per `AGENTS.md`'s testing-rules section; Assemble `provider/
tests`), including `test_assemble_app.py`'s real-subprocess,
real-Writer lifecycle test against the now-fixed Assemble provider.
