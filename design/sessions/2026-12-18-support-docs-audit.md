# Support-docs audit — Codex index report confirmed, 2026-12-18

Baseline main `c0ea5e2` (PR #145). Codex is right, and it is wider than the
version index: spec landings PR #139–#145 updated spec + reference pack, but
not the registers/indexes around them. No push made; fixes staged in
`staged/` mirroring repo paths.

## Stale on main (exact)
1. `spec/versions/index.json` — default `v0.1b`; entries only v0a, v0.1b,
   v0.1c, v0.1c2. Missing files on disk: v0.1d-alpha/beta-one/beta-two
   (+companions), gen-spec-1, gen-spec-2. Website Spec page builds from this.
2. `design/stream.json` — design index `current: v0a`, only version v0a.
3. `design/inventory.json` — gen-spec-2 sha `db4640db…` (825-line
   pre-adoption), status unreviewed; actual `f28e9922…`, 1,596 lines.
4. `design/kernel-explorations/notes/adoption-gates-scorecard.md` —
   2026-12-17, "Owner adoption: not yet. Gen-spec-2 is proposal."
5. `spec/decisions/decisions.csv` — ends d-113 (2026-12-14); Q1–Q57, F1–F6,
   G1–G3, adoption, secondary amendment have no d-rows.
6. `design/synthesis/statements.csv` — 322 rows, ends STMT-428;
   STMT-429..437 still only append-ready in design/sessions/; secondary32
   8 statements still ID-owed.
7. `design/registers/findings.csv` — ends FND-160; FND-159/160 still open
   though O break declared/implemented; no index-drift finding.
8. `README.md` root — "from v0a to the v0.1b draft"; no gen-spec-2.
   `design/README.md` — no gen-spec-2 mention.
9. Reference pack FREEZE.md/README.md — landed files still say "staged
   copy only / no push / not yet replaced"; FREEZE evidence says kernel
   176 tests (180 after secondary32). Pack spec/ still carries both
   gen-spec-2.md and gen-spec-2-frozen-candidate.md (deletion pending).
10. `spec/versions/proposals.csv` — Dec 1 p-rows only; adoption not recorded
    (left as-is: promotion queue, owner rows; noted, not staged).

## Staged fixes (staged/, repo-path mirror)
- index.json: +v0.1d-alpha/beta-one/beta-two (draft, companions related),
  +gen-spec-1 (draft), +gen-spec-2 (adopted, supersedes gen-spec-1,
  pack/FREEZE related); default → gen-spec-2.
- design/stream.json: current → gen-spec-2 + version entry (owner check
  schema/sections at landing).
- inventory.json: gen-spec-2 sha corrected (regenerate whole file with
  design/tools/stream-inventory.py at landing; do not hand-maintain).
- scorecard: dated 2026-12-18 addendum, adoption done, waivers named.
- decisions.csv: d-114 adoption, d-115 secondary (proposed IDs).
- findings.csv: FND-161 index drift (proposed ID).
- statements.csv: STMT-429..437 appended from sessions append file;
  secondary32 statements still need IDs — not invented here.
- FREEZE/README pack wording landed PR #144/#145; kernel 180.
- root README gen-spec-2 line.

## Consistency check
`check_consistency.py <repo> [staged_overlay]` — authoritative spec+FREEZE
vs index/inventory/stream.json/scorecard/decisions/findings/statements/
README. On main: **11 failures**. With staged overlay: **ALL CONSISTENT**.
Run it at every spec landing; add to folder-standard routine.

## Landing checklist (Morgen watching)
Push staged/ paths one PR; regenerate inventory + pack MANIFEST; delete
pack gen-spec-2-frozen-candidate.md or keep as pre-amendment record
(owner call); assign secondary statement IDs; sync website
(`scripts/babb-home sync stream` per spec/versions/README).
