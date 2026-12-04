# Genero System release as collaboration membership

## Question

Can the proposed 128-position table describe selecting a versioned Genero
System for a collaboration without claiming that a Stream record loads its
Packs or executes its services?

## Candidate composition

The synthetic reference-Reader probe identifies a content-addressed System
release, invites it into a collaboration, then records its admission:

| Step | Position and fixed nature | Operand relationship | Reader result |
|---|---|---|---|
| Release identity | c2 CREATE — `frame/sign/fact/self/is/into` | Publisher owns the System release identity; its manifest hash is a property value | New release identity in the Register |
| Admission permission | c12 GRANT — `frame/sign/fact/other/may/into` | Collaboration owner grants the operator action 8 (ADMIT) over the exact collaboration | Separate operation authority |
| Writer permission | c12 GRANT — `frame/sign/fact/other/may/into` | Collaboration owner grants the operator `record` on this log | Separate 709 log-write authority |
| Invite | c24 INVITE — `frame/sign/possible/other/in/into` | The release is invited into the collaboration by its boundary-side operator | Pending; no authoritative membership |
| Admit | c8 ADMIT — `frame/sign/fact/other/in/into` | Same release and collaboration, citing the exact invitation under the same admission grant | Settles c24 and enters authoritative membership |

c24 XOR c8 = 16: only M changes, from possible to fact. The fixed F/S/O/R/D
facets and operands are held constant. The Reader therefore treats the invite
as an uncompleted membership relation and the admission as membership. The
release id includes its manifest digest, so the relation points to one exact
System version rather than a floating name.

## Evidence

The probe uses the current published 128-position candidate rows and the
Python `stream01b` reference Reader. Its fixture creates a publisher-owned
release identity and a collaboration owned by a distinct root. The operator
has separate c12 grants for 709 log writing and action 8 admission. The Reader
accepts c24 as pending, shows no authoritative membership after the invite,
then accepts c8 as settlement and puts the System release in the collaboration
membership projection. Evidence run `20261204T083535166276Z`; the recorded
stdout contains the exact nature strings and positions. The first fixture run
`20261204T083504598322Z` refused because the synthetic publisher principal was
unknown to the log; the corrected fixture establishes the publisher before
creating its release identity.

## What this does and does not mean

This supports **System release admitted to collaboration** as a candidate
record lifecycle. It does not make c8 a code loader, installer, runtime
activation transaction, or service command. The Reader checks Stream identity,
authority, and membership; it never resolves the manifest dependency closure
or installs code. A Genero resolver must verify Pack hashes, service versions,
and compatible Reader/kernel requirements before the collaboration records
admission. Exactly how that resolver's success is represented, and whether
loading occurs before or after the c24/c8 records, remain open.

The coordinates and candidate names are still under study. The probe neither
adopts INVITE/ADMIT as normative names nor proves that every System-selection
workflow uses this sequence. It tests one possible relationship using the
fixed natures: c24 `frame/sign/possible/other/in/into` followed by c8
`frame/sign/fact/other/in/into`.

## Keep this separate from Stream Pack BIND

The existing Rust v0a `Log::adopt` parses a hash-addressed Pack and submits one
BIND entry; that BIND makes the Pack's CREATE declarations available in the
log Register. The existing `packs_register_and_conflicts` scenario passed at
run `20261204T083813116989Z` and demonstrates that adoption, declaration
conflict refusal, and admin authority. It does not define Genero System
membership or run services.

The published 128-position row c6 is candidate ACCEPT with nature
`frame/sign/fact/self/to/into` and describes a quantity entering a book; its
own note flags BIND as a possible split interpretation. Hash-only Pack
adoption is not a quantity transfer, so this study does not map BIND to c6.
The c24→c8 candidate instead describes a different relationship: an identified
System release being invited/admitted to a collaboration boundary. Pack
membership inside the System manifest and BIND adoption into a Stream log stay
separate from that collaboration membership record.

## Controlled boundary case: invitation and release scope

The follow-up probe admits a second publisher-owned System release directly
with c8, without a preceding c24, under the same c12 grant scoped to the
collaboration. The generic Reader accepts both. This demonstrates that c24 is
not a generic Reader precondition for c8, and that the broad grant is not
bound to one manifest hash. Evidence run `20261204T084020701645Z` records the
direct admission and both scope checks.

This is a valid generic membership behavior, not a Reader defect. A second
probe adopted a current v0.1b Stream Pack marking c8 in `instant` phase
invalid. It refused c8 even though the invitation existed (run
`20261204T084531066984Z`). This Pack mechanism can tighten named broad policies,
declare aliases/classes, and invalidate a whole coordinate/phase; it does not
express a conditional rule such as “accept c8 only when it cites the invited
hash” or bind an admission grant to one manifest digest. The coarse control
therefore proves that global coordinate/phase invalidation is not the desired
Genero constraint.

If Genero requires invitation, exact-release selection, or narrower approval,
the check needs an enforcing layer that can inspect the relevant operands and
prior records. A Genero Pack could declare that rule, but the runtime that
enforces it is an open design requirement; current v0.1b Stream Pack BIND does
not provide that conditional guard. The c8 coordinate's fixed nature remains
`frame/sign/fact/other/in/into`; constraints do not change its bits. Neither
probe loads or activates a System.
