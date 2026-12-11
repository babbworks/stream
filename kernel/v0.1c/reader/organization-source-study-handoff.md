# Reader and organizational logic: source study and research handoff

**Date:** 2026-12-09. **Status:** research synthesis and proposed experiments;
not a decision, specification change, implementation, or owner-approved model.
Prepared to inform the concurrent abstract-organization-language work as well as
Reader. The companion `reference-inventory.md` identifies source collections.

## Question and recommendation

Can general organizational structures be expressed using Stream's default
specification, perhaps with different domain wording (A), or can the existing
specification be paired with explicit company/project laws from which structure
and behavior unfold (B)? These are not exclusive: try B on the existing record
semantics while allowing A as a transparent, reversible presentation mapping.
Also test where either approach fails, including cases requiring a governed
specification change. Neither source study nor existing probes prove that every
organization is derivable from Stream or from a single set of laws.

Distinguish (1) a different label for the same operation, (2) a domain concept
composed from several records, (3) a rule evaluating a history, and (4) a
changed wire/kernel effect or guard. The first three are hypotheses to test over
v0.1c; the fourth is a versioned standards question, not a label-pack change.
A domain verb such as “appoint” must not conceal which operations occurred or
claim that a change in label changed their meaning. Mapping may be contextual,
many-to-many, ambiguous, or unsupported; preserve an explicit unmapped result.

## Source findings and what they suggest

