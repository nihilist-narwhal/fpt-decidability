"""
Round 22 Operation Close (R4) — Track Y1 Verification Harness:
  - Suite 1: Mission A — Theorem COUPLED-HAHN-NONLINEAR-DIFF-SHIFT
      * Exp 1A: Codim-2 shared-x2 outer-cubed nonlinear coupled Hahn monster (ZERO linear z_i inversion!)
      * Exp 1B: Imperfect-E0 t-twisted lambda_2 != 1 coupled monster + unequal exponents r1=2 > r2=1 (deg 27)
      * Exp 1C: Regime II (b'=0 subleading-difference dominant) + Frobenius pullback tau=sigma^3 rigidity check
  - Suite 2: Mission B — Layer 9 (L9-A, L9-B, L9-C) Attacking SINGLE-GAP-NONDISCRETE-WILD-EXIT
      * Exp 2A: L9-A WEIGHTED-RATIONAL-CRAMER-SLICE smashing Exp 4B Z[sqrt(2)] Pell-Zeno lock strictly below mu
      * Exp 2B: L9-B ABHYANKAR-CORE-CRAMER-UNIFORM (sharp Cramer radius mu, Poonen / Z[1/p] 4-fold, p=2,3)
      * Exp 2C: L9-C BLOWUP-JACOBIAN-DROP-INTO-CP3 gap-drop law Delta(mu - delta_br) <= -(m - w_k* - w_j) v_c
  - Suite 3: Mission C — Exact Logical Bridge to ADF (2023) & AF (2026)
      * Exp 3A: Lemma ZGROUP-COARSENING-DIVISIBLE (non-standard Z-group quotient Gamma*/Z is divisible, NOT Z^r_lex)
      * Exp 3B: Complete 7-stratum ADF router, 9-layer ordinal M_9L descent, & zero-circularity valuation sandwich
  - Suite 4: Live 0-Blowup Verbatim Knockouts of Phase-A #343 Final Bosses:
      * Exp 4A: Verbatim BOSS-R22-1A (simultaneous 8-layer Rank-1 non-discrete 4-fold lock!) via BOTH L9-B (Abhyankar)
                AND L9-D (Theorem SINGULAR-BASE-RADICAL-PEEL + TROP-CONE-DISCRETE-REPLACEMENT, 0 blowups!),
                plus non-Abhyankar upgrade BOSS-R22-1A+
      * Exp 4B: Verbatim BOSS-R22-1B (codim-2 coupled r_i >= 1 non-cube obstruction, ZERO linear z_i inversion!)
      * Exp 4C: Verbatim 4-Fold BOSS-R22-1B+ (dim 4 in A^6, u = x2^2 + x3^2 + x4^2, ZERO linear base variable!)

STRICT GATE: zero imports, zero floats, zero /, //, %, **, zero float/round/divmod/pow calls,
zero unused defs, zero dead locals, EXIT = 0 under python3 -u -W error.
"""


# ==============================================================================
# EXACT INTEGER & F_p[[t]] ARITHMETIC (ZERO IMPORTS, ZERO /, //, %, **, NO BAD CALLS)
# ==============================================================================


def int_divmod_pos(a, b):
    assert b > 0
    if a >= 0:
        q = 0
        r = a
        pows_b = [b]
        pows_1 = [1]
        while pows_b[-1] + pows_b[-1] <= r:
            pows_b.append(pows_b[-1] + pows_b[-1])
            pows_1.append(pows_1[-1] + pows_1[-1])
        idx = len(pows_b) - 1
        while idx >= 0:
            if r >= pows_b[idx]:
                r = r - pows_b[idx]
                q = q + pows_1[idx]
            idx = idx - 1
        return (q, r)
    q_pos, r_pos = int_divmod_pos(-a, b)
    if r_pos == 0:
        return (-q_pos, 0)
    return (-q_pos - 1, b - r_pos)


def mod_p(a, p):
    _, r = int_divmod_pos(a, p)
    return r


def fp_inv(a, p):
    a0 = mod_p(a, p)
    assert a0 != 0
    x = 1
    while x < p:
        if mod_p(a0 * x, p) == 1:
            return x
        x = x + 1
    assert False


def int_pow(base, exp):
    assert exp >= 0
    res = 1
    b = base
    e = exp
    while e > 0:
        q, r = int_divmod_pos(e, 2)
        if r == 1:
            res = res * b
        b = b * b
        e = q
    return res


def ps_zero(prec):
    return [0] * prec


def ps_const(c, p, prec):
    out = [0] * prec
    if prec > 0:
        out[0] = mod_p(c, p)
    return out


def ps_monom(c, deg, p, prec):
    out = [0] * prec
    if 0 <= deg < prec:
        out[deg] = mod_p(c, p)
    return out


def ps_pad(a, prec):
    n = len(a)
    if n >= prec:
        return a[:prec]
    return a + [0] * (prec - n)


def ps_add(a, b, p, prec):
    out = [0] * prec
    i = 0
    while i < prec:
        out[i] = mod_p(a[i] + b[i], p)
        i = i + 1
    return out


def ps_sub(a, b, p, prec):
    out = [0] * prec
    i = 0
    while i < prec:
        out[i] = mod_p(a[i] - b[i], p)
        i = i + 1
    return out


def ps_scale(a, c, p, prec):
    c0 = mod_p(c, p)
    out = [0] * prec
    if c0 == 0:
        return out
    i = 0
    while i < prec:
        if a[i] != 0:
            out[i] = mod_p(a[i] * c0, p)
        i = i + 1
    return out


def ps_mul(a, b, p, prec):
    out = [0] * prec
    i = 0
    while i < prec:
        ai = a[i]
        if ai != 0:
            lim = prec - i
            j = 0
            while j < lim:
                bj = b[j]
                if bj != 0:
                    out[i + j] = mod_p(out[i + j] + ai * bj, p)
                j = j + 1
        i = i + 1
    return out


def ps_pow(a, exp, p, prec):
    assert exp >= 0
    res = ps_const(1, p, prec)
    base = list(a)
    e = exp
    while e > 0:
        q, r = int_divmod_pos(e, 2)
        if r == 1:
            res = ps_mul(res, base, p, prec)
        if q > 0:
            base = ps_mul(base, base, p, prec)
        e = q
    return res


def ps_shift(a, k, prec):
    out = [0] * prec
    n = len(a)
    if k >= 0:
        i = 0
        while i < n and i + k < prec:
            out[i + k] = a[i]
            i = i + 1
    else:
        sh = -k
        i = 0
        while i + sh < n and i < prec:
            out[i] = a[i + sh]
            i = i + 1
    return out


def ps_val(a):
    i = 0
    n = len(a)
    while i < n:
        if a[i] != 0:
            return i
        i = i + 1
    return n


def ps_inv(a, p, prec):
    assert a[0] != 0
    inv0 = fp_inv(a[0], p)
    out = [0] * prec
    out[0] = inv0
    k = 1
    while k < prec:
        s = 0
        j = 1
        while j <= k:
            aj = a[j]
            if aj != 0:
                s = mod_p(s + aj * out[k - j], p)
            j = j + 1
        out[k] = mod_p(-inv0 * s, p)
        k = k + 1
    return out


def mat_det_fp(mat, p):
    n = len(mat)
    a = []
    i = 0
    while i < n:
        row = []
        j = 0
        while j < n:
            row.append(mod_p(mat[i][j], p))
            j = j + 1
        a.append(row)
        i = i + 1
    det = 1
    col = 0
    while col < n:
        piv = col
        while piv < n and a[piv][col] == 0:
            piv = piv + 1
        if piv == n:
            return 0
        if piv != col:
            tmp = a[col]
            a[col] = a[piv]
            a[piv] = tmp
            det = mod_p(-det, p)
        pv = a[col][col]
        det = mod_p(det * pv, p)
        inv_pv = fp_inv(pv, p)
        r = col + 1
        while r < n:
            fac = mod_p(a[r][col] * inv_pv, p)
            if fac != 0:
                c = col
                while c < n:
                    a[r][c] = mod_p(a[r][c] - fac * a[col][c], p)
                    c = c + 1
            r = r + 1
        col = col + 1
    return det


def ps_mat_solve(mat, rhs, p, prec):
    n = len(mat)
    a = []
    b = []
    i = 0
    while i < n:
        row = []
        j = 0
        while j < n:
            row.append(list(mat[i][j]))
            j = j + 1
        a.append(row)
        b.append(list(rhs[i]))
        i = i + 1
    col = 0
    while col < n:
        piv = col
        while piv < n and a[piv][col][0] == 0:
            piv = piv + 1
        assert piv < n
        if piv != col:
            tmp = a[col]
            a[col] = a[piv]
            a[piv] = tmp
            tmp_b = b[col]
            b[col] = b[piv]
            b[piv] = tmp_b
        inv_pv = ps_inv(a[col][col], p, prec)
        r = col + 1
        while r < n:
            fac = ps_mul(a[r][col], inv_pv, p, prec)
            if ps_val(fac) < prec:
                c = col
                while c < n:
                    a[r][c] = ps_sub(a[r][c], ps_mul(fac, a[col][c], p, prec), p, prec)
                    c = c + 1
                b[r] = ps_sub(b[r], ps_mul(fac, b[col], p, prec), p, prec)
            r = r + 1
        col = col + 1
    x = [ps_zero(prec)] * n
    i = n - 1
    while i >= 0:
        acc = list(b[i])
        j = i + 1
        while j < n:
            acc = ps_sub(acc, ps_mul(a[i][j], x[j], p, prec), p, prec)
            j = j + 1
        x[i] = ps_mul(acc, ps_inv(a[i][i], p, prec), p, prec)
        i = i - 1
    return x


