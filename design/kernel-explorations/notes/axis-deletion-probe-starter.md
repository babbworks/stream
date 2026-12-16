# Axis-deletion probe starter — proposal only

Status: probe design (EXT-WORK-061 starter). Nothing adopted. DC1 parked.
Registration is not adoption; the app0zai tweet is method inspiration, not
evidence.

## Question

For each axis F, S, M, O, R, D (coordinate
`c = 64F+32S+16M+8O+2R+D`, R two bits, phase separate): if the axis is
deleted/merged, what legal/refusal distinctions collapse, and can the
remaining encoding compress legal sequences below the distinction bound?
Earn-its-bit as impossibility/collapse, not usage count.

Prior evidence: 96 live positions, 17 one-act / 30 two-act behaviours,
axes stipulated, minimality not proved (PR121). O earned 20/64 at act,
more at settlement/in-rule C. F stored+checked kept (d-111): derived/
dropped accepts src-stripped reported grant as enacted authority, saves
no bytes. S: no single-act verdict, two-act placement consequence.

## Method per axis

1. Quotient the 128 positions by deleting the axis; list merged pairs.
2. Replay corpora (52 vectors, 1,043 logs, 3,192 phase probes) under the
   quotient: verdict collisions where merged twins had opposite verdicts.
3. Continuation topology: merged neighbourhoods, reachable/refused edges
   lost, dead positions created/removed (M=1,D=1 corner is 32 positions).
4. Authority attacks per axis: forged stratum (F), substance swap (S),
   pending-as-committed (M), foreign principal (O), relation confusion
   (R in/is/may/to), direction reversal (D).
5. Encoding bound: bits needed to restore collapsed distinctions vs bits
   saved; if restoration costs >= saved, axis earns its place.

## Metrics table to fill

| Axis | Merged pairs | Verdict collisions | Refusals lost | Attacks newly accepted | Restoration bits | Verdict |
|---|---|---|---|---|---|---|
| F | | | | | | keep (d-111) |
| S | | | | | | test hardest |
| M | | | | | | |
| O | | | | | | keep (d-113, in-rule C) |
| R | | | | | | |
| D | | | | | | |

## Recommendation going in

Keep F and O — both have attack evidence, not just counts. Test S hardest:
it is the axis most likely to be annotation-shaped. M/R/D expected to
earn via phase/pending, relation legality, and reversal respectively, but
each must show a collapse counterexample, not assert one.

## Limits

Finite corpora: no collision found is not proof of redundancy. Quotient
replay needs the PR128/PR137 models' limits stated; shared clause core is
not independent evidence. No kernel change from this probe alone.
