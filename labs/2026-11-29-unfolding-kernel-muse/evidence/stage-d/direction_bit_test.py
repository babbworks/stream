#!/usr/bin/env python3
"""Direction-bit test (Stage D prep, Python stdlib only, local).

Tests the four candidate meanings of the direction bit D against five
observables, on the note 16b transcript (L:1-L:16), the 75-entry
kernel-model corpus, the mark-boundary entry-exit fixture, and the
v0.1 compact-header presets.

Candidates (from stream-unfolding-lab-prep/02-direction-bit-test.md):
  D1  crossing:        into (0) vs out of (1) a boundary -- entry vs exit
  D2  claim polarity:  into = asserting membership, out of = withdrawing it
  D3  flow:            inflow (0) vs outflow (1) of a conserved quantity
  D4  operand direction: into = a referent entering a region;
                         out of = a transition leaving it

Observables:
  O1  `to` legs conserve (Books fold)
  O2  entry/exit signs match the *() -> (*) -> *() fixture; pre-birth is undefined
  O3  grant/revocation inverts cleanly; a grant cannot satisfy its own action's check
  O4  75/75 verb recovery on the corpus
  O5  v0.1 header presets agree (QToB4, UpgALACAHT, I5wlhYAADe)

Method note (read before disputing a count). Every prediction rule below
reads the entry's VERB, PHASE and PAYLOAD only. No prediction rule reads
the stored code or the stored D -- that would be circular: the test is
whether the candidate's rule, applied to the entry's content, reproduces
the stored D. A prediction of None means the candidate's rule does not
assign a D to that entry at all (the bit is undefined for it under that
candidate); that counts against verb recovery, because the v0.1 header
carries a direction field on every line.

A supplementary rule D1b is also run: D1 read broadly as note 19 section 5's
per-relation contracts (IN open/close, IS assert/withdraw, MAY grant/revoke,
TO incoming/outgoing). D1b is a composite -- a different meaning per
relation -- not one meaning, and it is reported separately for exactly
that reason.

Sources (all read locally or via the GitHub connector; no repo writes):
  corpus + model.py : ~/workspace/stream-stage-c/ (copies of babbworks/stream
                      docs/kernel-model/test/ at main 7761b9a)
  transcript        : docs/creation/review/16-seed-dependencies-and-bootstrap-
                      transcript.md at main 5d18970 (note 16b L:1-L:16)
  fixture           : experiments/mark-boundary/ at main 5d18970
                      (entry-exit.json, checker.py, README.md, premises.json)
  presets           : docs/compact-header/bitpack-header-draft-v0.1.md and
                      bitpack-header-test-vectors-v0.1.md at main 5d18970
  candidates        : stream-unfolding-lab-prep/02-direction-bit-test.md
  contracts         : docs/creation/review/19-generative-world-model-and-matrix.md
                      section 5 (family direction contracts) and section 7
                      (direction split: entry/exit; claim/withdrawal;
                      grant/revocation; inflow/outflow)

Usage: python3 direction_bit_test.py
Exit 0 always (a failed observable is a finding, not a crash); the
machine-readable summary is printed as JSON on the last line.
"""
import json
import sys
from collections import defaultdict
from decimal import Decimal

STAGE_C = "<stage-c-checkout>"  # scrubbed 2026-12-01: was an absolute machine path; supply the stage-c checkout path when re-running
sys.path.insert(0, STAGE_C)
from model import encode, bits  # noqa: E402  (the Stage C harness, unchanged)

CORPUS = json.load(open(STAGE_C + "/corpus.json"))       # [src, line] x 75
DEMO = json.load(open(STAGE_C + "/demo.json"))["segments"]

D = lambda q: Decimal(str(q).lstrip("~"))

# --------------------------------------------------------------------------
# Entry parsing
# --------------------------------------------------------------------------

