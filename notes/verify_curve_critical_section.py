"""Exhaust the normal displacements for the rational critical section over F_p[t]."""


def digits(prime, depth):
    values = [()]
    for _ in range(depth):
        values = [value + (digit,) for value in values for digit in range(prime)]
    return values


def order(value):
    return next((i for i, digit in enumerate(value) if digit), len(value))


def image(value, prime, slope_order):
    result = [0] * len(value)
    for i, digit in enumerate(value):
        if prime * i < len(value):
            result[prime * i] += digit
        if slope_order + i < len(value):
            result[slope_order + i] -= digit
    return tuple(divmod(digit, prime)[1] for digit in result)


def check(prime, precision):
    # At X=Y=0 on P=X+X^2-Y, take c=t^a X+t^d and
    # C=T-t^a u X. For input W=u+e the Jacobian determinant is -t^a e.
    # T can realize any prescribed residual. The section changes it by L(e).
    small = 0
    section = 0
    outside = 0
    for d in range(precision + 1):
        if prime * d < (prime - 1) * precision:
            continue
        for a in range(precision):
            for e in digits(prime, precision):
                determinant_order = a + order(e)
                if 2 * determinant_order < precision:
                    small += 1
                elif 2 * prime * a <= (prime - 2) * precision:
                    assert not any(image(e, prime, d))
                    section += 1
                elif any(image(e, prime, d)):
                    outside += 1
    assert small and section and outside
    print(prime, precision, "smooth branch", small, "section branch", section,
          "section misses outside the bound", outside)


if __name__ == "__main__":
    for p, m in ((2, 6), (3, 6), (5, 4)):
        check(p, m)
