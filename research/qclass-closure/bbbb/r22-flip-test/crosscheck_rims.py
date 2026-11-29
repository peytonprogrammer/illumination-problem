"""Compare sheared-square bounds with direct wall traces in fixed directions."""
from math import gcd
from cylinder import rims,color
from rim_orbit import api,bound,cells

room=api['build_origami'](cells,(0,0),(2,2))
checked=0
for p in range(1,30):
    for q in range(1,30):
        if gcd(p,q)!=1:continue
        rs=rims(p,q)
        if rs is None:continue
        blank,marked=sorted((vs for vs,es in rs),key=lambda vs:sum(bool(color(x)) for x in vs))
        assert not any(color(x) for x in blank)
        direct=len(blank)//2+sum(color(marked[i-1])*color(marked[(i+1)%len(marked)])==2 for i in range(len(marked)))
        h,v=room['h'],room['v']
        a,b=p,q
        while b:
            if a>b:a-=b;v=api['compose'](v,h)
            else:b-=a;h=api['compose'](h,v)
        assert bound(h,v,[s[0] for s in room['corner']])==(1,direct),(p,q)
        checked+=1
print('Direct one-cylinder diagrams matching the sheared bound:',checked)
