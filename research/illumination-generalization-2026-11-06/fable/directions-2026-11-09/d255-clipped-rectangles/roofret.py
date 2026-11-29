# d255 stage 3: cusp-parabolic returns ("walk out, twist until the tuple recurs, walk back") on the two-ended room.
import sys, time
from itertools import permutations
sys.path.insert(0, '../d253-affine-blocks'); sys.path.insert(0, '../d252-marked-affine-action'); sys.path.insert(0, '../d249-nielsen-class'); sys.path.insert(0, '../d239-lattice-lines')
import blocks as B, marked as Mk, hurwitz as H, fp, foldtest as F, clipped_lib as CL
mul, inv, conj = H.mul, H.inv, Mk.conj
L = int(sys.argv[1]); depth = int(sys.argv[2]); budget = float(sys.argv[3]); t0 = time.time()
roof = [(0, 1, 2), (1, 2, 4), (2, 4, 3), (4, 4 + L, 1), (4 + L, 6 + L, 4), (6 + L, 8 + L, 3), (8 + L, 9 + L, 2)]
cells = {(x, y) for x0, x1, hh in roof for x in range(x0, x1) for y in range(hh)}
recs = H.recs_of(cells); cs = sorted(cells); n = len(recs); gens = [tuple(g) for g in F.perms(recs)[0]]; e = tuple(range(n))
for p in permutations(range(4)):
    t = e
    for i in p: t = mul(t, gens[i])
    if t == e: break
tup = tuple(gens[i] for i in p)
start, ys = Mk.canon4(tup, n, allmin=True); y0 = ys[0]; assert len(ys) == 1
def step(v, W, g):                    # g in 0..3: (pos, sign)
    a, b, c, d = v; pos = g // 2; z = mul(a, b) if pos == 0 else mul(b, c)
    if g % 2: z = inv(z)
    u = list(v); Wn = list(W)
    for k in (pos, pos + 1): u[k] = conj(u[k], z); Wn[k] = mul(Wn[k], z)
    u, y = Mk.canon4(tuple(u), n)
    return u, [mul(w, y) for w in Wn]
words = [()]
for _ in range(depth): words += [w + (g,) for w in words if len(w) == len(words[-1]) or True for g in range(4) if not w or w[-1] != g ^ 1]
words = sorted(set(words), key=lambda w: (len(w), w))
hs = set(); widths = []; done = 0
for w in words:
    if time.time() - t0 > budget: break
    v, W = start, [e] * 4
    for g in w: v, W = step(v, W, g)
    for tw in ((0,), (2,), (0, 2)):
        def twist(u, Wn):
            for g in tw: u, Wn = step(u, Wn, g)
            return u, Wn
        u, Wn = twist(v, W); k = 1
        while u != v and k < 3000: u, Wn = twist(u, Wn); k += 1
        if u != v: widths.append(-1); continue
        widths.append(k)
        for g2 in reversed(w): u, Wn = step(u, Wn, g2 ^ 1)
        assert u == start
        hs.add(tuple(Wn))
    done += 1
print('roof L=%d: n %d | words used %d of %d (depth %d) | cusp widths %s | returns %d | seconds %.0f' % (L, n, done, len(words), depth, sorted(widths), len(hs), time.time() - t0), flush=True)
d = dict(p=p, start=start, y0=y0, hs=hs, gens=gens, cs=cs, n=n, tuples=0, capped=True, deck=1)
CL.report(d)
