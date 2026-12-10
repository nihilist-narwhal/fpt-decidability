"""Exact finite-field and truncated-ring checks of the tangent arguments."""

from itertools import product


def dot(x, y):
    return (x & y).bit_count() % 2


def times_root(y):
    # Multiplication by a root of X^3+X+1 in F_8, on the F_2 basis 1,a,a².
    return ((y << 1) & 7) ^ (3 if y & 4 else 0)


def rank_two_pencil():
    # Q1=x.y, Q2=x.(a*y) on F_2^6. Every nonzero pencil member has rank 6.
    images = [times_root(y) for y in range(8)]
    assert len(set(images)) == len({y ^ images[y] for y in range(8)}) == 8
    transpose = [sum(dot(x, times_root(1 << j)) << j for j in range(3))
                 for x in range(8)]
    points = []
    for v in range(64):
        x, y = v & 7, v >> 3
        points.append((v, dot(x, y), dot(x, images[y]),
                       y | (x << 3), images[y] | (transpose[x] << 3)))
    cases = 0
    minimum = 64
    for linear1 in range(64):
        for linear2 in range(64):
            counts = [0] * 4
            for v, q1, q2, derivative1, derivative2 in points:
                g1, g2 = derivative1 ^ linear1, derivative2 ^ linear2
                if g1 and g2 and g1 != g2:
                    target = (q1 ^ dot(v, linear1)) + 2*(q2 ^ dot(v, linear2))
                    counts[target] += 1
            assert min(counts) > 0
            minimum = min(minimum, min(counts))
            cases += len(counts)
    print(f"{cases} perturbed quadratic systems; minimum smooth zeros = {minimum}")


def multiply(x, y):
    result = 0
    while y:
        if y & 1:
            result ^= x
        x <<= 1
        y >>= 1
    return result


def order(x, depth):
    return (x & -x).bit_length()-1 if x else depth


def nonlinear_lifts(depth):
    # On z=xy the remaining equation is x²+xy+y²+t*x³=d in F_2[[t]].
    mask = (1 << depth)-1
    larger_mask = (1 << (depth+1))-1

    def value(x, y):
        xx = multiply(x, x)
        return xx ^ multiply(x, y) ^ multiply(y, y) ^ (multiply(xx, x) << 1)

    image = {value(x, y) & larger_mask
             for x in range(0, larger_mask+1, 2)
             for y in range(0, larger_mask+1, 2)}
    checks = 0
    for x in range(0, mask+1, 2):
        for y in range(0, mask+1, 2):
            beta = min(order(x, depth), order(y, depth))
            d = value(x, y) & mask
            if 2*beta >= depth:
                assert d == 0
            else:
                assert d in image and (d ^ (1 << depth)) in image
            checks += 1
    print(f"depth {depth}: {checks} critical-center comparisons")


def jet_pattern_checks():
    # X^3, t*X*Y, t^2*Z have weights 3m,3m+1,3m+2
    # for weights (m,2m,3m); X*Z eventually disappears.
    supports = [((3, 0, 0), 0), ((1, 1, 0), 1), ((0, 0, 1), 2), ((1, 0, 1), 0)]
    rows = []
    for m in (3, 4, 19, 200):
        weights = (m, 2*m, 3*m)
        values = [offset + sum(e*g for e, g in zip(monomial, weights, strict=True))
                  for monomial, offset in supports]
        rows.append(tuple(min(3, value - min(values)) for value in values))
    assert rows == [(0, 1, 2, 3)] * len(rows)
    print("Three-digit pattern checked at four scales")


def cover_checks(prime, exponent, threshold=2):
    # Keep the first digit above the value of A^exponent as well.
    depth = exponent * threshold + 2
    elements = list(product(range(prime), repeat=depth))

    def power(poly):
        result = [1] + [0] * (depth - 1)
        for _ in range(exponent):
            result = [sum(result[j] * poly[i-j] for j in range(i+1)) % prime
                      for i in range(depth)]
        return tuple(result)

    powers = {power(poly) for poly in elements}
    for poly in elements:
        target = [0, *power(poly)[:-1]]
        pos = exponent * threshold
        target[pos] = (target[pos] + 1) % prime
        assert (tuple(target) in powers) == (not any(poly[:threshold]))
    print(f"p={prime}: {len(elements)} truncated cover tests modulo t^{depth}")


def cartier(poly, width):
    # P = sum t^i C_i(P)^width, for a power of two in F_2[t].
    coords = [0] * width
    for pos in range(poly.bit_length()):
        if poly & (1 << pos):
            coords[pos % width] |= 1 << (pos // width)
    return coords


def balanced_cycle_checks():
    # Two coupled rows with heights 2,1,0,1 for X,Y and the two slacks.
    def square(poly):
        return multiply(poly, poly)

    def linear_coordinates(constant, blocks):
        result = cartier(constant, 4)
        for coeff, height, value in blocks:
            for pos, variable in enumerate(cartier(value, 4 >> height)):
                weight = coeff << (pos << height)
                for i, coordinate in enumerate(cartier(weight, 4)):
                    result[i] ^= multiply(coordinate, variable)
        return result

    count = 0
    for x, y, z, w in product(range(8), repeat=4):
        row1 = 5 ^ square(square(x)) ^ (square(y) << 1) ^ (z << 3)
        row2 = 3 ^ multiply(3, square(x)) ^ y ^ (w << 2)
        first = linear_coordinates(5, [(1, 2, x), (2, 1, y), (8, 0, z)])
        second = linear_coordinates(square(3), [(square(3), 2, x),
                                                (1, 1, y), (16, 1, w)])
        assert first == cartier(row1, 4)
        assert second == cartier(square(row2), 4)
        count += 1
    print(f"{count} two-row Frobenius systems checked coordinate by coordinate")


if __name__ == "__main__":
    rank_two_pencil()
    for n in (3, 5, 7):
        nonlinear_lifts(n)
    jet_pattern_checks()
    cover_checks(3, 2)
    cover_checks(2, 3)
    balanced_cycle_checks()
