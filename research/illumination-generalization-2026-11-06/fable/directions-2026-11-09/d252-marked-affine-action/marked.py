# d252: exact action M of the pure affine group on the 2-cycles (regular lifts) of each corner permutation.
import sys
from itertools import permutations, combinations
sys.path.insert(0, '../d249-nielsen-class'); sys.path.insert(0, '../d239-lattice-lines')
import hurwitz as H, fp, foldtest as F
mul, inv = H.mul, H.inv
def conj(g, z): return mul(mul(inv(z), g), z)
def cycles(g):
    seen = set(); out = []
    for x in range(len(g)):
        if x in seen: continue
        c = [x]; y = g[x]
        while y != x: c.append(y); y = g[y]
        seen.update(c); out.append(frozenset(c))
    return out
def orbits(points, gens):
    par = {p: p for p in points}
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for h in gens:
        for p in points: par[f(p)] = f(h(p))
    out = {}
    for p in points: out.setdefault(f(p), []).append(p)
    return list(out.values())
def canon4(t, n, allmin=False):
    best = None; ys = []
    for s0 in range(n):
        lab = [-1] * n; lab[s0] = 0; order = [s0]
        for x in order:
            for g in t:
                y = g[x]
                if lab[y] < 0: lab[y] = len(order); order.append(y)
        u = tuple(tuple(lab[g[x]] for x in order) for g in t)      # u[k][lab[x]] = lab[g[x]]
        if best is None or u < best: best = u; ys = [tuple(lab)]
        elif u == best and allmin: ys.append(tuple(lab))
    return (best, ys) if allmin else (best, ys[0])
CAP = 400000
def analyse(name, cells):
    recs = H.recs_of(cells); cs = sorted(cells); n = len(recs); gens = [tuple(g) for g in F.perms(recs)[0]]; e = tuple(range(n))
    for p in permutations(range(4)):
        t = e
        for i in p: t = mul(t, gens[i])
        if t == e: break
    else: print(name, 'no order with product 1'); return
    tup = tuple(gens[i] for i in p)
    prim = (len(fp.all_partitions(list(map(list, gens)), n)) == 1) if n <= 16 else 'not computed'
    start, ys = canon4(tup, n, allmin=True); y0 = ys[0]
    table = {start: [e] * 4}; queue = [start]
    hs = {(mul(inv(y0), y),) * 4 for y in ys}     # relabellings fixing the base tuple (deck group)
    capped = False
    for v in queue:
        a, b, c, d = v; W = table[v]
        for pos, z in ((0, mul(a, b)), (0, inv(mul(a, b))), (1, mul(b, c)), (1, inv(mul(b, c)))):
            u = list(v); Wn = list(W)
            for k in (pos, pos + 1): u[k] = conj(u[k], z); Wn[k] = mul(Wn[k], z)
            u, y = canon4(tuple(u), n); Wn = [mul(w, y) for w in Wn]
            if u not in table:
                if len(table) >= CAP: capped = True; continue
                table[u] = Wn; queue.append(u)
            else: hs.add(tuple(mul(Wn[k], inv(table[u][k])) for k in range(4)))
    print('%-10s n %d primitive %s | tuples up to relabelling %d%s, Schreier generators %d' % (name, n, prim, len(table), ' (CAPPED, M may be too small)' if capped else '', len(hs)))
    base = list(start)
    for k in range(4):
        cl = fp.CLS[p[k]]; cyc = cycles(base[k]); cset = set(cyc)
        for h in hs: assert all(frozenset(h[k][x] for x in C) in cset for C in cyc), 'transport does not preserve cycles'
        # geometry lives on the original labelling: undo y0
        X = [C for C in cyc if len(C) == 2]
        def kind(C):
            (x1, y1), (x2, y2) = [cs[inv(y0)[x]] for x in C]
            common = [(cx, cy) for cx in (x1, x1 + 1) for cy in (y1, y1 + 1) if cx in (x2, x2 + 1) and cy in (y2, y2 + 1) and (cx % 2, cy % 2) == cl]
            return ('I' if abs(x1 - x2) + abs(y1 - y2) == 2 else 'W', common[0])
        kinds = {C: kind(C) for C in X}
        acts = [(lambda C, g=h[k]: frozenset(g[x] for x in C)) for h in hs]
        po = orbits(X, acts)
        pairs = [frozenset(pr) for pr in combinations(X, 2)]
        pacts = [(lambda P, g=h[k]: frozenset(frozenset(g[x] for x in C) for C in P)) for h in hs]
        qo = orbits(pairs, pacts) if pairs else []
        def ptype(P):
            A, B_ = [kinds[C] for C in P]
            if A[1] == B_[1]: return 'mirror'
            return ''.join(sorted(A[0] + B_[0]))
        desc = ['%d:%s' % (len(o), '+'.join('%s%d' % (t, sum(1 for P in o if ptype(P) == t)) for t in sorted({ptype(P) for P in o}))) for o in sorted(qo, key=len, reverse=True)]
        idx = {C: j for j, C in enumerate(X)}
        pg = {tuple(idx[frozenset(h[k][x] for x in C)] for C in X) for h in hs}
        order = len(H.closure(list(pg), cap=10 ** 6)) if X and len(X) <= 9 else -1
        print('   class %s type %s: q %d (interior lifts %d, wall %d) | order of M %d | point orbits %s | pair orbits %d of %d pairs %s' % (
            cl, H.ctype(base[k]), len(X), sum(1 for C in X if kinds[C][0] == 'I'), sum(1 for C in X if kinds[C][0] == 'W'),
            order, sorted(map(len, po), reverse=True), len(qo), len(pairs), desc), flush=True)
if __name__ == '__main__':
    rect = lambda w, h: {(x, y) for x in range(w) for y in range(h)}
    rooms = [('square2x2', rect(2, 2)), ('square3x3', rect(3, 3)), ('square5x5', rect(5, 5)), ('staircase', {(0, 0), (1, 0), (1, -1), (2, -1), (2, -2)}),
             ('L11', rect(3, 4) - {(2, 3)}), ('L14', rect(3, 5) - {(2, 4)}), ('L15', rect(4, 4) - {(3, 3)}), ('P10', rect(3, 3) | {(3, 0)})]
    for l in open('../d242-transitivity/full-d237.rows.tsv'):
        f = l.rstrip('\n').split('\t')
        if len(f) > 6 and f[2] == 'II' and f[3] == 'FPDARK':
            v = [0, 0, 0] + list(map(int, f[6].split()[3:])); rooms.append(('R22', {(v[k], v[k + 1]) for k in range(3, len(v), 6)})); break
    picked = set()
    for l in open('../d242-transitivity/c3_le12.jobs.txt'):
        f = list(map(int, l.split())); n, W = f[0], f[1]
        if (n, W) in ((9, 12), (10, 10), (12, 12), (8, 10), (8, 12), (8, 14), (7, 8)) and (n, W) not in picked:
            picked.add((n, W)); rooms.append(('n%dW%d' % (n, W), {(f[k], f[k + 1]) for k in range(2, len(f), 6)}))
    only = sys.argv[1:]
    for name, cells in rooms:
        if not only or name in only: analyse(name, cells)
