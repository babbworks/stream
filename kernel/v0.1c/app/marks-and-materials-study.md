# Essence research: marks, clay and the Stream charts

Working study, 2026-12-09. This records sources and design opportunities, not
an adopted historical-symbol dictionary, Reader specification or kernel change.

## Existing Stream material

- `labs/2026-11-30-primitives-verbs-lineage-muse/artifacts/stream-in-clay-bullae-unicode.html`
  proposes four relation glyphs and axis modifiers inspired by clay, plus
  enclosure and Unicode combinations. Its 2026-11-30 pasted examples had an
  S-bit error; the exhibit records the correction. Its historical attributions
  and one-meaning-per-axis interpretation need independent assessment. It is
  marked proposed, not adopted.
- The same lab's `stream-in-clay-v2-complete-record-grammar.html` explores a
  17-slot record. It predates and is not the v0.1c binary wire grammar. Its
  named choices and reconstructed terms must not be treated as kernel rules.
- `labs/2026-11-30-v0-1b-direction-claude/files/docs/labs/v01b-direction/handoff-braille-view-pack.md`
  documents byte-to-Braille and a distinct v0.1b header arrangement; it is a
  proposed Reader view, not a kernel decision. Byte-to-Unicode is general,
  but byte interpretation must use the target version's grammar.
- `kernel/v0.1c/cli/stream.py` offers `sumer`, `leibniz`, `murray` and `nasa`
  initiation themes; Sumer depicts numeric counts with wedge characters. The
  A1 seed implementation and trace are in `kernel/v0.1c2/seed/a1/seed.py`.
- The v0.1c spec, `kernel/v0.1c/tests/test_laws.py`, and A1 seed govern the
  comparison. `labs/2026-12-08-v0-1c2-seed-math-claude/README.md` describes the
  A1 computation and its supplied assumptions and explicitly limits its claim.

## What the supplied charts contribute

The eleven user-supplied images are design references; their status and source
revision need confirmation. They show related representations, not eleven
distinct kernel objects:

| Images | Representation | Potential Reader use / qualification |
|---|---|---|
| 1, 11 | Six lines or three lines show bit patterns. A straight line and a broken line distinguish two values. | An optional structural rendering of the lower six bits, or the low three bits of a cell. The seventh F bit is separate; hexagram tradition and Stream semantics are not the same. Unicode hexagram code points are not ordered as simple binary integers. |
| 2 | 128 coordinates by relation/direction and F/S/M/O, with glyph, optional word, bits and Braille mark. | A navigable vocabulary map and compact cell explanation. A coordinate is not a complete fact, and a displayed word is not a kernel operation. |
| 3, 4 | The whole log as a byte ribbon; an animated one-byte Braille cell. | A reversible raw-byte inspection mode with byte offsets and boundaries. It must use the actual log, and distinguish controls, headers and data according to v0.1c decoding; displaying bits is not literary Braille. |
| 5, 6 | Seven-dimensional hypercube projected into 2D/animated geometry. | An optional explanation of bit adjacency. The full cube's 448 undirected edges are not all permitted or executed continuations. A projection may overlap points. |
| 7 | Sixteen eight-position stems as transit maps. | A focused, legible local neighborhood for one selected coordinate. Lines show candidate move relationships; the full kernel still checks cited entries, authority, state and other guards. |
| 8, 10 | Eight-element move monoid and the 768 coordinate pairs, including stays; a circular visualization. | Explain algebraic reachability and the distinction between a move map, a possible source/target pair, and an actual accepted move. Counts do not prove a particular action was authorized. |
| 9 | 128 coordinates × four phase combinations. | Explain phase as a separate dimension. Actual acceptance and effects still depend on rules and state, not color alone. |

The images contain differing words for the same coordinate: for example image
2 labels c=0 JOIN and c=22 HOLD, while image 7 labels c=0 OPEN and c=22
RESERVE. Treat this as a source/revision or label-profile question; do not
silently select or merge a list. Source of each word and its decision status
must be checked. Likewise, image captions use broad terms such as “undo” and
“settle”; the v0.1c move and guards, not a label alone, determine behavior.

The supplied animations were also sampled across their full duration. The byte
animation moves from preamble through GENESIS and later entries to the seal;
the cell, hex value, binary value and position change together. The cube
animation begins with an almost empty field, builds successive line families,
rotates the projection and highlights a short example path. Their value as
interface references is not just their diagrams: restrained typography, pale
field, thin colored lines and timed emergence allow detail to become visible
without presenting the whole system at once. Sampling is not a full audit of
the underlying animation code or all its historical labels.

