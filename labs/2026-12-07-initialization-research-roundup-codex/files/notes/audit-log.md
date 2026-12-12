# Research audit log

This log records the considerations, provisional decisions, alternatives, and
evidence used in this lab. “Decision” means a choice for this experiment unless
the entry explicitly says an owner decision; none of the entries below changes
canonical Stream design.

## A-001 — Continue the handoff at its stated boundary

- **Question:** What work is directly requested by the handoff?
- **Evidence:** The 5 December handoff names typed frame/world and
  sign/substance inference, the four combinations, ambiguity handling,
  self/other, and first-entry readiness. The synthesis lab says these are
  research rather than approved specification.
- **Alternatives:** Start implementation of the full candidate kernel now; or
  test the smallest explicit next inference contract first.
- **Decision:** Test typed `F/S` inference and ambiguity first, while mapping
  the full capability obligations into a staged backlog. Do not claim this
  bounded probe completes initialization.
- **Reason:** It follows the handoff's proposed next test and exposes one
  assumption boundary before adding more semantics.
- **Status:** Provisional research scope.

## A-002 — Treat F and S as separate questions

- **Question:** What do the two candidate axes classify?
- **Evidence:** The initialization paper defines `F` by what a claim is about
  (record/frame or modeled work/world) and `S` by whether the operand is a
  representation/sign or thing/condition/substance. It states storage
  location and raw value do not decide these axes.
- **Alternatives:** Infer from the record's storage location; infer from raw
  bits; conflate sign/substance with truth/falsity.
- **Decision:** The probe accepts only typed evidence or an explicit
  `(F,S)` pair. It never examines raw payload or storage location.
- **Reason:** The alternatives contradict the stated candidate semantics and
  the paper's identical-payload counterexample.
- **Status:** Provisional probe rule; axis meanings remain a design mapping.

## A-003 — Preserve ambiguous and invalid outcomes separately

- **Question:** How should incomplete and contradictory context be reported?
- **Alternatives:** Pick a precedence rule; accept an explicit coordinate even
  when types disagree; collapse every failure into one unknown result.
- **Decision:** Missing or mutually inconsistent typed candidates are
  `ambiguous`. Malformed metadata, stale type-map evidence, or typed evidence
  that contradicts an explicit coordinate is `invalid`.
- **Reason:** No precedence rule is established in the reviewed documents.
  Preserving the two causes makes later policy possible without silently
  choosing a meaning. The exact refusal/unknown taxonomy remains open.
- **Status:** Provisional executable distinction.

## A-004 — Require the active type-map version for inference

- **Question:** Is a type label sufficient without its effective version?
- **Evidence:** The kernel plan says interpretation packs/type definitions are
  content-addressed and adopted at an address; replay must use the definition
  effective at each historical prefix.
- **Alternatives:** Accept any syntactically known type; always use the latest
  map; let a type carry its own version without checking against the entry's
  effective version.
- **Decision:** This probe requires the caller to provide the active map
  version and rejects evidence from another version. If the active version is
  unavailable, inference remains ambiguous.
- **Reason:** Prevents silent retroactive reinterpretation in this model.
- **Limitation:** This does not implement activation or historical lookup; it
  tests the interface boundary only. A later test must select the version by
  entry address and replay before/after activation.

## A-005 — Keep arithmetic coverage distinct from semantic coverage

- **Question:** What does a full 128-value round trip establish?
- **Evidence:** The white paper and seed workbook say coordinate arithmetic
  establishes cardinality/bijection only, not meaningful or inhabited
  behaviors. The proposed full equation is `64F + 32S + 16M + 8O + 2R + D`.
- **Alternatives:** Treat a bijective encoding as proof that all 128 positions
  have distinct operational meanings.
- **Decision:** Exhaustively check integer coverage and inverse decoding, but
  report this only as arithmetic evidence. Do not infer semantic completeness.
- **Status:** Tested in the probe; semantic adequacy remains open.

## A-006 — Do not guess the O (self/other) input role

- **Question:** What entity or effect is classified by `O`?
- **Evidence:** The 26 November generative-world-model review
  connects self/other to a named owner/responsibility boundary and membership
  at the effective prefix; it says internal allocation versus exchange across
  declared parties is a candidate consequence. It also warns that multiple
  owners or unknown membership may make the bit ambiguous. The initialization
  paper names `O` and its bit position, but says its choices still need to be
  supplied or derived.
- **Alternatives considered:** Classify a named principal's membership in a
  selected self boundary; classify whether the whole effect stays within or
  crosses that boundary; classify actor versus recorder; classify the subject
  anchor versus counterpart. These can disagree for delegated work and
  multi-party effects.
- **Decision:** Do not implement a single `O` function yet. First specify the
  classified role, anchor-selection rule, effective-prefix membership rule,
  and behavior for multiple/unknown ownership; then test divergent cases.
- **Reason:** The sources do not select one role or settle how `O` composes
  with relation family. Guessing would manufacture semantics.
- **Status:** Explicitly unresolved, with alternatives captured in
  `self-other-alternatives.md`.

## A-007 — Respect proposed design versus ratified standard

- **Question:** Should probe results alter `design/` or canonical code?
- **Evidence:** `AGENTS.md` says experiments belong in labs; `design/README.md`
  says a build/experiment is not a design version and only the owner changes
  a version or state. The broad kernel plan is labeled proposed, not ratified.
- **Decision:** Keep code, tests, and interpretations in this lab. No change
  to the standard, current reader/kernel, or owner status is made here.
- **Status:** Workflow constraint.

## A-008 — Broaden the agenda using the stated capability goals

- **Evidence:** The initialization paper aims at a record that expresses
  membership, identity, capability, directed change and context. The proposed
  kernel plan adds relation semantics, replay/refusal, integrity, encodings,
  projections and domain trials. The foundational synthesis adds identity,
  transitions, authority, evidence, activation and predictive work.
- **Decision:** Track the staged A–H capability work in the lab README, plus
  unresolved first-entry prerequisites. Keep these as proposed work gates,
  not as new acceptance criteria declared by this agent.
- **Status:** Research roadmap; owner review remains required for design
  decisions.

## A-009 — Tooling and evidence handling

- **Consideration:** `record.py lab engage` requires typed references such as
  `file:experiments/context_probe/context.py`, and file references resolve
  against the base tree or files already captured under the lab. An initial
  invocation omitted `file:`; a later attempt referenced new notes before
  their first `lab save`. Both were refused without writing engagements.
  After saving the new files, their typed references resolve and can be
  recorded. The corrected references were then recorded.
- **Decision:** Use the repo's recorder for test evidence and lab snapshots;
  do not hand-edit `evidence/` or `files/`.
- **Evidence:** Runs `20261206T091852472445Z`,
  `20261206T092019063622Z`, and `20261206T092557714493Z` are recorded. The
  latest passed 13 test methods; it tests this probe, not the broad readiness
  contract. Final run `20261206T093351978094Z` passed 25 test methods. Later
  corpus checks and the working-directory failure are recorded in A-011 and
  A-012.
- **Status:** Process note; no design implication.

## A-010 — Compare O candidates without promoting one

- **Question:** Do plausible self/other readings produce the same result?
- **Evidence:** The source ties O to a declared boundary but leaves the
  relation role open. The probe compares selected-principal membership,
  actor/recorder identity, and effect locality on ordinary, delegated,
  internally scoped, externally recorded, external-to-external, and unknown
  membership cases.
- **Result:** The candidate functions disagree on constructed cases. In an
  internal effect recorded by an external system, principal membership and
  effect locality return self while actor/recorder identity returns other. An
  external-to-external effect returns other under boundary readings but self
  under actor/recorder identity. Unknown membership is ambiguous under the
  boundary readings.
- **Decision:** Treat the disagreement as evidence that O's classified role
  and anchor need explicit definition; do not select a function based on this
  probe. The constructed cases test logical divergence, not which reading the
  owner intends.
- **Status:** Alternatives tested; semantics unresolved.

## A-011 — Make context metadata prefix-relative

- **Question:** Can one current type map be applied to every historical entry?
- **Evidence:** The seed plan activates new declarations only after
  affirmation, from the following address, and requires replay under the rules
  effective at each historical prefix.
- **Decision:** Add a small selector: a type-map declaration at address `n`
  becomes effective at `n+1`; use the latest effective declaration at the
  entry address, with a supplied bootstrap map before that. Conflicting
  declarations at one address are invalid in this probe.
- **Alternatives:** Use the latest map for all rows; make a declaration
  effective at its own address; leave the active version to the caller.
- **Reason:** The first two retroactively change prior interpretation. Caller
  selection without an auditable rule hides a core replay dependency.
- **Limitation:** This helper does not implement the activation proof,
  affirmation, Genesis, grammar, or a real segment log. It is only a prefix
  selector test.
- **Status:** Provisional probe contract; not a normative activation rule.

## A-012 — Audit the checked-in 75-entry corpus with separate metrics

- **Consideration:** Earlier review note `03` said the corpus was not in the
  snapshot it inspected. The current `b9dce8d` checkout contains
  `docs/kernel-model/test/corpus.json`; direct JSON parsing confirms 75 rows
  (28 demo, 19 conformance, 18 pack, 10 first-log entries).
- **Method:** For every row, run the current kernel-model `encode`/`decode`,
  record placement mode, full-position lookup bits, candidate stored fields,
  AST fact count, exact and JSON-semantic round trip, and an explicit
  `lookup-only` status for context. Do not write source payloads or actor
  identifiers into the generated CSV.
- **Result:** 65 rows use direct position mapping, 10 use the special sensing
  mapping, zero require a verb label, and 13 distinct full positions occur.
  Lookup contexts cover seven of eight `(F,S,O)` triples, but the model does
  not derive those bits from type/role definitions. This does not pass the
  Stage C context-derivation gate.
- **Round-trip finding:** The byte-exact result is 74/75; the sole difference
  is corpus row 41, `NOTE`, which exactly matches
  `spec/conformance/04-not-canonical/seg-000001.log`. `EXPECTED` requires
  `open: not in canonical form`. The model decoder orders JSON keys, so parsed
  JSON semantics match for 75/75. The README's “invalid by design” account is
  correct; the two metrics answer different questions.
- **Correction:** An initial interpretation said the mismatch was not the
  expected invalid fixture. Inspecting the fixture and `EXPECTED` corrected
  that claim. No source README correction is warranted for this result.
- **Process failures:** Run `20261206T092942462046Z` invoked the round-trip
  script from the repository root and failed to find its relative
  `corpus.json`; run `20261206T092957328669Z` used the documented working
  directory and reproduced the expected result. Run
  `20261206T093058386407Z` generated the first row-level audit; refined run
  `20261206T093357944488Z` generated the final strict parsed-JSON audit.
- **Status:** Corpus inventory and position lookup audited; typed context
  derivation, full AST role adequacy, and semantic round-trip interpretation
  beyond parsed JSON remain open.

## A-014 — Separate explicit role presence from semantic completeness


- **Question:** Do the current model's facts satisfy the proposed relation
  signatures in `12-codeable-unfolding-kernel-plan.md`?
- **Evidence:** The row audit flattens each current model entry into one main
  fact plus its attached facts, for 401 facts total. It compares field
  presence to the proposed candidate signatures and records no operand values.
- **Result:** 22/401 facts contain every required role explicitly (IN 6/75,
  IS 1/207, MAY 2/84, TO 13/35). 379 omit at least one required field.
- **Alternatives:** Call all omissions invalid; assume omitted roles are
  inherited from the line/object or bundle; leave their source unspecified.
- **Decision:** Report only explicit syntactic presence. Do not infer
  inheritance and do not call missing fields semantic failures.
- **Reason:** The model's attached facts often omit repeated entity context,
  while no total inheritance rule has been established. A categorical
  pass/fail would overstate this audit.
- **Next evidence:** Define the canonical entry/fact AST, identify each
  relation's role binder, and test inherited values plus counterexamples
  against the original v1 corpus.
- **Status:** Role signatures not audited semantically; explicit field
  coverage quantified.

## A-013 — Preserve intermediate evidence while naming its scope

- **Question:** What should happen to runs made while the lab itself is
  changing?
- **Evidence:** `record.py lab check` returned zero failures and 12 warnings,
  each identifying an earlier run whose recorded source hash predates later
  lab edits. The current tests and generated audit are separate final runs.
- **Alternatives:** Delete earlier evidence; rewrite old run records; leave the
  warnings unexplained; or keep chronological runs and identify which run
  tests the final saved snapshot.
- **Decision:** Preserve all evidence, including the root-directory invocation
  failure, and clearly label intermediate runs. Run the final test suite only
  after saving this validation note so one run records the final snapshot.
- **Reason:** This maintains an auditable history and avoids presenting an
  earlier state as if it tested the final one.
- **Status:** Process decision for this lab.

## A-014 — Separate explicit role presence from semantic completeness

- **Question:** What do explicit role counts establish?
- **Evidence:** Comparing 401 facts against candidate signatures finds 22
  facts with every required role explicitly present. A missing role can be
  inherited, implicit in attachment scope, or evidence that the candidate AST
  does not fit the legacy shape.
- **Decision:** Report the count as explicit presence only. Do not call the
  remaining 379 invalid or semantically incomplete.
- **Status:** Corpus audit interpretation.

## A-015 — Preserve provenance and competing binding outcomes

- **Question:** How can role binding be explored without silently introducing
  precedence or retroactive meaning?
- **Alternatives:** Bind omitted roles from the enclosing target without
  provenance; bind all omitted roles from a selected source; reject every
  omission; or represent candidate bindings with rule, source, and effective
  address while retaining unresolved outcomes.
- **Decision:** The probe represents `Explicit`, `Inherited`, `Missing`,
  `Ambiguous`, and `Invalid` distinctly. Multiple effective candidate values
  remain ambiguous; conflict with an explicit value is invalid. Candidate
  provenance includes its rule and source.
- **Reason:** The reviewed sources do not establish general inheritance scope
  or precedence. Preserving the alternatives supports audit and replay.
- **Status:** Probe contract only; no canonical binding rule selected.

## A-016 — Limit inheritance to a narrow legacy attachment candidate

- **Question:** Does the corpus support a useful entry-target binding
  hypothesis, and where does it stop fitting?
- **Evidence:** The v1 model nests expanded payload key and `set` facts under
  the line target. A probe candidate fills a missing subject only for attached
  `IS` facts marked `_key` or `_set`. It applies to 175 facts, yielding 130
  newly complete proposed signatures and 152/401 complete overall. Forty-five
  attached facts still have `kind+object` where the proposal expects
  `kind+measure`; their keys include legacy `kind` and `ref` mappings.
- **Alternatives:** Coerce object into measure; expand the proposed signature;
  preserve a legacy-specific crosswalk; or treat the mismatch as invalid.
- **Decision:** Keep the mismatch unresolved. Do not coerce or declare invalid
  based on this shape comparison. Test actual prefix activation/replay before
  considering broader rules.
- **Reason:** Nesting is evidence of serialization association, not sufficient
  evidence of general STREAM semantics; the role mismatch may be semantic.
- **Status:** Candidate hypothesis only; see `entry-fact-binding.md`.

## A-017 — Connect a bounded activation lifecycle to historical role replay

- **Question:** Does the existing next-address selector establish that a
  proposed binding rule cannot reinterpret earlier facts?
- **Evidence:** The candidate seed plan separates pending definitions from
  explicit activation, requires the fixed reader to check definitions, allows
  prefix-bound check receipts, and makes activation effective at the following
  position. The bootstrap transcript requires admission under prefix-effective
  knowledge. The foundational synthesis distinguishes checking, governance
  affirmation, and activation.
- **Alternatives:** Treat proposal as immediately live; allow activation to
  affect its own address; use the latest active rule for every historical row;
  or replay a staged proposal/check/affirm/activate sequence at each fact's
  prefix.
- **Decision:** Implement only the last as a bounded experiment. The fixed
  probe reader computes a narrow static check over the exact definition digest;
  an externally supplied bootstrap steward affirms and activates it. Activation
  at address 5 is effective at 6. A structurally identical fact at address 4
  remains missing while the fact at address 6 inherits its subject with
  provenance.
- **Negative cases:** Reject activation without prior affirmation,
  affirmation without a prior successful check, digest mismatch, incorrect
  checker/steward identity, broader unsupported rule scope, and noncontiguous
  addresses. The probe continues after rejected transcript events to observe
  later valid items; this continuation convention is not a canonical refusal
  rule.
- **Reason:** This tests the proposed historical prefix invariant without
  confusing later knowledge with earlier interpretation.
- **Limitations:** The profile identities are not authenticated; digest
  serialization is local scaffolding; the checker is not a general definition
  checker; no dependency closure, post-activation invariant check, full
  type-map integration, Genesis, or reader implementation is present. The
  lifecycle protocol remains a candidate, not an owner decision.
- **Status:** Bounded prefix replay behavior tested; broad activation and
  initialization readiness remain open. Details: `activation-prefix-replay.md`.

## A-018 — Replay the active context type map with the binding rule

- **Question:** Does selecting the active type-map version at each address
  preserve historical `F/S` interpretation through the connected lifecycle?
- **Alternatives:** Read the latest type map for every fact; activate the map
  without testing its downstream context result; or run the proposed map and
  attachment-binding rule through the same addressed history.
- **Decision:** Extend the candidate definition bundle with a finite context
  type map. Supply `types@0` as bootstrap knowledge and activate `types@1` at
  address 5, effective at 6. Replay the same type id at address 4 and 6 under
  each prefix. Retain address 4's frame/sign result; derive world/substance at
  address 6 from the active map.
- **Evidence:** Tests also show that missing bootstrap map knowledge before
  activation and a type id absent from the active map produce ambiguity.
- **Reason:** This connects the earlier selector to proposal/check/affirm/
  activation replay and makes retroactive reinterpretation observable.
- **Limitation:** Co-activation of the type map and role-binding rule is a
  probe convenience, not an established governance rule. The constructed
  mapping values only discriminate versions; they do not establish intended
  semantics for the type id. No canonical map format, trust, Genesis, full
  definition checker, or real log replay is included.
- **Status:** Bounded context-map prefix replay tested; intended mappings and
  general activation remain open.

## A-019 — Preserve and correct the replay assertion failure

- **Evidence:** Run `20261206T100011861881Z` failed one of 44 tests. The
  malformed-definition case expected affirmation to report that no successful
  check preceded it, but the implementation repeated static validation during
  affirmation and reported the invalid definition again.
- **Consideration:** Affirmation should bind an exact successful check result;
  the activation admission step must validate the definition again. Repeating
  the static check at affirmation duplicated machine work and blurred the
  evidence stage.
- **Decision:** Remove the redundant affirmation-time check. Affirmation now
  requires a prior successful check for the exact digest; activation
  re-executes the static check before admission. This keeps check, governance
  affirmation, and activation as separate stages.
- **Verification:** Follow-up recorded run `20261206T100037994182Z` passed
  after that correction; recorded run `20261206T100117463073Z` passed after
  connecting the common active-type-map selector to replay.
- **Status:** Corrected; failed run retained as chronology, not hidden.

## A-020 — Trace corpus role sources without pretending they derive context

- **Question:** What do the current 75 corpus lines actually support about
  entry/fact roles and `F/S/O`?
- **Evidence:** The legacy model's `encode` creates main facts from verb
  position and entry object/actor data. It expands payload keys through a
  fixed `ROLE` mapping or as attached `IS` properties, and has separate
  `set`, `legs`, and `use`/`pool` expansion paths. The revised 401-row audit
  records these source paths for each present role without operand values.
  Its proposed entry-target inheritance is labeled candidate-only. The same
  source code selects `F/S/O` by extracting bits from the verb/phase position
  mapping (including the special sensing mapping); it does not call a context
  derivation function or consume typed context metadata.
- **Alternatives:** Treat existing positions as evidence of semantic context;
  infer context from key names/verb labels; or report position lookup and typed
  role provenance as separate evidence.
- **Decision:** Keep the first two results distinct. Report the 75 positions
  as lookup-only and document source paths for roles. Leave `F/S/O` unresolved
  from these corpus traces until type definitions, role semantics, and log
  frame are connected under an explicit map.
- **Reason:** The initialization paper defines `F/S` from intended target and
  operand treatment and explicitly says raw values, verb labels, and storage
  do not decide them. The current encoder implements a different lookup.
- **Process failure:** Audit run `20261206T100649698134Z` failed because the
  provenance generator referenced `ROLE` without importing it. The source
  model mapping was then imported explicitly; run
  `20261206T100705714016Z` regenerated the tables. Unit run
  `20261206T100915788761Z` passed the source-path tests.
- **Status:** Corpus role-origin paths audited; no context derivation claims
  promoted. Details: `source-evidence-and-stage-a.md`.

## A-021 — Enumerate Stage A while preserving unresolved phase semantics

- **Question:** Can the proposed operator defaults be laid out across all 64
  relation/direction/modality/phase cells without inventing phase behavior?
- **Evidence:** The codeable plan gives candidate signatures and direction
  effects for `IN`, `IS`, `MAY`, and `TO`; separates actual/possible
  projections; describes phase generally; and requires phase/direction
  interaction to be resolved before the Stage A gate passes.
- **Alternatives:** Populate all 64 cells with assumed lifecycle behavior;
  omit non-instant cells; or enumerate all cells and mark unsupported/open
  combinations explicitly.
- **Decision:** Generate all 64 cells. Place the proposed instant defaults in
  16 `candidate-instant-default` rows. Mark all 48 begin/end/sample rows
  `unsupported-open`, with explicit unresolved issues and a local
  no-state-change `UNSUPPORTED_PHASE` candidate outcome. Possible-mode instant
  rows target planning state only; they cannot alter actual state or authority.
- **Reason:** This preserves full cross-product visibility, keeps evidence
  quality separate from modality, and avoids silently defining phase through
  direction.
- **Limitations:** The matrix generator/tests prove coverage and completeness
  of the artifact fields, not semantic correctness or owner approval. The
  instant rows remain proposed defaults with domain policy still open. Stage A
  is not complete.
- **Status:** Complete enumeration; 48 cells and portions of 16 remain open.

## A-022 — Exercise one instant `IS.into` transition from the corpus

- **Question:** Can one Stage A instant default carry a source-derived fact
  into explicit state without overwriting prior evidence or inventing its
  missing kind policy?
- **Source:** Corpus pack row 48 encodes a `CREATE` declaration for `unit:s`;
  attached fact 3 comes from the `dimension` payload key and contains `kind`
  plus `measure`, but no explicit `subject`. The model expands this through
  its ordinary-key-to-`IS` path. The previously logged candidate attachment
  rule supplies the enclosing entry target as a provisional subject.
- **Alternatives:** Demonstrate the operator only with synthetic values;
  infer a single-value rule for `dimension` from one example; coerce the source
  fact to a canonical claim; or preserve the source trace and make type and
  cardinality assumptions explicit in the transition input.
- **Decision:** Use this source-shaped fact to exercise the proposed
  `IS/into/instant` cell. Carry source reference and recorder provenance. Give
  the test a versioned string kind fixture but leave cardinality `unknown`;
  append the first claim and return `Ambiguous` without mutation if a later
  differing claim arrives until policy is supplied. Preserve possible claims
  separately from actual claims and keep old claims append-only.
- **Reason:** This uses a real corpus shape while refusing to infer policy or
  external truth from one serializer example.
- **Cell-label caveat:** The probe explicitly assigns the candidate
  `into/actual/instant` interpretation to this source-shaped claim. The legacy
  `CREATE` position does not independently prove the proposed direction or
  modality semantics.
- **Limitations:** The fact's inherited subject is still a candidate; the
  legacy `CREATE` position is not proof of intended `M` semantics; the kind
  fixture is not found as an authoritative type definition; recorder
  authentication, source-byte verification, `IS.out`, and other matrix cells
  are not implemented.
- **Status:** One source-shaped candidate transition implemented and tested;
  Stage A remains open. Details: `is-into-actual-instant.md`.

## A-023 — Enumerate observed main-position cells

- **Question:** Which candidate coordinate cells occur in the current corpus,
  and do their legacy main facts satisfy the proposed role signatures?
- **Evidence:** The 75-row encoder audit derives candidate relation, direction,
  modality, and phase labels from the legacy seven-bit position lookup. It
  groups these rows into all 64 combinations and reports main-fact required
  roles as explicitly present or absent. Thirteen combinations have any
  corpus row; this count is independent from the 401-fact role audit, which
  includes expanded attached facts.
- **Alternatives:** Treat each present position as semantic support; infer
  missing roles from verb names or payload shape; or report lookup coverage
  with explicit limitations and keep attached-fact role evidence separate.
- **Decision:** Add a generated 64-row coverage table labeled
  `legacy position lookup only; not derived cell semantics`. Count only main
  facts in its signature columns. Preserve the existing separate role audit
  for attachments.
- **Reason:** The model selects `F/S/O` from a verb/phase lookup rather than
  deriving them from typed role evidence. A main entry coordinate cannot
  establish the semantic interpretation of its separately expanded payload.
- **Verification:** Coverage tests assert 64 unique rows, sum of 75 entry
  lookups, PAY in `to.out.actual.instant`, incomplete `IN` main signatures,
  and ESTIMATE in `is.into.possible.instant`. The recorder captured the test
  and generator runs.
- **Limitations:** This is finite coverage of the checked-in corpus and
  encoder; absence from this corpus is not evidence a cell is invalid. The
  signature check records explicit presence, not semantic adequacy.
- **Status:** Generated and tested; no semantic cell approved. Details:
  `source-evidence-and-stage-a.md`.

## A-024 — Exercise a source-shaped `TO/out` paired posting

- **Question:** Can the candidate TO direction and posting contract be run
  against an existing paired-leg source shape without asserting settlement?
- **Evidence:** Corpus demo row 11 has PAY legs `(-99 USD, +99 USD)`. The
  current model accepts its two-leg same-unit exact-opposite pattern and
  constructs an attached `TO` fact with bit 1, negative-leg account subject,
  positive-leg account object, and positive quantity. The kernel plan defines
  TO/out as subject-to-object and paired signed postings. The entry's main TO
  fact itself is incomplete under the candidate signature; the evidence is
  explicitly the attached pair.
