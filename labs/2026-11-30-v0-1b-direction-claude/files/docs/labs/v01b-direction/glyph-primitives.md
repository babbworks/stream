# STREAM v0.1b: glyph primitives and the 128 as one system

**Lab:** `2026-11-30-v0-1b-direction-claude` · **Round:** 8 · **Date:** 2026-12-01 · **Status:** proposal. A view of the kernel, never the stored form (T1 stays canonical, design note §1.4). Every glyph choice is marked CHOICE where it isn't forced.

**Input:** `inputs/stream-in-clay-v2.html` (Muse, 2026-11-30) and its v1 system. This document rethinks the primitives from the kernel's mathematics instead of extending Clay's set; `inputs/README.md` lists where Clay v2 conflicts with rounds 1–7.

> *Round 12 (owner decision, 2026-12-01; `symbol-layer.md` §5):* the resource mark `▪` (U+25AA, which has the Unicode Emoji property) is replaced by `∎` (U+220E) throughout; the continuation link `⤺` (Noto Sans Math only) by `↶` (U+21B6); withheld `■` by `▣` (U+25A3). The family badges `● ◆ ▲ ➤` are dropped. Earlier forms are kept in this note and in git history.

---

## 1. What is actually primitive in v0.1b

Listing what the kernel has, not what a record displays:

| Primitive | What it is in the kernel | Kind of thing |
|---|---|---|
| the mark | GENESIS draws the log's boundary; everything outside is `outside` | the first distinction |
| the unmarked | the zero of every bit; the empty state S₀; ⊥ | the ground |
| four operations | enclose (in), call (is), self-apply (may), cross (to) | a choice of 4 (R) |
| five binary marks | F, S, M, O, D: each 0 or 1 | yes/no distinctions |
| phase | (opens, closes) | two yes/no distinctions about time |
| three moves | μ (undo), ν (other side), σ (settle) | edits on the marks |
| two link families | continuation, evidence | pointing back |
| seven absences | not-yet, unknown, withheld, not-applicable, refused, ambiguous, reserved | typed missing |
| estimate | a value given with a qualification | a modifier on a value |
| order and time | position (next) and the declared clock | supplied |
| root | trust supplied at GENESIS | supplied |

Everything else in Clay v2 (books, balances, grant chains, seals, sequence) is **derived or framing**: worth showing, but not primitive.

## 2. The governing principle: zero is unmarked

In Laws of Form the unmarked state is the void, and a mark is a distinction drawn in it. Applied to the position:

> **A bit that is 0 draws nothing. A bit that is 1 adds exactly one mark.**

- c = 0 is the bare operator `∈`: frame, record, committed, self, enter.
- Every 1 bit adds one mark, so the number of marks equals the number of 1 bits among F, S, M, O, D. The glyph's visual weight is its distance from the plain act.
- The defaults the design already chose are all zeros: enacted, record, committed, self, establish. The ordinary line is the plain one; every departure is visible.

This also favours the phase renumbering (design note §15 Q10): with sample = 00, a reading is the bare operator, and begin, end and instant add corners. It doesn't force the decision; it shows what the numbering would buy.

## 3. The alphabet

The operators are real mathematical symbols whose ordinary meaning matches the operation. Marks are symbols whose mathematical meaning matches the bit.

### 3.1 The four operations (R)

| R | Operation | Glyph | Mathematical reading | ASCII fallback |
|---|---|---|---|---|
| in | enclose | `∈` | membership: x ∈ B | `in` |
| is | call | `≡` | identity, "is defined as" | `is` |
| may | self-apply | `⊢` | turnstile: "entitles", as "proves" in logic | `may` |
| to | cross | `→` | a map, a movement from one side to another | `to` |

### 3.2 The five marks

