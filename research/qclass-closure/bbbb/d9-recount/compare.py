"""Compare every bin, including zero bins, with both stored d9 eligibility tallies."""
import csv
import json
import sys
from pathlib import Path

source = Path(__file__).resolve().parents[3] / 'illumination-generalization-2026-11-06/fable/directions-2026-11-09/d9-census-w22/census_totals.json'
expected = json.loads(source.read_text())['per_W_area']
with open(sys.argv[1]) as stream:
    rows = list(csv.DictReader(stream, delimiter='\t'))
actual = {(int(row['area']), int(row['walls'])): tuple(int(row[c]) for c in ('rooms','eligible','pairs')) for row in rows}
assert len(actual) == len(rows)
limit = int(sys.argv[2])
for area in range(1,limit+1):
    total = [0,0,0]
    for w in range(4,23,2):
        d = expected.get(f'{w},{area}', {})
        ref = tuple(d.get(c,0) for c in ('rooms','eligible','pairs'))
        assert ref[1] == d.get('eligible_enum',0)
        got = actual.get((area,w),(0,0,0))
        if got != ref:
            sys.exit(f'FAIL {area=} {w=} {got=} {ref=}')
        total = [x+y for x,y in zip(total,got)]
    print(area,*total,sep='\t')
print(f'PASS {10*limit} bins, including zeros')
