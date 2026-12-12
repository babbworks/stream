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
| `land` | 56 | 80,809,414 | In this folder, byte-identical to branch, filenames normalised |
| `hold-unidentified-provenance` | 5 | 904,609 | Third-party loose JPEGs, source/licence unknown |
| `duplicate-drop` | 3 | 9,854,521 | Exact duplicates and a redundant container |

The first landing (41 files, 28,888,460 bytes) held the six large
motion files and nine print masters branch-only. By owner decision
2026-12-12 those 15 files (51,920,954 bytes, about 52 MB of repo
growth) also land into main; the classification rows were updated
accordingly. The five unidentified-provenance files remain held
branch-only, retrievable by the hashes in the classification, until
their source and licence clear; the branch is kept until remainders
land, per owner decision 2026-12-12.

## Large media decision

The six motion files total 45,488,138 bytes — `stream-from-nothing.mp4`
(11,879,231), `stream-nucleus.gif` (11,434,114),
`stream-seven-cube.gif` (11,030,641),
`the-token-case-ii-the-receipt.mp4` (5,539,887),
`the-token-case.mp4` (3,165,135), `stream-ribbon-domino.gif`
(2,439,130). The first landing recommended and applied holding them
branch-only, as material better served by a media host or release
asset. **Owner decision 2026-12-12 overrides that recommendation:**
the six motion files and the nine print masters land into main
(`motion/`, `seed-math/*-hires.png`,
`diagrams/genesis-architecture-tabloid-variant.pdf`), byte-identical
and hash-verified, accepting about 52 MB of additional repo growth.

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
  at standard resolution and as hi-res print masters
  (`*-hires.png`), plus the A1 seed-math PDF.
- `diagrams/` — Genesis architecture (including the tabloid variant
  print master), kernel nucleus, architecture overview, string art of
  the 768, acts/phases chart, log as cloth and ribbon, monoid of
  moves, periodic table, seven-cube, transit map, hexagram/cell/act,
  trigram, KM02 tactile print.
- `motion/` — stream-from-nothing, nucleus, seven-cube and
  ribbon-domino motion files, and the two token-case films.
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