| Source | Finding | Implication and limit |
|---|---|---|
| Assemble [vision and services](https://github.com/babbworks/assemble/blob/main/docs/VISION-AND-SERVICES.md), blob `7955fe2843279b8b7c1f8e5dde95daf8994bbe61` | An intention may progress through commitment, preparation, execution, evidence, review and release; the responsible capability may differ at each step. | A shared organizational model should retain separate claims, permissions, attempts, observations, decisions and effects. This is a synthesis, not a new runtime. |
| Assemble [generative synthesis](https://github.com/babbworks/assemble/blob/main/reference/work/docs/assemble-stream-generative-design-synthesis-2026-11-29.md), blob `f06daee5fc97a2dd80153ad0524e76206ddea95f` | Proposes a compact source model of identity/scope, typed claims, rules, constraints, authority, commitments, evidence and transitions, translated by a versioned Stream adapter. | Those are semantic roles, not proven minimal primitives or already-supported Stream Pack fields. Compare a Stream-native profile with a separate source-model adapter; do not assume either wins. |
| Assemble [question-first foundation](https://github.com/babbworks/assemble/blob/main/reference/work/docs/assemble-stream-question-first-foundation.md), blob `40cb4800737f6b578b4338b7af055897b6e76430` | Different formation questions can converge on shared organization concepts; question definition, response, proposed declaration and acceptance differ. | Reader could make incremental formation comprehensible without forcing a single company template. The bootstrap grammar, question semantics and Pack behavior remain hypotheses. |
| Assemble [worked example](https://github.com/babbworks/assemble/blob/main/reference/work/docs/assemble-generative-model-worked-example.md), blob `9f4c4cba1112755d6e23ad6e4d1e2f4a5304fe98` | A product/report commitment exercises owner, cadence, evidence, review, destination and release; missing owner can trigger a question only with adequate scope completeness. | Reuse this as a contrasting scenario to the existing microgrid and archive examples. A question or readiness result is not an appointment or release. |
| Assemble [contracts, logs and views](https://github.com/babbworks/assemble/blob/main/docs/CONTRACTS-LOGS-AND-VIEWS.md), blob `29867ac7ead7d8dfc4a71853e77577b273df3126` | Semantic ownership, log topology and deployment are separate choices; a derived index, coordination journal and authoritative consolidated ledger have different implications. | Do not require microservices, one log, multiple logs or a central writer to express an organizational law. Multi-log order, partial access and freshness need explicit contracts. |
| Stream recovered lab `genero-lens-view-reader-boundaries-001.md` and `genero-architecture-001.md` | Proposes attributed analytical Lenses, interactive Views and effect-owning services as distinct boundaries. A system/Pack selection does not itself grant authority or perform work. | This reinforces the owner's current View/Lens distinction. The note explicitly leaves Reader architecture open and is historical, not a v0.1c capability claim. |
| Stream recovered lab `genero-pack-rule-replay-contract-001.md` and `genero-pack-set-composition-001.md` | Synthetic admission examples test prefix-sensitive rules, versioned rules and multiple Pack guards. Earlier generic Reader acceptance could differ from a domain evaluator's result. | A concrete precedent for laws over unchanged records. Those are lab evaluators over older versions, not enforcement in the v0.1c kernel or its Pack loader. Issuer authenticity, Pack/profile positioning and enforcement remain open. |
| Concurrent abstract-organization lab `structure-inventory.md`, `views.md`, `README.md` | A candidate profile evaluates two domains; an independent solver comparison is recorded. Its staging example reports the kernel accepted an authorized assignment while the profile marked it blocked. | Preserve independent outcomes and explain derivations. The reported runs were not rerun in this study; solver agreement is bounded evidence, not a proof of universality. |

The Assemble imports above are sanitized dated snapshots, not a new audit of
live services. Their authored proposals and older Genero coordinate descriptions
must not override the current `spec/versions/v0.1c.md` or owner decisions.

## Illustrative case: a small product team

**Company intention:** a product should have an accountable owner; a monthly
report should be reviewed before release. Two people belong to a team; one may
be authorized to assign ownership, another may review, and an effect owner may
release. Names, authorities and rules are examples, not default Stream facts.

**A — mapping and wording.** Inventory the required identities and assertions:
company/team membership (`in`), scoped properties or claims (`is`), relevant
authority (`may`), and, only where applicable, a quantity movement (`to`). A
label or composed domain phrase can say “appoint owner,” but must identify the
actual underlying entries and any extra checks. “Reports to” could describe a
reporting relationship or a reporting obligation; do not silently equate either
with organizational membership or authority. Check exact forms, coordinates,
births, grants, replay effects, and any need for more than one record against
v0.1c. No coordinate is asserted here.

**B — explicit laws.** In a declared scope, a profile might say:

1. Every active product requires an accountable owner.
2. An owner assignment is eligible for affirmation only if the actor has the
   required scoped authority and the candidate satisfies declared criteria.
3. A monthly report is ready for release only when the required review applies
   to that exact report revision; an authorized release decision and actual
   delivery remain separate events.

Evaluate these against a named log prefix, exact rules/version and stated
completeness assumptions. If owner data is incomplete, report **unknown**;
if the scope is known complete and the requirement is unmet, report a missing
owner and offer a question. An answer proposes a change; appropriate authority
affirms it. The law says what should follow from the stated model; it does not
invent a person, independently create a Stream grant, or perform a release.
How such laws are represented, adopted, upgraded, enforced and reconciled with
kernel authorization remains open.

## Proposed experiments for the other lab

1. Add the product/report example as a third domain, alongside microgrid and
   archive. Reuse exactly the existing rule machinery first; enumerate every
   newly supplied predicate, constraint, completeness assumption and rule.
   Include a company and a project under it, with a shared participant and a
   reporting relationship crossing the apparent tree.
2. Compare two representational routes for one concrete act (such as appointing
   an owner): a domain-labeled Stream composition and an explicit profile rule
   over unmodified records. Show operands, source entries, kernel guards,
   profile result and evidence. Identify whether both capture the same meaning;
   preserve any mismatch or unrepresentable requirement.
3. Exercise **missing, unknown, conflicting and revoked** authority or owner
   evidence, incomplete/complete scope, correction, rule activation/retirement,
   and a rule changed after an earlier act. Separate historical evaluation
   under then-effective laws from a clearly labeled current-law analysis.
4. Run a candidate where kernel acceptance and profile assessment diverge in
   both directions where feasible; report whether each is accepted, refused,
   unknown or not evaluated. Compare explanations and deterministic replay;
   record any bypass if a writer can append without the profile check. Do not
   claim enforcement without an unavoidable verified enforcement boundary.
5. Compare the other lab's language with Assemble's four candidate primitive
   sets and its source-model/adapter proposal. Count required assumptions and
   unsupported semantics; test whether a normalized affirmed model can be
   exported and re-instantiated without pretending to recreate its full log.
6. Test a non-hierarchical case, authority delegation distinct from managerial
   reporting, and a product/report example with a real external effect. An
   executor and source-backed receipt remain separate from the simulated model.
   The experiment may simulate them but must label that limitation.

Use exact v0.1c inputs and existing lab evidence rules. Results may challenge
the hypothesis or demonstrate the need for additional semantics; a successful
second implementation proves only agreement on the tested cases.

## Reader implications, kept incremental

- **Essence:** no organizational profile or pack is automatically loaded.
  Inspect the log, entries and kernel outcomes with the simplest usable core;
  retain access to raw detail and available actions. The CLI is a source of
  design lessons, not merely a temporary substitute for a graphical interface.
- **Optional organizational View:** after explicit adoption/selection and only
  when supported, show direct records, calculated relationships, proposals,
  unknowns and conflicts as different states. A company/project structure may
  be intrinsic to its log without imposing it on a fresh log.
- **Inspect a conclusion:** show rule and version, selected prefix/scope,
  assumptions/completeness, supporting entries and whether evaluation is
  incomplete. Keep generic Stream acceptance, organizational assessment and
  authorized decision visibly separate.
- **Act deliberately:** composing an assignment, grant or report should reveal
  its underlying intended records and independent checks. A preview or derived
  finding must not secretly append, activate a pack, grant permission, dispatch
  a service, or claim a completed effect. What the current app can actually do
  must be checked before presenting any of these as implemented.
- **Lenses:** reserve the term for the owner's computational/visual analyses of
  distinctive rhythms or dimensions, such as the historical-method candidates.
  A generic structure screen or filter is a View or component unless a specific
  Lens method has actually been established.

For the future Master Reader Control, compare each stage by principles and by
module behavior: required inputs; records, derived state and actions exposed;
optional packs; partial/full subsumption of other controls; omissions and a
route to inspect them; and whether switching changes presentation, computation,
or active adopted rules. These are proposed fields, not a finished spreadsheet.

## Open decisions

Which minimal laws are actually reusable across distinct organizations? Are
rules recorded in the log, shipped separately, or both, and how are their exact
revisions and activation authority identified? What is a label versus a domain
operation composition? Which checks are advisory, application-enforced or
kernel-enforced? How do scopes, multi-log visibility, delegation, revocation,
incomplete knowledge, time and conflicting laws work? What guarantees should
the Charter make at every interface stage? None is settled by this handoff.
