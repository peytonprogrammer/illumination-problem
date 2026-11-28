import sys
sys.path.insert(0, '../d239-lattice-lines'); sys.path.insert(0, '../d244-private-blockers')
import foldtest as F, fp
from blockers import QUAD, room
from classes import released

def report(name, recs, S, T):
    cells = {(r[0], r[1]) for r in recs}; idx = {(r[0], r[1]): i for i, r in enumerate(recs)}
    kinds, refl = room(cells); n = len(recs)
    gens, _ = F.perms(recs); c = fp.CLS.index((S[0] % 2, S[1] % 2))
    pairs = [(i, p[i]) for x in range(4) if x != c for p in [gens[x]] for i in range(n) if p[i] != i and p[p[i]] == i]
    part = fp.partition_from(gens, n, pairs) if pairs else tuple(range(n))
    m = len(set(part)); sizes = sorted({list(part).count(b) for b in set(part)})
    priv = {q for q in refl if released(cells, kinds, S, T, q)}
    three = {q for q in refl if fp.CLS.index((q[0] % 2, q[1] % 2)) != c
             and len({part[idx[(q[0] + dx, q[1] + dy)]] for dx, dy in QUAD.values() if (q[0] + dx, q[1] + dy) in cells}) == 3}
    i = (kinds[S] == 'I') + (kinds[T] == 'I')
    W = sum(k == 'C' for k in kinds.values())
    print('%-12s W %2d n %2d r %d i %d  blocks %d sizes %s  private %d  three-block %d  K5a %s K5b %s' % (
        name, W, n, len(refl), i, m, sizes, len(priv), len(three), priv <= three, priv == three))
    return (W, n, len(refl), i, m, tuple(sizes), len(priv), len(three), priv <= three, priv == three)

if __name__ == '__main__':
    tally = {}
    for path, skip in (('../d242-transitivity/c3le12.rows.tsv', 2), ('../d242-transitivity/full-d237.rows.tsv', 3)):
        for k, l in enumerate(open(path)):
            f = l.rstrip('\n').split('\t')
            if f[3] != 'FPDARK': continue
            g = list(map(int, f[-1].split()[skip:])); recs = [g[j:j + 6] for j in range(0, len(g), 6)]
            r = report(path.split('/')[-1][:6] + '#%d' % k, recs, eval(f[4]), eval(f[5]))
            tally[r] = tally.get(r, 0) + 1
    print('\n(W, n, r, i, blocks, sizes, private, three-block, K5a, K5b): count')
    for k in sorted(tally): print(k, tally[k])
