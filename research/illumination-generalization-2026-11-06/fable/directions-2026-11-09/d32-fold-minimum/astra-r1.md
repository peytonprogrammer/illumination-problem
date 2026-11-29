**GUESSED — assessment:** 22 is plausible, but the available arguments do not establish it over all rational bases. I can give an exact wall formula and the general local reversal criterion; I cannot supply either a universal 22-wall proof or a verified smaller candidate.

**1. PROVED — exact wall formula.** Assume \(R\) is strictly simple with \(k\) genuine corners, and the stipulated degree-\(d\) cover exists, branched only over its vertices. Write \(a_i=\alpha_i/\pi=p_i/q_i\) in lowest terms. Let \(c_{i,e}\) count points of \(DP\) over vertex \(i\) with local degree \(e\). Then
\[
\sum_e e\,c_{i,e}=d,\qquad
\sum_{i,e}(e-1)c_{i,e}=2d-2.
\]
Every such point has cone angle \(2\pi e a_i\). Strict simplicity requires \(0<ea_i<2\); it is regular exactly when \(ea_i=1\).

Consequently,
\[
\boxed{n=2+d(k-2)-\sum_{i:p_i=1}c_{i,q_i}.}
\]
Here regular points are counted on the **double**: an interior point of \(P\) contributes two, a flat boundary point one.

*Proof.* Riemann–Hurwitz gives
\[
\sum_{i,e}c_{i,e}=dk-(2d-2).
\]
Every nonregular point is precisely one doubled polygon corner. Subtract the regular points. Independently, Gauss–Bonnet gives
\[
\sum_{i,e}(1-ea_i)c_{i,e}=2,
\]
because \(\sum_i a_i=k-2\). This is the same curvature accounting, not an additional independent constraint.

**PROVED — consequences.**
\[
n\ge 2+d(k-2)-\sum_{i:p_i=1}\lfloor d/q_i\rfloor.
\]
Indeed, each regular preimage consumes \(q_i\) sheets. This bound need not be simultaneously attainable.

For orthogonal bases, every reflex base corner has \(e=1\); the only additional reflex corners have \(e=3\) over convex corners. Thus \(r(P)=d\,r(R)+n_3\). Substituting \(W=2r+4\) proves
\[
W(P)=d(W(R)-4)+4+2n_3.
\]

**2. PROVED — reversal is not restricted to poles.** Suppose a legal path crosses a regular upstairs point above a base vertex of angle \(\pi p/q\). Regularity requires \(ep/q=1\), hence \(p=1,e=q\). Locally the map is the quotient of a Euclidean disc by rotation through \(2\pi/q\).

The two halves of a straight line project to the same ray exactly when
\[
\pi\in(2\pi/q)\mathbb Z,
\]
equivalently **\(q\) is even**. Thus every vertex angle \(\pi/(2h)\) permits local fold-back; odd denominators do not. Among half-translation cone surfaces, whose cone angles are integral multiples of \(\pi\), the only such target angle is \(\pi\). General polygon doubles have more possibilities.

**PROVED — a sufficient global parity property.** Require every hypothetical joining path to admit equally spaced checkpoints \(x_0,\ldots,x_{2r}\), with no base-vertex encounters between checkpoints, such that every odd checkpoint projects to a reversible cone as above. Local reversal and uniqueness of continuation give
\[
f(x_{2j})=f(x_{2j+2}).
\]
Therefore separated endpoint images imply darkness. The essential hypothesis is this **global checkpoint structure**; an angle list alone does not provide it. Merely forcing one reversible encounter somewhere on a path is insufficient.

**PROVED — the triangle mechanism is different.** Let \(N\) be the order of the rotation subgroup of a rational base’s reflection group. Suppose \(N\) is even and a vertex \(A\) has angle \(\pi/N\). Its unfolding has one regular lift \(O\), fixed by the half-turn involution \(\tau\).

A hypothetical path between interior \(A\)-points gives a geodesic returning to \(O\). For its first return time \(L\), uniqueness gives
\[
G(t)=\tau G(L-t).
\]
Its midpoint is another fixed point. Vertex lifts are fixed precisely when their reduced denominator \(q_i\) is even; they are regular precisely when \(p_i=1\). Therefore darkness follows if every non-\(A\) preimage with \(p_i=1,q_i\) even is an actual room corner. This proves the clean-room criterion. Notice that here \(f(S)=f(T)=A\): your separated-image lemma does not exhaust fold-based obstructions.

**3. CITED — what the records establish.** The known strictly simple 22-wall room has **\(d=3\)** over the five-cell staircase, with \(n_3=0\): \(3(10-4)+4=22\). See [d4](<context>/illumination-generalization-2026-11-06/fable/directions-2026-11-09/d4-monodromy-blocks/README.md).

The triangle scope matters: 30–60–90’s exact 27 is for **C-clean rooms**; the 45–45–90 bound of 22 is also clean-room-specific. The [review](<context>/illumination-generalization-2026-11-06/fable/directions-2026-11-09/d7-review/review.md) leaves non-clean right triangles open; for \((1,3,4)\pi/8\), its general dark-\(A\)-pair bound is only 16. These results do not establish universal fold-dark minimality.

**PROVED — why the accounting cannot finish the minimization.** It contains no endpoint-separation or compulsory-checkpoint information. For example, two reflected squares forming a rectangle satisfy every covering and curvature identity with four walls, yet are convex and illuminated. A lower bound needs an additional geometric obstruction linking darkness to corner count.

**PROVED — strict simplicity excludes specific economies, not a universal surcharge.** At a Jordan boundary point, incident tiles form one fan with angle strictly below \(2\pi\). A pinch can have disconnected fans at one planar point; a slit tip can have angle \(2\pi\). Those violate the hypotheses above. Repairing either changes the allowed paths as well as the boundary. Consequently, the pinched 22-gon and slit 20-gon do not establish that strict simplicity always costs exactly two walls.

**4. CITED — Apisa–Wright gives a necessary structural reduction.** For a non-torus-cover translation surface, Theorem 3.6 says finitely blocked points are both periodic/zeros or have equal images under the minimal **half-translation** quotient. Theorem 1.3 supplies the marking machinery; Theorem 1.2 supplies periodic-point finiteness beyond Teichmüller curves. These results apply to illumination, but do not characterize darkness. See [Apisa–Wright, §§1, 3](https://arxiv.org/pdf/1708.03411).

**PROVED — the precise gaps.** First, finite blocking permits nonempty blockers, so it does not imply darkness. Second, regular lifts of physical polygon vertices remain forbidden: polygon darkness means every connecting surface geodesic encounters those marked points or genuine singularities, for every relevant endpoint lift. Third, a half-translation quotient need not be a polygon double or descend to a reflected-copy tiling. Thus the theorem does **not** reduce all darkness to your geometric folds, nor supply a wall bound. Finiteness alone supplies neither.

**GUESSED — Next move:** derive a corner-charge bound for transparent right-angle vertices in non-clean \((1,3,4)\pi/8\) gluings—the concrete unresolved class whose current bound permits fewer than 22 walls. My subjective probability that universal strictly simple rational fold-darkness requires at least 22 sides and admits a proof is **40%**.