Advances: L1, complexity of verifying a lighting witness.

## A verifier for binary wall coordinates

Given the room, distinct interior lattice marks S and T, and a primitive signed direction (p,q), target reachability takes deterministic polynomial time. The input size counts bits. Walls are maximal segments, and every physical corner stops a ray.

Eppstein's algorithm computes the fate of an integer ray among reflective or absorbing segments. It stops at a segment endpoint, absorption, or recurrence of the launch state. Its runtime is polynomial in the segment count and coordinate and direction bit lengths. The following detector adapts that theorem to an interior point target. [Eppstein, *Reflections in an Octagonal Mirror Maze*, Theorem 7](https://par.nsf.gov/servlets/purl/10431730)

For q nonzero, center a horizontal absorbing segment of half-length 1/(2|q|) at T. Orthogonal reflections preserve the integral lattice. Every reflected supporting line contains a lattice point and has direction (±p,±q). At any integer ordinate its abscissa therefore belongs to (1/|q|)ℤ. The detector's only possible hit is T. The segment lies inside the room because T is an interior lattice point and every wall has integer supporting coordinate. Uniform scaling by 2|q| restores integer endpoints and adds only O(log(2+|q|)) bits per coordinate. For a horizontal launch, exchange the axes. Accept exactly when the detector absorbs the ray. A repeated launch state cannot produce a new hit later.

For example, in [0,2] × [0,3], launch (4K,1) from (1,1) toward the detector at (1,2), for K a positive integer. The unfolded abscissa at height 2 is 1+4K. The ray hits 2K vertical walls before arriving. The detector and direction together use O(log(2+K)) bits. This checks the construction for a supplied long path. The vertical chord also lights this pair.

## What would put lighting in NP

Every legal S-to-T ray has an integer primitive direction because the unfolded endpoints have integer coordinates. Thus a polynomial bit bound on **some** successful direction per lit input suffices. The finite marked-orbit argument bounds the bit length by an exponential function of the number of unit squares. It gives no polynomial bound even for the explicit-cell encoding. [Existing orbit bound](decide-path-bound.md)

One can isolate which part of a shear word costs bits. Let A be room area and r its reflex count. Use the four-copy marked unfolding with 4A squares. In any integral basis, cut horizontal cylinders at the leaves containing forbidden corners or marked lifts. There are at most 4r+12 resulting cylinders. Each lower boundary contains an outgoing rightward germ at a distinguished point. Each germ borders only one cylinder above. The r+4 convex points contribute one germ each, the r reflex points contribute three each, and the two marks contribute eight. Finite square tiling makes horizontal leaves periodic or terminating at distinguished points.

Each circumference is an integer at most 4A. Their least common multiple P is at most (4A)^(4r+12). A horizontal shear of size P fixes the decorated state up to translation isomorphism. Indeed, on each cylinder it twists through P times the cylinder height, an integer multiple of its circumference. It fixes both boundary circles pointwise, so the cylinder maps glue and preserve the decorations. The vertical version follows by exchanging axes.

Suppose a word of b alternating powers of horizontal and vertical unit shears reaches a state with a horizontal witness. Reduce each exponent modulo the period at its **starting** state. This preserves the marked state after that run, so induction preserves the final horizontal witness. Pulling back its direction costs O(1+b(4r+12)log(4A)) bits: one shear of exponent e increases the vector 1-norm by at most 1+|e|. The room description bounds both r and log(4A) polynomially, even with binary coordinates.

**Open step.** Bound the minimum number b of alternating runs to any successful state by a polynomial in the room-and-marks input length. Conversely, the Euclidean algorithm takes any polynomial-bit successful direction to horizontal in polynomially many runs. This reformulates the size question for direction certificates. Other kinds of NP certificate remain possible. The calculation gives no general lighting theorem or hardness reduction.
