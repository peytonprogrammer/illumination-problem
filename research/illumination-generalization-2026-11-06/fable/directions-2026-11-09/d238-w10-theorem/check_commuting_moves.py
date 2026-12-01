"""Replay the prescribed one-slit chord on the three named double tori."""

from fractions import Fraction


def displacement(side, start_x, target_x):
    slit_x = start_x + (-start_x) % side
    end_x = slit_x + 1 + (target_x - slit_x - 1) % side
    dx = end_x - start_x
    return dx, side * dx + 2 - side


class SlitEndpoint(Exception):
    pass


def replay(side, start_x, dx, dy):
    """Follow a nonnegative velocity across physical fundamental-square edges."""
    x, y = Fraction(start_x), Fraction(side - 1)
    remaining = Fraction(1)
    sheet = switches = horizontal_seams = 0
    while remaining:
        events = [remaining]
        if dx:
            events.append((side - x) / dx)
        if dy:
            events.append((side - y) / dy)
        dt = min(events)
        assert dt > 0
        x += dx * dt
        y += dy * dt
        remaining -= dt
        if x == side:
            x = Fraction(0)
        if y == side:
            y = Fraction(0)
            horizontal_seams += 1
            if x in (0, 1):
                raise SlitEndpoint(x)
            if 0 < x < 1:
                sheet ^= 1
                switches += 1
    return x, y, sheet, switches, horizontal_seams


def main():
    print("L  arrivals  sheet_switches  horizontal_seams  rejected_endpoint_controls")
    for side in (3, 4, 5):
        arrivals = switches = seams = rejected = 0
        for start_x in range(side):
            for target_x in range(side):
                dx, dy = displacement(side, start_x, target_x)
                x, y, sheet, flips, crossed = replay(side, start_x, dx, dy)
                assert (x, y, sheet, flips) == (target_x, 1, 1, 1)
                arrivals += 1
                switches += flips
                seams += crossed
        for endpoint in (0, 1):
            try:
                replay(side, endpoint, 0, 2)
            except SlitEndpoint as hit:
                assert hit.args == (endpoint,)
                rejected += 1
        assert rejected == 2
        print(side, arrivals, switches, seams, rejected, sep="  ")


if __name__ == "__main__":
    main()
