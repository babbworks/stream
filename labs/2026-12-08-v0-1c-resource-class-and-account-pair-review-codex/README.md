# v0.1c resource class and account pair review

## Question

How do the account-pair and flow-archetype studies constrain v0.1c resource-class balances, issuer behavior, and possible kernel coding changes?

## What was done

*Preservation note (2026-12-12, landing Batch B): the two sections below were
empty in the preserved lab. They are filled minimally from this lab's own
crosswalk note,
`files/notes/2026-12-09-account-pair-resource-class-crosswalk.md` (with its
HTML edition), without adding findings.*

The crosswalk note (research synthesis and coding candidates, proposed by
Codex, 2026-12-09) compares the account-pair workbook, the flow-archetype
studies, and the creation reviews against v0.1c's rules for resource-class
units, outside books, and issuer balances, and names what should be tested
before changing the Python or Rust kernel. No specification, decision, or
adoption is changed by the note.

## What was learned

Per the crosswalk note: the counts refer to different tables — 28
account-category pairs / 56 directional phrases in the workbook, 16 later
flow archetypes, and the O probe's 52 strong consequences are separate
denominators, not one mapping. Cell coordinates, record/resource class,
accounting categories, and flow archetypes are separate type axes, with no
one-to-one mapping established between them. On issuer behaviour, an
`outside` book is an issuer by kind and can go negative for any unit, while
a root-declared issuer can go negative only for a non-resource-class unit
(resource-class still hits refusal 703); there is no test for
resource-class units in either kernel yet. The note proposes candidate
kernel vectors (boundary gift/acquisition, loss/consumption outflow,
insufficient-stock refusal, root-declared issuer cases) as discriminators
for owner review, not accepted rules, and leaves three open owner
questions, including whether outside books intentionally may go negative
in resource-class units. Until those are reviewed, it directs no change to
d-090, the v0.1c spec, the decisions log, or either kernel.
