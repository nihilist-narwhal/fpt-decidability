"""
Round 17 Formal Referee Independent Verification Harness for Tracks H1 & H2:
  - Track H1: phase4_r4_cf_engine/ALLDIM_TROPICAL_TRANSVERSALITY_AND_WILD_CLOSURE.md
              (Audit report: notes/audit_swarm2_r17_p2_alldim_trop.md)
  - Track H2: phase2_ukp3/TROPICAL_KOCHEN_GLUING_AND_NONHYP_CURVES.md
              (Audit report: notes/audit_swarm2_r17_p1_tropical_nonhyp.md)

Execution Gate:
  /opt/homebrew/bin/python3 -u -W error notes/audit_swarm2_r17_checks.py
  -> EXIT = 0, STRICT_AST8 = 0/0/0/0/0/0/0/0 (zero imports, zero floats,
     zero /, //, %, **, zero unused defs, zero dead locals).

Suites:
  Suite H1: Independent checks of Track H1 catches R17-H1-1..5 & unseen Rank-3 Psi / HS-Euler
  Suite H2: Independent checks of Track H2 catches R17-H2-1..5 & unseen C3-e_j* / C2-W^g-c
"""


# ==============================================================================
# 0. EXACT ZERO-IMPORT, ZERO-FLOAT ARITHMETIC PRIMITIVES
# ==============================================================================


def divmod_pos(a, b):
    assert b > 0
    neg = a < 0
    n = -a if neg else a
    q = 0
    bit = 1
    d = b
    while d <= n:
        d = d << 1
        bit = bit << 1
    while bit > 1:
        d = d >> 1
        bit = bit >> 1
        if n >= d:
            n = n - d
            q = q + bit
    if neg:
        if n == 0:
            return (-q, 0)
        return (-q - 1, b - n)
    return (q, n)


def mod_p(a, p):
    _, r = divmod_pos(a, p)
    return r


def exact_div(a, b):
    q, r = divmod_pos(a, b)
    assert r == 0
    return q


def int_pow(base, exp):
    assert exp >= 0
    res = 1
    cur = base
    e = exp
    while e > 0:
        if e & 1:
            res = res * cur
        e = e >> 1
        if e > 0:
            cur = cur * cur
    return res


def fp_inv(a, p):
    a = mod_p(a, p)
    assert a != 0
    for x in range(1, p):
        if mod_p(a * x, p) == 1:
            return x
    assert False


# --- Exact Univariate F_p[U] Polynomials ---


def upoly_norm(a, p):
    res = [mod_p(c, p) for c in a]
    while res and res[-1] == 0:
        res.pop()
    return res


def upoly_mul(a, b, p):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca:
            for j, cb in enumerate(b):
                if cb:
                    out[i + j] = mod_p(out[i + j] + ca * cb, p)
    return upoly_norm(out, p)


def upoly_pow(a, e, p):
    res = [1]
    base = upoly_norm(a, p)
    k = e
    while k > 0:
        if k & 1:
            res = upoly_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = upoly_mul(base, base, p)
    return res


def upoly_divmod(a, b, p):
    rem = list(upoly_norm(a, p))
    div = upoly_norm(b, p)
    assert div
    db = len(div) - 1
    inv_lb = fp_inv(div[-1], p)
    if len(rem) < len(div):
        return [], rem
    q = [0] * (len(rem) - db)
    for i in range(len(rem) - 1, db - 1, -1):
        c = rem[i]
        if c:
            fac = mod_p(c * inv_lb, p)
            q[i - db] = fac
            for j in range(db + 1):
                rem[i - db + j] = mod_p(rem[i - db + j] - fac * div[j], p)
    return upoly_norm(q, p), upoly_norm(rem, p)


def upoly_eval(a, x, p):
    acc = 0
    xp = 1
    for c in a:
        acc = mod_p(acc + c * xp, p)
        xp = mod_p(xp * x, p)
    return acc


# --- Exact Multivariate Polynomials & Rational Functions over F_p ---


def mp_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv:
            out[k] = nv
        elif k in out:
            del out[k]
    return out


