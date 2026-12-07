"""Check a differential criterion for a prime-field curve chart."""


def residue(value, prime):
    while value < 0:
        value += prime
    while value >= prime:
        value -= prime
    return value


def series_sum(left, right, prime):
    return tuple(residue(a + b, prime) for a, b in zip(left, right))


def series_negative(value, prime):
    return tuple(residue(-a, prime) for a in value)


def scale(value, scalar, prime):
    return tuple(residue(scalar * digit, prime) for digit in value)


def multiply(left, right, prime):
    result = [0] * len(left)
    for i, a in enumerate(left):
        if a:
            for j, b in enumerate(right[:len(left) - i]):
                result[i + j] = residue(result[i + j] + a * b, prime)
    return tuple(result)


def frobenius(value, prime):
    result = [0] * len(value)
    for i in range(len(value)):
        if prime * i >= len(value):
            break
        result[prime * i] = value[i]
    return tuple(result)


def monomial(size, degree):
    return tuple(int(i == degree) for i in range(size))


def order(value):
    return next((i for i, digit in enumerate(value) if digit), len(value))


def jets(prime, depth):
    result = [()]
    for _ in range(depth):
        result = [prefix + (digit,) for prefix in result for digit in range(prime)]
    return result


def derivative_t(value, prime):
    return tuple(residue(i * value[i], prime) for i in range(1, len(value))) + (0,)


def polynomial_sum(left, right, prime):
    result = dict(left)
    for monom, coefficient in right.items():
        result[monom] = series_sum(result.get(monom, (0,) * len(coefficient)), coefficient, prime)
    return result


def polynomial_product(left, right, prime):
    result = {}
    for (i, j), a in left.items():
        for (k, l), b in right.items():
            product = multiply(a, b, prime)
            degree = (i + k, j + l)
            result[degree] = series_sum(result.get(degree, (0,) * len(product)), product, prime)
    return result


def polynomial_evaluate(poly, x, y, prime):
    result = (0,) * len(x)
    for (i, j), coefficient in poly.items():
        term = coefficient
        for _ in range(i):
            term = multiply(term, x, prime)
        for _ in range(j):
            term = multiply(term, y, prime)
        result = series_sum(result, term, prime)
    return result


def partial(poly, axis, prime):
    result = {}
    for (i, j), coefficient in poly.items():
        if axis == 0 and i:
            result[i - 1, j] = scale(coefficient, i, prime)
        if axis == 1 and j:
            result[i, j - 1] = scale(coefficient, j, prime)
        if axis == 2:
            result[i, j] = derivative_t(coefficient, prime)
    return result


def difference_product(left, right, first, second, prime):
    return series_sum(multiply(left, right, prime),
                      series_negative(multiply(first, second, prime), prime), prime)


