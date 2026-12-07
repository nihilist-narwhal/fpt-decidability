"""Check q-splitting and rational slices over truncated prime-field series."""


def residue(value, prime):
    while value < 0:
        value += prime
    while value >= prime:
        value -= prime
    return value


def add(left, right, prime):
    return tuple(residue(a + b, prime) for a, b in zip(left, right))


def subtract(left, right, prime):
    return tuple(residue(a - b, prime) for a, b in zip(left, right))


def multiply(left, right, prime):
    return tuple(
        residue(sum(left[i] * right[j - i] for i in range(j + 1)), prime)
        for j in range(len(left))
    )


def series_power(base, exponent, prime):
    result = monomial(len(base), 0)
    while exponent:
        if exponent & 1:
            result = multiply(result, base, prime)
        exponent >>= 1
        if exponent:
            base = multiply(base, base, prime)
    return result


def valuation(series):
    return next((i for i, digit in enumerate(series) if digit), len(series))


def frobenius(series, power):
    result = [0] * len(series)
    for i in range(len(series)):
        if i * power >= len(series):
            break
        result[i * power] = series[i]
    return tuple(result)


def monomial(precision, degree, coefficient=1):
    return tuple(coefficient if i == degree else 0 for i in range(precision))


def jets(prime, width):
    result = [()]
    while len(result[0]) < width:
        result = [prefix + (digit,) for prefix in result for digit in range(prime)]
    return result


def divide_integral(numerator, denominator, order, precision, prime):
    """Recover the integral quotient through the stated precision."""
    quotient = [0] * len(numerator)
    leading = denominator[order]
    inverse = next(i for i in range(1, prime) if residue(leading * i, prime) == 1)
    for degree in range(precision):
        residual = numerator[degree + order] - sum(
            denominator[degree + order - i] * quotient[i] for i in range(degree)
        )
        quotient[degree] = residue(residual * inverse, prime)
    return tuple(quotient)


def thresholds(bound, q):
    return tuple(len(range(r, bound, q)) for r in range(q))


def additive(value, coefficient, prime):
    return add(frobenius(value, prime), multiply(coefficient, value, prime), prime)


def check_case(prime, q, bound, coefficients, targets, values, counters):
    size = len(coefficients[0])
    zero = (0,) * size
    limits = thresholds(bound, q)
    first_limit = limits[0]
    good = set()
    linear_good = set()
    for value, image in values:
        if all(
            valuation(subtract(multiply(coefficients[r], value, prime), targets[r], prime))
            >= limits[r]
            for r in range(1, q)
        ):
            linear_good.add(value)
            if valuation(subtract(image, targets[0], prime)) >= first_limit:
                good.add(value)

    pivot = max(range(1, q), key=lambda r: limits[r] - valuation(coefficients[r]))
    pivot_order = valuation(coefficients[pivot])
    width = limits[pivot] - pivot_order
    if width <= 0:
        assert bool(linear_good) == all(valuation(targets[r]) >= limits[r] for r in range(1, q))
        counters["inactive"] += 1
        if not linear_good:
            assert not good
            return
        center = zero
        width = 0
    else:
        denominator, numerator = coefficients[pivot], targets[pivot]
        compatible = valuation(numerator) >= pivot_order and all(
            valuation(subtract(
                multiply(coefficients[r], numerator, prime),
                multiply(targets[r], denominator, prime), prime
            )) >= limits[r] + pivot_order
            for r in range(1, q)
        )
        assert bool(linear_good) == compatible
        if not compatible:
            assert not good
            counters["incompatible"] += 1
            return
        center = divide_integral(numerator, denominator, pivot_order, first_limit, prime)
        assert (pivot_order > 0) == (denominator[0] == 0)
        counters["nonunit"] += int(pivot_order > 0)

        numerator_power = frobenius(numerator, prime)
        denominator_predecessor = series_power(denominator, prime - 1, prime)
        cleared = subtract(
            add(numerator_power, multiply(coefficients[0], multiply(
                numerator, denominator_predecessor, prime
            ), prime), prime),
            multiply(targets[0], frobenius(denominator, prime), prime), prime
        )
        assert (valuation(cleared) >= first_limit + prime * pivot_order) == (center in good)
        counters["cleared"] += 1

    assert linear_good == {
        row[0] for row in values if row[0][:width] == center[:width]
    }
    image_cutoff = min(first_limit, prime * width, valuation(coefficients[0]) + width)
    center_residual = subtract(additive(center, coefficients[0], prime), targets[0], prime)
    unrestricted_feasible = any(
        row[1][:first_limit] == targets[0][:first_limit] for row in values
    )
    assert bool(good) == (unrestricted_feasible and valuation(center_residual) >= image_cutoff)
    counters["ball_reduction"] += 1
    required = 0
    while min(prime * required, valuation(coefficients[0]) + required) < first_limit:
        required += 1
    upper = max(width, required)
    completions = jets(prime, upper - width)
    candidates = {
        center[:width] + digits + (0,) * (size - upper) for digits in completions
    }
    if pivot_order < limits[pivot]:
        denominator, numerator = coefficients[pivot], targets[pivot]
        scaled_numerators = [
            add(numerator, (0,) * limits[pivot] + digits + (0,) * (
                size - limits[pivot] - len(digits)
            ), prime)
            for digits in completions
        ]
        scaled_candidates = [
            divide_integral(top, denominator, pivot_order, upper, prime)
            for top in scaled_numerators
        ]
        assert set(scaled_candidates) == candidates
        for top, scaled in zip(scaled_numerators, scaled_candidates):
            cleared = subtract(
                add(frobenius(top, prime), multiply(coefficients[0], multiply(
                    top, denominator_predecessor, prime
                ), prime), prime),
                multiply(targets[0], frobenius(denominator, prime), prime), prime
            )
            assert (valuation(cleared) >= first_limit + prime * pivot_order) == (scaled in good)
            counters["scaled_candidates"] += 1
    assert bool(good) == any(
        valuation(subtract(additive(candidate, coefficients[0], prime), targets[0], prime))
        >= first_limit for candidate in candidates
    )
    assert {value[:upper] for value in good} == {
        candidate[:upper] for candidate in candidates if candidate in good
    }
    counters["completion"] += 1
    if width >= required:
        assert bool(good) == (center in good)
        counters["wide"] += 1
    elif good and center not in good:
        counters["center_miss"] += 1
        if required - width == 1:
            counters["one_digit_miss"] += 1


