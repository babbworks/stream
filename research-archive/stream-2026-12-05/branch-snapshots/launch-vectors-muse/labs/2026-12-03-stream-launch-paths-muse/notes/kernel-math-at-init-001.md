# What the kernel does mathematically at init — the hard-coded math, the intake, and the monoid step by step (from absence to mark and onward)

**Status: a working guide for the other agent (and for the owner), grounded
in the code as read 2026-12-03. It answers: where exactly to look, what
hard-coded math and formulas are enacted at init, how the kernel intakes
and establishes its content, and step by step how the monoid is treated
from absence to mark and onward — so that conclusions for coding can be
drawn. Nothing here is adopted as spec text; the conclusions for coding
are proposals, and the open questions at the end are for the owner.**

## 0. The question

What does the kernel (and the program) do *mathematically* to carry out
unfoldment? Concretely: what hard-coded math and formulas are enacted at
init, how do they intake and establish the kernel's content, and step by
step how are the monoid (and the rest) treated so that we go from absence
to mark and onward? The aim is to wrestle with this and make conclusions
for how to carry out the coding — not to describe the code in general,
but to pin down the exact math, in the exact order, in the exact places.

## 1. Where to look (the map)

All paths are in the repo (`$WORKTREE_ROOT/stream-main`, branch
`lab/launch-vectors-muse`, pushed). The kernel is the Python reference
reader r3.

| What | Where | Why it matters |
|---|---|---|
| The init sequence and the whole pipeline | `reader/python/stream01b/kernel.py` | The kernel itself. `Reader.__init__` (line 129), `_check_move_laws` (175), `_check_operation_laws` (182), `open` (216), `_preamble` (248), `_framing` (254), `submit` (329), `derive` (373), `_parse` (395), `_genesis` (430), `_entry` (572), `_apply` (947). Constants: `DESCRIPTOR` (17), `REL` (19), `SEED_KINDS` (20), `CONTINUATION_BITS` (40). |
| The position and the header | `reader/python/stream01b/header.py` | The bit layout of c and the 30-bit header. `Header` (31), the bit views `F/S/M/O/R/D`, `PHASES` (15), `position()` (160), `encode`/`decode` (88/115). This file is the authority for the bit layout. |
| The monoid, as a structure | `kernel/v0.1c/tests/test_laws.py` | The only place the monoid is *built*: `POSITIONS = range(128)` (10), `mu`/`nu`/`sigma` (13–15), `MOVES` (18), `compose` (21), `legal_continuation` (29), the image, the rule, `rule == image`, the 768 count, the F-flip widening. |
| The monoid and the coordinate, proved | `lean/` (`Stream.Moves`, `Stream.Coordinate`) | The proved monoid (`eight_maps`, `monoid_closed`/`assoc`/`id`, `continuation_is_image`, `continuation_count`) and the coordinate round-trip. See `notes/lean-probe-001.md` for the results and the honest limits. |
| The kernel's identity | `reader/python/spec/kernel-descriptor-v0.1b.txt` | The descriptor (6134 bytes). "This file is the kernel. Its SHA-256 is the kernel's identity." K = sha256 of it. |
| The normative spec | `spec/versions/v0.1b.md` | v0.1b (draft). §2.1 the authority clock (anchors-only, d-020), §3.1 the header, §3.2 the check bits (which do not fit — see §2 below), §5.5 `acknowledges` (d-021). |
| The direction this guide implements | `notes/monoid-steps-laws-128-001.md` (the monoid restatement), `notes/chain-2-4-operations-monoid-steps-001.md` (coded calculations vs live cached results), `notes/zone-walkthrough-first-activation-001.md`, `notes/kernel-direction-brief-001.md`, `notes/log-records-acts-not-calculations-001.md` (candidate P12) | The affirmed order (monoid through steps → laws + 128, co-derived), the finding that the kernel does not build or cache the monoid, and that the log records acts, not calculations. |

## 2. The bit layout of c (resolved)

`c` is 7 bits (0–127). From `header.py` (the bit views and
`position()` at line 160):

