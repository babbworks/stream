# STREAM lens register

This register inventories the lenses and their design lineage. The
[STREAM specification](../versions/) defines the record and its replay rules.
The [v0.1b scope](../versions/v0.1b.md#1-scope) leaves views to reader packs.
A lens specifies a reproducible computation over eligible replay evidence.
Its name identifies a family. An exact method and version identify a
computation within that family.

## Inventory

The [STREAM origin](../../docs/creation/analysis/01-origin.md) lists ten
Workwarrior views. At the [historical Workwarrior revision cited by STREAM][ww-cli],
nine were shell lenses and Sessions was a separate command. The
[Operations lens mathematics][ops] provides another implementation lineage,
with explicit methods for Baldwin and Grant among others. The
[STREAM overview](../../docs/overview/stream-overview.md#lineage)
describes several changed meanings and three later proposals.

| Family | Workwarrior evidence | STREAM direction and design question |
| --- | --- | --- |
| **Burroughs** | Shell and Operations. Ordered event listing. | Raw accumulation with source addresses. Specify selection, journal versus occurrence order, and receipt visibility. Retry identity is an ingest rule the view can inspect. |
| **Bundy** | Shell punch intervals. Operations specifies attempt, actor and global wall-time unions. | Worked intervals. The Rust `spans` view provides partial implementation evidence. Define pairing identity, clocks, overlap, clipping and anomalies. [Initial draft](bundy/draft.md). |
| **Board** | Shell open punches. Operations open attempts and heartbeat age. | Open spans as of an explicit evaluation time. A recorded heartbeat supports an age calculation. Liveness requires its own evidence. |
| **Frick** | Shell transitions. Operations before/after state pairs. | Object state transition history and graph, with base versions for shared objects. The historical attribution to Frederick W. Frick remains unverified in the project sources. |
| **Hollerith** | Shell time-by-object matrix. Operations preserves every event ID per cell. | A grid of selected events. Declare time bins, object axis, and whether cells return references or aggregates. Declared layouts are a related encoding principle. |
| **Pacioli** | Shell running event count with credit/debit labels. Operations explicitly specifies an unsigned count. | Signed quantities per book, account and unit. The Rust `balances` and Close verification supply implementation evidence. Preserve legacy event counts under their own method identity. |
| **Felt** | Shell event-count heat map. Operations has count and first-difference methods. | Prefer quantity per unit time. Event density with declared recording depth is secondary. A count, its first difference, and a measured rate require distinct methods. |
| **Dey** | Shell behavioural signal with a documented fallback. Operations computes rate, richness and Shannon entropy features. Earlier research explores finite differences. | Sampled signal with cadence, gaps and declared methods. Intensity, stability and fragmentation each need an exact definition and evidence basis. |
| **Cooper** | Shell polar projection. Operations plots UTC time and Dey event rate. Upstream research explores richer geometric projections. | Project intensity by local time in the declared timezone. Specify how repeated local hours and unknown timezone are handled. The historical Cooper is unidentified in STREAM's sources. |
| **Sessions** | Separate shell command splits activity at a configurable gap. | Inferred groups of activity. Declare grouping keys and the gap boundary. Keep inferred sessions distinguishable from explicitly recorded spans. |
| **Baldwin** | Upstream design and Operations recursive field deltas. | Compare versions and expose concurrent updates from a shared base. A structural delta can be reversed in a view. Reversing an external action requires a separate act. |
| **Grant** | Upstream design and Operations aggregate counts and second differences. | Derived metrics. Declare the input series, grid, formula, units and boundary values for each method. |
| **Erlang** | Proposed in STREAM. | Queue occupancy, waiting and working time. Requires queue entry and exit, matching keys and treatment of open waits. |
| **Gantt** | Proposed in STREAM. | Commitments and schedules versus outcomes. Requires plan versions, milestones or due times, and evidence linking actual work to a plan. |
| **Shewhart** | Proposed in STREAM. | Process variation. A method needs a baseline and a control-limit rule. Any separately declared engineering specification can supply acceptance limits. |
| **Regeneration** | [Upstream synthesis][synthesis] describes longitudinal adaptive state. | Research candidate. Its constructs, observation requirements and update rules still need qualification. |

## Related design evidence

- **Babbage** informs the store and computation split, finite-difference methods, and allotment by resource class. Resource-class comparison can be specified as a lens when actual use, price and outcome evidence are available. Claims about how a different model or worker would have performed need additional evidence.
- **Lovelace** informs deterministic computation, declared replay, and attributed publication. A provenance lens could trace the evidence and method a published result cites.
- **Frank and Lillian Gilbreth** inform elemental acts and categories of delay. A motion or delay analysis can build on Frick, Bundy and Erlang when the relevant distinctions are recorded.
- **Shannon** supplies an entropy formula in the Operations Dey method and an information-theoretic reference for STREAM encoding. **Lamport** supplies an ordering reference for reasoning across recorders. **Baudot, Murray and ASCII** concern the wire. The primitive and verb lineage studies supply further models for assessing evidence requirements. These references can inform methods as those methods acquire explicit inputs and outputs. [STREAM relativity](../../docs/overview/the-relativity-of-data.md) · [Primitive and verb lineage](../../labs/2026-11-30-primitives-verbs-lineage-muse/notes/lineage-assessment.md)
- **Other reader outputs** include [Rust CLI](../../crates/stream-cli/src/main.rs) entries, Register, capture gaps, balances, spans and attribution. The [Books](../../crates/stream-books/src/lib.rs) also compute close verification, undeclared objects, remainders, utilisation and parallelism. The [web reader](../../web/) composes a Now view. These supply evidence for lens design, with their own implementation scope.
- **Additional candidates from the lens inquiry** include historical knowledge by prefix, exact-fact dependency, coverage, authority, reconciliation, valuation and obligation. Each can be evaluated using histories a proposed representation must distinguish.

## Specifying and versioning a lens

Start with a stable family ID and one method draft. Keep the following with that method.

1. **Compatibility.** Name each supported STREAM spec version and revision or kernel fingerprint. Identify required declarations, input profile and any reader adapter. Distinguish replay semantics from the lens's own method.
2. **Inputs.** Define the log prefix or per-journal cut, time coordinate, scope, filters and explicit parameters. State what a missing observation, open interval, refusal or unresolved reference means.
3. **Computation.** State the algorithm, order, correction handling, units, precision and rounding. Identify any upstream lens by exact method and version. Keep presentation choices separate when they leave the result intact.
4. **Outputs.** Define a structured result with enough basis to reproduce it. Identify which derived values carry source addresses and how missing or estimated evidence is shown. An attributed publication is a separate recorded act.
5. **Conformance.** Include exact fixtures that distinguish this method from its predecessors or alternatives. Include boundary cases and evidence gaps. Record implementation evidence and the compatible reader or pack separately.

After owner review, record the method version and its status with the
compatibility and fixture references. Preserve each adopted definition at a
stable path. A change that alters defined results for the same inputs gets
a new method version or a separate method identity when the alternatives
remain useful. Implementation builds and display changes can cite the
method they implement. For executable methods, pin the method and runtime
identity when publishing a reproducible result.

[ww-cli]: https://github.com/babbworks/workwarrior/tree/ce7379f488d01e5e3f9e351d3e014b4529e3892e/services/stream
[ops]: https://github.com/babbworks/workwarrior/blob/master/dev/schemas/lens-mathematics-v1.md
[synthesis]: https://github.com/babbworks/ww-standard/blob/main/times-research/times-synthesis-one.md#regeneration--long-term-adaptive-state
