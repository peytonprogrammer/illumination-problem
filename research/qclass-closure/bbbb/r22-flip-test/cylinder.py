"""Optimize every triangulation containing the two identified rims of one strip."""
from collections import defaultdict,Counter
from itertools import product
from math import gcd
from fractions import Fraction as F
from seed import vertices
import sys

cells=sorted({(-1,-1),(-1,0),(0,-2),(0,-1),(0,0),(0,1),(1,-3),(1,-2),(1,1),(1,2),(2,1),(2,2),(3,0),(3,1),(4,0)})
floor=set(cells)
states=[(x,y,s,t) for x,y in cells for s,t in ((1,1),(-1,1),(1,-1),(-1,-1))]
def move(st,axis):
    x,y,s,t=st
    if axis==0:return (x+s,y,s,t) if (x+s,y) in floor else (x,y,-s,t)
    return (x,y+t,s,t) if (x,y+t) in floor else (x,y,s,-t)
def rims(p,q):
    order=[axis for _,axis in sorted([(F(i,p),0) for i in range(1,p)]+[(F(i,q),1) for i in range(1,q)])]
    st=states[0];j=0;entry=[[],[]];length=0
    while True:
        if j==0:entry[0].append(st)
        if j==q-1:entry[1].append(move(st,0))
        for _ in range((j+p)//q):st=move(st,0)
        st=move(st,1);j=(j+p)%q;length+=1
        if (st,j)==(states[0],0):break
    if length!=30*q:return
    result=[]
    for rows in entry:
        rim=[]
        for k,st in enumerate(rows):
            x,y,s,t=st;site=(x+(s<0),y+(t<0))
            if site not in vertices:continue
            v=vertices.index(site)
            if v>=22:v+=2*(s!=t)
            inc=rows[k-1]
            for axis in order:inc=move(inc,axis)
            xx,yy,ss,tt=inc
            assert (xx+(ss>0),yy+(tt>0))==site
            rim.append((v,(v,s,t,s!=t),(v,-ss,-tt,ss!=tt)))
        result.append(([r[0] for r in rim],[tuple(sorted((r[1],rim[(i+1)%len(rim)][2]))) for i,r in enumerate(rim)]))
    es=Counter(x for vs,edges in result for x in edges)
    assert len(es)==24 and set(es.values())=={2}
    return result
def color(v):return v%2+1 if v>=22 else 0
def solve(p,q,limit):
    from ortools.sat.python import cp_model
    rs=rims(p,q)
    if rs is None:return
    (B,eb),(T,et)=rs;nb,nt=len(B),len(T)
    model=cp_model.CpModel();H={};V={};objective=[]
    es=defaultdict(list)
    for i,j in product(range(nb),range(nt)):
        H[i,j]=model.new_bool_var('');V[i,j]=model.new_bool_var('')
    def both(x,y):
        z=model.new_bool_var('');model.add(z<=x);model.add(z<=y)
        model.add(z>=x+y-1);return z
    for i,j in H:
        ih,jv=H[(i-1)%nb,j],V[i,(j-1)%nt]
        model.add(ih+jv==H[i,j]+V[i,j]);model.add(H[i,j]+V[i,j]<=1)
        for prev,cv in ((ih,color(B[i-1])),(jv,color(T[j-1]))):
            for nxt,dv in ((H[i,j],color(B[(i+1)%nb])),(V[i,j],color(T[(j+1)%nt]))):
                if cv*dv==2:objective.append(both(prev,nxt))
    for i,e in enumerate(eb):
        model.add(sum(H[i,j] for j in range(nt))==1)
        es[e].append([sum(H[i,j] for j in range(nt) if color(T[j])==c) for c in (1,2)])
    for j,e in enumerate(et):
        model.add(sum(V[i,j] for i in range(nb))==1)
        es[e].append([sum(V[i,j] for i in range(nb) if color(B[i])==c) for c in (1,2)])
    for a,b in es.values():
        for i in range(2):objective.append(both(a[i],b[1-i]))
    model.maximize(sum(objective))
    s=cp_model.CpSolver();s.parameters.num_search_workers=4;s.parameters.max_time_in_seconds=limit
    status=s.solve(model);print((p,q),'slots',nb,nt,s.status_name(status),'lower',s.objective_value,'upper',s.best_objective_bound,flush=True)
    if status in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        start=next(pos for pos in H if s.value(H[pos]));path=[]
        i,j=start
        while not path or (i,j)!=start:
            d='B' if s.value(H[i,j]) else 'T'
            path.append(d)
            if d=='B':i=(i+1)%nb
            else:j=(j+1)%nt
        assert len(path)==nb+nt
        print('path',start,''.join(path),flush=True)
if __name__=='__main__':solve(int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]))
