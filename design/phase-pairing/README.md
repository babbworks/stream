# Phase pairing analysis

Standing: **analysis and proposal, never normative.** Owner launch
2026-12-12, following FND-037 from verb signatures batch 1. Nothing
here amends the spec or kernel. The owner disposition belongs in a
batched Draft Spec Amendment session; findings are captured in
`design/registers/findings.csv` FND-085 to FND-090, with FND-037
updated in the same pass.

Probes ran against `origin/main` `5002cfe`; the branch was rebased
onto `7e0ad50` before publication. Findings FND-055 to FND-084 are
taken or reserved by merged state/signatures work and open PRs #76,
#78, #80, #81 and #82, so this analysis starts at FND-085. Renumber
if merge order changes those reservations.

Regenerate:

```sh
python3 design/phase-pairing/scripts/phase_pairing_probes.py
```

The script writes `data/probes.csv`, `data/pairing-matrix.csv` and
`data/summary.json`. It replays constructed logs through the native
kernel: 3,392 probes across both frames (enacted/reported), both
subject classes (record/resource), all four relations, pending M,
direction D and all four phases at O=0, plus mismatch, terminal,
other-side, compound and move-record families. Move-record rows are
decoded-entry kernel submissions, labelled as such in the CSV,
because the append harness encodes one segment at a time and cannot
encode a move citing an earlier segment; the candidate fact is the
decoded equivalent with phase and slots inherited from the cited
entry, as `stream_wire._effective` does. Every other row is a full
wire-log replay. Each row records verdict, cited item kind/state
before and after, relation effect before and after, and a follow-up
verdict where the family defines one.

Proposed settling vectors are in `vectors.jsonl` (PPV-01 to PPV-24),
each with current behaviour and recommended behaviour. They are
abstract sequences, not yet kernel vectors.

## What the spec says now

Phase is two bits, opens and closes: sample 00, end 01, begin 10,
instant 11 (`spec/glossary.md`). With the 128 positions that gives
512 entry types. Sample has distinct treatment: a sample inside an
open interval cites its begin, a lone sample stands alone, and a
sample is a gauge reading that posts no quantity (d-054, FND-013).

Decision d-054, in spec §7: an end cites its begin with the same c;
an end without a begin or a second end is refused; a sample in an
open interval cites its begin; a lone sample stands alone; intervals
may stay open across seals; instants pair with nothing. The set-aside
option d-054(b) would have allowed an end to differ from its begin by
one sigma; it was kept simple instead: an interval is one act and
settling is a separate step.

Spec §13.5: a continuation is a move record or a fact with a `cites`
link; the cited entry must be live and not already undone or settled;
cells may differ only in D, O and M bits, M only pending to committed
(600-602); an end cites an in-progress begin with the same c (603); a
continuation names the same subject, object and kind as what it
cites (601); a settlement of a `to` posts exactly the amount held
unless adjust with reason (d-086); `retire` closes a pending or
in-progress item without effect. Links may target any fact
(`pos.fact`); link distance must be at least 1 (§2.9), so a cites
link cannot target an earlier fact of the same entry.

Spec §13.8 effects table has four rows that overlap: instant/end
apply the relation effect, begin opens an in-progress item, sample
adds a reading, pending (M=1) opens a pending item or reserves. It
does not state precedence when M=1 combines with begin or sample, nor
what D=1 does in begin/sample phase, nor which phase a settlement or
retirement fact itself must carry.

## What the kernel does now

Item kind is assigned by precedence in `kernel01c.py`: M=1 gives
`pending` regardless of phase; else begin gives `inprogress`, sample
gives `reading`, instant/end give `establishment`. Effects dispatch
by a different precedence: sample does nothing; else M=1 reserves for
`to`; else begin does nothing; else instant/end apply. State
transitions on the cited item dispatch by link kind derived from
cell difference: end marks the begin `done`, settle marks pending
`settled`, undo marks establishment `undone` — in every phase,
including begin and sample, where no relation effect applies. That
split between state transition and effect is the root of most
anomalies below.

