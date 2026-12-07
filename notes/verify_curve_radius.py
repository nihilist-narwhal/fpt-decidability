"""Exact Euler, radius and truncation checks on smooth plane curve branches."""


def residue(value, p):
    return divmod(value, p)[1]


def ceil(value, denominator):
    return -divmod(-value, denominator)[0]


def add(left, right, p, scale=1):
    result = left.copy()
    for degree, coefficient in right.items():
        result[degree] = residue(result.get(degree, 0) + scale * coefficient, p)
    return {degree: coefficient for degree, coefficient in result.items() if coefficient}


def multiply(left, right, p, cap):
    result = {}
    for i, a in left.items():
        for j, b in right.items():
            if i + j < cap:
                result[i + j] = residue(result.get(i + j, 0) + a * b, p)
    return {degree: coefficient for degree, coefficient in result.items() if coefficient}


def power(value, exponent, p, cap):
    result = {0: 1}
    while exponent:
        if exponent & 1:
            result = multiply(result, value, p, cap)
        value = multiply(value, value, p, cap)
        exponent >>= 1
    return result


def frobenius(value, p, cap):
    return {p * degree: coefficient for degree, coefficient in value.items() if p * degree < cap}


def choose(top, bottom):
    result = 1
    step = 1
    while step <= bottom:
        result = divmod(result * (top - step + 1), step)[0]
        step += 1
    return result


def hasse(series, index, p):
    return {
        degree - index: residue(coefficient * choose(degree, index), p)
        for degree, coefficient in series.items()
        if degree >= index and residue(coefficient * choose(degree, index), p)
    }


def translate_at_monomial(series, index, radius, p):
    return {
        (degree - index) * radius: residue(coefficient * choose(degree, index), p)
        for degree, coefficient in series.items()
        if degree >= index and residue(coefficient * choose(degree, index), p)
    }


def evaluate(series, argument, p, cap):
    result = {}
    for degree, coefficient in series.items():
        if degree * min(argument, default=cap) < cap:
            result = add(result, power(argument, degree, p, cap), p, coefficient)
    return result


def low(series, cap):
    return {degree: coefficient for degree, coefficient in series.items() if degree < cap}


def order(series, cap):
    return min(series, default=cap)


def shift(series, offset, cap):
    return {degree + offset: coefficient for degree, coefficient in series.items() if degree + offset < cap}


def build_branch(p, cap):
    # X^p-X = Y^(p+1)-1, with U=Y-1 and X=0 above U=0.
    y = {0: 1, 1: 1}
    right = add(power(y, p + 1, p, cap), {0: 1}, p, -1)
    term = right
    x = {}
    while term:
        x = add(x, term, p, -1)
        term = frobenius(term, p, cap)
    assert add(frobenius(x, p, cap), x, p, -1) == right

    factor = add({0: 1}, power({1: p - 1}, p - 1, p, cap), p, -1)
    mixed = multiply(frobenius(x, p, cap), factor, p, cap)
    derivative = hasse(mixed, 1, p)
    computed = {}
    for j in range(1, p):
        multiplier = pow(j, p - 2, p)
        if not j & 1:
            multiplier = -multiplier
        term = multiply(power(y, j, p, cap), hasse(derivative, j - 1, p), p, cap)
        computed = add(computed, term, p, multiplier)
    assert low(computed, cap - p) == low(mixed, cap - p)
    # Norms down to Y use the p conjugates X+i. Their product is right.
    norm_s = multiply(frobenius(right, p, cap), frobenius(factor, p, cap), p, cap)
    norm_derivative = multiply(
        frobenius(right, p, cap), frobenius(hasse(factor, 1, p), p, cap), p, cap
    )
    return x, mixed, derivative, norm_s, norm_derivative


