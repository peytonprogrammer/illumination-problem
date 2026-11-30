Advances: T10, pyramid. Three independent Codex review passes return SOUND for masks 763, 6131 and 5111.

**Theorem.** In a strictly simple orthogonal room with turn word LLLLRLLRLR, every pair of distinct interior points is joined by a legal reflected chord. The proof allows arbitrary positive real side lengths and real interior marks. This implies the lattice statement at every area.

### Scope and verdicts

Three same-model reviewers examined the three proof notes independently. One also checked that the common vertical argument uses the same three rows across masks. The other two reconstructed the horizontal folds, checked the rounding and boundary inequalities, and checked the finite remainders. The existing reviews cover [761](review.md) and [8051](review-8051.md).

| Mask | Result | What the reviewer checked |
|---|---|---|
| [763](mask763-rounding.md) | SOUND | Both remaining regions, the 14 witnesses, and the vertical argument for D≤2L used by 6131 and 5111. On 5111 the horizontal distance beyond u is t+A. |
| [6131](mask6131-rounding.md) | SOUND | Three fold origins, source sign, translation periods, terminal ordinate, interval lengths, and thresholds. The 22-witness remainder includes D=4L. |
| [5111](mask5111-rounding.md) | SOUND | Three folds, both lower-floor windows, all seven residual assumptions, and the 28 witness formulas. At q=6h the upper clipping bound still strictly exceeds 2h. |

The [d169 rank table](../d169-review-d15r3/review.md) supplies 1,266 of the pyramid's 1,273 position-type pairs. Its seven remaining rows are distributed 1, 1, 3, 1, 1 across masks 761, 763, 8051, 6131, 5111. These five proofs cover them. A room and its marks must undergo the same symmetry when entering the table's canonical frame.

### Why the shared-wall contact is legal

For mask 6131, the common physical folded ordinates in the three open gate windows are respectively

    |E|,     U−|F−U|,     −q+|G+q|.

Full-period translations leave both the position and the local fold unchanged. Inside each window, the two adjacent strips use the same function on a neighborhood of the developed crossing. At a kink the incoming and outgoing one-sided transverse velocities reverse, exactly as at a single smooth-wall reflection. The open endpoints exclude the opposing reflex corner and its mirror. After the last translation the developed endpoint is Z in the actual terminal strip. This clarifies the phrase “agree in transverse velocity” in the notes.

For 5111 the corresponding functions are h−|E−h|, −q+|F+q| and −q+|G+q|. The reviewers found no sign or endpoint error in either set of windows. The analytic bounds and finite certificates meet at the boundary ratios without leaving an uncovered equality.

**Exact control.** In the 6131 broad-floor frame, use polygon vertices (0,−1),(12,−1),(12,0),(16,0),(16,3),(14,3),(14,4),(7,4),(7,6),(0,6). Launch from (15,1) with displacement (−14,14). The d259 polygon tracer returns two contacts, (12,4) and (7,−1), then ends at (1,5). Both contacts occur exactly on a gate line. Changing only the displacement to (−14,−14/3) returns `corner` at (12,0), the reflex endpoint on the first control's roof-gate line. These were prescribed rays in one room.

### Certificate verification

Z3 5.4.1 and cvc5 1.4.2 each returned `unsat` on all three stored inputs during this review. cvc5 ran with proof checking enabled. The geometric checks establish that a positive witness represents a legal chord; the arithmetic excludes simultaneous failure of all witnesses in each finite remainder. No parameter sweep was run.

The reviewed proof snapshots and SMT inputs have these SHA-256 prefixes:

| Mask | Proof | SMT input |
|---|---|---|
| 763 | dfa31889f2c87442 | 8ffa6aec94e8e9b8 |
| 6131 | 342c83d596bb5b22 | 160981a8dc6d6c22 |
| 5111 | 9f670fe229cafb79 | 77cf2247bca3b57c |
