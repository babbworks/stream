"""gen_legal: Legal() as the clause core of the gen-spec kernel prototype. A copy of the Legal() lab core with the v0.1c kernel imports replaced by gen_model; it reads the PROTOTYPE's state (gen_kernel.GenKernel), never v0.1c's.

Original docstring follows.

Legal(): an executable core of gen-spec legality, and its classification (version 2: rule level).

Standard library only. Run: python3 -I experiments/laws-first-generator/legal_core.py [--json]

Research guidance, never normative; a lab, not the kernel. gen-spec-1 examination 1 states legality as
a total function of (board path, c, phase, state). This implements the clauses that can be judged
independently, on a SINGLE board, and every verdict names the ALPHA RULE that decides it (the ids in
declared_breaks.RULES, checked against alpha's headings). Each entry of a corpus is then classified:
  same                    v0.1c and Legal() agree (accepted and legal, or refused for the same clause)
  same verdict, other clause   both refuse, for different clauses (the order of checks differs)
  declared break          v0.1c accepts what Legal() refuses, and the deciding rule is in the register
  declared relaxation     v0.1c refuses what Legal() allows, and the deciding rule is in the register
  open (decision pending) the deciding rule is the owner's open choice (in acts: boundary AND member)
  undeclared divergence   disagreement whose rule is not in the register (the interesting output)
  not modelled            Legal() has no judgement here; NEVER counted as agreement

Clauses (examination 1 numbering):
  1 address computes       F, S, O derived from the state equal the stored bits               rule 2.3
  2 roles present          alpha 4.2 and 5.3; bookkeeping shape 6.8
  3 phase sequence         the stage 1 automaton and alpha 8.3 rules 1 to 8; undo of is-facts 4.3
  4 authority              independent: grants filtered by FRAME (7.2), uses (6.3), validity (6.4), chain and
                           limit (6.1); amend (6.2); in acts need BOTH boundary and member (OPEN-in-both)
  5 stratum                a continuation stays in its frame (7.2); records promotion once, same s o k (7.4)
  6 conservation           available balance with ENACTED-only reserves (7.2); one enacted place (5.4)
Not modelled: deference, reach, context entries, compound entries, wire and segment refusals, link
contracts for actuates, realises, anticipates and acknowledges, policy, provisional births, boards beyond one.

Assumptions (named): the pre-state at each entry is v0.1c's own, so only the FIRST divergence in a log is
exact (later states carry v0.1c's grants, uses and reserves, which alpha 6.3 changes); an item's chain
state is read from the kernel's item kind, state and phase, which conflates pending instant and pending
begin where v0.1c does (FND-093); a reported fact's authority (is, O=1, F=1) is not judged.
"""
import collections
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import phase_relation as pr  # noqa: E402
import declared_breaks as db  # noqa: E402
import gen_model as gm  # noqa: E402

REL = ["in", "is", "may", "to"]
SIGNATURE = {"in": "so", "is": "so", "may": "sok", "to": "sokm"}      # required roles (alpha 5.3); is adds m when D=0
PRINCIPAL, BOUNDARY, KIND, PACK, BOOK, THING, UNIT, ITEM = range(8)
DECLARED = db.declared_rule_ids()
OPEN = set(db.OPEN_TAGS)


def res(verdict, clause=None, why="", rule=None):
    return (verdict, clause, why, rule)


def _reg(x):
    return x.get("reg") if isinstance(x, dict) else None


# ------------------------------------------------------------------ the pre-state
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

    def owns_reg(self, who, reg):
        s = self.k.sym.get(reg)
        return s is not None and (s.owner == who or (isinstance(s.owner, tuple) and who in s.owner))

    def subject_class(self, rel, sl):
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
        return "T"
    if item.kind == "pending":
        return "P" if item.phase == "instant" else "PB"
    if item.kind == "inprogress":
        return "B"
    if item.kind == "establishment":
        return "E"
    return "T"


def coordinate_rule(co):
    """The declared rule that names a coordinate no phase law admits; LAW-COORDINATE when no register row names it. A TABLE, not code per case."""
    phase, M, D, ref = co
    if ref == "retire" and phase != "instant":
        return "8.3-r6", "retire is instant only"
    if phase == "sample" and D == 1:
        return "8.3-r3", "a sample with D=1 is refused"
    if ref == "fresh" and D == 1:
        return "8.1", "an undo cites the entry it undoes"
    return "LAW-COORDINATE", f"no phase law admits the event coordinate {co}"


