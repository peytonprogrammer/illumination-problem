"""One-pass chord certificate generator (d262).

A room is a polyomino on a gap grid: horizontal gaps xs (left to right), vertical
gaps ys (bottom to top), and cells (col, row). Marks S and T sit on grid points
(xidx, yidx). For each axis the sweep from S to T crosses a sequence of strips.
A witness fixes the copy chosen at every gate and at the target. Its hit
condition is a conjunction of strict bilinear inequalities in (x gaps) x (y gaps).

The CEGAR loop asks z3 for a room in a region where every current witness misses,
finds a hitting witness at that room by exact rational evaluation, and repeats.
"""
from fractions import Fraction as Fr
from itertools import product
import math

# ---------- polynomials: dict monomial-tuple -> Fraction ----------

KIND = {}  # var -> 0 for x gaps, 1 for y gaps


def canon(mono):
    return tuple(sorted(mono, key=lambda v: (KIND[v], v)))


def padd(*ps, scale=None):
    out = {}
    for i, p in enumerate(ps):
        c0 = 1 if scale is None else scale[i]
        for k, c in p.items():
            out[k] = out.get(k, 0) + c0 * c
    return {k: c for k, c in out.items() if c}


def psc(p, c):
    return {k: c * v for k, v in p.items() if c * v}


def pmul(p, q):
    out = {}
    for k1, c1 in p.items():
        for k2, c2 in q.items():
            k = canon(k1 + k2)
            out[k] = out.get(k, 0) + c1 * c2
    return {k: c for k, c in out.items() if c}


def peval(p, val):
    s = Fr(0)
    for k, c in p.items():
        t = Fr(c)
        for v in k:
            t *= val[v]
        s += t
    return s


def lin(*names):
    out = {}
    for n in names:
        out[(n,)] = out.get((n,), 0) + 1
    return out


# ---------- rooms and strips ----------

class Room:
    def __init__(self, xs, ys, cells, S, T):
        self.xs, self.ys, self.cells, self.S, self.T = xs, ys, set(cells), S, T
        for v in xs:
            KIND[v] = 0
        for v in ys:
            KIND[v] = 1

    def axis(self, which):
        """Strips for the sweep along `which` ('v': travel along y, 'h': along x)."""
        if which == 'v':
            trans, trav, cells, S, T = self.xs, self.ys, self.cells, self.S, self.T
        else:
            trans, trav = self.ys, self.xs
            cells = {(r, c) for c, r in self.cells}
            S, T = self.S[::-1], self.T[::-1]
        lev = lambda i: lin(*trans[:i])
        sj, tj = S[1], T[1]
        rows = range(sj - 1, tj - 1, -1) if sj > tj else range(sj, tj)
        strips = []
        for r in rows:
            cols = sorted(c for c, rr in cells if rr == r)
            assert cols == list(range(cols[0], cols[-1] + 1)), ('row not an interval', which, r)
            lo, hi = cols[0], cols[-1] + 1
            if strips and strips[-1][0] == lo and strips[-1][1] == hi:
                strips[-1][2] = padd(strips[-1][2], lin(trav[r]))
            else:
                strips.append([lo, hi, lin(trav[r])])
        assert strips[0][0] < S[0] < strips[0][1] and strips[-1][0] < T[0] < strips[-1][1]
        return Axis(which, [(lo, hi, lev(lo), lev(hi), t) for lo, hi, t in strips], lev(S[0]), lev(T[0]))


