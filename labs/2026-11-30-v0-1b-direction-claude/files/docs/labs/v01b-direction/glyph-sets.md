# STREAM v0.1b: glyph sets for the 128, and the text headers

**Lab:** `2026-11-30-v0-1b-direction-claude` · **Round:** 9 · **Date:** 2026-12-01 · **Status:** proposal. Glyph sets and text headers are **views held by readers**, never part of the kernel or the stored form (T1). Builds on `glyph-primitives.md` (round 8).

> *Round 12 (owner decision, 2026-12-01; `symbol-layer.md` §5):* the resource mark `▪` (U+25AA, which has the Unicode Emoji property) is replaced by `∎` (U+220E) throughout; the continuation link `⤺` (Noto Sans Math only) by `↶` (U+21B6); withheld `■` by `▣` (U+25A3). The family badges `● ◆ ▲ ➤` are dropped. Earlier forms are kept in this note and in git history.

---

## 1. Bullae and tokens: what they did, and what STREAM already shares

In the Near East, from the ninth millennium BCE, small clay **tokens** stood for goods: their shape said *what* (a measure of grain, a jar of oil, an animal), and their number said *how many*, one token per unit. Around 3500 BCE, in places such as Uruk and Susa, tokens for a transaction were sealed inside a hollow clay ball, a **bulla**, and the parties rolled their **cylinder seals** over its surface. Often the tokens were also **pressed into the outside** before it dried, so the contents could be read without breaking it open. When the goods arrived, the bulla could be **broken** and the tokens counted against the delivery. The impressions on the outside, freed from the tokens inside, became the first numerical tablets, and around 3100 BCE number signs were written separately from the signs for goods. (This account follows Denise Schmandt-Besserat's token theory. It is widely cited, though some of its details are debated.)

STREAM already has most of this structure, without having set out to copy it:

| Bulla practice | STREAM | Status |
|---|---|---|
| a bulla holds one transaction | a line holds one entry; `⟦ … ⟧` is its envelope in glyph views | already shared |
| the outside is impressed with the contents, readable without opening | the **header** can be filtered without reading the body ("skip the payload unread", v0.1 draft §1) | already shared, and the reason the header exists |
| token shape = kind of good | the **unit or kind** in the kind slot (`EUR`, `kg`), born at first mention | already shared |
| one token per unit; later, number apart from kind | **quantity** in the measure slot, separate from the unit | already shared (the abstraction of number is built in) |
| cylinder seals of the parties | `rec`, `for`, signatures; authority traced to roots | already shared |
| goods in transit with a sealed bulla | a **hold** or an **actuation**: committed, not yet complete | already shared (M = 1, phase begin) |
| breaking the bulla to check the delivery | **settling** a pending item, or **recording** an observation against what was declared | already shared (σ; `records` evidence links) |
| tokens strung together or kept in a container | **membership** (`in`) | already shared |

So the inspiration is mostly confirmed rather than imported. Two things are worth taking deliberately:

1. **Impressions in a surface.** A token pressed into clay leaves a mark where it was, and nothing where it wasn't. That is the principle STREAM's glyphs already follow: a 1 bit leaves a mark, a 0 bit leaves the surface untouched. Set B below takes it literally.
2. **The outside describes the inside.** Every glyph view should be readable on its own, the way an impressed bulla was, without decoding the body.

What isn't worth forcing: commodity pictographs. In STREAM, kinds are born from use and named by people, so drawing them is a reader's or a pack's choice, not part of the position.

---

## 2. Set A: combinatory (math operators plus marks)

This is round 8's set, unchanged: an operator for the relation (`∈ ≡ ⊢ →`), struck for undo, and one mark per other 1 bit (`⟨ ⟩` reported, `∎` resource, `◇` pending, `†` another's), with phase corners `⌜ ⌟`. It is the set for **reading and teaching**: each mark says what it means, and the three moves are visible edits. Variable width (1 to 6 characters).

---

## 3. Set B: impressions (one character per position)

### 3.1 The idea

Unicode's Braille Patterns block (U+2800–U+28FF) has **256 characters, one for every 8-bit value**: character U+2800 + n shows dot k raised exactly when bit k−1 of n is 1. A byte *is* a cell. So:

> **The glyph for position c is the character U+2800 + c.** Position 0 is the blank cell `⠀`: the untouched surface. Every 1 bit is a raised dot: an impression.

