# Inputs to this lab

Documents made outside the lab that its work draws on. They are kept as they arrived; corrections live in the lab's own documents.

| File | Origin | Used in |
|---|---|---|
| `stream-in-clay-v2.html` | "STREAM in Clay v2: A Complete Record Grammar", drafted by Muse, 2026-11-30, from the owner's v1 glyph system. A display grammar proposal, not decided or adopted. | `glyph-primitives.md` (round 8) |

## Where Clay v2 conflicts with rounds 1–7

Clay v2 was written against the first verb table (0–63) and before the round 7 decisions. Recorded so the lineage of the glyph view is clear:

| Clay v2 | Lab decision since | Resolution in `glyph-primitives.md` |
|---|---|---|
| A transfer is two records, c 6 ACCEPT (credit) and c 7 SPEND (debit) | one line per transfer; c 7 is the undo of c 6 (D = establish/undo) | one record; legs are the Books' effects |
| subject = the initiator; ★ marks the affected party; example (a) says the affected party of `to` is the destination | affected party of `to` is the source; subject slot = affected party; actor in `rec`/`for` (round 8, #12) | no ★ needed |
| exactly one crossing glyph per record | crossings are evidence links: zero, one or several per line (round 6) | link arrows `⇜` only where links exist |
| REQUEST drawn as begin and anticipating | a request is pending and instant; begin is an act that takes time; anticipating is a forecast from facts (rounds 4, 6) | `◇⊢` with instant corners |
| a plain settlement drawn as realising | a plain settlement is the continuation σν; realising is σ plus an evidence link (round 6) | `⤺` link; `⇜` only with an observation |
| F/S/O both readings kept | one meaning per bit (decided 2026-12-01) | single meanings |
| lifecycle names called a reconstruction | the eight forms are in note 15 | not drawn per record, except retire |
| `~` for ambiguous absence | `~` is the estimate marker | `∨` for ambiguous; `≈` for estimate in the glyph view |
| `⊛` fragment as a per-entry seal | seals are per segment | segment and position shown |
| relation glyphs `◯ ⊕ △ ▷`; a mark for both values of each bit | `⊕` is XOR in the maths; zero should draw nothing | `∈ ≡ ⊢ →`; marks only for 1s |