def strict_case(co):
    """Which kind of refusal the strict coordinate check makes (for mutation testing): the five coordinates Legal() used to allow, by their gap."""
    phase, M, D, ref = co
    if phase == "sample" and M == 1:
        return "pending-sample"
    if phase == "begin" and D == 0 and M == 0 and ref == "cites":
        return "begin-settle"
    if phase == "end" and M == 1 and D == 1:
        return "pending-reversal"                       # STMT-045: pending reversal is unreachable
    if phase == "begin" and D == 1:
        return "reversal-interval"                      # alpha 8.3 r3 allows it; the eight laws omit it (P4): an open question, not a gap
    return "other"


def event_for(fact, cited):
    """The stage 1 event a candidate fact is, or None if not modelled; ILLEGAL:<rule>:<why> if refused outright."""
    c, phase = fact["c"], fact["phase"]
    M, D = c >> 4 & 1, c & 1
    links = fact.get("links", [])
    if any(l["kind"] == "retire" for l in links):
        return "rt" if (phase == "instant" or SUBSUME_BRANCHES) else "ILLEGAL:8.3-r6:retire is instant only"
    if phase == "sample":
        return "s" if (D == 0 or SUBSUME_BRANCHES) else "ILLEGAL:8.3-r3:a sample with D=1 is refused"
    if cited is None:
        if D == 1 and not SUBSUME_BRANCHES:
            return "ILLEGAL:8.1:an undo cites the entry it undoes"
        if D == 1:
            return None
        return {("instant", 0): "i0", ("instant", 1): "i1", ("begin", 0): "b0", ("begin", 1): "b1"}.get((phase, M))
    if phase == "end":
        return "e0" if M == 0 else "e1"
    d = c ^ cited.c
    if d & 16 and d & 1:
        return "ILLEGAL:8.3-r7:mu with sigma is refused: settle first, then undo"
    if d & 16:
        return "st"
    if d & 1 and D == 1:
        return "un"
    if d == 0:
        return "ILLEGAL:8.3-r4:same-act citation of a live item"
    return None                                                   # other side (nu): not modelled


def phase_rule(state, ev):
    """The alpha 8.3 rule that refuses event ev from chain state."""
    if state == "T":
        return "8.3-r5"
    if ev in ("e0", "e1"):
        return "8.3-r1"
    if ev == "st":
        return "8.3-r2"
    if ev == "un":
        return "8.3-r7" if state in ("P", "PB", "PI") else "8.3-r3"
    if ev == "rt":
        return "8.3-r6"
    return "8.3-r4"


# ------------------------------------------------------------------ independent authority (alpha 6.1 to 6.4, 7.1, 7.2)
def item_F(it):
    """Frame of a stored item: variant a reads the stored F bit; b and c derive it (src present, d-040)."""
    if F_VARIANT == "a":
        return it.c >> 6 & 1
    return 1 if "src" in it.slots else 0


def g_frame(k, g):
    it = k.items.get(g["pos"])
    return None if it is None else item_F(it)


def g_live(k, g, frame=None, depth=0):
    """Alpha 6.3, 6.4, 7.2: live flag, uses remaining, validity window against the clock, parents live, frame matches."""
    if not g["live"] or g["uses"] == 0:
        return False
    v = g.get("valid") or {}
    if v and k.time is None:
        return False
    if k.time is not None and ("from" in v and k.time < v["from"] or "until" in v and k.time > v["until"]):
        return False
    if frame is not None and g_frame(k, g) != frame:
        return False
    if g["parent"] is None or depth > 200:
        return True
    p = next((x for x in k.grants if x["pos"] == g["parent"]), None)
    return p is not None and g_live(k, p, frame, depth + 1)


def g_effective(k, g, depth=0):
    acts, lim = set(g["actions"]), g["limit"]
    if g["parent"] is None or depth > 200:
        return acts, lim
    p = next((x for x in k.grants if x["pos"] == g["parent"]), None)
    if p is None:
        return set(), lim
    pa, pl = g_effective(k, p, depth + 1)
    return acts & pa, k._min(lim, pl)


def scope_ok(k, g):
    """Auto-acceptance scope (d-112): a grant with a scope applies only to an in act whose context it names. Fields left None are not
    constrained; a scoped grant never applies outside an in act (no context)."""
    sc = g.get("scope")
    if not sc or "scope-match" in DISABLED:
        return True
    CHECKS["scope_comparisons"] += 1
    ctx = getattr(k, "_scope_ctx", None)
    if ctx is None:
        return False
    return all(sc.get(f) is None or sc[f] == ctx.get(f) for f in ("counterparty", "kind", "boundary"))


