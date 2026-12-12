"""Legal(): an executable core of gen-spec legality, and its classification of the 52 vectors.

Standard library only. Run: python3 -I experiments/laws-first-generator/legal_core.py [--json]

What this is. Research guidance, never normative; a lab, not the kernel. gen-spec-1 examination 1
states legality as a total function of (board path, c, phase, state). This implements the clauses
that can be judged independently today, on a SINGLE board, and classifies every entry of the 52
v0.1c vectors as:
  same                         v0.1c and Legal() agree (accepted and legal, or refused for the same clause)
  same verdict, other clause   both refuse, for different clauses
  declared break               v0.1c accepts what Legal() refuses, and a register row declares it
  undeclared divergence        v0.1c and Legal() disagree and no register row declares it
  not modelled                 Legal() has no independent judgement (stated per reason)

Clauses implemented here (numbering follows examination 1):
  1 address computes       F, S, O derived from the state equal the stored bits
  2 roles present          alpha 5.3 signature table, all phases; reported facts carry src; amount >= 1
  3 phase sequence         the stage 1 chain automaton (alpha 8.2 and 8.3) against the cited item
  4 authority              in acts: BOTH the boundary and the member (owner choice 2026-12-12, OPEN);
                           every other relation: BORROWED from the v0.1c verdict, labelled as such
  5 stratum                a continuation must stay in its frame
  6 conservation           available balance for a posting (auth partition); one enacted place
Not modelled: amend, deference, bookkeeping, context entries, compound entries, wire and segment
refusals, link contracts (610, 611), anchors, policy. Boards beyond one are not modelled.

Assumptions (named): the pre-state at each entry is v0.1c's own, so only the first divergence in a
log is exact (later states are v0.1c's, not gen-spec's); an item's chain state is read from the
kernel's item kind, state and phase, which conflates pending instant and pending begin where v0.1c
does (FND-093), so some phase verdicts are conservative; clause 4 outside `in` is not judged.
"""
import collections
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "kernel/v0.1c/bridge"))
sys.path.insert(0, str(ROOT / "kernel/v0.1c/kernel"))
import phase_relation as pr  # noqa: E402
import declared_breaks as db  # noqa: E402
import v01b_bridge as b  # noqa: E402
import kernel01c as k01c  # noqa: E402

REL = ["in", "is", "may", "to"]
SIGNATURE = {"in": "so", "is": "so", "may": "sok", "to": "sokm"}      # required roles (alpha 5.3); is adds m when D=0
PRINCIPAL, BOUNDARY, KIND, PACK, BOOK, THING, UNIT, ITEM = range(8)

# clause -> register rows that declare a break at that clause (ids from declared_breaks.py)
DECLARED = {2: ["Absent roles"], 3: ["Phase/items"], 5: ["Frame fence"], 4: ["Authority for in acts"]}


def _reg(x):
    return x.get("reg") if isinstance(x, dict) else None


class View:
    """A read-only view of a v0.1c kernel's pre-state."""

    def __init__(self, k, pos):
        self.k, self.pos = k, pos

    def born_here(self, x):
        return isinstance(x, dict) and "id" in x and x["id"].startswith(f"{self.pos}.")

    def kind_of(self, x, default):
        return default if not isinstance(x, dict) or x.get("kind") is None else x["kind"]

    def cls_of_kind(self, kind):
        s = self.k.sym.get(kind)
        return s.cls if s else "record"

    def owner_is(self, who, x, actor, principal=False):
        if self.born_here(x):
            return who == (_reg(x) if principal else actor)       # a principal born here owns itself (v0.1c 13.3)
        s = self.k.sym.get(_reg(x))
        return s is not None and (s.owner == who or (isinstance(s.owner, tuple) and who in s.owner))

    def subject_class(self, rel, sl, fact):
        s = sl.get("s")
        if s is None:
            return None
        if self.born_here(s):
            if rel == "to":
                default = BOOK
            elif rel == "in":
                default = self.kind_of(sl.get("k"), None) if "k" in sl else (ITEM if "m" in sl else THING)
                default = ITEM if default is None and "m" in sl else (THING if default is None else default)
            elif rel == "may":
                default = PRINCIPAL
            else:
                default = THING
            return self.cls_of_kind(self.kind_of(s, default))
        sym = self.k.sym.get(_reg(s))
        return self.cls_of_kind(sym.kind) if sym else "record"