| Dots | Bit | Meaning |
|---|---|---|
| dot 1 (top left) | D | undo |
| dot 2 | R low bit | relation |
| dot 3 | R high bit | relation |
| dot 7 (bottom left) | F | reported |
| dot 4 (top right) | O | another's |
| dot 5 | M | pending |
| dot 6 | S | resource |
| dot 8 (bottom right) | the header's change flag | — |

```
 D  ·  · O            relation in the left column: in = no dots, is = dot 2,
 r0 ·  · M            may = dot 3, to = dots 2 and 3; D above them.
 r1 ·  · S            context in the right column: O, M, S.
 F  ·  · change       F and the change flag on the bottom row.
```

### 3.2 Why this set

- **No mapping table.** The glyph is the byte. Any reader can draw it with one addition; any person can read it once they know where each dot sits.
- **It follows the standard exactly.** Zero is unmarked (the blank cell); the number of dots equals the number of 1 bits.
- **The laws are dot toggles.** Undo toggles dot 1; the other side toggles dot 4; settling removes dot 5. A legal continuation differs from its target only in dots 1, 4 and 5.
- **The whole two-byte header is two cells.** Byte 1 (change + c) and byte 2 (extended + phase + roles + estimate) are each one Braille character, and every byte value is printable. That answers the printability question for the two-byte form (design note §15 Q12) without control characters.
- **Font coverage is good:** the block is in DejaVu Sans, Noto Sans Symbols 2, and the system fonts of the major platforms.
- **It is literally impressions:** dots pressed into a surface, the way tokens were pressed into a bulla.

**Example:** a hold (c = 22), instant, all four roles present, no estimate:

```
byte 1 = 0x16 → ⠖        byte 2 = 0x7E → ⡾        header cells: ⠖⡾
```

A send is `⠆`, and its reverse is `⠇`: one more dot.

### 3.3 A caution

These cells are also the characters of Braille, the writing system. A person reading with a refreshable Braille display will feel the dots, which here are exactly the bits, so the information survives; but a Braille reader may at first take them for letters (⠁ is "a"). Readers that show Set B should give a text equivalent (§6) alongside, for screen readers and for anyone the cells could mislead.

### 3.4 Family badges (dropped, round 12)

*Dropped by the owner in round 12: the operators already carry the relation, `➤` is a dingbat, and `◆` now marks a settled item (`symbol-layer.md` §3.6). The earlier proposal is kept below.*

For warmth in interfaces, a reader may prefix a small **token-shape badge** for the relation, after the plain tokens: `●` in (a sphere: enclosure), `◆` is (a disc on edge: a fixed value), `▲` may (a tetrahedron: pointing to authority), `➤` to (a cone: direction). Badges carry no information the cell doesn't already have; they are decoration a reader may use.

---

## 4. Where glyph sets live

- **In readers, as view packs.** A view pack holds: Set A's rules and fallbacks, Set B's dot layout (fixed by the arithmetic), and the text forms (§6). It has its own hash and version.
- **Never in the kernel.** The kernel's identity doesn't change when a glyph does.
- **Injected after the kernel build:** a reader build bundles the view pack it ships with. A log may *name* a preferred view pack or label pack (in GENESIS or by BIND), as information only: it changes nothing that is checked.
- **Tested like any output:** conformance vectors carry expected renderings for the view pack version under test.

---

## 5. Label packs: decision for this round

A label pack gives the words; a view pack gives the marks. A label pack holds:

1. **Eight roots** for its language: enter, exit, assert, withdraw, allow, revoke, transfer, reverse.
2. **Inflection templates**, one per category, with word order for the language: evidentiality (F: "reported"), register (S: "physical"), mood (M: "pending"), person (O: "· another's"), aspect (phase: "started", "completed", "reading").
3. **Idioms** (optional): familiar names for particular positions or (position, phase) forms, such as SEND, HOLD, COLLECT, GRANT. The fresh 128 table is the first idiom set; ZAKO's phase-variant verbs go here as (position, phase) idioms.

**Resolution order** when a reader names a line: an idiom for (c, phase), else an idiom for c, else the regular reading from root and inflections. Every position always has a name. Packs are hashed and versioned like view packs, and held by readers.

---

## 6. Text headers: compact and complete

Both are plain ASCII, printable, and round-trip exactly to the 28 header bits (plus the extended fields when present). They join T1 (stored), T2 (Crockford), T3 (hex) and the glyph sets as views.

### 6.1 Compact (T4c)

