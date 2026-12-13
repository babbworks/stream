# in-act authority variants A boundary, B member, C both: verdicts, O twins, cost, attacks, inventory fix

## Question

For in acts, which authority rule (A boundary only as v0.1c, B member only, C both) diverges from v0.1c where, makes the O bit earn its place, costs what, and survives which attacks? Owner has not decided; row stays OPEN.

## What was done

Standing: lab, not kernel. Research guidance; nothing adopted. The in-act authority rule is **OPEN**:
the owner has not decided, and the register row stays OPEN. Assignment from the driver lane
(2026-12-13, main e970123). v0.1c is evidence, not oracle; variant A is v0.1c's rule only because it is
the baseline to diverge from.

The three rules for an `in` act (a member `s` placed in a boundary `o`) by a non-root actor:
**A** authority over the boundary only (what v0.1c does), **B** over the member only, **C** over both.

**How it was tested.** (1) `legal_core.py` takes the rule as a switch (`IN_VARIANT`); Legal() is judged against
unchanged v0.1c over the 52 vectors, the phase probes and the 8 probe corpora. (2) The corpora never separate
the rules, so a targeted matrix was built (`in_matrix.py`): actor P, other principal Q, root; boundary owner
x member owner x grant (none, over the boundary, over the member, over both) = 36 situations, each with the O bit
derived from who owns the member. (3) Each rule is also built as a patched copy of the v0.1c kernel
(`variant_kernel.py`, two places in `Kernel.submit`, patched in memory, the repository kernel untouched), so
every verdict comes from real kernel code, and Legal() is checked against it (they were written separately).
**Legal() agrees with its patched kernel on all 36 situations for A, B and C (108 of 108).**

## 1. Verdicts against v0.1c

Probe corpora and vectors (`variants_classify.py`, 0 observer errors in each variant):

| set | entries | same | same, other clause | declared | open | undeclared | not modelled |
|---|---|---|---|---|---|---|---|
| 52 vectors | 213 | 138 | 3 | 0 | 0 | 0 | 72 |
| phase probes | 3,192 | 1,984 | 118 | 882 | 0 | 0 | 208 |
| 8 corpora | 1,043 | 904 | 4 | 95 | 0 | 0 | 40 |

The counts are **identical for A, B and C**: no in act in any existing corpus distinguishes the rules (3 + 518 + 266
in-act authority evaluations were reached and none gave a different outcome; I did not break them down by actor). The
corpora are therefore silent on the question, which is a statement about the corpora, not agreement. The targeted matrix
(36 situations, v0.1c is the unchanged kernel):

| variant | same as v0.1c | tighter (v0.1c accepts, variant refuses) | looser (v0.1c refuses, variant accepts) |
|---|---|---|---|
| A | 36 | 0 | 0 |
| B | 20 | 8 | 8 |
| C | 28 | 8 | 0 |

C is never looser than v0.1c. B is looser and tighter at once. Every divergence of B and C carries the open tag,
not a declared or undeclared one.

## 2. Does the O bit earn its place for `in`?

O is derived (clause 1: 0 when the actor owns the member). Twins: same boundary side, member owned by the actor
(O=0) against a foreign member with no member grant (O=1); 12 twin pairs.

| variant | twin pairs whose verdict differs |
|---|---|
| A | 0 of 12 (the O bit has no consequence for `in`) |
| B | 12 of 12 |
| C | 8 of 12 (the 4 that agree are the foreign-boundary pairs, refused either way for want of boundary authority) |

So under A the O bit is idle at `in` and under B or C it carries the member check: O=0 proves the actor owns the
member (already established by clause 1), O=1 is where the check runs. For the other relations the positions
measured here (slice 2, below) already show the bit earning at the act: `to` (O=1 refused 705 without a grant,
enacted and reported) and every undo (D=1). `may` D=0 and every pending creation show no consequence at the act.

## 3. Cost

| variant | grants to place one member in each of the 9 owner pairs | owns-calls O=0 / O=1 (kernel) | new code paths |
|---|---|---|---|
| A | 6 | 3.33 / 4.33 | none; the O=1 branch repeats the boundary check |
| B | 6 | 3.00 / 3.50 | member check replaces the boundary check |
| C | 12 | 4.00 / 4.33 | both checks |
| C1 | 12 | 3.33 / 4.33 | none: the existing O=1 branch retargeted from boundary to member |

State touched: the same writes (membership) in every rule. Reads: sym[boundary].owner (A), sym[member].owner (B), both (C).
Author steps: A needs a grant whenever the boundary is foreign; B whenever the member is foreign; C needs two for a
foreign member in a foreign boundary.

**Principle against patch.** v0.1c's own code (kernel01c.py, the two blocks at lines 726 and 739) checks the boundary
twice for an O=1 in act: the O=1 branch is the subject-authority branch for `is` and `to`, and for `in` it was pointed
at the boundary, repeating the check above it. Rule C needs no new check: keep the boundary check, point the O=1
branch at the member as it already is for `is` and `to`. Patch C1 does exactly that and **gives C's verdict in 36 of 36
situations** at A's call count. Clause 1 (O derived) already removes the member check for O=0. A patch would be a third
check; C1 is a retarget, so C costs a retarget and B costs a swap.

## 4. Attack cases (native kernels, P is the actor, no grant unless stated)