def chain_state(item):
    """Map a kernel item to a stage 1 chain state."""
    if item is None:
        return None
    if item.state in ("settled", "retired", "undone", "done"):
        return "T"                                       # terminal: only readings may cite it
    if item.kind == "pending":
        return "P" if item.phase == "instant" else "PB"
    if item.kind == "inprogress":
        return "B"
    if item.kind == "establishment":
        return "E"
    return "T"                                           # reading, context, retire, genesis: nothing to continue


def event_for(fact, view, cited):
    """The stage 1 event a candidate fact is, or None if not modelled."""
    c, phase = fact["c"], fact["phase"]
    M, D = c >> 4 & 1, c & 1
    links = fact.get("links", [])
    if any(l["kind"] == "retire" for l in links):
        return "rt" if phase == "instant" else "ILLEGAL:retire is instant only (alpha 8.3 rule 6)"
    if phase == "sample":
        return "s" if D == 0 else "ILLEGAL:a sample with D=1 is refused (alpha 8.3 rule 3)"
    if cited is None:
        if D == 1:
            return "ILLEGAL:undo cites nothing"
        return {("instant", 0): "i0", ("instant", 1): "i1", ("begin", 0): "b0", ("begin", 1): "b1"}.get((phase, M))
    if phase == "end":
        return "e0" if M == 0 else "e1"
    d = c ^ cited.c
    if d & 16 and d & 1:
        return "ILLEGAL:mu with sigma is refused: settle first, then undo (alpha 8.3 rule 7)"
    if d & 16:
        return "st"
    if d & 1 and D == 1:
        return "un"
    if d == 0:
        return "ILLEGAL:same-act citation of a live item"       # alpha 8.3 rule 4
    return None                                                   # other side (nu): not modelled


