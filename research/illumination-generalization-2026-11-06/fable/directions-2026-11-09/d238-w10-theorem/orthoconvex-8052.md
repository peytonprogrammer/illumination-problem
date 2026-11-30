Advances: T10, orthoconvex word LLLRLLRLLR, mask 8052.

**Prediction.** A horizontal sweep sees only the first three columns and bypasses the right-hand extension. I expect a common gate test for the three placements, but the staggered floors may prevent a direct transfer from the pyramid. No parameter or direction search.

## One construction for the three placements

Use the d169 frame, with grid lines x₀=0<x₁<x₂<x₃<x₄ and y₀<y₁<y₂<y₃<y₄. The rows from top to bottom are `#.../####/###./..#.` The fixed mark T lies in the open bottom row, x₂<x_T<x₃. The moving mark S has 0<x_S<x₁ and y₂<y_S<y₄, including y_S=y₃. The right boundary jumps from x₃ to x₄ at y₂. A chord proved using a rectangular hub with right side x₃ may depend on a reflection where that side no longer exists. The following test controls the crossing at y₂ itself. [Placement list](../d169-review-d15r3/checks.log)

Write w=x₃−x₂, d=y₂−y₁, u=min(y_S,y₃), and e=u−y₂>0. In an integer room write d x₄/(e x₃)=p/Q in lowest terms. The vertical sweep lights the pair whenever

    Q is even, or    d(x₃−x₁)+e x₂ ≥ e x₃/Q.                    (1)

In particular, if (y₃−y₂)w ≤ d(x₃−x₁), every one of the three placements is lit, for all allowed mark coordinates. This last condition also works for real coordinates using zero middle windings.

**Proof.** Fix integers j,k and a candidate slope λ, measured horizontally per unit descent. At level u choose the developed coordinate E in the window centered at 2x₄j of radius x₁. If y_S>y₃, set E=2x₄j plus the representative of x_S+(y_S−u)λ modulo 2x₁ in [−x₁,x₁). If y_S≤y₃, take E=2x₄j+x_S. The latter also starts legally on the dividing line, since x_S is strictly inside the upper opening.

At level y₁ choose F centered at (2k+1)x₃. Its offset is the representative of x_T−x₃−(y₁−y_T)λ modulo 2w in (−w,w]. These representatives match both terminal rectangles after unfolding. The residual F−E−(d+e)λ is right-continuous, falls linearly between jumps, and jumps only upward. It tends to opposite infinities at the ends of the real line. Its first passage through zero therefore occurs away from jumps, with both windows strict. This is the parallel-door slope argument with translated windows. [d15, Lemma C](../d15-small-r/theorems.md)

The crossing at the interface y₂ is M=(dE+eF)/(d+e). If |M|<x₃, the two hub widths x₄ and x₃ fold M to the same position and velocity. Zero gives a smooth contact at the common left wall. At the upper door E−2x₄j lies strictly in (−x₁,x₁), and the folds agree at the left wall. At the lower door F−2kx₃ lies in (x₃−w,x₃+w), and the folds agree at the right wall. All wall hits between these gates are inside straight sides. The last physical leg ends at T.

It suffices to minimize |2d x₄j+e x₃(2k+1)|. Dividing by e x₃ reduces this to the distance of 1 from (2/Q)ℤ, since p and Q are coprime. The minimum is zero for even Q and 1/Q in those units for odd Q. The error from the two window centers is strictly less than d x₁+e w. Thus (1) puts |M| strictly below x₃, including at equality. The mark-independent bound uses j=k=0 and e≤y₃−y₂.

**Exact control.** Take x-levels (0,2,4,10,15), y-levels (0,2,3,6,8), S=(1,7), T=(7,1). The direct segment hits the reflex at (2,6). The mark-independent bound fails, but Q=2. With j=−1 and k=0 the slope λ=10 gives E=−31, M=−1 and F=9. Launch to the right from S at horizontal speed 10 per unit descent. Physical folding gives gate abscissas 1, 1 and 9, then target abscissa 7. This is one prescribed chord.

## A complementary horizontal bound

Put A=x_T−x₂, B=x₁−x_S, C=x₂−x₁, L=B+C, H=y₃−y₁, and q=y₁−y₀. The leftward sweep lights any of the three placements if

    A ≥ (1+2q/H)L.                                              (2)

Use y₁ as height zero. Along this sweep the right column is [−q,H], the middle column [0,H], and the left column [0,y₄−y₁]. The first gate shares the roof H. The second shares the floor 0. Require E′ in (0,2H) and F′ in (−H,H), respectively. The second gate then permits a straight unfolded last segment to Z=y_S−y₁, including Z=H. If that segment crosses zero it reflects on the common floor.

For middle winding i, interpolation gives F′=(B/L)E′+(CZ−2HBi)/L. Choose i to put the center of its pulled-back interval within H of the first-window midpoint H. This is possible because successive centers differ by 2H. The pulled-back radius HL/B exceeds H, so its overlap with (0,2H) has length greater than H. At fixed i, one source sign has E′ spacing 2(H+q)L/(A+L)≤H by (2). Some source image lies strictly inside that overlap. At both gates the folds agree, with smooth contact permitted at the shared wall. The sweep never enters the fourth column.

**Still open.** For a lattice pair to escape these two sufficient tests, Q must be odd, d(x₃−x₁)+e x₂ < e x₃/Q, and A < (1+2q/H)(B+C). In particular Q<x₃/x₂. These are bounds on the proof, not evidence of a joint list miss. The first remaining arithmetic case is Q=1. No parameter or direction search was run.
