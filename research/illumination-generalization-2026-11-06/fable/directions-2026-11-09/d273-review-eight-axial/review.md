# d273 review: eight axial corners (Astra 3)

Snapshot: `snapshot.md` (sha256 dac6499392cc4a8d...), frozen copy of `qclass-closure/bbbb/eight-axial-corners.md`. Independent Opus reviewer, 2026-12-03. Coordinator reran `run.py` (with `chk.py`): exit 0, output in `rerun.log`, matches the report.

**Verdict: SOUND.** No failing step; three Low wording issues.

Checked: axial rays stop at reflex corners and can't first reach convex corners; chords through a mark are maximal and split pieces cleanly; with no reflex corner outside A every piece is a rectangle; disjoint crosses put S and T on corners of one rectangle (adjacent-corner case included); intersecting crosses put them at opposite corners; aligned marks use a smooth wall midpoint for one bounce; vertex hits, shared contacts, and shared chords handled.

Issues:
1. Low. The chord-splitting step needs a room without holes; strictly simple rooms meet this.
2. Low. "Touches S, since the crosses are disjoint" compresses the quarter-disk argument.
3. Low (follow-up note `one-hidden-reflex.md`, not the snapshot). It says the H=2 itinerary returns at a reflex corner; (1,-1) is a smooth wall point there and direction (5,-3) reaches T. Not used.

Novelty: nothing equivalent in RESULTS.md. Extends the unit-neighbor count of cert-a A' and d105 to first contacts at any distance and real coordinates, with no fold. The opposite-corner case is rectangular visibility (Overmars and Wood, about 1988; reviewer's guess, not searched).

Scope: any dark pair has r >= |A|+1. At r <= 8 this closes only |A| = 8. |A| can be 0 (L room). The route needs: a dark pair has at least 9-|A| reflex corners not hit by the eight axial rays; at |A| = 0 that's the full W <= 20 problem. Next base case: one unhit reflex (covers |A| >= 7); one-hidden-reflex.md shows it can't be proved inside the central piece.

Ran (exact Fractions, 0.004 CPU-s, no searches): lit 14-wall room (H=3, 4): |A|=4, one unhit (1,1), path reaches T. R22: |A|=4, unhit (1,-2), (1,-1), (1,1), (3,1), (4,1); same central piece and contact cells. Aligned 20-wall check: |A|=8, direct hits (1,0), bounce at (3,1) reaches T. L room: |A|=0, direct hits (2,2), floor bounce at (5/2,0) reaches T.