Continuation checking also splits. Phase `end` is checked first and
only for target kind `inprogress`, state live and same c (603); it
does not check same subject/object/kind. Every other phase goes
through generic continuation checks: cell difference within D/O/M,
M only 1 to 0, settlement O flip exactly when the other party
records, same s/o/k where present in the cited fact (601), settle
target pending live (602), undo target establishment live (602).
Generic citation does not check that the cited item is live except
in the settle and undo branches.

## Measured pairing matrix

Counts below are from `data/summary.json` and `data/probes.csv`;
the full matrix is `data/pairing-matrix.csv`.

### Lone phases

96 accepted, 96 refused 600, 64 refused 603. D=0 instant, begin and
sample are accepted at every M, frame, class and relation; lone end
is always refused 603. D=1 without citation is refused 600 in
instant, begin and sample, and 603 in end phase. A lone M=1 sample
is accepted and creates a `pending` item; for `to` it creates no
reserve, because sample effect dispatch wins over pending.

### Begin, then candidate citing the begin

All 64 candidates accepted. End closes the begin and applies the
effect; second end refused 603. Sample cites the begin as a reading,
no state or effect change, follow-up end accepted — the d-054 shape
works. Begin citing a begin opens a second in-progress item for the
same act; the first end still applies. Instant citing a begin
applies the effect while the begin stays live, and the follow-up end
is also accepted: for `to` the posting applies twice, for `may` two
grants open; `in` and `is` are idempotent in the snapshot. Spec says
instants pair with nothing; the kernel lets an instant cite a begin
as a generic same-act continuation.

### Establishment, then candidate citing it

D=0: begin, sample and instant accepted, end refused 603. Instant
citing an establishment re-applies the effect for `to` and `may`.
D=1: instant undo accepted, effect reversed, target undone, second
undo refused 602. Begin undo and sample undo are both accepted and
mark the establishment `undone` with no relation effect change —
16 of 16 each across frame, class and relation. The follow-up
instant undo is then refused 602, so the establishment effect (value
set, membership held, grant live, posting posted) can no longer be
undone through the kernel even though it was never reversed. End
undo citing an establishment is refused 603, because end requires an
in-progress begin; the begin/end undo interval therefore marks
undone at begin and only reverses the effect at end.

### Pending, then settlement candidate

Pending targets in instant, begin and sample phase behave identically
as items: kind `pending`. Settlement candidate M=0 D=0: instant
accepted, target settled, effect applied, reserve released for `to`.
Begin and sample settlement candidates are also accepted and mark
the target `settled` with no effect change and, for `to`, the
reserve still held — 96 of 96 across frame, class, relation and
pending target phase. Follow-up instant settlement is refused 602.
End settlement candidate is refused 603 in all 48 rows, including
pending begin, because a pending begin is kind `pending`, not
`inprogress`. So a pending interval cannot be ended; it can only be
settled by instant, retired, or settled state-only by begin/sample.

Pending sample is the sharpest reserve shape: the sample creates a
pending item with no reserve, instant settlement then posts and
releases a reserve that was never taken, driving reserved negative;
retire of a pending sample likewise releases a nonexistent reserve.
Pending begin does reserve, and instant settlement releases it
correctly.

Candidate at the same pending position citing the pending target:
instant, begin and sample accepted, end refused 603. For `to`,
instant and begin candidates take a second reserve while the first
pending item stays live and settleable. Generic same-act citation
has no single-open-item guard.

### Pending reverse and settle-reverse

M=1 D=1 candidates: 320 probes, none accepted. No citation refused
600; citing pending or committed reverse refused 602; citing
establishment refused 602 through the settle branch; end phase
refused 603. The pending-reverse positions are unreachable by
construction in every frame, class, relation and phase. That may be
intended — reversal applies to committed establishments, pending
items are retired or settled — but the verb table currently carries
32 M=1 D=1 positions with names and signatures as if reachable.

