# STREAM account-pair and flow-archetype crosswalk

**Crosswalk edition:** 0.1 (research draft)  
**Status:** Proposed by Codex, 2026-12-09. This is a versioned research artifact, not a STREAM version, decision, or adopted mapping.  
**Purpose:** Map the checked-in account-pair proposal and the archived BitLedger relationship tables to the current v0.1c model, and identify what a STREAM adapter and kernel conformance work would still require.

## 1. Source snapshots and scope

| Source | Exact version or snapshot | Status and use here |
|---|---|---|
| STREAM | `spec/versions/v0.1c.md`, main commit `eb09c645c84736b9d76dbc216797555382d1f8ae` (PR #38) | Current draft. Its choices are decided; this note proposes no changes to them. |
| Account-category pairs | `design/registers/stream-accounting-pairs.ods`, master workbook; `Read first` says created 2026-12-08 | Proposal, not adopted. The `Pairs` sheet contains 28 rows; `Phrases (56)` gives two directional readings per row. Frequencies are judgments. |
| Pairs application | `modules/pairs.py`, `modules/dot.py`, `modules/link.py`, `lib/entry.py`, `docs/account-chart.md`, `docs/journal-rules.md`; local checkout commit `f35a069004766baeb83817b9047194a484bec11a` (2026-08-05) | Separate implementation snapshot. It has fourteen pair codes, three descriptions per pair (normal, reversal, edge), symbolic CLI expressions, and an inference helper. The checkout was on `fix/journal-naming-resolution` with unrelated working-tree changes in other files; no Pairs files were edited. |
| Financial BitLedger table | `BitLedger_Protocol_v3.md`, §6.1, in the archived `bitpads-standard` checkout at commit `b67042390de2cb60d70f7cc6d41786ad1d50e92a` (2026-06-10) | Local source snapshot, not a claim about current upstream. It lists fourteen financial codes plus 1110 correction/netting and 1111 compound continuation. |
| Universal relationship table | `BitLedger_Universal_Domain.md`, §§3.1–3.2, same archived checkout and commit | Companion proposal with sixteen four-bit archetypes. It is a different classification from the financial pair table. |
| Earlier STREAM reviews | `docs/creation/review/14-human-agent-foundation-and-predictive-work.md`; `16-foundational-design-synthesis.md`; `17-conversation-coverage-and-open-obligations.md` | The reviews already warn that the source tables are distinct and need exact mapping. Review 17 names the mapping as unresolved. |

The relation-and-matrix question is explicitly marked at `design/stream/relations-and-matrix.md#how-do-pairs-account-relations-map`. No versioned mapping from either external BitLedger table into STREAM was found in the checked-in design. The two archived BitLedger documents were inspected as local source snapshots because the STREAM reviews refer to them; they are not silently promoted to STREAM authorities.

The relevant exact STREAM targets are `spec/versions/v0.1c.md#v01c-birth-kinds` (d-082 outside kind), `#v01c-issuer` (d-090 issuer rule), `#v01c-units-steps` (d-057), `#v01c-kernel-laws`, `#v01c-kernel-guards`, `#v01c-kernel-effects`, and `#v01c-native-kernel`. In the pair table below, each `Workbook row` value is the row ID in the `Pairs` sheet, qualified by the workbook as `stream-accounting-pairs:pairs:<ID>`; each phrase row is `stream-accounting-pairs:phrases (56):<ID>-U` or `-D`.

## 2. Keep the classification axes separate

These tables classify different things:

1. BitLedger v3 §6.1 classifies financial **account-category pairs** in a 4-bit field. Codes 0000–1101 name fourteen pairs; 1110 is correction/netting and 1111 is a compound continuation marker.
2. The Pairs application implements fourteen codes 0000–1101. It adds normal, reversal and edge descriptions for each, and `lib/entry.py::infer_pair` returns `compound` when the entry does not honestly fit its two-account model.
3. The STREAM accounting workbook classifies seven financial account categories into 28 unordered pairs and writes 56 directional phrases. Its four groups are 14 exchanges, 4 closing cases, 4 barter/netting cases, and 6 reclassifications. These 28 are not a replacement for the Pairs application's fourteen codes.
4. The BitLedger Universal Domain §3.1 classifies sixteen **relationship archetypes**. They include transfers, obligations, reservations, transformations, state snapshots, corrections, and a compound continuation marker. Several describe flow shapes; others describe lifecycle or record structure.
5. STREAM v0.1c classifies each fact by relation (`in`, `is`, `may`, `to`), cell, phase, modality, roles, typed identities, and a unit. Its `resource`/`record` class is a kind property fixed at birth. Neither an accounting category nor an archetype determines that class by itself.

Equal four-bit widths do not imply equivalent meanings. The 128-cell table does not provide a direct numeric translation from either BitLedger four-bit field.

This accounts for the expansion seen in the source work without treating the counts as competing answers: the Pairs application has 14 codes and 42 named normal/reversal/edge descriptions; the STREAM workbook has 28 account-category pair rows and 56 directional phrases; the Universal Domain has 16 archetype codes. The “52 strong consequences” in the 2026-12-07 O-rule probe are 52 of 64 self/other rule cases, and the v0.1c native kernel's “52” is its vector count. Neither is an account-pair count. Exact source note: `labs/2026-12-07-initialization-research-roundup-codex/files/notes/o_rule_and_coordinate_coverage_reconciliation.md`.

## 3. Candidate translation rule for the 28 accounting pairs

The workbook's phrase rows state debit/credit postings. A candidate STREAM representation is to treat each account as a book and each pair as one `to` fact for a shared declared currency unit. Under the usual signed-posting view, a `to` fact from the credit-posted book to the debit-posted book gives the two equal-and-opposite postings. The workbook's `U` phrase uses the debit/credit sides shown below; its `D` phrase reverses them. This is a domain adapter proposal, not a kernel inference.

For the candidate wire-level form, the credit account is subject `s`, the debit account is object `o`, the currency is kind `k`, the positive amount is measure `m`, and `D=0` posts subject → object; `D=1` reverses it. The workbook's `U` phrase uses the sides listed below; its `D` phrase reverses the endpoints. This depends on all of the following being declared outside the generic kernel: which identity represents each account; the currency unit and scale; the account-side polarity and normal-balance interpretation; whether the entry is a closing, barter/netting, or correction operation; and whether a multi-leg business event is one compound entry. A raw STREAM `to` fact does not carry those account semantics by itself. The exact workbook phrase and effect columns remain authoritative for the workbook's proposed reading.

There is a material kernel constraint behind this candidate. If account balances store signed debit/credit postings (debit positive, credit negative), a new credit posting moves the source account further below zero. The current 703 guard permits that only when the source is an issuer; d-090 lets a root-declared internal book issue record-class units, while resource-class units remain protected from an internal overdraft. A financial adapter could therefore need root declarations on selected credit-normal account books and a record-class currency unit. This is a possible use of d-090, not yet an owner-approved accounting policy. If account balances instead store every category's normal balance as nonnegative, many double-entry pairs change two account balances in the same direction and cannot be represented by one conserving `to` fact without an additional domain model. The crosswalk does not decide between these balance conventions.

For example, workbook X02-U (expense incurred on credit) has a debit posting to expense and a credit posting to liability. Under the signed-posting candidate, it is `to` from the liability book to the expense book: liability −q, expense +q. If the liability starts at zero, this needs that liability book to be a root-declared issuer of a record-class currency unit; otherwise 703 applies. X01-U (expense paid from an asset) is `to` from the funded asset book to the expense book and should pass only when the asset has q available. Neither case makes a physical inventory unit negative. A donated three-widget stock inflow is a separate resource-class event: `outside:widgets → book:inventory`, which leaves inventory +3 and the outside boundary −3. Whether the donation is also income, owner contribution, or another financial classification is a separate accounting question.

### Account-pair row crosswalk

`U` means the workbook's “first increases” phrase; `D` means “first decreases.” The candidate `U` source/destination below follows the workbook's debit/credit fields (credit account → debit account); `D` reverses the endpoints. It does not assert that STREAM has adopted these pair meanings.

| Workbook row | Categories | Workbook group / source code | Candidate `U` `to` endpoints | Mapping status / remaining question |
|---|---|---|---|---|
| X01 | Operating expense / Asset | Exchange / 0000 | Asset → Operating expense | Candidate signed posting. Verify whether operating expense is a record-class account unit or a domain label. |
| X02 | Operating expense / Liability | Exchange / 0001 | Liability → Operating expense | Candidate signed posting. Workbook phrase is expense incurred on credit; liability and expense both rise in normal-balance language. |
| X03 | Non-operating expense / Asset | Exchange / 0010 | Asset → Non-operating expense | Candidate signed posting. Loss/write-off phrase needs an evidence and recognition policy. |
| X04 | Non-operating expense / Liability | Exchange / 0011 | Liability → Non-operating expense | Candidate signed posting. Accrual and later settlement are distinct events. |
| X05 | Operating income / Asset | Exchange / 0100 | Operating income → Asset | Candidate signed posting. Revenue recognition and receipt may be separate entries. |
| X06 | Operating income / Liability | Exchange / 0101 | Liability → Operating income | Candidate signed posting. The workbook specifically corrects BitLedger v3's phrase: earning a customer deposit reduces a liability; it is not a receivable. |
| X07 | Non-operating income / Asset | Exchange / 0110 | Non-operating income → Asset | Candidate signed posting. A grant, gift, and gain need not share a domain treatment. |
| X08 | Non-operating income / Liability | Exchange / 0111 | Liability → Non-operating income | Candidate signed posting. Debt forgiveness is a decrease in liability paired with income recognition; whether it is valid depends on the domain evidence. |
| X09 | Asset / Liability | Exchange / 1000 | Liability → Asset | Candidate signed posting. A loan receipt and a credit purchase differ in their real-world evidence though the category pair is shared. |
| X10 | Asset / Equity | Exchange / 1001 | Equity → Asset | Candidate signed posting. Owner contribution and distribution have different authority and direction; workbook `D` reverses this. |
| X11 | Liability / Equity | Exchange / 1010 | Liability → Equity | Candidate signed posting. Equity-to-liability conversion is not the same as a payment or transfer of a resource. |
| X12 | Asset / Asset | Exchange / 1011 | Second asset → first asset | Candidate signed posting. Internal transfer is the nearest flow archetype, but source/destination identities and ownership boundary still matter. |
| X13 | Liability / Liability | Exchange / 1100 | First liability → second liability | Candidate signed posting. Novation/reassignment requires evidence of the counterparty change; not ordinary asset movement. |
| X14 | Equity / Equity | Exchange / 1101 | First equity → second equity | Candidate signed posting. Reallocation changes account classification; no physical resource movement is implied. |
| C01 | Operating income / Equity | Closing / no BitLedger code | Equity → Operating income | Candidate signed posting only. Workbook `D` is the normal close (income decreases, equity increases); `U` reopens. Closing-period policy is outside the kernel. |
| C02 | Non-operating income / Equity | Closing / no BitLedger code | Equity → Non-operating income | Same qualification as C01. |
| C03 | Operating expense / Equity | Closing / no BitLedger code | Equity → Operating expense | Candidate signed posting. Direct owner payment and period close are different scenarios under one workbook pair. |
| C04 | Non-operating expense / Equity | Closing / no BitLedger code | Equity → Non-operating expense | Candidate signed posting. The phrase does not by itself identify who paid or whether this is a close. |
| B01 | Operating income / Operating expense | Barter/netting / 1110 netting | Operating income → Operating expense | Candidate signed posting. A service exchange may require two typed units or a compound of more than one fact; monetary netting is a separate profile. |
| B02 | Operating income / Non-operating expense | Barter/netting / 1110 netting | Operating income → Non-operating expense | Candidate signed posting. Confirm tax/accounting treatment and whether the pair is a netting or settlement. |
| B03 | Non-operating income / Operating expense | Barter/netting / 1110 netting | Non-operating income → Operating expense | Candidate signed posting. Insurance paid directly to a repair provider may involve a third party and more than two postings. |
| B04 | Non-operating income / Non-operating expense | Barter/netting / 1110 netting | Non-operating income → Non-operating expense | Candidate signed posting. FX gain and loss can involve valuation and conversion rules absent from generic `to`. |
| R01 | Operating expense / Operating expense | Reclassification / 1110 correction | Second operating expense → first operating expense | Candidate signed posting. Correction/reclassification provenance and which account is corrected must be explicit. |
| R02 | Non-operating expense / Non-operating expense | Reclassification / 1110 correction | Second non-operating expense → first non-operating expense | Same qualification as R01. |
| R03 | Operating expense / Non-operating expense | Reclassification / 1110 correction | Non-operating expense → Operating expense | Candidate signed posting. Workbook `D` reverses the reclassification. |
| R04 | Operating income / Operating income | Reclassification / 1110 correction | First operating income → second operating income | Candidate signed posting. Workbook `U` moves value into first; direction must be checked against account-side signs in the consuming pack. |
| R05 | Non-operating income / Non-operating income | Reclassification / 1110 correction | First non-operating income → second non-operating income | Same qualification as R04. |
| R06 | Operating income / Non-operating income | Reclassification / 1110 correction | Operating income → Non-operating income | Candidate signed posting. Workbook `D` reverses the reclassification. |

Every workbook row has an exact directional phrase target: `<Pair-ID>-U` and `<Pair-ID>-D` on `stream-accounting-pairs:phrases (56)`. The table above does not collapse their distinct examples or frequency notes. The ODS remains the authoritative workbook; this note does not change it.

## 4. The Pairs application's 14-code layer

The Pairs application uses the same fourteen four-bit values as the financial table in BitLedger v3, but its operational meanings come from its own source files. In `modules/dot.py` and `modules/link.py`, expressions select account groups and debit/credit direction; in `lib/entry.py`, account types plus the operating/non-operating path choose the code. `docs/journal-rules.md` writes a `pair:XXXX` tag. This is an application convention and a useful adapter precedent, not evidence that STREAM has adopted the code field.

| Pair code | Symbol | Pairs application's normal / reversal / edge cases | Workbook row | Crosswalk note |
|---|---|---|---|---|
| 0000 | `<` | Pay operating expense from bank / supplier refund / prepaid expense reclassification | X01 | Normal and reversal align with the workbook's two directions. Prepayment recognition is a distinct event within the same categories. |
| 0001 | `>` | Expense incurred on credit / credit-card reversal / accrued-expense adjustment | X02 | Accrual and reversal require evidence/period context beyond the pair code. |
| 0010 | `<<` | Amortization or non-core expense / non-op reversal / asset-impairment write-down | X03 | Amortization, impairment and disposal loss share categories but are distinct events. |
| 0011 | `>>` | Interest expense on loan / interest adjustment / penalty accrued on debt | X04 | All are expense/liability postings; timing and obligation evidence differ. |
| 0100 | `<.` | Revenue received as cash/deposit / client refund / barter or trade exchange | X05 | Cash receipt/refund align with the pair; barter may require additional legs and may map to B01–B04 instead. |
| 0101 | `>.` | Revenue earned, not yet received / accrued-revenue reversal / deferred-revenue recognition | X06 | **Semantic conflict:** app prose mixes a receivable (asset) with deferred revenue (liability). The workbook separates them: ordinary receivable maps to income/asset (X05); its X06 phrase is liability release on delivery. |
| 0110 | `<<.` | One-time income received / reversal / gain on sale of asset | X07 | A disposal gain commonly needs proceeds, asset carrying value and gain legs, not a single pair alone. |
| 0111 | `>>.` | Non-op income on credit / reversal / debt forgiveness as income | X08 | Forgiveness needs a creditor's evidence/authority and an explicit liability reduction. |
| 1000 | `<.>` | Asset acquired on credit / loan payment / refinancing existing debt | X09 | Refinancing may actually be a liability/liability pair (X13) or multiple postings, depending on the event. |
| 1001 | `<..` | Owner invests / owner draws / dividend or distribution | X10 | Owner authority and whether a dividend is declared before payment are separate facts. |
| 1010 | `>..` | Equity converts to liability / liability converts to equity / shareholder-loan reclassification | X11 | Candidate signed posting, with instrument terms and effective date supplied by a domain profile. |
| 1011 | `..<` | Internal asset transfer / reversal / savings or investment deposit | X12 | Closest to Universal Domain 1011 Internal Transfer; unit and ownership boundary still must be declared. |
| 1100 | `..>` | Liability assumed/transferred in / transferred out / refinance one loan with another | X13 | Creditor/debtor identity and novation evidence matter; not a resource transfer by itself. |
| 1101 | `..` | Equity reallocated in / out / retained-earnings close | X14 | Retained earnings closing also touches income/expense accounts and may require compound postings or a closing profile. |

The Pairs app's fourteen entries each have three named views (normal, reversal, edge), so its content is not merely fourteen undirected pairs. It is also not the workbook's 56-phrase table: the app's edge cases can be multi-leg or cross-category events, while the workbook adds distinct pair rows for closing, barter/netting and reclassification. An adapter should retain the source ID and the particular operation; it must not infer an edge case solely from the two account types.

## 5. Universal Domain archetype crosswalk

The status labels below mean: **candidate** = a possible STREAM construction needs domain validation; **partial** = some structure has an analogue but the archetype's semantics are not preserved; **no direct equivalent** = the archetype conflates a domain rule with transport/control structure or requires a different model. None is an approved translation.

| Code | Universal Domain archetype (§3.1) | Candidate STREAM construction | Status and coding question |
|---|---|---|---|
| 0000 | Source to Sink | `to` between source and destination books; `outside` can be an explicit boundary endpoint | Candidate. State whether the boundary is inside/outside the conservation scope and which class of unit may be issued there. |
| 0001 | Parent to Child | `in` for membership/allocation scope, or `to` for a quantity movement between parent and child books | Partial. The original table mixes hierarchy and quantity allocation; choose based on the event, not this code. |
| 0010 | Debtor to Creditor | A `may`-governed obligation record, or a `to` transfer if quantity actually moved | Partial. An obligation outstanding is not a completed transfer; specify instrument, amount, unit, due window and settlement link. |
| 0011 | Mutual Exchange | Compound entry containing one or more `to` facts | Candidate. A bilateral exchange of different units cannot be reduced to one conserved `to`; exchange rate and unit conversions need a named profile. |
| 0100 | Loss / Dissipation | `to` from a stock book to an explicit outside sink, or an evidence-bearing loss/write-off entry | Partial. The archetype's environmental loss must not be confused with an accounting expense, correction, or negative inventory. |
| 0101 | Generation / Input | `to` from an explicit outside source into a receiving book | Candidate. For resource units this uses the outside-book exception; add a conformance vector for that rule. |
| 0110 | Reservation / Escrow | Pending `to` with a hold, then settle or undo by continuation | Partial. A reservation is not a completed transfer; define the escrow identity and authority. |
| 0111 | Repayment / Return | New reverse-direction `to`, or cited move/settlement under a defined contract | Partial. Repayment discharges an obligation; an inverse transfer is not always the same legal event as repayment. |
| 1000 | Transformation | Compound facts consuming input unit(s) and producing output unit(s), with a declared process boundary | Partial. Each v0.1c `to` fact conserves its own unit; conversion, yield, loss and generation rules are not implicit. |
| 1001 | Distribution | Compound entry with multiple `to` facts from one source | Candidate. Define atomicity, total quantity, destination selection, and per-leg evidence. |
| 1010 | Aggregation | Compound entry with multiple `to` facts into one destination | Candidate. Distinguish physical aggregation from simply grouping independent records. |
| 1011 | Internal Transfer | `to` between books within a declared containing boundary | Candidate. Owner and boundary do not necessarily identify the same scope; unit compatibility still applies. |
| 1100 | Obligation Transfer | Cited change to the obligation's responsible party/creditor, using a typed record and authority | Partial. A book transfer does not change the creditor identity; d-093's reversal rules concern pack binds and peer pins, not this mapping. |
| 1101 | State Commit | `is` sample/reading for an observed state, with the unit and evidence stated | Partial. A snapshot is not a flow and must not double-post a balance. |
| 1110 | Correction / Void | Move record reversing a cited entry, or a later correcting entry with `reason` and evidence | Partial. Universal Domain says inference suspended/correction; BitLedger v3 also uses 1110 for netting. They need separate named operations/profiles. |
| 1111 | Compound Continuation | Multi-fact compound entry (one STREAM position), or linked entries with explicit `cites` relations | No direct equivalent. v0.1c compound entries group facts atomically; its batch/move/link constructs are not the BitLedger cross-record continuation marker. Preserve the distinction. |

The universal source itself states that all sixteen archetypes share a conservation invariant and supplies environment/null endpoints for loss and generation. STREAM v0.1c requires explicit endpoints and checks paired postings per unit. The phrase “environment” is not automatically the STREAM `outside` kind, and an archetype label alone supplies neither identity, unit, authority, evidence nor class.

## 6. Crosswalk consequences for v0.1c kernel coding

1. **Do not add pair/archetype code meanings to the kernel.** They are domain classifications. A pack or adapter can map their rows to explicit STREAM entries once the owner approves the mapping and its profile.
2. **Keep resource/record class orthogonal.** Account category (`asset`, `expense`, etc.) and archetype (`loss`, `generation`) do not determine STREAM kind class. The adapter must declare which unit identity is resource-class and which is record-class.
3. **Boundary cases need bytes and vectors.** Current Python and Rust kernels treat `outside` as an issuer by kind for any unit; a root-declared internal issuer is limited to record-class units. The v0.1c handover records that no resource-class issuer vector exists. `kernel/v0.1c/vectors/kernel-v0.1c-step3.jsonl:KI01` tests a root-declared issuer with record-class EUR and accepts the overdraft; `:KI02` tests a non-root declaration (705) followed by an overdraft (703), also with EUR. A new gift/generation vector should establish a resource-class unit explicitly and demonstrate outside → book accepted; an internal declared issuer attempting the same without stock should refuse 703.
4. **Loss is not an overdraft.** A physical stock loss can be an outflow from a sufficiently funded stock book to an explicit sink. It should not create a negative stock balance. If the event instead recognizes an expense or corrects a prior claim, that needs a separate account profile and evidence.
5. **Multi-leg mappings need conformance fixtures.** Distribution, aggregation, and transformations may use compound entries, but v0.1c checks each fact under its own relation/unit and has no general conservation law across different unit identities. Tests should pin balances, verdicts and whole end state in both Python and Rust after the owner settles a profile.
6. **Keep authority and semantics distinct.** A kernel acceptance says the log operation passes guards; it does not establish that “gift,” “loss,” “debt forgiveness,” or “expense” is factually true or correctly classified. The Reader should show the profile's label while retaining the underlying typed facts and provenance.

## 7. Separate glossary and Reader observations

Claude's accompanying review is confirmed in the current checkout with one wording refinement:

- `spec/glossary.md` has no entries for `outside book` or `issuer`, nor entries for several late v0.1c terms including bookkeeping entry, move record, grant-limit unit, several roots, and anchor reversal. The spec's rules remain present; the glossary simply does not index these terms yet.
- `kernel/v0.1c/reader/view.py`'s `SEED_KIND` map names indices 0–11 and omits kernel property index 12 (`issuer`), despite v0.1c §2.3.1 and §3.2 assigning it. `View.name` therefore cannot show the intended `kernel:issuer` label without a label pack; it will use a generic kind/register fallback. The proposed one-line map addition is a Reader implementation fix, not a crosswalk rule.
- These are adjacent Reader/glossary observations, not a reason to couple Reader design to this account mapping. No code or glossary text is changed by this crosswalk.

## 8. Open owner questions

1. Is the proposed signed-posting adapter (credit book → debit book; reverse for `<Pair-ID>-D`) a useful way to represent the workbook's 56 phrases as STREAM `to` facts, with category polarity supplied by a versioned accounting pack?
2. Should the 28-row workbook mapping and 16-archetype mapping remain separate crosswalk layers, with only evidenced links between them?
3. Should generation/loss boundary examples be the first kernel vectors added after confirmation, given d-090 and the missing resource-class issuer test?
4. Does the owner want this crosswalk promoted into the standing design record or backlog only after reviewing the proposed mapping?

Until reviewed, do not alter v0.1c, its decisions, either kernel, the glossary, or the master workbook on the basis of this proposal.
