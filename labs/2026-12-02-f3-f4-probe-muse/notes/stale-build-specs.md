# Stale line in the frozen direction lab

`labs/2026-11-30-v0-1b-direction-claude/files/docs/labs/v01b-direction/build-specs.md`,
§0, still says "28 header bits ... 2 spare bits carry a header check".

The canonical spec (`spec/versions/v0.1b.md`, §3.2) says 30 bits, no room
for check bits -- the 14-bit delta fills the five symbols. The lab file is
frozen and cannot be edited; this note is the fix path, not an edit.

The line is stale because the direction lab's spec copy froze before round
12. The canonical file is live and correct. No action is needed unless the
owner wants the frozen record annotated; a published lab does not change,
so the annotation, if wanted, goes in a new note or the next revision.
