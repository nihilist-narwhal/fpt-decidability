"""Exact Laurent-polynomial tests for low mixed terms and annulus charts."""


def residue(integer, modulus):
    return divmod(integer, modulus)[1]


def add(left, right, p):
    result = left.copy()
    for exponent, coefficient in right.items():
        result[exponent] = residue(result.get(exponent, 0) + coefficient, p)
        if not result[exponent]:
            del result[exponent]
    return result


def multiply(left, right, p):
    result = {}
    for first_exponent, first_coefficient in left.items():
        for second_exponent, second_coefficient in right.items():
            exponent = first_exponent + second_exponent
            result[exponent] = residue(
                result.get(exponent, 0) + first_coefficient * second_coefficient, p
            )
    return {exponent: coefficient for exponent, coefficient in result.items() if coefficient}


def power(series, exponent, p):
    result = {0: 1}
    while exponent:
        result = multiply(result, series, p)
        exponent -= 1
    return result


def frobenius(series, q):
    return {q * exponent: coefficient for exponent, coefficient in series.items()}


def split(series, q):
    root = {}
    remainder = {}
    for exponent, coefficient in series.items():
        quotient, slot = divmod(exponent, q)
        if slot:
            remainder[exponent] = coefficient
        else:
            root[quotient] = coefficient
    return root, remainder


def sample_window(p, offsets):
    count = 1
    remaining = len(offsets)
    while remaining:
        count *= p
        remaining -= 1
    for code in range(count):
        series = {}
        for exponent in offsets:
            code, coefficient = divmod(code, p)
            if coefficient:
                series[exponent] = coefficient
        yield series


def evaluate_factor(x, p, selector):
    if selector == 0:
        return {-2: 1, 2: 1}
    if selector == 1:
        return add(x, {0: p - 1}, p)
    return add(multiply(x, x, p), {-1: 1, 1: 1}, p)


def check_obstruction(p, q):
    checks = 0
    close_replacements = 0
    exact_cases = 0
    offsets = (-q, -q + 1, 0, 1)
    constant = frobenius({0: 1, 2: p - 1}, q)
    for x in sample_window(p, offsets):
        x_root, x_remainder = split(x, q)
        projected_x = frobenius(x_root, q)
        for j in range(1, p + 3):
            if not residue(j, p):
                continue
            x_power = power(x, j, p)
            for selector in range(3):
                factor = evaluate_factor(x, p, selector)
                b = add(constant, multiply(x_power, frobenius(factor, q), p), p)
                b_root, b_remainder = split(b, q)
                assert add(frobenius(b_root, q), b_remainder, p) == b
                if not x_remainder or not factor:
                    assert not b_remainder
                    exact_cases += 1
                else:
                    obstruction = min(x_remainder)
                    predicted = q * min(factor) + (j - 1) * min(x) + obstruction
                    assert min(b_remainder) == predicted
                    if obstruction > min(x):
                        assert min(projected_x) == min(x)
                        assert projected_x[min(x)] == x[min(x)]
                        close_replacements += 1
                projected_root = add(
                    {0: 1, 2: p - 1},
                    multiply(power(x_root, j, p), evaluate_factor(projected_x, p, selector), p),
                    p,
                )
                projected_b = add(
                    constant,
                    multiply(
                        power(projected_x, j, p),
                        frobenius(evaluate_factor(projected_x, p, selector), q),
                        p,
                    ),
                    p,
                )
                assert frobenius(projected_root, q) == projected_b
                checks += 1
    assert close_replacements and exact_cases
    return checks, close_replacements, exact_cases


def check_mixed_constant(p, q):
    cancellation = 0
    unequal_depths = 0
    for x in sample_window(p, (0, 1, 2)):
        factor = evaluate_factor(x, p, 2)
        monomial = multiply(power(x, p + 1, p), frobenius(factor, q), p)
        obstruction = split(monomial, q)[1]
        if not obstruction:
            continue
        depth = min(obstruction)
        leading = obstruction[depth]
        constants = (
            ({depth - q: 1}, depth - q),
            ({depth + q: 1}, depth),
            ({depth: p - leading}, None),
        )
        for constant, expected in constants:
            remainder = split(add(constant, monomial, p), q)[1]
            if expected is None:
                assert not remainder or min(remainder) > depth
                cancellation += 1
            else:
                assert min(remainder) == expected
                unequal_depths += 1
    assert cancellation and unequal_depths
    return cancellation, unequal_depths


