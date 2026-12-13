# Legal() terminal-sample fix, axes and roles, deferred O S F consequences, phase pairings one by one, end-state candidate and refusal map

Research guidance, never normative; registration is not adoption and nothing here is adopted. v0.1c is evidence, not oracle. Divergences are
classed **declared** (a register row), **undeclared**, or **v0.1c bug candidate** (v0.1c contradicts the alpha text and no row covers it); a
candidate is a question for the owner, not a verdict. Every number comes from `files/experiments/legal-sample-axes/legal-sample-axes-results.json`
and `refusal-to-clause.csv`, written by `report.py` and recorded through `record.py lab test`; the 14 tests of `test_legal_sample_axes.py`
pass (recorded). The scripts find the kernel by a path relative to `experiments/`, so they run from the repository root in the lab's working
folder, not from the saved copy.

## Read status (honest)

Read: `design/sessions/2026-12-13-in-rule-c-adopted.md` (lines 1 to 60); the decision paragraph of gen-spec-1 (lines 95 to 112, not the whole spec); the
d-094 to d-110 rows of the decisions table (d-111 only through its commit message); the PR #117 lab and its code; alpha 8.3 rules 4 and 5 and the end of rule 3
(lines 706 to 716, not the whole of section 8). Read after rebasing on main (they merged while this lab ran): the init sketch README and `stream.c` (`design/init-sketch/`, PR #118), the d-112 row (auto-acceptance, PR #120). **Not read:**
the init sketch's page images and `stream-init-sketch.c`; `design/sessions/2026-12-13-auto-accept-grant.md`; the fuse decisions C006 to C044 and C040 (only the FND-122 row
that records them was seen); PR #103 (open, not merged); the statement tracker. The five items do not depend on them; the sketch and d-112 are compared in sections 3 and 5.

## 1. Legal() fixed for a sample reading of a terminal item

Alpha 8.3 rule 5: sample readings may cite terminal items with no transition. In this lab's `legal_core.py` the fix is the default
(`SAMPLE_ON_TERMINAL = True`; false reproduces the earlier labs). Probe buckets over the 3,192 phase-pairing candidates:

| bucket | fix off (earlier labs) | fix on, register as it is | fix on, with proposed row 8.3-r5b |
|---|---|---|---|
| declared break | **822** | **774** | 774 |
| same | 1,984 | 2,000 | 2,000 |
| undeclared divergence | 0 | **32** | 0 |
| proposed declared relaxation (row not adopted) | 0 | 0 | 32 |
| declared relaxation / other clause / not modelled | 60 / 118 / 208 | 60 / 118 / 208 | 60 / 118 / 208 |

The 52 vectors and the corpora do not move. The 32 are one shape: `terminal_candidate`, a sample citing a closed item, which v0.1c refuses 602
and Legal() now allows. **v0.1c refuses a reading alpha allows**, and also accepts the same reading in 48 other probe shapes, so the register's rule-5
row (v0.1c "accepted") is incomplete. Proposed row **8.3-r5b** (`notes/proposed-register-rows.csv`) would declare them; it is a proposal only.

