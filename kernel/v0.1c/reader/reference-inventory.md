# Assemble, Assembly and Genero: Reader source inventory

Inventory date: 2026-12-09. This is a navigation and provenance record, not an
adoption of these materials as Reader requirements. It covers the local sources
and the installed GitHub connection surveyed in this session; it does not prove
that other machines, accounts, private collections or unindexed notes contain
no further material. Identically named files in recovered worktrees may be
different versions. Consult the source and its status before copying anything.

## Assemble

- [babbworks/assemble](https://github.com/babbworks/assemble): consolidated
  documentation and sanitized, dated source snapshots. Start with `README.md`,
  `docs/VISION-AND-SERVICES.md`, `docs/CONTRACTS-LOGS-AND-VIEWS.md`,
  `docs/STATE-AND-DECISIONS.md`, `docs/WORK-TRACKING.md`, `docs/HANDOFF.md`,
  `reference/README.md`, and `provenance/`. The repository describes proposals
  and planning, not a ready-to-install implementation. Its own provenance
  records distinguish imports and unresolved references. Observed through the
  GitHub connection on the inventory date.
- Assemble specs handoff collection: four dated 2026-11-09 collections named
  `foundation`, `architecture-v1`, `website-narrative`, and
  `complete-website-handoff`. These contain reference documents, manifests,
  checksums, and Git bundles. They are historical handoffs, not automatically
  the latest authoritative source. Consult their manifests for exact contents.
- `babbworks/babb-home`, `products/assemble/` and `standards/assemble/`: product
  and standards website material, observed at commit
  `54c373d39ad48498eb2db35969bc60ce158b1a03`. Presentation references, not
  proof of implemented or adopted Reader behavior.
- Stream creation material: `docs/creation/review/07-conceptual-notes-for-assemble.md`
  explicitly identifies itself as conceptual notes, not requirements.

## Assembly

- WORK repository, `docs/reference/work-system/work-and-assembly-options.md`,
  observed at commit `cf7561698373cdd0df7d0ea1cdea418283927aca`: dated analysis
  naming Assembly as an inquiry/production system and Work as a coordination
  system. It records proposals and a later owner direction, with implementation
  separation still open. The document is adjacent historical context; do not
  import its research-specific operating procedures into Babb Works Reader.
- The same repository includes `docs/assemble-information-factory.md` and
  `docs/assemble-architecture.proposed.json`; their scope and decisions need
  individual review. Assemble's consolidated reference tree also preserves
  older Work/Assembly materials. These are overlapping sources, not necessarily
  independent or current projects.
- An `assembly-system` repository and handoff were located by name, but their
  exact relation to the user's current Assembly design has not been established.
  Treat as candidates pending provenance review, not as Reader specifications.

## Genero and Assemble on Stream

- Stream's archived `assemble-study` branch snapshot includes the
  `2026-12-01-assemble-on-stream-claude` lab. Its README records Genero as the
  confirmed codename for an alternative work system and preserves experiments,
  owner decisions, unresolved conflicts and older kernel assumptions. Read
  individual claims in context; do not transfer v0.1b/r3 behavior to v0.1c
  without checking the current specification.
- [Assemble-on-Stream worktree recovery](https://github.com/babbworks/stream/tree/main/labs/2026-12-06-assemble-worktree-recovery-codex):
  two distinct recovered uncommitted worktrees, with 103 and 259 files. Its
  `files/recovery-manifest.csv` records source, original path, status and hashes.
  Start at `notes/landing.md`, then inspect `experiments/assemble-map/notes/`
  in each recovered tree. The `genero-*` notes cover architecture, Reader/View/
  Lens boundaries, operation boundaries, activation, log topology, and pack
  composition/replay. The accompanying traces and scripts are historical
  experiment material; their presence is not a current v0.1c test result.

## Adjacent current work

The independently active `2026-12-09-abstract-organization-rule-language-codex`
Stream lab contains an uncommitted organization-language experiment and a
`structure-inventory.md`. Its own README distinguishes a proposed profile and
inference from kernel behavior. It may be useful for organizational Views, but
is not a confirmed source for any of the three project identities above.

## Reader interpretation and next use

The owner's present distinction governs this Reader discussion: a **View** is an
interface block, screen or module for experience and interaction, including
capabilities intrinsic to a log through organizational design. A **Lens** is a
computational or visual summary addressing a distinctive dimension of log
growth, routines, rhythms, identities or aspects. Prior documents and prototype
names should be reconciled against these definitions, not silently promoted.

First study the minimal, pack-free Essence experience and the existing CLI;
then examine these sources alongside it before committing to module contracts,
stage composition, organizational capabilities or Lens semantics. Record
proposals and conflicts for review. The future Reader Charter should express
user-facing guarantees; the proposed Master Reader Control spreadsheet should
track stage principles, module variants, dependencies and partial or complete
subsumption. Neither is defined or adopted by this inventory.
