# Shared-record candidates: first comparison

Proposed research, Codex, 2026-12-09. These are candidate constructions and proof obligations, not claims that the native kernel has already accepted complete traces. They extend the earlier `one-concern-comparison.md` probe. The inquiry is internal records, not legal ownership, external custody, privacy or signatures.

## Common experiment

B and C are distinct principals; P is an optional undertaking principal. Q represents a 500 EUR concern. R represents a proposed 40 EUR event affecting that concern. A is a possible separate root. Compare one-log arrangements initially. Distinguish the log recorder, actor (`for` else recorder), identity owner, target-authorized actor, approver, and reader. Views do not imply access control. State a policy and grant topology before calling any action authorized. A selected root may act without the non-root target grant; a separate root must be included in any no-bypass claim.

Assess four operations in each construction: initialization; R; a second related entry refused; correction of R. Record positions, identities, roles, values, citations, authority, decisions, balances, and diagnostics at each step. Define correspondence before proving it. Distinguish transfer of value, claims about a value and two presentations of one value; do not aggregate both presentations as two assets.

## A. One book and two views

**Candidate.** One Q records the concern; B and C each have a computed presentation of Q and its history. An accepted event R changes Q once; each view derives its result from the same accepted history. B and C may have different display/filter rules; those do not grant them authority or confidentiality. Ownership and whether each can submit R depend on chosen roots and grants, not on the view.

**Tests.** Fix B/C view functions and a history. Check that unfiltered Q balance in each agrees with the same fold and R posts only once. Test an authorized R, an unauthorized recorder and a reversal by an authorized actor. Then introduce filtering and explicitly test whether a view omits information needed to calculate the full balance. A secondary entry failing need not change an already committed R; use an all-or-nothing batch only if both entries are in one batch and all required authorities hold.

**Lean obligation.** Given deterministic fold and views that faithfully project the same Q balance, show equality. This is conditional on the definitions of the views; it proves neither privacy nor that current Reader has those views. Compare with the v0.1c view rule (§14) and concrete Reader behavior.

## B. Two separately owned books and corresponding records

**Candidate.** Q_B and Q_C belong to B and C. Represent R_B and R_C as linked records of an agreed event, rather than automatically as a `to` transfer between those books. Their amounts, orientation, evidence links, semantic meaning, and whether they are observations or authoritative facts require a proposed profile: linkage alone does not imply equality or prevent double counting. Independent authorization is required for each target. An all-or-nothing batch is a candidate for coordinated creation inside one log, but the exact available recorder, `for` grants, facts and link direction must be encoded and accepted; it cannot supply authority by itself.

**Tests.** Build a valid two-record event under distinct target authority; replay with the second target unauthorized, in both all-or-nothing and each-on-its-own modes. Check both verdicts and resulting state. Reverse just R_B, then attempt both corrections together; verify what the resulting correspondence means and who may reverse each. Test whether one entry can cite the other given backwards-only link rules and whether a compound entry is preferable. Repeat with cross-log designs only after specifying a protocol: a batch in one log is no cross-log transaction.

**Lean obligations.** Define a relation `corresponds(R_B,R_C)` and an invariant for live, accepted records. Under a formalized all-or-nothing transition, prove refusal does not leave only one of the batch's two effects; under independent commits, exhibit a one-sided counterexample. Then test whether *all allowed future corrections* preserve correspondence; do not assume they do. Those abstract proofs must later be connected to the actual v0.1c batch and reversal rules.

## C. Undertaking principal P owns Q

**Candidate.** A root establishes P and appropriate rights. An authorized recorder acts `for` P when Q is born so that P is the actor-owner; B and C have separately stated rights to act or record for P. There may also be a boundary, but it is not synonymous with P and does not itself establish quorum. The genesis root(s) and any recovery root remain explicit; they may have independent power.

**Tests.** Construct a valid real encoded trace for genesis, P, record-for authority, Q's birth with P as actor, funding, B's and C's attempted operations, and authorized/refused corrections. Assert owner in the kernel state, not merely the label. Vary B/C grants independently, then retain A as root and attempt the ordinary act without partner approvals. If `for` cannot be validly established in the chosen topology, keep the refusal as a result rather than claiming the construction works. The existing KU01 non-root/root probe is a baseline, not evidence that this P trace already works.