def check_exponent_height(p, q):
    checks = 0
    constant = frobenius({0: 1}, q)
    for x in sample_window(p, (-q, -q + 1, 0)):
        small_power = power(x, p + 1, p)
        for height in (1, p, p * p, p * p * p):
            monomial = multiply(frobenius(small_power, height), {-q: 1}, p)
            output_obstruction = split(add(constant, monomial, p), q)[1]
            if height >= q:
                assert not output_obstruction
            else:
                lower_q, remainder = divmod(q, height)
                assert not remainder
                input_obstruction = split(x, lower_q)[1]
                if input_obstruction:
                    expected = -q + height * (p * min(x) + min(input_obstruction))
                    assert min(output_obstruction) == expected
                else:
                    assert not output_obstruction
            checks += 1
    return checks


def check_peeling(p):
    q = p * p
    x = {q: 1}
    factor = {1: 1}
    b = multiply(power(x, p + 1, p), frobenius(factor, p), p)
    p_obstruction = split(b, p)[1]
    q_obstruction = split(b, q)[1]
    assert not p_obstruction
    assert min(q_obstruction) == q * (p + 1) + p


def check_annulus_chart(p):
    charts = 0
    evaluations = 0
    targets = 0
    interior_hits = 0
    capped_hits = 0
    for precision in (2, 3, 4):
        for degree in range(2, 7):
            if not residue(degree, p):
                continue
            power_samples = [
                (value, power(value, degree, p))
                for value in sample_window(p, tuple(range(precision)))
            ]
            for lower in (-2, 1):
                for offset in (1, degree):
                    scale_depth = lower + offset
                    for cap_depth in (degree - 1, degree * (precision - 1) + 1):
                        assert cap_depth < degree * precision
                        assert residue(cap_depth, degree)
                        beta = scale_depth + cap_depth
                        for leading in sorted({1, p - 1}):
                            c = {scale_depth: leading, scale_depth + 1: 1}
                            a_leading = p - leading
                            a = {cap_depth: a_leading, cap_depth + 2: 1}
                            attained = set()
                            for value, value_power in power_samples:
                                output = multiply(c, add(value_power, a, p), p)
                                actual_depth = min(output)
                                actual_residue = output[actual_depth]
                                if value and degree * min(value) < cap_depth:
                                    order = min(value)
                                    assert actual_depth == scale_depth + degree * order
                                    expected_residue = residue(leading * pow(value[order], degree, p), p)
                                    interior_hits += 1
                                else:
                                    assert actual_depth == beta
                                    expected_residue = residue(leading * a_leading, p)
                                    capped_hits += 1
                                assert actual_residue == expected_residue
                                attained.add((actual_depth, actual_residue))
                                evaluations += 1
                            interior_residues = {
                                residue(leading * pow(unit, degree, p), p)
                                for unit in range(1, p)
                            }
                            for target_depth in range(lower + 1, beta + 1):
                                target_slot = divmod(target_depth - scale_depth, degree)[1]
                                for target_residue in range(1, p):
                                    if target_depth == beta:
                                        expected = target_residue == residue(leading * a_leading, p)
                                    else:
                                        expected = (
                                            target_depth >= scale_depth
                                            and target_slot == 0
                                            and target_residue in interior_residues
                                        )
                                    assert ((target_depth, target_residue) in attained) == expected
                                    targets += 1
                            charts += 1
    assert interior_hits and capped_hits
    return charts, evaluations, targets, interior_hits, capped_hits


if __name__ == "__main__":
    for prime in (2, 3, 5):
        for height in (prime, prime * prime, prime * prime * prime):
            tested, close, exact = check_obstruction(prime, height)
            cancelled, unequal = check_mixed_constant(prime, height)
            refined = check_exponent_height(prime, height)
            print(
                f"p={prime} Q={height} obstruction cases={tested} "
                f"annulus-preserving projections={close} zero-obstruction cases={exact} "
                f"mixed cancellations={cancelled} unequal mixed depths={unequal} "
                f"exponent-height checks={refined}"
            )
        check_peeling(prime)
        charts, evaluations, targets, interior_hits, capped_hits = check_annulus_chart(prime)
        print(
            f"p={prime} annulus charts={charts} truncated inputs={evaluations} "
            f"valuation and residue targets={targets} interior inputs={interior_hits} "
            f"capped inputs={capped_hits}"
        )
    print("First-slot peeling verified separately from full higher Frobenius cancellation.")