| Bit = 1 | Mark | Mathematical reading | Why this one | ASCII fallback |
|---|---|---|---|---|
| D (undo) | the operator **struck**: `∉ ≢ ⊬ ↛` | negation | Spencer-Brown's crossing is negation; striking twice restores (μμ = 1) | `!` prefix |
| O (other) | `†` after the operator | the adjoint, the "other side" of an operator | the adjoint is an involution, A†† = A, exactly like ν | `'` suffix |
| M (pending) | `◇` before | modal "possibly" | possible, not yet actual; settling erases it (σ) | `?` prefix (in absence slots `?` is "unknown", so ASCII renderers use `~p:` instead) |
| S (resource) | `∎` before | a filled block: occupies one place | a resource is in one place; a record is unfilled (unmarked) | `*` prefix |
| F (reported) | `⟨ ⟩` around | angle brackets: a measured quantity ⟨x⟩ | a report of what an outside source observed | `<obs …>` |

CHOICE: the operator glyphs and marks are chosen, not derived. What is forced is the *structure*: one operator per relation, one mark per 1 bit, nothing for 0.

### 3.3 Phase as corners

| (opens, closes) | Phase | Drawn | ASCII |
|---|---|---|---|
| (0, 0) | sample | `∶∈` (a ratio mark: a reading) | `:in` |
| (1, 0) | begin | `⌜∈` | `[in` |
| (0, 1) | end | `∈⌟` | `in]` |
| (1, 1) | instant | `⌜∈⌟` | `[in]` |

Begin and end, put together, draw instant: `⌜∈` + `∈⌟` = `⌜∈⌟`. The law begin ∨ end = instant is visible.

### 3.4 The moves as edits

| Move | Edit on the glyph | Law, as seen |
|---|---|---|
| μ (undo) | strike or unstrike the operator | `→` ↔ `↛`: twice returns |
| ν (other side) | add or remove `†` | `⊢` ↔ `⊢†`: twice returns |
| σ (settle) | erase `◇` | `◇→` → `→`: erasing twice = once |

So every continuation link is a visible edit of at most three marks. A legal citation is one whose glyphs differ only by strike, dagger or diamond.

### 3.5 Links, absence, estimate

| Thing | Glyph | Note |
|---|---|---|
| continuation link | `↶41` | curls back to line 41: the same act, continued |
| evidence link | `⇜41` | wavy back-arrow: a new act based on line 41; one per link, a kind letter may follow (`⇜r41` records) |
| not-yet | `…` | from Clay v2 |
| unknown | `?` | from Clay v2 |
| withheld | `▣` | **changed** from Clay's `■` (round 12): too close to the resource mark |
| not-applicable | `—` | from Clay v2 |
| refused | `✕` | from Clay v2 |
| ambiguous | `∨` | **changed** from Clay's `~`, which is the estimate marker; ∨ reads "one or the other" |
| reserved (refused on read) | `⊘` | from Clay v2 |
| estimate | `≈` before a value | approximately; the text form keeps `~` |
| the record's envelope | `⟦ … ⟧` | kept from Clay: the bulla holds one whole record |
| genesis, the first mark | `⌐` | the Laws of Form cross |

## 4. Comparison with Clay's glyphs

| Element | Clay v1/v2 | Proposed | Reason |
|---|---|---|---|
| in / is / may / to | `◯ ⊕ △ ▷` | `∈ ≡ ⊢ →` | each glyph reads as its operation in ordinary mathematics; `⊕` is XOR throughout our maths and would collide |
| F | `⟦ ⟧` / `⎊` | `⟨ ⟩` only when reported | zero draws nothing; `⟦ ⟧` is freed for the record envelope |
| S | `▱` / `⯀` | `∎` only for resource (round 12; was `∎`) | `⯀` has poor font coverage; zero draws nothing |
| M | `●` / `○` | `◇` only for pending | modal possibility; zero draws nothing |
| O | `⊙` / `⊸` | `†` only for other | adjoint is an involution like ν |
| D | `⤥` / `⤦` | strike the operator | negation is crossing; μμ = 1 is visible |
| phase | `· ⌜ ⌟ ∷` | corners as (opens, closes) | instant = both corners |
| ambiguous | `~` | `∨` | `~` is the estimate marker |
| crossings | one glyph per record | link arrows only where links exist | round 6 |

