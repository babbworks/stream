# Controlled c80 stage operand mutations

## Question

Which c80 stage checks does the v0.1b Reader perform when proposal, boundary,
or grant action changes one at a time, and what projection changes if M alone is
changed to c64?

## Controlled setup

Five isolated logs share the same owner, writer, Join service, Stream log,
proposal facts, source, and phase. The baseline c12 has the nature
`frame/sign/fact/other/may/into`; stage c80 has
`world/sign/possible/self/in/into`. Every non-M mutation keeps c80 and its
header nature fixed. The c64 substitution keeps every operand and authority
fixed and changes only M to fact.

| Case | Grant action | Proposal subject | Target boundary | Reader result | Projection |
| --- | --- | --- | --- | --- | --- |
| Valid baseline | `[64, 80]` | proposal-1 | proposal-1 / baseline-1 | c80 accepted, pending | no membership |
| Wrong grant action | `[10]` | proposal-1 | proposal-1 / baseline-1 | c80 accepted, pending | no membership |
| Wrong proposal | `[64, 80]` | proposal-2 | proposal-1 / baseline-1 | c80 accepted, pending | no membership |
| Wrong baseline-bearing boundary | `[64, 80]` | proposal-1 | proposal-1 / baseline-2 | c80 accepted, pending | no membership |
| Change only M to fact | `[64, 80]` | proposal-1 | proposal-1 / baseline-1 | c64 accepted, establishment | `obs` membership appears |

The c12 remains the same coordinate across cases. Its action list and boundary
are operands in its grant payload; the Reader does not enforce that they match
the stage entry. The stage row carries no separate baseline field in this
fixture: the baseline version is named by the target boundary token. The
proposal subject and boundary are also not tied together by generic Reader
semantics.

## Finding

The Reader enforces the c80/c64 header nature and derives the corresponding
projection. It accepts a live referenced grant without joining the grant's
action list, grant boundary, proposal identity, and stage target into one
Join authorization. Therefore c80 acceptance is only record-shape acceptance;
it is not authorization to expose a stage bay. A Genero Pack or Join service
must compare the exact proposal hash, baseline identity, target boundary, and
stage action before treating the entry as an accepted stage.

The M mutation is not a synonym substitution: c64 changes the nature from
possible to fact and visibly establishes `obs` membership. A serializer must
preserve that distinction and require explicit intent for a fact entry.

## Evidence and limits

Test: `traces/stage_operand_mutations_test.py`; result:
`traces/stage-operand-mutations-001.json`; passing run
`20261204T062704591805Z`.

The first run (`20261204T062633390357Z`) tried c64 under a grant permitting
only action 80, and Reader refused with 705 before the M projection could be
observed. The corrected controlled baseline grants both 64 and 80, preserving
identical authority across the c80/c64 pair. This is a fixture correction,
not a Stream behavior failure.

All subjects and boundary tokens are synthetic. No MAKE Join command or
Genero Pack ran. The experiment establishes Reader acceptance/projection and
the missing generic scope joins; it does not implement or validate the
proposed Pack/service guard.
