# STREAM v0.1b: the symbol layer for complete log entries

**Lab:** `2026-11-30-v0-1b-direction-claude` · **Round:** 12 · **Date:** 2026-12-01 · **Status:** study; the seven proposals in §5 were **accepted by the owner on 2026-12-01** (round 12). Everything else here is still a proposal. A reader-held view pack, never the stored form. Choices that aren't forced are marked CHOICE.

**Question (owner, 2026-12-01):** the Braille cells cover the two header bytes. A full verbose log line also has time, names, slot values, links, qualifiers, absences and the kernel's verdict. How should those be punctuated with Unicode symbols (no emoji), so that the symbols correspond to each other visually the way the addresses correspond mathematically?

**Read for this study:**

| Source | What it gave |
|---|---|
| `inputs/stream-in-clay-v2.html` (Clay v2, Muse) and its v1 (`stream-in-clay-bullae-unicode.html`, lineage lab) | the bulla grammar; a full inventory of 17 record slots; typed absence marks; phase corners |
| `inputs/README.md` | the ten places Clay v2 conflicts with rounds 1–7 |
| `glyph-primitives.md`, `glyph-sets.md` | zero is unmarked; Set A; Set B; the 128 as one inflected verb system; label and view packs |
| `logic-giving-shape-to-the-128.html` (lineage lab) | one meaning per bit; lands-as arithmetic (c − 16, XOR 8); mirror c XOR 1; Hohfeld correlatives |
| `verb-table-0-127.html` (lineage lab), all 128 rows with earning rules, scenes and orchestration rules | the cross-references between positions (§1.2) and the earlier lexicon (§1.1) |
| `lineage-assessment.md` (lineage lab) | bullae, split tallies, double-entry, Petri nets as the record technologies STREAM descends from |
| `spec-v0.1b.md` §3–4, design note §2, §3.1–3.7, §7.5, §20 | every body field, the link contracts, phase, the derivation of F, S and O |

---

## 1. Findings

### 1.1 Names drift; bits don't

The fresh verb table (2026-11-29, F read as "the work") and the v0.1b idioms (`glyph-sets.md`, F read as "reported") were made two days apart over the same 128 positions. Compared by script:

- **12 of 128** positions carry the same word in both (ADMIT 8, ATTEST 10, DISPUTE 11, GRANT 12, REVOKE 13, REQUEST 20, INVITE 24, ALLEGE 26, UNSET 35, DRAW 46, SPECIFY 58, WAIVE 59).
- **22 words** appear in both, but at different positions. In 11 of them the difference includes the F bit (JOIN 72 → 0, SEND 79 → 6, START 98 → 32 …), and in 3 more it is S alone (RESERVE 22 → 54, OFFER 60 → 28, DEPRECATE 51 → 19). Words moved when a bit's meaning was revised.

**Consequence.** A symbol must never be chosen to suit a word. Symbols follow the bits and the fields; words stay in label packs, as round 9 decided. This also rules out sigils taken from name prefixes (`book:`, `actor:`): round 11 found that principals are known by their slot, not by their prefix.

### 1.2 The verb table's own grammar is the three moves

The 128 rows' earning rules, scenes and orchestration rules refer to other positions 56 times ("lands as ACCEPT (c=6)", "if it passes it becomes ACT (c=96)"). Classified by which bits differ between the two positions:

| Bits that differ | Count | Examples | What it is |
|---|---|---|---|
| M | 29 | RESERVE 22 → ACCEPT 6, NEST 16 → OPEN 0 | settle (σ) |
| D + M | 6 | INVOICE 126 → PAY 111, BOOK 120 → DEPART 105 | settled by the mirror's fact |
| D | 5 | SUPERSEDE 3 → CREATE 2, SEND 79 → RECEIVE 78 | undo (μ) |
| O + M | 2 | APPLY 52 → LICENCE 44 | settled by the other party (lands-as XOR 8) |
| **within {D, O, M}** | **42 of 56** | | **continuation: the 8-element monoid (design note §3.1)** |
| includes F | 7 | ADMIT 108 → 8, ACCEPT 110 → 6 | the homonym and twin questions |
| includes R | 4 | DISCHARGE 39 → 34, ASSIGN 124 → 104 | an act under another relation: the `under` evidence kind, or a misplaced verb |
| S alone, or S with M | 3 | LAPSE 53 → 21, BILL 63 → 15 | record/physical twins |

