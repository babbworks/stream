# MAKE store promotion as a Genero / Stream composition

## Source boundary

This probe invokes MAKE source commit
`f670eb493f848a8aa4b121b7f294b97a4cc2cc9c` using only disposable fixtures.
The synthetic Join follows MAKE's native `pipeline` lifecycle to an accepted
Join and digest. `assembly.promote.build_plan` then derives a separate
store-specific plan from that accepted Join and the rehearsal store. The
candidate c10/c12/c80 records bind the review claim, authority grant, and
possible promotion to the exact native plan hash.

`assembly.promote.apply_plan` is the native effect boundary. It requires a
rehearsal or live store, an unblocked plan, the exact approved plan hash, and
`verified=True` from its caller. Under a lock it backs up the store, commits
the promoted rows and their `_promotions`, `_idmap`, `_origin`, and `_history`
records, then exports and commits the git snapshot. The test verifies the
persisted promotion row names the Join, Digest, Dispatch, proposal hash, plan
hash, reviewer, export status, and resulting commit.

There is a source/document discrepancy at this boundary: `assembly/promote.py`
now refuses `apply_plan` unless its caller supplies `verified=True` for an
enrolled local reviewer principal, while `docs/store.md` still says a typed
reviewer name is recorded as unverified and describes that gate as not built.
The probe follows executable source behavior and leaves the MAKE documentation
untouched.

The executable CLI path is `assembly/store.py` calling
`assembly.identity.resolve(a.reviewer)` before `apply_plan`. `identity.resolve`
loads the configured native connections and asks `review_requests.enrolled` to
match the local account's full principal (`unix:<host>:<uid>:<username>`) to
the reviewer allowlist. A missing or mismatched claim returns `verified=False`,
which promotion refuses. The value persisted in `_promotions.approved_by` is
the account name, with a separate `approved_verified` flag. The `c10` in this
probe is therefore only a candidate Stream claim for the exact plan; MAKE does
not persist a separate plan-approval record before applying. Its real approval
is the enrolled local invocation of `store promote --apply --plan-sha256`.
The test's full `principal:unix:fixture-host:1001:fixture-owner` value is
synthetic. It demonstrates a possible exact identifier mapping, but does not
prove that a production Stream principal is enrolled as that OS account.

This promotion path reads MAKE's native record root and store. It does not
consume the isolated bay written by `services.join.integration.stage`; the
stage receipt explicitly leaves owner merge and publication separate. These
are distinct effects and must have distinct authority, records, recovery, and
receipts in Genero compositions. A successful stage observation cannot imply
store promotion.

## Candidate record composition

The synthetic sequence maps the exact proposal and plan into the 128 table:

| Position | Test role | Nature |
| --- | --- | --- |
| c2 | service-owned proposal fact, with exact proposal SHA-256 | `frame/sign/fact/self/is/into` |
| c10 | reviewer claim carrying the promotion plan SHA-256 and citing the proposal fact | `frame/sign/fact/other/is/into` |
| c12 | root-attributed grant of action 80 to the store service at the rehearsal store | `frame/sign/fact/other/may/into` |
| c80 | possible promotion for the exact store and plan hash, under c12 | `world/sign/possible/self/in/into` |
| c64 | post-effect observation carrying a hash derived from the persisted promotion row and commit, realizing c80 | `world/sign/fact/self/in/into` |

Every nature string is checked against `positions-128.csv`. c80 XOR c64 is
16, so only M changes. The Stream Reader settles c80 and includes c64 in its
observed (`obs`) membership. The Reader's authoritative (`auth`) membership
remains empty. The actual SQLite store and its git commit are authoritative in
the MAKE implementation; this c64 is a receipt-backed observation, not a
claim that Stream has become that store's authority.

The negative probe changes only the candidate c80 plan hash. The generic
Reader accepts that structurally valid possible record, but the candidate Pack
guard rejects it before calling the promotion API. This is the concrete
boundary: generic record validity does not prove that a record refers to the
same native plan.

## Evidence and limits

`traces/store_promotion_stream_contract_test.py` drives MAKE's real native
Join/release and store plan/apply code, using a minimal synthetic seed, a
disposable rehearsal store, synthetic Dispatch/Digest/Join records, and a
temporary Stream log. Its result is
`traces/store-promotion-stream-contract-001.json`; recovery and replay passing
run: `20261204T072341423496Z`. The probe invokes MAKE's actual
`store.command` handler and `identity.resolve`; only the connections provider
and enrolled-principal lookup are patched to return a synthetic principal.
The matching exact account claim applies the plan; a mismatched claim reaches
the real `apply_plan` gate as unverified, is refused, and leaves zero promotion
rows. Earlier failed runs are retained in lab evidence;
they exposed a harness error formatting numeric Reader codes, an incorrect
proposal-hash lookup, the Reader's exact same-slot continuation requirement,
missing reviewer authority over the cited Join, and a c12 fixture whose actor
made O=self (c4) instead of the intended O=other (c12). The fixture now uses
the native proposal SHA from the Join profile, grants the synthetic reviewer
over that Join, and records the c12 for the root actor that grants action 80
to the store service. Final checks assert the full nature strings and verify
that a generic-Reader-valid changed plan hash is refused by the Pack guard.

The recovery extension interrupts execution after the SQLite promotion commit
but before export/Git completion. This leaves the promotion applied with
`export_state=pending`, while c80 is still a live pending-kind record and no
c64 exists. The native `store sync --apply` recovers the export and commit;
c80 remains open until the post-effect c64 is captured. A second sync reports
no pending work, makes no changes, and leaves HEAD unchanged. This verifies the
effect and Stream observation as separate lifecycle steps; c64 is not an
implicit consequence of sync.

The final test runs the actual `identity.resolve` logic and store command
handler with a patched synthetic connections/enrollment provider; it does not
read real machine configuration or exercise the real allowlist contents. It
checks a candidate mapping from the Stream principal to the same full
synthetic native principal. This is stronger than passing `verified=True`
directly, but still is not a production identity bridge. The candidate
receipt hash is deterministically derived from the persisted promotion row and
commit because this API returns no separate receipt file. A deployed Genero
Pack/adapter must bind the Stream principal to a genuinely enrolled local
principal, define a durable canonical promotion receipt, handle retry and
recovery, and preserve the store's existing authorization decisions.
