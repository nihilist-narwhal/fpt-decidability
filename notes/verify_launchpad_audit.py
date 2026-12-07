"""Exact finite checks for the solvability transfer audit."""


def residue(value, modulus):
    return divmod(value, modulus)[1]


def power(base, exponent):
    value = 1
    while exponent:
        value *= base
        exponent -= 1
    return value


def binomial(n, k):
    if k > n:
        return 0
    value = 1
    for step in range(1, k + 1):
        value, remainder = divmod(value * (n - step + 1), step)
        assert remainder == 0
    return value


def binomial_mod(n, k, p):
    value = 1
    while n or k:
        n, n_digit = divmod(n, p)
        k, k_digit = divmod(k, p)
        value = residue(value * binomial(n_digit, k_digit), p)
    return value


def add_term(poly, exponent, coefficient, p):
    value = residue(poly.get(exponent, 0) + coefficient, p)
    if value:
        poly[exponent] = value
    else:
        poly.pop(exponent, None)


def product(left, right, p):
    out = {}
    for (i, j), a in left.items():
        for (k, l), b in right.items():
            add_term(out, (i + k, j + l), a * b, p)
    return out


def hasse(poly, order, p):
    out = {}
    a, b = order
    for (i, j), coefficient in poly.items():
        if a <= i and b <= j:
            add_term(out, (i - a, j - b), coefficient * binomial_mod(i, a, p) * binomial_mod(j, b, p), p)
    return out


def frobenius_terms(poly, weights, p):
    out = {}
    q = 1
    for weight in weights:
        for (i, j), coefficient in poly.items():
            add_term(out, (q * i, q * j), weight * coefficient, p)
        q *= p
    return out


def invariant(poly, weights, order, p):
    out = {}
    order_x, order_y = order
    for j, weight in enumerate(weights):
        q = power(p, j)
        multiplier = power(p, len(weights) - 1 - j)
        for (i, k), coefficient in hasse(poly, (q * order_x, q * order_y), p).items():
            add_term(out, (multiplier * i, multiplier * k), weight * coefficient, p)
    return out


def check_invariants():
    count = 0
    for p in (2, 3, 5, 7):
        for e in range(1, 5):
            s = e + 2
            coeffs = [residue(2 * i + 1, p) for i in range(e)] + [1]
            for pivot in range(e):
                weights = [0] * e
                weights[pivot] = 1
                for j in range(s - e + 1):
                    weights.append(residue(-sum(weights[j + i] * coeffs[i] for i in range(e)), p))
                for order in ((1, 0), (0, 1), (1, 2), (p, 1)):
                    bound = power(p, s - e + 1) * sum(order)
                    for monomial in ((bound - 1, 0), (0, bound - 1), (bound - 2, 1), (1, 1)):
                        peel = {monomial: 1 + residue(sum(monomial), p - 1), (0, 0): 1}
                        assert invariant(frobenius_terms(peel, coeffs, p), weights, order, p) == {}
                        count += 1
    return count


def check_valuation_bounds():
    count = 0
    for p in (2, 3, 5, 7):
        for e in range(1, 5):
            q = power(p, e)
            s = e + 2
            for m in tuple(range(25)) + (q - 1, q, q + 1):
                least_mu = -divmod(m, q)[0] - 1
                for i in range(e):
                    r = power(p, i)
                    low_coeff = divmod((q - r) * m, q)[0] + 1
                    assert q * (least_mu + 1) >= -m
                    assert q * least_mu < -m
                    assert low_coeff + (q - r) * (least_mu + 1) > 0
                    for j in range(s - e + 1):
                        for pivot in range(e):
                            old_scale = power(p, s - j - i)
                            new_scale = power(p, s - j - e)
                            cap = power(p, s - pivot)
                            assert q * (cap - old_scale) * m + old_scale * (q - r) * m == q * (cap - new_scale) * m
                            assert (cap - old_scale) * m + old_scale * (m + 1) > cap * m
                            count += 1
    return count


def check_cartier_digits():
    count = 0
    for p in (2, 3, 5, 7):
        for e in range(1, 5):
            q = power(p, e)
            for shift in (0, 1, q - 1):
                for initial in (-2 * q + q - 1 - shift, -1 - shift, 0, q - 1 - shift, 2 * q):
                    exponent = initial + shift
                    for place in range(1, e + 1):
                        exponent, digit = divmod(exponent, p)
                        if digit != p - 1:
                            scale = power(p, place)
                            assert residue(initial + shift, scale) != scale - 1
                            assert residue(initial + shift, q) != q - 1
                            break
                    else:
                        assert q * exponent + q - 1 == initial + shift
                    count += 1
    return count


