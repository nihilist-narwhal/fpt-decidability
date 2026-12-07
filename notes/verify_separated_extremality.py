"""Finite image comparisons for the channel lifting and its boundary."""


def digits(code, p, length):
    out = []
    while len(out) < length:
        code, value = divmod(code, p)
        out.append(value)
    return tuple(out)


def encode(series, p):
    value = 0
    for digit in reversed(series):
        value = p * value + digit
    return value


def add(left, right, p):
    return tuple(divmod(a + b, p)[1] for a, b in zip(left, right))


def multiply(left, right, p):
    out = [0] * len(left)
    for i, a in enumerate(left):
        for j, b in enumerate(right[:len(left) - i]):
            out[i + j] = divmod(out[i + j] + a * b, p)[1]
    return tuple(out)


def shift(series, n):
    return ((0,) * n + series)[:len(series)]


def frobenius(series, p):
    out = [0] * len(series)
    for i in range(-divmod(-len(series), p)[0]):
        out[i * p] = series[i]
    return tuple(out)


def contributions(p, n, start, linear, is_z):
    width = max(0, -divmod(start - n, p)[0], n - linear)
    size = pow(p, width)
    out = []
    for code in range(size):
        u = digits(code, p, n)
        up = frobenius(u, p)
        value = add(shift(up, start), shift(u, linear), p)
        if not is_z:
            # u^(p+1) can survive, although its increment starts at degree one.
            value = add(value, shift(multiply(up, u, p), linear), p)
            # u^(2p) has increment of order at least p.
            value = add(value, shift(multiply(up, up, p), start + 1), p)
        out.append((u, value))
    return out


def check_image(p, m, starts):
    n = m + 1
    cutoff = min(n, max(starts) - p + 1)
    linear = [divmod((p - 1) * m + start, p)[0] + 1 for start in starts]
    rows = [contributions(p, n, start, depth, index == 0)
            for index, (start, depth) in enumerate(zip(starts, linear))]
    cross_depth = max(linear[1:])
    zero = (0,) * n
    image = set()

    def visit(index, total, previous):
        if index == len(rows):
            image.add(encode(total, p))
            return
        for u, value in rows[index]:
            candidate = add(total, value, p)
            if index == 2:
                candidate = add(candidate, shift(multiply(previous, u, p), cross_depth), p)
            visit(index + 1, candidate, u)

    visit(0, zero, zero)
    low_modulus = pow(p, cutoff)
    low_values = {divmod(value, low_modulus)[1] for value in image}
    assert len(image) == len(low_values) * pow(p, n - cutoff)
    if max(starts[1:]) - min(starts[1:]) <= p - 1:
        short = min(n, min(starts[1:]))
        modulus = pow(p, short)
        scalar = {divmod(encode(row[1], p), modulus)[1] for row in rows[0]}
        assert len(image) == len(scalar) * pow(p, n - short)
        assert all(divmod(value, modulus)[1] in scalar for value in image)
    return len(image), len(low_values)


def boundary(n):
    m = 4 * n + 1
    target = 1 << m
    odd_mask = sum(1 << i for i in range(1, m + 1, 2))
    for w in range(1 << (n + 1)):
        w2 = sum(1 << (2 * i) for i in range(n + 1) if w & (1 << i))
        output = (w2 << (2 * n + 1)) ^ (w << (3 * n + 1))
        assert (output ^ target) & odd_mask
    # At (1,1,t^(2n+1)) the squared and leading base terms cancel in pairs.
    y_derivative = 2 * n + 1
    quadratic_order = 0
    residual = 4 * n + 2
    assert residual == 2 * y_derivative - quadratic_order
    assert 2 * (y_derivative + n) == m + 1 + 2 * n


def endpoint_bit_maps():
    checked = 0
    for lam in (1, 3, 5):
        for m in range(lam, 10, 2):
            n = m + 1
            cutoff = 1 << n
            mask = cutoff - 1
            for unit in (1, 3):
                b2 = 1 if unit == 1 else 5
                c = unit << divmod(m + lam, 2)[0]
                a = 1 << divmod(m + 2, 2)[0]
                higher = unit << (lam + 1)
                basis = {}
                for i in range(n):
                    z_column = (1 << (2 * i)) ^ (a << i)
                    w_column = (b2 << (lam + 2 * i)) ^ (c << i) ^ (higher << (4 * i))
                    for column in (z_column & mask, w_column & mask):
                        while column:
                            bit = (column & -column).bit_length() - 1
                            if bit not in basis:
                                basis[bit] = column
                                break
                            column ^= basis[bit]
                assert m not in basis
                assert all(i in basis for i in range(lam, m))
                checked += 1
    return checked


def binary_product(x, y, mask):
    value = 0
    while y:
        if y & 1:
            value ^= x
        x <<= 1
        y >>= 1
    return value & mask


def check_varying_cut():
    # The slopes b(V) ascend and descend through distinct unit residue balls.
    n = 8
    mask = (1 << n) - 1
    odd = sum(1 << i for i in range(1, n, 2))
    checks = 0
    cutoffs = set()
    for v in range(32):
        b = v ^ 1
        if not b:
            continue
        lam = 1 + 2 * ((b & -b).bit_length() - 1)
        square_slot = binary_product(v, v, mask)
        combined = square_slot ^ (binary_product(b, b, mask) << 1)
        linear_depth = divmod(n - 1 + lam, 2)[0] + 1
        odd_image = set()
        for w in range(1 << n):
            w2 = binary_product(w, w, mask)
            polynomial = binary_product(combined, w2, mask)
            polynomial ^= binary_product(w2, w, mask) << linear_depth
            odd_image.add(polynomial & odd)
        cut = min(n, lam)
        cutoffs.add(cut)
        for target in range(1 << n):
            assert ((target & odd) in odd_image) == ((target & odd & ((1 << cut) - 1)) == 0)
            checks += 1
    assert cutoffs == {1, 3, 5, 7, 8}
    return checks


if __name__ == "__main__":
    for prime, threshold, channels in ((2, 6, (0, 3)), (3, 5, (0, 1, 2)),
                                       (3, 10, (0, 4, 8)), (5, 5, (0, 1, 2, 3, 4))):
        print(prime, threshold, channels, check_image(prime, threshold, channels))
    for depth in range(2, 9):
        boundary(depth)
    print("Seven endpoint examples passed, additional endpoint maps:", endpoint_bit_maps())
    print("Variable cutoff target checks:", check_varying_cut())