def owner_of(k, view, x, actor):
    if view.born_here(x):
        return actor
    s = k.sym.get(_reg(x))
    return s.owner if s is not None else None


def g_holds(k, view, actor, over, actions, limit, frame, under=None):
    """('ok'|'none'|'exceeds', grant, would_pass_without_frame_filter)."""
    if k._root(actor) or view.owns_reg(actor, over):
        return "ok", None, True
    CHECKS["g_holds_calls"] += 1
    out = {}
    for key, flt in (("frame", frame), ("any", None)):
        found, hit = False, None
        for g in k.grants:
            CHECKS["grants_examined"] += 1
            if g["holder"] != actor or g["over"] != over or not g_live(k, g, flt):
                continue
            if under is not None and g["pos"] != under:
                continue
            if not scope_ok(k, g):
                continue
            found = True
            acts, lim = g_effective(k, g)
            if set(actions) <= acts and k._within(limit, lim):
                hit = g
                break
        out[key] = ("ok" if hit else ("exceeds" if found else "none"), hit)
    r, g = out["frame"]
    if g is not None:
        k._grants_used.append(g["pos"])
    return r, g, out["any"][0] == "ok"


def authority_rule(passes_without_frame):
    return "7.2" if passes_without_frame else "6.1"


# ------------------------------------------------------------------ amend (alpha 6.2)
def legal_amend(k, view, pos, f, x):
    sl = f["slots"]
    cited_pos = gm.cited(f)
    g = next((y for y in k.grants if y["pos"] == cited_pos), None)
    rec = _reg(x.get("rec") or f.get("rec_from_context"))
    actor = _reg(x["for"]) if "for" in x else rec
    if g is None:
        return res("illegal", 4, "adjust must cite a grant", "6.2")
    gf = g_frame(k, g)
    if gf != (f["c"] >> 6 & 1 if F_VARIANT == "a" else (1 if "src" in x else 0)):
        return res("illegal", 5, "cross-frame amend", "7.2")
    if "src" in x:
        return res("illegal", 4, "an amendment carries no src", "6.2")
    if not g["live"] or g["uses"] == 0:
        return res("illegal", 4, "an amendment must not resurrect a revoked or exhausted grant", "6.2")
    git = k.items.get(g["pos"])
    if git is not None and (f["c"] != git.c or f["phase"] != git.phase or _reg(sl.get("s")) != g["holder"]
                            or ("o" in sl and _reg(sl["o"]) != g["over"])):
        return res("illegal", 4, "c, phase, s and o of an amendment must match the grant's", "6.2")
    acts = list(sl["k"]) if "k" in sl else list(g["actions"])
    if "m" in sl and "unit" not in x and g["limit"] is not None:
        lim = (g["limit"][0], sl["m"]["steps"])
    elif "m" in sl:
        try:
            lim = k._grant_limit(sl, x, acts)
        except gm.Refusal:
            return res("unmodelled", None, "limit unit not stated")
    else:
        lim = g["limit"]
    uses = x.get("uses", g["uses"])
    v = x.get("valid")
    if v and "from" in v and "until" in v and v["from"] > v["until"]:
        return res("illegal", 4, "an inverted validity window is refused", "6.4")
    le = lambda a, b: b is None or (a is not None and a <= b)  # noqa: E731
    view_ = view
    narrowing = set(acts) <= set(g["actions"]) and k._within(lim, g["limit"]) and le(uses, g["uses"])
    if narrowing:
        if not (actor in (g["granter"], g["holder"]) or k._root(actor) or view_.owns_reg(actor, g["over"])):
            return res("illegal", 4, "no standing to narrow this grant", "6.1")
        return res("legal", None, "amend narrows with standing", None)
    r, _, _ = g_holds(k, view_, actor, g["over"], acts, lim, gf)
    if r != "ok" or (actor == g["holder"] and not k._root(actor)):
        return res("illegal", 4, "a widened grant exceeds what the amender holds", "6.2")
    if not (k._root(actor) or view_.owns_reg(actor, g["over"]) or any(
            (12 in y["actions"] or "grant" in y["actions"]) for y in k.grants
            if y["holder"] == actor and y["over"] == g["over"] and g_live(k, y, gf))):
        return res("illegal", 4, "a third party widens only with the grant action over that scope", "6.2")
    if g["parent"] is not None:
        p = next((y for y in k.grants if y["pos"] == g["parent"]), None)
        if p is not None:
            pa, pl = g_effective(k, p)
            if not (set(acts) <= pa and k._within(lim, pl)):
                return res("illegal", 4, "an amendment must not widen a child beyond its parent", "6.2")
    return res("legal", None, "amend widens with the rights held", None)


