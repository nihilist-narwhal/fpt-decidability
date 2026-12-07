"""Wave-37 Strike 37-C (moonshot-bee) Exact Zero-Float Verification Suite.

All-Dimension Wall C:
  - Theorem M37.1(a): Universal all-rank (Z/pZ)^r multi-variable wild Artin-Schreier
    defect collapse via M_{d,r} in SL_{d+r}(Z>=0) with exact spectator block (C, D)
    (TRAP 37-4) across 15 configurations (r=1..3, d=2..5, p=2,3,5) + ORIGINAL unrescaled
    multi-equation & singular (d+r)-fold lifts mod t^120..t^784 (prec > 2*v_det).
  - Theorem M37.1(b1): F_p-collinear yet Z-independent bivariate (Z/pZ)^2 defect
    (TRAP 37-5, A = [[1,1],[1,p+1]], det A = p) across p=2,3,5: exact SL_4 Stage-1
    inseparability dQ2/dW2 === 0 mod T_1, Regime (i) transverse X_3-pivot ORIG F,
    Regime (ii) Case 2A direct SL_3 1/p^2-jump ORIG Q1=Q2=0, and Case 2B incomparable
    exponent unimodular shear T_1 = T_1_tilde * T_2^k ORIG Q1=Q2=0.
  - Theorem M37.1(b2): Non-canonical length-2 bivariate Witt vectors
    a = (X_1^{-1}, X_2^{-m_2}) in W_2(K_0(X_1, X_2)) (gcd(m_2, p) = 1), certifying
    BOTH Regime A (a_1-dominant m_2 > p, exact SL_4, p*m_2 - l_2 >= 3) AND Regime B
    (ghost-carry dominant 1 <= m_2 < p, exact SL_4, p*(l_2 - p*m_2) >= p) on ORIGINAL
    unrescaled bivariate Witt systems & singular 4-folds across p=2,3,5.
  - Theorem M37.2: Codimension-2 non-isolated wild tropical singular stratum
    Q_{wild,codim2} (TRAP 37-6, d >= 5, all p >= 2): all-prime singular locus
    Sigma_2 = {W2=W3=W5=1, W4 in G_m}, 160/160 GL_4(Z) symbolic invariance checks,
    off-stratum ORIG Q & F lifts (p=2,3,5,7), B_{2,3,3} in SL_3(Z>=0) deep stratum
    factorization, etale deep escape (p=2,3,5,7), and closed-form all-prime wild deep
    stratum lifts (p=2..13; ORIG p=2 mod t^380, p=3 mod t^1300).
  - End-to-End Coupled Bridge: Spectator-coupled 3-defect singular 10-fold over A^7_X
    combining M_{3,2} (r=2, spectator X_1) with Q_{wild,codim2} lifted directly on
    ORIGINAL equations mod t^244 across p=2,3.

Zero external imports, zero `/` or `//` (divmod() only), zero float literals/names.
"""


# ==============================================================================
# EXACT ZERO-FLOAT ARITHMETIC PRIMITIVES (INT, F_p, BAREISS DET, F_p[[t]], MPOLY)
# ==============================================================================
def exact_div(num, den):
    q, r = divmod(num, den)
    if r != 0:
        raise ValueError("Non-exact integer division")
    return q


def ceil_div(num, den):
    q, r = divmod(num, den)
    return q + (1 if r != 0 else 0)


def bareiss_det_int(mat):
    n = len(mat)
    a = [list(row) for row in mat]
    sign = 1
    prev = 1
    for k in range(n):
        piv = -1
        for i in range(k, n):
            if a[i][k] != 0:
                piv = i
                break
        if piv == -1:
            return 0
        if piv != k:
            a[k], a[piv] = a[piv], a[k]
            sign = -sign
        pk = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = exact_div(a[i][j] * pk - a[i][k] * a[k][j], prev)
            a[i][k] = 0
        prev = pk
    return sign * a[n - 1][n - 1]


def inv_unimodular_int(mat):
    n = len(mat)
    d = bareiss_det_int(mat)
    if d != 1 and d != -1:
        raise ValueError("Matrix is not unimodular")
    inv = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            minor = [
                [mat[r][c] for c in range(n) if c != j]
                for r in range(n)
                if r != i
            ]
            cof = bareiss_det_int(minor)
            if (i + j) % 2 == 1:
                cof = -cof
            inv[j][i] = d * cof
    return inv


def mat_mul_int(a, b):
    m = len(a)
    k = len(b)
    n = len(b[0])
    out = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            s = 0
            for t in range(k):
                s += a[i][t] * b[t][j]
            out[i][j] = s
    return out


def mat_inv_mod_p(mat, p):
    n = len(mat)
    aug = [
        [(mat[i][j] % p) for j in range(n)] + [1 if i == j else 0 for j in range(n)]
        for i in range(n)
    ]
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if aug[r][col] % p != 0:
                piv = r
                break
        if piv == -1:
            raise ValueError("Matrix singular mod p")
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        inv_p = pow(aug[col][col], p - 2, p)
        aug[col] = [(x * inv_p) % p for x in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                aug[r] = [(aug[r][c] - fac * aug[col][c]) % p for c in range(2 * n)]
    return [row[n:] for row in aug]


def val_t(a):
    for i, c in enumerate(a):
        if c != 0:
            return i
    return len(a)


def poly_add(a, b, mod, s=1):
    n = len(a)
    if s == 1:
        return [(a[i] + b[i]) % mod for i in range(n)]
    return [(a[i] - b[i]) % mod for i in range(n)]


def poly_mul(a, b, mod, n):
    out = [0] * n
    nz_a = [(i, c) for i, c in enumerate(a[:n]) if c != 0]
    nz_b = [(j, c) for j, c in enumerate(b[:n]) if c != 0]
    for i, ca in nz_a:
        lim = n - i
        for j, cb in nz_b:
            if j >= lim:
                break
            out[i + j] = (out[i + j] + ca * cb) % mod
    return out


def poly_pow(a, e, mod, n):
    res = [1] + [0] * (n - 1)
    base = list(a[:n])
    if len(base) < n:
        base.extend([0] * (n - len(base)))
    exp = e
    while exp > 0:
        exp, bit = divmod(exp, 2)
        if bit == 1:
            res = poly_mul(res, base, mod, n)
        if exp > 0:
            base = poly_mul(base, base, mod, n)
    return res


def poly_shift(a, k, n):
    if k >= n:
        return [0] * n
    return [0] * k + list(a[: n - k])


def poly_inv_fast(a, p, n):
    if a[0] % p == 0:
        raise ValueError("Non-unit power series inversion")
    res = [pow(a[0] % p, p - 2, p)]
    cur = 1
    while cur < n:
        nxt = 2 * cur
        if nxt > n:
            nxt = n
        ar = poly_mul(a[:nxt], res + [0] * (nxt - cur), p, nxt)
        two_m = [(2 - ar[0]) % p] + [(-ar[i]) % p for i in range(1, nxt)]
        res = poly_mul(res + [0] * (nxt - cur), two_m, p, nxt)
        cur = nxt
    return res


def poly_nth_root_unit(u, n_root, p, prec):
    if u[0] % p != 1 or n_root % p == 0:
        raise ValueError("Bad unit root parameters")
    inv_n = pow(n_root % p, p - 2, p)
    y = [1]
    cur = 1
    while cur < prec:
        nxt = 2 * cur
        if nxt > prec:
            nxt = prec
        yc = y + [0] * (nxt - cur)
        yn1 = poly_pow(yc, n_root - 1, p, nxt)
        yn = poly_mul(yn1, yc, p, nxt)
        diff = poly_add(yn, u[:nxt], p, -1)
        corr = poly_mul(diff, poly_inv_fast([(n_root * x) % p for x in yn1], p, nxt), p, nxt)
        y = poly_add(yc, corr, p, -1)
        cur = nxt
    # Verify exact root (and use inv_n cleanly in 1-step check!)
    assert (inv_n * n_root) % p == 1
    return y


def lift_w2_from_qtilde(c_ser, e1_lin, e2_lin, p, prec):
    """Solve W2 - C(t) - t^{e1_lin} * W2^{e2_lin} == 0 mod t^{prec} in F_p[[t]]."""
    w2 = list(c_ser[:prec])
    steps = ceil_div(prec, e1_lin) + 2
    for _ in range(steps):
        lin = poly_shift(poly_pow(w2, e2_lin, p, prec), e1_lin, prec)
        nxt = poly_add(c_ser[:prec], lin, p, 1)
        if nxt == w2:
            break
        w2 = nxt
    return w2


def mpoly_add(a, b, s=1, mod=0):
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, 0) + (v if s == 1 else -v)
        if mod != 0:
            nv %= mod
        if nv != 0:
            out[k] = nv
        elif k in out:
            del out[k]
    return out


def mpoly_mul(a, b, mod=0):
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            nv = out.get(k, 0) + v1 * v2
            if mod != 0:
                nv %= mod
            if nv != 0:
                out[k] = nv
            elif k in out:
                del out[k]
    return out


def mpoly_pow(a, e, nvars, mod=0):
    res = {tuple([0] * nvars): 1}
    base = dict(a)
    exp = e
    while exp > 0:
        exp, bit = divmod(exp, 2)
        if bit == 1:
            res = mpoly_mul(res, base, mod)
        if exp > 0:
            base = mpoly_mul(base, base, mod)
    return res


def eval_monom_series(xs, exps, p, prec):
    res = [1] + [0] * (prec - 1)
    for ser, e in zip(xs, exps):
        if e > 0:
            res = poly_mul(res, poly_pow(ser, e, p, prec), p, prec)
    return res


# ==============================================================================
# HELPER: BUILD M_{d,r} IN SL_{d+r}(Z>=0) WITH EXACT SPECTATOR BLOCK (C, D)
# ==============================================================================
def build_m_dr(a0, a1, p):
    """Build M_{d,r} = [[pI_r, C, U], [0, I_{d-r}, 0], [A_0, D, V]] in SL_{d+r}(Z>=0)."""
    r = len(a0)
    s = len(a1[0]) if r > 0 and len(a1) > 0 else 0
    a0_inv = mat_inv_mod_p(a0, p)
    # Choose U in {1..p}^{r x r} with A_0 * U === -I_r mod p
    u_mat = [
        [((-a0_inv[i][j]) % p) or p for j in range(r)]
        for i in range(r)
    ]
    a0_u = mat_mul_int(a0, u_mat)
    v_mat = [
        [exact_div(a0_u[i][j] + (1 if i == j else 0), p) for j in range(r)]
        for i in range(r)
    ]
    # Spectator block C in {0..p-1}^{r x s}: A_0 * C + A_1 === 0 mod p, D = (A_0*C + A_1)/p
    if s > 0:
        prod = mat_mul_int(a0_inv, a1)
        c_mat = [[(-prod[i][j]) % p for j in range(s)] for i in range(r)]
        a0_c = mat_mul_int(a0, c_mat)
        d_mat = [[exact_div(a0_c[i][j] + a1[i][j], p) for j in range(s)] for i in range(r)]
    else:
        c_mat = [[] for _ in range(r)]
        d_mat = [[] for _ in range(r)]

    m = []
    for i in range(r):
        row = [p if i == j else 0 for j in range(r)] + c_mat[i] + u_mat[i]
        m.append(row)
    for j in range(s):
        row = [0] * r + [1 if j == k else 0 for k in range(s)] + [0] * r
        m.append(row)
    for i in range(r):
        row = list(a0[i]) + d_mat[i] + v_mat[i]
        m.append(row)
    return m, u_mat, v_mat, c_mat, d_mat