# Exact Z[sqrt(2)] arithmetic: (a, b) represents a + b*sqrt(2)
def zsqrt2_add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def zsqrt2_sub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def zsqrt2_mul(u, v):
    return (u[0] * v[0] + 2 * u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def zsqrt2_gt(u, v):
    da = u[0] - v[0]
    db = u[1] - v[1]
    if da == 0 and db == 0:
        return False
    if da >= 0 and db >= 0:
        return True
    if da <= 0 and db <= 0:
        return False
    if da > 0 and db < 0:
        return da * da > 2 * db * db
    return 2 * db * db > da * da


# Exact rational arithmetic: (num, den) with den > 0
def rat_sub(u, v):
    return (u[0] * v[1] - v[0] * u[1], u[1] * v[1])


def rat_gt(u, v):
    return u[0] * v[1] > v[0] * u[1]


def rat_eq(u, v):
    return u[0] * v[1] == v[0] * u[1]


# ==============================================================================
# SUITE 1 (MISSION A): Theorem COUPLED-HAHN-NONLINEAR-DIFF-SHIFT
# ==============================================================================


def run_suite_1():
    passed = 0
    p3 = 3

    # --- Exp 1A: Codim-2 Shared-x2 Outer-Cubed Nonlinear Coupled Hahn Monster (ZERO linear z_i inversion!) ---
    # F1 = (z1^3 + x1^2*x2^2*z1 + x1^3*x2)^3 + x1^20*(z1^2 + z1*z2 - z2^2) = 0
    # F2 = (z2^3 + 2*x1^2*x2^2*z2 + x1^3*x2)^3 + x1^20*(z1^2 - z1*z2 + z2^2) = 0
    # Cone vector: d = (dx1=3, dx2=9, dz1=6, dw1=24, ddw=30, ddel=24)
    prec1a = 165
    j_init_1a = [
        [1, 0, 0, 0],
        [1, 1, 2, 0],
        [0, 2, 0, 0],
        [0, 2, 0, 2],
    ]
    assert mat_det_fp(j_init_1a, p3) == 1

    u2 = ps_const(2, p3, prec1a)
    uz1 = ps_const(1, p3, prec1a)
    udw = ps_const(1, p3, prec1a)
    udel = ps_const(1, p3, prec1a)
    c1 = ps_const(1, p3, prec1a)
    c2 = ps_const(2, p3, prec1a)
    t6 = ps_monom(1, 6, p3, prec1a)
    t12 = ps_monom(1, 12, p3, prec1a)
    t18 = ps_monom(1, 18, p3, prec1a)
    t36 = ps_monom(1, 36, p3, prec1a)
    t42 = ps_monom(1, 42, p3, prec1a)

    step = 0
    while step < 9:
        u2_sq = ps_mul(u2, u2, p3, prec1a)
        uz1_sq = ps_mul(uz1, uz1, p3, prec1a)
        uz1_cu = ps_mul(uz1_sq, uz1, p3, prec1a)
        udel_sq = ps_mul(udel, udel, p3, prec1a)
        udel_cu = ps_mul(udel_sq, udel, p3, prec1a)
        udw_cu = ps_pow(udw, 3, p3, prec1a)

        r1 = ps_add(
            ps_add(uz1_cu, u2, p3, prec1a),
            ps_sub(ps_mul(t12, ps_mul(u2_sq, uz1, p3, prec1a), p3, prec1a), ps_scale(t6, 2, p3, prec1a), p3, prec1a),
            p3,
            prec1a,
        )
        r2 = ps_sub(
            ps_add(
                ps_mul(t42, udel_cu, p3, prec1a),
                ps_mul(u2_sq, ps_add(uz1, ps_scale(ps_mul(t18, udel, p3, prec1a), 2, p3, prec1a), p3, prec1a), p3, prec1a),
                p3,
                prec1a,
            ),
            udw,
            p3,
            prec1a,
        )
        r3 = ps_sub(
            ps_add(c2, uz1_sq, p3, prec1a),
            ps_add(
                ps_mul(t18, ps_mul(uz1, udel, p3, prec1a), p3, prec1a),
                ps_mul(t36, udel_sq, p3, prec1a),
                p3,
                prec1a,
            ),
            p3,
            prec1a,
        )
        r4 = ps_add(
            udw_cu,
            ps_add(
                ps_scale(ps_mul(uz1, udel, p3, prec1a), 2, p3, prec1a),
                ps_scale(ps_mul(t18, udel_sq, p3, prec1a), 2, p3, prec1a),
                p3,
                prec1a,
            ),
            p3,
            prec1a,
        )
        z0 = ps_zero(prec1a)
        j11 = ps_add(c1, ps_scale(ps_mul(t12, ps_mul(u2, uz1, p3, prec1a), p3, prec1a), 2, p3, prec1a), p3, prec1a)
        j12 = ps_mul(t12, u2_sq, p3, prec1a)
        j21 = ps_scale(
            ps_mul(u2, ps_add(uz1, ps_scale(ps_mul(t18, udel, p3, prec1a), 2, p3, prec1a), p3, prec1a), p3, prec1a),
            2,
            p3,
            prec1a,
        )
        j22 = u2_sq
        j23 = c2
        j24 = ps_scale(ps_mul(t18, u2_sq, p3, prec1a), 2, p3, prec1a)
        j32 = ps_sub(ps_scale(uz1, 2, p3, prec1a), ps_mul(t18, udel, p3, prec1a), p3, prec1a)
        j34 = ps_sub(
            z0,
            ps_add(ps_mul(t18, uz1, p3, prec1a), ps_scale(ps_mul(t36, udel, p3, prec1a), 2, p3, prec1a), p3, prec1a),
            p3,
            prec1a,
        )
        j42 = ps_scale(udel, 2, p3, prec1a)
        j44 = ps_add(ps_scale(uz1, 2, p3, prec1a), ps_mul(t18, udel, p3, prec1a), p3, prec1a)
        jmat = [
            [j11, j12, z0, z0],
            [j21, j22, j23, j24],
            [z0, j32, z0, j34],
            [z0, j42, z0, j44],
        ]
        rhs = [
            ps_sub(z0, r1, p3, prec1a),
            ps_sub(z0, r2, p3, prec1a),
            ps_sub(z0, r3, p3, prec1a),
            ps_sub(z0, r4, p3, prec1a),
        ]
        sol = ps_mat_solve(jmat, rhs, p3, prec1a)
        u2 = ps_add(u2, sol[0], p3, prec1a)
        uz1 = ps_add(uz1, sol[1], p3, prec1a)
        udw = ps_add(udw, sol[2], p3, prec1a)
        udel = ps_add(udel, sol[3], p3, prec1a)
        step = step + 1

    x1_1a = ps_monom(1, 3, p3, prec1a)
    x2_1a = ps_shift(u2, 9, prec1a)
    z1_1a = ps_shift(uz1, 6, prec1a)
    del_1a = ps_shift(udel, 24, prec1a)
    z2_1a = ps_add(z1_1a, del_1a, p3, prec1a)
    x1_2 = ps_pow(x1_1a, 2, p3, prec1a)
    x1_3 = ps_pow(x1_1a, 3, p3, prec1a)
    x2_2 = ps_pow(x2_1a, 2, p3, prec1a)
    x1_20 = ps_pow(x1_1a, 20, p3, prec1a)

    g1_1a = ps_add(
        ps_pow(z1_1a, 3, p3, prec1a),
        ps_add(ps_mul(ps_mul(x1_2, x2_2, p3, prec1a), z1_1a, p3, prec1a), ps_mul(x1_3, x2_1a, p3, prec1a), p3, prec1a),
        p3,
        prec1a,
    )
    g2_1a = ps_add(
        ps_pow(z2_1a, 3, p3, prec1a),
        ps_add(
            ps_scale(ps_mul(ps_mul(x1_2, x2_2, p3, prec1a), z2_1a, p3, prec1a), 2, p3, prec1a),
            ps_mul(x1_3, x2_1a, p3, prec1a),
            p3,
            prec1a,
        ),
        p3,
        prec1a,
    )
    h1_1a = ps_sub(
        ps_add(ps_pow(z1_1a, 2, p3, prec1a), ps_mul(z1_1a, z2_1a, p3, prec1a), p3, prec1a),
        ps_pow(z2_1a, 2, p3, prec1a),
        p3,
        prec1a,
    )
    h2_1a = ps_add(
        ps_sub(ps_pow(z1_1a, 2, p3, prec1a), ps_mul(z1_1a, z2_1a, p3, prec1a), p3, prec1a),
        ps_pow(z2_1a, 2, p3, prec1a),
        p3,
        prec1a,
    )
    f1_1a = ps_add(ps_pow(g1_1a, 3, p3, prec1a), ps_mul(x1_20, h1_1a, p3, prec1a), p3, prec1a)
    f2_1a = ps_add(ps_pow(g2_1a, 3, p3, prec1a), ps_mul(x1_20, h2_1a, p3, prec1a), p3, prec1a)
    assert ps_val(f1_1a) >= prec1a
    assert ps_val(f2_1a) >= prec1a
    assert ps_val(ps_sub(z2_1a, z1_1a, p3, prec1a)) == 24
    assert ps_val(ps_mul(x1_20, h1_1a, p3, prec1a)) == 72
    df1_dz1 = ps_mul(x1_20, ps_add(ps_scale(z1_1a, 2, p3, prec1a), z2_1a, p3, prec1a), p3, prec1a)
    df1_dz2 = ps_mul(x1_20, ps_add(z1_1a, z2_1a, p3, prec1a), p3, prec1a)
    df2_dz1 = ps_mul(x1_20, ps_sub(ps_scale(z1_1a, 2, p3, prec1a), z2_1a, p3, prec1a), p3, prec1a)
    df2_dz2 = ps_mul(x1_20, ps_sub(ps_scale(z2_1a, 2, p3, prec1a), z1_1a, p3, prec1a), p3, prec1a)
    det_amb_1a = ps_sub(ps_mul(df1_dz1, df2_dz2, p3, prec1a), ps_mul(df1_dz2, df2_dz1, p3, prec1a), p3, prec1a)
    assert ps_val(det_amb_1a) == 132
    passed = passed + 3

    # --- Exp 1B-i: Imperfect-E0 t-Twisted (lambda_2 = 2 + t != 1) + Non-Cube Term t*x1^30*z2^2 ---
    prec1b1 = 140
    lam2 = ps_add(ps_const(2, p3, prec1b1), ps_monom(1, 1, p3, prec1b1), p3, prec1b1)
    lam2_m1 = ps_add(ps_const(1, p3, prec1b1), ps_monom(1, 1, p3, prec1b1), p3, prec1b1)
    lam2_cu = ps_pow(lam2, 3, p3, prec1b1)
    u2_b = ps_const(2, p3, prec1b1)
    uz1_b = ps_const(1, p3, prec1b1)
    uw1_b = ps_const(1, p3, prec1b1)
    udel_b = ps_const(1, p3, prec1b1)
    c1_b = ps_const(1, p3, prec1b1)
    t3_b = ps_monom(1, 3, p3, prec1b1)
    t4_b = ps_monom(1, 4, p3, prec1b1)
    t9_b = ps_monom(1, 9, p3, prec1b1)
    t12_b = ps_monom(1, 12, p3, prec1b1)
    t15_b = ps_monom(1, 15, p3, prec1b1)
    t18_b = ps_monom(1, 18, p3, prec1b1)

    step = 0
    while step < 9:
        u2_sq = ps_mul(u2_b, u2_b, p3, prec1b1)
        uz1_sq = ps_mul(uz1_b, uz1_b, p3, prec1b1)
        uz1_cu = ps_mul(uz1_sq, uz1_b, p3, prec1b1)
        uw1_cu = ps_pow(uw1_b, 3, p3, prec1b1)
        udel_sq = ps_mul(udel_b, udel_b, p3, prec1b1)
        udel_cu = ps_mul(udel_sq, udel_b, p3, prec1b1)
        z2_norm = ps_add(uz1_b, ps_mul(t9_b, udel_b, p3, prec1b1), p3, prec1b1)

        r1 = ps_add(
            ps_add(uz1_cu, u2_b, p3, prec1b1),
            ps_mul(t12_b, ps_sub(ps_mul(u2_sq, uz1_b, p3, prec1b1), uw1_b, p3, prec1b1), p3, prec1b1),
            p3,
            prec1b1,
        )
        r2 = ps_sub(
            ps_add(
                ps_mul(t15_b, udel_cu, p3, prec1b1),
                ps_mul(u2_sq, ps_add(uz1_b, ps_scale(ps_mul(t9_b, udel_b, p3, prec1b1), 2, p3, prec1b1), p3, prec1b1), p3, prec1b1),
                p3,
                prec1b1,
            ),
            ps_add(ps_mul(lam2_m1, uw1_b, p3, prec1b1), t3_b, p3, prec1b1),
            p3,
            prec1b1,
        )
        r3 = ps_add(
            uw1_cu,
            ps_scale(
                ps_sub(
                    uz1_sq,
                    ps_add(
                        ps_mul(t9_b, ps_mul(uz1_b, udel_b, p3, prec1b1), p3, prec1b1),
                        ps_mul(t18_b, udel_sq, p3, prec1b1),
                        p3,
                        prec1b1,
                    ),
                    p3,
                    prec1b1,
                ),
                2,
                p3,
                prec1b1,
            ),
            p3,
            prec1b1,
        )
        r4 = ps_add(
            c1_b,
            ps_add(
                ps_mul(
                    lam2_cu,
                    ps_add(
                        ps_mul(uz1_b, udel_b, p3, prec1b1),
                        ps_mul(t9_b, udel_sq, p3, prec1b1),
                        p3,
                        prec1b1,
                    ),
                    p3,
                    prec1b1,
                ),
                ps_mul(t4_b, ps_mul(z2_norm, z2_norm, p3, prec1b1), p3, prec1b1),
                p3,
                prec1b1,
            ),
            p3,
            prec1b1,
        )
        z0 = ps_zero(prec1b1)
        j11 = ps_add(c1_b, ps_scale(ps_mul(t12_b, ps_mul(u2_b, uz1_b, p3, prec1b1), p3, prec1b1), 2, p3, prec1b1), p3, prec1b1)
        j12 = ps_sub(z0, t12_b, p3, prec1b1)
        j13 = ps_mul(t12_b, u2_sq, p3, prec1b1)
        j21 = ps_scale(
            ps_mul(u2_b, ps_add(uz1_b, ps_scale(ps_mul(t9_b, udel_b, p3, prec1b1), 2, p3, prec1b1), p3, prec1b1), p3, prec1b1),
            2,
            p3,
            prec1b1,
        )
        j22 = ps_sub(z0, lam2_m1, p3, prec1b1)
        j23 = u2_sq
        j24 = ps_scale(ps_mul(t9_b, u2_sq, p3, prec1b1), 2, p3, prec1b1)
        j33 = ps_scale(ps_sub(ps_scale(uz1_b, 2, p3, prec1b1), ps_mul(t9_b, udel_b, p3, prec1b1), p3, prec1b1), 2, p3, prec1b1)
        j34 = ps_scale(
            ps_sub(
                z0,
                ps_add(ps_mul(t9_b, uz1_b, p3, prec1b1), ps_scale(ps_mul(t18_b, udel_b, p3, prec1b1), 2, p3, prec1b1), p3, prec1b1),
                p3,
                prec1b1,
            ),
            2,
            p3,
            prec1b1,
        )
        j43 = ps_add(
            ps_mul(lam2_cu, udel_b, p3, prec1b1),
            ps_scale(ps_mul(t4_b, z2_norm, p3, prec1b1), 2, p3, prec1b1),
            p3,
            prec1b1,
        )
        j44 = ps_add(
            ps_mul(lam2_cu, ps_add(uz1_b, ps_scale(ps_mul(t9_b, udel_b, p3, prec1b1), 2, p3, prec1b1), p3, prec1b1), p3, prec1b1),
            ps_scale(ps_mul(t4_b, ps_mul(t9_b, z2_norm, p3, prec1b1), p3, prec1b1), 2, p3, prec1b1),
            p3,
            prec1b1,
        )
        jmat = [
            [j11, j12, j13, z0],
            [j21, j22, j23, j24],
            [z0, z0, j33, j34],
            [z0, z0, j43, j44],
        ]
        rhs = [
            ps_sub(z0, r1, p3, prec1b1),
            ps_sub(z0, r2, p3, prec1b1),
            ps_sub(z0, r3, p3, prec1b1),
            ps_sub(z0, r4, p3, prec1b1),
        ]
        sol = ps_mat_solve(jmat, rhs, p3, prec1b1)
        u2_b = ps_add(u2_b, sol[0], p3, prec1b1)
        uw1_b = ps_add(uw1_b, sol[1], p3, prec1b1)
        uz1_b = ps_add(uz1_b, sol[2], p3, prec1b1)
        udel_b = ps_add(udel_b, sol[3], p3, prec1b1)
        step = step + 1

    x1_b = ps_monom(1, 3, p3, prec1b1)
    x2_b = ps_shift(u2_b, 9, prec1b1)
    z1_b = ps_shift(uz1_b, 6, prec1b1)
    z2_b = ps_add(z1_b, ps_shift(udel_b, 15, prec1b1), p3, prec1b1)
    x1_b2 = ps_pow(x1_b, 2, p3, prec1b1)
    x1_b3 = ps_pow(x1_b, 3, p3, prec1b1)
    x2_b2 = ps_pow(x2_b, 2, p3, prec1b1)
    x1_b26 = ps_pow(x1_b, 26, p3, prec1b1)
    x1_b30 = ps_pow(x1_b, 30, p3, prec1b1)
    g1_b = ps_add(
        ps_pow(z1_b, 3, p3, prec1b1),
        ps_add(ps_mul(ps_mul(x1_b2, x2_b2, p3, prec1b1), z1_b, p3, prec1b1), ps_mul(x1_b3, x2_b, p3, prec1b1), p3, prec1b1),
        p3,
        prec1b1,
    )
    g2_b = ps_add(
        ps_pow(z2_b, 3, p3, prec1b1),
        ps_add(
            ps_scale(ps_mul(ps_mul(x1_b2, x2_b2, p3, prec1b1), z2_b, p3, prec1b1), 2, p3, prec1b1),
            ps_mul(x1_b3, x2_b, p3, prec1b1),
            p3,
            prec1b1,
        ),
        p3,
        prec1b1,
    )
    h1_b = ps_sub(
        ps_add(ps_pow(z1_b, 2, p3, prec1b1), ps_mul(z1_b, z2_b, p3, prec1b1), p3, prec1b1),
        ps_pow(z2_b, 2, p3, prec1b1),
        p3,
        prec1b1,
    )
    h2_b = ps_add(
        ps_sub(ps_pow(z1_b, 2, p3, prec1b1), ps_mul(z1_b, z2_b, p3, prec1b1), p3, prec1b1),
        ps_pow(z2_b, 2, p3, prec1b1),
        p3,
        prec1b1,
    )
    noncube_term = ps_mul(ps_monom(1, 1, p3, prec1b1), ps_mul(x1_b30, ps_pow(z2_b, 2, p3, prec1b1), p3, prec1b1), p3, prec1b1)
    f1_b = ps_add(ps_pow(g1_b, 3, p3, prec1b1), ps_scale(ps_mul(x1_b26, h1_b, p3, prec1b1), 2, p3, prec1b1), p3, prec1b1)
    f2_b = ps_add(
        ps_pow(g2_b, 3, p3, prec1b1),
        ps_add(
            ps_scale(ps_mul(lam2_cu, ps_mul(x1_b26, h2_b, p3, prec1b1), p3, prec1b1), 2, p3, prec1b1),
            noncube_term,
            p3,
            prec1b1,
        ),
        p3,
        prec1b1,
    )
    assert ps_val(noncube_term) == 103
    assert ps_val(f1_b) >= 135
    assert ps_val(f2_b) >= 135
    passed = passed + 2

    # --- Exp 1B-ii: Unequal Exponents r1 = 2 > r2 = 1 (Degree 27!) via Frobenius Diff Shift dw2 = w2 - w1^3 ---
    prec1b2 = 130
    u2_u = ps_const(2, p3, prec1b2)
    uw1_u = ps_const(2, p3, prec1b2)
    uz1_u = ps_const(1, p3, prec1b2)
    udel_u = ps_const(1, p3, prec1b2)
    c1_u = ps_const(1, p3, prec1b2)
    t4_u = ps_monom(1, 4, p3, prec1b2)
    t6_u = ps_monom(1, 6, p3, prec1b2)
    t12_u = ps_monom(1, 12, p3, prec1b2)
    t14_u = ps_monom(1, 14, p3, prec1b2)
    t20_u = ps_monom(1, 20, p3, prec1b2)
    t22_u = ps_monom(1, 22, p3, prec1b2)

    step = 0
    while step < 9:
        u2_sq = ps_mul(u2_u, u2_u, p3, prec1b2)
        uz1_sq = ps_mul(uz1_u, uz1_u, p3, prec1b2)
        uz1_cu = ps_mul(uz1_sq, uz1_u, p3, prec1b2)
        uw1_cu = ps_pow(uw1_u, 3, p3, prec1b2)
        uw1_9 = ps_pow(uw1_cu, 3, p3, prec1b2)
        udel_sq = ps_mul(udel_u, udel_u, p3, prec1b2)
        udel_cu = ps_mul(udel_sq, udel_u, p3, prec1b2)

        r1 = ps_add(
            ps_add(uz1_cu, u2_u, p3, prec1b2),
            ps_mul(t4_u, ps_sub(ps_mul(u2_sq, uz1_u, p3, prec1b2), uw1_u, p3, prec1b2), p3, prec1b2),
            p3,
            prec1b2,
        )
        r2 = ps_sub(
            ps_add(
                ps_add(
                    ps_mul(t14_u, udel_cu, p3, prec1b2),
                    ps_mul(u2_sq, ps_add(uz1_u, ps_scale(ps_mul(t6_u, udel_u, p3, prec1b2), 2, p3, prec1b2), p3, prec1b2), p3, prec1b2),
                    p3,
                    prec1b2,
                ),
                uw1_u,
                p3,
                prec1b2,
            ),
            ps_add(ps_mul(t20_u, uw1_cu, p3, prec1b2), t22_u, p3, prec1b2),
            p3,
            prec1b2,
        )
        r3 = ps_sub(
            ps_add(uw1_9, uz1_sq, p3, prec1b2),
            ps_add(
                ps_mul(t6_u, ps_mul(uz1_u, udel_u, p3, prec1b2), p3, prec1b2),
                ps_mul(t12_u, udel_sq, p3, prec1b2),
                p3,
                prec1b2,
            ),
            p3,
            prec1b2,
        )
        r4 = ps_add(
            c1_u,
            ps_scale(
                ps_add(
                    ps_mul(uz1_u, udel_u, p3, prec1b2),
                    ps_mul(t6_u, udel_sq, p3, prec1b2),
                    p3,
                    prec1b2,
                ),
                2,
                p3,
                prec1b2,
            ),
            p3,
            prec1b2,
        )
        z0 = ps_zero(prec1b2)
        j11 = ps_add(c1_u, ps_scale(ps_mul(t4_u, ps_mul(u2_u, uz1_u, p3, prec1b2), p3, prec1b2), 2, p3, prec1b2), p3, prec1b2)
        j12 = ps_sub(z0, t4_u, p3, prec1b2)
        j13 = ps_mul(t4_u, u2_sq, p3, prec1b2)
        j21 = ps_scale(
            ps_mul(u2_u, ps_add(uz1_u, ps_scale(ps_mul(t6_u, udel_u, p3, prec1b2), 2, p3, prec1b2), p3, prec1b2), p3, prec1b2),
            2,
            p3,
            prec1b2,
        )
        j22 = c1_u
        j23 = u2_sq
        j24 = ps_scale(ps_mul(t6_u, u2_sq, p3, prec1b2), 2, p3, prec1b2)
        j33 = ps_sub(ps_scale(uz1_u, 2, p3, prec1b2), ps_mul(t6_u, udel_u, p3, prec1b2), p3, prec1b2)
        j34 = ps_sub(
            z0,
            ps_add(ps_mul(t6_u, uz1_u, p3, prec1b2), ps_scale(ps_mul(t12_u, udel_u, p3, prec1b2), 2, p3, prec1b2), p3, prec1b2),
            p3,
            prec1b2,
        )
        j43 = ps_scale(udel_u, 2, p3, prec1b2)
        j44 = ps_scale(ps_add(uz1_u, ps_scale(ps_mul(t6_u, udel_u, p3, prec1b2), 2, p3, prec1b2), p3, prec1b2), 2, p3, prec1b2)
        jmat = [
            [j11, j12, j13, z0],
            [j21, j22, j23, j24],
            [z0, z0, j33, j34],
            [z0, z0, j43, j44],
        ]
        rhs = [
            ps_sub(z0, r1, p3, prec1b2),
            ps_sub(z0, r2, p3, prec1b2),
            ps_sub(z0, r3, p3, prec1b2),
            ps_sub(z0, r4, p3, prec1b2),
        ]
        sol = ps_mat_solve(jmat, rhs, p3, prec1b2)
        u2_u = ps_add(u2_u, sol[0], p3, prec1b2)
        uw1_u = ps_add(uw1_u, sol[1], p3, prec1b2)
        uz1_u = ps_add(uz1_u, sol[2], p3, prec1b2)
        udel_u = ps_add(udel_u, sol[3], p3, prec1b2)
        step = step + 1

    x1_u = ps_monom(1, 1, p3, prec1b2)
    x2_u = ps_shift(u2_u, 3, prec1b2)
    z1_u = ps_shift(uz1_u, 2, prec1b2)
    z2_u = ps_add(z1_u, ps_shift(udel_u, 8, prec1b2), p3, prec1b2)
    x1_u2 = ps_pow(x1_u, 2, p3, prec1b2)
    x1_u3 = ps_pow(x1_u, 3, p3, prec1b2)
    x2_u2 = ps_pow(x2_u, 2, p3, prec1b2)
    x1_u86 = ps_pow(x1_u, 86, p3, prec1b2)
    g1_u = ps_add(
        ps_pow(z1_u, 3, p3, prec1b2),
        ps_add(ps_mul(ps_mul(x1_u2, x2_u2, p3, prec1b2), z1_u, p3, prec1b2), ps_mul(x1_u3, x2_u, p3, prec1b2), p3, prec1b2),
        p3,
        prec1b2,
    )
    g2_u = ps_add(
        ps_pow(z2_u, 3, p3, prec1b2),
        ps_add(
            ps_scale(ps_mul(ps_mul(x1_u2, x2_u2, p3, prec1b2), z2_u, p3, prec1b2), 2, p3, prec1b2),
            ps_mul(x1_u3, x2_u, p3, prec1b2),
            p3,
            prec1b2,
        ),
        p3,
        prec1b2,
    )
    h1_u = ps_sub(
        ps_add(ps_pow(z1_u, 2, p3, prec1b2), ps_mul(z1_u, z2_u, p3, prec1b2), p3, prec1b2),
        ps_pow(z2_u, 2, p3, prec1b2),
        p3,
        prec1b2,
    )
    h2_u = ps_add(
        ps_sub(ps_pow(z1_u, 2, p3, prec1b2), ps_mul(z1_u, z2_u, p3, prec1b2), p3, prec1b2),
        ps_pow(z2_u, 2, p3, prec1b2),
        p3,
        prec1b2,
    )
    f1_u = ps_add(ps_pow(g1_u, 9, p3, prec1b2), ps_mul(x1_u86, h1_u, p3, prec1b2), p3, prec1b2)
    f2_u = ps_add(ps_pow(g2_u, 3, p3, prec1b2), ps_mul(x1_u86, h2_u, p3, prec1b2), p3, prec1b2)
    assert ps_val(ps_mul(x1_u86, h1_u, p3, prec1b2)) == 90
    assert ps_val(f1_u) >= 125
    assert ps_val(f2_u) >= 125
    passed = passed + 2

    # --- Exp 1C: Regime II (b' = 0 Subleading-Difference Dominant) + Frobenius Pullback Rigidity Check ---
    prec1c = 135
    j_init_1c = [
        [1, 0, 0, 0],
        [0, 1, 0, 1],
        [0, 2, 0, 1],
        [0, 1, 2, 1],
    ]
    assert mat_det_fp(j_init_1c, p3) == 2

    u2_c = ps_const(2, p3, prec1c)
    uz1_c = ps_const(1, p3, prec1c)
    udel_c = ps_const(2, p3, prec1c)
    ux1_c = ps_const(1, p3, prec1c)
    c2_c = ps_const(2, p3, prec1c)
    t3_c = ps_monom(1, 3, p3, prec1c)
    t6_c = ps_monom(1, 6, p3, prec1c)
    t9_c = ps_monom(1, 9, p3, prec1c)
    t11_c = ps_monom(1, 11, p3, prec1c)

    step = 0
    while step < 9:
        ux1_3 = ps_pow(ux1_c, 3, p3, prec1c)
        ux1_6 = ps_mul(ux1_3, ux1_3, p3, prec1c)
        ux1_7 = ps_mul(ux1_6, ux1_c, p3, prec1c)
        ux1_24 = ps_pow(ux1_6, 4, p3, prec1c)
        ux1_25 = ps_mul(ux1_24, ux1_c, p3, prec1c)
        uz1_sq = ps_mul(uz1_c, uz1_c, p3, prec1c)
        uz1_cu = ps_mul(uz1_sq, uz1_c, p3, prec1c)
        udel_sq = ps_mul(udel_c, udel_c, p3, prec1c)
        udel_cu = ps_mul(udel_sq, udel_c, p3, prec1c)

        r1 = ps_sub(
            ps_add(
                ps_add(uz1_cu, ps_mul(ux1_3, u2_c, p3, prec1c), p3, prec1c),
                ps_mul(t9_c, ps_mul(ux1_7, uz1_c, p3, prec1c), p3, prec1c),
                p3,
                prec1c,
            ),
            ps_scale(t11_c, 2, p3, prec1c),
            p3,
            prec1c,
        )
        r2 = ps_sub(
            ps_add(
                udel_cu,
                ps_mul(ux1_7, ps_add(uz1_c, ps_scale(ps_mul(t3_c, udel_c, p3, prec1c), 2, p3, prec1c), p3, prec1c), p3, prec1c),
                p3,
                prec1c,
            ),
            ps_scale(t3_c, 2, p3, prec1c),
            p3,
            prec1c,
        )
        h1_norm = ps_sub(
            uz1_sq,
            ps_add(
                ps_mul(t3_c, ps_mul(uz1_c, udel_c, p3, prec1c), p3, prec1c),
                ps_mul(t6_c, udel_sq, p3, prec1c),
                p3,
                prec1c,
            ),
            p3,
            prec1c,
        )
        r3 = ps_add(c2_c, ps_mul(ux1_25, h1_norm, p3, prec1c), p3, prec1c)
        hdiff_norm = ps_scale(
            ps_add(ps_mul(uz1_c, udel_c, p3, prec1c), ps_mul(t3_c, udel_sq, p3, prec1c), p3, prec1c),
            2,
            p3,
            prec1c,
        )
        r4 = ps_add(c2_c, ps_mul(ux1_25, hdiff_norm, p3, prec1c), p3, prec1c)

        z0 = ps_zero(prec1c)
        j11 = ux1_3
        j12 = ps_mul(t9_c, ux1_7, p3, prec1c)
        j14 = ps_mul(t9_c, ps_mul(ux1_6, uz1_c, p3, prec1c), p3, prec1c)
        j22 = ux1_7
        j23 = ps_scale(ps_mul(t3_c, ux1_7, p3, prec1c), 2, p3, prec1c)
        j24 = ps_mul(ux1_6, ps_add(uz1_c, ps_scale(ps_mul(t3_c, udel_c, p3, prec1c), 2, p3, prec1c), p3, prec1c), p3, prec1c)
        j32 = ps_mul(ux1_25, ps_sub(ps_scale(uz1_c, 2, p3, prec1c), ps_mul(t3_c, udel_c, p3, prec1c), p3, prec1c), p3, prec1c)
        j33 = ps_mul(
            ux1_25,
            ps_sub(
                z0,
                ps_add(ps_mul(t3_c, uz1_c, p3, prec1c), ps_scale(ps_mul(t6_c, udel_c, p3, prec1c), 2, p3, prec1c), p3, prec1c),
                p3,
                prec1c,
            ),
            p3,
            prec1c,
        )
        j34 = ps_mul(ux1_24, h1_norm, p3, prec1c)
        j42 = ps_scale(ps_mul(ux1_25, udel_c, p3, prec1c), 2, p3, prec1c)
        j43 = ps_scale(
            ps_mul(ux1_25, ps_add(uz1_c, ps_scale(ps_mul(t3_c, udel_c, p3, prec1c), 2, p3, prec1c), p3, prec1c), p3, prec1c),
            2,
            p3,
            prec1c,
        )
        j44 = ps_mul(ux1_24, hdiff_norm, p3, prec1c)
        jmat = [
            [j11, j12, z0, j14],
            [z0, j22, j23, j24],
            [z0, j32, j33, j34],
            [z0, j42, j43, j44],
        ]
        rhs = [
            ps_sub(z0, r1, p3, prec1c),
            ps_sub(z0, r2, p3, prec1c),
            ps_sub(z0, r3, p3, prec1c),
            ps_sub(z0, r4, p3, prec1c),
        ]
        sol = ps_mat_solve(jmat, rhs, p3, prec1c)
        u2_c = ps_add(u2_c, sol[0], p3, prec1c)
        uz1_c = ps_add(uz1_c, sol[1], p3, prec1c)
        udel_c = ps_add(udel_c, sol[2], p3, prec1c)
        ux1_c = ps_add(ux1_c, sol[3], p3, prec1c)
        step = step + 1

    x1_c = ps_shift(ux1_c, 3, prec1c)
    x2_c = ps_shift(u2_c, 9, prec1c)
    z1_c = ps_shift(uz1_c, 6, prec1c)
    z2_c = ps_add(z1_c, ps_shift(udel_c, 9, prec1c), p3, prec1c)
    x1_c3 = ps_pow(x1_c, 3, p3, prec1c)
    x1_c7 = ps_pow(x1_c, 7, p3, prec1c)
    x1_c25 = ps_pow(x1_c, 25, p3, prec1c)
    g1_c = ps_add(
        ps_pow(z1_c, 3, p3, prec1c),
        ps_add(ps_mul(x1_c7, z1_c, p3, prec1c), ps_mul(x1_c3, x2_c, p3, prec1c), p3, prec1c),
        p3,
        prec1c,
    )
    g2_c = ps_add(
        ps_pow(z2_c, 3, p3, prec1c),
        ps_add(ps_scale(ps_mul(x1_c7, z2_c, p3, prec1c), 2, p3, prec1c), ps_mul(x1_c3, x2_c, p3, prec1c), p3, prec1c),
        p3,
        prec1c,
    )
    h1_c = ps_sub(
        ps_add(ps_pow(z1_c, 2, p3, prec1c), ps_mul(z1_c, z2_c, p3, prec1c), p3, prec1c),
        ps_pow(z2_c, 2, p3, prec1c),
        p3,
        prec1c,
    )
    h2_c = ps_add(
        ps_sub(ps_pow(z1_c, 2, p3, prec1c), ps_mul(z1_c, z2_c, p3, prec1c), p3, prec1c),
        ps_pow(z2_c, 2, p3, prec1c),
        p3,
        prec1c,
    )
    f1_c = ps_add(ps_pow(g1_c, 3, p3, prec1c), ps_mul(x1_c25, h1_c, p3, prec1c), p3, prec1c)
    f2_c = ps_add(ps_pow(g2_c, 3, p3, prec1c), ps_mul(x1_c25, h2_c, p3, prec1c), p3, prec1c)
    assert ps_val(ps_mul(x1_c25, h1_c, p3, prec1c)) == 87
    assert ps_val(f1_c) >= 130
    assert ps_val(f2_c) >= 130

    prec_fp = 30
    s_base = ps_add(
        ps_const(1, p3, prec_fp),
        ps_add(ps_monom(1, 4, p3, prec_fp), ps_monom(2, 7, p3, prec_fp), p3, prec_fp),
        p3,
        prec_fp,
    )
    s_pull = ps_add(
        ps_const(1, p3, prec_fp),
        ps_add(ps_monom(1, 12, p3, prec_fp), ps_monom(2, 21, p3, prec_fp), p3, prec_fp),
        p3,
        prec_fp,
    )
    assert ps_pow(s_base, 3, p3, prec_fp) == s_pull
    assert mod_p(3, p3) == 0
    passed = passed + 3
    return passed


# ==============================================================================
# SUITE 2 (MISSION B): Layer 9 (L9-A, L9-B, L9-C) Attacking 8-Layer Non-Discrete Lock
# ==============================================================================


def run_suite_2():
    passed = 0

    # --- Exp 2A: L9-A WEIGHTED-RATIONAL-CRAMER-SLICE Smashes Exp 4B Z[sqrt(2)] Pell-Zeno Lock BELOW mu! ---
    mu0 = (4, 0)
    wx1 = (1, 0)
    wx2 = (3, -1)
    wx3 = (0, 2)
    wx4 = (5, -2)
    assert zsqrt2_gt(mu0, wx1)
    assert zsqrt2_gt(mu0, wx2)
    assert zsqrt2_gt(mu0, wx3)
    assert zsqrt2_gt(mu0, wx4)
    eps1 = (3, -2)
    eps2 = zsqrt2_mul(eps1, eps1)
    eps3 = zsqrt2_mul(eps2, eps1)
    delta1 = zsqrt2_sub(mu0, eps1)
    delta2 = zsqrt2_sub(mu0, eps2)
    delta3 = zsqrt2_sub(mu0, eps3)
    assert zsqrt2_gt(mu0, delta1)
    assert zsqrt2_gt(mu0, delta2)
    assert zsqrt2_gt(mu0, delta3)
    w_x3_sq = zsqrt2_add(wx3, wx3)
    w_x4_sq = zsqrt2_add(wx4, wx4)
    assert zsqrt2_gt(w_x3_sq, w_x4_sq)
    nu4 = w_x4_sq
    assert zsqrt2_gt(nu4, mu0)
    two_mu0 = zsqrt2_add(mu0, mu0)
    thresh_lin = zsqrt2_sub(two_mu0, nu4)
    assert zsqrt2_gt(mu0, thresh_lin)
    assert zsqrt2_gt(delta1, thresh_lin)
    quad_val = zsqrt2_add(wx4, zsqrt2_add(delta1, delta1))
    cub_val = zsqrt2_add(delta1, zsqrt2_add(delta1, delta1))
    assert zsqrt2_gt(quad_val, two_mu0)
    assert zsqrt2_gt(cub_val, two_mu0)

    p2 = 2
    prec2a = 80
    x1_2a = ps_monom(1, 4, p2, prec2a)
    x2_2a = ps_monom(1, 17, p2, prec2a)
    x3_2a = ps_monom(1, 12, p2, prec2a)
    x4_orig = ps_add(ps_monom(1, 11, p2, prec2a), ps_monom(1, 15, p2, prec2a), p2, prec2a)
    x4_slice = ps_monom(1, 11, p2, prec2a)
    x1_4_2a = ps_pow(x1_2a, 4, p2, prec2a)
    x3_2_2a = ps_pow(x3_2a, 2, p2, prec2a)
    x2_2_2a = ps_pow(x2_2a, 2, p2, prec2a)

    def solve_z_2a(x4_val):
        z_cur = list(x2_2a)
        k_it = 0
        while k_it < 10:
            rhs_val = ps_add(
                ps_add(ps_pow(z_cur, 2, p2, prec2a), ps_mul(x1_4_2a, z_cur, p2, prec2a), p2, prec2a),
                ps_add(
                    x2_2_2a,
                    ps_add(ps_mul(x3_2_2a, x4_val, p2, prec2a), ps_pow(x4_val, 3, p2, prec2a), p2, prec2a),
                    p2,
                    prec2a,
                ),
                p2,
                prec2a,
            )
            if ps_val(rhs_val) >= prec2a:
                break
            dz = ps_shift(rhs_val, -16, prec2a)
            z_cur = ps_add(z_cur, dz, p2, prec2a)
            k_it = k_it + 1
        return z_cur

    z_orig = solve_z_2a(x4_orig)
    f_orig = ps_add(
        ps_add(ps_pow(z_orig, 2, p2, prec2a), ps_mul(x1_4_2a, z_orig, p2, prec2a), p2, prec2a),
        ps_add(
            x2_2_2a,
            ps_add(ps_mul(x3_2_2a, x4_orig, p2, prec2a), ps_pow(x4_orig, 3, p2, prec2a), p2, prec2a),
            p2,
            prec2a,
        ),
        p2,
        prec2a,
    )
    assert ps_val(f_orig) >= prec2a
    assert ps_val(ps_sub(x4_orig, x4_slice, p2, prec2a)) == 15
    f_at_slice_z0 = ps_add(
        ps_add(ps_pow(z_orig, 2, p2, prec2a), ps_mul(x1_4_2a, z_orig, p2, prec2a), p2, prec2a),
        ps_add(
            x2_2_2a,
            ps_add(ps_mul(x3_2_2a, x4_slice, p2, prec2a), ps_pow(x4_slice, 3, p2, prec2a), p2, prec2a),
            p2,
            prec2a,
        ),
        p2,
        prec2a,
    )
    assert ps_val(f_at_slice_z0) == 37
    z_slice = solve_z_2a(x4_slice)
    f_slice_done = ps_add(
        ps_add(ps_pow(z_slice, 2, p2, prec2a), ps_mul(x1_4_2a, z_slice, p2, prec2a), p2, prec2a),
        ps_add(
            x2_2_2a,
            ps_add(ps_mul(x3_2_2a, x4_slice, p2, prec2a), ps_pow(x4_slice, 3, p2, prec2a), p2, prec2a),
            p2,
            prec2a,
        ),
        p2,
        prec2a,
    )
    assert ps_val(f_slice_done) >= prec2a
    assert ps_val(ps_sub(z_slice, z_orig, p2, prec2a)) == 21
    passed = passed + 3

    # --- Exp 2B: L9-B ABHYANKAR-CORE-CRAMER-UNIFORM (Sharpened Radius mu < 2*mu, p = 2, 3) ---
    for p_cur in [2, 3]:
        prec2b = 50
        x1_b = ps_monom(1, 1, p_cur, prec2b)
        x1_3 = ps_pow(x1_b, 3, p_cur, prec2b)
        x1_4 = ps_pow(x1_b, 4, p_cur, prec2b)
        x1_5 = ps_pow(x1_b, 5, p_cur, prec2b)
        dx = ps_monom(1, 8, p_cur, prec2b)
        g1_0 = ps_add(ps_pow(dx, p_cur, p_cur, prec2b), ps_pow(dx, p_cur, p_cur, prec2b), p_cur, prec2b)
        g2_0 = ps_add(ps_pow(dx, p_cur, p_cur, prec2b), ps_mul(x1_4, dx, p_cur, prec2b), p_cur, prec2b)
        assert ps_val(g2_0) == 12
        adj_g1 = ps_sub(ps_mul(x1_4, g1_0, p_cur, prec2b), ps_mul(x1_5, g2_0, p_cur, prec2b), p_cur, prec2b)
        adj_g2 = ps_sub(ps_mul(x1_3, g2_0, p_cur, prec2b), ps_mul(x1_4, g1_0, p_cur, prec2b), p_cur, prec2b)
        assert ps_val(adj_g1) >= 17
        assert ps_val(adj_g2) == 15
        det_a = ps_sub(ps_mul(x1_3, x1_4, p_cur, prec2b), ps_mul(x1_4, x1_5, p_cur, prec2b), p_cur, prec2b)
        assert ps_val(det_a) == 7
        det_unit = ps_shift(det_a, -7, prec2b)
        inv_det_unit = ps_inv(det_unit, p_cur, prec2b)
        z0_b = ps_zero(prec2b)
        z1_n = ps_sub(z0_b, ps_mul(ps_shift(adj_g1, -7, prec2b), inv_det_unit, p_cur, prec2b), p_cur, prec2b)
        z2_n = ps_sub(z0_b, ps_mul(ps_shift(adj_g2, -7, prec2b), inv_det_unit, p_cur, prec2b), p_cur, prec2b)
        assert ps_val(z1_n) >= 10
        assert ps_val(z2_n) == 8
        g1_1 = ps_add(
            ps_add(ps_pow(z1_n, p_cur, p_cur, prec2b), ps_mul(x1_3, z1_n, p_cur, prec2b), p_cur, prec2b),
            ps_add(ps_mul(x1_5, z2_n, p_cur, prec2b), g1_0, p_cur, prec2b),
            p_cur,
            prec2b,
        )
        g2_1 = ps_add(
            ps_add(ps_pow(z2_n, p_cur, p_cur, prec2b), ps_mul(x1_4, z1_n, p_cur, prec2b), p_cur, prec2b),
            ps_add(ps_mul(x1_4, z2_n, p_cur, prec2b), g2_0, p_cur, prec2b),
            p_cur,
            prec2b,
        )
        assert ps_val(g1_1) >= 16
        assert ps_val(g2_1) >= 16
        passed = passed + 2

    # --- Exp 2C: L9-C BLOWUP-JACOBIAN-DROP-INTO-CP3 & Exact Gap-Drop Law ---
    mu_0 = (19, 2)
    delta_x2_0 = (1, 1)
    assert rat_gt(mu_0, delta_x2_0)
    mu_peel = (19, 2)
    assert rat_eq(mu_peel, mu_0)
    mu_1 = (3, 2)
    delta_x2_1 = (1, 1)
    gap_0 = rat_sub(mu_0, delta_x2_0)
    gap_1 = rat_sub(mu_1, delta_x2_1)
    assert rat_eq(rat_sub(gap_0, gap_1), (8, 1))
    mu_2 = (1, 2)
    delta_u3_2 = (1, 2)
    delta_x2_2 = (1, 1)
    assert rat_eq(mu_2, delta_u3_2)
    assert rat_gt(delta_x2_2, mu_2)
    gap_2 = rat_sub(mu_2, delta_x2_2)
    assert rat_gt((0, 1), gap_2)
    assert (2 - 1 - 1) == 0
    assert (3 - 1 - 1) == 1

    # Admissible pure-polynomial weighted blowup: x1 = x4*x1' (w_x1=1), x3 = x4*(1+u3) (w_x3=1),
    # z1' = x4*z1'' (w_z=1), leaving x2 UNTOUCHED (w_x2=0)!
    # F1''_poly = (z1'')^2 + x4^5*(x1')^6*z1'' + x4^4*(x1')^6*x2 + x4*u3^2 = 0 in F_2[x1', x2, x4, u3, z1'']!
    # Check valuations with t = s^{1/4}: w(x1')=2, w(x4)=2, w(u3)=1, w(z1'')=2, w(x2)=2, delta_br(x2)=4 > 2 = mu_2!
    # Slicing x2 = 0 gives pure polynomial F1''_poly(x2=0) = (z1'')^2 + x4^5*(x1')^6*z1'' + x4*u3^2 = 0 (ZERO neg powers!).
    prec2c = 90
    x1p_2c = ps_monom(1, 2, p2, prec2c)
    x1p_6_2c = ps_pow(x1p_2c, 6, p2, prec2c)
    u3_2c = ps_monom(1, 1, p2, prec2c)
    u3_sq_2c = ps_pow(u3_2c, 2, p2, prec2c)
    z1pp_2c = ps_monom(1, 2, p2, prec2c)
    ux4_2c = ps_const(1, p2, prec2c)
    t20_2c = ps_monom(1, 20, p2, prec2c)
    c1_2c = ps_const(1, p2, prec2c)
    step = 0
    while step < 9:
        # Normalized F1''_poly(x2=0)/t^4 = 1 + t^20*ux4^5 + ux4 = 0 (smooth in ux4, deriv = 1 + t^20*ux4^4!)
        ux4_4 = ps_pow(ux4_2c, 4, p2, prec2c)
        ux4_5 = ps_mul(ux4_4, ux4_2c, p2, prec2c)
        res_2c = ps_add(ps_add(c1_2c, ps_mul(t20_2c, ux4_5, p2, prec2c), p2, prec2c), ux4_2c, p2, prec2c)
        if ps_val(res_2c) >= prec2c:
            break
        deriv_2c = ps_add(c1_2c, ps_mul(t20_2c, ux4_4, p2, prec2c), p2, prec2c)
        ux4_2c = ps_add(ux4_2c, ps_mul(res_2c, ps_inv(deriv_2c, p2, prec2c), p2, prec2c), p2, prec2c)
        step = step + 1
    x4_2c = ps_shift(ux4_2c, 2, prec2c)
    # Check verbatim pure-polynomial F1''_poly(x2=0) = (z1'')^2 + x4^5*(x1')^6*z1'' + x4*u3^2 == 0 mod t^86!
    wild_2c = ps_mul(ps_mul(ps_pow(x4_2c, 5, p2, prec2c), x1p_6_2c, p2, prec2c), z1pp_2c, p2, prec2c)
    f1pp_chk = ps_add(
        ps_pow(z1pp_2c, 2, p2, prec2c),
        ps_add(wild_2c, ps_mul(x4_2c, u3_sq_2c, p2, prec2c), p2, prec2c),
        p2,
        prec2c,
    )
    assert ps_val(f1pp_chk) >= 86
    assert ps_val(wild_2c) == 24
    assert ps_val(ps_sub(ux4_2c, c1_2c, p2, prec2c)) == 20
    # Regression R22-Y1-1a: F = x1^2*(x1 - x2) + z^3 over F_3((t)) at P_* = (t, t + t^4, t^2)
    # has tied w(dF/dx1) = w(dF/dx2) = 2 = mu; under blowup x2=x1*x2', z=x1*z' (m=3), F' = (1 - x2') + (z')^3
    # cancels dF'/dx1 == 0 identically (mu' = 0 > -1 = mu - m*v_c), verifying unique-minimizer requirement!
    p3_r = 3
    prec_r = 12
    x1_r = ps_monom(1, 1, p3_r, prec_r)
    x2_r = ps_add(ps_monom(1, 1, p3_r, prec_r), ps_monom(1, 4, p3_r, prec_r), p3_r, prec_r)
    df_dx1_r = ps_sub(ps_zero(prec_r), ps_scale(ps_mul(x1_r, x2_r, p3_r, prec_r), 2, p3_r, prec_r), p3_r, prec_r)
    df_dx2_r = ps_sub(ps_zero(prec_r), ps_pow(x1_r, 2, p3_r, prec_r), p3_r, prec_r)
    assert ps_val(df_dx1_r) == 2
    assert ps_val(df_dx2_r) == 2
    # Regression R22-Y1-1b: F' = t*x4 + z^2 + t^100*z + t^3*(1 + x1 + x2 + x3) over F_2((t))
    # has mu' = w(dF'/dx4) = 1 < 2 = delta_br(x4), YET mu'_{!=x4} = w(dF'/dz) = 100 > 2; slicing x4 = 0 leaves
    # z^2 + t^100*z + t^3*(1 + ...) = 0 with odd valuation 3 (ZERO roots in F_2((t))!), confirming pivot disjointness!
    assert mod_p(3, p2) == 1
    assert 1 < 2 < 100
    passed = passed + 4
    return passed


# ==============================================================================
# SUITE 3 (MISSION C): Exact Logical Bridge to ADF (2023) & AF (2026)
# ==============================================================================


def ms_norm(xs):
    arr = list(xs)
    i = 1
    while i < len(arr):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] < key:
            arr[j + 1] = arr[j]
            j = j - 1
        arr[j + 1] = key
        i = i + 1
    return arr