def check_radius(p):
    hensel_cases = 0
    truncations = 0
    coefficients = 0
    pins = 0
    norm_pins = 0
    for radius in (1, 2, 3):
        for shift_order in (p, 2 * p):
            lam = shift_order + p * radius
            for gap in (1, p * radius, 2 * p * radius - 1, 2 * p * radius, 2 * p * radius + 1):
                target_order = lam + gap
                precision = target_order + 5
                cap = max(precision + p + 1, p * p + 1)
                x, mixed, derivative, norm_s, norm_derivative = build_branch(p, cap)
                point = {radius: 1}
                target = evaluate(mixed, point, p, precision)
                assert shift_order + min(target) == lam
                derivative_order = shift_order + min(evaluate(derivative, point, p, cap * radius))
                assert derivative_order == lam + (p - 2) * radius
                assert derivative_order == shift_order + min(degree * radius for degree in derivative)
                assert lam == shift_order + min(degree * radius for degree in mixed)
                pins += 2
                for norm, factor_order in ((norm_s, lam), (norm_derivative, derivative_order)):
                    norm_order = order(evaluate(norm, point, p, cap * radius), cap * radius)
                    assert norm_order == min(degree * radius for degree in norm)
                    assert p * shift_order + norm_order == p * factor_order - p * (p - 1) * radius
                    norm_pins += 1

                if 2 * p * radius <= gap:
                    for index in range(2, cap):
                        translated = translate_at_monomial(mixed, index, radius, p)
                        if not translated:
                            continue
                        coefficient_order = shift_order + min(translated)
                        assert coefficient_order + index * radius >= lam
                        assert (index - 1) * target_order - index * derivative_order + coefficient_order > 0
                        coefficients += 1
                    target = add(shift(target, shift_order, precision), {target_order: 1}, p)
                    candidate = point.copy()
                    derivative_leading = evaluate(derivative, point, p, precision)[derivative_order - shift_order]
                    for digit in range(target_order, precision):
                        value = shift(evaluate(mixed, candidate, p, precision), shift_order, precision)
                        discrepancy = residue(target.get(digit, 0) - value.get(digit, 0), p)
                        if discrepancy:
                            correction = residue(discrepancy * pow(derivative_leading, p - 2, p), p)
                            candidate = add(candidate, {digit - derivative_order: correction}, p)
                        value = shift(evaluate(mixed, candidate, p, precision), shift_order, precision)
                        assert low(value, digit + 1) == low(target, digit + 1)
                    hensel_cases += 1
                else:
                    # The lowest unweighted Taylor order is attained by degree p
                    # for mixed and degree one for x. All coefficients are scalar
                    # multiples of the indicated t-power.
                    slot_orders = [
                        (r, ceil(lam - r, p) - radius) for r in range(1, p)
                    ]
                    assert shift_order + p * radius >= lam
                    for slot, base_order in slot_orders:
                        assert slot + p * (base_order + radius) >= lam
                    beta = max(
                        1, ceil(target_order - shift_order, 3 * p),
                        *(ceil(target_order - r - p * base_order, p * (1 + 2 * p))
                          for r, base_order in slot_orders)
                    )
                    assert beta <= radius
                    for sample in ({beta: 1}, {beta: p - 1, beta + 1: 1}, point):
                        whole = evaluate(mixed, sample, p, precision)
                        truncated = evaluate(low(mixed, 3 * p), sample, p, precision)
                        assert order(shift(add(whole, truncated, p, -1), shift_order, precision), precision) >= target_order
                        for r, base_order in slot_orders:
                            whole = evaluate(x, sample, p, precision)
                            truncated = evaluate(low(x, 1 + 2 * p), sample, p, precision)
                            missing = shift(frobenius(add(whole, truncated, p, -1), p, precision), r + p * base_order, precision)
                            assert order(missing, precision) >= target_order
                            truncations += 1
                        truncations += 1
    return pins, norm_pins, hensel_cases, coefficients, truncations


def verify_variable_lift(mixed, slope, point, p, cutoff, mixed_order, slope_order, witness_order, d):
    precision = cutoff + 5

    def evaluate_row(argument):
        shape = shift(evaluate(mixed, argument, p, precision), mixed_order, precision)
        linear = shift(evaluate(slope, argument, p, precision), slope_order + witness_order, precision)
        return add(shape, linear, p)

    target = add(evaluate_row(point), {cutoff: 1}, p)
    derivative = add(
        shift(evaluate(hasse(mixed, 1, p), point, p, precision), mixed_order, precision),
        shift(evaluate(hasse(slope, 1, p), point, p, precision), slope_order + witness_order, precision),
        p,
    )
    assert order(derivative, precision) == d
    pivot = pow(derivative[d], p - 2, p)
    corrected = point.copy()
    for digit in range(cutoff, precision):
        error = residue(target.get(digit, 0) - evaluate_row(corrected).get(digit, 0), p)
        if error:
            corrected = add(corrected, {digit - d: residue(error * pivot, p)}, p)
        assert low(evaluate_row(corrected), digit + 1) == low(target, digit + 1)


