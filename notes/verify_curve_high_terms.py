"""Exact checks for high-degree terms on the shrinking curve charts."""


def residue(value, prime):
    return divmod(value, prime)[1]


def ceil(value, denominator):
    return -divmod(-value, denominator)[0]


def add(left, right, prime, scale=1):
    result = left.copy()
    for degree, coefficient in right.items():
        result[degree] = residue(result.get(degree, 0) + scale * coefficient, prime)
    return {degree: coefficient for degree, coefficient in result.items() if coefficient}


def multiply(left, right, prime, cutoff):
    result = {}
    for i, a in left.items():
        for j, b in right.items():
            if i + j < cutoff:
                result[i + j] = residue(result.get(i + j, 0) + a * b, prime)
    return {degree: coefficient for degree, coefficient in result.items() if coefficient}


def power(value, exponent, prime, cutoff):
    result = {0: 1}
    while exponent:
        if exponent & 1:
            result = multiply(result, value, prime, cutoff)
        value = multiply(value, value, prime, cutoff)
        exponent >>= 1
    return result


def binomial(top, bottom):
    coefficient = 1
    index = 1
    while index <= bottom:
        coefficient = divmod(coefficient * (top - index + 1), index)[0]
        index += 1
    return coefficient


def order(value, cutoff):
    return min(value, default=cutoff)


def invert(unit, prime, cutoff):
    constant = unit[0]
    reciprocal = pow(constant, prime - 2, prime)
    normalized_tail = add({}, unit, prime, -reciprocal)
    normalized_tail = add(normalized_tail, {0: 1}, prime)
    term = {0: reciprocal}
    result = {}
    while term:
        result = add(result, term, prime)
        term = multiply(term, normalized_tail, prime, cutoff)
    assert multiply(unit, result, prime, cutoff) == {0: 1}
    return result


def translated_coefficients(coefficients, center, prime, cutoff):
    result = []
    for degree in range(len(coefficients)):
        coefficient = {}
        for original_degree in range(degree, len(coefficients)):
            term = multiply(coefficients[original_degree],
                            power(center, original_degree - degree, prime, cutoff), prime, cutoff)
            coefficient = add(coefficient, term, prime, binomial(original_degree, degree))
        result.append(coefficient)
    return result


def evaluate(coefficients, argument, prime, cutoff):
    result = {}
    for coefficient in reversed(coefficients):
        result = add(multiply(result, argument, prime, cutoff), coefficient, prime)
    return result


def digits(width, prime):
    result = [{}]
    for degree in range(width):
        result = [add(series, {degree: digit}, prime) for series in result for digit in range(prime)]
    return result


def verify_high(prime):
    floor_divisor = 3 if prime == 2 else 2
    translation_checks = 0
    guarded_rows = 0
    normalized_rows = 0
    surviving_power_terms = 0
    for cutoff in (1, 2, 3, 7, 12, 15, 19):
        slope_bound = ceil((prime - 1) * cutoff, prime)
        guard = ceil(cutoff, prime * floor_divisor)
        reduced_cutoff = cutoff - prime * guard
        for center in digits(2, prime):
            original = [{} for _ in range(prime + 4)]
            original[prime] = {0: 1}
            for degree in (1, 2, 3, prime + 1, prime + 3):
                if degree != prime:
                    original[degree] = {slope_bound: 1,
                                        slope_bound + 1: residue(degree, prime)}
            translated = translated_coefficients(original, center, prime, cutoff)
            unit = translated[prime]
            inverse = invert(unit, prime, cutoff)
            linear = multiply(translated[1], inverse, prime, cutoff)
            for digit_series in digits(2, prime):
                shifted = {degree + guard: coefficient for degree, coefficient in digit_series.items()
                           if degree + guard < cutoff}
                full = evaluate(translated, shifted, prime, cutoff)
                assert full == evaluate(original, add(center, shifted, prime), prime, cutoff)
                translation_checks += 1
                core = add(multiply(unit, power(shifted, prime, prime, cutoff), prime, cutoff),
                           multiply(translated[1], shifted, prime, cutoff), prime)
                pure = add(full, translated[0], prime, -1)
                assert core == pure
                if multiply(add(unit, {0: 1}, prime, -1), power(shifted, prime, prime, cutoff), prime, cutoff):
                    surviving_power_terms += 1
                guarded_rows += 1
                if reduced_cutoff <= 0:
                    assert not core
                    continue
                divided = multiply(core, inverse, prime, cutoff)
                assert order(divided, cutoff) >= prime * guard
                scaled = {degree - prime * guard: coefficient for degree, coefficient in divided.items()}
                slope = {degree - (prime - 1) * guard: coefficient for degree, coefficient in linear.items()
                         if degree - (prime - 1) * guard < reduced_cutoff}
                assert order(slope, reduced_cutoff) >= ceil((prime - 1) * reduced_cutoff, prime)
                recomputed = add(power(digit_series, prime, prime, reduced_cutoff),
                                 multiply(slope, digit_series, prime, reduced_cutoff), prime)
                assert scaled == recomputed
                normalized_rows += 1
    return translation_checks, guarded_rows, normalized_rows, surviving_power_terms


