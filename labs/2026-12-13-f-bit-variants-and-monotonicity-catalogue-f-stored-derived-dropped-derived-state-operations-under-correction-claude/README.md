# F-bit variants and monotonicity catalogue: F stored, derived, dropped; derived-state operations under correction

Research guidance, never normative. Registration is not adoption; nothing here is adopted and no row is decided. Every number
below comes from `files/experiments/fbit-variants/fbit-monotonicity-results.json`, written by `report.py` and recorded through
`record.py lab test` (evidence/). The tests (`test_fbit.py`, 9 tests) pass. Run from the repository root, in this lab's working
folder, because the scripts find the kernel by a path relative to `experiments/`.

## Question

Is the F bit redundant once strata are boards: does F derived from the stratum, or F dropped with only the stratum clause, give the
same verdicts as F stored and checked, and which forged-F attacks does each refuse? Which derived-state operations only grow, and
which shrink under correction, revoke or reversal? (Decision cards 5 and 7, d-098 and d-100.)

## Part 1: F-bit variants

### What the variants are

| variant | what the reader does | what Legal() does |
|---|---|---|
| a, stored and checked | reads bit 6 of c; refuses a disagreement with the derivation (500) and F=1 without a source (701) | v0.1c as is |
| b, derived | takes F from the stratum; the stored bit is still written but ignored | F := board stratum if the entry has one, else src present |
| c, dropped | no bit exists; the stratum is all there is | the same derivation as b |

In v0.1c F is `[src present]` by definition (d-040, v0.1c 13.2). So with no board path (every corpus here) the stratum of a
fresh act IS its own src, and "derive F from the stratum" means "derive F from src". A board path is what would give a fresh act a
stratum of its own. v0.1c has one board, so the board cases run through Legal() with a `board_stratum` stand-in field and are
labelled that way. The kernel-level cases run the unchanged v0.1c kernel: for b and c the entry is written with its bit set to the
derivation, which is exactly what ignoring or omitting the bit means on the wire.

### 1. Verdicts against v0.1c (52 vectors = 213 judged entries; 3,192 phase probes; 1,043 corpus logs)

| set | bucket | a | b | c |
|---|---|---|---|---|
| vectors | same | 138 | 137 | 137 |
| | same verdict, other clause | 3 | 3 | 3 |
| | open (F disposition) | 0 | 1 | 1 |
| | not modelled | 72 | 72 | 72 |
| phase probes | same / other clause / declared break / declared relaxation / not modelled | 1984 / 118 / 822 / 60 / 208 | identical | identical |
| | open | 0 | 0 | 0 |
| corpora | same | 904 | 895 | 895 |
| | open (F disposition) | 0 | 9 | 9 |
| | other buckets | 4 / 60 / 35 / 40 | identical | identical |

Variant a reproduces the earlier lab's counts exactly. There are no undeclared divergences in any variant. "Not modelled" is never
counted as agreement. b and c are identical to each other on every verdict.

All ten open entries have one shape: the stored F disagrees with src. Nine are F=1 with no src (v0.1c refuses 701) and one is F=0
with src (v0.1c refuses 500). A survey of every judged entry (`survey_f.py`) shows F equals src presence in all the rest:
the phase probes contain no entry whose stored F differs from src, and the 192 + 9 cross-stratum continuations (F=0 citing F=1,
F=1 citing F=0, no crossing link) are refused by the stratum clause identically in all three variants.

### 2. Checks, bytes, state

| | a | b | c |
|---|---|---|---|
| F comparisons per act (stored against src) | 1 (15,532 over the three sets) | 0 | 0 |
| src against board comparisons per act, with a board path | 1 (stored against board, as well) | 1 | 1 |
| stratum-frame checks (continuations) | 3,233 | 3,233 | 3,233 |
| header bytes | 2 | 2 | 2 |
| reserved or unused header bits (two reserved bits, byte 1 lead and byte 2) plus the dropped F | 2 | 2 | 3 |
| a flip of the F bit outside a sealed segment (by design, not measured) | refused 500 | would be accepted: two byte strings, one meaning | refused only if the freed bit must be 0 |

The header is two bytes whatever F does: byte 1 holds 7 bits of c, byte 2 holds 7 more bits (phase 2, estimate 1, role presence 4) and a
reserved bit (v0.1c 2.5). Fourteen bits are in use with F and thirteen without; both need two bytes, so dropping F saves no byte in v0.1c (v0.1c section 5 says the
seventh bit costs nothing in a byte-aligned record). In the 6-bit compact form of d-024 option b the byte count is the same.
Another cost: with F gone, a streaming reader learns an entry's stratum only after it has decoded the extras (the header comes first,
the extras last) unless a board path supplies it.

