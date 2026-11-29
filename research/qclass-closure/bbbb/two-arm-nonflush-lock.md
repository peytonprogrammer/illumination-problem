Advances: L1, two-arm charts. The coordinator's roof or floor reflection lights the earlier flush example at every positive integer length. A nonflush eight-reflex room defeats all three passages at once. The same example excludes any number of horizontal-wall bounces during a single far-wall excursion.

### Signed test for all far passages

Measure heights from the far chamber floor. Its height is H, depth d, and its two mouths are (a,a+w) and (b,b+w), with b>a+w. The near phases A,B have the conventions of [two-arm admissibility](two-arm-admissibility.md). Let e and f be the signs of vertical velocity at arrival from the lower arm and departure into the upper arm. Write u and v for the corresponding signed arm phases, taken strictly inside (0,w) or (−w,0) according to their sign.

For one traversal to the far wall and back, unfold the far chamber vertically. For an integer k the exact equations are

    v = u + c,     c = 2ds + e a − f b − 2Hk,
    u ≡ A + Ls,    B ≡ v + Ls                  (mod 2w).

Indeed the signed chamber phases at the two mouths are u+ea and v+fb. The phase advances by 2ds between them. In particular, a corner at the far vertical wall is impossible on a matched passage. Reflection about a floor or roof phase at that halfway point would return the ray to its original physical height on the left wall. The open mouths are disjoint.

Define the alignment by

    2d s₀ = 2Hk + f(b+w/2) − e(a+w/2).

Before imposing the arm winding, the exact strict test is

    dist(A+B−t, 2wℤ) > 2d |s−s₀|,     t=0 for e=f,   t=w for e≠f.

To verify it, center u and v on ew/2 and fw/2 respectively. The centered heights lie in (−w/2,w/2), their difference is 2d(s−s₀), and their sum is fixed modulo 2w by A+B. Adding w converts the centered sum to the (0,2w) sum test in the earlier note. Once this inequality passes, use the unique allowed pair of heights and check u ≡ A+Ls modulo 2w. The upward direct, one-floor and one-roof passages use (e,f,k)=(+,+,0), (−,+,0) and (+,−,1), respectively. Other k include further horizontal-wall contacts.

### The coordinator's flush example

In the [six-reflex example](two-arm-convex-blocker.md), shift the far floor to zero. Then a=0, b=512, w=8, H=520 and d=256. Launch right and up from both marks, tracing backward at the upper end. At s=1+ε the near phases are A=4+4ε and B=−4−4ε. For 0<ε<1/32 these short legs stay inside their mouths. The roof passage takes u=8−256ε and v=−8+256ε. The floor passage takes u=−256ε and v=256ε. All four signed representatives are strict.

The corresponding residues for (L+260)ε modulo 16 are 4−L and 12−L. They differ by eight, so one has a representative in (0,8]. Dividing it by L+260 gives 0<ε<1/32 for every positive integer L. The far wall cannot meet a corner by the disjoint-height argument. Strict mouth hits keep every arm bounce off its endpoints. This verifies the proposed chords for all those lengths.

### The nonflush room

Set d=256, M=264, P=528, H=dP, a=dM−4 and b=a+2d. For each integer L≥1 take the closed union below.

| Piece | x interval | y interval |
|---|---|---|
| Lower cap | [−11,3] | [a−3,a+8] |
| Lower tab | [0,1] | [a−4,a−3] |
| Fixed lower stub | [3,4] | [a,a+8] |
| Lower growing arm | [4,4+L] | [a,a+8] |
| Upper cap | [−12,4] | [b−4,b+8] |
| Upper growing arm | [4,4+L] | [b,b+8] |
| Far chamber | [4+L,4+L+d] | [0,H] |

Both mouths are strictly inside the far wall's vertical extent. Each contributes two reflex corners there. The two caps each contribute one shoulder, and the tab contributes two reflex corners. Thus r=8 and W=20. All attachments have positive width and the boundary is strictly simple. The unit tab normalizes both coordinate axes. S=(0,a) and T=(0,b) are distinct even-even interior pins. The tab supplies the vertical support, and the arm floors supply the horizontal supports.