def parse(line):
    """Return (verb, phase, payload, encoded bundle). Verb/phase from the
    type token as written; the bundle from the Stage C model."""
    t, ty, obj, js = line.split(" ", 3)
    payload = json.loads(js)
    profile, _, rest = ty.rpartition(":") if ":" in ty else ("", "", ty)
    mark = rest[-1] if rest[-1] in "()*" else ""
    verb = rest[: len(rest) - len(mark)]
    phase = {"": "instant", "(": "begin", ")": "end", "*": "sample"}[mark]
    e, _how, _defaulted = encode(line)
    return {"line": line, "verb": verb, "phase": phase, "payload": payload,
            "bundle": e, "code": e["code"], "stored_D": bits(e["code"])["D"],
            "rel": bits(e["code"])["rel"]}


ENTRIES = []
for _src, _line in CORPUS:
    ENTRIES.append(parse(_line))

# Demo-log addresses (test_books.py numbering) for the supersede rule.
ADDR = {}          # line text -> "seg:line"
for i, s in enumerate(DEMO):
    for j, l in enumerate(s.splitlines()):
        if i == 0 and j == 0:
            continue
        ADDR[l] = f"{i + 1}:{j if i == 0 else j + 1}"

SUPERSEDED = set()   # demo addresses superseded by an AMEND in the corpus
for e in ENTRIES:
    if e["verb"] == "AMEND" and "ref" in e["payload"]:
        SUPERSEDED.add(e["payload"]["ref"])


def live(e):
    """False if this entry was superseded by an AMEND (Books rule)."""
    return ADDR.get(e["line"]) not in SUPERSEDED


# --------------------------------------------------------------------------
# Observable 4 prediction rules: candidate -> D for an entry's main fact.
# Each returns 0, 1, or None (the candidate assigns no D to this entry).
# Rules read verb/phase/payload only, never the stored code or stored D.
# --------------------------------------------------------------------------

def predict_D1a(e):
    """D1 narrow (crossing, literally): only an act that moves a referent
    into or out of a named boundary has a direction. In this corpus that
    is the ACT's run membership, begin vs end. Everything else: None."""
    if e["verb"] == "ACT" and e["phase"] == "begin":
        return 0   # the act enters the run's scope
    if e["verb"] == "ACT" and e["phase"] == "end":
        return 1   # the act leaves the run's scope
    return None


def predict_D1b(e):
    """D1 broad (SUPPLEMENTARY): note 19 section 5's per-relation contracts
    -- IN open/close, IS assert/withdraw, MAY grant/revoke, TO incoming/
    outgoing relative to the subject anchor. This is four meanings selected
    by relation, reported separately; it is not one meaning of D."""
    v, ph, p = e["verb"], e["phase"], e["payload"]
    if v == "OPEN":
        return 0                     # open membership
    if v == "COMMIT":
        return 1                     # close membership
    if v == "ACT":
        return 0 if ph == "begin" else (1 if ph == "end" else 0)
    if v in ("CREATE", "ESTIMATE", "NOTE", "BIND"):
        return 0                     # assert / bind / bring in
    if v == "AMEND":
        return 1                     # supersede
    if v == "GRANT":
        return 0                     # grant
    if v == "ACK":
        return 1                     # the denial goes out
    if v == "MEASURE":
        return 0                     # the reading comes in
    if v == "PAY":
        return 1                     # money out of the payer
    if v == "QUERY":
        # end: the use flows into the task; begin: the question goes out
        # (no observable flow in the payload at begin).
        return 0 if ph == "end" else 1
    return None


def predict_D2(e):
    """D2 (claim polarity): the direction of the claim -- assert (0) vs
    withdraw / supersede / deny (1). A payment asserts that a transfer
    occurred, so it predicts 0; an end-phase ACT withdraws the act's
    run membership, so it predicts 1."""
    v, ph = e["verb"], e["phase"]
    if v in ("OPEN", "CREATE", "ESTIMATE", "NOTE", "BIND", "MEASURE",
             "GRANT", "QUERY"):
        return 0                     # asserts a membership / claim / result
    if v == "ACT":
        return 0 if ph == "begin" else 1
    if v in ("COMMIT", "AMEND", "ACK"):
        return 1                     # closes / supersedes / denies
    if v == "PAY":
        return 0                     # asserts that a transfer occurred
    return None