- **Alternatives:** Infer settled balances from PAY; treat each signed leg as
  a separate `TO` semantic fact; normalize this exact pair and test its paired
  posting; or defer implementation until all book/boundary policies exist.
- **Decision:** Add a candidate `TO/out/instant` transition for the exact
  normalized pair shape only. It validates explicit caller-provided account
  and unit catalogs, positive finite decimal quantity, distinct endpoints,
  occurrence identity and provenance. It appends equal-and-opposite postings;
  possible transfers are stored separately. Unsupported direction and phase
  leave state unchanged.
- **Reason:** The legacy pair normalization and the plan's direction convention
  agree for this one shape. Paired arithmetic can be tested without deriving
  external truth or changing a canonical design.
- **Limitations:** A source PAY declaration is not settlement proof. The
  fixtures do not authenticate accounts, units, book, recorder, or boundary.
  No external source/sink, conversion, multi-unit transaction, fees, temporal
  balance fold, authorization, `TO.into`, possible-source policy, or
  `begin/end/sample` behavior is implemented. `use`/`pool` expansion has a
  different role/sign shape and remains unclassified. This does not complete
  Stage A or prove canonical semantics.
- **Verification:** Six tests use a live corpus-derived PAY attached fact and
  check normalization, exact balanced postings, separate possible projection,
  unsupported cells, invalid inputs, and duplicate occurrence refusal. The
  test run was recorded by the lab recorder.
- **Status:** One source-shaped candidate transition implemented and tested;
  broader transfer semantics remain open. Details: `source-evidence-and-stage-a.md`.

## A-025 — Separate seed, working-log, and first-submission readiness

- **Question:** What does “ready for the first arbitrary entry” require, and
  does it mean that the entry will be accepted?
- **Source:** The 5 December initialization paper §8 says the future predicate
  must cover seed/rule versions, representable and delimited input,
  interpretation, state/references for checks, result/refusal production,
  durable retention, and the relationship among construction, initial
  records, replay, and first arbitrary input. It explicitly does not assume
  a kind registry, Books, external descriptor, CLI, or separate files. The
  proposed kernel plan §§3–6 adds seed/reader, Segment 0, Genesis, canonical
  AST, operator, authority, refusal, replay, and integrity contracts.
- **Alternatives:** Call the existing context result readiness; require the
  first arbitrary entry to be accepted; combine all initialization into one
  boolean; or distinguish seed, construction/replay, working-log Genesis,
  and processing readiness while allowing a deterministic refusal.
- **Decision:** Record eleven required evidence gates in
  `first_entry_readiness.csv`. A candidate system is ready to process only
  when all required gates are demonstrated for its declared language and
  versions. “Process” means producing and retaining a deterministic accepted
  or refused result; acceptance and external truth are separate. The sequence
  keeps `K` (active knowledge) separate from `S` (working-log state).
- **Reason:** A coordinate classifies a case but does not supply a reader,
  operation, authority, or durable outcome. The first submission can be
  invalid or unauthorized and still must have a defined deterministic
  outcome if the reader is operationally ready.
- **Assessment method:** `readiness.py` checks the 11 fixed gate IDs, required
  flags, status vocabulary, and evidence/gap fields. It returns
  `candidate-ready-demonstrated` only when all required gates are marked
  verified; otherwise it returns `not-demonstrated`.
- **Limitations:** The checker validates the assessment table and conjunction
  only. It cannot validate evidence truth, authenticate reviewers, or certify
  a reader. Candidate gate sufficiency remains a design question. The current
  table has 0 verified, 7 partial, and 4 open gates, so readiness is not
  demonstrated. This does not assess whether v1 is ready for its own current
  format.
- **Verification:** Tests cover current not-demonstrated status, the
  all-gates conjunction, missing and duplicate gates, unknown status, and
  attempts to waive a required gate. Runs `20261206T103808610397Z` and
  `20261206T103814954874Z` passed; the latter reports
  `not-demonstrated` with 0 verified, 7 partial, and 4 open gates. Final lab
  check is to be run after the final snapshot is saved.
- **Source handling:** Used the dated `~/inbox/stream/packets/2026-12-05-deb-research-snapshot`
  read-only as a handoff source. No ODS/XLSX packet workbook or master
  workbook was edited or replaced. The packet's 13 manifest entries matched
  their recorded byte lengths and SHA-256 hashes at this location.
- **Status:** Candidate checklist and fail-closed assessment instrument added;
  end-to-end readiness remains unproven.

## A-026 — Audit Genesis constructor and replay separately

- **Question:** Does the existing first-entry path prove that a replayed
  working log has exactly one valid Genesis at its start?
- **Evidence:** Rust `Log::init_store` writes preamble and Genesis at `(1,1)`
  and scenario tests assert that normal path. `Entry::check` rejects an empty
  root array and requires the recorder to equal its first root. However,
  `init_store` reads `roots[0]` before calling `check`; `open_store` only
  rejects an empty entries vector and applies Genesis wherever it occurs;
  `apply` overwrites `log_id` and `roots` on every Genesis. `verify` checks
  syntax and segment seals/chains but not unique-first-Genesis. The v0.1b
  draft §6 specifies first-entry GENESIS plus seed/policy hash requirements;
  Rust v1's `Genesis` struct carries neither hash. The existing conformance
  expectations have no missing, late, or repeated-Genesis cases. Details and
  exact source locations: `genesis-readiness-audit.md`.
- **Alternatives:** Treat `Log::init`'s generated happy path as sufficient;
  change canonical Rust now; or record constructor and replay behavior
  separately and derive targeted vectors for review in the lab.
- **Decision:** Keep this as a read-only implementation/spec audit and add an
  11-case candidate vector matrix. Mark the readiness gate partial. Distinguish
  the v1 behavior from the v0.1b and proposed next-kernel contracts; do not
  call v0.1c vectors adopted behavior.
- **Reason:** Initialization and replay are separate entry points with
  different controls. The ordinary API blocks submitted OPEN, but external
  stored bytes still pass through `open_store`; structural payload validation
  cannot enforce a sequence invariant by itself.
- **Findings to preserve:** (1) empty-root construction can panic; (2) replay
  can accept a non-Genesis first entry; (3) a later Genesis can replace root
  metadata; (4) verify does not check lifecycle placement; (5) v1 roots all
  have equal full-root authority without an explicit threshold field; and
  (6) proposed Genesis-to-IN/IS/MAY lowering is not the v1 implementation.
- **Unresolved:** Whether multiple roots use single or threshold authorization,
  how root trust is established, and whether Genesis is an ordinary bundled
  fact or a special atomic constructor require explicit design policy.
- **Verification:** Source review only. The CSV test checks case coverage and
  that current gaps are separated from open policy; it does not execute a
  malicious Rust log or assert canonical v2 semantics. The full suite passed
  83 tests in run `20261206T104514825533Z`; the readiness table and whitespace
  checks are recorded separately. No Rust tests or mutations were made.
- **Status:** Gaps and candidate vectors recorded; no Rust changes made.

## A-027 — Implement only the specified Genesis lifecycle slice

- **Question:** Can the first-only Genesis rule be exercised without inventing
  multi-root authority or full projection semantics?
- **Source:** The v0.1b draft §6 says Genesis is first, its seed equals the
  reader seed, the policy hash identifies a policy pack, roots are non-empty,
  and recorder is a root. The proposed kernel plan §§3.2–3.3 excludes Genesis
  from Segment 0, establishes the log once, and requires an explicit
  single-root or threshold policy.
- **Alternatives:** Add the full Genesis constructor by selecting a threshold
  rule and lowering fields into guessed projections; implement only the
  lifecycle/identity guards whose sequencing is stated; or defer code until
  every policy is resolved.
- **Decision:** Add `genesis_lifecycle.py` as a candidate state transition.
  It enforces first working-log position `(1,1)`, rejects Segment 0, refuses
  ordinary records before Genesis, rejects later Genesis without mutation,
  validates non-empty roots and a recorder in the roots, requires exact seed
  identity and an available policy-pack hash, and stores the Genesis as the
  immutable log identity. Support exactly one root; report multi-root as
  unsupported.
- **Reason:** This checks concrete lifecycle semantics while keeping
  unresolved root thresholds and IN/IS/MAY lowering visible. The v1 replay
  reader's different behavior is preserved as evidence; canonical code is
  untouched.
- **Assumptions:** Address `(1,1)` is the first physical working-log entry
  after its preamble, consistent with current Rust addressing and the plan's
  note on physical addresses. The policy-hash set and expected seed hash are
  trusted caller inputs. Root authentication, exact clock/timezone validity,
  and policy completeness are not checked.
- **Limitations:** No wire parser, durable append, retry/idempotency key,
  segment-chain validator, prefix replay, authenticated root, threshold
  signatures, or projection lowering. The helper only accepts an already
  parsed candidate `GenesisFact`.
- **Verification:** Full suite passed 96 tests in run
  `20261206T105148242964Z`; it includes lifecycle and no-mutation cases. The
  Genesis vector matrix tests are structural checks only. Neither exercises
  Rust's actual `open_store`.
- **Status:** Narrow candidate lifecycle implemented; full first-entry
  readiness and Genesis semantics remain unproven.

## A-028 — Prepare a runtime probe and assess available execution evidence

- **Question:** Can the source-audited missing/late/repeated Genesis behavior
  be demonstrated against the actual Rust v1 reader in this environment?
- **Alternatives:** Treat source inspection as sufficient; install/configure a
  Rust toolchain locally; use existing repository CI; or preserve a probe and
  report execution as blocked when no suitable runner exists.
- **Decision:** Add a small disposable Rust executable under the lab's
  `experiments/context_probe/genesis_runtime/`. It creates logs with no Genesis
  and with repeated Genesis, invokes `Log::open` and `verify`, and catches the
  empty-root panic from `Log::init`. Do not edit canonical Rust or install a
  machine-wide toolchain. Check CI for the exact current main SHA.
- **Evidence:** The command was attempted through the lab recorder and failed
  before compilation because rustup has no installed/default toolchain. The
  GitHub connector returned no push workflow runs and no commit status checks
  for `b9dce8da7625809a7daff2e1b6f496133f125ae6` in `babbworks/stream`.
- **Interpretation:** The probe is an executable test artifact, not a result.
  The source-level findings in A-026 remain supported by code inspection;
  actual runtime behavior is not yet independently demonstrated. Empty CI
  status is absence of evidence, not evidence that the Rust suite passes.
- **Reason:** A local toolchain install would introduce machine state and
  consume disk for one narrow proof. Existing remote evidence was checked
  first and was unavailable for this SHA.
- **Next:** Find an existing approved Rust runner/toolchain or request one
  before claiming runtime reproduction; meanwhile continue source-backed
  requirements and conformance-vector work.
- **Status:** Probe preserved; runtime execution unverified.

## A-029 — Use an isolated minimum-version Rust toolchain for the probe

- **Question:** Is there a rigorous way to execute the probe without changing
  the machine-wide compiler or canonical STREAM files?
- **Evidence:** Workspace `Cargo.toml` declares `rust-version = "1.80"`;
  Debian's package candidate is Rust 1.63. The machine has 12.2 GiB free, and
  an HTTPS HEAD request to the Rust distribution host succeeded. Existing
  `rustup` is available but has no installed toolchains.
- **Alternatives:** Stop at source review; install Debian's too-old Rust;
  install a supported toolchain globally; or set isolated `RUSTUP_HOME` and
  `CARGO_HOME` beneath the user's regenerable cache and pin Rust 1.80.0.
- **Decision:** Pin 1.80.0 with the minimal profile under
  `~/.cache/stream-genesis-runtime-probe/`, and invoke Cargo only with those
  environment paths. This avoids changing global Rust defaults, canonical
  Rust, lockfiles, or project dependencies outside Cargo's existing manifest.
- **Risk/limit:** Rust components and compiled dependencies consume disk and
  network. Check free space before installation and after the probe; keep all
  probe build output in the lab worktree and clean only the dedicated cache
  folder after recording the runtime result.
- **Status:** Isolated toolchain install approved by this task's scope; probe
  execution pending.

## A-030 — Execute the Genesis reader probe against Rust v1

- **Question:** What does the current Rust reader actually do with missing,
  repeated, and malformed initial Genesis data?
- **Evidence:** Recorded run `20261206T110043871225Z` used Rust/Cargo 1.80.0
  against the lab probe and path dependencies from the v1 source at base
  `b9dce8da7625809a7daff2e1b6f496133f125ae6`. It exited 0. Stdout asserts:
  (1) a first NOTE opens with empty log id and roots and verify returns no
  problems; (2) a second Genesis changes the final id/root and verify returns
  no problems; (3) empty-root init panics before writing the segment file.
  Captured stderr includes the expected caught panic diagnostic at
  `stream-log/src/lib.rs:155`.
- **Decision:** Upgrade the missing/repeated lifecycle findings from source
  audit to direct runtime-demonstrated behavior for these crafted cases.
  Retain empty-root constructor panic as demonstrated constructor behavior.
- **Limits:** The harness tests only these exact v1 APIs and inputs. It does
  not establish attacker reachability, deployment impact, desired v2 policy,
  or complete initialization readiness. It is not a replacement for reader
  conformance or the broader Stage A–H work.
- **Validation:** The lab's existing Python suite passed 96 tests in run
  `20261206T105749065515Z`; readiness still reports not demonstrated. The
  runtime probe passed in `20261206T110043871225Z`.
- **Status:** Three narrow current-reader behaviors runtime-demonstrated;
  broader readiness and intended capability breadth remain open.

## A-031 — Keep role provenance separate from context derivation

- **Question:** Does tracing the corpus's subject/object/kind/measure sources
  demonstrate derivation of the proposed F/S/O context coordinates?
- **Evidence:** The 75-row `corpus_audit.csv` reports position lookup for 65
  lines and special sensing lookup for 10; all 75 use zero typed context
  fields and say role derivation is not implemented. The 401-row role audit
  includes 75 main and 326 attached facts. A scoped candidate subject rule
  affects 175 attached IS key/set facts and raises complete required-role
  counts from 22 explicit to 152 candidate. Forty-five attached IS facts
  remain `kind+object`, not `kind+measure`. Attached direction uses main
  position fallback on 313/326 facts; 13 use expansion literals. Self/other
  still has competing principal, actor/recorder, effect-locality and
  subject/counterpart readings. Full details: `role-context-join-audit.md`.
- **Alternatives:** Call the legacy position lookup a derivation; infer from
  future activated typed evidence and a defined historical agency boundary;
  or retain explicit context in the reference AST until a total derivation is
  demonstrated.
- **Decision:** Keep the context and role audits distinct; do not mark Stage C
  complete or infer F/S/O from role presence. Specify context granularity,
  type-map version/effective prefix, and relation-specific O anchors before
  building a combined crosswalk.
- **Reason:** Role provenance tells where an encoded value came from. It does
  not classify that value's frame/world target, sign/substance role, or
  relation to an agency boundary. Inference from the existing position would
  merely repeat the lookup whose losslessness is under investigation.
- **Status:** Current evidence shown insufficient for total context
  derivation; explicit/context-carrying representation remains the unproved
  default candidate, not an owner-approved final wire choice.

## A-032 — Resolve candidate context granularity from the proposed AST

- **Question:** Do the design documents say whether F/S/O context belongs to
  an Entry, each Fact, or both?
- **Evidence:** Kernel-plan §2.2 defines `Entry` with `facts[]`, defines each
  `Fact` with relation/direction/modality/phase/roles, and specifies
  `derive_context(kind_definition, role_values, log_frame)`. It says each
  valid fact must derive one context or return a specified refusal/unknown.
  Entry time is shared among facts unless overridden. The structured-reading
  document likewise distinguishes a fact from an entry bundling main and
  attached facts. Detailed cross-reading: `context-granularity-source-audit.md`.
- **Alternatives:** Entry-only context; implicit copying of main-fact context
  to all attached facts; or a result per Fact with shared entry-level inputs.
- **Decision:** For the proposed AST, context is per Fact. Shared entry time,
  recorder, evidence references, and log frame may supply inputs but do not
  imply that all child facts share a derived result. The current legacy
  75-line to 401-fact expansion is not authoritative candidate AST mapping.
- **Reason:** This follows the actual AST and derivation wording without
  assuming that legacy serialization structure defines new semantics. A
  canonical source-line-to-`facts[]` expansion and distinct child-fact
  addressing remain necessary to make Stage C auditable.
- **Limits:** This resolves the candidate AST's granularity, not owner-approved
  semantics, type-map version/effective-prefix rules, self/other operand and
  boundary selection, or total corpus derivation. Readiness remains
  unproven.
- **Status:** Per-Fact context established as the research candidate;
  75-entry/401-legacy-fact mapping and F/S/O evidence still open.

## A-033 — Do not treat legacy emission order as child-fact identity

- **Question:** Does `fact_ordinal` from the legacy audit provide a stable
  address for candidate `Entry.facts[]` children?
- **Evidence:** Reversing object-member order recursively for all 75 corpus
  lines while preserving array order leaves each main code/phase/fact
  unchanged and preserves the attached-fact multiset, but changes attached
  fact order in 73 entries. Runtime/data probe `20261206T111634160429Z` and
  its regression test reproduce the comparison. `model.py` iterates payload
  and set/use map keys to emit facts. Kernel-plan §§2.2/3.1 require a fact list
  plus stable log/fact addresses.
- **Alternatives:** Treat current ordinal as an address; sort expanded
  canonical facts after parsing; require an explicitly ordered fact array/IDs;
  or make object-member order semantic in the wire format. A sorted-fact
  candidate yields identical order in this corpus, but only if fact-array
  order has no independent semantics. Arrays may have order meaning, so global
  sorting is not assumed safe.
- **Decision:** Rename the audit ordinal to `legacy_emission_ordinal`; never
  call it a canonical child-fact address. Keep it only as a key for comparing
  repeated legacy expansion. Record the canonical ordering/address rule as a
  prerequisite to the candidate AST crosswalk.
- **Reason:** The corpus demonstrates that object key order can change the
  enumerated index without changing the emitted fact multiset. An ordinal
  keyed to that enumeration would not be stable across equivalent inputs.
- **Limits:** Corpus-local result only; it does not choose semantic object
  order, a canonical sort, duplicate-fact identity, or array policy.
- **Validation:** The role audit generator was rerun with the clearer column
  in run `20261206T111713606789Z`. A targeted corpus-audit run
  `20261206T112419277086Z` passed after adding the conditional sorted-fact
  normalization check. The final full suite passed 100 tests in
  `20261206T112507576159Z`; it asserts 73/75 order changes and multiset
  equality for all 75 entries. `git diff --check` passed in
  `20261206T112510714985Z`.
- **Status:** Existing ordinal demoted to legacy emission position; canonical
  ordering and stable child-fact addresses remain open.

## A-034 — Reuse the existing prefix-effective type-map probe

- **Question:** Is version selection at a fact's historical address still
  entirely unimplemented?
- **Evidence:** `activation.py::active_type_map` applies activation at `n`
  from `n+1`. `replay.py` selects the active map at each fact address and
  passes its version into `derive_context`. `test_activation.py` and
  `test_replay.py` cover next-address timing, a bootstrap-to-new-map
  transition, historical fact preservation, unknown type, and missing
  bootstrap map. Final full suite `20261206T112507576159Z` passed 100 tests.
  Detailed source audit: `type-map-prefix-replay-audit.md`.
- **Correction:** Earlier notes described the type-map/effective-prefix
  behavior as an open prerequisite. That was too broad. The candidate helper
  already exercises the lookup and historical-prefix behavior.
- **Decision:** Reuse this behavior as a candidate component; do not implement
  a second selector. Narrow the open requirement to connecting it to canonical
  per-Fact parsing, stable definition identity, the actual seed/pack and
  authenticated replay history, and the relation-specific role inputs.
- **Limits:** The transcript takes bootstrap maps and actor identities as
  fixtures; map changes are bundled with a binding rule; each fact supplies
  one `context_type_id`; it does not parse the corpus into candidate facts,
  authenticate governance, or implement canonical STREAM replay.
- **Status:** Prefix map behavior demonstrated in the local candidate
  transcript; integration into an end-to-end reader remains open.

## A-035 — Check the remote work queue for open Stream items

- **Question:** Is there an open issue or pull request in the remote repository
  that should take priority over the local handoff and design backlog?
- **Evidence:** Local `origin` resolves to `https://github.com/babbworks/stream`.
  The connected GitHub search for `repo:babbworks/stream is:open` completed
  successfully for both open issues and open pull requests; both results were
  empty. The exact query/result is also retained in `evidence/notes.jsonl`.
- **Decision:** No open GitHub issue or PR was found to reprioritize this
  research. Continue using the local handoff and the Stage A–H design plan as
  the pending-work source.
- **Limit:** This checks the linked GitHub repository's open issues and PRs;
  it does not establish that no work exists in another tracker, inaccessible
  repository, local branch, or document.
- **Status:** No remote GitHub queue item surfaced in this check.

## A-036 — Exercise a candidate order-invariant fact list

- **Question:** Can fact sorting remove legacy JSON-object-order variance
  without dropping multiplicity or changing nested arrays?
- **Evidence:** Lab-only `experiments/context_probe/fact_ordering.py` sorts
  expanded fact mappings by JSON with recursively sorted object keys; nested
  arrays retain order and no deduplication occurs. The corpus regression
  applies it to all 75 source entries and confirms equal resulting sequences
  after object-key reversal. A synthetic test confirms repeated equal facts
  remain repeated and an embedded array stays ordered. Focused corpus suite
  passed in `20261206T112741702053Z`; full 101-test suite passed in
  `20261206T112836363893Z`.
- **Alternatives:** Adopt sorted fact order for candidate child addresses;
  require ordered facts/explicit IDs; or preserve source map order as semantic.
- **Decision:** Keep sorted order as a tested candidate only. Do not make it
  canonical until `facts[]` ordering semantics are settled. Keep
  `legacy_emission_ordinal` distinct from the sorted candidate index.
- **Reason:** The normalization is deterministic for this corpus and preserves
  values, multiplicity, and nested arrays, but those properties alone do not
  establish equivalence under a STREAM fold. Equal duplicate facts still lack
  a content-based way to distinguish occurrences.
- **Limits:** Python's JSON serialization is not a canonical STREAM encoding
  or hash. No runtime state, log address, references, or independently ordered
  facts are tested.
- **Status:** Candidate normalization exercised; canonical child ordering and
  duplicate occurrence identity remain open.

## A-037 — Audit the normative sibling-fact ordering contract

- **Question:** Do the design sources establish a semantic ordering rule for facts within one entry, sufficient to justify canonical sorting and child fact addresses?
- **Evidence:** `notes/fact-order-contract-source-audit.md` checks kernel plan §§2.2, 3.1 and 6.2, structured reading, and the claims/evidence questions. The plan defines `facts[]`, requires sequence order and stable log/fact addresses, and makes the fact address include `fact_index`; the claims/evidence document explicitly leaves canonical hashed unit and address granularity open. None specifies a sibling-fact permutation law or determines how `fact_index` is assigned. The structured-reading source describes a per-fact loop and append order without defining sibling permutation semantics.
- **Decision:** Do not make the candidate sorter normative or assign its indexes as canonical child addresses. Keep sibling-fact ordering, fold semantics, and canonical index assignment open for an explicit design decision.
- **Reason:** Address relevance is stated, but address assignment and semantic effect of order are not. Deterministic corpus normalization cannot prove replay equivalence.
- **Limits:** This is a source-text audit, not a runtime experiment or owner decision. It does not resolve whether ordering should be meaningful or invariant.
- **Status:** Source evidence narrows the open question; contract remains unresolved.

## A-038 — Audit the candidate-seed/canonical-record interface

- **Question:** Do the current seed and kernel-plan documents jointly define an encodable, addressed, replayable candidate bootstrap transcript?
- **Evidence:** `notes/bootstrap-record-interface-audit.md` compares seed proposal 15 §§2–4, 8 and 13; kernel plan 12 §§2.2, 3 and 6; open-obligation inventory 17; and current Rust v1 as a separate generation. The seed defines eight forms and lifecycle concepts, but says the canonical bootstrap byte grammar is open. The kernel plan defines an entry/fact AST and address requirements, but does not map seed forms or lifecycle records into it. Document 17 explicitly lists the normative grammar and complete canonical transcript as missing deliverables.
- **Alternatives:** Treat the eight forms as entry variants; encode them as facts with definition payloads; or introduce a separate seed-operation envelope. Existing sources do not select among these or define their serialization.
- **Decision:** None on representation. Record the interface as an unresolved readiness dependency; do not treat the v1 reader or the lab's ad hoc activation transcript as candidate-seed conformance evidence.
- **Reason:** Without the mapping and canonical bytes, record/fact addresses, atomicity, replay, and cross-reader agreement cannot be demonstrated. The documents establish a future design space, not a unique wire contract.
- **Limits:** This is a source audit. It neither proves the candidate can be mapped nor concludes it cannot; no new parser or seed implementation was attempted.
- **Status:** Concrete interface gap identified; owner design decision and normative contract remain open.

## A-039 — Compare the master initialization ledger pair and readiness scope

- **Question:** Are the handoff's ODS and XLSX ledger snapshots substantively different, and does the candidate readiness matrix cover the ledger's full first-operation scope?
- **Evidence:** `notes/master-ledger-readiness-crosswalk.md` records both source hashes, matching modification timestamps, and a read-only cell comparison after converting ODS to XLSX with LibreOffice. All 38 worksheet names matched; there were no differences in nonblank cell content, formulas, or cached values. The note separately maps ledger rows H01–H09 against the eleven `first_entry_readiness.csv` gates.
- **Decision:** Treat the two files as equivalent in saved nonblank cell content for this snapshot only; retain the warning that they are separate files and not automatically synchronized. Treat processing-readiness and semantic operation coverage as distinct assessments.
- **Reason:** The workbook pair's identical cell content resolves which saved snapshot the audit read, while its first-log rows include assertion, transfer, and grant examples beyond the narrower question of whether a reader can deterministically process an arbitrary first input.
- **Limits:** The check excludes formatting, comments, charts, drawings, named ranges, and other workbook metadata, and does not prove ongoing synchronization. The crosswalk does not certify the workbook's candidate interpretations or completeness of STREAM's intended capability set.
- **Status:** Snapshot cell-content consistency demonstrated; readiness/capability scope distinction recorded.

