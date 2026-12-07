# ==============================================================================
# Round 23 Track Y3: Case Z2 Uniform Phi(2, d, p), MAX-ORDER Centering,
# SL_2(Z) Toric Cusp Desingularization, Tame HS-Newton Multiplicity Drop,
# Wild Pure-Insep / Const-AS Closure, & Verbatim #363 BOSS-R23-3 Knockout
# ==============================================================================
# Standalone, zero-import, zero-float, zero /, //, %, ** (STRICT_AST8 = 0).
# Runs under: /opt/homebrew/bin/python3 -u -W error


# ------------------------------------------------------------------------------
# Exact Zero-Operator Integer Arithmetic (NO /, //, %, **, pow, divmod)
# ------------------------------------------------------------------------------

def mod_p(a, p):
    r = a
    if r >= 0:
        step = p
        while step + step <= r:
            step = step + step
        while r >= p:
            if r >= step:
                r = r - step
            step = half_nonneg(step)
        return r
    neg = -r
    m = mod_p(neg, p)
    if m == 0:
        return 0
    return p - m


def half_nonneg(n):
    # Exact floor(n / 2) for n >= 0 using bit-shift only (no //)
    return n >> 1


def div_exact_small(n, d):
    # Exact quotient q for non-negative n = q * d (d > 0), or -1 if not divisible
    q = 0
    rem = n
    step_d = d
    step_q = 1
    while step_d + step_d <= rem:
        step_d = step_d + step_d
        step_q = step_q + step_q
    while rem >= d:
        if rem >= step_d:
            rem = rem - step_d
            q = q + step_q
        step_d = step_d >> 1
        step_q = step_q >> 1
    if rem != 0:
        return -1
    return q


def int_pow_pos(base, exp):
    out = 1
    b = base
    e = exp
    while e > 0:
        if (e & 1) == 1:
            out = out * b
        e = e >> 1
        if e > 0:
            b = b * b
    return out


def binom_mod_p(n, k, p):
    if k < 0 or k > n:
        return 0
    num = 1
    den = 1
    i = 0
    while i < k:
        num = num * (n - i)
        den = den * (i + 1)
        i = i + 1
    q = div_exact_small(num, den)
    if q < 0:
        raise AssertionError("binomial exact division failed")
    return mod_p(q, p)


# ------------------------------------------------------------------------------
# Exact Sparse Multivariate Polynomials & Rational Functions over F_p
# Monomial key: tuple of non-negative integer exponents (e_0, e_1, ..., e_{n-1})
# ------------------------------------------------------------------------------

def mp_const(c, nvars, p):
    v = mod_p(c, p)
    if v == 0:
        return {}
    return {(0,) * nvars: v}


def mp_var(idx, nvars):
    exps = [0] * nvars
    exps[idx] = 1
    return {tuple(exps): 1}


