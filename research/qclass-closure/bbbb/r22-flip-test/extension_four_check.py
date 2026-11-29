"""Recheck the seven unresolved four-exchange regions using the compiled enumerator."""
from itertools import combinations
from pathlib import Path
import subprocess,sys
import extension_orbits as o
from extension import Cut, det
SETS=[(0,2,5,8),(0,5,7,8),(0,6,7,8),(0,6,7,12),(0,7,8,12),(4,6,7,12),(4,7,8,12)]
mesh=Cut()
for rem in SETS:
    reg=max(mesh.regions(set(range(14))-set(rem)),key=len)
    excess=sum(det(mesh.vec[a],mesh.vec[b])-1 for a,b,c in (mesh.faces[i] for i in reg))
    prime=next(p for p in (3,5,7,11,13,17) if p>excess+2)
    if len(sys.argv)>3:
        if rem not in ((0,2,5,8),(0,6,7,8),(4,7,8,12)):continue
        prime=int(sys.argv[3])
    o.P=prime
    initial=' '.join(map(str,o.initial(mesh,reg)))
    output=subprocess.check_output([sys.argv[1],str(prime),sys.argv[2]],input=initial,text=True).strip()
    print(rem,len(reg),excess,prime,output,flush=True)
