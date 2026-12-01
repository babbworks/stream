# STREAM v0.1b: design rationale

**Lab:** `2026-11-30-v0-1b-direction-claude` · **Date:** 2026-12-01 · **Status:** working draft. Records why each element of `master-design-note.md` takes the form it does, what was tried before, and what was rejected. Nothing here is decided unless marked.

---

## 1. The problem v0.1b starts from

Work from 2026-11-26 to 2026-11-29 left four findings:

1. **The 6-bit stored type could not recover its three context bits.** `derive_context` v2, given a kind table, an owner boundary and a frame anchor, recovered all three on 6 of 75 corpus entries. Its lemmas showed why: in the corpus, F, S and O are fixed per verb (L4), so the same stored bits carry different context (L1), the same actor is "self" for one verb and "other" for another (L2), and the same object is "frame" for one verb and "world" for others (L3).
2. **The direction bit had no single meaning.** Four uniform readings each passed only their own family's test; the per-relation reading (D1b) and Option 9's 2-bit mode each passed 4 of 5. The remaining disagreement is in the data: the corpus reads ACT end as D = 0, preset QToB4 as D = 1.
3. **Reader A and Reader B separate only at branching delegation** (and at re-checking data seeded by the harness).
4. **The v1 kernel has known gaps:** genesis-first and genesis-only aren't enforced, and `open()` doesn't verify seals or run the entry checks.

v0.1b's direction answers 1 and 2 by changing what the bits mean, 3 by treating A and B as two evaluation strategies, and 4 by making `open` replay through admission.

---

## 2. Decisions and their reasons

### 2.1 One meaning per bit

**Choice:** each bit asks one question, the same for all four relations (note §1).
**Why:** a bit whose meaning depends on the relation can't be used on its own as a filter, can't be derived from anything outside the verb, and turns every new verb into a fresh argument about what the bit means. With one meaning per bit, behaviour comes from combining bit rules (note §5), and two verbs at the same position behave the same by construction.
**Rejected:** per-relation meanings (D1b), because the filter "all D = 0 lines" then means nothing across relations; verb-keyed tables, because they make the bits a cache of the verb.

### 2.2 F = enact or observe

**Choice:** F is 1 exactly when the line names a `source`.
**Why:** this is the line between what the system is the authority for and what it only reports. Sensor and observation standards (W3C SOSA/SSN) keep observation separate from actuation for the same reason. Kubernetes keeps desired state (spec) apart from observed state (status) and reconciles them; that pattern becomes a drift view comparing frame and world values of one property. A report can be contradicted later; an act can only be undone.
**Rejected:** "frame" as "about the record's own structure". It could not be read off a line, and in the corpus it tracked the verb.

### 2.3 O = is the affected party someone other than the actor?

**Choice:** O compares the owner of the affected object with the principal the line acts for (note §1, §2).
**Why:** this is the difference that changes the guard. Acting on your own things needs ownership; acting on someone else's needs a grant, a mandate or evidence. It is also relative to who writes the line, which matches Hohfeld's correlatives: one legal relation looks like a right from one side and a duty from the other. That relativity is what lemma L2 had found in the corpus.
**Consequence:** a counterparty's record of the same outcome flips O, so the settlement rule needs ⊕8 (note §3).
**Rejected:** O as "the actor's identity class", which can't be computed, and O as fixed per verb.

### 2.4 S = record or resource

**Choice:** S is the class of the affected thing's kind, fixed when the kind is born (note §7.3).
**Why:** the class has calculable effects. On `in`, a resource is in one place at a time and a record may be in many. On `to`, an issuer may exist for a record unit but never for a resource unit.
**History (iteration 2 correction):** iteration 1 inferred the class from how a quantity first enters (issued means record, observed means resource). That failed because money and kWh both usually enter the same way, as a declared holding brought in from outside. The rule now defaults to record and marks a resource by a location role or a move; packs can declare either.

