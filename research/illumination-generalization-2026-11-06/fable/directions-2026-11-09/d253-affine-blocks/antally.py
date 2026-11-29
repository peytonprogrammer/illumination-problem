import sys, random
from collections import Counter
from multiprocessing import Pool
sys.path.insert(0, '../d249-nielsen-class'); sys.path.insert(0, '../d239-lattice-lines')
import hurwitz as H, fp, foldtest as F
def single_prime_power(w, n):
    ct = H.ctype(w)
    for p in (2, 3, 5, 7):
        if p <= n - 3 and [c for c in ct if c % p == 0] == [p]: return p
    return 0
def work(args):
    i, l = args
    f = list(map(int, l.split())); n, W = f[0], f[1]
    cells = {(f[k], f[k + 1]) for k in range(2, len(f), 6)}
    gens = [tuple(g) for g in F.perms(H.recs_of(cells))[0]]
    if not all(len(set(fp.partition_from([list(g) for g in gens], n, [(0, x)]))) == 1 for x in range(1, n)): return i, n, W, 'imprimitive'
    rnd = random.Random(i); w = tuple(range(n))
    for g in gens:
        if single_prime_power(g, n): return i, n, W, 'contains A_n'
    for _ in range(4000):
        w = H.mul(w, rnd.choice(gens))
        if single_prime_power(w, n): return i, n, W, 'contains A_n'
    return i, n, W, 'primitive, no certificate'
if __name__ == '__main__':
    lines = list(enumerate(open('../d242-transitivity/c3_le12.jobs.txt').read().splitlines()))
    with Pool(8) as p: res = p.map(work, lines, chunksize=200)
    print(sorted(Counter(r[3] for r in res).items()))
    for r in res:
        if r[3].startswith('primitive,'): print('  no certificate: line %d n %d W %d' % r[:3])
