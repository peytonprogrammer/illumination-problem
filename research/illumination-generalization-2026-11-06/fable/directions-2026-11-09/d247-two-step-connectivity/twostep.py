"""E2* against P: do two-step chords generate the block-set classes?  Usage: twostep.py jobs.txt skip every out_prefix"""
import sys, time, multiprocessing as mp
from math import gcd
sys.path.insert(0, '../d239-lattice-lines'); sys.path.insert(0, '../d242-transitivity')
import lines as L, foldtest as F, fp
import census_wall as C
for B in (2, 4):  # 12 and 40 come from census_wall
    C.DIRS[B] = sorted(((P, Q) for P in range(B + 1) for Q in range(B + 1) if gcd(P, Q) == 1), key=lambda d: (d[0] + d[1], d))
BS = (2, 4, 12, 40)

def comps(P, edges):
    par = {p: p for p in P}
    def f(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for s, t in edges: par[f(s)] = f(t)
    return {p: f(p) for p in P}

def work(args):
    line, skip = args
    f = line.split(); v = list(map(int, f[skip:])); recs = [v[k:k + 6] for k in range(0, len(v), 6)]; n = len(recs)
    idx = {}
    for i, c in enumerate(recs):
        if (c[0], c[1]) in idx: return None
        idx[(c[0], c[1])] = i
    cells = set(idx)
    for i, c in enumerate(recs):
        for d, (dx, dy) in enumerate(((1, 0), (0, 1), (-1, 0), (0, -1))):
            if idx.get((c[0] + dx, c[1] + dy), -1) != c[2 + d]: return None
    pts = {(x + dx, y + dy) for (x, y) in cells for dx in (0, 1) for dy in (0, 1)}
    kinds = {}; W = 0
    for p in pts:
        c = [(p[0] - 1, p[1] - 1) in cells, (p[0], p[1] - 1) in cells, (p[0] - 1, p[1]) in cells, (p[0], p[1]) in cells]
        if sum(c) == 2 and (c[0] and c[3] or c[1] and c[2]): return None
        k = L.kind(cells, *p); kinds[p] = k; W += (k == 'C')
    gens, _ = F.perms(recs)
    out = []
    for c in range(4):
        P = sorted(p for p in pts if kinds[p] != 'C' and C.CLS.index((p[0] % 2, p[1] % 2)) == c)
        if len(P) < 2: continue
        pairs = [(i, g[i]) for x in range(4) if x != c for g in [gens[x]] for i in range(n) if g[i] != i and g[g[i]] == i]
        part = fp.partition_from(gens, n, pairs) if pairs else tuple(range(n))
        blk = {p: frozenset(part[idx[q]] for q in ((p[0] - 1, p[1] - 1), (p[0], p[1] - 1), (p[0] - 1, p[1]), (p[0], p[1])) if q in idx) for p in P}
        pc = comps(P, [(s, t) for i, s in enumerate(P) for t in P[i + 1:] if blk[s] & blk[t]])
        npc = len(set(pc.values())); tg = set(P); first = None; ncs = []
        for B in BS:
            if B == 40 and first is not None: break     # the large bound only when 12 falls short
            edges = [(s, t) for s in P for t in C.trace(cells, kinds, s, tg - {s}, B, 2, False)]
            ec = comps(P, edges); nc = len(set(ec.values())); ncs.append(nc)
            if nc == npc and first is None: first = B
        out.append((W, n, c, len(P), npc, tuple(ncs), first))
    return out, line.strip()

if __name__ == '__main__':
    path, skip, every, pre = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    t0 = time.time(); tally = {}; rooms = emb = bad = 0
    with mp.Pool(12) as pool, open(path) as fh, open(pre + '.fail.tsv', 'w') as fo:
        jobs = ((l, skip) for i, l in enumerate(fh) if l.strip() and i % every == 0)
        for r in pool.imap_unordered(work, jobs, chunksize=100):
            rooms += 1
            if r is None: continue
            emb += 1; rows, line = r; roombad = False
            for W, n, c, m, npc, ncs, first in rows:
                key = (W, first if first else 'none'); tally[key] = tally.get(key, 0) + 1
                if first is None:
                    roombad = True; fo.write('%d\t%d\t%d\t%d\t%d\t%s\t%s\n' % (W, n, c, m, npc, ncs, line))
            bad += roombad
    print(pre, 'discs', rooms, 'embedded', emb, 'rooms with a class where E2* < P at B=40:', bad, 'seconds %.0f' % (time.time() - t0))
    agg = {}
    for (W, first), v in tally.items(): agg[first] = agg.get(first, 0) + v
    print('  classes by smallest direction bound with E2* = P:', {k: agg[k] for k in sorted(agg, key=str)})
    for k in sorted(tally, key=str): print('  ', k, tally[k])
