# Exact steering check of four-sign-steering on the 9-column staircase (rescaled widths 1..9).
from fractions import Fraction as F
from math import gcd, floor
import sys
L = 5040  # L_h = L_v = 2*lcm(1..9)
def colh(i): return 9 - i          # column i spans rows [0, 9-i]
def rowlen(k): return 9 - k        # row k spans columns [0, 9-k]
def H(mark, n):
    ex, ey, X, Y = mark
    k = floor(Y); ln = rowlen(k); W = 2*ln
    tau = (Y - k) if ey == 1 else (k + 1 - Y)
    xi = X if ex == 1 else 2*ln - X
    xi2 = (xi + n*L*tau) % W
    return ((1, ey, xi2, Y) if xi2 < ln else (-1, ey, W - xi2, Y)), (xi2 - xi) % W, W
def V(mark, n):
    ex, ey, X, Y = mark
    i = floor(X); ln = colh(i); W = 2*ln
    tau = (X - i) if ex == 1 else (i + 1 - X)
    eta = Y if ey == 1 else 2*ln - Y
    eta2 = (eta + n*L*tau) % W
    return ((ex, 1, X, eta2) if eta2 < ln else (ex, -1, X, W - eta2)), (eta2 - eta) % W, W
def cyl(mark, axis):  # longitudinal coordinate and circumference
    ex, ey, X, Y = mark
    if axis == 'h':
        ln = rowlen(floor(Y)); return (X if ex == 1 else 2*ln - X), 2*ln
    ln = colh(floor(X)); return (Y if ey == 1 else 2*ln - Y), 2*ln
def tile(m): return (m[0], m[1], floor(m[2]), floor(m[3]))
def rnd(x, q):  # nearest multiple of q
    return q * floor(x / q + F(1, 2))
def rep(a, W):  # representative in (-W/2, W/2]
    a %= W
    return a - W if a > W/2 else a
def step(S, T, axis, goalS, goalT, p, q, s_int, d):
    # p: modulus with t = +s (h+ or v+); q: modulus with t = -s
    f = H if axis == 'h' else V
    xs, WS = cyl(S, axis); xt, WT = cyl(T, axis)
    a = rep(goalS - xs, WS); b = rep(goalT - xt, WT)
    u = rnd((a + b) / 2, F(L, p)); w = rnd((a - b) / 2, F(L, q))
    errS = abs(u + w - a); errT = abs(u - w - b)
    assert errS < F(1, 2) and errT < F(1, 2)
    for mod, amt in ((p, u), (q, w)):
        c = (amt / F(L, mod)); assert c.denominator == 1
        m = (int(c) * pow(s_int, -1, mod)) % mod
        n = m * d // mod
        S, dS, _ = f(S, n); T, dT, _ = f(T, n)
        # proof's prediction: source moves amt, target moves +amt (mod p) / -amt (mod q)
        sgn = 1 if mod == p else -1
        assert (dS - amt) % WS == 0, ('S shift mismatch', axis, mod)
        assert (dT - sgn*amt) % WT == 0, ('T shift mismatch', axis, mod)
    for M_ in (S, T):  # transverse and longitudinal coordinates stay nonintegral
        assert M_[2].denominator != 1 and M_[3].denominator != 1
    return S, T, max(errS, errT)
def run(name, s, t, d, hp, hm, vp, vm, sc, tc_path):
    print('==', name)
    for e in [(1,1),(-1,-1),(1,-1),(-1,1)]:
        g = gcd(gcd(2*d, 2*d), gcd(e[0]*t[0]-s[0], e[1]*t[1]-s[1]))
        print(' g%s%s =' % ('+' if e[0]>0 else '-', '+' if e[1]>0 else '-'), g if g < 10**6 else 'factored: ' + str([p for p in (2,3,5,7,11) if g % p == 0]) + ' (%d digits)' % len(str(g)))
    print(' parities s', (s[0]%2, s[1]%2), 't', (t[0]%2, t[1]%2), ' grid gcd x', gcd(d, gcd(s[0], t[0])), 'y', gcd(d, gcd(s[1], t[1])))
    assert all(d % m == 0 for m in (hp,hm,vp,vm))
    assert (t[1]-s[1]) % hp == 0 and (t[1]+s[1]) % hm == 0 and (t[0]-s[0]) % vp == 0 and (t[0]+s[0]) % vm == 0
    assert all(gcd(s[1], m) == 1 for m in (hp,hm)) and all(gcd(s[0], m) == 1 for m in (vp,vm))
    print(' Lh(1/h+ + 1/h-) =', float(L*(F(1,hp)+F(1,hm))), ' Lv(1/v+ + 1/v-) =', float(L*(F(1,vp)+F(1,vm))))
    S = (1, 1, F(s[0], d), F(s[1], d)); T = (1, 1, F(t[0], d), F(t[1], d))
    print(' S tile', tile(S), ' T tile', tile(T))
    sx, sy = sc; worst = 0
    for (cx, cy) in tc_path[1:]:
        ct = tile(T)[2:]
        axis = 'h' if cy == ct[1] else 'v'
        if axis == 'h':
            S, T, e = step(S, T, 'h', F(2*sx+1, 2), F(2*cx+1, 2), hp, hm, s[1], d)
        else:
            S, T, e = step(S, T, 'v', F(2*sy+1, 2), F(2*cy+1, 2), vp, vm, s[0], d)
        worst = max(worst, e)
        assert tile(S) == (1, 1, sx, sy) and tile(T) == (1, 1, cx, cy), (tile(S), tile(T))
    print(' steps', len(tc_path)-1, ' final S tile', tile(S), ' final T tile', tile(T), ' distinct', S != T, ' worst rounding error', float(worst))
    print(' final S', [float(v) for v in S[2:]], ' T', [float(v) for v in T[2:]])
def crt(pairs):
    x, m = 0, 1
    for r, mod in pairs:
        k = ((r - x) * pow(m, -1, mod)) % mod; x += m*k; m *= mod
    return x % m, m
path_c1 = [(1,7),(0,7),(0,8)]
# Control 1: k = 8 staircase family
k = 8; N = (3*5*7*11)**k; M = 4*N
a0,_ = crt([(1,3**k),(1,5**k),(-1,7**k),(-1,11**k)]); b0,_ = crt([(1,3**k),(-1,5**k),(1,7**k),(-1,11**k)])
a = a0 if a0 % 2 == 0 else a0 + N; b = b0 + 2*N
s1 = (M-1, 9*M-1); t1 = (M+a, 8*M-b)
run('control 1 (k=8 family, h+=7^8,h-=5^8,v+=11^8,v-=3^8)', s1, t1, M, 7**k, 5**k, 11**k, 3**k, (0,8), path_c1)
# Control 2: source tile (0,8), target tile (8,0)
P = [3**8, 5**8, 7**8, 11**8]; d = 2*P[0]*P[1]*P[2]*P[3]
rx,_ = crt([(0,2),(0,P[0]),(0,P[1]),(1,P[2]),(-1,P[3])]); ry,_ = crt([(0,2),(1,P[0]),(-1,P[1]),(0,P[2]),(0,P[3])])
s2 = (1, 8*d+1); t2 = (8*d+rx, ry)
path_c2 = [(8-i,0) for i in range(9)] + [(0,j) for j in range(1,9)]
run('control 2 (h+=3^8,h-=5^8,v+=7^8,v-=11^8), T tile (8,0) -> S tile (0,8)', s2, t2, d, *P, (0,8), path_c2)
