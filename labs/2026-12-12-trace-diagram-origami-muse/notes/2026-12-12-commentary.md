# Commentary on the trace diagram findings

Agent commentary, 2026-12-12. Interpretation of the KM03 sketch in this
lab, recorded at the owner's direction. Lab standing only: not the kernel,
not a Reader view, not a specification, and not an owner decision. The
derived partial-order view remains parked (owner decision 13); fold
distance remains parked and undefined (owner decision 7).

## Hub concentration is real information

Entry 4, alice's anchor, is the contact centre of KM03: grant 3
authorises it, entries 5, 6 and 8 cite it, and the clock state after
the accepted reversal at 6 depends on it. None of that is a drawing
artefact — every one of those contacts is in the data. What the list
hides is the concentration: spread over five lines, the dependence of
the trace on one entry is easy to miss; drawn, it is one visible hub.

Any system where authority concentrates on anchors, grants and books
will have hubs. A Reader that cannot show concentration is hiding where
dependence and risk actually sit. That argues, eventually, for a
computed contact view built from explicit citations first, where every
line is data rather than interpretation.

## Refusal families deserve structural treatment

The three refusals in KM03 are three different kinds of failure:
entry 5 fails on authority (705, wrong person), entry 8 fails on state
(602, already reversed), entry 9 fails on form (601, unlawful
continuation). STREAM already knows this in its codes; 705, 602 and 601
are not interchangeable. A verdict list shows three red rows that look
alike. The drawing separates them by what each refusal touches.

That separation is cheap to honour in Reader design — refusal family as
structure, not just colour — without any origami machinery.

## Inferred contacts are the stopping point

Entry 7, the re-anchor, contacts entry 2 by shared subject and entry 6
by clock return, but cites neither. Those relations are real, and a
citation graph would miss them. They are also exactly where a drawing
can invent structure that is not in the data. The sketch stays honest
because purple dotted means a human supplied the link and labelled it
inferred.

Software cannot borrow that honesty. A computed view that infers
contacts needs a stated, tested, falsifiable independence and relation
criterion; without one it would manufacture hubs and call them
findings. That criterion is the open work of the replay-order probe
(EXT-WORK-001) and the parked partial-order thread (EXT-WORK-002),
with the alpha-style formalisation parked as EXT-WORK-027. The probe,
with its named equivalence (verdicts plus end state, owner decision 9),
is the gate between drawing contacts and computing them.

## Judgement

The origami analogy's value here was diagnostic, not architectural. It
showed that contact concentration and refusal families matter; it did
not show that crease patterns, folded stacks or layer order map onto
STREAM. A computed contact view becomes legitimate only after the probe
yields a clean independence criterion. If it does not, static sketches
for chosen traces remain a teaching tool, and that is a respectable end.

Fold distance staying parked and the partial-order view staying parked
were the right calls: this sketch shows why both need definitions
before quantities.
