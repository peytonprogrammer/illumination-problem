import sys
from math import gcd
sys.path.insert(0, '../d239-lattice-lines')
import lines as L
DIRS = [(P, Q) for P in range(1, 13) for Q in range(1, 13) if gcd(P, Q) == 1]
QUAD = {(-1, -1): (-1, -1), (1, -1): (0, -1), (-1, 1): (-1, 0), (1, 1): (0, 0)}

def lit(cells, kinds, S, T, rel, K=10):
    """Chord from S to T when corner rel is released (rel=None: honest chords only)."""
    solid = None
    if rel:
        solid = [q for q, (dx, dy) in QUAD.items() if (rel[0] + dx, rel[1] + dy) not in cells][0]
    for P, Q in DIRS:
        for sx in (1, -1):
            for sy in (1, -1):
                if (S[0] - (sx < 0), S[1] - (sy < 0)) not in cells: continue
                stack = [(S[0], S[1], sx, sy, 0, False)]
                while stack:
                    x, y, a, b, k, used = stack.pop()
                    if k == K: continue
                    x, y, a, b = L.step(cells, x, y, a, b, P, Q); k += 1
                    t = kinds.get((x, y), 'C')
                    if (x, y) == T:
                        if used or not rel: return (P, Q, sx, sy, k)
                        # a chord that avoids the released corner would be an honest chord
                    if t == 'C':
                        if (x, y) != rel: continue
                        outs = set()
                        if a == solid[0]: outs.add((-a, b))
                        if b == solid[1]: outs.add((a, -b))
                        if (a, b) != solid: outs.add((a, b))
                        for a2, b2 in outs: stack.append((x, y, a2, b2, k, True))
                        continue
                    if t == 'V': a = -a
                    elif t == 'H': b = -b
                    stack.append((x, y, a, b, k, used))
    return None

def room(cells):
    pts = {(x + dx, y + dy) for (x, y) in cells for dx in (0, 1) for dy in (0, 1)}
    kinds = {p: L.kind(cells, *p) for p in pts}
    refl = sorted(p for p in pts if kinds[p] == 'C' and sum((p[0] + dx, p[1] + dy) in cells for dx, dy in QUAD.values()) == 3)
    return kinds, refl

def report(name, cells, S, T):
    kinds, refl = room(cells)
    i = (kinds[S] == 'I') + (kinds[T] == 'I')
    honest = lit(cells, kinds, S, T, None)
    priv = [c for c in refl if lit(cells, kinds, S, T, c)]
    W = sum(k == 'C' for k in kinds.values())
    print('%-10s W %2d r %d i %d  honest %s  private %d  bound %d  %s' % (name, W, len(refl), i, 'LIT!' if honest else 'dark', len(priv), 3 * (1 + i), 'OK' if len(priv) >= 3 * (1 + i) else 'BELOW'), S, T)
    return len(refl), i, len(priv)

if __name__ == '__main__':
    report('staircase', {(0, 0), (1, 0), (1, -1), (2, -1), (2, -2)}, (1, 1), (3, -1))
    out = {}
    for path, skip in (('../d242-transitivity/c3le12.rows.tsv', 2), ('../d242-transitivity/full-d237.rows.tsv', 3)):
        for n, l in enumerate(open(path)):
            f = l.rstrip('\n').split('\t')
            if f[3] != 'FPDARK': continue
            g = list(map(int, f[-1].split()[skip:])); cells = {(g[k], g[k + 1]) for k in range(0, len(g), 6)}
            r, i, s = report(path.split('/')[-1][:6] + '#%d' % n, cells, eval(f[4]), eval(f[5]))
            out[(r, i, s)] = out.get((r, i, s), 0) + 1
    print('\n(r, interior endpoints, private blockers): count')
    for k in sorted(out): print(k, out[k])
