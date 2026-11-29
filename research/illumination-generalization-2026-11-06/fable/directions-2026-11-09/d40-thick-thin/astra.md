**PROVED:** A useful local special case holds with \(f(r)=2\): a rectangular chamber lights a precisely defined near-entrance shadow. **No global size bound is obtained.** Absolute thickness alone is not a weaker problem: by dilation, the proposed “all rectangles sufficiently thick” theorem is equivalent to the original illumination target.

**CITED — delivery constraint:** This session permits filesystem reads only, and the brief supplies no actual `-o` pathname. The complete answer follows for capture; I did not write a local file.

Here, **PROVED** means proved below, **CITED** means inherited from the named project sources, and **GUESSED** marks a research judgment.

**1. PROVED — a chamber-shadow theorem with explicit \(f(r)=2\).**

Let \(P\) be a strictly simple orthogonal room. Suppose
\[
R=[0,a]\times[0,b]\subset P,
\]
the two vertical sides of \(R\) are physical walls, and its open bottom side
\[
J=(0,a)\times\{0\}
\]
lies in the interior of \(P\). The rest of \(P\) is arbitrary.

Let
\[
S=(s,-u)\in\operatorname{int}P,\qquad
T=(t,v)\in\operatorname{int}R,
\]
where \(u>0\). Suppose the triangle
\[
\operatorname{conv}\bigl(S,[0,a]\times\{0\}\bigr)
\]
is contained in \(P\). Then
\[
\boxed{u\le v\quad\Longrightarrow\quad S\text{ illuminates }T.}
\]

**PROVED — proof.** Unfold only the vertical reflections inside \(R\). The target images are
\[
T_{k,\varepsilon}=(2ak+\varepsilon t,v),
\qquad k\in\mathbb Z,\quad \varepsilon\in\{-1,1\}.
\]
Set
\[
\lambda=\frac{u}{u+v}\le\frac12.
\]
The segment from \(S\) to \(T_{k,\varepsilon}\) crosses \(y=0\) at
\[
x_{k,\varepsilon}
=(1-\lambda)s+\lambda\varepsilon t+2a\lambda k.
\]

For either fixed sign these crossing positions form an arithmetic progression of step \(2a\lambda\).

- If \(\lambda<1/2\), the step is strictly smaller than the doorway length \(a\), so some crossing lies in \((0,a)\).
- If \(\lambda=1/2\), the step is \(a\). A sign fails precisely when its progression hits the doorway endpoints instead of its interior. The two progressions differ by \(t\), and \(0<t<a\), so they cannot both fail.

**PROVED — validity.** Choose an interior crossing. Before the doorway, the segment lies inside the stated triangle and avoids the boundary. After the doorway, fold it into \(R\). Its height increases strictly from \(0\) to \(v<b\); every reflection is therefore at an interior point of one of the two straight side walls. It never reaches a chamber corner. This is a finite valid billiard path. ∎

**PROVED — explicit shadow formulation.** Define
\[
\begin{aligned}
\operatorname{Sh}_1(J)=
\{(s,-u)\in\operatorname{int}P:\;&0<u\le1,\\
&\operatorname{conv}((s,-u),[0,a]\times\{0\})\subset P\},
\end{aligned}
\]
and
\[
R_{\mathrm{deep}}=(0,a)\times[1,b).
\]
For every \(r\), including \(r\le8\), take
\[
\boxed{f(r)=2.}
\]
If \(a,b\ge2\), no dark pair can have one endpoint in \(\operatorname{Sh}_1(J)\) and the other in \(R_{\mathrm{deep}}\).

**PROVED — scope.** This excludes a product of two regions from the dark-pair locus. It does **not** say that every endpoint of every dark pair avoids \(R\). The reflecting-side and full-door hypotheses matter; edges introduced by a rectangular partition are not automatically mirrors.

**CITED — provenance.** This is the near-viewer doorway argument of d15, Lemma B′, restated as a chamber-shadow theorem and proved here. It is not a new \(r=3,\ldots,8\) global illumination theorem. The independently reviewed d15 theorem already lights every room with \(r\le2\), for arbitrary real dimensions.