Almost three quarters of the table's own cross-references are continuation moves. Everything else crosses F, S or R. Those are the cases round 6 moved to evidence links, or the open homonym questions. **How lines relate to each other is the grammar of the 128, and each relation is an XOR between two addresses.**

### 1.3 What Clay v1 and v2 got right, and what doesn't carry over

| Keep | Drop or change | Why |
|---|---|---|
| the bulla `⟦ … ⟧` as the envelope of one whole line | a mark for both values of every bit | zero is unmarked; the plain line must stay plain |
| typed absence as seven distinct marks, never rendered alike | `■` for withheld | too close to the resource mark (§1.4) |
| phase as corners `⌜ ⌟` | `✎ ➤ ✳ ⇪ ◉ ◐` crossing and lifecycle marks | invented, not derived (Clay says so itself); `✳` has the Emoji property and `✎` is pictographic |
| the full inventory of what a record carries | one crossing glyph per record | links are zero, one or many per line (round 6) |
| seal fragment and sequence shown as data | per-entry seals | seals are per segment |

### 1.4 Two current glyphs fail the no-emoji test

Checked against `/usr/share/unicode/emoji/emoji-data.txt` and `fc-list` on thinkpad1:

| Glyph | Use today | Problem | Replacement |
|---|---|---|---|
| `▪` U+25AA | Set A resource mark (S) | has the **Emoji** property; Noto Color Emoji carries it | `∎` U+220E, end of proof: a filled block from the maths block, in DejaVu |
| `⤺` U+293A | continuation link | only in Noto Sans Math, not in DejaVu | `↶` U+21B6, in DejaVu |
| `■` U+25A0 | withheld (Clay) | not emoji, but reads the same as a resource block | `▣` U+25A3, a filled square inside a square: known, sealed inside |

`⧉` and `⧗` (considered for batch and time anchor) are also Noto-Math-only and are not used. All glyphs proposed below are in DejaVu Sans, and none has an emoji property.

### 1.5 The bulla, the tally and the ledger, as visual lessons

From the lineage assessment, three authorless record technologies map onto the line, each with one visual lesson:

| Technology | Structure | Lesson for the layer |
|---|---|---|
| bulla | outside impressed with the contents; tokens and seals inside; broken to settle | **header outside, body inside:** the Braille cells sit on the envelope `⟦` and the body sits within it; settling is drawn as a mark removed |
| token | shape = kind, count = measure; later number signs written apart from goods | **measure then kind, as a numeral and its classifier:** `120.00 EUR`, with the kind carrying its own class mark |
| split tally | one stick split in two; each party keeps a half; the halves are matched later | **the other side (ν) is a matching half:** a line and its other-side continuation show the same mark from opposite sides (`†` here, plain there), and their link cell has exactly dot 4 |

---

## 2. Principles

1. **Zero is unmarked, everywhere.** It doesn't apply only to the header. An absent field, a default value or an ordinary state draws nothing. A line's visual weight is how far it departs from the plain act.
2. **One mark per bit, repeated where the bit comes from (agreement).** F, S and O are derived from body fields (design note §2) and the kernel refuses a line whose stored bits differ (500). So each derived bit's mark appears twice: in the header, and on the field it was derived from. It works like grammatical agreement between verb and noun. A mismatch is then visible: a mark in one place and not the other.
3. **A link is drawn as the difference of two addresses.** Every link carries one Braille cell, the XOR of the two positions. The visual relation is exactly the arithmetic relation. Continuation cells can only use dots 1, 4 and 5, so they are recognisable by shape alone.
4. **One Unicode block per category.** Mathematical operators for relations and marks, Braille for bits, arrows for links, brackets for envelopes and intervals, geometric shapes for absence and state, box drawing for the kernel's margin. The block a glyph comes from says what kind of thing it is.
5. **Words never carry what bits carry.** Idioms come from label packs and may change; symbols may not depend on them.
6. **Text presentation only, with an ASCII fallback for every symbol.** No glyph with the Emoji property; DejaVu Sans as the coverage floor.

