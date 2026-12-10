"""Check a mixed-height cancelling shear and the breakpoint inequalities."""

from fractions import Fraction
from itertools import product


def mixed_height_shear(prime):
    # A monomial is indexed by its powers of t, X, Y, Z.  Each replacement
    # is additive, so a p-power substitution acts separately on every term.
    def substitute(columns, coordinates):
        terms = {}
        for column, coordinate in zip(columns, coordinates):
            for coefficient, t_degree, x_degree in column:
                for sign, shift, powers in coordinate:
                    key = (t_degree + shift * x_degree,
                           *(n * x_degree for n in powers))
                    terms[key] = (terms.get(key, 0)
                                  + coefficient * sign ** x_degree) % prime
        return {key: value for key, value in terms.items() if value}

    x, y, z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    p = prime
    rows = [[(1, 0, p*p), (1, 1, p), (1, 0, 1)],
            [(1, p, p), (1, 0, 1)],
            [(1, 0, p*p), (1, p*p+p, p*p), (1, 0, 1)]]
    shear = [[(1, 0, x), (-1, 0, z)],
             [(1, 0, y), (-1, p, (0, 0, p))],
             [(1, 0, z)]]
    remaining = [rows[0], rows[1], [(-1, 1, p), (-1, p, p)]]
    identity = [[(1, 0, x)], [(1, 0, y)], [(1, 0, z)]]
    assert substitute(rows, shear) == substitute(remaining, identity)


def breakpoint_check(prime):
    q = prime ** 2
    for alpha, linear, middle in product(range(-2, 3), repeat=3):
        tau = Fraction(q * linear - alpha, q - 1)
        if Fraction(q * middle - prime * alpha, q-prime) < tau:
            continue
        for level in (tau-1, tau, tau+1):
            x_principal = (level - alpha) / q
            x_linear = level - linear
            if level < tau:
                assert linear + x_principal > level
                assert middle + prime * x_principal > level
            if level > tau:
                assert alpha + q * x_linear > level
                assert middle + prime * x_linear > level


if __name__ == "__main__":
    for characteristic in (2, 3, 5, 7):
        mixed_height_shear(characteristic)
        breakpoint_check(characteristic)
    print("Mixed-height shear identities and breakpoint inequalities passed.")
