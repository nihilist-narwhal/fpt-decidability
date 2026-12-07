"""Verify additive and ordinary Hensel factorization by residue degree."""


def digit(value, prime):
    return divmod(value, prime)[1]


def add(left, right, prime, sign=1):
    return tuple(digit(a + sign * b, prime) for a, b in zip(left, right))


def scale(value, scalar, prime):
    return tuple(digit(scalar * a, prime) for a in value)


def multiply(left, right, prime):
    result = [0] * len(left)
    for i, a in enumerate(left):
        if a:
            for j, b in enumerate(right[:len(left) - i]):
                result[i + j] = digit(result[i + j] + a * b, prime)
    return tuple(result)


def monomial(size, order, coefficient=1):
    return tuple(coefficient if i == order else 0 for i in range(size))


def jets(prime, length):
    result = [()]
    for _ in range(length):
        result = [jet + (a,) for jet in result for a in range(prime)]
    return result


def frobenius(series, prime):
    result = [0] * len(series)
    for i, a in enumerate(series):
        if i * prime >= len(series):
            break
        result[i * prime] = a
    return tuple(result)


def additive_value(poly, point, prime):
    result = (0,) * len(point)
    power = point
    for coefficient in poly:
        result = add(result, multiply(coefficient, power, prime), prime)
        power = frobenius(power, prime)
    return result


def composition(outer, inner, prime):
    result = [(0,) * len(inner[0])] * (len(inner) + len(outer) - 1)
    powers = inner
    for j, coefficient in enumerate(outer):
        for i, power in enumerate(powers):
            result[i + j] = add(result[i + j], multiply(coefficient, power, prime), prime)
        powers = [frobenius(power, prime) for power in powers]
    return result


def additive_factor(poly, s, prime):
    size = len(poly[0])
    inner = [(0,) * size] * s + [monomial(size, 0)]
    outer = [monomial(size, 0, coefficient[0]) for coefficient in poly[s:]]
    inverse = next(a for a in range(1, prime) if digit(a * outer[0][0], prime) == 1)
    jacobian_columns = 0
    for bit in range(1, size):
        composed = composition(outer, inner, prime)
        for column in range(len(poly) - 1):
            if column < s:
                trial_inner = list(inner)
                trial_inner[column] = add(trial_inner[column], monomial(size, bit), prime)
                trial = composition(outer, trial_inner, prime)
                diagonal = outer[0][0]
            else:
                trial_outer = list(outer)
                trial_outer[column - s] = add(trial_outer[column - s], monomial(size, bit), prime)
                trial = composition(trial_outer, inner, prime)
                diagonal = 1
            assert tuple(digit(a[bit] - b[bit], prime) for a, b in zip(trial, composed)) == tuple(
                diagonal if i == column else 0 for i in range(len(poly))
            )
            jacobian_columns += 1
        errors = [digit(target[bit] - actual[bit], prime) for target, actual in zip(poly, composed)]
        for i in range(s):
            inner[i] = add(inner[i], monomial(size, bit, digit(errors[i] * inverse, prime)), prime)
        for i in range(len(outer) - 1):
            outer[i] = add(outer[i], monomial(size, bit, errors[i + s]), prime)
        assert [coefficient[:bit + 1] for coefficient in composition(outer, inner, prime)] == [
            coefficient[:bit + 1] for coefficient in poly
        ]
    assert composition(outer, inner, prime) == poly
    assert all(coefficient[0] == 0 for coefficient in inner[:-1])
    return outer, inner, jacobian_columns


def outer_roots(outer, target, prime):
    size = len(target)
    roots = []
    for first in range(prime):
        root = monomial(size, 0, first)
        if additive_value(outer, root, prime)[0] != target[0]:
            continue
        for bit in range(1, size):
            variants = [add(root, monomial(size, bit, a), prime) for a in range(prime)]
            found = [value for value in variants
                     if additive_value(outer, value, prime)[:bit + 1] == target[:bit + 1]]
            assert len(found) == 1
            root = found[0]
        assert additive_value(outer, root, prime) == target
        roots.append(root)
    return roots


def compare_row(poly, outer, inner, targets, prime, precision):
    size = len(poly[0])
    points = [jet + (0,) * (size - precision) for jet in jets(prime, precision)]
    originals = set()
    inner_image = set()
    for point in points:
        inner_value = additive_value(inner, point, prime)
        actual = additive_value(poly, point, prime)
        assert additive_value(outer, inner_value, prime) == actual
        inner_image.add(inner_value[:precision])
        originals.add(actual[:precision])
    feasible = 0
    root_count = 0
    for target in targets:
        roots = outer_roots(outer, target, prime)
        actual = target[:precision] in originals
        assert actual == any(root[:precision] in inner_image for root in roots)
        feasible += int(actual)
        root_count += len(roots)
    return len(targets), feasible, root_count