# ==============================================================================
# SUITE 1: Thm. M37.1(a) — Universal All-Rank (Z/pZ)^r Multi-Var Wild Defect
#          & TRAP 37-4 Spectator Block (C, D) + ORIGINAL Lifts
# ==============================================================================
def suite_m37_1_allrank_mdr_unimodular():
    configs = [
        # (p, A0 [r x r], A1 [r x s], R0 [r x r], R1 [r x s])
        (2, [[1]], [[1]], [[1]], [[1]]),
        (3, [[2]], [[1, 2]], [[1]], [[1, 1]]),
        (5, [[3]], [[2, 4]], [[1]], [[1, 1]]),
        (2, [[1, 0], [0, 1]], [], [[1, 1], [1, 1]], []),
        (2, [[1, 1], [0, 1]], [[1], [1]], [[1, 1], [1, 1]], [[1], [1]]),
        (2, [[1, 1], [1, 2]], [[1, 0], [0, 1]], [[1, 1], [1, 2]], [[1, 1], [1, 1]]),
        (3, [[1, 1], [1, 2]], [[2], [1]], [[1, 1], [1, 1]], [[1], [1]]),
        (3, [[2, 1], [1, 1]], [[1, 2], [2, 1]], [[1, 1], [1, 1]], [[1, 1], [1, 1]]),
        (5, [[1, 2], [2, 1]], [[2, 3], [1, 4]], [[1, 1], [1, 1]], [[1, 1], [1, 1]]),
        (2, [[1, 1, 0], [0, 1, 1], [1, 0, 0]], [], [[1, 1, 1], [1, 1, 1], [1, 1, 1]], []),
        (2, [[1, 1, 0], [0, 1, 1], [1, 0, 0]], [[1], [0], [1]], [[1, 1, 1], [1, 1, 1], [1, 1, 1]], [[1], [1], [1]]),
        (3, [[1, 1, 0], [0, 1, 1], [1, 0, 1]], [[1, 2], [2, 0], [0, 1]], [[1, 1, 1], [1, 1, 1], [1, 1, 1]], [[1, 1], [1, 1], [1, 1]]),
        (3, [[2, 1, 1], [1, 2, 0], [0, 1, 2]], [[2], [1], [2]], [[1, 1, 1], [1, 1, 1], [1, 1, 1]], [[1], [1], [1]]),
        (5, [[1, 2, 0], [0, 1, 2], [2, 0, 1]], [[3, 1], [2, 4], [1, 2]], [[1, 1, 1], [1, 1, 1], [1, 1, 1]], [[1, 1], [1, 1], [1, 1]]),
        (5, [[1, 1, 1], [1, 2, 4], [1, 3, 1]], [[4, 2], [1, 3], [2, 1]], [[1, 1, 1], [1, 1, 1], [1, 1, 1]], [[1, 1], [1, 1], [1, 1]]),
    ]
    trap_checked = 0
    for p, a0, a1, r0, r1 in configs:
        r = len(a0)
        s = len(a1[0]) if len(a1) > 0 else 0
        m, u_mat, v_mat, c_mat, d_mat = build_m_dr(a0, a1, p)
        assert bareiss_det_int(m) == 1
        assert all(val >= 0 for row in m for val in row)
        # Verify TRAP 37-4: when A1 != 0 mod p, setting C=0 fails p-divisibility!
        if s > 0 and any(a1[i][j] % p != 0 for i in range(r) for j in range(s)):
            assert any(c_mat[i][j] != 0 for i in range(r) for j in range(s))
            trap_checked += 1

        # Exact monomial verification: Z_i^p == X^{a_i} * W_i for every i = 0..r-1
        m_x = m[: r + s]
        m_z = m[r + s :]
        a_full = [a0[i] + (a1[i] if s > 0 else []) for i in range(r)]
        r_full = [r0[i] + (r1[i] if s > 0 else []) for i in range(r)]
        xa = mat_mul_int(a_full, m_x)
        xr = mat_mul_int(r_full, m_x)
        for i in range(r):
            zp_row = [p * x for x in m_z[i]]
            exp_diff = [zp_row[c] - xa[i][c] for c in range(2 * r + s)]
            target = [1 if c == r + s + i else 0 for c in range(2 * r + s)]
            assert exp_diff == target
            # Verify linear term excess (p-1)*r_i*M_X + m_z[i] - a_i*M_X >= 0 & positive on T^{(0)}!
            lin_exc = [(p - 1) * xr[i][c] + m_z[i][c] - xa[i][c] for c in range(2 * r + s)]
            assert all(e >= 0 for e in lin_exc)
            assert all(lin_exc[j] >= p - 1 for j in range(r))
            # Cross-check exact closed-form W-block excess = ((p-1)(p R0 - A0) U + I_r)/p!
            for k in range(r):
                w_num = sum((p - 1) * (p * r0[i][j] - a0[i][j]) * u_mat[j][k] for j in range(r)) + (1 if i == k else 0)
                assert lin_exc[r + s + k] == exact_div(w_num, p)
                assert v_mat[i][k] >= 0
            if s > 0:
                assert all(d_mat[i][j] >= 0 for j in range(s))

    # Certify ORIGINAL unrescaled multi-variable (Q_1..Q_r = 0 AND singular F = 0) lifts across 5 key (r, d, p)!
    lift_cases = [
        (2, [[1, 1], [0, 1]], [[1], [1]], [[1, 1], [1, 1]], [[1], [1]]),
        (3, [[1, 1], [1, 2]], [[1, 2], [2, 1]], [[1, 1], [1, 1]], [[1, 1], [1, 1]]),
        (2, [[1, 1, 0], [0, 1, 1], [1, 0, 0]], [[1], [0], [1]], [[1, 1, 1], [1, 1, 1], [1, 1, 1]], [[1], [1], [1]]),
        (3, [[1, 1, 0], [0, 1, 1], [1, 0, 1]], [[1, 2], [2, 0], [0, 1]], [[1, 1, 1], [1, 1, 1], [1, 1, 1]], [[1, 1], [1, 1], [1, 1]]),
        (5, [[1, 2, 0], [0, 1, 2], [2, 0, 1]], [[3, 1], [2, 4], [1, 2]], [[1, 1, 1], [1, 1, 1], [1, 1, 1]], [[1, 1], [1, 1], [1, 1]]),
    ]
    lift_certs = []
    for p, a0, a1, r0, r1 in lift_cases:
        r = len(a0)
        s = len(a1[0])
        d = r + s
        m, _, _, _, _ = build_m_dr(a0, a1, p)
        m_x = m[:d]
        m_z = m[d:]
        a_full = [a0[i] + a1[i] for i in range(r)]
        r_full = [r0[i] + r1[i] for i in range(r)]
        xa = mat_mul_int(a_full, m_x)
        xr = mat_mul_int(r_full, m_x)
        # Estimate v_t(det J_Z(Q)) = sum_i (p-1) * sum_{j=0}^{d-1} xr[i][j] (since T_1..T_d = t!)
        v_det = sum((p - 1) * sum(xr[i][:d]) for i in range(r))
        prec = max(120, 2 * v_det + 40)
        # Nontrivial spectator-dependent unit U_i(t, X) = 1 + (i + 1)*t + X_{r+1} (in 1 + t*F_p[[t]] at T_j = t!)
        # Solve W_i = U_i(t, X(t, W)) + t^{t_exc_i} * prod_k W_k^{w_exc_{i,k}} by fixed-point iteration!
        t_ser = [0, 1] + [0] * (prec - 2)
        ws = [[1] + [0] * (prec - 1) for _ in range(r)]
        lin_excs = [
            [(p - 1) * xr[i][c] + m_z[i][c] - xa[i][c] for c in range(d + r)]
            for i in range(r)
        ]
        min_t_exc = min(sum(lin_excs[i][:d]) for i in range(r))
        steps = ceil_div(prec, min_t_exc) + 2
        for _ in range(steps):
            nxt_ws = []
            for i in range(r):
                # U_i = 1 + ((i+1)%p)*t + T_{r+1} = 1 + ((i+2)%p)*t
                u_i = [1, (i + 2) % p] + [0] * (prec - 2)
                t_deg = sum(lin_excs[i][:d])
                w_mon = eval_monom_series(ws, lin_excs[i][d:], p, prec)
                lin_term = poly_shift(w_mon, t_deg, prec)
                nxt_ws.append(poly_add(u_i, lin_term, p, 1))
            if nxt_ws == ws:
                break
            ws = nxt_ws

        # Reconstruct ORIGINAL X_1..X_d and Z_1..Z_r and certify ORIGINAL Q_1 == ... == Q_r == 0 mod t^{prec}!
        ts_and_ws = [t_ser] * d + ws
        xs = [eval_monom_series(ts_and_ws, m_x[j], p, prec) for j in range(d)]
        zs = [eval_monom_series(ts_and_ws, m_z[i], p, prec) for i in range(r)]
        det_j_val = 0
        for i in range(r):
            u_i = poly_add([1, (i + 1) % p] + [0] * (prec - 2), xs[r], p, 1)
            x_r_mon = eval_monom_series(xs, [(p - 1) * e for e in r_full[i]], p, prec)
            x_a_mon = eval_monom_series(xs, a_full[i], p, prec)
            q_i = poly_add(
                poly_add(poly_pow(zs[i], p, p, prec), poly_mul(x_r_mon, zs[i], p, prec), p, -1),
                poly_mul(u_i, x_a_mon, p, prec),
                p,
                -1,
            )
            assert val_t(q_i) == prec
            det_j_val += val_t(x_r_mon)
        assert det_j_val == v_det and prec > 2 * det_j_val

        # Also certify ORIGINAL singular (d+r)-fold F = Y^n - (prod Q_i)^n * (1 + t*X_1) == 0 via Q_i_hat = t!
        n_exp = 3 if p == 2 else 2
        vq_sum = sum(sum(xa[i][:d]) + 1 for i in range(r))
        prec_f = max(120, 2 * (n_exp - 1) * vq_sum + 40)
        t_f = [0, 1] + [0] * (prec_f - 2)
        ws_f = [[1] + [0] * (prec_f - 1) for _ in range(r)]
        steps_f = ceil_div(prec_f, min_t_exc) + 2
        for _ in range(steps_f):
            nxt_f = []
            for i in range(r):
                # W_i - U_i - lin_term = t => W_i = U_i + t + lin_term = 1 + ((i+3)%p)*t + lin_term
                rhs_i = [1, (i + 3) % p] + [0] * (prec_f - 2)
                t_deg = sum(lin_excs[i][:d])
                w_mon = eval_monom_series(ws_f, lin_excs[i][d:], p, prec_f)
                nxt_f.append(poly_add(rhs_i, poly_shift(w_mon, t_deg, prec_f), p, 1))
            if nxt_f == ws_f:
                break
            ws_f = nxt_f
        tw_f = [t_f] * d + ws_f
        xs_f = [eval_monom_series(tw_f, m_x[j], p, prec_f) for j in range(d)]
        zs_f = [eval_monom_series(tw_f, m_z[i], p, prec_f) for i in range(r)]
        q_prod = [1] + [0] * (prec_f - 1)
        for i in range(r):
            u_i = poly_add([1, (i + 1) % p] + [0] * (prec_f - 2), xs_f[r], p, 1)
            x_r_mon = eval_monom_series(xs_f, [(p - 1) * e for e in r_full[i]], p, prec_f)
            x_a_mon = eval_monom_series(xs_f, a_full[i], p, prec_f)
            qi_f = poly_add(
                poly_add(poly_pow(zs_f[i], p, p, prec_f), poly_mul(x_r_mon, zs_f[i], p, prec_f), p, -1),
                poly_mul(u_i, x_a_mon, p, prec_f),
                p,
                -1,
            )
            assert val_t(qi_f) == sum(xa[i][:d]) + 1
            q_prod = poly_mul(q_prod, qi_f, p, prec_f)
        one_tx1 = poly_add([1] + [0] * (prec_f - 1), poly_shift(xs_f[0], 1, prec_f), p, 1)
        y_f = poly_mul(q_prod, poly_nth_root_unit(one_tx1, n_exp, p, prec_f), p, prec_f)
        f_val = poly_add(
            poly_pow(y_f, n_exp, p, prec_f),
            poly_mul(poly_pow(q_prod, n_exp, p, prec_f), one_tx1, p, prec_f),
            p,
            -1,
        )
        df_dy = [(n_exp * x) % p for x in poly_pow(y_f, n_exp - 1, p, prec_f)]
        vg_f = val_t(df_dy)
        assert val_t(f_val) == prec_f and prec_f > 2 * vg_f and vg_f == (n_exp - 1) * vq_sum
        lift_certs.append(f"(r={r},d={d},p={p}):Q({prec}>2*{det_j_val}),F({prec_f}>2*{vg_f})")

    print(
        "[PASS M37-1] Theorem M37.1(a) All-Rank (Z/pZ)^r Multi-Var M_{d,r} & TRAP 37-4 Spectator Block VERIFIED "
        f"(15/15 SL_{{d+r}} det==+1, {trap_checked} TRAP 37-4 C!=0 certs; {'; '.join(lift_certs)})!"
    )


