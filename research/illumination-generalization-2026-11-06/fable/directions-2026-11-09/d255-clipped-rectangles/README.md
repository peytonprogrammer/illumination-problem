# d255: exact M on Astra's two obstruction families (closed 2026-11-28 23:06 HST)

Status: COMPUTED on seven hand-built rooms, not reviewed. Lemma: L1 (open half B′).

## Question

Astra's two notes of 2026-11-29 obstruct specific affine generators and leave the full group M open. Is M still the full symmetric group on those rooms? See `PREDICTION.md` (three stages, each written before its run).

## Outcomes

| Prediction | Result |
| --- | --- |
| P1 (75%): M symmetric on the clipped 4×h rectangles at h = 6, 10 | Held. Symmetric on all 16 classes at h = 4, 6, 8, 10 (q up to 19) |
| P2 (80%): cell group contains A_n in all four | Held |
| Q1 (65%): M symmetric on the two-ended room at L = 2, 4 | Held, all four classes, from the returns inside a 100,000-tuple cap |
| Q2 (50%): a 5,000-tuple search at L = 30 is already transitive | Failed without information: the search closed no return |
| R1 (60%): cusp returns at word depth ≤ 3 are transitive on the 25 even-even lifts at L = 30 | Held. They give the full symmetric group on classes (0,0) (q = 25) and (1,1) (q = 29) |

## What the runs show

1. **Clipped rectangles** (`bbbb/l15-stretch-swap.md`). The lost swap at h ≡ 2 (mod 4) is a property of one cusp. M is symmetric at every height tested. Orbit sizes: 168, 726, 1,800 and 3,192 tuples.
2. **Two-ended room** (`bbbb/visible-strip-pinned-orbits.md`). At L = 30, past her threshold L > 28, M mixes the two ends. Each even-even lift has orbit size 25, above her test threshold 22, so her orbit test passes in the full group. The obstruction applies to twists with |p| ≤ 1 only.
3. **Method.** A breadth-first search finds no return until the orbit starts to close. Conjugates of cusp parabolics by words of length ≤ 3, with all three cusp types, give returns at n = 58 in 50 s. Using only two cusp types gives the identity.

At L = 30 the depth-3 returns aren't yet transitive on classes (1,0) and (0,1). That is a lower bound on M, not a failure.

## Conclusion

"Cell group contains A_n implies M symmetric" survives both proved obstructions. Evidence: 23 rooms, 10 chosen against it. No proof step.

## Route close

- Avoidable expense: one run lost to a zsh word-splitting error; the L = 30 breadth-first run (cap guessed) gave nothing; the first cusp-return script omitted the third cusp type.
- Surprise: at depth 1 with two cusp types, all ten cusp returns were the identity. Each cusp first closes at the full order of the twist element.

## Files

`clipped.py`, `clipped_lib.py`, `roof.py`, `roofret.py`, `run.txt`, `run-roof.txt`, `run-roofret-L2.txt`, `run-roofret-L2-d3.txt`, `run-roofret-L30.txt`.