### 2.5 D = establish or undo

**Choice:** D = 1 means the line undoes a cited earlier line (note §1, §3).
**Why:** "which way something moves" is already said by roles (`from`, `to`, member and boundary). Putting it in D as well created the disagreement between readings. Undo has the same shape in every relation, and it is what the append-only rule needs: corrections are new lines that cite what they correct.
**Consequences:** Option 9's four modes are covered without widening the header (normal = D 0; reversal = D 1; edge = phase; compound = linked lines). ACT end establishes (D = 0) because closing is phase's job; that agrees with the corpus. Preset QToB4 would then read as an undo. **D-02 remains an owner decision.**

### 2.6 Three bits derivable, and stored and checked by default

**Choice (iteration 3):** the header carries the full 7-bit position; F, S and O are derived by the writer's reader and must equal what is stored (note §1.2). A 6-bit profile that omits them is kept for links where every reader holds state.
**Why:** the three bits are total functions of the line and the state before it, so storing them adds no information, but it keeps the v0.1 header's main purpose: deciding from header bits alone whether a line can match a query. Computing them only would make every filter on F, S or O depend on the Register, which is costly for raw scans, archives and tools without state. Storing *and* checking means they are cheap to read and cannot be wrong. The v0.1 short header stores M and D twice, so even the 7-bit form frees 2 bits.
**History:** iterations 1–2 defaulted to 6 bits; the owner raised the filtering cost, and the default changed in iteration 3.

### 2.7 Births by first mention

**Choice:** a name that has never been seen is born by the line that mentions it, owned by the actor (note §6).
**Why:** the plainest use of a log (write one line about something) must work without setup. A rule that refuses unknown names makes every first use fail until someone has declared things, and pushes users into packs before they need them.
**Safeguards:** births are deterministic, recorded as part of the line, and discarded if the line is refused. Principals are born self-owned and can't write until granted. Strict mode turns births off.
**Rejected:** refusing unknown names (iteration 0); requiring a pack for any kind or unit.

### 2.8 Units are written, not declared

**Choice:** the symbol written with an amount is the unit, born at first mention (note §7.1).
**Why:** that is how people write quantities. A pack adds dimensions, aliases and conversions when they are wanted, but a log never needs one to record `5 kg`.

### 2.9 One line per transfer

**Choice:** a transfer is one line naming `from`, `to`, amount and unit; the Books post both sides (note §8).
**Why:** transfers are the most frequent activity, so they need the leanest form. TigerBeetle stores a transfer as one record with a debit and a credit account and makes two-phase transfers out of a pending record plus a follow-up that posts or voids it. That shape maps onto STREAM's bits: push or pull is O, pending is M, reversal is D, and voiding is closing a pending item. Conservation then holds by the form of each line.
**Exchanges:** REA accounting pairs the two sides of an exchange (give and take) as linked events. In STREAM that is two linked transfers committed together, not a separate verb.
**Rejected:** separate lines per leg (two verbs for one event); a verb per transfer variant.

### 2.10 Declared holdings come from `outside`

**Choice:** "this book holds 500 EUR" is a transfer from `outside:EUR` (note §7.2).
**Why:** most money and most resources enter a log as a declaration, not by being issued or observed. Accounting books an opening balance against an equity account for the same reason: every amount has a source. The `outside` book's balance shows how much has been brought in.

### 2.11 Pending items, closing and duties

**Choice:** M = 1 lines change nothing committed. They are settled once by a fact that cites them, or closed (withdrawn, declined, voided, timed out) by the seed's `retire`, which needs no position of its own.
**Why:** the DEMO transaction pattern separates coordination acts (request, promise) from production acts (execute, state). FIPA's agent messages show that refuse and cancel leave the same state, so they share one operation. A duty (ODRL) is a pending act owed by the duty-holder, discharged by its fact. A prohibition is a guard.

### 2.12 Delegation and attenuation

