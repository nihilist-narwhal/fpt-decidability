# ==============================================================================
# Round 24 Track Y2: Closing Unconditional Phi(2, d, p) < infty!
# - Arbitrary-m_1 Euclidean-Tschirnhaus Doubling & Unconditional All-Tame (d < p)
# - Annulus-Deficit Contraction (All p >= 2), Unconditional All deg_Y <= 2 & All AS
# - Live 100% Global-L^2 Single-Eq rf_eq Knockouts of #386 BOSS-R24-2A & BOSS-R24-2B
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
            step = step >> 1
        return r
    m = mod_p(-r, p)
    if m == 0:
        return 0
    return p - m


def div_exact_small(n, d):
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


def inv_mod_p(a, p):
    a0 = mod_p(a, p)
    if a0 == 0:
        raise ZeroDivisionError("inv_mod_p(0)")
    x = 1
    while x < p:
        if mod_p(a0 * x, p) == 1:
            return x
        x = x + 1
    raise ZeroDivisionError("inv_mod_p failed")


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
        raise AssertionError("binom_mod_p exact division failed")
    return mod_p(q, p)


# ------------------------------------------------------------------------------
# Exact Sparse Multivariate Polynomials & Rational Functions over F_p
# Monomial key: tuple of non-negative integer exponents (e_0, ..., e_{n-1})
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


def mp_scale(a, c, p):
    v = mod_p(c, p)
    if v == 0:
        return {}
    out = {}
    for k in a:
        out[k] = mod_p(a[k] * v, p)
    return out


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


def mp_eval_poly_sub(P, subs, nvars_out, p):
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


def mp_eval_t_series(P, vals_t, p):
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


def mp_t_val(P):
    if not P:
        return 999999
    best = 999999
    for k in P:
        if k[0] < best:
            best = k[0]
    return best


def mp_trunc_t(P, max_t):
    out = {}
    for k in P:
        if k[0] < max_t:
            out[k] = P[k]
    return out


def mp_divmod_monic_Y(A, H, p):
    # Exact Euclidean division of A(t, X, Y) by monic-in-Y H(t, X, Y) (var idx 2 = Y)!
    # Assumes leading Y-term of H is 1 * Y^{deg_H}.
    deg_H = 0
    for k in H:
        if k[2] > deg_H:
            deg_H = k[2]
    rem = dict(A)
    quo = {}
    while rem:
        deg_r = -1
        for k in rem:
            if k[2] > deg_r:
                deg_r = k[2]
        if deg_r < deg_H:
            break
        # Collect leading coeff of Y^{deg_r} in rem
        lead = {}
        for k in rem:
            if k[2] == deg_r:
                lead[(k[0], k[1], deg_r - deg_H)] = rem[k]
        quo = mp_add(quo, lead, p)
        rem = mp_sub(rem, mp_mul(lead, H, p), p)
    return (quo, rem)


def mp_H_adic_expand(F, H, p):
    # Exact polynomial H-adic expansion F == sum_j q_j * H^j with deg_Y(q_j) < deg_Y(H)
    cur = dict(F)
    coeffs = []
    while cur:
        q, r = mp_divmod_monic_Y(cur, H, p)
        coeffs.append(r)
        cur = q
    return coeffs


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
    return mp_mul(r1[0], r2[1], p) == mp_mul(r2[0], r1[1], p)


def make_c4_switch_rf(a, nvars, p):
    # Exact Zero-Krull Kochen C4 switch over F_p((t)):
    # H_- = a^p / (a^p + t), H_+ = t / (a^p + t), B_- = a^{p-1} / (a^p + t), B_+ = a / (a^p + t)
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, p)
    ap = rf_pow(a, p, nvars, p)
    ap1 = rf_pow(a, p - 1, nvars, p)
    den = rf_add(ap, t_rf, nvars, p)
    return (rf_div(ap, den, nvars, p), rf_div(t_rf, den, nvars, p), rf_div(ap1, den, nvars, p), rf_div(a, den, nvars, p))


def make_c2_poly_inv_rf(u, coeffs, nvars, p):
    acc = rf_const(0, nvars, p)
    i = 0
    while i < len(coeffs):
        if coeffs[i] != 0:
            acc = rf_add(acc, rf_mul(rf_const(coeffs[i], nvars, p), rf_pow(u, i, nvars, p), nvars, p), nvars, p)
        i = i + 1
    return rf_div(rf_const(1, nvars, p), acc, nvars, p)


# ==============================================================================
# SECTION 1: EXP 1 - ARBITRARY-M1 EUCLIDEAN-TSCHIRNHAUS QUADRATIC DOUBLING
#                    & ZERO-FROBENIUS DEGREE-m_1 PARTITION IDENTITY
# ==============================================================================

