"""d250 checks. Part A: canonical Pi invariants on stored FPDARK rows. Part B: two-cell block partner swap on hand-written rooms.
Run from this directory: python3 checks.py"""
import sys, ast
from collections import Counter
D = __import__('os').path.abspath(__file__).rsplit('/', 2)[0]
sys.path.insert(0, D + '/d239-lattice-lines')
import foldtest as F, fp

def edge_invs(cs):
    """V[e], H[f]: cross the vertical edge on x = e mod 2 / horizontal edge on y = f mod 2 (self at a wall). Cell = lower-left corner."""
    ix = {c: i for i, c in enumerate(cs)}
    V = {e: [ix.get((x - 1 if x % 2 == e else x + 1, y), i) for i, (x, y) in enumerate(cs)] for e in (0, 1)}
    H = {f: [ix.get((x, y - 1 if y % 2 == f else y + 1), i) for i, (x, y) in enumerate(cs)] for f in (0, 1)}
    return V, H

def mul(a, b): return [b[x] for x in a]
def cycles(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen: continue
        c, j = [], i
        while j not in seen: seen.add(j); c.append(j); j = p[j]
        out.append(c)
    return out

def quot(p, part):
    q = {}
    for i, t in enumerate(p): q[part[i]] = part[t]
    return [q[b] for b in sorted(q)] if sorted(q) == list(range(len(q))) else q

def respects(p, part):
    img = {}
    for i, t in enumerate(p):
        if img.setdefault(part[i], part[t]) != part[t]: return False
    return True

def sites(cs):
    s = set(cs); cnt = Counter()
    for x, y in cs:
        for dx in (0, 1):
            for dy in (0, 1): cnt[(x + dx, y + dy)] += 1
    return cnt

def star(cs, P):
    ix = {c: i for i, c in enumerate(cs)}; x, y = P
    return [ix[c] for c in ((x - 1, y - 1), (x, y - 1), (x - 1, y), (x, y))]

def partA():
    print('== Part A: stored FPDARK rows')
    for line in open(D + '/d242-transitivity/full-d237.rows.tsv'):
        f = line.rstrip('\n').split('\t')
        if 'FPDARK' not in f[3]: continue
        S, T = ast.literal_eval(f[4]), ast.literal_eval(f[5]); v = list(map(int, f[6].split()[3:]))
        recs = [v[k:k + 6] for k in range(0, len(v), 6)]
        cs = [(r[0], r[1]) for r in recs]; n = len(cs)
        gens, _ = F.perms(recs); V, H = edge_invs(cs)
        # pole perm at parity (px,py) vs V[px]*H[py]
        okpole = all(sorted(map(len, cycles(mul(V[px], H[py])))) == sorted(map(len, cycles(gens[i])))
                     and (mul(V[px], H[py]) == gens[i] or mul(H[py], V[px]) == gens[i]) for i, (px, py) in enumerate(fp.CLS))
        cnt = sites(cs); r = sum(1 for p, c in cnt.items() if c == 3)
        a = (S[0] % 2, S[1] % 2); ai = fp.CLS.index(a)
        interior = cnt[S] == 4 and cnt[T] == 4
        print(f[2], 'S', S, 'T', T, 'n', n, 'r', r, 'W', f[0], 'interior marks' if interior else 'wall mark(s): outside note scope',
              'pole=VH ok' if okpole else 'POLE MISMATCH')
        if not interior: continue
        pairs = [(i, g[i]) for c, g in enumerate(gens) if c != ai for i in range(n) if g[i] != i and g[g[i]] == i]
        part = fp.canon(fp.partition_from(gens, n, pairs)); m = len(set(part)); k = n // m
        edge_ok = all(respects(p, part) for p in list(V.values()) + list(H.values()))
        z = q = 0; types = {}
        for c, g in enumerate(gens):
            qp = quot(g, part); ls = sorted(map(len, cycles(qp))); types[fp.CLS[c]] = ls
            z += ls.count(3); q += ls.count(2)
            assert max(ls) <= 3
        bs, bt = {part[i] for i in star(cs, S)}, {part[i] for i in star(cs, T)}
        # marked quotient points at a: cycles of the quotient a-permutation meeting the star blocks
        qa = cycles(quot(gens[ai], part)); ps = [tuple(c) for c in qa if set(c) & bs]; pt = [tuple(c) for c in qa if set(c) & bt]
        print('   Pi: k', k, 'm', m, 'z', z, 'q', q, 'edge-invariant', edge_ok, 'quotient types', types)
        print('   n=km', n == k * m, '| q=2m-2-2z', q == 2 * m - 2 - 2 * z, '| 2q<=m', 2 * q <= m, '| kz<=r', k * z <= r,
              '| 3n<=5r', 3 * n <= 5 * r, '(%d vs %d)' % (3 * n, 5 * r), '| z>=3', z >= 3)
        print('   star blocks S', sorted(bs), 'T', sorted(bt), '| marked points S', ps, 'T', pt, 'disjoint', not (set(ps) & set(pt)))

def rect(w, h, x0=0, y0=0): return {(x0 + i, y0 + j) for i in range(w) for j in range(h)}
ROOMS = {
    'sq2x2': rect(2, 2), 'rect2x3': rect(2, 3), 'rect2x4': rect(2, 4), 'rect3x3': rect(3, 3), 'rect3x4': rect(3, 4),
    'rect2x6': rect(2, 6), 'T4': {(0, 0), (1, 0), (2, 0), (1, 1)}, 'S4': {(0, 0), (1, 0), (1, 1), (2, 1)},
    'L4': {(0, 0), (1, 0), (2, 0), (0, 1)}, 'plus5': {(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)},
    'U5': {(0, 0), (1, 0), (2, 0), (0, 1), (2, 1)}, 'H7': {(0, 0), (0, 1), (0, 2), (1, 1), (2, 0), (2, 1), (2, 2)},
    'L12_three2x2': rect(2, 2) | rect(2, 2, 2, 0) | rect(2, 2, 0, 2),
    'I12_three2x2': rect(6, 2),
    'asym12': rect(2, 2) | rect(2, 2, 2, 0) | rect(2, 2, 2, 2) - {(3, 3)} | {(4, 2)},
    'cross12': {(1, 0), (2, 0), (0, 1), (1, 1), (2, 1), (3, 1), (0, 2), (1, 2), (2, 2), (3, 2), (1, 3), (2, 3)},
    'stair6': {(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)},
    'skewU8': rect(4, 1) | {(0, 1), (3, 1), (0, 2), (3, 2)},
    'asymL10': rect(4, 2) | {(0, 2), (0, 3)},
    'Tbig10': rect(5, 1, 0, 1) | {(2, 0), (2, 2), (1, 2), (3, 2), (2, 3)},
}
SYMS = [(sx, sy) for sx in (1, -1) for sy in (1, -1)]

def partB():
    print('== Part B: two-cell edge-invariant block systems, partner swap vs lattice symmetry')
    for name, cells in ROOMS.items():
        cs = sorted(cells); n = len(cs); V, H = edge_invs(cs); E = [V[0], V[1], H[0], H[1]]
        found = []
        for x in range(1, n):
            part = fp.canon(fp.partition_from(E, n, [(0, x)]))
            if Counter(Counter(part).values()) != Counter({2: n // 2}) or n % 2: continue
            if part in [p for p, _ in found]: continue
            partner = [next(j for j in range(n) if j != i and part[j] == part[i]) for i in range(n)]
            comm = all(mul(e, partner) == mul(partner, e) for e in E)
            # find (sx,sy,tx,ty) with cell (x,y) -> cell whose lower-left is (sx*x + tx, sy*y + ty) after accounting for cell width
            sym = None
            for sx, sy in SYMS:
                x0, y0 = cs[0]; px, py = cs[partner[0]]
                # point map X -> sx*X + tx on vertices; cell [x,x+1] -> lower-left min(sx*x+tx, sx*(x+1)+tx)
                tx = px - (sx * x0 if sx == 1 else sx * (x0 + 1)); ty = py - (sy * y0 if sy == 1 else sy * (y0 + 1))
                img = lambda c: (sx * c[0] + tx if sx == 1 else sx * (c[0] + 1) + tx, sy * c[1] + ty if sy == 1 else sy * (c[1] + 1) + ty)
                if all(img(cs[i]) == cs[partner[i]] for i in range(n)): sym = (sx, sy, tx, ty); break
            kind = None
            if sym:
                sx, sy, tx, ty = sym
                kind = {(-1, 1): 'reflect x=%s' % (tx / 2), (1, -1): 'reflect y=%s' % (ty / 2), (-1, -1): 'half-turn (%s,%s)' % (tx / 2, ty / 2),
                        (1, 1): 'translation'}[(sx, sy)]
                par_ok = tx % 2 == 0 and ty % 2 == 0
                kind += ' parity-preserving' if par_ok else ' PARITY-CHANGING'
            found.append((part, (comm, kind)))
        print(' ', name, 'n', n, 'two-cell systems', len(found), [k for _, k in found])

if __name__ == '__main__':
    partA(); partB()
