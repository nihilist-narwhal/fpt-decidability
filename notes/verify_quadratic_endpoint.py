"""Independent binary-series image checks for the rational resonance adjoint."""


def product(left, right, mask):
    answer = 0
    while right:
        bit = right & -right
        answer ^= left << (bit.bit_length() - 1)
        right ^= bit
    return answer & mask


def square(series, mask):
    return product(series, series, mask)


def inverse_unit(series, mask):
    result = 1
    power = series ^ 1
    while power:
        result ^= power
        power = product(power, series ^ 1, mask)
    return result


def order(series, cutoff):
    if not series:
        return cutoff
    return (series & -series).bit_length() - 1


def image(square_coefficient, linear_coefficient, width, mask):
    outputs = set()
    for variable in range(1 << width):
        outputs.add(
            product(square_coefficient, square(variable, mask), mask)
            ^ product(linear_coefficient, variable, mask)
        )
    return outputs


def endpoint_mask(a, d, gamma, mask):
    full_mask = (1 << (2 * gamma)) - 1
    discriminant = square(d, full_mask) ^ (square(a, full_mask) << 1)
    assert order(discriminant, 2 * gamma) == gamma
    return inverse_unit((discriminant >> gamma) & mask, mask)


def check_finite_images(half, ell):
    gamma = 2 * half
    mask = (1 << gamma) - 1
    checks = 0
    channels = 0
    for base in range(8):
        a = (1 ^ (base << 1)) << half
        d = (1 ^ (base << 2)) << half
        b = (1 ^ (base << 1)) << ell
        c = product(b, d, mask)
        inverse = endpoint_mask(a, d, gamma, mask)
        z_values = image(1, a, half, mask)
        w_values = image(square(b, mask) << 1, c, half - ell, mask)
        pair_image = {z ^ w for z in z_values for w in w_values}

        height = 1 << (gamma - 1)
        for target in range(0, 1 << gamma, 1 << (2 * ell)):
            endpoint = product(target, inverse, mask) & height
            assert (target in pair_image) == (endpoint == 0)
            checks += 1

        q_even = 1 << ell
        q_odd = (1 ^ (base << 1)) << ell
        q_square = square(q_even, mask) ^ (square(q_odd, mask) << 1)
        cancelling_linear = product(q_even, a, mask) ^ product(q_odd, d, mask)
        for perturbation in (0, height):
            q_linear = cancelling_linear ^ perturbation
            q_image = image(q_square, q_linear, half - ell, mask)
            endpoint_bits = {bool(product(value, inverse, mask) & height) for value in q_image}
            assert endpoint_bits == ({False, True} if perturbation else {False})
            augmented = {value ^ extra for value in pair_image for extra in q_image}
            for target in range(0, 1 << gamma, 1 << (2 * ell)):
                assert (target in augmented) == (bool(perturbation) or target in pair_image)
                channels += 1
    return checks, channels


def check_jet(half, ell):
    gamma = 2 * half
    sigma = 2 * ell
    cutoff = 2 * gamma
    full_mask = (1 << cutoff) - 1
    mask = (1 << gamma) - 1
    delta = -divmod(sigma - gamma, 2)[0]
    shift = -divmod(-delta, 2)[0]
    normal_a = 3 << half
    normal_d = 5 << half
    slope_a = 5 << (half + shift)
    slope_d = 3 << (half + shift)
    constant_denominator = endpoint_mask(normal_a, normal_d, gamma, mask)
    quadratic_denominator = (square(slope_d, full_mask) ^ (square(slope_a, full_mask) << 1)) >> gamma
    denominator_slope = product(quadratic_denominator, constant_denominator, mask)
    assert order(denominator_slope, gamma) >= delta
    occurrence = {True: 0, False: 0}
    checks = 0
    for numerator in range(16):
        for slope in range(16):
            constant = numerator << sigma
            linear = slope << (sigma + delta)
            jet_0 = product(constant, constant_denominator, mask)
            jet_1 = product(linear, constant_denominator, mask)
            jet_2 = product(jet_0, denominator_slope, mask)

            # Cartier adjoint of the top-bit functional after shifting by t^-gamma.
            adjoint = jet_1
            for exponent in range(0, gamma - 1, 2):
                if jet_2 & (1 << (exponent + 1)):
                    adjoint ^= 1 << (half + divmod(exponent, 2)[0])
            active = bool(adjoint)
            assert not active or order(adjoint, gamma) < gamma
            occurrence[active] += 1

            for base in range(32):
                a = normal_a ^ product(slope_a, base, full_mask)
                d = normal_d ^ product(slope_d, base, full_mask)
                numerator_at_base = constant ^ product(linear, base, mask)
                inverse = endpoint_mask(a, d, gamma, mask)
                rational = product(numerator_at_base, inverse, mask)
                jet = jet_0 ^ product(jet_1, base, mask) ^ product(jet_2, square(base, mask), mask)
                assert rational == jet
                variation = rational ^ jet_0 ^ product(adjoint, base, mask)
                assert not variation & (1 << (gamma - 1))
                checks += 1

            initial = (jet_0 >> (gamma - 1)) & 1
            if active:
                pivot = 1 << (gamma - 1 - order(adjoint, gamma))
                observed = jet_0 ^ product(jet_1, pivot, mask) ^ product(jet_2, square(pivot, mask), mask)
                assert ((observed >> (gamma - 1)) & 1) != initial
    return checks, occurrence[False], occurrence[True]


