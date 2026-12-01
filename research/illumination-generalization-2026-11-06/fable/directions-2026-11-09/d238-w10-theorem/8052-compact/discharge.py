"""Replay a pooled list of fixed paths on a closed simplex or either bisected half."""
import json
import sys
import resource
import time
from barycentric import chart_vertices, coefficients, setup, TerminalReturn, here
from gen import check_smt2


def discharge(place,den,path,timeout,manifest=None):
    room,rev,_=setup(place,den)
    vx,vy=chart_vertices(room.xs,room.ys,den,path)
    corners=[{(x,y):u[x]*v[y] for x in room.xs for y in room.ys} for u in vx for v in vy]
    axes=[room.axis('v'),room.axis('h')]+[TerminalReturn(r,n) for r in (room,rev) for n in (1,2)]
    if place=='above':
        axes += [TerminalReturn(r,n,'v') for r in (room,rev) for n in (1,2)]
    # Deduplicate without discarding a clause unless a stronger one implies it.
    clauses={}
    for file in ([manifest] if manifest else sorted(here.glob(f'{place}-*.json'))):
        manifests=json.loads(file.read_text())['witnesses']
        for ax in axes:
            for raw in manifests.get(ax.name,[]):
                w=tuple(map(tuple,raw))
                key=ax.name,w
                if key in clauses:
                    continue
                rows=coefficients(ax.build(w)[1],corners)
                if rows is not None:
                    clauses[key]=[r for r in rows if not any(t!=r and all(a<=b for a,b in zip(t,r)) for t in rows)]
    def digit(c):
        return str(c) if c>=0 else f"(- {-c})"
    def rowstr(row):
        terms=[f"(* {digit(a)} c{i})" for i,a in enumerate(row) if a]
        expr=terms[0] if len(terms)==1 else "(+ "+" ".join(terms)+")"
        return f"(<= {expr} 0)"
    n=len(corners)
    lines=["(set-logic QF_LRA)"]+[f"(declare-const c{i} Real)\n(assert (>= c{i} 0))" for i in range(n)]
    lines.append("(assert (= (+ "+" ".join(f"c{i}" for i in range(n))+") 1))")
    for key,rows in sorted(clauses.items(),key=lambda e:len(e[1])):
        expr='false' if not rows else rowstr(rows[0]) if len(rows)==1 else "(or "+" ".join(map(rowstr,rows))+")"
        lines.append(f"(assert {expr})")
    text="\n".join(lines)+"\n(check-sat)\n"
    start=time.process_time()
    status=check_smt2(text,timeout_s=timeout)
    print(place,den,path,len(clauses),status,"cpu_s",round(time.process_time()-start,2),flush=True)
    if not manifest and 'unsat' in status:
        out=here/f"{place}-{den}-pool-{path or 'root'}"
        out.with_suffix('.smt2').write_text(text)
        out.with_suffix('.json').write_text(json.dumps({"status":status,"witnesses":{a.name:[w for ax,w in clauses if ax==a.name] for a in axes}},indent=2)+"\n")
    return status


if __name__=='__main__':
    place,den,path,seconds=sys.argv[1:]
    resource.setrlimit(resource.RLIMIT_CPU,(2*int(seconds)+12,2*int(seconds)+14))
    discharge(place,int(den),'' if path=='root' else path,int(seconds))
