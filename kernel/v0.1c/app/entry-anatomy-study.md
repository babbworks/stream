# Reader entry anatomy: first comparative study

Working proposal, 2026-12-09. This stage compares the presentation of real
decoded v0.1c entries. It does not adopt a glyph dictionary, filter semantics,
or a record-construction protocol.

## One entry, seven treatments

The fictional `examples/reader-study` log has 33 entries. Each was encoded
and replayed by the reference implementation. Pick an entry number and open
**Compare entry treatments** in the side panel to see its actual first fact in
all seven treatments. Multi-fact entries show each fact in that panel.

| Treatment | What is prominent | What it helps us ask |
| --- | --- | --- |
| Human reading | Reader-generated wording based on the actual fields | Can a line make sense without exposing the full wire structure? |
| Symbol stamp | Coordinate plus relation, active bits and verdict, alongside human wording | Can 2–6 marks make a recognizable pattern without asserting an unsupported domain? |
| Plain | Relation/phase and role values | Can we understand the entry without learning a symbol vocabulary? |
| Header slots | F/S/M/O/R/D, phase and declared roles | Can each structural choice be checked without decoding a glyph? |
| Cell portrait | U+2800 + cell coordinate and role values | Can a dense coordinate be recognized without mistaking it for a whole entry or a byte? |
| Raised | Relation with active-axis marks as superscript, plus phase and roles | Can modifiers be read as part of the act without becoming clutter? |
| Layered | The same marks partially overlaid on the relation | Does a more compact composition stay legible when several axes are active? |

The interlaced marks are provisional interface choices: F ◦, S ∎, M ◇,
O †, D ×; zero bits draw no mark. Relation glyphs are ∈, ≡, ⊢ and →.
The encoded coordinate and decoded relation drive these marks. Their legend
is exposed by selecting the interlaced header. They are not historical
translations. Phase corners are presentation conventions. No symbol alone
proves acceptance, authority, state, a link or a human interpretation.

The current line includes available role values, a recorder, source, move/cited
path, verdict and an indicator for remaining extras where space allows. The
full decoded fact, values, entry and verdict remain in the side panel. Long
visible values can be clipped; they must not be mistaken for complete values.
The sample's intentionally refused entry 8 must remain refused in every
view. A sample with more than three facts keeps the main line compact, with
all facts available in the inspector.

## What this fixture tests

| Entry | Visible pressure on the design |
| --- | --- |
| 1 | GENESIS; blank coordinate; label, roots and hashes exceed one line. |
| 2 | A time anchor; role and integer value; a clock setting is not an anchor. |
| 3 | Four populated roles, a quantity and a step qualifier. |
| 4 | A grant with a list-valued kind and a validity condition. |
| 5 | Pending coordinate 22 and a new identity. |
| 6 | Sigma move citing 5.0; coordinate alone does not reveal that relation. |
| 7 | Reported sample, source and a non-instant phase. |
| 8 | Same basic shape as 7 but a resource-bit mismatch; kernel refusal 500. |
| 9 | Text note associated with the log; long text as an `is` value. |
| 10 | Comment about an existing book identity. |
| 11 | Reported note about a book, with a source and sample phase. |

The first eleven are useful line-anatomy cases. Entries 12–33 add a coherent
company scenario: people, orders, tasks, a machine and inspection; movement
states; notes; a compound entry; two clock anchors and a reversal; and explicit
machine → zone → building `in` facts. Together these cover a useful set of
connections, time and location without claiming complete grammar, phase,
authority, value-type or Unicode/font coverage.

## Questions for review

- Which entry fields can be visually compressed without forcing a detail-panel
  visit for every ordinary line? Are missing or clipped values obvious?
- Do raised and layered marks stay distinguishable at ordinary and high zoom,
  on narrow screens, and when several bits are present? Is there a better form
  or placement consistent with the supplied diagrams and clay references?
- Can a reader tell the stored coordinate from an inferred interpretation,
  the original verdict from later support assessment, and a move from a link?
- Can any visible mark be selected and identified precisely enough to become a
  future include/exclude filter? In a compound entry, must multiple conditions
  refer to the same fact, or may they match different facts?
- Could the same vocabulary become keyboard-focusable choices in a future
  composer without implying that every visual combination is authorized?

The filter and composer are not implemented by this study. Their shared field
and value identities are an architectural requirement to investigate after the
line treatments have been compared; they must consult the actual grammar,
register, live state and kernel, not just the displayed marks.

## Reference threads and construction-level forms

The earlier v0.1b `symbol-layer.md` and `symbol-layer-specimen.md` explore
placing marks next to source, kind, subject, links and recorder, as well as
composing them in the header. The 2026-12-01 reference Reader's `views.py`
provides compact, complete, symbol and plain-reading views. These are useful
precedents, not v0.1c wire-byte rules. The present study adds role marks next
to values in the human-readable movement line and combines Braille with other
Unicode marks in the stamp.

Separately, the Sumerian token references suggest exploring an envelope for a
log or pack boundary, a rolled impression for a sealing act, and marked or
grouped forms for declarations and organizational structure. These are
possible Stream interface analogies, not claims of one-to-one historical
meanings or decisions about authority. Any mark for money requires a named,
verified domain declaration or explicit profile: a transfer or a record-class
bit alone is insufficient. Legacy unit references and proposed money profiles
are not automatically bound to a log.

The small character line below search is a read-only index of characteristics
found in the open log. It counts entries once, identifies its basis and opens
an explanation when selected. Include/exclude filtering and its compound-fact
scope remain future work.

## Emerging View inventory

| Candidate | Proposed type | Purpose and evidence |
| --- | --- | --- |
| Log | Primary | Open a log and work with its entries, controls and status. The current compact Reader is an experiment. |
| Comments | Primary | Gather text-valued `is` records whose kind is explicitly labeled Comment, Note or Journal note in the current local label preview. It is a usable fixture-driven view; labels are annotations, not kernel semantics. |
| Item context | Secondary | From a selected identity and originating entry, summarize the item, show ranked references and explicit `in` relationships, offer time-anchor scope, and navigate to supporting entries. |

Primary and secondary are working categories, not an adopted exhaustive
classification. The current Comments View only makes a transparent grouping
from the preview label plus text value; a particular comment's subject/object
reference is not proof that it formally comments on a specific record. A Lens
remains a computational or visual analysis of a log's patterns. The context
panel ranks direct evidence by selected identity kind: book references,
kind-role uses, place-containment facts, then other roles; all references are
one action away. It starts with the selected entry's time anchor, and can scope
the canvas to entries governed by that anchor. Anchor time is explicit UTC
seconds from the wire; entry position remains visible as a separate sequence.
Location is shown only when an explicit decoded `in` fact supports it. These
paths aid navigation and action; they do not score relevance or infer causality.

An item-context View should distinguish the selected entry's position from
present state. Nearest positions are a navigation aid, not a relevance or
causality score. State at a historical point and ranked supporting filters are
not yet provided by this prototype; do not imply that current balances or
later evidence existed at the selected entry.
