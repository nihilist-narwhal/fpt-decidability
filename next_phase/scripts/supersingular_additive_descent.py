"""Check the best-approximation formula on finite Laurent polynomials mod p.

Monomials are indexed by (coarse exponent, exponent of t).
"""
from itertools import product


def coarse_value(poly):
    return min((i for (i, _), c in poly.items() if c), default=None)


def remainder(p, coefficients, b):
    terms = {(p * exponent, i): c % p
             for i, (exponent, c) in enumerate(coefficients)}
    for exponent, c in b.items():
        key = (p * exponent, 0)
        terms[key] = (terms.get(key, 0) - c) % p
    return terms


for p in (2, 3, 5):
    count = 0
    for exponents in product((-1, 0, 1), repeat=p):
        coefficients = [(e, 1) for e in exponents]
        predicted = p * min(exponents[1:])
        optimum = {exponents[0]: 1}
        assert coarse_value(remainder(p, coefficients, optimum)) == predicted
        for exponent, c in product(range(-2, 2), range(p)):
            assert coarse_value(remainder(p, coefficients, {exponent: c})) <= predicted
            count += 1
    print(f'p={p}: {count} trial approximations checked')
