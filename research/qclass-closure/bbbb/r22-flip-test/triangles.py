"""Develop an integral triangle across the walls of the two-copy R22 surface."""
from collections import defaultdict
from seed import vertices
from fractions import Fraction as F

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
        scale=2*max(abs(A[0]-B[0]),abs(A[1]-B[1]))+1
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
            choices.append((scale,px,py,int(sh),dx,dy))
        assert len(set(choices))==1,(choices,t,A)
        return choices[0]
    out=[]
    for sheet in (0,1):
        f,g=germ(a,b,sheet),germ(b,a,sheet)
        # Physical developments reverse orientation if the apex starts on back.
        side=(1 if f<g else -1)*(-1 if sheet else 1)
        out.append((min(f,g),side,{(u,v,s^sheet):ls for (u,v,s),ls in pieces.items()}))
    return out