---

## 3. The layer, field by field

### 3.1 Agreement marks: the derived bits at their sources

| Bit | Derived from (design note §2) | Header mark (Set A / Set B) | Same mark on the body field | Example | ASCII |
|---|---|---|---|---|---|
| F reported | the line carries `src` | `⟨ ⟩` / dot 7 | the source is written inside angle brackets | `⟨bank-feed⟩` | `<bank-feed>` |
| S resource | the kind's class is resource | `∎` / dot 6 | the kind is prefixed with `∎` | `40 ∎kWh` | `*kWh` |
| O another's | the affected party (subject slot) isn't owned by `rec` | `†` / dot 4 | the subject is suffixed with `†` | `actor:bot†` | `actor:bot'` |
| M pending | stored, not derived | `◇` / dot 5 | not repeated in the body; shown in the right margin while the item is open (§3.6) | | |
| D undo | stored | struck operator / dot 1 | not repeated; the continuation link shows it (§3.2) | | |

CHOICE: the marks are Set A's (with `∎` replacing `▪`). What is forced is that the same mark appears in both places.

### 3.2 Links: an arrow, a position and the XOR cell

| Link | Arrow | Form | Cell (XOR of the two positions) |
|---|---|---|---|
| continuation (`cites`) | `↶` | `↶44⠁` | only dots 1, 4, 5: `⠁` undo · `⠈` other side · `⠐` settle · `⠉ ⠑ ⠘ ⠙` combinations · `⠀` same position (an end citing its begin) |
| evidence `records` | `⇜` | `⇜41⡀` | always includes dot 7 (F 1 → 0); the arrow points back into the frame |
| evidence `actuates` | `⇝` | `⇝50⡀` | always includes dot 7 (F 0 → 1); the arrow points out to the world |
| evidence `anticipates` | `⇢` | `⇢30` | dashed: a forecast, not a fact; target has M = 1 |
| evidence `realises` | `↶` + `⇜` | `↶43⠐ ⇜52` | the settle continuation plus an evidence link to the observation, as the contract says |
| evidence `under` | `⊣` | `⊣46⠪` | the turnstile reversed: "under the authority of" the `⊢` line it cites; R may differ, so any dots |
| `senses` | none | | it is the `src` field (§3.1) |
| `retire` | `⊗` | `⊗48⠀ timeout` | same position, so a blank cell; the pending item is closed without a fact |

The cell makes each contract visible. A `records` link without dot 7 is wrong at a glance. A continuation cell with a dot outside 1, 4 and 5 is wrong at a glance. A cell's dots are the bits the two lines disagree on.

CHOICE: the arrow glyphs. Forced: the XOR cell, and which dots each kind permits.

### 3.3 Qualifiers: placed with the bit or relation they belong to

| Field | Belongs to | Glyph | Example | ASCII |
|---|---|---|---|---|
| `valid` | a `may` standing (`⊢`) | half-open interval after the operator | `[12-01‥12-31)` | `[12-01..12-31)` |
| `uses` | a `may` standing | multiplicity | `×1` | `x1` |
| `outcome` | an `end` (closing corner) | after `⌟` | `⌟✓` completed · `⌟✗` failed | `]ok` · `]fail` |
| `adjust` | a `records` link | after the link | `⇜41⡀≠` | `<~41!=` |
| `reason` | an undo, adjustment or retire | quoted text | `“duplicate”` | `"duplicate"` |
| estimate | a value | before it | `≈120.00` | `~120.00` |
| `model`, `horizon` | an `anticipates` link | key words after the link | `⇢30 model:linear h:30d` | same |
| `batch` | a group of lines | proportion mark | `∷b17` | `::b17` |

