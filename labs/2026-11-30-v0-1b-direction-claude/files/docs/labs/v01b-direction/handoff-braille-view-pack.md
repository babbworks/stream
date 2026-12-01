# Hand-off: the Braille impression view pack

**For:** an agent developing the Braille-block glyph idea further. **From:** lab `2026-11-30-v0-1b-direction-claude`, round 10, 2026-12-01. **Status:** a view-pack idea, not a kernel decision. It needs no kernel change.

## The idea in one paragraph

Unicode's Braille Patterns block (U+2800–U+28FF) has one character for every byte value: U+2800 + n raises dot k exactly when bit k−1 of n is 1. STREAM's v0.1b header is two bytes ("what": change flag + the 7-bit position c; "shape": extended flag + phase + role presence + estimate) plus a time delta. So **each header byte is one printable character**, the position c is the single character U+2800 + c, and position 0 is the blank cell. A 0 bit is an untouched surface and a 1 bit is a raised dot, matching the standard's rule that zero is unmarked, and recalling tokens pressed into a clay bulla. The kernel's three moves become dot toggles: undo flips dot 1, the other side flips dot 4, settling removes dot 5.

## Read first

All paths are on branch `lab/v01b-direction` of `babbworks/stream`, under `labs/2026-11-30-v0-1b-direction-claude/files/docs/labs/v01b-direction/`:

| File | What to take from it |
|---|---|
| `glyph-sets.md` | §1 the bulla comparison; **§3 Set B (the Braille idea, dot layout, two-cell header, caution)**; §4 where glyph sets live; §5 label packs; §6 text headers; appendix: all 128 positions in Set A, Set B and compact text |
| `glyph-primitives.md` | §2 "zero is unmarked"; §3 Set A; §5 the 128 as an inflected verb system; §8 the kernel activation window |
| `spec-v0.1b.md` | §3 the header bits, in order (the bytes the cells show) |
| `master-design-note.md` | §1.3.1 the two-byte layout; §3.1 the moves μ, ν, σ; §3.6 phase; §20 views T1–T5b; §21 the activation window |
| `inputs/stream-in-clay-v2.html`, `inputs/README.md` | the earlier glyph work by Muse, and where it conflicts with the current design |

On GitHub: `https://github.com/babbworks/stream/tree/lab/v01b-direction/labs/2026-11-30-v0-1b-direction-claude/files/docs/labs/v01b-direction`

## Fixed points (don't change these)

1. The cell is the byte: glyph = U+2800 + byte, no remapping. Byte 1 = change (bit 7) + c (bits 6–0). Byte 2 = extended (bit 7), opens (6), closes (5), role presence subject/object/kind/measure (4–1), estimate (0).
2. Within c: bit 0 D, bit 1 R low, bit 2 R high, bit 3 O, bit 4 M, bit 5 S, bit 6 F. So: dot 1 D, dot 2 R low, dot 3 R high, dot 4 O, dot 5 M, dot 6 S, dot 7 F, dot 8 change.
3. It's a **view pack held by readers**, versioned and hashed, never stored in the log and never part of the kernel.
4. Every rendering has a text equivalent (compact text `to+pend i sokm d4000`, or complete) for screen readers and for Braille readers who might take the cells for letters.

## Open questions to work on

1. **Legibility:** can people learn to read the 8 relation shapes in the left column (in: none; is: dot 2; may: dot 3; to: dots 2–3, with dot 1 for undo) and the context dots on the right at a glance? Try sizes, spacing and colour (for example tinting the left and right columns).
2. **Accessibility:** how should a refreshable Braille display present these cells to someone who reads Braille? Should readers offer an option that swaps to text?
3. **Fonts:** test rendering in DejaVu Sans, Noto Sans Symbols 2 and the default system fonts on Linux, macOS, Windows, iOS and Android, and in common terminals. Check that the blank cell U+2800 isn't collapsed or trimmed.
4. **Extended header:** the extended header adds absence codes (4 × 3 bits), a 12-bit index and 6 check bits. Is it shown as more cells (it's 30 bits, so four cells), or left to the text form?
5. **Combining with Set A:** for example, a cell followed by the Set A glyph, `⠖ ◇→`, in an audit view.
6. **Animation:** each kernel step changes specific dots (births, derivation of F, S, O, links). Sketch how the activation window (design note §21) might show dots appearing and toggling, one trace event at a time.
7. **Family badges** (`● ◆ ▲ ➤`): keep as decoration, or drop. *Answered round 12: dropped.*

## Deliverables that would help

- A small HTML page rendering all 128 cells in a grid (rows by the high bits, columns by the low bits), with hover text giving each position's reading.
- A font-coverage report.
- A proposed view-pack file format for Set B, alongside Set A and the text forms.
