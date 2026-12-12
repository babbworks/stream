# Genero system and Pack boundary

## Status

This is a Genero architecture hypothesis derived from the Assemble study and
current Stream/Pack sources. It does not define Stream's kernel, select a
Reader design, or claim Loom is implemented.

## Source facts that constrain the design

- Current Stream Packs are hash-addressed UTF-8 bundles of declarations.
  `BIND` adopts the bundle into one log; its declarations enter that log's
  Register at the binding address. The Rust v0a Reader carries units, profiles,
  views, and other declared objects, but does not load Genero services or run
  Pack-level operation rules (`design/stream/authority-and-packs.md`,
  `crates/stream-log/src/lib.rs`, `crates/stream-log/src/pack.rs`).
- Loom proposes that one Pack can describe application vocabulary, pure views,
  rules, forms, screens, and automations. The design says rule enforcement,
  screen execution, and the compiler are not built; where rules run and who may
  adopt an application remain open (`design/stream/loom.md`,
  `docs/loom/LOOM-DESIGN-v0.1.md`).
- The source-grounded MAKE probes show that Join staging, Store promotion,
  and delivery each require a named service to perform a distinct effect and
  supply its own receipt/recovery contract. A Pack or log record does not
  perform those operations (`notes/genero-operation-boundaries-001.md`).
- Lenses and Views have distinct Genero roles: a Lens is an attributed,
  versioned analysis; a View is an operator workspace that presents Lens
  outputs and sends commands to effect-owning services
  (`notes/genero-lens-view-reader-boundaries-001.md`).

## Proposed composition

Treat a **Genero System** as a versioned manifest that resolves a compatible
set of Packs and runtime references. A Pack belongs to one or more Systems by
an explicit hash-and-version dependency edge; system membership is not an
authority grant.

| System member | What the manifest pins | What it does not do |
|---|---|---|
| Domain Pack | Record identities, schemas, operation contracts, exact composition guards, and source provenance | Run the operation or grant its actors authority |
| Lens Pack or Lens reference | Lens name, inventor/engineer attribution, version, method/code hash, input Stream scope, and output schema | Route commands or silently read a service's live database |
| Service contract reference | Effect owner, API/version, accepted command schema, identity binding, receipt source, retry/recovery behavior | Replace the service's authoritative store or execute on Pack load |
| View declaration | Layout, filters, Lens references, service commands, and visibility requirements | Become the Lens or claim an effect occurred |
| Runtime requirement | Compatible Stream kernel/Reader contract and required system capabilities | Upgrade a log's kernel or make an unsupported coordinate meaningful |

An activation plan resolves the full dependency closure, checks that hashes
and service versions match, and presents the system's requested capabilities
for review. Loading verifies and makes those definitions available to the
runtime. Activation selects a resolved system version for a collaboration.
Submitting a work operation remains a separate command to its owning service,
under separate human/service authority; the service result is later recorded
with source-backed evidence and the exact 128-position nature. A system may
contain Genero Packs and Stream Packs, but their formats and effects must be
named rather than conflated.

## Record-calculus boundary

The manifest and Pack relationships do not yet earn a verb position. If
Genero records a system version, its record must be assigned only after its
frame/world, sign/substance, fact/possible, self/other, relation, and direction
are established from the actual relationship. The position's bits remain
fixed, and phase remains separate. A convenient label such as “install,”
“bind,” or “activate” cannot make unlike relationships equivalent.

Stream's current BIND means adoption of a hash-addressed declaration Pack
into a particular log. Genero may use that mechanism for compatible Stream
declarations; it does not imply that the Genero System is activated, that its
service dependencies are installed, or that any operation is authorized.
Likewise, a Genero System manifest does not itself become an active Stream
Pack merely because it lists Stream-compatible definitions.

## Reviewable architecture direction

1. Keep Pack dependency closure explicit and content-addressed so a System
   release can be reproduced.
2. Attribute Lenses to their inventors/engineers and preserve their method and
   version identity separately from Views that consume their results.
3. Pin service effect contracts and receipt/recovery sources alongside the
   Packs that invoke those services.
4. Keep loading, activation, authorization, and service execution as separately
   observable steps. Do not infer one from another.
5. Defer Reader product architecture. First complete the composed operation
   contracts and determine which interpretation/runtime capabilities a
   resolved Genero System actually needs.

This hypothesis fits the observed need for Assemble's reusable preparation,
Dispatch, Join, Store, Publish, and operations capabilities while leaving
Genero free to replace Assemble's service boundaries where the evidence points
to a better system.
