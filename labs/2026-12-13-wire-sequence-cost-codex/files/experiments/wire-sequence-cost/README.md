# Wire sequence pricing on the generated workload

Standing: lab, not a gen-spec implementation or adopted format. The five inputs are regenerated directly by the workload from PR #104, now on main. This lab was executed on local base e970123; the driver requested db4794c, and the independently read context and target-selection note were accessed on that later main. Numbers compare transport representations of the same **v0.1c** sequences; they do not establish that gen-spec accepts them. Original inputs replay with zero refused entries. The two candidate transports are experiment formats, not legal v0.1c streams or gen-spec-1 wire specifications.

## What was encoded and compared

- A: original complete sealed v0.1c byte log, unaltered, including genesis, framing, contexts, setup and seal.
- B: an `SQC1` experimental container: original preamble/segment/genesis prefix, a frame count, then a tag + minimal varint length + payload for **each** subsequent entry, and original seal. Ordinary records are byte-identical; each sigma move uses a board-path envelope from PR #105: selector, depth, parent-relative `(birth-entry,fact,child-ordinal)` triplets, absolute target entry/fact, original lead+sigma+time+recorder. Distance is removed because the target entry is explicit. Every move is treated as a cross-board citation for sensitivity only; input workload has one board and does not demonstrate this is a lawful cross-board transfer.
- C: the same framed container, but before every settlement a two-byte short-distance focus command or longer varint equivalent sets focus for the following board-scoped envelope; the move omits target entry and distance. Settling a pending item consumes it, so the previous focus is not reusable for a later settlement in this workload: all settlements require a rebind. The setup is included in the charged act. Focus command and selector are invented; they are not v0.1c controls. The focus command is scoped to the next tagged board envelope, so no unstated board routing is needed for that command.
- D, a separate sensitivity rather than a focus rule: select the sole open-pending item when exactly one exists; otherwise use the explicit B envelope. This is a **pending-count proxy**, not a full Legal() eligibility count: the workload has one root recorder and no delegation, but complete gen-spec legality, stratum, authority, contacts and state synchronization have not been independently evaluated.

All alternatives preserve the FND-113 extras mask and recorder reference from each actual move, plus its time delta if present. They omit no setup, context or original seal bytes from reported totals. The original seal authenticates recovered v0.1c bytes, not the altered transport frames; an authenticated outer frame, any negotiation, board creation and synchronization costs are extra. Experimental `SQC1` framing charges a tag and length per entry and a short container header; it is a chosen comparable transport, not a claim of minimum possible gen-spec size. Each path step assumes short values `(1..depth,0,0)`—workload supplies entry/target shape, not real board genealogies. Each target is a real target from the generated log. Path semantics, root identity, shared state and whether those genealogies exist remain assumed.

The script constructs the candidate frame bytes, decodes their framing, reconstructs the original bytes, replays the reconstruction and checks the original full conformance digest. That verifies lossless wrapping and original v0.1c replay, not an independent gen-spec decoder, a gen-spec acceptance verdict, or equivalent gen-spec legal state. The sender/receiver state and path must agree; replay-order independence is not assumed.

## Whole-log totals and depth sensitivity

Mixed preset, 300 acts, 97 settlements, 28 setup/context entries plus genesis and seals. Complete bytes, including the selected `SQC1` framing for B–D:

| Board depth | A v0.1c | B path | D sole-pending proxy/fallback | C focus rebind |
|---:|---:|---:|---:|---:|
| 1 | 2,922 | 4,231 | 4,090 | 4,169 |
| 2 | 2,922 | 4,522 | 4,381 | 4,460 |
| 3 | 2,922 | 4,813 | 4,672 | 4,751 |
| 4 | 2,922 | 5,104 | 4,963 | 5,042 |

Each extra depth adds 3 bytes to each of 97 settlement envelopes = 291 bytes. A two-byte lead/signifier is a component only: recorder, time, board path, focus/fallback and framing remain. Other presets, depth 1, A/B/D/C bytes respectively: context 2,173/3,482/3,341/3,420; explicit 3,294/4,560/4,464/4,505; no-time 2,538/3,852/3,762/3,791; long-lag (600 acts) 5,685/7,157/7,157/7,154. Full histograms, counts, digest, per-act means and totals for all 20 runs are in the successful run stdout. `whole_sequence_bytes / act_count` includes setup and container overhead; `act_distribution.mean` excludes common setup and averages charged act frames. They answer different questions.

For mixed depth 1, the act-level distributions (bytes:count), including experimental per-frame tag/length and any focus update, are:

