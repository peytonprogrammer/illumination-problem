# d253: pair orbits of the affine action M versus fibers of the canonical partition.
import sys
from itertools import permutations, combinations
from collections import Counter
from multiprocessing import Pool
sys.path.insert(0, '../d252-marked-affine-action'); sys.path.insert(0, '../d249-nielsen-class'); sys.path.insert(0, '../d239-lattice-lines')
import marked as Mk, hurwitz as H, fp, foldtest as F
mul, inv, conj = H.mul, H.inv, Mk.conj
CAP = 100000
def mdata(cells):
    recs = H.recs_of(cells); cs = sorted(cells); n = len(recs); gens = [tuple(g) for g in F.perms(recs)[0]]; e = tuple(range(n))
    for p in permutations(range(4)):
        t = e
        for i in p: t = mul(t, gens[i])
        if t == e: break
    tup = tuple(gens[i] for i in p)
    start, ys = Mk.canon4(tup, n, allmin=True); y0 = ys[0]
    table = {start: [e] * 4}; queue = [start]; hs = {(mul(inv(y0), y),) * 4 for y in ys}; capped = False
    for v in queue:
        a, b, c, d = v; W = table[v]
        for pos, z in ((0, mul(a, b)), (0, inv(mul(a, b))), (1, mul(b, c)), (1, inv(mul(b, c)))):
            u = list(v); Wn = list(W)
            for k in (pos, pos + 1): u[k] = conj(u[k], z); Wn[k] = mul(Wn[k], z)
            u, y = Mk.canon4(tuple(u), n); Wn = [mul(w, y) for w in Wn]
            if u not in table:
                if len(table) >= CAP: capped = True; continue
                table[u] = Wn; queue.append(u)
            else: hs.add(tuple(mul(Wn[k], inv(table[u][k])) for k in range(4)))
    return dict(p=p, start=start, y0=y0, hs=hs, gens=gens, cs=cs, n=n, tuples=len(table), capped=capped, deck=len(ys))
def classdata(d, k):
    n, gens, p, y0 = d['n'], d['gens'], d['p'], d['y0']; cl = fp.CLS[p[k]]; back = inv(y0)
    X = [C for C in Mk.cycles(d['start'][k]) if len(C) == 2]
    pairs = [(i, g[i]) for j, g in enumerate(gens) if j != p[k] for i in range(n) if g[i] != i and g[g[i]] == i and i < g[i]]
    part = fp.partition_from([list(g) for g in gens], n, pairs)
    fib = {C: frozenset(part[back[x]] for x in C) for C in X}
    def pos(C):
        (x1, y1), (x2, y2) = [d['cs'][back[x]] for x in C]
        return [(cx, cy) for cx in (x1, x1 + 1) for cy in (y1, y1 + 1) if cx in (x2, x2 + 1) and cy in (y2, y2 + 1) and (cx % 2, cy % 2) == cl][0]
    where = {C: pos(C) for C in X}
    acts = [(lambda C, g=h[k]: frozenset(g[x] for x in C)) for h in d['hs']]
    upairs = [frozenset(pr) for pr in combinations(X, 2)]
    pacts = [(lambda P, f=f: frozenset(f(C) for C in P)) for f in acts]
    porb = Mk.orbits(upairs, pacts) if upairs else []
    within = lambda P: len({fib[C] for C in P}) == 1
    pure = all(len({within(P) for P in o}) == 1 for o in porb)
    worb = sum(1 for o in porb if within(o[0])); corb = len(porb) - worb
    # M-orbits of fibers that hold at least two lifts
    lorb = Mk.orbits(X, acts) if X else []
    size = Counter(fib.values())
    forb = len({frozenset(fib[C] for C in o) for o in lorb if any(size[fib[C]] >= 2 for C in o)})
    return dict(cl=cl, q=len(X), nblocks=len(set(part)), fibers=sorted(size.values(), reverse=True), pure=pure, worb=worb, corb=corb, forb=forb,
                porb=sorted(map(len, porb), reverse=True), fib=fib, where=where, X=X, lorb=sorted(map(len, lorb), reverse=True))
