"""Exact F2 checks for explicit simultaneous Cartier and rectangle rank strata."""


def rank_binary(columns):
    pivots = {}
    for value in columns:
        while value:
            pivot = value.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = value
                break
            value ^= pivots[pivot]
    return len(pivots)


def cycle_tags(n):
    tags = [] if n % 4 == 0 else [0, 1, 4, 2, 5, 6]
    first = max(tags, default=-1) + 1
    while len(tags) < n:
        tags.extend(first + offset for offset in (0, 1, 3, 2))
        first += 4
    return tags


def check_grid(n, q):
    assert n >= 6 and n % 2 == 0 and q >= n and q & (q - 1) == 0
    tags = cycle_tags(n)
    assert len(set(tag % q for tag in tags)) == n
    assert sum(tags[::2]) == sum(tags[1::2])

    # a_i+a_(i+1)=-tag_i on each product cycle.
    exponents = [0]
    for tag in tags:
        exponents.append(-tag - exponents[-1])
    assert exponents.pop() == exponents[0]

    def bit(i, j):
        return 1 << ((i % n) * n + j % n)

    images = []
    for d in range(n):
        selected = (0, 1) if d % 2 == 0 else (2, 3)
        a = [exponent % q + (0 if i in selected else 2*q)
             for i, exponent in enumerate(exponents)]
        for i in range(n):
            assert (-a[i]-a[(i+1) % n]) % q == tags[i]
        for row in selected:
            j = d-row
            assert all(a[i] > a[row] for i in range(row % 2, n, 2)
                       if i != row)
            images.append(bit(row, j) ^ bit(row-1, j)
                          ^ bit(row, j-1) ^ bit(row-1, j-1))
    assert rank_binary(images) == 2*n

    # Pin one vertex, representing the tree left after deleting one edge.
    forest_rows = [(1 << i) ^ (1 << (i+1)) for i in range(n-1)]
    assert rank_binary([bits >> 1 for bits in forest_rows]) == n-1


def check_odd(n, q):
    assert n >= 5 and n % 2 and 2*n <= q
    # Represent each reciprocal by its exponents on the two prime factors
    # t and 1+t. Odd tags are distinct basis entries in k/k^2 over k^q.
    edges = [(2*i+1, 0) for i in range(n)]
    edges[0] = (0, 1)
    edges[1] = (3, 1)
    odd_tags = [{j for j in range(a, a+b+1) if j % 2} for a, b in edges]
    assert all(len(tags) == 1 for tags in odd_tags)
    assert len(set.union(*odd_tags)) == n
    for k in (0, 1):
        base = sum((-1)**i * edge[k] for i, edge in enumerate(edges))
        assert base % 2 == 0
        first = base//2
        current = first
        for e in edges:
            current = e[k]-current
        assert current == first


def mul(a, b):
    product = 0
    while b:
        if b & 1:
            product ^= a
        b >>= 1
        a <<= 1
        if a & 256:
            a ^= 0x11b
    return product

def power(value, exponent):
    result = 1
    while exponent:
        if exponent & 1:
            result = mul(result, value)
        value = mul(value, value)
        exponent >>= 1
    return result


def check_local_ranks(n, q):
    # Adding multiples of q preserves the Cartier tags. Evaluate the
    # resulting monomials at a nonzero F_256 element to certify unit minors.
    from random import Random

    generator = Random(20261210)
    exponents = [0]
    for tag in cycle_tags(n):
        exponents.append(-tag-exponents[-1])
    assert exponents.pop() == exponents[0]
    values = [[power(3, (e % q) + q*generator.randrange(255))
               for e in exponents] for _ in range(n)]

    for d in range(n):
        pivots = {}
        for i in range(n):
            a = i % 2
            b = 1-a
            j = (i+1) % n
            row = [0] * 6
            row[a] = values[d-1][i]
            row[2+a] = values[d][i]
            row[2+b] = values[d][j]
            row[4+b] = values[(d+1) % n][j]
            for col in range(6):
                if not row[col]:
                    continue
                if col not in pivots:
                    factor = power(row[col], 254)
                    pivots[col] = [mul(factor, value) for value in row]
                    break
                factor = row[col]
                row = [v ^ mul(factor, w) for v, w in zip(row, pivots[col])]
        assert len(pivots) == 6


def check_shift_inverse(n):
    # F_2[t]/(t^8+t^4+t^3+t+1), including a nontrivial scalar.
    witnesses = [(37*i+19) % 256 for i in range(n)]
    scalar = 7
    inverse_scalar = power(scalar, 254)

    def correction(values):
        return [mul(inverse_scalar, power(values[i-1] ^ values[(i+1) % n], 128))
                for i in range(n)]

    def add(left, right):
        return [a ^ b for a, b in zip(left, right)]

    target = add(witnesses, correction(witnesses))
    recovered = [0] * n
    term = target
    for _ in range(n//2):
        recovered = add(recovered, term)
        term = correction(term)
    assert recovered == witnesses
    assert not any(term)


if __name__ == "__main__":
    for n, q in ((6, 8), (8, 8), (10, 16), (12, 16), (32, 256), (64, 64)):
        check_grid(n, q)
    for n, q in ((5, 16), (7, 16), (15, 32), (31, 256)):
        check_odd(n, q)
    check_local_ranks(32, 256)
    for n in (2, 4, 8, 32):
        check_shift_inverse(n)
    print("Verified distinct cyclic tags, simultaneous rectangle rank 2n, "
          "and the pinned forest minor at six even sizes, odd quotient tags at four sizes, four dyadic shift inverses, and all 32 six-column neighbor ranks.")
