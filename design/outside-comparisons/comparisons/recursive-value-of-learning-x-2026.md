# Outside comparison — "The Recursive Value of Learning" (X post, attributed to OhWellMike)

- Source row: EXT-SRC-023. Introduced by the owner 2026-12-12 with the
  instruction to log the whole message as an outside source.
- Attributed source: https://x.com/OhWellMike/status/2131529969381564926
- Provenance, stated honestly: text supplied by the owner in chat
  2026-12-12, attributed to that URL, **not independently verified**.
  Web search did not surface the post; x.com could not be fetched from
  here. Author identity beyond the handle in the URL, posting date, and
  whether the supplied text is the whole post or part of a thread are
  all unverified. Read status: `read_in_full` as supplied text only.
- The whole supplied message is preserved verbatim in the Appendix,
  fenced as quoted source material, per owner instruction. It is a
  short claim sheet, not a paper: no proofs, no citations, several
  symbols used before or without definition. Quotation here is for
  registration and audit; no licence is known or claimed.
- Baseline: six-document master overview set; register state stacked
  on the Ball symmetry-breaking branch (EXT-SRC-022, PR #65, main
  `d4d2c65` after atlas PR #64). Merge order: PR #65 first, then this.
- Owner rule recorded 2026-12-12: analysis of submitted sources does NOT happen by default; logging is a given, summary/overview and quick relevance opinion are okay, full analysis only on explicit owner ask. This source is the stated exception: full analysis stands.
- Standing: research guidance only. Registration is not adoption.
  Nothing here is normative for STREAM; v0.1c is draft, not frozen;
  freeze-deferred items (O rule, case mechanism, trait set, launch
  cluster) and d-093 untouched. Probability as kernel work remains
  set aside (EXT-WORK-006); probability-as-view remains parked
  (EXT-WORK-007). This source does not reopen either.

## 1. The source in its own terms

A Bayesian value-of-information claim sheet. System state
Σ_t = (A_t, Θ_t, p_t, D_t, Q_t, U_t): accepted assumptions, modelled
possibilities, belief distribution, evidence, available experiments,
learning mechanism. A hypothesis θ = (h, ξ) splits into a part of
interest h and nuisance ξ (the split is never used again).
Observational equivalence θ ≡_t θ' means identical outcome
distributions under every available experiment q in Q_t. Three nested
classes are asserted, K_t ⊆ I_t ⊆ F_t (invariant / identifiable /
expressible quantities), and then never defined or used again.

Updating is Bayes' rule against the predictive mixture P̄; an outcome
with predictive probability zero is declared to require model
revision rather than an update. Information gain G_t(q) is the
expected KL divergence from predictive to hypothesis-conditional
outcome laws. Bayes risk R(p) is minimum expected loss; immediate
decision value V_t(q) is expected risk reduction from one experiment,
gross of cost. Claims: 0 ≤ V ≤ L·sqrt(G/2) for loss bounded by L;
V > 0 implies G > 0 but not conversely; two experiments can each have
zero immediate value jointly have positive value (synergy).

The "master equation" is a finite-horizon Bellman recursion: J_0 = R(p);
J_{n+1} = min(stop at R(p), best experiment's cost plus expected
J_n of the successor state). W_n = R(p) − J_n is net attainable
improvement within n steps; W is claimed monotone and bounded by R(p),
with W_∞ the limit, and W_n = 0 for the evaluated n does not imply
W_∞ = 0.

Recursive improvement: a candidate learning mechanism U'_t is accepted
only if a valid lower confidence bound b_t on its true net improvement
Δ_t is positive and U'_t is admissible; error allowances α_t are
spent so that the probability of ever accepting a non-improvement is
at most α (alpha-spending / anytime-valid gate).

Weak-signal limit: hidden bit h, observations E_i = h ⊕ N_i with
N_i iid Bernoulli(1/2 − δ) independent of h, 0–1 loss, per-observation
cost k with k/δ² → λ. As δ ↓ 0 the number of observations needed for
a fixed improvement η is Θ(δ⁻²), the two iterated limits of W_n do
not commute, and a closed form w_λ > 0 is asserted via
2xλ + sinh(2xλ) = 4/λ, w_λ = ½·tanh(xλ)(1 − λxλ/2).

Central result: for any λ, any finite horizon H and any ε > 0, some
δ makes one-step gain, one-step value and all W_n for n ≤ H below ε
while W_∞ > w_λ/2 > 0. Slogans close: information ≠ utility,
confidence ≠ truth, accessibility ≠ precision, immediate value ≠
attainable value; recognition ≠ realization ≠ verification; limits of
present evaluation do not establish limits of attainable potential.

Source-layer typing: (i) standard theory restated (Bayesian
experimental design, value of information, Bellman/POMDP recursion,
alpha spending) — sound as far as it goes, see audit; (ii) asserted
theorems without proof (weak-signal closed form, central result) —
one is false as stated, see §2; (iii) slogans — framing, not results.

## 2. Mathematical audit

Verdicts per claim. "Holds" means as stated under the sheet's own
assumptions (coherent Bayes, bounded nonnegative loss, nonnegative
costs, valid conditional confidence bounds).

1. **G is mutual information. Holds.** E_θ KL(P_θ^q ∥ P̄^q) is
   I(θ; e) for e ~ P̄^q, and equals E_e KL(posterior ∥ prior). Sums
   as written assume discrete Θ and outcomes; densities needed in
   general. Unstated, minor.
2. **Bound V ≤ L·sqrt(G/2). Holds, constants right.** |R(p) − R(p')|
   ≤ L·TV(p,p') for 0 ≤ ℓ ≤ L; Pinsker TV ≤ sqrt(KL/2); Jensen over
   outcomes with E_e KL(posterior∥prior) = G. Also V ≥ 0 holds
   (Bayes risk is concave in p; Jensen). In the weak-signal model
   the bound is nearly tight: G_1 = ln2 − H(1/2+δ) ≈ 2δ²,
   V_1 = δ, sqrt(G_1/2) ≈ δ (checked numerically δ = 0.1, 0.01,
   0.001).
3. **V > 0 ⇒ G > 0; converse fails. Holds.** G = 0 forces posterior
   = prior a.s., hence V = 0. Converse counterexample is standard
   (information about a loss-irrelevant component of θ) but the
   sheet gives none.
4. **Synergy. Holds, construction missing.** Standard XOR example:
   θ two uniform bits, loss on guessing parity, q1 reveals bit 1,
   q2 reveals bit 2; V(q1) = V(q2) = 0, V(q1,q2) = 1/2. Note V is
   gross of cost; net synergy needs costs stated, which the sheet
   does not do here.
5. **Bellman recursion, monotonicity, W_∞. Holds with conditions
   unstated.** Needs: cost C(Σ,q) in loss units; Φ^U actually
   producing a successor state of the same form; measurability /
   integrability for the infimum over Q and expectation over e;
   J_n ≥ 0 needs C ≥ 0. Given those, J_n is nonincreasing in n
   (stop option), W_n monotone, bounded by R(p), limit exists.
   W_n = 0 ⇏ W_∞ = 0 is the sheet's real point and is correct in
   this framework (see item 8 for its limits).
6. **Alpha-spending acceptance gate. Holds in shape, conditions
   unstated.** Pr(∃t: a_t = 1 ∧ Δ_t ≤ 0) ≤ Pr(∃t: b_t > Δ_t)
   ≤ Σ_t E[Pr(b_t > Δ_t | G_t)] ≤ E[Σ_t α_t] ≤ α, by union bound —
   provided α_t is G_t-measurable, b_t is a genuinely valid
   conditional bound given everything used to construct U'_t
   (selection effects included), and the loss functional L in Δ_t
   is a fixed true quantity, not re-estimated on the same data.
   L, G_t's contents, and U_adm's origin are undefined in the sheet.
7. **Weak-signal model. Internally consistent.** P(E=1|h=0) =
   1/2 − δ, P(E=1|h=1) = 1/2 + δ; E_i conditionally iid given h,
   not iid unconditionally (correlated through h). Known δ, equal
   priors, fixed h, as stated. Posterior log-odds steps are
   ±log((1/2+δ)/(1/2−δ)) ≈ ±4δ, so Θ(δ⁻²) observations for O(1)
   information is the right scaling, and k = λδ² makes total cost
   O(λ) at that scale. Non-commuting iterated limits follow from
   that scaling. This part is plausible standard asymptotics.
8. **Closed form w_λ > 0 for all λ. Error as stated.** With
   y = λx, the equation is 2y + sinh(2y) = 4/λ and w_λ =
   ½·tanh(xλ)(1 − y/2), so w_λ > 0 iff y < 2 iff λ > 4/(4+sinh 4)
   ≈ 0.128. Numerically (bisection): λ=0.01 → w≈−0.333;
   λ=0.1 → w≈−0.034; λ=0.5 → w≈0.194; λ=1 → w≈0.199;
   λ=2 → w≈0.088; λ=10 → w≈0.0047. As λ→0 (observations nearly
   free) true attainable improvement should approach R(p) = 1/2,
   not go negative. So either the equation or the w_λ formula has
   a typo/sign error, or an unstated λ range applies. The sheet
   supplies no derivation, so the correct form cannot be recovered
   from the source. **Unverified; do not cite the formula.**
9. **Central result. Holds in spirit, gaps as stated.** Given a
   correct w_λ > 0, choosing δ small makes G_1 ≈ 2δ², V_1 = δ,
   and W_H small for fixed H while W_∞ stays bounded below — that
   is the scaling argument. But: (a) it inherits item 8's broken
   constant; (b) horizon H counts Bellman steps, and if Q contains
   batch experiments (many observations as one q, as the synergy
   item itself uses joint experiments), H steps can buy Θ(δ⁻²)
   observations at once and the finite-horizon smallness fails —
   the result needs Q restricted to single observations with
   additive cost, unstated; (c) "k = λδ²" in the central result vs
   "k/δ² → λ" earlier is consistent but exact equality at the
   chosen δ should be stated as a modelling choice.
10. **Dangling apparatus.** K ⊆ I ⊆ F, the (h, ξ) split, A_t, D_t
    and Φ's dependence on U are introduced and never used. The
    recognition/realization/verification slogan is not formalised
    anywhere in the sheet. These are framing, not results.

Summary: the value-of-information core (items 1–6) is standard and
correct with routine conditions; the weak-signal scaling (7) is
plausible; the headline closed form (8) is false as stated for small
λ; the central result (9) is a true-shaped scaling claim resting on
an unverified constant and an unstated single-observation restriction.
This is a claim sheet, not a paper; nothing in it should be cited as
a theorem without a primary source.

## 3. Points of genuine contact with STREAM

- **C1 Parked horizon.** W_n = 0 ⇏ W_∞ = 0 is a precise shape for
  what the parked register already practises: a suggested test with
  no value at the present evaluation horizon is recorded, not
  deleted; set-aside alternatives in the Decisions log are preserved
  for the same reason. The sheet gives language, not a new rule.
- **C2 Recognition / realization / verification** beside lab →
  owner gate → spec: a comparison can recognise a candidate
  analytically long before a lab realises it or vectors verify it.
  STREAM already separates these by standing; the slogan is a
  mnemonic for the separation, not evidence for any candidate.
- **C3 Zero predictive probability → model revision** beside refusal
  codes and unsupported marking: both refuse to absorb an
  impossible-under-current-rules item by silent update. Divergence
  in §4: STREAM's refusal is exact and positioned; Bayes revision
  is a modelling decision with no canonical form.
- **C4 K ⊆ I ⊆ F** beside invariants vs identifiable-from-log vs
  expressible-in-header: a useful three-way question shape (what
  must hold, what a Reader can recover, what the header can say),
  but the sheet never defines its three classes, so this is a
  question prompt only.
- **C5 Observational equivalence under Q** beside Reader views as
  projections, and beside the Ball invariance audit EXT-WORK-038:
  equivalence is relative to the available experiments/views, not
  absolute. Folded into EXT-WORK-038's origin, no new row.
- **C6 Information ≠ utility** beside header check bits: check bits
  carry information whose value is refusal of corruption, not
  decision improvement; G-style accounting would misprice them.
- **C7 Confidence ≠ truth** beside approval attestation: an
  attestation records who approved, in their words; it is not a
  posterior and confers no probability of correctness.
- **C8 Accessibility ≠ precision** beside typed absence: a typed gap
  (withheld / unknown / not-applicable) is accessible as a gap
  without pretending to a precise value.
- **C9 Alpha-spending gate** beside admission guards and attestation:
  both are pre-committed acceptance rules with an error budget
  spent across attempts. STREAM's budget is owner attention and
  approval cards, not α; the shape (decide the gate before seeing
  the candidate) is the contact.
- **C10 Who sets U_adm** beside the owner gate: in STREAM the
  admissible set is set by the owner through Decisions/Backlog,
  not derived from a loss function. Open question Q2.
- **C11 Observation cost C** beside declared-estimate minutes in
  dispatch work: both price inquiry, but STREAM minutes are
  declared estimates, not quantities in books, and no J recursion
  is run over them.
- **C12 Synergy** beside joint probes: replay-order probe
  EXT-WORK-001 plus trace diagram may each look inert alone and
  settle jointly; folded into EXT-WORK-001's origin, no new row.

## 4. Points of sharp divergence — do not force matches

1. **No probability in the kernel.** STREAM verdicts are exact and
   deterministic; beliefs, posteriors and Bayes risk have no kernel
   counterpart. Probability as kernel work is set aside
   (EXT-WORK-006); probability-as-view is parked framing only
   (EXT-WORK-007, origin extended by this comparison).
2. **No utility function; owner is not a Bayes-optimal agent.**
   R, V, J, W all presuppose a loss ℓ and an agent minimising it.
   STREAM decisions are owner judgement under guardrails; importing
   W as a score for parked work would be a category error.
3. **Costs and values are judgement, not book quantities.** Nothing
   in STREAM conserves or balances C against R; the master equation
   cannot be run, only used as a horizon metaphor (C1).
4. **Asymptotics have no finite-128 analogue.** δ ↓ 0, Θ(δ⁻²)
   observations, non-commuting limits: STREAM's state space is
   finite and designed; there is no weak-signal regime in the
   kernel, and the broken w_λ constant (§2 item 8) must not be
   quoted anywhere in STREAM material.
5. **Model revision vs refusal.** P̄(e) = 0 invites revising Θ;
   STREAM refuses at a position and keeps the log. Revision in
   STREAM is a spec round through the owner gate, not an update.
6. **Source standing.** Unverified social-media claim sheet, no
   proof, one false-as-stated formula. Ball was synthesis with
   citations; this is below that standing. Treat slogans as
   slogans.

## 5. Specific insights / questions

### Confirmed resonance

- R1: Parked ≠ worthless, with a horizon index: value at horizon H
  is not value. Already STREAM practice (register, Decisions
  alternatives); the sheet names it cleanly. (C1)
- R2: Gate decided before candidate seen (alpha-spending shape)
  beside attestation/admission discipline. (C9)

### Open question for the owner

- Q1: Should parked work rows carry a horizon/evaluation note
  (what horizon they were last judged at, what would change the
  judgement) — Posture B candidate DC1 below — or is parked
  standing already enough?
- Q2: Is there an α-budget analogue worth naming for approval
  attention (a spent-attention ledger), or does that import
  utility accounting STREAM has refused? (C9/C10)
- Q3: Queue a primary-source check for the weak-signal claim
  (correct w_λ, provenance of the sheet), or leave it as an
  unverified claim sheet with the audit above? Parked as
  EXT-WORK-042 either way.

### Amusing comparison only

- A1: "The limits of present evaluation do not necessarily
  establish the limits of attainable potential" as a motto over
  the parked register. Amusing/framing only; do not build on it.

### Design-change candidates (Posture B, revisionary)

- DC1: Horizon annotation on parked suggested-work rows: two
  optional register fields (last-evaluated horizon/context; what
  evidence would revalue the row), filled only when a row is
  touched. Layer: register/process, not kernel, not Reader.
  Invariants preserved: parked first-class, deduplication,
  owner gate, no scores — annotation is prose, never a W value.
  Change scale minor; reversible (drop the fields). Settling test:
  annotate the Ball and this comparison's parked rows; if the
  annotation changes no triage decision over the next two register
  passes, it is decoration and should be set aside. Owner decision
  Q1 required. Parked as EXT-WORK-041. No other Posture B
  candidate survives: anything importing V/W scoring into triage
  breaks divergence 2.

## 6. Suggested work

- EXT-WORK-041 (parked): horizon annotation sketch for parked rows
  (DC1/Q1).
- EXT-WORK-042 (parked): primary-source / correct-constant check
  for the weak-signal claim (Q3).
- Deduplication: C5 folded into EXT-WORK-038 origin; C12 folded
  into EXT-WORK-001 origin; probability framing folded into
  EXT-WORK-007 origin. No duplicate rows.

## Sources

- Owner-supplied text, 2026-12-12, attributed to
  https://x.com/OhWellMike/status/2131529969381564926 — not
  independently verified; search did not surface it; x.com not
  fetchable from here. Verbatim text in Appendix.
- Standard background invoked in audit (not separately read for
  this pass): Bayesian experimental design / value of information,
  Pinsker's inequality, Bellman recursion, alpha spending. Named
  as standard theory, not cited as sources.
- STREAM baseline: master overview set; Ball comparison
  comparisons/ball-symmetry-breaking-2026.md (stacked branch);
  register rows EXT-WORK-001/006/007/038.

## Register-extraction checklist (completed in the same pass)

- EXT-SRC-023 added; EXT-OBS-185-208 added; EXT-WORK-041-042
  parked; EXT-WORK-001/007/038 origins extended; README counts
  and history updated. Bare EXT ids only. Nothing adopted.

## Appendix — supplied message, verbatim

Quoted source material as supplied by the owner 2026-12-12,
attributed to the URL above, not independently verified. Fenced
exactly as received, including its own source line.

```text
THE RECURSIVE VALUE OF LEARNING

How much potential can remain beyond the horizon of present evaluation?

Σₜ := (Aₜ,Θₜ,pₜ,Dₜ,𝒬ₜ,Uₜ)
θ := (h,ξ) ∈ Θₜ ⊆ Ω
pₜ ∈ Δ(Θₜ)

θ ≡ₜ θ′ ⇔ ∀q ∈ 𝒬ₜ : Pθᵠ = Pθ′ᵠ

𝓚ₜ ⊆ 𝓘ₜ ⊆ 𝓕ₜ

P̄ₜᵠ(e) := ∑θ pₜ(θ)Pθᵠ(e)

P̄ₜᵠ(e) > 0
⇒ pₜᵠ˒ᵉ(θ) := pₜ(θ)Pθᵠ(e)/P̄ₜᵠ(e)

P̄ₜᵠ(e) = 0
⇒ Model revision required.

Gₜ(q) := ∑θ pₜ(θ)Dₖₗ(Pθᵠ ∥ P̄ₜᵠ)

R(p) := infₐ 𝔼θ∼ₚ[ℓ(a,θ)]

Vₜ(q) := R(pₜ) − 𝔼ₑ[R(pₜᵠ˒ᵉ)]

0 ≤ ℓ ≤ L
⇒ 0 ≤ Vₜ(q) ≤ L√(Gₜ(q)/2)

Vₜ(q) > 0 ⇒ Gₜ(q) > 0
Gₜ(q) > 0 ⇏ Vₜ(q) > 0

∃q₁,q₂ :
V(q₁) = V(q₂) = 0
∧ V(q₁,q₂) > 0

────────────────────

MASTER EQUATION

J₀(Σ) := R(p)

Jₙ₊₁(Σ) :=
min{
  R(p),
  inf_{q∈𝒬} [
    C(Σ,q)
    + 𝔼ₑ∼P̄ᵠ Jₙ(Φᵁ(Σ,q,e))
  ]
}

Wₙ(Σ) := R(p) − Jₙ(Σ)

W∞(Σ) := limₙ→∞ Wₙ(Σ)

0 ≤ Wₙ ≤ Wₙ₊₁ ≤ W∞ ≤ R(p)

Wₙ = 0 ⇏ W∞ = 0

────────────────────

RECURSIVE IMPROVEMENT

U′ₜ := Uₜ(Σₜ,Dₜ₊₁)

Δₜ := ℒ(Uₜ) − ℒ(U′ₜ) − cₜ

Pr(bₜ > Δₜ | 𝒢ₜ) ≤ αₜ
𝔼[∑ₜ αₜ] ≤ α

aₜ := 𝟙[bₜ > 0 ∧ U′ₜ ∈ 𝒰ₐdₘ]

Uₜ₊₁ :=
  U′ₜ  if aₜ = 1
  Uₜ   otherwise

⇒ Pr(∃t : aₜ = 1 ∧ Δₜ ≤ 0) ≤ α

Σₜ₊₁ := Φᵁᵗ⁺¹(Σₜ,qₜ,eₜ)

────────────────────

WEAK-SIGNAL LIMIT

h ∼ Bernoulli(½)
Eᵢ := h ⊕ Nᵢ
Nᵢ ∼ᵢᵢ𝒹 Bernoulli(½−δ)
(Nᵢ)ᵢ≥₁ ⫫ h

ℓ(a,h) := 𝟙[a ≠ h]

δ ↓ 0
k/δ² → λ ∈ (0,∞)

2xλ + sinh(2xλ) = 4/λ

wλ := ½ tanh(xλ)(1−λxλ/2) > 0

∀η ∈ (0,wλ) :

N_real(η,δ) :=
min{n : Wₙ ≥ η}
= Θ(δ⁻²)

lim_{δ↓0} lim_{n→∞} Wₙ
= wλ > 0

lim_{n→∞} lim_{δ↓0} Wₙ
= 0

────────────────────

CENTRAL RESULT

∀λ ∈ (0,∞),
∃wλ > 0,
∀H ∈ ℕ,
∀ε > 0,
∃δ > 0, k = λδ² :

G₁ < ε
∧ V₁ < ε
∧ sup_{0≤n≤H} Wₙ < ε
∧ W∞ > wλ/2 > 0

────────────────────

KEY

Σ  System state
A  Accepted assumptions
Θ  Modeled possibilities
Ω  Ambient possibility space
θ  Hypothesis and parameters
p  Belief distribution
D  Evidence
𝒬  Available experiments
U  Learning mechanism
Φ  State transition

𝓚  Invariant quantities
𝓘  Identifiable quantities
𝓕  Expressible quantities

G  Information gain
R  Minimum expected decision loss
V  Immediate decision value
C  Observation cost
J  Optimal expected total loss
W  Net attainable improvement

Δ  Actual net improvement
b  Valid lower confidence bound
α  Cumulative error allowance
𝒢  Pre-evaluation information

δ  Signal strength
k  Cost per observation
λ  Relative observation cost
H  Evaluation horizon
η  Target improvement

Assumptions include coherent Bayesian updating, bounded nonnegative loss, nonnegative costs and valid conditional confidence bounds. The weak-signal result assumes known reliability, independent observations conditional on a fixed hidden state and equal prior probabilities.

────────────────────

Information ≠ Utility
Confidence ≠ Truth
Accessibility ≠ Precision
Immediate value ≠ Attainable value

Recognition ≠ Realization ≠ Verification

An intelligence can recognize an opportunity analytically before acquiring the observations required to realize it.

Every fixed observation budget can reveal arbitrarily little benefit while the attainable long-term benefit remains substantially positive.

The limits of present evaluation do not necessarily establish the limits of attainable potential.

source: https://x.com/OhWellMike/status/2131529969381564926
```
