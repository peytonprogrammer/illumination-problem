Advances: L1, same-class pinned endpoints. An infinite family of boundary-fixing twists preserves the two ends of a growing unit strip. Products of these twists also fail the visible-set orbit test.

### The orbit test

On the room double Q, fix a parity and a finite group of permutations of its regular lifts induced by pure affine returns. Let C be a set whose distinct lifts are pairwise visible. Write b for the number of regular lifts of this parity outside C. If each endpoint lift has orbit size greater than 2b, a single return puts both in C. Indeed, under a uniform group element, each lift is uniform on its own orbit. The probability that either misses C is at most the sum of the two individual miss probabilities, which is strictly below one. The inverse return transports the chord. This argument uses no independence assumption.

### Two pinned marks in opposite ends

Let L be a positive even integer. Use the closed room with floor y = 0 and the following roof. This varies the separating neck in the stepped-roof construction and omits its last two columns. [Earlier pinned-pair construction](l1-affine-transfer-obstruction.md)

| Horizontal interval | Roof height |
|---|---:|
| [0,1] | 2 |
| [1,2] | 4 |
| [2,4] | 3 |
| [4,4+L] | 1 |
| [4+L,6+L] | 4 |
| [6+L,8+L] | 3 |
| [8+L,9+L] | 2 |

Each roof change gives one reflex. The room is strictly simple, has 16 walls and area L + 28, and uses the normalized unit grid. The interior marks S = (2,2) and T = (6+L,2) lie at intersections of supporting lines. They have even-even parity. Their direct segment passes above the neck.

Take C to consist of all even-even lifts with 4 < x < 4+L. They are smooth floor points, joined along the corner-free floor seam on Q. In particular, their mutual visibility uses the room-double convention for smooth wall lifts. There are L/2 − 1 such points. In the left end, the even abscissas 0, 2, 4 contribute 0, 3, 2 regular lifts. In the right end, 4+L, 6+L, 8+L contribute 2, 3, 1. These counts include the mouths and count an interior position twice. Thus b = 11 and the sufficient orbit threshold is strictly greater than 22.

### A width bound for every crossing cylinder

Choose a primitive integer direction u = (p,q) with p nonzero. Measure longitudinal travel in primitive steps, so a straight segment of displacement tu has longitudinal length t. Use det(u,·) as the transverse coordinate. Together these coordinates preserve area: complete u to an integral basis of determinant one. In a maximal open cylinder write c for its longitudinal circumference and H for its transverse height. Its area is cH. The two boundary saddle connections have lattice vertices in development, so H is a positive integer. A lattice lift inside has integral transverse distance from a chosen rim. All convex corners count as forbidden sites in this cylinder decomposition.

A regular leaf entering the open longitudinal range of the neck must go from one mouth to the other. The two long sides can reverse only its vertical velocity. A boundary-parallel leaf along a long side also travels the full length if it belongs to an open cylinder. The projected closed leaf must return across the same separating neck. The two traversals cost at least 2L/|p| primitive steps. Since Q has area 2(L+28), every crossing cylinder satisfies

    c ≥ 2L/|p|,     H ≤ |p|(1 + 28/L).

The same proof applies to any separating horizontal rectangle of length L and width w with openings only at its two ends. If the rest of the room has area A, the bound becomes H ≤ |p|(w + A/L).

For |p| = 1 and L > 28, every crossing cylinder has H = 1. It has no lattice lifts at interior levels. A boundary-fixing multitwist fixes every point on a rim. In a cylinder confined to an end it moves points along their own leaves, still in that end. Vertical twists also preserve ends, since their leaves have constant physical x. Consequently all pure, rim-pointwise multitwists with |p| ≤ 1, and all their products, preserve each end on the chosen fiber. The respective orbits of either lift of S and either lift of T have sizes at most 5 and 6. This includes oblique directions with arbitrarily large |q|.

There is also a bound for one twist at a time. In cylinder coordinates a rim-pointwise multitwist acts by a shift of kc j/H on level j, with integer twist number k. Hence the period of any lattice lift divides H. An orbit confined to an end has at most b elements. For L > 616 and 1 ≤ |p| ≤ 22, the displayed bound gives H < 23. No single such pure multitwist can pass the threshold. The product argument above applies only to |p| ≤ 1.

### Result and limit

This test gives an obstruction to particular affine generators. It gives no upper bound on the full marked affine orbits. A single rim-pointwise twist passing the test at L > 616 would require |p| ≥ 23. Other affine returns, and products involving larger horizontal displacements, remain possible. No room enumeration or direction search enters the proof.
