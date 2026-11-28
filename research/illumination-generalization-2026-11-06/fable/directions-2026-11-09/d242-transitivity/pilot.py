"""Named-room pilot: lighting among same-class regular lattice points (interior and smooth-wall).
Checks transitivity and compares 'unreached' with 'disjoint block sets on the canonical partition'."""
import sys, json
from math import gcd
from itertools import combinations
sys.path.insert(0, '../d239-lattice-lines')
import lines as L, foldtest as F, fp
CLS = fp.CLS

def lit_from(cells, S, B, K):
    """regular lattice points (interior or wall) reached from S; rays along a wall from a wall mark are skipped."""
    out = set(); ks = L.kind(cells, *S)
    for P in range(0, B + 1):
        for Q in range(0, B + 1):
            if gcd(P, Q) != 1: continue
            for sx in ((1, -1) if P else (1,)):
                for sy in ((1, -1) if Q else (1,)):
                    if ks == 'V' and P == 0 or ks == 'H' and Q == 0: continue
                    if P and Q and (S[0] - (sx < 0), S[1] - (sy < 0)) not in cells: continue
                    if Q == 0 and ks == 'V' and not ((S[0] - (sx < 0), S[1]) in cells and (S[0] - (sx < 0), S[1] - 1) in cells): continue
                    if P == 0 and ks == 'H' and not ((S[0], S[1] - (sy < 0)) in cells and (S[0] - 1, S[1] - (sy < 0)) in cells): continue
                    x, y, a, b = S[0], S[1], sx, sy
                    for k in range(1, K + 1):
                        x, y, a, b = L.step(cells, x, y, a, b, P, Q)
                        t = L.kind(cells, x, y)
                        if t == 'C': break
                        if (x, y) != S: out.add((x, y))
                        if t == 'V': a = -a
                        elif t == 'H': b = -b
    return out

def run(name, recs, B=60, K=12):
    cells = {(c[0], c[1]) for c in recs}; idx = {(c[0], c[1]): i for i, c in enumerate(recs)}; n = len(recs)
    gens, _ = F.perms(recs)
    pts = sorted({(x + dx, y + dy) for (x, y) in cells for dx in (0, 1) for dy in (0, 1)})
    reg = [p for p in pts if L.kind(cells, *p) != 'C']
    lit = {p: lit_from(cells, p, B, K) for p in reg}
    print(name, 'area', n, 'regular points', len(reg), '(interior %d)' % sum(L.kind(cells, *p) == 'I' for p in reg))
    for c in range(4):
        P = [p for p in reg if CLS.index((p[0] % 2, p[1] % 2)) == c]
        if len(P) < 2: continue
        pairs = [(i, p[i]) for x in range(4) if x != c for p in [gens[x]] for i in range(n) if p[i] != i and p[p[i]] == i]
        part = fp.partition_from(gens, n, pairs) if pairs else tuple(range(n))
        blk = {p: {part[idx[q]] for q in ((p[0] - 1, p[1] - 1), (p[0], p[1] - 1), (p[0] - 1, p[1]), (p[0], p[1])) if q in idx} for p in P}
        asym = [(s, t) for s, t in combinations(P, 2) if (t in lit[s]) != (s in lit[t])]
        dark = [(s, t) for s, t in combinations(P, 2) if t not in lit[s] and s not in lit[t]]
        nontrans = [(s, x, t) for s, t in dark for x in P if x not in (s, t) and (x in lit[s] or s in lit[x]) and (x in lit[t] or t in lit[x])]
        fpd = [(s, t) for s, t in combinations(P, 2) if not (blk[s] & blk[t])]
        print('  class', CLS[c], 'points', len(P), 'pairs', len(P) * (len(P) - 1) // 2, '| unreached', len(dark), '| FP-disjoint', len(fpd),
              '| unreached not FP', sorted(set(dark) - set(fpd)), '| FP but reached', sorted(set(fpd) - set(dark)),
              '| relay triples', nontrans[:4], '| asymmetric', asym[:3])
        for s, t in dark: print('     unreached', s, L.kind(cells, *s), t, L.kind(cells, *t))

if __name__ == '__main__':
    row = open('../d237-dark-examples-w22-26/astra/dark.tsv').read().split('\n')[1].split('\t')
    run('22-wall dark room', json.loads(row[3]))
    jobs = open('../d237-dark-examples-w22-26/astra/production/jobs.txt')
    want = [l.split('\t')[1] if '\t' in l else l.split()[1] for l in open('../d239-lattice-lines/folds-d237.tsv').read().split('\n')[:2]]
    print('fold rows wanted (line numbers or keys):', want)
