# STREAM v0.1b: build specifications (#12–17)

**Lab:** `2026-11-30-v0-1b-direction-claude` · **Round:** 8 · **Date:** 2026-12-01 · **Status:** the owner approved these proposals on 2026-12-01 ("all proposed design work solutions look good"). They are drafts for the first build; details may change as the reference reader is written.

Design note §19 lists the items. The kernel descriptor (#18) is `kernel-descriptor-v0.1b.txt`; the first vectors (#19) are in `vectors/`.

---

## 0. The line

A v0.1b log is text, one line per entry, as in v1:

```
<header> <body>
```

- **header:** the 28 header bits (design note §1.3.1, §1.5) in the T1 alphabet: 5 characters. The 2 spare bits carry a header check.
- **body:** canonical JSON (v1 rules: keys sorted by byte order, no duplicates, no whitespace, integers only, quantities as decimal strings).
- **line 1** is the preamble `STREAM/1 kernel=sha256:<hex>`, unchanged from v1. **Line 2** is GENESIS (§7).

In conformance vectors, lines are written structurally (the fields before encoding), so they can be read before the T1 codec exists.

---

## 1. Roles and the four header slots (#12)

The header's role-presence bits name four slots: **subject, object, kind, measure** (DIGEST step 12; v0.1 test vectors). The **subject is always the affected party**, the role O is computed from.

| Relation | subject `s` | object `o` | kind `k` | measure `m` |
|---|---|---|---|---|
| in | member | boundary | member's kind | location (written `at` in text forms) |
| is | bearer | property | value's kind | value |
| may | holder | what is permitted over (object or scope) | action (a position, or a set of positions) | limit (amount or uses) |
| to | `from` book | `to` book | unit | quantity |

**Framing (not slots):** `rec` (who wrote the line) and `for` (who it acts for; the actor). The actor is `for` if present, else `rec`. An absent actor is a refusal; a withheld actor is not allowed (the actor must be known to check authority).

**Body fields outside the slots:**

| Field | Meaning |
|---|---|
| `src` | source of a reported line (F = 1) |
| `cites` | a continuation link (one position) |
| `ev` | evidence links: `{"records": [41], "anticipates": [41, 44]}` |
| `valid` | validity window of a permission or a standing value |
| `uses` | use count of a permission |
| `reason` | free text for undo, adjust, refusal of a pending item |
| `outcome` | the outcome of an `end` (completed, failed) |

**Absence:** a slot that is empty carries its absence code in the extended header. The four slots have codes; framing and body fields don't (they are present or not).

**The v0.1 FAIL preset** ("actor withheld") is re-read as "subject withheld" when the vectors are regenerated at the freeze.

---

## 2. Names (#13)

```
name   = [kind ":"] local
kind   = [a-z][a-z0-9-]{0,31}            lowercase ASCII
local  = 1–256 bytes of UTF-8 in NFC; no control characters, no whitespace
         may itself contain ":" (book:acme:ops)
```

- **Comparison is exact**, byte for byte after NFC normalisation, and case-sensitive. `Book:Ops` and `book:ops` are different names. Variants are joined by **aliases** declared in packs, never by folding.
- **A bare name** (no `kind:`) takes the role's default kind (design note §6.1) and is stored with that prefix: `acme` in a `to` slot becomes `book:acme`. A slot with no listed default takes `thing`.
- **Writing to a log** needs a record right: a `may` line granting the action `record` over the log, from a root. Roots have it from GENESIS.
- **Units** are names of kind `unit`, written bare in the kind slot of a `to` line, exactly as people write them: `EUR`, `€`, `kg`, `kWh`. `€` and `EUR` are two units until a pack declares an alias.
- **`outside:<unit>`** is reserved: the outside book for each unit (design note §7.2). It is owned by the roots, whoever mentions it first. Bringing a holding in from outside is therefore O = 0 for a root and O = 1 for anyone else, who needs a grant from a root to declare holdings.

---

## 3. Quantities and scale (#14)

- A quantity is a decimal string: `"120.50"`. Leading `+`, exponents and leading zeros (other than `0.x`) are refused. Negative quantities are refused: direction is given by `from` and `to`.
- **Zero is refused** on `to` lines (a transfer of nothing).
- **Scale:** a unit's scale is the most decimal places seen so far. The first amount sets it (`120.50 EUR` → 2). A finer amount later **widens** it (`0.001 EUR` → 3). Widening is lossless: the Books multiply existing integers by 10ⁿ. The log stores the strings as written, so nothing already written changes.
- **Maximum scale:** 18. Finer amounts are refused.
- **Arithmetic:** integers at the unit's current scale, at least 128 bits. Overflow is a refusal.

---

## 4. Refusal codes (#15)

Numbered by the pipeline step that refuses. A refusal is journaled with its code, the line's digest and a short reason; retries with the same digest return the same receipt (v1).

| Code | Step | Meaning |
|---|---|---|
| 100 | bytes | not canonical |
| 101 | bytes | not valid UTF-8 / JSON |
| 102 | bytes | line too long |
| 200 | chain | preamble names another kernel |
| 201 | chain | segment hash mismatch |
| 202 | chain | chain does not continue from the previous segment |
| 210 | genesis | first entry is not GENESIS |
| 211 | genesis | a second GENESIS |
| 212 | genesis | GENESIS states no roots |
| 213 | genesis | GENESIS policy pack missing, unreadable, or incomplete |
| 300 | header | header check failed |
| 301 | header | reserved absence code (7) |
| 302 | header | time delta overflow (a time anchor is needed first) |
| 303 | header | role presence disagrees with the body |
| 400 | names | name not valid (§2) |
| 401 | names | birth refused by a strict-mode policy |
| 402 | names | conflicting redeclaration |
| 403 | names | actor absent or unknown |
| 500 | derive | stored F, S or O disagrees with derived |
| 501 | derive | affected role absent (cannot derive O) |
| 600 | links | continuation target unknown or not live |
| 601 | links | continuation arithmetic fails (not one of the 8 elements) |
| 602 | links | target already undone or settled |
| 603 | links | end does not cite an in-progress begin with the same c |
| 610 | links | evidence link breaks its kind's contract (§5) |
| 611 | links | evidence target already used for this purpose (`records` once per book; `actuates` once per intent) |
| 700 | guards | fact-form marked invalid in the workbook |
| 701 | guards | reported line without a source |
| 702 | guards | resource in a second place |
| 703 | guards | book would go negative |
| 704 | guards | relation precondition fails (not a member; property not set; permission not live; unit mismatch) |
| 705 | guards | no authority path (affected party is another's) |
| 706 | guards | recorder has no record grant for `for` |
| 707 | guards | grant exceeds the granter's authority (attenuation) |
| 708 | guards | step limit reached during authority or rule evaluation |
| 709 | guards | recorder holds no right to write to this log |
| 710 | quantities | quantity invalid, zero, or scale above 18 |
| 711 | quantities | arithmetic overflow |
| 800 | policy | a policy rule from a pack fails |
| 801 | policy | a pack tries to loosen a policy |

---

## 5. Evidence-link contracts (#16)

Each evidence link appears in `ev` as `kind: [positions]`. The contract lists what the citing line and the cited lines must satisfy.

| Kind | Cited line(s) | Citing line | Required fields | Used up |
|---|---|---|---|---|
| `records` | one line with F = 1 | F = 0; same R and S as the cited line | `reason` when adjusting; for `to`, the quantity may differ from the cited line's only when `adjust` is set | once per (cited line, book) |
| `actuates` | one frame line that is pending (M = 1) or a `begin` | F = 1; same R | `outcome` | once per cited intent |
| `anticipates` | one or more lines with M = 0 | M = 1 | `model`, `horizon` | no |
| `realises` | an observation (F = 1) | must also `cites` the pending line it settles (σ or σν) | — | the pending item, through `cites` |
| `senses` | — | the `src` field; no `ev` entry needed | `src` | — |
| `under` | a grant (R = may) | any; R may differ | — | only if the grant has `uses` |

**Adjust (`records`):** booking a different amount than observed is allowed with `"adjust": true` and a `reason`. The difference stays visible: the cited observation keeps its amount; drift views show both.

---

## 6. Policy pack (#17)

The kernel defines policy **names and allowed values only**, with no defaults (design note §18). GENESIS names exactly one policy pack by hash. The pack states **every** policy; a missing one refuses GENESIS (213).

```json
{"policy":"stream/0.1b","values":{"births.objects":"allow","births.books":"allow", … }}
```

Values for each policy are ordered from loose to strict. A later pack (BIND) may move a value only toward strict (else 801).

| Policy | Values, loose → strict | Reader's starter profile |
|---|---|---|
| `births.objects` | allow → declare-first | allow |
| `births.books` | allow → declare-first | allow |
| `births.kinds` | allow → pack-only | allow |
| `births.units` | allow → pack-only | allow |
| `births.principals` | allow → declare-first | allow |
| `class.inference` | location → pack-only | location |
| `ownership.for-without-grant` | offer → refuse | offer |
| `resource.second-place` | refuse | refuse |
| `issuer` | declared-only | declared-only |
| `wire.type` | 6-bit → 7-bit-checked | 7-bit-checked |
| `time.unit` | a duration (1s, 100ms, 1min …); fixed at GENESIS, never changed | 1s |
| `verbose-genesis` | off → on | off |
| `step.limit` | an integer, smaller is stricter | 100000 |
