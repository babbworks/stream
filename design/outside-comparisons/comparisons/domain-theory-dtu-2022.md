# Domain theory (DTU 02245 lecture) — full-read summary (EXT-SRC-005)

**Standing.** Research guidance, never normative. Registration is not
adoption; nothing here changes the spec. Summary-level only under the
owner rule of 2026-12-12: full read completed (decision 16), summary and
quick relevance opinion recorded, full origami-style comparison only on
explicit owner ask. Posture A (compare as-is) throughout; no Posture B
candidate proposed. Baseline: main `947ba91`.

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
lecture.

## Summary in its own terms

A deliberately minimal, self-described brief summary of only the domain
theory needed for loops and procedures in the course: complete lattices
and fixed-point theorems in service of weakest-precondition (WP)
reasoning. Not a general domain-theory treatment: no directed sets, no
dcpos, no information ordering as a named concept, no function spaces,
no Scott topology, no partial/undefined values, no approximation
ordering on programs. Bottom appears only as least element of a
complete lattice, never as undefined/non-terminating.

Sections read: introduction (fixed points for loops/procedures);
partial orders (poset axioms; running example predicates ordered by
pointwise implication); bounds, supremum, infimum; complete lattices
with unique bottom and top (predicates form one; naturals completed
with infinity); monotone functions (WP transformer monotone, proof by
structural induction left as exercise); fixed, pre-fixed and post-fixed
points; Knaster–Tarski (every monotone function on a complete lattice
has least and greatest fixed points, characterised non-constructively;
proof referred to Abramsky–Jung); continuous functions, defined as
preserving suprema of arbitrary subsets — stronger than standard Scott
continuity over directed sets, which never appear; Kleene's theorem
(least fixed point as supremum of iterates from bottom, greatest as
infimum of iterates from top; explicit warning the fixed point may be
reached only in the limit, e.g. iterating x+1 toward infinity);
literature pointers. Exercises stated without solutions, including
identifying bottom/top of the predicate lattice.

Minute defects noted, not silently corrected: several formal statements
contain typos (bound definitions quantify over the wrong variable,
"greatest bound" for greatest lower bound, supremum construction
quantifies over all predicates where the subset is meant); the
no-fixed-point example as extracted is unresolved and should not be
cited; WP continuity asserted without proof or exercise marker; Kleene
greatest-fixed-point formula stated under the same sup-continuity
hypothesis with the dual condition unmentioned.

## Quick relevance opinion (summary level)

A thin slice of domain theory, valuable as a precise foil, not a model
to import.

Contacts and divergences, analogy-labelled: the lecture order is an
information/strength order with incomparable elements and suprema as
combining content, whereas log order is a single exact append sequence
where prefixes are comparable by extension — later in the log is not
more information in the lecture sense, and conflating them is the trap
this source helps name. Bottom is a unique least element automatically
present in any complete lattice, carrying no distinctions; STREAM typed
absence is the deliberate opposite — multiple recorded kinds of
missingness, no universal no-information element, no silent default.
Complete lattices assume arbitrary collections always have a least
combination, i.e. merges never conflict; Reader views are projections
over a finite exact log, view pairs may have no least upper bound, and
continuity poses the usable question whether a view commutes with log
growth. Kleene approximants reach a fixed point characteristically only
in the limit; replay is finite exact iteration from genesis that must
land on the recorded state — the finite-height case the page contrasts
against. Sharpest divergence: everything depends on monotonicity, while
STREAM derived state is deliberately nonmonotonic (corrections,
revocations, grant withdrawal make derived state smaller; the log only
grows, interesting derived functions move down). Fixed-point guarantees
therefore do not transfer to STREAM state derivation. Finite 128
positions have finite height but are exact coordinates, not lattice
elements; grants/authority have no counterpart in the page.

Net: record the divergences, especially monotonicity and untyped
bottom; anything needing directed completeness, information ordering or
partiality must cite Abramsky–Jung or Winskel, not this source.

## Minute findings and unprobed areas

Recorded uniformly in findings register (FND-042 to FND-044) and as
observation rows EXT-OBS-215 to EXT-OBS-220. Parked work:
EXT-WORK-046 (typed absence vs bottom taxonomy check), EXT-WORK-047
(views and suprema continuity check); monotonicity catalogue attaches
to EXT-WORK-038, replay/Kleene contrast attaches to the replay probe,
neither duplicated. EXT-WORK-020 dispositioned done by this read
together with the adaptive networks read. Unprobed: lecture slides/code
examples referenced on the course news page, not part of this page.

Owner question: is a full comparison wanted for this source, or is
summary-level enough?
