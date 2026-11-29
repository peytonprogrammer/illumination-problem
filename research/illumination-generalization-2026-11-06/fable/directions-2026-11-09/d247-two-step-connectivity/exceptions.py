"""Lit same-class pairs with no two-step chord at P, Q <= 40: retry at 150, and report the shortest chord found."""
import sys, multiprocessing as mp
from math import gcd
sys.path.insert(0, '../d239-lattice-lines'); sys.path.insert(0, '../d242-transitivity')
import lines as L, census_wall as C, twostep as T
C.DIRS[150] = sorted(((P, Q) for P in range(151) for Q in range(151) if gcd(P, Q) == 1), key=lambda d: (d[0] + d[1], d))

def work(args):
    line, skip = args
    f = line.split(); v = list(map(int, f[skip:])); recs = [v[k:k + 6] for k in range(0, len(v), 6)]
    cells = {(r[0], r[1]) for r in recs}
    pts = {(x + dx, y + dy) for (x, y) in cells for dx in (0, 1) for dy in (0, 1)}
    kinds = {p: L.kind(cells, *p) for p in pts}
    W = sum(k == 'C' for k in kinds.values()); out = []
    for c in range(4):
        P = sorted(p for p in pts if kinds[p] != 'C' and C.CLS.index((p[0] % 2, p[1] % 2)) == c)
        if len(P) < 2: continue
        tg = set(P); adj = {s: C.trace(cells, kinds, s, tg - {s}, 40, 2, False) for s in P}
        comp = T.comps(P, [(s, t) for s in P for t in adj[s]])
        for i, s in enumerate(P):
            for t in P[i + 1:]:
                if comp[s] == comp[t] and t not in adj[s] and s not in adj[t]:
                    big = t in C.trace(cells, kinds, s, {t}, 150, 2, False) or s in C.trace(cells, kinds, t, {s}, 150, 2, False)
                    k = next((K for K in (4, 6, 8, 12, 20) if t in C.trace(cells, kinds, s, {t}, 40, K, False) or s in C.trace(cells, kinds, t, {s}, 40, K, False)), None)
                    out.append((W, len(cells), len(P), s, t, kinds[s] + kinds[t], big, k))
    return out

if __name__ == '__main__':
    tally = {}
    with mp.Pool(12) as pool, open('../d242-transitivity/c3_le12.jobs.txt') as fh:
        for r in pool.imap_unordered(work, ((l, 2) for l in fh if l.strip()), chunksize=100):
            for row in r:
                key = (row[0], row[2], row[6], row[7]); tally[key] = tally.get(key, 0) + 1
    print('(W, marks in class, two-step at 150, smallest step bound with a chord at 40): pairs')
    for k in sorted(tally, key=str): print(k, tally[k])
