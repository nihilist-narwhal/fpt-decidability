"""Check the extra Frobenius pullback after the separated quintic chart."""

from fractions import Fraction
from sympy import Poly, symbols


def zero_mod_two(expression):
    generators = sorted(expression.free_symbols, key=str)
    assert Poly(expression, *generators, modulus=2).is_zero


b0, b2, b3, b4, b5, q, h, v, j, c = symbols("b0 b2 b3 b4 b5 q h v j c")
# Enforce sqrt(a1) + sqrt(a3)*q + sqrt(a5)*q**2 = 0 by substitution.
roots = [b0, b3*q + b5*q**2, b2, b3, b4, b5]
a0, a1, a2, a3, a4, a5 = [root**2 for root in roots]
raw = c + sum(root**2 * (q + h)**i for i, root in enumerate(roots))
shift = b0 + b2*q + b4*q**2
centered = (c + shift + (a2 + a3*q)*h**2 + a3*h**3
            + (a4 + a5*q)*h**4 + a5*h**5)
zero_mod_two(raw + shift**2 + shift + centered)
zero_mod_two(a1 + a3*q**2 + a5*q**4)
first_face = v**4*j**3 + v**6*j
zero_mod_two(first_face.diff(j) + v**4*(j + v)**2)
last_face = v**5*j**2 + v**3
zero_mod_two(last_face + v**3*(1 + v*j)**2)
zero_mod_two(last_face.diff(v) + v**2*(1 + v*j)**2)
zero_mod_two(last_face.diff(j))


# Every margin computed below is linear in u>0, d=p-4u>0.
# An affine-linear functional on that positive quadrant is positive
# exactly when its constant and two coefficients are nonnegative,
# with at least one strictly positive. Here all functions are homogeneous.
def check_cone(margins):
    lower = margins(Fraction(1), Fraction(0))
    upper = margins(Fraction(0), Fraction(1))
    assert len(lower) == len(upper)
    for endpoints in zip(lower, upper):
        assert min(endpoints) >= 0 and max(endpoints) > 0, endpoints


def margins(u, d):
    p = 4*u + d
    t0 = -p + u
    first = u/2
    second = (p-u)/2
    last = p/4
    assert -p + 3*first == t0 + first
    assert t0 + second == t0/2
    assert -p + u/2 + 2*last == t0/2
    return [
        second-first,                  # distinct linear-vs-constant crossing
        t0/2 - (-p + 3*first),         # constant above cubic/linear crossing
        -p + 3*second - t0/2,          # cubic above linear/constant crossing
        last-first,                    # last crossing in the centered branch
        t0 - (-p+u/2),                 # a2 too small to affect a3*q
        (t0/2 + first) - t0/2,         # sqrt(a2)*q is above reduced constant
        (t0/2 + 2*first) - t0/2,       # same for sqrt(a4)*q^2
        t0 + 2*first - (-p+u/2),       # quartic above quadratic, h>=first
        t0 + 3*first - (-p+u/2),       # quintic above quadratic, h>=first
        -t0/2,                         # c integral is above the reduced constant
    ]


check_cone(margins)
B, u = Fraction(128), Fraction(1)
p = B/16-2*u
assert (p, u/2, p/4, 40*u-B/4) == (6, Fraction(1, 2), Fraction(3, 2), 8)
print("Centered identity, initial derivatives, edge margins and test scales verified.")


def check_last_face_at_ratio_128():
    # x=s^(1/2). All expressions are Laurent polynomials. Check congruences
    # modulo coarse integral regular functions by comparing every negative
    # coefficient after clearing unit monomial denominators.
    x, V, T, R = symbols("x V T R")

    def check_integral(expression):
        negative = [term for term in expression.expand().as_ordered_terms()
                    if term.as_powers_dict().get(x, 0) < 0]
        if negative:
            poly = (sum(negative)*x**16*V**16).expand()
            assert Poly(poly, x, V, T, R, modulus=2).is_zero

    v = V**2
    lam = 1+x**2*v
    source = (x**-12*v**2*(lam**2*(1+T)**3 + lam*(1+T) + T**2)
              + x**-6*v*T + x**-4*lam**2/v**2)
    root0 = x**-5*V**3 + x**-4*V**4 + x**-2/V**2
    root1 = x**-5*V**3 + x**-4*V**4 + x**-3*V
    root2 = x**-4*V**4
    root3 = x**-6*V**2 + x**-4*V**4
    check_integral(source - (root0**2 + root1**2*T + root2**2*T**2
                             + root3**2*T**3))
    q = x*V + x**2*V**2 + x**3*(1/V+V**3) + x**4*V**4 + x**5*(V+V**5)
    check_integral(root1 + root3*q)
    H = x**3*(1+R)/V
    new = root0 + root2*q + (root2**2+root3**2*q)*H**2 + root3**2*H**3
    negative = (x**-5*V**3*R**2 + x**-4*V**4*R**2
                + x**-3*(V*(R+R**3)+V**5*R**2)
                + x**-2*(V**-2+V**6) + x**-1*(V**3*R**2+V**7))
    check_integral(new - negative)
    shift = x**-2*V**2*R + x**-1*(1/V+V**3)
    C = V**7+V**3+1/V
    reduced = (x**-5*V**3*R**2 + x**-3*(V*R+V*R**3+V**5*R**2)
               + x**-2*V**2*R + x**-1*(V**3*R**2+C))
    check_integral(new + shift**2 + shift - reduced)
    zero_mod_two((C*V).expand() + (V**2+V+1)**4)
    zero_mod_two((C.diff(V)*V**2).expand() + (V**2+V+1)**4)
    zero_mod_two((V**3*R**2 + V*R + C).diff(R) + V)


check_last_face_at_ratio_128()
print("B=128u: negative coefficients, second center, square shifts and final derivatives verified.")
