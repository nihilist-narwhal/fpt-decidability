"""Check normalized Hahn coefficients on finite initial segments of the shared cut."""

from math import lcm

from sympy.polys.domains import GF
from sympy.polys.rings import ring


def coefficient_in_z(poly, degree, t):
    return sum(
        (int(coeff) * t**i for (i, j), coeff in poly.items() if j == degree),
        t.ring.zero,
    )


def first_in_z(poly, t):
    degree = min(j for _, j in poly)
    return degree, coefficient_in_z(poly, degree, t)


def check(prime, exponent, second_digit):
    _, t, z = ring("t,z", GF(prime))
    p = prime
    scale = lcm(2, 3, p)
    s = z**scale
    # r = s^-1 + second_digit*s^-1/2 + s^-1/3
    rho = 1 + second_digit * z ** (scale // 2) + z ** (2 * scale // 3)
    d = 1 - t ** (p - 1)
    u0 = (t**p - t) ** (p - 1)
    u1 = -(1 + u0)
    assert u1 == -(d ** (p - 1)) - t ** (p * (p - 1))
    unit_u = rho ** (p*p) + u1 * s ** (p*p-p) * rho**p + u0 * s ** (p*p-1) * rho
    unit_q = rho**p - t ** (p-1) * s ** (p-1) * rho
    assert unit_u == unit_q**p - d ** (p-1) * s ** (p*p-p) * unit_q

    # Normalize the error after subtracting B(J0) by multiplying by s^D.
    for deficit in (1, p*p-1, p*p, p*p+1, 2*p*p):
        normalized_error = (
            unit_u**exponent - rho ** (p*p*exponent)
            + d ** (p-1) * z ** (scale*deficit*(p-1)//p) * rho ** (p*exponent)
        )
        first = scale * (p*p-p)
        second = scale * deficit * (p-1) // p
        expected = (exponent * u1 if first <= second else 0) + (
            d ** (p-1) if second <= first else 0
        )
        assert first_in_z(normalized_error, t) == (min(first, second), expected)

    if exponent % p == 1:
        h = (exponent-1) // p
        center_unit = unit_u**h
        final_error_scaled = d ** (p-1) * (center_unit - center_unit**p) * unit_q
        degree, _ = first_in_z(final_error_scaled, t)
        assert degree >= p * scale
        if p >= 3:
            assert degree > p * scale
        else:
            assert coefficient_in_z(final_error_scaled, p * scale, t) == (
                d * h * (second_digit + 1 + t + t*t)
            )


if __name__ == "__main__":
    for prime, exponent in [(2, 3), (2, 5), (3, 2), (3, 4), (5, 2)]:
        for second_digit in (0, 1):
            check(prime, exponent, second_digit)
    print("Passed 50 leading-coefficient and 6 resonance cases.")
