"""Finite checks for the Fourier lower bound and one nonlinear polynomial gate."""
from itertools import product
from math import comb


def subspaces_rref(p, n):
    """Generate each subspace once as the row span of a reduced echelon basis."""
    from itertools import combinations
    for rank in range(n + 1):
        for pivots in combinations(range(n), rank):
            free = [(i, j) for i, k in enumerate(pivots)
                    for j in range(k + 1, n) if j not in pivots]
            for entries in product(range(p), repeat=len(free)):
                rows = [[int(j == k) for j in range(n)] for k in pivots]
                for (i, j), c in zip(free, entries):
                    rows[i][j] = c
                yield rows


def series_product(x, y, p):
    n = len(x)
    return tuple(sum(x[j] * y[i-j] for j in range(i+1)) % p for i in range(n))


def check_characters(p, m):
    n = 2 * m
    ring = list(product(range(p), repeat=n))
    squares = {x: series_product(x, x, p) for x in ring}
    if p == 2:
        image = {tuple((u+v+w) % p for u, v, w in zip(squares[x], series_product(x, y, p), squares[y]))
                 for x in ring for y in ring}
    else:
        image = set(squares.values())
    target = (0,) * (n-1) + (1,)
    errors = {tuple((a-b) % p for a, b in zip(z, target)) for z in image}
    assert (0,)*n not in errors
    minimum = n
    for rows in subspaces_rref(p, n):
        if len(rows) >= minimum:
            continue
        if not any(all(sum(a*b for a, b in zip(row, e)) % p == 0 for row in rows) for e in errors):
            minimum = len(rows)
    assert minimum == m+1
    print(f"p={p}, depth={n}: exact character minimum {minimum}")


def poly_mul(a, b, p):
    result = {}
    for i, x in a.items():
        for j, y in b.items():
            result[i+j] = (result.get(i+j, 0) + x*y) % p
    return {i: x for i, x in result.items() if x}


def poly_pow(a, k, p):
    result = {0: 1}
    for _ in range(k):
        result = poly_mul(result, a, p)
    return result


def gate(p, d, i, j):
    """Independently expand P(U)=1+U+U^d and extract two product wires."""
    tags = [(d+1)**r for r in range(5)]
    q = p
    while q <= d*tags[-1]:
        q *= p
    a, b = p**i, p**j
    h = d-a-b
    coeff = (comb(d, a)*comb(d-a, b)) % p
    assert coeff and h >= 0
    for values in product(range(p), repeat=4):
        wires = [{0: 1}]
        expected = []
        for k in (0, 2):
            x = {0: values[k], 1: 1}
            y = {0: values[k+1], 2: 1}
            wires.extend([poly_pow(x, p**(j-i), p), y])
            expected.append(poly_pow(poly_mul(x, y, p), b, p))
        packed = {tag + q*n: c for tag, wire in zip(tags, wires) for n, c in wire.items() if c}
        out = poly_pow(packed, d, p)
        for n,c in packed.items():
            out[n] = (out.get(n, 0) + c) % p
        out[0] = (out.get(0, 0)+1) % p
        for k, want in enumerate(expected):
            tag = h*tags[0]+a*tags[2*k+1]+b*tags[2*k+2]
            got = {(n-tag)//q: c*pow(coeff, -1, p) % p for n,c in out.items() if c and n%q==tag}
            assert got == want
    print(f"p={p}, degree {d}: decoded two independent products for {p**4} input tuples")


if __name__ == "__main__":
    for p, m in ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2)):
        check_characters(p, m)
    for case in ((2, 3, 0, 1), (3, 2, 0, 0), (3, 6, 1, 1)):
        gate(*case)
