#!/usr/bin/env python3
"""Re-use the in-rule lab's native-kernel C matrix for selected cases.

This is not a gen-spec board implementation or a validation of the proxy wire.
The upstream lab builds variants by patching v0.1c in memory; its grants are
authority grants, not an implementation of the proposed request transport.
"""
import importlib
import json
import shutil
import sys
import tempfile
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[2]
    saved_lab = next((root / 'labs').glob('2026-12-13-in-act-authority-variants-*/files/experiments/in-rule-variants'))
    # Recreate the upstream lab's expected working-folder shape temporarily:
    # saved lab copies resolve their repository root relative to experiments/.
    temp = tempfile.TemporaryDirectory(prefix='stream-f1-native-c-')
    temporary_root = Path(temp.name)
    lab = temporary_root / 'experiments/in-rule-variants'
    shutil.copytree(saved_lab, lab, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
    (temporary_root / 'kernel').symlink_to(root / 'kernel', target_is_directory=True)
    for path in (lab, root/'kernel/v0.1c/bridge', root/'kernel/v0.1c/kernel',
                 root/'kernel/v0.1c/wire', root/'kernel/v0.1c/cli'):
        sys.path.insert(0, str(path))
    variant = importlib.import_module('variant_kernel')
    # The upstream script normally lives in an opened lab working folder.
    # Its saved copy is nested under labs/, so locate the original kernel here.
    variant.SRC = root / 'kernel/v0.1c/kernel/kernel01c.py'
    matrix = importlib.import_module('in_matrix')
    world = matrix.build_world()
    cases = [('foreign_member_no_grant', 'P', 'Q', 'none', 'refused 705'),
             ('foreign_member_granted', 'P', 'Q', 'member', 'accepted'),
             ('foreign_boundary_no_grant', 'Q', 'P', 'none', 'refused 705'),
             ('foreign_boundary_granted', 'Q', 'P', 'boundary', 'accepted'),
             ('both_foreign_one_grant', 'Q', 'Q', 'boundary', 'refused 705'),
             ('both_foreign_both_grants', 'Q', 'Q', 'both', 'accepted')]
    out = {}
    for name, boundary, member, grants, expected in cases:
        result = matrix.run_situation(world, boundary, member, grants, ('C',))['C']
        assert result['verdict'] == expected, (name, result)
        assert result['legal'][0] == ('legal' if expected == 'accepted' else 'illegal'), (name, result)
        out[name] = result
    print(json.dumps({'cases':out, 'qualification':
        'C-patched v0.1c and Legal() agree on these fixtures; no proof of '
        'gen-spec lifecycle, request delivery, auto-acceptance or proxy byte equivalence'},
        indent=2, sort_keys=True))
    temp.cleanup()


if __name__ == '__main__':
    main()
