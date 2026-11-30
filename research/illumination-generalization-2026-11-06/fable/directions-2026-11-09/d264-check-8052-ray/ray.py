"""Exact replay of one prescribed ray (Astra, orthoconvex-8052-wall-return.md, m=2).
Named room and named direction only. Dies at any vertex that isn't flat or fully interior."""
from fractions import Fraction as F
X = [0, 2, 16, 32, 224]; Y = [0, 1528, 1529, 1536, 3064]
ROWS = [(16, 32), (0, 32), (0, 224), (0, 2)]  # bottom to top
def inside(px, py):
    if not (Y[0] < py < Y[-1]): return False
    r = next(i for i in range(4) if Y[i] < py < Y[i + 1])
    return ROWS[r][0] < px < ROWS[r][1]
def cell(x, y, sx, sy, e=F(1, 10**9)):
    return inside(x + sx * e, y + sy * e)
def run(P, v, S, maxseg=10000):
    x, y = map(F, P); vx, vy = map(F, v); hr = vr = 0
    for _ in range(maxseg):
        ts = []
        for L in X:
            if vx and (L - x) / vx > 0: ts.append((L - x) / vx)
        for L in Y:
            if vy and (L - y) / vy > 0: ts.append((L - y) / vy)
        t = min(ts); nx, ny = x + vx * t, y + vy * t
        # does the segment pass through S?
        if vx: s = (S[0] - x) / vx
        else: s = (S[1] - y) / vy
        if 0 < s <= t and x + vx * s == S[0] and y + vy * s == S[1]:
            return 'reached S', hr, vr
        onx, ony = nx in X, ny in Y
        sx, sy = (1 if vx > 0 else -1), (1 if vy > 0 else -1)
        if onx and ony:
            q = {(a, b): cell(nx, ny, a, b) for a in (-1, 1) for b in (-1, 1)}
            if all(q.values()): pass
            elif q[(sx, 1)] == q[(sx, -1)] and q[(-sx, 1)] == q[(-sx, -1)] and q[(-sx, sy)] and not q[(sx, sy)] and q[(-sx, -sy)]:
                vx = -vx; hr += 1
            elif q[(1, sy)] == q[(-1, sy)] and q[(1, -sy)] == q[(-1, -sy)] and not q[(sx, sy)] and q[(sx, -sy)]:
                vy = -vy; vr += 1
            else:
                return 'vertex hit at %s' % ((nx, ny),), hr, vr
        elif onx:
            if not cell(nx, ny, sx, 0): vx = -vx; hr += 1
        elif ony:
            if not cell(nx, ny, 0, sy): vy = -vy; vr += 1
        x, y = nx, ny
    return 'max segments', hr, vr
assert inside(17, 1526) and inside(1, 2040)
print(run((17, 1526), (-78, 281), (1, 2040)))
