# STREAM v0.1b: the symbol layer, one log in every view

**Lab:** `2026-11-30-v0-1b-direction-claude` · **Round:** 12 · **Date:** 2026-12-01 · Specimen for `symbol-layer.md`, whose seven decisions the owner accepted on 2026-12-01. Generated from the same data as `symbol-layer-specimen.html` and `.pdf`: every cell, link check and agreement check below was computed by the page, not written by hand.

Ten lines from one log. Each line shows its header in Set A, Set B and compact text, then its body inside the envelope `⟦ ⟧`. Agreement: F, S and O each appear in the header and on the body field they are derived from (the source `⟨…⟩`, the kind `∎…`, the subject `…†`). Line 50 carries a source but its header doesn't say reported, so the reader refuses it with 500.

## The log

| | line | Δ | Set A | Set B | compact text | idiom | body | seal | state now |
|---|---|---|---|---|---|---|---|---|---|
| │ | 41 | +60 | `⌜⟨→⟩⌟` | ⡆⡾ | `to+rep i sokm d60` | DEBITED | ⟦ outside:EUR → book:ops  500.00 EUR  ⟨bank-feed⟩ ⟧ | ⊛actor:owner | ⇜42 |
| │ | 42 | +2 | `⌜→⌟` | ⠆⡾ | `to i sokm d2` | SEND | ⟦ outside:EUR → book:ops  500.00 EUR  ⇜41⡀ ⟧ | ⊛actor:owner |  |
| │ | 43 | +4000 | `⌜◇→⌟` | ⠖⡾ | `to+pend i sokm d4000` | HOLD | ⟦ book:ops → book:acme  120.00 EUR ⟧ | ⊛actor:owner | ◆ |
| │ | 44 | +900 | `⌜→⌟` | ⠆⡾ | `to i sokm d900` | SEND | ⟦ book:ops → book:acme  120.00 EUR  ↶43⠐ ⟧ | ⊛actor:owner | ↶45 |
| │ | 45 | +30 | `⌜↛⌟` | ⠇⡾ | `to! i sokm d30` | REVERSE | ⟦ book:ops → book:acme  120.00 EUR  ↶44⠁  “duplicate” ⟧ | ⊛actor:owner |  |
| │ | 46 | +10 | `⌜⊢†⌟` | ⠌⣼ | `may+oth i sok- d10` | GRANT | ⟦ actor:bot† ⊢ ops:dispatch  [12-01‥12-31)  ×1  m:▣ ⟧ | ⊛actor:owner |  |
| │ | 47 | +5 | `⌜∎→⌟` | ⠦⡾ | `to+res i sokm d5` | DISPATCH | ⟦ book:plant → site:b  40 ∎kWh  ⊣46⠪ ⟧ | ⊛actor:bot |  |
| │ | 48 | +20 | `⌜∎◇→⌟` | ⠶⡾ | `to+res+pend i sokm d20` | RESERVE | ⟦ book:plant → site:c  60 ∎kWh ⟧ | ⊛actor:bot | ⊗ |
| │ | 49 | +7200 | `⌜∎◇→⌟` | ⠶⡠ | `to+res+pend i ---- d7200` | RESERVE | ⟦ ⊗48⠀  “timeout” ⟧ | ⊛actor:bot |  |
| ╳500 | 50 | +3 | `⌜→⌟` | ⠆⡾ | `to i sokm d3` | SEND | ⟦ outside:EUR → book:ops  500.00 EUR  ⟨bank-feed⟩ ⟧ (derived F = 1, stored 0) | ⊛actor:owner |  |

## Links

| link | cited c | citing c | XOR | cell | bits | contract | holds |
|---|---|---|---|---|---|---|---|
| 42 records 41 | 70 | 6 | 64 | ⇜41⡀ | F | dot 7 must flip from reported to enacted; R and S stay | yes |
| 44 cites 43 | 22 | 6 | 16 | ↶43⠐ | M | only dots 1, 4, 5 (D, O, M) may differ | yes |
| 45 cites 44 | 6 | 7 | 1 | ↶44⠁ | D | only dots 1, 4, 5 (D, O, M) may differ | yes |
| 47 under 46 | 12 | 38 | 42 | ⊣46⠪ | S + O + R | cites a may line; R may differ | yes |
| 49 retire 48 | 54 | 54 | 0 | ⊗48⠀ | none | same position as the pending item it closes | yes |

