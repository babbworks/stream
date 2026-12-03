# Launch principles — draft 001

**Status: draft, proposed for owner review. Nothing here is adopted.** These
are the principles the launch-paths lab is testing. Each one is written so it
can be checked against the path map (`traces/launch-paths.csv`): a principle
that names no path, no admission rule and no cost is not finished.

## P1. Launch is a sequence, not a moment

Starting Stream is a named, ordered sequence of steps from the command line to
a log ready to accept entries. Every step has a name, a trigger, what it
admits and what it refuses. An unnamed step is an uncontrolled step. The map
is the sequence; the sequence is the map.

## P2. Admission is explicit at every step

Nothing enters unless admitted, at each step, by a stated rule. A step that
cannot decide refuses — with a named refusal code from the spec's vocabulary
(S1, S2), not a crash, not a silent skip, not a default-allow. The refusal
vocabulary is part of the design, not an implementation detail. Refusals take
a position and are journaled in the log itself.

## P3. Submission and replay run the same pipeline

One path, not two. An entry is accepted by the same sequence of stages
whether it arrives now or is read back from disk. A difference between the
submission path and the replay path is a bug, and the map must show where the
two paths are the same code and where they merely claim to be.

## P4. The kernel's identity is its descriptor hash

The kernel is its descriptor (`spec/kernel.descriptor`); its SHA-256 is its
identity, and every log names that hash on its first line. Changing one byte
makes a new kernel. The preamble check is the first admission gate of every
launch, and it is never optional: a log naming another kernel is not opened.

## P5. The math path comes first — and it runs at launch

Before a single log line is read, the reader builds the 128-position tables
and checks the move laws over all 128 values (768 comparisons) and the
operation laws. The derivation — mark, cross, call, the four relations, the
seven binary choices, the coordinate `c = 64F + 32S + 16M + 8O + 2R + D` — is
the root of the path map, not an appendix. A launch that cannot build its
tables cannot trust anything it reads. (Open question: what exactly happens
if a law check fails? It is a kernel defect, not an entry refusal — the map
must name that path.)

## P6. Cost is a design dimension

Every path carries its cost in steps and in compute. Cheap paths (a bitmask
lens over the coordinate, a header-only read) and expensive paths (a full
replay, the law checks, a seal verification) are named as such. The productive
tension is real: conserve steps and compute energy at each step — and some
paths are less concerned with that than others. A path that defers a check
must name the deferral as a path of its own, with its cost and its risk, not
as an omission. Deep-space and military openings may pay for verification
that a farm sensor will not; the difference is a choice between named paths,
not a difference in diligence.

## P7. One command, one behaviour

Subcommands control the exact opening sequence. No hidden defaults, no
behaviour that depends on which machine you happen to be on. Every opening
check is named and can be selected — and a skipped check can only be skipped
by naming the skip, so the skip itself appears in the record. The CLI and the
kernel are designed together: a subcommand is a selection of kernel paths,
and the map shows the selection.

## P8. Language-agnostic by construction

The launch contract is the spec's pipeline (bytes, chain, header, names and
births, derive, links, guards, effect, commit-or-refusal) plus the refusal
vocabulary and the trace events — not any one language's code. The init
utility and the reader will be written in several languages for resiliency
and operational responsiveness; each implementation is indexed against the
spec version it works with. A build is not a version. Two implementations
that pass the same conformance vectors (S11) and emit the same trace events
are the same launch; two that differ have a finding to record.

## P9. Draw from indexes, never copy them

The path map references the spec, the decisions log, the elements register,
the conformance vectors and the reader's register. Copies drift; references
don't. A map row names its source (file, section, line or function) and
carries no duplicate of that source's content.

## P10. Differences are findings

Differences between generations (v0a vs v0.1b) and between implementations
are recorded, not smoothed over. The v0a CLI opens a log without verifying
seals or calling `Entry::check()` on open; the v0.1b reader replays every
line through the full pipeline. That is a finding about what "opening" means
in each generation, and the launch design must decide what it means in the
next one — ruthlessly, at each step, about what is admitted.

## What these principles do not decide

- Which opening checks are mandatory in which operational profile
  (industrial / agricultural / military / deep space). The profiles are a
  later decision; the principles only require that each profile be a named
  selection of paths.
- The multi-language list, or which language is the reference. The contract
  (P8) comes first; implementations are indexed against it.
- Item 11 (header check bits), d-038 (who may write a time anchor), the P1
  contract's open questions, or any other open decision. The launch design
  must not silently settle them; where a path touches one, the row says so.
