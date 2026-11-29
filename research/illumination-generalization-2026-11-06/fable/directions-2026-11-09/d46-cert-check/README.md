# d46: the certificate check for 5 <= r <= 8, built and piloted on W <= 18

Opus 5.5 subagent, 2026-11-14. No ray, direction, or illumination search was
run. The W = 20 run was not started.

## Summary

- **Built:** `cert_check.c` implements d44's design (compressed shapes, F\* per
  parity pattern and per room area, exact `B_b`, `B_c`, `B_d` separation
  check). `run_jobs.py` and `run_full.sh` run it as resumable jobs.
- **Validation:** every test passes with 0 mismatches. Room counts match the
  d9 census in 144 of 144 (W, area) cells compared, and d44's exact fixed
  counts in 106 of 106 cells. F\* matches `filter_rate.passes()` and the
  referee's `fstar()` on all 6,220 required (rho, n) cases. The check
  reproduces d44's named rooms, and the full pipeline finds the 22-wall room
  on its own.
- **Pilot, W <= 18 (r = 5, 6, 7), all areas 21..5r: no positives.** The pilot
  checked 471,475,261 rooms passing F\* (1,148,517,174 mark pairs) in
  1,606 CPU-s and 3.6 min of wall clock.
- **Revised W = 20 estimate: about 22 CPU-hours (range 15 to 45).** That's
  below d44's 60 (25 to 180). On 8 processes it's about 3 to 6 hours of wall
  clock.
- **To start or resume the full run:** `./run_full.sh 8 24` in this directory.

## What the check decides and its scope

From `../d43-review-d39/review.md` and `../d44-cert-check-sizing/README.md`: no
strictly simple orthogonal lattice room with `5 <= r <= 8` (W = 2r + 4) and
`21 <= n <= 5r` whose corners lie in at least 3 parity classes has two
interior lattice marks S, T of one class such that each of `B_b`, `B_c`,
`B_d` separates all four endpoint lift pairs.

Scope limits carried over from d43 and d44:

- **Rooms with at most 2 corner classes are skipped.** That means all widths
  even or all heights even. d36.4 and F\* need 3 classes, and d43 item 3 treats
  these rooms separately. The pipeline skips them at the parity-pattern level.
  The `in scope` pattern counts below show how many patterns remain.
- Ordinary certificates over the unit pillowcase B only, as d43 states.
  Relative certificates, rational marks, and different-class marks are out of
  scope.

## What was built

| File | Role |
| --- | --- |
| `cert_check.c` | The pipeline: shape DFS, symmetry reduction, parity patterns, F\*, weights, check. Also `stdin` mode (check rooms from a file) and `fstar_dump` mode. |
| `run_jobs.py` | Resumable runner: `init` a campaign, `run` it with a process cap and a wall-clock limit. |
| `run_full.sh` | Starts or resumes the W = 20 campaign. |
| `aggregate.py` | Sums a campaign's job outputs into per-(W, area) tables. |
| `verify_room.py` | Independent recheck of any room: own monodromy (method I) and `roomtools` (method II). |
| `val_named.py`, `val_fstar.py`, `val_counts.py`, `val_fstar_rooms.py`, `val_sample.py` | Validation scripts. Logs sit next to them (`*.log`). |
| `runs/` | One directory per campaign: `config.json`, `job_NNNN.out`, `runner.log`, `aggregate.md`. |

Build: `clang -O3 -march=native -Wall -o cert_check cert_check.c`.

### Pipeline, per job

1. **Shapes.** The DFS from d44's `count_rooms.c` builds compressed shapes
   bottom to top as row bit masks, pruned on the corner budget. Two changes
   make it faster without changing the shapes visited:
   - Candidate masks with top bit `hb` are dropped when `2(hb + 2) > WMAX`. A
     shape with K columns has K + 1 vertical lines, each with at least 2
     corners.
   - Candidates are grouped by corner cost and sorted by cell count, so the
     loop breaks instead of skipping.
