# Adaptive dynamical networks — full-read summary (EXT-SRC-002)

**Standing.** Research guidance, never normative. Registration is not
adoption; nothing here changes the spec. Summary-level only under the
owner rule of 2026-12-12: full read completed (decision 16), summary and
quick relevance opinion recorded, full origami-style comparison only on
explicit owner ask. Posture A (compare as-is) throughout; no Posture B
candidate proposed. Baseline: main `947ba91`.

**Source.** Rico Berner, Thilo Gross, Christian Kuehn, Jürgen Kurths &
Serhiy Yanchuk, "Adaptive dynamical networks", *Physics Reports* 1031
(2023), 1–59. DOI 10.1016/j.physrep.2023.08.001. Read in full, section
by section (§§1–16, acknowledgements; references [1]–[577] skimmed by
sampling, not entry by entry), in the arXiv version
arXiv:2304.05652v1 (submitted 12 April 2023; manuscript footer
"Preprint submitted to Physics Reports April 13, 2023"). The arXiv
manuscript runs to p.71 plus references, so pagination at minimum
differs from the 59-page journal version; textual identity between
arXiv v1 (pre-acceptance) and the published version is **not** claimed,
and post-April revisions are unexamined. Licence not verified for
either version in this pass (institutional records describe the journal
article as open access; that was not verified against the publisher).
Citation and link only; no PDF committed. Figures not visually
inspected; equation rendering in text extraction partly garbled, claims
here rest on prose.

## Summary in its own terms

An adaptive (coevolutionary) dynamical network is a network whose nodes
have dynamical states and whose connectivity — links, weights, or
delays — changes over time **as a function of those node states**, which
the changing connectivity in turn affects. That closed feedback is the
definition (§§1, 2.3). Excluded neighbours: temporal networks (topology
on a prescribed schedule, independent of state), growth models without
node dynamics, single-unit adaptivity absorbable into the node model,
and per-node (vertex) gain control.

Formalism: node states with local dynamics plus pairwise coupling
through adjacency/weights; adaptivity promotes link variables to state
variables with their own evolution law depending explicitly on endpoint
states, or an event/operator form for binary links depending on state
and history. Adaptive delays make the system history-dependent.
Classification axes: event-based (discontinuous, threshold-triggered)
vs continuous adaptation; slow vs fast link timescale, with much
tractable theory in those limits. The paradigmatic continuous model is
adaptively coupled phase oscillators, a continuous surrogate for
spike-timing-dependent plasticity (STDP).

Applications surveyed: neuroscience (STDP, structural plasticity),
physiology (two-layer oscillator model, sepsis hospitalisation by age),
machine learning (a deep network during training is adaptive; inference
is static; reservoir computing), control (edge-based gain adaptation
stabilising synchronisation, edge snapping, speed-gradient cluster
control), power grids (swing equations with inertia rewritten exactly
as adaptively coupled oscillators via pseudo-coupling weights, on an
invariant submanifold), social/animal systems (adaptive cooperation,
bounded-confidence opinions, adaptive voter model: low rewiring gives
consensus, high rewiring fragmentation), epidemiology (adaptive SIS:
rewiring away from infected raises the invasion threshold but accumulates
susceptible–susceptible links, giving hysteresis and explosive
transitions; topology acts as a memory written and read by dynamics),
transport (conductance adaptation minimising dissipation), climate
(proposal only; authors state they know of no genuinely adaptive
climate network model), and adaptive delays (least studied).

Phenomena: complete synchronisation (classical master-stability method
fails, extended version exists), frequency clusters, solitary states,
recurrent synchronisation (slow hidden link variables switching sync
on/off), self-organised noise resistance, rich multistability,
explosive synchronisation with hysteresis, heterogeneous nucleation,
chimera states. Methods: rigorous theory "still in its infancy";
mean-field/graphon limits proven only for special local rules; moment
equations need closures that work for adaptive SIS and fail for the
adaptive voter model (fragmentation breaks mixing assumptions);
multiscale slow manifolds generically lose normal hyperbolicity even on
a triangle motif; codimension-two bifurcation framing (static parameter
vs adaptivity parameter). Open problems stated include event-based vs
continuous approximation, generalising small-system results, mean-field
theory, multilayer/hypergraph interplay, and the inverse problem of
inferring topology and adaptation rules from observed dynamics.

## Quick relevance opinion (summary level)

Genuine contacts, analogy-labelled: co-evolution of state and
interaction graph beside STREAM's contact/entity graph changing only
through recorded acts (grants, delegation, revocation); event-based
rewiring and edge snapping as nearest shapes to grant/revoke acts;
STDP order-sensitivity as a physical precedent for sequence being
semantic; topology-as-memory beside current graph as derived view over
history; transport/power-flow adaptation and cascading failure as
stream-irl modelling vocabulary (feeds EXT-WORK-030, does not replace
it); hysteresis/multistability/fragmentation as external warning that
current-state-only views mislead and path determines stable state.

Sharp divergences: continuous, approximate, statistical dynamics
(ODEs, densities, closures, limits) vs exact finite discrete
append-only log with deterministic replay — there is no mean-field
STREAM. No authority: links change because an equation says so; nobody
grants, nobody is refused, validity has no counterpart. Synchronisation
and consensus are the field's telos; STREAM preserves distinctions and
order. No contact with 128 positions/monoid, algebraic composition, or
Reader/views (clusters are not views). Nodes are typically fixed,
homogeneous, links conserved; STREAM entities are minted, typed,
heterogeneous, links not conserved.

Net: a neighbouring discipline's map of state↔structure feedback and
path-dependence warnings, valuable mainly contrastively — link change
as law vs link change as granted act, approximation where exact replay
is unavailable. Not a source of kernel mechanisms.

## Minute findings and unprobed areas

Recorded uniformly in findings register (FND-039 to FND-041) and as
observation rows EXT-OBS-209 to EXT-OBS-214. Parked work:
EXT-WORK-043 (event-based rewiring typology note), EXT-WORK-044
(path-dependence warning extract), EXT-WORK-045 (licence and
published-version check). EXT-WORK-020 dispositioned done by this read
together with the domain theory read. Companion reference [577],
"Perspectives on adaptive dynamical systems" (arXiv:2303.01459), noted
as possible sibling source; not ingested (owner scoping question).

Owner question: is a full comparison wanted for this source, or is
summary-level enough?
