# Outside comparison — Winskel, "On Probabilistic Distributed Strategies" (ICTAC 2015)

**Date:** 2026-12-11. **Source read in full:** `winskel-ictac-2015.pdf` in this folder (downloaded 2026-12-11 from
https://www.cst.cam.ac.uk/~gw104/ICTAC.pdf; included by owner decision
2026-12-12; Glynn Winskel, Computer Laboratory, University of
Cambridge, ICTAC 2015, 20 pp.). **Baselines:** the master overview set in
`../README.md` (master-overview baseline section) — above all `spec/versions/v0.1c.md` (remote main `eb09c64`),
`docs/creation/HANDOVER-2026-12-08.md`, the Architecture and Work Breakdown space,
`design/README.md` + `design/stream/`, the Dec 5 initialization-synthesis lab, and
`reader/python/README.md`.
**Standing of this file:** research comparison only. Winskel is not authority over
STREAM; nothing here is a spec change, a Reader change, or an adoption. Insights are
tagged **confirmed resonance** / **open question for the owner** / **amusing comparison
only**. An analogy is not a claim.

## 1. What Winskel actually says

**Event structures (§2).** A process is modelled as `(E, ≤, Con)`: a set `E` of event
occurrences, partially ordered by `≤` (causal dependency: `e′ ≤ e` means `e` depends on
the earlier occurrence of `e′`), and a consistency relation `Con` of finite subsets that
can occur together. Axioms: every event has finitely many causes; singletons are
consistent; subsets of consistent sets are consistent; down-closure of a consistent set
is consistent. Two events are *concurrent* if `{e, e′} ∈ Con` and neither depends on
the other. A *configuration* is a consistent, down-closed set of events — one possible
partial-order history. Maps of event structures are partial functions taking
configurations to configurations with unique pre-images; they preserve concurrency and
reflect dependency locally. Any map factors into a partial map followed by a total map
(the "projection"); pullbacks of total maps synchronise two processes over a shared interface.

**Distributed games and strategies (§3).** A game is an event structure with a polarity
function (`+` Player, `−` Opponent). Histories are partial orders, not alternating
sequences. Operations: dual `A⊥` (polarities reversed), parallel composition `A ∥ B`
(juxtaposition). A strategy in a game `A` is a total polarity-preserving map
`σ : S → A` from a strategy event structure `S` (the strategy's possibly nondeterministic
plays) to the game. Copy-cat `CC_A` in `A⊥ ∥ A` adds causal dependencies so Player
moves copy Opponent moves; its configurations are exactly those with `x₂ ⊑_A x₁`
(the **Scott order**: increasing means losing Opponent moves and gaining Player moves).
A strategy *from* `A` to `B` is a strategy in `A⊥ ∥ B`. **Composition** `τ ⊙ σ`:
pullback to synchronise over `B`, then **hiding** (projection) of the internal `B` moves.
Two further conditions, **receptivity** (every Opponent move allowed from a reachable
position is present in the strategy, uniquely) and **innocence** (new causal dependencies
only of the form `⊖ → ⊕`, Player awaiting Opponent), are necessary and sufficient for
copy-cat to behave as identity under composition. Deterministic strategies: consistent
Opponent moves entail consistent Player moves; deterministic strategies generalise
functions (strategies generalise relations); copy-cat is deterministic exactly for
**race-free** games. In the purely-Player case, strategies are stable spans and
deterministic strategies recover Berry's stable domain theory.

**Probabilistic event structures (§4).** A probabilistic event structure is an event
structure with a *configuration valuation* `v` from finite configurations to `[0,1]`:
normalised `v(∅) = 1`, with non-negative **drop functions**
`d_v[y; x₁,…,xₙ] = v(y) − Σ(−1)^|I|+1 v(⋃_{i∈I} x_i) ≥ 0` — the drop is the probability
of a result extending `y` and none of the `x_i`. (Abbes noted the same drop condition in
Rohlin 1952.) Valuations on configurations determine continuous valuations on Scott-open
sets, hence probability measures on Borel sets.

