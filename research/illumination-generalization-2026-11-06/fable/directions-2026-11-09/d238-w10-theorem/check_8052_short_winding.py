"""Check the fixed vertical witness on the short family with d262's LRA encoding."""
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "d262-proof-generator"))
from gen import Room, check_smt2, lin, padd, pmul, psc, relaxed_lra

xs = [f"x{i}" for i in range(6)]
ys = [f"y{i}" for i in range(6)]
row_extents = [(3, 5), (3, 5), (0, 5), (0, 6), (0, 2), (0, 2)]
cells = {(c, r) for r, (lo, hi) in enumerate(row_extents) for c in range(lo, hi)}
room = Room(xs, ys, cells, S=(1, 5), T=(4, 1))
x = [lin(i) for i in xs]
y = [lin(i) for i in ys]
region = []


def equal(left, right):
    diff = padd(left, psc(right, -1))
    region.extend([(">=", diff), (">=", psc(diff, -1))])


equal(x[1], x[0])
equal(x[2], x[0])
equal(x[3], psc(x[4], 2))
region.append((">=", padd(x[4], psc(x[0], -9))))
equal(y[3], psc(y[2], 3))
equal(y[4], psc(y[2], 20))
equal(pmul(padd(y[1], psc(y[2], 4)), x[0]), psc(pmul(x[4], y[2]), 32))
witness = (("S", 5), ("S", 0), ("H", 0), ("D", 5))
axis = room.axis("v")
assert axis.gtype == [k for k, _ in witness[:-1]]
certificate = relaxed_lra(room, region, {axis: [witness]})
result = check_smt2(certificate)
print("Z3, cvc5:", *result)
if result != ("unsat", "unsat"):
    raise SystemExit(1)
(here / "8052-short-winding-vertical.smt2").write_text(certificate)
