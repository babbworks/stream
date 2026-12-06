# Bundy Lens: A Vision for Seeing Work in Time

**Status:** exploratory white paper; proposes a direction, not a method or product commitment  
**Updated:** 2026-12-06

## Work leaves traces, not a complete picture

A log can record when an activity begins and when it ends. From those marks, a reader can reconstruct intervals and compare them across people, agents, machines, tools, and places. That sounds simple until several activities overlap, records arrive late, clocks differ, evidence is incomplete, or one person asks what “time spent” means.

Bundy is the lens family for examining recorded intervals. Its promise is not a single clock or a universal report. It is a disciplined way to make time-based views from evidence while showing how each view was made and what it cannot establish.

The family could help a person understand their own workday, a team see handoffs, an operator inspect agents currently recorded as active, or a factory floor compare concurrent work across machines. The same basic questions recur at each scale: which activity was recorded, by whom, over what interval, alongside what other activity, and with what degree of coverage? Larger scale makes the answers more useful and the cost of careless inference higher.

## A lens is a declared way of seeing

A lens should not quietly decide what its user meant to ask. It should expose a clear starting view, useful filters, and controls whose effect is visible. A person might narrow by actor, machine, activity, time window, status, or evidence source. Some controls can be shared across lens families; others belong to Bundy's interval model. A user may temporarily explore a view or save a focused version for a dashboard.

These controls do not all do the same kind of work. Some decide which evidence qualifies before interval pairing. Others select complete intervals after reconstruction. Still others only group or arrange the result. Keeping those stages separate lets users understand why a record is present or absent and prevents a filter from changing the meaning of a boundary by accident.

A Bundy view might show open recorded spans beside closed intervals, but “open” is a statement about the log prefix, not proof that a person or process is still working. A dashboard can become current by moving its evaluation time and refreshing its replay basis. If the system needs stronger liveness claims, it must bring in separately declared heartbeat or presence evidence.

## Time has several honest answers

Two overlapping runs of one minute each can add to two run-minutes while covering only ninety seconds of wall time. If one actor performed both, the union of that actor's time is ninety seconds. If two actors performed one each, their combined actor time is two minutes. A peak concurrency count adds another answer. Each is correct under its own definition; none should be casually relabeled as the one true amount of work.

A useful lens keeps these measures distinct and makes their basis inspectable. It can say: this sum counts every selected run; this actor total unions intervals per actor; this wall measure counts each instant once; this concurrency measure counts simultaneous runs. A user can then choose the question that fits their analysis without a hidden report default converting one measure into another.

The evidence also has a boundary. Bundy can be exact over the records it replayed and still know nothing about unrecorded work, unseen logs, missing capture, or a clock that cannot be compared. Responsible views state that limit alongside the number.

## Readers should serve many lenses

A reader sits between a collection of logs and the lenses that need to interpret them. It can verify and replay records, resolve declarations and links, expose exact source positions, and make repeat work cheaper through carefully managed indexes or caches. It might be used through a command line, a headless service, a browser interface, or paced playback for research and learning.

The Reader should preserve the record's meaning and make its own interpretation visible. A lens can then declare what evidence it needs and compute its own result. This balance supports reusable infrastructure without making Bundy the hidden policy layer for every future view. Other lenses already point to different needs: open-state freshness, version deltas, event indexes, sampled signals, accounting units, queue transitions, plans, and declared baselines. Designing the Reader against those demands now may prevent a narrow first lens from hardening into the only way to read.

There may also be consumers that need carefully constrained direct access to logs. That is a deeper service question: how to expose evidence without bypassing verification, authority, visibility, replay cutoffs, or provenance. The design should leave room for that question rather than assume all future consumers fit one adapter.

## Resource use is part of lens design

A view that looks small can require replaying a long history, retaining Reader state, building interval indexes, sorting endpoints, and returning thousands of detail rows. Keeping many dashboards open across many machines can multiply those costs. Sharing work may save computation but hold more memory. Caching may make a view responsive but preserve stale or no-longer-visible information. Streaming a result can reduce response memory while leaving replay and aggregation costs intact.

The system therefore needs to treat compute, memory, update rate, output size, cache lifetime, and freshness as part of a lens's operational design. It should make work reusable where the evidence basis is identical, and invalidate it when the method, specification, visibility, or log prefix changes. It should offer smaller aggregates when the consumer needs a summary, without pretending a compact response required no scan.

Local experiments give us reasons to investigate these costs, not capacity promises. A synthetic log is a controlled instrument. Its timing patterns are assumptions, not measurements of human or agent work. To plan for constrained machines and large fleets, the project will need workload diversity, independent answer keys, process memory measurements, concurrent queries, and separate accounting of replay, projection, serialization, and retained caches.

## Build understanding before hardening behavior

The current Bundy lab is doing the work a first lens should do: isolate alternatives, trace what the v0.1b record permits, test precise cases, and make uncertainty visible. It has found that STREAM's versioned Reader interface does not yet expose the occurrence time Bundy needs. It has explored pairing, clipping, overlap, actors, coverage, saved views, and incremental updates. These are research results, not adopted rules.

A good next phase is selective, not endless. Resolve the rules that materially change answers first. For each one, list plausible choices, show the effect on a compact example, create a distinguishing fixture, and record the decision. Then specify a first method version with explicit compatibility, evidence inputs, replay cutoff, arithmetic, outputs, provenance, controls, and conformance cases. Keep implementation adaptation downstream of that review.

The goal is more than a Bundy report. The worked method should leave STREAM with a reusable design language for lenses: how they declare evidence, expose controls, compose with other views, describe freshness and coverage, and account for resource demands. Later lenses can use that language while bringing their own questions.

Bundy will be successful when a reader can inspect a result, understand which records and rules produced it, change the view without changing the evidence underneath, and know where the answer stops. That is a stronger foundation for personal dashboards and large-scale operations alike.
