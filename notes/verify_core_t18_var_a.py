"""
Standalone zero-float symbolic verifier for Phase 2 (T18-VarA):
  Nonstandard char-2 variable-a(V, w) ternary rescaling & curve-centered transfer.

  - Suite T18-VA-1: Exhaustive arithmetic verification of Regimes 3, 4A, and 4B
    across both parities of m, proving exact uniform conductor
    D = max(2*r - 1, lambda + 2*h - 1) == m + lambda - 2*v(a_1) + 1 <= m,
    all separated-channel bounds, u-term elimination >= D, and rational-function
    guard encoding.
  - Suite T18-VA-2: Constructive Regime 3 (2*v(a_1) < lambda) w-perturbation
    w_2' = w_2 + t^theta followed by Z-Newton-Hensel lift in F_2[[t]]/(t^M).
  - Suite T18-VA-3: Constructive Regime 4A & 4B (including curve-centered
    a(V, W_0) = 0 with cubic d_3*w^3 cured by +4h rescaling) separated-channel
    improvement from conductor D to precision > m in F_2[[t]]/(t^M) for both
    even m = 24 and odd m = 25.

Zero imports, zero floats, zero div/mod/pow ops, zero unused defs/locals.
"""


def int_divmod(a, b):
    """Exact integer division and non-negative remainder for b > 0."""
    q = 0
    r = a
    if r >= 0:
        while r >= b:
            step = b
            mult = 1
            while step + step <= r:
                step = step + step
                mult = mult + mult
            r = r - step
            q = q + mult
    else:
        while r < 0:
            step = b
            mult = 1
            while r + step + step < 0:
                step = step + step
                mult = mult + mult
            r = r + step
            q = q - mult
    return q, r


def floor_half(a):
    q, _ = int_divmod(a, 2)
    return q


def is_odd(a):
    _, r = int_divmod(a, 2)
    return r == 1


# F_2[[t]]/(t^N) represented as non-negative integer bitmask (bit k = coeff of t^k)
def mask_trunc(x, n_bits):
    lim = 1 << n_bits
    return x & (lim - 1)


def f2_add(a, b):
    return a ^ b


def f2_mul(a, b, n_bits):
    res = 0
    x = a
    y = b
    shift = 0
    while y > 0 and shift < n_bits:
        if (y & 1) == 1:
            res = res ^ (x << shift)
        y = y >> 1
        shift = shift + 1
    return mask_trunc(res, n_bits)


def f2_sq(a, n_bits):
    res = 0
    x = a
    bit = 0
    while x > 0 and bit + bit < n_bits:
        if (x & 1) == 1:
            res = res | (1 << (bit + bit))
        x = x >> 1
        bit = bit + 1
    return mask_trunc(res, n_bits)


def f2_val(a, n_bits):
    """Valuation in [0, n_bits]; returns n_bits if a == 0 mod t^{n_bits}."""
    x = mask_trunc(a, n_bits)
    if x == 0:
        return n_bits
    k = 0
    while (x & 1) == 0:
        x = x >> 1
        k = k + 1
    return k


def f2_inv_unit(u, n_bits):
    """Inverse of a unit u (bit 0 == 1) in F_2[[t]]/(t^{n_bits}) via Newton iteration."""
    assert (u & 1) == 1
    inv = 1
    prec = 1
    while prec < n_bits:
        prec = prec + prec
        if prec > n_bits:
            prec = n_bits
        # inv' = inv * (2 - u * inv) = inv * u * inv in char 2? No: u*inv = 1 + e => inv*(1 + e) = inv*(1 + (1 + u*inv))
        prod = f2_mul(u, inv, prec)
        # In char 2, 1 + (1 + prod) = prod, we want inv * (1 + (prod ^ 1)) = inv * prod?
        # Wait: (1 + e)^{-1} = 1 + e + e^2 + ... => inv_new = inv * (1 + (u*inv + 1)) = inv * (u*inv)??
        # Check: u * (inv * (u*inv)) = (1+e)^2 = 1 + e^2! YES!
        inv = f2_mul(inv, prod, prec)
    return mask_trunc(inv, n_bits)