def check_degree_drop():
    count = 0
    for p in (2, 3, 5, 7):
        for e in range(1, 5):
            q = power(p, e)
            for r in range(1, q):
                if residue(r, p) == 0:
                    continue
                first_margin = r * (q - 2) * q + r * (q - 1)
                assert first_margin > 0
                for j in (1, r):
                    scaled = (q - 1) * (q * (q + 2 * r) + j * r)
                    base = q * q * (q + r - 1)
                    assert scaled - base == first_margin + (q - 1) * (j - 1) * r
                    count += 1
                assert binomial_mod(q + r, q, p) == 1
    return count


def square_bits(value):
    squared = 0
    for index in range(value.bit_length()):
        if value & (1 << index):
            squared |= 1 << (2 * index)
    return squared


def check_critical_examples():
    count = 0
    critical = {(0, 2): 1, (3, 0): 1, (3, 1): 1}
    assert hasse(critical, (1, 0), 2) == {(2, 0): 1, (2, 1): 1}
    assert hasse(critical, (0, 1), 2) == {(3, 0): 1}
    assert {k: v for k, v in critical.items() if k[0] < 2} == {(0, 2): 1}
    y2_plus_u = {(2, 0): 1, (0, 1): 1}
    squared = product(y2_plus_u, y2_plus_u, 2)
    fourth = product(squared, squared, 2)
    unweighted = dict(squared)
    add_term(unweighted, (4, 0), 1, 2)
    assert unweighted == {(0, 2): 1}
    assert fourth == {(8, 0): 1, (0, 4): 1}
    fourth_precision = 8
    fourth_mask = (1 << fourth_precision) - 1
    w = next(w for w in range(1 << fourth_precision) if (w ^ (square_bits(w) << 1)) & fourth_mask == 1)
    assert (1 ^ square_bits(w) ^ (square_bits(square_bits(w)) << 2)) & fourth_mask == 0
    assert (w ^ 1) & 3 == 2
    assert 2 + 4 * 1 == 6
    for n in range(1, 9):
        precision = 2 * n + 2
        mask = (1 << precision) - 1
        origin = 1 << (2 * n + 1)
        odd_mask = sum(1 << index for index in range(1, precision, 2))
        assert 2 * n + 2 < 3 * n + 2
        jacobian = (1 << (2 * n + 2)) ^ origin
        assert jacobian & -jacobian == origin
        for x_residue in (0, 1):
            assert (x_residue * x_residue * x_residue + x_residue) & 1 == 0
        for y in range(1 << (n + 1)):
            s = ((square_bits(y) << 1) ^ (y << (n + 1)) ^ origin) & mask
            assert s & odd_mask
            for z in range(1 << (n + 1)):
                assert s ^ square_bits(z)
                count += 1
    return count


def pairing(left, right, modulus):
    a0, a1 = left
    c0, c1 = right
    return residue(a0 * c0 + 3 * a0 * c1 + 2 * a1 * c0 + 7 * a1 * c1, modulus)


def check_reciprocity_normalization():
    count = 0
    unit = (1, 0)
    for modulus in (4, 8, 9, 25, 49):
        assert pairing(unit, unit, modulus) == 1
        assert residue(-pairing(unit, unit, modulus), modulus) != 1
        for a in range(modulus):
            for c in range(modulus):
                left, right = (1, a), (1, c)
                r = pairing(left, unit, modulus)
                s = pairing(unit, right, modulus)
                value = pairing(left, right, modulus)
                assert pairing((1 - r, a), unit, modulus) == 0
                assert pairing(unit, (1 - s, c), modulus) == 0
                assert (residue(-value, modulus) == 0) == (value == 0)
                for z in (0, value, residue(value + 1, modulus)):
                    modified = pairing((2 - r, a), (1 - s - z + r * s, c), modulus)
                    assert (modified == 0) == (z == value)
                    count += 1
    return count


print("Hasse recurrence identities", check_invariants())
print("Peeling and invariant valuation margins", check_valuation_bounds())
print("Iterated Cartier digit extraction", check_cartier_digits())
print("Conditional degree drop valuations", check_degree_drop())
print("Critical factors, role swap and lifting obstruction", check_critical_examples())
print("Reciprocity normalization", check_reciprocity_normalization())
