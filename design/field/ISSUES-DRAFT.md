# Child issues to file under pilot issue #180 (draft, not filed)

File on Morgen's watching tap. Labels: `field-profile`, `adapter`.
Each issue states what exists, where, standing, and done criteria.

1. **field-profile: sector-profile registry seed + profiling method**
   Exists: `design/field/sector-profiles.csv`, 6 seed rows, all synthetic.
   Done when: first profile upgraded to reported/observed with practitioner
   evidence linked, or falsifier triggered and row parked with reason.

2. **adapter: bridge-record template + AD-001 serial ASCII**
   Exists: `design/field/bridges/README.md`, example trace fixture.
   Done when: AD-001 bridge record written, trace corpus has accept+refuse
   vectors replaying through Writer/gen-spec-2, lab staged.

3. **adapter: AD-002 G-code drip-feed hash witness**
   Done when: bridge record + hash-mismatch refusal trace replay green.

4. **adapter: AD-003 Modbus RTU listen**
   Done when: register-map declaration format settled in bridge record,
   count-regression refusal trace replay green.

5. **field-profile: practitioner counterpart for first pilot**
   Done when: a real shop/process/practitioner is named (privately if
   needed) and pilot gate criteria are written against SP-001 or SP-002.

6. **adapter: trace corpus replay harness**
   Done when: one command replays a `.jsonl` fixture through an adapter
   into Writer and diffs verdicts against `expect`.
