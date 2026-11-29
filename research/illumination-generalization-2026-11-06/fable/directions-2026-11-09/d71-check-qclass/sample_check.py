"""Coordinator check of .context/qclass-closure using d67's independent tracer (no Astra code).
Samples rooms from witnesses.txt.gz room lines, re-verifies Q-class hypothesis, and searches
own billiard witnesses for every interior lattice pair (all classes)."""
import gzip, random, sys, time
from itertools import combinations
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'd67-review-d64'))
import indep as I
Q = Path(__file__).resolve().parents[4] / 'qclass-closure'
rooms = []
for line in gzip.open(Q / 'witnesses.txt.gz', 'rt'):
    if line.startswith('R '):
        a = list(map(int, line.split()[1:]))
        n = a[1]; cells = [(a[4+2*i], a[5+2*i]) for i in range(n)]
        assert len(a) == 4 + 2*n, line[:60]
        rooms.append(cells)
print('rooms read', len(rooms))
random.seed(int(sys.argv[1])); N = int(sys.argv[2]); H = int(sys.argv[3])
big = [c for c in rooms if len(c) > 20]
samp = random.sample(big, N//2) + random.sample(rooms, N - N//2)
t0 = time.process_time(); bad_hyp = unlit = pairs = 0
for cs in samp:
    cs = set(cs)
    pts = I.lattice_pts(cs)
    st = {p: I.vstatus(cs, p) for p in pts}
    # Q class: some parity class whose points are all corners
    qok = any(all(st[p] in ('cvx', 'rfx', 'convex', 'reflex') for p in pts if (p[0]%2, p[1]%2) == c) for c in [(0,0),(0,1),(1,0),(1,1)])
    if not qok or not I.strictly_simple(cs): bad_hyp += 1
    inter = [p for p in pts if st[p] in ('int', 'interior')]
    for S, T in combinations(inter, 2):
        pairs += 1
        if T not in I.light_from(cs, S, {T}, H): unlit += 1; print('UNLIT', sorted(cs), S, T)
print('sampled rooms', len(samp), 'hypothesis failures', bad_hyp, 'pairs', pairs, 'unlit at H', H, unlit, 'CPU', round(time.process_time()-t0,1))
