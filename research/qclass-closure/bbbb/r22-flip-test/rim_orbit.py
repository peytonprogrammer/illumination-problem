"""Necessary counts for triangulations retaining a full directional cylinder boundary."""
from collections import Counter, defaultdict, deque
from pathlib import Path
import runpy
review=Path(__file__).resolve().parents[3]/'illumination-generalization-2026-11-06/fable/directions-2026-11-09/d144-review-dyadic/checks.py'
api=runpy.run_path(str(review))
cells={(-1,-1),(-1,0),(0,-2),(0,-1),(0,0),(0,1),(1,-3),(1,-2),(1,1),(1,2),(2,1),(2,2),(3,0),(3,1),(4,0)}
def cylinders(h,v,labels):
    seen=set();result=[]
    for i in range(len(h)):
        if i in seen:continue
        row=[];j=i
        while j not in seen:
            row.append(j);seen.add(j);j=h[j]
        bottom=[k for k in row if labels[k]!='.']
        if not bottom:continue
        upper=[v[k] for k in row]
        while all(labels[k]=='.' for k in upper):
            assert all(h[x]==y for x,y in zip(upper,upper[1:]+upper[:1]))
            upper=[v[k] for k in upper]
        top=[k for k in upper if labels[k]!='.']
        result.append((bottom,top))
    return result
def bound(h,v,labels):
    rims=cylinders(h,v,labels); tips=defaultdict(list);bridges=0
    for lo,hi in rims:
        for ring,other in ((lo,hi),(hi,lo)):
            seq=[labels[i] for i in ring]
            options=set(labels[i] for i in other)&{'S','T'}
            assert not any({'S','T'}=={labels[i],labels[j]} for i in ring for j in other)
            bridges+=sum({seq[i-1],seq[(i+1)%len(seq)]}=={'S','T'} for i in range(len(seq)))
            for i in ring:tips[i].append(options)
    assert all(len(opts)==2 for opts in tips.values())
    across=sum(any({a,b}=={'S','T'} for a in x for b in y) for x,y in tips.values())
    assert (across+bridges)%2==0 and len(rims)%2==0
    return len(rims)//2,(across+bridges)//2
if __name__=='__main__':
    o=api['build_origami'](cells,(0,0),(2,2))
    canon,inv,compose=(api[n] for n in ('canon','inv','compose'))
    init=canon(o['h'],o['v'],[x[0] for x in o['corner']])
    q=deque([init]);seen={init};hist=Counter()
    while q:
        h,v,labels=q.popleft();hist[bound(h,v,labels)]+=1
        for x,y in ((h,compose(v,inv(h))),(compose(h,inv(v)),v)):
            canonstate=canon(x,y,labels)
            if canonstate not in seen:seen.add(canonstate);q.append(canonstate)
    print('states',len(seen))
    for k in sorted(hist):print(k,hist[k])
