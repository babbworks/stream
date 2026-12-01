# STREAM supporting documents: style

**Status:** house style for documents that support the standard: splashsheets, specimens, studies, preparations. Set by the owner on 2026-12-01 from the round-12 splashsheets of lab `2026-11-30-v0-1b-direction-claude`. It is not part of the standard: changing it changes no kernel, spec or register entry.

**Files in this folder:**

| File | What it is |
|---|---|
| `supporting-documents.md` / `.html` | this guide |
| `splashsheet.css` | tokens and components for sheets (A3 landscape, fixed size) |
| `impressions.js` | computes and draws everything about a position from c: cells, Set A, byte 2, compact text, link contracts |
| `document.css` | long-form pages rendered from Markdown with pandoc |

**Reference sheets** (lab `docs/labs/v01b-direction/`): `splashsheet/braille-splashsheet.html` (the 128), `splashsheet/line-types.html` (every kind of line), `specimen/symbol-layer-specimen.html` (one log in every view, plus the symbol inventory).

---

## 1. Direction

The documents should carry a quiet sense of age and weight: records pressed into a surface, kept in registers, sealed. The influence is the accounting of early Mesopotamia (tokens, bullae, ruled tablets, cylinder seals), because STREAM descends from those record technologies. It should be felt in the structure, never shown as decoration.

**Where the gravitas comes from:**

| Device | Origin | How it appears |
|---|---|---|
| impressions | tokens pressed into clay: a mark where something was, nothing where it wasn’t | raised dots in ink, unmade impressions as faint rings; zero is unmarked |
| registers | tablets ruled into horizontal bands and cases, read in order | heavy rules start a register; a case column on the left names it |
| the seal strip | a cylinder seal rolled across the clay, repeating its whole design | a band of all 128 cells in order across the sheet, used positions in the accent |
| the envelope | the bulla holds one transaction | `⟦ … ⟧` holds one line’s body |
| proportion | tablets are dense but evenly spaced | generous margins, even rows, tabular figures, nothing crowded |
| the blank | the untouched surface is meaningful | position 0 is the blank cell; absent fields and ordinary states draw nothing |

**What is never used** (each one turns gravitas into kitsch):

- cuneiform or “ancient” display fonts, pictographs of goods, wedge ornaments
- clay, sand, terracotta, cream or parchment colours; paper textures; weathered or torn edges
- gold, gradients, drop shadows, rounded cards
- emoji, or any character with the Unicode Emoji property (check `emoji-data.txt`; `▪` U+25AA is one)
- all-caps eyebrow labels, decorative numbering, rhetorical copy

## 2. Tokens

### 2.1 Colour

| Token | Value | Meaning, and nothing else |
|---|---|---|
| `--ink` | `#000` | text, raised dots, heavy rules |
| `--muted` | `#6b6b6b` | secondary text, labels, refused lines |
| `--ring` | `#bdbdbd` | an unmade impression: a 0 bit |
| `--rule` | `#d6d6d6` | light rules between rows |
| `--tintL` | `#f1f1f1` | left column of a cell: the verb (D, R, F) |
| `--tintR` | `#fafafa` | right column of a cell: the context (O, M, S) |
| `--move` | `#2438a6` | the one accent: what relates across places (the moves, agreement between header and body, link cells, positions used) |

Paper is plain white. There is one accent, and it always means a relation between two places. It is never used for emphasis.

### 2.2 Type

| Role | Face | Why |
|---|---|---|
| text, titles, labels | Linux Biolinum O | humanist, a little carved, with the proportions of inscription rather than screen UI |
| symbols, Braille, bodies of log lines | DejaVu Sans (fallback Noto Sans Symbols2, Noto Sans Math) | the coverage floor: every symbol in the inventory is in it |
| compact text, framing lines | Linux Libertine Mono O (fallback DejaVu Sans Mono) | wire forms are fixed-width |

Scale for sheets: title 21 pt regular, register title 11 pt bold, lede 10 pt, body 9 pt, notes 8.5 pt. Sentence case everywhere. Figures are tabular.

### 2.3 Geometry

