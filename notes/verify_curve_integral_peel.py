"""Verify integral curve peeling by ambient coefficient extraction."""


def monomial(t=0, x=0, y=0, coefficient=1):
    return {(t, x, y): coefficient}


def add(left, right, prime, sign=1):
    result = dict(left)
    for key, coefficient in right.items():
        value = divmod(result.get(key, 0) + sign * coefficient, prime)[1]
        if value:
            result[key] = value
        else:
            result.pop(key, None)
    return result


def multiply(left, right, prime, size):
    result = {}
    for (t1, x1, y1), a in left.items():
        for (t2, x2, y2), b in right.items():
            if t1 + t2 < size:
                key = (t1 + t2, x1 + x2, y1 + y2)
                result = add(result, {key: a * b}, prime)
    return result


def power(value, exponent, prime, size):
    result = monomial()
    for _ in range(exponent):
        result = multiply(result, value, prime, size)
    return result


def evaluate(poly, x, y, prime, size):
    result = {}
    for (t_exp, x_exp, y_exp), coefficient in poly.items():
        term = multiply(power(x, x_exp, prime, size), power(y, y_exp, prime, size), prime, size)
        result = add(result, multiply(monomial(t_exp, coefficient=coefficient), term, prime, size), prime)
    return result


def order(poly, size):
    return min((key[0] for key in poly), default=size)


def degrees(poly):
    return (
        max((x for _, x, _ in poly), default=0),
        max((y for _, _, y in poly), default=0),
        max((x + y for _, x, y in poly), default=0),
    )


def hasse_x(poly, step, prime):
    result = {}
    for (t, x, y), coefficient in poly.items():
        if x >= step:
            row = [1] + [0] * step
            for _ in range(x):
                for j in range(step, 0, -1):
                    row[j] = divmod(row[j] + row[j - 1], prime)[1]
            result = add(result, {(t, x - step, y): coefficient * row[step]}, prime)
    return result


def extract_slots(poly, prime):
    slots = {}
    for (t, x, y), coefficient in poly.items():
        t_degree, t_slot = divmod(t, prime)
        x_degree, x_slot = divmod(x, prime)
        y_degree, y_slot = divmod(y, prime)
        if x_slot == prime - 1:
            slots.setdefault((t_slot, y_slot), {})[t_degree, x_degree, y_degree] = coefficient
    return slots


def extract(poly, dp_power, prime, size):
    return extract_slots(multiply(poly, dp_power, prime, size), prime)


def bounded(poly, bounds):
    return all(degree <= bound for degree, bound in zip(degrees(poly), bounds))


def jets(prime, width):
    result = [()]
    for _ in range(width):
        result = [prefix + (digit,) for prefix in result for digit in range(prime)]
    return result


def encode(digits):
    return {(i, 0, 0): digit for i, digit in enumerate(digits) if digit}


def lift_x(poly, y, seed, prime, size):
    x = encode((seed,))
    for degree in range(1, size):
        choices = [add(x, encode((0,) * degree + (digit,)), prime) for digit in range(prime)]
        valid = [new for new in choices if order(evaluate(poly, new, y, prime, degree + 1), size) > degree]
        assert len(valid) == 1
        x = valid[0]
    assert not evaluate(poly, x, y, prime, size)
    return x


def divide_unit(numerator, denominator, prime, size):
    assert order(denominator, size) == 0
    quotient = {}
    for i in range(size):
        choices = [add(quotient, encode((0,) * i + (digit,)), prime) for digit in range(prime)]
        valid = [new for new in choices if
                 order(add(numerator, multiply(new, denominator, prime, size), prime, -1), size) > i]
        assert len(valid) == 1
        quotient = valid[0]
    return quotient