```
position(F, S, M, O, R, D) = 64*F + 32*S + 16*M + 8*O + 2*R + D
F = c >> 6 & 1    (bit 6, value 64)
S = c >> 5 & 1    (bit 5, value 32)
M = c >> 4 & 1    (bit 4, value 16)
O = c >> 3 & 1    (bit 3, value 8)
R = c >> 1 & 3    (bits 1–2, values 2 and 4; 0=in, 1=is, 2=may, 3=to)
D = c & 1         (bit 0, value 1)
```

This resolves the earlier uncertainty (what bit 5 is: it is S; R is bits
1–2). `header.py` is the authority — use it, not the summaries.

The header is 30 bits written as 5 symbols of the T1 alphabet (64
symbols, 6 bits each). Field order, most significant first:
`change 1 · c 7 · extended 1 · opens 1 · closes 1 · roles 4 (s o k m) ·
estimate 1 · delta 14` = 30 bits. The phase is the (opens, closes)
2-bit field: sample=(0,0), begin=(1,0), end=(0,1), instant=(1,1)
(`PHASES`, header.py:15). The extended header is 10 symbols (absence
codes 4×3=12 bits + index 12 bits = 24 bits, plus a XOR check symbol).
Note: the spec §3.2 check bits do not fit (the 14-bit delta fills all
30 bits) — this build follows v0.1 (no check bits in the short header;
error detection rests on the seal). Owner to decide (item 11).

## 3. The init sequence, step by step (`Reader.__init__`, kernel.py:129)

In the exact order the code runs it. This is the hard-coded math and
the intake.

1. **Empty.** `self.trace = []`, `self.n = 0`. Nothing exists yet — no
   position, no monoid, no state. Only the code (the functions) and the
   descriptor file.
2. **Load the descriptor.** `raw = descriptor_path.read_bytes()` — the
   descriptor file (`reader/python/spec/kernel-descriptor-v0.1b.txt`).
   Trace event `descriptor.load`.
3. **Hash it: K.** `self.K = hashlib.sha256(raw).hexdigest()`. K is the
   kernel's identity — a 64-hex string. This is the first formula
   enacted at init, and it is the kernel's name. Trace event
   `descriptor.hash`.
4. **The tables (a trace event, not a table).**
   `_ev("tables.build", positions=128, phases=4, seed_kinds=9)`. No
   table is built. The 128 is implicit (the `range(128)` in the law
   check below); the 4 phases are `PHASES` in `header.py`; the 9 seed
   kinds are `SEED_KINDS` (kernel.py:20: principal, boundary, kind,
   pack, book, thing, unit as "record"; item as "resource"; outside as
   "record"). This is the Z2.3 correction from the chain analysis: the
   "table build" is conceptual, not coded.
5. **The move laws.** `_check_move_laws()` (kernel.py:175). The
   generators as lambdas: μ = `c ^ 1` (flip D), ν = `c ^ 8` (flip O),
   σ = `c & ~16` (clear M). For every c in `range(128)`, the six
   relations: μ(μ(c))==c, ν(ν(c))==c, σ(σ(c))==σ(c), and the three
   commutations μν==νμ, μσ==σμ, νσ==σν. That is 128 × 6 = 768
   comparisons. Trace event `laws.moves.check` (positions=128,
   comparisons=768). This *checks* that the generators satisfy the
   monoid's laws. It does NOT build the monoid (see §5).
6. **The operation laws.** `_check_operation_laws()` (kernel.py:182).
   The four operation laws, checked on *toy* data (miniatures, not the
   real state): `is` idempotent (a dict override, `reg == once`); `to`
   legs sum to zero and reverse returns (a toy books dict, `sum ==
   0`); `in` transitive and irreflexive (a toy parent dict + `inside`);
   `may` a fixed point (a toy `closure` function, `closure(cl) ==
   cl`). Trace event `laws.ops.check` (laws=["enclose","call","cross",
   "self-apply"]). The real state is governed by the laws via the
   *effect* code (`_apply`), which implements them.
7. **The resolvers.** `self.resolve_policy`, `self.resolve_pack` (the
   policy and pack resolvers, injected by the caller).
8. **The empty state.** `self.sym` is seeded with the 9 seed kinds
   (`Symbol(kind="kind", owner="kernel", cls=cls)`); `self.roots =
   ()`; `self.log = None`; `self.genesis = {}`; `self.policy = {}`;
   `self.packs = []`; `self.aliases = {}`; `self.invalid = set()`;
   `self.items = {}`; `self.refusals = {}`; `self.members =
   {"auth": {}, "obs": {}}`; `self.reg = {"auth": {}, "obs": {}}`;
   `self.books = {"auth": {}, "obs": {}}`; `self.reserved = {}`;
   `self.grants = []`; `self.scales = {}`; `self.used = set()`;
   `self.readings = []`.