## A-040 — Trace bootstrap authority versus an explicit grant

- **Question:** Must a first ordinary operation have an explicit `MAY` grant, and how does bootstrap authority relate to authenticated identity?
- **Evidence:** `notes/initial-authority-dependency-audit.md` traces kernel plan 12 §3.3 and §§5–6; candidate seed 15 §§2–3, 8.1, 8.4–8.8, 11–13; and cross-generation questions in 17. The seed examples give entity creation a direct authenticated-caller-equals-steward guard; the attributed claim example requires admissible subject/kind references but no explicit grant guard; the protected move explicitly requires a live grant and binding. The kernel plan says Genesis creates initial administration and lowers it into `MAY` projections.
- **Alternatives:** Seed-level root rule later projected into MAY; temporary bootstrap-steward guard; MAY-only Genesis representation with `@steward` as shorthand; or distinct local single-writer and governed profiles.
- **Decision:** No policy selected. Preserve the distinction: bootstrap trust/authentication, an explicit grant occurrence, and operation-specific admission are not interchangeable. Record the `@steward` versus Genesis `MAY` representation as an unresolved cross-version contract.
- **Reason:** Existing examples indicate that explicit grants are required for at least one protected transition but not for every ordinary claim. A complete canonical transcript and normative grammar are missing, so exact acceptance behavior cannot be established.
- **Limits:** This is a source-level dependency audit, not an authentication or authorization implementation test. “No grant guard specified” in the claim example is not treated as proof of universal public claim permission.
- **Status:** Dependency path narrowed; initial authority policy and first transcript remain open.

## A-041 — Trace the candidate first claim and protected action

- **Question:** What must exist before a first attributed claim and later protected action, and do the examples prove either is reachable from Genesis?
- **Evidence:** `notes/first-claim-and-protected-action-trace.md` sequences seed/profile, Genesis, definitions/activation, referent creation, `says`, identity binding/principal, bounded grant, and move using 12 §3.3, 15 §§2–4 and 8.1–8.8, and missing deliverables in 17. The source sequence calls entity creation the first ordinary domain action; `says` requires admissible subject/kind refs; the move requires binding, principal, and a live scoped grant.
- **Alternatives:** Treat the displayed examples as an end-to-end order; treat them as independent examples with only local preconditions; or provide a complete transcript that fills the gaps. Current source text supports only the local preconditions and proposed order, not the complete transcript.
- **Decision:** Do not claim that a first claim is demonstrated from Genesis. Record “admissible” subject/kind, initial authorization of definitions, and the first-kind construction as unresolved prerequisites. Preserve separate conformance paths for claim-without-grant and grant-protected move.
- **Reason:** A-040's “claim without a prior explicit grant” was conditional: the claim example omits a grant guard, but assumes active definitions and admissible references. It does not specify the first operation that makes those references admissible.
- **Limits:** Source-level sequence analysis only. It supplies no implementation policy, canonical serialization, or verified transition result.
- **Status:** Dependency chain and missing first-kind/claim prerequisites made explicit; end-to-end initialization remains open.

## A-042 — Audit the identity type of Genesis roots

- **Question:** Are Genesis roots the same type as authenticated Credentials or later domain `principal(Ref)` values, and can that type be established without circularity?
- **Evidence:** `notes/bootstrap-root-identity-type-audit.md` compares plan 12 §§3.3–4 with seed 15 §§2–3, 8.5–8.6 and 11. Plan 12 names Genesis roots as principal(s) and requires the first recorder to be among them; seed 15 distinguishes authenticated `Credential` from address `Ref` and says the domain `principal(Ref)` predicate may be defined later from entity plus binding evidence. The Genesis signature does not type its roots or define their mapping to the later MAY subject. The v1 Rust contrast is included in the audit note: its Genesis roots and submitter API are strings with exact-equality checks, not authenticated Credential/Ref bindings. The WASM/browser path passes a caller-selected `as` string from localStorage to that API; the web README identifies it as a local demo, not human authentication.
- **Alternatives:** Treat roots as authenticated Credentials in a seed-level authority domain; have Genesis establish root entities plus validated binding evidence; or define a third root-identity type and an explicit map to Credential and Ref. These readings are compatible with parts of the sources but none is selected.
- **Decision:** Do not claim a source contradiction. Record the root/credential/domain-principal mapping as an unresolved type and trust-boundary contract, with potential circularity only if Genesis requires the later domain predicate.
- **Reason:** Exact identity typing is necessary to authenticate the first recorder and to evaluate later MAY grants without inferring authority from a name or from an untrusted stored claim.
- **Limits:** Source-text audit only. It does not test cryptographic binding or prove that any proposed mapping is sufficient.
- **Status:** Potential initialization cycle isolated; contract remains open.

## A-043 — Reconcile earlier root/trace findings with candidate note 16

- **Question:** Does the later seed-dependency transcript resolve the root identity, first-claim, and canonical-record gaps previously recorded in A-038, A-040–A-042?
- **Evidence:** `docs/creation/review/16-seed-dependencies-and-bootstrap-transcript.md` §§1, 3–5 supplies trusted steward credential C0, distinguishes it from domain `principal(Ref)`, declares `binding_verified(Ref,Credential)`, and provides an addressed semantic L:1–L:16 path through a protected move and refusal. §7 and its opening status explicitly say it is not frozen canonical encoding and has no implementation/conformance test. `docs/creation/review/18-seed-reduction-against-the-transcript.md` is candidate analysis, preserves supplied initial steward trust, and lists costs/limits rather than ratifying the seed. The source qualification is appended to the affected audit notes.
- **Decision:** Revise scope, not history: note 16 resolves the candidate semantic Credential/domain-principal distinction and supplies a hand-worked protected-move trace from an assumed C0. Do not continue to describe that semantic distinction/path as wholly absent. Keep open the 12 Genesis-roots-to-C0 mapping, actual authenticated envelope, canonical Entry/Fact bytes, and first `assert_claim`/first-kind admissibility trace.
- **Reason:** The transcript is stronger evidence than the earlier notes 12/15/17-only search, but does not contain a Genesis event, does not invoke `assert_claim`, and explicitly disclaims canonical encoding and executed conformance. The source catalog's “complete canonical bootstrap transcript” gap therefore remains, with more precise scope.
- **Limits:** Manual source reconciliation only. It does not establish that the candidate transcript is accepted by any implementation or that note 16 is owner-approved; note 16 itself labels its design a candidate with no specification change.
- **Status:** Earlier findings qualified by later semantic evidence; canonical initialization and implementation proof remain open.

## A-044 — Check the first-kind frontier against claim admissibility

- **Question:** Does the master initialization ledger select a first kind or define which kind/subject references the candidate `assert_claim` action may accept?
- **Evidence:** `notes/first-kind-frontier-source-audit.md` audits the workbook's `First kind frontier` sheet and candidate seed 15 §8.4 / 16 §4. The sheet has three candidate first-kind paths (predicate/operation identity, a property of kind, or a recognition predicate), all with explicit unresolved dependencies; it leaves bridge/type/unit rows open or conditional. The candidate claim action requires “admissible references” but does not define that predicate, and note 16's L:1–L:16 transcript never invokes the action.
- **Alternatives:** Use any stable predicate/operation identity; introduce a kind identity and property relation; or define a recognition rule over a declared domain. A composition is possible in principle but has no source-backed dependency or equivalence proof.
- **Decision:** Select none. Keep the first-kind and reference-admissibility contract open; do not claim a first attributed claim is reachable from Genesis or from the note-16 candidate trace.
- **Reason:** The workbook itself marks the alternatives candidate/open and identifies first-kind circularity and cross-reader identity as unresolved. An admissible `Ref` guard without a definition cannot support deterministic acceptance.
- **Limits:** Workbook/source-text audit only; it does not choose a carrier, predicate identity scheme, or kind semantics. Saved-content equivalence of ODS/XLSX is scoped to nonblank cells and the captured snapshot.
- **Status:** First-kind gap confirmed and refined; no interpretation promoted.

## A-045 — Decompose typed transition mechanics across four families

- **Question:** Which transition mechanisms can be shared across IN, IS, MAY, and TO, and which semantic laws remain family-specific?
- **Evidence:** `notes/typed-transition-cross-family-audit.md` crosswalks plan 12 §4 and Stages A/D/E, seed 15 §§5–10, transcript 16 §§4–7, reduction 18 §§5 and 8–9, the 64-cell operator matrix, and the actual IS/TO lab prototypes. It identifies a candidate shared shell (prefix-effective types, exact occurrence reads/consumes, pre-state guards, staged effects, post-state constraints, atomic commit, retained history, replay/idempotency) and distinct IN topology/intervals, IS cardinality/supersession, MAY authority/delegation/revocation, and TO paired arithmetic/conservation laws.
- **Decision:** Keep this a source-grounded decomposition only. Do not infer that a shared consume/produce representation makes the four operators semantically interchangeable. Keep unsupported/open cells and missing IN/MAY prototypes visible.
- **Reason:** The current prototypes implement one IS cell and one TO cell; the matrix has 16 provisional instant defaults and 48 open/unsupported phase cells. Note 16 exercises a protected parent/grant example but not a general relation transition engine.
- **Limits:** No new transition code or conformance tests were added. The decomposition inherits the candidate signatures and examples; those are unratified, and canonical input/authentication/replay remain unresolved.
- **Status:** Shared-versus-specific obligations made explicit; Stage A and common evaluator remain open.

## A-047 — Audit temporal membership identity and historical rollups

- **Question:** Does the candidate separation of structural topology and temporal membership define enough identity and query rules to produce conformance oracles for close/reopen, cycles, and historical rollups?
- **Evidence:** `notes/temporal-membership-identity-audit.md` compares plan 12 §4 and BKL-04 with note 16's exact-occurrence forest move and notes 18/19's scope limits. The sources name edge identity, intervals, effective time, and required vector topics, but do not fully map topology-edge identity to interval-occurrence identity, define close targeting when opens repeat/overlap, select the cycle graph, or specify whether historical rollups traverse only edges effective at query time.
- **Alternatives:** The note records competing candidate readings for reopen, close target, cycle scope, historical traversal, and parent moves. These are illustrative; none is selected.
- **Decision:** Treat BKL-04's acceptance list as a test-topic checklist, not a complete executable oracle. No topology or interval semantics are promoted.
- **Reason:** Without identity linkage and query rules, expected results are not uniquely calculable for the acceptance cases. This is a gap in candidate text, not evidence of contradiction or impossibility.
- **Limits:** Source audit only. A wider corpus search and ledger review are the next evidence-gathering steps; a missing rule in the reviewed sources does not prove the owner never specified it elsewhere.
- **Status:** Missing semantics are localized for further source search and review.

### A-047 source-search qualification

A broader repository search found prior candidate material: analysis note 05 says interval identity is assigned at begin; the Bundy interval reconstruction lab describes exact reader-resolved `cites` pairing, including duplicate live begins and closing one exact target. This narrows the claim: interval identity and close-target ideas exist in a separate lens method. It does not establish that the method governs general IN, define the edge-to-interval mapping, or answer historical rollup traversal. The A-047 note was amended with this evidence; no policy was selected.

## A-048 — Convert temporal IN acceptance topics into conditional vectors

- **Question:** Can BKL-04's close/reopen, nested membership, cycle, and historical-rollup acceptance topics be made reviewable without pretending missing policies are settled?
- **Evidence:** `notes/temporal-membership-vector-scaffolds.md` defines six concrete inputs and labels each outcome as a Bundy-method candidate, a conditional illustration, or underdetermined for general IN. It explicitly distinguishes membership occurrence identity from topology identity and effective-time queries from log-prefix operations.
- **Decision:** Keep all six vectors as non-normative scaffolds. Use them to focus later decisions and implementation; do not use them as current conformance tests.
- **Reason:** Half-open interval/cites pairing has candidate support in the Bundy lens material, but the general-IN mapping and topology/query policies are not selected.
- **Limits:** Analytical vector design only; not run against a reader. Several expected outcomes are intentionally conditional or unspecified.
- **Status:** Acceptance topics are now concrete enough for owner review; normative oracle remains open.

### A-048 engagement correction

A command-line engagement was mistakenly recorded as `changes` for source analysis note 05 even though it was only read. The lab engagement was corrected to retain only `uses`; `record.py lab index` regenerated the CSV. The note itself and this audit remain lab changes. No source document was edited.

## A-049 — Audit IN direction and phase as independent axes

- **Question:** Do the candidate `IN × direction × phase` cells have defined semantics across instant/begin/end/sample?
- **Evidence:** `notes/in-direction-phase-crossproduct-audit.md` compares plan 12's IN into/open and out/close rule with its separate phase definition and explicit full legality-matrix requirement, note 19's independent coordinate/phase axes, v1 phase examples, and the separately scoped Bundy interval method. It lists all eight cells and distinguishes candidate instant behavior from unspecified non-instant combinations.
- **Decision:** Keep direction and phase independent; do not identify IN+/IN− with begin/end. Retain the non-instant cells as open/unsupported and instant semantics as candidate pending exact time, matching, and projection rules.
- **Reason:** The plan explicitly requires relation × direction × modality × phase semantics; the reviewed sources do not provide the IN cross-product.
- **Limits:** Source audit, not proof that the rule is absent from every workbook or older file. No cell policy or implementation was selected.
- **Status:** A new Stage A sub-gap is localized. Cross-check coordinate/phase ledgers next.

### A-049 coordinate/phase ledger cross-check

The current matrix contains four provisional instant IN cells and twelve unsupported/open non-instant cells. Legacy corpus rows assigned to IN/into/begin and end are `ACT` entries selected by the old verb/phase position map; the row audit confirms no typed-context derivation. The saved master workbook's relation calculator maps a binary witness to interpretive relation labels, its phase sheet counts four independent phase combinations, and its `INVITE`/`JOIN` IN/into candidates are unadopted and phase-unspecified. Thus neither source supplies the IN direction × phase table. A-049 now records this provenance and clarifies that the matrix's placeholder no-state-change behavior is not a kernel refusal decision.

## A-050 — Audit MAY direction, phase, and grant validity

- **Question:** Do MAY's direction, phase, and grant-validity semantics form a complete candidate contract?
- **Evidence:** `notes/may-direction-phase-and-validity-audit.md` compares plan 12's grant/revoke signature and BKL-03 validity tuple with seed 15's one-use issuance/consumption path, note 19's broader issue/restrict/consume/revoke vocabulary, current v1 GRANT/REVOKE, and the candidate matrix.
- **Decision:** Keep direction, phase, and validity as separate concepts. Keep non-instant MAY cells open/unsupported; treat instant grant/revoke behavior as candidate pending effect subtype, validity, and refusal details.
- **Reason:** No reviewed source maps begin/end/sample into MAY or reconciles consumption/restriction with the plan's grant/revoke pair. A validity window can differ from log order and from a durative operation.
- **Limits:** Source audit only. No full MAY prototype or conformance vectors; no policy or cross-generation mapping selected.
- **Status:** MAY contract gap localized. Next evidence should extend the machine-readable operator table and exercise named grants, validity, expiry, revocation, consumption, delegation, descendants, and possible-mode realization.

## A-051 — Distinguish MAY effect subtypes from direction

- **Question:** Do issue, restrict, consume, revoke and expiry reduce to the binary MAY direction, or do they need typed suboperations/effects?
- **Evidence:** `notes/may-effect-discriminator-audit.md` reconciles plan 12's `into=grant/out=revoke`, seed 15's atomic exact-occurrence consumption inside a protected move, note 18's consume/produce delta, note 19's wider list, and BKL-03 grant subsumption/validity.
- **Decision:** Keep issue, consume, revoke, restrict and expiry distinct in analysis. Treat seed consumption as evidence for an action-internal exact consume set, not proof that MAY-out means consume. Select no encoding.
- **Alternatives:** Binary direction with consume in action effects and restriction by child grant; explicit effect subtype; activated policy mapping direction to effect. Their trade-offs and distinguishing cases are recorded in the note.
- **Reason:** These effects have different actors, targets, lineage, descendant behavior, and postconditions; direction alone does not state those distinctions.
- **Limits:** Source reconciliation only; no implementation, owner policy, or conformance test.
- **Status:** The MAY effect-discriminator obligation is concrete. A machine-readable effect table and authority-profile comparison remain future work.

### A-051 engagement lookup correction

The recorder rejected a `file:` reference including the canonical `labs/<id>/files/` prefix. Corrected the source engagement to the lab-relative `file:notes/initial-authority-dependency-audit.md`. This was a reference-format error; the source file existed and was not changed.

### A-051 machine-readable crosswalk

Created `experiments/context_probe/may_effects.csv` with separate rows for issue/grant/enable, action-internal consumption, revocation, restriction/attenuation, and expiry. Each row records its semantic class, candidate matrix-cell mapping (or explicit absence), trigger, occurrence identity, actual/possible projection, history, time, descendants, cited sources, and unresolved rules. This makes no new policy choice and is not yet the full operator workbook.

### A-051 engagement-order correction

The first explicit engagement for `experiments/context_probe/may_effects.csv` ran before `lab save` had placed the new file in the lab's held files, so the recorder rejected it as unknown. The save captured the file and auto-recorded it as a change; the explicit engagement was then added successfully. No artifact was lost.

## Tracker snapshot — 2026-12-06

Read-only GitHub connector searches against `babbworks/stream` for `repo:babbworks/stream is:open` returned zero open issues and zero open pull requests. This records the tracker state at query time; it does not prove there is no pending work in local files, branches, or untracked worktrees, and it does not change any GitHub state.

### A-051 distinguishing-vector file

Created `experiments/context_probe/may_effect_vectors.csv` with eight structured review vectors. Coverage now separates issue, same-action pre-state guard, one-use consumption/idempotent retry, direct revoke, grant validity endpoints, attenuation, possible-mode isolation, and delegation/descendant behavior. The status column distinguishes candidate support from unresolved oracle; input/output bytes, refusal codes and owner decisions are not invented. The file is a review backlog, not executed conformance.

### A-051 vector-oracle refinement

Manual source review narrowed two vector outputs before any conformance use. MAY-V02 now says the entire atomic action is refused with no domain delta (only refusal/audit/idempotency history may advance), following seed 15 §7. MAY-V06 now says only that an attenuated child does not itself authorize beyond its scope; whether the parent continues to authorize broader rights is explicitly unresolved. This removes unsupported certainty from the first vector draft.

## A-052 — Audit TO direction, phase, quantity and settlement

- **Question:** Do TO direction, phase, modality, future effective time and settlement evidence jointly define all candidate transfer cells?
- **Evidence:** `notes/to-direction-phase-settlement-audit.md` compares plan 12's anchored paired-posting signature and nonnegative quantity; note 18's `q>0` rewrite and open reservation/partial/external cases; note 19's distinction between future obligation and possible modality; current v1 Books end-phase implied consumption; and the narrow TO/out/instant probe.
- **Decision:** Keep direction, phase, modality, effective time and evidence/settlement separate. Keep only instant paired postings candidate; non-instant phases open. Do not use the v1 activity-use/end-phase posting as the unfolding TO/end definition. Preserve the `q>=0` vs `q>0` discrepancy; select no zero rule.
- **Reason:** The source generations have related but nonidentical scopes, and phase alone does not establish exchange settlement or an actual balance effect.
- **Limits:** Source/prototype audit only; no TO lifecycle implementation or settlement conformance vectors.
- **Status:** TO phase/settlement and quantity-domain obligations localized; conditional vectors are next.

### A-052 distinguishing-vector file

Created `experiments/context_probe/to_effect_vectors.csv` with eight review cases. It preserves the `q=0` mismatch, separates actual future obligations from hypothetical transfers, and marks lifecycle, external-boundary, partial-settlement and sample outcomes as candidate or open. Cases state evidence, unresolved rules, matrix links and limits; no numeric/settlement policy is promoted.

### A-052 vector-file creation correction

The first Python creation command for `to_effect_vectors.csv` failed with `SyntaxError: unterminated string literal` because an apostrophe ended a single-quoted Python value. No TO vector file was created by that attempt. The file was then created using consistently double-quoted Python strings; the subsequent recorder save captured it. The earlier A-052 note describes planned coverage; this correction records when the artifact actually came into existence.

## A-053 source-search correction

An initial combined source-search command used a double-quoted shell pattern containing backticks around `IS`. Shell command substitution ran and emitted `IS: command not found`; that command output was discarded as evidence. The source review was rerun with safe quoting and narrow searches. It verified the actual Register source is `design/stream/relativity-of-data.md` (there is no `design/stream/the-register.md`); v1 AMEND behavior there is specifically described for posting legs. No source was modified by the failed search.

## A-053 patch-placement correction

An initial README/audit-log patch looked for the A-052 vector-creation paragraph in the audit log, but it is in README. The patch tool rejected the patch atomically and changed no files. The corrected material was appended to README and this audit log.

## A-053 — IS claim direction and phase

- **Question:** What does current evidence establish for IS direction × phase, and can v1 Register amendments or generic fact retirement fill the open cells?
- **Evidence:** `notes/is-direction-phase-claims-audit.md` compares plan 12 §§4/4.1 and its Register resolutions, note 19 §§4–7, note 15 §§8.4/8.8, v1 `relativity-of-data.md`, the 64-cell matrix, and the narrow IS prototype.
- **Decision:** Keep only the scoped into/instant candidate. Keep out/instant and begin/end/sample open. Do not equate withdrawal, supersession, Books posting correction, or generic fact retirement. Keep temporal shape, effective time, modality and evidence distinct.
- **Reason:** Sources define a direction proposal and a sample intuition, but do not give the cell-specific lifecycle, target, evidence, conflict and replay rules required for deterministic semantics.
- **Alternatives:** Treat out as one generic correction; translate it to retire; treat sample as knowledge/evidence; infer begin/end from interval intuition. These exceed reviewed evidence and obscure differing effects.
- **Limits:** Source audit and review scaffold only; no policy selection or executable conformance vectors.
- **Status:** IS direction/phase gap localized; the stage-A table and replay oracle remain open.

## A-054 worktree-path correction

A source-inspection command was launched with a mistyped worktree path. Process creation failed before the command executed, so there was no output or filesystem change. The intended inspection was rerun from the lab worktree.

## A-054 — First-kind identity spaces

- **Question:** What identity space does the claim's `kind:Ref` inhabit, and what must be initialized for subject/kind references to be admissible?
- **Evidence:** `notes/first_kind_identity_space_audit.md` compares note 15 §8.4, note 16 §§1/4/5, plan 12 §§3/3.5, the three first-kind worksheet candidates, and the lab's explicitly assumed IS kind fixture.
- **Decision:** Select no first-kind constructor or identity space. Keep K-level predicate/signature identity, S-level domain kind identity, and K-level recognition/classification rules distinct; allow a layered composition only as an open hypothesis requiring an explicit join.
- **Reason:** Source documents name an admissibility guard but never define or invoke it. The three ledger candidates have different bootstrap dependencies; no source resolves their stable identity, type, criterion, or prefix-effective eligibility.
- **Alternatives:** Treat the kind as a predicate definition; as a domain object; as a classifier result; or as a layered combination. Their required premises and risks are tabulated in the note/CSV; none is promoted.
- **Limits:** Source/type-space audit only. No chosen policy, implementation, or canonical first-claim transcript.
- **Status:** First-kind ambiguity is now localized to identity space, typing, admission and linking; end-to-end claim readiness remains unproven.

A first attempt to save A-054 ran `record.py lab save` from the worktree; the recorder reported `no lab` and captured nothing. This is a working-directory constraint. Save is now being run from the canonical repository as required by the recorder's lab index.


A lab check caught absolute local paths in the A-054 chronology as prohibited machine-specific data and found the generated engagement index stale after the new source links. The paths have been generalized; the index is being regenerated. This entry intentionally contains no local path.

## A-055 — Genesis root to steward mapping

- **Question:** How can the Genesis `roots` field and initial administration bind to note 16's C0 without confusing it with a domain Ref/principal?
- **Evidence:** `notes/genesis_root_to_steward_mapping_audit.md` compares plan 12 §3.3/§4, notes 15 and 16, the Genesis/root audit, and current v1 actor-string behavior as a separate generation.
- **Decision:** Select no root type or MAY projection. Preserve distinct types for root, authenticated Credential, domain Ref, and `principal(Ref)` unless a declared equality/adapter proves otherwise. Treat Genesis-to-MAY lowering as an open contract obligation.
- **Reason:** Note 16 supplies coherent semantic C0 stewardship but starts from profile inputs; plan 12 requires Genesis roots and MAY projection but does not type/bind roots or connect them to C0. The documents do not specify authentication, single/threshold semantics, or an adapter.
- **Alternatives:** Credential roots, key-id roots, domain-Ref roots, or a distinct seed-defined RootId; composition is possible but requires a versioned explicit mapping. Discriminating cases are recorded in the audit.
- **Limits:** Source/type integration audit only; no canonical bytes, cryptographic proof, selected profile, or end-to-end transcript.
- **Status:** Genesis root identity mapping localized; contract and first-operation execution remain open.

## A-056 — Whole-plan gate inventory