The image 3 byte-to-Braille rule is `U+2800 + byte`, a lossless 256-value
representation if character boundaries and exact bytes are retained. This is
not the same as saying the cell number is a whole v0.1c record: the v0.1c lead
byte and optional header, move, mask, values, time, links and extras have their
own grammar. Do not carry the v0.1b two-byte header arrangement into v0.1c.

## Counting from the actual seed

In A1, a binary carrier supplies **2** states; a product/comparison yields
**4** relation positions; the lower three coordinate bits yield **8**
relation/direction roots; fixing F, S and R yields **16** stems, each containing
eight coordinates distinguished by M/O/D. These counts describe different
constructions; the sixteen stems are not sixteen additional kernel relations.
The A1 product yields 128 coordinates and four phases, or 512 coordinate/phase
combinations. The move closure has 8 maps; its image has 768 coordinate pairs,
including 128 stays. A1 also supplies premises and builds/checks tables; do not
claim it derives every kernel law from nothing. See seed trace S1–S9 and the
specification rather than inferring authority from the diagram.

The next experiment should let a person navigate those relationships from a
single real selected coordinate, keeping the 2/4/8/16 constructions distinct.
Making every possible map visible at once would obscure the first entry.

## Archaeological evidence and limits

Clay accounting technologies were used across the ancient Near East, over
different places and periods; not every token is specifically Sumerian, and
shape alone does not establish one universal historical meaning.