The sealed-segment chain refuses every single-bit flip already (`test_wire_fuzz.py`), so the F bit is not what protects sealed logs
from corruption. I did not measure a flip in an unsealed tail; that is a limit.

### 3. Attack cases

Kernel-level, unchanged v0.1c (`fbit_attacks.py`):

| case | a | b and c |
|---|---|---|
| reported grant, honest, used by an enacted act | accepted | accepted |
| reported label on a grant whose src was lost | grant refused 701; the act refused 709 | grant accepted as ENACTED; alice's enacted act accepted; 1 live grant |
| enacted label on a grant that carries src | refused 500 | accepted as a reported grant; the enacted act is accepted (v0.1c itself lets a reported grant be used; see Findings) |
| honest reported reserve, then an enacted act | refused 703 | refused 703 |
| reported label on a reserve whose src was lost | refused 701 | accepted as an enacted reserve; blocks the enacted act 703 |
| promotion with a records link, honest | accepted | accepted |
| promotion with enacted label but src present | refused 500 | refused 610 |
| enacted settlement of a reported pending, no crossing link | refused 601 | refused 601 |
| settlement with the src dropped to hide the crossing | refused 701 | refused 601 |

Board-stratum, Legal() only, with a board path (`board_stratum` stand-in):

| case | a | b and c |
|---|---|---|
| enacted-labelled, no src, on a reported board | refused (stored F against board) | refused (reported fact needs src) |
| reported-labelled with src, on an enacted board | refused (stored F against board) | refused (src against board) |
| reported label, src lost, on a reported board | refused (needs src) | refused (needs src) |
| enacted label with src, on an enacted board | refused (500) | refused (src against board) |
| enacted label with src, on a reported board | refused | accepted; the board decides, and the answer is right |
| both honest controls | legal | legal |

### 4. Principle against patch

- What b and c remove: the stored-bit comparison (15,532 of them here) and, in c, the bit.
- What they need in its place: with no board path, nothing, which is the hazard: a reported claim whose src is lost silently becomes an
  enacted fact (row 2 above), where v0.1c refuses it. With a board path, a comparison of src presence against the board's stratum
  on every act. That is the F check moved, not removed: one comparison per act stays.
- The stratum clause alone is not enough. It judges continuations (it refuses all of them in every variant, and does not depend on
  the stored bit). It cannot judge a fresh act, because a fresh act cites nothing; only src or a board path can.
- Author steps: a, one bit to set and keep consistent; b, the same bit, now unchecked (a wrong one is silent); c, none. State
  touched: none in any variant beyond what the entry carries.

### 5. Verdict on the settling bar (design note: derived must match stored everywhere and the stratum must refuse the attacks)

