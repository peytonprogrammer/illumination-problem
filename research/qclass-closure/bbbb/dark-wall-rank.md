# Wall lengths in a dark family

**Prediction before the hand test.** A 20-wall dark family permits at most five independent lengths on each axis before normalization. R22 should satisfy this bound at its lattice shape. Stop using the bound as a wall-count criterion if 20 and 22 give the same threshold.

**Payoff.** A bound on each axis can prove lighting with arbitrary fixed heights. A pairing between the two axes could also constrain a hypothetical family of lattice counterexamples.

**Closest prior work.** Lemma D excludes an open family in the full word. D89 bounds rank for a selected unbounded sequence. D115 splits its physical deformation space into horizontal and vertical parts and produces a deformation on at least one axis. Wright bounds the span of parallel cylinder cores. Here the curves come directly from boundary edges, and the two physical deformation spaces pair through polygon area. [Lemma D](projected-dark-interior.md) · [D89](dark-locus.md) · [D115](accumulation.md) · [Wright, Theorem 1.10](https://arxiv.org/pdf/1302.4108)

## A pointwise test

The following deduction is for review. Write g=(W−2)/2 for the genus of the orientation double X, and assume g≥2. Let M be the unmarked orbit closure of X, F its real field of definition, and k its rank. Write h and v for the vectors of horizontal and vertical wall lengths.

If the physical room has any distinct dark interior pair, then

    dim_F span{h_i} ≤ k,     dim_F span{v_i} ≤ k,     k ≤ ceil(g/2).

1. **High rank would light the pair.** Suppose k≥g/2+1. The surface X has dense orbit in its own M. If X translation-covered a smaller genus h', the argument of Apisa and Wright's Lemma 2.1 gives k≤h'≤(g+1)/2. Thus X is primitive and its minimal quadratic quotient is the physical mirror double X/J, as in Lemma D. The high-rank classification gives a full Abelian component or a full holonomy-double locus. For g>2 the room locus has dimension 2g, below the Abelian component dimension 3g−2. For g=2 the full component H(2) is itself the full room-double locus. In the holonomy-double case its involution equals J at X. A second involution negating the differential would give a nonidentity translation automorphism by composition. Its cyclic quotient has smaller genus. Hence the quadratic component is the physical sphere stratum with g−1 simple zeros and g+3 simple poles. The periodic-point result used in Lemma D then puts regular periodic points among the J-fixed corners. Two distinct interior marks have distinct images on X/J and their lifts lie off the corners. Finite blocking contradicts Apisa and Wright's Theorem 3.6, exactly as in Lemma D. This uses the actual orbit closure at X. It needs neither an area cutoff nor a dark deformation of the marks. [High-rank classification, Theorem 1.1 and proof of Lemma 2.1](https://public.websites.umich.edu/alexmw/highrank.pdf) · [Periodic points and finite blocking, Theorems 1.4 and 3.6](https://arxiv.org/pdf/1708.03411)
2. **Identify the two isotropic spaces.** In the doubled-edge period basis take g horizontal and g vertical edges from the first W−2 edges. Distinct vertical edges have disjoint endpoints and interiors on the mirror seam. Their full preimages under X→X/J are disjoint closed curves. The g classes are independent by the edge-period basis. Thus their span is Lagrangian in homology. Its annihilator H in real cohomology is also Lagrangian, by Poincaré duality. H consists of classes with all vertical edge periods zero. Interchanging the axes gives the complementary Lagrangian V. Both spaces have rational equations. [Billiard period coordinates, sections 3.1 and 3.3](https://arxiv.org/pdf/1212.1660)
3. **Bound the wall coordinates.** Let U be the real absolute tangent of a local period branch of M at X. This symplectic space has dimension 2k and equations over F. The real part of the differential belongs to U∩H and the imaginary part belongs to U∩V. Here homogeneity and real coefficients put both parts in U. Isotropy bounds each intersection dimension by k. Each intersection admits a basis over F. Its period vectors therefore have coordinates spanning at most k dimensions over F. The final wall on each axis follows by signed closure, so the bound includes every wall. [Absolute symplecticity, section 3.2](https://public.websites.umich.edu/alexmw/highrank.pdf) · [Field of definition, Theorem 1.1](https://arxiv.org/pdf/1210.4806)

At W=20 the full chart has nine independent lengths per axis. A dark room permits at most five per axis over F. In particular, six lengths on one axis linearly independent over the real algebraic numbers certify illumination of every interior pair, for arbitrary lengths on the other axis. If the other axis has commensurable wall lengths, six lengths independent over the rationals suffice. Indeed, the cylinder circumferences on the commensurable axis are twice run lengths. Their ratios are rational, so Wright's Theorem 1.9 gives F=ℚ. [Cylinder field theorem](https://arxiv.org/pdf/1302.4108)

**Dimension consequence, conditional on the marked finite-flat theorem for the finite collection.** Each axis vector of a dark room lies in a real subspace of dimension at most five defined over the real algebraic numbers. These subspaces form a countable collection. A relatively open part of a flat cannot lie in a countable union of its proper subspaces. Apply this to the projection onto each axis of each dark piece from the finite-flat theorem. Each projected span thus has dimension at most five before normalization. Fixing one positive linear scale per axis reduces the bound to four per axis, hence eight in the 16-dimensional normalized chart. For this argument use the unnormalized physical cone first. Each piece can be enlarged to its enclosing product of two linear subspaces before slicing. [Finite-flat projection](projected-dark-interior.md)

## What the area detects in a lattice family

Assume the hypotheses and conclusions of D89 and D115 for a hypothetical sequence of primitive lattice counterexamples with unbounded area. They give a smooth physical dark branch, with labeled marks and locally injective projection to the wall periods. Before normalization its wall tangent E has real dimension 2k. It splits as E_x ⊕ E_y. In edge-period coordinates the first part embeds in U∩H. After removing the imaginary factor, the second embeds in U∩V. The preceding bounds and the sum 2k force both dimensions to equal k. Their images are complementary Lagrangians in U. The symplectic pairing between them is therefore nondegenerate. [D89 hypotheses](dark-locus.md) · [D115 physical branch](accumulation.md)

This pairing has a formula in the original polygon. Take counterclockwise vertices, with the starting vertex fixed at the origin. For horizontal coordinate data u and vertical coordinate data v put

    B(u,v) = (1/2) Σ_i (u_i v_{i+1} − u_{i+1} v_i).

The indices are cyclic. At the original vertex coordinates (x,y), B(x,y) is the positive polygon area. The unfolding has four copies. Its cohomological area pairing is therefore 4B(x,y). Varying both vertex coordinates within the open physical chart and comparing mixed coefficients gives the same identity for tangent vectors.

Axis stretches give x∈E_x and y∈E_y. Remove them by taking E_x'={u∈E_x : B(u,y)=0} and E_y'={v∈E_y : B(x,v)=0}. Since B(x,y)>0, the restricted pairing E_x' × E_y' stays nondegenerate. Both spaces have dimension k−1. For each nonzero u in E_x', some v in E_y' satisfies B(u,v)≠0. The product branch then includes dark configurations at (x+t u,y+s v) for all sufficiently small s,t, with their associated marks. Their exact area is

    A(t,s) = A(0,0) + ts B(u,v).

At a rational seed in D115, both vectors can be chosen rational, since the branch and pairing have rational equations. Thus a proposed full D115 family whose allowed vertical motions all have zero mixed area with one nonzero area-preserving horizontal motion fails this necessary test. A chosen pair of motions with zero mixed area alone proves nothing when other vertical motions remain available.

## A test on a two-run connection

Take a small product rectangle on this branch where a prescribed vertical monotone chain uses two runs with positive open overlap. Let P₁(t),P₂(t) be twice their widths. Let d₁(s),d₂(s) be the positive vertical travels, including the moving endpoints. D115 splits the marked coordinates as well, so these functions depend only on the indicated parameter. Its placement formula gives a dense set of crossing positions whenever d₁(s)P₂(t)/(d₂(s)P₁(t)) is irrational. Density gives a crossing inside the overlap and lights the pair. [D115 placement criterion](accumulation.md)

Throughout a dark rectangle this positive continuous ratio must therefore take only rational values. A connected subset of the rationals is a singleton. Varying each parameter separately forces both P₂/P₁ and d₁/d₂ to be constant. Their product must be rational. Either ratio changing along its own axis suffices to exclude the branch. This supplies a geometric test independent of the scale chosen for either axis. Applying it requires a genuine two-run chain with moving marks throughout an open rectangle.

## Named control and decision

For R22, g=10 and ceil(g/2)=5. Its integer lengths span one rational dimension on each axis. The pure stretch family has area A(λ,μ)=λμ A(1,1), as the formula requires. Its actual square-tiled surface has rank one, so this orbit contributes zero shape motions after removing the two stretches. This test leaves open whether a larger dark family passes through the same room.

**Stop result.** The thresholds at 20 and 22 coincide. Every lattice room passes the length restriction. The area pairing supplies a different test for an unbounded family. At 10 walls, g=4. D89 requires k≥2, and the upper bound gives k≤2. A hypothetical unbounded family there must therefore have exactly one horizontal and one vertical shape direction after removing stretches. Their mixed area must be nonzero. The next geometric question is whether the lighting constraints of a ten-wall word permit such a pair. Even ruling it out would still leave bounded-area lattice exceptions.
