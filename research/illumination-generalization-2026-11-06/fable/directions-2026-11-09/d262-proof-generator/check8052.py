"""Independent check of Astra's 8052 stop family (orthoconvex-8052-signs.md) with gen.py hits.
Named rooms m=2,3 only."""
import sys
from fractions import Fraction as Fr
from gen import Room, peval

for m in map(int, sys.argv[1:] or ['2', '3']):
    H, e = 4 * m, 4 * m - 1
    X = [0, 1, 2, 16, 17, 32, 32 * e]
    Y = [0, 15 * H - m, 15 * H, 15 * H + 1, 16 * H, 23 * H, 31 * H]
    rows_x = {0: (16, 32), 1: (0, 32), 2: (0, 32 * e), 3: (0, 2)}   # bottom to top
    rows_y = [(0, 15 * H), (15 * H, 15 * H + 1), (15 * H + 1, 16 * H), (16 * H, 31 * H)]
    xs = ['g%d' % i for i in range(6)]; ys = ['k%d' % i for i in range(6)]
    cells = set()
    for c in range(6):
        for r in range(6):
            cx, cy = (X[c] + X[c + 1]) / 2, (Y[r] + Y[r + 1]) / 2
            row = next(i for i, (a, b) in enumerate(rows_y) if a < cy < b)
            if rows_x[row][0] < cx < rows_x[row][1]:
                cells.add((c, r))
    room = Room(xs, ys, cells, S=(1, 5), T=(4, 1))
    val = {xs[i]: Fr(X[i + 1] - X[i]) for i in range(6)} | {ys[i]: Fr(Y[i + 1] - Y[i]) for i in range(6)}
    for name in 'vh':
        ax = room.axis(name)
        K = 3000
        h = ax.hits(val, K)
        print('m=%d axis %s strips %s hits with first winding |m|<=%d: %d' % (
            m, name, [(s[0], s[1]) for s in ax.strips], K, len(h)), h[:3])
