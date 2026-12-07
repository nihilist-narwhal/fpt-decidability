"""Exact searches for the three transfer routes. Run with python3 -u -W error."""


def mod(value, modulus):
    return divmod(value, modulus)[1]


def mul2(left, right):
    result = 0
    while right:
        if right & 1:
            result ^= left
        left <<= 1
        right >>= 1
    return result


def val2(value, cap):
    if not value:
        return cap
    return min((value & -value).bit_length() - 1, cap)


def check_original_truncation():
    checks = 0
    for n in range(1, 5):
        mask = (1 << (2 * n + 1)) - 1
        for x in range(8):
            for y in range(8):
                b = (x << (n + 1)) ^ y ^ (1 << n)
                s = ((y << (n + 1)) ^ (mul2(mul2(y, y), y) << (2 * n + 2))
                     ^ ((mul2(mul2(x, x), x) ^ x) << (2 * n + 1)))
                for z in range(8):
                    full = mul2(z, z) ^ (mul2(x, z) << (2 * n + 2)) ^ (mul2(b, b) << 1) ^ s
                    reduced = mul2(z, z) ^ (mul2(y, y) << 1) ^ (y << (n + 1))
                    assert (full ^ reduced) & mask == 0
                    checks += 1
    return checks


def search_norms():
    # Classify residue quadratics and test each surviving candidate on the box.
    anisotropic = []
    for cross in range(2):
        for constant in range(2):
            if all(z * z ^ (cross * z) ^ constant for z in range(2)):
                anisotropic.append((cross, constant))
    assert anisotropic == [(1, 1)]
    counts = []
    for precision in range(2, 6):
        size = 1 << precision
        roots = 0
        nonsingular_norm_gradients = 0
        for x in range(size):
            for y in range(size):
                h = mul2(x, y) ^ 1
                u = mul2(x ^ y, x ^ y)
                for z in range(size):
                    value = mul2(z, z) ^ (base_norm(x, y) << 1)
                    predicted = min(precision, 2 * val2(z, precision),
                                    1 + 2 * min(val2(h, precision), val2(u, precision)))
                    assert val2(value, precision) == predicted
                    # Retain high terms beyond the box precision as an independent check.
                    exact = value ^ (mul2(h, z) << precision)
                    high_cap = 8 * precision + 1
                    full_min = min(2 * val2(z, high_cap), 1 + 2 * min(val2(h, high_cap), val2(u, high_cap)))
                    assert val2(exact, high_cap) == min(high_cap, full_min)
                    surviving = value ^ (mul2(h, z) << (divmod(precision - 1, 2)[0] + 1))
                    assert val2(surviving, high_cap) == min(high_cap, full_min)
                    if not predicted == precision:
                        continue
                    roots += 1
                    if (mul2(y, u) | mul2(x, u)) & 1:
                        nonsingular_norm_gradients += 1
        assert roots and nonsingular_norm_gradients == 0
        counts.append((precision, size * size * size, roots))
    return counts


def base_norm(x, y):
    h = mul2(x, y) ^ 1
    u = mul2(x ^ y, x ^ y)
    return mul2(h, h) ^ mul2(h, u) ^ mul2(u, u)


def search_boxes():
    checks = 0
    for depth in range(1, 9):
        m = 6 * depth
        cap = 8 * depth + 2
        mask = (1 << cap) - 1
        x = 1 ^ (1 << depth)
        y = 0
        for exponent in range(0, cap, depth):
            y ^= 1 << exponent
        assert mul2(x, y) & mask == 1
        assert val2(base_norm(x, y) << 1, cap) == 8 * depth + 1
        jac = mul2(mul2(x ^ y, x ^ y), x ^ y) << 1
        assert val2(jac, cap) == 1 + 6 * depth
        for alpha in range(1, depth + 1):
            for beta in range(1, depth + 1):
                shift_depth = max(alpha, beta)
                dx = 1 << shift_depth
                mixed = (base_norm(x, y) ^ base_norm(x ^ dx, y)
                         ^ base_norm(x, y ^ dx) ^ base_norm(x ^ dx, y ^ dx)) << 1
                assert val2(mixed, cap) == 1 + 4 * shift_depth <= m
                checks += 1
    return checks


