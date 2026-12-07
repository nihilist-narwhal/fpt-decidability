"""Exact finite checks for the Laurent-series solvability follow-up."""


def residue(value, modulus):
    return divmod(value, modulus)[1]


def integer_power(base, exponent):
    result = 1
    while exponent:
        result *= base
        exponent -= 1
    return result


def add_term(poly, monomial, coefficient, p):
    value = residue(poly.get(monomial, 0) + coefficient, p)
    if value:
        poly[monomial] = value
    else:
        poly.pop(monomial, None)


def add_poly(left, right, p, sign=1):
    result = dict(left)
    for monomial, coefficient in right.items():
        add_term(result, monomial, sign * coefficient, p)
    return result


def multiply(left, right, p, precision):
    result = {}
    for (x1, t1), a in left.items():
        for (x2, t2), b in right.items():
            if t1 + t2 < precision:
                add_term(result, (x1 + x2, t1 + t2), a * b, p)
    return result


def poly_power(base, exponent, p, precision):
    result = {(0, 0): 1}
    while exponent:
        if exponent & 1:
            result = multiply(result, base, p, precision)
        exponent >>= 1
        if exponent:
            base = multiply(base, base, p, precision)
    return result


def frobenius(poly, q, precision):
    return {(q * x, q * t): coefficient for (x, t), coefficient in poly.items() if q * t < precision}


def check_principal_units():
    tame_count = 0
    wild_count = 0
    precision = 7
    for p in (2, 3, 5, 7, 11):
        for degree in range(2, 12):
            if residue(degree, p) == 0:
                continue
            inverse = next(candidate for candidate in range(1, p) if residue(degree * candidate, p) == 1)
            for seed in range(25):
                target = {(0, 0): 1}
                for index in range(1, precision):
                    add_term(target, (0, index), seed * index + integer_power(index, 3), p)
                root = {(0, 0): 1}
                for index in range(1, precision):
                    power_at_index = poly_power(root, degree, p, index + 1).get((0, index), 0)
                    delta = target.get((0, index), 0) - power_at_index
                    add_term(root, (0, index), inverse * delta, p)
                assert poly_power(root, degree, p, precision) == target
                tame_count += 1
        for index in range(1, precision):
            if residue(index, p) == 0:
                continue
            target = {(0, 0): 1, (0, index): 1}
            for coefficient in range(p):
                trial = {(0, 0): 1, (0, 1): coefficient}
                powered = frobenius(trial, p, precision)
                assert all(residue(monomial[1], p) == 0 for monomial in powered)
                assert powered != target
                wild_count += 1
    return tame_count, wild_count


def least_frobenius_power(index, p):
    factor = 1
    while True:
        quotient, digit = divmod(index, p)
        if digit:
            return factor
        factor *= p
        index = quotient


def check_mixed_support():
    count = 0
    p_base = {(1, 0): 1, (0, 1): 1}
    for p in (2, 3, 5, 7):
        for e in range(1, 4):
            q = integer_power(p, e)
            for index in range(1, q):
                factor = least_frobenius_power(index, p)
                assert residue(index, factor) == 0
                assert residue(index, p * factor) != 0
                for m in (0, 1, 3, q - 1, q, q + 2):
                    min_coeff = divmod((q - factor) * m, q)[0] + 1
                    for depth in (0, divmod(m, 2)[0], m):
                        correction = divmod(depth + q - 1, q)[0]
                        assert min_coeff + factor * correction > depth
                        count += 1
                if index < 29:
                    i_power = poly_power(p_base, index, p, index + 1)
                    positive = sorted(monomial[1] for monomial in i_power if monomial[1] > 0)
                    assert positive[0] == factor
    return count


def coefficient_model(channels, tail, coefficients, p, q, precision):
    result = dict(tail)
    for r, channel in enumerate(channels):
        for (x, t), coefficient in frobenius(channel, q, precision).items():
            if t + r < precision:
                add_term(result, (x, t + r), coefficient, p)
    for i, coefficient in coefficients.items():
        power = poly_power(channels[0], i, p, precision)
        result = add_poly(result, multiply(coefficient, power, p, precision), p)
    return result


def check_one_step_peeling():
    count = 0
    for p, q in ((2, 2), (2, 4), (2, 8), (3, 3), (3, 9), (5, 5)):
        for m in range(10):
            precision = m + 2
            coefficients = {}
            for i in range(1, q):
                factor = least_frobenius_power(i, p)
                depth = divmod((q - factor) * m, q)[0] + 1
                coefficients[i] = {(0, depth): 1, (1, depth): 1}
            for chosen_depth in range(m + 1):
                channels = ({(0, 0): 1, (1, 0): 1},) * q
                tail = {(1, 0): 1}
                old_model = coefficient_model(channels, tail, coefficients, p, q, precision)
                discrepancy = {(0, chosen_depth): 1, (1, chosen_depth): 1, (q, m): p - 1}
                target = add_poly(old_model, discrepancy, p)
                correction_channels = {r: {} for r in range(q)}
                correction_tail = {}
                for (x, t), coefficient in discrepancy.items():
                    x_root, index = divmod(x, q)
                    if index:
                        add_term(correction_tail, (x, t), coefficient, p)
                    else:
                        t_root, channel = divmod(t, q)
                        add_term(correction_channels[channel], (x_root, t_root), coefficient, p)
                adjusted_channels = [add_poly(channel, correction_channels[r], p) for r, channel in enumerate(channels)]
                adjusted_tail = add_poly(tail, correction_tail, p)
                new_model = coefficient_model(adjusted_channels, adjusted_tail, coefficients, p, q, precision)
                remaining = add_poly(target, new_model, p, -1)
                assert all(monomial[1] > chosen_depth for monomial in remaining)
                packed_length = q + 1
                assert packed_length * (chosen_depth + 1) > packed_length * chosen_depth + (packed_length - 1)
                count += 1
    return count


