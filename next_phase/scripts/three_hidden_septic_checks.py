"""Exact characteristic-two identities used in the three-parameter septic."""
from sympy import Poly, symbols

u, v, z, r, w, t, h, e = symbols("u v z r w t h e")
variables = (u, v, z, r, w, t, h, e)


def equal(left, right):
    assert Poly(left - right, *variables, modulus=2).is_zero


def septic(z, u, v):
    return z + u**16*z**3 + v**16*z**5 + z**7


a = u**8 + z*v**8
d = 1 + z*a + z**3
equal(septic(z, u, v), z*d**2)
equal(septic(z, u, v).diff(z), d**2)
equal(u**16*z**3 + v**16*z**5, (u + r*v)**16*z**3 + z**3*v**16*(z-r**8)**2)
s = u + r*v
g = r + s**2*r**3 + r**7
equal(septic(r**8, u, v), g**8)
equal(g, r*(1 + s*r + r**3)**2)
shift = h + h**2 + h**4
equal(shift**2 + shift, h + h**8)

# Clear the powers of u from the four-way collision identity.
center = u**4 + h
left = u**8*(1 + u**8*center + center**3) + (1 + u*e)**8*center**2
right = ((1 + u**6)*h + u**4*e**4*center)**2 + u**8*h**3
equal(left, right)
# Noncancellation and the two disjoint fine cosets in the completion example.
equal(t + t**3 + t**5, t*(1+t+t**2)**2)
assert (2 * 1) % 16 != 0
# Moving either quotient coordinate after perturbing the coefficient pair.
du, dv = symbols("du dv")
def equal_perturbed(left, right):
    assert Poly(left - right, *variables, du, dv, modulus=2).is_zero

error = z**3*(du**16 + z**2*dv**16)
perturbed = septic(z, u + du, v + dv)
equal_perturbed(perturbed - septic(z, u, v), error)
equal_perturbed(z*perturbed.diff(z), septic(z, u, v) + error)
equal(septic(1, u, 1), (u+1)**16)
equal(septic(z, 1, 1), z*(1+z)**6)
print("Verified septic quotient, collision, projection corrections and both anchor examples.")
