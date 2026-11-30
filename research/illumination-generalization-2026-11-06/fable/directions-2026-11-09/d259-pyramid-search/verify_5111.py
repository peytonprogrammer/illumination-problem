"""Print the 25-product SMT-LIB certificate for the mask 5111 remainder."""
from itertools import product
from verify_763 import tests as vertical_761

VERTICAL = {
    0: ((-3,-1), (-2,-1), (-1,-1), (-1,1), (0,-1)),
    1: ((-5,-1), (-4,1), (-3,-1), (-3,1), (-2,1), (-1,1)),
}
# The final retained horizontal list has j=0 throughout.
HORIZONTAL = {
    0: ((-1,1), (0,-1)),
    1: tuple((k,1) for k in range(-12,-5)) +
       ((-5,-1), (-5,1), (-4,-1), (-3,-1), (-3,1), (-2,1), (-1,1), (0,1)),
}


def horizontal(X, Y, i, k, sign):
    _, B, C, t, A = X
    a, d, b, s, q = Y
    h = b+s
    U = h+d
    m = h+q
    Z = U+a
    v = sign*s+2*k*h
    L = B+C
    K = L+t
    D = K+A
    target = Z+2*m*i
    E = K*v+A*target
    F = L*v+(A+t)*target-2*m*i*D
    G = B*v+(A+t+C)*target-2*m*i*D
    return E, 2*h*D-E, F+(2*q+h)*D, h*D-F, G+(2*q+U)*D, U*D-G


def vertical(X, Y, i, k, sign):
    return vertical_761([*X[:3], sum(X[3:])], Y[:4], i, k, sign)


def form(fn):
    basis = [[int(i==j) for j in range(5)] for i in range(5)]
    terms = []
    for i, j in product(range(5), repeat=2):
        coef = fn(basis[i], basis[j])
        if coef:
            literal = str(coef) if coef>0 else f'(- {-coef})'
            terms.append(f'(* {literal} p{i}{j})')
    return '(+ '+' '.join(terms)+')' if terms else '0'


def model():
    lines = ['(set-logic QF_LRA)']
    for i, j in product(range(5), repeat=2):
        lines.extend((f'(declare-const p{i}{j} Real)', f'(assert (> p{i}{j} 0))'))
    def add(op, fn):
        lines.append(f'(assert ({op} {form(fn)} 0))')
    for i in range(5):
        add('>', lambda X,Y: X[i]*(Y[1]+Y[2]-Y[0]))
        add('>', lambda X,Y: X[i]*(6*(Y[2]+Y[3])-Y[4]))
    for j in range(5):
        add('>', lambda X,Y: (X[1]-X[2])*Y[j])
        add('>', lambda X,Y: (sum(X[3:])-X[1]-X[2])*Y[j])
        add('>=', lambda X,Y: (3*(X[1]+X[2])-sum(X[3:]))*Y[j])
    add('>', lambda X,Y: sum(X[:2])*Y[2]-sum(X[:3])*Y[1])
    add('>', lambda X,Y: Y[0]*X[2]-Y[1]*X[1])
    for fn, witnesses, count in ((vertical, VERTICAL, 4), (horizontal, HORIZONTAL, 6)):
        for i, sources in witnesses.items():
            for k, sign in sources:
                margins = [form(lambda X,Y: fn(X,Y,i,k,sign)[r]) for r in range(count)]
                lines.append('(assert (or '+' '.join(f'(<= {m} 0)' for m in margins)+'))')
    return '\n'.join(lines+['(check-sat)'])


if __name__ == '__main__':
    print(model())
