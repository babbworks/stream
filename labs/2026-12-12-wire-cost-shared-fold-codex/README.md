# Wire cost shared fold

## Question

What bytes and shared state are required for W02 settlement and parameterized same-board and cross-board citations?

## What was done

Read the v0.1c W02 wire walkthrough and variant encoding requirements; built a stdlib arithmetic model with a deliberately hypothetical cross-board transport envelope. The saved experiment and coordination contract are under `files/experiments/wire-cost/`. The test run is recorded in `evidence/runs.jsonl`. It checks byte-length boundaries, not codec acceptance or kernel semantics.

## What was learned

W02's recorded settlement costs four bytes including its time delta, while a no-time move with a one-byte distance costs three. A two-byte record requires a uniquely selected target in shared context, beyond the written v0.1c move format. A cross-board cost depends on a still-undefined board identity and target address. The lab prices one explicit envelope; its results are conditional, with state synchronization and framing outside the marginal byte count. Beta-two lacks a complete defined binary layout and therefore cannot honestly be assigned a complete entry price here.

Research guidance only. No spec change, performance claim, conformance or adoption. See the saved experiment for assumptions, formulas, limitations and the generator-lab handoff.
