# Synthetic timing assumptions and rounded examples

**Status:** qualification note prompted by review of the current Bundy
examples. It identifies where the timing values came from; it does not
calibrate a realistic work-time distribution or generate new data.

## Why the example times look clean

The 15-position answer key is a **hand-constructed arithmetic fixture**.
Its relative activity spans are deliberately `[10,70)` (60 s), `[40,100)`
(60 s), `[50,60)` (10 s), and an open machine span beginning at 80 s. The
report window is `[0,120)` and evaluation is 120 s. This creates known overlap
and concurrency outcomes that a person can calculate on paper: 130 run-s,
130 actor-s, 90 wall-s and peak 3. The values are selected examples, not
observations and not estimates of typical human, agent, tool or machine work.

The 150-case **handoff workload** reuses fixed role offsets: human starts at
`+10` and ends at `+70` (60 s); agent `+40` to `+100` (60 s); tool `+50` to
`+60` (10 s); machine `+80` to `+110` (30 s). Case starts are jittered, and
cases are spaced by 180 seconds to create overlap. That varies concurrency
and ordering, but does not vary the role duration profile or model real
handoff timing.

The larger **mixed workshop generator** has more variability, but its
distribution is still authored for the scenario. `generate.py` selects
durations from `[10, 30, 90, 300, 900, 1800, 3600, 7200]` seconds and adds
0–30 seconds of jitter; start offsets are randomly selected in a ten-hour
day-shift window beginning at 08:00. This creates short-to-long jobs and
nonidentical timestamps, but the menu of durations, jitter width, day shift,
status rates, overlap and actor counts were not fitted to measured work.
The synthetic-workload README explicitly says its timing distributions are
illustrative and not inferred from external traces. The public process-mining
sample was not converted or used for calibration; it contains point events,
has an unspecified local time basis, and does not itself establish work
durations.

## What clean times are good for—and what they cannot establish

- Round numbers make arithmetic, window edges, citations and interval
  overlaps easy to audit in a small expected-answer fixture.
- A fixture can demonstrate a formula or identify a boundary bug without
  being statistically representative.
- Fixed handoff durations can stress concurrency and per-actor unions, but
  will create artificial regularity and may overstate or understate realistic
  run-length clustering.
- Discrete mixed-workload duration classes with small jitter test scale and
  feature diversity, but do not justify claims about expected load, typical
  latency, human pace, agent duty cycles or factory-floor behavior.
- A single synthetic distribution may miss the resource shape that matters:
  very long-lived opens, a large short-event burst, correlated handoffs,
  clock/capture delays, delayed closure, or many actors with skewed activity.

So the technically correct statement is that Bundy's arithmetic has been
explored on clear fictional cases and larger authored workloads. It has not
been validated against representative operational timing data, and the
current clean numbers should not be read as empirical findings.

## Keep semantic fixtures separate from workload assumptions

A future development plan could maintain separate roles for data:

1. **Hand-answer fixtures:** small, deliberately simple timestamps for
   formulas and endpoint semantics.
2. **Edge fixtures:** irregular integer-second times, equal-time events,
   near-window boundaries, varied overlaps, long opens, late arrivals and
   explicit occurrence-versus-recording delay. These test semantics, not
   population realism.
3. **Stress profiles:** declared parameter ranges and varied distributions
   for duration, inter-arrival gap, actor mix, burstiness, open rate and
   capture delay. They measure resource behavior under named assumptions;
   no profile should be called typical without evidence.
4. **Empirically informed profiles, if ever available:** retain source,
   consent/access, license, privacy treatment, timezone, mapping, filtering,
   missingness and transformation provenance. Do not backfill semantics the
   source data does not carry.

The generator parameters should travel with each profile so results can say
exactly which assumptions produced them. A random seed guarantees
repeatability; it does not give the distribution empirical authority.

## Open question

**BQ-56:** What timing diversity and provenance are needed before a workload
is useful for Bundy resource analysis, while keeping hand-answer cases
simple and unambiguous? The first immediate fix is qualification: label
existing timing data as authored assumptions wherever its results are
interpreted. A later workload study can decide whether to add duration
heterogeneity, burst/correlation profiles, recorder-versus-occurrence lag,
and stress tiers. This note does not alter the existing synthetic logs.
