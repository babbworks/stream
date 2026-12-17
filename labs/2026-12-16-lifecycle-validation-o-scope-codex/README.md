# Lifecycle validation O scope

## Question

Does independent validation support lifecycle mapping, O pinning and bounded auto-accept scope?

## What was done

Incomplete independent validation, pinned to `db10091`; lab only, nothing
adopted. PR137 scenarios and probes were run through an independent harness;
these are PR137's short synthetic scenarios, not PR113's original fixture
replay. The named coordinates in its MAP agree with Verb Table v1 names, but
this name check does not prove roles, phase, authority, or transition legality.
DC1 remains parked.

## What was learned

PR137 synthetic centre and annotation both accept S1 17/17, S2 13/13 and S3
11/11, with equal effect digests per scenario. Horizon expiry distinguishes the
modes in PR137's probe, but this depends on the laboratory policy and is not
evidence of an adopted kernel discriminator. The independent attacks in
FND-157 expose seven accepted cases including an acceptance without any offer
and unauthorised grant creation. Closure claims therefore do not establish an
authority boundary. The original fixture replay, complete 17-probe crosswalk,
phase/role mapping attacks and closure-spectrum validation remain open.

FND-158 describes a lab-only scope revision. A07's 27 combinations now expect
one fully matching acceptance and 26 refusals; two targeted tests pass. The
revision refuses unscoped standing grants during admission, changing legacy C02
and C03. Frozen replay: 71/74 pass, failures C02, C03 and A07. A07's frozen
file is intentionally not rewritten to hide the change. The correction is not
complete until explicit open vs absent scope and the in-rule C controls are
reconciled and corpora rerun. O-pinning vectors and declared-break comparison
are not yet built. No DC1 implementation was made.

### Continuation, 2026-12-17

The C02 and C03 controls now name counterparty, kind and boundary; their
exhaustion and revocation probes use the same boundary so that scope mismatch
does not mask the intended condition. A06 is likewise explicitly scoped.
Regenerated A07 expects 1 acceptance and 26 refusals; 216 generated intents
match and all 74 regenerated/frozen vectors replay. The old 71/74 run remains
above as the declared change against the earlier vectors. This is a candidate
fail-closed scope interpretation, not a standard amendment or a complete
corpus compatibility assessment.

An as-written inventory decodes the PR113 pricing proxies without inventing
roles or grants. All entries are unmodelled as complete executable acts:
centre S1/S2/S3 54/53/50, separate 59/61/54, inline 54/53/50; none are
claimed accepted or refused by a lifecycle kernel. For the fixture's F1P1
framed varint encoding, centre bytes are 1075/1299/994, separate 1145/1417/1047,
and inline 1075/1299/994; author-step proxy equals entry count. This is an
inventory, not a replay or digest discriminator. Full execution and mapping
remain open because the proxy does not encode complete decoded 128 roles and
authority.

FND-159 records the grant-over-own-book O twin: O=0 refused and O=1 accepted in
both PR128 and v0.1c. It exposes the present derivation, not a completed d-113
implementation. Named-owner refusal, reported NOTE and to/is/in controls and
the declared-break row remain open.

Recorded runs: `20261217T041732293362Z` regenerated vectors (216 intents met);
`20261217T043810154828Z` replayed 74/74; `20261217T050326021480Z` inventories
the original fixtures; `20261217T050634624466Z` runs the O twin. All exited 0.

## Check discipline (candidate, not shippable)

| Check | Statement / decision | Counterexample | Cost | Removed |
|---|---|---|---|---|
| Scoped admission requires three matching fields | d-112; lab interpretation | A07 missing counterparty/kind/boundary | up to three comparisons per grant | silent `None` wildcard in scoped match |
| Unscoped grant rejected for admission | d-112; provisional interpretation | missing whole scope | one scope/context test per grant | implicit admission wildcard; breaks C02/C03 |

## Recorded runs and limits

- `20261216T201955994350Z`: independent PR137 harness, exit 0.
- `20261216T202142476847Z`: two scope tests, exit 0.
- `20261216T201806346447Z`: 74 frozen vectors, exit 1 (71 pass).
- `20261216T201805249715Z`: isolated Python could not import lifecycle;
  fixed harness path explicitly and reran successfully.
- `20261216T202102151283Z`: mistakenly ran zero tests after writing the test
  to the wrong working directory; corrected and reran, two tests passed.
- A long baseline test was interrupted after the sources changed during its
  run; it is not evidence of either state.
