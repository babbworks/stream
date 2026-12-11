# Account-pair mapping and resource-class balances

**Status:** Research synthesis and coding candidates; proposed by Codex, 2026-12-09. No specification, decision, or adoption is changed by this note.

## Question

How do the account-pair and flow-archetype studies constrain v0.1c's rules for resource-class units, outside books, and issuer balances? What should be tested before changing the Python or Rust kernel?

## Source findings

### The counts refer to different tables

The open question `design/stream/relations-and-matrix.md#how-do-pairs-account-relations-map` names fourteen financial pairs, two controls, and sixteen later flow archetypes. It explicitly says these are related models whose exact mappings, units, and versions remain to be supplied.

The master workbook `design/registers/stream-accounting-pairs.ods` says its seven account categories give 28 unordered category pairs and 56 directional phrases. Its `Pairs` sheet groups those 28 rows as 14 exchanges, 4 closing cases, 4 barter/netting cases, and 6 reclassifications. The 14 exchange rows carry BitLedger codes 0000–1101; the extra rows include closing and rows annotated as netting or correction. The workbook's `Read first` sheet labels it a proposal, not adopted. These 28 account-category relationships are not the same set as the sixteen later flow archetypes.

The 52 figure is a third denominator. The O probe constructed 64 `(R,D,M,phase)` self/other cases; its audit counted 52 strong state or authority consequences and 12 weaker record-level consequences. That probe covered 16 of the 64 `(F,S,M,R,D)` base-coordinate pairs; 48 have no archived witness. It is not a 52-case mapping of account pairs, nor evidence for how resource-class balances should behave. See `labs/2026-12-07-initialization-research-roundup-codex/files/notes/o_rule_and_coordinate_coverage_reconciliation.md` and `design/registers/stream-spec-register.ods`, Backlog `BL02`.

The creation reviews keep these distinctions visible. Review 14 says the owner's original `>`/`<` and `+`/`-` readings are distinct from the later operational Pairs language, and warns not to collapse the original BitLedger 14 financial pairs, ZAKO's financial pairs, and the sixteen flow archetypes. Review 16 says typed endpoints determine posting direction and that the Pairs table needs an explicit mapping to STREAM. Review 17 retains pair-classification mapping as an open obligation. The sibling Pairs source and the original BitLedger source are not fully archived in this repository, so the current workbook and reviews are evidence about the study, not a full source-level verification of those external systems.

### These are separate type axes

The v0.1c model has at least four different classifications relevant here:

1. The cell coordinates describe frame, sign/substance, modality, side, relation, and direction.
2. A STREAM identity has a `record` or `resource` class; the class is fixed at birth and drives rules such as one-place membership.
3. The accounting-pairs workbook classifies accounts as assets, liabilities, equity, income, or expense.
4. The later archetype table classifies flows such as source/sink, exchange, loss/generation, transformation, and distribution.

No source found establishes a one-to-one mapping between these axes. In particular, an accounting `asset` account is not automatically a `resource`-class unit, and a flow named `loss` does not by itself say whether the amount is a negative balance, an outflow, a write-off, or a correction.

## v0.1c behavior and its limits

The v0.1c spec defines a `to` fact with a positive whole-step amount, a unit, and two book endpoints. The log stores movements; balances are derived by replay. For each `to` fact, the postings balance by construction. Compound groups are atomic, but they add no extra group-level balance rule. The kernel's 703 guard prevents an ordinary book from spending more of a unit than it has, unless the source book is an issuer for that unit.

The current implementations distinguish two issuer cases:

- An `outside` book is an issuer by kind. Both kernels' `_is_issuer` functions return true for it before checking the unit class. This lets an outside account go negative for any unit.
- A root-declared issuer can go negative only for a non-resource-class unit. A resource-class unit still hits refusal 703.

This makes an external resource inflow representable without creating a negative inventory balance: a movement of three units from `outside:widgets` to an inventory book leaves inventory at +3 and outside at −3. The negative is the boundary account's net flow, not a claim that the inventory contains negative widgets. An outflow or loss can be recorded from inventory to outside, provided inventory has the units to post. A root-declared internal issuer cannot use a negative resource balance to manufacture stock.