def verify_identity(poly, p_poly, d_poly, z_poly, dp_power, points, prime, size):
    slots = extract(poly, dp_power, prime, size)
    bounds = tuple(max(a, b + c) for a, b, c in zip(degrees(poly), degrees(d_poly), degrees(p_poly)))
    rebuilt = {}
    for (r, s), slot in slots.items():
        assert bounded(slot, bounds)
        term = multiply(monomial(t=r, y=s), power(slot, prime, prime, size), prime, size)
        rebuilt = add(rebuilt, term, prime)
    differentiation = hasse_x(multiply(poly, dp_power, prime, size), prime - 1, prime)
    expected = multiply(poly, power(z_poly, prime - 1, prime, size), prime, size)
    for x, y in points:
        value = evaluate(expected, x, y, prime, size)
        assert evaluate(rebuilt, x, y, prime, size) == value
        assert evaluate(differentiation, x, y, prime, size) == value
        z_at_point = evaluate(z_poly, x, y, prime, size)
        if order(z_at_point, size) == 0:
            source = divide_unit(evaluate(poly, x, y, prime, size), z_at_point, prime, size)
            divided_sum = {}
            for (r, s), slot in slots.items():
                at_point = divide_unit(evaluate(slot, x, y, prime, size), z_at_point, prime, size)
                weight = multiply(monomial(t=r), power(y, s, prime, size), prime, size)
                term = multiply(weight, power(at_point, prime, prime, size), prime, size)
                divided_sum = add(divided_sum, term, prime)
            assert source == divided_sum
    return len(points)


def verify_fixed_point(h_poly, c, dp_power, bounds, prime, size, cutoff):
    depth = len(range(0, cutoff, prime))
    b = {}
    for _ in range(depth):
        combined = add(h_poly, multiply(c, b, prime, size), prime)
        b = extract(combined, dp_power, prime, size).get((0, 0), {})
        assert bounded(b, bounds)
    combined = add(h_poly, multiply(c, b, prime, size), prime)
    error = add(b, extract(combined, dp_power, prime, size).get((0, 0), {}), prime, -1)
    assert prime * order(error, size) >= cutoff
    return b


def check_shift(h_poly, b, c, z_poly, point, prime, size, cutoff):
    x, y = point
    z_at_point = evaluate(z_poly, x, y, prime, size)
    source = divide_unit(evaluate(h_poly, x, y, prime, size), z_at_point, prime, size)
    shift = divide_unit(evaluate(b, x, y, prime, size), z_at_point, prime, size)
    residual = add(source, multiply(c, shift, prime, size), prime)
    residual = add(residual, power(shift, prime, prime, size), prime, -1)
    occurrences = 0
    for jet in jets(prime, len(range(0, cutoff, prime))):
        displacement = encode(jet)
        w = add(displacement, shift, prime)
        original = add(power(w, prime, prime, size), multiply(c, w, prime, size), prime, -1)
        peeled = add(power(displacement, prime, prime, size),
                     multiply(c, displacement, prime, size), prime, -1)
        error = add(original, source, prime, -1)
        assert error == add(peeled, residual, prime, -1)
        occurrences += int(order(error, size) >= cutoff)
    return bool(occurrences)


def check_variable_slope(p_poly, d_poly, p_x, z_poly, points, prime, size, cutoff):
    depth = len(range(0, cutoff, prime))
    c_order = cutoff - depth + 1
    degree_checks, row_checks, solvable, unit_slopes, deeper_slopes = 0, 0, 0, 0, 0
    common = multiply(power(d_poly, prime - 2, prime, size),
                      power(p_poly, prime - 1, prime, size), prime, size)
    for sign in (1, prime - 1):
        a = {(c_order, 0, 0): 1, (c_order, 1, 0): 1, (c_order, 0, 1): sign}
        assert prime * order(a, size) >= (prime - 1) * cutoff
        witness = {(1, 0, 0): 1, (0, 0, 1): 1}
        h_good = add(multiply(z_poly, power(witness, prime, prime, size), prime, size),
                     multiply(multiply(a, p_x, prime, size), witness, prime, size), prime, -1)
        h_bad = multiply(monomial(t=1), z_poly, prime, size)
        for index, h in enumerate((h_good, h_bad, monomial(t=1, x=3, y=2))):
            d_times_h = multiply(d_poly, h, prime, size)
            bounds = tuple(max(h_degree, a_degree + d_degree + p_degree)
                           for h_degree, a_degree, d_degree, p_degree in zip(
                               degrees(h), degrees(a), degrees(d_poly), degrees(p_poly)
                           ))
            b = {}
            for _ in range(depth):
                numerator = add(d_times_h, multiply(a, b, prime, size), prime)
                ambient = multiply(numerator, common, prime, size)
                b = extract_slots(ambient, prime).get((0, 0), {})
                assert bounded(b, bounds)
            numerator = add(d_times_h, multiply(a, b, prime, size), prime)
            ambient = multiply(numerator, common, prime, size)
            slots = extract_slots(ambient, prime)
            assert all(bounded(slot, bounds) for slot in slots.values())
            assert prime * order(add(b, slots.get((0, 0), {}), prime, -1), size) >= cutoff
            degree_checks += 1
            rebuilt = {}
            for (r, s), slot in slots.items():
                rebuilt = add(rebuilt, multiply(monomial(t=r, y=s), power(slot, prime, prime, size),
                                                prime, size), prime)
            expected = multiply(numerator, power(d_poly, prime - 2, prime, size), prime, size)
            expected = multiply(expected, power(p_x, prime - 1, prime, size), prime, size)
            for x, y in points:
                assert evaluate(rebuilt, x, y, prime, size) == evaluate(expected, x, y, prime, size)
                d_at_point = evaluate(d_poly, x, y, prime, size)
                c_at_point = divide_unit(evaluate(a, x, y, prime, size), d_at_point, prime, size)
                slope_order = order(c_at_point, size)
                assert slope_order >= c_order
                unit_slopes += int(slope_order == c_order)
                deeper_slopes += int(slope_order > c_order)
                actual = check_shift(h, b, c_at_point, z_poly, (x, y), prime, size, cutoff)
                if index < 2:
                    assert actual == (index == 0)
                row_checks += 1
                solvable += int(actual)
    assert 0 < solvable < row_checks
    print("variable slope", prime, "fixed points", degree_checks, "unit row comparisons", row_checks,
          "solvable", solvable, "slopes at bound", unit_slopes, "deeper slopes", deeper_slopes,
          flush=True)


