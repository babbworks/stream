# Crash and dead-site disposition proposal

Owner launch 2026-12-12. Proposal only: no kernel change without
owner disposition. Findings FND-021, FND-022, FND-047, FND-019.

Regenerate probes: `python3 design/crash-dead-site/probes.py`
(23 probes, `probes.csv`). Inventory: `inventory.csv`, 9 rows:
3 crash shapes, 4 dead/shadowed sites, 2 qualifications.

## Headline

Crashes are the defect class: a malformed-but-encodable entry must
refuse with a code, never raise KeyError out of replay. Three shapes,
all absent-role: absent `o` in `in` instant (all four frame/class
cubes c0/c32/c64/c96; begin/sample accepted), auth settle of pending
`to` missing `m` (balance guard reads target quantity before the 704
unit site), pending `to` with `m` but no `k` (reserved effect needs
unit). Recommendation uniform: refuse 704 before guards/effects,
signature-required roles enforced at posting/establishing shapes,
pending creation otherwise permissive. Vectors listed per row.

Dead/shadowed sites are not defects by themselves. 403 second site,
`_effective` truncation and kernel 710 are defence-in-depth: keep and
document, they guard policy/limit/wire-bypass changes. 704 undo-`is`
nothing-to-withdraw is different: registry key set to None, never
deleted, so re-withdraw is accepted; owner decides withdraw
idempotence — fix registry to delete key (704 reachable) or remove
site and affirm idempotent withdraw.

Qualifications 200 and 400 are teaching items: 200 is seed mismatch
(replay gate, equal wrong seeds pass direct Kernel), 400 verdict
needs pack ref while unknown register is WireError with no verdict.
Document wire/kernel boundary; do not claim verdict coverage there.

## Disposition batches for amendment session

A1 crashes to 704 plus vectors. A2 undo-is idempotence choice.
A3 keep-and-document defence sites. A4 teach 200/400 qualifications.
Each batch reversible, spec sections 13.5-13.8 refusal behaviour.

Standing: proposal, nothing adopted, no spec/kernel change.
