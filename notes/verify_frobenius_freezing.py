"""Exact freezing bounds for a Frobenius row with a linear term."""


def add(left, right, p, sign=1):
    result = left.copy()
    for exponent, coefficient in right.items():
        digit = divmod(result.get(exponent, 0) + sign * coefficient, p)[1]
        if digit:
            result[exponent] = digit
        elif exponent in result:
            del result[exponent]
    return result


def multiply(left, right, p):
    result = {}
    for exponent, coefficient in left.items():
        shifted = {exponent + i: coefficient * digit for i, digit in right.items()}
        result = add(result, shifted, p)
    return result


def frobenius(series, p):
    return {p * exponent: digit for exponent, digit in series.items()}


def slot_zero(series, p):
    result = {}
    for exponent, digit in series.items():
        quotient, remainder = divmod(exponent, p)
        if not remainder:
            result[quotient] = digit
    return result


def order(series, bound):
    return min(series, default=bound)


def ceiling(integer, p):
    return -divmod(-integer, p)[0]


def check_finite(p):
    evaluations = 0
    freezes = 0
    failed_freezes = 0
    for alpha in range(1, 11):
        c = {alpha: 1, alpha + 1: p - 1, alpha + 3: 1}
        for cutoff in range(2, 16):
            for initial in range(p * p):
                first, second = divmod(initial, p)
                witness = {i: d for i, d in ((0, first), (1, second), (3, 1)) if d}
                error = {cutoff: 1, cutoff + 1: p - 1}
                target = add(add(frobenius(witness, p), multiply(c, witness, p), p, -1), error, p)
                iterate = {}
                guaranteed = 0
                for stage in range(1, 6):
                    iterate = slot_zero(add(target, multiply(c, iterate, p), p), p)
                    if stage == 1:
                        assert iterate == slot_zero(target, p)
                    guaranteed = min(ceiling(cutoff, p), ceiling(alpha + guaranteed, p))
                    actual = order(add(witness, iterate, p, -1), cutoff)
                    assert actual >= guaranteed
                    frozen = add(frobenius(witness, p), multiply(c, iterate, p), p, -1)
                    frozen = add(frozen, target, p, -1)
                    if alpha + guaranteed >= cutoff:
                        assert order(frozen, cutoff) >= cutoff
                        freezes += 1
                    if alpha + actual < cutoff:
                        assert order(frozen, cutoff) == alpha + actual
                        failed_freezes += 1
                    evaluations += 1
    assert freezes and failed_freezes
    return evaluations, freezes, failed_freezes


def check_boundary_family(p):
    p_power = 1
    checks = 0
    for available_steps in range(1, 13):
        p_power *= p
        alpha = (p - 1) * p_power
        cutoff = p * p_power - 1
        c = {alpha: 1}
        target = {0: 1, alpha: p - 1}
        witness = {0: 1}
        iterate = {}
        expected_depth = 0
        for stage in range(1, available_steps + 1):
            iterate = slot_zero(add(target, multiply(c, iterate, p), p), p)
            expected_depth = divmod(alpha + expected_depth, p)[0]
            actual_depth = order(add(witness, iterate, p, -1), cutoff)
            assert actual_depth == expected_depth
            assert p * alpha - (p - 1) * cutoff == p - 1
            if stage < available_steps:
                assert alpha + actual_depth < cutoff
            else:
                assert alpha + actual_depth == cutoff
            checks += 1
    return checks


def check_bounded_offsets(p):
    precision = 11
    tests = 0
    corrections = 0
    for remainder in range(p - 1):
        for leading in range(1, p):
            slope = {remainder: leading, remainder + 1: 1, remainder + 3: p - 1}
            for lower in range(-4, precision):
                for first in range(p):
                    for second in range(p):
                        error = {
                            exponent: digit
                            for exponent, digit in (
                                (lower, first), (lower + 1, second),
                                (lower + 3, 1), (lower + 7, p - 1)
                            )
                            if digit
                        }
                        offset = {exponent: digit for exponent, digit in error.items() if exponent <= remainder}
                        assert order(offset, precision) >= min(lower, precision)
                        tail = add(offset, error, p, -1)
                        assert order(tail, precision) >= remainder + 1
                        answer = {}
                        for digit in range(remainder + 1, precision):
                            actual = add(frobenius(answer, p), multiply(slope, answer, p), p, -1)
                            residual = add(actual, tail, p, -1)
                            error_digit = residual.get(digit, 0)
                            if error_digit:
                                correction = divmod(error_digit * pow(leading, p - 2, p), p)[1]
                                answer[digit - remainder] = correction
                                corrections += 1
                        actual = add(frobenius(answer, p), multiply(slope, answer, p), p, -1)
                        assert order(add(actual, tail, p, -1), precision) >= precision
                        assert order(answer, precision) >= 1
                        tests += 1
    assert tests and corrections
    return tests, corrections


if __name__ == "__main__":
    for prime in (2, 3, 5):
        cases, freezes, failures = check_finite(prime)
        boundary = check_boundary_family(prime)
        offsets, corrections = check_bounded_offsets(prime)
        print(
            f"p={prime} iteration_checks={cases} guaranteed_freezes={freezes} "
            f"explicit_failed_freezes={failures} boundary_checks={boundary} "
            f"offset_tests={offsets} positive_ball_corrections={corrections}"
        )
