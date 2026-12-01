"""Exact Fraction checks of the constants cited in threshold-uniformity.md.
Each bound is monotone in the box variables, so box corners suffice."""
from fractions import Fraction as Fr
from math import floor

bmin, bmax = Fr(29, 10), Fr(31, 10)
cmin, cmax = Fr(1, 5), Fr(3, 10)
amin, amax = Fr(1, 100), Fr(1, 50)
tmax = Fr(1, 100)
hmax = Fr(1, 10**12)
ok = []

def chk(name, cond):
    ok.append(cond); print(('OK  ' if cond else 'FAIL') + ' ' + name)

# limit point inside the box
chk('limit (3,1/4,2/159,1/2,0) inside box', bmin < 3 < bmax and cmin < Fr(1,4) < cmax and amin < Fr(2,159) < amax)
# small residue: 17b/q + 1/8 < 1 with q > 64b
chk('17/64 + 1/8 < 1', Fr(17, 64) + Fr(1, 8) < 1)
# large residue: q(K-1)/2 - 2b(K+1) > q(15K-17)/32 > 2q for K>16 (b<q/64)
K = Fr(16)
chk('15K-17 > 64 at K=16', 15 * K - 17 > 64)
chk('16(K-1)-(K+1) = 15K-17', 16 * (K - 1) - (K + 1) == 15 * K - 17)
chk('Q - h > 16h needs Q > 17h; have Q > 64h', 64 > 17)
chk('first gate in large branch: 1/8 + 1/2 < 1', Fr(1, 8) + Fr(1, 2) < 1)
chk('(u-j)/u < h/(Q-h) < 1/2 with Q > 64h', Fr(1, 63) < Fr(1, 2))
# half period
chk('1/(2b) > 5/32 for b < 3.1', 1 / (2 * bmax) > Fr(5, 32))
chk('4/b >= 5/4 for b < 3.1', 4 / bmax >= Fr(5, 4))
Db_max = (bmin + cmax) / bmin; Db_min = 1 + cmin / bmax
chk(f'1 <= D/b <= 6/5 (range {float(Db_min):.4f}..{float(Db_max):.4f})', 1 <= Db_min and Db_max <= Fr(6, 5))
chk('-2 + 9/4 - (6/5)/8 == 1/10', -2 + Fr(9, 4) - Fr(6, 5) / 8 == Fr(1, 10))
slope = Fr(6, 5) + 4 / bmin
chk(f'slope D/b+4/b < 3 (max {float(slope):.4f})', slope < 3)
chk('3/64 < min(5/32, 1/10, 1/4)', Fr(3, 64) < min(Fr(5, 32), Fr(1, 10), Fr(1, 4)))
dmin, dmax = amin / 2, tmax + amax / 2
chk(f'1/200 < d < 1/8 (d in ({float(dmin)},{float(dmax)}))', dmin >= Fr(1, 200) and dmax < Fr(1, 8))
# e < 257h, |f1| < 1100h with D < 3.4
chk('e_c + h/b < 257h', 256 + 1 / bmin < 257)
chk('|f1| <= 1 + (b+c)*257 < 1100 (units of h)', 1 + (bmax + cmax) * 257 < 1100)
L = Fr(1, 200) / (512 * 257**2 * hmax)
chk(f'travel window length d/(512*257^2 h) > 8 (= {float(L):.1f})', L > 8)
chk('128 b 257^2 <= 512*257^2 for b < 4', 128 * bmax <= 512)
hcrit = Fr(1, 200) / (8 * 512 * 257**2)
print(f'     worst-case half-period step needs h < {float(hcrit):.3e}')
# reference choice
h = hmax
N = floor(1 / (256 * h))
chk('N >= 1/(512h)', N >= 1 / (512 * h))
chk('1/(2N) <= 256h', Fr(1, 2 * N) <= 256 * h)
chk('q > 32768 from 1/(4q) < 1/131072', Fr(131072, 4) == 32768)
chk('1024/32768 == 1/32', Fr(1024, 32768) == Fr(1, 32))
chk('2N <= 1/(128h)', 2 * N <= 1 / (128 * h))
chk('64 b < 32768', 64 * bmax < 32768)
chk('b/32 < 1/8 so |b(s0-alpha)| <= h/8', bmax / 32 < Fr(1, 8))
# recorded frontier membership (m large): h = 4/(8m+4-eps) < 1e-12
eps = Fr(1, 100)
m = 5 * 10**11
R = 8 * m + 4 - eps; P = 12 * m + eps
B = 8 * P / R; A = 12 * R / (159 * P)
b_, a_, h_, t_ = B / 4, A / 4, 4 / R, eps / R
al = (P - eps) / (R * b_)
chk(f'frontier at m=5e11 is in the box (h={float(h_):.2e})',
    bmin < b_ < bmax and amin < a_ < amax and 0 < t_ < tmax and abs(al - Fr(1, 2)) < Fr(1, 131072) and h_ < hmax)
m = 4 * 10**11
R = 8 * m + 4 - eps
chk('frontier at m=4e11 is NOT in the box (h >= 1e-12)', 4 / R >= hmax)
print('ALL OK' if all(ok) else 'SOME FAILED')