def verify_low(prime):
    floor_divisor = 3 if prime == 2 else 2
    newton = 0
    shrinking = 0
    for cutoff in range(1, 97):
        slope_bound = ceil((prime - 1) * cutoff, prime)
        shrink = ceil(cutoff, 12 * prime)
        assert 12 * prime * shrink >= cutoff
        for mixed_order in range(ceil(cutoff, floor_divisor)):
            if floor_divisor * mixed_order >= cutoff:
                continue
            assert 6 * (slope_bound - mixed_order) > cutoff
            for radius in range(1, cutoff + 1):
                if 12 * prime * radius <= cutoff:
                    derivative_order = mixed_order + (prime - 2) * radius
                    assert slope_bound - radius > derivative_order
                    assert cutoff > derivative_order
                    for exponent in range(2, 2 * prime + 4):
                        higher_order = mixed_order - exponent * radius
                        assert (exponent - 1) * cutoff - exponent * derivative_order + higher_order > 0
                        newton += 1
                else:
                    assert shrink <= radius
                    shrinking += 1
    return newton, shrinking


def partial(poly, axis, prime):
    result = {}
    for indices, coefficient in poly.items():
        degree = indices[axis]
        if residue(degree, prime):
            key = (indices[0] - 1, indices[1]) if axis == 0 else (indices[0], indices[1] - 1)
            result[key] = add({}, coefficient, prime, degree)
    return result


def evaluate_plane(poly, x, y, prime, cutoff):
    result = {}
    for (i, j), coefficient in poly.items():
        monomial = multiply(power(x, i, prime, cutoff), power(y, j, prime, cutoff), prime, cutoff)
        result = add(result, multiply(coefficient, monomial, prime, cutoff), prime)
    return {degree: coefficient for degree, coefficient in result.items() if degree < cutoff}


def chart(poly, x_center, y_center, radius, depth, prime, cutoff):
    x_derivative = evaluate_plane(partial(poly, 0, prime), x_center, y_center, prime, cutoff)
    assert order(x_derivative, cutoff) == depth
    normalized_cutoff = cutoff - radius - depth
    slope_unit = {i - depth: c for i, c in x_derivative.items() if i - depth < normalized_cutoff}
    inverse_slope = invert(slope_unit, prime, normalized_cutoff)
    translated = {}
    for (i, j), coefficient in poly.items():
        for x_degree in range(i + 1):
            for y_degree in range(j + 1):
                x_power = power(x_center, i - x_degree, prime, cutoff)
                y_power = power(y_center, j - y_degree, prime, cutoff)
                term = multiply(coefficient, multiply(x_power, y_power, prime, cutoff), prime, cutoff)
                scale = binomial(i, x_degree) * binomial(j, y_degree)
                key = (x_degree, y_degree)
                translated[key] = add(translated.get(key, {}), term, prime, scale)
    result = {}
    for (i, j), coefficient in translated.items():
        shifted = {e + (i + j - 1) * radius - depth: c for e, c in coefficient.items()
                   if e + (i + j - 1) * radius - depth < normalized_cutoff}
        assert order(shifted, normalized_cutoff) >= 0
        if shifted:
            result[i, j] = multiply(shifted, inverse_slope, prime, normalized_cutoff)
    assert result.get((1, 0)) == {0: 1}
    return result, normalized_cutoff