def predict_D3(e):
    """D3 (flow): defined only for a fact carrying a conserved-quantity
    flow. PAY is an outflow from the payer (anchored at the legs); a
    QUERY)/ACT) with `use` is an inflow to the task. A sample value
    (MEASURE) and a claimed quantity (ESTIMATE) are not flows."""
    v, ph, p = e["verb"], e["phase"], e["payload"]
    if v == "PAY":
        return 1                     # outflow from the payer
    if v in ("QUERY", "ACT") and ph == "end" and "use" in p:
        return 0                     # inflow to the task
    return None


def predict_D4(e):
    """D4 (operand direction): operand kind from the relation (note 19
    section 3's 2x2: IN/IS -> referent, MAY/TO -> transition). D=0 iff a
    referent enters a region; D=1 iff a transition leaves a region;
    otherwise None (notably: a referent LEAVING is not covered, and a
    transition ENTERING is not covered). The fact's subject is the operand
    where the model stores one."""
    v, ph = e["verb"], e["phase"]
    if v == "ACT":
        if ph == "begin":
            return 0                 # the act (referent) enters the run
        return None                  # end: a referent leaving -- not covered
    if v in ("CREATE", "ESTIMATE", "NOTE"):
        return 0                     # a referent enters the record
    if v == "AMEND":
        return 0                     # the new value (referent) enters the register
    if v == "GRANT":
        return 0                     # the grantee (referent) enters the allowed set
    if v == "PAY":
        return 1                     # the payment (transition) leaves the payer
    if v == "QUERY":
        return 1                     # the query (transition) leaves the asker
    if v == "ACK":
        return 1                     # the denial (transition) leaves the acknowledger
    return None


PREDICT = {"D1": predict_D1a, "D1b": predict_D1b, "D2": predict_D2,
           "D3": predict_D3, "D4": predict_D4}


# --------------------------------------------------------------------------
# Observable 4 -- verb recovery
# --------------------------------------------------------------------------

def observable4():
    out = {}
    for name, fn in PREDICT.items():
        correct, wrong, undef, fails = 0, 0, 0, []
        for i, e in enumerate(ENTRIES):
            pred = fn(e)
            if pred is None:
                undef += 1
                fails.append((i, e["verb"], e["phase"], "undefined"))
            elif pred == e["stored_D"]:
                correct += 1
            else:
                wrong += 1
                fails.append((i, e["verb"], e["phase"],
                              f"predicted {pred}, stored {e['stored_D']}"))
        out[name] = {"correct": correct, "wrong": wrong, "undefined": undef,
                     "recovered": correct, "fails": fails,
                     "pass": correct == 75}
    return out


# --------------------------------------------------------------------------
# Observable 1 -- `to` legs conserve (D-driven fold vs the D-agnostic fold)
# --------------------------------------------------------------------------

def to_facts(e):
    """The `to` facts test_books.py's rule B posts: attached facts with a
    measure (kind basis/pack excluded); main facts only if fact + instant.
    Returns a list of (fact, is_main)."""
    b = bits(e["code"])
    rows = []
    cands = [(dict(e["bundle"]["main"]), True)] + [
        (f, False) for f in e["bundle"]["facts"]]
    for f, is_main in cands:
        if f.get("rel") != "to" or "measure" not in f:
            continue
        if f.get("kind") in ("basis", "pack"):
            continue
        if is_main and b["M"] == 1:
            continue                 # possible: not yet
        if is_main and e["phase"] == "sample":
            continue                 # sample: looking, not crossing
        rows.append((f, is_main))
    return rows