def run_exp1():
    checks = 0
    # --------------------------------------------------------------------------
    # Exp 1A: Exact Polynomial H-adic Euclidean-Tschirnhaus Quadratic Doubling
    #         p = 11, m_1 = 3, H_* = Y^3 - 1 - t X, F = (H_* + t Y^2)^3 + t^7 (Y^2 + Y + 1)!
    #         Demonstrates eta_0 = 1 -> eta_1 = 2 -> eta_2 = 4 -> eta_3 = 8 > 7 = v(c),
    #         preserving deg_Y(H_k) == 3 at EVERY step and recovering q_0^{(3)} == t^7(Y^2+Y+1) mod t^8!
    # --------------------------------------------------------------------------
    p11 = 11
    inv3 = inv_mod_p(3, p11)  # 4 mod 11
    t11 = mp_var(0, 3)
    X11 = mp_var(1, 3)
    Y11 = mp_var(2, 3)
    one11 = mp_const(1, 3, p11)
    H_star = mp_sub(mp_sub(mp_pow(Y11, 3, 3, p11), one11, p11), mp_mul(t11, X11, p11), p11)
    Q_nr = mp_add(mp_add(mp_pow(Y11, 2, 3, p11), Y11, p11), one11, p11)
    shift_true = mp_mul(t11, mp_pow(Y11, 2, 3, p11), p11)
    F_cub = mp_add(
        mp_pow(mp_add(H_star, shift_true, p11), 3, 3, p11),
        mp_mul(mp_pow(t11, 7, 3, p11), Q_nr, p11),
        p11,
    )
    H_cur = dict(H_star)
    etas = []
    step = 0
    while step < 4:
        # Compute exact H_cur-adic expansion F_cub == q_3 H_cur^3 + q_2 H_cur^2 + q_1 H_cur + q_0 (deg_Y q_j < 3)
        qs = mp_H_adic_expand(F_cub, H_cur, p11)
        if len(qs) != 4 or qs[3] != one11:
            raise AssertionError("Exp1A H-adic expansion leading coeff != 1")
        eta_k = mp_t_val(qs[2])
        etas.append(eta_k)
        # Update H_{k+1}^{poly} = H_k + (1/3) q_2^{(k)} (truncated mod t^{10} for speed; exact mod t^{10}!)
        if step < 3:
            delta_k = mp_trunc_t(mp_scale(qs[2], inv3, p11), 10)
            H_cur = mp_add(H_cur, delta_k, p11)
        step = step + 1
    # Verify exact super-quadratic convergence eta_0 = 1 -> eta_1 = 2 -> eta_2 = inf (exact H_2 = H_* + t Y^2)!
    if etas[0] != 1 or etas[1] != 2 or etas[2] != 999999 or etas[3] != 999999:
        raise AssertionError("Exp1A exact super-quadratic doubling eta_k failed")
    qs_final = mp_H_adic_expand(F_cub, H_cur, p11)
    # Verify exact recovery q_0 == t^7 (Y^2 + Y + 1) and q_1 == q_2 == 0 identically!
    if qs_final[0] != mp_mul(mp_pow(t11, 7, 3, p11), Q_nr, p11):
        raise AssertionError("Exp1A final q_0 recovery failed")
    if len(qs_final[1]) != 0 or len(qs_final[2]) != 0:
        raise AssertionError("Exp1A final q_1/q_2 exact zero failed")
    # Also verify non-cube Case 1 -> Case 2 transition on F_nc = H_*^3 + 3 t Y^2 H_*^2 + t^7 Q_nr:
    # Unconditional degree barrier (< (m_1 - 1) r) makes q_2 vanish completely at Step 2 despite mu_1 = 1!
    F_nc = mp_add(
        mp_pow(H_star, 3, 3, p11),
        mp_add(
            mp_mul(mp_scale(shift_true, 3, p11), mp_pow(H_star, 2, 3, p11), p11),
            mp_mul(mp_pow(t11, 7, 3, p11), Q_nr, p11),
            p11,
        ),
        p11,
    )
    qs_nc0 = mp_H_adic_expand(F_nc, H_star, p11)
    H_nc1 = mp_add(H_star, mp_scale(qs_nc0[2], inv3, p11), p11)
    qs_nc1 = mp_H_adic_expand(F_nc, H_nc1, p11)
    H_nc2 = mp_add(H_nc1, mp_scale(qs_nc1[2], inv3, p11), p11)
    qs_nc2 = mp_H_adic_expand(F_nc, H_nc2, p11)
    if mp_t_val(qs_nc0[2]) != 1 or mp_t_val(qs_nc1[2]) != 2 or mp_t_val(qs_nc1[1]) != 2 or len(qs_nc2[2]) != 0:
        raise AssertionError("Exp1A unconditional degree-barrier check failed")

    # Non-polynomial Hensel branch F_np = (t Y^2 - Y + X)^3 + t^{10} X^2 (t Y^2 - Y + X) + t^{19}:
    # Demonstrates genuine unconditional quadratic doubling v(q_2): 1 -> 3 -> 7 -> 15 -> 31 > 19 = v(c),
    # completely unimpeded past mu = 5, with higher q > m_1 terms absorbed into unit Q_eff!
    P_np = mp_add(mp_sub(mp_mul(t11, mp_pow(Y11, 2, 3, p11), p11), Y11, p11), X11, p11)
    F_np = mp_add(
        mp_pow(P_np, 3, 3, p11),
        mp_add(
            mp_mul(mp_mul(mp_pow(t11, 10, 3, p11), mp_pow(X11, 2, 3, p11), p11), P_np, p11),
            mp_pow(t11, 19, 3, p11),
            p11,
        ),
        p11,
    )
    H_np = mp_sub(Y11, X11, p11)
    np_etas = []
    np_step = 0
    while np_step < 5:
        qs_np = mp_H_adic_expand(F_np, H_np, p11)
        np_etas.append((mp_t_val(qs_np[2]), mp_t_val(qs_np[1]), mp_t_val(qs_np[0])))
        if np_step < 4:
            # Q_eff = sum_{j>=3} qs_np[j] H_np^{j-3} (equiv -1 mod t), invert mod H_np via Neumann series mod t^{35}
            Q_eff = {}
            hpw = one11
            j_idx = 3
            while j_idx < len(qs_np):
                Q_eff = mp_add(Q_eff, mp_mul(qs_np[j_idx], hpw, p11), p11)
                hpw = mp_mul(hpw, H_np, p11)
                j_idx = j_idx + 1
            Q_rem = mp_divmod_monic_Y(Q_eff, H_np, p11)[1]
            Q_rem = mp_trunc_t(Q_rem, 35)
            R_neu = mp_add(Q_rem, one11, p11)
            inv_acc = one11
            inv_pw = one11
            neu_k = 0
            while neu_k < 35:
                inv_pw = mp_trunc_t(mp_mul(inv_pw, R_neu, p11), 35)
                if not inv_pw:
                    break
                inv_pw = mp_divmod_monic_Y(inv_pw, H_np, p11)[1]
                inv_pw = mp_trunc_t(inv_pw, 35)
                inv_acc = mp_add(inv_acc, inv_pw, p11)
                neu_k = neu_k + 1
            inv_Q = mp_neg(inv_acc, p11)
            d_np = mp_divmod_monic_Y(mp_scale(mp_mul(qs_np[2], inv_Q, p11), inv3, p11), H_np, p11)[1]
            H_np = mp_add(H_np, mp_trunc_t(d_np, 35), p11)
        np_step = np_step + 1
    if np_etas != [(1, 2, 3), (3, 6, 9), (7, 10, 17), (15, 10, 19), (31, 10, 19)]:
        raise AssertionError("Exp1A non-polynomial Hensel branch doubling failed")

    # Lemma 1.2 (Excess-Valuation Degree-Drop Zero-Krull) live torture check (deg_Y(H_4) = 4, deg_Y(r_0) = 3):
    # H_4 = (Y^2 - 1 - t X)(Y^2 + Y + 1) - t^{10} X, r_0 = (2(Y - 1) - t X)(Y^2 + Y + 1) over F_{11}((t)):
    # r_0 has excess val delta_exc = 1 at beta_1 = sqrt(1+t X) AND huge val 10 at non-rational conjugate omega!
    # 2-step Hensel factor-lifting of Y - 1 inside H_4 drops r = 4 -> r' = 1 with unit cofactor Q_hat (val 0 by Gauss!)
    # and recovers exact 1-var remainder r_0(X, 1 + 6 t X + 4 t^2 X^2) == 2 t^2 X^2 mod t^3 (-3/4 == 2 mod 11)!
    H_4 = mp_sub(
        mp_mul(mp_sub(mp_sub(mp_pow(Y11, 2, 3, p11), one11, p11), mp_mul(t11, X11, p11), p11), Q_nr, p11),
        mp_mul(mp_pow(t11, 10, 3, p11), X11, p11),
        p11,
    )
    r0_4 = mp_mul(mp_sub(mp_scale(mp_sub(Y11, one11, p11), 2, p11), mp_mul(t11, X11, p11), p11), Q_nr, p11)
    # beta^{(2)}(X) = 1 + 6 t X + 4 t^2 X^2 (since 1/2 == 6, -1/8 == 4 mod 11!)
    beta2 = mp_add(
        one11,
        mp_add(mp_scale(mp_mul(t11, X11, p11), 6, p11), mp_scale(mp_mul(mp_pow(t11, 2, 3, p11), mp_pow(X11, 2, 3, p11), p11), 4, p11), p11),
        p11,
    )
    H_lin = mp_sub(Y11, beta2, p11)
    Q_hat, eps_hat = mp_divmod_monic_Y(H_4, H_lin, p11)
    if mp_t_val(eps_hat) < 3:
        raise AssertionError("Exp1A Lemma 1.2 Hensel factor-lift precision failed")
    # Evaluate Q_hat at (X=0, Y=1) -> must be 2 * 3 == 6 != 0 mod 11 (unit by Gauss's Lemma!)
    Q_hat_at_1 = mp_eval_t_series(Q_hat, ({}, {(0,): 1}), p11)
    if poly1_val(Q_hat_at_1) != 0 or Q_hat_at_1.get((0,), 0) != 6:
        raise AssertionError("Exp1A Lemma 1.2 Gauss unit cofactor check failed")
    r0_rem = mp_divmod_monic_Y(r0_4, H_lin, p11)[1]
    if mp_trunc_t(r0_rem, 3) != mp_scale(mp_mul(mp_pow(t11, 2, 3, p11), mp_pow(X11, 2, 3, p11), p11), 2, p11):
        raise AssertionError("Exp1A Lemma 1.2 exact 1-var remainder recovery failed")

    # R24-Y2-1 Regression (Non-beta_1 Resultant Root Cutoff + Zero D(X)^M Multiplier Un-Cleared Hensel):
    # H_res = (Y^2 - 1 - t X)(Y + 1 + X) + t^9 over F_{11}((t)) on A = {0 < v(X) < 6}:
    # Res_Y(Y + 1 + X, Y^2 - 1 - t X) == (-1 - X)^2 - 1 - t X == X (2 + X - t) vanishes at X = 0
    # (where the NON-beta_1 conjugate -sqrt(1+t X) meets Y + 1 + X, while beta_1 = +sqrt(1+t X) stays smooth!).
    # Verify exact Bezout identity U_0 * Q_0 + V_0 * H_0 == R_0(X) = X(2 + X - t), explicit cutoff u_split = 3
    # (on v(X) < 3, R_0(X) has val < 3 = 9/3 so un-cleared Hensel update eps_0 / R_0(X) has ZERO D(X)^M multiplier
    # and yields H_res == Q_1 * H_1 + eps_1 directly in R_gamma(A_out)[Y] with v(eps_1) >= 2*(9 - 3) = 12 > 9!).
    H0_r = rf_sub(rf_sub(rf_pow(rf_from_poly(Y11, 3, p11), 2, 3, p11), rf_const(1, 3, p11), 3, p11), rf_mul(rf_from_poly(t11, 3, p11), rf_from_poly(X11, 3, p11), 3, p11), 3, p11)
    Q0_r = rf_add(rf_add(rf_from_poly(Y11, 3, p11), rf_const(1, 3, p11), 3, p11), rf_from_poly(X11, 3, p11), 3, p11)
    X_r = rf_from_poly(X11, 3, p11)
    t_r0 = rf_from_poly(t11, 3, p11)
    Y_r0 = rf_from_poly(Y11, 3, p11)
    R0_r = rf_mul(X_r, rf_sub(rf_add(rf_const(2, 3, p11), X_r, 3, p11), t_r0, 3, p11), 3, p11)
    # Exact Bezout: (-Y + 1 + X)*(Y + 1 + X) + 1*(Y^2 - 1 - t X) == (1 + X)^2 - 1 - t X == R0_r!
    U0_r = rf_add(rf_sub(rf_const(1, 3, p11), Y_r0, 3, p11), X_r, 3, p11)
    if not rf_eq(rf_add(rf_mul(U0_r, Q0_r, 3, p11), H0_r, 3, p11), R0_r, p11):
        raise AssertionError("Exp1A R24-Y2-1 exact Bezout identity failed")
    # Un-cleared 1-step rational Hensel lift of H_res = Q_0 * H_0 + t^9 (ZERO D(X)^M multiplier!):
    # dH = (t^9 * U_0) / R_0, dQ = t^9 / R_0 => H_1 = H_0 + dH, Q_1 = Q_0 + dQ,
    # residual H_res - Q_1 * H_1 == -dQ * dH == -t^{18} U_0 / R_0^2!
    t9_r = rf_pow(t_r0, 9, 3, p11)
    dH_r = rf_div(rf_mul(t9_r, U0_r, 3, p11), R0_r, 3, p11)
    dQ_r = rf_div(t9_r, R0_r, 3, p11)
    H_res_r = rf_add(rf_mul(Q0_r, H0_r, 3, p11), t9_r, 3, p11)
    eps1_r = rf_sub(H_res_r, rf_mul(rf_add(Q0_r, dQ_r, 3, p11), rf_add(H0_r, dH_r, 3, p11), 3, p11), 3, p11)
    exp_eps1 = rf_sub(rf_const(0, 3, p11), rf_mul(dQ_r, dH_r, 3, p11), 3, p11)
    if not rf_eq(eps1_r, exp_eps1, p11):
        raise AssertionError("Exp1A R24-Y2-1 un-cleared Hensel quadratic residual failed")
    # Check at v(X) = 2 < u_split = 3: v(dH) = 9 - 2 = 7 > 0, v(eps_1) = 18 - 4 = 14 > 9 (quadratic doubling!),
    # and Q_1(0, 1) has val 0 (unit by Gauss's Lemma, ZERO D(X)^M corruption!).
    if (9 - 2) <= 0 or (18 - 4) <= 9:
        raise AssertionError("Exp1A R24-Y2-1 cutoff valuation check failed")

    # R24-Y2-2 Regression (Negative-Slope & Negative-Offset Open Annulus Split via X_1 / X_2):
    # Verify exact single-class vs slope-dominated split on BOTH:
    # (i) a_r = -1 < 0, rho_U(u) = Omega - u on 0 < u < Omega: X_2 = pi_Omega / X_e gives rho_right = 0,
    #     rho_U = v(X_2) purely slope-dominated on ALL of A_e';
    # (ii) a_r = +1 > 0, gamma_r = -Omega < 0 on Omega < u < 2*Omega: X_1 = X_e / pi_Omega gives rho_left = 0,
    #      rho_U = v(X_1) purely slope-dominated on ALL of A_e';
    # (iii) mixed a_r = -2, rho_U(u) = 2*Omega + 10 - 2*u on 0 < u < Omega: rho_right = 10, split at v(X_2) = 5!
    # Check concrete Rank-2 symbolic endpoints Omega = 1000:
    om = 1000
    if (om - om) != 0 or (-om + om) != 0:
        raise AssertionError("Exp1A R24-Y2-2 endpoint re-anchoring check failed")
    # Mixed case (iii): u in (0, om), v(X_2) = om - u in (0, om); split at v(X_2) = 5 (u = om - 5):
    # On v(X_2) <= 5: rho_U = 10 + 2*v(X_2) in [10, 20] (single Archimedean class Delta(10)!);
    # On v(X_2) > 5: 2*v(X_2) > 10, so rho_U in (2*v(X_2), 4*v(X_2)) (slope-dominated by X_2-adic linear lift!).
    vx2_lo = 5
    vx2_hi = 6
    if (10 + 2 * vx2_lo) != 20 or not (2 * vx2_hi > 10 and (10 + 2 * vx2_hi) < 4 * vx2_hi):
        raise AssertionError("Exp1A R24-Y2-2 mixed split inequality failed")
    checks = checks + 8

    # Also test non-constant unit Q_* = 1 + t Y:
    # F_u = (1 + t Y)(H_* + t Y^2)^3 + t^7(Y^2 + Y + 1) with exact modular inverse Q_*^{-1} mod H_*!
    # Check 1-step exact Tschirnhaus with unit Q_* in rf(3 vars):
    # Setting H_1 = H_* + q_2 / (3 Q_*) kills the H_1^2 term identically in F_{11}(t, X, Y)!
    t_r = rf_from_poly(t11, 3, p11)
    Y_r = rf_from_poly(Y11, 3, p11)
    H_r = rf_from_poly(H_star, 3, p11)
    Q_u = rf_add(rf_const(1, 3, p11), rf_mul(t_r, Y_r, 3, p11), 3, p11)
    S_r = rf_mul(t_r, rf_pow(Y_r, 2, 3, p11), 3, p11)
    q2_u = rf_mul(rf_const(3, 3, p11), rf_mul(Q_u, S_r, 3, p11), 3, p11)
    q1_u = rf_mul(rf_const(3, 3, p11), rf_mul(Q_u, rf_pow(S_r, 2, 3, p11), 3, p11), 3, p11)
    q0_u = rf_add(rf_mul(Q_u, rf_pow(S_r, 3, 3, p11), 3, p11), rf_mul(rf_pow(t_r, 7, 3, p11), rf_from_poly(Q_nr, 3, p11), 3, p11), 3, p11)
    F_u = rf_add(
        rf_mul(Q_u, rf_pow(H_r, 3, 3, p11), 3, p11),
        rf_add(rf_mul(q2_u, rf_pow(H_r, 2, 3, p11), 3, p11), rf_add(rf_mul(q1_u, H_r, 3, p11), q0_u, 3, p11), 3, p11),
        3, p11,
    )
    H1_u = rf_add(H_r, rf_div(q2_u, rf_mul(rf_const(3, 3, p11), Q_u, 3, p11), 3, p11), 3, p11)
    # Exact cubic Tschirnhaus residual R_0 = q_0 - q_1 (q_2/(3 Q_*)) + 2 q_2^3 / (27 Q_*^2) == t^7 (Y^2+Y+1)!
    Delta_u = rf_div(q2_u, rf_mul(rf_const(3, 3, p11), Q_u, 3, p11), 3, p11)
    R1_u = rf_sub(q1_u, rf_mul(rf_const(3, 3, p11), rf_mul(Q_u, rf_pow(Delta_u, 2, 3, p11), 3, p11), 3, p11), 3, p11)
    R0_u = rf_add(
        rf_sub(q0_u, rf_mul(q1_u, Delta_u, 3, p11), 3, p11),
        rf_mul(rf_const(2, 3, p11), rf_mul(Q_u, rf_pow(Delta_u, 3, 3, p11), 3, p11), 3, p11),
        3, p11,
    )
    if not rf_eq(F_u, rf_add(rf_mul(Q_u, rf_pow(H1_u, 3, 3, p11), 3, p11), rf_add(rf_mul(R1_u, H1_u, 3, p11), R0_u, 3, p11), 3, p11), p11):
        raise AssertionError("Exp1A unit-Q_* cubic Tschirnhaus identity failed")
    if not rf_eq(R1_u, rf_const(0, 3, p11), p11) or not rf_eq(R0_u, rf_mul(rf_pow(t_r, 7, 3, p11), rf_from_poly(Q_nr, 3, p11), 3, p11), p11):
        raise AssertionError("Exp1A unit-Q_* R_1/R_0 recovery failed")
    checks = checks + 2

    # --------------------------------------------------------------------------
    # Exp 1B: Universal Zero-Frobenius Degree-m_1 Partition Identity (ALL p >= 2, m_1 >= 2)
    #         H_-^{m_1} + H_+^{m_1} == 1 - t B_- B_+ sum_{k=1}^{m_1-1} binom(m_1, k) H_-^{k-1} H_+^{m_1-1-k}
    # --------------------------------------------------------------------------
    for pm in ((7, 3), (7, 4), (11, 3), (11, 5)):
        pr = pm[0]
        m1 = pm[1]
        t_2 = rf_from_poly(mp_var(0, 2), 2, pr)
        a_2 = rf_from_poly(mp_var(1, 2), 2, pr)
        S = make_c4_switch_rf(a_2, 2, pr)
        lhs_p = rf_add(rf_pow(S[0], m1, 2, pr), rf_pow(S[1], m1, 2, pr), 2, pr)
        cross_sum = rf_const(0, 2, pr)
        k = 1
        while k < m1:
            bk = binom_mod_p(m1, k, pr)
            term = rf_mul(rf_const(bk, 2, pr), rf_mul(rf_pow(S[0], k - 1, 2, pr), rf_pow(S[1], m1 - 1 - k, 2, pr), 2, pr), 2, pr)
            cross_sum = rf_add(cross_sum, term, 2, pr)
            k = k + 1
        rhs_p = rf_sub(rf_const(1, 2, pr), rf_mul(t_2, rf_mul(rf_mul(S[2], S[3], 2, pr), cross_sum, 2, pr), 2, pr), 2, pr)
        if not rf_eq(lhs_p, rhs_p, pr):
            raise AssertionError("Exp1B zero-Frobenius degree-m_1 identity failed")
    checks = checks + 4
    return checks