def genus_one_targets(poly):
    prime = 3
    size = len(poly[0])
    one = monomial(size, 0)
    t = monomial(size, 1)
    t2 = monomial(size, 2)
    t3 = monomial(size, 3)
    targets = []
    for jet in jets(prime, 2):
        y = (1,) + jet + (0,) * (size - 3)
        target = add(one, multiply(y, y, prime), prime, -1)
        x = (0,) * size
        for _ in range(size):
            x = add(target, frobenius(x, prime), prime)
        assert add(frobenius(x, prime), x, prime, -1) == add(multiply(y, y, prime), one, prime, -1)
        targets.append(add(multiply(t, y, prime), multiply(t2, x, prime), prime))
        targets.append(add(additive_value(poly, y, prime), multiply(t3, x, prime), prime))
    return targets


def check_additive(prime):
    size, precision = 6, 3
    factor_count, jacobian_count, targets_tested, feasible, outer_exact = 0, 0, 0, 0, 0
    for e in (2, 3, 4):
        for s in range(1, e + 1):
            for seed in (0, 1, 2):
                poly = []
                for i in range(e):
                    first = 0 if i < s else (1 + digit(seed, prime - 1) if i == s else digit(seed + i, prime))
                    rest = tuple(digit(seed * (j + 1) + i * j + j * j + 1, prime)
                                 for j in range(1, size))
                    poly.append((first,) + rest)
                poly.append(monomial(size, 0))
                outer, inner, columns = additive_factor(poly, s, prime)
                assert len(inner) == s + 1 and len(outer) == e - s + 1
                jacobian_count += columns
                factor_count += 1
                targets = [jet + (0,) * (size - precision) for jet in jets(prime, precision)]
                checked, yes, roots = compare_row(poly, outer, inner, targets, prime, precision)
                targets_tested += checked
                feasible += yes
                outer_exact += roots
                if prime == 3 and (e, s, seed) == (4, 2, 1):
                    counts = compare_row(poly, outer, inner, genus_one_targets(poly), prime, precision)
                    assert counts == (18, 9, 18)
                    print("genus-one row targets", counts)
    assert 0 < feasible < targets_tested
    print("additive", prime, "factorizations", factor_count, "Jacobian columns", jacobian_count,
          "targets", targets_tested, "feasible", feasible, "outer roots", outer_exact)


def ordinary_value(poly, point, prime):
    result = (0,) * len(point)
    for coefficient in reversed(poly):
        result = add(multiply(result, point, prime), coefficient, prime)
    return result


def ordinary_product(left, right, prime):
    result = [(0,) * len(left[0])] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] = add(result[i + j], multiply(a, b, prime), prime)
    return result


def check_ordinary_double_root():
    prime, size = 2, 6
    zero, one = (0,) * size, monomial(size, 0)
    t = monomial(size, 1)
    poly = [t, t, add(add(one, t, prime), monomial(size, 3), prime), one]
    left, right = [zero, zero, one], [one, one]
    trials = 0
    for bit in range(1, size):
        matches = []
        for first, second, third in jets(prime, 3):
            a = [add(left[0], monomial(size, bit, first), prime),
                 add(left[1], monomial(size, bit, second), prime), one]
            b = [add(right[0], monomial(size, bit, third), prime), one]
            product = ordinary_product(a, b, prime)
            if [value[:bit + 1] for value in product] == [value[:bit + 1] for value in poly]:
                matches.append((a, b))
            trials += 1
        assert len(matches) == 1
        left, right = matches[0]
    assert ordinary_product(left, right, prime) == poly
    points = 0
    for w in jets(prime, size):
        active, unit = (right, left) if w[0] else (left, right)
        value = ordinary_value(unit, w, prime)
        assert value[0] == 1
        product = ordinary_value(poly, w, prime)
        low_degree = ordinary_value(active, w, prime)
        for precision in range(1, size + 1):
            assert any(product[:precision]) == any(low_degree[:precision])
        points += 1
    print("ordinary coprime lift", trials, "correction choices", points, "residue-branch points")


if __name__ == "__main__":
    for p in (2, 3):
        check_additive(p)
    check_ordinary_double_root()
