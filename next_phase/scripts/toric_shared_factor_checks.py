"""Exact characteristic-p checks for the partial and saturated shared-factor charts."""

from math import gcd

from sympy import GF
from sympy.polys.rings import ring


def check_partial(p, q, r, k, m, d):
    g = gcd(q, d)
    assert 1 < g < q
    Q, D, P = q // g, d // g, r * g
    assert P > Q and Q % p == 0
    j = -pow(D, -1, Q) % Q
    i = (1 + D * j) // Q
    assert Q * i - D * j == 1

    algebra, R, S, T, U = ring("R,S,T,U", GF(p))
    A = R**Q * S**j
    G = R**D * S**i
    V = A**k * (G - 1)
    W1 = 1 + U**p + A
    B1 = 1 + A**D * W1
    Z = -W1 + B1 * S
    inside = A**(Q*k) + B1 * V**Q
    assert inside**g == A**(q*k) + (1 + A**d * W1**g) * V**q
    assert inside == A**(Q*k+D) * Z
    n = m + (Q*k+D)*P
    assert A**m * inside**P == R**(Q*n) * S**(j*n) * Z**P
    assert (j*n) % p and (Q*k+D) % p
    assert Q*n//p - (Q*k+D) == Q*m//p + (Q*P//p-1) * (Q*k+D)

    root_A = R**(Q//p) * T**j
    root_W = 1 + U + root_A
    root_Z = -root_W + (1 + root_A**D * root_W) * T
    assert root_Z**p == Z.compose(S, T**p)
    assert root_Z.diff(T).evaluate(R, 0) == algebra.domain.one


def check_saturated(p, q, r, k, m, d):
    assert d % q == 0
    D, P = d // q, q*r
    algebra, A, S, U = ring("A,S,U", GF(p))
    W1 = 1 + U**p + A**(p if D % p == 0 else 1)
    B1 = 1 + A**D * W1
    Z = -W1 + B1 * S
    V = A**k * (A**D * S-1)
    n = m + (k+D)*P
    assert (A**k+B1*V)**q == A**(q*k)+(1+A**d*W1**q)*V**q
    assert A**m * (A**k+B1*V)**P == A**n * Z**P
    assert B1 * (V + A**k) == A**(k+D) * (Z+W1)
    if D % p == 0:
        root_W = 1 + U + A
        root_B = 1 + A**(D//p) * root_W
        assert root_W**p == W1 and root_B**p == B1
        assert (A**((k+D)//p) * root_W)**p == A**(k+D) * W1


def check_saturated_recenter(p, P, k, m, D):
    ell = k+D
    n = m+ell*P
    h = 1
    while (n-ell) % (p*h) == 0:
        h *= p
    B, C = (n-ell)//h, P//h
    assert h < P and B % p and C % p == 0
    _, A0, H, Z = ring("A0,H,Z", GF(p))
    U = 1-H**B
    A = A0*H
    # With constants suppressed via the exact defining monomial for A0,
    # the upper-to-lower ratio is -H^(n-ell).
    assert (U-1)**h == -(H**(n-ell))
    B1 = 1+A**D
    original = A**ell * ((U-1)**h * B1 + 1 + Z)
    translated = A**ell * (U**h * B1 + Z - A**D)
    assert original == translated
    difference = H**(ell+D)*(1+A0**D)-(1+A**D)
    divided_difference = difference.exquo(H-1)
    assert divided_difference.evaluate(H, 1).evaluate(0, 0) == (ell+D) % p


def check_two_witnesses():
    _, s = ring("s", GF(2))
    # The bounded-cut errors in each unit start at value 7. They cannot
    # alter these first coefficients. The epsilon correction starts later.
    unit_A = 1+s**7
    for j in (1, 2):
        unit_Z = 1+s**j+s**7
        unit_U = 1+unit_A**5*unit_Z**2
        order = min(exponent for (exponent,), coeff in unit_U.items() if coeff)
        assert order == 2*j
        assert (4 <= 1+order) == (j == 2)
    assert -52+3+49 == 0 and -78+13+4*49 > 0


def check_residual_tie(p, n, ell, expected):
    _, T = ring("T", GF(p))
    v = -n * pow(ell, -1, p) % p
    # Place a nonzero critical root at one, then translate it to zero.
    f = (1+T)**n + v*(1+T)**ell - (1+v)
    assert min(exponent for (exponent,), coeff in f.items() if coeff) == expected


if __name__ == "__main__":
    for args in ((2, 4, 4, 2, 1, 2), (2, 8, 8, 4, 3, 12),
                 (3, 9, 9, 3, 1, 6), (5, 25, 5, 5, 2, 15)):
        check_partial(*args)
    for args in ((2, 2, 2, 2, 1, 8), (3, 3, 3, 3, 1, 6),
                 (2, 2, 2, 2, 1, 2), (5, 5, 5, 5, 2, 5)):
        check_saturated(*args)
    check_residual_tie(3, 46, 5, 2)
    check_residual_tie(2, 13, 3, 2)
    check_residual_tie(5, 152, 6, 2)
    check_saturated_recenter(2, 4, 2, 1, 1)
    check_saturated_recenter(3, 9, 3, 1, 1)
    check_two_witnesses()
    assert 31*2+15 < 100
    print("Verified four partial extractions, four saturated charts, "
          "three exact residual multiplicities and two second-center charts with both witness scales.")
