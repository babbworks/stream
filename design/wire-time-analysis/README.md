# Wire and time analysis

Owner-launched foundational analysis, 2026-12-12: header check bits,
anchor/validity/reversal/cadence/sample interaction, encoding census, and
seal/fuzz limits.

Standing: **proposal and measured baseline, not spec.** Nothing here changes
the wire format, kernel, Reader, compact-header draft, or a decision. The
header-check recommendation requires an owner disposition and a wire-version
amendment before implementation. Minute findings are FND-076 to FND-084 in
the Findings Register; parallel foundational lanes may require renumbering on
merge.

Regenerate all data:

```sh
python3 design/wire-time-analysis/scripts/wire_time_probes.py
```

## Contents

| File | Rows | What it holds |
|---|---:|---|
| `data/encoding-census.csv` | 22 | allocated/reserved surfaces, canonical rules, integrity coverage |
| `data/wire-vector-census.csv` | 13 | W01-W13 bytes, entries, fact forms, controls, check overhead |
| `data/header-check-options.csv` | 7 | status quo, parity, CRC-2, entry/fact CRC-8, seals, compact text |
| `data/header-check-vectors.jsonl` | 10 | proposal prefix vectors, current versus proposed behaviour |
| `data/corruption-probes.csv` | 17 | exhaustive flips, truncation, reseal, rollback, segment state, bounds |
| `data/time-probes.csv` | 24 | validity, bootstrap, shape, cadence, context, reversal, batch |
| `data/summary.json` | 1 | machine-readable headline counts and recommendation |

## Headline

1. **Recommend one parity bit for explicit binary headers in wire version
   2.** Put even parity in header byte 2 bit 0, computed over the lead byte,
   header byte 1 low seven bits, and header byte 2 bits 7-1. Keep header
   byte 1 bit 7 reserved zero. Verify immediately after reading the header,
   before mask, values, links, extras or kernel submission; proposed refusal
   129 for mismatch. This costs zero bytes and preserves one reserved bit.
2. **Parity is localisation, not integrity.** It covers only explicit-header
   facts. Context, move and inherited facts have no header bytes; payload,
   links and extras remain seal-only. A lead H-bit flip escapes the header
   parser entirely. Double-bit prefix errors miss parity. The seal remains
   the integrity mechanism.
3. **Sealed corruption detection is strong in the tested log; unsealed
   corruption is not.** Exhaustive single-bit flips in a 286-byte sealed
   sample log: 2,288 flips, decoder accepted 0. The same log unsealed at
   221 bytes: 1,768 flips, decoder accepted 1,080 and kernel all-accepted
   530. Header parity narrows only the explicit-prefix part of that exposure.
4. **Seals do not prove completeness, freshness or authenticity.** Clean
   truncation at item boundaries decodes as a shorter log. A tampered anchor
   with a recomputed seal accepts. Presenting only the first sealed segment
   of a two-segment log accepts. Witness, signing or chain exchange remains
   the missing layer.
5. **Time is three separate notions.** Entry delta and context cadence order
   or label facts; only anchor entries move the authority clock. Validity
   windows read the anchor clock only. A delta of 10^12 does not expire a
   grant. Cadence does not create an absolute or cumulative reading time in
   the current Reader view.
6. **Anchor bootstrap and shape are under-guarded.** A limited anchor grant
   can set the first clock arbitrarily because first advance is computed as
   zero. Negative epoch seconds accept. Sample, begin, pending, reported
   and other-subject anchor shapes move the clock because bookkeeping routing
   keys on relation `is` plus kernel property `time`, not the spec c34 shape.
   Reported-anchor fence overlap is already FND-074.
7. **Reversal has two truths that must stay labelled.** Reversing an earlier
   anchor while a later anchor remains live leaves the kernel clock at the
   later anchor; Reader support marks the dependent later entry unsupported
   under the rewound clock. Kernel verdicts/effects are retained. Reversing
   the latest anchor rewinds the kernel clock to the previous live anchor.

## Encoding census

W01-W13 total 3,721 bytes, 52 entries and 71 facts: 50 explicit-header, 3
context, 2 move and 16 inherited facts. Explicit-header parity therefore
adds 0 bytes. A CRC-8 trailer would add 52 bytes per-entry (1.40% on these
vectors) or 71 bytes per-fact (1.91%), but the small-entry cost is the real
constraint: 25% on the 4-byte W02 settlement and 16.7% on a 6-byte W03
reading.

Allocated and reserved space is uneven:

- Control leads: 6 allocated, 122 refused.
- Fact lead: all 7 flags allocated.
- Explicit header: 128 cells, 4 phases, estimate, 16 role sets, 2 reserved
  bits.
- Mask and context mask: 4 role bits allocated, 4 reserved bits each.
- Move byte: 3 allocated bits, 5 reserved bits.
- Link kinds 0-8 allocated, 9-15 reserved.
- Extras bits 0-15 allocated, higher bits reserved.
- Typed value tags 0-5 allocated, 6+ reserved.
- Ref tags: all 4 allocated; back-reference role 7 reserved.

