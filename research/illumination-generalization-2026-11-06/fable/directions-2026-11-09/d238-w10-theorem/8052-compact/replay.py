"""Replay the terminal returns from d262's stored rational countermodels on physical walls."""
import ast
from fractions import Fraction as F
from itertools import accumulate
from run import here, setup
from gen import TerminalReturn, peval


def walls(room, X, Y):
    runs={}
    for c,r in room.cells:
        for axis, fixed, start, other in (
            (0,c,r,(c-1,r)),(0,c+1,r,(c+1,r)),
            (1,r,c,(c,r-1)),(1,r+1,c,(c,r+1))):
            if other not in room.cells:
                runs.setdefault((axis,fixed),[]).append(start)
    out=[]
    for (axis,fixed),units in runs.items():
        normal,trans=(X,Y) if axis==0 else (Y,X)
        intervals=[]
        for i in sorted(units):
            if intervals and intervals[-1][1]==i:
                intervals[-1][1]=i+1
            else:
                intervals.append([i,i+1])
        out.extend((axis,normal[fixed],trans[a],trans[b]) for a,b in intervals)
    return out


def trace(room,val,vx,vy,remaining):
    X=list(accumulate((val[x] for x in room.xs),initial=F(0)))
    Y=list(accumulate((val[y] for y in room.ys),initial=F(0)))
    edges=walls(room,X,Y)
    P=[X[room.S[0]],Y[room.S[1]]]
    v=[vx,vy]
    side_hits=0
    while remaining>0:
        events=[]
        for ax,line,lo,hi in edges:
            if v[ax]==0:
                continue
            dt=(line-P[ax])/v[ax]
            cross=P[1-ax]+v[1-ax]*dt
            if 0<dt<=remaining and lo<=cross<=hi:
                events.append((dt,ax,lo<cross<hi))
        dt=min((event[0] for event in events),default=remaining)
        P=[coord+speed*dt for coord,speed in zip(P,v)]
        remaining-=dt
        hits=[event for event in events if event[0]==dt]
        if hits:
            assert len(hits)==1 and hits[0][2], ("corner",P)
            ax=hits[0][1]
            v[ax]=-v[ax]
            side_hits+=ax==0
    assert P==[X[room.T[0]],Y[room.T[1]]], ("endpoint",P)
    return side_hits


covered=set()
count=0
for place in ("above","equal","below"):
    forward,reverse,_=setup(place,12)
    for line in (here/f"{place}-12.log").read_text().splitlines():
        if line.startswith("  point "):
            val={k:F(v) for k,v in ast.literal_eval(line[8:]).items()}
        if not line.startswith("  add return-"):
            continue
        name,rest=line[6:].split(" ",1)
        wit=ast.literal_eval(rest.split(" score ")[0])
        _,idx,n=name.split('-')
        room=forward if int(idx)==forward.S[0] else reverse
        rule=TerminalReturn(room,int(n))
        N,margins,_=rule.build(wit)
        assert all(peval(p,val)>0 for p in margins)
        travel=peval(rule.D,val)
        hits=trace(room,val,F(1 if room is forward else -1),peval(N,val)/travel,travel)
        assert hits==int(n)
        covered.add((idx,n))
        count+=1
print("Exact physical replays:",count,"; (source x index, terminal contacts):",sorted(covered))

# Prescribed images at the first m covered by the frontier inequality.
eps=F(1,100)
m=1000
P,R=12*m+eps,8*m+4-eps
A,B,H=12*R/(159*P),8*P/R,F(4)
D=A+B+1
V,Z=P-eps,H-R+eps
period=2*(B*R-159*A*P)
turns=round(-(A*V+B*(Z-H))/period)
V-=318*P*turns
Z+=2*R*turns
offset=A*V+B*(Z-H)
Ebound=H*(1-B/D)
Fbound=H*(1-A/D)
ideal_E=Ebound*offset/(A*Ebound+B*Fbound)
i=round(((ideal_E-V)*D/B-(Z-V))/(2*H))
slope=(Z-V+2*H*i)/D
E=V+B*slope
Fgate=E+slope-2*H*i
assert -H<E<H and 0<Fgate<2*H and Fgate+A*slope==Z
print("Frontier m=1000: terminal translation",turns,"middle winding",i,"both gates strict")