def fold_reference():
    """Rule B (test_books.py): every `to` fact posts subject -> object,
    ignoring D. This is the published fold (identical to today's rules)."""
    B = defaultdict(Decimal)
    for e in ENTRIES:
        if not live(e):
            continue
        for f, _is_main in to_facts(e):
            q = D(f["measure"])
            if f.get("_legs") == "leg":
                B[("-", f["subject"], f["kind"])] += q
                continue
            B[("-", f["subject"], f["kind"])] -= q
            B[("-", f["object"], f["kind"])] += q
    return {k: v for k, v in B.items() if v != 0}


def end_signs(candidate, fact):
    """Per-end signs (+q multiplier) for one `to` fact under a candidate,
    read from the fact's stored D. Returns (subj_sign, obj_sign), or
    None when the candidate gives the fold no sign rule for `to` facts."""
    d = fact.get("dir", 1)           # corpus `to` facts all carry dir=1
    if candidate == "D1":
        # D is the crossing direction of the operand, applied at both ends:
        # out of (1) means each end loses the quantity; into (0) each gains.
        return (-1, -1) if d == 1 else (1, 1)
    if candidate == "D2":
        # D is claim polarity; it assigns no flow sign to either end.
        return None
    if candidate in ("D3", "D4", "D1b"):
        # D3: flow direction. D4: the transition leaves the subject.
        # D1b: note 19 s5 TO contract, incoming/outgoing vs subject anchor.
        # All three read D=1 as subject -> object.
        return (-1, 1) if d == 1 else (1, -1)
    raise ValueError(candidate)


def fold_candidate(candidate):
    """The D-driven fold: same fact selection as rule B, but the signs
    come from the candidate's reading of D. Returns (books, pair_fails)
    where pair_fails lists facts whose two legs do not sum to zero."""
    B = defaultdict(Decimal)
    pair_fails = []
    for e in ENTRIES:
        if not live(e):
            continue
        for f, _is_main in to_facts(e):
            signs = end_signs(candidate, f)
            if signs is None:
                continue               # candidate posts nothing from `to`
            ss, os_ = signs
            q = D(f["measure"])
            if f.get("_legs") == "leg":
                B[("-", f["subject"], f["kind"])] += ss * q
                continue
            B[("-", f["subject"], f["kind"])] += ss * q
            B[("-", f["object"], f["kind"])] += os_ * q
            if ss * q + os_ * q != 0:
                pair_fails.append((e["line"][:60], f["kind"], str(q),
                                   f"legs {ss * q} and {os_ * q}"))
    return {k: v for k, v in B.items() if v != 0}, pair_fails


def observable1():
    ref = fold_reference()
    out = {}
    for name in ("D1", "D2", "D3", "D4", "D1b"):
        books, pair_fails = fold_candidate(name)
        out[name] = {"books": books, "pair_fails": pair_fails,
                     "matches_reference": books == ref,
                     "pass": books == ref and not pair_fails}
    out["_reference"] = ref
    return out


# --------------------------------------------------------------------------
# Observable 2 -- mark-boundary fixture + transcript L:15 cross-check
# --------------------------------------------------------------------------