```
<rel>[!][+rep][+res][+pend][+oth] <phase> <roles> [~] d<delta> [*]
```

| Part | Values |
|---|---|
| rel | `in`, `is`, `may`, `to`; `!` = undo |
| marks | `+rep` (F), `+res` (S), `+pend` (M), `+oth` (O), in that order, only when 1 |
| phase | `i` instant, `b` begin, `e` end, `s` sample |
| roles | four characters for subject, object, kind, measure: the letter when present, `-` when absent |
| `~` | estimate |
| `d` | time delta |
| `*` | change flag |

Examples: a hold `to+pend i sokm d4000` · a send `to i sokm d12` · its reverse `to! i sokm d3` · a reported meter reading `to+rep+res s so-m ~ d60`.

### 6.2 Complete (T4f)

Every field named, one `key=value` per field, in fixed order, including the extended header:

```
v=0.1b c=22 F=0 S=0 M=1 O=0 R=to D=0 phase=instant roles=s,o,k,m est=0 chg=0 ext=0 delta=4000
```

With the extended header, absence codes and the index follow: `… ext=1 absent=s:0,o:0,k:0,m:2 index=0 check=x7`.

### 6.3 One line in every view

A hold of 120 EUR from book:ops to book:acme, instant, delta 4000:

| View | Header |
|---|---|
| T1 (stored) | 5 characters of the 64-symbol alphabet |
| T2 | 6 Crockford characters plus a check |
| T3 | `16·7E·0FA0` |
| T4c | `to+pend i sokm d4000` |
| T4f | `v=0.1b c=22 F=0 S=0 M=1 O=0 R=to D=0 phase=instant roles=s,o,k,m est=0 chg=0 ext=0 delta=4000` |
| Set A | `⌜◇→⌟ HOLD` |
| Set B | `⠖⡾` |

---

## 7. Open questions

1. Adopt Set B (impressions) as the single-character set?
2. ~~Keep the family badges as optional decoration, or leave them out?~~ Dropped (owner, round 12).
3. Is the compact text form's order (relation, marks, phase, roles, estimate, delta, change) the right one?

---

## Appendix: the 128 in Set A, Set B and compact text

Set B shows the position cell only (byte 1 with the change flag off). Phase, roles and the rest are in byte 2.