# ------------------------------------------------------------------ one entry
F_VARIANT = "a"           # which F rule Legal() applies: a stored and checked (v0.1c), b derived (bit ignored), c dropped (no bit)
IN_VARIANT = "C"          # which in-act authority rule Legal() applies: A boundary only (v0.1c), B member only, C both (OPEN)
CHECKS = collections.Counter()   # standing checks run for in acts (cost table); reset by the caller


SAMPLE_ON_TERMINAL = True    # alpha 8.3 rule 5: a sample reading may cite a terminal item (the fix; False reproduces the earlier labs, which refused it)
STRICT_COORDINATES = True    # (the strict candidate default in this lab) refuse any event coordinate (phase, M, D, reference) that no phase law admits (phase_laws.py); False = Legal() as the earlier labs had it
DISABLED = set()             # names of checks switched OFF to measure what each one kills (check_discipline.py); EMPTY in normal use, never shipped
SUBSUME_BRANCHES = False     # replace three coordinate-only refusals of event_for (8.3-r6, 8.3-r3, 8.1) by one table keyed by the phase laws (a removal under test)
PROPOSE_R5B = True           # tag v0.1c refusals of such a reading with the PROPOSED register row 8.3-r5b; False = the register as it is
PHASE_TRACE = {"last": None}      # (chain state, event) of the entry Legal() last judged, for the phase-relation lab


