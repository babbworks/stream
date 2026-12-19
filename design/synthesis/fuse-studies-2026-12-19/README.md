# Fuse studies 2026-12-19 — accumulated evidence (issue #178)

Manner (owner direction): fuse studies accumulate evidence, vectors and
findings in ledgers and labs; no spec or code adjustment per step;
adoption only in an owner-tapped batch, declared break if behaviour
changes. Nothing in this folder adopts anything. Gen-spec-2 §14 standing:
12 fuse-approved at stated layers, C006 candidate, C040 parked;
implementation/tests pending, fuse approval is not adoption.

Read order:
1. `FUSE-EVIDENCE-AND-ORDER-2026-12-19.md` — evidence vs owed for all 14,
   3-batch order, Batch 1 derived views (C007/C011/C012/C017/C030).
2. `BATCH2-FINDINGS-2026-12-19.md` (+ readable overview) — C010/C014/
   C044/C037 + C006 census; two gaps recorded (benign race, defer).
3. `BATCH3-FINDINGS-2026-12-19.md` — C016 audit passes, C024 estimate
   leak paths, C029 three named global questions.
4. `fuse-study-ledger.csv` — one row per concept, evidence per batch.
5. `batch*-probe.py` + `batch*-probe-results.json.txt` — lab models,
   not kernel; assertions pass. Batch 3 probe reads
   `spec/versions/gen-spec-2.md` in repo layout.

Open owner decisions surfaced, not taken: C010 benign-race framing;
C006 adopt general clause or close as absorbed; C017 counts usefulness;
C030 naming-only vs trace diagram. C040 parked untouched.
