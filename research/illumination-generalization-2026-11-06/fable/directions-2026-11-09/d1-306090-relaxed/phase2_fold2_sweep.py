"""Sweep phase2_fold2.py over T within hex distance <= DMAX, all 6 mirror lines l2, both sides."""
import sys, subprocess, json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

HERE = Path(__file__).parent
PY = sys.executable
DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 4; RADIUS = sys.argv[2] if len(sys.argv) > 2 else '5'
LINES = [(1, 0), (1, 1), (-1, 1), (0, 1), (3, 1), (-3, 1)]
# Reflections in l1 (x-axis) and in the y-axis fix S and l1 and permute LINES, so they map
# fold rooms to fold rooms. One T per orbit suffices: y >= 0 and x >= 0, i.e. j >= 0, 2i + j >= 0.
jobs = [((i, j), d, s) for i in range(-DMAX, DMAX+1) for j in range(0, DMAX+1)
        if 1 <= max(abs(i), abs(j), abs(i+j)) <= DMAX and 2*i + j >= 0 for d in LINES for s in (0, 1)]


def run(job):
    (i, j), d, s = job; out = f'T{i}_{j}-l{d[0]}_{d[1]}-s{s}'
    f = HERE / f'phase2-fold2-{out}.json'
    if not f.exists(): subprocess.run([PY, 'phase2_fold2.py', '--T', str(i), str(j), '--l2', str(d[0]), str(d[1]), '--side', str(s),
                    '--radius', RADIUS, '--seconds', '300', '--workers', '3', '--out', out], cwd=HERE,
                   stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
    r = json.loads(f.read_text()) if f.exists() else dict(status='CRASH')
    if r.get('status') == 'INFEASIBLE': f.unlink()  # keep only feasible / unresolved runs on disk
    return dict(T=[i, j], l2=list(d), side=s, status=r['status'], WQ=r.get('WQ'), bound=r.get('bound'), file=f.name)


with ThreadPoolExecutor(4) as ex:
    res = list(ex.map(run, jobs))
summary = dict(dmax=DMAX, radius=int(RADIUS), runs=len(res),
               status_counts={s: sum(r['status'] == s for r in res) for s in {r['status'] for r in res}},
               min_WQ=min((r['WQ'] for r in res if r['WQ'] is not None), default=None),
               feasible=sorted([r for r in res if r['WQ'] is not None], key=lambda r: r['WQ']),
               unresolved=[r for r in res if r['status'] not in ('OPTIMAL', 'INFEASIBLE')])
(HERE / f'phase2-fold2-sweep-d{DMAX}-r{RADIUS}.json').write_text(json.dumps(summary, indent=1))
print(json.dumps({k: v for k, v in summary.items() if k != 'feasible'}), json.dumps(summary['feasible'][:8]))
