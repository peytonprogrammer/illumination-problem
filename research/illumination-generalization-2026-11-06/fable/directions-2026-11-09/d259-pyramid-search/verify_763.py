"""Emit the linear-real certificate for the narrow residual of mask 763.

Run python3 verify_763.py > mask763-narrow.smt2.
X=(x,B,C,A), Y=(a,d,b,h-b). The 761 helper expands bilinear forms exactly.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "d238-w10-theorem"))
from verify_761 import form, tests

VERTICAL = (
    (0, -2, 1), (0, 0, -1), (1, -1, -1), (0, -1, -1),
    (1, -3, 1), (1, -2, -1), (1, -1, 1), (1, 0, -1),
    (2, -2, 1), (2, -1, 1),
)
HORIZONTAL = (-4, -3, -2, -1)


def horizontal_margins(X, Y, k):
    _, B, C, A = X
    a, d, b, t = Y
    h = b+t
    U = h+d
    Z = U+a
    D = A+B+C
    v = t+2*k*h
    first = (B+C)*v+A*Z
    second = B*v+(A+C)*Z
    # E>0 implies F=(CZ+BE)/(B+C)>0 for this i=0 witness.
    return first, h*D-first, U*D-second


def miss(margin_fn, count):
    margins = [form(lambda X, Y: margin_fn(X, Y)[j]) for j in range(count)]
    return '(assert (or ' + ' '.join(f'(<= {m} 0)' for m in margins) + '))'


def model():
    lines = ['(set-logic QF_LRA)']
    for i in range(4):
        for j in range(4):
            lines.append(f'(declare-const p{i}{j} Real)')
            lines.append(f'(assert (> p{i}{j} 0))')
    # a<d+b, multiplied by every X_i.
    for i in range(4):
        lines.append('(assert (> ' + form(lambda X,Y: X[i]*(Y[1]+Y[2]-Y[0])) + ' 0))')
    # C<B/2 and 2L<D<=4L, multiplied by every Y_j.
    for j in range(4):
        for op, constraint in (
            ('>', lambda X,Y: (X[1]-2*X[2])*Y[j]),
            ('>', lambda X,Y: (X[3]-X[1]-X[2])*Y[j]),
            ('>=', lambda X,Y: (3*(X[1]+X[2])-X[3])*Y[j]),
        ):
            lines.append(f'(assert ({op} {form(constraint)} 0))')
    lines.append('(assert (> ' + form(lambda X,Y: sum(X[:2])*Y[2]-sum(X[:3])*Y[1]) + ' 0))')
    for i, k, sign in VERTICAL:
        lines.append(miss(lambda X,Y: tests(X,Y,i,k,sign), 4))
    for k in HORIZONTAL:
        lines.append(miss(lambda X,Y: horizontal_margins(X,Y,k), 3))
    return '\n'.join(lines + ['(check-sat)', ''])


if __name__ == '__main__':
    sys.stdout.write(model())
