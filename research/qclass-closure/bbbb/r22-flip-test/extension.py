"""Cut the 14-witness triangulation along the retained candidate triangles."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import gzip
from verify import replay, det
from seed import vertices

CORNERS={1,3,7,8,9,13,15,18,20}
def witness():
    with gzip.open(Path(__file__).with_name('fourteen-flips.txt.gz'),'rt') as f:
        return replay(map(int,f),mesh_snapshot=True)

class Cut:
    def __init__(self):
        self.start,self.twin,self.nxt,self.vec,self.faces,self.candidates=witness()
        self.face={h:i for i,t in enumerate(self.faces) for h in t}
        self.pairs=[{self.face[h],self.face[self.twin[h]]} for h,*_ in self.candidates]
    def regions(self,keep):
        unseen=set(range(len(self.faces))).difference(*(self.pairs[i] for i in keep))
        while unseen:
            root=unseen.pop();stack=[root];region={root}
            while stack:
                for h in self.faces[stack.pop()]:
                    j=self.face[self.twin[h]]
                    if j in unseen:
                        unseen.remove(j);stack.append(j);region.add(j)
            yield region
    def sectors(self,region):
        # Walk through incident triangles in the link of each vertex.
        active={h for i in region for h in self.faces[i]}
        succ=lambda h:self.twin[self.nxt[self.nxt[h]]]
        pred=lambda h:self.nxt[self.twin[h]]
        roots=sorted(h for h in active if pred(h) not in active)
        for h in roots+sorted(active):
            if h not in active:continue
            run=[];k=h
            while k in active:
                active.remove(k);run.append(k);k=succ(k)
            yield run,k==h
    def region_info(self,region):
        return [(self.start[sec[0]],len(sec),cyc) for sec,cyc in self.sectors(region)]
if __name__=='__main__':
    mesh=Cut()
    for region in mesh.regions(range(14)):
        print(len(region),mesh.region_info(region))