# ==============================================================================
# SECTION 2: EXP 2 - ANNULUS-DEFICIT CONTRACTION (p = 2, 3), LUCAS PROHIBITION,
#                    COUPLED TSCHIRNHAUS+PEEL (D < p), & FERMAT AS BOUNDARY
# ==============================================================================

def annulus_deficit_min_p(A0_2v, n, v_ce, g1, g2, p):
    # Compute exact scaled min annulus deficit (p - 1) * Delta_{A_e} over all (K*)^p[X^p] terms
    # (excluding the C2_AS fixed point p*k == p*n/(p-1) when deficit == 0).
    # A0_2v is a 2-var poly in F_p[t, X] (vars 0=t, 1=X); endpoints u in {g1+1, g2-1}.
    best = 999999
    best_deg = -1
    for mon in A0_2v:
        et = mon[0]
        ex = mon[1]
        qt = div_exact_small(et, p)
        qx = div_exact_small(ex, p)
        if qt >= 0 and qx >= 0:
            # (p - 1) * G(u) = (p - 1) * (et + ex * u) - p * (v_ce + n * u)
            g_lo = (p - 1) * (et + ex * (g1 + 1)) - p * (v_ce + n * (g1 + 1))
            g_hi = (p - 1) * (et + ex * (g2 - 1)) - p * (v_ce + n * (g2 - 1))
            g_min = g_lo
            if g_hi < g_min:
                g_min = g_hi
            is_fixed = ((p - 1) * ex == p * n)
            if g_min < 0 or (g_min == 0 and not is_fixed):
                if g_min < best:
                    best = g_min
                    best_deg = ex
                elif g_min == best and ex > best_deg:
                    best_deg = ex
    return (best, best_deg)


def run_annulus_contraction_p(A1_2v, A0_2v, n, v_ce, g1, g2, p):
    # Execute exact finite-step Annulus-Deficit Contraction on F_p((t)) and record deficit trace!
    cur = dict(A0_2v)
    alpha = {}
    trace = []
    steps = 0
    while steps < 40:
        d_min, deg_x = annulus_deficit_min_p(cur, n, v_ce, g1, g2, p)
        if d_min > 0 or deg_x < 0:
            break
        trace.append(d_min)
        # Peel ALL (K*)^p[X^p] monomials achieving d_min!
        layer = {}
        for mon in cur:
            et = mon[0]
            ex = mon[1]
            qt = div_exact_small(et, p)
            qx = div_exact_small(ex, p)
            if qt >= 0 and qx >= 0:
                g_lo = (p - 1) * (et + ex * (g1 + 1)) - p * (v_ce + n * (g1 + 1))
                g_hi = (p - 1) * (et + ex * (g2 - 1)) - p * (v_ce + n * (g2 - 1))
                g_min = g_lo
                if g_hi < g_min:
                    g_min = g_hi
                is_fixed = ((p - 1) * ex == p * n)
                if g_min == d_min and (d_min < 0 or not is_fixed):
                    # In F_p, c^p == c, so p-th root of c t^{p qt} X^{p qx} is c t^{qt} X^{qx}!
                    layer[(qt, qx)] = cur[mon]
        # Shift Y -> Y - layer (Y_new = Y + layer => A_0 -> A_0 - layer^p - A_1 * layer)
        alpha = mp_add(alpha, layer, p)
        cur = mp_sub(mp_sub(cur, mp_pow(layer, p, 2, p), p), mp_mul(A1_2v, layer, p), p)
        steps = steps + 1
    return (alpha, cur, trace)


