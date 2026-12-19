# Gen spec 2 reference conformance findings

## Question

Which reference kernel behaviors and packaged fixtures diverge from adopted gen-spec-2, and what evidence supports follow-up?

## Standing and scope

Lab proposal for review, based on Stream main ddc065509a083446414c2e104a5d0e4613fac172. The amended gen-spec-2 is adopted; this lab does not amend it or claim the reference kernel is fully conformant. Changes saved here are a candidate, not an owner decision or production release.

## What was done

- Compared adopted §1.6 clause order and §§6–7 to the reference-pack generic-act path.
- Added five pre-derived clause-order tests covering a reported instant and enacted sample after a bounded horizon, an enacted instant control, a reported end without begin and a missing-source control.
- Candidate change moves the **existing generic-act record-only exit** immediately after clause 7 and ahead of the time check. It does not change other kinds, implement a new digest encoding, or claim to solve all record-only interval handling.
- Ran six unmodified packaged reference test modules using a temporary reconstructed package. The runner excludes category and older F1/geometry modules that do not match the packaged implementation or amendment; exclusions are stated, not counted as passes.
- Added findings FND-162 through FND-165 in the lab working copy. IDs are provisional until reconciled with the current register at integration.

## Evidence and failed attempts

- Baseline run 20261219T001516217669Z: **3/5 passed, 2 failed**. The reported instant and enacted sample both refused 705 at the expired horizon; the three controls behaved as expected. The failure is retained in evidence.
- Candidate run 20261219T001549708831Z: **5/5 passed**. Both record-only cases accept without changing the effect digest; the enacted instant still refuses 705, the unmatched end refuses 603, and missing source refuses 704.
- After saving the final candidate, runs 20261219T001829896555Z and 20261219T001838486362Z repeat the targeted and reference-subset checks successfully against the saved files.
- Reference subset run 20261219T001622038665Z: **83/83 passed** across B fixes, bug fixes, v2 defects, G1–G3, phase 1 and secondary32 modules. This is a selected regression subset, not the whole conformance program.
- Before the lab, a separate exploratory reconstruction of 11 packaged test modules ran 180 methods and produced 15 failures and 5 errors. It combined the packaged kernel with the older category helper from the v3 lab and adjusted two machine-specific fixture paths. The category-bridge tests expect a newer helper not present in the pack, and some retained F1/geometry tests still expect pre-amendment reachability. Because the helper is mismatched and the run was outside the lab evidence workflow, it is **not** an authoritative full-suite verdict or a measured kernel defect count. It motivates reconciling the pack.

## What was learned

- The reference kernel's time check previously ran before its generic record-only exit, contrary to the adopted clause-7 exit. This is a measured, narrow discrepancy.
- The reference pack's category tests and helper are not a self-contained matched set, and some older tests and README text do not reflect the secondary amendment.
- The implementation's enacted-only kind set excludes reported/projected begin/end although §2.8 discusses generic secondary begin/end record-only forms. This is an **untested candidate discrepancy**, not a settled finding.
- Typed digest wording says algorithm-tagged; the reference kernel's accepted value is bare hexadecimal and a prefixed value refuses. The canonical tagged encoding needs a named specification/implementation decision before changing it.

## Next work and limits

Run clause-asserting vectors across all applicable kinds, phases and strata, and check secondary begin/end state separately. Resolve category implementation and fixture provenance, profile and digest schema, and full replay/equivalence. Run the independent second implementation and audit programme before a conformance claim. Do not silently retarget the frozen reference pack: any eventual integration must review and regenerate its manifest and evidence in the proper landing.