def digits(code, p, length):
    result = []
    for index in range(length):
        code, digit = divmod(code, p)
        result.append((index, digit))
    return {i: c for i, c in result if c}


def add(left, right, p, cap):
    result = left.copy()
    for i, c in right.items():
        if i < cap:
            result[i] = mod(result.get(i, 0) + c, p)
            if not result[i]:
                del result[i]
    return result


def multiply(left, right, p, cap):
    result = {}
    for i, a in left.items():
        for j, b in right.items():
            if i + j < cap:
                result[i + j] = mod(result.get(i + j, 0) + a * b, p)
    return {i: c for i, c in result.items() if c}


def series_power(base, exponent, p, cap):
    result = {0: 1}
    while exponent:
        if exponent & 1:
            result = multiply(result, base, p, cap)
        base = multiply(base, base, p, cap)
        exponent >>= 1
    return result


def check_slices():
    checks = 0
    for p, q in ((2, 4), (2, 8), (3, 9), (5, 5)):
        for degree in range(1, q):
            prime_power = 1
            quotient = degree
            while mod(quotient, p) == 0:
                quotient = divmod(quotient, p)[0]
                prime_power *= p
            for h in (1, 2):
                for window in range(3):
                    cap = q * h + window + 1
                    coefficient = {h * (q - prime_power): 1}
                    for center_code in range(p * p):
                        center = digits(center_code, p, 2)
                        for tail_code in range(1, p * p):
                            reduced_y = add(center, {h: mod(tail_code, p)}, p, cap)
                            deep = {h + window + 1 + i: a for i, a in digits(tail_code, p, 2).items()}
                            y = add(reduced_y, deep, p, cap)
                            lhs = add(series_power(y, q, p, cap),
                                      multiply(coefficient, series_power(y, degree, p, cap), p, cap), p, cap)
                            rhs = add(series_power(reduced_y, q, p, cap),
                                      multiply(coefficient, series_power(reduced_y, degree, p, cap), p, cap), p, cap)
                            assert lhs == rhs
                            checks += 1
    return checks


def singular_faces():
    # Exhaust all nonzero homogeneous binary forms of small degree on the unit torus.
    rows = []
    for p, max_degree in ((2, 7), (3, 5), (5, 4)):
        singular = 0
        non_power = 0
        for degree in range(1, max_degree + 1):
            for code in range(1, pow(p, degree + 1)):
                coefficients = digits(code, p, degree + 1)
                if mod(sum(coefficients.values()), p) or mod(sum(i * c for i, c in coefficients.items()), p):
                    continue
                singular += 1
                if any(mod(i, p) or mod(degree - i, p) for i in coefficients):
                    non_power += 1
        rows.append((p, max_degree, singular, non_power))
    return rows


def xor_series(left, right):
    return left.symmetric_difference(right)


def term_product(left, right, twisted):
    result = set()
    for i, a in left:
        for j, b in right:
            carry = int(twisted and (i & 1) and (j & 1))
            result = xor_series(result, {(i + j, a + b + carry)})
    return result


def split_chart(series):
    return {(i, a - divmod(i, 2)[0]) for i, a in series}


def check_twisted_fourfold():
    checks = 0
    for i in range(-12, 13):
        for j in range(-12, 13):
            left = {(i, -2)}
            right = {(j, 1)}
            assert split_chart(term_product(left, right, True)) == term_product(split_chart(left), split_chart(right), False)
            checks += 1
    f = xor_series(term_product({(1, 0)}, {(3, 0)}, True), term_product({(2, 0)}, {(4, 0)}, True))
    assert split_chart(f) == {(4, -1), (6, -3)}
    z = set()
    tail = f
    for steps in range(1, 13):
        z = xor_series(z, tail)
        tail = term_product(tail, tail, True)
        residual = xor_series(xor_series(term_product(z, z, True), z), f)
        assert residual == tail and min(term[0] for term in residual) == (4 << steps)
        ordinary = split_chart(z)
        assert split_chart(residual) == xor_series(xor_series(term_product(ordinary, ordinary, False), ordinary), split_chart(f))
        checks += 1
    return checks


