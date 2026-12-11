# Finite model sensitivity of candidate seed terms

## Question and scope

Do the candidate term equations `X(X(x)) = x` and `C(C(x)) = C(x)` force the four ordered products and their crossed forms to have distinct semantic values, or do those distinctions depend on the selected interpretation? This is a bounded model-theory probe of the existing seed workbook and `finite_seed_enumerator.py`, not a STREAM semantics or conformance oracle.

## Complete finite search under explicit assumptions

The carrier is `{0,1}`. `M` is either carrier value. `X` is any total unary involution. `C` is any total unary idempotent function. `P` is any total binary operation, with no equations imposed. The eight terms follow the existing workbook's syntax representatives: `P(M,M)`, `X(P(M,M))`, `P(M,X(M))`, `X(P(M,X(M)))`, `P(C(M),M)`, `X(P(C(M),M))`, `P(C(M),X(M))`, `X(P(C(M),X(M)))`.

This search is exhaustive for those assumptions: there are two choices for M; exactly two unary involutions on a two-element carrier; exactly three unary idempotents; and 16 total binary operations. Thus it enumerates `2 × 2 × 3 × 16 = 192` algebras. No random sampling is used. `finite_model_enumerator.py` generates the cases and summaries; table encodings list function outputs in argument order `0,1` for unary functions and `(0,0),(0,1),(1,0),(1,1)` for P.

## Results

- The eight syntax forms have either one or two distinct semantic outputs in every enumerated model: 80 models yield one output and 112 yield two. No model distinguishes all eight forms.
- For each of the 28 pairs of syntax forms, some allowed models equate the pair and other allowed models distinguish it. Pair separations range from 32 to 96 of the 192 models. Therefore none of the pairwise distinctions is invariant across this full model class.
- Each sampled operation-order comparison also has both outcomes: `C(X(M))` vs `X(C(M))` differs in 64 models and agrees in 128; crossing the whole product vs its left operand differs in 48 and agrees in 144; swapping the two arguments in `P(M,X(M))` differs in 48 and agrees in 144.

These findings show that the two equations plus the selected two-element carrier do not determine the candidate labels or order behavior. They do not refute a particular intended interpretation, since the source may impose additional equations, types, or a richer carrier. Nor does the absence of an eight-way distinction show that the syntax terms are identical: the existing rewrite system keeps them structurally separate while interpretations can collapse them.

## Evidence and reproducibility

- Generator: [`finite_model_enumerator.py`](../experiments/context_probe/finite_model_enumerator.py)
- All 192 rows: [`finite_model_cases.csv`](../experiments/context_probe/finite_model_cases.csv)
- Aggregate counts: [`finite_model_summary.csv`](../experiments/context_probe/finite_model_summary.csv)
- Source assumptions and current probe: `docs/creation/process/seed-workbook.md` and `docs/creation/process/probes/finite_seed_enumerator.py`

The generator was run directly as an analysis, not as a test suite. The resulting CSVs were checked for parseability, row width, model count, and aggregate counts. That verifies the artifact's internal enumeration and accounting under its stated model class; it does not validate the appropriateness of the assumptions or derive the STREAM relations.

## Stage B implication

This adds finite countermodels to the Stage B evidence: candidate structural normal forms and labels are not forced by the currently stated equations alone. A stronger claim requires source or owner selection of operand/result sorts, a total meaning for `combine`, a carrier and equality, and any additional equations. Then each edge can be classified as proved from those axioms, dependent on a named assumption, or empirical. The breadth gate remains partial; this probe does not generate the full distinction tree, prove any edge necessary, establish inaccessible semantic leaves, or settle larger-carrier and alternate-algebra behavior.

## Decision and limits

Retain the enumeration as a conditional falsification aid for unqualified claims that the two equations alone force the candidate distinctions. Do not promote the candidate labels, narrow the carrier in the standard, or count these outputs as relation witnesses. No canonical design, runtime, or owner state is changed.
