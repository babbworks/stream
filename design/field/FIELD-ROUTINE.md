# Field Routine — profiling real conditions, building adapters

Standing: proposal, staged 2026-12-19. Nothing here is adopted law.
Gen-spec-2 is the law; this routine accumulates evidence under it.

## Purpose

Two tracks, one loop:

- **Track A — sector profiles.** Profile the exact needs of real-world and
  factory conditions, and constitute candidate `sector_profile` board law
  from them. A sector_profile adds refusals only, never removes a base
  refusal; it is hash-identified and one per board for life. Profiling is
  how we learn what those added refusals must be.
- **Track B — adapters.** Build the bridges from machine/process
  observations (UART, RS-485 Modbus, CAN, EtherCAT, OPC UA, MTConnect,
  Euromap, vendor APIs, human acts) to candidate Stream acts, so Stream
  can be tested and adopted in real operations.

## Where things live (existing homes, reused)

- Tracking truth: GitHub Issues in babbworks/stream, lane-labelled.
  Parent: pilot issue #180. Lanes: `field-profile`, `adapter`.
- Registries: `sector-profiles.csv` and `adapters.csv` in this directory
  (hybrid rule: registry files first, Stream boards later).
- Bridge records: `bridges/` — an adapter is a bridge: declared
  purpose-to-Stream compilation naming coordinate/phase/roles/grant/data/
  loss/refusals/evidence. No adapter code without its bridge record.
- Trace corpus: `traces/` — recorded or synthetic wire traces with
  expected candidate acts and expected kernel verdicts.
- Labs: adapter prototypes and profile studies are formal labs
  (`lab.json`, exploration-labelled, Tier A/B/C publishing rules).
- Findings: friction from real floors goes to `design/registers/findings.csv`.
- Law gaps: anything implying a spec change becomes a row in
  `design/synthesis/fuse-tracking.csv` / `statements.csv`. It is never
  patched into spec or kernel on contact.
- Test surface: the Stream app. Adapter output is submitted through
  Writer, judged by gen-spec-2, read as Reader rows, refusals included.
  Bonjour supplies operator/machine identity and scope pins.
- Consistency checker runs at every landing; spec-update gate applies.

## Standing vocabulary (honest labels, never blurred)

- `synthetic` — constructed by us; no floor has confirmed it.
- `reported` — a practitioner or document says so; not yet observed by us.
- `observed` — witnessed in a real operation, evidence linked.
- `piloted` — run in witness mode with a practitioner counterpart.
- `adopted` — owner-tapped batch adoption. Only Morgen moves a row here.
- `parked` — deliberately not pursued; reason recorded.

## The loop

1. **Profile** a condition type (Track A row): processes, machines,
   protocols actually present, acts that matter, grants/roles,
   boundaries/segregation, offline/power reality, identity means,
   practitioner counterpart, evidence owed, falsifier.
2. **Bridge record** for each observation source in that profile:
   mapping table, declared loss, refusal cases, attestation boundary.
3. **Adapter in a lab** (Track B row), witness mode first. Gate mode is a
   separate later gate with its own safety review; never motion, never
   safety control. Stream grants, PLC enforces as a permissive.
4. **Trace proof**: replay the trace corpus through adapter -> Writer ->
   gen-spec-2 judge. Every act an adapter can propose needs at least one
   trace that must accept and one that must refuse.
5. **Witness pilot** with a real process and practitioner (pilot gate:
   variant board, homomorphism to base, forbidden markings, measured
   friction). Metrics against today: time to answer who approved a
   revision, time to assemble a qualification/audit pack, handoff waiting
   time, unresolved state questions, quantity discrepancies.
6. **Accumulate**: findings, friction, and law gaps into the registers.
   No spec/code adjustment per step.
7. **Owner batch adoption**: profile adopted, adapter adopted, or a law
   gap promoted for a spec batch with declared break. One tap, one batch.

## Adapter rules

- Acts, not samples. High-frequency data stays in the historian; the
  adapter anchors a sealed digest per batch/shift.
- One writer per board: the cell that owns the job/tool/lot writes it.
- Offline-first: local append-only log, seal, store-and-forward sync.
- Attestation boundary stated honestly: UART proves nothing about
  origin; the edge node attests "observed on this port, this machine,
  this sequence" and signs its seals.
- Mapping tables are versioned; a mapping change is itself recorded.
  Old entries are never silently reinterpreted.
- Refusals are evidence: recorded, operator-visible, never discarded.

## Gates

- **Profile gate**: real process + practitioner counterpart named, or the
  row stays synthetic/reported. No exceptions, no upgrading by enthusiasm.
- **Adapter gate**: bridge record + trace corpus accept/refuse vectors +
  offline behaviour + attestation statement, all linked from the row.
- **Pilot gate**: witness mode, measured friction, findings filed.
- **Gate-mode gate**: separate safety review; discrete checkpoints only
  (program release, setup approval, first-article sign-off, tool-life
  limit, shipment release); fail-closed for quality, never for motion.
- **Adoption gate**: Morgen's tap, in a batch, with declared breaks.

## Roles

- Muse: driver/integration, registries, issue hygiene, landing batches.
- Claude: profiling research, practitioner-condition analysis.
- Codex: adapter implementation, trace tooling.
- Morgen: cards at gates; adoption only by his tap.

## Not created, deliberately

No new project-management tool, no Linear duplicate, no spec section per
adapter, no per-shop bespoke code outside a bridge record, and no profile
claimed observed when it is synthetic.