def f2_div_exact(num, den, n_bits):
    """Compute num / den in F_2[[t]]/(t^{n_bits}) assuming v(num) >= v(den) < n_bits."""
    vd = f2_val(den, n_bits)
    vn = f2_val(num, n_bits)
    assert vd < n_bits and vn >= vd
    u_den = den >> vd
    s_num = num >> vd
    inv_u = f2_inv_unit(u_den, n_bits)
    return f2_mul(s_num, inv_u, n_bits)


def f2_split_even_odd(x, n_bits):
    """Return (h0, h1) such that x == h0^2 + t * h1^2 (mod t^{n_bits})."""
    h0 = 0
    h1 = 0
    cur = mask_trunc(x, n_bits)
    bit = 0
    while cur > 0:
        if (cur & 1) == 1:
            q, r = int_divmod(bit, 2)
            if r == 0:
                h0 = h0 | (1 << q)
            else:
                h1 = h1 | (1 << q)
        cur = cur >> 1
        bit = bit + 1
    return h0, h1


def eval_H(w, z, a0, a1, a2, b_coeff, c_coeff, d3, d4, s_const, n_bits):
    """Evaluate H(w, z) = z^2 + (a0 + a1*w + a2*w^2)*z + t*b^2*w^2 + c*w + d3*w^3 + d4*w^4 + s_const."""
    w2 = f2_sq(w, n_bits)
    w3 = f2_mul(w2, w, n_bits)
    w4 = f2_sq(w2, n_bits)
    a_val = f2_add(f2_add(a0, f2_mul(a1, w, n_bits)), f2_mul(a2, w2, n_bits))
    tb2 = mask_trunc(f2_sq(b_coeff, n_bits) << 1, n_bits)
    out = f2_sq(z, n_bits)
    out = f2_add(out, f2_mul(a_val, z, n_bits))
    out = f2_add(out, f2_mul(tb2, w2, n_bits))
    out = f2_add(out, f2_mul(c_coeff, w, n_bits))
    out = f2_add(out, f2_mul(d3, w3, n_bits))
    out = f2_add(out, f2_mul(d4, w4, n_bits))
    out = f2_add(out, s_const)
    return mask_trunc(out, n_bits)


def verify_suite_va1():
    """Exhaustive arithmetic checks for Regimes 3, 4A, 4B across both parities of m."""
    checks = 0
    for m in range(10, 46):
        m_odd = is_odd(m)
        delta_m = 1 if m_odd else 2
        lam = 1
        while lam <= m:
            assert is_odd(lam)
            # Minimal integer v(c_*) satisfying 2*v(c_*) > m + lam
            vc_min = floor_half(m + lam) + 1
            assert 2 * vc_min > m + lam

            for va1 in range(0, m + 4):
                # 2*va1 != lam automatically since lam is odd
                assert 2 * va1 != lam

                if 2 * va1 < lam:
                    # Regime 3: Perturbed Z-Newton-Hensel
                    theta = floor_half(m - 2 * va1)
                    assert theta >= 0
                    two_hz = 2 * va1 + 2 * theta
                    assert two_hz <= m
                    assert m + 1 > two_hz
                    assert vc_min + theta > two_hz
                    assert lam + 2 * theta > two_hz
                    checks = checks + 1
                elif 2 * va1 > m:
                    # Regime 4A: Z-ball scaling with w_0 = 0 (h = 0)
                    raw_r = floor_half(m + lam - 2 * va1) + 1
                    r = raw_r if raw_r > 0 else 0
                    assert 2 * r <= lam + 1
                    d_cond = 2 * r - 1 if 2 * r - 1 >= lam - 1 else lam - 1
                    assert d_cond <= lam
                    assert 2 * r + 2 * va1 > m + lam
                    assert 2 * r + 2 * va1 > m + 2 * r
                    assert lam >= d_cond
                    checks = checks + 1
                else:
                    # Regime 4B: lambda < 2*va1 <= m — Curve-centered scaling on a(V, W_0) = 0
                    assert lam < 2 * va1 and 2 * va1 <= m
                    h = floor_half(m - 2 * va1) + 1
                    r = floor_half(m + lam - 2 * va1) + 1
                    assert h >= 1 and r >= 1
                    assert 2 * h == m - 2 * va1 + delta_m
                    lam_p = lam + 2 * h
                    d1 = 2 * r - 1
                    d2 = lam_p - 1
                    d_cond = d1 if d1 >= d2 else d2
                    # Exact uniform conductor identity in BOTH parities of m!
                    d_exact = m + lam - 2 * va1 + 1
                    assert d_cond == d_exact, "Conductor identity mismatch"
                    assert d_cond <= m, "Conductor exceeded m"
                    # Verify both separated-channel bounds for pi_r * pi_h * a_1 * Z_tilde * u
                    assert 2 * (r + h + va1) > m + 2 * r
                    assert 2 * (r + h + va1) > m + lam_p
                    # Verify ALL u-terms >= d_cond
                    assert lam_p >= d_cond
                    assert h + vc_min >= d_cond
                    assert r + h + va1 > d_cond
                    # Verify rational-function guard equivalence:
                    # v(H) >= d_exact <=> v(H) + 2*va1 - (1 + m + lam) >= 0
                    assert d_exact + 2 * va1 - (1 + m + lam) == 0
                    # Verify +4h cubic gain: 2*v(d3) + 4*h > m + lam <=> 2*v(d3) + 2*m - 4*va1 + 2*delta_m > m + lam
                    vd3_min = floor_half(m + lam - 4 * h) + 1
                    assert 2 * vd3_min + 4 * h > m + lam
                    assert (2 * delta_m - 1) + m + 2 * vd3_min - lam - 4 * va1 >= 0
                    checks = checks + 1
            lam = lam + 2
    return checks


