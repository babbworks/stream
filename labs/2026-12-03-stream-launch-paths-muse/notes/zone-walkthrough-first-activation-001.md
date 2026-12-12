# Zone walkthrough — kernel activation → initial log entries → ready state (2026-12-03)

**Status: restatement for disciplined walkthrough, not adopted.** The owner
asked for the Zones framework restated for the journey from kernel
activation through initial log entries to ready state for creation of new
arbitrary logs — so each exact stage of unfoldment can be gone through in
a disciplined way and got into the best shape possible. This note is the
journey-ordered checklist; the zone-ordered record is
`notes/zone-map-001.md` (+ `notes/zones-001.md`, `traces/zones.csv`).
Every stage names its zone/sub-zone, what happens, its admission rule,
its cost, and the shape question (what "best shape" means there).

## Stage 1 — Invocation (Z0): the first command

Z0.1 process spawn; Z0.2 interpreter start (`-I`, isolated — no user
site, no `PYTHONPATH`); Z0.3 import graph; Z0.4 argv parse + dispatch
(`init`). Admission: the interpreter and modules must exist; an unknown
subcommand → usage error. Cost: once per process; the interpreter start
(tens of ms) dominates and is the largest fixed cost of a short command.
Shape: is the interpreter start acceptable, or does a multi-language init
utility change it (the first thing such a utility changes)?

## Stage 2 — Decode the genesis request (Z1): the pure zone

Z1.1 byte-length gate (≤65,536 bytes, else 102); Z1.2 header-length scan;
Z1.3 header decode (GENESIS is c=0, no role bits); Z1.4 canonical body
parse (JSON v1 — sorted keys, no whitespace, integers only, no floats,
re-dump must equal input; 100/101); Z1.5 body shape (known keys only,
role-presence and absence marks must agree, 303); Z1.6 name
canonicalisation (fold to canonical case — `book:Ops` and `book:ops`
are the same book). Admission: only canonical, well-formed requests.
Cost: O(line), bounded, pure — no I/O, no state. Shape: the dense
instruction word's decode lives here (Track B) — if decoding is expensive
or ambiguous, every follow-on process pays for it. F-Z1: the short header
carries no check bits (item 11).

## Stage 3 — Construction (Z2): the kernel activates

