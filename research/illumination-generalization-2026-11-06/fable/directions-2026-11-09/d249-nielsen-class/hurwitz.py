"""Pure-braid orbit of a room's monodromy tuple against its Nielsen class (same cycle types, product 1, same group)."""
import sys, math
from itertools import permutations
sys.path.insert(0, '../d239-lattice-lines')
import foldtest as F, fp

def mul(a, b): return tuple(b[x] for x in a)                 # a first, then b
def inv(a):
    r = [0] * len(a)
    for i, x in enumerate(a): r[x] = i
    return tuple(r)
def ctype(a):
    seen = set(); out = []
    for i in range(len(a)):
        if i in seen: continue
        j, m = i, 0
        while j not in seen: seen.add(j); j = a[j]; m += 1
        out.append(m)
    return tuple(sorted(out))

def sig(t, i):                                               # sigma_i on positions i, i+1
    t = list(t); a, b = t[i], t[i + 1]; t[i], t[i + 1] = b, mul(mul(inv(b), a), b); return tuple(t)
def sigi(t, i):
    t = list(t); a, b = t[i], t[i + 1]; t[i], t[i + 1] = mul(mul(a, b), inv(a)), a; return tuple(t)
def word(t, w):
    for i in w: t = sig(t, i - 1) if i > 0 else sigi(t, -i - 1)
    return t
PURE = [(1, 1), (2, 2), (3, 3), (2, 1, 1, -2), (3, 2, 2, -3), (3, 2, 1, 1, -2, -3)]      # A12 A23 A34 A13 A24 A14

def closure(gens, cap=10 ** 7):
    n = len(gens[0]); e = tuple(range(n)); seen = {e}; q = [e]
    for x in q:
        for g in gens:
            y = mul(x, g)
            if y not in seen:
                seen.add(y); q.append(y)
                if len(seen) > cap: return None
    return seen

def recs_of(cells):
    cs = sorted(cells); ix = {c: i for i, c in enumerate(cs)}
    return [[x, y] + [ix.get((x + dx, y + dy), -1) for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1))] for x, y in cs]

def analyse(name, cells):
    recs = recs_of(cells); n = len(recs); gens = [tuple(g) for g in F.perms(recs)[0]]; e = tuple(range(n))
    order = None
    for p in permutations(range(4)):
        t = e
        for i in p: t = mul(t, gens[i])
        if t == e: order = p; break
    if order is None: print(name, 'no ordering of the four moves has product 1'); return
    tup = tuple(gens[i] for i in order); types = [ctype(g) for g in tup]
    G = closure(list(tup)); gord = len(G); full = gord == math.factorial(n)
    prim = len(fp.all_partitions(list(map(list, gens)), n)) == 1   # all_partitions returns the discrete partition and every proper block system
    last = tup[3]; lastinv = inv(last)
    Z = [z for z in G if mul(z, last) == mul(last, z) and z != e]
    # orbit with the last entry fixed: sigma_1^2, sigma_2^2 on the first three entries, and conjugation by the centralizer
    start = tup[:3]; seen = {start}; q = [start]
    for t in q:
        nxt = [word(t, w) for w in ((1, 1), (-1, -1), (2, 2), (-2, -2))]
        nxt += [tuple(mul(mul(inv(z), x), z) for x in t) for z in Z]
        for u in nxt:
            if u not in seen: seen.add(u); q.append(u)
    allp = list(permutations(range(n)))
    cls = [[p for p in allp if ctype(p) == types[k] and (full or p in G)] for k in range(2)]
    tot = same = inorb = other = 0; miss = {}
    for a in cls[0]:
        for b in cls[1]:
            c = mul(inv(mul(a, b)), lastinv)                 # a b c last = 1
            if ctype(c) != types[2] or not (full or c in G): continue
            tot += 1; t = (a, b, c)
            if t in seen: same += 1; inorb += 1; continue
            # not in the orbit: does it generate the same group?
            par = list(range(n))
            def f(x):
                while par[x] != x: x = par[x]
                return x
            for g in (a, b, c, last):
                for i in range(n): par[f(i)] = f(g[i])
            if len({f(i) for i in range(n)}) > 1: other += 1; continue
            H = closure([a, b, c, last], cap=gord)
            if H is not None and H == G: same += 1; miss[len(miss)] = t
            else: other += 1
    print('%-10s n %d  types %s' % (name, n, types))
    print('   group order %d (n! = %d)  primitive %s  | orbit with last entry fixed %d | class with last entry fixed: %d with product 1, %d generate another group, %d generate the same group, %d of those in the orbit' % (
        gord, math.factorial(n), prim, len(seen), tot, other, same, inorb), flush=True)
    return same, inorb

if __name__ == '__main__':
    rooms = [('staircase', {(0, 0), (1, 0), (1, -1), (2, -1), (2, -2)})]
    picked = set()
    for l in open('../d242-transitivity/c3_le12.jobs.txt'):
        f = list(map(int, l.split())); n, W = f[0], f[1]
        if n <= 7 or (n == 8 and W in (10, 12, 14, 16) and (n, W) not in picked):
            picked.add((n, W)); rooms.append(('n%dW%d%s' % (n, W, 'abc'[sum(r[0].startswith('n%dW%d' % (n, W)) for r in rooms)] if n <= 7 else ''), {(f[k], f[k + 1]) for k in range(2, len(f), 6)}))
    for name, cells in rooms: analyse(name, cells)