class Axis:
    def __init__(self, name, strips, src, tgt):
        self.name, self.strips, self.src, self.tgt = name, strips, src, tgt
        self.D = padd(*[s[4] for s in strips])
        self.Tg = []  # cumulative travel at each gate
        acc = {}
        for s in strips[:-1]:
            acc = padd(acc, s[4])
            self.Tg.append(acc)
        self.u0 = padd(src, psc(strips[0][2], -1))
        self.gtype = []
        for (li, hi_, *_), (lj, hj, *_) in zip(strips, strips[1:]):
            self.gtype.append('S' if li == lj else 'H' if hi_ == hj else 'N')

    def width(self, j):
        s = self.strips[j]
        return padd(s[3], psc(s[2], -1))

    def gate_window(self, j, kind, m, beta, alpha):
        """Return (L, R, alpha', beta') for gate j, choice (kind, m). All linear forms."""
        a, b = self.strips[j], self.strips[j + 1]
        Wj, Wn = self.width(j), self.width(j + 1)
        twoWm = psc(Wj, 2 * m)
        if kind == 'S':
            O = Wj if a[1] <= b[1] else Wn
            return padd(twoWm, psc(O, -1)), padd(twoWm, O), alpha, padd(beta, psc(twoWm, -1))
        if kind == 'H':
            O = Wj if a[0] >= b[0] else Wn
            c = padd(twoWm, Wj)
            return padd(c, psc(O, -1)), padd(c, O), alpha, padd(beta, psc(c, -1), Wn)
        A = a[2] if a[0] >= b[0] else b[2]
        B = a[3] if a[1] <= b[1] else b[3]
        lo_shift = padd(a[2], psc(b[2], -1))
        Arel, Brel = padd(A, psc(a[2], -1)), padd(B, psc(a[2], -1))
        if kind == 'D':
            return padd(twoWm, Arel), padd(twoWm, Brel), alpha, padd(beta, psc(twoWm, -1), lo_shift)
        assert kind == 'R'
        return (padd(twoWm, psc(Brel, -1)), padd(twoWm, psc(Arel, -1)), -alpha,
                padd(psc(beta, -1), twoWm, lo_shift))

    def kinds(self, j):
        return ('S',) if self.gtype[j] == 'S' else ('H',) if self.gtype[j] == 'H' else ('D', 'R')

    def build(self, wit):
        """wit: tuple of (kind, m) per gate plus final (kind, m). Returns (N, margins, frames)."""
        alpha, beta = 1, {}
        wins = []
        for j, (kind, m) in enumerate(wit[:-1]):
            L, R, a2, b2 = self.gate_window(j, kind, m, beta, alpha)
            wins.append((alpha, beta, L, R))
            alpha, beta = a2, b2
        fk, fm = wit[-1]
        last = self.strips[-1]
        trel = padd(self.tgt, psc(last[2], -1))
        twoWm = psc(self.width(len(self.strips) - 1), 2 * fm)
        uend = padd(twoWm, trel) if fk == 'D' else padd(twoWm, psc(trel, -1))
        N = padd(psc(padd(uend, psc(beta, -1)), alpha), psc(self.u0, -1))
        margins = []
        for j, (al, be, L, R) in enumerate(wins):
            Du = padd(psc(padd(pmul(self.u0, self.D), pmul(N, self.Tg[j])), al), pmul(be, self.D))
            margins.append(padd(Du, psc(pmul(L, self.D), -1)))
            margins.append(padd(pmul(R, self.D), psc(Du, -1)))
        return N, margins, (alpha, fk)

    def hits(self, val, K):
        """All witnesses hitting at rational point val, first-gate winding |m| <= K."""
        ev = lambda p: peval(p, val)
        u0, D = ev(self.u0), ev(self.D)
        out = []

        def mrange(Lc, Rc, W, umin, umax):
            # m with (Lc + 2Wm, Rc + 2Wm) meeting (umin, umax)
            if umin is None:
                return range(-K, K + 1)
            return range(math.floor((umin - Rc) / (2 * W)) - 1, math.ceil((umax - Lc) / (2 * W)) + 2)

        def lam_window(al, be, L, R, T):
            if al == 1:
                return (L - be - u0) / T, (R - be - u0) / T
            return (be - R - u0) / T, (be - L - u0) / T

        def rec(j, alpha, beta, lo, hi, wit):
            if j == len(self.strips) - 1:
                Wl = ev(self.width(j))
                trel = ev(self.tgt) - ev(self.strips[j][2])
                if lo is None:
                    ms = range(-K, K + 1)
                else:
                    # final developed position Yg(D) range, mapped to frame
                    ends = [alpha * (u0 + l * D) + ev(beta) for l in (lo, hi)]
                    ms = range(math.floor((min(ends) - Wl) / (2 * Wl)) - 1, math.ceil((max(ends) + Wl) / (2 * Wl)) + 2)
                for fk in ('D', 'R'):
                    for m in ms:
                        uend = 2 * Wl * m + (trel if fk == 'D' else -trel)
                        N = alpha * (uend - ev(beta)) - u0
                        lam = N / D
                        if lo is not None and not (lo < lam < hi):
                            continue
                        w = wit + ((fk, m),)
                        _, margins, _ = self.build(w)
                        if all(peval(mg, val) > 0 for mg in margins):
                            out.append((w, N))
                return
            T = ev(self.Tg[j])
            W = ev(self.width(j))
            for kind in self.kinds(j):
                # constant parts of L, R at m = 0
                L0, R0, _, _ = self.gate_window(j, kind, 0, beta, alpha)
                Lc, Rc = ev(L0), ev(R0)
                if lo is None:
                    umin = umax = None
                else:
                    us = [alpha * (u0 + l * T) + ev(beta) for l in (lo, hi)]
                    umin, umax = min(us), max(us)
                for m in mrange(Lc, Rc, W, umin, umax):
                    L, R, a2, b2 = self.gate_window(j, kind, m, beta, alpha)
                    l1, h1 = lam_window(alpha, ev(beta), ev(L), ev(R), T)
                    nlo = l1 if lo is None else max(lo, l1)
                    nhi = h1 if hi is None else min(hi, h1)
                    if nlo < nhi:
                        rec(j + 1, a2, b2, nlo, nhi, wit + ((kind, m),))

        rec(0, 1, {}, None, None, ())
        return out