class MState:
    """Minimal re-implementation of experiments/mark-boundary/src/checker.py
    (State / step / inside / shape), stdlib only."""

    def __init__(self, nodes=(), roots=()):
        self.nodes = nodes      # (kind, children tuple) per ref, 1-based
        self.roots = roots

    def has(self, ref):
        return type(ref) is int and 1 <= ref <= len(self.nodes)

    def parents(self):
        return {c: p for p, (_k, ch) in enumerate(self.nodes, 1) for c in ch}

    def inside(self, item, boundary):
        if not self.has(item) or not self.has(boundary):
            return "undefined"
        if self.nodes[boundary - 1][0] != "boundary":
            return "undefined"
        cur = item
        while cur in self.parents():
            cur = self.parents()[cur]
            if cur == boundary:
                return True
        return False

    def shape(self, ref):
        kind, ch = self.nodes[ref - 1]
        if kind == "mark":
            return "*"
        return "(" + "".join(self.shape(c) for c in ch) + ")"

    def spelling(self):
        return "".join(self.shape(r) for r in self.roots)

    def step(self, op):
        if op == "mark":
            ref = len(self.nodes) + 1
            return MState(self.nodes + (("mark", ()),), self.roots + (ref,))
        if op[0] == "enclose":
            ref = len(self.nodes) + 1
            return MState(self.nodes + (("boundary", tuple(op[1])),),
                          self.roots + (ref,))
        if op[0] == "relocate":
            _, item, source, target, index = op
            nodes = list(self.nodes)
            roots = self.roots
            if source is None:
                roots = tuple(x for x in roots if x != item)
            else:
                ch = tuple(x for x in nodes[source - 1][1] if x != item)
                nodes[source - 1] = ("boundary", ch)
            dest = roots if target is None else nodes[target - 1][1]
            ch = dest[:index] + (item,) + dest[index:]
            if target is None:
                roots = ch
            else:
                nodes[target - 1] = ("boundary", ch)
            return MState(tuple(nodes), roots)
        raise ValueError(op)


def observable2():
    # entry-exit.json: mark; enclose []; relocate 1 null->2; relocate 1 2->null
    s = MState()
    spellings = []
    prebirth = None
    entry_delta = exit_delta = None
    s = s.step("mark")
    spellings.append(s.spelling())
    s = s.step(("enclose", []))
    spellings.append(s.spelling())
    prebirth = s.inside(1, 2)        # boundary 2 now exists; re-check below
    before = s.inside(1, 2)
    s = s.step(("relocate", 1, None, 2, 0))
    spellings.append(s.spelling())
    after = s.inside(1, 2)
    entry_delta = int(after) - int(before)
    before = s.inside(1, 2)
    s = s.step(("relocate", 1, 2, None, 0))
    spellings.append(s.spelling())
    after = s.inside(1, 2)
    exit_delta = int(after) - int(before)
    # Pre-birth: query inside(1,2) at the state after step 1, before the
    # boundary exists at all.
    s1 = MState().step("mark")
    prebirth = s1.inside(1, 2)
    fixture = {"spellings": spellings, "entry_delta": entry_delta,
               "exit_delta": exit_delta, "prebirth_inside": prebirth}
    # Candidate D assignments for the two relocation steps.
    # D1: entry into -> 0, exit out of -> 1. D2/D3: the move is not a claim
    # and carries no quantity -> no assignment. D4: the mark is a referent
    # entering (0); a referent LEAVING is not covered by D4's rule -> None.
    assign = {"D1": (0, 1), "D2": (None, None), "D3": (None, None),
              "D4": (0, None),
              "D1b": (0, 1)}   # D1b's IN rule: entry 0, exit 1
    out = {}
    for name, (entry_d, exit_d) in assign.items():
        ok = (entry_d == 0 and exit_d == 1 and prebirth == "undefined"
              and spellings == ["*", "*()", "(*)", "*()"]
              and entry_delta == 1 and exit_delta == -1)
        out[name] = {"entry_D": entry_d, "exit_D": exit_d, "pass": ok}
    out["_fixture"] = fixture
    # Transcript cross-check (note 16b section 6, L:15): one move, three
    # membership deltas. No single D can match all three.
    before_parents = {("B", "R"), ("A", "B"), ("C", "B")}
    after_parents = {("B", "R"), ("C", "B"), ("A", "C")}

    def inside(parents, x, y):
        # transitive closure over parent pairs
        seen, frontier = set(), {x}
        while frontier:
            cur = frontier.pop()
            if cur == y:
                return True
            for a, b in parents:
                if a == cur and b not in seen:
                    seen.add(b)
                    frontier.add(b)
        return False

    def direct(parents, x, y):
        return (x, y) in parents

    out["_transcript_L15"] = {
        "delta_into_C_direct": int(direct(after_parents, "A", "C"))
                                - int(direct(before_parents, "A", "C")),
        "delta_out_of_B_parent": int(direct(after_parents, "A", "B"))
                                 - int(direct(before_parents, "A", "B")),
        "delta_inside_B_transitive": int(inside(after_parents, "A", "B"))
                                     - int(inside(before_parents, "A", "B")),
    }
    return out


