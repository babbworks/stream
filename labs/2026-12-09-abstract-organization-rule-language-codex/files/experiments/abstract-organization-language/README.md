# Abstract organization language probe

This lab applies one small rule profile to two different input systems. The profile does not name departments, teams, or people in its evaluator. It receives predicates and identity values as data, derives transitive dependencies, checks every declared capability requirement, and enumerates assignments under capacity and incompatibility constraints.

The microgrid and digital archive examples share the same rule logic but produce different eligible contributors and plans. Derived results include rule/premise traces. A prefix replay shows how a later retirement changes the current projection while leaving the earlier prefix inspectable. A three-valued capability assessment distinguishes supported, blocked, unknown, and contested.

`probe.py` is a deliberately small Python reference for the experiment. It is not STREAM v0.1c syntax or kernel behavior. Its completeness and authority inputs are profile assumptions. In particular, `allowed` is supplied data rather than a kernel-validated live grant.

`compare_clingo.py` encodes the complete-input logic and arrangement constraints in clingo Answer Set Programming. It compares eligibility, dependency closure, all feasible arrangements, and an unsatisfiable capacity case against the Python evaluator. The recorded cross-check used clingo 5.8.3.

`stage_entry.py` takes one blocked assignment and appends two synthetic STREAM facts to a copy of K-B01: first as a sourced observation (`c=66`), then as an authoritative `is` record (`c=2`). It shows both the profile result and v0.1c kernel verdicts, then renders the new lines with the current Reader. The log is synthetic and exists only inside this experiment.

`structure-inventory.md` compares the mathematical coordinate model, the older generative interpretation, and the current v0.1c kernel contracts. It catalogs candidate organization patterns by what the kernel directly supplies versus what a profile or inference layer must add. Its central caution is that a shared 7-bit address does not make the older frame/sign/fact/self interpretation identical to v0.1c's reported/resource/pending/owner-relative checks.

Run the first four checks with:

```sh
python3 experiments/abstract-organization-language/probe.py
```

Run the independent solver comparison after installing clingo in a local virtual environment:

```sh
python3 -m venv .venv-clingo
.venv-clingo/bin/python -m pip install clingo==5.8.3
.venv-clingo/bin/python experiments/abstract-organization-language/compare_clingo.py
```

The .venv-clingo directory is local and excluded through this worktree's Git info exclude; it is not part of the experiment files.

## Staging boundary observed

The profile marks `jo → frame` blocked because `jo` lacks `fabrication` and `safety`. The v0.1c kernel accepts the reported observation and the authoritative property write when recorded by the root. It stores the subject/property pair in its observed and authoritative registries, respectively. The kernel validates STREAM form, record authority, and its defined state effects; it does not evaluate the profile's capability rules. Thus an accepted authoritative record is not a profile approval.

The Reader correctly shows the two entries as `JOURNAL` and `CREATE`, with their source/reason/model metadata. Its value cell renders the nested typed reference as escaped JSON (`{"ref": ...}`) instead of the label `actor:jo`. **Proposed Reader improvement:** recursively render typed values and resolve an inner identity reference through the active label pack, while preserving its type and an inspectable raw form. This is a concrete Reader issue exposed by the experiment, not an approved design decision.

The experiment was recorded as run `20261209T150724838903Z` (pass). Earlier failed recorded attempts are retained: `20261209T150306708613Z` showed decoded wire entries cannot be re-encoded as logical entries; `20261209T150447014606Z` and `20261209T150502647111Z` exposed incorrect synthetic genesis assumptions and register counts; `20261209T150555713437Z` exposed the typed-value encoding shape; `20261209T150621488635Z` exposed register references from the standalone segment encoder; `20261209T150634563414Z` showed that a locally constructed genesis did not satisfy the kernel's GENESIS rule. The final fixture instead preserves K-B01 bytes and appends a separately sealed segment with explicit Register references.

## Limits found

The profile assumes complete input facts while producing ordinary eligible/ineligible results; incomplete scope is handled by a separate three-valued reading. The arrangement enumerator is exponential in the number of task choices. It does not optimize preferences, verify real evidence, authenticate actors, or call STREAM's kernel. The current v0.1c Reader has no rule-profile or scenario-planning interface. See `views.md` for proposed Reader interactions and the required boundary with log entries.

## Two-root unanimity experiment

`two_root_unanimity.py` replays the actual KR01 two-root vector through the native v0.1c bytes-in kernel. In its second entry, the auditor root grants Alice `record` on the log. GENESIS and the grant are accepted; the native end state contains the expected grant. A separate synthetic 2-of-2 profile evaluates the same named action against five supplied sets of approval claims. It reports unsupported for no approvals, auditor-only, duplicate auditor approvals, or an owner approval of a different action; it reports supported when both roots approve that action. The kernel log is identical in every profile case.

Recorded run `20261209T211945316817Z` passed. Its native log SHA-256 is `fdf375d71a0a30f8f57fd92e0b3dbb0be908bbd3845bad5b74ffc8abc3720a21`. The approvals are assumed authentic and complete synthetic inputs; they are not recorded STREAM votes, signatures, provenance, or a kernel guard. Thus the run demonstrates an actual kernel acceptance alongside the output of an independent toy rule, not an implemented approval or enforcement mechanism. It does not show the same result for every root action or establish that any real-world commitment occurred. See `authority-seeds-first-unfolding.md` for the broader seed comparison and research questions.

## One concern across two seeds

`one-concern-comparison.md` compares founder-centered and separate-undertaking sole-owner cases with two-root and collective-principal partnership candidates, preserving recovery root A as an option. `concern_authority_probe.py` uses KU01 to test four independent native-kernel logs. Non-root Alice needs a target grant and is refused above its 50 EUR limit; a second root transfers from the owner-created internal book without a target-specific grant. Run `20261209T230507973887Z` passed. This concerns kernel authority and internal balances, not privacy, external-bank control, governance approval, or all possible actions.

## Executable unfolding explorer

`unfolding_explorer.py` reads `unfolding-scenarios.json`, selects and minimally varies existing vector lines, invokes the existing writer and native v0.1c kernel, and compares every entry verdict and specified final balances with explicit expected outcomes. It reports kernel refusal reasons, warnings, source vector and, in JSON mode, exact input entries and log hash. It does not add rules to the kernel, authenticate identities, generate arbitrary configurations, or prove uniqueness or completeness. The named cases are independent logs; no automatic cross-log mirroring or persistent data is created.

```sh
python3 experiments/abstract-organization-language/unfolding_explorer.py
python3 experiments/abstract-organization-language/unfolding_explorer.py --case FLOW-01 --json
```

Recorded run `20261210T004645591933Z` passed all 8 scenarios. The tested non-root needs a grant over the book, a bounded 50 EUR grant permits 40 but not 60, and a second root can act without that specific grant. A narrowed parent grant clips the tested delegated grant. The delegated-area example accepts a root action with warning 950; this is the policy and fixture tested, not a general veto. A resource placement into a second location is refused 702; that does not imply principals cannot have several memberships. A `to` transfer from 500 to a second book moves 120, yielding 380 and 120; it is not an automatic mirror or independent copy. The comparison of two Reader views and independently owned mirror books remains untested, as do collective-principal ownership, policy enforcement, signatures and actual organizational adoption.
