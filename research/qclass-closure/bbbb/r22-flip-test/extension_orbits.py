"""Upper-bound unrestricted straight re-triangulations of a cut region modulo a prime."""
from collections import deque

P=17
GREEN={2,14,19}
def col(v):
    return 'G' if v in GREEN else ('ST'[v%2] if v>=22 else '.')
def sub(a,b):return ((a[0]-b[0])%P,(a[1]-b[1])%P)
def add(a,b):return ((a[0]+b[0])%P,(a[1]+b[1])%P)
def scale(s,a):return ((s*a[0])%P,(s*a[1])%P)
def det(a,b):return (a[0]*b[1]-a[1]*b[0])%P

def canonical(first,start,vec,nxt,twin):
    # Enumerate oriented faces from one fixed boundary flag. Each triangle's
    # frame is unique up to a half-turn. The physical endpoint labels persist.
    order=[];number={}
    def visit(h):
        for x in (h,nxt[h],nxt[nxt[h]]):
            number[x]=len(order);order.append(x)
    visit(first)
    for h in order:
        t=twin[h]
        if t>=0 and t not in number:visit(t)
    assert len(order)==len(start)
    # Quotient by determinant-one linear chart changes over the finite field.
    u,v=vec[first],vec[nxt[first]]
    inv_area=pow(det(u,v),-1,P)
    def normalized(w):return det(w,v)*inv_area%P,det(u,w)
    rows=[]
    for i,h in enumerate(order):
        if i%3==0:
            sign=1 if normalized(vec[h])<scale(-1,normalized(vec[h])) else -1
            assert vec[h]!=(0,0)
        x,y=scale(sign,normalized(vec[h]));t=twin[h]
        # A negative twin identifies the original, fixed boundary side.
        rows.extend([start[h],x,y,number[t] if t>=0 else 144+(-t-1)])
    return bytes(rows)

def initial(mesh,reg):
    hs=sorted(h for f in reg for h in mesh.faces[f]);idx={h:i for i,h in enumerate(hs)}
    boundary={h:-i-1 for i,h in enumerate(h for h in hs if mesh.twin[h] not in idx)}
    t=[idx[mesh.twin[h]] if mesh.twin[h] in idx else boundary[h] for h in hs]
    first=next(i for i,j in enumerate(t) if j<0)
    return canonical(first,[mesh.start[h] for h in hs],[scale(1,mesh.vec[h]) for h in hs],
                     [idx[mesh.nxt[h]] for h in hs],t)

def walk(mesh,reg,limit):
    init=initial(mesh,reg); seen={init};q=deque([init]);maxk=0
    n=len(init)//4
    nxt=[i-i%3+(i+1)%3 for i in range(n)]
    prev=[nxt[nxt[i]] for i in range(n)]
    while q:
        key=q.popleft()
        st=key[0::4];ve=list(zip(key[1::4],key[2::4]));tw=[143-x if x>=144 else x for x in key[3::4]]
        score=sum({col(st[prev[h]]),col(st[prev[t]])}=={'S','T'} for h,t in enumerate(tw) if h<t)
        maxk=max(maxk,score)
        for h,t in enumerate(tw):
            if h>=t or t in (nxt[h],prev[h]):continue
            a,b=nxt[h],prev[h];c,d=nxt[t],prev[t]
            color1,color2=col(st[b]),col(st[d])
            if color1!='.' and color2!='.' and color1!=color2:continue
            u=ve[h];sign=-1 if u==ve[t] else 1
            assert u==scale(-sign,ve[t])
            s=add(u,ve[a]);z=scale(sign,ve[c]);v=sub(z,s)
            o1,o2=det(u,ve[a]),det(ve[t],ve[c])
            n1,n2=det(v,scale(sign,ve[d])),det(scale(-1,v),ve[b])
            # Positivity and exact area conservation are necessary for every flip.
            assert 2<=o1+o2<=14
            if not n1 or not n2 or n1+n2!=o1+o2:continue
            new_st=list(st);new_vec=ve.copy();new_nxt=nxt.copy()
            new_st[h],new_st[t]=st[b],st[d]
            new_vec[h],new_vec[t]=v,scale(-1,v);new_vec[c],new_vec[d]=z,scale(sign,ve[d])
            new_nxt[h],new_nxt[d],new_nxt[a]=d,a,h
            new_nxt[t],new_nxt[b],new_nxt[c]=b,c,t
            new=canonical(0,new_st,new_vec,new_nxt,tw)
            if new in seen:continue
            if len(seen)>=limit:return None,len(seen)
            seen.add(new);q.append(new)
    return maxk,len(seen)
