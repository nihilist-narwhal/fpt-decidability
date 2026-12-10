"""Check the collision-interval ordinate changes as rational identities in characteristic two."""

from sympy import Poly, symbols, together


def artin_schreier(value):
    return value**2 + value


def main():
    # t^4 = tau, m^8 = mu. These variables clear the fractional monomial powers.
    t, m, x, v = symbols("t m x v")
    tau = t**4
    mu = m**8

    def verify(lhs, rhs):
        numerator, _ = together(lhs - rhs).as_numer_denom()
        assert Poly(numerator, t, m, x, v, modulus=2).is_zero

    j = x * (1 + tau * v)
    # Eliminate Q by the coefficient equation. The four symbols are independent.
    Q = x**10 * (j + v**2) / mu
    q = Q + 1
    M = 1 + tau**4 * x**2 * (1 + tau * v)**2 + tau**6 * mu * Q / x**8
    f0 = tau**-14 * mu**-1 * x**4 * (Q**3 + M * Q)
    f2 = (
        tau**-14 * mu**-1 * x**4 * q**3
        + (tau**-10 * mu**-1 * x**6 * (1 + tau * v)**2
           + tau**-7 * m**-4 * x**2 + tau**-4 * x**-2
           + tau**-5 * m**4 * x**-8) * q
        + t**-10 * m**-2 * x * v
        + tau**-2 * x**-1 + t**-10 * m**2 * x**-4
    )
    first_shift = (
        tau**-7 * m**-4 * x**2 * q
        + tau**-5 * m**-4 * x**3 * (1 + tau * v)
        + tau**-4 * x**-2 * Q
        + t**-10 * m**-2 * x * v
        + t**-10 * m**2 * x**-4 + tau**-2 * x**-1
    )
    verify(f0 + artin_schreier(first_shift), f2)

    a = q / tau**2 + j
    t0 = 1 + tau * m**4 * x**-5
    p0 = v + m**4 * x**-5
    C = p0 / t0
    k0 = tau * m**4 * x**-5 / t0
    verify(j, C**2 + k0**2 * a)
    f4 = (
        tau**-8 * mu**-1 * x**4 * a**3 / t0**2
        + (tau**-5 * m**-4 * x**2 + tau**-4 * m**-4 * x**2 * C
           + tau**-2 * x**-2) * a
        + tau**-1 * v / x
    )
    second_shift = (
        t**-10 * m**-2 * x * v + t**-10 * m**2 * x**-4
        + tau**-4 * m**-4 * x**2 * C * a
    )
    verify(f2 + artin_schreier(second_shift), f4)

    scale = t**6 * m**2
    h = a / scale + t0 / x
    d = t**-14 * m**-2
    last_shift = t**-7 * m**-1 * x**2 * h / (t0 * p0)
    difference = m**4 * x**-6 + v / p0**2 + mu * tau * (j + a) / (x**11 * p0**2)
    verify(t0 / x + p0**-2, tau * difference)
    f5 = (
        d * x**4 * h**3 / t0**2 + d * tau * x * p0
        + d * tau * x**4 * difference * h**2 / t0**2 + last_shift
        + d * tau * x**2 * C * h
        + tau**-2 * scale * x**-2 * (h + t0 / x)
        + v / (tau * x)
    )
    verify(f4 + artin_schreier(last_shift), f5)
    print("Verified the three Artin–Schreier shifts and both coefficient identities.")


if __name__ == "__main__":
    main()