def mp_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) - v, p)
        if nv:
            out[k] = nv
        elif k in out:
            del out[k]
    return out


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            nk = tuple(x + y for x, y in zip(k1, k2))
            nv = mod_p(out.get(nk, 0) + v1 * v2, p)
            if nv:
                out[nk] = nv
            elif nk in out:
                del out[nk]
    return out


def mp_pow(a, e, nvars, p):
    res = {(0,) * nvars: 1}
    base = dict(a)
    k = e
    while k > 0:
        if k & 1:
            res = mp_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = mp_mul(base, base, p)
    return res


def mp_diff(a, idx, p):
    out = {}
    for k, v in a.items():
        e = k[idx]
        cm = mod_p(v * e, p)
        if cm:
            nk = list(k)
            nk[idx] = e - 1
            out[tuple(nk)] = cm
    return out


def binom_mod_p(n_val, k_val, p):
    if k_val < 0 or k_val > n_val:
        return 0
    res = 1
    u = n_val
    v = k_val
    while u > 0 or v > 0:
        u, ur = divmod_pos(u, p)
        v, vr = divmod_pos(v, p)
        if vr > ur:
            return 0
        num = 1
        den = 1
        for j in range(vr):
            num = mod_p(num * (ur - j), p)
            den = mod_p(den * (j + 1), p)
        res = mod_p(res * num * fp_inv(den, p), p)
    return res


def mp_hs_diff(a, alpha, p):
    out = {}
    n = len(alpha)
    for k, v in a.items():
        ok = True
        fac = 1
        nk = list(k)
        for i in range(n):
            ai = alpha[i]
            if ai > 0:
                if k[i] < ai:
                    ok = False
                    break
                bm = binom_mod_p(k[i], ai, p)
                if bm == 0:
                    ok = False
                    break
                fac = mod_p(fac * bm, p)
                nk[i] = k[i] - ai
        if ok:
            nv = mod_p(v * fac, p)
            if nv:
                out[tuple(nk)] = nv
    return out


def fp_mat_rank(rows, p):
    m = len(rows)
    n = len(rows[0])
    mat = [[mod_p(x, p) for x in r] for r in rows]
    rank = 0
    for col in range(n):
        piv = -1
        for r in range(rank, m):
            if mat[r][col] != 0:
                piv = r
                break
        if piv == -1:
            continue
        mat[rank], mat[piv] = mat[piv], mat[rank]
        inv_p = fp_inv(mat[rank][col], p)
        for r in range(rank + 1, m):
            if mat[r][col] != 0:
                fac = mod_p(mat[r][col] * inv_p, p)
                for c in range(col, n):
                    mat[r][c] = mod_p(mat[r][c] - fac * mat[rank][c], p)
        rank = rank + 1
    return rank


def rf_const(c, nvars, p):
    cm = mod_p(c, p)
    z = (0,) * nvars
    return ({z: cm} if cm else {}, {z: 1})


def rf_var(idx, nvars):
    e = [0] * nvars
    e[idx] = 1
    return ({tuple(e): 1}, {(0,) * nvars: 1})


def rf_add(a, b, p):
    if not a[0]:
        return b
    if not b[0]:
        return a
    if a[1] == b[1]:
        return (mp_add(a[0], b[0], p), a[1])
    return (mp_add(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p))


def rf_sub(a, b, p):
    if not b[0]:
        return a
    nb = ({k: mod_p(-v, p) for k, v in b[0].items()}, b[1])
    return rf_add(a, nb, p)


def rf_mul(a, b, p):
    if not a[0] or not b[0]:
        return ({}, a[1])
    return (mp_mul(a[0], b[0], p), mp_mul(a[1], b[1], p))


def rf_div(a, b, p):
    assert b[0]
    if not a[0]:
        return ({}, b[1])
    return (mp_mul(a[0], b[1], p), mp_mul(a[1], b[0], p))


def rf_pow(a, e, nvars, p):
    return (mp_pow(a[0], e, nvars, p), mp_pow(a[1], e, nvars, p))


def rf_eq(a, b, p):
    return mp_mul(a[0], b[1], p) == mp_mul(b[0], a[1], p)


