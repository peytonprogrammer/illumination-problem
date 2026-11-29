"""Scaled copies of stored rooms: every same-class pair of interior fine-lattice points.
Usage: scaled.py jobs.txt skip N out_prefix"""
import sys, time, multiprocessing as mp
sys.path.insert(0, '../d239-lattice-lines'); sys.path.insert(0, '../d242-transitivity')
import lines as L, census_wall as C
LEVELS = [('k2', 12, 2), ('b12', 12, 6), ('b40', 40, 12)]

def build(line, skip, N):
    v = list(map(int, line.split()[skip:]))
    base = [(v[k], v[k + 1]) for k in range(0, len(v), 6)]
    cells = {(N * x + i, N * y + j) for x, y in base for i in range(N) for j in range(N)}
    pts = {(x + dx, y + dy) for (x, y) in cells for dx in (0, 1) for dy in (0, 1)}
    kinds = {p: L.kind(cells, *p) for p in pts}
    return base, cells, kinds

def work(args):
    line, skip, N = args
    base, cells, kinds = build(line, skip, N)
    W = sum(k == 'C' for k in kinds.values()); tally = {}; rows = []
    for c in range(4):
        P = sorted(p for p, k in kinds.items() if k == 'I' and C.CLS.index((p[0] % 2, p[1] % 2)) == c)
        if len(P) < 2: continue
        open_ = {s: set(P[i + 1:]) for i, s in enumerate(P)}       # pair (s, t) with s < t
        for name, B, K in LEVELS:
            need = {s: set() for s in P}
            for s, ts in open_.items():
                for t in ts: need[s].add(t); need[t].add(s)
            hit = {s: C.trace(cells, kinds, s, need[s], B, K, False) if need[s] else set() for s in P}
            n = 0
            for s in P:
                done = {t for t in open_[s] if t in hit[s] or s in hit[t]}
                open_[s] -= done; n += len(done)
                if name == 'b40': rows += [(N, W, len(base), 'b40', s, t) for t in done]
            tally[(W, name)] = tally.get((W, name), 0) + n
            if not any(open_.values()): break
        for s, ts in open_.items():
            for t in ts: rows.append((N, W, len(base), 'open', s, t))
        tally[(W, 'open')] = tally.get((W, 'open'), 0) + sum(len(ts) for ts in open_.values())
    return W, tally, rows, line.strip()

if __name__ == '__main__':
    path, skip, N, pre = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    t0 = time.time(); tally = {}; rooms = 0
    with mp.Pool(12) as pool, open(path) as fh, open(pre + '.hard.tsv', 'w') as fo:
        for W, tl, rows, line in pool.imap_unordered(work, ((l, skip, N) for l in fh if l.strip()), chunksize=50):
            rooms += 1
            for k, v in tl.items(): tally[k] = tally.get(k, 0) + v
            for r in rows: fo.write('\t'.join(map(str, r)) + '\t' + line + '\n')
    with open(pre + '.tally.tsv', 'w') as ft:
        for k in sorted(tally): ft.write('%d\t%s\t%d\n' % (k[0], k[1], tally[k]))
    print(pre, 'scale', N, 'rooms', rooms, 'seconds %.0f' % (time.time() - t0))
    names = [l[0] for l in LEVELS] + ['open']
    print('   W   ' + '  '.join('%10s' % n for n in names))
    for W in sorted({k[0] for k in tally}):
        print('  %2d   ' % W + '  '.join('%10d' % tally.get((W, n), 0) for n in names))
    print('  all  ' + '  '.join('%10d' % sum(v for k, v in tally.items() if k[1] == n) for n in names))
