"""D232 claim 4: six-reflex (a,t,B)=(1,1,1) roof itinerary, exact.
Enumerate every lattice point of every parity coset in the open box (and on the
smooth closed face z_3 = 16), then trace each event vector's chords exactly."""
import itertools, sys, time, math
from fractions import Fraction as F
sys.path.insert(0, __import__('os').path.abspath(__file__).rsplit('/', 2)[0] + '/d231-review-gate-box')
import gatebox as G
t0 = time.process_time()
a, t, Bq = 1, 1, 1
b = a + Bq; D = b + a
tiers = [(-a, 0, 0, 20*t), (0, a, 0, 8*t), (a, b, 7*t, 17*t), (b, D, 16*t, 24*t), (D, D + 3*a, 16*t, 25*t)]
V = G.room_from_tiers(tiers); S0 = (7*t, 0); T = (20*t, D)
print("room", V, "reflex,area", G.check_room(V))
ys, S = G.slabs(V)
its = [it for it in G.itineraries(V, S0, T, 4) if [e[0] for e in it[1]] == [a, b, D, D + 3*a]]
assert len(its) == 1
it = its[0]; visits, events = it
print("travels", [h for _, h in visits], "widths", [s[4]-s[3] for s, _ in visits])
print("box", [(e[0], e[1], e[2]) for e in events])
Ld = G.lattice_data(it); g = len(events)
Bv = Ld['basis']
Bmat = [[Bv[j][i] for j in range(g)] for i in range(g)]; Bi = G.inv(Bmat)
print("covol", Ld['covol'], "lemma1", Ld['lemma1_in'], Ld['lemma1_cov'])

def all_points(eps, closed_face=None):
    p, x0, u0, sig = G.coset_point(it, S0, T, eps, [0]*(g+1))
    lo, hi = [], []
    for i, (_, J, _) in enumerate(events):
        s = sig[i+1]; lo.append(J[0] if s == 1 else -J[1]); hi.append(J[1] if s == 1 else -J[0])
    corners = list(itertools.product(*[(lo[i], hi[i]) for i in range(g)]))
    cr = []
    for tt in range(g):
        vals = [sum(Bi[tt][i]*(cn[i]-u0[i]) for i in range(g)) for cn in corners]
        cr.append(range(math.floor(min(vals)), math.ceil(max(vals)) + 1))
    open_hits, face_hits = [], []
    for c in itertools.product(*cr):
        uu = [u0[i] + sum(c[tt]*Bv[tt][i] for tt in range(g)) for i in range(g)]
        xx = [sig[i+1]*uu[i] for i in range(g)]
        if all(events[i][1][0] < xx[i] < events[i][1][1] for i in range(g)):
            open_hits.append(xx)
        elif closed_face is not None:
            i0, val = closed_face
            if xx[i0] == val and all(events[i][1][0] < xx[i] < events[i][1][1] for i in range(g) if i != i0):
                face_hits.append(xx)
    return open_hits, face_hits, sig

def windings(eps, xx):
    """all (p,k) with |k_0|<=40 reproducing event vector xx in coset eps."""
    sig = [1]
    for e in eps: sig.append(sig[-1]*(1 if e == 0 else -1))
    us = [F(S0[0])] + [sig[i+1]*xx[i] for i in range(g)] + [sig[g+1]*T[0]]
    w = [s[4]-s[3] for s, _ in visits]; h = [hh for _, hh in visits]
    cs = [0 if eps[j] == 0 else 2*sig[j]*visits[j][0][3] for j in range(g+1)]
    out = []
    for k0 in range(-40, 41):
        p = F(us[1] - us[0] + cs[0] + 2*w[0]*k0, h[0])
        ks = [k0]
        for j in range(1, g+1):
            kj = (us[j] + p*h[j] - cs[j] - us[j+1]) / (2*w[j])
            if kj.denominator != 1: break
            ks.append(int(kj))
        else:
            pp, x, _, _ = G.coset_point(it, S0, T, eps, ks)
            assert pp == p and x == list(xx)
            out.append((p, ks))
    return out

H = sum(h for _, h in visits)
lit = []
for eps in itertools.product((0, 1), repeat=g+1):
    oh, fh, sig = all_points(eps, closed_face=(2, F(16)))
    if oh or fh:
        lit.append(eps)
        print("eps", ''.join(map(str, eps)), "open hits", [[str(v) for v in xx] for xx in oh],
              "face z3=16 hits", [[str(v) for v in xx] for xx in fh])
        for kind, pts in (("open", oh), ("face", fh)):
            for xx in pts:
                ws = windings(eps, xx)
                ws.sort(key=lambda pk: abs(pk[0]))
                print(f"   {kind} event vector: {len(ws)} chords with |k0|<=40; smallest |slope|:")
                for p, ks in ws[:3]:
                    st, ev, Q = G.trace(V, S0, T, p, 1, H, ys)
                    fo, onb = G.follows(it, ev) if st == 'ok' else (False, False)
                    ok = st == 'ok' and fo and Q == (T[0], T[1])
                    nref = None
                    print(f"     slope dx/dy={p} k={ks} trace={st} follows={fo} onboundary={onb} end={Q} LEGAL_S_to_T={ok}")
                    print(f"       traced events {[(L, str(x), kd, ow) for (L, x, kd, ow) in ev]}")
print("parity cosets with an open-box hit:", sum(1 for e in lit), "of", 2**(g+1))
print(f"CPU {time.process_time()-t0:.2f}s")