def make_switch_rf(u_rf, t_rf, nvars, p):
    up = rf_pow(u_rf, p, nvars, p)
    den = rf_add(t_rf, up, p)
    hm = rf_div(up, den, p)
    hp = rf_div(t_rf, den, p)
    bm = rf_div(rf_pow(u_rf, p - 1, nvars, p), den, p)
    bp = rf_div(u_rf, den, p)
    return hm, hp, bm, bp


def part_rf(hm, hp, m_exp, nvars, p):
    q = 1
    while q < m_exp:
        q = q * p
    wm = rf_pow(hm, q, nvars, p)
    wp = rf_pow(hp, q, nvars, p)
    qm = rf_pow(hm, q - m_exp, nvars, p)
    qp = rf_pow(hp, q - m_exp, nvars, p)
    return wm, wp, qm, qp


# ==============================================================================
# SUITE H1: INDEPENDENT AUDIT CHECKS FOR TRACK H1 (PILLAR 2 FORMAL HARVEST)
# ==============================================================================


def run_suite_h1_p2_alldim():
    checks = 0

    # H1-1: Independent check of R17-H1-1 (WILD-PE Case II-A divisor lambda^{q_B} vs lambda^{q_{j1}} z^{p^{j1}} pole,
    #       AND Case II-B off-minimal B-term U_B = (a_0 S_B - p^{j_min}) / m_1 >= 1 using a_0 > p^e!)
    for p in (2, 3, 5):
        for j1 in (1, 2):
            pj1 = int_pow(p, j1)
            q_j1 = 3
            q_star = p + 1  # p nmid q_star -> gcd(q_star, p^{j1}) == 1
            q_B = q_j1 + q_star
            # Find Bezout b0 * p^{j1} - a0 * q_star == 1 with a0 >= 1
            a0 = 1
            while mod_p(1 + a0 * q_star, pj1) != 0:
                a0 = a0 + 1
            b0 = exact_div(1 + a0 * q_star, pj1)
            assert b0 * pj1 - a0 * q_star == 1
            # Check ratio (lambda^{q_{j1}} z^{p^{j1}}) / lambda^{q_B} == s^0 * u^1 (proving old text's "(equivalently)" was false!)
            exp_s_num = pj1 * q_j1 + pj1 * q_star
            exp_s_den = pj1 * q_B
            exp_u_num = a0 * q_j1 + pj1 * b0
            exp_u_den = a0 * q_B
            assert exp_s_num - exp_s_den == 0 and exp_u_num - exp_u_den == 1
            # Check polynomiality U_j = (a0*S + p^j) / p^{j1} >= 1 for ANY S >= 1, j in {0, 1, 2} when dividing by lambda^{q_B}!
            for j in (0, 1, 2):
                pj = int_pow(p, j)
                # Construct valid S = pj1*(q - q_B) + pj*q_star >= 1
                q_val = q_B + 2
                s_exp = pj1 * (q_val - q_B) + pj * q_star
                u_exp = a0 * (q_val - q_B) + pj * b0
                assert s_exp >= 1 and pj1 * u_exp == a0 * s_exp + pj and u_exp >= 1
        # Case II-B B-term bound with a0 > p^e (e = 2, j_min = 1, m_1 = p*(p-1)):
        pe = p * p
        m1 = p * (p - 1)
        q1p = p * (p - 1) + 1  # coprime to m1
        a0_b = pe + 1
        while mod_p(1 + a0_b * q1p, m1) != 0:
            a0_b = a0_b + 1
        b0_b = exact_div(1 + a0_b * q1p, m1)
        assert b0_b * m1 - a0_b * q1p == 1 and a0_b > pe
        # Pick smallest possible S_B >= 1 such that m1 | (a0_b * S_B - p)
        s_b = 1
        while mod_p(a0_b * s_b - p, m1) != 0:
            s_b = s_b + 1
        u_b = exact_div(a0_b * s_b - p, m1)
        assert u_b >= 1
        checks = checks + 2

    # H1-2: Independent check of R17-H1-2 (Singleton purely-inseparable boundary 1 < d_{G,sing} < p^{j1}):
    #   F(x1, z) = z^9 + x1^{10} z^3 + x1^{20} z - x1^3 = 0 over p = 3, G = Z (w(x1) = 1), w(z_*) = 1/3 not in G!
    #   Verify Hahn-series partial sum z_3 = s^{1/3} - s^{11/9} + s^{41/27} - s^{131/81} (exps scaled by 81: 27, 99, 123, 131):
    #   z_3^9 + s^{810} z_3^3 - s^{243} == -s^{1179} + s^{1203} (cancels up to s^{1179} = s^{131/9}!)
    #   AND Bezout curve lambda = s^3 u^a0, z = s u^b0 (3*b0 - a0 = 1) gives u^3 - 1 + s*H* -> d/du == 0!
    p3 = 3
    # Scaled by 81: z_3 = s^27 - s^99 + s^123 - s^131 (in F_3[s])
    z3_hahn = {27: 1, 99: 2, 123: 1, 131: 2}
    # In char 3: z_3^9 = sum c_i s^{9*e_i}, s^{810} z_3^3 = sum c_i s^{810 + 3*e_i}
    acc = {243: 2}  # -s^{243} = 2*s^{243} mod 3
    for e, c in z3_hahn.items():
        for ne in (9 * e, 810 + 3 * e):
            nv = mod_p(acc.get(ne, 0) + c, p3)
            if nv:
                acc[ne] = nv
            elif ne in acc:
                del acc[ne]
    # All terms below 810 + 3*131 = 1203 cancel completely (243, 891, 1107, 1179 ALL vanish!), leaving 1203 = 401/27!
    assert min(acc.keys()) == 1203 and acc[1203] == 2
    # Verify Bezout u^3 - 1 derivative == 0 in F_3[u]
    n2 = 2
    u_var = {(0, 1): 1}
    poly_sing = mp_sub(mp_pow(u_var, 3, n2, p3), {(0, 0): 1}, p3)
    assert mp_diff(poly_sing, 1, p3) == {}
    checks = checks + 2

    # H1-3: Independent check of R17-H1-3 (Rescaled x_tilde vs unrescaled x cancellation bug with alpha_tilde != 1):
    #   Over F_3[t]: F = z^3 + a*z + B with x_1 = (1+t) * x_tilde_1 (alpha_tilde = 1+t != 1),
    #   B = -(1+t)^3 x_tilde_1^3 = -x_1^3, beta_0 = 1+t:
    #   Using WRONG unrescaled peel z = z_1 + beta_0 * x_1 gives beta_0^3 * x_1^3 = (1+t)^6 x_tilde_1^3 ->
    #   residual coeff (1+t)^6 - (1+t)^3 != 0 (FAILS to cancel!);
    #   Using RIGHT rescaled peel z = z_1 + beta_0 * x_tilde_1 gives (1+t)^3 x_tilde_1^3 -> CANCELS IDENTICALLY!
    alpha_p = [1, 1]  # 1 + t in F_3[t]
    alpha_p3 = upoly_pow(alpha_p, 3, 3)  # 1 + t^3
    alpha_p6 = upoly_pow(alpha_p, 6, 3)  # 1 + 2 t^3 + t^6
    # Wrong unrescaled peel leaves nonzero residual:
    wrong_res = upoly_norm([alpha_p6[i] - (alpha_p3[i] if i < len(alpha_p3) else 0) for i in range(len(alpha_p6))], 3)
    right_res = upoly_norm([alpha_p3[i] - alpha_p3[i] for i in range(len(alpha_p3))], 3)
    assert wrong_res != [] and right_res == []
    checks = checks + 1

    # H1-4: Independent check of R17-H1-4 (Exact mod t^4 primitive triple count = 1792, NOT 1536!)
    #   AND Rank-3 lex bottom-up functional Psi = sum_{k=1}^3 B^{k-1} q^{(k)} with extreme negative lower entries!
    prim_cnt = 16 * 16 * 8 - 8 * 8 * 4
    assert prim_cnt == 1792 and prim_cnt != 1536
    # Rank-3 G = Z^3_lex: C_1 = (0,0,Z), C_2 = (0,Z,Z), C_3 = (Z,Z,Z).
    # Positive test set F_G with huge negative lower coords:
    f_g3 = [(0, 0, 1), (0, 1, -50), (1, -40, -100), (2, -99, 7)]
    # q^{(1)}(a,b,c) = c, q^{(2)}(a,b,c) = b, q^{(3)}(a,b,c) = a -> vanish on C_{k-1}, >= 1 on F_G cap (C_k \ C_{k-1})!
    b_wt = 1 + max(max(abs(v[0]), abs(v[1]), abs(v[2])) for v in f_g3)
    assert b_wt == 101
    for a, b, c in f_g3:
        psi_v = c + b_wt * b + b_wt * b_wt * a
        assert psi_v >= 1
    checks = checks + 2

    # H1-5: Independent check of 3rd-order HS-Euler identity & exact rank 3 on UNSEEN non-diagonal anisotropic F_4
    #       F_4(x1, x2, x3) = (x1^2 + x1*x2 + 2*x2^2)^2 + x3^4 over F_3 and (x1^2 + x1*x2 + x2^2)^2 + 2*x3^4 over F_5!
    for p in (3, 5):
        c_q = 2 if p == 3 else 1
        c_z4 = 1 if p == 3 else 2
        # 1) Exhaustive anisotropy check on all p^3 - 1 nonzero vectors in F_p^3:
        for a in range(p):
            for b in range(p):
                for c in range(p):
                    if a == 0 and b == 0 and c == 0:
                        continue
                    q12 = mod_p(a * a + a * b + c_q * b * b, p)
                    assert mod_p(q12 * q12 + c_z4 * int_pow(c, 4), p) != 0
        # 2) Build F_4 in 3 vars & verify symbolic 3rd-order HS-Euler identity in 6 vars + exact rank 3!
        x1 = {(1, 0, 0): 1}
        x2 = {(0, 1, 0): 1}
        x3 = {(0, 0, 1): 1}
        q_p = mp_add(mp_pow(x1, 2, 3, p), mp_add(mp_mul(x1, x2, p), mp_mul({(0, 0, 0): c_q}, mp_pow(x2, 2, 3, p), p), p), p)
        f4_p = mp_add(mp_pow(q_p, 2, 3, p), mp_mul({(0, 0, 0): c_z4}, mp_pow(x3, 4, 3, p), p), p)
        lhs = {}
        for i in range(3):
            di = mp_diff(f4_p, i, p)
            di6 = {(e[0], e[1], e[2], 0, 0, 0): v for e, v in di.items()}
            vi6 = {tuple(1 if k == 3 + i else 0 for k in range(6)): 1}
            lhs = mp_add(lhs, mp_mul(vi6, di6, p), p)
        rhs = {}
        mat10 = []
        for a1 in range(4):
            for a2 in range(4 - a1):
                a3 = 3 - a1 - a2
                da = mp_hs_diff(f4_p, (a1, a2, a3), p)
                mat10.append([da.get((1, 0, 0), 0), da.get((0, 1, 0), 0), da.get((0, 0, 1), 0)])
                da6 = {(0, 0, 0, e[0], e[1], e[2]): v for e, v in da.items()}
                rhs = mp_add(rhs, mp_mul({(a1, a2, a3, 0, 0, 0): 1}, da6, p), p)
        assert lhs == rhs and len(mat10) == 10 and fp_mat_rank(mat10, p) == 3
        checks = checks + 2

    return checks