**Choice:** delegation is a grant whose granter's own authority was granted, checked by an order on permissions (actions, scope, validity, depth).
**Why:** object-capability security shows that authority can be narrowed but never widened, and that revocation works through an intermediary. W3C PROV records "acted on behalf of" as an attribute of an agent relation, not as a separate act. So DELEGATE is GRANT plus a check, not its own position.

### 2.13 Readers A and B

**Choice:** A's semantics (rules and closure) is the reference; it is evaluated goal-first so each query costs about what B's walk costs.
**Why:** B's single-parent forest is a choice of representation, not a requirement for speed. Walking a branching delegation graph with a visited set is still linear per query.

### 2.14 `open` replays through admission

**Choice:** loading a log runs every line through the same pipeline as submission.
**Why:** it closes the v1 gap (`open()` doesn't verify), enforces genesis-first and genesis-only, and makes D-05 unnecessary, because no fact can exist that skipped the guards.

### 2.15 Setup policies only tighten

**Choice:** policies are fixed at GENESIS, and packs may only make them stricter (note §12.3).
**Why:** a pack that could loosen policy could grant authority by being loaded. Keeping packs additive to guards keeps authority in grant lines only.

### 2.16 Printing the start-up

**Decided 2026-12-01 (owner):** an audit option, `verbose-genesis`, off by default.
**Why:** the start-up is fully determined by the kernel hash in the first line, so the printout adds no information; it is useful for teaching and audit. The canonical bootstrap transcript is published once per kernel version.

### 2.18 Relations as four operations with laws

**Choice (iteration 3):** Stage 0 defines four operations (enclose, call, cross, and the log applying its own distinctions to later lines), each with one checkable law. The relations in, is, to, may are the names of their effects (note §3.4).
**Why:** listing the relations and writing each effect separately *declares* them. Defining operations with laws lets behaviour follow from the laws, gives each relation a test it must pass to earn its name, and fixes an order in which they unfold from GENESIS.
**Lineage:** this restates note 08 (relations as operators on a common state), DIGEST §3 (the 2×2 and its logic table) and note 16 §9 (typed interpretations of cross, call and re-entry), under v0.1b's conditions: laws become start-up and conformance checks, undo is one cited operation, and `outside` is the outside of the genesis mark (note §16).
**Open:** whether may's operation is called re-entry (note §15 Q9).

### 2.19 Observed and authoritative state

**Choice (iteration 3):** lines that report (F = 1) write an observed partition; lines that enact (F = 0) write the authoritative one. Guards read the authoritative partition; drift is the difference.
**Why:** it makes F a difference in what a line *does*, not only a label, and it gives reconciliation a defined place.

### 2.20 Phase as (opens, closes), kept apart from D, M and not-yet

**Choice (iteration 4, direction approved by the owner):** phase answers whether a line opens or closes a span of time. D closes a relation's standing; M marks an uncommitted act; the absence code `not-yet` marks a missing piece. The effect of a durative act lands at its end; the end cites its begin.
**Why:** before this, leaving a group could be written as `in, D=1` or `in, D=0, end`, and a transfer in progress as a hold or a begin. Two spellings of one event make readers disagree; the ACT-end dispute (D-02) is that disagreement in real data.
**Correction (iteration 5, after the owner's challenge):** round 4 marked `may` × {begin, end, sample} invalid. Spans of permission are indeed not phases (they are standing: validity, grant, revoke), but the act of permitting can take time, and permission state can be sampled. So no fact-form is invalid in advance.
**Resolves:** DIGEST grades phase as forced; notes 05 and 06 say time can't come from a distinction. Both hold: the four-value shape is forced by two yes/no questions; time itself is supplied by the clock.

### 2.21 The type in one byte

**Choice (iteration 4, proposed):** the type is c, one byte and one ASCII code; phase is a separate 2-bit field, as in the v0.1 header. The 9-bit (c, phase) value is only a query key.
**Why:** it keeps v1's one-byte type and the "a position is one ASCII character" property, and keeps naming at 128. Putting phase inside the byte (option B) would force F out of the header.
**Concrete form (iteration 5):** two bytes, "what" (change flag + c) and "shape" (extended flag + phase + role presence + estimate). Every v0.1 short-header field fits in 28 bits instead of 30, byte-aligned for parsing and SIMD filtering. It is compression against v0.1 and one bit more than v1's byte for twice the type space.
**Open:** owner decision (design note §15 Q11).

### 2.22 Two kinds of link: continuation and evidence

**Choice (iteration 6, approved by the owner):** a line may point back to *continue* an act (undo, the other side's record, settle), checked by the 8-element monoid; or to rest on an *evidence* link (records, actuates, anticipates, realises, senses, under), each with its own contract.
**Why:** the continuation check refused reconciliation, because accepting a reported line produces an enacted one (F changes), so the log couldn't say "I accepted that reading". Continuation and evidence also have different algebra: one commutes and is used up once; the other is order-dependent and reusable. A paper ledger keeps them apart the same way (a correcting entry against a supporting document).
**Rejected:** extending the monoid with an F-flip (16, then 24+ elements). It weakens the check with each move, claims crossings commute, which note 19 shows they don't, and still needs the same contracts.
**Lineage:** DIGEST step 11 (crossings between rows), `relations-and-matrix.md` ("What happens across row boundaries?"), note 16 (row crossings as compound operations), note 19 §9 (typed transformations; "flipping a bit supplies none of the evidence").
**Cost:** only lines carrying an evidence link are checked, in the existing link step, with no Register access.

### 2.17 Primitives stay outside the matrix

**Choice:** Laws of Form moves, seed forms and kernel framing (OPEN, COMMIT, BIND, ACK) are not positions.
**Why:** the moves *are* the axes; the seed forms create, close and run lines; the framing structures the log that lines sit in. Giving them positions would mix the level that defines the matrix with the level it describes.

---

## 3. What this direction gives up

| Given up | In exchange for |
|---|---|
| A line that shows its full position on its own | three bits that can't contradict the state, and a smaller header |
| Per-relation shades of meaning for direction | one undo rule everywhere, and no header widening |
| Up-front declaration of everything (by default) | a log that works from its first line; strict mode keeps declaration available |
| The v1 verb list as the carrier of meaning | behaviour composed from bit rules; verb names become a separate label pack |
| v1 logs reading identically | a migration report showing exactly where they differ |

---

## 4. Sources consulted

- TigerBeetle, two-phase transfers and the transfer reference: <https://docs.tigerbeetle.com/coding/two-phase-transfers/>
- Resources, Events, Agents (REA): <https://en.wikipedia.org/wiki/Resources,_Events,_Agents>
- DEMO (Dietz): <https://en.wikipedia.org/wiki/Design_%26_Engineering_Methodology_for_Organizations>
- Hohfeld's legal relations: <https://www.ics.uci.edu/~alspaugh/cls/shr/hohfeld.html>
- FIPA communicative acts: <https://www.dca.fee.unicamp.br/projects/sapiens/Resources/Agents/Platforms/FIPA/specs/fipa00037/PC00037E.html>
- ODRL 2.2: <https://w3.org/TR/odrl-model/>
- W3C SOSA/SSN 2023: <https://www.w3.org/TR/vocab-ssn-2023/>
- W3C PROV-O: <https://w3.org/TR/prov-o/>
- Object-capability model: <https://en.wikipedia.org/wiki/Object-capability_model>
- Kubernetes controllers: <https://kubernetes.io/docs/concepts/architecture/controller/>
- In this repository: `docs/compact-header/bitpack-header-draft-v0.1.md`, `docs/kernel-model/DIGEST.md`, `spec/kernel.descriptor`, `spec/conformance/`.
