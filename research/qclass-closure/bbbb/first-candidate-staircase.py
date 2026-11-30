"""Check direct visibility in the named serial staircase controls."""
from fractions import Fraction


def room(j):
    tile = {(i, -i) for i in range(j + 1)} | {(i + 1, -i) for i in range(j)}
    return tile | {(x, 1 - y) for x, y in tile} | {(2 * j + 1 - x, y) for x, y in tile}


def boundary(cells):
    edges = set()
    counts = {}
    for x, y in cells:
        square = [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]
        for a, b in zip(square, square[1:] + square[:1]):
            counts[a] = counts.get(a, 0) + 1
            edge = tuple(sorted((a, b)))
            edges.symmetric_difference_update([edge])
    return edges, sorted(v for v, count in counts.items() if count % 2)


def visible(mark, corner, edges):
    for a, b in edges:
        axis = int(a[1] == b[1])
        other = 1 - axis
        step = corner[axis] - mark[axis]
        if step:
            t = Fraction(a[axis] - mark[axis], step)
            pos = mark[other] + t * (corner[other] - mark[other])
            if 0 < t < 1 and a[other] <= pos <= b[other]:
                return False
        elif mark[axis] == a[axis]:
            lo, hi = sorted((mark[other], corner[other]))
            if a[other] < hi and lo < b[other]:
                return False
    return True


for j in [2, 6, 8]:
    edges, corners = boundary(room(j))
    source, target = (1, 1), (j + 1, 1 - j)
    common = [v for v in corners if all(visible(m, v, edges) for m in (source, target))]
    inline = [v for v in corners if sum(v) == 2 and 1 < v[0] < j + 1]
    assert len(corners) == 12 * j - 2 and len(inline) == j - 1
    print(f'j={j}, walls={len(corners)}, shortest-path corners={len(inline)}, common={common}')