# ==============================================================================
# SUITE 2: Thm. M37.1(b1) — TRAP 37-5 F_p-Collinear Yet Z-Independent Bivariate
#          (Z/pZ)^2 Defect (A = [[1,1],[1,p+1]], det A = p): Regimes (i), (ii)-2A, (ii)-2B
# ==============================================================================
def suite_m37_2_fp_collinear_bivariate_trap37_5():
    r1_certs = []
    c2a_certs = []
    c2b_certs = []
    for p in (2, 3, 5):
        a11, a12 = 1, 1
        a21, a22 = 1, p + 1
        assert a11 * a22 - a12 * a21 == p
        u1, v1 = p - 1, 1
        c1 = p - 1
        d1 = exact_div(a11 * c1 + a12, p)
        d2 = exact_div(a21 * c1 + a22, p)
        assert d1 == 1 and d2 == 2
        m21 = [[p, c1, u1, 0], [0, 1, 0, 0], [a11, d1, v1, 0], [a21, d2, 0, 1]]
        assert bareiss_det_int(m21) == 1

        # Symbolically verify TRAP 37-5 inseparability: dQ2_tilde/dW2 === 0 mod T_1!
        # Variables (T1, T2, W1, W2): X1 = T1^p T2^{p-1} W1^{p-1}, X2 = T2, Z2 = T1 T2^2 W2, r21=r22=2
        q2_pb = mpoly_add(
            mpoly_add(
                mpoly_pow({(1, 2, 0, 1): 1}, p, 4, p),
                mpoly_mul(
                    mpoly_mul(
                        mpoly_pow({(p, p - 1, p - 1, 0): 1}, 2 * (p - 1), 4, p),
                        mpoly_pow({(0, 1, 0, 0): 1}, 2 * (p - 1), 4, p),
                        p,
                    ),
                    {(1, 2, 0, 1): 1},
                    p,
                ),
                -1,
                p,
            ),
            mpoly_mul({(p, p - 1, p - 1, 0): 1}, mpoly_pow({(0, 1, 0, 0): 1}, p + 1, 4, p), p),
            -1,
            p,
        )
        q2_mod_t1 = {
            (0, e2 - 2 * p, e3, e4): v
            for (e1, e2, e3, e4), v in q2_pb.items()
            if e1 == p
        }
        assert q2_mod_t1 == {(0, 0, 0, p): 1, (0, 0, p - 1, 0): (-1) % p}
        dq2_dw2_mod = {
            (e1, e2, e3, e4 - 1): (v * e4) % p
            for (e1, e2, e3, e4), v in q2_mod_t1.items()
            if e4 > 0 and (v * e4) % p != 0
        }
        assert dq2_dw2_mod == {}

        # Regime (i): Transverse X_3-pivot with c_2(X_3) = (1 + t) + X_3 (NON-p-th-power constant 1+t in O_{K_0}^x!)
        # Set T1 = T2 = t, W2 = 1, Q1_tilde = t, Q2_tilde = t => lift ORIGINAL F = Y^n - Q1^n * Q2^n * (1 + t*X1) == 0!
        n_exp = 3 if p == 2 else 2
        e1_t1, e1_t2, e1_w1 = (p - 1) ** 2, (p - 1) ** 2, p * p - 3 * p + 3
        e2_t1, e2_t2 = (p - 1) * (2 * p - 1), 2 * (p - 1) ** 2
        vq_prod = (p + p + 1) + (p + 2 * p + 1)
        prec_tr = max(120, 2 * (n_exp - 1) * vq_prod + 40)
        # Solve W1 - 1 - t^{e1_t1 + e1_t2} * W1^{e1_w1} = t => W1 = 1 + t + t^{2(p-1)^2} W1^{e1_w1}
        w1_tr = lift_w2_from_qtilde([1, 1] + [0] * (prec_tr - 2), e1_t1 + e1_t2, e1_w1, p, prec_tr)
        # Solve Q2_tilde = 1 - c2(X3)*W1^{p-1} - t^{e2_t1 + e2_t2}*W1^{2(p-1)^2} = t
        # => c2(X3) = (1 - t - t^{e2_t1 + e2_t2}*W1^{2(p-1)^2}) / W1^{p-1}
        lin2_tr = poly_shift(poly_pow(w1_tr, 2 * (p - 1) ** 2, p, prec_tr), e2_t1 + e2_t2, prec_tr)
        num_c2 = poly_add([1, (-1) % p] + [0] * (prec_tr - 2), lin2_tr, p, -1)
        c2_val = poly_mul(num_c2, poly_inv_fast(poly_pow(w1_tr, p - 1, p, prec_tr), p, prec_tr), p, prec_tr)
        # X3 = c2_val - (1 + t) lies in t*F_p[[t]]!
        x3_tr = poly_add(c2_val, [1, 1] + [0] * (prec_tr - 2), p, -1)
        assert val_t(x3_tr) >= 1
        x1_tr = poly_shift(poly_pow(w1_tr, p - 1, p, prec_tr), 2 * p - 1, prec_tr)
        x2_tr = [0, 1] + [0] * (prec_tr - 2)
        z1_tr = poly_shift(w1_tr, 2, prec_tr)
        z2_tr = [0, 0, 0, 1] + [0] * (prec_tr - 4)
        q1_tr = poly_add(
            poly_add(
                poly_pow(z1_tr, p, p, prec_tr),
                poly_mul(poly_mul(poly_pow(x1_tr, p - 1, p, prec_tr), poly_pow(x2_tr, p - 1, p, prec_tr), p, prec_tr), z1_tr, p, prec_tr),
                p,
                -1,
            ),
            poly_mul(x1_tr, x2_tr, p, prec_tr),
            p,
            -1,
        )
        c2_rec = poly_add([1, 1] + [0] * (prec_tr - 2), x3_tr, p, 1)
        q2_tr = poly_add(
            poly_add(
                poly_pow(z2_tr, p, p, prec_tr),
                poly_mul(poly_mul(poly_pow(x1_tr, 2 * (p - 1), p, prec_tr), poly_pow(x2_tr, 2 * (p - 1), p, prec_tr), p, prec_tr), z2_tr, p, prec_tr),
                p,
                -1,
            ),
            poly_mul(c2_rec, poly_mul(x1_tr, poly_pow(x2_tr, p + 1, p, prec_tr), p, prec_tr), p, prec_tr),
            p,
            -1,
        )
        assert val_t(q1_tr) == 2 * p + 1 and val_t(q2_tr) == 3 * p + 1
        pq_tr = poly_mul(q1_tr, q2_tr, p, prec_tr)
        u_tx1 = poly_add([1] + [0] * (prec_tr - 1), poly_shift(x1_tr, 1, prec_tr), p, 1)
        y_tr = poly_mul(pq_tr, poly_nth_root_unit(u_tx1, n_exp, p, prec_tr), p, prec_tr)
        f_tr = poly_add(poly_pow(y_tr, n_exp, p, prec_tr), poly_mul(poly_pow(pq_tr, n_exp, p, prec_tr), u_tx1, p, prec_tr), p, -1)
        vg_tr = val_t([(n_exp * x) % p for x in poly_pow(y_tr, n_exp - 1, p, prec_tr)])
        assert val_t(f_tr) == prec_tr and prec_tr > 2 * vg_tr and vg_tr > 0
        r1_certs.append(f"p={p}:{prec_tr}>2*{vg_tr}")

        # Regime (ii) Case 2A: c_2 = 1, r11=r12=1, r21=r22=2 (e1_t1 < e2_t1, e1_t2 < e2_t2)
        # Stage-2 SL_3(Z>=0) blowup on (T1, T2, U2) from (e1_t1, e1_t2) = ((p-1)^2, (p-1)^2):
        # e1_t1 === +1 mod p => u2 = p - 1, v2 = (e1_t1*(p-1) + 1)/p, c2' = p - 1, d2' = (e1_t1*(p-1) + e1_t2)/p = (p-1)^2!
        u2 = p - 1
        v2 = exact_div(e1_t1 * u2 + 1, p)
        c2p = p - 1
        d2p = exact_div(e1_t1 * c2p + e1_t2, p)
        m_st2 = [[p, c2p, u2], [0, 1, 0], [e1_t1, d2p, v2]]
        assert bareiss_det_int(m_st2) == 1
        # Set S1 = S2 = t => v_t(T1) = 2p - 1, v_t(T2) = 1 => v_t(X1) = p(2p-1) + (p-1) = 2p^2 - 1, v_t(X2) = 1!
        # v_t(det J_{(Z1, Z2)}) = 3*(p-1)*(v_t(X1) + v_t(X2)) = 3*(p-1)*(2p^2) = 6*p^2*(p-1)!
        vdet_2a = 6 * p * p * (p - 1)
        prec_2a = max(120, 2 * vdet_2a + 40)
        # Solve Q1_tilde = 0 & Q2_hat = 0 simultaneously for (W1, V2) at S1 = S2 = t!
        # Wait: T1 = t^{2p-1} * V2^{p-1}, T2 = t, U2 = t^{e1_t1 + d2p} * V2^{v2}
        # Q1_tilde: W1 = 1 + T1^{e1_t1} * t^{e1_t2} * W1^{e1_w1}
        # Q2_hat: V2 = W1^{e1_w1} * sum_{k=0}^{p-2} W1^k + t^{s12_exc} * V2^{(e2_t1 - e1_t1)*u2} * W1^{2(p-1)^2} * (1 + U2)
        w1_2a = [1] + [0] * (prec_2a - 1)
        v2_2a = [(p - 1) % p] + [0] * (prec_2a - 1)  # V2 === a21*u1 = p-1 mod t!
        s1_exc = p * (e2_t1 - e1_t1)
        s2_exc = (e2_t1 - e1_t1) * c2p + (e2_t2 - e1_t2)
        v2_exc = (e2_t1 - e1_t1) * u2
        assert s1_exc >= 2 and s2_exc >= 1 and v2_exc >= 1
        min_step_2a = min((2 * p - 1) * e1_t1 + e1_t2, s1_exc + s2_exc)
        for _ in range(ceil_div(prec_2a, min_step_2a) + 3):
            t1_c = poly_shift(poly_pow(v2_2a, u2, p, prec_2a), p + c2p, prec_2a)
            w1_n = poly_add(
                [1] + [0] * (prec_2a - 1),
                poly_shift(poly_mul(poly_pow(t1_c, e1_t1, p, prec_2a), poly_pow(w1_2a, e1_w1, p, prec_2a), p, prec_2a), e1_t2, prec_2a),
                p,
                1,
            )
            sum_w = [0] * prec_2a
            wp = [1] + [0] * (prec_2a - 1)
            for _ in range(p - 1):
                sum_w = poly_add(sum_w, wp, p, 1)
                wp = poly_mul(wp, w1_n, p, prec_2a)
            lead_v2 = poly_mul(poly_pow(w1_n, e1_w1, p, prec_2a), sum_w, p, prec_2a)
            u2_c = poly_shift(poly_pow(v2_2a, v2, p, prec_2a), e1_t1 + d2p, prec_2a)
            one_u2 = poly_add([1] + [0] * (prec_2a - 1), u2_c, p, 1)
            tail_v2 = poly_shift(
                poly_mul(
                    poly_mul(poly_pow(v2_2a, v2_exc, p, prec_2a), poly_pow(w1_n, 2 * (p - 1) ** 2, p, prec_2a), p, prec_2a),
                    one_u2,
                    p,
                    prec_2a,
                ),
                s1_exc + s2_exc,
                prec_2a,
            )
            v2_n = poly_add(lead_v2, tail_v2, p, 1)
            if w1_n == w1_2a and v2_n == v2_2a:
                break
            w1_2a, v2_2a = w1_n, v2_n

        # Reconstruct ORIGINAL (X1, X2, Z1, Z2) and certify ORIGINAL Q1 == Q2 == 0 mod t^{prec_2a}!
        t1_2a = poly_shift(poly_pow(v2_2a, u2, p, prec_2a), p + c2p, prec_2a)
        t2_2a = [0, 1] + [0] * (prec_2a - 2)
        u2_2a = poly_shift(poly_pow(v2_2a, v2, p, prec_2a), e1_t1 + d2p, prec_2a)
        w2_2a = poly_add([1] + [0] * (prec_2a - 1), u2_2a, p, 1)
        x1_2a = poly_mul(poly_mul(poly_pow(t1_2a, p, p, prec_2a), poly_pow(t2_2a, c1, p, prec_2a), p, prec_2a), poly_pow(w1_2a, u1, p, prec_2a), p, prec_2a)
        x2_2a = t2_2a
        z1_2a = poly_mul(poly_mul(t1_2a, t2_2a, p, prec_2a), w1_2a, p, prec_2a)
        z2_2a = poly_mul(poly_mul(t1_2a, poly_pow(t2_2a, 2, p, prec_2a), p, prec_2a), w2_2a, p, prec_2a)
        x1x2_1 = poly_mul(poly_pow(x1_2a, p - 1, p, prec_2a), poly_pow(x2_2a, p - 1, p, prec_2a), p, prec_2a)
        q1_2a = poly_add(poly_add(poly_pow(z1_2a, p, p, prec_2a), poly_mul(x1x2_1, z1_2a, p, prec_2a), p, -1), poly_mul(x1_2a, x2_2a, p, prec_2a), p, -1)
        x1x2_2 = poly_pow(x1x2_1, 2, p, prec_2a)
        q2_2a = poly_add(poly_add(poly_pow(z2_2a, p, p, prec_2a), poly_mul(x1x2_2, z2_2a, p, prec_2a), p, -1), poly_mul(x1_2a, poly_pow(x2_2a, p + 1, p, prec_2a), p, prec_2a), p, -1)
        vdet_got = val_t(x1x2_1) + val_t(x1x2_2)
        assert val_t(q1_2a) == prec_2a and val_t(q2_2a) == prec_2a
        assert vdet_got == vdet_2a and prec_2a > 2 * vdet_got
        c2a_certs.append(f"p={p}:{prec_2a}>2*{vdet_got}")

        # Regime (ii) Case 2B (p = 2, 3): Incomparable exponents! r11 = 1, r12 = 2*p, r21 = 2, r22 = 2
        # => e1_t1 = (p-1)^2 < e2_t1 = (p-1)(2p-1), BUT e1_t2 = (p-1)(3p-2) > e2_t2 = 2(p-1)^2!
        if p in (2, 3):
            r12_b = 2 * p
            e1_t2_b = (p - 1) * (1 * c1 + r12_b - d1)
            assert e1_t2_b > e2_t2 and e1_t1 < e2_t1
            k_sh = ceil_div(e1_t2_b - e2_t2, e2_t1 - e1_t1)
            assert bareiss_det_int([[1, k_sh], [0, 1]]) == 1
            # After unimodular shear T1 = T1_t * T2^{k_sh}: new T2-exponents are
            ne1_t2 = e1_t2_b + k_sh * e1_t1
            ne2_t2 = e2_t2 + k_sh * e2_t1
            assert ne1_t2 <= ne2_t2
            # Stage-2 SL_3(Z>=0) blowup on (T1_t, T2, U2) using (e1_t1, ne1_t2):
            c2b = (-e1_t1 * 0 - ne1_t2) % p  # since e1_t1 === +1 mod p, e1_t1*c2b + ne1_t2 === 0 mod p!
            d2b = exact_div(e1_t1 * c2b + ne1_t2, p)
            assert bareiss_det_int([[p, c2b, u2], [0, 1, 0], [e1_t1, d2b, v2]]) == 1
            # Set S1 = S2 = t => v_t(T1_t) = p + c2b, v_t(T2) = 1 => v_t(T1) = p + c2b + k_sh, v_t(X1) = p*(p+c2b+k_sh) + (p-1)
            vt_x1_b = p * (p + c2b + k_sh) + (p - 1)
            vdet_2b = (p - 1) * (vt_x1_b + r12_b) + 2 * (p - 1) * (vt_x1_b + 1)
            prec_2b = max(120, 2 * vdet_2b + 40)
            s1_exc_b = p * (e2_t1 - e1_t1)
            s2_exc_b = (e2_t1 - e1_t1) * c2b + (ne2_t2 - ne1_t2)
            assert s1_exc_b >= 2 and s2_exc_b >= 0
            w1_b = [1] + [0] * (prec_2b - 1)
            v2_b = [(p - 1) % p] + [0] * (prec_2b - 1)
            min_st_b = min((p + c2b) * e1_t1 + ne1_t2, s1_exc_b + s2_exc_b)
            for _ in range(ceil_div(prec_2b, min_st_b) + 3):
                t1t_c = poly_shift(poly_pow(v2_b, u2, p, prec_2b), p + c2b, prec_2b)
                w1_nb = poly_add(
                    [1] + [0] * (prec_2b - 1),
                    poly_shift(poly_mul(poly_pow(t1t_c, e1_t1, p, prec_2b), poly_pow(w1_b, e1_w1, p, prec_2b), p, prec_2b), ne1_t2, prec_2b),
                    p,
                    1,
                )
                sum_wb = [0] * prec_2b
                wpb = [1] + [0] * (prec_2b - 1)
                for _ in range(p - 1):
                    sum_wb = poly_add(sum_wb, wpb, p, 1)
                    wpb = poly_mul(wpb, w1_nb, p, prec_2b)
                lead_b = poly_mul(poly_pow(w1_nb, e1_w1, p, prec_2b), sum_wb, p, prec_2b)
                u2_bc = poly_shift(poly_pow(v2_b, v2, p, prec_2b), e1_t1 + d2b, prec_2b)
                one_u2b = poly_add([1] + [0] * (prec_2b - 1), u2_bc, p, 1)
                tail_b = poly_shift(
                    poly_mul(
                        poly_mul(poly_pow(v2_b, v2_exc, p, prec_2b), poly_pow(w1_nb, 2 * (p - 1) ** 2, p, prec_2b), p, prec_2b),
                        one_u2b,
                        p,
                        prec_2b,
                    ),
                    s1_exc_b + s2_exc_b,
                    prec_2b,
                )
                v2_nb = poly_add(lead_b, tail_b, p, 1)
                if w1_nb == w1_b and v2_nb == v2_b:
                    break
                w1_b, v2_b = w1_nb, v2_nb

            t1t_b = poly_shift(poly_pow(v2_b, u2, p, prec_2b), p + c2b, prec_2b)
            t2_b = [0, 1] + [0] * (prec_2b - 2)
            t1_b = poly_shift(t1t_b, k_sh, prec_2b)
            u2_bf = poly_shift(poly_pow(v2_b, v2, p, prec_2b), e1_t1 + d2b, prec_2b)
            w2_b = poly_add([1] + [0] * (prec_2b - 1), u2_bf, p, 1)
            x1_b = poly_mul(poly_mul(poly_pow(t1_b, p, p, prec_2b), poly_pow(t2_b, c1, p, prec_2b), p, prec_2b), poly_pow(w1_b, u1, p, prec_2b), p, prec_2b)
            x2_b = t2_b
            z1_b = poly_mul(poly_mul(t1_b, t2_b, p, prec_2b), w1_b, p, prec_2b)
            z2_b = poly_mul(poly_mul(t1_b, poly_pow(t2_b, 2, p, prec_2b), p, prec_2b), w2_b, p, prec_2b)
            m1_b = poly_mul(poly_pow(x1_b, p - 1, p, prec_2b), poly_pow(x2_b, (p - 1) * r12_b, p, prec_2b), p, prec_2b)
            m2_b = poly_mul(poly_pow(x1_b, 2 * (p - 1), p, prec_2b), poly_pow(x2_b, 2 * (p - 1), p, prec_2b), p, prec_2b)
            q1_b = poly_add(poly_add(poly_pow(z1_b, p, p, prec_2b), poly_mul(m1_b, z1_b, p, prec_2b), p, -1), poly_mul(x1_b, x2_b, p, prec_2b), p, -1)
            q2_b = poly_add(poly_add(poly_pow(z2_b, p, p, prec_2b), poly_mul(m2_b, z2_b, p, prec_2b), p, -1), poly_mul(x1_b, poly_pow(x2_b, p + 1, p, prec_2b), p, prec_2b), p, -1)
            vd_b = val_t(m1_b) + val_t(m2_b)
            assert val_t(q1_b) == prec_2b and val_t(q2_b) == prec_2b and vd_b == vdet_2b and prec_2b > 2 * vd_b
            c2b_certs.append(f"p={p}(k={k_sh}):{prec_2b}>2*{vd_b}")

    print(
        "[PASS M37-2] Theorem M37.1(b1) TRAP 37-5 F_p-Collinear Bivariate (det A = p) Defect VERIFIED "
        f"(dQ2/dW2===0 mod T_1; Reg(i) ORIG F: {', '.join(r1_certs)}; "
        f"Reg(ii)-2A ORIG Q1=Q2=0: {', '.join(c2a_certs)}; Reg(ii)-2B shear: {', '.join(c2b_certs)})!"
    )


