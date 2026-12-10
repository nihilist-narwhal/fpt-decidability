"""Exact identities and open-endpoint comparisons for QUINTIC_TRANSITION_SMALL_X."""

from fractions import Fraction as F

from sympy import Poly, symbols, together


def equal(lhs, rhs):
    difference = lhs - rhs
    numerator, _ = together(difference).as_numer_denom()
    variables = sorted(difference.free_symbols, key=str)
    if not variables:
        return int(numerator) % 2 == 0
    return Poly(numerator, *variables, modulus=2).is_zero


def wp(value):
    return value**2 + value


def check_charts():
    # a=s^(1/8), r=s^(x/2). Both are positive monomials. Working with
    # independent symbols tests identities for every permitted x.
    a, r, X, V, J, Z = symbols("a r X V J Z")
    U = a**8*r**2*X
    k = r**-10*X**-5
    F0 = 1+k
    L = a**4*r*V
    P0 = a**4*r**-4*X**-2
    T0 = U*P0
    P = P0+L
    T = T0*(1+J)
    C = a**-20*U*F0
    assert equal(P0**2, U*k)

    original_aux = P**2 + U*F0*(1+P) + k**2*T/F0
    first_aux = L**2 + U*(1+F0*L+P0/F0) + k**2/F0*U*P0*J
    assert equal(original_aux, first_aux)

    original_rhs = (
        a**-80*U**4*F0*T**3
        + (a**-40*U**2*F0*(1+P) + U**-2/F0)*T
        + U**-1*(1+P)
    )
    first_rhs = (
        C*(J**3+J**2+(P0+L)*(1+J))
        + U**-2*T0/F0*(1+J)
        + U**-1*(1+P0+L)
    )
    assert equal(original_rhs, first_rhs)
    C0 = a**20*U**-4
    assert equal(C, C0+a**-20*U)
    assert equal(C*P0+U**-1, a**40*U**-6)
    shift = (a**10*U**-2+a**-10*L)*J + a**20*U**-3
    shifted_rhs = (
        C*(J**3+P0*J+L*(1+J)) + a**-20*(U+L**2)*J**2
        + U**-2*T0/F0*(1+J) + U**-1*(P0+L) + shift
    )
    assert equal(first_rhs + wp(shift), shifted_rhs)
    # The residual quadratic is replaced modulo the auxiliary equation.
    replacement = C*L + a**-20*U*P0/F0 + C*(k/F0)**2*P0*J
    assert equal(a**-20*(U+L**2)+replacement, a**-20*first_aux)

    # r_* = 1/4-x and M = 3/4+7x.
    Jz = a**2*r**-2*X**-1*Z
    scale = a**-6*r**-14
    assert equal(C*(Jz**3+P0*Jz), scale*X**-7*(1+r**10*X**5)*(Z**3+Z))
    f = X**-7/(1+r**10*X**5)
    remainder = X*(F0*L+P0/F0)
    beta_scale = a**6*r**-16
    assert equal((L**2+U*(1+F0*L+P0/F0)+k**2/F0*U*P0*Jz)/(a**8*r**2),
        V**2+X+beta_scale*f*Z+remainder
    )


def check_divided_difference():
    t, e, v, X, Xs, S, V, remainder = symbols("t e v X Xs S V rem")

    def f(value):
        return value**-7/(1+v*value**5)

    # The apparent X-Xs denominator cancels and the remaining denominator
    # is a product of units at X,Xs units and v of positive value.
    denom_units = X**7*Xs**7*(1+v*X**5)*(1+v*Xs**5)
    def power_difference(n):
        return sum(X**i * Xs**(n-1-i) for i in range(n))
    diff = (power_difference(7) + v*power_difference(12))/denom_units
    assert equal((X+Xs)*diff, f(X)+f(Xs))
    residual_actual = X+t*f(X)*(1+e)+remainder+V**2
    residual_center = Xs+t*f(Xs)+V**2
    assert equal((X+Xs)*(1+t*diff)+t*f(X)*e+remainder, residual_actual+residual_center)
    # Square-root center: write t=T^2 and v=v0^2 symbolically.
    assert equal((S+t*S**-7/(1+v*S**5)+V)**2,
        S**2+t**2*(S**2)**-7/(1+v**2*(S**2)**5)+V**2
    )


def check_final_weights():
    # A linear expression is strictly positive in the open interval if
    # it is nonnegative at both endpoints and positive at either endpoint.
    gaps = []
    for x in (F(1, 14), F(3, 32)):
        alpha = (1+x)/2
        h = F(3, 2)+4*x
        p = F(1, 2)-2*x
        rstar = F(1, 4)-x
        cstar = h-alpha
        M = h-3*rstar
        delta = M-cstar
        beta = F(3, 4)-8*x
        assert alpha-5*x == delta+beta
        gaps.append((
            rstar, beta, delta, p-delta, p+5*x-delta, 5*x-delta,
            cstar-M/2, cstar-(h/2-rstar),
            cstar-(F(5, 4)-alpha-rstar), cstar-(1+x-p),
            cstar-(F(1, 2)+3*x), cstar-p,
        ))
    for left, right in zip(*gaps, strict=True):
        assert min(left, right) >= 0 and max(left, right) > 0


if __name__ == "__main__":
    check_charts()
    check_divided_difference()
    check_final_weights()
    print("Small-x auxiliary equations, AS shifts, regular difference quotient and weights passed.")
