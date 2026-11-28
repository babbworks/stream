"""Mark/boundary derivation experiment; not the STREAM runtime or wire format."""
from dataclasses import dataclass
import json
from pathlib import Path
import sys

MAX_OCCURRENCES = 64
MAX_STEPS = 256
MAX_INPUT_BYTES = 65536
PROFILES = ("mark-boundary-v0", "mark-boundary-v1")


class Rejected(ValueError):
    pass


@dataclass(frozen=True)
class Node:
    kind: str
    children: tuple[int, ...] = ()


@dataclass(frozen=True)
class State:
    nodes: tuple[Node, ...] = ()
    roots: tuple[int, ...] = ()

    def has(self, ref):
        return type(ref) is int and 1 <= ref <= len(self.nodes)

    def parents(self):
        return {child: parent for parent, node in enumerate(self.nodes, 1)
                for child in node.children}

    def inside(self, item, boundary):
        if not self.has(item) or not self.has(boundary):
            return {"value": "undefined", "reason": "unborn_or_invalid_reference"}
        if self.nodes[boundary - 1].kind != "boundary":
            return {"value": "undefined", "reason": "target_is_not_a_boundary"}
        parents = self.parents()
        path = [item]
        current = item
        while current in parents:
            current = parents[current]
            path.append(current)
            if current == boundary:
                return {"value": True, "path": path}
        return {"value": False, "path_to_root": path}

    def shape(self, ref):
        if not self.has(ref):
            raise Rejected("invalid_reference")
        node = self.nodes[ref - 1]
        if node.kind == "mark":
            return "*"
        return "(" + "".join(self.shape(child) for child in node.children) + ")"

    def snapshot(self):
        parents = self.parents()
        contained = []
        for item in range(1, len(self.nodes) + 1):
            for boundary, node in enumerate(self.nodes, 1):
                if node.kind == "boundary":
                    result = self.inside(item, boundary)
                    if result["value"] is True:
                        contained.append({"item": item, "boundary": boundary,
                                          "witness": result["path"]})
        return {
            "occurrences": [
                {"ref": i, "constructor": n.kind, "children": list(n.children)}
                for i, n in enumerate(self.nodes, 1)
            ],
            "roots": list(self.roots),
            "spelling": "".join(self.shape(root) for root in self.roots),
            "direct_parent": [[child, parents[child]] for child in sorted(parents)],
            "strict_containment": contained,
        }


def relocate(state, expression):
    """One explicit new law: reattach an existing subtree, preserving its IDs."""
    if set(expression) != {"op", "item", "source", "target", "index"}:
        raise Rejected("unexpected_or_missing_fields")
    item, source, target, index = (expression[x] for x in ("item", "source", "target", "index"))
    if not state.has(item):
        raise Rejected("invalid_item_reference")
    for name, ref in (("source", source), ("target", target)):
        if ref is not None:
            if not state.has(ref):
                raise Rejected(f"invalid_{name}_reference")
            if state.nodes[ref - 1].kind != "boundary":
                raise Rejected(f"{name}_is_not_a_boundary")
    if state.parents().get(item) != source:
        raise Rejected("source_mismatch")
    if source == target:
        raise Rejected("same_container_relocation_not_supported")
    if target == item or (target is not None and state.inside(target, item)["value"] is True):
        raise Rejected("cycle")
    destination = state.roots if target is None else state.nodes[target - 1].children
    if type(index) is not int or not 0 <= index <= len(destination):
        raise Rejected("invalid_insertion_index")

    nodes, roots = list(state.nodes), state.roots
    if source is None:
        roots = tuple(x for x in roots if x != item)
    else:
        children = tuple(x for x in nodes[source - 1].children if x != item)
        nodes[source - 1] = Node("boundary", children)
    children = destination[:index] + (item,) + destination[index:]
    if target is None:
        roots = children
    else:
        nodes[target - 1] = Node("boundary", children)
    return State(tuple(nodes), roots)


