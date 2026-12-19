# Vendored 2026-12-19 (CASE-01 landing) from the Phase1 replay lab
# adapter (S1-S7 stipulations below unchanged), with two declared
# corrections: register slot ids map to core names (grammar), and
# dict-shaped extras.src maps by id. Kernel = this conformance tree.
"""Vector replay: 52 ported vectors vs Phase1 kernel (lab, no adoption).

Source vectors vendored as gen-vectors-ported.jsonl (sha256 in README;
PR #128 lab file from babbworks/stream main). Kernel: ../stream_kernel
(Phase1 copy). Run: python3 replay.py -> vector-replay-results.json.

Modes: coordinate = genesis + bare acts (form/strata/O/one-place
agreement only). purpose = additionally c12 grant/amend translation
and c6/c14 post translation, with declared adapter stipulations:

S1 genesis recorder slot = board owner, owner grant OPEN.
S2 grant placement/expiry OPEN (vectors state neither); actions,
   holder (= s slot), source counterparty (= o slot for post grants),
   kind/unit, amount limit (= m steps), and uses ARE taken from the
   vector (Phase1; previously discarded, which manufactured the
   KG/P/KU 702 divergences).
S3 post unit = "unit", units pre-declared at genesis by k-slot scan;
   source slot kind 11 -> outside:<id> issuance.
S4 multi-root genesis (KR01): extra c0 facts in the genesis entry
   declare further initial grants (holder = s slot, OPEN actions);
   the entry is one opening, one verdict row per fact.
S5 O principal (D01): stored O bit is declared_o; destination
   boundary owner is its first-mention actor (birth by first
   mention), retained thereafter. Principal identity is not in the
   vector format -- this stipulation is declared, not discovered
   truth, and D01 passes only under it.
S6 link kinds: cites -> settlement only for c6/c7/c12/c14 acts,
   records -> records single-use, under -> specified grant_id.
S7 batches: vec["batches"] [mode, positions], mode 0 =
   all-or-nothing, 1 = each-on-its-own (KB01/KB02).

Expectations counted only over modelled facts (173); 41 not-modelled
facts replayed and reported separately, with secondary agreement
against the v0.1c expected outcome (never in the pass denominator).
End digests not compared. Nothing here is adoption evidence.
"""
import collections
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
KERNEL = HERE
sys.path.insert(0, str(KERNEL))
from stream_kernel.kernel import (  # noqa: E402
    OPEN, Act, Kernel, Phase, Scope, Stratum, act_digest, coord_of)

RAW = ("https://raw.githubusercontent.com/babbworks/stream/main/"
       "labs/2026-12-13-gen-spec-kernel-prototype-strict-legal-default-"
       "own-effect-fold-end-state-2-digests-in-rule-c-and-auto-"
       "scope-ported-vectors-reliability-claude/files/experiments/"
       "gen-spec-kernel/gen-vectors-ported.jsonl")
PHASE = {"instant": Phase.INSTANT, "begin": Phase.BEGIN,
         "end": Phase.END, "sample": Phase.SAMPLE}


def load_vectors():
    local = HERE / "gen-vectors-ported.jsonl"
    raw = local.read_bytes()
    return [json.loads(x) for x in raw.splitlines() if x.strip()], \
        hashlib.sha256(raw).hexdigest()


def _name(x):
    x = str(x).lower().replace(".", "-").replace(":", "-")
    return x if x[:1].isalpha() else "n" + x

def slot_id(s):
    return _name(s.get("id")) if isinstance(s, dict) else _name(s)


def m_value(m):
    if not isinstance(m, dict):
        return m
    if "steps" in m:
        return {"type": "quantity", "value": m["steps"]}
    if "int" in m:
        return {"type": "ordinal", "value": m["int"]}
    if "str" in m:
        return {"type": "text", "value": m["str"]}
    if "id" in m:
        return {"type": "text", "value": m["id"]}
    return m


