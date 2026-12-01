"""One prescribed L chord and room-only counts for R22 and R34-base."""
from collections import Counter
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import runpy


def main():
    directions = Path(__file__).resolve().parents[1]
    tracer = runpy.run_path(str(directions / "d212-review-descent-skeleton/checks.py"))
    room = tracer["rects"]((0, 4, 0, 2), (0, 2, 0, 4))
    ray = tracer["trace"](room, (1, 3), (1, -2), 2, levels=True)
    levels = [(x, y) for _, x, _, y, _ in ray["lv"]]
    assert tracer["reached"](ray, (3, 1))
    assert levels == [(1, 3), (Fraction(3, 2), 2), (2, 1), (Fraction(5, 2), 0), (3, 1)]
    print("L horizontal levels:", ", ".join(f"({x},{y})" for x, y in levels))

    records = json.loads((directions / "d8-perturbation-test/rooms.json").read_text())
    for name in ("R22-base", "R34-base"):
        data = next(record for record in records if record["id"] == name)
        cells = set(map(tuple, data["cells"]))
        incident = Counter((x+i, y+j) for x, y in cells for i in (0, 1) for j in (0, 1))
        corners = [point for point, count in incident.items() if count in (1, 3)]
        marked_grid = corners + list(map(tuple, data["marks"]))
        pitches = tuple(gcd(*(p[k]-marked_grid[0][k] for p in marked_grid)) for k in (0, 1))
        assert pitches == (1, 1)
        reflex = Counter((x % 2, y % 2) for (x, y), count in incident.items() if count == 3)
        area, r = len(cells), sum(reflex.values())
        print(name, "grid", pitches, "area", area, "r", r, "s", 3*r, "d", 4*area,
              "reflex by parity", sorted(reflex.items()))


if __name__ == "__main__":
    main()
