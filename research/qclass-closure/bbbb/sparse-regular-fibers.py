"""Classify the six-sheet edge actions in the area-24 branch."""
from collections import Counter, deque
from itertools import permutations, product

I = tuple(range(6))
perms = list(permutations(I))


def compose(p, q):
    return tuple(p[i] for i in q)


def cycle_type(p):
    left = set(range(len(p)))
    lengths = []
    while left:
        i = next(iter(left))
        size = 0
        while i in left:
            left.remove(i)
            size += 1
            i = p[i]
        lengths.append(size)
    return tuple(sorted(lengths))


def orbit(gens, start, action):
    seen = {start}
    queue = deque([start])
    while queue:
        state = queue.popleft()
        for g in gens:
            target = action(g, state)
            if target not in seen:
                seen.add(target)
                queue.append(target)
    return seen


A, B, D = (2, 2, 2), (1, 2, 3), (1, 1, 1, 1, 2)
a = next(p for p in perms if cycle_type(p) == A)
bs = [p for p in perms if cycle_type(p) == B]
orders = Counter()
for b, c in product(bs, repeat=2):
    if cycle_type(compose(compose(a, b), c)) == D:
        gens = [a, b, c]
        if len(orbit(gens, 0, lambda g, i: g[i])) == 6:
            orders[len(orbit(gens, I, compose))] += 1
print("Transitive branch tuples by group order:", dict(orders))


def canonical(gens):
    keys = []
    for root in range(len(gens[0])):
        order = [root]
        for i in order:
            for p in gens:
                if p[i] not in order:
                    order.append(p[i])
        if len(order) != len(gens[0]):
            return None
        keys.append(tuple(tuple(order.index(p[i]) for i in order) for p in gens))
    return min(keys)


def develop(gens, parity):
    # Starting coordinates are also the parity of the root cell's lower left.
    positions = {(0, *parity): parity}
    labels = {parity: 0}
    queue = deque(positions)
    while queue:
        state = queue.popleft()
        block = state[0]
        x, y = positions[state]
        for j, p in enumerate(gens):
            other = p[block]
            if other == block:
                continue
            axis, edge = divmod(j, 2)
            coord = x if axis == 0 else y
            step = -1 if coord % 2 == edge else 1
            pos = (x + step, y) if axis == 0 else (x, y + step)
            dest = (other, pos[0] % 2, pos[1] % 2)
            if dest in positions and positions[dest] != pos:
                return None
            if pos in labels and labels[pos] != other:
                return None
            if dest not in positions:
                positions[dest] = pos
                labels[pos] = other
                queue.append(dest)
    return labels


invol = [p for p in perms if compose(p, p) == I]
types = {(p, q): cycle_type(compose(p, q)) for p, q in product(invol, repeat=2)}
actions = set()
for v0, h0 in product(invol, repeat=2):
    if types[v0, h0] != A:
        continue
    for v1 in invol:
        b = types[v1, h0]
        if b not in (B, D):
            continue
        for h1 in invol:
            if sorted([b, types[v0, h1], types[v1, h1]]) != sorted([B, B, D]):
                continue
            key = canonical((v0, v1, h0, h1))
            if key:
                actions.add(key)

def interior_mark_sites(cells):
    return {(x, y) for x, y in cells if x % 2 == y % 2 == 0
            and all((x - i, y - j) in cells for i, j in product(range(2), repeat=2))}


degree_rows = set()
for z in range(1, 9):
    for k in range(1, 8 // z + 1):
        for m in range(5, (4 * z + 10) // 3 + 1):
            if k * m > 21:
                degree_rows.add((k, z, m))
assert degree_rows == {(4, 2, 6)}
assert orders == {720: 480}
assert len(actions) == 10
component_counts = Counter()
for action in sorted(actions):
    for parity in product(range(2), repeat=2):
        cells = develop(action, parity)
        if cells is None:
            component_counts["inconsistent"] += 1
            continue
        assert len(cells) == 12
        assert set(Counter(cells.values()).values()) == {2}
        assert not interior_mark_sites(cells)
        component_counts["12 cells, no interior marked-parity site"] += 1
assert sorted(component_counts.values()) == [16, 24]
print("Unlabeled transitive edge actions:", len(actions))
print("Root parities and actions:", dict(component_counts))

# Prescribed realization of the first developed component, across x=0.
action = sorted(actions)[0]
tile = develop(action, (0, 0))
assert min(x for x, y in tile) == 0
room = dict(tile)
room.update({(-x - 1, y): label for (x, y), label in tile.items()})
assert len(room) == 24
for (x, y), label in room.items():
    for j, (dx, dy) in enumerate(((-1, 0), (1, 0), (0, -1), (0, 1))):
        axis = j // 2
        edge = ((x if axis == 0 else y) + j % 2) % 2
        assert room.get((x + dx, y + dy), label) == action[2 * axis + edge][label]
vertices = {(x + i, y + j) for x, y in room for i, j in product(range(2), repeat=2)}
counts = Counter(sum((x-i, y-j) in room for i, j in product(range(2), repeat=2))
                 for x, y in vertices)
assert counts[1] == 12 and counts[3] == 8
assert interior_mark_sites(room) == {(0, -2), (0, 0)}
print("Prescribed area-24 example, interior marked-parity sites:", sorted(interior_mark_sites(room)))
