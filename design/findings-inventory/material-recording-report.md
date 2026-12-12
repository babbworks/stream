# STREAM v0.1d-alpha — material functioning and recording issues left unaddressed

| | |
|---|---|
| Date | 2026-12-12 |
| Standing | Opinionated analysis and proposal. Nothing here is adopted spec; only the owner records decisions. |
| Subject | Issues the v0.1d-alpha draft (`spec/versions/v0.1d-alpha.md`) deliberately deferred, partially addressed, or cannot yet prove, restricted to those material to the functioning of the spec and the recording of entries. |
| Evidence | Findings inventory and milestone report in this folder, alpha companion choices A1–V1, atlas, signatures, state/authority map, frame fence, phase pairing, crash/dead-site, wire/time, dataset three-layer base. Finding ids cited bare (FND-001 form). |
| Companion file | `material-issues.csv` — one row per issue: severity, recording impact, options, recommendation, settling test, owner gate. |

## Contents

- [How to read this report](#how-to-read-this-report)
- [The twelve issues at a glance](#the-twelve-issues-at-a-glance)
- [1. Deference acknowledge lifecycle](#1-deference-acknowledge-lifecycle)
- [2. Header parity leaves most of the entry uncovered](#2-header-parity-leaves-most-of-the-entry-uncovered)
- [3. Seals prove prefix integrity, not completeness or finality](#3-seals-prove-prefix-integrity-not-completeness-or-finality)
- [4. Canonical spelling versus logical identity](#4-canonical-spelling-versus-logical-identity)
- [5. Case folding for names](#5-case-folding-for-names)
- [6. Genesis unit and P12, log records acts not calculations](#6-genesis-unit-and-p12-log-records-acts-not-calculations)
- [7. d-093 bind and peer-pin reversal](#7-d-093-bind-and-peer-pin-reversal)
- [8. No alpha kernel, no alpha vectors, Rust parity unverified](#8-no-alpha-kernel-no-alpha-vectors-rust-parity-unverified)
- [9. Dataset layer 3 gaps](#9-dataset-layer-3-gaps)
- [10. Outside identity is profile-enforced, not kernel-enforced](#10-outside-identity-is-profile-enforced-not-kernel-enforced)
- [11. Migration reports stricter shapes, it does not repair them](#11-migration-reports-stricter-shapes-it-does-not-repair-them)
- [12. Performance at recording scale is unmeasured](#12-performance-at-recording-scale-is-unmeasured)
- [Appendix — reader and utilization issues excluded](#appendix--reader-and-utilization-issues-excluded)
- [Recommended sequence](#recommended-sequence)

## How to read this report

The alpha closed the recording seams it claimed: refusal totality,
authority amend/uses/validity, frame tag-and-filter, two-axis phase
pairing, wire bounds, anchor shape. What remains material is not the
coordinate core. It is completeness, identity, one authority lifecycle,
and proof. Each issue below is explained twice: **plain terms** first —
what a person recording entries would notice — then **technical terms** —
the exact mechanism, codes, and state involved. Options, a labelled
recommendation, the test that would settle it, and the owner gate follow.

Severity scale, recording-centred:

| Severity | Meaning |
|---|---|
| S1 | Blocks trustworthy recording or any conformance claim until resolved. |
| S2 | Changes acceptance, identity, or authority in identifiable entry shapes; recording works, but some logs mean less than they appear to. |
| S3 | Scale or proof risk; recording works at measured sizes, unproven beyond them. |

> [!IMPORTANT]
> Material here means: the issue can change whether an entry is accepted,
> what state it leaves, what a log proves, or whether two implementations
> agree. Issues that only change how a recorded log is viewed, composed,
> or applied to a sector are listed in the appendix and excluded from the
> twelve, however valuable they are.

## The twelve issues at a glance

| # | Issue | Severity | Recording impact in one line | Alpha standing |
|---|---|---|---|---|
| 1 | Deference acknowledge lifecycle | S2 | A delegate cannot actually hold an over-act pending; it is only marked. | Deferred, advisory warnings 950–952 |
| 2 | Parity uncovered forms | S2 | Corruption in payload and most fact forms is seal-only until sealed. | Stated limit of wire v2 |
| 3 | Seal finality and witness | S1 | A sealed log proves a prefix, never that nothing followed. | Prefix-valid; witness external, undefined |
| 4 | Canonical spelling identity | S2 | Same logical fact, many byte spellings, many digests. | Spelling digest; writer profile only |
| 5 | Case folding for names | S2 | `book:Ops` and `book:ops` can strand value if treated as two names. | Decided not case-sensitive; mechanism freeze |
| 6 | Genesis unit and P12 | S2 | First quantity and what the log records are still open at the root. | Freeze items |
| 7 | d-093 bind/peer-pin reversal | S2 | Trust anchors can be set but not cleanly unset. | Open; kernels refuse 601 |
| 8 | Kernel, vectors, Rust parity | S1 | Alpha is text; nothing yet proves two implementations agree. | Conformance suites specified, not run |
| 9 | Dataset layer 3 gaps | S2 | Whole entry shapes have never been replayed at scale. | Expected-not-measured |
| 10 | Outside identity enforcement | S2 | One catch-all outside book collapses all counterparties. | Profile rule; kernel cannot enforce |
| 11 | Migration stricter shapes | S2 | Some v0.1c logs cannot become v0.1d logs at all. | Report, not repair |
| 12 | Performance at recording scale | S3 | Replay cost at 100k/1M entries is unknown. | Budgets proposed, harness absent |

---

## 1. Deference acknowledge lifecycle

**Plain terms.** STREAM lets a senior authority delegate an area to
someone and say: acts from above the delegate, inside that area, need the
delegate's acknowledgement before they count. In the alpha that promise
is not kept by the machine. The over-act is recorded, accepted, and
flagged with a warning; the delegate can annotate afterwards, but cannot
hold the act pending. Anyone recording under an `acknowledge` policy gets
a weaker guarantee than the policy name suggests.

**Technical terms.** Deference (d-069) marks a delegated area. The alpha
keeps warnings 950 (act inside delegated area from above), 951 (reason
required by GENESIS policy), 952 (acknowledge policy), and Reader
annotation awaiting-acknowledgement until an `acknowledges` link arrives.
It explicitly defers the pending-until-acknowledged lifecycle: the kernel
holds no pending acknowledgement state (alpha §6.6, FND-060, the single
partial disposition in Appendix B). Implementing it means a second
pending lifecycle beside the §8 item axes, interacting with batches,
seals, reversal, and frame filtering.

**Recording impact.** Acceptance semantics: an entry that v0.1c text
implied would wait, in fact lands immediately with full effect. Authority
state diverges from policy text unless the alpha's honest deferral is
read.

**Options.** (a) Implement pending acknowledgement in v0.1d: kernel state,
expiry or refusal path, batch and seal interaction specified. (b) Keep
advisory through v0.1d, rename the policy value so it does not promise
blocking. (c) Remove `acknowledge` from GENESIS policy until implemented,
so no log can claim it.

> [!TIP]
> Recommendation: (b) for v0.1d, (a) as a named v0.1e candidate. The
> release is seam-closing; adding a second pending lifecycle now reopens
> exactly the state/effect class of defect phase pairing just closed.
> But the policy value should be renamed or documented at the GENESIS
> site, not only in §6.6, so a log author cannot miss it.

**Settling test.** Warning vectors 950/951/952 plus a negative vector:
no test may assert kernel pending state under advisory standing; if (a)
is chosen later, acknowledgement lifecycle vectors across batch, seal,
and reversal boundaries.

**Owner gate.** Companion B5: defer versus implement pending.

## 2. Header parity leaves most of the entry uncovered

**Plain terms.** The new header check is a spell-checker for the first
two bytes of some entries. It catches a single flipped bit there,
immediately, before the entry is interpreted. It does not check the
amount, the names, the links, or most compact entry forms at all. Until
a segment is sealed, damage elsewhere in an entry can be accepted as a
different, valid entry.

**Technical terms.** Wire version 2 even parity in header byte 2 bit 0
covers lead byte, header byte 1 bits 6–0, header byte 2 bits 7–1;
mismatch refuses 129 before mask, values, time, links, or kernel
submission (alpha §3.1, FND-083, FND-090). Uncovered: payload, context,
move, and inherited facts (no header bytes), double-bit prefix errors,
and an H-bit flip that escapes header parsing. Measured unsealed
exposure: 1,768 single-bit flips, decoder accepted 1,080, kernel
all-accepted 530; sealed sample 2,288 flips, decoder accepted 0.

**Recording impact.** Integrity before seal is partial and
shape-dependent. Inheritance is the compression story of the wire census
(16 of 71 facts inherited), so the most compact logs have the least
header cover. Parity localises corruption; it is not integrity.

**Options.** (a) Parity as alpha, seal cadence bounds exposure. (b) CRC-2
in both reserved bits: catches 176 of 253 double-bit prefix patterns,
consumes the last escape bit, still no payload cover. (c) CRC-8 per
entry profile: +1 byte per entry, 1.40% on the census but 25% on a
4-byte settlement. (d) More frequent seals only, no header check —
contrary to the owner's direction for a header check.

> [!TIP]
> Recommendation: (a), with cadence treated as part of the same decision.
> Parity plus a stated seal cadence is cheaper than CRC-8 and honest
> about its limits; CRC-2 spends the final reserved bit for partial
> double-bit cover and still leaves payload to seals.

**Settling test.** Exhaustive explicit-header field-space parity
agreement (128 cells × 4 phases × estimate × 16 role sets), prefix-flip
suite with documented reinterpretations, double-bit misses counted and
disclosed, uncovered forms tested as seal-only.

**Owner gate.** Companion A1 parity versus CRC-2 versus CRC-8 profile,
with A5 cadence.

## 3. Seals prove prefix integrity, not completeness or finality

**Plain terms.** A seal proves the entries before it have not been
altered. It does not prove they are all the entries there were, that the
log is current, or that the sealer was who you think. Cutting a log
cleanly at a segment boundary gives a shorter log that verifies
perfectly. Rewriting and resealing gives a self-consistent log. Anyone
accepting a sealed STREAM log as complete is trusting something outside
the format.

**Technical terms.** Seal hash and chain as v0.1c §2.8; mismatch refuses
202. Clean truncation at an item boundary decodes as a shorter log,
resealed rewrite is self-consistent, an earlier sealed segment alone
accepts (FND-084). The alpha states prefix-validity, requires GENESIS
`seal.max-entries` (recommended at most 256) or time bound with policy
refusal 800 beyond cadence, and puts finality on an external witnessed
or signed chain head — peer pin, bind, or application close record —
without defining that witness format (alpha §3.5).

**Recording impact.** This is the largest gap between what recording
appears to prove and what it proves. Every consumer needing completeness
must currently invent its own witness convention; two consumers can
accept different prefixes of the same log, both correctly by the spec.

**Options.** (a) Define a witness record in-format: signed chain head,
key declaration, close semantics. (b) Standardise an external witness
profile: what a witness statement contains, without new wire records.
(c) Leave finality entirely to applications, stated as non-goal.

> [!CAUTION]
> Recommendation: (b) for v0.1d, (a) only if a real consumer needs
> in-log finality. A witness profile is a page of specification; signed
> heads in-format are a key-management design. But (c) alone leaves the
> most common consumer question — is this log complete — answered
> differently by every application.

**Settling test.** Truncation-at-every-boundary suite asserting prefix
acceptance is labelled, reseal-tamper and rollback vectors, cadence
refusal vector, and a witness-profile verification vector once the
profile is written.

**Owner gate.** Companion A5 cadence number and witness form.

## 4. Canonical spelling versus logical identity

**Plain terms.** The same fact can be written many ways: spelled out in
full, inherited from context, moved, abbreviated. Each spelling has a
different fingerprint. So fingerprints identify byte strings, not facts.
Anyone deduplicating, caching, or witnessing by fingerprint alone will
treat the same fact as several facts, or miss that two logs record the
same act.

**Technical terms.** Entry digest is SHA-256 of entry bytes, a spelling
digest (alpha §3.4, FND-085). Spelling axes: explicit/context/move/
inherited headers, default or explicit masks, carried or inherited
values, decimal scales, link order, context redefinition, fact grouping,
seal frequency. Semantic identity is position and fact index `pos.fact`;
identity of an identity is its birth path. The alpha defines a canonical
writer profile (minimal varints, NFC text, mask only when non-default,
links ordered by kind/distance/fact index, no context redefinition
within a segment) but readers must accept non-canonical spellings;
canonicality is not a second acceptance semantics.

**Recording impact.** Identity semantics for every downstream system:
dedup, witness, caching, cross-log comparison. The alpha names the
distinction; it does not give consumers a logical-fact digest.

**Options.** (a) Spelling digest plus canonical writer profile, as alpha.
(b) Logical-fact digest: canonical logical encoding of every inheritance,
mask, scale, and grouping choice — a second format to specify, implement
twice, and keep in agreement. (c) Require canonical spelling at decode,
refusing non-canonical logs.

> [!TIP]
> Recommendation: (a). Position and birth path already provide semantic
> identity inside a log; a logical digest buys cross-log fact equality at
> the price of a parallel format. Revisit only if a consumer demonstrably
> needs cross-log dedup by fact.

**Settling test.** Spelling-variant vectors (explicit/context/move/
inherited, mask variants, link order) asserting same verdict and end
state with different digests; canonical writer output pinned by golden
bytes.

**Owner gate.** Companion A4 spelling versus logical digest.

## 5. Case folding for names

**Plain terms.** Names must not be case-sensitive — that is decided:
`book:Ops` and `book:ops` being two different books is a trap that
strands value. But how the machine folds case is not decided, and until
it is, two writers can still create the trap, and two implementations
can fold differently.

**Technical terms.** Owner decision 2026-12-03: names fold to a canonical
case; header alphabet case is unaffected (64 symbols, code not names).
Open mechanism (CS-1): fold at parse, so only canonical spelling is ever
stored, versus compare-folded, storing original spelling and folding on
lookup. The alpha carries this as a freeze item (§15); name resolution,
label packs, and birth-path identity all touch it.

**Recording impact.** Identity: whether a name in a new entry refers to
an existing identity or births a second one. A wrong or divergent fold
splits books, holders, and scopes silently.

**Options.** (a) Fold at parse: canonical form stored, original spelling
lost unless kept as label. (b) Compare folded: original preserved,
every lookup folds, digest spelling varies by case. (c) Refuse
non-canonical case at decode: strictest, breaks existing writers.

> [!WARNING]
> Recommendation: (a) fold at parse, with original spelling retained only
> in label packs. It makes identity a stored fact rather than a lookup
> behaviour every implementation must reproduce identically — the same
> argument as canonical spelling, applied where identity is at stake.

**Settling test.** Name vectors across case variants for birth, lookup,
grant scope, and label display; differential run between implementations
on the same vectors.

**Owner gate.** Freeze item; mechanism choice CS-1.

## 6. Genesis unit and P12, log records acts not calculations

**Plain terms.** Two root questions are still open. What is the first
unit — the thing the first mark counts? And does the log record acts
only, with all calculation re-performed on replay, or may it record
calculated results? Until these settle, the foundation every log stands
on has two undecided joints.

**Technical terms.** Genesis: law-based baseline preferred, kind
universal likely named "kind", unit at genesis unclear — perhaps a word
describing the primitives; first mark is first quantity, unit for example
"cross", amounts derived half/double/+1 in owner direction. P12
candidate, not adopted: the log records acts, not calculations;
calculations are performed by the kernel and re-performed on replay;
writing calculations to the log would imply a precoded format. The alpha
carries both as freeze items (§15) and builds on GENESIS policy with no
kernel defaults (d-050).

**Recording impact.** Foundational semantics: what a quantity is at the
root, and whether a recorded number is an act or a claim about a
computation. Either decision, taken later and differently, reinterprets
every log written before it.

**Options.** Genesis unit: (a) name the unit at genesis by policy, (b)
unit derived from primitives, (c) leave unit-less until first declared
unit. P12: (a) adopt acts-only, calculations never recorded as facts,
(b) allow recorded calculations as reported claims, promoted like other
reports, (c) leave candidate, decide at freeze with dataset evidence.

> [!IMPORTANT]
> Recommendation: decide P12 before genesis unit. Acts-only is the
> stronger invariant and constrains what genesis must express; the unit
> question is then naming inside a settled frame. Option (b) for P12 is
> already expressible through the reported frame, which is an argument
> the kernel needs no calculation record of its own.

**Settling test.** A genesis worked example replayed end-to-end under
each option, showing first quantity derivation; a recorded-calculation
scenario showing whether reported frame plus records promotion covers it
without new kernel state.

**Owner gate.** Freeze items, owner direction.

## 7. d-093 bind and peer-pin reversal

**Plain terms.** A log can declare trust anchors — this peer, this bound
identity — but cannot cleanly undeclare them. If a peer key is
compromised or a binding was wrong, the recording system has no agreed
way to take it back; current kernels simply refuse the reversal shape.

**Technical terms.** d-093 open; bind/peer-pin reversal refused 601 by
kernels, while anchor reversal exists (μ alone citing a live anchor,
root or granter, 602 on second reversal, d-092). Alpha §6.8 requires
bind, peer pin, and issuer declaration in their §2.3.1 instant enacted
shapes and carries d-093 open in §15. Open sub-questions: who may
reverse, whether reversal is prospective only, and how Reader support
marking treats entries that relied on the reversed pin — the same
two-clock problem anchor reversal already poses.

**Recording impact.** Authority and trust state: a mistaken or
compromised trust declaration is permanent in effect, or reversed by
convention outside the spec.

**Options.** (a) Mirror anchor reversal: μ citing the live bind/pin,
root or declarer, second reversal 602, verdicts retained, support
marking for dependents. (b) Supersession only: new pin replaces old,
old remains as history with no reversal act. (c) Keep refusal, document
trust declarations as irreversible by design.

> [!TIP]
> Recommendation: (a). Anchor reversal already established the pattern —
> verdicts retained, support marked, clock rewound — and trust anchors
> deserve the same honesty. Irreversibility by refusal is the worst of
> the three: it looks like a decision but behaves like an omission.

**Settling test.** Bind/pin reversal vectors: authorised and
unauthorised reversers, second reversal, dependent-entry support
marking, cross-frame attempt refused.

**Owner gate.** d-093, open decision.

## 8. No alpha kernel, no alpha vectors, Rust parity unverified

**Plain terms.** The alpha is a document. No program yet records entries
by its rules, no test suite yet proves the rules can be implemented as
written, and the second implementation has never been verified against
the first. Until that changes, "v0.1d" is a claim about intent, not
about recording behaviour.

**Technical terms.** Alpha §14 defines conformance: same verdicts
(accepted, code, warnings) and same whole end state, across ten required
suites — totality fuzz, crash shapes, authority, fence, phase PPV-01 to
PPV-24, wire parity, anchors/time, Reader labelling, benchmarks, second
implementation. None has run against an alpha implementation, because
none exists. Rust port parity is unverified in the current record; Lean
`lake build` succeeded for v0.1c material with native_decide caveats,
which is not a complete stateful guard proof. Concordance check
repeatedly times out at 100s and is disclosed, never claimed.

**Recording impact.** Total: every other issue in this report is
specification risk; this one is existence risk. Two implementers reading
the alpha today could diverge on amend, fence filtering, or phase
pairing and neither could be shown wrong.

**Options.** (a) Reference kernel first (Python native), vectors as it
lands, Rust differential before freeze. (b) Vectors first from probe
suites, kernel to satisfy them. (c) Freeze text first, implement after —
rejected: freeze without implementation repeats the v0.1c spec-only
features defect (reach, deference) at whole-spec scale.

> [!CAUTION]
> Recommendation: (a) with (b)'s vectors promoted from existing probes
> in the same pass. The probe suites already encode most expected
> verdicts; the kernel work is making them pass under alpha rules, and
> every failure is a spec finding, not just a bug.

**Settling test.** The §14 suites themselves, plus differential
Python/Rust run on every suite; concordance split incremental versus
full so the check completes.

**Owner gate.** Companion tests section; freeze gate is second
implementation agreement.

## 9. Dataset layer 3 gaps

**Plain terms.** The example data STREAM has been tested against does not
contain whole kinds of real recording: refusals in volume, delegation,
batches under load, manufacturing processes, corrections, late entries,
several journals at once. Rules that look sound on the current data may
fail on shapes never replayed.

**Technical terms.** Dataset three layers: layer 1 Reader 33 entries and
52 vectors, correctness seed; layer 2 workshop 9,108 entries and
handoffs 2,327, synthetic v0.1b scale/contact shape, never conformance;
layer 3 gap scenarios expected-not-measured until replayed (FND-014,
FND-030 to FND-034). Known gaps: refusals, delegation, batches,
manufacturing, corrections, late and multi-journal shapes. Replay and
regeneration verdicts are recorded, not re-measured, by owner decision
2026-12-12.

**Recording impact.** Evidence risk on acceptance semantics: amend,
deference, fence promotion, and phase pairing have probe coverage but
not corpus coverage in the shapes real recording produces.

**Options.** (a) Generate layer 3 scenarios per gap, replay under alpha
kernel when it exists. (b) Capture real recording shapes from a pilot
process before generating. (c) Accept probe coverage as sufficient for
v0.1d, layer 3 before sector claims only.

> [!TIP]
> Recommendation: (a) now, (b) before any stream-irl claim. Generated
> gaps are cheap and find kernel defects; real shapes are the only cure
> for synthetic-shape blindness, but they gate sector claims, not the
> seam-closing release.

**Settling test.** Layer 3 generator plus replay manifest: each gap
scenario with expected verdicts, labelled synthetic, curated, or real;
no real data is in the base today and that labelling must survive.

**Owner gate.** Companion G1 triage order.

## 10. Outside identity is profile-enforced, not kernel-enforced

**Plain terms.** Every log needs an "outside" account so quantities
balance when value enters or leaves. If one generic outside account is
used for everybody, all counterparties collapse into one: the log can no
longer say who value came from. The alpha forbids this as a writing
rule, but the machine cannot detect it.

**Technical terms.** Outside book is a boundary account for conservation,
owned by roots, issuer by kind (d-082). The workshop dataset's
`outside:credit` shape — 560 mentions, about 6.15% of subjects, degree
586 at full tier — is the measured catch-all. Alpha §7.6 requires a
distinct outside book per counterparty or source, enforced by
conformance profiles and dataset rules; the kernel has no source notion
on books to enforce it with (FND-008, FND-010, FND-027).

**Recording impact.** Identity and conservation meaning: balances still
sum to zero, but provenance is destroyed at recording time and cannot be
recovered later.

**Options.** (a) Profile enforcement as alpha, Reader concentration
display. (b) Kernel rule: outside books carry a source principal, one per
source enforced at birth. (c) Accept catch-all, document as schema
choice per log.

> [!WARNING]
> Recommendation: (a) for v0.1d, (b) as a candidate if profiles prove
> unenforceable in practice. A kernel source notion is new state touching
> births and derivation; the profile rule plus honest concentration
> display catches the defect where it is created, in writers.

**Settling test.** Profile check on generated logs flagging catch-all
outside books; Reader concentration snapshot; layer 3 outside-split
scenario replay.

**Owner gate.** Companion C5 kernel versus profile enforcement.

## 11. Migration reports stricter shapes, it does not repair them

**Plain terms.** Some existing logs contain entries the alpha now
refuses: missing required roles, reported authority used as enacted,
second promotions, settlements in the wrong phase, inverted validity
windows, oversized entries. Migration will list them honestly. It will
not fix them, because fixing would rewrite history. Those logs stay
v0.1c logs.

**Technical terms.** Migration is re-encode v1 to v2, preserving
positions, Register indices, verdicts on conforming entries, and logical
end state; digests and chains change wherever parity flips header byte 2,
about half of explicit headers (alpha §13). Stricter shapes must be
reported, not dropped or rewritten: absent required roles, cross-frame
amend/under, reported authority or reserves relied on enacted, altered
or second records promotions, begin/sample settlement or undo, end
identity mismatch, terminal citations, inverted validity, non-c34 anchor
shapes, compound context entries, entries over 65,536 bytes, varints
above 2^63−1, segment state-machine violations.

**Recording impact.** Continuity: the archive splits into migratable and
non-migratable logs, and every consumer must know which it holds. The
alternative — silent reinterpretation — would make migrated logs lie
about their history, grandfathering fence leaks as if they had been
fenced.

**Options.** (a) Report-only migration as alpha. (b) Repair migration
with owner-signed correction entries appended, original shapes preserved
and superseded. (c) Grandfather clause: v0.1c shapes accepted under
policy flag in v0.1d readers.

> [!TIP]
> Recommendation: (a), with (b) available per-log by explicit owner
> action. Correction entries are themselves recording acts and belong in
> the log, not in a migration tool's silent rewrite. (c) reopens every
> seam the alpha closed, permanently.

**Settling test.** Migration round-trip vectors, stricter-shape report
golden files per shape class in §13, digest and chain change asserted,
label packs untouched.

**Owner gate.** Companion M1 migration reader scope.

## 12. Performance at recording scale is unmeasured

**Plain terms.** Nobody knows how fast STREAM records or replays at
serious scale: a hundred thousand entries, a million. The design has
good locality properties, and the integrity fixes are each cheap, but
cheap-per-entry is not a measurement. A recording system that cannot
state its replay cost cannot promise archival verification.

**Technical terms.** Measured: wire census 3,721 bytes, 52 entries, 71
facts; parity adds 0 bytes; continuation locality bounds neighbourhood
work; workshop cites form a matching, fan-in 1; contact-disconnected
swaps preserved verdicts and end state 20/20 in narrow vectors.
Unmeasured: throughput, memory at 100k/1M entries, Reader render
latency, seal cadence cost, Rust parity, view computation, layer 3 scale
(alpha §12). Proposed budgets, not measurements: workshop 9,108 replay
under 1s, 100k tier under 10s, peak memory under 512 MB at 100k, Reader
first-render under 2s, seal overhead at 256-entry cadence under 5% of
log bytes. Transitive reach is the one non-O(1) guard and needs its own
benchmark case.

**Recording impact.** S3: recording works at measured sizes. The risk is
operational — seal cadence, reach depth, and end-state size at scale —
and it gates any performance claim, not correctness.

**Options.** (a) Benchmark harness with budgets as CI warnings, then
failures after owner confirms numbers from first measurements. (b)
Budgets as hard gates immediately. (c) No budgets, measure when a
consumer complains.

> [!TIP]
> Recommendation: (a). Budgets set before measurement may be wrong in
> either direction; their function is to force the harness and make
> regressions visible, then be revised from data.

**Settling test.** The harness itself: replay tiers, seal cost at stated
cadence, Reader first-render, end-state size, transitive-reach case, on
stated hardware.

**Owner gate.** Companion P1 budget numbers after first measurements.

---

## Appendix — reader and utilization issues excluded

These are real and some are large, but they do not change whether an
entry is accepted, what state it leaves, or what a log proves. They are
excluded from the twelve by the materiality test, not dismissed.

| Issue | Why excluded | Standing |
|---|---|---|
| View composition, hiding, algebra | Views are computed, never written back (d-085) | Parked, FND-016 |
| Trait set Q3 | Presentation of qualities, not recording semantics | Freeze |
| Partial-order, contact-history, differentiation, predominance views | Reader sketches; contact edges explicit-only if shown | Sketch-only, alpha §11 |
| Reader labelling implementation | Duties specified in alpha §11; unimplemented duties mislead viewers, not the log | Conformance suite 8 |
| Path-schema pilot | Research method, not spec | Held by owner |
| Sector process models, stream-irl | Application claims; need practitioner process first | Parked |
| Two-log juridical/process architecture | Future architecture, KEX-Q002 | Parked |
| Alternative monoids, extensions of the 128 | Future kernel shape, KEX-Q001 | Parked |
| Fold distance, parallel causes, receptivity as kernel rules | Undefined or parked; Reader sketches only | Parked |
| Verb naming affirmation, c117 | Names label acts; signatures and phase already settle behaviour | Affirmation at end |
| BL53 spreadsheet rows, 470 unreviewed | Register review backlog, not recording semantics | Open, unreviewed |
| Register id normalization | Documentation hygiene, FND-098/FND-101 | Owner approval |

> [!NOTE]
> One boundary case deserves stating: Reader labelling duties sit in the
> appendix because the log is unaffected, but a Reader that sums reported
> quantities into owned balances undoes the frame fence for every human
> consumer. Material to trust, not to recording; suite 8 tests it.

## Recommended sequence

1. **Proof first:** reference kernel and §14 vector suites (issue 8),
   promoting existing probes; every failure is a spec finding.
2. **Completeness:** witness profile and cadence decision (issue 3),
   with parity scope settled beside it (issue 2).
3. **Identity:** case folding mechanism (issue 5), canonical spelling
   confirmation (issue 4), outside-identity profile (issue 10).
4. **Authority completion:** d-093 reversal (issue 7), deference
   standing renamed or implemented (issue 1).
5. **Continuity:** migration report goldens (issue 11), layer 3
   generation and replay (issue 9).
6. **Foundations and scale:** P12 then genesis unit (issue 6),
   benchmark harness and budgets (issue 12), naming affirmation at the
   end as already directed.