- **Question:** How much of the intended unfolding-kernel breadth in plan 12 is evidenced by the current initialization lab, and what is still missing at each formal gate?
- **Evidence:** `notes/initialization_breadth_gate_audit.md` compares plan 12 Stages A–H and BKL-01–06 against current lab audits, crosswalks, prototypes and recorded evidence scopes.
- **Decision:** Mark only partial research/prototype evidence for A–D, open gate evidence for E–G, and H as dependent on prior gates. Mark BKL-01 open at acceptance scope and BKL-02–06 partial research only. No stage gate is claimed passed.
- **Reason:** The existing artifacts establish scoped candidates and localized gaps, while the plan gates require deterministic cell contracts, exhaustive derivation/corpus work, complete independent readers, projection parity, round trips, domain benchmarks and verified conversion.
- **Alternatives:** Treat matrix/probe existence as gate completion; infer later-stage readiness from source analysis; omit unstarted stages from the status. Rejected because gate evidence must match each gate's full scope.
- **Next priority:** Join Stage A/D dependencies in a typed canonical transition envelope: input/operation/fact identities, prefix, guard/authority refs, staged delta, refusal outcome and replay address. Keep unresolved profile choices visible and seek an explicit selection before claiming a conforming end-to-end transcript.
- **Limits:** Snapshot of this lab and plan, not exhaustive search of every repo/worktree/tracker; status is evidence inventory, not conformance or approval.
- **Status:** Full breadth and next dependencies are visible in `experiments/context_probe/initialization_breadth_gates.csv` and `bkl_acceptance_crosswalk.csv`; no plan gate passes by this audit.

## A-057 — Typed canonical transition envelope

- **Question:** What minimum typed boundary connects submitted input, prefix-effective `step`, accepted semantic facts and durable refusal/retry history without putting outcomes inside domain projections?
- **Evidence:** `notes/typed_canonical_transition_envelope_audit.md` compares plan 12 §§2.2/3.4/5/6 and BKL-06, notes 15 §§4–7, note 16 §§5/7, and A-056's stage gate inventory.
- **Decision:** Use attempt/outcome separation as a candidate analysis model, not frozen syntax. Keep accepted canonical Entry, refused outcome, authenticated recorder, input digest, receipt, typed delta and audit state distinct. Leave field layout, address allocation, validation precedence and same-vs-separate refusal journal unresolved.
- **Reason:** Sources require canonical semantic records, prefix checks, atomic effects, stable identities, durable refusals and idempotent retries, but do not define how invalid raw submissions or refusals fit the Entry/Fact AST and integrity chain.
- **Alternatives:** Store tagged Accepted/Refused outcomes in one canonical journal; store accepted Entries in the semantic log and use a separate authenticated outcome journal; other explicitly versioned compositions. Each needs deterministic address, integrity, replay and retry rules.
- **Limits:** Cross-source contract audit only; no canonical grammar, bytes, profile selection, implementation, or conformance trace.
- **Next discriminator:** Once the owner/profile chooses the refusal-address/journal model, specify a trace spanning acceptance, atomic effects, malformed and unauthorized refusal, idempotent retry and key conflict with exact digests, positions, K/B/C/A deltas and replay results.
- **Status:** Stage A/D shared envelope boundary localized; canonical outcome model remains open.

### A-057 README patch correction

An attempted patch expected paraphrased A-057 README wording and was rejected atomically; no file changed. The current README paragraph was inspected and the source-backed refinement was appended directly. The failed patch made no source edits.

### A-057 source-backed refinement

Review of plan 12 §1 (log as ordered trace of accepted operations and recorded refusals) alongside §5 (journal records submission outcomes) narrowed one earlier open question. The *logical* trace must order both outcome kinds; a physically separate refusal store is acceptable only if positions, atomic commitment, replay and integrity are integrated into that same trace. The initial `journal_position?` sketch was too open; it now requires a logical position for every journaled refusal while leaving address type and physical storage open. `transition_envelope_fields.csv` was updated to match. This does not determine whether duplicate retry delivery creates a new journal record.

The field crosswalk was further refined to distinguish claimed identity from authenticated recorder and to make the shared logical outcome position explicit. A malformed or unauthenticated refusal may have no authenticated recorder, but that absence does not make a user-supplied label trusted.

## A-058 — Outcome sequence discriminator

- **Question:** What mixed accepted/refused/retry trace follows from the typed envelope sources, and what must alternative physical journals preserve?
- **Evidence:** `notes/outcome_sequence_discriminator.md` applies plan 12 §§1/3.1/5/6, BKL-06, note 15 §7 and note 16 §§5/7 to six symbolic submissions; `outcome_sequence_vectors.csv` carries each step's logical position and K/B/C/A effects.
- **Decision:** Keep one logical ordered outcome trace. A tagged journal and separate but atomically cross-bound physical stores remain candidate representations; an unbound unordered refusal channel is inconsistent with plan 12's stated trace. Distinguish logical outcome count from domain-event count: same-key/same-digest redelivery returns the original receipt without a new domain event; optional delivery audit placement remains open.
- **Reason:** This clarifies the interaction among durable refusals, address order, idempotency and state immutability without selecting a byte format or making all retries new domain operations.
- **Alternatives:** Tagged outcome sum; integrated separate stores; unbound refusal side channel. The first two remain possible pending integrity/replay mechanics; the last is not supported by the source contract.
- **Limits:** Symbolic review scaffold only; no executable state machine, concrete positions, receipt grammar, digest profile, storage implementation or conformance result.
- **Status:** The logical-order constraint has a six-step discriminator; physical journal and retry-audit contract remain open.

## A-059 — Canonical identity namespaces

- **Question:** Which identity namespaces must the initialization/replay contract distinguish, and where do source designs permit address reuse?
- **Evidence:** `notes/canonical_identity_namespace_audit.md` compares plan 12 §§3.1/6, notes 15 §§3/8, 16 §§4–7, 18 §§2–4, existing v1 `kernel-identity.md`, and A-057/A-058 outcome findings.
- **Decision:** Treat identities as typed namespaces; permit deliberate reuse only with a type tag, domain, prefix/liveness rule and non-collision invariant. Note 18's tagged birth-occurrence referent is a candidate scoped to its transcript, not a universal ID unification.
- **Reason:** The sources give different semantics to content hashes, stable positions, fact occurrences, definitions, referents, request keys, credentials, names and receipts; conflating these breaks retry, replay, authority or historical reference behavior.
- **Alternatives:** Generic IDs everywhere; content-addressed entities; birth-occurrence addresses as all entity IDs; typed namespaces with selected address reuse. The latter is the only candidate that preserves all presently stated distinctions without ruling out implementation reuse.
- **Next discriminator:** Build a typed reference/address constructor table and counterexamples before compact address widths: duplicate equal claims, multi-output action, retired/reborn referent, retries/conflicts, duplicate definition content and label aliases.
- **Limits:** Source/type audit only; no canonical address encoding, widths, or implementation.
- **Status:** Identity categories and constraints are explicit in the CSV; constructor mappings and canonical reference format remain open.

### A-059 CSV validation correction

The first parser check incorrectly asserted 12 total CSV rows; there are 12 identity classes plus the header, so the assertion exited 1 even though CSV parsing succeeded. No artifact was changed by the check. The corrected check asserts 13 total rows and consistent field counts. Treat the first failure as a test expectation error, not evidence of malformed data.

## A-060 — Typed reference constructors

- **Question:** Across Genesis and the eight seed forms, what typed identities are consumed/produced, when do they become resolvable, and what survives retirement/refusal?
- **Evidence:** `notes/reference_constructor_crosswalk.md` and the machine-readable constructor table compare plan 12 §§3.1/3.3/6.2, note 15 §§3–4, note 16 §§4–7, note 18 §§2–5, and A-057–A-059.
- **Decision:** Require each candidate constructor to specify identity inputs/outputs, prefix/liveness, and refusal behavior; keep namespaces typed even when a tagged address is deliberately reused. Treat note 18's birth-occurrence `Ref` and grant-occurrence capability as scoped candidate reductions, not generic ID collapse.
- **Reason:** Stable addresses, definition activation, retry keys, equal tuple occurrences, fresh binders, retirement and content digests have different semantics; identity needs to survive while active/liveness projections change.
- **Alternatives:** Independent allocator for all entity IDs; address reuse via tagged birth occurrences; content-addressed definitions; record/slot definitions; generic untyped references. Sources support some scoped alternatives but do not select canonical address algebra.
- **Next discriminator:** Resolve entry/outcome/fact position composition, definition address plus digest, external referent imports and multi-output ordering before compact address widths; then run the duplicate/equality/liveness counterexamples listed in the note.
- **Limits:** Source-derived interface crosswalk only; no new syntax, implementation, address widths or conformance run.
- **Status:** Constructor identity dependencies are explicit; canonical address algebra remains open.

## A-061 — Reference identity counterexamples

- **Question:** Which identity conflations fail against candidate source cases, and what address policies remain open after A-060?
- **Evidence:** `notes/reference_identity_counterexample_audit.md` derives 12 discriminators from plan 12 §§3.1/6, notes 15 §§3–5/8, note 16 §§4/7, and note 18 §§2–5; the vector CSV records result, identity relation, evidence grade and open rule.
- **Decision:** Retain typed occurrence addresses and typed Ref tags as the working candidate family. Permit birth-occurrence-as-Ref only in the scoped note 18 model; require stable Ref continuity if the birth occurrence can be retired. Do not equate content digests, request keys, credentials, labels, or referents.
- **Reason:** Equal tuples can be separate occurrences; same-key retries map to an old outcome; different-key equal claims may create distinct occurrences; retirement changes liveness but not historical identity; definition addresses remain prefix-governed.
- **Alternatives:** Content-address all facts/definitions, generic IDs, universal birth-occurrence refs, or typed occurrence addresses plus explicit reuse. The first three fail or remain under-specified against the recorded cases.
- **Next priority:** Analyze imported/external referents, because a birth-only constructor does not cover first references to preexisting people/devices/accounts/artifacts.
- **Limits:** Source-derived discriminators, not executable tests, canonical IDs, identity policy, or owner approval.
- **Status:** Identity counterexamples narrow the address contract; external/import identity remains open.

## A-062 — Imported and externally identified referents

- **Question:** How can a log refer to a preexisting person, device, account or artifact without treating an outside label as a self-authenticating global `Ref`?
- **Evidence:** `notes/external_referent_import_profiles.md` and `experiments/context_probe/external_referent_profiles.csv` compare five profiles against v0.1b §§5.1/5.3/6, seed notes 15/16/18, one-log/replay/kernel material and the explicit cross-log questions. Exact source files are engaged in the lab record.
- **Considerations:** Local names and `Ref`s are log/prefix-defined; authenticated `Credential`, external identifier, remote occurrence and alias decision answer different questions. Remote inclusion evidence proves a recorded statement, not real-world identity. Offline replay, identifier reuse, alias collisions/corrections, scope, privacy, authority, partial replicas and federation completeness all affect the contract.
- **Decision (research direction only):** Preserve a canonical local `Ref`; explore typed, scoped, provenance-bearing alias claims and an authorized import action. Do not resolve identity by naked string equality or a live network lookup. This selects no profile or owner policy.
- **Alternatives:** E0 log-local only; E1 external ID as canonical Ref; E2 local Ref plus alias; E3 witnessed remote occurrence; E4 authorized import. E2/E4 composition appears source-compatible but is not specified.
- **Failed lookup recorded:** An initial broad source search used nonexistent `spec/v0.1b.md` and `spec/build-specs.md` paths and returned file-not-found/truncated output. That output was not treated as evidence. The search was corrected to `spec/versions/v0.1b.md`; the cited `build-specs.md` is absent from the checked-in spec tree. Claims above rely on reviewed extant sections and files only.
- **Limits/next discriminator:** This combines v0.1b and candidate seed generations without asserting equivalence. For one concrete external class, specify import authority/evidence, key scope/cardinality, corrections/revocations, then discriminate positive match, collision, reuse, rename, correction, revocation, partial replica and offline replay.
- **Status:** Candidate boundaries and unresolved obligations recorded; no standard, implementation, or owner acceptance changed.

## A-063 — External account import vectors

- **Question:** Do the A-062 import profiles have a concrete discriminator that exercises mapping, identity continuity, partial knowledge, and deterministic replay?
- **Scope/evidence:** Nine symbolic vectors use a provider-scoped account key. Sources reviewed: note 15 §§3/5/8/9, note 16 §§4/5/7, plan 12 retry/address and replay obligations, `design/stream/one-log.md`, `design/stream/unfolding-kernel.md`, and `design/stream/integrity-and-replay.md`. Full assumptions and exact source links are recorded in the lab engagements.
- **Considerations:** Import admission and alias lookup are separate operations. A local Ref is created under an admitted action; alias lookup is prefix-relative. Key equality locates claims but alone proves no real-world equivalence. Historical mappings must remain stable across provider deletion/reuse; corrections append evidence-bearing transitions; incomplete replicas cannot treat absence as a negative; replay cannot depend on live provider state.
- **Decision (candidate invariant, not policy):** Require accepted mappings/corrections and their policy/evidence version to be journaled and replayable. Do not choose global uniqueness. AC-03's conflict expectation is expressly conditional on an exclusive-key policy; a multi-match policy changes that result.
- **Alternatives:** Treat provider key as Ref; silently replace mappings when provider state changes; infer unused from absence; query the provider during replay. These either erase local identity/provenance or violate prefix/offline determinism. No source selects the specific import or lookup algebra.
- **Limits/next discriminator:** All values are symbolic. Provider namespace, normalization, evidence adapter, authority, key-reuse/validity, uniqueness, correction/revocation, privacy, retention and federation remain unresolved. A concrete provider/domain specification is required before normative or executable conformance vectors.
- **Status:** A-062's next discriminator completed as a source-bounded review artifact; no implementation or owner decision.

## A-064 — Formalization evidence against Stage B

- **Question:** Which Stage B obligations are covered by the archived Lean probe, and which remain open?
- **Evidence:** Read archived Lean README, `Coordinate`, `Moves`, `Phase`, toolchain/build config and results note, then compared their stated theorems and limitations with plan 12 Stage B and the current breadth gate. The preserved report states Lean 4.36.0 `lake build` exited 0; this audit did not rebuild it.
- **Considerations:** The probe proves round-trip/bit-view properties for a selected encoding, phase separation, and algebraic/count properties for selected moves. Its own report distinguishes `decide` from trusted `native_decide`, says correspondence to Python is checked by 27 vectors, and says it does not prove the derivation is forced. Stage B separately requires a generated distinction tree, duplicates/inaccessible leaves, bounded depth, alternate operation orders, and proof-grade per edge.
- **Decision:** Credit the archived results only for the properties proved in that model; retain Stage B as partial. A bijective encoding is not evidence that semantic distinctions are forced. Preserve generation boundaries between the legacy move source and proposed initialization contract.
- **Alternatives:** Count Lean formalization as completing Stage B; dismiss it entirely; or count its narrow proven properties while keeping the missing tree obligations explicit. The third reading matches both the sources and gate wording.
- **Next discriminator:** Specify a candidate derivation term grammar/primitive set from the handoff, generate a bounded tree with duplicate/inaccessible leaves and operation-order comparisons, then grade each edge as proved, assumed, or empirical. Grammar/owner choices remain open.
- **Limits/status:** Read-only archive audit; no fresh build or correspondence run, no semantics or owner approval selected.

## A-065 — Derivation steps 1–13 status ledger

- **Question:** How do the recovered step grades relate to the owner-confirmed construction order, and what remains necessary to make Stage B auditable?
- **Evidence:** Compared current `design/stream/relations-and-matrix.md`, the recovered competing-versions note and owner-confirmed `monoid-steps-laws-128-001.md`, initialization white paper/logic notes, and the current Stage B gate. The primary DIGEST is explicitly reported missing in the archive note.
- **Considerations:** Construction order and semantic necessity are distinct. The recorded order is mark → operations → monoid → numbered steps → co-derived laws and 128 → table → encoding. Grades remain uneven; owner confirmation of order does not prove the splits. Step 11's “+5 kinds” heading sits beside six listed evidence links; the source does not say whether the five are additions to a baseline or how the counts relate. Step 13 lacks a clear standing grade and has a preserved first-cross alternative.
- **Decision:** Record one row per numbered step with source grade/status and a discriminating test. Preserve missing primary source, grade ambiguity and link count as open provenance issues; do not silently reconcile them. Formalization may encode ordering as an attributed dependency graph but must mark semantic-necessity edges as assumptions/open until a bit-earning consequence is shown.
- **Alternatives:** Treat the owner-confirmed chain as proof of every step; treat absent DIGEST as invalidating all recovered evidence; or distinguish quoted design claims, confirmed ordering and unproved semantic necessity. The last approach preserves available evidence without overclaiming.
- **Next discriminator:** Test the remaining O/context architectures and typed F/S witnesses, then formalize candidate step nodes/edges with proof-grade labels, duplicates, inaccessible leaves, bounded depth and alternate orders.
- **Limits/status:** This is source synthesis, not an independently generated tree or theorem. No architecture or owner policy selected.
- **Count-scope clarification:** “+5 kinds” versus six link names is recorded as an unexplained scope/count relation; it may count additions to an unstated baseline. The evidence does not prove a contradiction.

## A-066 — Generated candidate derivation graph

- **Question:** Can the attributed owner-confirmed macro order and reported numbered sequence be made into a reproducible graph while preserving open semantic forks?
- **Evidence:** `experiments/context_probe/build_derivation_graph.py` consumes A-065's ledger and writes node, edge, fork and metric CSVs. The source basis is engaged in the lab record.
- **Considerations:** A macro summary edge plus detailed step expansion yields two structural routes to M6. Structural route duplication is representational and does not establish semantic equivalence. Fork options are grouped by unresolved question and are not combined because their compatibility is unknown. Structural reachability is not semantic accessibility.
- **Decision:** Label edge types and grades; validate unique node IDs, edge endpoints and acyclicity; report semantic duplicate/inaccessible leaves as `unassessed`. Preserve all unresolved alternatives and do not promote an interpretation.
- **Result:** 20 nodes, 20 attributed edges, 10 fork options, 20/20 nodes structurally reachable from M0, and two structural M0-to-M6 routes (summary and expanded). Semantic leaf reachability/equivalence and alternate operation-order behavior remain unassessed.
- **Next:** Define a selected candidate term grammar/equality and operation semantics before generating semantic leaves or evaluating alternate operation orders. Stage B remains partial.
- **Limits/status:** Reproducible source-attributed graph only; no proof tree, theorem, conformance, or owner acceptance.

## A-067 — O working decision and coordinate coverage reconciliation

- **Question:** What do the archived O/F/S probes establish, and what remains for the full step-9 coordinate grid?
- **Evidence:** Read `o-rule-accepted-001.md`, O 64-pair specification/results/per-entry CSV, owner directions 004/005, B-probe specification/results, and the archived entry/fixture source. Sources are engaged in the lab recorder.
- **Considerations:** The O rule is an owner-accepted *working* function, not a spec adoption or proof of correctness. The archived O test passed 64/64 constructed `(R,D,M,phase)` pairs (52 strong consequences, 12 record-level) but covers only 16/64 distinct `(F,S,M,R,D)` coordinates; 48 coordinates remain. Its actor is always root; the IN guard differs from the reader; M=1/end is under-specified; consequence rules are not independent oracles. B remains an owner leaning, not a decision; old-corpus results were strict 0/75, H-prime 6/75 and verb-keyed ceiling 15/75 with 60 refused, all O.
- **Decision:** Correct A-065/A-066 statuses: step 9's full-coordinate claim remains promising/open, while a working O function is owner-accepted; O meaning is not generically unresolved in the same way as before. Keep Architecture B owner-leaning, report the corpus-test limitations, and do not infer the redesign impossible. Generate all 64 coordinate pairs × four phases from the archived CSV, with tested/missing status based only on actual row coverage.
- **Failed attempt recorded:** The first coverage generator used `parents[1]` for the archive root and tried the nonexistent worktree-relative path `experiments/research-archive/stream-2026-12-05/muse-launch-extract/labs/2026-12-03-stream-launch-paths-muse/traces/derive-function-o-64pair-results-001.csv`. It raised `FileNotFoundError`; no output was written. The root was corrected to `parents[2]` and rerun.
- **Next discriminator:** Supply valid F/S witness meanings for the 48 uncovered coordinates, resolving the effect-class-by-act versus kind-definition/conserved-unit S-source disagreement. Execute phase variants only after fixtures and a separately justified consequence oracle exist; mark nonconstructible cells open/invalid.
- **Limits/status:** Coverage inventory, not an extended O probe. It reports arithmetic coordinates and source-row presence, not semantic outcomes. No spec, architecture, or owner policy beyond the already-recorded working O decision is changed.
- **Integrity-check correction:** The first lab check failed because the recorded failed-lookup evidence included an absolute machine path, violating the lab's no-machine-path content rule. The audit entry now retains the exact relative path and failure class without that machine-specific prefix; the full lab check is rerun after this correction.
- **Validation correction:** The first CSV check exited 1 because I asserted eight columns; the header has nine. Inspecting parsed rows also found two unquoted commas in step 9's `current_status`, yielding eleven cells on that row. I quoted the field and normalized step 11/13 grade text. The failed check made no file changes; the CSV parser check is rerun after the correction.

## A-068 — Sign/substance source fork

- **Question:** What typed source determines S for the role-derived candidate, and can it generate valid witnesses for the 48 uncovered step-9 coordinates?
- **Evidence:** Compared archived `derive-function-b-001.md` and its results with owner directions 004/005 and the C2 counterexample. The draft probe keys effect class by fact-kind/act; later forward design points to `k` plus a Register kind definition, with B still open.
- **Considerations:** The prior H-prime entity-kind `effect_class` table is neither the draft act table nor the later conserved-unit predicate. H-prime scores 6/75 and C2 returns sign where substance is expected; this refutes that historical table on C2, not every possible kind-property rule. Missing `k` relation semantics, property definition, unknown behavior, act-class declaration and an independent consequence oracle make semantic grid entries nonconstructible by arithmetic alone.
- **Decision (research direction only):** Keep the later kind-definition proposal as leading candidate, unselected; retain fact-kind/act effect class as competing draft and H-prime as historical control. Do not extend the O phase probe until S witnesses and an independent consequence rule are specified.
- **Alternatives:** Stored S under Architecture A; kind-derived S; act-effect-derived S; historical entity-kind lookup. Their key domains and evidence grades are explicit in `experiments/context_probe/sign_substance_source_fork.csv`.
- **Graph update:** A-066's generator now records the three distinct S-source options as fork F05; current graph has 13 fork options. The old A-066 count describes its original snapshot.
- **Limits/status:** Source reconciliation and discriminator design only; no architecture/spec adoption, implementation, or owner decision. Existing 48-coordinate coverage remains inventory-only.

## A-069 — Relation-specific `kind` roles and S-source limits

- **Question:** Do the existing candidate fact roles support one uniform interpretation of `k` as the input to S across IN, IS, MAY, and TO?
- **Evidence:** Compared the four-family equations and S earn-its-bit requirement in review 19 §§3/7, the candidate AST role provenance in `role_audit.csv`, the source-to-AST caution in `role-context-join-audit.md`, and the relation/Books definitions. Review 19 gives `IS_k` as an observation predicate, describes TO as a directed effect with quantity/unit specialization, and explicitly says the families overlap. The candidate role audit reports IN `subject+object`, IS `subject+kind+measure`, MAY `subject+object+kind`, TO `subject+object+kind+measure`; that audit is provenance of a candidate encoder, not an adopted grammar.
- **Considerations:** The `kind` slot is absent from the current candidate IN signature, names an observation kind in the IS equation, and appears in different candidate signatures for MAY and TO. The owner's “kind has a conserved unit → substance” forward direction does not state that these relation-specific roles share one domain or property. Review 19 says S concerns the described act's typed effect, not record bytes; representations can describe conserved resources without themselves being those resources.
- **Decision (research direction only):** Bound the 2026-12-03 kind-derived proposal: retain it as a candidate to test per relation, with conserved TO effects the best-supported applicability, but do not claim it supplies a total S function. Record the relation-wise contract gap and discriminators in `experiments/context_probe/sign_substance_relation_crosswalk.csv`.
- **Alternatives:** One universal `k` property; relation-specific `k` interpretations; an explicit typed-effect/representation relation independent of the candidate `kind` field; or stored S. Current sources do not select among them.
- **Next discriminator:** Define candidate semantic roles independently of their serialization slot names, then produce same-coordinate witness pairs for each R that distinguish resource/condition effects from representations using a separate observable consequence rule. Mark cells invalid/open where the candidate grammar cannot construct them.
- **Limits/status:** Source reconciliation only. The role signatures are candidate model requirements; no full AST mapping, rule, architecture, spec or owner policy is adopted.

### A-069 validation correction

The first ad hoc CSV check expected eight cells after `DictReader` but observed nine: spaces before opening quotes caused two `source_defined_relation` rows to parse as extra columns. The assertion made no edits. Rewrote the four rows with Python's `csv.writer`; the corrected parser check confirms four rows with eight consistent columns. This was a validation-command/data-quoting issue, not evidence for or against the S-source interpretation.

## A-070 — Archived S-direction completeness and one TO witness candidate

- **Question:** Does later archived direction settle the meaning of `k`/S, and do the current examples provide any pair that isolates the S coordinate?
- **Evidence:** Rechecked all archived `owner-direction-batch1-001..007.md` files and `unfoldment-workshop-answers-001/002.md`. Direction 006 concerns the “1 unit of kind” genesis and first activation; direction 007 concerns deriving laws and the 128 via monoid/steps. Neither states a later relation-wide S rule or supplies a same-coordinate S witness. The candidate coordinate/examples and bit-earning criteria in review 19 §§5,7,8 were compared with the Books contract.
- **Considerations:** Review 19 assigns SEND `4F` and PAY `6F`: both decode to F=world, M=actual, O=other, R=TO, D=outgoing and differ only in S. It gives copy/delivery versus quantity/resource laws as consequences. These source examples make S-TO-01 a strong candidate for a bit-isolating discriminator, but SEND can denote an original artifact/resource transfer and PAY can denote only an instruction; the named activity may need decomposition. The current mapping table is explicitly a candidate, not proof.
- **Decision (research direction only):** Record SEND/PAY as a proposed witness pair, not an earned or validated bit. Require a shared subject/boundary/counterparty and independently evaluated delivery and Books effects; split sub-events when communication and settlement are conflated.
- **Next discriminator:** Instantiate S-TO-01 with explicit typed operands, prefix-effective definitions, a fixed owner boundary, and independent delivery/quantity oracles. Reject the pair as an S witness if any coordinate besides S changes or if the consequences are keyed from the labels.
- **Limits/status:** Search was limited to the preserved launch-paths archive's seven numbered owner directions and two workshop-answer notes plus current review 19 and Books sources. It does not prove no later clarification exists outside this repository snapshot. The vector is a design scaffold, not an executable test or owner decision.

