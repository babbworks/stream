# Stream app depth decisions

This is the app's implementation decision ledger, alongside the existing
frozen variant index. It does not make or change a Stream specification
decision. Owner questions remain open until the owner decides them.

## APP-001 — Private reads without an authenticated viewer

- Date: 2026-12-19.
- Context: the existing reveal rule checked whether the recorded author was a
  verified owner; it did not authenticate the person viewing the material.
- Options: treat the act author's identity as the viewer; build a viewer
  authentication boundary; or withhold private read results until one exists.
- Chosen: withhold in `gate_read` and act detail until viewer authentication
  exists. Missing or unrecognized sensitivity is private.
- Why: the author of an act and the person viewing it are different identities.
- Interpretive code: the existing sensitivity fold and read gate remain; the
  author-as-viewer inference is removed. No authority is stored in this view.
- Cost: private reads cannot be revealed, including to a legitimate owner.
- Revisit: a verified owner session and a complete route-level privacy boundary.
- Limit: this is not yet a complete privacy boundary: raw Writer rows, CAS,
  receipts, and export routes must also be audited and gated. Do not describe
  the app as providing private-data isolation until that work is complete.

## Open owner decisions

- Directory scope and cross-provider directory bridge.
- Saved Views storage and portability.
- Tracking represented as acts or as a derived view.
- People directory scope and identity authority.
- Search index home and lifetime.

## APP-002 — Local board discovery snapshot (provisional)

- Date: 2026-12-19.
- Context: board discovery needs a rebuildable view without implying a global directory or exposing private acts. Existing Writer logs are local JSONL; the owner has not chosen directory scope.
- Options: a cross-provider directory; a persistent index; or read each existing local Writer log on demand.
- Chosen: a local Writer-only snapshot, rebuilt on request; no database or stored authority. This is a provisional seam, not the owner decision on cross-provider directory scope.
- Why: it makes the existing demo inspectable without inventing a provider bridge or persisting an authoritative summary.
- Interpretive code: `board_index.py` verifies the canonical chain and envelope-act match, replays through the existing adapter, applies the sensitivity fold, and emits positions for drill-down. It replaces manual directory-name entry for discovery; the log remains authority.
- Cost: each refresh rereads and replays every local board. A board with a private or unknown act withholds replay-derived state and membership until field-level provenance is available; a private or damaged genesis is omitted and the response is partial. An elapsed snapshot can be outdated: the UI calls it a snapshot and offers refresh. No persisted cache is used.
- Revisit: owner directory/bridge decision, authenticated viewer access, field-level sensitivity provenance, or measured scale requiring a disposable SQLite index.
- Measured: 135 demo acts across three boards took approximately 2.1 seconds on thinkpad1 in one cold Python process (2026-12-19); this is not a 10k or 100k benchmark.
- Remaining: sensitivity/facet counts, parent/child and orphan mapping, duplicate-name warnings, sets/pins/recent/awaiting-me, precise stale detection and cache policy, plus the rest of the brief. Existing raw Writer/CAS/export routes still need their separate privacy audit (APP-001).

## APP-003 — Viewer boundary and field provenance (provisional)

- Date: 2026-12-19. Context: main b364e2e landed route-bound signed viewer claims after APP-001 and the board draft.
- Options: author-as-viewer; suppress every private-dependent board fold; use the landed viewer boundary with field-level replay provenance.
- Chosen: viewer_auth verifies board-read claims on each reveal; the index never stores or exposes private facet values even to an authenticated owner. State, membership, grants and parent track visible contributing acts during replay; fields affected by hidden acts are withheld. This supersedes APP-001's lack of viewer authentication and APP-002's blanket withholding of all folds.
- Why: viewing identity and act authorship differ, while publicly evidenced effects can be shown without exposing unrelated private acts.
- Interpretive code: board_index's replay-and-delta adapter, facet fold and visibility restriction replace blanket omission; act detail and nature routes use the signed viewer seam. No authoritative state is persisted.
- Cost: full replay and sensitivity evaluation on refresh, with private-dependent fields partial; viewer claim must currently be supplied as signed JSON. Revisit when viewer session UX, provenance verification or performance requirements change.

## APP-004 — Browser-local discovery preferences (owner storage decision open)

- Date: 2026-12-19. Context: pins, recent and named board sets are requested before the owner has chosen portable Views storage.
- Options: Stream acts; server-side SQLite; ephemeral browser memory; browser-local preferences.
- Chosen: browser-local preferences keyed by genesis digest, explicitly labelled local and non-authoritative; names and selected digest lists only. This is a provisional UI convenience, not a decision on Views storage.
- Why: it enables local demo review without inventing an act or cross-provider store. Interpretive code: local selection controls replace repeated manual board selection; they never alter replay or grant authority.
- Cost: browser-bound, clearable and not portable; named sets do not yet persist filter definitions. Revisit on the owner's Views-storage and portability decision.

## APP-005 — Awaiting-me, snapshot freshness and fact drill-through (provisional)

- Date: 2026-12-19. Context: D1 finish; viewer boundary from APP-003; dispatch/return/review/join kinds are declared at provisioning (`service/dispatch`, `service/returns`, `service/review`).
- Options for awaiting-me: show assignee-side work too; treat an unverified viewer as an empty list; evaluate only what a verified viewer can be.
- Chosen: `board_index.awaiting` folds the declared seam over a board's log: a return no review/join cites is owed a review; the latest return per dispatch predominates (`service/returns`). Only a verified board-read owner claim evaluates a board, because the Writer verifies owners only. Unverified, refused and error boards are reported as not evaluated (unknown), never as an empty list. Slug and assignee appear only when both acts are visible without reveal; a private return shows its position only. Assignee-side "work owed to me" is not evaluated and the UI says so.
- Freshness: `board_index.freshness` re-verifies each log's chain and compares the head digest with the one the snapshot displayed: current, stale (shows the new head), missing, or unknown (log changed while reading, chain failed). It checks head digest only: it does not detect new or newly visible boards, and it does not replay. Checked on load, on tab focus, and on request. Names are matched against listed directories, so no path traversal.
- Drill-through: every derived fact in the board summary (owner, purpose, horizon, pace, suspension mode, state, parent, members, live grants, head, act count) carries buttons that open the visible acts it was derived from; a derived fact with none says "no visible source act". Facts that are not derived (label, chain status, replay status, children) carry none.
- Review authority: a review/join decides a return only when the folded board owner made it and the return's author did not; kind and principal are folded before comparing. Identity verification of the review act is not required, because demo logs are label-only; a label-only owner review therefore still decides.
- Return authority: a return supersedes an earlier return for the same dispatch only when its author is the declared assignee (or, if none is declared, the earlier return's author); a non-assignee return is never bound to the dispatch; otherwise it is listed separately. A return citing several dispatches is ambiguous and keyed by its own digest.
- Interpretive code: the review-owed rule and latest-return-wins rule, isolated in `awaiting_review`. Nothing is stored; the log stays authority.
- Cost: each awaiting request lists boards (a full discover) and re-reads the evaluated logs; freshness re-hashes each chain. Not measured beyond the demo (3 boards, 139 acts).
- Revisit: owner decision on identity beyond owners (assignee viewers), directory/bridge scope, and measured scale.
