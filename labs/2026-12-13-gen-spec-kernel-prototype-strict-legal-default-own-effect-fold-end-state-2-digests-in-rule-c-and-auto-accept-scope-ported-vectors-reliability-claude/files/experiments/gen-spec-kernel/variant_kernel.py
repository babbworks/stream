"""Native-kernel variants of the in-act authority rule, made by patching a copy of v0.1c's source in memory.

Nothing under the repository is modified. A = v0.1c unchanged. B = authority over the member only.
C = over both. The patch touches exactly two places in Kernel.submit: the boundary check that runs
for every committed in act, and the O=1 branch that re-runs the same boundary check for in acts.
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "kernel/v0.1c/kernel/kernel01c.py"

BOUNDARY = '''        if rel == "in" and committed and D == 0 and "o" in slots and not self._root(actor) \\
                and not self._owns(actor, slots["o"], births):
            res, g = self._holds(actor, slots["o"], [c], None, births)
            if res != "ok":
                raise Refusal(705, "no authority over the boundary")
            used_grant = used_grant or g
'''
MEMBER = '''        if rel == "in" and committed and D == 0 and "s" in slots and not self._root(actor) \\
                and not self._owns(actor, slots["s"], births):
            res, g = self._holds(actor, slots["s"], [c], None, births)
            if res != "ok":
                raise Refusal(705, "no authority over the member")
            used_grant = used_grant or g
'''
O_IN = '''            elif rel == "in":
                if self._root(actor) or ("o" in slots and self._owns(actor, slots["o"], births)):
                    res = "ok"
                else:
                    res, used_grant = self._holds(actor, slots.get("o"), [c], None, births)
'''
O_IN_DONE = '''            elif rel == "in":
                if D == 0:
                    res = "ok"        # variant: the in-act checks already ran above
                elif self._root(actor) or ("o" in slots and self._owns(actor, slots["o"], births)):
                    res = "ok"        # D=1 (withdrawal) keeps v0.1c's boundary check in every variant
                else:
                    res, used_grant = self._holds(actor, slots.get("o"), [c], None, births)
'''


# C1: the same rule as C with no new check. The boundary check above stays; the O=1 branch, which in v0.1c repeats the
# boundary check for in acts, is retargeted to the member (as it already is for is and to).
O_IN_C1 = '''            elif rel == "in":
                if D == 1:
                    if self._root(actor) or ("o" in slots and self._owns(actor, slots["o"], births)):
                        res = "ok"
                    else:
                        res, used_grant = self._holds(actor, slots.get("o"), [c], None, births)
                elif self._root(actor) or self._owns(actor, slots["s"], births):
                    res = "ok"
                else:
                    res, used_grant = self._holds(actor, slots["s"], [c], None, births)
'''


def build(variant):
    text = SRC.read_text(encoding="utf-8")
    if variant == "C1":
        assert text.count(O_IN) == 1, "v0.1c source changed; patch needs review"
        text = text.replace(O_IN, O_IN_C1)
    elif variant != "A":
        assert text.count(BOUNDARY) == 1 and text.count(O_IN) == 1, "v0.1c source changed; patch needs review"
        new = {"B": MEMBER, "C": BOUNDARY + MEMBER}[variant]
        text = text.replace(BOUNDARY, new).replace(O_IN, O_IN_DONE)
    name = f"kernel01c_variant_{variant}"
    spec = importlib.util.spec_from_loader(name, loader=None)
    mod = importlib.util.module_from_spec(spec)
    mod.__file__ = str(SRC)
    sys.modules[name] = mod
    exec(compile(text, f"<{name}>", "exec"), mod.__dict__)
    import kernel01c as real
    mod.Refusal = real.Refusal      # one exception class, so callers that catch k01c.Refusal still work
    return mod
