"""Exact identities for the three-dimensional additive cubic and its twist."""

from sympy import Matrix, Poly, cancel, diff, fraction, symbols

r, t, z, x, y, a, b, h, k, z0, z1, z2 = symbols("r t z x y a b h k z0 z1 z2")


def zero_in_characteristic_three(expression, *variables):
    numerator, _ = fraction(cancel(expression))
    assert Poly(numerator, *variables, modulus=3).is_zero


def derivation(expression):
    return r * diff(expression, r)


def check_matrix():
    matrix = Matrix([[-z, -t*y, -t*x], [-x, 1-z, -t*y], [-y, -x, -1-z]])
    zero_in_characteristic_three(matrix.det() - (z-z**3-t*x**3-t**2*y**3),
                                 z, t, x, y)


def check_twist():
    # ct(f) = f-D²f on the cubic algebra, also on rational functions of r.
    # r³=t is a constant of D in characteristic three.
    parameter = a+b*r
    value = h*b*r/(parameter**2-h)
    zero_in_characteristic_three(value**3 - h*(value-derivation(derivation(value))),
                                 h, r, a, b)
    # Cross-multiplied log derivative, with q²=h.
    q = symbols("q")
    w = (parameter+q)/(parameter-q)
    zero_in_characteristic_three(q*derivation(w)/w - value.subs(h, q**2),
                                 q, r, a, b)


def check_slice():
    value = z0+z1*r+z2*r**2
    squared = Poly((value+k)**2, r).rem(Poly(r**3-t, r))
    coeff = squared.nth(2)
    zero_in_characteristic_three(coeff-(z1**2-(z0+k)*z2), k, z0, z1, z2)
    zero_in_characteristic_three(coeff.subs(k,z1**2/z2-z0), z0, z1, z2)


def check_mixed_cubic():
    u, lam = symbols("u lam")
    root_candidate = -t*u/lam
    residual = t+t**2*root_candidate**3+lam*root_candidate
    assert cancel(residual - t*(1-u-t**4*u**3/lam**3)) == 0

    c = -(t**-2 + 2*t**-1)
    assert cancel(t*t**-3 + t**2*t**-3 + t**2*t**-3 + c) == 0
    assert cancel(t**2*t**-3) == t**-1

    cases = 0
    for vx in range(-6, 7):
        for vy in range(-6, 7):
            for vz in range(-6, 7):
                weights = [3*vz, 1+3*vx, 2+3*vy]
                minimum = min(weights)
                assert weights.count(minimum) == 1
                for vl in (2, 3, 7, 19):
                    mixed = vl+2*vx+vy
                    assert mixed > minimum
                    if minimum >= 0 or minimum+vl >= 2:
                        assert mixed > 0
                    cases += 1
    print(f"Mixed cubic: two symbolic identities and {cases} value comparisons")


if __name__ == "__main__":
    check_matrix()
    check_twist()
    check_slice()
    check_mixed_cubic()
    print("Passed: determinant, twist equation, logarithmic derivative, and slice identities")
