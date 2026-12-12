# Authority seeds: a first organizational unfolding

**Research proposal:** Codex, 2026-12-09. This is a conceptual comparison, not a kernel test, a complete wire encoding, or a STREAM decision. Continue the questions in `axis-math-and-unfolding-review.md`; retain the earlier structure inventory and its open questions.

## The experiment

Ask the same question of four starting conditions: **can the organization authorize an irreversible commitment on behalf of the organization?** Use an abstract commitment X; do not assume the organization's everyday name for X corresponds to one STREAM fact. We compare possible initial configurations and the rules needed to reach an authorization decision. “Authorized by governance” and “accepted by the kernel” are different predicates. Any actual external action needs its own safeguards and execution interface.

The logical traces below are schematic: `member`, `vote`, and `decision` are profile-level claims, not asserted v0.1c relation names or verified encodings. They do not prove that a specific set of records can be encoded or accepted. A concrete test must give every fact its actual identities, relation, cell, phase, authority, evidence, and ordering, then run it through the kernel.

### A. One root

1. GENESIS establishes root A and the log boundary. A has every permission on the log under v0.1c §13.10.
2. A can originate a permitted act or grant a scoped permission to B, subject to the target and grant rules (§13.4, §13.7). A's permission on the log is not a blanket proof of authority over every conceivable target.
3. Candidate governance rule: A's valid authorization suffices for X. The rule, definition of X, and any exception are supplied by a governance profile.

**Unfolding:** a single authority source can branch through delegation. The graph of grants provides a trace of authority, while the profile decides whether the organization's decision process is satisfied. A root's ability to act and an organization's chosen approval policy need not coincide.

### B. Two independent roots

1. GENESIS establishes A and B as roots; d-091 gives each every permission on the log.
2. On the log, A alone has the root permissions; so does B. The mere existence of both does not require both to consent.
3. A governance profile may call for `approve(A,X) AND approve(B,X)`, but its output is a decision *about* X; that alone has not restricted what the kernel accepts from either root.

**Counterexample:** if the intended partnership rule is “both must approve before a root writes an otherwise root-authorized log action,” an act by A alone can satisfy root authority while violating that governance rule. Whether a particular action passes all other kernel guards remains case-specific. This distinguishes multiple independent authority sources from joint control.

### C. A collective principal with members

1. Model organization C as a principal and A and B as separately identified members. Precisely how those memberships and C's identity are instantiated requires an actual trace; a member claim is not itself a grant to act as C.
2. Candidate rule: C approves X when eligible members A and B both approve, with membership evaluated at a stated point in time.
3. A separate authorization mechanism must determine who can submit or enact the resulting action, under whose identity, and how the rule's result is checked. A collective label, membership, and a derived approval do not themselves establish this mechanism.

**Unfolding:** the organization becomes an actor distinct from its members, while internal membership and decision formation remain separately inspectable. The semantics of acting for C, signatures, quorum evidence, and admissibility of a claim to represent C remain to be designed and tested.

### D. Threshold partnership

1. Declare electorate E = {A, B, C}, eligible weights 1 each, threshold 2, a proposal X, and a decision deadline or closure rule.
2. Record eligible votes and compute `approved(X)` only when at least two distinct eligible members approve under a stated electorate snapshot. A and B's approvals suffice; A alone does not.
3. Record the supporting votes and the rule version as the decision's provenance. Specify eligibility, revocation, duplicate votes, abstentions, closure, contested evidence, and changes to E before treating a result as reliable.
4. Separately test whether an action purporting to implement this decision is kernel-authorized and whether some enforcement mechanism prevents bypass. A profile that merely reports violations is not such enforcement.

**Unfolding:** threshold logic creates a new kind of collective decision from identities, claims, counts, and an explicit rule. Neither the count of GENESIS roots nor the cell algebra specifies the electorate, threshold, or enforcement.

## What the mathematical machinery contributes

A candidate unfolding has at least four different objects:

1. **Seed:** identities, boundary, initial authority and other chosen conditions.
2. **Configuration:** a set of recorded facts and their interpreted current state; it is not a single cell.
3. **Transition rules:** kernel rules plus explicitly named profile rules, including any decision rule and any mechanism that enforces it.
4. **Trace and proof:** ordered records, verdicts, assumptions, rule applications and evidence tying each conclusion to its premises.

The 128 cells classify potential coordinates of individual facts. The four phases produce 512 raw cell/phase positions. The eight monoid maps generate 768 distinct cell-to-cell pairs, preserving F, S and R; the 16 fixed-F/S/R components offer local, constrained continuations. They do not by themselves provide a rule for adding members, granting authority, aggregating votes, or introducing a new relation. A full organizational state space would involve collections of such records, identities, links and policies, and cannot be calculated as 512, 768 or 3,072 without specifying bounds and composition rules. Cycles in cell reachability also mean that reachability is not automatically an order on organizational configurations.

This is not evidence that the math is irrelevant. It can structure an unfolding engine's **local** transition choices, preservation obligations, and counterexample search. For instance, ask whether a proposed change preserves relation family and whether its cited entry, authorization and phase requirements hold; if the concept demands changing relation family, a move alone cannot do it. The open research question is whether composition of these local restrictions with other STREAM laws yields recurrent organization-level structure beyond an ordinary typed record and rules system. We have not proved or disproved that stronger claim.

## Discriminating next tests

| Test | Contrast | Observation that would matter |
|---|---|---|
| Roots versus unanimity | A-only action in a two-root genesis versus the 2-of-2 profile | Compare actual native-kernel verdict to separately computed profile result on the same action; identify any enforcement gap. |
| Reversible local moves versus new relations | Attempt to express a change from membership to permission with μ, ν, σ | Exhaustively show R is invariant; then test an explicit new `may` fact, without treating its existence as a consequence of membership. |
| A vote to a decision | Two supporting votes under an explicit 2-of-3 rule | Show exact premises, provenance, electorate snapshot, and rule; demonstrate missing or revoked votes change the profile result. |
| Governance versus execution | A supported decision but no authorized executor; then an authorized executor without a supported decision | Show the two dimensions vary independently and document how a real enforcement boundary could join them. |
| Same seed, alternative rule | Hold identities and recorded votes constant; change only threshold 1 to 2 | Different conclusions establish that the threshold comes from the rule, not the address arithmetic. |

## Sources and standing

- `spec/versions/v0.1c.md` §§2.11, 6.1–6.2, 13.4–13.7, 13.10, especially d-091 on several roots. Its draft text and current executable kernel must both be checked when building traces.
- `design/stream/unfolding-kernel.md` and `design/stream/relations-and-matrix.md` for the mathematical model and its interpretation.
- `axis-math-and-unfolding-review.md` and `structure-inventory.md` in this lab for earlier findings, older-axis questions, candidate seeds, and the proposed workbook approach.

No workbook has been created and no existing workbook, specification, or decision has been changed by this analysis. The workbook proposed previously remains a proposal: links and projections need stable references and generated source data before becoming a living register.
