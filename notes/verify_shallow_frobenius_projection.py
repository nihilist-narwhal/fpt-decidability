"""Exact polynomial checks in F_p[t] for the two projection criteria."""
from math import inf
from random import Random


def add(a, b, p, sign=1):
    result = a.copy()
    for i, c in b.items():
        result[i] = (result.get(i, 0) + sign * c) % p
        if not result[i]:
            del result[i]
    return result


def mul(a, b, p):
    result = {}
    for i, c in a.items():
        for j, d in b.items():
            result[i + j] = (result.get(i + j, 0) + c * d) % p
    return {i: c for i, c in result.items() if c}


def power(a, n, p):
    result = {0: 1}
    for _ in range(n):
        result = mul(result, a, p)
    return result


def frobenius(a, q):
    return {q * i: c for i, c in a.items()}


def order(a):
    return min(a, default=inf)


def project(a, q):
    return {i: c for i, c in a.items() if i % q == 0}


def root(a, q):
    assert a == project(a, q)
    return {i // q: c for i, c in a.items()}


def evaluate(h, x, p):
    result = {}
    for j, c in h.items():
        result = add(result, mul(c, power(x, j, p), p), p)
    return result


def main():
    rng = Random(73104)
    counts = [0, 0]
    for p, q in ((2, 2), (2, 4), (3, 3), (3, 9), (5, 5), (5, 25)):
        for family in range(2):
            for trial in range(60):
                x = {}
                for i in rng.sample(range(12), 4):
                    x[i] = rng.randrange(1, p)
                x[1 + q * (trial % 2)] = 1
                projected = project(x, q)
                z = order(add(x, projected, p, -1))
                if family == 0:
                    h = {1: {0: 1}, p + 1: {q: 1}}
                else:
                    h = {i: {0: rng.randrange(1, p)} for i in range(1, p)}
                target = evaluate(h, x, p)
                chart_target = evaluate(h, projected, p)
                error = add(target, chart_target, p, -1)
                M = order(add(target, project(target, q), p, -1))
                assert 0 < M < inf and order(error) == M
                if family == 0:
                    assert M == z
                else:
                    assert M <= (p - 1) * z

                # Choose a constant offset in B so that x,w meet the optimal
                # precision M. A(X)=X+1 and the nonconstant part of B is X^2.
                w = {0: 1, 1: 1}
                def inner(y):
                    linear = mul(add(y, {0: 1}, p), w, p)
                    return add(add(power(w, p, p), linear, p), power(y, 2, p), p, -1)
                offset = add(inner(x), root(project(target, q), q), p)
                def residual(y):
                    return add(frobenius(add(inner(y), offset, p, -1), q),
                               evaluate(h, y, p), p)
                assert order(residual(x)) == M
                assert order(residual(projected)) >= M
                chart = add(add(inner(projected), offset, p, -1),
                            evaluate({j: root(c, q) for j, c in h.items()},
                                     root(projected, q), p), p)
                assert frobenius(chart, q) == residual(projected)
                counts[family] += 1

    def boundary(x):
        return add(frobenius(add(x, {3: 1}, 2), 2), mul({4: 1}, x, 2), 2)
    assert order(boundary({3: 1})) == 7 and order(boundary({})) == 6
    print(f"{counts[0]} dominant-channel witnesses, {counts[1]} low-degree witnesses,"
          " and the cutoff-7 failure verified.")


if __name__ == "__main__":
    main()
