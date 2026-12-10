"""Exact symbolic checks for the curve in HOSTILE_WILD_SURFACE.md."""

from itertools import product

from sympy import GF
from sympy.polys.rings import ring


def check_projections(p):
    polys, t, r, z = ring("t,r,z", GF(p))
    d = 1 - t ** (p - 1)

    def P(x):
        return x**p - x

    def Q(x):
        return x**p - t ** (p - 1) * x

    def A(x):
        return x**p - (t**p - t) ** (p - 1) * x

    def B(x):
        return x**p - d ** (p - 1) * x

    u = A(P(r))
    assert B(Q(r)) == u
    assert B(z + d*r) - A(z) == d**p * (P(r) - z)

    directions = [(1, b) for b in range(p)] + [(0, 1)]
    for a, b in directions:
        c = a + b*t

        def linear(x):
            return c*x**p - c**p*x

        assert a*P(r) + b*t*Q(r) == linear(r)
        kernel = [(i, j) for i, j in product(range(p), repeat=2)
                  if not linear(i + j*t)]
        assert set(kernel) == {(a*k % p, b*k % p) for k in range(p)}
        complement = t if a else polys.one
        h = linear(complement)
        assert h
        assert c**p*u == linear(r)**p - h ** (p - 1) * linear(r)
        assert linear(r + c) == linear(r)

    for m in range(2, 7):
        if m % p:
            # The highest degree remaining after cancellation of degree pm
            # exceeds both m and p, the degrees of the lower correction terms.
            leading_removed = A(z)**m - z ** (p*m)
            expected = p*(m - 1) + 1
            assert leading_removed.degree(z) == expected
            assert expected > max(m, p) and expected % p == 1


if __name__ == "__main__":
    for prime in [2, 3, 5, 7]:
        check_projections(prime)
        print(f"p={prime}: all {prime + 1} projective directions and AS pole checks passed")