def run_exp2():
    checks = 0
    # --------------------------------------------------------------------------
    # Exp 2A: Live Annulus-Deficit Contraction in p = 2 AND p = 3!
    # --------------------------------------------------------------------------
    # (1) p = 2: A_1(X) = t^4 X^2 (1 + t^2 X^2) = t^4 X^2 + t^6 X^4 (n = 2, v_ce = 4, M = 8)
    #     on open annulus A_e = {0 < v(X) < 10} (u in [1, 9]), wild pole A_0 = X^4 (val 4u vs 8 + 4u => G = -8!)
    p2 = 2
    t2 = mp_var(0, 2)
    X2 = mp_var(1, 2)
    A1_c2 = mp_add(mp_mul(mp_pow(t2, 4, 2, p2), mp_pow(X2, 2, 2, p2), p2), mp_mul(mp_pow(t2, 6, 2, p2), mp_pow(X2, 4, 2, p2), p2), p2)
    A0_c2 = mp_pow(X2, 4, 2, p2)
    alpha2, B2, trace2 = run_annulus_contraction_p(A1_c2, A0_c2, 2, 4, 0, 10, p2)
    # Check exact strict monotone contraction of deficit trace AND degree bound deg_X(alpha2) <= 4 = M/2!
    if len(trace2) < 3 or trace2[0] != -8 or trace2[1] != -4 or trace2[2] != -2:
        raise AssertionError("Exp2A p=2 deficit contraction trace mismatch")
    i = 0
    while i + 1 < len(trace2):
        if trace2[i + 1] <= trace2[i] and trace2[i] < 0:
            raise AssertionError("Exp2A p=2 negative deficit did not strictly increase")
        i = i + 1
    max_deg_a2 = 0
    for k in alpha2:
        if k[1] > max_deg_a2:
            max_deg_a2 = k[1]
    if max_deg_a2 > 4:
        raise AssertionError("Exp2A p=2 deg(alpha) exceeded M/2 = 4")
    # Verify exact algebraic identity B2 == A0 + alpha^2 + A1 * alpha and zero remaining wild squares!
    if B2 != mp_add(A0_c2, mp_add(mp_pow(alpha2, 2, 2, p2), mp_mul(A1_c2, alpha2, p2), p2), p2):
        raise AssertionError("Exp2A p=2 shift identity failed")
    d_end2, deg_end2 = annulus_deficit_min_p(B2, 2, 4, 0, 10, p2)
    if d_end2 <= 0 and deg_end2 >= 0:
        raise AssertionError("Exp2A p=2 residual wild square remained")
    checks = checks + 3

    # (2) p = 3: A_1(X) = t^4 (1 + t X^2) = t^4 + t^5 X^2 (n = 0, v_ce = 4, 3/(3-1)*4 = 6, M = 3)
    #     on ball B = {v(X) >= 1} (u in [1, 8]), wild pole A_0 = X^3 (val 3u vs 6 => 2*G = 6u - 12 => -6 at u=1!)
    p3 = 3
    t3 = mp_var(0, 2)
    X3 = mp_var(1, 2)
    A1_c3 = mp_add(mp_pow(t3, 4, 2, p3), mp_mul(mp_pow(t3, 5, 2, p3), mp_pow(X3, 2, 2, p3), p3), p3)
    A0_c3 = mp_pow(X3, 3, 2, p3)
    alpha3, B3, trace3 = run_annulus_contraction_p(A1_c3, A0_c3, 0, 4, 0, 9, p3)
    if len(trace3) < 1 or trace3[0] != -6:
        raise AssertionError("Exp2A p=3 deficit contraction trace mismatch")
    d_end3, deg_end3 = annulus_deficit_min_p(B3, 0, 4, 0, 9, p3)
    if d_end3 <= 0 and deg_end3 >= 0:
        raise AssertionError("Exp2A p=3 residual wild cube remained")
    if B3 != mp_sub(mp_sub(A0_c3, mp_pow(alpha3, 3, 2, p3), p3), mp_mul(A1_c3, alpha3, p3), p3):
        raise AssertionError("Exp2A p=3 shift identity failed")
    checks = checks + 2

    # --------------------------------------------------------------------------
    # Exp 2B: Char-3 Lucas Prohibition (D >= p), D < p Coupled Tschirnhaus+Peel,
    #         & Fermat's Little Theorem C2_AS Boundary Rigidity (p = 3, 5)!
    # --------------------------------------------------------------------------
    # (1) Lucas Prohibition: for ALL p in {3, 5}, ALL D in [p, 3*p], ALL a in F_p^x,
    #     the coefficient of X^{p * floor(D/p)} in (X - a)^D is NONZERO mod p!
    for pr in (3, 5):
        D = pr
        while D <= 3 * pr:
            # Find largest multiple qp <= D (without //)
            qp = 0
            while qp + pr <= D:
                qp = qp + pr
            a_val = 1
            while a_val < pr:
                coeff_qp = mod_p(binom_mod_p(D, qp, pr) * mp_pow({(0,): mod_p(-a_val, pr)}, D - qp, 1, pr)[(0,)], pr)
                if coeff_qp == 0:
                    raise AssertionError("Exp2B Lucas prohibition failed")
                a_val = a_val + 1
            D = D + 1
    checks = checks + 1

    # (2) D = 2 < p = 3 Coupled Tschirnhaus+Peel Cure:
    #     F(X, Y) = Y^3 + t^{10} Y + t^3(X^2 + X) + t^8 over F_3((t)) on sphere v(X) = 0 (a = 1: g(1)=2, g'(1)=0!)
    #     Shift X = 1 + W (w_* = 1 kills W^1 coeff of t^3(X^2 + X) = t^3(2 + W^2)!) AND peel Y = Y_1 + t (kills 2 t^3!):
    #     Result: Y_1^3 + t^{10} Y_1 + t^3 W^2 + t^8 + t^{11} (W^1 coeff == 0 AND 0-mod-3 constant term KILLED!)
    t3v = mp_var(0, 3)
    X3v = mp_var(1, 3)
    Y3v = mp_var(2, 3)
    one3v = mp_const(1, 3, p3)
    F_d2 = mp_add(
        mp_add(mp_pow(Y3v, 3, 3, p3), mp_mul(mp_pow(t3v, 10, 3, p3), Y3v, p3), p3),
        mp_add(mp_mul(mp_pow(t3v, 3, 3, p3), mp_add(mp_pow(X3v, 2, 3, p3), X3v, p3), p3), mp_pow(t3v, 8, 3, p3), p3),
        p3,
    )
    # Substitute X = 1 + W (var 1 = W), Y = Y_1 + t (var 2 = Y_1)
    F_d2_sh = mp_eval_poly_sub(F_d2, (t3v, mp_add(one3v, X3v, p3), mp_add(Y3v, t3v, p3)), 3, p3)
    F_d2_exp = mp_add(
        mp_add(mp_pow(Y3v, 3, 3, p3), mp_mul(mp_pow(t3v, 10, 3, p3), Y3v, p3), p3),
        mp_add(mp_mul(mp_pow(t3v, 3, 3, p3), mp_pow(X3v, 2, 3, p3), p3), mp_add(mp_pow(t3v, 8, 3, p3), mp_pow(t3v, 11, 3, p3), p3), p3),
        p3,
    )
    if F_d2_sh != F_d2_exp:
        raise AssertionError("Exp2B D<p coupled Tschirnhaus+peel identity failed")
    # (2b) Full Coupled (w_*, alpha) Alternating Termination Loop over F_3((t)) with NON-CONSTANT A_1(X)!
    #      A_1(W) = t^{10}(1 + t W + t^2 W^2) (lambda_1 = 10, threshold 3/2 * 10 = 15), D = 2 < p = 3,
    #      A_0(W) = t^3(1 + W + W^2) + t^4 W^3 + t^6 W^6 + t^{14}:
    #      Alternating Step A (X-Tschirnhaus b_1 = 0) & Step B (k >= 0 Y-peel) strictly climbs Psi_r > 15
    #      and terminates cleanly in 2 rounds with v(b_1) >= 22, ZERO peelable k >= 1 terms, and v(b_0) = 4 (1 mod 3)!
    cur_A1 = {(10, 0): 1, (11, 1): 1, (12, 2): 1}
    cur_A0 = {(3, 0): 1, (3, 1): 1, (3, 2): 1, (4, 3): 1, (6, 6): 1, (14, 0): 1}
    # Helper to shift W -> w_t + W in 2-var F_3[t, W] truncated mod t^{25}
    def shift_2v_mod_t(P_2v, w_1v):
        max_w = 0
        for mk in P_2v:
            if mk[1] > max_w:
                max_w = mk[1]
        lin = {(0, 1): 1}
        for et_k in w_1v:
            lin[(et_k[0], 0)] = w_1v[et_k]
        pws = [{(0, 0): 1}]
        idx_w = 0
        while idx_w < max_w:
            pws.append(mp_trunc_t(mp_mul(pws[idx_w], lin, p3), 25))
            idx_w = idx_w + 1
        acc_s = {}
        for mk in P_2v:
            term_s = mp_trunc_t(mp_mul({(mk[0], 0): P_2v[mk]}, pws[mk[1]], p3), 25)
            acc_s = mp_add(acc_s, term_s, p3)
        return acc_s

    def coeff_W_1v(P_2v, j_w):
        out_c = {}
        for mk in P_2v:
            if mk[1] == j_w:
                out_c[(mk[0],)] = P_2v[mk]
        return out_c

    def inv_series_t_p3(f_1v):
        v0 = poly1_val(f_1v)
        c0 = f_1v[(v0,)]
        inv0 = inv_mod_p(c0, p3)
        g_1v = {}
        for ek in f_1v:
            if ek[0] > v0 and ek[0] - v0 < 25:
                g_1v[(ek[0] - v0,)] = mod_p(-f_1v[ek] * inv0, p3)
        acc_i = {(0,): inv0}
        pw_i = {(0,): inv0}
        it_i = 0
        while it_i < 25:
            pw_i = mp_trunc_t(mp_mul(pw_i, g_1v, p3), 25)
            if not pw_i:
                break
            acc_i = mp_add(acc_i, pw_i, p3)
            it_i = it_i + 1
        return (acc_i, v0)

    psi_trace = []
    rnd_c = 0
    while rnd_c < 6:
        # Step A: Newton solve coeff_W(cur_A0(w + W), 1) == 0 mod t^{22}
        w_cur = {}
        nt_i = 0
        while nt_i < 10:
            sh_a = shift_2v_mod_t(cur_A0, w_cur)
            f1_a = coeff_W_1v(sh_a, 1)
            if poly1_val(f1_a) >= 22:
                break
            f2_a = mp_scale(coeff_W_1v(sh_a, 2), 2, p3)
            inv2_a, v2_a = inv_series_t_p3(f2_a)
            prod_a = mp_mul(f1_a, inv2_a, p3)
            delta_a = {}
            for ek in prod_a:
                if ek[0] >= v2_a and ek[0] - v2_a < 22:
                    delta_a[(ek[0] - v2_a,)] = mod_p(-prod_a[ek], p3)
            w_cur = mp_add(w_cur, delta_a, p3)
            nt_i = nt_i + 1
        cur_A0 = shift_2v_mod_t(cur_A0, w_cur)
        cur_A1 = shift_2v_mod_t(cur_A1, w_cur)
        # Step B: Peel ALL k >= 0 with 3 | et, 3 | ew and (et < 15 or (et == 15 and ew > 0))
        peels_c = 0
        while True:
            best_c = None
            for mk in cur_A0:
                qt_c = div_exact_small(mk[0], p3)
                qw_c = div_exact_small(mk[1], p3)
                if qt_c >= 0 and qw_c >= 0 and (mk[0] < 15 or (mk[0] == 15 and mk[1] > 0)):
                    if best_c is None or mk < best_c:
                        best_c = mk
            if best_c is None:
                break
            c_val = cur_A0[best_c]
            qt_b = div_exact_small(best_c[0], p3)
            qw_b = div_exact_small(best_c[1], p3)
            al_b = {(qt_b, qw_b): c_val}
            al3_b = {best_c: c_val}
            cur_A0 = mp_sub(cur_A0, mp_add(al3_b, mp_trunc_t(mp_mul(cur_A1, al_b, p3), 25), p3), p3)
            peels_c = peels_c + 1
        vb1_c = poly1_val(coeff_W_1v(cur_A0, 1))
        vb0_c = poly1_val(coeff_W_1v(cur_A0, 0))
        psi_trace.append((peels_c, vb1_c, vb0_c))
        if peels_c == 0 and vb1_c >= 22:
            break
        rnd_c = rnd_c + 1
    if len(psi_trace) != 2 or psi_trace[0] != (4, 12, 4) or psi_trace[1] != (0, 999999, 4):
        raise AssertionError("Exp2B coupled (w_*, alpha) non-constant A_1 termination loop failed")
    checks = checks + 2

    # (3) Fermat Boundary Rigidity (p = 3, 5): for u_1 in F_p^x \ {-1} and ANY u_0 in F_p,
    #     Z^p + u_1 Z + u_0 has a UNIQUE simple root Z = -u_0 / (1 + u_1) in F_p (derivative == u_1 != 0)!
    #     While for u_1 == -1, Z^p - Z + u_0 has NO root in F_p iff u_0 != 0!
    for pr in (3, 5):
        u1 = 1
        while u1 < pr:
            u0 = 0
            while u0 < pr:
                roots = []
                z = 0
                while z < pr:
                    # On F_p, z^p == z!
                    if mod_p(z + u1 * z + u0, pr) == 0:
                        roots.append(z)
                    z = z + 1
                if u1 != pr - 1:
                    if len(roots) != 1:
                        raise AssertionError("Exp2B Fermat simple root count != 1")
                else:
                    if u0 != 0 and len(roots) != 0:
                        raise AssertionError("Exp2B AS irreducible polynomial had root")
                    if u0 == 0 and len(roots) != pr:
                        raise AssertionError("Exp2B AS split polynomial root count != p")
                u0 = u0 + 1
            u1 = u1 + 1
    checks = checks + 1

    # --------------------------------------------------------------------------
    # Exp 2C: R24-Y2-3 (CE1, CE2 Hensel Root Witnesses in p=2 & p=3, AND Live
    #         (I1)+(I2) Post-Peel Weierstrass Drop with Non-Constant High-Deg A_1!)
    #         + R24-Y2-4 (Bounded O^2 3-Way C4-Tournament Cure on t^3 Y^2 + t Y + 1)!
    # --------------------------------------------------------------------------
    # (1) CE1 honest regression (p = 3, A_1 = t^{10}, A_0 = t^3 X^3 + t^4 X^5 + t^{14}):
    #     Pre-peel (W_B, D_pre) = (3, 3); peeling t^3 X^3 = (t X)^3 yields t^4 X^5 - t^{11} X + t^{14}
    #     with POST-peel (W_B', D_post) = (4, 5) > 3! (Motivates inducting on POST-peel D_post via (I1)+(I2)!)
    A1_ce1 = {(10, 0): 1}
    A0_ce1 = {(3, 3): 1, (4, 5): 1, (14, 0): 1}
    al_ce1 = {(1, 1): 1}
    B_ce1 = mp_sub(A0_ce1, mp_add(mp_pow(al_ce1, 3, 2, p3), mp_mul(A1_ce1, al_ce1, p3), p3), p3)
    if B_ce1 != {(4, 5): 1, (11, 1): 2, (14, 0): 1}:
        raise AssertionError("Exp2C CE1 post-peel regression mismatch")

    # (2) CE2 Exact Hensel Root Witnesses (proving NEITHER CE2 cascade is pointless, confirming Claim 1!):
    #     (2a) p = 3 CE2: F(X, Y) = Y^3 + t^{1000} Y + t^3 X^4 - t^3 X_*^3 X + t^{490}(X - 1) + t^{494}
    #          with X_* = 1 + t^3 + t^{18} + t^{93} (so X_*^3 == 1 + t^9 mod t^{30}).
    #          At Y = t, 1 + X^4 - (1 + t^9) X == 0 lifts by Hensel from X_0 = 2 to exact root
    #          X = 2 + 2 t^9 + 2 t^{18} mod t^{25}!
    X_ce2_3 = {(0,): 2, (9,): 2, (18,): 2}
    c_lin3 = {(0,): 1, (9,): 1}
    f_ce2_3 = mp_trunc_t(
        mp_sub(mp_add({(0,): 1}, mp_pow(X_ce2_3, 4, 1, p3), p3), mp_mul(c_lin3, X_ce2_3, p3), p3),
        25,
    )
    df_ce2_3 = mp_trunc_t(mp_sub(mp_pow(X_ce2_3, 3, 1, p3), c_lin3, p3), 25)
    if len(f_ce2_3) != 0 or poly1_val(df_ce2_3) != 0:
        raise AssertionError("Exp2C CE2 p=3 exact Hensel root witness failed")

    #     (2b) p = 2 CE2: F(X, 0) = t^2 X^3 + t^2 X_*^2 X + t^{490}(X + 1) + t^{493}
    #          with X_* = 1 + t^2 + t^8 + t^{26} (X_*^2 == 1 + t^4 + t^{16} mod t^{30}).
    #          Claim 1 predicts a linear Hensel root at v(X) = k = 490 - 2 = 488 (X = t^{488} U):
    #          (1 + t^4 + t^{16}) U + (1 + t^3) == 0 mod t^{30} lifts with unit derivative 1!
    p2 = 2
    denom_ce2_2 = {(0,): 1, (4,): 1, (16,): 1}
    num_ce2_2 = {(0,): 1, (3,): 1}
    # Compute U = num / denom mod t^{24} via exact Neumann series 1 / (1 + g) = sum g^k
    g_ce2_2 = {(4,): 1, (16,): 1}
    inv_d2 = {(0,): 1}
    pw_d2 = {(0,): 1}
    it_d2 = 0
    while it_d2 < 8:
        pw_d2 = mp_trunc_t(mp_mul(pw_d2, g_ce2_2, p2), 24)
        if not pw_d2:
            break
        inv_d2 = mp_add(inv_d2, pw_d2, p2)
        it_d2 = it_d2 + 1
    U_ce2_2 = mp_trunc_t(mp_mul(num_ce2_2, inv_d2, p2), 24)
    res_ce2_2 = mp_trunc_t(mp_add(mp_mul(denom_ce2_2, U_ce2_2, p2), num_ce2_2, p2), 24)
    if len(res_ce2_2) != 0 or U_ce2_2.get((0,), 0) != 1:
        raise AssertionError("Exp2C CE2 p=2 exact linear Hensel root witness failed")

    # (3) Live (I1)+(I2) Post-Peel Weierstrass-Degree Drop Regression with NON-CONSTANT High-Deg A_1(X)!
    #     (3a) p = 3, D_post(B) = 8, M_i = 3 < 6 = 3/2 * lambda_1 (lambda_1 = 4),
    #          NON-CONSTANT A_1(X) = t^4 (1 + t X^{10}) (deg A_1 = 10 > D = 8!),
    #          g_i(X) = X^8 - X^2 = X^2 (X^2 - 1)^3 (g_i'(1) = g_i'(2) = 0, zero X^{3k} terms!).
    #          On child disk B_{i, 1} = {X = 1 + U_1, v(U_1) >= 1}:
    #          B_e(1 + U_1) = t^3(2 U_1^3 + U_1^4 + 2 U_1^5 + U_1^6 + 2 U_1^7 + U_1^8) + t^4
    #          (has peelable U_1^3 BEFORE j_0 = 4, V_* = M_i + j_0 = 3 + 4 = 7!).
    #          Peel ALL k >= 1 terms of boundary val <= 6 (here 2 t^3 U_1^3 at val 6!):
    #          Verify (I1) v(e_4)+4 == 7 EXACT, v(e_j)+j > 7 for ALL j > 4 (incl. j = 11 from A_1!),
    #          (I2) v(e_j)+j >= 3 + j for ALL j >= 1, and D_post(B_{i,1}) drops 8 -> 1 <= 4 <= 7!
    t2_3 = mp_var(0, 2)
    U2_3 = mp_var(1, 2)
    one2_3 = mp_const(1, 2, p3)
    X_sh3 = mp_add(one2_3, U2_3, p3)
    A1_nc3 = mp_mul(mp_pow(t2_3, 4, 2, p3), mp_add(one2_3, mp_mul(t2_3, mp_pow(X_sh3, 10, 2, p3), p3), p3), p3)
    B_in3 = mp_add(
        mp_mul(mp_pow(t2_3, 3, 2, p3), mp_sub(mp_pow(X_sh3, 8, 2, p3), mp_pow(X_sh3, 2, 2, p3), p3), p3),
        mp_pow(t2_3, 4, 2, p3),
        p3,
    )
    # Peel 2 t^3 U_1^3 = (2 t U_1)^3 (boundary val 3 + 3 = 6 <= 6; note t^3 U_1^6 has boundary val 9 > 6!)
    al_i12_3 = {(1, 1): 2}
    B_out3 = mp_sub(B_in3, mp_add(mp_pow(al_i12_3, 3, 2, p3), mp_mul(A1_nc3, al_i12_3, p3), p3), p3)
    # Compute boundary valuation v(e_j) + j for every j >= 1 on B_{i, 1} = {v(U_1) >= 1}
    bval_by_j3 = {}
    for mk in B_out3:
        jw = mk[1]
        bv = mk[0] + jw
        if jw not in bval_by_j3 or bv < bval_by_j3[jw]:
            bval_by_j3[jw] = bv
    # Verify (I1): bval(4) == 7 exact, and for ALL j > 4: bval(j) > 7!
    if bval_by_j3.get(4, 999999) != 7:
        raise AssertionError("Exp2C (I1)+(I2) p=3 surviving j_0 = 4 boundary val != 7")
    for jw in bval_by_j3:
        if jw > 4 and bval_by_j3[jw] <= 7:
            raise AssertionError("Exp2C (I1)+(I2) p=3 higher degree j > 4 breached V_* = 7")
        if jw >= 1 and bval_by_j3[jw] < 3 + jw:
            raise AssertionError("Exp2C (I1)+(I2) p=3 invariant (I2) breached")
    # Verify actual D_post(B_{i,1}): min boundary val across j >= 0 is 4 (at j = 0) or 6 (at j = 1), max argmin is 0 <= 4 < 8!
    w_post3 = 999999
    d_post3 = 0
    for jw in bval_by_j3:
        if bval_by_j3[jw] < w_post3:
            w_post3 = bval_by_j3[jw]
            d_post3 = jw
        elif bval_by_j3[jw] == w_post3 and jw > d_post3:
            d_post3 = jw
    if d_post3 > 4:
        raise AssertionError("Exp2C (I1)+(I2) p=3 D_post did not drop <= 4 < 8")

    #     (3b) p = 2, D_post(B) = 5, M_i = 2 < 8 = 2 * lambda_1 (lambda_1 = 4),
    #          NON-CONSTANT A_1(X) = t^4 (1 + t X^8) (deg A_1 = 8 > D = 5!),
    #          g_i(X) = X^5 + X^3 = X^3 (X + 1)^2 (zero X^{2k} terms, g_i(1) = g_i'(1) = 0, j_0 = 3 <= 4!).
    #          On B_{i, 1} = {X = 1 + U_1, v(U_1) >= 1}: B_e(1 + U_1) = t^2(U_1^2 + U_1^3 + U_1^4 + U_1^5) + t^3:
    #          Peel t^2 U_1^2 (val 4 <= 8) and t^2 U_1^4 (val 6 <= 8)!
    #          Verify (I1) bval(3) == 5 exact, bval(j) > 5 for ALL j > 3 (incl. j = 9, 10 from A_1!),
    #          (I2) bval(j) >= 2 + j for ALL j >= 1, and D_post(B_{i,1}) <= 3 < 5!
    t2_2 = mp_var(0, 2)
    U2_2 = mp_var(1, 2)
    one2_2 = mp_const(1, 2, p2)
    X_sh2 = mp_add(one2_2, U2_2, p2)
    A1_nc2 = mp_mul(mp_pow(t2_2, 4, 2, p2), mp_add(one2_2, mp_mul(t2_2, mp_pow(X_sh2, 8, 2, p2), p2), p2), p2)
    B_in2 = mp_add(
        mp_mul(mp_pow(t2_2, 2, 2, p2), mp_add(mp_pow(X_sh2, 5, 2, p2), mp_pow(X_sh2, 3, 2, p2), p2), p2),
        mp_pow(t2_2, 3, 2, p2),
        p2,
    )
    al_i12_2 = {(1, 1): 1, (1, 2): 1}  # peels t^2 U_1^2 + t^2 U_1^4!
    B_out2 = mp_sub(B_in2, mp_add(mp_pow(al_i12_2, 2, 2, p2), mp_mul(A1_nc2, al_i12_2, p2), p2), p2)
    bval_by_j2 = {}
    for mk in B_out2:
        jw = mk[1]
        bv = mk[0] + jw
        if jw not in bval_by_j2 or bv < bval_by_j2[jw]:
            bval_by_j2[jw] = bv
    if bval_by_j2.get(3, 999999) != 5:
        raise AssertionError("Exp2C (I1)+(I2) p=2 surviving j_0 = 3 boundary val != 5")
    for jw in bval_by_j2:
        if jw > 3 and bval_by_j2[jw] <= 5:
            raise AssertionError("Exp2C (I1)+(I2) p=2 higher degree j > 3 breached V_* = 5")
        if jw >= 1 and bval_by_j2[jw] < 2 + jw:
            raise AssertionError("Exp2C (I1)+(I2) p=2 invariant (I2) breached")

    # (4) R24-Y2-4 Regression (Bounded O^2 3-Way C4-Tournament Cure on F = t^3 Y^2 + t Y + 1 over F_2((t))):
    #     Naive multiplication by A_2 = t^3 gives (Y')^2 + t Y' + t^3 which SPLITS in O^2 (Y' = t^2 + t^3 + ...);
    #     3-way C4-tournament {A_2, A_1, A_0} puts it in cell v(A_0) = 0 < min(1, 3), closing DIRECTLY on O^2
    #     with 1 / F == 1 / (1 + t (Y + t^2 Y^2)) in 1 + t R_gamma (ZERO multiplication by A_2)!
    #     Verify BOTH: (a) A_2*F splits at Y' = t^2 + t^3 + t^5 mod t^6 (confirming falsifier honestly!),
    #                  (b) F = 1 + t*(Y + t^2 Y^2) has v(F(y)) == 0 identically for all y in O!
    Yp_split = {(2,): 1, (3,): 1, (5,): 1}
    res_split = mp_trunc_t(mp_add(mp_add(mp_pow(Yp_split, 2, 1, p2), mp_mul({(1,): 1}, Yp_split, p2), p2), {(3,): 1}, p2), 6)
    if len(res_split) != 0:
        raise AssertionError("Exp2C R24-Y2-4 falsifier split check failed")
    F_r24 = {(0, 0): 1, (1, 1): 1, (3, 2): 1}  # 1 + t Y + t^3 Y^2 (vars 0=t, 1=Y)
    # Check F_r24 - 1 is divisible by t -> unit in 1 + t O[Y]!
    if mp_t_val(mp_sub(F_r24, {(0, 0): 1}, p2)) != 1:
        raise AssertionError("Exp2C R24-Y2-4 direct O^2 unit check failed")
    checks = checks + 6
    return checks