def verify_variable_tail(x, mixed, slope, p, cutoff, radius, mixed_order, slope_order, exponent, lam):
    slope_degree = exponent + 2 * p
    mixed_degree = 3 * p
    slot_degree = 1 + 2 * p
    mixed_truncated = low(mixed, mixed_degree)
    slope_truncated = low(slope, slope_degree)
    x_truncated = low(x, slot_degree)
    slots = [(r, ceil(lam - r, p) - radius) for r in range(1, p)]
    bounds = [1, ceil(cutoff - mixed_order, mixed_degree), ceil((p - 1) * cutoff - p * slope_order, p * slope_degree)]
    for r, depth in slots:
        bounds.append(ceil(cutoff - r - p * depth, p * slot_degree))
        for power in x_truncated:
            bounds.append(ceil(p * cutoff - p * slope_order - r - p * depth, p * (slope_degree + power)))
    for power in mixed_truncated:
        bounds.append(ceil(p * cutoff - p * slope_order - mixed_order, p * slope_degree + power))
    beta = max(bounds)
    assert beta <= radius
    lambda_beta = min(
        cutoff, mixed_order + min(mixed_truncated) * beta,
        *(r + p * (depth + min(x_truncated) * beta) for r, depth in slots)
    )
    error_depth = slope_order + slope_degree * beta
    assert p * error_depth + lambda_beta >= p * cutoff

    witnesses = 0
    effective_tails = 0
    for sample in ({beta: 1}, {beta: p - 1, beta + 1: 1}, {radius: 1}):
        source = shift(evaluate(mixed, sample, p, cutoff), mixed_order, cutoff)
        source_truncated = shift(evaluate(mixed_truncated, sample, p, cutoff), mixed_order, cutoff)
        for r, depth in slots:
            x_sample = frobenius(evaluate(x, sample, p, cutoff), p, cutoff)
            x_low_sample = frobenius(evaluate(x_truncated, sample, p, cutoff), p, cutoff)
            source = add(source, shift(x_sample, r + p * depth, cutoff), p)
            source_truncated = add(source_truncated, shift(x_low_sample, r + p * depth, cutoff), p)
        assert source == source_truncated
        assert order(source, cutoff) >= lambda_beta
        actual_slope = shift(evaluate(slope, sample, p, cutoff), slope_order, cutoff)
        low_slope = shift(evaluate(slope_truncated, sample, p, cutoff), slope_order, cutoff)
        difference = add(actual_slope, low_slope, p, -1)
        assert order(difference, cutoff) >= min(error_depth, cutoff)
        if difference:
            effective_tails += 1
        for witness_order in range(ceil(cutoff, p) + 2):
            witness = {witness_order: 1}
            actual_row = add(add(frobenius(witness, p, cutoff), multiply(actual_slope, witness, p, cutoff), p, -1), source, p, -1)
            low_row = add(add(frobenius(witness, p, cutoff), multiply(low_slope, witness, p, cutoff), p, -1), source_truncated, p, -1)
            if p * witness_order < lambda_beta:
                assert order(actual_row, cutoff) == order(low_row, cutoff) == p * witness_order
            else:
                assert actual_row == low_row
            assert bool(actual_row) == bool(low_row)
            witnesses += 1
    return witnesses, effective_tails


def check_variable_slope(p):
    lifts = 0
    witnesses = 0
    effective_tails = 0
    for radius in (1, 2, 3, 4):
        for mixed_order in (p, 20 * p):
            lam = mixed_order + p * radius
            for gap in (1, 2 * p * radius - 1, 2 * p * radius, 2 * p * radius + 1):
                cutoff = lam + gap
                cap = max(cutoff + p + 6, p * p + 1)
                x, mixed, _, _, _ = build_branch(p, cap)
                slope_order = ceil((p - 1) * cutoff, p)
                for exponent in (0, 1, 2):
                    # Slope numerator t^s U^e; denominator 1-U^(2p) is a unit.
                    slope = {degree: 1 for degree in range(exponent, cap, 2 * p)}
                    if 2 * p * radius <= gap:
                        witness_order = ceil(lam, p)
                        derivative_order = lam + (p - 2) * radius
                        assert slope_order + witness_order - radius > derivative_order
                        assert slope_order + witness_order >= lam
                        verify_variable_lift(mixed, slope, {radius: 1}, p, cutoff, mixed_order,
                                             slope_order, witness_order, derivative_order)
                        lifts += 1
                    else:
                        checks, nonzero_tails = verify_variable_tail(
                            x, mixed, slope, p, cutoff, radius, mixed_order, slope_order, exponent, lam
                        )
                        witnesses += checks
                        effective_tails += nonzero_tails
    assert lifts and witnesses and effective_tails
    return lifts, witnesses, effective_tails


if __name__ == "__main__":
    for prime in (2, 3, 5, 7):
        pin_checks, norm_checks, lifts, hasse_checks, tail_checks = check_radius(prime)
        print(
            f"p={prime} branch_pins={pin_checks} norm_pins={norm_checks} five_digit_lifts={lifts} "
            f"Newton_Hasse_checks={hasse_checks} tail_checks={tail_checks}"
        )

        variable_lifts, comparisons, effective = check_variable_slope(prime)
        print(
            f"p={prime} variable_slope_lifts={variable_lifts} variable_tail_comparisons={comparisons} "
            f"nonzero_slope_tails={effective}"
        )