def opening(board, owner, units, initial_holders=()):
    return {"horizon": "standing-with-review", "reason_relation": "serves",
            "purpose": "vector replay", "pace": "per-shift",
            "suspension_mode": "holding", "owner": owner,
            "horizon_deadline": OPEN, "units": units,
            "owner_grant": {"actions": {OPEN},
                            "scope": Scope(OPEN, OPEN, board, OPEN, OPEN),
                            "placement": OPEN},
            "initial_grants": [
                {"holder": h, "actions": {OPEN},
                 "scope": Scope(OPEN, OPEN, board, OPEN, OPEN),
                 "placement": OPEN} for h in initial_holders]}


def grant_actions(k_slot):
    actions = set()
    for item in k_slot if isinstance(k_slot, list) else [k_slot]:
        if item in (6, 14):
            actions.add("post")
        elif isinstance(item, str):
            actions.add(item)
        else:
            actions.add(f"c{item}")
    return actions


def replay(vec, mode):
    board = "board"
    units = {}
    if mode == "purpose":  # S3 pre-scan
        for e in vec["entries"]:
            for f in e["facts"]:
                k = f["slots"].get("k")
                if isinstance(k, dict) and "id" in k:
                    units.setdefault(_name(k["id"]), "unit")
    kernel = Kernel()
    rows = []
    by_path = {}
    grant_by_path = {}
    boundary_owner = {}
    batches = {}
    for bmode, positions in vec.get("batches") or []:
        for pos in positions:
            batches[pos] = (bmode, positions)
    done_batches = set()

    def build(f):
        ex = f.get("extras") or {}
        rec = _name((ex.get("rec") or {}).get("id")) if (ex.get("rec") or {}).get("id") else None
        s = f["slots"].get("s")
        actor = rec or slot_id(s)
        roles = {}
        for r in ("s", "o", "k"):
            if r in f["slots"]:
                roles[r] = slot_id(f["slots"][r]) \
                    if not isinstance(f["slots"][r], list) else f["slots"][r]
        if "m" in f["slots"]:
            roles["m"] = m_value(f["slots"]["m"])
        if "src" in ex:
            roles["src"] = slot_id(ex["src"]) if isinstance(ex["src"], dict) else _name(ex["src"])
        phase = PHASE.get(f["phase"], Phase.INSTANT)
        stratum = (Stratum.REPORTED if coord_of(f["c"]).f == 1
                   else Stratum.ENACTED)
        links = f.get("links") or []
        cites = tuple(by_path[l["path"]] for l in links
                      if l["path"] in by_path)
        if f["c"] == 0 and "genesis" in ex:
            owner = rec or actor
            act = Act("genesis", actor, board,
                      data=opening(board, owner, units))
        elif mode == "purpose" and f["c"] == 12 and ex.get("adjust") \
                and links:
            # Grant amendment (KG tails): cites the grant it narrows.
            unit = _name((ex.get("unit") or {}).get("id")) if (ex.get("unit") or {}).get("id") else None
            act = Act("amend_grant", actor, board, roles=roles, data={
                "target_grant": grant_by_path.get(links[0]["path"],
                                                  "unknown-grant"),
                "amount_limit": f["slots"]["m"]["steps"],
                "amount_unit": "unit" if unit else None,
                "amount_kind": unit if unit else OPEN})
        elif mode == "purpose" and f["c"] == 12:
            # S2: holder is the s slot; o is the source boundary for
            # post grants, a root reference otherwise.
            actions = grant_actions(f["slots"].get("k"))
            unit = _name((ex.get("unit") or {}).get("id")) if (ex.get("unit") or {}).get("id") else None
            m = f["slots"].get("m")
            limit = m["steps"] if isinstance(m, dict) and "steps" in m \
                else OPEN
            if limit is OPEN:
                amount_unit, amount_kind = OPEN, OPEN
            elif unit:
                amount_unit, amount_kind = "unit", unit
            elif "anchor" in actions:
                amount_unit, amount_kind = "tick", OPEN
            else:  # KU02: post limit naming no unit refuses in kernel
                amount_unit, amount_kind = None, OPEN
            scope = Scope(
                counterparty=roles.get("o") if "post" in actions else OPEN,
                kind=unit if ("post" in actions and unit) else OPEN,
                boundary=board,
                uses=ex.get("uses", OPEN), expiry=OPEN,
                amount_limit=limit, amount_unit=amount_unit,
                amount_kind=amount_kind)
            act = Act("grant", actor, board, roles=roles, data={
                "holder": roles["s"], "actions": actions,
                "scope": scope, "placement": OPEN})
            act.declared_o = coord_of(f["c"]).o
        elif mode == "purpose" and f["c"] in (6, 14) \
                and {"s", "o", "k", "m"} <= set(f["slots"]) \
                and isinstance(f["slots"]["m"], dict) \
                and "steps" in f["slots"]["m"]:
            src = roles["s"]
            if isinstance(s, dict) and s.get("kind") == 11:
                src = "outside:" + src
            act = Act("post", actor, board, roles=roles, data={
                "from_boundary": src, "to_boundary": roles["o"],
                "kind": roles["k"],
                "quantity": f["slots"]["m"]["steps"], "unit": "unit"})
        elif phase in (Phase.BEGIN, Phase.END):
            act = Act(phase.name.lower(), actor, board, verb=f["c"],
                      phase=phase, roles=roles, stratum=stratum)
        else:
            act = Act("act", actor, board, verb=f["c"], phase=phase,
                      roles=roles, stratum=stratum)
            if f["c"] == 12:  # coordinate grant: holder for O derivation
                act.roles["holder"] = roles.get("s")
                act.declared_o = coord_of(f["c"]).o
        if f["c"] in (6, 14) and "o" in roles and \
                isinstance(roles["o"], str):
            # S5: destination owner = first-mention actor.
            dest_owner = boundary_owner.setdefault(roles["o"], actor)
            act.roles["destination_owner"] = dest_owner
            act.declared_o = coord_of(f["c"]).o
        if cites:
            act.cites = cites
        for link in links:  # S6 link kinds
            digest = by_path.get(link["path"])
            if digest is None:
                continue
            if link["kind"] == "records":
                act.data["records"] = digest
            elif link["kind"] == "under":
                act.data["under"] = digest
                act.grant_id = grant_by_path.get(link["path"],
                                                 "unknown-under-grant")
            elif link["kind"] == "cites" and f["c"] in (6, 7, 12, 14):
                act.data["settles"] = digest
        if ex.get("reason"):
            act.reason = ex["reason"]
        return act

    def emit(e, f, act, verdict):
        exp = next((x for x in vec["expect"] if x["pos"] == e["pos"]), {})
        if verdict.accepted:
            by_path[f["path"]] = act_digest(kernel.history[-1]) \
                if act in kernel.history else by_path.get(f["path"])
            if act.data.get("grant_created"):
                grant_by_path[f["path"]] = act.data["grant_created"]
        rows.append({
            "pos": e["pos"], "path": f["path"], "c": f["c"],
            "kind": act.kind, "expect": exp.get("outcome"),
            "family": exp.get("family"), "bucket": exp.get("bucket"),
            "v01c": exp.get("v0.1c expected"),
            "got": "accepted" if verdict.accepted else "refused",
            "code": verdict.code, "clause": verdict.clause,
            "detail": verdict.detail})

    for e in vec["entries"]:
        if e["pos"] in batches and e["pos"] not in done_batches:
            bmode, positions = batches[e["pos"]]  # S7
            done_batches.update(positions)
            items = [(be, bf) for be in vec["entries"]
                     if be["pos"] in positions for bf in be["facts"]]
            acts = [build(bf) for _be, bf in items]
            verdicts = kernel.apply_batch(
                acts, "all_or_nothing" if bmode == 0 else "each")
            # Accepted batch acts are the tail of history, in order.
            accepted = [a for a, v in zip(acts, verdicts) if v.accepted]
            tail = kernel.history[len(kernel.history) - len(accepted):] \
                if accepted else []
            # history holds immutable copies (C10); zip in order
            digest_of = {id(a): act_digest(h)
                         for a, h in zip(accepted, tail)}
            for (be, bf), act, verdict in zip(items, acts, verdicts):
                if verdict.accepted:
                    by_path[bf["path"]] = digest_of[id(act)]
                    if act.data.get("grant_created"):
                        grant_by_path[bf["path"]] = act.data["grant_created"]
                exp = next((x for x in vec["expect"]
                            if x["pos"] == be["pos"]), {})
                rows.append({
                    "pos": be["pos"], "path": bf["path"], "c": bf["c"],
                    "kind": act.kind, "expect": exp.get("outcome"),
                    "family": exp.get("family"),
                    "bucket": exp.get("bucket"),
                    "v01c": exp.get("v0.1c expected"),
                    "got": "accepted" if verdict.accepted else "refused",
                    "code": verdict.code, "clause": verdict.clause,
                    "detail": verdict.detail})
            continue
        if e["pos"] in done_batches:
            continue
        facts = e["facts"]
        if len(facts) > 1 and facts[0]["c"] == 0 and \
                "genesis" in (facts[0].get("extras") or {}):
            # S4 multi-root genesis entry: one opening, row per fact.
            ex = facts[0].get("extras") or {}
            rec = _name((ex.get("rec") or {}).get("id")) if (ex.get("rec") or {}).get("id") else None
            actor = rec or slot_id(facts[0]["slots"].get("s"))
            holders = [slot_id(f["slots"]["s"]) for f in facts[1:]
                       if f["c"] == 0]
            act = Act("genesis", actor, board,
                      data=opening(board, actor, units, holders))
            verdict = kernel.apply(act)
            for f in facts:
                emit(e, f, act, verdict)
            continue
        for f in facts:
            act = build(f)
            verdict = kernel.apply(act)
            emit(e, f, act, verdict)
    return rows


