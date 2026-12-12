# Abstract organization rule language

## Question

Can a small abstract expression and rule language generate useful organizational or system structures with logical dependencies from changing sets of actors, roles, resources, and constraints, without hardcoding departments, teams, or people, and what is the smallest executable test?

## What was done

Extended the initial relational probe into a bounded profile over two input systems: a microgrid workflow and a digital archive workflow. One generic relation vocabulary and rule program handles both; system labels and identities are data, not evaluator types.

The work attempted the five questions in order:

1. **Complete requirements:** an actor is eligible only when the actor is available, the permission fact is present, the task has declared requirements, and every required capability is present. The checks catch a missing skill, an unavailable actor, and permission that is not established.
2. **Generate arrangements:** enumerate complete task assignments; reject capacity violations and incompatible pairings; order tasks after their dependencies. The microgrid and archive cases each yield three feasible arrangements and one rejected arrangement. A capacity-zero variant has no solution.
3. **Explain results:** eligible results retain exact supporting relations; blocked actor/task pairs name the missing premise; rejected arrangements name the violated capacity or incompatibility rule.
4. **Change and uncertainty:** replay an append-only assertion/retirement sequence as successive prefixes; a derived eligibility result changes while the earlier prefix remains available. Capability readings distinguish `supported`, `blocked` under a declared complete scope, `unknown` under an incomplete scope, and `contested` when positive and negative claims conflict.
5. **Independent engine comparison:** a separate clingo Answer Set Program recomputes eligibility under complete-input assumptions, dependency closure, and all feasible arrangements. It agrees with the Python probe for both datasets and returns no models for the capacity-zero case. The recorded comparison used clingo 5.8.3.

The experiment output is in the evidence run records. The scripts and their purpose are captured under `files/experiments/abstract-organization-language/`.

## What was learned

A small abstract rule profile can generate useful organizational structure from typed inputs without naming teams or departments in the evaluator. The more valuable interaction is not a static org chart: it is a Reader that lets a person inspect computed structure, open derivations and blockers, compare feasible arrangements, explore hypothetical prefix changes, and explicitly stage selected outcomes as log entries.

The proposed views are in [`files/experiments/abstract-organization-language/views.md`](files/experiments/abstract-organization-language/views.md). They distinguish recorded facts, profile-derived results, solver proposals, kernel verdicts, evidence judgments, human adoption, and enacted effects. They keep scenario work read-only until a user explicitly submits entries.

The next analysis is [`files/experiments/abstract-organization-language/structure-inventory.md`](files/experiments/abstract-organization-language/structure-inventory.md), which directly tests the larger question: what organizational structure follows from STREAM's mathematics versus what a profile supplies. It distinguishes the shared 128-cell address space and move monoid from the current v0.1c kernel's operational meanings for F/S/M/O, and catalogs candidate patterns such as membership, role, capability, assignment, dependency, authority, capacity, lifecycle, and evidence. The working conclusion is that STREAM supplies a reusable structural substrate, while most organization-specific semantics and planning rules remain profile-level and universality is unproved.

A recorded staging test (`20261209T150724838903Z`) appended a profile-blocked assignment to a synthetic K-B01 log in two forms: a sourced observation and an authoritative property write. The profile blocked the assignment for missing capabilities; the v0.1c kernel accepted both records under the root recorder. This confirms that the kernel does not enforce the experiment's profile logic. The Reader labels the main fields, but renders the typed identity value as JSON instead of `actor:jo`; recursive nested-reference labelling is a proposed Reader improvement, not an approved change.

This remains an experiment. The profile assumes complete relation scopes for ordinary eligibility; it does not authenticate people, verify real-world evidence, or implement STREAM authority. `allowed` is input data, not a kernel-checked live grant. The prototype does not prove that its profile semantics are appropriate for every organization, and the assignment search grows combinatorially. The current v0.1c kernel and Reader do not implement this rule language or planning interface.

## Failed attempts retained

- The first clingo model was rejected by clingo because the actor variable in a negated rule was unsafe. Adding an explicit actor domain fixed grounding.
- The next comparison found a mismatch caused by the two programs serializing assignments in opposite tuple order. Normalizing to `(task, actor)` made the sets comparable; solver outputs then agreed.
- Four earlier successful runs tested earlier file states; they remain in the evidence log. Latest saved-state runs: probe `20261209T094923998286Z`; clingo comparison `20261209T094929529338Z`.
- Staging-fixture attempts `20261209T150306708613Z`, `20261209T150447014606Z`, `20261209T150502647111Z`, `20261209T150555713437Z`, `20261209T150621488635Z`, and `20261209T150634563414Z` failed while distinguishing decoded positions from re-encodable logical entries, checking genesis/register assumptions, and correcting the typed-value and segment construction. They remain recorded; the final staging run passed as noted above.
- A separate concordance lookup during initial exploration could not run because this Python environment lacks `openpyxl`; it was not needed by the experiment.

## Next design question

Should a future application Reader host an explicitly bound rule profile, or should STREAM standardize a profile and evaluator? Before proposing either, encode one such profile as a canonical pack and identify exactly which derived outputs remain views and which user choices need durable log entries.
