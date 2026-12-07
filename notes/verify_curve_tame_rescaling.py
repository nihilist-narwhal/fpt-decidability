"""Exact finite tests for the low-slope tame monomial and its exceptions."""


def mod(value, prime):
    return divmod(value, prime)[1]


def ceil(value, denominator):
    return -divmod(-value, denominator)[0]


def add(left, right, prime, scale=1):
    result = left.copy()
    for degree, coefficient in right.items():
        result[degree] = mod(result.get(degree, 0) + scale * coefficient, prime)
    return {degree: coefficient for degree, coefficient in result.items() if coefficient}


def multiply(left, right, prime, cutoff):
    result = {}
    for first, a in left.items():
        for second, b in right.items():
            degree = first + second
            if degree < cutoff:
                result[degree] = mod(result.get(degree, 0) + a * b, prime)
    return {degree: coefficient for degree, coefficient in result.items() if coefficient}


def power(base, exponent, prime, cutoff):
    result = {0: 1}
    while exponent:
        if exponent & 1:
            result = multiply(result, base, prime, cutoff)
        base = multiply(base, base, prime, cutoff)
        exponent >>= 1
    return result


def truncate(series, cutoff):
    return {degree: coefficient for degree, coefficient in series.items() if degree < cutoff}


def shift(series, depth, cutoff):
    return {degree + depth: coefficient for degree, coefficient in series.items()
            if degree + depth < cutoff}


def order(series, infinity):
    return min(series, default=infinity)


def expression(w, slope, exponent, prime, cutoff):
    return add(power(w, prime, prime, cutoff),
               multiply(slope, power(w, exponent, prime, cutoff), prime, cutoff), prime, -1)


def verify_higher_bounds(prime, exponent, slope_order, theta, derivative_order, cutoff):
    checks = 0
    for index in range(2, max(exponent, prime) + 1):
        if index <= exponent:
            nonprincipal = slope_order + (exponent - index) * theta
            assert (index - 1) * cutoff - index * derivative_order + nonprincipal > 0
            checks += 1
        if index == prime:
            assert (prime - 1) * cutoff - prime * derivative_order > 0
            checks += 1
    return checks


def lift_digits(witness, slope, exponent, prime, cutoff, precision, target, derivative_order):
    derivative = multiply(slope, power(witness, exponent - 1, prime, precision), prime, precision)
    derivative = add({}, derivative, prime, -exponent)
    assert order(derivative, precision) == derivative_order
    inverse_derivative = pow(derivative[derivative_order], prime - 2, prime)
    lifted = witness.copy()
    for digit in range(cutoff, precision):
        residual = add(target, expression(lifted, slope, exponent, prime, precision), prime, -1)
        correction = mod(residual.get(digit, 0) * inverse_derivative, prime)
        if correction:
            lifted = add(lifted, {digit - derivative_order: correction}, prime)
        assert truncate(expression(lifted, slope, exponent, prime, precision), digit + 1) == truncate(target, digit + 1)


def check_tame(prime):
    lifts = 0
    zero_transfers = 0
    normalized = 0
    inequalities = 0
    equalities = 0
    exponents = (3, 5) if prime == 2 else (2, prime + 1)
    for cutoff in (1, 2, 3, 5, 8, 12, 17):
        precision = cutoff + 4
        d_zero = ceil((prime - 1) * cutoff, prime)
        for exponent in exponents:
            assert mod(exponent, prime)
            for slope_order in range(9):
                slope = {slope_order: 1, slope_order + 1: 1}
                for theta in range(6):
                    witness = {theta: 1, theta + 1: 1}
                    derivative_order = slope_order + (exponent - 1) * theta
                    target = add(expression(witness, slope, exponent, prime, precision), {cutoff: 1}, prime)
                    if derivative_order + theta < cutoff and prime * derivative_order < (prime - 1) * cutoff:
                        inequalities += verify_higher_bounds(
                            prime, exponent, slope_order, theta, derivative_order, cutoff
                        )
                        lift_digits(witness, slope, exponent, prime, cutoff, precision, target, derivative_order)
                        lifts += 1
                    elif prime * theta >= cutoff:
                        assert derivative_order + theta >= cutoff
                        assert order(target, precision) >= cutoff
                        zero_transfers += 1
                    else:
                        assert derivative_order >= d_zero
                        h = max(0, ceil(d_zero - slope_order, exponent - 1))
                        assert h <= theta
                        reduced = cutoff - prime * h
                        shifted_slope = shift(slope, (exponent - prime) * h, reduced)
                        assert order(shifted_slope, reduced) >= ceil((prime - 1) * reduced, prime)
                        assert order(target, precision) >= prime * h
                        shifted_target = shift(target, -prime * h, reduced)
                        shifted_witness = shift(witness, -h, reduced)
                        assert expression(shifted_witness, shifted_slope, exponent, prime, reduced) == shifted_target
                        normalized += 1
                        if prime * derivative_order == (prime - 1) * cutoff:
                            equalities += 1
    return lifts, zero_transfers, normalized, inequalities, equalities


def positive_digits(width, prime):
    result = [{}]
    for degree in range(1, width + 1):
        result = [add(candidate, {degree: digit}, prime) for candidate in result for digit in range(prime)]
    return result


def check_boundary(prime):
    equalities = 0
    for h in (1, 2, 3):
        target_order = prime * h
        cutoff = target_order + 1
        d = (prime - 1) * h
        slope = {d: 1}
        target = {0: 1, d: prime - 1, target_order: 1}
        assert prime * d == (prime - 1) * target_order
        for offset in positive_digits(h, prime):
            argument = add({0: 1}, offset, prime)
            assert expression(argument, slope, prime + 1, prime, cutoff) != target
            equalities += 1

    target_order = prime + 1
    cutoff = target_order + 1
    target = {0: 1, target_order: 1}
    assert prime < (prime - 1) * target_order
    cancellations = 0
    for offset in positive_digits(2, prime):
        argument = add({0: 1}, offset, prime)
        result = expression(argument, {1: 1}, prime + 1, prime, cutoff)
        result = add(result, shift(argument, 1, cutoff), prime)
        assert result != target
        cancellations += 1
    return equalities, cancellations


if __name__ == "__main__":
    for p in (2, 3, 5, 7):
        lifts, zeros, normalized, hasse, equalities = check_tame(p)
        equality_failures, cancellation_failures = check_boundary(p)
        print(
            f"p={p} four_digit_lifts={lifts} zero_branches={zeros} normalized_rows={normalized} "
            f"Newton_bounds={hasse} normalized_equalities={equalities} "
            f"hostile_equalities={equality_failures} hostile_cancellations={cancellation_failures}"
        )
