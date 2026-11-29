Advances: L1. Every odd-cell staircase described below with even arm length has a private reflex for its dark end pair, with no bound on mark separation.

**Room.** For even j≥2, take cells Aᵢ=(i,−i), 0≤i≤j, and Bᵢ=(i+1,−i), 0≤i<j. Coordinates give lower-left corners. The cell path alternates east and south. The marks S=(1,1) and T=(j+1,1−j) lie on smooth walls and have the same parity. The room has no four-cell vertex. Each of the 2j−1 elbows contributes a distinct three-cell vertex. The 2j internal edges have 4j endpoint incidences. Each elbow accounts for two, leaving just two smooth sites, S and T. Thus any honest chord between them stops at its first primitive lattice step: that point has another parity and is necessarily a corner.

**Construction.** Write j=4k or 4k+2. Set C=(k+1,−k). For j=4k take p=3k; for j=4k+2 take p=3k+2. In both cases p≥2. Launch from S with velocity (p,1−p), and from T with its negative. Each first primitive step ends at C. Releasing C alone joins the two legs.

**Leg from T.** The displacement C−T equals (−p,p−1). Along the open segment, 1<x+y<2. At each internal column interface x=i, the two columns overlap on 1−i≤y≤2−i. The open segment therefore clears every interface, including its passage through each intervening column by convexity. The endpoint C is the lower end of the overlap at x=k+1. Three incident cells meet there.

**Leg from S.** Let X denote a vertical grid-line crossing and Y a horizontal one, including reflections at physical walls. During one primitive step, the internal events are (XY) repeated p−2 times, followed by X. Indeed i/p<i/(p−1)<(i+1)/p for 1≤i≤p−2. The final simultaneous event is the endpoint.

S starts in B₀ with signs (+,−). Each of the following arrows consumes one XY pair:
     
    Bᵢ (+,−) → Aᵢ₊₁ (−,−) → Aᵢ₊₁ (+,+) → Bᵢ₊₁ (+,−).

The first X reflects at the right wall, and the first Y enters Aᵢ₊₁. The next X and Y both reflect. The third X enters Bᵢ₊₁, and the third Y reflects. For p=3k, the complete pairs end in Aₖ with signs (−,−). The last X reflects, so the endpoint is its southeast corner C. For p=3k+2, the pairs end in Bₖ with signs (+,−). The last X reflects, so the endpoint is its southwest corner, again C. This includes j=2 with no complete pairs.

The leg from T arrives from the southeast. The S leg arrives from the northwest or northeast. At a reflex, the two one-sided limits from an incoming quadrant use the other two occupied quadrants. The two legs therefore join under the d244 release rule. Their primitive directions prevent any other intermediate lattice contact.

**Second blocker.** Reflection (x,y)↦(y+j,x−j) preserves the room and exchanges the marks. It sends C to C′=(j−k,k+1−j). Equality would require j=2k+1, impossible for even j. Hence this gives two distinct private reflexes at every length. The conjectured wall–wall lower bound is three. The construction does not settle that bound or the case of arbitrary corner-only rooms.