### A-070 validation correction

The first ad hoc witness-CSV assertion expected eleven columns, but the declared schema has twelve. Parsing showed one row with twelve cells; the assertion made no edits. The corrected check expects twelve columns and independently decodes coordinates `4F` and `6F`, confirming that only S differs. This corrected the validation expectation, not the candidate's semantic status.

## A-071 — Synthetic SEND/PAY S discriminator fixture

- **Question:** Can the candidate SEND `4F` / PAY `6F` pair be made concrete enough to test S while keeping its consequence oracles independent of S?
- **Evidence:** `experiments/context_probe/s_step9_to_witness_fixture.json` supplies a shared payment transaction, payer-side boundary, external counterparty, actual status, world target, TO relation and outgoing direction. It gives a prefix-effective candidate kind property for each case, separate typed operands, and separate expected oracles: delivery/receipt with zero payment-Books delta for a message copy; exact `-5/+5 USD` per-unit Books movement for settlement. The fixture structure and coordinate-only-S difference were checked with the JSON parser and coordinate decoder.
- **Assumptions exposed:** `kind:payment-instruction`, `kind:copy`, `kind:USD`, their candidate conserved/nonconserved properties, evidence ref, and exact AST field interpretation are fixture-only. The F/M/O/R/D values are held as fixture constraints; this does not test their derivation. An accepted transfer and message receipt are assumed as observed facts; no external payment network is contacted.
- **Decision (research direction only):** Keep S-KIND as the hypothesis under test, not as an adopted rule. Treat delivery state and per-unit Books deltas as the two independent outcome oracles; neither oracle may read S. Keep the pair invalid as evidence if a kind property is unknown, an additional coordinate changes, or either oracle infers its result from the S label or verb name.
- **Confounders:** Sending an original artifact or a resource-bearing copy may be substance; a PAY instruction without settlement is sign; transmission and settlement can be different facts. The fixture decomposes these and lists falsifiers but cannot establish the domain event semantics on its own.
- **Next:** Specify a candidate typed fact grammar and an executable evaluator for both projections, or revise the fixture when a source-backed grammar is selected. Then run it under same-prefix definitions and verify zero unintended projection deltas. No phase cross-product or 48-cell coverage claim follows from this pair.
- **Limits/status:** Synthetic discriminator only; no runtime execution, corpus result, semantic proof, implementation/spec change, or owner approval. The candidate is narrower than the 48-coordinate goal and does not close Stage A/B/C/D.

### A-071 validation record

The ad hoc JSON validation parsed the artifact, asserted two cases at `4F`/`6F`, distinct delivery versus Books oracle names, and explicit `does_not_consult` declarations for both oracles. An independent bit decode confirmed that only S differs. This validates fixture structure and coordinate arithmetic, not the truth of its fixture assumptions or outcome expectations.

## A-072 — SEND/PAY candidate fails strict plan-12 TO contract

- **Question:** Does the synthetic S-TO-01 pair instantiate the existing candidate AST/operator contract, or does it require a semantic extension?
- **Evidence:** Plan 12 §2.2 specifies relation/direction/modality/phase plus `subject?`, `object?`, `kind?`, `measure?`; §4 defines TO specifically with account anchor, counterpart account, unit, exact quantity, and paired signed postings. Review 19 §§3–4/7–8 gives TO a broader directed-effect/typed-exchange reading and explicitly distinguishes copy policy from quantity/resource laws. The fixture's PAY settlement maps to the former account/unit shape; its SEND message copy retains the source and has no Books delta, so it does not.
- **Considerations:** Encoding the message as a conserved account-to-account posting would change the specified consequence; treating the copy as a nonconserved quantity is outside the strict TO invariant. Moving SEND to another relation would change R and invalidate this S-only pair. The two source proposals may be reconciled by a richer operator, but that adds a transition contract not in plan 12's current table.
- **Decision (research direction only):** Downgrade S-TO-01 from an executable witness candidate to a contract-fit discriminator. Preserve its independent oracle descriptions but do not run it as valid TO or count it toward earning S. The JSON now labels the broader-review-19 dependency; the candidate matrix and relation crosswalk reflect the incompatibility.
- **Alternatives:** Extend TO with typed copy/delivery effects; classify representation delivery under another R and forgo this isolated pair; or find another S pair admitted by strict TO with independently different consequences. No option is selected.
- **Next:** Inspect source-backed examples/signatures for an S pair that fits an existing strict relation contract, or formalize the broader relation-19 TO contract and compare its projection/refusal obligations with plan 12. Keep inaccessible cells open until this is resolved.
- **Limits/status:** Proposed plan text is not a ratified spec; this finding is a conflict between two candidate contracts, not proof of normative invalidity. No code/reader test, standard edit or owner decision.

### A-072 validation correction

The first contract-fit edit script updated the JSON fixture, note and README, then exited before updating the CSVs because `csv` was not imported in its inline script. A following parser assertion caught the stale crosswalk and witness status. No CSV was corrupted. The correction imported `csv`, updated both tables, and validated four crosswalk rows with nine columns; the failure did not change the semantic conclusion.

## A-073 — First post-Genesis readiness and initial-quantity fork

- **Question:** What must be true before the first accepted post-Genesis operation, and do the preserved sources agree on how the kind definitions and first quantity become available?
- **Evidence:** Compared plan 12 §§3–4, owner direction 006, workshop answers 001 Q1 and 002 root-book account, owner directions 004/005, seed language 15 §8, note 16's addressed trace, and the existing Genesis/first-kind audits. The prefix requirements and competing events are tabulated in `experiments/context_probe/first_post_genesis_readiness.csv`; detailed analysis is in `notes/first_post_genesis_readiness_contract.md`.
- **Considerations:** Direction 006 says Genesis begins from one unit of kind, followed by IS entries defining kind-kind and kind-cross; its interpretation is left open. Answer 001's author interpretation says first TO places the initial quantity from Genesis; answer 002's explicitly non-adopted root-book account says Genesis already holds 1 unit:cross and first TO moves it out. Plan 12's Genesis constructor has no explicit amount/unit field and lowers to IN/IS/MAY, not TO. Seed language 15/16 still lack first-kind/admissible-Ref rules and a Genesis-root-to-steward binding trace.
- **Decision (research direction only):** Separate readiness milestones: seed activation, first working-log Genesis, first post-Genesis definition, first conserved transition, and first application claim. Do not assume the first post-Genesis operation, root-book balance, or initial quantity placement. Require prefix-by-prefix K/S state, identities, authority, and deltas before any first-entry claim.
- **Alternatives:** Genesis seeds the quantity; a first TO places a Genesis-sourced quantity; Genesis/seed supplies a typed primitive or initial condition; initial state is represented by another constructor. No source contract selects one.
- **Next discriminator:** Build a candidate prefix transcript only after exposing the selected bootstrap premise and type identity; include kind-kind, kind-cross, initial quantity, first TO, and first claim with refusal variants and replay. The existing `genesis_lifecycle.py` covers only a single-root lifecycle slice and is not this transcript.
- **Limits/status:** Source reconciliation only; contradictions between workshop elaborations are not treated as owner decisions. No code, spec, Genesis schema, root-book policy or readiness status changed. The A-073 gap is linked into Stage D and R04 in the machine-readable breadth/readiness crosswalks.

## A-074 — Initial quantity, Kind/Unit identity, and first TO dependencies

- **Question:** Can the preserved Genesis accounts support a single typed, prefix-valid first balance and first TO without adding unstated minting or forward-reference behavior?
- **Evidence:** Compared owner direction 004's explicit Kind/Unit separation with later direction 006's “kind cross” interpretation; workshop answer 001's first TO placing a Genesis-sourced quantity with answer 002's non-adopted first TO moving a Genesis-held balance out; and plan 12's K/S split, Genesis constructor, and conserved TO signature. The five accounts and their source statuses are tabulated in `experiments/context_probe/genesis_initial_quantity_contracts.csv`.
- **Considerations:** These accounts differ in both sort assignment (`cross` as a Unit vs a Kind used as a quantity type) and prefix timing (quantity enters at Genesis vs first TO). For one unit, plan 12's internal TO has `b_(n+1)=b_n-q e_i+q e_j`, so `1^T b_(n+1)=1^T b_n`; by induction it cannot create nonzero net quantity from an empty state. An external source/sink needs its own explicit boundary effect. A complete design must identify a Genesis/seed initial balance, explicit source/mint constructor, or prior source balance; it must also define whether identity in K suffices before a Register definition is active.
- **Decision (research direction only):** Keep the conditional bootstrap cycle open rather than asserting it: it occurs only if Genesis needs an active Register definition that is introduced solely by a later first IS and no seed/forward-reference rule exists. Treat TO as conserved transfer under plan 12 until a different constructor is explicitly selected. Do not merge Kind, Unit, measure, Book/account, or Root identities by name.
- **Next discriminator:** Specify the first balance with distinct typed identifiers at each prefix; run the first IS/TO only once the seed-vs-Register lookup contract, root-book identity, and initial source are explicit. Check zero-sum per-unit deltas and replay-equivalent state after Genesis, each IS, and the first TO.
- **Limits/status:** Necessary-condition analysis of proposal/workshop sources; not a proof, implementation run, selected model, or owner decision. No status/version/spec change. The new first-balance and Kind/Unit gaps are linked into Stage D and R04 in the machine-readable breadth/readiness crosswalks. A conservation recurrence was added to the analysis note to make the no-mint result auditable.

### A-074 evidence refinement

The first refinement script wrote the conservation section to the analysis note, then failed to match the existing A-074 sentence and therefore did not update the audit log. No other file was changed by that failed match. The exact A-074 text was then updated to record the equation and the external-source/sink condition.

## A-075 — Prefix models under the first-balance conservation invariant

- **Question:** Which preserved first-quantity stories can fit plan 12's strict internal TO after applying A-074's invariant, and what extra assumptions would each need?
- **Evidence:** Reconciled Plan 12 §§3–4, workshop answer 001's Genesis-source/first-TO-placement account, workshop answer 002's Genesis root-book/first-TO-movement account, and owner direction 006 with the per-unit conservation recurrence in A-074. Five prefix models (including the proposed plan as listed and an explicitly analytic seed-native alternative) are enumerated in `experiments/context_probe/first_balance_prefix_models.csv`; analysis is in `notes/first_balance_prefix_model_comparison.md`.
- **Finding:** Ordinary internal TO cannot mint a first unit from zero. Workshop answer 001 can fit only if Genesis already contains a typed source-account balance or declares a boundary-source effect; “Genesis” itself is not a TO account. Workshop answer 002 can have a conservation-valid later transfer only if Genesis has already installed a typed root-book balance. Plan 12's listed Genesis fields do not state either initial balance. Direction 006 leaves quantity sort/account placement unresolved.
- **Decision (research direction only):** Exclude “ordinary TO creates +1 from empty Books” under the strict plan-12 operator. Preserve Genesis initial balance, explicit external issuance, and seed-native initial balance as distinct unresolved contracts. Do not treat the analytic seed-native option as source-backed or owner-approved.
- **Next discriminator:** For any candidate, provide prefix K/S, unit/account identities, balance before/after each event, source authorization, and replay; otherwise keep first balance and Stage D readiness open.
- **Limits/status:** Conditional derivation from plan-12's proposed conservation rule, not a design-version choice or implementation proof. Workshop elaborations remain unadopted. The prefix-model gap is linked into Stage D and R04 in the breadth/readiness crosswalks.


## A-076 — Join initialization readiness to the typed transition envelope

- **Question:** Can the first-log readiness and first-balance dependencies be expressed using one shared attempt/outcome/typed-delta/replay boundary, while keeping source choices explicit?
- **Evidence:** Joined A-057's candidate envelope and logical outcome order, A-058's retry/refusal discriminator, A-073's first post-Genesis milestones, and A-074/A-075's initial-quantity and conservation analyses. The row-level crosswalk gives each candidate event its input identity, effective prefix, operation/fact identity, guards/authority, delta, outcome, replay address, source status, and blocker.
- **Considerations:** The three initial-balance rows are mutually exclusive branches. A Genesis-held balance requires constructor data omitted from Plan 12's listed schema; a boundary source requires an explicit source/sink law; a seed-native balance is an analytic alternative not asserted in the sources. E5 ordinary TO depends on a balance already existing and cannot mint under the strict internal conservation rule. Malformed attempts have raw-byte identity but no semantic fact identity. Reusing an accepted retry key resolves to the original outcome rather than creating a new domain event.
- **Decision (research direction only):** Record the composition obligations in `notes/initialization_transition_join.md` and `experiments/context_probe/initialization_transition_join.csv`. Do not construct a synthetic accepted Genesis-to-TO trace while its initial-balance branch, Kind/Unit identity, and prefix-effective typing remain unresolved.
- **Alternatives:** Declare an assumed source balance in a fixture (rejected because it would mask the bootstrap question); select one historical workshop narrative (rejected because it is not adopted); or preserve alternatives and state the trace blocker (selected).
- **Validation:** The first CSV check expected 12 total rows but the artifact has 11; that assertion made no edits. The corrected parse verified 10 data rows, consistent widths, unique row identifiers, and the intended E0–E5/R1–R2 set. Run the lab recorder's `lab save`, `lab index`, and `lab check`. No tests or runtime were run.
- **Limits/status:** Compositional source audit only; no wire schema, journal format, policy, implementation, canonical design change, or owner decision.


## A-077 — Exhaustive two-element model sensitivity for candidate seed terms

- **Question:** Do the seed-workbook equations `X²=id` and `C²=C` force the eight existing candidate product/cross forms to have distinct meanings, or are their value distinctions interpretation-dependent?
- **Evidence:** Enumerated every 2-element algebra with M in the carrier, X a total involution, C a total idempotent unary function, and P any total binary operation: 2 × 2 × 3 × 16 = 192 models. The generator and per-model/aggregate tables are `experiments/context_probe/finite_model_enumerator.py`, `finite_model_cases.csv`, and `finite_model_summary.csv`; the assumptions and interpretation are detailed in `notes/finite_model_sensitivity.md`.
- **Result:** Across the full model class, the eight syntax forms evaluate to only 1 or 2 distinct values (80 and 112 models, respectively); no model yields eight distinct outputs. Every one of 28 syntax-form pairs is equal in some models and different in others. The tested orders `C(X(M))`/`X(C(M))`, `X(P(M,M))`/`P(X(M),M)`, and `P(M,X(M))`/`P(X(M),M)` likewise have both equality and inequality cases.
- **Considerations:** This exhausts only the stated two-element model class; it does not exhaust larger carriers, typed or partial operations, extra axioms, or intended semantics. A finite countermodel here refutes only an unqualified claim that the two equations alone force these value distinctions under this carrier and signature. The structural terms can remain distinct under the current rewrite rules while their evaluated values collapse.
- **Decision (research direction only):** Add the result to Stage B evidence as a finite model sensitivity result; keep the gate partial. Do not infer relation meanings or update the canonical design. Require selected/derived sorts, equality and combine semantics before broader enumeration or proof grading.
- **Validation:** Ran the enumerator as an analysis and parsed the generated CSVs, checking exact model count, consistent row widths, unique model IDs, and summary totals. This was not a test-suite run.
- **Limits/status:** Bounded exhaustive analysis; no semantic adoption, proof of the full tree, runtime change or owner decision.

## A-078 — Remote synchronization and external backlog check

- **Question:** Is the Stream checkout current with its remote, and is there an open GitHub issue or pull request that should steer the continuing initialization work?
- **Evidence:** Canonical checkout is on `main`; after `git fetch origin`, `HEAD` and `origin/main` both resolve to `b9dce8da7625809a7daff2e1b6f496133f125ae6`, and `git rev-list --left-right --count HEAD...origin/main` returned `0 0`. GitHub connector repository metadata identifies `babbworks/stream` with default branch `main`; connector searches returned no open issues and no open pull requests. `gh auth status` succeeded, and `gh issue list` plus `gh pr list` independently returned empty arrays.
- **Considerations:** The commit history is synchronized, but the working tree is not clean: lab index files and this saved lab are modified/untracked, and an unrelated pre-existing untracked `a.out` remains. Do not conflate remote freshness with a clean tree or remove any of those files. The empty GitHub issue/PR searches mean no external GitHub tracker item surfaced; they do not establish that no work is pending in repository documents or other systems.
- **Decision:** Treat repository plans, Stage A–H gates, BKL-01–06, handoff notes, and the lab's open blockers as the current actionable backlog. Continue from Stage B finite model sensitivity and the unresolved Stage D initialization contract; do not create an issue or push anything without an explicit request.
- **Limits/status:** Read-only remote/tracker check plus `git fetch`; no branch update, commit, push, issue or PR mutation occurred. The remote head was already equal to local `main`.
- **Tooling correction:** The first audit-log append targeted the canonical repo cwd, where `notes/audit-log.md` does not exist, and wrote nothing. A following save/index/check command ran against the unchanged lab state; the repeated lab check remained at zero failures. The entry was then appended at the correct worktree path.

### A-078 validation correction

The first post-append lab check rejected the absolute local checkout path in the saved note. The checker reported `audit-log.md contains a machine path`. Replaced the absolute path with “canonical checkout” and scanned the audit log for common absolute-path prefixes; none remain. No repository code or GitHub state was changed by the failed check.


## A-079 — Type obligations for product-cross seed terms

- **Question:** Does treating `P` as an ordered product constructor type-check the candidate crossed forms `X(P(...))` under the currently stated `X:U→U`-like equations?
- **Evidence:** The seed workbook leaves operator signatures incomplete, says Cartesian-product semantics need added interpretation, and explicitly notes repeated C requires typing/lifting. Mapped six alternatives (free terms, monomorphic carrier, product result without lift, independent product overload, pointwise lift, and role-sorted asymmetric lift) in `experiments/context_probe/typed_seed_signature_options.csv`; analysis is `notes/typed_seed_signature_audit.md`.
- **Finding:** A distinct product result sort makes the base P terms typeable but leaves outer X ill-typed unless an overload/lift or different encoding is supplied. A monomorphic carrier closes the expression but makes P an arbitrary binary operation rather than a retained ordered pair. Pointwise/product and role-sorted lifts are additional semantic choices. Involution must be stated for each sort on which X acts.
- **Considerations:** The free syntax probe is internally well-formed because every operation constructs a term; this must not be mistaken for a typed denotational algebra. The prior 192-model search applies to arbitrary monomorphic P over a two-element U and does not model ordered product semantics. These results concern separate candidate model classes.
- **Decision (research direction only):** Keep the product-cross typing gap explicit in Stage B and do not choose a lift or rewrite the existing source contract. Require sort-indexed signatures and equations before claiming semantic derivation.
- **Validation:** Parsed the CSV and checked row widths and unique candidate labels. No tests were added or run.
- **Limits/status:** Candidate type-contract analysis only; no owner selection, canonical design change, or executable typed evaluator.


## A-080 — Exhaust product-cross capacity for ordered pair results

- **Question:** Under a typed Cartesian-product interpretation of `combine`, can four base relation forms and their four crossed forms yield eight distinct result values?
- **Evidence:** Fixed U={0,1}, M=0, X_U as the two-state swap, P(a,d)=(a,d), enumerated all three idempotent C maps on U and all ten involutions X_Q on Q=U×U, for 30 combinations. Script and outputs: `experiments/context_probe/product_lift_enumerator.py`, `product_lift_cases.csv`, `product_lift_summary.csv`; analysis: `notes/product_cross_lift_capacity.md`.
- **Finding:** No case produces more than four distinct result values because every base and crossed value remains in Q (|Q|=4). Ten cases have four base results and four total values; the remaining twenty have two base results and two, three, or four total values. Eight distinct act labels therefore cannot be encoded injectively by these result pairs alone.
- **Considerations:** This is a result-capacity statement, not a claim that eight act identities are impossible. An act may include an operation tag, transition, occurrence ID, or distinct act sort. The ten X_Q maps satisfy only involution; they need not be coherent lifts of X_U. The 2×2 carrier and actual product P are explicit hypotheses.
- **Decision (research direction only):** Record the cardinality consequence for the two-by-two product candidate and keep representation of act identity open. Do not select one lift or claim this defeats wider product/transition models.
- **Validation:** Generator reported 30 combinations, three C maps, ten X_Q involutions, maximum four distinct outputs, zero eight-output cases. Parsed case/summary CSVs for row count/width. No test suite run.
- **Limits/status:** Conditional finite result only; no operator semantics, design status, or owner decision changed.


## A-081 — Test direction consequence on positive/crossed transition pairs

- **Question:** In the two-by-two product candidate, which product-level involutions make each crossed form produce a distinct before/after transition from its corresponding positive form?
- **Evidence:** Extended A-080's generator to define an explicit candidate mapping `positive=(q,q)` and `crossed=(q,X_Q(q))`, then enumerated the same three C maps and ten X_Q involutions. Output is `experiments/context_probe/product_lift_transition_cases.csv` and `product_lift_transition_summary.csv`; explanation is `notes/crossed_act_transition_discriminator.md`.
- **Result:** Across 30 cases, unique transition-pair counts are {2:4, 3:8, 4:9, 6:6, 8:3}. Eight unique transition pairs occur only when C(M)=1 (four distinct base products) and X_Q is fixed-point-free (three double transpositions). Identity and fixed-point-containing swaps leave at least one direction case with no transition effect.
- **Considerations:** This defines positive as identity and crossed as application of X_Q; that is an added candidate semantic interpretation, not selected by the sources. An operator tag or occurrence identity could keep act labels distinct without a state change, but that does not itself earn a direction consequence under the bit-earning criterion. Other intended act semantics require other independent consequence oracles.
- **Decision (research direction only):** Retain as a conditional discriminator for transition-level D distinction; update Stage B inventory but keep the operator algebra and meaning open.
- **Validation:** Generator output totals 30 models; parsed case/summary CSVs for row counts, unique identifiers and widths. No test suite run.
- **Limits/status:** Finite candidate model only; no owner approval, canonical law, runtime, or design status change.


## A-082 — Conditional prefix dependency graphs for initialization

- **Question:** Which exact bootstrap assumptions create first-kind or Genesis/Unit dependency cycles, and what candidate contracts order the prerequisites without those cycles?
- **Evidence:** Encoded six explicit models in `experiments/context_probe/initialization_dependency_models.py` and generated `initialization_dependency_edges.csv` plus `initialization_dependency_models.csv`; analysis is `notes/initialization_dependency_graph.md`. Inputs include Plan 12 first-log order and conserved TO, candidate first-IS ordering, and separate analytic seed/issuance options.
- **Result:** Register-only self-typing has `IS₁ → active kind-sort → IS₁`; Genesis carrying a balance under a Unit defined only by later IS has `Genesis → IS₁ → IS₂ → Unit → Genesis`. Seed-supplied Unit plus Genesis balance, seed-native balance handoff, and post-IS authorized boundary issuance are acyclic under their listed assumptions. Ordinary internal TO from zero is instead rejected by the conservation invariant.
- **Considerations:** The cycles depend on explicit premises and are not unconditional claims about the sources. Acyclicity does not prove a valid profile: each candidate still needs canonical identity/sort, root-book, authority, issuance or balance, activation, and replay contracts. The graph treats bootstrap authority as a prerequisite and does not conflate Credential, Root, and domain Ref.
- **Decision (research direction only):** Keep the three acyclic paths as distinct alternatives and use the cycles as profile discriminators; do not select a bootstrap route or mark Stage D ready.
- **Validation:** Generator reported two conditional cycles, three acyclic paths, and one arithmetic contradiction; parsed both CSV outputs and checked model/edge identifiers and status consistency. No test suite was run.
- **Limits/status:** Dependency analysis only; no runtime, canonical change, owner decision, or implementation claim.


## A-083 — Integrate root identity with first-operation authority paths

- **Question:** Do any Genesis root identity candidates supply the authority needed for Genesis admission, first IS activation, initial quantity, ordinary MAY, and first claim?
- **Evidence:** Joined A-055 G1–G4 (Credential, key ID, domain Ref, RootId), the initial authority dependency audit, Note 16's C0 profile distinction, and A-082's three acyclic quantity routes in `experiments/context_probe/initialization_authority_integration.csv`; narrative is `notes/initialization_authority_integration.md`.
- **Result:** No candidate completes the chain. G1/G2/G4 can conditionally separate bootstrap credentials/root IDs from domain Ref, but lack a selected Genesis-to-initial-admin/MAY adapter. G3 matches ordinary MAY's Ref sort but requires a pre-Genesis Ref/principal and credential binding or risks a bootstrap cycle. Each root model also remains independent of the Unit/balance constructor, seed handoff, or authorized boundary-source requirements. First-claim admissibility is still absent from the addressed protected-move transcript.
- **Considerations:** Note 16 permits C0 to invoke designated bootstrap actions and distinguishes it from `principal(Ref)`; this supports authority before domain principal creation but does not define Genesis root bytes or projection. Credential authentication, root membership, principalhood, grants, and claim-reference admissibility are separate predicates.
- **Decision (research direction only):** Preserve the four identity paths and three balance routes without pairing them into a selected profile. Treat bootstrap authority as an unresolved Stage D contract across each route.
- **Validation:** Parsed the four-row crosswalk for widths/unique root-model keys and reconciled statuses against the source audits. No tests run.
- **Limits/status:** Source integration audit only; no selected root type, MAY bridge, issuance authority, first claim, or owner decision.


## A-084 — Construct a conditional Genesis-to-first-claim witness

