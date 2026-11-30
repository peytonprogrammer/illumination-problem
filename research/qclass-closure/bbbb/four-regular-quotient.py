"""Check the populated (2,1,1) quotient profiles above the area-21 census."""
from collections import Counter
from itertools import permutations, product
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).with_name("sparse-regular-fibers.py")))
canonical, develop = base["canonical"], base["develop"]
compose, orbit = base["compose"], base["orbit"]
marks = base["interior_mark_sites"]


cycle_type = base["cycle_type"]


def analyze(degree):
    identity = tuple(range(degree))
    perms = list(permutations(identity))
    if degree == 5:
        a, b, c = (1, 2, 2), (2, 3), (1, 1, 1, 2)
    else:
        a, b, c = (1, 1, 2, 2), (1, 2, 3), (1, 2, 3)
    x = next(p for p in perms if cycle_type(p) == a)
    groups = Counter()
    for y, z in product((p for p in perms if cycle_type(p) == a),
                        (p for p in perms if cycle_type(p) == b)):
        if cycle_type(compose(compose(x, y), z)) != c:
            continue
        gens = (x, y, z)
        if len(orbit(gens, 0, lambda g, i: g[i])) == degree:
            groups[len(orbit(gens, identity, compose))] += 1
    print('Degree', degree, 'transitive groups by order', groups)
    inv = [p for p in perms if compose(p, p) == identity]
    types = {(p, q): cycle_type(compose(p, q)) for p, q in product(inv, repeat=2)}
    wanted = sorted([a, b, c])
    actions = set()
    for v, h in product(inv, repeat=2):
        if types[v, h] != a:
            continue
        for w in inv:
            if types[w, h] not in wanted:
                continue
            for t in inv:
                if sorted([types[v, t], types[w, h], types[w, t]]) == wanted:
                    key = canonical((v, w, h, t))
                    if key:
                        actions.add(key)
    stats = Counter()
    for action in sorted(actions):
        for parity in product(range(2), repeat=2):
            cells = develop(action, parity)
            stats[(len(cells),len(marks(cells))) if cells else (0,0)] += 1
    expected = {
        5: (48, 16, {(10, 0): 24, (5, 0): 24, (5, 1): 8, (10, 2): 8}),
        6: (1536, 40, {(6, 0): 92, (12, 1): 20, (0, 0): 16, (12, 0): 12, (6, 1): 12, (12, 2): 8}),
    }
    tuples, action_count, components = expected[degree]
    assert groups == {len(perms): tuples}
    assert len(actions) == action_count and stats == components
    print('Edge actions', len(actions), 'component size and mark counts', stats)
    return sorted(actions)


five, six = analyze(5), analyze(6)


