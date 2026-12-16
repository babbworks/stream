# Derived Reader semantic topology

Lab prototype on main `f0a3096`. EXT-WORK-060 supplies the question; its source is summary-level and makes no claim about the source paper or a proof of semantic topology. The Reader minimum calls views derived, disposable and labelled. This view makes no kernel or spec changes and is not adopted. PR #132's translated F1 fixtures are limited by unmodelled board, clock and other transitions; they are not silently added as legal traces here.

## Use

From this lab's working folder:

```
python3 experiments/reader-semantic-topology/render.py --output /tmp/stream-reader-topology.html
python3 experiments/reader-semantic-topology/topology.py --summary
python3 experiments/reader-semantic-topology/topology.py --position 6
python3 experiments/reader-semantic-topology/topology.py --distance 42 43
python3 experiments/reader-semantic-topology/topology.py --phase-path N U
python3 experiments/reader-semantic-topology/test_topology.py
```

Open the generated standalone HTML in a browser. Its position selector shows seven labelled coordinate neighbours and observed vector uses; the state selector shows observed accepted, refused and unmodelled candidate edges; the two path panels show observed accepted replay paths and phase-model paths. Refusal reasons and prototype clauses travel with observed edges. The comparison panel shows coordinate distance, limited phase distance and character-name similarity. Full JSON is emitted by `topology.py` without options; `--state NODE` and `--path SOURCE TARGET` query exact observed-prefix node IDs. A missing observed path is not a proof of unreachability.

## What the graphs mean

- The affirmed Verb Table v1 provides the 128 named positions. XOR by each of the seven coordinate bits gives seven reciprocal neighbours per position, 896 directed edges. R is shown as high and low bits; this is one particular coordinate encoding, not a claim that a bit flip is a legal continuation or that all axis changes have equal meaning.
- The phase graph is the existing PR #128 `phase_laws.step` relation over eight derived chain states and 48 event coordinates per state. It labels all 384 trials as admitted or not admitted **by that phase model**; the latter are not necessarily full kernel refusal verdicts. Breadth-first search returns shortest admitted paths. Of 64 ordered pairs, 35 have no phase-model path. Retired `Rt` and undone `U` have no non-sample continuation, but do allow sample self-edges. These are results within this partial model; the reversal interval and full authority, identity, board and clock state are outside it.
- The replay graph runs the 22 new and 50 non-batch ported frozen vectors on the PR #128 prototype and verifies every expected verdict and all four end digests. Two ported batch vectors (KB01/KB02) are excluded rather than flattening batch semantics. The 72 vectors contain 421 observed prefix edges: 325 accepted, 55 refused and 41 not modelled. Prefix nodes share only identical complete preceding entries and verdicts, not merely matching effect digests. There are 242 prefix nodes; 92 are reachable from root via observed accepted edges only, and 67 have no outgoing edge in this corpus. The other 150 are not reachable by that accepted-only query, which deliberately excludes refusal/unmodelled edges and can include entries authored after a refusal. None of these corpus boundaries proves a global dead or unreachable kernel state. 110 positions are not seen as decoded coordinates in these vectors; not-seen is not illegal.
- `phase_distance` is the Hamming distance between the phase-law outcomes for 96 (eight-state × four-phase × three-reference) inputs, using the position's M and D bits. It is a **pseudometric**, not a full semantic distance: 128 positions collapse into four signatures, ignoring F, S, O, R, authority, roles and effects outside the phase model. Character similarity is Python `SequenceMatcher` on lowercased names, not semantic similarity. For example, GRADE (42) and DEGRADE (43) have name score 0.8333 but phase distance 26; OPEN (0) and ADMIT (8) have score 0 and phase distance 0. The latter does not make them semantically equivalent. No usefulness or stability claim follows beyond the stated model and tests.

## Evidence and limits

All 72 included vectors must pass the prototype's frozen verdict/digest check before building a view. The lab's tests check the 128-node neighbourhood, prototype outcomes and no-effect refusals, explicit unknowns, phase paths and sample-only terminal states, pseudometric properties, and HTML JavaScript syntax and initialisation. PR #128's prototype shares its clause core with the Legal() lab and does not model all Stream operations. The input vector corpus is finite and selected. The UI does not generate, submit or author acts; an observed accepted edge is evidence for that exact vector prefix only. No Reader view is an authority or kernel truth.

The first attempted test was recorded as exit 2 because the test file was created in the wrong working directory; the next run exposed a Python bracket syntax error. Both are retained in evidence; subsequent runs passed.