def dark_row(args):
    tag, cells, S, T = args
    d = mdata(cells); cl = (S[0] % 2, S[1] % 2); k = [j for j in range(4) if fp.CLS[d['p'][j]] == cl][0]
    c = classdata(d, k)
    LS = [C for C in c['X'] if c['where'][C] == S]; LT = [C for C in c['X'] if c['where'][C] == T]
    cross = all(c['fib'][x] != c['fib'][y] for x in LS for y in LT)
    return ('%s n %d tuples %d%s | class %s q %d blocks %d fibers %s | lift orbits %s pair orbits %s | pure %s within-orbits %d fiber-orbits %d cross-orbits %d | dark pair cross-fiber %s' % (
        tag, d['n'], d['tuples'], ' CAPPED' if d['capped'] else '', cl, c['q'], c['nblocks'], c['fibers'], c['lorb'], c['porb'], c['pure'], c['worb'], c['forb'], c['corb'], cross),
        c['pure'] and cross, c['worb'] == c['forb'], d['capped'])
def imprim_room(args):
    tag, cells = args
    d = mdata(cells); out = []; ok = True
    for k in range(4):
        c = classdata(d, k)
        if c['q'] < 2: continue
        good = c['pure'] and c['worb'] == c['forb']; ok = ok and good
        out.append('   class %s q %d blocks %d fibers %s | lift orbits %s pair orbits %s | pure %s within-orbits %d fiber-orbits %d cross-orbits %d%s' % (
            c['cl'], c['q'], c['nblocks'], c['fibers'], c['lorb'], c['porb'], c['pure'], c['worb'], c['forb'], c['corb'], '' if good else '   <-- FAIL'))
    return '%s n %d tuples %d deck %d%s\n%s' % (tag, d['n'], d['tuples'], d['deck'], ' CAPPED' if d['capped'] else '', '\n'.join(out)), ok, d['capped'], d['deck']
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'dark':
        jobs = []
        for path, skip in (('../d242-transitivity/c3le12.rows.tsv', 2), ('../d242-transitivity/full-d237.rows.tsv', 3)):
            for i, l in enumerate(open(path)):
                f = l.rstrip('\n').split('\t')
                if f[3] != 'FPDARK': continue
                g = list(map(int, f[-1].split()[skip:])); cells = {(g[j], g[j + 1]) for j in range(0, len(g), 6)}
                jobs.append(('%s#%d %s' % (path.split('/')[-1][:6], i, f[2]), cells, eval(f[4]), eval(f[5])))
        with Pool(8) as pool: res = pool.map(dark_row, jobs)
        for r in res: print(r[0])
        print('\ndark rows %d | B1 holds %d | B2 holds %d | capped %d' % (len(res), sum(r[1] for r in res), sum(r[2] for r in res), sum(r[3] for r in res)))
    else:
        jobs = []
        for i, l in enumerate(open('../d242-transitivity/c3_le12.jobs.txt')):
            f = list(map(int, l.split())); n = f[0]; cells = {(f[j], f[j + 1]) for j in range(2, len(f), 6)}
            gens = [list(g) for g in F.perms(H.recs_of(cells))[0]]
            if not all(len(set(fp.partition_from(gens, n, [(0, x)]))) == 1 for x in range(1, n)): jobs.append(('c3_le12#%d W%d' % (i, f[1]), cells))
        with Pool(8) as pool: res = pool.map(imprim_room, jobs)
        for r in res: print(r[0])
        print('\nimprimitive rooms %d | B3 holds %d | capped %d' % (len(res), sum(r[1] for r in res), sum(r[2] for r in res)))
        from collections import Counter as Cn
        print('by (deck group order, B3 holds):', sorted(Cn((r[3], r[1]) for r in res).items()))