### The near legs at slope one

Let s=1+ε with |ε|<1/64. In each cap use local ordinates measured from its own floor. The mark's ordinate is y=3 or 4 for the lower or upper cap. The corresponding cap heights h are 11 and 12. Ignoring the tab for a moment, signed height after absolute horizontal travel D is ±y+Ds modulo 2h. The right wall is initially y units away; the left wall is h units away. A full horizontal round trip adds 2(h+y).

| Initial signs | Lower travel to first open cap exit | Upper travel to first open cap exit |
|---|---:|---:|
| right, up | 3 | 4 |
| left, up | 25 | 28 |
| right, down | 31 | 36 |
| left, down | 53 | 60 |

The downward rows apply for ε≠0. At ε=0 each hits the right convex floor corner instead. For ε≠0 its first right-wall height is |Dε|<1, below the mouth. Its second right-wall contact gives the exit in the table. Every listed exit is moving up at local height 2y+Dε. All intervening left-wall heights at ε=0 are h−y, and they change by less than one. This verifies regularity and the first-exit ordering.

The tab does not disturb these legs. On the lower cap's strip [0,1], the right-up launch before exit uses D in [0,1], and the left-up launch uses [22,23], apart from its initial point. The right-down launch uses [0,1], [5,6] and [28,29]. The left-down launch uses [22,23], [27,28] and [50,51], plus its initial point. At s=1, the signed phases ±3+D on these intervals stay at least two from the floor phases 22ℤ. The perturbation is less than one. Thus all these legs stay above the opening.

After the lower exit, add the fixed stub's travel of one. At the common start of the growing arms the possible phases are

    A = 4+(D_lower+1)ε,     B = −4−D_upper ε                 (mod 16).

The absolute difference between D_lower+1 and D_upper is at most 56. At exact alignment retain only the two upward rows per cap.

### Why the other alignments also miss

In the caps alone, adding M=264 to a slope preserves first-exit positions and vertical signs. Split at integer x levels. Every open unit slice has height 11 or 12, including height 12 over the tab. The added signed travel per unit is a multiple of both 22 and 24. Thus the next vertical-level state is identical, including whether the ray reflects, exits, or meets a corner there. Extra horizontal bounces within the slice meet only smooth walls. This proof works for both horizontal launch signs. The stub has height eight and adds M modulo 16 to the lower phase, exactly eight. It adds nothing to the upper phase.

The system of near phases repeats under a shift by P=528, including the stub. It is also reversible under s ↦ P−s with the initial vertical signs exchanged. At each integer x level the new signed transverse phase is the negative of the old one in its local strip. Reflection in a vertical wall preserves this correspondence. The resulting near phase sets are −A and −B. In the far chamber 2dP=2H, so the same operation negates the unfolded far displacement modulo 2H and exchanges both velocity signs.

Modulo P the four alignment centers are 1 for (+,+), P−1 for (−,−), M+1 for (−,+), and P−(M+1) for (+,−). In particular the floor and roof centers are 265 and 263. Every admissible slope must be strictly within w/(2d)=1/64 of its center. Periodicity and sign reversal reduce the four cases to centers 1 and 265.

At 1+ε the near-phase sum is (D_lower+1−D_upper)ε modulo 16, while t=0. At 265+ε the additional stub shift makes the sum 8+(D_lower+1−D_upper)ε, while t=8. In both cases the distance on the left of the strict test is at most 56|ε|. The right side is 512|ε|. At ε=0 the regular launches give equality at zero. Thus all four sign choices miss, for every k, before the length winding is imposed. The four far-mouth endpoints are reflex corners, so an endpoint hit cannot restore the excursion.

**Stop.** The named room with L=1 already has both alignment failures, and the same proof holds for every positive integer L. Lighting remains undecided here. A path that reflects on the near wall of the far chamber between door hits, or that traverses an arm again, lies outside this theorem.