def main():
    vecs, sha = load_vectors()
    out = {"source": RAW, "sha256": sha, "vectors": len(vecs), "modes": {}}
    for mode in ("coordinate", "purpose"):
        agg = collections.Counter()
        by_clause = collections.Counter()
        by_family = collections.Counter()
        per_vec = []
        for vec in vecs:
            rows = replay(vec, mode)
            modelled = [r for r in rows if r["expect"] in
                        ("accepted", "refused")]
            passed = sum(r["got"] == r["expect"] for r in modelled)
            agg["entries"] += len(rows)
            agg["modelled"] += len(modelled)
            agg["pass"] += passed
            agg["diverge"] += len(modelled) - passed
            agg["not_modelled"] += len(rows) - len(modelled)
            agg["vectors_full_pass"] += bool(modelled) and \
                passed == len(modelled)
            for r in rows:
                if r["expect"] == "not modelled" and r["v01c"]:
                    want = "accepted" if r["v01c"].startswith("accepted") \
                        else "refused"
                    agg["not_modelled_v01c_agree"] += r["got"] == want
            for r in modelled:
                if r["got"] != r["expect"]:
                    by_clause[(r["expect"], r["got"], r["code"],
                               r["clause"])] += 1
                    by_family[r["family"] or "(accepted-expected)"] += 1
            per_vec.append({"id": vec["id"], "title": vec["title"],
                            "rows": rows})
        out["modes"][mode] = {
            "counts": dict(agg),
            "divergence_by_clause": [
                {"expect": a, "got": b, "code": c, "clause": d, "n": n}
                for (a, b, c, d), n in by_clause.most_common()],
            "divergence_by_family": dict(by_family.most_common()),
            "divergences": [
                {"id": pv["id"], **{k: r[k] for k in
                 ("pos", "path", "c", "expect", "got", "code", "clause")}}
                for pv in per_vec for r in pv["rows"]
                if r["expect"] in ("accepted", "refused")
                and r["got"] != r["expect"]],
            "per_vector": per_vec}
        print(mode, dict(agg))
        for (a, b, c, d), n in by_clause.most_common():
            print(f"  diverge expect={a} got={b} code={c} n={n} {d}")
        print("  by family:", dict(by_family.most_common()))
    (HERE / "vector-replay-results.json").write_text(json.dumps(out, indent=1))
    print("sha256", sha, "vectors", len(vecs))


if __name__ == "__main__":
    main()
