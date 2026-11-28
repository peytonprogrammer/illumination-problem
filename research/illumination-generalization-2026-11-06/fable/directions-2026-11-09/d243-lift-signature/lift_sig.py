"""Lit lift types for interior same-class pairs. Usage: lift_sig.py jobs.txt skip every out_prefix"""
import sys, time, multiprocessing as mp
from itertools import combinations
sys.path.insert(0, '../d242-transitivity'); sys.path.insert(0, '../d239-lattice-lines')
import lines as L
from census_wall import DIRS, LEVELS

def types(cells, kinds, S, T, B, K):
    out = set()
    for P, Q in DIRS[B]:
        for sx in ((1, -1) if P else (1,)):
            for sy in ((1, -1) if Q else (1,)):
                x, y, a, b = S[0], S[1], sx, sy
                for k in range(K):
                    x, y, a, b = L.step(cells, x, y, a, b, P, Q)
                    t = kinds.get((x, y), 'C')
                    if t == 'C': break
                    if (x, y) == T:
                        out.add((a != sx, b != sy))
                        if len(out) == 4: return out
                    if t == 'V': a = -a
                    elif t == 'H': b = -b
    return out

def work(args):
    line, skip = args
    f = line.split(); v = list(map(int, f[skip:])); recs = [v[k:k + 6] for k in range(0, len(v), 6)]
    idx = {}
    for i, c in enumerate(recs):
        if (c[0], c[1]) in idx: return None
        idx[(c[0], c[1])] = i
    cells = set(idx)
    for c in recs:
        for d, (dx, dy) in enumerate(((1, 0), (0, 1), (-1, 0), (0, -1))):
            if idx.get((c[0] + dx, c[1] + dy), -1) != c[2 + d]: return None
    pts = {(x + dx, y + dy) for (x, y) in cells for dx in (0, 1) for dy in (0, 1)}
    kinds = {}; W = 0
    for p in pts:
        c = [(p[0] - 1, p[1] - 1) in cells, (p[0], p[1] - 1) in cells, (p[0] - 1, p[1]) in cells, (p[0], p[1]) in cells]
        if sum(c) == 2 and (c[0] and c[3] or c[1] and c[2]): return None
        k = L.kind(cells, *p); kinds[p] = k; W += (k == 'C')
    I = sorted(p for p in pts if kinds[p] == 'I'); rows = []
    for s, t in combinations(I, 2):
        if (s[0] - t[0]) % 2 or (s[1] - t[1]) % 2: continue
        got = set(); lvl = 0
        for B, K in LEVELS:
            got |= types(cells, kinds, s, t, B, K); lvl = B
            if len(got) == 4: break
        sig = ''.join('1' if ty in got else '0' for ty in ((False, False), (True, False), (False, True), (True, True)))
        rows.append((W, len(recs), sig, lvl, s, t))
    return rows, line.strip()

if __name__ == '__main__':
    path, skip, every, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    t0 = time.time(); tally = {}; n = 0
    with mp.Pool(12) as pool, open(path) as fh, open(out + '.rows.tsv', 'w') as fo:
        jobs = ((l, skip) for i, l in enumerate(fh) if l.strip() and i % every == 0)
        for r in pool.imap_unordered(work, jobs, chunksize=100):
            if r is None: continue
            n += 1
            for row in r[0]:
                key = (row[0], row[2].count('0')); tally[key] = tally.get(key, 0) + 1
                if row[2] != '1111': fo.write('\t'.join(map(str, row)) + '\t' + r[1] + '\n')
    print(out, 'rooms', n, 'seconds %.0f' % (time.time() - t0))
    print('W  pairs by number of unreached lifts (0..4)')
    for W in sorted({k[0] for k in tally}): print(W, [tally.get((W, j), 0) for j in range(5)])
