# STREAM v0.1b Set B: the 128 as Braille impressions

**Lab:** `2026-11-30-v0-1b-direction-claude` · **Round:** 12 · Text companion to `braille-splashsheet.html` and `.pdf`. Idioms are in `../glyph-sets.md` (appendix).

Each header byte is one Braille cell: the glyph is U+2800 + the byte, with nothing remapped. A raised dot is a 1 bit. Position 0 is the blank cell `⠀`.

## Byte 1: the position

| dot | bit | meaning | dot | bit | meaning |
|---|---|---|---|---|---|
| 1 | D | undo | 4 | O | another's |
| 2 | R low | relation | 5 | M | pending |
| 3 | R high | relation | 6 | S | resource |
| 7 | F | reported | 8 | — | change flag |

## Byte 2: the shape

| dot | meaning | dot | meaning |
|---|---|---|---|
| 1 | estimate | 4 | object present |
| 2 | measure present | 5 | subject present |
| 3 | kind present | 6 | closes |
| 7 | opens | 8 | extended header follows |

## The three moves

| move | dot | example |
|---|---|---|
| undo (μ) | dot 1 raised | SEND ⠆ → REVERSE ⠇ |
| other side (ν) | dot 4 raised | SEND ⠆ → COLLECT ⠎ |
| settle (σ) | dot 5 removed | HOLD ⠖ → SEND ⠆ |

## The grid: 8 roots (dots 1–3) × 16 inflections (dots 4–7)

| inflection | enter `in` | exit `in!` | assert `is` | withdraw `is!` | allow `may` | revoke `may!` | transfer `to` | reverse `to!` |
|---|---|---|---|---|---|---|---|---|
| `plain` | ⠀ 0 | ⠁ 1 | ⠂ 2 | ⠃ 3 | ⠄ 4 | ⠅ 5 | ⠆ 6 | ⠇ 7 |
| `+oth` | ⠈ 8 | ⠉ 9 | ⠊ 10 | ⠋ 11 | ⠌ 12 | ⠍ 13 | ⠎ 14 | ⠏ 15 |
| `+pend` | ⠐ 16 | ⠑ 17 | ⠒ 18 | ⠓ 19 | ⠔ 20 | ⠕ 21 | ⠖ 22 | ⠗ 23 |
| `+pend+oth` | ⠘ 24 | ⠙ 25 | ⠚ 26 | ⠛ 27 | ⠜ 28 | ⠝ 29 | ⠞ 30 | ⠟ 31 |
| `+res` | ⠠ 32 | ⠡ 33 | ⠢ 34 | ⠣ 35 | ⠤ 36 | ⠥ 37 | ⠦ 38 | ⠧ 39 |
| `+res+oth` | ⠨ 40 | ⠩ 41 | ⠪ 42 | ⠫ 43 | ⠬ 44 | ⠭ 45 | ⠮ 46 | ⠯ 47 |
| `+res+pend` | ⠰ 48 | ⠱ 49 | ⠲ 50 | ⠳ 51 | ⠴ 52 | ⠵ 53 | ⠶ 54 | ⠷ 55 |
| `+res+pend+oth` | ⠸ 56 | ⠹ 57 | ⠺ 58 | ⠻ 59 | ⠼ 60 | ⠽ 61 | ⠾ 62 | ⠿ 63 |
| `+rep` | ⡀ 64 | ⡁ 65 | ⡂ 66 | ⡃ 67 | ⡄ 68 | ⡅ 69 | ⡆ 70 | ⡇ 71 |
| `+rep+oth` | ⡈ 72 | ⡉ 73 | ⡊ 74 | ⡋ 75 | ⡌ 76 | ⡍ 77 | ⡎ 78 | ⡏ 79 |
| `+rep+pend` | ⡐ 80 | ⡑ 81 | ⡒ 82 | ⡓ 83 | ⡔ 84 | ⡕ 85 | ⡖ 86 | ⡗ 87 |
| `+rep+pend+oth` | ⡘ 88 | ⡙ 89 | ⡚ 90 | ⡛ 91 | ⡜ 92 | ⡝ 93 | ⡞ 94 | ⡟ 95 |
| `+rep+res` | ⡠ 96 | ⡡ 97 | ⡢ 98 | ⡣ 99 | ⡤ 100 | ⡥ 101 | ⡦ 102 | ⡧ 103 |
| `+rep+res+oth` | ⡨ 104 | ⡩ 105 | ⡪ 106 | ⡫ 107 | ⡬ 108 | ⡭ 109 | ⡮ 110 | ⡯ 111 |
| `+rep+res+pend` | ⡰ 112 | ⡱ 113 | ⡲ 114 | ⡳ 115 | ⡴ 116 | ⡵ 117 | ⡶ 118 | ⡷ 119 |
| `+rep+res+pend+oth` | ⡸ 120 | ⡹ 121 | ⡺ 122 | ⡻ 123 | ⡼ 124 | ⡽ 125 | ⡾ 126 | ⡿ 127 |

One header in two cells: `⠖⡾` = byte 1 0x16 (HOLD, c = 22), byte 2 0x7E (instant, roles s o k m). Text equivalent: `to+pend i sokm`.
