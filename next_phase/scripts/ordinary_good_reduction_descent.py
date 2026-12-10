"""Exact chart identities over F_2[r,U,W], using parity of monomial counts."""

from collections import Counter


def product(left, right):
    terms = Counter(tuple(i + j for i, j in zip(a, b))
                    for a in left for b in right)
    return {term for term, count in terms.items() if count % 2}


def square(poly):
    return product(poly, poly)


one = {(0, 0, 0)}
r = {(1, 0, 0)}
u = {(0, 1, 0)}
w = {(0, 0, 1)}
a = square(r)
x = product(r, u)
z = product(r, w)
y = z ^ square(x)

weierstrass = square(y) ^ product(x, y) ^ product(square(x), x) ^ one
chart = square(z) ^ product(x, z) ^ square(square(x)) ^ one
twist = product(a, square(w) ^ product(u, w)) ^ product(square(a), square(square(u))) ^ one
assert weierstrass == chart == twist
# In the Frobenius target, h=(x^4+1+z^2)/x^2 recovers z/x.
numerator = square(square(x)) ^ one ^ square(z)
assert numerator ^ product(x, z) == twist
target_x = product(a, square(u))
target_z = product(a, square(w))
assert square(target_z) ^ product(target_x, target_z) ^ square(square(target_x)) ^ one == square(twist)
print("PASS: Weierstrass substitution, twist, ratio recovery, Frobenius target")
