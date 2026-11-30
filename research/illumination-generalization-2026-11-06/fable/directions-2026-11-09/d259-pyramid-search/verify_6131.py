"""Print the SMT-LIB certificate for C<B and 2L<D<=4L on pyramid 6131."""
from verify_763 import form, miss, tests


VERTICAL = {
    0: ((-3,-1), (-3,1), (-2,-1), (-1,-1), (-1,1), (0,-1)),
    1: ((-5,1), (-4,-1), (-3,-1), (-3,1), (-2,-1), (-1,-1), (-1,1), (0,-1)),
    2: ((-3,-1), (-2,-1), (-1,1), (0,-1)),
    3: ((0,-1),),
}
HORIZONTAL = ((-1,-1), (-1,1), (0,-1))


def horizontal(X, Y, k, sign):
    _, B, C, A = X
    a, d, b, t = Y
    h = b+t
    U = h+d
    Z = U+a
    v = sign*t+2*k*h
    D = A+B+C
    first = (B+C)*v+A*Z
    last = B*v+(A+C)*Z
    return first, h*D-first, U*D-last


def model():
    lines = ['(set-logic QF_LRA)']
    for i in range(4):
        for j in range(4):
            lines.extend((f'(declare-const p{i}{j} Real)', f'(assert (> p{i}{j} 0))'))
    for i in range(4):
        lines.append('(assert (> '+form(lambda X,Y: X[i]*(Y[1]+Y[2]-Y[0]))+' 0))')
    for j in range(4):
        for op, f in (
            ('>', lambda X,Y: (X[1]-X[2])*Y[j]),
            ('>', lambda X,Y: (X[3]-X[1]-X[2])*Y[j]),
            ('>=', lambda X,Y: (3*(X[1]+X[2])-X[3])*Y[j]),
        ):
            lines.append(f'(assert ({op} {form(f)} 0))')
    lines.append('(assert (> '+form(lambda X,Y: sum(X[:2])*Y[2]-sum(X[:3])*Y[1])+' 0))')
    for i, sources in VERTICAL.items():
        for k, sign in sources:
            lines.append(miss(lambda X,Y: tests(X,Y,i,k,sign), 4))
    for k, sign in HORIZONTAL:
        lines.append(miss(lambda X,Y: horizontal(X,Y,k,sign), 3))
    return '\n'.join(lines+['(check-sat)'])


if __name__ == '__main__':
    print(model())
