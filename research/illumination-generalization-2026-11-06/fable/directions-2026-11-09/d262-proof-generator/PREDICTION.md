# d262 prediction (written before any code, 2026-11-30)

Daniel approved building a proof generator on 2026-11-30 ("yes").

Goal: automate the one-pass chord certificates behind d259 and d261. The engine takes a room as a gap-grid polyomino with marks S, T on grid points. For each axis it builds the strip sequence and writes, for every witness (copy choice at each gate and at the target), the gate margins as bilinear forms in the horizontal and vertical gaps. A counterexample-guided loop asks a solver for a room in a given region where every current witness misses on both axes, finds a hitting witness for that room by exact rational evaluation, adds it, and repeats.

First test (stop rule): with Astra's four necessary inequalities for mask 761 as the region, the loop must end in an unsat certificate, and every hit the engine reports must agree with d238 onepass.py on the same integer rooms. If it fails either part, stop and record why.

Predictions:
- P(the engine agrees with onepass.py on every cross-checked room) = 85%.
- P(the loop closes the 761 region with a finite witness set) = 70%.
- P(it also closes at least one other recorded finite remainder from d259 without hand help) = 50%.
Budget: 20 CPU-minutes for the first test.
