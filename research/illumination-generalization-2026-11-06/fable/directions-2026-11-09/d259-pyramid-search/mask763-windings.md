Advances: T10, pyramid. Mask 763, one-pass witness size.

**Prediction before testing.** Moving the lower opening of the 6131 vertical-miss family to u should preserve its vertical miss. I expect every horizontal witness to require growing winding counts in both its first and its second column. I predict the named p=24 horizontal chord still works because the two middle cross sections have the same roof through its first roof contact.

### Gate split and a necessary inequality

The four row widths from bottom to top are u,V,u,w. The row boundary levels are −q,0,h,U,U+f, with U=h+d. The marks are S=(x,U+a), T=(z,h−b) in the strict [761 placement](../d238-w10-theorem/mask761-proof.md). The complete vertical sweep is unchanged. A joint miss therefore requires wb>ud and a<d+b<U.

For the leftward sweep from T set A=z−u, B=w−x, C=u−w, L=B+C, D=A+L, M=U+q, Z=U+a. At x=u the floor and roof open together. At x=w only the roof opens. Take integers i,k and let v=h−b+2hk. The developed line from v to Z+2Mi gives signed crossings

    E=(Lv+A(Z+2Mi))/D,
    R=(CZ−2MBi)/L,    F=R+BE/L.

Use 0<E<h and −q−M<F<U. The first window avoids both reflex corners. For −q<F<U the final leg goes straight from F to Z. For F<−q it reflects once at the common floor −q. At F=−q the floor is smooth through the gate. In the entire window the middle and terminal folds agree at the gate. The folded starting height is below U. The rest of the final leg stays below U+f because Z=U+a<U+f. These are sufficient windows.

**A joint miss requires D≤4L.** Suppose D>4L. At fixed i the k-spacing of E is 2hL/D<h/2.

- If C<B/2, set i=0 and choose 0<E<h/2. Then F=(CZ+BE)/L>0. Also F<U because E<U−aC/B, using a<U.
- If C≥B/2, choose R nearest −q−Bh/(2L), at distance at most MB/L. Then choose E nearest h/2, so 0<E<h. Now |F+q| < (M+h/2)B/L < M because M>h and L≥3B/2. In this branch D>2L already suffices.

Thus wb>ud, a<d+b, and D≤4L are necessary for a joint miss. Wherever D≤2L and C≤3B also hold, the reviewed 761 solver certificate applies unchanged: its hypotheses then hold on any putative joint miss, and its eight *vertical* witnesses are identical. I regenerated the [certificate](../d238-w10-theorem/mask761.smt2) in a temporary directory. It matched byte for byte, and cvc5 and Z3 both returned `unsat`.

### Why fixed winding indices cannot suffice on the full chart

Take p≥11 integral and set

    w=p, u=2p, V=32p, q=2, h=9, d=1, f=2,
    x=p−1, z=16p, a=1, b=8.

This places the floor opening at u. The vertical list is empty for every p. Its three visited rows and marks agree exactly with the [proved vertical-miss family](transfer-6131.md). Here B=1, C=p, L=p+1, D=15p+1. The horizontal construction above proves lighting at **every** p, since D>4L.

Every horizontal one-pass witness, including witnesses using arbitrary terminal images, has absolute slope greater than 1. It must rise from height strictly below U at x=w to height U+1 at x=w−1. The upper endpoint at x=w is reflex. Over length 1 its vertical displacement is at most its absolute slope, even with reflections. In the first column the travel is 14p and the height is 9. In the middle column the travel is p and the height is 12. Unfold each visit: wall images have spacing equal to the column height. Strictly more than k spacings of transverse travel crosses at least k wall images in the open visit. Thus every witness has at least floor(14p/9) reflections in its first column and floor(p/12) in its middle column. Full winding counts in both visits grow without bound.

**One named room.** At p=24 the bottom-origin arguments for [onepass_masks.py](onepass_masks.py) are `763 24,24,720 2,9,1,2 23 13 384 3`. I tested only the prescribed displacement (−361,376) from (384,3). It crosses x=48 and x=24 at native ordinates 3957/361 and 4317/361 and ends at (23,13). Exact folding gives 38, 2, and 0 reflections in the three columns. There was no parameter sweep.

**Stop scope.** This family meets the stop rule for dimension-independent lists of actual winding witnesses. Nearest-progression selection handles the same family with a fixed arithmetic rule. The lower bound therefore does not preclude a finite solver certificate for the residual after such selection. In the notation above the residual obeys the three necessary inequalities and either C<B/2 with D>2L, or C>3B with D≤2L. To see this, for C≥B/2 apply the sharper second branch, and for C≤3B use the 761 certificate whenever D≤2L.