This reading is consistent with v0.1b's outside-book special case and with d-082/d-090's statement that outside books remain issuers by kind. The v0.1c text does not spell out the resource-class outside case as directly as the code does. The missing test therefore matters as a conformance check of the intended boundary exception, not as license to alter the already-decided issuer design. The v0.1b wording that “resource units can never have an issuer” should be read alongside its outside-book bypass and clarified in a future exact crosswalk; otherwise it sounds broader than the behavior the v0.1c code preserves.

The accounting-pairs work also indicates why “loss/debt/withoutness” should not be reduced to one negative number. A stock outflow, an expense or write-off, a liability created on credit, and an explicit absence/withdrawal have different account relationships and evidence. In the accounting register, the rows for expense against asset/liability and the rows for assets against liabilities encode different changes to accounts. v0.1c's generic `to` kernel does not yet encode those category semantics or prove that every row maps to a distinct cell.

## Candidate kernel vectors and coding notes

These are **proposed** discriminators for the next owner review, not accepted rules:

| Case | Candidate expected result | What it distinguishes |
|---|---|---|
| Gift/acquisition: `outside:widgets` → `book:inventory`, 3 resource units | Accept; inventory +3, outside −3 | Boundary issuance of a resource-class unit |
| Loss/consumption: inventory → outside, 2 resource units, with inventory holding at least 2 | Accept; inventory falls by 2, outside rises by 2 | Resource outflow; the log records a sink movement, not an overdraft |
| Same outflow when inventory holds less than 2 | Refuse 703 | Prevent a physical stock book from going negative |
| Root-declared internal issuer, resource-class unit, no available balance | Refuse 703 | A root declaration does not mint resource-class stock |
| Root-declared internal issuer, record-class unit, no available balance | Accept | Existing d-090 behavior for record-class units |

The first case is currently accepted by both implementations because the `outside` branch precedes the class check. The fourth case appears to be what the handover calls the missing issuer/resource-class test; current vector KI01 covers a root-declared issuer with a record-class EUR unit, while KI02 covers non-root declaration and the consequent 703 refusal, also with EUR. There is no test for resource-class units in either kernel.

If vectors are added, the resource class must be explicit in the fixture's kind/register setup; a label such as “widget” or an accounting category such as `asset` is not enough to prove the unit's class. The Python reference kernel remains the first implementation to change; after vector generation, regenerate `native-v0.1c.jsonl` and compare the Rust implementation as the handover prescribes. No kernel code or fixture was changed in this review.

## Crosswalk still needed

A useful next artifact would align each exact versioned row in the account-pair workbook and flow-archetype table with:

- the STREAM relation and direction;
- the identities and units in the fact or compound entry;
- the account-category effects and per-unit posting rule;
- whether resource/record class matters;
- the evidence for source, sink, loss, credit, reversal, or correction;
- the expected guard, balance change, and Reader view;
- an executable vector, or an explicit “unmapped/open” result.

The crosswalk must allow many-to-many mappings where a single financial pair requires multiple facts, and distinguish a domain mapping from a kernel rule. The 28-pair register, 16 archetypes, and 128-cell coordinate model should remain separate sources until each link is evidenced. Existing backlog BL02 covers incomplete coordinate/self-other probe coverage; it does not complete this account-pair mapping.

## Open owner questions

1. Confirm that outside books intentionally may go negative in resource-class units to account for boundary inflows such as gifts, while ordinary and root-declared books may not go below zero in those units.
2. For a physical stock loss, is the intended fact an outflow from the stock book to an outside sink, an expense/write-off paired against inventory, or a domain-specific compound? The amount, unit conversion, and evidence rules may differ.
3. Should the next deliverable be the versioned account-pair-to-STREAM crosswalk, or a narrow kernel/vector conformance addition first?

Until these are reviewed, do not change d-090, the v0.1c spec, the decisions log, or either kernel.
