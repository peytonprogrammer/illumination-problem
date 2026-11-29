# Are the two 6-cell rooms the two halves of one class? Relabel room b's tuple by every cell permutation and look for it in room a's class.
import sys
from itertools import permutations
sys.path.insert(0, '.'); sys.path.insert(0, '../d239-lattice-lines')
import hurwitz as H, foldtest as F
def conj(t, z): zi = H.inv(z); return tuple(H.mul(H.mul(zi, x), z) for x in t)
def setup(cells):
    recs = H.recs_of(cells); n = len(recs); gens = [tuple(g) for g in F.perms(recs)[0]]; e = tuple(range(n))
    out = []
    for p in permutations(range(4)):
        t = e
        for i in p: t = H.mul(t, gens[i])
        if t == e: out.append(tuple(gens[i] for i in p))
    return out
def orbit(tup):
    seen = {tup}; q = [tup]
    for t in q:
        for w in H.PURE:
            for u in (H.word(t, w), H.word(t, tuple(-x for x in reversed(w)))):
                if u not in seen: seen.add(u); q.append(u)
    return seen
rooms = []
for l in open('../d242-transitivity/c3_le12.jobs.txt'):
    f = list(map(int, l.split()))
    if f[0] == 6: rooms.append({(f[k], f[k + 1]) for k in range(2, len(f), 6)})
A = setup(rooms[0])[0]; OA = orbit(A); GA = set(H.closure(list(A)))
print('room a orbit (all four entries free):', len(OA))
for tb in setup(rooms[1]):
    hits = same = 0
    for z in permutations(range(6)):
        u = conj(tb, z)
        if all(H.ctype(u[k]) == H.ctype(A[k]) for k in range(4)) and all(g in GA for g in u):
            same += 1; hits += u in OA
    print('room b, class order with product 1: relabellings landing in room a\'s group with the same types %d, of those in room a\'s orbit %d' % (same, hits))

# Add the half twist that swaps the first two classes (same cycle type in both 6-cell rooms): does the orbit become the whole class?
def orbit2(tup):
    seen = {tup}; q = [tup]
    for t in q:
        for w in list(H.PURE) + [(1,)]:
            for u in (H.word(t, w), H.word(t, tuple(-x for x in reversed(w)))):
                if u not in seen: seen.add(u); q.append(u)
    return seen
for i, cells in enumerate(rooms):
    t = setup(cells)[0]; G = set(H.closure(list(t))); ty = [H.ctype(x) for x in t]
    O1 = orbit(t); O2 = orbit2(t)
    # whole class, all four entries free
    P = [p for p in G]; cls = 0
    for a in P:
        if H.ctype(a) != ty[0]: continue
        for b in P:
            if H.ctype(b) != ty[1]: continue
            for c in P:
                if H.ctype(c) != ty[2]: continue
                d = H.inv(H.mul(H.mul(a, b), c))
                if H.ctype(d) == ty[3] and len(H.closure([a, b, c, d])) == len(G): cls += 1
    print('room %s types %s: pure orbit %d, with the swap of classes 1 and 2 added %d, whole class %d' % ('ab'[i], ty, len(O1), len(O2), cls))

# Direct count: class defined by conjugacy classes in the group, not by cycle type.
for i, cells in enumerate(rooms):
    t = setup(cells)[0]; G = list(H.closure(list(t))); Gs = set(G)
    cc = [{H.mul(H.mul(H.inv(z), x), z) for z in G} for x in t]
    n = sum(1 for a in cc[0] for b in cc[1] for c in cc[2]
            if H.inv(H.mul(H.mul(a, b), c)) in cc[3] and len(H.closure([a, b, c])) == len(G))
    print('room %s: conjugacy class sizes %s, class by conjugacy in the group %d, pure orbit %d' % ('ab'[i], [len(c) for c in cc], n, len(orbit(t))))