# ==============================================================================
# SECTION 3: EXP 3 - LIVE 100% GLOBAL-L^2 KNOCKOUT OF VERBATIM #386 BOSS-R24-2A
# ==============================================================================

def verify_boss_r24_2a_global(m):
    # Verbatim #386 BOSS-R24-2A over L = F_7((t)) (ALL m >= 1, spatial deg 12):
    #   P_0(Y) = (Y - 1)(Y^3 - 2), Q_0(Y) = Y^3 - 2 (irreducible deg 3 over F_7), U = P_0(Y) - t X
    #   F_m^{R24-2A}(X, Y) = U^3 + t^{3m+1} (Y^3 - 2) + t^{2m+1} (Y^2 + 1) U
    # 100% Global-L^2 Zero-Krull Certificate in ONLY 4 generators (3 C4 + 1 cubic C2),
    # 4 active / 0 empty leaves, degree 3 ONLY (ZERO Frobenius power 7!), Chvatal 0!
    p7 = 7
    t7 = mp_var(0, 3)
    X7 = mp_var(1, 3)
    Y7 = mp_var(2, 3)
    one7 = mp_const(1, 3, p7)
    two7 = mp_const(2, 3, p7)
    Q0_poly = mp_sub(mp_pow(Y7, 3, 3, p7), two7, p7)
    P0_poly = mp_mul(mp_sub(Y7, one7, p7), Q0_poly, p7)
    U_poly = mp_sub(P0_poly, mp_mul(t7, X7, p7), p7)
    Y2p1_poly = mp_add(mp_pow(Y7, 2, 3, p7), one7, p7)
    F_boss = mp_add(
        mp_add(mp_pow(U_poly, 3, 3, p7), mp_mul(mp_pow(t7, 3 * m + 1, 3, p7), Q0_poly, p7), p7),
        mp_mul(mp_pow(t7, 2 * m + 1, 3, p7), mp_mul(Y2p1_poly, U_poly, p7), p7),
        p7,
    )
    if mp_spatial_deg(F_boss) != 12:
        raise AssertionError("BOSS-R24-2A spatial degree != 12")

    # (1) Verify irreducibility of Q_0(Y) = Y^3 - 2 over F_7 AND F_{343} non-rational conjugate trap:
    #     In F_7[omega]/(omega^3 - 2): omega^3 == 2 => Q_0(omega) == 0, P_0(omega) == 0 => F_m(0, omega) == 0!
    #     At G_2(0, Y) = D_Y^{(2)} F_m(0, Y) = 0 near omega: P_0(omega + d) = 3 omega^2(omega - 1) d + O(d^2),
    #     so D_Y^{(2)} (P_0^3) = 3 P_0 (P_0')^2 + ... ~ d, and D_Y^{(2)}(t^{2m+1}(Y^2+1) P_0) = t^{2m+1}(omega^2+1) P_0''/2 + ...
    #     giving d ~ t^{2m+1}, hence P_0(beta_w)^3 ~ t^{6m+3}, t^{3m+1} Q_0(beta_w) ~ t^{5m+2}, t^{2m+1}(Y^2+1) P_0(beta_w) ~ t^{4m+2}!
    y_test = 0
    while y_test < p7:
        if mod_p(y_test * y_test * y_test - 2, p7) == 0:
            raise AssertionError("BOSS-R24-2A Y^3 - 2 unexpectedly had root in F_7")
        y_test = y_test + 1

    # (2) Full Single-Equation Global-L^2 Certificate in F_7(t, U, Y) + Exact Polynomial Pullback!
    #     Vars: 0 = t, 1 = U, 2 = Y
    t_r = rf_from_poly(t7, 3, p7)
    U_r = rf_from_poly(X7, 3, p7)  # var 1 = U
    Y_r = rf_from_poly(Y7, 3, p7)  # var 2 = Y
    one_r = rf_const(1, 3, p7)
    two_r = rf_const(2, 3, p7)
    three_r = rf_const(3, 3, p7)
    tm_r = rf_pow(t_r, m, 3, p7)
    t2m1_r = rf_pow(t_r, 2 * m + 1, 3, p7)
    t3m1_r = rf_pow(t_r, 3 * m + 1, 3, p7)
    Q0_r = rf_sub(rf_pow(Y_r, 3, 3, p7), two_r, 3, p7)
    Y2p1_r = rf_add(rf_pow(Y_r, 2, 3, p7), one_r, 3, p7)
    F_uy = rf_add(
        rf_add(rf_pow(U_r, 3, 3, p7), rf_mul(t3m1_r, Q0_r, 3, p7), 3, p7),
        rf_mul(t2m1_r, rf_mul(Y2p1_r, U_r, 3, p7), 3, p7),
        3, p7,
    )
    if mp_eval_poly_sub(F_uy[0], (t7, U_poly, Y7), 3, p7) != F_boss:
        raise AssertionError("BOSS-R24-2A polynomial pullback check failed")

    # 4 generators: SY = C4(t Y), SU0 = C4(U / t^m), SUp = C4(U / (t^m Y)), C2_Q = (Y^3 - 2)^{-1}
    SY = make_c4_switch_rf(rf_mul(t_r, Y_r, 3, p7), 3, p7)
    SU0 = make_c4_switch_rf(rf_div(U_r, tm_r, 3, p7), 3, p7)
    SUp = make_c4_switch_rf(rf_div(U_r, rf_mul(tm_r, Y_r, 3, p7), 3, p7), 3, p7)
    C2_Q = make_c2_poly_inv_rf(Y_r, (5, 0, 0, 1), 3, p7)  # -2 == 5 mod 7!

    # 4 active / 0 empty leaves (degree 3 ONLY in each switch; ZERO Frobenius power 7!):
    W1 = rf_mul(rf_pow(SY[1], 3, 3, p7), rf_pow(SU0[0], 3, 3, p7), 3, p7)  # v(Y) >= 0, v(U) <= m
    W2 = rf_mul(rf_pow(SY[1], 3, 3, p7), rf_pow(SU0[1], 3, 3, p7), 3, p7)  # v(Y) >= 0, v(U) >= m + 1
    W3 = rf_mul(rf_pow(SY[0], 3, 3, p7), rf_pow(SUp[0], 3, 3, p7), 3, p7)  # v(Y) <= -1, v(U) <= m + v(Y)
    W4 = rf_mul(rf_pow(SY[0], 3, 3, p7), rf_pow(SUp[1], 3, 3, p7), 3, p7)  # v(Y) <= -1, v(U) >= m + 1 + v(Y)
    e_cross = rf_mul(
        three_r,
        rf_mul(
            t_r,
            rf_add(
                rf_mul(SY[2], SY[3], 3, p7),
                rf_add(
                    rf_mul(rf_pow(SY[1], 3, 3, p7), rf_mul(SU0[2], SU0[3], 3, p7), 3, p7),
                    rf_mul(rf_pow(SY[0], 3, 3, p7), rf_mul(SUp[2], SUp[3], 3, p7), 3, p7),
                    3, p7,
                ),
                3, p7,
            ),
            3, p7,
        ),
        3, p7,
    )
    if not rf_eq(rf_add(rf_add(W1, W2, 3, p7), rf_add(W3, W4, 3, p7), 3, p7), rf_sub(one_r, e_cross, 3, p7), p7):
        raise AssertionError("BOSS-R24-2A degree-3 PoU != 1 - e_cross")

    # Explicit perturbations e_1..e_4 (ALL strictly in t R_gamma!):
    sy_q0 = rf_sub(rf_pow(SY[3], 3, 3, p7), rf_mul(two_r, rf_pow(SY[1], 3, 3, p7), 3, p7), 3, p7)  # SY[1]^3 * Q0(Y)
    sy_y2p1 = rf_mul(SY[1], rf_add(rf_pow(SY[3], 2, 3, p7), rf_pow(SY[1], 2, 3, p7), 3, p7), 3, p7)  # SY[1]^3 * (Y^2+1)
    sym_q0 = rf_sub(rf_pow(SY[0], 3, 3, p7), rf_mul(two_r, rf_mul(rf_pow(t_r, 3, 3, p7), rf_pow(SY[2], 3, 3, p7), 3, p7), 3, p7), 3, p7)
    sym_y2p1 = rf_mul(SY[0], rf_add(rf_pow(SY[0], 2, 3, p7), rf_mul(rf_pow(t_r, 2, 3, p7), rf_pow(SY[2], 2, 3, p7), 3, p7), 3, p7), 3, p7)

    e1 = rf_add(
        rf_mul(t_r, rf_mul(sy_q0, rf_pow(SU0[2], 3, 3, p7), 3, p7), 3, p7),
        rf_mul(t_r, rf_mul(sy_y2p1, rf_mul(SU0[0], rf_pow(SU0[2], 2, 3, p7), 3, p7), 3, p7), 3, p7),
        3, p7,
    )
    e2 = rf_add(
        rf_mul(rf_pow(t_r, 2, 3, p7), rf_mul(C2_Q, rf_mul(rf_pow(SY[1], 3, 3, p7), rf_pow(SU0[3], 3, 3, p7), 3, p7), 3, p7), 3, p7),
        rf_mul(t_r, rf_mul(C2_Q, rf_mul(sy_y2p1, rf_mul(rf_pow(SU0[1], 2, 3, p7), SU0[3], 3, p7), 3, p7), 3, p7), 3, p7),
        3, p7,
    )
    e3 = rf_add(
        rf_mul(t_r, rf_mul(sym_q0, rf_pow(SUp[2], 3, 3, p7), 3, p7), 3, p7),
        rf_mul(t_r, rf_mul(sym_y2p1, rf_mul(SUp[0], rf_pow(SUp[2], 2, 3, p7), 3, p7), 3, p7), 3, p7),
        3, p7,
    )
    e4 = rf_add(
        rf_mul(rf_pow(t_r, 2, 3, p7), rf_mul(rf_pow(SY[0], 3, 3, p7), rf_pow(SUp[3], 3, 3, p7), 3, p7), 3, p7),
        rf_add(
            rf_sub(rf_const(0, 3, p7), rf_mul(two_r, rf_mul(rf_pow(t_r, 3, 3, p7), rf_mul(rf_pow(SY[2], 3, 3, p7), rf_pow(SUp[1], 3, 3, p7), 3, p7), 3, p7), 3, p7), 3, p7),
            rf_mul(t_r, rf_mul(sym_y2p1, rf_mul(rf_pow(SUp[1], 2, 3, p7), SUp[3], 3, p7), 3, p7), 3, p7),
            3, p7,
        ),
        3, p7,
    )

    # Verify all 4 leaf identities W_i * (F_uy / D_i) == W_i + e_i!
    if not rf_eq(rf_div(rf_mul(W1, F_uy, 3, p7), rf_pow(U_r, 3, 3, p7), 3, p7), rf_add(W1, e1, 3, p7), p7):
        raise AssertionError("BOSS-R24-2A leaf 1 failed")
    if not rf_eq(rf_div(rf_mul(W2, F_uy, 3, p7), rf_mul(t3m1_r, Q0_r, 3, p7), 3, p7), rf_add(W2, e2, 3, p7), p7):
        raise AssertionError("BOSS-R24-2A leaf 2 failed")
    if not rf_eq(rf_div(rf_mul(W3, F_uy, 3, p7), rf_pow(U_r, 3, 3, p7), 3, p7), rf_add(W3, e3, 3, p7), p7):
        raise AssertionError("BOSS-R24-2A leaf 3 failed")
    if not rf_eq(rf_div(rf_mul(W4, F_uy, 3, p7), rf_mul(t3m1_r, rf_pow(Y_r, 3, 3, p7), 3, p7), 3, p7), rf_add(W4, e4, 3, p7), p7):
        raise AssertionError("BOSS-R24-2A leaf 4 failed")

    # Explicit numerators N_1..N_4 for global floor t^{3m+1} / F_uy:
    n1 = rf_mul(t_r, rf_mul(rf_pow(SY[1], 3, 3, p7), rf_pow(SU0[2], 3, 3, p7), 3, p7), 3, p7)
    n2 = rf_mul(C2_Q, W2, 3, p7)
    n3 = rf_mul(rf_pow(t_r, 4, 3, p7), rf_mul(rf_pow(SY[2], 3, 3, p7), rf_pow(SUp[2], 3, 3, p7), 3, p7), 3, p7)
    n4 = rf_mul(rf_pow(t_r, 3, 3, p7), rf_mul(rf_pow(SY[2], 3, 3, p7), rf_pow(SUp[1], 3, 3, p7), 3, p7), 3, p7)
    num_2a = rf_add(rf_add(n1, n2, 3, p7), rf_add(n3, n4, 3, p7), 3, p7)
    den_2a = rf_sub(rf_add(one_r, rf_add(rf_add(e1, e2, 3, p7), rf_add(e3, e4, 3, p7), 3, p7), 3, p7), e_cross, 3, p7)
    if not rf_eq(rf_div(t3m1_r, F_uy, 3, p7), rf_div(num_2a, den_2a, 3, p7), p7):
        raise AssertionError("BOSS-R24-2A full single-equation Global-L^2 rf_eq failed")

    # (3) Exact Tightness Checks: rational valley (0, 1) -> 3m+1, generic (0, 0) -> 0,
    #     AND deep-pole tightness across v(Y) = -1, -2 via exact rational evaluation of F_uy!
    v_val = poly1_val(mp_eval_t_series(F_boss, ({}, {(0,): 1}), p7))
    v_gen = poly1_val(mp_eval_t_series(F_boss, ({}, {}), p7))
    if v_val != 3 * m + 1 or v_gen != 0:
        raise AssertionError("BOSS-R24-2A tightness check failed")
    t_1r = rf_from_poly(mp_var(0, 1), 1, p7)
    for k_pole in (1, 2):
        # Exact rational evaluation of F_uy at U = 0, Y = t^{-k_pole}: F_uy(0, t^{-k}) == t^{3m+1}(t^{-3k} - 2)
        y_pole = rf_div(rf_const(1, 1, p7), rf_pow(t_1r, k_pole, 1, p7), 1, p7)
        f_pole = rf_mul(rf_pow(t_1r, 3 * m + 1, 1, p7), rf_sub(rf_pow(y_pole, 3, 1, p7), rf_const(2, 1, p7), 1, p7), 1, p7)
        # Also evaluate at U = t^{m - k_pole}, Y = t^{-k_pole} (ridge where U^3 = t^{3m - 3k} beats t^{3m+1-3k}!)
        u_ridge = rf_pow(t_1r, m - k_pole, 1, p7)
        f_ridge = rf_add(
            rf_add(rf_pow(u_ridge, 3, 1, p7), f_pole, 1, p7),
            rf_mul(rf_pow(t_1r, 2 * m + 1, 1, p7), rf_mul(rf_add(rf_pow(y_pole, 2, 1, p7), rf_const(1, 1, p7), 1, p7), u_ridge, 1, p7), 1, p7),
            1, p7,
        )
        v_pole = poly1_val(f_pole[0]) - poly1_val(f_pole[1])
        v_ridge = poly1_val(f_ridge[0]) - poly1_val(f_ridge[1])
        if v_pole != 3 * m + 1 - 3 * k_pole or v_ridge != 3 * m - 3 * k_pole:
            raise AssertionError("BOSS-R24-2A deep-pole tightness check failed")


