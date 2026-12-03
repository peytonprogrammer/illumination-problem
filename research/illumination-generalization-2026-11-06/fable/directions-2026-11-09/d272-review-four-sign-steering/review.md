# d272 review: four-sign steering (Astra 3)

Snapshot: `snapshot.md` (sha256 7cb9acd111689239...), frozen copy of `qclass-closure/bbbb/four-sign-steering.md`. Independent Opus reviewer, 2026-12-03. Coordinator reran `steer.py`: exit 0, output in `rerun.log`, matches the reviewer's report.

**Verdict: SOUND.** No gap in the theorem or proof. Issues concern scope.

Checked: hypotheses well defined (each modulus divides both d_x and d_y; pairwise coprime); axis scaling commutes with axis-parallel reflection; strip shears have constant derivative and fix all vertex lifts; the shift invariant m*L_h*s_y/h mod L_h matched exact computation at every step; unit conditions keep marks off grid lines, walls, and seams; the h+ and h- powers steer the two marks independently (rounding sum < 1/2); final segment inside an open square avoids vertices; inverse affine map preserves the forbidden set.

Issues:
1. High (scope, not soundness). Needs four pairwise coprime moduli dividing gcd(d_x, d_y), each larger than L_h or L_v. So gcd(d_x, d_y) has at least four distinct prime factors. With d_x = d_y = 1 (the G1 residue) nothing is covered.
2. Medium (scope). "Room-uniform" means one formula, not a bound in W. L_h is unbounded in W (5040 on the 20-wall staircase). No room or wall count closes.
3. Low. The theorem doesn't use parity; it also lights equal-parity pairs that meet the hypotheses.
4. Low. "Greater than one" is redundant.
5. Low. The necessary condition min g(eps) <= 2 max(L_h, L_v) is correct and trivial when d_x = d_y = 1.
6. Low. Side-section arithmetic checked by hand: correct.

Exact scope: on the normalized grid, rescaled by the wall gcds, two distinct interior lattice marks are lit if four pairwise coprime moduli dividing gcd(d_x, d_y) meet the four congruences, unit conditions, and both strict inequalities. Removes part of the coarse-wall part of G1. Proves nothing about unit-wall-gcd pairs.

Ran: `steer.py` (exact Fractions, under 1 s CPU) on the note's 9-column 20-wall staircase (L_h = L_v = 5040). Control 1 (k = 8 family): both marks reach tile (0,8) in 2 steps, worst error 0.016. Control 2 (moduli 3^8, 5^8, 7^8, 11^8, all g(eps) = 1, grid gcd 1): 16 steps, worst error 0.292. The pulled-back billiard path (length about 10^28) was not traced; legality rests on the affine-automorphism argument, checked by hand.