**Probabilistic strategies (§5).** The problem: mixing probability (Player's moves)
with nondeterminism (ignorance of Opponent's probabilities). Solution: a configuration
valuation on `S` with **±-independence** — `v(x) = v(y)` when `x ⊆⁻ y` (Opponent-only
extension changes nothing) — so causal independence between Player and Opponent moves
entails probabilistic independence; and the drop condition applied **only to Player
moves** (`y ⊆⁺ x_i`). Composition: `v(z) = v_S((π₁z)₁) × v_T((π₂z)₂)` on the pullback,
then down-closure after hiding. Race-free games are required so copy-cat is deterministic
and gives identities. Result: a **bicategory** of race-free games and probabilistic
strategies (laws hold up to isomorphism); 2-cells are rigid maps with push-forward
`(f v)(y) = Σ{v(x) | f x = y}` pointwise ≤ `v′`; the substructure order `⊴` (rigid
embedding inclusions preserving values) is a large cpo with least fixed points — the
basis for recursion. **Payoff** (configurations → reals; value/minimax; optimal
strategies) and **imperfect information** (masked moves) extend the framework; Blackwell
games are a special case.

**Constructions (§6).** A stable language of probabilistic strategies: dual, parallel
composition, sum `Σ A_i`, probabilistic sum `Σ p_i t_i` (glued on initial Opponent moves,
committing on a Player move), conjunction `t₁ ∧ t₂` (pullback), **copy-cat terms**
`x : A ⊢ g y ⊑_C f x ⊣ y : B` (lifting maps/relations to strategies, incl. injections,
projections, wire splits/joins), **trace/feedback** (copy-cat wiring, coinciding with the
feedback of nondeterministic dataflow when probabilities are ignored), **duplication**
`δ_A : A +/ A ∥ A` (a Player move may copy from either component), and **recursion**
`μ x : A. t` as the `⊴`-least fixed point of `F(X) = t ⊙ (id ∥ X) ⊙ δ`.

**The limitation (§7) and the solution (§8).** Probabilistic duplication fails: for a
game of a single Opponent move, `δ_A` is forced to choose probabilistically between
reacting to the upper or lower copy — each configuration with a Player move gets value
½ — so with one Opponent move there is a 50% chance Player does not react at all, and
`δ_A` is **no longer a comonoid** (associativity fails). Worse, **benign races** are
inexpressible: in the game `⊕` over two `⊖` (Player plays iff Opponent plays one of
theirs), the intuitive winning strategy — watchers racing to play `⊕` — cannot be
expressed; the best expressible strategy wins only half the time (a Nash equilibrium
against a ½ counter-strategy). Cause: traditional event structures allow an event only
one enabling (up to consistency); they do not support **parallel causes**. General event
structures `(E, ⊢, Con)` allow parallel causes but **do not support hiding** (proved by
a counterexample: hiding `b` leaves a configuration set no general event structure can
realise, because the inconsistency is between complete enablings, not events). The
solution (with Marc de Visme): **edc structures** `(P, ≤, Con_P, ≡)` — prime causes
`P` with an equivalence `≡` whose classes are disjunctive events; several prime causes
of one event may be parallel (consistent, causally independent). Edc's support hiding,
general event structures embed in them, probability extends straightforwardly, duplication
is deterministic again (a comonoid), and the usual recursion laws return. The deterministic
strategy for the benign race is drawn as two `⊕` prime causes identified by `≡`, each
depending on one `⊖`.

## 2. Points of genuine contact with STREAM

| # | Contact | STREAM side | Winskel side |
|---|---|---|---|
| C1 | **Unfolding.** The same word names the same move: a compact structure is unfolded into the space of its possible histories. | The unfolding kernel (Nov 29 lab): a small fixed reader learns vocabulary from the record; seed → 128 positions; Stage C 75/75 full-position, 74/75 round-trip. The v0.1c2 seed A1 *generates* the 128/moves/768 from a first distinction. | Petri nets unfold to event structures; trees unfold to plays; configurations are the unfolded histories. (ICTAC §2, p. 2) |
| C2 | **Histories as partial orders vs a sequential record.** Winskel's central move — history as a partial order of dependency, not a sequence — is the sharpest lens on STREAM's most basic choice. | STREAM's log is a **sequential, append-only** record; order in the log is total. But entries carry causal links (`cites`, `under`, `records`, `acknowledges`, continuation cells), so a partial order is *derivable* from a log even though it is not *stored* as one. The note in the polycursion file makes the same point: an entry's log position need not mean its activity caused an earlier-positioned activity. | Configurations inherit a partial order; concurrency is defined, not assumed away. (§2) |
| C3 | **Replay as a fold over histories.** | STREAM replay: stateₙ = apply(stateₙ₋₁, entryₙ); views are pure folds; conformance is same-verdicts + same end state. | A configuration is a state of play; maps take configurations to configurations; the Scott order orders configurations by inclusion. (§§2–3) |
| C4 | **Moves / continuations.** | STREAM's 128 positions with the μ/ν/σ 8-element monoid and 768 legal continuations; continuation cells may differ only in bits 1, 8, 16 (§13.5); moves keep the stem (mask 0x66). | Moves are events with causal dependency; a strategy's event structure is the space of its possible plays; continuation = extending a configuration. (§§2–3) |
| C5 | **Hiding / composition.** | STREAM has hiding-like operations in three places: (i) views are computed from the log, never written back (d-085) — a view hides what it does not show; (ii) batches/contexts hide internal structure behind open/close records; (iii) d-092: the Reader marks entries after a reversed anchor unsupported — a view-level hiding of kernel-verdicts that stand. Composition of logs (grant chains, `under`, evidence links) is synchronisation over shared identities. | Composition = pullback (synchronise) + hiding (project). Hiding is load-bearing: it is what makes strategies compose, and its failure for general event structures forced the invention of edc's. (§§3, 8) |
| C6 | **Duplication / comonoid.** | STREAM has no duplication operation; but it has the neighbouring question of **identical retry**: X1 is a confirmed gap — the kernel supplies only the 611 exact-duplicate refusal, and a domain contract for identical retry is missing (workspace open-questions note §C, not landed). The question "what does it mean to do the same thing twice / in two places" is live in both systems. | Probabilistic `δ_A` fails to be a comonoid (associativity fails; ½ chance of not reacting); in edc's duplication is deterministic and a comonoid again. (§§6–8) |
| C7 | **Copy-cat as identity.** | STREAM's nearest analogue is GENESIS/identity: the log's own origin as the fixed point everything else is checked against; and the 611 exact-duplicate refusal as the "same thing again" rule. No copy-cat construction exists in STREAM. | Copy-cat is the identity for composition; receptivity + innocence are exactly the conditions that make it so. (§3) |
| C8 | **Probability and the estimate mark.** | STREAM has **no probability in the kernel** — but entries can carry `~` estimates on quantities (web Reader: values markable as estimates), and the Reader distinguishes observed vs authoritative state (reported entries are not balance-checked). Probability lives, if anywhere, in views/estimates, never in acceptance. | Probability is a valuation over configurations, with ±-independence separating what Player controls from what Opponent controls. (§§4–5) |
| C9 | **Receptivity / innocence as guard discipline.** | STREAM guards are ordered (702 before 705) and authority is checked on the target; a strategy-like discipline: an entry is accepted only if every guard passes, and refusals are journaled with codes. | Receptivity: every Opponent move allowed from a reachable position must be present. Innocence: new dependencies only `⊖ → ⊕`. (§3) |
| C10 | **Deterministic vs nondeterministic.** | STREAM replay is deterministic: same bytes + policy packs → same verdicts and same whole end state (§10 conformance). Nondeterminism enters only through *which* log is written (recorder choices), never through replay. | Deterministic strategies generalise functions; strategies generalise relations; race-free games make copy-cat deterministic. (§3) |
| C11 | **Payoff / value.** | STREAM has Books (balances, conservation) and grants with limits — quantities with consequences — but no payoff function, no minimax, no "optimal strategy". | Payoff as configurations → reals; determinacy as a value; optimal strategies. (§5.2) |
| C12 | **Recursion / fixed points.** | STREAM's seed A1 is a least-fixed-point-like construction in spirit (tables computed from a first distinction; closure under moves), and the init ledger's readiness predicate `Ready(B,K,L,contracts) = ?` is still OPEN. No recursion operator exists in the kernel. | Recursion via `⊴`-least fixed points on the large cpo of strategies; the unfolding law holds by definition. (§6) |

## 3. Points of sharp divergence — do not force matches

1. **Sequential log vs partial-order history.** This is the fundamental difference.
   STREAM stores one total order (the log) and derives causality from links; Winskel
   stores the partial order itself (configurations) and derives sequences as linearisations.
   A STREAM log has a *position* for every entry; a Winskel configuration has no positions,
   only dependency. Do not claim STREAM "is" an event structure — at most, a *view* of a
   STREAM log (entries + `cites`/`under` links) could be *presented* as one, and that
   presentation has not been built or checked.
2. **No probability in the STREAM kernel.** Winskel's whole second half (valuations,
   drop functions, ±-independence, probabilistic composition, the bicategory) has no
   STREAM counterpart. STREAM's `~` estimates and observed/authoritative split are
   bookkeeping distinctions, not a probability measure. The duplication failure (½ chance
   of not reacting) is a phenomenon of *probabilistic* strategies; STREAM's duplicate
   handling (611) is about *identical bytes*, a different question.
3. **No Player/Opponent, no polarity, no winning.** STREAM roles F/S/O, books, grants,
   roots, issuers, packs have no Winskel analogue. Polarity (`+`/`−`) is not F/S/O:
   F is frame/world (enacted vs reported), S is sign/substance (record vs resource class),
   O is self/other (owner vs actor). Mapping Player→actor and Opponent→"the world" would
   be a pun, not a correspondence. There is no payoff, no winning condition, no minimax in STREAM.
4. **Fixed 128-position kernel vs open-ended event sets.** STREAM's kernel is a fixed,
   finite, enumerated space (128 positions, 8 moves, 768 continuations) with a hashed
   identity; Winskel's event structures are arbitrary (possibly infinite) sets with
   structure. STREAM proves things by exhaustion over 128 cells (Lean, `test_laws.py`);
   Winskel proves things structurally. The finiteness is STREAM's strength and its limit.
5. **Authority and grants have no analogue.** Grants, `for` attribution, revocation,
   deference warnings (9xx), anchor authority, issuers, packs — the entire §6 of v0.1c —
   is governance machinery with no counterpart in games/strategies. Conversely,
   receptivity/innocence are *conditions on strategies*, not guards on entries.
6. **Hiding is different in kind.** In Winskel, hiding removes internal moves from the
   *structure being composed* and must preserve the structure class (hence edc's). In
   STREAM, "hiding" is a *view* operation (d-085: views computed, never written back) or
   a Reader marking (d-092); the log itself is never hidden from. The edc problem (hiding
   breaking the structure class) does not arise in STREAM because STREAM never hides from
   the log — but the *question* it raises (does a view compose?) is live (see §4).
7. **Unfolding means different things.** Winskel's unfolding: a net/tree → its event
   structure (histories). STREAM's unfolding: a seed/first distinction → the 128
   positions and their laws (the *vocabulary*). One unfolds behaviour; the other unfolds
   the coordinate system. The shared word is a resonance, not an identity — and the
   STREAM init ledger is careful to mark which steps are derived vs assumed (zones A–H).

## 4. Specific insights / questions

### Confirmed resonance
- **R1 — Unfolding as the shared image.** Both projects unfold a compact beginning into
  the space of what can happen, and both treat the unfolded form as the thing to reason
  about. STREAM's seed A1 (tables generated, not typed) and Winskel's unfolding of nets
  to event structures are the same *move* at different levels. This resonance is real
  but does not license importing Winskel's definitions.
- **R2 — History is a partial order; a log is a linearisation.** The polycursion note
  already records this: log position ≠ causation. Winskel gives the precise language
  (configurations, concurrency, down-closure) for saying it. The resonance is confirmed
  as *language*, not as a STREAM result.
- **R3 — Hiding is load-bearing for composition.** Winskel shows that composition without
  a good hiding operation breaks (general event structures). STREAM composes things too
  (grants, batches, evidence links, views) and has never stated a hiding/composition law
  for views. The resonance is that the *question* is the same shape.

### Open question for the owner
- **Q1 — Should a STREAM log have a derived partial-order view?** I.e. a view that
  presents entries + their `cites`/`under`/continuation links as a configuration-like
  partial order, with concurrency = "neither depends on the other". This would make R2
  checkable rather than asserted. It is a Reader/view question (d-085 territory), not a
  kernel change — but whether such a view is *wanted* is the owner's call. (Touches the
  nine Dec 6–10 labs' "Reader crosswalks" topic, currently unreviewed.)
- **Q2 — Do STREAM views compose?** If view V₁ hides X and view V₂ hides Y, is there a
  law for the composed view — and can a view hide something the kernel needs? Winskel's
  edc lesson is that hiding can break the structure class; STREAM's views are computed,
  never written back, so the breakage would show up differently (a view that cannot be
  recomputed, or two views that disagree). Worth one probe, not a design.
- **Q3 — Parallel causes and the X1 gap.** Winskel's benign race (two watchers racing to
  play one move) is the *positive* form of STREAM's identical-retry gap (X1: what does it
  mean for the same act to be recorded twice / by two recorders?). In STREAM the kernel
  refuses exact duplicates (611); the domain contract for "same act, two causes" is
  missing. Is there a benign-race case in STREAM — two recorders racing to record the
  same act, where either cause suffices — and should it be expressible? This is the
  sharpest question the paper raises for STREAM, and it needs the owner's framing before
  any probe: is "two causes, one entry" a thing STREAM wants?
