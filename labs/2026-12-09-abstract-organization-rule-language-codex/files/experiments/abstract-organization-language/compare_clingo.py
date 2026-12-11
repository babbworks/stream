"""Cross-check closure, all-requirements eligibility, and assignments with clingo."""

import copy

import clingo

from probe import SYSTEMS, candidate_map, dependency_paths, generate_plans


def quoted(value):
    return '"' + value.replace('\\', '\\\\').replace('"', '\\"') + '"'


def program_for(system):
    lines = []
    lines.extend(f"task({quoted(t)})." for t in sorted(system["tasks"]))
    lines.extend(f"actor({quoted(a)})." for a in sorted(system["actors"]))
    lines.extend(f"available({quoted(a)})." for a in sorted(system["available"]))
    lines.extend(f"allowed({quoted(a)},{quoted(t)})." for a, t in sorted(system["allowed"]))
    lines.extend(f"has({quoted(a)},{quoted(c)})."
                 for a, caps in sorted(system["has"].items()) for c in sorted(caps))
    lines.extend(f"needs({quoted(t)},{quoted(c)})."
                 for t, caps in sorted(system["needs"].items()) for c in sorted(caps))
    lines.extend(f"depends({quoted(t)},{quoted(p)})." for t, p in sorted(system["depends"]))
    lines.extend(f"capacity({quoted(a)},{limit})." for a, limit in sorted(system["capacity"].items()))
    for actor, pair in sorted(system["incompatible"], key=lambda row: (row[0], sorted(row[1]))):
        t1, t2 = sorted(pair)
        lines.append(f"incompatible({quoted(actor)},{quoted(t1)},{quoted(t2)}).")

    lines.extend([
        "configured(T) :- needs(T,_).",
        "missing(A,T) :- actor(A), configured(T), needs(T,C), not has(A,C).",
        "eligible(A,T) :- configured(T), available(A), allowed(A,T), not missing(A,T).",
        "path(X,Y) :- depends(X,Y).",
        "path(X,Z) :- depends(X,Y), path(Y,Z).",
        "1 { assign(A,T) : eligible(A,T) } 1 :- task(T).",
        ":- capacity(A,Limit), Limit < #count { T : assign(A,T) }.",
        ":- incompatible(A,T1,T2), assign(A,T1), assign(A,T2).",
        "#show eligible/2.",
        "#show path/2.",
        "#show assign/2.",
    ])
    return "\n".join(lines) + "\n"


def solve(system):
    control = clingo.Control(["0", "--warn=none"])
    control.add("base", [], program_for(system))
    control.ground([("base", [])])
    models = []
    with control.solve(yield_=True) as handle:
        for model in handle:
            interpreted = {"eligible": set(), "path": set(), "assign": set()}
            for symbol in model.symbols(shown=True):
                interpreted[symbol.name].add(tuple(arg.string for arg in symbol.arguments))
            models.append(interpreted)
    return models


def python_expected(system):
    candidates, _ = candidate_map(system)
    eligible = {(actor, task) for task, actors in candidates.items() for actor in actors}
    paths, _ = dependency_paths(system)
    paths = {(fact[1], fact[2]) for fact in paths if fact[0] == "path"}
    plans, _ = generate_plans(system, candidates)
    assignments = {tuple(sorted(plan["assignment"].items())) for plan in plans}
    return eligible, paths, assignments


def main():
    for name, system in SYSTEMS.items():
        models = solve(system)
        expected_eligible, expected_paths, expected_plans = python_expected(system)
        assert models, f"clingo found no arrangements for {name}"
        assert {frozenset(m["eligible"]) for m in models} == {frozenset(expected_eligible)}
        assert {frozenset(m["path"]) for m in models} == {frozenset(expected_paths)}
        actual_plans = {tuple(sorted((task, actor) for actor, task in m["assign"])) for m in models}
        assert actual_plans == expected_plans, (name, actual_plans, expected_plans)
        print(f"{name}: clingo {clingo.__version__} agrees on {len(models)} arrangements, eligibility, and dependency closure")

    impossible = copy.deepcopy(SYSTEMS["microgrid"])
    impossible["capacity"]["sol"] = 0
    assert generate_plans(impossible, candidate_map(impossible)[0])[0] == []
    assert solve(impossible) == []
    print("capacity-zero case: both engines report no feasible arrangement")
    print("PASS: independent clingo results match the prototype on all checked outputs")


if __name__ == "__main__":
    main()
