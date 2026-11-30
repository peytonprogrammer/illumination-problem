"""Check the reference row cycle at the two specified nonintegral arm lengths."""


def reference_cycle(k):
    width, height = 3*k+1, 2*k
    squares = {(i, j) for i in range(width) for j in range(height)
               if i < k or j < k}

    def move(state, axis):
        i, j, sx, sy = state
        neighbor = (i+sx, j) if axis == 0 else (i, j+sy)
        if neighbor in squares:
            return (*neighbor, sx, sy)
        return (i, j, -sx, sy) if axis == 0 else (i, j, sx, -sy)

    initial = move((0, 0, 1, 1), 1)
    seen = set()
    state = initial
    while state not in seen:
        seen.add(state)
        xy = move(move(state, 0), 1)
        assert xy == move(move(state, 1), 0)
        state = xy
    assert state == initial and len(seen) == 2*len(squares)
    assert {s[:2] for s in seen} == squares
    assert all((i, j, -sx, -sy) in seen for i, j, sx, sy in seen)
    return len(squares), len(seen)


if __name__ == "__main__":
    for k in (2, 3):
        print(k, reference_cycle(k))
