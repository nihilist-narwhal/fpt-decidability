"""Finite checks for the projective guards and for cancellation in a closed ball."""

from itertools import combinations_with_replacement, product


def power_mod_t_squared(x, exponent, prime):
    a, b = x
    return pow(a, exponent, prime), exponent * pow(a, exponent - 1, prime) * b % prime


def guard_check(prime):
    # Every higher perturbation vanishes modulo t². Coordinates are (constant, t).
    exponent = 3 if prime == 2 else 2
    ring = list(product(range(prime), repeat=2))
    powers = {u: power_mod_t_squared(u, exponent, prime) for u in ring}
    count = 0
    affine_solutions = 0
    for t_coord, u, z in product(ring, repeat=3):
        constant, linear = powers[t_coord]
        rhs = (constant, (linear + powers[u][0]) % prime)
        if powers[z] != rhs:
            continue
        count += 1
        if t_coord[0] == 0:
            assert u[0] == z[0] == 0
        else:
            affine_solutions += 1
    assert affine_solutions
    return count


def difference_order(x, y):
    # F₂[t] has addition given by bitwise xor.
    diff = x ^ y
    return (diff & -diff).bit_length() - 1 if diff else float("inf")


def closed_ball_check():
    # Test the simultaneous weak inequalities (including equality to a root).
    # The valuation-basis and minimal-degree statements require the written proof.
    count = 0
    strict = False
    for roots in combinations_with_replacement(range(6), 3):
        for b, z in product(range(16), repeat=2):
            original = [difference_order(b, u) for u in roots]
            if difference_order(z, b) < max(original):
                continue
            changed = [difference_order(z, u) for u in roots]
            assert all(after >= before for after, before in zip(changed, original))
            strict |= sum(changed) > sum(original)
            count += 1
    assert strict
    return count


if __name__ == "__main__":
    for p in (2, 3, 5, 7):
        print(f"p={p}: checked {guard_check(p)} homogeneous guard solutions mod t²")
    print(f"checked {closed_ball_check()} closed-ball replacements")
