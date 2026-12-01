Advances: T10, mask 8052. The two horizontal launches can both miss arbitrarily close to the recorded passage collapse. The argument is symbolic and unreviewed.

## Endpoint offsets on the existing chart

Use the [compact proof's coordinates](README.md). Write ρ for the source's distance from the roof, τ for the target's distance from the floor, and H for the passage height. Keep the horizontal room dimensions and the terminal heights P,R fixed for the moment.

Consider a path with one passage crossing that stays out of the right extension. Let b be its total horizontal travel before entry and a its horizontal travel after exit. For the two launches the travel pairs (a,b) are (A,B) and (A,B+2x_S). Additional terminal side reflections give other travel pairs.

In the common vertical unfolding choose gate heights E and F, with |E|<H and |F−H|<H. Write V and Z for the terminal images. Since E=V+bλ and Z=F+aλ, every legal winding satisfies

    |aV+b(Z−H)| = |aE+b(F−H)| < H(a+b).                       (1)

This uses the full open gate intervals. A violation rules out every middle winding and both vertical launch signs for that travel pair.

Take rational horizontal data and rational P,R, and put g=gcd(aP,bR) in common units. Write aP=pg and bR=qg. The source images are odd multiples of P plus or minus ρ. The target images relative to the shared roof are odd multiples of R plus or minus τ. Thus the possible offsets modulo 2g have the form

    (p+q)g ± aρ ± bτ.

Now fix any finite nonempty list of positive travel pairs, indexed by i. Its values gᵢ are positive. Choose positive rational parameters successively with

    ρ < minᵢ gᵢ/(3aᵢ),
    τ < minᵢ aᵢρ/(2bᵢ),
    H < minᵢ aᵢρ/[2(aᵢ+bᵢ)].

Each choice can be arbitrarily small. For all four signs, |±aᵢρ±bᵢτ| lies strictly between aᵢρ/2 and gᵢ/2. For even pᵢ+qᵢ its distance from the zero residue is therefore greater than aᵢρ/2. For odd pᵢ+qᵢ that distance exceeds gᵢ/2. In either case it exceeds H(aᵢ+bᵢ), contradicting (1) for every image. The same three choices block the entire finite list.

## Why this happens at the recorded face

One can keep the recorded sequence's rational horizontal data and terminal heights at each integer index, using the normalized vertical units. Independently decrease ρ, τ and H by the preceding inequalities, also taking each below the reciprocal of the index. Keep the original horizontal data, including the source abscissa. Set

    y₀=0,  y₁=R−H,  d=H/4800,  e=4799H/4800,
    y₂=y₁+d,  y₃=R,  y₄=y₁+P,  y_S=y₄−ρ,  y_T=τ.

Take H+max(ρ,τ)<min(P,R) to preserve the strict mark placement. The vertical span is P+R−H and tends to one. Renormalizing preserves every chord. The room tends to the same two rectangles, the same connecting segment and the same marked endpoints. Moreover dX/(e x₃)=1 throughout. Here the vertical center test's tolerance is (13+5/4799)/17<1, while the distance from any even integer to an odd integer is at least one. That test also supplies no chord. This last calculation concerns only the sufficient vertical center test.

All inputs can be rational, so independent axis dilations give lattice rooms and lattice marks. The original sequence with its original shrinking rates still has the previously proved chord.

For a fixed bound on terminal side reflections there are finitely many (a,b): the source travels B or B+2x_S modulo twice the left width, and the target travels A or 2w−A modulo twice the right width. Restricting the count bounds the nonnegative period multiples. Therefore no fixed bound of this kind suffices in a whole neighborhood for paths that cross once and avoid the extension. Horizontal-wall reflections inside either chamber or the passage can be arbitrarily numerous in this conclusion.

**What stays open.** The two endpoint distances do not eliminate simultaneous misses. An illumination proof here must also allow unbounded terminal side travel, repeated passage crossings, or entry into the right extension. This test does not determine whether the constructed pairs are lit.
