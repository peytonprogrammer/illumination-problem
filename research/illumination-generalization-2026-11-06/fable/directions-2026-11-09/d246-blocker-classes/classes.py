import sys
from math import gcd
sys.path.insert(0, '../d239-lattice-lines'); sys.path.insert(0, '../d244-private-blockers')
import lines as L
from blockers import DIRS, QUAD, room

def released(cells, kinds, S, T, rel, K=10):
    """All chords S -> T that use released corner rel: (dir parity, lift type, steps, corner step)."""
    solid = [q for q, (dx, dy) in QUAD.items() if (rel[0] + dx, rel[1] + dy) not in cells][0]
    out = []
    for P, Q in DIRS:
        for sx in (1, -1):
            for sy in (1, -1):
                if (S[0] - (sx < 0), S[1] - (sy < 0)) not in cells: continue
                stack = [(S[0], S[1], sx, sy, 0, None)]
                while stack:
                    x, y, a, b, k, used = stack.pop()
                    if k == K: continue
                    x, y, a, b = L.step(cells, x, y, a, b, P, Q); k += 1
                    t = kinds.get((x, y), 'C')
                    if (x, y) == T:
                        if used: out.append(((P % 2, Q % 2), (a != sx, b != sy), k, used))
                        continue
                    if t == 'C':
                        if (x, y) != rel or used: continue
                        outs = set()
                        if a == solid[0]: outs.add((-a, b))
                        if b == solid[1]: outs.add((a, -b))
                        if (a, b) != solid: outs.add((a, b))
                        for a2, b2 in outs: stack.append((x, y, a2, b2, k, k))
                        continue
                    if t == 'V': a = -a
                    elif t == 'H': b = -b
                    stack.append((x, y, a, b, k, used))
    return out

def report(name, cells, S, T):
    kinds, refl = room(cells)
    i = (kinds[S] == 'I') + (kinds[T] == 'I')
    cls = {(1, 0): 0, (0, 1): 0, (1, 1): 0, (0, 0): 0}
    mid = one = npriv = 0; lifts = {}
    for c in refl:
        ch = released(cells, kinds, S, T, c)
        if not ch: continue
        npriv += 1
        cls[((c[0] - S[0]) % 2, (c[1] - S[1]) % 2)] += 1
        ty = {x[1] for x in ch}
        one += len(ty) == 1
        mid += all(2 * x[3] == x[2] for x in ch)
        for t in ty: lifts[t] = lifts.get(t, 0) + 1
    W = sum(k == 'C' for k in kinds.values())
    split = (cls[(1, 0)], cls[(0, 1)], cls[(1, 1)])
    print('%-12s W %2d r %d i %d s %d  same-class %d  split %s  min %d need %d %s  midpoint-only %d  one-lift %d  lifts %s' % (
        name, W, len(refl), i, npriv, cls[(0, 0)], split, min(split), 1 + i, 'OK' if min(split) >= 1 + i else 'BELOW', mid, one,
        ' '.join('%s%s:%d' % ('FT'[t[0]], 'FT'[t[1]], n) for t, n in sorted(lifts.items()))))
    return W, len(refl), i, npriv, cls[(0, 0)], tuple(sorted(split)), min(split) >= 1 + i

if __name__ == '__main__':
    tally = {}
    rows = [report('staircase', {(0, 0), (1, 0), (1, -1), (2, -1), (2, -2)}, (1, 1), (3, -1))]
    for path, skip in (('../d242-transitivity/c3le12.rows.tsv', 2), ('../d242-transitivity/full-d237.rows.tsv', 3)):
        for n, l in enumerate(open(path)):
            f = l.rstrip('\n').split('\t')
            if f[3] != 'FPDARK': continue
            g = list(map(int, f[-1].split()[skip:])); cells = {(g[k], g[k + 1]) for k in range(0, len(g), 6)}
            rows.append(report(path.split('/')[-1][:6] + '#%d' % n, cells, eval(f[4]), eval(f[5])))
    for r in rows: tally[r[1:]] = tally.get(r[1:], 0) + 1
    print('\n(r, i, s, same-class, sorted split, K3 ok): count')
    for k in sorted(tally): print(k, tally[k])
