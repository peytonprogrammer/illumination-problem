Advances: T10, orthoconvex word LLLRLLRLLR, mask 8052.

**Result.** Some pairs on mask 8052 require at least two horizontal reversals and one vertical reversal if they are lit. One outer-wall reflection lights the earlier family. Changing only the terminal heights and mark heights defeats that repair, including the reflection at the farthest wall. The prescribed ray below lights the new pair for every m≥2.

**Prediction before arithmetic verification.** Equal tall terminal columns should exclude every single horizontal reversal by separating the target images from the two gate windows.

## Exact gate test with free gaps

Use the three placements and coordinates of the [8052 gate note](orthoconvex-8052.md). Reverse the path from T toward S. Subtract y₁ from every ordinate. Put

    A=x_T−x₂, B=x₁−x_S, C=x₂−x₁, w=x₃−x₂, a=w−A, b=x₄−x₃,
    H=y₃−y₁, d=y₂−y₁, q=y₁−y₀, P=y₄−y₁, t=y_T−y₁, z=y_S−y₁.

The columns, from right to left, have height intervals [d,H], [−q,H], [0,H], [0,P]. Write fold_I for triangular reflection into a closed interval I. Write R=[−q,H] and O=[d,H]. Let λ be developed vertical rise per unit of horizontal distance traveled, including after a horizontal reversal. Choose endpoint images

    V ∈ {t, 2H−t} + 2(H+q)ℤ,     Z ∈ {z,−z} + 2Pℤ.

Every itinerary below requires representatives E∈(0,2H), F∈(−H,H) at x₂ and x₁ respectively, and F=E+Cλ−2Hi for some integer i.

| Horizontal itinerary | Additional equalities and strict contact tests |
| --- | --- |
| Direct | E=V+Aλ, Z=F+Bλ. |
| Reflect at x₀=0 after crossing both gates | E=V+Aλ, Z=F+(x₁+x_S)λ, and 0<fold_[0,P](F+x₁λ)<P. |
| Reflect on the lower wall at x₃ | E=V+(2w−A)λ, Z=F+Bλ, and −q<fold_R(V+aλ)<d. |
| Reflect at x₄ | Choose U=V+aλ and U′=U+2bλ−2(H−d)j, both in (d,2H−d). Require d<fold_O(U+bλ)<H, E=U′+wλ−2(H+q)k, and Z=F+Bλ, with j,k integers. |

These conditions are necessary and sufficient for the indicated paths. To verify them, unfold the vertical coordinate separately in each column. Columns sharing a roof use the same folded ordinate and velocity on both sides of that roof's image. The floor works the same way. Translating by a column's double height preserves both. This gives the displayed open gate windows, including their smooth shared-wall midpoints. At a horizontal reversal the strict contact test excludes both ends of the reflecting wall. For x₃ it also excludes the opening into the fourth column.

Conversely, fold the line of slope λ in each successive column. The gate conditions match position and vertical velocity, and the contact condition supplies the specified reflecting wall. Within an open column, each roof or floor reflection occurs on a straight side. The last image folds to S. These rows exhaust paths with at most one horizontal reversal. A path turning left of S must reach x₀. A path turning right of T must reach x₃ or pass x₃ and reach x₄.

## A return that works

In the [earlier family](orthoconvex-8052-signs.md), measure heights in units of H. Set V=−1025/4, λ=1529/184 and use the x₃ row. At the wall, V+15λ folds to −663/184, below the opening. At x₂, E=249/184 folds to 119/184. At x₁, F=E+14λ−118=−57/184 folds to 57/184. At S, F+λ=8. All contacts clear the corners for every m≥2.

## A family where every single return misses

Let m≥2 be integral, H=4m, e=H−1. Set the grid lines and marks to

    x=(0,2,16,32,32e),     y=(0,191H,191H+1,192H,383H),
    T=(17,191H−m),         S=(1,255H).

Both points lie strictly inside the room. The proof excluding vertical sweeps in the [earlier family](orthoconvex-8052-signs.md) applies unchanged. It grants every upper offset of magnitude less than 2. It uses only the two interface spacings 1,e, the four column widths, the final descent m, and the abscissa of T. All are unchanged.

For the horizontal tests divide ordinates by H. Both terminal heights become 192. Thus V≡−1/4 or 9/4 and Z≡±64 modulo 384. The gates require 0<E<2 and −1<F<1.

| Itinerary | Required window | Least distance of the required image from 384ℤ |
| --- | --- | ---: |
| Direct | V+Z=E+F ∈ (−1,3) | 247/4 |
| Left wall | 3V+Z=3E+F ∈ (−1,7) | 229/4 |
| Lower right wall | V+31Z=E+31F ∈ (−31,33) | 247/4 |
| Farthest wall | 16Z≡16F+E−U′ ∈ (−18,18) modulo 384 | 128 |

The first three identities eliminate λ using the terminal travels. For the fourth, the returning ray must pass x₃ within the upper opening. Its representative satisfies 0<U′<2. The return travels 16 units to x₂, giving E≡U′+16λ modulo 384. The last unit gives λ=Z−F. This eliminates every winding in the fourth column at once. Each distance exceeds the greatest absolute value its window allows.

The argument checks four sign residues per row. It uses no room or direction search. It proves a necessary reflection count for a connecting ray. The minimum reflection count remains unknown.


## A prescribed chord for every member

Use normalized height (y−191H)/H. From T launch left and up with normalized rise λ=281/624 per horizontal unit. After one unit the ray crosses x=16 at height 125/624. After 14 more units its developed height is 6+315/624. It crosses six integer levels strictly between these gates, all in the open middle column. Folding gives height 315/624 and upward velocity at x=2.

The left column has width 2. The first return to x=2 has height (315+4·281)/624=1439/624>1, above the opening. Every subsequent return before S is higher. The ray travels 141 horizontal units in this column, completing 35 round trips and one final unit left. Its final abscissa is 1 and its normalized height is (315+141·281)/624=64. The roof lies at 192. Thus all 70 side contacts are smooth and the chord reaches S.

The smallest member has m=2, H=8. Its axes are x=(0,2,16,32,224) and y=(0,1528,1529,1536,3064). An exact first-wall replay from T=(17,1526) with velocity (−78,281) reaches S=(1,2040). It counts 70 horizontal and six vertical reversals and no vertex hit. Only this prescribed direction was replayed. This construction is unreviewed.
