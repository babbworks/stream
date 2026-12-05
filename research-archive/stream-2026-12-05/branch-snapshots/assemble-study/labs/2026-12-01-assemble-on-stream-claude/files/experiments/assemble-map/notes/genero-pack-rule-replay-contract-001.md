# Genero Pack rule replay contract (candidate)

## Purpose and evidence status

This note defines a candidate answer to a concrete system risk: the generic
Stream Reader may accept a structurally valid record that violates a
Genero-specific multi-record condition. If Genero interpreters silently apply
different rules, they can show different canonical system state from the same
log.

Stream's source documents give a strong direction, but not an implementation.
`design/stream/authority-and-packs.md` says a Pack is identified by the SHA-256
of its bytes, BIND adopts it, and declarations enter the Register at the BIND
address. Current Packs contain declarations and do not enforce rules. The
Loom v0.1 design recommends that rules run at submission using the same check
as dry-run, that rules judge only entries after their adoption, and that a
changed Pack is a newly BIND-adopted version. It explicitly treats older
entries as historical rather than making them invalid retroactively. Those
rule properties are design recommendations, not current Stream behavior.

The System-admission probe supplies a concrete case. Its candidate Genero
guard requires c8 ADMIT to have prior evidence for the exact release and
collaboration. The generic Reader accepts a c10 owner approval appended after
the c8; the Pack guard evaluates the c8's prior prefix and refuses to use that
later approval. This case passes in run `20261204T101941650514Z`. Both
coordinates keep their exact table nature; ordering is an additional Pack
predicate.

## Candidate evaluation contract

For each Genero record at log position `p`, a conforming Pack evaluator should
receive:

- the exact Stream log identity and immutable prefix ending immediately
  before `p`;
- the Pack hash and the BIND position that made it active for the relevant
  Genero system at `p`;
- the deterministic rule-set/evaluator version named by that Pack;
- the entry at `p`, including its coordinate and bit-derived F/S/M/O/R/D
  nature, operands, evidence links, and separately declared phase.

The evaluator must not read future entries, wall-clock time, unpinned network
state, or ambient machine state. Its result is a deterministic tuple:

`(log_id, position, pack_hash, bind_position, rule_id, rule_version, verdict, evidence_positions)`

The rule declares its failure policy as `refuse` or `flag`. Refusal means the
record is not a member of that Pack-defined Genero projection, even if generic
Stream accepted it; the raw Stream entry remains in history. Flagging preserves
the record in the projection only under the Pack's declared flagged-state
semantics and exposes the reason. A missing or unsupported evaluator must
make the affected Genero projection explicitly unavailable/incomplete; it
must not silently skip the rule or present generic Stream state as canonical
Genero state.

Append-time dry run, append validation, and replay must call the same
versioned predicate over the same prior prefix. A replay result is reproducible
from the log prefix, the adopted Pack hash/BIND position, and the evaluator
implementation identified by that Pack. If those inputs differ, the result
must identify that difference instead of claiming equivalence.

## Version and history rule

At position `p`, use the Pack version active at `p`, not whichever version is
currently installed. A later BIND changes the rules for subsequent entries;
it does not rewrite the earlier verdict or erase earlier history. A later Lens
may separately evaluate old records under a newer analytical method, but must
label that as a new analysis, not as the original admission decision.

When multiple active Packs contribute rules, the Genero system manifest must
pin their hashes and the composition order or conflict policy. Conflicting
declarations must not acquire order-dependent meaning. This is consistent with
the Stream Pack design's recommendation to refuse conflicts; current rule
composition is not implemented.

## Cross-implementation conformance

Each Pack release should ship vectors containing:

1. Pack bytes/hash, BIND position and selected system identity;
2. a fixed log prefix and next candidate record;
3. expected generic Reader result, Pack verdict and canonical Genero
   projection delta;
4. refusal/flag reason and the exact evidence positions consulted;
5. replay result after reopening the same log;
6. a changed-prefix or changed-Pack case whose result is expected to differ.

Two interpreters conform only when they agree on the active Pack set, the
prefix consumed, the verdict and the projection delta for every vector. A
View-only check is insufficient because another writer or replay path could
bypass it. This defines an evaluation contract, not the product shape of a
Reader or a requirement that the current Stream kernel implement Loom rules.

