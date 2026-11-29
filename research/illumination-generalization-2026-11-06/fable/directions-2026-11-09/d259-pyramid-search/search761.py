"""d259: bounded search for mask-761 pyramid rooms where both one-pass lists miss.
Reuses d238 onepass.sweep. Inner sizes <= N; only tuples with wb > ud (outside d172)."""
import sys, time
from math import lcm
from multiprocessing import Pool
sys.path.insert(0, '../d238-w10-theorem')
from onepass import sweep

def hits_any(segs, start, target, period, den):
    return any(sweep(segs, start, target, n, den) for n in range(period))

def both_miss(w, u, V, q, h, d, f, x, z, a, b):
    D = a + d + b
    vsegs = [(0, w, a, {w}), (0, u, d, {u}), (0, V, b, set())]
    if hits_any(vsegs, x, z, 2 * D * lcm(w, u, V), D): return False
    Dh = z - x
    hsegs = [(0, h, z - u, {h}), (0, h + d, u - w, {0, h + d}), (-q, h + d + f, w - x, set())]
    return not hits_any(hsegs, h - b, h + d + a, 2 * Dh * lcm(h, h + d, q + h + d + f), Dh)

def outers(w, u, h, d, x, z, a, b):
    yield z + 1, 1, a + 1
    P = b * lcm(w, u); V = P * (z // P + 1)
    U = h + d; Pp = (w - x) * lcm(h, U)
    q = (-(U + a)) % Pp or Pp
    f = (-(q + U)) % Pp
    while f <= a: f += Pp
    yield V, q, f

def job(t):
    w, u, h, d, x, z, a, b = t
    out = []
    for V, q, f in outers(*t):
        p = (w, u, V, q, h, d, f, x, z, a, b)
        if both_miss(*p): out.append(p)
    return t, out

def tuples(N):
    for z in range(4, N + 1):
        for u in range(3, z):
            for w in range(2, u):
                for x in range(1, w):
                    for h in range(2, N + 1):
                        for b in range(1, h):
                            for d in range(1, N + 1):
                                if w * b <= u * d: continue
                                for a in range(1, N + 1):
                                    yield (w, u, h, d, x, z, a, b)

if __name__ == '__main__':
    N = int(sys.argv[1]); budget = float(sys.argv[2])
    t0 = time.time(); n = 0; finds = []
    with Pool() as pool:
        for t, out in pool.imap_unordered(job, tuples(N), chunksize=64):
            n += 1; finds += out
            for p in out: print('BOTH-MISS', p, flush=True)
            if time.time() - t0 > budget: print('BUDGET STOP'); pool.terminate(); break
    print('N', N, 'inner tuples', n, 'both-miss rooms', len(finds), 'wall s', round(time.time() - t0, 1))
