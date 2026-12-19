# Card 3 — Bonjour registry storage: where does the catalog live?

**Status: undecided. Recommendation below; Morgen decides. Park is a
real option.** Bonjour itself is a staged design proposal, not
adopted; this card decides one design question inside it so the first
implementation has a shape. Genero waits and is not started by any
option here. Prepared 2026-12-18 after card 2 (canonical reorder
law, CANON-01) applied staged; compiled from owner-cards card 3,
not re-authored. Canonical-digest note: card 2 slightly strengthens
option B's end state (a Stream-backed registry's digest now
converges across independent registration order, so two sites can
compare registry digests directly), but it does not create the
adopted registration surface B waits for, and it does not change
the recommendation.

## The question, plainly

Bonjour is the company-wide gateway: a person or machine states an
intent, Bonjour discovers which registered capability can carry it
out, checks identity/authority/scope, dispatches to a provider, and
returns a structured outcome. That discovery needs a **registry** —
the catalog of projects, capabilities, and providers (capability ID
and version, inputs/outputs, effect class, scope, identity/authority
required, retry terms, provider binding). Where does that catalog
live: in **files** an organisation keeps in its own config, in
**Stream** as recorded acts, or **both in stages**?

Two ground rules hold under every option, from the design:
**discovery grants nothing** — seeing a capability in the catalog is
not authority to invoke it; authority is checked per invocation, and
sensitive-domain capabilities are not even listed without clearance.
And **stale is shown, not hidden** — if the catalog may be out of
date, the outcome says so; absence is never a wildcard.

## Context

- The design (DESIGN.md §3, §8, §11) splits a generic core (registry
  mechanics, envelope, effect classes, routine composition) from
  organisation configuration (domains, roles, provider bindings,
  scopes). Babb is the first configuration; no Babb taxonomy may live
  in the core. Registry storage is listed as an open decision (§12):
  "local files, a service, or both; how capability records are
  signed/versioned in transit."
- The staged prototype is already file-based: a read-only CLI over an
  example-org config (JSON), role/domain filtering, 18 tests passing.
  First-implementation scope is a read-only catalog plus a `hello`
  routine — no mutating operations until recovery is demonstrated.
- Stream is the record/authority/legality layer. Bonjour must not
  keep a shadow ledger that could disagree with Stream (DESIGN §2),
  and must not invent bridges: it connects to Stream only through
  adopted surfaces. A Stream-backed registry therefore needs an
  adopted surface for registering capabilities as acts — which does
  not exist yet, and inventing one inside Bonjour is prohibited by
  the design's own hard constraints.
- Identity/recovery design (IDENTITY-RECOVERY.md) already assumes
  config holds identifiers only, never secrets; catalog files would
  follow the same rule and be safe to show, copy, and commit.

## Options

### A. File-based config only (CSV/JSON in the organisation's repo)
The catalog is data files the organisation owns: capability records
and provider bindings in version-controlled config, loaded at
startup, diffed and reviewed like code. Bonjour ships the schema and
loader; each adopter ships their catalog. No Stream involvement in
registration.

### B. Stream-backed registry
Registering, versioning, and retiring a capability are Stream acts on
a board; the catalog is read back through Reader surfaces. The
registry inherits Stream's authority, history, and audit imprint —
and waits for an adopted registration surface/bridge to exist.

### C. Hybrid, staged: files first, Stream later by declared migration *(recommended)*
V1 registry is file-based config (option A) with two disciplines
baked in from the start: every capability record carries stable
semantic ID + version and a content hash, and the loader reports
catalog provenance/staleness in every outcome. When (and if) an
adopted Stream registration surface exists, registration migrates to
Stream acts and files become an exported cache/view — a declared
migration with the file format as the interchange shape, not a
rewrite.

## Recommendation and dense reasoning

