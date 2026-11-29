"""Run phase2_cegar.py for every T in the 30-degree wedge with 2 <= hexdist <= K+1.
Usage: python phase2_driver.py K [parallel] [seconds] [workers]"""
import sys, subprocess, json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

HERE = Path(__file__).parent
PY = sys.executable
K = int(sys.argv[1]); par = int(sys.argv[2]) if len(sys.argv) > 2 else 2
sec = sys.argv[3] if len(sys.argv) > 3 else '1700'; wk = sys.argv[4] if len(sys.argv) > 4 else '6'
Ts = [(i, j) for i in range(0, K + 2) for j in range(0, i + 1) if 2 <= max(i, j, i + j) <= K + 1]


def run(T):
    out = f'K{K}-ell-T{T[0]}{T[1]}'
    subprocess.run([PY, 'phase2_cegar.py', '--K', str(K), '--T', str(T[0]), str(T[1]), '--seconds', sec,
                    '--workers', wk, '--ellipse', '--out', out], cwd=HERE, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
    r = json.loads((HERE / f'phase2-search-{out}.json').read_text())
    line = dict(T=T, status=r['status'], iterations=r['iterations'], cuts=r['cuts'], candidates=r['candidates'], seconds=r['total_seconds'])
    print(json.dumps(line), flush=True)
    return line


with ThreadPoolExecutor(par) as ex:
    res = list(ex.map(run, Ts))
(HERE / f'phase2-summary-K{K}-ellipse.json').write_text(json.dumps(res, indent=1))
