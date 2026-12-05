# Genero boundary: Lenses, Views, Reader, Packs, and services

## Purpose

Record the working vocabulary that governs the next Genero design pass. This
is a user-directed distinction, not a Stream standard change or an interface
implementation proposal. It keeps the high-priority record composition work
in front of Reader and View product design.

## Terms and responsibilities

### Stream

Stream is the record system. Its headers preserve the fixed six-bit nature of
each positioned record; the 128-position candidate table remains the primary
Genero calculus under study. Stream records identities, relationships,
authority, evidence, decisions, and service-effect reports. A Stream Reader's
acceptance or projection does not itself perform the external service effect.

### Genero system and Packs

Genero is an alternative business work system built over Stream. A Genero
system is a versioned collection of compatible domain definitions, Packs,
services, and presentation declarations, with explicit dependencies and
authority boundaries. A Pack belongs to one or more declared systems and
contains immutable, hash-identified declarations and, when supported, rules or
other definitions. System membership or Pack adoption alone does not activate
services or grant authority.

### Lenses

A Lens is an attributed projection or analysis of Stream records. Its identity
should retain:

- the inventor or engineer and the historical work-system concept associated
  with the Lens;
- the source for that attribution and the specific method/concept carried
  forward;
- the Lens definition and version, input log(s) and prefix, scope, parameters,
  assumptions, uncertainty, and resulting projection/provenance.

The inventor/engineer attribution is intellectual and historical provenance.
It does not imply ownership of a record, service authority, action routing, or
an endorsement by the attributed person. Names and lineages should be
source-backed when a particular Lens is designed; this note does not invent
them.

A Lens computes or explains a view of records. It does not own the underlying
business action and does not route commands to a service.

### Views

A View is a user-facing workspace or window: it arranges information, can
compose outputs from one or more Lenses, and can offer controls appropriate to
the user's task. A control submits a command to the service that owns the
effect, under that service's authority and contract. The View presents the
interaction; it does not become the record system, Lens, or service.

### Reader

Keep two Reader questions open and distinct:

1. A simple log-viewing Reader that helps a person inspect Stream entries,
   projections, evidence and refusals.
2. A reusable Reader core that may also load and interpret declarations for a
   broader, responsive Genero system interface.

The same parsing, validation, fold, and Pack-resolution core may support both,
or the system interface may require a fork or separate shell. This remains an
architecture question. It follows completion of the higher-priority
composition, authority, evidence, effect, and recovery work; no Reader or View
product architecture is selected here.

## Dependency picture

```text
Stream history + adopted definitions
                 │
                 ▼
        Reader / projection engine (open design)
          │                │
          │                └── may evaluate Lens definition
          │                      (attributed method → projection)
          ▼
    View / user workspace ────── presents Lens results + controls
          │
          └── command ──► owning service ── effect/receipt ──► Stream

Genero system manifest ── selects compatible Packs, services, Lenses, Views
```

This picture is a boundary sketch only. It does not claim the current Stream
Reader loads Lens or View code, that Packs contain executable application
behavior, or that an operational command is yet record-driven.

## Source and status

The earlier Genero working-system hypothesis already distinguished attributed
Lens projections from user-facing Views and placed action execution with the
service (`notes/genero-record-calculus-001.md`, "Working system model" and
"Genero system and Pack boundary"). This addendum makes the historical
inventor/engineer attribution and two Reader questions explicit. The current
Stream overview uses “views” for projections of an identified history; this is
Stream product vocabulary and should not collapse Genero's proposed
user-interface Views into Lenses (`docs/overview/current-design-vision.md`,
opening paragraph).

Status: working Genero vocabulary for study; not an owner-approved Stream
specification, not a Reader design, and not a decision to implement Lenses,
Views, or executable Packs.