Canonicality is partial. Varints must be minimal and text NFC, but the same
logical fact can be spelled through explicit/context/move/inherited headers,
default or explicit masks, carried or inherited values, decimal scales,
int versus decimal typed values, link order/duplicates, context redefinition,
fact grouping and seal frequency. Entry digest is therefore a spelling
digest, not a logical-fact digest. That may be intended, but it must be named
before digest equality is used as semantic equality.

Measured bound gaps:

- Spec varints stop at 2^63-1; codec accepts to 2^70-1 and refuses 2^70.
- Spec entry bound is 65,536 bytes; a 70,014-byte entry decodes and accepts.
- Step extra above 18 raises 710, unlike neighbouring reserved values at 122.
- Context users inherit header, values, mask, cadence and recorder, but not
  `src`; a reported context reading without its own src refuses 701. W03's
  6-byte readings are therefore wire-compact but not kernel-accepted as
  reported samples without an added src extra.

Segment/control state machine gaps measured in `corruption-probes.csv`:
segment open without sealing the previous segment accepts and leaves the
first segment outside the later seal; entry before segment accepts; seal
without segment accepts; double seal accepts; arbitrary refusal journal
record accepts. Batch open at seal correctly refuses 127. These need explicit
state-machine disposition, not silent reliance on encoder habits.

## Header check proposal

Owner direction on 2026-12-12 requires a header check. That supersedes the
v0.1c d-011 position for proposal purposes; d-011 said check bits were moot
because the header is byte-aligned and seals provide integrity. The proposal
below is the smallest change that satisfies the direction without pretending
to replace seals.

### Recommended wire version 2 rule

- Preamble wire version becomes 2. Version 1 readers refuse version 2 at the
  preamble; version 2 readers refuse version 1 unless a migration reader is
  explicitly specified.
- For every explicit-header fact, header byte 2 bit 0 is even parity over:
  lead byte, header byte 1 bits 6-0, and header byte 2 bits 7-1.
- Header byte 1 bit 7 remains reserved and must be zero, refusal 122.
- Writer computes parity deterministically. Reader verifies parity as soon
  as the two header bytes are read, before interpreting mask, values, time,
  links, extras or submitting to the kernel.
- Parity mismatch is proposed refusal 129, distinct from reserved-value 122.
- Context, move and inherited facts carry no header check in this proposal.
  Their lead bytes and payloads remain protected only by seal, kernel guards,
  or an optional entry-check profile.
- Migration is re-encode, not reinterpretation. Positions, Register indices,
  verdicts and logical state should be preserved; entry digests and seal
  chains change wherever parity flips header byte 2. About half of explicit
  headers are expected to change.

Why parity over CRC-2: CRC-2 uses both reserved bits and catches some
double-bit prefix errors (176 of 253 double-bit patterns in the 23-bit
codeword; 77 miss), but it still covers explicit headers only and still
leaves payload and non-explicit facts to the seal. Parity catches every
single-bit flip in the protected prefix, preserves the last reserved header
bit as an escape, and keeps the rule teachable. If the threat model is
multi-bit corruption before seal, the honest answer is an entry CRC or more
frequent seals, not a second header bit.

### Options

| Option | Size | Coverage | Main limit | Standing |
|---|---:|---|---|---|
| Status quo seal only | 0 | sealed bytes | unsealed prefix exposed; late localisation | reject, contrary to owner direction |
| Parity bit explicit header | 0 | lead plus explicit header | payload/context/move/inherited uncovered; double-bit misses | recommend |
| CRC-2 explicit header | 0 | lead plus explicit header | consumes both reserved bits; still explicit-only | hold |
| CRC-8 per entry | 1 byte/entry | whole entry | small-entry cost; framing/digest change | optional profile |
| CRC-8 per fact | 1 byte/fact | whole fact | highest small-fact cost | reject baseline |
| More frequent seals | 98 bytes/segment | sealed segment | contexts reset; delayed; rollback remains | complement by policy |
| Compact text parity | 0 chars if delta shrinks | text header | does not satisfy binary check | separate profile decision |

Compact text remains separate. Short header has no check and rests on seal;
extended header has a 6-bit XOR fold that detects single-character changes
reliably but can cancel on multi-character changes. Do not spend binary
reserved bits to repair the text profile, and do not claim binary parity
covers text headers.

### Settling tests for the amendment

1. Exhaustive explicit-header field space: 128 cells x 4 phases x estimate x
   16 role sets, with representative lead flags; writer parity and reader
   acceptance agree.
2. Every single-bit flip in lead plus header prefix refuses, by parity 129,
   reserved 122, control refusal, or documented H/top-bit reinterpretation.
3. Double-bit prefix flips are counted and disclosed as parity misses; sealed
   versions refuse 202.
4. Context, move and inherited facts are explicitly tested as uncovered by
   header parity and covered only at seal.