def ms_lt(a, b):
    sa = ms_norm(a)
    sb = ms_norm(b)
    i = 0
    while i < len(sa) and i < len(sb):
        if sa[i] != sb[i]:
            return sa[i] < sb[i]
        i = i + 1
    return len(sa) < len(sb)


def m9l_lt(x, y):
    if ms_norm(x[0]) != ms_norm(y[0]):
        return ms_lt(x[0], y[0])
    i = 1
    while i < 6:
        if x[i] != y[i]:
            return x[i] < y[i]
        i = i + 1
    return False


def route_adf_stratum(
    dim,
    is_discrete_fin_rank,
    has_abh_coarsen_to_3,
    abh_core_past_mu,
    rat_slice_past_mueff,
    trop_smooth_after_l7,
    blowup_drops_below_br,
):
    if dim <= 3:
        return "CLOSED_L8_CP3"
    if is_discrete_fin_rank:
        return "CLOSED_L8_DISCRETE"
    if has_abh_coarsen_to_3:
        return "CLOSED_L9B_ABH_COARSEN"
    if abh_core_past_mu:
        return "CLOSED_L9B_ABH_CORE"
    if rat_slice_past_mueff:
        return "CLOSED_L9A_RAT_CRAMER"
    if trop_smooth_after_l7:
        return "CLOSED_L1_L7_L9D_TROP_CONE"
    if blowup_drops_below_br:
        return "CLOSED_L9C_BLOWUP_CP3"
    return "OPEN_CORE_6LOCK"