Clay draws a mark for both values of every bit (ten modifiers). This proposal draws marks only for 1s (five modifiers), so the plain line is plain.

## 5. The 128 as one inflected verb system

Looking at the whole table at once, the 128 positions behave like **one verb system with roots and inflections**, the way natural languages build verb forms:

| Part | Bits | Grammatical name | Values |
|---|---|---|---|
| **root** | R, D | the verb itself | 8 roots: enter, exit, assert, withdraw, allow, revoke, transfer, reverse |
| **evidentiality** | F | did the speaker do it, or report it? | enacted / reported |
| **register** | S | about records or about physical things | record / physical |
| **mood** | M | real or not yet real (irrealis) | committed / pending |
| **person** | O | one's own or another's | own / another's |
| **aspect** | phase | point, start, finish, reading | instant / begin / end / sample |

Evidentiality, irrealis mood and aspect are real grammatical categories: many languages (Turkish, Quechua, Tibetan) mark grammatically whether the speaker witnessed something or is reporting it. STREAM's F is that category, applied to records.

**What this changes:**

1. **Naming becomes 8 roots plus rules.** Every position has a regular reading built from its root and inflections ("pending transfer", "reported physical exit · another's"), computed, never missing.
2. **The fresh table's names become idioms:** familiar words for common inflections (SEND = transfer; HOLD = pending transfer; COLLECT = transfer · another's; DISPATCH = physical transfer). A label pack carries roots, inflection templates and optional idioms.
3. **The 13 weak cells stop being a problem.** They aren't missing verbs; they are rare inflections, and their regular reading always exists. An idiom can be added later or never.
4. **The glyph and the reading match one to one:** the glyph's marks are the inflections.

## 6. Densities

| Density | Example: a hold of 120 EUR by book:ops to book:acme |
|---|---|
| compact | `⌜◇→⌟ HOLD` |
| standard | `⟦⌜◇→⌟ HOLD · S:book:ops O:book:acme K:EUR M:120.00⟧` |
| audit | `⟦v0.1b ⌜◇→⌟ HOLD · S:book:ops O:book:acme K:EUR M:120.00 · rec:actor:owner · seg 3 #1042 · t 2026-12-01T10:00Z · ops: avail 380.00⟧` |
| a reported, adjusted reconciliation | `⟦⌜→⌟ SEND ⇜r41 · S:outside:EUR O:book:ops K:EUR M:500.00⟧` citing line 41, the reported statement line `⟦⌜⟨→⟩⌟ · S:outside:EUR O:book:ops K:EUR M:500.00 · src:bank-feed⟧` |

## 7. Font coverage and fallbacks

The operators, marks and corners (`∈ ∉ ≡ ≢ ⊢ ⊬ → ↛ ◇ † ∎ ⟨ ⟩ ⌜ ⌟ ∶ ↶ ⇜ ⌐`) are in common mathematical fonts (DejaVu, Noto Sans Math, STIX, Cambria Math). Clay v2 itself flags `⯀ ⬢ ⎊ ⦾ ◬` as poorly covered. Every glyph has an ASCII fallback (§3), so a renderer can always degrade without losing information. The rendering must be tested on the machines that will show it.

## 8. Flag: the kernel activation window (design later)

*Owner's intention, 2026-12-01. Recorded now so the kernel is built to allow it; designed after the kernel runs.*

A small window that shows the kernel's real work as it starts and reads its first lines, using these primitives: ethereal, simple, provocative. **Each kernel operation has one corresponding animation**, and the animation can **lead the pace**: the kernel takes its next step when the animation of the last one completes.

What the kernel must provide, starting with the first build:

1. **A trace of events:** every Stage 0 step (load the descriptor, hash K, build tables, check the bit laws, check the effect laws, set S₀, check the preamble) and every pipeline step per line (decode, resolve or birth, derive, links, each guard, effect, commit or refusal), each with its data.
2. **A step-by-step mode:** a runner that advances one event at a time when told to. Pacing changes **only timing, never results**: times come from lines and GENESIS, not the wall clock, so a paced run and an unpaced run reach the same state.
3. **One event vocabulary** shared by the trace, the `verbose-genesis` transcript (design note §11.1) and the window, so they can't drift apart.

