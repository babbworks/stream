# Workshop answers, continued — root book, the 14 pairs, two unfoldings (2026-12-03)

**Status: workshop record, not adopted.** The owner's follow-up (2026-12-03
~12:46 EST): a playful thought on what else could naturally go into the
root book; a direction to revisit the BitLedger 14 account pairs (possibly
under "custom domain extension" or similar); Q5 well outlined (acknowledged,
no action); and "in truth we have two unfoldings, the kernel and the leg,
and both we are attempting to aggressively discard supplemental [message
cut off at 'supplememtanr']". The truncation is noted below; the "two
unfoldings" reading is mine, to be confirmed.

## The root book — what naturally goes in (playful, explored freely)

**Owner's thought:** what else could go naturally into the root book as a
consequence of formulas — could the existence of structure, boundary, etc.
naturally become logged into it as a consequence of the unfolding? (The
owner invited correction where the framing is wrong; this section does not
stick strictly to how it was put.)

**Three corrections to the framing.** (1) *Existence vs quantity:* the
existence of a structure is a fact/definition — it belongs in the Register
(`is`), not in a book. What belongs in a book is a *quantity*. The clean
version: the existence is recorded as a definition (Register); the *count*
(1 per structure emerged, N kinds defined, M books opened) is the quantity
in the root book. The two are related (the count is computed from the
Register's definitions) but distinct. (2) *Derived, not written:* the root
book's contents after genesis are *computed by folding* (replay), not
written by entries. That is why it is "once written or rarely written" —
written once at genesis (the first quantity), thereafter computed. No
bloat, no extra entries — the "logging" is a computation, not a write.
(3) *The boundary is prior:* the boundary's existence is the GENESIS entry
itself (the mark); the root book is *inside* the boundary, so the boundary
cannot be logged into the root book (the container cannot be inside
itself). The boundary is what makes the root book possible; it is prior to
it, not an entry in it.

**What naturally lands in the root book, then.** (a) The first quantity
(1 unit:cross) — created by the mark, held in the root book at genesis.
(b) The counts of what the unfolding has produced — number of structures
emerged (0→4 as Struct/Register/Books/Auth emerge), kinds defined, books
opened, entries, grants, seals — each a quantity derived by folding. The
root book becomes the log's own self-account: the log accounting for
itself. (c) The root book has two phases: at genesis it holds the first
quantity (1); as the unfolding proceeds it empties into the working books
(the first `to` moves the quantity out — the root book's balance goes to
0) and accumulates the counts (the self-account). The quantity unfolding
outward is the unfolding itself; the counts are what the root book
accumulates thereafter. The root book is a *derived book* (a derived view
over the log, computed by the fold) — its "statement of the essence" is
its key existing, not its balance. Open: the exact key shape for the
counts (per-kind counts, e.g. (L, structure) = 4 when all emerged, (L,
kind) = N, (L, book) = M — or a single `count` kind); what counts as a
change to the essence (the events that would write to the root book after
genesis, if any).

## The 14 account pairs — revisited (found and read)

**Provenance (verified on this VM, 2026-12-03):** the pairs are in
`BitLedger_Protocol_v3.md` §6.1 + §7 (local copy:
`~/workspace/bitpads-site-prep/bitpads-standard/protocol docs/markdown/`),
not in the Custom Domain doc. The Custom Domain Extension Block is
`BitLedger_Universal_Domain.md` §9.2 — it redefines the 16 relationship
codes and up to 64 quantity type codes for the session. The two are
related but distinct: the pairs are the financial domain's enumeration;
the extension is the mechanism by which a domain supplies its own.

**The table (v3 §6.1, bits 33–36; 0000–1101 valid, 1110/1111 meta):**

| Code | Account pair | Direction In (primary) | Direction Out (primary) |
|---|---|---|---|
| 0000 | Op Expense / Asset | Expense receives goods or service | Expense reversal, return to supplier |
| 0001 | Op Expense / Liability | Expense incurred on credit | Liability reduces, expense reversed |
| 0010 | Non-Op Expense / Asset | Non-core expense from asset | Non-core expense reversal |
| 0011 | Non-Op Expense / Liability | Non-core expense on credit | Non-core liability reduces |
| 0100 | Op Income / Asset | Revenue received as asset | Revenue reversed, asset returned |
| 0101 | Op Income / Liability | Revenue earned, not yet received | Earned revenue reversed |
| 0110 | Non-Op Income / Asset | One-time income received | One-time income reversed |
| 0111 | Non-Op Income / Liability | One-time income earned on credit | Credit income reversed |
| 1000 | Asset / Liability | Asset acquired on credit | Liability repaid from asset |
| 1001 | Asset / Equity | Owner contributes asset | Asset distributed to owner |
| 1010 | Liability / Equity | Equity converts to liability | Liability converts to equity |
| 1011 | Asset / Asset | Asset received — internal transfer | Asset disbursed — internal transfer |
| 1100 | Liability / Liability | Liability assumed from third party | Liability transferred to third party |
| 1101 | Equity / Equity | Equity reallocated in | Equity reallocated out |
| 1110 | Correction / Netting | Correction — inference suspended | Netting — inference suspended |
| 1111 | Compound Continuation | See §7 | See §7 |

**Bits 37–40 (v3 §6):** 37 Direction (0=In, receiving side primary;
1=Out, disbursing side primary; MUST match Set A bit 29 — cross-layer
validation rule 1); 38 Status (0=Paid/settled, cash basis; 1=Debt/accrued,
not yet settled; applies to both sides simultaneously; MUST match Set A
bit 30); 39 Completeness (0=Full settlement, complete; 1=Partial, more
follows; in a 1111 record: 1=more continuations follow, 0=final record);
40 Extension Flag (0=record complete; 1=extension byte follows;
chainable). §7 Compound: the first record is complete and self-sufficient
(Completeness=1 signals a continuation follows); subsequent records set
their pair to 1111, declaring linkage to the immediately preceding record;
the Record Separator in Layer 2 is the implicit identity of the compound
group.

**Why the pairs model the logic provably:** the pairs are an *enumeration*
of the valid moves — a closed, checkable set (14 valid of 16 codes; the
other two are meta). Anything not in the table is invalid. The pair +
direction + status + completeness fully classifies the transaction. The
provability is the enumeration: the valid set is closed, so validity is
checkable by lookup against the table, not by interpretation.

**The mapping to STREAM (mine, not decided).** The pairs are a
*categorical* enumeration, not a verbal one — they say *what kinds of
things* are involved (Expense/Asset, Asset/Liability…), and the direction
says which is primary. STREAM's counterpart: a `to` (cross) moves a
quantity from one book to another, and the Books key is (boundary, kind)
— so a STREAM transfer is a pair (kind₁, kind₂) + a direction. The 14
pairs are the financial domain's enumeration of the valid (kind₁, kind₂)
combinations. The general principle: a `to` is valid only for certain
(kind₁, kind₂) pairs, enumerated per domain. In STREAM the enumeration is
derived from the kind system (the Register's kind definitions + the Books'
key space), not a fixed table. Bit 37 Direction ↔ STREAM's D (into/out of,
which side is primary); the cross-layer validation (direction MUST match
Set A bit 29) is the same shape as STREAM's derive-check (stored bits vs
derived bits, refusal 500). Bit 38 Status (Paid/Debt) ↔ the settled/
accrued distinction — STREAM's hold vs posted (a hold is accrued/not-yet-
settled; a post is settled). Bit 39 Completeness (Full/Partial) ↔ phase
(a partial transaction is a begin; a full one is an end/instant). Bit 40
Extension Flag ↔ the extended-follows bit (the 5th symbol). Code 1110
Correction/Netting ("inference suspended") ↔ STREAM's SUPERSEDE (c3) /
a correction entry (the earlier entry's effect withdrawn; inference
suspended). Code 1111 Compound Continuation ↔ STREAM's batch (multiple
entries in one logical event, all-or-nothing via a shared `batch` field)
and continuation links (the 8-element monoid). The Custom Domain Extension
(§9.2) is the bridge: it lets a session redefine the 16 relationship
codes and the quantity types — i.e., lets a domain supply its own
enumeration. STREAM's kind system is the general form of that mechanism:
the Register supplies the domain's categories, and the valid pairs are
derived from the kinds. Open question (from the BitPads material itself,
`design/bitpads/compound-and-domain.md`): the 14-pair table is financial;
in engineering mode, do the 16 flow archetypes replace pairs, or do pairs
still classify the flow and archetypes describe it? The doc gives both
tables and does not say how they relate. The STREAM-side version: are
pairs needed at all once the kind system derives them, or is the pair
table the provable form the kind system must produce?

## Two unfoldings — the kernel and the leg (my reading, to confirm)

**Owner:** "in truth we have two unfoldings, the kernel and the leg, and
both we are attempting to aggressively discard supplemental [message cut
off at 'supplememtanr']".

**My reading (to be confirmed; the message was truncated, and the
"supplemental" thought is unfinished — the owner should finish it).** The
kernel's unfolding is the system's: laws → the 128 → the structures
(Struct/Register/Books/Auth) → the log. The leg's unfolding is the
quantity's: each `to` entry has two legs (out of one book, into another),
and the legs unfold into the Books' balances — the first quantity's
journey from the root book outward through the working books. In both
unfoldings we are aggressively discarding supplemental things: in the
kernel, the verb table, the stored F/S/O, the extra structures (the kind
registry as a fifth structure), the GENESIS declarations that operations
can establish; in the leg, the second entry (the counterparty as a reading,
not a write), the supplemental writes to the root book (the root book as
derived, not written), any leg beyond the two (a transfer is exactly two
legs, no more). The two unfoldings are the two places the discarding
happens — and the discarding is the same principle in both (P11:
compress processes, eliminate dependencies). Open: whether "the leg" is
the double-entry leg (this reading) or something else; and what
supplemental things, specifically, are being discarded in each.
