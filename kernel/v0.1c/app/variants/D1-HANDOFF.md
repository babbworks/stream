# D1 board discovery — checkpoint and remaining work

Status: **D1 index/discovery scope finished except the items listed below; not merged**. Baseline `1a6c2d1` (origin/main, merged in); variant 006 holds the finish (APP-005). Original baseline was `b364e2e`; current worktree branch `codex/stream-d1-board-index`. Earlier preserved work remains on `codex/stream-board-discovery` at `f0a737c`; original requested feature branch `claude/stream-app-depth` remains at `2231bab`. Owner tap required before any merge. Frozen variants 000–005 must not be overwritten.

Completed for review: local Writer-only board snapshot index; canonical chain and envelope-act matching; replay-derived state, members and unexpired live-grant counts with visible evidence positions; public/internal capture facet filters and evidence; fail-closed hidden facet values; signed board-read viewer claim entry; owner-gated act, board-nature and refusal routes; name/purpose filter, include/exclude chips, hash state; local sets, pins and recent using genesis digest; duplicate case-folded directory-label warning, local parent/orphan mapping and suspended group. The prior index draft and screenshot remain preserved as 004. No cross-provider directory bridge is claimed.

Done in the finish (APP-005): owner-verified awaiting-me, head-digest stale detection and labels, summary fact drill-through, self-contained browser test (own server and ports, scratch dataset copy).

Still required before D1 completion (items above marked done are removed or reduced here):
- Awaiting-me for non-owner viewers (assignee side) needs an identity boundary beyond owners; not built.
- Complete board summary: centre, nature, activity and sensitivity counts with source-act drill-down; new or newly visible board detection and a cache policy; stale detection covers head digest of listed boards only. Investigate races while replay runs.
- Validate duplicate labels and parent/child/orphan semantics against real Stream declarations, including private/missing parents and cross-provider scope; current rule uses local directory labels only.
- Finish saved sets semantics: persist structured filters and board set together, decide portability/storage with owner; local browser preferences are provisional. Test pins, recent and sets across reload, unavailability and private-board changes.
- Verify derived field provenance for private effects and replay refusals/no-ops; expand route tests for private facet histories, viewer expiry, claim mismatch and browser interaction. Verify keyboard focus order of the new drill buttons by hand (buttons are native, not yet keyboard-tested); hash restore is browser-tested for the awaiting set.
- Address owner-only refusal journal UX and authenticated private-row reveal end to end; the UI currently accepts a pre-signed board-read envelope but does not provide a signing client.
- Run meaningful 10k timing/rebuild measurements and document 100k/1M limits if required for this batch; current one-shot demo measurement is around 2.1 s for 135 acts on thinkpad1, not a scale claim. No SQLite cache exists yet.
- Verify service declaration/bridge-driven discovery and unknown/error/stale/refused/partial states. Viewer auth from b364e2e has focused regression tests but no claim of complete route-wide review after integration.
- Final owner review, updated frozen variant, screenshots, full D1 tests, decision ledger and report. No merge without owner tap.

Checkpoint commands (from repo root): `python3 -m unittest discover -s kernel/v0.1c/tests -p 'test_board_index.py' -v`, similarly `test_viewer_auth.py` and `test_app.py`; `node kernel/v0.1c/tests/test_canvas.js`. Optional `python3 kernel/v0.1c/tests/browser_board_index.py` requires Chromium and websocket-client and a demo server on port 8766. The screenshot uses the existing `~/work/stream-shots/muse-demo` dataset. Counts and preferences are derived or local UI state, not authority.
