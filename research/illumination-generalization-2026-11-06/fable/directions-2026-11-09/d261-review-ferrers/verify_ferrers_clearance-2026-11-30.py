"""Check the Ferrers clearance inequalities over the reals with Z3."""
from fractions import Fraction

from z3 import Or, Reals, SolverFor, unsat


def verify(name, hypotheses, contrary):
    solver = SolverFor("QF_NRA")
    solver.set(timeout=20000)
    solver.add(*hypotheses, contrary)
    result = solver.check()
    print(f"{name}: {result}", flush=True)
    if result != unsat:
        raise RuntimeError(f"{name}: {result}")


s, c, w, f, t, F, X, Y, T, Z, A, B, z = Reals("s c w f t F X Y T Z A B z")
l, m = 1 + s, 1 + c
verify("change of sweep", [T > 0, F > 0, T*F >= 1],
       (X-Y+F-1 < 0) & (Y-X+T-1 < 0))
verify("mixed totals, zero winding", [0 < F, F < 1, T*F >= 1, X*F <= 1], X > T)
verify("mixed totals, switch bound", [c > 0, 0 < F, F < 1],
       m*(1-F)*(1+F)*(m*F+c) > 2*(1-F)*(m*F+c) + 2*c*c*(1+F))
verify("before the switch", [A > 0, B > 0, w > 0, Z >= 0, A*Z <= B],
       (A*Z*(2+Z) > 2*w*Z) &
       ((A*Z*(2+Z)-2*w*Z)*(2*A+B) > (2+Z)*B*(2*A+B-2*w)))
verify("after the switch", [A > 0, B > 0, w > 0, A*Z >= B],
       (B*(2+Z)-2*w*Z)*(2*A+B) > (2+Z)*B*(2*A+B-2*w))
small = [0 < s, s < 1, 0 < c, c < 1, w > 1, f > 0]
A0, B0 = s*m, (w+c)*(1-s)-s*f
surplus = 2*A0+B0-2*w
verify("positive surplus", small + [surplus > 0, B0 > 0],
       Or(surplus > s*(2*c-f), w >= m, B0 > (1-s)*(2*A0+B0)))
verify("travel allowance", [0 < s, s < 1, 0 <= z, z <= 2],
       (1-s)*(2-z)*(l*z+s) > 2)
verify("minimum allowance", [s > 0, c > 0, t > 0, f > 0, t*f >= s*c],
       2*c*t*(l*f+s*c) < 2*s*c*c*(l+t))

# Use physical coordinates and flip the speed after each reflected band.

position = Fraction(21)
speed = Fraction(6139, 1698)
crossings = []
for width, travel in [(441, 788), (756, 280), (1001, 210), (2100, 420)]:
    phase = (position + travel * speed) % (2 * width)
    assert phase not in (0, width)
    if phase > width:
        position = 2 * width - phase
        speed = -speed
    else:
        position = phase
    crossings.append(position)
assert crossings == [Fraction(190141, 849), Fraction(78029, 283), Fraction(136836, 283), 2002]
print("Prescribed chord: three open gates, target reached")
