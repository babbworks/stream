# Edge scenarios awaiting an explicit mapping

These are scenario definitions, **not encoded fixtures** and not claims that the current reader supports them. The two executable single-journal probes are in `verify_edges.py`.

## Late-arriving observation

A tool act occurs at 10 seconds but is learned at journal position 9, after an event occurring at 20 seconds at position 8. At prefix 8, historical knowledge excludes the late observation; at prefix 9, it includes the observation with its original occurrence time, if the representation can substantiate that distinction. Expected: prefix-based views differ; a reader must not silently rewrite the earlier prefix. Open mapping: distinguish occurrence and journal time under the selected version, including admissible ordering and provenance. Do not backdate a single time-anchor line as a substitute.

## Multiple journals and coincident timestamps

Journal A records begin A1 at 10; journal B independently records begin B1 at 10. A and B later record their own ends. Expected: a combined view retains both journal identities and per-journal positions; equal clock times alone do not establish a cross-journal causal order. Open mapping: identify both prefixes, clock comparability, cross-journal links and ordering guarantees.

## Correction or retraction

At an early prefix, a recorded observation says 5 units; a later accepted entry explicitly adjusts or retracts it, according to a supported correction mechanism. Expected: the earlier prefix retains its earlier knowledge, and a later calculation applies the declared correction semantics and exposes the source and correction. Open mapping: choose a supported relation and precise accepted-record sequence; a `retire` of an in-progress item is a different case and is already probed separately.

## Unmatched end and refusal

An end cites a position that does not contain a live begin. The executable probe expects reader refusal 603. A future persistent-refusal fixture should separately verify the stored refusal framing, address accounting, replay and inability to count the refused record as accepted evidence.
