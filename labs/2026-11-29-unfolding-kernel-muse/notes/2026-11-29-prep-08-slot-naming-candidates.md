# 08 — Naming all 128 slots: candidates for the 42 open positions

**Morgen's direction:** "For naming all the slots we can start with the corpus we have for current slots and do some back and forth analysis to try and determine what other primitives for human and agentic actions and undertakings might be."

## Ground rules (from the sources)

- "A claim of 128 usable types requires an inhabitant for each." (relations-and-matrix.md)
- Each position needs "a typed signature, declared contextual interpretation, admissibility rule, evidence requirement and an example" (note 19 §11).
- "Each split must earn its bit: two cases alike in every other coordinate must differ in some calculable consequence. Finding two different verbs is not enough." (note 19 §7)
- Labels are renderings, not derivations: "Meaning = interpret(coordinates, operands, active_definitions, frame, evidence); result = typed operation/claim | ambiguous | invalid. Labels are renderings of the result." (note 19 §10)
- **Every candidate below is marked CANDIDATE.** None is presented as derived. The behaviour it would have to exhibit to earn the slot is stated alongside it — that behaviour is the test.

## What the corpus already gives

- **51 ZAKO verbs at positions** — the inhabited slots. The worked examples in note 19 §8: 00 OPEN, 0C GRANT, 12 PROPOSE, 2E DRAW, 4F SEND, 5E QUERY, 6F PAY, 7E INVOICE, 7F QUOTE. (Full mapping is in `docs/kernel-model/test/corpus.json` + `model.py`; the Lab's Stage C audit will produce the complete per-position table.)
- **35 proposed names** — named in the design, not yet inhabited by a corpus verb.
- **42 open** — no name, no inhabitant.
- **13 ZAKO verbs are not positions at all** — phase names/variants (MEASURE/OBSERVE/PROGRESS/COMPARE are sample-phase names; VERIFY is a sample of ATTEST; TRIGGER/RECUR are realising; ALERT is anticipating; REPORT/RESPOND/TEACH are variants of SEND; TRAVEL is a variant of ACT; CLOSE is the end phase of OPEN).

## Method for the back-and-forth

For each open slot, ask in order:
1. What would have to be true for this coordinate to be *used* — what guard, what effect, what evidence?
2. Is there a human or agentic action that does exactly that, and nothing else in the corpus does?
3. Does it differ from its nearest neighbour (same coordinate except one bit) in a *calculable consequence* — a different guard, a different delta, a different evidence class? If not, the slot is not earned, and the honest answer is "unreachable/invalid cell" (note 19 §7: "Not all combinations must be admitted: unreachable/invalid cells can be meaningful restrictions of the model").
4. If it is earned, propose a name, a signature, and an example — and mark it CANDIDATE until Stage C or the transcript exercises it.

## Candidate primitives, by relation family

### IN family (containment, part–whole) — candidates for open IN slots

| Candidate | Coordinate shape | Behaviour it must exhibit to earn the slot | Human / agentic action |
|---|---|---|---|
| **ADMIT** | in · into · fact · self/frame | A member enters a boundary *by decision of the boundary*, not by movement — admission as an act, distinct from a thing moving in. Guard: the admitter may admit. Effect: membership begins; interval rules apply. | A workshop admits a new member; an agent admits a task into its queue. |
| **RELEASE** | in · out of · fact | The inverse of ADMIT that is *not* assumed — membership ends by release, with the interval closed (not deleted). Evidence: the release record, the interval's end. | A member leaves a project; a task is released from a queue. |
| **NEST** | in · into · possible | A *proposed* containment — a plan to place X inside Y, not yet performed. Planning changes cannot mutate actual membership. | A proposed org chart; a planned folder structure. |
| **SPLIT** | in · out of · possible/other | A proposed division of a boundary into two, with the membership of each part stated in advance. | A team split proposal; a shipment split. |

### IS family (identity / property) — candidates

| Candidate | Coordinate shape | Behaviour it must exhibit | Human / agentic action |
|---|---|---|---|
| **ATTEST** | is · into · fact · other | An attributed claim about another's property, with evidence — distinct from a self-claim. Evidence: the attester, the evidence, the claim. | A reviewer attests a measurement; an agent attests a peer's output. |
| **CORRECT** | is · into · fact | A superseding claim that replaces a named earlier claim *without erasing it* — the old claim stays, superseded. Evidence: the old claim's address, the reason. | A corrected posting (the replay test's corrected posting); an erratum. |
| **WITHHOLD** | is · out of · fact | A claim is withdrawn from the active Register — not deleted, but no longer current. Distinct from CORRECT (which replaces) and from refusal (which never entered). | A retracted statement; a withdrawn certification. |
| **DECLARE** | is · into · possible | A claim about a future state, stated as a possibility — a forecast claim, not a fact. | A forecast; a bid; a promise about a future property. |