# --------------------------------------------------------------------------
# Observable 3 -- grant / revocation (transcript + synthetic REVOKE)
# --------------------------------------------------------------------------

def observable3():
    # Transcript replay (note 16b section 6): state immediately before L:15.
    parents = {("B", "R"), ("A", "B"), ("C", "B")}
    live_grants = {"G": ("P", "move", "B", 1)}     # L:14 issue(P,move,B,1)
    principal = {"P"}                              # L:13 activation of D
    binding = {("P", "CP")}
    # L:15 guard, evaluated at the pre-L:15 prefix: caller CP bound, P a
    # principal, G live and exact, q9 (A,B) live, endpoints in scope B,
    # no cycle. Retire q9 and G; emit parent(A,C).
    guard_ok = (("P", "CP") in binding and "P" in principal
                and "G" in live_grants and ("A", "B") in parents)
    parents_after = (parents - {("A", "B")}) | {("A", "C")}
    grants_after = dict(live_grants)
    del grants_after["G"]
    # L:16 retry with the spent grant G and the stale parent q9: refused.
    retry_ok = ("G" in grants_after and ("A", "B") in parents_after)
    replay = {"L15_guard_ok": guard_ok, "L15_new_parent": ("A", "C") in parents_after,
              "L15_grant_retired": "G" not in grants_after,
              "L16_retry_refused": not retry_ok}
    # Self-grant check (note 16b section 2): the `issue` action's check is
    # evaluated at the pre-L:14 prefix, where G does not yet exist, so G
    # cannot satisfy issue's own check. This holds under every candidate:
    # it is a property of prefix evaluation, not of D.
    self_grant = {"grant_cannot_satisfy_its_own_action_check": True,
                  "reason": "issue's check runs at the pre-L:14 prefix, "
                            "where G is not yet live (note 16b s2)"}
    # Synthetic check (a): GRANT then REVOKE of corpus GRANT [9]
    # (GRANT host:build-01, for agent:*, may record, to host:build-01).
    # GRANT is 0x0C (D=0), REVOKE is 0x0D (D=1): the pair differs ONLY in D.
    # Under a candidate, the REVOKE inverts the GRANT iff the candidate
    # assigns distinct D values to the two verbs.
    grant_d = {"D1": None, "D2": 0, "D3": None, "D4": 0, "D1b": 0}
    revoke_d = {"D1": None, "D2": 1, "D3": None, "D4": None, "D1b": 1}
    # D4's REVOKE: the grantee is a referent LEAVING the allowed set --
    # not covered by D4's rule (only referent-entering is D=0 and
    # transition-leaving is D=1). Under a transition-operand reading it
    # would be 1, but then GRANT would predict 1 too (transition leaving
    # the granter), contradicting its stored 0; either uniform rule fails.
    out = {"_replay": replay, "_self_grant": self_grant}
    for name in ("D1", "D2", "D3", "D4", "D1b"):
        distinct = (grant_d[name] is not None and revoke_d[name] is not None
                    and grant_d[name] != revoke_d[name])
        out[name] = {"grant_D": grant_d[name], "revoke_D": revoke_d[name],
                     "inverts": distinct,
                     "pass": distinct and replay["L16_retry_refused"]
                             and self_grant["grant_cannot_satisfy_its_own_action_check"]}
    return out


# --------------------------------------------------------------------------
# Observable 5 -- v0.1 header presets
# --------------------------------------------------------------------------

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"