**Option C.** It is the only option that lets Bonjour exist now
without violating its own constraints. B is the principled end state
— capability registration *is* an authority-bearing act (who may
register what into which domain is exactly the kind of thing Stream
records), and the audit imprint story is strongest there — but B
today means either waiting for a Stream surface that has no schedule,
or inventing a bridge, which the design prohibits for good reason:
a plausible-looking private format becomes a shadow ledger the first
time it disagrees with the record. A alone is buildable today (the
prototype already is A) but, chosen as the permanent answer, it
quietly decides that registration authority lives in whoever can
commit config — fine for a single-operator Babb, wrong for the
exec-to-workers gateway with separation of duties the design
describes, and it makes the later migration an unplanned retrofit.
C keeps A's buildability and B's destination, and the two baked-in
disciplines (stable ID/version/hash per record; provenance and
staleness shown in outcomes) are precisely the parts that make the
migration mechanical rather than archaeological: the file catalog
becomes a signed export of the Stream registry, diffable against it,
with staleness visible instead of silent. It also keeps the generic
core honest for open-source adopters: a company without Stream can
run Bonjour file-based forever; Stream-backing is an adopter's
configuration choice, not a core dependency — which is what
"generic core, Babb first config" has to mean in practice.
**Weakest point of C, first:** staged hybrids have a known failure
mode — stage one ships, stage two never gets scheduled, and the
"temporary" file registry accretes authority it was never granted.
The mitigation is naming the migration trigger now (adopted Stream
registration surface) and keeping registration-authority language out
of the file format: files *describe*, they do not *authorise*.

## Reasons not to take the recommendation

- If Bonjour will only ever serve Babb-scale, single-operator use,
  A permanent is simpler and C's hash/provenance discipline is
  ceremony. (But that contradicts the company-wide gateway brief.)
- If Stream registration is actually near — an adopted surface
  within one build cycle — going straight to B avoids maintaining
  two registry shapes and a migration.
- File-based catalogs in a repo mean catalog changes ride the repo's
  review process; for sensitive domains, the catalog file itself
  must not leak existence of clearance-only capabilities to everyone
  with repo read access. C needs per-domain catalog files or
  redaction at load; that is real design work B would inherit from
  Stream admission instead.

## Cost / checks / bytes / author steps / state

- **A:** loader + schema validation (missing required field =
  does not register); tests for stale/malformed catalog refusing
  plainly. Bytes: catalog is config-sized (KB–low MB), human-diffable
  in JSON; CSV suits project/provider lists but capability records
  are nested — JSON for capabilities, CSV acceptable for flat
  project lists. Author steps: edit file, commit, reload. State:
  none beyond the files; staleness = file age vs provider reality,
  shown in outcomes.
- **B:** blocked on adopted Stream registration surface; then
  registration acts, Reader read-back, admission-scoped discovery.
  Checks inherit kernel legality. Bytes: acts in log. Author steps:
  register via Bonjour capability (itself gated). State: Stream is
  the state; no shadow copy permitted.
- **C:** A's cost plus per-record hash + provenance/staleness fields
  in the envelope, and a written migration trigger. Checks: hash
  mismatch = stale/tampered catalog refuses or warns per config,
  never silently trusted. Bytes: +hash per record. Author steps:
  same as A now, same as B later. State: files now, Stream later,
  files demoted to export/cache at migration.

## What it removes

- C removes the false choice between "buildable now" and "principled
  eventually," and removes silent staleness: every outcome can say
  which catalog, which version, how old.
- It removes the shadow-ledger risk during the file stage by keeping
  files descriptive (no authority in the format) and discovery
  grant-free.
- It does **not** decide: identity establishment, transports, who may
  register into a domain (an org-config/authority question that
  returns at migration), or the first Babb config's actual domains
  and roles. Those stay queued (BONJ-Q01/Q02 in the design handoff).

## Park consequence

Parking leaves the prototype's implicit answer (files, by accident of
implementation) hardening into the de facto design without the
hash/provenance discipline — the exact retrofit C exists to avoid.
Bonjour work can continue read-only, but the first mutating
capability should not ship against an unruled registry, because
"who registered this and were they allowed to" becomes unanswerable
after the fact.

## Exact clickable option labels (present verbatim, one tap)

1. `Bonjour registry as file-based CSV/JSON organisation config only, permanently`
2. `Bonjour registry backed by Stream acts, waiting for an adopted registration surface`
3. `Bonjour registry hybrid staged: files first with ID/version/hash and staleness shown, migrate to Stream when an adopted surface exists`
4. `Park the Bonjour registry-storage question and move to the next card`

## Evidence

`~/workspace/your_files/bonjour-design-2026-12-18/DESIGN.md` (§2
boundaries, §3 capability model, §8 core vs config, §10 hard
constraints, §11 company-wide gateway, §12 open decisions),
`IDENTITY-RECOVERY.md` (config holds identifiers, never secrets;
discovery grants nothing), `README-BONJOUR.md` (prototype read-only
CLI, 18 tests, example-org config). Design proposal evidence, not
adopted law.