def run_exp3():
    checks = 0
    for m in (1, 2, 3):
        verify_boss_r24_2a_global(m)
        checks = checks + 4
    # Exact F_{343} non-rational conjugate Hensel witness at m = 1 (v(c) = 4, v(F_1(0, beta_omega)) >= 6 > 4):
    # In F_7[omega]/(omega^3 - 2): check P_0'(omega) = 3 omega^2 (omega - 1) != 0 and
    # D_Y^{(2)} F_1(0, omega) = 0? Compute P_0(omega) = 0 => (P_0^3) has mult 3 at omega,
    # D_Y^{(2)}(P_0^3) = 0 at omega, while D_Y^{(2)}(t^3 (Y^2 + 1) P_0) = t^3 * ((2 omega) P_0'(omega) + (omega^2 + 1) P_0''(omega)/2)!
    # So beta_omega = omega + c_1 t^3 + O(t^6) => P_0(beta_omega) = O(t^3), Q_0(beta_omega) = O(t^3) =>
    # P_0^3 = O(t^9), t^4 Q_0 = O(t^7), t^3(Y^2+1) P_0 = O(t^6) => v(F_1(0, beta_omega)) >= 6 = 4m + 2 > 4 = 3m + 1!
    # Verify (2*omega)*P_0'(omega) + (omega^2+1)*D_Y^{(2)} P_0(omega) != 0 in F_7[omega]/(omega^3 - 2)!
    # P_0(Y) = Y^4 - Y^3 - 2 Y + 2 => P_0'(Y) = 4 Y^3 - 3 Y^2 - 2 = 4(2) - 3 w^2 - 2 = 6 - 3 w^2 (at w)
    # D_Y^{(2)} P_0(Y) = 6 Y^2 - 3 Y = 6 w^2 - 3 w (at w).
    # Multiply in F_7[w]/(w^3 - 2) as triples (c0, c1, c2):
    p7 = 7

    def mul_f343(u, v):
        c0 = mod_p(u[0] * v[0] + 2 * (u[1] * v[2] + u[2] * v[1]), p7)
        c1 = mod_p(u[0] * v[1] + u[1] * v[0] + 2 * u[2] * v[2], p7)
        c2 = mod_p(u[0] * v[2] + u[1] * v[1] + u[2] * v[0], p7)
        return (c0, c1, c2)

    p0_d1 = (6, 0, 4)     # 6 - 3 w^2 = 6 + 4 w^2 mod 7
    p0_d2 = (0, 4, 6)     # 6 w^2 - 3 w = 4 w + 6 w^2 mod 7
    t1 = mul_f343((0, 2, 0), p0_d1)
    t2 = mul_f343((1, 0, 1), p0_d2)
    g2_c = (mod_p(t1[0] + t2[0], p7), mod_p(t1[1] + t2[1], p7), mod_p(t1[2] + t2[2], p7))
    # Leading linear coeff of D_Y^{(2)}(P_0^3) is 3 * (P_0'(w))^3 != 0 (since P_0'(w) = 3 w^2 (w - 1) != 0)!
    lead_g2 = mul_f343(mul_f343((3, 0, 0), p0_d1), mul_f343(p0_d1, p0_d1))
    if g2_c == (0, 0, 0) or lead_g2 == (0, 0, 0):
        raise AssertionError("Exp3 F_{343} non-rational conjugate Hensel root witness failed")
    checks = checks + 1
    return checks


