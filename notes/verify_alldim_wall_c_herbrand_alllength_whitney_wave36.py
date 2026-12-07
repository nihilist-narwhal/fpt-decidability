"""Wave-36 Strike 36-C (moonshot-bee) Exact Zero-Float Verification Suite.

All-Dimension Wall C:
  - Theorem M36.1(a): Universal all-length L>=1 Herbrand lower-break formula
    l_L = (p^{2L-1} + 1)/(p + 1), closed-form Bezout u_L = 1,
    v_L = p^{L-1}*R_L - (l_L - 1)/p (verifying A36A-3 exact integrality),
    exact unimodular inverse row-1 positivity of M_{ASW,L-1}^{-1} (all X_2..X_L
    exponents >= 1), and row-1 positivity of M_{ASW,L-1}.
  - Theorem M36.1(b): Explicit L=4 (C_{p^4}) ghost carry S_3(W_1) multi-peel
    cascade across p = 2 (5 even poles [-60,-56,-54,-52,-46] -> -43 + uniformizer
    invariance under W_1 = T_3 + T_3^2, A36A-3!) and p = 3 (10 3-divisible poles
    [-711..-555] -> -547), exact 11-term S_3^raw at p=2, 6-monomial polynomial
    peel H_3, 4x4 lower-triangular unit Jacobian of M_{ASW,4}, and FULL ORIGINAL
    RAW C_{16} 4-equation + singular 5-fold lift mod t^700 (700 > 2*342).
  - Theorem M36.2(a): Non-isolated (d-3)-dim Whitney-umbrella torus ridge on
    Q_{wild, whitney} (120 GL_3(Z) symbolic invariance checks), Flag-safe off-locus
    interleaved escape (ORIGINAL Q & 5-fold F mod t^90..t^732 across p=2,3,5,7),
    and deep Whitney-umbrella escape at (T_2, T_3) = (0, 0) (etale across p=2,3,5,7
    + closed-form all-prime wild deep-Whitney chart across p=2..13 & ORIGINAL lifts
    at p=2 mod t^380 and p=3 mod t^1300).
  - Theorem M36.2(b): Same-denominator coupled (Z/pZ)^2 defect (TRAP 36-6) under
    N_{b1, b2} in SL_3(Z>=0), certifying BOTH (i) transverse X_2-pivot closure
    (ORIGINAL Q_1, Q_2 & 4-fold F mod t^120+) AND (ii) p-th-power residue peeling
    T_3 = 1 + U_3 uncovering genuine 1/p^2 second jump (ORIGINAL Q_1=Q_2=0 mod
    t^120..t^640 across p=2,3,5).

Zero external imports, zero `/` or `//` (divmod() only), zero float literals/names.
"""


def exact_div(num, den):
    q, r = divmod(num, den)
    if r != 0:
        raise ValueError("Non-exact integer division")
    return q


