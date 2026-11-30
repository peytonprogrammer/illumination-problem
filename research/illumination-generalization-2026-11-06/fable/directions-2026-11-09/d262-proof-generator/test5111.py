"""d262 prediction 3: mask 5111 finite remainder (d259 mask5111-rounding.md) without hand witnesses.
Usage: test5111.py cross N | cegar"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'd259-pyramid-search'))
import onepass_masks
from gen import Room, cegar, lin, padd, psc, pmul
from xcheck import crosscheck

xs = ['x0', 'B', 'C', 't', 'A', 'xr']       # x, w-x, u-w, e-u, z-e, V-z
ys = ['q', 'hb', 'b', 'd', 'a', 'fa']       # q, h-b, b, d, a, f-a
cells = {(c, 0) for c in range(4)} | {(c, r) for r in (1, 2) for c in range(6)} \
    | {(c, 3) for c in range(3)} | {(c, r) for r in (4, 5) for c in (0, 1)}
room = Room(xs, ys, cells, S=(1, 5), T=(5, 2))
V, H = room.axis('v'), room.axis('h')
neg = lambda p: psc(p, -1)
region = [  # the seven inequalities of the finite certificate
    ('>', padd(pmul(lin('x0', 'B'), lin('b')), neg(pmul(lin('x0', 'B', 'C'), lin('d'))))),  # wb > ud
    ('>', padd(lin('d', 'b'), neg(lin('a')))),                                             # a < d+b
    ('>', padd(lin('B'), neg(lin('C')))),                                                  # C < B
    ('>', padd(lin('t', 'A'), neg(lin('B', 'C')))),                                        # D > 2L
    ('>=', padd(psc(lin('B', 'C'), 3), neg(lin('t', 'A')))),                               # D <= 4L
    ('>', padd(pmul(lin('a'), lin('C')), neg(pmul(lin('d'), lin('B'))))),                  # aC > dB
    ('>', padd(psc(lin('hb', 'b'), 6), neg(lin('q')))),                                    # q < 6h
]


def ref(val):
    g = {k: int(v) for k, v in val.items()}
    gx = (g['x0'] + g['B'], g['C'], g['t'], g['A'] + g['xr'])
    gy = (g['q'], g['hb'] + g['b'], g['d'], g['a'] + g['fa'])
    S = (g['x0'], g['q'] + gy[1] + g['d'] + g['a'])
    T = (g['x0'] + g['B'] + g['C'] + g['t'] + g['A'], g['q'] + g['hb'])
    v, h, _ = onepass_masks.lists(5111, gx, gy, S, T)
    return v, h


if __name__ == '__main__':
    if sys.argv[1] == 'cross':
        crosscheck(V, H, xs + ys, ref, int(sys.argv[2]))
    else:
        status, wits, extra = cegar(room, region, [V, H], K=40, timeout_s=60)
        print('STATUS', status)
        for ax, ws in wits.items():
            print(ax.name, len(ws), ws)
        if status.startswith('unsat'):
            Path('mask5111-gen.smt2').write_text(extra)
        elif status == 'both-miss':
            print('point', {k: str(v) for k, v in extra.items()})
