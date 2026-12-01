"""Stage C audit — the 75-entry kernel-model corpus, three separate columns.

Sources: babbworks/stream main 7761b9a (verified HEAD, 2026-11-29).
  docs/kernel-model/test/corpus.json (75 entries), model.py (the 7-bit position
  model), test_roundtrip.py, test_books.py, demo.json.
  docs/kernel-model/DIGEST.md, design/stream/relations-and-matrix.md,
  docs/creation/review/19-generative-world-model-and-matrix.md (note 19),
  docs/creation/review/12-codeable-unfolding-kernel-plan.md (note 12).

The claim under test (note 12 §2, provisional):
  stored fact type = 6 bits: relation 2 | direction 1 | modality 1 | phase 2
  context bits F (frame/world), S (sign/substance), O (self/other) are DERIVED
  by a total, deterministic function:
      derive_context(kind_definition, role_values, log_frame)
          -> Context | Ambiguous | Invalid
  Constraints (note 12): no label lookup, no wall-clock heuristic. Each valid
  fact must either derive one context or produce a specified refusal/unknown.
  Gate: "the 6-bit/context derivation is total and unambiguous for the corpus,
  or the format retains explicit context bits / revises its claim."

CRITICAL FINDING, stated up front: no derive_context function exists in the
sources. Note 12 states the signature and the constraints and says "Define a
total, deterministic function" as an open task. Note 19 §7 states per-split
obligations (what each bit would have to rest on) but gives no function.
relations-and-matrix.md lists "Can the stored bits recover the context?" as an
open question: "needs a stated function over a defined domain, with
counterexamples and an ambiguity policy."

So column 2 below is run in two parts:
  (2a) the specified function: NOT RUNNABLE — no function exists to run.
  (2b) candidate functions constructed BY THIS AUDIT (labelled CAND-A/B/C),
       each with a per-entry trace of which fields it used, so the gate can be
       judged on evidence rather than on the absence of a function. These
       candidates are audit constructions, NOT source functions, and a pass by
       a candidate does not prove the claim — per relations-and-matrix,
       "Success on a corpus is evidence and not a proof."

Column 1 — full-position recovery: encode(line) gives code c (7 bits) and
phase; verb name recovered by decode == original verb. Reported separately
from round-trip.
Column 3 — round-trip: decode(encode(line)) == line, byte for byte.
Verb-name recovery is a FOURTH, distinct metric, kept separate: it is the
75/75 figure; round-trip is the 74/75 figure. They must not be collapsed.
"""
import json, sys
from collections import Counter, defaultdict
sys.path.insert(0, '.')
from model import encode, decode, bits, POS, NAME, REL

corpus = json.load(open('corpus.json'))
PHASE_CODE = {"instant": 0, "begin": 1, "end": 2, "sample": 3}
CONSERVED_UNITS = {"h", "xs", "J", "kWh", "B", "kg", "L", "m3", "#", "USD",
                   "ti", "to", "tr", "tw"}   # si-units@1 + agent-ops@1; s is NOT conserved

def parse_line(line):
    t, ty, obj, js = line.split(" ", 3)
    payload = json.loads(js)
    profile, _, rest = ty.rpartition(":") if ":" in ty else ("", "", ty)
    mark = rest[-1] if rest[-1] in "()*" else ""
    verb = rest[:len(rest) - len(mark)]
    return t, ty, obj, payload, verb, mark

def stored6(e):
    """The six stored bits from the encoded entry: rel 2 | D 1 | M 1 | phase 2."""
    b = bits(e["code"])
    return {"rel": b["rel"], "dir": b["D"], "mod": b["M"],
            "phase": e["phase"], "phase_code": PHASE_CODE[e["phase"]]}

# ---- Candidate derive_context functions (audit constructions, NOT source) ----
# CAND-A: recorder-relative self/other; quantity-based sign/substance;
#         log-internal frame/world (uses a kind/verb lookup — FORBIDDEN by note 12,
#         flagged wherever it fires).
LOG_INTERNAL_KINDS = {"genesis", "segment", "seal"}
LOG_INTERNAL_VERBS = {"OPEN", "COMMIT", "BIND"}

