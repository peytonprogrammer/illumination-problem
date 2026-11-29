# d249 predictions (written 2026-11-28 16:09 HST, before any run)

Advances: L1 (connectivity half: which sheet moves the pure-braid orbit can realize). No lemma is claimed.

## Idea

The doubled room is a genus-0 cover of the pillowcase with monodromy tuple (g_a, g_b, g_c, g_d). Lighting directions are the pure-braid orbit of that tuple (d0 dictionary, d61). The set of all tuples with the same group, the same conjugacy classes and product 1 is the Nielsen class. The orbit sits inside it.

Question: is the orbit the whole Nielsen class? If it is, "some direction joins S to T by a two-step chord" becomes "some factorization with these cycle types has the joining 2-cycle". That is a question about planar maps, with no geometry and no area in it. Block systems would be the only obstruction, as the certificate says.

Payoff sentence: if the orbit equals the Nielsen class on small rooms, it changes the decision to brief Astra on a constructive route for connectivity (build the factorization). If the orbit is a small part of the class, it resolves that this route needs further invariants, and the run names them.

Prior work: d61 (Lemma FC, one state at a time), d219 (mod-4 cocycle), d220 (giant monodromy). grep of RESULTS.md and bbbb/ for "Hurwitz space", "Nielsen class", "lifting invariant", "constellation", "planar map", "dessin": no hits. "Hurwitz" appears only as Riemann-Hurwitz and Hurwitz's approximation theorem.

Scope: five named rooms with at most 7 cells (the 10-wall staircase and four rooms from c3_le12). Exact orbit enumeration and exact class enumeration. No ray, direction or room search.

- H1 (55%): in every tested room with primitive cell group, the pure-braid orbit is the whole Nielsen class.
- H2 (80%): the orbit is at least half of the class in every tested room.
- H3 (70%): the cell group is the full symmetric group in every tested primitive room.

Stop result: orbit under half of the class in most rooms. Then the factorization route has no advantage over the orbit itself, and the route closes.

## Scope amendment (written 2026-11-28 16:10 HST, after the staircase result, before any other room)

c3_le12 holds only three rooms with at most 7 cells, all with 8 walls. Rooms now: the staircase, those three, and the first 8-cell room in the list at W = 10, 12, 14 and 16. Eight named rooms. The staircase result (orbit = class, 72 of 72, group A5) was seen before this amendment. Predictions H1 to H3 are unchanged.