- A: 4:1, 5:95, 6:97, 11:6, 12:101; mean 7.797, median 6.
- B: 6:1, 7:95, 13:6, 14:136, 15:62; mean 11.943, median 14.
- D: 6:1, 7:95, 12:51, 13:6, 14:124, 15:23; mean 11.473, median 13.
- C: 6:1, 7:95, 13:6, 14:198; mean 11.737, median 14.

## Ambiguity and fallback

Mixed: 51 of 97 settlements (52.6%) saw exactly one open pending item; 46 (47.4%) saw two or more. D uses explicit-target B fallback for those 46. Zero pending occurred zero times for these accepted settlements. Most-recent-open would pick the intended target 72 times and need an explicit fallback 25 times. C has 97/97 rebinds and zero reusable-focus hits; if policy refuses rebinding and uses fallback instead, it falls back for all 97 and has B's costs. In long-lag all 34 settlements had multiple pending items, so D's total equals B. These are counts in a finite synthetic, root-only v0.1c workload; **not** a measured sole-legal rate. Authority restrictions can narrow eligibility, and the gen-spec Legal() model is incomplete. The selected target is already known from the original trace, which is not a prediction or hidden omniscient decoder in a real system.

## Sequence-length effect: unmeasured and why

The workload emits payments, pending payments and settlements, contexts and setup. It contains **no INITIATE child board, suspend/resume, or PROMOTE operation**, and no generated gen-spec traces for them. Therefore the measured sequence-length difference is zero by construction for the wrapped source records, with an added focus command for each C settlement; it does not establish equivalent initiation, suspension or promotion outcomes. A valid comparison must supply paired v0.1c and gen-spec scenarios, board/authority/stratum semantics, explicit entry encodings and an outcome relation before counting additional or removed entries and full bytes. For any paired case, total difference is `sum(gen entry bytes) - sum(v0.1c entry bytes) + setup/framing difference`, not an assumed single-entry delta. No honest numerical comparison for those three scenarios follows from this corpus.

## Handoff facts for the generator lane

1. FND-113: this workload explicitly carries recorder extras on move records; the experiment preserves their exact bytes, does not assume recorder inheritance, and adds no per-act genesis or context defaults.
2. Workload pending eligibility proxy tracks decoded pending `c` on non-context acts, removes the exact cited target on settlement, and assumes every outstanding pending item is selectable for sigma under the root-only/funded workload. This has not been checked by applying full gen-spec Legal() to every candidate; please provide that eligibility set and target-sensitive authority/stratum inputs before calling the measured proxy a legal-uniqueness rate.
3. The workload exports one-board logs and `board_selector: null`. The path and focus wire rules above are experimental, with no cross-board legality or independent decoder proof. Any different framing, focus lifetime, path derivation or recorder inheritance changes this price; report the divergence with actual bytes.
4. Add matched initiation, suspend/resume and promotion scenarios with outcome and authority constraints before claiming sequence-length gains or losses. Fold/end-state equality after reconstructing v0.1c bytes is not proof of semantic equivalence to a gen-spec transition.

## Reproduce

From a lab working folder based on e970123: `python3 experiments/wire-sequence-cost/study.py`. A recorded successful run, its stdout and hashes live in the lab evidence. Five workloads × four depths each regenerate, replay and verify original byte restoration and conformance digest. Earlier recorded runs are preserved. No beta-two invented layout is used.

## Measured replay benchmark

The recorded run `20261215T180029643862Z` measures the existing v0.1c mixed and long-lag workload presets in one Python 3.11.2 process on a ThinkPad with Intel Core i5-4300M (four logical CPUs, affinity 0–3), x86-64 Linux 6.1.0-58. It generates each seeded log once, then runs three warmups and 20 measured replays per preset. Each interval covers fresh kernel construction, in-memory binary parsing and kernel replay; it excludes generation, disk I/O, digest computation and assertions. After each interval the script checks every verdict and the conformance digest. It does not isolate the CPU or control frequency. The evidence retains every wall and process CPU sample, exact parameters, input hash and digest.

| Preset | Business acts | Total entries | Log bytes | Wall min / median / p95 / max (ms) | CPU median (ms) |
|---|---:|---:|---:|---:|---:|
| mixed, seed 1 | 300 | 329 | 2,922 | 9.801 / 10.939 / 15.562 / 15.702 | 10.945 |
| long-lag, seed 1 | 600 | 629 | 5,685 | 19.880 / 22.358 / 30.425 / 31.095 | 22.361 |

These are measurements of the v0.1c in-memory replay on this host, not gen-spec replay, a wire-format comparison, or an extrapolation to other systems. Run `python3 experiments/wire-sequence-cost/benchmark_replay.py`; `p95` is the nearest-rank 19th sample after sorting 20 values. FND-146 records the measurement.
