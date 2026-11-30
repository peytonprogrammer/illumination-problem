"""First test for d262: cross-check witness hits against d238 onepass.py, then run
CEGAR on Astra's four necessary inequalities for mask 761.
Usage: test761.py cross | cegar [v|vh]"""
import sys, random
from fractions import Fraction as Fr
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'd238-w10-theorem'))
import onepass
from gen import Room, cegar, lin, padd, psc, pmul, peval

xs = ['x0', 'x1', 'x2', 'x3', 'x4']        # x, w-x, u-w, z-u, V-z
ys = ['q', 'hb', 'b', 'd', 'a', 'fa']       # q, h-b, b, d, a, f-a
cells = {(c, 0) for c in (0, 1)} | {(c, r) for r in (1, 2) for c in range(5)} \
    | {(c, 3) for c in range(3)} | {(c, r) for r in (4, 5) for c in (0, 1)}
room = Room(xs, ys, cells, S=(1, 5), T=(4, 2))
V, H = room.axis('v'), room.axis('h')

# Astra's four necessary inequalities (mask761-proof.md).
region = [
    ('>', padd(pmul(lin('x0', 'x1'), lin('b')), psc(pmul(lin('x0', 'x1', 'x2'), lin('d')), -1))),  # wb > ud
    ('>', padd(lin('d', 'b'), psc(lin('a'), -1))),                                               # a < L
    ('>=', padd(lin('x1', 'x2'), psc(lin('x3'), -1))),                                           # D' <= 2L'
    ('>=', padd(psc(lin('x1'), 3), psc(lin('x2'), -1))),                                         # d' <= 3b'
]


def params(val):
    x, w = val['x0'], val['x0'] + val['x1']
    u = w + val['x2']; z = u + val['x3']; Vv = z + val['x4']
    q, b, d, a = val['q'], val['b'], val['d'], val['a']
    h = val['hb'] + b; f = a + val['fa']
    return [int(t) for t in (w, u, Vv, q, h, d, f, x, z, a, b)]


def cross(trials=40, seed=1):
    rnd = random.Random(seed)
    bad = 0
    for t in range(trials):
        val = {v: Fr(rnd.randint(1, 3)) for v in xs + ys}
        p = params(val)
        (Pv, vh), (Ph, hh), _ = onepass.lists(*p)
        for ax, P, ref, sgn in ((V, Pv, set(vh), 'v'), (H, Ph, set(hh), 'h')):
            D = peval(ax.D, val)
            W1 = peval(ax.width(0), val)
            T1 = peval(ax.Tg[0], val) if ax.Tg else D
            K = int(P * T1 / (D * 2 * W1)) + 3
            mine = set()
            for w, N in ax.hits(val, K):
                assert N.denominator == 1
                if sgn == 'v':
                    n = N
                else:
                    _, _, (alpha, fk) = ax.build(w)
                    n = -(1 if fk == 'D' else -1) * alpha * N
                mine.add(int(n) % P)
            if mine != ref:
                bad += 1
                print('MISMATCH', ax.name, p, 'mine-ref', sorted(mine - ref)[:8], 'ref-mine', sorted(ref - mine)[:8])
        print('room', t, p, 'hits v,h', len(vh), len(hh), 'ok' if not bad else 'bad=%d' % bad, flush=True)
    print('cross-check rooms', trials, 'mismatched axis lists', bad)


if __name__ == '__main__':
    if sys.argv[1] == 'cross':
        cross(int(sys.argv[2]) if len(sys.argv) > 2 else 40)
    else:
        axes = [V] if (sys.argv[2:] or ['v'])[0] == 'v' else [V, H]
        status, wits, extra = cegar(room, region, axes, K=40, timeout_s=60)
        print('STATUS', status)
        for ax, ws in wits.items():
            print(ax.name, ws)
        if status.startswith('unsat'):
            Path('mask761-gen.smt2').write_text(extra)
        elif status == 'both-miss':
            print('point', {k: str(v) for k, v in extra.items()})
