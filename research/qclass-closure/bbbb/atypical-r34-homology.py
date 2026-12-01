# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.5.5", "python-flint==0.9.0"]
# ///
"""Exact finite-field rank certificates for the prescribed R34 marking.

From this file's directory, run:
    uv run --python 3.12 atypical-r34-homology.py
    uv run --python 3.12 atypical-r34-homology.py --prime 1013

uv installs NumPy and python-flint in an isolated environment. For plain
Python, install both packages in your environment. The import name for
python-flint is flint.
"""

from fractions import Fraction
from pathlib import Path
import argparse
import json
import re

try:
    import numpy as np
    from flint import nmod_mat
except ModuleNotFoundError as exc:
    if exc.name not in {"numpy", "flint"}:
        raise
    import shlex
    import sys

    command = shlex.join(["uv", "run", "--python", "3.12", *sys.argv])
    raise SystemExit(f"This checker requires NumPy and python-flint. Run:\n  {command}") from None

PRIME = 1009
HERE = Path(__file__).resolve().parent
DIRECTIONS = HERE / "r34-private-blockers.md"
ROOMS = HERE.parents[1] / "illumination-generalization-2026-11-06/fable/directions-2026-11-09/d8-perturbation-test/rooms.json"


def modular(a):
    return nmod_mat((a % PRIME).tolist(), PRIME)


def echelon(a):
    r, rank = modular(a).rref()
    rows = np.array(r.tolist(), dtype=np.int64)[:rank]
    pivots = [np.flatnonzero(row)[0] for row in rows]
    return rows, pivots


def kernel(a):
    k, dim = modular(a).nullspace()
    return np.array(k.tolist(), dtype=np.int64)[:, :dim]


class Corners:
    def __init__(self, count):
        self.parent = list(range(count))

    def root(self, v):
        while self.parent[v] != v:
            v = self.parent[v]
        return v

    def join(self, a, b):
        self.parent[self.root(a)] = self.root(b)