Z2.1 descriptor load; Z2.2 descriptor hash → K (the kernel's identity);
Z2.3 table build (the 128 positions); Z2.4 move-law check (μ, ν, σ over
all 128 values — 768 comparisons); Z2.5 operation-law check (enclose
transitive/irreflexive, call idempotent, cross involutive with legs
summing to zero, self-apply a least fixed point); Z2.6 state init (empty;
chain `"0"*64`). Admission: the descriptor must be present and readable;
the law checks must pass. Cost: fixed — 1 hash + 768 comparisons + op
laws. Shape: F-Z2 — a law-check failure raises `AssertionError`, no
refusal code exists (L0.1, the one path with no named refusal). The Lean
probe (Phase 1) now *proves* the move laws (768, three ways) and the
coordinate round-trip — so the construction's math is proved, not only
checked at runtime; the law checks could move from every launch to build
time.

## Stage 4 — The mark (Z4 submit of GENESIS, position 0): 1 unit of kind

The mark draws the log boundary L (inside = this log, outside = everything
else). The mark IS the first quantity — **1 unit of kind** (one unit, and
that unit is (of) kind "kind"; the kind is named "cross" by the first `is`
that follows). The roots are inside (trust supplied). The kernel hash, the
policy reference and the time source are declared (the stipulations).
The root book holds the 1 unit of kind. O for GENESIS is ⊥ (the mark has
no other yet). State S₀: Struct holds L; the Register is empty (kind
"kind" is defined by the first `is` — the thing is created by the mark,
defined by the call); the Books hold the root book with 1; Auth holds the
roots. Admission: the genesis checks (roots present, policy pack complete,
time source declared) — refusals 210/211/213. Cost: O(1) pipeline + O(1)
write + the first seal. Shape: the genesis is one thing (1 unit of kind),
not two declarations; the Register is empty at S₀ by design (Q1/Q7).

## Stage 5 — The first `is` entries (Z3 replay now applies; Z4 submits)

From the second command on, every command replays the log so far: Z3.1
file read (F-Z3: r3 has no UTF-8 error handling — a `UnicodeDecodeError`
propagates; v0a names it `Corrupt`); Z3.2 preamble check (line 0 must
equal `STREAM/1 kernel=sha256:<K>`, 200); Z3.3 framing dispatch (seal:
recompute the segment hash, check the chain, 201/202; segment: `prev`
must continue the chain, 202; time: backwards → 203, a log error; bind:
pack resolve + authority 709 + policy 801 + class 402; refused: record
the refusal, advance the position counter); Z3.4 batch grouping
(consecutive same-batch lines → one `submit_batch`, all-or-nothing on a
deep copy); Z3.5 per-line submit (hands each entry line to Z4). Then each
entry goes through Z4 (P1–P8). The first `is` defines kind "kind"
(self-referential — its kind is itself, the root kind self-parented, no
regress); the next defines kind "cross" (a member of kind "kind").
Admission: names fold to canonical case; the Register is order-dependent
(later definitions override earlier). Cost: O(N) replay + O(1) pipeline
per entry. Shape: Q-Z2 — is the derive probe (Z4.0, `complete()` running
`derive` on a deep copy to fill in the stored F/S/O bits) its own zone or
part of Z4? It costs one pipeline run per submitted entry on top of the
replay (a Z3 in miniature inside Z4).

## Stage 6 — The first `to` (Z4 submit): the first quantity placed

The first quantity is placed (1 unit of kind from the root book into
`book:ops`). P5 derive: F from the anchor-relation, S from the kind
definition, O from the destination (the legs rule). P7 guards: authority
is checked on the target — the actor's own authority covers the root
book, so no grant is needed. P8 effect: the Books change, legs sum to
zero (the cross law). Admission: the source must be the actor's own book
(else a grant is needed, 705); the amount must not exceed the balance
(703). Cost: O(N) replay + O(1) pipeline. Shape: F-Z4.11 — no fsync on
append, single-writer assumed, no locking (the durability of the append
is the OS's business; a crash can lose the tail).

## Stage 7 — The first `may` (Z4 submit): the first grant

The root grants alice the right to record (or to spend from
`book:ops`). P5 derive: O is set by the beneficiary (`for`) — the
permission is held by the beneficiary, and that is where the effect
lands (accepted as the working O function; exhibited by the 64-pair
test's `may` cells, 16/16). P8 effect: the Auth closure gains a
permission held by the beneficiary. Admission: only a root may declare
an issuer; a grant is capped by the parent's uses and validity; a
reversal spends a use. Cost: O(N) replay + O(1) pipeline. Shape: the
grant's O by beneficiary is the discriminating case for the
effect-location principle (not an anomaly).

## Stage 8 — Ready state (Z5 view + the kernel's readiness)

The log is sealed (Z4.12: SHA-256 of `segment_bytes`; chain = SHA-256
(chain + hash); the seal line and the next segment line appended) and
verified: Z5.1 `model.build` (replay + views), Z5.2 `state` (books,
grants, open items, members, registry values), Z5.3 `trace` (the kernel's
event trace as JSON), Z5.4 `serve` (HTTP, port 8765). The structures have
emerged (Struct → Register → Books → Auth, each needing the one before).
The kernel is now **ready to create new arbitrary logs**: `init` is
repeatable with any log name, any roots, any policy reference, any time
source — each new log is a fresh genesis from the same kernel (same K,
same laws, same tables), starting again from 1 unit of kind. The ready
state is a property of the *kernel* (activated, law-checked, proven by
the first log) plus the *first log* (existing, sealed, replayed cleanly),
with the launch contract naming the profiles (minimal/fast/verified/
exhaustive) for opening any log. Admission: a new log's genesis must pass
the same checks (210/211/213). Cost: the profiles select how much replay
an opening pays; the first activation paid none. Shape: Q-Z3 — in a
long-lived process, is the replay cached or re-run per request?
(`server.py` not yet read.) Q-Z4 — the `step.limit` policy (refusal 708,
"step limit reached"): where is it enforced, and against which zone's
steps? Not yet traced (L3 is where that gets answered).

## The borders — the disciplined checkpoints

B0 (Z0→Z1/Z2/Z3): parsed args, log path, subcommand — no log content.
B1 (Z1→Z2): nothing — decode and construction are independent (which is
why the instruction word's decode can be zone-one cheap). B2 (Z2→Z3):
the tables, K, the policy defaults — the border that matters most for the
launch contract; a cheaper opening is a different choice at B2/B3, and
the deferral must be a named path, not an omission. B3 (Z3→Z4): the
folded state — the fattest border; every guard in Z4 reads it. B4
(Z4→file→Z3/Z5): the file is the border — no in-memory handoff from
submit to view. B5 (Z3→Z5): the folded state, rebuilt by Z5's own replay.
B6 (Z1↔Z5): a decoded header alone — the cheapest border (a lens is
arithmetic: mask bits, don't re-read payloads). B7 (Z1→Z4): the decoded
header + canonical body. B8 (within Z4): derived F/S/O → the 500 check;
slots, births, link → guards; `used_grant` → effect.

## The granularity ladder — how deep the walkthrough goes

L1 zones (Z0–Z5) — the level the launch contract selects over. L2
sub-zones (Z0.1–Z5.4) — this walkthrough; the level admission rules are
written at. L3 operations — individual calls and checks inside a
sub-zone (not enumerated; where a per-operation cost table would be
built). L4 bit level — the 30-bit header layout, the extended 60-bit
form, the XOR-fold 10th symbol, the alphabet index mapping, the delta's
14-bit range — **rock bottom for the design**. L5 byte level (UTF-8,
newlines, hex-text hashes, canonical JSON byte rules). L6 OS/syscall
(read/write, page cache, process spawn, signals). L7 hardware/chip
(ordering, cache lines, SHA-256 acceleration, disk write ordering).