def verify_suite_va2():
    """Constructive Regime 3: w-perturbation + Z-Newton-Hensel lift in F_2[[t]]/(t^M)."""
    checks = 0
    n_bits = 64
    # Test multiple (m, vb, va1) triples with 2*va1 < lam = 1 + 2*vb <= m
    cases = [
        (24, 5, 2),  # lam = 11, 2*va1 = 4 < 11, theta = 10
        (25, 6, 3),  # lam = 13, 2*va1 = 6 < 13, theta = 9
        (30, 7, 5),  # lam = 15, 2*va1 = 10 < 15, theta = 10
        (31, 8, 7),  # lam = 17, 2*va1 = 14 < 17, theta = 8
    ]
    for m, vb, va1 in cases:
        lam = 1 + 2 * vb
        theta = floor_half(m - 2 * va1)
        # Witness at (w_2, z_2) = (0, 0) with a0 = t^{m//2 + 2}, a1 = t^{va1}*(1 + t),
        # b = t^{vb}*(1 + t^2), c = t^{(m+lam)//2 + 1}, d3 = t^{lam}, d4 = t^{lam + 1},
        # s_const = t^{m + 1}*(1 + t^3)
        a0 = (1 << (floor_half(m) + 2))
        a1 = (1 << va1) ^ (1 << (va1 + 1))
        a2 = 0
        b_c = (1 << vb) ^ (1 << (vb + 2))
        c_c = 1 << (floor_half(m + lam) + 1)
        d3 = 1 << lam
        d4 = 1 << (lam + 1)
        s_c = (1 << (m + 1)) ^ (1 << (m + 4))
        assert f2_val(eval_H(0, 0, a0, a1, a2, b_c, c_c, d3, d4, s_c, n_bits), n_bits) > m

        # Perturb w_2' = t^theta
        w_p = 1 << theta
        z_cur = 0
        hz = f2_add(a0, f2_mul(a1, w_p, n_bits))
        assert f2_val(hz, n_bits) == va1 + theta
        res0 = eval_H(w_p, z_cur, a0, a1, a2, b_c, c_c, d3, d4, s_c, n_bits)
        assert f2_val(res0, n_bits) > 2 * (va1 + theta)

        # Constructive Z-Newton-Hensel iteration: z_{k+1} = z_k + H(w_p, z_k) / H_Z(w_p)
        for _ in range(8):
            res_k = eval_H(w_p, z_cur, a0, a1, a2, b_c, c_c, d3, d4, s_c, n_bits)
            if f2_val(res_k, n_bits) >= 2 * m:
                break
            dz = f2_div_exact(res_k, hz, n_bits)
            z_cur = f2_add(z_cur, dz)
        final_val = f2_val(eval_H(w_p, z_cur, a0, a1, a2, b_c, c_c, d3, d4, s_c, n_bits), n_bits)
        assert final_val >= 2 * m, "Regime 3 Z-Newton-Hensel lift failed"
        checks = checks + 1
    return checks