- A sheet is one A3 landscape page, 420 × 297 mm, margins 13 / 14 / 12 / 16 mm (top, right, bottom, left). On screen it is shown at the same fixed size, so the screen shows what the printer prints.
- A register is a 62 mm case column plus the content, with 8 mm between them, opened by a 0.35 mm ink rule.
- Rows are separated by 0.15 mm `--rule` lines; a heavier 0.3 mm rule marks a structural boundary (for example every four rows of the 128 grid, where S changes).

## 3. Components

```
┌─ sheet ────────────────────────────────────────────────────────────────────┐
│ Title, two lines                         One plain paragraph: what this is │
│ ⠀⠁⠂⠃⠄⠅⠆⠇ … seal strip: all 128 cells, used ones in the accent … ⡿          │
│━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━│
│ Register title    │ │ 41 +60  ⡆⡾  ⌜⟨→⟩⌟  DEBITED  ⟦ body … ⟧   ⊛rec    ⇜42 │
│ one sentence      │ │ 42 +2   ⠆⡾  ⌜→⌟    SEND     ⟦ body ⇜41⡀ ⟧ ⊛rec        │
│━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━│
│ verdict │ line │ Δ │ Set B │ Set A │ idiom │ body │ seal │ state now        │
└────────────────────────────────────────────────────────────────────────────┘
```

| Component | Rule |
|---|---|
| **drawn cell** | SVG, from `Stream.cell(byte)`. Raised dots ink, unraised dots rings, columns tinted. Never rely on a font for a cell shown large; show the real character beside it. |
| **seal strip** | all 128 cells in order, no tint, pitch 1.3 mm; a caption names both ends. Data, not ornament. |
| **register** | heavy rule, case column (title + one sentence), then the rows. Registers read top to bottom like a tablet. |
| **log row** | verdict margin · line · Δ · Set B (two cells) · Set A · idiom · body in `⟦ ⟧` · seal `⊛rec` · state now. The compact text goes in the row’s tooltip. |
| **link** | arrow + line number + the XOR cell in the accent: `↶43⠐`, `⇜41⡀`. Drawn large as cited ⊕ citing = difference when a sheet explains links. |
| **agreement** | a derived bit’s mark in the accent in the header and on its source field: `⟨…⟩` source, `∎` kind, `†` subject. |
| **inventory table** | glyph · code point · meaning · ASCII fallback, grouped by Unicode block. |

## 4. Rules

1. **Compute, don’t type.** Every cell, mark, link cell, verdict and state comes from `impressions.js` and the line’s data. A sheet that hand-writes a cell can be wrong; one that computes it can’t drift. Markdown companions are exported from the same page.
2. **Structure is information.** Grid order follows bit order (8 roots across, 16 inflections down; c = row × 8 + column). A rule, a group or a column exists because the data has that boundary.
3. **Zero is unmarked, on the page too.** Empty, default and ordinary things draw nothing. Visual weight equals departure from the plain act.
4. **One accent, one meaning** (§2.1).
5. **Plain words.** Say what a thing is or does. No rhetoric, no selling, no labels that add nothing.
6. **Symbols are text** in DejaVu Sans, never emoji; every symbol has an ASCII fallback (`specimen/symbol-layer-specimen.md`, inventory).
7. **Words come from label packs**, never from the symbols: idioms may change, marks may not.

## 5. Outputs and rendering

| Kind of document | Formats |
|---|---|
| studies and preparations (explanation, breakdowns, graphics mixed in or none) | `.md` + `.html` |
| artifacts, graphical overviews, definitive chart- or table-based analysis | `.md` + `.html` + `.pdf` |
| a sheet the owner asks for in HTML only | `.html` |

Same basename side by side. Render and check:

```sh
# sheet → PDF (check the page count afterwards)
chromium --headless=new --no-pdf-header-footer --virtual-time-budget=3000 \
  --print-to-pdf=NAME.pdf file://$PWD/NAME.html
pdfinfo NAME.pdf | grep Pages

# study → HTML
pandoc NAME.md -s --self-contained --css docs/style/document.css -o NAME.html
```

Sheets link `splashsheet.css` and `impressions.js` by relative path (from the lab folder: `../../../style/`). When a sheet must stand alone (published, attached), inline both files.