class Unfolding:
    def __init__(self, room):
        cells = {tuple(z) for z in room["cells"]}
        tiles = [(x, y, sx, sy) for x, y in sorted(cells)
                 for sx in (1, -1) for sy in (1, -1)]
        self.n = len(tiles)
        index = {tile: i for i, tile in enumerate(tiles)}
        right, up = [], []
        for x, y, sx, sy in tiles:
            r = (x + sx, y, sx, sy) if (x + sx, y) in cells else (x, y, -sx, sy)
            u = (x, y + sy, sx, sy) if (x, y + sy) in cells else (x, y, sx, -sy)
            right.append(index[r])
            up.append(index[u])
        self.moves = (right, up, np.argsort(right), np.argsort(up))
        corners = Corners(4 * self.n)
        for i, (r, u) in enumerate(zip(right, up)):
            # In each developed square the corners are SW, SE, NW, NE.
            for a, b in [(4*i+1, 4*r), (4*i+3, 4*r+2),
                         (4*i+2, 4*u), (4*i+3, 4*u+1)]:
                corners.join(a, b)
        vertices = sorted({corners.root(i) for i in range(4 * self.n)})
        vertex = {v: i for i, v in enumerate(vertices)}

        def at(i, c):
            return vertex[corners.root(4*i+c)]

        # A convex Weierstrass origin and two lifts over each quadratic mirror pair.
        sites = [(0, 0, 1, 1)] + [(x, y, sx, 1) for x, y in room["marks"] for sx in (1, -1)]
        marked = [at(index[x,y,sx,sy], int(sx<0) + 2*int(sy<0)) for x,y,sx,sy in sites]
        assert len(set(marked)) == 5
        boundary = np.zeros((len(vertices), 2*self.n), dtype=np.int64)
        faces = np.zeros((self.n, 2*self.n), dtype=np.int64)
        for i in range(self.n):
            for edge, end in [(i, 1), (self.n+i, 2)]:
                boundary[at(i,0), edge] -= 1
                boundary[at(i,end), edge] += 1
            faces[i,i] += 1
            faces[i,self.n+right[i]] += 1
            faces[i,up[i]] -= 1
            faces[i,self.n+i] -= 1
        assert not np.any(boundary @ faces.T)
        self.faces, self.fp = echelon(faces)
        relative = kernel(np.delete(boundary, marked, axis=0)).T
        self.basis, self.hp = echelon(self.reduce_faces(relative))
        periods = np.zeros((2, 2*self.n), dtype=np.int64)
        periods[0,:self.n] = 1
        periods[1,self.n:] = 1
        self.holonomy = (self.basis @ periods.T) % PRIME
        absolute_zero_periods = np.vstack([boundary, periods]) @ self.basis.T
        self.prym, self.pp = echelon(kernel(absolute_zero_periods).T)
        assert (len(vertices), len(self.faces), len(self.basis), len(self.prym)) == (46,75,36,30)

    def reduce_faces(self, a):
        return (a - a[:, self.fp] @ self.faces) % PRIME

    def twist(self, u, v):
        # One translated regular core of the primitive base torus direction.
        # Its ordered edge crossings lift by permutations of the 76 unit squares.
        events = []
        for shift, velocity, axis in [(Fraction(1,101), u, 0), (Fraction(1,103), v, 1)]:
            for step in range(abs(velocity)):
                wall = step+1 if velocity > 0 else -step
                events.append(((wall-shift)/velocity, axis if velocity > 0 else axis+2))
        assert len({t for t,_ in events}) == len(events)
        moves = [k for _,k in sorted(events)]
        unseen = set(range(self.n))
        operator = np.zeros((len(self.basis), len(self.basis)), dtype=np.int64)
        while unseen:
            start = min(unseen)
            i = start
            core = np.zeros(2*self.n, dtype=np.int64)
            intersections = np.zeros_like(core)
            winding = 0
            while i in unseen:
                unseen.remove(i)
                winding += 1
                for move in moves:
                    j = self.moves[move][i]
                    if move == 0:
                        core[i] += 1
                        intersections[self.n+j] -= 1
                    elif move == 1:
                        core[self.n+i] += 1
                        intersections[j] += 1
                    elif move == 2:
                        core[j] -= 1
                        intersections[self.n+i] += 1
                    else:
                        core[self.n+j] -= 1
                        intersections[i] -= 1
                    i = j
            assert i == start and not np.any((self.faces @ intersections) % PRIME)
            reduced = self.reduce_faces(core.reshape(1,-1))[0]
            coords = reduced[self.hp]
            assert not np.any((reduced - coords @ self.basis) % PRIME)
            operator += np.outer(self.basis @ intersections % PRIME, coords) * pow(winding,-1,PRIME)
            operator %= PRIME
        assert not np.any(operator @ operator % PRIME)
        determinant = self.holonomy[:,0] * v - self.holonomy[:,1] * u
        torus_action = np.outer(determinant, [u,v])
        assert not np.any((operator @ self.holonomy - torus_action) % PRIME)
        restricted = (self.prym @ operator) % PRIME
        on_prym = restricted[:,self.pp]
        assert not np.any((restricted - on_prym @ self.prym) % PRIME)
        return operator, on_prym


def commutant_dimension(matrices):
    n = len(matrices[0])
    dim = n*n
    candidates = np.eye(dim, dtype=np.int64)
    for t in matrices:
        if dim == 1:
            break
        x = candidates.T.reshape(dim,n,n)
        commutators = ((x @ t - t @ x) % PRIME).reshape(dim,-1)
        compatible = kernel(commutators.T)
        candidates = (candidates @ compatible) % PRIME
        dim = candidates.shape[1]
    return dim


def main():
    room = next(r for r in json.loads(ROOMS.read_text()) if r["id"] == "R34-base")
    unfolding = Unfolding(room)
    rows = re.findall(r"^\| \([^)]*\) \| \(([^)]*)\) \|", DIRECTIONS.read_text(), re.M)
    assert len(rows) == 15
    directions = {(1,0), (0,1)}
    for row in rows:
        u,v = map(int, row.replace("−","-").split(","))
        directions.update([(abs(u),abs(v)), (abs(u),-abs(v))])
    full, prym = zip(*(unfolding.twist(u,v) for u,v in sorted(directions)))
    print("Distinct prescribed axes and mirrored directions:", len(full))
    print("Joint fixed dimension in relative homology mod", PRIME, "=", kernel(np.vstack([t.T for t in full])).shape[1])
    print("Prym commutant dimension mod", PRIME, "=", commutant_dimension(prym))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime", type=int, choices=(1009, 1013), default=1009)
    PRIME = parser.parse_args().prime
    main()
