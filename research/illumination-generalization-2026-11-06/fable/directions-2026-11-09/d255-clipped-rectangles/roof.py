import sys, random
sys.path.insert(0, '../d253-affine-blocks'); sys.path.insert(0, '../d252-marked-affine-action'); sys.path.insert(0, '../d249-nielsen-class'); sys.path.insert(0, '../d239-lattice-lines')
import blocks as B, hurwitz as H, fp, antally
def parity(t): return sum(c - 1 for c in H.ctype(t)) % 2
def jordan(gs, q, tries=20000, seed=1):
    rnd = random.Random(seed); w = tuple(range(q))
    for g in gs:
        if g != w and sorted(H.ctype(g)) == [1] * (q - 2) + [2]: return 2
    for _ in range(tries):
        w = H.mul(w, rnd.choice(gs))
        ct = sorted(H.ctype(w))
        if [c for c in ct if c % 2 == 0] == [2]: return 2
        p = antally.single_prime_power(w, q)
        if p: return p
    return 0
L = int(sys.argv[1]); B.CAP = int(sys.argv[2])
roof = [(0, 1, 2), (1, 2, 4), (2, 4, 3), (4, 4 + L, 1), (4 + L, 6 + L, 4), (6 + L, 8 + L, 3), (8 + L, 9 + L, 2)]
cells = {(x, y) for x0, x1, hh in roof for x in range(x0, x1) for y in range(hh)}; n = len(cells); h = L
assert n == L + 28
d = B.mdata(cells); gens = d['gens']
prim = all(len(set(fp.partition_from([list(g) for g in gens], n, [(0, x)]))) == 1 for x in range(1, n))
print('roof L=%d: n %d primitive %s A_n certificate prime %d | tuples %d%s deck %d' % (h, n, prim, jordan(gens, n), d['tuples'], ' CAPPED' if d['capped'] else '', d['deck']), flush=True)
for k in range(4):
    c = B.classdata(d, k); X = c['X']; q = len(X)
    if q < 2: print('   class %s q %d' % (c['cl'], q)); continue
    idx = {C: i for i, C in enumerate(X)}
    gs = list({tuple(idx[frozenset(hh[k][x] for x in C)] for C in X) for hh in d['hs']})
    cert = jordan(gs, q); odd = any(parity(g) for g in gs)
    sym = c['porb'] == [q * (q - 1) // 2] and ((cert == 2) or (cert and odd))
    print('   class %s q %d | lift orbits %s pair orbits %s | Jordan prime %d odd element %s | symmetric %s' % (c['cl'], q, c['lorb'], c['porb'], cert, odd, sym), flush=True)