**Lean obligations.** Under v0.1c's birth rule and a successful `for` guard, show owner(Q) = P for the applicable book birth. Independently formalize target and recorder authority, then test whether a proposed two-approval policy excludes every unilateral authorized path, including root paths. Equal partner standing, quorum and emergency-only authority must be defined; no kernel enforcement is assumed.

## Shared proof and implementation boundaries

1. Build the core abstract transition state from the normative rules and cite each formal definition to a spec clause and decision. Check observed versus authoritative state, exact units, grant reach and time explicitly when introduced.
2. Express safety as an invariant over every reachable accepted state, and provide finite examples/counterexamples for failure modes. A bounded search does not establish an unbounded invariant.
3. Cross-check candidate traces against native Python vectors and Rust where supported, including state and diagnostics, not just verdict codes. Only then claim an implementation accepts the proposed construction.
4. Record the current result as an audit plan. The Lean position theorem in `Stream/ContinuationAudit.lean` establishes the bit-level equality, not any of these shared-record or governance properties.

## First native-kernel probes (2026-12-09)

Executable `experiments/shared-record-probes/probe.py`, saved in this lab, runs independent encoded logs through the native Python v0.1c kernel. Run `20261210T033119523455Z` passed assertions on verdicts, book balance, property values and ownership. The tests extend rather than independently validate the KU01 fixture and bridge. They are not Lean proofs.

- **A, single book:** root funds `book:ops` 500 EUR, Alice receives record and bounded target grants, then transfers 40 EUR. All entries accepted; the book ends at 460 EUR. This does not implement or test the two views.
- **C, P as actor:** a root recording `for actor:p` creates `book:p` via an `is` fact; the native state says P owns it. With Alice holding both log-write permission and a record-for-P grant, her P-actor creation also succeeds with P as owner. With only log-write permission, the same creation is refused 706. The root issues the P grant in the tested setup; root bypass, independent governance, real funds and other operations remain untested.
- **B, two corresponding candidates:** Alice and Bob each create and own a `thing` with a status property. In one all-or-nothing batch, each records `event-40` on their own thing: both entries pass and both values become `event-40`. The equal text is a test convention: these are not yet linked records, financial books or an enforced correspondence. When Alice instead attempts both changes with no authority over Bob's thing, all-or-nothing mode refuses both 705 and leaves both `initial`; each-on-its-own mode accepts Alice's update, refuses Bob's 705, and leaves `event-40` / `initial`. Both owners and state values are asserted.

These probes establish useful narrow constructions and demonstrate that batch atomicity does not create target authority. They do not test later reversal, grant-based authority to update the other person's thing, cross-log behavior, the Reader, privacy or a collective decision. Next derive a Lean transition model with explicit links to kernel rules, then formalize the one-sided failure counterexample and the within-batch property. Also construct and test actual links, corrections and financial-book representations before calling the records a working mirror.

## Results, criteria and cross-branch index (2026-12-10)

The living `design/registers/stream-test-results.ods` register in the primary checkout now records runs TR07 (Lean position audit) and TR08 (native-kernel candidate probes), and has a matching `.xlsx`. Its Claims index uses CL01–CL11; its Criteria tree is a navigation hierarchy CR-U, CR-A, CR-I and related criteria; Criteria links LK01–LK09 records selected many-to-many cross-branch relationships. These are an initial proposed research index, not a claim to have captured all Stream logic or an owner-adopted ontology. The ODS is the master. Existing source rules, owner decisions, organization research and implementation outcomes have different standing.

Example: CL05 links TR08 and CR-A2 to the no-grant trace: a non-root recorder with log-write permission but no record-for-P permission is refused 706. CR-A2 identifies the source rule, preconditions, expected outcome and a violation condition; CL04 and CR-I1 cover the accepted grant case and book-owner rule. A contradictory result is a candidate violation only after checking the same preconditions, earlier guards, policy and root/owner exceptions. The favorable test does not establish that the proposed organizational arrangement or a quorum rule is adopted. CR-A2 and CR-I1 are also connected by LK01, making their intersection visible without combining their meanings. Links are proposed correlations unless explicitly stated otherwise; multiple branches can converge or diverge.

The workbook currently lives in the primary checkout and these lab files live in a separate worktree. Repository-relative lab references will resolve in the lab worktree; they will not resolve in the primary checkout until the lab is integrated there. The sheets do not automatically synchronize against source rules or discover missing cases: IDs are manually linked, and every source change requires review and revalidation. Test entries do not independently establish completeness or code-to-model refinement.