| c | Set A (combinatory) | Set B (impression) | Compact text | Reading | Idiom |
|---|---|---|---|---|---|
| 0 | `∈` | ⠀ (blank) | `in` | enter | JOIN |
| 1 | `∉` | ⠁ | `in!` | exit | LEAVE |
| 2 | `≡` | ⠂ | `is` | assert | DECLARE |
| 3 | `≢` | ⠃ | `is!` | withdraw | WITHDRAW |
| 4 | `⊢` | ⠄ | `may` | allow | ASSUME |
| 5 | `⊬` | ⠅ | `may!` | revoke | RENOUNCE |
| 6 | `→` | ⠆ | `to` | transfer | SEND |
| 7 | `↛` | ⠇ | `to!` | reverse | REVERSE |
| 8 | `∈†` | ⠈ | `in+oth` | enter · another's | ADMIT |
| 9 | `∉†` | ⠉ | `in!+oth` | exit · another's | EXPEL |
| 10 | `≡†` | ⠊ | `is+oth` | assert · another's | ATTEST |
| 11 | `≢†` | ⠋ | `is!+oth` | withdraw · another's | DISPUTE |
| 12 | `⊢†` | ⠌ | `may+oth` | allow · another's | GRANT |
| 13 | `⊬†` | ⠍ | `may!+oth` | revoke · another's | REVOKE |
| 14 | `→†` | ⠎ | `to+oth` | transfer · another's | COLLECT |
| 15 | `↛†` | ⠏ | `to!+oth` | reverse · another's | REFUND |
| 16 | `◇∈` | ⠐ | `in+pend` | pending enter | APPLY |
| 17 | `◇∉` | ⠑ | `in!+pend` | pending exit | NOTICE |
| 18 | `◇≡` | ⠒ | `is+pend` | pending assert | PROPOSE |
| 19 | `◇≢` | ⠓ | `is!+pend` | pending withdraw | DEPRECATE |
| 20 | `◇⊢` | ⠔ | `may+pend` | pending allow | REQUEST |
| 21 | `◇⊬` | ⠕ | `may!+pend` | pending revoke | RESIGN |
| 22 | `◇→` | ⠖ | `to+pend` | pending transfer | HOLD |
| 23 | `◇↛` | ⠗ | `to!+pend` | pending reverse | RECALL |
| 24 | `◇∈†` | ⠘ | `in+pend+oth` | pending enter · another's | INVITE |
| 25 | `◇∉†` | ⠙ | `in!+pend+oth` | pending exit · another's | WARN |
| 26 | `◇≡†` | ⠚ | `is+pend+oth` | pending assert · another's | ALLEGE |
| 27 | `◇≢†` | ⠛ | `is!+pend+oth` | pending withdraw · another's | CHALLENGE |
| 28 | `◇⊢†` | ⠜ | `may+pend+oth` | pending allow · another's | OFFER |
| 29 | `◇⊬†` | ⠝ | `may!+pend+oth` | pending revoke · another's | SUNSET |
| 30 | `◇→†` | ⠞ | `to+pend+oth` | pending transfer · another's | PREAUTHORISE |
| 31 | `◇↛†` | ⠟ | `to!+pend+oth` | pending reverse · another's | CREDIT-MEMO |
| 32 | `∎∈` | ⠠ | `in+res` | physical enter | START |
| 33 | `∎∉` | ⠡ | `in!+res` | physical exit | STOP |
| 34 | `∎≡` | ⠢ | `is+res` | physical assert | SET |
| 35 | `∎≢` | ⠣ | `is!+res` | physical withdraw | UNSET |
| 36 | `∎⊢` | ⠤ | `may+res` | physical allow | ACQUIRE |
| 37 | `∎⊬` | ⠥ | `may!+res` | physical revoke | RELEASE |
| 38 | `∎→` | ⠦ | `to+res` | physical transfer | DISPATCH |
| 39 | `∎↛` | ⠧ | `to!+res` | physical reverse | RETRIEVE |
| 40 | `∎∈†` | ⠨ | `in+res+oth` | physical enter · another's | ATTACH |
| 41 | `∎∉†` | ⠩ | `in!+res+oth` | physical exit · another's | DETACH |
| 42 | `∎≡†` | ⠪ | `is+res+oth` | physical assert · another's | ASSIGN |
| 43 | `∎≢†` | ⠫ | `is!+res+oth` | physical withdraw · another's | UNASSIGN |
| 44 | `∎⊢†` | ⠬ | `may+res+oth` | physical allow · another's | LEASE |
| 45 | `∎⊬†` | ⠭ | `may!+res+oth` | physical revoke · another's | RECLAIM |
| 46 | `∎→†` | ⠮ | `to+res+oth` | physical transfer · another's | DRAW |
| 47 | `∎↛†` | ⠯ | `to!+res+oth` | physical reverse · another's | RETURN |
| 48 | `∎◇∈` | ⠰ | `in+res+pend` | physical pending enter | SCHEDULE |
| 49 | `∎◇∉` | ⠱ | `in!+res+pend` | physical pending exit | DRAIN |
| 50 | `∎◇≡` | ⠲ | `is+res+pend` | physical pending assert | STAGE |
| 51 | `∎◇≢` | ⠳ | `is!+res+pend` | physical pending withdraw | PHASE-OUT |
| 52 | `∎◇⊢` | ⠴ | `may+res+pend` | physical pending allow | ENQUEUE |
| 53 | `∎◇⊬` | ⠵ | `may!+res+pend` | physical pending revoke | YIELD |
| 54 | `∎◇→` | ⠶ | `to+res+pend` | physical pending transfer | RESERVE |
| 55 | `∎◇↛` | ⠷ | `to!+res+pend` | physical pending reverse | CALLBACK* |
| 56 | `∎◇∈†` | ⠸ | `in+res+pend+oth` | physical pending enter · another's | BOOK |
| 57 | `∎◇∉†` | ⠹ | `in!+res+pend+oth` | physical pending exit · another's | DETACH-NOTICE* |
| 58 | `∎◇≡†` | ⠺ | `is+res+pend+oth` | physical pending assert · another's | SPECIFY |
| 59 | `∎◇≢†` | ⠻ | `is!+res+pend+oth` | physical pending withdraw · another's | WAIVE |
| 60 | `∎◇⊢†` | ⠼ | `may+res+pend+oth` | physical pending allow · another's | ADVERTISE |
| 61 | `∎◇⊬†` | ⠽ | `may!+res+pend+oth` | physical pending revoke · another's | QUIT-NOTICE* |
| 62 | `∎◇→†` | ⠾ | `to+res+pend+oth` | physical pending transfer · another's | REQUISITION |
| 63 | `∎◇↛†` | ⠿ | `to!+res+pend+oth` | physical pending reverse · another's | RETURN-AUTH |
| 64 | `⟨∈⟩` | ⡀ | `in+rep` | reported enter | LISTED |
| 65 | `⟨∉⟩` | ⡁ | `in!+rep` | reported exit | DELISTED |
| 66 | `⟨≡⟩` | ⡂ | `is+rep` | reported assert | ASSERTED |
| 67 | `⟨≢⟩` | ⡃ | `is!+rep` | reported withdraw | RETRACTED |
| 68 | `⟨⊢⟩` | ⡄ | `may+rep` | reported allow | ISSUED |
| 69 | `⟨⊬⟩` | ⡅ | `may!+rep` | reported revoke | CANCELLED |
| 70 | `⟨→⟩` | ⡆ | `to+rep` | reported transfer | DEBITED |
| 71 | `⟨↛⟩` | ⡇ | `to!+rep` | reported reverse | REVERSED |
| 72 | `⟨∈†⟩` | ⡈ | `in+rep+oth` | reported enter · another's | DISCOVERED |
| 73 | `⟨∉†⟩` | ⡉ | `in!+rep+oth` | reported exit · another's | VANISHED |
| 74 | `⟨≡†⟩` | ⡊ | `is+rep+oth` | reported assert · another's | REPORTED |
| 75 | `⟨≢†⟩` | ⡋ | `is!+rep+oth` | reported withdraw · another's | RESCINDED |
| 76 | `⟨⊢†⟩` | ⡌ | `may+rep+oth` | reported allow · another's | RECOGNISED |
| 77 | `⟨⊬†⟩` | ⡍ | `may!+rep+oth` | reported revoke · another's | INVALIDATED |
| 78 | `⟨→†⟩` | ⡎ | `to+rep+oth` | reported transfer · another's | RECEIVED |
| 79 | `⟨↛†⟩` | ⡏ | `to!+rep+oth` | reported reverse · another's | CHARGEBACK |
| 80 | `⟨◇∈⟩` | ⡐ | `in+rep+pend` | reported pending enter | WAITLISTED |
| 81 | `⟨◇∉⟩` | ⡑ | `in!+rep+pend` | reported pending exit | LAPSING |
| 82 | `⟨◇≡⟩` | ⡒ | `is+rep+pend` | reported pending assert | PROVISIONAL |
| 83 | `⟨◇≢⟩` | ⡓ | `is!+rep+pend` | reported pending withdraw | UNDER-REVIEW |
| 84 | `⟨◇⊢⟩` | ⡔ | `may+rep+pend` | reported pending allow | SUBMITTED |
| 85 | `⟨◇⊬⟩` | ⡕ | `may!+rep+pend` | reported pending revoke | EXPIRING |
| 86 | `⟨◇→⟩` | ⡖ | `to+rep+pend` | reported pending transfer | PAYABLE |
| 87 | `⟨◇↛⟩` | ⡗ | `to!+rep+pend` | reported pending reverse | REFUND-DUE |
| 88 | `⟨◇∈†⟩` | ⡘ | `in+rep+pend+oth` | reported pending enter · another's | NOMINATED |
| 89 | `⟨◇∉†⟩` | ⡙ | `in!+rep+pend+oth` | reported pending exit · another's | DEPARTING |
| 90 | `⟨◇≡†⟩` | ⡚ | `is+rep+pend+oth` | reported pending assert · another's | FORECAST |
| 91 | `⟨◇≢†⟩` | ⡛ | `is!+rep+pend+oth` | reported pending withdraw · another's | ON-WATCH* |
| 92 | `⟨◇⊢†⟩` | ⡜ | `may+rep+pend+oth` | reported pending allow · another's | CREDENTIALING* |
| 93 | `⟨◇⊬†⟩` | ⡝ | `may!+rep+pend+oth` | reported pending revoke · another's | SUNSETTING* |
| 94 | `⟨◇→†⟩` | ⡞ | `to+rep+pend+oth` | reported pending transfer · another's | RECEIVABLE |
| 95 | `⟨◇↛†⟩` | ⡟ | `to!+rep+pend+oth` | reported pending reverse · another's | RETRIEVAL-REQUEST |
| 96 | `⟨∎∈⟩` | ⡠ | `in+rep+res` | reported physical enter | ARRIVED |
| 97 | `⟨∎∉⟩` | ⡡ | `in!+rep+res` | reported physical exit | DEPARTED |
| 98 | `⟨∎≡⟩` | ⡢ | `is+rep+res` | reported physical assert | OBSERVED |
| 99 | `⟨∎≢⟩` | ⡣ | `is!+rep+res` | reported physical withdraw | CLEARED |
| 100 | `⟨∎⊢⟩` | ⡤ | `may+rep+res` | reported physical allow | UNLOCKED |
| 101 | `⟨∎⊬⟩` | ⡥ | `may!+rep+res` | reported physical revoke | LOCKED |
| 102 | `⟨∎→⟩` | ⡦ | `to+rep+res` | reported physical transfer | CONSUMED |
| 103 | `⟨∎↛⟩` | ⡧ | `to!+rep+res` | reported physical reverse | BACKFLOW* |
| 104 | `⟨∎∈†⟩` | ⡨ | `in+rep+res+oth` | reported physical enter · another's | DETECTED |
| 105 | `⟨∎∉†⟩` | ⡩ | `in!+rep+res+oth` | reported physical exit · another's | LOST |
| 106 | `⟨∎≡†⟩` | ⡪ | `is+rep+res+oth` | reported physical assert · another's | MEASURED |
| 107 | `⟨∎≢†⟩` | ⡫ | `is!+rep+res+oth` | reported physical withdraw · another's | DISCARDED |
| 108 | `⟨∎⊢†⟩` | ⡬ | `may+rep+res+oth` | reported physical allow · another's | PERMITTED |
| 109 | `⟨∎⊬†⟩` | ⡭ | `may!+rep+res+oth` | reported physical revoke · another's | BLOCKED |
| 110 | `⟨∎→†⟩` | ⡮ | `to+rep+res+oth` | reported physical transfer · another's | DELIVERED |
| 111 | `⟨∎↛†⟩` | ⡯ | `to!+rep+res+oth` | reported physical reverse · another's | REJECTED |
| 112 | `⟨∎◇∈⟩` | ⡰ | `in+rep+res+pend` | reported physical pending enter | INBOUND |
| 113 | `⟨∎◇∉⟩` | ⡱ | `in!+rep+res+pend` | reported physical pending exit | OUTBOUND |
| 114 | `⟨∎◇≡⟩` | ⡲ | `is+rep+res+pend` | reported physical pending assert | PREDICTED |
| 115 | `⟨∎◇≢⟩` | ⡳ | `is!+rep+res+pend` | reported physical pending withdraw | RECOVERING |
| 116 | `⟨∎◇⊢⟩` | ⡴ | `may+rep+res+pend` | reported physical pending allow | ACCESS-PENDING* |
| 117 | `⟨∎◇⊬⟩` | ⡵ | `may!+rep+res+pend` | reported physical pending revoke | LOCKOUT-PENDING* |
| 118 | `⟨∎◇→⟩` | ⡶ | `to+rep+res+pend` | reported physical pending transfer | PROJECTED |
| 119 | `⟨∎◇↛⟩` | ⡷ | `to!+rep+res+pend` | reported physical pending reverse | PROJECTED-RETURN* |
| 120 | `⟨∎◇∈†⟩` | ⡸ | `in+rep+res+pend+oth` | reported physical pending enter · another's | APPROACHING |
| 121 | `⟨∎◇∉†⟩` | ⡹ | `in!+rep+res+pend+oth` | reported physical pending exit · another's | LEAVING |
| 122 | `⟨∎◇≡†⟩` | ⡺ | `is+rep+res+pend+oth` | reported physical pending assert · another's | ESTIMATED |
| 123 | `⟨∎◇≢†⟩` | ⡻ | `is!+rep+res+pend+oth` | reported physical pending withdraw · another's | REVISION-DUE* |
| 124 | `⟨∎◇⊢†⟩` | ⡼ | `may+rep+res+pend+oth` | reported physical pending allow · another's | ACCESS-REQUESTED* |
| 125 | `⟨∎◇⊬†⟩` | ⡽ | `may!+rep+res+pend+oth` | reported physical pending revoke · another's | ACCESS-ENDING* |
| 126 | `⟨∎◇→†⟩` | ⡾ | `to+rep+res+pend+oth` | reported physical pending transfer · another's | ADVISED |
| 127 | `⟨∎◇↛†⟩` | ⡿ | `to!+rep+res+pend+oth` | reported physical pending reverse · another's | RETURN-ADVISED |