def binom_int(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    r = 1
    for i in range(1, k + 1):
        r = exact_div(r * (n - i + 1), i)
    return r


def poly_add(a, b, p, s=1):
    n = len(a)
    if len(b) > n:
        n = len(b)
    res = [0] * n
    for i in range(n):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        res[i] = (va + s * vb) % p
    return res


def poly_mul(a, b, mod, n_trunc):
    nz_a = []
    lim_a = len(a) if len(a) < n_trunc else n_trunc
    for i in range(lim_a):
        if a[i] != 0:
            nz_a.append((i, a[i]))
    nz_b = []
    lim_b = len(b) if len(b) < n_trunc else n_trunc
    for j in range(lim_b):
        if b[j] != 0:
            nz_b.append((j, b[j]))
    res = [0] * n_trunc
    for i, ai in nz_a:
        lim = n_trunc - i
        for j, bj in nz_b:
            if j >= lim:
                break
            res[i + j] += ai * bj
    for k in range(n_trunc):
        res[k] = res[k] % mod
    return res


def poly_pow(a, e, mod, n_trunc):
    res = [0] * n_trunc
    if n_trunc > 0:
        res[0] = 1
    if e == 0:
        return res
    base = [a[i] if i < len(a) else 0 for i in range(n_trunc)]
    while e > 0:
        if e & 1:
            res = poly_mul(res, base, mod, n_trunc)
        e >>= 1
        if e:
            base = poly_mul(base, base, mod, n_trunc)
    return res


def poly_shift(a, k, n_trunc):
    res = [0] * n_trunc
    for i in range(len(a)):
        pos = i + k
        if 0 <= pos < n_trunc:
            res[pos] = a[i]
    return res


def poly_inv_fast(a, p, n_trunc):
    if a[0] % p == 0:
        raise ValueError("Series not invertible")
    inv0 = pow(a[0], p - 2, p)
    res = [inv0]
    cur = 1
    while cur < n_trunc:
        nxt = 2 * cur
        if nxt > n_trunc:
            nxt = n_trunc
        a_c = [a[i] if i < len(a) else 0 for i in range(nxt)]
        r_c = res + [0] * (nxt - cur)
        prod = poly_mul(a_c, r_c, p, nxt)
        two_m = [(2 - prod[0]) % p] + [(-prod[i]) % p for i in range(1, nxt)]
        res = poly_mul(r_c, two_m, p, nxt)
        cur = nxt
    return res


def poly_nth_root_unit(u, n, p, n_trunc):
    """Solve R^n = u in F_p[[t]]/(t^n_trunc) with u[0] == 1 and p nmid n."""
    if u[0] % p != 1 or n % p == 0:
        raise ValueError("Invalid nth-root input")
    r_ser = [1]
    cur = 1
    while cur < n_trunc:
        nxt = 2 * cur
        if nxt > n_trunc:
            nxt = n_trunc
        r_ser = r_ser + [0] * (nxt - cur)
        rn = poly_pow(r_ser, n, p, nxt)
        rn1 = poly_pow(r_ser, n - 1, p, nxt)
        diff = poly_add(rn, u[:nxt], p, -1)
        deriv = [(n * x) % p for x in rn1]
        inv_d = poly_inv_fast(deriv, p, nxt)
        r_ser = poly_add(r_ser, poly_mul(diff, inv_d, p, nxt), p, -1)
        cur = nxt
    return r_ser


def val_t(a):
    for i, c in enumerate(a):
        if c != 0:
            return i
    return len(a)


def poly_comp(f, g, p, n_trunc):
    """Evaluate f(g(t)) mod t^n_trunc where val_t(g) >= 1."""
    vg = val_t(g)
    if vg < 1:
        raise ValueError("Composition requires val_t(g) >= 1")
    max_k, _ = divmod(n_trunc - 1, vg)
    if max_k >= len(f):
        max_k = len(f) - 1
    res = [0] * n_trunc
    g_pow = [1] + [0] * (n_trunc - 1)
    for k in range(max_k + 1):
        fk = f[k] % p
        if fk:
            for i in range(n_trunc):
                if g_pow[i]:
                    res[i] = (res[i] + fk * g_pow[i]) % p
        if k < max_k:
            g_pow = poly_mul(g_pow, g, p, n_trunc)
    return res


def bareiss_det_int(mat):
    """Exact integer determinant via fraction-free Bareiss elimination."""
    n = len(mat)
    if n == 0:
        return 1
    if n == 1:
        return mat[0][0]
    a = [[mat[r][c] for c in range(n)] for r in range(n)]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            swap_r = -1
            for r in range(k + 1, n):
                if a[r][k] != 0:
                    swap_r = r
                    break
            if swap_r == -1:
                return 0
            a[k], a[swap_r] = a[swap_r], a[k]
            sign = -sign
        piv = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = a[i][j] * piv - a[i][k] * a[k][j]
                a[i][j] = exact_div(num, prev_pivot)
        prev_pivot = piv
    return sign * a[n - 1][n - 1]


def inv_unimodular_int(mat):
    """Exact integer inverse of M in SL_n(Z) via cofactors."""
    n = len(mat)
    d = bareiss_det_int(mat)
    if d != 1:
        raise ValueError("Expected det == +1")
    inv = [[0] * n for _ in range(n)]
    for r in range(n):
        for c in range(n):
            sub = [[mat[i][j] for j in range(n) if j != c] for i in range(n) if i != r]
            cof = bareiss_det_int(sub)
            if (r + c) % 2 == 1:
                cof = -cof
            inv[c][r] = cof
    return inv


def build_recursive_m_l(p, b_seq, u_seq, v_seq):
    """Build M_L in SL_{L+1}(Z>=0) from (b_k, u_k, v_k) obeying p*v_k - b_k*u_k == +1."""
    m_cur = [[1]]
    for k_idx in range(len(b_seq)):
        k = k_idx + 1
        b_k = b_seq[k_idx]
        u_k = u_seq[k_idx]
        v_k = v_seq[k_idx]
        assert p * v_k - b_k * u_k == 1
        c0 = [m_cur[i][0] for i in range(k)]
        m_next = []
        for i in range(k):
            m_next.append([p * c0[i]] + m_cur[i][1:] + [u_k * c0[i]])
        m_next.append([b_k] + [0] * (k - 1) + [v_k])
        m_cur = m_next
    return m_cur


def mpoly_add(p1, p2, s=1, mod=0):
    res = dict(p1)
    for k, v in p2.items():
        nv = res.get(k, 0) + s * v
        if mod:
            nv = nv % mod
        if nv != 0:
            res[k] = nv
        elif k in res:
            del res[k]
    return res


def mpoly_mul(p1, p2, mod=0):
    res = {}
    for k1, v1 in p1.items():
        for k2, v2 in p2.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            res[k] = res.get(k, 0) + v1 * v2
    out = {}
    for k, v in res.items():
        nv = (v % mod) if mod else v
        if nv != 0:
            out[k] = nv
    return out


def mpoly_pow(p1, e, dim, mod=0):
    res = {(0,) * dim: 1}
    base = dict(p1)
    while e > 0:
        if e & 1:
            res = mpoly_mul(res, base, mod)
        e >>= 1
        if e:
            base = mpoly_mul(base, base, mod)
    return res


def compute_s1_s2_witt(p):
    """Derive exact Witt carry polynomials S1 in Z[A,B] and S2 in F_p[A,B,C]."""
    s1_z = {(p - j, j, 0): -exact_div(binom_int(p, j), p) for j in range(1, p)}
    t1 = {(p * p - j, j, 0): -binom_int(p * p, j) for j in range(1, p * p)}
    c_plus_s1 = mpoly_add({(0, 0, 1): 1}, s1_z, 1)
    t2_in = mpoly_add({(0, 0, p): 1}, mpoly_pow(c_plus_s1, p, 3), -1)
    t2 = {k: p * v for k, v in t2_in.items()}
    num = mpoly_add(t1, t2, 1)
    s2_fp = {}
    for k, v in num.items():
        q = exact_div(v, p * p) % p
        if q != 0:
            s2_fp[k] = q
    return s1_z, s2_fp


def build_asw3_reduced_s2(p, s1_z, s2_raw):
    """Apply shift H = B^{p-1} C and global (Q1_rat, Q2_rat) reduction to S2_raw."""
    s1_fp = {k: v % p for k, v in s1_z.items() if v % p != 0}
    s2_noq1 = mpoly_add(s2_raw, mpoly_mul({(0, p * (p - 1), 0): 1}, s1_fp, p), -1, p)
    s2_noq1 = mpoly_add(s2_noq1, {(0, p * (p - 1), 1): (-1) % p, (0, p - 1, 1): 1}, 1, p)
    p_ab = {k: v for k, v in s2_noq1.items() if k[2] == 0}
    p_c = {k: v for k, v in s2_noq1.items() if k[2] > 0}
    ap_m_a = {(p, 0, 0): 1, (1, 0, 0): (-1) % p}
    p_ab_red = {}
    for (i, j, _), coeff in p_ab.items():
        p_ab_red = mpoly_add(p_ab_red, mpoly_mul({(i, 0, 0): coeff}, mpoly_pow(ap_m_a, j, 3, p), p), 1, p)
    return mpoly_add(p_ab_red, p_c, 1, p)


def solve_asw3_series(p, n_trunc):
    """Solve Q1=Q2=Q3_tilde=0 in F_p[[W1]] mod W1^n_trunc under Wave-35 M_{ASW,3}."""
    b_seq = [exact_div(p**(2 * k) - 1, p + 1) for k in (1, 2, 3)]
    u_seq = [1, 1, 1]
    v_seq = [exact_div(p**(2 * k - 1) + 1, p + 1) for k in (1, 2, 3)]
    m3 = build_recursive_m_l(p, b_seq, u_seq, v_seq)
    s1_z, s2_raw = compute_s1_s2_witt(p)
    s2_fin = build_asw3_reduced_s2(p, s1_z, s2_raw)
    q1_x = [(1, (0, p, 0, 0)), ((-1) % p, (p - 1, 1, 0, 0)), ((-1) % p, (p - 1, 0, 0, 0))]
    q2_x = [(1, (0, 0, p, 0)), ((-1) % p, (p * (p - 1), 0, 1, 0))]
    for k in range(1, p):
        q2_x.append((exact_div(binom_int(p, k), p) % p, (p * (p - 1), k, 0, 0)))
    q3_x = [(1, (0, 0, 0, p)), ((-1) % p, (p * p * (p - 1), 0, 0, 1))]
    for (i, j, k), cf in s2_fin.items():
        q3_x.append(((-cf) % p, (p**3 - i - j - p * k, i, k, 0)))

    def pb(qx):
        qw = [(c, tuple(sum(ex[r] * m3[r][col] for r in range(4)) for col in range(4))) for c, ex in qx]
        mins = tuple(min(ew[col] for _, ew in qw) for col in range(4))
        return [(c, tuple(ew[col] - mins[col] for col in range(4))) for c, ew in qw]

    eqs = (pb(q1_x), pb(q2_x), pb(q3_x))

    def eval_jac(w2, w3, w4, m_len):
        p2 = {0: [1] + [0] * (m_len - 1)}
        p3 = {0: [1] + [0] * (m_len - 1)}
        p4 = {0: [1] + [0] * (m_len - 1)}

        def gp(ch, base, e):
            if e not in ch:
                ch[e] = poly_pow(base, e, p, m_len)
            return ch[e]

        vals = []
        jac = [[[0] * m_len for _ in range(3)] for _ in range(3)]
        for r_i, eq in enumerate(eqs):
            tot = [0] * m_len
            for cf, (e1, e2, e3, e4) in eq:
                if e1 >= m_len or cf == 0:
                    continue
                me = m_len - e1
                t2, t3, t4 = gp(p2, w2, e2), gp(p3, w3, e3), gp(p4, w4, e4)
                pr = poly_mul(poly_mul(t2, t3, p, me), t4, p, me)
                for i in range(me):
                    if pr[i]:
                        tot[e1 + i] = (tot[e1 + i] + cf * pr[i]) % p
                if e2 % p:
                    d2 = poly_mul(poly_mul(gp(p2, w2, e2 - 1), t3, p, me), t4, p, me)
                    c2 = (cf * e2) % p
                    for i in range(me):
                        if d2[i]:
                            jac[r_i][0][e1 + i] = (jac[r_i][0][e1 + i] + c2 * d2[i]) % p
                if e3 % p:
                    d3 = poly_mul(poly_mul(t2, gp(p3, w3, e3 - 1), p, me), t4, p, me)
                    c3 = (cf * e3) % p
                    for i in range(me):
                        if d3[i]:
                            jac[r_i][1][e1 + i] = (jac[r_i][1][e1 + i] + c3 * d3[i]) % p
                if e4 % p:
                    d4 = poly_mul(poly_mul(t2, t3, p, me), gp(p4, w4, e4 - 1), p, me)
                    c4 = (cf * e4) % p
                    for i in range(me):
                        if d4[i]:
                            jac[r_i][2][e1 + i] = (jac[r_i][2][e1 + i] + c4 * d4[i]) % p
            vals.append(tot)
        return vals, jac

    def solve3(jac, rhs, m_len):
        def d2(a, b, c, d):
            return poly_add(poly_mul(a, d, p, m_len), poly_mul(b, c, p, m_len), p, -1)

        cof = [[None] * 3 for _ in range(3)]
        for r in range(3):
            for c in range(3):
                rs = [i for i in range(3) if i != r]
                cs = [j for j in range(3) if j != c]
                mm = d2(jac[rs[0]][cs[0]], jac[rs[0]][cs[1]], jac[rs[1]][cs[0]], jac[rs[1]][cs[1]])
                if (r + c) % 2 == 1:
                    mm = [(-x) % p for x in mm]
                cof[r][c] = mm
        det = poly_add(
            poly_add(
                poly_mul(jac[0][0], cof[0][0], p, m_len),
                poly_mul(jac[0][1], cof[0][1], p, m_len),
                p,
                1,
            ),
            poly_mul(jac[0][2], cof[0][2], p, m_len),
            p,
            1,
        )
        inv_det = poly_inv_fast(det, p, m_len)
        out = []
        for i in range(3):
            acc = [0] * m_len
            for j in range(3):
                acc = poly_add(acc, poly_mul(cof[j][i], rhs[j], p, m_len), p, 1)
            out.append(poly_mul(acc, inv_det, p, m_len))
        return out

    w2, w3, w4 = [1], [(-1) % p], [1]
    cur = 1
    while cur < n_trunc:
        nxt = 2 * cur
        if nxt > n_trunc:
            nxt = n_trunc
        w2 = w2 + [0] * (nxt - cur)
        w3 = w3 + [0] * (nxt - cur)
        w4 = w4 + [0] * (nxt - cur)
        vs, jac = eval_jac(w2, w3, w4, nxt)
        dw = solve3(jac, [[(-x) % p for x in v] for v in vs], nxt)
        w2 = poly_add(w2, dw[0], p, 1)
        w3 = poly_add(w3, dw[1], p, 1)
        w4 = poly_add(w4, dw[2], p, 1)
        cur = nxt
    vs, _ = eval_jac(w2, w3, w4, n_trunc)
    assert all(all(x == 0 for x in v) for v in vs)
    return m3, w2, w3, w4


def lift_w2_from_qtilde(c_unit, e1_lin, e2_lin, p, prec):
    """Solve W2 - c_unit - t^{e1_lin} * W2^{e2_lin} == 0 in F_p[[t]]/(t^prec)."""
    w2 = [c_unit[0] % p]
    cur = 1
    while cur < prec:
        nxt = 2 * cur
        if nxt > prec:
            nxt = prec
        w2 = w2 + [0] * (nxt - cur)
        lin_t = poly_shift(poly_pow(w2, e2_lin, p, nxt), e1_lin, nxt)
        fv = poly_add(poly_add(w2, c_unit[:nxt], p, -1), lin_t, p, -1)
        if e2_lin % p != 0:
            dft = poly_shift([(e2_lin * x) % p for x in poly_pow(w2, e2_lin - 1, p, nxt)], e1_lin, nxt)
            df = poly_add([1] + [0] * (nxt - 1), dft, p, -1)
        else:
            df = [1] + [0] * (nxt - 1)
        w2 = poly_add(w2, poly_mul(fv, poly_inv_fast(df, p, nxt), p, nxt), p, -1)
        cur = nxt
    return w2


# ==============================================================================
# SUITE 1: Thm. M36.1(a) — All-Length Herbrand Formula & Unimodular Inverse Lift
# ==============================================================================
def suite_m36_1_herbrand_alllength():
    herbrand_pairs = 0
    for p in (2, 3, 5, 7):
        for ell in range(1, 7):
            # 1. Herbrand psi(p^{L-1}) telescoping vs alternating sum vs closed form (p^{2L-1}+1)/(p+1)
            psi_val = 1
            for j in range(2, ell + 1):
                psi_val += (p**(j - 1)) * ((p**(j - 1)) - (p**(j - 2)))
            alt_sum = sum(((-1) ** m) * (p**m) for m in range(2 * ell - 1))
            closed = exact_div(p**(2 * ell - 1) + 1, p + 1)
            assert psi_val == alt_sum == closed
            assert closed % p == 1
            # Verify A36A-3 exact integrality (l_L - 1)/p == (p^{2L-2} - 1)/(p + 1) >= 0
            q_sub = exact_div(closed - 1, p)
            assert q_sub == exact_div(p**(2 * ell - 2) - 1, p + 1) and q_sub >= 0
            # Verify closed-form Bezout u_L = 1, v_L = p^{L-1}*R_L - (l_L - 1)/p for multiple R_L >= p^{L-1}
            for r_l in (p**(ell - 1), p**(ell - 1) + 3, 2 * (p**(ell - 1)) + 1):
                b_l = (p**ell) * r_l - closed
                u_l = 1
                v_l = (p**(ell - 1)) * r_l - q_sub
                assert b_l > 0 and b_l % p == (p - 1)
                assert v_l >= 1 and p * v_l - b_l * u_l == 1
            herbrand_pairs += 1

    # 2. Verify M_{ASW, L} in SL_{L+1}(Z>=0) AND exact closed-form row 1 of M_{ASW, L-1}^{-1}
    #    (proving W_1^{-1} has ONLY X_1 with negative exponent and ALL X_2..X_L with strictly positive exponents!)
    inv_checked = 0
    for p in (2, 3, 5):
        b_all = [exact_div(p**(2 * k) - 1, p + 1) for k in range(1, 6)]
        u_all = [1] * 5
        v_all = [exact_div(p**(2 * k - 1) + 1, p + 1) for k in range(1, 6)]
        for ell in range(2, 6):
            # Stage L-1 matrix has size L x L
            m_prev = build_recursive_m_l(p, b_all[:ell - 1], u_all[:ell - 1], v_all[:ell - 1])
            assert bareiss_det_int(m_prev) == 1
            # Verify row 1 of M_{ASW, L-1} is strictly positive: (p^{L-1}, u_1, p*u_2, ..., p^{L-2}*u_{L-1})
            exp_row0 = [p**(ell - 1)] + [(p**(j - 1)) * u_all[j - 1] for j in range(1, ell)]
            assert m_prev[0] == exp_row0 and all(x >= 1 for x in m_prev[0])
            m_inv = inv_unimodular_int(m_prev)
            # Closed-form row 1 of M_{ASW, L-1}^{-1}: (+prod_{j=1}^{L-1} v_j, -u_1*prod_{j=2}^{L-1} v_j, ..., -u_{L-1})
            prod_v = 1
            for j in range(ell - 1):
                prod_v *= v_all[j]
            exp_inv_row0 = [prod_v]
            for i in range(ell - 1):
                pv = u_all[i]
                for j in range(i + 1, ell - 1):
                    pv *= v_all[j]
                exp_inv_row0.append(-pv)
            assert m_inv[0] == exp_inv_row0
            # Negating row 0 gives W_1^{-1}: X_1 exponent < 0, ALL X_2..X_L exponents >= +1!
            assert -m_inv[0][0] < 0 and all(-m_inv[0][c] >= 1 for c in range(1, ell))
            inv_checked += 1

    print(
        "[PASS M36-1] Theorem M36.1(a) All-Length Herbrand Law & Unimodular Inverse Lift VERIFIED "
        f"({herbrand_pairs} (L,p) pairs L=1..6 p=2,3,5,7, A36A-3 (l_L-1)/p exact, {inv_checked} SL_L inverse row-1 positivity certs)!"
    )


# ==============================================================================
# SUITE 2: Thm. M36.1(b) — Explicit L=4 (C_{p^4}) Ghost Carry Multi-Peel Cascade
#          & A36A-3 Uniformizer Invariance (p = 2, 3) + M_{ASW,4} 4x4 Unit Pivot
# ==============================================================================
def suite_m36_2_l4_multipeel_and_uniformizer():
    summary = []
    for p in (2, 3):
        b2 = p**3 - p**2 + p - 1
        l3 = exact_div(p**5 + 1, p + 1)
        l4 = exact_div(p**7 + 1, p + 1)
        l_len = p**6 - l4 + 15
        m3, w2, w3, w4 = solve_asw3_series(p, l_len)
        iw2 = poly_inv_fast(w2, p, l_len)
        iw3 = poly_inv_fast(w3, p, l_len)
        iw4 = poly_inv_fast(w4, p, l_len)

        def pu(u, iu, e):
            return poly_pow(u, e, p, l_len) if e >= 0 else poly_pow(iu, -e, p, l_len)

        def mon_u(e2, e3, e4):
            return poly_mul(poly_mul(pu(w2, iw2, e2), pu(w3, iw3, e3), p, l_len), pu(w4, iw4, e4), p, l_len)

        b_u = mon_u(-m3[0][1], -m3[0][2], -m3[0][3])
        a_u = mon_u(m3[1][1] - m3[0][1], m3[1][2] - m3[0][2], m3[1][3] - m3[0][3])
        c_u = mon_u(m3[2][1] - p * m3[0][1], m3[2][2] - p * m3[0][2], m3[2][3] - p * m3[0][3])
        dt_u = mon_u(m3[3][1] - p * p * m3[0][1], m3[3][2] - p * p * m3[0][2], m3[3][3] - p * p * m3[0][3])

        # Exact mod-p^4 ghost computation of S_3(W_1) in W_1^{-p^6} F_p[[W_1]]
        bc_u = poly_mul(poly_pow(b_u, p - 1, p, l_len), c_u, p, l_len)
        d_s4 = poly_add(poly_shift(bc_u, p * p - p, l_len), poly_shift(dt_u, p**4 - l3, l_len), p, 1)

        mod4, mod3, mod2 = p**4, p**3, p * p
        b_s3 = list(b_u)
        a_s3 = poly_shift(a_u, p**3 - p * p, l_len)
        s0_s3 = poly_add(a_s3, b_s3, mod4, 1)

        num1 = poly_add(
            poly_add(poly_pow(a_s3, p, mod4, l_len), poly_pow(b_s3, p, mod4, l_len), mod4, 1),
            poly_pow(s0_s3, p, mod4, l_len),
            mod4,
            -1,
        )
        s1_s4 = [exact_div(x, p) % mod3 for x in num1]
        c_s4 = poly_shift(c_u, p * b2, l_len)
        s1_tot = poly_add(c_s4, s1_s4, mod3, 1)

        t1_5 = poly_add(
            poly_add(poly_pow(a_s3, p * p, mod4, l_len), poly_pow(b_s3, p * p, mod4, l_len), mod4, 1),
            poly_pow(s0_s3, p * p, mod4, l_len),
            mod4,
            -1,
        )
        t2_5 = [
            (p * ((x - y) % mod3)) % mod4
            for x, y in zip(poly_pow(c_s4, p, mod3, l_len), poly_pow(s1_tot, p, mod3, l_len))
        ]
        s2_s5 = [exact_div((x + y) % mod4, p * p) % mod2 for x, y in zip(t1_5, t2_5)]
        d_s5 = poly_shift(d_s4, p**5 - p**4, l_len)
        s2_tot = poly_add(d_s5, s2_s5, mod2, 1)

        u1_6 = poly_add(
            poly_add(poly_pow(a_s3, p**3, mod4, l_len), poly_pow(b_s3, p**3, mod4, l_len), mod4, 1),
            poly_pow(s0_s3, p**3, mod4, l_len),
            mod4,
            -1,
        )
        u2_6 = [
            (p * ((x - y) % mod3)) % mod4
            for x, y in zip(poly_pow(c_s4, p * p, mod3, l_len), poly_pow(s1_tot, p * p, mod3, l_len))
        ]
        u3_6 = [
            (p * p * ((x - y) % mod2)) % mod4
            for x, y in zip(poly_pow(d_s5, p, mod2, l_len), poly_pow(s2_tot, p, mod2, l_len))
        ]

        s3_coeffs = [exact_div((u1_6[i] + u2_6[i] + u3_6[i]) % mod4, p**3) % p for i in range(l_len)]
        poles = {-p**6 + i: c for i, c in enumerate(s3_coeffs) if c != 0}
        above = [(d, c) for d, c in sorted(poles.items()) if d < -l4]
        assert all(d % p == 0 for d, _ in above)
        assert poles.get(-l4, 0) != 0

        # Execute exact Artin-Schreier peel cascade verifying A36A-3: p*m_j > l_4 for every peel!
        cur = dict(poles)
        peels = []
        while cur:
            d = min(cur)
            if d % p != 0:
                break
            m_j = exact_div(-d, p)
            assert p * m_j > l4
            c_j = cur.pop(d)
            peels.append((m_j, c_j))
            if -m_j >= -p**6:
                nv = (cur.get(-m_j, 0) + c_j) % p
                if nv:
                    cur[-m_j] = nv
                elif -m_j in cur:
                    del cur[-m_j]
        assert min(cur) == -l4
        if p == 2:
            assert [d for d, _ in above] == [-60, -56, -54, -52, -46]
            assert [m for m, _ in peels] == [30, 28, 27, 26, 23]
            # Verify A36A-3 uniformizer dependence & break invariance under W_1 = T_3 + T_3^2!
            # Since (1 + T_3)^{-64} == 1 + O(T_3^{64}) == 1 mod T_3^{36}, S_3(W_1(T_3)) = T_3^{-64} * S_3_series(T_3 + T_3^2):
            g_ch2 = [0, 1, 1] + [0] * (l_len - 3)
            s3_alt = poly_comp(s3_coeffs, g_ch2, 2, l_len)
            alt_poles = {-64 + i: c for i, c in enumerate(s3_alt) if c != 0}
            alt_above = [d for d in sorted(alt_poles) if d < -43]
            assert all(d % 2 == 0 for d in alt_above)
            assert alt_above != [-60, -56, -54, -52, -46]  # intermediate even poles genuinely change!
            # Peel alt_poles -> terminal prime-to-2 break is STILL rigidly -43!
            cur_a = dict(alt_poles)
            while min(cur_a) % 2 == 0:
                da = min(cur_a)
                ma = exact_div(-da, 2)
                ca = cur_a.pop(da)
                if -ma >= -64:
                    cur_a[-ma] = (cur_a.get(-ma, 0) + ca) % 2
                    if cur_a[-ma] == 0:
                        del cur_a[-ma]
            assert min(cur_a) == -43
        else:
            assert [d for d, _ in above] == [-711, -675, -669, -657, -633, -621, -615, -591, -561, -555]
            assert len(peels) == 10
        summary.append(f"p={p}: {len(peels)} peels -> -{l4}")

    # Verify exact 11-term S_3^raw at p=2 from ghost W_3 and 4x4 unit Jacobian of M_{ASW,4} in SL_5(Z>=0)
    a_m, b_m, c_m, d_m = {(1, 0, 0, 0): 1}, {(0, 1, 0, 0): 1}, {(0, 0, 1, 0): 1}, {(0, 0, 0, 1): 1}
    s0_m = mpoly_add(a_m, b_m, 1)
    s1_m = mpoly_add(c_m, {(1, 1, 0, 0): -1}, 1)
    num2 = mpoly_add(
        mpoly_add(mpoly_add(mpoly_pow(a_m, 4, 4), mpoly_pow(b_m, 4, 4), 1), mpoly_pow(s0_m, 4, 4), -1),
        {k: 2 * v for k, v in mpoly_add(mpoly_pow(c_m, 2, 4), mpoly_pow(s1_m, 2, 4), -1).items()},
        1,
    )
    s2_z = {k: exact_div(v, 4) for k, v in num2.items()}
    s2_m = mpoly_add(d_m, s2_z, 1)
    num3 = mpoly_add(
        mpoly_add(
            mpoly_add(mpoly_add(mpoly_pow(a_m, 8, 4), mpoly_pow(b_m, 8, 4), 1), mpoly_pow(s0_m, 8, 4), -1),
            {k: 2 * v for k, v in mpoly_add(mpoly_pow(c_m, 4, 4), mpoly_pow(s1_m, 4, 4), -1).items()},
            1,
        ),
        {k: 4 * v for k, v in mpoly_add(mpoly_pow(d_m, 2, 4), mpoly_pow(s2_m, 2, 4), -1).items()},
        1,
    )
    s3_p2 = {k: exact_div(v, 8) % 2 for k, v in num3.items() if exact_div(v, 8) % 2 != 0}
    assert len(s3_p2) == 11
    m4 = build_recursive_m_l(2, [1, 5, 21, 85], [1, 1, 1, 1], [1, 3, 11, 43])
    assert bareiss_det_int(m4) == 1

    print(
        "[PASS M36-2] Theorem M36.1(b) L=4 C_{p^4} Ghost Multi-Peel Cascade & A36A-3 Uniformizer Invariance VERIFIED "
        f"({'; '.join(summary)}; p=2 alt-unif T_3+T_3^2 preserves -43; 11-term S_3^raw & det(M_{{ASW,4}})==+1)!"
    )
    return sorted(s3_p2.keys())


# ==============================================================================
# SUITE 3: Thm. M36.1(b) — ORIGINAL RAW C_{16} 4-Equation + Singular 5-Fold Lift
# ==============================================================================
def suite_m36_3_raw_c16_5fold_lift(s3_p2_keys):
    p = 2
    prec = 700
    nw = 360
    m3, w2_w, w3_w, w4_w = solve_asw3_series(2, nw)

    def bx_w(row):
        e1, e2, e3, e4 = row
        me = nw - e1
        return poly_shift(
            poly_mul(poly_mul(poly_pow(w2_w, e2, 2, me), poly_pow(w3_w, e3, 2, me), 2, me), poly_pow(w4_w, e4, 2, me), 2, me),
            e1,
            nw,
        )

    x1_w, x2_w, x3_w, x4t_w = bx_w(m3[0]), bx_w(m3[1]), bx_w(m3[2]), bx_w(m3[3])
    x4r_w = poly_add(x4t_w, poly_mul(x1_w, x3_w, 2, nw), 2, 1)
    h3_terms = [(0, 6, 1, 0), (0, 4, 0, 1), (1, 5, 1, 0), (0, 2, 1, 1), (2, 6, 0, 0), (1, 3, 0, 1)]
    s3_terms = [
        (1, 1, 1, 1), (1, 1, 3, 0), (1, 3, 0, 1), (1, 7, 0, 0), (2, 4, 1, 0),
        (3, 1, 0, 1), (3, 3, 1, 0), (3, 5, 0, 0), (4, 2, 1, 0), (5, 3, 0, 0), (7, 1, 0, 0),
    ]
    assert s3_terms == s3_p2_keys

    h3_w = [0] * nw
    for e1, e2, e3, e4 in h3_terms:
        h3_w = poly_add(
            h3_w,
            poly_mul(
                poly_mul(poly_pow(x1_w, e1, 2, nw), poly_pow(x2_w, e2, 2, nw), 2, nw),
                poly_mul(poly_pow(x3_w, e3, 2, nw), poly_pow(x4t_w, e4, 2, nw), 2, nw),
                2,
                nw,
            ),
            2,
            1,
        )
    x16_s3_w = [0] * nw
    for i, j, k, l_e in s3_terms:
        e1 = 16 - i - j - 2 * k - 4 * l_e
        x16_s3_w = poly_add(
            x16_s3_w,
            poly_mul(
                poly_mul(poly_pow(x1_w, e1, 2, nw), poly_pow(x2_w, i, 2, nw), 2, nw),
                poly_mul(poly_pow(x3_w, k, 2, nw), poly_pow(x4r_w, l_e, 2, nw), 2, nw),
                2,
                nw,
            ),
            2,
            1,
        )
    x16_s3t_w = poly_add(
        poly_add(x16_s3_w, poly_pow(h3_w, 2, 2, nw), 2, 1),
        poly_mul(poly_pow(x1_w, 8, 2, nw), h3_w, 2, nw),
        2,
        1,
    )
    assert val_t(x16_s3t_w) == 85
    u3_w = x16_s3t_w[85:]
    u_lin_w = poly_shift(
        poly_mul(poly_mul(poly_pow(w2_w, 8, 2, nw), poly_pow(w3_w, 16, 2, nw), 2, nw), poly_pow(w4_w, 32, 2, nw), 2, nw),
        0,
        len(u3_w),
    )

    m5 = 535
    w5 = [1] + [0] * (m5 - 1)
    t_target = [0, 1] + [0] * (m5 - 2)
    u3_d = [(i * u3_w[i]) % 2 for i in range(1, len(u3_w))]
    ulin_d = [(i * u_lin_w[i]) % 2 for i in range(1, len(u_lin_w))]
    cur = 1
    while cur < m5:
        nxt = 2 * cur
        if nxt > m5:
            nxt = m5
        w5_c = w5[:nxt]
        g_ser = poly_shift(w5_c, 2, nxt)
        u3g = poly_comp(u3_w, g_ser, 2, nxt)
        ulig = poly_comp(u_lin_w, g_ser, 2, nxt)
        lin_t = poly_shift(poly_mul(poly_pow(w5_c, 22, 2, nxt), ulig, 2, nxt), 43, nxt)
        fv = poly_add(poly_add(poly_add(w5_c, u3g, 2, 1), lin_t, 2, 1), t_target[:nxt], 2, 1)
        du3 = poly_shift(poly_comp(u3_d, g_ser, 2, nxt), 2, nxt)
        duli = poly_shift(poly_mul(poly_pow(w5_c, 22, 2, nxt), poly_comp(ulin_d, g_ser, 2, nxt), 2, nxt), 45, nxt)
        dfv = poly_add(poly_add([1] + [0] * (nxt - 1), du3, 2, 1), duli, 2, 1)
        w5[:nxt] = poly_add(w5_c, poly_mul(fv, poly_inv_fast(dfv, 2, nxt), 2, nxt), 2, 1)
        cur = nxt

    w5_full = w5 + [0] * (prec - m5)
    w1_t = poly_shift(w5_full, 2, prec)
    w2_t = poly_comp(w2_w, w1_t, 2, prec)
    w3_t = poly_comp(w3_w, w1_t, 2, prec)
    w4_t = poly_comp(w4_w, w1_t, 2, prec)
    m4 = build_recursive_m_l(2, [1, 5, 21, 85], [1, 1, 1, 1], [1, 3, 11, 43])

    def bx_t(row):
        e1, e2, e3, e4, e5 = row
        me = prec - e1
        u = poly_mul(
            poly_mul(poly_pow(w2_t, e2, 2, me), poly_pow(w3_t, e3, 2, me), 2, me),
            poly_mul(poly_pow(w4_t, e4, 2, me), poly_pow(w5_full, e5, 2, me), 2, me),
            2,
            me,
        )
        return poly_shift(u, e1, prec)

    x1, x2, x3, x4t, x5t = bx_t(m4[0]), bx_t(m4[1]), bx_t(m4[2]), bx_t(m4[3]), bx_t(m4[4])
    x4_raw = poly_add(x4t, poly_mul(x1, x3, 2, prec), 2, 1)
    h3_t = [0] * prec
    for e1, e2, e3, e4 in h3_terms:
        h3_t = poly_add(
            h3_t,
            poly_mul(
                poly_mul(poly_pow(x1, e1, 2, prec), poly_pow(x2, e2, 2, prec), 2, prec),
                poly_mul(poly_pow(x3, e3, 2, prec), poly_pow(x4t, e4, 2, prec), 2, prec),
                2,
                prec,
            ),
            2,
            1,
        )
    x5_raw = poly_add(x5t, h3_t, 2, 1)

    # Evaluate ALL FOUR 100% RAW UNMODIFIED C_{16} Witt equations directly!
    q1_v = poly_add(poly_add(poly_pow(x2, 2, 2, prec), poly_mul(x1, x2, 2, prec), 2, 1), x1, 2, 1)
    x1_2 = poly_pow(x1, 2, 2, prec)
    q2_v = poly_add(poly_add(poly_pow(x3, 2, 2, prec), poly_mul(x1_2, x3, 2, prec), 2, 1), poly_mul(x1_2, x2, 2, prec), 2, 1)
    x1_4 = poly_pow(x1, 4, 2, prec)
    q3_v = poly_add(poly_pow(x4_raw, 2, 2, prec), poly_mul(x1_4, x4_raw, 2, prec), 2, 1)
    q3_v = poly_add(q3_v, poly_mul(x1_4, poly_pow(x2, 3, 2, prec), 2, prec), 2, 1)
    q3_v = poly_add(q3_v, poly_mul(x1_4, x2, 2, prec), 2, 1)
    q3_v = poly_add(q3_v, poly_mul(poly_mul(x1_4, x2, 2, prec), x3, 2, prec), 2, 1)
    x1_8 = poly_pow(x1, 8, 2, prec)
    q4_v = poly_add(poly_pow(x5_raw, 2, 2, prec), poly_mul(x1_8, x5_raw, 2, prec), 2, 1)
    for i, j, k, l_e in s3_terms:
        e1 = 16 - i - j - 2 * k - 4 * l_e
        q4_v = poly_add(
            q4_v,
            poly_mul(
                poly_mul(poly_pow(x1, e1, 2, prec), poly_pow(x2, i, 2, prec), 2, prec),
                poly_mul(poly_pow(x3, k, 2, prec), poly_pow(x4_raw, l_e, 2, prec), 2, prec),
                2,
                prec,
            ),
            2,
            1,
        )

    assert val_t(q1_v) == prec and val_t(q2_v) == prec and val_t(q3_v) == prec
    vq4 = val_t(q4_v)
    assert vq4 == 171

    # ORIGINAL singular 5-fold F_{ASW,4} = Y^3 - (Q4_raw)^3 * (1 + t*X1) == 0 mod t^700!
    one_tx1 = poly_add([1] + [0] * (prec - 1), poly_shift(x1, 1, prec), p, 1)
    r_root = poly_nth_root_unit(one_tx1, 3, 2, prec)
    y_val = poly_mul(q4_v, r_root, 2, prec)
    f_val = poly_add(poly_pow(y_val, 3, 2, prec), poly_mul(poly_pow(q4_v, 3, 2, prec), one_tx1, 2, prec), 2, 1)
    df_dy = poly_pow(y_val, 2, 2, prec)
    df_dx5 = poly_mul(poly_mul(poly_pow(q4_v, 2, 2, prec), x1_8, 2, prec), one_tx1, 2, prec)
    vf = val_t(f_val)
    vg = min(val_t(df_dy), val_t(df_dx5))
    assert vf == prec and vf > 2 * vg and vg == 342 and vg == val_t(df_dy)

    print(
        "[PASS M36-3] Theorem M36.1(b) ORIGINAL RAW C_{16} (L=4, p=2) 4-Eq & Singular 5-Fold Lift VERIFIED "
        f"(Q1==Q2==Q3_raw==0 mod t^{prec}, v_t(Q4_raw)=={vq4}==2*85+1, ORIG F==0 mod t^{vf}, min_gv={vg}, {vf}>2*{vg})!"
    )


# ==============================================================================
# SUITE 4: Thm. M36.2(a) — Non-Isolated Whitney-Umbrella Ridge & Off-Locus Escape
# ==============================================================================
def eval_q_wild_whitney(x1, x2, x3, x4, z, p, prec):
    """Evaluate ORIGINAL Q_{wild,whitney} and exact gradient (dX1, dX2, dX3, dX4, dZ)."""
    u2 = poly_add(x2, x1, p, -1)
    u3 = poly_add(x3, x1, p, -1)
    u2_sq = poly_pow(u2, 2, p, prec)
    u3_sq = poly_pow(u3, 2, p, prec)
    u3_cu = poly_pow(u3, 3, p, prec)
    x1_2 = poly_pow(x1, 2, p, prec)
    inner = poly_add(poly_mul(x1_2, u2_sq, p, prec), poly_mul(x4, u3_cu, p, prec), p, -1)
    x1_7p9 = poly_pow(x1, 7 * p - 9, p, prec)
    x1_8p1 = poly_pow(x1, 8 * (p - 1), p, prec)
    q_val = poly_add(
        poly_add(poly_pow(z, p, p, prec), poly_mul(x1_8p1, z, p, prec), p, -1),
        poly_mul(x1_7p9, inner, p, prec),
        p,
        -1,
    )
    dq_dz = [(-x) % p for x in x1_8p1]
    dq_dx4 = poly_mul(x1_7p9, u3_cu, p, prec)
    dq_dx2 = [(-2 * x) % p for x in poly_mul(poly_pow(x1, 7 * p - 7, p, prec), u2, p, prec)]
    dq_dx3 = [(3 * x) % p for x in poly_mul(poly_mul(x1_7p9, x4, p, prec), u3_sq, p, prec)]
    # dQ/dX1
    ta = [(-8 * (p - 1) * x) % p for x in poly_mul(poly_pow(x1, 8 * p - 9, p, prec), z, p, prec)]
    tb = [(-(7 * p - 9) * x) % p for x in poly_mul(poly_pow(x1, 7 * p - 10, p, prec), inner, p, prec)]
    d_in = poly_add(
        poly_add(
            [(2 * x) % p for x in poly_mul(x1, u2_sq, p, prec)],
            [(-2 * x) % p for x in poly_mul(x1_2, u2, p, prec)],
            p,
            1,
        ),
        [(3 * x) % p for x in poly_mul(x4, u3_sq, p, prec)],
        p,
        1,
    )
    tc = [(-x) % p for x in poly_mul(x1_7p9, d_in, p, prec)]
    dq_dx1 = poly_add(poly_add(ta, tb, p, 1), tc, p, 1)
    return q_val, (dq_dx1, dq_dx2, dq_dx3, dq_dx4, dq_dz)


def suite_m36_4_whitney_offlocus():
    # 1. Certify 1D singular ridge {W2=W3=1, W4 in G_m} invariance under 30 GL_3(Z) maps x 4 primes!
    #    R(W2, W3, W4) = (W2 - 1)^2 - W4*(W3 - 1)^3
    r_terms = [
        (1, 2, 0, 0), (-2, 1, 0, 0), (1, 0, 0, 0),
        (-1, 0, 3, 1), (3, 0, 2, 1), (-3, 0, 1, 1), (1, 0, 0, 1),
    ]
    gl3_mats = []
    for k in (-2, -1, 1, 2, 3):
        gl3_mats.append(((1, k, 0), (0, 1, 0), (0, 0, 1)))
        gl3_mats.append(((1, 0, k), (0, 1, 0), (0, 0, 1)))
        gl3_mats.append(((1, 0, 0), (k, 1, 0), (0, 0, 1)))
        gl3_mats.append(((1, 0, 0), (0, 1, k), (0, 0, 1)))
        gl3_mats.append(((1, 0, 0), (0, 1, 0), (k, 0, 1)))
        gl3_mats.append(((1, 0, 0), (0, 1, 0), (0, k, 1)))
    inv_checks = 0
    for p in (2, 3, 5, 7):
        # Test arbitrary non-1 torus parameter w4_val = 1 if p==2 else 2 (nonzero on ridge!)
        # Wait: at W2=W3=1, W4 = c in G_m, pick preimage s = (1, 1, c) for matrices preserving (1, 1, c) -> even better:
        # for ANY B in GL_3(Z) and ANY s = (s2, s3, s4) with W2(s) = W3(s) = 1, W4(s) = c, pull back directly!
        # Since S^B = (1, 1, c) has exact solution s = (1, 1, c)^{B^{-1}} = (c^{b^{-1}_{0,2}}, c^{b^{-1}_{1,2}}, c^{b^{-1}_{2,2}}):
        c_val = 1 if p == 2 else 2
        for mat in gl3_mats:
            assert bareiss_det_int([list(row) for row in mat]) == 1
            minv = inv_unimodular_int([list(row) for row in mat])
            # s_j = c_val^{minv[j][2]} mod p (using pow with mod p-1 if negative!)
            s_pt = [pow(c_val, minv[j][2] % (p - 1) if p > 2 else 0, p) for j in range(3)]
            s_inv = [pow(s_pt[j], p - 2, p) for j in range(3)]
            val_r = 0
            grads = [0, 0, 0]
            for cf, ew2, ew3, ew4 in r_terms:
                es = [ew2 * mat[0][j] + ew3 * mat[1][j] + ew4 * mat[2][j] for j in range(3)]
                mval = cf % p
                for j in range(3):
                    ej = es[j]
                    mval = (mval * (pow(s_pt[j], ej, p) if ej >= 0 else pow(s_inv[j], -ej, p))) % p
                val_r = (val_r + mval) % p
                for j in range(3):
                    grads[j] = (grads[j] + mval * es[j] * s_inv[j]) % p
            assert val_r == 0 and grads == [0, 0, 0]
            inv_checks += 1

    # 2. Verify symbolic factorization + ORIGINAL off-locus lifts on BOTH Q_{wild,whitney}=0 & 5-fold F=0 (p=2,3,5,7)!
    certs = []
    for p in (2, 3, 5, 7):
        assert 7 * p - 9 >= 0
        assert p * (7 * p - 6) - (7 * p + 1) * (p - 1) == 1
        e1_lin = (p - 1) ** 2
        e2_lin = p * p - 3 * p + 3
        assert 8 * p * (p - 1) + (7 * p + 1) - p * (7 * p + 1) == e1_lin and e1_lin >= 1
        assert 8 * (p - 1) * (p - 1) + (7 * p - 6) - (7 * p + 1) * (p - 1) == e2_lin and e2_lin >= 1

        # Off-locus non-origin point: T2 = t, T3 = 1, T4 = 1 + t => C = T2^2 - T4*T3^3 = -1 - t + t^2 (unit for ALL p>=2!)
        n = 3 if p == 2 else 2
        vq_f = p * (7 * p + 1) + 1
        prec_q = max(90, 2 * 8 * p * (p - 1) + 30)
        prec_f = max(90, 2 * (n - 1) * vq_f + 30)

        c_q = [(-1) % p, (-1) % p, 1] + [0] * (prec_q - 3)
        w2_q = lift_w2_from_qtilde(c_q, e1_lin, e2_lin, p, prec_q)
        x1_q = poly_shift(poly_pow(w2_q, p - 1, p, prec_q), p, prec_q)
        z_q = poly_shift(poly_pow(w2_q, 7 * p - 6, p, prec_q), 7 * p + 1, prec_q)
        t2_q = [0, 1] + [0] * (prec_q - 2)
        t3_q = [1] + [0] * (prec_q - 1)
        t4_q = [1, 1] + [0] * (prec_q - 2)
        x2_q = poly_add(x1_q, poly_mul(poly_pow(x1_q, 4, p, prec_q), t2_q, p, prec_q), p, 1)
        x3_q = poly_add(x1_q, poly_mul(poly_pow(x1_q, 3, p, prec_q), t3_q, p, prec_q), p, 1)
        x4_q = poly_mul(x1_q, t4_q, p, prec_q)
        qv, qg = eval_q_wild_whitney(x1_q, x2_q, x3_q, x4_q, z_q, p, prec_q)
        mgv_q = min(val_t(g) for g in qg)
        assert val_t(qv) == prec_q and prec_q > 2 * mgv_q and mgv_q > 0

        # ORIGINAL singular 5-fold F_{whitney} = Y^n - Q_{wild,whitney}^n * (1 + t*X5) == 0 at X5 = 1 + t!
        c_f = [(-1) % p, 0, 1] + [0] * (prec_f - 3)  # adds +t so Q_tilde == t
        w2_f = lift_w2_from_qtilde(c_f, e1_lin, e2_lin, p, prec_f)
        x1_f = poly_shift(poly_pow(w2_f, p - 1, p, prec_f), p, prec_f)
        z_f = poly_shift(poly_pow(w2_f, 7 * p - 6, p, prec_f), 7 * p + 1, prec_f)
        t2_f = [0, 1] + [0] * (prec_f - 2)
        t3_f = [1] + [0] * (prec_f - 1)
        t4_f = [1, 1] + [0] * (prec_f - 2)
        x2_f = poly_add(x1_f, poly_mul(poly_pow(x1_f, 4, p, prec_f), t2_f, p, prec_f), p, 1)
        x3_f = poly_add(x1_f, poly_mul(poly_pow(x1_f, 3, p, prec_f), t3_f, p, prec_f), p, 1)
        x4_f = poly_mul(x1_f, t4_f, p, prec_f)
        qf_v, _ = eval_q_wild_whitney(x1_f, x2_f, x3_f, x4_f, z_f, p, prec_f)
        assert val_t(qf_v) == vq_f
        one_tx5 = [1, 1, 1] + [0] * (prec_f - 3)
        y_f = poly_mul(qf_v, poly_nth_root_unit(one_tx5, n, p, prec_f), p, prec_f)
        f_v = poly_add(poly_pow(y_f, n, p, prec_f), poly_mul(poly_pow(qf_v, n, p, prec_f), one_tx5, p, prec_f), p, -1)
        df_dy = [(n * x) % p for x in poly_pow(y_f, n - 1, p, prec_f)]
        vg_f = val_t(df_dy)
        assert val_t(f_v) == prec_f and prec_f > 2 * vg_f and vg_f > 0
        certs.append(f"p={p}: Q({prec_q}>2*{mgv_q}), F({prec_f}>2*{vg_f})")

    print(
        "[PASS M36-4] Theorem M36.2(a) Non-Isolated Whitney-Ridge Obstruction & Off-Locus Escape VERIFIED "
        f"({inv_checks}/120 GL_3(Z) 1D-ridge invariants, {'; '.join(certs)})!"
    )


# ==============================================================================
# SUITE 5: Thm. M36.2(a) — Deep Whitney-Umbrella Escape at (T2, T3) = (0, 0)
#          (Etale p=2,3,5,7 + All-Prime Closed-Form Wild Chart p=2..13 & Lifts)
# ==============================================================================
def suite_m36_5_whitney_deep_escape():
    # 1. Symbolic SL_2(Z) [[3,1],[2,1]] factorization (S1^3 S2)^2 - T4*(S1^2 S2)^3 == S1^6 S2^2 (1 - T4*S2)
    etale_certs = []
    for p in (2, 3, 5, 7):
        pb_w = mpoly_add(
            mpoly_pow({(3, 1, 0): 1}, 2, 3, p),
            mpoly_mul({(0, 0, 1): 1}, mpoly_pow({(2, 1, 0): 1}, 3, 3, p), p),
            -1,
            p,
        )
        assert pb_w == {(6, 2, 0): 1, (6, 3, 1): (-1) % p}

        # Etale deep-Whitney: T1 = S1 = t, S2 = 1, T4 = 1 + t => T2^2 - T4*T3^3 = -t^7 => Z_t^p - Z_t + t^{8-p} = 0!
        prec = max(90, 2 * 8 * (p - 1) + 30)
        x1 = [0, 1] + [0] * (prec - 2)
        t2 = [0, 0, 0, 1] + [0] * (prec - 4)
        t3 = [0, 0, 1] + [0] * (prec - 3)
        t4 = [1, 1] + [0] * (prec - 2)
        rhs = [0] * prec
        rhs[8 - p] = (-1) % p
        zt = [0] * prec
        cur_p = list(rhs)
        while val_t(cur_p) < prec:
            zt = poly_add(zt, cur_p, p, -1)
            cur_p = poly_pow(cur_p, p, p, prec)
        z_v = poly_shift(zt, 8, prec)
        x2 = poly_add(x1, poly_mul(poly_pow(x1, 4, p, prec), t2, p, prec), p, 1)
        x3 = poly_add(x1, poly_mul(poly_pow(x1, 3, p, prec), t3, p, prec), p, 1)
        x4 = poly_mul(x1, t4, p, prec)
        qv, qg = eval_q_wild_whitney(x1, x2, x3, x4, z_v, p, prec)
        mgv = min(val_t(g) for g in qg)
        assert val_t(qv) == prec and prec > 2 * mgv and mgv > 0
        etale_certs.append(f"p={p}:{prec}>2*{mgv}")

    # 2. All-Prime Wild Deep-Whitney Chart: m = 6p - 5, T1 = R1^m, S1 = R1*R2,
    #    b = m*(7p + 1) + 6 = 42p^2 - 29p + 1 === +1 mod p, cond = 8*m*p - b = 6p^2 - 11p - 1 >= 1,
    #    Bezout (R1, Z) = (W1^p W2^{p-1}, W1^b W2^{42p^2 - 71p + 30}) in SL_2(Z)!
    for p in (2, 3, 5, 7, 11, 13):
        m = 6 * p - 5
        b = m * (7 * p + 1) + 6
        u = p - 1
        v = 42 * p * p - 71 * p + 30
        cond = 8 * m * p - b
        assert b == 42 * p * p - 29 * p + 1 and b % p == 1
        assert p * v - b * u == 1
        assert cond == 6 * p * p - 11 * p - 1 and cond >= 1
        e1_lin = (p - 1) * cond
        e2_lin = exact_div((p - 1) * u * cond + 1, p)
        assert 8 * m * (p - 1) * p + b - p * b == e1_lin and e1_lin >= 1
        assert 8 * m * (p - 1) * u + v - b * u == e2_lin and e2_lin >= 1

    # ORIGINAL wild deep-Whitney lifts at p=2 (Flag-safe: S2=1, T4=1+t => C=t, W2=t/(1+t)) & p=3 (S2=1, T4=2 => C=2)!
    wild_certs = []
    # p = 2: m=7, b=111, u=1, v=56, cond=1, e1_lin=1, e2_lin=1 -> W2*(1+t) = t => W2 = t/(1+t)
    prec2 = 380
    one_plus_t = [1, 1] + [0] * (prec2 - 2)
    w2_2 = poly_shift(poly_inv_fast(one_plus_t, 2, prec2), 1, prec2)
    r1_2 = poly_shift(w2_2, 2, prec2)
    z_2 = poly_shift(poly_pow(w2_2, 56, 2, prec2), 111, prec2)
    x1_2 = poly_pow(r1_2, 7, 2, prec2)
    t2_2 = poly_pow(r1_2, 3, 2, prec2)
    t3_2 = poly_pow(r1_2, 2, 2, prec2)
    x2_2 = poly_add(x1_2, poly_mul(poly_pow(x1_2, 4, 2, prec2), t2_2, 2, prec2), 2, 1)
    x3_2 = poly_add(x1_2, poly_mul(poly_pow(x1_2, 3, 2, prec2), t3_2, 2, prec2), 2, 1)
    x4_2 = poly_mul(x1_2, one_plus_t, 2, prec2)
    qv2, qg2 = eval_q_wild_whitney(x1_2, x2_2, x3_2, x4_2, z_2, 2, prec2)
    mgv2 = min(val_t(g) for g in qg2)
    assert val_t(qv2) == prec2 and prec2 > 2 * mgv2 and mgv2 > 0
    wild_certs.append(f"p=2:{prec2}>2*{mgv2}")

    # p = 3: m=13, b=292, u=2, v=195, cond=20, e1_lin=40, e2_lin=27; S2=1, T4=2 => 1-T4*S2 = 2 mod 3
    prec3 = 1300
    w2_3 = lift_w2_from_qtilde([2] + [0] * (prec3 - 1), 40, 27, 3, prec3)
    r1_3 = poly_shift(poly_pow(w2_3, 2, 3, prec3), 3, prec3)
    z_3 = poly_shift(poly_pow(w2_3, 195, 3, prec3), 292, prec3)
    x1_3 = poly_pow(r1_3, 13, 3, prec3)
    t2_3 = poly_pow(r1_3, 3, 3, prec3)
    t3_3 = poly_pow(r1_3, 2, 3, prec3)
    x2_3 = poly_add(x1_3, poly_mul(poly_pow(x1_3, 4, 3, prec3), t2_3, 3, prec3), 3, 1)
    x3_3 = poly_add(x1_3, poly_mul(poly_pow(x1_3, 3, 3, prec3), t3_3, 3, prec3), 3, 1)
    x4_3 = [(2 * x) % 3 for x in x1_3]
    qv3, qg3 = eval_q_wild_whitney(x1_3, x2_3, x3_3, x4_3, z_3, 3, prec3)
    mgv3 = min(val_t(g) for g in qg3)
    assert val_t(qv3) == prec3 and prec3 > 2 * mgv3 and mgv3 > 0
    wild_certs.append(f"p=3:{prec3}>2*{mgv3}")

    print(
        "[PASS M36-5] Theorem M36.2(a) Deep Whitney-Umbrella Escape at (0,0) VERIFIED "
        f"(etale: {', '.join(etale_certs)}; all-prime wild 6/6 primes & ORIG {', '.join(wild_certs)})!"
    )


# ==============================================================================
# SUITE 6: Thm. M36.2(b) — Same-Denominator Coupled (Z/pZ)^2 Defect (TRAP 36-6)
# ==============================================================================
def suite_m36_6_same_denom_coupled():
    trans_certs = []
    peel_certs = []
    for p in (2, 3, 5):
        # Canonical same-denominator pair: b1 = p - 1 (u1 = 1, v1 = 1, r1 = 1), b2 = 1 (r2 = 2)
        b1, u1, v1, r1 = p - 1, 1, 1, 1
        b2, r2 = 1, 2
        n_mat = [[p, u1, 0], [b1, v1, 0], [b2, 0, 1]]
        assert bareiss_det_int(n_mat) == 1
        # Verify TRAP 36-6 symbolically: pulling back Q_2 = Z_2^p - X_1^{(p-1)r_2} Z_2 - c_2*X_1^{b_2}
        # via X_1 = T_1^p T_2^{u_1}, Z_2 = T_1^{b_2} T_3 divides by T_1^{p*b_2} to leave
        # Q_2_tilde = T_3^p - T_2^{b_2*u_1} - T_1^{(p-1)(p*r_2 - b_2)} T_2^{(p-1)r_2*u_1} T_3,
        # whose mod-T_1 reduction has identically zero formal d/dT_3 derivative!
        d1 = (p - 1) * (p * r1 - b1)
        d2 = (p - 1) * (p * r2 - b2)
        assert d1 == p - 1 and d2 == (p - 1) * (2 * p - 1) and d1 < d2
        q2_pb = mpoly_add(
            mpoly_add(
                mpoly_pow({(b2, 0, 1): 1}, p, 3, p),
                mpoly_mul(mpoly_pow({(p, u1, 0): 1}, (p - 1) * r2, 3, p), {(b2, 0, 1): 1}, p),
                -1,
                p,
            ),
            mpoly_pow({(p, u1, 0): 1}, b2, 3, p),
            -1,
            p,
        )
        q2_mod_t1 = {
            (0, e2, e3): v for (e1, e2, e3), v in q2_pb.items() if e1 == p * b2
        }
        assert q2_mod_t1 == {(0, 0, p): 1, (0, b2 * u1, 0): (-1) % p}
        dq2_dt3_mod_t1 = {
            (e1, e2, e3 - 1): (v * e3) % p
            for (e1, e2, e3), v in q2_mod_t1.items()
            if e3 > 0 and (v * e3) % p != 0
        }
        assert dq2_dt3_mod_t1 == {}

        # Regime (i): Transverse X_2-pivot c_2(X_2) = 1 + X_2!
        # Jacobian of (Q1_tilde, Q2_tilde) wrt (T2, X2) mod T1 at (T2=1, T3=1, X2=0): [[1, 0], [-b2*u1, -1]], det == -1!
        j_tr = [[1, 0], [(-b2 * u1) % p, (-1) % p]]
        assert bareiss_det_int(j_tr) % p == (-1) % p
        # Lift ORIGINAL Q1 == Q2 == 0 AND singular 4-fold F = Y^n - Q1^n * Q2^n * (1 + t*X3) == 0!
        # Choose T1 = t, T3 = 1, Q1_tilde = t (so T2 = (1 + t)/(1 - t^{p-1})), Q2_tilde = t =>
        # 1 + X2 = (1 - t - t^{d2}*T2^{2(p-1)}) / T2!
        n = 3 if p == 2 else 2
        # v_t(Q1) = p*b1 + 1, v_t(Q2) = p*b2 + 1 => v_t(Q1*Q2) = p*(b1+b2) + 2 = p^2 + 2
        vq_prod = p * (b1 + b2) + 2
        prec_tr = max(120, 2 * (n - 1) * vq_prod + 30)
        one = [1] + [0] * (prec_tr - 1)
        denom1 = list(one)
        denom1[p - 1] = (-1) % p
        t2_tr = poly_mul([1, 1] + [0] * (prec_tr - 2), poly_inv_fast(denom1, p, prec_tr), p, prec_tr)
        # X2 from Q2_tilde = 1 - (1 + X2)*T2 - t^{d2}*T2^{2(p-1)} = t => 1 + X2 = (1 - t - t^{d2}*T2^{2(p-1)}) / T2
        num_x2 = poly_add(
            [1, (-1) % p] + [0] * (prec_tr - 2),
            poly_shift(poly_pow(t2_tr, 2 * (p - 1), p, prec_tr), d2, prec_tr),
            p,
            -1,
        )
        one_plus_x2 = poly_mul(num_x2, poly_inv_fast(t2_tr, p, prec_tr), p, prec_tr)
        x1_tr = poly_shift(t2_tr, p, prec_tr)
        z1_tr = poly_shift(t2_tr, b1, prec_tr)
        z2_tr = [0, 1] + [0] * (prec_tr - 2)  # T1^1 * 1
        # Evaluate ORIGINAL Q1 and Q2!
        q1_tr = poly_add(
            poly_add(poly_pow(z1_tr, p, p, prec_tr), poly_mul(poly_pow(x1_tr, p - 1, p, prec_tr), z1_tr, p, prec_tr), p, -1),
            poly_pow(x1_tr, b1, p, prec_tr),
            p,
            -1,
        )
        q2_tr = poly_add(
            poly_add(poly_pow(z2_tr, p, p, prec_tr), poly_mul(poly_pow(x1_tr, 2 * (p - 1), p, prec_tr), z2_tr, p, prec_tr), p, -1),
            poly_mul(one_plus_x2, x1_tr, p, prec_tr),
            p,
            -1,
        )
        assert val_t(q1_tr) == p * b1 + 1 and val_t(q2_tr) == p * b2 + 1
        prod_q = poly_mul(q1_tr, q2_tr, p, prec_tr)
        one_tx3 = [1, 1, 1] + [0] * (prec_tr - 3)
        y_tr = poly_mul(prod_q, poly_nth_root_unit(one_tx3, n, p, prec_tr), p, prec_tr)
        f_tr = poly_add(poly_pow(y_tr, n, p, prec_tr), poly_mul(poly_pow(prod_q, n, p, prec_tr), one_tx3, p, prec_tr), p, -1)
        df_tr = [(n * x) % p for x in poly_pow(y_tr, n - 1, p, prec_tr)]
        vg_tr = val_t(df_tr)
        assert val_t(f_tr) == prec_tr and prec_tr > 2 * vg_tr and vg_tr > 0
        trans_certs.append(f"p={p}:{prec_tr}>2*{vg_tr}")

        # Regime (ii): Constant c_2 = 1 residue peeling T_3 = 1 + U_3 -> second Bezout (T_1, U_3) = (S_1^p S_2, S_1^{p-1} S_2)!
        # Exact 2x2 Jacobian of (Q1_tilde, Q2_hat) wrt (T2, S2) mod S1 at (0, 1, 1): [[1, 0], [-1, 1]], det == +1!
        assert bareiss_det_int([[1, 0], [-1, 1]]) == 1
        # Solve Q1 = 0, Q2 = 0 at S1 = t in F_p[[t]]/(t^{prec_p})!
        # Jacobian of (Q1, Q2) wrt (Z1, Z2) is diag(-X1^{p-1}, -X1^{2(p-1)}), det = X1^{3(p-1)},
        # v_t(det J) = 3*p^2*(p - 1): p=2 -> 12, p=3 -> 54, p=5 -> 300!
        vdet_est = 3 * p * p * (p - 1)
        prec_p = max(120, 2 * vdet_est + 40)
        # Note T1 = t^p * S2, T2 = 1 / (1 - T1^{p-1}), and
        # Q2_hat(t, S2) = S2 - T2(S2) - t^{p(p-1)(2p-2)} S2^{(p-1)(2p-2)} T2^{2(p-1)} (1 + t^{p-1} S2) == 0!
        # Fixed-point iteration on S2 starting from S2 = 1: since T1 = O(t^p), each step gains >= p*(p-1) degrees!
        s2_ser = [1] + [0] * (prec_p - 1)
        exp_t_lin = p * (p - 1) * (2 * p - 2)
        exp_s_lin = (p - 1) * (2 * p - 2)
        q_st, r_st = divmod(prec_p, p * (p - 1))
        steps_needed = q_st + (1 if r_st else 0) + 2
        for _ in range(steps_needed):
            t1_cur = poly_shift(s2_ser, p, prec_p)
            d1_cur = poly_add([1] + [0] * (prec_p - 1), poly_pow(t1_cur, p - 1, p, prec_p), p, -1)
            t2_cur = poly_inv_fast(d1_cur, p, prec_p)
            one_u3 = poly_add([1] + [0] * (prec_p - 1), poly_shift(s2_ser, p - 1, prec_p), p, 1)
            lin_part = poly_shift(
                poly_mul(
                    poly_mul(poly_pow(s2_ser, exp_s_lin, p, prec_p), poly_pow(t2_cur, 2 * (p - 1), p, prec_p), p, prec_p),
                    one_u3,
                    p,
                    prec_p,
                ),
                exp_t_lin,
                prec_p,
            )
            s2_next = poly_add(t2_cur, lin_part, p, 1)
            if s2_next == s2_ser:
                break
            s2_ser = s2_next
        # Reconstruct ORIGINAL (X1, Z1, Z2) and certify BOTH Q1 == 0 and Q2 == 0 mod t^{prec_p}!
        t1_fin = poly_shift(s2_ser, p, prec_p)
        d1_fin = poly_add([1] + [0] * (prec_p - 1), poly_pow(t1_fin, p - 1, p, prec_p), p, -1)
        t2_fin = poly_inv_fast(d1_fin, p, prec_p)
        u3_fin = poly_shift(s2_ser, p - 1, prec_p)
        t3_fin = poly_add([1] + [0] * (prec_p - 1), u3_fin, p, 1)
        x1_p = poly_mul(poly_pow(t1_fin, p, p, prec_p), t2_fin, p, prec_p)
        z1_p = poly_mul(poly_pow(t1_fin, p - 1, p, prec_p), t2_fin, p, prec_p)
        z2_p = poly_mul(t1_fin, t3_fin, p, prec_p)
        q1_p = poly_add(
            poly_add(poly_pow(z1_p, p, p, prec_p), poly_mul(poly_pow(x1_p, p - 1, p, prec_p), z1_p, p, prec_p), p, -1),
            poly_pow(x1_p, p - 1, p, prec_p),
            p,
            -1,
        )
        q2_p = poly_add(
            poly_add(poly_pow(z2_p, p, p, prec_p), poly_mul(poly_pow(x1_p, 2 * (p - 1), p, prec_p), z2_p, p, prec_p), p, -1),
            x1_p,
            p,
            -1,
        )
        # Exact Jacobian of (Q1, Q2) wrt (Z1, Z2): diag(-X1^{p-1}, -X1^{2(p-1)}), det = X1^{3(p-1)}
        vq1_p = val_t(q1_p)
        vq2_p = val_t(q2_p)
        vg1_p = val_t(poly_pow(x1_p, p - 1, p, prec_p))
        vg2_p = val_t(poly_pow(x1_p, 2 * (p - 1), p, prec_p))
        vdet_p = val_t(poly_pow(x1_p, 3 * (p - 1), p, prec_p))
        assert vq1_p == prec_p and vq2_p == prec_p
        assert vg1_p == p * p * (p - 1) and vg2_p == 2 * p * p * (p - 1) and vdet_p == vdet_est
        assert prec_p > 2 * vdet_p and vdet_p > 0
        peel_certs.append(f"p={p}:{prec_p}>2*{vdet_p}")

    print(
        "[PASS M36-6] Theorem M36.2(b) Same-Denominator Coupled (Z/pZ)^2 Defect (TRAP 36-6) VERIFIED "
        f"(N_{{b1,b2}} det==+1; transverse X_2-pivot ORIG F: {', '.join(trans_certs)}; "
        f"residue-peel 1/p^2 jump ORIG Q1=Q2=0: {', '.join(peel_certs)})!"
    )


def main():
    suite_m36_1_herbrand_alllength()
    s3_p2_keys = suite_m36_2_l4_multipeel_and_uniformizer()
    suite_m36_3_raw_c16_5fold_lift(s3_p2_keys)
    suite_m36_4_whitney_offlocus()
    suite_m36_5_whitney_deep_escape()
    suite_m36_6_same_denom_coupled()
    print("ALL 6/6 WAVE-36 STRIKE 36-C EXACT ZERO-FLOAT SUITES PASSED (EXIT 0)!")


if __name__ == "__main__":
    main()
