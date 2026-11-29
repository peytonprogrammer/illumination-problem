"""Combine regional modular flip bounds with the available corner angles."""
from collections import Counter
from itertools import combinations
from functools import lru_cache
import sys
import extension_orbits as orb
from extension import Cut, persistent_bound, color, det

def survey(n,limit):
    mesh=Cut()
    @lru_cache(None)
    def bound(reg):
        excess=sum(det(mesh.vec[a],mesh.vec[b])-1 for a,b,c in (mesh.faces[i] for i in reg))
        colors={color(mesh.start[h]) for f in reg for h in mesh.faces[f]}
        if not {'S','T'}<=colors:return 0
        smallest=next(p for p in (3,5,7,11,13,17) if p>excess+2)
        best=(len(reg)-('G' in colors))//2
        for p in dict.fromkeys((17,smallest)):
            orb.P=p
            cap,states=orb.walk(mesh,reg,limit)
            if cap is not None:
                best=min(best,cap)
                if best<=sum(s<=reg for s in mesh.pairs):break
        return best
    for r in range(n+1):
        hist=Counter();above=[]
        for rem in combinations(range(14),r):
            k=persistent_bound(mesh,rem,bound)
            hist[k]+=1
            if k>=17:above.append(rem)
        print('released',r,sorted(hist.items()),'survivors',above,flush=True)
if __name__=='__main__':survey(int(sys.argv[1]),int(sys.argv[2]))
