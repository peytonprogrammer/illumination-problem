from ortools.sat.python import cp_model
from pathlib import Path
import sys,itertools
rows=Path('pool.dat').read_text().splitlines()
n,b=map(int,rows[0].split());assert len(rows)==n+1
m=cp_model.CpModel()
variables=[m.new_bool_var('') for _ in range(n)]
# The complement is sparse. Partition conflicts into cliques before loading.
ind=[set() for _ in range(n)]
for i,row in enumerate(rows[1:]):
    conflicts=set(map(int,row.split()))
    for j in set(range(i))-conflicts:ind[i].add(j);ind[j].add(i)
for i in range(n):m.add_hint(variables[i],int(i<b))
# A packing is a clique in the compatibility graph. Use prefix conditionals.
for i in range(n):
    bad=[j for j in range(i) if j not in ind[i]]
    if bad:m.add(sum(variables[j] for j in bad)==0).only_enforce_if(variables[i])
m.maximize(sum(variables))
s=cp_model.CpSolver();s.parameters.max_time_in_seconds=float(sys.argv[1]);s.parameters.num_search_workers=4
class Save(cp_model.CpSolverSolutionCallback):
    def on_solution_callback(self):
        ids=[str(i) for i in range(n) if self.value(variables[i])]
        print('pack',len(ids),flush=True)
        Path('pool-choice.txt').write_text(' '.join(ids)+'\n')
        if len(ids)>=17:self.stop_search()
status=s.solve(m,Save());print(s.status_name(status),s.best_objective_bound,flush=True)
