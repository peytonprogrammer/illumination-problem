**PROVED — the direct Apisa–Wright conclusion becomes vacuous here.** The torus projection already collapses every same-class lattice pair, and both endpoints are periodic. A useful analogue must recover a **separating parity factor**, which is substantially stronger.

**CITED — scope correction.** [d2-review](<context>/illumination-generalization-2026-11-06/fable/directions-2026-11-09/d2-review/review.md) excludes one common separating parity factor at \(r\le8\). It explicitly leaves per-class factors and general rigid-factor mechanisms open. Calling every such mechanism “a fold” would overstate the exclusion.

**1. CITED — the precise non-torus input.** Apisa–Wright’s Theorem 1.2 supplies **finitely many periodic points**. Their proof uses this in:

- **Theorem 2.8:** add those points to the zeros, obtaining a finite set \(\Sigma'\). A shortest saddle connection between points of \(\Sigma'\) forces marking slopes to be \(\pm1\).
- **Lemma 2.10/Sublemma 2.11:** finitely many separatrix germs bound the size of an enlarged marking. A maximal marking then defines an equivalence relation and a half-translation quotient.
- **Lemma 2.13:** the same slope restriction controls irreducible markings with more points.

Theorem 3.6 combines this machinery with Lemma 3.8. The latter’s blocking/deformation observations survive; the covering conclusion needs the preceding machinery. See [the proof, §§2–3](https://arxiv.org/pdf/1708.03411).

**PROVED — why small \(r\) does not repair that input.** On a square-tiled surface, rational-coordinate points form a dense periodic set: after fixing their denominator, affine images occupy finitely many positions in the finitely many squares. There is therefore no positive shortest distance between all periodic points. This fails already on a torus with no zeros.

Thus the issue is neither absence of nonperiodic points nor simply rank one. It is the loss of a **finite exceptional set and the resulting local-isometry rigidity**. For lattice endpoints, Theorem 3.6’s periodic alternative would include every pair.

**2. PROVED — the finite replacement exists, but does not supply rigidity.** Let \(C\) contain all physical corner lifts, including removable singularities. Polygon darkness means every segment between the two endpoint lift sets meets \(C\); a minimal blocker may be a proper subset of \(C\).

Use the affine group preserving \(C\), with its finite action on rational marked configurations. The derivative group alone requires lift choices. For lattice marks this action is finite; arbitrary real marked configurations need not have finite or closed orbits.

Equivalently, use the finite modular orbit of the marked square-tiled surface. Every possible joining segment has rational direction. Sending that direction horizontally reduces illumination to a finite horizontal visibility test in some orbit state.

*Proof.* An integer displacement becomes horizontal under an integral unimodular matrix. Fixed-degree square gluings with fixed rational markings have finitely many permutation descriptions.

**PROVED — two distinctions matter.** First, a partition invariant under this affine action need not define a surface cover. Covers require a congruence for the **pillowcase monodromy**, together with the appropriate compatibility with the room involutions. Second, transporting the Klein-four endpoint fibres requires tracking all lifts; an arbitrary affine map need not preserve those fibres as room fibres.

**GUESSED — the useful finite analogue.** For strictly simple room doubles with \(r\le8\):
\[
\text{no horizontal visibility witness in the marked modular orbit}
\Longrightarrow
\text{a common separating parity quotient}.
\]
This is the desired theorem, not a consequence of finite orbit size.

**PROVED — the missing step is compatibility across directions.** Let \(\Omega\) be the pillowcase sheet set. For each non-A class \(x\), generate the finest monodromy-invariant partition \(B_x\) identifying both sheets of every transparent \(x\)-point’s 2-cycle. Its quotient has no regular point over \(x\).

The common parity partition is
\[
B_* = B_b\vee B_c\vee B_d.
\]
Turning absent visibility into separation by \(B_*\) is unproved. Its transitive closure combines identifications transported through different monodromy words. Those words need not describe one straight, corner-avoiding trajectory. Apisa–Wright obtains coherence from continuously moving points with slopes \(\pm1\); a finite orbit provides no replacement automatically.

**3. PROVED — what the small-zero hypothesis actually bounds.** Write \(n=\deg(DP\to PC)\), and let \(u\) count regular points over the four pillowcase poles. Summing cycle lengths gives
\[
4n=(r+4)+3r+2u,\qquad
\boxed{u=2n-2r-2}.
\]
Thus \(r\le8\) bounds singularities but not transparent points, degree, or finite-orbit size. Orthogonal L-shaped rooms can have arbitrarily long legs while retaining one reflex corner.

**CITED — the surviving quantitative leverage is conditional.** Once a nontrivial parity factor exists, [d2-review](<context>/illumination-generalization-2026-11-06/fable/directions-2026-11-09/d2-review/review.md) gives
\[
r=\delta z_N+t,\qquad s+2t=2\delta-2,\qquad z_N\ge2.
\]
Hence \(r\le8\) forces \(\delta\le4\) and the relevant transparent-point budget at most six. These inequalities constrain existing factors; they do not create one.

**PROVED — a correct cylinder certificate.** Two distinct endpoint lifts inside one embedded \(C\)-free cylinder illuminate: join appropriate lifts by a straight segment in its Euclidean strip. Regular points on opposite boundary components also connect through its interior. Merely placing both points on one boundary component supplies no such argument.

**CITED — known-room tests.** The 22-wall room has \((r,\delta,z_N,s)=(9,3,3,4)\). P6 has \((12,4,3,6)\), both over the staircase. Their folds prohibit every valid cylinder visibility certificate. P6 additionally refutes “a run gives illumination”; see [d30](<context>/illumination-generalization-2026-11-06/fable/directions-2026-11-09/d30-rigidity-proof/rigidity.md). Neither contradicts an explicitly \(r\le8\) lemma.

**4. GUESSED — first lemma to try: per-class amalgamation.** Prove that, for interior marks and \(r\le8\),
\[
B_b,\ B_c,\ B_d\text{ each separate all endpoint lift pairs}
\Longrightarrow B_*\text{ does too}.
\]
This is a concrete algebraic obstruction already isolated in [d10](<context>/illumination-generalization-2026-11-06/fable/directions-2026-11-09/d10-mechanisms/theory.md).

**PROVED — it needs geometry.** Partitions \(12|34\) and \(13|24\) each separate 1 from 4, while their join identifies everything. Monodromy invariance alone therefore cannot establish amalgamation. A proof must use the room involutions, planarity, or a reflex-corner charge. Even success would leave the separate visibility-to-certificate step.

**GUESSED — verdict:** this looks like a plausible finite combinatorial programme, but not a straightforward extension of Apisa–Wright. My probability that it yields “dark implies one separating parity factor” for \(r\le8\) is **35%**.