def chart(prime, tangent_order, radius, relative_precision, counters):
    k = tangent_order + radius
    bound = prime * k + relative_precision
    size = bound + 1
    one = monomial(size, 0)
    zero = (0,) * size
    h = {(0, 1): monomial(size, 1), (0, 2): one, (0, 0): monomial(size, 2)}
    centered = {(1, 0): one}
    centered.update({monom: series_negative(coefficient, prime) for monom, coefficient in h.items()})
    centered_squared = polynomial_product(centered, centered, prime)
    quadratic_order = max(0, k + 1 - 2 * radius)
    p_poly = polynomial_sum(
        polynomial_product({(0, 0): monomial(size, tangent_order)}, centered, prime),
        polynomial_product({(0, 0): monomial(size, quadratic_order)}, centered_squared, prime),
        prime
    )
    c_linear_order = max(0, relative_precision - radius)
    c_quadratic_order = max(0, relative_precision - 2 * radius)
    c_centered = polynomial_sum(
        polynomial_product({(0, 0): monomial(size, c_linear_order)}, centered, prime),
        polynomial_product({(0, 0): monomial(size, c_quadratic_order)}, centered_squared, prime),
        prime
    )
    assert quadratic_order + 2 * radius > k
    assert c_linear_order + radius >= relative_precision
    assert c_quadratic_order + 2 * radius >= relative_precision
    assert p_poly[2, 0] == monomial(size, quadratic_order)
    assert c_centered[2, 0] == monomial(size, c_quadratic_order)
    rho = series_sum(monomial(size, k), monomial(size, k + 1), prime)
    rho_power = frobenius(rho, prime)
    output_depth = len(range(0, relative_precision, prime))
    p_partials = [partial(p_poly, axis, prime) for axis in range(3)]
    for q_order in (0, relative_precision - 1):
        c_poly = polynomial_sum(
            c_centered, {(0, prime): one, (0, 1): monomial(size, q_order)}, prime
        )
        c_partials = [partial(c_poly, axis, prime) for axis in range(3)]
        for y_digits in ((0, 0), (1, 0), (0, 1), (1, prime - 1)):
            y = y_digits + (0,) * (size - 2)
            x0 = polynomial_evaluate(h, zero, y, prime)
            assert polynomial_evaluate(p_poly, x0, y, prime) == zero
            p_x, p_y, dot_p = (polynomial_evaluate(poly, x0, y, prime) for poly in p_partials)
            c_x, c_y, dot_c = (polynomial_evaluate(poly, x0, y, prime) for poly in c_partials)
            c0 = polynomial_evaluate(c_poly, x0, y, prime)
            y_dot = derivative_t(y, prime)
            assert order(p_x) == tangent_order and order(c_x) == c_linear_order
            j_base = difference_product(p_x, dot_c, c_x, dot_p, prime)
            l_value = difference_product(p_x, c_y, c_x, p_y, prime)
            strong = order(l_value) >= tangent_order + relative_precision - 1
            assert strong == (q_order == relative_precision - 1)
            images = set()
            for low in jets(prime, output_depth):
                for high in (0, 1):
                    delta = (0,) * radius + low + (high,) + (0,) * (size - radius - output_depth - 1)
                    x = series_sum(x0, delta, prime)
                    p_value = polynomial_evaluate(p_poly, x, y, prime)
                    c_value = polynomial_evaluate(c_poly, x, y, prime)
                    assert order(p_value) >= k
                    assert order(series_sum(c_value, series_negative(c0, prime), prime)) >= relative_precision
                    result = series_sum(frobenius(p_value, prime),
                                        series_negative(multiply(rho_power, c_value, prime), prime), prime)
                    if high == 0:
                        low_result = result[:bound]
                        images.add(low_result)
                    else:
                        assert result[:bound] == low_result
            assert len(images) == len(jets(prime, output_depth))
            for target in jets(prime, relative_precision):
                target += (0,) * (size - relative_precision)
                actual = multiply(rho_power, target, prime)[:bound] in images
                c_dot = derivative_t(series_sum(c0, target, prime), prime)
                differential = order(c_dot) >= relative_precision - 1
                assert actual == differential
                j_value = series_sum(j_base, multiply(p_x, derivative_t(target, prime), prime), prime)
                chain = series_sum(j_value, multiply(l_value, y_dot, prime), prime)
                assert chain[:bound] == multiply(p_x, c_dot, prime)[:bound]
                if strong:
                    assert actual == (order(j_value) >= tangent_order + relative_precision - 1)
                    counters["J alone"] += 1
                elif actual != (order(j_value) >= tangent_order + relative_precision - 1):
                    counters["L term essential"] += 1
                counters["solvable" if actual else "insoluble"] += 1
    print("chart", prime, tangent_order, radius, relative_precision, flush=True)


def failed_oscillation(prime):
    k, relative_precision = 1, 2
    cutoff = prime * k + relative_precision
    t = monomial(cutoff, 1)
    one = monomial(cutoff, 0)
    rho_power = frobenius(t, prime)
    for coefficient in (0, prime - 1):
        c0 = series_sum(one, scale(t, coefficient, prime), prime)
        roots = []
        for digit in range(prime):
            x = scale(t, digit, prime)
            c_at_x = series_sum(c0, x, prime)
            if frobenius(x, prime) == multiply(rho_power, c_at_x, prime):
                roots.append(digit)
        assert roots == ([1] if coefficient else [])
        assert bool(roots) != (order(derivative_t(c0, prime)) >= relative_precision - 1)
    print("two counterexamples without oscillation", prime, flush=True)


def packed_order(rows, thresholds, prime):
    common = max(thresholds)
    power = prime
    while power < len(rows):
        power *= prime
    size = len(rows[0])
    packed = (0,) * size
    for slot, (row, threshold) in enumerate(zip(rows, thresholds)):
        shift = slot + power * (common - threshold)
        raised = frobenius(row, power)
        term = (0,) * shift + raised[:size - shift]
        packed = series_sum(packed, term, prime)
    return order(packed), power * common


