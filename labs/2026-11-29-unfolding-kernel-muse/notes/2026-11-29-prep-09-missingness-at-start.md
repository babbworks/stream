# 09 — Missingness at the start: Heidegger's absent-ness in the seed

**Morgen's direction:** "Let's include as our first exploration what it could mean to include at the start of the kernel more support for the 'absent-ness' or missing-ness types that we gained from Heidegger, it may be the case they come later, open to ideas."

## Where the idea comes from

Heidegger's withdrawal (Entzug): what withdraws draws us toward it; thinking is toward that which has withdrawn. Morgen's turn (2026-11-26): records at their atomic level should be able to carry *varying kinds of missing pieces*. The typed missingness that resulted:

| Kind | Meaning |
|---|---|
| not-yet | will exist, does not yet |
| unknown | no one knows (yet) |
| withheld | known to someone, not shared |
| not-applicable | the field cannot apply to this fact |
| refused | someone refused to supply it |
| estimated | present as an estimate (STREAM already has `~`) |
| ambiguous | more than one reading, unresolved |

It landed in the adopted Draft v0.1 as absence kind per role in the extended header (3 bits per role, 12 bits). It is also in the v0.1 test vectors (V06 ATTEND begin with measure unknown; V07 FAIL sample with actor withheld).

**The naming discipline (note 06):** keep ∅ (empty collection), 0 (zero quantity), ⊥ (undefined), and unknown/not-observed distinct. "If we store 'Nothing' as a node, we have already marked it." A query about an enclosure before its birth returns undefined (⊥), "not outside" — its absent pre-birth state is never treated as zero (mark-boundary experiment).

## Option M-A: Absence kinds in the seed from line one (first-class)

**What it means:** the seed's fact shape carries a per-role absence code from the first line. A fact is `subject, object, kind, measure` — and each role carries either a value or an absence kind (3 bits per role, as in the v0.1 extended header, or the equivalent in the seed's canonical text). A partial fact is still a fact, from the first entry of segment 0.

**What it would look like in the seed text (draft):**

```
§5  The fact shape: subject, object, kind, measure.
    Each role holds a value, or an absence code:
      0 present | 1 not-yet | 2 unknown | 3 withheld |
      4 not-applicable | 5 refused | 6 ambiguous | 7 reserved.
    A fact with any role absent is a partial fact. It is still a fact.
    The fold must propagate the missingness (weakest-wins: a derived
    fact is only as complete as its least complete premise).
```

**What it costs:**
- The fact shape is bigger from the start — every role needs its absence code, even when present. (In the compact form this is the extended header's 12 bits; in the canonical text it is explicit tokens, which must hash differently — "field absent", "field unknown" and "field withheld" must hash differently, so absence needs an explicit token in the canonical line.)
- The fold's propagation rule must be written now (weakest-wins as a lattice meet — see the master overview's Math & Logic tab), not later.
- Filling a missing piece must be an append-only *completing* entry referring back by address (never an edit) — that rule must be in the seed, not added later.
- The operator workbook (Stage A) must cover absence for every cell: what does it mean for a `to` leg's measure to be withheld? For a `may` fact's subject to be refused? Some combinations may be invalid — and "invalid" must be a stated verdict, not a silent gap.

**What it gains:**
- Missingness is not a bolt-on. A record can be honest about what it does not know from the first line, and the honesty is *in the record*, not in a comment about it.
- The Genesis narrative's Stage 9 — "absence returning inside the record, distinguished into kinds" — becomes a property of the kernel, not a story about it.
- The v0.1 header's extended absence codes and the seed's absence codes are the *same* system, not two systems that happen to agree.

## Option M-B: Absence kinds as a later extension

**What it means:** the seed starts with complete facts only (every role present, or the fact is refused). Absence kinds arrive as a later, activated definition — a `relation`/`rule` pair proposed, checked, and activated under the activation dialogue, after the core vocabulary is established. Segment 0 does not know about absence; a later segment does.

**What it costs:**
- Less in the seed. The fact shape stays small; the fold stays simple; Stage A is smaller.
- But: every fact written before the extension cannot express absence, and cannot be retroactively given it (later rules never authorize earlier acts; a fact's meaning is fixed at its position). Early logs would be systematically less honest than later ones — and the *difference* would itself need recording.
- The extension must define migration: do old facts get re-read under the new rule? (No — rule 3: an entry is read under the declarations in force at its position.) So old facts stay absence-blind, forever.
- The v0.1 header already *has* absence kinds — so the extension would be catching the seed up to the header, not inventing something new. That is backwards: the header is a spelling of the seed, not the other way round.

**What it gains:**
- A smaller seed, faster to Stage C and Stage D. The absence system can be designed with the benefit of seeing the core vocabulary work first.
- If the absence kinds turn out to need revision (a new kind, a merged kind), revising an extension is cheaper than revising the seed.

## Recommendation (for Morgen, not a decision)

**M-A, absence from line one — but with a narrow scope.** The seed should carry the absence *code* per role from the first line, and the fold's propagation rule, and the completing-entry rule — because those three are cheap to state and expensive to retrofit, and because the header already assumes them. What should *not* be in the seed from line one is the full per-cell absence semantics (what "withheld measure on a `to` leg" means for the Books) — that belongs in the operator workbook, cell by cell, and some cells may legitimately be marked invalid. In other words: the *shape* of absence is in the seed; the *meaning* of absence per cell is in the workbook.

**Open questions:**
- Is 7 kinds the right set, or should `estimated` (already `~`) and `ambiguous` be handled differently from the other five?
- Reserved code 7: what is it for? (In v0.1 it is rejected — X05. In the seed, is it "reserved for future kinds", and does using it refuse?)
- Does a refused *subject* (who did it, refused) break the authority trace? A `may` fact whose subject is refused cannot be traced to a root — is that fact invalid, or merely incomplete?
