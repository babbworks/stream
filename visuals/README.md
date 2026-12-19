# Visuals

Top-level home for STREAM visual source material that the babb-home
Visuals tab renders: Mermaid diagrams (`diagrams/`) and static HTML
embeds (`embeds/`). Staged 2026-12-19 at the owner's direction; not
normative — the spec in `spec/` governs, and where a visual disagrees
with the spec the spec wins and the disagreement is a finding. Most
material here is historical design exploration (November 2026), not
gen-spec-2 current; per-file standing is in `manifest.csv`.

## What is here, and what is only referenced

`manifest.csv` is the register: every candidate file, its decision,
category, exact bytes, SHA-256, source, licence state, and note.

- `stage-copy` (13 files, 95,763 bytes): the files in this folder,
  copied byte-identical from babb-home `assets/stream-visuals/`, the
  only local source of the site Visuals tab material. They exist
  nowhere in this repo yet, so `visuals/` becomes their canonical
  home and babb-home should sync from here, as it does for `design/`.
- `reference-existing` (60 files, 81,088,072 bytes): already in this
  repo and **not duplicated**. 56 are the landed visual archive in
  `design/visual-reference/` (80,809,414 bytes plus the documented
  line-types asset-path edit); 4 are HTML labs byte-identical to
  `docs/labs/stream-{bitpack,caps,grammar}-header-lab.html` and
  `docs/labs/stream-views-time-slider-demo.html`. Copying the archive
  here would add ~81 MB of duplicate history for no new material.
- `owner-binary` (49 files, 69,222,522 bytes): the owner's own
  `visuals/` folder, landed 2026-12-19 as PR #150 (Claude,
  `design/visuals`) — 35 png, 6 jpeg, 4 pdf, 3 gif, 1 zip, contents
  not reviewed beyond file type. 38 of the 49 are byte-identical to
  archive files already referenced above (seed-math series, diagrams,
  motion GIFs), so the folder largely duplicates
  `design/visual-reference/` under owner filenames; only 11 files
  (9,567,475 bytes) are new bytes. Two exact duplicate pairs sit
  inside the folder itself (`Kernel nucleus, simple …@2x (1).png`,
  `The Log as Cloth@2x (1).png`). Owner may dedupe later; nothing was
  removed in the manifest pass.
- `landed-licence-unknown` (5 files, 904,609 bytes): the third-party
  scans formerly held branch-only were inside the owner's folder and
  landed with PR #150. Source/licence unknown; research reference
  only, not for republication. Their `owner-binary` rows carry
  `unknown-third-party`.
- `landed-duplicate` (3 files, 9,854,521 bytes): the two `(1)`
  duplicates and the seed-math zip, formerly classified
  duplicate-drop, likewise landed with PR #150.
- `site-machinery-not-copied` (18 files, 5,008 bytes): babb-home
  Jekyll routing stubs under `standards/stream/visuals/`; they stay
  in babb-home.

## Licence

No licence is stated in the source material or in this repo's root.
Rows therefore record `not-stated-in-source` (or
`unknown-third-party` for the held scans) rather than presuming one.
Owner still to state a licence for `visuals/`; the five third-party
scans remain `unknown-third-party` regardless.

## Notes

- `diagrams/one-log-architecture.mmd` and
  `diagrams/stream-overview-architecture.mmd` are byte-identical
  (288 bytes each, same SHA-256); both names are kept because the
  site registers them as separate visuals. Owner may collapse them.
- Videos are not stored here: the four Stream videos live on YouTube
  (playlist `PLDSKtkoosqTo`) and babb-home carries metadata only.
- Preservation is not adoption: nothing here changes the spec, the
  Reader, or any standing decision.
