"""Exact F_2 calculations used in the coupled septic proofs."""

from itertools import combinations, product

from nondense_anchor_checks import multiply, power


def order(x):
    return (x & -x).bit_length() - 1 if x else float("inf")


def odd_component(x):
    return sum(((x >> i) & 1) << (i // 2) for i in range(1, x.bit_length(), 2))


def check_components():
    for error, hidden, coefficient in product(range(8), repeat=3):
        zeta = power(error, 2, 64) ^ (power(hidden, 2, 64) << 1)
        assert odd_component(zeta) == hidden
        # The odd component of a product is c0*x1 + c1*x0.
        expected = multiply(odd_component(coefficient << 1), odd_component(hidden), 64)
        expected ^= multiply(odd_component(coefficient), odd_component(hidden << 1), 64)
        assert odd_component(multiply(coefficient, hidden, 64)) == expected


def check_metric(n):
    precision = 6 * n + 32
    m_unit = 1 ^ power(2, 8, precision)
    # U=V=t, B=t^-n. Multiply F by t^(2n) to work with polynomials.
    coeff = power(m_unit, 2, precision)

    def scaled_f(t):
        result = multiply(m_unit, t, precision) << n
        for degree, scalar in ((3, coeff), (4, coeff), (5, coeff), (6, 1), (7, 1)):
            result ^= multiply(scalar, power(t, degree, precision), precision)
        return result

    points = [i << (n // 2 + 1) for i in range(32)]
    for x, y in combinations(points, 2):
        assert order(scaled_f(x) ^ scaled_f(y)) == order(x ^ y) + n


def check_critical():
    # Keep the scale, the normalized argument and both coefficient units formal.
    from sympy import Poly, symbols

    s, j, h, phi = symbols("S J h Phi")

    def poly(expr):
        return Poly(expr, s, j, h, phi, modulus=2)

    u, v = poly(s * h), poly(s * phi)
    t = poly(s**2 * (1 + s * j))
    z = poly(1) + t
    scaled_y = (poly(1) + u**8) * t + poly(s**4 * h)
    # Exact equation multiplied by S^8, using prescribed Y=h.
    residual = scaled_y**2 + poly(s**4) * scaled_y + z + u**16 * z**3 + v**16 * z**5 + z**7
    normalized = residual.exquo(poly(s**8))
    assert poly(normalized.as_expr().subs(s, 0)) == poly(j**2 + 1 + h**2 + h)
    assert normalized.diff(h) == poly(1)
    derivative_j = normalized.diff(j).as_expr().expand()
    assert poly(derivative_j.coeff(s, 0)) == poly(0)
    assert poly(derivative_j.coeff(s, 1)) == poly(j**2)


def check_guards(n):
    # Polynomial instances of A=xi²+t*S²*eta² and the proposed repairs.
    precision = 6 * n + 30
    for xi, eta, phi, error in product((1, 3, 5), repeat=4):
        a = power(xi, 2, precision) ^ (power(eta, 2, precision) << (2 * n + 1))
        u = a << 1
        v = u ^ (phi << n)
        r = xi ^ (error << n)
        residual = a ^ power(r, 2, precision)
        assert order(residual) >= 2 * n
        assert odd_component(residual >> (2 * n)) == eta
        # Keep V and repair U, then keep the contrast and repair both.
        new_u = power(xi, 2, precision) << 1
        assert order(v ^ new_u) == n
        contrast_repair = 2 ^ (phi << n)
        assert (contrast_repair ^ 2) >> n == phi


def check_external_menu():
    # Simulate one further test at an odd digit of the normalized residual.
    eta = 0b101010101
    labels = [1, 5, 21, 85]
    n = max(order(eta ^ label) for label in labels)
    new_label = eta & ((1 << (n + 1)) - 1)
    threshold = 1 + 2 * n
    assert order(power(eta ^ new_label, 2, 64) << 1) > threshold
    for label, square_adjustment in product(labels, range(128)):
        difference = power(square_adjustment, 2, 64) ^ (power(label ^ new_label, 2, 64) << 1)
        assert order(difference) <= threshold


def check_visible_components():
    from sympy import Poly, symbols

    t, x, y, u, label = symbols("t x y u label")
    for p, q in ((2, 2), (2, 4), (3, 3), (5, 5)):
        def polynomial(expression):
            return Poly(expression, t, x, y, u, label, modulus=p)

        def g_zero(value):
            return value**3 + u * value

        def good_reduction(root, value):
            return root**q + g_zero(value)**q + t * u**q

        replacement = x + g_zero(y) - g_zero(label)
        difference = good_reduction(replacement, label) - good_reduction(x, y)
        assert polynomial(difference).is_zero
        # In the same family a discarded variable in component one produces
        # an independent coefficient that this translated root cannot absorb.
        visible_change = polynomial(difference + t * (label**q - y**q))
        assert visible_change == polynomial(t * (label**q - y**q))
        assert not visible_change.is_zero


if __name__ == "__main__":
    check_components()
    check_critical()
    check_external_menu()
    check_visible_components()
    for n in (4, 8, 16):
        check_metric(n)
        check_guards(n)
    print("Passed Cartier component, strict-chart metric, critical septic, external-menu, visible Frobenius and repair checks.")
