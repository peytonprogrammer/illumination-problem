"""Exact resonance slices left by the two analytic gate tests on the above core."""
from fractions import Fraction as F
import json
import math
import resource
import time

from run import here, setup
from gen import (TerminalReturn, check_smt2, lin, padd, pmul, psc, relaxed_lra)
import z3


class Necessary:
    name='necessary'
    def __init__(self):
        self.tests={}
    def build(self,key):
        return None,self.tests[key],None


def solve(p,q):
    room,rev,region=setup('above',12)
    xs,ys=room.xs,room.ys
    region += [('>=',pmul(a,b)) for _,a in region[:6] for _,b in region[6:]]
    A,B=lin(xs[3]),lin(xs[1])
    H=lin(*ys[2:4])
    AP,BR=pmul(A,lin(*ys[2:])),pmul(B,lin(*ys[:4]))
    eq=[padd(pmul(lin(ys[2]),lin(*xs)),psc(pmul(lin(ys[3]),lin(*xs[:5])),-1)),
        padd(psc(AP,q),psc(BR,-p))]
    region += [('>=',psc(e,sign)) for e in eq for sign in (1,-1)]
    # For d=12, C/(A+B+C)>=1/9, so the tolerance in (1) is at least 5H(A+B)/9.
    # Use units 9p throughout. In those units g=9AP, allowance=5p H(A+B).
    g=psc(AP,9)
    radius=psc(pmul(H,padd(A,B)),5*p)
    region.append(('>=',padd(g,psc(radius,-1))))
    # The zero-winding vertical center would light the pair otherwise.
    w=lin(*xs[3:5])
    region.append(('>=',padd(pmul(lin(ys[3]),w),psc(pmul(lin(ys[2]),lin(*xs[2:5])),-1))))
    tests=Necessary()
    x=psc(pmul(A,lin(ys[5])),9*p)
    y=psc(pmul(B,lin(ys[0])),9*p)
    for sign in (-1,1):
        for n in range(-p-q-1,p+q+2):
            if (n-p-q)%2: continue
            center=padd(x,psc(y,sign),psc(g,n))
            tests.tests[sign,n]=[padd(radius,center),padd(radius,psc(center,-1))]
    # On the miss of the vertical floor-image span test.
    v=lin(*ys[2:5])
    t=padd(lin(ys[1]),psc(lin(ys[0]),2))
    tests.tests['v-span']=[padd(pmul(w,padd(v,t)),psc(pmul(lin(xs[j]),v),-2)) for j in (3,4)]
    bank={tests:list(tests.tests)}
    prefix=relaxed_lra(room,region,bank)
    slv=z3.SolverFor('QF_LRA')
    slv.set(timeout=3500)
    slv.from_string(prefix)
    res=slv.check()
    if res==z3.unsat:
        return 'analytic',0,prefix
    axes=[room.axis('v'),room.axis('h')]+[TerminalReturn(r,n,axis) for axis in 'hv' for n in (1,2) for r in (room,rev)]
    for ax in axes:
        pool=set()
        for path in sorted(here.glob('above-12*.json')):
            pool.update(tuple(map(tuple,w)) for w in json.loads(path.read_text())['witnesses'].get(ax.name,[]))
        bank[ax]=sorted(pool)
    text=relaxed_lra(room,region,bank)
    slv=z3.SolverFor('QF_LRA')
    slv.set(timeout=4500)
    slv.from_string(text)
    res=slv.check()
    return str(res),sum(len(bank[a]) for a in axes),text


if __name__=='__main__':
    resource.setrlimit(resource.RLIMIT_CPU,(260,265))
    start=time.process_time()
    results={}
    for p in range(1,10):
        for q in range(1,10):
            # (sqrt(p)+sqrt(q))^2 <= 63/5 by Cauchy-Schwarz.
            D=63-5*(p+q)
            if math.gcd(p,q)>1 or D<0 or 100*p*q>D*D: continue
            status,count,text=solve(p,q)
            if status in ('analytic','unsat'):
                c1,c2=check_smt2(text,timeout_s=4)
                status+=f"/{c1}/{c2}"
            results[f'{p}/{q}']=[status,count]
            print(p,q,status,count,'cumulative',round(time.process_time()-start,2),flush=True)
            (here/'resonance.json').write_text(json.dumps(results,indent=2)+"\n")
    print("cpu_s",round(time.process_time()-start,2),flush=True)