### 3.4 Absence: one family, inside the slot

In the extended header, absence codes replace the value in its slot. Code 0 (present) draws the value: zero is unmarked.

| Code | Meaning | Glyph | Changed from Clay? |
|---|---|---|---|
| 1 | not yet | `…` | no |
| 2 | unknown | `?` | no |
| 3 | withheld | `▣` | yes: `■` was too close to `∎` |
| 4 | not applicable | `—` | no |
| 5 | refused | `✕` | no |
| 6 | ambiguous | `∨` | round 8 already changed it from `~` |
| 7 | reserved (refused on read) | `⊘` | no |

The codes aren't built from bits, so these glyphs can't be compositional. That is said so it isn't mistaken for a gap.

### 3.5 Time, who, and line class

| Field | Glyph | Example | Note |
|---|---|---|---|
| time delta | plain number with `+` | `+4000` | magnitude, not bits: no symbol needed |
| `rec` | `⊛` before the name: the line's seal | `⊛actor:owner` | the cylinder seal of the party recording |
| `for` | after `rec`, with `▸` | `⊛actor:owner▸actor:bot` | acting on behalf of |
| GENESIS | `⌐` in the margin | | the Laws of Form cross: the first mark |
| time anchor | `═` in the margin | | a framing line, not an entry |

### 3.6 Margins: the kernel's verdict and the item's state now

The **left margin** is the kernel's: `│` accepted · `╳` refused, followed by the code (`╳302`). The **right margin** is derived state, which can change as later lines arrive:

| State | Mark | Becomes |
|---|---|---|
| pending, open | `◇` | `◆` when settled (the diamond filled: possibility made fact), `⊗` when retired |
| in progress (begin) | `⌜` | `⌜⌟` when its end arrives |
| undone by a later line | `↶n` | names the line that undid it |

---

## 4. A worked fragment

Nine lines from one log, generated by script. Set A and Set B header columns, the XOR cells and the link checks were all computed, not written by hand. Bodies are abbreviated.

```
│ 41 +60   ⌜⟨→⟩⌟  ⡆⡾ DEBITED   ⟦ outside:EUR → book:ops  500.00 EUR  ⟨bank-feed⟩ ⟧
│ 42 +2    ⌜→⌟    ⠆⡾ SEND      ⟦ outside:EUR → book:ops  500.00 EUR  ⇜41⡀ ⟧         ⊛actor:owner
│ 43 +4000 ⌜◇→⌟   ⠖⡾ HOLD      ⟦ book:ops → book:acme  120.00 EUR ⟧                 ⊛actor:owner   ◆
│ 44 +900  ⌜→⌟    ⠆⡾ SEND      ⟦ book:ops → book:acme  120.00 EUR  ↶43⠐ ⟧            ⊛actor:owner   ↶45
│ 45 +30   ⌜↛⌟    ⠇⡾ REVERSE   ⟦ book:ops → book:acme  120.00 EUR  ↶44⠁ “duplicate” ⟧ ⊛actor:owner
│ 46 +10   ⌜⊢†⌟   ⠌⣼ GRANT     ⟦ actor:bot† ⊢ ops:dispatch  [12-01‥12-31) ×1  m:▣ ⟧  ⊛actor:owner
│ 47 +5    ⌜∎→⌟   ⠦⡾ DISPATCH  ⟦ book:plant → site:b  40 ∎kWh  ⊣46⠪ ⟧                 ⊛actor:bot
│ 48 +20   ⌜∎◇→⌟  ⠶⡾ RESERVE   ⟦ book:plant → site:c  60 ∎kWh ⟧                       ⊛actor:bot     ⊗
│ 49 +7200 ⌜∎◇→⌟  ⠶⡠ RESERVE   ⟦ ⊗48⠀ “timeout” ⟧                                     ⊛actor:bot
```

