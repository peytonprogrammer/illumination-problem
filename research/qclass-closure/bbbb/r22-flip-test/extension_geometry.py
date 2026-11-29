"""Verify the inputs for the two final disk arguments and the shielding control."""
from math import gcd
from pathlib import Path
from extension import Cut,det,color,rigid,patch_data
from verify import replay
from seed import vertices
import gzip

def green_contacts(m):
    contacts=[]
    for h,H in enumerate(m.twin):
        if h>=H:continue
        p,q=[m.start[m.nxt[m.nxt[x]]] for x in (h,H)]
        if not ({color(p),color(q)} in ({'S','G'},{'T','G'})):continue
        x,y=patch_data(m,h)
        assert (x>=0)!=(y<=0)
        contacts.append((p,q,h,m.start[h] if x>=0 else m.start[H]))
    return contacts

def point(v):
    return vertices[v if v<22 else 22+(v%2)]

m=Cut()
for removed,expected,budget in [((0,2,5,8),18,2),((4,7,8,12),20,1)]:
    keep=set(range(14))-set(removed)
    regions=list(m.regions(keep))
    region=max(regions,key=len)
    assert len(region)==expected
    fixed=set(range(48))-set().union(*(r for r in regions if not rigid(m,r)))
    extra=[x for x in green_contacts(m) if {m.face[x[2]],m.face[m.twin[x[2]]]}<=fixed]
    assert len(extra)==2 and len({x[3] for x in extra})==1
    # Outside the large component only the ten kept source-target pairs can occur.
    for r in regions:
        if r==region:continue
        if rigid(m,r):
            assert all(not pair<=r for pair in m.pairs)
        else:
            assert not {'S','T'}<={color(m.start[h]) for f in r for h in m.faces[f]}
    sectors=m.region_info(region);interior={v for v,k,cyc in sectors if cyc}
    green={v for v in interior if color(v)=='G'}
    assert len(green)==2
    excess=sum(det(m.vec[a],m.vec[b])-1 for a,b,c in (m.faces[f] for f in region))
    boundary=sum(gcd(*m.vec[h])-1 for f in region for h in m.faces[f] if m.face[m.twin[h]] not in region)
    assert excess-boundary==2*budget
    print('removed',removed,'faces',expected,'spare face ceiling',expected-14,
          'green labels',sorted(green),'interior grid-point budget',budget,'outside contacts',extra)
    if budget==1:
        nonunit=[m.faces[f] for f in region if det(*(m.vec[h] for h in m.faces[f][:2]))>1]
        assert len(nonunit)==1
        hs=nonunit[0];assert all(gcd(*m.vec[h])==1 for h in hs)
        assert det(m.vec[hs[0]],m.vec[hs[1]])==3
        parity=tuple(sum(point(m.start[h])[j] for h in hs)%2 for j in (0,1))
        possible={tuple(x%2 for x in point(v)) for v in interior-green}
        assert parity==(0,1) and parity not in possible and all(v<22 for v in interior-green)
        print('point parity',parity,'third interior corner parities',sorted(possible))
with gzip.open(Path(__file__).with_name('fourteen-flips.txt.gz'),'rt') as f:steps=list(map(int,f))
with Path(__file__).with_name('extension-shielded-flips.txt').open() as f:steps.extend(map(int,f))
m.start,m.twin,m.nxt,m.vec,m.faces,m.candidates=replay(steps,mesh_snapshot=True)
assert len(m.candidates)==10 and not green_contacts(m)
print('shielded control: ten source-target pairs and zero green contacts')
