"""Exact arithmetic for the examples in LATER_PROOF_STRESS_TEST.md."""


def check_elliptic_quotient_data():
    prime = 29
    point = (0, 6)
    assert (4 + 27 * 7**2) % prime
    assert (point[1]**2 - point[0]**3 - point[0] - 7) % prime == 0

    def add_point(left):
        if left is None:
            return point
        x, y = left
        if x == point[0] and (y + point[1]) % prime == 0:
            return None
        if left == point:
            slope = (3 * x**2 + 1) * pow(2 * y, -1, prime)
        else:
            slope = (point[1] - y) * pow(point[0] - x, -1, prime)
        new_x = (slope**2 - x - point[0]) % prime
        return new_x, (slope * (x - new_x) - y) % prime

    multiple = None
    for n in range(1, 8):
        multiple = add_point(multiple)
        assert (multiple is None) == (n == 7)
        assert (pow(7, n, prime) == 1) == (n == 7)


def check_fork():
    weights = (6, 3, 5, 4, 2)
    neighbors = ((1, 2, 3), (0,), (0,), (0, 4), (3,))
    defects = [2 * weight - sum(weights[j] for j in adjacent)
               for weight, adjacent in zip(weights, neighbors)]
    assert defects == [0, 0, 4, 0, 0] and max(weights) > weights[2]


def check_cubic_residue_point():
    # F_8 in the basis 1, a, a^2 with a^3=a+1, using binary coefficients.
    def multiply(left, right):
        product = 0
        while right:
            if right & 1:
                product ^= left
            right >>= 1
            left <<= 1
            if left & 8:
                left ^= 0b1011
        return product

    x = 2
    y = multiply(x, x)
    numerator = y ^ x
    denominator_root = numerator ^ 1
    denominator = multiply(multiply(denominator_root, denominator_root),
                           denominator_root)
    assert denominator
    assert multiply(multiply(y, y) ^ y ^ 1, denominator) == numerator
    for x in (0, 1):
        assert (x*x ^ x) == 0
    assert all((y*y ^ y) != 1 for y in (0, 1))


def check_projection_equations():
    # Use F_p[r]/(r^2-r-1) at p=2,3 where r has nontrivial Frobenius.
    for prime in (2, 3):
        elements = [(i, j) for i in range(prime) for j in range(prime)]
        zero, one = (0, 0), (1, 0)

        def add(*terms):
            return tuple(sum(entries) % prime for entries in zip(*terms))

        def neg(term):
            return tuple(-entry % prime for entry in term)

        def mul(left, right):
            a, b = left
            c, d = right
            return ((a*c + b*d) % prime, (a*d + b*c + b*d) % prime)

        def power(term, exponent):
            result = one
            for _ in range(exponent):
                result = mul(result, term)
            return result

        for s in elements[1:]:
            sp = power(s, prime)
            for z in elements:
                u = mul(s, z)
                for v in elements:
                    for y in elements:
                        affine = add(mul(sp, mul(v, power(z, prime))),
                                     neg(mul(sp, z)), neg(y),
                                     mul(s, power(v, prime)),
                                     mul(s, power(y, prime + 1)))
                        retained = add(mul(v, power(u, prime)),
                                       neg(mul(power(s, prime - 1), u)),
                                       neg(y), mul(s, power(v, prime)),
                                       mul(s, power(y, prime + 1)))
                        assert affine == retained
                    # Translating X by h changes the second projection
                    # equation by u^p h + s h^p, with no mixed terms.
                    h = (0, 1)
                    delta = add(mul(power(u, prime), h),
                                mul(s, add(power(add(v, h), prime),
                                           neg(power(v, prime)))))
                    assert delta == add(mul(power(u, prime), h),
                                        mul(s, power(h, prime)))
        assert power((0, 1), prime) not in (zero, (0, 1))


if __name__ == "__main__":
    for check in (check_elliptic_quotient_data, check_fork,
                  check_cubic_residue_point, check_projection_equations):
        check()
        print(f"PASS {check.__name__}")
