"""Named cases for the d269 review. Run: /tmp/illum-smt/bin/python cases.py

Every room is fixed by the rational parameters printed with it. Each case
traces exactly one ray (plus one perturbed control ray for case T1).
"""
import time
from fractions import Fraction as Fr
from replay import Room, trace, large_denominator, half_period, \
    choose_reference, report, rnd

t0 = time.process_time()
results = {}

# ---------------------------------------------------- large denominator
b, c, a = Fr(3), Fr(1, 4), Fr(1, 80)
p, q = 105, 211
s0, Q = Fr(p, q), Fr(1, q)
h = Fr(1, 20000)                       # < 1/(64 q) = 1/13504
alpha = s0 + h / (16 * b)              # b(s0-alpha) = -h/16
k = 104


def tee(name, room, fn):
    s, info = fn(room)
    results[name] = report(name, room, s, info)
    return s, info


# T1: Delta = 0 exactly (target on the grid boundary), small-residue branch
t = 1 - a * s0 - 2 * Q * k
r1 = Room(b, c, a, t, h, alpha)
s1, info1 = tee('T1 large-den, Delta=0', r1, lambda r: large_denominator(r, p, q))
# control: the same room with the slope moved by 1e-9 must not hit T
ctrl = trace(r1, abs(s1) + Fr(1, 10**9), max_events=40000)
print('   control (slope + 1e-9):', {kk: ctrl[kk] for kk in ctrl if kk != 'slope'})
results['T1 control misses'] = not ctrl.get('hit')

# T2: Delta = 0, alpha = s0 and c tuned so that f = 0 mod 2h: e = 0, F = 0,
# so the developed line meets a floor corner at j = q exactly.
m = rnd((Fr(1, 4) * s0 / h + 1) / 2)
c2 = (2 * m - 1) * h / s0
assert Fr(1, 5) < c2 < Fr(3, 10)
r2 = Room(b, c2, a, t, h, s0)
s2, info2 = tee('T2 large-den, corner at j=q', r2, lambda r: large_denominator(r, p, q))
assert s2 == s0 and info2['F_over_h'] == 0
# the uncut ray must hit the convex floor corner exactly at travel q after entry
uncut = trace(Room(b, c2, a, Fr(1, 3), h, s0), s2, max_events=20000)
print('   same ray with T moved away (expect a corner hit):',
      {kk: uncut[kk] for kk in uncut if kk != 'slope'})
results['T2 uncut ray hits floor corner'] = uncut.get('corner') in (
    (r2.x2, r2.y0), (r2.x3, r2.y0))

# T3: Delta = Q/2 (large residue, keep class)
t3 = 1 - a * s0 - Q / 2 - 2 * Q * k
tee('T3 large-den, Delta=Q/2', Room(b, c, a, t3, h, alpha),
    lambda r: large_denominator(r, p, q, pick=lambda D: D > 16 * h))

# T4: Delta = Q exactly (other grid boundary)
t4 = 1 - a * s0 - Q - 2 * Q * k
tee('T4 large-den, Delta=Q', Room(b, c, a, t4, h, alpha),
    lambda r: large_denominator(r, p, q, pick=lambda D: D == Q))