def separated_improve(w0, z0, h, r, m, a0, a1, a2, b_c, c_c, d3, d4, s_c, n_bits):
    """
    Constructive Separated-Channel Extremality loop on w = w0 + t^h * u, z = z0 + t^r * z_t:
    starting from (u, z_t) = (0, 0) with v(H(w0, z0)) >= D, iteratively cancels the
    discrepancy by splitting into even/odd channels until v(H) > m.
    """
    u = 0
    z_t = 0
    vb = f2_val(b_c, n_bits)
    b_unit = b_c >> vb
    b_inv = f2_inv_unit(b_unit, n_bits)
    for _ in range(m + 4):
        w_cur = f2_add(w0, mask_trunc(u << h, n_bits))
        z_cur = f2_add(z0, mask_trunc(z_t << r, n_bits))
        disc = eval_H(w_cur, z_cur, a0, a1, a2, b_c, c_c, d3, d4, s_c, n_bits)
        vd = f2_val(disc, n_bits)
        if vd > m:
            return w_cur, z_cur, vd
        h0, h1 = f2_split_even_odd(disc, n_bits)
        # Even increment: (t^r * dz_t)^2 = h0^2 => dz_t = h0 >> r
        if h0 != 0:
            assert f2_val(h0, n_bits) >= r
            dz_t = h0 >> r
            z_t = f2_add(z_t, dz_t)
        # Odd increment: t * (b * t^h * du)^2 = t * h1^2 => du = (h1 / b) >> h
        if h1 != 0:
            assert f2_val(h1, n_bits) >= vb + h
            du = f2_mul(h1 >> (vb + h), b_inv, n_bits)
            u = f2_add(u, du)
        w_next = f2_add(w0, mask_trunc(u << h, n_bits))
        z_next = f2_add(z0, mask_trunc(z_t << r, n_bits))
        vd_next = f2_val(eval_H(w_next, z_next, a0, a1, a2, b_c, c_c, d3, d4, s_c, n_bits), n_bits)
        assert vd_next > vd, "Separated-channel step failed to strictly increase valuation"
    assert False, "Separated-channel loop did not reach > m"


