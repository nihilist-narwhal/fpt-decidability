"""Exact checks of the determinant-one chart and its final root equation."""

from math import gcd

from sympy import GF
from sympy.polys.rings import ring


def check_case(p, q, r, k, m, d):
    assert q % r == k % p == 0
    assert gcd(d, p) == gcd(m, p) == 1
    j = (-pow(d, -1, q)) % q
    i = (1+d*j)//q
    assert q*i-d*j == 1

    algebra, R, S, T, P = ring("R,S,T,P", GF(p))
    A = R**q * S**j
    G = R**d * S**i
    V = A**k*(G-1)
    W = 1 + P**r + A*P**r
    B = 1 + A**d*W
    D = -W+B*S
    assert A**(q*k)+B*V**q == A**(q*k+d)*D
    assert V+A**k == R**(q*k+d)*S**(j*k+i)
    e = m+q*k*r
    n = e+d*r
    assert A**m*(A**(q*k)+B*V**q)**r == R**(q*n)*S**(j*n)*D**r
    assert D.diff(S).evaluate(R, 0) == algebra.domain.one

    # Taking the rth root of D(R,T^r) uses P itself and R^(q/r).
    ax = R**(q//r)*T**j
    wx = 1+P+ax*P
    dx = -wx+(1+ax**d*wx)*T
    assert dx**r == D.compose(S, T**r)
    assert dx.diff(T).evaluate(R, 0) == algebra.domain.one

    assert (j*n) % p != 0 and (q*k+d) % p != 0
    assert (q*n)//r-q*k-d == (q*m)//r+q*(q-1)*k+(q-1)*d
    assert q*n > r*(q*k+d)


if __name__ == "__main__":
    cases = ((2, 2, 2, 2, 1, 17), (2, 4, 2, 2, 3, 5),
             (2, 8, 4, 2, 3, 3), (3, 3, 3, 3, 2, 7),
             (3, 9, 3, 3, 4, 2), (5, 5, 5, 5, 2, 3))
    for args in cases:
        check_case(*args)
    print("Verified the toric factor, signed substitutions, root equation "
          "with a moving coefficient, and residual pivots in six cases.")