def higher_channel(odd_square, linear, higher, variable, mask):
    variable_squared = square(variable, mask)
    answer = product(odd_square, variable_squared, mask) ^ product(linear, variable, mask)
    variable_power = variable_squared
    for coefficient in higher:
        variable_power = product(variable_power, variable, mask)
        answer ^= product(coefficient, variable_power, mask)
    return answer


def check_hensel_channel(m, ell, base):
    lam = 1 + 2 * ell
    boundary = divmod(m + lam, 2)[0]
    cutoff = m + 1
    precision = cutoff + 5
    mask = (1 << precision) - 1
    low_mask = (1 << cutoff) - 1
    a = (1 ^ (base << 1)) << (divmod(m, 2)[0] + 1)
    b = (1 ^ (base << 1)) << ell
    odd_square = square(b, mask) << 1
    higher = (
        (1 ^ base) << (boundary + 1),
        1 << (lam + 1),
        (3 ^ (base << 1)) << (boundary + 1),
        1 << (lam + 2),
    )
    z_width = divmod(m, 2)[0] + 1
    z_values = [
        square(z, mask) ^ product(a, z, mask)
        for z in range(1 << z_width)
    ]
    boundary_hits = 0
    lower_hits = 0
    surviving_higher = 0
    for depth in (boundary - 1, boundary):
        c = (1 ^ (base << 1)) << depth
        w_width = max(cutoff - depth, -divmod(lam - cutoff, 2)[0])
        # Each pair determines exactly one matching low target. Traverse every
        # high continuation of that target across the five extra digits.
        for w in range(1 << w_width):
            value = higher_channel(odd_square, c, higher, w, mask)
            pure_value = product(odd_square, square(w, mask), mask) ^ product(c, w, mask)
            if (value ^ pure_value) & low_mask:
                surviving_higher += 1
            lifted_values = {w: value}
            for z_value in z_values:
                low_target = (z_value ^ value) & low_mask
                for high_target in range(1 << (precision - cutoff)):
                    target = low_target ^ (high_target << cutoff)
                    lifted = w
                    residual = target ^ z_value ^ value
                    assert not residual & low_mask
                    for digit in range(cutoff, precision):
                        if residual & (1 << digit):
                            lifted ^= 1 << (digit - depth)
                            if lifted not in lifted_values:
                                lifted_values[lifted] = higher_channel(odd_square, c, higher, lifted, mask)
                            residual = target ^ z_value ^ lifted_values[lifted]
                        assert not residual & ((1 << (digit + 1)) - 1)
                    if 2 * depth == m + lam:
                        boundary_hits += 1
                    else:
                        lower_hits += 1

    odd_mask = 0
    for digit in range(lam, cutoff, 2):
        odd_mask |= 1 << digit
    deep_c = (1 ^ (base << 1)) << (boundary + 1)
    deep_width = -divmod(lam - cutoff, 2)[0]
    scalar_image = {
        higher_channel(odd_square, deep_c, higher, w, low_mask) & odd_mask
        for w in range(1 << deep_width)
    }
    all_odd_targets = {
        target for target in range(1 << cutoff) if target & odd_mask == target
    }
    assert scalar_image == all_odd_targets
    return boundary_hits, lower_hits, surviving_higher, len(scalar_image)


if __name__ == "__main__":
    for half_exponent, ball_exponent in ((2, 0), (3, 0), (3, 1), (4, 0), (4, 2), (5, 1), (6, 3)):
        pair_checks, channel_checks = check_finite_images(half_exponent, ball_exponent)
        profiles, constant, active = check_jet(half_exponent, ball_exponent)
        print(
            f"m={2 * half_exponent - 1} ell={ball_exponent} pair_targets={pair_checks} "
            f"augmented_targets={channel_checks} jet_values={profiles} "
            f"constant_jets={constant} active_jets={active}"
        )

    for threshold, ball_exponent in ((3, 0), (5, 0), (5, 1), (6, 1), (7, 1), (7, 2)):
        totals = [0, 0, 0, 0]
        for base in (0, 1, 3):
            for index, count in enumerate(check_hensel_channel(threshold, ball_exponent, base)):
                totals[index] += count
        boundary, lower, nonlinear, scalar = totals
        print(
            f"m={threshold} ell={ball_exponent} boundary_lifts={boundary} "
            f"lower_lifts={lower} nonlinear_inputs={nonlinear} deep_scalar_targets={scalar}"
        )
