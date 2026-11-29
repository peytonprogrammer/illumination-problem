Advances: L1, two-arm charts. Two far-wall contacts light the pinned pair in the eight-reflex nonflush room for every real arm length L > 0.

### A sufficient condition at every length

Take two parallel arms of equal length L and width w. They open into the same side of an empty rectangle of depth d. Its only openings on that side are the mouths at heights (a,a+w) and (b,b+w). Set Δ=b−a>0. Count contacts with the opposite vertical wall by k.

Choose k≥2 with Δ≥kw. Set s₀=Δ/(2kd), the upward slope joining the two mouth floors after k contacts. Use signed transverse phases modulo 2w. An upward ray at relative height u has phase u. A downward ray there has phase −u.

Trace a regular leg from S to the start of the lower arm. Trace another backward from T to the start of the upper arm. Let A be the first phase and B the negative of the backward phase. Let D_S and D_T be the legs' absolute horizontal travels. Near s₀, fixed itineraries give A(s)=A₀+D_S(s−s₀) and B(s)=B₀−D_T(s−s₀). Unfolding the horizontal reflections gives these signs.

Assume each chosen leg stays regular and exits by the same mouth for |s−s₀|<w/(2kd). For a given L, it suffices that the two residues

    A₀+Ls₀,    B₀−Ls₀    (mod 2w)

both have representatives u₀,v₀ in (0,w). The legs can be chosen independently. In particular, the test succeeds for every L if each end's available phases have maximum cyclic gap strictly smaller than w. Every translate of an open interval of length w then contains an available phase.

**Proof.** Set

    ε=(v₀−u₀)/(2kd+2L+D_S+D_T),     s=s₀+ε.
    u=u₀+(L+D_S)ε,                   v=v₀−(L+D_T)ε.

Both u and v lie between u₀ and v₀, and |ε|<w/(2kd). This keeps both far-mouth hits strict and both velocities upward. Their physical height difference is Δ+v−u=2kds. Unfolding the vertical walls gives the required straight passage.

At intermediate contact j with the mouth wall, the physical height is

    a+jΔ/k+(1−j/k)u+(j/k)v,     1≤j<k.

Because Δ/k≥w, this lies strictly between a+w and b. Every intermediate return hits solid wall. All opposite-wall contacts occur strictly between the entry and exit heights. The passage misses the chamber's floor, roof, and corners.

### The eight-reflex nonflush pair

Use the [nonflush room and its pins](two-arm-nonflush-lock.md). Here w=8, d=256, and Δ=512. Taking k=2 gives s₀=1/2 and the required slope window |s−1/2|<1/128. The first end includes the fixed lower stub. The second end uses backward launches.

| End | Initial direction | Horizontal travel to arm | Phase A₀ or B₀ |
|---|---|---:|---:|
| Lower | right, up | 4 | 2 |
| Lower | left, up | 26 | −3 |
| Lower | left, down | 26 | 7 |
| Upper | right, up | 4 | −2 |
| Upper | left, up | 28 | 2 |
| Upper | right, down | 36 | 6 |
| Upper | left, down | 28 | −6 |

To check the table, measure cap ordinates from each cap floor. The lower cap starts at ordinate 3 and opens above 3. Its three launches exit at ordinates 4.5, 6.5, and 9.5, moving up, down, and up respectively. The unit stub gives the listed phases. Both left launches revisit the tab's abscissas at travel 22 to 23, with physical ordinates between 7.5 and 8.5. The right launch crosses them above ordinate 3.

The upper cap starts at ordinate 4 and opens above 4. The four backward exits have ordinates 6, 6, 10, and 10, moving up, down, down, and up respectively. The right-down launch first hits solid wall at ordinate 2, then exits at travel 36. At intermediate left-wall hits the upper ordinates are 10, 6, or 2. The corresponding lower left-wall hits have ordinates 8.5 or 2.5. Varying the slope changes each unfolded decision ordinate by at most 36/128. These margins preserve all exits, wall contacts, and tab clearances.

The lower phase residues are {2,7,13} modulo 16. Their largest gap is 6. The upper residues are {2,6,10,14}, with largest gap 4. Both satisfy the theorem. The single intermediate contact always has height strictly between a+256 and a+264.

**Exact check.** At L=1, choose lower right-up and upper backward left-up. Then u₀=5/2, v₀=3/2, and s=264/529. The [exact tracer](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d256-review-two-arm-phase-matching/tracer.py) reaches T after five reflections. Its first three reflecting walls have abscissas 261, 5, and 261.

The earlier single-contact exclusion and this construction give a sharp minimum of two for a passage crossing each arm once at integral L≥1. The coordinator's [multi-contact controls](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d256-review-two-arm-phase-matching/nonflush2.log) also give legal chords at selected lengths. This argument covers every length with the same contact count.

**Open.** The reflex budget alone has not supplied regular end legs whose phases cover the required arm shifts at some admissible k. The gap test at each end is sufficient. Its failure can still leave compatible choices for the same L. This proof has not undergone independent review.