def legal(k, pos, entry):
    PHASE_TRACE["last"] = None
    k._grants_used, k._scope_ctx = [], None
    """Returns (verdict, clause, why, rule): verdict in legal | illegal | unmodelled."""
    facts = entry["facts"]
    if len(facts) != 1:
        return res("unmodelled", None, "compound entry")
    f = facts[0]
    x = f.get("extras", {})
    if "genesis" in x:
        return res("unmodelled", None, "genesis")
    if "context" in x:
        return res("unmodelled", None, "context entry")
    c, sl = f["c"], f["slots"]
    rel = REL[c >> 1 & 3]
    v = View(k, pos)
    F, S, M, O, D = c >> 6 & 1, c >> 5 & 1, c >> 4 & 1, c >> 3 & 1, c & 1
    # F variants. board_stratum is the lab's stand-in for the board path of strata-as-boards (None: single board, as in every corpus)
    F_stored, src_here, board = F, (1 if "src" in x else 0), x.get("board_stratum")
    tagF = None
    if F_VARIANT != "a":
        F = board if board is not None else src_here
        if F != F_stored:
            tagF = f"OPEN-F-{F_VARIANT}"      # the stored bit disagrees with what the log gives: v0.1c refuses (500, 701), this variant does not
    phase = f["phase"]
    rec = _reg(x.get("rec") or f.get("rec_from_context"))
    actor = _reg(x["for"]) if "for" in x else rec

    # bookkeeping entries: shape (alpha 6.8)
    if rel == "is" and isinstance(sl.get("k"), dict) and sl["k"].get("reg") in (gm.TIME, gm.PACKPROP, gm.PEER, gm.ISSUER):
        if D == 1 or gm.cited(f) is not None:
            return res("unmodelled", None, "bookkeeping reversal")
        if c != 34 or phase != "instant" or "src" in x:
            return res("illegal", 2, f"bookkeeping shape c{c} {phase}{' with src' if 'src' in x else ''} (alpha 6.8: c34 instant enacted)", "6.8")
        m = sl.get("m") or {}
        if sl["k"]["reg"] == gm.TIME and isinstance(m.get("int"), int) and m["int"] < 0:
            return res("illegal", 2, "a negative anchor is refused", "6.8")
        return res("unmodelled", None, "bookkeeping entry (shape passes; authority and bootstrap not judged)")
    if rel == "may" and x.get("adjust") and any(l["kind"] == "cites" for l in f.get("links", [])):
        return legal_amend(k, v, pos, f, x)

    # clause 2: roles present
    need = SIGNATURE[rel] + ("m" if (rel == "is" and D == 0) else "")
    if "move" not in f:
        missing = [r for r in need if r not in sl]
        if missing:
            return res("illegal", 2, f"role absent: {','.join(missing)}", "4.2")
    if F == 1 and "src" not in x:
        return res("illegal", 2, "reported fact without src", "5.3")
    if rel == "to" and "m" in sl and isinstance(sl["m"], dict) and sl["m"].get("steps", 1) <= 0:
        return res("illegal", 2, "quantity below 1", "5.3")
    valid = x.get("valid")
    if rel == "may" and valid and "from" in valid and "until" in valid and valid["from"] > valid["until"]:
        return res("illegal", 2, "an inverted validity window is refused", "6.4")

    # clause 1: address computes
    if "s" in sl:
        dS = 1 if v.subject_class(rel, sl) == "resource" else 0
        dF = src_here
        dO = 0 if v.owner_is(actor, sl["s"], actor, principal=(rel == "may")) else 1
        if F_VARIANT == "a":
            CHECKS["f_stored_vs_src"] += 1
            if board is not None:
                CHECKS["f_stored_vs_board"] += 1
                if F != board:
                    return res("illegal", 1, f"stored F{F} but the board's stratum is {board}", "2.3")
            if ((dS, dO) != (S, O)) if "f-check" in DISABLED else ((dF, dS, dO) != (F, S, O)):      # f-check OFF = the reference mutation of the F, S, O derivation
                return res("illegal", 1, f"stored F{F}S{S}O{O} but derived F{dF}S{dS}O{dO}", "2.3")
        else:
            if board is not None:
                CHECKS["f_src_vs_board"] += 1
                if dF != board:
                    return res("illegal", 1, f"src {'present' if dF else 'absent'} but the board's stratum is {board}", "OPEN-F-" + F_VARIANT)
            if (dS, dO) != (S, O):
                return res("illegal", 1, f"stored S{S}O{O} but derived S{dS}O{dO}", "2.3")

    # clauses 3 and 5: phase sequence and stratum against the cited item
    cited_pos = gm.cited(f)
    cited = k.items.get(cited_pos) if cited_pos is not None else None
    links = f.get("links", [])
    if cited_pos is not None and (cited is None or cited.kind == "genesis"):
        return res("illegal", 3, "cites no such entry", "8.1")
    if cited is not None:
        CHECKS["stratum_frame"] += 1
    if cited is not None and item_F(cited) != F and not any(l["kind"] in ("records", "actuates", "realises") for l in links):
        return res("illegal", 5, "continuation crosses frames", "7.2")
    if cited is not None and "move" not in f:
        for role in ("s", "o", "k"):
            if role in cited.slots and role in sl and _reg(sl[role]) != cited.slots[role]:
                return res("illegal", 3, f"a continuation names the same {role} as what it cites", "8.3-r1")
    ev = event_for(f, cited)
    PHASE_TRACE["last"] = ("?", ev)
    if ev == "st" and rel == "to" and cited is not None and "m" in cited.fact["slots"] \
            and sl.get("m") != cited.fact["slots"]["m"] and not (x.get("adjust") and x.get("reason")):
        return res("illegal", 3, "a settlement posts the held amount unless it adjusts with a reason", "8.3-r8")
    if SUBSUME_BRANCHES and "move" not in f:
        import phase_laws as _pl
        _ref = "retire" if any(l["kind"] == "retire" for l in links) else ("cites" if cited is not None else "fresh")
        _co = (phase, M, D, _ref)
        _rule, _why = coordinate_rule(_co)
        CHECKS["coordinate_lookups"] += 1
        if _rule != "LAW-COORDINATE" and _co not in _pl.admitted_coordinates():
            return res("illegal", 3, _why, _rule)
    if ev is None:
        return res("unmodelled", None, "continuation shape not modelled (other side)")
    if ev.startswith("ILLEGAL:"):
        _, rule, why = ev.split(":", 2)
        return res("illegal", 3, why, rule)
    state = chain_state(cited) if cited is not None else "N"
    PHASE_TRACE["last"] = (state, ev)
    if state == "N" and ev not in ("i0", "i1", "b0", "b1", "s"):
        return res("illegal", 3, f"{ev} needs a cited item", "8.1")
    if pr.step(state, ev) is None and not (SAMPLE_ON_TERMINAL and state == "T" and ev == "s"):
        return res("illegal", 3, f"{ev} is not a move from chain state {state}", phase_rule(state, ev))
    # only what Legal() would otherwise allow is refused here, so every earlier refusal keeps its declared rule
    if STRICT_COORDINATES and "move" not in f:
        import phase_laws as _pl
        ref = "retire" if any(l["kind"] == "retire" for l in links) else ("cites" if cited is not None else "fresh")
        co = (phase, M, D, ref)
        CHECKS["coordinate_lookups"] += 1
        _case = strict_case(co)
        # deny by default: every coordinate no phase law admits is refused. strict_case() only names the mutation (a probe sweep reached no other
        # case, but absence of a row is not a proof: an end with D=1, M=0 citing a begin reaches here; vector S09)
        if co not in _pl.admitted_coordinates() and ("strict:" + _case) not in DISABLED:
            return res("illegal", 3, f"no phase law admits the event coordinate {co}", "LAW-COORDINATE")
    relax = "8.3-r1" if (ev == "e1" and state == "PB") else None
    if SAMPLE_ON_TERMINAL and PROPOSE_R5B and state == "T" and ev == "s":
        relax = "8.3-r5b-PROPOSED"
    # an undo of an is-fact withdraws once (alpha 4.3)
    if rel == "is" and D == 1 and ev == "un" and cited is not None and "s" in sl:
        part_ = "obs" if F else "auth"
        if k.reg[part_].get((_reg(sl["s"]), _reg(sl.get("o")))) is None:
            return res("illegal", 3, "a second withdraw of the same property is refused", "4.3")

    # records promotion (alpha 7.4)
    for ln in links:
        if ln["kind"] != "records":
            continue
        p = int(ln["path"].split(".")[0])
        t = k.items.get(p)
        if t is not None:
            if any(u[0] == "records" and u[1] == p for u in k.used):
                return res("illegal", 5, "a reported fact is promoted once, whatever the destination", "7.4")
            for role in ("s", "o", "k"):
                if role in t.fact["slots"] and role in sl and (_reg(t.fact["slots"][role]) != _reg(sl[role]) if not isinstance(sl[role], list) else list(t.fact["slots"][role]) != list(sl[role])):
                    return res("illegal", 5, f"a promotion keeps the same {role}", "7.4")
            if rel == "to" and "m" in sl and sl.get("m") != t.fact["slots"].get("m") and not x.get("adjust"):
                return res("illegal", 5, "a promotion posts the reported amount unless it adjusts", "7.4")
            if x.get("adjust") and not x.get("reason"):
                return res("illegal", 5, "an adjusted promotion needs a reason", "7.4")

    # clause 6: one enacted place and conservation (auth partition, ENACTED reserves only: alpha 7.2)
    part = "obs" if F else "auth"
    committed = not (M == 1 and cited is None)
    if rel == "in" and D == 0 and S == 1 and phase in ("instant", "end") and M == 0 and "s" in sl and "o" in sl:
        where = k.members[part].get(_reg(sl["s"]), {})
        if any(bd != _reg(sl["o"]) for bd in where):
            return res("illegal", 6, "a resource is already in another place", "5.4")
    if rel == "to" and part == "auth" and D == 0 and phase != "sample" and "m" in sl and "s" in sl and "k" in sl:
        q = sl["m"].get("steps") if isinstance(sl["m"], dict) else None
        if q is not None and q > 0:
            kf = (_reg(sl["s"]), _reg(sl["k"]))
            fresh = v.born_here(sl["s"])
            if fresh:
                avail = 0
            else:
                enacted_reserved = sum(it.fact["slots"]["m"]["steps"] for it in k.items.values()
                                       if it.kind == "pending" and it.state == "live" and not item_F(it)
                                       and it.slots.get("s") == kf[0] and it.slots.get("k") == kf[1]
                                       and "m" in it.fact.get("slots", {}) and REL[it.c >> 1 & 3] == "to")
                avail = k.books["auth"].get(kf, 0) - enacted_reserved
            if cited is not None and ev == "st" and "m" in cited.fact["slots"]:
                avail += cited.fact["slots"]["m"]["steps"]
            issuer = (v.kind_of(sl["s"], BOOK) == gm.OUTSIDE) if fresh else k._is_issuer(_reg(sl["s"]), _reg(sl["k"]), {})
            if not fresh and not issuer and avail >= q:
                v0_avail_ok = (k.books["auth"].get(kf, 0) - k.reserved.get(kf, 0) + (
                    cited.fact["slots"]["m"]["steps"] if cited is not None and ev == "st" and "m" in cited.fact["slots"] else 0)) >= q
                if not v0_avail_ok:
                    relax = "7.2"          # v0.1c subtracts REPORTED pending reserves from an enacted balance (FND-078); alpha 7.2 does not
            if avail < q and not issuer:
                # v0.1c subtracts the reserves of REPORTED pending items too; alpha 7.2 does not
                v0_avail = k.books["auth"].get(kf, 0) - k.reserved.get(kf, 0) + (
                    cited.fact["slots"]["m"]["steps"] if cited is not None and ev == "st" and "m" in cited.fact["slots"] else 0)
                return res("illegal", 6, "not enough available", "7.2" if (not fresh and v0_avail >= q) else "5.1")
    if rel == "to" and part == "auth" and D == 1 and cited is not None and "m" in cited.fact["slots"] and "o" in cited.slots \
            and "k" in cited.slots:
        tq = cited.fact["slots"]["m"]["steps"]
        kt = (cited.slots["o"], cited.slots["k"])
        if k.books["auth"].get(kt, 0) < tq and not k._is_issuer(cited.slots["o"], cited.slots["k"], {}):
            return res("illegal", 6, "reversing would take the book below zero", "5.1")

    # clause 4: authority, judged independently (alpha 6.1 to 6.4, 7.2); in acts need both (OPEN)
    under = None
    for ln in links:
        if ln["kind"] == "under":
            under = int(ln["path"].split(".")[0])
    fr = F
    if rel == "may" and committed and D == 0 and x.get("scope") and x.get("uses") is None and not x.get("valid") and "auto-accept-bounded" not in DISABLED:
        return res("illegal", 4, "an auto-acceptance grant is bounded by uses or validity (never unbounded by default)", "d-112")
    if rel == "may" and committed and D == 0:
        lim = None
        if "m" in sl:
            try:
                lim = k._grant_limit(sl, x, list(sl.get("k") or []))
            except gm.Refusal:
                return res("unmodelled", None, "grant limit unit not stated")
        if "o" in sl and (k._root(actor) or v.owner_is(actor, sl["o"], actor, principal=False)):
            r, g, ok_nofilter = "ok", None, True      # a scope the actor owns, or one born in this act, needs no grant (v0.1c _holds)
        else:
            r, g, ok_nofilter = g_holds(k, v, actor, _reg(sl.get("o")), list(sl.get("k") or []), lim, fr, under)
        if r != "ok":
            return res("illegal", 4, f"no authority over what is granted over ({r})", authority_rule(ok_nofilter))
        if g is not None:
            if 12 not in g["actions"] and "grant" not in g["actions"]:
                return res("illegal", 4, "re-granting needs the grant action", "6.1")
            if g.get("uses") is not None and (x.get("uses") is None or x["uses"] > g["uses"]):
                return res("illegal", 4, "uses may not exceed the granter's remaining uses", "6.3")
            pv = g.get("valid") or {}
            valid_ = x.get("valid") or {}
            if "until" in pv and ("until" not in valid_ or valid_["until"] > pv["until"]):
                return res("illegal", 4, "validity may not outlast the granter's", "5.1")
            if "from" in pv and valid_.get("from", pv["from"]) < pv["from"]:
                return res("illegal", 4, "validity may not start before the granter's", "5.1")
    if rel == "may" and D == 1 and cited is not None and ev == "un":
        if not (k._root(actor) or cited.actor == actor or v.owns_reg(actor, cited.slots.get("o"))):
            return res("illegal", 4, "only the granter, the owner or a root may revoke", "6.1")
    if rel == "to" and D == 1 and ev == "un" and cited is not None and "m" in cited.fact["slots"]:
        debited = cited.slots.get("o")
        if not (k._root(actor) or v.owns_reg(actor, debited)):
            r, g, ok_nofilter = g_holds(k, v, actor, debited, ["pull"], (cited.slots.get("k"), cited.fact["slots"]["m"]["steps"]), fr, under)
            if r != "ok":
                return res("illegal", 4, "reversing takes from a book that needs its owner's authority", authority_rule(ok_nofilter))
    if rel == "in" and committed and D == 0 and "o" in sl and "s" in sl:
        k._under = None
        o, s_ = sl["o"], sl["s"]
        root = k._root(actor)
        tag = None if IN_VARIANT == "A" else ("d-110" if IN_VARIANT == "C" else f"OPEN-in-{IN_VARIANT}")   # C is decided (d-110); A is v0.1c itself

        def standing(target, label):
            """Authority over one register: root, owner, or a grant naming this cell. Counted for the cost table."""
            CHECKS["standing_" + label] += 1
            member_kind = v.kind_of(s_, THING) if v.born_here(s_) else (k.sym[_reg(s_)].kind if _reg(s_) in k.sym else None)
            other = owner_of(k, v, s_, actor) if label == "boundary" else owner_of(k, v, o, actor)
            k._scope_ctx = {"boundary": _reg(o), "kind": member_kind, "counterparty": other}
            try:
                return root or v.owner_is(actor, target, actor) or g_holds(k, v, actor, _reg(target), [c], None, fr, under)[0] == "ok"
            finally:
                k._scope_ctx = None
        CHECKS["in_acts"] += 1
        boundary_ok = member_ok = None
        if IN_VARIANT in ("A", "C"):
            boundary_ok = standing(o, "boundary")
        if IN_VARIANT in ("B", "C") and (IN_VARIANT == "B" or boundary_ok):
            member_ok = standing(s_, "member")
        if IN_VARIANT == "B" and not member_ok:
            return res("illegal", 4, "in act: no authority over the member (variant B)", tag)
        if IN_VARIANT == "A" and not boundary_ok:
            return res("illegal", 4, "in act: no authority over the boundary (v0.1c rule, variant A)", tag)
        if IN_VARIANT == "C" and not (boundary_ok and member_ok):
            return res("illegal", 4, f"in act needs both: boundary {'ok' if boundary_ok else 'NO'}, member {'ok' if member_ok else 'NO'}", tag)
        if IN_VARIANT == "B":      # B accepts where v0.1c refuses 705 (member held, boundary not): a relaxation, tagged OPEN
            if not (root or v.owner_is(actor, o, actor) or g_holds(k, v, actor, _reg(o), [c], None, fr, under)[0] == "ok"):
                relax = tag
    if rel == "in" and committed and D == 1 and O == 1 and "o" in sl:
        # v0.1c: a withdrawal of a member the actor does not own needs standing over the BOUNDARY, in every in-act variant
        CHECKS["standing_boundary_withdraw"] += 1
        k._under = None
        if not (k._root(actor) or v.owner_is(actor, sl["o"], actor)
                or g_holds(k, v, actor, _reg(sl["o"]), [c], None, fr, under)[0] == "ok"):
            return res("illegal", 4, "withdrawing a foreign member needs standing over the boundary", "6.1")
    if O == 1 and committed and rel in ("to",) and "s" in sl:
        qd = (_reg(sl.get("k")), sl["m"]["steps"]) if "m" in sl and isinstance(sl["m"], dict) and "steps" in sl["m"] else None
        r, g, ok_nofilter = g_holds(k, v, actor, _reg(sl["s"]), [c], qd, fr, under)
        if r != "ok":
            r2, g2, ok2 = g_holds(k, v, actor, _reg(sl["s"]), ["pull"], qd, fr, under)
            if r2 != "ok":
                return res("illegal", 4, "no authority over the subject", authority_rule(ok_nofilter or ok2))
    if O == 1 and committed and rel == "is" and F == 0 and "s" in sl:
        r, g, ok_nofilter = g_holds(k, v, actor, _reg(sl["s"]), [c], None, fr, under)
        if r != "ok":
            return res("illegal", 4, "no authority over the subject", authority_rule(ok_nofilter))
    if under is not None:
        g = next((y for y in k.grants if y["pos"] == under), None)
        if g is None or g["holder"] != actor or not g_live(k, g, fr):
            return res("illegal", 4, "under: the grant is not held by the actor, is not live, or is of another frame",
                       "7.2" if (g is not None and g["holder"] == actor and g_live(k, g, None)) else "6.1")
    if not k._root(rec) and g_holds(k, v, rec, k.log, ["record"], None, None)[0] != "ok":
        return res("illegal", 4, "the recorder holds no right to write to this log", "6.1")
    if rec != actor and not k._root(rec) and g_holds(k, v, rec, actor, ["record"], None, None)[0] != "ok":
        return res("illegal", 4, "the recorder holds no grant to record for the actor", "6.1")
    return res("legal", None, "clauses 1,2,3,5,6 and authority pass", relax or tagF)


