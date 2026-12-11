# Focus composer update from relation probes

**Date:** 2026-12-11 · **Standing:** Reader prototype implementation; not a spec change.

The focus-first composer now distinguishes a descriptive note from a reported observation. The reported path is enabled for machine/system and thing/resource focus families. It creates a resource-class `is` fact at cell 98 (`F=1,S=1,R=is,D=0`), requires a source principal chosen from the log's GENESIS roots, and keeps that `src` separate from the recorder. The exact proposal is replayed by the native kernel before the user can commit it.

The focus row uses nine borderless icon buttons in one row, with a single live caption below. Hover and keyboard focus temporarily show the family name; selection keeps the name blue and gives the icon a faint blue glow. The visual interaction borrows the Babb Home Explore control's lightweight event-driven approach without copying its search menu.

The composer now includes an actionable membership (`in`) path. It loads live identities from the open log, offers existing member and boundary references, derives S/O from the selected member and acting root, and lets the native kernel preview authority and placement rules. The family icon remains a navigation cue; the selected Register identities supply the actual operands. The `may` and `to` guidance remains informational because those paths still need their own target and value reference pickers, link handling and relation-specific preview/commit sequences.

The implementation lives in `kernel/v0.1c/app/index.html`, `kernel/v0.1c/app/server.py`, and `kernel/v0.1c/cli/entry_actions.py`. Existing note proposals keep their prior default and API shape; the new reported mode is bound into the reviewed log bytes, so changing its source or mode requires a new preview.
