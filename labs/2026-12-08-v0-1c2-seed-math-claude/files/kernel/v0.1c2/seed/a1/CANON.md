# A1 canonical tables

The seed hash is the SHA-256 of these bytes. `seed.py`, `seed.c` and `seed.asm` must produce
them exactly.

Each table is: tag (1 byte), count (2 bytes, big-endian), entry width (1 byte), then `count`
entries of `width` bytes. The bytes end with a single 0.

| Tag | Table | Entry |
|---|---|---|
| 1 | Carrier | state |
| 2 | Crossing | x, X(x) |
| 3 | Calling | a, b, call(a, b) |
| 4 | Equality | a, b, eq(a, b) |
| 5 | Relation test | d, r, q(d, r) |
| 6 | Relations | index, d, q (ordered by crossed q, then d) |
| 7 | Change | before, after, change, direction (2 = none) |
| 8 | One-bit functions | function id, x, f(x); id = f(0)·2 + f(1) in product order |
| 9 | Axes | axis, width, weight (axes F S M O R D) |
| 10 | Phases | index, opens, closes |
| 11 | Positions | c, F, S, M, O, R, D |
| 12 | Entry types | count only (512), width 0 |
| 13 | Moves | c, mu(c), nu(c), sigma(c) |
| 14 | Monoid | i, j, k where element i then element j is element k (elements in breadth-first order from the identity, generators mu, nu, sigma) |
| 15 | Continuations | from, to (every pair reached by some element, ascending) |
| 16 | Roots | id, R, D, member count |
| 17 | Stems | id, then its 8 members ascending (stems ordered by smallest member) |
| 18 | Relation laws | relation index, 1 when its law held |

Total: 3,517 bytes. Seed hash: `0698d3dbb07386f4149b9fc7cf2198180d0a8caf4a756b9301e2f8924650e268`.