M=0 D=1 citing a pending target (settle and reverse in one
continuation, mu+sigma as a fact): instant accepted in most
relations, `to` sometimes refused 703 on the reversal balance guard;
begin and sample accepted state-only, target settled, no effect, no
reserve release; end refused 603. Move-record mu+sigma rows match.
Sigma alone on pending begin or pending sample inherits that phase
and settles state-only with no posting and reserve held. Mu alone on
pending or begin or reading is refused 602. Nu+sigma same-actor is
refused 500, because O derivation already encodes the actor flip;
the settlement O-flip 601 rule is reachable only if subject
ownership changes between pending and settlement.

### Retire

Retire link against in-progress and pending targets: accepted in
all four retiring-fact phases, 256 of 256, target retired, pending
`to` reserve released. Against establishment and reading targets:
refused 602. The retiring fact's own phase is unconstrained: a
sample can retire, a begin can retire, an end can retire a pending
item that an end citation cannot close. Retire is currently the only
clean closure for a pending begin besides instant settlement.

### Cross-frame

384 probes, none accepted. Candidate in the opposite frame citing
establishment, begin or pending: refused 601 in instant, begin and
sample, 603 in end phase, both directions, all relations and
classes. Frame is continuation-invariant, as FND-054 measured for
undo. The only crossing is the `records` evidence link promoting a
reported entry into an enacted one, which is not a continuation of
the reported item.

### Identity mismatch

End mismatch: 60 of 72 accepted. An end with different subject,
object, kind, measure or source than its begin still closes the
begin and applies the effect using the end fact's own roles, except
where derivation (500), grant-limit form (412) or balance (703)
guards intervene. Sample, settle, undo and sample-undo mismatch:
different s or o refused 601 where derivation does not mask it;
different k refused 601 only for `may` and `to`, whose setup facts
carry k; different m and different src are accepted, because
continuation identity checks s/o/k only and settlement amount only
for `to`. End is the outlier: it skips the s/o/k identity check that
every other continuation gets.

### After terminal states

Candidate citing a done begin: instant, begin and sample accepted,
end refused 603. Instant re-applies the effect for `to` and `may`;
begin opens a new in-progress item citing the done begin. Candidate
citing an undone establishment: D=0 instant, begin and sample
accepted, instant re-establishes the effect; D=1 refused 602.
Candidate citing settled or retired pending items: refused 602 in
D=0 and D=1, 603 in end phase, because the M difference routes
through the settle branch. Spec §13.5 says the cited entry must be
live; the kernel enforces that only for settle, undo and end
targets, not for same-act citations of done or undone items.

### Compound entries

Intra-entry pairing by cites link is impossible on the wire: link
distance must be at least 1, so fact 1 citing fact 0 of the same
entry is refused 125 in all 144 probes. A compound group is atomic
facts, not an interval; begin and end of one act are separate
entries. Candidate citing a compound entry by fact index: the
kernel item is keyed by entry position only, so the fact index is
ignored. Begin-then-instant compound: end citing fact 0 or fact 1
both refused 603, because the item is the fact 1 establishment.
Instant-then-begin compound: end citing either fact accepted,
because the item is the fact 1 begin. Pending-then-instant compound:
settlement citing either fact accepted as a generic citation of the
fact 1 establishment, and the pending fact 0 is no longer reachable
as an item. Item identity is currently `pos`, not `pos.fact`,
whatever the link path says. FND-058 recorded the compound item
key from the state map; this analysis adds the pairing verdicts.

### Seals, other side, settlement actor

Begin and end in separate sealed segments: accepted, 8 of 8;
intervals stay open across seals as d-054 states. Settlement O flip:
same party O=0 accepted, other party O=1 accepted, mismatched
combinations refused 500 by derivation before the 601 flip rule.
Other-side citation of an establishment follows the same derivation
pattern. O describes the actor relative to subject owner at the
candidate's position; it is not an independent pairing choice.

## Options

**Option A — document status quo.** Write the measured shapes into
the spec as intended: pending begin cannot end, sample/begin undo
mark undone, begin/sample settlement settles state-only, end skips
identity, instant may cite begin, M=1 D=1 unreachable. Cost: state
and effect can diverge permanently, reserves can go negative or leak,
and d-054 wording must be weakened. Not recommended.

