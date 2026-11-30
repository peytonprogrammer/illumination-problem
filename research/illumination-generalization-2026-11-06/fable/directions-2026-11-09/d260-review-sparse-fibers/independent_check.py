"""Independent d260 checks of sparse-regular-fibers (area-24 branch).

Uses different conventions from the author's checker: cell centers, brute-force
conjugacy canonical form over all 720 relabelings, all orderings of branch
types, and an explicit room-level monodromy check on the prescribed example.
"""
from collections import Counter, deque
from itertools import permutations, product, combinations

N6 = tuple(range(6))
S6 = list(permutations(N6))


def mul(p, q):  # apply q, then p
    return tuple(p[q[i]] for i in range(len(q)))


def inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def ctype(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen:
            continue
        L, j = 0, i
        while j not in seen:
            seen.add(j)
            j = p[j]
            L += 1
        out.append(L)
    return tuple(sorted(out))


def group(gens):
    e = tuple(range(len(gens[0])))
    G, Q = {e}, deque([e])
    while Q:
        g = Q.popleft()
        for s in gens:
            h = mul(s, g)
            if h not in G:
                G.add(h)
                Q.append(h)
    return G


def transitive(gens, n):
    seen, Q = {0}, deque([0])
    while Q:
        i = Q.popleft()
        for g in gens:
            if g[i] not in seen:
                seen.add(g[i])
                Q.append(g[i])
    return len(seen) == n


A, B, D = (2, 2, 2), (1, 2, 3), (1, 1, 1, 1, 2)

# 1. Every ordering of the four branch types: transitive tuples with product 1
#    generate a group of order 720.
reps = {t: next(p for p in S6 if ctype(p) == t) for t in (A, B, D)}
by_type = {t: [p for p in S6 if ctype(p) == t] for t in (A, B, D)}
for order in set(permutations([A, B, B, D])):
    g1 = reps[order[0]]
    orders = Counter()
    for g2 in by_type[order[1]]:
        for g3 in by_type[order[2]]:
            g4 = inv(mul(mul(g1, g2), g3))  # g1 g2 g3 g4 = 1 in this convention
            if ctype(g4) != order[3]:
                continue
            if transitive([g1, g2, g3], 6):
                orders[len(group([g1, g2, g3]))] += 1
    print("branch order", order, dict(orders))
    assert set(orders) == {720}

# 2. Edge actions, canonical form by brute force over all relabelings.
invol = [p for p in S6 if mul(p, p) == N6]


def conj(s, p):  # relabel by s: i -> s[i]
    r = [0] * 6
    for i in range(6):
        r[s[i]] = s[p[i]]
    return tuple(r)


reps_set = set()
gtrans = Counter()
def quads():
    # site at x-parity i, y-parity j uses V_i and H_j
    for v0, h0 in product(invol, repeat=2):
        if ctype(mul(v0, h0)) != A:
            continue
        for v1 in invol:
            if ctype(mul(v1, h0)) not in (B, D):
                continue
            for h1 in invol:
                if sorted([ctype(mul(v1, h0)), ctype(mul(v0, h1)), ctype(mul(v1, h1))]) == sorted([B, B, D]):
                    yield v0, v1, h0, h1


seen_raw = set()
for v0, v1, h0, h1 in quads():
    if not transitive([v0, v1, h0, h1], 6):
        continue
    if (v0, v1, h0, h1) in seen_raw:
        continue
    orbit_keys = {tuple(conj(s, p) for p in (v0, v1, h0, h1)) for s in S6}
    seen_raw |= orbit_keys
    key = min(orbit_keys)
    if key not in reps_set:
        reps_set.add(key)
        evens = [mul(v0, h0), mul(v1, h0), mul(v0, h1), mul(v1, h1)]
        gtrans[(transitive(evens, 6), len(group(evens)))] += 1
print("edge actions up to relabeling:", len(reps_set), "even-subgroup (transitive, order):", dict(gtrans))
assert len(reps_set) == 10

# 3. Development with cell centers (cx, cy) = lower-left + 1/2, stored as 2x.
def develop(act, root_par):
    V0, V1, H0, H1 = act
    moves = [(V0, 0, 0), (V1, 0, 1), (H0, 1, 0), (H1, 1, 1)]
    start = (2 * root_par[0] + 1, 2 * root_par[1] + 1)
    lab = {start: 0}
    state_pos = {(0, root_par[0], root_par[1]): start}
    Q = deque([start])
    while Q:
        c = Q.popleft()
        L = lab[c]
        for g, axis, par in moves:
            L2 = g[L]
            if L2 == L:
                continue
            coord = c[axis]  # 2*lowerleft + 1
            left_edge = (coord - 1) // 2
            d = -2 if left_edge % 2 == par else 2
            n = (c[0] + d, c[1]) if axis == 0 else (c[0], c[1] + d)
            st = (L2, ((n[0] - 1) // 2) % 2, ((n[1] - 1) // 2) % 2)
            if st in state_pos and state_pos[st] != n:
                return None, "bounded"
            if n in lab and lab[n] != L2:
                return None, "clash"
            if n not in lab:
                lab[n] = L2
                state_pos[st] = n
                Q.append(n)
    # extra consistency the author's checker does not test: an adjacent pair
    # inside the component across an edge whose move fixes the label must
    # carry equal labels.
    extra = 0
    for c, L in lab.items():
        for g, axis, par in moves:
            if g[L] != L:
                continue
            left_edge = (c[axis] - 1) // 2
            d = -2 if left_edge % 2 == par else 2
            n = (c[0] + d, c[1]) if axis == 0 else (c[0], c[1] + d)
            if n in lab and lab[n] != L:
                extra += 1
    return lab, extra


def lattice_sites(lab, par):
    cells = set(lab)
    out = set()
    for (cx, cy) in cells:
        for sx, sy in ((cx + 1, cy + 1), (cx - 1, cy - 1), (cx + 1, cy - 1), (cx - 1, cy + 1)):
            x, y = sx // 2, sy // 2
            if (x % 2, y % 2) != par:
                continue
            if all((sx + a, sy + b) in cells for a in (-1, 1) for b in (-1, 1)):
                out.add((x, y))
    return out


res = Counter()
sites_other = Counter()
for act in sorted(reps_set):
    for rp in product(range(2), repeat=2):
        lab, info = develop(act, rp)
        if lab is None:
            res["inconsistent:" + info] += 1
            continue
        assert len(lab) == 12 and set(Counter(lab.values()).values()) == {2}
        assert not lattice_sites(lab, (0, 0))
        res["12 cells, extra fixed-label clashes=%d" % info] += 1
        for par in ((0, 1), (1, 0), (1, 1)):
            if lattice_sites(lab, par):
                sites_other[par] += 1
print("developments:", dict(res))
print("components with an interior site at other parities:", dict(sites_other))

# 4. Rebuild the author's prescribed example and check it at room level.
#    Author: first canonical action under its own canonical form, root parity
#    (0,0), reflected across x=0. Rebuild via the author's script output.
import importlib.util, sys, io, contextlib
spec = importlib.util.spec_from_file_location("srf", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(mod)
room = mod.room  # lower-left -> label
cells = set(room)

# strict simplicity: connected, no pinch, no hole
def nbrs(c):
    x, y = c
    return [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]


seen, Q = {next(iter(cells))}, deque([next(iter(cells))])
while Q:
    c = Q.popleft()
    for n in nbrs(c):
        if n in cells and n not in seen:
            seen.add(n)
            Q.append(n)
assert seen == cells
verts = {(x + i, y + j) for x, y in cells for i in (0, 1) for j in (0, 1)}
pinch = 0
kinds = Counter()
for (x, y) in verts:
    m = tuple((x - i, y - j) in cells for i in (0, 1) for j in (0, 1))
    k = sum(m)
    if k == 2 and m in ((True, False, False, True), (False, True, True, False)):
        pinch += 1
    kinds[k] += 1
xs = [x for x, _ in cells]
ys = [y for _, y in cells]
outside = set()
box = {(x, y) for x in range(min(xs) - 1, max(xs) + 2) for y in range(min(ys) - 1, max(ys) + 2)}
start = (min(xs) - 1, min(ys) - 1)
outside, Q = {start}, deque([start])
while Q:
    c = Q.popleft()
    for n in nbrs(c):
        if n in box and n not in cells and n not in outside:
            outside.add(n)
            Q.append(n)
holes = len(box) - len(cells) - len(outside)
print("example: cells", len(cells), "pinches", pinch, "hole cells", holes, "vertex kinds", dict(kinds))
assert pinch == 0 and holes == 0 and kinds[3] == 8 and kinds[1] == 12

# wall lengths and gcd normalization
from math import gcd
corner_pts = sorted(p for p in verts
                    if sum((p[0] - i, p[1] - j) in cells for i in (0, 1) for j in (0, 1)) in (1, 3))
gx = gy = 0
for p, q in combinations(corner_pts, 2):
    gx = gcd(gx, p[0] - q[0])
    gy = gcd(gy, p[1] - q[1])
print("corner coordinate gcds (x, y):", gx, gy, "walls:", len(corner_pts))

# room-level monodromy: 24 cells, edge involutions, pole permutations
idx = {c: i for i, c in enumerate(sorted(cells))}
n = len(idx)


def edge_inv(axis, par):
    p = list(range(n))
    for c, i in idx.items():
        x, y = c
        coord = c[axis]
        d = -1 if coord % 2 == par else 1
        nb = (x + d, y) if axis == 0 else (x, y + d)
        if nb in idx:
            p[i] = idx[nb]
    return tuple(p)


V = [edge_inv(0, 0), edge_inv(0, 1)]
H = [edge_inv(1, 0), edge_inv(1, 1)]
poles = {(i, j): mul(V[i], H[j]) for i in (0, 1) for j in (0, 1)}
for k, p in poles.items():
    print("pole", k, "cycle type on 24 cells", ctype(p))
blocks = {}
for c, L in room.items():
    blocks.setdefault(L, set()).add(idx[c])
blocks = list(blocks.values())
bl = {i: b for b, blk in enumerate(blocks) for i in blk}
for k, p in poles.items():
    for blk in blocks:
        assert len({bl[p[i]] for i in blk}) == 1
    q = tuple(bl[p[next(iter(blocks[b]))]] for b in range(6))
    print("pole", k, "quotient type", ctype(q))

# all G-invariant partitions into blocks of size 4 (minimal block systems through 0)
G = group(list(poles.values()))
print("room monodromy group order", len(G), "transitive", transitive(list(poles.values()), n))


def block_of(j):
    # finest G-invariant partition merging 0 and j, via union-find closure
    parent = list(range(n))

    def f(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    pairs = deque([(0, j)])
    while pairs:
        a, b = pairs.popleft()
        ra, rb = f(a), f(b)
        if ra == rb:
            continue
        parent[ra] = rb
        for g in poles.values():
            pairs.append((g[a], g[b]))
    return frozenset(i for i in range(n) if f(i) == f(0))


systems = set()
# blocks of size 4 containing 0: enumerate candidate sets and test invariance
for trio in combinations(range(1, n), 3):
    S = frozenset((0,) + trio)
    orb, Q = {S}, deque([S])
    ok = True
    while Q and ok:
        X = Q.popleft()
        for g in poles.values():
            Y = frozenset(g[i] for i in X)
            if Y not in orb:
                if any(Y & Z and Y != Z for Z in orb):
                    ok = False
                    break
                orb.add(Y)
                Q.append(Y)
    if ok and len(orb) == 6:
        systems.add(frozenset(orb))
print("G-invariant partitions into six blocks of four:", len(systems))
