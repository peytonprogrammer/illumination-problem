# Share of stored rooms with a primitive cell group. A group is imprimitive iff some pair {0, x} generates a proper invariant partition.
import sys
from collections import Counter
from multiprocessing import Pool
sys.path.insert(0, '../d249-nielsen-class'); sys.path.insert(0, '../d239-lattice-lines')
import hurwitz as H, fp, foldtest as F
def work(l):
    f = list(map(int, l.split())); n, W = f[0], f[1]
    cells = {(f[k], f[k + 1]) for k in range(2, len(f), 6)}
    gens = [list(g) for g in F.perms(H.recs_of(cells))[0]]
    prim = all(len(set(fp.partition_from(gens, n, [(0, x)]))) == 1 for x in range(1, n))
    return n, W, prim
if __name__ == '__main__':
    lines = open('../d242-transitivity/c3_le12.jobs.txt').read().splitlines()
    with Pool(8) as p: res = p.map(work, lines, chunksize=200)
    byn = Counter(); byw = Counter()
    for n, W, prim in res: byn[(n, prim)] += 1; byw[(W, prim)] += 1
    tot = sum(1 for r in res if r[2]); print('rooms %d primitive %d (%.1f%%)' % (len(res), tot, 100 * tot / len(res)))
    for n in sorted({k[0] for k in byn}): print('  area %2d: primitive %5d of %5d (%.1f%%)' % (n, byn[(n, True)], byn[(n, True)] + byn[(n, False)], 100 * byn[(n, True)] / (byn[(n, True)] + byn[(n, False)])))
    for W in sorted({k[0] for k in byw}): print('  walls %2d: primitive %5d of %5d (%.1f%%)' % (W, byw[(W, True)], byw[(W, True)] + byw[(W, False)], 100 * byw[(W, True)] / (byw[(W, True)] + byw[(W, False)])))
