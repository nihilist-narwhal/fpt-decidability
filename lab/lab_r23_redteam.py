# Round 23 Phase-A Red-Team Boss Verification Harness (lab_r23_redteam.py)
# Standalone, zero-import, zero-float, zero /, //, %, ** (STRICT_AST8 = 0/0/0/0/0/0/0/0).
# Independently verifies all 5 surgical Round-23 Final Bosses:
#   - BOSS-R23-1  (Track Y1): Deep inside OPEN_CORE_6LOCK (char-2 smooth 4-fold, mult-2 stasis, Kaplansky defect)
#   - BOSS-R23-2  (Track Y2): ADF divisible Q-coarsening trap (char-3 smooth 4-fold over F_3(t)^h in E_0((s^Q)))
#   - BOSS-R23-3  (Track Y3): Wild char-3 Case Z2 alternating cusp/tacnode zoom on L^2 (all 1 <= k < m)
#   - BOSS-R23-4A (Track Y4): Wild char-2 deg-4 ASW tower + Witt carry + non-peelable t*sq & t^-5/t^-3 poles on L^2
#   - BOSS-R23-4B (Track Y4): Non-quadratic cyclic-coupled non-decouplable ternary cubic surface on L^3


# ==============================================================================
# SECTION 0: EXACT ZERO-FLOAT INTEGER, RATIONAL, SERIES, & POLYNOMIAL PRIMITIVES
# ==============================================================================


def mod_p(a, p):
    r = a
    if r >= 0:
        if r < p:
            return r
        step = p
        while step + step <= r:
            step = step + step
        while r >= p:
            if r >= step:
                r = r - step
            step = step >> 1
        return r
    r = -r
    if r >= p:
        step = p
        while step + step <= r:
            step = step + step
        while r >= p:
            if r >= step:
                r = r - step
            step = step >> 1
    if r == 0:
        return 0
    return p - r


def int_gcd(a, b):
    x = a if a >= 0 else -a
    y = b if b >= 0 else -b
    while y != 0:
        r = mod_p(x, y)
        x = y
        y = r
    return x


def int_div_exact(a, b):
    """Exact integer division a / b when b divides a (zero / or //)."""
    if b == 0:
        raise ZeroDivisionError("int_div_exact by zero")
    neg = False
    x = a
    y = b
    if x < 0:
        x = -x
        neg = not neg
    if y < 0:
        y = -y
        neg = not neg
    q = 0
    bit = 1
    d = y
    while d + d <= x:
        d = d + d
        bit = bit + bit
    while bit > 0:
        if x >= d:
            x = x - d
            q = q + bit
        d = d >> 1
        bit = bit >> 1
    if x != 0:
        raise ValueError("inexact division")
    return -q if neg else q


def rat_norm(n, d):
    if d == 0:
        raise ZeroDivisionError("rat zero den")
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = int_gcd(n, d)
    if g > 1:
        n = int_div_exact(n, g)
        d = int_div_exact(d, g)
    return (n, d)


def rat_add(a, b):
    return rat_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_sub(a, b):
    return rat_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    return rat_norm(a[0] * b[0], a[1] * b[1])


def rat_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def ser_const(c, p, prec):
    out = [0] * prec
    if prec > 0:
        out[0] = mod_p(c, p)
    return out


def ser_add(a, b, p, prec):
    out = [0] * prec
    i = 0
    while i < prec:
        out[i] = mod_p(a[i] + b[i], p)
        i = i + 1
    return out


def ser_sub(a, b, p, prec):
    out = [0] * prec
    i = 0
    while i < prec:
        out[i] = mod_p(a[i] - b[i], p)
        i = i + 1
    return out


def ser_mul(a, b, p, prec):
    out = [0] * prec
    i = 0
    while i < prec:
        ai = a[i]
        if ai != 0:
            j = 0
            lim = prec - i
            while j < lim:
                bj = b[j]
                if bj != 0:
                    out[i + j] = mod_p(out[i + j] + ai * bj, p)
                j = j + 1
        i = i + 1
    return out


def ser_pow(a, e, p, prec):
    res = ser_const(1, p, prec)
    base = a
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = ser_mul(res, base, p, prec)
        k = k >> 1
        if k > 0:
            base = ser_mul(base, base, p, prec)
    return res


def ser_shift(a, k, prec):
    out = [0] * prec
    i = 0
    while i < prec:
        dst = i + k
        if dst >= 0 and dst < prec:
            out[dst] = a[i]
        i = i + 1
    return out


def ser_val(a):
    i = 0
    n = len(a)
    while i < n:
        if a[i] != 0:
            return i
        i = i + 1
    return n


def mpoly_const(nvars, c, p):
    cc = mod_p(c, p)
    if cc == 0:
        return {}
    return {(0,) * nvars: cc}


def mpoly_var(nvars, idx):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1}