def check_recombination(prime, q, bound, coefficients, targets, values):
    original_size = q * len(coefficients[0])
    combined_a = [0] * original_size
    combined_b = [0] * original_size
    for r in range(q):
        for i, (a, b) in enumerate(zip(coefficients[r], targets[r])):
            combined_a[q * i + r] = a
            combined_b[q * i + r] = b
    q_split_checks = 0
    for value in values:
        padded = value + (0,) * (original_size - len(value))
        raw = subtract(
            add(frobenius(padded, prime * q), multiply(
                combined_a, frobenius(padded, q), prime
            ), prime), combined_b, prime
        )
        rows = [subtract(additive(value, coefficients[0], prime), targets[0], prime)]
        rows.extend(
            subtract(multiply(coefficients[r], value, prime), targets[r], prime)
            for r in range(1, q)
        )
        for r in range(q):
            assert raw[r::q] == rows[r]
        assert (valuation(raw) >= bound) == all(
            valuation(row) >= limit for row, limit in zip(rows, thresholds(bound, q))
        )
        q_split_checks += 1
    return q_split_checks


def check_ball_images(prime, precision):
    series = jets(prime, precision)
    additive_images = 0
    low_representatives = 0
    for coefficient in series:
        ordered_images = [(valuation(u), additive(u, coefficient, prime)) for u in series]
        all_images = {row[1] for row in ordered_images}
        coefficient_order = valuation(coefficient)
        for width in range(precision + 1):
            cutoff = min(precision, prime * width, coefficient_order + width)
            deep_images = {image for image in all_images if valuation(image) >= cutoff}
            restricted_images = {image for order, image in ordered_images if order >= width}
            assert deep_images == restricted_images
            additive_images += 1
            low_representatives += sum(
                order < width and cutoff <= valuation(image) < precision
                for order, image in ordered_images
            )
    assert low_representatives
    print("ball images", (prime, precision, additive_images, low_representatives), flush=True)