def check_peeling_endpoint():
    count = 0
    for p in (2, 3, 5, 7, 11):
        for e in range(1, 4):
            q = integer_power(p, e)
            for j in range(e):
                lower = integer_power(p, j)
                for n in (1, 3, 12):
                    m = q * n
                    assert q * (q - lower) * n == (q - lower) * m
                    for b_value in range(n):
                        assert q * b_value < (q - lower) * n + lower * b_value < m
                        count += 1
                    for residue_value in range(p):
                        assert residue(integer_power(residue_value, q) - integer_power(residue_value, lower), p) == 0
                        count += 1
    return count


def matrix_multiply(left, right):
    return tuple(tuple(sum(a * b for a, b in zip(row, column)) for column in zip(*right)) for row in left)


def monomial_map(matrix, coordinates, p):
    values = []
    for row in matrix:
        value = 1
        for exponent, coordinate in zip(row, coordinates):
            value = residue(value * integer_power(coordinate, residue(exponent, p - 1)), p)
        values.append(value)
    return tuple(values)


def check_monomial_residues():
    count = 0
    row_change = ((1, 1), (0, 1))
    row_inverse = ((1, -1), (0, 1))
    column_change = ((1, 0), (-1, 1))
    column_inverse = ((1, 0), (1, 1))
    for p in (2, 3, 5, 7, 11):
        for factor in (1, 2, p, p * p):
            diagonal = ((factor, 0), (0, 2 * factor))
            matrix = matrix_multiply(matrix_multiply(row_inverse, diagonal), column_inverse)
            assert matrix_multiply(matrix_multiply(row_change, matrix), column_change) == diagonal
            for a in range(1, p):
                for b in range(1, p):
                    point = (a, b)
                    before = monomial_map(matrix, point, p)
                    transformed = monomial_map(diagonal, monomial_map(column_inverse, point, p), p)
                    assert monomial_map(row_change, before, p) == transformed
                    assert monomial_map(row_inverse, transformed, p) == before
                    count += 1
    return count


def check_fine_jacobian():
    count = 0
    for p in (2, 3, 5, 7, 11):
        for i in range(1, 2 * p):
            for j in range(1, 2 * p):
                first = {(i, j): 1, (0, 0): p - 1}
                second = {(j, i): 1, (0, 1): p - 1}
                assert residue(sum(first.values()), p) == residue(sum(second.values()), p) == 0
                jacobian = [[residue(sum(key[coordinate] * value for key, value in row.items()), p) for coordinate in range(2)] for row in (first, second)]
                determinant = jacobian[0][0] * jacobian[1][1] - jacobian[0][1] * jacobian[1][0]
                assert residue(determinant, p) == residue(i * (i - 1) - j * j, p)
                count += 1
    return count


def check_close_peel_obstruction():
    count = 0
    for p in (2, 3, 5, 7):
        for e in range(1, 4):
            q = integer_power(p, e)
            for r in range(1, q):
                if residue(r, p) == 0:
                    continue
                assert (q - 1) * (q + r + 1) - q * (q + r - 1) == q - r - 1 >= 0
                for exclusions in (1, 10, 100):
                    m = q * (q + r + 1) * (exclusions + 1)
                    first = divmod(m, q + r + 1)[0] + 1
                    last = divmod(m, q)[0] - 1
                    assert last - first + 1 > exclusions
                    for theta in (first, last):
                        assert q * theta < m < (q + r + 1) * theta
                        assert (q - 1) * (q + r + 1) * theta >= q * (q + r - 1) * theta
                        count += 1
                for degree in range(15):
                    assert degree * q != 1
                    count += 1
    return count


def check_coarse_reduction():
    count = 0
    for p in (2, 3, 5, 7, 11):
        for left in range(-3, 4):
            for right in range(-3, 4):
                for fine_value in range(-4, 5):
                    coordinates = [(left + r * right, fine_value - r) for r in range(p)]
                    terms = [(p * coarse, p * fine + r) for r, (coarse, fine) in enumerate(coordinates)]
                    assert len(set(terms)) == p
                    assert (min(terms)[0] >= 0) == all(coordinate[0] >= 0 for coordinate in coordinates)
                    if min(terms)[0] == 0:
                        surviving = [(0, p * fine + r) for r, (coarse, fine) in enumerate(coordinates) if coarse == 0]
                        assert min(surviving) == min(terms)
                    count += 1
    return count


print("Principal unit lifting and wild obstruction", check_principal_units())
print("Frobenius support and strict coefficient margins", check_mixed_support())
print("One-step truncated polynomial peeling", check_one_step_peeling())
print("Sharp endpoint of the peeling bound", check_peeling_endpoint())
print("Monomial changes of residue coordinates", check_monomial_residues())
print("Fine initial Jacobian identities", check_fine_jacobian())
print("Close-peel counterexample inequalities", check_close_peel_obstruction())
print("Coarsening and value independence", check_coarse_reduction())
