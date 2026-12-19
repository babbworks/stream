# Tablet and design languages (lab)

Standing: exploration/proposal only, nothing adopted as Stream law.
Owner Morgen Peers directed retain 2026-12-19; this lab landing is
retention, so the work survives VM replacement. Glyph v2 adoption,
reserved glyphs, camera scanner (parked as issue), registry IDs, and
board-declared preferred views remain open owner decisions.
Glyph/icon/symbol development across Babb products follows
docs/GLYPH-ROUTINE.md (draft).

# Stream tablet generator — hybrid clay/scan

Experiment / proposal only (2026-12-19, Morgen's direction: "build the hybrid
generator properly"). Nothing here is adopted Stream law; the glyph vocabulary
and payload layout are proposals to react to.

One compartment topology, three renderings of the same act:

- **clay** — dense proto-cuneiform-style surface for interfaces. Irregular
  rulings, seeded jitter. The seed is a hash of the act, so the same act
  always renders identically: the tablet is a fingerprint.
- **hybrid** — the clay surface with its skeleton showing: dashed lattice,
  corner fiducials, field labels, identity pits under each leaf sign, and the
  machine pit-field in the seal compartment.
- **scan** — snapped, high-contrast, quiet-zoned form for print/camera.

Compartments carry fields: `s` left, header top-centre, `k` and `m`
bottom-centre, `o` right-top, seal/pit-field right-bottom.

## Glyph vocabulary v2 (proposed, refined 2026-12-19)

v1 overloaded four glyphs (disk = 100/instant, bowl = 1000/end/seal,
ring = in/sample/fiducial/zero, cup = 1/begin). v2 rules:

1. **One glyph, one meaning**, everywhere on the tablet.
2. **Shape family = category:** relations are enclosed signs, quantities are
   tokens, phases are temporal marks, identity is the leaf, machine marks
   are square/pit forms.
3. **Silhouettes survive** small size, slight rotation, one-colour print.
   No meaning rests on hatch count, size alone, or colour.
4. **Decoration is texture, never a glyph.** Density must not invent signs.

| family | glyph | meaning |
|---|---|---|
| relation | ring / cross-disk / tetra / wedge | in / is / may / to |
| phase | eye / gate-open / gate-close / diamond | sample / begin / end / instant |
| quantity | cup / crescent / disk / bowl / zero-cup | 1 / 10 / 100 / 1000 / typed zero |
| identity | leaf (orientation = role: s upright, o inverted, k sideways) | a named thing |
| identity | tag | canonical unit of the kind |
| authority | sealstamp | authority cited for this act |
| header | chevron | direction D |
| header | axis squares | F S M O bits (filled = 1) |
| header | stratum bar | enacted solid / reported half / projected dashed |
| machine | square fiducial / pit | orientation corner / one bit |
| reserved | broken-ring / pending / open-mark | typed absence / pending situation / explicit-open (drawn, not yet rendered) |

The registry in `tablet.py` (`GLYPHS`) is the single source; `specimen.html`
is generated from it, with each glyph's nearest confusion named. Relation
glyphs follow the earlier STREAM in Clay proposal.

## Machine payload v1 (pit-field, seal compartment)

```
version 4 | c 7 | phase 2 | stratum 2 | s_id 16 | o_id 16 | k_id 16 |
m 16 | grant_id 12                                   = 91 bits
+ CRC-16/CCITT                                       = 107 bits
+ 1 pad bit = 108 bits = 27 nibbles
each nibble Hamming(7,4), bits interleaved           = 189 pits
+ 7 sync pits (1010101)                              = 196 = 14×14 grid
```

- **Identity is by 16-bit registry ID.** Names are display only. A scanner
  recovers IDs and resolves them against a register. (Hash-prefix IDs would
  fit the field but collide; registry IDs are the honest design.)
- **Error handling:** Hamming(7,4) corrects any single flipped pit per block;
  interleaving spreads burst damage across blocks (tested: 12 neighbouring
  flipped pits all correct). CRC-16 verifies the whole payload; damage beyond
  correction **refuses**, never guesses.
- **Orientation:** three ringed corner fiducials; the missing fourth corner
  says which way is up. Sync pits confirm sampling alignment.
- Phase codes follow gen-spec-2 §2.2 (sample 0, end 1, begin 2, instant 3).

## Use

```sh
python3 tablet.py demo --dir .                 # demo.html + 9 example SVGs
python3 tablet.py render --verb DISBURSE --m 24 --mode hybrid -o out.svg
python3 tablet.py render --verb PAY --c 111 --m 1250 --mode scan -o pay.svg
python3 tablet.py encode --example 0           # print the 196-pit field
python3 tablet.py decode 0101...               # decode a sampled pit field
python3 -m unittest -v                         # 29 tests
```

Library use: `from tablet import Act, render, encode_pits, decode_pits`.

## What is proven, and what is not

Proven by tests: payload round-trip (examples + 200 random acts), every
single-pit flip corrected, burst damage corrected via interleaving,
double-flip-in-one-block refused by CRC, bad sync refused, deterministic
rendering, valid SVG in all modes, typed-zero measure rendered.

Not done — the honest boundary:

1. **Camera capture.** `decode_pits()` takes a sampled 14×14 grid. Fiducial
   detection, perspective correction and pit sampling from a photo are a
   separate layer (OpenCV-shaped), not implemented here.
2. **Registry.** IDs are assigned by hand in the examples. A real register
   (who mints s/o/k IDs, how they resolve offline) is undesigned.
3. **Payload scope.** v1 carries coordinate/phase/stratum/roles/measure/grant.
   It does not carry citations, digests, horizons, typed absence, or data
   payloads — a v2 would need a bigger pit-field or a digest-reference mode
   (scan resolves to the log entry instead of containing it).
4. **Print discipline.** Minimum physical size, quiet-zone width and pit
   contrast under real printers/cameras are untested. The scan form follows
   QR discipline by analogy, not by measurement.
5. **Glyph legibility.** Whether humans actually learn to read compartments
   and counts at a glance is untested with anyone but us.

## Files

- `tablet.py` — generator library + CLI (stdlib only)
- `boards.py` / `boards.html` — board nature/scope views (tablet card, kudurru, bronze ding, Maya stela, Palermo annals, Roman terminus, codex place glyph, Unicode clay, monoid path, Reader purpose-tree)
- `ancient.py` / `ancient.html` — alternate tablet views in ancient material cultures (Linear B, Egyptian ostracon, Maya codex, oracle bone, quipu, split tally, wax tablet, Codex Mendoza, Unicode clay)
- `switcher.py` / `switcher.html` — switchable demo: 7-act log × 15 design-language tabs, data precomputed from views.py
- `views.py` / `views.html` — alternate views of one act in Stream's earlier design languages (Unicode clay, Braille, bitpack, coordinate, verb row, statement, pulse, shape glyph, books)
- `DESIGN-LANGUAGES.md` — retained inventory of Stream design languages, their status, and how they compose
- `test_tablet.py` — 29 tests
- `demo.html` — generated demo fragment (3 acts × 3 modes); `specimen.html` — glyph vocabulary v2 specimen, generated from the registry
- `examples/` — 9 generated SVGs
