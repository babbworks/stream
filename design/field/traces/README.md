# Field trace corpus

Recorded or synthetic wire traces with expected outcomes. Replay is
deterministic: trace -> adapter -> Writer -> gen-spec-2 judge -> rows.
A trace that cannot be replayed is not evidence.

## Format

One JSON object per line (`.jsonl`). First line is the fixture header;
following lines are observations in wire order.

Header fields:

- `fixture`: id, e.g. `TR-serial-scale-001`
- `adapter`: adapter id from `../adapters.csv`
- `standing`: `synthetic` | `recorded` (recorded names source + date +
  consent/anonymisation)
- `board_setup`: boards, grants, and kinds the replay starts from
- `expect`: ordered expected outcomes, accept or refuse with code/clause

Observation fields:

- `t_ms`: milliseconds from fixture start (monotonic; wall time is
  annotation, never ordering truth)
- `port`: physical/logical source identity as the edge node sees it
- `bytes` or `registers` or `items`: the observation as received
- `note`: optional human annotation, never load-bearing

## Rules

- Every act an adapter can propose needs at least one accept trace and
  one refuse trace.
- Synthetic traces say so in the header. Recorded traces carry consent
  and anonymisation notes; customer/program identifiers never enter
  the corpus raw.
- Expected verdicts are stated before replay, not fitted after.
