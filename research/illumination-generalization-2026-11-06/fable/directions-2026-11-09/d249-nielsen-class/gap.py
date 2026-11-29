# The two 6-cell rooms: is the missing half of the class the orbit relabelled by a cell permutation that normalizes the group?
import sys
from itertools import permutations
sys.path.insert(0, '.'); sys.path.insert(0, '../d239-lattice-lines')
import hurwitz as H, fp, foldtest as F
def conj(t, z): zi = H.inv(z); return tuple(H.mul(H.mul(zi, x), z) for x in t)
for l in open('../d242-transitivity/c3_le12.jobs.txt'):
    f = list(map(int, l.split()))
    if f[0] != 6: continue
    cells = {(f[k], f[k + 1]) for k in range(2, len(f), 6)}
    recs = H.recs_of(cells); n = 6; gens = [tuple(g) for g in F.perms(recs)[0]]; e = tuple(range(n))
    for p in permutations(range(4)):
        t = e
        for i in p: t = H.mul(t, gens[i])
        if t == e: break
    tup = tuple(gens[i] for i in p); G = H.closure(list(tup)); last = tup[3]
    parts = fp.all_partitions(list(map(list, gens)), n)
    Z = [z for z in G if H.mul(z, last) == H.mul(last, z)]
    seen = {tup[:3]}; q = [tup[:3]]
    for t in q:
        for u in [H.word(t, w) for w in ((1, 1), (-1, -1), (2, 2), (-2, -2))] + [conj(t, z) for z in Z]:
            if u not in seen: seen.add(u); q.append(u)
    N = [z for z in permutations(range(n)) if all(conj((g,), z)[0] in G for g in tup)]
    NZ = [z for z in N if conj((last,), z)[0] == last]
    big = {conj(t, z) for t in seen for z in NZ}
    print(sorted(cells)); print('  invariant partitions with more than one block (the discrete one included):', sorted(parts))
    print('  |G| %d  |N| %d  |N fixing last| %d  orbit %d  orbit closed under N %d' % (len(G), len(N), len(NZ), len(seen), len(big)))
