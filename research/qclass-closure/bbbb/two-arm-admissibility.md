Advances: L1, two-arm charts. An exact inequality separates regular access to the two near mouths from compatibility across the far chamber. A pinned eight-reflex sibling fails at alignment for every end itinerary. An extra near-end return lights its specified pair at every positive integer arm length.

### General theorem for the single far-wall reflection

Fix two sealable near chambers with distinct interior marks, one per chamber. Join each chamber to its own straight horizontal arm. Both arms have width w and variable length L. Their far mouths are (a,a+w) and (b,b+w) on the same vertical side of an empty rectangular chamber of depth d, with b>a+w. Its vertical extent contains [a,b+w]. Require a strictly simple assembled room. Keep the near geometry and mouth placements fixed.

For slope magnitude s>0 let A range over signed phases from regular first exits at the lower near mouth. Let B range over first exits traced backward from the upper mark, with velocity reversed to obtain the required forward phase. Use phase modulus 2w. Define c=2ds−(b−a). Consider a far passage entering upward, reflecting only on the far vertical wall, and exiting upward. All four mouth hits must be strict.

**Exact compatibility before choosing the arm winding.** For a given pair of regular near legs, the admissible slope set is

    dist(A(s)+B(s), 2wℤ) > |c(s)|.

Indeed, write v=u+c for the two upward heights. The phase equations give u+v ≡ A+B modulo 2w. The inequalities 0<u,v<w require |c| < u+v < 2w−|c|. Conversely, if the distance test passes, the unique representative h of A+B in that interval gives u=(h−c)/2 and v=(h+c)/2. At a specified L, the remaining necessary and sufficient condition is A+Ls−u ∈ 2wℤ. This equivalence concerns the stated passage with strict mouth hits. Smooth endpoint bounces can supply further paths.

A strict solution at one slope persists on an open interval by regularity. On a closed subinterval [s₋,s₊] of width δ>0 keep continuous representatives and put f=A−u. Every L satisfying Lδ ≥ 2w+|f(s₊)−f(s₋)| yields a legal chord by the intermediate value theorem. This is the general tail in [the reviewed phase argument](two-arm-phase-matching.md). A and B need not be 2+s and 2−s. The width 1/2 belongs to that example's **joint far-gate interval**. Its direct near legs alone remained regular on 0<s<1.

For arbitrary fixed sealable ends, [the sealed-end argument](README.md) supplies common regular first-exit slopes outside a countable exceptional set. An interior source may choose its launch sector independently of the target. Thus regular near access cannot fail at every slope. A prescribed rational slope can fail, and generic regular access alone does not establish the distance inequality.

### A unit-mouth sibling

Take the following horizontal slices, closing the union of the open rectangular cells. The far bar has depth one.

| x interval | Occupied y intervals |
|---|---|
| (−2,−1) | (2,3), (8,9) |
| (−1,0) | (1,3), (7,9) |
| (0,1) | (1,4), (7,10) |
| (1,1+L) | (3,4), (9,10) |
| (1+L,2+L) | (3,10) |

The two components change one side each at the first three interfaces. The far join adds two reflexes. This gives a strictly simple room with eight reflex corners. S=(0,2) and T=(0,8) are interior supporting-line intersections. Here w=d=1, b−a=6. At the alignment slope s=3, every developed vertical grid crossing from either mark has integral ordinate. Reflection in an integral wall preserves integrality. Neither open unit mouth contains an integer. No regular end itinerary works at that slope.

Even allowing horizontal-wall bounces in both near legs, a rightward launch from each mark on its first approach cannot pass the distance test. The far gates require s=3+ε with |ε|<1/2. In the lower tier (1,4), the initially upward and downward launches arrive at the x=1 line at heights 3−ε and 3+ε, respectively. For ε≠0 exactly one enters (3,4). The upper tier is an exact translate, so its unique backward first approach has the same relative exit height and sign. Reversing its velocity gives B=−A. The distance on the left is zero. This excludes both signs, for the whole slope range, for these horizontally monotone near legs.

### The additional return

Take 0<ε<1/5. A short rightward launch directed down at S reaches its door at height 3+ε moving up. Its signed phase is ε. A rightward launch directed up at S has the following events after folding in each tier.

| x | Physical height | Event |
|---|---:|---|
| 1 | 3−ε | Miss the door and reflect left |
| 0 | 2+2ε | Enter the (1,3) tier |
| −1 | 1+3ε | Reflect right below the opening |
| 0 | 2−4ε | Reenter the (1,4) tier |
| 1 | 3+5ε | Enter the lower arm moving up |

Each entry follows by advancing signed phase by 3+ε per unit of horizontal travel. All four intermediate events clear the corners. The long launch has phase 5ε. The translated upper end admits the same two backward launches, giving required forward phases −ε and −5ε.

Use the long launch at S and the short one at T. Then c=2ε, u=ε and v=3ε. The remaining winding condition is 3L+(L+4)ε ∈ 2ℤ. Switching the two launches gives u=1−3ε and v=1−ε. Its winding condition is 3L+(L+4)ε ∈ 2ℤ+1. Together the two choices accept either integer parity.

For every integer L≥2 take ε=1/(L+4). The winding value is 3L+1. At L=1 the same choice gives ε=1/5 and even winding value 4, requiring the long source launch. Its last height is now 4 at x=1. The horizontal ceiling continues across x=1 on both sides, so this is a smooth specular bounce into the arm. Its phase is 1 modulo 2 on either side of the bounce. All previous events are strict, the far-mouth heights are 1/5 and 3/5, and the upper near leg is strict. This separate endpoint check proves lighting also at L=1. As a check, the d256 exact tracer with the sibling polygon reaches T at the prescribed signed slopes 16/5 for L=1 and −19/6 for L=2. It records the smooth ceiling hit (1,4) at L=1. No slopes were searched.

The example gives an empty window for the entire first-approach family and a nonempty window when near-end reversals are allowed. It supplies no example where every regular itinerary misses the distance test. It remains open whether the eight-reflex budget rules out such a miss, and how to cover all short lengths for arbitrary ends.
