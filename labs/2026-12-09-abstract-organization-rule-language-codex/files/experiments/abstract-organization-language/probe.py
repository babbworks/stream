"""Small rule and planning probe for two domain-neutral input systems."""

from dataclasses import dataclass
from itertools import product


@dataclass(frozen=True)
class Atom:
    predicate: str
    terms: tuple[str, ...]


@dataclass(frozen=True)
class Rule:
    name: str
    head: Atom
    body: tuple[Atom, ...]


def atom(predicate, *terms):
    return Atom(predicate, tuple(terms))


PATH_RULES = (
    Rule("direct-dependency", atom("path", "?x", "?y"), (atom("depends", "?x", "?y"),)),
    Rule("transitive-dependency", atom("path", "?x", "?z"), (
        atom("depends", "?x", "?y"), atom("path", "?y", "?z"),
    )),
)


def match(pattern, fact, bindings):
    if pattern.predicate != fact[0] or len(pattern.terms) != len(fact) - 1:
        return None
    result = dict(bindings)
    for term, value in zip(pattern.terms, fact[1:]):
        if term.startswith("?"):
            if term in result and result[term] != value:
                return None
            result[term] = value
        elif term != value:
            return None
    return result


def body_matches(body, facts):
    partial = [({}, ())]
    for pattern in body:
        extended = []
        for bindings, evidence in partial:
            for fact in sorted(facts):
                updated = match(pattern, fact, bindings)
                if updated is not None:
                    extended.append((updated, (*evidence, fact)))
        partial = extended
    return partial


def instantiate(pattern, bindings):
    return (pattern.predicate, *(bindings[t] if t.startswith("?") else t for t in pattern.terms))


def closure(base_facts):
    facts = set(base_facts)
    proofs = {fact: {"source": "input"} for fact in facts}
    changed = True
    while changed:
        changed = False
        for rule in PATH_RULES:
            for bindings, evidence in body_matches(rule.body, facts):
                conclusion = instantiate(rule.head, bindings)
                if conclusion not in facts:
                    facts.add(conclusion)
                    proofs[conclusion] = {"rule": rule.name, "from": evidence}
                    changed = True
    return facts, proofs


SYSTEMS = {
    "microgrid": {
        "actors": {"sol", "mira", "kai", "ren", "jo", "tal"},
        "tasks": {"frame", "wire", "certify"},
        "available": {"sol", "mira", "kai", "ren", "jo"},
        "has": {
            "sol": {"fabrication", "safety"},
            "mira": {"electrical", "safety", "inspection"},
            "kai": {"electrical", "safety"},
            "ren": {"inspection"},
            "jo": {"electrical"},
            "tal": {"electrical", "safety"},
        },
        "allowed": {("sol", "frame"), ("mira", "wire"), ("mira", "certify"),
                    ("kai", "wire"), ("ren", "certify"), ("jo", "wire"), ("tal", "wire")},
        "needs": {"frame": {"fabrication", "safety"},
                  "wire": {"electrical", "safety"}, "certify": {"inspection"}},
        "depends": {("wire", "frame"), ("certify", "wire")},
        "capacity": {"sol": 1, "mira": 2, "kai": 1, "ren": 1, "jo": 1, "tal": 1},
        "incompatible": {("mira", frozenset({"wire", "certify"}))},
        "complete_has": {"sol", "mira", "kai", "ren", "jo", "tal"},
        "denies": set(),
    },
    "archive": {
        "actors": {"node-7", "node-12", "node-19", "node-22"},
        "tasks": {"digitize", "index", "release"},
        "available": {"node-7", "node-12", "node-19", "node-22"},
        "has": {
            "node-7": {"capture", "metadata"},
            "node-12": {"catalog"},
            "node-19": {"review", "metadata"},
            "node-22": {"catalog", "review", "metadata"},
        },
        "allowed": {("node-7", "digitize"), ("node-12", "index"),
                    ("node-19", "release"), ("node-22", "index"), ("node-22", "release")},
        "needs": {"digitize": {"capture", "metadata"}, "index": {"catalog"},
                  "release": {"review", "metadata"}},
        "depends": {("index", "digitize"), ("release", "index")},
        "capacity": {"node-7": 1, "node-12": 1, "node-19": 1, "node-22": 1},
        "incompatible": set(),
        "complete_has": {"node-7", "node-12", "node-19", "node-22"},
        "denies": set(),
    },
}


