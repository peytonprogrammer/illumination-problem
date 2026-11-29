import sys
sys.path.insert(0, '../d249-nielsen-class'); sys.path.insert(0, '../d239-lattice-lines'); sys.path.insert(0, '../d252-marked-affine-action')
import hurwitz as H, fp, foldtest as F
l = open('../d242-transitivity/c3_le12.jobs.txt').read().splitlines()[2450]
f = list(map(int, l.split())); n, W = f[0], f[1]
cells = sorted({(f[k], f[k + 1]) for k in range(2, len(f), 6)})
print('n', n, 'W', W, 'cells', cells)
xs = [c[0] for c in cells]; ys = [c[1] for c in cells]
for y in range(max(ys), min(ys) - 1, -1):
    print(''.join('#' if (x, y) in cells else '.' for x in range(min(xs), max(xs) + 1)))
gens = [tuple(g) for g in F.perms(H.recs_of(set(cells)))[0]]
print('cycle types', [sorted(H.ctype(g)) for g in gens])
G = H.closure(gens, cap=4 * 10**6)
print('group order', len(G))
from collections import Counter
print('element cycle types', sorted(Counter(tuple(sorted(H.ctype(g))) for g in G).items()))