5. W01-W13 and native vectors re-encoded to wire version 2 preserve positions,
   Register size, verdicts and end state; digests/chains are expected to
   change and are republished as version-2 vectors.
6. Mixed version logs refuse at preamble; no segment-level version mixing.
7. Second implementation reads version-2 vectors before freeze. Rust remains
   unverified in the current record, so this is not yet satisfied.

## Corruption and seal limits

The existing wire fuzz generates sealed logs and samples single-bit flips;
this pass exhaustively flips one accepted sample log. Sealed result is clean:
0 decoder acceptances in 2,288 flips. Unsealed result is the exposure:
1,080 of 1,768 flips decode, 530 remain kernel all-accepted, and 551 change
the verdict signature. Most sealed refusals are 202 seal/chain mismatch;
structural refusals still occur first for many header/control flips.

Truncation is clean at every item boundary, including empty input, preamble
only, segment only, each entry boundary and seal. That is correct for a
streaming reader only if completeness is supplied elsewhere. A log consumer
that needs finality must require a seal, a witnessed chain, a signed head,
or an application-level close record. The current format does not by itself
distinguish a complete short log from a truncated long one.

Refusal journal records are not self-authenticating. An arbitrary position,
digest and code decode and are accepted by the kernel run as a control item.
Only a later seal binds the refusal record into the segment hash, and even
then a resealed rewrite is self-consistent. Refusal evidence needs the same
witness story as entry evidence.

## Time model

| Notion | Written where | Kernel effect | Reader meaning |
|---|---|---|---|
| Entry delta `t` | T flag varint, or context cadence | none on authority clock | ordering/label only in current view |
| Context cadence | context extra | fills missing `t` for facts in context-named entries | repeated delta, not absolute time |
| Anchor time | bookkeeping entry m int | sets authority clock | validity and anchor-limit reference |
| Grant validity | valid extra from/until | grant live only inside window on anchor clock | authority window, not wall-clock proof |
| GENESIS time-unit/tz/clock | genesis extra | not parsed for conversion | labels only in native kernel |

Measured interactions:

- Windowed grant with no clock is dead, including `valid.from = 0`. Bounds
  are inclusive. Empty valid object is live with no clock. Inverted window
  is stored and never live.
- Anchor grant limit bounds advance from the previous clock, not bootstrap.
  First anchor can jump arbitrarily. Root anchors are unlimited by design.
- Equal anchor accepts; backwards anchor refuses 203; negative first anchor
  accepts. Spec says seconds since epoch, so negative values need either a
  refusal or an explicit pre-epoch meaning.
- Anchor uses consume on accepted non-root anchor. A unit extra on an anchor
  grant makes the limit unit mismatch the synthetic time unit and refuses
  705 before the 715 limit check. GENESIS `time-unit: ms` does not convert
  anchor seconds, validity seconds, delta or cadence.
- Cadence fills every fact in a context-named entry, including compound
  facts. Explicit `t` overrides, including `t: 0`. A context definition
  compound with an anchor fact still moves the clock; "context entry posts
  nothing" is fact0-only in the native kernel.
- Contexts reset at segment open; authority clock persists across segments.
  Context use after seal/new segment refuses 128.
- All-or-nothing batch rollback also rolls back anchor clock effects.
- Reversing the latest anchor rewinds to the previous live anchor.
  Reversing an earlier anchor while a later anchor remains live does not
  rewind the kernel clock; Reader support marks dependent entries
  unsupported under the excluded-anchor clock. Both records must be shown
  without collapsing one into the other.

Sample phase remains a gauge reading: it posts no quantity effect, but it is
not outside authority, uses, derivation or fence rules. Cadence makes sample
streams compact only if the context inheritance question is settled. At
present a reported sample context does not pass `src` to readings, so each
reading must carry src or refuse 701. If src inheritance is intended, it is
a spec/codec amendment with authority consequences: the source becomes part
of context definition, not each reading.

## Amendment batches proposed

A. **Header check:** wire version 2 parity rule, refusal 129, vectors,
   migration and second-implementation gate.
B. **Segment state machine:** require segment before entries, seal before
   next segment, no seal without open segment, no double seal, refusal
   journal validation or explicit arbitrary-control standing.
C. **Bounds and canonicality:** varint bound, entry-size bound, step refusal
   family, decimal/link/spelling digest meaning, context src inheritance.
D. **Anchor shape and bootstrap:** c34/phase/subject enforcement, negative
   epoch disposition, first-anchor limit or explicit bootstrap exemption,
   anchor unit-extra and GENESIS time-unit semantics.
E. **Validity and reversal presentation:** empty/inverted valid windows,
   no-clock windowed grants, support-versus-kernel clock labelling in Reader.
F. **Completeness:** seal cadence policy, witnessed/signed chain head, or
   explicit statement that STREAM logs are prefix-valid and finality is
   external.

Each batch needs evidence, options, recommendation, settling vectors,
reversibility and spec sections in the Draft Spec Amendment session. This
folder supplies evidence and a recommendation for batch A; it does not adopt
any batch.
