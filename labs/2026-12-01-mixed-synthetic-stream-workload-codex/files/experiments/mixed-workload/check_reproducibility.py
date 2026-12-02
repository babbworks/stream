import contextlib
import hashlib
import io
import tempfile
from pathlib import Path
from generate import generate

with tempfile.TemporaryDirectory() as temp:
    root=Path(temp)
    with contextlib.redirect_stdout(io.StringIO()):
        generate(root/'a',20261201,40)
        generate(root/'b',20261201,40)
        generate(root/'c',20261202,40)
    def digest(p): return hashlib.sha256((root/p/'workshop.stream').read_bytes()).hexdigest()
    assert digest('a')==digest('b')
    assert digest('a')!=digest('c')
print('PASS: same seed regenerates identical log; a different seed changes it')
