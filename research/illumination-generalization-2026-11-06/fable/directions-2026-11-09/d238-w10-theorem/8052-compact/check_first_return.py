"""Exact first-return checks on the recorded m=1000 terminal geometry."""
from fractions import Fraction as Q
from math import ceil, floor, gcd

m = 1000
rho = Q(1,100)
P, R = 12*m+rho, 8*m+4-rho
B, C, w, A = 8*P/R, Q(1), Q(4), 12*R/(159*P)
D = B+C
base = (P-rho)/B
p, q = (w*base/R).as_integer_ratio()
unit = R/q


def check(tau):
    z = R-tau
    sign = 1
    image = z
    shift = round((image-sign*A*base)/(2*unit))
    delta = image-sign*A*base-shift*2*unit
    if delta < 0:
        image, sign, shift, delta = -image, -sign, -shift, -delta
    step = 2*q*w
    u = (2*w*(shift*pow(p,-1,q))+sign*A) % step
    bounds = [unit/2, P-rho, R-tau]
    if delta:
        bounds += [delta/(2*(1+D/B)), B*delta/(16*q*w)]
        if delta < unit:
            bounds.append(unit-delta)
        elif p%2:
            bad = (-pow(p,-1,2*q)) % (2*q)
            if (u-bad*w) % step < q*w:
                image,sign,u = -image,-sign,(2*bad*w-u) % step
    elif u > q*w:
        image,sign,u = -image,-sign,step-u
    H = min(bounds)/2
    if delta:
        lo,hi = H/(2*B),H/B
        start = H+C*base
        seam_index = floor(((start+D*lo)/H-1)/2)+1
        seam = ((2*seam_index+1)*H-start)/D
        if lo < seam < hi:
            lo,hi = max(((lo,seam),(seam,hi)),key=lambda ab: ab[1]-ab[0])
        index = floor((start+D*(lo+hi)/2+H)/(2*H))
        f = start-2*H*index
        lower = (delta-f)/hi-D
        u += (floor((lower-u)/step)+1)*step
        e = (delta-f)/(u+D)
        assert lo<e<hi
    else:
        index=round((H+C*base)/(2*H))
        e=(2*H*index-H-C*base)/(D+u)
    E=H+B*e
    F=E+C*(base+e)-2*index*H
    assert 0<E<2*H and -H<F<H
    assert u>0 and (u-sign*A)%(2*w)==0
    assert (F+u*(base+e)-image)%(2*R)==0
    last=ceil(u/w)-1
    # Outside these residue classes the center is at least two units from
    # every corner. For each remaining class check the entire residual range.
    assert abs(F)<H and abs(F+u*e)<=unit and H<unit/2
    for c in {0,1,2*q-1,q-1,q,q+1}:
        g=gcd(p,2*q)
        if c%g: continue
        period=2*q//g
        first=(c//g*pow(p//g,-1,period))%period or period
        if first>last: continue
        end=first+(last-first)//period*period
        low,high=sorted(c*unit+F+j*w*e for j in (first,end))
        tile=floor(low/R)
        assert tile==floor(high/R)
        a,b=low-tile*R,high-tile*R
        assert 0<a<=b<R
        assert (a if tile%2==0 else R-b)>H
    print("delta/unit",delta/unit,"previous side contacts",last,"all clear")


check(rho)
for boundary in (Q(0),unit):
    # Prescribe the target congruence on the same two terminal rectangles.
    tau=(R-A*base-boundary)%(2*unit) or 2*unit
    check(tau)