def verify_bad_reduction(prime):
    hensel_centers = 0
    recentered_witnesses = 0
    tight_examples = 0
    for depth in range(1, 6):
        precision = 8 * depth + 12
        approximation = 2 * depth + 1
        radius = depth + 1
        for other_depth in (depth, depth + 1, 2 * depth + 2):
            for shape in (1, 2, 3):
                x = {radius: 1, approximation + shape: 1}
                y = {radius: prime - 1, approximation + shape + 1: 1}
                leading = residue(shape - 1, prime - 1) + 1
                inverse_leading = pow(leading, prime - 2, prime)
                plane = {
                    (2, 0): {0: 1}, (3, 0): {0: 1},
                    (1, 0): {depth: leading}, (0, 1): {other_depth: 1},
                    (1, 1): {other_depth: 1}, (0, prime): {0: 1},
                }
                plane[0, 0] = add({}, evaluate_plane(plane, x, y, prime, precision), prime, -1)
                x_partial = partial(plane, 0, prime)
                y_partial = partial(plane, 1, prime)
                assert order(evaluate_plane(x_partial, x, y, prime, precision), precision) == depth
                assert order(evaluate_plane(y_partial, x, y, prime, precision), precision) == other_depth
                x_center = {i: c for i, c in x.items() if i < approximation}
                y_center = {i: c for i, c in y.items() if i < approximation}
                assert order(evaluate_plane(plane, x_center, y_center, prime, precision), precision) >= approximation
                assert order(evaluate_plane(x_partial, x_center, y_center, prime, precision), precision) == depth
                for digit in range(approximation, precision):
                    error = evaluate_plane(plane, x_center, y_center, prime, digit + 1).get(digit, 0)
                    if error:
                        x_center = add(x_center, {digit - depth: error}, prime, -inverse_leading)
                assert not evaluate_plane(plane, x_center, y_center, prime, precision)
                hensel_centers += 1
                normalized, cutoff = chart(plane, x_center, y_center, radius, depth, prime, precision)
                assert not normalized.get((0, 0))
                assert order(normalized.get((0, 1), {}), cutoff) == other_depth - depth
                for (i, j), coefficient in normalized.items():
                    if i + j >= 2:
                        assert order(coefficient, cutoff) >= 1
                x_diff = add(x, x_center, prime, -1)
                y_diff = add(y, y_center, prime, -1)
                assert order(x_diff, precision) >= radius and order(y_diff, precision) >= radius
                x_new = {i - radius: c for i, c in x_diff.items()}
                y_new = {i - radius: c for i, c in y_diff.items()}
                assert not evaluate_plane(normalized, x_new, y_new, prime, cutoff)
                recentered_witnesses += 1

        tight = {
            (1, 0): {depth: 1}, (0, 1): {depth: 1},
            (1, 1): {0: 1}, (2, 0): {0: 1}, (0, 2): {0: 1},
        }
        for trial_radius in (depth, depth + 1):
            normalized, cutoff = chart(tight, {}, {}, trial_radius, depth, prime, precision)
            other_point = {0: prime - 1}
            normalized_x = partial(normalized, 0, prime)
            assert evaluate_plane(normalized_x, {}, {}, prime, cutoff) == {0: 1}
            if trial_radius == depth:
                assert not evaluate_plane(normalized, {}, other_point, prime, cutoff)
                assert not evaluate_plane(normalized_x, {}, other_point, prime, cutoff)
                tight_examples += 1
            else:
                assert order(evaluate_plane(normalized_x, {}, other_point, prime, cutoff), cutoff) == 0
    return hensel_centers, recentered_witnesses, tight_examples


if __name__ == "__main__":
    for p in (2, 3, 5, 7):
        shifts, rows, normalized, surviving = verify_high(p)
        inequalities, shrinks = verify_low(p)
        print(
            f"p={p} shifts={shifts} high_rows={rows} scaled_rows={normalized} "
            f"surviving_p_coefficients={surviving} Newton_bounds={inequalities} disk_shrinks={shrinks}"
        )

        centers, recentered, tight = verify_bad_reduction(p)
        print(f"p={p} bad_reduction_centers={centers} recentered_witnesses={recentered} tight_radius_failures={tight}")