def assess(actor, task, system):
    """Check one proposed actor/task pair under this profile's complete input snapshot."""
    reasons = []
    if task not in system["needs"] or not system["needs"][task]:
        reasons.append(("requirements-unset", (task,)))
    if actor not in system["available"]:
        reasons.append(("unavailable", (actor,)))
    if (actor, task) not in system["allowed"]:
        reasons.append(("authority-not-established", (actor, task)))
    needed = system["needs"].get(task, set())
    held = system["has"].get(actor, set())
    missing = sorted(needed - held)
    for capability in missing:
        reasons.append(("missing-capability", (actor, task, capability)))
    proof = [("available", actor), ("allowed", actor, task)]
    proof.extend(("needs", task, cap) for cap in sorted(needed))
    proof.extend(("has", actor, cap) for cap in sorted(needed & held))
    return {"eligible": not reasons, "reasons": reasons, "proof": proof}


def candidate_map(system):
    audits = {(actor, task): assess(actor, task, system)
              for actor in sorted(system["actors"]) for task in sorted(system["tasks"])}
    candidates = {task: sorted(actor for actor in system["actors"]
                               if audits[(actor, task)]["eligible"])
                  for task in sorted(system["tasks"])}
    return candidates, audits


def dependency_paths(system):
    base = {("depends", task, prerequisite) for task, prerequisite in system["depends"]}
    return closure(base)


def task_order(tasks, dependencies):
    remaining = {task: {pre for task_name, pre in dependencies if task_name == task}
                 for task in tasks}
    ordered = []
    while remaining:
        ready = sorted(task for task, prereqs in remaining.items()
                       if prereqs <= set(ordered))
        if not ready:
            return None
        ordered.extend(ready)
        for task in ready:
            del remaining[task]
    return ordered


def generate_plans(system, candidates):
    tasks = sorted(system["tasks"])
    if any(not candidates[task] for task in tasks):
        return [], [{"reason": "task-has-no-eligible-contributor", "tasks": [t for t in tasks if not candidates[t]]}]
    plans, rejected = [], []
    for chosen in product(*(candidates[task] for task in tasks)):
        assignment = dict(zip(tasks, chosen))
        reasons = []
        loads = {}
        for task, actor in assignment.items():
            loads[actor] = loads.get(actor, 0) + 1
        for actor, count in sorted(loads.items()):
            limit = system["capacity"].get(actor, 0)
            if count > limit:
                reasons.append(("capacity-exceeded", actor, count, limit))
        for actor, pair in sorted(system["incompatible"], key=lambda row: row[0]):
            tasks_for_actor = {task for task, owner in assignment.items() if owner == actor}
            if pair <= tasks_for_actor:
                reasons.append(("incompatible-assignment", actor, sorted(pair)))
        order = task_order(tasks, system["depends"])
        if order is None:
            reasons.append(("dependency-cycle", sorted(tasks)))
        if reasons:
            rejected.append({"assignment": assignment, "reasons": reasons})
        else:
            plans.append({"assignment": assignment, "order": order,
                          "proofs": {task: assess(actor, task, system)["proof"]
                                     for task, actor in assignment.items()}})
    plans.sort(key=lambda p: tuple(sorted(p["assignment"].items())))
    return plans, rejected


def certainty(actor, task, system, complete_has, denies=()):
    """Three-valued capability reading: positive, incomplete, or conflicting evidence."""
    needed = system["needs"].get(task, set())
    held = system["has"].get(actor, set())
    denied = set(denies)
    conflict = sorted(needed & held & denied)
    if conflict:
        return "contested", [("positive-and-negative-claims", (actor, task, c)) for c in conflict]
    missing = sorted(needed - held)
    if missing and actor not in complete_has:
        return "unknown", [("capability-not-established", (actor, task, c)) for c in missing]
    if missing:
        return "blocked", [("complete-scope-lacks-capability", (actor, task, c)) for c in missing]
    return "supported", [("has", (actor, task, c)) for c in sorted(needed)]


