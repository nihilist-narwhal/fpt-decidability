"""Exact fourth-power charts for the Case 2-Sub benchmark.

Test the family with high term t^(4s)(V^3 + tV^5) and cutoff 6s+11.
All polynomial arithmetic uses bit sets over the field with two elements.
"""


def multiply(left, right, cutoff):
    mask = (1 << cutoff) - 1
    result = 0
    while right:
        lowest = right & -right
        result ^= left << (lowest.bit_length() - 1)
        right ^= lowest
    return result & mask


def square(series, cutoff):
    result = 0
    while series:
        lowest = series & -series
        exponent = 2 * (lowest.bit_length() - 1)
        if exponent < cutoff:
            result |= 1 << exponent
        series ^= lowest
    return result


def split(series, modulus):
    slots = [0] * modulus
    while series:
        lowest = series & -series
        quotient, slot = divmod(lowest.bit_length() - 1, modulus)
        slots[slot] |= 1 << quotient
        series ^= lowest
    return slots


def order(series, infinity):
    if not series:
        return infinity
    return (series & -series).bit_length() - 1


def ceiling(number, denominator):
    return -divmod(-number, denominator)[0]


def evaluate(value, s, cutoff):
    squared = square(value, cutoff)
    cubed = multiply(squared, value, cutoff)
    fifth = multiply(squared, cubed, cutoff)
    return (square(value ^ cubed, cutoff) ^ ((cubed ^ (fifth << 1)) << (4 * s))) & ((1 << cutoff) - 1)


def prescribed_slot(even, s, low_depth):
    even_odd_slot = split(even, 2)[1]
    numerator = multiply(even, even_odd_slot << s, low_depth)
    even_squared = square(even, low_depth)
    result = numerator
    while numerator:
        numerator = multiply(numerator, even_squared, low_depth)
        result ^= numerator
    return result


def verify_point(even, odd, s, cutoff, minimum_even, low_depth):
    value = square(even, cutoff) ^ (square(odd, cutoff) << 1)
    output = evaluate(value, s, cutoff)
    # The direct test only uses the three non-fourth-power slots.
    root, first, second, third = split(output, 4)
    solvable = (first | second | third) == 0

    even_low, even_high = split(even, 2)
    odd_low = split(odd, 2)[0]
    value_squared = square(value, cutoff)
    value_cubed = multiply(value_squared, value, cutoff)
    even_correction = multiply(value, even, cutoff) ^ (multiply(value_squared, odd, cutoff) << 1)
    middle = value ^ value_cubed ^ (even_correction << (2 * s))
    outer = multiply(value, odd ^ multiply(value, even, cutoff), cutoff) << (2 * s)
    mask = (1 << cutoff) - 1
    assert (square(middle, cutoff) ^ (square(outer, cutoff) << 1)) & mask == output

    middle_odd = split(middle & mask, 2)[1]
    formula = multiply(1 ^ value, odd, low_depth)
    correction = (
        multiply(even, even_high, low_depth)
        ^ multiply(odd, even_low, low_depth)
        ^ multiply(value, odd_low, low_depth)
    )
    formula ^= correction << s
    low_mask = (1 << low_depth) - 1
    assert (formula ^ middle_odd) & low_mask == 0

    # The chart is one valuation condition and one linear congruence in odd.
    expected = (
        order(even, cutoff) >= minimum_even
        and ((multiply(1 ^ square(even, low_depth), odd, low_depth)
              ^ (multiply(even, even_high, low_depth) << s)) & low_mask) == 0
    )
    assert solvable == expected
    if solvable:
        assert square(square(root, cutoff), cutoff) == output
    return solvable


def check_parameter(s):
    cutoff = 6 * s + 11
    low_depth = ceiling(cutoff - 2, 4)
    minimum_even = ceiling(s + 5, 5)
    checks = 0
    solutions = 0
    tested_orders = set()
    for even in range(128):
        for odd in range(128):
            solutions += verify_point(even, odd, s, cutoff, minimum_even, low_depth)
            checks += 1

    for order_e in range(low_depth + 3):
        for unit in (1, 3, 5, 9, 15):
            even = unit << order_e
            if not order_e:
                # Units are already covered by the exhaustive low-digit box.
                continue
            odd = prescribed_slot(even, s, low_depth)
            for perturbation in (0, 1, 1 << (low_depth - 1), 1 << low_depth, 3 << low_depth):
                outcome = verify_point(even, odd ^ perturbation, s, cutoff, minimum_even, low_depth)
                if outcome:
                    value = square(even, cutoff) ^ (square(odd ^ perturbation, cutoff) << 1)
                    tested_orders.add(order(value, cutoff))
                solutions += outcome
                checks += 1
    for order_o in range(low_depth + 3):
        odd = 1 << order_o
        outcome = verify_point(0, odd, s, cutoff, minimum_even, low_depth)
        assert outcome == (order_o >= low_depth)
        if outcome:
            tested_orders.add(1 + 2 * order_o)
        solutions += outcome
        checks += 1

    expected_even = set(range(2 * minimum_even, 2 * (low_depth + 3), 2))
    expected_odd = set(range(1 + 2 * low_depth, 1 + 2 * (low_depth + 3), 2))
    assert tested_orders == expected_even | expected_odd
    return cutoff, checks, solutions, min(expected_even), min(expected_odd)


if __name__ == "__main__":
    for parameter in (7, 8, 10, 15, 22, 35):
        modulus, pairs, roots, even_start, odd_start = check_parameter(parameter)
        print(
            f"s={parameter} cutoff={modulus} pairs={pairs} chart_solutions={roots} "
            f"first_even_order={even_start} first_odd_order={odd_start}"
        )
