"""Diameter of the two-step graph E2 (P, Q <= 40) inside each block-set class.  Usage: diameter.py jobs.txt skip every"""
import sys, multiprocessing as mp
sys.path.insert(0, '../d239-lattice-lines'); sys.path.insert(0, '../d242-transitivity')
import lines as L, census_wall as C, twostep as T

def work(args):
    line, skip = args
    f = line.split(); v = list(map(int, f[skip:])); recs = [v[k:k + 6] for k in range(0, len(v), 6)]
    if T.work(args) is None: return None
    cells = {(r[0], r[1]) for r in recs}
    pts = {(x + dx, y + dy) for (x, y) in cells for dx in (0, 1) for dy in (0, 1)}
    kinds = {p: L.kind(cells, *p) for p in pts}
    W = sum(k == 'C' for k in kinds.values()); out = []
    for c in range(4):
        P = sorted(p for p in pts if kinds[p] != 'C' and C.CLS.index((p[0] % 2, p[1] % 2)) == c)
        if len(P) < 2: continue
        tg = set(P); adj = {s: C.trace(cells, kinds, s, tg - {s}, 40, 2, False) for s in P}
        for s in P:
            for t in adj[s]: adj[t].add(s)
        diam = 0; pairs = direct = 0
        for s in P:
            dist = {s: 0}; q = [s]
            for u in q:
                for w in adj[u]:
                    if w not in dist: dist[w] = dist[u] + 1; q.append(w)
            diam = max(diam, max(dist.values()))
            pairs += len(dist) - 1; direct += len(adj[s])
        out.append((W, diam, pairs // 2, direct // 2))
    return out

if __name__ == '__main__':
    path, skip, every = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    tally = {}; pairs = direct = 0
    with mp.Pool(12) as pool, open(path) as fh:
        for r in pool.imap_unordered(work, ((l, skip) for i, l in enumerate(fh) if l.strip() and i % every == 0), chunksize=100):
            if r is None: continue
            for W, diam, p, d in r:
                tally[diam] = tally.get(diam, 0) + 1; pairs += p; direct += d
    print(path.split('/')[-1] if 'c3' in path else 'd237 stride', 'classes by E2 diameter:', dict(sorted(tally.items())), '| connected pairs', pairs, 'with a direct two-step chord', direct, '(%.2f%%)' % (100 * direct / pairs))
