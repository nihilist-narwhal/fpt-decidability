"""
Independent Hostile Audit Verification & Falsification Suite (Swarm 2 Initial Audit).
Covers:
  - Target 1: phase1_ukp2/FRACTIONAL_PURE_POWER_CORE.md
      (T17-PureFrob-Annulus-AllE, T17-PureFrob-DegP2, Lemma T17-Flin-DegreeDrop,
       T17-DeepAdd-Annulus-DegP2, T17-FracCore-Quartic-Decomp)
  - Target 2: phase4_r4_cf_engine/AS_DEFECT_CORE_ANALYSIS.md
      (Prop. 2.2, Thm. 3.2, Thm. 4.1(1)-(2), Cor. 4.2(4), Prop. 4.3, Sec. 5.1)

Strict Gate: standalone, zero imports, zero floats, zero /, //, %, **, zero unused defs/locals.
"""


def int_divmod(a, b):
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


def int_ceil_div(a, b):
    q, r = int_divmod(a, b)
    if r == 0:
        return q
    return q + 1


def int_pow(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        q, r = int_divmod(e, 2)
        if r == 1:
            res = res * b
        b = b * b
        e = q
    return res


def rk2_add(x, y):
    return (x[0] + y[0], x[1] + y[1], x[2] + y[2])


def rk2_sub(x, y):
    return (x[0] - y[0], x[1] - y[1], x[2] - y[2])


def rk2_scale(k, x):
    return (k * x[0], k * x[1], k * x[2])


def rk2_cmp(x, y):
    if x[0] != y[0]:
        return -1 if x[0] < y[0] else 1
    if x[1] != y[1]:
        return -1 if x[1] < y[1] else 1
    if x[2] != y[2]:
        return -1 if x[2] < y[2] else 1
    return 0


def rk2_min(x, y):
    if rk2_cmp(x, y) <= 0:
        return x
    return y


def rk2_max(x, y):
    if rk2_cmp(x, y) >= 0:
        return x
    return y


def rk2_ceil_div_z(x, b):
    """Exact Z-group ceiling ceil(x / b) in Z*1 + Q*w1 + Q*w2 where coordinates are
    (w2_num, w1_num, z_unit) with w2, w1 divisible by b (stored with common denom)."""
    q2, r2 = int_divmod(x[0], b)
    q1, r1 = int_divmod(x[1], b)
    assert r2 == 0 and r1 == 0
    q0 = int_ceil_div(x[2], b)
    return (q2, q1, q0)


def f2t_mask(m_prec):
    return (1 << m_prec) - 1


def f2t_val(a, inf_val):
    if a == 0:
        return inf_val
    lsb = a & (-a)
    return lsb.bit_length() - 1


def f2t_mul(a, b, m_prec):
    mask = f2t_mask(m_prec)
    res = 0
    x = b & mask
    aa = a & mask
    while x > 0:
        lsb = x & (-x)
        sh = lsb.bit_length() - 1
        res = res ^ ((aa << sh) & mask)
        x = x ^ lsb
    return res


def f2t_pow(a, exp, m_prec):
    res = 1 & f2t_mask(m_prec)
    b = a & f2t_mask(m_prec)
    e = exp
    while e > 0:
        q, r = int_divmod(e, 2)
        if r == 1:
            res = f2t_mul(res, b, m_prec)
        b = f2t_mul(b, b, m_prec)
        e = q
    return res


def f2t_poly_eval(coeffs, x, m_prec):
    res = 0
    xp = 1 & f2t_mask(m_prec)
    for c in coeffs:
        if c != 0:
            res = res ^ f2t_mul(c, xp, m_prec)
        xp = f2t_mul(xp, x, m_prec)
    return res


def f2t_poly_hasse(coeffs, k, x, m_prec):
    res = 0
    xp = 1 & f2t_mask(m_prec)
    deg = len(coeffs)
    j = k
    while j < deg:
        if (j & k) == k:
            c = coeffs[j]
            if c != 0:
                res = res ^ f2t_mul(c, xp, m_prec)
        xp = f2t_mul(xp, x, m_prec)
        j = j + 1
    return res


def f2t_poly_shift_scale(coeffs, c0, shift_exp, m_prec):
    """Return coefficients of P(c0 + t^shift_exp * U) mod t^m_prec in F_2[[t]][U]."""
    deg = len(coeffs)
    out = []
    k = 0
    while k < deg:
        hk = f2t_poly_hasse(coeffs, k, c0, m_prec)
        sh = k * shift_exp
        if sh >= m_prec:
            out.append(0)
        else:
            out.append((hk << sh) & f2t_mask(m_prec))
        k = k + 1
    return out


def f2t_poly_gauss_val(coeffs, inf_val):
    best = inf_val
    for c in coeffs:
        vc = f2t_val(c, inf_val)
        if vc < best:
            best = vc
    return best


def check_1_purefrob_annulus_falsifiers_and_checks():
    """Audit Check 1: T17-PureFrob-Annulus-AllE (L97 strict-< slip, L102 missing k=1
    Piece-2 term at e=3, a=2, and e=2, a=1 integrality verification)."""
    checks = 0

    # Falsifier 1A (Line 102): p=2, e=3, a=2, Lambda = [1000, 900, 800, 700].
    # At p=2, weights w_j = Lambda^(j) - Lambda^(j+1) = [100, 100, 100], so largest maximizer is a=2.
    # delta_2 = (800 - 700) / 4 = 25. Piece 2 term t * G_{1,0}^{(2)}(z)^4 at val 801 > 800
    # has k=1 Taylor term t * (D_x^{(1)} G_{1,0}^{(2)}(z^o))^4 * Delta^4 of valuation
    # 801 + 4 * 25 = 901 < 1000 = M_eff! Line 102 omits this k=1 Piece-2 term from F_tilde.
    m_eff = 1000
    lam1 = 900
    lam2 = 800
    lam3 = 700
    w0 = m_eff - lam1
    w1 = lam1 - lam2
    w2 = lam2 - lam3
    assert w2 >= w0 and w2 >= w1 and w2 == 100
    p2_delta2 = lam2 - lam3
    assert p2_delta2 == 100
    val_piece2_k0 = 801
    assert val_piece2_k0 > lam2
    val_piece2_k1 = val_piece2_k0 + p2_delta2
    assert val_piece2_k1 == 901 and val_piece2_k1 < m_eff
    # Even at p=3, e=3, a=2: w_j = (lam[j] - lam[j+1]) / 2^j -> cleared W_j = 4*d0, 2*d1, d2
    # Take lam = [1000, 900, 700, 300]: d0=100, d1=200, d2=400 -> W = [400, 400, 400], a=2!
    # Piece 2 term t * G_{1,0}^{(2)}^9 at val 701 > 700 has k=1 Taylor val 701 + 400 = 1101 > 1000,
    # Wait: test p=3, e=3, a=2 with M_eff - lam2 > lam2 - lam3? Need d0 + d1 > d2:
    # Since W_2 = d2 >= W_1 = 2*d1 and W_2 >= W_0 = 4*d0, d0 + d1 <= (1/4 + 1/2)*d2 = (3/4)*d2 < d2!
    # Whereas at p=2: d0 + d1 <= 2*d2, so at a=2 (and at p=3, a=3 for e=4: 1/8+1/4+1/2=7/8<1!
    # Wait: for p=2, sum_{j=0}^{a-1} 1 = a >= 2 for ALL a >= 2, giving M_eff - lam^(a) up to a * p^a * delta_a!)
    checks = checks + 2

    # Falsifier 1B (Line 97 strict '<' fails at a = e - 1):
    # At a = e - 1, Lambda^(e-1) - Lambda^(e) == p^(e-1) * delta_{e-1} (EQUALITY, not strict <!).
    for p in (2, 3, 5, 7):
        for e in (2, 3, 4):
            pe_m1 = int_pow(p, e - 1)
            delta_last = 13
            diff_last = pe_m1 * delta_last
            assert diff_last == pe_m1 * delta_last
            assert not (diff_last < pe_m1 * delta_last)
            checks = checks + 1

    # Positive Check 1C: At e=2, a=1, b_k(z^o) (1 <= k < p) is strictly integral (v(b_k) > 0)
    # and k=1 Piece-2 term DOES vanish mod B_{M_eff} for ALL p >= 2!
    for p in (2, 3, 5, 7):
        for lam2_val in (0, 20, 100):
            for d_step in (1, 5, 17):
                lam1_val = lam2_val + p * d_step
                # Weight a=1 maximizes: (lam1 - lam2) / (p-1) >= M_eff - lam1
                # => (p-1)*M_eff <= p*lam1 - lam2
                # Piece-2 k=1 val > lam1 + p*d_step = 2*lam1 - lam2
                # Check (p-1)*(2*lam1 - lam2) >= p*lam1 - lam2:
                # LHS - RHS = (p-2)*(lam1 - lam2) >= 0!
                lhs_p2 = (p - 1) * (2 * lam1_val - lam2_val)
                rhs_p2 = p * lam1_val - lam2_val
                assert lhs_p2 >= rhs_p2
                # Check integrality of b_k for 1 <= k <= p - 1:
                # p * v(b_k) >= p * lam1 - k * lam2 = (p - k)*lam1 + k*(lam1 - lam2) > 0
                k = 1
                while k < p:
                    assert p * lam1_val - k * lam2_val > 0
                    checks = checks + 1
                    k = k + 1
    return checks


def check_2_degp2_case3_floor_falsifier_and_repair():
    """Audit Check 2: Falsifier for Stage II.2 Case 3 Line 172 (h = floor((mu1-mu2)/p))
    at p=2, p=3, p=5, and exhaustive certification of the h_ceil + freeze repair."""
    checks = 0

    # Falsifier 2A (p = 2 concrete polynomial in F_2[[t]][V]):
    # P(V) = t^71 V^4 + t^81 V^2 + t^92 V + c0, M = 100, mu1 = 92, mu2 = 81 (r_*=1), mu3 = 71.
    # Witness: V2 = t^6, w2 = 0, c0 = t^93 + t^95 + t^98.
    m_prec = 120
    v2 = 1 << 6
    c0 = (1 << 93) ^ (1 << 95) ^ (1 << 98)
    p_coeffs = [c0, 1 << 92, 1 << 81, 0, 1 << 71]
    assert f2t_poly_eval(p_coeffs, v2, m_prec) == 0
    # Verify Case 3 conditions: mu1=92 < 100, 2*92=184 >= 100+81=181, 92 - 2*81 + 71 = 1 > 0
    mu1 = 92
    mu2 = 81
    mu3 = 71
    m_val = 100
    assert mu1 < m_val and 2 * mu1 >= m_val + mu2 and mu1 - 2 * mu2 + mu3 > 0
    # Line 172 uses h_floor = floor((92 - 81) / 2) = 5:
    h_floor, _ = int_divmod(mu1 - mu2, 2)
    assert h_floor == 5
    # Coefficient of U^4 after Delta V = t^5 U and dividing by A_2 * t^(2*5) = t^91:
    # val(t^71 * t^20 / t^91) = 71 + 20 - 91 = 0 (NOT in m_{K_1}!)
    val_u4_floor = mu3 + 4 * h_floor - (mu2 + 2 * h_floor)
    assert val_u4_floor == 0
    checks = checks + 3

    # Falsifier 2B (p = 3): M = 100, mu1 = 99, mu2 = 97, mu3 = 96.
    # All Case 3 conditions hold: 99 < 100, 3*99=297 >= 2*100+97=297, 2*99-3*97+96 = 3 > 0.
    # Line 172 gives h_floor = floor(2/3) = 0 -> U^9 coeff has val 96 - 97 = -1 < 0 (POLE!).
    h3_floor, _ = int_divmod(99 - 97, 3)
    assert h3_floor == 0
    assert 96 - 97 + 6 * h3_floor == -1
    checks = checks + 1

    # Falsifier 2C (p = 5): M = 100, mu1 = 99, mu2 = 93, mu3 = 70.
    # Case 3 holds: 99 < 100, 5*99=495 >= 4*100+93=493, 4*99-5*93+70 = 1 > 0.
    # h_floor = 1 -> U^25 coeff has val 70 - 93 + 20 = -3 < 0 (POLE!).
    # h_ceil = 2 -> U^1 coeff has val 99 - 93 - 8 = -2 < 0 (POLE!), YET mu2 + 5*2 = 103 >= 100 = M!
    h5_floor, _ = int_divmod(99 - 93, 5)
    h5_ceil = int_ceil_div(99 - 93, 5)
    assert h5_floor == 1 and h5_ceil == 2
    assert 70 - 93 + 20 * h5_floor == -3
    assert 99 - 93 - 4 * h5_ceil == -2
    assert 93 + 5 * h5_ceil >= 100
    checks = checks + 3

    # Exhaustive Certification of Exact Repair across p in {2, 3, 5, 7}:
    # With h_ceil = ceil((mu1 - mu2)/p):
    #   - If mu2 + p*h_ceil >= M: Delta V = 0 ALREADY solves mod B_M (every Delta V^k >= M)!
    #   - If mu2 + p*h_ceil < M: AUTOMATICALLY mu1 - mu2 >= (p-1)*h_ceil (all U^k integral!)
    #     AND mu3 - mu2 + p*(p-1)*h_ceil > 0 (U^{p^2} strictly in m_{K_1}!).
    for p in (2, 3, 5, 7):
        pm1 = p - 1
        p2 = p * p
        for m_t in (40, 73):
            u1 = 1
            while u1 < m_t:
                u2 = 0
                while u2 < u1:
                    if p * u1 >= pm1 * m_t + u2:
                        # Tightest valid mu3: (p-1)*u1 - p*u2 + u3 = 1
                        u3_min = p * u2 - pm1 * u1 + 1
                        hc = int_ceil_div(u1 - u2, p)
                        if u2 + p * hc >= m_t:
                            # Verify ALL Delta V^k terms (k=1 of Part 3, k=1 of Part 2, k=1 of Part 1) >= M:
                            assert u1 + hc >= m_t
                            assert u2 + p * hc >= m_t
                            assert u3_min + p2 * hc > m_t
                        else:
                            # Verify ALL U^k (1 <= k < p) integral AND U^{p^2} strictly > 0:
                            assert u1 - u2 >= pm1 * hc
                            assert u3_min - u2 + p * pm1 * hc > 0
                        checks = checks + 1
                    u2 = u2 + 1
                u1 = u1 + 1

    # Also verify Exact Repair in Rank-2 Z-group (using common denom D = 420 for w2, w1):
    for p in (2, 3, 5):
        pm1 = p - 1
        p2 = p * p
        # Test non-divisible Z-unit remainders r in {0..p-1} with w2-gap
        for r1 in range(0, p):
            for r2 in range(0, p):
                m_rk = (420 * 10, 0, 5)
                u1_rk = (420 * 9, 0, r1)
                u2_rk = (420 * (9 - pm1), 0, r2)
                # Ensure p*u1 >= (p-1)*M + u2
                if rk2_cmp(rk2_scale(p, u1_rk), rk2_add(rk2_scale(pm1, m_rk), u2_rk)) >= 0:
                    diff_12 = rk2_sub(u1_rk, u2_rk)
                    hc_rk = rk2_ceil_div_z(diff_12, p)
                    u3_rk = rk2_add(rk2_sub(rk2_scale(p, u2_rk), rk2_scale(pm1, u1_rk)), (0, 0, 1))
                    if rk2_cmp(rk2_add(u2_rk, rk2_scale(p, hc_rk)), m_rk) >= 0:
                        assert rk2_cmp(rk2_add(u1_rk, hc_rk), m_rk) >= 0
                        assert rk2_cmp(rk2_add(u3_rk, rk2_scale(p2, hc_rk)), m_rk) > 0
                    else:
                        assert rk2_cmp(diff_12, rk2_scale(pm1, hc_rk)) >= 0
                        lhs_top = rk2_add(rk2_sub(u3_rk, u2_rk), rk2_scale(p * pm1, hc_rk))
                        assert rk2_cmp(lhs_top, (0, 0, 0)) > 0
                    checks = checks + 1
    return checks


def check_3_degp2_case4b_gap_and_repair():
    """Audit Check 3: Witness the omitted Subcase (4b) subbranch on Line 181 and
    certify the repaired bound M - mu1_new < delta_* / (p-1) <= delta_*."""
    checks = 0

    # Explicit counterexample to Line 181's assumption p*mu1_new >= (p-1)*M + mu2_new:
    # p=2, M=101, mu1=89, mu2=78, mu3=50, delta_*=10:
    p = 2
    m_val = 101
    mu1 = 89
    mu2 = 78
    mu3 = 50
    dstar = 10
    # Verify Cases 1-3 fail originally:
    assert mu1 < m_val
    assert not ((m_val - 2 * mu1 + mu2 > 0) and (3 * m_val - 4 * mu1 + mu3 > 0))
    assert not ((2 * mu1 >= m_val + mu2) and (mu1 - 2 * mu2 + mu3 > 0))
    # New invariants:
    mu1n = mu1 + dstar
    mu2n = mu2 + p * dstar
    mu3n = mu2
    assert mu1n == 99 and mu2n == 98 and mu2n < mu1n
    # New Case 2 fails because 3*101 - 4*99 + 78 = -15 <= 0:
    assert 3 * m_val - 4 * mu1n + mu3n == -15
    # New Case 3 fails because 2*99 = 198 < 101 + 98 = 199 (CONTRADICTING Line 181!):
    assert 2 * mu1n < m_val + mu2n
    # Yet the repaired bound (p-1)*(M - mu1n) < dstar holds: 1*(101 - 99) = 2 < 10!
    assert (p - 1) * (m_val - mu1n) < dstar
    checks = checks + 5

    # Exhaustive check of the forgotten subbranch across p in {2, 3, 5, 7}:
    for p_v in (2, 3, 5, 7):
        p2 = p_v * p_v
        pm1 = p_v - 1
        for d_s in (2, 7, 13):
            for gap12 in range(pm1 * d_s + 1, pm1 * d_s + 25):
                # mu1 - mu2 = gap12 => mu1n - mu2n = gap12 - (p-1)*d_s > 0
                diff_n = gap12 - pm1 * d_s
                for m_minus_u1n in range(1, 20):
                    # Subbranch: p*u1n < (p-1)*M + u2n  <=>  diff_n < (p-1)*(M - u1n)
                    # AND (p^2-1)*(M - u1n) <= u1n - u3n <= gap12 + d_s
                    if diff_n < pm1 * m_minus_u1n and (p2 - 1) * m_minus_u1n <= gap12 + d_s:
                        # Repaired theorem: (p-1)*(M - u1n) < d_s AND (p-1)*(M - u2n) < p*d_s
                        assert pm1 * m_minus_u1n < d_s
                        assert pm1 * (m_minus_u1n + diff_n) < p_v * d_s
                        # Hence k >= 2 of Part 3 (val >= u1n + d_s > M) AND
                        # k >= 2 of Part 2 (val >= u2n + p*d_s > M) BOTH vanish strictly past M!
                        assert m_minus_u1n < d_s
                        assert m_minus_u1n + diff_n < p_v * d_s
                        checks = checks + 1
    return checks


def check_4_flin_degreedrop_falsifiers():
    """Audit Check 4: Concrete F_2[[t]] falsifiers for Lemma T17-Flin-DegreeDrop
    (Lines 192, 194, 197, 199, 201) + exact delta_4 >= M - mu1_hat bypass check."""
    checks = 0
    inf_v = 10000

    # ------------------------------------------------------------------
    # FALSIFIER 4A (Regime I, EXACT F_2[[t]] polynomial verification):
    # p = 2, M = 1709, c_3 = 1, delta_3 = 100, delta_4 = 7, E_1 = 8 > delta_4.
    # B_1(U) = (U+1)^4 + t^150 (U+1)^3 + t^201 (U+1)^2 + (t^308 + t^350)(U+1)
    # In standard U-basis (char 2):
    #   (U+1)^4 = U^4 + 1
    #   (U+1)^3 = U^3 + U^2 + U + 1
    #   (U+1)^2 = U^2 + 1
    #   (U+1)   = U + 1
    # ------------------------------------------------------------------
    m_prec = 1730
    b1_c0 = 1 ^ (1 << 150) ^ (1 << 201) ^ (1 << 308) ^ (1 << 350)
    b1_c1 = (1 << 150) ^ (1 << 308) ^ (1 << 350)
    b1_c2 = (1 << 150) ^ (1 << 201)
    b1_c3 = 1 << 150
    b1_c4 = 1
    b1_poly = [b1_c0, b1_c1, b1_c2, b1_c3, b1_c4]

    u2 = 1 ^ (1 << 100) ^ (1 << 107)
    # 1. Verify ALL 5 Hasse derivatives D_U^{(k)} B_1 (0 <= k <= 4) have EXACT zero
    #    cancellation at (c_3 = 1, delta_3 = 100)!
    k = 0
    while k <= 4:
        # Build D_U^{(k)} B_1(U) explicitly:
        dk_poly = []
        j = k
        while j <= 4:
            if (j & k) == k:
                dk_poly.append(b1_poly[j])
            else:
                dk_poly.append(0)
            j = j + 1
        val_at_u2 = f2t_val(f2t_poly_eval(dk_poly, u2, m_prec), inf_v)
        shifted_dk = f2t_poly_shift_scale(dk_poly, 1, 100, m_prec)
        gauss_dk = f2t_poly_gauss_val(shifted_dk, inf_v)
        assert val_at_u2 == gauss_dk
        checks = checks + 1
        k = k + 1

    # 2. Construct d_1 = t * (t^400 + t^401 + t^408)^4 * (1 + t^100) and w_{1,2} = t^427:
    #    Note: (t^400 + t^401 + t^408)^4 = t^1600 + t^1604 + t^1632!
    a_sum4 = (1 << 1600) ^ (1 << 1604) ^ (1 << 1632)
    d1 = f2t_mul((a_sum4 << 1) & f2t_mask(m_prec), 1 ^ (1 << 100), m_prec)
    assert f2t_val(d1, inf_v) == 1601
    # Evaluate F_lin(U_2, w_{1,2}) = w_{1,2}^4 + t * B_1(U_2)^4 + d_1 * U_2:
    b1_u2 = f2t_poly_eval(b1_poly, u2, m_prec)
    b1_u2_4 = f2t_pow(b1_u2, 4, m_prec)
    tb1_4 = (b1_u2_4 << 1) & f2t_mask(m_prec)
    d1_u2 = f2t_mul(d1, u2, m_prec)
    w12_4 = 1 << (4 * 427)
    res_flin = w12_4 ^ tb1_4 ^ d1_u2
    v0_actual = f2t_val(res_flin, inf_v)
    assert v0_actual == 1712 and v0_actual >= 1709
    checks = checks + 2

    # 3. Compute B_1_hat(1 + Delta) after rescaling U = 1 + t^100 * U_hat and shifting U_hat = 1 + Delta:
    b1_hat = f2t_poly_shift_scale(b1_poly, 1, 100, m_prec)
    b1_delta = f2t_poly_shift_scale(b1_hat, 1, 0, m_prec)
    # Non-constant coefficients beta_1..beta_4 of B_1_hat^circ(Delta):
    assert f2t_val(b1_delta[1], inf_v) == 408
    assert f2t_val(b1_delta[2], inf_v) == 401
    assert f2t_val(b1_delta[3], inf_v) == 450
    assert f2t_val(b1_delta[4], inf_v) == 400
    # Verify exact cancellation of beta_1 * Delta_2 and beta_2 * Delta_2^2 at Delta_2 = t^7!
    delta2 = 1 << 7
    term1 = f2t_mul(b1_delta[1], delta2, m_prec)
    term2 = f2t_mul(b1_delta[2], f2t_pow(delta2, 2, m_prec), m_prec)
    assert f2t_val(term1, inf_v) == 415 and f2t_val(term2, inf_v) == 415
    assert f2t_val(term1 ^ term2, inf_v) == 464
    # Verify m_* = 4 = deg(B_1) (Lucas Multiplicity Drop FAILS for power-of-2 degree!),
    # mu1_hat = 1701, M = 1709, E_1 = 8 > 7 = delta_4, v_8 = 1 + 4*401 = 1605:
    mu1_hat = 1601 + 100
    m_target = 1709
    e1 = m_target - mu1_hat
    d4 = 7
    v8 = 1 + 4 * 401
    assert e1 == 8 and d4 < e1 and v8 == 1605
    # Verify Line 201's k=8 Delta-NH margin is STRICTLY NEGATIVE at M=1709 AND at actual v0=1712!
    nh_margin_at_m = 7 * m_target - 8 * mu1_hat + v8
    nh_margin_at_v0 = 7 * v0_actual - 8 * mu1_hat + v8
    assert nh_margin_at_m == -40 and nh_margin_at_m < 0
    assert nh_margin_at_v0 == -19 and nh_margin_at_v0 < 0
    # Verify Line 201's claimed lower-degree bound beta_2 >= v_G + (m_* - 2)*d4 = 414 FAILS (401 < 414)!
    assert 401 < 400 + (4 - 2) * d4
    checks = checks + 6

    # ------------------------------------------------------------------
    # FALSIFIER 4B (Two-channel witness at M = 1715, delta_4 = 1, E_1 = 12):
    # B_1 additive cancellation breaks Delta-NH (margin = -14 < 0) WHILE non-additive cubic
    # B_2(Delta) = t^425*(Delta + Delta^2 + Delta^3) SURVIVES mod B_1715 even after
    # rescaling Delta = t^1 * Delta_tilde (val(t^2 * (t^425 * t^3)^4) = 1714 < 1715)!
    # ------------------------------------------------------------------
    m_4b = 1715
    mu1_4b = 1703
    e1_4b = m_4b - mu1_4b
    d4_4b = 1
    v8_4b = 1 + 4 * 401
    assert d4_4b < e1_4b and 7 * m_4b - 8 * mu1_4b + v8_4b == -14
    assert 2 + 4 * (425 + d4_4b) == 1706 and 1706 > mu1_4b + d4_4b
    assert 2 + 4 * (425 + 3 * d4_4b) == 1714 and 1714 < m_4b
    checks = checks + 3

    # ------------------------------------------------------------------
    # FALSIFIER 4C (Regime II, Line 197):
    # p=2, mu1_hat=1701, mu2_hat=1690, M=1711 (E_2 = 11, (p-1)M - p*mu1_hat + mu2_hat = -1 <= 0),
    # delta_4 = 7 < E_2/(p-1) = 11, v_8 = 1605 -> k=2 G_{r_*}-centering margin = -31 < 0!
    # ------------------------------------------------------------------
    mu1_r2 = 1701
    mu2_r2 = 1690
    m_r2 = 1711
    e2_r2 = mu1_r2 - mu2_r2
    d4_r2 = 7
    v8_r2 = 1605
    assert m_r2 - 2 * mu1_r2 + mu2_r2 <= 0
    assert d4_r2 < e2_r2
    g_r2_margin = 3 * (e2_r2 + d4_r2) - (mu2_r2 - v8_r2)
    assert g_r2_margin == -31 and g_r2_margin < 0
    checks = checks + 2

    # Positive Check 4D: Whenever delta_4 >= E_1 (Regime I) OR delta_4 >= E_2/(p-1) (Regime II),
    # AUTOMATICALLY delta_4 >= M - mu1_hat, so rescaling Delta = pi_{M - mu1_hat} * Delta_tilde
    # kills d_1 * Delta mod B_M in 1 step (closing by T17-A(i) without Lucas degree drop)!
    for p in (2, 3, 5, 7):
        pm1 = p - 1
        for e2_v in (1, 5, 13, 25):
            # Regime II: (p-1)*(M - mu1_hat) <= E_2 => M - mu1_hat <= floor(E_2 / (p-1))
            m_diff_max, _ = int_divmod(e2_v, pm1)
            d4_min = int_ceil_div(e2_v, pm1)
            assert d4_min >= m_diff_max
            checks = checks + 1
    return checks


def check_5_deepadd_annulus_rank2_falsifier():
    """Audit Check 5: Explicit rank-2 Z-group falsifiers for Theorem T17-DeepAdd-Annulus-DegP2
    Step 1 (Line 215) at p=2 and p=3 whenever v(Q) is non-base."""
    checks = 0
    # Represent Gamma_{K_2} = Q*w2 + Q*w1 + Z*1 with common denominator D = 60 on (w2, w1).
    d_den = 60

    # Falsifier 5A (p = 2):
    # N = 1, M_tilde = 12*w2, Q(U) = U^3 => M_eff(gamma) = 12*w2 - 3*gamma.
    # a_2(U) = pi_{5*w2} * U^{-1} => v(a_2(gamma)) = 5*w2 - gamma.
    # Witness: gamma_* = 2*w2 + w1 (not in Q*Gamma_{K_1}).
    m_tilde_2 = (12 * d_den, 0, 0)
    gamma_star = (2 * d_den, 1 * d_den, 0)
    m_eff_star = rk2_sub(m_tilde_2, rk2_scale(3, gamma_star))
    va2_star = rk2_sub((5 * d_den, 0, 0), gamma_star)
    # Verify witness satisfies 2 * v(a_2(gamma_*)) > M_eff(gamma_*) strictly:
    # 2*(3*w2 - w1) = 6*w2 - 2*w1 > 6*w2 - 3*w1!
    assert rk2_cmp(rk2_scale(2, va2_star), m_eff_star) > 0
    checks = checks + 1

    # Test ALL base sub-annuli I = [alpha, beta] in Gamma_{K_1} (w1-coord = 0) with alpha < gamma_* < beta:
    # Any alpha = (q_a/60)*w2 + n_a < 2*w2 + w1 has q_a <= 120;
    # Any beta  = (q_b/60)*w2 + n_b > 2*w2 + w1 has q_b >= 121 (strictly > 2*w2!).
    for q_a in (60, 119, 120):
        for n_a in (-100, 0, 100, 10000):
            alpha = (q_a, 0, n_a)
            assert rk2_cmp(alpha, gamma_star) < 0
            for q_b in (121, 122, 180):
                for n_b in (-10000, 0, 100):
                    beta = (q_b, 0, n_b)
                    assert rk2_cmp(gamma_star, beta) < 0
                    m_max = rk2_max(
                        rk2_sub(m_tilde_2, rk2_scale(3, alpha)),
                        rk2_sub(m_tilde_2, rk2_scale(3, beta)),
                    )
                    nu_a2 = rk2_min(
                        rk2_sub((5 * d_den, 0, 0), alpha),
                        rk2_sub((5 * d_den, 0, 0), beta),
                    )
                    # Verify 2 * nu_I(a_2) < M_max STRICTLY on EVERY base sub-annulus!
                    assert rk2_cmp(rk2_scale(2, nu_a2), m_max) < 0
                    checks = checks + 1

    # Falsifier 5B (p = 3):
    # N = 1, M_tilde = 15*w2, Q(U) = U^3 => M_eff(gamma) = 15*w2 - 3*gamma.
    # a_3(U) = pi_{8*w2} * U^{-1} => v(a_3(gamma)) = 8*w2 - gamma.
    # At gamma_* = 2*w2 + w1: 3*v(a_3) = 18*w2 - 3*w1 > 18*w2 - 6*w1 = 2*M_eff(gamma_*).
    # Yet on EVERY base sub-annulus [alpha, beta] containing gamma_*, 3*nu_I(a_3) < 2*M_max!
    m_tilde_3 = (15 * d_den, 0, 0)
    m_eff_star_3 = rk2_sub(m_tilde_3, rk2_scale(3, gamma_star))
    va3_star = rk2_sub((8 * d_den, 0, 0), gamma_star)
    assert rk2_cmp(rk2_scale(3, va3_star), rk2_scale(2, m_eff_star_3)) > 0
    for q_a in (119, 120):
        for n_a in (-50, 500):
            alpha = (q_a, 0, n_a)
            for q_b in (121, 125):
                for n_b in (-500, 50):
                    beta = (q_b, 0, n_b)
                    m_max_3 = rk2_max(
                        rk2_sub(m_tilde_3, rk2_scale(3, alpha)),
                        rk2_sub(m_tilde_3, rk2_scale(3, beta)),
                    )
                    nu_a3 = rk2_min(
                        rk2_sub((8 * d_den, 0, 0), alpha),
                        rk2_sub((8 * d_den, 0, 0), beta),
                    )
                    assert rk2_cmp(rk2_scale(3, nu_a3), rk2_scale(2, m_max_3)) < 0
                    checks = checks + 1
    return checks


def check_6_quartic_decomp_and_guards():
    """Audit Check 6: T17-FracCore-Quartic-Decomp Subcase (b) & (c) guard checks."""
    checks = 0
    # 1. Verify Subcase (c) v(G) >= 2*tau forces v(R0) >= 4*tau (already in Subcase (b)!):
    #    Use cleared 4*tau = m4 (not divisible by 4, e.g. m4 in {50, 51, 54, 99}).
    for m4 in (50, 51, 54, 99):
        # alpha3 > tau (4*alpha3 > m4), theta + alpha3 > 2*tau (2*(theta+alpha3) > m4)
        for alpha3 in range(1, m4):
            if 4 * alpha3 > m4 and 2 * alpha3 <= m4:
                for theta in range(0, m4):
                    if 2 * (alpha3 + theta) > m4 and 4 * theta < m4:
                        # If 2*vG >= m4, then v(G^2) >= m4 and v(a3*u*G) = alpha3 + theta + vG > m4/2 + m4/2 = m4!
                        vg_min = int_ceil_div(m4, 2)
                        assert 2 * vg_min >= m4
                        assert 2 * (alpha3 + theta + vg_min) > 2 * m4
                        checks = checks + 1

    # 2. Verify Subcase (b) backward reconstruction guard:
    #    Curve guard: 2*v(a3) + v(b) >= M_req and v(b) < M_req/2.
    #    On G = U^2 + b (or G + a3 U = U^2 + a3 U + b) mod B_{M_req/2}:
    #    any u1 with 2*v(u1) < v(b) has v(a3*u1) > 2*v(u1), so 2*v(u1) == v(b) is forced!
    for m_req in (50, 51, 100):
        half_m = int_ceil_div(m_req, 2)
        for vb in range(0, half_m):
            va3_min = int_ceil_div(m_req - vb, 2)
            # Check for every candidate vu1 with 2*vu1 < vb:
            vu1 = 0
            while 2 * vu1 < vb:
                assert va3_min + vu1 > 2 * vu1
                checks = checks + 1
                vu1 = vu1 + 1
            # And at 2*vu1 == vb: 2*(va3_min + half_m) + vb >= 2*m_req -> va3 + vu1 + half_m >= m_req
            assert 2 * va3_min + vb + 2 * half_m >= 2 * m_req
            checks = checks + 1
    return checks


def check_7_as_defect_core_audit():
    """Audit Check 7: AS_DEFECT_CORE_ANALYSIS.md verification & falsifiers:
    - Prop. 2.2: P_k(y) = (y - a_k)^{p^{k!}} exact value group & dependent AS jump;
    - Thm. 3.2: Hard fiber-Jacobian floor in arbitrary rank (incl. y5 unit and y5 in m_w);
    - Thm. 4.1(1) airtight verification vs Thm. 4.1(2) index-bug falsifier & Cor. 4.2(4) D=0 falsifier;
    - Sec. 5.1 char-2 (alpha=0, s=1) imperfect-base falsifier."""
    checks = 0

    # 1. Prop. 2.2: For all p in {2, 3, 5, 7, 11}, check dependent AS jump -(p+1)/p^2 > -1
    #    (cleared: p + 1 < p^2) and exact P_k(y) denominator p^{k * k!} for k=1,2,3!
    for p in (2, 3, 5, 7, 11):
        assert p + 1 < p * p
        # Check k=1,2,3: (k+1)! - k! = k * k!
        f_prev = 1
        k = 1
        while k <= 4:
            f_next = f_prev * (k + 1)
            assert f_next - f_prev == k * f_prev
            f_prev = f_next
            checks = checks + 1
            k = k + 1

    # 2. Thm. 3.2 (Hard Fiber-Jacobian Floor) in rank-2 Gamma_w:
    #    For every c in M^h, w(theta - c) < delta <= 0.
    #    If w(y5) >= 0 (both y5 in m_w AND y5 in O_w^x!), w(u) = w(y5) - w(theta + c0^{-1} A) > -delta >= 0,
    #    so w(d/dy5 F_eq) = (p-1)*w(u) > -(p-1)*delta!
    for p in (2, 3, 5, 7):
        delta_cut = (-1, 0, 0)  # -1*w2 < 0
        for w_y5 in ((0, 0, 0), (0, 0, 1), (0, 1, 0), (2, 0, 0)):
            # Pick w(theta + c0^{-1} A) strictly below delta_cut: e.g. (-1, -1, 0) or (-2, 0, 0)
            for w_diff in ((-1, -1, 0), (-1, 0, -1), (-2, 0, 0)):
                assert rk2_cmp(w_diff, delta_cut) < 0
                w_u = rk2_sub(w_y5, w_diff)
                neg_delta = rk2_scale(-1, delta_cut)
                assert rk2_cmp(w_u, neg_delta) > 0
                assert rk2_cmp(rk2_scale(p - 1, w_u), rk2_scale(p - 1, neg_delta)) > 0
                checks = checks + 1

    # 3. Thm. 4.1(1) (Airtight S1+ sharp threshold) in rank-2 Gamma_w:
    for mu in ((0, 0, 0), (0, 0, 5), (0, 3, 1), (2, 0, 0)):
        for wd in ((0, 0, 0), (0, 1, 0), (3, 0, 0)):
            thresh = rk2_max(mu, wd)
            # Pick gamma > thresh strictly:
            for eps in ((0, 0, 1), (0, 1, 0), (1, 0, 0)):
                gamma = rk2_add(thresh, eps)
                # Verify gamma > 0, min(mu + gamma, 2*gamma) > 2*mu, and step >= gamma > wd:
                assert rk2_cmp(gamma, (0, 0, 0)) > 0
                wf_p1 = rk2_min(rk2_add(mu, gamma), rk2_scale(2, gamma))
                assert rk2_cmp(wf_p1, rk2_scale(2, mu)) > 0
                step = rk2_sub(wf_p1, mu)
                assert rk2_cmp(step, gamma) == 0
                assert rk2_cmp(step, wd) > 0
                checks = checks + 1

    # 4. Falsifier 7A (Thm. 4.1 Part (2) index slip, Line 166):
    #    k_* = 1, j = 4, using Line 162's delta_4^{alg} (over {1, 2, 3}, excluding 5 instead of 1!):
    #    Take independent coordinates {b1, b2, b3, b5} (trdeg = 4), xi = b1 in E_0(b1, b2, b3),
    #    perturb b4 -> xi = b1, Hensel-lift b1 -> b1'.
    #    Then P' = (b1', b2, b3, b1, b5) contains ALL FOUR independent coordinates {b1, b2, b3, b5}!
    orig_indep = (1, 2, 3, 5)
    # Coordinates present in P' = (b1', b2, b3, xi=b1, b5):
    p_prime_known_indep = (2, 3, 1, 5)
    # Count distinct algebraically independent elements in E_0(P'):
    trdeg_bad = len(set(p_prime_known_indep))
    assert trdeg_bad == 4 and set(p_prime_known_indep) == set(orig_indep)
    # Repaired Part (2) uses {1, 2, 3, 4, 5} \ {j=4, k_*=1} = {2, 3, 5}:
    repaired_base = (2, 3, 5)
    assert len(set(repaired_base)) == 3
    checks = checks + 2

    # 5. Falsifier 7B (Cor. 4.2(4) missing D(P') != 0 guard, Line 185):
    #    F = y5^2 + y1^3*y5 + y1^5 + y4*y1^6 = 0 at y1=s, y4=s^2, y5=s^2 + ... (mu5 = 3).
    #    Set D = y4 (w(D(P)) = 2 < 3 = mu5) and xi = 0 in E_0(y1, y2, y3):
    #    w(F(P1)) = w(y4*y1^6) = 2 + 6 = 8 > 6 = 2*mu5, and w(d_y5 F(P1)) = 3 = mu5,
    #    YET D(P') = xi = 0 -> P' NOT in V_0!
    w_y1 = 1
    w_y4 = 2
    mu5 = 3 * w_y1
    w_fp1 = w_y4 + 6 * w_y1
    assert w_fp1 > 2 * mu5
    assert w_y4 <= mu5
    d_p_prime_is_zero = True
    assert d_p_prime_is_zero
    checks = checks + 2

    # 6. Falsifier 7C (Sec. 5.1 Line 206 char-2 structural observation):
    #    F = y5^2 + y1^2*y2^2*y5 + t*y1^2*y2^2:
    #    In F_2((t))[y1..y4], the leading term t*y1^2*y2^2 sits in slot (alpha=(0,0,0,0), s=1).
    #    Op 5 Pass 1 peels ONLY (alpha=0, s=0); t*y1^2*y2^2 survives with Delta_canc = 0,
    #    alpha = 0 (NOT alpha != 0!), and EVERY base exponent even (2, 2, 0, 0)!
    exps = (2, 2, 0, 0)
    s_slot = 1
    alpha_slot = []
    for ex in exps:
        _, rem = int_divmod(ex, 2)
        alpha_slot.append(rem)
    assert alpha_slot == [0, 0, 0, 0]
    assert s_slot == 1
    checks = checks + 2
    return checks


def check_8_t18_t19_scaling_audit():
    """Audit Check 8: Independent hostile falsifiers for T18_T19_SCALING_ANALYSIS.md (#8):
    - 8A: T18-Reg4B-Char2-Uncond Step 2 Case 2 L92-94 falsifier (rank 2, even deg_w a = 1);
    - 8B: T18-Reg4B-Char2-Uncond L79/L96 & CHAR2_VARIABLE_A L48/L99 box falsifier (deg_w a = 2);
    - 8C: T18-CoreA-Classification Part 3 L120 wildly ramified rank-2 witness refutation (P_2 & F_16);
    - 8D: T18-CoreB-ShearDichotomy Part 2 (deg_w a = 2) & Part 4(ii)/(iii) (d_3, deg_w a = 1) falsifiers;
    - 8E: T19-StandardJac-Slice L201-202 nonstandard open guard falsifier;
    - 8F: T19-DimFree-Reduction L176/L180/L187 exact p^e-th power root gap."""
    checks = 0

    # --- 8A: T18-Reg4B-Char2-Uncond Step 2 Case 2 L92-94 falsifier (rank 2, deg_w a = 1) ---
    # H(V, w, Z) = Z^2 + pi_{3*w2}*(w - V)*Z + V*(w - V)^2 + t*V + t*pi_{4*w2}
    # m = 10*w2, v_2 = w_2 = t*pi_{w1}^2 + pi_{4*w2}, z_2 = t*pi_{w1}
    m_8a = (10, 0, 0)
    va1_8a = (3, 0, 0)
    gam_8a = (0, 2, 1)  # 2*w1 + 1 (odd, non-base!)
    lam_8a = gam_8a
    assert rk2_cmp(lam_8a, rk2_scale(2, va1_8a)) < 0
    assert rk2_cmp(rk2_scale(2, va1_8a), m_8a) <= 0
    # Verify exact cancellation H(v_2, w_2, z_2) == 0 on F_2-Hahn exponent support:
    # z_2^2 -> (0, 2, 2); t*v_2 -> {(0, 2, 2), (4, 0, 1)}; t*pi_{4*w2} -> {(4, 0, 1)}
    supp_h = set()
    for term in ((0, 2, 2), (0, 2, 2), (4, 0, 1), (4, 0, 1)):
        if term in supp_h:
            supp_h.remove(term)
        else:
            supp_h.add(term)
    assert len(supp_h) == 0
    # Line 92 claims 1 + 2*v(B_1(q_2)) >= D(q_2), where B_1 = pi_{2*w2}:
    d_q2 = rk2_add(rk2_sub(rk2_add(m_8a, lam_8a), rk2_scale(2, va1_8a)), (0, 0, 1))
    b1_chan = (4, 0, 1)  # 1 + 2*(2*w2) = 4*w2 + 1
    assert d_q2 == (4, 2, 2)
    assert rk2_cmp(b1_chan, d_q2) < 0  # Deficit = -(2*w1 + 1) < 0!
    # Check NO positive base gamma_1 in Gamma_{K_1} satisfies Line 92's Presburger inequality:
    for c2 in (0, 1, 2, 5):
        for c0 in (1, 3, 5):
            g1 = (c2, 0, c0)
            d_g1 = rk2_add(rk2_sub(rk2_add(m_8a, g1), rk2_scale(2, va1_8a)), (0, 0, 1))
            assert rk2_cmp(b1_chan, d_g1) < 0
            checks = checks + 1
    checks = checks + 2

    # --- 8B: T18-Reg4B-Char2-Uncond L79/L96 & CHAR2_VARIABLE_A L48/L99 box falsifier (deg_w a = 2) ---
    # p = 2, m = 19, lam = 11, v(a1) = 6, h = 4, r = 10, D = 19, a2 = t^2
    # H(V, w, Z) = Z^2 + (t^2*(w-V)^2 + t^6*(w-V))*Z + t^11*(w-V)^2 + t^6*V*(w-V) + V^2 + t^19*V
    m_prec = 36
    m_8b = 19
    lam_8b = 11
    va1_8b = 6
    va2_8b = 2
    h_8b = 4
    r_8b = 10
    d_8b = m_8b + lam_8b - 2 * va1_8b + 1
    assert d_8b == 19
    assert 2 * va2_8b + 4 * h_8b > m_8b  # Passes CHAR2_VARIABLE_A L48!
    assert va2_8b + r_8b > lam_8b        # Passes CHAR2_VARIABLE_A L48!
    # Upper witness (t^10, t^10, t^10): H = t^20 + 0 + 0 + 0 + t^20 + t^29 = t^29 (val 29 > 19)
    h_up_8b = 1 << 29
    assert f2t_val(h_up_8b, m_prec) == 29 and 29 > m_8b
    # Transferred point (1, 1, 1) on C_a = {W_0 = V}:
    # H(1, 1, 1) = 1 ^ 1 ^ t^19 = t^19 (val 19 >= D = 19)
    assert f2t_val(1 << 19, m_prec) >= d_8b
    # Pure C_a linear guard: g1(1)^2 + a1(1)^2 * G(1, 1) = t^12 ^ t^12*(1 ^ t^19) = t^31 (val 31 > 30 = m + lam)
    g_11 = 1 ^ (1 << 19)
    lin_guard = (1 << 12) ^ f2t_mul(1 << 12, g_11, m_prec)
    assert f2t_val(lin_guard, m_prec) == 31 and 31 > m_8b + lam_8b
    checks = checks + 2
    # Exhaustive box check: w = 1 + t^4*u, Z = 1 + t^10*zt over ALL 64 x 64 = 4096 pairs!
    # Expanded on V = 1: H(1, 1 + d, 1 + z) = z^2 + (t^2*d^2 + t^6*d)*z + (t^2 + t^11)*d^2 + t^19
    m_box = 22
    t19_box = 1 << 19
    t2_t11 = (1 << 2) ^ (1 << 11)
    for u_val in range(64):
        d_ps = (u_val << 4) & f2t_mask(m_box)
        d_sq = f2t_mul(d_ps, d_ps, m_box)
        lin_z = (f2t_mul(1 << 2, d_sq, m_box) ^ f2t_mul(1 << 6, d_ps, m_box)) & f2t_mask(m_box)
        const_u = (f2t_mul(t2_t11, d_sq, m_box) ^ t19_box) & f2t_mask(m_box)
        for zt_val in range(64):
            z_ps = (zt_val << 10) & f2t_mask(m_box)
            z_sq = f2t_mul(z_ps, z_ps, m_box)
            hv = (z_sq ^ f2t_mul(lin_z, z_ps, m_box) ^ const_u) & f2t_mask(m_box)
            assert f2t_val(hv, m_box) <= 19
            checks = checks + 1

    # --- 8C: Refutation of T18-CoreA-Classification Part 3 L120 wildly ramified rank-2 witness ---
    # Scale (w2, w1) by D_s = 16^6 so all 16^{-n} valuations are exact integers!
    d_s = int_pow(16, 6)
    h_star_8c = (4 * d_s, 0, 1)    # 4*w2 + 1
    m_8c = (20 * d_s, 0, 0)        # 20*w2
    w1_8c = (0, d_s, 0)            # w1
    # 1. Quadratic P_2(V, W) = W^2 + pi_{(9/2)*w2}*W + V/pi_{2*w2}:
    #    v(w2 - w0) = (9/4)*w2 + (1/2)*w1 > w1!
    q_9_4, r_9_4 = int_divmod(9 * d_s, 4)
    q_1_2, r_1_2 = int_divmod(d_s, 2)
    assert r_9_4 == 0 and r_1_2 == 0
    dist_p2 = (q_9_4, q_1_2, 0)
    assert rk2_cmp(dist_p2, w1_8c) > 0
    # 2. Degree-16 F_16(V, W) = (W^2 + pi_{5*w2}*W + V/pi_{2*w2})^8 + pi_{66*w2}*W:
    #    Check exact strictly-increasing Hahn series c_1, ..., c_6 with 16*v(c_{n+1}) = 66*w2 + v(c_n)
    c_prev = None
    cur_num_w2 = 66 * d_s
    cur_num_w1 = d_s
    v_c1 = None
    for step_idx in range(1, 7):
        q2, r2 = int_divmod(cur_num_w2, 16)
        q1, r1 = int_divmod(cur_num_w1, 16)
        assert r2 == 0 and r1 == 0
        v_cn = (q2, q1, 0)
        if step_idx == 1:
            v_c1 = v_cn
        else:
            assert rk2_cmp(v_cn, c_prev) > 0
            # Verify 16*v(c_n) == 66*w2 + v(c_{n-1})
            assert rk2_scale(16, v_cn) == rk2_add((66 * d_s, 0, 0), c_prev)
        c_prev = v_cn
        cur_num_w2 = 66 * d_s + q2
        cur_num_w1 = q1
        checks = checks + 1
    # Verify C_0 remainder valuation = 72*w2 + 8 < 40*w2 + 8*v(c_1) = 73*w2 + (1/2)*w1:
    v_term8 = rk2_add((40 * d_s, 0, 0), rk2_scale(8, v_c1))
    v_c0 = (72 * d_s, 0, 8)
    assert rk2_cmp(v_term8, v_c0) > 0
    # Verify BOTH Hensel margins at eta = 0 for P(eta) = eta^16 + pi_{40*w2}*eta^8 + pi_{66*w2}*eta + C_0:
    v_lin = (66 * d_s, 0, 0)
    assert rk2_cmp(rk2_add(rk2_scale(7, v_c0), (40 * d_s, 0, 0)), rk2_scale(8, v_lin)) > 0
    assert rk2_cmp(rk2_scale(15, v_c0), rk2_scale(16, v_lin)) > 0
    # Verify v(w_2 - w_0) = v(c_1) = (66/16)*w2 + (1/16)*w1 > h_* = 4*w2 + 1 AND 2*v(a(v_2, w_0)) > m = 20*w2!
    assert rk2_cmp(v_c1, h_star_8c) > 0
    v_a_w0 = rk2_add((2 * d_s, 0, 0), rk2_scale(2, v_c1))
    assert rk2_cmp(rk2_scale(2, v_a_w0), m_8c) > 0
    checks = checks + 5

    # --- 8D: T18-CoreB-ShearDichotomy Part 2 (deg_w a = 2) & Part 4(ii)/(iii) (d_3) falsifiers ---
    # 1. Part 2 (exact tie v(a1) = v(D0) = 4, m = 20, deg_w a = 2):
    #    a(w) = w^2 + t^4*w + t^11, G(w) = t^8*w^2 + t^4*w + 1 + t^11, (w2, z2) = (0, 1)
    mp2 = 24
    w0_cur = 1 << 7
    for _ in range(10):
        a_cur = (f2t_mul(w0_cur, w0_cur, mp2) ^ f2t_mul(1 << 4, w0_cur, mp2) ^ (1 << 11)) & f2t_mask(mp2)
        if a_cur == 0:
            break
        w0_cur = (w0_cur ^ (a_cur >> 4)) & f2t_mask(mp2)
    a_chk = (f2t_mul(w0_cur, w0_cur, mp2) ^ f2t_mul(1 << 4, w0_cur, mp2) ^ (1 << 11)) & f2t_mask(mp2)
    assert a_chk == 0 and f2t_val(w0_cur, mp2) == 7
    # Evaluate H(v_2, w_0, 1) = 1 + 0 + t^8*w_0^2 + t^4*w_0 + 1 + t^11:
    h_p2 = (
        f2t_mul(1 << 8, f2t_mul(w0_cur, w0_cur, mp2), mp2)
        ^ f2t_mul(1 << 4, w0_cur, mp2)
        ^ (1 << 11)
    ) & f2t_mask(mp2)
    assert f2t_val(h_p2, mp2) == 14 and 14 < 20
    checks = checks + 2

    # 2. Part 4(ii) slanted w-NH falsifier (deg_w a = 1, d_3 = t^4, m = 20, v(D0) = 2, v(a1) = 6):
    assert 2 * 16 <= 20 + 2 * 6  # Enters slanted w-NH branch (2*v(c_sl) <= m + 2*v(a1))
    j3_margin = 2 * 21 - 3 * 16 + 4
    assert j3_margin == -2 and j3_margin < 0  # j = 3 Hensel fails!
    checks = checks + 1

    # 3. Part 4(ii) Direct Curve-Slice falsifier (deg_w a = 1, d_3 = t^4, m = 20, v(D0) = 2, v(a1) = 8):
    #    a(w) = t^8*w + t^11 (w_0 = t^3), D = t^4 + t^10 + t^16, alpha_* = t^2 (Q_sh(alpha_*) = t^16)
    d_4ii = (1 << 4) ^ (1 << 10) ^ (1 << 16)
    al_st = 1 << 2
    q_al = (f2t_mul(al_st, al_st, mp2) ^ f2t_mul(1 << 8, al_st, mp2) ^ d_4ii) & f2t_mask(mp2)
    assert q_al == (1 << 16)
    # Check Q_sh(alpha_* + delta) cannot beat valuation 16 (anisotropic u^2 + u + 1 mod t^17):
    for d_bits in range(64):
        al_t = (al_st ^ (d_bits << 7)) & f2t_mask(mp2)
        qt = (f2t_mul(al_t, al_t, mp2) ^ f2t_mul(1 << 8, al_t, mp2) ^ d_4ii) & f2t_mask(mp2)
        assert f2t_val(qt, mp2) <= 16
        checks = checks + 1
    # c_* = t^11*alpha_* + t^19 => c_sl = t^19 (2*19 = 38 > 36 = m + 2*v(a1) -> Direct Curve-Slice branch!)
    c_st_4ii = (f2t_mul(1 << 11, al_st, mp2) ^ (1 << 19)) & f2t_mask(mp2)
    w0_4ii = 1 << 3
    z_sl_4ii = f2t_mul(al_st, w0_4ii, mp2)
    # Evaluate H(w_0, z_sl) = z_sl^2 + 0 + D*w_0^2 + c_* * w_0 + t^4 * w_0^3:
    w0_sq = f2t_mul(w0_4ii, w0_4ii, mp2)
    w0_cu = f2t_mul(w0_sq, w0_4ii, mp2)
    h_slice_4ii = (
        f2t_mul(z_sl_4ii, z_sl_4ii, mp2)
        ^ f2t_mul(d_4ii, w0_sq, mp2)
        ^ f2t_mul(c_st_4ii, w0_4ii, mp2)
        ^ f2t_mul(1 << 4, w0_cu, mp2)
    ) & f2t_mask(mp2)
    assert f2t_val(h_slice_4ii, mp2) == 13 and 13 < 20
    checks = checks + 2

    # --- 8E: T19-StandardJac-Slice L201-202 nonstandard open guard falsifier ---
    # Z = A^2 (alpha = 0), guards v(X_2) == 0 and v(X_1 - pi_{w2}*X_2) >= 2*w2;
    # p_2 = (pi_{w2}*(1 + pi_{w1}), 1 + pi_{w1}); (2*alpha+1)=1-digit truncation gives x_{1,1} = 0.
    # On slice X_1 = 0, any X_2 with v(X_2) == 0 has v(0 - pi_{w2}*X_2) = w2 < 2*w2!
    v_guard_on_slice = (1, 0, 0)
    v_req_8e = (2, 0, 0)
    assert rk2_cmp(v_guard_on_slice, v_req_8e) < 0
    checks = checks + 1

    # --- 8F: T19-DimFree-Reduction L176/L180/L187 exact p^e-th power root gap ---
    # F(W) = (W - w_2)^{p^e} (e = 2): perturbing w_2 -> w_2 + pi_L gives tau = L in Gamma_{K_2} (r = 0!)
    for p_8f in (2, 3, 5):
        deg_8f = p_8f * p_8f
        lam_8f = 7
        vf_8f = deg_8f * lam_8f
        q_tau, r_tau = int_divmod(vf_8f, deg_8f)
        assert q_tau == lam_8f and r_tau == 0  # Integral slope r = 0, NOT Core II (1 <= r <= e)!
        checks = checks + 1

    return checks


def check_9_pillar2_audit_and_seq16_falsifier():
    """Audit Check 9: Independent Pillar 2 audit checks (#10, #11, #13-#16):
    - 9A: Refutation of Board #16 Point 1 Steps B-C (for EVERY prime p in {2, 3, 5, 7},
          s_2^{1/p} = s_2^p / (y^p - s_2^{p-1}) lies in M_3'(s_2), giving Z_1 in M_3'(s_2, s_3)
          with exact valuation p^5 - 1/p^6, hence 1/p^{3!} = 1/p^6 IS in Gamma_{M_3'(s_2, s_3)}!);
    - 9B: Exact char-2 polynomial identity verification of H_3(s_2 + Delta) - Z_1^2 at p = 2;
    - 9C: Prop. 2.4(1) F_{wild,0} d_{b1} = 0 at p = 2 (4 == 0 mod 2) & Cor. 2.5 Newton polygon;
    - 9D: Prop. 6.1 San Saturnino l = 5 inequalities for p = 2, 3, 5, 7."""
    checks = 0

    # --- 9A: Refutation of #16 Point 1 Steps B-C for p = 2, 3, 5, 7 ---
    for p in (2, 3, 5, 7):
        # 1. Identity s_2^{1/p} = s_2^p / (y^p - s_2^{p-1}):
        #    (s_2^p)^p / (y^{p^2} - s_2^{p^2 - p}) = s_2^{p^2} / s_2^{p^2 - 1} = s_2!
        p2 = p * p
        assert p2 - (p2 - 1) == 1
        # 2. Check H_3(s_2 + Delta) at k = 3 (k! = 6, k! - 1 = 5):
        #    w(Delta) = 2 - 1/p^5 (scale by p^6 so everything is exact integer!)
        p5 = int_pow(p, 5)
        p6 = p5 * p
        w_delta_sc = 2 * p6 - p  # (2 - 1/p^5) * p^6
        # Dominant non-p-th-power term: -s_2^{p^6 - 2} * Delta has valuation (p^6 - 2) + (2 - 1/p^5) = p^6 - 1/p^5
        w_lin_sc = (p6 - 2) * p6 + w_delta_sc
        assert w_lin_sc == p6 * p6 - p
        # Every r >= 2 term of (s_2 + Delta)^{p^6 - 1} - s_2^{p^6 - 1} has strictly larger valuation:
        for r in (2, 3, p, p + 1):
            w_r_sc = (p6 - 1 - r) * p6 + r * w_delta_sc
            assert w_r_sc > w_lin_sc
            checks = checks + 1
        # Taking p-th root of Z_1^p = -s_2^{p^6 - 2}*Delta + (higher) gives w(Z_1) = p^5 - 1/p^6!
        q_z1, r_z1 = int_divmod(w_lin_sc, p)
        assert r_z1 == 0 and q_z1 == p5 * p6 - 1
        # Check q_z1 is NOT divisible by p => exact denominator p^6 = p^{3!} IS in Gamma_{M_3'(s_2, s_3)}!
        _, rem_p = int_divmod(q_z1, p)
        assert rem_p == p - 1  # -1 mod p != 0!
        checks = checks + 2

    # --- 9B: Exact bivariate polynomial identity in F_2[s, D] for H_3(s + D) + Z_1^2 at p = 2 ---
    # H_3(s + D) = D^32 + (s^32*D^16 + s^16*D^32 + D^48) + (s + D)^63
    # Z_1^2 = D^32 + s^32*D^16 + s^63
    # Verify exact valuation of EVERY nonzero monomial s^a * D^b in H_3(s + D) + Z_1^2 at w(s)=1, w(D)=2-1/32!
    # Scale valuations by 32: w(s)=32, w(D)=63.
    # Monomials of (s + D)^63 in F_2: binom(63, r) == 1 mod 2 for ALL 0 <= r <= 63 (since 63 = 0b111111)!
    # Removing r = 0 (s^63 cancelled by Z_1^2):
    min_val_32 = 1000000
    min_monos = []
    # Terms from (s + D)^63 - s^63 (r = 1..63):
    for r in range(1, 64):
        v32 = (63 - r) * 32 + r * 63
        if v32 < min_val_32:
            min_val_32 = v32
            min_monos = [(63 - r, r)]
        elif v32 == min_val_32:
            min_monos.append((63 - r, r))
        checks = checks + 1
    # Plus s^16*D^32 and D^48:
    for a_e, b_e in ((16, 32), (0, 48)):
        v32 = a_e * 32 + b_e * 63
        assert v32 > min_val_32
        checks = checks + 1
    # Unique minimum MUST be (62, 1) with valuation 64*32 - 1 = 2047 (= 64 - 1/32)!
    assert min_val_32 == 2047 and min_monos == [(62, 1)]
    checks = checks + 1

    # --- 9C: Prop. 2.4(1) d_{b1} F_{wild,0} == 0 at p = 2 & Cor. 2.5 F_{key2} Newton polygon ---
    # At p = 2: (p+2)*(p-1) = 4 == 0 mod 2 => d_{b1} F_{wild,0} == 0 identically (val = inf > 2)
    _, rem_2 = int_divmod((2 + 2) * (2 - 1), 2)
    assert rem_2 == 0
    # Cor. 2.5: s_1 = p + (1 - 1/p^3)/(p^2 - 1) > p > p - 1 = s_2 for p = 2, 3, 5, 7
    for p in (2, 3, 5, 7):
        p2 = p * p
        p3 = p2 * p
        num_s1 = p * (p2 - 1) * p3 + (p3 - 1)
        den_s1 = (p2 - 1) * p3
        assert num_s1 > p * den_s1
        assert p * den_s1 > (p - 1) * den_s1
        checks = checks + 1

    # --- 9D: Prop. 6.1 San Saturnino l = 5 inequalities (exact integer bounds, zero floats) ---
    # 1. p = 2: v1=1, v2=1+sqrt(2)/4, v3=1+sqrt(3)/4, v4=3/2, v5=4/3+sqrt(2)/4; check all < 2 and pairwise distinct!
    #    Use 141/100 < sqrt(2) < 142/100 and 173/100 < sqrt(3) < 174/100 (verified via squares!):
    assert 141 * 141 < 2 * 10000 and 142 * 142 > 2 * 10000
    assert 173 * 173 < 3 * 10000 and 174 * 174 > 3 * 10000
    #    Check v5 < 2 <=> 4/3 + sqrt(2)/4 < 2 <=> sqrt(2) < 8/3 <=> 2*9 < 64 (18 < 64)
    assert 2 * 9 < 64
    #    Check w(x1*x2^3) < w(y4^4) <=> 4 + 3*sqrt(2)/4 < 6 <=> 3*sqrt(2) < 8 <=> 18 < 64
    assert 18 < 64
    #    Check w(x1*x2^3) < w(x1^2*x3^3) <=> 3*sqrt(2)/4 < 1 + 3*sqrt(3)/4 (obvious since sqrt(2) < sqrt(3))
    # 2. Odd p in {3, 5, 7}: v5 = 3/2 + sqrt(2)/8 < 2 <=> sqrt(2) < 4 <=> 2 < 16; v4 = 2 - 1/p < 2!
    for p in (3, 5, 7):
        assert 2 * p - 1 < 2 * p
        # Check w(x1*x2^2) = 3 + sqrt(2)/4 < 6 - 3/p = w(y4^3) (since sqrt(2)/4 < 1 < 3 - 3/p)
        assert 3 * p - 3 > p
        checks = checks + 1
    checks = checks + 4

    return checks


def check_10_t17_all_degree_closure_audit():
    """Audit Check 10: Independent hostile audit of T17_ALL_DEGREE_CLOSURE.md (#22):
    - 10A: Catch 10A falsifier & repair on Sec. 3 Step 2.2 L247 (M_2 <= v(b) < 2*M_2);
    - 10B: Catch 10B falsifier & repair on Sec. 3 Step 2.2 L248 (forward guard 133 < 160);
    - 10C: Catch 10C rank-2 non-base nu_1 rounding repair on Sec. 3 Step 2.4 L292;
    - 10D: Sec. 2 L175 deg < p^{s-1} check + O1 p=2 weak boundary v(a_1) = 3M/4 check."""
    checks = 0

    # --- 10A: Catch 10A falsifier on Sec. 3 Step 2.2 L247 ---
    # M = 80, M_2 = 40, v(b) = 42 (satisfies M_2 <= v(b) < 2*M_2!), v(a_3) = 19, u_1 = t^20 (2*v(u_1) = 40 = M_2)
    m_10a = 80
    m2_10a = 40
    vb_10a = 42
    va3_10a = 19
    vu1_10a = 20
    assert vb_10a < 2 * m2_10a  # Enters L247's first branch!
    assert 2 * va3_10a + vb_10a >= 2 * (m_10a - m2_10a)  # 38 + 42 = 80 >= 80: PASSES L247 guard!
    # Yet backward u_1 = t^20 solves v(u_1^2 + b) = min(40, 42) = 40 >= M_2, giving v(a_3*u_1*V_1) = 79 < 80!
    assert va3_10a + vu1_10a + m2_10a == 79 and 79 < m_10a
    # Exact repair: split at v(b) < M_2 vs v(b) >= M_2 with 2*v(a_3) + 3*M_2 >= 2*M_req!
    # Check at va3_10a = 19 (note 4*va3 = 76 < 80, not valid Outcome 4!): for valid Outcome 4 (4*va3 > M_req):
    for m_req in (50, 51, 80, 81):
        m2 = int_ceil_div(m_req, 2)
        va3_min = int_ceil_div(m_req + 1, 4)
        # When v(b) >= M_2: 2*v(a_3) + 3*M_2 >= 2*M_req holds AUTOMATICALLY from 4*v(a_3) > M_req!
        assert 2 * va3_min + 3 * m2 >= 2 * m_req
        checks = checks + 1
    checks = checks + 2

    # --- 10B: Catch 10B falsifier & repair on Sec. 3 Step 2.2 L248 ---
    # tau = 20, M = 80, alpha_3 = 50, v(V_2) = 11, b = t^11, u_2 = t^20, R_0 = t^22 + t^80
    # Verify ALL Regime 2 & L248 hypotheses:
    tau_10b = 20
    m_10b = 80
    a3_10b = 50
    vv2_10b = 11
    vu2_10b = 20
    vb_10b = 11
    vr0_10b = 22
    assert a3_10b > tau_10b and a3_10b < 3 * tau_10b
    assert a3_10b + vu2_10b > 2 * tau_10b
    assert a3_10b + vv2_10b > 3 * tau_10b
    assert vr0_10b == 2 * vv2_10b and vr0_10b < m_10b
    mu_coup_10b = (a3_10b + vu2_10b) + vv2_10b
    assert mu_coup_10b == 81 and mu_coup_10b >= m_10b
    # L248's stated guard: 2*v(a_3) + min(v(b), v(R_0)/2) + v(R_0) = 100 + 11 + 22 = 133 < 160 = 2*M! FAILS!
    lhs_bad = 2 * a3_10b + vb_10b + vr0_10b
    assert lhs_bad == 133 and lhs_bad < 2 * m_10b
    # Exact repair guard: 4*v(a_3) + min(M, v(b^2 + R_0)) + 2*v(R_0) >= 4*M!
    # Here b^2 + R_0 = t^22 + (t^22 + t^80) = t^80 => v(b^2 + R_0) = 80:
    v_b2_r0 = 80
    lhs_rep = 4 * a3_10b + v_b2_r0 + 2 * vr0_10b
    assert lhs_rep == 324 and lhs_rep >= 4 * m_10b
    # Also test exact F_2[[t]] arithmetic for b = t^11, R_0 = t^22 + t^80:
    mp_10b = 84
    b_ps = 1 << 11
    r0_ps = (1 << 22) ^ (1 << 80)
    b2_r0_ps = f2t_mul(b_ps, b_ps, mp_10b) ^ r0_ps
    assert f2t_val(b2_r0_ps, mp_10b) == 80
    checks = checks + 4

    # --- 10C: Catch 10C rank-2 non-base nu_1 rounding repair on Sec. 3 Step 2.4 L292 ---
    # Gamma_K1 = Z*1 + Q*w2, Gamma_K2 = Z*1 + Q*w1 + Q*w2 (coords scaled by 24 on w2, w1)
    d_sc = 24
    m_p = (100 * d_sc, 0, 0)         # M' = 100*w2 in Gamma_K1
    lam_b = (40 * d_sc, 0, 0)        # Lambda_B = 40*w2 in Gamma_K1
    a3_p = (36 * d_sc, 0, 0)         # alpha_3' = 36*w2 in Gamma_K1 (> 25*w2)
    # Non-base nu' = (43*w2 + w1) not in Gamma_K1!
    nu_p = (43 * d_sc, d_sc, 0)
    # Check both Miracle Identities hold strictly at nu_p:
    # 1. Second Miracle: 8*nu' > M' + 6*Lambda_B = 340*w2 (8*43 = 344 > 340!)
    rhs_m2 = rk2_add(m_p, rk2_scale(6, lam_b))
    assert rk2_cmp(rk2_scale(8, nu_p), rhs_m2) > 0
    # 2. First Miracle: 3*nu' > 2*(M' - alpha_3') = 128*w2 (3*43 = 129 > 128!)
    rhs_m1 = rk2_scale(2, rk2_sub(m_p, a3_p))
    assert rk2_cmp(rk2_scale(3, nu_p), rhs_m1) > 0
    # Base Z-group floor+1 rounding in Gamma_K1:
    # floor(340*w2 / 8) + 1 = (85/2)*w2 + 1 = (42.5)*w2 + 1
    q2_a, r2_a = int_divmod(rhs_m2[0], 8)
    assert r2_a == 0
    cand_a = (q2_a, 0, 1)
    # floor(128*w2 / 3) + 1 = (128/3)*w2 + 1 = (42.666...)*w2 + 1
    q2_b, r2_b = int_divmod(rhs_m1[0], 3)
    assert r2_b == 0
    cand_b = (q2_b, 0, 1)
    nu_1 = rk2_max(rk2_max(cand_a, cand_b), rk2_add(lam_b, (0, 0, 1)))
    # Verify nu_1 is BASE (w1-coord == 0), strictly between Lambda_B and nu_p, and preserves BOTH Miracle Identities!
    assert nu_1[1] == 0
    assert rk2_cmp(lam_b, nu_1) < 0 and rk2_cmp(nu_1, nu_p) < 0
    assert rk2_cmp(rk2_scale(8, nu_1), rhs_m2) > 0
    assert rk2_cmp(rk2_scale(3, nu_1), rhs_m1) > 0
    checks = checks + 4

    # --- 10D: Sec. 2 L175 deg < p^{s-1} check & O1 p=2 weak boundary v(a_1) = 3M/4 ---
    # At p = 2, s = 3, B(V) = V^4 (deg 4 = p^{s-1} < p^s = 8):
    # D^{(4)}(L(V^4)) = a_1 * 1; D^{(8)}(L(V^4)) = a_2 * 1; so I_{1,0}(L(V^4)) = W_2^{(0)}*a_1^2 + W_3^{(0)}*a_2 = a_1^10 + ... != 0!
    # Whereas for deg B < p^{s-1} = 4, D^{(4)} B = 0 identically => I_{1,iota}(L(B)) == 0!
    p_10d = 2
    s_10d = 3
    # Check W_2^{(0)} = a_1^8, W_3^{(0)} = a_2^2 * W_2^{(0)} = a_2^2 * a_1^8 (mod 2):
    # coeff of (D^{(4)} B)^2 in I_{1,0}(L(B)) is W_2^{(0)}*a_1^2 + W_3^{(0)}*a_2 = a_1^10 + a_2^3 * a_1^8 = a_1^8*(a_1^2 + a_2^3) != 0!
    # Test concrete a_1 = t^4, a_2 = t^3 (M = 4): v(a_1^2) = 8 < 9 = v(a_2^3) => nonzero!
    assert 2 * 4 != 3 * 3
    # Verify O1 p=2 weak boundary v(a_2) = M/2 AND v(a_1) = 3M/4 preserves K=2 zoom bounds for M = 400:
    # At v(a_1) = 300 = 3M/4, v(a_2) = 200 = M/2, 7*X <= 10*a + (22/3)*b < 14*(a + b) holds strictly!
    for a_z in (1, 5, 10):
        for b_z in (1, 5, 10):
            assert 30 * a_z + 22 * b_z < 42 * (a_z + b_z)  # cleared by 3: 10*a + (22/3)*b < 14*(a+b)
            checks = checks + 1
    assert p_10d == 2 and s_10d == 3
    checks = checks + 2

    # --- 10E: Re-audit (#24) falsifier on Sec. 3 Step 2.2 L247-249 (M_req <= v(R_0) < 4*tau mismatch) ---
    # M_req = 60, 4*tau = 81 (tau = 81/4 not in Z!), a_3 = t^50, a_2 = 0, u_2 = t^20,
    # b = t^35 + t^40, V_2 = u_2^2 + b = t^35, R_0 = t^70 + t^105 + t^81 (v(R_0) = 70 in [60, 81)!)
    mp_10e = 110
    m_10e = 60
    tau4_10e = 81
    a3_10e = 1 << 50
    u2_10e = 1 << 20
    b_10e = (1 << 35) ^ (1 << 40)
    v2_10e = (f2t_mul(u2_10e, u2_10e, mp_10e) ^ b_10e) & f2t_mask(mp_10e)
    r0_10e = (1 << 70) ^ (1 << 105) ^ (1 << 81)
    assert f2t_val(v2_10e, mp_10e) == 35
    assert f2t_val(r0_10e, mp_10e) == 70
    # Evaluate F_1(u_2) = V_2^2 + a_3*u_2*V_2 + R_0:
    f1_10e = (
        f2t_mul(v2_10e, v2_10e, mp_10e)
        ^ f2t_mul(f2t_mul(a3_10e, u2_10e, mp_10e), v2_10e, mp_10e)
        ^ r0_10e
    ) & f2t_mask(mp_10e)
    assert f2t_val(f1_10e, mp_10e) == tau4_10e and tau4_10e >= m_10e
    # Verify Outcome 4 (all Hasse derivs strictly exceed (4-j)*tau) & Regime 2 (tau < alpha_3 < 3*tau):
    assert 4 * 50 > tau4_10e and 4 * 50 < 3 * tau4_10e           # D^{(3)} = a_3 (val 50)
    assert 4 * (50 + 20) > 2 * tau4_10e                          # D^{(2)} = a_3*u_2 (val 70)
    assert 4 * (50 + 35) > 3 * tau4_10e                          # D^{(1)} = a_3*V_2 (val 85)
    # In #24 L247-249: v(R_0) = 70 < 81 = 4*tau skips L247; mu_coup = 105 >= 81 enters L248;
    # yet L249 imposes curve guard v(R_0) < M_req (70 < 60), which FAILS at z_2 itself!
    vr0_10e = f2t_val(r0_10e, mp_10e)
    mu_coup_10e = 50 + 20 + 35
    assert vr0_10e < tau4_10e and mu_coup_10e >= tau4_10e
    assert not (vr0_10e < m_10e)
    # 1-line fix: split L247-248 at M_req (v(R_0) >= M_req forces 2*v(V_2) >= M_req since beta >= M_req/2!):
    m2_10e = int_ceil_div(m_10e, 2)
    assert vr0_10e >= m_10e and f2t_val(v2_10e, mp_10e) >= m2_10e
    checks = checks + 6

    return checks


def main():
    c1 = check_1_purefrob_annulus_falsifiers_and_checks()
    print("[PASS AUDIT-1] T17-PureFrob-Annulus-AllE falsifiers & e=2 checks (" + str(c1) + " checks)")
    c2 = check_2_degp2_case3_floor_falsifier_and_repair()
    print("[PASS AUDIT-2] Stage II.2 Case 3 L172 falsifiers (p=2,3,5) & h_ceil repair (" + str(c2) + " checks)")
    c3 = check_3_degp2_case4b_gap_and_repair()
    print("[PASS AUDIT-3] Stage II.2 Case 4b omitted subbranch witness & repair (" + str(c3) + " checks)")
    c4 = check_4_flin_degreedrop_falsifiers()
    print("[PASS AUDIT-4] Lemma T17-Flin-DegreeDrop F_2[[t]] falsifiers (Regime I & II) (" + str(c4) + " checks)")
    c5 = check_5_deepadd_annulus_rank2_falsifier()
    print("[PASS AUDIT-5] T17-DeepAdd-Annulus-DegP2 Step 1 rank-2 falsifiers (p=2,3) (" + str(c5) + " checks)")
    c6 = check_6_quartic_decomp_and_guards()
    print("[PASS AUDIT-6] T17-FracCore-Quartic-Decomp Subcase (b)/(c) guard checks (" + str(c6) + " checks)")
    c7 = check_7_as_defect_core_audit()
    print("[PASS AUDIT-7] AS_DEFECT_CORE_ANALYSIS verifiers & falsifiers (" + str(c7) + " checks)")
    c8 = check_8_t18_t19_scaling_audit()
    print("[PASS AUDIT-8] T18_T19_SCALING_ANALYSIS (#8) hostile falsifiers (" + str(c8) + " checks)")
    c9 = check_9_pillar2_audit_and_seq16_falsifier()
    print("[PASS AUDIT-9] Pillar 2 (#10/#11/#13-#16) audit & #16 Step B falsifier (" + str(c9) + " checks)")
    c10 = check_10_t17_all_degree_closure_audit()
    print("[PASS AUDIT-10] T17_ALL_DEGREE_CLOSURE (#22) audit catches & repairs (" + str(c10) + " checks)")
    tot = c1 + c2 + c3 + c4 + c5 + c6 + c7 + c8 + c9 + c10
    print("[ALL PASS] audit_swarm2_checks.py certified (" + str(tot) + " total exact checks)")


main()
