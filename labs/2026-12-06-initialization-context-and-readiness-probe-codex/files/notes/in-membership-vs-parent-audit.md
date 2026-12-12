# General IN membership versus bootstrap parenthood

## Question and status

Does the bootstrap transcript's `parent(Ref,Ref)` relation establish the semantics of STREAM's general `IN` family? This is a source audit, not a policy selection, implementation, or conformance result.

## Source evidence

- Note 12 §4 defines `IN(subject member, object boundary)`: `into` opens membership and `out` closes a matching membership. It calls for an appended membership edge with effective interval and provenance, refuses unmatched closes, refuses cycles where the kind declares acyclic containment, and permits overlapping membership only under declared policy.
- Note 16 §4 declares a narrower bootstrap base vocabulary: `entity(Ref)`, `boundary(Ref)`, and `parent(Ref,Ref)`. Its rules derive `in(x,y)` from `parent(x,y)` and transitive `in(x,z)` through a parent chain. The attach guard requires no current parent and no cycle. The move trace replaces one exact parent occurrence.
- Note 16's trace distinguishes immediate parenthood from transitive containment and reports membership intervals/deltas for the particular move. It does not define a general temporal-membership operator, multiple-parent policy, or arbitrary membership graph.
- Note 18 §7 treats a declared single-parent forest and bounded ancestor traversal as one smaller candidate. §8 explicitly says multiple-parent organizational membership and arbitrary graph reachability need additional constructions; §9 defers choosing the recursive-closure or bounded-traversal approach pending those cases.
- Note 19 §4 says the relation families overlap conceptually (IN can be represented as an IS observation under a characteristic predicate) while still selecting distinct operational contracts. That observation does not equate the parent forest with all IN semantics.

## Finding

The corpus supports a distinction between (a) a candidate general `IN` operator whose membership occurrences have time/provenance and whose topology/overlap constraints are kind policy, and (b) the bootstrap transcript's structural `parent` relation, constrained to one current parent per node and acyclic ancestry. `parent` is a demonstrated structural subset and query basis for transitive containment in that transcript; it is not evidence that general IN is a forest or that every membership is parenthood.

The note 16 word `in` names a derived containment predicate in the transcript. It should not be assumed to mean the full note 12 operator contract. Likewise, direct parenthood, transitive containment, and temporal membership are different query meanings, as note 16 itself observes.

## Unresolved policy and evidence gaps

No policy is selected here for whether a particular IN kind permits multiple simultaneous boundaries, overlapping intervals, nested memberships, or cycles. The source text requires such policy to be declared where relevant but does not supply a complete kind-by-kind table. No source establishes the treatment of possible-mode membership, interval boundary conventions, concurrent open/close events, or exact identity rules for matching a close beyond the general requirement to close a matching membership.

A sufficient next conformance set should separately exercise: exact-occurrence close and unmatched close; multiple memberships under both an explicitly permitting and an explicitly forbidding kind; overlapping and disjoint effective intervals; cycle refusal only for an acyclic kind; direct-parent versus transitive-containment queries; and possible membership isolated from actual membership. Expected outcomes need owner-approved policy and exact interval/matching rules before they can be normative tests.

## Decision record

- **Decision:** Treat the single-parent forest as transcript-specific evidence, not as the general IN contract.
- **Why:** Notes 12, 16, and 18 state materially different scopes; note 18 expressly identifies multiple-parent membership as a remaining case.
- **Not decided:** General topology, overlap, temporal boundary, cycle, modality, and close-matching policies.
- **Confidence:** High for the scope distinction; low/undetermined for the missing policy details.
- **Implementation consequence:** Do not promote the forest example as proof of standalone IN support or narrow STREAM's intended breadth to the forest candidate.

## Sources

- `docs/creation/review/12-codeable-unfolding-kernel-plan.md` §4 and §4.1.
- `docs/creation/review/16-seed-dependencies-and-bootstrap-transcript.md` §§4, 6–7.
- `docs/creation/review/18-seed-reduction-against-the-transcript.md` §§7–9.
- `docs/creation/review/19-generative-world-model-and-matrix.md` §§3–4.