# T5: switched class with d > Q, designed so the developed line meets a
# floor corner one grid step above its center, at travel j < u.
j0 = (-pow(p, -1, 2 * q)) % (2 * q)
j1 = (j0 + q) % (2 * q)
assert (j1 * p) % (2 * q) == q - 1
twoJ = (j1 + 2) if j1 % 2 == 0 else (j1 + 1)
g = Fr(twoJ - j1) + a                   # U = 2J + a = j1 + g  (mod 2q)
U0 = Fr(twoJ % (2 * q)) + a
Fstar = h / 4
# iterate the travel choice (depends on K = d/h only through 2b(K+1))
delta = Fr(0)
for _ in range(3):
    K = (Q + delta) / h
    lo = 2 * b * (K + 1)
    u = U0 + (int((lo - U0) // (2 * q)) + 1) * 2 * q
    j = u - g
    delta = g * (Q - Fstar) / j
d = Q + delta
assert 0 < delta < h
e = delta / g
Zf = (u * s0 + d) % 2
Zf = Zf - 2 if Zf > 1 else Zf
t5 = 1 - abs(Zf)
i5 = rnd((Fr(1, 4) * (s0 + e) - Fstar + b * e + h) / (2 * h))
c5 = (Fstar - b * e - h + 2 * h * i5) / (s0 + e)
assert Fr(1, 5) < c5 < Fr(3, 10) and 0 < t5 < 1 - h
r5 = Room(b, c5, a, t5, h, s0)
s5, info5 = tee('T5 large-den, switch, floor corner above centre',
                r5, lambda r: large_denominator(
                    r, p, q, pick=lambda D: Q - h < D < Q))
F5 = info5['F_over_h'] * h
print('   design: F=h/4?', F5 == Fstar, ' residual at j hits Q?',
      F5 + j * (s5 - s0) == Q, ' j =', j, ' u =', info5['u'],
      ' target at 2j-u =', 2 * j - info5['u'])
uncut5 = trace(Room(b, c5, a, Fr(1, 3), h, s0), s5, max_events=20000)
print('   same ray with T moved away (expect floor corner at travel j):',
      {kk: uncut5[kk] for kk in uncut5 if kk != 'slope'})
results['T5 uncut ray hits floor corner'] = uncut5.get('corner') in (
    (r5.x2, r5.y0), (r5.x3, r5.y0))
results['T5 design reproduced'] = (info5['branch'] == 'large-boundary-switch'
                                   and info5['u'] == u and F5 == Fstar)

# ---------------------------------------------------- half-period reference
hh = Fr(1, 10**6)
# The travel window needs e = O(h/b); at h = 1e-6 that means e_c = O(h).
# (The note's worst case e_c = 256h needs h < 1.8e-11; see review.)
for name, al in (('T6 half, alpha>1/2', Fr(1, 2) + hh / 10),
                 ('T7 half, alpha<1/2 (reflected image)', Fr(1, 2) - hh / 7),
                 ('T8 half, alpha=1/2', Fr(1, 2))):
    tee(name, Room(b, c, a, Fr(1, 200), hh, al), half_period)

# forced seam positions with alpha = 1/2: solve the seam equation for c
#   h(1+v0) + c(1/2 + h v0/b) = (2i+1)h
for name, v0 in (('T9 half, seam at 1/2', Fr(1, 2)),
                 ('T10 half, seam at 1/32', Fr(1, 32))):
    i = rnd((Fr(1, 4) * (Fr(1, 2) + hh * v0 / b) / hh + v0) / 2)
    cc = (2 * i - v0) * hh / (Fr(1, 2) + hh * v0 / b)
    assert Fr(1, 5) < cc < Fr(3, 10)
    room = Room(b, cc, a, Fr(1, 200), hh, Fr(1, 2))
    s, info = tee(name, room, half_period)
    assert info['seam'] == [v0], info['seam']

# -------------------------------------------- reference choice at h < 1e-12
H = Fr(1, 10**13)
for al in (Fr(1, 2) + Fr(1, 1000003), Fr(1, 2) - Fr(1, 1000002),
           Fr(1, 2) + Fr(1, 10**11), Fr(1, 2) + Fr(141421356237, 10**17),
           Fr(1, 2) - Fr(7, 2**20)):
    kind, pp, qq, N = choose_reference(al, H)
    line = f"[ref] alpha-1/2={float(al - Fr(1, 2)):.3e} -> {kind}, q={qq}, N={N}"
    room = Room(b, c, a, Fr(1, 200), H, al)
    if kind == 'half':
        # arithmetic only: the replay would need ~1e11 contacts
        s, info = half_period(room)
        line += f" case={info['case']} u={float(info['u']):.3e}"
    else:
        s, info = large_denominator(room, pp, qq)
        line += f" branch={info['branch']} u={float(info['u']):.3e}"
    print(line)

print('summary:', results)
print('all pass:', all(results.values()))
print('cpu seconds: %.1f' % (time.process_time() - t0))
