"""Exact characteristic-two identities for the hidden-coefficient quintic."""

from itertools import product

from proof_decrease_checks import Laurent


def symbols():
    return [
        Laurent([tuple(int(i == column) for i in range(4))])
        for column in range(4)
    ]


def as_reduction(polynomial):
    """Reduce Laurent monomials modulo differences Q^2+Q.

    The first variable represents b^(1/64), so all scales in the chart
    identities already have integral exponents.
    """
    result = Laurent()
    for exponent in polynomial:
        while any(exponent) and all(n % 2 == 0 for n in exponent):
            exponent = tuple(n // 2 for n in exponent)
        result += Laurent([exponent])
    return result


def positive_charts():
    root, u, h, _ = symbols()
    one = root**0
    b, square_root, fourth_root, d = (root**n for n in (64, 32, 16, 4))

    def original(z, u):
        return b * (z + u**16 * z**3 + z**5)

    def first(h, u):
        linear = b * u**16 + square_root * u**8 + fourth_root
        return b * h**5 + b * u**16 * h**3 + linear * h + d * u

    def second(h, u):
        linear = b * u**24 + square_root * (u**10 + u**8) + fourth_root * (u + one)
        return b * h**5 + b * u**16 * h**3 + linear * h + fourth_root * u**7 + root**8 * u**3

    def third(h, u):
        linear = b * u**28 + square_root * (u**11 + u**10 + u**8) + fourth_root * (u + one)
        constant = square_root * u**17 + fourth_root * u**7 + root**2 * u
        return b * h**5 + b * u**16 * h**3 + square_root * u**3 * h**2 + linear * h + constant

    assert as_reduction(original(h + one, u)) == as_reduction(first(h, u))
    assert as_reduction(first(h + u**4, u)) == as_reduction(second(h, u))
    assert as_reduction(second(h + u**6, u)) == as_reduction(third(h, u))

    def first_rectangle(h, u):
        return d * (h**5 + (one + u**16) * h) + root * u

    def second_rectangle(h, u):
        return d * (h**5 + (one + u**8 + u**24) * h) + root**2 * (u*h + u**7 + u**3)

    assert first(root**-12 * h, root**-3 * u) == (
        first_rectangle(h, u) + d**-5 * u**16 * h**3 + d**-1 * u**8 * h)
    assert second(root**-12 * h, root**-2 * u) == (
        second_rectangle(h, u) + d**-1 * u**16 * h**3 + u**10 * h)

    v = one + u
    assert as_reduction(first_rectangle(h + v**4, u)) == as_reduction(
        d * h**5 + root * (h + one) * v + root)
    v = one + u**2 + u**6
    assert as_reduction(second_rectangle(h + v, u)) == as_reduction(
        d * h**5 + root * h + root**2 * u * (one + h + h**2 + u**2 * h**2))

    delta = h**2 + u * (one + h)
    m = one + u**2 + u**3 * (one + h)
    z = one + u**4 + u**6 + u**7 * (one + h)
    assert z == m**2 + u**6 * delta
    assert as_reduction(original(z, u)) == as_reduction(
        b * u**34 * delta**3 + square_root * m * u**14 * delta)


def guard_and_critical_roots():
    s, lam, d, x = symbols()
    one = s**0
    u = lam + lam**-1
    c = d**2 + u**8 * (u**2 + one)
    n = u**11 + s**2 * u**6

    def scaled_guard_factor(l):
        return (d + u**4 * l**2)**2 + s**2 * u**6 * l

    assert scaled_guard_factor(lam) == c + n * lam
    assert scaled_guard_factor(lam) * scaled_guard_factor(lam**-1) == c**2 + u*c*n + n**2
    assert lam**8 == one + u**4 + u**6 + u**7 * lam

    # Both exact roots z0 at U=lambda+lambda^-1, and the factorization
    # before division by G. This identity applies at positive and negative scales.
    for exponent, root in product((2, 4, 8, 16), (lam, lam**-1)):
        g = u**exponent
        z0 = root**exponent
        z = z0 * (one + x)
        assert z0**2 + g*z0 + one == Laurent()
        assert z**2 + g*z + one == z0*x*(g + z0*x)


if __name__ == '__main__':
    positive_charts()
    guard_and_critical_roots()
    print("Verified the positive chart translations and scale changes, "
          "the original-coordinate guard, and the critical-root factorizations.")
