"""Check degree-free fourth-power slot elimination on a unit-derivative chart."""


def multiply(left, right, cutoff):
    result = 0
    while right:
        low = right & -right
        result ^= left << (low.bit_length() - 1)
        right ^= low
    return result & ((1 << cutoff) - 1)


def frobenius(value, power, cutoff):
    result = 0
    while value:
        low = value & -value
        exponent = power * (low.bit_length() - 1)
        if exponent < cutoff:
            result |= 1 << exponent
        value ^= low
    return result


def evaluate(polynomial, value, cutoff):
    result = 0
    for coefficient in reversed(polynomial):
        result = multiply(result, value, cutoff) ^ coefficient
    return result & ((1 << cutoff) - 1)


def polynomial(terms):
    result = [0] * (max(terms) + 1)
    for degree, coefficient in terms.items():
        result[degree] = coefficient
    return result


def invert(a, x, residue, cutoff):
    value = residue
    assert evaluate(a, value, 1) == x & 1
    for bit in range(1, cutoff):
        digit = 1 << bit
        if (evaluate(a, value, bit + 1) ^ x) & digit:
            value ^= digit
    assert evaluate(a, value, cutoff) == x
    return value


def output(a, c, e, o, residue, s, cutoff):
    x = frobenius(e, 2, cutoff) ^ (frobenius(o, 2, cutoff) << 1)
    x &= (1 << cutoff) - 1
    value = invert(a, x, residue, cutoff)
    correction = evaluate(c, value, cutoff) << (4 * s)
    return (frobenius(x, 2, cutoff) ^ correction) & ((1 << cutoff) - 1)


def select_slot(value, slot, cutoff):
    return value & sum(1 << bit for bit in range(slot, cutoff, 4))


def solve_slot(a, c, e, residue, s, cutoff):
    o = 0
    for d, bit in enumerate(range(2, cutoff, 4)):
        digit = 1 << bit
        before = output(a, c, e, o, residue, s, cutoff)
        after = output(a, c, e, o ^ (1 << d), residue, s, cutoff)
        assert (before ^ after) & ((digit << 1) - 1) == digit
        if before & digit:
            o ^= 1 << d
    assert not select_slot(output(a, c, e, o, residue, s, cutoff), 2, cutoff)
    return o


def check_analytic_chart():
    a = polynomial({1: 1, 3: 2, 8: 1, 19: 4})
    c = polynomial({0: 5, 2: 3, 7: 9, 16: 17, 25: 1})
    comparisons = 0
    chart_points = 0
    for s, cutoff in ((1, 9), (2, 17), (3, 26), (7, 53), (9, 65)):
        depth = len(range(2, cutoff, 4))
        for residue in (0, 1):
            parity = evaluate(a, residue, 1)
            for tail in (0, 1, 3, 5, 10, 17, 30, 65):
                e = parity ^ (tail << 1)
                prescribed = solve_slot(a, c, e, residue, s, cutoff)
                chart_points += 1
                base = output(a, c, e, prescribed, residue, s, cutoff)
                for o in range(1 << min(depth, 4)):
                    candidate = o ^ (prescribed & ~((1 << min(depth, 4)) - 1))
                    value = output(a, c, e, candidate, residue, s, cutoff)
                    assert (select_slot(value, 2, cutoff) == 0) == (candidate == prescribed)
                    comparisons += 1
                for high in (0, 1, 3, 11):
                    perturbed = prescribed ^ (high << depth)
                    value = output(a, c, e, perturbed, residue, s, cutoff)
                    assert select_slot(value, 2, cutoff) == 0
                    if cutoff <= 8 * s + 1:
                        assert (value ^ base) & sum(1 << bit for bit in range(1, cutoff, 2)) == 0
                    comparisons += 1
    print("unit derivative chart", chart_points, "direct comparison jets", comparisons)


def check_endpoints():
    a = polynomial({1: 1})
    for s in (1, 2, 7):
        c = polynomial({1: 1})
        cutoff = 8 * s + 2
        witness = output(a, c, 0, 1 << (2 * s), 0, s, cutoff)
        assert witness == 1 << (8 * s + 1)
        assert select_slot(witness, 2, cutoff) == 0

        c = polynomial({0: 1 << (4 * s + 2), 1: 2})
        cutoff += 1
        tested = 0
        for o in range(1 << (2 * s + 1)):
            value = output(a, c, 0, o, 0, s, cutoff)
            assert select_slot(value, 2, cutoff)
            tested += 1
        print("sharp endpoints", s, tested)


if __name__ == "__main__":
    check_analytic_chart()
    check_endpoints()