**Effect-level audit.** Instead of comparing verdicts, each accepted sample is compared on the EFFECT section of the end-state candidate (section
5; the log's own new live reading is history, so it does not count). Of 472 distinct accepted samples across the vectors, probes and corpora:

| outcome | entries |
|---|---|
| effect unchanged | 218 |
| changed; declared (Legal() refuses: rule 3 D=1 sample 110, rule 6 retire link 64) | 174 |
| changed; not modelled (move records in the sample phase) | 30 |
| **changed; v0.1c bug candidate** (Legal() allows the reading, v0.1c changes state) | **50** |

The 50: a sample (M=0, D=0) citing a pending item (17) or a pending in-progress item (32) marks the cited item **settled** (`pending live` becomes
`pending settled`), and 1 sample consumed a grant use. This is alpha 8.3 rule 4 ("a sample citation of a begin or pending item is a reading and changes
nothing") and FND-092, FND-024 seen from the state side; proposed row **8.3-r4b**. The earlier classification counted all 50 as agreement.

## 2. Axes, order and roles

- **Order is a label.** The construction is rebuilt under all 720 axis orders; the label-free content is identical in every one.
- **Roles are read off the laws that mention each axis** (`laws that mention each axis` in the results): LM1 splits the six into three stem axes (F S R)
  and three correction axes (M O D); d-040 makes F `src present`; subject class and the one-place rule make S; owner derivation makes O; the
  four relation effects make R; the phase laws mention M and D.
- **The list itself is a stipulation, and I did not prove it minimal.** The attempted proof: give each of the 96 live positions (128 minus the 32
  dead M=1 D=1 ones) a behavioural signature (verdict, which effect partitions change, the item created); if more than 2^k signatures exist, more than k bits
  are needed. The result is the opposite of what the proof needs:

| resolution | distinct behaviours C | bits C needs | merges if the axis is forgotten: F / S / M / O / D / R1 / R0 |
|---|---|---|---|
| a single act | 17 | 5 | 18 / **0** / 32 / 20 / 26 / 32 / 34 |
| the act, its undo or settlement, and a repeated placement | 30 | 5 | 24 / **2** / 32 / 44 / 32 / 36 / 38 |

At these resolutions behaviour needs 5 bits, not the 7 the axes use. Every axis is needed by SOME behaviour (no ablation is zero except S at one act), S is
distinguished only across two acts, and the two spare bits' justification is the deferred consequences of section 3, the in-rule C consent states and
the Reader, none of which this battery sees. So the honest statement is: **order a label (proved), roles from laws (shown), the list a stipulation
consistent with, but not forced by, the behaviour tested; minimality not achieved.**

## 3. Beyond the act

**O at settlement.** For the 16 pending pairs (F, S, relation) with P making the pending item and P settling it: O earns at settlement for `is` (enacted,
2 pairs) and `to` (all 4): **6 of 16** (twins: accepted / refused 705 without a grant / accepted with one). `in` and `may` and reported `is` show nothing.
(A first run had the root make the O=1 pending item; every O=1 settlement was refused 601 on actor identity, which says nothing about O; corrected.)
Together with the act level (20 of 48): O's consequences are real for `is`, `to`, undo and, under C, `in`.

**In-rule C** (the in-rule lab's 36-situation matrix, re-run): C is tighter than v0.1c in 8 situations and never looser; its O twins differ in
**8 of 12** pairs where A (v0.1c) has 0 of 12 and B 12 of 12; C1 equals C.

**F beyond the act** (stored and checked kept, d-111): forged or lost-src entries are refused by the stored check (500, 701) where derived or dropped F
accepts them; a lost-src reported grant becomes live enacted authority under the derived variants. See FND-115.

**S beyond the act:** a second placement of the same subject in another boundary is refused 702 for a resource (S=1) in both frames and accepted for a
record (S=0): S's consequence is across two acts.

**Auto-acceptance, as ordinary grants** (not adopted as a mechanism; this measures what a `may` grant over the member does on the C kernel):
| scenario | result |
|---|---|
| boundary owner admits a foreign member, no consent | A (v0.1c) accepts; **C refuses 705** |
| grant with uses=1 | first admission accepted, second refused 705 |
| completed admission, then the grant is revoked | the admission **stands** (member's boundaries 2 before, 2 after); the next admission is refused 705 |
| pending admission, grant names only the pending cell | request accepted, **settlement refused 705**: the grant must name the settling cell too |
| grant names both cells, no revoke | request and settlement accepted |
| grant names both, revoked between request and settlement | request accepted, **settlement refused 705**: a pending admission loses consent |

So ordinary grants already give: bounded uses, a standing consent that removes the per-act prompt, revocation that leaves completed admissions and removes
pending ones. **This matches d-112** (decided after this lab started: either side may pre-consent by a scoped, revocable auto-acceptance grant; "revocation kills
pending consent, completed admissions stand"): the revocation semantics d-112 asks for are what the existing grant machinery already does on the C kernel, provided the grant
names both the pending and the settling cell. What d-112 adds and ordinary grants cannot express: **counterparty and kind scope**, request expiry, rate limits, and the
Reader's provenance label naming the grant (d-112 lists actions, counterparty, kind, boundary, limit, uses, validity; the existing grant has holder, over, act cells, uses,
validity). Validity windows exist (alpha 6.4) and were not exercised. d-112 records "implementation/test pending": this is a measurement of the baseline, not the mechanism.

## 4. The 37 of 48 phase coordinates, one by one

Every probe candidate has a coordinate (phase, M, D, reference). 3,048 of 3,192 carry one; 144 compound probes are refused at the wire (125) first.
- **Unadmitted combinations:** 37. 29 are used by at least one probe (1,640 probes in all); 8 are never probed (all D=1 with a retire link).
  Legal() refuses 1,484 of the 1,640; v0.1c accepts 556 that Legal() refuses (breaks by coordinate).
- **Admitted combinations:** on every one of the 1,056 probes the (state, event) of the derived relation and Legal() agree: **0 disagreements**.
- **Where Legal() was looser than the laws: 124 probes on 5 coordinates**, all hidden as "same" or "declared relaxation": sample with M=1 (64: a sample takes
  no reserve), a begin-phase settlement of a pending item (16: alpha rule 2), a begin-phase undo of an establishment (16) and an end of a pending reversal
  interval (28), the last two because the eight laws omit the reversal interval (stage-1 stipulation P4). With the laws as a Legal() check
  (`STRICT_COORDINATES`), Legal() allows none of the 1,640, and the probe buckets become same 1,936 / undeclared 128 / declared break 774 / declared relaxation 32
  (the 28 `end M1 D1` relaxations become agreement); the corpora move 96 entries from same to undeclared.

## 5. Canonical end-state candidate 2 and the refusal-to-clause map

**Candidate `stream-end-state/2`** (`end_state_v2.py`; a test artefact, not a wire format): the end state of /1 split into **history**, which only grows (items'
identity, grants' identity, evidence used, policy, identities), and **effect**, which moves up and down (balances, reserves, membership, properties, the
clock, the state of non-live items, grants' liveness, uses and limits), with digests for each, for the verdicts, and for all three. Rationale: the
monotonicity catalogue (FND-116) and the effect audit above, which cannot be done against one digest that also changes when the log gains the reading. An item
is listed in the effect only when not live, so a new live item changes no effect. All 52 vector kernels split without loss and deterministically.

**Refusal-to-clause map** (`refusal-to-clause.csv`): 40 codes, static (kernel source and the v0.1c table) and observed. **16 MAPPED** to one clause (500 address;
501, 701, 704 roles; 600, 602 phase; 702 conservation; 705, 706, 707, 709 authority; 210, 403 authority; 400, 611, 412), **4 SPLIT** (601 and 603 across phase and stratum,
610, 703), **9 UNCOVERED** (Legal() never judges 102, 200, 203, 211, 212, 213, 401, 708, 715) and **11 UNOBSERVED** (the wire codes 110 and 120 to 128, and 710). The
last two groups are where d-094 (every illegal shape refused with a typed code) cannot yet be checked by Legal().

**Against the init sketch** (`design/init-sketch/stream.c`, `legal()`: 500 address, 704 roles, 603 phase, 705 authority, 601 stratum, 703 conservation, 707 amend, one code per clause in
Legal()'s order). Share of v0.1c's observed refusals of each code that Legal() puts on the sketch's clause:

| code | sketch clause | observed refusals | on the sketch's clause |
|---|---|---|---|
| 500 | address | 153 | 153 of 153 |
| 704 | roles | 6 | 3 of 3 judged |
| 705 | authority | 54 | 49 of 49 judged |
| 707 | authority (amend) | 7 | 7 of 7 |
| 603 | phase | 565 | 339 of 439 (77%; 96 are stratum, 4 conservation) |
| 601 | stratum | 626 | 295 of 625 (**47%**; 328 are phase) |
| 703 | conservation | 21 | 7 of 18 (**39%**; 10 are phase) |

The sketch's one-code-per-clause table holds for four codes and fails for the three that v0.1c shares across clauses. Part of that is check order (Legal() names the clause
that decided; v0.1c's order differs, FND history "same verdict, other clause"), so this is a statement about how v0.1c uses the codes, not an error of the sketch; typed refusals per clause (d-094) would
need 601, 603 and 703 split, or a clause field beside the code.

## Findings registered

FND-126 to FND-130 in `design/registers/findings.csv`. Proposed register rows: `notes/proposed-register-rows.csv`.

## Failed attempts and corrections

- The first effect audit reported 263 bug candidates: every accepted sample adds a live reading to the item list. The candidate was changed so that live items
  are the default and are not listed, which removed the artefact (and is a design point of the candidate).
- The first strict-coordinates check ran before the existing refusals and relabelled declared breaks as undeclared; it now runs only on what Legal() would otherwise allow.
- The minimality proof did not work (17 and 30 behaviours, not above 64); reported as such.
- The first O-at-settlement run used the root as the maker (all refused 601); corrected so P makes and settles.
- A hypothesis that the 49 settling samples were pending samples was wrong: all 50 are M=0.

## Limits

- The behaviour battery is coarse (one act, one follow-up, one repeat); it cannot see deferred consequences, so 5 bits is a lower bound at this resolution, not the true need.
- The eight phase laws and four generator laws are stipulations; the reversal interval is not modelled.
- The init sketch comparison covers only the seven codes its `legal()` uses.
- Auto-acceptance is measured only on ordinary `may` grants on the patched C kernel, with committed set-up entries accepted by the unchanged kernel; `in` settlement under C was not measured (a pending request is itself refused without consent).
- The strict-coordinates corpora result (96 entries) is not broken down by kind. The refusal map's observed column covers only entries the harnesses replayed; wire codes are not.
- Not checked: PR #103, the fuse decisions, the init sketch.
