# Mixed synthetic stream workload

## Question

How can a reproducible mixed human, agent, tool and machine workload produce a substantial replayable STREAM log useful across lens research?

## Sources and artifact

- [Fixture suite](files/experiments/mixed-workload/cases/README.md), including the [hand-worked answer key](files/experiments/mixed-workload/cases/answer-key/answer-key.md).
- [Public sample comparison](files/experiments/mixed-workload/public-sample/README.md): a pinned MIT-licensed example retained with attribution.
- [Public data scout](notes/public-data-scout.md): candidate datasets, limitations and mapping requirements. No external rows were imported.
- The generated workload, policy, generator, manifest and validation live in `files/experiments/mixed-workload/` after lab save.

## What was done

## Attempts and failures

An initial queue withdrawal omitted its required citation and the reader refused it with code 600. The generator now records the referenced queue entry and replay validates it. An initial verification run failed because the verification script was written from the wrong working directory; the corrected run is recorded separately. Both failures remain part of the lab history.

## What was learned

The scenario is fictional and only an exploratory workload. Reader acceptance is not a proof of conformance to other revisions, and the initial scenario does not yet model late records, nested agents, real signals or realistic access control.

A separate 15-entry hand-worked case now supplies independently checked intervals, queue time and balances. A 2,327-entry handoff workload adds human/agent/tool/machine episodes, failure outcomes and pause/resume status labels. Separate reader probes cover one rejected end and a retire. These are candidate fixtures and descriptive assertions, not proof of valid delegation or complete conformance.