What the fragment shows:

- **42 cites 41 with `⡀`.** 6 XOR 70 = 64: only F differs, as the `records` contract requires. Agreement: 41 has `⟨ ⟩` in its header and `⟨bank-feed⟩` in its body; 42 has neither.
- **44 cites 43 with `⠐`.** 6 XOR 22 = 16: settle. 43's right margin shows `◆`.
- **45 cites 44 with `⠁`.** 7 XOR 6 = 1: undo. The struck `↛` and the dot-1 cell say the same thing twice, in two views.
- **47 cites 46 with `⠪`.** 38 XOR 12 = 42 = S + O + R. R differs, which `under` allows. O differs because the grant was to another party (`actor:bot†`) and the bot now acts as itself. That is Hohfeld's correlative, the split tally, visible as dot 4 in the cell.
- **49 retires 48 with `⠀`.** Same position, so a blank cell. 48's margin shows `⊗`.
- **46's measure is `▣`:** withheld, known to the granter and not in the record. The absence code lives in the extended header, so byte 2 sets dot 8 and drops the m role: `⣼`, compact text `may+oth i sok- d10`.
- **49 restates no slots**, so its byte 2 has no role dots: `⡠`.
- The specimen (`specimen/symbol-layer-specimen.md`) adds a line 50 that carries a source without the reported bit, refused with 500: agreement made visible.

---

## 5. Decisions

*Round 12: all seven accepted by the owner, 2026-12-01. Applied to `glyph-primitives.md` and `glyph-sets.md` (a note at the top of each keeps the earlier forms). Specimen: `specimen/symbol-layer-specimen.html`.*

| # | Decision | Accepted |
|---|---|---|
| 1 | Adopt the six principles of §2 as the rules for every view pack? | yes; they make the layer computed, not chosen |
| 2 | Replace `▪` with `∎` in Set A (the emoji finding, §1.4)? | yes; needed regardless of the rest |
| 3 | Replace `⤺` with `↶` for continuation links? | yes; coverage |
| 4 | The XOR cell on every link, in every view, including Set A? | yes; it is the one place Set B helps the text views |
| 5 | Withheld becomes `▣`? | yes |
| 6 | Drop the family badges `● ◆ ▲ ➤`? | yes: `➤` is a dingbat, the operators already carry the relation, and `◆` is needed for "settled" |
| 7 | Margins as defined in §3.6? | proposal only; depends on the reader's UI |

## 6. Next steps

1. ~~A specimen page showing §4 in all views~~ Done, round 12: `specimen/symbol-layer-specimen.html` with `.md` and `.pdf`.
2. Add the full symbol set to the font-coverage report from the Braille hand-off. Test terminals as well as fonts, and check the Emoji property mechanically on every release of the pack.
3. Conformance vectors for the view pack: expected renderings of §4's lines, so a reader's pack can be tested like any output (`glyph-sets.md` §4).
4. The kernel activation window (design note §21) can use the same events: a link check is the XOR cell appearing; a settle is `◇` filling to `◆`.

## 6. Root and refusal display

- **Root position zero.** The position cell is U+2800, a Braille pattern
  with zero raised dots. Draw a thin outline around the cell at position
  zero and give it an accessible label. The outline is part of the display.
  The encoded cell remains U+2800. Framing lines have no position cell.
- **Refused lines.** Keep the refusal mark and the kernel's diagnostic code
  in the margin, with the reason written next to the line. Code 500 means
  the stored and derived bits disagree. Code 602 means a citation tries
  to use evidence already consumed by an earlier line. The specimen shows
  the fields involved or identifies the evidence and consuming line.
- The [editable 128-position verb table](https://github.com/babbworks/stream/blob/main/labs/2026-11-30-primitives-verbs-lineage-muse/artifacts/verb-table-0-127.html)
  records an earlier complete naming pass. The glyph sheets show the
  positional encoding and use illustrative labels.
