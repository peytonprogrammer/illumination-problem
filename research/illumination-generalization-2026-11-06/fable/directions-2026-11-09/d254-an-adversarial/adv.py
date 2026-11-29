import sys
sys.path.insert(0, '../d249-nielsen-class'); sys.path.insert(0, '../d239-lattice-lines'); sys.path.insert(0, '../d252-marked-affine-action'); sys.path.insert(0, '../d253-affine-blocks')
import hurwitz as H, fp, foldtest as F, marked, antally, random
strip = {(x, 0) for x in range(11)}
ROOMS = {
    'thinL': strip | {(10, 1)},
    'thinT': strip | {(5, 1)},
    'thinJ': strip | {(2, 1)},
    'rect2x5p': {(x, y) for x in range(5) for y in range(2)} | {(4, 2)},
    'rect3x3p': {(x, y) for x in range(3) for y in range(3)} | {(2, 3)},
}
name = sys.argv[1]; cells = ROOMS[name]; n = len(cells)
gens = [tuple(g) for g in F.perms(H.recs_of(cells))[0]]
prim = all(len(set(fp.partition_from([list(g) for g in gens], n, [(0, x)]))) == 1 for x in range(1, n))
rnd = random.Random(1); w = tuple(range(n)); cert = 0
for _ in range(20000):
    w = H.mul(w, rnd.choice(gens)); cert = antally.single_prime_power(w, n)
    if cert: break
print(name, 'n', n, 'primitive', prim, 'A_n certificate prime', cert, flush=True)
marked.analyse(name, cells)
