"""Finite compact resonance test with the extra launch toward the solid left wall."""
from fractions import Fraction as F
from itertools import product
import itertools
import json
import math
import resource
import sys
import time
import zipfile

from barycentric import setup, here, chart_vertices, coefficients, TerminalReturn
from gen import lin, padd, psc, pmul, check_smt2
import z3


def possible(limit):
    for p,q in product(range(1,10),repeat=2):
        u=limit-p-q
        if u>=0 and u*u>=4*p*q and math.gcd(p,q)==1:
            yield p,q


def clipped_x(xs,coef):
    verts,_=chart_vertices(xs,[],12,"")
    s=[sum(v[x]*c for x,c in coef.items()) for v in verts]
    out=[v for i,v in enumerate(verts) if s[i]==0]
    for i,j in itertools.combinations(range(6),2):
        if s[i]*s[j]<0:
            t=F(s[i],s[i]-s[j])
            out.append({x:(1-t)*verts[i][x]+t*verts[j][x] for x in xs})
    return out


def run(tight=False, certify=False, replay=False):
    room,rev,_=setup('above',12)
    xs,ys=room.xs,room.ys
    _,vy=chart_vertices(xs,ys,12,"")
    A,B=lin(xs[3]),lin(xs[1])
    B2=padd(B,psc(lin(xs[0]),2))
    H=lin(*ys[2:4])
    AP=pmul(A,lin(*ys[2:]))
    BR=pmul(B,lin(*ys[:4]))
    axes=[room.axis('v'),room.axis('h')]+[TerminalReturn(r,n,axis) for axis in 'hv' for n in (1,2) for r in (room,rev)]
    archive=None
    selected={}
    source_files=sorted(here.glob('above-*.json'))
    if replay:
        selected=json.loads((here/'selected-paths.json').read_text())
        source_files=[]
    if certify or replay:
        archive=zipfile.ZipFile(here/'above-12-certificates.zip','w',zipfile.ZIP_DEFLATED)
    raw={}
    for f in source_files:
        ws=json.loads(f.read_text())['witnesses']
        for a in axes:
            for w in ws.get(a.name,[]):
                w=tuple(map(tuple,w))
                raw[a.name,w]=a.build(w)[1]
    counts={}
    earlier=(json.loads((here/'second-launch.json').read_text()) if tight and not (certify or replay) else {})
    start=time.process_time()
    for p,q in possible(F(63,5)):
        for h,k in possible(F(14)):
            # B2/B = kp/(hq). Since xS>0, B2>B.
            ratio=F(k*p,h*q)
            if ratio<=1: continue
            label=f'{p}/{q}:{h}/{k}'
            if tight and not (certify or replay) and earlier.get(label,[None,None])[1]!="unknown":
                continue
            vx=clipped_x(xs,{xs[0]:2,xs[1]:1-ratio})
            if not vx: continue
            corners=[{(x,y):u[x]*v[y] for x in xs for y in ys} for u in vx for v in vy]
            n=len(corners)
            sol=z3.SolverFor("QF_LRA")
            sol.set(timeout=6000 if replay else 1600)
            weights=z3.Reals(' '.join(f'w{i}' for i in range(n)))
            sol.add([v>=0 for v in weights]); sol.add(z3.Sum(weights)==1)
            def values(poly):
                return [sum(c*corner[i] for i,c in poly.items()) for corner in corners]
            def expr(row):
                lcm=math.lcm(*(F(x).denominator for x in row))
                ints=[int(x*lcm) for x in row]
                gcd=math.gcd(*ints) or 1
                return z3.Sum([a//gcd*v for a,v in zip(ints,weights) if a])
            def ge(poly):
                sol.add(expr(values(poly))>=0)
            def eq(poly):
                sol.add(expr(values(poly))==0)
            def miss(margins):
                rows=coefficients(margins,corners)
                if rows is not None:
                    sol.add(z3.Or([expr(row)<=0 for row in rows]) if rows else z3.BoolVal(False))
            eq(padd(pmul(lin(ys[2]),lin(*xs)),psc(pmul(lin(ys[3]),lin(*xs[:5])),-1)))
            eq(padd(psc(AP,q),psc(BR,-p)))
            ge(padd(pmul(lin(ys[3]),lin(*xs[3:5])),psc(pmul(lin(ys[2]),lin(*xs[2:5])),-1)))
            if tight:
                for num in range(6,17):
                    t=F(num,16)
                    ge(pmul(padd(lin(*xs[:5]),psc(lin(*xs),-t)),
                            padd(lin(ys[2]),psc(lin(ys[3]),-t))))
                for num in range(3,22):
                    t=F(num,8)
                    ge(pmul(padd(psc(A,q),psc(B,-p*t)),
                            padd(lin(*ys[:4]),psc(lin(*ys[2:]),-t))))
            for source,i,j,fac in ((B,p,q,F(5,9)),(B2,h,k,F(1,2))):
                tol=psc(pmul(H,padd(A,source)),fac*i)
                ge(padd(AP,psc(tol,-1)))
                for sign in (-1,1):
                    offset=psc(padd(pmul(A,lin(ys[5])),psc(pmul(source,lin(ys[0])),sign)),i)
                    for z in range(-i-j,i+j+1,2):
                        z0=padd(offset,psc(AP,z))
                        miss([padd(tol,z0),padd(tol,psc(z0,-1))])
            vv=lin(*ys[2:5]); tt=padd(lin(ys[1]),psc(lin(ys[0]),2))
            ww=lin(*xs[3:5])
            miss([padd(pmul(ww,padd(vv,tt)),psc(pmul(lin(xs[j]),vv),-2)) for j in (3,4)])
            used=[]
            if replay:
                for name,w0 in selected[label]:
                    w=tuple(map(tuple,w0))
                    ax=next(a for a in axes if a.name==name)
                    miss(ax.build(w)[1])
            res=sol.check()
            phase="analytic"
            if res!=z3.unsat and not replay:
                if tight:
                    # Only add a fixed witness when its entire strict box contains
                    # the current relaxed model. Avoid branching on unrelated paths.
                    candidates={key:coefficients(margins,corners) for key,margins in raw.items()}
                    for step in range(50):
                        if res!=z3.sat:
                            break
                        model=sol.model()
                        wts=[F(model.eval(v,model_completion=True).as_fraction()) for v in weights]
                        denom=math.lcm(*(v.denominator for v in wts))
                        iw=[int(v*denom) for v in wts]
                        wins=[(len(rows),key) for key,rows in candidates.items() if rows is not None
                              and all(sum(a*b for a,b in zip(r,iw))>0 for r in rows)]
                        if not wins:
                            break
                        _,key=min(wins)
                        used.append(key)
                        rows=candidates.pop(key)
                        sol.add(z3.Or([expr(r)<=0 for r in rows]) if rows else z3.BoolVal(False))
                        res=sol.check()
                else:
                    for margins in raw.values():
                        miss(margins)
                    res=sol.check()
                phase="paths"
            if certify or replay:
                assert res==z3.unsat,(label,res)
                if not replay:
                    selected[label]=used
                member=label.replace('/', '_').replace(':','-')+'.smt2'
                export=z3.Solver()
                export.add(list(sol.assertions()))
                text="(set-logic QF_LRA)\n"+export.sexpr()+"\n(check-sat)\n"
                archive.writestr(member,text)
                results=check_smt2(text,timeout_s=6)
                print("dual",label,results,flush=True)
                assert results==('unsat','unsat'),(label,results)
            print(p,q,h,k,phase,res,round(time.process_time()-start,1),flush=True)
            counts[f'{p}/{q}:{h}/{k}']=[phase,str(res)]
            (here/('certified.json' if certify or replay else 'second-tight.json' if tight else 'second-launch.json')).write_text(json.dumps(counts,indent=2)+"\n")
            if time.process_time()-start>220:
                raise TimeoutError("aggregate run budget exceeded")
    if archive:
        archive.close()
        if not replay:
            (here/'selected-paths.json').write_text(json.dumps(selected,indent=2)+"\n")
        assert len(counts)==94
    print("cpu_s",round(time.process_time()-start,2),flush=True)

if __name__=="__main__":
    resource.setrlimit(resource.RLIMIT_CPU,(228,232))
    run(any(a in sys.argv for a in ("--tight","--certify","--replay")), "--certify" in sys.argv,"--replay" in sys.argv)
