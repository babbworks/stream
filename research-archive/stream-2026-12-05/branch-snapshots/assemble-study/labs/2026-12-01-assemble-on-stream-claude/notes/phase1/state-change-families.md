# Assemble's state changes: the set, as read

Phase 1 of the Assemble study. Everything here comes from the merged `catalogue.csv` (932 rows) and `read-log.csv` (380 rows), made from `babbworks/assemble` at `0de5399`. Phase 2 has not started: nothing has been encoded as Stream entries.

## What was read, and how far to trust it

| Check | Result |
|---|---|
| Files assigned and logged | 380 of 380; 342 read in full, 38 skimmed (hash lists, duplicated generated files, two 66-row role tables, one SVG) with the reason in `read-log.csv` |
| Source references in the catalogue | 1,764 of 1,764 resolve to a real file |
| Random sample of 60 rows | 59 have their wording supported by the cited files; the one miss is a `.gitignore` row my path pattern cannot match |
| Repeats across batches | 85 rows sit in near-identical pairs or groups. Wider overlap exists because the same lifecycle is described by several services; the true number of distinct changes needs a hand pass and is **not** known yet. Treat 932 as an upper bound |
| Not covered | The repositories behind the imports (the tracker `plans/27-tracker/`, the services' code). Status comes only from what the Assemble files say |

Status in the files: 478 implemented (the files' own claim, often "local and unqualified"), 231 proposed, 116 stated, 107 designed.
Volume class: 587 per item, 163 once, 102 per attempt, 37 continuous, 25 per day, 18 other.

Rows by service (after merging the files' spelling variants; Preparation and Dispatch rows are filed under MAKE): MAKE 310, WORK 96, Assemble-meta 84, ABC 75, Operations 55, Workwarrior 48, Autos 46, Publish 43, Foundation 40, Join 36, Review 34, Sitesical 16, Reader 14, Mach 11; and 24 rows across 12 small services (News Researcher 5, Stream 4, Spatial Work 3, Records 2, Regional News 2, Service Data 2, Sector Research 1, Operator Index 1, Operator 1, Issues 1, Repos 1, ZAKO 1).

## The families

Grouping is mine, from reading all 932 rows. Counts are rough: a keyword pass sorts about 78% of rows and the rest need a hand pass. They show proportion, not exact numbers.

| # | Family | What happens | Examples | Roughly |
|---|---|---|---|---|
| 1 | Capture | An intention, request or original text is received exactly as submitted | capture an intention with its context; submit a Bundle Request (BR); capture a draft question with immutable text | 25 |
| 2 | Define, propose, revise | A versioned thing is created or changed under an expected revision | propose a contract revision; compose a Preparation Bundle; revise a task; mint a record; create a profile | 100 |
| 3 | Review and decide | A named decision on an exact thing: accept, rework, reject, defer | decide a digest; accept a Join proposal; decide a record (A, E, R, D, F, H, X, N) with reason code and basis; bulk-approve with a standing rule | 130 |
| 4 | Authorise, delegate, gate | Authority is granted, used or withdrawn | issue a mandate to a UID; approve a Mach before-run gate; grant use of a question bank; two-person rule | 20 |
| 5 | Freeze, plan, dispatch, assign | Inputs are fixed and work is bound to an executor | freeze a Dispatch; route to a machine; plan an operation as an immutable plan; lease the native writer | 85 |
| 6 | Execute, attempt, observe | Work runs and is measured | start an attempt, heartbeat, finish with one of six outcomes; fetch, retry and cache events; reserve and spend budget; seal a harness report | 95 |
| 7 | Return, verify, validate | Results come back and are checked | receive a return and issue an arrival receipt; register a digest; record a validation result | 30 |
| 8 | Integrate, stage, promote | A reviewed change is applied to shared state in steps | prepare and approve a Join; stage an isolated bay; promote; roll back the latest promotion; cut the store over; map draft ids to real ids | 70 |
| 9 | Publish and deliver | An output is built, released and sent, as separate acts | build a draft edition; approve release; send or deploy and record a delivery receipt; open, adjust and close a Bay and issue package | 35 |
| 10 | External effect and handoff | A change reaches another system or store | provider attempt and receipt; outbox sweep and acknowledgement; retry after a lost acknowledgement; sync with GitHub or Linear | 45 |
| 11 | Correct, supersede, retire | The past is amended without being erased | retire or supersede a record; tombstone a route alias; correct a published item; roll back; revoke a mandate | 50 |
| 12 | Install, restore, reconstruct | A system or data set is put in place or rebuilt | preview and apply a setup plan; pin and install; restore a checkpoint; rebuild a replica from a recipe; transfer ownership of a service | 70 |
| 13 | Govern and configure | Owners decide rules and structure | record an owner decision (D1 to D36); adopt a vocabulary term; adopt tracking authority; enrol a machine; assign a source module to a service | 50 |
| 14 | Derive and project | A view or report is recomputed from other records | question-bank hygiene report; change-feed entry; readiness; lens results; read-model export; projection rebuild | 20 |
| 15 | Work-loop records | Domain bookkeeping around research work | ingest gaps and close them; write a ledger row; propose a budget change; cache a page; add to a watch-list | 40 |
| 16 | Personal tooling | Workwarrior's own profile, journal, ledger and alias changes | create a profile; add a journal entry; switch AI mode; resolve a sync conflict by last write wins | 30 |

## Properties that cut across the families

Shares are of all 932 rows, from the catalogue's own fields.

| Property | Share | What it means for a log |
|---|---|---|
| Carries a hash in its identity | 31% | Many acts are bound to exact bytes; the log needs the hash, not a name |
| Binds to a revision or version | 23% | An act is only valid against one revision |
| Carries a request id, key or receipt | 17% | Replay must return the original result, not act again |
| Involves retry, replay, duplicates or an unknown outcome | 9% | "Unknown" is a real state, reconciled before a retry |
| Is a correction, supersession or retirement | 6% | The earlier record stays; the new one points back |
| Depends on a baseline or can go stale | 5% | The check has to happen at commit, atomically |
| Names one of the times I searched for (effective, observed, recorded, occurred, duration, deadline, expiry) | 35% | 12% say there is none; the rest are free text I did not match, so this is a floor |
| Names two or more different times | 7% | Occurred, observed and recorded are kept apart where they matter |
| Says authority is asserted, an OS account, or unverified | 2% by my text match; the readers flagged it more widely | The recorder is a claim, not a proof |

## Where the files disagree

- Whether the Operations source transfer to WORK is complete: `STATE-AND-DECISIONS.md` and `HANDOFF.md` cite a receipt that the 2026-11-22 crosswalk says does not exist.
- Whether the `fetched_at` derivation is a defect (`current-handoff.md`) or fixed (`make-stream-event-map.md`).
- The geocode cache, entity watch-lists and run-folder pruning are "built" in `glossary.md` and "not started" in the tracker.
- `research-dissolution.json` records 42 matches, 105 mismatches and 9 missing: the transfer verification did not come out clean.
- The validator's results are not stored anywhere in the repository.

## Five that strain a log the most

Raised independently by several readers:

1. **Hash-bound approvals that go stale** (Join approval, digest and per-record decisions, contract adoption): valid for exact bytes and a baseline, voided when either changes.
2. **Two-store handoffs** (Operations to Tasktivity, ABC to Workwarrior, provider effects): the change can land and its acknowledgement be lost.
3. **Promotion as one atomic change over several stores** (database, exports, git), with rollback only of the latest and draft ids rewritten to real ids afterwards.
4. **Several times per event** (occurred, collector-observed, recorded, monotonic offset), with duplicates and torn tail lines kept, not dropped.
5. **Branch-like state** (a staged bay, an alternative arrangement) that is not a single stream of events.
