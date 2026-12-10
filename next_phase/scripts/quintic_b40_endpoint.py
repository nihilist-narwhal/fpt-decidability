"""Exact characteristic-two support checks at u=B/40."""
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import re

Q = Fraction
source = Path(__file__).resolve().parents[1] / "QUINTIC_TRANSITION_RECTANGLE.md"


def original_terms():
    for line in source.read_text().splitlines():
        if re.match(r"^\|\d", line):
            _, weight, j_column, *_ = line.split("|")
            for i, j in re.findall(r"\((\d+),(\d+)\)", j_column):
                yield Q(weight), int(i), int(j)


def add_reduced(terms, weight, i, j):
    if not (i or j):
        return  # Lower-field constants can be moved to the known side.
    while i % 2 == 0 and j % 2 == 0:
        weight, i, j = weight / 2, i // 2, j // 2
    terms.symmetric_difference_update({(weight, i, j)})


def subpowers(n):
    return [k for k in range(n + 1) if (k & n) == k]


def mul(left, right):
    product = set()
    for a in left:
        for b in right:
            product.symmetric_difference_update({a + b})
    return product


def power5(m):
    return {5 * i for i in subpowers(m)}


generic = set()
closed = set()
for a, i, j in original_terms():
    for n in subpowers(i):
        add_reduced(closed, a, n, j)
        for l_exp in power5(3 * j):
            add_reduced(generic, a - Q(j, 2), 2 * (i - n) + l_exp, n)

leading = defaultdict(set)
for a, i, j in generic:
    assert a <= 3
    if a - Q(j, 2) >= 1:
        leading[a, j].add(i)
    # Higher powers at each D-scale are harmless before the tie.
    if a > Q(3, 2):
        assert j >= 2 * a - 3
assert dict(leading) == {
    (3, 3): {28 + i for i in power5(8)},
    (Q(5, 2), 2): {21 + i for i in power5(10)},
    (2, 1): {14 + i for i in mul(power5(4), {0, 30, 40})},
    (Q(3, 2), 0): {7 + i for i in mul(power5(6), {0, 30, 40})},
    (Q(3, 2), 1): power5(5),
}


def minimal_triples(axis):
    triples = {(Q(j, 2) - a, i, j) for a, i, j in closed if (i, j)[axis]}
    return {p for p in triples if not any(q != p and
            all(a <= b for a, b in zip(q, p)) for q in triples)}


def check_envelope(axis, winners, discarded):
    def triple(p):
        a, i, j = p
        return (Q(j, 2) - a, i, j)

    assert minimal_triples(axis) == {triple(p) for p in [*winners, *discarded]}
    for term, weights in discarded.items():
        assert sum(weights) == 1
        combo = tuple(sum(w * triple(p)[i] for p, w in zip(winners, weights))
                      for i in range(3))
        assert all(x <= y for x, y in zip(combo, triple(term)))
        # Only this linear term can tie an entire edge without being a vertex.
        assert (combo == triple(term)) == (axis == 1 and term == (2, 2, 1))


check_envelope(0, [(5, 1, 4), (3, 7, 0), (2, 3, 0), (Q(1, 2), 1, 0)], {
    (3, 6, 1): (Q(1, 4), Q(1, 4), Q(1, 2), 0),
    (2, 2, 1): (Q(1, 4), 0, Q(1, 4), Q(1, 2)),
    (Q(3, 2), 1, 1): (Q(1, 4), 0, 0, Q(3, 4)),
})
check_envelope(1, [(5, 1, 4), (5, 0, 5), (3, 6, 1), (Q(3, 2), 0, 1)], {
    (3, 5, 2): (Q(1, 3), 0, Q(2, 9), Q(4, 9)),
    (3, 0, 3): (0, Q(1, 3), 0, Q(2, 3)),
    (2, 2, 1): (0, 0, Q(1, 3), Q(2, 3)),
})
print("Verified both B/40 substitutions, five leading polynomials and both lower envelopes.")
