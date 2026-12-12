# The dividing line — where design stops and hardware begins

**Status: draft, proposed for owner review. Nothing here is adopted.**
Companion to `notes/zone-map-001.md` (the granularity ladder L1–L7).
Answers: after the bit-ordering work, where does upcoming research return
to deal with the particularities of hardware?

## The line

The dividing line is the **byte boundary**: the point where the design's
unit stops being bits and becomes bytes on a medium.

Above the line — the design owns it, and it is finished at L4:

- the 30-bit header, most-significant-bit-first field order, the
  64-symbol alphabet, the delta's 14-bit range (Z1.3);
- the canonical body as an ordered field map with typed values (Z1.4–Z1.6);
- the refusal vocabulary, the pipeline order, the law checks (Z2.4–Z2.5,
  Z4.1–Z4.8);
- the seal as SHA-256 over bytes (Z4.12).

The line itself is three choices the kernel already made, and they are the
contract the hardware work must hold to:

1. headers are ASCII characters — one byte per symbol, six bits of payload;
2. hashes are hex text;
3. lines are UTF-8 text separated by newlines.

Those three choices make the bit design endianness-free and
medium-independent. A hardware researcher needs to know nothing above the
line except that contract: whatever the layers below do, the bytes that
come back must hash the same (the seal) and decode to the same header (the
alphabet). If a hardware particularity changes a byte, the seal catches it.
That is the verification the hardware work must satisfy.

Below the line — the hardware and OS own it, and it is not designed here:

- byte order in memory, how bytes are laid on disk or on the wire;
- in what order the disk commits bytes, and what a crash leaves behind;
- whether the page cache is warm or cold;
- whether SHA-256 is hardware-accelerated or done in software;
- how the CPU orders instructions and memory accesses, cache lines,
  branch prediction.

## The return addresses — where the research comes back into the map

The line is not a single point; it is a seam, and the research returns at
specific sub-zones. In order of consequence:

1. **Z4.11 file append + Z4.12 seal — durability.** The first hardware
   question. The kernel does no `fsync` and assumes a single writer
   (finding F-Z4.11). What does a crash leave, and what must a launch
   profile demand — `fsync`, directory sync, write-ahead, locking — for
   each operational profile? A farm sensor and a military log will not
   have the same answer. This is where hardware particularity first
   changes a design choice.
2. **Z3.1 file read — the read path.** Cold vs warm page cache, UTF-8
   decode cost, line splitting. The cost of a full replay depends on this
   sub-zone more than on any pipeline stage.
3. **Z2.2 descriptor hash — SHA-256 cost.** Hardware acceleration present
   or absent changes construction cost, and every seal and chain hash
   after it. On a chip without it the 768-comparison law check is still
   trivial, but every hash costs more — the cost model (P6) has to carry
   that as a per-machine parameter, not a constant.
4. **Z1.3 header decode — bit order meets a little-endian machine.** The
   source's bit-shifts are endian-neutral, but the compiled code's loads
   and the transport's byte order are not. The question is whether the
   ASCII-symbol encoding already absorbs that — it does, one byte per
   symbol — and that is exactly why the line sits where it does. If a
   binary spelling (Track A) ever packs bits into bytes directly, this
   sub-zone is where the endianness decision has to be made deliberately
   instead.
5. **Z0.2 interpreter start — process start.** The largest fixed cost of
   a short command. A compiled init utility changes this sub-zone
   entirely; on a constrained machine it may be the whole reason to
   compile.

## The decision rule for what crosses the line

A hardware fact belongs in the launch contract **only if it changes a
profile's choices**; otherwise it is invisible above L4. Cache-line size
does not change any profile choice (invisible). A volatile disk write
cache does (it changes the `fsync` requirement). Absent SHA-256
acceleration does (it changes the cost model's constants). That rule is
the test for whether a piece of hardware research needs to come back up
into the design at all — most of it won't, and that is the point of the
line.
