# Stage D reader evidence: scope and path forward

## Finding

The archived Reader A/B package is useful but is **not** independent conformance
evidence for one frozen STREAM specification. It is a bounded architecture
comparison using the Note 16b transcript, one mark-boundary fixture, selected
refusal/Books probes and a separate discriminator. Its own report says both
readers share the test transcript and expected checks. Reader A uses a bounded
safe positive relational closure; Reader B refuses recursive rules unless a
covering derived definition is supplied and uses a single-parent forest
traversal.

The two readers agree on the checked transcript/forest cases but the deliberate
D2 branching-delegation case separates them: A admits a second delegator and
the subsequent move, while B refuses the second parent in its representation.
That is an observable semantic difference, not an implementation detail.
Both architectures therefore cannot be conformance implementations of one
selected contract unless the spec first defines whether branching delegation
is admitted. The reports do not answer that owner/domain question.

See the [scope matrix](../experiments/context_probe/stage_d_reader_evidence_scope.csv)
for what each artifact proves and what it does not.

## What is absent at Stage D gate scope

- Plan 12's canonical Entry/Fact representation, including ordered facts,
  addresses and fact-level evidence/link contracts;
- a selected full operator-cell language and one shared semantic oracle;
- canonical bytes, hashes, signatures, sealed Segment 0 and durable storage;
- durable accepted/refused outcome journal and deterministic retry/replay;
- full projection deltas and incremental-vs-full-replay parity after every
  prefix;
- actual/possible separation across all relevant projections;
- complete Books initialization, multi-unit, external boundary, conversion and
  aggregate behavior;
- separately produced readers consuming the same frozen contract and
  independently generated adversarial vectors.

The local reports describe tests and transcript outputs from 2026-11-29. This
audit inspected reports, source and saved outputs; it did not rerun tests or
readers. The results are evidence about those archived files, not today's
runtime behavior.

## Path forward for breadth

Three paths remain:

1. **A-style general reference:** preserve bounded safe recursive relational
   rules and finite closure as the semantic oracle. This admits branching
   derivations but carries closure cost and still needs a complete typed
   STREAM contract.
2. **B-style restricted profile:** choose acyclic derived definitions and a
   single-parent forest. It is simpler for that domain but rejects cases the
   A-style semantics admit; use it as the complete language only if domain
   requirements explicitly exclude those cases.
3. **General reference plus verified specialization:** keep the full selected
   relational meaning as the reference and permit forest/path indexes for
   declared restricted subdomains only when they are proven equivalent on
   those subdomains and refuse requests outside their verified envelope.

Research recommendation for the already-articulated breadth: pursue option 3.
It preserves expressive semantics while leaving room for narrower efficient
implementations with explicit capability boundaries. This is not a decision to
use Reader A, a fixed-point engine, or any particular runtime. The contract
must still decide recursion, finite-domain construction, resource limits,
branching/multi-parent support and when a specialized reader may claim
conformance.

## Limits

This closes no Stage D or BKL gate and selects no A/B policy. The source package
is a dated local lab record with no canonical storage profile; counts and
outcomes are taken from its saved reports. No tests/readers were run in this
audit.
