# Adjacent lens candidates versus Reader-wide capabilities

**Status:** classification hypothesis for the lens inventory. The candidates
below appear in the register's related design evidence; they are not all
established as lens families. This note separates user-facing derived
questions from evidence/access properties that should apply across lenses.

## A practical distinction

A capability belongs in the Reader/result contract when it is needed to make
many lens results correctly interpretable (for example, source address,
prefix, accepted/refused status, coverage and method basis). A lens family is
more appropriate when it names a distinct, reproducible calculation or
question that users may select, filter, compare and save as a view. A formula
or design influence can inform a lens without being a family itself.

Some candidates can occupy both levels: every result can carry provenance,
while a provenance lens can answer a specialized lineage query. A coverage
summary can accompany every bounded replay, while a coverage lens compares
what should have been observed with what arrived. The two outputs must not be
confused.

## Candidate classification

| Candidate/evidence | Likely role today | Reader demand or dependency | What remains to qualify |
| --- | --- | --- | --- |
| **Historical knowledge by prefix** | Reader access capability, with a possible standalone history lens | State/interpretation as of an exact per-log prefix; preserve what was knowable then separately from later corrections and event occurrence time | Define “known at prefix,” multi-log cut and whether the result is state, changes, or a query over historical states |
| **Exact-fact dependency / provenance** | Required result metadata; optional provenance/dependency lens | Every result traces values to source addresses, methods, and upstream results | Distinguish direct evidence from transitive derivation; represent partial and many-to-many links without giant eager graphs |
| **Coverage** | Required query/result status; optional coverage lens | Report selected logs, ranges, evidence classes, missing/unsupported/refused portions | A gap can only be asserted against an expected source/cadence/population; absence alone is not a missing record |
| **Authority** | Reader correctness/replay output; optional authority audit lens | Authority/grant state by entry/prefix, with the exact rule and source positions used in acceptance | Separate “Reader used this authority to accept/refuse” from a human-readable view of who could do what; preserve historical rule identity |
| **Reconciliation** | Candidate lens or adapter-backed analysis | Compare independently sourced claims/records, source identity, matching candidates and unmatched facts | Define equivalence/matching, uncertainty, correction and promoted/accepted status; never silently rewrite source facts |
| **Valuation** | Candidate lens over resource quantities | Quantity, unit, valuation source/rate, effective time, currency or value basis, and provenance | Price is not unit conversion; choose valuation time, stale-rate policy and source/version before aggregating |
| **Obligation** | Candidate family adjacent to Gantt | Explicit obligation identity, issuer/scope, due condition/time, revisions, and evidence of fulfillment or discharge | Distinguish obligation from plan, authorization and observed work; define cancellation, delegation, partial fulfillment and time basis |
| **Babbage / resource-class analysis** | Candidate lens; finite differences may be an analysis method | Resource consumption by declared class and period, outcome/throughput measure, unit and optionally a price or capacity source | Define class taxonomy and comparable output; do not infer counterfactual “what another actor/model would have done” without evidence |
| **Lovelace / replay and publication provenance** | Core reproducibility contract; possible attributed-publication lens | Exact source prefix, method/version, runtime/parameters, output digest and attribution act | Decide which artifacts count as published results and how later reruns/corrections relate |
| **Gilbreths / elemental acts and delay** | Candidate specialized lens, not a generic Reader projection | Explicit elemental-act categories, boundaries, actor/object, delay reason/source and observation coverage | Terms need operational definitions; gaps in recording cannot automatically mean delay or idle time |
| **Shannon / entropy** | Mathematical method component, already present in one Dey lineage | A declared categorical distribution, window, normalization/base and missing-value rule | Not a lens family unless paired with a distinct user question and output contract |
| **Lamport / cross-recorder ordering** | Reader/log-set ordering concern or shared method input | Preserve per-recorder order and declared causal/correlation links; choose deterministic merge behavior | Wall-clock sort alone is not causal order; identify whether outputs require partial order or a display-only total order |

## Implications for Reader design

### Always-on result envelope

The following should be considered common result metadata, even when a
particular lens does not display it prominently:

- input log identities and exact per-log prefixes/cuts;
- spec, Reader interpretation, lens family/method version and parameters;
- evaluation instant where output changes with “now”;
- time coordinate and external-input versions;
- coverage and completeness state, including unsupported or refused
  evidence;
- references from derived outputs to contributing source positions or a
  documented way to retrieve them.

This does not require every lens to return a huge provenance graph. It means
each answer has a reproducible basis and can expose finer-grained lineage when
the user requests it.

### Source/adapter boundary

Some questions require data external to the STREAM event log. A Reader may
offer a declared multi-source interface, but each external source needs
identity, version, retrieval/validity time, mapping to STREAM entities and
coverage. Examples are a baseline for Shewhart, schedule for Gantt, market
rates for valuation, or expected sampling cadence for coverage. Adapter
failure or missing links should remain visible; external data must not be
quietly presented as a STREAM fact.

### Avoid turning every shared primitive into a lens

An event/time index, entropy formula, source-address lookup, state snapshot,
authority check or timezone converter may support several lens methods. It
does not automatically warrant its own user-facing family. Conversely,
coverage analysis, obligation tracking or resource-class comparison may be a
distinct lens if users have a stable question and the required inputs can be
stated. The inventory can keep candidates and capabilities separately while
the evidence matures.

## Proposed classification tests

Before adding an adjacent candidate as a lens family, ask:

1. What question can a user ask that produces a distinct result?
2. What exact evidence and external inputs are needed, and what does absence
   mean?
3. Does the result change when the method/version/parameters change?
4. Can it be filtered/saved/composed as a view without altering evidence?
5. Is it instead a property every lens result must expose, or a primitive
   inside another method?
6. Does the calculation need a separate conformance set and independent
   expected answer?

This first pass recommends preserving all candidates in the inventory but
deferring new method records until these tests and the data prerequisites are
clear. It also suggests a generic Reader contract that can report provenance,
coverage, authority interpretation and external-input basis without
precomputing every possible audit/analytics view.
