# Layer 2 — scale/contact (synthetic, v0.1b)

Both corpora are synthetic v0.1b material from the mixed-workload
lab. Replay verdicts are v0.1b verdicts under pinned reader and
policy; nothing here is v0.1c conformance. Tier table in
`tiers.csv`; provenance, seeds and hashes in `manifest.json`.

## Workshop

9,108 records including genesis, 1,200 jobs, 26 root actors
(6 human, 12 agent, 8 machine), seed 20261201, 0 replay refusals,
93 open begins expected. Explicit-field event counts: begin
1,200; end 1,107; observation 1,200; queue-in 1,200; queue-out
1,200; resource-intake 560; resource-transfer 240; status 1,200;
tool 1,200 (sum 9,107 plus genesis).

Reduced tiers regenerate reproducibly with the lab generator at
the same seed: 100 jobs / 760 entries / 192 cites; 300 / 2,277 /
576; 1,200 / 9,108 / 2,307. Commands in `scripts/regenerate.py`.

Contact shape, measured in atlas batches 1-3: the cites graph is
a matching at every tier — every cite target indegree exactly 1,
because end cites its own begin and queue-out its own queue-in.
Hub concentration is entity-layer only: `outside:credit`, 560
subject mentions (6.15-6.19% of subject mentions across tiers),
degree 586 at full tier; subjects otherwise single-recorder, job
subjects degree 1, books leaves (each book one subject, one
recorder). Subject HHI dilutes with tier (0.0122 / 0.0066 /
0.0045); recorders near-uniform (HHI 0.048 / 0.043 / 0.039).
Tier-100 entity projection has 6 components; connectivity at
larger tiers arrives via `outside:credit` reaching all recorders,
a generator artifact.

Plainly: a contact view over this corpus shows schema, not hubs,
intensity or causality. `outside:credit` is a synthetic intake
catch-all; the boundary account is legitimate for conservation,
the single catch-all identity is not a pattern to affirm
(FND-008). Layer 3 splits outside identity per counterparty.

## Handoffs

2,327 entries, 150 episodes, human/agent/tool/machine begin and
end per episode, assignment/parent/handoff/link/queue/result as
text assertions, pause 38, resume 38, failures as status labels.
No formal delegation, no refusals, all actors roots. Explicit
counts sum to 2,326 plus genesis.

Tiers are defined by episode prefix (15 / 50 / 150 episodes);
reduced-tier entry counts are unmeasured until a tier generator
or prefix cutter exists and runs (FND-032). Do not cite invented
tier counts.

## What layer 2 is for

Scale behaviour, explicit-field counting, contact-shape honesty:
what a computed view would actually show over a large synthetic
log, and where schema masquerades as structure. It cannot
support authority, refusal, delegation or real-workload claims.