- **Q4 — Does replay order change the result for independent paths?** (Also one of the
  polycursion tests.) STREAM replay is sequential and deterministic; but if two entries
  are causally independent, does swapping them change verdicts or end state? The kernel
  has never been asked. A probe over the v0.1c vectors (swap independent entries, compare
  end-state hashes) would answer it for the tested cases — and would be the empirical
  companion to Q1.
- **Q5 — Receptivity as a Reader property?** Winskel's receptivity (every allowed
  Opponent move is present) has a Reader-shaped echo: does the Reader offer every
  entry the kernel would accept from a given state, or does it hide acceptable moves?
  The v0.1b Reader's composer offers "next unlogged form" over 512 forms; whether that
  offer is *complete* (receptive) is unexamined. A check, not a change.

### Amusing comparison only
- **A1 — Player/Opponent as granter/grantee.** Tempting, wrong: grants are not games,
  there is no payoff, and the Opponent in Winskel is a *team* with its own strategies.
  Amusing; do not build on it.
- **A2 — The Scott order vs Books.** `x₂ ⊑_A x₁` (losing Opponent moves, gaining Player
  moves) *looks* like a balance going down on one side and up on the other. It is not:
  the Scott order orders configurations by inclusion; Books conserve quantities across
  legs. The resemblance is visual only.
