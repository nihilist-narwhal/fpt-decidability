"""Finite arithmetic checks for the polynomial degree bound and the translated slope."""

from math import comb


def exponents(total, count):
    if count == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in exponents(total - first, count - 1):
            yield (first,) + tail


def check_first_collision(dimension, base):
    weights = [base**i for i in range(dimension + 1)]
    observed = set()
    for degree in range(base):
        for powers in exponents(degree, len(weights)):
            exponent = sum(weight * power for weight, power in zip(weights, powers))
            assert exponent not in observed
            observed.add(exponent)
    assert len(observed) == comb(base + dimension, dimension + 1)
    assert base * weights[0] == weights[1]


def multiply(x, y, precision):
    """Polynomial multiplication in F_2[t] modulo t^precision."""
    result = 0
    while y:
        if y & 1:
            result ^= x
        x <<= 1
        y >>= 1
    return result & ((1 << precision) - 1)


def power(x, n, precision):
    result = 1
    while n:
        if n & 1:
            result = multiply(result, x, precision)
        x = multiply(x, x, precision)
        n >>= 1
    return result


def unit_inverse(x, precision):
    assert x & 1
    inverse = 1
    for i in range(1, precision):
        if multiply(inverse, x, i + 1) & (1 << i):
            inverse ^= 1 << i
    return inverse


def check_slope(base, scale_order, precision):
    # Simulate the projection at the lower center X=(0,0), with S=t^s.
    # This tests the fine arithmetic; a finite quotient has no proper coarsening.
    c_order = 3 * scale_order + 1
    extended = precision + c_order + scale_order
    mask = (1 << extended) - 1
    c = 1 << c_order

    def board(x, y):
        packed = (power(x, 2, extended) ^ (power(y, 2, extended) << 1)) & mask
        z = power(packed, base, extended) ^ ((x << scale_order) & mask)
        w = power(packed, base**2, extended) ^ ((y << scale_order) & mask)
        return packed, z, w

    _, z, w = board(0b11, 0b101)
    slope = multiply(z, unit_inverse(w ^ c, extended), extended)
    target = (slope << c_order) & mask
    x = y = 0
    for _ in range(precision):
        packed, _, _ = board(x, y)
        numerators = target ^ power(packed, base, extended), power(packed, base**2, extended)
        assert all(num % (1 << scale_order) == 0 for num in numerators)
        next_x, next_y = (num >> scale_order for num in numerators)
        if (x, y) == (next_x, next_y):
            break
        x, y = next_x, next_y
    else:
        raise AssertionError("local lift did not stabilize")
    _, new_z, new_w = board(x, y)
    assert new_w == 0 and new_z == target
    assert new_z >> c_order & ((1 << precision) - 1) == slope & ((1 << precision) - 1)
    assert (w ^ c) & 1 and (new_w ^ c) == c


def check_wild_septic(order, u, v, precision):
    # B=t^-order, c=t^-1, T=t^(order-1)*W. Normalize by t^(2*order-1)
    # after clearing denominators in the original equation.
    extended = precision + 2 * order
    mask = (1 << precision) - 1
    delta_scaled = power(u ^ v, 16, extended)
    assert delta_scaled % (1 << (2 * order)) == 0
    slope_unit = 1 ^ power(u, 8, extended)
    cubic = power(slope_unit, 2, extended)
    quartic = 1 ^ power(v, 16, extended)
    coefficients = [
        1 ^ (delta_scaled >> (2 * order - 1)),
        slope_unit ^ (delta_scaled >> order),
        0,
    ]
    for i, coefficient in enumerate((cubic, quartic, quartic, 1, 1), start=3):
        coefficients.append(coefficient << (i * (order - 1) - (2 * order - 1)))

    def evaluate(w):
        value = 0
        for coefficient in reversed(coefficients):
            value = multiply(value, w, precision) ^ coefficient
        return value & mask

    root = 1
    assert evaluate(root) % 2 == 0
    for i in range(1, precision):
        if evaluate(root) & (1 << i):
            root ^= 1 << i
    assert evaluate(root) == 0
    linear_guess = multiply(coefficients[0], unit_inverse(coefficients[1], precision), precision)
    assert (linear_guess ^ root) % (1 << (order - 2)) == 0

    displacement = root << (order - 1)
    z = displacement ^ 1
    scaled_y = multiply(slope_unit, displacement, extended)
    right = z ^ power(z, 7, extended) ^ (1 << (2 * order - 1))
    right ^= multiply(power(u, 16, extended), power(z, 3, extended), extended)
    right ^= multiply(power(v, 16, extended), power(z, 5, extended), extended)
    left = power(scaled_y, 2, extended) ^ (scaled_y << order)
    assert (left ^ right) % (1 << (precision + 2 * order - 1)) == 0
    # At the critical balance the reduced normalized polynomial has no F_2 root.
    assert all((1 + w + w**3) % 2 == 1 for w in (0, 1))


if __name__ == "__main__":
    for dimension in (2, 3, 6):
        for degree in (2, 3, 5, 8):
            check_first_collision(dimension, degree)
    for degree in (2, 3, 5):
        for order in (2, 7, 11):
            check_slope(degree, order, 128)
    for order in (4, 8, 15):
        for u, v in ((0, 0), (2, 2), (2, 2 ^ (1 << order))):
            check_wild_septic(order, u, v, 64)
    print("Passed 12 degree bounds, 9 slope lifts at 128 digits and 9 wild septic lifts at 64 digits.")
