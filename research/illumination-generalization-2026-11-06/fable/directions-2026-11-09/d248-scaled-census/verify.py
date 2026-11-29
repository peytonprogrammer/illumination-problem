"""Independent replay: find a witness with the cell tracer, then replay it by exact ray casting against wall segments.
Usage: verify.py jobs.txt skip N every"""
import sys, multiprocessing as mp
from fractions import Fraction as Fr
sys.path.insert(0, '../d239-lattice-lines'); sys.path.insert(0, '../d242-transitivity')
import lines as L, census_wall as C, scaled

def witness(cells, kinds, S, T):
    for name, B, K in scaled.LEVELS:
        for P, Q in C.DIRS[B]:
            for sx in ((1, -1) if P else (1,)):
                for sy in ((1, -1) if Q else (1,)):
                    x, y, a, b = S[0], S[1], sx, sy
                    for k in range(1, K + 1):
                        x, y, a, b = L.step(cells, x, y, a, b, P, Q)
                        t = kinds.get((x, y), 'C')
                        if t == 'C': break
                        if (x, y) == T: return (P * sx, Q * sy, k, name)
                        if t == 'V': a = -a
                        elif t == 'H': b = -b
    return None

def walls(cells):
    V = set(); H = set()                     # V: (x, y) is the unit wall from (x, y) to (x, y + 1); H: from (x, y) to (x + 1, y)
    for x, y in cells:
        if (x - 1, y) not in cells: V.add((x, y))
        if (x + 1, y) not in cells: V.add((x + 1, y))
        if (x, y - 1) not in cells: H.add((x, y))
        if (x, y + 1) not in cells: H.add((x, y + 1))
    return V, H

def raycast(V, H, S, T, dx, dy, steps):
    """True when the billiard ray from S with velocity (dx, dy) passes through T within `steps` time units, touching no vertex."""
    px, py = Fr(S[0]), Fr(S[1]); left = Fr(steps)
    for _ in range(100000):
        best = None; hv = hh = False
        if dx:
            for X, Y in V:
                t = (X - px) / dx
                if t > 0:
                    y = py + t * dy
                    if Y <= y <= Y + 1 and (best is None or t <= best):
                        if best is None or t < best: best = t; hv = hh = False
                        hv = True
        if dy:
            for X, Y in H:
                t = (Y - py) / dy
                if t > 0:
                    x = px + t * dx
                    if X <= x <= X + 1 and (best is None or t <= best):
                        if best is None or t < best: best = t; hv = hh = False
                        hh = True
        # T on this leg?
        if dx: tt = (T[0] - px) / dx
        else: tt = (T[1] - py) / dy
        if tt > 0 and px + tt * dx == T[0] and py + tt * dy == T[1] and tt <= left and (best is None or tt < best): return True
        if best is None or best > left: return False
        if hv and hh: return False                                   # a vertex: both wall directions meet here
        px, py, left = px + best * dx, py + best * dy, left - best
        if hv: dx = -dx
        else: dy = -dy
    return False

def work(args):
    line, skip, N, only = args
    base, cells, kinds = scaled.build(line, skip, N); V, H = walls(cells)
    ok = bad = nowit = 0; byk = {}
    if only: todo = only
    else:
        todo = []
        for c in range(4):
            P = sorted(p for p, k in kinds.items() if k == 'I' and C.CLS.index((p[0] % 2, p[1] % 2)) == c)
            todo += [(s, t) for i, s in enumerate(P) for t in P[i + 1:]]
    for s, t in todo:
        w = witness(cells, kinds, s, t); a, b = s, t
        if w is None: w = witness(cells, kinds, t, s); a, b = t, s
        if w is None: nowit += 1; continue
        if raycast(V, H, a, b, w[0], w[1], w[2]): ok += 1
        else: bad += 1
        byk[w[2]] = byk.get(w[2], 0) + 1
    return ok, bad, nowit, byk

if __name__ == '__main__':
    path, skip, N, every = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    tot = [0, 0, 0]; byk = {}
    with mp.Pool(12) as pool, open(path) as fh:
        for ok, bad, nowit, bk in pool.imap_unordered(work, ((l, skip, N, None) for i, l in enumerate(fh) if l.strip() and i % every == 0), chunksize=4):
            tot[0] += ok; tot[1] += bad; tot[2] += nowit
            for k, v in bk.items(): byk[k] = byk.get(k, 0) + v
    print('scale', N, 'every', every, 'replayed ok', tot[0], 'replay FAILED', tot[1], 'no witness', tot[2], 'witness steps', dict(sorted(byk.items())))