- **A3 — Copy-cat as GENESIS.** Copy-cat is the identity for composition; GENESIS is the
  origin every entry is checked against. Both are "the thing that makes everything else
  work" — and that is where the resemblance ends.
- **A4 — The ½ duplication failure as a STREAM estimate.** The probabilistic `δ_A`
  assigning ½ to a Player move is *reminiscent* of STREAM's `~` estimates, but one is a
  probability measure over configurations and the other is a mark on a quantity. Do not
  conflate them.
- **A5 — Payoff/minimax as "the value of a log".** Winskel's optimal strategies and
  STREAM's "what is a log worth" are different questions; STREAM has no value function
  over configurations, and inventing one would be a new project, not a comparison.

## 5. What to check next (if the owner wants to pursue any one thread)

1. **Parallel causes vs STREAM batch/duplicate handling (Q3, sharpest).** Read the
   nine Dec 6–10 labs' "unsupported Reader entries" and "Reader crosswalks" material
   once integrated; then draft one probe: two recorders, same act, two causes — what
   does the v0.1c kernel do today (611? both accepted? second refused?), and what *should*
   it do? Owner framing first; no kernel change from this file.
2. **Hiding vs Reader profiles (Q2).** State the composition question for views
   precisely (d-085): define two views, compose them, check recomputability and agreement.
   A paper probe, no code, until the owner wants it built.