class TerminalReturn:
    """Axial sweep followed by exactly n side reflections inside the target strip.

    Provide the room in either endpoint order. Normal-axis travel stays increasing
    in the unfolding. Each side reflection must land inside a maximal solid wall.
    """

    def __init__(self, room, n, which='h'):
        if which not in ('h','v'):
            raise ValueError("expected a horizontal or vertical sweep")
        if which == 'h':
            normal, transverse, cells = room.xs, room.ys, room.cells
            src, tgt = room.S[0], room.T[0]
        else:
            normal, transverse = room.ys, room.xs
            cells = {(y,x) for x,y in room.cells}
            src, tgt = room.S[1], room.T[1]
        if n < 1 or src == tgt:
            raise ValueError("need different axial levels and at least one side contact")
        self.n = n
        prefix = 'return' if which == 'h' else 'vertical-return'
        self.name = f"{prefix}-{src}-{n}"
        self.axis = room.axis(which)
        if len(self.axis.strips) < 2:
            raise ValueError("need an entrance to the terminal strip")
        lo, hi, _, _, entry_to_target = self.axis.strips[-1]
        direction = 1 if tgt > src else -1
        col = tgt - (direction == 1)
        terminal_rows = set(range(lo, hi))

        def same_column(c):
            return {r for cc, r in cells if cc == c} == terminal_rows

        left, right = col, col + 1
        while same_column(left - 1):
            left -= 1
        while same_column(right):
            right += 1
        if not left < tgt < right:
            raise ValueError("terminal mark must be axially inside the destination strip")
        width = lin(*normal[left:right])
        self.entry = self.axis.Tg[-1]
        self.width = width
        extra = psc(width, 2 * ((n + 1) // 2))
        if n % 2:
            extra = padd(extra, psc(entry_to_target, -2))
        self.axis.D = self.D = padd(self.axis.D, extra)

        def solid_intervals(neighbor):
            intervals = []
            r = lo
            while r < hi:
                if (neighbor, r) in cells:
                    r += 1
                    continue
                start = r
                while r < hi and (neighbor, r) not in cells:
                    r += 1
                intervals.append((lin(*transverse[lo:start]), lin(*transverse[lo:r])))
            return intervals

        sides = (right, left - 1) if direction == 1 else (left - 1, right)
        self.walls = [solid_intervals(side) for side in sides]
        self.height = self.axis.width(-1)

    def _frame(self, base):
        alpha, beta = 1, {}
        for j, (kind, m) in enumerate(base[:-1]):
            _, _, alpha, beta = self.axis.gate_window(j, kind, m, beta, alpha)
        return alpha, beta

    def _window(self, i, index, tile):
        a, b = self.walls[i % 2][index]
        if tile % 2:
            offset = psc(self.height, tile + 1)
            return padd(offset, psc(b, -1)), padd(offset, psc(a, -1))
        offset = psc(self.height, tile)
        return padd(offset, a), padd(offset, b)

    def build(self, wit):
        base, contacts = wit[:-self.n], wit[-self.n:]
        N, margins, frames = self.axis.build(base)
        alpha, beta = self._frame(base)
        initial = pmul(padd(psc(self.axis.u0, alpha), beta), self.D)
        for i, (index, tile) in enumerate(contacts):
            travel = padd(self.entry, psc(self.width, i + 1))
            pos = padd(initial, psc(pmul(N, travel), alpha))
            lo, hi = self._window(i, index, tile)
            margins.extend((padd(pos, psc(pmul(lo, self.D), -1)),
                            padd(pmul(hi, self.D), psc(pos, -1))))
        return N, margins, frames

    def hits(self, val, K):
        ev = lambda p: peval(p, val)
        H, D, entry, W = map(ev, (self.height, self.D, self.entry, self.width))
        for base, N in self.axis.hits(val, K):
            alpha, beta = self._frame(base)
            initial = alpha * ev(self.axis.u0) + ev(beta)
            contacts = []
            for i in range(self.n):
                pos = initial + alpha * (entry + (i + 1) * W) * N / D
                tile = math.floor(pos / H)
                ordinate = pos - tile * H
                if tile % 2:
                    ordinate = H - ordinate
                for j, (a, b) in enumerate(self.walls[i % 2]):
                    if ev(a) < ordinate < ev(b):
                        contacts.append((j, tile))
                        break
                else:
                    break
            if len(contacts) == self.n:
                yield base + tuple(contacts), N


# ---------- solver glue ----------

def z3expr(p, zv):
    import z3
    terms = []
    for k, c in p.items():
        t = z3.RealVal(str(Fr(c)))
        for v in k:
            t = t * zv[v]
        terms.append(t)
    return z3.Sum(terms) if terms else z3.RealVal(0)


def region_constraints(region, zv):
    out = []
    for op, p in region:
        e = z3expr(p, zv)
        out.append(e > 0 if op == '>' else e >= 0)
    return out


def relaxed_lra(room, region, wits_by_axis, solver_name='z3'):
    """Linearize: product X_i Y_j -> p_ij > 0. Linear-in-x constraints are multiplied by
    every y gap and vice versa. Returns the SMT-LIB text."""
    lines = ['(set-logic QF_LRA)']
    pv = lambda k: 'p_%s_%s' % k
    for xv in room.xs:
        for yv in room.ys:
            lines += ['(declare-const %s Real)' % pv((xv, yv)), '(assert (> %s 0))' % pv((xv, yv))]

    def lit(p):
        terms = []
        for k, c in sorted(p.items()):
            assert len(k) == 2
            c = Fr(c)
            num = '(/ %d %d)' % (abs(c.numerator), c.denominator) if c.denominator != 1 else str(abs(c.numerator))
            terms.append('(* %s%s %s)' % ('(- ' if c < 0 else '', num + (')' if c < 0 else ''), pv(k)))
        return '(+ %s)' % ' '.join(terms) if len(terms) > 1 else terms[0] if terms else '0'

    for op, p in region:
        degs = {tuple(KIND[v] for v in k) for k in p}
        if degs == {(0, 1)}:
            mults = [{(): 1}]
        elif degs == {(0,)}:
            mults = [lin(y) for y in room.ys]
        elif degs == {(1,)}:
            mults = [lin(x) for x in room.xs]
        else:
            raise ValueError('mixed region constraint')
        for mu in mults:
            q = pmul(p, mu) if mu != {(): 1} else p
            lines.append('(assert (%s %s 0))' % ('>' if op == '>' else '>=', lit(q)))
    for ax, wits in wits_by_axis.items():
        for w in wits:
            _, margins, _ = ax.build(w)
            lines.append('(assert (or %s))' % ' '.join('(<= %s 0)' % lit(mg) for mg in margins))
    return '\n'.join(lines) + '\n(check-sat)\n'


def check_smt2(text, timeout_s=60):
    import z3
    s = z3.Solver()
    s.set('timeout', timeout_s * 1000)
    s.from_string(text)
    r1 = str(s.check())
    try:
        import cvc5
        slv = cvc5.Solver()
        slv.setOption('tlimit-per', str(timeout_s * 1000))
        parser = cvc5.InputParser(slv)
        parser.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6, text, 'gen')
        r2 = None
        while not parser.done():
            cmd = parser.nextCommand()
            if cmd.isNull():
                break
            res = cmd.invoke(slv, parser.getSymbolManager()).strip()
            if res:
                r2 = res
    except ImportError:
        r2 = 'no-cvc5'
    return r1, r2


def to_frac(zval):
    import z3
    if z3.is_rational_value(zval):
        return Fr(zval.numerator_as_long(), zval.denominator_as_long())
    return Fr(zval.approx(30).as_fraction()) if hasattr(zval, 'approx') else Fr(str(zval.as_decimal(30)).rstrip('?'))


def cegar(room, region, axes, K=40, timeout_s=60, max_iter=60, log=print, seed_wits=None):
    import z3
    zv = {v: z3.Real(v) for v in room.xs + room.ys}
    base = [zv[v] > 0 for v in zv] + region_constraints(region, zv)
    base += [z3.Sum([zv[v] for v in room.xs]) == 1, z3.Sum([zv[v] for v in room.ys]) == 1]
    wits = {ax: list((seed_wits or {}).get(ax.name, [])) for ax in axes}
    for it in range(max_iter):
        text = relaxed_lra(room, region, wits)
        r = check_smt2(text, timeout_s)
        log('iter %d witnesses %s relaxed LRA z3=%s cvc5=%s' % (
            it, {ax.name: len(w) for ax, w in wits.items()}, *r))
        if r == ('unsat', 'unsat'):
            return 'unsat-lra', wits, text
        s = z3.SolverFor('QF_NRA')
        s.set('timeout', timeout_s * 1000)
        s.add(base)
        for ax, ws in wits.items():
            for w in ws:
                _, margins, _ = ax.build(w)
                s.add(z3.Or([z3expr(mg, zv) <= 0 for mg in margins]))
        res = s.check()
        log('  NRA %s' % res)
        if res == z3.unsat:
            return 'unsat-nra', wits, text
        if res != z3.sat:
            return 'unknown', wits, text
        mdl = s.model()
        val = {v: to_frac(mdl.eval(zv[v], model_completion=True)) for v in zv}
        best = None
        for ax in axes:
            for w, N in ax.hits(val, K):
                _, margins, _ = ax.build(w)
                D = peval(ax.D, val)
                score = min(peval(mg, val) / D for mg in margins)
                key = (sum(abs(m) for _, m in w), -score)
                if best is None or key < best[3]:
                    best = (score, ax, w, key)
        if best is None:
            return 'both-miss', wits, val
        log('  point %s' % {k: str(v) for k, v in val.items()})
        log('  add %s %s score %s' % (best[1].name, best[2], float(best[0])))
        if best[2] in wits[best[1]]:
            return 'stall', wits, val
        wits[best[1]].append(best[2])
    return 'max-iter', wits, None
