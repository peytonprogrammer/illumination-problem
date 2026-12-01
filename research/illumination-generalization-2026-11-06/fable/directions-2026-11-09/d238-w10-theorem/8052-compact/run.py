"""Certify the normalized 8052 compact core, one source placement at a time."""
from pathlib import Path
import argparse
import json
import resource
import sys
import time

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[1] / "d262-proof-generator"))
from gen import Room, TerminalReturn, cegar, lin, padd, psc, relaxed_lra


def setup(placement, denominator):
    # y: bottom, T, first shoulder, extension floor, roof, S/top in chart order.
    levels = {"above": "0T12uS4", "equal": "0T12u4", "below": "0T12Su4"}[placement]
    si = levels.index("u" if placement == "equal" else "S")
    ui = levels.index("u")
    xs = [f"x{i}" for i in range(6)]
    ys = [f"y{i}" for i in range(len(levels) - 1)]
    cells = set()
    for r in range(len(ys)):
        start, stop = (3, 5) if r < 2 else (0, 5) if r == 2 else (0, 6) if r < ui else (0, 2)
        cells.update((c, r) for c in range(start, stop))
    room = Room(xs, ys, cells, S=(1, si), T=(4, 1))
    reverse = Room(xs, ys, cells, room.T, room.S)
    region = [('>=', padd(psc(lin(v), denominator), psc(lin(*axis), -1)))
              for axis in (xs, ys) for v in axis]
    return room, reverse, region


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("placement", choices=("above", "equal", "below"))
    parser.add_argument("--denominator", type=int, default=12)
    parser.add_argument("--timeout", type=int, default=8)
    args = parser.parse_args()
    if args.denominator < 6:
        parser.error("empty horizontal core")
    resource.setrlimit(resource.RLIMIT_CPU, (350, 355))
    room, reverse, region = setup(args.placement, args.denominator)
    axes = [room.axis("v"), room.axis("h")]
    axes += [TerminalReturn(r, n) for r in (room, reverse) for n in (1, 2)]
    start = time.process_time()
    status, witnesses, payload = cegar(room, region, axes, K=1, timeout_s=args.timeout, max_iter=60)
    slug = here / f"{args.placement}-{args.denominator}"
    print(status, "cpu_s", round(time.process_time()-start, 2), flush=True)
    slug.with_suffix(".json").write_text(json.dumps({
        "status": status, "witnesses": {ax.name: ws for ax, ws in witnesses.items()}
    }, indent=2) + "\n")
    if status == "unsat-lra":
        slug.with_suffix(".smt2").write_text(relaxed_lra(room, region, witnesses))