def check_curve(prime):
    size, cutoff = 9, 5
    # Both are smooth projective plane cubics on the displayed affine chart.
    if prime == 2:
        p_poly = {(0, 3, 0): 1, (0, 1, 0): 1, (0, 0, 2): 1, (0, 0, 1): 1}
        exceptional = [(monomial(), {})]
    else:
        p_poly = {(0, 3, 0): 2, (0, 1, 0): 1, (0, 0, 2): 1, (0, 0, 0): 2}
        exceptional = []
    d_poly = {(0, 0, 0): 1, (0, 0, 1): 1}
    p_x = hasse_x(p_poly, 1, prime)
    z_poly = multiply(d_poly, p_x, prime, size)
    dp_power = power(multiply(d_poly, p_poly, prime, size), prime - 1, prime, size)
    points = list(exceptional)
    for seed in ((0, 1) if prime == 2 else (1, 2)):
        for tail in jets(prime, 2):
            y = encode((seed,) + tail)
            points.append((lift_x(p_poly, y, 0, prime, size), y))
    assert all(not evaluate(p_poly, x, y, prime, size) for x, y in points)
    unit_points = [(x, y) for x, y in points if order(evaluate(z_poly, x, y, prime, size), size) == 0]
    nonunit_points = len(points) - len(unit_points)
    assert unit_points and nonunit_points
    assert any(0 < order(evaluate(z_poly, x, y, prime, size), size) < size for x, y in points)
    assert any(not evaluate(z_poly, x, y, prime, size) for x, y in points)

    identities = 0
    fixes = 0
    solvable = 0
    searched = 0
    c_order = cutoff - len(range(0, cutoff, prime)) + 1
    for sign in (1, prime - 1):
        c = monomial(t=c_order, coefficient=sign)
        witness = {(1, 0, 0): 1, (0, 0, 1): 1}
        image = add(power(witness, prime, prime, size), multiply(c, witness, prime, size), prime, -1)
        good = multiply(image, z_poly, prime, size)
        bad = multiply(monomial(t=1), z_poly, prime, size)
        extra = {(0, 0, 0): prime - 1, (1, 2, 1): 1, (2, 1, 3): prime - 1, (3, 4, 2): 1}
        for index, h_poly in enumerate((good, bad, extra, add(good, extra, prime))):
            identities += verify_identity(h_poly, p_poly, d_poly, z_poly, dp_power, points, prime, size)
            bounds = tuple(max(a, b + d) for a, b, d in zip(
                degrees(h_poly), degrees(p_poly), degrees(d_poly)
            ))
            b = verify_fixed_point(h_poly, c, dp_power, bounds, prime, size, cutoff)
            fixes += 1
            for point in unit_points:
                actual = check_shift(h_poly, b, c, z_poly, point, prime, size, cutoff)
                if index < 2:
                    assert actual == (index == 0)
                searched += 1
                solvable += int(actual)
    assert 0 < solvable < searched
    print("prime", prime, "unit points", len(unit_points), "nonunit points", nonunit_points,
          "identities", identities, "fixed points", fixes, "unit row comparisons", searched,
          "solvable", solvable, flush=True)
    check_variable_slope(p_poly, d_poly, p_x, z_poly, unit_points, prime, size, cutoff)


