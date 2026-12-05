#!/usr/bin/env python3
"""Build a portable architecture reader from the lab's generated CSVs."""
import argparse
import csv
import json
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument('--architecture', required=True, type=Path)
parser.add_argument('--output', type=Path, default=Path(__file__).with_name('index.html'))
args = parser.parse_args()
tables = {}
for name, filename in {'Components': 'components.merged', 'Exchanges': 'exchanges', 'Records': 'records', 'Contracts': 'contracts', 'Roles': 'roles', 'Lifecycles': 'lifecycles', 'Overlaps': 'overlaps', 'Warnings': 'problems'}.items():
    with (args.architecture / (filename + '.csv')).open(encoding='utf-8', newline='') as f:
        tables[name] = list(csv.DictReader(f))
data = json.dumps(tables, ensure_ascii=False).replace('<', '\\u003c')
template = Path(__file__).with_name('template.html').read_text(encoding='utf-8')
args.output.write_text(template.replace('/* DATA */', 'const data = ' + data + ';'), encoding='utf-8')
print(f'Wrote {args.output} with {sum(map(len, tables.values()))} rows')
