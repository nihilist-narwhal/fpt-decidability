"""Exact lower faces on the second and vertical rays above the B/40 residue center."""

from fractions import Fraction as Q
from quintic_b40_endpoint import add_reduced, closed, subpowers


def translate(support, weight, exponent):
    """Replace second variable by itself plus t^weight times first^exponent."""
    out = set()
    for a, i, j in support:
        for k in subpowers(j):
            add_reduced(out, a+weight*(j-k), i+exponent*(j-k), k)
    return out


def swap(support):
    return {(a, j, i) for a, i, j in support}


# Inequalities use a*x+b*y+c >= 0 (strict when flagged).
def feasible(conditions):
    for _ in range(2):
        positive, negative, zero = [], [], []
        for coeffs, strict in conditions:
            k, *tail = coeffs
            if k == 0:
                zero.append((tuple(tail), strict))
            elif k > 0:
                positive.append((k, tail, strict))
            else:
                negative.append((k, tail, strict))
        conditions = zero
        for k, left, ls in positive:
            for l, right, rs in negative:
                coeffs = tuple(k*b-l*a for a, b in zip(left, right))
                conditions.append((coeffs, ls or rs))
    return all(t[0] > 0 if strict else t[0] >= 0 for t, strict in conditions)


def difference(term, pivot):
    a, i, j = term
    b, k, ell = pivot
    return (i-k, j-ell, b-a)


def certify(support, allowed, domain):
    assert set(allowed) <= support
    assert feasible(domain)
    for pivot in allowed:
        patch = domain + [(difference(t, pivot), False) for t in allowed if t != pivot]
        if not feasible(patch):
            continue
        for t in support - set(allowed):
            assert not feasible(patch + [(difference(pivot, t), False)]), (pivot, t)


def check_open_ray():
    remainder = [(a-Q(3, 4)*j, 2*i+j, i, j) for a, i, j in closed
                 if j and not (a == 5 and j == 4)]
    pure = [(a, i) for a, i, j in closed if j == 0]
    assert all(i % 2 for _, i in pure)
    assert {i for a, i, j in closed if a == 5 and j == 4} == {1, 3, 5, 7}
    for f in (Q(1, 8), Q(1, 4)):
        weights = [(-a+k*f, i, j) for a, k, i, j in remainder]
        m = min(w for w, _, _ in weights)
        face = {(i, j) for w, i, j in weights if w == m}
        assert m == f-Q(3, 4)
        assert face == ({(6, 1), (0, 1), (0, 5), (2, 1)}
                        if f == Q(1, 8) else {(0, 1)})
        weights = [(-a+2*i*f, i) for a, i in pure]
        m = min(w for w, _ in weights)
        assert m == -2+6*f
        assert {i for w, i in weights if w == m} == ({3, 7} if f == Q(1, 8) else {3})
    print("Second-ray root-center and remainder bounds passed")


def check_vertical():
    # t=D^(1/8). A=t^-2(1+x), J=t^-7 H.
    normalized = {(8*a-2*i-7*j, j, i) for a, i, j in closed}
    first = swap(translate(normalized, 0, 0))
    positive = [((1, 0, 0), True), ((0, 1, 0), True)]
    certify(first, [(10, 1, 4), (10, 5, 0), (5, 0, 1)],
            positive + [((0, -1, Q(5, 3)), False)])
    # H=T+x+t^(-5/4), then T=xW and x=W²+K.
    second = translate(translate(first, 0, 1), -Q(5, 4), 0)
    certify(second, [(10, 1, 4), (10, 7, 0), (5, 0, 1)],
            [((1, 0, 0), True), ((-1, 0, Q(5, 4)), True), ((-1, 1, 0), True)])
    third = translate({(a, j, i+j) for a, i, j in second}, 0, 2)
    certify(third, [(10, 8, 3), (5, 3, 0)],
            [((1, 0, 0), True), ((-1, 0, Q(5, 11)), False), ((-2, 1, 0), True)])
    print("All three vertical-ray support bounds passed")


if __name__ == "__main__":
    check_open_ray()
    check_vertical()
