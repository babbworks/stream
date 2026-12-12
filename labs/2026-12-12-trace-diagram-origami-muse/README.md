# Trace diagram, origami style

## Question

Does drawing one real v0.1c trace as a crease pattern — entries as folds,
relations as contact lines — show contacts that the log listing hides,
without inventing apparent contacts through layout?

Owner decision 8 (2026-12-12): sketch from a v0.1c vector, queued; bumped
to top of queue the same day. This is a lab sketch. It is not the kernel,
not a Reader view, and not a specification. The derived partial-order view
itself remains parked by owner decision 13; this sketch does not adopt it.

## Vector chosen

**KM03** (`kernel/v0.1c/vectors/kernel-v0.1c-moves.jsonl`): "A move record
(mu) reverses a time anchor: only a root or the anchor grant's granter may,
and the clock returns to the previous live anchor."

Chosen because it is among the richest traces in the vector set — nine
lines, six accepted, three refused — and its contacts are varied:
genesis and root authority, two time anchors on the same subject, an
anchor grant, a refused reversal attempt (705), an accepted reversal,
a re-anchor, a repeated reversal refused 602, and a nu continuation
refused 601. One trace therefore exercises explicit citation, inferred
authority, refusal, and clock return together.

## Diagram

![KM03 trace diagram](artifacts/km03-trace-diagram.svg)

Regenerate with `python3 files/trace_diagram.py`. Encoding:

- Each entry is a fold line through a labelled node, in log position order.
  Teal fold: accepted. Red dashed fold: refused, code in the node.
- Blue contact line: explicit in the vector — a `cites` reference.
- Purple dotted line: authority or subject relation inferred from the
  vector title and spec reading, labelled inferred in the diagram.
- Tan dashed line: plain log order, drawn only where it is not already a
  contact, so sequence does not masquerade as relation.
- Node layout is hand-placed for legibility. Distances, crossings and
  fold angles carry no meaning.

## What the drawing shows

- Entry 4, alice's anchor, is the contact hub of the trace: grant 3
  authorises it, entries 5, 6 and 8 all cite it, and the clock state
  after 6 depends on it. In the log listing that hub-ness is spread over
  five lines; in the drawing it is one visible centre.
- The three refusals touch three different things: 5 touches authority
  (who may reverse), 8 touches state (already reversed), 9 touches form
  (nu is not a lawful continuation here). Same red, different contacts —
  the diagram separates what a verdict list flattens.
- Entry 7, the re-anchor, contacts 2 by shared subject and 6 by clock
  return, not by citation. Contacts without `cites` exist and are exactly
  the ones a citation graph would miss; they are also exactly the ones
  most at risk of being invented by layout, hence the inferred styling.

## What this does not prove

- It does not prove a partial-order view is well-defined, wanted, or
  computable from entries alone. Inferred contacts here were supplied by
  a human reading the vector title; no independence criterion was tested.
  That criterion remains the replay probe's and EXT-WORK-002's open work.
- It does not show folded state. There is no stack order, no layer
  ordering of entries touching one book or anchor, and no claim that
  origami layer order maps to anything in Stream.
- Layout crossings are artefacts. Any contact not listed above is not
  asserted, however the lines happen to cross.
- One trace, hand-drawn. Nothing here generalises to traces with
  quantities, books, batches or compound entries, none of which KM03 has.

## Standing and next step

Lab standing only; preservation of the sketch is not adoption of a view.
Register thread EXT-WORK-002 stays parked: the static sketch it asked for
now exists, but the derived partial-order view specification and the
independence criterion remain owner-gated open work. Judgement asked of
the owner: does the hub-and-contact reading earn an interactive or
computed version, or is the analogy exhausted at one static sketch —
which the register row already names as a possible result.
