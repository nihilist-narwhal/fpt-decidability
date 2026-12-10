"""Finite coefficient checks for the deformed group and its Lie generator."""

from itertools import product


def law(x, y, parameter, modulus):
    return (x + y + parameter * x * y) % modulus


for p in (2, 3, 5, 7):
    trials = 0
    for parameter, x, y in product(range(p), repeat=3):
        target = law(pow(x, p, p), pow(y, p, p), pow(parameter, p, p), p)
        assert pow(law(x, y, parameter, p), p, p) == target
        # Coefficients of D^p on each monomial of F_p[X]/X^p.
        for degree in range(p):
            start = [int(i == degree) for i in range(p)]
            values = start
            for step in range(p):
                derived = [0] * p
                for i in range(1, p):
                    derived[i-1] += i * values[i]
                    derived[i] += parameter * i * values[i]
                values = [v % p for v in derived]
                if step == 0:
                    first = values
            assert values == [v * pow(parameter, p-1, p) % p for v in first]
        trials += 1
    print(f"p={p}: {trials} parameter and point triples checked")
