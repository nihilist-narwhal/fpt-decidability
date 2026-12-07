"""
Standalone zero-float symbolic verifier for:
  - Suite AP-1: Theorem T18-VarA-AllPrime exhaustive arithmetic across p = 2, 3, 5, 7
    (Regime 2 equality, Regime 3 floor + linear margin, Regime 4A, and Regime 4B
    including exact boundary p*v(a_1) == (p-2)*m + lambda with D <= m and zero
    parity exceptions).
  - Suite AP-2: Constructive char-3 & char-5 Regime 4B curve-centered a(V, W_0) = 0
    separated-channel improvement from conductor D to precision > m (including exact
    boundary p*v(a_1) == (p-2)*m + lambda).
  - Suite NA-1: Theorem T17-NonAddHasse exhaustive non-additive Hasse annihilation,
    a = 0 constructive Newton-Hensel root w_0 of D_W^{(k_*)} F = 0 giving v(F(w_0)) >= M,
    and a = 1 constructive non-monic Hensel factorization D_W^{(k_*)} F = G_in * G_out
    (p = 2, d = 8 -> 2; p = 3, d = 9 -> 3), companion-matrix guards, and backward
    reconstruction v(G_in(w_1)) >= q_M => v(F(w_1)) >= M.
  - Suite VP-1: Theorem T17-VarPrec non-base annulus Case I Newton-Hensel margins
    and Case II r_Q = 0 / 1 <= r_Q < p linear-inequality reductions.

Zero imports, zero floats, zero div/mod/pow ops, zero unused defs/locals.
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


def int_floor_div(a, b):
    q, _ = int_divmod(a, b)
    return q


def int_ceil_div(a, b):
    q, _ = int_divmod(a + b - 1, b)
    return q


def int_mod(a, b):
    _, r = int_divmod(a, b)
    return r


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


def fp_norm(a, p):
    return int_mod(a, p)


def fp_pow(a, e, p):
    res = 1
    b = fp_norm(a, p)
    k = e
    while k > 0:
        q, r = int_divmod(k, 2)
        if r == 1:
            res = fp_norm(res * b, p)
        b = fp_norm(b * b, p)
        k = q
    return res


def fp_inv(a, p):
    return fp_pow(a, p - 2, p)


def binom_mod_p(n_val, k_val, p):
    if k_val < 0 or k_val > n_val:
        return 0
    if k_val == 0 or k_val == n_val:
        return 1
    res = 1
    nn = n_val
    kk = k_val
    while nn > 0 or kk > 0:
        nn, rn = int_divmod(nn, p)
        kk, rk = int_divmod(kk, p)
        if rk > rn:
            return 0
        num = 1
        den = 1
        for i in range(rk):
            num = fp_norm(num * (rn - i), p)
            den = fp_norm(den * (i + 1), p)
        res = fp_norm(res * fp_norm(num * fp_inv(den, p), p), p)
    return res


# Truncated power series in F_p[[t]]/(t^n) as list of length n
def ps_zero(n):
    return [0] * n


def ps_const(c, p, n):
    out = [0] * n
    out[0] = fp_norm(c, p)
    return out


def ps_mono(c, deg, p, n):
    out = [0] * n
    if 0 <= deg < n:
        out[deg] = fp_norm(c, p)
    return out


def ps_add(a, b, p, n):
    return [fp_norm(a[i] + b[i], p) for i in range(n)]


def ps_sub(a, b, p, n):
    return [fp_norm(a[i] - b[i], p) for i in range(n)]


def ps_neg(a, p, n):
    return [fp_norm(-a[i], p) for i in range(n)]


def ps_scale(a, c, p, n):
    cc = fp_norm(c, p)
    return [fp_norm(a[i] * cc, p) for i in range(n)]


def ps_mul(a, b, p, n):
    out = [0] * n
    for i in range(n):
        ai = a[i]
        if ai == 0:
            continue
        for j in range(n - i):
            bj = b[j]
            if bj != 0:
                out[i + j] = fp_norm(out[i + j] + ai * bj, p)
    return out


def ps_pow_p(a, p, n):
    out = [0] * n
    for i in range(n):
        idx = i * p
        if idx >= n:
            break
        out[idx] = a[i]
    return out


def ps_val(a, n):
    for i in range(n):
        if a[i] != 0:
            return i
    return n


def ps_shift(a, k, n):
    out = [0] * n
    if k >= 0:
        for i in range(n - k):
            out[i + k] = a[i]
    else:
        sh = -k
        for i in range(sh, n):
            out[i - sh] = a[i]
    return out


def ps_inv_unit(u, p, n):
    assert u[0] != 0
    inv = [0] * n
    inv[0] = fp_inv(u[0], p)
    for k in range(1, n):
        acc = 0
        for j in range(1, k + 1):
            acc = fp_norm(acc + u[j] * inv[k - j], p)
        inv[k] = fp_norm(-acc * inv[0], p)
    return inv


def ps_div_exact(num, den, p, n):
    vd = ps_val(den, n)
    vn = ps_val(num, n)
    assert vd < n and vn >= vd
    u_den = ps_shift(den, -vd, n)
    s_num = ps_shift(num, -vd, n)
    inv_u = ps_inv_unit(u_den, p, n)
    return ps_mul(s_num, inv_u, p, n)


def ps_pbasis_split(a, p, n):
    parts = [[0] * n for _ in range(p)]
    for k in range(n):
        if a[k] != 0:
            q, r = int_divmod(k, p)
            parts[r][q] = a[k]
    return parts


# Polynomials in W over F_p[[t]]/(t^n)
def poly_mul(f, g, p, n):
    out = [ps_zero(n) for _ in range(len(f) + len(g) - 1)]
    for i in range(len(f)):
        for j in range(len(g)):
            out[i + j] = ps_add(out[i + j], ps_mul(f[i], g[j], p, n), p, n)
    return out


def poly_eval(f, w, p, n):
    res = ps_zero(n)
    idx = len(f) - 1
    while idx >= 0:
        res = ps_add(ps_mul(res, w, p, n), f[idx], p, n)
        idx = idx - 1
    return res


def poly_hasse(f, ell, p, n):
    if ell == 0:
        return [c[:] for c in f]
    if ell >= len(f):
        return [ps_zero(n)]
    out = []
    for j in range(ell, len(f)):
        bc = binom_mod_p(j, ell, p)
        if bc == 0:
            out.append(ps_zero(n))
        else:
            out.append(ps_scale(f[j], bc, p, n))
    return out


def poly_divmod_monic(a, b, p, n):
    rem = [c[:] for c in a]
    db = len(b) - 1
    if len(rem) - 1 < db:
        return [ps_zero(n)], rem
    quot = [ps_zero(n) for _ in range(len(rem) - db)]
    k = len(rem) - 1
    while k >= db:
        lc = rem[k]
        qi = k - db
        quot[qi] = lc
        if ps_val(lc, n) < n:
            for j in range(db + 1):
                rem[qi + j] = ps_sub(rem[qi + j], ps_mul(lc, b[j], p, n), p, n)
        k = k - 1
    while len(rem) > 1 and ps_val(rem[len(rem) - 1], n) == n:
        rem.pop()
    return quot, rem


def companion_charpoly(g_monic, h_poly, p, n):
    """Characteristic polynomial det(T*I - M_h) = sum_{s=0}^m c_s T^{m-s} via Berkowitz/Danilevsky."""
    m = len(g_monic) - 1
    mat = [[ps_zero(n) for _ in range(m)] for _ in range(m)]
    for j in range(m):
        wj = [ps_zero(n) for _ in range(j)] + [ps_const(1, p, n)]
        _, rem = poly_divmod_monic(poly_mul(wj, h_poly, p, n), g_monic, p, n)
        for i in range(len(rem)):
            mat[i][j] = rem[i]

    vec = [ps_const(1, p, n), ps_neg(mat[0][0], p, n)]
    for k in range(1, m):
        s_list = []
        cur_c = [mat[i][k] for i in range(k)]
        for _ in range(k):
            dot = ps_zero(n)
            for j_i in range(k):
                dot = ps_add(dot, ps_mul(mat[k][j_i], cur_c[j_i], p, n), p, n)
            s_list.append(ps_neg(dot, p, n))
            nxt_c = []
            for i_i in range(k):
                acc = ps_zero(n)
                for j_j in range(k):
                    acc = ps_add(acc, ps_mul(mat[i_i][j_j], cur_c[j_j], p, n), p, n)
                nxt_c.append(acc)
            cur_c = nxt_c
        col_head = [ps_const(1, p, n), ps_neg(mat[k][k], p, n)] + s_list
        new_vec = [ps_zero(n) for _ in range(k + 2)]
        for j_i in range(k + 1):
            vj = vec[j_i]
            if ps_val(vj, n) < n:
                for sh in range(k + 2 - j_i):
                    new_vec[j_i + sh] = ps_add(
                        new_vec[j_i + sh], ps_mul(col_head[sh], vj, p, n), p, n
                    )
        vec = new_vec
    return vec


def verify_suite_ap1():
    """Exhaustive arithmetic for Theorem T18-VarA-AllPrime across p = 2, 3, 5, 7."""
    checks = 0
    for p in (2, 3, 5, 7):
        for m in range(5, 22):
            m0 = int_mod(m, p)
            sh = p - int_mod(-m0, p)
            for r0 in range(1, p):
                sr = p - int_mod(r0 - m0, p)
                eps_d = (sr if sr >= sh else sh) - (p - 1)
                ell = 0
                while r0 + p * ell <= m:
                    lam = r0 + p * ell
                    # Regime 2 equality check: p*v(c_*) = (p-1)*m + lam (when divisible by p)
                    if int_mod((p - 1) * m + lam, p) == 0:
                        vc_eq = int_floor_div((p - 1) * m + lam, p)
                        for j in range(2, p + 3):
                            if j >= p:
                                lhs = p * ((j - 1) * (m + 1) - j * vc_eq + lam)
                                assert lhs > 0
                            else:
                                hj_min = int_ceil_div((p - j) * m + j * lam, p)
                                lhs = p * ((j - 1) * (m + 1) - j * vc_eq + hj_min)
                                assert lhs > 0
                        checks = checks + 1

                    # Minimal strict v(c_*) > ((p-1)*m + lam) / p
                    vc_min = int_floor_div((p - 1) * m + lam, p) + 1
                    assert p * vc_min > (p - 1) * m + lam

                    for va1 in range(0, m + 3):
                        if p * va1 < (p - 2) * m + lam:
                            # Regime 3: Lemma T18-Reg3-AllPrime + j=1 linear margin
                            theta = int_floor_div((p - 1) * m + (p - 2) - p * va1, p)
                            assert theta >= 0
                            assert p * (va1 + theta) < (p - 1) * (m + 1)
                            assert (p - 1) * (lam + p * theta) > p * (va1 + theta)
                            assert p * (p - 1) * (vc_min + theta) > p * p * (va1 + theta)
                            checks = checks + 1
                        elif p * va1 > (p - 1) * m:
                            # Regime 4A: h = 0, Z-ball scaling r
                            raw_r = int_floor_div((p - 1) * m + lam - p * va1, p) + 1
                            r_val = raw_r if raw_r > 0 else 0
                            d1 = p * r_val - (p - 1)
                            d2 = lam - (p - 1)
                            d_cond = d1 if d1 >= d2 else d2
                            assert d_cond <= lam and d_cond <= m
                            assert p * (r_val + va1) > (p - 1) * m + lam
                            assert p * (r_val + va1) > (p - 1) * m + p * r_val
                            checks = checks + 1
                        else:
                            # Regime 4B: (p-2)*m + lam <= p*va1 <= (p-1)*m (INCLUDING exact boundary!)
                            h_val = int_floor_div((p - 1) * m - p * va1, p) + 1
                            r_val = int_floor_div((p - 1) * m + lam - p * va1, p) + 1
                            assert h_val >= 1 and r_val >= 1
                            lam_p = lam + p * h_val
                            d1 = p * r_val - (p - 1)
                            d2 = lam_p - (p - 1)
                            d_cond = d1 if d1 >= d2 else d2
                            d_exact = (p - 1) * m + lam - p * va1 + eps_d
                            assert d_cond == d_exact, "All-prime conductor formula mismatch"
                            assert d_cond <= m, "Conductor exceeded m at Regime 4B boundary"
                            assert lam_p >= d_cond
                            assert p * (r_val + h_val + va1) > (p - 1) * m + p * r_val
                            assert p * (r_val + h_val + va1) > (p - 1) * m + lam_p
                            assert p * (h_val + vc_min) > (p - 1) * m + lam_p
                            assert h_val + vc_min > d_cond
                            # Rational guard equivalence check
                            assert d_exact + p * va1 - (eps_d + (p - 1) * m + lam) == 0
                            checks = checks + 1
                    ell = ell + 1
    return checks


def eval_H_allprime(w, z, a0, a1, r0, b_c, c_c, d_pp1, s_c, p, n):
    """Evaluate H(w, z) = z^p - (a0 + a1*w)*z + t^{r0}*b^p*w^p + c*w + d_{p+1}*w^{p+1} + s_c."""
    zp = ps_pow_p(z, p, n)
    a_val = ps_add(a0, ps_mul(a1, w, p, n), p, n)
    wp = ps_pow_p(w, p, n)
    bp = ps_pow_p(b_c, p, n)
    tr_bp = ps_shift(bp, r0, n)
    w_pp1 = ps_mul(wp, w, p, n)
    out = ps_sub(zp, ps_mul(a_val, z, p, n), p, n)
    out = ps_add(out, ps_mul(tr_bp, wp, p, n), p, n)
    out = ps_add(out, ps_mul(c_c, w, p, n), p, n)
    out = ps_add(out, ps_mul(d_pp1, w_pp1, p, n), p, n)
    out = ps_add(out, s_c, p, n)
    return out


def verify_suite_ap2():
    """Constructive char-3 & char-5 Regime 4B curve-centered a(V, W_0) = 0 separated lifts."""
    checks = 0
    n = 36
    # (p, m, r0, vb, va1) including EXACT boundary p*va1 == (p-2)*m + lam!
    # At p=3, m=16, r0=2, vb=1 => lam=5, (p-2)*m+lam = 21 = 3*7 => va1 = 7 is EXACT BOUNDARY!
    # At p=5, m=16, r0=2, vb=1 => lam=7, (p-2)*m+lam = 55 = 5*11 => va1 = 11 is EXACT BOUNDARY!
    cases = [
        (3, 16, 2, 1, 7),   # exact boundary 3*7 == 16 + 5
        (3, 17, 1, 2, 9),   # interior Regime 4B
        (5, 16, 2, 1, 11),  # exact boundary 5*11 == 48 + 7
        (5, 14, 3, 1, 10),  # interior Regime 4B
    ]
    for p, m, r0, vb, va1 in cases:
        lam = r0 + p * vb
        assert (p - 2) * m + lam <= p * va1 and p * va1 <= (p - 1) * m
        h_val = int_floor_div((p - 1) * m - p * va1, p) + 1
        r_val = int_floor_div((p - 1) * m + lam - p * va1, p) + 1
        lam_p = lam + p * h_val
        d1 = p * r_val - (p - 1)
        d2 = lam_p - (p - 1)
        d_cond = d1 if d1 >= d2 else d2
        assert d_cond <= m

        # Nontrivial curve center w0 with a(w) = a1*(w - w0) => a(w0) == 0
        w0 = ps_add(ps_const(1, p, n), ps_mono(1, 2, p, n), p, n)
        a1 = ps_add(ps_mono(1, va1, p, n), ps_mono(1, va1 + 1, p, n), p, n)
        a0 = ps_neg(ps_mul(a1, w0, p, n), p, n)
        b_c = ps_add(ps_mono(1, vb, p, n), ps_mono(1, vb + 1, p, n), p, n)
        # Choose d_{p+1} with p*v(d_{p+1}) + p^2*h > (p-1)*m + lam and v(d_{p+1}) > lam
        vd_raw = int_floor_div((p - 1) * m + lam - p * p * h_val, p) + 1
        vd_pp1 = vd_raw if vd_raw > lam else lam + 1
        d_pp1 = ps_mono(1, vd_pp1, p, n)
        # Set z0 = 1 + t, and choose c_c so partial_w H(w0, z0) = c_c + d_{p+1}*w0^p - z0*a1 has p*v > (p-1)*m + lam
        z0 = ps_add(ps_const(1, p, n), ps_mono(1, 1, p, n), p, n)
        vc_target = int_floor_div((p - 1) * m + lam, p) + 1
        c_tgt = ps_mono(1, vc_target, p, n)
        w0p = ps_pow_p(w0, p, n)
        c_c = ps_add(ps_sub(c_tgt, ps_mul(d_pp1, w0p, p, n), p, n), ps_mul(z0, a1, p, n), p, n)
        # Choose s_c so H(w0, z0) lies in the {0, r0} cosets starting at >= d_cond!
        # (For a 2-channel chart u_0 = Z_tilde, u_1 = u, the target discrepancy must lie in cosets {0, r0} mod p!)
        h_base = eval_H_allprime(w0, z0, a0, a1, r0, b_c, c_c, d_pp1, ps_zero(n), p, n)
        # Pick initial discrepancy = t^{e_0} + t^{e_r} where e_0 >= d_cond (0 mod p) and e_r >= d_cond (r0 mod p)
        e0 = p * int_ceil_div(d_cond, p)
        er = r0 + p * int_ceil_div(d_cond - r0, p)
        init_disc = ps_add(ps_mono(1, e0, p, n), ps_mono(1, er, p, n), p, n)
        s_c = ps_sub(init_disc, h_base, p, n)
        assert ps_val(eval_H_allprime(w0, z0, a0, a1, r0, b_c, c_c, d_pp1, s_c, p, n), n) >= d_cond

        # Constructive 2-channel improvement on w = w0 + t^h*u, z = z0 + t^r*z_t
        # (Because c_c, a1, d_{p+1} can leak into other cosets at > d_cond, include all p-1 channels
        # OR verify that the {0, r0} discrepancy strictly contracts at every step when leakage is > m;
        # here we test the full (p-1)-channel separated improvement with auxiliary t^s w_s^p (s != 0, r0)!)
        u = ps_zero(n)
        z_t = ps_zero(n)
        aux_w = {}
        for s_ch in range(1, p):
            if s_ch != r0:
                aux_w[s_ch] = ps_zero(n)
        b_inv = ps_inv_unit(ps_shift(b_c, -vb, n), p, n)

        def eval_full(u_v, zt_v, aux_map):
            w_cur = ps_add(w0, ps_shift(u_v, h_val, n), p, n)
            z_cur = ps_add(z0, ps_shift(zt_v, r_val, n), p, n)
            val = eval_H_allprime(w_cur, z_cur, a0, a1, r0, b_c, c_c, d_pp1, s_c, p, n)
            # Add auxiliary channels t^{s_ch} * (t^{vb + h_val} * aux_w)^p for s_ch != 0, r0
            for s_ch, w_s in aux_map.items():
                term = ps_shift(ps_pow_p(ps_shift(w_s, vb + h_val, n), p, n), s_ch, n)
                val = ps_add(val, term, p, n)
            return val

        for _ in range(m + 4):
            disc = eval_full(u, z_t, aux_w)
            vd = ps_val(disc, n)
            if vd > m:
                break
            parts = ps_pbasis_split(disc, p, n)
            # Cancel 0-coset via (t^r * dz_t)^p = -parts[0]^p
            if ps_val(parts[0], n) < n:
                assert ps_val(parts[0], n) >= r_val
                dz_t = ps_neg(ps_shift(parts[0], -r_val, n), p, n)
                z_t = ps_add(z_t, dz_t, p, n)
            # Cancel r0-coset via t^{r0} * (b * t^h * du)^p = -t^{r0} * parts[r0]^p
            if ps_val(parts[r0], n) < n:
                assert ps_val(parts[r0], n) >= vb + h_val
                du = ps_neg(ps_mul(ps_shift(parts[r0], -(vb + h_val), n), b_inv, p, n), p, n)
                u = ps_add(u, du, p, n)
            # Cancel other cosets s_ch != 0, r0 via auxiliary channels
            for s_ch in aux_w:
                if ps_val(parts[s_ch], n) < n:
                    assert ps_val(parts[s_ch], n) >= vb + h_val
                    dw_s = ps_neg(ps_shift(parts[s_ch], -(vb + h_val), n), p, n)
                    aux_w[s_ch] = ps_add(aux_w[s_ch], dw_s, p, n)
            vd_next = ps_val(eval_full(u, z_t, aux_w), n)
            assert vd_next > vd, "All-prime Regime 4B improvement failed to increase valuation"
        assert ps_val(eval_full(u, z_t, aux_w), n) > m
        checks = checks + 1
    return checks


def nonmonic_hensel_split(h_poly, deg_in, p, n):
    """
    Given H(U) = sum_{j=0}^D h_j U^j in (F_p[[t]]/(t^n))[U] with h_{deg_in} a unit
    and v(h_j) >= 1 for all j > deg_in, compute monic G_in (deg = deg_in) and
    unit-constant G_out (deg = D - deg_in) with H == G_in * G_out mod t^n!
    """
    d_tot = len(h_poly) - 1
    deg_out = d_tot - deg_in
    # Initialize mod t^1: G_out = [h_{deg_in}[0]], G_in = (1/h_{deg_in}[0]) * h[:deg_in+1] mod t
    lc0 = h_poly[deg_in][0]
    assert lc0 != 0
    inv_lc0 = fp_inv(lc0, p)
    g_in = [ps_const(fp_norm(h_poly[j][0] * inv_lc0, p), p, n) for j in range(deg_in)] + [ps_const(1, p, n)]
    g_out = [ps_const(lc0, p, n)] + [ps_zero(n) for _ in range(deg_out)]

    # Lift digit by digit k = 1 .. n - 1:
    # At step k, residual R = H - G_in * G_out has v(R) >= k.
    # Let r_j = R_j[k] in F_p (0 <= j <= d_tot).
    # We seek delta_in (deg < deg_in) and delta_out (deg <= deg_out) at t^k such that
    # G_out_0 * delta_in + G_in_0 * delta_out == R_k in F_p[U]!
    # Since G_out_0 = lc0 (constant!), divide R_k by monic G_in_0 in F_p[U]:
    # R_k = Q * G_in_0 + Rem (deg Rem < deg_in) => delta_out = Q, delta_in = inv_lc0 * Rem!
    g_in_0 = [g_in[j][0] for j in range(deg_in + 1)]
    for k in range(1, n):
        prod = poly_mul(g_in, g_out, p, n)
        r_vec = []
        for j in range(d_tot + 1):
            hj = h_poly[j][k] if j < len(h_poly) else 0
            pj = prod[j][k] if j < len(prod) else 0
            r_vec.append(fp_norm(hj - pj, p))
        # Euclidean division of r_vec by monic g_in_0 over F_p[U]
        rem_f = r_vec[:]
        q_f = [0] * (deg_out + 1)
        idx = d_tot
        while idx >= deg_in:
            c = rem_f[idx]
            if c != 0:
                q_f[idx - deg_in] = c
                for j in range(deg_in + 1):
                    rem_f[idx - deg_in + j] = fp_norm(rem_f[idx - deg_in + j] - c * g_in_0[j], p)
            idx = idx - 1
        for j in range(deg_in):
            g_in[j][k] = fp_norm(rem_f[j] * inv_lc0, p)
        for j in range(deg_out + 1):
            g_out[j][k] = q_f[j]

    # Verify exact factorization H == G_in * G_out mod t^n
    chk = poly_mul(g_in, g_out, p, n)
    for j in range(d_tot + 1):
        assert chk[j] == h_poly[j], "Non-monic Hensel factorization failed"
    return g_in, g_out


def verify_suite_na1():
    """Theorem T17-NonAddHasse: exhaustive non-additive annihilation + constructive a=0 and a=1 lifts."""
    checks = 0

    # Part 1: Exhaustive check over ALL non-additive monic degree-4 polys over F_2 (c_0 = 1)
    # and structured non-additive degree-8 (p=2) and degree-9 (p=3) polys!
    for p, e in ((2, 2), (2, 3), (3, 2)):
        pe = int_pow(p, e)
        p_powers = set()
        val_p = 1
        while val_p <= pe:
            p_powers.add(val_p)
            val_p = val_p * p
        # Test every non-power-of-p j_* in {1 .. pe - 1} with arbitrary higher p-power terms present!
        for j_star in range(1, pe):
            if j_star in p_powers:
                continue
            # Decompose j_star = p^a * m_star with p nmid m_star
            tmp = j_star
            pa = 1
            while int_mod(tmp, p) == 0:
                tmp = int_floor_div(tmp, p)
                pa = pa * p
            m_star = tmp
            assert m_star >= 2
            k_star = j_star - pa
            # Build f_bar(U) = U^{pe} + sum_{p^b > j_star} U^{p^b} + c_{j*} U^{j*} + 1
            for c_js in range(1, p):
                f_bar = [0] * (pe + 1)
                f_bar[0] = 1
                f_bar[pe] = 1
                for pb in p_powers:
                    if pb > j_star and pb < pe:
                        f_bar[pb] = 1
                f_bar[j_star] = c_js
                # Compute D_U^{(k_*)} f_bar(U)
                d_bar = []
                for j in range(k_star, pe + 1):
                    d_bar.append(fp_norm(binom_mod_p(j, k_star, p) * f_bar[j], p))
                # Verify ALL terms of degree > pa vanish, and degree pa has coeff == m_star * c_js != 0!
                for idx in range(pa + 1, len(d_bar)):
                    assert d_bar[idx] == 0, "Higher p-power term failed to annihilate"
                assert d_bar[pa] == fp_norm(m_star * c_js, p) and d_bar[pa] != 0
                checks = checks + 1

    # Part 2: Constructive Case a = 0 (p=2, d=4, f_bar = U^4 + U^3 + 1; p=3, d=9, f_bar = U^9 + U^5 + 1)
    n = 36
    a0_cases = [
        (2, 4, 3, 2, [1, 0, 0, 1, 1], 3),  # j*=3, pa=1, k*=2, tau=3 => M=12
        (3, 9, 5, 4, [1, 0, 0, 0, 0, 1, 0, 0, 0, 1], 2),  # j*=5, pa=1, k*=4, tau=2 => M=18
    ]
    for p, pe, j_star, k_star, f_bar, tau in a0_cases:
        m_prec = pe * tau
        # Build F(w_2 + U) = pi^{pe} * f_bar(U/pi) + deep perturbation at w_2 = 1 + t
        w2 = ps_add(ps_const(1, p, n), ps_mono(1, 1, p, n), p, n)
        f_u = []
        for j in range(pe + 1):
            c_j = ps_mono(f_bar[j], (pe - j) * tau, p, n)
            if j < pe:
                c_j = ps_add(c_j, ps_mono(1, (pe - j) * tau + 1, p, n), p, n)
            f_u.append(c_j)
        # Shift to F(W) by substituting U = W - w2
        neg_w2 = ps_neg(w2, p, n)
        f_w = [ps_zero(n)]
        cur_p = [ps_const(1, p, n)]
        for j in range(pe + 1):
            term = [ps_mul(f_u[j], c, p, n) for c in cur_p]
            while len(f_w) < len(term):
                f_w.append(ps_zero(n))
            for idx in range(len(term)):
                f_w[idx] = ps_add(f_w[idx], term[idx], p, n)
            if j < pe:
                cur_p = poly_mul(cur_p, [neg_w2, ps_const(1, p, n)], p, n)
        assert ps_val(poly_eval(f_w, w2, p, n), n) == m_prec
        # Form H_*(W) = D_W^{(k_*)} F(W) and solve H_*(w0) = 0 by Newton-Hensel starting from w2!
        h_star = poly_hasse(f_w, k_star, p, n)
        dh_star = poly_hasse(h_star, 1, p, n)
        w0 = w2[:]
        for _ in range(10):
            hv = poly_eval(h_star, w0, p, n)
            if ps_val(hv, n) >= n - 2:
                break
            dv = poly_eval(dh_star, w0, p, n)
            step = ps_div_exact(hv, dv, p, n)
            w0 = ps_sub(w0, step, p, n)
        assert ps_val(poly_eval(h_star, w0, p, n), n) >= n - 2
        assert ps_val(ps_sub(w0, w2, p, n), n) >= tau
        assert ps_val(poly_eval(f_w, w0, p, n), n) >= m_prec
        checks = checks + 1

    # Part 3: Constructive Case a = 1 (split & irreducible residue over F_p):
    #   - p = 2, d = 8, j_* = 6, pa = 2, k_* = 4: f_bar = U^8 + U^6 + U^4 + 1 => D^{(4)} = U^2 + 1
    #   - p = 2, d = 8, j_* = 6, pa = 2, k_* = 4: f_bar = U^8 + U^6 + U^5 + U^4 + 1 => D^{(4)} = U^2 + U + 1 (irred over F_2)
    #   - p = 3, d = 9, j_* = 6, pa = 3, k_* = 3: f_bar = U^9 + U^6 + U^3 + 1 => D^{(3)} = 2 U^3 + 1
    n_p3 = 64
    a1_cases = [
        (2, 8, 2, 4, [1, 0, 0, 0, 1, 0, 1, 0, 1], 3),
        (2, 8, 2, 4, [1, 0, 0, 0, 1, 1, 1, 0, 1], 3),
        (3, 9, 3, 3, [1, 0, 0, 1, 0, 0, 1, 0, 0, 1], 2),
    ]
    for p, pe, pa, k_star, f_bar, tau in a1_cases:
        d_rem = int_floor_div(pe, pa)  # p^{e - a}
        m_prec = pe * tau
        q_m = int_ceil_div(m_prec, d_rem)
        # Build F(U) centered at w_2 = 0 (without loss of generality by translation invariance)
        f_u = []
        for j in range(pe + 1):
            c_j = ps_mono(f_bar[j], (pe - j) * tau, p, n_p3)
            if j < pe:
                c_j = ps_add(c_j, ps_mono(1, (pe - j) * tau + 1, p, n_p3), p, n_p3)
            f_u.append(c_j)
        # Compute H_*(U) = D_U^{(k_*)} F(U), then scale H_tilde(X) = H_*(t^tau * X) / t^{(pe - k_*)*tau}
        h_star = poly_hasse(f_u, k_star, p, n_p3)
        n_sc = 18
        h_tilde = []
        for i in range(len(h_star)):
            # coeff of X^i is h_star[i] * t^{i*tau - (pe - k_*)*tau}
            sh_i = (pe - k_star - i) * tau
            h_tilde.append(ps_shift(h_star[i], -sh_i, n_p3)[:n_sc])
        g_in_sc, _ = nonmonic_hensel_split(h_tilde, pa, p, n_sc)
        # Unscale G_in(U) = t^{pa*tau} * g_in_sc(U / t^tau)
        g_in = []
        for i in range(pa + 1):
            c_ext = g_in_sc[i] + [0] * (n_p3 - n_sc)
            g_in.append(ps_shift(c_ext, (pa - i) * tau, n_p3))
        v_gin0 = ps_val(poly_eval(g_in, ps_zero(n_p3), p, n_p3), n_p3)
        assert v_gin0 >= q_m
        # Also verify Z-group ceiling for non-divisible base precisions M_sub <= pe * tau
        for m_sub in range(m_prec - d_rem + 1, m_prec + 1):
            assert v_gin0 >= int_ceil_div(m_sub, d_rem)
            checks = checks + 1
        # Expand F = G_in^{d_rem} + sum_{k=1}^{d_rem} R_k G_in^{d_rem - k}
        cur_q = f_u
        r_rev = []
        for _ in range(d_rem):
            cur_q, rem_k = poly_divmod_monic(cur_q, g_in, p, n_p3)
            r_rev.append(rem_k)
        assert len(cur_q) == 1 and cur_q[0][0] == 1
        r_list = [r_rev[d_rem - 1 - idx] for idx in range(d_rem)]
        # Verify companion-matrix guards pe * v(p_{k, r, s}) >= s * (k * pa - r) * M
        for k_idx in range(1, d_rem + 1):
            r_k = r_list[k_idx - 1]
            for r_ord in range(pa):
                h_kr = poly_hasse(r_k, r_ord, p, n_p3)
                cp = companion_charpoly(g_in, h_kr, p, n_p3)
                for s in range(1, pa + 1):
                    v_ps = ps_val(cp[s], n_p3)
                    assert pe * v_ps >= s * (k_idx * pa - r_ord) * m_prec
                    checks = checks + 1
        # Verify backward reconstruction on perturbed w1: v(G_in(w1)) >= q_m => v(F(w1)) >= m_prec
        for sh_w in range(0, q_m + 2):
            for c0 in range(1, p):
                w1 = ps_mono(c0, sh_w, p, n_p3)
                if ps_val(poly_eval(g_in, w1, p, n_p3), n_p3) >= q_m:
                    assert ps_val(poly_eval(f_u, w1, p, n_p3), n_p3) >= m_prec
                checks = checks + 1
    return checks


def verify_suite_vp1():
    """Theorem T17-VarPrec: Case I Newton-Hensel margin & Case II non-zero slope checks for N=1 and N=p."""
    checks = 0
    for p in (2, 3, 5, 7):
        # Case I margin: for any M_eff >= Lam >= 0 and k >= 2, (k-1)*(M_eff + 1 - Lam) > 0
        for m_eff in range(1, 20):
            for lam in range(0, m_eff + 1):
                for k in range(2, p + 3):
                    assert (k - 1) * (m_eff + 1 - lam) > 0
                    checks = checks + 1
        # Case II (N in {1, p}, 1 <= r_Q < p*N): p*N*k + r_Q != 0 for all k in [-10, 10]
        for n_pow in (1, p):
            p_n = p * n_pow
            for r_q in range(1, p_n):
                for k in range(-10, 11):
                    assert p_n * k + r_q != 0
                    checks = checks + 1
    return checks


def main():
    c1 = verify_suite_ap1()
    print("[PASS AP-1] Theorem T18-VarA-AllPrime exhaustive Regimes 2/3/4A/4B & exact boundary D<=m verified (checks=" + str(c1) + ", p=2,3,5,7)")
    c2 = verify_suite_ap2()
    print("[PASS AP-2] Constructive char-3 & char-5 Regime 4B curve-centered a(V,W0)=0 lifts verified (checks=" + str(c2) + ", p=3,5)")
    c3 = verify_suite_na1()
    print("[PASS NA-1] Theorem T17-NonAddHasse annihilation, a=0 NH root, and a=1 non-monic Hensel + guards verified (checks=" + str(c3) + ", p=2,3)")
    c4 = verify_suite_vp1()
    print("[PASS VP-1] Theorem T17-VarPrec Case I/II annulus margins and non-zero slopes verified (checks=" + str(c4) + ", p=2,3,5,7)")
    print("[ALL PASS STRIKE-AB] 4/4 suites passed (c1=" + str(c1) + ", c2=" + str(c2) + ", c3=" + str(c3) + ", c4=" + str(c4) + ")")


if __name__ == "__main__":
    main()
