"""d251 checks on R22 and on hand-built gluings from the quotient data. No room enumeration.
Run: python3 check.py > check.log"""
import sys, ast, itertools
from collections import Counter
D = __import__('os').path.abspath(__file__).rsplit('/', 2)[0]
sys.path.insert(0, D + '/d239-lattice-lines')
import fp

def edge_invs(cs):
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

def counts(cs):
    cnt = Counter()
    for x, y in cs:
        for dx in (0, 1):
            for dy in (0, 1): cnt[(x + dx, y + dy)] += 1
    return cnt

def strictly_simple(cs):
    s = set(cs)
    # edge-connected
    st, seen = [next(iter(s))], set()
    while st:
        c = st.pop()
        if c in seen: continue
        seen.add(c); x, y = c
        st += [d for d in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)) if d in s]
    if seen != s: return False, 'disconnected'
    # no pinch
    for (px, py), c in counts(cs).items():
        if c == 2 and (((px-1, py-1) in s and (px, py) in s) or ((px-1, py) in s and (px, py-1) in s)): return False, 'pinch at %s' % ((px, py),)
    # no hole: complement in bounding box + margin connected
    xs = [x for x, _ in s]; ys = [y for _, y in s]
    box = {(x, y) for x in range(min(xs)-1, max(xs)+2) for y in range(min(ys)-1, max(ys)+2)} - s
    st, seen = [(min(xs)-1, min(ys)-1)], set()
    while st:
        c = st.pop()
        if c in seen or c not in box: continue
        seen.add(c); x, y = c
        st += [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]
    if seen != box: return False, 'hole'
    return True, ''

def star(cs, P):
    ix = {c: i for i, c in enumerate(cs)}; x, y = P
    return [ix[c] for c in ((x-1, y-1), (x, y-1), (x-1, y), (x, y))]

def analyse(cs, S, T, verbose=True):
    """Canonical Pi from off-class transpositions, closed under pole perms V_e H_f."""
    n = len(cs); V, H = edge_invs(cs); a = (S[0] % 2, S[1] % 2)
    gens = [mul(V[px], H[py]) for (px, py) in fp.CLS]; ai = fp.CLS.index(a)
    pairs = [(i, g[i]) for c, g in enumerate(gens) if c != ai for i in range(n) if g[i] != i and g[g[i]] == i]
    part = fp.canon(fp.partition_from(gens, n, pairs)); m = len(set(part)); k = n // m
    def onblocks(p):
        img = {}
        for i, t in enumerate(p):
            assert img.setdefault(part[i], part[t]) == part[t], 'not invariant'
        return tuple(img[b] for b in range(m))
    E = {('V', e): onblocks(V[e]) for e in (0, 1)}; E.update({('H', f): onblocks(H[f]) for f in (0, 1)})
    types = {fp.CLS[c]: sorted(map(len, cycles(list(onblocks(g))))) for c, g in enumerate(gens)}
    z = sum(t.count(3) for t in types.values())
    cnt = counts(cs); r = sum(1 for v in cnt.values() if v == 3)
    bs = sorted({part[i] for i in star(cs, S)}); bt = sorted({part[i] for i in star(cs, T)})
    if verbose:
        print('   n', n, 'k', k, 'm', m, 'z', z, 'r', r, 'W', 2*r+4, 'a', a, 'quotient types', types)
        for key in sorted(E):
            cyc = [c for c in cycles(list(E[key])) if len(c) > 1]
            print('   edge', key[0] + str(key[1]), '(at a)' if key[1] == (a[0] if key[0] == 'V' else a[1]) else '', 'block cycles', cyc)
        print('   star labels S', bs, 'T', bt)
    return part, E, a, k, m, r, bs, bt

def norm(cs):
    best = None
    for sx, sy, sw in itertools.product((1, -1), (1, -1), (0, 1)):
        pts = []
        for x, y in cs:
            X, Y = (sx * x if sx == 1 else -x - 1), (sy * y if sy == 1 else -y - 1)
            if sw: X, Y = Y, X
            pts.append((X, Y))
        mx = min(p[0] for p in pts); my = min(p[1] for p in pts)
        t = tuple(sorted((p[0] - mx, p[1] - my) for p in pts))
        best = t if best is None or t < best else best
    return best

# ---------- R22
row = next(l for l in open(D + '/d242-transitivity/full-d237.rows.tsv') if '\tII\tFPDARK\t' in l)
f = row.rstrip('\n').split('\t'); S, T = ast.literal_eval(f[4]), ast.literal_eval(f[5])
v = list(map(int, f[6].split()[3:])); R22 = [(v[i], v[i+1]) for i in range(0, len(v), 6)]
print('== R22 (d242 II row), S', S, 'T', T, 'cells', sorted(R22))
print('   strictly simple', strictly_simple(R22))
part, E, a, k, m, r, bs, bt = analyse(R22, S, T)
# copies: label tree edges between distinct labels; three copies
cs = R22; V, H = edge_invs(cs); ix = {c: i for i, c in enumerate(cs)}
adj = {i: set() for i in range(len(cs))}
for p in list(V.values()) + list(H.values()):
    for i, j in enumerate(p):
        if part[i] != part[j]: adj[i].add(j)
