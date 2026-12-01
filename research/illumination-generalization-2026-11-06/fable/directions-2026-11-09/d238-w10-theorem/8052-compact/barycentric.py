"""CEGAR in barycentric product coordinates, with exact integral clauses."""
import json
import math
import resource
import sys
import time
from fractions import Fraction as Fr
from functools import reduce

import cvc5
from cvc5 import Kind
from run import setup, here
from gen import TerminalReturn, check_smt2, lin, padd, pmul, psc


def vertices(names, den):
    return [{v: 1+(den-len(names))*(v == pivot) for v in names} for pivot in names]


def coefficients(margins, corner_products):
    rows = []
    for p in margins:
        values = [sum(c*corner[k] for k,c in p.items()) for corner in corner_products]
        if min(values) > 0:
            continue
        if max(values) <= 0:
            return None
        scale = math.lcm(*(Fr(a).denominator for a in values))
        integers = [int(a*scale) for a in values]
        gcd = reduce(math.gcd, integers)
        row = tuple(v//gcd for v in integers)
        if row not in rows:
            rows.append(row)
    return rows


# Both children replace one endpoint of the indicated simplex edge by its
# midpoint. Their closed union is the parent, including the common facet.
splits = [('y',1,4), ('x',0,3), ('y',3,4), ('x',1,4), ('y',0,2), ('x',2,5)]
def chart_vertices(xs, ys, den, path):
    vx, vy = vertices(xs,den), vertices(ys,den)
    for bit,(axis,i,j) in zip(path,splits, strict=False):
        side=vx if axis=='x' else vy
        mid={v:Fr(side[i][v]+side[j][v],2) for v in side[i]}
        side[i if bit=='0' else j]=mid
    return vx,vy


def geometric_tests(room):
    """Sufficient tests from the 8052 vertical frame, for the above placement."""
    xs,ys=room.xs,room.ys
    left=lin(*xs[:2])
    x2=lin(*xs[:3])
    x3=lin(*xs[:5])
    full=lin(*xs)
    w=lin(*xs[3:5])
    d,e=lin(ys[2]),lin(ys[3])
    U=padd(pmul(d,lin(*xs[2:5])),pmul(e,x2))
    for j,k in [(0,0),(1,-1),(1,-2),(1,-3),(2,-2),(2,-3),(2,-4),(2,-5)]:
        centre=padd(psc(pmul(d,full),2*j),psc(pmul(e,x3),2*k+1))
        yield f"gate:{j},{k}",[padd(U,centre),padd(U,psc(centre,-1))]
    # w(1+t/v)>2max(A,w-A), v=alpha+K, t=2q-beta.
    v=lin(*ys[2:5])
    t=padd(psc(lin(ys[0]),2),lin(ys[1]))
    yield "terminal-span",[padd(pmul(w,padd(v,t)),psc(pmul(lin(xs[j]),v),-2)) for j in (3,4)]


def run(placement, den, cap, path="",use_tests=False,resonance=False,vertical_returns=False):
    assert len(path)<=len(splits) and set(path)<=set("01")
    room, reverse, _ = setup(placement, den)
    xs, ys = room.xs, room.ys
    vx, vy = chart_vertices(xs,ys,den,path)
    corners = [{(x,y):xx[x]*yy[y] for x in xs for y in ys} for xx in vx for yy in vy]
    axes = [room.axis("v"),room.axis("h")]+[TerminalReturn(r,n) for n in (1,2) for r in (room,reverse)]
    if vertical_returns:
        axes += [TerminalReturn(r,n,"v") for r in (room,reverse) for n in (1,2)]
    bank, chosen, seen = {}, {}, set()
    smt = cvc5.Solver()
    smt.setOption("produce-models","true")
    smt.setOption("tlimit-per","12000")
    smt.setLogic("QF_LRA")
    var = [smt.mkConst(smt.getRealSort(),f"c{i}") for i in range(len(corners))]
    zero = smt.mkReal(0)
    def term(kind,args):
        return smt.mkTerm(kind,*args) if len(args)>1 else args[0]
    for c in var:
        smt.assertFormula(smt.mkTerm(Kind.GEQ,c,zero))
    smt.assertFormula(smt.mkTerm(Kind.EQUAL,term(Kind.ADD,var),smt.mkReal(1)))

    def add(key):
        ax,w = key
        rows = bank[key]
        clauses=[]
        for row in rows:
            summands=[smt.mkTerm(Kind.MULT,smt.mkReal(a),c) for a,c in zip(row,var) if a]
            clauses.append(smt.mkTerm(Kind.LEQ,term(Kind.ADD,summands),zero))
        smt.assertFormula(term(Kind.OR,clauses) if clauses else smt.mkBoolean(False))
        chosen[key]=True

    if resonance:
        # Only the band at denominator one needs this certificate.
        # On its complement the explicit gate-center rounding rule applies.
        denroot=pmul(lin(ys[3]),lin(*xs[:5]))
        numroot=pmul(lin(ys[2]),lin(*xs))
        for delta in (padd(psc(numroot,32),psc(denroot,-31)),padd(psc(denroot,33),psc(numroot,-32))):
            values=[sum(c*corner[k] for k,c in delta.items()) for corner in corners]
            terms=[smt.mkTerm(Kind.MULT,smt.mkReal(str(a)),c) for a,c in zip(values,var) if a]
            smt.assertFormula(smt.mkTerm(Kind.GEQ,term(Kind.ADD,terms),zero))

    applied=[]
    if use_tests:
        assert placement=="above"
        for label,margins in geometric_tests(room):
            rows=coefficients(margins,corners)
            if rows is None:
                continue
            key=(label,())
            bank[key]=rows
            add(key)
            del bank[key],chosen[key]
            applied.append(label)

    def cache(ax,w):
        key=ax,w
        if key not in bank:
            bank[key]=coefficients(ax.build(w)[1],corners)
        return key

    def offer(val):
        point=tuple(val.values())
        if point in seen:
            return
        seen.add(point)
        for ax in axes:
            for w,_ in ax.hits(val,1):
                cache(ax,w)

    # Seed the discovery bank with earlier witnesses. Each added clause must
    # cut the current model, so ineffective witnesses never slow the solver.
    sources=[here/f"{placement}-12-refined.json"]
    if path:
        sources.append(here/f"{placement}-{den}-bary.json")
        sources += [here/f"{placement}-{den}-bary-{path[:i]}.json" for i in range(1,len(path))]
    for prev in sources:
        if not prev.exists():
            continue
        seed=json.loads(prev.read_text())["witnesses"]
        for ax in axes:
            for w in seed.get(ax.name,[]):
                cache(ax,tuple(map(tuple,w)))
    tick = time.process_time()
    for i in range(100):
        if time.process_time()-tick>cap:
            status="budget"
            break
        result=smt.checkSat()
        print(i,result,flush=True)
        if not result.isSat():
            status=str(result)
            break
        f=[Fr(str(smt.getValue(c).getRealValue())) for c in var]
        def choose():
            hits=[]
            denoms=math.lcm(*(a.denominator for a in f))
            vals=[int(a*denoms) for a in f]
            for key,rows in bank.items():
                if rows is None or key in chosen:
                    continue
                if all(sum(a*b for a,b in zip(row,vals))>0 for row in rows):
                    covered=sum(all(row[k]>0 for row in rows) for k in range(len(f)))
                    hits.append((-covered,len(rows),sum(abs(m) for _,m in key[1]),key[0].name,key[1],key))
            return min(hits)[-1] if hits else None
        hit=choose()
        if hit is None:
            joint={k:sum(v*corner[k] for v,corner in zip(f,corners))/den**2 for k in corners[0]}
            rx={x:sum(joint[x,y] for y in ys) for x in xs}
            ry={y:sum(joint[x,y] for x in xs) for y in ys}
            points=[rx|ry]+[rx|{y:joint[x,y]/rx[x] for y in ys} for x in xs]
            points += [{x:joint[x,y]/ry[y] for x in xs}|ry for y in ys]
            for val in points:
                offer(val)
                hit=choose()
                if hit:
                    break
        if hit is None:
            status="uncut relaxed model"
            break
        add(hit)
        print("add",hit[0].name,hit[1],flush=True)
    else:
        status="iteration limit"
    stem=f"{placement}-{den}-bary"+("-turns" if vertical_returns else "")+("-band" if resonance else "-geometric" if use_tests else "")+("-"+path if path else "")
    if status=="unsat":
        lines=["(set-logic QF_LRA)"]+[f"(declare-const {c} Real)" for c in var]
        lines += [f"(assert {a})" for a in smt.getAssertions()]+["(check-sat)"]
        text="\n".join(lines)+"\n"
        (here/f"{stem}.smt2").write_text(text)
        print("dual replay",check_smt2(text,timeout_s=15),flush=True)
    ws={ax.name:[w for a,w in chosen if a is ax] for ax in axes}
    (here/f"{stem}.json").write_text(json.dumps(dict(status=status,witnesses=ws,geometric_tests=applied),indent=2)+"\n")
    print(status,"cpu_s",round(time.process_time()-tick,2),flush=True)


if __name__=="__main__":
    place,den,cap,*path=sys.argv[1:]
    resource.setrlimit(resource.RLIMIT_CPU,(int(cap)+40,int(cap)+42))
    run(place,int(den),int(cap),next((p for p in path if p not in ("geometric","band","turns")),""),bool(set(path)&{"geometric","band"}),"band" in path,"turns" in path)