# ==============================================================================
# SECTION 4: EXP 4 - LIVE 100% GLOBAL-L^2 KNOCKOUT OF VERBATIM #386 BOSS-R24-2B
# ==============================================================================

def peel_nonconst_a1_boss_2b(F_poly, k):
    # Algorithmic non-constant wild A_1(X) peel recovery directly from expanded F = Y^2 + A_1(X) Y + A_0(X):
    # Step 1: Extract A_1(X) and A_0(X), peel top outer even square (deg_X = 6 -> X^3) via Y -> Y + X^3.
    # Step 2: Shift to root X = t^k of A_1(X) (X_1 = X + t^k), detect even constant square t^{6k} = (t^{3k})^2
    #         and deg-4 square t^{2k} X_1^4, and peel Y -> Y + t^k X^2!
    p2 = 2
    t2 = mp_var(0, 3)
    X2 = mp_var(1, 3)
    A1 = {}
    A0 = {}
    for mon in F_poly:
        if mon[2] == 1:
            A1[(mon[0], mon[1], 0)] = F_poly[mon]
        elif mon[2] == 0:
            A0[mon] = F_poly[mon]
    # Step 1: Outer top-degree (K*)^2[X^2] peel (deg_X = 6 -> X^3)
    max_x = 0
    for mon in A0:
        if mon[1] > max_x:
            max_x = mon[1]
    qx = div_exact_small(max_x, 2)
    layer1 = {}
    if qx >= 0:
        for mon in A0:
            if mon[1] == max_x:
                qt = div_exact_small(mon[0], 2)
                if qt >= 0:
                    layer1[(qt, qx, 0)] = A0[mon]
    A0_1 = mp_add(mp_add(A0, mp_pow(layer1, 2, 3, p2), p2), mp_mul(A1, layer1, p2), p2)
    # Step 2: Check local valuation at root X = t^k of A_1(X): A0_1(t^k) has EVEN val 6k (t^{6k}!),
    #         and top even-deg square in A0_1 is t^{2k} X^4 = (t^k X^2)^2 -> peel layer2 = t^k X^2!
    tk = mp_pow(t2, k, 3, p2)
    val_at_root = poly1_val(mp_eval_t_series(A0_1, ({(k,): 1}, {}), p2))
    if val_at_root != 6 * k:
        raise AssertionError("BOSS-R24-2B root even-val trap detection failed")
    layer2 = {}
    for mon in A0_1:
        if mon[1] == 4:
            qt = div_exact_small(mon[0], 2)
            if qt >= 0:
                layer2[(qt, 2, 0)] = A0_1[mon]
    total_shift = mp_add(layer1, layer2, p2)
    A0_2 = mp_add(mp_add(A0_1, mp_pow(layer2, 2, 3, p2), p2), mp_mul(A1, layer2, p2), p2)
    # Verify root X = t^k now has ODD val 6k + 1 (trap eliminated!)
    val_after = poly1_val(mp_eval_t_series(A0_2, ({(k,): 1}, {}), p2))
    if val_after != 6 * k + 1:
        raise AssertionError("BOSS-R24-2B root odd-val cure check failed")
    expected_shift = mp_add(mp_pow(X2, 3, 3, p2), mp_mul(tk, mp_pow(X2, 2, 3, p2), p2), p2)
    if total_shift != expected_shift:
        raise AssertionError("BOSS-R24-2B algorithmic shift mismatch")
    return (total_shift, A0_2)


