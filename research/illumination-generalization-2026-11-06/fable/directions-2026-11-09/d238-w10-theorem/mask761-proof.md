Advances: T10, pyramid. Every pair of distinct interior points in every real realization of mask 761 is lit, including all lattice placements.

**Claim and scope.** A vertical or horizontal one-pass chord lights the last open position type for all positive real gap lengths, including wb ≤ ud. The other position types have certificates in [d169, Theorem 3](../d169-review-d15r3/review.md). Its [open list](../d169-review-d15r3/checks.log) gives exactly one entry for mask 761, ((1,7),(5,3)).

Read the four rows from bottom to top. Their widths are w, V, u, w, where 0 < w < u < V. Put their boundary levels at −q, 0, h, h+d, h+d+f. In this frame (1,7) denotes S=(x,h+d+a) with 0<x<w and 0<a<f. Position (5,3) denotes T=(z,h−b) with u<z<V and 0<b<h. These are the coordinates used by [onepass.py](onepass.py). The [d259 review](../d259-pyramid-search/review.md) gives the snapshot verdict SOUND WITH GAPS and verifies the arguments incorporated here.

**Gate coordinates.** Use local widths w,u, local longitudinal travels a,d,b, and L=d+b, D=a+L. Start in the image s=σx+2kw, aim at z+2ui, and subtract 2ui after the second gate. Linear interpolation gives
```
DE = Ls + a(z+2ui)
DF = bs + (a+d)z − 2bui.
```
**Vertical chord legality.** Suppose |E|<w and |F|<u. At the first gate the width-w and width-u folds both send E to |E| with the same outgoing velocity. At zero the ray reflects on the common straight left wall. The strict bound excludes the reflex at x=w. At the second gate, subtracting the full period 2ui preserves position and velocity. The width-u and width-V folds agree on (−u,u), excluding the reflex at x=u. The final segment from F to z stays in (−u,V). It can reflect at x=0 and reaches the actual target z. Between gate levels, all wall contacts occur inside straight sides.

**Horizontal chord legality.** Sweep from T to S. Substitute (w,u,x,z,a,d,b)=(h,U,h−b,U+a,z−u,u−w,w−x), where U=h+d uses the original coordinates. The sufficient windows are |E′|<h and 0<F′<U. At the first gate both folds agree on (−h,h). Zero is a smooth floor contact, and the upper reflex at h is excluded. At the second gate both endpoints are reflex. The strict positive window avoids both and puts F′ in the unreflected middle band. The last segment joins F′ to U+a inside (−q,U+f), since 0<a<f. These windows can omit legal chords. The proof uses them only to certify hits.

**Four necessary inequalities for simultaneous failure.** Write R=(dz−2ubi)/L. Then F=R+bE/L. For fixed i,σ the source windings space E by 2wL/D. Varying i spaces R by 2ub/L. These statements already hold with the actual terminal image.

1. Necessarily wb>ud. Otherwise choose R nearest zero, then E nearest zero. We have |R|≤ub/L, |E|≤wL/D<w and |F|≤ub/L+bw/D<u.
2. Necessarily a<L. Again choose |R|≤ub/L. The allowed E interval is the intersection of (−w,w) with the interval of radius uL/b centered at −RL/b. Both intervals contain zero because |−RL/b|≤u<uL/b. Their intersection length is at least min(2w,2uL/b,w+ud/b)>w. If a≥L the spacing is at most w.
3. Put L′=u−x, b′=w−x, d′=u−w, D′=z−x. Necessarily D′≤2L′. In the horizontal sweep choose R′ in [0,U]. If d′≥b′ the row spacing is at most U. Otherwise i=0 works because a<L<h+d=U and d′<b′. The allowable E′ interval then has length at least h: the second gate pulls back to an interval of length UL′/b′>h whose closure contains zero. Clipping to (−h,h) retains at least h. If D′>2L′ the source spacing is strictly below h.
4. Necessarily d′≤3b′. Otherwise b′/L′<1/4. Choose R′ nearest U/2, then E′ nearest zero. The deviation from the center is ≤Ub′/L′+hb′/D′<(U+h)/4<U/2. Also |E′|≤hL′/D′<h.

**Finite contradiction.** Under these four necessary inequalities, eight vertical witnesses suffice. In (i,k,σ) notation use (0,k,+1) for k=−5,−4,−3,−2, and (i,k,−1) for i=0,1 and k=−1,0. The linear certificate proves that at least one passes strictly.

Use X=(x,w−x,u−w,z−u) and Y=(a,d,b,h−b). Every gate margin and every assumption below is bilinear. Replace each product XᵢYⱼ by an independent positive real pᵢⱼ. Impose (1) as written, (2) multiplied by u, (4) multiplied by b, and (3) multiplied separately by each positive Yⱼ. The last four constraints are (X₁+X₂−X₃)Yⱼ≥0, indexing from zero. Every actual room gives a feasible product table for these assumptions if both lists miss. Dropping the product identities enlarges the feasible set.

For each witness assert that at least one of wD±DE, uD±DF is nonpositive. The resulting rational linear-real formula is unsatisfiable. Thus no actual room can satisfy all eight misses and the necessary inequalities. This is a proof by finite arithmetic, with no sampled rooms or algebraic-number approximation.

**Reproduction.** Start in either the proof directory (d238) or the review directory (d259). Use Python with cvc5 1.4.2 and z3-solver 5.4.1. The generator writes `mask761.smt2` in its working directory. Run it in a temporary directory to preserve the stored certificate.

```sh
proof_dir=$(cd ../d238-w10-theorem && pwd)
(
  cd "$(mktemp -d)" || exit 1
  python -B "$proof_dir/verify_761.py" &&
    cmp mask761.smt2 "$proof_dir/mask761.smt2" &&
    python -c 'import z3; s = z3.Solver(); s.from_file("mask761.smt2"); print(s.check())'
)
```

The generator checks the cvc5 proof. The comparison verifies byte-for-byte agreement with the stored certificate. Both solvers report `unsat`. The [review log](../d259-pyramid-search/review_checks.log) records 27 passing checks.
