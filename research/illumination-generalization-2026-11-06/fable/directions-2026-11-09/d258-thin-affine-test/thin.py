# d258: M on thin-armed rooms; reuses d252 marked.analyse. Also tests whether the cell group contains A_n.
import sys
sys.path.insert(0, '../d252-marked-affine-action')
import marked, hurwitz as H, foldtest as F
import random, fp
def isprime(p): return p > 1 and all(p % d for d in range(2, int(p ** .5) + 1))
def jordan(gens, n, tries=4000):
    # Jordan: a primitive group containing a p-cycle, p prime <= n-3, contains A_n. Look for an element whose power is a p-cycle.
    rng = random.Random(1); g = tuple(range(n))
    for _ in range(tries):
        g = marked.mul(g, rng.choice(gens))
        ls = [len(c) for c in marked.cycles(g)]
        for p in set(ls):
            if isprime(p) and p <= n - 3 and ls.count(p) == 1 and all(l % p for l in ls if l != p): return p
    return None
rect = lambda w, h, x0=0, y0=0: {(x0 + x, y0 + y) for x in range(w) for y in range(h)}
arm = lambda k, x0, y0=0: {(x0 + i, y0) for i in range(k)}
rooms = [('strip13', rect(13, 1)), ('box2arm9', rect(2, 2) | arm(9, 2)), ('box2arm11', rect(2, 2) | arm(11, 2)),
         ('box32arm10', rect(3, 2) | arm(10, 3)), ('box3arm8', rect(3, 3) | arm(8, 3))]
for name, cells in rooms:
    if sys.argv[1:] and name not in sys.argv[1:]: continue
    recs = H.recs_of(cells); n = len(recs)
    gens = [tuple(g) for g in F.perms(recs)[0]]
    prim = len(fp.all_partitions(list(map(list, gens)), n)) == 1
    print(name, 'n', n, 'primitive', prim, 'Jordan prime cycle', jordan(gens, n) if prim else None, flush=True)
    marked.analyse(name, cells)
