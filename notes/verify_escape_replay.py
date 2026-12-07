"""Replay the two FamB escapes over the length-81 binary series ring."""

PRECISION = 81
MASK = (1 << PRECISION) - 1
ODD_MASK = sum(1 << i for i in range(1, PRECISION, 2))


def order(series):
    if series == 0:
        return PRECISION
    return (series & -series).bit_length() - 1


def multiply(left, right):
    result = 0
    while right:
        bit = right & -right
        result ^= (left << order(bit)) & MASK
        right ^= bit
    return result


def powers(value, degree):
    result = [1]
    while len(result) <= degree:
        result.append(multiply(result[-1], value))
    return result


def taylor(polynomial, center, axis):
    max_u = max(key[0] for key in polynomial)
    max_y = max(key[1] for key in polynomial)
    x_powers = powers(center[0], max_u)
    y_powers = powers(center[1], max_y)
    result = [0] * ((max_u, max_y)[axis] + 1)
    for (i, j), coefficient in polynomial.items():
        degree = (i, j)[axis]
        k = degree
        while True:
            u_power = i - k if axis == 0 else i
            y_power = j - k if axis == 1 else j
            result[k] ^= multiply(coefficient, multiply(x_powers[u_power], y_powers[y_power]))
            if k == 0:
                break
            k = (k - 1) & degree
    return result


def recombine(b, s):
    result = s + [0] * max(0, 2 * len(b) - 1 - len(s))
    for degree, coefficient in enumerate(b):
        result[2 * degree] ^= (multiply(coefficient, coefficient) << 1) & MASK
    return result


def scale(coefficients, radius):
    return [(coefficient << (radius * i)) & MASK for i, coefficient in enumerate(coefficients)]


def linear_image(coefficients, mask, target=None, square_variable=False):
    basis = {}
    columns = []
    for bit in range(PRECISION):
        column = 0
        for degree, coefficient in enumerate(coefficients[1:], 1):
            assert not coefficient or degree & (degree - 1) == 0
            column ^= (coefficient << (bit * degree)) & mask
        columns.append(column)
    if square_variable:
        columns.extend(1 << bit for bit in range(0, PRECISION, 2))
    for column in columns:
        while column:
            pivot = order(column)
            if pivot not in basis:
                basis[pivot] = column
                break
            column ^= basis[pivot]
    target = (coefficients[0] if target is None else target) & mask
    while target and order(target) in basis:
        target ^= basis[order(target)]
    return tuple(sorted(basis)), order(target)


def ordinary_newton(coefficients):
    derivative = order(coefficients[1])
    radius = PRECISION - derivative
    return derivative < PRECISION and all(
        coefficient == 0 or order(coefficient) + degree * radius > PRECISION
        for degree, coefficient in enumerate(coefficients[2:], 2)
    )


def recentered_orders(center, b, s, shift, axis):
    shifted = (center[0] ^ shift[0], center[1] ^ shift[1])
    return recombine(taylor(b, shifted, axis), taylor(s, shifted, axis))


def certify_projected_quadratic(trial, coefficients):
    if trial == 42:
        radius, odd_cutoff, derivative = 3, 71, 81
    else:
        radius, odd_cutoff, derivative = 2, 69, 78
    scaled = scale(coefficients, radius)
    assert order(scaled[2] & ODD_MASK) == odd_cutoff
    assert order(scaled[1]) == derivative > odd_cutoff
    assert scaled[3] == 0 and order(scaled[4]) == 79 > odd_cutoff
    assert linear_image(scaled, ODD_MASK)[0] == tuple(range(odd_cutoff, PRECISION, 2))

    # Z varies independently through the whole series ring. Its square adds
    # every even basis bit, including those below the odd cutoff.
    expected = tuple(bit for bit in range(PRECISION) if not bit & 1 or bit >= odd_cutoff)
    pivots, residual = linear_image(scaled, MASK, square_variable=True)
    assert pivots == expected and residual == PRECISION
    for bit in range(PRECISION):
        residual = linear_image(scaled, MASK, 1 << bit, square_variable=True)[1]
        assert (residual == PRECISION) == (bit in expected)
    assert len(pivots) == (46 if trial == 42 else 47)
    print("projected quadratic with independent square", trial, radius, odd_cutoff,
          len(pivots), "odd pivots", tuple(range(odd_cutoff, PRECISION, 2)), flush=True)