Glyph material for the window comes from §3: the first mark `⌐` at GENESIS; operators appearing; marks added and erased as bits are derived; strikes, daggers and diamonds as links are checked; corners opening and closing; `⟨ ⟩` drawing in when a report arrives.

## 9. Open questions

1. Adopt the "zero is unmarked" principle and this alphabet as T5, replacing Clay's set?
2. The 8 root names (enter, exit, assert, withdraw, allow, revoke, transfer, reverse)?
3. Label packs as roots + inflection templates + optional idioms?
4. Does the renumbering of phase (Q10) become worth doing at the freeze, given §2?

## Appendix: all 128 positions

Glyphs omit phase (corners) and the record envelope. Idioms are from `verb-table-128-fresh.md`, with its weak-cell `*` marks.

| c | F S M O R D | Glyph | Reading (root + inflections) | Idiom (fresh table) |
|---|---|---|---|---|
| 0 | 0 0 0 0 in 0 | `∈` | enter | JOIN |
| 1 | 0 0 0 0 in 1 | `∉` | exit | LEAVE |
| 2 | 0 0 0 0 is 0 | `≡` | assert | DECLARE |
| 3 | 0 0 0 0 is 1 | `≢` | withdraw | WITHDRAW |
| 4 | 0 0 0 0 may 0 | `⊢` | allow | ASSUME |
| 5 | 0 0 0 0 may 1 | `⊬` | revoke | RENOUNCE |
| 6 | 0 0 0 0 to 0 | `→` | transfer | SEND |
| 7 | 0 0 0 0 to 1 | `↛` | reverse | REVERSE |
| 8 | 0 0 0 1 in 0 | `∈†` | enter · another's | ADMIT |
| 9 | 0 0 0 1 in 1 | `∉†` | exit · another's | EXPEL |
| 10 | 0 0 0 1 is 0 | `≡†` | assert · another's | ATTEST |
| 11 | 0 0 0 1 is 1 | `≢†` | withdraw · another's | DISPUTE |
| 12 | 0 0 0 1 may 0 | `⊢†` | allow · another's | GRANT |
| 13 | 0 0 0 1 may 1 | `⊬†` | revoke · another's | REVOKE |
| 14 | 0 0 0 1 to 0 | `→†` | transfer · another's | COLLECT |
| 15 | 0 0 0 1 to 1 | `↛†` | reverse · another's | REFUND |
| 16 | 0 0 1 0 in 0 | `◇∈` | pending enter | APPLY |
| 17 | 0 0 1 0 in 1 | `◇∉` | pending exit | NOTICE |
| 18 | 0 0 1 0 is 0 | `◇≡` | pending assert | PROPOSE |
| 19 | 0 0 1 0 is 1 | `◇≢` | pending withdraw | DEPRECATE |
| 20 | 0 0 1 0 may 0 | `◇⊢` | pending allow | REQUEST |
| 21 | 0 0 1 0 may 1 | `◇⊬` | pending revoke | RESIGN |
| 22 | 0 0 1 0 to 0 | `◇→` | pending transfer | HOLD |
| 23 | 0 0 1 0 to 1 | `◇↛` | pending reverse | RECALL |
| 24 | 0 0 1 1 in 0 | `◇∈†` | pending enter · another's | INVITE |
| 25 | 0 0 1 1 in 1 | `◇∉†` | pending exit · another's | WARN |
| 26 | 0 0 1 1 is 0 | `◇≡†` | pending assert · another's | ALLEGE |
| 27 | 0 0 1 1 is 1 | `◇≢†` | pending withdraw · another's | CHALLENGE |
| 28 | 0 0 1 1 may 0 | `◇⊢†` | pending allow · another's | OFFER |
| 29 | 0 0 1 1 may 1 | `◇⊬†` | pending revoke · another's | SUNSET |
| 30 | 0 0 1 1 to 0 | `◇→†` | pending transfer · another's | PREAUTHORISE |
| 31 | 0 0 1 1 to 1 | `◇↛†` | pending reverse · another's | CREDIT-MEMO |
| 32 | 0 1 0 0 in 0 | `∎∈` | physical enter | START |
| 33 | 0 1 0 0 in 1 | `∎∉` | physical exit | STOP |
| 34 | 0 1 0 0 is 0 | `∎≡` | physical assert | SET |
| 35 | 0 1 0 0 is 1 | `∎≢` | physical withdraw | UNSET |
| 36 | 0 1 0 0 may 0 | `∎⊢` | physical allow | ACQUIRE |
| 37 | 0 1 0 0 may 1 | `∎⊬` | physical revoke | RELEASE |
| 38 | 0 1 0 0 to 0 | `∎→` | physical transfer | DISPATCH |
| 39 | 0 1 0 0 to 1 | `∎↛` | physical reverse | RETRIEVE |
| 40 | 0 1 0 1 in 0 | `∎∈†` | physical enter · another's | ATTACH |
| 41 | 0 1 0 1 in 1 | `∎∉†` | physical exit · another's | DETACH |
| 42 | 0 1 0 1 is 0 | `∎≡†` | physical assert · another's | ASSIGN |
| 43 | 0 1 0 1 is 1 | `∎≢†` | physical withdraw · another's | UNASSIGN |
| 44 | 0 1 0 1 may 0 | `∎⊢†` | physical allow · another's | LEASE |
| 45 | 0 1 0 1 may 1 | `∎⊬†` | physical revoke · another's | RECLAIM |
| 46 | 0 1 0 1 to 0 | `∎→†` | physical transfer · another's | DRAW |
| 47 | 0 1 0 1 to 1 | `∎↛†` | physical reverse · another's | RETURN |
| 48 | 0 1 1 0 in 0 | `∎◇∈` | physical pending enter | SCHEDULE |
| 49 | 0 1 1 0 in 1 | `∎◇∉` | physical pending exit | DRAIN |
| 50 | 0 1 1 0 is 0 | `∎◇≡` | physical pending assert | STAGE |
| 51 | 0 1 1 0 is 1 | `∎◇≢` | physical pending withdraw | PHASE-OUT |
| 52 | 0 1 1 0 may 0 | `∎◇⊢` | physical pending allow | ENQUEUE |
| 53 | 0 1 1 0 may 1 | `∎◇⊬` | physical pending revoke | YIELD |
| 54 | 0 1 1 0 to 0 | `∎◇→` | physical pending transfer | RESERVE |
| 55 | 0 1 1 0 to 1 | `∎◇↛` | physical pending reverse | CALLBACK* |
| 56 | 0 1 1 1 in 0 | `∎◇∈†` | physical pending enter · another's | BOOK |
| 57 | 0 1 1 1 in 1 | `∎◇∉†` | physical pending exit · another's | DETACH-NOTICE* |
| 58 | 0 1 1 1 is 0 | `∎◇≡†` | physical pending assert · another's | SPECIFY |
| 59 | 0 1 1 1 is 1 | `∎◇≢†` | physical pending withdraw · another's | WAIVE |
| 60 | 0 1 1 1 may 0 | `∎◇⊢†` | physical pending allow · another's | ADVERTISE |
| 61 | 0 1 1 1 may 1 | `∎◇⊬†` | physical pending revoke · another's | QUIT-NOTICE* |
| 62 | 0 1 1 1 to 0 | `∎◇→†` | physical pending transfer · another's | REQUISITION |
| 63 | 0 1 1 1 to 1 | `∎◇↛†` | physical pending reverse · another's | RETURN-AUTH |
| 64 | 1 0 0 0 in 0 | `⟨∈⟩` | reported enter | LISTED |
| 65 | 1 0 0 0 in 1 | `⟨∉⟩` | reported exit | DELISTED |
| 66 | 1 0 0 0 is 0 | `⟨≡⟩` | reported assert | ASSERTED |
| 67 | 1 0 0 0 is 1 | `⟨≢⟩` | reported withdraw | RETRACTED |
| 68 | 1 0 0 0 may 0 | `⟨⊢⟩` | reported allow | ISSUED |
| 69 | 1 0 0 0 may 1 | `⟨⊬⟩` | reported revoke | CANCELLED |
| 70 | 1 0 0 0 to 0 | `⟨→⟩` | reported transfer | DEBITED |
| 71 | 1 0 0 0 to 1 | `⟨↛⟩` | reported reverse | REVERSED |
| 72 | 1 0 0 1 in 0 | `⟨∈†⟩` | reported enter · another's | DISCOVERED |
| 73 | 1 0 0 1 in 1 | `⟨∉†⟩` | reported exit · another's | VANISHED |
| 74 | 1 0 0 1 is 0 | `⟨≡†⟩` | reported assert · another's | REPORTED |
| 75 | 1 0 0 1 is 1 | `⟨≢†⟩` | reported withdraw · another's | RESCINDED |
| 76 | 1 0 0 1 may 0 | `⟨⊢†⟩` | reported allow · another's | RECOGNISED |
| 77 | 1 0 0 1 may 1 | `⟨⊬†⟩` | reported revoke · another's | INVALIDATED |
| 78 | 1 0 0 1 to 0 | `⟨→†⟩` | reported transfer · another's | RECEIVED |
| 79 | 1 0 0 1 to 1 | `⟨↛†⟩` | reported reverse · another's | CHARGEBACK |
| 80 | 1 0 1 0 in 0 | `⟨◇∈⟩` | reported pending enter | WAITLISTED |
| 81 | 1 0 1 0 in 1 | `⟨◇∉⟩` | reported pending exit | LAPSING |
| 82 | 1 0 1 0 is 0 | `⟨◇≡⟩` | reported pending assert | PROVISIONAL |
| 83 | 1 0 1 0 is 1 | `⟨◇≢⟩` | reported pending withdraw | UNDER-REVIEW |
| 84 | 1 0 1 0 may 0 | `⟨◇⊢⟩` | reported pending allow | SUBMITTED |
| 85 | 1 0 1 0 may 1 | `⟨◇⊬⟩` | reported pending revoke | EXPIRING |
| 86 | 1 0 1 0 to 0 | `⟨◇→⟩` | reported pending transfer | PAYABLE |
| 87 | 1 0 1 0 to 1 | `⟨◇↛⟩` | reported pending reverse | REFUND-DUE |
| 88 | 1 0 1 1 in 0 | `⟨◇∈†⟩` | reported pending enter · another's | NOMINATED |
| 89 | 1 0 1 1 in 1 | `⟨◇∉†⟩` | reported pending exit · another's | DEPARTING |
| 90 | 1 0 1 1 is 0 | `⟨◇≡†⟩` | reported pending assert · another's | FORECAST |
| 91 | 1 0 1 1 is 1 | `⟨◇≢†⟩` | reported pending withdraw · another's | ON-WATCH* |
| 92 | 1 0 1 1 may 0 | `⟨◇⊢†⟩` | reported pending allow · another's | CREDENTIALING* |
| 93 | 1 0 1 1 may 1 | `⟨◇⊬†⟩` | reported pending revoke · another's | SUNSETTING* |
| 94 | 1 0 1 1 to 0 | `⟨◇→†⟩` | reported pending transfer · another's | RECEIVABLE |
| 95 | 1 0 1 1 to 1 | `⟨◇↛†⟩` | reported pending reverse · another's | RETRIEVAL-REQUEST |
| 96 | 1 1 0 0 in 0 | `⟨∎∈⟩` | reported physical enter | ARRIVED |
| 97 | 1 1 0 0 in 1 | `⟨∎∉⟩` | reported physical exit | DEPARTED |
| 98 | 1 1 0 0 is 0 | `⟨∎≡⟩` | reported physical assert | OBSERVED |
| 99 | 1 1 0 0 is 1 | `⟨∎≢⟩` | reported physical withdraw | CLEARED |
| 100 | 1 1 0 0 may 0 | `⟨∎⊢⟩` | reported physical allow | UNLOCKED |
| 101 | 1 1 0 0 may 1 | `⟨∎⊬⟩` | reported physical revoke | LOCKED |
| 102 | 1 1 0 0 to 0 | `⟨∎→⟩` | reported physical transfer | CONSUMED |
| 103 | 1 1 0 0 to 1 | `⟨∎↛⟩` | reported physical reverse | BACKFLOW* |
| 104 | 1 1 0 1 in 0 | `⟨∎∈†⟩` | reported physical enter · another's | DETECTED |
| 105 | 1 1 0 1 in 1 | `⟨∎∉†⟩` | reported physical exit · another's | LOST |
| 106 | 1 1 0 1 is 0 | `⟨∎≡†⟩` | reported physical assert · another's | MEASURED |
| 107 | 1 1 0 1 is 1 | `⟨∎≢†⟩` | reported physical withdraw · another's | DISCARDED |
| 108 | 1 1 0 1 may 0 | `⟨∎⊢†⟩` | reported physical allow · another's | PERMITTED |
| 109 | 1 1 0 1 may 1 | `⟨∎⊬†⟩` | reported physical revoke · another's | BLOCKED |
| 110 | 1 1 0 1 to 0 | `⟨∎→†⟩` | reported physical transfer · another's | DELIVERED |
| 111 | 1 1 0 1 to 1 | `⟨∎↛†⟩` | reported physical reverse · another's | REJECTED |
| 112 | 1 1 1 0 in 0 | `⟨∎◇∈⟩` | reported physical pending enter | INBOUND |
| 113 | 1 1 1 0 in 1 | `⟨∎◇∉⟩` | reported physical pending exit | OUTBOUND |
| 114 | 1 1 1 0 is 0 | `⟨∎◇≡⟩` | reported physical pending assert | PREDICTED |
| 115 | 1 1 1 0 is 1 | `⟨∎◇≢⟩` | reported physical pending withdraw | RECOVERING |
| 116 | 1 1 1 0 may 0 | `⟨∎◇⊢⟩` | reported physical pending allow | ACCESS-PENDING* |
| 117 | 1 1 1 0 may 1 | `⟨∎◇⊬⟩` | reported physical pending revoke | LOCKOUT-PENDING* |
| 118 | 1 1 1 0 to 0 | `⟨∎◇→⟩` | reported physical pending transfer | PROJECTED |
| 119 | 1 1 1 0 to 1 | `⟨∎◇↛⟩` | reported physical pending reverse | PROJECTED-RETURN* |
| 120 | 1 1 1 1 in 0 | `⟨∎◇∈†⟩` | reported physical pending enter · another's | APPROACHING |
| 121 | 1 1 1 1 in 1 | `⟨∎◇∉†⟩` | reported physical pending exit · another's | LEAVING |
| 122 | 1 1 1 1 is 0 | `⟨∎◇≡†⟩` | reported physical pending assert · another's | ESTIMATED |
| 123 | 1 1 1 1 is 1 | `⟨∎◇≢†⟩` | reported physical pending withdraw · another's | REVISION-DUE* |
| 124 | 1 1 1 1 may 0 | `⟨∎◇⊢†⟩` | reported physical pending allow · another's | ACCESS-REQUESTED* |
| 125 | 1 1 1 1 may 1 | `⟨∎◇⊬†⟩` | reported physical pending revoke · another's | ACCESS-ENDING* |
| 126 | 1 1 1 1 to 0 | `⟨∎◇→†⟩` | reported physical pending transfer · another's | ADVISED |
| 127 | 1 1 1 1 to 1 | `⟨∎◇↛†⟩` | reported physical pending reverse · another's | RETURN-ADVISED |