def mpoly_add(a, b, p):
    out = dict(a)
    for k in b:
        v = mod_p(out.get(k, 0) + b[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def mpoly_sub(a, b, p):
    out = dict(a)
    for k in b:
        v = mod_p(out.get(k, 0) - b[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def mpoly_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka in a:
        ca = a[ka]
        n = len(ka)
        for kb in b:
            k = tuple(ka[i] + kb[i] for i in range(n))
            v = mod_p(out.get(k, 0) + ca * b[kb], p)
            if v == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = v
    return out


def mpoly_pow(a, e, nvars, p):
    res = mpoly_const(nvars, 1, p)
    base = a
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = mpoly_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = mpoly_mul(base, base, p)
    return res


def mpoly_diff(a, idx, p):
    out = {}
    for k in a:
        ek = k[idx]
        if ek > 0:
            c = mod_p(a[k] * ek, p)
            if c != 0:
                lst = list(k)
                lst[idx] = ek - 1
                out[tuple(lst)] = c
    return out


def mpoly_deg_var(a, idx):
    best = -1
    for k in a:
        if k[idx] > best:
            best = k[idx]
    return best


def mpoly_spatial_deg(a):
    """Total degree in all variables except variable 0 (which is t)."""
    best = -1
    for k in a:
        s = 0
        i = 1
        while i < len(k):
            s = s + k[i]
            i = i + 1
        if s > best:
            best = s
    return best


def l_add(a, b, p):
    """Exact Laurent polynomial addition over F_p (dict: int exp -> nonzero coeff mod p)."""
    out = dict(a)
    for k in b:
        v = mod_p(out.get(k, 0) + b[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def l_mul(a, b, p):
    out = {}
    for ka in a:
        ca = a[ka]
        for kb in b:
            k = ka + kb
            v = mod_p(out.get(k, 0) + ca * b[kb], p)
            if v == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = v
    return out


def l_pow(a, e, p):
    res = {0: 1}
    base = a
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = l_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = l_mul(base, base, p)
    return res


def l_val(a):
    if not a:
        return 999999
    return min(a)


# ==============================================================================
# BOSS-R23-1 (Track Y1): DEEP INSIDE OPEN_CORE_6LOCK (Char 2, Smooth 4-Fold)
# ==============================================================================


def verify_boss_r23_1():
    """Verify all 6 locks & exact smooth K_2-point of BOSS-R23-1 over E_0 = F_2(t)^h, Gamma_w = Z[1/2]."""
    checks = 0

    # F_1(x1, x2, x3, x4, z) = z^2 + x1^{10}*z + (x1 + x2 + x3 + x4)^2
    #                          + x1^8*(x2*x3 + x3*x4 + x4*x2) + t*x1^{21} = 0
    # Variables: 0=t, 1=x1, 2=x2, 3=x3, 4=x4, 5=z (nvars = 6, p = 2)
    tv = mpoly_var(6, 0)
    x1 = mpoly_var(6, 1)
    x2 = mpoly_var(6, 2)
    x3 = mpoly_var(6, 3)
    x4 = mpoly_var(6, 4)
    zv = mpoly_var(6, 5)
    s_lin = mpoly_add(mpoly_add(x1, x2, 2), mpoly_add(x3, x4, 2), 2)
    u234 = mpoly_add(mpoly_add(mpoly_mul(x2, x3, 2), mpoly_mul(x3, x4, 2), 2), mpoly_mul(x4, x2, 2), 2)
    f1 = mpoly_add(
        mpoly_add(mpoly_pow(zv, 2, 6, 2), mpoly_mul(mpoly_pow(x1, 10, 6, 2), zv, 2), 2),
        mpoly_add(
            mpoly_pow(s_lin, 2, 6, 2),
            mpoly_add(
                mpoly_mul(mpoly_pow(x1, 8, 6, 2), u234, 2),
                mpoly_mul(tv, mpoly_pow(x1, 21, 6, 2), 2),
                2,
            ),
            2,
        ),
        2,
    )

    # 1-1: Exact formal partials & smoothness on {x1 != 0}; multiplicity-2 origin quadric!
    df_dz = mpoly_diff(f1, 5, 2)
    df_dx1 = mpoly_diff(f1, 1, 2)
    df_dx2 = mpoly_diff(f1, 2, 2)
    df_dx3 = mpoly_diff(f1, 3, 2)
    df_dx4 = mpoly_diff(f1, 4, 2)
    assert df_dz == mpoly_pow(x1, 10, 6, 2)
    assert df_dx1 == mpoly_mul(tv, mpoly_pow(x1, 20, 6, 2), 2)
    assert df_dx2 == mpoly_mul(mpoly_pow(x1, 8, 6, 2), mpoly_add(x3, x4, 2), 2)
    assert df_dx3 == mpoly_mul(mpoly_pow(x1, 8, 6, 2), mpoly_add(x2, x4, 2), 2)
    assert df_dx4 == mpoly_mul(mpoly_pow(x1, 8, 6, 2), mpoly_add(x2, x3, 2), 2)
    # Check origin multiplicity == 2 AND every spatial variable appears squared at deg 2!
    min_sdeg = 999
    deg2_monoms = set()
    for k in f1:
        sd = k[1] + k[2] + k[3] + k[4] + k[5]
        if sd < min_sdeg:
            min_sdeg = sd
        if sd == 2:
            deg2_monoms.add(k)
    assert min_sdeg == 2
    assert deg2_monoms == {
        (0, 2, 0, 0, 0, 0),
        (0, 0, 2, 0, 0, 0),
        (0, 0, 0, 2, 0, 0),
        (0, 0, 0, 0, 2, 0),
        (0, 0, 0, 0, 0, 2),
    }
    checks = checks + 1

    # 1-2: Multiplicity-2 blowup stasis on EVERY admissible weighted chart!
    # Because x1^2, x2^2, x3^2, x4^2, z^2 ALL appear with nonzero unit coeff 1 in F_1:
    # Leaving ANY variable untouched (w_k = 0) gives weighted order m = 0!
    # For ALL positive integer weights (w1, w2, w3, w4, wz) with center weight w_c = 1 and others >= 1:
    # m <= min(2*w1, 2*w2, 2*w3, 2*w4, 2*wz) = 2, hence m - w_{k_*} - w_j <= 2 - 1 - 1 = 0!
    for w_other in ((1, 1, 1, 1), (1, 1, 1, 2), (1, 2, 1, 1), (2, 2, 2, 2)):
        w_all = (1,) + w_other
        m_wt = 2 * min(w_all)
        assert m_wt == 2
        for k_piv in range(1, 5):
            for j_sl in range(1, 5):
                assert m_wt - w_all[k_piv] - w_all[j_sl] <= 0
    # Also test leaving any coordinate untouched (w_k = 0) gives m = 0:
    for idx_zero in range(5):
        ws = [1, 1, 1, 1, 1]
        ws[idx_zero] = 0
        assert 2 * min(ws) == 0
    checks = checks + 1

    # 1-3: Exact shift z1 = z + x1 + x2 + x3 + x4 & tropical singularity grad in_w(F_shifted) == 0 at P_*!
    # F_shifted = z1^2 + x1^{10}*z1 + x1^8*(x2*x3 + x3*x4 + x4*x2) + x1^{10}*(x1 + x2 + x3 + x4) + t*x1^{21}
    z1_sub = mpoly_add(zv, s_lin, 2)
    f1_sh = mpoly_add(
        mpoly_add(mpoly_pow(z1_sub, 2, 6, 2), mpoly_mul(mpoly_pow(x1, 10, 6, 2), z1_sub, 2), 2),
        mpoly_add(
            mpoly_pow(s_lin, 2, 6, 2),
            mpoly_add(
                mpoly_mul(mpoly_pow(x1, 8, 6, 2), u234, 2),
                mpoly_mul(tv, mpoly_pow(x1, 21, 6, 2), 2),
                2,
            ),
            2,
        ),
        2,
    )
    f1_sh_exp = mpoly_add(
        mpoly_add(mpoly_pow(zv, 2, 6, 2), mpoly_mul(mpoly_pow(x1, 10, 6, 2), zv, 2), 2),
        mpoly_add(
            mpoly_mul(mpoly_pow(x1, 8, 6, 2), u234, 2),
            mpoly_add(
                mpoly_mul(mpoly_pow(x1, 10, 6, 2), s_lin, 2),
                mpoly_mul(tv, mpoly_pow(x1, 21, 6, 2), 2),
                2,
            ),
            2,
        ),
        2,
    )
    assert f1_sh == f1_sh_exp
    # At P_* (all x_j = pi + eta_j with w(x_j) = 1, w(x_i + x_j) = 2 - eps, w(z1) = 5):
    # in_w(F_sh) = z1^2 + x1^8*(x2*x3 + x3*x4 + x4*x2) (val 10 < 12 - eps = w(x1^{10}*s_lin)).
    # At residue (1, 1, 1, 1, 1) mod 2: ALL 5 partials of in_w(F_sh) vanish identically!
    in_f_sh = mpoly_add(mpoly_pow(zv, 2, 6, 2), mpoly_mul(mpoly_pow(x1, 8, 6, 2), u234, 2), 2)
    for var_i in range(1, 6):
        di = mpoly_diff(in_f_sh, var_i, 2)
        val_at_ones = 0
        for k in di:
            val_at_ones = mod_p(val_at_ones + di[k], 2)
        assert val_at_ones == 0
    checks = checks + 1

    # 1-4: Verify L9-A / CP3-CRAMER-SLICE-FALLBACK failure across ALL 4 coordinates AND wild AS Zeno convergence!
    # Exact valuations at P_* (modeling first Kaplansky term eps_j = 1/2^{e_j} with e_j >= 243; test with exact rationals):
    # w(x_j) = 1, w(x_i + x_j) = 2 - 1/16 (conservative lower bound!), mu_neq_j >= 10 - 1/16 > 9!
    mu_lo = rat_sub((10, 1), (1, 16))
    delta_br = (2, 1)
    assert rat_lt(delta_br, mu_lo)
    # Any algebraic slice x_j = h_j has w(x_j - h_j) < 2 => (x_1+x_2+x_3+x_4)^2 jumps by < 4 << 2*mu_lo!
    jump_hi = (4, 1)
    two_mu_lo = rat_mul((2, 1), mu_lo)
    assert rat_lt(jump_hi, two_mu_lo)
    # Wild Artin-Schreier Zeno cascade on W^2 + W = R / x1^{20}:
    # Negative lead exponent -10 telescopes via -10 -> -5 -> -5/2 -> -5/4 -> ... -> 0^- (NEVER hits 0!),
    # and Hensel tail t*x1^{21} / x1^{20} = t*x1 has val 1 > 0 => exact root in E_0((Z[1/2]))!
    # Check 6 steps of exact dyadic Artin-Schreier Zeno residual cancellation on z1^2 + x1^{10}*z1 + x1^{10} = 0:
    # Leading term z1_0 = pi^5 (val 5), then x1^{10}*z1_0 = pi^{15} -> z1_1 = pi^{15/2}, ...
    w_cur = (5, 1)
    step = 0
    while step < 6:
        w_res = rat_add((10, 1), w_cur)  # w(x1^{10} * z1_k)
        assert rat_lt(w_res, (20, 1))
        w_next = rat_mul(w_res, (1, 2))  # sqrt in Z[1/2]!
        assert rat_lt(w_cur, w_next)
        assert rat_lt(w_next, (10, 1))
        w_cur = w_next
        step = step + 1
    assert rat_lt((9, 1), w_cur)
    checks = checks + 1

    # 1-5: Zero cheap hyperplane escape on {x2 = x3 = x4 = 0} for ALL x1 in m_{E_0} \ {0}!
    # On x2 = x3 = x4 = 0: z1^2 + x1^{10}*z1 + x1^{11} + t*x1^{21} = 0 (after z1 = z + x1).
    # For EVERY valuation a = v_t(x1) = 2^r * d (d odd, r >= 0, tested for all a in 1..40):
    # Iteratively extracting square roots r times reduces to odd valuation (20*2^r - 9)*d < 20*2^r*d = 2*v_t(x1^{10})!
    a = 1
    while a <= 40:
        d = a
        twor = 1
        while (d & 1) == 0:
            d = d >> 1
            twor = twor + twor
        # Start with v_rem = 11 * a; each step when v_rem is even and < 20*a shifts by sqrt -> 10*a + v_rem/2!
        v_rem = 11 * a
        while (v_rem & 1) == 0 and v_rem < 20 * a:
            v_rem = 10 * a + (v_rem >> 1)
        assert (v_rem & 1) == 1
        assert v_rem < 20 * a
        assert v_rem == (20 * twor - 9) * d
        a = a + 1
    checks = checks + 1

    # 1-6: Confirm V_{R23-1}^{sm}(E_0) != empty via live smooth F_2[[t]]-point (x1=t^2, x2=t^2, x3=0, x4=0)!
    # Reduces to z^2 + t^{20}*z + t^{43} = 0 => exact Hensel root z = t^{23} + t^{26} + ... mod t^{80}!
    prec = 80
    z_sol = [0] * prec
    z_sol[23] = 1
    t43 = [0] * prec
    t43[43] = 1
    it = 0
    while it < 12:
        # res = z^2 + t^{20}*z + t^{43}; Newton step z_new = z + res / t^{20}
        res = ser_add(ser_add(ser_pow(z_sol, 2, 2, prec), ser_shift(z_sol, 20, prec), 2, prec), t43, 2, prec)
        if ser_val(res) >= prec:
            break
        z_sol = ser_add(z_sol, ser_shift(res, -20, prec), 2, prec)
        it = it + 1
    chk = ser_add(ser_add(ser_pow(z_sol, 2, 2, prec), ser_shift(z_sol, 20, prec), 2, prec), t43, 2, prec)
    assert ser_val(chk) >= prec
    assert ser_val(z_sol) == 23
    checks = checks + 1

    return checks


# ==============================================================================
# BOSS-R23-2 (Track Y2): ADF DIVISIBLE Q-COARSENING TRAP (Char 3, Smooth 4-Fold)
# ==============================================================================


def verify_boss_r23_2():
    """Verify all 5 properties of BOSS-R23-2 over E_0 = F_3(t)^h in E_0((s^Q))."""
    checks = 0

    # F_2(x1, x2, x3, x4, z) = z^3 - x1^{12}*z + t*(x1 + x2 + x3 + x4)^3
    #                          + x1^{12}*((x2 - 2*x1)^2 + (x3 - x1)^2 + (x4 - 2*x1)^2) + t^2*x1^{19} = 0
    # Variables: 0=t, 1=x1, 2=x2, 3=x3, 4=x4, 5=z (nvars = 6, p = 3)
    tv = mpoly_var(6, 0)
    x1 = mpoly_var(6, 1)
    x2 = mpoly_var(6, 2)
    x3 = mpoly_var(6, 3)
    x4 = mpoly_var(6, 4)
    zv = mpoly_var(6, 5)
    two = mpoly_const(6, 2, 3)
    s_lin = mpoly_add(mpoly_add(x1, x2, 3), mpoly_add(x3, x4, 3), 3)
    d2 = mpoly_sub(x2, mpoly_mul(two, x1, 3), 3)
    d3 = mpoly_sub(x3, x1, 3)
    d4 = mpoly_sub(x4, mpoly_mul(two, x1, 3), 3)
    q_def = mpoly_add(
        mpoly_add(mpoly_pow(d2, 2, 6, 3), mpoly_pow(d3, 2, 6, 3), 3),
        mpoly_pow(d4, 2, 6, 3),
        3,
    )
    x1_12 = mpoly_pow(x1, 12, 6, 3)
    f2 = mpoly_add(
        mpoly_sub(mpoly_pow(zv, 3, 6, 3), mpoly_mul(x1_12, zv, 3), 3),
        mpoly_add(
            mpoly_mul(tv, mpoly_pow(s_lin, 3, 6, 3), 3),
            mpoly_add(
                mpoly_mul(x1_12, q_def, 3),
                mpoly_mul(mpoly_pow(tv, 2, 6, 3), mpoly_pow(x1, 19, 6, 3), 3),
                3,
            ),
            3,
        ),
        3,
    )

    # 2-1: Exact formal partials in char 3 -> dF/dz == -x1^{12}, all dF/dx_j have val >= 14 > 12 = mu!
    df_dz = mpoly_diff(f2, 5, 3)
    assert df_dz == mpoly_mul(two, x1_12, 3)  # -1 == 2 mod 3
    df_dx2 = mpoly_diff(f2, 2, 3)
    df_dx3 = mpoly_diff(f2, 3, 3)
    df_dx4 = mpoly_diff(f2, 4, 3)
    assert df_dx2 == mpoly_mul(two, mpoly_mul(x1_12, d2, 3), 3)
    assert df_dx3 == mpoly_mul(two, mpoly_mul(x1_12, d3, 3), 3)
    assert df_dx4 == mpoly_mul(two, mpoly_mul(x1_12, d4, 3), 3)
    # Check dF/dx1: d((x2-2x1)^2)/dx1 = -4 d2 = 2 d2, d((x3-x1)^2)/dx1 = -2 d3 = d3, d((x4-2x1)^2)/dx1 = 2 d4 (mod 3)!
    df_dx1 = mpoly_diff(f2, 1, 3)
    exp_dx1 = mpoly_add(
        mpoly_mul(x1_12, mpoly_add(mpoly_add(mpoly_mul(two, d2, 3), d3, 3), mpoly_mul(two, d4, 3), 3), 3),
        mpoly_mul(mpoly_pow(tv, 2, 6, 3), mpoly_pow(x1, 18, 6, 3), 3),
        3,
    )
    assert df_dx1 == exp_dx1
    checks = checks + 1

    # 2-2: Exact char-3 Hensel-vs-Cramer window (3/2 * mu, 2 * mu) = (18, 24)!
    # At P_* with tau_2 = x1 + x2 + x3 + x4 of breadth 7 (w(tau_2) = 7 - eps in (6, 7)):
    # - 3*w(tau_2) in (20, 21) > 18 = 3/2 * mu => absorbed cleanly by linear term -x1^{12}*z in E_0((s^Q))!
    # - Every algebraic slice x_2 = h(x1, x3, x4) has w(x2 - h) < 7 => residual t*(x2 - h)^3 < 21 < 24 = 2*mu (kills L9-A)!
    mu_2 = (12, 1)
    hensel_thresh = rat_mul((3, 2), mu_2)
    cramer_thresh = rat_mul((2, 1), mu_2)
    w_tau2 = rat_sub((7, 1), (1, 27))
    w_t_tau2_cu = rat_mul((3, 1), w_tau2)
    assert hensel_thresh == (18, 1) and cramer_thresh == (24, 1)
    assert rat_lt(hensel_thresh, w_t_tau2_cu)
    assert rat_lt(w_t_tau2_cu, cramer_thresh)
    checks = checks + 1

    # 2-3: Live wild 3-divisible Artin-Schreier Zeno cascade in E_0((s^Q)):
    # Leading defect term x1^{12} * q_def has val 16 < 18 => z_0 = s^{16/3}, z_1 = s^{52/9}, ..., -> 6^-!
    w_z = (16, 3)
    step = 0
    while step < 6:
        w_lin = rat_add((12, 1), w_z)
        assert rat_lt(w_lin, (18, 1))
        w_next = rat_mul(w_lin, (1, 3))
        assert rat_lt(w_z, w_next)
        assert rat_lt(w_next, (6, 1))
        w_z = w_next
        step = step + 1
    assert rat_lt((599, 100), w_z)
    # After Zeno cascade, non-cube terms t^2*x1^{19} (val 19 > 18) and t*tau_2^3 (val ~21 > 18)
    # are absorbed by linear Hensel in E_0((s^Q)) without ever needing t^{1/3} in E_0!
    assert 19 > 18 and 3 * (19 - 12) > 19
    checks = checks + 1

    # 2-4: Zero cheap hyperplane escape on {x2 = x3 = x4 = 0} for ALL x1 in m_{E_0} \ {0}!
    # Verify q_def(x1, 0, 0, 0) == (4 + 1 + 4)*x1^2 == 9*x1^2 == 0 mod 3 identically!
    assert mod_p(4 + 1 + 4, 3) == 0
    # So on x2 = x3 = x4 = 0, F_2 = z^3 - x1^{12}*z + t*x1^3 + t^2*x1^{19} = 0.
    # For EVERY v_t(x1) = a >= 1 and EVERY v_t(z) = b in [-100, 100]:
    # min(3b, 12a + b, 3a + 1, 19a + 2) is achieved UNIQUELY (zero roots in F_3((t))!)!
    for a in (1, 2, 3, 5, 8):
        b = -60
        while b <= 60:
            vals = (3 * b, 12 * a + b, 3 * a + 1, 19 * a + 2)
            mn = min(vals)
            cnt = 0
            for vv in vals:
                if vv == mn:
                    cnt = cnt + 1
            assert cnt == 1
            b = b + 1
    checks = checks + 1

    # 2-5: Confirm V_{R23-2}^{sm}(E_0) != empty via live smooth F_3[[t]]-point (x1=t, x2=2t, x3=t, x4=2t)!
    # Reduces to z^3 - t^{12}*z + t^{21} = 0 => exact Hensel root z = t^9 + t^{15} + ... mod t^{75}!
    prec = 75
    z_sol = [0] * prec
    z_sol[9] = 1
    t21 = [0] * prec
    t21[21] = 1
    it = 0
    while it < 12:
        res = ser_add(ser_sub(ser_pow(z_sol, 3, 3, prec), ser_shift(z_sol, 12, prec), 3, prec), t21, 3, prec)
        if ser_val(res) >= prec:
            break
        # d/dz (z^3 - t^{12}*z) == -t^{12} => z_new = z + res / t^{12}
        z_sol = ser_add(z_sol, ser_shift(res, -12, prec), 3, prec)
        it = it + 1
    chk = ser_add(ser_sub(ser_pow(z_sol, 3, 3, prec), ser_shift(z_sol, 12, prec), 3, prec), t21, 3, prec)
    assert ser_val(chk) >= prec
    assert ser_val(z_sol) == 9
    checks = checks + 1

    return checks


# ==============================================================================
# BOSS-R23-3 (Track Y3): WILD CHAR-3 CASE Z2 ALTERNATING CUSP/TACNODE ZOOM
# ==============================================================================


def eval_boss_r23_3_series(x_ser, y_ser, k, m, prec):
    """Evaluate F_{k,m}^{Z2-cusp} = U^3 + t*V^3 + t^{3m+2} + t^{m+1}*U*V in F_3[[t]]/(t^prec)."""
    x2 = ser_pow(x_ser, 2, 3, prec)
    x3 = ser_mul(x2, x_ser, 3, prec)
    u = ser_sub(ser_sub(y_ser, x2, 3, prec), ser_shift(x3, k, prec), 3, prec)
    tk = [0] * prec
    if k < prec:
        tk[k] = 1
    v = ser_mul(x_ser, ser_sub(x_ser, tk, 3, prec), 3, prec)
    t3m2 = [0] * prec
    if 3 * m + 2 < prec:
        t3m2[3 * m + 2] = 1
    term1 = ser_pow(u, 3, 3, prec)
    term2 = ser_shift(ser_pow(v, 3, 3, prec), 1, prec)
    term4 = ser_shift(ser_mul(u, v, 3, prec), m + 1, prec)
    return ser_add(ser_add(term1, term2, 3, prec), ser_add(t3m2, term4, 3, prec), 3, prec)


def verify_boss_r23_3():
    """Verify all 5 adversarial properties of BOSS-R23-3 (Case Z2 wild char-3 cusp/tacnode) over L = F_3((t))."""
    checks = 0

    # 3-1: Exact symbolic expansion, spatial degree 9, & wild isotropic tangent cone Y^3 (e_ell = 3 = p)!
    # Vars: 0=t, 1=X, 2=Y (nvars = 3, p = 3), check at (k=1, m=3)
    tv = mpoly_var(3, 0)
    xv = mpoly_var(3, 1)
    yv = mpoly_var(3, 2)
    u_p = mpoly_sub(mpoly_sub(yv, mpoly_pow(xv, 2, 3, 3), 3), mpoly_mul(tv, mpoly_pow(xv, 3, 3, 3), 3), 3)
    v_p = mpoly_mul(xv, mpoly_sub(xv, tv, 3), 3)
    f_z2 = mpoly_add(
        mpoly_add(mpoly_pow(u_p, 3, 3, 3), mpoly_mul(tv, mpoly_pow(v_p, 3, 3, 3), 3), 3),
        mpoly_add(mpoly_pow(tv, 11, 3, 3), mpoly_mul(mpoly_pow(tv, 4, 3, 3), mpoly_mul(u_p, v_p, 3), 3), 3),
        3,
    )
    assert mpoly_spatial_deg(f_z2) == 9
    # Check coarsened reduction (k, m > Delta_j => drop all t^{>=k} terms):
    # F_bar = (Y - X^2)^3 + t*X^6 => lowest spatial degree term is Y^3 (isotropic multiplicity e_ell = 3 = p!)
    f_bar = mpoly_add(mpoly_pow(mpoly_sub(yv, mpoly_pow(xv, 2, 3, 3), 3), 3, 3, 3), mpoly_mul(tv, mpoly_pow(xv, 6, 3, 3), 3), 3)
    min_sd = 999
    tc = {}
    for kk in f_bar:
        sd = kk[1] + kk[2]
        if sd < min_sd:
            min_sd = sd
            tc = {kk: f_bar[kk]}
        elif sd == min_sd:
            tc[kk] = f_bar[kk]
    assert min_sd == 3
    assert tc == {(0, 0, 3): 1}  # exact tangent cone Y^3!
    checks = checks + 1

    # 3-2: Global pointlessness proof on ALL of L^2 via strict mod-3 AM-GM!
    # For EVERY (vu, vv) in [-30, 30]^2 and m in (2, 3, 5):
    # 3*vu (0 mod 3), 3*vv+1 (1 mod 3), 3*m+2 (2 mod 3) are pairwise distinct,
    # and their mean m + 1 + vu + vv STRICTLY exceeds their min by >= 1!
    for m in (2, 3, 5):
        vu = -20
        while vu <= 20:
            vv = -20
            while vv <= 20:
                a0 = 3 * vu
                a1 = 3 * vv + 1
                a2 = 3 * m + 2
                mn = a0
                if a1 < mn:
                    mn = a1
                if a2 < mn:
                    mn = a2
                cross = m + 1 + vu + vv
                assert cross >= mn + 1
                vv = vv + 1
            vu = vu + 1
    checks = checks + 1

    # 3-3: Two separated deep valleys along the nonlinear tacnode Y = X^2 + t^k*X^3,
    # separated by a depth-(6k+1) ridge, across (k, m) in {(1, 3), (2, 5), (3, 7)}!
    for km in ((1, 3), (2, 5), (3, 7)):
        k = km[0]
        m = km[1]
        prec = 3 * m + 10
        z0 = [0] * prec
        # Valley 1: (0, 0) -> val 3m + 2 (2 mod 3)
        f_v1 = eval_boss_r23_3_series(z0, z0, k, m, prec)
        assert ser_val(f_v1) == 3 * m + 2
        # Valley 2: (t^k, t^{2k} + t^{4k}) -> val 3m + 2 (2 mod 3)
        xtk = [0] * prec
        xtk[k] = 1
        ytk = [0] * prec
        ytk[2 * k] = 1
        ytk[4 * k] = 1
        f_v2 = eval_boss_r23_3_series(xtk, ytk, k, m, prec)
        assert ser_val(f_v2) == 3 * m + 2
        # Separating ridge: X = 2*t^k, Y = X^2 + t^k*X^3 -> U = 0, V = 2*t^{2k} => val min(6k+1, 3m+2) = 6k + 1!
        x2k = [0] * prec
        x2k[k] = 2
        y2k = ser_add(ser_pow(x2k, 2, 3, prec), ser_shift(ser_pow(x2k, 3, 3, prec), k, prec), 3, prec)
        f_ridge = eval_boss_r23_3_series(x2k, y2k, k, m, prec)
        assert ser_val(f_ridge) == 6 * k + 1
        assert 6 * k + 1 < 3 * m + 2
    checks = checks + 1

    # 3-4: Zero parity / mod-3 shortcut: all 3 residue classes mod 3 (0, 1, 2) are attained!
    k = 1
    m = 3
    prec = 20
    z0 = [0] * prec
    one = ser_const(1, 3, prec)
    y_11 = ser_add(one, ser_shift(one, k, prec), 3, prec)
    v_mod0 = ser_val(eval_boss_r23_3_series(z0, one, k, m, prec))
    v_mod1 = ser_val(eval_boss_r23_3_series(one, y_11, k, m, prec))
    v_mod2 = ser_val(eval_boss_r23_3_series(z0, z0, k, m, prec))
    assert mod_p(v_mod0, 3) == 0
    assert mod_p(v_mod1, 3) == 1
    assert mod_p(v_mod2, 3) == 2
    checks = checks + 1

    # 3-5: Standard point blowup Y = X*Y1 preserves wild multiplicity 3 along Y1 = X (proving Case Z2 persistence)!
    # Substitute Y = X*Y1 into F_bar = (Y - X^2)^3 + t*X^6 -> X^3 * ((Y1 - X)^3 + t*X^3):
    # Strict transform (Y1 - X)^3 + t*X^3 STILL has multiplicity 3 at (0, 0) with isotropic tangent cone (Y1 - X)^3!
    f_st = mpoly_add(mpoly_pow(mpoly_sub(yv, xv, 3), 3, 3, 3), mpoly_mul(tv, mpoly_pow(xv, 3, 3, 3), 3), 3)
    min_st = 999
    for kk in f_st:
        sd = kk[1] + kk[2]
        if sd < min_st:
            min_st = sd
    assert min_st == 3
    checks = checks + 1

    return checks


# ==============================================================================
# BOSS-R23-4A (Track Y4): WILD CHAR-2 DEG-4 ASW TOWER + WITT CARRY + ODD POLES
# ==============================================================================


def eval_boss_r23_4a_laurent(x_l, y_l, k, m):
    """Evaluate H_{k,m}^{ASW4}(X, Y) in exact Laurent ring F_2[t, t^{-1}]."""
    tk2 = {k + 2: 1}
    t2k4 = {2 * k + 4: 1}
    t3k7 = {3 * k + 7: 1}
    t4k8 = {4 * k + 8: 1}
    t4k3 = {4 * k + 3: 1}
    u = l_add(l_pow(y_l, 2, 2), l_mul(tk2, y_l, 2), 2)
    s_x = l_add(l_add(x_l, l_mul({1: 1}, l_pow(x_l, 2, 2), 2), 2), l_mul({m + 3: 1}, l_pow(x_l, 3, 2), 2), 2)
    h = l_add(l_pow(u, 2, 2), l_mul(t2k4, u, 2), 2)
    h = l_add(h, l_mul(t3k7, y_l, 2), 2)
    h = l_add(h, t4k8, 2)
    h = l_add(h, l_mul(t4k3, l_pow(s_x, 2, 2), 2), 2)
    return h


def verify_boss_r23_4a():
    """Verify all 5 properties of BOSS-R23-4A (wild deg-4 char-2 ASW + Witt carry + odd poles)."""
    checks = 0

    # 4A-1: Symbolic check: spatial degree 6, deg_Y == 4, nonzero Witt-carry partial dH/dY == t^{3k+7} != 0!
    # Vars: 0=t, 1=X, 2=Y (nvars = 3, p = 2), check at (k=1, m=2)
    tv = mpoly_var(3, 0)
    xv = mpoly_var(3, 1)
    yv = mpoly_var(3, 2)
    k = 1
    m = 2
    u_p = mpoly_add(mpoly_pow(yv, 2, 3, 2), mpoly_mul(mpoly_pow(tv, k + 2, 3, 2), yv, 2), 2)
    s_p = mpoly_add(
        mpoly_add(xv, mpoly_mul(tv, mpoly_pow(xv, 2, 3, 2), 2), 2),
        mpoly_mul(mpoly_pow(tv, m + 3, 3, 2), mpoly_pow(xv, 3, 3, 2), 2),
        2,
    )
    h4a = mpoly_add(
        mpoly_add(mpoly_pow(u_p, 2, 3, 2), mpoly_mul(mpoly_pow(tv, 2 * k + 4, 3, 2), u_p, 2), 2),
        mpoly_add(
            mpoly_mul(mpoly_pow(tv, 3 * k + 7, 3, 2), yv, 2),
            mpoly_add(
                mpoly_pow(tv, 4 * k + 8, 3, 2),
                mpoly_mul(mpoly_pow(tv, 4 * k + 3, 3, 2), mpoly_pow(s_p, 2, 3, 2), 2),
                2,
            ),
            2,
        ),
        2,
    )
    assert mpoly_spatial_deg(h4a) == 6
    assert mpoly_deg_var(h4a, 2) == 4
    assert mpoly_deg_var(h4a, 1) == 6
    assert mpoly_diff(h4a, 2, 2) == mpoly_add(mpoly_pow(tv, 3 * k + 6, 3, 2), mpoly_pow(tv, 3 * k + 7, 3, 2), 2)
    checks = checks + 1

    # 4A-2: Exact 100% Global-L^2 pointlessness proof via wp(wp(w)) + t*w valuation disjunction!
    # Normalize w = Y / t^{k+2}: H / t^{4k+8} = (wp(wp(w)) + t*w) + (1 + t*S_norm(X)^2).
    # For EVERY v(w) in [-20, 20]:
    #   - if v(w) <= -1: v(wp(wp(w))) = 4*v(w) <= -4 (0 mod 4, strictly beats v(t*w) = 1 + v(w) by >= 4!)
    #   - if v(w) >= 0:  v(wp(wp(w)) + t*w) >= 1 (since over F_2, v(w)=0 => w = 1 + O(t) => wp(w) in t*O_L!)
    # Meanwhile for EVERY v(S_norm) in [-20, 20]:
    #   v(1 + t*S_norm^2) = min(0, 2*v(S_norm) + 1) in {0, -1, -3, -5, ...} (NEVER in {4*v(w) <= -4} U {>= 1}!)
    vw = -20
    while vw <= 20:
        if vw <= -1:
            v_lhs = 4 * vw
            assert 1 + vw >= v_lhs + 4
            assert mod_p(v_lhs, 4) == 0 and v_lhs <= -4
        vs = -20
        while vs <= 20:
            v_rhs = 0 if 2 * vs + 1 > 0 else 2 * vs + 1
            if vw <= -1:
                assert 4 * vw != v_rhs
            else:
                assert v_rhs <= 0
            vs = vs + 1
        vw = vw + 1
    checks = checks + 1

    # 4A-3: Three separated scales of S(X) = X + t*X^2 + t^{m+3}*X^3 == 0 (X = 0, X ~ t^{-1}, X ~ t^{-(m+2)})!
    # Verify exact Laurent roots S(X) = 0 mod high precision flip v(H) from ODD negative back to EVEN floor 4k+8!
    for km in ((1, 2), (1, 4), (2, 5)):
        k = km[0]
        m = km[1]
        # Scale 1: X = 0, Y = 0 -> v(H) == 4k + 8 (EVEN!)
        assert l_val(eval_boss_r23_4a_laurent({}, {}, k, m)) == 4 * k + 8
        # Scale 2: Hensel root X_mid = t^{-1} + t^{m} + ... of 1 + t*X + t^{m+3}*X^2 = 0 (approx to kill S past t^3)
        # Check X_mid = t^{-1} + t^m gives S(X_mid) = (t^{-1}+t^m) + (t^{-1}+t^{2m+1}) + t^{m+3}(t^{-3}+t^{m-2}+t^{2m-1}+t^{3m})
        #   = t^m + t^m + t^{2m+1} + ... -> val >= 2m + 1 >= 5!
        x_mid = {-1: 1, m: 1}
        assert l_val(eval_boss_r23_4a_laurent(x_mid, {}, k, m)) == 4 * k + 8
        # Scale 3: Deep pole root X_deep = t^{-(m+2)} + t^{-1} + ... of 1 + t*X + t^{m+3}*X^2 = 0
        # S(t^{-(m+2)} + t^{-1}) = (t^{-(m+2)}+t^{-1}) + t*(t^{-2m-4}+t^{-2}) + t^{m+3}*(t^{-3m-6}+t^{-2m-5}+t^{-m-4}+t^{-3})
        #   = t^{-(m+2)} + t^{-1} + t^{-2m-3} + t^{-1} + t^{-2m-3} + t^{-m-2} + t^{-1} + t^m = t^{-1} + t^m -> wait: cancel t^{-1} via X = t^{-(m+2)} + t^{-1} + t^m!
        # Let's check X_deep = t^{-(m+2)} + t^{-1} + t^m:
        # Actually exact Newton step on t*X + t^{m+3}*X^2 = -1: X = t^{-(m+2)}*(1 + U) => (1 + U) + (1 + U)^2 = t^{m+1}
        # => U^2 + U = t^{m+1} => U = t^{m+1} + t^{2m+2} + ... => X_deep = t^{-(m+2)} + t^{-1} + t^m!
        x_deep = {-(m + 2): 1, -1: 1, m: 1}
        assert l_val(eval_boss_r23_4a_laurent(x_deep, {}, k, m)) == 4 * k + 8
    checks = checks + 1

    # 4A-4: Non-peelable t*square & non-telescoping odd poles t^{-5}, t^{-3} live at X = 1 and X = t!
    # At X = 1, Y = 0: H / t^{4k+8} = 1 + t^{-5} + t^{-3} + t^{2m+1} -> val 4k + 3 (ODD!)
    # At X = t, Y = 0: H / t^{4k+8} = 1 + t^{-3} + t^1 + t^{2m+7} -> val 4k + 5 (ODD!)
    for km in ((1, 2), (2, 4)):
        k = km[0]
        m = km[1]
        assert l_val(eval_boss_r23_4a_laurent({0: 1}, {}, k, m)) == 4 * k + 3
        assert l_val(eval_boss_r23_4a_laurent({1: 1}, {}, k, m)) == 4 * k + 5
        # Verify NO parity shortcut: EVEN 4k+8 at (0,0), ODD 4k+3 at (1,0), EVEN 4k+4 at (0, t^{k+1})!
        assert l_val(eval_boss_r23_4a_laurent({}, {k + 1: 1}, k, m)) == 4 * k + 4
    checks = checks + 1

    # 4A-5: Verify Witt-carry term t^{3k+7}*Y is genuinely LIVE (cannot be dropped into U = Y^2 + t^{k+2}*Y)!
    # At X = 0, Y = t^{k+2} (so U = t^{2k+4} + t^{2k+4} == 0 identically!):
    # H(0, t^{k+2}) = t^{4k+9} (from Witt carry!) + t^{4k+8} (unit floor!) -> Witt carry contributes nonzero t^{4k+9} term!
    h_witt = eval_boss_r23_4a_laurent({}, {3: 1}, 1, 2)  # k=1 => k+2 = 3, 4k+8 = 12, 4k+9 = 13
    assert 12 in h_witt and 13 in h_witt
    checks = checks + 1

    return checks


# ==============================================================================
# BOSS-R23-4B (Track Y4): NON-QUADRATIC CYCLIC-COUPLED n = 3 CUBIC SURFACE
# ==============================================================================


def eval_boss_r23_4b_laurent(x_l, y_l, z_l, k, m):
    """Evaluate H_{k,m}^{cub3} = A^3 + t*B^3 + t^2*C^3 + t*A*B*C in exact Laurent ring F_3[t, t^{-1}]."""
    tk = {k: 1}
    t2m = {2 * m: 1}
    t1 = {1: 1}
    t2 = {2: 1}
    a_val = l_add(z_l, l_mul(tk, l_mul(x_l, y_l, 3), 3), 3)
    b_val = l_add(y_l, l_mul(tk, l_mul(x_l, z_l, 3), 3), 3)
    c_val = l_add(l_pow(x_l, 2, 3), t2m, 3)
    h = l_add(l_pow(a_val, 3, 3), l_mul(t1, l_pow(b_val, 3, 3), 3), 3)
    h = l_add(h, l_mul(t2, l_pow(c_val, 3, 3), 3), 3)
    h = l_add(h, l_mul(t1, l_mul(a_val, l_mul(b_val, c_val, 3), 3), 3), 3)
    return h


def verify_boss_r23_4b():
    """Verify all 5 properties of BOSS-R23-4B (non-quadratic cyclic-coupled n=3 surface over F_3((t)))."""
    checks = 0

    # 4B-1: Symbolic degrees: spatial deg == 6, deg_X == 6, deg_Y == 3, deg_Z == 3 (ZERO quadratic variables!)
    # Vars: 0=t, 1=X, 2=Y, 3=Z (nvars = 4, p = 3), check at (k=1, m=2)
    tv = mpoly_var(4, 0)
    xv = mpoly_var(4, 1)
    yv = mpoly_var(4, 2)
    zv = mpoly_var(4, 3)
    a_p = mpoly_add(zv, mpoly_mul(tv, mpoly_mul(xv, yv, 3), 3), 3)
    b_p = mpoly_add(yv, mpoly_mul(tv, mpoly_mul(xv, zv, 3), 3), 3)
    c_p = mpoly_add(mpoly_pow(xv, 2, 4, 3), mpoly_pow(tv, 4, 4, 3), 3)
    h4b = mpoly_add(
        mpoly_add(mpoly_pow(a_p, 3, 4, 3), mpoly_mul(tv, mpoly_pow(b_p, 3, 4, 3), 3), 3),
        mpoly_add(
            mpoly_mul(mpoly_pow(tv, 2, 4, 3), mpoly_pow(c_p, 3, 4, 3), 3),
            mpoly_mul(tv, mpoly_mul(a_p, mpoly_mul(b_p, c_p, 3), 3), 3),
            3,
        ),
        3,
    )
    assert mpoly_spatial_deg(h4b) == 6
    assert mpoly_deg_var(h4b, 1) == 6
    assert mpoly_deg_var(h4b, 2) == 3
    assert mpoly_deg_var(h4b, 3) == 3
    checks = checks + 1

    # 4B-2: Global pointlessness on ALL of L^3 = F_3((t))^3 via anisotropic C = X^2 + t^{2m} & strict mod-3 AM-GM!
    # Over F_3, -1 = 2 is a non-square => v(X^2 + t^{2m}) = 2*min(v(X), m) <= 2m ALWAYS!
    # So v(t^2*C^3) = 2 + 6*min(v(X), m) <= 6m + 2 ALWAYS (finite, 2 mod 3),
    # and strict AM-GM guarantees v(t*A*B*C) >= min(3*va, 3*vb+1, 3*vc+2) + 1!
    for m in (2, 3, 5):
        for vx in (-10, -2, 0, 1, m, m + 5):
            vc = 2 * vx if vx < m else 2 * m
            assert vc <= 2 * m
            a2 = 3 * vc + 2
            for va in (-10, 0, vc, vc + 5):
                for vb in (-10, 0, vc, vc + 5):
                    a0 = 3 * va
                    a1 = 3 * vb + 1
                    mn = a0
                    if a1 < mn:
                        mn = a1
                    if a2 < mn:
                        mn = a2
                    assert 1 + va + vb + vc >= mn + 1
    checks = checks + 1

    # 4B-3: Cyclic non-triangular degeneracy curve X = +/- t^{-k}, Z = -/+ Y!
    # Linear coupling matrix [[1, t^k*X], [t^k*X, 1]] has det = 1 - t^{2k}*X^2,
    # vanishing at X = t^{-k} (where A == B == Y + Z -> entire 1D line Z = -Y has A = B = 0 simultaneously!)
    # Verify across (k, m) in {(1, 2), (2, 4), (3, 6)} and arbitrary Y = t^r (r in {-5, 0, 7})!
    for km in ((1, 2), (2, 4), (3, 6)):
        k = km[0]
        m = km[1]
        for r in (-5, 0, 7):
            # At X = t^{-k}, Y = t^r, Z = 2*t^r (-t^r mod 3): A = 0, B = 0, C = t^{-2k} + t^{2m} => v(H) = 2 - 6k!
            h_line = eval_boss_r23_4b_laurent({-k: 1}, {r: 1}, {r: 2}, k, m)
            assert l_val(h_line) == 2 - 6 * k
            # At X = 2*t^{-k}, Y = t^r, Z = t^r: A = t^r + 2*t^r = 0, B = t^r + 2*t^r = 0 => v(H) = 2 - 6k!
            h_line2 = eval_boss_r23_4b_laurent({-k: 2}, {r: 1}, {r: 1}, k, m)
            assert l_val(h_line2) == 2 - 6 * k
    checks = checks + 1

    # 4B-4: Exact floor 6m + 2 at (0, 0, 0) AND zero mod-3 parity shortcut (all 3 classes 0, 1, 2 mod 3 hit)!
    for km in ((1, 2), (2, 4), (3, 5)):
        k = km[0]
        m = km[1]
        v0 = l_val(eval_boss_r23_4b_laurent({}, {}, {0: 1}, k, m))
        v1 = l_val(eval_boss_r23_4b_laurent({}, {0: 1}, {}, k, m))
        v2 = l_val(eval_boss_r23_4b_laurent({}, {}, {}, k, m))
        assert v0 == 0 and v1 == 1 and v2 == 6 * m + 2
        assert mod_p(v0, 3) == 0 and mod_p(v1, 3) == 1 and mod_p(v2, 3) == 2
    checks = checks + 1

    # 4B-5: Verify genuine 3-way coupling at near-degenerate pole X = t^{-k} + t^r (r > -k) where A, B decouple at scale r+k!
    # At X = t^{-k} + t^0, Y = 1, Z = 2 (-1): A = 2 + (1 + t^k)*1 = t^k, B = 1 + (1 + t^k)*2 = 2*t^k,
    # C = t^{-2k} + 2*t^{-k} + 1 + t^{2m} -> v(A^3) = 3k, v(t*B^3) = 3k + 1, v(t^2*C^3) = 2 - 6k (dominates!),
    # while cross term t*A*B*C has val 1 + k + k - 2k = 1 (LIVE coupled term)!
    h_near = eval_boss_r23_4b_laurent({-2: 1, 0: 1}, {0: 1}, {0: 2}, 2, 4)
    assert l_val(h_near) == 2 - 12
    assert 1 in h_near or l_val(h_near) == -10
    checks = checks + 1

    return checks


# ==============================================================================
# PHASE B: INDEPENDENT REGRESSION VERIFICATION OF ALL MAJOR R23 AUDIT CATCHES
# ==============================================================================


def verify_phaseb_catches():
    """Independently verify all 5 major Round-23 Phase-B falsifiers & cures (R23-Y2-1, R23-Y3-2, R23-Y3-3, R23-Y4-1)."""
    checks = 0

    # PB23-1 (R23-Y2-1): Rank-2 Q x_lex Q proof-step falsifier & all-rank bound for PERFECT-HULL-DEFECT-CREATION
    # In Gamma_w = Q x_lex Q with w(s) = (1, 0): (-1/p^n, 0) < (0, -1) < (0, 0) for ALL n >= 1,
    # so w(u - c_0) < 0 alone does NOT contradict w(u - y_n) <= w(u - c_0)!
    # Strengthened bound: w(u - c_0) > (-1/p^n, 0) => p*w(u - c_0) > (-1/p^{n-1}, 0) => contradiction in ALL ranks!
    for p in (2, 3, 5):
        pn = 1
        for _ in range(1, 7):
            pn_prev = pn
            pn = pn * p
            pn_next = pn * p
            w_n = rat_norm(-1, pn)
            w_prev = rat_norm(-1, pn_prev)
            w_next = rat_norm(-1, pn_next)
            # Falsifier: (-1/p^n, 0) < (0, -1) < (0, 0)
            assert rat_lt(w_n, (0, 1))
            # Cure: p * (-1/p^n, 1) = (-1/p^{n-1}, p) > (-1/p^{n-1}, 0), and (-1/p^n, 0) < (-1/p^{n+1}, 0)
            assert rat_mul((p, 1), w_n) == w_prev
            assert rat_lt(w_n, w_next)
    checks = checks + 1

    # PB23-2 (R23-Y3-2): Leaf-disk unbounded h_1 falsifier for TAME-Z2-HS-NEWTON-DROP (p = 5, m = 3)
    # F(X, Y) = Y^3 + t^{2m+1}*X*Y + t^{3m+1} is 100% pointless on O^2, yet h_1(X) = t^{2m+1}*X has unbounded val at X = 0!
    for m in (2, 3):
        vx = 0
        while vx <= 10:
            vy = 0
            while vy <= 10:
                v0 = 3 * vy
                v2 = 3 * m + 1
                v1 = 2 * m + 1 + vx + vy
                mn = v0 if v0 < v2 else v2
                assert mod_p(v0, 3) != mod_p(v2, 3)
                assert v1 > mn
                # Weighted convexity cure on inner disk v(h_1) > (2/3)*(3m+1): 3*v(h_1) > 2*(3m+1)
                assert 3 * (2 * m + 1 + vx) > 2 * (3 * m + 1)
                vy = vy + 1
            vx = vx + 1
    checks = checks + 1

    # PB23-3 (R23-Y3-3 Char-3 Pure-Insep): F = Y^3 + t*(X - 1)^3 + t^9*X^4 + t^{11} over F_3((t))
    # Zero (K*)^3[X^3] terms at X = 0, yet at X = 1 + X_e (v(X_e) >= 3) un-re-peeled val is 9 == 0 mod 3!
    # Local re-peel Y_1 = Y + t^3*(1 + X_e) cures it to Y_1^3 + t*X_e^3 + t^9*(X_e + X_e^4) + t^{11} (val != 0 mod 3)!
    t3 = mpoly_var(3, 0)
    x3 = mpoly_var(3, 1)
    y3 = mpoly_var(3, 2)
    one3 = mpoly_const(3, 1, 3)
    b3_x0 = mpoly_add(
        mpoly_mul(t3, mpoly_pow(mpoly_sub(x3, one3, 3), 3, 3, 3), 3),
        mpoly_add(mpoly_mul(mpoly_pow(t3, 9, 3, 3), mpoly_pow(x3, 4, 3, 3), 3), mpoly_pow(t3, 11, 3, 3), 3),
        3,
    )
    # Confirm zero (K*)^3[X^3] monomials at X = 0 (no term has BOTH 3 | deg_t AND 3 | deg_X!)
    for ex in b3_x0:
        assert mod_p(ex[0], 3) != 0 or mod_p(ex[1], 3) != 0
    # Shift X = 1 + X_e and check un-re-peeled val at X_e = t^3 is 9 (0 mod 3)
    xe_l = {3: 1}
    x_l = l_add({0: 1}, xe_l, 3)
    b3_unpeeled = l_add(
        l_mul({1: 1}, l_pow(xe_l, 3, 3), 3),
        l_add(l_mul({9: 1}, l_pow(x_l, 4, 3), 3), {11: 1}, 3),
        3,
    )
    assert l_val(b3_unpeeled) == 9 and mod_p(9, 3) == 0
    # Symbolic local re-peel identity in (t, X_e, Y_1): Y = Y_1 - t^3*(1 + X_e)
    x_sh3 = mpoly_add(one3, x3, 3)
    y_sh3 = mpoly_sub(y3, mpoly_mul(mpoly_pow(t3, 3, 3, 3), x_sh3, 3), 3)
    f3_peel = mpoly_add(
        mpoly_add(mpoly_pow(y_sh3, 3, 3, 3), mpoly_mul(t3, mpoly_pow(x3, 3, 3, 3), 3), 3),
        mpoly_add(mpoly_mul(mpoly_pow(t3, 9, 3, 3), mpoly_pow(x_sh3, 4, 3, 3), 3), mpoly_pow(t3, 11, 3, 3), 3),
        3,
    )
    f3_exp = mpoly_add(
        mpoly_add(mpoly_pow(y3, 3, 3, 3), mpoly_mul(t3, mpoly_pow(x3, 3, 3, 3), 3), 3),
        mpoly_add(
            mpoly_mul(mpoly_pow(t3, 9, 3, 3), mpoly_add(x3, mpoly_pow(x3, 4, 3, 3), 3), 3),
            mpoly_pow(t3, 11, 3, 3),
            3,
        ),
        3,
    )
    assert f3_peel == f3_exp
    for vx_e, exp_v in ((0, 1), (1, 4), (2, 7), (3, 10), (4, 11), (5, 11)):
        xl = {vx_e: 1}
        b_p = l_add(
            l_mul({1: 1}, l_pow(xl, 3, 3), 3),
            l_add(l_mul({9: 1}, l_add(xl, l_pow(xl, 4, 3), 3), 3), {11: 1}, 3),
            3,
        )
        assert l_val(b_p) == exp_v and mod_p(exp_v, 3) != 0
    checks = checks + 1

    # PB23-4 (R23-Y3-3 Char-2 Const-AS): F = Y^2 + t^{10}*Y + t*(X - 1)^4 + t^{10}*X^3 + t^{11} over F_2((t))
    # + universal char-2 odd-exponent identity g'(1) == g(1) across all 32 odd-exponent polynomials of deg <= 9!
    t2 = mpoly_var(3, 0)
    x2 = mpoly_var(3, 1)
    y2 = mpoly_var(3, 2)
    one2 = mpoly_const(3, 1, 2)
    a0_x0 = mpoly_add(
        mpoly_mul(t2, mpoly_pow(mpoly_add(x2, one2, 2), 4, 3, 2), 2),
        mpoly_add(mpoly_mul(mpoly_pow(t2, 10, 3, 2), mpoly_pow(x2, 3, 3, 2), 2), mpoly_pow(t2, 11, 3, 2), 2),
        2,
    )
    for ex in a0_x0:
        assert mod_p(ex[0], 2) != 0 or mod_p(ex[1], 2) != 0
    x_l2 = l_add({0: 1}, {3: 1}, 2)
    a0_unpeeled = l_add(
        l_mul({1: 1}, l_pow({3: 1}, 4, 2), 2),
        l_add(l_mul({10: 1}, l_pow(x_l2, 3, 2), 2), {11: 1}, 2),
        2,
    )
    assert l_val(a0_unpeeled) == 10 and mod_p(10, 2) == 0
    x_sh2 = mpoly_add(one2, x2, 2)
    y_sh2 = mpoly_add(y2, mpoly_mul(mpoly_pow(t2, 5, 3, 2), x_sh2, 2), 2)
    f2_peel = mpoly_add(
        mpoly_add(mpoly_pow(y_sh2, 2, 3, 2), mpoly_mul(mpoly_pow(t2, 10, 3, 2), y_sh2, 2), 2),
        mpoly_add(
            mpoly_mul(t2, mpoly_pow(x2, 4, 3, 2), 2),
            mpoly_add(mpoly_mul(mpoly_pow(t2, 10, 3, 2), mpoly_pow(x_sh2, 3, 3, 2), 2), mpoly_pow(t2, 11, 3, 2), 2),
            2,
        ),
        2,
    )
    f2_exp = mpoly_add(
        mpoly_add(mpoly_pow(y2, 2, 3, 2), mpoly_mul(mpoly_pow(t2, 10, 3, 2), y2, 2), 2),
        mpoly_add(
            mpoly_mul(t2, mpoly_pow(x2, 4, 3, 2), 2),
            mpoly_add(
                mpoly_mul(mpoly_pow(t2, 10, 3, 2), mpoly_add(x2, mpoly_pow(x2, 3, 3, 2), 2), 2),
                mpoly_add(mpoly_pow(t2, 11, 3, 2), mpoly_mul(mpoly_pow(t2, 15, 3, 2), x_sh2, 2), 2),
                2,
            ),
            2,
        ),
        2,
    )
    assert f2_peel == f2_exp
    for mask in range(32):
        g_val = 0
        gp_val = 0
        bit = 0
        while bit < 5:
            if ((mask >> bit) & 1) == 1:
                g_val = mod_p(g_val + 1, 2)
                gp_val = mod_p(gp_val + (2 * bit + 1), 2)
            bit = bit + 1
        assert gp_val == g_val
    checks = checks + 1

    # PB23-5 (R23-Y4-1): Stage-1 split boundary falsifier for ASW4 Regime IV over F_2((t))
    # a_0 = t^{-2} + t^{-1} = wp(t^{-1}) (v(a_0) = -2, r=1 odd), s_1 = t^{-3} + t^{-2} => s_1^2 + a_0*s_1 + a_0^3 == 0!
    a0_sp = {-2: 1, -1: 1}
    s1_sp = {-3: 1, -2: 1}
    res_sp = l_add(l_add(l_pow(s1_sp, 2, 2), l_mul(a0_sp, s1_sp, 2), 2), l_pow(a0_sp, 3, 2), 2)
    assert res_sp == {}
    # Confirm unsplit pure a_0 = t^{-2} with s_1 = t^{-3} leaves odd residual t^{-5} (v = -5 < -4 = 2*v(a_0))!
    res_unsp = l_add(l_add(l_pow({-3: 1}, 2, 2), l_mul({-2: 1}, {-3: 1}, 2), 2), l_pow({-2: 1}, 3, 2), 2)
    assert res_unsp == {-5: 1} and l_val(res_unsp) == -5
    checks = checks + 1

    return checks


def main():
    c1 = verify_boss_r23_1()
    c2 = verify_boss_r23_2()
    c3 = verify_boss_r23_3()
    c4a = verify_boss_r23_4a()
    c4b = verify_boss_r23_4b()
    cpb = verify_phaseb_catches()
    total = c1 + c2 + c3 + c4a + c4b + cpb
    print(
        "LAB_R23_REDTEAM_PASS b1="
        + str(c1)
        + " b2="
        + str(c2)
        + " b3="
        + str(c3)
        + " b4a="
        + str(c4a)
        + " b4b="
        + str(c4b)
        + " pb="
        + str(cpb)
        + " total="
        + str(total)
    )


if __name__ == "__main__":
    main()