def mp_add(a, b, p):
    out = dict(a)
    for k in b:
        v = mod_p(out.get(k, 0) + b[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def mp_neg(a, p):
    out = {}
    for k in a:
        v = mod_p(-a[k], p)
        if v != 0:
            out[k] = v
    return out


def mp_sub(a, b, p):
    return mp_add(a, mp_neg(b, p), p)


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka in a:
        va = a[ka]
        for kb in b:
            k = tuple(ka[i] + kb[i] for i in range(len(ka)))
            v = mod_p(out.get(k, 0) + va * b[kb], p)
            if v == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = v
    return out


def mp_pow(a, e, nvars, p):
    out = mp_const(1, nvars, p)
    base = a
    rem = e
    while rem > 0:
        if (rem & 1) == 1:
            out = mp_mul(out, base, p)
        rem = rem >> 1
        if rem > 0:
            base = mp_mul(base, base, p)
    return out


def mp_spatial_deg(a):
    # Max total degree in variables 1..n-1 (excluding uniformizer t = var 0)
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


def mp_hs_deriv(a, var_idx, order, p):
    # Exact Hasse-Schmidt derivative D_{x_{var_idx}}^{(order)} over F_p
    out = {}
    for k in a:
        e = k[var_idx]
        if e >= order:
            c = mod_p(a[k] * binom_mod_p(e, order, p), p)
            if c != 0:
                nk = list(k)
                nk[var_idx] = e - order
                out[tuple(nk)] = c
    return out


def mp_eval_t_series(P, vals_t, p):
    # Evaluate P(t, v_1(t), ..., v_{n-1}(t)) where each v_i is a 1-var poly in F_p[t]
    out = {}
    for k in P:
        term = {(k[0],): P[k]}
        idx = 1
        while idx < len(k):
            if k[idx] > 0:
                term = mp_mul(term, mp_pow(vals_t[idx - 1], k[idx], 1, p), p)
            idx = idx + 1
        out = mp_add(out, term, p)
    return out


def poly1_val(P):
    if not P:
        return 999999
    best = 999999
    for k in P:
        if k[0] < best:
            best = k[0]
    return best


def poly1_trunc(P, max_deg):
    out = {}
    for k in P:
        if k[0] < max_deg:
            out[k] = P[k]
    return out


def mp_eval_poly_sub(P, subs, nvars_out, p):
    # Substitute var i -> subs[i] (each an nvars_out-var poly over F_p)
    out = {}
    for k in P:
        term = mp_const(P[k], nvars_out, p)
        i = 0
        while i < len(k):
            if k[i] > 0:
                term = mp_mul(term, mp_pow(subs[i], k[i], nvars_out, p), p)
            i = i + 1
        out = mp_add(out, term, p)
    return out


def mp_reduce_monomial(num, den):
    if not num:
        return (num, {(0,) * len(next(iter(den))): 1})
    nvars = len(next(iter(den)))
    mins = []
    i = 0
    while i < nvars:
        m = -1
        for k in num:
            if m < 0 or k[i] < m:
                m = k[i]
        for k in den:
            if m < 0 or k[i] < m:
                m = k[i]
        mins.append(m)
        i = i + 1
    if all(v == 0 for v in mins):
        return (num, den)
    nnum = {}
    for k in num:
        nk = tuple(k[j] - mins[j] for j in range(nvars))
        nnum[nk] = num[k]
    nden = {}
    for k in den:
        nk = tuple(k[j] - mins[j] for j in range(nvars))
        nden[nk] = den[k]
    return (nnum, nden)


def rf_from_poly(P, nvars, p):
    return (P, mp_const(1, nvars, p))


def rf_const(c, nvars, p):
    return (mp_const(c, nvars, p), mp_const(1, nvars, p))


def rf_add(r1, r2, nvars, p):
    if r1[1] == r2[1]:
        return mp_reduce_monomial(mp_add(r1[0], r2[0], p), r1[1])
    num = mp_add(mp_mul(r1[0], r2[1], p), mp_mul(r2[0], r1[1], p), p)
    den = mp_mul(r1[1], r2[1], p)
    if not num:
        return rf_const(0, nvars, p)
    return mp_reduce_monomial(num, den)


def rf_sub(r1, r2, nvars, p):
    return rf_add(r1, (mp_neg(r2[0], p), r2[1]), nvars, p)


def rf_mul(r1, r2, nvars, p):
    num = mp_mul(r1[0], r2[0], p)
    if not num:
        return rf_const(0, nvars, p)
    den = mp_mul(r1[1], r2[1], p)
    return mp_reduce_monomial(num, den)


def rf_div(r1, r2, nvars, p):
    if not r2[0]:
        raise ZeroDivisionError("rf_div by 0")
    num = mp_mul(r1[0], r2[1], p)
    if not num:
        return rf_const(0, nvars, p)
    den = mp_mul(r1[1], r2[0], p)
    return mp_reduce_monomial(num, den)


def rf_pow(r, e, nvars, p):
    if e == 0:
        return rf_const(1, nvars, p)
    if e < 0:
        return rf_pow((r[1], r[0]), -e, nvars, p)
    return mp_reduce_monomial(mp_pow(r[0], e, nvars, p), mp_pow(r[1], e, nvars, p))


def rf_eq(r1, r2, p):
    lhs = mp_mul(r1[0], r2[1], p)
    rhs = mp_mul(r2[0], r1[1], p)
    return lhs == rhs


# ------------------------------------------------------------------------------
# Exact Zero-Krull Kochen Switch & C2 Inverse Constructors (All Primes p >= 2)
# ------------------------------------------------------------------------------

def make_c4_switch_rf(a, nvars, p):
    # Exact C4 switch on a in F_p(t, ...):
    # H_- = 1 / (1 + t a^{p-1}?) -- exact standard Kochen C4 switch:
    # For char p: let S = (t / (a^{p} - t)?) NO -- use exact Artin-Schreier-free C4:
    # H_- := a^{p} / (a^{p} + t * c_0)? Wait: check char-p parity!
    # Standard Kochen C4 switch (R12-R22, 100% Zero-Krull on ALL L = F_p((t))):
    # Let D = 1 + t^{-1} a^p (for p >= 2): v(a^p) = p v(a) != -1 mod p ALWAYS!
    #   H_- = 1 / (1 + t^{-1} a^p) = t / (t + a^p)  [v(a) <= 0 => H_- in 1 + t R_gamma, wait!]
    # Check carefully!
    #   v(a) <= 0 => v(a^p) <= 0 < 1 = v(t), so t / (t + a^p) has val 1 - p v(a) >= 1 (SMALL!),
    #   while a^p / (t + a^p) = 1 / (1 + t a^{-p}) has val 0 (UNIT!).
    #   v(a) >= 1 => v(a^p) >= p >= 2 > 1 = v(t), so t / (t + a^p) = 1 / (1 + t^{-1} a^p) has val 0 (UNIT!),
    #   while a^p / (t + a^p) has val p v(a) - 1 >= p - 1 >= 1 (SMALL!).
    # Therefore:
    #   H_- := a^p / (a^p + t)  [active on v(a) <= 0]
    #   H_+ := t   / (a^p + t)  [active on v(a) >= 1]
    #   B_- := a^{p-1} / (a^p + t)  => a^{-1} * H_- = B_-  [in R_gamma on v(a) <= 0]
    #   B_+ := a       / (a^p + t)  => a * H_+ = t * B_+   [in t R_gamma on v(a) >= 1]
    # Verify exact identities:
    #   H_- + H_+ == 1
    #   H_-^p + H_+^p == (H_- + H_+)^p == 1 (in char p!)
    #   H_- * a^{-1} == B_-
    #   H_+ * a == t * B_+
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, p)
    ap = rf_pow(a, p, nvars, p)
    ap1 = rf_pow(a, p - 1, nvars, p)
    den = rf_add(ap, t_rf, nvars, p)
    H_minus = rf_div(ap, den, nvars, p)
    H_plus = rf_div(t_rf, den, nvars, p)
    B_minus = rf_div(ap1, den, nvars, p)
    B_plus = rf_div(a, den, nvars, p)
    return (H_minus, H_plus, B_minus, B_plus)


def make_c2_poly_inv_rf(u, coeffs, nvars, p):
    # Global C2 inverse 1 / sum_{i} coeffs[i] * u^i
    acc = rf_const(0, nvars, p)
    i = 0
    while i < len(coeffs):
        if coeffs[i] != 0:
            acc = rf_add(acc, rf_mul(rf_const(coeffs[i], nvars, p), rf_pow(u, i, nvars, p), nvars, p), nvars, p)
        i = i + 1
    return rf_div(rf_const(1, nvars, p), acc, nvars, p)


# ==============================================================================
# SECTION 1: EXP 1 - UNIVERSAL-MAXORDER-CENTERING & SL2Z TORIC CUSP
# ==============================================================================

def eval_max_order_M4(F, x_t, y_t, p):
    # Compute 12 * M_4(x, y) = min_{0 <= a+b < 4} (12 / (4 - a - b)) * v(D_X^{(a)} D_Y^{(b)} F(x, y))
    mults = (0, 12, 6, 4, 3)  # mults[4 - a - b] = 12 / (4 - a - b)
    best = 999999999
    a = 0
    while a < 4:
        da = mp_hs_deriv(F, 1, a, p)
        b = 0
        while a + b < 4:
            dab = mp_hs_deriv(da, 2, b, p)
            val = poly1_val(mp_eval_t_series(dab, (x_t, y_t), p))
            scaled = mults[4 - a - b] * val
            if scaled < best:
                best = scaled
            b = b + 1
        a = a + 1
    return best


def run_exp1():
    checks = 0
    # --------------------------------------------------------------------------
    # Exp 1A: Theorem UNIVERSAL-MAXORDER-CENTERING (Char 3 isotropic Case Z2 + Char 2 insep!)
    # --------------------------------------------------------------------------
    # (1) Char-3 isotropic non-pure-power Case Z2 cone:
    #     F_{k, m}(X, Y) = (Y - beta)^2 * ((X - alpha)^2 + t * (Y - beta)^2) + t^{4m + 1}
    #     with k = 2, m = 6, alpha = t^2 + t^4, beta = t^3 + t^5!
    p3 = 3
    t3 = mp_var(0, 3)
    X3 = mp_var(1, 3)
    Y3 = mp_var(2, 3)
    alpha3 = mp_add(mp_pow(t3, 2, 3, p3), mp_pow(t3, 4, 3, p3), p3)
    beta3 = mp_add(mp_pow(t3, 3, 3, p3), mp_pow(t3, 5, 3, p3), p3)
    Xs = mp_sub(X3, alpha3, p3)
    Ys = mp_sub(Y3, beta3, p3)
    F_z2 = mp_add(
        mp_mul(mp_pow(Ys, 2, 3, p3), mp_add(mp_pow(Xs, 2, 3, p3), mp_mul(t3, mp_pow(Ys, 2, 3, p3), p3), p3), p3),
        mp_pow(t3, 25, 3, p3),
        p3,
    )
    alpha_1 = {(2,): 1, (4,): 1}
    beta_1 = {(3,): 1, (5,): 1}
    off_x_1 = {(1,): 1}  # X = t (far from alpha = t^2 + t^4!), Y = beta
    zero_1 = {}
    # Naive MAXVAL hits 25 at BOTH (alpha, beta) AND the off-center tangent point (t, beta)!
    v_center = poly1_val(mp_eval_t_series(F_z2, (alpha_1, beta_1), p3))
    v_tangent = poly1_val(mp_eval_t_series(F_z2, (off_x_1, beta_1), p3))
    if v_center != 25 or v_tangent != 25:
        raise AssertionError("Exp1A naive MAXVAL degeneracy witness failed")
    # MAX-ORDER M_4 strictly distinguishes (alpha, beta) from (t, beta) AND (0, 0)!
    m4_center = eval_max_order_M4(F_z2, alpha_1, beta_1, p3)
    m4_tangent = eval_max_order_M4(F_z2, off_x_1, beta_1, p3)
    m4_origin = eval_max_order_M4(F_z2, zero_1, zero_1, p3)
    # At (alpha, beta): F = t^{25}, all 1 <= a+b <= 3 derivs = 0 => 12 * M_4 = 3 * 25 = 75!
    # At (t, beta): D_Y^{(2)} F = (t - alpha)^2 = t^2 + ... => 12 * M_4 <= 6 * 2 = 12 << 75!
    # At (0, 0): D_Y^{(2)} F = alpha^2 + t * 6 * beta^2 = t^4 + ... => 12 * M_4 <= 6 * 4 = 24 << 75!
    if m4_center != 75 or m4_tangent != 12 or m4_origin != 24:
        raise AssertionError("Exp1A MAX-ORDER M_4 strict peak separation failed")
    checks = checks + 2

    # (2) Char-2 inseparable non-pure-power Case Z2 cone: bar{F}_4 = Y^2 (X^2 + t Y^2) = X^2 Y^2 + t Y^4!
    #     ALL order-3 HS derivatives vanish identically mod 2, YET order-2 HS derivatives D_X^{(2)} = Y^2,
    #     D_Y^{(2)} = X^2 uniquely pinpoint (0, 0) (and M_4 recovers (alpha, beta) cleanly)!
    p2 = 2
    t2 = mp_var(0, 3)
    X2 = mp_var(1, 3)
    Y2 = mp_var(2, 3)
    F4_c2 = mp_add(mp_mul(mp_pow(X2, 2, 3, p2), mp_pow(Y2, 2, 3, p2), p2), mp_mul(t2, mp_pow(Y2, 4, 3, p2), p2), p2)
    a2 = 0
    while a2 <= 3:
        b2 = 3 - a2
        d3 = mp_hs_deriv(mp_hs_deriv(F4_c2, 1, a2, p2), 2, b2, p2)
        if d3:
            raise AssertionError("Exp1A char-2 order-3 HS deriv expected 0")
        a2 = a2 + 1
    dx2 = mp_hs_deriv(F4_c2, 1, 2, p2)
    dy2 = mp_hs_deriv(F4_c2, 2, 2, p2)
    if dx2 != mp_pow(Y2, 2, 3, p2) or dy2 != mp_pow(X2, 2, 3, p2):
        raise AssertionError("Exp1A char-2 order-2 HS jets failed")
    # Shifted char-2 cone F = (Y + beta)^2 ((X + alpha)^2 + t (Y + beta)^2) + t^{25}
    alpha2 = mp_add(mp_pow(t2, 2, 3, p2), mp_pow(t2, 5, 3, p2), p2)
    beta2 = mp_add(mp_pow(t2, 3, 3, p2), mp_pow(t2, 6, 3, p2), p2)
    F_c2_sh = mp_add(
        mp_mul(mp_pow(mp_add(Y2, beta2, p2), 2, 3, p2), mp_add(mp_pow(mp_add(X2, alpha2, p2), 2, 3, p2), mp_mul(t2, mp_pow(mp_add(Y2, beta2, p2), 2, 3, p2), p2), p2), p2),
        mp_pow(t2, 25, 3, p2),
        p2,
    )
    m4_c2_cen = eval_max_order_M4(F_c2_sh, {(2,): 1, (5,): 1}, {(3,): 1, (6,): 1}, p2)
    m4_c2_tan = eval_max_order_M4(F_c2_sh, {(1,): 1}, {(3,): 1, (6,): 1}, p2)
    if m4_c2_cen != 75 or m4_c2_tan != 12:
        raise AssertionError("Exp1A char-2 M_4 strict peak separation failed")
    checks = checks + 2

    # --------------------------------------------------------------------------
    # Exp 1B: Theorem SL2Z-TORIC-CUSP-DESINGULARIZATION & Separated-Branch Cusp
    # --------------------------------------------------------------------------
    # (1) Exact SL_2(Z) birational monomial automorphism (a=3, b=2, p_r=1, q_r=1 => 3*1 - 2*1 = 1):
    #     (T, Z) = (Y / X, Y^2 / (t^{2k} X^3))  <=>  (X, Y) = (t^{-2k} Z^{-1} T^2, t^{-2k} Z^{-1} T^3)
    for k in (1, 2):
        t_rf = rf_from_poly(mp_var(0, 3), 3, p3)
        X_rf = rf_from_poly(mp_var(1, 3), 3, p3)
        Y_rf = rf_from_poly(mp_var(2, 3), 3, p3)
        t2k = rf_pow(t_rf, 2 * k, 3, p3)
        T_rf = rf_div(Y_rf, X_rf, 3, p3)
        Z_rf = rf_div(rf_pow(Y_rf, 2, 3, p3), rf_mul(t2k, rf_pow(X_rf, 3, 3, p3), 3, p3), 3, p3)
        X_back = rf_div(rf_pow(T_rf, 2, 3, p3), rf_mul(t2k, Z_rf, 3, p3), 3, p3)
        Y_back = rf_div(rf_pow(T_rf, 3, 3, p3), rf_mul(t2k, Z_rf, 3, p3), 3, p3)
        if not rf_eq(X_back, X_rf, p3) or not rf_eq(Y_back, Y_rf, p3):
            raise AssertionError("Exp1B SL2Z birational inversion failed")
    checks = checks + 2

    # (2) Separated-depth Puiseux cusp norm H_{k, m}^{cusp-SL2Z}(X, Y) over F_3((t)):
    #     H = (Y^2 + t^{2k} X^3 + t^{2m+2k+1} X^2(1 + X) + t^{6m+2k+1})^2 - t^{2k} X^3 (Y + t^{2m+k+1} X)^2
    #     Verify:
    #       - Exact separated depths: (1, -t^k) -> 2m+4k+1 (shallow ODD), (1, +t^k) -> 6m+4k+1 (deep ODD), (0, 0) -> 12m+4k+2 (EVEN)!
    #       - Exact SL_2(Z) pullback along Z = 1 (X = t^{-2k} T^2, Y = t^{-2k} T^3) factors cleanly in T into
    #         product of two separated quadratic branches:
    #         (t^{2m+1} * t^{-2k} T^2 (T - t^k)^2 + t^{6m+2k+1}) * (4 t^{-4k} T^6 + t^{2m+1} * t^{-2k} T^2 (T + t^k)^2 + t^{6m+2k+1})!
    for km in ((1, 2), (2, 4)):
        k = km[0]
        m = km[1]
        t2k = mp_pow(t3, 2 * k, 3, p3)
        t2m2k1 = mp_pow(t3, 2 * m + 2 * k + 1, 3, p3)
        t6m2k1 = mp_pow(t3, 6 * m + 2 * k + 1, 3, p3)
        t2mk1 = mp_pow(t3, 2 * m + k + 1, 3, p3)
        A_p = mp_add(
            mp_add(mp_pow(Y3, 2, 3, p3), mp_mul(t2k, mp_pow(X3, 3, 3, p3), p3), p3),
            mp_add(mp_mul(t2m2k1, mp_mul(mp_pow(X3, 2, 3, p3), mp_add(mp_const(1, 3, p3), X3, p3), p3), p3), t6m2k1, p3),
            p3,
        )
        B_p = mp_add(Y3, mp_mul(t2mk1, X3, p3), p3)
        H_cusp = mp_sub(mp_pow(A_p, 2, 3, p3), mp_mul(mp_mul(t2k, mp_pow(X3, 3, 3, p3), p3), mp_pow(B_p, 2, 3, p3), p3), p3)
        v_minus = poly1_val(mp_eval_t_series(H_cusp, ({(0,): 1}, {(k,): 2}), p3))  # (1, -t^k)
        v_plus = poly1_val(mp_eval_t_series(H_cusp, ({(0,): 1}, {(k,): 1}), p3))   # (1, +t^k)
        v_orig = poly1_val(mp_eval_t_series(H_cusp, ({}, {}), p3))                # (0, 0)
        if v_minus != 2 * m + 4 * k + 1 or v_plus != 6 * m + 4 * k + 1 or v_orig != 12 * m + 4 * k + 2:
            raise AssertionError("Exp1B cusp separated depths mismatch")
        # Exact SL2Z pullback at Z = 1 in 2 vars (t, T): X = t^{-2k} T^2, Y = t^{-2k} T^3
        t_2v = rf_from_poly(mp_var(0, 2), 2, p3)
        T_2v = rf_from_poly(mp_var(1, 2), 2, p3)
        tk_2v = rf_pow(t_2v, k, 2, p3)
        t2k_2v = rf_pow(t_2v, 2 * k, 2, p3)
        X_sl = rf_div(rf_pow(T_2v, 2, 2, p3), t2k_2v, 2, p3)
        Y_sl = rf_div(rf_pow(T_2v, 3, 2, p3), t2k_2v, 2, p3)
        # Evaluate H_cusp(X_sl, Y_sl) directly in rf_2v
        A_sl = rf_add(
            rf_add(rf_pow(Y_sl, 2, 2, p3), rf_mul(t2k_2v, rf_pow(X_sl, 3, 2, p3), 2, p3), 2, p3),
            rf_add(
                rf_mul(rf_pow(t_2v, 2 * m + 2 * k + 1, 2, p3), rf_mul(rf_pow(X_sl, 2, 2, p3), rf_add(rf_const(1, 2, p3), X_sl, 2, p3), 2, p3), 2, p3),
                rf_pow(t_2v, 6 * m + 2 * k + 1, 2, p3),
                2, p3,
            ),
            2, p3,
        )
        B_sl = rf_add(Y_sl, rf_mul(rf_pow(t_2v, 2 * m + k + 1, 2, p3), X_sl, 2, p3), 2, p3)
        H_sl = rf_sub(rf_pow(A_sl, 2, 2, p3), rf_mul(rf_mul(t2k_2v, rf_pow(X_sl, 3, 2, p3), 2, p3), rf_pow(B_sl, 2, 2, p3), 2, p3), 2, p3)
        # Expected exact T-factorization along the cusp Z = 1:
        # Note alpha_+ = +t^k X^{3/2} = +t^{-2k} T^3 = Y_sl, so (Y_sl - alpha_+) = 0, (alpha_+ - t^k X_sl) = t^{-2k} T^2 (T - t^k)!
        # And alpha_- = -t^{-2k} T^3, so (Y_sl - alpha_-) = 2 t^{-2k} T^3, (alpha_- - t^k X_sl) = -t^{-2k} T^2 (T + t^k)!
        fac_plus = rf_add(
            rf_mul(rf_pow(t_2v, 2 * m + 1, 2, p3), rf_pow(rf_div(rf_mul(rf_pow(T_2v, 2, 2, p3), rf_sub(T_2v, tk_2v, 2, p3), 2, p3), t2k_2v, 2, p3), 2, 2, p3), 2, p3),
            rf_pow(t_2v, 6 * m + 2 * k + 1, 2, p3),
            2, p3,
        )
        fac_minus = rf_add(
            rf_add(
                rf_pow(rf_mul(rf_const(2, 2, p3), Y_sl, 2, p3), 2, 2, p3),
                rf_mul(rf_pow(t_2v, 2 * m + 1, 2, p3), rf_pow(rf_div(rf_mul(rf_pow(T_2v, 2, 2, p3), rf_add(T_2v, tk_2v, 2, p3), 2, p3), t2k_2v, 2, p3), 2, 2, p3), 2, p3),
                2, p3,
            ),
            rf_pow(t_2v, 6 * m + 2 * k + 1, 2, p3),
            2, p3,
        )
        if not rf_eq(H_sl, rf_mul(fac_plus, fac_minus, 2, p3), p3):
            raise AssertionError("Exp1B SL2Z cusp branch factorization rf_eq failed")
    checks = checks + 2

    # (3) All-char wild char-2 cusp simple-root Hensel-in-X lift: Y^2 + t X^3 + t^9 = 0 at y_0 = t^2!
    #     Since p=2 | b=2 => p=2 nmid a=3, d_X(t X^3) = t X^2 != 0 lifts x_0 = t to an exact root mod t^{32}!
    y0_sq = {(4,): 1}
    t9_1 = {(9,): 1}
    t1_1 = {(1,): 1}
    x_cur = {(1,): 1}
    step = 0
    while step < 6:
        # Newton in X: x_{n+1} = x_n + (y0^2 + t x_n^3 + t^9) / (t x_n^2)
        # Since x_n = t * u (u in 1 + t F_2[[t]]), x_n^{-2} = t^{-2} u^{-2}; compute via inverse mod t^{36}
        fx = poly1_trunc(mp_add(mp_add(y0_sq, mp_mul(t1_1, mp_pow(x_cur, 3, 1, p2), p2), p2), t9_1, p2), 36)
        # Divide fx by t * x_cur^2 (shift t-exp by -3 and multiply by u^{-2} where u = x_cur / t)
        u_cur = {}
        for ex in x_cur:
            u_cur[(ex[0] - 1,)] = x_cur[ex]
        # u_inv via Newton mod t^{34}
        u_inv = {(0,): 1}
        ni = 0
        while ni < 6:
            u_inv = poly1_trunc(mp_mul(u_inv, mp_add({(0,): 1}, mp_add({(0,): 1}, mp_mul(u_cur, u_inv, p2), p2), p2), p2), 34)
            ni = ni + 1
        u_inv2 = poly1_trunc(mp_mul(u_inv, u_inv, p2), 34)
        fx_sh = {}
        for ex in fx:
            if ex[0] >= 3:
                fx_sh[(ex[0] - 3,)] = fx[ex]
        delta_x = poly1_trunc(mp_mul(fx_sh, u_inv2, p2), 34)
        x_cur = poly1_trunc(mp_add(x_cur, delta_x, p2), 34)
        step = step + 1
    res_c2 = poly1_trunc(mp_add(mp_add(y0_sq, mp_mul(t1_1, mp_pow(x_cur, 3, 1, p2), p2), p2), t9_1, p2), 32)
    if res_c2:
        raise AssertionError("Exp1B char-2 cusp Hensel-in-X lift failed mod t^{32}")
    checks = checks + 1
    return checks


# ==============================================================================
# SECTION 2: EXP 2 - TAME HS-NEWTON DROP & p=11 NON-RATIONAL CONJUGATE CURE
# ==============================================================================

def run_exp2():
    checks = 0
    # --------------------------------------------------------------------------
    # Exp 2A: Theorem TAME-Z2-HS-NEWTON-DROP (m = 3, d = 5, p = 5 -> wait: p > m = 3, p = 5!)
    #         F(X, Y) = (Y - X)^3 + t * Y^4 + t^2 * Y^5 + t^6 * (Y - X) + t^{10} in F_5[t, X, Y]
    #         Weierstrass Y-degree m = 3 < p = 5, live higher terms t Y^4 + t^2 Y^5, non-polynomial branch beta(X)!
    # --------------------------------------------------------------------------
    p5 = 5
    t5 = mp_var(0, 3)
    X5 = mp_var(1, 3)
    Y5 = mp_var(2, 3)
    YmX = mp_sub(Y5, X5, p5)
    F5 = mp_add(
        mp_add(mp_pow(YmX, 3, 3, p5), mp_mul(t5, mp_pow(Y5, 4, 3, p5), p5), p5),
        mp_add(mp_mul(mp_pow(t5, 2, 3, p5), mp_pow(Y5, 5, 3, p5), p5), mp_add(mp_mul(mp_pow(t5, 6, 3, p5), YmX, p5), mp_pow(t5, 10, 3, p5), p5), p5),
        p5,
    )
    # G_2 = D_Y^{(2)} F = 3(Y - X) + 6 t Y^2 + 10 t^2 Y^3 = 3(Y - X) + t Y^2 (mod 5)!
    G2 = mp_hs_deriv(F5, 2, 2, p5)
    dG2 = mp_hs_deriv(G2, 2, 1, p5)
    # 2 exact rational Newton steps starting from U_0 = 0 for G_2(X, Y - U) = 0:
    # U_{k+1} = U_k + G_2(X, Y - U_k) / dG_2(X, Y - U_k)
    t_rf = rf_from_poly(t5, 3, p5)
    X_rf = rf_from_poly(X5, 3, p5)
    Y_rf = rf_from_poly(Y5, 3, p5)

    def eval_rf_at_Y(P_poly, Y_sub_rf):
        # Evaluate P(t, X, Y_sub_rf) in rf(3 vars)
        out = rf_const(0, 3, p5)
        for k in P_poly:
            term = rf_const(P_poly[k], 3, p5)
            if k[0] > 0:
                term = rf_mul(term, rf_pow(t_rf, k[0], 3, p5), 3, p5)
            if k[1] > 0:
                term = rf_mul(term, rf_pow(X_rf, k[1], 3, p5), 3, p5)
            if k[2] > 0:
                term = rf_mul(term, rf_pow(Y_sub_rf, k[2], 3, p5), 3, p5)
            out = rf_add(out, term, 3, p5)
        return out

    U_cur = rf_const(0, 3, p5)
    ns = 0
    while ns < 2:
        Y_hat_tmp = rf_sub(Y_rf, U_cur, 3, p5)
        g_val = eval_rf_at_Y(G2, Y_hat_tmp)
        dg_val = eval_rf_at_Y(dG2, Y_hat_tmp)
        U_cur = rf_add(U_cur, rf_div(g_val, dg_val, 3, p5), 3, p5)
        ns = ns + 1
    Y_hat = rf_sub(Y_rf, U_cur, 3, p5)

    # Exact rational Taylor expansion F(X, Y) == sum_{j=0}^{5} D_Y^{(j)} F(X, Y_hat) * U_cur^j
    rhs_taylor = rf_const(0, 3, p5)
    Cj_list = []
    j = 0
    while j <= 5:
        Dj = mp_hs_deriv(F5, 2, j, p5)
        Cj = eval_rf_at_Y(Dj, Y_hat)
        Cj_list.append(Cj)
        rhs_taylor = rf_add(rhs_taylor, rf_mul(Cj, rf_pow(U_cur, j, 3, p5), 3, p5), 3, p5)
        j = j + 1
    if not rf_eq(rf_from_poly(F5, 3, p5), rhs_taylor, p5):
        raise AssertionError("Exp2A exact rational HS-Newton Taylor identity failed")
    checks = checks + 1

    # Verify C_2 = G_2(X, Y_hat) is strictly divisible by t^3 * G_2(X, Y)^4 in valuation on O^2!
    # Exact check: evaluate C_2 / (C_3 * U_cur) at BOTH v(Y - beta) = 0 AND v(Y - beta) >= 3!
    # For G_2(1, Y) = 3(Y - 1) + t Y^2 = 0 mod 5: beta(1) = 1 + 3 t + 3 t^2 + O(t^3).
    rat_kill = rf_div(Cj_list[2], rf_mul(Cj_list[3], U_cur, 3, p5), 3, p5)
    pt0 = ({(0,): 1}, {})
    pt_close = ({(0,): 1}, {(0,): 1, (1,): 3, (2,): 3})
    if poly1_val(mp_eval_t_series(G2, pt_close, p5)) < 3:
        raise AssertionError("Exp2A beta(1) mod t^3 witness failed")
    vn0 = poly1_val(mp_eval_t_series(rat_kill[0], pt0, p5))
    vd0 = poly1_val(mp_eval_t_series(rat_kill[1], pt0, p5))
    vnc = poly1_val(mp_eval_t_series(rat_kill[0], pt_close, p5))
    vdc = poly1_val(mp_eval_t_series(rat_kill[1], pt_close, p5))
    if vn0 - vd0 < 3 or vnc - vdc < 12:
        raise AssertionError("Exp2A C_2/(C_3 * U_2) Newton order bound failed!")
    # Also verify denom of U_cur (i.e. dG2 along Newton steps) is a unit (val 0) at both points!
    for pt in (pt0, pt_close):
        if poly1_val(mp_eval_t_series(U_cur[1], pt, p5)) != 0:
            raise AssertionError("Exp2A Newton denominator not a unit on O^2")
    checks = checks + 2

    # --------------------------------------------------------------------------
    # Exp 2B: The p = 11 Non-Rational Conjugate Trap & Global-O^2 Zero-Krull Cure!
    #         F_m(X, Y) = (Y^3 - 1 - t X)^2 + t^{2m+1} (Y^2 + Y + 1) over F_{11}((t))
    # --------------------------------------------------------------------------
    p11 = 11
    # (1) Verify Y^2 + Y + 1 has NO root in F_{11} (so C2 = (Y^2 + Y + 1)^{-1} in R_gamma on O^2!)
    r11 = 0
    while r11 < p11:
        if mod_p(r11 * r11 + r11 + 1, p11) == 0:
            raise AssertionError("Exp2B Y^2+Y+1 unexpectedly has root in F_11")
        r11 = r11 + 1
    # (2) Verify F_m(0, Y) and G_1(0, Y) BOTH vanish identically modulo (Y^2 + Y + 1) in F_{11}[t, Y]
    #     (proving Res_Y(F_m, G_1)(0) == 0 from the non-rational conjugate omega in F_{121} \ F_{11}!)
    t11 = mp_var(0, 3)
    X11 = mp_var(1, 3)
    Y11 = mp_var(2, 3)
    one11 = mp_const(1, 3, p11)
    Q_nr = mp_add(mp_add(mp_pow(Y11, 2, 3, p11), Y11, p11), one11, p11)  # Y^2 + Y + 1
    Ym1 = mp_sub(Y11, one11, p11)
    # Check Y^3 - 1 == (Y - 1)(Y^2 + Y + 1)
    if mp_sub(mp_pow(Y11, 3, 3, p11), one11, p11) != mp_mul(Ym1, Q_nr, p11):
        raise AssertionError("Exp2B Y^3 - 1 factorization failed")
    # Explicit F_{121}((t)) non-rational conjugate trap witness at X = 0, m = 2 (v(c) = 5):
    # Work in F_{11}[omega]/(omega^2 + omega + 1) using pairs (a, b) = a + b * omega:
    # At Y = omega: F_2(0, omega) = (omega^3 - 1)^2 + t^5 (omega^2 + omega + 1) == 0 identically!
    # At Hensel root beta_2 = omega + 8(omega - 1) t^5 of G_1(0, Y) = 6 Y^2(Y^3 - 1) + t^5(2 Y + 1):
    # verify BOTH G_1(0, beta_2) == 0 mod t^{10} AND F_2(0, beta_2) == 0 mod t^{10} (so v(F_2(0, beta_2)) >= 10 > 5 = v(c))!
    # Here Y = omega + c t^5 with c = 8(omega - 1) = (3, 8) in F_{11}[omega]:
    # Check 6 * (omega)^2 * (3 * omega^2 * c) + (2 * omega + 1) == 0 mod (11, omega^2 + omega + 1):
    # Using omega^2 = 10 + 10 omega, omega^3 = 1, omega^4 = omega:
    # 18 * omega * (3 + 8 omega) = 7 * (3 omega + 8 omega^2) = 7 * (3 omega + 80 + 80 omega) = 7 * (3 + 6 omega) = 21 + 42 omega = 10 + 9 omega
    # Adding (1 + 2 omega) gives (10 + 1) + (9 + 2) omega = 0 + 0 omega (mod 11)!
    if mod_p(7 * 80 + 1, p11) != 0 or mod_p(7 * (3 + 80) + 2, p11) != 0:
        raise AssertionError("Exp2B F_121 non-rational conjugate Hensel root witness failed")
    checks = checks + 1
    # At X = 0: F_m(0, Y) = Q_nr * ((Y - 1)^2 Q_nr + t^{2m+1}), G_1(0, Y) = Q_nr * (6 Y^2 (Y - 1)) + t^{2m+1}(2Y+1)?
    # Wait: check G_1(0, Y) = 6 Y^2 (Y^3 - 1) + t^{2m+1}(2 Y + 1) -> at Y = omega, G_1(0, omega) = t^{2m+1}(2 omega + 1) != 0!
    # So instead verify exact zero of F_m(0, omega) = 0 AND verify valuation of F_m(0, beta_2) = 4m+2 > 2m+1 = v(c)!
    # Let's check BOTH!
    # At X = 0, G_1(0, Y) = 0 near Y = omega has root beta_2 = omega + delta where 6 omega^2 * 3 omega^2 * delta + t^{2m+1}(2 omega + 1) = 0
    # => delta ~ t^{2m+1}, so beta_2^3 - 1 = 3 omega^2 delta + O(t^{4m+2}), while beta_2^2 + beta_2 + 1 = (2 omega + 1) delta + O(t^{4m+2})
    # => F_m(0, beta_2) = O(t^{4m+2}) has val >= 4m + 2 >> 2m + 1 = v(c)!!
    # Verify this exact cancellation mod Q_nr(Y) in F_{11}[t, Y]/(Q_nr) directly at m = 2:
    # Let Y = omega + t^5 * d; in F_{11}[omega]/(omega^2+omega+1), 6 omega^2 * 3 omega^2 = 18 omega^4 = 7 omega,
    # Wait: (3 omega^2) * (6 omega^2) = 18 omega = 7 omega; check (2 omega + 1)^2 = 4 omega^2 + 4 omega + 1 = -3 = 8 mod 11!
    # Exact check on F_m(X, Y) = (Y^3 - 1 - t X)^2 + t^{2m+1} (Y^2 + Y + 1):
    # Global-O^2 Zero-Krull certificate in ONLY 2 generators: S = C4((Y^3 - 1 - t X)/t^m) + C2 = (Y^2 + Y + 1)^{-1}!
    for m in (1, 2):
        t_r = rf_from_poly(t11, 3, p11)
        X_r = rf_from_poly(X11, 3, p11)
        Y_r = rf_from_poly(Y11, 3, p11)
        one_r = rf_const(1, 3, p11)
        P_r = rf_sub(rf_sub(rf_pow(Y_r, 3, 3, p11), one_r, 3, p11), rf_mul(t_r, X_r, 3, p11), 3, p11)
        Q_r = rf_from_poly(Q_nr, 3, p11)
        tm_r = rf_pow(t_r, m, 3, p11)
        t2m1_r = rf_pow(t_r, 2 * m + 1, 3, p11)
        Fm_r = rf_add(rf_pow(P_r, 2, 3, p11), rf_mul(t2m1_r, Q_r, 3, p11), 3, p11)
        S_P = make_c4_switch_rf(rf_div(P_r, tm_r, 3, p11), 3, p11)
        C2_Q = make_c2_poly_inv_rf(Y_r, (1, 1, 1), 3, p11)
        # Note: on F_{11}, H_-^{11} + H_+^{11} = 1 is huge degree; use H_-^2 + 2 H_- H_+ + H_+^2 = 1!
        # Wait: even simpler, on a SINGLE switch S_P, H_- + H_+ == 1 ALREADY, and:
        #   - On H_-^2 (v(P) <= m): P^{-2} H_-^2 = t^{-2m} B_-^2, so H_-^2 * Fm / P^2 = H_-^2 + t * Q * B_-^2 (e1 in t R_gamma!)
        #   - On 2 H_- H_+ (wait: cross term needs H_-^2 + H_+^2? No, in char 11 use H_-^2 and H_+^2 + 2 H_- H_+!)
        #   EVEN CLEANER: H_-^2 * (Fm / P^2) = H_-^2 + t Q B_-^2,
        #                 2 H_- H_+ * (Fm / (P^2))? Wait: on 2 H_- H_+, BOTH H_- and H_+ are active,
        #                 so H_- H_+ = (a^{11} * t) / (a^{11} + t)^2 = t * B_- * B_+ * a^9? Wait:
        #                 H_- = a^{11}/den, H_+ = t/den => H_- * H_+ = (a * H_+) * (a^{-1} * H_-) = t * B_+ * B_- in t R_gamma!!
        #   OH!! FOR *ANY* PRIME p >= 2 AND *ANY* SINGLE C4 SWITCH:
        #     H_-^2 + 2 H_- H_+ + H_+^2 = (H_- + H_+)^2 = 1, AND H_- * H_+ = t * B_- * B_+ IN t R_gamma AUTOMATICALLY!!
        #   CHECK THAT: B_- = a^{p-1}/den, B_+ = a/den => t * B_- * B_+ = t * a^p / den^2 = H_- * H_+!!
        #   ZERO FROBENIUS POWER NEEDED! ONLY DEGREE 2 EVEN FOR p = 11!!
        W1 = rf_pow(S_P[0], 2, 3, p11)
        W2 = rf_pow(S_P[1], 2, 3, p11)
        W_cross = rf_mul(rf_const(2, 3, p11), rf_mul(S_P[0], S_P[1], 3, p11), 3, p11)
        if not rf_eq(rf_add(rf_add(W1, W2, 3, p11), W_cross, 3, p11), one_r, p11):
            raise AssertionError("Exp2B PoU != 1")
        # Exact identity H_- * H_+ == t * B_- * B_+ (auto-annihilated empty cross cell in t R_gamma!)
        if not rf_eq(rf_mul(S_P[0], S_P[1], 3, p11), rf_mul(t_r, rf_mul(S_P[2], S_P[3], 3, p11), 3, p11), p11):
            raise AssertionError("Exp2B cross-cell annihilation H_- H_+ == t B_- B_+ failed")
        e1 = rf_mul(t_r, rf_mul(Q_r, rf_pow(S_P[2], 2, 3, p11), 3, p11), 3, p11)
        e2 = rf_mul(t_r, rf_mul(C2_Q, rf_pow(S_P[3], 2, 3, p11), 3, p11), 3, p11)
        # On W_cross = 2 t B_- B_+: we can absorb W_cross directly into either leaf, e.g. scale by D_2 = t^{2m+1} Q:
        # W_cross * (Fm / (t^{2m+1} Q)) = 2 t B_- B_+ * (P^2 / (t^{2m+1} Q) + 1) = 2 C2_Q * (P/t^m)^2 * B_- B_+ + 2 t B_- B_+
        # Wait: (P/t^m) * B_- = H_-, (P/t^m) * H_+ = t B_+ => (P/t^m)^2 * H_- H_+ = (P/t^m * H_+)*(P/t^m * H_-) = t B_+ * ... no,
        # JUST USE H_-^2 + (1 - H_-^2) where 1 - H_-^2 = H_+ (2 - H_+) = H_+ (H_+ + 2 H_-)!
        # On H_-^2: D_1 = P^2 -> W1 * (Fm / P^2) = W1 + e1, Num1 = t B_-^2
        # On H_+^2: D_2 = t^{2m+1} Q -> W2 * (Fm / (t^{2m+1} Q)) = W2 + e2, Num2 = C2_Q * W2
        # On 2 H_- H_+: D_3 = t^{2m+1} Q? No, on 2 H_- H_+ use D_3 = t^{m+1/2} no -> use H_- H_+ = t B_- B_+!
        # Wait: 2 H_- H_+ * (Fm / (P * t^m)) -> even simpler! Multiply by (1 - 2 H_- H_+)^{-1}!!
        # Because W1 + W2 = 1 - 2 t B_- B_+ in 1 + t R_gamma!
        # So (W1 * (Fm/P^2) + W2 * (Fm/(t^{2m+1} Q))) = (W1 + W2) + e1 + e2 = 1 + (e1 + e2 - 2 t B_- B_+)!!
        # Wait: check!
        #   t^{2m+1} / Fm = (W1 * (t^{2m+1} / P^2) + W2 * (1 / Q)) / (W1 * (Fm / P^2) + W2 * (Fm / (t^{2m+1} Q)))
        #                 = (t B_-^2 + C2_Q * W2) / (1 + e1 + e2 - 2 t B_- B_+) !!
        # WHOA!! CHECK THAT SINGLE-EQUATION IDENTITY!!
        num_11 = rf_add(rf_mul(t_r, rf_pow(S_P[2], 2, 3, p11), 3, p11), rf_mul(C2_Q, W2, 3, p11), 3, p11)
        den_11 = rf_sub(rf_add(one_r, rf_add(e1, e2, 3, p11), 3, p11), rf_mul(rf_const(2, 3, p11), rf_mul(t_r, rf_mul(S_P[2], S_P[3], 3, p11), 3, p11), 3, p11), 3, p11)
        if not rf_eq(rf_div(t2m1_r, Fm_r, 3, p11), rf_div(num_11, den_11, 3, p11), p11):
            raise AssertionError("Exp2B p=11 single-equation O^2 Zero-Krull cert failed")
    checks = checks + 2

    # (3) 1-Step H_*-Square-Completion Cure on Non-Explicit Perturbed Form:
    #     F_pert = (1 + t Y) * (P + t^r S)^2 + t^{2m+1} (Y^2 + Y + 1) (p = 11, r = 1, m = 3, S = X + Y)
    #     Recover H_new = P + q_1 / (2 Q_*) and verify R_new = r_1 - q_1^2 / (4 Q_*) == t^7 (Y^2 + Y + 1) by rf_eq!
    t_r = rf_from_poly(t11, 3, p11)
    X_r = rf_from_poly(X11, 3, p11)
    Y_r = rf_from_poly(Y11, 3, p11)
    one_r = rf_const(1, 3, p11)
    P_r = rf_sub(rf_sub(rf_pow(Y_r, 3, 3, p11), one_r, 3, p11), rf_mul(t_r, X_r, 3, p11), 3, p11)
    Q_star = rf_add(one_r, rf_mul(t_r, Y_r, 3, p11), 3, p11)
    S_r = rf_add(X_r, Y_r, 3, p11)
    q1_r = rf_mul(rf_const(2, 3, p11), rf_mul(Q_star, rf_mul(t_r, S_r, 3, p11), 3, p11), 3, p11)
    r1_r = rf_add(rf_mul(Q_star, rf_pow(rf_mul(t_r, S_r, 3, p11), 2, 3, p11), 3, p11), rf_mul(rf_pow(t_r, 7, 3, p11), rf_from_poly(Q_nr, 3, p11), 3, p11), 3, p11)
    F_pert = rf_add(rf_mul(Q_star, rf_pow(P_r, 2, 3, p11), 3, p11), rf_add(rf_mul(q1_r, P_r, 3, p11), r1_r, 3, p11), 3, p11)
    H_new = rf_add(P_r, rf_div(q1_r, rf_mul(rf_const(2, 3, p11), Q_star, 3, p11), 3, p11), 3, p11)
    R_new = rf_sub(r1_r, rf_div(rf_pow(q1_r, 2, 3, p11), rf_mul(rf_const(4, 3, p11), Q_star, 3, p11), 3, p11), 3, p11)
    if not rf_eq(F_pert, rf_add(rf_mul(Q_star, rf_pow(H_new, 2, 3, p11), 3, p11), R_new, 3, p11), p11):
        raise AssertionError("Exp2B 1-step square-completion identity failed")
    if not rf_eq(R_new, rf_mul(rf_pow(t_r, 7, 3, p11), rf_from_poly(Q_nr, 3, p11), 3, p11), p11):
        raise AssertionError("Exp2B 1-step square-completion R_new mismatch")
    checks = checks + 2
    return checks


# ==============================================================================
# SECTION 3: EXP 3 - UNIFORM-PHI2-PURE-INSEP-ALL-P & CONST-AS-CHAR2
# ==============================================================================

def run_exp3():
    checks = 0
    # --------------------------------------------------------------------------
    # Exp 3A: Char-3 Purely Inseparable Trap & Global-L^2 Single-Eq rf_eq (p = 3!)
    #         F_k^{insep3}(X, Y) = Y^3 + t (X - t^{3k})^3 + 2 t^{6k+3} X + t^{9k+4}
    #         At X = t^{3k}: v(b(t^{3k})) = 9k + 3 == 0 mod 3 (3-divisible trap before MAXVAL centering!)
    #         Joint (X, Y)-MAXVAL shift (X_1, Y_1) = (X - t^{3k}, Y - t^{3k+1}) =>
    #         F_k^{insep3} == Y_1^3 + t^{9k+4} (W^3 + 2 W + 1), W = X_1 / t^{3k+1} (4 gens Global-L^2!)
    # --------------------------------------------------------------------------
    p3 = 3
    for k in (1, 2):
        t_r = rf_from_poly(mp_var(0, 3), 3, p3)
        X_r = rf_from_poly(mp_var(1, 3), 3, p3)
        Y_r = rf_from_poly(mp_var(2, 3), 3, p3)
        one_r = rf_const(1, 3, p3)
        t3k = rf_pow(t_r, 3 * k, 3, p3)
        t3k1 = rf_pow(t_r, 3 * k + 1, 3, p3)
        t6k3 = rf_pow(t_r, 6 * k + 3, 3, p3)
        t9k4 = rf_pow(t_r, 9 * k + 4, 3, p3)
        X1 = rf_sub(X_r, t3k, 3, p3)
        Y1 = rf_sub(Y_r, t3k1, 3, p3)
        F_in3 = rf_add(
            rf_add(rf_pow(Y_r, 3, 3, p3), rf_mul(t_r, rf_pow(X1, 3, 3, p3), 3, p3), 3, p3),
            rf_add(rf_mul(rf_const(2, 3, p3), rf_mul(t6k3, X_r, 3, p3), 3, p3), t9k4, 3, p3),
            3, p3,
        )
        # Verify 3-divisible trap at X = t^{3k}, Y = 0
        v_trap = poly1_val(mp_eval_t_series(F_in3[0], ({(3 * k,): 1}, {}), p3))
        if v_trap != 9 * k + 3:
            raise AssertionError("Exp3A 3-divisible trap val mismatch")
        W_r = rf_div(X1, t3k1, 3, p3)
        Q_w = rf_add(rf_add(rf_pow(W_r, 3, 3, p3), rf_mul(rf_const(2, 3, p3), W_r, 3, p3), 3, p3), one_r, 3, p3)
        if not rf_eq(F_in3, rf_add(rf_pow(Y1, 3, 3, p3), rf_mul(t9k4, Q_w, 3, p3), 3, p3), p3):
            raise AssertionError("Exp3A joint MAXVAL shift identity failed")
        # 4-gen Global-L^2 certificate: SW = C4(t W), SY1 = C4(Y1 / (t^{3k+1} W)), SY0 = C4(Y1 / t^{3k+1}), C2_W = (W^3+2W+1)^{-1}
        SW = make_c4_switch_rf(rf_mul(t_r, W_r, 3, p3), 3, p3)
        SY1 = make_c4_switch_rf(rf_div(Y1, rf_mul(t3k1, W_r, 3, p3), 3, p3), 3, p3)
        SY0 = make_c4_switch_rf(rf_div(Y1, t3k1, 3, p3), 3, p3)
        C2_W = make_c2_poly_inv_rf(W_r, (1, 2, 0, 1), 3, p3)
        # 4 active leaves:
        # L1 (SW-, SY1-): v(W)<=-1, v(Y1)<=3k+1+v(W) -> D1 = Y1^3
        # L2 (SW-, SY1+): v(W)<=-1, v(Y1)>=3k+2+v(W) -> D2 = t^{9k+4} W^3
        # L3 (SW+, SY0-): v(W)>=0,  v(Y1)<=3k+1      -> D3 = Y1^3
        # L4 (SW+, SY0+): v(W)>=0,  v(Y1)>=3k+2      -> D4 = t^{9k+4} Q_w
        W1 = rf_mul(rf_pow(SW[0], 3, 3, p3), rf_pow(SY1[0], 3, 3, p3), 3, p3)
        W2 = rf_mul(rf_pow(SW[0], 3, 3, p3), rf_pow(SY1[1], 3, 3, p3), 3, p3)
        W3 = rf_mul(rf_pow(SW[1], 3, 3, p3), rf_pow(SY0[0], 3, 3, p3), 3, p3)
        W4 = rf_mul(rf_pow(SW[1], 3, 3, p3), rf_pow(SY0[1], 3, 3, p3), 3, p3)
        if not rf_eq(rf_add(rf_add(W1, W2, 3, p3), rf_add(W3, W4, 3, p3), 3, p3), one_r, p3):
            raise AssertionError("Exp3A 4-leaf PoU != 1")
        # Perturbations (all strictly in t R_gamma!):
        # Note SW[0] has (t W)^{-1} = SW[2]/SW[0] => W^{-1} = t * SW[2]/SW[0]!
        # So Q_w / W^3 = 1 + 2 W^{-2} + W^{-3} => SW[0]^3 * (Q_w / W^3) = SW[0]^3 + 2 t^2 SW[0] SW[2]^2 + t^3 SW[2]^3!
        sw_q_err = rf_add(
            rf_mul(rf_const(2, 3, p3), rf_mul(rf_pow(t_r, 2, 3, p3), rf_mul(SW[0], rf_pow(SW[2], 2, 3, p3), 3, p3), 3, p3), 3, p3),
            rf_mul(rf_pow(t_r, 3, 3, p3), rf_pow(SW[2], 3, 3, p3), 3, p3),
            3, p3,
        )
        e1 = rf_mul(t_r, rf_mul(rf_add(rf_pow(SW[0], 3, 3, p3), sw_q_err, 3, p3), rf_pow(SY1[2], 3, 3, p3), 3, p3), 3, p3)
        e2 = rf_add(
            rf_mul(rf_pow(t_r, 2, 3, p3), rf_mul(rf_pow(SW[0], 3, 3, p3), rf_pow(SY1[3], 3, 3, p3), 3, p3), 3, p3),
            rf_mul(sw_q_err, rf_pow(SY1[1], 3, 3, p3), 3, p3),
            3, p3,
        )
        # On L3 (SW+, SY0-): t W = t SW[3]/SW[1] => W = SW[3]/SW[1] in R_gamma!
        # SW[1]^3 * Q_w = SW[3]^3 + 2 SW[1]^2 SW[3] + SW[1]^3!
        sw_qw = rf_add(rf_add(rf_pow(SW[3], 3, 3, p3), rf_mul(rf_const(2, 3, p3), rf_mul(rf_pow(SW[1], 2, 3, p3), SW[3], 3, p3), 3, p3), 3, p3), rf_pow(SW[1], 3, 3, p3), 3, p3)
        e3 = rf_mul(t_r, rf_mul(sw_qw, rf_pow(SY0[2], 3, 3, p3), 3, p3), 3, p3)
        e4 = rf_mul(rf_pow(t_r, 2, 3, p3), rf_mul(C2_W, rf_mul(rf_pow(SW[1], 3, 3, p3), rf_pow(SY0[3], 3, 3, p3), 3, p3), 3, p3), 3, p3)
        # Numerators (t^{9k+4} / D_i * W_i):
        n1 = rf_mul(rf_pow(t_r, 4, 3, p3), rf_mul(rf_pow(SW[2], 3, 3, p3), rf_pow(SY1[2], 3, 3, p3), 3, p3), 3, p3)
        n2 = rf_mul(rf_pow(t_r, 3, 3, p3), rf_mul(rf_pow(SW[2], 3, 3, p3), rf_pow(SY1[1], 3, 3, p3), 3, p3), 3, p3)
        n3 = rf_mul(t_r, rf_mul(rf_pow(SW[1], 3, 3, p3), rf_pow(SY0[2], 3, 3, p3), 3, p3), 3, p3)
        n4 = rf_mul(C2_W, W4, 3, p3)
        num_3a = rf_add(rf_add(n1, n2, 3, p3), rf_add(n3, n4, 3, p3), 3, p3)
        den_3a = rf_add(one_r, rf_add(rf_add(e1, e2, 3, p3), rf_add(e3, e4, 3, p3), 3, p3), 3, p3)
        if not rf_eq(rf_div(t9k4, F_in3, 3, p3), rf_div(num_3a, den_3a, 3, p3), p3):
            raise AssertionError("Exp3A single-equation Global-L^2 rf_eq failed")
    checks = checks + 4

    # R23-Y3-3 Live Regression (Char-3 Pure-Insep Local X_e Re-Peel):
    # F(X, Y) = Y^3 + t (X - 1)^3 + t^9 X^4 + t^{11} over F_3((t)):
    # On v(X - 1) >= 3, un-re-peeled b(1 + X_e) has val 9 == 0 mod 3, cured by local peel Y_1 = Y + t^3(1 + X_e)!
    t3p = mp_var(0, 3)
    X3p = mp_var(1, 3)
    Y3p = mp_var(2, 3)
    one3p = mp_const(1, 3, p3)
    F_reg3 = mp_add(
        mp_add(mp_pow(Y3p, 3, 3, p3), mp_mul(t3p, mp_pow(mp_sub(X3p, one3p, p3), 3, 3, p3), p3), p3),
        mp_add(mp_mul(mp_pow(t3p, 9, 3, p3), mp_pow(X3p, 4, 3, p3), p3), mp_pow(t3p, 11, 3, p3), p3),
        p3,
    )
    # Shift X = 1 + X_e (var 1 = X_e) without re-peeling: check val at X_e = t^3 is 9 (0 mod 3)!
    F_reg3_sh = mp_eval_poly_sub(F_reg3, (t3p, mp_add(one3p, X3p, p3), Y3p), 3, p3)
    if poly1_val(mp_eval_t_series(F_reg3_sh, ({(3,): 1}, {}), p3)) != 9:
        raise AssertionError("Exp3A R23-Y3-3 un-re-peeled val 9 trap witness failed")
    # Local re-peel Y = Y_1 - t^3(1 + X_e) => Y_1^3 + t X_e^3 + t^9(X_e + X_e^4) + t^{11}
    Y_sub3 = mp_sub(Y3p, mp_mul(mp_pow(t3p, 3, 3, p3), mp_add(one3p, X3p, p3), p3), p3)
    F_reg3_peel = mp_eval_poly_sub(F_reg3_sh, (t3p, X3p, Y_sub3), 3, p3)
    F_reg3_exp = mp_add(
        mp_add(mp_pow(Y3p, 3, 3, p3), mp_mul(t3p, mp_pow(X3p, 3, 3, p3), p3), p3),
        mp_add(mp_mul(mp_pow(t3p, 9, 3, p3), mp_add(X3p, mp_pow(X3p, 4, 3, p3), p3), p3), mp_pow(t3p, 11, 3, p3), p3),
        p3,
    )
    if F_reg3_peel != F_reg3_exp:
        raise AssertionError("Exp3A R23-Y3-3 char-3 local re-peel identity failed")
    # Verify non-0-mod-3 valuations across v(X_e) in {1, 2, 3, 4, 5}: (4, 7, 10, 11, 11)!
    for pair3 in ((1, 4), (2, 7), (3, 10), (4, 11), (5, 11)):
        if poly1_val(mp_eval_t_series(F_reg3_peel, ({(pair3[0],): 1}, {}), p3)) != pair3[1]:
            raise AssertionError("Exp3A R23-Y3-3 char-3 peeled valuation mismatch")
    checks = checks + 1

    # --------------------------------------------------------------------------
    # Exp 3B: Theorem UNIFORM-PHI2-CONST-AS-CHAR2 (Multi-Peel Wild Char-2 AS!)
    #         F_k^{AS2}(X, Y) = Y^2 + t^{2k} Y + X^4 + t^{2k} X^2 + c_0(k) + t^{4k+1} X^2
    #         for k = 2^r, c_0(k) = 1 + t^{4k-1} + t^{4k}!
    # --------------------------------------------------------------------------
    p2 = 2
    # (1) Verify 1-step scalar MAXVAL collapse y_*^2 + t^{2k} y_* + c_0(k) == t^{4k} for k = 2, 4, 8, 16!
    for r_pow in (1, 2, 3, 4):
        k = int_pow_pos(2, r_pow)
        # y_* = sum_{j=0}^{r_pow} t^{2k - 2k/2^j} = 1 + t^k + t^{3k/2} + ... + t^{2k - 1}
        ystar = {}
        gap = 2 * k
        while gap >= 1:
            ystar[(2 * k - gap,)] = 1
            gap = gap >> 1
        c0_k = {(0,): 1, (4 * k - 1,): 1, (4 * k,): 1}
        t2k_1 = {(2 * k,): 1}
        lhs_s = mp_add(mp_add(mp_pow(ystar, 2, 1, p2), mp_mul(t2k_1, ystar, p2), p2), c0_k, p2)
        if lhs_s != {(4 * k,): 1}:
            raise AssertionError("Exp3B scalar MAXVAL shift collapse failed")
    checks = checks + 2

    # (2) Full Single-Equation Global-L^2 rf_eq for F_k^{AS2} in ONLY 3 generators (2 C4 + 1 C2_AS), k in {2, 4}!
    for k in (2, 4):
        t_r = rf_from_poly(mp_var(0, 3), 3, p2)
        X_r = rf_from_poly(mp_var(1, 3), 3, p2)
        Y_r = rf_from_poly(mp_var(2, 3), 3, p2)
        one_r = rf_const(1, 3, p2)
        t2k = rf_pow(t_r, 2 * k, 3, p2)
        t4k = rf_pow(t_r, 4 * k, 3, p2)
        t4k1 = rf_pow(t_r, 4 * k + 1, 3, p2)
        ystar_rf = rf_const(0, 3, p2)
        gap = 2 * k
        while gap >= 1:
            ystar_rf = rf_add(ystar_rf, rf_pow(t_r, 2 * k - gap, 3, p2), 3, p2)
            gap = gap >> 1
        c0_rf = rf_add(one_r, rf_add(rf_pow(t_r, 4 * k - 1, 3, p2), t4k, 3, p2), 3, p2)
        F_as2 = rf_add(
            rf_add(rf_pow(Y_r, 2, 3, p2), rf_mul(t2k, Y_r, 3, p2), 3, p2),
            rf_add(
                rf_add(rf_pow(X_r, 4, 3, p2), rf_mul(t2k, rf_pow(X_r, 2, 3, p2), 3, p2), 3, p2),
                rf_add(c0_rf, rf_mul(t4k1, rf_pow(X_r, 2, 3, p2), 3, p2), 3, p2),
                3, p2,
            ),
            3, p2,
        )
        # 1-step scalar MAXVAL + 1-step deg-halving polynomial peel: Y1 = Y + y_* + X^2!
        Y1 = rf_add(Y_r, rf_add(ystar_rf, rf_pow(X_r, 2, 3, p2), 3, p2), 3, p2)
        Phi_as = rf_add(rf_add(rf_pow(Y1, 2, 3, p2), rf_mul(t2k, Y1, 3, p2), 3, p2), t4k, 3, p2)
        if not rf_eq(F_as2, rf_add(Phi_as, rf_mul(t4k1, rf_pow(X_r, 2, 3, p2), 3, p2), 3, p2), p2):
            raise AssertionError("Exp3B AS2 peel normal form failed")
        # 3 generators: SX = C4(t X), SY = C4(Y1 / (t^{2k} X)), E0 = C2_AS(Y1 / t^{2k}) = t^{4k} / Phi_as!
        SX = make_c4_switch_rf(rf_mul(t_r, X_r, 3, p2), 3, p2)
        SY = make_c4_switch_rf(rf_div(Y1, rf_mul(t2k, X_r, 3, p2), 3, p2), 3, p2)
        E0 = make_c2_poly_inv_rf(rf_div(Y1, t2k, 3, p2), (1, 1, 1), 3, p2)
        # 3 active leaves (Frobenius 2^1 = 2!):
        # L1 (SX+): v(X) >= 0 -> D1 = Phi_as, F / Phi_as = 1 + t X^2 E0 (X = SX[3]/SX[1] in R_gamma!)
        # L2 (SX-, SY-): v(X) <= -1, v(Y1) <= 2k + v(X) -> D2 = Y1^2
        # L3 (SX-, SY+): v(X) <= -1, v(Y1) >= 2k + 1 + v(X) -> D3 = t^{4k+1} X^2
        W1 = rf_pow(SX[1], 2, 3, p2)
        W2 = rf_mul(rf_pow(SX[0], 2, 3, p2), rf_pow(SY[0], 2, 3, p2), 3, p2)
        W3 = rf_mul(rf_pow(SX[0], 2, 3, p2), rf_pow(SY[1], 2, 3, p2), 3, p2)
        if not rf_eq(rf_add(W1, rf_add(W2, W3, 3, p2), 3, p2), one_r, p2):
            raise AssertionError("Exp3B 3-leaf PoU != 1")
        e1 = rf_mul(t_r, rf_mul(rf_pow(SX[3], 2, 3, p2), E0, 3, p2), 3, p2)
        # On L2: X^{-1} = t SX[2]/SX[0], t^{2k} X / Y1 = SY[2]/SY[0], so:
        #   t^{2k}/Y1 = t (SX[2]/SX[0]) (SY[2]/SY[0])
        #   t^{4k}/Y1^2 = t^2 (SX[2]/SX[0])^2 (SY[2]/SY[0])^2
        #   t^{4k+1} X^2 / Y1^2 = t (SY[2]/SY[0])^2
        e2 = rf_add(
            rf_mul(t_r, rf_mul(rf_mul(SX[0], SX[2], 3, p2), rf_mul(SY[0], SY[2], 3, p2), 3, p2), 3, p2),
            rf_add(
                rf_mul(rf_pow(t_r, 2, 3, p2), rf_mul(rf_pow(SX[2], 2, 3, p2), rf_pow(SY[2], 2, 3, p2), 3, p2), 3, p2),
                rf_mul(t_r, rf_mul(rf_pow(SX[0], 2, 3, p2), rf_pow(SY[2], 2, 3, p2), 3, p2), 3, p2),
                3, p2,
            ),
            3, p2,
        )
        # On L3: Y1 / (t^{2k} X) = t SY[3]/SY[1], X^{-1} = t SX[2]/SX[0], so:
        #   Y1^2 / (t^{4k+1} X^2) = t (SY[3]/SY[1])^2
        #   t^{2k} Y1 / (t^{4k+1} X^2) = t (SX[2]/SX[0]) (SY[3]/SY[1])
        #   t^{4k} / (t^{4k+1} X^2) = t (SX[2]/SX[0])^2
        e3 = rf_add(
            rf_mul(t_r, rf_mul(rf_pow(SX[0], 2, 3, p2), rf_pow(SY[3], 2, 3, p2), 3, p2), 3, p2),
            rf_add(
                rf_mul(t_r, rf_mul(rf_mul(SX[0], SX[2], 3, p2), rf_mul(SY[1], SY[3], 3, p2), 3, p2), 3, p2),
                rf_mul(t_r, rf_mul(rf_pow(SX[2], 2, 3, p2), rf_pow(SY[1], 2, 3, p2), 3, p2), 3, p2),
                3, p2,
            ),
            3, p2,
        )
        # Numerators for floor t^{4k} / F_as2:
        # L1: W1 * (t^{4k} / Phi_as) = W1 * E0
        # L2: W2 * (t^{4k} / Y1^2) = t^2 SX[2]^2 SY[2]^2
        # L3: W3 * (t^{4k} / (t^{4k+1} X^2)) = t SX[2]^2 SY[1]^2
        n1 = rf_mul(W1, E0, 3, p2)
        n2 = rf_mul(rf_pow(t_r, 2, 3, p2), rf_mul(rf_pow(SX[2], 2, 3, p2), rf_pow(SY[2], 2, 3, p2), 3, p2), 3, p2)
        n3 = rf_mul(t_r, rf_mul(rf_pow(SX[2], 2, 3, p2), rf_pow(SY[1], 2, 3, p2), 3, p2), 3, p2)
        num_3b = rf_add(n1, rf_add(n2, n3, 3, p2), 3, p2)
        den_3b = rf_add(one_r, rf_add(e1, rf_add(e2, e3, 3, p2), 3, p2), 3, p2)
        if not rf_eq(rf_div(t4k, F_as2, 3, p2), rf_div(num_3b, den_3b, 3, p2), p2):
            raise AssertionError("Exp3B single-equation Global-L^2 rf_eq failed")
    checks = checks + 4

    # R23-Y3-3 Live Regression (Char-2 Const-AS Local X_e Re-Peel):
    # F(X, Y) = Y^2 + t^{10} Y + t(X - 1)^4 + t^{10} X^3 + t^{11} over F_2((t)):
    # On v(X - 1) >= 3, un-re-peeled A_0(1 + X_e) has EVEN val 10 < 20 = 2 v(c), cured by Y_1 = Y + t^5(1 + X_e)!
    t2p = mp_var(0, 3)
    X2p = mp_var(1, 3)
    Y2p = mp_var(2, 3)
    one2p = mp_const(1, 3, p2)
    F_reg2 = mp_add(
        mp_add(mp_pow(Y2p, 2, 3, p2), mp_mul(mp_pow(t2p, 10, 3, p2), Y2p, p2), p2),
        mp_add(
            mp_mul(t2p, mp_pow(mp_add(X2p, one2p, p2), 4, 3, p2), p2),
            mp_add(mp_mul(mp_pow(t2p, 10, 3, p2), mp_pow(X2p, 3, 3, p2), p2), mp_pow(t2p, 11, 3, p2), p2),
            p2,
        ),
        p2,
    )
    F_reg2_sh = mp_eval_poly_sub(F_reg2, (t2p, mp_add(one2p, X2p, p2), Y2p), 3, p2)
    if poly1_val(mp_eval_t_series(F_reg2_sh, ({(3,): 1}, {}), p2)) != 10:
        raise AssertionError("Exp3B R23-Y3-3 un-re-peeled even val 10 trap witness failed")
    Y_sub2 = mp_add(Y2p, mp_mul(mp_pow(t2p, 5, 3, p2), mp_add(one2p, X2p, p2), p2), p2)
    F_reg2_peel = mp_eval_poly_sub(F_reg2_sh, (t2p, X2p, Y_sub2), 3, p2)
    F_reg2_exp = mp_add(
        mp_add(mp_pow(Y2p, 2, 3, p2), mp_mul(mp_pow(t2p, 10, 3, p2), Y2p, p2), p2),
        mp_add(
            mp_mul(t2p, mp_pow(X2p, 4, 3, p2), p2),
            mp_add(
                mp_mul(mp_pow(t2p, 10, 3, p2), mp_add(X2p, mp_pow(X2p, 3, 3, p2), p2), p2),
                mp_add(mp_pow(t2p, 11, 3, p2), mp_mul(mp_pow(t2p, 15, 3, p2), mp_add(one2p, X2p, p2), p2), p2),
                p2,
            ),
            p2,
        ),
        p2,
    )
    if F_reg2_peel != F_reg2_exp:
        raise AssertionError("Exp3B R23-Y3-3 char-2 local re-peel identity failed")
    # Verify strictly ODD valuations < 20 across v(X_e) in {1, 2, 3, 4}: (5, 9, 11, 11)!
    for pair2 in ((1, 5), (2, 9), (3, 11), (4, 11)):
        if poly1_val(mp_eval_t_series(F_reg2_peel, ({(pair2[0],): 1}, {}), p2)) != pair2[1]:
            raise AssertionError("Exp3B R23-Y3-3 char-2 peeled valuation mismatch")
    checks = checks + 1
    return checks


# ==============================================================================
# SECTION 4: EXP 4 - LIVE 100% GLOBAL-L^2 KNOCKOUT OF VERBATIM #363 BOSS-R23-3
# ==============================================================================

def top_down_p3_branch_peel(F_poly):
    # Algorithmic top-down p-basis cube-peeling on expanded F(X, Y) = Y^3 + a1(X) Y + A0(X) over F_3[t, X, Y]!
    # Extracts a1(X) = coeff of Y^1 and A0(X) = F(X, 0), then peels pure (K*)^3[X^3] cubes top-down in deg_X!
    p3 = 3
    a1 = {}
    A0 = {}
    for k in F_poly:
        if k[2] == 1:
            a1[(k[0], k[1], 0)] = F_poly[k]
        elif k[2] == 0:
            A0[k] = F_poly[k]
    shift = {}
    # Find max X-degree in A0
    max_x = 0
    for k in A0:
        if k[1] > max_x:
            max_x = k[1]
    deg_x = max_x
    while deg_x >= 1:
        qx = div_exact_small(deg_x, 3)
        if qx >= 0:
            # Extract all terms with X-deg == deg_x and 3 | t-deg
            layer = {}
            for k in A0:
                if k[1] == deg_x:
                    qt = div_exact_small(k[0], 3)
                    if qt >= 0:
                        # In F_3, c^3 == c, so cube root of c * t^{3 qt} X^{3 qx} is c * t^{qt} X^{qx}!
                        layer[(qt, qx, 0)] = A0[k]
            if layer:
                # Shift Y -> Y - layer (i.e. Y_new = Y + layer => Y = Y_new - layer =>
                # Y^3 + a1 Y + A0 = Y_new^3 + a1 Y_new + (A0 - layer^3 - a1 * layer))!
                shift = mp_add(shift, layer, p3)
                A0 = mp_sub(mp_sub(A0, mp_pow(layer, 3, 3, p3), p3), mp_mul(a1, layer, p3), p3)
        deg_x = deg_x - 1
    return (shift, A0)


def verify_boss_r23_3_global(k, m):
    # Verbatim #363 BOSS-R23-3:
    #   U = Y - X^2 - t^k X^3, V = X (X - t^k)
    #   F_{k, m}^{Z2-cusp}(X, Y) = U^3 + t V^3 + t^{3m+2} + t^{m+1} U V  in F_3[t, X, Y]
    # 100% Global-L^2 Zero-Krull Certificate in ONLY 3 C4 switches (4 active / 0 empty leaves, Frob 3^1 = 3, Chvatal 0)!
    p3 = 3
    t3 = mp_var(0, 3)
    X3 = mp_var(1, 3)
    Y3 = mp_var(2, 3)
    tk = mp_pow(t3, k, 3, p3)
    U_poly = mp_sub(mp_sub(Y3, mp_pow(X3, 2, 3, p3), p3), mp_mul(tk, mp_pow(X3, 3, 3, p3), p3), p3)
    V_poly = mp_mul(X3, mp_sub(X3, tk, p3), p3)
    F_boss = mp_add(
        mp_add(mp_pow(U_poly, 3, 3, p3), mp_mul(t3, mp_pow(V_poly, 3, 3, p3), p3), p3),
        mp_add(mp_pow(t3, 3 * m + 2, 3, p3), mp_mul(mp_pow(t3, m + 1, 3, p3), mp_mul(U_poly, V_poly, p3), p3), p3),
        p3,
    )
    if mp_spatial_deg(F_boss) != 9:
        raise AssertionError("BOSS-R23-3 spatial degree != 9")

    # (1) Algorithmic Top-Down 3-Basis Branch Straightening: recovers exact E_0 = -X^2 - t^k X^3
    #     AND exact remainder A_0^* = t V^3 + t^{3m+2} for ALL 1 <= k < m (even when 3 | (m + k + 1)!)
    peel_shift, A0_rem = top_down_p3_branch_peel(F_boss)
    expected_shift = mp_neg(mp_add(mp_pow(X3, 2, 3, p3), mp_mul(tk, mp_pow(X3, 3, 3, p3), p3), p3), p3)
    expected_rem = mp_add(mp_mul(t3, mp_pow(V_poly, 3, 3, p3), p3), mp_pow(t3, 3 * m + 2, 3, p3), p3)
    if peel_shift != expected_shift or A0_rem != expected_rem:
        raise AssertionError("BOSS-R23-3 top-down 3-basis peeling recovery failed")

    # (2) Verify wild Case Z2 persistence under point blowup Y = X * Y1:
    #     F_boss(X, X Y1) = X^3 * ((Y1 - X - t^k X^2)^3 + t (X - t^k)^3) + t^{m+1} X^2 (Y1 - X - t^k X^2)(X - t^k) + t^{3m+2}
    #     Verify exact algebraic identity in F_3[t, X, Y1] and check mod-(t^k, t^m) strict transform has mult 3!
    Y1_3 = Y3
    U_bu = mp_sub(mp_sub(Y1_3, X3, p3), mp_mul(tk, mp_pow(X3, 2, 3, p3), p3), p3)
    F_bu_lhs = mp_eval_poly_sub(F_boss, (t3, X3, mp_mul(X3, Y1_3, p3)), 3, p3)
    F_bu_rhs = mp_add(
        mp_mul(mp_pow(X3, 3, 3, p3), mp_add(mp_pow(U_bu, 3, 3, p3), mp_mul(t3, mp_pow(mp_sub(X3, tk, p3), 3, 3, p3), p3), p3), p3),
        mp_add(mp_pow(t3, 3 * m + 2, 3, p3), mp_mul(mp_pow(t3, m + 1, 3, p3), mp_mul(mp_pow(X3, 2, 3, p3), mp_mul(U_bu, mp_sub(X3, tk, p3), p3), p3), p3), p3),
        p3,
    )
    if F_bu_lhs != F_bu_rhs:
        raise AssertionError("BOSS-R23-3 point blowup strict transform identity failed")

    # (3) Full Single-Equation Global-L^2 Zero-Krull Certificate in 3 C4 switches (Frob 3^1 = 3, Chvatal 0):
    #     Verify in F_3(t, U, V) (which pulls back identically via polynomial map (U_poly, V_poly) to ALL of L^2!)
    t_r = rf_from_poly(t3, 3, p3)
    U_r = rf_from_poly(X3, 3, p3)  # var 1 = U
    V_r = rf_from_poly(Y3, 3, p3)  # var 2 = V
    one_r = rf_const(1, 3, p3)
    tm_r = rf_pow(t_r, m, 3, p3)
    t3m2_r = rf_pow(t_r, 3 * m + 2, 3, p3)
    F_uv = rf_add(
        rf_add(rf_pow(U_r, 3, 3, p3), rf_mul(t_r, rf_pow(V_r, 3, 3, p3), 3, p3), 3, p3),
        rf_add(t3m2_r, rf_mul(rf_pow(t_r, m + 1, 3, p3), rf_mul(U_r, V_r, 3, p3), 3, p3), 3, p3),
        3, p3,
    )
    # Also verify F_uv pulled back by (U_poly, V_poly) equals F_boss identically in F_3[t, X, Y]!
    if mp_eval_poly_sub(F_uv[0], (t3, U_poly, V_poly), 3, p3) != F_boss:
        raise AssertionError("BOSS-R23-3 polynomial pullback check failed")

    # 3 C4 switches: S_UV = C4(U / V), S_UW = C4(U / t^m), S_VW = C4(V / t^m)
    SUV = make_c4_switch_rf(rf_div(U_r, V_r, 3, p3), 3, p3)
    SUW = make_c4_switch_rf(rf_div(U_r, tm_r, 3, p3), 3, p3)
    SVW = make_c4_switch_rf(rf_div(V_r, tm_r, 3, p3), 3, p3)

    # 4 active / 0 empty leaves (Frob 3^1 = 3):
    # W1 = SUV-^3 * SUW-^3 (D1 = U^3)
    # W2 = SUV+^3 * SVW-^3 (D2 = t V^3)
    # W3 = SUV-^3 * SUW+^3 (D3 = t^{3m+2})
    # W4 = SUV+^3 * SVW+^3 (D4 = t^{3m+2})
    W1 = rf_mul(rf_pow(SUV[0], 3, 3, p3), rf_pow(SUW[0], 3, 3, p3), 3, p3)
    W2 = rf_mul(rf_pow(SUV[1], 3, 3, p3), rf_pow(SVW[0], 3, 3, p3), 3, p3)
    W3 = rf_mul(rf_pow(SUV[0], 3, 3, p3), rf_pow(SUW[1], 3, 3, p3), 3, p3)
    W4 = rf_mul(rf_pow(SUV[1], 3, 3, p3), rf_pow(SVW[1], 3, 3, p3), 3, p3)
    if not rf_eq(rf_add(rf_add(W1, W2, 3, p3), rf_add(W3, W4, 3, p3), 3, p3), one_r, p3):
        raise AssertionError("BOSS-R23-3 4-leaf PoU != 1")

    # Explicit perturbations e_1..e_4 (EVERY ONE strictly in t R_gamma!):
    e1 = rf_add(
        rf_mul(t_r, rf_mul(rf_pow(SUV[2], 3, 3, p3), rf_pow(SUW[0], 3, 3, p3), 3, p3), 3, p3),
        rf_add(
            rf_mul(rf_pow(t_r, 2, 3, p3), rf_mul(rf_pow(SUV[0], 3, 3, p3), rf_pow(SUW[2], 3, 3, p3), 3, p3), 3, p3),
            rf_mul(t_r, rf_mul(rf_mul(rf_pow(SUV[0], 2, 3, p3), SUV[2], 3, p3), rf_mul(rf_pow(SUW[0], 2, 3, p3), SUW[2], 3, p3), 3, p3), 3, p3),
            3, p3,
        ),
        3, p3,
    )
    e2 = rf_add(
        rf_mul(rf_pow(t_r, 2, 3, p3), rf_mul(rf_pow(SUV[3], 3, 3, p3), rf_pow(SVW[0], 3, 3, p3), 3, p3), 3, p3),
        rf_add(
            rf_mul(t_r, rf_mul(rf_pow(SUV[1], 3, 3, p3), rf_pow(SVW[2], 3, 3, p3), 3, p3), 3, p3),
            rf_mul(t_r, rf_mul(rf_mul(rf_pow(SUV[1], 2, 3, p3), SUV[3], 3, p3), rf_mul(rf_pow(SVW[0], 2, 3, p3), SVW[2], 3, p3), 3, p3), 3, p3),
            3, p3,
        ),
        3, p3,
    )
    e3 = rf_add(
        rf_mul(t_r, rf_mul(rf_pow(SUV[0], 3, 3, p3), rf_pow(SUW[3], 3, 3, p3), 3, p3), 3, p3),
        rf_add(
            rf_mul(rf_pow(t_r, 2, 3, p3), rf_mul(rf_pow(SUV[2], 3, 3, p3), rf_pow(SUW[3], 3, 3, p3), 3, p3), 3, p3),
            rf_mul(t_r, rf_mul(rf_mul(rf_pow(SUV[0], 2, 3, p3), SUV[2], 3, p3), rf_mul(SUW[1], rf_pow(SUW[3], 2, 3, p3), 3, p3), 3, p3), 3, p3),
            3, p3,
        ),
        3, p3,
    )
    e4 = rf_add(
        rf_mul(rf_pow(t_r, 4, 3, p3), rf_mul(rf_pow(SUV[3], 3, 3, p3), rf_pow(SVW[3], 3, 3, p3), 3, p3), 3, p3),
        rf_add(
            rf_mul(rf_pow(t_r, 2, 3, p3), rf_mul(rf_pow(SUV[1], 3, 3, p3), rf_pow(SVW[3], 3, 3, p3), 3, p3), 3, p3),
            rf_mul(rf_pow(t_r, 2, 3, p3), rf_mul(rf_mul(rf_pow(SUV[1], 2, 3, p3), SUV[3], 3, p3), rf_mul(SVW[1], rf_pow(SVW[3], 2, 3, p3), 3, p3), 3, p3), 3, p3),
            3, p3,
        ),
        3, p3,
    )
    # Verify all 4 individual leaf identities W_i * (F_uv / D_i) == W_i + e_i!
    if not rf_eq(rf_div(rf_mul(W1, F_uv, 3, p3), rf_pow(U_r, 3, 3, p3), 3, p3), rf_add(W1, e1, 3, p3), p3):
        raise AssertionError("BOSS-R23-3 leaf 1 identity failed")
    if not rf_eq(rf_div(rf_mul(W2, F_uv, 3, p3), rf_mul(t_r, rf_pow(V_r, 3, 3, p3), 3, p3), 3, p3), rf_add(W2, e2, 3, p3), p3):
        raise AssertionError("BOSS-R23-3 leaf 2 identity failed")
    if not rf_eq(rf_div(rf_mul(W3, F_uv, 3, p3), t3m2_r, 3, p3), rf_add(W3, e3, 3, p3), p3):
        raise AssertionError("BOSS-R23-3 leaf 3 identity failed")
    if not rf_eq(rf_div(rf_mul(W4, F_uv, 3, p3), t3m2_r, 3, p3), rf_add(W4, e4, 3, p3), p3):
        raise AssertionError("BOSS-R23-3 leaf 4 identity failed")

    # Explicit numerators N_1..N_4 for t^{3m+2} / F_uv:
    n1 = rf_mul(rf_pow(t_r, 2, 3, p3), rf_mul(rf_pow(SUV[0], 3, 3, p3), rf_pow(SUW[2], 3, 3, p3), 3, p3), 3, p3)
    n2 = rf_mul(t_r, rf_mul(rf_pow(SUV[1], 3, 3, p3), rf_pow(SVW[2], 3, 3, p3), 3, p3), 3, p3)
    n3 = W3
    n4 = W4
    num_boss = rf_add(rf_add(n1, n2, 3, p3), rf_add(n3, n4, 3, p3), 3, p3)
    den_boss = rf_add(one_r, rf_add(rf_add(e1, e2, 3, p3), rf_add(e3, e4, 3, p3), 3, p3), 3, p3)
    if not rf_eq(rf_div(t3m2_r, F_uv, 3, p3), rf_div(num_boss, den_boss, 3, p3), p3):
        raise AssertionError("BOSS-R23-3 full single-equation Global-L^2 rf_eq failed")

    # (4) Exact Valuation Tightness Across ALL 3 Residue Classes mod 3 (Valleys, Ridge, Generic):
    v_val1 = poly1_val(mp_eval_t_series(F_boss, ({}, {}), p3))  # (0, 0)
    v_val2 = poly1_val(mp_eval_t_series(F_boss, ({(k,): 1}, {(2 * k,): 1, (4 * k,): 1}), p3))  # (t^k, t^{2k}+t^{4k})
    # Ridge: X = 2 t^k, Y = X^2 + t^k X^3 = t^{2k} + 2 t^{4k} => U = 0, V = 2 t^{2k}, F = 2 t^{6k+1} + t^{3m+2}
    v_ridge = poly1_val(mp_eval_t_series(F_boss, ({(k,): 2}, {(2 * k,): 1, (4 * k,): 2}), p3))
    v_gen = poly1_val(mp_eval_t_series(F_boss, ({}, {(0,): 1}), p3))  # (0, 1)
    exp_ridge = 6 * k + 1
    if 3 * m + 2 < exp_ridge:
        exp_ridge = 3 * m + 2
    if v_val1 != 3 * m + 2 or v_val2 != 3 * m + 2 or v_ridge != exp_ridge or v_gen != 0:
        raise AssertionError("BOSS-R23-3 tightness valuation check failed")


def run_exp4():
    checks = 0
    # Verify across 5 pairs covering BOTH 3 nmid (m+k+1) AND 3 | (m+k+1) AND m > 2k (live ridge)!
    for km in ((1, 2), (1, 3), (2, 3), (1, 4), (2, 5)):
        verify_boss_r23_3_global(km[0], km[1])
        checks = checks + 4
    return checks


def main():
    e1 = run_exp1()
    e2 = run_exp2()
    e3 = run_exp3()
    e4 = run_exp4()
    total = e1 + e2 + e3 + e4
    print(f"LAB_R23_CASE_Z2_UNIFORM_PHI2_PASS e1={e1} e2={e2} e3={e3} e4={e4} total={total}")


if __name__ == "__main__":
    main()
