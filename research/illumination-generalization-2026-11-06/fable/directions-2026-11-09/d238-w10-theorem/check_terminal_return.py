"""Exact physical replay of prescribed chords only, using the d57 tracer."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

follow = run_path(str(Path(__file__).resolve().parents[1] /
                      "d57-witness-mining-r3/replay.py"))["follow"]


def replay(mask, xs, ys, source, target, displacement):
    cells = {(i, j) for i in range(4) for j in range(4)
             if mask & (1 << (4*j + i))}
    end, regular, reflections = follow(cells, xs, ys, source, displacement)
    assert regular and end == target, (end, target)
    print(mask, "regular arrival;", reflections, "reflections")


def shoulder_test(z, travel):
    # d263 m=2 wall geometry; target 16 units below the passage floor.
    xs = (0, 2, 16, 32, 224)
    ys = (0, 120, 121, 128, 248)
    replay(8052, xs, ys, (1, 120+z), (17, 104), (15+travel, -z-16))


def frontier_test(m):
    eps = F(1, 100)
    P, R = 12*m+eps, 8*m+4-eps
    B, A = 8*P/R, 12*R/(159*P)
    z, beta = 12*m, 8*m-2*eps
    i = round(((z+beta+8)/8 - (B+9+A))/40)
    U, V = 24*i+B, 16*i+8+A
    p = (z+beta+8)/(U+1+V)
    e, f = z-U*p, V*p-beta
    assert F(1, 5) < min(e, f) <= max(e, f) < F(8, 25)
    print("frontier winding index", i)
    replay(8052, (0, 12, 13, 17, 4799*17),
           (-R+4, 0, F(1, 1200), 4, P), (12-B, z), (13+A, -beta),
           (U+1+V, -(z+beta+8)))


if __name__ == "__main__":
    shoulder_test(4, 63)
    shoulder_test(8, 31)
    frontier_test(1000)
    replay(6623, (0, 5, 7, 8, 11), (0, 1, 6, 8, 9),
           (3, 7), (9, 7), (-18, -14))