def choose(n, k):
    answer = 1
    for i in range(1, k + 1):
        answer = divmod(answer * (n + 1 - i), i)[0]
    return answer


def jet(poly, k, x, p):
    return mod(sum(c * choose(d, k) * pow(x, d - k) for d, c in poly.items() if d >= k), p)


def left_kernel(rows, p):
    pivots = {}
    relations = []
    for i, row in enumerate(rows):
        current = row.copy()
        weights = [int(i == j) for j in range(len(rows))]
        for col in range(len(current)):
            pivot = current[col]
            if not pivot:
                continue
            if col not in pivots:
                inv = pow(pivot, p - 2, p)
                pivots[col] = ([mod(v * inv, p) for v in current], [mod(v * inv, p) for v in weights])
                break
            prior, prior_weights = pivots[col]
            current = [mod(v - pivot * b, p) for v, b in zip(current, prior)]
            weights = [mod(v - pivot * b, p) for v, b in zip(weights, prior_weights)]
        else:
            relations.append(weights)
    return relations


def check_variable_jets():
    checks = 0
    for p, e in ((2, 2), (2, 3), (3, 2)):
        q = pow(p, e)
        degree = 2
        cap = 8
        coeffs = [{0: 1, (q - pow(p, i)) * degree: i + 1} for i in range(e)] + [{0: 1}]
        for x in range(p):
            rows = []
            indices = [(k, j) for k in range(q * degree + 1) for j in range(2)]
            for k, j in indices:
                row = []
                for ell in range(degree + 1):
                    for h in range(e + 2):
                        i = h - j
                        order = k - pow(p, i) * ell if 0 <= i <= e else -1
                        row.append(jet(coeffs[i], order, x, p) if order >= 0 else 0)
                rows.append(row)
            relations = left_kernel(rows, p)
            assert relations and len(relations) >= len(indices) - (degree + 1) * (e + 2)
            for sample in range(1, p * p + 1):
                # Build L(B) directly in the monomial basis, with coefficients in the truncated series ring.
                b = [digits(sample + j, p, 3) for j in range(degree + 1)]
                target = {}
                for i, a in enumerate(coeffs):
                    pi = pow(p, i)
                    for d, coefficient in a.items():
                        for ell, c in enumerate(b):
                            idx = d + pi * ell
                            term = multiply({0: coefficient}, series_power(c, pi, p, cap), p, cap)
                            target[idx] = add(target.get(idx, {}), term, p, cap)
                observations = []
                for k, j in indices:
                    derivative = {}
                    for idx, term in target.items():
                        if idx >= k:
                            scalar = mod(choose(idx, k) * pow(x, idx - k), p)
                            derivative = add(derivative, multiply({0: scalar}, term, p, cap), p, cap)
                    observations.append(series_power(derivative, pow(p, j), p, cap))
                for relation in relations:
                    value = {}
                    for scalar, obs in zip(relation, observations):
                        value = add(value, multiply({0: scalar}, obs, p, cap), p, cap)
                    assert not value
                    checks += 1
    return checks


if __name__ == "__main__":
    print("Original audit truncations", check_original_truncation())
    print("Norm search (precision, triples, roots)", search_norms())
    print("Correlated-box mixed differences", search_boxes())
    print("Critical-band polynomial comparisons", check_slices())
    print("Binary forms (p, max degree, singular at (1,1), non-powers)", singular_faces())
    print("Twisted group products and fourfold jet checks", check_twisted_fourfold())
    print("Variable-coefficient jet identities", check_variable_jets())
