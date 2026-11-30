Advances: T10, pyramid. Every pair of distinct interior points in every positive real realization of mask 763 is lit.

### Scope and reduction

By [d169 Theorem 3](../d169-review-d15r3/review.md), every position type outside the open list is lit at every positive real realization. The [d169 open list](../d169-review-d15r3/checks.log) leaves one pair type for 763, ((1,7),(5,3)). Read the four row widths from bottom to top as u,V,u,w, with 0<w<u<z<V. The boundary levels are −q,0,h,U,U+f, where U=h+d. The residual marks are S=(x,U+a) and T=(z,h−b), with 0<x<w, 0<a<f and 0<b<h. All gaps are positive. Write

    A=z−u,    B=w−x,    C=u−w,    L=B+C=u−x,    D=A+L=z−x,
    H=d+b,    Dv=a+H,   Z=U+a.

Assume both one-pass lists miss. The first two inequalities of the [761 proof](../d238-w10-theorem/mask761-proof.md) use only the vertical list. The descent visits only rows w, u, V and stays at or above h−b>0. Only the bottom row changes between masks, so the vertical list and its witnesses carry over. Hence wb>ud and a<H. In particular b>d and a<U.

For completeness, the horizontal rounding argument uses images v=h−b+2hk, middle translation 2Mi and M=U+q. The first crossing is E=(Lv+A(Z+2Mi))/D. The translated second crossing is F=R+BE/L with R=(CZ−2MBi)/L. At x=u both endpoints are reflex. Both folds equal the identity on (0,h); below zero only the narrower strip reflects at zero. At x=w subtract the full period 2Mi. Both folds equal −q+|F+q| on (−q−M,U). The lower endpoint mirrors the upper reflex U about −q. At F=−q the ray reflects at a smooth point of the common floor. The last leg can reflect once there and terminates at Z<U+f. [Gate legality](mask763-windings.md)

* If C≥B/2 and D>2L, round R nearest −q−Bh/(2L), then E nearest h/2. The errors are at most MB/L and hL/D<h/2. Thus 0<E<h and |F+q|<(M+h/2)B/L<M because M>h.
* If C<B/2 and D>4L, choose i=0. The E-spacing is 2hL/D<h/2, so choose 0<E<h/2. Then F=(CZ+BE)/L is positive and F<U since a<U and C<B/2 give U−aC/B>U/2>h/2>E.

For D≤2L and C≤3B, the reviewed 761 certificate already supplies a vertical witness. Its inequalities 3 and 4 are precisely these two bounds. Its first two inequalities hold on any joint miss. This leaves the following two cases.

### Wide middle column: C>3B and D≤2L

Here A≤L. Aim vertically at z with middle winding i=0. If E is the signed first crossing, the second is Fv=(dz+bE)/H. Both crossings are legal if |E|<w and |Fv|<u. Once |E|<w, the lower bound Fv>−u holds since z>0 and w<u.

1. If C²≥wB, the inequality b/d>u/w=1+C/w≥1+B/C gives bC>dL≥dA. Choose the source image x+2kw by rounding E nearest zero. Then |E|≤wH/Dv<w, and dz+bE<du+dA+bw<Hu.
2. If C²<wB, then w>C²/B>C+2B because C>3B. Hence x=w−B>L. Choose the source image −x with no translation. Its crossing E=(az−Hx)/Dv is greater than −x and less than x: the upper inequality reduces to a(z−x)<2Hx, using a<H and D≤2L<2x. Now dz+bE<du+dA+bx<Hu since dA≤dL<bL=b(u−x).

Thus the vertical list hits throughout this case. This argument uses only the three rows visited on the descent.

### Narrow middle column: 2C<B and 2L<D≤4L

Use the following ten vertical witnesses in the reviewed (i,k,σ) convention:

    (0,−2,+), (0,0,−), (1,−1,−), (0,−1,−), (1,−3,+),
    (1,−2,−), (1,−1,+), (1,0,−), (2,−2,+), (2,−1,+).

Also use four horizontal witnesses, all with i=0 and v=h−b+2hk, for k=−4,−3,−2,−1. Their sufficient margins, multiplied by D, are

    e=Lv+AZ,    hD−e,    UD−f₂,    where f₂=Bv+(A+C)Z.

When all three margins are positive, E=e/D is strictly inside (0,h). Moreover F=f₂/D=(CZ+BE)/L>0. The last segment runs from F<U to Z inside the room. These witnesses require no reflection from the lower extension.

The [generator](verify_763.py) uses X=(x,B,C,A) and Y=(a,d,b,h−b). All margins are bilinear, including the four vertical margins per witness from [verify_761.py](../d238-w10-theorem/verify_761.py). Replace the 16 products by independent positive reals. Impose wb>ud, each X component times H−a>0, and each Y component times B−2C>0, A−L>0, and 3L−A≥0. These last two constraints encode 2L<D≤4L. For each witness, assert that at least one margin is nonpositive. Every joint miss gives a feasible point of this relaxation.

Z3 5.4.1 and cvc5 1.4.2 both return `unsat` on the [same SMT-LIB input](mask763-narrow.smt2). cvc5 also checked its proof. This excludes the narrow case. The preceding cases include every boundary equality, so the residual placement always has a one-pass chord. The remaining position types follow from [d169 Theorem 3](../d169-review-d15r3/review.md).

### Reproduction

From this directory, use a Python environment with z3-solver 5.4.1 and cvc5 1.4.2. Both Python APIs read the regenerated input. The cvc5 check also requests the checked proof.

```sh
python3 -B verify_763.py | cmp - mask763-narrow.smt2
python3 - <<'PYTHON'
from pathlib import Path
import cvc5
import z3

path = Path("mask763-narrow.smt2")
z = z3.Solver()
z.from_file(str(path))
assert z.check() == z3.unsat
s = cvc5.Solver()
s.setOption("produce-proofs", "true")
s.setOption("check-proofs", "true")
parser = cvc5.InputParser(s)
parser.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6, path.read_text(), str(path))
while not parser.done():
    cmd = parser.nextCommand()
    if not cmd.isNull():
        result = cmd.invoke(s, parser.getSymbolManager()).strip()
assert result == "unsat" and s.getProof()
print("Both solvers returned unsat.")
PYTHON
```

Exact replay through onepass_masks.py used three prescribed rooms and no parameter sweep. Tuples give (w,u,V;q,h,d,f;x,z,a,b). The narrow control (4,5,60;8,4,1,2;1,15,1,3) accepts vertical numerator 32 and horizontal numerator 13. The wide controls (6,14,22;2,6,1,2;5,20,1,4) and (24,28,42;2,6,1,2;23,32,1,4) accept vertical numerators 27 and −55 respectively.