2. **Symmetry.** A shape is processed only if it is the least of its 8 images
   under a fixed total order (rows, columns, row masks). For a shape with a
   nontrivial stabilizer, a weight vector (w, h) is kept only if it is
   lexicographically least among its stabilizer images. A room has a unique
   compressed shape, so each free room is generated exactly once. The orbit
   size `8 / |stabilizer|` gives exact fixed counts as a cross-check.
3. **Parity patterns.** The parities of the corner coordinates `X_i` and
   `Y_j` fix the corner classes, `rho_y`, and the parity of the area. The
   recursion prunes on the minimum area (width 1 if odd, 2 if even).
4. **F\*, per area.** For each pattern the allowed area set is
   `A = {n in [21, 5r] : n has the pattern's parity and F*(rho, n, r)}`.
   `r` is the room's actual reflex count. The table `FT[r][rho]` is a bit mask
   over n, built by calling `fstar_pass(rho, n, r)` for each n. No verdict is
   reused across areas.
5. **Weights.** Widths and heights with the pattern's parities are
   enumerated. The last row's height is solved for each n in A, so only rooms
   with area in A are produced.
6. **Check.** The room is materialised. Its reflex and convex corner counts,
   `rho`, and corner classes are recounted from the cells. If they differ from
   the pattern's values, the job exits with code 3 (this never happened). The
   check is d44's `check_rooms.c` logic, ported unchanged, with the lattice
   scan limited to the bounding box.
7. **Positive.** The job prints the widths, heights, row masks, full cell list,
   the pair, and the block counts. If `r <= 8`, it exits with code 10.

**Job split.** The job split assigns depth-3 DFS prefixes round-robin: job j
takes prefixes with `index mod NJ = j`. Shapes with fewer than 3 rows go to
job 0. The split depends on the binary's DFS order. So `config.json` stores
the binary's SHA-256, and the runner refuses to continue a campaign with a
different binary.

**Per-job summary line** (`SUMMARY`): job, range, flags, prefixes, shapes,
rooms_generated, rooms_passing_fstar, rooms_checked, pairs_checked,
positives, cpu_s. The output also has `SHAPES` lines (shapes, parity
patterns, patterns in scope, and patterns passing F\* at some area) and a
`CELL` line per (W, area).

**Rooms generated and rooms passing F\*.** In production (F\* = 1), F\* is
applied before rooms are built. So `rooms_generated` equals
`rooms_passing_fstar`. Rooms in range that fail F\* are never built. Their
number is d44's estimate, or the exact W = 14 count below. In validation mode
F\* = 2, every room in range is generated and F\* is applied per room from its
cells.

## Validation results

### Requirement 1: enumeration completeness

| Test | Result |
| --- | --- |
| Free counts, F\* and scope filter off, W 4..20, area 1..20, 64 jobs (`runs/val_census_w20`) | 138 of 138 census (W, area) cells match; 427,403,072 free rooms |
| Free counts, W = 22, area 1..16, 32 jobs (`runs/val_census_w22`) | 6 of 6 census cells match (W = 22 has no rooms below area 11); 3,326,713 rooms |
| Fixed counts against d44 `cnt_14_25.log`, W <= 14 | 101 of 101 cells at area <= 20, plus 5 of 5 at W = 14, areas 21..25 (`runs/val_W14_nofilter`: 33,569,700 ... 160,660,352) |
| Pair counts against the census (same runs, check on) | W <= 20: 135,236,864 pairs, equal to the census sum over W <= 20. W = 22: 2; 104; 3,789; 47,065 at areas 13..16, equal to the census |
| Resume after a wall-clock stop (`runs/test_resume`, W = 16) | Stopped with 11 of 40 jobs done, resumed; totals identical to `pilot_W16` |

Logs: `val_counts.log`.

The census check at W = 22 stops at area 16. Areas 17 to 20 at W = 22 would
cost about 5 CPU-hours of shape DFS and aren't needed for W <= 20.

### Requirement 2: F\* soundness