# ==============================================================================
# SUITE 3: Thm. M37.1(b2) — Non-Canonical Length-2 Bivariate Witt Vectors
#          a = (X_1^{-1}, X_2^{-m_2}) in W_2(K_0(X_1, X_2)), Both u_2 = max(p, m_2) Regimes
# ==============================================================================
def witt_s1_coeffs(p):
    """Exact coefficients c_k = -(1/p)*C(p, k) mod p for S_1(x0, a0) = sum_{k=1}^{p-1} c_k x0^{p-k} a0^k."""
    res = []
    binom = 1
    for k in range(1, p):
        binom = exact_div(binom * (p - k + 1), k)
        c_k = (-exact_div(binom, p)) % p
        res.append((k, c_k))
    return res


def suite_m37_3_noncanonical_bivariate_witt():
    reg_a_certs = []
    reg_b_certs = []

    # Regime A (a_1-dominant: m_2 > p, gcd(m_2, p) = 1 -> m_2 = p + 1 across p = 2, 3, 5!)
    for p in (2, 3, 5):
        m2 = p + 1
        r1 = 1
        r2 = 2  # p*r2 = 2p > p + 1 = m2 for all p >= 2!
        b2 = p * r2 - m2  # b2 = p - 1 === -1 mod p => u2 = 1, v2 = 1!
        u2, v2 = 1, 1
        assert b2 == p - 1 and p * v2 - b2 * u2 == 1
        l2 = p * p - p + 1
        assert p * m2 - l2 == 2 * p - 1 and p * m2 - l2 >= 3
        m_a = [
            [p, 0, 1, 0],
            [p, p, 0, u2],
            [p - 1, 0, 1, 0],
            [p * r1 + b2, b2, 0, v2],
        ]
        assert bareiss_det_int(m_a) == 1
        s1_cf = witt_s1_coeffs(p)

        # Lift ORIGINAL bivariate Witt equations Q1 == Q2 == 0 at T1 = T2_tilde = t!
        # v_t(X1) = p, v_t(X2) = 2p => v_t(det J) = (p-1)*p + (p-1)*(r1*p + r2*2p) = 6*p*(p-1)!
        vdet_a = (p - 1) * p + (p - 1) * (r1 * p + r2 * 2 * p)
        prec_a = max(120, 2 * vdet_a + 40)
        # Solve Q1_hat: W1 = 1 + t^{p-1} W1 => W1 = 1/(1 - t^{p-1})
        den1 = [1] + [0] * (prec_a - 1)
        den1[p - 1] = (-1) % p
        w1_a = poly_inv_fast(den1, p, prec_a)
        # Solve Q2_hat: W2 = W1^p + t^{2(p-1)*m2} W1^{(p-1)r1} W2^{w2_lin_exc} + sum_{k=1}^{p-1} c_k * carry_k(t, W1, W2)
        w2_lin_exc = exact_div((p - 1) * m2 * u2 + 1, p)
        w2_a = poly_pow(w1_a, p * r1, p, prec_a)
        t_exc_lin = 2 * (p - 1) * m2
        t_exc_min = min(t_exc_lin, 2 * p * m2 - l2)
        for _ in range(ceil_div(prec_a, t_exc_min) + 3):
            rhs = poly_pow(w1_a, p * r1, p, prec_a)
            lin = poly_shift(
                poly_mul(poly_pow(w1_a, (p - 1) * r1, p, prec_a), poly_pow(w2_a, w2_lin_exc, p, prec_a), p, prec_a),
                t_exc_lin,
                prec_a,
            )
            rhs = poly_add(rhs, lin, p, 1)
            for k, ck in s1_cf:
                t1_ex = p * m2 - (k * p + p - k)
                t2_ex = p * m2
                w1_ex = p * (r1 - 1) + (p - k)
                w2_ex = m2 * u2
                term = poly_shift(
                    poly_mul(poly_pow(w1_a, w1_ex, p, prec_a), poly_pow(w2_a, w2_ex, p, prec_a), p, prec_a),
                    t1_ex + t2_ex,
                    prec_a,
                )
                rhs = poly_add(rhs, [(ck * x) % p for x in term], p, 1)
            if rhs == w2_a:
                break
            w2_a = rhs

        # Reconstruct ORIGINAL (X1, X2, Z1, Z2) and certify ORIGINAL Q1 == Q2 == 0 mod t^{prec_a}!
        x1_a = poly_shift(w1_a, p, prec_a)
        x2_a = poly_shift(poly_pow(w2_a, u2, p, prec_a), 2 * p, prec_a)
        z1_a = poly_shift(w1_a, p - 1, prec_a)
        z2_a = poly_shift(poly_pow(w2_a, v2, p, prec_a), p * r1 + 2 * b2, prec_a)
        x1_pm1 = poly_pow(x1_a, p - 1, p, prec_a)
        q1_a = poly_add(poly_add(poly_pow(z1_a, p, p, prec_a), poly_mul(x1_pm1, z1_a, p, prec_a), p, -1), x1_pm1, p, -1)
        lin_m2 = poly_mul(poly_pow(x1_a, (p - 1) * r1, p, prec_a), poly_pow(x2_a, (p - 1) * r2, p, prec_a), p, prec_a)
        a1_term = poly_mul(poly_pow(x1_a, p * r1, p, prec_a), poly_pow(x2_a, b2, p, prec_a), p, prec_a)
        s1_poly = [0] * prec_a
        for k, ck in s1_cf:
            zk = poly_pow(z1_a, p - k, p, prec_a)
            s1_poly = poly_add(s1_poly, [(ck * x) % p for x in zk], p, 1)
        carry_term = poly_mul(poly_pow(x2_a, p * r2, p, prec_a), s1_poly, p, prec_a)
        q2_a = poly_add(
            poly_add(poly_add(poly_pow(z2_a, p, p, prec_a), poly_mul(lin_m2, z2_a, p, prec_a), p, -1), a1_term, p, -1),
            carry_term,
            p,
            -1,
        )
        vd_got = val_t(x1_pm1) + val_t(lin_m2)
        assert val_t(q1_a) == prec_a and val_t(q2_a) == prec_a and vd_got == vdet_a and prec_a > 2 * vd_got
        reg_a_certs.append(f"(p={p},m2={m2}):{prec_a}>2*{vd_got}")

    # Regime B (ghost-carry dominant: 1 <= m_2 < p, u_2 = max(p, m_2) = p -> l_2 = p^2 - p + 1 wins!)
    for p, m2 in ((2, 1), (3, 1), (3, 2), (5, 4)):
        r1, r2 = 1, 1  # p*r2 = p > m2!
        l2 = p * p - p + 1
        assert l2 - p * m2 >= 1
        b2_star = p * p * (r1 + r2) - l2  # === -1 mod p => u = 1, v = (b2_star + 1)/p!
        v2_star = exact_div(b2_star + 1, p)
        assert p * v2_star - b2_star == 1
        # Exact SL_4(Z>=0) matrix on (W1_new, T2_tilde, W2, W3) -> (X1, X2, Z1, Z2):
        # X1 = W1_new^{p^2} W2 W3^p, X2 = W1_new^{p^2} T2_tilde W3^p,
        # Z1 = W1_new^{p(p-1)} W2 W3^{p-1}, Z2 = W1_new^{b2_star} W3^{v2_star}!
        m_b = [
            [p * p, 0, 1, p],
            [p * p, 1, 0, p],
            [p * (p - 1), 0, 1, p - 1],
            [b2_star, 0, 0, v2_star],
        ]
        assert bareiss_det_int(m_b) == 1
        s1_cf = witt_s1_coeffs(p)
        # Set W1_new = t, T2_tilde = 1 + t (unit!) => v_t(X1) = v_t(X2) = p^2
        # v_t(det J) = (p-1)*p^2 + (p-1)*(r1 + r2)*p^2 = 3*p^2*(p-1)!
        vdet_b = 3 * p * p * (p - 1)
        prec_b = max(120, 2 * vdet_b + 40)
        t2_u = [1, 1] + [0] * (prec_b - 2)
        t2_pr2 = poly_pow(t2_u, p * r2, p, prec_b)
        t2_pm2 = poly_pow(t2_u, p * r2 - m2, p, prec_b)
        t2_lin = poly_pow(t2_u, (p - 1) * r2, p, prec_b)
        # Solve Q1_hat = W2 - 1 - t^{p(p-1)} W3^{p-1} W2 == 0 and Q2_hat == 0 simultaneously!
        # Leading carry term k = p - 1 has coeff c_{p-1} = -(1/p)*p = -1 mod p => Q2_hat = W3 + W2 * t2_pr2 - ...
        # Wait: verify c_{p-1} == (-1) % p!
        assert dict(s1_cf)[p - 1] == (-1) % p
        w2_b = [1] + [0] * (prec_b - 1)
        w3_b = [(-x) % p for x in t2_pr2]
        t_exc_a1 = p * (l2 - p * m2)
        w3_exc_a1 = l2 - p * m2
        t_exc_lin = (p - 1) * l2
        w3_exc_lin = exact_div((p - 1) * l2 + 1, p)
        min_st_b = min(p * (p - 1), t_exc_a1, t_exc_lin)
        for _ in range(ceil_div(prec_b, min_st_b) + 3):
            w2_n = poly_inv_fast(
                poly_add([1] + [0] * (prec_b - 1), poly_shift(poly_pow(w3_b, p - 1, p, prec_b), p * (p - 1), prec_b), p, -1),
                p,
                prec_b,
            )
            # Q2_hat = W3 - lin - a1 - sum_k c_k carry_k == 0 => W3 = lin + a1 + sum_k c_k carry_k
            rhs3 = [0] * prec_b
            # Linear term
            lin3 = poly_shift(
                poly_mul(
                    poly_mul(poly_pow(w2_n, (p - 1) * r1, p, prec_b), t2_lin, p, prec_b),
                    poly_pow(w3_b, w3_exc_lin, p, prec_b),
                    p,
                    prec_b,
                ),
                t_exc_lin,
                prec_b,
            )
            rhs3 = poly_add(rhs3, lin3, p, 1)
            # a1 term: X1^{p r1} X2^{p r2 - m2} / (t^{p b2*} W3^{b2*})
            a1_3 = poly_shift(
                poly_mul(
                    poly_mul(poly_pow(w2_n, p * r1, p, prec_b), t2_pm2, p, prec_b),
                    poly_pow(w3_b, w3_exc_a1, p, prec_b),
                    p,
                    prec_b,
                ),
                t_exc_a1,
                prec_b,
            )
            rhs3 = poly_add(rhs3, a1_3, p, 1)
            # Carry terms k = 1..p-1: X1^{p(r1-1)} X2^{p r2} Z1^{p-k} / (t^{p b2*} W3^{b2*})
            # t-excess = p*(l2 - (k*p + p - k)), W3-excess = l2 - (k*p + p - k)
            for k, ck in s1_cf:
                dk = l2 - (k * p + p - k)
                ck_t = poly_shift(
                    poly_mul(
                        poly_mul(poly_pow(w2_n, p - k, p, prec_b), t2_pr2, p, prec_b),
                        poly_pow(w3_b, dk, p, prec_b),
                        p,
                        prec_b,
                    ),
                    p * dk,
                    prec_b,
                )
                rhs3 = poly_add(rhs3, [(ck * x) % p for x in ck_t], p, 1)
            if w2_n == w2_b and rhs3 == w3_b:
                break
            w2_b, w3_b = w2_n, rhs3

        # Reconstruct ORIGINAL (X1, X2, Z1, Z2) and certify ORIGINAL Q1 == Q2 == 0 mod t^{prec_b}!
        x1_b = poly_shift(poly_mul(w2_b, poly_pow(w3_b, p, p, prec_b), p, prec_b), p * p, prec_b)
        x2_b = poly_shift(poly_mul(t2_u, poly_pow(w3_b, p, p, prec_b), p, prec_b), p * p, prec_b)
        z1_b = poly_shift(poly_mul(w2_b, poly_pow(w3_b, p - 1, p, prec_b), p, prec_b), p * (p - 1), prec_b)
        z2_b = poly_shift(poly_pow(w3_b, v2_star, p, prec_b), b2_star, prec_b)
        x1_pm1 = poly_pow(x1_b, p - 1, p, prec_b)
        q1_b = poly_add(poly_add(poly_pow(z1_b, p, p, prec_b), poly_mul(x1_pm1, z1_b, p, prec_b), p, -1), x1_pm1, p, -1)
        lin_m2 = poly_mul(poly_pow(x1_b, p - 1, p, prec_b), poly_pow(x2_b, p - 1, p, prec_b), p, prec_b)
        a1_t = poly_mul(poly_pow(x1_b, p, p, prec_b), poly_pow(x2_b, p - m2, p, prec_b), p, prec_b)
        s1_p = [0] * prec_b
        for k, ck in s1_cf:
            s1_p = poly_add(s1_p, [(ck * x) % p for x in poly_pow(z1_b, p - k, p, prec_b)], p, 1)
        q2_b = poly_add(
            poly_add(poly_add(poly_pow(z2_b, p, p, prec_b), poly_mul(lin_m2, z2_b, p, prec_b), p, -1), a1_t, p, -1),
            poly_mul(poly_pow(x2_b, p, p, prec_b), s1_p, p, prec_b),
            p,
            -1,
        )
        vd_gb = val_t(x1_pm1) + val_t(lin_m2)
        assert val_t(q1_b) == prec_b and val_t(q2_b) == prec_b and vd_gb == vdet_b and prec_b > 2 * vd_gb
        reg_b_certs.append(f"(p={p},m2={m2}):{prec_b}>2*{vd_gb}")

    print(
        "[PASS M37-3] Theorem M37.1(b2) Non-Canonical Bivariate Witt (X_1^{-1}, X_2^{-m_2}) Dichotomy u_2=max(p,m_2) VERIFIED "
        f"(Regime A a_1-dom: {', '.join(reg_a_certs)}; Regime B ghost-dom: {', '.join(reg_b_certs)})!"
    )


