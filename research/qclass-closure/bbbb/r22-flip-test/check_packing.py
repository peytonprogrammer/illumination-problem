"""Check the developed triangles against the physical doubled room using rational arithmetic."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
import json,sys
from triangles import projection,det,origin,vertices,overlap

def clip(poly,axis,cut,sgn):
    out=[]
    for a,b in zip(poly,poly[1:]+poly[:1]):
        v,w=sgn*(a[axis]-cut),sgn*(b[axis]-cut)
        if v>=0:out.append(a)
        if v*w<0:
            t=F(v,v-w);out.append(tuple(x+t*(y-x) for x,y in zip(a,b)))
    return out

def twice_area(poly):
    return abs(sum(det(a,b) for a,b in zip(poly,poly[1:]+poly[:1])))

def footprint(shape):
    c,s,a,b=shape
    assert det(a,b)>0
    op=projection(vertices[22+c],(origin,tuple(a),tuple(b)))
    assert op is not None
    key,side,parts=op[s]
    pieces=defaultdict(list)
    for (x,y,sh),triangles in parts.items():
        for t in triangles:
            p=list(t)
            for axis,cut,sgn in [(0,x,1),(0,x+1,-1),(1,y,1),(1,y+1,-1)]:p=clip(p,axis,cut,sgn)
            assert twice_area(p)>0
            p=[w for i,w in enumerate(p) if w!=p[i-1]]
            pieces[x,y,sh].append(p)
    assert sum(twice_area(p) for ps in pieces.values() for p in ps)==det(a,b)
    return key,side,pieces

def check(data):
    pieces=defaultdict(list);keys=set()
    for rank,(red,blue) in enumerate(data):
        assert red[0]==0 and blue[0]==1
        k1,s1,p1=footprint(red);k2,s2,p2=footprint(blue)
        assert k1==k2 and s1==-s2 and k1 not in keys,(rank,k1,k2,s1,s2)
        keys.add(k1)
        for item in (p1,p2):
            for cell,ps in item.items():pieces[cell].extend(ps)
    for ps in pieces.values():
        for a,b in combinations(ps,2):assert not overlap(a,b)
    print(len(keys),'distinct shared sides, all opposite tips verified; no overlapping triangle interiors')
if __name__=='__main__':check(json.load(open(sys.argv[1])))
