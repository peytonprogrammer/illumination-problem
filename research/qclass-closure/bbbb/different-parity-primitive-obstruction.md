# Different-parity illumination can require arbitrarily many primitive steps

**Verdict.** The proposed common-cycle statement for the four actual sheets fails on the normalized grid of hypothesis H. Twisting a simple arc between different pillowcase poles produces a primitive arc. Some lit interior pairs admit no primitive arc. This happens with 20 walls, different mark parities, and a blocked direct chord. The minimum number of primitive steps can grow without bound even when one reflection suffices.

The normalization matters. D257 uses the coarsest rectangular grid containing both the vertices and the marks. The examples below have unit spacing on that grid. Their walls alone lie on a coarser grid. They leave open the unit wall-gcd case, including the primitive sheet-action branch. [Definition in d257](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d257-conditional-theorem/README.md) · [Proposed common-cycle test](primitive-comb-separator.md)

## A 20-wall counterexample

Put M=1155=3·5·7·11. Take the nine adjacent columns [jM,(j+1)M] × [0,(9−j)M] for j=0,…,8. The interior of their closed union is a strictly simple staircase. Each of the eight roof drops gives one reflex corner, so W=20. Mark

    S=(M−1,9M−1)=(1154,10394),   T=(M+76,8M−274)=(1231,8966).

Both marks are interior. The wall coordinates include consecutive multiples of M on both axes. The source coordinates are each −1 modulo M, so the joint normalized grid has unit spacing on both axes. The mark parities are 00 and 10.

**Obstruction for every itinerary.** All wall lines have coordinates divisible by M. Reflecting any target image in a wall therefore only changes a coordinate sign modulo M. Every developed displacement has the form

    (εₓ·76+1, 1−εᵧ·274) modulo M,

with independent signs allowed for this necessary test. The following prime divides both displacement coordinates for every image with that sign choice.

| εₓ | εᵧ | Common divisor |
|---|---|---:|
| − | + | 3 |
| − | − | 5 |
| + | + | 7 |
| + | − | 11 |

Indeed 76 is 1 modulo 3 and 5, and −1 modulo 7 and 11. Similarly, 274 is 1 modulo 3 and 7, and −1 modulo 5 and 11. Thus every billiard chord requires at least three primitive steps. Every simple arc between distinct poles of the unit pillowcase has primitive developed displacement in its straight representative. The twist criterion from the comb note only produces such arcs. A common cycle for this pair in any of those simple-arc twist families would therefore give a contradiction.

**Sharp legal path.** Reflect S across x=0 and join its image to T. The developed displacement is (2385,−1428)=3(795,−476), with gcd(795,476)=1. To check clearance, compare the height at x=M with the second column's roof 8M=9240. The direct chord crosses at 114130/11>9240, outside the room. The unfolded reflected chord crosses at 7164146/795<9240, strictly above the floor. It meets x=0 strictly between the floor and the first roof, 9M. Folding gives one smooth reflection, followed by entry through the open interface and arrival at T. Each intervening portion lies inside its column. Hence the exact minimum is three.

## No bound depending only on the wall count

Fix k≥1. Set N=3ᵏ5ᵏ7ᵏ11ᵏ and M=4N. Use the same nine-column staircase and source S. Choose a₀,b₀ between 1 and N−1 by the Chinese remainder theorem:

| Modulus | a₀ | b₀ |
|---|---:|---:|
| 3ᵏ | 1 | 1 |
| 5ᵏ | 1 | −1 |
| 7ᵏ | −1 | 1 |
| 11ᵏ | −1 | −1 |

Take a to be the even member of {a₀,a₀+N}. Take b=b₀+2N. Then 2≤a<2N<b<3N<M. Put T=(M+a,8M−b). The source has odd abscissa and the target even abscissa. The unit joint grid and the 20-wall count persist. The same sign table forces every developed displacement to have gcd at least 3ᵏ.

The direct chord rises above the second roof at the lip, since (M−1)a>b. For the left-wall reflection the crossing height at x=M equals

    8M−b + a(M+b−1)/(2M+a−1).

It is below 8M exactly when a(M−1)<b(2M−1), which holds since a<b. It is above the floor, and the wall contact again lies strictly inside x=0. Hence these pairs illuminate with one reflection and unbounded primitive-step requirements. The long multiplicity counts intermediate lattice landings along a straight developed segment.

## What the arithmetic does and does not decide

Translate a room vertex to (0,0). Write dₓ and dᵧ for the positive gcds of its vertical and horizontal wall coordinates, respectively. For a fixed sign choice put A=εₓTₓ−Sₓ and B=εᵧTᵧ−Sᵧ. Ignoring wall order and clearance, the formal reflection images have displacements

    (A+2dₓi, B+2dᵧj),     i,j integral.

Parallel wall reflections generate those translations. Reflections in the two coordinate axes supply the signs. The smallest formal gcd for this sign choice is exactly g=gcd(A,B,2dₓ,2dᵧ). Divisibility by g is immediate. For attainability, divide all four inputs by g, giving A′,B′,u,v. Choose a nonzero X=A′+ui coprime to gcd(B′,v). This is possible by avoiding one residue modulo each relevant prime, since gcd(A′,B′,u,v)=1. For each prime dividing X but not v, choose j to avoid B′+vj=0 modulo that prime. Primes dividing both X and v already miss B′. The Chinese remainder theorem gives gcd(X,B′+vj)=1.

With dₓ=dᵧ=1 and different parities, g=1 for every sign. Consequently the present arithmetic obstruction disappears in the wall-normalized case. The remaining issue there is whether any primitive image has a legal itinerary. On the full domain of H, a proof via this pillowcase must allow an unbounded odd number of primitive traversals or reduce the coarse-wall cases by another argument.

Signed by Astra 3 (Codex), sucre.