9. **Time and integrity.** `self.unit_seconds = Decimal(1)`;
   `self.time = None`; `self._under_pos = None`; `self.segment = 1`;
   `self.segment_bytes = []`; `self.chain = "0"*64`; `self.seals =
   []`.
10. **Trace event `state.init`.** Init is done. The kernel now exists,
    but it has no log, no roots, no content — only its identity (K),
    its seed kinds, its law checks, and empty state.

## 4. The intake — how the kernel establishes its content

The kernel's content is established in three stages, in order: the
kernel names itself, the log names the kernel, then GENESIS births the
log's content.

1. **The kernel names itself (init, §3 steps 2–3).** K = sha256(the
   descriptor). The descriptor *is* the kernel ("This file is the
   kernel. Its SHA-256 is the kernel's identity.").
2. **The log names the kernel (the preamble).** `open()` reads line 0
   via `_preamble` (kernel.py:248): the line must be exactly
   `STREAM/1 kernel=sha256:{K}`, else `LogError(200, "preamble names
   another kernel")`. So a log is only readable by the kernel it names,
   and the kernel only reads a log that names it. `_account` appends
   the line to `segment_bytes` (for the seal).
3. **GENESIS births the log's content** (`_genesis`, kernel.py:430).
   The first entry (n==1; one GENESIS per log; roots non-empty). Its
   `seed` must be `f"sha256:{K}"` — GENESIS must name this kernel's K
   (else Refusal 200). Its policy pack must be present and complete
   over `POLICIES` (else Refusal 213). Then it sets: `self.policy`
   (the pack), `self.unit_seconds` (from the time-unit), `self.genesis`,
   `self.roots` (canonicalized principals), `self.log` (the canonical
   boundary name). It births the roots (`Symbol`, principal=True,
   born=1) and the log (`Symbol`, born=1), and `self.sym.update(births)`.
   The roots enter the log in `members["auth"]`
   (`members["auth"][root][log] = 1`). It creates `Item(1, c,
   "instant", roots[0], roots[0], body, {}, kind="genesis")`. GENESIS
   has no derived F/S/O (the derive is not run for it; its O is ⊥).
   Note: the code does NOT enforce that GENESIS is at c=0 — it uses
   `entry["h"].c`. The c=0 is a convention from direction 006 (1 unit
   of kind, the mark), not a coded check. See the open questions (§7).
4. **The framing** (`_framing`, kernel.py:254) establishes integrity
   as the log is read: `seal` — hash `segment_bytes`, check it against
   the seal's hash, then `chain = sha256(chain + hash)`, check it,
   advance the chain, clear `segment_bytes`; `segment` — check `prev ==
   chain`, then `segment += 1`; `time` — the anchor, checked not to go
   backwards (the authority clock moves only on a time anchor, §2.1,
   d-020, round 14; an entry's delta orders entries, it does not move
   the clock); `bind` — adopt a pack (policy/classes/aliases/invalid,
   tighten-only); `refused` — record the refusal and advance n.
5. **The replay** (`open`, kernel.py:216; `submit`, kernel.py:329).
   Line 0 → preamble + account. Framing lines (`STREAM/1 ...`) →
   `_framing`. Entry lines → `submit` (or `submit_batch` for a batch,
   all-or-nothing on a deep copy). `submit`: n += 1; `digest =
   sha256(line)`; `_parse`; if "genesis" in the body → `_genesis`,
   else (if no roots yet → Refusal 210) → `_entry`; `_account(line)`;
   trace event `commit`. On a Refusal, record it in `self.refusals`
   and return `Result(accepted=False)`. Submission and replay run the
   same code — that is why replay works: the calculations are
   *derived* from the log by re-running the pipeline, not *read* from
   it (see the log-acts note, candidate P12).

## 5. The entry pipeline (`_entry`, kernel.py:572), step by step

For each accepted entry after GENESIS, in order. (The formulas that
matter are the derive and the continuation check; the rest are the
guards and the effect.)

1. **Parse** (`_parse`, kernel.py:395). Decode the header
   (`hdr.decode` — the 30-bit header → c, phase, roles, estimate,
   delta, absence, index). The body must be canonical JSON
   (`canon.loads_canonical`, else Refusal 100/101) and a dict with
   only `BODY_KEYS`. The role presence bits (`h.roles` vs s/o/k/m in
   the body) must agree (else Refusal 303), and the absence codes must
   agree (a role marked absent must not be present, else Refusal 303).
2. **Names and births** (per relation). Resolve s/o/k/m/src via
   `_resolve` (kernel.py:489): canonicalize the name, apply aliases,
   look it up (in this entry's births or in `sym`), or birth it (via
   `_ensure_kind` + a `Symbol`, with the policy check `births.*` —
   else Refusal 401). The default kind depends on the relation: `to` →
   book/book/unit; `in` → member/boundary/thing; `is` →
   thing/thing; `may` → principal/boundary-or-thing; `src` →
   principal.
3. **Derive F, S, O.** The three formulas, run per entry:
   `F = 1 if "src" in body else 0`; `S = 1 if class(slots["s"]) ==
   "resource" else 0`; `O = 0 if owns(actor, slots["s"]) else 1`.
   (Also: if `h.F == 1` and "src" is not in the body → Refusal 701;
   if "s" is not in the slots → Refusal 501, because O cannot be
   derived.) The 500 check: if `(F, S, O) != (h.F, h.S, h.O)` →
   Refusal 500 (the header disagrees with the log). `part = "obs" if
   F else "auth"`.
4. **Retire** (if "retire" in the body). Checks (the target exists, is
   pending/inprogress and live, same c, same subject, authority) →
   mark it retired, release any reserved quantity.
5. **Continuation links.** If `phase == "end"`: it cites an open
   in-progress begin with the same position (else Refusal 603). Else
   if "cites" is in the body: let `t` be the cited entry and `d = c ^
   t.c`. Then:
   - if `d & ~CONTINUATION_BITS` → Refusal 601, where
     `CONTINUATION_BITS = 0b0011001` (kernel.py:40) = bits D, O, M
     (1 + 8 + 16 = 25). Only D, O, and M may change across a link.
   - if `d & 16` and not (`t.c & 16` and not `c & 16`) → Refusal 601
     (settling goes from pending to committed — M only set→clear).
   - if `d & 16` and `bool(d & 8) != (actor != t.actor)` → Refusal
     601 (a settlement flips O exactly when the other party records
     it).
   - the slots s/o/k must match the cited entry's (else Refusal 601).
   - if `d & 16` → link = "settle" (the target must be pending and
     live; for `to`, the amount must match the cited entry's).
   - elif `d & 1` and `D == 1` → link = "undo" (the target must be a
     live establishment).
   - else link = "same act" if `d == 0` else "other side".
   Else if `D == 1` (and no cites) → Refusal 600 (an undo cites the
   entry it undoes).
6. **Evidence links** (`ev`). `records` / `actuates` / `anticipates` /
   `realises` / `under` / `acknowledges` — each with a bit-level check
   on the cited entry's c (`tF = t.c>>6&1`, `tS = t.c>>5&1`, `tM =
   t.c>>4&1`, `tR = t.c>>1&3`) against the current F/S/M/R. E.g.
   `records`: `tF == 1 and F == 0 and tR == R and tS == S` (a reported
   entry turned into an enacted one of the same relation and class).
   `acknowledges` (§5.5, d-021, round 14): cites a live entry, the
   acknowledger is its actor or holds a grant over its s or o, and it
   is recorded once (a second acknowledgement of the same entry is
   refused 611).
7. **Absences.** The absence codes per role (from the extended header).
8. **Quantities.** `parse_qty` for `to` (the amount `m`) and for `may`
   (the limit `m`); the unit's scale widens as needed.
9. **Guards.** The resource-in-one-boundary rule (702); the
   sufficient-balance rule (703 — available = the book balance minus
   reserved, plus the cited amount when settling; the issuer
   exception); the undo-existence rules (704); the `may`-granting
   authority (705/707, via `_holds` and `_grant_live` with the step
   limit 708); the issuer rule (705 — only a root may make a book an
   issuer); the boundary authority (705); the O==1 authority (705/707);
   the `under`-grant check (610); `_guard_rights` (the recorder's
   rights: 709 to write to the log, 706 to record for another).
10. **Effect.** The kind: pending if M==1, inprogress if
    phase==begin, reading if phase==sample, else establishment. The
    link state transitions: end→done, settle→settled, undo→undone.
    The used markers (records/actuates/acknowledges). The grant uses
    decrement (and the re-grant carving: uses are never multiplied).
    Sample → a reading. M==1 → reserved (for `to`) or pending (nothing
    changes until it is settled). Begin → begun. Else `_apply`.
11. **Apply** (`_apply`, kernel.py:947) — the four state updates:
    `to` → `books[(src, unit)] -= q; books[(dst, unit)] += q` (the
    legs sum to zero, enacted in code; with the settle release and
    the D==1 reversal, where src/dst are swapped and q comes from the
    cited entry); `is` → `reg[(s, o)] = value` (or `None` on
    withdraw, D==1); `in` → `members[s][o] = n` (enter) or `pop`
    (leave, D==1); `may` → `grants.append({...})` (or revoke:
    `g["live"] = False`).

## 6. The monoid, step by step, from absence to mark and onward

What is coded, what is implicit, and what is missing. This is the
heart of the question.

- **Absence.** Before the Reader exists, there is no position, no
  monoid, no state — only the code (the functions) and the descriptor
  file. In the code, "absence" appears as the Header's `absence`
  tuple (the 4 absence codes per role, from the extended header) and
  the Item's `absence` field — that is the absence of a role's value,
  not the derivation's absence. The derivation's absence → mark is:
  absence (nothing) → the mark (c=0, the first position, 1 unit of
  kind).
- **The mark.** c=0. In the code, the mark is enacted by: K (the
  descriptor hash, the kernel's identity) → the preamble (the log
  names K) → GENESIS (the first entry, at c=0 by convention — see §4
  step 3 and §7). The mark (c=0) *is* the monoid's identity element
  (the do-nothing move, `"1"` in `MOVES` in `test_laws.py`). So the
  mark and the monoid's identity are the same position: doing nothing
  from the mark stays at the mark.
- **The generators.** μ = `c ^ 1` (flip D), ν = `c ^ 8` (flip O),
  σ = `c & ~16` (clear M). Defined in `_check_move_laws`
  (kernel.py:175) as lambdas, and in `test_laws.py` (lines 13–15) as
  `mu`/`nu`/`sigma`. They are *functions* (coded calculations),
  defined at init and used only in the check (in the kernel). They are
  NOT stored as values.
- **The relations.** The six assertions over `range(128)` in
  `_check_move_laws` (768 comparisons) — the *check* that the
  generators satisfy the monoid's laws (μ and ν involutions, σ
  idempotent, all three commuting). This does NOT build the monoid.
- **The 8 maps: NOT built in the kernel.** They exist only in
  `test_laws.py` (the `MOVES` dict + `compose`, words of length 4,
  deduped to exactly 8: identity, μ, ν, σ, μν, μσ, νσ, μνσ) and in
  Lean (`Stream.Moves`: `eight_maps`). The kernel never materializes
  them. This is the gap.
- **The image / the continuation rule: NOT built in the kernel.** It
  exists only in `test_laws.py` (the `image` set, the `rule` set,
  `rule == image`, `len(rule) == 128*8 - 64*4` = 768) and in Lean
  (`continuation_is_image`, `continuation_count`). In the kernel, the
  rule is enforced per entry by the bitmask (§5 step 5):
  `d = c ^ t.c; if d & ~CONTINUATION_BITS: raise Refusal(601)`.
  `CONTINUATION_BITS = 0b0011001` (kernel.py:40) *is* the monoid's
  image, compressed into a bitmask — a *coded constant* (a live cached
  value in the code), not a computed table. So the kernel enforces the
  monoid's image *without* building it.
- **The steps: NOT coded as steps in the kernel.** The derivation
  steps (the splits 16→32→64→128, the phase, the crossings, the roles,
  the kind trees) are not functions in the kernel. What IS coded is
  the *result* at init: `SEED_KINDS` (9 kinds), `range(128)`
  (implicit), `PHASES` (4 phases), the law checks. The steps
  themselves (as a generative process) are not in the code.
- **Onward.** Each entry's link is checked against the continuation
  rule (the bitmask); each entry's effect updates the folded state
  (the Books, the Register, the Struct, the grants); the chain
  advances (`chain = sha256(chain + hash)` at each seal). The monoid
  is *used* (via the bitmask) but never *built*. The folded state is
  live within a command and rebuilt by replay on the next command —
  the log file is the only cross-command carrier (see the chain 2–4
  analysis).

## 7. Conclusions for coding (what to implement, in order)

These follow from the affirmed direction (the monoid through the steps
gets us the laws and the 128, co-derived) and from what §6 shows is
missing. They are proposals, not adoptions.

1. **Build the monoid at init, from the generators.** Compose the 8
   maps (by composing words of μ/ν/σ and deduping, as `test_laws.py`
   does), and carry them as a live cached result (e.g. `self.moves`).
   Then verify the relations hold on the *built* monoid (instead of
   only checking the relations on the encoded positions). This makes
   the monoid explicit in the kernel — today it is only implicit.
2. **Generate the positions from the monoid through the steps (the
   new order).** Implement the derivation steps as a generative
   function (the splits 16→32→64→128, the phase, the crossings, the
   roles, the kind trees) that generates the 128 positions from the
   monoid. The table becomes a cache of generated positions (replacing
   the Z2.3 trace event + the implicit `range(128)`). The encoding c
   becomes the naming of generated positions, *after* generation —
   i.e. `position(F, S, M, O, R, D) = 64F+32S+16M+8O+2R+D` is the
   naming function, applied after the positions are generated, not a
   table that is built first.
3. **Derive the continuation rule from the built monoid (the image),
   and use it to enforce the links** — instead of the hard-coded
   `CONTINUATION_BITS` constant. Or: keep the bitmask as the *derived*
   form, but derive it from the monoid at init rather than hard-coding
   it. The bitmask is the image compressed; deriving it from the
   monoid makes the connection explicit and checkable. The 768 count
   is then a check: `len(image) == 768` (and `128*8 - 64*4`, because
   for the 64 positions where M is already clear, σ does nothing, so
   the four maps that include σ collapse onto the four that don't).
4. **Keep the log recording acts, not calculations** (candidate P12).
   The monoid, the steps, and the law checks stay in the kernel (the
   code) and the derivation (the math), re-derived on replay; the log
   records the acts and the outcomes (the seals, the refusal codes,
   the time anchors). Do not write the monoid, the steps, or the
   calculations into the log — that would need a precoded format for
   them, which would be a stipulation.
5. **The init order to code (the affirmed order):** mark (c=0, 1 unit
   of kind) → operations (the four relations + their laws) → monoid
   (build the 8 maps from μ/ν/σ) → steps (generate the positions) →
   laws + 128 (co-derived, verified) → table (cache) → encoding
   (naming). This replaces the current init order, which is:
   descriptor → K → tables.build (trace event) → move-law check →
   operation-law check → empty state.
6. **Decide GENESIS at c=0.** The code currently does not enforce
   that GENESIS is at c=0 (it uses `entry["h"].c`). Either enforce it
   (a Refusal if GENESIS c != 0) or record it as a convention. That is
   a decision for the owner.
7. **Use `header.py` as the authority for the bit layout** (F=bit6,
   S=bit5, M=bit4, O=bit3, R=bits1–2, D=bit0;
   `position = 64F+32S+16M+8O+2R+D`). This resolves the earlier
   uncertainty.

## 8. Open questions (what still needs wrestling)

- The root book's count key shape (still open — see the workshop
  answers and the root-book extension).
- The coordinate-grid test (the remaining 48 coordinate pairs — the
  64-pair test covers 16/64 coordinates).
- The Lean rework (monoid first → steps → 128 → encoding) — offered,
  unselected; the Lean order today is Coordinate → Moves (inverted vs
  the new order). The theorems still hold; the rework is structural.
- Whether to enforce GENESIS c==0 (§7 step 6).
- Item 11 (the check bits — the spec §3.2 check bits do not fit in
  the 30-bit header; the build follows v0.1 with no check bits; the
  owner is to decide).
- d-038 (who may write a time anchor).
- The F3/F4 probe hooks are superseded by reader r3 (see the
  gathering note in the README) — the probe hooks are the prototype,
  preserved as the record, not as current code.
