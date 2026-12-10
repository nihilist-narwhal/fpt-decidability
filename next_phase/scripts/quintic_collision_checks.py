"""Exact identities and valuation half-plane checks for QUINTIC_COLLISION_CHART.md."""

from fractions import Fraction
from sympy import GF
from sympy.polys.rings import ring


def check_reduction():
    # The symbol a represents b^(1/8), so all operations are polynomial.
    _, a, U, R = ring("a,U,R", GF(2))
    D = R**2 + U*(1 + R)
    M = 1 + U**2 + U**3*(1 + R)
    rhs = a**8*U**34*D**3 + a**4*M*U**14*D
    reduced = 0*U
    shift = 0*U
    for (i, j, k), coeff in rhs.terms():
        assert coeff == 1
        while j % 2 == 0 and k % 2 == 0:
            assert i % 2 == 0 and (j or k)
            i, j, k = i//2, j//2, k//2
            shift += a**i*U**j*R**k
        reduced += a**i*U**j*R**k
    expected = (a**8 * (U**35*(R**4 + R**5) + U**37*(1 + R + R**2 + R**3))
                + a**4 * (U**15*(1 + R) + U**17*(1 + R + R**2) + U**18*R)
                + a**2 * (U**7*R + U**8*R + U**9))
    assert reduced == expected and rhs == reduced + shift**2 + shift
    N = a**4*U**17*D + a**2*U**7*(1 + D + R**2) + a*U**4
    last_shift = a**2*U**8*D
    assert rhs == D*N**2 + last_shift**2 + last_shift

    # Compare with the three minimum candidates. Each omitted monomial differs
    # from its chosen candidate by an affine function of u,rho nonnegative at
    # u=0,1/40 and increasing (or constant) with rho. B is normalized to 1.
    candidates = [(8, 35, 4), (8, 37, 0), (4, 15, 0)]
    for powers, _ in reduced.terms():
        if powers in candidates:
            continue
        i, j, k = powers
        certified = False
        for a0, u0, r0 in candidates:
            at_zero = Fraction(a0-i, 8)
            at_upper = at_zero + Fraction(j-u0, 40)
            if (k >= r0 and at_zero >= 0 and at_upper >= 0
                    and (at_zero or at_upper or k > r0)):
                certified = True
                break
        assert certified, powers

    # With delta between u and 2u, the equality delta=1/4-10u forces these
    # endpoints. The boundary values correspond to 2u and u respectively.
    for u, multiple in [(Fraction(1, 48), 2), (Fraction(1, 44), 1)]:
        assert Fraction(1, 4) - 10*u == multiple*u


def check_negative_epsilon_triangle():
    # Translate R=R'+b^(-1/8)U^(-5) (keeping U). Only the reduced support
    # matters, and all binomial coefficients are read in characteristic two.
    rows = {8: [(35, 4), (35, 5), (37, 0), (37, 1), (37, 2), (37, 3)],
            4: [(15, 0), (15, 1), (17, 0), (17, 1), (17, 2), (18, 1)],
            2: [(7, 1), (8, 1), (9, 0)]}
    reduced = set()
    for b_power, monomials in rows.items():
        for u_power, r_power in monomials:
            for k in range(r_power+1):
                if k & r_power != k:
                    continue
                root_power = Fraction(b_power - (r_power-k), 8)
                i = u_power - 5*(r_power-k)
                j = k
                while (i or j) and i % 2 == 0 and j % 2 == 0:
                    root_power /= 2
                    i //= 2
                    j //= 2
                reduced ^= {(root_power, i, j)}
    leading = (1, 35, 4)
    assert leading in reduced
    vertices = [(Fraction(1, 44), Fraction(1, 88)),
                (Fraction(1, 40), 0),
                (Fraction(1, 40), Fraction(1, 80))]
    for power, i, j in reduced - {leading}:
        differences = [1-power + (i-35)*u + (j-4)*r for u, r in vertices]
        assert min(differences) >= 0 and max(differences) > 0
    print("Translated-support inequalities passed on the full open triangle")


def check_uniform_shifts():
    from sympy import Poly, symbols, together

    t, m, x, v = symbols("t m x v")
    a, eps = t**4, m**8
    gamma = a*m**4
    R = a*v + gamma*x**-5
    J = x*(1+R)
    q = x**10*(J+v**2)/eps
    Q = 1+q
    kappa = a**-14/eps
    sqrt_kappa = a**-7*m**-4
    h1 = t**-10*m**-2
    M = 1+a**4*x**2*(1+R)**2+a**6*eps*Q/x**8
    f0 = kappa*x**4*(Q**3+M*Q)
    first = (sqrt_kappa*x**2*q+sqrt_kappa*a**2*x**3*(1+R)+a**-4*x**-2*Q
             + h1*x*v+a**-2*x**-1)
    f2 = (kappa*x**4*q**3 + (kappa*a**4*x**6*(1+R)**2 + sqrt_kappa*x**2
          + a**-4*x**-2 + sqrt_kappa*a**2*eps*x**-8)*q + h1*x*v+a**-2/x)

    def verify(lhs, rhs):
        numerator, _ = together(lhs-rhs).as_numer_denom()
        assert Poly(numerator, t, m, x, v, modulus=2).is_zero

    verify(f0+first**2+first, f2)
    T0 = 1 + gamma*x**-5
    C = v/T0
    k0 = gamma*x**-5/T0
    ell = q/a**2 + J
    verify(J, C**2+k0**2*ell)
    sqrt_P = a**-4*m**-4
    small = t**-2*m**2*x**-3
    second = h1*x*v + sqrt_P*x**2*C*ell + small
    f4 = (sqrt_P**2*x**4/T0**2*ell**3
          + (sqrt_kappa*a**2*x**2+sqrt_P*x**2*C+a**-2*x**-2)*ell+a**-1*v/x+small)
    verify(f2+second**2+second, f4)
    sigma = t**6*m**2
    z = ell/sigma + T0/x
    sqrt_N = t**-7*m**-1
    new_shift = sqrt_N*x**2*z/C
    delta = T0/(x*C**2)*(a*x*v+k0**2*ell)
    verify(T0/x+(T0/C)**2, delta)
    f5 = (sqrt_N**2*x**4/T0**2*(z**3+delta*z**2) + new_shift
          + a*sqrt_N**2*x**2*C*(z+T0/x)
          + a**-2*x**-2*sigma*(z+T0/x) + a**-1*v/x + small)
    verify(f4+new_shift**2+new_shift, f5)
    print("Uniform two-scale coefficient identities and all AS shifts passed")


if __name__ == "__main__":
    check_reduction()
    check_negative_epsilon_triangle()
    check_uniform_shifts()
    print("Collision chart identities, all support inequalities, and endpoints passed")
