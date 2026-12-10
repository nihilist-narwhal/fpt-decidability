"""Check the additive and normalized rational identities over finite fields."""


def example_checks():
    # F_16 = F_2[a]/(a^4+a+1). Encoding uses binary coefficients.
    def multiply(x, y):
        value = 0
        while y:
            if y & 1:
                value ^= x
            y >>= 1
            x <<= 1
            if x & 16:
                x ^= 0b10011
        return value

    def power(x, n):
        value = 1
        for _ in range(n):
            value = multiply(value, x)
        return value

    def denominator(z, x):
        return multiply(multiply(z, z ^ 1), z ^ x)

    t = 2
    d = power(t, 2) ^ t
    g = 1 ^ t
    for r in range(16):
        p = power(r, 2) ^ r
        q = power(r, 2) ^ multiply(t, r)
        assert power(p, 2) ^ multiply(d, p) == power(q, 2) ^ multiply(g, q)
        assert p ^ q == multiply(g, r)
    checked = 0
    for s in range(1, 16):
        s4 = power(s, 4)
        for x in range(2, 16):
            for u in range(16):
                den = denominator(u, x)
                if not den:
                    continue
                scaled = multiply(s4, u)
                scaled_den = multiply(multiply(scaled, scaled ^ s4),
                                      scaled ^ multiply(s4, x))
                assert scaled_den == multiply(power(s, 12), den)
                # Test s^4 (U+s^M/den) after clearing the scaled denominator.
                for m in (1, 2, 5):
                    value = multiply(s4, u ^ multiply(power(s, m), power(den, 14)))
                    assert multiply(value ^ scaled, scaled_den) == power(s, m + 16)
                checked += 1
    annulus_cases = 0
    for e, b, separation in ((2, 3, 4), (7, 1, 6), (8, 11, 13)):
        e_inv = power(e, 14)
        b_inv = power(b, 14)
        scale = multiply(power(e_inv, 2), power(b_inv, 2))
        for x in range(16):
            for displacement in range(16):
                u = x ^ multiply(e, displacement)
                moving_pole = x ^ multiply(separation, power(x, 2))
                native_den = multiply(denominator(u, x), u ^ moving_pole)
                moving_part = displacement ^ multiply(multiply(separation, e_inv), power(x, 2))
                normalized_den = multiply(multiply(u, u ^ 1), multiply(displacement, moving_part))
                for normalized_y in (0, 1, t, g):
                    y = multiply(b, normalized_y)
                    native_diff = power(y, 2) ^ multiply(g, y) ^ u
                    normalized_diff = (power(normalized_y, 2) ^
                                       multiply(multiply(g, b_inv), normalized_y) ^
                                       multiply(power(b_inv, 2), u))
                    assert multiply(multiply(native_den, native_diff), scale) == multiply(normalized_den, normalized_diff)
                    annulus_cases += 1
    balanced_cases = 0
    for k, e in ((2, 5), (7, 11), (3, 9)):
        a = multiply(e, k)
        for u in range(1, 16):
            for v in range(1, 16):
                x = u ^ multiply(e, v)
                u_inv, v_inv = power(u, 14), power(v, 14)
                first = 1 ^ multiply(a, u_inv)
                second = 1 ^ multiply(multiply(g, k), multiply(x, v_inv))
                for t_value in range(1, 16):
                    q = multiply(multiply(u, v), t_value)
                    outer = multiply(u, u ^ a)
                    inner = multiply(v, v ^ multiply(multiply(g, k), x))
                    y_factor = power(t_value, 2) ^ multiply(multiply(g, k), t_value) ^ multiply(power(k, 2), u)
                    native = multiply(multiply(outer, inner), y_factor)
                    middle = power(q, 2) ^ multiply(multiply(g, k), multiply(multiply(u, v), q))
                    middle ^= multiply(power(k, 2), multiply(power(u, 3), power(v, 2)))
                    assert native == multiply(multiply(first, second), middle)
                    # The coefficient at k in the normalized discrepancy,
                    # with a and k*e zero modulo k^2.
                    assert multiply(g, multiply(u, v ^ v_inv)) == multiply(
                        g, multiply(u, multiply(power(v ^ 1, 2), v_inv)))
                    balanced_cases += 1
    print(f"Checked {balanced_cases} double-cluster product identities")
    print(f"Checked {annulus_cases} moving-base annulus identities")
    print(f"Checked both additive maps and {checked} normalized denominator cases")


if __name__ == "__main__":
    example_checks()