- **Question:** Can the candidate seed/action language be composed into a prefix-ordered first attributed claim once the missing profile choices are made explicit, and what negative cases follow?
- **Evidence:** Crossed Plan 12 first-Genesis order, Note 15 primitive types/Ref creation/activation/guards and `assert_claim`, Note 16 C0 and `says` signature, A-055/A-083 root binding gaps, and K-PROP1 from the first-kind frontier. Trace: `experiments/context_probe/conditional_first_claim_trace.csv`; analysis: `notes/conditional_genesis_first_claim_trace.md`.
- **Conditional construction:** Candidate G1 maps authenticated Credential C0 to the sole Genesis root/bootstrap steward. L2 proposes entity, `label(Ref,Bytes)`, `says`, and creator/claim actions; L3 activates them and an explicit allowlist for the active `label` definition ref as K-PROP1; L4 creates entity P; L5 records `says(C0,P,d_label,value)` after complete-scope subject and active-kind checks. The claim does not assert truth or emit `label(P,value)`.
- **Negative/retry results:** Missing envelope proof, unknown subject in a complete scope, pending kind, and active but unlisted/wrong-signature kind are candidate refusal vectors; incomplete scope must remain Unknown/Incomplete. Same key+digest returns the prior receipt; a distinct key can create a separate equal occurrence. Durable refusal grammar/addresses remain open.
- **Considerations:** This avoids a self-typing loop by supplying primitive Ref and a profile allowlist, but thereby adopts additional assumptions for the experiment. The source's “admissible references” phrase does not select these rules. The direct C0-to-Genesis adapter is likewise explicit and unselected. No first-balance/TO or domain-principal readiness is implied.
- **Decision (research direction only):** Preserve the witness as a conditional G1/K-PROP1 route and separate first-claim readiness from initial Book/TO readiness. Do not promote its authority or admissibility rules.
- **Validation:** Parsed the CSV for consistent width, unique step IDs, and expected positive/refusal/retry cases. No tests were run and no canonical bytes/runtime were produced.
- **Limits/status:** A reviewable semantic candidate only; no owner choice, frozen contract, cross-reader replay, or general claim readiness.


## A-085 — Correct the conditional claim trace's Genesis root type

- **Question:** Does A-084's positive trace respect Plan 12 §3.3, which requires Genesis root principal(s), while Note 16 distinguishes authenticated Credential C0 from domain Ref/principal?
- **Evidence:** Re-read Plan 12 §3.3, Note 16 §§1/3–5, A-055's G1–G4 root map, and the A-084 trace CSV/note. Plan 12's root type is not fully operationally specified but is described as principal(s); Note 16 explicitly says C0 is separate from later domain principal(Ref). A-055 G4 proposes a seed-defined RootId/bootstrap-principal sort distinct from Credential and Ref.
- **Finding:** A-084's initial wording put Credential C0 directly in Genesis roots, an unsupported sort conflation against the Plan 12 field description. The concrete path still needs a typed root adapter.
- **Correction:** Revised the conditional trace to use an explicit G4 extension: authenticated C0 maps to distinct RootId R0; Genesis roots list R0; a profile adapter grants the bootstrap role. The trace now flags reconciliation of RootId with Plan 12's root-principal field and encoding as an open contract. The predicate-ref K-PROP1 and admissibility assumptions remain unchanged.
- **Decision (research direction only):** Retain the path only as a G4/K-PROP1 analytic extension. Do not describe it as a literal realization of the current Plan 12 Genesis schema or as an adopted root type.
- **Validation:** Parsed the revised trace CSV for width and unique step IDs and checked that Genesis root rows name RootId R0 while the claim author remains authenticated Credential C0. No tests were run.
- **Limits/status:** Source-consistency correction; no profile, root type, or design choice selected.

### A-085 validation correction

The first updated CSV assertion used the wrong positional row for the claim and then expected the literal phrase “Credential C0” in a field that records only authenticated C0. Neither assertion wrote files. The corrected check keyed rows by `step` and verified Genesis names RootId R0 (not Credential C0) while the accepted fact is `says(C0,P,d_label,value)`.
A follow-up check that asserted the literal substring `Credential C0` was absent also failed because the field explicitly says “not Credential C0”; it wrote nothing. The final check verifies the complete phrase `Genesis roots contain R0, not Credential C0` and the accepted claim tuple by step ID.

## A-086 — Reconcile Stage C round-trip reports and remaining acceptance evidence

- **Question:** Is the Plan 12 Stage C “74/75 vs 75/75” item still unresolved, and what specifically remains to pass the gate?
- **Evidence:** Re-read Plan 12 Stage C, `experiments/context_probe/corpus_audit.csv`, `role_audit.csv`, the context/role notes, and the earlier A-012 audit. Parsed the corpus CSV: 75 source rows, semantic_fact_count totals 401, 74 exact-byte results, 75 parsed-JSON semantic results, and one byte mismatch at row 41. Its source matches the intentional noncanonical conformance fixture whose expected result is rejection. All context records remain lookup-only and consume no typed context fields.
- **Considerations:** The 75-row source inventory and 401 legacy emitted facts have distinct cardinalities; neither is a selected canonical candidate AST inventory. Parsed-JSON equality sorts object keys and is not byte identity. The expected rejection should remain a negative vector. Source row coverage, legacy role provenance, AST coverage, context derivation, role/signature adequacy, and canonical candidate round trips are separate evidence claims.
- **Decision:** Mark the reported discrepancy resolved, retain Stage C as partial, and state the actual open requirements: canonical per-fact AST/source mapping, per-fact six stored and three derived bits plus derivation trace and full-position mapping, relation-signature role coverage with counterexamples, and deterministic context derivation or explicit retained context fields. Do not promote the legacy counts or positional lookups to gate evidence.
- **Artifact:** `notes/stage_c_corpus_role_acceptance_audit.md`; revised Stage C row in `experiments/context_probe/initialization_breadth_gates.csv` and summary in `notes/initialization_breadth_gate_audit.md`.
- **Validation:** CSV parsed structurally and counts independently calculated; the row-41 fixture identity/expected rejection reconciled to A-012 and Plan 12. No tests run.
- **Limits:** Research inventory only; no canonical AST, context rule, relation signature, or encoding was selected.

## A-087 — Compare the four-role vocabulary with each candidate relation signature

- **Question:** Does `subject/object/kind/measure` provide a complete, minimal, lossless mapping to the four proposed relation signatures in the checked legacy corpus?
- **Evidence:** Read Plan 12 §4 signatures and role semantics, the synthesis's statement that role uniqueness is not established, and all 401 `role_audit.csv` emissions. Recomputed by relation: IN 75 (6 explicit-complete); IS 207 (1 explicit-complete); MAY 84 (2); TO 35 (13), for 22/401 explicit-complete total. Under the conditional attached-IS subject rule, 152/401 are candidate-complete (22 explicit plus 130 inherited completions); 249 remain incomplete. Of 175 attached IS key/set facts receiving a candidate subject, 45 still lack measure. Examples of mismatches include attached IN without a subject, MAY without an action/scope object, IS `kind+object` with no candidate measure, and TO emissions missing one or more of subject/object/kind/measure.
- **Considerations:** These are field-presence and legacy-encoder compatibility results, not judgements that source events are invalid. Alias rules, canonical expansion, inheritance, role semantics, and stable child identity are unselected. The role union uses all four names, and TO uses all four at once, but that does not prove uniqueness/minimality or encode interval, recorder, evidence, authority path, book, transaction, or boundary data.
- **Decision:** Preserve the four-role set and operator signatures as a candidate convention only. Do not claim total corpus fit, minimality, losslessness, or forced semantics. Require explicit per-relation alias/inheritance rules and counterexamples before a canonical mapper is built.
- **Artifacts:** `experiments/context_probe/role_signature_fit_audit.csv`; `notes/role_signature_fit_audit.md`; README and Stage C gate crosswalk links/status.
- **Validation:** Parsed all 401 source rows, recomputed relation and completeness counts, generated the four-row summary, and checked its row width and totals against `role_audit.csv`. No tests run.
- **Correction/clarification:** A-031's “22 explicit to 152 candidate” is a total-count comparison; it does not mean 152 facts were newly completed by inheritance. This audit makes the 130 incremental completions explicit.
- **Limits:** Candidate signature compatibility audit only; no canonical AST or relation mapping selected.

## A-088 — Check content-key uniqueness and order stability in the 75-entry corpus

- **Question:** Do exact duplicate attached facts prevent the current corpus from receiving stable comparison positions after object-key-order normalization?
- **Evidence:** Ran `experiments/context_probe/audit_fact_key_stability.py` against all corpus entries. It re-encodes each source after recursively reversing object-member order while preserving arrays, applies the existing structural `canonical_fact_key` to attached emissions, and compares sorted key sequences. Results: 75 entries, 326 attached emissions, zero duplicate-key excess, sorted keys agree in 75/75 entries, and raw emission order agrees in 2/75 (changes in 73/75). The row-level CSV reports each count.
- **Considerations:** This resolves the tie question for the present corpus under this key, so no tie-break was needed for a corpus-only comparison order. A synthetic duplicate still shows content alone cannot distinguish repeated occurrences in a broader input. Reordering stability does not establish semantic order irrelevance, candidate-AST equivalence, valid role mappings, or identity across edits/entries.
- **Decision:** Keep structural sorting as an empirical corpus comparison technique only. Do not assign canonical addresses or choose fact-list semantics from this result. Canonical expansion, array-order meaning, alias/inheritance rules, and occurrence identity still need contract decisions.
- **Artifacts:** `experiments/context_probe/audit_fact_key_stability.py`, `experiments/context_probe/fact_key_stability_audit.csv`; expanded findings and limits in `notes/source-entry-fact-order-audit.md` and README next steps.
- **Validation:** Reconciled all 75 row records with 326 attached facts, zero duplicate excess, 75 sorted-key matches, and two unchanged raw orders. No tests run.
- **Validation corrections:** First attempt omitted the experiment directory from Python's import path; second mis-unpacked the `(group, line)` corpus tuple. Both failed before file output or mutation. The corrected run imported the local module and split the line after unpacking the group; structural CSV reconciliation passed.
- **Limits:** Bounded empirical result for this corpus and one object-reversal transformation; not a canonicalization proof or semantic owner choice.

## A-089 — Separate first claim, first grant, and protected-action authority

- **Question:** Does STREAM initialization require an ordinary MAY grant before the first assertion, and how does that compare with the first explicit grant and protected action?
- **Evidence:** Rechecked Plan 12 §3.3, Note 15 §§8.1/8.4/8.7/8.8, Note 16 §§1/3–7 and L:1–L:16, the conditional G4/K-PROP1 trace A-084/A-085, the authority dependency audit, and the master ledger H02/H05–H08 crosswalk. Note 16's claim action is declared but not invoked; its L:14 grant is followed by the scoped protected move at L:15 and spent/stale refusal at L:16. A-084 accepts a conditional first claim without an ordinary grant under extra profile assumptions.
- **Considerations:** Absence of an explicit grant guard in an example is not proof of a normative grant-free policy. Bootstrap trust, authenticated attribution, domain principalhood, MAY grant occurrence, action scope, and retry receipt are distinct. Note 16 has no Plan 12 Genesis; inserting Genesis shifts addresses and requires rechecking activations and fresh occurrences.
- **Decision:** Track readiness by milestone. Do not require ordinary MAY for every bootstrap/claim operation based on the current evidence; do require an explicit named live grant for Note 16's protected move; keep claim grant policy unresolved. Treat input-processing, first claim, first grant, and protected-action readiness as separate outcomes.
- **Artifacts:** `notes/initial_authority_milestone_crosswalk.md`; `experiments/context_probe/initial_authority_milestone_crosswalk.csv`; R08/R11 additions to `first_entry_readiness.csv`.
- **Validation:** Checked source rows against cited passages and parsed seven crosswalk rows for unique milestones/consistent fields and the conditional claim-versus-protected-grant distinction. No tests run.
- **Validation correction:** The first CSV was hand-written without quoting embedded commas, producing inconsistent row widths; parser assertions caught it before reliance. Rebuilt with Python's CSV writer, then verified all seven rows and the schema. No downstream artifact consumed the malformed version.
- **Limits:** Source-bounded authority crosswalk only; no Genesis-prefixed canonical transcript, root policy, claim guard, or ordinary MAY adapter is selected.

## A-090 — Compose Genesis, first claim, grant, and protected action under shifted prefixes

- **Question:** Can Plan 12's first-entry Genesis be placed before the Note 16 bootstrap sequence while preserving a first attributed claim before the first explicit ordinary grant, followed by the protected move and refusal?
- **Evidence:** Re-read Plan 12 §3.3 and Note 16 §§3–6, L:1–L:16, plus A-084/A-085's conditional K-PROP1/G4 first-claim trace and A-089's milestone crosswalk. Constructed a semantic composition with Genesis L:1, shifted Note 16 F proposal/activation to L:2/L:3 (effective L:4), created P by L:8, inserted the claim at L:9, shifted the first grant to L:16, protected move to L:17, and spent/stale refusal to L:18. Original q9/q14 are replaced with new q11/q16; same-key retry creates no new logical position.
- **Considerations:** Composition requires new G4 RootId R0 mapping for authenticated C0; a modified F* containing `label(Ref,Bytes)`, d_label and a claim-kind allowlist; complete-scope subject admission; and a profile with no claim-specific ordinary grant check. No explicit domain grant occurrence is used for the L:9 claim, but this does not imply Genesis has no initial administrative capability or settle Plan 12's Genesis-to-MAY projection. The trace excludes initial Book quantity/TO. F* changes Note 16's bundle identity, so prior addresses, digests, fresh IDs and receipts are not reused.
- **Decision:** Retain this only as a conditional compatibility witness. It shows a coherent order under listed additions, not a contradiction-free source-selected profile or initialized reader. Keep Genesis identity, claim grant policy, canonical record/address format, initial quantity and independent replay open.
- **Artifacts:** `notes/genesis_prefixed_authority_trace.md`; `experiments/context_probe/genesis_prefixed_authority_trace.csv`; R04/R08 evidence and gap updates in `first_entry_readiness.csv`.
- **Validation:** Parsed 19 trace rows with consistent columns; checked L:1 Genesis, F* activation effective L:4, P before L:9 claim, first grant L:16, q11/q16 used at L:17, no-state-change refusal L:18, and same-key retry with no new position. Reconciled address shifts against Note 16 L:1–L:16. No tests or readers run.
- **Limits:** Hand-worked semantic integration only; no canonical bytes, proof-verification run, selected root or claim policy, first-TO semantics, or cross-reader replay.
- **Trace validation correction:** The first structural assertion revealed that the L:17 event label omitted explicit `q16` even though the pre-state/guard fields and shifted source trace require the grant occurrence. Corrected the event label to name both q16 (grant) and q11 (membership), then reran the row/address invariants successfully. The correction changed no semantic choice; it aligned the event summary with its cited source and guard fields.

## A-091 — Calculate first-quantity balance vectors and preserve unresolved unit sorts

- **Question:** Which bootstrap balance routes give a typed pre-state for the first ordinary TO, and does any route let a conserved internal TO create the first nonzero total from zero?
- **Evidence:** Re-read Plan 12 §4; owner direction 004's explicit Kind/Unit separation; owner direction 006's “one unit of kind” direction and its author-interpretation/confirmation caveat; workshop answers 001/002; `genesis_initial_quantity_contracts.csv`; and the existing first-balance prefix comparison. Generated exact rational posting vectors for eight profiles. Five profiles supply a typed first-TO vector: zero-start internal TO, Genesis root-book balance, Genesis-boundary source, post-IS explicit boundary issue, and seed-to-Genesis handoff. Three remain unevaluable by UnitRef/first-TO shape: owner 004's unresolved Genesis unit timing, workshop 001 pending unit name, and owner 006 KindRef/UnitRef ambiguity.
- **Calculated result:** A q=1 internal transfer from `(0,0)` yields `(-1,+1)` and preserves total 0; it cannot create net quantity. Genesis-root `(1,0)→(0,1)`, boundary-source `(1,0)→(0,1)` across source+target, post-IS issue then `(1,0)→(0,1)`, and the seed-handoff route each preserve total 1 during the first ordinary TO. The boundary-source profile increases internal Books 0→1 while consuming its named source. The post-IS issue profile separately changes internal total 0→1 via an explicit source constructor before TO.
- **Considerations:** Plan 12 states paired conservation for TO but does not by that equation alone impose nonnegative account balances; a negative source balance models credit/liability or a source and is not a net mint. The workshop source profiles are unadopted; Owner 004 corrects Kind/Unit conflation and Owner 006's proposed reading is still open for confirmation. A numeric amount without UnitRef cannot be checked per unit. Seed/Genesis/post-IS paths require different prefix identity and authority contracts.
- **Decision:** Keep the five vector calculations conditional, leave the three untyped/unspecified paths explicitly unevaluable, and do not select an initial balance route. Require a typed UnitRef, authenticated source, exact Genesis/seed state and replay before accepting the first-TO profile.
- **Artifacts:** `experiments/context_probe/first_quantity_vector_audit.py` and `.csv`; `notes/first_quantity_vector_audit.md`; expanded `first_balance_prefix_models.csv` with Owner 004 and post-IS issuance alternatives; README and Stage D crosswalk updates.
- **Validation:** Generator checks five typed TO total-preservation cases, boundary-source internal Books delta 0→1, post-IS source delta, seed handoff total 1→1, and prevents per-unit outcomes for the three unresolved routes. Parsed eight CSV rows and checked vector-derived totals. No repository tests or readers run.
- **Corrections:** The first generator draft returned internal helper keys outside the CSV schema and wrote only its header before failing; corrected result serialization and regenerated the CSV. The initial zero-start wording also treated nonnegative refusal as a Plan 12 requirement; revised it to say nonnegativity is a separate profile rule, while the source-backed arithmetic claim is only that total stays zero. No test suite was involved.
- **Limits:** Arithmetic under analytic profiles only. No UnitRef, nonnegative policy, source account, issuance right, Genesis schema, or first-TO semantics selected.

## A-092 — Separate UnitRef identity, definition activation, and quantity timing

- **Question:** Can a Genesis opening quantity be typed before its Unit definition is activated, and which interpretations are prefix-valid under the candidate K/S and historical-prefix rules?
- **Evidence:** Re-read Plan 12 §§3.2–3.5 and §4; archived owner direction 004's corrected Kind/Unit sort distinction; owner direction 006's later “one unit of kind” direction and explicit author-interpretation/owner-confirmation caveat; workshop answers 001/002; the genesis initial-quantity contract table; and A-091's vector results. Constructed nine compatibility cases separating UnitRef sort/identity availability, domain definition activation, quantity/source timing, and first TO.
- **Considerations:** A later IS can name/define a UnitRef that already exists in seed K only if a stable K-to-S binding is specified. If first IS creates the identity, Genesis cannot use it before that prefix without a forward-reference/deferred-validation rule. A pending amount without a UnitRef is not a per-unit Books balance. Reusing KindRef in TO's UnitRef slot is a sort error under owner 004's distinction unless an explicit adapter/unification is adopted. Internal TO from zero preserves total zero; nonnegative balance policy remains separate.
- **Decision:** Keep identity availability, definition activation, and initial-balance existence as separate conditions. Preserve the seed-identity/later-definition route, pending-unit, Genesis source/root balance, post-IS issuance, and seed handoff as distinct conditional profiles. Do not infer a future IS can retroactively type Genesis; do not infer a selected UnitRef or owner interpretation.
- **Artifacts:** `experiments/context_probe/unit_identity_quantity_prefix_matrix.csv`; `notes/unit_identity_quantity_prefix_compatibility.md`.
- **Validation:** Parsed nine unique cases with ten columns and checked the core outcomes for seed-known/later-defined identity, future-created identity at Genesis, KindRef/UnitRef sort mismatch, and zero-start conservation. Reconciled each case with the A-091 vector table and source-model records. No tests run.
- **Validation correction:** The initial structural assertion compared the seed-known/later-defined case to a different exact phrase than the CSV used; the matrix itself parsed with nine rows and uniform width. Replaced the brittle equality assertion with checks for the semantic result categories, which passed. No file change was needed for this correction.
- **Limits:** Conditional compatibility matrix only; no seed/Genesis type rule, constructor, UnitRef mapping, source authority, or canonical replay is selected.
- **Additional validation correction:** The first replacement check also used an exact substring (`total 0`) that did not match the wording `Total remains 0`; no data discrepancy was present. Changed that assertion to check the vector `(-1,+1)` and phrase `remains 0`; the full structural and semantic-category check then passed.
- **Validation correction:** A later combined validation was launched from the canonical checkout with paths relative to the lab worktree and failed to locate the new CSV. It did not mutate data; the lab save/index/check still completed. Reran the structural and semantic-category validation from the lab worktree itself; all four CSV files had expected row/column counts and the nine compatibility categories reconciled.

## A-093 — Trace legacy source paths into emitted facts

- **Question:** Can every current corpus-emitted fact be joined to its source fields without presenting legacy emission order as candidate identity?
- **Evidence:** Generated 401 privacy-minimized lineage rows for 75 source entries. Reconciled entry, legacy ordinal and relation against all 401 `role_audit.csv` rows. Independently resolved all 393 direct payload role pointers against original JSON payloads; other role origins are explicit absent markers or named constructors/entry fields.
- **Considerations:** Lineage is specific to the checked-in encoder; payload/map/array order, duplicate occurrence identity, canonical AST mapping and stable addresses remain open. Paired-leg TO expansion locates both inputs but does not establish the Plan 12 semantic validity of that collapse.
- **Decision:** Keep this as a source provenance crosswalk and use it to inform future candidate parser work. Do not promote ordinals to IDs or select ordering/address semantics.
- **Artifacts:** `experiments/context_probe/source_fact_lineage.py`, `experiments/context_probe/source_fact_lineage.csv`, `notes/source_fact_lineage_audit.md`, README Stage C audit section.
- **Validation corrections:** First pointer reconciliation found a transformation annotation embedded in a measure pointer. Separated pointer from expansion rule and reran; 401-row reconciliation and all 393 payload pointer resolutions passed. No tests or readers run.
- **Limits:** Legacy source-to-encoder lineage only; no canonical `Fact[]`, context derivation or replay proof.

## A-094 — Test source-locator stability against bounded edits

- **Question:** Are A-093 source paths stable across representation-only reordering, and do they establish occurrence identity across edits?
- **Evidence:** Generated per-entry locator/fact comparison for all 75 entries before/after recursive JSON object-member reversal. All 401 locators are unique within their entry and all 75 locator-to-fact maps remain equal; attached fact order changes in 73 entries and 282 fact ordinals move. Four synthetic vectors show value changes at one path, equal emitted facts from distinct array members whose ignored markers exchange slots on permutation, and an additive payload key preserving prior paths.
- **Considerations:** Source paths and fact content each fail as universal occurrence identity under different edit classes. Object-member order evidence cannot be generalized to source arrays; the synthetic ignored markers establish mapper information loss only, not future-language semantics.
- **Decision:** Restrict source locators to snapshot-scoped provenance. Do not adopt locators, emission ordinals, or content fingerprints as canonical fact identity; ordering, edit/version scope and duplicate-output addressing remain open.
- **Artifacts:** `experiments/context_probe/source_locator_sensitivity.py`, `source_locator_sensitivity.csv`, `source_locator_identity_vectors.csv`, `notes/source_locator_sensitivity_audit.md`, README Stage C section.
- **Validation:** Generator invariants and row-level metrics passed; 75 entries, 401 facts, 75/75 map invariance, 73 changed attached orders, 282 shifted ordinals, four vectors. No tests or readers run.
- **Limits:** Bounded legacy-mapper evidence, not a canonical AST or address contract.

## A-095 — Reconcile authority crosswalk with the later Genesis-prefixed trace

- **Question:** Does the authority milestone crosswalk accurately reflect the current A-084/A-090 evidence?
- **Evidence:** Compared the initial authority milestone crosswalk and its seven-row CSV with A-090's 19-row conditional trace. A-090 places Genesis at L:1, the first attributed claim at L:9 before first explicit ordinary grant L:16, protected move L:17, refusal L:18, and same-key retry without a new position.
- **Considerations:** The crosswalk's statement that no Genesis-prefixed semantic replay existed was stale. A-090 does exist, but it is conditional, semantic-only and hand-worked; it has no initial Book quantity/first-TO path, canonical bytes, proof verification or independent reader replay.
- **Decision:** Credit A-090 in the current prose and CSV while retaining all remaining gaps. Preserve prior audit-log entries as historical chronology.
- **Artifacts:** notes/initial_authority_milestone_crosswalk.md, experiments/context_probe/initial_authority_milestone_crosswalk.csv, this audit-log entry.
- **Validation:** Parsed the CSV for seven unique milestones and verified the updated claim and protected-move evidence reference A-090; checked the stale no-Genesis-prefixed-replay claim was removed. No tests run.
- **Limits:** Evidence inventory correction only; no authority, root, grant, claim or quantity policy selected.

## A-096 — Join Genesis authority milestones to initial quantity

- **Question:** Does A-090's Genesis-prefixed authority trace establish the typed balance and first ordinary TO needed for accounting readiness?
- **Evidence:** Compared A-090's row-level trace (Genesis L:1, protected membership move L:17, refusal L:18) with all nine A-092 UnitRef/prefix cases and A-091's balance vectors. Added one row for every unit/prefix case in a machine-readable join.
- **Considerations:** The L:17 action changes membership topology; it is not a Books TO. RootId and bootstrap authority do not supply UnitRef, quantity, root Book, issuance, or ordinary TO authorization. Genesis balance/source, post-IS issue, and seed handoff are distinct conditional additions; future-created UnitRef, pending amount, KindRef-as-UnitRef, and zero-start TO do not solve initialization under current premises.
- **Decision:** Keep authority/topology and quantity/type evidence separate; use the join to expose the missing composition contract. Select no quantity or first-TO route.
- **Artifacts:** genesis_authority_quantity_join.csv; notes/genesis_authority_quantity_join.md.
- **Validation:** Nine case IDs reconciled with A-092; A-090 effect positions and A-091 zero-start vector checked; no tests/readers run.
- **Validation correction:** The first transition assertion searched the L:17 effect text for “membership,” while the trace expresses it as retirement of q11/q16 and append of parent(A_g,C_g). The assertion failed despite the data being present. Replaced it with checks for the parent occurrence and retired q11; the corrected reconciliation passed. No artifact semantics changed.
- **Ledger validation correction:** The first update script used current_evidence/current_gap for the Stage D breadth table, whose actual columns are lab_evidence/missing_gate_evidence. It stopped after updating the R04 first-entry row. The broader table and prose were then updated using their actual schemas; no readiness status changed.
- **Limits:** Conditional evidence join only; no complete Genesis-to-first-TO transcript or canonical replay.

