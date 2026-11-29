# Which permutations of the regular lifts do the three base parabolic elements give? (Is there a transposition for a Jordan-type argument?)
import sys
from itertools import permutations
sys.path.insert(0, '.'); sys.path.insert(0, '../d249-nielsen-class'); sys.path.insert(0, '../d239-lattice-lines')
import marked as Mk, hurwitz as H, fp, foldtest as F
mul, inv, conj = H.mul, H.inv, Mk.conj
def step(v, W, word):
    v = list(v); W = list(W)
    for pos in word:
        z = mul(v[pos], v[pos + 1])
        for k in (pos, pos + 1): v[k] = conj(v[k], z); W[k] = mul(W[k], z)
    return v, W
def run(name, cells):
    recs = H.recs_of(cells); n = len(recs); gens = [tuple(g) for g in F.perms(recs)[0]]; e = tuple(range(n))
    for p in permutations(range(4)):
        t = e
        for i in p: t = mul(t, gens[i])
        if t == e: break
    tup = tuple(gens[i] for i in p)
    start, y0 = Mk.canon4(tup, n)
    print(name, 'n', n)
    for label, word in (('twist of poles 1,2', (0,)), ('twist of poles 2,3', (1,)), ('product of both', (0, 1))):
        v, W = list(start), [e] * 4; m = 0
        while True:
            v, W = step(v, W, word); m += 1
            u, y = Mk.canon4(tuple(v), n)
            if u == start: W = [mul(w, y) for w in W]; break
            if m > 5000: print('  no return'); return
        out = []
        for k in range(4):
            X = [C for C in Mk.cycles(start[k]) if len(C) == 2]
            if len(X) < 2: out.append('%s: q %d' % (fp.CLS[p[k]], len(X))); continue
            idx = {C: j for j, C in enumerate(X)}
            perm = tuple(idx[frozenset(W[k][x] for x in C)] for C in X)
            out.append('%s: %s' % (fp.CLS[p[k]], [c for c in H.ctype(perm)]))
        print('  %-20s returns after %3d steps | cycle type on lifts, per class: %s' % (label, m, '; '.join(out)))
if __name__ == '__main__':
    rect = lambda w, h: {(x, y) for x in range(w) for y in range(h)}
    rooms = {'L11': rect(3, 4) - {(2, 3)}, 'L14': rect(3, 5) - {(2, 4)}, 'L15': rect(4, 4) - {(3, 3)}, 'P10': rect(3, 3) | {(3, 0)}}
    for name in sys.argv[1:] or rooms: run(name, rooms[name])