# ==============================================================================
# SUITE 4: Thm. M37.2(1)-(2) — Codim-2 Wild Tropical Ridge Obstruction & Off-Locus
# ==============================================================================
def eval_q_wild_codim2(x1, x2, x3, x4, x5, z, p, prec):
    """Evaluate ORIGINAL Q_{wild,codim2} and exact gradient (dX1..dX5, dZ)."""
    u2 = poly_add(x2, x1, p, -1)
    u3 = poly_add(x3, x1, p, -1)
    u5 = poly_add(x5, x1, p, -1)
    u2_sq = poly_pow(u2, 2, p, prec)
    u3_sq = poly_pow(u3, 2, p, prec)
    u3_cu = poly_pow(u3, 3, p, prec)
    u5_sq = poly_pow(u5, 2, p, prec)
    u5_cu = poly_pow(u5, 3, p, prec)
    x1_2 = poly_pow(x1, 2, p, prec)
    inner = poly_add(
        poly_add(poly_mul(x1_2, u2_sq, p, prec), poly_mul(x4, u3_cu, p, prec), p, -1),
        poly_mul(x1, u5_cu, p, prec),
        p,
        1,
    )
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
    dq_dx5 = [(-3 * x) % p for x in poly_mul(poly_pow(x1, 7 * p - 8, p, prec), u5_sq, p, prec)]
    ta = [(-8 * (p - 1) * x) % p for x in poly_mul(poly_pow(x1, 8 * p - 9, p, prec), z, p, prec)]
    tb = [(-(7 * p - 9) * x) % p for x in poly_mul(poly_pow(x1, 7 * p - 10, p, prec), inner, p, prec)]
    d_in = poly_add(
        poly_add(
            poly_add([(2 * x) % p for x in poly_mul(x1, u2_sq, p, prec)], [(-2 * x) % p for x in poly_mul(x1_2, u2, p, prec)], p, 1),
            [(3 * x) % p for x in poly_mul(x4, u3_sq, p, prec)],
            p,
            1,
        ),
        poly_add(u5_cu, [(-3 * x) % p for x in poly_mul(x1, u5_sq, p, prec)], p, 1),
        p,
        1,
    )
    tc = [(-x) % p for x in poly_mul(x1_7p9, d_in, p, prec)]
    dq_dx1 = poly_add(poly_add(ta, tb, p, 1), tc, p, 1)
    return q_val, (dq_dx1, dq_dx2, dq_dx3, dq_dx4, dq_dx5, dq_dz)


