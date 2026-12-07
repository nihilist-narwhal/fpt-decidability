"""Check finite-offset Hensel lifts in prime-field series rings."""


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
    result = [0] * len(left)
    for i, a in enumerate(left):
        if a:
            for j, b in enumerate(right[:len(left) - i]):
                result[i + j] = residue(result[i + j] + a * b, prime)
    return tuple(result)


def order(series):
    return next((i for i, digit in enumerate(series) if digit), len(series))


def monomial(size, degree, coefficient=1):
    return tuple(coefficient if i == degree else 0 for i in range(size))


def jets(prime, length):
    result = [()]
    for _ in range(length):
        result = [jet + (digit,) for jet in result for digit in range(prime)]
    return result


def shifted(jet, degree, size):
    return (0,) * degree + jet + (0,) * (size - degree - len(jet))


def evaluate(coefficients, point, prime):
    result = (0,) * len(point)
    for coefficient in reversed(coefficients):
        result = add(multiply(result, point, prime), coefficient, prime)
    return result


def derivative(series, prime):
    return tuple(residue(i * series[i], prime) for i in range(1, len(series))) + (0,)


def check_offsets(prime, coefficients, lower, slack, sources):
    size = len(coefficients[0])
    bound = lower + slack
    derivative_order = order(coefficients[1])
    radius = bound - derivative_order
    assert radius >= 0
    assert all(
        (degree - 1) * bound > degree * derivative_order - order(coefficient)
        for degree, coefficient in enumerate(coefficients[2:], 2)
    )
    approximations = {}
    for free in jets(prime, size - bound):
        point = shifted(free, radius, size)
        image = evaluate(coefficients, point, prime)
        assert order(image) >= bound and image not in approximations
        approximations[image] = point
    assert set(approximations) == {shifted(high, bound, size) for high in jets(prime, size - bound)}

    choices = [shifted(low, lower, size) for low in jets(prime, slack)]
    comparisons = 0
    no_unshifted = 0
    for source in sources:
        assert order(source) >= lower
        accepted = []
        for offset in choices:
            residual = subtract(source, offset, prime)
            exact_lift = residual in approximations
            assert exact_lift == (order(residual) >= bound)
            if exact_lift:
                accepted.append(offset)
                point = approximations[residual]
                assert order(point) >= radius
                assert add(evaluate(coefficients, point, prime), offset, prime) == source
            comparisons += 1
        assert len(accepted) == 1
        no_unshifted += int(source not in approximations)
    return comparisons, no_unshifted, len(approximations)


def elliptic_parameter():
    prime, size, lower, slack = 3, 7, 3, 2
    zero = (0,) * size
    one = monomial(size, 0)
    t_squared = monomial(size, 2)
    coefficients = (zero, monomial(size, 2, prime - 1), zero, one)
    sources = []
    tangent_essential = 0
    for parameters in jets(prime, 3):
        y = add(one, shifted(parameters, 1, size), prime)
        y_squared = multiply(y, y, prime)
        target = subtract(one, y_squared, prime)
        x = zero
        for _ in range(size):
            x_cubed = multiply(multiply(x, x, prime), x, prime)
            x = add(target, x_cubed, prime)
        x_cubed = multiply(multiply(x, x, prime), x, prime)
        # The smooth plane cubic y^2 = x^3 - x + 1 has genus one.
        assert y_squared == add(subtract(x_cubed, x, prime), one, prime)
        assert x[0] == 0 and y[0] == 1
        source = multiply(t_squared, subtract(y, one, prime), prime)
        sources.append(source)
        bound = lower + slack
        offset = source[:bound] + (0,) * (size - bound)
        partial = subtract(multiply(derivative(t_squared, prime), subtract(y, one, prime), prime),
                           derivative(offset, prime), prime)
        tangent = multiply(t_squared, derivative(y, prime), prime)
        total = add(partial, tangent, prime)
        assert total == derivative(subtract(source, offset, prime), prime)
        assert order(total) >= bound - 1
        tangent_essential += int(order(partial) < bound - 1)
    assert tangent_essential
    print("genus-one chart", len(sources), check_offsets(prime, coefficients, lower, slack, sources),
          "variable tangent essential", tangent_essential)


def equality_shell(prime):
    lower, slack = prime, 1
    size = lower + slack + 2
    zero = (0,) * size
    coefficients = [zero] * (prime + 1)
    coefficients[1] = monomial(size, prime - 1, prime - 1)
    coefficients[prime] = monomial(size, 0)
    sources = [
        shifted(low, lower, size) for low in jets(prime, size - lower)
    ]
    assert (prime - 1) * lower == prime * order(coefficients[1])
    target = monomial(size, lower)
    for jet in jets(prime, lower + 1):
        point = shifted(jet, 0, size)
        assert evaluate(coefficients, point, prime)[:lower + 1] != target[:lower + 1]
    print("additive equality shell", prime, len(sources),
          check_offsets(prime, coefficients, lower, slack, sources))


def nonadditive_shell():
    prime, lower, slack, size = 3, 4, 2, 8
    coefficients = ((0,) * size, monomial(size, 3), monomial(size, 2), monomial(size, 1))
    assert lower == 2 * order(coefficients[1]) - order(coefficients[2])
    sources = [shifted(low, lower, size) for low in jets(prime, size - lower)]
    target = monomial(size, lower)
    for jet in jets(prime, lower + 1):
        point = shifted(jet, 0, size)
        assert evaluate(coefficients, point, prime)[:lower + 1] != target[:lower + 1]
    print("nonadditive equality shell", len(sources),
          check_offsets(prime, coefficients, lower, slack, sources))


if __name__ == "__main__":
    elliptic_parameter()
    for p in (2, 3):
        equality_shell(p)
    nonadditive_shell()
