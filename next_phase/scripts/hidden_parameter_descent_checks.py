"""Exact sparse calculations for the hidden series (powers of s and Z)."""

from collections import defaultdict
from itertools import product
from math import isqrt


def add(p, *parts):
    coefficients = defaultdict(int)
    for part in parts:
        for power, value in part.items():
            coefficients[power] += value
    return {power: c % p for power, c in coefficients.items() if c % p}


def scale(poly, shift=0, factor=1):
    return {(a + shift, b): factor * c for (a, b), c in poly.items()}


def frobenius(poly, q):
    return {(a * q, b * q): c for (a, b), c in poly.items()}


def multiply(p, left, right):
    return add(p, *[
        {(a + i, b + j): c * d for (i, j), d in right.items()}
        for (a, b), c in left.items()
    ])


def check_inverse(p, directions, n, bounded):
    # Clear the bounded schedule's scale denominators by p^(n+1).
    def weight(i):
        return -(p ** (n + 1 - i)) if bounded else 3**i

    indices = list(range(n, 0, -directions))
    z = {(0, 1): 1}
    u = z
    tails = {n: z}
    for j in range(n * n - 1, -1, -1):
        u = add(p, frobenius(u, p), {(0, 0): (j + 1) % p})
        if j > 0 and isqrt(j)**2 == j:
            tails[isqrt(j)] = u
    x = u
    total = add(p, *[scale(tails[i], weight(i)) for i in indices])
    constant = {powers: c for powers, c in total.items() if powers[1] == 0}
    h = scale(add(p, total, scale(constant, factor=-1)), -weight(n))

    def negative_l(poly):
        return add(p, *[
            scale(frobenius(poly, p ** (n * n - i * i)), weight(i) - weight(n), -1)
            for i in indices[1:]
        ])

    gap = n * n - indices[1] ** 2 if len(indices) > 1 else n * n
    count = (n * n + gap - 1) // gap
    tail = z
    for _ in range(count):
        tail = negative_l(tail)
    q = p ** (n * n)
    # Evaluate the terminal correction using x minus its known constant.
    clean_x = add(p, x, {(0, 0): -x.get((0, 0), 0)})
    assert clean_x == {(0, q): 1}
    assert all(b % q == 0 for _, b in tail)

    def inverse(h_input):
        acc, term = tail, h_input
        for _ in range(count):
            acc = add(p, acc, term)
            term = negative_l(term)
        return acc

    assert inverse(h) == z
    error_order = weight(n + 1) - weight(n)
    corrected = inverse(add(p, h, {(error_order, 0): 1}))
    error = add(p, corrected, scale(z, factor=-1))
    assert min(a for a, _ in error) == error_order


def check_bounded_projection(p, e, j):
    end = j + e
    q = p**e
    # Zero digit shifts suffice here; the inverse checks include nonzero shifts.
    def weight(i):
        return -(p ** (end - i))

    y = {(weight(i), p ** (end**2 - i**2)): 1 for i in range(1, end + 1)}
    b = add(p, frobenius(y, q), scale(y, factor=-1))
    coefficient = {(0, k): c for (i, k), c in b.items() if i == weight(j)}
    raised_by = p ** ((end - 1)**2)
    root_degree_index = end**2 - (end - 1)**2 - e
    known = {(0, raised_by * p ** (end**2 - j**2)): 1}
    extracted = add(p, frobenius(coefficient, raised_by), known)
    assert extracted == {(0, p ** (end**2 - root_degree_index)): 1}
    assert root_degree_index == 2 * j + e - 1


def check_reversed_chart(p, n, precision):
    # Normalize the bounded tail scale so eps_N is p-1 integer digits.
    # The lifted polynomial has linear coefficient one and higher Frobenius
    # terms whose exponents of the scale are all strictly positive.
    delta = p - 1
    terms = []
    for i in range(1, n):
        q = p ** (n * n - i * i)
        shift = -p ** (n + 1 - i) + p + (q - 1) * delta
        assert shift > 0
        terms.append((q, shift))
    target = {(0, 0): 1, (1, 0): p - 1, (3, 0): 1}

    def nonlinear(w):
        result = add(p, *[scale(frobenius(w, q), shift) for q, shift in terms])
        return {power: c for power, c in result.items() if power[0] < precision}

    w = {}
    for _ in range(precision + 1):
        updated = add(p, target, scale(nonlinear(w), factor=-1))
        if updated == w:
            break
        w = updated
    assert add(p, w, nonlinear(w)) == target
    assert p ** (n * n) * delta > p ** (n + 1)  # amplification beyond w(S)


def check_block(p, dimensions, degree):
    # In one full block remove denominator scales and regard the last tail
    # as Z. Monomial images already remain independent with unit coefficients.
    step = 1
    while p**step <= degree:
        step += 1
    n = 2 * dimensions
    coords = [{(0, p ** (step * n)): 1}]
    for j in range(1, dimensions + 1):
        coords.append(add(p, {(0, p ** (step * (n - j))): 1},
                          {(0, p ** (step * (dimensions - j))): 1}))
    pivots = {}
    for powers in product(range(degree + 1), repeat=len(coords)):
        if sum(powers) > degree:
            continue
        row = {(0, 0): 1}
        for coord, power in zip(coords, powers):
            for _ in range(power):
                row = multiply(p, row, coord)
        while row and max(row) in pivots:
            top = max(row)
            row = add(p, row, scale(pivots[top], factor=-row[top]))
        assert row, powers
        top = max(row)
        pivots[top] = add(p, scale(row, factor=pow(row[top], -1, p)))


if __name__ == "__main__":
    for prime in (2, 3, 5):
        for dims, end in ((1, 4), (2, 6), (3, 6)):
            for is_bounded in (True, False):
                check_inverse(prime, dims, end, is_bounded)
        for depth, index in product((1, 2, 4), (1, 2, 5)):
            check_bounded_projection(prime, depth, index)
        for end in (2, 3, 4):
            check_reversed_chart(prime, end, 80)
        for dims in (1, 2, 3):
            check_block(prime, dims, 3)
    print("Passed 18 polynomial inverses and error bounds, 27 defect coefficient extractions, 9 reversed lifts and 9 block ranks.")