| Test | Result |
| --- | --- |
| C `fstar_pass` against d44 `passes()` and d45 `fstar()`, every rho with r = 5..8 and 21 <= n <= 5r (`val_fstar.log`) | 6,220 cases, 0 mismatches with each |
| Same, extended to r = 0..15 and 1 <= n <= 63 (against `passes()`) | 244,188 cases, 0 mismatches |
| Allowed areas recomputed | r = 5: {25}; 6: {21, 24, 25, 27, 30}; 7: {21, 24, 25, 27, 28, 30, 35}; 8: {21, 24, 25, 27, 28, 30, 32, 35, 36, 40}. Equal to d44 and d45 |
| Pattern-level F\* (production) against room-level F\* from each room's cells and actual area (`val_fstar_rooms.py`) | W = 14: all 8 jobs, 14,686 = 14,686. W = 16: all 40 jobs, 3,973,587,440 rooms generated, 12,231,060 = 12,231,060. W = 18: 4 of 200 jobs (0, 57, 101, 199), 5,906,444,394 rooms, 11,788,731 = 11,788,731. 0 mismatching cells |
| Pattern-vs-room recount (step 6) on every checked room in every run | 0 mismatches (the run would have exited 3) |
| C F\* on sampled rooms against `filter_rate.passes()` (`val_sample_*.log`) | 3,840 rooms, 0 mismatches |
| With and without F\* at W = 14 (`runs/val_W14_nofilter`): all 54,305,681 rooms checked | 0 positives, as with F\* |

### Requirement 3: check correctness

| Test | Result |
| --- | --- |
| Named rooms, C against verify_room methods I and II (`val_named.log`) | 22-wall room: POSITIVE at S (0,0), T (2,2), blocks 5, 15, 5. P6: POSITIVE at S (1,0), T (3,-2), blocks 5, 5, 5. Cross and its scalings by 2 and 3: negative. All three implementations agree. |
| The 8 lattice images of each named room | Same positive count and block multisets in all 8 |
| End to end, r = 9, area 15, F\* on, scope filter on (`runs/e2e_r9_a15`, 16 jobs) | 556,286 rooms, 3,789 pairs, exactly 1 positive: S (1,3), T (3,5), blocks 5, 15, 5. It's the 22-wall room in another orientation, confirmed by both Python methods (`positive_e2e.txt`) |
| Census range with the check on, F\* off: W <= 20, area <= 20 | 0 positives in 427,403,072 rooms, as the census requires (no dark pair at W <= 20) |
| Census range, W = 22, area <= 16 | Exactly 1 positive, the 22-wall room again |
| Random survivors from the pilot, C against methods I and II (`val_sample_survivors.log`) | 2,757 rooms, 3,995 block counts compared, 0 mismatches |
| Random rooms that fail F\*, W = 14 (`val_sample_unfiltered.log`) | 1,083 rooms, 1,407 block counts, 0 mismatches |

**Caveat on the end-to-end test.** At r = 9, n = 15, F\* passes every room.
By pigeonhole, 9 reflex corners in 4 classes put at least 3 in some class,
which satisfies `(delta, d) = (3, 5)`. So that test exercises the full
pipeline but not F\* pruning. Pruning is covered by the pattern-vs-room
comparison above. P6 (W = 28) is beyond the enumerator's 10-column limit. It
was checked in stdin mode only.

### Requirement 4: job summaries, resumability

- Every job writes a `SUMMARY` line.
- A job is written to `job_NNNN.tmp` and renamed to `job_NNNN.out` only after
  it exits 0 with a summary. A finished job is never rerun. A job killed at
  the wall-clock limit, by Ctrl-C, or by SIGTERM is deleted and rerun from
  scratch next time.
- Tested in `runs/test_resume`.

### Requirement 5: positive handling

The positive path was tested with a stub binary in a deleted test campaign.
When job 3 exited 10, the runner did the following:

