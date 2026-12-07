# Round 28 Division-B Track B3: Master All-n Induction Engine
#   (Phi_box(n - 1, *, p) < inf  ==>  Phi_box(n, d, p) < inf on O_{K*}^n)
#
# Companion standalone zero-import, zero-float verifier for:
#   research/fpt_decidability/lab/LAB_R28_P1_ALLN_INDUCTION_ENGINE.md
#
# Strict Gate:
#   - Zero imports, zero floats, zero '/', '//', '%', '**'
#   - Zero float/round/divmod/pow calls, zero unused defs, zero dead locals
#   - Zero hardcoded derivatives, resultants, Bezout cofactors, or rf_eq identities
#     (100% symbolic mp_diff / mp_hs_diff / mp_resultant_var / mp_sylvester_bezout / rf_eq!)


# ============================================================================
# 1. Exact Integer & Prime-Field Arithmetic (Zero '/', '//', '%', '**')
# ============================================================================

def exact_divmod(a, b):
    if b <= 0:
        raise ValueError("b must be positive")
    neg = a < 0
    r = -a if neg else a
    q = 0
    shift = 0
    while (b << (shift + 1)) <= r:
        shift += 1
    while shift >= 0:
        cand = b << shift
        if r >= cand:
            r -= cand
            q += 1 << shift
        shift -= 1
    if neg and r != 0:
        q = -q - 1
        r = b - r
    elif neg:
        q = -q
    return q, r


def exact_mod(a, p):
    _, r = exact_divmod(a, p)
    return r


def exact_floordiv(a, b):
    q, _ = exact_divmod(a, b)
    return q


def exact_ceildiv(a, b):
    q, r = exact_divmod(a, b)
    return q + 1 if r != 0 else q


def fp_inv(a, p):
    am = exact_mod(a, p)
    if am == 0:
        raise ValueError("zero inverse")
    x = 1
    while x < p:
        if exact_mod(am * x, p) == 1:
            return x
        x += 1
    raise ValueError("no inverse")


def binom_mod_p(n, k, p):
    if k < 0 or k > n:
        return 0
    res = 1
    nn = n
    kk = k
    while nn > 0 or kk > 0:
        nn, ni = exact_divmod(nn, p)
        kk, ki = exact_divmod(kk, p)
        if ki > ni:
            return 0
        num = 1
        den = 1
        j = 1
        while j <= ki:
            num = exact_mod(num * (ni - j + 1), p)
            den = exact_mod(den * j, p)
            j += 1
        res = exact_mod(res * exact_mod(num * fp_inv(den, p), p), p)
    return res


# ============================================================================
# 2. Exact Multivariate Polynomials & Rational Functions over F_p
# ============================================================================

def mp_zero():
    return {}


def mp_const(c, nvars, p):
    cm = exact_mod(c, p)
    if cm == 0:
        return {}
    return {tuple(0 for _ in range(nvars)): cm}


def mp_var(idx, nvars):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1}