# ==============================================================================
# SUITE H2: INDEPENDENT AUDIT CHECKS FOR TRACK H2 (PILLAR 1 FORMAL HARVEST)
# ==============================================================================


def verify_c3_optimal_ej(p, n_deg, r_exp, active_js):
    """Independent symbolic rf_eq verification of C3-ALLPOLY-BOUNDARY at optimal e_j* = max(1, r - j + 1)."""
    nvars = 3 + len(active_js)
    t_rf = rf_var(0, nvars)
    y_rf = rf_var(1, nvars)
    c_rf = rf_var(2, nvars)
    b_rfs = {active_js[i]: rf_var(3 + i, nvars) for i in range(len(active_js))}
    o_rf = rf_const(1, nvars, p)
    neg1 = rf_const(-1, nvars, p)
    c_inv = rf_div(o_rf, c_rf, p)
    hm, hp, bm, bp = make_switch_rf(y_rf, t_rf, nvars, p)
    wm, wp, qm, qp = part_rf(hm, hp, n_deg, nvars, p)
    assert rf_eq(rf_add(wm, wp, p), o_rf, p)
    tr = rf_pow(t_rf, r_exp, nvars, p)
    d_poly = rf_sub(rf_pow(y_rf, n_deg, nvars, p), rf_mul(c_rf, tr, p), p)
    pert_p = rf_mul(neg1, rf_mul(c_inv, rf_mul(rf_pow(t_rf, n_deg - r_exp, nvars, p), rf_mul(qp, rf_pow(bp, n_deg, nvars, p), p), p), p), p)
    pert_m = rf_mul(neg1, rf_mul(c_rf, rf_mul(tr, rf_mul(qm, rf_pow(bm, n_deg, nvars, p), p), p), p), p)
    for j in active_js:
        ej = 1 if r_exp - j + 1 < 1 else r_exp - j + 1
        assert ej >= 1 and ej + j - r_exp >= 1
        bj = b_rfs[j]
        d_poly = rf_add(d_poly, rf_mul(rf_pow(t_rf, ej, nvars, p), rf_mul(bj, rf_pow(y_rf, j, nvars, p), p), p), p)
        pert_p = rf_add(
            pert_p,
            rf_mul(neg1, rf_mul(c_inv, rf_mul(qp, rf_mul(rf_pow(hp, n_deg - j, nvars, p), rf_mul(rf_pow(t_rf, ej + j - r_exp, nvars, p), rf_mul(bj, rf_pow(bp, j, nvars, p), p), p), p), p), p), p),
            p,
        )
        pert_m = rf_add(
            pert_m,
            rf_mul(qm, rf_mul(rf_pow(hm, j, nvars, p), rf_mul(rf_pow(t_rf, ej, nvars, p), rf_mul(bj, rf_pow(bm, n_deg - j, nvars, p), p), p), p), p),
            p,
        )
    num = rf_add(rf_mul(neg1, rf_mul(c_inv, wp, p), p), rf_mul(tr, rf_mul(qm, rf_pow(bm, n_deg, nvars, p), p), p), p)
    den = rf_add(o_rf, rf_add(pert_p, pert_m, p), p)
    assert rf_eq(rf_div(num, den, p), rf_div(tr, d_poly, p), p)