- killed the other 7 jobs within 1.5 s
- kept the output as `job_0003.POSITIVE`
- wrote `ALERT`
- refused to resume until ALERT is removed

The C side (print the room, then `exit(10)` when `r <= 8`) was checked by
reading the code only. No real positive with `r <= 8` exists to trigger it.
If one appears, run `verify_room.py` on its `POSITIVE_CELLS` line. That line
holds the area followed by the cell coordinates, and `verify_room.py` rechecks
the room with two partition implementations independent of the C code.

## Pilot results

Campaigns `runs/pilot_W14` (8 jobs), `runs/pilot_W16` (40), `runs/pilot_W18`
(200), with 8 processes. **No positives.** Only areas that F\* allows are
listed; every other area in 21..5r has 0 survivors.

| W | r | area | rooms passing F\* (free, checked) | pairs checked | positives |
| --- | --- | --- | --- | --- | --- |
| 14 | 5 | 25 | 14,686 | 64,921 | 0 |
| 16 | 6 | 21 | 464,943 | 529,188 | 0 |
| 16 | 6 | 24 | 2,233,029 | 4,544,383 | 0 |
| 16 | 6 | 25 | 765,284 | 2,402,796 | 0 |
| 16 | 6 | 27 | 8,626,703 | 29,309,036 | 0 |
| 16 | 6 | 30 | 141,101 | 1,032,143 | 0 |
| 18 | 7 | 21 | 10,831,110 | 8,393,322 | 0 |
| 18 | 7 | 24 | 71,415,644 | 106,697,612 | 0 |
| 18 | 7 | 25 | 17,225,432 | 39,121,700 | 0 |
| 18 | 7 | 27 | 348,470,693 | 885,188,552 | 0 |
| 18 | 7 | 28 | 31,574 | 169,532 | 0 |
| 18 | 7 | 30 | 9,753,973 | 54,090,032 | 0 |
| 18 | 7 | 35 | 1,501,089 | 16,973,957 | 0 |