def membership_effects(before, after):
    """Compare strict membership; never substitute false for an unborn referent."""
    changes, newly_defined, unchanged = [], [], 0
    for boundary, node in enumerate(after.nodes, 1):
        if node.kind != "boundary":
            continue
        for item in range(1, len(after.nodes) + 1):
            old, new = before.inside(item, boundary), after.inside(item, boundary)
            if old["value"] == "undefined":
                newly_defined.append({"item": item, "boundary": boundary,
                                      "before": "undefined", "after": new["value"], "delta": None})
            elif old["value"] != new["value"]:
                changes.append({"item": item, "boundary": boundary,
                                "before": old["value"], "after": new["value"],
                                "delta": int(new["value"]) - int(old["value"])})
            else:
                unchanged += 1
    return {"changes": changes, "newly_defined": newly_defined,
            "unchanged_defined_pairs": unchanged}


def step(state, expression, profile="mark-boundary-v0"):
    """Pure step: a rejected expression cannot mutate the input state."""
    if profile not in PROFILES:
        raise Rejected("unsupported_profile")
    if type(expression) is not dict:
        raise Rejected("expression_must_be_object")
    op = expression.get("op")
    if op == "relocate" and profile == "mark-boundary-v1":
        return relocate(state, expression)
    if op not in ("mark", "enclose"):
        raise Rejected("unsupported_constructor")
    fields = {"op"} if op == "mark" else {"op", "children"}
    if set(expression) != fields:
        raise Rejected("unexpected_or_missing_fields")
    if len(state.nodes) >= MAX_OCCURRENCES:
        raise Rejected("occurrence_limit")
    ref = len(state.nodes) + 1
    if op == "mark":
        return State(state.nodes + (Node("mark"),), state.roots + (ref,))
    raw = expression["children"]
    if type(raw) is not list or any(type(x) is not int for x in raw):
        raise Rejected("children_must_be_integer_references")
    children = tuple(raw)
    if len(set(children)) != len(children):
        raise Rejected("duplicate_child")
    if any(not state.has(x) for x in children):
        raise Rejected("unknown_or_forward_reference")
    if any(x not in state.roots for x in children):
        raise Rejected("child_is_not_a_root")
    if children:
        start = state.roots.index(children[0])
        if state.roots[start:start + len(children)] != children:
            raise Rejected("children_must_be_contiguous_and_ordered")
        roots = state.roots[:start] + (ref,) + state.roots[start + len(children):]
    else:
        roots = state.roots + (ref,)
    return State(state.nodes + (Node("boundary", children),), roots)


def run(document):
    if type(document) is not dict or set(document) not in ({"steps"}, {"profile", "steps"}):
        raise Rejected("document_requires_only_steps_and_optional_profile")
    profile = document.get("profile", "mark-boundary-v0")
    if profile not in PROFILES:
        raise Rejected("unsupported_profile")
    if type(document["steps"]) is not list:
        raise Rejected("steps_must_be_array")
    step_limit = MAX_OCCURRENCES if profile == "mark-boundary-v0" else MAX_STEPS
    if len(document["steps"]) > step_limit:
        raise Rejected("trace_limit")
    state = State()
    trace = []
    for ordinal, expression in enumerate(document["steps"], 1):
        before = state
        try:
            state = step(before, expression, profile)
        except Rejected as exc:
            trace.append({"ordinal": ordinal, "input": expression,
                          "outcome": "rejected", "reason": str(exc),
                          "membership_effects": membership_effects(before, before),
                          "before": before.snapshot(), "after": before.snapshot()})
            return {"accepted": False, "profile": profile, "trace": trace}
        trace.append({"ordinal": ordinal, "input": expression, "outcome": "accepted",
                      "new_reference": len(state.nodes) if len(state.nodes) > len(before.nodes) else None,
                      "membership_effects": membership_effects(before, state),
                      "before": before.snapshot(), "after": state.snapshot()})
    return {"accepted": True, "profile": profile, "trace": trace}


def main():
    if len(sys.argv) != 2:
        print("usage: checker.py TRACE.json", file=sys.stderr)
        return 2
    try:
        with Path(sys.argv[1]).open("rb") as stream:
            data = stream.read(MAX_INPUT_BYTES + 1)
        if len(data) > MAX_INPUT_BYTES:
            raise Rejected("input_byte_limit")
        document = json.loads(data)
        report = run(document)
    except (OSError, ValueError, RecursionError) as exc:
        print(json.dumps({"accepted": False, "input_error": str(exc)}, sort_keys=True))
        return 2
    print(json.dumps(report, sort_keys=True, indent=2))
    return 0 if report["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