## Machine-readable declaration and shared vectors

The first concrete encoding is JSON under `experiments/assemble-map/packs/`:
`genero-system-admission-v1.json` and `genero-system-admission-v2.json`. The
draft-07 `genero-pack-rules-1.schema.json` checks their shape. Each file carries
a format identifier, system and Pack names, version, evaluator identifier,
rule ID, target coordinate, `on_fail` policy, and typed prior-record
predicates. The SHA-256 is computed over the exact file bytes and that hash
appears in the synthetic BIND history. The v2 declaration explicitly names
the v1 version it supersedes, adds a required c10 approval predicate, and
leaves every c2/c8/c10/c12/c24 header nature unchanged.

`traces/genero-pack-rule-replay-001/history.json` holds the shared ordered
input history. `vectors.json` specifies expected Pack file, admission
position, verdict, refusal reason, consulted positions, projection delta and
replay verdict. Python runs `20261204T103259881718Z` and
`20261204T103655091913Z` evaluate those declarations and vectors. An
independent JavaScript implementation validates both declarations against the
schema, rejects an unknown field, and matches their Pack hashes and all three
expected outcomes in run `20261204T103733143084Z`:
v1 admission accepts, v2 admission with prior approval accepts, and v2
admission without approval refuses without changing membership. Both compute
the same fixed nature for the involved 128-table positions.

This is now a cross-language candidate-evaluator check, not cross-implementation
Stream conformance: both implementations are lab code, neither runs inside the
current Stream Pack or BIND runtime, and the abstract vectors do not execute
the generic Stream Reader. The JavaScript check uses the host's Ajv module; the
first ESM import attempt failed with module-resolution error in run
`20261204T103708834193Z`, and the test was corrected to load Ajv through
`createRequire`. The next step is to define duplicate-rule and multiple-Pack
conflict semantics (including supersession constraints) before treating this
as a reusable Genero Pack contract.

The shared vectors now also mutate the admission's release, manifest and
invitation link, the grant's holder, scope and action, and the approval owner.
Both candidate evaluators refuse all eight altered cases for the corresponding
missing or mismatched evidence. This makes the relational claim concrete:
changing a linked operand breaks the composition even when the other records
remain in the prefix. It does not authenticate who wrote those records or prove
that a coordinate-12 grant is genuine; issuer/authority provenance and
revocation remain open contract work. The evaluator also has only one active
Pack slot, so distinct Packs bound for the same system could overwrite one
another in this prototype. Define whether active Packs compose conjunctively
and how rule-ID collisions are handled before extending the evaluator to
multiple Packs.

The follow-up multi-Pack probe is in
`notes/genero-pack-set-composition-001.md`. It evaluates distinct Packs
conjunctively against one c8 admission and pins the expected Pack closure in a
system-profile fixture. It demonstrates candidate set composition but still
does not position or authenticate that profile record.

## Limits and next probe

The tested candidate guard currently checks the c8 invitation, c12 authority,
c10 exact-release approval and c2 manifest digest. It now limits the c10/c2
search to records preceding c8. The test directly exercises a late c10; two
attempts to create a c2 identity after c8 were refused by the v0.1b Reader with
707, so they do not prove the proposed late-identity rule. The current Pack
runtime does not enforce conditional rules, and this probe is a Python guard
around the v0.1b Reader.

The version-transition vector passes as run `20261204T102617853752Z`. Its
synthetic BIND history activates Pack v1 before admission at position 5 and
Pack v2 before later admissions: position 5 uses v1 and remains accepted;
position 10 uses v2 and passes its exact-release approval rule; position 13
uses v2 and is refused because approval is absent. Reopening and evaluating
the same full history produces identical verdicts. A separate retrospective
Lens evaluation of position 5 under v2 flags the missing approval while
leaving its original v1 verdict intact. The BIND history and pure evaluator
are synthetic; the current Reader/Pack implementation does not execute this
version dispatch.

The current Stream implementation does not run the versioned predicate or
compare a dry-run with submission. Keep any future interface proposal separate
from this validated pure-model result, and keep every record's six fixed header
bits and phase separate. Next probe Pack collisions and authority provenance;
Reader product architecture remains deferred.
