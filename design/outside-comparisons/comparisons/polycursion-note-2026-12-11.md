# Polycursion — outside sources and note

Logged 2026-12-11, as sent by the owner. This is a research note for comparison, not a spec change and not an adopted direction.

## Sources

1. Adaptive dynamical networks — Berner, Gross, Kuehn, Kurths & Yanchuk (2023), *Physics Reports* 1031, 1–59. DOI: 10.1016/j.physrep.2023.08.001. Open version: https://arxiv.org/pdf/2304.05652
   - As given: https://www.sciencedirect.com/science/article/pii/S0370157323002685
2. Graph dynamical systems and update order — "Update sequence stability in graph dynamical systems", *Discrete and Continuous Dynamical Systems – Series S* 4 (2011), DOI: 10.3934/dcdss.2011.4.1533
   - As given: https://www.aimsciences.org/article/doi/10.3934/dcdss.2011.4.1533
3. Winskel on concurrency and event structures — Glynn Winskel, "On Probabilistic Distributed Strategies", ICTAC 2015, 20 pages. Repo copy: `winskel-ictac-2015.pdf` in this folder (included by owner decision 2026-12-12)
   - As given: https://www.cst.cam.ac.uk/~gw104/ICTAC.pdf
4. Petri nets in manufacturing — "Challenges in Application of Petri Nets in Manufacturing Systems", *Electronics* 10(18), 2305 (2021)
   - As given: https://www.mdpi.com/2079-9292/10/18/2305
5. Domain theory and fixed points — "Domain theory", 02245 Program Verification, Fall 2022 (DTU lecture notes)
   - As given: https://cmath.eu/02245-F22/lecture-04/domain-theory.html

Related branch on remote, found in the 2026-12-11 fetch: `origin/codex/polycursion-research-program` (4382ad5, "docs: expand polycursion research program", on top of main 4372512). Not yet reviewed.

## Note, as sent

Yes. There are established mathematical tools close to polycursion. The key is that "lattice" can mean different things: a grid of coupled processes, or an ordered space of states. Polycursion may need both, alongside a model of concurrency.

- Coupled and adaptive network dynamics are closest to the equation you proposed. Each component has a state, interacts with a neighborhood, and updates; adaptive-network models also let the connections change with the states. That gives us a foundation for investigating trajectories whose relationships evolve over time. Adaptive dynamical networks review, graph dynamical systems and update order
- Event structures model events with a partial order of causal precedence, plus conflict or incompatibility. Independent events can be concurrent without being forced into one causal sequence. This could help distinguish STREAM's serialized log order from the causal order among activities: an entry's position in the log need not mean its activity caused an earlier-positioned activity. Winskel on concurrency and event structures
- Petri nets model processes, shared resources, choices, and synchronization. They're especially relevant to factory output, work handoffs, and partnerships where multiple paths compete for or depend on the same resources. Their analysis can ask whether a process deadlocks, reaches a desired state, or violates a safety condition. Petri-net challenges in manufacturing
- Order and lattice theory may help with accumulated knowledge and dependencies. If states are ordered by "contains at least this much established information," and an update rule is monotone, fixed-point theory can identify stable closures of what follows. But the theorem's conditions matter: monotonicity on a complete lattice guarantees fixed points; it does not establish that every organizational process converges or behaves monotonically. Domain theory and fixed points

A promising synthesis for STREAM research would be:

event paths with causal order + an interaction graph that may change + local state-update rules

Then use a lattice only for the parts that truly form an ordered information or permission state. Corrections, revocations, conflicting reports, and changing authority may be nonmonotonic, so they need explicit treatment rather than being forced into a monotone model.

That synthesis suggests rigorous tests: does replay order change the result for independent paths? When do paths conflict or synchronize? Can feedback cycles oscillate or stabilize? Does changing an interaction link alter later possibilities? Which properties can Lean prove about all valid traces, and which need scenario or usability tests?

So your lattice intuition is productive, but polycursion likely isn't one lattice. It is a family of interacting paths whose causal structure, state ordering, and update rules may each require a different mathematical tool.

## Standing

- Research comparison material only. No spec decision, no Reader change, no adoption implied.
- Next step (queued with the orientation agent, phase 2): compare each source against the STREAM master overviews once those are identified, keeping analogy separate from claim, and tagging insights as resonance / open question / amusing comparison only.