## Inventory

### Relations and marks

Mathematical Operators. One operator per relation; one mark per 1 bit.

| glyph | code point | meaning | ASCII |
|---|---|---|---|
| ∈ | U+2208 | in: enclose | `in` |
| ≡ | U+2261 | is: call | `is` |
| ⊢ | U+22A2 | may: self-apply | `may` |
| → | U+2192 | to: cross | `to` |
| ∉ ≢ ⊬ ↛ |  | D, undo: the operator struck | `!` |
| † | U+2020 | O, another’s | `'` |
| ◇ | U+25C7 | M, pending | `~p:` |
| ∎ | U+220E | S, resource | `*` |
| ⟨ ⟩ | U+27E8 | F, reported; also around the source | `<obs …>` |

### Phase and envelope

Corners and brackets.

| glyph | code point | meaning | ASCII |
|---|---|---|---|
| ⌜ | U+231C | opens (begin) | `[` |
| ⌟ | U+231F | closes (end) | `]` |
| ⌜ ⌟ |  | both: instant | `[ ]` |
| ∶ | U+2236 | neither: sample | `:` |
| ⟦ ⟧ | U+27E6 | one whole line: the bulla | `[[ ]]` |

### Links

Arrows. Each link carries the XOR cell of the two positions.

| glyph | code point | meaning | ASCII |
|---|---|---|---|
| ↶ | U+21B6 | continuation (cites) | `^` |
| ⇜ | U+21DC | evidence: records | `<~` |
| ⇝ | U+21DD | evidence: actuates | `~>` |
| ⇢ | U+21E2 | evidence: anticipates | `->>` |
| ⊣ | U+22A3 | evidence: under (a grant) | `-|` |
| ⊗ | U+2297 | retire a pending item | `(x)` |

### Absence

Geometric shapes and punctuation, in place of the value. Code 0, present, draws the value.

| glyph | code point | meaning | ASCII |
|---|---|---|---|
| … | U+2026 | 1 not yet | `...` |
| ? | U+003F | 2 unknown | `?` |
| ▣ | U+25A3 | 3 withheld | `[#]` |
| — | U+2014 | 4 not applicable | `--` |
| ✕ | U+2715 | 5 refused | `x` |
| ∨ | U+2228 | 6 ambiguous | `v` |
| ⊘ | U+2298 | 7 reserved: refused on read | `(/)` |

### Qualifiers

Placed with the relation or link they belong to.

| glyph | code point | meaning | ASCII |
|---|---|---|---|
| [ ‥ ) | U+2025 | valid: a half-open interval on a may line | `[a..b)` |
| × | U+00D7 | uses | `x1` |
| ✓ ✗ | U+2713 | outcome on an end | `ok fail` |
| ≈ | U+2248 | estimate | `~` |
| ≠ | U+2260 | adjust on a records link | `!=` |
| ∷ | U+2237 | batch | `::` |
| “ ” | U+201C | reason | `" "` |

### Who, line class, margins

Seal and box drawing.

| glyph | code point | meaning | ASCII |
|---|---|---|---|
| ⊛ | U+229B | rec: the seal of the recording party | `@` |
| ▸ | U+25B8 | for: acting on behalf of | `>` |
| ⌐ | U+2310 | GENESIS, the first mark | `-|` |
| ═ | U+2550 | time anchor (framing line) | `==` |
| │ | U+2502 | accepted | `|` |
| ╳ | U+2573 | refused, with its code | `X` |
| ◇ ◆ | U+25C6 | pending open · settled | `<> <#>` |
| ⌜ ⌜⌟ |  | in progress · ended | `[ []` |

### The eight continuation cells

| cell | XOR | meaning |
|---|---|---|
| ⠀ | 0 | same position: an end citing its begin |
| ⠁ | 1 | undo |
| ⠈ | 8 | other side |
| ⠐ | 16 | settle |
| ⠉ | 9 | undo, other side |
| ⠑ | 17 | undo and settle |
| ⠘ | 24 | settled by the other side |
| ⠙ | 25 | all three |

### Line 43 in full text (T4f)

```
v=0.1b c=22 F=0 S=0 M=1 O=0 R=to D=0 phase=instant roles=s,o,k,m est=0 chg=0 ext=0 delta=4000
```
