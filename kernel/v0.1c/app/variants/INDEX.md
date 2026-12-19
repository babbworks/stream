# App design variants

Each variant is a frozen copy of `kernel/v0.1c/app/index.html`. A frozen
variant is never edited; changes become a new variant. Hybrids are new variants
listing two parents. Serve any variant with `server.py --app <variant-dir>`.
Screenshots are kept outside the repository.

Spec SHA is the last commit touching `design/gen-spec-2-reference-pack`.

| number | slug | date | parents | what changed | base commit | spec SHA |
|---|---|---|---|---|---|---|
| 000 | baseline | 2026-12-19 | none | App as on origin/main before polish: blue/red accents, side panel with shadow, bordered composer inputs. Known issue, left unedited because variants are frozen: the board-nature card builds `innerHTML` from replay-derived values (XSS); fixed in the working file and every later variant | 50b9bec | 3bbd934 |
| 001 | mono-base | 2026-12-19 | 000 | Two-colour tokens (ink, paper) with greys by color-mix; black-on-white default, black-on-green and green-on-black swaps in the nucleus menu; refusal and errors carry meaning by weight and glyph; shadows replaced by 1px rules; one plain input style; side panel with sticky header, ruled sections and mono headings (no serif); focus ring in ink; reduced-motion respected; board-nature XSS fixed | 45545bd | 3bbd934 |
| 002 | board-header | 2026-12-19 | 001 | Item 1: one quiet board line (name, chain head and verify state, act/refusal/question/note counts, owner, members, purpose, horizon, pace, kinds) on Free Form, Questions and Logger; labelled derived; select it for every field in the side panel; board nature card unchanged | 72d1145 | 3bbd934 |
| 003 | facets-acts-refusals | 2026-12-19 | 002 | Items 2-4: facet values inline (hidden when private), rival assertions in the panel, facet filters; act detail panel (digest, prev, canonical bytes, envelope, identity, grant, citations, citing facet acts, books effect, copy digest); refusal journal rows, unknown distinct from refused, labelled operator-only; private text reveal toggle for verified board owner only | 27e8857 | 3bbd934 |
| 004 | board-discovery-draft | 2026-12-19 | 003 | Partial first depth checkpoint: local Writer board snapshots, replay/chain checks, fail-closed private rows, include/exclude filters, board/genesis/visible-act drill-down. Directory scope, richer facets, sets, relationships and later batches remain open. Screenshot: `~/work/stream-shots/004-board-discovery/boards.png` | 2231bab | ef4ed17 |
| 005 | d1-board-checkpoint | 2026-12-19 | 004 | Partial D1: rebased baseline b364e2e viewer authorization, local replay summaries with visible-act provenance, facet filters, browser-local sets/pins/recent, authenticated owner claim entry. Awaiting-me and other D1 items remain incomplete; see D1-HANDOFF.md. Screenshot: `~/work/stream-shots/005-d1-board-checkpoint/boards.png` | b364e2e | ef4ed17 |
| 006 | d1-awaiting-freshness | 2026-12-19 | 005 | D1 finish: awaiting-me (owner-verified returns awaiting review; unverified is unknown, not empty), head-digest stale/missing/unknown labels with Check freshness, board-summary facts that open their source acts. Screenshots: `~/work/stream-shots/006-d1-awaiting-freshness/boards.png`, `awaiting.png` | 1a6c2d1 | ef4ed17 |
