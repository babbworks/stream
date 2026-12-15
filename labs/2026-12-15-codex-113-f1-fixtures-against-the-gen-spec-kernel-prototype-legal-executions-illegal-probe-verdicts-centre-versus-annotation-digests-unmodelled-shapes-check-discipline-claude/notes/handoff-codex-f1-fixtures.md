# Handoff for the Codex lane: F1 fixtures against the gen-spec prototype

Facts for the driver to route; not instructions. Registration is not adoption.

## Facts
- PR 113's fixtures (head 249f448) cannot be submitted to the PR 128 prototype as written: the first board opening is not a shape the prototype models, and the prototype taints everything after it. Translated, 33 of 34 (S1), 8 of 9 (S2), 34 of 35 (S3) modelled entries are accepted; 20, 44 and 15 entries are unmodelled and dropped.
- The one translated entry per scenario that is not accepted is the board close (`finish` with no begin to cite).
- Centre, alpha-separate and alpha-inline give equal four digests only when the opening entries are dropped (by construction). With positions kept, separate annotation differs in history.items_identity, and in effect.item_state where any item is non-live; inline equals centre.
- No translated fixture row changes outcome or digest if any of the 14 PR 128 checks is switched off; two probe analogues do (strict pending sample; in-rule C).
- The proxy byte accounting is untouched by this lab.

## What would make the fixtures executable (facts, not a request)
- a decoded shape for a board opening and its F2 metadata, and for closing a board;
- a grant by counterparty, kind and boundary scope instead of ordinals;
- amounts on begin, sample and end events, and a funding event for the source book;
- a clock and horizon if the expiry and suspension probes are to get verdicts.

## References (in this lab, `files/experiments/f1-fixtures/`)
f1_run.py, test_f1_fixtures.py, f1-results.json; prototype modules copied from main 42eec8c.
