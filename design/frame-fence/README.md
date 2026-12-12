# Frame fence isolation analysis

Owner launch 2026-12-12. Analysis map, not spec; nothing adopted.
Question: does reported frame F=1 write only observed state while
guards read authoritative state, as v0.1c §13.8 states? Answer:
books, members and property register partition; authority, reserves,
items, evidence-use, identities and bookkeeping do not. FND-051 is
therefore structural, not two isolated leaks.

Regenerate: `python3 design/frame-fence/probes.py` writes
`probes.csv` (20 probes, native kernel replay).

## Partition inventory

| State | Partition | Evidence / consequence |
|---|---|---|
| books | auth/obs split | unfunded reported posting obs -500/+500, auth unchanged; no obs balance guard by owner agreement |
| members | auth/obs split | reported membership does not enter auth; one-place guard partition-local, resource can be in two places across partitions (batch 4) |
| property register | auth/obs split | reported is/in write obs only |
| grants | **global list, no frame field** | reported grant live, usable by non-root enacted actor, citable under, amendable cross-frame both ways |
| reserved holds | **global dict book/unit** | reported pending reserve 995 blocks enacted posting 10 with 703; enacted settle cannot release it (601), reported retire can |
| items | global by position | continuation F bit blocks cross-frame undo/settle/revoke; item state itself shared spine |
| evidence used | global set | records duplicate same destination 611, other destination accepted; acknowledges duplicate cross-frame 611 |
| identities/sym/steps | global register | reported births set owner/kind/step governing enacted use; register numbering necessarily global, ownership/class/step authority is design choice |
| bookkeeping | global, frame ignored | anchor shape c98 with src accepted, clock moves; amend path likewise ignores F/src |
| time/packs/peers/issuers/contexts | global | authority clock and log framing plausibly shared; reported-shape entry must not write them |

## Headline leaks (probes.csv)

1. **Reported authority is enacted authority.** Non-root alice with
   only a reported grant over the log records enacted entries;
   no-grant control refused 709, enacted-grant control accepted.
   `under` reported grant accepted. Enacted amend of reported grant
   and reported amend of enacted grant both accepted, actions
   changed. Cross-frame revoke refused 601, so reported grant cannot
   be revoked enacted, yet can be amended enacted: asymmetry.
2. **Reported reserve blocks enacted quantity.** Reserve key has no
   partition; auth availability subtracts it. Promotion of pending
   reported posting by records is itself refused 703 by its own
   reserve. Only reported retire/settle releases.
3. **Promotion records is under-checked.** Same reported posting
   promoted twice to different destinations accepted. Reported may
   promoted with different holder, scope and actions accepted,
   second live grant created. Records checks relation/class, amount
   for to, duplicate destination; not subject/object/kind equality.
4. **Bookkeeping and amend bypass frame derivation.** Anchor and
   amend paths return before F/src derivation; reported shape writes
   global clock/grant terms.
5. **Births are global facts.** Reported entry births identities,
   owners, kinds and unit steps later enacted entries rely on.
   Identity numbering must be global; whether reported birth confers
   ownership/class/step is separable.

Controls that hold: books/members/register split, cross-frame
continuation undo/settle/revoke refused 601, records duplicate same
destination 611, src derivation 701/500.

## Isolation options

A. **Partition everything frame-bearing.** Grants, reserved, items
   views and used keyed by frame; auth guards read auth only, obs
   guards obs only. Cleanest fence, largest kernel/end-state change,
   conformance fixtures change.
B. **Tag and filter (recommended).** Add frame field to grants,
   reserved keys, used keys and item-derived authority; `_holds`,
   availability, amend, under and deference filter by acting frame;
   records promotion is sole crossing, creates auth copy. Smaller
   change, preserves one register/items spine, end state gains frame
   fields. Reported grant remains visible obs authority, never auth.
C. **Refuse reported authority/reserve effects.** Reported may and
   pending to record observation only, no live grant/reserve. Simple
   fence, loses reported delegation/pending modelling, changes verb
   semantics batches 3-4.
D. **Status quo documented.** Reported frame is provenance label, not
   isolation. Contradicts §13.8 guards-read-auth sentence and owner
   fence agreement; not recommended.

Recommendation B, with records tightening: promotion requires same
s/o/k (amount adjust with reason only exception), one promotion per
reported entry regardless destination, pending reported reserve
released or converted atomically on promotion, bookkeeping/amend
require F=0 and no src, reported births provisional ownership/class/
step until enacted use or records promotion confirms. Owner decides;
this map adopts nothing.

## Settling vectors

- reported grant, non-root enacted act: refuse 705/709 under B/C,
  accept only obs act.
- reported reserve 995, enacted posting 10: accept under B/C.
- amend/under/deference cross-frame: refuse 601/610.
- records altered holder/scope/actions, second destination: refuse
  610/611; pending promotion releases reserve exactly once.
- anchor/bind/peer/issuer with src or F=1: refuse 500/701.
- reported birth then enacted reliance: verdict per owner choice on
  provisional births, vector pins it.
- obs balances remain unguarded and labelled reported-not-owned;
  auth balances never include obs.

Findings FND-071 to FND-075; FND-051 updated. Parallel PRs 76/78/80 claim findings through FND-070; renumber if merge order differs.