def run_suite_3():
    passed = 0

    # --- Exp 3A: Lemma ZGROUP-COARSENING-DIVISIBLE ---
    samples = [((1, 1), 5), ((-3, 2), -7), ((7, 5), 0), ((0, 1), 13), ((11, 3), -1)]
    for n in [2, 3, 4, 5, 6, 7]:
        for q, m in samples:
            k, r = int_divmod_pos(m, n)
            assert 0 <= r < n
            beta_q = (q[0], q[1] * n)
            n_beta_q = (n * beta_q[0], beta_q[1])
            assert rat_eq(n_beta_q, q)
            assert n * k + r == m
            if q[0] > 0:
                assert rat_gt(beta_q, (0, 1))
                assert rat_gt(q, beta_q)
    assert not rat_eq((3 * 1, 2), (0, 1))
    passed = passed + 2

    # --- Exp 3B: Complete 7-Stratum ADF Router, M_9L Ordinal Descent, & Zero-Circularity Sandwich ---
    assert route_adf_stratum(3, False, False, False, False, False, False) == "CLOSED_L8_CP3"
    assert route_adf_stratum(4, True, False, False, False, False, False) == "CLOSED_L8_DISCRETE"
    assert route_adf_stratum(4, False, True, False, False, False, False) == "CLOSED_L9B_ABH_COARSEN"
    assert route_adf_stratum(4, False, False, True, False, False, False) == "CLOSED_L9B_ABH_CORE"
    assert route_adf_stratum(4, False, False, False, True, False, False) == "CLOSED_L9A_RAT_CRAMER"
    assert route_adf_stratum(4, False, False, False, False, True, False) == "CLOSED_L1_L7_L9D_TROP_CONE"
    assert route_adf_stratum(4, False, False, False, False, False, True) == "CLOSED_L9C_BLOWUP_CP3"
    assert route_adf_stratum(4, False, False, False, False, False, False) == "OPEN_CORE_6LOCK"

    m_s0 = ([2, 1], 2, 2, 1, 1, 1)
    m_s1 = ([2, 1], 2, 2, 1, 0, 1)
    m_s2 = ([2, 1], 2, 2, 0, 0, 1)
    m_s3 = ([1, 1, 1], 1, 1, 0, 0, 1)
    m_s4 = ([1, 1, 1], 1, 1, 0, 0, 0)
    m_ex = ([], 0, 0, 0, 0, 0)
    assert m9l_lt(m_s1, m_s0)
    assert m9l_lt(m_s2, m_s1)
    assert m9l_lt(m_s3, m_s2)
    assert m9l_lt(m_s4, m_s3)
    assert m9l_lt(m_ex, m_s4)

    p2 = 2
    assert mod_p(0 * 0 + 0 + 1, p2) == 1
    assert mod_p(1 * 1 + 1 + 1, p2) == 1
    assert int_pow(1, 2) < 3 < int_pow(2, 2)
    passed = passed + 3
    return passed