def multi_tangent_graph(prime):
    relative_precision, k = 4, 1
    thresholds = (3, 2, 3, 3, 3)
    size = 30
    one = monomial(size, 0)
    t = monomial(size, 1)
    zero = (0,) * size
    rho_power = frobenius(t, prime)
    absolute_precision = prime * k + relative_precision
    output_depth = len(range(0, relative_precision, prime))
    graph_counts = dict.fromkeys((
        "packed comparisons", "packed feasible", "graph images", "tangent 1 essential",
        "tangent 2 essential", "both tangents present"
    ), 0)
    for first_jet in ((0, 0), (1, 0), (0, 1), (1, prime - 1)):
        for second_jet in ((0, 0), (1, 0), (0, 1), (1, prime - 1)):
            y1 = first_jet + (0,) * (size - len(first_jet))
            y2 = second_jet + (0,) * (size - len(second_jet))
            # P = X - Q, Q = tY1 + Y2^2 + Y1Y2.
            q = series_sum(multiply(t, y1, prime), multiply(y2, y2, prime), prime)
            x0 = series_sum(q, multiply(y1, y2, prime), prime)
            p_dot = series_negative(y1, prime)
            p_y1 = series_negative(series_sum(t, y2, prime), prime)
            p_y2 = series_negative(series_sum(scale(y2, 2, prime), y1, prime), prime)
            for oscillation in (False, True):
                g1 = monomial(size, 3) if oscillation else multiply(monomial(size, 2), y1, prime)
                g2 = monomial(size, 2) if oscillation else multiply(t, y2, prime)
                for degree1 in (0, 3):
                    for degree2 in (0, 3):
                        ell1 = monomial(size, degree1)
                        ell2 = monomial(size, degree2)
                        d = series_sum(frobenius(y1, prime), frobenius(y2, prime), prime)
                        d = series_sum(d, multiply(ell1, y1, prime), prime)
                        d = series_sum(d, multiply(ell2, y2, prime), prime)
                        dot_d = series_sum(multiply(derivative_t(ell1, prime), y1, prime),
                                           multiply(derivative_t(ell2, prime), y2, prime), prime)
                        for base in (zero, one, t, series_negative(t, prime), monomial(size, 2)):
                            c0 = series_sum(d, base, prime)
                            dot_d_base = series_sum(dot_d, derivative_t(base, prime), prime)
                            # C = D + g1 (X-Q) + g2 (X-Q)^2.
                            c_dot = series_sum(dot_d_base, multiply(g1, p_dot, prime), prime)
                            c_y1 = series_sum(ell1, multiply(g1, p_y1, prime), prime)
                            c_y2 = series_sum(ell2, multiply(g1, p_y2, prime), prime)
                            j = difference_product(one, c_dot, g1, p_dot, prime)
                            l1 = difference_product(one, c_y1, g1, p_y1, prime)
                            l2 = difference_product(one, c_y2, g1, p_y2, prime)
                            assert (j, l1, l2) == (dot_d_base, ell1, ell2)
                            tangent1 = multiply(l1, derivative_t(y1, prime), prime)
                            tangent2 = multiply(l2, derivative_t(y2, prime), prime)
                            total = series_sum(series_sum(j, tangent1, prime), tangent2, prime)
                            assert total[:-1] == derivative_t(c0, prime)[:-1]
                            rows = (g1, g2, l1, l2, j)
                            packed, cutoff = packed_order(rows, thresholds, prime)
                            packed_feasible = packed >= cutoff
                            assert packed_feasible == all(
                                order(row) >= threshold for row, threshold in zip(rows, thresholds)
                            )
                            graph_counts["packed comparisons"] += 1
                            graph_counts["packed feasible"] += int(packed_feasible)
                            if min(order(g1) - 3, order(g2) - 2) < 0:
                                continue
                            actual = False
                            for low in jets(prime, output_depth):
                                delta = (0,) * k + low + (0,) * (size - k - output_depth)
                                x = series_sum(x0, delta, prime)
                                p_at_x = series_sum(x, series_negative(x0, prime), prime)
                                c_at_x = series_sum(c0, multiply(g1, p_at_x, prime), prime)
                                c_at_x = series_sum(c_at_x, multiply(g2, multiply(p_at_x, p_at_x, prime), prime),
                                                    prime)
                                actual |= frobenius(p_at_x, prime)[:absolute_precision] == multiply(
                                    rho_power, c_at_x, prime
                                )[:absolute_precision]
                            assert actual == (order(total) >= relative_precision - 1)
                            if min(order(l1), order(l2)) >= relative_precision - 1:
                                assert actual == packed_feasible
                            else:
                                graph_counts["tangent 1 essential"] += int(
                                    actual != (order(series_sum(j, tangent2, prime)) >= relative_precision - 1)
                                )
                                graph_counts["tangent 2 essential"] += int(
                                    actual != (order(series_sum(j, tangent1, prime)) >= relative_precision - 1)
                                )
                                graph_counts["both tangents present"] += int(
                                    order(tangent1) < relative_precision - 1
                                    and order(tangent2) < relative_precision - 1
                                )
                            graph_counts["graph images"] += 1
    assert all(graph_counts.values())
    print("multi-tangent graph", prime, graph_counts, flush=True)


