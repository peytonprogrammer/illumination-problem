# Busy-work audit, 2026-11-30

Window: 2026-11-29 00:10 to 2026-11-30 21:54 HST. BB marks bbbb.

## 1. Did a lemma move?

Yes: L1 at W = 10 (T10). Pyramid (d259) and Ferrers (d261) closed with explicit certificates. d263 closed the one-pass route for 8052. All three survive the 20:37 closure: they're effective and don't use degeneration lemmas.

L2, L3 and L4 didn't move. d265 mostly restates d16 Corollary 1 (RESULTS.md).

## 2. Work items (23)

- REAL, 7 (30%): pyramid; Ferrers; d263; d264 ray (withdrew a search); cover-table.md (stopped face-by-face work); the 19:48 audit and 20:37 close; the R34 kill of the atypical route.
- BUSY, 10 (43%): two-arm and nonflush checks; two first-principles passes; d257; repo and CI fixes; d260; d262; 8052 per-family notes; mechanism-audit.md and pinch-check.md; BB spin-dark-pair, general-pinch.md, r22-exceptional-orbit.md; commuting-moves tests on rooms Theorem S already lights.
- WASTE, 6 (26%): d258 (repeats d14); compactness route from d265; d266 (duplicates d18 Theorem B); d267 and d268 (existence-only payoff); d269 (one local box); d270, d271 and mark-boundary.md (claimed 98%, actual 1.7%).

Seven of 14 Opus reviews (d265 to d271) were WASTE.

## 3. Live tasks

(a) Astra 1, counting lemma. "d > f(s) implies lit", with d = 4 x area and s = 3r, is L1 in area form (d59 section 2(c)). Its counting step repeats BB l1-chord-count.md (closed 11-26) and d243, d245. The kill test is wrong: Lemma U bounds witness length, not existence (d59 Idea 2). The right kill is on file. d140 (reviewed) gives square-tiled surfaces with s = 3, unbounded degree and a dark pair. So any proof built only from square moves (Becker-Mosheiff, coset vectors) fails. A room-only proof needs the reflection structure (d141), which is the certificate route closed 11-27. commuting-moves.md doesn't cite d140.

(b) Astra 2, one more pitch. The d234 outsider note already dropped spectral gap, thick-part compactness and rigid points (d187). d59 section 1 found no applicable published theorem. Both of today's pitches died at d187 or a control. Accept "none".

## 4. Coordinator errors

- At 09:06 you called compactness "no prior use in the notes". d59 section 2(c) ruled it out on 11-18, and RESULTS.md lists it as a dead end. Cost: most of 11-30 for both Astras, and seven reviews.
- You launched d266 without checking d18, and d267 and d268 for an existence-only payoff.
- You priced payoffs before checking scope: d269 ("T10 goes up") and d271 ("98%").
- The d258 brief repeated d14. A .DONE marker sat unread for a day.
- You briefed your own guess, the counting lemma, with the wrong kill test.
- No dated stopping rule covers the six open T10 words after the 20:00 deadline.

## 5. Recommendation

Stop the counting lemma after one hand check against d140. Stop the pitch round and all non-effective orbit-closure work. Continue word-by-word T10 closure with rounding, certificates and d262, the only method that closed anything. Start with a word other than 8052, under a dated stopping rule.
