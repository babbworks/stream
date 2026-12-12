# Re-mine: 52 outside concepts vs gen-spec-1 — 2026-12-12

Research guidance, never normative. Owner-queued. Mesh changed from Phase 5 (fix a finding?) to gen-spec (strengthen a law, supply a test, challenge a break?).

Generated view: `python3 design/synthesis/build_fuse_tracking.py --write-remine`.
Canonical decision/cost/test tracking is `design/synthesis/fuse-tracking.csv`; concepts remain canonical in `concept-register.csv`, sources/observations/work in `design/outside-comparisons/`, findings in `design/registers/findings.csv`. Nothing here is adopted.

Verdicts: 9 fused, 14 fuse, 14 fuse-test, 9 park, 6 guardrail.

- **SYN-C001 Replay-order independence probe** — §10 replay; fuse-test. Legal() classification needs replay-order independence; tier-S probe now gates gen-spec conformance. Law: Replay fold / Legal() classification. Status: probe-before-decision-not-adopted.
- **SYN-C002 Shorter equivalent trace** — §5 phase; fuse-test. Shorter trace = certified sub-fold collapse; price in bits vs declared-break register. Law: Phase algebra / certified sub-fold. Status: probe-before-decision-not-adopted.
- **SYN-C003 Symmetry / invariance audit** — §1 laws; fuse-test. Invariance audit asks what board/homomorphism must preserve; generator lab input. Law: Laws and geometry / homomorphism preservation. Status: probe-before-decision-not-adopted.
- **SYN-C004 Monotonicity catalogue** — §3 legality; fuse-test. Monotonicity catalogue: log growth monotone, derived state not; Legal() clause order test. Law: Legal-moves-only clause order. Status: probe-before-decision-not-adopted.
- **SYN-C005 Typed absence vs untyped bottom** — §3 legality; fused. Typed absence already gen-spec-1 clause naming. Law: Legal-moves-only typed absence. Status: fused-in-gen-spec-1-proposal-not-adopted.
- **SYN-C006 No-supremum / typed-gap Reader annotation** — §10 Reader; fuse. No-supremum annotation for incomparable gaps/boards. Law: Legal-moves-only composition; Reader no-supremum. Status: candidate-not-adopted-owner-decision-pending.
- **SYN-C007 Derived partial-order view** — §10 Reader; fuse. Partial-order view = explicit causality across boards. Law: Reader causality across boards. Status: candidate-not-adopted-owner-decision-pending.
- **SYN-C008 Views compose / hiding law** — §10 Reader; fuse-test. Views compose/hiding law for board-path views; unproven, test. Law: Reader view composition/hiding. Status: probe-before-decision-not-adopted.
- **SYN-C009 Reader receptivity / completeness** — §10 Reader; park. Receptivity/completeness after Reader views exist. Law: Reader composer completeness. Status: parked-not-adopted.
- **SYN-C010 Parallel causes / identical retry X1** — §2 boards; fuse. Parallel causes vs identical retry: spawning/contact causality. Law: Boards spawning/contact causality; duplicate handling. Status: candidate-not-adopted-owner-decision-pending.
- **SYN-C011 Contact-history view** — §2 boards; fuse. Contact-history view: board contacts as first-class history. Law: Boards contact history. Status: candidate-not-adopted-owner-decision-pending.
- **SYN-C012 Path dependence / current-state insufficiency** — §10 replay; fuse. Path dependence justifies fold over current-state snapshot. Law: Replay fold over snapshot. Status: candidate-not-adopted-owner-decision-pending.
- **SYN-C013 Fragmentation as intended partition** — §6 variants; fused. Fragmentation intended, fork refused at contact. Law: Variant boards / fragmentation partition. Status: fused-in-gen-spec-1-proposal-not-adopted.
- **SYN-C014 Authored co-evolution / rewiring typology** — §2 boards; fuse. Authored co-evolution: rewiring only by declared moves. Law: Boards authored co-evolution. Status: candidate-not-adopted-owner-decision-pending.
- **SYN-C015 Authority has no source counterpart** — §3 legality; guardrail. Authority has no outside counterpart; do not import. Law: Legal-moves-only authority guardrail. Status: guardrail-proposal-not-adopted.
- **SYN-C016 Genesis honesty / forced first distinction** — §1 laws; fuse. Genesis honesty: forced vs authored first distinction. Law: Laws/genesis authored first distinction. Status: candidate-not-adopted-owner-decision-pending.
- **SYN-C017 Differentiation view** — §10 Reader; fuse. Differentiation view over boards/strata. Law: Reader differentiation counts. Status: candidate-not-adopted-owner-decision-pending.
- **SYN-C018 Predominance / composition view** — §10 Reader; park. Predominance view after differentiation. Law: Reader predominance composition. Status: parked-not-adopted.
- **SYN-C019 Process marking view + deadlock question** — §6 variants; fuse-test. Petri marking/forbidden states in variant boards; deadlock = no legal moves. Law: Variant-board marking/deadlock. Status: probe-before-decision-not-adopted.
- **SYN-C020 Sector pilot / challenge map (stream-irl)** — §6 variants; fuse-test. Sector pilot is homomorphism proving ground. Law: Variant-board sector pilot/homomorphism. Status: probe-before-decision-not-adopted.
- **SYN-C021 Horizon annotation** — §2/7 horizon; fused. Horizon annotation became declared horizon kinds. Law: Horizon annotation. Status: fused-in-gen-spec-1-proposal-not-adopted.
- **SYN-C022 Refusal, not absorption** — §3 legality; fused. Refusal not absorption governing clause. Law: Legal-moves-only refusal-not-absorption. Status: fused-in-gen-spec-1-proposal-not-adopted.
- **SYN-C023 No utility/probability/book-cost calculus** — §8 quantities; guardrail. No utility/probability calculus in kernel. Law: Quantities no utility calculus. Status: guardrail-proposal-not-adopted.
- **SYN-C024 Probability / estimate as view discipline** — §10 Reader; fuse. Estimate as view discipline, sample 00. Law: Strata estimate discipline; sample 00. Status: candidate-not-adopted-owner-decision-pending.
- **SYN-C025 Graded unsupported distance** — §10 Reader; park. Graded unsupported distance after views. Law: Reader unsupported grading. Status: parked-not-adopted.
- **SYN-C026 For-all vs exists policy semantics** — §3 legality; fuse-test. For-all vs exists policy semantics in grant scope. Law: Legal-moves-only grant-scope policy semantics. Status: probe-before-decision-not-adopted.
- **SYN-C027 Fold distance** — §5 phase; park. Fold distance metric after collapse pricing. Law: Phase fold distance. Status: parked-not-adopted.
- **SYN-C028 Move-table completeness / Huzita-Hatori form** — §1 laws; fuse-test. Move-table completeness: are legal moves complete like Huzita-Hatori axioms? Generator question. Law: Laws move-table completeness. Status: probe-before-decision-not-adopted.
- **SYN-C029 Local arithmetic vs global hardness** — §9 transmission; fuse. Local arithmetic, global hardness: two-byte local, fold global. Law: Transmission local arithmetic/global hardness. Status: candidate-not-adopted-owner-decision-pending.
- **SYN-C030 Unfolding/folding view pair** — §1/10; fuse. Unfolding/folding view pair: genesis unfold, replay fold. Law: Unfolding/folding view pair. Status: candidate-not-adopted-owner-decision-pending.
- **SYN-C031 Conflict/synchronisation theory** — §2 boards; fuse-test. Conflict/synchronisation at board contacts. Law: Boards conflict/synchronisation. Status: probe-before-decision-not-adopted.
- **SYN-C032 Cascade termination** — §7 lifecycle; fuse-test. Cascade termination for closure-by-offer propagation. Law: Lifecycle cascade termination. Status: probe-before-decision-not-adopted.
- **SYN-C033 View stability quantity (rho analogue)** — §10 Reader; park. View stability quantity after views. Law: Reader view stability. Status: parked-not-adopted.
- **SYN-C034 View continuity / commutation** — §10 Reader; park. View continuity/commutation after views compose. Law: Reader view continuity/commutation. Status: parked-not-adopted.
- **SYN-C035 WP shape vs guard shape** — §3 legality; fuse-test. WP vs guard shape: Legal() precondition form. Law: Legal() precondition form. Status: probe-before-decision-not-adopted.
- **SYN-C036 Approximant labelling / reported-not-owned** — §4 strata; fused. Approximant labelling structural. Law: Strata approximant labelling. Status: fused-in-gen-spec-1-proposal-not-adopted.
- **SYN-C037 Standing stages / owner-set admissibility** — §3 legality; fuse. Standing stages/owner admissibility in authority. Law: Legal-moves-only standing stages/admissibility. Status: candidate-not-adopted-owner-decision-pending.
- **SYN-C038 Alpha / attention budget** — §2 horizon; park. Attention budget: pace annotation only, no calculus. Law: Horizon attention budget. Status: parked-not-adopted.
- **SYN-C039 Typed non-conflations** — §method; guardrail. Typed non-conflations in declared-breaks register. Law: Method typed non-conflations. Status: guardrail-proposal-not-adopted.
- **SYN-C040 Identifiability strata K/I/F** — §4 strata; fuse. Identifiability strata beside enacted/reported/projected. Law: Strata identifiability K/I/F. Status: candidate-not-adopted-owner-decision-pending.
- **SYN-C041 Verbal-only quarantine** — §method; guardrail. Verbal-only quarantine for analogy concepts. Law: Method verbal-only quarantine. Status: guardrail-proposal-not-adopted.
- **SYN-C042 Finite exact kernel guardrail** — §1 laws; guardrail. Finite exact kernel. Law: Laws finite exact kernel. Status: guardrail-proposal-not-adopted.
- **SYN-C043 Source standing / citation scope** — §method; guardrail. Source standing/citation scope. Law: Method source standing/citation scope. Status: guardrail-proposal-not-adopted.
- **SYN-C044 Authored thresholds / discrete bands** — §8 quantities; fuse. Authored thresholds/discrete bands, no silent defaults. Law: Quantities authored thresholds/discrete bands. Status: candidate-not-adopted-owner-decision-pending.
- **SYN-C045 Link-as-state / two-log pointer** — §2 boards; park. Link-as-state/two-log pointer, KEX-Q002. Law: Boards link-as-state/two-log. Status: parked-not-adopted.
- **SYN-C046 Path-interaction link schema / benchmark programme** — §9/10; park. Benchmark programme after workload. Law: Transmission/Reader benchmark programme. Status: parked-not-adopted.
- **SYN-C047 Conservation / compensated opposites** — §8 quantities; fused. Conservation/compensated opposites. Law: Quantities conservation. Status: fused-in-gen-spec-1-proposal-not-adopted.
- **SYN-C048 Formalisation layer bridges / readiness predicate** — §method; fuse-test. Formalisation bridges/readiness predicate for generator lab. Law: Method formalisation bridges/readiness. Status: probe-before-decision-not-adopted.
- **SYN-C049 Log boundary / many finite logs** — §2 boards; fused. Many finite logs = child boards. Law: Boards many finite logs/child boards. Status: fused-in-gen-spec-1-proposal-not-adopted.
- **SYN-C050 Err-safe approximation / acknowledgement safety** — §9 transmission; fuse-test. Err-safe approximation/ack safety on wire. Law: Transmission err-safe acknowledgement. Status: probe-before-decision-not-adopted.
- **SYN-C051 Replay as fold / conformance definition** — §10 replay; fused. Replay as fold conformance. Law: Replay-as-fold conformance. Status: fused-in-gen-spec-1-proposal-not-adopted.
- **SYN-C052 Recorded relation only / append-only growth** — §10 replay; fused. Append-only recorded relation. Law: Append-only recorded relation. Status: fused-in-gen-spec-1-proposal-not-adopted.

## Headline

Gold was in test-supplying concepts Phase 5 parked for lack of a finding: C001/C004 tier-S probes now gate Legal(); C028 move-table completeness joins generator; C019 marking gives variant deadlock definition; C032 cascade termination for closure offers; C026 policy semantics for grants. Reader-view concepts C006-C009/C017/C033/C034 form one deferred family. Nothing adopted.

Fuse candidates are decided one by one against `fuse-tracking.csv`: principle versus patch, checks per act, author steps per act, setup declarations, wire bytes, state growth, Reader cost, latency class, who pays, settling test, falsifier, reversibility, migration, and owner gate. A re-mine verdict is not adoption.
