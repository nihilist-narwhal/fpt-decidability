"""Exact characteristic-three shifts and characteristic-two packet valuations."""

from fractions import Fraction as Q

from sympy import GF
from sympy.polys.rings import ring


def check_cubic_characteristic():
    # Multiplying by s^27 clears the negative powers in the first shift.
    _, s, U, T, C = ring("s,U,T,C", GF(3))
    h = s**2*T
    A = -U**9
    original = -U**27*h**6 + h**11 + C*h**12
    shift = A**3*h**6 - s**18*A*h**2
    chart = s**22*T**2*(T-U)**9+s**24*C*T**12
    assert original - shift == chart
    # After C=c^3 the additional shift is s^-1*c*T^4. Multiply by s^3.
    _, s, U, T, c = ring("s,U,T,c", GF(3))
    assert c**3*T**12 - ((c*T**4)**3-s**2*c*T**4) == s**2*c*T**4
    assert -5+9*Q(1,3) == -2
    assert -5+9*Q(2,9) == -3
    assert -27+2*14 == 1

    for ell, gap in [(9, 1), (27, 4), (81, 10)]:
        assert (ell+2+gap) % 3 == 0
        depth = Q(2*gap+1, ell)
        baseline = 4-ell+ell*depth
        perturbation = 4-ell+2*gap
        assert perturbation < baseline < 0


def check_dyadic_packet():
    # Shift the center by s^28 X, s^28 Y. Compute the least s-exponents
    # of the cleared changes, including on the entire ball of integral X,Y.
    _, s, X, Y = ring("s,X,Y", GF(2))
    A = s+s**28*X
    V = s**2+s**28*Y

    def order(poly):
        return min(exps[0] for exps in poly)

    main = A*(A**4+(1+A)*V**2)**2
    assert order(main-s**11) >= 28
    assert order(main+s**9*V) > 27
    assert 18 == 2*(27-18)
    assert min(-27+9, -27+1+4*2, -18+2) == -18
    for d in [1, 2, 15, 16, 17, 20]:
        perturbation = A**d*V
        assert order(perturbation-s**(d+2)) > 18
        assert order(perturbation)-18 == d-16
        if d >= 2:
            assert d-16 > -15
    assert all(y*y-y == 0 for y in [0, 1])


def check_transverse_prime_packets():
    for p, q, r, k in [(2, 4, 2, 2), (3, 9, 3, 3), (5, 5, 5, 5)]:
        _, A, G, V = ring("A,G,V", GF(p))
        m = 1+r
        d = m+q*k*r
        D = -A+(1+A)*G**q
        assert A**(q*k)+(1+A)*(A**k*(G-1))**q == A**(q*k)*D
        assert A*(1-G**q) == G**q-D
        assert (A**d*D**r*(1-G**q)
                == A**(d-1)*(G**q*D**r-D**(r+1)))
        assert (1-G**(q//r))**r == 1-G**q
        assert d % r == 1 and (d+r) % p == 1 and k % p == 0


if __name__ == "__main__":
    check_cubic_characteristic()
    check_dyadic_packet()
    check_transverse_prime_packets()
    print("Both AS shifts, packet scales, full-ball orders, and all-prime identities passed")
