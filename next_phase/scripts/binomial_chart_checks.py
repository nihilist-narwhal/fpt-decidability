"""Exact tests of unit monomial changes and the variable-unit boundary."""

from itertools import product
from math import comb


def monomial(values, exponents, prime):
    result = 1
    for value, exponent in zip(values, exponents, strict=True):
        result = result * pow(value, exponent, prime) % prime
    return result


def check_chart(prime):
    # Unimodular torus change, followed by Smith factors p and 2p.
    rows = ((1, 2, -1), (0, 1, 3), (0, 0, 1))
    inverse = ((1, -2, 7), (0, 1, -3), (0, 0, 1))
    count = 0
    for units in product(range(1, prime), repeat=3):
        v = tuple(monomial(units, row, prime) for row in rows)
        assert tuple(monomial(v, row, prime) for row in inverse) == units
        for row, value, degree in zip(rows[:2], v[:2], (prime, 2*prime), strict=True):
            assert monomial(units, [degree*i for i in row], prime) == pow(value, degree, prime)
        count += 1
    # Exact polynomial identity (1+c)^p=1+c^p underlying the unit example.
    assert [comb(prime, i) % prime for i in range(prime + 1)] == [1]+[0]*(prime-1)+[1]
    return count


if __name__ == "__main__":
    for prime in (2, 3, 5, 7):
        print(f"p={prime}: {check_chart(prime)} unit tuples")
