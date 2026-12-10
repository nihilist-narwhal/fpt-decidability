"""Compare the integral omission certificates with images in F_p[t]/t^N."""

from functools import cache
from itertools import combinations, product
from random import Random


class Ring:
    def __init__(self, p, precision):
        self.p = p
        self.precision = precision
        self.size = p**precision
        self.values = range(self.size)

    @cache
    def add(self, x, y):
        if self.p == 2:
            return x ^ y
        return sum(((x // self.p**i + y // self.p**i) % self.p) * self.p**i
                   for i in range(self.precision))

    @cache
    def mul(self, x, y):
        x %= self.size
        y %= self.size
        result = 0
        while y:
            for _ in range(y % self.p):
                result = self.add(result, x)
            x = (x * self.p) % self.size
            y //= self.p
        return result

    @cache
    def power(self, x, exponent):
        result = 1
        for _ in range(exponent):
            result = self.mul(result, x)
        return result

    @cache
    def val(self, x):
        if x == 0:
            return self.precision
        return next(i for i in range(self.precision) if x // self.p**i % self.p)


def check_family(ring, powers, weights, coeffs, pure):
    axes = range(len(powers))
    supports = (subset for n in range(1, len(powers) + 1)
                for subset in combinations(axes, n))
    mixed = dict(zip(supports, coeffs, strict=True))

    def prod_at(x, subset, coeff):
        for i in subset:
            coeff = ring.mul(coeff, x[i])
        return coeff

    image, certified = set(), set()
    for x in product(ring.values, repeat=len(powers)):
        value = 0
        for i in axes:
            value = ring.add(value, ring.mul(pure[i], ring.power(x[i], powers[i])))
        for subset, coeff in mixed.items():
            value = ring.add(value, prod_at(x, subset, coeff))
        image.add(value)

        centered = dict.fromkeys(mixed, 0)
        for subset, coeff in mixed.items():
            for keep in centered:
                if set(keep) <= set(subset):
                    rest = tuple(i for i in subset if i not in keep)
                    centered[keep] = ring.add(centered[keep], prod_at(x, rest, coeff))

        for k in range(ring.precision):
            bounds = [-((a - k) // q) for a, q in zip(weights, powers)]
            levels = {s: ring.val(c) + sum(bounds[i] for i in s)
                      for s, c in centered.items()}
            if min(levels.values()) < k:
                break
            reduced = {s: (centered[s] // ring.p**ring.val(centered[s])) % ring.p
                       for s in levels if levels[s] == k}
            for i in axes:
                if weights[i] + powers[i] * bounds[i] == k:
                    reduced[i,] = (reduced.get((i,), 0) +
                                   pure[i] // ring.p**weights[i]) % ring.p
            if not any(reduced.values()):
                digit = ring.p**k
                certified.update(c for c in ring.values
                                 if c % digit == value % digit
                                 and c % (ring.p * digit) != value % (ring.p * digit))
            if min(levels.values()) == k:
                break
    assert certified == set(ring.values) - image, (powers, weights, coeffs, pure)
    return len(certified)


def main():
    rng = Random(417)
    binary = Ring(2, 3)
    cases = omissions = targets = 0
    for coeffs in product(binary.values, repeat=3):
        omissions += check_family(binary, (2, 2), (0, 1), coeffs, (1, 2))
        cases += 1
        targets += binary.size

    for p, depth, powers, weights in [
        (2, 3, (2, 4, 8), (0, 1, 3)),
        (2, 2, (2, 4, 8, 8), (0, 1, 3, 7)),
        (3, 2, (3, 3), (0, 2)),
        (3, 2, (3, 3, 3), (0, 1, 2)),
    ]:
        ring = Ring(p, depth)
        for _ in range(12):
            coeffs = [rng.randrange(ring.size) for _ in range(2**len(powers) - 1)]
            # Keep pure coefficients exact even when their class is invisible mod t^N.
            pure = [p**a * (rng.randrange(1, p) + p * rng.randrange(ring.size))
                    for a in weights]
            omissions += check_family(ring, powers, weights, coeffs, pure)
            cases += 1
            targets += ring.size

    # Explicit tie: the residue restriction to each axis is zero.
    def residue(bits):
        a, b, c, d = bits
        return (a**8 + a + a*b + c*d) % 2
    assert all(residue(tuple(int(i == j) for i in range(4))) == 0 for j in range(4))
    assert residue((1, 1, 1, 1)) == 0 and residue((1, 1, 0, 0)) == 1
    # Fix X_0=1, X_2 through X_7=0 in the octic over the quotient.
    assert {binary.add(u, binary.mul(2, binary.power(u, 8)))
            for u in binary.values} == set(binary.values)

    # Enumerate the repeated-power counterexample directly, with all four inputs.
    wall_image = set()
    for x, y, z, w in product(binary.values, repeat=4):
        value = binary.add(binary.mul(x, y), binary.mul(y, y))
        for i, u in enumerate((x, y, z, w)):
            value ^= binary.mul(2**i, binary.power(u, 4))
        wall_image.add(value)
    assert wall_image == {c for c in binary.values if binary.val(c) != 1}
    # All Boolean functions on three variables and all higher-power masks.
    # Recover the multiaffine part from its truth table by Mobius inversion.
    for truth in range(256):
        for mask in range(8):
            coeffs = [(truth >> u) & 1 ^ ((u & mask).bit_count() % 2)
                      for u in range(8)]
            for bit in (1, 2, 4):
                for u in range(8):
                    if u & bit:
                        coeffs[u] ^= coeffs[u ^ bit]
            zeros = {u for u in range(8) if not (truth >> u) & 1}
            singular = True
            for u in zeros:
                for bit in (1, 2, 4):
                    derivative = sum(coeffs[s] for s in range(8) if s & bit
                                     and (s ^ bit) & ~u == 0) % 2
                    singular &= derivative == 0
            edge_rule = all(((u ^ bit) in zeros) == (bit & mask == 0)
                            for u in zeros for bit in (1, 2, 4))
            assert singular == edge_rule

    deeper = Ring(2, 6)
    norm_image = set()
    for x, y in product(deeper.values, repeat=2):
        value = (deeper.power(x, 2) ^ deeper.mul(x, y) ^ deeper.power(y, 2)
                 ^ deeper.mul(2, deeper.power(x, 4)) ^ deeper.mul(4, deeper.power(y, 4)))
        norm_image.add(value)
    assert norm_image == {c for c in deeper.values if c == 0 or deeper.val(c) % 2 == 0}
    print(f"{cases} coefficient cases, {targets} targets, {omissions} certified omissions")
    print("Rank-four example slice surjects modulo t^3; quartic image misses exactly 2 and 6 (binary encoding).")


if __name__ == "__main__":
    main()