comp, seen = [], set()
for i in range(len(cs)):
    if i in seen: continue
    st, cc = [i], set()
    while st:
        x = st.pop()
        if x in cc: continue
        cc.add(x); st += list(adj[x])
    seen |= cc; comp.append(sorted(cc))
for cc in comp:
    cells = [cs[i] for i in cc]
    # side contacts within copy that are not tree edges
    extra = [(cs[i], cs[j]) for i in cc for j in cc if i < j and abs(cs[i][0]-cs[j][0]) + abs(cs[i][1]-cs[j][1]) == 1 and j not in adj[i]]
    print('   copy', sorted(cells), 'labels', sorted(part[i] for i in cc), 'shape', norm(cells), 'extra in-copy contacts', extra)
for P, nm in ((S, 'S'), (T, 'T')):
    print('   star of', nm, [(cs[i], part[i]) for i in star(cs, P)])
r22n = norm(R22)

# ---------- gluings from quotient data
# Labels 0..4. V_a=(0 1), H_a=(2 3). Enumerate V_b, H_b transpositions (tiny: 10 x 10) satisfying the quotient constraints.
def tr(i, j):
    p = list(range(5)); p[i], p[j] = j, i; return tuple(p)
def is3(p):
    return sorted(map(len, cycles(list(p)))) == [1, 1, 3]
Va, Ha = tr(0, 1), tr(2, 3)
T5 = [tr(i, j) for i in range(5) for j in range(i+1, 5)]
print('== Gluings from quotient data (a = (0,0); 10 x 10 choices of V_b, H_b, 4 root parities)')
results = Counter()
for Vb, Hb in itertools.product(T5, T5):
    if not (is3(mul(list(Va), list(Hb))) and is3(mul(list(Vb), list(Ha))) and is3(mul(list(Vb), list(Hb)))): continue
    edges = {('V', 0): Va, ('V', 1): Vb, ('H', 0): Ha, ('H', 1): Hb}
    # connected?
    lab = {0}; ch = True
    while ch:
        ch = False
        for p in edges.values():
            for l in list(lab):
                if p[l] not in lab: lab.add(p[l]); ch = True
    if len(lab) < 5: results['disconnected'] += 1; continue
    degs = sorted(Counter(x for p in edges.values() for x in range(5) if p[x] != x).values())
    for root in ((0, 0), (1, 0), (0, 1), (1, 1)):
        pos = {0: root}; st = [0]
        while st:
            l = st.pop(); x, y = pos[l]
            for (ax, e), p in edges.items():
                t = p[l]
                if t == l or t in pos: continue
                if ax == 'V': nb = (x - 1 if x % 2 == e else x + 1, y)
                else: nb = (x, y - 1 if y % 2 == e else y + 1)
                pos[t] = nb; st.append(t)
        C0 = [pos[l] for l in range(5)]
        if len(set(C0)) < 5: results['copy self-overlap'] += 1; continue
        # S: a-parity endpoint of the shared vertical edge between labels 0,1
        (x0, y0), (x1, y1) = pos[0], pos[1]; X = max(x0, x1); Sx = (X, y0 if y0 % 2 == 0 else y0 + 1)
        (x2, y2), (x3, y3) = pos[2], pos[3]; Y = max(y2, y3); Tx = (x2 if x2 % 2 == 0 else x2 + 1, Y)
        C1 = [(x, 2 * Sx[1] - 1 - y) for x, y in C0]
        C2 = [(2 * Tx[0] - 1 - x, y) for x, y in C0]
        room = C0 + C1 + C2
        shape = 'path' if degs == [1, 1, 2, 2, 2] else 'fork' if degs == [1, 1, 1, 2, 3] else str(degs)
        if len(set(room)) < 15:
            results[(shape, 'overlap')] += 1; continue
        ok, why = strictly_simple(room)
        if not ok: results[(shape, 'not simple: ' + why)] += 1; continue
        pr, Er, ar, kr, mr, rr, bsr, btr = analyse(room, Sx, Tx, verbose=False)
        same = norm(room) == r22n
        results[(shape, 'glued', 'k=%d m=%d r=%d' % (kr, mr, rr), 'sep' if bsr != btr else 'nosep', 'R22' if same else 'OTHER')] += 1
        if not same: print('   OTHER ROOM', sorted(room), Sx, Tx)
for kx, c in sorted(results.items(), key=str): print('  ', kx, c)

# ---------- the note's explicit F and staircase gluings
print("== Note's explicit gluings")
F = [(-1, 0), (0, 0), (1, 0), (0, 1), (1, -1)]
FR = [(x, -1 - y) for x, y in F]
print('   F reflected in y=0 overlaps', sorted(set(F) & set(FR)))
W = [(0, 0), (1, 0), (1, -1), (2, -1), (2, -2)]
room = W + [(x, 1 - y) for x, y in W] + [(5 - x, y) for x, y in W]
print('   staircase room', sorted(room), 'distinct', len(set(room)), 'simple', strictly_simple(room), 'equals R22 up to symmetry', norm(room) == r22n)
analyse(room, (1, 1), (3, -1))
