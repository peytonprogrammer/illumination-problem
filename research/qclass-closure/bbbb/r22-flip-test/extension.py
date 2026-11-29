"""Cut the 14-witness triangulation along the retained candidate triangles."""
from collections import Counter
from pathlib import Path
import gzip
from verify import replay, det

CORNERS={1,3,7,8,9,13,15,18,20}
def witness():
    with gzip.open(Path(__file__).with_name('fourteen-flips.txt.gz'),'rt') as f:
        return replay(map(int,f),mesh_snapshot=True)

class Cut:
    def __init__(self):
        self.start,self.twin,self.nxt,self.vec,self.faces,self.candidates=witness()
        self.face={h:i for i,t in enumerate(self.faces) for h in t}
        self.pairs=[{self.face[h],self.face[self.twin[h]]} for h,*_ in self.candidates]
    def regions(self,keep):
        unseen=set(range(len(self.faces))).difference(*(self.pairs[i] for i in keep))
        while unseen:
            root=unseen.pop();stack=[root];region={root}
            while stack:
                for h in self.faces[stack.pop()]:
                    j=self.face[self.twin[h]]
                    if j in unseen:
                        unseen.remove(j);stack.append(j);region.add(j)
            yield region
    def sectors(self,region):
        # Walk through incident triangles in the link of each vertex.
        active={h for i in region for h in self.faces[i]}
        succ=lambda h:self.twin[self.nxt[self.nxt[h]]]
        pred=lambda h:self.nxt[self.twin[h]]
        roots=sorted(h for h in active if pred(h) not in active)
        for h in roots+sorted(active):
            if h not in active:continue
            run=[];k=h
            while k in active:
                active.remove(k);run.append(k);k=succ(k)
            yield run,k==h
    def region_info(self,region):
        return [(self.start[sec[0]],len(sec),cyc) for sec,cyc in self.sectors(region)]
def angle_units(m,hs):
    """Return floor(interior sector angle / pi) by counting half-turns."""
    ray=m.vec[hs[0]]; prev=ray; sign=1; total=0
    def cross(a,b):return a[0]*b[1]-a[1]*b[0]
    def semicircle(v):
        c=cross(ray,v)
        if c: return int(c<0)
        return int(ray[0]*v[0]+ray[1]*v[1]<0)
    for h in hs:
        raw=m.vec[h]
        sign=1 if raw==prev else -1
        assert tuple(sign*x for x in raw)==prev
        end=tuple(-sign*x for x in m.vec[m.nxt[m.nxt[h]]])
        assert cross(prev,end)>0
        total+=semicircle(prev)!=semicircle(end)
        prev=end
    return total

def patch_data(m,h):
    H=m.twin[h];u=m.vec[h];sign=-1 if u==m.vec[H] else 1
    a=m.vec[m.nxt[h]];w=m.vec[m.nxt[H]]
    s=tuple(x+y for x,y in zip(u,a));t=tuple(sign*x for x in w)
    return det(s,t),det(tuple(x-y for x,y in zip(s,u)),tuple(x-y for x,y in zip(t,u)))

def rigid(m,region):
    return all(not (x<0 and y>0)
               for f in region for h in m.faces[f] if m.face[m.twin[h]] in region
               for x,y in [patch_data(m,h)])

def color(v):
    return 'G' if v in (2,14,19) else ('ST'[v%2] if v>=22 else '.')

def persistent_bound(m,rem,localcap=None):
    keep=set(range(14))-set(rem)
    fixed=set().union(*(m.pairs[i] for i in keep))
    changing=[]
    for reg in m.regions(keep):
        if rigid(m,reg):fixed.update(reg)
        else:changing.append(reg)
    rb=Counter();green=Counter()
    for h,H in enumerate(m.twin):
        if H<h or m.face[h] not in fixed or m.face[H] not in fixed:continue
        a,b=[color(m.start[m.nxt[m.nxt[t]]]) for t in (h,H)]
        if a==b or '.' in (a,b):continue
        x,y=patch_data(m,h)
        v=m.start[h] if x>=0 else m.start[H]
        assert (x>=0)!=(y<=0) and v in CORNERS
        if 'G' in (a,b):green[v]+=1
        else:rb[v]+=1
    # A new red-blue pair uses two currently unlocked faces: each retained
    # candidate face already has its unique candidate base. A rigid component
    # cannot adjoin another component except at a locked face.
    regions=[]
    for reg in changing:
        sites={color(m.start[h]) for f in reg for h in m.faces[f]}
        if not {'S','T'}<=sites:continue
        angles=Counter()
        for hs,_ in m.sectors(reg):
            v=m.start[hs[0]]
            if v in CORNERS:angles[v]+=angle_units(m,hs)
        ng=len({m.start[h] for f in reg for h in m.faces[f] if color(m.start[h])=='G'})
        # Each green vertex is interior to a remaining component. A connected
        # normalized green star with j >= 2 such vertices needs 2j-1 faces.
        # One green pole requires at least two faces (its cone angle is pi).
        spare=2*ng-ng//2
        k=(len(reg)-spare)//2
        if localcap:k=min(k,localcap(frozenset(reg)))
        regions.append((k,angles))
    slots={v:2-int(green[v]>0)-rb[v] for v in CORNERS}
    assert min(slots.values())>=0
    # Max flow: the following enumerates cuts of the region-to-corner graph.
    n=len(regions);value=sum(rb.values());best=18
    for mask in range(1<<n):
        a=Counter();b=value
        for i,(k,row) in enumerate(regions):
            if (mask>>i)&1:a.update(row)
            else:b+=k
        best=min(best,b+sum(min(slots[v],a[v]) for v in CORNERS))
    return best
