"""Screen exchanges, spending state enumeration only while 17 is possible."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
import sys
from extension import Cut,color,persistent_bound,det
import extension_orbits as orbit

def scan(n,start=0):
    mesh=Cut()
    @lru_cache(None)
    def cap(region,prime,budget):
        return orbit.walk(mesh,region,budget)[0]
    rows=[]
    for rem in combinations(range(14),n):
        k=persistent_bound(mesh,rem)
        if k>=17:rows.append(rem)
    print('released',n,'angle and face survivors',len(rows),flush=True)
    for budget in (250,2000,12000):
        remaining=[]
        for rem in rows:
            def upper(reg):
                areas=[det(mesh.vec[a],mesh.vec[b]) for a,b,c in (mesh.faces[f] for f in reg)]
                excess=sum(areas)-len(reg)
                # Roots use an invertible face and all two-face areas are below p.
                low=next(p for p in (3,5,7,11,13,17) if p>excess+2)
                best=len(reg)//2
                for p in dict.fromkeys((low,17)):
                    orbit.P=p
                    k=cap(reg,p,budget)
                    if k is not None:best=min(best,k)
                    if best<=sum(pair<=reg for pair in mesh.pairs):break
                return best
            if persistent_bound(mesh,rem,upper)>=17:remaining.append(rem)
        rows=remaining
        print('state cap',budget,'survivors',len(rows),rows if len(rows)<30 else '',flush=True)
        if not rows:break
    return rows
if __name__=='__main__':scan(int(sys.argv[1]))