def surviving_linear_chart(prime):
    # C(X,Y) has a mixed term and a unit quadratic coefficient.
    size = 13
    one = monomial(size, 0)
    t = monomial(size, 1)
    rho = series_sum(monomial(size, 2), monomial(size, 3), prime)
    c_poly = {(2, 0): one, (1, 1): one, (0, 2): t, (0, 0): t}
    c_x = partial(c_poly, 0, prime)
    comparisons = 0
    first_excluded = 0
    for y_digits in jets(prime, 2):
        y = y_digits + (0,) * (size - 2)
        center = series_sum(multiply(y, y, prime), multiply(t, y, prime), prime)
        c0 = polynomial_evaluate(c_poly, center, y, prime)
        slope = multiply(rho, polynomial_evaluate(c_x, center, y, prime), prime)
        for w_digits in jets(prime, 3):
            w = w_digits + (0,) * (size - 3)
            x = series_sum(center, multiply(rho, w, prime), prime)
            direct = series_sum(frobenius(w, prime),
                                series_negative(polynomial_evaluate(c_poly, x, y, prime), prime), prime)
            reduced = series_sum(frobenius(w, prime),
                                 series_negative(series_sum(c0, multiply(slope, w, prime), prime), prime), prime)
            assert direct[:4] == reduced[:4]
            first_excluded += int(direct[4] != reduced[4])
            comparisons += 1
    assert first_excluded
    print("surviving linear chart", prime, comparisons, "differences at next digit", first_excluded)


def implicit_linear_chart(prime):
    # P=X+X^2, C=A*P+t^2 X^2 at the zero center; k=1 and M=4.
    depth = 4
    size = depth + 2
    t = monomial(size, 1)
    t_squared = monomial(size, 2)
    comparisons = 0
    lifts = 0
    for coefficient_order in (0, 1, 2):
        a = monomial(size, coefficient_order)
        c = multiply(t, a, prime)
        full_image = set()
        low_image = set()
        for u in jets(prime, size):
            x = multiply(t, u, prime)
            x_squared = multiply(x, x, prime)
            p_value = series_sum(x, x_squared, prime)
            w = series_sum(u, multiply(t, multiply(u, u, prime), prime), prime)
            assert p_value == multiply(t, w, prime)
            perturbation = series_sum(multiply(a, p_value, prime),
                                      multiply(t_squared, x_squared, prime), prime)
            direct = series_sum(frobenius(w, prime), series_negative(perturbation, prime), prime)
            row = series_sum(frobenius(w, prime), series_negative(multiply(c, w, prime), prime), prime)
            assert direct[:depth] == row[:depth]
            # Independently enumerate the normalized additive row on every input.
            full_image.add(series_sum(frobenius(u, prime),
                                      series_negative(multiply(c, u, prime), prime), prime))
            low_image.add(direct[:depth])
            comparisons += 1
        assert {value[:depth] for value in full_image} == low_image
        if prime * (1 + coefficient_order) < (prime - 1) * depth:
            for target in low_image:
                for tail in jets(prime, size - depth):
                    assert target + tail in full_image
                    lifts += 1
    assert lifts
    print("implicit linear chart", prime, comparisons, "continued targets", lifts)


if __name__ == "__main__":
    counts = dict.fromkeys(("solvable", "insoluble", "J alone", "L term essential"), 0)
    for p in (2, 3):
        for a, r, m in ((0, 1, 4), (1, 0, 3), (2, 2, 4)):
            chart(p, a, r, m, counts)
        failed_oscillation(p)
        multi_tangent_graph(p)
        surviving_linear_chart(p)
        implicit_linear_chart(p)
    assert all(counts.values())
    print(counts)