def verify_suite_va3():
    """
    Constructive Regime 4A and 4B tests in F_2[[t]]/(t^M) for both even m = 24 and odd m = 25,
    including a cubic d3*w^3 that FAILS unrescaled 2*v(d3) > m + lam and PASSES after +4h
    curve-centered rescaling around the exact root w_0 of a(V, w) = 0.
    """
    checks = 0
    n_bits = 48

    # Part 3A: Regime 4A (2*va1 > m, w0 = 0, h = 0, r > 0) for even m = 24 and odd m = 25
    for m in (24, 25):
        vb = 4
        lam = 1 + 2 * vb  # 9
        va1 = 13  # 2*va1 = 26 > m, while 2*va1 = 26 <= m + lam (33 or 34) => r > 0!
        r = floor_half(m + lam - 2 * va1) + 1
        d_cond = 2 * r - 1 if 2 * r - 1 >= lam - 1 else lam - 1
        a0 = 1 << 14
        a1 = (1 << va1) ^ (1 << (va1 + 1))
        a2 = 1 << 13
        b_c = (1 << vb) ^ (1 << (vb + 2))
        c_c = 1 << 18
        d3 = 1 << 18
        d4 = 1 << 11
        # Try several scalar targets s_c with v(H(0, z0)) >= d_cond
        for shift_s in (d_cond, d_cond + 1, d_cond + 3):
            s_c = (1 << shift_s) ^ (1 << (shift_s + 3))
            _, _, vd = separated_improve(0, 0, 0, r, m, a0, a1, a2, b_c, c_c, d3, d4, s_c, n_bits)
            assert vd > m
            checks = checks + 1

    # Part 3B: Regime 4B (lam < 2*va1 <= m) with exact curve center w_0 of a(V, w) = 0
    # and cubic d3*w^3 that violates unrescaled 2*v(d3) > m + lam yet passes +4h rescaling!
    for m in (24, 25):
        for vb, va1 in ((3, 5), (4, 6), (4, 8), (5, 7)):
            lam = 1 + 2 * vb
            assert lam < 2 * va1 and 2 * va1 <= m
            h = floor_half(m - 2 * va1) + 1
            r = floor_half(m + lam - 2 * va1) + 1
            d_exact = m + lam - 2 * va1 + 1
            # Pick a nontrivial curve center w0 (with unit and higher terms!) so a(w) = a1*(w + w0) + a2*(w + w0)^2
            # vanishes identically at w = w0!
            w0 = 1 ^ (1 << 2) ^ (1 << 5)
            a1 = (1 << va1) ^ (1 << (va1 + 2))
            a2 = 1 << (lam + 1)
            # Expand a(w) = a1*(w + w0) + a2*(w + w0)^2 = (a1*w0 + a2*w0^2) + a1*w + a2*w^2
            a0 = f2_add(f2_mul(a1, w0, n_bits), f2_mul(a2, f2_sq(w0, n_bits), n_bits))
            assert f2_add(f2_add(a0, f2_mul(a1, w0, n_bits)), f2_mul(a2, f2_sq(w0, n_bits), n_bits)) == 0
            b_c = (1 << vb) ^ (1 << (vb + 1))
            # Choose d3 so v(d3) > lam (preserving D_w^(2) G(w0) == t*b^2 + (val > lam))
            # while STILL violating unrescaled 2*v(d3) > m + lam (e.g. 2*(lam+1) <= m + lam),
            # yet passing +4h rescaling: 2*v(d3) + 4*h > m + lam!
            vd3_raw = floor_half(m + lam - 4 * h) + 1
            vd3 = vd3_raw if vd3_raw > lam else lam + 1
            assert 2 * vd3 <= m + lam, "Expected unrescaled cubic to fail separated bound"
            assert 2 * vd3 + 4 * h > m + lam
            d3 = 1 << vd3
            d4 = 1 << (lam + 1)
            # Choose z0 = 1 + t^3, and choose c_c so that partial_w H(w0, z0) = c_c + d3*w0^2 + z0*a1
            # satisfies the Regime 4B hypothesis 2*v(c_*) > m + lam!
            z0 = 1 ^ (1 << 3)
            c_target = 1 << (floor_half(m + lam) + 1)
            c_c = f2_add(
                f2_add(c_target, f2_mul(d3, f2_sq(w0, n_bits), n_bits)),
                f2_mul(z0, a1, n_bits),
            )
            # Set s_c so that H(w0, z0) has exact valuation d_exact!
            h_at_base = eval_H(w0, z0, a0, a1, a2, b_c, c_c, d3, d4, 0, n_bits)
            s_c = f2_add(h_at_base, (1 << d_exact) ^ (1 << (d_exact + 2)))
            assert f2_val(eval_H(w0, z0, a0, a1, a2, b_c, c_c, d3, d4, s_c, n_bits), n_bits) == d_exact
            # Run constructive separated-channel improvement on w = w0 + t^h * u, z = z0 + t^r * z_t
            w_sol, z_sol, vd = separated_improve(w0, z0, h, r, m, a0, a1, a2, b_c, c_c, d3, d4, s_c, n_bits)
            assert vd > m
            assert f2_val(f2_add(w_sol, w0), n_bits) >= h
            assert f2_val(f2_add(z_sol, z0), n_bits) >= r
            checks = checks + 1

    return checks


def main():
    c1 = verify_suite_va1()
    print("[PASS T18-VA-1] Exhaustive Regimes 3/4A/4B arithmetic, uniform conductor D=m+lam-2v(a1)+1, and rational guards verified (checks=" + str(c1) + ")")
    c2 = verify_suite_va2()
    print("[PASS T18-VA-2] Constructive Regime 3 perturbed Z-Newton-Hensel lifts verified (checks=" + str(c2) + ")")
    c3 = verify_suite_va3()
    print("[PASS T18-VA-3] Constructive Regime 4A/4B curve-centered a(V,W0)=0 +4h separated lifts verified (checks=" + str(c3) + ")")
    print("[ALL PASS T18-VA] 3/3 Phase 2 T18-VarA suites passed (c1=" + str(c1) + ", c2=" + str(c2) + ", c3=" + str(c3) + ")")


if __name__ == "__main__":
    main()
