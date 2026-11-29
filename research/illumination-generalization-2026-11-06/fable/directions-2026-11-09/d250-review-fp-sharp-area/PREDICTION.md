# Predictions (written before each run)

Run 1, checks.py part A (stored FPDARK rows of d242/full-d237.rows.tsv):
- Only the II row has two interior marks. The IW and WW rows have wall marks and fall outside the note's scope; report them but don't score them.
- II row (R22): canonical Pi gives k=3, m=5, z=3, q=2, n=15, r=9. All identities hold. 3n = 45 = 5r, so equality.
- The edge involutions computed from cell geometry descend to Pi's blocks.
- The product of the two incident edge involutions equals the stored pole permutation (or its inverse) at each parity.

Run 1, checks.py part B (hand-written rooms, at most 12 cells):
- Every partition into two-cell blocks that is invariant under the four edge involutions has a partner map equal to a lattice symmetry of the room: an axial reflection or a half-turn. That symmetry preserves vertex parity.
- Asymmetric rooms (L-tromino-like, skew shapes) have no such partition.
