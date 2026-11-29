**PROVED — the corner count improves to \(W\ge17\), but it does not reach 22.** A concrete 17-wall, 40-tile room survives the necessary charge conditions.

**PROVED — first correct the midpoint premise.** For this triangle, the unfolding’s half-turn fixes the A, B, and C lifts. B lifts have cone angle \(6\pi\), so legal paths avoid them. A has one regular lift \(O\). A hypothetical path between interior A points returns to \(O\); its **first-return segment** has a fixed midpoint distinct from \(O\). That midpoint must therefore be a regular C lift.

Thus every joining path requires a transparent C midpoint. The converse does not follow: a transparent C point need not support a joining path. Darkness consequently does **not** require every C preimage to be a corner. The clean-room charging argument cannot impose that condition on these rooms.

**PROVED — exact corner charges.** Measure angles in units \(u=\pi/8\). At a boundary tile vertex, let \(k\) be the number of incident triangles:

| Type | Corner charge \(8-\text{angle}/u\) | Non-corners |
|---|---:|---|
| A | \(8-k\) | \(k=8\) flat; \(k=16\) interior |
| B | \(8-3k\), \(1\le k\le5\) | None |
| C | \(4\) for \(k=1\); \(-4\) for \(k=3\) | \(k=2\) flat; \(k=4\) interior |

The corner charges sum to 16, by the exterior-angle theorem. Transparent C points contribute zero.

**PROVED — sixteen distinct mandatory B corners.** Each interior A star contains 16 triangles and eight B tips. If the two stars share a C tip, their four triangles there contain the straight segment between their centres, contradicting darkness. Consequently they share no edge.

If they share a B tip, their two triangle pairs cannot be adjacent in its fan: adjacency would give a shared BC edge. At least two intervening triangles are required because B spokes alternate BA and BC. That requires six B triangles, with angle \(18\pi/8>2\pi\), impossible. Hence the stars supply sixteen distinct B corners.

If \(W=16\), every corner is B. Writing \(F\) for the total triangle count, all B points are boundary corners and their incidences sum to \(F\). Turning gives
\[
16\cdot8-3F=16,
\]
or \(3F=112\), impossible. Therefore
\[
\boxed{W\ge17.}
\]

**PROVED — the exact surviving 17-wall charge profiles.** There are only two possibilities:

1. **Seventeen B corners:** turning gives \(F=40\). A incidences then force exactly two interior A points and one flat A point.
2. **Sixteen B corners and one A corner:** if that A corner has \(a\) triangles, turning gives \(F=40-a/3\). Meanwhile
   \[
   F=32+a+8f+16i,
   \]
   where \(f\) counts flat A points and \(i\) additional interior A points. Thus \(a+6f+12i=6\), forcing \(a=6,f=i=0,F=38\).

Sixteen B corners plus one C corner fails: a convex C gives nonintegral \(F\); a reflex C gives \(F=36\), incompatible with all A points having 8 or 16 triangles.

**CITED — the 38-tile possibility is already excluded from darkness** by the reviewed six-extra-tile enumeration. See [the review](<context>/illumination-generalization-2026-11-06/fable/directions-2026-11-09/d7-review/review.md). The 40-tile profile has eight extra tiles and survives that cited exclusion.

**PROVED — concrete 40-tile configuration.** Let \(K\) be the regular octagon centred at \(M=(0,0)\), with apothem 1 and side normals \(j\pi/4\). Put
\[
C_j=(\cos(j\pi/4),\sin(j\pi/4)),\qquad
B_j^\pm=\sec(\pi/8)(\cos(j\pi/4\pm\pi/8),\sin(j\pi/4\pm\pi/8)).
\]
Its 16 triangles are \((M,C_j,B_j^\pm)\).

Take the eight-triangle half-octagon
\[
H=\bigcup_{j=0}^{3}(M,C_j,B_j^\pm).
\]
Attach the full reflected octagon across \(x=1\), and another across \(y=1\). Their centres are
\[
S=(2,0),\qquad T=(0,2).
\]
Each attachment shares one full side with \(H\). The attached octagons are disjoint since their centre distance \(2\sqrt2\) exceeds their combined circumradii \(2\sec(\pi/8)\). The union is strictly simple and has a consistent reflection fold.

Its B fans are:
\[
12\text{ of size }2,\quad1\text{ of size }3,\quad
3\text{ of size }4,\quad1\text{ of size }1.
\]
Their charges total \(24-1-12+5=16\). Therefore \(W=17\).

Every C point is transparent: \(C_0=(1,0)\) and \(C_2=(0,1)\) are interior four-triangle points; the other sixteen C points are flat. \(M\) is flat, and \(S,T\) are interior.

**GUESSED — this pair is probably illuminated.** The construction establishes a geometric survivor of the charge argument, not a dark pair. It is a concrete eight-extra-tile case for a future test.

**PROVED — extension to other right triangles.** Write their angles as
\[
(1,b,N/2)\pi/N,\qquad N=2h\ge8,\quad b=h-1.
\]
The same star argument supplies \(2N\) distinct B corners. If \(W=2N\), all corners are B and all A points are regular, so \(F\) is divisible by \(N\). Turning requires
\[
N(2N-2)=bF.
\]
Hence \(h-1\mid2N-2=4h-2\), which requires \(h-1\mid2\), impossible for \(h\ge4\). Thus \(W\ge2N+1\): **25** for \((1,5,6)\pi/12\), and **21** for \((1,4,5)\pi/10\).

**PROVED — final bound for \((1,3,4)\pi/8\): \(W\ge17\). GUESSED — confidence: 97% in this bound and derivation; no 22-wall bound established.**