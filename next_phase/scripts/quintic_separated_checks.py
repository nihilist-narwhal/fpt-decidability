"""Exact characteristic-two checks for the hidden quintic's separated balance."""

from sympy.polys.domains import GF
from sympy.polys.fields import field


def wp(x):
    return x**2 + x


def check_initial_scaling():
    # a=s^rho, g=s^(gamma/4), and B=96*rho+8*gamma.
    _, a, g, v, lam, x = field("a,g,v,lam,x", GF(2))
    b = a**-96 * g**-32
    base_u = a**2 * v**2 / lam
    critical_h = a**16 * g**8 * lam**6 / v**8 * x
    # Compare the two sides of the scaling of the previously translated quintic.
    cubic = b * base_u**16 * critical_h**3
    first_linear = a**-48 * g**-16 * base_u**8 * lam**4 * critical_h
    second_linear = a**-24 * g**-8 * lam**2 * critical_h
    quintic = b * critical_h**5
    p = a**-16 * g**-8 * v**8 * lam**2
    q = a**-16 * g**8 * lam**30 / v**40
    r = a**-8 * lam**8 / v**8
    assert cubic + first_linear == p * (x + x**3)
    assert second_linear == r * x
    assert quintic == q * x**5


def check_exact_center():
    # Use r=J^2 and alpha=(J+1)/J^2. This enforces the defining equation
    # for the chosen center without using a truncation of its Hensel series.
    _, j, x, p, k = field("j,x,p,k", GF(2))
    r = j**2
    alpha = (j + 1) / r
    assert r + 1 == alpha**2 * r**2
    assert j + alpha == 1 + alpha**3 * r**2

    def f(z):
        return z + z**3 + alpha**4 * z**5

    assert f(r) == 0
    assert 1 + r**2 + alpha**4 * r**4 == 0
    assert f(r+x) == x**3 + alpha**4*x**5 + alpha**4*r*x**4 + r*x**2

    # Independently check the full first AS shift, including its new linear
    # term and the square root of the constant. Here P=p^2 and R=k^2.
    original = p**2*f(r+x) + k**2*(r+x)
    shift = p*alpha**2*j*x**2 + p*j*x + k*j
    translated = (
        p**2*x**3 + p**2*alpha**4*x**5 + p*alpha**2*j*x**2
        + (p*j + k**2)*x + k*j
    )
    assert original + wp(shift) == translated


def check_final_chart():
    # J=r_1 is a unit, r=J^2, and t is the final integral scalar T.
    # Keep J formal after the center identities. The final remainder must
    # work for any such unit, hence also for the Hensel-selected J.
    _, a, g, v, j, t = field("a,g,v,j,t", GF(2))
    lam = 1 + a*v
    alpha = g**4 * lam**7 / v**12
    root_p = a**-8 * g**-4 * v**4 * lam
    root_q = a**-8 * g**4 * lam**15 / v**20
    root_r = a**-4 * lam**4 / v**4
    assert root_q**2 == root_p**2 * alpha**4
    assert root_r**2 == root_p * alpha
    high_scale = a**-4 * g**-2  # s^(-p_0)
    threshold_scale = a * high_scale
    h = g**6 * lam**11 / v**18 * j**2
    assert h**2 == lam * alpha**3 * j**4

    z = t + h
    w = 1 + z
    displacement = a**4 * g**2 / v**2 * w
    # Exact RHS of (2), after using j+alpha=1+alpha^3*j^4 for the
    # linear coefficient and j=1+alpha*j^2 for the final constant.
    rhs = (
        root_p**2 * displacement**3
        + root_q**2 * displacement**5
        + root_q * j * displacement**2
        + root_p * (1 + alpha**3*j**4) * displacement
        + root_r * (1 + alpha*j**2)
    )
    central_terms = high_scale * v**2 * (lam**2*w**3 + lam*w + h**2*w)
    assert rhs == (
        central_terms + root_r * (1 + alpha*j**2)
        + root_q**2 * displacement**5 + root_q * j * displacement**2
    )
    shifts = (
        a**-2 * lam**2 / v**2,  # square part of the first constant
        a**-2 * g**2 * lam**5 / v**8 * j,  # square part of the second
        a**-2 * g**-1 * v*z,
        a**-2 * g**-1 * v*h,
        a**-2 * g**2 * lam**5 / v**8 * j*t,
    )
    for shift in shifts:
        rhs += wp(shift)
    leading = high_scale*v**2*t**3 + threshold_scale*v**3*(1+t)
    relative_remainder = (rhs - leading) / threshold_scale

    # A surviving monomial a^i g^k has excess value i*rho+k*gamma/4.
    # Integral (i,k) >= (0,0), with at least one strictly positive,
    # proves excess for EVERY rho,gamma>0. Factors of unit v,j may
    # have signed exponents; integral t must never occur in a denominator.
    (denominator,) = relative_remainder.denom
    assert denominator[4] == 0
    for exponent in relative_remainder.numer:
        i, k, _, _, t_power = (
            a_exp - b_exp for a_exp, b_exp in zip(exponent, denominator, strict=True)
        )
        assert i >= 0 and k >= 0 and (i, k) != (0, 0)
        assert t_power >= 0
    return len(relative_remainder.numer)


if __name__ == "__main__":
    check_initial_scaling()
    check_exact_center()
    count = check_final_chart()
    print(f"Separated quintic identities passed; {count} remainder monomials above threshold.")
