# First-kind frontier and claim-reference audit

## Question

Does the initialization master ledger resolve the first `kind:Ref` needed by the candidate `assert_claim` action, or define the action's “admissible references” condition?

## Evidence

The handoff's `stream-init-ledger.xlsx` has a `First kind frontier` worksheet (8 nonempty rows: header plus seven candidates/status rows). The ODS/XLSX saved-content comparison in `master-ledger-readiness-crosswalk.md` found no nonblank cell differences, so the worksheet contents are also represented in the ODS snapshot. Its rows say:

| ID | Candidate | Status | Explicit open dependency |
|---|---|---|---|
| K-PROP1 | Treat predicate identity or canonical operation as the kind (`κ = k_M`) | Candidate | What makes predicate identity stable across readers? |
| K-PROP2 | Treat the first kind as a property of kind (`property(κ)=k_M`) | Candidate | Requires a kind identity and property relation; risks presupposing the first kind |
| K-PROP3 | Treat the kind as a recognition/classification rule (`recognizes(x,κ)=k_M(x)`) | Candidate | Requires a recognized domain and criterion; asks where κ comes from and whether it differs from `k_M` |
| BRIDGE | Map a proposed predicate result into `in(s,B)` | Open | Role mapping/reference/current state and historical mapping are still proposals |
| TYPE | Treat a call as yielding a predicate | Open | Mark/predicate sorts and construction rule are missing; self-application may be undefined |
| EQUIV | Identify `in` and `is` on one binary witness | Conditional | Same truth on one witness does not prove general relation/update equivalence |
| UNIT | Derive an initial “one” | Open | Identified occurrence, counting or intrinsic unit rule; count, truth bit and Book balance differ |

Candidate seed 15 §8.4 and its extension 16 §4 define `says(Credential,Ref,Ref,Bytes)` and an `assert_claim` action whose guard requires an authenticated caller and “admissible references.” The first-kind worksheet supplies candidates for how a kind/predicate might be grounded, but selects none, and does not define that guard. Note 16's L:1–L:16 transcript includes the `says` relation and action in its foundation bundle but never invokes `assert_claim`.

## Finding

The earlier claim-trace gap is confirmed and can now be stated precisely: the documents propose several possible foundations for a first kind, but do not select or execute one, and they do not specify the `Ref` admissibility predicate required by `assert_claim`. The candidate protected-move transcript does not depend on a claim being made, so its success path does not fill this gap.

The three K-PROP alternatives are not necessarily mutually exclusive at all levels; for example, an operation identity could identify a predicate whose instances are later classified by a rule. The workbook does not provide a dependency proof or a unique crosswalk that establishes such a composition. Do not infer compatibility or equivalence from their numbering.

## Evidence needed

A source-approved or explicitly scoped candidate must identify the first kind/predicate with stable cross-reader identity, define its type and applicability, specify what “admissible” means for subject and kind references, and show a first `assert_claim` accepted and refused under prefix-effective rules. Any derivation must expose its supplied carrier, identity, predicates and initial state, and distinguish a computed witness from a semantic or owner-intended “first kind.” Then test the same definition, claim and refusals in at least two readers once a canonical representation exists.

## Status

Source-audited. The master ledger preserves three candidate paths but leaves all open/conditional; first-kind grounding and claim-reference admissibility remain unresolved. No path is selected.