def legal(k, pos, entry):
    """Returns (verdict, clause, why): verdict in legal | illegal | unmodelled."""
    facts = entry["facts"]
    if len(facts) != 1:
        return "unmodelled", None, "compound entry"
    f = facts[0]
    x = f.get("extras", {})
    if "genesis" in x:
        return "unmodelled", None, "genesis"
    if "context" in x:
        return "unmodelled", None, "context entry"
    c, sl = f["c"], f["slots"]
    rel = REL[c >> 1 & 3]
    if rel == "is" and isinstance(sl.get("k"), dict) and sl["k"].get("reg") in (k01c.TIME, k01c.PACKPROP, k01c.PEER, k01c.ISSUER):
        return "unmodelled", None, "bookkeeping entry"
    if rel == "may" and x.get("adjust") and any(l["kind"] == "cites" for l in f.get("links", [])):
        return "unmodelled", None, "amendment"
    v = View(k, pos)
    F, S, M, O, D = c >> 6 & 1, c >> 5 & 1, c >> 4 & 1, c >> 3 & 1, c & 1
    phase = f["phase"]
    rec_x = x.get("rec") or f.get("rec_from_context")
    rec = _reg(rec_x)
    actor = _reg(x["for"]) if "for" in x else rec

    # clause 2: roles present
    need = SIGNATURE[rel] + ("m" if (rel == "is" and D == 0) else "")
    if "move" not in f:
        missing = [r for r in need if r not in sl]
        if missing:
            return "illegal", 2, f"role absent: {','.join(missing)}"
    if F == 1 and "src" not in x:
        return "illegal", 2, "reported fact without src"
    if rel == "to" and "m" in sl and isinstance(sl["m"], dict) and sl["m"].get("steps", 1) <= 0:
        return "illegal", 2, "quantity below 1"

    # clause 1: address computes
    if "s" in sl:
        dS = 1 if v.subject_class(rel, sl, f) == "resource" else 0
        dF = 1 if "src" in x else 0
        s = sl["s"]
        s_owner_actor = v.owner_is(actor, s, actor, principal=(rel == "may"))
        dO = 0 if s_owner_actor else 1
        if (dF, dS, dO) != (F, S, O):
            return "illegal", 1, f"stored F{F}S{S}O{O} but derived F{dF}S{dS}O{dO}"

    # clause 3 and 5: phase sequence and stratum against the cited item
    cited_pos = k01c.Kernel._cited(f)
    cited = k.items.get(cited_pos) if cited_pos is not None else None
    if cited_pos is not None and (cited is None or cited.kind == "genesis"):
        return "illegal", 3, "cites no such entry"
    if cited is not None and (cited.c >> 6 & 1) != F and not any(l["kind"] in ("records", "actuates", "realises") for l in f.get("links", [])):
        return "illegal", 5, "continuation crosses frames"
    if cited is not None and "move" not in f:
        for role in ("s", "o", "k"):
            if role in cited.slots and role in sl and _reg(sl[role]) != cited.slots[role]:
                return "illegal", 3, f"a continuation names the same {role} as what it cites"
    ev = event_for(f, v, cited)
    if ev == "st" and rel == "to" and cited is not None and "m" in cited.fact["slots"] \
            and sl.get("m") != cited.fact["slots"]["m"] and not (x.get("adjust") and x.get("reason")):
        return "illegal", 3, "a settlement posts the held amount unless it adjusts with a reason (alpha 8.3 rule 8)"
    if ev is None:
        return "unmodelled", None, "continuation shape not modelled (other side)"
    if ev.startswith("ILLEGAL:"):
        return "illegal", 3, ev[8:]
    state = chain_state(cited) if cited is not None else "N"
    if state == "N" and ev not in ("i0", "i1", "b0", "b1", "s"):
        return "illegal", 3, f"{ev} needs a cited item"
    if pr.step(state, ev) is None:
        return "illegal", 3, f"{ev} is not a move from chain state {state}"

    # clause 6: one enacted place and conservation (auth partition)
    part = "obs" if F else "auth"
    committed = not (M == 1 and cited is None)
    if rel == "in" and D == 0 and S == 1 and phase in ("instant", "end") and M == 0 and "s" in sl and "o" in sl:
        where = k.members[part].get(_reg(sl["s"]), {})
        if any(bd != _reg(sl["o"]) for bd in where):
            return "illegal", 6, "a resource is already in another place"
    if rel == "to" and part == "auth" and D == 0 and phase != "sample" and "m" in sl and "s" in sl and "k" in sl:
        q = sl["m"].get("steps") if isinstance(sl["m"], dict) else None
        if q is not None and q > 0:
            kf = (_reg(sl["s"]), _reg(sl["k"]))
            fresh = v.born_here(sl["s"])                       # a book born in this entry holds nothing
            avail = 0 if fresh else k.books["auth"].get(kf, 0) - k.reserved.get(kf, 0)
            if cited is not None and ev == "st" and "m" in cited.fact["slots"]:
                avail += cited.fact["slots"]["m"]["steps"]
            issuer = (v.kind_of(sl["s"], BOOK) == k01c.OUTSIDE) if fresh else k._is_issuer(_reg(sl["s"]), _reg(sl["k"]), {})
            if avail < q and not issuer:
                return "illegal", 6, "not enough available"

    if rel == "to" and part == "auth" and D == 1 and cited is not None and "m" in cited.fact["slots"] and "o" in cited.slots \
            and "k" in cited.slots:
        tq = cited.fact["slots"]["m"]["steps"]
        kt = (cited.slots["o"], cited.slots["k"])
        if k.books["auth"].get(kt, 0) < tq and not k._is_issuer(cited.slots["o"], cited.slots["k"], {}):
            return "illegal", 6, "reversing would take the book below zero"

    # clause 4: authority, in acts only (owner choice: both); others borrowed
    if rel == "in" and committed and D == 0 and "o" in sl and "s" in sl:
        k._under = None
        o, s = sl["o"], sl["s"]
        root = k._root(actor)
        boundary_ok = root or v.owner_is(actor, o, actor) or k._holds(actor, _reg(o), [c], None, {})[0] == "ok"
        member_ok = root or v.owner_is(actor, s, actor) or k._holds(actor, _reg(s), [c], None, {})[0] == "ok"
        if not (boundary_ok and member_ok):
            return "illegal", 4, f"in act needs both: boundary {'ok' if boundary_ok else 'NO'}, member {'ok' if member_ok else 'NO'}"
        return "legal", None, "in act: boundary and member both held"
    return "legal", None, "clauses 1,2,3,5,6 pass; authority borrowed from v0.1c"