- Late Uruk hollow clay envelopes could contain counters. Some exterior
  impressions correspond to the enclosed counters, making contents checkable;
  sealing helped reveal interference. The Institute for the Study of Ancient
  Cultures illustrates an actual broken envelope and discusses interpretation:
  [Visible Language exhibit](https://artsandculture.google.com/story/rwWhZTdobl0nLA).
- Denise Schmandt-Besserat interprets particular small/large cones, spheres and
  disks as grain measures, ovoids as oil, and other forms as animals or labor;
  she also discusses triangular forms as metal ingots. These are interpretations
  supported by her research, not an all-period universal codebook. See her
  [token account and illustrated Susa envelope](https://sites.utexas.edu/dsb/tokens/tokens/).
- A **cylinder seal** is not the same thing as a cylindrical counting token.
  Rolling an engraved seal onto clay produced an impression used for identity,
  ownership or other administrative purposes. See the Met's documented
  [Nippur cylinder seal](https://www.metmuseum.org/art/collection/search/325481).
  This can inspire an act of impression or authentication; Stream's SHA-256
  seal and authority checks do not become a historical cylinder seal.
- The sequence from counters to writing, and readings of individual shapes,
  remains a subject of interpretation. See the ISAC exhibit above and
  [Information Revolutions and Information Transitions](https://doi.org/10.1515/janeh-2024-0027)
  for modern discussion and competing archaeological references.

**Triangle and hierarchy:** this search did not establish a source for the
claim that solid or empty triangles universally represented hierarchy in a
particular Sumerian period. The cited token interpretation associates some
triangular forms with metal and tetrahedra with labor. An open triangle may be
an effective Stream design choice, but must not be presented as a confirmed
historical authority symbol without a dated artifact/source. If a specific
image, text, or citation is found, record its site, date, material and context.

## Reader direction

Treat the screen as a field that holds a real record, rather than a reproduction
of a museum chart. The raw ribbon, compact cell, relation family and local move
neighborhood are alternative readings of a selected log element. Where these
are interactive, provide text and keyboard equivalents, selection provenance,
and an obvious way back. Keep analytical Lenses as a named future capability,
not a claim of an implemented analysis.

A command composer should expose only branches supported by an explicit
grammar and live state, distinguish draft/preview from kernel acceptance and
append, and never imply that the 128 coordinates alone enumerate all valid
entries. Contexts, inheritance, compound facts, roles, phase, links, moves,
recorder authority, time and pack dependencies introduce additional branches.
Record unsupported paths visibly until they are implemented and verified.

## New illustrated reference: a compositional vocabulary

The owner supplied `sumer.html` on 2026-12-09; a copy is attached to this lab as
`artifacts/sumer.html`. It is an offline narrative with eleven illustrated
sections. Its diagrams are reconstructions, not photographs or scholarly sign
tracings. Its final shape-to-Stream table is explicitly a new proposal, not an
ancient dictionary. We have inspected the narrative, captions, diagrams' SVG
structure and links; a full visual review remains to be done. A headless
screenshot attempt failed in this environment.

The useful contribution is not simply a list of shapes. It presents **operations
on marks**: distinguish forms, vary their scale, mark their surfaces, repeat
and group them, place them inside or around a boundary, make impressions, and
compose a record. These are candidate visual operations; they must be bound to
actual Reader data before they claim to convey Stream semantics.

| Reference motif | Historical footing / limit | Candidate Reader experiment |
|---|---|---|
| Sphere, cone, disk, cylinder, ovoid, tetrahedron | Schmandt-Besserat reports six plain token families; specific readings are interpretations. Cylindrical counters and cylinder seals are different objects. | A small, restrained collection of distinct forms for navigation. Keep a text name and an accessible control for each; do not assign a historical meaning by analogy. |
| Size and denomination | The token account proposes size and shape could distinguish specific commodity measures. | Explore scale as a way to reveal hierarchy of attention, not to imply that a larger symbol is automatically a larger quantity. |
| Incision, dots, punctures | The source discusses markings on complex counters; their reading depends on form and context. | Layer a line, dot or notch onto a base mark to expose a selected bit or phase. Test overlap and recognizability at small sizes; preserve a textual representation. |
| Repetition and grouping | Tokens could be counted in one-to-one correspondence; some proposed token types represent aggregate quantities. | Arrange actual decoded facts or selected coordinates as repeatable marks. Keep identity and multiplicity distinct; a cluster must not invent an aggregate stored in the log. |
| Stringing / perforation | The cited account describes perforated tokens strung to a bulla. | Explore a fine thread connecting actual references, with source and target inspectable. A decorative thread must not imply a recorded link. |
| Envelope and surface impression | Some hollow envelopes bore impressions corresponding to counters inside. | A record boundary could open to reveal decoded contents while its exterior shows an explicitly derived summary of those same bytes. Differences or unavailable decoding remain visible. |
| Seal and rolling | Cylinder seals made impressions; the 2024 Kelley et al. study investigates relationships between some seal motifs and later signs. | Explore a restrained repeated impression during real sealing or verification; display the actual result separately. A clay seal image is never proof of authority or cryptographic validity. |
| Insertion / juxtaposition | The supplied archaic-sign diagrams are illustrative; exact historical sign readings require expert sources. | Compose an optional mark from a base and independently inspectable modifiers; use spacing and position to preserve each component. Do not encode invented Sumerian meanings. |
| Compartmented tablet | Louvre AO 8856 is a documented Late Uruk administrative tablet; its catalog identifies a summary on the reverse. | Test a compact record with discrete areas and a summary derived from those areas, without adding dashboard columns. |
| Repeated numeral shapes | Historical metrological signs depend on period, notation and system. | Show values with the actual selected unit and source, not bare glyphs whose context is invisible. Do not treat the reference's specific proto-cuneiform value table as verified by its later-period source. |

### Owner-supplied shape vocabulary: candidate mappings

The owner supplied this set as an interesting design vocabulary. These are
proposed Stream interface meanings, not established historical readings of
the pictured artifacts. Preserve them as candidates for prototype comparison:

| Form | Candidate Stream reading |
|---|---|
| Sphere | Entity |
| Cone | Quantity |
| Disk | Collection |
| Tetrahedron | Expenditure of effort |
| Cylinder | Individual count |
| Triangle | Classification or attribute |
| Ring | Relationship |
| Enclosure | Context |
| Incision | Qualification or changed state |
| Seal | Verified record |

The set mixes identity, value, grouping, relation, context, change and
verification. Cone/quantity and cylinder/count should remain separately
testable; the marks must not collapse their distinction. A seal must be tied
to an actual named verification result and must not imply authorship or
authority. An enclosure can suggest context, but a displayed place still
requires an explicit location relationship in the log. Other readings need a
legend, data basis and accessible text before they become a product promise.

The newly supplied `download.svg` diagrams a progression from
physical tokens through a sealed bulla and numerical tablet to proto-cuneiform;
its last example places marks in four compartments. Test a four-quadrant
tablet as a compact composition of a few independent cues, with optional or
empty quadrants and expandable detail. Do not assume that the four positions
have fixed meanings or that the SVG is itself archaeological evidence.
`HZGWo9jX0AAwjld.jpeg` is a Greek-letter infographic that pairs
letters with scientific examples. It may seed a later Lens vocabulary study,
but those associations do not specify Stream Lens architecture or semantics.
Keep the quadrant/shape study and Greek/Lens study separate.

### Productive tensions for Essence

1. **Object and impression:** one actual decoded fact can be inspected as a
   compact mark, expanded fields, and underlying bytes. These are views of the
   same evidence, not separate records.
2. **Boundary and interior:** a sealed segment can be presented as an enclosing
   contour, with the segment's real entry boundaries revealed on demand.
   Verification status must come from the existing decoder or verifier.
3. **Difference and repetition:** a family resemblance may help show common
   structure, while a notch, position or fill could distinguish one bit. A visual
   variable needs an explicit legend, non-color equivalent and versioned mapping
   before it can be read as data.
4. **Hand and instrument:** progressive choices can feel like placing marks,
   while the kernel remains the source of acceptance, refusals and effects.
   A coordinate sketch is not an accepted fact or a complete entry.
5. **Compact and legible:** the reference's airy field, fine outlines, sparse
   labels and clay-like restraint suggest a visual mood. At small sizes, shape
   discrimination, contrast, font coverage and keyboard access take priority.
6. **Context and meaning:** the same mark can carry different associations in
   different systems. Stream must identify its own mapping and source rather
   than presenting a historical association as an intrinsic meaning.

### Next design tests

- Prototype a **single real GENESIS fact** as a compact mark and an expandable
  impression, both tied to its decoded data. Test whether a new user can move
  between mark, fields and raw bytes without losing their place.
- Prototype a **coordinate family** as one base with independent modifiers for
  F/S/M/O and the relation/direction choices. Compare this with the actual
  binary, decimal and Braille presentations. Verify the 128 coordinate mapping;
  choose no permanent visual semantics yet.
- Prototype a **sealed segment boundary** around actual entries, with a derived
  outside summary and independently reported verification result. Include a
  refused entry and unavailable verification in the study.
- Prototype a **branching composer** which reveals roles, value forms and live
  identities only when the wire grammar and current log support them. Preview
  actual encoded bytes and kernel verdict before any write. Preserve unsupported
  paths as visible gaps, rather than implying total grammar coverage.
- Compare Unicode alone with small inline SVG overlays at normal, zoomed and
  narrow sizes. Check fonts, screen readers, reduced motion and the ability to
  distinguish empty, filled, incised and overlapping forms without color.

Evidence checked on 2026-12-09: [Schmandt-Besserat's illustrated token
account](https://sites.utexas.edu/dsb/tokens/tokens/), [Louvre AO 8856
catalog](https://collections.louvre.fr/en/ark:/53355/cl010120676), and [Kelley,
Cartolano and Ferrara on seals and signs](https://doi.org/10.15184/aqy.2024.165).
The reference's linked [Proust paper](https://cdli.earth/articles/cdlj/2009-1)
primarily concerns Old Babylonian school tablets, so its citation is insufficient
by itself for the exact Late Uruk N14 values asserted in the supplied page. The
Oxford dissertation link was inaccessible during this check; the page's precise
percentage claim was not verified. The reference also gives triangles a range of
interpretations; no source checked here establishes a universal solid/empty
triangle convention for hierarchy.

## Reader reset: the owner's reference collection

The owner's `images-ref/` collection in the primary Stream checkout was
inventoried on 2026-12-09. It includes the nucleus, 128-act table, seven-cube,
transit and monoid diagrams; log-as-ribbon and log-as-cloth diagrams; the A1
seed sheets; v0.1b symbol-layer and line-type specimens; three GIFs and video
and PDF material. Twenty-two distinct PNGs were viewed as contact sheets; the
first, middle and last frames of the three GIFs were examined. This was not a
full frame-by-frame or PDF/video audit.

The A1 sheets and CLI's NASA theme offer a coherent plain-text direction: quiet
light ground, compact monospace, limited navy and red, fine rules, dense aligned
information, and small geometric figures. The supplied symbol-layer specimen
shows ten entries in aligned, compact lines, with independently meaningful
header, body, actor, links and verdict. It is a v0.1b study, not a v0.1c byte
specification. In particular, its two Braille header cells must not be copied
as a v0.1c encoding. It explicitly treats names as profile-dependent and
symbols as linked to bits and fields. The seven proposals it identifies as
accepted pertain to that earlier work; the rest remains proposed.

The new Reader experiment applies the information-design principles to actual
v0.1c decoded records: plain text, named F/S/M/O/R/D slots, and a U+2800 +
coordinate portrait. The latter is a display of one seven-bit coordinate, not
the entire encoded header, fact, or byte stream. A faint placeholder locates
the blank coordinate in the interface; it is not an additional encoded mark.
A selected entry or field opens decoded details in a side panel. Current
compactness intentionally abbreviates what is shown; the panel provides the
full decoded object and the GENESIS details and hashes where applicable.

The user's priority is a nearly blank canvas, a single compact log line, a
small log selector and presentation control, and a filter/search line as the
future point of access to views and Lenses. Those future capabilities remain
open design work, not features implied by the present search field.