**PROVED — an exact, narrower size reduction.** For any positive \(\alpha,\beta\), the map
\[
A(x,y)=(\alpha x,\beta y)
\]
preserves illumination and darkness in orthogonal rooms:
\[
(P,S,T)\text{ dark}\iff(AP,AS,AT)\text{ dark}.
\]
Indeed, \(A\) maps segments to segments and commutes with both reflection matrices
\[
\begin{pmatrix}-1&0\\0&1\end{pmatrix},
\qquad
\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\]
Thus each transformed reflection remains specular. Corners, interior points, and corner avoidance correspond bijectively.

**PROVED — computable common-mesh compression.** After translating the minimum coordinates to zero, let
\[
d_x=\gcd\{x\text{-coordinates of vertices}\},\qquad
d_y=\gcd\{y\text{-coordinates of vertices}\}.
\]
Dividing the axes by \(d_x,d_y\) gives another lattice room with the same wall count and exactly corresponding dark pairs. A rectangle \(a\times b\) becomes
\[
(a/d_x)\times(b/d_y).
\]
If the marked endpoints must remain integral, include their coordinates in the respective gcds.

This removes common scale exactly. It supplies no bound when the marked gcds are already one.

**PROVED — why absolute thickness cannot supply the intended shortcut.** An orthogonal lattice polygon admits a rectangular partition with at most \(r+1\) pieces: resolve reflex corners by parallel cuts, using at most \(r\) cuts. The resulting rectangles have positive integral dimensions. They need not all be inclusion-maximal rectangles; those can overlap.

Now suppose, for a fixed \(r\), that some finite threshold \(F\) guarantees illumination whenever every rectangle in such a partition has both dimensions at least \(F\). Dilate any room by an integer \(n\ge F\). Every partition rectangle becomes sufficiently thick. The supposed theorem lights the dilated room, and scaling invariance lights the original.

Consequently,
\[
\boxed{\text{absolute all-thick illumination}\iff
       \text{illumination of all rooms in the class}.}
\]
The same argument applies to any “suitable decomposition” condition preserved by dilation. A useful reduction must control relative geometry or arithmetic after normalization.

**2. PROVED / CITED — relation to the existing tools.**

**PROVED — the exact chamber operation is a phase translation.** In a vertical strip of width \(a\), encode horizontal position and horizontal reflection sign by a phase
\[
z\in\mathbb R/(2a\mathbb Z).
\]
For an upward crossing of height \(g\) with unfolded direction \((q,p)\), \(p>0\), the transfer is
\[
\boxed{z\longmapsto z+gq/p\pmod{2a}.}
\]
At fixed direction this is a rotation of a circle. It preserves the phase set rather than spreading it over the available exits.