## A-097 — Add possible-mode IN review vectors

- **Question:** Does possible membership affect actual IN state or satisfy an actual membership guard?
- **Evidence:** Reconciled Plan 12 §4.1's actual/planning projection split, its candidate IN direction mapping, Note 19 §7's future-effective versus possible distinction, Note 16's named live-membership guard, and the possible-IN instant rows in operator_matrix.csv. Added five cases: possible admission, possible withdrawal of a named occurrence, missing withdrawal target, protected actual guard, and future-effective actual membership.
- **Considerations:** The source constrains actual-state isolation but leaves planned IN effects, target namespace, missing-target result, and realization open. Future effective time does not make a fact possible; its pre-effective projection remains unspecified.
- **Decision:** Keep modality separate from effective time and prevent possible-only membership from satisfying an actual guard absent a selected realization rule. Keep candidate semantics and unresolved cells labeled separately.
- **Artifacts:** experiments/context_probe/in_possible_mode_vectors.csv; notes/in_possible_mode_vectors.md.
- **Validation:** Parsed five unique vector rows and reconciled their source basis with the named plan/note passages and current matrix cells. No tests/readers run.
- **Limits:** Review vectors only; no IN implementation, normative projection fold, or Stage A completion.
- **Breadth-ledger update:** Added A-097 to the Stage A breadth row and R07 operator-outcome readiness row; Stage A remains partial and R07 remains open.

## A-098 — Execute a bounded BKL-04 membership candidate

- **Question:** Can the BKL-04 topology/interval distinction be exercised while retaining the unresolved policy forks?
- **Evidence:** Added a candidate model for persistent structural edge IDs plus append-only half-open interval open/close events, exact interval targets, time-indexed direct/parent/within queries, and explicit overlap/cycle policy inputs. Ran seven cases covering close, overlap, reopen, historical rollup, parent move, cycle after temporal close, and missing/repeated close.
- **Considerations:** A closed temporal interval retains its structural edge. The cycle case explicitly exercises a persistent-topology acyclicity profile; a time-active-only cycle rule remains open. Half-open intervals come from BKL-04, but identity mapping, policy values, source/recorder authority, canonical addresses and refusal journaling are absent.
- **Decision:** Keep topology identity and temporal occurrence identity separate in the candidate. Do not promote the profile or output to general IN semantics.
- **Artifacts:** experiments/context_probe/temporal_membership_model.py; experiments/context_probe/temporal_membership_candidate_probe.py; experiments/context_probe/temporal_membership_candidate_results.csv; notes/temporal_membership_candidate_model.md.
- **Validation:** Probe produced seven rows; expected statuses and temporal query values were inspected against the explicit profile assumptions. No test suite or reader run.
- **Validation correction:** The first TM-07 scenario draft labeled its first close as repeated. The model correctly accepted it; corrected the probe to close once and then retry. Reran with first-close accepted and repeated-close refused. No transition rule changed.
- **Limits:** Candidate BKL-04 slice only; no canonical IN parser, event identity, authority, refusal log, full projection fold or independent replay.
- **Breadth-ledger update:** Added A-098 to BKL-04, Stage A, and R07 evidence rows; statuses remain partial/open.

## A-099 — Audit readiness for an executable MAY transition model

- **Question:** Does the current source set support a stateful actual/instant
  MAY grant/revoke model with a deterministic authority oracle?
- **Evidence:** Re-read Plan 12 §4 and BKL-03, seed 15 §§8.7–8.8, Note 19 §4,
  the MAY effect and direction/phase/validity audits, operator matrix rows,
  and all eight MAY review vectors.
- **Considerations:** A descriptive ledger would duplicate existing vectors
  without exercising BKL-03. A direct-only/no-descendant profile could be
  modeled but is not selected. Issuer authority, canonical occurrence
  addressing, endpoint/time basis, delegation partial order, descendant
  revocation, retries/order, and refusal precedence each affect observable
  results and remain unresolved. Issue, action-internal consume, revoke,
  restrict, and expiry cannot be collapsed safely.
- **Decision:** Defer an executable stateful MAY model until a source-backed
  profile or owner decision closes the minimum rows. Record the decision
  matrix and next research sequence in
  `notes/may_transition_model_readiness_audit.md`; keep current candidate
  matrix entries and readiness statuses unchanged.
- **Alternatives rejected:** Implement an arbitrary-ID ledger as if it
  demonstrated authorization; assume direct-only revocation generalizes; use
  the protected action's one-use consume as MAY-out semantics.
- **Validation:** Cross-checked the audit's claims against the cited passages
  and existing CSV rows. No tests, readers, or runtime were run.
- **Limits:** Readiness finding for this inspected source set only; owner
  decisions may exist elsewhere. No canonical design or reader changed.

## A-100 — Correct MAY readiness against archived reader evidence

- **Question:** Did A-099 overlook existing executable candidate MAY
  behavior, and what remains for BKL-03?
- **Evidence:** Searched the broader repo archive and inspected the preserved
  Stage D Reader A/B code, run reports, logs, provenance note, and owner
  decision note in `labs/2026-11-29-unfolding-kernel-muse/evidence/stage-d/`
  and its adjacent notes. The reports describe tests run at the time; none
  were rerun in this turn. Owner record approves the Lab, not the prototype
  semantics; direction and other semantics remain open.
- **Considerations:** The historical profile already exercises exact direct
  revoke, one-use action consumption, grant issue, and bounded delegation.
  Reader A permits branching delegation while Reader B imposes a
  single-parent representation; both are candidate alternatives, not an
  owner selection. Identified evidence does not settle grant expiry,
  descendant revocation, attenuation, arrival/cache-order conformance, or
  possible/non-instant MAY cells.
- **Decision:** Correct A-099's broad absence implication. Reuse the
  archived candidate as evidence and make descendant-revocation policy
  alternatives explicit in nine review vectors. Do not add a third MAY
  model or promote the historical profile to normative status.
- **Artifacts:**
  `experiments/context_probe/may_historical_evidence_crosswalk.csv`,
  `experiments/context_probe/may_revocation_policy_vectors.csv`, and the
  corrected disposition in `notes/may_transition_model_readiness_audit.md`.
- **Validation:** Manually reconciled crosswalk claims to archived reports
  and code landmarks; checked CSV schema/uniqueness and policy distinctions.
  No tests, readers, or runtimes were run.
- **Validation correction:** The first CSV check found unquoted commas in
  prose cells of both new tables, yielding inconsistent column counts. Rewrote
  the tables with CSV quoting and rechecked 12×5 and 9×8 dimensions plus
  unique row IDs. No evidence meaning changed.
- **Limits:** Historical lab evidence and current review vectors only; no
  owner semantic choice, parent-revoke runtime execution, or BKL-03 pass.

## A-101 — Reconcile MAY evidence into readiness ledgers

- **Question:** Did the current R07 and Stage A ledgers reflect the
  historical MAY candidate evidence found by A-100?
- **Evidence:** Compared `first_entry_readiness.csv` R07 and
  `initialization_breadth_gates.csv` Stage A against the A-100 crosswalk and
  archived Reader A/B reports.
- **Considerations:** A-098 is a bounded current-lab IN profile; historical
  Reader A/B material exercises candidate MAY grant/revoke/consume/delegation
  behavior and reports tests, but is not a selected policy or full
  conformance. Neither finding changes gate completion.
- **Decision:** Update R07 and Stage A evidence/gap text to record the
  historical MAY profile and retain unresolved validity, descendant, phase,
  modality, policy, and canonical-reader requirements. Preserve `R07=open`
  and `Stage A=partial`.
- **Validation:** Parsed both ledgers and checked unique gate/stage IDs,
  unchanged statuses, and the presence of A-100 evidence text in both rows.
  No tests or readers were run.
- **Validation correction:** The first check script looked for a shared
  `status` field and raised `KeyError` because R07 names it `current_status`.
  The corrected check used each schema's actual field and passed: 11 unique
  readiness gates with R07 open; 8 unique breadth stages with Stage A
  partial; both record A-100. No ledger content was changed by the failed
  check.
- **Limits:** Evidence reconciliation only; no operator semantics or readiness
  gate is approved or closed.

## A-102 — Audit legacy evidence for all sample-phase cells

- **Question:** Does legacy sample-phase occupancy establish candidate
  semantics for any of the 16 relation/direction/modality cells?
- **Evidence:** Joined all `phase=sample` rows from
  `operator_matrix.csv` and `candidate_cell_coverage.csv`; checked Plan 12
  §4/§4.1, Note 19 §4, and the separate v1
  `design/stream/verbs-and-phases.md` usage.
- **Considerations:** Only `to.into.actual.sample` has legacy hits (10, all
  labelled MEASURE); all 10 have incomplete main signatures. The old model
  assigns phase/verb positions but does not supply a new-kernel AST or
  effect oracle. The other 15 cells have no hits in this corpus. Plan 12's
  global sample definition does not itself complete each cell's legality,
  roles, projection, evidence, or replay contract.
- **Decision:** Keep all sample cells unsupported/open. Preserve the
  TO/into/actual/sample occupancy as a focused evidence lead, not as a
  semantic mapping. Record the series/time/operand/effect/future-state and
  replay questions in `notes/sample_phase_cell_evidence_audit.md`.
- **Scope correction:** Rechecked A-093's 393 count: these are direct payload
  role origins across 401 fact rows, not eight missing fact lineages. A-093
  already reports this correctly; no correction to that artifact was needed.
- **Artifacts:** `experiments/context_probe/phase_sample_cell_crosswalk.csv`,
  `notes/sample_phase_cell_evidence_audit.md`, this entry.
- **Validation:** Crosswalk has 16 unique rows, exactly one legacy-hit cell,
  and the sole hit reconciles to 10 incomplete-signature MEASURE records.
  No tests or readers were run.
- **Limits:** Position occupancy and source coverage only; no semantic
  sample rule or Stage A cell is closed.

## A-103 — Reconcile occupancy across all non-instant cells

- **Question:** Which of the 48 non-instant operator cells have legacy source
  entries, and do complete role signatures supply candidate semantics?
- **Evidence:** Joined all non-instant rows of `operator_matrix.csv` with
  `candidate_cell_coverage.csv` and reconciled the Plan 12 §4.1 phase rule.
- **Considerations:** Only five cells have legacy occupancy: IN/into/actual
  begin (4 ACT; 4 complete signatures), IN/into/actual end (2 ACT; 2
  complete), TO/into/possible begin/end (2 QUERY each; all incomplete), and
  TO/into/actual sample (10 MEASURE; all incomplete). The other 43 cells have
  no legacy hit in the audited corpus. Even complete signatures inherit
  legacy position semantics and lack candidate phase/interval or effect
  oracles.
- **Decision:** Preserve all 48 as unsupported/open. Add the complete
  row-level crosswalk and prioritize the four fully signed IN/actual/into
  begin/end examples for a later competing-profile analysis. Do not equate
  legacy ACT or complete operands with the candidate IN lifecycle.
- **Artifacts:** `experiments/context_probe/noninstant_phase_cell_crosswalk.csv`,
  `notes/noninstant_phase_occupancy_audit.md`, and this entry.
- **Validation:** Confirmed 48 unique rows, all unsupported-open; phase counts
  and signatures reconcile to 2/16 occupied in begin, 2/16 in end, and 1/16
  in sample. No tests or readers were run.
- **Limits:** Legacy occupancy prioritization only; no phase rule or operator
  cell is closed.

## A-104 — Reconstruct paired ACT spans and attached TO effects

- **Question:** Do the four complete-signature legacy IN/ACT begin/end rows
  establish candidate membership phase semantics or direction?
- **Evidence:** Reconciled corpus rows 13, 17, 18, and 20 across the raw JSON
  lines, `corpus_audit.csv`, `source_fact_lineage.csv`, Plan 12 §4/§4.1, Note
  19 §8, v1 `verbs-and-phases.md`, the Stage D direction report, and the
  owner-recorded 29 November decision.
- **Considerations:** `run` strings pair task and tool-call begins/ends in
  this snapshot (`k83`, `k83.t1`) but are not canonical span identities. End
  `use` maps separately to 2 and 4 attached TO facts. The main ACT rows all
  retain D=0 and legacy-map to IN/into, while Plan 12 says IN/out closes a
  named membership. A phase-driven close would need to refine/override that
  mapping. The owner's prior record explicitly leaves ACT end D unresolved
  because corpus D=0 conflicts with a v0.1 header preset D=1.
- **Decision:** Preserve the pairing key as a candidate correlation only;
  treat ACT activity and attached resource flows as potentially distinct
  facts; keep all competing direction/phase readings and the owner decision
  open. Record a minimal profile comparison without deciding intent.
- **Artifacts:** `experiments/context_probe/act_span_membership_trace.csv`,
  `notes/act_span_and_attached_flow_reconciliation.md`, and this entry.
- **Validation:** Four rows reconcile to the corpus; begin/end run keys pair
  as expected; attached TO counts are 0, 0, 2, 4; stored direction is 0 on
  each main row. No tests or readers were run.
- **Limits:** Snapshot-specific source reconstruction; no canonical span
  identity, membership lifecycle, settlement rule, or direction decision.

## A-105 — Compare a conditional nested ACT interval profile

- **Question:** What would the paired ACT records do under an explicit
  phase-led interval reading, and what capability would it require?
- **Evidence:** A-104's four corpus rows and `run` values; BKL-04's separation
  of topology identity and temporal interval occurrences; A-098's conditional
  half-open and overlap model; Plan 12 §4's IN direction rule.
- **Considerations:** Under a conditional phase-led profile, task `k83` and
  child tool span `k83.t1` create overlapping intervals on one persistent
  agent/task edge. Closing the inner interval must leave the outer interval
  active. Separate run/span IDs make this possible, but source uniqueness,
  canonical identity, endpoint basis, and atomic attached-TO effects remain
  open. The profile conflicts with Plan 12's literal IN/into=open rule because
  the corpus stores D=0 at both begin and end.
- **Decision:** Record the four-step projection as a hand-calculated
  counterfactual only. Use it to identify span identity, phase/direction,
  overlap, time basis, and end-plus-TO atomicity decisions before executable
  conformance work. Keep matrix cells open and do not claim ACT maps to IN.
- **Artifacts:** `experiments/context_probe/act_nested_interval_scenarios.csv`,
  `notes/act_nested_interval_profile_analysis.md`, and this entry.
- **Validation:** Confirmed four scenario rows and uniform 11-column schema;
  reconciled timestamps, run IDs, and 0/0/2/4 attached-TO counts to A-104.
  No tests, readers, or BKL-04 runtime were run.
- **Limits:** Conditional reasoning over one legacy snapshot only; no
  selected semantics, canonical identity, or reader conformance.

## A-106 — Correct ACT-end decision status and scope

- **Question:** Was ACT-end direction still undecided, as stated in A-104 and
  A-105, or had the owner later resolved it?
- **Evidence:** Read the current `spec/decisions/decisions.csv` D-023 row and
  corresponding `options.csv` options; checked
  `spec/versions/v0.1b.md` §§3.1, 5.5, 5.7 and its draft status; checked the
  direction lab's §14 D-02 rationale. D-023 is `decided`, owner `peers8862`,
  dated 2026-12-01; option `a` is selected/established (ACT end D=0, phase
  end), option `b` (QToB4 D=1) is set aside. The v0.1b rationale states
  closing is phase's job. The version remains draft/not frozen.
- **Considerations:** The 29 November decision note was accurate at the time
  but was superseded by the later decision register. D-023 resolves the raw
  ACT-end header choice for v0.1b. It does not explicitly adopt v0.1b's
  phase/direction semantics into Plan 12's candidate IN operator, which
  separately maps IN/into to opening and IN/out to closing. D-023 also does
  not establish `run` as canonical span identity or prove ACT is candidate
  IN membership.
- **Decision:** Correct current A-104/A-105 prose and summaries. Preserve
  their original audit entries as chronology and append this correction.
  Credit D-023 as owner-selected in v0.1b; leave the cross-version mapping
  and R07/Stage A gate open. Do not edit `spec/` or change the decision log.
- **Artifacts:** Updated
  `notes/act_span_and_attached_flow_reconciliation.md`,
  `notes/act_nested_interval_profile_analysis.md`, README and Stage A/R07
  readiness evidence; this audit entry.
- **Validation:** Reconciled decision ID/status/selected option against both
  CSVs; confirmed v0.1b status is draft; checked updated notes distinguish
  that scope from Plan 12. No tests or readers were run.
- **Limits:** Decision reconciliation only; D-023 is not a frozen version
  and does not close candidate operator semantics.

## A-107 — Correct the nested ACT projection against the reference reader

- **Question:** Does the archived v0.1b reader interpret ACT begin/end as
  opening and closing an IN membership interval, as the A-105 profile
  assumed?
- **Evidence:** Static inspection of the preserved archived reader at
  `labs/2026-12-01-v0-1b-reference-reader-claude/files/experiments/v01b-reader/stream01b/kernel.py`:
  end validation requires `cites` to identify a live `inprogress` item with
  the same `c`; begin creates that item and defers its effect; end marks its
  target done and calls the ordinary relation effect. `_apply` for IN/D=0
  adds membership. The preserved full test file was searched for phase cases;
  no test suite or reader was run. v0.1b §§5.5 and 5.7 and D-023 remain
  relevant design context.
- **Considerations:** The A-105 timeline closes nested membership intervals
  on ACT end. That is not what this reader does: end completes an activity
  item, then applies its relation effect; an IN/D=0 effect persists. The
  legacy `run` strings are not shown to be the canonical position named by
  v0.1b `cites`. The hypothetical interval table is still useful as a
  separate candidate model, not as a historical reader result.
- **Decision:** Preserve the A-105 counterfactual and its original audit
  entry, but explicitly mark the distinction in the note and README. Add
  this correction rather than rewriting audit history. Keep v0.1b-to-Plan-12
  semantics, mapping legacy `run` to canonical `cites`, and whether ACT
  should encode temporal membership unresolved. Do not change canonical
  specs or decision records.
- **Artifacts:** Updated
  `notes/act_nested_interval_profile_analysis.md`, README and Stage A/R07
  readiness summaries; this entry.
- **Validation:** Cross-checked the exact begin/end validation, item-state
  transition, deferred effect, and IN effect in source. Confirmed the reader
  is archived and v0.1b remains draft. No tests or readers were executed.
- **Limits:** Static source interpretation of one archived draft reader;
  not proof of frozen or intended semantics, and not a resolution of
  cross-version operator mapping.

## A-108 — Synthesize resolution paths for a strong spec

- **Question:** What defensible design paths can advance the intended
  capability breadth without mistaking provisional research for selected
  semantics?
- **Evidence:** The 64-cell operator matrix and A-102/A-103 occupancy
  crosswalks; A-073–A-096 Genesis/authority/identity/initial-quantity
  dependencies; A-104–A-107 ACT pairing, D-023 scope, and archived reader
  lifecycle; the Stage A–H/BKL-01–06 readiness crosswalk.
- **Considerations:** Cell-by-cell rules make support boundaries explicit;
  topology and occurrence separation avoids collapsing activity completion
  into membership closure; a version bridge prevents draft v0.1b semantics
  from being silently imported into Plan 12; a minimal typed bootstrap trace
  forces identity, authority and quantity dependencies into view; independent
  readers are needed for conformance claims. These are paths toward decision,
  not decisions themselves.
- **Decision:** Document the choices and a dependency-aware order as a
  research synthesis. Recommend owner selection of the ACT/IN representation
  and version bridge first, while preserving unsupported cells and open gate
  status. Do not edit canonical specs or owner decision records.
- **Artifacts:** `notes/strong_spec_resolution_paths.md`, README and this
  entry.
- **Validation:** Each recommendation is tied to named lab audits and
  existing gate crosswalk evidence; the synthesis explicitly labels itself
  non-normative. No tests or readers were run.
- **Limits:** Prioritization synthesis only; it cannot select owner policy,
  freeze semantics, or close Stage A–H/BKL acceptance conditions.

## A-109 — Make ACT phase alternatives reviewable as vectors

- **Question:** What small set of examples would distinguish the archived
  v0.1b ACT lifecycle from a temporal-membership model and Plan 12's literal
  IN direction mapping?
- **Evidence:** A-107 static source inspection of begin, end, retire and
  relation-effect behavior; D-023 scope; Plan 12's candidate IN/into=open and
  IN/out=close mapping; A-104 legacy ACT pairs and run-key limitations.
- **Considerations:** A matching v0.1b end completes the exact cited begin
  and applies the effect; a wrong or absent target refuses. A temporal
  occurrence profile closes a span identity. The literal direction profile
  closes a named membership using IN/out, while legacy ACT end carries D=0.
  These require distinct expected results and an explicit bridge; combining
  them into a single ungraded vector would assume the answer.
- **Decision:** Add a review-only vector set with source-backed and
  hypothetical cases labeled separately. Do not call it a test suite, infer
  canonical identity from `run`, or select cross-version behavior.
- **Artifacts:** `experiments/context_probe/act_phase_resolution_vectors.csv`,
  `notes/act_phase_resolution_vectors.md`, README and this entry.
- **Validation:** Each v0.1b expectation is tied to inspected reader logic;
  candidate expectations are labeled hypothetical or decision-required. No
  tests or readers were run.
- **Limits:** Static source evidence plus candidate discriminators only;
  does not freeze semantics, provide a legacy-to-canonical address mapping,
  or close Stage A/R07.

## A-110 — Reconcile readiness-ledger O and ACT evidence

- **Question:** Do the current machine-readable readiness ledgers accurately
  reflect the archived working O decision and A-107/A-109 ACT evidence?
- **Evidence:** Archived owner decision `o-rule-accepted-001.md` accepts the
  per-act O-relevant-principal rule against the Genesis owner boundary as a
  working function, while explicitly withholding correctness and spec
  adoption. A-067 records 16/64 coordinate-pair coverage, root-actor fixture
  limits, and independent-oracle gaps. R06 still called the O anchor
  unresolved. R07 and the Stage A crosswalk stop at A-106 and characterize
  the older A-105 scenario without A-107's reader correction.
- **Considerations:** The O function is selected at working-decision scope,
  but the Genesis boundary identity/effective-prefix contract, remaining
  coordinate witnesses, correctness, and spec adoption remain open. ACT has
  a selected v0.1b header and statically inspected reader lifecycle, while
  cross-version semantics remain open. Keeping the old wording would
  overstate both “unresolved” and “settled” in different directions.
- **Decision:** Update R06/R07 and Stage A evidence/gap descriptions to
  credit the working O rule and A-107/A-109 while preserving partial/open
  statuses. No coordinate or operator policy is selected by this correction.
- **Artifacts:** `experiments/context_probe/first_entry_readiness.csv`,
  `experiments/context_probe/initialization_breadth_gates.csv`, README and
  this entry.
- **Validation:** Compared the readiness row text with the archived owner
  decision, A-067 limitations, and current A-107/A-109 audit records. No
  tests or readers were run.
- **Limits:** Ledger reconciliation only; does not complete R06/R07 or
  establish O correctness, conformance, or semantic adoption.

## A-111 — Separate first-input outcome readiness from acceptance readiness

- **Question:** What can a first-entry readiness predicate require without
  conflating a deterministic refusal with a successful domain operation or
  presuming a specific implementation layout?
- **Evidence:** Initialization white paper §8 requirements for profile,
  representable/delimited input, references/state, result/refusal, durable
  retention, construction, replay and first arbitrary input; R01–R11;
  `first_post_genesis_readiness_contract.md` and
  `first-claim-and-protected-action-trace.md` milestone distinctions.
- **Considerations:** Parsing, evaluation, deterministic outcome, and
  operation-specific acceptability have different prerequisites. A malformed
  raw submission may fail before canonical addressing; a well-delimited
  unknown reference may be a deterministic semantic refusal. Refusal may
  preserve domain state while an explicitly specified audit/attempt record
  advances. First claim and protected-action readiness require different
  profiles and cannot be inferred from Genesis.
- **Decision:** Specify layered candidate predicates and a positive/refusal
  discriminator as a review contract. Keep the contract non-normative and
  mark sufficiency, exact refusal persistence, address coverage, and retry
  behavior unresolved. Do not add implementation-specific requirements.
- **Artifacts:** `notes/first_input_readiness_predicate.md`, README and this
  entry.
- **Validation:** Crosswalked layers to R01–R11 and existing source-derived
  milestones. No tests, readers, or implementation were run.
- **Limits:** Necessary-contract synthesis only; it does not prove a complete
  readiness predicate or close Stage D/R11.

## A-112 — Separate O-test and base-coordinate coverage denominators

- **Question:** Does the archived 64-pair O test exercise all 64 base
  `(F,S,M,R,D)` pairs, and what follows for a full 128-position capability
  claim?
- **Evidence:** The archived O test design/results define its construction
  grid as `(R,D,M,phase)` and separately report only 16/64 distinct base
  coordinate pairs; `o_step9_coordinate_coverage.csv` enumerates the
  phase-expanded base grid. Generative matrix review 19 §§5–7 and 11 separates
  unique addresses, candidate interpretation, admissibility, and useful
  inhabitation; it permits restricted cells but requires inhabitants for a
  claim that all 128 are usable. A-068 records the unresolved F/S source fork
  and relation-specific role limits.
- **Considerations:** Equal cardinalities of the two grids can conceal
  different axes. O's 64/64 construction result is not a 64/64 base-coordinate
  result. The 48 absent pairs have no witnesses in this archive, but absence
  does not prove invalidity or impossibility. Full capability and a restricted
  admitted profile have different proof obligations.
- **Decision:** Generate a grouped 64-pair crosswalk, state the denominator
  distinction, and require the intended breadth claim to be explicit. Keep
  16 as candidate-profile coverage and 48 as unconstructed. Do not change the
  working O decision, call the full O doubling proved, or relabel missing
  pairs invalid. Defer further O-vector construction until F/S witness rules
  and an independent consequence oracle exist.