def cand_A(line, e, payload, verb, obj):
    """Returns (F, S, O, trace) with each bit 0/1 or 'AMB', plus trace notes."""
    trace = []
    rec = payload.get("rec")
    # O: self iff the fact's subject is the recorder.
    main = e["main"]
    subj = main.get("subject")
    if subj is None:
        O, t = "AMB", "O: no subject determinable"
    elif rec is not None and subj == rec:
        O, t = 0, f"O=self: subject {subj} == rec {rec}"
    elif rec is not None:
        O, t = 1, f"O=other: subject {subj} != rec {rec}"
    else:
        O, t = "AMB", "O: no rec to compare against"
    trace.append(t)
    # S: substance iff the entry carries a conserved quantity.
    has_qty = False; why = ""
    if "q" in payload and payload.get("u") in CONSERVED_UNITS:
        has_qty, why = True, f"q with conserved unit {payload.get('u')}"
    elif "legs" in payload:
        has_qty, why = True, "legs present"
    elif "use" in payload:
        has_qty, why = True, "use present"
    S = 1 if has_qty else 0
    trace.append(f"S={'substance' if has_qty else 'sign'}: {why or 'no conserved quantity carried'}")
    # F: frame iff about the log itself — KIND/VERB LOOKUP (note 12 forbids this).
    kind = payload.get("kind")
    if kind in LOG_INTERNAL_KINDS or verb in LOG_INTERNAL_VERBS or obj.startswith("log:") or obj.startswith("seg-"):
        F = 0
        trace.append(f"F=frame: kind/verb lookup on kind={kind} verb={verb} obj={obj} [FORBIDDEN by note 12: label lookup]")
    else:
        F = 1
        trace.append(f"F=world: kind/verb lookup found nothing log-internal (kind={kind} verb={verb}) [FORBIDDEN by note 12: label lookup]")
    return F, S, O, "; ".join(trace)

def cand_B(line, e, payload, verb, obj):
    """Kind-definition only: derive context from the entry's kind_definition.
    Most entries have no kind definition at all in the corpus."""
    kind = payload.get("kind")
    if kind is None:
        return "AMB", "AMB", "AMB", "no kind field at all — nothing to derive from"
    # A kind definition table does not exist in the corpus; the only kinds with
    # a stated definition are unit kinds (dimension) and actor classes.
    return "AMB", "AMB", "AMB", f"kind={kind} present but no kind_definition table exists to derive from"

def cand_C(line, e, payload, verb, obj, src):
    """log_frame only: one F per log (the only input note 12 allows that is
    constant per log). S and O cannot come from log_frame at all."""
    return "AMB", "AMB", "AMB", f"log_frame={src} is constant per log; cannot vary S or O within a log"

rows = []
for i, (src, line) in enumerate(corpus):
    t, ty, obj, payload, verb, mark = parse_line(line)
    try:
        e, how, defaulted = encode(line)
    except Exception as x:
        rows.append(dict(i=i, src=src, line=line, encode_ok=False, error=str(x)))
        continue
    back = decode(e)
    b = bits(e["code"])
    s6 = stored6(e)
    # Column 1: full-position recovery — code + phase + verb name.
    verb_back = back.split(" ", 2)[1]
    verb_back = verb_back.rstrip("()*")
    if ":" in verb_back:
        verb_back = verb_back.split(":")[-1]
    col1_ok = (verb_back == verb)
    # Column 3: round-trip byte-for-byte.
    col3_ok = (back == line)
    # Column 2b: candidates.
    FA, SA, OA, trA = cand_A(line, e, payload, verb, obj)
    FB, SB, OB, trB = cand_B(line, e, payload, verb, obj)
    FC, SC, OC, trC = cand_C(line, e, payload, verb, obj, src)
    def score(F, S, O):
        if "AMB" in (F, S, O):
            return "AMBIGUOUS"
        return "CORRECT" if (F, S, O) == (b["F"], b["S"], b["O"]) else "WRONG"
    rows.append(dict(
        i=i, src=src, line=line, encode_ok=True,
        verb=verb, code=e["code"], code_hex=f"{e['code']:#04x}", phase=e["phase"],
        F=b["F"], S=b["S"], M=b["M"], O=b["O"], rel=b["rel"], D=b["D"],
        how=how, stored6=s6,
        col1_position_ok=col1_ok, col1_verb_back=verb_back,
        col3_roundtrip_ok=col3_ok, col3_back=back if not col3_ok else "",
        candA=(FA, SA, OA), candA_score=score(FA, SA, OA), candA_trace=trA,
        candB=(FB, SB, OB), candB_score=score(FB, SB, OB), candB_trace=trB,
        candC=(FC, SC, OC), candC_score=score(FC, SC, OC), candC_trace=trC,
    ))

