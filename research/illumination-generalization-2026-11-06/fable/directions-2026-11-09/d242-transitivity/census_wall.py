"""Certificate test and bounded tracing with wall marks on embedded census discs.
Usage: census_wall.py jobs.txt skip every out_prefix"""
import sys, time, multiprocessing as mp
from math import gcd
from itertools import combinations
sys.path.insert(0, '../d239-lattice-lines')
import lines as L, foldtest as F, fp
CLS = fp.CLS
LEVELS = [(12, 6), (40, 12), (100, 20)]
DIRS = {}
for B, K in LEVELS:
    DIRS[B] = sorted(((P, Q) for P in range(B + 1) for Q in range(B + 1) if gcd(P, Q) == 1), key=lambda d: (d[0] + d[1], d))

def trace(cells, kinds, S, targets, B, K, graze):
    """targets reached from S by lattice chords; stops early when all are reached."""
    out = set(); ks = kinds[S]; need = len(targets)
    for P, Q in DIRS[B]:
        for sx in ((1, -1) if P else (1,)):
            for sy in ((1, -1) if Q else (1,)):
                if ks != 'I':
                    if P and Q:
                        if (S[0] - (sx < 0), S[1] - (sy < 0)) not in cells: continue
                    elif Q == 0:
                        if ks == 'H':
                            if not graze: continue
                        elif not ((S[0] - (sx < 0), S[1]) in cells and (S[0] - (sx < 0), S[1] - 1) in cells): continue
                    else:
                        if ks == 'V':
                            if not graze: continue
                        elif not ((S[0], S[1] - (sy < 0)) in cells and (S[0] - 1, S[1] - (sy < 0)) in cells): continue
                x, y, a, b = S[0], S[1], sx, sy
                for k in range(1, K + 1):
                    x, y, a, b = L.step(cells, x, y, a, b, P, Q)
                    t = kinds.get((x, y), 'C')
                    if t == 'C': break
                    if (x, y) in targets and (x, y) != S:
                        out.add((x, y))
                        if len(out) == need: return out
                    if t == 'V': a = -a
                    elif t == 'H': b = -b
    return out

