# Stream research coordination and scenario index

## Question

How can the unfolding, Lean verification, scenarios and version proposals share traceable layered research?

## What was done

Recorded the owner's affirmed research method, including explicit layer transitions, stable scenario IDs, two local research lanes and serialized workbook integration. Added six scenario rows to the organization workbook and twelve scenario/claim cross-links to the test-results workbook in the primary checkout. Copied the Lean lab into that checkout without removing its source worktree. Created an L0 comparison and a local branch/worktree audit in `notes/`.

The lab's `experiments/research-coordination/check_scenario_links.py` checks scenario identifiers, references, the two relevant ODS/XLSX sheets, and the existence of the two referenced Lean evidence files. Run `20261210T204840710259Z` passed against the working primary checkout. It does not prove that a cross-reference expresses a correct semantic consequence.

## What was learned

Existing organization seeds, trace IDs and test claims had useful evidence but no common scenario IDs. The records now join those views without replacing existing IDs or treating tests as universal proofs. Root/partner authority and P-actor ownership remain distinct; the broader sole-proprietorship/partnership sufficiency idea remains an open hypothesis. All inspected Stream worktrees had changes, so no cleanup by deletion was justified. The two new local research branches start at `eb09c64` and do not yet contain the uncommitted lab work.
