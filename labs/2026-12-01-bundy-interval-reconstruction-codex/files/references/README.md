# Bundy source pack

This folder keeps the main material needed to study Bundy and its Reader dependencies close to the lab. `source-pack/` contains curated snapshots; the upstream repositories remain authoritative. Every snapshot is pinned to a repository revision and SHA-256 digest in [`source-pack/manifest.json`](source-pack/manifest.json).

## How to read the pack

1. Start with the current STREAM v0.1b spec, lens register, and Bundy draft. These describe the target and proposed method.
2. Read the round-14 Python Reader snapshot beside the lab's [compatibility finding](../notes/round14-reader-compatibility.md) and [occurrence-time trace](../notes/occurrence-time-trace.md). The snapshot is historical evidence for the interface issue, not a current Reader contract.
3. Use Workwarrior and Workwarrior Standard files as historical prior art. Their implementation details do not define STREAM's method.
4. Use the synthetic-workload sources to reproduce or extend the fixtures. The Bundy lab's existing fixtures are retained; matching source copies are documented as such.
5. The MAKE operations bridge is an adjacent consumer example, not evidence about time-punch pairing.

## Snapshot rules

- The source repository and path are recorded per file; no snapshot silently replaces its source.
- Hashes allow a later reader to detect changes or a damaged copy.
- A future refresh should add a new snapshot revision or replace this pack only with an explicit lab note describing the change.
- The pack is for research and review. It does not adopt a Bundy method, settle an owner question, or claim compatibility.
