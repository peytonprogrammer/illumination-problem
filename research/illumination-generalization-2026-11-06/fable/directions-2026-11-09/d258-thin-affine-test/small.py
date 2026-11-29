# d258 follow-up: check Astra's giant-swap-bridge small rooms (six-cell fork, seven-cell centered cap).
import sys
sys.path.insert(0, '../d252-marked-affine-action')
import marked, hurwitz as H, foldtest as F
def order(gens, n):
    seen = {tuple(range(n))}; frontier = list(seen)
    while frontier:
        new = []
        for g in frontier:
            for h in gens:
                k = marked.mul(g, h)
                if k not in seen: seen.add(k); new.append(k)
        frontier = new
    return len(seen)
rooms = [('fork6', {(0, -1), (0, 0), (1, 0), (2, 0), (1, 1), (1, 2)}),
         ('cap7', {(x, y) for x in range(3) for y in range(2)} | {(1, 2)})]
for name, cells in rooms:
    recs = H.recs_of(cells); n = len(recs)
    gens = [tuple(g) for g in F.perms(recs)[0]]
    print(name, 'n', n, 'cell group order', order(gens, n), flush=True)
    marked.analyse(name, cells)
