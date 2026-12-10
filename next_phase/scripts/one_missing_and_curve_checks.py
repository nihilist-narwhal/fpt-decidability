"""Finite exact checks for the one-missing-direction and curve examples."""

from itertools import product


def check_cartan(marks, edges):
    """For a simply laced tree, check C m >= 0 and the root norm m^T C m."""
    assert all(m > 0 for m in marks)
    defects = [2 * m for m in marks]
    for i, j in edges:
        defects[i] -= marks[j]
        defects[j] -= marks[i]
    assert min(defects) >= 0
    assert sum(m * d for m, d in zip(marks, defects)) == 2


def check_dynkin_marks():
    for n in range(1, 65):
        check_cartan([1] * n, [(i, i + 1) for i in range(n - 1)])

    def check_star(center, arms):
        marks = [center]
        edges = []
        for arm in arms:
            previous = 0
            for m in arm:
                edges.append((previous, len(marks)))
                previous = len(marks)
                marks.append(m)
        assert max(marks) == center
        check_cartan(marks, edges)

    for n in range(4, 65):
        check_star(2, [[1], [1], [2] * (n - 4) + [1]])
    check_star(3, [[2], [2, 1], [2, 1]])        # E6
    check_star(4, [[2], [3, 2], [3, 2, 1]])     # E7
    check_star(6, [[3], [4, 2], [5, 4, 3, 2]])  # E8


def check_node_jets(prime, precision):
    """Compute the image on centered jets in F_p[t]/t^precision."""
    zero = (0,) * precision
    jets = list(product(range(prime), repeat=precision))
    centered = [a for a in jets if a[0] == 0]

    def multiply(a, b):
        return tuple(sum(a[i] * b[k - i] for i in range(k + 1)) % prime
                     for k in range(precision))

    def order(a):
        return next((i for i, c in enumerate(a) if c), precision)

    squares = {a: multiply(a, a) for a in centered}
    if prime != 2:
        square_residues = {a * a % prime for a in range(prime)}
        nonsquare = next(d for d in range(2, prime) if d not in square_residues)

    split_image = set()
    nonsplit_image = set()
    for x, y in product(centered, repeat=2):
        xy = multiply(x, y)
        cubic = multiply(xy, x)
        # Eliminating V using V=X+Y+XY in F=lambda*(V-X-Y-XY)+Q+X^2 Y-tau
        # gives the perturbed node tau=Q+X^2 Y.
        if prime == 2:
            norm = [(u + v + w) % prime for u, v, w in zip(squares[x], xy, squares[y])]
        else:
            norm = [(u - nonsquare * w) % prime for u, w in zip(squares[x], squares[y])]
        split = tuple((u + v) % prime for u, v in zip(xy, cubic))
        nonsplit = tuple((u + v) % prime for u, v in zip(norm, cubic))
        assert order(split) == min(precision, order(x) + order(y))
        assert order(nonsplit) == min(precision, 2 * min(order(x), order(y)))
        split_image.add(split)
        nonsplit_image.add(nonsplit)

    assert split_image == {a for a in jets if order(a) >= 2}
    assert nonsplit_image == {a for a in jets if order(a) >= 2 and order(a) % 2 == 0} | {zero}


def check_frobenius_tower(prime, digits):
    """Extract tails of sum_{j>=1} lambda_(j^2) S^j in a finite sample."""
    # Sparse dictionaries give the genuine exponents in F_p[t] without
    # allocating arrays of length p^(j^2). The outer exponent belongs to S.
    def subtract(a, b):
        result = a.copy()
        for exponent, value in b.items():
            value = (result.get(exponent, 0) - value) % prime
            if value:
                result[exponent] = value
            else:
                result.pop(exponent, None)
        return result

    def frobenius(a, iterations):
        multiplier = prime ** iterations
        return {e * multiplier: c for e, c in a.items()}

    def digit_block(start, end):
        return {prime ** (i - start): digits[i]
                for i in range(start, end) if digits[i]}

    length = len(digits)
    tails = [{} for _ in range(length + 1)]
    tails[length] = {1: 1, 2: 1}
    for i in reversed(range(length)):
        tails[i] = frobenius(tails[i + 1], 1)
        if digits[i]:
            tails[i][1] = digits[i]

    last = 9
    assert last**2 <= length
    for n in range(1, last + 1):
        q = (n - 1)**2
        factor = prime ** q
        powered = {j * factor: frobenius(tails[j*j], q)
                   for j in range(1, last + 1)}
        # The terms actually available for subtraction are expressed using
        # lambda_0 and the digits, not the hidden tail coefficients.
        for j in range(1, n):
            base_term = subtract(tails[0], digit_block(0, j*j))
            lower_term = frobenius(base_term, q - j*j)
            difference = subtract(powered[j * factor], lower_term)
            assert not difference
            del powered[j * factor]
        # Read the residue after division by S^(n*p^q).
        assert min(powered) == n * factor
        index = n*n - q
        assert index == 2*n - 1
        residue = powered[n * factor]
        assert residue == subtract(tails[index], digit_block(index, n*n))


def check_wild_norm(h):
    """Exhaust every integral unit c+d*s modulo t^(2h) in characteristic 2."""
    precision = 2 * h
    modulus = 1 << precision

    def multiply(a, b):
        result = 0
        while b:
            if b & 1:
                result ^= a
            b >>= 1
            a <<= 1
        return result % modulus

    squares = [multiply(a, a) for a in range(modulus)]
    target = 1 | (1 << (2 * h - 1))
    norms = {(squares[c] ^ (multiply(c, d) << h) ^ (squares[d] << 1)) % modulus
             for c in range(1, modulus, 2) for d in range(modulus)}
    assert 1 in norms and target not in norms


if __name__ == "__main__":
    check_dynkin_marks()
    print("A1-A64, D4-D64, E6, E7, E8 highest-root inequalities and root norms passed")
    for p, depth in [(2, 6), (3, 5), (5, 4)]:
        check_node_jets(p, depth)
    print("All centered split and nonsplit quadratic jets passed for p=2,3,5")
    for p in [2, 3, 5]:
        for sample in range(3):
            digits = [((i + sample)**2 + 3 * i + 1) % p for i in range(83)]
            check_frobenius_tower(p, digits)
    print("Sparse Frobenius extraction through n=9 passed for nine digit samples")
    for h in range(1, 5):
        check_wild_norm(h)
    print("Wild norm obstruction passed for h=1,2,3,4")