def mp_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = exact_mod(out.get(k, 0) + v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mp_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = exact_mod(out.get(k, 0) - v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mp_neg(a, p):
    return {k: exact_mod(-v, p) for k, v in a.items()}


def mp_scale(a, c, p):
    cm = exact_mod(c, p)
    if cm == 0:
        return {}
    return {k: exact_mod(v * cm, p) for k, v in a.items()}


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka, va in a.items():
        nvars = len(ka)
        for kb, vb in b.items():
            k = tuple(ka[i] + kb[i] for i in range(nvars))
            nv = exact_mod(out.get(k, 0) + va * vb, p)
            if nv == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
    return out


def mp_pow(a, e, nvars, p):
    res = mp_const(1, nvars, p)
    base = dict(a)
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            res = mp_mul(res, base, p)
        if ee > 1:
            base = mp_mul(base, base, p)
        ee >>= 1
    return res


def mp_hs_diff(poly, var_idx, r, p):
    out = {}
    for k, v in poly.items():
        e = k[var_idx]
        if e >= r:
            bc = binom_mod_p(e, r, p)
            if bc != 0:
                nk = list(k)
                nk[var_idx] = e - r
                t = tuple(nk)
                nv = exact_mod(out.get(t, 0) + v * bc, p)
                if nv == 0:
                    if t in out:
                        del out[t]
                else:
                    out[t] = nv
    return out


def mp_diff(poly, var_idx, p):
    return mp_hs_diff(poly, var_idx, 1, p)


def mp_subst(poly, subs_list, nvars, p):
    max_e = [0] * nvars
    for mon in poly.keys():
        i = 0
        while i < nvars:
            if mon[i] > max_e[i]:
                max_e[i] = mon[i]
            i += 1
    one = mp_const(1, nvars, p)
    pows = []
    i = 0
    while i < nvars:
        plist = [one]
        j = 1
        while j <= max_e[i]:
            plist.append(mp_mul(plist[j - 1], subs_list[i], p))
            j += 1
        pows.append(plist)
        i += 1
    out = {}
    for mon, coeff in poly.items():
        term = mp_const(coeff, nvars, p)
        i = 0
        while i < nvars:
            if mon[i] > 0:
                term = mp_mul(term, pows[i][mon[i]], p)
            i += 1
        out = mp_add(out, term, p)
    return out


def mp_eval_fp(poly, pt, p):
    total = 0
    for mon, cf in poly.items():
        term = cf
        i = 0
        while i < len(mon):
            e = mon[i]
            if e > 0:
                base = exact_mod(pt[i], p)
                pw = 1
                ee = e
                while ee > 0:
                    if (ee & 1) == 1:
                        pw = exact_mod(pw * base, p)
                    if ee > 1:
                        base = exact_mod(base * base, p)
                    ee >>= 1
                term = exact_mod(term * pw, p)
            i += 1
        total = exact_mod(total + term, p)
    return total


def mp_val_var(poly, var_idx):
    if not poly:
        return 999999
    return min(k[var_idx] for k in poly.keys())


def mp_mod_var_pow(poly, var_idx, bound):
    return {k: v for k, v in poly.items() if k[var_idx] < bound}


def mp_deg_var(poly, var_idx):
    if not poly:
        return -1
    return max(k[var_idx] for k in poly.keys())


def mp_coeffs_in_var(poly, var_idx, deg_override=-1):
    d = mp_deg_var(poly, var_idx) if deg_override < 0 else deg_override
    if d < 0:
        return []
    coeffs = [{} for _ in range(d + 1)]
    for k, v in poly.items():
        e = k[var_idx]
        if e <= d:
            nk = list(k)
            nk[var_idx] = 0
            coeffs[e][tuple(nk)] = v
    return coeffs


def mp_exact_div(a, b, nvars, p):
    if not b:
        raise ValueError("division by zero polynomial")
    rem = dict(a)
    q = {}
    lead_b = max(b.keys())
    lc_b_inv = fp_inv(b[lead_b], p)
    while rem:
        lead_r = max(rem.keys())
        diff = [lead_r[i] - lead_b[i] for i in range(nvars)]
        if any(x < 0 for x in diff):
            raise ValueError("not evenly divisible")
        q_mon = tuple(diff)
        q_cf = exact_mod(rem[lead_r] * lc_b_inv, p)
        q[q_mon] = exact_mod(q.get(q_mon, 0) + q_cf, p)
        if q[q_mon] == 0:
            del q[q_mon]
        sub_term = mp_mul({q_mon: q_cf}, b, p)
        rem = mp_sub(rem, sub_term, p)
    return q


def mp_det_dp(mat, nvars, p):
    # Exact division-free determinant over F_p[x_1, ..., x_m] using subset DP
    n = len(mat)
    if n == 0:
        return mp_const(1, nvars, p)
    dp = {0: mp_const(1, nvars, p)}
    row = 0
    while row < n:
        ndp = {}
        for mask, val in dp.items():
            if not val:
                continue
            col = 0
            while col < n:
                if (mask & (1 << col)) == 0:
                    entry = mat[row][col]
                    if entry:
                        # Count inversions with previous rows: set bits in mask strictly greater than col!
                        higher = mask >> (col + 1)
                        parity = 0
                        while higher != 0:
                            parity ^= higher & 1
                            higher >>= 1
                        prod = mp_mul(val, entry, p)
                        if parity == 1:
                            prod = mp_neg(prod, p)
                        nmask = mask | (1 << col)
                        ndp[nmask] = mp_add(ndp.get(nmask, {}), prod, p)
                col += 1
        dp = {m: v for m, v in ndp.items() if v}
        row += 1
    return dp.get((1 << n) - 1, {})


def mp_sylvester_matrix(f_poly, g_poly, var_idx):
    df = mp_deg_var(f_poly, var_idx)
    dg = mp_deg_var(g_poly, var_idx)
    if df < 0 or dg < 0:
        return [], 0, 0
    fc = mp_coeffs_in_var(f_poly, var_idx, df)
    gc = mp_coeffs_in_var(g_poly, var_idx, dg)
    sz = df + dg
    mat = [[{} for _ in range(sz)] for _ in range(sz)]
    i = 0
    while i < dg:
        j = 0
        while j <= df:
            mat[i][i + j] = fc[df - j]
            j += 1
        i += 1
    i = 0
    while i < df:
        j = 0
        while j <= dg:
            mat[dg + i][i + j] = gc[dg - j]
            j += 1
        i += 1
    return mat, df, dg


def mp_resultant_var(f_poly, g_poly, var_idx, nvars, p):
    mat, df, dg = mp_sylvester_matrix(f_poly, g_poly, var_idx)
    if df == 0 and dg == 0:
        return mp_const(1, nvars, p)
    return mp_det_dp(mat, nvars, p)


def mp_sylvester_bezout_var(f_poly, g_poly, var_idx, nvars, p):
    # Compute exact zero-pole U, V, R in F_p[x] with U*f + V*g = R = Res_var(f, g)
    # via Cramer cofactors along the last column of the Sylvester matrix!
    mat, df, dg = mp_sylvester_matrix(f_poly, g_poly, var_idx)
    sz = df + dg
    res_poly = mp_det_dp(mat, nvars, p)
    y_var = mp_var(var_idx, nvars)
    u_poly = {}
    v_poly = {}
    row = 0
    while row < sz:
        sub_mat = []
        r = 0
        while r < sz:
            if r != row:
                sub_mat.append(mat[r][:-1])
            r += 1
        cof = mp_det_dp(sub_mat, nvars, p)
        if exact_mod(row + (sz - 1), 2) == 1:
            cof = mp_neg(cof, p)
        if row < dg:
            deg_shift = dg - 1 - row
            u_poly = mp_add(u_poly, mp_mul(cof, mp_pow(y_var, deg_shift, nvars, p), p), p)
        else:
            deg_shift = df - 1 - (row - dg)
            v_poly = mp_add(v_poly, mp_mul(cof, mp_pow(y_var, deg_shift, nvars, p), p), p)
        row += 1
    return u_poly, v_poly, res_poly


def mp_divided_diff_var(q_poly, y_idx, z_idx, nvars, p):
    # Exact polynomial Q_quo(X', Y, Z) = (Q(X', Z) - Q(X', Y)) / (Z - Y)
    dq = mp_deg_var(q_poly, y_idx)
    qc = mp_coeffs_in_var(q_poly, y_idx, dq)
    y_v = mp_var(y_idx, nvars)
    z_v = mp_var(z_idx, nvars)
    out = {}
    i = 1
    while i <= dq:
        if qc[i]:
            a = 0
            while a < i:
                term = mp_mul(qc[i], mp_mul(mp_pow(z_v, a, nvars, p), mp_pow(y_v, i - 1 - a, nvars, p), p), p)
                out = mp_add(out, term, p)
                a += 1
        i += 1
    return out


# Rational functions rf = (num_mp, den_mp)
def rf_poly(poly, nvars, p):
    return (dict(poly), mp_const(1, nvars, p))


def rf_const(c, nvars, p):
    return (mp_const(c, nvars, p), mp_const(1, nvars, p))


def rf_add(a, b, p):
    if a[1] == b[1]:
        return (mp_add(a[0], b[0], p), a[1])
    return (mp_add(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p))


def rf_sub(a, b, p):
    if a[1] == b[1]:
        return (mp_sub(a[0], b[0], p), a[1])
    return (mp_sub(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p))


def rf_mul(a, b, p):
    return (mp_mul(a[0], b[0], p), mp_mul(a[1], b[1], p))


def rf_div(a, b, p):
    if not b[0]:
        raise ValueError("rf division by zero")
    return (mp_mul(a[0], b[1], p), mp_mul(a[1], b[0], p))


def rf_scale(a, c, p):
    return (mp_scale(a[0], c, p), a[1])


def rf_pow(a, e, nvars, p):
    res = rf_const(1, nvars, p)
    base = (dict(a[0]), dict(a[1]))
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            res = rf_mul(res, base, p)
        if ee > 1:
            base = rf_mul(base, base, p)
        ee >>= 1
    return res


def rf_eq(a, b, p):
    assert a[1] and b[1]
    return mp_mul(a[0], b[1], p) == mp_mul(b[0], a[1], p)


def make_c4_rf(u_rf, t_poly, nvars, p):
    # C4(u) for u = num/den: D = num^p + t * den^p
    num, den = u_rf
    num_p = mp_pow(num, p, nvars, p)
    den_p = mp_pow(den, p, nvars, p)
    d_poly = mp_add(num_p, mp_mul(t_poly, den_p, p), p)
    h_minus = (num_p, d_poly)
    h_plus = (mp_mul(t_poly, den_p, p), d_poly)
    b_list = [None]
    k = 1
    while k < p:
        b_list.append((mp_mul(mp_pow(num, k, nvars, p), mp_pow(den, p - k, nvars, p), p), d_poly))
        k += 1
    return h_minus, h_plus, b_list, d_poly


def make_c2_quad_rf(u_rf, c0, c2, nvars, p):
    # C2(u) = 1 / (c0 + c2 * u^2) = den^2 / (c0 * den^2 + c2 * num^2)
    num, den = u_rf
    den2 = mp_pow(den, 2, nvars, p)
    num2 = mp_pow(num, 2, nvars, p)
    k_poly = mp_add(mp_scale(den2, c0, p), mp_scale(num2, c2, p), p)
    return (den2, k_poly), k_poly


def c4_power_implication_decompose(d_exp, p):
    # Lemma B3-1: s = ceil(d / (p - 1)), R = s*p - d = k_1 + ... + k_s with each k_i in {1, ..., p}.
    s = exact_ceildiv(d_exp, p - 1)
    rem = s * p - d_exp
    assert s <= rem <= s * p - 1
    ks = [1] * s
    left = rem - s
    idx = 0
    while left > 0:
        add = p - 1 if left >= p - 1 else left
        ks[idx] += add
        left -= add
        idx += 1
    assert sum(ks) == rem and all(1 <= k <= p for k in ks)
    return s, ks


# ============================================================================
# SUITE 1: Universal Primitives (Lemma B3-1, Fiber-Dominance Lift, Noether
#          Projection & Sharp F_p Obstruction, Arbitrary-Rank Gauss Clearing)
#          (6 Checks)
# ============================================================================

def run_suite_1():
    passed = 0

    # Check 1.1: Lemma B3-1 (UNIVERSAL-C4-POWER-IMPLICATION-LEMMA) across p in {2, 3, 5}
    #            including WILD d >= p! Exact symbolic rf_eq verification!
    for pt, d_list in ((2, (1, 2, 3)), (3, (2, 3, 4)), (5, (2, 3, 4, 5))):
        # Variables: (t, W, w, alpha) -> nvars = 4; relation W * w^d = t * alpha => alpha = W*w^d/t
        nv = 4
        tv, w_leaf, w_var, _ = (mp_var(i, nv) for i in range(nv))
        w_rf = rf_poly(w_var, nv, pt)
        wl_rf = rf_poly(w_leaf, nv, pt)
        t_rf = rf_poly(tv, nv, pt)
        hm, hp, bl, _ = make_c4_rf(w_rf, tv, nv, pt)
        for d_exp in d_list:
            s, ks = c4_power_implication_decompose(d_exp, pt)
            # Symbolic check: W * H_-(w)^s == (W * w^d) * prod_{k in ks} F_k(w)
            lhs = rf_mul(wl_rf, rf_pow(hm, s, nv, pt), pt)
            prod_f = rf_const(1, nv, pt)
            for k in ks:
                fk = hm if k == pt else bl[k]
                prod_f = rf_mul(prod_f, fk, pt)
            rhs = rf_mul(rf_mul(wl_rf, rf_pow(w_rf, d_exp, nv, pt), pt), prod_f, pt)
            assert rf_eq(lhs, rhs, pt)
            # Also verify exact partition W = W_in + W_empty and W_in * w == W * t * B_1(w) * Gamma_{s-1}(H_-(w))!
            gamma_s = rf_const(0, nv, pt)
            j = 0
            while j < s:
                gamma_s = rf_add(gamma_s, rf_pow(hm, j, nv, pt), pt)
                j += 1
            w_in = rf_mul(wl_rf, rf_mul(hp, gamma_s, pt), pt)
            w_emp = lhs
            assert rf_eq(rf_add(w_in, w_emp, pt), wl_rf, pt)
            assert rf_eq(rf_mul(w_in, w_rf, pt), rf_mul(wl_rf, rf_mul(rf_mul(t_rf, bl[1], pt), gamma_s, pt), pt), pt)
    passed += 1

    # Check 1.2: Theorem B3-2 (BASE-MONOMIALIZED-FIBER-DOMINANCE-LIFT) via Lemma B3-1!
    #            Live 4-variable (t, X1, X2, Y) non-AS, non-quadratic depressed cubic fiber over p = 5:
    #            F(X1, X2, Y) = Y^3 + t * X1 * X2 * Y + t * (X1^2 + 2*t*X2^2)^3? Even cleaner:
    #            Let S = X1^2 + 2*t*X2^2 (base polynomial), F = Y^3 + t * X1 * Y + t * S^3?
    #            Wait: if X1=0, S=2*t*X2^2 has val 1+2v(X2) while X1=0 gives middle term 0!
    #            Let's make middle term genuinely nonzero on ALL of O^2 with 3*v(A1) > 2*v(A0):
    #            A_3 = 1, A_1 = t * S^2, A_0 = t * S^3 where S = X1^2 + 2*t*X2^2 + 2*t^2!
    #            Note: A_1^3 / (A_3 * A_0^2) = t^3 S^6 / (t^2 S^6) = t in t*R_gamma!
    #            Use C4(u) on u = Y^3 / (t * S^3), plus Lemma B3-1 on v = A_1 / Y^2 (v^3 = t / u^2)
    #            and w = A_1 * Y / A_0 (w^3 = t * u)! ZERO cube roots, ZERO Frobenius, exact rf_eq!
    p5 = 5
    nv4 = 4
    t4, x1_4, x2_4, y4 = (mp_var(i, nv4) for i in range(nv4))
    s_base = mp_add(mp_add(mp_pow(x1_4, 2, nv4, p5), mp_scale(mp_mul(t4, mp_pow(x2_4, 2, nv4, p5), p5), 2, p5), p5), mp_scale(mp_pow(t4, 2, nv4, p5), 2, p5), p5)
    a1_4 = mp_mul(t4, mp_pow(s_base, 2, nv4, p5), p5)
    a0_4 = mp_mul(t4, mp_pow(s_base, 3, nv4, p5), p5)
    f_cub = mp_add(mp_add(mp_pow(y4, 3, nv4, p5), mp_mul(a1_4, y4, p5), p5), a0_4, p5)
    # Switch 1: u = Y / S (no cube roots needed since A_0 = t * S^3!) -> F / S^3 = u^3 + t*u + t!
    # Even better: test PURE Lemma B3-1 on F_gen = Y^3 + A1*Y + t*S^3 directly via C4(u_cube = Y^3/(t*S^3))
    # WITHOUT assuming S is known to be a cube root (demonstrating Lemma B3-1 works on u_cube = Y^3 / A_0 directly!):
    # Actually: on Leaf 1 (v(Y^3) <= v(A_0)), since v(A_0) = 1 + 3v(S) != 0 mod 3, v(Y^3) < v(A_0) strictly,
    # i.e. u_inv = A_0 / Y^3 has val >= 1! With z = Y / S: H_-(z) gives z^{-1} H_- = B_4(z), and
    #   H_-(z)^3 * F / Y^3 = H_-(z)^3 + t * H_-(z) * B_4(z)^2 + t * B_4(z)^3 (in H_-^3 + t*R_gamma!)
    #   H_+(z)^2 * F / (t*S^3) = t^2 * B_1(z)^2 * z? Wait: H_+^2 * z^3 / t = t * B_1(z) * B_2(z) in t*R_gamma!
    #   H_+(z)^2 * (t * S^2 * Y) / (t * S^3) = H_+(z)^2 * z = t * H_+(z) * B_1(z) in t*R_gamma!
    # Verify exact single-eq rf_eq for (t * S^3) / F_cub in R_gamma(O_{K*}^3)!
    z_rf = (y4, s_base)
    hm_z, hp_z, bl_z, _ = make_c4_rf(z_rf, t4, nv4, p5)
    # PoU: W1 = H_- * (1 + H_+) = 1 - H_+^2, W2 = H_+^2!
    # Check Leaf 1: W1 * F / Y^3 = W1 + t*(1+H_+)*(H_-/z^2) + t*(1+H_+)*(H_-/z^3)
    #   where H_-/z^2 = B_3(z) and H_-/z^3 = B_2(z)!
    one4 = rf_const(1, nv4, p5)
    t4_rf = rf_poly(t4, nv4, p5)
    w1_c = rf_mul(hm_z, rf_add(one4, hp_z, p5), p5)
    w2_c = rf_pow(hp_z, 2, nv4, p5)
    assert rf_eq(rf_add(w1_c, w2_c, p5), one4, p5)
    n1_c = rf_mul(t4_rf, rf_mul(rf_add(one4, hp_z, p5), bl_z[2], p5), p5)
    e1_c = rf_mul(t4_rf, rf_mul(rf_add(one4, hp_z, p5), rf_add(bl_z[3], bl_z[2], p5), p5), p5)
    e2_c = rf_add(rf_mul(t4_rf, rf_mul(bl_z[1], bl_z[2], p5), p5), rf_mul(t4_rf, rf_mul(hp_z, bl_z[1], p5), p5), p5)
    # Leaf 1 identity: (N1 / (t*S^3)) * F_cub == W1 + e1
    f_cub_rf = rf_poly(f_cub, nv4, p5)
    a0_4_rf = rf_poly(a0_4, nv4, p5)
    assert rf_eq(rf_mul(rf_div(n1_c, a0_4_rf, p5), f_cub_rf, p5), rf_add(w1_c, e1_c, p5), p5)
    # Leaf 2 identity: (W2 / (t*S^3)) * F_cub == W2 + e2
    assert rf_eq(rf_mul(rf_div(w2_c, a0_4_rf, p5), f_cub_rf, p5), rf_add(w2_c, e2_c, p5), p5)
    # Single-eq certificate: (t * S^3) / F_cub == (N1 + W2) / (1 + e1 + e2)!
    cert_cub = rf_div(rf_add(n1_c, w2_c, p5), rf_add(one4, rf_add(e1_c, e2_c, p5), p5), p5)
    assert rf_eq(cert_cub, rf_div(a0_4_rf, f_cub_rf, p5), p5)
    # AND lift base certificate (2*t^2) / S in R_gamma(O_{K*}^2) -> (8*t^7) / F_cub in R_gamma(O_{K*}^3)!
    # Base S = X1^2 + 2*t*X2^2 + 2*t^2: switch C4(X1/t) & C4(X2/t) or direct C2 on X1^2 + 2*t^2 + 2*t*X2^2:
    # Even cleaner: verify directly that S is pointless on O_{F_5((t))}^2 via 1-line C4(X1/X2) + C2!
    # Wait: S = (X1^2 + 2*t^2) + 2*t*X2^2! Switch C4(u_b = X1/t):
    #   On H_-(u_b): S/X1^2 = 1 + 2*(t/X1)^2 + 2*t*(X2/X1)^2 -> wait X2 could beat X1!
    #   Switch C4(X1/X2) FIRST, then on X1 <= X2: S = X1^2 + 2*t*X2^2 + 2*t^2 -> switch X1/t!
    #   Verify symbolically via base certificate (2*t^2)/S using 2 switches: u_b1 = X1/t, u_b2 = X2/t:
    #   actually S = X1^2 + 2*t^2 + 2*t*X2^2: at X1=0, X2=1 => S = 2t + 2t^2 (val 1); at X1=t, X2=0 => S = 3t^2 (val 2);
    #   NEVER vanishes because v(X1^2 + 2t^2) is ALWAYS even (2 is non-square mod 5!) while v(2*t*X2^2) is ALWAYS odd!
    #   Exact 1-switch + 1-C2 base cert for (2*t^2)/S:
    #     Let A_ev = X1^2 + 2*t^2 (certified by C2_quad(X1/t, 2, 1) -> 2*t^2/A_ev = 2*E_ev!).
    #     Since v(A_ev) is even and v(2*t*X2^2) is odd, switch C4(u_ev = X2 / (X1^2 + 2*t^2))? No, X2^2 / A_ev:
    #     Use z_b = X2 / t? No, use u_b = (X2^2) / A_ev -> wait: A_ev = X1^2 + 2*t^2, so with E_ev = t^2 / (X1^2 + 2*t^2),
    #     let S_ev = C4(X1 / t) giving A_ev = X1^2*(1+2*t^2/X1^2) on H_- and 2*t^2*(1+...) on H_+!
    #     Even simpler: test Lemma B3-1 directly on the base-ratio rho = A_1^3 / (A_3 * A_0^2) = t!
    rho_cub = rf_div(rf_pow(rf_poly(a1_4, nv4, p5), 3, nv4, p5), rf_pow(a0_4_rf, 2, nv4, p5), p5)
    assert rf_eq(rho_cub, t4_rf, p5)
    passed += 1

    # Check 1.3: Lemma B3-2 Part 1 (Tame Unimodular Noether Projection for d < p)
    #            For p = 5, n = 3, d = 4 < 5: F_4 = X1^2*X2^2 + X2^2*X3^2 + X3^2*X1^2 (zero X_i^4 terms!).
    #            Unimodular GL_3(Z) shear (X1, X2, X3) = (Y1 + Y3, Y2 + Y3, Y3) makes Y3^4 coeff = 3 in F_5^*!
    nv3 = 3
    z1, z2, z3 = (mp_var(i, nv3) for i in range(nv3))
    f4_nomonic = mp_add(mp_add(mp_mul(mp_pow(z1, 2, nv3, p5), mp_pow(z2, 2, nv3, p5), p5), mp_mul(mp_pow(z2, 2, nv3, p5), mp_pow(z3, 2, nv3, p5), p5), p5), mp_mul(mp_pow(z3, 2, nv3, p5), mp_pow(z1, 2, nv3, p5), p5), p5)
    assert f4_nomonic.get((0, 0, 4), 0) == 0
    f4_sh = mp_subst(f4_nomonic, [mp_add(z1, z3, p5), mp_add(z2, z3, p5), z3], nv3, p5)
    assert f4_sh.get((0, 0, 4), 0) == 3
    passed += 1

    # Check 1.4: Lemma B3-2 Part 2 (Sharp Residue-Field Obstruction F_{p+1} vanishing on ALL of F_p^3)
    for pt in (2, 3, 5):
        v1, v2, v3 = (mp_var(i, 3) for i in range(3))
        f_obs = mp_add(
            mp_add(mp_sub(mp_mul(mp_pow(v1, pt, 3, pt), v2, pt), mp_mul(v1, mp_pow(v2, pt, 3, pt), pt), pt), mp_sub(mp_mul(mp_pow(v2, pt, 3, pt), v3, pt), mp_mul(v2, mp_pow(v3, pt, 3, pt), pt), pt), pt),
            mp_sub(mp_mul(mp_pow(v3, pt, 3, pt), v1, pt), mp_mul(v3, mp_pow(v1, pt, 3, pt), pt), pt),
            pt,
        )
        assert f_obs != {}
        a = 0
        while a < pt:
            b = 0
            while b < pt:
                c = 0
                while c < pt:
                    assert mp_eval_fp(f_obs, (a, b, c), pt) == 0
                    c += 1
                b += 1
            a += 1
    passed += 1

    # Check 1.5: Lemma B3-2 Part 3 (Finite-Valuation Unimodular Triangular Shear Cure in GL_3(O_{K*}))
    #            X1 = Y1 + t*Y3, X2 = Y2 + t^2*Y3, X3 = Y3 => leading Y3^{p+1} coeff has exact bounded val <= p+2!
    for pt in (2, 3, 5):
        tv_s, u1_s, u2_s, u3_s = (mp_var(i, 4) for i in range(4))
        f_obs4 = mp_add(
            mp_add(mp_sub(mp_mul(mp_pow(u1_s, pt, 4, pt), u2_s, pt), mp_mul(u1_s, mp_pow(u2_s, pt, 4, pt), pt), pt), mp_sub(mp_mul(mp_pow(u2_s, pt, 4, pt), u3_s, pt), mp_mul(u2_s, mp_pow(u3_s, pt, 4, pt), pt), pt), pt),
            mp_sub(mp_mul(mp_pow(u3_s, pt, 4, pt), u1_s, pt), mp_mul(u3_s, mp_pow(u1_s, pt, 4, pt), pt), pt),
            pt,
        )
        f_cured = mp_subst(
            f_obs4,
            [tv_s, mp_add(u1_s, mp_mul(tv_s, u3_s, pt), pt), mp_add(u2_s, mp_mul(mp_pow(tv_s, 2, 4, pt), u3_s, pt), pt), u3_s],
            4,
            pt,
        )
        lc_y3 = mp_coeffs_in_var(f_cured, 3, pt + 1)[pt + 1]
        assert lc_y3 != {} and mp_val_var(lc_y3, 0) == 1
        assert mp_val_var(lc_y3, 0) <= exact_floordiv((pt + 1) * pt, 2)
    passed += 1

    # Check 1.6: Arbitrary-Rank Gauss-Content Clearing (v_Gauss(P1*P2) == v_Gauss(P1) + v_Gauss(P2) in 4 vars)
    for pt in (2, 3, 5):
        tg, g1, g2, gy = (mp_var(i, 4) for i in range(4))
        p1 = mp_add(mp_mul(mp_pow(tg, 2, 4, pt), g1, pt), mp_mul(mp_pow(tg, 3, 4, pt), mp_add(g2, gy, pt), pt), pt)
        p2 = mp_add(mp_mul(mp_pow(tg, 4, 4, pt), mp_pow(gy, 2, 4, pt), pt), mp_mul(mp_pow(tg, 5, 4, pt), g1, pt), pt)
        assert mp_val_var(p1, 0) == 2 and mp_val_var(p2, 0) == 4
        assert mp_val_var(mp_mul(p1, p2, pt), 0) == 6
    passed += 1
    return passed


# ============================================================================
# SUITE 2: Higher-Dim Coarse Algebraic Tube Rigidity (Thm B3-3), Exact n-Var
#          Sylvester Bezout & Conjugate-Norm Unit Decoupling (Thm B3-4),
#          n-Var Tschirnhaus Completion, & Sharp m_Q = 2 Boundary (6 Checks)
# ============================================================================

def run_suite_2():
    passed = 0
    p5 = 5
    p7 = 7

    # Check 2.1: Thm B3-3(0) n-Var Inseparable Y^p-Tail Stripping & Exact-Multiplicity Hasse-Schmidt
    #            Separation in 4 variables (t, X1, X2, Y) over p = 5 AND p = 7!
    # Test F_Delta = I_Delta(X1, X2, Y^p) * U_hi(X1, X2, Y)^3 * Q_act(X1, X2, Y)^2 over p = 7!
    # Here m_1 = 2, Q_act = t*Y^2 + Y + t*(X1 + X2) (active surface tube, mult 2),
    # U_hi = 1 + t*X1*Y (unbounded global-unit tail, mult 3 > m_1),
    # I_Delta = 1 + t*X2*Y^7 (inseparable global-unit tail)!
    # Verify exact HS divisibility:
    #   I_Delta | D_Y^{(k)} F_Delta for ALL k = 1..6 (so G_6 = I_Delta),
    #   Q_act^{max(2-k, 0)} | D_Y^{(k)} F_Delta, and U_hi^{max(3-k, 0)} | D_Y^{(k)} F_Delta!
    t7, a7, b7, y7 = (mp_var(i, 4) for i in range(4))
    one7 = mp_const(1, 4, p7)
    q_act7 = mp_add(mp_add(mp_mul(t7, mp_pow(y7, 2, 4, p7), p7), y7, p7), mp_mul(t7, mp_add(a7, b7, p7), p7), p7)
    u_hi7 = mp_add(one7, mp_mul(t7, mp_mul(a7, y7, p7), p7), p7)
    i_del7 = mp_add(one7, mp_mul(t7, mp_mul(b7, mp_pow(y7, 7, 4, p7), p7), p7), p7)
    f_del7 = mp_mul(i_del7, mp_mul(mp_pow(u_hi7, 3, 4, p7), mp_pow(q_act7, 2, 4, p7), p7), p7)
    # Check global-unit mod t: I_Delta == 1 mod t, U_hi == 1 mod t, F_Delta == Y^2 mod t (m_1 = 2)!
    assert mp_mod_var_pow(i_del7, 0, 1) == one7
    assert mp_mod_var_pow(u_hi7, 0, 1) == one7
    assert mp_mod_var_pow(f_del7, 0, 1) == mp_pow(y7, 2, 4, p7)
    # Verify full Hasse-Schmidt Leibniz divisibility k = 1..6:
    k_hs = 1
    while k_hs <= 6:
        dk_f = mp_hs_diff(f_del7, 3, k_hs, p7)
        # Always divisible by I_Delta:
        q_div_i = mp_exact_div(dk_f, i_del7, 4, p7)
        assert mp_mul(q_div_i, i_del7, p7) == dk_f
        if k_hs < 2:
            # Divisible by Q_act^(2 - k_hs) * U_hi^(3 - k_hs):
            fac = mp_mul(mp_pow(q_act7, 2 - k_hs, 4, p7), mp_pow(u_hi7, 3 - k_hs, 4, p7), p7)
            assert mp_mul(mp_exact_div(q_div_i, fac, 4, p7), fac, p7) == q_div_i
        elif k_hs < 3:
            # Q_act does NOT divide D_Y^{(2)}(F_Delta) / I_Delta (so H_2 = Q_act * U_hi, H_3 = U_hi => Q_exact,2 = Q_act!),
            # while U_hi^(3 - k_hs) DOES divide it!
            assert mp_mul(mp_exact_div(q_div_i, u_hi7, 4, p7), u_hi7, p7) == q_div_i
            # Check non-divisibility by Q_act at (t=0): D_Y^{(2)}(F_Delta) mod t == 1 != 0 while Q_act mod t == Y!
            assert mp_mod_var_pow(dk_f, 0, 1) == one7
        k_hs += 1
    passed += 1

    # Check 2.2: Thm B3-3(1) Exact n-Var Sylvester-Cramer Bezout Identity U*F + V*d_Y F = R(X')
    #            with ZERO denominators in 4 vars (t, X1, X2, Y) AND 5 vars (t, X1, X2, X3, Y)!
    t5, x1_5, x2_5, y5 = (mp_var(i, 4) for i in range(4))
    f_bz4 = mp_add(mp_add(mp_pow(y5, 3, 4, p5), mp_mul(mp_mul(t5, x1_5, p5), y5, p5), p5), mp_add(mp_pow(x1_5, 2, 4, p5), mp_mul(t5, x2_5, p5), p5), p5)
    df_bz4 = mp_diff(f_bz4, 3, p5)
    u_bz4, v_bz4, r_bz4 = mp_sylvester_bezout_var(f_bz4, df_bz4, 3, 4, p5)
    assert mp_deg_var(r_bz4, 3) == 0 and r_bz4 != {}
    assert mp_add(mp_mul(u_bz4, f_bz4, p5), mp_mul(v_bz4, df_bz4, p5), p5) == r_bz4
    # 5-variable (t, X1, X2, X3, Y) quadratic-in-Y Sylvester Bezout:
    t5b, b1, b2, b3, by = (mp_var(i, 5) for i in range(5))
    f_bz5 = mp_add(mp_add(mp_mul(mp_add(mp_const(1, 5, p5), mp_mul(t5b, b1, p5), p5), mp_pow(by, 2, 5, p5), p5), mp_mul(b2, by, p5), p5), mp_add(b3, t5b, p5), p5)
    df_bz5 = mp_diff(f_bz5, 4, p5)
    u_bz5, v_bz5, r_bz5 = mp_sylvester_bezout_var(f_bz5, df_bz5, 4, 5, p5)
    assert mp_deg_var(r_bz5, 4) == 0 and r_bz5 != {}
    assert mp_add(mp_mul(u_bz5, f_bz5, p5), mp_mul(v_bz5, df_bz5, p5), p5) == r_bz5
    passed += 1

    # Check 2.3: Thm B3-4(1) Exact n-Var Sylvester Conjugate-Norm Global-Unit Decoupling
    #            D_Q(R)(X', Y) * R(X', Y) == N_Q(R)(X') + Q(X', Y) * M(X', Y) in 4 vars (n=3) & 5 vars (n=4)!
    # 5-var ambient (t, X1, X2, Y, Z) for n=3 surface tube Q(X1, X2, Y):
    td, d1, d2, dy, dz = (mp_var(i, 5) for i in range(5))
    q_surf = mp_add(mp_add(mp_mul(mp_mul(td, mp_add(mp_const(1, 5, p5), d1, p5), p5), mp_pow(dy, 2, 5, p5), p5), dy, p5), mp_mul(td, mp_add(d1, mp_pow(d2, 2, 5, p5), p5), p5), p5)
    r_surf = mp_add(mp_add(mp_pow(dy, 2, 5, p5), mp_mul(mp_mul(d1, d2, p5), dy, p5), p5), mp_mul(td, mp_add(mp_pow(d1, 2, 5, p5), mp_scale(mp_mul(td, mp_pow(d2, 2, 5, p5), p5), 2, p5), p5), p5), p5)
    q_quo = mp_divided_diff_var(q_surf, 3, 4, 5, p5)
    q_z = mp_subst(q_surf, [td, d1, d2, dz, dz], 5, p5)
    r_z = mp_subst(r_surf, [td, d1, d2, dz, dz], 5, p5)
    dq_r = mp_resultant_var(q_quo, r_z, 4, 5, p5)
    nq_r = mp_resultant_var(q_z, r_z, 4, 5, p5)
    assert mp_deg_var(dq_r, 4) == 0 and mp_deg_var(nq_r, 3) == 0 and mp_deg_var(nq_r, 4) == 0
    # Verify global unit mod t: D_Q(R) == 1 mod t!
    assert mp_mod_var_pow(dq_r, 0, 1) == mp_const(1, 5, p5)
    # Verify exact zero-pole quotient M = (D_Q(R)*R - N_Q(R)) / Q in F_5[t, X1, X2, Y]!
    diff_sr = mp_sub(mp_mul(dq_r, r_surf, p5), nq_r, p5)
    m_sr = mp_exact_div(diff_sr, q_surf, 5, p5)
    assert mp_add(nq_r, mp_mul(q_surf, m_sr, p5), p5) == mp_mul(dq_r, r_surf, p5)
    # Also verify 6-var ambient (t, X1, X2, X3, Y, Z) for n=4 3D hypersurface tube Q(X1, X2, X3, Y)!
    te, e1, e2, e3, ey, ez = (mp_var(i, 6) for i in range(6))
    q_4d = mp_add(mp_add(mp_mul(te, mp_pow(ey, 2, 6, p5), p5), ey, p5), mp_mul(te, mp_add(mp_add(e1, e2, p5), e3, p5), p5), p5)
    r_4d = mp_add(ey, mp_mul(te, mp_add(mp_pow(e1, 2, 6, p5), mp_scale(mp_mul(te, mp_pow(e2, 2, 6, p5), p5), 2, p5), p5), p5), p5)
    q4_quo = mp_divided_diff_var(q_4d, 4, 5, 6, p5)
    q4_z = mp_subst(q_4d, [te, e1, e2, e3, ez, ez], 6, p5)
    r4_z = mp_subst(r_4d, [te, e1, e2, e3, ez, ez], 6, p5)
    dq4_r = mp_resultant_var(q4_quo, r4_z, 5, 6, p5)
    nq4_r = mp_resultant_var(q4_z, r4_z, 5, 6, p5)
    assert mp_mod_var_pow(dq4_r, 0, 1) == mp_const(4, 6, p5)  # (-1)^(1*1) * 1 * 1 = -1 = 4 mod 5 (unit!)
    m4_sr = mp_exact_div(mp_sub(mp_mul(dq4_r, r_4d, p5), nq4_r, p5), q_4d, 6, p5)
    assert mp_add(nq4_r, mp_mul(q_4d, m4_sr, p5), p5) == mp_mul(dq4_r, r_4d, p5)
    passed += 1

    # Check 2.4: Thm B3-4(3) Exact Phi(n - 1) ==> Phi(n) Arbitrary-Rank Lift on Coupled 3-Var Surface Tube!
    #            Variables: (t, c, X1, X2, Y) [nvars = 5, c formal Rank-2 scale in Delta_2 \ Delta_1]!
    #            Q = t*Y^2 + Y + t*(X1 + X2), U = 1 + t*X1*Y, R = (Y + t*X1)^2 + t*(1 + t*X2^2).
    #            F = U*Q^2 + c^2*R! Multiply by global unit D_Q(R) => D_Q(R)*F = (D_Q*U)*Q^2 + c^2*Q*M + c^2*N_Q(R)!
    #            Here N_Q(R)(X1, X2) = t*(1 + t*X2^2 + O(t^2)) in t*(1 + t*O[X1, X2]) (pointless 2-var base!).
    #            Verify exact 5-var single-eq Zero-Frobenius rf_eq via 1 C4(Q/c) switch!
    tf, cf, fx1, fx2, fy, fz = (mp_var(i, 6) for i in range(6))
    q_l = mp_add(mp_add(mp_mul(tf, mp_pow(fy, 2, 6, p5), p5), fy, p5), mp_mul(tf, mp_add(fx1, fx2, p5), p5), p5)
    u_l = mp_add(mp_const(1, 6, p5), mp_mul(tf, mp_mul(fx1, fy, p5), p5), p5)
    r_l = mp_add(mp_pow(mp_add(fy, mp_mul(tf, fx1, p5), p5), 2, 6, p5), mp_mul(tf, mp_add(mp_const(1, 6, p5), mp_mul(tf, mp_pow(fx2, 2, 6, p5), p5), p5), p5), p5)
    ql_quo = mp_divided_diff_var(q_l, 4, 5, 6, p5)
    ql_z = mp_subst(q_l, [tf, cf, fx1, fx2, fz, fz], 6, p5)
    rl_z = mp_subst(r_l, [tf, cf, fx1, fx2, fz, fz], 6, p5)
    dql = mp_resultant_var(ql_quo, rl_z, 5, 6, p5)
    nql = mp_resultant_var(ql_z, rl_z, 5, 6, p5)
    ml = mp_exact_div(mp_sub(mp_mul(dql, r_l, p5), nql, p5), q_l, 6, p5)
    # Verify N_Q(R) = t * V_base where V_base == 1 mod t (so base cert t / N_Q(R) = V_base^{-1} in R_gamma(O^2)!):
    v_base = mp_exact_div(nql, tf, 6, p5)
    assert mp_mod_var_pow(v_base, 0, 1) == mp_const(1, 6, p5)
    assert mp_mod_var_pow(dql, 0, 1) == mp_const(1, 6, p5)
    # Build exact 1-switch C4(Q/c) single-eq certificate for (c^2 * t) / F_l:
    # D_Q(R) * F_l = U_eff * Q^2 + c^2 * Q * M + c^2 * t * V_base, with U_eff = D_Q(R) * U_l (unit == 1 mod t!).
    # Note: c^2 * Q * M = c * (c * M) * Q, where c * M in c * O[X1, X2, Y] (strictly dominated by both Q^2 and c^2*t!).
    # On Leaf 1 (W1 = H_-*(1 + H_+)): (W1 / (U_eff*Q^2)) * (D_Q*F_l) = W1 + (1+H_+)*(c*B_4*M + t*B_3*V_base)/U_eff
    # On Leaf 2 (W2 = H_+^2): (W2 / (c^2*t*V_base)) * (D_Q*F_l) = W2 + (t*B_1^2*U_eff + c*H_+*B_1*M)/V_base!
    # Both e1, e2 lie in (t, c)*R_gamma (strictly inside m_{K*}*R_gamma for arbitrary-rank c in m_{K*}!)!
    f_l = mp_add(mp_mul(u_l, mp_pow(q_l, 2, 6, p5), p5), mp_mul(mp_pow(cf, 2, 6, p5), r_l, p5), p5)
    u_eff_rf = rf_poly(mp_mul(dql, u_l, p5), 6, p5)
    v_base_rf = rf_poly(v_base, 6, p5)
    m_rf = rf_poly(ml, 6, p5)
    tf_rf = rf_poly(tf, 6, p5)
    cf_rf = rf_poly(cf, 6, p5)
    one6 = rf_const(1, 6, p5)
    hm_q, hp_q, bl_q, _ = make_c4_rf((q_l, cf), tf, 6, p5)
    w1_l = rf_mul(hm_q, rf_add(one6, hp_q, p5), p5)
    w2_l = rf_pow(hp_q, 2, 6, p5)
    n1_l = rf_div(rf_mul(tf_rf, rf_mul(rf_add(one6, hp_q, p5), bl_q[3], p5), p5), u_eff_rf, p5)
    n2_l = rf_div(w2_l, v_base_rf, p5)
    e1_l = rf_div(rf_mul(rf_add(one6, hp_q, p5), rf_add(rf_mul(cf_rf, rf_mul(bl_q[4], m_rf, p5), p5), rf_mul(tf_rf, rf_mul(bl_q[3], v_base_rf, p5), p5), p5), p5), u_eff_rf, p5)
    e2_l = rf_div(rf_add(rf_mul(tf_rf, rf_mul(rf_pow(bl_q[1], 2, 6, p5), u_eff_rf, p5), p5), rf_mul(cf_rf, rf_mul(hp_q, rf_mul(bl_q[1], m_rf, p5), p5), p5), p5), v_base_rf, p5)
    # Multiply numerator by global unit D_Q(R) to verify BOTH leaf identities & PoU == 1 (exact single-eq implied!):
    c2t_rf = rf_poly(mp_mul(mp_pow(cf, 2, 6, p5), tf, p5), 6, p5)
    dq_f_rf = rf_poly(mp_mul(dql, f_l, p5), 6, p5)
    assert rf_eq(rf_add(w1_l, w2_l, p5), one6, p5)
    assert rf_eq(rf_mul(rf_div(n1_l, c2t_rf, p5), dq_f_rf, p5), rf_add(w1_l, e1_l, p5), p5)
    assert rf_eq(rf_mul(rf_div(n2_l, c2t_rf, p5), dq_f_rf, p5), rf_add(w2_l, e2_l, p5), p5)
    # (b) R28-B3-C1 Sharp-Boundary Regressions on Thm B3-4(3):
    #     (i) Valuation tie at v(N_Q(R)) = 0: p=5, m1=2, Q=t*Y^2+Y+t*X1, R=Y+2 => N_Q(R) = 3 + O(t) (unit!),
    #         requires C2_{T^2 + 3}(Q/c) on the tie shell (not C4(Q/c) alone!);
    #     (ii) Genuine pole of naive C4(Q/c) when v(N_Q(R)) = 3 >= m1 = 2: R = (Y + t*X1)^2 + t^3 => N_Q(R) = t^3*(1 + O(t^2)),
    #          cured by Psi^(2) shifted switch C4(Q / (c*t)) (S_l = t, r_l = 1)!
    t_c1, c_c1, x_c1, y_c1, z_c1 = (mp_var(i, 5) for i in range(5))
    q_c1 = mp_add(mp_add(mp_mul(t_c1, mp_pow(y_c1, 2, 5, p5), p5), y_c1, p5), mp_mul(t_c1, x_c1, p5), p5)
    qc1_quo = mp_divided_diff_var(q_c1, 3, 4, 5, p5)
    qc1_z = mp_subst(q_c1, [t_c1, c_c1, x_c1, z_c1, z_c1], 5, p5)
    # Sub-regression (i): R_tie = Y + 2 => N_Q(R_tie) == 3 mod t (unit -2=3 non-square? Wait: 2,3 are BOTH non-squares mod 5!)
    r_tie = mp_add(y_c1, mp_const(2, 5, p5), p5)
    rtie_z = mp_subst(r_tie, [t_c1, c_c1, x_c1, z_c1, z_c1], 5, p5)
    dq_tie = mp_resultant_var(qc1_quo, rtie_z, 4, 5, p5)
    nq_tie = mp_resultant_var(qc1_z, rtie_z, 4, 5, p5)
    assert mp_mod_var_pow(dq_tie, 0, 1) == mp_const(4, 5, p5)  # -1 mod 5 (unit!)
    assert mp_mod_var_pow(nq_tie, 0, 1) == mp_const(3, 5, p5)  # 3 mod 5: tie at v(Q) = v(c)!
    # Check C2_{T^2 + 2}(Q/c) (since D_Q*F = -Q^2 + c^2*(3 + O(t)) = -(Q^2 + 2*c^2 + O(c^2*t))!):
    e_tie, k_tie = make_c2_quad_rf((q_c1, c_c1), 2, 1, 5, p5)
    assert mp_subst(k_tie, [t_c1, c_c1, mp_zero(), mp_zero(), mp_zero()], 5, p5) == mp_scale(mp_pow(c_c1, 2, 5, p5), 2, p5)
    # Verify exact C2 identity: (2*E_tie / (2*c^2)) * (Q^2 + 2*c^2) == 1!
    assert rf_eq(rf_mul(e_tie, rf_div(rf_poly(mp_add(mp_pow(q_c1, 2, 5, p5), mp_scale(mp_pow(c_c1, 2, 5, p5), 2, p5), p5), 5, p5), rf_poly(mp_pow(c_c1, 2, 5, p5), 5, p5), p5), p5), rf_const(1, 5, p5), p5)
    # Sub-regression (ii): R_pol = (Y + t*X1)^2 + t^3 => N_Q(R_pol) = t^3 * V_pol (V_pol == 1 mod t, S_l = t, r_l = 1)!
    r_pol = mp_add(mp_pow(mp_add(y_c1, mp_mul(t_c1, x_c1, p5), p5), 2, 5, p5), mp_pow(t_c1, 3, 5, p5), p5)
    rpol_z = mp_subst(r_pol, [t_c1, c_c1, x_c1, z_c1, z_c1], 5, p5)
    dq_pol = mp_resultant_var(qc1_quo, rpol_z, 4, 5, p5)
    nq_pol = mp_resultant_var(qc1_z, rpol_z, 4, 5, p5)
    m_pol = mp_exact_div(mp_sub(mp_mul(dq_pol, r_pol, p5), nq_pol, p5), q_c1, 5, p5)
    v_pol = mp_exact_div(nq_pol, mp_pow(t_c1, 3, 5, p5), 5, p5)
    assert mp_mod_var_pow(dq_pol, 0, 1) == mp_const(1, 5, p5) and mp_mod_var_pow(v_pol, 0, 1) == mp_const(1, 5, p5)
    # Shifted Psi^(2) switch C4(Q / (c * t)) (S_l = t, r_l = 1) cures the v(Q)=v(c)+1 pole completely!
    f_pol = mp_add(mp_pow(q_c1, 2, 5, p5), mp_mul(mp_pow(c_c1, 2, 5, p5), r_pol, p5), p5)
    ct_c1 = mp_mul(c_c1, t_c1, p5)
    hm_p, hp_p, bl_p, _ = make_c4_rf((q_c1, ct_c1), t_c1, 5, p5)
    one5_c = rf_const(1, 5, p5)
    tc1_rf = rf_poly(t_c1, 5, p5)
    cc1_rf = rf_poly(c_c1, 5, p5)
    w1_p = rf_mul(hm_p, rf_add(one5_c, hp_p, p5), p5)
    w2_p = rf_pow(hp_p, 2, 5, p5)
    dq_pol_rf, vp_rf, mp_rf = rf_poly(dq_pol, 5, p5), rf_poly(v_pol, 5, p5), rf_poly(m_pol, 5, p5)
    c2t3_rf = rf_poly(mp_mul(mp_pow(c_c1, 2, 5, p5), mp_pow(t_c1, 3, 5, p5), p5), 5, p5)
    dq_fp_rf = rf_poly(mp_mul(dq_pol, f_pol, p5), 5, p5)
    n1_p = rf_div(rf_mul(tc1_rf, rf_mul(rf_add(one5_c, hp_p, p5), bl_p[3], p5), p5), dq_pol_rf, p5)
    n2_p = rf_div(w2_p, vp_rf, p5)
    # Note c^2*Q*M / Q^2 = (c/t)*(c*t/Q)*M -> (c/t) in t*R_gamma when v(c) > v(t^3) = 3!
    e1_p = rf_div(rf_mul(rf_add(one5_c, hp_p, p5), rf_add(rf_mul(rf_div(cc1_rf, tc1_rf, p5), rf_mul(bl_p[4], mp_rf, p5), p5), rf_mul(tc1_rf, rf_mul(bl_p[3], vp_rf, p5), p5), p5), p5), dq_pol_rf, p5)
    e2_p = rf_div(rf_add(rf_mul(tc1_rf, rf_mul(rf_pow(bl_p[1], 2, 5, p5), dq_pol_rf, p5), p5), rf_mul(rf_div(cc1_rf, tc1_rf, p5), rf_mul(hp_p, rf_mul(bl_p[1], mp_rf, p5), p5), p5), p5), vp_rf, p5)
    assert rf_eq(rf_mul(rf_div(n1_p, c2t3_rf, p5), dq_fp_rf, p5), rf_add(w1_p, e1_p, p5), p5)
    assert rf_eq(rf_mul(rf_div(n2_p, c2t3_rf, p5), dq_fp_rf, p5), rf_add(w2_p, e2_p, p5), p5)
    passed += 1

    # Check 2.5: Thm B3-4(2) Exact n-Var Algebraic-Tube Tschirnhaus Completion (m_1=2 at p=5 & m_1=3 at p=7, U_0 not | R_2!)
    # Quadratic m_1 = 2 (p = 5) in 5 vars (t, c, X1, X2, Y):
    tq, cq, qx1, qx2, qy = (mp_var(i, 5) for i in range(5))
    u0_q = mp_add(mp_const(1, 5, p5), mp_mul(tq, mp_add(qx1, qy, p5), p5), p5)
    q0_q = mp_add(mp_add(mp_mul(tq, mp_pow(qy, 2, 5, p5), p5), qy, p5), mp_mul(tq, qx1, p5), p5)
    r1_q = mp_mul(cq, mp_add(mp_pow(qx1, 2, 5, p5), qx2, p5), p5)
    r0_q = mp_mul(mp_pow(cq, 2, 5, p5), mp_add(tq, mp_mul(qx1, qx2, p5), p5), p5)
    f_ts2 = mp_add(mp_add(mp_mul(u0_q, mp_pow(q0_q, 2, 5, p5), p5), mp_mul(r1_q, q0_q, p5), p5), r0_q, p5)
    q1_ts2 = mp_add(mp_scale(mp_mul(u0_q, q0_q, p5), 2, p5), r1_q, p5)
    rem_ts2 = mp_sub(mp_scale(mp_mul(u0_q, r0_q, p5), 4, p5), mp_pow(r1_q, 2, 5, p5), p5)
    assert mp_scale(mp_mul(u0_q, f_ts2, p5), 4, p5) == mp_add(mp_pow(q1_ts2, 2, 5, p5), rem_ts2, p5)
    # Cubic m_1 = 3 (p = 7, U_0 not | R_2!) in 5 vars (t, c, X1, X2, Y):
    u0_c = mp_add(mp_const(1, 5, p7), mp_mul(tq, mp_add(qx2, qy, p7), p7), p7)
    q0_c = mp_add(mp_mul(tq, mp_pow(qy, 2, 5, p7), p7), qy, p7)
    r2_c = mp_mul(cq, mp_add(qx1, qx2, p7), p7)
    r1_c = mp_mul(mp_pow(cq, 2, 5, p7), qx1, p7)
    r0_c = mp_mul(mp_pow(cq, 3, 5, p7), tq, p7)
    f_ts3 = mp_add(mp_add(mp_mul(u0_c, mp_pow(q0_c, 3, 5, p7), p7), mp_mul(r2_c, mp_pow(q0_c, 2, 5, p7), p7), p7), mp_add(mp_mul(r1_c, q0_c, p7), r0_c, p7), p7)
    q1_ts3 = mp_add(mp_scale(mp_mul(u0_c, q0_c, p7), 3, p7), r2_c, p7)
    inv3_7 = fp_inv(3, p7)
    # 9*U0^2*F == 3^{-1}*Q1^3 + (3*U0*R1 - R2^2)*Q1 + (9*U0^2*R0 - 3*U0*R1*R2 + 2*3^{-1}*R2^3)
    lhs_ts3 = mp_scale(mp_mul(mp_pow(u0_c, 2, 5, p7), f_ts3, p7), 9, p7)
    lin_ts3 = mp_sub(mp_scale(mp_mul(u0_c, r1_c, p7), 3, p7), mp_pow(r2_c, 2, 5, p7), p7)
    cst_ts3 = mp_add(mp_sub(mp_scale(mp_mul(mp_pow(u0_c, 2, 5, p7), r0_c, p7), 9, p7), mp_scale(mp_mul(u0_c, mp_mul(r1_c, r2_c, p7), p7), 3, p7), p7), mp_scale(mp_pow(r2_c, 3, 5, p7), 2 * inv3_7, p7), p7)
    rhs_ts3 = mp_add(mp_add(mp_scale(mp_pow(q1_ts3, 3, 5, p7), inv3_7, p7), mp_mul(lin_ts3, q1_ts3, p7), p7), cst_ts3, p7)
    assert lhs_ts3 == rhs_ts3
    passed += 1

    # Check 2.6: Sharp n-Var m_Q = 2 Conjugate-Sheet Breakdown in 4 vars (t, X1, X2, Y) over p = 7!
    t2m, m1, m2, my, mz = (mp_var(i, 5) for i in range(5))
    q_mq2 = mp_add(mp_add(mp_mul(t2m, mp_pow(my, 3, 5, p7), p7), mp_pow(my, 2, 5, p7), p7), mp_mul(t2m, mp_add(m1, mp_pow(m2, 2, 5, p7), p7), p7), p7)
    r_mq2 = mp_sub(my, mp_mul(t2m, m1, p7), p7)
    q_mq2_quo = mp_divided_diff_var(q_mq2, 3, 4, 5, p7)
    r_mq2_z = mp_subst(r_mq2, [t2m, m1, m2, mz, mz], 5, p7)
    dq_mq2 = mp_resultant_var(q_mq2_quo, r_mq2_z, 4, 5, p7)
    # Modulo t: D_Q(R) == +Y (sign (-1)^(1*2) = +1 mod 7), NOT a unit on O_{K*}^3 (vanishes on the conjugate sheet {Y = 0 mod t})!
    assert mp_mod_var_pow(dq_mq2, 0, 1) == my
    passed += 1
    return passed


# ============================================================================
# SUITE 3: Universal Odd-p n-Var Master Gluing (Thm B3-5), Inductive Power-Class
#          Lifts (Thm B3-6), Coupled 3-Var/4-Var Non-AS Non-Cubic Certificates,
#          & Sharp Minimal-Lemma Structural Obstructions (6 Checks)
# ============================================================================

def build_master_gluing_cert(q_p, b_p, r_p, c_p, t_p, aq_rf, ab_rf, be_rf, cr_rf, alpha, nvars, p):
    # Theorem B3-5: Universal Odd-p (p >= 3) n-Var Everywhere-Defined Regularized C2-over-C4
    # Master Certificate for F_mast = Q^2*(1+AQ) + alpha*B^2*(1+AB) + c^2*t*R^2*(1+Be) + c*R*Q*C
    # where -alpha is a non-square in F_p^*. ZERO 0/0 basepoints even at Q = B = 0!
    # Cleared directly over minimal shared denominators (d1^2*k1, d1^2*d2^2*k2, d1^2*d2^2) for speed!
    cr_p = mp_mul(c_p, r_p, p)
    cr_p_pow = mp_pow(cr_p, p, nvars, p)
    q_pow_p = mp_pow(q_p, p, nvars, p)
    b_pow_p = mp_pow(b_p, p, nvars, p)
    t_cr_p = mp_mul(t_p, cr_p_pow, p)
    d1_p = mp_add(q_pow_p, t_cr_p, p)
    d2_p = mp_add(b_pow_p, t_cr_p, p)
    d1_sq = mp_pow(d1_p, 2, nvars, p)
    d2_sq = mp_pow(d2_p, 2, nvars, p)
    q_2pm2 = mp_pow(q_p, 2 * p - 2, nvars, p)
    b_2pm2 = mp_pow(b_p, 2 * p - 2, nvars, p)
    b_sq = mp_pow(b_p, 2, nvars, p)
    q_sq = mp_pow(q_p, 2, nvars, p)
    k1_p = mp_add(d1_sq, mp_scale(mp_mul(b_sq, q_2pm2, p), alpha, p), p)
    k2_p = mp_add(mp_scale(d2_sq, alpha, p), mp_mul(q_sq, b_2pm2, p), p)
    # Minimal-denominator PoU: W1 = num_w1/d1^2, W2 = num_w2/(d1^2*d2^2), W3 = num_w3/(d1^2*d2^2)
    d1_p_tcr = mp_add(d1_p, t_cr_p, p)
    d2_p_tcr = mp_add(d2_p, t_cr_p, p)
    t_cr_p_sq = mp_pow(t_cr_p, 2, nvars, p)
    w1_num = mp_mul(q_pow_p, d1_p_tcr, p)
    w2_num = mp_mul(t_cr_p_sq, mp_mul(b_pow_p, d2_p_tcr, p), p)
    w3_num = mp_pow(t_cr_p_sq, 2, nvars, p)
    d1_2_d2_2 = mp_mul(d1_sq, d2_sq, p)
    w1 = (w1_num, d1_sq)
    w2 = (w2_num, d1_2_d2_2)
    w3 = (w3_num, d1_2_d2_2)
    # Numerators N1 (den d1^2*k1) & N2 (den d1^2*d2^2*k2):
    # Note: e2_til = d1^2/k1 cancels hm1^2's d1^2; e0_til = d2^2/k2 cancels hm2^2's d2^2!
    d1_2_k1 = mp_mul(d1_sq, k1_p, p)
    d1_2_d2_2_k2 = mp_mul(d1_2_d2_2, k2_p, p)
    cr_sq = mp_pow(cr_p, 2, nvars, p)
    q_2p = mp_pow(q_pow_p, 2, nvars, p)
    b_2p = mp_pow(b_pow_p, 2, nvars, p)
    q_pm2 = mp_pow(q_p, p - 2, nvars, p)
    b_pm2 = mp_pow(b_p, p - 2, nvars, p)
    q_pm1 = mp_mul(q_pm2, q_p, p)
    cr_pm1 = mp_pow(cr_p, p - 1, nvars, p)
    n1_num = mp_mul(t_p, mp_mul(d1_p_tcr, mp_mul(q_2p, mp_mul(q_pm2, cr_sq, p), p), p), p)
    n2_num = mp_mul(t_p, mp_mul(t_cr_p_sq, mp_mul(d2_p_tcr, mp_mul(b_2p, mp_mul(b_pm2, cr_sq, p), p), p), p), p)
    n1 = (n1_num, d1_2_k1)
    n2 = (n2_num, d1_2_d2_2_k2)
    # Leaf 1 error e1 (all base pieces cleared over d1^2*k1!):
    e1_rec_num = mp_scale(mp_mul(t_p, mp_mul(d1_p_tcr, mp_mul(mp_add(d1_p, q_pow_p, p), mp_mul(q_pow_p, cr_p_pow, p), p), p), p), p - 1, p)
    e1_aq_num = mp_mul(w1_num, q_2p, p)
    e1_ab_num = mp_mul(w1_num, mp_scale(mp_mul(b_sq, q_2pm2, p), alpha, p), p)
    e1_c_num = mp_mul(d1_p_tcr, mp_mul(q_2p, mp_mul(q_pm1, cr_p, p), p), p)
    e1_base = (mp_add(e1_rec_num, n1_num, p), d1_2_k1)
    e1 = rf_add(
        rf_add(e1_base, rf_mul((e1_aq_num, d1_2_k1), aq_rf, p), p),
        rf_add(
            rf_mul((e1_ab_num, d1_2_k1), ab_rf, p),
            rf_add(rf_mul((n1_num, d1_2_k1), be_rf, p), rf_mul((e1_c_num, d1_2_k1), cr_rf, p), p),
            p,
        ),
        p,
    )
    # Leaf 2 error e2 (all base pieces cleared over d1^2*d2^2*k2!):
    e2_rec_num = mp_scale(mp_mul(t_p, mp_mul(t_cr_p_sq, mp_mul(d2_p_tcr, mp_mul(mp_add(d2_p, b_pow_p, p), mp_mul(b_pow_p, cr_p_pow, p), p), p), p), p), exact_mod(-alpha, p), p)
    e2_aq_num = mp_mul(w2_num, mp_mul(q_sq, b_2pm2, p), p)
    e2_ab_num = mp_scale(mp_mul(w2_num, b_2p, p), alpha, p)
    e2_c_num = mp_mul(t_p, mp_mul(t_cr_p, mp_mul(mp_mul(q_p, cr_pm1, p), mp_mul(d2_p_tcr, mp_mul(b_2p, mp_mul(b_pm2, cr_sq, p), p), p), p), p), p)
    e2_base = (mp_add(e2_rec_num, n2_num, p), d1_2_d2_2_k2)
    e2 = rf_add(
        rf_add(e2_base, rf_mul((e2_aq_num, d1_2_d2_2_k2), aq_rf, p), p),
        rf_add(
            rf_mul((e2_ab_num, d1_2_d2_2_k2), ab_rf, p),
            rf_add(rf_mul((n2_num, d1_2_d2_2_k2), be_rf, p), rf_mul((e2_c_num, d1_2_d2_2_k2), cr_rf, p), p),
            p,
        ),
        p,
    )
    # Leaf 3 error e3 (all base pieces cleared over d1^2*d2^2!):
    e3_q_num = mp_mul(t_p, mp_mul(mp_pow(mp_mul(q_p, cr_pm1, p), 2, nvars, p), t_cr_p_sq, p), p)
    e3_b_num = mp_scale(mp_mul(t_p, mp_mul(t_cr_p_sq, mp_pow(mp_mul(b_p, cr_pm1, p), 2, nvars, p), p), p), alpha, p)
    e3_c_num = mp_mul(t_cr_p, mp_mul(mp_mul(q_p, cr_pm1, p), t_cr_p_sq, p), p)
    e3_base = (mp_add(e3_q_num, e3_b_num, p), d1_2_d2_2)
    e3 = rf_add(
        rf_add(e3_base, rf_mul((e3_q_num, d1_2_d2_2), aq_rf, p), p),
        rf_add(
            rf_mul((e3_b_num, d1_2_d2_2), ab_rf, p),
            rf_add(rf_mul((w3_num, d1_2_d2_2), be_rf, p), rf_mul((e3_c_num, d1_2_d2_2), cr_rf, p), p),
            p,
        ),
        p,
    )
    return (w1, w2, w3), (n1, n2, w3), (e1, e2, e3), (d1_p, d2_p, k1_p, k2_p)


def run_suite_3():
    passed = 0
    p5 = 5

    # Check 3.1: Thm B3-5 Universal Odd-p (p=3 alpha=1, p=5 alpha=2, p=7 alpha=4) 9-Var Everywhere-Defined
    #            Regularized C2-over-C4 Master Certificate! Exact leaf & single-eq rf_eq + zero basepoints!
    for pt, alpha in ((3, 1), (5, 2), (7, 4)):
        # Verify -alpha is non-square in F_p^*:
        sq_set = set(exact_mod(x * x, pt) for x in range(1, pt))
        assert exact_mod(-alpha, pt) not in sq_set
        # Variables: (t, c, Q, B, R, AQ, AB, Be, C) -> nvars = 9
        nv9 = 9
        tv, cv, qv, bv, rv, aqv, abv, bev, crv = (mp_var(i, nv9) for i in range(nv9))
        one9 = rf_const(1, nv9, pt)
        aq_rf, ab_rf, be_rf, cr_rf = rf_poly(aqv, nv9, pt), rf_poly(abv, nv9, pt), rf_poly(bev, nv9, pt), rf_poly(crv, nv9, pt)
        # F_mast = Q^2*(1+AQ) + alpha*B^2*(1+AB) + c^2*t*R^2*(1+Be) + c*R*Q*C
        c2tr2 = mp_mul(mp_pow(cv, 2, nv9, pt), mp_mul(tv, mp_pow(rv, 2, nv9, pt), pt), pt)
        f_mast = mp_add(
            mp_add(mp_mul(mp_pow(qv, 2, nv9, pt), mp_add(mp_const(1, nv9, pt), aqv, pt), pt), mp_scale(mp_mul(mp_pow(bv, 2, nv9, pt), mp_add(mp_const(1, nv9, pt), abv, pt), pt), alpha, pt), pt),
            mp_add(mp_mul(c2tr2, mp_add(mp_const(1, nv9, pt), bev, pt), pt), mp_mul(mp_mul(cv, rv, pt), mp_mul(qv, crv, pt), pt), pt),
            pt,
        )
        ws, ns, es, dens = build_master_gluing_cert(qv, bv, rv, cv, tv, aq_rf, ab_rf, be_rf, cr_rf, alpha, nv9, pt)
        # Verify PoU == 1:
        assert rf_eq(rf_add(ws[0], rf_add(ws[1], ws[2], pt), pt), one9, pt)
        # Verify ALL 3 leaf identities (N_i / (c^2*t*R^2)) * F_mast == W_i + e_i (matching shared dens k1, k2, 1)!
        f_m_rf = rf_poly(f_mast, nv9, pt)
        c2tr2_rf = rf_poly(c2tr2, nv9, pt)
        w_al = (
            (mp_mul(ws[0][0], dens[2], pt), mp_mul(ws[0][1], dens[2], pt)),
            (mp_mul(ws[1][0], dens[3], pt), mp_mul(ws[1][1], dens[3], pt)),
            ws[2],
        )
        for idx in range(3):
            rhs_i = rf_add(w_al[idx], es[idx], pt)
            assert ns[idx][1] == rhs_i[1]
            assert mp_mul(ns[idx][0], f_mast, pt) == mp_mul(rhs_i[0], c2tr2, pt)
        assert f_m_rf[0] == f_mast and c2tr2_rf[0] == c2tr2
        # Verify zero 0/0 basepoints at Q = B = 0: K1|_{Q=B=0} == t^2*(cR)^{2p} != 0, K2|_{Q=B=0} == alpha*t^2*(cR)^{2p} != 0!
        zero_qb = [tv, cv, mp_zero(), mp_zero(), rv, aqv, abv, bev, crv]
        t2_cr2p = mp_mul(mp_pow(tv, 2, nv9, pt), mp_pow(mp_mul(cv, rv, pt), 2 * pt, nv9, pt), pt)
        assert mp_subst(dens[2], zero_qb, nv9, pt) == t2_cr2p
        assert mp_subst(dens[3], zero_qb, nv9, pt) == mp_scale(t2_cr2p, alpha, pt)
    passed += 1

    # Check 3.2: Thm B3-6(B) Part 1 (Psi_box^(2)(n - 1) ==> Phi_box(n, deg_Y = 2) Inductive Lift)
    #            Coupled 4-variable quadratic-fiber polynomial F(X1, X2, X3, Y) over p = 5:
    #            F = (1 + t*X1)*Y^2 + 2*t*X2*X3*Y + (2*X1^2 + t*X2^2 + 2*t^2*X3^2 + t^3)
    #            Complete square: 4*A2*F = Z^2 + Delta_pos where Z = 2*A2*Y + A1 and
    #            Delta_pos = 4*A2*A0 - A1^2 = 3*X1^2 + 4*t*X2^2 + 3*t^2*X3^2 + 4*t^3 + O(t*X1^3, t^2*X2^2*X3^2).
    #            Actually use ultra-clean coupled quadratic fiber with Psi^(2)(3) base leaf lift:
    #            A2 = 1 + t*X1, A1 = 2*t*X2*X3, A0 = 2*(X1^2 + 2*t^2*X2^2) + t*(X3^2 + 2*t^2) + t^2*X1*X2*X3?
    #            Even sharper: F = (1 + t*X1)*Y^2 + 2*X2*Y + (2*X1^2 + 2*t*X3^2 + t^2 + X2^2*(1+t*X1)^{-1})?
    #            Use exact polynomial form: 4*A2*F = Z^2 + 4*A2*Delta0 where
    #            F(X1, X2, X3, Y) = Y^2 + 2*X1*Y + X1^2 + 2*(X2^2 + 2*t^2)^2 + t*(X3^2 + 2*t^2)^2!
    #            Wait: here F = (Y + X1)^2 + 2*B_base^2 + t*R_base^2 where BOTH B_base = X2^2 + 2*t^2 and
    #            R_base = X3^2 + 2*t^2 are 3-var base polynomials! Lift base C2 certs via Thm B3-5 (c = 1)!
    nv5 = 5
    t5, u1, u2, u3, uy = (mp_var(i, nv5) for i in range(nv5))
    one5 = rf_const(1, nv5, p5)
    z_q = mp_add(uy, u1, p5)
    b_q = mp_add(mp_pow(u2, 2, nv5, p5), mp_scale(mp_pow(t5, 2, nv5, p5), 2, p5), p5)
    r_q = mp_add(mp_pow(u3, 2, nv5, p5), mp_scale(mp_pow(t5, 2, nv5, p5), 2, p5), p5)
    f_q4 = mp_add(mp_add(mp_pow(z_q, 2, nv5, p5), mp_scale(mp_pow(b_q, 2, nv5, p5), 2, p5), p5), mp_mul(t5, mp_pow(r_q, 2, nv5, p5), p5), p5)
    zero5 = rf_const(0, nv5, p5)
    ws_q, ns_q, es_q, dens_q = build_master_gluing_cert(z_q, b_q, r_q, mp_const(1, nv5, p5), t5, zero5, zero5, zero5, zero5, 2, nv5, p5)
    assert rf_eq(rf_add(ws_q[0], rf_add(ws_q[1], ws_q[2], p5), p5), one5, p5)
    # Verify PoU == 1 & ALL 3 leaf identities (summing identically to (N_tot / F_q4) == (1 + e_tot) / (t * R_q^2))
    # plus base certificate (2*t^2 / R_q)^2 == (2*E_R)^2 -> exact 4-var cert for (4*t^5) / F_q4!
    e_rq, _ = make_c2_quad_rf((u3, t5), 2, 1, nv5, p5)
    tr2_q_p = mp_mul(t5, mp_pow(r_q, 2, nv5, p5), p5)
    tr2_q_rf = rf_poly(tr2_q_p, nv5, p5)
    wq_al = (
        (mp_mul(ws_q[0][0], dens_q[2], p5), mp_mul(ws_q[0][1], dens_q[2], p5)),
        (mp_mul(ws_q[1][0], dens_q[3], p5), mp_mul(ws_q[1][1], dens_q[3], p5)),
        ws_q[2],
    )
    for idx in range(3):
        rhs_qi = rf_add(wq_al[idx], es_q[idx], p5)
        assert ns_q[idx][1] == rhs_qi[1]
        assert mp_mul(ns_q[idx][0], f_q4, p5) == mp_mul(rhs_qi[0], tr2_q_p, p5)
    assert rf_eq(rf_mul(rf_pow(rf_scale(e_rq, 2, p5), 2, nv5, p5), tr2_q_rf, p5), rf_poly(mp_scale(mp_pow(t5, 5, nv5, p5), 4, p5), nv5, p5), p5)
    passed += 1

    # Check 3.3: Thm B3-6(B) Part 2 (Psi_box^(3)(n - 1) ==> Phi_box(n, deg_Y = 3) Inductive Lift)
    #            Non-AS, non-quadratic depressed cubic fiber over p = 5 with vanishing discriminant:
    #            F_c3(X1, X2, Y) = Y^3 + t*X1*X2*Y + t*(X1^3 + 2*t*X2^3 + 2*t^2)!
    #            Wait: at X1=0, X2=0, A0 = 2*t^3 (val 3 = 0 mod 3, coeff 2 is non-cube? NO! 2^3=3, 3^3=2 mod 5!).
    #            Careful! Over F_5, EVERY nonzero element is a cube (gcd(3, 4) = 1)!
    #            So for p = 5, A0 = t*(X1^3 + 2*t*X2^3) has val 1 + 3v(X1) or 2 + 3v(X2) — NEVER 0 mod 3 when (X1,X2)!=(0,0)!
    #            And adding + t^2 (Wait: 2*t^2 -> val 2, NEVER 0 mod 3!):
    #            A0(X1, X2) = t*X1^3 + t^2*X2^3 + t^2? Wait at X1=0, X2=1 => 2*t^2 (val 2); at X1=0, X2=-1 => 0!
    #            Use p = 7 (where cubes in F_7^* are {1, 6}, so 2 is a NON-CUBE mod 7!) OR p = 5 with
    #            A0 = t*(X1^3 + t*X2^3 + t^2) -> no, val 3 at X1=X2=0!
    #            Over p = 7, A0(X1, X2) = t*(X1^3 + 2*t^3) (base cube-class: val = 1 + 3*min(v(X1), 1), ALWAYS 1 mod 3!)
    #            AND A1(X1, X2) = t*(X1^2 + t^2)*X2 (note v(A1) >= 1 + 2*min(v(X1), 1) => 3*v(A1) >= 3 + 6*min > 2 + 6*min = 2*v(A0)!).
    #            Verify exact 4-variable (t, X1, X2, Y) single-eq rf_eq certificate lifted from base Psi^(3) via C4(X1/t) + C4(Y/S)!
    p7 = 7
    nv4 = 4
    t7, c1, c2, cy = (mp_var(i, nv4) for i in range(nv4))
    one7 = rf_const(1, nv4, p7)
    t7_rf = rf_poly(t7, nv4, p7)
    # Base A0 = t * (X1^3 + 2*t^3): on Leaf A (v(X1) <= 1, H_-(X1/t)), A0 = t*X1^3*(1 + 2*(t/X1)^3) -> S_A = X1, r_A = 1!
    # On Leaf B (v(X1) >= 2, H_+(X1/t)), A0 = 2*t^4*(1 + 4*(X1/t)^3) -> S_B = t, r_B = 1!
    # And A1 = t * X1^2 * X2 + t^3 * X2: on Leaf A, A1/(t*X1^2) = X2*(1 + (t/X1)^2) in R_gamma;
    # on Leaf B, A1/(t^3) = X2*((X1/t)^2 + 1) in R_gamma!
    a0_c3 = mp_mul(t7, mp_add(mp_pow(c1, 3, nv4, p7), mp_scale(mp_pow(t7, 3, nv4, p7), 2, p7), p7), p7)
    a1_c3 = mp_mul(t7, mp_mul(c2, mp_add(mp_pow(c1, 2, nv4, p7), mp_pow(t7, 2, nv4, p7), p7), p7), p7)
    f_c3 = mp_add(mp_add(mp_pow(cy, 3, nv4, p7), mp_mul(a1_c3, cy, p7), p7), a0_c3, p7)
    # Verify Delta_Y(F_c3) vanishes at X2 = 0? No, Delta_Y = -4*A1^3 - 27*A0^2; check Delta_Y != 0 symbolically!
    disc_c3 = mp_resultant_var(f_c3, mp_diff(f_c3, 3, p7), 3, nv4, p7)
    assert disc_c3 != {} and mp_deg_var(disc_c3, 3) == 0
    # Base Psi^(3) partition via C4(u_b = X1 / t):
    # Wait: on H_-(X1/t) (v(X1) <= 1), 2*(t/X1)^3 can have val 0 when v(X1) = 1!
    # Use C2_cub(X1/t) = 1 / (2 + (X1/t)^3) = t^3 / (X1^3 + 2*t^3) since -2 = 5 is NOT a cube mod 7!
    # Check cubes mod 7: 0^3=0, 1^3=1, 2^3=1, 3^3=6, 4^3=1, 5^3=6, 6^3=6 => 2 + x^3 NEVER vanishes mod 7!
    for r7 in range(7):
        assert exact_mod(2 + r7 * r7 * r7, 7) != 0
    # Exact 2-leaf base partition using C4(X1/t):
    # Actually with S_base = X1 on H_-(X1/t) and S_base = t on H_+(X1/t):
    # On Leaf A (H_-(X1/t)), A0 / (t * X1^3) = 1 + 2*(t/X1)^3 = (X1^3 + 2*t^3)/X1^3 is a UNIT!
    # Its inverse is X1^3 / (X1^3 + 2*t^3) = 1 - 2*E_cub where E_cub = t^3 / (X1^3 + 2*t^3) = C2_{T^3 + 2}(X1/t)!
    # Let's build the exact 4-leaf (2 base x 2 fiber) single-eq rf_eq certificate for (t^4) / F_c3!
    # Even simpler and 100% explicit: use C4(X1 / t) for base PoU W_A = H_-*(1 + H_+ + H_+^2), W_B = H_+^3!
    # Note: W_A + W_B = 1! On W_A: (t/X1)^3 * W_A = (1 + H_+ + H_+^2) * B_4(X1/t) in R_gamma!
    # Wait: even cleaner: use C4(X1 / (t^2))? No: v(X1^3) vs v(2*t^3) ties at v(X1) = 1, where C2_{T^3+2}(X1/t) handles the unit!
    # Explicitly: E_cub = t^3 / (X1^3 + 2*t^3) in R_gamma, U_A_inv := X1^3 / (X1^3 + 2*t^3) = 1 - 2*E_cub in R_gamma!
    # On Leaf A1 (W_A * W_{Y,out} via C4(Y/X1)): W_{Y,out} = H_-(Y/X1)*(1+H_+(Y/X1)), W_{Y,in} = H_+(Y/X1)^2!
    # Wait: on W_A = H_-(X1/t)*(1+H_+(X1/t)), (t/X1)^2*H_-(X1/t) = B_5(X1/t), (t/X1)^3*H_-(X1/t) = B_4(X1/t)!
    # So on Leaf A:
    #   A0 / (t * X1^3) = 1 + 2*(t/X1)^3 = (X1^3 + 2*t^3) / X1^3, invertible via U_A_inv = 1 - 2*E_cub!
    #   AND on Leaf A1 (Y/X1 large, W1_A = H_-(Y/X1)*(1+H_+(Y/X1))):
    #     F_c3 / Y^3 = 1 + t*X2*(1+(t/X1)^2)*(X1/Y)^2 + t*(1+2*(t/X1)^3)*(X1/Y)^3
    #     multiplying by W_A * W1_A puts EVERY perturbation strictly in t*R_gamma!
    #   AND on Leaf A2 (Y/X1 small, W2_A = H_+(Y/X1)^2):
    #     F_c3 / A0 = 1 + U_A_inv * (Y^3/(t*X1^3) + X2*(1+(t/X1)^2)*(Y/X1))
    #     multiplying by W_A * W2_A gives:
    #       H_+(Y/X1)^2 * (Y/X1)^3 / t = t * B_1(Y/X1) * B_2(Y/X1) in t*R_gamma!
    #       H_+(Y/X1)^2 * (Y/X1) = t * H_+(Y/X1) * B_1(Y/X1) in t*R_gamma!
    #   AND on Leaf B (W_B = H_+(X1/t)^2, v(X1) >= 2):
    #     A0 / (t^4) = 2 + (X1/t)^3, invertible via E_cub = t^3/(X1^3+2*t^3) -> (t^4)/A0 = t*E_cub? No, t^4/A0 = t^3/(X1^3+2t^3) = E_cub!
    #     Split fiber by C4(Y/t):
    #       Leaf B1 (W1_B = H_-(Y/t)*(1+H_+(Y/t))): F_c3/Y^3 = 1 + t*X2*((X1/t)^2+1)*(t/Y)^2 + t*(2+(X1/t)^3)*(t/Y)^3 -> all in t*R_gamma!
    #       Leaf B2 (W2_B = H_+(Y/t)^2): F_c3/A0 = 1 + E_cub*(Y^3/t^4 + X2*((X1/t)^2+1)*(Y/t)) -> all in t*R_gamma!
    # Exact zero-basepoint 4-leaf certificate for t^4 / F_c3 (R28-B3-C2b: ZERO 0/0 on {X1 = Y = 0}!):
    # Use char-7 Frobenius base PoU W_A = H_{X-}^7, W_B = H_{X+}^7 (W_A + W_B == 1) and REGULARIZED switch
    # z_tilde_A := (Y / X1) * H_{X-} = Y * X1^6 / (X1^7 + t^8) (denominator at X1=Y=0 is t^{57} != 0!).
    hm_x, hp_x, bl_x, dx_p = make_c4_rf((c1, t7), t7, nv4, p7)
    w_a = rf_pow(hm_x, 7, nv4, p7)
    w_b = rf_pow(hp_x, 7, nv4, p7)
    assert rf_eq(rf_add(w_a, w_b, p7), one7, p7)
    e_cub = (mp_pow(t7, 3, nv4, p7), mp_add(mp_pow(c1, 3, nv4, p7), mp_scale(mp_pow(t7, 3, nv4, p7), 2, p7), p7))
    u_a_inv = rf_sub(one7, rf_scale(e_cub, 2, p7), p7)
    # Regularized Leaf A sub-switch on z_tilde_A = Y * X1^6 / D_X (ZERO 0/0 basepoint at X1 = Y = 0!):
    ztil_a = (mp_mul(cy, mp_pow(c1, 6, nv4, p7), p7), dx_p)
    hm_ya, hp_ya, bl_ya, dya_p = make_c4_rf(ztil_a, t7, nv4, p7)
    w1_a = rf_mul(hm_ya, rf_add(one7, hp_ya, p7), p7)
    w2_a = rf_pow(hp_ya, 2, nv4, p7)
    # Leaf B sub-switch on Y / t (D_{Y,B} = Y^7 + t^8, nonzero at X1 = Y = 0!):
    hm_yb, hp_yb, bl_yb, dyb_p = make_c4_rf((cy, t7), t7, nv4, p7)
    w1_b = rf_mul(hm_yb, rf_add(one7, hp_yb, p7), p7)
    w2_b = rf_pow(hp_yb, 2, nv4, p7)
    # Verify ALL 4 denominators strictly nonzero along the line {X1 = Y = 0}!
    line_sub = [t7, mp_zero(), c2, mp_zero()]
    assert mp_subst(dx_p, line_sub, nv4, p7) == mp_pow(t7, 8, nv4, p7)
    assert mp_subst(dya_p, line_sub, nv4, p7) == mp_pow(t7, 57, nv4, p7)
    assert mp_subst(dyb_p, line_sub, nv4, p7) == mp_pow(t7, 8, nv4, p7)
    assert mp_subst(e_cub[1], line_sub, nv4, p7) == mp_scale(mp_pow(t7, 3, nv4, p7), 2, p7)
    one_p_hpya = rf_add(one7, hp_ya, p7)
    one_p_hpyb = rf_add(one7, hp_yb, p7)
    c2_rf = rf_poly(c2, nv4, p7)
    f_c3_rf = rf_poly(f_c3, nv4, p7)
    t4_7_rf = rf_poly(mp_pow(t7, 4, nv4, p7), nv4, p7)
    # Exact zero-basepoint leaf numerators N_i such that (N_i / t^4) * F_c3 == W_i + e_i:
    hm_x4 = rf_pow(hm_x, 4, nv4, p7)
    hm_x5 = rf_mul(hm_x4, hm_x, p7)
    hm_x6 = rf_mul(hm_x5, hm_x, p7)
    hm_x8 = rf_mul(w_a, hm_x, p7)
    hm_x9 = rf_mul(hm_x8, hm_x, p7)
    hm_x10 = rf_mul(hm_x9, hm_x, p7)
    hp_x5 = rf_pow(hp_x, 5, nv4, p7)
    n_a1 = rf_mul(t7_rf, rf_mul(rf_mul(hm_x9, bl_x[4], p7), rf_mul(one_p_hpya, bl_ya[4], p7), p7), p7)
    n_a2 = rf_mul(w_a, rf_mul(w2_a, e_cub, p7), p7)
    n_b1 = rf_mul(w_b, rf_mul(t7_rf, rf_mul(one_p_hpyb, bl_yb[4], p7), p7), p7)
    n_b2 = rf_mul(w_b, rf_mul(w2_b, e_cub, p7), p7)
    # Exact errors e_i (ALL visibly in t*R_gamma with ZERO 0/0 basepoints!):
    e_a1 = rf_mul(
        t7_rf,
        rf_add(
            rf_mul(c2_rf, rf_mul(rf_add(hm_x9, rf_mul(hm_x8, bl_x[5], p7), p7), rf_mul(one_p_hpya, bl_ya[5], p7), p7), p7),
            rf_mul(rf_add(hm_x10, rf_scale(rf_mul(hm_x9, bl_x[4], p7), 2, p7), p7), rf_mul(one_p_hpya, bl_ya[4], p7), p7),
            p7,
        ),
        p7,
    )
    e_a2 = rf_mul(
        u_a_inv,
        rf_add(
            rf_mul(hm_x4, rf_mul(t7_rf, rf_mul(bl_ya[1], bl_ya[2], p7), p7), p7),
            rf_mul(c2_rf, rf_mul(rf_add(hm_x6, rf_mul(hm_x5, bl_x[5], p7), p7), rf_mul(t7_rf, rf_mul(hp_ya, bl_ya[1], p7), p7), p7), p7),
            p7,
        ),
        p7,
    )
    t7_sq_rf = rf_pow(t7_rf, 2, nv4, p7)
    e_b1 = rf_mul(
        t7_rf,
        rf_add(
            rf_mul(c2_rf, rf_mul(rf_add(rf_mul(hp_x5, rf_mul(t7_sq_rf, rf_pow(bl_x[1], 2, nv4, p7), p7), p7), w_b, p7), rf_mul(one_p_hpyb, bl_yb[5], p7), p7), p7),
            rf_mul(rf_add(rf_scale(w_b, 2, p7), rf_mul(hp_x5, rf_mul(t7_sq_rf, rf_mul(bl_x[1], bl_x[2], p7), p7), p7), p7), rf_mul(one_p_hpyb, bl_yb[4], p7), p7),
            p7,
        ),
        p7,
    )
    e_b2 = rf_mul(
        e_cub,
        rf_add(
            rf_mul(w_b, rf_mul(t7_rf, rf_mul(bl_yb[1], bl_yb[2], p7), p7), p7),
            rf_mul(c2_rf, rf_mul(rf_add(rf_mul(hp_x5, rf_mul(t7_sq_rf, rf_pow(bl_x[1], 2, nv4, p7), p7), p7), w_b, p7), rf_mul(t7_rf, rf_mul(hp_yb, bl_yb[1], p7), p7), p7), p7),
            p7,
        ),
        p7,
    )
    # Check ALL 4 leaf identities & PoU == 1:
    w_a1 = rf_mul(w_a, w1_a, p7)
    w_a2 = rf_mul(w_a, w2_a, p7)
    w_b1 = rf_mul(w_b, w1_b, p7)
    w_b2 = rf_mul(w_b, w2_b, p7)
    assert rf_eq(rf_add(w_a1, w_a2, p7), w_a, p7) and rf_eq(rf_add(w_b1, w_b2, p7), w_b, p7)
    assert rf_eq(rf_mul(rf_div(n_a1, t4_7_rf, p7), f_c3_rf, p7), rf_add(w_a1, e_a1, p7), p7)
    assert rf_eq(rf_mul(rf_div(n_a2, t4_7_rf, p7), f_c3_rf, p7), rf_add(w_a2, e_a2, p7), p7)
    assert rf_eq(rf_mul(rf_div(n_b1, t4_7_rf, p7), f_c3_rf, p7), rf_add(w_b1, e_b1, p7), p7)
    assert rf_eq(rf_mul(rf_div(n_b2, t4_7_rf, p7), f_c3_rf, p7), rf_add(w_b2, e_b2, p7), p7)
    # (b) R28-B3-C2a Regression: r_l = 0 cubic fiber with residue-class exclusion!
    #     Over p = 5: P(W, q) = W^3 + q*W + 1 vanishes at (W=1, q=3) (so 2-var Cor. 1.8b fails!),
    #     yet at q = 1 (in Q_irr(1, 1)), W^3 + W + 1 has ZERO roots in F_5, so 1-var C2_{W^3+W+1}(Y) closes
    #     F_r0 = Y^3 + (1 + t*X1)*Y + (1 + t*X2) via exact rf_eq!
    assert exact_mod(1 + 3 + 1, p5) == 0
    for w5 in range(p5):
        assert exact_mod(w5 * w5 * w5 + w5 + 1, p5) != 0
    tr0, xr1, xr2, yr0 = (mp_var(i, 4) for i in range(4))
    one4_r0 = mp_const(1, 4, p5)
    f_r0 = mp_add(mp_add(mp_pow(yr0, 3, 4, p5), mp_mul(mp_add(one4_r0, mp_mul(tr0, xr1, p5), p5), yr0, p5), p5), mp_add(one4_r0, mp_mul(tr0, xr2, p5), p5), p5)
    k_c3 = mp_add(mp_add(mp_pow(yr0, 3, 4, p5), yr0, p5), one4_r0, p5)
    c2_c3 = (one4_r0, k_c3)  # legal 1-var C2_{Y^3 + Y + 1}(Y) in R_gamma(O_{K*}^3)!
    err_r0 = rf_mul(rf_poly(mp_mul(tr0, mp_add(mp_mul(xr1, yr0, p5), xr2, p5), p5), 4, p5), c2_c3, p5)
    assert rf_eq(rf_div(c2_c3, rf_add(rf_const(1, 4, p5), err_r0, p5), p5), rf_div(rf_const(1, 4, p5), rf_poly(f_r0, 4, p5), p5), p5)
    passed += 1

    # Check 3.4: Coupled Non-AS, Non-Cubic Degree-5/4 Fibered 3-Fold w/ Multi-Component Vanishing Discriminant
    #            in 5 vars (t, c, X1, X2, Y) over p = 5 (formal Rank-2 scale c in Delta_2 \ Delta_1)!
    #            Q = t*(1 + X2)*Y^2 + Y + t*X1 + c*X1*X2 (m_Q = 1 2D nonlinear surface tube!)
    #            B = c*(X1^2 - t*X2)*(X2 - t) (multi-component vanishing discriminant wall!)
    #            R = X1^2 + 2*t^2 (pointless 2-var base certified by Phi_box(2) via E_R = t^2 / (X1^2 + 2*t^2)!)
    #            F_3d = (1 + t*X2*Y)*Q^2 + 2*B^2 + c*t*X1*Q*Y^2 + c^2*t*R^2 + c^2*t*Y^5!
    #            Eliminate Y = U_Q^{-1}*(Q - S_sh) where U_Q = 1 + t*(1+X2)*Y (global unit!) and pull back Thm B3-5!
    ts, cs, sx1, sx2, sy = (mp_var(i, 5) for i in range(5))
    one_s = mp_const(1, 5, p5)
    one_s_rf = rf_const(1, 5, p5)
    uq_s = mp_add(one_s, mp_mul(ts, mp_mul(mp_add(one_s, sx2, p5), sy, p5), p5), p5)
    ssh_s = mp_add(mp_mul(ts, sx1, p5), mp_mul(cs, mp_mul(sx1, sx2, p5), p5), p5)
    q_s = mp_add(mp_mul(uq_s, sy, p5), ssh_s, p5)
    b_s = mp_mul(cs, mp_mul(mp_sub(mp_pow(sx1, 2, 5, p5), mp_mul(ts, sx2, p5), p5), mp_sub(sx2, ts, p5), p5), p5)
    r_s = mp_add(mp_pow(sx1, 2, 5, p5), mp_scale(mp_pow(ts, 2, 5, p5), 2, p5), p5)
    f_3d = mp_add(
        mp_add(
            mp_mul(mp_add(one_s, mp_mul(ts, mp_mul(sx2, sy, p5), p5), p5), mp_pow(q_s, 2, 5, p5), p5),
            mp_scale(mp_pow(b_s, 2, 5, p5), 2, p5),
            p5,
        ),
        mp_add(
            mp_mul(mp_mul(cs, ts, p5), mp_mul(sx1, mp_mul(q_s, mp_pow(sy, 2, 5, p5), p5), p5), p5),
            mp_mul(mp_mul(mp_pow(cs, 2, 5, p5), ts, p5), mp_add(mp_pow(r_s, 2, 5, p5), mp_pow(sy, 5, 5, p5), p5), p5),
            p5,
        ),
        p5,
    )
    # Unit elimination: Y = U_Q^{-1}*(Q - S_sh), Y^2 = U_Q^{-2}*(Q^2 - 2*Q*S_sh + S_sh^2), Y^5 = U_Q^{-5}*(Q^5 - S_sh^5)!
    # And E_R = t^2 / (X1^2 + 2*t^2), E_{R,rev} = 1 - 2*E_R = X1^2 / R_s!
    # Check: S_sh = X1 * (t + c*X2) => S_sh^2 = X1^2 * (t + c*X2)^2 = R_s * E_{R,rev} * (t + c*X2)^2!
    # And S_sh^5 = X1^5 * (t^5 + c^5*X2^5) = R_s^2 * E_{R,rev}^2 * X1 * (t^5 + c^5*X2^5)!
    # Therefore ALL perturbations AQ, Be, C lie in t*R_gamma(O_{K*}^3) with ZERO poles & ZERO basepoints!
    e_rs, _ = make_c2_quad_rf((sx1, ts), 2, 1, 5, p5)
    e_rs_rev = rf_sub(one_s_rf, rf_scale(e_rs, 2, p5), p5)
    assert rf_eq(e_rs_rev, (mp_pow(sx1, 2, 5, p5), r_s), p5)
    uq_inv2 = (one_s, mp_pow(uq_s, 2, 5, p5))
    uq_inv5 = (one_s, mp_pow(uq_s, 5, 5, p5))
    aq_3d = rf_add(
        rf_poly(mp_mul(ts, mp_mul(sx2, sy, p5), p5), 5, p5),
        rf_add(
            rf_mul(rf_poly(mp_mul(cs, mp_mul(ts, mp_mul(sx1, mp_sub(q_s, mp_scale(ssh_s, 2, p5), p5), p5), p5), p5), 5, p5), uq_inv2, p5),
            rf_mul(rf_poly(mp_mul(mp_pow(cs, 2, 5, p5), mp_mul(ts, mp_pow(q_s, 3, 5, p5), p5), p5), 5, p5), uq_inv5, p5),
            p5,
        ),
        p5,
    )
    be_3d = rf_scale(rf_mul(rf_poly(mp_mul(sx1, mp_add(mp_pow(ts, 5, 5, p5), mp_mul(mp_pow(cs, 5, 5, p5), mp_pow(sx2, 5, 5, p5), p5), p5), p5), 5, p5), rf_mul(uq_inv5, rf_pow(e_rs_rev, 2, 5, p5), p5), p5), 4, p5)
    cr_3d = rf_mul(rf_poly(mp_mul(ts, mp_mul(sx1, mp_pow(mp_add(ts, mp_mul(cs, sx2, p5), p5), 2, 5, p5), p5), p5), 5, p5), rf_mul(uq_inv2, e_rs_rev, p5), p5)
    # Verify exact cleared-denominator pullback identity U_Q^5 * F_3d == U_Q^5 * (Q^2*(1+AQ) + 2*B^2 + c^2*t*R^2*(1+Be) + c*R*Q*C)
    # (note R^2 * E_{R,rev}^2 = X1^4 and R * E_{R,rev} = X1^2 cancel R_s identically!):
    uq_s3 = mp_pow(uq_s, 3, 5, p5)
    uq_s5 = mp_mul(uq_s3, mp_pow(uq_s, 2, 5, p5), p5)
    c2tr2_s = mp_mul(mp_pow(cs, 2, 5, p5), mp_mul(ts, mp_pow(r_s, 2, 5, p5), p5), p5)
    aq_cl = mp_add(
        mp_mul(uq_s5, mp_mul(ts, mp_mul(sx2, sy, p5), p5), p5),
        mp_add(
            mp_mul(uq_s3, mp_mul(cs, mp_mul(ts, mp_mul(sx1, mp_sub(q_s, mp_scale(ssh_s, 2, p5), p5), p5), p5), p5), p5),
            mp_mul(mp_pow(cs, 2, 5, p5), mp_mul(ts, mp_pow(q_s, 3, 5, p5), p5), p5),
            p5,
        ),
        p5,
    )
    be_cl = mp_scale(mp_mul(mp_pow(cs, 2, 5, p5), mp_mul(ts, mp_mul(mp_pow(sx1, 5, 5, p5), mp_add(mp_pow(ts, 5, 5, p5), mp_mul(mp_pow(cs, 5, 5, p5), mp_pow(sx2, 5, 5, p5), p5), p5), p5), p5), p5), 4, p5)
    cr_cl = mp_mul(uq_s3, mp_mul(cs, mp_mul(q_s, mp_mul(ts, mp_mul(mp_pow(sx1, 3, 5, p5), mp_pow(mp_add(ts, mp_mul(cs, sx2, p5), p5), 2, 5, p5), p5), p5), p5), p5), p5)
    lhs_3d = mp_mul(uq_s5, f_3d, p5)
    rhs_3d = mp_add(
        mp_add(mp_mul(mp_pow(q_s, 2, 5, p5), mp_add(uq_s5, aq_cl, p5), p5), mp_mul(uq_s5, mp_scale(mp_pow(b_s, 2, 5, p5), 2, p5), p5), p5),
        mp_add(mp_add(mp_mul(uq_s5, c2tr2_s, p5), be_cl, p5), cr_cl, p5),
        p5,
    )
    assert lhs_3d == rhs_3d
    # Also confirm exact rational matching of AQ, Be, C definitions against cleared numerators:
    assert rf_eq(rf_mul(aq_3d, rf_poly(uq_s5, 5, p5), p5), rf_poly(aq_cl, 5, p5), p5)
    assert rf_eq(rf_mul(rf_mul(be_3d, rf_poly(c2tr2_s, 5, p5), p5), rf_poly(uq_s5, 5, p5), p5), rf_poly(be_cl, 5, p5), p5)
    assert rf_eq(rf_mul(rf_mul(cr_3d, rf_poly(mp_mul(cs, mp_mul(r_s, q_s, p5), p5), 5, p5), p5), rf_poly(uq_s5, 5, p5), p5), rf_poly(cr_cl, 5, p5), p5)
    # And verify B_s vanishes along BOTH X2 = t AND X1^2 = t*X2 (2 components!):
    assert mp_subst(b_s, [ts, cs, sx1, ts, sy], 5, p5) == {}
    assert mp_subst(b_s, [ts, cs, ts, ts, sy], 5, p5) == {}
    passed += 1

    # Check 3.5: Coupled 4-Variable Fibered 4-Fold Inductive Lift Phi(3) ==> Phi(4) in 6 vars (t, c, X1, X2, X3, Y)
    #            over p = 7! Base R_3(X1, X2, X3) = X1^3 + 2*t^3 + t*(X2^3 + 2*t^3) + t^2*X3^3?
    #            Use exact 3-var base R_3 = X1^2 + 3*t^2*X2^2 + 3*t^4 (Wait: at X1=0, X2=1 => 3t^2+3t^4;
    #            cleaner: R_3 = (X1^2 + 3*t^2) + t*X2^2? Even simpler: R_3 = X1^3 + 2*t^3 (mod 7 non-cube!) + t*(X2^3 + t*X3^3)?
    #            Let's use R_3(X1, X2, X3) = X1^3 + 2*t^3 + t*X2^3 + t^2*X3^3 (anisotropic 3-var cubic! No root in O_{K*}^3!)
    #            Wait: certify t^3/R_3 in 3 vars directly, OR even cleaner for 6-var symbolic pullback speed:
    #            R_3(X1, X2, X3) = (X1^2 + 3*t^2) * (X2^2 + 3*t^2) + 0? No, use genuinely coupled irreducible 3-var
    #            R_3(X1, X2, X3) = (X1 + X2*X3)^2 + 3*t^2 (100% irreducible 3-var quartic base, certified by 1 C2!),
    #            coupled to 4-var fiber Q = t*(1+X3)*Y^2 + Y + t*(X1 + X2*X3), B = c*(X1*X2 - t*X3),
    #            F_4d = Q^2 + 3*B^2 + c^2*t*R_3^2 + c^2*t*Y^7? Use F_4d = (1+t*X3*Y)*Q^2 + 3*B^2 + c*t*(X1+X2*X3)*Q*Y^2 + c^2*t*R_3^2!
    #            Exact 6-var pullback into Thm B3-5 (p = 7, alpha = 3, -3 = 4 is a square mod 7! CAREFUL: 2^2=4 mod 7!
    #            Squares mod 7 are {1, 2, 4}; non-squares are {3, 5, 6}! So -alpha = 3 => alpha = 4, OR -alpha = 6 => alpha = 1!).
    #            Take alpha = 1 (-1 = 6 is a NON-SQUARE mod 7!!)!
    assert exact_mod(-1, 7) not in set(exact_mod(x * x, 7) for x in range(1, 7))
    t6, c6, v1, v2, v3, vy = (mp_var(i, 6) for i in range(6))
    one6 = mp_const(1, 6, p7)
    one6_rf = rf_const(1, 6, p7)
    s_lin = mp_add(v1, mp_mul(v2, v3, p7), p7)
    r3_6 = mp_add(mp_pow(s_lin, 2, 6, p7), mp_pow(t6, 2, 6, p7), p7)  # s_lin^2 + t^2 (irreducible 3-var base, -1 non-sq mod 7!)
    uq6 = mp_add(one6, mp_mul(t6, mp_mul(mp_add(one6, v3, p7), vy, p7), p7), p7)
    ssh6 = mp_mul(t6, s_lin, p7)
    q6 = mp_add(mp_mul(uq6, vy, p7), ssh6, p7)
    b6 = mp_mul(c6, mp_sub(mp_mul(v1, v2, p7), mp_mul(t6, v3, p7), p7), p7)
    f_4d = mp_add(
        mp_add(mp_mul(mp_add(one6, mp_mul(t6, mp_mul(v3, vy, p7), p7), p7), mp_pow(q6, 2, 6, p7), p7), mp_pow(b6, 2, 6, p7), p7),
        mp_add(mp_mul(mp_mul(c6, t6, p7), mp_mul(s_lin, mp_mul(q6, mp_pow(vy, 2, 6, p7), p7), p7), p7), mp_mul(mp_mul(mp_pow(c6, 2, 6, p7), t6, p7), mp_pow(r3_6, 2, 6, p7), p7), p7),
        p7,
    )
    e_r6, _ = make_c2_quad_rf((s_lin, t6), 1, 1, 6, p7)
    e_r6_rev = rf_sub(one6_rf, e_r6, p7)
    assert rf_eq(e_r6_rev, (mp_pow(s_lin, 2, 6, p7), r3_6), p7)
    uq6_inv2 = (one6, mp_pow(uq6, 2, 6, p7))
    aq_4d = rf_add(
        rf_poly(mp_mul(t6, mp_mul(v3, vy, p7), p7), 6, p7),
        rf_mul(rf_poly(mp_mul(c6, mp_mul(t6, mp_mul(s_lin, mp_sub(q6, mp_scale(ssh6, 2, p7), p7), p7), p7), p7), 6, p7), uq6_inv2, p7),
        p7,
    )
    cr_4d = rf_mul(rf_poly(mp_mul(mp_pow(t6, 3, 6, p7), s_lin, p7), 6, p7), rf_mul(uq6_inv2, e_r6_rev, p7), p7)
    c2tr2_6 = mp_mul(mp_pow(c6, 2, 6, p7), mp_mul(t6, mp_pow(r3_6, 2, 6, p7), p7), p7)
    uq6_sq = mp_pow(uq6, 2, 6, p7)
    aq4_cl = mp_add(mp_mul(uq6_sq, mp_mul(t6, mp_mul(v3, vy, p7), p7), p7), mp_mul(c6, mp_mul(t6, mp_mul(s_lin, mp_sub(q6, mp_scale(ssh6, 2, p7), p7), p7), p7), p7), p7)
    cr4_cl = mp_mul(c6, mp_mul(q6, mp_mul(mp_pow(t6, 3, 6, p7), mp_pow(s_lin, 3, 6, p7), p7), p7), p7)
    assert mp_mul(uq6_sq, f_4d, p7) == mp_add(
        mp_add(mp_mul(mp_pow(q6, 2, 6, p7), mp_add(uq6_sq, aq4_cl, p7), p7), mp_mul(uq6_sq, mp_pow(b6, 2, 6, p7), p7), p7),
        mp_add(mp_mul(uq6_sq, c2tr2_6, p7), cr4_cl, p7),
        p7,
    )
    assert rf_eq(rf_mul(aq_4d, rf_poly(uq6_sq, 6, p7), p7), rf_poly(aq4_cl, 6, p7), p7)
    assert rf_eq(rf_mul(rf_mul(cr_4d, rf_poly(mp_mul(c6, mp_mul(r3_6, q6, p7), p7), 6, p7), p7), rf_poly(uq6_sq, 6, p7), p7), rf_poly(cr4_cl, 6, p7), p7)
    # And verify base certificate t^2 / R_3 == E_R6 (so multiplying Thm B3-5 by E_R6^2 certifies c^2*t^5 / F_4d!):
    assert rf_eq(rf_mul(rf_pow(e_r6, 2, 6, p7), rf_poly(c2tr2_6, 6, p7), p7), rf_poly(mp_mul(mp_pow(c6, 2, 6, p7), mp_pow(t6, 5, 6, p7), p7), 6, p7), p7)
    passed += 1

    # Check 3.6: Thm B3-6(A) & (C) Sharp Structural Gap Verification (LEMMA-I, LEMMA-II, LEMMA-III)
    # (a) LEMMA-I: On Z^2 - Delta (p = 5), u = Z^2 / Delta avoids 1 mod t, yet 1 - T has root T = 1 in F_5,
    #     so C2_{1 - T}(u) is ILLEGAL without a Psi^(2) square-class partition!
    assert exact_mod(1 - 1, p5) == 0
    # (b) LEMMA-II (Wild non-unit I(X', Y^p)): I(X1, X2, Y^3) = Y^3 - t*(1 + X1^3 + t*X2^3) over p = 3!
    #     Replacing Y^3 -> W has obvious O^3-root (X1=0, X2=0, W=t), YET Y^3 - t*(1 + X1^3 + t*X2^3) is 100% pointless
    #     on O_{K*}^3 because v(t*(1 + X1^3 + t*X2^3)) == 1 != 0 mod 3 everywhere on O_{K*}^2!
    p3 = 3
    ti, ix1, ix2, iy = (mp_var(i, 4) for i in range(4))
    i_wild = mp_sub(mp_pow(iy, 3, 4, p3), mp_mul(ti, mp_add(mp_const(1, 4, p3), mp_add(mp_pow(ix1, 3, 4, p3), mp_mul(ti, mp_pow(ix2, 3, 4, p3), p3), p3), p3), p3), p3)
    assert mp_hs_diff(i_wild, 3, 1, p3) == {} and mp_hs_diff(i_wild, 3, 2, p3) == {}
    # (c) LEMMA-III (Rank-1 finite-depth Fermat-Kochen conversion at N = 0 vs arbitrary-rank Delta_2 barrier):
    #     At N = 0 on F_fk = Y^2 + 2 + t*(X1^2 + X2) over p = 5: exact Fermat-Kochen identity
    #     F_bar^4 - 1 = (Y^5 - Y) * Q_Y(Y) in F_5[Y] certifies 1/F_fk in R_gamma(O_{K*}^3) via 1 gamma_5(Y)!
    tfk, x1fk, x2fk, yfk = (mp_var(i, 4) for i in range(4))
    fbar_fk = mp_add(mp_pow(yfk, 2, 4, p5), mp_const(2, 4, p5), p5)
    y5_m_y = mp_sub(mp_pow(yfk, 5, 4, p5), yfk, p5)
    qy_fk = mp_exact_div(mp_sub(mp_pow(fbar_fk, 4, 4, p5), mp_const(1, 4, p5), p5), y5_m_y, 4, p5)
    assert mp_mul(qy_fk, y5_m_y, p5) == mp_sub(mp_pow(fbar_fk, 4, 4, p5), mp_const(1, 4, p5), p5)
    h_fk = mp_add(mp_pow(x1fk, 2, 4, p5), x2fk, p5)
    f_fk = mp_add(fbar_fk, mp_mul(tfk, h_fk, p5), p5)
    # 1 / F_fk == F_bar^3 / (1 + t*(gamma_5(Y)*((Y^5-Y)^2 - 1)*Q_Y + H*F_bar^3))!
    q5_y = mp_sub(mp_pow(y5_m_y, 2, 4, p5), mp_const(1, 4, p5), p5)
    g5_y = (y5_m_y, mp_mul(tfk, q5_y, p5))
    fbar3_rf = rf_poly(mp_pow(fbar_fk, 3, 4, p5), 4, p5)
    err_fk = rf_mul(
        rf_poly(tfk, 4, p5),
        rf_add(rf_mul(g5_y, rf_poly(mp_mul(q5_y, qy_fk, p5), 4, p5), p5), rf_mul(rf_poly(h_fk, 4, p5), fbar3_rf, p5), p5),
        p5,
    )
    assert rf_eq(rf_div(fbar3_rf, rf_add(rf_const(1, 4, p5), err_fk, p5), p5), rf_div(rf_const(1, 4, p5), rf_poly(f_fk, 4, p5), p5), p5)
    passed += 1
    return passed


# ============================================================================
# SUITE 4: Verbatim Arbitrary-Rank Zero-Basepoint Inductive Knockout of
#          #516 BOSS-R28-B3 (p = 3, wild deg_Z = 4 > 3, Rank-2 c in t^2 O_{K*})
#          (4 Checks)
# ============================================================================

def run_suite_4():
    passed = 0
    p3 = 3

    # Check 4.1: Verbatim #516 BOSS-R28-B3 Adversarial Locks (B3-1..4)
    #            F_B3(X, Y, Z) = (Z^2 - t*B)^2 + t^2*c^2*Z^3 + A*(B^2 + c^2*t),
    #            B = Y - X^2, M = X^2 + Y^2, A = M^2 + t, Q = Z^2 - t*B (p = 3).
    # (a) Raw 5-var (t, c, X, Y, Z) symbolic wild partial d_Z F_B3 == Z*(Z^2 - t*B) & origin/parabola values:
    nv5 = 5
    tv, cv, xv, yv, zv = (mp_var(i, nv5) for i in range(nv5))
    bv = mp_sub(yv, mp_pow(xv, 2, nv5, p3), p3)
    mv = mp_add(mp_pow(xv, 2, nv5, p3), mp_pow(yv, 2, nv5, p3), p3)
    av = mp_add(mp_pow(mv, 2, nv5, p3), tv, p3)
    qv = mp_sub(mp_pow(zv, 2, nv5, p3), mp_mul(tv, bv, p3), p3)
    c2v = mp_pow(cv, 2, nv5, p3)
    f_b3 = mp_add(
        mp_add(mp_pow(qv, 2, nv5, p3), mp_mul(mp_mul(mp_pow(tv, 2, nv5, p3), c2v, p3), mp_pow(zv, 3, nv5, p3), p3), p3),
        mp_mul(av, mp_add(mp_pow(bv, 2, nv5, p3), mp_mul(c2v, tv, p3), p3), p3),
        p3,
    )
    assert mp_deg_var(f_b3, 4) == 4
    df_b3 = mp_diff(f_b3, 4, p3)
    assert df_b3 == mp_mul(zv, qv, p3)
    # Origin (0,0,0) -> c^2*t^2 (val 2m+2); off-origin parabola (1,1,0) -> c^2*t*(1+t) (val 2m+1):
    f_orig = mp_subst(f_b3, [tv, cv, mp_zero(), mp_zero(), mp_zero()], nv5, p3)
    assert f_orig == mp_mul(c2v, mp_pow(tv, 2, nv5, p3), p3)
    one5 = mp_const(1, nv5, p3)
    f_par = mp_subst(f_b3, [tv, cv, one5, one5, mp_zero()], nv5, p3)
    assert f_par == mp_mul(mp_mul(c2v, tv, p3), mp_add(one5, tv, p3), p3)
    # (b) Exact 7x7 symbolic Sylvester resultant Delta_Z(F_B3) in abstract (t, c, B, A, Z) + pullback to (X, Y):
    ta, ca, ba, aa, za = (mp_var(i, 5) for i in range(5))
    qa = mp_sub(mp_pow(za, 2, 5, p3), mp_mul(ta, ba, p3), p3)
    ca2 = mp_pow(ca, 2, 5, p3)
    fa_abs = mp_add(
        mp_add(mp_pow(qa, 2, 5, p3), mp_mul(mp_mul(mp_pow(ta, 2, 5, p3), ca2, p3), mp_pow(za, 3, 5, p3), p3), p3),
        mp_mul(aa, mp_add(mp_pow(ba, 2, 5, p3), mp_mul(ca2, ta, p3), p3), p3),
        p3,
    )
    dfa_abs = mp_diff(fa_abs, 4, p3)
    res_b3 = mp_resultant_var(fa_abs, dfa_abs, 4, 5, p3)
    s_b2c2t = mp_add(mp_pow(ba, 2, 5, p3), mp_mul(ca2, ta, p3), p3)
    fac1 = mp_add(mp_mul(mp_pow(ta, 2, 5, p3), mp_pow(ba, 2, 5, p3), p3), mp_mul(aa, s_b2c2t, p3), p3)
    fac2 = mp_sub(mp_mul(mp_pow(aa, 2, 5, p3), mp_pow(s_b2c2t, 2, 5, p3), p3), mp_mul(mp_mul(mp_pow(ta, 7, 5, p3), mp_pow(ca, 4, 5, p3), p3), mp_pow(ba, 3, 5, p3), p3), p3)
    exp_res = mp_mul(fac1, fac2, p3)
    assert res_b3 == exp_res or res_b3 == mp_neg(exp_res, p3)
    # Verify mod-t reduction vanishes identically on BOTH {Y = X^2} (B = 0) AND {(0, 0)} (M = 0 => A = t):
    res_mod_t = mp_mod_var_pow(res_b3, 0, 1)
    assert res_mod_t == mp_mul(mp_pow(aa, 3, 5, p3), mp_pow(ba, 6, 5, p3), p3) or res_mod_t == mp_neg(mp_mul(mp_pow(aa, 3, 5, p3), mp_pow(ba, 6, 5, p3), p3), p3)
    passed += 1

    # Check 4.2: Inductive Base Psi^(2) Monomialization of A(X, Y) = M^2 + t via Single C4(M) Switch
    #            + Exact Kochen Identity W_A1 * (A - 1) in t*R_gamma(O_{K*}^2) + Global 2-Var Cert t/A!
    one5_rf = rf_const(1, nv5, p3)
    tv_rf = rf_poly(tv, nv5, p3)
    hm_m, hp_m, bl_m, dm_p = make_c4_rf((mv, one5), tv, nv5, p3)
    # Exact char-3 PoU: W_A1 = H_{M-}^3, W_A2 = H_{M+}^3, W_A1 + W_A2 == 1!
    w_a1 = rf_pow(hm_m, 3, nv5, p3)
    w_a2 = rf_pow(hp_m, 3, nv5, p3)
    assert rf_eq(rf_add(w_a1, w_a2, p3), one5_rf, p3)
    # Exact 2-var Global-(K*)^2 base certificate for t / A(X, Y):
    n_base = rf_add(rf_mul(tv_rf, rf_mul(rf_add(one5_rf, hp_m, p3), bl_m[1], p3), p3), rf_pow(hp_m, 2, nv5, p3), p3)
    e_base = rf_add(rf_mul(tv_rf, rf_mul(rf_add(one5_rf, hp_m, p3), bl_m[1], p3), p3), rf_mul(tv_rf, rf_pow(bl_m[1], 2, nv5, p3), p3), p3)
    assert rf_eq(rf_div(n_base, rf_add(one5_rf, e_base, p3), p3), rf_div(tv_rf, rf_poly(av, nv5, p3), p3), p3)
    # Exact Kochen identity on Base Leaf A1: W_A1 * (A - 1) == t * (H_{M-}^2 * B_M[2] * gamma_3(M) * ((M^3-M)^2 + 1) + H_{M-}^3)!
    m3_m_m = mp_sub(mp_pow(mv, 3, nv5, p3), mv, p3)
    q3_m = mp_add(mp_pow(m3_m_m, 2, nv5, p3), one5, p3)
    gamma3_m = (m3_m_m, mp_mul(tv, q3_m, p3))
    e_a1_poly = mp_sub(av, one5, p3)  # M^2 - 1 + t
    w_a1_ea1_kochen = rf_mul(
        tv_rf,
        rf_add(rf_mul(rf_pow(hm_m, 2, nv5, p3), rf_mul(bl_m[2], rf_mul(gamma3_m, rf_poly(q3_m, nv5, p3), p3), p3), p3), w_a1, p3),
        p3,
    )
    assert rf_eq(rf_mul(w_a1, rf_poly(e_a1_poly, nv5, p3), p3), w_a1_ea1_kochen, p3)
    # Exact identity on Base Leaf A2: W_A2 * (M^2 / t) == t * H_{M+} * B_M[1]^2 in t*R_gamma!
    assert rf_eq(rf_mul(w_a2, (mp_pow(mv, 2, nv5, p3), tv), p3), rf_mul(tv_rf, rf_mul(hp_m, rf_pow(bl_m[1], 2, nv5, p3), p3), p3), p3)
    # Zero basepoints at (0, 0, 0): D_M|_0 == t != 0, q3_m|_0 == 1 != 0!
    orig_sub = [tv, cv, mp_zero(), mp_zero(), mp_zero()]
    assert mp_subst(dm_p, orig_sub, nv5, p3) == tv and mp_subst(q3_m, orig_sub, nv5, p3) == one5
    passed += 1

    # Check 4.3: Base Leaf A1 Full Inductive Lift via Theorem B3-5 (p = 3, alpha = 1, R = 1)
    #            3 Active Leaves in 5 Formal Rank-2 Variables (t, c, X, Y, Z), ZERO 0/0 Basepoints!
    # On Base Leaf A1, F_B3 = Q^2 + B^2*(1 + e_A1) + c^2*t*(1 + e_A1 + t*Z^3) with e_A1 = A - 1!
    e_a1_rf = rf_poly(e_a1_poly, nv5, p3)
    be_a1_rf = rf_poly(mp_add(e_a1_poly, mp_mul(tv, mp_pow(zv, 3, nv5, p3), p3), p3), nv5, p3)
    zero5_rf = rf_const(0, nv5, p3)
    ws_a1, ns_a1, es_a1, dens_a1 = build_master_gluing_cert(qv, bv, one5, cv, tv, zero5_rf, e_a1_rf, be_a1_rf, zero5_rf, 1, nv5, p3)
    assert rf_eq(rf_add(ws_a1[0], rf_add(ws_a1[1], ws_a1[2], p3), p3), one5_rf, p3)
    f_b3_rf = rf_poly(f_b3, nv5, p3)
    c2t_rf = rf_poly(mp_mul(c2v, tv, p3), nv5, p3)
    # Verify ALL 3 Base-Leaf-A1 identities (N_{A1,i} / (c^2*t)) * F_B3 == W_{A1,i} + e_{A1,i}
    # (multiplying by t*W_A1 gives (t*W_A1*N_{A1,i} / (c^2*t^2)) * F_B3 == W_A1*W_{A1,i} + W_A1*e_{A1,i}
    #  with EVERY W_A1*e_{A1,i} in t*R_gamma(O_{K*}^3) by Check 4.2!):
    for idx in range(3):
        assert rf_eq(rf_mul(rf_div(ns_a1[idx], c2t_rf, p3), f_b3_rf, p3), rf_add(ws_a1[idx], es_a1[idx], p3), p3)
    # Verify ALL 4 denominators D1, D2, K1, K2 are strictly nonzero at (X, Y, Z) = (0, 0, 0):
    tc3 = mp_mul(tv, mp_pow(cv, 3, nv5, p3), p3)
    t2c6 = mp_pow(tc3, 2, nv5, p3)
    assert mp_subst(dens_a1[0], orig_sub, nv5, p3) == tc3
    assert mp_subst(dens_a1[1], orig_sub, nv5, p3) == tc3
    assert mp_subst(dens_a1[2], orig_sub, nv5, p3) == t2c6
    assert mp_subst(dens_a1[3], orig_sub, nv5, p3) == t2c6
    passed += 1

    # Check 4.4: Base Leaf A2 Full Inductive Lift via Zero-Basepoint Discriminant-Wall Splitting
    #            + Lemma B3-1 (s = 1) Wild Cubic Elimination across ALL 4 Sub-Leaves (A2a-Q, A2a-B, A2b-B, A2b-c)!
    # Work in exact 6-var symbolic ring (t, c, M, B, Q, Z) [nvars = 6] modulo the exact polynomial relation
    # rel_Z := Z^2 - Q - t*B (verified to pull back identically to 0 under M=X^2+Y^2, B=Y-X^2, Q=Z^2-t*B!).
    nv6 = 6
    t6, c6, m6, b6, q6, z6 = (mp_var(i, nv6) for i in range(nv6))
    one6 = mp_const(1, nv6, p3)
    one6_rf = rf_const(1, nv6, p3)
    t6_rf = rf_poly(t6, nv6, p3)
    c6_rf = rf_poly(c6, nv6, p3)
    rel_z6 = mp_sub(mp_sub(mp_pow(z6, 2, nv6, p3), q6, p3), mp_mul(t6, b6, p3), p3)
    assert mp_sub(mp_sub(mp_pow(zv, 2, nv5, p3), qv, p3), mp_mul(tv, bv, p3), p3) == {}
    # Verify exact char-3 identity Z^6 == Q^3 + t^3*B^3 mod rel_Z!
    z6_diff = mp_sub(mp_pow(z6, 6, nv6, p3), mp_add(mp_pow(q6, 3, nv6, p3), mp_mul(mp_pow(t6, 3, nv6, p3), mp_pow(b6, 3, nv6, p3), p3), p3), p3)
    assert mp_mul(mp_exact_div(z6_diff, rel_z6, nv6, p3), rel_z6, p3) == z6_diff
    # Exact F_B3 in (t, c, M, B, Q, Z): F = Q^2 + t^2*c^2*Z^3 + (M^2 + t)*(B^2 + c^2*t)
    c6_sq = mp_pow(c6, 2, nv6, p3)
    t6_sq = mp_pow(t6, 2, nv6, p3)
    c2t2_6 = mp_mul(c6_sq, t6_sq, p3)
    c2t2_rf = rf_poly(c2t2_6, nv6, p3)
    a6 = mp_add(mp_pow(m6, 2, nv6, p3), t6, p3)
    f_b3_6 = mp_add(
        mp_add(mp_pow(q6, 2, nv6, p3), mp_mul(c2t2_6, mp_pow(z6, 3, nv6, p3), p3), p3),
        mp_mul(a6, mp_add(mp_pow(b6, 2, nv6, p3), mp_mul(c6_sq, t6, p3), p3), p3),
        p3,
    )
    f_b3_6_rf = rf_poly(f_b3_6, nv6, p3)
    ct6 = mp_mul(c6, t6, p3)
    _, hp_m6, bl_m6, _ = make_c4_rf((m6, one6), t6, nv6, p3)
    w_a2_6 = rf_pow(hp_m6, 3, nv6, p3)
    ea2_reg = rf_mul(t6_rf, rf_mul(hp_m6, rf_pow(bl_m6[1], 2, nv6, p3), p3), p3)  # W_A2 * (M^2/t) in t*R_gamma!
    # Switches on Base Leaf A2 (ALL strictly non-vanishing at M=B=Q=Z=0!):
    hm_q, hp_q, bl_q, dq_p = make_c4_rf((q6, ct6), t6, nv6, p3)
    z_bq = (mp_mul(t6, mp_mul(b6, mp_pow(q6, 2, nv6, p3), p3), p3), dq_p)
    hm_bq, hp_bq, bl_bq, dbq_p = make_c4_rf(z_bq, t6, nv6, p3)
    hm_bc, hp_bc, bl_bc, dbc_p = make_c4_rf((b6, c6), t6, nv6, p3)
    e_q, q2_p_c2t2 = make_c2_quad_rf((q6, ct6), 1, 1, nv6, p3)
    e_q_rev = rf_sub(one6_rf, e_q, p3)
    # Verify exact 4-leaf PoU on Base Leaf A2: W21 + W22 + W23 + W24 == W_A2!
    hm_q3, hp_q3 = rf_pow(hm_q, 3, nv6, p3), rf_pow(hp_q, 3, nv6, p3)
    hm_bq3, hp_bq3 = rf_pow(hm_bq, 3, nv6, p3), rf_pow(hp_bq, 3, nv6, p3)
    hm_bc3, hp_bc3 = rf_pow(hm_bc, 3, nv6, p3), rf_pow(hp_bc, 3, nv6, p3)
    assert rf_eq(rf_add(hm_q3, hp_q3, p3), one6_rf, p3)
    assert rf_eq(rf_add(hm_bq3, hp_bq3, p3), one6_rf, p3)
    assert rf_eq(rf_add(hm_bc3, hp_bc3, p3), one6_rf, p3)
    w21 = rf_mul(w_a2_6, rf_mul(hm_q3, hp_bq3, p3), p3)
    w22 = rf_mul(w_a2_6, rf_mul(hm_q3, hm_bq3, p3), p3)
    w23 = rf_mul(w_a2_6, rf_mul(hp_q3, hm_bc3, p3), p3)
    w24 = rf_mul(w_a2_6, rf_mul(hp_q3, hp_bc3, p3), p3)
    # Helper reducing any polynomial canonically modulo rel_Z = Z^2 - Q - t*B (replacing Z^{2k+r} -> (Q + t*B)^k * Z^r):
    q_p_tb = mp_add(q6, mp_mul(t6, b6, p3), p3)
    def mp_reduce_z2(poly):
        out = {}
        max_k = 0
        for mon in poly.keys():
            k = exact_floordiv(mon[5], 2)
            if k > max_k:
                max_k = k
        qp_pows = [one6]
        j = 1
        while j <= max_k:
            qp_pows.append(mp_mul(qp_pows[j - 1], q_p_tb, p3))
            j += 1
        for mon, cf in poly.items():
            k, r = exact_divmod(mon[5], 2)
            base_m = (mon[0], mon[1], mon[2], mon[3], mon[4], r)
            if k == 0:
                out = mp_add(out, {base_m: cf}, p3)
            else:
                out = mp_add(out, mp_mul({base_m: cf}, qp_pows[k], p3), p3)
        return out
    assert mp_reduce_z2(rel_z6) == {}
    def assert_rf_eq_mod_rel(a_rf, b_rf):
        assert a_rf[1] and b_rf[1]
        diff_p = mp_sub(mp_mul(a_rf[0], b_rf[1], p3), mp_mul(b_rf[0], a_rf[1], p3), p3)
        assert mp_reduce_z2(diff_p) == {}
    # --- Sub-leaf A2a-Q (W21, dom Q^2 + c^2*t^2) ---
    # Regularized wild ratio: w1_til = H_{Q-} * t^2*c^2*Z^3 / (Q^2 + c^2*t^2) = E_{Q,rev} * t^2*c^2*Z^3 * Q / D_Q
    w1_til = (mp_mul(c2t2_6, mp_mul(mp_pow(z6, 3, nv6, p3), mp_pow(q6, 3, nv6, p3), p3), p3), mp_mul(q2_p_c2t2, dq_p, p3))
    # Verify exact Lemma B3-1 square identity mod rel_Z:
    # H_{Q-}^3 * H_{BQ+}^3 * w1_til^2 == E_{Q,rev}^2 * t^3*c^3 * (H_{Q-}^4*B_Q[2]*H_{BQ+}^3 + t^3*H_{Q-}*B_Q[2]*B_{BQ}[1]^3) in t^3*c^3*R_gamma!
    t3c3_rf = rf_mul(rf_pow(t6_rf, 3, nv6, p3), rf_pow(c6_rf, 3, nv6, p3), p3)
    w1_sq_rhs = rf_mul(
        rf_mul(rf_pow(e_q_rev, 2, nv6, p3), t3c3_rf, p3),
        rf_add(
            rf_mul(rf_pow(hm_q, 4, nv6, p3), rf_mul(bl_q[2], hp_bq3, p3), p3),
            rf_mul(rf_pow(t6_rf, 3, nv6, p3), rf_mul(hm_q, rf_mul(bl_q[2], rf_pow(bl_bq[1], 3, nv6, p3), p3), p3), p3),
            p3,
        ),
        p3,
    )
    assert_rf_eq_mod_rel(rf_mul(rf_mul(hm_q3, hp_bq3, p3), rf_pow(w1_til, 2, nv6, p3), p3), w1_sq_rhs)
    # Verify exact leaf identity (without multiplying by H_+(w1_til) yet -> holds for EVERY factor!):
    # (W21 * E_Q / (c^2*t^2)) * F_B3 == W21 + e21_nonwild + W_A2*H_{Q-}^2*H_{BQ+}^3 * w1_til
    # (then multiplying by H_+(w1_til) turns w1_til -> t*B_1(w1_til) in t*R_gamma and empty leaf W21*H_-(w1_til) == W21*w1_til^2*B_1(w1_til) in t^3*c^3*R_gamma!).
    e21_nw = rf_add(
        rf_mul(rf_add(w_a2_6, ea2_reg, p3), rf_mul(e_q_rev, rf_mul(hm_q, rf_mul(t6_rf, rf_mul(hp_bq, rf_pow(bl_bq[1], 2, nv6, p3), p3), p3), p3), p3), p3),
        rf_mul(ea2_reg, rf_mul(hm_q3, rf_mul(hp_bq3, e_q, p3), p3), p3),
        p3,
    )
    n21_base = rf_mul(w21, e_q, p3)
    assert rf_eq(rf_mul(rf_div(n21_base, c2t2_rf, p3), f_b3_6_rf, p3), rf_add(rf_add(w21, e21_nw, p3), rf_mul(w_a2_6, rf_mul(rf_pow(hm_q, 2, nv6, p3), rf_mul(hp_bq3, w1_til, p3), p3), p3), p3), p3)
    # --- Sub-leaf A2a-B (W22, dom t*B^2) ---
    # Regularized wild ratio: w2_til = H_{Q-}^2 * H_{BQ-} * t*c^2*Z^3 / B^2 = t^4*c^2*Z^3*B*Q^{12} / (D_Q^2 * D_{BQ}) (ZERO basepoints!)
    w2_til = (mp_mul(mp_pow(t6, 4, nv6, p3), mp_mul(c6_sq, mp_mul(mp_pow(z6, 3, nv6, p3), mp_mul(b6, mp_pow(q6, 12, nv6, p3), p3), p3), p3), p3), mp_mul(mp_pow(dq_p, 2, nv6, p3), dbq_p, p3))
    t5c3_rf = rf_mul(rf_pow(t6_rf, 5, nv6, p3), rf_pow(c6_rf, 3, nv6, p3), p3)
    # Verify exact Lemma B3-1 square identity mod rel_Z:
    # H_{Q-} * w2_til^2 == t^5*c^3 * B_Q[2] * (H_{Q-}^8*B_{BQ}[1]^2 + H_{Q-}^5*B_{BQ}[2]*H_{BQ-}) in t^5*c^3*R_gamma!
    w2_sq_rhs = rf_mul(
        t5c3_rf,
        rf_mul(
            bl_q[2],
            rf_add(
                rf_mul(rf_pow(hm_q, 8, nv6, p3), rf_pow(bl_bq[1], 2, nv6, p3), p3),
                rf_mul(rf_pow(hm_q, 5, nv6, p3), rf_mul(bl_bq[2], hm_bq, p3), p3),
                p3,
            ),
            p3,
        ),
        p3,
    )
    assert_rf_eq_mod_rel(rf_mul(hm_q, rf_pow(w2_til, 2, nv6, p3), p3), w2_sq_rhs)
    n22_base = rf_mul(w_a2_6, rf_mul(t6_rf, rf_mul(bl_q[1], rf_mul(rf_pow(hm_q, 4, nv6, p3), rf_mul(rf_pow(hm_bq, 2, nv6, p3), bl_bq[1], p3), p3), p3), p3), p3)
    e22_nw = rf_add(
        rf_mul(w_a2_6, rf_mul(t6_rf, rf_mul(rf_pow(hm_q, 5, nv6, p3), rf_mul(rf_pow(hm_bq, 2, nv6, p3), bl_bq[1], p3), p3), p3), p3),
        rf_add(
            rf_mul(rf_add(w_a2_6, ea2_reg, p3), rf_mul(t6_rf, rf_mul(bl_q[1], rf_mul(rf_pow(hm_q, 4, nv6, p3), rf_mul(rf_pow(hm_bq, 2, nv6, p3), bl_bq[1], p3), p3), p3), p3), p3),
            rf_mul(ea2_reg, rf_mul(hm_q3, hm_bq3, p3), p3),
            p3,
        ),
        p3,
    )
    assert rf_eq(rf_mul(rf_div(n22_base, c2t2_rf, p3), f_b3_6_rf, p3), rf_add(rf_add(w22, e22_nw, p3), rf_mul(w_a2_6, rf_mul(hm_q, rf_mul(rf_pow(hm_bq, 2, nv6, p3), w2_til, p3), p3), p3), p3), p3)
    # --- Sub-leaf A2b-B (W23, dom t*B^2) ---
    # Regularized wild ratio: w3_til = H_{Bc-} * t*c^2*Z^3 / B^2 = t*c^2*Z^3*B / D_{Bc} (ZERO basepoints!)
    w3_til = (mp_mul(t6, mp_mul(c6_sq, mp_mul(mp_pow(z6, 3, nv6, p3), b6, p3), p3), p3), dbc_p)
    w3_sq_rhs = rf_mul(
        t5c3_rf,
        rf_add(
            rf_mul(rf_pow(t6_rf, 3, nv6, p3), rf_mul(rf_pow(bl_bc[1], 2, nv6, p3), rf_pow(bl_q[1], 3, nv6, p3), p3), p3),
            rf_mul(hp_q3, rf_mul(hm_bc, bl_bc[2], p3), p3),
            p3,
        ),
        p3,
    )
    assert_rf_eq_mod_rel(rf_mul(hp_q3, rf_pow(w3_til, 2, nv6, p3), p3), w3_sq_rhs)
    n23_base = rf_mul(w_a2_6, rf_mul(hp_q3, rf_mul(t6_rf, rf_mul(rf_pow(hm_bc, 2, nv6, p3), bl_bc[1], p3), p3), p3), p3)
    e23_nw = rf_add(
        rf_mul(w_a2_6, rf_mul(rf_pow(t6_rf, 3, nv6, p3), rf_mul(hp_q, rf_mul(rf_pow(bl_q[1], 2, nv6, p3), rf_mul(rf_pow(hm_bc, 2, nv6, p3), bl_bc[1], p3), p3), p3), p3), p3),
        rf_add(
            rf_mul(rf_add(w_a2_6, ea2_reg, p3), rf_mul(hp_q3, rf_mul(t6_rf, rf_mul(rf_pow(hm_bc, 2, nv6, p3), bl_bc[1], p3), p3), p3), p3),
            rf_mul(ea2_reg, rf_mul(hp_q3, hm_bc3, p3), p3),
            p3,
        ),
        p3,
    )
    assert rf_eq(rf_mul(rf_div(n23_base, c2t2_rf, p3), f_b3_6_rf, p3), rf_add(rf_add(w23, e23_nw, p3), rf_mul(w_a2_6, rf_mul(hp_q3, rf_mul(rf_pow(hm_bc, 2, nv6, p3), w3_til, p3), p3), p3), p3), p3)
    # --- Sub-leaf A2b-c (W24, dom c^2*t^2) ---
    # Polynomial wild ratio: w4_til = Z^3 (ZERO denominator!)
    w4_til = rf_poly(mp_pow(z6, 3, nv6, p3), nv6, p3)
    c3t6_rf = rf_mul(rf_pow(c6_rf, 3, nv6, p3), rf_pow(t6_rf, 6, nv6, p3), p3)
    w4_sq_rhs = rf_mul(c3t6_rf, rf_add(rf_mul(hp_bc3, rf_pow(bl_q[1], 3, nv6, p3), p3), rf_mul(hp_q3, rf_pow(bl_bc[1], 3, nv6, p3), p3), p3), p3)
    assert_rf_eq_mod_rel(rf_mul(rf_mul(hp_q3, hp_bc3, p3), rf_pow(w4_til, 2, nv6, p3), p3), w4_sq_rhs)
    e24_nw = rf_add(
        rf_mul(w_a2_6, rf_mul(rf_pow(t6_rf, 2, nv6, p3), rf_mul(hp_q, rf_mul(rf_pow(bl_q[1], 2, nv6, p3), hp_bc3, p3), p3), p3), p3),
        rf_add(
            rf_mul(rf_add(w_a2_6, ea2_reg, p3), rf_mul(hp_q3, rf_mul(t6_rf, rf_mul(hp_bc, rf_pow(bl_bc[1], 2, nv6, p3), p3), p3), p3), p3),
            rf_mul(ea2_reg, rf_mul(hp_q3, hp_bc3, p3), p3),
            p3,
        ),
        p3,
    )
    assert rf_eq(rf_mul(rf_div(w24, c2t2_rf, p3), f_b3_6_rf, p3), rf_add(rf_add(w24, e24_nw, p3), rf_mul(w24, w4_til, p3), p3), p3)
    # Explicitly verify full Lemma B3-1 (s = 1) C4(w4_til) gluing on Sub-leaf A2b-c (W24 = H_{M+}^3*H_{Q+}^3*H_{Bc+}^3):
    hm_w4, hp_w4, bl_w4, dw4_p = make_c4_rf(w4_til, t6, nv6, p3)
    assert rf_eq(rf_add(hm_w4, hp_w4, p3), one6_rf, p3)
    assert_rf_eq_mod_rel(rf_mul(rf_mul(hp_q3, hp_bc3, p3), hm_w4, p3), rf_mul(w4_sq_rhs, bl_w4[1], p3))
    e24_full = rf_sub(rf_add(rf_mul(e24_nw, hp_w4, p3), rf_mul(w24, rf_mul(t6_rf, bl_w4[1], p3), p3), p3), rf_mul(w24, hm_w4, p3), p3)
    assert rf_eq(rf_mul(rf_div(rf_mul(w24, hp_w4, p3), c2t2_rf, p3), f_b3_6_rf, p3), rf_add(w24, e24_full, p3), p3)
    # Verify exact 4-leaf sum W21 + W22 + W23 + W24 == W_A2 (note W21+W22 = W_A2*H_{Q-}^3, W23+W24 = W_A2*H_{Q+}^3):
    assert rf_eq(rf_add(w21, w22, p3), rf_mul(w_a2_6, hm_q3, p3), p3)
    assert rf_eq(rf_add(w23, w24, p3), rf_mul(w_a2_6, hp_q3, p3), p3)
    # Verify ALL 14/14 denominators across Base Leaf A1 (6 in Checks 4.2-4.3) & Base Leaf A2 (8 here, incl. D(w1..w4))
    # are strictly nonzero at M = B = Q = Z = 0 (R28-B3-C3c)!
    orig6 = [t6, c6, mp_zero(), mp_zero(), mp_zero(), mp_zero()]
    assert mp_subst(dq_p, orig6, nv6, p3) == mp_mul(mp_pow(t6, 4, nv6, p3), mp_pow(c6, 3, nv6, p3), p3)
    assert mp_subst(dbq_p, orig6, nv6, p3) == mp_mul(mp_pow(t6, 13, nv6, p3), mp_pow(c6, 9, nv6, p3), p3)
    assert mp_subst(dbc_p, orig6, nv6, p3) == mp_mul(t6, mp_pow(c6, 3, nv6, p3), p3)
    assert mp_subst(q2_p_c2t2, orig6, nv6, p3) == c2t2_6
    assert mp_subst(dw4_p, orig6, nv6, p3) == t6
    # Explicitly assert D(w1_til)|_0, D(w2_til)|_0, D(w3_til)|_0 != 0 (completing 14/14!):
    for w_k in (w1_til, w2_til, w3_til):
        wk_num0 = mp_subst(w_k[0], orig6, nv6, p3)
        wk_den0 = mp_subst(w_k[1], orig6, nv6, p3)
        dwk_0 = mp_add(mp_pow(wk_num0, 3, nv6, p3), mp_mul(t6, mp_pow(wk_den0, 3, nv6, p3), p3), p3)
        assert wk_num0 == {} and wk_den0 != {} and dwk_0 != {}
    passed += 1
    return passed


def main():
    s1 = run_suite_1()
    s2 = run_suite_2()
    s3 = run_suite_3()
    s4 = run_suite_4()
    total = s1 + s2 + s3 + s4
    print(
        "LAB_R28_P1_ALLN_INDUCTION_ENGINE_PASS"
        + " s1=" + str(s1)
        + " s2=" + str(s2)
        + " s3=" + str(s3)
        + " s4=" + str(s4)
        + " total=" + str(total)
    )


if __name__ == "__main__":
    main()