def replay(trial, center, b, s, b_orders, s_orders, f_orders, radii):
    for axis in range(2):
        b_jet = taylor(b, center, axis)
        s_jet = taylor(s, center, axis)
        full = recombine(b_jet, s_jet)
        assert tuple(map(order, b_jet)) == b_orders[axis]
        assert tuple(map(order, s_jet)) == s_orders[axis]
        assert tuple(map(order, full)) == f_orders[axis]
        if axis == 0:
            certify_projected_quadratic(trial, full)
            for j in range(1, len(full)):
                depth = order(full[j] if j & 1 else full[j] & ODD_MASK)
                assert depth + 8 * j >= PRECISION
            low_digits = center[0] & 255
            sliced = recentered_orders(center, b, s, (center[0] ^ low_digits, 0), 0)[0]
            assert sliced & ODD_MASK == 0
            print("eight-digit base slice", trial, hex(low_digits), flush=True)
        for radius in radii[axis]:
            scaled = scale(full, radius)
            whole = linear_image(scaled, MASK)
            odd = linear_image(scaled, ODD_MASK)
            assert whole[1] < PRECISION and odd[1] == PRECISION
            if trial == 78 and axis == 0 and radius == 2:
                assert odd[0] == tuple(range(69, 81, 2))
            print(trial, "UY"[axis], radius, tuple(map(order, scaled)),
                  (len(whole[0]), whole[1]), odd[0], flush=True)
        assert not ordinary_newton(full)

    if trial == 42:
        f = recentered_orders(center, b, s, (0x24, 0x18000), 1)
        assert f[0] & ODD_MASK == 0
        assert tuple(map(order, f)) == (64, 61, 47, 81, 9, 49, 35)
        assert ordinary_newton(f)
        print("coupled recenter", trial, 0x24, 0x18000, tuple(map(order, f)), flush=True)
    else:
        odd_anchors = 0
        for u_digits in range(1 << 9):
            for y_digits in range(1 << 4):
                shift = (u_digits << 1, y_digits << 15)
                f_y = recentered_orders(center, b, s, shift, 1)
                if f_y[0] & ODD_MASK:
                    continue
                odd_anchors += 1
                f_u = recentered_orders(center, b, s, shift, 0)
                assert not ordinary_newton(f_y) and not ordinary_newton(f_u)
        assert odd_anchors == 64
        print("coupled scan", trial, odd_anchors, flush=True)


def main():
    replay(
        42, (0x1da4cf7f1bd7be0138, 0x57e56439d2a1554a11c9),
        {(0, 2): 16, (1, 1): 268435456, (0, 3): 131072,
         (0, 1): 131072, (0, 0): 409440945168},
        {(2, 1): 2361183276619194695680, (4, 1): 147573952589676412928,
         (2, 5): 35184372088832},
        ((31, 28), (31, 23, 4, 17)),
        ((63, 81, 57, 81, 67), (63, 63, 81, 81, 51, 51)),
        ((66, 81, 60, 81, 67), (66, 63, 47, 81, 9, 51, 35)),
        ((0, 2, 3, 4), (8, 9, 14, 15, 18))
    )
    replay(
        78, (0x2bccb0d2328f0b2e3, 0x91c5f06eb96a190765b9),
        {(0, 2): 1048584, (1, 0): 8589934592, (0, 0): 780991604744,
         (2, 0): 34359738368, (0, 4): 512},
        {(3, 1): 75557863725914323419136, (2, 3): 9223372036854775808,
         (2, 1): 9232379236109516800, (4, 1): 604462909807314587353088,
         (2, 5): 9007199254740992},
        ((32, 33, 35), (32, 81, 3, 81, 9)),
        ((65, 76, 65, 76, 79), (65, 65, 63, 63, 53, 53)),
        ((68, 76, 65, 76, 71), (68, 65, 63, 63, 7, 53, 81, 81, 19)),
        ((2, 3, 4, 5), (6, 8, 14, 15, 16))
    )


if __name__ == "__main__":
    main()
