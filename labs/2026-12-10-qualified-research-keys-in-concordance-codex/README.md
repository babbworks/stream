# Qualified research keys in concordance

## Question

Can a research crosswalk preserve its local row keys while the concordance keeps globally defined short IDs unique?

## What was done

Tested explicit qualified-only keys for the organization research workbook and the test-results Criteria tree. Existing local labels remain unchanged; each is indexed by workbook, sheet and local key without creating a colliding global short ID. The scope declaration names the source explicitly and fails if it is missing. `design/tests/test_concordance_scoped.py` checks separation from global IDs, duplicate global and local IDs, missing workbooks and sheets, grouped trace steps, and preservation of global IDs in other sheets. The latest lab run is `20261210T211003370206Z`.

The final organization-lane integration check over the actual workbooks reported 2,397 elements, zero errors and zero warnings. The change affects the concordance tool and research indexing, not the v0.1c kernel or d-088's rule that globally defined new short IDs must be unique. Fully qualified IDs are required when referring to scoped rows.

## What was learned

The first real-register check found that trace IDs intentionally repeat across steps and that the existing spec register also uses grouped rows. The initial scoped prototype's blanket duplicate handling rejected those conventions; the revised scope accepts distinct positive-integer steps for one trace, flags repeated steps and preserves existing handling of unscoped registers. The original d-088 collision result was 21 errors. A missing scope file or mismatched source must not silently imply that an omitted research workbook was checked.

## Landing note (2026-12-12)

Preserved from `research/stream-organization-unfolding` in the organization/logic package landing. The organization workbook labels were meanwhile renamed to OU-Q/OU-F forms on main; scoped qualified-only indexing now applies to those labels and the test-results Criteria tree. Preservation is not adoption of any spec change; d-088 remains the governing rule for global short ids.
