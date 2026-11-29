# Independent d9 recount through area 18

The recount covers strictly simple orthogonal lattice rooms with at most 22 walls. It counts rooms up to rotations and reflections. An eligible room contains two distinct interior lattice marks in the same parity class. Each unordered same-class pair counts once within its room, including pairs related by a room symmetry.

## Enumeration

D9 grows rooms one cell at a time. This implementation constructs them one horizontal row at a time. It reads no room list, geometry code, or counts from d9 during enumeration.

- Use the shorter bounding-box dimension as width. A connected room of width w and height h has at least w+h−1 cells. Widths 1 through 9 therefore suffice at area 18.
- Each nonempty row is a bit mask. A frontier label identifies the connected component of each occupied cell in the preceding rows. An old component must meet the new row to remain connected to the final room.
- Treat each contiguous run in a row as a rectangle. Successive runs connect across intervals of shared edges. Reject diagonal point contacts. Without these pinches, every attachment interval subtracts one from the Euler characteristic of the union. A cycle in the run graph creates a hole; a connected tree gives a disc. A cycle among completed rows cannot disappear higher up. The frontier therefore rejects cycles as they form. It permits several unfinished components that can still join later.
- At a row interface, each run of the exclusive-or mask contributes two wall turns. Include the exterior rows at the bottom and top. Two adjacent bits in the intersection mask give one interior mark. Its horizontal and vertical parities determine how many new same-class pairs it adds.
- A normalized row sequence represents one fixed orientation. Weight it by the size of its symmetry stabilizer and divide the total by eight. For nonsquare boxes, double the weight to account for the omitted wide orientation. Square boxes include the four transposed symmetries.

## Reproduction

Run from this directory. The first comparison gates the production run.

```sh
c++ -O3 -std=c++17 -Wall -Wextra recount.cpp -o recount
nice -n 10 ./recount 12 > overlap.tsv
python3 compare.py overlap.tsv 12
/usr/bin/time -p nice -n 10 ./recount 18 > counts.tsv 2> timing.log
python3 compare.py counts.tsv 18 > comparison.log
```

The comparison checks all ten even wall counts at each area, including empty bins. It compares eligible-room counts against both d9's enumerator and its illumination-stage tally. It compares pair counts against the illumination-stage tally. D9 remains the source for individual illumination verdicts. The comparison uses aggregate counts and does not compare room identities one by one.

## Result

All 180 bins match d9. The area-12 gate matched all 120 bins. One worker used 55.41 CPU seconds for the production run.

| Scope | Rooms | Eligible rooms | Same-class pairs |
|---|---:|---:|---:|
| Through area 18, W≤22 | 123,783,144 | 13,034,230 | 15,017,196 |
| A′ base through area 16, W≤20 | 9,460,065 | 671,097 | 741,173 |
| Through area 18, W=22 | 52,146,560 | 3,069,033 | 3,180,279 |

D9 reports one dark pair in the last row, R22’s. The area law puts every 22-wall FP pair in that row after normalization. The recount checks the enumeration dependency; the converse from darkness to FP remains open.
