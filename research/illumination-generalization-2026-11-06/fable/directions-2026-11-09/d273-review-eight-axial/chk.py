from fractions import Fraction as F
import json,sys
def room(cells): return set(map(tuple,cells))
def inc(C,v):
    x,y=v; return [(x-1,y-1) in C,(x,y-1) in C,(x-1,y) in C,(x,y) in C]  # SW,SE,NW,NE
def vtype(C,v):
    sw,se,nw,ne=inc(C,v); n=sw+se+nw+ne
    if n==3: return 'reflex'
    if n==1: return 'convex'
    if n==2 and ((sw and ne) or (se and nw)): return 'PINCH'
    if n==2: return 'smooth'
    return 'interior' if n==4 else 'outside'
def verts(C):
    V=set()
    for (i,j) in C:
        for v in [(i,j),(i+1,j),(i,j+1),(i+1,j+1)]: V.add(v)
    return {v:vtype(C,v) for v in V}
def unit_open(C,p,d):  # is open unit segment from lattice p in axial dir d interior
    x,y=p; dx,dy=d
    if dx: a=x if dx>0 else x-1; return (a,y) in C and (a,y-1) in C
    b=y if dy>0 else y-1; return (x,b) in C and (x-1,b) in C
def contact(C,p,d):
    q=p
    while unit_open(C,q,d): q=(q[0]+d[0],q[1]+d[1])
    return q
DIRS=[(1,0),(-1,0),(0,1),(0,-1)]
def walls(C):
    # count maximal boundary edges = number of corners (convex+reflex)
    t=verts(C).values(); return sum(1 for x in t if x in('reflex','convex'))
def report(name,C,S,T):
    V=verts(C); R={v for v,t in V.items() if t=='reflex'}
    print('==',name,'cells',len(C),'walls',walls(C),'reflex',len(R),'convex',sum(t=='convex' for t in V.values()),'pinch',[v for v,t in V.items() if t=='PINCH'])
    A=set()
    for M in (S,T):
        for d in DIRS:
            c=contact(C,M,d); t=V.get(c); dist=abs(c[0]-M[0])+abs(c[1]-M[1])
            print('  mark',M,'dir',d,'contact',c,'dist',dist,t, 'cells',inc(C,c))
            if t=='reflex': A.add(c)
    print('  |A|=',len(A),' reflex outside A:',sorted(R-A))
    return R,A
# pieces after cutting along both crosses (lattice marks, cuts along lattice lines)
def pieces(C,S,T):
    cut=set()  # unit edges on cuts, as frozenset of endpoints
    for M in (S,T):
        for d in DIRS:
            q=M
            while unit_open(C,q,d):
                q2=(q[0]+d[0],q[1]+d[1]); cut.add(frozenset([q,q2])); q=q2
    seen={};comp=[]
    for c in C:
        if c in seen: continue
        st=[c]; seen[c]=len(comp); cur=[c]
        while st:
            i,j=st.pop()
            for (a,b),e in [((i+1,j),((i+1,j),(i+1,j+1))),((i-1,j),((i,j),(i,j+1))),((i,j+1),((i,j+1),(i+1,j+1))),((i,j-1),((i,j),(i+1,j)))]:
                if (a,b) in C and (a,b) not in seen and frozenset(e) not in cut:
                    seen[(a,b)]=len(comp); st.append((a,b)); cur.append((a,b))
        comp.append(sorted(cur))
    def corners(P):
        Ps=set(P); return {v for (i,j) in P for v in [(i,j),(i+1,j),(i,j+1),(i+1,j+1)]}
    return [P for P in comp if S in corners(P) and T in corners(P)], comp
# exact billiard trace; returns list of hit points or failure
def trace(C,S,d,T,maxb=60):
    V=verts(C); p=(F(S[0]),F(S[1])); dx,dy=F(d[0]),F(d[1]); out=[]
    for _ in range(maxb):
        # T on open leg?
        tx,ty=F(T[0])-p[0],F(T[1])-p[1]
        # next grid crossing
        cand=[]
        if dx: 
            nx=(p[0].__floor__()+1) if dx>0 else (p[0].__ceil__()-1); cand.append((nx-p[0])/dx)
        if dy:
            ny=(p[1].__floor__()+1) if dy>0 else (p[1].__ceil__()-1); cand.append((ny-p[1])/dy)
        t=min(cand); q=(p[0]+t*dx,p[1]+t*dy)
        # does T lie on segment p->q (excluding p)?
        if dx*ty==dy*tx:
            s=(tx/dx) if dx else (ty/dy)
            if 0<s<=t: out.append(('REACH',T)); return out
        xi=q[0].denominator==1; yi=q[1].denominator==1
        if xi and yi:
            v=(int(q[0]),int(q[1])); typ=V.get(v,'outside')
            if typ=='smooth':
                sw,se,nw,ne=inc(C,v)
                if sw==se: dy=-dy; out.append(('bounceH@lattice',q))
                else: dx=-dx; out.append(('bounceV@lattice',q))
                p=q; continue
            if typ!='interior': out.append(('VERTEX',v,typ)); return out
            p=q; continue
        # crossing a vertical line x=q0 (xi) or horizontal (yi)
        if xi:
            x=int(q[0]); j=q[1].__floor__(); nxt=(x if dx>0 else x-1, j)
            if nxt not in C: out.append(('bounceV',q)); dx=-dx
        else:
            y=int(q[1]); i=q[0].__floor__(); nxt=(i, y if dy>0 else y-1)
            if nxt not in C: out.append(('bounceH',q)); dy=-dy
        p=q
    out.append(('MAX',)); return out
