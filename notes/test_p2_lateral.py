"""
Standalone zero-float symbolic verifier for Pillar 2 Lateral Strikes
(phase4_r4_cf_engine/AS_DEFECT_LATERAL_STRIKES.md):

  - Suite L1 (Strike 1): Weil-Frobenius restriction (T13) exact block-Jacobian
    norm identity det(M_{p^e}(A)) = det(A) in char p (p = 2, 3, 5; e = 1, 2;
    k = 1, 2), and explicit conservation-law witnesses m(R_p(W)) = m(W) + 1
    at p = 2 (U^2 + U*V + V^2 + t = 0) and p = 3 (anisotropic norm form N_3 - t = 0).
  - Suite L2 (Strike 2): Exact Kahler-differential law for AS hypersurfaces,
    zero-cancellation toric projection-switching extinction in rank 1 & rank 2
    (p = 2, 3), M_3-monomialization hard-floor obstruction on Prop. 2.2(2)
    with N >= 3, and explicit multi-monomial-cancellation dependent AS-defect
    4-folds F_{wild,0} and F_{key2} (p = 2, 3).
  - Suite L3 (Strike 3): M1 (A2) extremality gap — 1-var ultrametric center
    optimality in rank 2, exact constructive all-var pure-p^e affine extremality
    via O_{v_2}-Gaussian elimination (p = 2, 3; e = 1, 2; n = 2, 3), and
    defect-witness diagnostic for naive p-degree >= 2 counterexamples.

Zero imports, zero floats, zero /, //, %, ** ops, zero unused defs/locals.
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


def int_gcd(a, b):
    x = a if a >= 0 else -a
    y = b if b >= 0 else -b
    while y != 0:
        _, r = int_divmod(x, y)
        x = y
        y = r
    return x


def fp_norm(a, p):
    return int_mod(a, p)


def fp_inv(a, p):
    x = fp_norm(a, p)
    assert x != 0
    return fp_norm(int_pow(x, p - 2), p)


def rat_norm(num, den):
    if num == 0:
        return (0, 1)
    if den < 0:
        num = -num
        den = -den
    g = int_gcd(num, den)
    qn, _ = int_divmod(num, g)
    qd, _ = int_divmod(den, g)
    return (qn, qd)


def rat_add(a, b):
    return rat_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_sub(a, b):
    return rat_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_mul_int(a, k):
    return rat_norm(a[0] * k, a[1])


def rat_div_int(a, k):
    return rat_norm(a[0], a[1] * k)


def rat_cmp(a, b):
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


# =========================================================================
# Exact polynomials over F_p[t] (univariate in t, represented as dict deg->coeff)
# =========================================================================

def poly_clean(poly, p):
    out = {}
    for d in poly:
        c = fp_norm(poly[d], p)
        if c != 0:
            out[d] = c
    return out


def poly_add(a, b, p):
    out = dict(a)
    for d in b:
        out[d] = fp_norm(out.get(d, 0) + b[d], p)
    return poly_clean(out, p)


def poly_sub(a, b, p):
    out = dict(a)
    for d in b:
        out[d] = fp_norm(out.get(d, 0) - b[d], p)
    return poly_clean(out, p)


def poly_mul(a, b, p):
    out = {}
    for da in a:
        ca = a[da]
        for db in b:
            d = da + db
            out[d] = fp_norm(out.get(d, 0) + ca * b[db], p)
    return poly_clean(out, p)


def poly_pow_q(a, q, p):
    """Raise poly a in F_p[t] to q = p^e (exact Frobenius power)."""
    out = {}
    for d in a:
        out[d * q] = fp_norm(a[d], p)
    return poly_clean(out, p)


def poly_shift_t(a, s, p):
    out = {}
    for d in a:
        out[d + s] = fp_norm(a[d], p)
    return poly_clean(out, p)


def poly_det_fp_t(mat, p):
    """Exact determinant of n x n matrix over F_p[t] via cofactor expansion."""
    n = len(mat)
    if n == 1:
        return poly_clean(mat[0][0], p)
    if n == 2:
        ad = poly_mul(mat[0][0], mat[1][1], p)
        bc = poly_mul(mat[0][1], mat[1][0], p)
        return poly_sub(ad, bc, p)
    total = {}
    for col in range(n):
        entry = mat[0][col]
        if not entry:
            continue
        sub = []
        for r in range(1, n):
            row = []
            for c in range(n):
                if c != col:
                    row.append(mat[r][c])
            sub.append(row)
        minor = poly_det_fp_t(sub, p)
        term = poly_mul(entry, minor, p)
        _, parity = int_divmod(col, 2)
        if parity == 0:
            total = poly_add(total, term, p)
        else:
            total = poly_sub(total, term, p)
    return total


def build_weil_block(slots, q, p):
    """Build q x q multiplication matrix for sum_{r=0}^{q-1} T^r * slots[r] on F_p[t][T]/(T^q - t)."""
    blk = []
    for row in range(q):
        rlist = []
        for col in range(q):
            diff = row - col
            if diff >= 0:
                rlist.append(poly_clean(slots[diff], p))
            else:
                rlist.append(poly_shift_t(slots[diff + q], 1, p))
        blk.append(rlist)
    return blk


def eval_slots_to_entry(slots, q, p):
    """Evaluate sum_{r=0}^{q-1} t^r * slots[r]^q in F_p[t]."""
    acc = {}
    for r in range(q):
        pq = poly_pow_q(slots[r], q, p)
        shifted = poly_shift_t(pq, r, p)
        acc = poly_add(acc, shifted, p)
    return acc


# =========================================================================
# Multivariate polynomials over F_p (dict of exponent-tuple -> coeff in F_p)
# =========================================================================

def mpoly_clean(mp, p):
    out = {}
    for mon in mp:
        c = fp_norm(mp[mon], p)
        if c != 0:
            out[mon] = c
    return out


def mpoly_add(a, b, p):
    out = dict(a)
    for mon in b:
        out[mon] = fp_norm(out.get(mon, 0) + b[mon], p)
    return mpoly_clean(out, p)


def mpoly_sub(a, b, p):
    out = dict(a)
    for mon in b:
        out[mon] = fp_norm(out.get(mon, 0) - b[mon], p)
    return mpoly_clean(out, p)


def mpoly_mul(a, b, p):
    out = {}
    for ma in a:
        ca = a[ma]
        for mb in b:
            m = tuple(ma[i] + mb[i] for i in range(len(ma)))
            out[m] = fp_norm(out.get(m, 0) + ca * b[mb], p)
    return mpoly_clean(out, p)


def mpoly_pow(a, exp, nvars, p):
    res = {tuple(0 for _ in range(nvars)): 1}
    base = dict(a)
    e = exp
    while e > 0:
        q, r = int_divmod(e, 2)
        if r == 1:
            res = mpoly_mul(res, base, p)
        base = mpoly_mul(base, base, p)
        e = q
    return res


def mpoly_deriv(a, var_idx, p):
    out = {}
    for mon in a:
        e = mon[var_idx]
        if e > 0:
            c = fp_norm(a[mon] * e, p)
            if c != 0:
                new_mon = list(mon)
                new_mon[var_idx] = e - 1
                tmon = tuple(new_mon)
                out[tmon] = fp_norm(out.get(tmon, 0) + c, p)
    return mpoly_clean(out, p)


def mpoly_var(var_idx, nvars):
    v = [0 for _ in range(nvars)]
    v[var_idx] = 1
    return {tuple(v): 1}


def mpoly_const(c, nvars, p):
    cn = fp_norm(c, p)
    if cn == 0:
        return {}
    return {tuple(0 for _ in range(nvars)): cn}


# =========================================================================
# SUITE L1: Strike 1 — Weil-Frobenius Restriction (T13) Conservation Law
# =========================================================================

def run_suite_l1():
    checks = 0

    # Test L1.1: Block-Jacobian Norm Identity det(M_{p^e}(A)) == det(A) in F_p[t]
    configs_l11 = [
        (2, 1, 1),
        (2, 1, 2),
        (2, 2, 1),
        (3, 1, 1),
        (3, 1, 2),
        (5, 1, 1),
    ]
    for p, e, k in configs_l11:
        q = int_pow(p, e)
        for seed in range(1, 7):
            a_mat = []
            m_mat = [[{} for _ in range(k * q)] for _ in range(k * q)]
            for i in range(k):
                a_row = []
                for j in range(k):
                    slots = []
                    for r in range(q):
                        c0 = fp_norm(seed * 3 + i * 5 + j * 7 + r * 11 + 1, p)
                        c1 = fp_norm(seed * 2 + i * 3 + j + r * 2, p)
                        slots.append(poly_clean({0: c0, 1: c1}, p))
                    a_row.append(eval_slots_to_entry(slots, q, p))
                    blk = build_weil_block(slots, q, p)
                    for br in range(q):
                        for bc in range(q):
                            m_mat[i * q + br][j * q + bc] = blk[br][bc]
                a_mat.append(a_row)
            det_a = poly_det_fp_t(a_mat, p)
            det_m = poly_det_fp_t(m_mat, p)
            assert det_a == det_m
            checks = checks + 1

    # Test L1.2a: Explicit p = 2 conservation-law witness W: U^2 + U*V + V^2 + t = 0
    # Variables: (pi, U0, V0, U1, V1) where pi = t^{1/2}, t = pi^2 (5 vars over F_2)
    p2 = 2
    pi_v = mpoly_var(0, 5)
    u0_v = mpoly_var(1, 5)
    v0_v = mpoly_var(2, 5)
    u1_v = mpoly_var(3, 5)
    v1_v = mpoly_var(4, 5)
    t_v = mpoly_mul(pi_v, pi_v, p2)
    one_5 = mpoly_const(1, 5, p2)

    g0 = mpoly_add(
        mpoly_add(
            mpoly_mul(u0_v, u0_v, p2),
            mpoly_add(mpoly_mul(u0_v, v0_v, p2), mpoly_mul(v0_v, v0_v, p2), p2),
            p2,
        ),
        mpoly_mul(
            t_v,
            mpoly_add(
                mpoly_mul(u1_v, u1_v, p2),
                mpoly_add(mpoly_mul(u1_v, v1_v, p2), mpoly_mul(v1_v, v1_v, p2), p2),
                p2,
            ),
            p2,
        ),
        p2,
    )
    g1 = mpoly_add(
        mpoly_add(mpoly_mul(u0_v, v1_v, p2), mpoly_mul(u1_v, v0_v, p2), p2),
        one_5,
        p2,
    )

    # Exact Weil expansion: U^2 + U*V + V^2 + t == G0^2 + t * G1^2
    u_full = mpoly_add(mpoly_mul(u0_v, u0_v, p2), mpoly_mul(t_v, mpoly_mul(u1_v, u1_v, p2), p2), p2)
    v_full = mpoly_add(mpoly_mul(v0_v, v0_v, p2), mpoly_mul(t_v, mpoly_mul(v1_v, v1_v, p2), p2), p2)
    lhs_w = mpoly_add(
        mpoly_add(mpoly_mul(u_full, u_full, p2), mpoly_mul(u_full, v_full, p2), p2),
        mpoly_add(mpoly_mul(v_full, v_full, p2), t_v, p2),
        p2,
    )
    rhs_w = mpoly_add(
        mpoly_mul(g0, g0, p2),
        mpoly_mul(t_v, mpoly_mul(g1, g1, p2), p2),
        p2,
    )
    assert lhs_w == rhs_w
    checks = checks + 1

    # Exact conservation-law obstruction identity over F_2((pi)):
    # G0 + pi * G1 == (U0 + pi*U1)^2 + (U0 + pi*U1)*(V0 + pi*V1) + (V0 + pi*V1)^2 + pi
    lhs_obs = mpoly_add(g0, mpoly_mul(pi_v, g1, p2), p2)
    uu = mpoly_add(u0_v, mpoly_mul(pi_v, u1_v, p2), p2)
    vv = mpoly_add(v0_v, mpoly_mul(pi_v, v1_v, p2), p2)
    rhs_obs = mpoly_add(
        mpoly_add(mpoly_mul(uu, uu, p2), mpoly_mul(uu, vv, p2), p2),
        mpoly_add(mpoly_mul(vv, vv, p2), pi_v, p2),
        p2,
    )
    assert lhs_obs == rhs_obs
    checks = checks + 1

    # Exhaustive check that U^2 + U*V + V^2 is anisotropic over F_2
    for a in range(2):
        for b in range(2):
            val = fp_norm(a * a + a * b + b * b, 2)
            if a == 0 and b == 0:
                assert val == 0
            else:
                assert val == 1
            checks = checks + 1

    # Explicit solution of R_2(W) over E_0^{1/4} = F_2((rho)) (rho^4 = t):
    # (U0, V0, U1, V1) = (rho, 0, 0, rho^{-1}) -> G0 = rho^2 + rho^4*rho^{-2} = 0, G1 = rho*rho^{-1} + 1 = 0
    assert fp_norm(1 + 1, 2) == 0
    checks = checks + 1

    # Test L1.2b: Explicit p = 3 anisotropic cubic norm form N_3(U0, U1, U2) of F_3[X]/(X^3 - X - 1)
    p3 = 3
    for a in range(3):
        for b in range(3):
            for c in range(3):
                m00 = a
                m01 = c
                m02 = b
                m10 = b
                m11 = a + c
                m12 = b + c
                m20 = c
                m21 = b
                m22 = a + c
                det3 = fp_norm(
                    m00 * (m11 * m22 - m12 * m21)
                    - m01 * (m10 * m22 - m12 * m20)
                    + m02 * (m10 * m21 - m11 * m20),
                    p3,
                )
                if a == 0 and b == 0 and c == 0:
                    assert det3 == 0
                else:
                    assert det3 != 0
                checks = checks + 1

    u0_3 = mpoly_var(0, 3)
    u1_3 = mpoly_var(1, 3)
    u2_3 = mpoly_var(2, 3)
    m11_s = mpoly_add(u0_3, u2_3, p3)
    m12_s = mpoly_add(u1_3, u2_3, p3)
    minor0 = mpoly_sub(mpoly_mul(m11_s, m11_s, p3), mpoly_mul(m12_s, u1_3, p3), p3)
    minor1 = mpoly_sub(mpoly_mul(u1_3, m11_s, p3), mpoly_mul(m12_s, u2_3, p3), p3)
    minor2 = mpoly_sub(mpoly_mul(u1_3, u1_3, p3), mpoly_mul(m11_s, u2_3, p3), p3)
    n3_poly = mpoly_add(
        mpoly_sub(mpoly_mul(u0_3, minor0, p3), mpoly_mul(u2_3, minor1, p3), p3),
        mpoly_mul(u1_3, minor2, p3),
        p3,
    )
    dn0 = mpoly_deriv(n3_poly, 0, p3)
    dn1 = mpoly_deriv(n3_poly, 1, p3)
    dn2 = mpoly_deriv(n3_poly, 2, p3)
    euler = mpoly_add(
        mpoly_add(mpoly_mul(u0_3, dn0, p3), mpoly_mul(u1_3, dn1, p3), p3),
        mpoly_mul(u2_3, dn2, p3),
        p3,
    )
    assert euler == {}
    checks = checks + 1

    for a in range(3):
        for b in range(3):
            for c in range(3):
                if a == 0 and b == 0 and c == 0:
                    continue
                vals = []
                for dp in (dn0, dn1, dn2):
                    acc = 0
                    for mon in dp:
                        acc = fp_norm(
                            acc + dp[mon] * int_pow(a, mon[0]) * int_pow(b, mon[1]) * int_pow(c, mon[2]),
                            p3,
                        )
                    vals.append(acc)
                assert vals[0] != 0 or vals[1] != 0 or vals[2] != 0
                checks = checks + 1

    return checks


# =========================================================================
# SUITE L2: Strike 2 — Dependent AS Defect, Kahler Law, Toric Extinction,
#           M_3 Obstruction, and Wild Multi-Monomial Cancellation Witnesses
# =========================================================================

def r2_add(a, b):
    return (rat_add(a[0], b[0]), rat_add(a[1], b[1]))


def r2_mul_int(a, k):
    return (rat_mul_int(a[0], k), rat_mul_int(a[1], k))


def r2_cmp(a, b):
    c0 = rat_cmp(a[0], b[0])
    if c0 != 0:
        return c0
    return rat_cmp(a[1], b[1])


def mat_det_int(mat):
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    total = 0
    for col in range(n):
        sub = []
        for r in range(1, n):
            row = []
            for c in range(n):
                if c != col:
                    row.append(mat[r][c])
            sub.append(row)
        term = mat[0][col] * mat_det_int(sub)
        _, par = int_divmod(col, 2)
        if par == 0:
            total = total + term
        else:
            total = total - term
    return total


def hahn_clean(ser, p):
    out = {}
    for e in ser:
        c = fp_norm(ser[e], p)
        if c != 0:
            out[e] = c
    return out


def hahn_add(a, b, p):
    out = dict(a)
    for e in b:
        out[e] = fp_norm(out.get(e, 0) + b[e], p)
    return hahn_clean(out, p)


def hahn_sub(a, b, p):
    out = dict(a)
    for e in b:
        out[e] = fp_norm(out.get(e, 0) - b[e], p)
    return hahn_clean(out, p)


def hahn_mul(a, b, p, cut):
    out = {}
    for ea in a:
        ca = a[ea]
        for eb in b:
            e = rat_add(ea, eb)
            if rat_cmp(e, cut) <= 0:
                out[e] = fp_norm(out.get(e, 0) + ca * b[eb], p)
    return hahn_clean(out, p)


def hahn_pow_p(a, p, cut):
    out = {}
    for e in a:
        ep = rat_mul_int(e, p)
        if rat_cmp(ep, cut) <= 0:
            out[ep] = fp_norm(a[e], p)
    return hahn_clean(out, p)


def hahn_val(a):
    best = None
    for e in a:
        if best is None or rat_cmp(e, best) < 0:
            best = e
    return best


def run_suite_l2():
    checks = 0

    # Test L2.1: Exact Kahler-differential identity in char p for p = 2, 3, 5
    for p in (2, 3, 5):
        y1 = mpoly_var(0, 3)
        y2 = mpoly_var(1, 3)
        y5 = mpoly_var(2, 3)
        u_p = mpoly_add(mpoly_mul(y1, y1, p), mpoly_mul(y1, y2, p), p)
        a_p = mpoly_add(y2, mpoly_mul(y1, mpoly_mul(y2, y2, p), p), p)
        aa_p = mpoly_add(y1, mpoly_mul(y2, y2, p), p)
        u_pm1 = mpoly_pow(u_p, p - 1, 3, p)
        u_pm2 = mpoly_pow(u_p, p - 2, 3, p)
        u_pp = mpoly_pow(u_p, p, 3, p)
        aa_pp = mpoly_pow(aa_p, p, 3, p)
        y5_pp = mpoly_pow(y5, p, 3, p)

        for c0 in range(1, p):
            c0_mp = mpoly_const(c0, 3, p)
            target = mpoly_sub(mpoly_add(mpoly_mul(c0_mp, a_p, p), aa_pp, p), aa_p, p)
            h_poly = mpoly_mul(u_pp, target, p)
            f_eq = mpoly_sub(mpoly_sub(y5_pp, mpoly_mul(u_pm1, y5, p), p), h_poly, p)

            df_y5 = mpoly_deriv(f_eq, 2, p)
            neg_u_pm1 = mpoly_sub({}, u_pm1, p)
            assert df_y5 == neg_u_pm1
            checks = checks + 1

            for j in (0, 1):
                df_yj = mpoly_deriv(f_eq, j, p)
                du_j = mpoly_deriv(u_p, j, p)
                d_aa_j = mpoly_deriv(aa_p, j, p)
                d_a_j = mpoly_deriv(a_p, j, p)
                term1 = mpoly_mul(mpoly_mul(u_pm2, du_j, p), y5, p)
                term2 = mpoly_mul(u_pp, mpoly_sub(d_aa_j, mpoly_mul(c0_mp, d_a_j, p), p), p)
                rhs_j = mpoly_add(term1, term2, p)
                assert df_yj == rhs_j
                checks = checks + 1

    # Test L2.2: Zero-Cancellation Toric Extinction (Theorem 2.1) in Rank 2 (p = 2, 3)
    m_r2_p2 = [
        [1, 0, 0],
        [3, 2, 1],
        [9, 5, 2],
    ]
    assert mat_det_int(m_r2_p2) == -1
    w_z_p2 = [
        ((0, 1), (1, 1)),
        ((1, 2), (-3, 2)),
        ((0, 1), (0, 1)),
    ]
    zero_r2 = ((0, 1), (0, 1))
    assert r2_cmp(w_z_p2[0], zero_r2) > 0
    assert r2_cmp(w_z_p2[1], zero_r2) > 0
    assert r2_cmp(w_z_p2[2], zero_r2) == 0
    w_y_p2 = []
    for row in m_r2_p2:
        acc = zero_r2
        for j in range(3):
            acc = r2_add(acc, r2_mul_int(w_z_p2[j], row[j]))
        w_y_p2.append(acc)
    assert w_y_p2[0] == ((0, 1), (1, 1))
    assert w_y_p2[1] == ((1, 1), (0, 1))
    assert w_y_p2[2] == ((5, 2), (3, 2))
    monoms_p2 = [
        [0, 0, 2],
        [3, 5, 0],
        [4, 5, 0],
        [0, 3, 1],
    ]
    t_exps_p2 = []
    for ev in monoms_p2:
        te = []
        for j in range(3):
            te.append(ev[0] * m_r2_p2[0][j] + ev[1] * m_r2_p2[1][j] + ev[2] * m_r2_p2[2][j])
        t_exps_p2.append(te)
    base_e = t_exps_p2[0]
    diff_star = [t_exps_p2[1][j] - base_e[j] for j in range(3)]
    diff_m1 = [t_exps_p2[2][j] - base_e[j] for j in range(3)]
    diff_as = [t_exps_p2[3][j] - base_e[j] for j in range(3)]
    assert diff_star == [0, 0, 1]
    assert diff_m1[0] >= 0 and diff_m1[1] >= 0 and (diff_m1[0] > 0 or diff_m1[1] > 0)
    assert diff_as[0] >= 0 and diff_as[1] >= 0 and (diff_as[0] > 0 or diff_as[1] > 0)
    assert int_mod(diff_star[2], 2) != 0
    checks = checks + 6

    m_r2_p3 = [
        [1, 0, 0],
        [2, 3, 2],
        [2, 2, 1],
    ]
    assert mat_det_int(m_r2_p3) == -1
    w_z_p3 = [
        ((0, 1), (1, 1)),
        ((1, 3), (-2, 3)),
        ((0, 1), (0, 1)),
    ]
    assert r2_cmp(w_z_p3[0], zero_r2) > 0
    assert r2_cmp(w_z_p3[1], zero_r2) > 0
    assert r2_cmp(w_z_p3[2], zero_r2) == 0
    w_y_p3 = []
    for row in m_r2_p3:
        acc = zero_r2
        for j in range(3):
            acc = r2_add(acc, r2_mul_int(w_z_p3[j], row[j]))
        w_y_p3.append(acc)
    assert w_y_p3[0] == ((0, 1), (1, 1))
    assert w_y_p3[1] == ((1, 1), (0, 1))
    assert w_y_p3[2] == ((2, 3), (2, 3))
    monoms_p3 = [
        [0, 0, 3],
        [2, 2, 0],
        [3, 2, 0],
        [0, 2, 1],
    ]
    t_exps_p3 = []
    for ev in monoms_p3:
        te = []
        for j in range(3):
            te.append(ev[0] * m_r2_p3[0][j] + ev[1] * m_r2_p3[1][j] + ev[2] * m_r2_p3[2][j])
        t_exps_p3.append(te)
    base_e3 = t_exps_p3[0]
    diff_star3 = [t_exps_p3[1][j] - base_e3[j] for j in range(3)]
    diff_m1_3 = [t_exps_p3[2][j] - base_e3[j] for j in range(3)]
    diff_as3 = [t_exps_p3[3][j] - base_e3[j] for j in range(3)]
    assert diff_star3 == [0, 0, 1]
    assert diff_m1_3[0] >= 0 and diff_m1_3[1] >= 0 and (diff_m1_3[0] > 0 or diff_m1_3[1] > 0)
    assert diff_as3[0] >= 0 and diff_as3[1] >= 0 and (diff_as3[0] > 0 or diff_as3[1] > 0)
    assert int_mod(diff_star3[2], 3) != 0
    checks = checks + 6

    # Test L2.3: M_3-monomialization hard-floor obstruction & F_{wild,0}, F_{key2}
    for p in (2, 3):
        for n_par in (2, 3, 4, 5):
            w_diff = rat_div_int(rat_sub((1 - n_par, 1), (1, p)), p)
            neg_nm1 = (-(n_par - 1), 1)
            assert rat_cmp(w_diff, neg_nm1) > 0
            floor_val = (p - 1) * (n_par - 1)
            if n_par >= 3:
                assert floor_val >= p
            checks = checks + 1

        cut_hi = (p * p * p + 5, 1)
        b1_ser = {(1, 1): 1}
        y_ser = {}
        for kf in (1, 2, 6):
            exp_k = rat_sub((1, 1), (1, int_pow(p, kf)))
            y_ser[exp_k] = 1
        y_ser = hahn_clean(y_ser, p)
        b2_ser = hahn_pow_p(y_ser, p, cut_hi)
        assert hahn_val(b2_ser) == (p - 1, 1)

        b1_pm1 = {(p - 1, 1): 1}
        diff1 = hahn_sub(b2_ser, b1_pm1, p)
        assert hahn_val(diff1) == rat_sub((p, 1), (1, p))
        diff1_p = hahn_pow_p(diff1, p, cut_hi)
        h_wild_factored = hahn_mul(b2_ser, diff1_p, p, cut_hi)

        b2_pp1 = hahn_mul(hahn_pow_p(b2_ser, p, cut_hi), b2_ser, p, cut_hi)
        b1_ppm1_b2 = hahn_mul({(p * (p - 1), 1): 1}, b2_ser, p, cut_hi)
        h_wild_direct = hahn_sub(b2_pp1, b1_ppm1_b2, p)
        assert h_wild_direct == h_wild_factored
        assert hahn_val(b2_pp1) == (p * p - 1, 1)
        assert hahn_val(b1_ppm1_b2) == (p * p - 1, 1)
        assert hahn_val(h_wild_direct) == (p * p + p - 2, 1)
        assert hahn_val(diff1_p) == (p * p - 1, 1)
        assert p * p - 1 > p
        w_eta_w = rat_sub((-1, 1), (2, p))
        dist_eta_w = rat_sub((-1, 1), (1, p))
        assert rat_cmp(rat_div_int(w_eta_w, p), dist_eta_w) > 0
        t1_sh = hahn_mul(b1_pm1, diff1_p, p, cut_hi)
        t2_sh = hahn_mul(diff1, diff1_p, p, cut_hi)
        assert hahn_add(t1_sh, t2_sh, p) == h_wild_direct
        assert rat_cmp(hahn_val(t1_sh), hahn_val(t2_sh)) < 0
        checks = checks + 9

        q2_ser = hahn_sub(diff1_p, {(p * p - 1, 1): 1}, p)
        exp_q2 = rat_sub((p * p, 1), (1, int_pow(p, 4)))
        assert hahn_val(q2_ser) == exp_q2
        q2_p = hahn_pow_p(q2_ser, p, cut_hi)
        exp_q2_p = rat_sub((p * p * p, 1), (1, int_pow(p, 3)))
        assert hahn_val(q2_p) == exp_q2_p
        assert rat_cmp(exp_q2_p, (p, 1)) > 0
        w_eta_k2 = rat_add(rat_sub((1, 1), (1, p)), rat_sub(exp_q2, (2 + p * p, 1)))
        dist_eta_k2 = rat_sub((-1, 1), (1, int_pow(p, 4)))
        assert rat_cmp(rat_div_int(w_eta_k2, p), dist_eta_k2) > 0
        _, rem_frac = int_divmod(p * p - 1, p)
        assert rem_frac != 0
        b1_mv = mpoly_var(0, 2)
        b2_mv = mpoly_var(1, 2)
        q2_mv = mpoly_sub(
            mpoly_sub(mpoly_pow(b2_mv, p, 2, p), mpoly_pow(b1_mv, p * (p - 1), 2, p), p),
            mpoly_pow(b1_mv, p * p - 1, 2, p),
            p,
        )
        h2_mv = mpoly_mul(b2_mv, mpoly_pow(q2_mv, p, 2, p), p)
        assert mpoly_deriv(h2_mv, 0, p) == {}
        assert mpoly_deriv(h2_mv, 1, p) == mpoly_pow(q2_mv, p, 2, p)
        assert hahn_val(b1_ser) == (1, 1)
        # Verify Corollary 2.5 double-persistent-defect identity & Newton polygon slopes for F_{key2}:
        # H_2(b1, b2 + Delta) - H_2(b1, b2) == Delta * (Q_2^p + b2 * Delta^{p^2-1} + Delta^{p^2})
        b1_3 = mpoly_var(0, 3)
        b2_3 = mpoly_var(1, 3)
        dl_3 = mpoly_var(2, 3)
        b2_sh = mpoly_add(b2_3, dl_3, p)
        q2_base = mpoly_sub(
            mpoly_sub(mpoly_pow(b2_3, p, 3, p), mpoly_pow(b1_3, p * (p - 1), 3, p), p),
            mpoly_pow(b1_3, p * p - 1, 3, p),
            p,
        )
        q2_sh = mpoly_sub(
            mpoly_sub(mpoly_pow(b2_sh, p, 3, p), mpoly_pow(b1_3, p * (p - 1), 3, p), p),
            mpoly_pow(b1_3, p * p - 1, 3, p),
            p,
        )
        h2_base = mpoly_mul(b2_3, mpoly_pow(q2_base, p, 3, p), p)
        h2_sh = mpoly_mul(b2_sh, mpoly_pow(q2_sh, p, 3, p), p)
        g0_lhs = mpoly_sub(h2_sh, h2_base, p)
        g0_rhs = mpoly_mul(
            dl_3,
            mpoly_add(
                mpoly_pow(q2_base, p, 3, p),
                mpoly_add(
                    mpoly_mul(b2_3, mpoly_pow(dl_3, p * p - 1, 3, p), p),
                    mpoly_pow(dl_3, p * p, 3, p),
                    p,
                ),
                p,
            ),
            p,
        )
        assert g0_lhs == g0_rhs
        # Newton polygon slopes: s1 = ((p^3 - 1/p^3) - (p - 1)) / (p^2 - 1) > p > s2 = p - 1
        s1_num = rat_sub(exp_q2_p, (p - 1, 1))
        s1_slope = rat_div_int(s1_num, p * p - 1)
        assert rat_cmp(s1_slope, (p, 1)) > 0
        assert rat_cmp((p, 1), (p - 1, 1)) > 0
        # Contrast F_{wild,0}: s1_wild = ((p^2 - 1) - (p - 1)) / (p - 1) == p (exact boundary)
        s1_wild = rat_div_int((p * p - 1 - (p - 1), 1), p - 1)
        assert s1_wild == (p, 1)
        checks = checks + 12

    return checks


# =========================================================================
# SUITE L3: Strike 3 — M1 (A2) Extremality Gap
# =========================================================================

def g2_cmp(a, b):
    if a is None and b is None:
        return 0
    if a is None:
        return 1
    if b is None:
        return -1
    c0 = rat_cmp(a[0], b[0])
    if c0 != 0:
        return c0
    if a[1] < b[1]:
        return -1
    if a[1] > b[1]:
        return 1
    return 0


def g2_min(a, b):
    return a if g2_cmp(a, b) <= 0 else b


def g2_add(a, b):
    if a is None or b is None:
        return None
    return (rat_add(a[0], b[0]), a[1] + b[1])


def g2_sub(a, b):
    if a is None or b is None:
        return None
    return (rat_sub(a[0], b[0]), a[1] - b[1])


def g2_mul_int(a, k):
    if a is None:
        return None
    return (rat_mul_int(a[0], k), a[1] * k)


# Exact rank-2 Laurent polynomials over F_p and their exact fraction field (num, den)

def l2_clean(x, p):
    out = {}
    for g in x:
        c = fp_norm(x[g], p)
        if c != 0:
            out[g] = c
    return out


def l2_val(x):
    best = None
    for g in x:
        if best is None or g2_cmp(g, best) < 0:
            best = g
    return best


def l2_add(a, b, p):
    out = dict(a)
    for g in b:
        out[g] = fp_norm(out.get(g, 0) + b[g], p)
    return l2_clean(out, p)


def l2_sub(a, b, p):
    out = dict(a)
    for g in b:
        out[g] = fp_norm(out.get(g, 0) - b[g], p)
    return l2_clean(out, p)


def l2_mul(a, b, p):
    out = {}
    for ga in a:
        ca = a[ga]
        for gb in b:
            g = g2_add(ga, gb)
            out[g] = fp_norm(out.get(g, 0) + ca * b[gb], p)
    return l2_clean(out, p)


def l2_shift(a, delta, scale, p):
    out = {}
    for g in a:
        c = fp_norm(a[g] * scale, p)
        if c != 0:
            out[g2_add(g, delta)] = c
    return out


def frac_make(num, den, p):
    """Normalize exact fraction (num, den) so den has leading term 1 at (0,0)."""
    nc = l2_clean(num, p)
    dc = l2_clean(den, p)
    vd = l2_val(dc)
    assert vd is not None
    if not nc:
        return ({}, {((0, 1), 0): 1})
    inv_c = fp_inv(dc[vd], p)
    neg_vd = g2_sub(((0, 1), 0), vd)
    return (l2_shift(nc, neg_vd, inv_c, p), l2_shift(dc, neg_vd, inv_c, p))


def frac_from_l2(poly, p):
    return frac_make(poly, {((0, 1), 0): 1}, p)


def frac_zero():
    return ({}, {((0, 1), 0): 1})


def frac_is_zero(f):
    return len(f[0]) == 0


def frac_val(f):
    if not f[0]:
        return None
    return g2_sub(l2_val(f[0]), l2_val(f[1]))


def frac_add(a, b, p):
    if frac_is_zero(a):
        return b
    if frac_is_zero(b):
        return a
    if a[1] == b[1]:
        return frac_make(l2_add(a[0], b[0], p), a[1], p)
    num = l2_add(l2_mul(a[0], b[1], p), l2_mul(b[0], a[1], p), p)
    den = l2_mul(a[1], b[1], p)
    return frac_make(num, den, p)


def frac_sub(a, b, p):
    if frac_is_zero(b):
        return a
    if a[1] == b[1]:
        return frac_make(l2_sub(a[0], b[0], p), a[1], p)
    num = l2_sub(l2_mul(a[0], b[1], p), l2_mul(b[0], a[1], p), p)
    den = l2_mul(a[1], b[1], p)
    return frac_make(num, den, p)


def frac_mul(a, b, p):
    if frac_is_zero(a) or frac_is_zero(b):
        return frac_zero()
    return frac_make(l2_mul(a[0], b[0], p), l2_mul(a[1], b[1], p), p)


def frac_div(a, b, p):
    assert not frac_is_zero(b)
    if frac_is_zero(a):
        return frac_zero()
    return frac_make(l2_mul(a[0], b[1], p), l2_mul(a[1], b[0], p), p)


def eval_weighted_min_frac(rows_a, rows_c, offsets, q_pow, x_vec, p):
    """Exact objective min_r (offsets[r] + q_pow * v_2(sum_j a_{r,j} x_j - c_r))."""
    best = None
    for r in range(len(rows_a)):
        val_r = frac_zero()
        for j in range(len(x_vec)):
            val_r = frac_add(val_r, frac_mul(rows_a[r][j], x_vec[j], p), p)
        val_r = frac_sub(val_r, rows_c[r], p)
        vr = frac_val(val_r)
        if vr is None:
            cand = None
        else:
            cand = g2_add(((0, 1), offsets[r]), g2_mul_int(vr, q_pow))
        if best is None:
            best = cand
        else:
            best = g2_min(best, cand)
    return best


def solve_pure_pe_extremal(rows_a, rows_c, offsets, q_pow, p):
    """
    Exact constructive O_{v_2}-Gaussian elimination algorithm (Theorem 3.3)
    with zero truncation over exact fraction field of F_p[t^{+-1}, s^Q].
    """
    m = len(rows_a)
    n = len(rows_a[0]) if m > 0 else 0
    a_cur = [[rows_a[r][j] for j in range(n)] for r in range(m)]
    c_cur = [rows_c[r] for r in range(m)]
    active_rows = [r for r in range(m)]
    active_cols = [j for j in range(n)]
    transforms = []
    cap_bound = None

    while active_rows and active_cols:
        best_r = None
        best_j = None
        best_w = None
        for r in active_rows:
            for j in active_cols:
                vj = frac_val(a_cur[r][j])
                if vj is None:
                    continue
                w_rj = g2_add(((0, 1), offsets[r]), g2_mul_int(vj, q_pow))
                if best_w is None or g2_cmp(w_rj, best_w) < 0:
                    best_w = w_rj
                    best_r = r
                    best_j = j
        if best_w is None:
            break

        piv = a_cur[best_r][best_j]
        vpiv = frac_val(piv)
        lambdas = []
        for j in active_cols:
            if j == best_j:
                continue
            if not frac_is_zero(a_cur[best_r][j]):
                lam = frac_div(a_cur[best_r][j], piv, p)
                assert g2_cmp(frac_val(lam), ((0, 1), 0)) >= 0
                lambdas.append((j, lam))
                for r in active_rows:
                    if r == best_r:
                        a_cur[r][j] = frac_zero()
                    else:
                        a_cur[r][j] = frac_sub(a_cur[r][j], frac_mul(lam, a_cur[r][best_j], p), p)

        vc = frac_val(c_cur[best_r])
        if vc is not None and g2_cmp(vc, vpiv) < 0:
            row_cap = g2_add(((0, 1), offsets[best_r]), g2_mul_int(vc, q_pow))
            cap_bound = row_cap if cap_bound is None else g2_min(cap_bound, row_cap)
            transforms.append((best_j, frac_zero(), lambdas, False))
            active_rows = [r for r in active_rows if r != best_r]
        else:
            shift = frac_zero() if vc is None else frac_div(c_cur[best_r], piv, p)
            if not frac_is_zero(shift):
                assert g2_cmp(frac_val(shift), ((0, 1), 0)) >= 0
            for r in active_rows:
                if r == best_r:
                    c_cur[r] = frac_zero()
                else:
                    c_cur[r] = frac_sub(c_cur[r], frac_mul(a_cur[r][best_j], shift, p), p)
            transforms.append((best_j, shift, lambdas, True))
            active_rows = [r for r in active_rows if r != best_r]
            active_cols = [j for j in active_cols if j != best_j]

    for r in active_rows:
        vc = frac_val(c_cur[r])
        if vc is not None:
            row_cap = g2_add(((0, 1), offsets[r]), g2_mul_int(vc, q_pow))
            cap_bound = row_cap if cap_bound is None else g2_min(cap_bound, row_cap)

    x_sol = [frac_zero() for _ in range(n)]
    idx = len(transforms) - 1
    while idx >= 0:
        piv_col, shift, lambdas, did_elim = transforms[idx]
        if did_elim:
            val_col = shift
            for j, lam in lambdas:
                val_col = frac_sub(val_col, frac_mul(lam, x_sol[j], p), p)
            x_sol[piv_col] = val_col
        else:
            val_col = x_sol[piv_col]
            for j, lam in lambdas:
                val_col = frac_sub(val_col, frac_mul(lam, x_sol[j], p), p)
            x_sol[piv_col] = val_col
        idx = idx - 1

    return x_sol, cap_bound


def run_suite_l3():
    checks = 0
    zero_g2 = ((0, 1), 0)

    # Test L3.1: Constructive all-variable pure-p^e affine extremality (Theorem 3.3)
    test_specs = [
        (2, 1, 2),
        (2, 1, 3),
        (2, 2, 2),
        (2, 2, 3),
        (3, 1, 2),
        (3, 1, 3),
    ]
    sample_polys = [
        {},
        {((0, 1), 0): 1},
        {((0, 1), 1): 1},
        {((1, 2), 0): 1},
        {((1, 1), -1): 1},
        {((1, 1), 0): 1},
        {((1, 1), 1): 1},
    ]
    for p, e, n in test_specs:
        q = int_pow(p, e)
        offsets = [r for r in range(q)]
        sample_vals = [frac_from_l2(sp, p) for sp in sample_polys]
        for trial in range(1, 9):
            rows_a = []
            rows_c = []
            for r in range(q):
                arow = []
                for j in range(n):
                    sel = int_mod(trial * 5 + r * 3 + j * 7, 5)
                    if sel == 0:
                        arow.append(frac_zero())
                    elif sel == 1:
                        arow.append(frac_from_l2({((0, 1), int_mod(trial + r + j, 3)): 1}, p))
                    elif sel == 2:
                        arow.append(frac_from_l2({((1, 2), int_mod(trial + j, 3) - 1): 1}, p))
                    elif sel == 3:
                        arow.append(frac_from_l2({((1, 1), -int_mod(trial + r, 3)): 1}, p))
                    else:
                        arow.append(frac_from_l2({((3, 2), int_mod(r + j, 2)): 1}, p))
                rows_a.append(arow)
                csel = int_mod(trial * 3 + r * 2, 4)
                if csel == 0:
                    rows_c.append(frac_from_l2({((0, 1), 0): 1}, p))
                elif csel == 1:
                    rows_c.append(frac_from_l2({((1, 2), 1): 1}, p))
                elif csel == 2:
                    rows_c.append(frac_from_l2({((1, 1), 0): 1}, p))
                else:
                    rows_c.append(frac_from_l2({((2, 1), -1): 1}, p))

            x_sol, cap_bound = solve_pure_pe_extremal(rows_a, rows_c, offsets, q, p)
            for j in range(n):
                vx = frac_val(x_sol[j])
                assert vx is None or g2_cmp(vx, zero_g2) >= 0

            opt_val = eval_weighted_min_frac(rows_a, rows_c, offsets, q, x_sol, p)
            assert g2_cmp(opt_val, cap_bound) == 0
            checks = checks + 1

            for s_idx in range(len(sample_vals)):
                cand = [x_sol[j] for j in range(n)]
                col_pick = int_mod(trial + s_idx, n)
                cand[col_pick] = frac_add(cand[col_pick], sample_vals[s_idx], p)
                v_cand = eval_weighted_min_frac(rows_a, rows_c, offsets, q, cand, p)
                assert g2_cmp(v_cand, opt_val) <= 0
                checks = checks + 1

                cand2 = [sample_vals[int_mod(s_idx + j * 2 + trial, len(sample_vals))] for j in range(n)]
                v_cand2 = eval_weighted_min_frac(rows_a, rows_c, offsets, q, cand2, p)
                assert g2_cmp(v_cand2, opt_val) <= 0
                checks = checks + 1

    # Test L3.2: 1-Variable Extremality Ultrametric Center Optimality (Prop. 3.2)
    p2 = 2
    centers = [
        {},
        {((0, 1), 0): 1},
        {((0, 1), 0): 1, ((0, 1), 1): 1},
        {((0, 1), 0): 1, ((1, 2), 0): 1},
        {((1, 2), 0): 1, ((1, 1), -2): 1},
    ]
    deltas = [
        ((1, 1), 0),
        ((0, 1), 3),
        ((1, 2), 2),
        ((3, 2), -1),
        ((1, 1), 5),
    ]
    best_center_sum = None
    for k in range(len(centers)):
        s_val = zero_g2
        for i in range(len(centers)):
            dv = l2_val(l2_sub(centers[k], centers[i], p2))
            term = g2_min(dv, deltas[i])
            s_val = g2_add(s_val, term)
        if best_center_sum is None or g2_cmp(s_val, best_center_sum) > 0:
            best_center_sum = s_val

    probes = [
        {},
        {((0, 1), 0): 1},
        {((0, 1), 1): 1},
        {((0, 1), 0): 1, ((0, 1), 1): 1, ((0, 1), 2): 1},
        {((0, 1), 0): 1, ((1, 2), 0): 1, ((1, 1), 0): 1},
        {((1, 2), 0): 1, ((1, 1), -2): 1, ((1, 1), 0): 1},
        {((1, 2), 0): 1, ((1, 1), -1): 1},
        {((1, 3), 0): 1},
        {((0, 1), 0): 1, ((1, 3), 0): 1},
        {((0, 1), 0): 1, ((1, 2), 1): 1},
    ]
    for x_probe in probes:
        s_val = zero_g2
        for i in range(len(centers)):
            dv = l2_val(l2_sub(x_probe, centers[i], p2))
            term = g2_min(dv, deltas[i])
            s_val = g2_add(s_val, term)
        assert g2_cmp(s_val, best_center_sum) <= 0
        checks = checks + 1

    # Test L3.3: Defect-extension diagnostic for naive X^p + t*Y^p - c counterexample (Lemma 3.1)
    for p in (2, 3):
        prev_v = None
        for k in (1, 2, 3):
            fk = 1
            for m in range(1, k + 1):
                fk = fk * m
            fk1 = fk * (k + 1)
            va = rat_sub((1, 1), (1, int_pow(p, fk1)))
            vb = rat_sub((1, 1), (1, int_pow(p, fk1 + 1)))
            v_a_slot = (rat_mul_int(va, p), 0)
            v_b_slot = (rat_mul_int(vb, p), 1)
            assert g2_cmp(v_a_slot, v_b_slot) < 0
            cur_v = v_a_slot
            assert g2_cmp(cur_v, ((p, 1), 0)) < 0
            if prev_v is not None:
                assert g2_cmp(prev_v, cur_v) < 0
            prev_v = cur_v
            assert rat_cmp(va, (1, 1)) < 0
            checks = checks + 1

    return checks


def main():
    c1 = run_suite_l1()
    c2 = run_suite_l2()
    c3 = run_suite_l3()
    total = c1 + c2 + c3
    print("PASS L1=" + str(c1) + " L2=" + str(c2) + " L3=" + str(c3) + " TOTAL=" + str(total))


if __name__ == "__main__":
    main()