3. **Event-structure unfolding vs kernel replay (Q1, Q4).** Build (or specify) the
   derived partial-order view of a log: entries as events, `cites`/`under`/continuation
   as `≤`, conflict as refusal-incompatibility. Then run the replay-order probe (swap
   independent entries; compare end-state hashes) over the 52 v0.1c vectors. This is the
   most directly testable thread and the best first step if only one is pursued.
4. **Receptivity of the Reader composer (Q5).** Check whether the v0.1b Reader's
   512-form composer offers every kernel-acceptable next entry from a given state.
   A completeness check on existing code, not a redesign.
5. **Probability — do not pursue as kernel work.** If probability ever enters STREAM,
   it enters as a view/estimate discipline (the `~` mark, observed vs authoritative
   state), never as kernel acceptance. Any probabilistic-strategy thread should be
   framed as "what would a probabilistic *view* be" and kept out of §13.

## 6. Paths through the schema (framing)

Per the path-schema proposal, this comparison is a set of paths, not a verdict. Each
path states its question and intended capability, its layer, what was predicted, what
actually happened, and what it does and does not establish. Evidence tags: Winskel's
claims are *source inspection* of ICTAC 2015 (read in full); STREAM claims are
*normative spec rule* (v0.1c, where cited) or *source inspection* (READMEs, comparison);
everything not yet run is *hypothesis/open question*. No interpretation here borrows
the standing of a normative rule or a test observation.

