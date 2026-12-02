# Remote updates checked — 2026-12-02

## Stream

- Fetched `origin/main` at `0a26d6c25a8579cb57e16969f0564df8c49bc1f6`. It includes reader r3 from Round 14, with F3 anchors-only time and F4 `acknowledges` (decisions d-020 and d-021). The reader register reports 27/27 conformance vectors and 46 tests. The acknowledgement is an `is` entry carrying `ev.acknowledges`; it posts no quantity, applies to a live entry for a party, is recorded once, and refuses a duplicate with 611.
- The new r3 behavior is relevant to P1: the mapping can now be exercised in the current main reader. This does not implement Publish delivery or settle its effect/receipt contract.
- Muse's `75e6147` on `origin/docs/bundy-round14-reader-time` is not merged into main. It is a preliminary cross-lens Reader-demand analysis for quantities and time series. Its useful follow-up questions for a future read-index study include preserving typed units, event/authority time, provenance, exact input prefixes, sparse missingness, and the parameters/version of derived views. It does not alter the six Assemble composition confirmations or choose a log topology.

## Assemble

- Fetched `origin/main` at `6582fd69feef1a34c4e24304f3351fd014e69d3b` and `origin/study/stream-reader` at `0de5399`. The main commit records the private publication and marks ASM-001 complete; it does not change the imported source files. The study branch contains that main commit plus the existing Stream analysis. No newer Assemble source import was present.
- The refreshed `tracking/tasks.csv` makes the follow-on scope concrete: ASM-002 semantic/service-contract reconciliation; ASM-003 shared/grouped topology with causal cuts and failure cases; ASM-004 an owner decision about derived index versus coordination journal versus authoritative ledger; ASM-005 Reader/View Pack with Sitesical; ASM-006 versioned adapter and Autos boundary; ASM-007 additional-source completeness. ASM-002 and ASM-005 are in progress; ASM-003/004/006/007 are open. These tasks remain separately tracked in the Assemble repository.

## P1 check against r3

`experiments/assemble-map/traces/r3_publish_ack_test.py` extracts `reader/python` from the fetched Stream `origin/main` commit into a temporary directory and runs its 27 conformance vectors and 46 unit tests. It then appends a synthetic c64 arrival and c10 acknowledgement through `LogFile`, verifies that `acknowledges` points to the arrival's entry position, and checks that a second acknowledgement is refused with 611. Final evidence run `20261202T163939830848Z`; rendered at `experiments/assemble-map/view/publish-delivery-r3.html`.

The first run, `20261202T163507220773Z`, asserted the entry sequence number as though it were the matrix coordinate (`pos` versus `c`). The corrected run checks both independently: c64 and c10 are the coordinates; the capture and acknowledgement occupy entries #5 and #6. Neither run performs an external delivery.