- **Artifacts:** `experiments/context_probe/o_coordinate_denominator_audit.py`,
  `experiments/context_probe/o_coordinate_pair_denominators.csv`,
  `notes/o_coordinate_denominator_audit.md`, updated
  `notes/self-other-alternatives.md`, README and this entry.
- **Validation:** The grouping maps 256 phase-expanded rows to 64 coordinate
  pairs; 16 have candidate-profile witnesses in four phases and 48 do not.
  No O probe, test suite, or reader was rerun.
- **Limits:** Coverage accounting and spec-requirement reconciliation only;
  no new semantic witness, owner breadth decision, or conformance result.

## A-113 — Reconcile live remote refs with the initialization source map

- **Question:** Does the fetched remote contain current main or newer relevant
  design/research that should change the initialization investigation?
- **Evidence:** A fresh `git fetch origin`; local `main` and `origin/main` both
  at `b9dce8da7625809a7daff2e1b6f496133f125ae6` (0 ahead/behind); fetched
  `origin/HEAD` at `f1c829b`; both Claude design heads are ancestors of main.
  Inspected the latest Bundy README/owner worksheet/continuation checkpoint
  and the evidence-contracts branch README and hardening record. Bundy leaves
  method choices open and reports a Reader occurrence-time gap. The evidence
  lab leaves F3/F4 owner decisions open and labels itself a lab overlay. The
  compact-header branch has no commits ahead of main.
- **Considerations:** The remote default symbolic ref points to a Claude
  handover branch, but its contents are already included in main. Two
  separate research branches remain ahead; their status and scope do not
  supersede the current initialization design. Using a research snapshot as
  adopted policy would overstate its status.
- **Decision:** Continue from current `main` for canonical context and cite
  unmerged branch findings only at their stated evidence grade. Do not merge
  or copy remote branch work into this lab absent a specific dependency or
  owner decision. Main is confirmed synchronized with its remote tracking ref.
- **Artifacts:** `notes/remote_branch_evidence_review.md`, README and this
  entry.
- **Validation:** Verified ancestry and ahead/behind counts after fetch;
  read relevant branch status documents. No source branch was modified, no
  PR/issue state was changed, and no tests were run.
- **Limits:** Selected ref and document review only; not an exhaustive remote
  issue, pull-request, or all-branch review.

## A-114 — Join named generative cells to O coverage and relation signatures

- **Question:** Do review 19 §8's named coordinates add F/S witnesses in the
  missing base pairs, and can those examples inhabit current candidate
  operator signatures?
- **Evidence:** Decoded all nine named coordinates in review 19 §8 under its
  published seven-bit formula and relation order; joined them to the
  A-112 64-pair table. Compared broad transition TO language in review 19
  §§3–4 with Plan 12 §4's account/counterpart/unit/quantity paired-posting
  signature and the relation-specific F/S fork in A-068.
- **Considerations:** `2E` DRAW, `4F` SEND, and `5E` QUERY map to pairs absent
  from the archived O profile. They provide concrete textual candidate
  interpretations but no typed AST examples, generated O-side pairs,
  independent consequence oracle, or proof of admissibility. SEND/QUERY
  especially expose a scope mismatch between broad transition evaluation
  and conserved-quantity TO. Six other named examples map to already covered
  coordinate tuples, but archived template coverage does not validate the
  new meanings.
- **Decision:** Add a decoded crosswalk and classify all nine examples at
  textual-candidate evidence grade. Do not count any as an O-test pass or
  declare the 48 missing cells invalid. Preserve the full 128-position aim
  while identifying operator-family scope and role-derived F/S as decisions
  needed before a typed witness grid.
- **Artifacts:** `experiments/context_probe/generative_matrix_named_cell_audit.py`,
  `experiments/context_probe/generative_matrix_named_cells.csv`,
  `notes/generative_matrix_named_cell_analysis.md`, README and this entry.
- **Validation:** Generator decoded nine listed hex cells and joined each to
  the 64-pair coverage table; three map to `no_archived_candidate_witness`.
  No tests, readers, or O probe were run.
- **Limits:** Static source mapping only; no semantics, conformance, or owner
  decision is established.

## A-115 — Reconcile broad transition TO with strict resource TO

- **Question:** How can the spec preserve the documented breadth of
  generative transitions and named SEND/QUERY/DRAW cases while keeping the
  codeable TO resource invariant precise?
- **Evidence:** Review 19 §3 defines a candidate guarded `TO_tau(S,S')` and
  calls conserved-resource transfer a STREAM specialization; review 19
  §§4/8 describe resource and communication/document examples and their
  decomposition needs. Plan 12 §4 defines TO as account/counterpart/unit/
  quantity paired postings. Plan 12's `step` shell and the typed-transition
  cross-family audit separate common transition mechanics from each family's
  meaning.
- **Considerations:** A strict TO preserves conservation but needs a mapping
  for SEND/QUERY; a generic TO can express them but risks becoming an
  unconstrained state-update escape hatch and collapsing IN/IS/MAY. A
  transition meta-layer with family-specific effects is compatible with the
  current architectural separation, but it does not automatically retain
  review 19's named coordinate assignments. Actual dispatch/issuance and
  possible response/payment/fulfillment are separate facts unless explicitly
  bundled and linked.
- **Decision:** Record the three paths and use the meta-level transition
  shell plus strict family-specific TO as the current research
  interpretation, clearly marked recommendation only. Keep all named-cell
  semantics and coordinate mappings provisional pending owner/source choice.
  Do not broaden TO in code or mark candidate cells supported.
- **Artifacts:** `experiments/context_probe/to_scope_alternatives.csv`,
  `notes/to_scope_reconciliation.md`, README and this entry.
- **Validation:** Cross-checked exact signatures, conservation wording,
  broad-transition qualification and cross-family shell in the cited source
  documents. No tests, readers, or implementations were run.
- **Limits:** Architecture-level comparison and recommendation only; does
  not resolve the TO scope fork, operation mapping, or full capability gate.

## A-116 — Decompose communication and document activities into facts

- **Question:** Can SEND, QUERY, INVOICE, QUOTE, PAY and DRAW be represented
  as single candidate facts, or must actual actions, possible outcomes and
  evidence be modeled as distinct occurrences?
- **Evidence:** Review 19 §§8–10 explicitly distinguishes sent query from
  possible information, actual invoice/quote documents from possible effects,
  and anticipation/realization/recording from causal proof. Plan 12 §2.2
  assigns context to each Fact but currently shows evidence references at
  Entry level; §6.2 provides entry/fact addresses. Plan 12 §§4–5 require
  fact-level cell/evidence behavior and separate actual/possible projections.
  v0.1b §5.5 and reader guards contain narrower version-specific evidence
  links (`anticipates`, `actuates`, `realises`, `acknowledges`).
- **Considerations:** Dispatch does not prove delivery; a query can be sent
  while its response remains possible; invoice issuance does not prove an
  obligation or payment; a quote is actual while acceptance/fulfillment may
  be future; payment initiation is not settlement; consumption requires a
  stated source/sink boundary. Different fact roles may require distinct F/S,
  O and modality, and an entry-level evidence list does not yet identify
  which fact it supports. Historical v0.1b link names cannot be imported as
  generic Plan 12 semantics.
- **Decision:** Add a review-only 14-row decomposition crosswalk and state the
  per-fact identity/evidence obligations. Keep relation assignment and
  coordinates unresolved. Require a multi-fact profile to bind evidence to
  exact fact addresses before its examples count as witnesses. Do not modify
  Plan 12 or v0.1b.
- **Artifacts:** `experiments/context_probe/narrative_fact_decomposition.csv`,
  `experiments/context_probe/first_entry_readiness.csv` (R05–R07),
  `experiments/context_probe/initialization_breadth_gates.csv` (Stage A),
  `notes/narrative_fact_decomposition.md`, README and this entry.
- **Validation:** Reconciled event/outcome distinctions to review 19, AST and
  address granularity to Plan 12, and the limited link contracts to v0.1b
  source/code. The first CSV check expected 10 rather than 9 fields.
  Successive parsing then exposed unquoted comma-containing cells; these were
  quoted. A first ledger update script then failed before writing the breadth
  crosswalk because it added a non-header field; the corrected update deduplicated
  prior appended evidence and updated Stage A. Structural validation confirms
  14 rows × 9 fields across six activities, 11 readiness rows and two breadth
  rows; the lab check passed. No tests or readers were run.
- **Limits:** Decomposition requirements only; does not define a fact-link
  schema, satisfy the 128-position witness requirement, or close Stage A/C/D.

## A-117 — Compare evidence association contracts

- **Question:** What representation can associate evidence with a specific
  Fact in a multi-fact Entry without silently broadening its support?
- **Evidence:** Plan 12 outline (reviewed in A-116) gives per-Fact context,
  Entry-level `evidence_refs[]`, and stable `(log, segment, sequence,
  fact_index)` addresses, without a scope rule. A-116's six narratives show
  heterogeneous event, forecast, claim, response and settlement atoms.
- **Considerations:** Entry-scope evidence is compact but sound only if each
  reference supports every Fact; per-Fact refs align with identity granularity
  but may repeat common evidence; typed evidence occurrences offer lifecycle
  and provenance but require more ontology; combining scopes risks ambiguity.
  Mere reference cannot imply causation, truth, delivery or settlement.
  Canonical fact ordering and stable address assignment are coupled.
- **Decision:** Record four options and their minimum invariants. Research-favor
  per-Fact refs with an optional deterministic bundle shorthand, while keeping
  typed evidence occurrences as a potential extension. This is a research
  recommendation only; do not alter the source plan or imply owner adoption.
- **Artifacts:** `experiments/context_probe/evidence_association_alternatives.csv`,
  `notes/evidence_association_contract_options.md`, README, the Stage A
  breadth row and this entry.
- **Validation:** Check source granularity against A-116; inspect canonical
  ordering evidence in A-088's archived source-entry fact-order audit and the fact-key stability
  artifacts. That audit found order changes under object-key reversal in 73/75
  entries while sorted structural keys match in 75/75, but explicitly did not
  establish semantic order irrelevance or canonical addresses. Structural CSV
  validation passed; lab check pending.
- **Limits:** Does not settle canonical order/address semantics, evidence
  sufficiency, typed links, or any initialization gate. Exact source documents
  were not present in this snapshot's canonical design tree.

## A-118 — Separate Fact order, address and occurrence identity

- **Question:** Which identity contract supports Plan 12's `fact_index` addresses
  and A-117's fact-level evidence/cross-fact references?
- **Evidence:** Plan 12 §§2.2, 3.1 and 6.2 specify `facts[]`, sequence order
  and `(log, segment, sequence, fact_index)` addresses without stating whether
  fact-array order affects evaluation. Review 19 §10 separately names stable
  occurrence identity and coordinate/address uniqueness. A-088's corpus probe
  shows legacy emission order changes under JSON object-key reversal in 73/75
  entries; the sorter preserves duplicates but equal facts share one structural
  key.
- **Considerations:** Position is a deterministic location within an immutable
  record, not automatically a durable logical ID across rewrite/reordering.
  Sorting is safe only for a declared unordered representation and cannot
  identify equal duplicate occurrences. Explicit child IDs add lifecycle rules.
  Legacy emission ordinal locks unstable object iteration into identity.
- **Decision:** Record explicit ordered canonical `facts[]` as the research-
  favored core, with deterministic versioned expansion for legacy maps. Keep
  position as location identity. Add child IDs only if links must survive
  reordering/rewriting, after uniqueness/copy/amendment semantics are defined.
  This is provisional, not an adopted Plan 12 decision.
- **Artifacts:** `experiments/context_probe/fact_identity_contract_options.csv`,
  `notes/fact_identity_and_address_contract.md`, README, strong-spec paths,
  `experiments/context_probe/initialization_breadth_gates.csv` and this entry.
- **Validation:** Cross-checked all three source sections and A-088's measured
  corpus limits. Structural CSV validation passed; lab check pending.
- **Limits:** Does not settle order's semantic effect, revision identity,
  reference scope or canonical bytes; no source spec was modified.

## A-119 — Separate cross-fact link meanings

- **Question:** Can one generic reference relation support evidence, authority,
  derivation, observation, fulfillment and operational continuation without
  conflating their effects?
- **Evidence:** Review 19 §§9–10 distinguishes sensing, actuation,
  anticipation, realization, recording, enactment and the proposed links
  `depends_on`, `authorized_by`, `observes`, `fulfills`, `asserted_cause_of`;
  it says sequence/reference alone is not causation. The v0.1b §5.5 draft and
  `reader/python/stream01b/kernel.py` implement a distinct `records`,
  `actuates`, `anticipates`, `realises`, `under`, `acknowledges` set with
  different target guards; `actuates`/`records`/`acknowledges` have use limits,
  and `acknowledges` posts no Books effect.
- **Considerations:** Evidence association does not prove truth or cause;
  authority basis does not prove fulfillment; observation differs from
  fulfillment; actual-to-possible realization needs a declared target and
  condition. Each link needs typed domains, cardinality, address scope,
  lifecycle and stale/missing-target outcomes. Older reader contracts cannot
  be transferred into Plan 12 by reusing names.
- **Decision:** Add a source-scoped taxonomy for 12 link families and minimum
  contract obligations, plus six discriminating examples. Research-favor an
  explicitly typed link label for each semantic use, keeping evidence
  attachment orthogonal. Do not select link names, schemas or normative
  behavior and do not modify source specs.
- **Artifacts:** `experiments/context_probe/cross_fact_link_taxonomy.csv`,
  `notes/cross_fact_link_contracts.md`, README, strong-spec paths, Stage A gate
  row and this entry.
- **Validation:** Inspected the Plan 12 shape, review 19 §§9–10, v0.1b §5.5
  and reader guards/effects. CSV structural validation passed; lab check
  pending. No tests/readers were run.
- **Limits:** Requirements/options only. Does not establish the final initial
  link vocabulary, evidence sufficiency, causal truth, or operator-cell
  semantics; Stage A remains partial.

## A-120 — Reconcile the conditional first-claim trace with identity and link contracts

- **Question:** Does the G4/K-PROP1 Genesis-to-first-claim trace satisfy the
  fact identity, evidence scope and typed-link prerequisites identified in
  A-116–A-119?
- **Evidence:** Inspected `conditional_genesis_first_claim_trace.md` and its
  12-row symbolic positive/refusal/retry trace. It distinguishes envelope
  authentication from claim truth and says the attributed `says` occurrence
  does not assert the claim's truth. It also says profile authorization permits
  a no-MAY claim. A-118 requires identity beyond the trace's undefined “stable
  fresh IDs”; A-119 requires explicit or rule-defined authority/dependency
  links; A-117 requires evidence scope. No canonical addresses or durable
  refusal/retry bytes are supplied.
- **Considerations:** Claim-support evidence is not inherently required merely
  to record an attributed claim explicitly marked unproven. Caller proof,
  acceptance authority and evidence for claim truth have different roles.
  Retry key/digest is operational identity, not fact identity or causal proof.
- **Decision:** Add an eight-row step audit covering Genesis, proposal,
  activation, subject creation, first claim, invalid authentication, retry and
  equal-content distinct-key submission. Retain the source trace as conditional
  semantic composition; do not call its IDs canonical or its steps executable.
  Reconcile R05–R08/R11 and Stage A without changing gate status or choosing
  the root adapter, claim policy or link schema.
- **Artifacts:** `experiments/context_probe/first_claim_link_identity_audit.csv`,
  `notes/first_claim_link_identity_audit.md`, `first_entry_readiness.csv`,
  `initialization_breadth_gates.csv`, README, strong-spec paths and this entry.
- **Validation:** Source-text review completed and CSV shape reconciled: eight audit rows across
  eight columns. The first structural pass caught an unquoted comma in the L5
  narrative field; that row was rebuilt with the CSV writer and the corrected
  8×8 table passed. R05–R08/R11 ledger updates were inspected; final lab save
  and check passed with zero failures and 156 historical warnings. No test or
  reader run is part of this audit.
- **Limits:** This does not invalidate or implement the conditional trace,
  authenticate a real root, prove claim readiness, or close R04/R05/R06/R08/R11.

## A-121 — Separate term algebra from typed state operators

- **Question:** Do the source equations establish a single common algebra for
  STREAM's four relation operators, or must the spec define typed state
  components and their composition separately?
- **Evidence:** Review 08 §§Base and IN begins with Boolean forms over an
  explicit carrier, then adds valuation history for IS, capability state for
  MAY and per-unit quantity vectors for TO. It says these extensions require
  additional structures beyond the primary distinction calculus. Plan 12
  §§3.1 and 4.2 separately require carrier/equality, a candidate legality
  matrix, typed relation signatures and each family's law/policy boundary.
  A-077 enumerates a conditional finite model class; A-079–A-081 add separate
  type/lift and direction-discrimination obligations.
- **Considerations:** Term derivations, state transitions and encoded
  coordinates are three separate levels. Boolean laws do not entail authority,
  truth, quantity conservation or cell admissibility. Operators may interact
  through shared identities/projections and can be order-sensitive; a product
  state is not yet a proof of compositionality. Conversely, “one common
  algebra” should not force unrelated domain components into one untyped sort.
- **Decision:** Add a nine-row obligation matrix across carrier/equality,
  Boolean terms, each relation family, state composition, coordinate dispatch,
  and epistemic/external-world boundary. Record typed product state as a
  working research architecture because it matches the cited structures, but
  leave it as a hypothesis; select no carrier, law, relation mapping or
  product-state semantics.
- **Artifacts:** `experiments/context_probe/operator_algebra_obligations.csv`,
  `notes/operator_algebra_contract_audit.md`, README, Stage B gate audit and
  this entry.
- **Validation:** Reviewed Review 08 and Plan 12 source clauses; the nine-row
  CSV was rebuilt after an initial unquoted-comma parse failure and validated
  as rectangular. No tests, proofs or readers were run.
- **Limits:** Does not prove a common algebra, close the distinction tree,
  choose relation semantics or satisfy Stage B. All operator behavior remains
  candidate pending owner/spec decisions and conformance evidence.

## A-122 — Restore the derivation-step ledger and regenerate Stage B graph

- **Question:** Does the current 13-step source ledger still parse as the
  nine-column input consumed by the Stage B graph generator?
- **Evidence:** The prior A-067 validation correction says step 9's unquoted
  commas were fixed. In the current worktree, `derivation_step_ledger.csv`
  nevertheless parsed as 12 nine-field rows plus one 17-field row: the `(F,S,M,R,D)`
  tuples in step 9's recovered claim and discriminator were unquoted. This
  would shift `DictReader` fields and its `build_derivation_graph.py` consumer.
- **Considerations:** This appears to be a regression relative to the recorded
  A-067 correction; the current repository evidence does not establish how it
  returned. The ledger is source evidence, and graph nodes/edges/forks/metrics
  are generated derivatives, so both input shape and regenerated correspondence
  matter. A successful generator run alone does not prove semantic derivation.
- **Decision:** Rebuild step 9 through `csv.writer`, preserving all nine intended
  fields and the `(F,S,M,R,D)` text inside cells. Regenerate the graph from the
  corrected source. Do not change any step grade, fork, semantic interpretation
  or proof status.
- **Artifacts:** `experiments/context_probe/derivation_step_ledger.csv`,
  `build_derivation_graph.py` outputs `derivation_graph_{nodes,edges,forks,metrics}.csv`,
  `experiments/context_probe/initialization_breadth_gates.csv`, README and this
  entry.
- **Validation:** The ledger parses to 13 ordered steps × 9 fields; the generator
  reports 20 nodes, 20 attributed edges, 13 fork options and 2 structural routes.
  All four derived CSVs are rectangular; S09 carries the expected step label and
  grade. Semantic duplicate/inaccessible leaves remain `unassessed`. This was
  regeneration/structural validation, not a test or proof run.
- **Limits:** Repairs a data-shape regression only. The “regression” cause is
  unknown; the graph remains source-attributed structure, not semantic closure
  or a completed Stage B gate.

## A-123 — Make the product-state and refusal-journal boundary explicit

- **Question:** How should one deterministic fold combine specialized domain
  projections with Plan 12's requirement to persist refused submissions?
- **Evidence:** Plan 12 §5 says projections are derived views of one accepted
  history; a refused semantic fact does not change that semantic state, but the
  journal records the submission outcome. Review 08 §Unified state update
  identifies structure/forms, Register, authority and Books as distinct state
  components. Plan 12 §4.1 keeps possible TO effects out of actual Books.
- **Considerations:** “Refusal leaves the whole state unchanged” conflicts with
  durable refusal recording. Separate semantic history/projections from the
  outcome journal. Authorization and typed operand dependencies are prefix-
  effective, so operator composition need not commute. Any order example must
  disclose its assumed guard and cannot be passed off as selected policy.
- **Decision:** Add a typed product-state scaffold and component ledger; derive
  a conditional grant-before-transfer versus transfer-before-grant pair under
  an explicitly assumed grant guard. Use it to expose journal, replay, delta
  and cross-projection obligations, not to choose the guard or semantics.
  Update Stage B/D, R09/R10/R11 and BKL-01/06 as evidence only; statuses remain.
- **Artifacts:** `notes/operator_product_state_candidate.md`,
  `experiments/context_probe/operator_product_state_components.csv`,
  `initialization_breadth_gates.csv`, `first_entry_readiness.csv`,
  `bkl_acceptance_crosswalk.csv`, README and this entry.
- **Validation:** Reconciled against Plan 12 §§4.1, 4.2 and 5 and Review 08's
  unified update. The component CSV was rebuilt after an initial unquoted-comma
  parse failure and validated as ten rows × seven columns. Relevant gate CSVs
  structurally validated: Stage A–D breadth, R01–R11 readiness and BKL-01–06.
  Lab check pending. No tests, proofs or readers were
  run.
- **Limits:** The transfer order pair is a conditional hand derivation; no
  executable semantics, selected state product, invariants or owner decisions
  result. Stage B/D and BKL-01/06 remain partial/open.

## A-124 — Grade the archived Reader A/B evidence against Stage D

- **Question:** Does the archived two-reader comparison establish independent
  conformance for the intended STREAM kernel, including A-123's product state
  and durable refusal journal?
- **Evidence:** Read `READERS-COMPARISON.md`,
  `READERS-DISCRIMINATOR-REPORT.md`, `PROVENANCE.md`, the A/B reader sources,
  runner, tests, saved metrics and transcripts. The comparison covers the
  Note-16b L1–L16 transcript plus Genesis, one four-step mark-boundary fixture,
  selected refusals and a harness-seeded paired Books transfer. Both readers
  agree on these bounded outcomes. D2 branching delegation diverges: A accepts
  a second delegator and the move; B refuses because its representation is a
  single-parent delegation forest. Both exclude canonical byte/hash/signature
  encoding and durable storage; Books starting balances are harness-seeded.
- **Considerations:** A and B are separate derivation implementations, but
  their shared transcript/harness and candidate assumptions do not establish
  independent implementations of one frozen Plan 12 contract. Their semantic
  divergence is intentional and visible; choosing B as the complete reader
  would exclude branching that A admits. This is not just a performance
  comparison. A itself remains bounded to safe positive relational closure and
  does not complete Plan 12's full operator/projection contract.
- **Decision:** Classify the package as a bounded architecture differential,
  not Stage D conformance. For the intended breadth, research-favor a general
  semantic reference plus specialized traversal/index implementations only
  where equivalence is demonstrated over a declared restricted envelope.
  Leave recursion/profile scope and A/B owner choice open. Add a seven-row
  evidence scope table and update Stage D/BKL context without changing status.
- **Artifacts:** `experiments/context_probe/stage_d_reader_evidence_scope.csv`,
  `notes/stage_d_reader_evidence_scope.md`, README,
  `notes/initialization_breadth_gate_audit.md`,
  `experiments/context_probe/bkl_acceptance_crosswalk.csv`, and this entry.
- **Validation:** Reviewed dated package reports/source/output; no tests/readers
  were run. The first crosswalk update looked for a Stage D row in the two-row
  compact Stage A/B CSV and failed before writing; corrected the target to the
  A–H narrative and BKL crosswalk. Structural CSV validation passed for the
  seven-row scope table and the six-row BKL crosswalk.
- **Limits:** Historical evidence only; no rerun, no durable replay proof, no
  full Plan 12 implementation and no semantic/profile decision. Stage D and
  related BKL gates remain partial/open.

## A-125 — Define Stage D per-prefix conformance evidence

- **Question:** What evidence must a future pair of readers produce before
  Stage D can establish conformance across the intended profile?
- **Evidence:** Plan 12 §§3–6 requires seed/reader identity, canonical AST and
  addresses, one deterministic fold, typed projections/deltas, durable accepted
  and refused outcomes, replay, and encoding equivalence. Current R01–R11 and
  BKL-01–06 identify their missing contracts. A-124 grades archived A/B work
  as a bounded architecture discriminator, not two readers of one frozen
  Plan 12 profile.
- **Considerations:** End-state comparison can hide divergent prefix state,
  address, refusal or retry behavior. Expected outputs must not be copied from
  one implementation. A restricted profile may be a valid first release only
  when its unsupported cells and extension boundary are explicit; it cannot
  be described as the full intended capability. Stage F encoding equivalence
  and Stage E projection parity remain distinct gates.
- **Decision:** Add an eleven-family evidence plan with exact per-vector
  contents, per-prefix comparison, independence/common-mode disclosure, and
  dependency ordering. Recommend a general semantic reference with proven
  specializations. Keep all profile/semantic choices and gate statuses open.
- **Artifacts:** `experiments/context_probe/stage_d_conformance_evidence_plan.csv`,
  `notes/stage_d_conformance_evidence_plan.md`, README,
  `notes/initialization_breadth_gate_audit.md`,
  `experiments/context_probe/bkl_acceptance_crosswalk.csv`, and this entry.
- **Validation:** Matrix parses as eleven rows × seven columns. Reconciled
  gate requirements to Plan 12 §§3–6 and current R/BKL ledgers. No tests or
  readers were run; lab check pending.
- **Limits:** This plan defines evidence requirements, not a selected profile,
  implementation or proof. Stage D remains partial; Stage E/F remain open.
