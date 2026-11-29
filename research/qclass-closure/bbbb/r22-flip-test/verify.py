"""Replay edge names by developing both faces in a common plane."""
import sys
from collections import Counter,defaultdict
from seed import seed

def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))
def add(a,b):
    return tuple(x+y for x,y in zip(a,b))
def mul(k,a):
    return tuple(k*x for x in a)
def det(a,b):
    return a[0]*b[1]-a[1]*b[0]

def replay(steps, export=None, *, mesh_snapshot=False):
    rows=seed()
    start=[r[0] for r in rows]
    twin=[r[3] for r in rows]
    chart=[((1,1) if h<72 else (-1,1)) for h in range(144)]
    nxt=[i-i%3+(i+1)%3 for i in range(len(rows))]
    vec=[r[1:3] for r in rows]
    def patch(h):
        H=twin[h]
        a,b=nxt[h],nxt[nxt[h]]
        c,d=nxt[H],nxt[nxt[H]]
        k=-1 if vec[h]==vec[H] else 1
        assert vec[h]==mul(-k,vec[H])
        return (h,a,b,H,c,d), (add(vec[h],vec[a]),mul(k,vec[c])), k
    for h in steps:
        (h,a,b,H,c,d),(s,t),k=patch(h)
        assert len({h,a,b,H,c,d})==6
        # Both diagonals meet strictly inside both segments.
        assert det(vec[h],s)*det(vec[h],t)<0
        assert det(sub(s,t),mul(-1,t))*det(sub(s,t),sub(vec[h],t))<0
        chart[c],chart[d]=mul(k,chart[c]),mul(k,chart[d])
        chart[h],chart[H]=chart[b],chart[d]
        start[h],start[H]=start[b],start[d]
        vec[h],vec[H]=sub(t,s),sub(s,t)
        vec[c],vec[d]=mul(k,vec[c]),mul(k,vec[d])
        for face in ((h,d,a),(H,b,c)):
            for x,y in zip(face,face[1:]+face[:1]):nxt[x]=y
    faces=[(h,nxt[h],nxt[nxt[h]]) for h in range(144) if h==min(h,nxt[h],nxt[nxt[h]])]
    assert len(faces)==48
    areas=[];corner_types=Counter()
    for face in faces:
        a,b,c=face
        assert nxt[c]==a and add(add(vec[a],vec[b]),vec[c])==(0,0)
        assert det(vec[a],vec[b])>0
        areas.append(det(vec[a],vec[b]))
        corner_types[sum(start[h]>=22 for h in face)]+=1
    assert sum(areas)==60
    candidates=[]
    for h,H in enumerate(twin):
        if h>H:continue
        (h,a,b,H,c,d),(s,t),_=patch(h)
        assert start[h]==start[c] and start[H]==start[a]
        i,j=start[b],start[d]
        if i<22 or j<22 or i%2==j%2:continue
        obstruction=det(s,t)
        # s above the base, t below. Cross(s,t) >=0 indicates the large
        # sector at the base origin, including the diagonal equality.
        at_start=obstruction>=0
        at_end=det(sub(s,vec[h]),sub(t,vec[h]))<=0
        assert at_start!=at_end
        candidates.append((h,start[h] if at_start else start[H],i,j))
    if mesh_snapshot:
        return start, twin, nxt, vec, faces, candidates
    if export:
        import json
        out=[]
        for h,*_ in candidates:
            pair=[]
            for e in (h,twin[h]):
                x=nxt[e];y=nxt[x];mark=start[y]
                def real(w):return tuple(s*v for s,v in zip(chart[y],w))
                arms=[real(vec[y]),real(mul(-1,vec[x]))]
                if det(*arms)<0:arms.reverse()
                pair.append([mark%2,int(mark>=24),*arms])
            out.append(sorted(pair))
        with open(export,'w') as file:json.dump(out,file,indent=1)
    from math import gcd
    directions=Counter()
    for h,H in enumerate(twin):
        if h>H:continue
        x,y=vec[h];g=gcd(x,y)
        if x<0 or (x==0 and y<0):g=-g
        directions[x//g,y//g]+=1
    print('largest parallel edge class',max(directions.values()))
    return faces,candidates,corner_types,areas
if __name__=='__main__':
    import gzip
    opener=gzip.open if sys.argv[1].endswith('.gz') else open
    with opener(sys.argv[1],'rt') as f:steps=[int(line) for line in f]
    faces,candidates,types,areas=replay(steps,sys.argv[2] if len(sys.argv)>2 else None)
    print('flips',len(steps),'faces',len(faces),'doubled area',sum(areas)//2)
    print('candidates',len(candidates),'charges',dict(sorted(Counter(row[1] for row in candidates).items())))
    print('faces by count of colored corners',dict(types),'twice-face-area histogram',dict(Counter(areas)))