**PROVED — a limitation on local replacement.** Replacing height \(g\) by \(g'\), while preserving every incoming phase and its outgoing position and sign in direction \((q,p)\), requires
\[
(g-g')q/p\in2a\mathbb Z.
\]
No nonzero height change satisfies this for every primitive rational direction: choose \(q=1\) and \(p\) sufficiently large.

This disproves exact, slope-preserving replacement of a strip by a different-height strip for arbitrary exterior data. It does **not** disprove a more subtle illumination-preserving replacement that chooses an entirely different witness.

**CITED — d28.** For a band with chord widths \(w_i\), let \(L=\operatorname{lcm}(w_i)\). Its direction-dependent period is
\[
M_{q,p}=\frac{2Lp}{\gcd(q,2L)}.
\]
The same phase calculation explains the two-sided witness transport and the periodicity of \(\mathrm{Lit}_p\) modulo \(2Lp\). See [d28 stabilization](<<context>/illumination-generalization-2026-11-06/fable/directions-2026-11-09/d28-band-stabilization/stabilization.md>).

**PROVED — the quantifier obstruction.** Put
\[
Q_P=2L\,\operatorname{lcm}(1,\ldots,P).
\]
If the pair is dark at a positive gap \(g_0\), then every positive gap
\[
g\equiv g_0\pmod{Q_P}
\]
has no witness with vertical component \(p\le P\). Otherwise d28 transports that witness back to \(g_0\).

The correct conclusion is a dichotomy: such gaps remain dark, or any witnesses there require larger \(p\). Darkness at \(g_0\) alone does not prove that infinitely many of those gaps are lit. Also, periodicity of each \(\mathrm{Lit}_p\) does not imply a common period for their infinite union.

**PROVED — two independent difficulties remain.** The band modulus depends on \(p\), which is not controlled by the reflex count, and on chord widths, which are not controlled by that count either. Changing horizontal dimensions also changes the vertical-band arithmetic.

**CITED — Theorem R.** In the specified unit-lattice parity-factor setting, a run of height at least three excludes every nontrivial parity factor. It does not prove illumination. The source labels this proof unreviewed; see [d30 rigidity](<<context>/illumination-generalization-2026-11-06/fable/directions-2026-11-09/d30-rigidity-proof/rigidity.md>).

**PROVED — why normalization matters here.** Dilating a known dark room preserves darkness and creates arbitrarily tall runs. Its original coarse-lattice fold remains a darkness mechanism, but need not satisfy the parity-factor definition for the refined unit lattice: newly introduced non-A lattice points can map to regular points.

Thus applying Theorem R to a dilated presentation cannot justify “no canonical parity factor, therefore lit.”

**CITED — d16.** Every real dark pair implies the existence of a rational dark pair in the same room. No denominator bound follows. The review confirms the reduction with stated proof corrections; see [d16 review](<<context>/illumination-generalization-2026-11-06/fable/directions-2026-11-09/d16-review/review.md>).

**PROVED — consequence for reduction.** A geometry-only compression can leave rational endpoints with arbitrarily large denominators. To obtain a finite lattice-pair census from d16, the reduction must preserve integral marks after clearing denominators, or establish a separate denominator bound.

**3. PROVED / CITED — the required controls.**

| Control | Established input | What the proposed results do |
|---|---|---|
| P6 | **CITED:** \(W=28,r=12\), dark at \(g=2\); the source supplies witnesses at \(g=0,1,3,4,5,6\). | **PROVED:** No arbitrary gap deletion is asserted. Scaling and common-mesh compression preserve its darkness exactly. |
| 22-wall room | **CITED:** The census representative has dark marks \((1,3),(3,5)\), \(r=9\). | **PROVED:** Scaling preserves the dark pair. The chamber-shadow lemma does not turn partially open chamber sides into full doors. |
| d26 two-chamber family | **CITED:** \(r=2\), fully lit by d15; d26 records increasingly difficult shortest-path behavior. | **PROVED:** Neither local illumination nor phase matching supplies a uniform reflection or path-length bound. Large chambers with a unit bottleneck survive gcd normalization. |

**PROVED — P6 in detail.** In d30 coordinates its run is
\[
[2,3]\times[2,4],
\]
while the dark marks are \((1,0)\) and \((3,-2)\). Neither mark lies in the run interior, so the chamber-shadow conclusion does not concern this pair.

Moreover, the supplied lit gap \(g=1\) and dark gap \(g=2\) directly refute unrestricted lit-preserving insertion of one row. The lit gap \(g=3\) and dark gap \(g=2\) refute unrestricted dark-preserving enlargement. These are different assertions from direction-dependent periodic transport.

**CITED — scope of the P6 evidence.** “Dark only at \(2\)” is established in the listed range \(0,\ldots,6\); I do not promote that finite comparison to a classification of every positive height.

**PROVED — the 22-wall geometry check.** The square
\[
[0,2]\times[2,4]
\]
contains \(S=(1,3)\) and has two vertical reflecting sides. But each horizontal side is only partially open: the adjacent room connects through part of its width. It therefore lacks the full doorway required by the shadow theorem. Around \(T\), the analogous two-by-two chamber has the same issue after exchanging axes.

**PROVED — a stronger scaling stress test.** Dilate either known dark room by \(n\). A rectangular partition now has every side length at least \(n\), while the pair stays dark. Thus any wall-count-independent absolute-thickness theorem fails. The shadow theorem survives because it is a precise assertion about particular endpoint locations and actual wall segments.

**PROVED — the d25 arithmetic control.** In the supplied L-room,
\[
P=([0,8]\times[0,4])\cup([0,4]\times[0,8]),
\quad S=(2,2),\quad T=(6,2),
\]
every wall coordinate is divisible by four. Reflection in such a wall changes the relevant coordinate to its negative modulo four. Every reflected image of \(T\) is therefore congruent to \(S\) modulo four.

A two-step primitive lattice chain would require
\[
T'-S=2d,\qquad d\in\mathbb Z^2\text{ primitive}.
\]
Both coordinates of \(d\) would be even, a contradiction. Nevertheless, the horizontal segment from \(S\) to \(T\) is a valid four-step chain.

This is an obstruction to a proposed short primitive-chain mechanism, not darkness. The shadow proof permits arbitrary unfolding indices and makes no two-step assumption. See [d25 round two](<<context>/illumination-generalization-2026-11-06/fable/directions-2026-11-09/d25-astra/astra-round2.md>).

**CITED — d26 qualification.** The coordinator describes the near-dark family through numerical evidence, including increasing shortest-length/diameter ratios. I have not supplied an independent asymptotic lower-bound proof. Its full illumination follows separately from the reviewed \(r\le2\) theorem.

**4. PROVED — no resulting box bound; the exact obstruction.**

The missing implication is:

> From the existence of lighting paths in separate rectangular pieces, obtain one globally valid path with compatible direction, entrance phase, exit phase, and reflection sign through every required doorway.

**PROVED:** Orthogonal reflections preserve \(|v_x|\) and \(|v_y|\), hence the absolute slope throughout a trajectory. A chamber cannot reset the slope. In particular, “\(S\) illuminates \(U\)” and “\(U\) illuminates \(T\)” do not establish illumination of \(S,T\): concatenation ordinarily turns at the interior point \(U\).

**PROVED:** The local shadow theorem chooses a direction to satisfy one doorway. It does not establish compatibility with a second prescribed doorway. The band lemma preserves compatibility only modulo a period depending on that direction and the other dimensions. Theorem R removes a specified factor mechanism without constructing a path. None supplies the missing global compatibility statement.

**PROVED — what a sufficient reduction would need to say.** For the finite-census strategy, the useful conclusion is not “every dark room is physically small.” Scaling rules that out whenever dark rooms exist. It is:

\[
\begin{gathered}
(P,S,T)\text{ is an integer-marked dark room with }r\le8\\
\Longrightarrow
(P',S',T')\text{ is another integer-marked dark room},\\
r(P')\le8,\qquad P'\subset[0,B]^2.
\end{gathered}
\]

If such a computable \(B\) were proved, d16 and denominator-clearing dilation would reduce the real-pair target to finitely many lattice polygons and integral interior pairs in that box. A reduction preserving only the room lattice would not suffice.

**PROVED — derivation of the previously proposed \(11\times11\) box, conditional on rigidity.** This is not a new bound. A room with \(r\) reflex corners has \(r+2\) vertical walls, hence at most \(r+2\) distinct vertex x-coordinates. At most \(r\) of those coordinates are strictly between the extremes. Integral marks exclude at most two additional interior integer lines.

If the width exceeds \(r+3\), some interior integer line contains neither a vertex nor a mark. Its adjacent unit columns are identical, and the marks lie outside their open union. The proposed rigidity theorem would exclude darkness. Repeating in the other axis gives
\[
B=r+3\le11.
\]

**CITED:** Rigidity at \(r\le8\) remains unproved.

**PROVED:** Even if established, an \(11\times11\) box permits area up to \(121\); it is not covered by the existing area-20 census. The resulting finite check must also cover the endpoint class preserved by the reduction—preferably all integral interior pairs, without an unstated parity restriction.

**5. GUESSED — probability and next step.**

My probability is **25%** that a nonvacuous, computable reduction based on rectangular decomposition and exact phase matching can be proved at \(r\le8\). This estimate concerns a constructive reduction on normalized, marked rooms—not the vacuous existence of a bound if the universal illumination conjecture is already true.

**GUESSED — Next move [blocked: missing phase-matching estimate]:** Prove a two-door extension of the shadow lemma when both doorways have reflex endpoints. Retain one conserved slope and the exact phase congruences; allow the witness numerator to grow. The useful result would either guarantee a compatible crossing or identify an obstruction that can be charged to distinct physical reflex corners. Another fixed-direction cover would leave the present gap unchanged.

**CITED — execution record:** No discovery searches, enumerations, or computational trajectory checks were run. The computational-check allowance used was zero. Goal-tracker usage at completion: **94,369 / 100,000 tokens**, approximately **7 minutes 39 seconds**.