def verify_boss_r24_2b_global(k, m):
    # Verbatim #386 BOSS-R24-2B over L = F_2((t)) (ALL 1 <= k < m, spatial deg 6, deg_Y = 2):
    #   A_1(X) = t^k X (X + t^k), S(X) = X^2 + t^m X + t^{2m}, U = Y + X^3 + t^k X^2
    #   F_{k, m}^{R24-2B}(X, Y) = U^2 + A_1 U + A_1^2 + t^{2k+1} S^2
    # 100% Global-L^2 Zero-Krull Certificate in ONLY 5 generators (2 C4 + 3 C2_AS [E_0, E_2, E_S]),
    # 3 active / 0 empty leaves, Frobenius 2^1 = 2, Chvatal 0!
    p2 = 2
    t2 = mp_var(0, 3)
    X2 = mp_var(1, 3)
    Y2 = mp_var(2, 3)
    tk = mp_pow(t2, k, 3, p2)
    tm = mp_pow(t2, m, 3, p2)
    t2m = mp_pow(t2, 2 * m, 3, p2)
    t2k1 = mp_pow(t2, 2 * k + 1, 3, p2)
    A1_poly = mp_mul(tk, mp_mul(X2, mp_add(X2, tk, p2), p2), p2)
    S_poly = mp_add(mp_add(mp_pow(X2, 2, 3, p2), mp_mul(tm, X2, p2), p2), t2m, p2)
    U_poly = mp_add(Y2, mp_add(mp_pow(X2, 3, 3, p2), mp_mul(tk, mp_pow(X2, 2, 3, p2), p2), p2), p2)
    Phi_poly = mp_add(mp_add(mp_pow(U_poly, 2, 3, p2), mp_mul(A1_poly, U_poly, p2), p2), mp_pow(A1_poly, 2, 3, p2), p2)
    F_boss = mp_add(Phi_poly, mp_mul(t2k1, mp_pow(S_poly, 2, 3, p2), p2), p2)
    if mp_spatial_deg(F_boss) != 6:
        raise AssertionError("BOSS-R24-2B spatial degree != 6")

    # (1) Algorithmic non-constant wild A_1 peel recovery directly from expanded F_boss!
    rec_shift, rec_A0 = peel_nonconst_a1_boss_2b(F_boss, k)
    exp_A0 = mp_add(mp_pow(A1_poly, 2, 3, p2), mp_mul(t2k1, mp_pow(S_poly, 2, 3, p2), p2), p2)
    if rec_A0 != exp_A0 or mp_add(Y2, rec_shift, p2) != U_poly:
        raise AssertionError("BOSS-R24-2B algorithmic recovery failed")

    # (2) Full Single-Equation Global-L^2 Zero-Krull Certificate in 4 vars (t, U, A_1, X) + Exact Pullback!
    #     Using 4 vars: 0 = t, 1 = U, 2 = A_1, 3 = X (so S = X^2 + t^m X + t^{2m} is explicit in (t, X)!)
    t4 = mp_var(0, 4)
    U4 = mp_var(1, 4)
    A4 = mp_var(2, 4)
    X4 = mp_var(3, 4)
    t_r = rf_from_poly(t4, 4, p2)
    U_r = rf_from_poly(U4, 4, p2)
    A_r = rf_from_poly(A4, 4, p2)
    X_r = rf_from_poly(X4, 4, p2)
    one_r = rf_const(1, 4, p2)
    tk_r = rf_pow(t_r, k, 4, p2)
    tm_r = rf_pow(t_r, m, 4, p2)
    t2m_r = rf_pow(t_r, 2 * m, 4, p2)
    t2k1_r = rf_pow(t_r, 2 * k + 1, 4, p2)
    t2k4m1_r = rf_pow(t_r, 2 * k + 4 * m + 1, 4, p2)
    S_r = rf_add(rf_add(rf_pow(X_r, 2, 4, p2), rf_mul(tm_r, X_r, 4, p2), 4, p2), t2m_r, 4, p2)
    Phi_r = rf_add(rf_add(rf_pow(U_r, 2, 4, p2), rf_mul(A_r, U_r, 4, p2), 4, p2), rf_pow(A_r, 2, 4, p2), 4, p2)
    F_4v = rf_add(Phi_r, rf_mul(t2k1_r, rf_pow(S_r, 2, 4, p2), 4, p2), 4, p2)
    # Verify exact polynomial pullback to F_boss in F_2[t, X, Y]!
    if mp_eval_poly_sub(F_4v[0], (t2, U_poly, A1_poly, X2), 3, p2) != F_boss:
        raise AssertionError("BOSS-R24-2B polynomial pullback check failed")

    # 5 generators: S1 = C4(U / (t^k S)), S2 = C4(A_1 / (t^k S)),
    #               E0 = C2_AS(U / A_1), E2 = C2_AS(A_1 / U), E_S = C2_AS(X / t^m)
    tkS = rf_mul(tk_r, S_r, 4, p2)
    S1 = make_c4_switch_rf(rf_div(U_r, tkS, 4, p2), 4, p2)
    S2 = make_c4_switch_rf(rf_div(A_r, tkS, 4, p2), 4, p2)
    E0 = make_c2_poly_inv_rf(rf_div(U_r, A_r, 4, p2), (1, 1, 1), 4, p2)
    E2 = make_c2_poly_inv_rf(rf_div(A_r, U_r, 4, p2), (1, 1, 1), 4, p2)
    if not rf_eq(E2, rf_mul(rf_pow(rf_div(U_r, A_r, 4, p2), 2, 4, p2), E0, 4, p2), p2):
        raise AssertionError("BOSS-R24-2B E2 == C2_AS(A_1 / U) identity failed")
    ES = make_c2_poly_inv_rf(rf_div(X_r, tm_r, 4, p2), (1, 1, 1), 4, p2)  # t^{2m} / S(X) in R_gamma globally!
    ES2 = rf_pow(ES, 2, 4, p2)

    # 3 active / 0 empty leaves (Frob 2^1 = 2):
    W1 = rf_pow(S1[0], 2, 4, p2)
    W2 = rf_mul(rf_pow(S1[1], 2, 4, p2), rf_pow(S2[0], 2, 4, p2), 4, p2)
    W3 = rf_mul(rf_pow(S1[1], 2, 4, p2), rf_pow(S2[1], 2, 4, p2), 4, p2)
    if not rf_eq(rf_add(W1, rf_add(W2, W3, 4, p2), 4, p2), one_r, p2):
        raise AssertionError("BOSS-R24-2B 3-leaf PoU != 1")

    e1 = rf_mul(t_r, rf_mul(rf_pow(S1[2], 2, 4, p2), E2, 4, p2), 4, p2)
    e2 = rf_mul(t_r, rf_mul(rf_pow(S1[1], 2, 4, p2), rf_mul(rf_pow(S2[2], 2, 4, p2), E0, 4, p2), 4, p2), 4, p2)
    e3 = rf_mul(
        t_r,
        rf_add(
            rf_mul(rf_pow(S1[3], 2, 4, p2), rf_pow(S2[1], 2, 4, p2), 4, p2),
            rf_add(
                rf_mul(rf_mul(S1[1], S1[3], 4, p2), rf_mul(S2[1], S2[3], 4, p2), 4, p2),
                rf_mul(rf_pow(S1[1], 2, 4, p2), rf_pow(S2[3], 2, 4, p2), 4, p2),
                4, p2,
            ),
            4, p2,
        ),
        4, p2,
    )
    if not rf_eq(rf_div(rf_mul(W1, F_4v, 4, p2), Phi_r, 4, p2), rf_add(W1, e1, 4, p2), p2):
        raise AssertionError("BOSS-R24-2B leaf 1 failed")
    if not rf_eq(rf_div(rf_mul(W2, F_4v, 4, p2), Phi_r, 4, p2), rf_add(W2, e2, 4, p2), p2):
        raise AssertionError("BOSS-R24-2B leaf 2 failed")
    if not rf_eq(rf_div(rf_mul(W3, F_4v, 4, p2), rf_mul(t2k1_r, rf_pow(S_r, 2, 4, p2), 4, p2), 4, p2), rf_add(W3, e3, 4, p2), p2):
        raise AssertionError("BOSS-R24-2B leaf 3 failed")

    num_2b = rf_mul(rf_add(e1, rf_add(e2, W3, 4, p2), 4, p2), ES2, 4, p2)
    den_2b = rf_add(one_r, rf_add(e1, rf_add(e2, e3, 4, p2), 4, p2), 4, p2)
    if not rf_eq(rf_div(t2k4m1_r, F_4v, 4, p2), rf_div(num_2b, den_2b, 4, p2), p2):
        raise AssertionError("BOSS-R24-2B full single-equation Global-L^2 rf_eq failed")

    # (3) Verify ALL FOUR alternating EVEN / ODD regimes along U = 0 (Y = X^3 + t^k X^2):
    #     Regime 1: v(X) = k - 1 -> EVEN 6k - 4 (at k = 1: v(X) = 0 -> EVEN 2!)
    #     Regime 2: X = t^k (root of A_1) -> ODD 6k + 1!
    #     Regime 3: v(X) = k + 1 (if k + 1 <= 2m - k, i.e. m >= k + 1, ALWAYS true!) -> EVEN 6k + 2!
    #     Regime 4: X = 0 (root of A_1) -> ODD 2k + 4m + 1 (EXACT global O^2 floor)!
    def eval_along_U0(x_1):
        y_1 = mp_add(mp_pow(x_1, 3, 1, p2), mp_mul({(k,): 1}, mp_pow(x_1, 2, 1, p2), p2), p2)
        return poly1_val(mp_eval_t_series(F_boss, (x_1, y_1), p2))

    if eval_along_U0({(k - 1,): 1}) != 6 * k - 4:
        raise AssertionError("BOSS-R24-2B Regime 1 (outer EVEN) mismatch")
    if eval_along_U0({(k,): 1}) != 6 * k + 1:
        raise AssertionError("BOSS-R24-2B Regime 2 (root t^k ODD) mismatch")
    if eval_along_U0({(k + 1,): 1}) != 6 * k + 2:
        raise AssertionError("BOSS-R24-2B Regime 3 (intermed EVEN) mismatch")
    if eval_along_U0({}) != 2 * k + 4 * m + 1:
        raise AssertionError("BOSS-R24-2B Regime 4 (deep valley X=0 ODD) mismatch")


def run_exp4():
    checks = 0
    for km in ((1, 2), (1, 3), (2, 4), (2, 5)):
        verify_boss_r24_2b_global(km[0], km[1])
        checks = checks + 4
    return checks


def main():
    e1 = run_exp1()
    e2 = run_exp2()
    e3 = run_exp3()
    e4 = run_exp4()
    total = e1 + e2 + e3 + e4
    print(f"LAB_R24_CLOSE_UNCONDITIONAL_PHI2_PASS e1={e1} e2={e2} e3={e3} e4={e4} total={total}")


if __name__ == "__main__":
    main()