def check_degree_squared_obstruction(prime):
    size = prime + 1
    one = monomial(size, 0)
    inner_coefficient = monomial(size, prime - 1, prime - 1)
    shifted = add(additive(one, inner_coefficient, prime), monomial(size, prime), prime)
    shifted_power = series_power(shifted, prime - 1, prime)
    outer_coefficient = subtract((0,) * size, shifted_power, prime)
    middle_coefficient = add(frobenius(inner_coefficient, prime), outer_coefficient, prime)
    linear_coefficient = multiply(outer_coefficient, inner_coefficient, prime)
    ball_cutoff = min(
        prime * prime, prime + valuation(middle_coefficient),
        1 + valuation(linear_coefficient)
    )
    witness = additive(additive(one, inner_coefficient, prime), outer_coefficient, prime)
    assert ball_cutoff == valuation(witness) == prime
    ball_values = jets(prime, size - 1)
    for digits in ball_values:
        inner = additive((0,) + digits, inner_coefficient, prime)
        assert valuation(additive(inner, outer_coefficient, prime)) == size
    print("degree squared obstruction", (prime, size, len(ball_values)), flush=True)

    # Here the missing degree is independent of the residue field.
    size = prime + 2
    one = monomial(size, 0)
    inner_coefficient = monomial(size, prime + 1, prime - 1)
    outer_coefficient = monomial(size, 0, prime - 1)
    witness = additive(additive(one, inner_coefficient, prime), outer_coefficient, prime)
    assert witness == monomial(size, prime + 1)
    assert prime * prime >= size and 2 * prime >= size
    residue_values = jets(prime, 2)
    for digits in residue_values:
        value = (0,) + digits + (0,) * (size - 3)
        inner = additive(value, inner_coefficient, prime)
        image = additive(inner, outer_coefficient, prime)
        assert image == monomial(size, prime, residue(-digits[0], prime))
    print("missing-degree obstruction", (prime, size, len(residue_values)), flush=True)


def main():
    for prime, precision in ((2, 6), (3, 4), (5, 3)):
        check_ball_images(prime, precision)
        check_degree_squared_obstruction(prime)
    counters = dict.fromkeys((
        "cases", "inactive", "incompatible", "nonunit", "cleared", "completion",
        "wide", "center_miss", "one_digit_miss", "recombined", "scaled_candidates",
        "ball_reduction"
    ), 0)
    for prime, q, first_limit in ((2, 2, 4), (2, 4, 4), (3, 3, 3), (3, 9, 3)):
        size = first_limit + prime * 2
        zero = (0,) * size
        all_values = [jet + (0,) * (size - first_limit) for jet in jets(prime, first_limit)]
        for bound in (q * first_limit, q * first_limit - 1):
            for coefficient in (
                zero, monomial(size, 0), monomial(size, 1, prime - 1),
                add(monomial(size, 1), monomial(size, 2), prime)
            ):
                values = [(value, additive(value, coefficient, prime)) for value in all_values]
                for order in range(3):
                    pivot_a = add(monomial(size, order, prime - 1), monomial(size, order + 1), prime)
                    for mask in range(3):
                        row_coefficients = [coefficient, pivot_a if mask < 2 else zero]
                        row_coefficients.extend(
                            monomial(size, order + mask) if mask < 2 and r == q - 1 else zero
                            for r in range(2, q)
                        )
                        for seed in all_values[::prime]:
                            targets = [zero] + [
                                multiply(a, seed, prime) for a in row_coefficients[1:]
                            ]
                            for first_target in all_values:
                                targets[0] = first_target
                                check_case(prime, q, bound, row_coefficients, targets, values, counters)
                                counters["cases"] += 1
                            targets[q - 1] = add(targets[q - 1], monomial(size, 0), prime)
                            check_case(prime, q, bound, row_coefficients, targets, values, counters)
                            counters["cases"] += 1
                        counters["recombined"] += check_recombination(
                            prime, q, bound, row_coefficients, targets, all_values[::prime]
                        )
        print("passed suite", (prime, q, first_limit), flush=True)

    # The last row and the nonunit pivot both impose v(Y) >= 2.
    size = 6
    prime, q, bound = 3, 3, 8
    coefficients = [monomial(size, 0), monomial(size, 1), monomial(size, 0)]
    targets = [monomial(size, 2), (0,) * size, (0,) * size]
    center, witness = (0,) * size, monomial(size, 2)
    assert thresholds(bound, q) == (3, 3, 2)
    assert valuation(subtract(additive(center, coefficients[0], prime), targets[0], prime)) == 2
    assert valuation(subtract(additive(witness, coefficients[0], prime), targets[0], prime)) == 6
    counters["recombined"] += check_recombination(
        prime, q, bound, coefficients, targets, (center, witness)
    )
    assert all(counters.values())
    print("verified counts", counters, flush=True)


if __name__ == "__main__":
    main()