CPU per W (each job covers every area of its W, so CPU isn't split by area):

| W | canonical shapes | parity patterns (in scope) | patterns passing F\* | rooms in range (free) | rooms checked | CPU-s | wall | d44 survivor estimate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 14 | 29,538 | 4,811,846 (4,796,594) | 5,410 | 54,305,681 (exact) | 14,686 | 1.6 | 1 s | 2.8 x 10^4 |
| 16 | 848,597 | 223,767,977 (223,397,259) | 7,401,593 | 3,973,587,440 (exact) | 12,231,060 | 40.6 | 7 s | 1.4 x 10^7 |
| 18 | 28,238,371 | 11,112,808,514 (11,108,355,445) | 1,657,835,236 | about 2.5 x 10^11 (d44) | 459,229,515 | 1,564.2 | 3 min 26 s | 4.2 to 5.3 x 10^8 |

Survivors are within 2x of d44's estimates at every W. At W = 18 they're
inside d44's range, so d44's "stop if more than 5x" rule isn't triggered.
Job balance at W = 18: mean 7.8 CPU-s, max 17.0.

## Revised W = 20 estimate

The estimate uses pilot throughput only. I didn't run any W = 20 job.

- **Split of W = 18 cost.** Eight W = 18 jobs rerun with the check off
  averaged 4.0 CPU-s of enumeration, against 8.1 CPU-s with the check on. The
  check costs 1.57 us per room.
- **Enumeration, W = 18 to W = 20.**
  - Measured growth: canonical shapes x28.7 (W = 14 to 16), x33.3 (16 to 18).
    d44's shape estimate gives x36 at 18 to 20.
  - Patterns per shape: 163, 264, 394, so about 550 at W = 20.
  - Patterns grow about x50 to x55, plus some cost per pattern for larger
    shapes (enumeration grew x68 from W = 16 to 18).
  - Result: 800 CPU-s x 50 to 68 = 11 to 15 CPU-hours.
- **Check.** d44 predicts 1.4 to 2.1 x 10^10 survivors at W = 20, and its
  W = 18 prediction was within 10% of the measurement. At 1.6 to 2.4 us per
  room, that's 6 to 14 CPU-hours.
- **Total: about 22 CPU-hours, range 15 to 45.** The upper end allows for 1.5x
  more survivors than d44 predicts. d44 estimated 60 CPU-hours (25 to 180).
  The DFS pruning and the per-pattern F\* table explain the difference.
- **Wall clock:** about 3 to 6 hours on 8 processes. The machine was shared
  (load average 10 to 23) during the pilot.
- **Per job:** 500 jobs at about 160 CPU-s each on average. The longest should
  take about 3x the mean.
- **Resources:** about 11 MB RSS per process, so under 100 MB for 8. About
  5 KB of output per job, so about 3 MB in total.

## Running the full W = 20 run

Run every command from this directory:

```sh
cd <context>/illumination-generalization-2026-11-06/fable/directions-2026-11-09/d46-cert-check
```

To start, or to resume after any stop, run the same command. `MAX_PROCS` is 8
and the wall-clock limit is 24 hours:

```sh
./run_full.sh 8 24
```

The first call creates `runs/full_W20/` with 500 jobs. W = 20 means r = 8,
and the arguments are `20 20 21 40 1 1 1 1`: areas 21..40, the 5r cap, F\*
on, the scope filter on, and the check on. Later calls run only the jobs that
aren't done.

- **Stop cleanly:** press Ctrl-C, or `kill $(cat runs/full_W20/runner.pid)`.
  Running jobs are killed and rerun next time.
- **Progress:** `tail runs/full_W20/runner.log`, or
  `python3 aggregate.py runs/full_W20`.
- **Results:** `python3 aggregate.py runs/full_W20 --cells`. `run_full.sh`
  also writes `runs/full_W20/aggregate.md` when it stops.
- **If `runs/full_W20/ALERT` appears:** stop everything. Read
  `job_NNNN.POSITIVE`. Put the `POSITIVE_CELLS` line, without its first word,
  into a file and run `python3 verify_room.py FILE`. A confirmed positive is a
  dark room with at most 20 walls, a counterexample to the main conjecture.
- **Don't rebuild `cert_check` mid-campaign.** The runner refuses to continue
  a campaign if the binary's hash differs. To change the binary, start a new
  campaign directory.
- **Failures:** a job that exits with any code other than 0 or 10 is listed
  in `runs/full_W20/failures.log`. It stays pending.

The same runner can rerun the pilot. For example:

```sh
python3 run_jobs.py init runs/X 200 3 18 18 21 35 1 1 1 1
python3 run_jobs.py run runs/X --procs 8 --hours 2
```

## Resource use of this job

- **Pilot:** 1,606 CPU-s, 3.6 min of wall clock, at most 8 processes. Each
  process used about 11 MB. All caps were respected.
- **Validation:** about 1.4 CPU-hours across the campaigns above. At most 8
  concurrent processes.
- **Discarded run:** a first census-validation attempt (W <= 22, area <= 20)
  ran on 8 processes for about 11 minutes, about 1.4 CPU-hours. I stopped it
  when its DFS cost became clear and replaced it with the two runs above.
  Development timing runs added about 0.2 CPU-hours.
- **Disk:** about 4 MB, all in this directory. No background processes remain.

## Not verified

- The C `exit(10)` path was checked by reading the code only. The runner's
  response to it was tested with a stub.
- The census count check at W = 22 stops at area 16 (W <= 20 is complete to
  area 20).
- Room-level F\* at W = 18 was compared on 4 of 200 jobs.
- P6 wasn't run through the enumerator (W = 28 is out of range). The r = 9 end
  to end test doesn't exercise F\* pruning (see the caveat above).
- F\*'s theory rests on d45's referee pass. Nothing here re-derives it.
- Rooms with at most 2 corner classes are skipped, not checked.
- The W = 20 estimate extrapolates the growth rates from W = 14 to 18. It
  isn't measured.