def divide_t(poly, exponent):
    assert all(t >= exponent for t, _, _ in poly)
    return {(t - exponent, x, y): coefficient for (t, x, y), coefficient in poly.items()}


def check_spectral_depth(prime, depth):
    size = prime * (3 * depth + 1) + prime
    parameter = monomial(y=1)
    t_depth = monomial(t=depth)
    x = parameter
    for _ in range(size):
        new = add(parameter, multiply(t_depth, power(x, 2, prime, size), prime, size), prime, -1)
        if new == x:
            break
        x = new
    assert x == add(parameter, multiply(t_depth, power(x, 2, prime, size), prime, size), prime, -1)
    assert order(parameter, size) == 0 and degrees(parameter) == (0, 1, 1)

    # The slope X-T has unit ambient coefficients and depth on this sheet.
    ambient_slope = add(monomial(x=1), parameter, prime, -1)
    slope = evaluate(ambient_slope, x, parameter, prime, size)
    assert order(ambient_slope, size) == 0 and order(slope, size) == depth
    secondary = add(slope, monomial(t=depth, y=2), prime)
    secondary_depth = (3 if prime == 2 else 2) * depth
    assert order(secondary, size) == secondary_depth
    basis = (monomial(), divide_t(slope, depth), divide_t(secondary, secondary_depth))
    secondary_pivot = 4 if prime == 2 else 3
    expected_reductions = (monomial(), monomial(y=2, coefficient=prime - 1),
                           monomial(y=secondary_pivot, coefficient=prime - 1))
    assert tuple({key: value for key, value in term.items() if key[0] == 0}
                 for term in basis) == expected_reductions
    basis_checks = 0
    for digits in jets(prime, 2 * len(basis)):
        scalars = [encode(digits[i:i + 2]) for i in range(0, len(digits), 2)]
        combination = {}
        for scalar, function in zip(scalars, basis):
            combination = add(combination, multiply(scalar, function, prime, size), prime)
        expected = min(order(scalar, size) for scalar in scalars)
        head = {key: value for key, value in combination.items() if key[2] <= 4}
        assert order(combination, size) == order(head, size) == expected
        basis_checks += 1

    slot_checks = 0
    for r in range(prime):
        for j in range(prime):
            for k in range(prime):
                if j == k:
                    continue
                for f in (monomial(), slope, secondary):
                    for g in (monomial(), slope, secondary):
                        left = multiply(monomial(t=r, y=j), power(f, prime, prime, size), prime, size)
                        right = multiply(monomial(t=r, y=k), power(g, prime, prime, size), prime, size)
                        assert order(add(left, right, prime), size) == min(
                            order(left, size), order(right, size)
                        )
                        slot_checks += 1

    # A residue-field polynomial can vanish at every rational point while
    # its generic disk norm remains shallow. A further residue pin fixes it.
    point_deep = add(monomial(t=depth - 1, y=prime), monomial(t=depth - 1, y=1), prime, -1)
    assert order(point_deep, size) == depth - 1
    point_checks = 0
    for digits in jets(prime, 3):
        assert order(evaluate(point_deep, {}, encode(digits), prime, size), size) >= depth
        point_checks += 1
    for digit in range(prime):
        pinned = add(encode((digit,)), monomial(t=1, y=1), prime)
        assert order(evaluate(point_deep, {}, pinned, prime, size), size) == depth
    print("spectral depth", prime, depth, "secondary", secondary_depth,
          "basis and head checks", basis_checks, "slot checks", slot_checks,
          "point-versus-disk checks", point_checks, "residue pins", prime, flush=True)


if __name__ == "__main__":
    for p in (2, 3):
        check_curve(p)
        for s in (1, 4, 9):
            check_spectral_depth(p, s)
