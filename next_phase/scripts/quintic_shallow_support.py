"""Exact support and Newton polygon checks for the shallow E=R+k chart."""

from fractions import Fraction as F
from math import comb


def toggle(support, term):
    support.symmetric_difference_update((term,))


def check():
    source = {
        F(1): ((35, 4), (35, 5), (37, 0), (37, 1), (37, 2), (37, 3)),
        F(1, 2): ((15, 0), (15, 1), (17, 0), (17, 1), (17, 2), (18, 1)),
        F(1, 4): ((7, 1), (8, 1), (9, 0)),
    }
    stated = {
        F(1): source[F(1)],
        F(3, 4): ((27, 0), (27, 1)),
        F(1, 2): ((17, 0), (17, 1), (17, 2), (18, 1)),
        F(7, 16): ((15, 2), (16, 1)),
        F(3, 8): ((13, 0),),
        F(5, 16): ((11, 0),),
        F(1, 4): ((7, 0), (7, 1), (8, 1), (9, 0)),
        F(1, 8): ((3, 0),),
        F(3, 32): ((3, 0),),
        F(1, 16): ((1, 0),),
        F(7, 256): ((1, 0),),
    }
    translated = set()
    for a, exponents in source.items():
        for i, n in exponents:
            for j in range(n + 1):
                if comb(n, j) % 2:
                    toggle(translated, (a-F(n-j, 8), i-5*(n-j), j))

    shifted = set()
    reduced = set()
    for a, i, j in translated:
        while i % 2 == 0 and j % 2 == 0:
            assert i or j
            a, i, j = a/2, i//2, j//2
            toggle(shifted, (a, i, j))
        toggle(reduced, (a, i, j))
    squared = {(2*a, 2*i, 2*j) for a, i, j in shifted}
    assert translated == reduced ^ shifted ^ squared
    assert reduced == {(a, i, j) for a, terms in stated.items() for i, j in terms}

    def weight(term, x, y):
        a, i, j = term
        return i - a*(40+8*x) + j*y

    half = F(1, 2)
    first, second = (1, 35, 4), (1, 37, 0)
    for term in reduced:
        if term == first:
            continue
        differences = [
            weight(term, x, y) - weight(first, x, y)
            for x, y in ((0, 0), (0, half), (half, half))
        ]
        assert min(differences) >= 0 and max(differences) > 0
        if term != second:
            assert max(differences[1:]) > 0
    # The high side y>1/2 has nonnegative slopes; only first and second
    # tie on the open boundary edge and first has strictly positive slope.
    assert all(j >= 0 for _, _, j in reduced)
    assert first[2] > second[2] == 0 and all(t[1] % 2 for t in (first, second))
    return len(reduced)


if __name__ == "__main__":
    count = check()
    print(f"Shallow quintic shift and corner checks passed ({count} exact support terms).")
