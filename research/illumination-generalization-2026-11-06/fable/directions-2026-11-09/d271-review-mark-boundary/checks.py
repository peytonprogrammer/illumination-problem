"""D271 hand-check helpers. No rooms, rays, directions or words are searched.

1. Dimension and rel arithmetic for the room stratum Q(1^r,-1^(r+4)), r=1..3.
2. Automorphisms of K4 and the triangular prism: cycle types of order-3 elements.
3. Riemann-Hurwitz bookkeeping for the pillowcase map at n=4 and n=6, r=3.
4. Reflex branches of z^3=w^3 (and a z^3 + b w^3 = 0) on Q coordinates.
"""
from itertools import permutations
import cmath

print("1. strata")
for r in range(1, 4):
    g = r + 1
    dimQ = (2 * r + 4) - 2          # genus-0 quadratic stratum: n - 2
    dimH = 2 * g + r - 1            # H(2^r)
    relH = dimH - 2 * g
    print(f"  r={r}: g={g} dimQ={dimQ} (=2g: {dimQ == 2*g}) dimH(2^r)={dimH} rel(H)={relH}")

def autos(n, edges):
    E = {frozenset(e) for e in edges}
    out = []
    for p in permutations(range(n)):
        if {frozenset((p[a], p[b])) for a, b in E} == E:
            out.append(p)
    return out

def order(p):
    k, q = 1, p
    ident = tuple(range(len(p)))
    while q != ident:
        q = tuple(p[i] for i in q); k += 1
    return k

def cycles(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen: continue
        c, j = 0, i
        while j not in seen:
            seen.add(j); j = p[j]; c += 1
        out.append(c)
    return sorted(out, reverse=True)

print("2. graphs")
K4 = [(a, b) for a in range(4) for b in range(a + 1, 4)]
prism = [(0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(0,3),(1,4),(2,5)]
for name, n, E in [("K4", 4, K4), ("prism", 6, prism)]:
    A = autos(n, E)
    o3 = {tuple(cycles(p)) for p in A if order(p) == 3}
    print(f"  {name}: |Aut|={len(A)} vertex-transitive={len({p[0] for p in A}) == n} order-3 cycle types={sorted(o3)}")

print("3. Riemann-Hurwitz for f:Q->B of degree n with r=3")
for n in (4, 6):
    r = 3
    convex = r + 4
    reg = 4 * n - convex - 3 * r    # sheets over poles not at corners, each of local degree 2
    print(f"  n={n}: regular points over poles = {reg // 2} (sheets {reg}); sum(e-1) = {reg//2 + 2*r} vs 2n-2 = {2*n-2}")

print("4. reflex branches")
for a, b in [(1, -1), (1, 1)]:
    lams = [cmath.rect(1, 0) * (complex(-a / b)) ** (1/3) * cmath.exp(2j * cmath.pi * k / 3) for k in range(3)]
    for lam in lams:
        l2 = lam * lam
        tag = "excluded (lambda^2=1)" if abs(l2 - 1) < 1e-12 else f"Q branch v = {l2.real:+.3f}{l2.imag:+.3f}i * u, |1-lambda^2|={abs(1-l2):.3f}"
        print(f"  a={a:+d} b={b:+d} lambda={lam.real:+.3f}{lam.imag:+.3f}i : {tag}")