### MAY family (authority / permission) — candidates

| Candidate | Coordinate shape | Behaviour it must exhibit | Human / agentic action |
|---|---|---|---|
| **DELEGATE** | may · into · fact · other | Authority passed to another, with scope and depth — child grant ⪯ parent by action subset, nested scope, contained validity, strictly smaller delegation depth (BKL-03). | A lead delegates a task; an agent delegates a sub-task. |
| **REVOKE** | may · out of · fact | The inverse of GRANT that closes a grant's interval. Evidence: the grant's address. | A revoked permission; a cancelled authorisation. |
| **REQUEST** | may · into · possible | A *request* for permission — not a grant, not a refusal, but a recorded ask. Evidence: the asker, the action, the scope. | A permission request; an access request. |
| **REFUSE** | may · out of · fact | A recorded refusal of a request — first-class, advances audit only, never changes domain projections (BKL-06). Distinct from a grant that was never requested. | A denied request; a refused delegation. |
| **CONDITION** | may · into · possible | A grant with a condition — valid only while the condition holds. Guard: the condition, evaluated at use time. | A conditional approval; a time-boxed grant. |

### TO family (directed, conserved) — candidates

| Candidate | Coordinate shape | Behaviour it must exhibit | Human / agentic action |
|---|---|---|---|
| **ALLOCATE** | to · into · fact · self | A conserved quantity assigned *within* a boundary (self) — internal allocation, not exchange. The paired delta stays inside one boundary. | Internal budget allocation; assigning steel to a job. |
| **EXCHANGE** | to · out of · fact · other | A conserved quantity leaving one boundary for another — the cross-boundary transfer, needing a leg at each end. | A sale; a shipment between workshops. |
| **CONSUME** | to · out of · fact | A quantity leaving the conserved system entirely (used up) — with an explicit sink, not a disappearance. Evidence: the sink account. | Fuel burned; material consumed in a job. |
| **PRODUCE** | to · into · fact | A quantity entering the conserved system from outside — with an explicit source, not an appearance from nothing. Evidence: the source account. | Material delivered; energy generated. |
| **RESERVE** | to · into · possible | A *planned* transfer — a reservation of a quantity for a future transfer, not yet performed. | A reserved budget; a held shipment. |
| **SETTLE** | to · into · fact | A partial settlement — part of an obligation discharged, the remainder still owed. Evidence: the obligation's address, the amount settled. | A part-payment; a partial delivery. |

## What this list is and is not

- It is a **first back-and-forth**: 4 IN + 4 IS + 5 MAY + 6 TO = 19 candidates, against 42 open slots. It does not fill all 42 — and it should not pretend to. The remaining 23 slots are either unreachable/invalid cells (a meaningful restriction) or need a second round of analysis against the corpus.
- Each candidate names the *behaviour* that would earn it. The next step is to test each candidate against the corpus and the transcript: does any existing verb already do this? Does the candidate differ from its nearest neighbour in a calculable consequence? If the answer to the first is yes, the candidate is a duplicate and is dropped. If the answer to the second is no, the slot is not earned.
- The candidates are deliberately grouped by family, and deliberately include both human and agentic actions — a workshop member and an agent delegating a sub-task are the same shape of act, and the coordinate system should not care which kind of actor performed it. That is the point of the exercise: the primitives are about *actions and undertakings*, not about who performs them.
- **None of these names is adopted.** They are candidates for the Lab's naming-map work (file 07 §9), to be tested in Stage C and in the transcript.