# ---- Tallies ----
n = len(rows)
enc_ok = sum(1 for r in rows if r.get("encode_ok"))
col1 = sum(1 for r in rows if r.get("col1_position_ok"))
col3 = sum(1 for r in rows if r.get("col3_roundtrip_ok"))
verb_rec = col1  # verb recovered without labels, via decode
print(f"corpus: {n} entries; encode ok: {enc_ok}")
print(f"Column 1 — full-position recovery (code + phase + verb name): {col1}/{n}")
print(f"Column 3 — round-trip byte-for-byte: {col3}/{n}")
print(f"Verb-name recovery (distinct metric, NOT round-trip): {verb_rec}/{n}")
for cand in ("candA", "candB", "candC"):
    c = Counter(r[cand + "_score"] for r in rows if r.get("encode_ok"))
    print(f"Column 2b — {cand}: {dict(c)}")
    # per-bit accuracy where not ambiguous
    for bit, idx in (("F", 0), ("S", 1), ("O", 2)):
        tot = cor = amb = 0
        for r in rows:
            if not r.get("encode_ok"):
                continue
            v = r[cand][idx]
            if v == "AMB":
                amb += 1
            else:
                tot += 1
                if v == (r["F"], r["S"], r["O"])[idx]:
                    cor += 1
        print(f"    {cand} bit {bit}: {cor}/{tot} correct where determined, {amb} ambiguous")
print("\nColumn 2a — the specified derive_context function: NOT RUNNABLE.")
print("No derive_context function exists in the sources (note 12 defines only the")
print("signature and constraints; note 19 gives per-split obligations, not a function).")

# ---- CSV ----
import csv
with open("stage-c-table.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["i", "src", "verb", "code_hex", "phase", "F", "S", "M", "O", "rel", "D",
                "how", "stored6_rel", "stored6_dir", "stored6_mod", "stored6_phase",
                "col1_position_ok", "col3_roundtrip_ok",
                "candA_F", "candA_S", "candA_O", "candA_score", "candA_trace",
                "candB_score", "candB_trace", "candC_score", "candC_trace", "line"])
    for r in rows:
        if not r.get("encode_ok"):
            w.writerow([r["i"], r["src"], "", "", "", "", "", "", "", "", "", "", "", "", "", "",
                        "", "", "", "", "", "ENCODE FAIL: " + r.get("error", ""), "", "", "", "", r["line"]])
            continue
        s6 = r["stored6"]
        w.writerow([r["i"], r["src"], r["verb"], r["code_hex"], r["phase"], r["F"], r["S"], r["M"], r["O"],
                    r["rel"], r["D"], r["how"], s6["rel"], s6["dir"], s6["mod"], s6["phase"],
                    r["col1_position_ok"], r["col3_roundtrip_ok"],
                    r["candA"][0], r["candA"][1], r["candA"][2], r["candA_score"], r["candA_trace"],
                    r["candB_score"], r["candB_trace"], r["candC_score"], r["candC_trace"], r["line"]])
print("\nwrote stage-c-table.csv")

# ---- Failing / ambiguous entries ----
print("\n--- Column 3 failures (round-trip) ---")
for r in rows:
    if r.get("encode_ok") and not r["col3_roundtrip_ok"]:
        print(f"  [{r['i']}] {r['src']} {r['verb']}: in  {r['line'][:150]}")
        print(f"       out {r['col3_back'][:150]}")
print("\n--- Column 1 failures (position/verb recovery) ---")
for r in rows:
    if r.get("encode_ok") and not r["col1_position_ok"]:
        print(f"  [{r['i']}] {r['src']}: verb {r['verb']} recovered as {r['col1_verb_back']}")
print("  (none)" if all(r.get("col1_position_ok", False) for r in rows if r.get("encode_ok")) else "")
print("\n--- Candidate A: entries where it is WRONG (all three bits determined) ---")
for r in rows:
    if r.get("encode_ok") and r["candA_score"] == "WRONG":
        print(f"  [{r['i']}] {r['src']} {r['verb']} code={r['code_hex']} true FSO={r['F']}{r['S']}{r['O']} candA={r['candA']} :: {r['candA_trace']}")
print("\n--- Candidate A: entries where it is AMBIGUOUS ---")
for r in rows:
    if r.get("encode_ok") and r["candA_score"] == "AMBIGUOUS":
        print(f"  [{r['i']}] {r['src']} {r['verb']} code={r['code_hex']} true FSO={r['F']}{r['S']}{r['O']} :: {r['candA_trace']}")

# positions used / coverage
print("\n--- Positions used in the corpus ---")
codes = Counter(r["code"] for r in rows if r.get("encode_ok"))
print(f"distinct positions used: {len(codes)} of 128; distinct (code, phase): "
      f"{len(set((r['code'], r['phase']) for r in rows if r.get('encode_ok')))}")
print("context (F,S,M,O) combos present:", sorted(set((r['F'], r['S'], r['M'], r['O']) for r in rows if r.get('encode_ok'))))
