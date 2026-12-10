"""Check joint and projected image membership in small truncated power-series rings."""
from itertools import product


def quotient(p, precision):
    """Index ring elements by their base-p digits, constant term first."""
    size = p**precision
    digits = [[(x // p**i) % p for i in range(precision)] for x in range(size)]
    weights = [p**i for i in range(precision)]
    add = [[sum(w * ((a+b) % p) for w, a, b in zip(weights, x, y))
            for y in digits] for x in digits]
    mul = [[sum(weights[k] * (sum(x[i]*y[k-i] for i in range(k+1)) % p)
                for k in range(precision)) for y in digits] for x in digits]
    return add, mul


def subspaces(add, p):
    size = len(add)
    points = list(product(range(size), repeat=2))
    zero = frozenset({(0, 0)})
    found = {zero}
    todo = [zero]
    while todo:
        current = todo.pop()
        yield current
        for x, y in points:
            if (x, y) in current:
                continue
            span = set(current)
            u = v = 0
            for _ in range(1, p):
                u, v = add[u][x], add[v][y]
                span.update((add[i][u], add[j][v]) for i, j in current)
            enlarged = frozenset(span)
            if enlarged not in found:
                found.add(enlarged)
                todo.append(enlarged)


def check_all_subspaces(p):
    add, mul = quotient(p, 2)
    size = len(add)
    points = list(product(range(size), repeat=2))
    projections = [[add[mul[a][x]][mul[b][y]] for x, y in points] for a, b in points]
    count = 0
    for space in subspaces(add, p):
        actual = {size*x + y for x, y in space}
        surviving = set(range(len(points)))
        for projected in projections:
            image = {projected[i] for i in actual}
            surviving = {i for i in surviving if projected[i] in image}
        assert surviving == actual
        count += 1
    assert count == {2: 67, 3: 212}[p]
    print(f"p={p}, precision 2: {count} subspaces, {count * len(points)} targets")


def check_deep_direction(p, m):
    add, mul = quotient(p, m+1)
    size = len(add)
    t_m = p**m
    powers = set()
    for x in range(size):
        value = 1
        for _ in range(p):
            value = mul[value][x]
        powers.add(value)
    assert t_m not in powers
    separators = []
    for b in range(size):
        factor = add[t_m][b]
        ideal = {mul[factor][y] for y in range(size)}
        if all(add[z][v] != t_m for z in powers for v in ideal):
            separators.append(b)
    assert separators == [(p-1)*t_m]
    print(f"p={p}, precision {m+1}: unique normalized separating slope verified")


if __name__ == "__main__":
    for prime in (2, 3):
        check_all_subspaces(prime)
    for prime, order in ((2, 3), (2, 5), (3, 2)):
        check_deep_direction(prime, order)
