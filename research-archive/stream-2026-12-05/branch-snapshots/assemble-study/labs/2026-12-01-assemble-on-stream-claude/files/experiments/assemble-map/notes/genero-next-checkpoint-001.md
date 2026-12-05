# Genero study checkpoint

Updated 2026-12-04 after `genero-trusted-writer-rehearsal-001` and the
architecture synthesis.

## Fixed design constraints

- Stream remains the record-system name; Genero is the alternative work-system
  codename.
- The latest published 128-position table is the vocabulary baseline. Every
  position retains its fixed F/S/M/O/R/D nature (including frame/world,
  sign/substance, fact/possible, self/other, relation, and direction). Names
  and workflow labels do not change those bits; relations among records are
  what a composition test evaluates.
- Packs are versioned rule collections loaded/evaluated by a Reader or trusted
  adapter; they are not themselves native service effects. Services own
  effects and receipts. Lenses analyze records; Views present analysis and
  commands. Reader product/interface design remains deferred.

## Evidence now in place

- The 128-row table still matches `c = 64F + 32S + 16M + 8O + 2R + D` at
  `20261204T110642192612Z`.
- The multi-Pack admission/release-integrity experiment covers exact hashes,
  simultaneous required Packs, upgrades, conflicts, operand mutations and
  Python/JavaScript agreement. It remains candidate evaluator semantics, not
  Stream runtime Pack enforcement.
- The synthetic trusted-writer rehearsal is recorded at
  `20261204T112049001475Z`. It derives `rec`/`for` from a fake authenticator,
  keeps 709, 706 and business authority separate, checks c2/c10/c24 prefix
  evidence before c8, and reproduces the same policy projection after reopen.
  The generic Python v0.1b Reader accepts direct c8 without c24, demonstrating
  that the adapter guard must be unavoidable for the policy to hold.
- The rehearsal authenticates no real identity, performs no external effect,
  and is not activation evidence. Results are in
  `traces/genero-trusted-writer-rehearsal-001/results.json`.
- The source-grounded compositions now cover System admission, Join isolated
  staging, direct Store promotion, and Publish draft/provenance, with service
  effects and receipts kept distinct from Stream positions. MAKE source at
  `f670eb493f848a8aa4b121b7f294b97a4cc2cc9c` was fetched and confirmed equal
  to `origin/main`; existing local documentation edits were left untouched.
- A candidate system blueprint and readable diagram/table are in
  `notes/genero-architecture-001.md` and `view/genero-architecture.html`.
  The design direction is Stream-centered coordination with service-owned
  effects first; replacing authoritative service stores with Stream remains
  an evidence-driven later decision.

## Next work after this investigation

Turn the blueprint into a bounded pilot: implement real authentication and an
exclusive writer path, then connect one service-owned operation (Join stage
or Store promotion) with separate Stream grants, exact Pack predicates,
effect receipt and interruption recovery. Follow with an attributed operator
Lens and a View that invokes the owning service. Keep Reader product
architecture deferred until the real composition, authority and recovery
boundaries work. After evidence from several operations, decide whether any
native source of truth should move into Stream; no such migration is implied
by this study.
