# Glyph, icon and symbol routine (draft)

Standing: draft routine, owner Morgen Peers, 2026-12-19. Originates in
Stream tablet/design-language work; applies across Babb products
(Stream, Bonjour, Assemble, Genero, babb-home, future surfaces).
Nothing here adopts a glyph set; adoption is an owner decision per set.

## Principle

One glyph, one meaning. Shape family equals category. A glyph that
needs context to disambiguate is a defect, recorded as a finding, not
explained away. Decoration is texture, never a glyph.

## Registry

Every glyph/icon/symbol in any Babb product has one registry row:
id, name, meaning (one sentence), category/shape family, standing
(proposed / working / adopted / reserved / retired), origin product,
variants (file paths + hashes), specimen renderings, licence and
provenance, accessibility label, small-size/rotation/one-colour test
result, supersedes/superseded-by, owner decision reference.

Registry is the authority for identity; product code renders from it
or cites row ids. Hand-assigned demo ids are marked demo and never
ship as registry ids.

## Development loop

1. Propose: new glyph or variant enters as proposed with meaning,
   category, and the earlier principle that necessitates it.
2. Specimen: generated specimen page renders every registered glyph
   from the registry itself (never hand-maintained), at multiple
   sizes, rotations, one-colour, and in dense rows.
3. Examples: each glyph shown in real acts/boards/interfaces, not
   only isolated; examples accumulate, dated, with standing labels.
4. Variants: variants are rows linked to the parent glyph, with
   difference stated; silent drift between products is a defect.
5. Tests: registry uniqueness, one-meaning check, every glyph draws
   validly, specimen completeness, payload round-trip where machine
   readable, contrast/small-size checks.
6. Adoption gate: owner decision adopting a named set/version;
   reserved glyphs stay unrendered in product surfaces until adopted;
   retirement keeps the row, marked retired, never deleted.
7. Cross-product sweep: on adoption or change, sweep every product
   surface using the set (app, CLI, site, print, scan) in one pass,
   like a spec landing; stale surfaces are findings.

## Tracking

Examples, variants, specimens, and decisions accumulate in the
registry + lab folders; no per-example spec/code adjustment.
Accumulation batches go to the owner for adoption, mirroring fuse
studies. Licence-unknown third-party material is research reference
only, excluded from product specimens, marked in its row.

## Current seed

Stream tablet glyph vocabulary v2 (labs/tablet-design-languages):
relations enclosed signs, quantities tokens, phases temporal marks,
identity leaf with role orientation, machine square/pit marks;
reserved broken-ring (typed absence), hollow crescent (pending),
dashed ring (explicit-open) undecided. Camera scanner parked as issue.