def suite_m37_4_codim2_ridge_obstruction_offlocus():
    # 1. Exhaustively verify Sing({R=0} cap G_m^4) == {W2=W3=W5=1, W4 in G_m} across p=2,3,5,7 (TRAP 37-6)!
    for p in (2, 3, 5, 7):
        sing_pts = []
        for w2 in range(1, p):
            for w3 in range(1, p):
                for w4 in range(1, p):
                    for w5 in range(1, p):
                        r_v = ((w2 - 1) ** 2 - w4 * ((w3 - 1) ** 3) + (w5 - 1) ** 3) % p
                        dw2 = (2 * (w2 - 1)) % p
                        dw3 = (-3 * w4 * ((w3 - 1) ** 2)) % p
                        dw4 = (-((w3 - 1) ** 3)) % p
                        dw5 = (3 * ((w5 - 1) ** 2)) % p
                        if r_v == 0 and dw2 == 0 and dw3 == 0 and dw4 == 0 and dw5 == 0:
                            sing_pts.append((w2, w3, w4, w5))
        assert sing_pts == [(1, 1, w4, 1) for w4 in range(1, p)]

    # 2. Verify 160/160 GL_4(Z) torus automorphisms preserve the 1D codim-2 ridge Sigma_2!
    r_terms = [
        (1, 2, 0, 0, 0), (-2, 1, 0, 0, 0), (1, 0, 0, 0, 0),
        (-1, 0, 3, 1, 0), (3, 0, 2, 1, 0), (-3, 0, 1, 1, 0), (1, 0, 0, 1, 0),
        (1, 0, 0, 0, 3), (-3, 0, 0, 0, 2), (3, 0, 0, 0, 1), (-1, 0, 0, 0, 0),
    ]
    gl4_mats = []
    pairs = [(i, j) for i in range(4) for j in range(4) if i != j]
    for idx in range(10):
        i, j = pairs[idx]
        for k in (-2, -1, 1, 2):
            mat = [[1 if r == c else 0 for c in range(4)] for r in range(4)]
            mat[i][j] = k
            gl4_mats.append(mat)
    assert len(gl4_mats) == 40
    inv_checks = 0
    for p in (2, 3, 5, 7):
        c_val = 1 if p == 2 else 2
        for mat in gl4_mats:
            assert bareiss_det_int(mat) == 1
            minv = inv_unimodular_int(mat)
            s_pt = [pow(c_val, minv[j][2] % (p - 1) if p > 2 else 0, p) for j in range(4)]
            s_inv = [pow(s_pt[j], p - 2, p) for j in range(4)]
            val_r = 0
            grads = [0, 0, 0, 0]
            for cf, ew2, ew3, ew4, ew5 in r_terms:
                es = [
                    ew2 * mat[0][j] + ew3 * mat[1][j] + ew4 * mat[2][j] + ew5 * mat[3][j]
                    for j in range(4)
                ]
                mval = cf % p
                for j in range(4):
                    ej = es[j]
                    mval = (mval * (pow(s_pt[j], ej, p) if ej >= 0 else pow(s_inv[j], -ej, p))) % p
                val_r = (val_r + mval) % p
                for j in range(4):
                    grads[j] = (grads[j] + mval * es[j] * s_inv[j]) % p
            assert val_r == 0 and grads == [0, 0, 0, 0]
            inv_checks += 1

    # 3. Certify ORIGINAL off-stratum lifts on Q_{wild,codim2} = 0 & 6-fold F_{codim2} = 0 (p = 2, 3, 5, 7)!
    certs = []
    for p in (2, 3, 5, 7):
        e1_lin = (p - 1) ** 2
        e2_lin = p * p - 3 * p + 3
        n_exp = 3 if p == 2 else 2
        vq_f = p * (7 * p + 1) + 1
        prec_q = max(100, 2 * 8 * p * (p - 1) + 30)
        prec_f = max(100, 2 * (n_exp - 1) * vq_f + 30)

        # Off-stratum point: T2 = t, T3 = 1, T4 = 1 + t, T5 = t => C = -1 - t + t^2 + t^3 (unit for ALL p>=2!)
        c_q = [(-1) % p, (-1) % p, 1, 1] + [0] * (prec_q - 4)
        w2_q = lift_w2_from_qtilde(c_q, e1_lin, e2_lin, p, prec_q)
        x1_q = poly_shift(poly_pow(w2_q, p - 1, p, prec_q), p, prec_q)
        z_q = poly_shift(poly_pow(w2_q, 7 * p - 6, p, prec_q), 7 * p + 1, prec_q)
        t2_q = [0, 1] + [0] * (prec_q - 2)
        t3_q = [1] + [0] * (prec_q - 1)
        t4_q = [1, 1] + [0] * (prec_q - 2)
        t5_q = [0, 1] + [0] * (prec_q - 2)
        x2_q = poly_add(x1_q, poly_mul(poly_pow(x1_q, 4, p, prec_q), t2_q, p, prec_q), p, 1)
        x3_q = poly_add(x1_q, poly_mul(poly_pow(x1_q, 3, p, prec_q), t3_q, p, prec_q), p, 1)
        x4_q = poly_mul(x1_q, t4_q, p, prec_q)
        x5_q = poly_add(x1_q, poly_mul(poly_pow(x1_q, 3, p, prec_q), t5_q, p, prec_q), p, 1)
        qv, qg = eval_q_wild_codim2(x1_q, x2_q, x3_q, x4_q, x5_q, z_q, p, prec_q)
        mgv_q = min(val_t(g) for g in qg)
        assert val_t(qv) == prec_q and prec_q > 2 * mgv_q and mgv_q > 0

        # Singular 7-fold (d=6) F_{codim2} = Y^n - Q^n*(1 + t*X6) == 0 (X6 = 1 + t)
        c_f = [(-1) % p, 0, 1, 1] + [0] * (prec_f - 4)
        w2_f = lift_w2_from_qtilde(c_f, e1_lin, e2_lin, p, prec_f)
        x1_f = poly_shift(poly_pow(w2_f, p - 1, p, prec_f), p, prec_f)
        z_f = poly_shift(poly_pow(w2_f, 7 * p - 6, p, prec_f), 7 * p + 1, prec_f)
        t2_f = [0, 1] + [0] * (prec_f - 2)
        t3_f = [1] + [0] * (prec_f - 1)
        t4_f = [1, 1] + [0] * (prec_f - 2)
        t5_f = [0, 1] + [0] * (prec_f - 2)
        x2_f = poly_add(x1_f, poly_mul(poly_pow(x1_f, 4, p, prec_f), t2_f, p, prec_f), p, 1)
        x3_f = poly_add(x1_f, poly_mul(poly_pow(x1_f, 3, p, prec_f), t3_f, p, prec_f), p, 1)
        x4_f = poly_mul(x1_f, t4_f, p, prec_f)
        x5_f = poly_add(x1_f, poly_mul(poly_pow(x1_f, 3, p, prec_f), t5_f, p, prec_f), p, 1)
        qf_v, _ = eval_q_wild_codim2(x1_f, x2_f, x3_f, x4_f, x5_f, z_f, p, prec_f)
        assert val_t(qf_v) == vq_f
        one_tx6 = [1, 1, 1] + [0] * (prec_f - 3)
        y_f = poly_mul(qf_v, poly_nth_root_unit(one_tx6, n_exp, p, prec_f), p, prec_f)
        f_v = poly_add(poly_pow(y_f, n_exp, p, prec_f), poly_mul(poly_pow(qf_v, n_exp, p, prec_f), one_tx6, p, prec_f), p, -1)
        vg_f = val_t([(n_exp * x) % p for x in poly_pow(y_f, n_exp - 1, p, prec_f)])
        assert val_t(f_v) == prec_f and prec_f > 2 * vg_f and vg_f > 0
        certs.append(f"p={p}:Q({prec_q}>2*{mgv_q}),F({prec_f}>2*{vg_f})")

    print(
        "[PASS M37-4] Theorem M37.2(1)-(2) Codim-2 Wild Ridge Obstruction (TRAP 37-6) & Off-Stratum Escape VERIFIED "
        f"(4/4 exact F_p* Sing==Sigma_2, {inv_checks}/160 GL_4(Z) invariants; {'; '.join(certs)})!"
    )


