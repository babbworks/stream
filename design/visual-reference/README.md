# Visual reference archive

Selected STREAM visual and document material preserved from the
`codex/stream-visual-reference-archive` branch (commit `67be4f4`),
classified file by file on 2026-12-12. This is a standing visual record,
not a lab and not normative: diagrams and specimens here are design
exploration and presentation material. The spec in `spec/` governs;
where a visual disagrees with the spec, the spec wins and the
disagreement is a finding.

## Why here

`design/` is the standard's standing record, and this material is
standing reference — seed-math diagrams, kernel and architecture
diagrams, symbol-layer specimens — rather than a dated investigation
with a question, which is what `labs/` holds. It sits beside
`outside-comparisons/` for the same reason: a register plus its
material, indexed and provenance-carrying.

## Classification

All 64 branch files (91,568,544 bytes) are classified in
[`classification.csv`](classification.csv): source path, decision,
category, bytes, SHA-256, landed path, identification, reason.

| Decision | Files | Bytes | Meaning |
|---|---:|---:|---|
| `land` | 41 | 28,888,460 | In this folder, byte-identical to branch, filenames normalised |
| `hold-large-media` | 6 | 45,488,138 | Motion media held branch-only, see below |
| `hold-print-master` | 9 | 6,432,816 | Hi-res masters held branch-only; standard versions landed |
| `hold-unidentified-provenance` | 5 | 904,609 | Third-party loose JPEGs, source/licence unknown |
| `duplicate-drop` | 3 | 9,854,521 | Exact duplicates and a redundant container |

Held files remain retrievable from the archive branch by the hashes in
the classification until the owner decides their final home; the branch
is kept until remainders land, per owner decision 2026-12-12.

## Large media decision

The six motion files total 45,488,138 bytes — `stream-from-nothing.mp4`
(11,879,231), `stream-nucleus.gif` (11,434,114),
`stream-seven-cube.gif` (11,030,641),
`the-token-case-ii-the-receipt.mp4` (5,539,887),
`the-token-case.mp4` (3,165,135), `stream-ribbon-domino.gif`
(2,439,130). **Recommendation, applied in this landing: hold
branch-only.** Landing them would more than double this archive's repo
growth (28.9 MB landed) for material better served by a media host or
release asset with the hash recorded here. Owner may override and land
any or all; the classification rows carry the hashes either way.

## Loose files, identified by viewing

- Ancient clay token drawings numbered 1–76; token typology drawing
  A–HH; photograph of six clay tokens — relevant to the Sumer/token
  line, but third-party scans with unknown source and licence. Held.
- Greek-letter physics symbol poster — third-party, held.
- First page of Michael Sharpe, *The Platonic Manifold* (Dec 2026) —
  a third-party paper page, not a STREAM visual. Held; if wanted, it
  belongs in the Outside Comparisons Register as a source, not here.
- `download.svg` is the tokens → sealed bulla → numerical tablet →
  proto-cuneiform diagram; landed as
  `sumer/token-to-proto-cuneiform.svg`.

## Contents

- `seed-math/` — diagrams 01–08 (ladder, first distinction, positions,
  moves on a stem, monoid, named grid, bytes and seal, stipulations)
  at standard resolution, plus the A1 seed-math PDF. Hi-res masters held.
- `diagrams/` — Genesis architecture, kernel nucleus, architecture
  overview, string art of the 768, acts/phases chart, log as cloth and
  ribbon, monoid of moves, periodic table, seven-cube, transit map,
  hexagram/cell/act, trigram, KM02 tactile print.
- `symbol-layer/` — verb logic, in-clay grammar, Braille impressions,
  line types with assets, symbol specimen and layer, verb table 0–63.
- `documents/` — 2026-11-29 work plan and Claude amendments appendix
  (proposal standing preserved), 2026-12-06 stream export JSON.
- `sumer/` — Sumer geometric-language page and token-evolution diagram.

## Provenance

Branch `origin/codex/stream-visual-reference-archive`, commit
`67be4f495ae3dc574ba662402711f64dce78d720`, based on main `4372512b`.
Landed files are byte-identical copies (SHA-256 verified) with
normalised filenames; the one content edit is the line-types HTML
asset path updated to the normalised folder name. Preservation is not
adoption: nothing here changes the spec, the Reader, or any standing
decision.
