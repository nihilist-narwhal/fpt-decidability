"""Verify the two Newton error bounds of QUINTIC_TRANSITION_ENDPOINT_RAY.md."""

from fractions import Fraction as Q
from itertools import product


class Laurent(frozenset):
    """A Laurent polynomial over F_2, represented by its surviving monomials."""

    def __add__(self, other):
        return Laurent(self.symmetric_difference(other))

    def __mul__(self, other):
        terms = set()
        for a, b in product(self, other):
            terms.symmetric_difference_update({tuple(m + n for m, n in zip(a, b))})
        return Laurent(terms)

    def __pow__(self, n):
        if len(self) == 1:
            return Laurent([tuple(n * k for k in next(iter(self)))])
        assert isinstance(n, int) and n >= 0
        result = one
        factor = self
        while n:
            if n & 1:
                result *= factor
            factor = Laurent(tuple(2 * k for k in term) for term in factor)
            n //= 2
        return result


one = Laurent([(0, 0, 0)])
s = Laurent([(1, 0, 0)])
x = Laurent([(0, 1, 0)])
v = Laurent([(0, 0, 1)])


def wp(term):
    return term**2 + term


def centered_support(poly):
    """Clear the unit X-denominator, then set X=1+A (V is unchanged)."""
    shift = max(0, -min(i for _, i, _ in poly))
    terms = set()
    for scale, i, j in poly:
        degree = i + shift
        for k in range(degree + 1):
            if (k & degree) == k:
                terms.symmetric_difference_update({(scale, k, j)})
    return terms


def main():
    # s has value 1 in the endpoint units.  B clears the only nonmonomial
    # denominator of the small-transition equation and is a unit throughout.
    B = one + s**30 * x**5
    p0 = s**20 * x**-2
    ell = s**35 * v
    C = s**-120 * x**-4 * B
    z = B * x**7 * (v**2 + x) + s**5 * B**2 * x**3 * v + s**50 * x**11
    j = s**10 * x**-1 * z

    # Check the small chart's auxiliary equation without any cancellation
    # assumptions about V.  R0=X(F L + P0/F), F=s^-30 X^-5 B.
    r0_times_B = s**5 * x**-4 * B**2 * v + s**50 * x**4
    assert B * (v**2 + x) + x**-7 * z + r0_times_B == Laurent()

    # B times the exact RHS minus its lower-field constant (small-chart eq. 1).
    rhs = B * C * (j**3 + j**2 + (p0 + ell) * (one + j))
    rhs += s**-20 * x**2 * (one + j)
    rhs += B * s**-70 * x**-1 * (one + p0 + ell)

    shift = (s**-60 * x**-2 + s**-45 * v) * j + s**-50 * x**-3
    a = one + x
    # Squares of this second shift are the discarded square terms from
    # X^-7(Zc^3+Zc); Zc=X^7(X+V^2).
    second_shift = s**-45 * (a**8 + x**8 * v + x**7 * v**2 + x**7 * v**3 + v)
    rhs += B * wp(shift + second_shift)
    candidate = s**-90 * (a**17 + a * x**14 * v**4) + s**-85 * x**-4 * v
    error = rhs + B * candidate

    # Every error has weight > -85+w(V) on 0<w(V)<5/3 and w(A)>0.
    # Check the two endpoints of the affine excess; i*w(A) is nonnegative.
    for scale, i, jv in centered_support(error):
        left = scale + 85
        right = left + (jv - 1) * Q(5, 3)
        assert min(left, right) >= 0
        assert i > 0 or max(left, right) > 0

    # Substitute V=A^4 X^-3 (1+G). Track X as a separate unit until
    # all denominators have been cleared; then expand X=1+A exactly.
    terms = [(scale, i - 3 * jv, 4 * jv, jv) for scale, i, jv in error]
    # A final AS shift removes the square s^-85 A^4 X^-8, leaving its root.
    for scale, i, _ in B:
        terms.append((scale - Q(85, 2), i - 4, 2, 0))
    shift_x = max(0, -min(i for _, i, _, _ in terms))
    support = set()
    for scale, i, power_a, power_binomial in terms:
        degree = shift_x + i
        for m in range(degree + 1):
            if (m & degree) != m:
                continue
            for n in range(power_binomial + 1):
                if (n & power_binomial) == n:
                    support.symmetric_difference_update({(scale, m + power_a, n)})

    # Every coefficient of G^n has weight > -85+5t, 0<t<5/13.
    # This bound also holds with the normalized A left indeterminate.
    for scale, power_a, _ in support:
        left = scale + 85
        right = left + (power_a - 5) * Q(5, 13)
        assert min(left, right) >= 0 and max(left, right) > 0
    print("Verified the exact auxiliary identity and both Newton error bounds.")


if __name__ == "__main__":
    main()