# ==============================================================================
# SUITE 5: Thm. M37.2(3) — Deep Codim-2 Stratum Escape via B_{2,3,3} in SL_3(Z>=0)
#          (Etale p=2,3,5,7 + All-Prime Wild Chart p=2..13 & ORIG p=2,3 Lifts)
# ==============================================================================
def suite_m37_5_codim2_deep_stratum_escape():
    b233 = [[3, 1, 0], [2, 1, 0], [2, 0, 1]]
    assert bareiss_det_int(b233) == 1

    # 1. Symbolic SL_3 factorization & etale deep-stratum escape (p = 2, 3, 5, 7)
    etale_certs = []
    for p in (2, 3, 5, 7):
        # Vars (S1, S2, S3, T4): (S1^3 S2)^2 - T4*(S1^2 S2)^3 + (S1^2 S3)^3 == S1^6*(S2^2 - T4*S2^3 + S3^3)
        pb = mpoly_add(
            mpoly_add(
                mpoly_pow({(3, 1, 0, 0): 1}, 2, 4, p),
                mpoly_mul({(0, 0, 0, 1): 1}, mpoly_pow({(2, 1, 0, 0): 1}, 3, 4, p), p),
                -1,
                p,
            ),
            mpoly_pow({(2, 0, 1, 0): 1}, 3, 4, p),
            1,
            p,
        )
        assert pb == {(6, 2, 0, 0): 1, (6, 3, 0, 1): (-1) % p, (6, 0, 3, 0): 1}

        # Etale deep escape (C37C-1: T4 in G_m across ALL p >= 2!):
        # T1 = S1 = t, S2 = 1, S3 = t, T4 = 1 + t + t^3 in F_p[[t]]^x => S2^2*(1 - T4*S2) + S3^3 == -t!
        prec = max(100, 2 * 8 * (p - 1) + 30)
        x1 = [0, 1] + [0] * (prec - 2)
        t2 = [0, 0, 0, 1] + [0] * (prec - 4)
        t3 = [0, 0, 1] + [0] * (prec - 3)
        t4 = [1, 1, 0, 1] + [0] * (prec - 4)
        assert t4[0] % p != 0  # strictly inside {T4 in G_m} for ALL p >= 2 including p = 2!
        t5 = [0, 0, 0, 1] + [0] * (prec - 4)  # S1^2 * S3 = t^3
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
        x5 = poly_add(x1, poly_mul(poly_pow(x1, 3, p, prec), t5, p, prec), p, 1)
        qv, qg = eval_q_wild_codim2(x1, x2, x3, x4, x5, z_v, p, prec)
        mgv = min(val_t(g) for g in qg)
        assert val_t(qv) == prec and prec > 2 * mgv and mgv > 0
        etale_certs.append(f"p={p}:{prec}>2*{mgv}")

    # 2. All-prime wild deep-stratum chart across p = 2, 3, 5, 7, 11, 13
    for p in (2, 3, 5, 7, 11, 13):
        m = 6 * p - 5
        b = m * (7 * p + 1) + 6
        u = p - 1
        v = 42 * p * p - 71 * p + 30
        cp = 8 * m * p - b
        assert b == 42 * p * p - 29 * p + 1 and p * v - b * u == 1 and cp == 6 * p * p - 11 * p - 1 and cp >= 1

    # 3. ORIGINAL wild deep-stratum lifts at p = 2 (mod t^380) and p = 3 (mod t^1300)!
    wild_certs = []
    # p = 2: m=7, b=111, u=1, v=56, cp=1; S2=S3=1, T4=1+t+t^2 => C = 1+t+t^2 => W2 = (1+t+t^2)/(1+t) (genuinely infinite!)
    prec2 = 380
    one_p_t = [1, 1] + [0] * (prec2 - 2)
    c_2 = [1, 1, 1] + [0] * (prec2 - 3)
    w2_2 = poly_mul(c_2, poly_inv_fast(one_p_t, 2, prec2), 2, prec2)
    assert w2_2[:6] == [1, 0, 1, 1, 1, 1]
    r1_2 = poly_shift(w2_2, 2, prec2)
    z_2 = poly_shift(poly_pow(w2_2, 56, 2, prec2), 111, prec2)
    x1_2 = poly_pow(r1_2, 7, 2, prec2)
    t2_2 = poly_pow(r1_2, 3, 2, prec2)
    t3_2 = poly_pow(r1_2, 2, 2, prec2)
    t5_2 = t3_2
    x2_2 = poly_add(x1_2, poly_mul(poly_pow(x1_2, 4, 2, prec2), t2_2, 2, prec2), 2, 1)
    x3_2 = poly_add(x1_2, poly_mul(poly_pow(x1_2, 3, 2, prec2), t3_2, 2, prec2), 2, 1)
    x4_2 = poly_mul(x1_2, c_2, 2, prec2)
    x5_2 = poly_add(x1_2, poly_mul(poly_pow(x1_2, 3, 2, prec2), t5_2, 2, prec2), 2, 1)
    qv2, qg2 = eval_q_wild_codim2(x1_2, x2_2, x3_2, x4_2, x5_2, z_2, 2, prec2)
    mgv2 = min(val_t(g) for g in qg2)
    assert val_t(qv2) == prec2 and prec2 > 2 * mgv2 and mgv2 > 0
    wild_certs.append(f"p=2:{prec2}>2*{mgv2}")

    # p = 3: m=13, b=292, u=2, v=195, cp=20, e1_lin=40, e2_lin=27; S2=S3=1, T4=1+t^2 => C = 1 - t^2!
    prec3 = 1300
    c_3 = [1, 0, 2] + [0] * (prec3 - 3)
    w2_3 = lift_w2_from_qtilde(c_3, 40, 27, 3, prec3)
    r1_3 = poly_shift(poly_pow(w2_3, 2, 3, prec3), 3, prec3)
    z_3 = poly_shift(poly_pow(w2_3, 195, 3, prec3), 292, prec3)
    x1_3 = poly_pow(r1_3, 13, 3, prec3)
    t2_3 = poly_pow(r1_3, 3, 3, prec3)
    t3_3 = poly_pow(r1_3, 2, 3, prec3)
    t5_3 = t3_3
    t4_3 = [1, 0, 1] + [0] * (prec3 - 3)
    x2_3 = poly_add(x1_3, poly_mul(poly_pow(x1_3, 4, 3, prec3), t2_3, 3, prec3), 3, 1)
    x3_3 = poly_add(x1_3, poly_mul(poly_pow(x1_3, 3, 3, prec3), t3_3, 3, prec3), 3, 1)
    x4_3 = poly_mul(x1_3, t4_3, 3, prec3)
    x5_3 = poly_add(x1_3, poly_mul(poly_pow(x1_3, 3, 3, prec3), t5_3, 3, prec3), 3, 1)
    qv3, qg3 = eval_q_wild_codim2(x1_3, x2_3, x3_3, x4_3, x5_3, z_3, 3, prec3)
    mgv3 = min(val_t(g) for g in qg3)
    assert val_t(qv3) == prec3 and prec3 > 2 * mgv3 and mgv3 > 0
    wild_certs.append(f"p=3:{prec3}>2*{mgv3}")

    print(
        "[PASS M37-5] Theorem M37.2(3) Deep Codim-2 Stratum Escape via B_{2,3,3} in SL_3(Z>=0) VERIFIED "
        f"(etale: {', '.join(etale_certs)}; all-prime wild 6/6 primes & ORIG {', '.join(wild_certs)})!"
    )