| Path | Question + intended capability | Layer | Predicted vs actual | Establishes / does not establish |
|---|---|---|---|---|
| PATH-WIN-001 — unfolding | Is "unfolding" the same move in both projects? Capability: a shared vocabulary for beginnings. | Combinatorial/mathematical | Predicted: the word marks the same move. Actual: the *move* is shared (compact beginning → space of histories); the *object* differs (behaviour vs coordinate system). | Establishes: a confirmed resonance (R1) as language. Does not establish: any shared definition or any STREAM change. |
| PATH-WIN-002 — history shape | Is a STREAM log a partial-order history? Capability: read causality out of a log. | Encoding/spec → profile/Reader | Predicted: causal order is derivable from links. Actual: links exist (`cites`/`under`/continuations); no derived partial-order view exists. | Establishes: the Q1 question + a testable probe (Q4). Does not establish: the view, or that log position means causation — that is the error the path exists to prevent. |
| PATH-WIN-003 — hiding/composition | Do STREAM views compose, and can hiding break them? Capability: views that can be combined safely. | Profile/Reader | Predicted: hiding is a view operation in STREAM, so Winskel's breakage does not arise. Actual: views are computed, never written back (d-085) — but composition of views has never been stated or checked. | Establishes: the Q2 question. Does not establish: any composition law — that needs a probe (two views, composed, checked for recomputability). |
| PATH-WIN-004 — parallel causes | Can two causes produce one entry? Capability: express benign races / identical retry honestly. | Kernel/runtime | Predicted: STREAM's duplicate rule (611) answers this. Actual: 611 refuses exact duplicates; the "same act, two causes" contract (X1) is a confirmed gap. | Establishes: the sharpest question in the paper (Q3). Does not establish: any kernel rule — owner framing comes first. |
| PATH-WIN-005 — replay order | Does swapping independent entries change the result? Capability: know when order matters. | Kernel/runtime | Predicted: order-independence for independent paths. Actual: untested; replay is sequential and deterministic. | Establishes: a probe (swap entries, compare end-state hashes over the 52 v0.1c vectors). Does not establish: order-independence until the probe runs. |
| PATH-WIN-006 — probability | Does probability belong anywhere in STREAM? Capability: keep the kernel free of probability while naming where estimates live. | Semantic → profile/Reader | Predicted: probability has no kernel counterpart. Actual: confirmed — no valuation, no payoff, no minimax in v0.1c; estimates live in `~` marks and observed/authoritative state. | Establishes: a boundary (probability as view/estimate discipline only). Does not establish: any probabilistic view — that would be a new project. |

Starting conditions for these paths, tagged: Winskel's text read in full (**given**);
v0.1c as the normative baseline (**spec-required** where cited, remote main `eb09c64`);
the nine Dec 6–10 labs unreviewed (**unknown** — PATH-WIN-002/003 touch their
"Reader crosswalks" topic, which cannot be used until integrated); the derived
partial-order view does not exist (**unknown**, not a premise). The pilot discipline
applies: pursue one path (PATH-WIN-005 is the most directly testable; PATH-WIN-004 the
sharpest) before opening the next.
