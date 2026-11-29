"""d259: bounded both-miss search for pyramid masks 763, 8051, 6131, 5111 with onepass_masks.both_miss.
Every gap in 1..G, every integer S and T in the residual cells. Usage: search_masks.py G budget_s [masks]; G may be a comma list of gap values"""
import sys, time
from itertools import accumulate, product
from multiprocessing import Pool
import onepass_masks as OM

def placements(mask, gx, gy):
    rows = OM.ROWS[mask]; cols = max(rows)
    X = list(accumulate(gx, initial=0)); Y = list(accumulate(gy, initial=0))
    sr = 0 if mask == 8051 else 3; tr = rows.index(cols)
    for sx in range(1, X[rows[sr]]):
        for sy in range(Y[sr] + 1, Y[sr + 1]):
            for tx in range(X[-2] + 1, X[-1]):
                for ty in range(Y[tr] + 1, Y[tr + 1]):
                    yield (sx, sy), (tx, ty)

def job(args):
    mask, gx, gy = args
    n = 0; out = []
    for S, T in placements(mask, gx, gy):
        n += 1
        if OM.both_miss(mask, gx, gy, S, T): out.append((mask, gx, gy, S, T))
    return n, out

if __name__ == '__main__':
    G = sys.argv[1]; vals = list(range(1, int(G) + 1)) if ',' not in G else [int(v) for v in G.split(',')]; budget = float(sys.argv[2])
    masks = [int(m) for m in sys.argv[3:]] or [763, 8051, 6131, 5111]
    for mask in masks:
        cols = max(OM.ROWS[mask])
        work = [(mask, gx, gy) for gx in product(vals, repeat=cols) for gy in product(vals, repeat=4)]
        t0 = time.time(); rooms = 0; finds = []
        with Pool() as pool:
            for n, out in pool.imap_unordered(job, work, chunksize=8):
                rooms += n; finds += out
                for f in out: print('BOTH-MISS', f, flush=True)
                if time.time() - t0 > budget: print('BUDGET STOP'); pool.terminate(); break
        print('mask', mask, 'G', G, 'gap vectors', len(work), 'placed rooms', rooms, 'both-miss', len(finds), 'wall s', round(time.time() - t0, 1), flush=True)
