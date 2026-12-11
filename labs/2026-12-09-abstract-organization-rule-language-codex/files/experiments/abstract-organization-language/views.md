# Proposed Reader interactions for expression-generated systems

**Status:** Proposed lab result; not a Reader design decision, v0.1c change, or owner approval.

## Evidence from the probe

A small profile reused the same relations and rules for a microgrid workflow and a digital archive workflow. It derived all-of capability eligibility, dependency closure, and feasible assignments under capacity and incompatibility constraints. It also produced premise traces, blocker explanations, prefix-sensitive results, and distinct `unknown`, `blocked`, and `contested` statuses. An independent clingo 5.8.3 encoding agreed on eligible actors, dependency closure, the three feasible arrangements for each example, and the no-solution capacity case.

The current v0.1c Reader is a computed per-record view, and P15 says it is never written back. The existing kernel checks record form, authority, and state effects; it does not evaluate these experimental rules. The view proposal therefore separates derived analysis, STREAM kernel verdicts, and user decisions.

## Proposed interaction sequence

1. **Choose a log prefix and profile.** The user selects the history position and an exact, bound interpretation-profile hash. The view names all assumptions and the relations whose scopes are declared complete.
2. **Inspect the generated structure.** A graph or tree shows direct recorded relations separately from derived dependency paths, eligible contributors, and proposed assignments. Every derived node is marked as computed for that prefix/profile, not as a stored fact.
3. **Open a derivation or blocker.** Selecting a result shows its rule identifier/version and the exact supporting entry positions. A blocked result shows the missing requirement, exhausted capacity, incompatibility, or absent authority evidence. The view distinguishes unsupported, unknown, contested, and false-within-a-complete-scope.
4. **Explore a scenario.** The user adds or retires a proposed premise in a scratch scenario, changes a profile parameter, and compares the resulting structure with the unchanged base prefix. The scenario is not appended to the log and cannot silently alter the canonical view.
5. **Compare alternatives.** Feasible arrangements appear with their constraints and tradeoffs. The Reader can show results from a second checker and flag disagreement. A generated arrangement is a proposal, not an authorization or an action.
6. **Stage explicit log entries.** The user selects which claim, definition, activation, grant, or effect to record. The composer shows the canonical entries, citations, pack/profile hashes, and resulting kernel/profile checks. A `may` verdict checks authority; an inference verdict checks the declared logic; evidence review checks support; user adoption is a separate choice.
7. **Append only after review.** Submission appends the selected entries as an explicit record or batch. It never dispatches an external action just because a view found a plan. External execution and its receipt are separate events.

## The conceptual frame

```text
history prefix + profile
          │
          v
 derived structure and candidate plans ──> inspect / compare / scenario
          │                                           │
          └──────────── provenance and blockers <─────┘
                                                      │ explicit selection
                                                      v
                              staged entries -> profile check + kernel check
                                                      │
                                                      v
                                user submits -> appended log prefix
```

## What profile metadata must make reproducible

A profile used for these views needs a canonical, content-addressed declaration of its relation signatures, rule expressions, dependency and assignment constraints, closed-scope declarations, evaluation bounds, and version. Each run needs the exact log prefix, profile hash, evaluator/solver identity and version, result status, and derivation or solver artifact. An incomplete or timed-out run must not be rendered as a negative conclusion.

A v0.1c pack can be bound and supplies some declared data such as kind masks or units, but the native kernel does not currently parse and enforce this candidate rule language. A profile pack alone cannot add inference semantics. The evaluator and its conformance vectors are a separate required component. If profile results are to refuse STREAM entries or affect authoritative state, that coupling requires a future owner decision and kernel design.

## Likely view set

- **Structure view:** direct facts and derived relations, visually distinct, at a chosen prefix.
- **Eligibility and plan view:** candidates, complete feasible arrangements, and constraints that reject alternatives.
- **Derivation view:** rule version, premises, evidence, and independent checker results.
- **Scenario comparison view:** before/after projections over an unchanged recorded prefix.
- **Entry staging view:** exact prospective records, authority/inference/evidence checks, and explicit append action.
- **History impact view:** how later entries or rule versions change current derived results while preserving prior readings.

These are proposed interaction shapes. Whether these belong in the v0.1c Reader, an application Reader, or an experimental profile remains open.

## Staging experiment against v0.1c

`stage_entry.py` exercises the staging step against the actual v0.1c codec, kernel, and Reader. It preserves K-B01, adds an actor record, writes a profile-blocked assignment as a sourced observation, then writes the same assignment authoritatively. The profile says `blocked` for missing `fabrication` and `safety`; the kernel accepts both assignment records because it does not contain those profile rules. This demonstrates why the view must show independent statuses side by side and must never turn a kernel `accepted` verdict into a reasoning-profile conclusion.

The current Reader labels subject, property, and recorder, but prints the typed reference value as an escaped JSON string containing the internal identity. **Proposed:** resolve nested typed references through the active label pack and display both the type and readable label, with raw value available on inspection. A staged-entry view should also show the profile result separately from the kernel verdict before the user submits anything.

This remains a lab proposal; neither the Reader implementation nor v0.1c has been changed.
