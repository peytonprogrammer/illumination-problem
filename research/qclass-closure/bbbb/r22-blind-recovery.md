Advances: L1, certificate converse control. The positions of R22's dark marks and the four cell moves recover its five fold blocks without input block labels or a block size.

### Prediction and controls

I expected the proposed separation to recover five triples for the dark interior pair and only singletons for a lit pair sharing its source. R22 has only two interior lattice marks. I therefore used a same-parity smooth-wall target as the lit control. A second, dark wall target controls for the endpoint type.

Use the 15 cell coordinates, in row order starting at zero, from the [d237 dark row](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d237-dark-examples-w22-26/astra/dark.tsv). Fix S=(−1,−2). For each target T, run the same calculation regardless of its known lighting verdict. No directions, rays, other rooms, or partitions are enumerated.

### The inverse test

Suppose a partition invariant under the four parity-labelled edge moves separates the two incident block sets. Then every cell at S must differ in block from every cell at T. Simultaneously applying the same edge move to both cells preserves that inequality. At an exterior edge the move fixes the cell. Let F be the union of the resulting unordered-pair orbits.

Any separating invariant partition can only merge pairs outside F. Include the diagonal in this complement. If the complement is transitive, it gives the coarsest edge-invariant partition separating the two incident sets. Indeed, it is then an invariant equivalence relation and it excludes every initial cross pair. This is conditional on the stated separation model. The geometric claim that darkness forces such a fold remains open.

The [canonical partition proof](cert-a.md) starts from equalities imposed by smooth off-class sites. This test starts at the other end, from inequalities imposed by the proposed separation. The distinction matters: it does not interpret a reflected pair of cells as another dark pair.

### Results

| T | Independent verdict | Orbit sizes of individual incident-cell pairs | Distinct pairs in F, out of 105 |
|---|---|---|---:|
| (1,−4), interior | Dark | 16 of size 90 | 90 |
| (1,0), smooth wall | Dark | 8 of size 90 | 90 |
| (3,−2), smooth wall | Lit | 4 of size 90 and 4 of size 15 | 105 |

The [d60 lighting table](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d60-fh-star-test/fh_star_wall_R22.json) uses coordinates (x+1,−y−2). Its source is (0,0), and the three targets are (2,2), (2,−2), and (4,0), respectively.

For either dark target the 15 complementary pairs form five disjoint triangles. Their cell triples are {0,13,14}, {1,7,10}, {2,8,9}, {3,5,12}, and {4,6,11}. The four cell moves permute these triples. On the quotient, the marked-parity corner move has cycle lengths 1,2,2. Each of the other three has lengths 1,1,3. This independently verifies the missing certificate condition. The reviewed implication from certificate to darkness now applies.

For the lit target, the complement contains only the diagonal. The singleton quotient retains off-class transpositions, so it fails that condition. Four of its eight individual cell choices would have suggested exactly the same triples as the dark pair. Testing every incident choice distinguishes the two wall targets.

**Limit.** This recovers the fold from geometry and a proposed separation. The ray-failure data alone did not generate the triples. If the cell group acts transitively on unordered pairs, every distinct-cell seed fills F immediately. The inverse test then supplies no chord, regardless of the true lighting verdict. This control gives no new implication from darkness to a fold in that branch.
