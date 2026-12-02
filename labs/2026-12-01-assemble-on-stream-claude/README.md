# Assemble on Stream

## Question

What would Assemble's services record in Stream logs, how much would that be, which parts of the Stream standard does that exercise or strain, and what should each Assemble service change to use Stream well?

## What was done

- Built `assemble-128-crosswalk.csv` and a readable browser view covering 24 Assemble seam events: 17 candidate positions and 7 explicit gaps. Each candidate shows F/S/M/O/R/D and its proposed meaning; phase remains a separate field. A generator verifies the full 128-row coordinate encoding.
- Reframed the primary view as `view/matrix.html`: a 16-by-8 grid of all 128 coordinate combinations, grouped by F/S/M/O and then R×D. Relation questions and the independent fact/possible and direction axes are visible; proposed verb names are faint lookup references. Assemble events annotate candidate cells, while unassigned cells remain blank.
- Wrote `proposed-128-002/assemble-proposed-128.jsonl` as a synthetic record-level thought experiment. It tests revision-bound review and keeps STAGE (possible, membership unchanged) separate from the unmodelled promotion decision. It is not an implementation of a Stream reader or approved pack.
- Tested the Preparation → Dispatch boundary with two controlled coordinate contrasts: c24→c8 changes only M (possible invitation to actual membership), and c8→c10 changes only R (membership to property claim). The record trace confirms exact question and bundle reviews are independent; changed question content stales the question snapshot/review, and refreshing the composition requires a new bundle review. Evidence run: `20261202T064114138230Z`.
- Tested Dispatch assignment against Mach's execution gate. c8→c12 holds F/S/M/O/D fixed and changes only R (assignment membership to scoped permission). The synthetic record checks refuse execution for assignment alone, a waiting or terminal run, and a mismatched run; exact active approval passes, without conferring Join authority. Evidence run: `20261202T064410620212Z`.

## What was learned

- The first persistent seam experiment (`seams-001`) failed its authorization assertion because the worker created a previously unknown decision object. The log is preserved. `seams-002` first creates the decision as the owner and tests the resulting refusal and reported claim. These are synthetic, asserted identities; see `notes/seams-and-verbs.md`.
- Crosswalk validation caught a mistaken one-bit treatment of relation: the proposed coordinate formula gives relation four values (`in/is/may/to`) and direction one bit. The generator now checks all 128 full headers. The failed first record attempt is retained in evidence run `20261202T063057129735Z`; the corrected proposed-position record test passed as `20261202T063131019913Z`.
- The first matrix-view test (`20261202T063616430717Z`) failed because its generator counted CSV fields instead of positions. That invalid assertion was removed; the generator checks the 128 distinct coordinate keys and emits exactly 128 cells.

## Next

Next test the frozen Dispatch payload and transfer envelope against these relationships, then continue through digest/Join authorization and the distinction between isolated staging, production promotion, Publish release and external delivery. Keep coordinates open when the source contract does not determine a relationship.
