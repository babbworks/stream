# Bridge records for adapters

An adapter is a bridge. No adapter code without its bridge record here,
named `AD-nnn.md` matching `../adapters.csv`.

Each bridge record declares:

- **Purpose operation** in operator language (what the floor means).
- **Compilation**: coordinate/verb, phase, roles, grant required, data
  carried, for every candidate act the adapter can propose.
- **Mapping table**: observation -> candidate act / digest anchor / ignore,
  versioned. A mapping change is itself recorded; old entries are never
  silently reinterpreted.
- **Declared loss**: what the observation cannot carry (identity,
  intent, physical truth) and where that loss is made visible.
- **Refusals**: every refusal case, with expected kernel verdict.
- **Attestation boundary**: what the edge node can honestly claim, and
  what the wire cannot prove.
- **Evidence**: trace fixtures and conformance vectors, linked.
- **Atomicity**: whether batches are partial-outcome (default) or
  declared atomic in this record. The declaration lives here, not as an act.
