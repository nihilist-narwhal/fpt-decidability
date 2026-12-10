"""Check the exact Hahn-polynomial coefficients at finite centers.

A Hahn polynomial is stored as a finite map from rational exponents to
coefficients mod p. No infinite-series arithmetic is approximated here.
"""

from fractions import Fraction


def term(exponent, coefficient=1):
    return {Fraction(exponent): coefficient}


def add(p, *summands):
    result = {}
    for summand in summands:
        for exponent, c in summand.items():
            result[exponent] = (result.get(exponent, 0) + c) % p
    return {e: c for e, c in result.items() if c}


def multiply(p, a, b):
    return add(p, *(term(i+j, c*d) for i, c in a.items() for j, d in b.items()))


def frobenius(p, a):
    return {p*i: c for i, c in a.items()}


def check(p, j):
    shifted = {1-Fraction(1, p**i): 1 for i in range(1, j+1)}
    center = add(p, term(0), shifted)
    step = term(1-Fraction(1, p**(j+1)))
    value = add(p, frobenius(p, shifted), multiply(p, term(p-1, -1), shifted), term(p-1, -1))
    assert value == term(p-Fraction(1, p**j), p-1)
    coefficients = {0: value, 1: multiply(p, term(p-1, -1), step), p: frobenius(p, step)}
    product_coefficients = {
        k: add(p, multiply(p, center, coefficients.get(k, {})),
               multiply(p, step, coefficients.get(k-1, {})))
        for k in range(p+2)
    }
    for polynomial in (coefficients, product_coefficients):
        assert min(polynomial[p]) == p-Fraction(1, p**j)
        assert min(polynomial[1]) == p-Fraction(1, p**(j+1))
        assert min(polynomial[p]) < min(polynomial[1])


if __name__ == "__main__":
    for prime in (2, 3, 5, 7):
        for index in range(1, 25):
            check(prime, index)
        print(f"p={prime}: both transformed polynomials checked at 24 centers")