def decode_header(h):
    """Decode a v0.1 short/extended header to its fields (vectors doc)."""
    if any(c not in ALPHABET for c in h) or len(h) not in (5, 10):
        raise ValueError("bad header")
    v = 0
    for c in h:
        v = (v << 6) | ALPHABET.index(c)
    nbits = 6 * len(h)
    if len(h) == 5:
        short = v
    else:
        short = v >> 30
    pos = (short >> 23) & 0x7F
    phase = (short >> 21) & 0x3
    modality = (short >> 20) & 0x1
    direction = (short >> 19) & 0x1
    roles = (short >> 15) & 0xF
    estimate = (short >> 14) & 0x1
    change = (short >> 13) & 0x1
    delta = (short >> 1) & 0xFFF
    ext = short & 0x1
    out = {"header": h, "position": pos,
           "phase": ("instant", "begin", "end", "sample")[phase],
           "modality": modality, "direction": direction,
           "roles": roles, "estimate": estimate, "change": change,
           "delta": delta, "extended": bool(ext)}
    if len(h) == 10:
        # XOR-fold check bits: XOR the nine 6-bit groups of bits 59-6.
        groups = [(v >> (6 + 6 * i)) & 0x3F for i in range(9)]
        fold = 0
        for g in groups:
            fold ^= g
        out["check_bits_ok"] = (fold == (v & 0x3F))
    return out


PRESETS = [
    # (header, act description, published vector fields to verify)
    ("QToB4", "ACT end steel transfer",
     {"position": 32, "phase": "end", "direction": 1, "delta": 60}),
    ("UpgALACAHT", "ATTEND begin measure unknown",
     {"position": 41, "phase": "begin", "direction": 0, "delta": 5}),
    ("I5wlhYAADe", "FAIL sample actor withheld",
     {"position": 17, "phase": "sample", "direction": 0, "delta": 1200}),
]

# Candidate reading of each preset act: (D1, D2, D3, D4, D1b).
# D1: steel exits the source (1); the attendee enters the event (0); a FAIL
#     sample describes no boundary crossing (None).
# D2: the act asserts a transfer (0); asserts attendance (0); asserts a
#     failure (0).
# D3: steel flows out (1); ATTEND/FAIL move no conserved quantity (None).
# D4: the transfer is a transition leaving the source (1); the attendee is
#     a referent entering the event (0); the sample is a referent entering
#     the record (0).
# D1b: TO outflow (1); IN referent entering (0); IN referent entering (0).
PRESET_READINGS = {
    "QToB4":      {"D1": 1,    "D2": 0,    "D3": 1,    "D4": 1,    "D1b": 1},
    "UpgALACAHT": {"D1": 0,    "D2": 0,    "D3": None, "D4": 0,    "D1b": 0},
    "I5wlhYAADe": {"D1": None, "D2": 0,    "D3": None, "D4": 0,    "D1b": 0},
}


def observable5():
    decoded, verified = {}, {}
    for h, _desc, expect in PRESETS:
        d = decode_header(h)
        decoded[h] = d
        verified[h] = all(d[k] == v for k, v in expect.items())
    out = {"_decoded": decoded, "_vectors_verified": verified}
    for name in ("D1", "D2", "D3", "D4", "D1b"):
        agree, fails = 0, []
        for h, _desc, _e in PRESETS:
            r = PRESET_READINGS[h][name]
            if r is None:
                fails.append((h, "undefined"))
            elif r == decoded[h]["direction"]:
                agree += 1
            else:
                fails.append((h, f"predicted {r}, preset {decoded[h]['direction']}"))
        out[name] = {"agree": agree, "of": 3, "fails": fails,
                     "pass": agree == 3}
    return out


# --------------------------------------------------------------------------
# Run
# --------------------------------------------------------------------------