def work(args):
    line, skip = args
    f = line.split(); v = list(map(int, f[skip:])); recs = [v[k:k + 6] for k in range(0, len(v), 6)]; n = len(recs)
    idx = {}
    for i, c in enumerate(recs):
        if (c[0], c[1]) in idx: return None
        idx[(c[0], c[1])] = i
    cells = set(idx)
    for i, c in enumerate(recs):                      # embedded: coordinate neighbours are linked
        for d, (dx, dy) in enumerate(((1, 0), (0, 1), (-1, 0), (0, -1))):
            j = idx.get((c[0] + dx, c[1] + dy), -1)
            if j != c[2 + d]: return None
    pts = {(x + dx, y + dy) for (x, y) in cells for dx in (0, 1) for dy in (0, 1)}
    kinds = {}; W = 0
    for p in pts:
        c = [(p[0] - 1, p[1] - 1) in cells, (p[0], p[1] - 1) in cells, (p[0] - 1, p[1]) in cells, (p[0], p[1]) in cells]
        m = sum(c)
        if m == 2 and (c[0] and c[3] or c[1] and c[2]): return None      # pinch
        k = L.kind(cells, *p); kinds[p] = k; W += (k == 'C')
    gens, _ = F.perms(recs)
    res = {'W': W, 'n': n, 'rows': [], 'tally': {}}
    for c in range(4):
        P = sorted(p for p in pts if kinds[p] != 'C' and CLS.index((p[0] % 2, p[1] % 2)) == c)
        if len(P) < 2: continue
        pairs = [(i, g[i]) for x in range(4) if x != c for g in [gens[x]] for i in range(n) if g[i] != i and g[g[i]] == i]
        part = fp.partition_from(gens, n, pairs) if pairs else tuple(range(n))
        blk = {p: {part[idx[q]] for q in ((p[0] - 1, p[1] - 1), (p[0], p[1] - 1), (p[0] - 1, p[1]), (p[0], p[1])) if q in idx} for p in P}
        allp = list(combinations(P, 2))
        fpd = {(s, t) for s, t in allp if not (blk[s] & blk[t])}
        B0, K0 = LEVELS[0]; tg = set(P)
        lit = {s: trace(cells, kinds, s, tg - {s}, B0, K0, False) for s in P}
        reached = {(s, t) for s, t in allp if t in lit[s] or s in lit[t]}
        open_ = [pr for pr in allp if pr not in reached and pr not in fpd]
        level = {}
        for B, K in LEVELS[1:]:
            if not open_: break
            for s, t in list(open_):
                if t in trace(cells, kinds, s, {t}, B, K, False) or s in trace(cells, kinds, t, {s}, B, K, False):
                    reached.add((s, t)); level[(s, t)] = B; open_.remove((s, t))
        for s, t in fpd:                                  # certificate pairs get the largest bound too
            if (s, t) not in reached:
                B, K = LEVELS[-1]
                if t in trace(cells, kinds, s, {t}, B, K, True) or s in trace(cells, kinds, t, {s}, B, K, True): reached.add((s, t))
        grazed = [pr for pr in open_ if pr[1] in trace(cells, kinds, pr[0], {pr[1]}, 40, 12, True) or pr[0] in trace(cells, kinds, pr[1], {pr[0]}, 40, 12, True)]
        for s, t in allp:
            ty = ''.join(sorted('I' if kinds[q] == 'I' else 'W' for q in (s, t)))
            st = ('FPDARK' if (s, t) not in reached else 'FP_BUT_REACHED') if (s, t) in fpd else ('LIT' if (s, t) in reached else ('GRAZE_ONLY' if (s, t) in grazed else 'UNREACHED_NO_CERT'))
            key = (W, ty, st); res['tally'][key] = res['tally'].get(key, 0) + 1
            if st != 'LIT': res['rows'].append((W, n, ty, st, s, t))
            if (s, t) in level:
                key = (W, ty, 'needed_B%d' % level[(s, t)]); res['tally'][key] = res['tally'].get(key, 0) + 1
        adj = {p: set() for p in P}
        for s, t in reached: adj[s].add(t); adj[t].add(s)
        for s, t in allp:
            if (s, t) not in reached and adj[s] & adj[t]:
                key = (W, 'any', 'RELAY_TRIPLE'); res['tally'][key] = res['tally'].get(key, 0) + 1
                res['rows'].append((W, n, 'relay', 'RELAY_TRIPLE', s, t, sorted(adj[s] & adj[t])[0]))
    if res['rows']: res['line'] = line.strip()
    return res

if __name__ == '__main__':
    path, skip, every, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    t0 = time.time(); tally = {}; rooms = emb = 0
    with mp.Pool(12) as pool, open(path) as fh, open(out + '.rows.tsv', 'w') as fo:
        jobs = ((l, skip) for i, l in enumerate(fh) if l.strip() and i % every == 0)
        for r in pool.imap_unordered(work, jobs, chunksize=200):
            rooms += 1
            if r is None: continue
            emb += 1
            for k, v in r['tally'].items(): tally[k] = tally.get(k, 0) + v
            for row in r['rows']:
                fo.write('\t'.join(map(str, row)) + '\t' + r['line'] + '\n')
    with open(out + '.tally.tsv', 'w') as ft:
        for k in sorted(tally): ft.write('%d\t%s\t%s\t%d\n' % (k[0], k[1], k[2], tally[k]))
    print(out, 'discs', rooms, 'embedded', emb, 'seconds %.0f' % (time.time() - t0))
    agg = {}
    for (W, ty, st), v in tally.items(): agg[(ty, st)] = agg.get((ty, st), 0) + v
    for k in sorted(agg): print('  ', k, agg[k])
