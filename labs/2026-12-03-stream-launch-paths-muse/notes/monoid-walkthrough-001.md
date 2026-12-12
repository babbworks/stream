# The monoid at work — a walkthrough (companion to the monoid explanation)

**Purpose:** a second block of explanatory text to sit alongside the
monoid explanation (the plain semi-technical account of the 8-element
link monoid) when making a video — for example, as a second source in
NotebookLM. It gives the video its setup, its worked example, and its
payoff. Written in the same voice, self-contained, and checked against
the code (`reader/python/stream01b/kernel.py`) and the law tests
(`kernel/v0.1c/tests/test_laws.py`).

## Why a monoid at all

A STREAM log is a sequence of entries — acts, one after another. Each
entry sits at a position, a number c from 0 to 127, and each entry
cites the one before it: a link from one position to the next. The
question the system has to answer, for every entry, is: which positions
can follow which? You could answer that with a table — a list of all
768 allowed pairs, written down in advance and looked up. But a table
is precoded: someone has to write it, and if the logic changes, the
table has to change. The monoid answers it differently. The allowed
steps are exactly the moves of the monoid — eight moves, built from
three generators. So the rule is not a table you look up; it is a
structure you compute from. The log records the acts; the monoid
decides which acts can follow which.

## A worked example — start at position 0

Position 0 means every bit is clear: the relation is "in", and D, O,
M, and F are all off. Apply the eight moves:

- Do nothing → 0.
- μ, undo (flip D) → 1.
- ν, the other side (flip O) → 8.
- σ, settle (clear M) → 0. M is already clear, so settling does
  nothing — the move lands back where it started.
- μ then ν → 9 (D and O both flipped).
- μ then σ → 1 (the same as μ alone, because σ does nothing here).
- ν then σ → 8 (the same as ν alone).
- μ, ν, then σ → 9 (the same as μν).

So from position 0 there are only four distinct places you can go: 0
(stay), 1 (flip D), 8 (flip O), and 9 (flip both). The eight moves
collapse into four, because settling does nothing when M is already
clear.

## A second example — start at position 16

Position 16 means M is set and everything else is clear. Apply the
eight moves:

- Do nothing → 16.
- μ (flip D) → 17.
- ν (flip O) → 24.
- σ (clear M) → 0. This time settling does something: it clears M and
  lands at 0.
- μ then ν → 25.
- μ then σ → 1 (flip D, then clear M).
- ν then σ → 8 (flip O, then clear M).
- μ, ν, then σ → 9 (flip both, then clear M).

This time all eight destinations are distinct: 16, 17, 24, 0, 25, 1, 8,
9. Because M was set, settling actually moves — so no two moves
coincide.

## The asymmetry

Compare the two examples. From 16 you can step to 0 (settle — M goes
from set to clear). But from 0 you cannot step to 16 — that would mean
setting M (clear to set), and there is no move that does that. You can
settle, but you can't unsettle. That is the one-way street in the rule:
M only ever goes set to clear, never the other way. And a step like
0 → 2 is not allowed at all: 2 differs from 0 in a bit that isn't D,
O, or M, and the monoid has no move that touches that bit. So the rule
has a sharp boundary: only D, O, and M can change, and M can only
clear.

## Why the count is 768

There are 128 positions and 8 moves, so 128 × 8 = 1,024 pairs. But for
the 64 positions where M is already clear (like position 0), the four
moves that include σ collapse onto the four that don't — 64 × 4 = 256
duplicates. 1,024 − 256 = 768 distinct steps. The two examples above
are that arithmetic in miniature: from 0, eight moves give four
destinations (four duplicates); from 16, eight moves give eight
destinations (no duplicates). Another way to see it: the 64 positions
with M clear give 4 distinct destinations each (64 × 4 = 256), and the
64 positions with M set give 8 each (64 × 8 = 512), and 256 + 512 =
768. Half the positions behave like 0, half like 16 — and the total is
768.

## The payoff — the seed unfolds

The monoid is the seed: three generators, eight moves. Through the
steps, it generates the whole structure — the 128 positions and the
768-pair rule. Neither is built before the other; they are co-derived,
the laws and the 128 together. The log starts from one unit of kind
(the mark, c = 0), and the first entries follow by the monoid's moves —
each entry a step the monoid allows, each link a pair in its image. The
monoid doesn't just check the log; it *is* the shape of the log's
unfolding.