The bar is not met in the form it was stated. (b) does not match (a) everywhere: it differs on exactly the forged-F entries (1 of 160
single-fact vector entries surveyed, 9 of 7,467 corpus entries, 0 of 8,129 probe entries; the table's 213 vector rows also count 72 not modelled), and on those it accepts what v0.1c refuses, with the
lost-src grant as a measured consequence. The stratum clause refuses every continuation attack and the board cases, but not
that one. What the data supports instead: **F stored is redundant with src in v0.1c by definition, and is worth keeping only as a
transmission check that catches a lost or forged src**. Dropping it is safe only with a board path that supplies the stratum
independently, which v0.1c does not have. This is a finding for the owner, not a decision.

## Part 2: Monotonicity catalogue (card 5, d-098)

`monotone_probe.py` snapshots each derived-state projection before and after every accepted entry (2,388 distinct accepted
entries: 65 vector, 1,792 probe, 531 corpus; a log replayed twice is counted once) and classifies the change. A clean cell
means "not seen to shrink in N entries", not "never". Counts below are entries.

| derived state | grow | same | shrink | both | shrinks under (first example set, pos) |
|---|---|---|---|---|---|
| grants ever made | 288 | 2,100 | 0 | 0 | monotone, as seen |
| items ever | 2,388 | 0 | 0 | 0 | monotone, as seen |
| items closed (state not live) | 1,337 | 1,051 | 0 | 0 | monotone, as seen; automaton below |
| evidence used | 8 | 2,380 | 0 | 0 | monotone, as seen |
| contact edges (explicit cites) | 1,514 | 874 | 0 | 0 | monotone, as seen |
| balance, enacted | 0 | 2,177 | 0 | 211 | every payment, settlement, move mu (conserved, not monotone) |
| balance, reported | 0 | 2,251 | 0 | 137 | the same, on the reported partition |
| reserved amount | 54 | 2,193 | 141 | 0 | settlement (sigma), retire, undo of a payment |
| grants live | 288 | 2,055 | 45 | 0 | undo of a grant (probes pos 4), move mu (probes pos 3) |
| grant uses remaining | 14 | 2,349 | 22 | 3 | each use; an amend |
| grant actions allowed | 288 | 2,097 | 3 | 0 | amend narrowing |
| membership, enacted / reported | 104 / 89 | 2,259 / 2,273 | 25 / 26 | 0 | undo of an in, move mu |
| register properties, enacted / reported | 105 / 91 | 2,255 / 2,271 | 26 / 26 | 2 / 0 | undo of an is, move mu; an is that replaces a value |
| kernel clock | 13 | 2,373 | 2 | 0 | undo of an anchor (corpora pos 8), move mu (vectors pos 6) |

Per existing grant, over 639 grant-entry comparisons: no grant had actions added or came back from dead; two amend entries (12
replays) **raised uses** on an existing grant (2 to 9). That is v0.1c's amend (kernel01c.py 436-452, the 707 guard) and is the
declared break at alpha 6.2 ("resurrects exhausted grants; a third party can widen"). It is the one place the kernel itself is
not monotone in authority; d-096 ("authority only narrows") is a gen-spec rule that v0.1c does not yet enforce.

Item chain state: an exhaustive check of the phase automaton (13 transitions, sample excluded) finds no state on a cycle; the only
terminal states are Rt and U. So chain state only advances. The relation effect it carries does not: E to U (undo) has effect -1.

Reading across the rows, monotone state is exactly what the log records (what exists, what has closed, what was cited, what was
used). State that is a balance, a reserve, a live grant, a membership, a property or the clock moves down under correction, revocation
and reversal. A **reported** partition behaves the same as the enacted one on every row. Parallel replay and view composition claims
should be made, if at all, only over the monotone rows. No claim beyond the catalogue.

### Reader views: not executable here

The Reader views of cards 11 and 12 (purpose-tree, partial-order, contact-history, marking, horizon, gap/no-supremum, unsupported)
are not implemented in the repository, so none was run. Sketches only, on what each reads: contact-history, over explicit cites
edges, is a function of a monotone set (it grows by append and never loses an edge, as seen); the unsupported marking of d-103/d-092
reads the anchor clock and reversals, and the clock shrinks under anchor reversal (row above), so it is not monotone unless the
Reader keeps the reversed anchors as its own state. The rest depend on state in the shrink rows. Whether a view is monotone is not
established by its inputs being monotone; I state no more.

## Part 3: Invariance audit starter (card 7, d-100)

| transformation | tested | result |
|---|---|---|
| reorder disconnected entries | 30 interleavings of three independent tracks (a funded payment, a membership, a grant then its revoke) on the unchanged kernel | 30 of 30 equal to the sequential order, in per-step verdicts and in an identity-free fingerprint (sorted balances, reserved, member count, grant counts, entry count) |
| reorder connected entries (control) | two payments of 600 from one book funded with 1,000, in both orders | per-step verdicts differ: the second is refused 703 whichever it is; the test does have power |
| rename | not re-tested; the kernel names nothing (identity mode: kernel vectors with no labels, `test_kernel_native.py`) | stated, not counted as passed here |
| board path prefix | not modelled: v0.1c has one board | not tested |

Limit: the end-state comparison is a fingerprint, not an isomorphism of the Register (interleaving changes which index a birth
receives), so a match is evidence, not proof. Three tracks and five step kinds is a starter, not coverage. No counterexample found
to reorder invariance; the control shows what a failure looks like.

## Findings registered

FND-115, FND-116, FND-117 in `design/registers/findings.csv`.

## Failed attempts and corrections

- A first version of the board-attack harness built synthetic entries by hand; Legal() judged even the honest controls illegal (a `new`
  subject in the wrong decoded form). It was replaced by mutating copies of real decoded entries.
- The first reorder controls only showed a harness guard ("no funded book yet"), not a kernel verdict. They were replaced by two real
  payments the kernel judges itself.
- The monotonicity survey first reported no widening; the per-grant check was added after d-096 made "authority only narrows" a claim
  to test, and it found the amend uses case.

## Limits

- The corpora are finite and mostly synthetic probes; "not seen to shrink" is not a proof. The 52 vectors give 213 judged entries.
- Variants b and c are modelled by deriving the bit on the unchanged kernel and in Legal(); no b or c wire or kernel exists.
- Board strata are a stand-in field. Nothing here shows how real boards would assign strata.
- Not run: a flip in an unsealed tail, S=1 and undo-of-pending O slices (from the earlier lab), Reader views.
- Pre-existing and not caused by F: v0.1c lets an enacted act use a reported grant (alice's act accepted in every variant, the frame-fence
  "leak"); Legal() carries the filter of alpha 7.2. A reported reserve refuses an enacted payment in v0.1c (703) where alpha 7.2 does not.