def replay(events, initial):
    """Return every active-fact snapshot; retirement is a later event, not erased history."""
    active = set(initial)
    snapshots = [set(active)]
    for action, fact in events:
        if action == "assert":
            active.add(fact)
        elif action == "retire":
            active.discard(fact)
        else:
            raise ValueError(f"unknown event action: {action}")
        snapshots.append(set(active))
    return snapshots


def show(system_name, system):
    candidates, audits = candidate_map(system)
    paths, proofs = dependency_paths(system)
    plans, rejected = generate_plans(system, candidates)
    print(f"{system_name}:")
    print(f"  eligible contributors: {[(task, candidates[task]) for task in sorted(candidates)]}")
    print(f"  dependency paths: {sorted((f[1], f[2]) for f in paths if f[0] == 'path')}")
    print(f"  feasible arrangements: {len(plans)}")
    for plan in plans:
        print(f"    order={plan['order']} assignment={plan['assignment']}")
    print(f"  rejected arrangements: {rejected}")
    blocked = [(pair, audit["reasons"]) for pair, audit in sorted(audits.items())
               if pair in system["allowed"] and not audit["eligible"]]
    print(f"  blocked permitted pairs: {blocked}")
    if plans:
        first = plans[0]
        for task in sorted(first["proofs"]):
            print(f"  derivation for {first['assignment'][task]} -> {task}: {first['proofs'][task]}")
    return candidates, audits, paths, proofs, plans, rejected


def main():
    outputs = {name: show(name, system) for name, system in SYSTEMS.items()}

    # 1. All requirements, availability, and recorded authority must be present.
    mg_candidates, mg_audits = outputs["microgrid"][0:2]
    assert mg_candidates == {"certify": ["mira", "ren"], "frame": ["sol"], "wire": ["kai", "mira"]}
    assert ("missing-capability", ("jo", "wire", "safety")) in mg_audits[("jo", "wire")]["reasons"]
    assert ("unavailable", ("tal",)) in mg_audits[("tal", "wire")]["reasons"]
    assert ("authority-not-established", ("jo", "certify")) in mg_audits[("jo", "certify")]["reasons"]

    # 2. Generate full arrangements and enforce capacity, incompatibility, and ordering.
    mg_plans, mg_rejected = outputs["microgrid"][4:6]
    assert len(mg_plans) == 3
    assert len(mg_rejected) == 1
    assert mg_rejected[0]["reasons"] == [("incompatible-assignment", "mira", ["certify", "wire"])]
    ar_plans = outputs["archive"][4]
    assert len(ar_plans) == 3
    assert all(p["order"] == ["digitize", "index", "release"] for p in ar_plans)

    # 3. A rejected pair and arrangement retain actionable reasons and premises.
    assert mg_audits[("jo", "wire")]["proof"][-1] == ("has", "jo", "electrical")
    assert mg_plans[0]["proofs"]["frame"]

    # 4. Unknown is distinct from false; a conflict is distinct from either.
    incomplete = certainty("jo", "wire", SYSTEMS["microgrid"], complete_has=set())
    complete = certainty("jo", "wire", SYSTEMS["microgrid"], complete_has={"jo"})
    contested = certainty("mira", "certify", SYSTEMS["microgrid"],
                          complete_has={"mira"}, denies={"inspection"})
    assert incomplete[0] == "unknown"
    assert complete[0] == "blocked"
    assert contested[0] == "contested"

    # A later retirement changes the current projection without changing the prior prefix.
    original = set(SYSTEMS["microgrid"]["has"]["mira"])
    fact = ("has", "mira", "inspection")
    snapshots = replay([("retire", fact)], {("has", "mira", c) for c in original})
    assert fact in snapshots[0] and fact not in snapshots[1]
    before, after = dict(SYSTEMS["microgrid"]), dict(SYSTEMS["microgrid"])
    before["has"] = {"mira": {f[2] for f in snapshots[0] if f[:2] == ("has", "mira")}}
    after["has"] = {"mira": {f[2] for f in snapshots[1] if f[:2] == ("has", "mira")}}
    assert assess("mira", "certify", before)["eligible"]
    assert not assess("mira", "certify", after)["eligible"]
    print("PASS: complete requirements, arrangements, explanations, prefix changes, and uncertainty")


if __name__ == "__main__":
    main()
