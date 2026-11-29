"""Enumerate bounded developed triangles in R22, then pack opposite-color pairs."""
import sys
from collections import defaultdict
from itertools import product, combinations
from functools import lru_cache
from seed import vertices
from ortools.sat.python import cp_model
from fractions import Fraction as F
import json

tile=[(-1,-1),(0,-1),(0,-2),(1,-2),(1,-3)]
floor=set(tile)|{(x,-y-1) for x,y in tile}|{(3-x,-y-1) for x,y in tile}
marked=set(vertices)
origin=(0,0)

def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def det(a,b):return a[0]*b[1]-a[1]*b[0]

def edges(t):return list(zip(t,t[1:]+t[:1]))
def box(x,y):return [(x,y),(x+1,y),(x+1,y+1),(x,y+1)]
def overlap(t,u):
    for p in (t,u):
        for a,b in edges(p):
            v=sub(b,a)
            s=[det(v,sub(x,a)) for x in t]
            z=[det(v,sub(x,a)) for x in u]
            if min(s)>=max(z) or min(z)>=max(s):return False
    return True

# All faces have counterclockwise developed orientation before projection.
def projection(S,t):
    a,b=t[1:]
    xs,ys=zip(*t)
    cells={(x,y) for x in range(min(xs),max(xs)) for y in range(min(ys),max(ys)) if overlap(t,box(x,y))}
    p=next(k for k in cells if k[0] in (-1,0) and k[1] in (-1,0))
    # A cell incident to the origin can intersect the triangle away from the
    # origin only if its angular quadrant also meets the triangle near zero.
    states={p:(S[0]+p[0],S[1]+p[1],1,1)}
    stack=[p]
    while stack:
        x,y=stack.pop();u,v,sx,sy=states[x,y]
        for i,j in ((0,1),(0,-1),(1,0),(-1,0)):
            q=x+i,y+j
            if q not in cells:continue
            w=(u+sx*i,v+sy*j)
            z=(*w,sx,sy) if w in floor else (u,v,-sx if i else sx,-sy if j else sy)
            if q not in states:
                states[q]=z;stack.append(q)
            elif states[q]!=z:return
    assert len(states)==len(cells)
    pieces=defaultdict(list)
    base=None
    for (x,y),(u,v,sx,sy) in states.items():
        def physical(p):
            return (u+(sx<0)+(p[0]-x)*sx,v+(sy<0)+(p[1]-y)*sy)
        for w in box(x,y):
            if all(det(sub(j,i),sub(w,i))>=0 for i,j in edges(t)):
                m=physical(w)
                if w in (a,b):
                    if m not in marked or m in vertices[22:]:return
                elif w!=origin and m in marked:return
        image=tuple(physical(w) for w in t)
        key=(u,v,int(sx!=sy))
        pieces[key].append(image)
    def germ(A,B,sheet):
        scale=101 # radius is kept below 50
        z=tuple((scale-1)*i+j for i,j in zip(A,B))
        choices=[]
        for (x,y),(u,v,sx,sy) in states.items():
            if not (x*scale<=z[0]<=(x+1)*scale and y*scale<=z[1]<=(y+1)*scale):continue
            px=(u+(sx<0))*scale+(z[0]-x*scale)*sx
            py=(v+(sy<0))*scale+(z[1]-y*scale)*sy
            dx,dy=(B[0]-A[0])*sx,(B[1]-A[1])*sy
            sh=sheet^(sx!=sy)
            # Standard chart on a seam is the chart of the front copy.
            if px%scale==0 and ((px//scale-1,py//scale) not in floor or (px//scale,py//scale) not in floor):
                if sh:dx=-dx
                sh=0
            elif py%scale==0 and ((px//scale,py//scale-1) not in floor or (px//scale,py//scale) not in floor):
                if sh:dy=-dy
                sh=0
            choices.append((px,py,int(sh),dx,dy))
        assert len(set(choices))==1,(choices,t,A)
        return choices[0]
    out=[]
    for sheet in (0,1):
        f,g=germ(a,b,sheet),germ(b,a,sheet)
        # Physical developments reverse orientation if the apex starts on back.
        side=(1 if f<g else -1)*(-1 if sheet else 1)
        out.append((min(f,g),side,{(u,v,s^sheet):ls for (u,v,s),ls in pieces.items()}))
    return out

def inside(t,x,y,n):
    ds=[(b[0]-a[0])*(y-n*a[1])-(b[1]-a[1])*(x-n*a[0]) for a,b in edges(t)]
    return min(ds)>0 or max(ds)<0

def samples(pieces,grid):
    mask=set()
    denominator=2*grid+1
    for (x,y,s),ls in pieces.items():
        for ix in range(1,denominator,2):
            for iy in range(1,denominator,2):
                p=x*denominator+ix;q=y*denominator+iy
                k=sum(inside(t,p,q,denominator) for t in ls)
                if k>=2:return
                if k:mask.add((x,y,s,ix,iy))
    return mask

def enum(radius,grid):
    library=[];groups=defaultdict(list)
    U,V=(tuple(map(int,x.split(','))) for x in sys.argv[4:6]) if len(sys.argv)>5 else ((1,0),(0,1))
    assert det(U,V)==1
    vectors=[(x*U[0]+y*V[0],x*U[1]+y*V[1]) for x,y in product(range(-radius,radius+1),repeat=2)]
    for c,S in enumerate(vertices[22:]):
        for a,b in product(vectors,repeat=2):
            if not 1<=det(a,b)<=13:continue
            t=(origin,a,b)
            options=projection(S,t)
            if not options:continue
            for sh,(key,side,pcs) in enumerate(options):
                mask=samples(pcs,grid)
                if mask is None:continue
                i=len(library);library.append(([c,sh,a,b],mask))
                groups[(key,side,c)].append(i)
    pairs=[]
    for (key,side,c),ls in groups.items():
        if c:continue
        for i,j in product(ls,groups.get((key,-side,1),[])):
            mi,mj=library[i][1],library[j][1]
            if mi.isdisjoint(mj):pairs.append((i,j,mi|mj))
    return library,pairs

def solve(r,g,seconds):
    lib,pairs=enum(r,g)
    print('radius',r,'sample grid',g,'triangles',len(lib),'pairs',len(pairs),flush=True)
    m=cp_model.CpModel()
    vs=[m.new_bool_var('') for p in pairs]
    groups=defaultdict(list)
    for h,(i,j,mask) in enumerate(pairs):
        for el in list(mask)+[i,j]:groups[el].append(h)
    unique={tuple(ls) for ls in groups.values() if len(ls)>1}
    for ls in unique:m.add_at_most_one(vs[i] for i in ls)
    m.maximize(sum(vs));s=cp_model.CpSolver();s.parameters.max_time_in_seconds=seconds;s.parameters.num_search_workers=4
    result=s.solve(m)
    print('status',s.status_name(result),'count',s.objective_value,'upper',s.best_objective_bound,flush=True)
    if result in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        selected=[(lib[i][0],lib[j][0]) for v,(i,j,_) in zip(vs,pairs) if s.value(v)]
        with open(f'packing-{r}.json','w') as f:json.dump(selected,f)
if __name__=='__main__':solve(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