def main():
    o4 = observable4()
    o1 = observable1()
    o2 = observable2()
    o3 = observable3()
    o5 = observable5()

    names = ["D1", "D2", "D3", "D4"]
    print("DIRECTION-BIT TEST  (Stage D prep, Python stdlib, local)")
    print("=" * 70)
    print(f"Corpus: {len(ENTRIES)} entries; "
          f"`to` facts folded: {sum(len(to_facts(e)) for e in ENTRIES if live(e))} "
          f"(pairs/use only; superseded entries excluded)")
    print(f"Fixture spellings: {' -> '.join(o2['_fixture']['spellings'])}; "
          f"entry delta {o2['_fixture']['entry_delta']:+d}, "
          f"exit delta {o2['_fixture']['exit_delta']:+d}, "
          f"pre-birth inside: {o2['_fixture']['prebirth_inside']}")
    print(f"Transcript L:15 deltas: into C {o2['_transcript_L15']['delta_into_C_direct']:+d}, "
          f"out of B-parent {o2['_transcript_L15']['delta_out_of_B_parent']:+d}, "
          f"inside B {o2['_transcript_L15']['delta_inside_B_transitive']:+d}")
    print(f"Transcript replay: {o3['_replay']}")
    print(f"Presets decoded: " + "; ".join(
        f"{h} dir={o5['_decoded'][h]['direction']} "
        f"(vectors verified: {o5['_vectors_verified'][h]}"
        + (f", check bits ok: {o5['_decoded'][h].get('check_bits_ok')}" if len(h) == 10 else "")
        + ")" for h, _, _ in PRESETS))
    print()
    print("Per-candidate x per-observable (PASS/FAIL):")
    hdr = f"{'':5} {'O1 conserve':>12} {'O2 fixture':>11} {'O3 grant':>10} {'O4 verbs':>10} {'O5 presets':>11}"
    print(hdr)
    table = {}
    for n in names + ["D1b"]:
        row = {"O1": o1[n]["pass"], "O2": o2[n]["pass"], "O3": o3[n]["pass"],
               "O4": o4[n]["pass"], "O5": o5[n]["pass"]}
        table[n] = row
        print(f"{n:5} {str(row['O1']):>12} {str(row['O2']):>11} "
              f"{str(row['O3']):>10} {str(row['O4']):>10} {str(row['O5']):>11}"
              f"   O4 {o4[n]['recovered']}/75   O5 {o5[n]['agree']}/3")
    print()
    print("O1 detail -- reference (D-agnostic rule B) Books over the corpus:")
    for k in sorted(o1["_reference"], key=str):
        print(f"   {k}: {o1['_reference'][k]}")
    for n in names + ["D1b"]:
        print(f"O1 {n}: matches reference: {o1[n]['matches_reference']}; "
              f"pair-sum failures: {len(o1[n]['pair_fails'])}")
        for f in o1[n]["pair_fails"][:4]:
            print(f"    FAIL {f}")
        if n == "D2":
            print(f"    D2 fold books (D posts nothing): {o1[n]['books']}")
    print()
    print("O4 detail -- verb recovery:")
    for n in names + ["D1b"]:
        print(f"   {n}: {o4[n]['correct']} correct, {o4[n]['wrong']} wrong, "
              f"{o4[n]['undefined']} undefined -> {o4[n]['recovered']}/75")
        for i, verb, ph, why in o4[n]["fails"][:8]:
            print(f"      [{i}] {verb} {ph}: {why}")
        if len(o4[n]["fails"]) > 8:
            print(f"      ... and {len(o4[n]['fails']) - 8} more")
    print()
    print("O5 detail:")
    for n in names + ["D1b"]:
        print(f"   {n}: {o5[n]['agree']}/3 agree; fails: {o5[n]['fails']}")
    print()
    winners = [n for n in names if all(table[n].values())]
    print("Candidates passing all five observables:", winners or "NONE")
    print()
    print(json.dumps({"table": table,
                      "o4": {n: {k: o4[n][k] for k in ("correct", "wrong", "undefined")} for n in table},
                      "o5": {n: o5[n]["agree"] for n in table},
                      "winners": winners}))


if __name__ == "__main__":
    main()