def clause_of_refusal(code, reason):
    """Which Legal() clause a v0.1c refusal corresponds to, or None if outside the modelled set."""
    r = reason or ""
    if code in (500,):
        return 1
    if code in (501, 701, 710):
        return 2
    if code == 704 and "needs from" in r:
        return 2
    if code in (600, 602, 603):
        return 3
    if code == 601:
        return {3, 5} if "differ in bits" in r else 3          # a frame difference is one of the bits a continuation cannot change
    if code in (702, 703):
        return 6
    if code in (705, 706, 707, 709):
        return 4
    return None


def classify(rows_for_vector):
    out = []
    for r in rows_for_vector:
        verdict, clause, why = r["legal"]
        acc, code, reason = r["accepted"], r["code"], r["reason"]
        if verdict == "unmodelled":
            bucket = "not modelled"
        elif acc and verdict == "legal":
            bucket = "same"
        elif acc and verdict == "illegal":
            bucket = "declared break" if clause in DECLARED else "undeclared divergence"
        elif (not acc) and verdict == "illegal":
            cl = clause_of_refusal(code, reason)
            ok = (clause in cl) if isinstance(cl, set) else (cl == clause)
            bucket = "same" if ok else "same verdict, other clause"
        else:                                              # refused by v0.1c, legal here
            cl = clause_of_refusal(code, reason)
            cl = 3 if isinstance(cl, set) else cl
            bucket = "not modelled" if cl in (None, 4) else ("declared relaxation (area level)" if cl in DECLARED else "undeclared divergence")
            if cl == 4:
                why = f"{why}; v0.1c refused for authority (clause 4 borrowed, not judged)"
                bucket = "same"
            elif cl is None:
                why = f"{why}; v0.1c refused {code} outside the modelled clauses"
        out.append({**r, "bucket": bucket, "why": why})
    return out


def run():
    results = []
    orig = k01c.Kernel.submit
    log = []

    def observe(self, entry):
        pos = entry["pos"]
        try:
            lg = legal(self, pos, entry)
        except Exception as exc:                            # an observer failure must not hide in the totals
            lg = ("unmodelled", None, f"observer error {type(exc).__name__}: {exc}")
        v = orig(self, entry)
        log.append({"pos": pos, "legal": lg, "accepted": v.accepted, "code": v.code, "reason": v.reason})
        return v

    k01c.Kernel.submit = observe
    try:
        files = [(s, s.stem) for s in b.SOURCES] + [(ROOT / "kernel/v0.1c/vectors" / n, n) for n in (
            "kernel-v0.1c-anchors.jsonl", "kernel-v0.1c-step2.jsonl", "kernel-v0.1c-step3.jsonl",
            "kernel-v0.1c-coverage.jsonl", "kernel-v0.1c-moves.jsonl")]
        n = 0
        for src, stem in files:
            for line in src.read_text(encoding="utf-8").splitlines():
                vec = json.loads(line)
                del log[:]
                b.native(vec)
                n += 1
                for r in classify(list(log)):
                    results.append({"vector": f"{stem}#{vec['id']}", **r})
    finally:
        k01c.Kernel.submit = orig
    return n, results


def summarise(results):
    return collections.Counter(r["bucket"] for r in results)


if __name__ == "__main__":
    n, results = run()
    if "--json" in sys.argv:
        print(json.dumps(results, indent=1, sort_keys=True, default=str))
    else:
        print(n, "vectors,", len(results), "entries")
        for bkt, cnt in sorted(summarise(results).items(), key=lambda kv: -kv[1]):
            print(f"{cnt:4}  {bkt}")
        print("\n-- undeclared divergence --")
        for r in results:
            if r["bucket"] == "undeclared divergence":
                print(f"{r['vector']} pos {r['pos']}: v0.1c {'accepted' if r['accepted'] else 'refused ' + str(r['code'])}; Legal {r['legal'][0]} clause {r['legal'][1]}: {r['why']}")
        print("\n-- declared break --")
        for r in results:
            if r["bucket"] == "declared break":
                print(f"{r['vector']} pos {r['pos']}: v0.1c accepted; Legal illegal at clause {r['legal'][1]}: {r['why']}")