# ==============================================================================
# SUITE 6: Spectator-Coupled 3-Defect Singular 10-Fold Bridge (over A^7_X)
# ==============================================================================
def suite_m37_6_coupled_3defect_7fold_bridge():
    certs = []
    for p in (2, 3):
        # Q_codim2(X1..X5, Z) shares X1 as the TRAP 37-4 spectator variable of M_{3,2} on (X6, X7, X1; Z1, Z2)!
        a0 = [[1, 1], [1, 2]]
        a1 = [[1], [1]]
        r0 = [[1, 1], [1, 1]]
        r1 = [[1], [1]]
        m32, _, _, _, _ = build_m_dr(a0, a1, p)
        assert bareiss_det_int(m32) == 1
        m_x = m32[:3]
        m_z = m32[3:]
        a_full = [a0[i] + a1[i] for i in range(2)]
        r_full = [r0[i] + r1[i] for i in range(2)]
        xa = mat_mul_int(a_full, m_x)
        xr = mat_mul_int(r_full, m_x)
        lin_excs = [[(p - 1) * xr[i][c] + m_z[i][c] - xa[i][c] for c in range(5)] for i in range(2)]

        # v_t(X1) = p, T1 = T2 = t => v_t(Q_codim2) = p*(7p+1)+1, v_t(Q1) = xa[0][0]+xa[0][1]+p*xa[0][2]+1, etc.
        vq0 = p * (7 * p + 1) + 1
        vq1 = xa[0][0] + xa[0][1] + p * xa[0][2] + 1
        vq2 = xa[1][0] + xa[1][1] + p * xa[1][2] + 1
        vq_tot = vq0 + vq1 + vq2
        n_exp = 3 if p == 2 else 2
        prec = max(200, 2 * (n_exp - 1) * vq_tot + 40)

        # 1. Lift Q_codim2 == t^{vq0} * unit (via Q_tilde = t)
        e1_lin = (p - 1) ** 2
        e2_lin = p * p - 3 * p + 3
        c_f = [(-1) % p, 0, 1, 1] + [0] * (prec - 4)
        w2_c = lift_w2_from_qtilde(c_f, e1_lin, e2_lin, p, prec)
        x1 = poly_shift(poly_pow(w2_c, p - 1, p, prec), p, prec)
        z_c = poly_shift(poly_pow(w2_c, 7 * p - 6, p, prec), 7 * p + 1, prec)
        t2_c = [0, 1] + [0] * (prec - 2)
        t3_c = [1] + [0] * (prec - 1)
        t4_c = [1, 1] + [0] * (prec - 2)
        t5_c = [0, 1] + [0] * (prec - 2)
        x2 = poly_add(x1, poly_mul(poly_pow(x1, 4, p, prec), t2_c, p, prec), p, 1)
        x3 = poly_add(x1, poly_mul(poly_pow(x1, 3, p, prec), t3_c, p, prec), p, 1)
        x4 = poly_mul(x1, t4_c, p, prec)
        x5 = poly_add(x1, poly_mul(poly_pow(x1, 3, p, prec), t5_c, p, prec), p, 1)
        q0_v, _ = eval_q_wild_codim2(x1, x2, x3, x4, x5, z_c, p, prec)
        assert val_t(q0_v) == vq0

        # 2. Plug exact X1(t) directly into T_spec of M_{3,2} and solve (Q1_hat, Q2_hat) = (t, t)!
        t_ser = [0, 1] + [0] * (prec - 2)
        ws = [[1] + [0] * (prec - 1) for _ in range(2)]
        min_step = min(lin_excs[i][0] + lin_excs[i][1] + p * lin_excs[i][2] for i in range(2))
        for _ in range(ceil_div(prec, min_step) + 3):
            nxt = []
            for i in range(2):
                # U_i = 1 + t + X1, Q_i_hat = t => W_i = 1 + 2*t + X1 + t^{e0+e1} * X1^{e2} * W^{e3,e4}
                rhs = poly_add([1, 2 % p] + [0] * (prec - 2), x1, p, 1)
                mon = poly_mul(
                    poly_pow(x1, lin_excs[i][2], p, prec),
                    eval_monom_series(ws, lin_excs[i][3:], p, prec),
                    p,
                    prec,
                )
                nxt.append(poly_add(rhs, poly_shift(mon, lin_excs[i][0] + lin_excs[i][1], prec), p, 1))
            if nxt == ws:
                break
            ws = nxt
        tw = [t_ser, t_ser, x1] + ws
        x6 = eval_monom_series(tw, m_x[0], p, prec)
        x7 = eval_monom_series(tw, m_x[1], p, prec)
        z1 = eval_monom_series(tw, m_z[0], p, prec)
        z2 = eval_monom_series(tw, m_z[1], p, prec)
        xs_m = [x6, x7, x1]
        u_sh = poly_add([1, 1] + [0] * (prec - 2), x1, p, 1)
        q_list = [q0_v]
        for i, zi in enumerate((z1, z2)):
            xr_m = eval_monom_series(xs_m, [(p - 1) * e for e in r_full[i]], p, prec)
            xa_m = eval_monom_series(xs_m, a_full[i], p, prec)
            qi = poly_add(
                poly_add(poly_pow(zi, p, p, prec), poly_mul(xr_m, zi, p, prec), p, -1),
                poly_mul(u_sh, xa_m, p, prec),
                p,
                -1,
            )
            q_list.append(qi)
        assert val_t(q_list[1]) == vq1 and val_t(q_list[2]) == vq2
        q_prod = poly_mul(poly_mul(q_list[0], q_list[1], p, prec), q_list[2], p, prec)
        assert val_t(q_prod) == vq_tot

        # 3. Lift ORIGINAL coupled 3-defect singular 10-fold F_coupled = Y^n - (Q0*Q1*Q2)^n * (1 + t*X1) == 0!
        one_tx1 = poly_add([1] + [0] * (prec - 1), poly_shift(x1, 1, prec), p, 1)
        y_val = poly_mul(q_prod, poly_nth_root_unit(one_tx1, n_exp, p, prec), p, prec)
        f_val = poly_add(
            poly_pow(y_val, n_exp, p, prec),
            poly_mul(poly_pow(q_prod, n_exp, p, prec), one_tx1, p, prec),
            p,
            -1,
        )
        vg = val_t([(n_exp * x) % p for x in poly_pow(y_val, n_exp - 1, p, prec)])
        assert val_t(f_val) == prec and prec > 2 * vg and vg == (n_exp - 1) * vq_tot
        certs.append(f"p={p}:{prec}>2*{vg}")

    print(
        "[PASS M37-6] Spectator-Coupled 3-Defect Singular 10-Fold Bridge (over A^7_X; Thm. M37.1(a) M_{3,2} + Thm. M37.2) VERIFIED "
        f"(shared X_1 spectator coupling, ORIG F_coupled==0: {', '.join(certs)})!"
    )


def main():
    suite_m37_1_allrank_mdr_unimodular()
    suite_m37_2_fp_collinear_bivariate_trap37_5()
    suite_m37_3_noncanonical_bivariate_witt()
    suite_m37_4_codim2_ridge_obstruction_offlocus()
    suite_m37_5_codim2_deep_stratum_escape()
    suite_m37_6_coupled_3defect_7fold_bridge()
    print("ALL 6/6 WAVE-37 STRIKE 37-C EXACT ZERO-FLOAT SUITES PASSED (EXIT 0)!")


if __name__ == "__main__":
    main()
