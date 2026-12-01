"""CEGAR on the convex hull of products of two truncated gap simplices."""
from fractions import Fraction as Fr
import itertools
import json
from pathlib import Path
import resource
import sys
import time

import z3
from run import setup, here
from gen import TerminalReturn, check_smt2, pmul, relaxed_lra, to_frac


def run(placement, denom, cap, fallback):
    room, reverse, region = setup(placement, denom)
    xs, ys = room.xs, room.ys
    # Actual products satisfy all these inequalities. On the compact core these
    # are the products of its nonnegative barycentric coordinates up to scale.
    region += [('>=', pmul(a, b)) for _, a in region[:len(xs)] for _, b in region[len(xs):]]
    axes = [room.axis("v"), room.axis("h")] + [
        TerminalReturn(r, n) for n in (1, 2) for r in (room, reverse)]
    ws = {ax: [] for ax in axes}
    prefix = here / f"{placement}-{denom}"
    initial = prefix.with_suffix(".json")
    if initial.exists():
        seed = json.loads(initial.read_text())["witnesses"]
        for ax in axes:
            ws[ax] = [tuple(map(tuple, w)) for w in seed.get(ax.name, [])]
    bank = {}
    seen = set()
    start = time.process_time()

    def save(status):
        print(status, "cpu_s", round(time.process_time()-start, 2), flush=True)
        (here / f"{placement}-{denom}-refined.json").write_text(json.dumps({
            "status": status, "witnesses": {a.name: w for a, w in ws.items()}
        }, indent=2)+"\n")

    def add_point(val):
        key = tuple(val[v] for v in xs+ys)
        if key in seen:
            return
        seen.add(key)
        for ax in axes:
            for w, _ in ax.hits(val, 1):
                if (ax, w) not in bank:
                    bank[ax, w] = ax.build(w)[1]

    def clears(margins, joint):
        return all(sum(c*joint[k] for k, c in p.items()) > 0 for p in margins)

    for step in range(120):
        if time.process_time()-start > cap:
            return save("budget")
        text = relaxed_lra(room, region, ws)
        sol = z3.SolverFor("QF_LRA")
        sol.set(timeout=8000)
        sol.from_string(text)
        result = sol.check()
        print("iteration", step, result, "witnesses", sum(map(len, ws.values())), flush=True)
        if result == z3.unsat:
            both = check_smt2(text, timeout_s=20)
            if both == ('unsat','unsat'):
                (here / f"{placement}-{denom}-refined.smt2").write_text(text)
                return save("unsat-lra")
            return save(str(both))
        if result != z3.sat:
            return save(sol.reason_unknown())
        model = sol.model()
        joint = {(x,y):to_frac(model.eval(z3.Real('p_%s_%s'%(x,y)))) for x in xs for y in ys}
        tot=sum(joint.values())
        rx={x:sum(joint[x,y] for y in ys)/tot for x in xs}
        ry={y:sum(joint[x,y] for x in xs)/tot for y in ys}
        def choice():
            options = [(a,w) for (a,w), marg in bank.items() if clears(marg,joint)]
            return min(options,key=lambda z:(sum(abs(m) for _,m in z[1])+len(z[1]),len(z[1]),z[0].name,str(z[1]))) if options else None
        best=choice()
        if best is None:
            add_point(rx|ry)
            best=choice()
        if best is None:
            # Conditional marginals refine the same solver countermodel.
            points = [rx|{y:joint[x,y]/(rx[x]*tot) for y in ys} for x in xs]
            points += [{x:joint[x,y]/(ry[y]*tot) for x in xs}|ry for y in ys]
            for val in points:
                add_point(val)
                best=choice()
                if best is not None:
                    break
        if best is None:
            if fallback:
                return save("relaxed model unresolved")
            return save("no bank witness")
        a,w=best
        assert w not in ws[a]
        ws[a].append(w)
        print("add",a.name,w,flush=True)
    save("iteration limit")


if __name__ == '__main__':
    placement, den, cpu = sys.argv[1:]
    resource.setrlimit(resource.RLIMIT_CPU,(int(cpu)+10,int(cpu)+12))
    run(placement, int(den),int(cpu),True)