def residual_degrees():
    rows = set()
    for z in range(1, 9):
        for k in range(1, 8 // z + 1):
            for m in range(2, (4 * z + 12) // 3 + 1):
                marked_count = 2 * m - 2 - 2 * z - 4
                if marked_count < 0 or k * m <= 21:
                    continue
                capacities = [m - 2 * q for q in (marked_count, 2, 1, 1)]
                if min(capacities) >= 0 and sum(size // 3 for size in capacities) >= z:
                    rows.add((k, z, m))
    return rows


assert residual_degrees() == {
    (6, 1, 4), (7, 1, 4), (8, 1, 4),
    (5, 1, 5), (6, 1, 5), (7, 1, 5), (8, 1, 5), (4, 2, 6)
}

# This prescribed physical control uses three translates or mirrors of one
# ten-cell component. No rooms or launch directions are enumerated here.
action = five[10]
tile = develop(action, (0, 0))
room = dict(tile)
for axis_y in (0, 4):
    room.update({(x, 2 * axis_y - y - 1): label for (x, y), label in tile.items()})
assert len(room) == 30 and (-2, 0) not in room and (-3, -1) not in room
assert {(-2, 2), (-2, -2)} <= marks(room)
for (x, y), label in room.items():
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        edge = max(x, x+dx) % 2 if dx else 2 + max(y, y+dy) % 2
        assert room.get((x+dx, y+dy), label) == action[edge][label]

from fractions import Fraction as F
from math import floor, gcd
from functools import reduce

vertices = {(x+dx, y+dy) for x,y in room for dx,dy in product(range(2), repeat=2)}
sectors = {v: sum((v[0]-dx, v[1]-dy) in room for dx,dy in product(range(2), repeat=2))
           for v in vertices}
assert list(sectors.values()).count(3) == 6 and list(sectors.values()).count(1) == 10
corners = [v for v, count in sectors.items() if count in (1, 3)]
for axis in (0, 1):
    assert reduce(gcd, (abs(v[axis]-corners[0][axis]) for v in corners)) == 1

# Test every cell-interval and every internal grid crossing of each leg.
def inside(x, y):
    xs = [floor(x)] if x % 1 else [int(x)-1, int(x)]
    ys = [floor(y)] if y % 1 else [int(y)-1, int(y)]
    return all(cell in room for cell in product(xs, ys))


path = [(-2,2),(1,F(4,5)),(0,F(2,5)),(1,0),(0,-F(2,5)),(1,-F(4,5)),(-2,-2)]
assert not inside(-2, 0)
for i, ((x,y),(u,v)) in enumerate(zip(path,path[1:])):
    dx,dy=u-x,v-y
    assert abs(2*dx) == abs(5*dy) and dy < 0
    times = {F(0), F(1)}
    for start, step in ((x,dx),(y,dy)):
        for h in range(floor(min(start,start+step))+1, floor(max(start,start+step))+1):
            t=F(h-start)/step
            if 0<t<1:
                times.add(t)
    ordered=sorted(times)
    samples = ordered[1:-1] + [(a+b)/2 for a,b in zip(ordered,ordered[1:])]
    assert all(inside(x+t*dx,y+t*dy) for t in samples)
    if i:
        assert (path[i-1][0]-x)*dx > 0
        # On both sides in y, only one side in x is occupied: smooth vertical wall.
        rows = [floor(y)] if y % 1 else [int(y)-1, int(y)]
        sides = [{h for h in (x-1,x) if (h,row) in room} for row in rows]
        assert len(sides[0]) == 1 and all(side == sides[0] for side in sides)

print('Area-30 control: 16 walls, blocked direct segment, five legal reflections.')


def clean_open_segment(shape, p, q):
    if p == q:
        return False
    times = {F(0), F(1)}
    for a, b in zip(p, q):
        for h in range(min(a,b) + 1, max(a,b)):
            times.add(F(h-a, b-a))
    ts = sorted(times)
    for t in ts[1:-1] + [(u+v)/2 for u,v in zip(ts,ts[1:])]:
        x,y = [a+t*(b-a) for a,b in zip(p,q)]
        xs = (floor(x),) if x % 1 else (int(x)-1, int(x))
        ys = (floor(y),) if y % 1 else (int(y)-1, int(y))
        if any(cell not in shape for cell in product(xs,ys)):
            return False
    return True


tests = Counter()
for action in six:
    for parity in product(range(2), repeat=2):
        cells = develop(action, parity)
        if not cells or len(cells) != 12:
            continue
        for axis, high in product(range(2), repeat=2):
            extreme = (max if high else min)(v[axis] for v in cells)
            side = sorted(v[1-axis] for v in cells if v[axis] == extreme)
            if len(side) != side[-1]-side[0]+1:
                continue
            ends = (side[0], side[-1]+1)
            def on_seam(y):
                xy = (extreme+high,y)
                return xy if axis == 0 else xy[::-1]
            for p in marks(cells):
                transverse = p[1-axis]
                if ends[0]<transverse<ends[1] and clean_open_segment(cells,p,on_seam(transverse)):
                    tests['direct'] += 1
                elif any(clean_open_segment(cells,p,on_seam(y)) for y in ends):
                    tests['wall endpoint'] += 1
                else:
                    tests['unresolved'] += 1
print('Mirror mates in two-piece area-24 branch, labeled incidence tests:', tests)
assert tests == {'wall endpoint': 48, 'unresolved': 96}
