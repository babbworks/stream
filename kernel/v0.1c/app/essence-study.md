# Essence: first interaction study

Working design exploration, 2026-12-09. This is not a new Stream specification,
an adopted symbol standard or a completed Reader architecture. It examines the
v0.1c Reader experiment and the owner's direction for its first experience.

## What is the smallest useful experience?

The smallest useful experience is not the fewest marks on an empty screen. It
lets someone locate their log, create one deliberately, see its first entry,
understand whether the kernel could replay it, inspect what its visible marks
refer to, and reach additional information or an available action when needed.
For a fresh workspace, creation is the relevant action; for an existing log,
opening and inspection are relevant. This is a proposed floor, not a complete
list of everything a mature Reader must eventually do.

One candidate composition has three regions:

1. **Workspace:** where am I, what logs are here, and how do I open or create?
   The count is explicitly local to immediate child directories.
2. **Record:** what log is open, what did replay report, and what entries exist?
   Its first entry can provide navigable marks without replacing the record.
3. **Guide:** what does the selected thing mean, what is actually present, and
   where can I inspect more? The guide is contextual and contains no authority
   of its own.

These are responsibilities, not a mandate that every device has three fixed
columns. Following owner feedback, the next experiment uses an open field with
a collapsible workspace and optional context; the command dock sits below the
record. The visual ordering and the relationship between the mark, record and
guide need user review.

## One continuous story, three moments

- **Before a log exists:** the workspace is a place where creation is possible,
  not an empty imitation of a populated organization. Reader has interface
  language and a required initialization path; it does not assume the user has
  adopted an optional vocabulary or feature pack.
- **Creation:** paced seed steps expose what is computed, which premises are
  supplied and what results. Pause/step/skip and reduced-motion behavior remain
  essential. The proposed GENESIS, policy and roots are reviewable before an
  explicit commit. A seed computation or a hash alone does not create a log or
  prove all its laws were derived.
- **After acceptance:** entry 1 is a real record, not a congratulatory screen.
  Its log boundary, root principals, clock configuration, seed and required
  policy can be entered through marks in the record and read in the guide.
  Clock configuration is distinct from an authority time anchor. A root label
  is not authentication or a claim about a real person's identity.

The current experiment links the five marks to decoded GENESIS values and
offers full details. It keeps entries and their replay status visible, but the
init modal and completed-entry experience do not yet share a developed visual
animation or a unified presentation model. Its JSON detail is an inspection
fallback, not a finished educational explanation.

## Material and symbols

The design direction takes inspiration from marks, impressions and simple
tokens, with restrained typography and spacing. A geometric character may be
layered or contained in CSS/SVG without requiring a 3D rendering framework.
Shapes can illustrate relationships or act as labeled navigation. The current
diamond, circles, clock mark, Braille character and grid are **provisional UI
mnemonics**. They are not Sumerian artifacts, a historical reconstruction,
v0.1c wire characters, or proven one-to-one mappings to Stream primitives.

Relevant existing experiments:

- The v0.1c CLI offers NASA, Murray, Leibniz and Sumer initiation themes. The
  Sumer theme uses wedge characters to depict counts, rather than defining
  universal Stream meanings for those characters (`cli/stream.py`, `Sumer`).
- The earlier `reader/python/stream01b/views.py` defines glyph and Braille
  renderings for v0.1b header bytes. The older Reader's own labels describe the
  Braille dots as bits. This is a concrete encoding to study against v0.1c,
  not evidence that the same encoding is valid for v0.1c.
- `kernel/v0.1c2/seed/a1/creation.html` presents the seed construction; the
  current v0.1c app consumes the A1 trace rather than deriving a new standard.

Before assigning a mark a formal meaning, specify the exact object or bit it
represents, scope, source version, reversible mapping, collisions, display and
font fallbacks, accessibility text, and test vectors. Decorative glyphs should
be hidden from assistive technology when adjacent text carries their meaning;
encoded data should also have an accessible, textual equivalent. Unicode
availability, glyph appearance and Braille display behavior differ across
platforms. Never rely on shape, color, hover or animation as the sole carrier
of a necessary distinction.

## Architecture questions revealed by the interface

- Separate the log and kernel's actual values from their labels, symbols,
  explanations, preview packs and any derived assessments. A representation
  can change without silently changing a stored entry or its meaning.
- A selection should identify its source and position so that a guide can
  explain a recorded value, an unavailable input or a computed conclusion
  without conflating them. A reusable selection/inspection contract remains
  to be designed; this prototype uses direct browser state.
- Views arrange and offer interaction; Lenses are defined computational or
  visual analyses of distinctive log rhythms or dimensions. This guide is a
  View component, not a Lens.
- The CLI and browser should draw from the same underlying v0.1c Reader results
  where possible, even when their presentation differs. The app today has
  bespoke wiring and known replay/resolver limitations; it is not yet a stable
  component framework.
- Later, a stage might replace or combine controls rather than merely open
  panels. The stage should never silently adopt packs, perform actions or
  disguise a refusal or an unavailable result.

## Next comparisons

1. Compare a compact terminal-like record, this guided record and a more visual
   token-based arrangement using the same real GENESIS. Ask what each reveals,
   what it makes hard to find and whether it works without optional packs.
2. Design the end of creation and the first-record transition together. Keep
   supplied premises, executed operations, resulting tables and accepted
   GENESIS distinguishable; test cancellation and reduced motion.
3. Explore marks derived from actual entry structure, including a separately
   validated v0.1c Braille encoding. Show source bits and text beside any code.
4. Test multiple roots, missing policy, unavailable replay, long identities,
   many entries, keyboard navigation, narrow screens and different fonts.
5. Use the emerging principles to define a real module/selection interface and
   later feed a Master Reader Control. Do not lock stage names or claim a
   universal symbol language from this prototype.
