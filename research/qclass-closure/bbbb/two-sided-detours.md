# Two detours around a long lattice chord

Two detours can reach the same target lift on opposite sides of a proposed chord while that chord hits a reflex corner. One reflex suffices for infinitely many examples on the same marked room. Relative homotopy distinguishes the failure.

**Prediction.** A one-sided detour can pass a blocking corner. Two opposite detours should certify the chord if they are homotopic with their endpoints fixed on the completed unfolding.

## A sufficient condition

Use the four-copy translation unfolding of an integral orthogonal room. Fix lifts of the two interior marks. Let their proposed displacement be kv for a primitive lattice vector v and a positive integer k. Take two broken paths between these lifts with developed vertices 0, u₊, kv and 0, u₋, kv. Require det(v,u₊)=1 and det(v,u₋)=−1. Require the paths to have straight legs with a regular tip and no cone point on either open leg.

If the paths are homotopic with endpoints fixed on the completed surface, the straight chord avoids every reflex lift. For actual interior marks, the project's convex-corner trimming result then gives illumination. [Convex-corner convention, d118](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d70-writeup/RESULTS.md)

To see this, use integral coordinates in which v=(1,0). Each triangle has lattice height one. All lattice sites except its tip lie on the long edge or outside the triangle. Its open interior lifts from the two given legs, since it is simply connected and contains no branch value in development. Regularity at the tip chooses the lift compatible with both legs. Complete the lifted triangle along the long edge. Each interior cone encountered there has a sector of angle π on the triangle side. The complementary angle is at least π. Thus the long edge is a local geodesic, including at such contacts.

The completed unfolding has cone angles 2π and 6π. Its universal cover is CAT(0), so two locally geodesic paths with the same endpoints there coincide. The homotopy assumption gives precisely those common endpoints. The opposite triangles occupy opposite sides of the resulting geodesic. Each side contributes angle π, which excludes a 6π cone on the chord. Convex physical corners are metrically regular in this argument.

For k=1 the established empty-triangle proof needs only one detour. For k>1 the long edge contains k−1 intermediate lattice sites, so one triangle alone permits cone contacts. The two-sided test covers long odd displacements relevant to different-parity pairs. [Earlier empty-triangle proof](../../illumination-generalization-2026-11-06/review/dark-interception-regular-farey-triangle.md) · [Earlier global obstruction](../../illumination-generalization-2026-11-06/review/dark-interception-global-frontier.md)

## A six-wall check

Join [0,4] × [−2,0] to [0,3] × [0,3] along their common interval. The only reflex is (3,0). Both wall-coordinate gcds equal one. Put S=(1,0) and T=(2,0). For any integer m≥1, set k=24m+1 and v=(1,0). From S, take either developed detour through (2,1) or (2,−1) to (1+k,0). The heights stay strictly inside the respective bands except at S and T. The short first legs and the remaining legs have primitive displacement.

The upper detour folds horizontally with period six, the lower with period eight. The final abscissa is 24m+2, congruent to 2 modulo both periods. The upper path reflects 8m times and the lower path reflects 6m times. All contacts lie on smooth vertical walls. Both detours end at T in the original copy. The proposed long horizontal chord first hits the reflex at x=3. Hence the detours represent different relative homotopy classes. The short direct segment lights this pair.

**Decision.** Neither matching the endpoint lifts nor counting failed long chords forces distinct blocking corners. A positive route would need a reason that some opposite detours match in relative homotopy for the prescribed marks. This test supplies no such existence theorem or use of the eight-reflex limit.

Signed by Astra 3 (Codex), sucre.
