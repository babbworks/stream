"""Build creation.html, the paced replay of S0-S9 and N1-N9, from seed.py and label_sources.json.

    python3 -I kernel/v0.1c2/seed/a1/make_page.py
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import seed  # noqa: E402
import labels  # noqa: E402  (computes the pack hash; writes nothing on import)

src = json.loads((HERE / "label_sources.json").read_text(encoding="utf-8"))
pack = labels.HASH
data = {"trace": seed.TRACE, "relations": [list(r) for r in seed.RELATIONS], "stems": src["stems"],
        "roots": src["roots"], "verbs": src["verbs"], "pack": pack}
page = (HERE / "creation.template.html").read_text(encoding="utf-8").replace(
    "__DATA__", json.dumps(data, separators=(",", ":")))
(HERE / "creation.html").write_text(page, encoding="utf-8")
print(hashlib.sha256(page.encode()).hexdigest())
