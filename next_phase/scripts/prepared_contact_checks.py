"""Finite exact regression checks for valuation comparisons and prepared contacts."""

from fractions import Fraction
from itertools import product

from proof_decrease_checks import Laurent


PRIMES = (2, 3, 5, 7)


def strip_exponents(n, p):
    """Return the low exponents, beginning with the original contact order."""
    exponents = [n]
    while exponents[-1] % p == 0:
        exponents.append(exponents[-1] // p)
    return exponents


def valuation_checks():
    signed_cases = 0
    tie_cases = 0
    for p, depth, unit, sign in product(PRIMES, (1, 2, 3), (1, 2, 3, 5), (-1, 1)):
        if unit % p == 0:
            continue
        n = sign * unit * p**depth
        exponents = strip_exponents(n, p)
        assert len(exponents) == depth + 1
        assert exponents[-1] == sign * unit
        assert all(abs(new) < abs(old) for old, new in zip(exponents, exponents[1:]))
        for j, low_order in enumerate(exponents[1:], start=1):
            divisor = p**j
            gap = n + 1 - low_order
            for b_value in (Fraction(-1), Fraction(-7, 5)):
                if n < 0:
                    assert gap <= 0
                    radii = [Fraction(1, 127), Fraction(1), Fraction(127)]
                else:
                    tie = -b_value * (divisor - 1) / (divisor * gap)
                    assert tie > 0
                    radii = [tie / 2, tie, 2 * tie]
                    level = b_value / divisor + low_order * tie
                    tail = b_value + (n + 2) * tie
                    assert level == b_value / (divisor * gap) < 0
                    assert tail == -level * (divisor - 2)
                    assert (tail == 0) == (p == 2 and j == 1)
                    tie_cases += 1
                for radius in radii:
                    high = b_value + (n + 1) * radius
                    low = b_value / divisor + low_order * radius
                    assert b_value + (n + 2) * radius > high
                    if n < 0 or radius == radii[0]:
                        assert high < low
                    elif radius == radii[1]:
                        assert high == low
                    else:
                        assert high > low
                    signed_cases += 1
    return signed_cases, tie_cases


def finite_strip_checks():
    stops = {'high': 0, 'tie': 0, 'integral': 0, 'prime-to-p low': 0}
    for p, depth, sign in product(PRIMES, (1, 2, 3), (-1, 1)):
        n = sign * (p + 1) * p**depth
        b_value = Fraction(-1)
        radii = [Fraction(1, 4 * abs(n)), Fraction(1, abs(n)), Fraction(3, 2)]
        if n > 0:
            radii.append(Fraction(p - 1, p * (n + 1 - n // p)))
            last_scale = p**depth
            last_tie = Fraction(last_scale - 1, last_scale * (n + 1 - n // last_scale))
            radii.append((last_tie + Fraction(1, n)) / 2)
        for radius in radii:
            high = b_value + (n + 1) * radius
            low = b_value + n * radius
            exponent = n
            steps = 0
            while low < 0 and low < high and exponent % p == 0:
                exponent //= p
                steps += 1
                following = b_value / p**steps + exponent * radius
                assert following == low / p > low
                low = following
            assert steps <= depth
            if min(high, low) >= 0:
                stops['integral'] += 1
            elif high == low:
                stops['tie'] += 1
            elif high < low:
                stops['high'] += 1
            else:
                assert exponent % p != 0 and steps == depth
                stops['prime-to-p low'] += 1
    assert all(stops.values())
    return stops


def combine(p, *signed_polynomials):
    result = {}
    for sign, polynomial in signed_polynomials:
        for term, coef in polynomial.items():
            result[term] = (result.get(term, 0) + sign * coef) % p
            if result[term] == 0:
                del result[term]
    return result


def artin_schreier(p, poly):
    powered = {tuple(p * e for e in term): coef for term, coef in poly.items()}
    return combine(p, (1, powered), (-1, poly))


def shift_checks():
    # Formal Laurent variables are the deepest roots of b and u, h, and y.
    cases = 0
    for p, depth, sign, order_sign in product(PRIMES, (1, 2, 3), (-1, 1), (-1, 1)):
        scale = p**depth
        n = order_sign * (p + 1) * scale
        current_y = {(0, 0, 0, 1): 1}
        fixed = {(scale, 0, n + 1, 0): -1, (scale, 0, n + 2, 0): 1}
        original_low = {(scale, scale, n, 0): sign}
        rhs = combine(p, (1, original_low), (1, fixed))
        initial_error = combine(p, (1, artin_schreier(p, current_y)), (-1, rhs))
        for j in range(1, depth + 1):
            divisor = p**j
            correction = {(scale // divisor, scale // divisor, n // divisor, 0): sign}
            current_y = combine(p, (1, current_y), (-1, correction))
            rhs = combine(p, (1, fixed), (1, correction))
            assert combine(p, (1, artin_schreier(p, current_y)), (-1, rhs)) == initial_error
            cases += 1
    return cases


def translated_terms(p, exponent, point):
    """Yield coefficients of (point+T)^exponent over F_p, in ascending order."""
    coefficient = 1
    for j in range(exponent + 1):
        yield coefficient * pow(point, exponent - j, p) % p
        coefficient = coefficient * (exponent - j) // (j + 1)


def multiplicity_checks():
    counts = {'unit derivative': 0, 'double': 0, 'wild': 0}
    for p in PRIMES:
        # The last case forces n+1-m=p^3 at the first stripping step.
        low_orders = {1, p, p + 1, p * 2, p**2 + p + 1, *range(2, p + 1)}
        for divisor, m in product((p, p**2), sorted(low_orders)):
            n = divisor * m
            gap = n + 1 - m
            for point in range(1, p):
                for low_coef in range(1, p):
                    # Choose a critical point whenever m is nonzero modulo p.
                    high_coef = (-m * low_coef * pow(point, -gap, p)) % p or 1
                    derivative = (m * low_coef * pow(point, m - 1, p)
                                  + (n + 1) * high_coef * pow(point, n, p)) % p
                    if derivative:
                        expected, kind = 1, 'unit derivative'
                    elif m % p != 1:
                        expected, kind = 2, 'double'
                    else:
                        stripped_gap = strip_exponents(gap, p)[-1]
                        expected, kind = gap // stripped_gap, 'wild'
                        assert (low_coef + high_coef * pow(point, gap, p)) % p == 0
                        if m > 1:
                            assert expected <= gap < n
                        else:
                            assert expected == n  # Pure-power equality boundary.
                    # Independent local expansion; subtract the value at the point.
                    low = list(translated_terms(p, m, point))
                    for j, high in enumerate(translated_terms(p, n + 1, point)):
                        low_j = low[j] if j < len(low) else 0
                        coefficient = (low_coef * low_j + high_coef * high) % p
                        if j and coefficient:
                            assert j == expected
                            break
                    else:
                        raise AssertionError('A nonconstant binomial had constant translate')
                    counts[kind] += 1
    assert all(counts.values())
    return counts


def quintic_check():
    # beta+beta^-1=J, z0=beta^2 gives z0^2+J^2*z0+1=0.
    root_b, beta, h, y = [Laurent([tuple(int(i == j) for i in range(4))])
                           for j in range(4)]
    b = root_b**2
    j = beta + beta**-1
    g = j**2
    z0 = beta**2
    z = z0 + h
    one = beta**0
    d = one + g * z + z**2
    assert d == h * (g + h)
    assert z * d**2 == z + g**2 * z**3 + z**5
    shifted_y = y + root_b * g * beta * h
    new_rhs = root_b * g * beta * h + b * g**2 * h**3 + b * z0 * h**4 + b * h**5
    assert shifted_y**2 + shifted_y + new_rhs == y**2 + y + b * z * d**2


def mixed_contact_jump_check():
    # Variables (s,U,T,Y), with h=s^2*T and old y=Y-s^(-5)*U^9*T^2.
    correction = {(-5, 9, 2, 0): -1}
    shifted_y = {(0, 0, 0, 1): 1}
    old_y = combine(3, (1, shifted_y), (1, correction))
    old_rhs = {(-15, 27, 6, 0): -1, (-5, 0, 11, 0): 1}
    new_rhs = {(-5, 9, 2, 0): -1, (-5, 0, 11, 0): 1}
    assert combine(3, (1, artin_schreier(3, old_y)), (-1, old_rhs)) == combine(
        3, (1, artin_schreier(3, shifted_y)), (-1, new_rhs))
    local = [(a - b) % 3 for a, b in zip(translated_terms(3, 11, 1),
                                           [*translated_terms(3, 2, 1), *([0] * 9)],
                                           strict=True)]
    assert local == [0] * 9 + [1, 2, 1]
    assert -5 + 9 * Fraction(1, 3) == -2


if __name__ == '__main__':
    comparisons, ties = valuation_checks()
    print(f'{comparisons} signed valuation comparisons; {ties} exact tie-tail checks')
    print('Finite stripping stops:', finite_strip_checks())
    print(f'{shift_checks()} signed Laurent Artin-Schreier shift identities')
    print('Translated binomial multiplicities:', multiplicity_checks())
    mixed_contact_jump_check()
    print('Characteristic-three contact jump from six to nine verified symbolically')
    quintic_check()
    print('Characteristic-two critical quintic translation verified symbolically')
