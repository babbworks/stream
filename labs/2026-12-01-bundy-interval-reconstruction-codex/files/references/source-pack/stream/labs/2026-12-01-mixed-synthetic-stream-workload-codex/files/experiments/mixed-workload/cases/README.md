# Fixture suite and edge boundaries

`answer-key/` contains the hand-worked small case. `handoffs/` contains 150 fictional work episodes with overlapping human, agent, tool and machine activities. Assignment, parent, status and handoff are recorded as text properties; they are not formal capability delegation, proof of actual execution or validated causal links. All actors are roots. Some cases have an agent end marked failed; some have descriptive paused/resumed status changes inside an interval. Status labels do not split the interval and are not injected kernel refusals. The machine activities in handoffs close; the answer-key includes a machine open at the selected prefix.

`verify_cases.py` checks the small case's actual record positions, cites, timestamps, queue withdrawal and balances against hand-stated answers, then checks overlap with a second-by-second oracle. `verify_edges.py` exercises separate in-memory reader probes for an invalid `cites` and an authorized `retire`; neither alters the canonical case log. These probes are reader-specific behavioral tests, not an extensive conformance suite.

Still absent: multi-journal order, real late occurrence versus recording times, clocks with unknown comparability, real authority delegation, refusals encoded as persistent framing, corrections beyond a retire probe, and independently generated telemetry. The pinned reader and spec have not been shown to expose all of those distinctions. Do not manufacture them by backdating a single journal or treating asserted text as a validated link.

The unimplemented late-observation, multiple-journal, correction, and persistent-refusal cases have concrete [scenario definitions](edge-scenarios.md), with the missing representation decisions stated explicitly.