| case | A | B | C |
|---|---|---|---|
| admit Q's (or the root's) member to P's own boundary | **accepted** | refused 705 | refused 705 |
| place P's own member in Q's (or the root's) boundary | refused 705 | **accepted** | refused 705 |
| third party P puts Q's member in a boundary Q does not own | **accepted** | refused 705 | refused 705 |
| grant over the boundary only, foreign member in foreign boundary | accepted | refused 705 | refused 705 |
| grant over the member only, same | refused 705 | accepted | refused 705 |
| grants over both, same | accepted | accepted | accepted |
| grant over the boundary only, own member in foreign boundary | accepted | accepted | accepted |
| grant over the member only, foreign member in own boundary | accepted | accepted | accepted |

A lets a non-owner pull another principal's member into a boundary the actor owns (hijack: the member is then in two
boundaries; alpha 5.4 limits a resource to one enacted place, and the member here is a record-class thing, so this is noted, not claimed as a 5.4 break). B lets anyone drop their own members into someone else's boundary
(the boundary owner has no veto). C refuses both. The "third party move" cannot withdraw the member from Q's boundary
in any variant (withdrawal D=1 is 705 for a foreign member in all three, 0 differences), so under A it ends up in two.

**Pending then settlement** (P records a pending in act, then a settler commits it; 9 owner pairs x 3 settlers = 27
scenarios): the pending act is accepted in every scenario under every rule (no authority runs at M=1), and the refusal
arrives only at settlement, as in v0.1c. When P settles its own pending act: A accepts 3 of 9, B 3 of 9, C 1 of 9.
Under B and C a pending act can be recorded that its own author cannot settle (for example a foreign member): the
pending entry is already in the log.

## 5. Recommendation (the register row stays OPEN)

C, realised as C1, if gen-spec wants both a boundary owner's and a member owner's standing respected: it is the only
rule that refuses both attacks, it is never looser than v0.1c, and it costs one retargeted branch with no extra
check; what it costs the author is a second grant for a foreign member in a foreign boundary (12 grants over the 9 pairs
against 6). A leaves the member unprotected; B leaves the boundary unprotected. Settling evidence for the owner: the
36-situation matrix above (`in-variants-results.json`), the C1 equivalence, and the 108 of 108 Legal()/kernel agreement.
What would change the recommendation: a use case where boundary owners should not have a veto (then B), or where member
owners should not (then A, with the hijack case declared). This is the owner's decision, not recorded as taken.

## Slice 2: may, to and undo (D=1) O twins (`earn_slice2.py`)

Slice 1 (the earlier lab) covered `in` and `is` at D=0. This adds, on the unchanged kernel, non-root actor, S=0:
`may` and `to` at D=0 for F in {0,1} and M in {0,1} (8 positions) and undo at D=1 for `in`, `is`, `may`, `to`
(F=0, M=0; 4 positions). Not run: S=1, reported undo, undo of a pending (M=1 D=1).

| position | O=0 | O=1, no grant | O=1, grant naming the cell | consequence of O at the act |
|---|---|---|---|---|
| may D0, all four F, M | accepted | accepted | accepted | none |
| to D0 M=0, F=0 and F=1 | accepted | refused 705 | accepted | earned |
| to D0 M=1, F=0 and F=1 | accepted | accepted | accepted | none (pending) |
| in, is D1 | accepted | refused 705 | accepted | earned |
| may, to D1 | accepted | refused 705 | refused 705 | earned (the exact-cell grant does not unlock; the kernel asks for revoker or pull rights) |

6 of 12 positions earn the bit at the act, 6 do not; the six that do not are every `may` at D=0 and pending `to`.
A non-root actor cannot open a book in v0.1c (705 on the outside subject), so `to` O=0 needs a transfer into a book
the actor births; that is how the O=0 twin was built. Legal() (variant A) agrees with the kernel on all 12 O=0 verdicts
and the O=1 verdicts except the reported-grant case (`to` F=1: Legal() applies alpha 7.2, the frame filter, which is a
declared break).

**Legal() gaps found and fixed in this lab** (each cites the v0.1c rule the kernel applies): a `may` over a scope
born in the same act needs no grant (a scope the actor owns); an `in` withdrawal of a foreign member needs standing over
the boundary in every variant.

**Caveats.** `in` matrix: S=0, F=0, one non-root actor, grants name the exact cell with 5 uses. The patched kernels
are my reading of two places in the source; their fidelity to the intent of B and C is checked only by the independent
Legal(). No reported (F=1) or resource-class (S=1) in act is covered.

**Finding:** FND-114 (measured: boundary-only authority, repeated check, member hijack, C1 equivalence).
**Inventory fix:** `spec/versions/gen-spec-1.md` added to `design/inventory.json` (one row, no hashes of other files
touched), which restores `design.tests.test_inventory` on main.


## What was learned
- The existing probe corpora never separate the three in-act rules; only a targeted matrix does.
- Rule C is a one-branch retarget of v0.1c's own O=1 branch, not a new check (C1 equals C on 36 of 36).
- v0.1c's O=1 branch for in acts repeats the boundary check; A leaves the O bit idle, B and C make it carry the member check.
- Each of A and B leaves one party unprotected (member owner, boundary owner); C refuses both attacks at the cost of a second grant.
