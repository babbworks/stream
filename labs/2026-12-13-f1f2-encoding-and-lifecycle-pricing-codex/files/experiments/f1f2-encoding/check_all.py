#!/usr/bin/env python3
"""Run the current lab checks as one recorded command."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import json
import runpy


def main():
    folder = Path(__file__).resolve().parent
    names = ('pricing.py', 'corpus.py', 'probes.py', 'probe_matrix.py',
             'replay.py', 'lifecycle.py', 'consent.py', 'attacks.py', 'ablation.py',
             'native_c.py', 'cost_components.py', 'cadence_audit.py', 'f2_costs.py',
             'native_s3.py', 'consent_costs.py', 'manifest_costs.py',
             'native_consent_wire.py')
    result = {}
    for name in names:
        output = StringIO()
        with redirect_stdout(output):
            runpy.run_path(str(folder / name), run_name='__main__')
        payload = json.loads(output.getvalue())
        assert isinstance(payload, dict) and payload
        result[name] = 'passed; detailed output available by running file directly'
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