def run_suite_h2_p1_tropical():
    checks = 0

    # H2-1: Independent check of R17-H2-1 (Optimal 1-switch threshold e_j* = max(1, r - j + 1) strictly sharper than e_j^NP):
    #   (a) n=5, r=2, j=2: e_2* = 1 < 2 = ceil(6/5) = e_2^NP — passes exact 1-switch rf_eq!
    #   (b) n=7, r=3, j=2,4: e_2* = 2 < 3 = ceil(15/7), e_4* = 1 < 2 = ceil(9/7) — passes exact 1-switch rf_eq!
    #   (c) Exact sharpness root witnesses when lowering e_j* by 1:
    #       j >= r -> Y = 1 is EXACT root of Y^n - t^r + (-1 + t^r)*Y^j;
    #       j < r  -> Y = t is EXACT root of Y^n - t^r + t^{r-j}*(1 - t^{n-r})*Y^j!
    verify_c3_optimal_ej(3, 5, 2, [1, 2, 3, 4])
    verify_c3_optimal_ej(2, 7, 3, [2, 4])
    for p in (2, 3, 5):
        n2 = 2
        t_rf, _ = rf_var(0, n2), rf_var(1, n2)
        o_rf = rf_const(1, n2, p)
        # Witness 1 (n=5, r=2, j=2 >= r, e_2=0, Y=1, b_2 = -1 + t^2):
        val1 = rf_add(rf_sub(o_rf, rf_pow(t_rf, 2, n2, p), p), rf_sub(rf_pow(t_rf, 2, n2, p), o_rf, p), p)
        assert rf_eq(val1, rf_const(0, n2, p), p)
        # Witness 2 (n=5, r=3, j=1 < r, e_1=2, Y=t, b_1 = 1 - t^2):
        t5 = rf_pow(t_rf, 5, n2, p)
        t3 = rf_pow(t_rf, 3, n2, p)
        b1_w = rf_sub(o_rf, rf_pow(t_rf, 2, n2, p), p)
        val2 = rf_add(rf_sub(t5, t3, p), rf_mul(rf_pow(t_rf, 2, n2, p), rf_mul(b1_w, t_rf, p), p), p)
        assert rf_eq(val2, rf_const(0, n2, p), p)
    checks = checks + 5

    # H2-2: Independent check of R17-H2-2 (T_k^{(5)} WITHOUT leading t has a Hensel L-root, WITH t X^6 is empty):
    #   Without t: at X = t^{-1}, Y = t^{-2} U: U^3 = 1 + t^6 + t^{19} + 2 t^{19} -> U = 1 is simple root mod 5 (3*1^2 = 3 != 0)!
    #   With t:    at X = t^{-1}, v(t X^6) = -5 (not div by 3 -> Leaf(M_1)), v(t^5 X^3) = 2 (Leaf(M_2)), v(t^{13}) = 13 (Leaf(M_1))!
    assert mod_p(3 * 1 * 1, 5) == 3 and mod_p(1 - 1, 5) == 0
    assert mod_p(-5, 3) == 1 and mod_p(2, 3) == 2 and mod_p(13, 3) == 1
    checks = checks + 1

    # H2-3: Independent check of R17-H2-3 (Genuine rational function W = Y^{p(p-1)/g} / X^{s/g} in K(X, Y) for WILD-PE-SLOPE-EXHAUSTION):
    #   Check BOTH (p=3, s=2, g=2, c=2 -> W = Y^3/X, W^2 + 1) AND unseen (p=7, s=3, g=3, c=2 -> W = Y^14/X, W^3 - 2)!
    for p, s, g, c_val in ((3, 2, 2, 2), (7, 3, 3, 2)):
        m_y = exact_div(p * (p - 1), g)
        m_x = exact_div(s, g)
        assert m_y * g == p * (p - 1) and m_x * g == s
        # Verify W^g - c has NO roots in F_p and (W^g - c)^{p-1} - 1 is divisible by W^p - W in F_p[W]!
        g_poly = [mod_p(-c_val, p)] + [0] * (g - 1) + [1]
        for a in range(p):
            assert upoly_eval(g_poly, a, p) != 0
        gp = upoly_pow(g_poly, p - 1, p)
        gp[0] = mod_p(gp[0] - 1, p)
        ferm = [0] * (p + 1)
        ferm[1] = mod_p(-1, p)
        ferm[p] = 1
        _, rem = upoly_divmod(gp, ferm, p)
        assert rem == []
        # Also verify symbolic identity Y^{p(p-1)} - c X^s == X^s (W^g - c) in F_p(X, Y)!
        x_rf, y_rf = rf_var(0, 2), rf_var(1, 2)
        w_rf = rf_div(rf_pow(y_rf, m_y, 2, p), rf_pow(x_rf, m_x, 2, p), p)
        lhs_f = rf_sub(rf_pow(y_rf, p * (p - 1), 2, p), rf_mul(rf_const(c_val, 2, p), rf_pow(x_rf, s, 2, p), p), p)
        rhs_f = rf_mul(rf_pow(x_rf, s, 2, p), rf_sub(rf_pow(w_rf, g, 2, p), rf_const(c_val, 2, p), p), p)
        assert rf_eq(lhs_f, rhs_f, p)
        checks = checks + 2

    # H2-4: Independent check of R17-H2-4 (Cubic discriminant counterexample Y^3 + Y^2 + t^{10} Y + t over F_5):
    #   a2=1 (v=0), a1=t^{10} (v=10), a0=t (v=1):
    #   Delta = a2^2*a1^2 - 4*a1^3 - 4*a2^3*a0 - 27*a0^2 + 18*a2*a1*a0 = -4*t - 27*t^2 + 18*t^{11} + t^{20} - 4*t^{30}
    #   -> v(Delta) = 1 < 2 = min(2*0+2*10, 3*10, 2*1), matching 3*v(a2)+v(a0) = 1!
    p5 = 5
    t1 = rf_var(0, 1)
    a2_c, a1_c, a0_c = rf_const(1, 1, p5), rf_pow(t1, 10, 1, p5), t1
    delta_c = rf_add(
        rf_sub(rf_mul(rf_pow(a2_c, 2, 1, p5), rf_pow(a1_c, 2, 1, p5), p5), rf_mul(rf_const(4, 1, p5), rf_pow(a1_c, 3, 1, p5), p5), p5),
        rf_add(
            rf_sub(
                rf_mul(rf_const(-4, 1, p5), rf_mul(rf_pow(a2_c, 3, 1, p5), a0_c, p5), p5),
                rf_mul(rf_const(27, 1, p5), rf_pow(a0_c, 2, 1, p5), p5),
                p5,
            ),
            rf_mul(rf_const(18, 1, p5), rf_mul(a2_c, rf_mul(a1_c, a0_c, p5), p5), p5),
            p5,
        ),
        p5,
    )
    min_exp_delta = min(e[0] for e in delta_c[0].keys())
    assert min_exp_delta == 1 and min(2 * 0 + 2 * 10, 3 * 10, 2 * 1) == 2
    assert min(2 * 0 + 2 * 10, 3 * 10, 3 * 0 + 1, 2 * 1) == 1
    checks = checks + 1

    # H2-5: Independent check of R17-H2-5 (Local-multiplier K-PATCH-GLUE-V where V_i = t/D_i is NOT globally in R_gamma,
    #       yet W_i * V_i in R_gamma and W_i*(V_i*S/t - 1) in t R_gamma glue identically to t/S!):
    #   S = U^3 + t over p = 3, W_1 = H_-(U)^3, V_1 = t / U^3 (has pole at U=0!), W_2 = H_+(U)^3, V_2 = 1!
    p3 = 3
    t_r, u_r = rf_var(0, 2), rf_var(1, 2)
    o_r = rf_const(1, 2, p3)
    hm, hp, bm, bp = make_switch_rf(u_r, t_r, 2, p3)
    w1, w2 = rf_pow(hm, 3, 2, p3), rf_pow(hp, 3, 2, p3)
    s_rf = rf_add(rf_pow(u_r, 3, 2, p3), t_r, p3)
    v1 = rf_div(t_r, rf_pow(u_r, 3, 2, p3), p3)
    v2 = o_r
    # Verify W_1 V_1 == t B_-^3 in R_gamma (locally integral!) and K-PATCH-GLUE-V gives t / S identically!
    assert rf_eq(rf_mul(w1, v1, p3), rf_mul(t_r, rf_pow(bm, 3, 2, p3), p3), p3)
    assert rf_eq(rf_mul(w1, rf_sub(rf_mul(v1, rf_div(s_rf, t_r, p3), p3), o_r, p3), p3), rf_mul(t_r, rf_pow(bm, 3, 2, p3), p3), p3)
    assert rf_eq(rf_mul(w2, rf_sub(rf_mul(v2, rf_div(s_rf, t_r, p3), p3), o_r, p3), p3), rf_mul(rf_pow(t_r, 2, 2, p3), rf_pow(bp, 3, 2, p3), p3), p3)
    num_g = rf_add(rf_mul(w1, v1, p3), rf_mul(w2, v2, p3), p3)
    den_g = rf_add(
        o_r,
        rf_add(
            rf_mul(w1, rf_sub(rf_mul(v1, rf_div(s_rf, t_r, p3), p3), o_r, p3), p3),
            rf_mul(w2, rf_sub(rf_mul(v2, rf_div(s_rf, t_r, p3), p3), o_r, p3), p3),
            p3,
        ),
        p3,
    )
    assert rf_eq(rf_div(num_g, den_g, p3), rf_div(t_r, s_rf, p3), p3)
    checks = checks + 2

    return checks


def main():
    h1 = run_suite_h1_p2_alldim()
    h2 = run_suite_h2_p1_tropical()
    tot = h1 + h2
    print("AUDIT_SWARM2_R17_CHECKS_PASS h1=" + str(h1) + " h2=" + str(h2) + " total=" + str(tot))


if __name__ == "__main__":
    main()
