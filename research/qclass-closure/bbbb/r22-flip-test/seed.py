"""Build a straight triangulation on the two copies, joined at the walls."""
vertices = [
    (-1,-1),(0,-1),(0,-2),(1,-2),(1,-3),(2,-3),(2,-1),(1,-1),
    (1,1),(3,1),(3,0),(5,0),(5,1),(4,1),(4,2),(3,2),(3,3),
    (1,3),(1,2),(0,2),(0,1),(-1,1),(0,0),(2,2),
]

def area(i, j, k):
    a, b, c = [vertices[t] for t in (i, j, k)]
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])

def sides(t):
    return list(zip(t, t[1:] + t[:1]))

def contains(t, p):
    return all(area(i,j,p) >= 0 for i,j in sides(t))

def seed():
    ring = list(range(22))
    triangles = []
    while len(ring) > 3:
        for n,v in enumerate(ring):
            t = [ring[n-1],v,ring[(n+1)%len(ring)]]
            if area(*t)>0 and not any(contains(t,p) for p in ring if p not in t):
                triangles.append(t)
                ring.remove(v)
                break
        else:
            raise ValueError(ring)
    triangles.append(ring)
    for p in (22,23):
        parts=[]
        for t in triangles:
            if contains(t,p):
                parts.extend([i,j,p] for i,j in sides(t) if area(i,j,p)>0)
            else:
                parts.append(t)
        triangles=parts
    assert len(triangles)==24 and sum(area(*t) for t in triangles)==30
    records=[]
    interior={}
    boundary={}
    twins={}
    for sheet in range(2):
        for t in triangles:
            for i,j in sides(t if not sheet else t[::-1]):
                h=len(records)
                dx=vertices[j][0]-vertices[i][0]
                dy=vertices[j][1]-vertices[i][1]
                records.append((i+2*sheet if i>=22 else i, -dx if sheet else dx, dy))
                wall=i<22 and j<22 and ((i-j)%22 in (1,21))
                pool,key=(boundary,(min(i,j),max(i,j))) if wall else (interior,(sheet,min(i,j),max(i,j)))
                if key in pool:
                    opp=pool.pop(key)
                    twins[h]=opp
                    twins[opp]=h
                else:
                    pool[key]=h
    assert not interior and not boundary
    return [(*r,twins[h]) for h,r in enumerate(records)]

if __name__=='__main__':
    for r in seed():
        print(*r)