**Option B — minimal tightening.** Keep item kinds as they are;
refuse the accidental shapes: sample and begin candidates never
transition a cited item (sample D=1 and begin D=1 citing an
establishment refused 601, or begin undo deferred to end);
settlement only in instant phase; end checks same s/o/k; instant
and begin same-act citations of a begin refused 601/602; terminal
citations refused 602; retire fact phase instant only; pending
sample does not create a pending item. Pending begin still cannot
end and must settle or retire. Smallest change that removes
state/effect divergence.

**Option C — phase as annotation.** Only instant and end transition
state; begin and sample are views over instant/end acts. Loses the
interval semantics d-054 decided and the Bundy interval reading.
Not recommended.

**Option D — two-axis item state.** Separate modality (pending or
committed) from lifecycle (open interval, reading, establishment,
closed). Pending begin is a pending open interval: end closes the
interval without settling, reserve remains, instant settlement then
posts. Sample is never an item that can settle, retire or undo.
Begin undo opens a reversal interval; end applies the reversal and
marks undone atomically. This matches d-054's set-aside reasoning —
an interval is one act, settling is a separate step — and gives
every phase/M/D combination a stated meaning except M=1 D=1, which
is marked unreachable.

## Recommendation

Option D, with Option B's refusals where D does not already cover
them. Draft amendment rules for the batched session:

1. Item identity is `pos.fact`. A link target selects that fact's
   item; compound facts do not overwrite each other.
2. Item state has two axes: modality (pending/committed) and
   lifecycle (in-progress, establishment, reading, done, settled,
   retired, undone). M=1 begin is pending in-progress; M=1 sample is
   a reading of a pending act and creates no pending item and no
   reserve.
3. End cites an in-progress begin with same c and same s/o/k;
   measure may differ only with adjust and reason. End of a pending
   begin closes the interval only; reserve and pending modality
   remain until settlement or retire.
4. Settlement (M 1 to 0) is instant phase only, including sigma
   move records: sigma is defined as an instant settlement act, or
   refused on a pending begin/sample until the interval is ended.
   Settlement applies effect and releases reserve atomically.
5. Undo (D=1) is instant, or begin/end as a reversal interval whose
   end applies the effect and marks undone atomically. Sample D=1
   is refused 601. Sample never transitions any cited item.
6. Instant and begin same-act citations of a live begin or pending
   item are refused 601/602; one open item per act identity
   (c, s, o, k, frame). Sample citation of a begin or pending item
   is a reading and changes nothing.
7. Citations of done, settled, retired or undone items are refused
   602, except sample readings, which may cite terminal items with
   no transition. Evidence links keep their own contracts.
8. Retire fact phase is instant only; retire closes pending or
   in-progress items, releases reserve exactly once, and is the
   closure for pending items that will not settle.
9. M=1 D=1 positions are unreachable by construction and marked so
   in the verb table. Mu+sigma and M=0 D=1 citing pending are
   refused 601: settle first, then undo the establishment.
10. Cross-frame continuation remains refused 601/603. `records`
    promotion is the only frame crossing and does not continue the
    reported item.
11. Compound intra-entry cites links remain wire-refused 125.
    Pairing is across entries; a compound group is atomic facts.
12. Reserve is taken only by pending instant and pending begin,
    released exactly once by settlement or retire, and never
    negative. Reported reserves and grants remain FND-051 fence
    questions, not settled here.

## Limits

O is held at 0 in the main matrix; other-side and settlement-actor
families cover the O flip at instant phase. Setup identities are the
signature-batch shapes, so authority guards are mostly root or owner
shapes; pairing refusals 600-603 are measured before most guards,
but end mismatch rows show where 412/500/703 mask identity. Move
rows are decoded-entry submissions, not wire replays. Context-entry
phase inheritance, batch atomicity with intervals, and anchor
bookkeeping phases are not probed here. Nothing here decides naming,
the observation fence, or Verb Table v1 affirmation.