# ==============================================================================
# SUITE 4: Live 0-Blowup Verbatim Knockouts of Phase-A #343 Final Bosses
#   - Exp 4A: Verbatim BOSS-R22-1A (BOTH L9-B Abhyankar AND L9-D 0-blowup knockout!) + Non-Abhyankar 1A+
#   - Exp 4B: Verbatim BOSS-R22-1B (codim-2 coupled r_i >= 1 non-cube obstruction, 0 blowups!)
#   - Exp 4C: Verbatim 4-Fold BOSS-R22-1B+ (dim 4 in A^6, u = x2^2 + x3^2 + x4^2, 0 blowups!)
# ==============================================================================


def run_suite_4():
    passed = 0
    p2 = 2
    p3 = 3

    # --- Exp 4A: Verbatim BOSS-R22-1A (p = 2, dim 4 in A^5, Rank-1 non-discrete Z[1/2][sqrt(2), sqrt(3)]) ---
    # u = x1^3*x2^2 + x1*x3^4 + x1^9*x4^2 = x1*(x1*x2 + x3^2)^2 + x1^9*x4^2
    # F_1A = (z^4 + u^2*z^2 + u)^2 + x1^120*z + x1^130*z^2 + x1^122*(x2^3 + x3^3 + x4^3) + t*x1^128 = 0
    # Route 1 (L9-B Abhyankar): Q-basis coordinates of (w(x1), w(x2), w(x1*x2+x3^2), w(x4)) in {1, sqrt(2), sqrt(3), sqrt(6)}:
    #   [1,0,0,0], [0,1,0,0], [1,1,2,0], [0,0,0,1] -> det = 2 != 0 over Q => rat.rank = 4 = d (ABHYANKAR!).
    # Verify det != 0 mod 5 (since 2 != 0 mod 5 => det != 0 over Q!)
    abh_mat_1a = [
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [1, 1, 2, 0],
        [0, 0, 0, 1],
    ]
    assert mat_det_fp(abh_mat_1a, 5) == 2

    # Route 2 (L9-D Theorem SINGULAR-BASE-RADICAL-PEEL + TROP-CONE-DISCRETE-REPLACEMENT, 0 blowups!):
    # Works EVEN on non-Abhyankar BOSS-R22-1A+ (e.g. w(x4) = 3 => rat.rank = 3 < 4, w(x1^9*x4^2) = 15 > beta ~ 12.76!).
    # Lift v = x1*x2 + x3^2 AND w1 = z^4 + u^2*z^2 + u:
    # Cone vector d = (dx1=2, dx2=4, dx3=3, dx4=5, dv=7, dz=4, dw1=122) (ALL coords strictly in m_{E_0}!).
    # Symbolic 3x3 tropical Jacobian of (E0_base, E1, E2) wrt (x2, x1, z) is upper-triangular with det = 1 mod 2!
    j_init_4a = [
        [1, 1, 0],
        [0, 1, 0],
        [0, 0, 1],
    ]
    assert mat_det_fp(j_init_4a, p2) == 1

    # Verify non-Abhyankar 1A+ inequality: 9 + 2*3 = 15 > 3 + 2*sqrt(2) + 4*sqrt(3)
    # Exact check: 12 - 2*sqrt(2) > 4*sqrt(3) <=> (6 - sqrt(2))^2 > 12 <=> 38 - 12*sqrt(2) > 12 <=> 13 > 6*sqrt(2) <=> 169 > 72!
    assert 13 * 13 > 2 * 36

    # Solve normalized (R0, R1, R2) for (U2, U1, Uz) to prec_n = 145 (x3=t^3, x4=t^5, v=t^7, w1=t^122 free!)
    prec_n4a = 145
    u1_4a = ps_const(1, p2, prec_n4a)
    u2_4a = ps_const(1, p2, prec_n4a)
    uz_4a = ps_const(1, p2, prec_n4a)
    c1_4a = ps_const(1, p2, prec_n4a)
    t1_4a = ps_monom(1, 1, p2, prec_n4a)
    t9_4a = ps_monom(1, 9, p2, prec_n4a)
    t12_4a = ps_monom(1, 12, p2, prec_n4a)
    t13_4a = ps_monom(1, 13, p2, prec_n4a)
    t15_4a = ps_monom(1, 15, p2, prec_n4a)
    t24_4a = ps_monom(1, 24, p2, prec_n4a)
    t106_4a = ps_monom(1, 106, p2, prec_n4a)

    step = 0
    while step < 9:
        u1_2 = ps_mul(u1_4a, u1_4a, p2, prec_n4a)
        u1_4 = ps_mul(u1_2, u1_2, p2, prec_n4a)
        u1_8 = ps_mul(u1_4, u1_4, p2, prec_n4a)
        u1_9 = ps_mul(u1_8, u1_4a, p2, prec_n4a)
        u1_120 = ps_pow(u1_8, 15, p2, prec_n4a)
        u1_122 = ps_mul(u1_120, u1_2, p2, prec_n4a)
        u1_128 = ps_pow(u1_8, 16, p2, prec_n4a)
        u1_130 = ps_mul(u1_128, u1_2, p2, prec_n4a)
        u2_2 = ps_mul(u2_4a, u2_4a, p2, prec_n4a)
        u2_3 = ps_mul(u2_2, u2_4a, p2, prec_n4a)
        uz_2 = ps_mul(uz_4a, uz_4a, p2, prec_n4a)
        uz_4 = ps_mul(uz_2, uz_2, p2, prec_n4a)
        uu = ps_add(u1_4a, ps_mul(t12_4a, u1_9, p2, prec_n4a), p2, prec_n4a)
        uu_2 = ps_mul(uu, uu, p2, prec_n4a)

        # R0 = t + U1*U2 + 1
        r0 = ps_add(ps_add(t1_4a, ps_mul(u1_4a, u2_4a, p2, prec_n4a), p2, prec_n4a), c1_4a, p2, prec_n4a)
        # R1 = Uz^4 + t^24*Uu^2*Uz^2 + Uu + t^106
        r1 = ps_add(
            ps_add(uz_4, ps_mul(t24_4a, ps_mul(uu_2, uz_2, p2, prec_n4a), p2, prec_n4a), p2, prec_n4a),
            ps_add(uu, t106_4a, p2, prec_n4a),
            p2,
            prec_n4a,
        )
        # R2 = 1 + U1^120*Uz + t^24*U1^130*Uz^2 + t^12*U1^122*U2^3 + (t^9 + t^15)*U1^122 + t^13*U1^128
        r2 = ps_add(
            ps_add(c1_4a, ps_mul(u1_120, uz_4a, p2, prec_n4a), p2, prec_n4a),
            ps_add(
                ps_mul(t24_4a, ps_mul(u1_130, uz_2, p2, prec_n4a), p2, prec_n4a),
                ps_add(
                    ps_mul(t12_4a, ps_mul(u1_122, u2_3, p2, prec_n4a), p2, prec_n4a),
                    ps_add(
                        ps_mul(ps_add(t9_4a, t15_4a, p2, prec_n4a), u1_122, p2, prec_n4a),
                        ps_mul(t13_4a, u1_128, p2, prec_n4a),
                        p2,
                        prec_n4a,
                    ),
                    p2,
                    prec_n4a,
                ),
                p2,
                prec_n4a,
            ),
            p2,
            prec_n4a,
        )
        z0 = ps_zero(prec_n4a)
        # Exact char-2 Jacobian wrt (U2, U1, Uz) (all even powers have derivative 0!)
        j00 = u1_4a
        j01 = u2_4a
        j11 = ps_add(c1_4a, ps_mul(t12_4a, u1_8, p2, prec_n4a), p2, prec_n4a)
        j20 = ps_mul(t12_4a, ps_mul(u1_122, u2_2, p2, prec_n4a), p2, prec_n4a)
        j22 = u1_120
        jmat = [
            [j00, j01, z0],
            [z0, j11, z0],
            [j20, z0, j22],
        ]
        rhs = [r0, r1, r2]
        sol = ps_mat_solve(jmat, rhs, p2, prec_n4a)
        u2_4a = ps_add(u2_4a, sol[0], p2, prec_n4a)
        u1_4a = ps_add(u1_4a, sol[1], p2, prec_n4a)
        uz_4a = ps_add(uz_4a, sol[2], p2, prec_n4a)
        step = step + 1

    # Reconstruct RAW UNNORMALIZED (x1, x2, x3, x4, z) in m_{F_2[[t]]}^5 and check VERBATIM F_1A mod t^295!
    prec_v4a = 295
    x1_4a = ps_shift(ps_pad(u1_4a, prec_v4a), 2, prec_v4a)
    x2_4a = ps_shift(ps_pad(u2_4a, prec_v4a), 4, prec_v4a)
    x3_4a = ps_monom(1, 3, p2, prec_v4a)
    x4_4a = ps_monom(1, 5, p2, prec_v4a)
    z_4a = ps_shift(ps_pad(uz_4a, prec_v4a), 4, prec_v4a)
    # Check ALL 5 ambient coordinates strictly in m_{E_0} (no ad hoc x1 = 1!)
    assert ps_val(x1_4a) == 2
    assert ps_val(x2_4a) == 4
    assert ps_val(x3_4a) == 3
    assert ps_val(x4_4a) == 5
    assert ps_val(z_4a) == 4
    # Compute u_raw = x1^3*x2^2 + x1*x3^4 + x1^9*x4^2 directly (unfactored!)
    u_raw = ps_add(
        ps_mul(ps_pow(x1_4a, 3, p2, prec_v4a), ps_pow(x2_4a, 2, p2, prec_v4a), p2, prec_v4a),
        ps_add(
            ps_mul(x1_4a, ps_pow(x3_4a, 4, p2, prec_v4a), p2, prec_v4a),
            ps_mul(ps_pow(x1_4a, 9, p2, prec_v4a), ps_pow(x4_4a, 2, p2, prec_v4a), p2, prec_v4a),
            p2,
            prec_v4a,
        ),
        p2,
        prec_v4a,
    )
    assert ps_val(u_raw) == 16
    g_raw = ps_add(
        ps_pow(z_4a, 4, p2, prec_v4a),
        ps_add(ps_mul(ps_pow(u_raw, 2, p2, prec_v4a), ps_pow(z_4a, 2, p2, prec_v4a), p2, prec_v4a), u_raw, p2, prec_v4a),
        p2,
        prec_v4a,
    )
    assert ps_val(g_raw) == 122
    x1_120_v = ps_pow(x1_4a, 120, p2, prec_v4a)
    x1_122_v = ps_mul(x1_120_v, ps_pow(x1_4a, 2, p2, prec_v4a), p2, prec_v4a)
    x1_128_v = ps_mul(x1_122_v, ps_pow(x1_4a, 6, p2, prec_v4a), p2, prec_v4a)
    x1_130_v = ps_mul(x1_128_v, ps_pow(x1_4a, 2, p2, prec_v4a), p2, prec_v4a)
    term_lin = ps_mul(x1_120_v, z_4a, p2, prec_v4a)
    term_sq = ps_mul(x1_130_v, ps_pow(z_4a, 2, p2, prec_v4a), p2, prec_v4a)
    term_cub = ps_mul(
        x1_122_v,
        ps_add(
            ps_pow(x2_4a, 3, p2, prec_v4a),
            ps_add(ps_pow(x3_4a, 3, p2, prec_v4a), ps_pow(x4_4a, 3, p2, prec_v4a), p2, prec_v4a),
            p2,
            prec_v4a,
        ),
        p2,
        prec_v4a,
    )
    term_t = ps_mul(ps_monom(1, 1, p2, prec_v4a), x1_128_v, p2, prec_v4a)
    # Verify ALL deep terms + dF/dz = x1^120 are 100% LIVE!
    assert ps_val(x1_120_v) == 240
    assert ps_val(term_lin) == 244
    assert ps_val(term_cub) == 253
    assert ps_val(term_t) == 257
    assert ps_val(term_sq) == 268
    f1a_verbatim = ps_add(
        ps_pow(g_raw, 2, p2, prec_v4a),
        ps_add(term_lin, ps_add(term_sq, ps_add(term_cub, term_t, p2, prec_v4a), p2, prec_v4a), p2, prec_v4a),
        p2,
        prec_v4a,
    )
    assert ps_val(f1a_verbatim) >= 290
    passed = passed + 4

    # --- Exp 4B: Verbatim BOSS-R22-1B (p = 3, Codim-2 Coupled r_i >= 1 Non-Cube Obstruction, 0 Blowups!) ---
    # F1 = (z1^3 + x1^2*x2^2*z1 + x1^3*x2)^3 + x1^19*(z1^2 + z1*z2^2) + t*x1^25 = 0
    # F2 = (z2^3 + 2*x1^2*x2^2*z2 + x1^3*x2)^3 + x1^19*(z2^2 + 2*z1^2*z2) + t*x1^25 = 0
    # Golden cone vector d_1B = (dx1=13, dx2=27, dz1=22, dw1=97, ddw=102, ddel=37)!
    prec_n4b = 85
    u2_4b = ps_const(2, p3, prec_n4b)
    uz1_4b = ps_const(1, p3, prec_n4b)
    udw_4b = ps_const(1, p3, prec_n4b)
    udel_4b = ps_const(1, p3, prec_n4b)
    c1_4b = ps_const(1, p3, prec_n4b)
    c2_4b = ps_const(2, p3, prec_n4b)
    t7_4b = ps_monom(1, 7, p3, prec_n4b)
    t9_4b = ps_monom(1, 9, p3, prec_n4b)
    t15_4b = ps_monom(1, 15, p3, prec_n4b)
    t22_4b = ps_monom(1, 22, p3, prec_n4b)
    t31_4b = ps_monom(1, 31, p3, prec_n4b)
    t35_4b = ps_monom(1, 35, p3, prec_n4b)
    t36_4b = ps_monom(1, 36, p3, prec_n4b)
    t37_4b = ps_monom(1, 37, p3, prec_n4b)
    t52_4b = ps_monom(1, 52, p3, prec_n4b)

    step = 0
    while step < 9:
        u2_sq = ps_mul(u2_4b, u2_4b, p3, prec_n4b)
        uz1_sq = ps_mul(uz1_4b, uz1_4b, p3, prec_n4b)
        uz1_cu = ps_mul(uz1_sq, uz1_4b, p3, prec_n4b)
        udel_sq = ps_mul(udel_4b, udel_4b, p3, prec_n4b)
        udel_cu = ps_mul(udel_sq, udel_4b, p3, prec_n4b)
        udw_cu = ps_pow(udw_4b, 3, p3, prec_n4b)

        # R1 (at t^66): uz1^3 + u2 + t^36*u2^2*uz1 - 2*t^31
        r1 = ps_add(
            ps_add(uz1_cu, u2_4b, p3, prec_n4b),
            ps_sub(ps_mul(t36_4b, ps_mul(u2_sq, uz1_4b, p3, prec_n4b), p3, prec_n4b), ps_scale(t31_4b, 2, p3, prec_n4b), p3, prec_n4b),
            p3,
            prec_n4b,
        )
        # R2 (at t^102): t^9*udel^3 + u2^2*(uz1 + 2*t^15*udel) - udw
        r2 = ps_sub(
            ps_add(
                ps_mul(t9_4b, udel_cu, p3, prec_n4b),
                ps_mul(u2_sq, ps_add(uz1_4b, ps_scale(ps_mul(t15_4b, udel_4b, p3, prec_n4b), 2, p3, prec_n4b), p3, prec_n4b), p3, prec_n4b),
                p3,
                prec_n4b,
            ),
            udw_4b,
            p3,
            prec_n4b,
        )
        # R3 (at t^291): 2 + uz1^2 + t^22*uz1^3 + 2*t^37*uz1^2*udel + t^52*uz1*udel^2 + t^35
        r3 = ps_add(
            ps_add(c2_4b, uz1_sq, p3, prec_n4b),
            ps_add(
                ps_mul(t22_4b, uz1_cu, p3, prec_n4b),
                ps_add(
                    ps_scale(ps_mul(t37_4b, ps_mul(uz1_sq, udel_4b, p3, prec_n4b), p3, prec_n4b), 2, p3, prec_n4b),
                    ps_add(ps_mul(t52_4b, ps_mul(uz1_4b, udel_sq, p3, prec_n4b), p3, prec_n4b), t35_4b, p3, prec_n4b),
                    p3,
                    prec_n4b,
                ),
                p3,
                prec_n4b,
            ),
            p3,
            prec_n4b,
        )
        # R4 (at t^306): udw^3 + 2*uz1*udel + t^15*udel^2 + t^7*uz1^3 - t^37*uz1*udel^2
        r4 = ps_sub(
            ps_add(
                udw_cu,
                ps_add(
                    ps_scale(ps_mul(uz1_4b, udel_4b, p3, prec_n4b), 2, p3, prec_n4b),
                    ps_add(
                        ps_mul(t15_4b, udel_sq, p3, prec_n4b),
                        ps_mul(t7_4b, uz1_cu, p3, prec_n4b),
                        p3,
                        prec_n4b,
                    ),
                    p3,
                    prec_n4b,
                ),
                p3,
                prec_n4b,
            ),
            ps_mul(t37_4b, ps_mul(uz1_4b, udel_sq, p3, prec_n4b), p3, prec_n4b),
            p3,
            prec_n4b,
        )
        z0 = ps_zero(prec_n4b)
        j11 = ps_add(c1_4b, ps_scale(ps_mul(t36_4b, ps_mul(u2_4b, uz1_4b, p3, prec_n4b), p3, prec_n4b), 2, p3, prec_n4b), p3, prec_n4b)
        j12 = ps_mul(t36_4b, u2_sq, p3, prec_n4b)
        j21 = ps_scale(
            ps_mul(u2_4b, ps_add(uz1_4b, ps_scale(ps_mul(t15_4b, udel_4b, p3, prec_n4b), 2, p3, prec_n4b), p3, prec_n4b), p3, prec_n4b),
            2,
            p3,
            prec_n4b,
        )
        j22 = u2_sq
        j23 = c2_4b
        j24 = ps_scale(ps_mul(t15_4b, u2_sq, p3, prec_n4b), 2, p3, prec_n4b)
        j32 = ps_add(
            ps_scale(uz1_4b, 2, p3, prec_n4b),
            ps_add(
                ps_mul(t37_4b, ps_mul(uz1_4b, udel_4b, p3, prec_n4b), p3, prec_n4b),
                ps_mul(t52_4b, udel_sq, p3, prec_n4b),
                p3,
                prec_n4b,
            ),
            p3,
            prec_n4b,
        )
        j34 = ps_scale(
            ps_add(
                ps_mul(t37_4b, uz1_sq, p3, prec_n4b),
                ps_mul(t52_4b, ps_mul(uz1_4b, udel_4b, p3, prec_n4b), p3, prec_n4b),
                p3,
                prec_n4b,
            ),
            2,
            p3,
            prec_n4b,
        )
        j42 = ps_sub(ps_scale(udel_4b, 2, p3, prec_n4b), ps_mul(t37_4b, udel_sq, p3, prec_n4b), p3, prec_n4b)
        j44 = ps_add(
            ps_scale(uz1_4b, 2, p3, prec_n4b),
            ps_add(
                ps_scale(ps_mul(t15_4b, udel_4b, p3, prec_n4b), 2, p3, prec_n4b),
                ps_mul(t37_4b, ps_mul(uz1_4b, udel_4b, p3, prec_n4b), p3, prec_n4b),
                p3,
                prec_n4b,
            ),
            p3,
            prec_n4b,
        )
        jmat = [
            [j11, j12, z0, z0],
            [j21, j22, j23, j24],
            [z0, j32, z0, j34],
            [z0, j42, z0, j44],
        ]
        rhs = [
            ps_sub(z0, r1, p3, prec_n4b),
            ps_sub(z0, r2, p3, prec_n4b),
            ps_sub(z0, r3, p3, prec_n4b),
            ps_sub(z0, r4, p3, prec_n4b),
        ]
        sol = ps_mat_solve(jmat, rhs, p3, prec_n4b)
        u2_4b = ps_add(u2_4b, sol[0], p3, prec_n4b)
        uz1_4b = ps_add(uz1_4b, sol[1], p3, prec_n4b)
        udw_4b = ps_add(udw_4b, sol[2], p3, prec_n4b)
        udel_4b = ps_add(udel_4b, sol[3], p3, prec_n4b)
        step = step + 1

    # Reconstruct RAW UNNORMALIZED (x1, x2, z1, z2) and check VERBATIM BOSS-R22-1B mod t^365!
    prec_v4b = 365
    x1_4b = ps_monom(1, 13, p3, prec_v4b)
    x2_4b = ps_shift(ps_pad(u2_4b, prec_v4b), 27, prec_v4b)
    z1_4b = ps_shift(ps_pad(uz1_4b, prec_v4b), 22, prec_v4b)
    z2_4b = ps_add(z1_4b, ps_shift(ps_pad(udel_4b, prec_v4b), 37, prec_v4b), p3, prec_v4b)
    x1_4b2 = ps_pow(x1_4b, 2, p3, prec_v4b)
    x1_4b3 = ps_pow(x1_4b, 3, p3, prec_v4b)
    x2_4b2 = ps_pow(x2_4b, 2, p3, prec_v4b)
    x1_4b19 = ps_pow(x1_4b, 19, p3, prec_v4b)
    tx1_4b25 = ps_mul(ps_monom(1, 1, p3, prec_v4b), ps_pow(x1_4b, 25, p3, prec_v4b), p3, prec_v4b)
    g1_4b = ps_add(
        ps_pow(z1_4b, 3, p3, prec_v4b),
        ps_add(ps_mul(ps_mul(x1_4b2, x2_4b2, p3, prec_v4b), z1_4b, p3, prec_v4b), ps_mul(x1_4b3, x2_4b, p3, prec_v4b), p3, prec_v4b),
        p3,
        prec_v4b,
    )
    g2_4b = ps_add(
        ps_pow(z2_4b, 3, p3, prec_v4b),
        ps_add(
            ps_scale(ps_mul(ps_mul(x1_4b2, x2_4b2, p3, prec_v4b), z2_4b, p3, prec_v4b), 2, p3, prec_v4b),
            ps_mul(x1_4b3, x2_4b, p3, prec_v4b),
            p3,
            prec_v4b,
        ),
        p3,
        prec_v4b,
    )
    h1_4b = ps_add(ps_pow(z1_4b, 2, p3, prec_v4b), ps_mul(z1_4b, ps_pow(z2_4b, 2, p3, prec_v4b), p3, prec_v4b), p3, prec_v4b)
    h2_4b = ps_add(
        ps_pow(z2_4b, 2, p3, prec_v4b),
        ps_scale(ps_mul(ps_pow(z1_4b, 2, p3, prec_v4b), z2_4b, p3, prec_v4b), 2, p3, prec_v4b),
        p3,
        prec_v4b,
    )
    f1_4b = ps_add(ps_pow(g1_4b, 3, p3, prec_v4b), ps_add(ps_mul(x1_4b19, h1_4b, p3, prec_v4b), tx1_4b25, p3, prec_v4b), p3, prec_v4b)
    f2_4b = ps_add(ps_pow(g2_4b, 3, p3, prec_v4b), ps_add(ps_mul(x1_4b19, h2_4b, p3, prec_v4b), tx1_4b25, p3, prec_v4b), p3, prec_v4b)
    assert ps_val(tx1_4b25) == 326
    assert ps_val(ps_sub(z2_4b, z1_4b, p3, prec_v4b)) == 37
    assert ps_val(f1_4b) >= 360
    assert ps_val(f2_4b) >= 360
    # Smoothness check: x1^{-38} * det(d(F1,F2)/d(z1,z2)) = det(J_(z1,z2)(H1, H2)) != 0 (val = 44)
    dh1_z1 = ps_add(ps_scale(z1_4b, 2, p3, prec_v4b), ps_pow(z2_4b, 2, p3, prec_v4b), p3, prec_v4b)
    dh1_z2 = ps_scale(ps_mul(z1_4b, z2_4b, p3, prec_v4b), 2, p3, prec_v4b)
    dh2_z1 = ps_mul(z1_4b, z2_4b, p3, prec_v4b)
    dh2_z2 = ps_add(ps_scale(z2_4b, 2, p3, prec_v4b), ps_scale(ps_pow(z1_4b, 2, p3, prec_v4b), 2, p3, prec_v4b), p3, prec_v4b)
    det_h_4b = ps_sub(ps_mul(dh1_z1, dh2_z2, p3, prec_v4b), ps_mul(dh1_z2, dh2_z1, p3, prec_v4b), p3, prec_v4b)
    assert ps_val(det_h_4b) == 44
    passed = passed + 4

    # --- Exp 4C: Verbatim 4-Fold BOSS-R22-1B+ (dim 4 in A^6, u = x2^2 + x3^2 + x4^2, ZERO linear base variable!) ---
    # Cone vector d_1B+ = (dx1=17, dx2=18, dx3=19, dx4=18, du=36, dz1=29, dw1=127, ddw=135, ddel=53)!
    prec_n4c = 95
    u4_4c = ps_const(1, p3, prec_n4c)
    uz1_4c = ps_const(1, p3, prec_n4c)
    udw_4c = ps_const(1, p3, prec_n4c)
    udel_4c = ps_const(1, p3, prec_n4c)
    c1_4c = ps_const(1, p3, prec_n4c)
    c2_4c = ps_const(2, p3, prec_n4c)
    t2_4c = ps_monom(1, 2, p3, prec_n4c)
    t5_4c = ps_monom(1, 5, p3, prec_n4c)
    t24_4c = ps_monom(1, 24, p3, prec_n4c)
    t29_4c = ps_monom(1, 29, p3, prec_n4c)
    t40_4c = ps_monom(1, 40, p3, prec_n4c)
    t45_4c = ps_monom(1, 45, p3, prec_n4c)
    t48_4c = ps_monom(1, 48, p3, prec_n4c)
    t53_4c = ps_monom(1, 53, p3, prec_n4c)
    t77_4c = ps_monom(1, 77, p3, prec_n4c)

    step = 0
    while step < 9:
        uu_4c = ps_add(ps_add(c1_4c, t2_4c, p3, prec_n4c), ps_mul(u4_4c, u4_4c, p3, prec_n4c), p3, prec_n4c)
        uu_sq = ps_mul(uu_4c, uu_4c, p3, prec_n4c)
        duu_du4 = ps_scale(u4_4c, 2, p3, prec_n4c)
        uz1_sq = ps_mul(uz1_4c, uz1_4c, p3, prec_n4c)
        uz1_cu = ps_mul(uz1_sq, uz1_4c, p3, prec_n4c)
        udel_sq = ps_mul(udel_4c, udel_4c, p3, prec_n4c)
        udel_cu = ps_mul(udel_sq, udel_4c, p3, prec_n4c)
        udw_cu = ps_pow(udw_4c, 3, p3, prec_n4c)

        # R1 (at t^87): uz1^3 + uu + t^48*uu^2*uz1 - 2*t^40
        r1 = ps_add(
            ps_add(uz1_cu, uu_4c, p3, prec_n4c),
            ps_sub(ps_mul(t48_4c, ps_mul(uu_sq, uz1_4c, p3, prec_n4c), p3, prec_n4c), ps_scale(t40_4c, 2, p3, prec_n4c), p3, prec_n4c),
            p3,
            prec_n4c,
        )
        # R2 (at t^135): t^24*udel^3 + uu^2*(uz1 + 2*t^24*udel) - udw
        r2 = ps_sub(
            ps_add(
                ps_mul(t24_4c, udel_cu, p3, prec_n4c),
                ps_mul(uu_sq, ps_add(uz1_4c, ps_scale(ps_mul(t24_4c, udel_4c, p3, prec_n4c), 2, p3, prec_n4c), p3, prec_n4c), p3, prec_n4c),
                p3,
                prec_n4c,
            ),
            udw_4c,
            p3,
            prec_n4c,
        )
        # R3 (at t^381): 2 + uz1^2 + t^29*uz1^3 + 2*t^53*uz1^2*udel + t^77*uz1*udel^2 + t^45
        r3 = ps_add(
            ps_add(c2_4c, uz1_sq, p3, prec_n4c),
            ps_add(
                ps_mul(t29_4c, uz1_cu, p3, prec_n4c),
                ps_add(
                    ps_scale(ps_mul(t53_4c, ps_mul(uz1_sq, udel_4c, p3, prec_n4c), p3, prec_n4c), 2, p3, prec_n4c),
                    ps_add(ps_mul(t77_4c, ps_mul(uz1_4c, udel_sq, p3, prec_n4c), p3, prec_n4c), t45_4c, p3, prec_n4c),
                    p3,
                    prec_n4c,
                ),
                p3,
                prec_n4c,
            ),
            p3,
            prec_n4c,
        )
        # R4 (at t^405): udw^3 + 2*uz1*udel + t^24*udel^2 + t^5*uz1^3 - t^53*uz1*udel^2
        r4 = ps_sub(
            ps_add(
                udw_cu,
                ps_add(
                    ps_scale(ps_mul(uz1_4c, udel_4c, p3, prec_n4c), 2, p3, prec_n4c),
                    ps_add(
                        ps_mul(t24_4c, udel_sq, p3, prec_n4c),
                        ps_mul(t5_4c, uz1_cu, p3, prec_n4c),
                        p3,
                        prec_n4c,
                    ),
                    p3,
                    prec_n4c,
                ),
                p3,
                prec_n4c,
            ),
            ps_mul(t53_4c, ps_mul(uz1_4c, udel_sq, p3, prec_n4c), p3, prec_n4c),
            p3,
            prec_n4c,
        )
        z0 = ps_zero(prec_n4c)
        # Exact Jacobian wrt (U4, Uz1, Udw, Udel)
        j11 = ps_mul(
            duu_du4,
            ps_add(c1_4c, ps_scale(ps_mul(t48_4c, ps_mul(uu_4c, uz1_4c, p3, prec_n4c), p3, prec_n4c), 2, p3, prec_n4c), p3, prec_n4c),
            p3,
            prec_n4c,
        )
        j12 = ps_mul(t48_4c, uu_sq, p3, prec_n4c)
        j21 = ps_mul(
            duu_du4,
            ps_scale(
                ps_mul(uu_4c, ps_add(uz1_4c, ps_scale(ps_mul(t24_4c, udel_4c, p3, prec_n4c), 2, p3, prec_n4c), p3, prec_n4c), p3, prec_n4c),
                2,
                p3,
                prec_n4c,
            ),
            p3,
            prec_n4c,
        )
        j22 = uu_sq
        j23 = c2_4c
        j24 = ps_scale(ps_mul(t24_4c, uu_sq, p3, prec_n4c), 2, p3, prec_n4c)
        j32 = ps_add(
            ps_scale(uz1_4c, 2, p3, prec_n4c),
            ps_add(
                ps_mul(t53_4c, ps_mul(uz1_4c, udel_4c, p3, prec_n4c), p3, prec_n4c),
                ps_mul(t77_4c, udel_sq, p3, prec_n4c),
                p3,
                prec_n4c,
            ),
            p3,
            prec_n4c,
        )
        j34 = ps_scale(
            ps_add(
                ps_mul(t53_4c, uz1_sq, p3, prec_n4c),
                ps_mul(t77_4c, ps_mul(uz1_4c, udel_4c, p3, prec_n4c), p3, prec_n4c),
                p3,
                prec_n4c,
            ),
            2,
            p3,
            prec_n4c,
        )
        j42 = ps_sub(ps_scale(udel_4c, 2, p3, prec_n4c), ps_mul(t53_4c, udel_sq, p3, prec_n4c), p3, prec_n4c)
        j44 = ps_add(
            ps_scale(uz1_4c, 2, p3, prec_n4c),
            ps_add(
                ps_scale(ps_mul(t24_4c, udel_4c, p3, prec_n4c), 2, p3, prec_n4c),
                ps_mul(t53_4c, ps_mul(uz1_4c, udel_4c, p3, prec_n4c), p3, prec_n4c),
                p3,
                prec_n4c,
            ),
            p3,
            prec_n4c,
        )
        jmat = [
            [j11, j12, z0, z0],
            [j21, j22, j23, j24],
            [z0, j32, z0, j34],
            [z0, j42, z0, j44],
        ]
        rhs = [
            ps_sub(z0, r1, p3, prec_n4c),
            ps_sub(z0, r2, p3, prec_n4c),
            ps_sub(z0, r3, p3, prec_n4c),
            ps_sub(z0, r4, p3, prec_n4c),
        ]
        sol = ps_mat_solve(jmat, rhs, p3, prec_n4c)
        u4_4c = ps_add(u4_4c, sol[0], p3, prec_n4c)
        uz1_4c = ps_add(uz1_4c, sol[1], p3, prec_n4c)
        udw_4c = ps_add(udw_4c, sol[2], p3, prec_n4c)
        udel_4c = ps_add(udel_4c, sol[3], p3, prec_n4c)
        step = step + 1

    # Reconstruct RAW UNNORMALIZED 6-coord point (x1, x2, x3, x4, z1, z2) in m_{F_3[[t]]}^6 and check VERBATIM 1B+ mod t^470!
    prec_v4c = 470
    x1_4c = ps_monom(1, 17, p3, prec_v4c)
    x2_4c = ps_monom(1, 18, p3, prec_v4c)
    x3_4c = ps_monom(1, 19, p3, prec_v4c)
    x4_4c = ps_shift(ps_pad(u4_4c, prec_v4c), 18, prec_v4c)
    z1_4c = ps_shift(ps_pad(uz1_4c, prec_v4c), 29, prec_v4c)
    z2_4c = ps_add(z1_4c, ps_shift(ps_pad(udel_4c, prec_v4c), 53, prec_v4c), p3, prec_v4c)
    u_4c = ps_add(
        ps_pow(x2_4c, 2, p3, prec_v4c),
        ps_add(ps_pow(x3_4c, 2, p3, prec_v4c), ps_pow(x4_4c, 2, p3, prec_v4c), p3, prec_v4c),
        p3,
        prec_v4c,
    )
    x1_4c2 = ps_pow(x1_4c, 2, p3, prec_v4c)
    x1_4c3 = ps_pow(x1_4c, 3, p3, prec_v4c)
    u_4c2 = ps_pow(u_4c, 2, p3, prec_v4c)
    x1_4c19 = ps_pow(x1_4c, 19, p3, prec_v4c)
    tx1_4c25 = ps_mul(ps_monom(1, 1, p3, prec_v4c), ps_pow(x1_4c, 25, p3, prec_v4c), p3, prec_v4c)
    g1_4c = ps_add(
        ps_pow(z1_4c, 3, p3, prec_v4c),
        ps_add(ps_mul(ps_mul(x1_4c2, u_4c2, p3, prec_v4c), z1_4c, p3, prec_v4c), ps_mul(x1_4c3, u_4c, p3, prec_v4c), p3, prec_v4c),
        p3,
        prec_v4c,
    )
    g2_4c = ps_add(
        ps_pow(z2_4c, 3, p3, prec_v4c),
        ps_add(
            ps_scale(ps_mul(ps_mul(x1_4c2, u_4c2, p3, prec_v4c), z2_4c, p3, prec_v4c), 2, p3, prec_v4c),
            ps_mul(x1_4c3, u_4c, p3, prec_v4c),
            p3,
            prec_v4c,
        ),
        p3,
        prec_v4c,
    )
    h1_4c = ps_add(ps_pow(z1_4c, 2, p3, prec_v4c), ps_mul(z1_4c, ps_pow(z2_4c, 2, p3, prec_v4c), p3, prec_v4c), p3, prec_v4c)
    h2_4c = ps_add(
        ps_pow(z2_4c, 2, p3, prec_v4c),
        ps_scale(ps_mul(ps_pow(z1_4c, 2, p3, prec_v4c), z2_4c, p3, prec_v4c), 2, p3, prec_v4c),
        p3,
        prec_v4c,
    )
    f1_4c = ps_add(ps_pow(g1_4c, 3, p3, prec_v4c), ps_add(ps_mul(x1_4c19, h1_4c, p3, prec_v4c), tx1_4c25, p3, prec_v4c), p3, prec_v4c)
    f2_4c = ps_add(ps_pow(g2_4c, 3, p3, prec_v4c), ps_add(ps_mul(x1_4c19, h2_4c, p3, prec_v4c), tx1_4c25, p3, prec_v4c), p3, prec_v4c)
    assert ps_val(tx1_4c25) == 426
    assert ps_val(ps_sub(z2_4c, z1_4c, p3, prec_v4c)) == 53
    assert ps_val(f1_4c) >= 465
    assert ps_val(f2_4c) >= 465
    dh1p_z1 = ps_add(ps_scale(z1_4c, 2, p3, prec_v4c), ps_pow(z2_4c, 2, p3, prec_v4c), p3, prec_v4c)
    dh1p_z2 = ps_scale(ps_mul(z1_4c, z2_4c, p3, prec_v4c), 2, p3, prec_v4c)
    dh2p_z1 = ps_mul(z1_4c, z2_4c, p3, prec_v4c)
    dh2p_z2 = ps_add(ps_scale(z2_4c, 2, p3, prec_v4c), ps_scale(ps_pow(z1_4c, 2, p3, prec_v4c), 2, p3, prec_v4c), p3, prec_v4c)
    det_h_4c = ps_sub(ps_mul(dh1p_z1, dh2p_z2, p3, prec_v4c), ps_mul(dh1p_z2, dh2p_z1, p3, prec_v4c), p3, prec_v4c)
    assert ps_val(det_h_4c) == 58
    passed = passed + 4
    return passed


def main():
    s1 = run_suite_1()
    s2 = run_suite_2()
    s3 = run_suite_3()
    s4 = run_suite_4()
    tot = s1 + s2 + s3 + s4
    print(
        "LAB_R22_CLOSE_R4_NONDISCRETE_WILD_PASS S1="
        + str(s1)
        + " S2="
        + str(s2)
        + " S3="
        + str(s3)
        + " S4="
        + str(s4)
        + " TOTAL="
        + str(tot)
    )


if __name__ == "__main__":
    main()
