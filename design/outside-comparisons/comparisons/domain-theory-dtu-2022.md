# Outside comparison — Domain theory (DTU 02245 lecture, Fall 2022)

**Standing.** Research guidance, never normative. Registration is not
adoption; nothing here changes the spec. Full comparison on explicit owner
ask 2026-12-12 ("start domain theory comparison also"), superseding the
summary-level treatment recorded the same day under decision 16. Posture A
(compare as-is) throughout except one Posture B candidate in §4, proposed
and parked; imported ideas propose, the owner disposes. Baseline: main
`5002cfe`, stacked on adaptive-networks comparison PR #76 for register
numbering (merge PR #76 first). Source row EXT-SRC-005; summary-pass observations
EXT-OBS-215 to EXT-OBS-220 stand and are extended, not rewritten.

**Source.** "Domain theory - 02245 - Program Verification - Fall 2022",
lecture-04 notes, https://cmath.eu/02245-F22/lecture-04/domain-theory.html
Course 02245 Program Verification, MSc, DTU; the DTU course page directs
readers to the Fall 2022 edition at cmath.eu and names the lecturer as
Christoph Matheja, whose teaching list includes 02245 under 2022. The
lecture page itself is unsigned, so authorship is verified via course
pages, not a byline. No exact date on the page (Fall 2022 only). No
licence stated anywhere checked: summarize and cite, do not reproduce.
Read in full, every section of the page (306 lines fetched entire, no
truncation). Caveat: text extraction drops some mathematical glyphs
(integer/natural sets, completed naturals), reconstructed from context
where unambiguous. Literature links (Abramsky–Jung, Winskel,
Nielson–Nielson) not followed; they are references, not part of the
lecture, and nothing from them is imported below as if it were in the
source.

## 1. What the lecture actually says

A deliberately minimal, self-described brief summary of only the domain
theory needed for loops and procedures in the course: complete lattices
and fixed-point theorems in service of weakest-precondition (WP)
reasoning. This narrowness is the single most important fact about the
source. It is not a general domain-theory treatment: no directed sets,
no dcpos, no information ordering as a named concept, no function
spaces, no Scott topology, no partial/undefined values, no approximation
ordering on programs. Bottom appears only as least element of a complete
lattice, never as undefined/non-terminating. Any STREAM question needing
directed completeness, information ordering, or partiality must cite a
deeper source (Abramsky–Jung, Winskel), not this page; that follow-up is
parked, not performed here.

### 1.1 Partial orders and the predicate example

Poset axioms (reflexive, antisymmetric, transitive), with predicates
ordered by pointwise implication as the running example: a stronger
predicate sits below a weaker one, incomparable predicates exist, and
the order is about content/strength, not about time or sequence. Bounds,
supremum (least upper bound), and infimum are defined; a supremum, where
it exists, is the least element combining everything below it.

### 1.2 Complete lattices, bottom, top

A complete lattice has suprema and infima for arbitrary subsets, hence
a unique bottom (supremum of the empty set, least element) and a unique
top. Predicates form one; the naturals completed with infinity form
another. Two features matter for STREAM: bottom is *automatic* — present
by definition, carrying no distinctions — and arbitrary collections
*always* have a least combination, so combining never conflicts.

### 1.3 Monotone functions and WP

A monotone function preserves order. The WP transformer is monotone
(proof by structural induction left as exercise): strengthening a
postcondition strengthens (or keeps) the weakest precondition. This is
the lecture's engine: everything downstream depends on monotonicity
holding.

### 1.4 Fixed points: Knaster–Tarski

Fixed, pre-fixed, and post-fixed points defined. Knaster–Tarski: every
monotone function on a complete lattice has least and greatest fixed
points, characterised non-constructively (proof referred to
Abramsky–Jung). Existence is guaranteed by the order structure alone;
no iteration, no convergence rate, no finiteness is claimed.

### 1.5 Continuity and Kleene iteration

Continuous functions are defined as preserving suprema of arbitrary
subsets — stronger than standard Scott continuity over directed sets,
which never appear. Kleene's theorem: for continuous functions the least
fixed point is the supremum of iterates from bottom, the greatest the
infimum of iterates from top, with the explicit warning that the fixed
point may be reached only in the limit (iterating x+1 toward infinity
never arrives). WP continuity is asserted without proof or exercise
marker; the greatest-fixed-point formula is stated under the same
sup-continuity hypothesis with the dual condition unmentioned.

### 1.6 Minute defects, recorded not corrected

Several formal statements contain typos (bound definitions quantify
over the wrong variable, "greatest bound" for greatest lower bound,
supremum construction quantifies over all predicates where the subset is
meant); the no-fixed-point example as extracted is unresolved and
should not be cited; exercises are stated without solutions. None of
this is silently corrected below; where a statement is used, it is the
standard theorem, and the defect is named.

Source-layer typing: the page is teaching material summarising standard
theorems (Knaster–Tarski, Kleene) for a verification course. It is
neither a primary source for domain theory nor a research claim about
logging. Its value here is as a precise, small foil: exact definitions
against which STREAM's different choices become visible.

## 2. Glossary and non-identities

- **Order (lecture)** = strength/information order with incomparable
  elements. **Order (STREAM log)** = append sequence; prefixes are
  comparable by extension. These are different orders on different
  things; "later" is not "more" in the lecture sense. Non-identity.
- **Bottom** = unique least element, automatic, untyped. **Typed
  absence** (STREAM) = multiple recorded kinds of missingness, no
  universal no-information element, no silent default. Deliberate
  opposites, not counterparts.
- **Supremum / join** = least combination, always exists in a complete
  lattice. **View combination / multi-journal merge** (STREAM) = may
  have no least result, may conflict, may be refused. Non-identity.
- **Fixed point** = element mapped to itself, existence by monotonicity.
  **End state / verdict stability** (STREAM) = result of finite replay,
  landing exactly or refusing. No existence theorem transfers.
- **Continuity** = suprema preserved (lecture's strong form).
  **View commutes with log growth** (STREAM question) = an empirical
  probe about projections, not a theorem hypothesis. Analogy only.
- **Weakest precondition** = predicate transformer, monotone.
  **Guard / refusal precondition** (STREAM) = kernel acceptance
  condition with named refusal codes. Shape contact only; WP computes
  predicates, guards admit or refuse acts.
- **Genesis** is not bottom: genesis is an authored first act with
  content (first mark, first quantity), not an automatic least element
  containing nothing. Calling genesis "bottom" would be a verbal
  analogy importing emptiness STREAM deliberately does not have.
- **Sample phase 00** (gauge reading) has no lecture counterpart;
  approximation in the lecture is order-theoretic, sample is a phase
  with distinct treatment. No contact claimed.

## 3. Points of genuine contact (Posture A)

C1. **Incomparability as a named possibility.** The lecture order
routinely has elements neither below nor above each other. STREAM
already meets this shape in view pairs with no least upper bound, in
conflicting reports, and in the parked partial-order view decision.
Contact is structural: a mathematics where "no least combination" is
normal, against any tooling that silently assumes merges always
resolve. (EXT-OBS-217 stands; extended below.)

C2. **Monotonicity as a checkable precondition, and where it fails.**
The lecture makes monotonicity explicit and load-bearing. That
explicitness is the gift: it forces the question "which STREAM derived
functions are monotone in log extension, and which are not?" Append-only
growth is monotone in the log itself; derived state under correction,
revocation, grant withdrawal, and anchor reversal is not — it moves
down while the log grows. A catalogue split along exactly that line is
a real, bounded probe (attaches to EXT-WORK-038, not duplicated), and
its negative half is the sharpest divergence in §4. Earlier polycursion
mapping already flagged this (EXT-OBS-043, EXT-OBS-044); the full read
confirms the lecture offers no nonmonotonic machinery to borrow.

C3. **WP shape beside guard shapes.** WP asks: what must hold before,
for this to be admissible after? Kernel guards ask the same shape of
question per entry, answering with acceptance or a named refusal code
instead of a predicate. The contact is the backward-reasoning shape and
its monotonicity question: if a postcondition strengthens, does the
admissible-before set move predictably? For enacted entries plausibly
yes locally; across revocation, no. Analogy-labelled, probe parked.

C4. **Approximation honesty.** Kleene approximants are labelled as
approximants, with the limit warning stated. STREAM's reported-not-owned
labelling and observation partition make the same honesty move in a
different register: partial/reported content is marked as such and
never silently promoted to owned fact. The lecture's discipline —
never present an approximant as the fixed point — is a confirmed
resonance of method, not of mechanism. Note the measured fence leaks
(FND-051) are exactly approximant-promotion failures in STREAM terms:
reported grants/reserves reaching authoritative state is the analogue of
treating an iterate as the limit.

C5. **Finite height where it genuinely holds.** The 128 positions and
finite logs have finite height, so iteration terminates — the case the
lecture contrasts against limit-only arrival. Replay is finite exact
iteration from genesis that must land on the recorded state or refuse.
Contact is by contrast: STREAM lives in the finite case and therefore
owes exact landing, not convergence language. (EXT-OBS-218 stands.)

C6. **Permission order as a partial order, still not a lattice.**
Polycursion mapping (EXT-OBS-042) recorded grant attenuation as an
order by scope with meets/joins unproved. The lecture sharpens why
"lattice" must not be claimed: completeness would assert arbitrary
grant collections have least combinations, which revocation and
attenuation caps contradict in general. The honest claim remains
poset-shaped, lattice unproved and probably false as stated.

## 4. Sharp divergences — do not force matches

D1. **Monotonicity fails where STREAM is interesting.** Corrections,
revocations, grant withdrawal, conflicting reports, and anchor reversal
make derived state smaller or incomparable under log extension.
Knaster–Tarski and Kleene guarantees therefore do not transfer to
STREAM state derivation. This is the headline divergence
(EXT-OBS-219 stands, confirmed by full read).

D2. **Unique untyped bottom vs typed absence.** Bottom collapses all
no-information into one automatic element. STREAM typed missingness is
the deliberate opposite: kinds of gap recorded at the atomic level, no
supremum-of-empty default silently supplied. Any import of lattice
tooling that supplies bottom by default would erase exactly the
distinctions typed absence exists to keep. (EXT-OBS-216; parked check
EXT-WORK-046.)

D3. **Completeness assumes conflict-free merge.** Arbitrary suprema
always exist; multi-journal merge, batch atomicity, and view
combination in STREAM can conflict, refuse, or have no least result.
Batch all-or-nothing is an atomicity rule, not a join. Views-compose
(parked) is precisely the question completeness would beg.

D4. **Limit vs landing.** Kleene arrival may be limit-only; STREAM
replay must land exactly in finite steps, and refusal is a first-class
outcome with codes, not non-convergence. Verdict stability is measured
by replay probes, not by fixed-point existence.

D5. **No authority, refusal, or identity.** The lecture has no grants,
no principals, no refusal codes, no 128/monoid/Reader contact. Predicates
do not act; entries do. Nothing about who may do what can be sourced
here.

D6. **Continuity stronger than standard, and unproved for WP.** The
lecture's sup-preservation for arbitrary subsets is not Scott
continuity; citing this page for continuity claims about STREAM views
would overclaim twice — wrong strength, wrong subject. View/log-growth
commutation is a probe (EXT-WORK-047), not a citation.

D7. **Observational equivalence is not in this source.** Recursive Value
equivalence-under-queries and Winskel event-structure order are
neighbouring ideas from other comparisons; the lecture contains neither.
Do not cite EXT-SRC-005 for them.

## 5. Specific insights and questions

### Confirmed resonance

- Approximation/partial content must be labelled and never silently
  promoted (C4) — method resonance with reported-not-owned discipline.
- Incomparability and no-least-combination are normal mathematical
  situations, supporting refusal/conflict as recorded outcomes rather
  than merge failures to be papered over (C1, D3).

### Open questions for the owner

Q1. Is the monotone/nonmonotone catalogue of derived functions worth
running as part of EXT-WORK-038, or does the divergence statement alone
suffice?
Q2. Should "no supremum" become explicit Reader vocabulary (a view pair
declared to have no least combination), or stay probe language?
Q3. Deeper domain theory (Abramsky–Jung / Winskel) read at all, or is
the foil value of this minimal lecture enough and the deeper theory
deliberately left unimported?

### Amusing comparison only

- Top of the predicate lattice (the always-true predicate) beside a
  fully permissive grant: verbal only, do not build on it. Grants are
  scoped, revocable acts; top is an automatic element.

### Design-change candidate (Posture B, revisionary)

DC1. **No-supremum / typed-gap annotation on Reader views.** When a
Reader view combination has no least upper bound, or a view rests on a
typed gap, the view carries an explicit annotation saying so, instead
of presenting a merged result or a silent default.
- Layer: profile_reader only. Kernel, encoding, and log untouched.
- Change scale: minor.
- Invariants preserved: append-only log, replay determinism, views
  computed never written back, typed absence kinds uncollapsed, refusal
  codes unchanged. Invariants broken: none identified.
- Reversibility: annotation can be dropped from view rendering without
  touching records; set-aside preserves the probe results.
- Settling test: EXT-WORK-047 probe first — exhibit concrete view pairs
  with no least upper bound over dataset logs; annotation is warranted
  only if such pairs actually occur in Reader use, not by analogy.
- Owner decision required (Q2). Parked as EXT-WORK-050; nothing adopted.

No other Posture B candidate survives: importing lattice structure,
bottom defaults, or fixed-point derivation into kernel or derived state
would break typed absence and nonmonotonic correction semantics, and is
recorded as divergence, not proposal.

## 6. Suggested work — deduplicated, parked

- EXT-WORK-046 (existing, parked): typed absence vs bottom taxonomy
  check. Origin extended by this comparison; not duplicated.
- EXT-WORK-047 (existing, parked): views and suprema continuity check.
  Now also the settling probe for DC1; origin extended.
- EXT-WORK-038 (existing, parked): monotonicity catalogue attaches here
  (C2/Q1); origin extended, no new row.
- EXT-WORK-050 (new, parked, revisionary_candidate/minor): DC1
  no-supremum/typed-gap Reader annotation, gated on EXT-WORK-047
  evidence and owner Q2.
- EXT-WORK-051 (new, parked, compare_as_is): WP-shape vs guard-shape
  mapping note (C3), analogy-labelled, no spec change implied.
- EXT-WORK-052 (new, parked, compare_as_is): deeper domain theory
  scoping — Abramsky–Jung/Winskel read only on explicit owner ask (Q3);
  until then directed completeness/information ordering/partiality
  remain unprobed and uncited from EXT-SRC-005.

Partial-order view and views-compose remain parked owner decisions from
the decision sequence; this comparison informs them (C1, D3) and does
not promote them. Ball lattice-gas/threshold contacts and Winskel
event-structure order are separate comparisons; no rows duplicated.

## 7. Minute findings and unprobed areas

Recorded uniformly in the findings register and as observation rows
EXT-OBS-257 to EXT-OBS-270. Unprobed: lecture slides/code examples
referenced on the course news page (not part of this page); deeper
domain theory beyond the lecture (EXT-WORK-052); whether any STREAM
derived function besides log growth itself is genuinely monotone
(catalogue not run, EXT-WORK-038); concrete no-supremum view pairs over
real Reader views (EXT-WORK-047 not run). Defects in the source (typos,
unresolved no-fixed-point example, unproved WP continuity, dual
condition unmentioned) are recorded in §1.6 and findings, not corrected.

## Sources

- EXT-SRC-005, lecture page as cited in header; read in full
  2026-12-12, summary pass decision 16, full comparison same day on
  owner ask. No licence stated; paraphrase and citation only, no text
  reproduced beyond short technical terms.
- STREAM baseline main `5002cfe`; master set as recorded on the source
  row, plus findings FND-051/FND-054 observation-partition results and
  dataset contact layer where cited. Freeze-deferred items (O rule,
  case mechanism, trait set, launch cluster) and d-093 untouched.

## Register-extraction checklist (completed in the same pass)

- sources.csv: EXT-SRC-005 notes updated (full comparison, baseline);
  read_status unchanged read_in_full; no new source row.
- observations.csv: EXT-OBS-257 to EXT-OBS-270 added, tagged, bare ids;
  EXT-OBS-215 to EXT-OBS-220 stand.
- suggested-work.csv: EXT-WORK-050 to EXT-WORK-052 added parked;
  EXT-WORK-038/046/047 origins extended; dedup stated in §6.
- findings.csv: uniform rows added; numbering checked live before push
  against parallel adaptive-networks comparison and signatures lanes.
- README counts and history updated in the same pass.
