# Labs

These are prototypes. They are not the Rust kernel, not Loom, and
not frozen. They demonstrate ideas; they do not prove them at scale.

Open any HTML file in a browser and it runs as-is — single
self-contained file, no server, no build step, no image files.

- `stream-bitpack-header-lab.html` — v0.1 encoder/decoder and
  filter test (2,000 random round-trips, single-char corruption
  rejected).
- `stream-views-time-slider-demo.html` — Views time slider over a
  44-entry workshop log; three personal lenses over the same file.
- `stream-caps-header-lab.html` — paired-alphabet caps lab:
  31 pairs differing only by ASCII bit 5; the four caps meanings
  (diff, shadow header, presence, provenance) genuinely working.
- `stream-grammar-header-lab.html` — G1 parser grammar lab:
  `#`-marked header, delta run chosen by a mode switch
  (digit = decimal, `z` = base-36, `t` = factored 1d1h1m1s).
- `v0.2-exploration.md` — the two v0.2 candidates (caps vs parser
  grammar) recorded together, with trade-offs and everything still
  undecided. No v0.2 direction has been chosen.

The adopted spec docs live next door, in `../compact-header/` —
Draft v0.1 and its test vectors. Everything in this folder is
exploration.
