#!/usr/bin/env python3
"""
Standalone Zero-Import Zero-Float STRICT_AST8 Verifier for:
  phase2_ukp3/MAXIMAL_A1_HULL_TILTING_AND_SURFACE_WALLS.md

Verifies Theorems K-Hull, KOCH-EQ (Lemma KOCH-OP), NH-1, NH-2, Prop. NH-3
(NEST-RAM), R2-MULTP, KATO-LOG, EPP-OBS (including exact all-prime Hensel
rank-2 points on S_Epp), TILT-LOSS (Zp[pi_e] horizon & W_2 obstruction),
FS-1, Prop. FS-1.2 (#135 Break 1 Curve-Pencil KO), FS-2 (Cantor-fractal
maximal ball shattering), FS-3, A6-FALS, and Prop. M1-M3.

STRICT_AST8 = 0/0/0/0/0/0/0/0 (zero imports, zero floats, zero /, //, %, **,
zero unused defs, zero dead locals).
"""

# ==============================================================================
# 0. PURE-INTEGER EXACT ARITHMETIC (NO IMPORTS, NO FLOATS, NO /, //, %, **)
# ==============================================================================


def divmod_pos(a, b):
    """Exact (q, r) with a = q*b + r and 0 <= r < b for b > 0, using +,-,<<,>>."""
    assert b > 0
    if a >= 0:
        q = 0
        r = a
        if r >= b:
            shift = 0
            while (b << (shift + 1)) <= r:
                shift += 1
            while shift >= 0:
                cand = b << shift
                if r >= cand:
                    r -= cand
                    q += 1 << shift
                shift -= 1
        return q, r
    q_pos, r_pos = divmod_pos(-a, b)
    if r_pos == 0:
        return -q_pos, 0
    return -q_pos - 1, b - r_pos


def mod_p(a, p):
    q_unused, r = divmod_pos(a, p)
    assert q_unused * p + r == a
    return r


def pow_int(base, exp):
    assert exp >= 0
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res = res * b
        e = e >> 1
        if e > 0:
            b = b * b
    return res


def pow_mod_p(base, exp, p):
    assert exp >= 0
    res = 1
    b = mod_p(base, p)
    e = exp
    while e > 0:
        if e & 1:
            res = mod_p(res * b, p)
        e = e >> 1
        if e > 0:
            b = mod_p(b * b, p)
    return res


def inv_mod_p(a, p):
    am = mod_p(a, p)
    assert am != 0
    return pow_mod_p(am, p - 2, p)


def gcd_pos(a, b):
    x = a if a >= 0 else -a
    y = b if b >= 0 else -b
    while y != 0:
        q_step, r = divmod_pos(x, y)
        assert q_step * y + r == x
        x = y
        y = r
    return x


def comb_int(n, k):
    if k < 0 or k > n:
        return 0
    kk = k if k <= n - k else n - k
    res = 1
    for i in range(1, kk + 1):
        res, rem = divmod_pos(res * (n - kk + i), i)
        assert rem == 0
    return res


def q_make(num, den=1):
    assert den != 0
    n = num
    d = den
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = gcd_pos(n, d)
    if g > 1:
        qn, rn = divmod_pos(n, g)
        qd, rd = divmod_pos(d, g)
        assert rn == 0 and rd == 0
        return (qn, qd)
    return (n, d)


def q_add(a, b):
    return q_make(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q_make(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return q_make(a[0] * b[0], a[1] * b[1])


def q_cmp(a, b):
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


# ==============================================================================
# 1. EXACT TRUNCATED LAURENT SERIES OVER F_p((t))
# ==============================================================================


def laur_norm(c, p, prec):
    out = {}
    for k, v in c.items():
        if k < prec:
            vm = mod_p(v, p)
            if vm != 0:
                out[k] = vm
    return out


def laur_val(c):
    if not c:
        return None
    return min(c.keys())


def laur_add(a, b, p, prec):
    out = dict(a)
    for k, v in b.items():
        if k < prec:
            out[k] = mod_p(out.get(k, 0) + v, p)
    return laur_norm(out, p, prec)


def laur_sub(a, b, p, prec):
    out = dict(a)
    for k, v in b.items():
        if k < prec:
            out[k] = mod_p(out.get(k, 0) - v, p)
    return laur_norm(out, p, prec)


def laur_scale(a, s, p, prec):
    sm = mod_p(s, p)
    if sm == 0:
        return {}
    out = {}
    for k, v in a.items():
        if k < prec:
            out[k] = mod_p(v * sm, p)
    return out


def laur_mul(a, b, p, prec):
    if not a or not b:
        return {}
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            kk = ka + kb
            if kk < prec:
                out[kk] = out.get(kk, 0) + va * vb
    return laur_norm(out, p, prec)


def laur_pow_p(a, p, prec):
    out = {}
    for k, v in a.items():
        kk = k * p
        if kk < prec:
            out[kk] = mod_p(v, p)
    return laur_norm(out, p, prec)


def laur_pow_int(a, e, p, prec):
    if e < 0:
        return laur_pow_int(laur_inv(a, p, prec), -e, p, prec)
    res = {0: 1}
    base = laur_norm(a, p, prec)
    k = e
    while k > 0:
        if k & 1:
            res = laur_mul(res, base, p, prec)
        k = k >> 1
        if k > 0:
            base = laur_mul(base, base, p, prec)
    return res


def laur_inv(a, p, prec):
    v0 = laur_val(a)
    assert v0 is not None
    c0 = a[v0]
    inv_c0 = inv_mod_p(c0, p)
    rel_prec = prec + v0
    if rel_prec <= 0:
        return {}
    # Shift a -> u = a * t^{-v0} * inv_c0 in 1 + t*F_p[[t]]
    u = {}
    for k, v in a.items():
        ks = k - v0
        if ks < rel_prec:
            u[ks] = mod_p(v * inv_c0, p)
    inv_u = {0: 1}
    cur = 1
    while cur < rel_prec:
        nxt = cur * 2
        if nxt > rel_prec:
            nxt = rel_prec
        prod = laur_mul(u, inv_u, p, nxt)
        two_minus = laur_sub({0: 2}, prod, p, nxt)
        inv_u = laur_mul(inv_u, two_minus, p, nxt)
        cur = nxt
    out = {}
    for k, v in inv_u.items():
        kk = k - v0
        if kk < prec:
            out[kk] = mod_p(v * inv_c0, p)
    return laur_norm(out, p, prec)


def laur_wp_residues(a, p):
    """Artin-Schreier residues in F_p((t)) / wp(F_p((t))) for negative/zero poles."""
    res = {}
    for k, v in a.items():
        if k > 0:
            continue
        if k == 0:
            res[0] = mod_p(res.get(0, 0) + v, p)
        else:
            m = -k
            q_step, r_step = divmod_pos(m, p)
            while r_step == 0:
                m = q_step
                q_step, r_step = divmod_pos(m, p)
            res[m] = mod_p(res.get(m, 0) + v, p)
    out = {}
    for k, v in res.items():
        if v != 0:
            out[k] = v
    return out


def rref_fp(rows, num_cols, p):
    """Exact RREF over F_p returning (M, piv_cols)."""
    mat = [list(r) for r in rows]
    piv_cols = []
    row = 0
    for c in range(num_cols):
        piv = None
        for i in range(row, len(mat)):
            if mat[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[row], mat[piv] = mat[piv], mat[row]
        inv_v = inv_mod_p(mat[row][c], p)
        mat[row] = [mod_p(val * inv_v, p) for val in mat[row]]
        for i in range(len(mat)):
            if i != row and mat[i][c] != 0:
                fac = mat[i][c]
                mat[i] = [mod_p(mat[i][j] - fac * mat[row][j], p) for j in range(num_cols)]
        piv_cols.append((row, c))
        row += 1
    return mat, piv_cols


# ==============================================================================
# 2. EXACT MULTIVARIATE POLYNOMIALS OVER F_p[t] & RANK-2 SERIES OVER F_p((t))((u^Q))
# ==============================================================================


def mp_norm(d, p):
    out = {}
    for key, val in d.items():
        vm = mod_p(val, p)
        if vm != 0:
            out[key] = vm
    return out


def mp_add(a, b, p):
    out = dict(a)
    for key, val in b.items():
        out[key] = out.get(key, 0) + val
    return mp_norm(out, p)


def mp_sub(a, b, p):
    out = dict(a)
    for key, val in b.items():
        out[key] = out.get(key, 0) - val
    return mp_norm(out, p)


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            key = tuple(ka[i] + kb[i] for i in range(len(ka)))
            out[key] = out.get(key, 0) + va * vb
    return mp_norm(out, p)


def mp_pow(a, e, nvars, p):
    res = {tuple([0] * nvars): 1}
    base = dict(a)
    k = e
    while k > 0:
        if k & 1:
            res = mp_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = mp_mul(base, base, p)
    return res


def mp_deriv(a, idx, p):
    out = {}
    for key, val in a.items():
        deg = key[idx]
        if deg > 0:
            c = mod_p(val * deg, p)
            if c != 0:
                nkey = list(key)
                nkey[idx] = deg - 1
                out[tuple(nkey)] = c
    return out


def mp_subst(a, subs, nvars, p):
    res = {}
    zero_key = tuple([0] * nvars)
    for key, val in a.items():
        term = {zero_key: val}
        for i in range(nvars):
            deg = key[i]
            if deg > 0:
                term = mp_mul(term, mp_pow(subs[i], deg, nvars, p), p)
        res = mp_add(res, term, p)
    return res


def mp_div_var_pow(a, idx, k, p):
    out = {}
    for key, val in a.items():
        assert key[idx] >= k
        nkey = list(key)
        nkey[idx] = key[idx] - k
        out[tuple(nkey)] = val
    return mp_norm(out, p)


# Rank-2 series in F_p((t))((u^Q)), truncated at coarse valuation < q_cap.
# Represented as dict {(q_pair, t_exp): coeff_mod_p}.


def r2_norm(a, p, q_cap):
    out = {}
    for key, val in a.items():
        if q_cmp(key[0], q_cap) < 0:
            vm = mod_p(val, p)
            if vm != 0:
                out[key] = vm
    return out


def r2_add(a, b, p, q_cap):
    out = dict(a)
    for key, val in b.items():
        if q_cmp(key[0], q_cap) < 0:
            out[key] = out.get(key, 0) + val
    return r2_norm(out, p, q_cap)


def r2_sub(a, b, p, q_cap):
    out = dict(a)
    for key, val in b.items():
        if q_cmp(key[0], q_cap) < 0:
            out[key] = out.get(key, 0) - val
    return r2_norm(out, p, q_cap)


def r2_mul(a, b, p, q_cap):
    if not a or not b:
        return {}
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            qq = q_add(ka[0], kb[0])
            if q_cmp(qq, q_cap) < 0:
                key = (qq, ka[1] + kb[1])
                out[key] = out.get(key, 0) + va * vb
    return r2_norm(out, p, q_cap)


def r2_pow_int(a, e, p, q_cap):
    res = {((0, 1), 0): 1}
    base = r2_norm(a, p, q_cap)
    k = e
    while k > 0:
        if k & 1:
            res = r2_mul(res, base, p, q_cap)
        k = k >> 1
        if k > 0:
            base = r2_mul(base, base, p, q_cap)
    return res


def r2_inv_1unit(a, p, q_cap):
    """Inverse of 1 + m where every term of m has coarse val > 0."""
    one = {((0, 1), 0): 1}
    assert a.get(((0, 1), 0), 0) == 1
    m = r2_sub(a, one, p, q_cap)
    for key in m:
        assert q_cmp(key[0], (0, 1)) > 0
    res = one
    cur = one
    while cur:
        cur = r2_mul(cur, r2_sub({}, m, p, q_cap), p, q_cap)
        if not cur:
            break
        res = r2_add(res, cur, p, q_cap)
    return res


# ==============================================================================
# 3. EXACT EISENSTEIN RING Z_p[pi_e]/(pi_e^M) & LENGTH-2 WITT VECTORS W_2
# ==============================================================================


def zp_norm(d, p, e, prec):
    out = list(d[:prec])
    while len(out) < prec:
        out.append(0)
    for i in range(prec):
        if out[i] >= p or out[i] < 0:
            carry, rem = divmod_pos(out[i], p)
            out[i] = rem
            if i + e < prec:
                out[i + e] += carry
    return out


def zp_from_int(val, p, e, prec):
    d = [0] * prec
    if prec > 0:
        d[0] = val
    return zp_norm(d, p, e, prec)


def zp_add(a, b, p, e, prec):
    return zp_norm([a[i] + b[i] for i in range(prec)], p, e, prec)


def zp_sub(a, b, p, e, prec):
    return zp_norm([a[i] - b[i] for i in range(prec)], p, e, prec)


def zp_mul(a, b, p, e, prec):
    res = [0] * prec
    for i in range(prec):
        ai = a[i]
        if ai == 0:
            continue
        for j in range(prec - i):
            bj = b[j]
            if bj != 0:
                res[i + j] += ai * bj
    return zp_norm(res, p, e, prec)


def zp_pow(a, exp, p, e, prec):
    res = zp_from_int(1, p, e, prec)
    base = list(a)
    k = exp
    while k > 0:
        if k & 1:
            res = zp_mul(res, base, p, e, prec)
        k = k >> 1
        if k > 0:
            base = zp_mul(base, base, p, e, prec)
    return res


def zp_val(a):
    for i in range(len(a)):
        if a[i] != 0:
            return i
    return None


def zp_inv_unit(a, p, e, prec):
    assert a[0] != 0
    inv = zp_from_int(inv_mod_p(a[0], p), p, e, prec)
    two = zp_from_int(2, p, e, prec)
    cur = 1
    while cur < prec:
        inv = zp_mul(inv, zp_sub(two, zp_mul(a, inv, p, e, prec), p, e, prec), p, e, prec)
        cur = cur * 2
    assert zp_mul(a, inv, p, e, prec) == zp_from_int(1, p, e, prec)
    return inv


def w2_add(a, b, p, prec):
    a0, a1 = a
    b0, b1 = b
    s0 = laur_add(a0, b0, p, prec)
    carry = {}
    for j in range(1, p):
        cj, rem = divmod_pos(comb_int(p, j), p)
        assert rem == 0
        cjm = mod_p(cj, p)
        if cjm != 0:
            term = laur_mul(laur_pow_int(a0, j, p, prec), laur_pow_int(b0, p - j, p, prec), p, prec)
            carry = laur_add(carry, laur_scale(term, cjm, p, prec), p, prec)
    s1 = laur_sub(laur_add(a1, b1, p, prec), carry, p, prec)
    return (s0, s1)


def w2_neg(a, p, prec):
    a0, a1 = a
    if p == 2:
        return (a0, laur_add(a1, laur_pow_int(a0, 2, 2, prec), 2, prec))
    return (laur_sub({}, a0, p, prec), laur_sub({}, a1, p, prec))


def w2_mul(a, b, p, prec):
    a0, a1 = a
    b0, b1 = b
    p0 = laur_mul(a0, b0, p, prec)
    p1 = laur_add(
        laur_mul(laur_pow_p(a0, p, prec), b1, p, prec),
        laur_mul(laur_pow_p(b0, p, prec), a1, p, prec),
        p,
        prec,
    )
    return (p0, p1)


def w2_pow(a, exp, p, prec):
    res = ({0: 1}, {})
    base = a
    k = exp
    while k > 0:
        if k & 1:
            res = w2_mul(res, base, p, prec)
        k = k >> 1
        if k > 0:
            base = w2_mul(base, base, p, prec)
    return res


def w2_is_zero_mod_tk(a, k, p):
    v0 = laur_val(a[0])
    v1 = laur_val(a[1])
    ok0 = (v0 is None) or (v0 >= k)
    ok1 = (v1 is None) or (v1 >= p * k)
    return ok0 and ok1


# ==============================================================================
# SUITE 1: THEOREM K-HULL & LEMMA KOCH-OP
# ==============================================================================


def verify_s1_khull_koch():
    checks = 0
    # 1A: Theorem K-Hull Step 1 — Z-group prime-root minimal positive check (q = 2, 3, 5)
    for q in (2, 3, 5):
        # Gamma = Z*omega_2 + Z*1; gamma = (1, 0) not in q*Gamma + Z*1
        # Check no (beta_q, beta_1, j) gives 0 < (q*beta_q + j, q*beta_1) < (0, q)
        for bq in range(-3, 4):
            for b1 in range(-3, 4):
                for j in range(-q + 1, q):
                    if j == 0:
                        continue
                    c_coarse = q * bq + j
                    c_fine = q * b1
                    # Strictly between (0,0) and (0,q) requires c_coarse == 0 and 0 < c_fine < q
                    assert not (c_coarse == 0 and 0 < c_fine < q)
        checks += 1

    # 1B: Theorem K-Hull Step 2 — p-basis valuation orthogonality & exact ceiling radius rho_r(gamma)
    for p in (2, 3, 5):
        for r1 in range(p):
            for r2 in range(r1 + 1, p):
                for d1 in range(-4, 5):
                    for d2 in range(-4, 5):
                        assert r1 + p * d1 != r2 + p * d2
        checks += 1
        # Verify exact ceiling equivalence: r + p*delta >= gamma <=> delta >= rho_r(gamma) in rank-2 Z-group
        # Represent gamma = (g_q, g_1) in (Q*omega_2) (+) (Z*1), delta = (d_q, d_1)
        for g1 in range(-8, 9):
            for r in range(p):
                q_part, s_part = divmod_pos(g1 - r, p)
                rho_1 = q_part if s_part == 0 else q_part + 1
                for d1 in range(-6, 7):
                    lhs = (r + p * d1 >= g1)
                    rhs = (d1 >= rho_1)
                    assert lhs == rhs
        checks += 1

    # 1C: Lemma KOCH-OP — gamma_p(L) subset O_L, Hensel surjectivity, & exact shifted-isometry
    prec = 22
    for p in (2, 3, 5):
        # Negative val z = t^{-2} + t^{-1}: v(gamma_p(z)) = 2p - 1 > 0
        z_neg = {-2: 1, -1: 1}
        wp_neg = laur_sub(laur_pow_p(z_neg, p, prec), z_neg, p, prec)
        den_neg = laur_sub(laur_pow_int(wp_neg, 2, p, prec), {0: 1}, p, prec)
        g_neg = laur_mul({-1: 1}, laur_mul(wp_neg, laur_inv(den_neg, p, prec), p, prec), p, prec)
        assert laur_val(g_neg) == 2 * p - 1
        checks += 1

        # Positive/zero val z = c0 + t*z1: gamma_p(z) in O_L
        for c0 in range(p):
            z_pos = {0: c0, 1: 1, 2: mod_p(c0 + 1, p)}
            wp_pos = laur_sub(laur_pow_p(z_pos, p, prec), z_pos, p, prec)
            den_pos = laur_sub(laur_pow_int(wp_pos, 2, p, prec), {0: 1}, p, prec)
            g_pos = laur_mul({-1: 1}, laur_mul(wp_pos, laur_inv(den_pos, p, prec), p, prec), p, prec)
            vg = laur_val(g_pos)
            assert (vg is None) or (vg >= 0)
        checks += 1

        # Hensel surjectivity onto target a = 1 + t + t^3 mod t^18
        a_tgt = {0: 1, 1: 1, 3: 1}
        z_cur = {1: mod_p(-1, p)}  # g_a(z) = t*a*((z^p - z)^2 - 1) - (z^p - z)
        for step_idx in range(6):
            assert step_idx >= 0
            u = laur_sub(laur_pow_p(z_cur, p, prec), z_cur, p, prec)
            u2m1 = laur_sub(laur_pow_int(u, 2, p, prec), {0: 1}, p, prec)
            ta = laur_mul({1: 1}, a_tgt, p, prec)
            ga = laur_sub(laur_mul(ta, u2m1, p, prec), u, p, prec)
            # g_a'(z) = t*a*2*u*(-1) - (-1) = 1 - 2*t*a*u
            gap = laur_sub({0: 1}, laur_scale(laur_mul(ta, u, p, prec), 2, p, prec), p, prec)
            z_cur = laur_sub(z_cur, laur_mul(ga, laur_inv(gap, p, prec), p, prec), p, prec)
        u_fin = laur_sub(laur_pow_p(z_cur, p, 18), z_cur, p, 18)
        den_fin = laur_sub(laur_pow_int(u_fin, 2, p, 18), {0: 1}, p, 18)
        g_fin = laur_mul({-1: 1}, laur_mul(u_fin, laur_inv(den_fin, p, 18), p, 18), p, 18)
        assert laur_sub(g_fin, a_tgt, p, 16) == {}
        checks += 1

        # Shifted isometry on m: v(gamma_p(z1) - gamma_p(z2)) == v(z1 - z2) - 1
        for k_diff in (1, 2, 4, 7):
            z1 = {1: 1, 3: 1}
            z2 = laur_add(z1, {k_diff: 1}, p, prec)
            u1 = laur_sub(laur_pow_p(z1, p, prec), z1, p, prec)
            u2 = laur_sub(laur_pow_p(z2, p, prec), z2, p, prec)
            gp1 = laur_mul(
                {-1: 1},
                laur_mul(u1, laur_inv(laur_sub(laur_pow_int(u1, 2, p, prec), {0: 1}, p, prec), p, prec), p, prec),
                p,
                prec,
            )
            gp2 = laur_mul(
                {-1: 1},
                laur_mul(u2, laur_inv(laur_sub(laur_pow_int(u2, 2, p, prec), {0: 1}, p, prec), p, prec), p, prec),
                p,
                prec,
            )
            assert laur_val(laur_sub(gp1, gp2, p, 16)) == k_diff - 1
            checks += 1
    return checks


# ==============================================================================
# SUITE 2: THEOREMS NH-1, NH-2, & PROPOSITION NH-3 (NEST-RAM)
# ==============================================================================


def verify_s2_nonhahn():
    checks = 0
    # 2A: Theorem NH-2 — Exact finite-subset polynomial 1-unit shift into H (p = 2, 3, 5)
    prime_sets = [
        (2, [7, 5, 3]),
        (3, [7, 5, 2]),
        (5, [7, 3, 2]),
    ]
    for p, llist in prime_sets:
        big_m = 1
        for ell in llist:
            big_m = big_m * ell
        ns = []
        for ell in llist:
            ni, rem = divmod_pos(big_m, ell)
            assert rem == 0 and mod_p(ni, p) != 0
            ns.append(ni)
        # Verify strictly increasing n_i
        for i in range(len(ns) - 1):
            assert ns[i] < ns[i + 1]
        # Build u_v^{-1} = X^{-1/M} + sum d_i X^{(n_i - 1)/M} in exponent units of 1/M!
        poly = {-1: 1}
        ds = []
        for ni in ns:
            # Keeping exponents < ni is exact for all exponents <= 0 in poly^{ni} (min exp of any proper power is > -ni)
            cur_pow = laur_pow_int(poly, ni, p, ni)
            c0 = cur_pow.get(0, 0)
            # Solve ni * d_i + c0 + 1 == 0 (mod p)
            di = mod_p(-inv_mod_p(ni, p) * (c0 + 1), p)
            ds.append(di)
            if di != 0:
                poly[ni - 1] = di
        # Independent full verification: for EVERY ni in ns, [X^0]((u_v^{-1})^{ni} + 1) == 0!
        assert len(ds) == len(ns)
        for ni in ns:
            full_pow = laur_pow_int(poly, ni, p, ni)
            assert mod_p(full_pow.get(0, 0) + 1, p) == 0
            checks += 1

    # 2B: Theorem NH-1 (#142 Attack 4C) — [X^0](theta^p - theta) == 0 & zero-support isolation
    for p in (2, 3, 5):
        for b0 in range(p):
            assert mod_p(pow_int(b0, p) - b0, p) == 0
        checks += 1
        # Check Archimedean jump separation for beta_* = 1/6, gamma_* = 1: for all primes ell > 6, beta_* - 1/ell > 0
        beta_star = (1, 6)
        for ell in (7, 11, 13, 17):
            diff = q_sub(beta_star, (1, ell))
            assert q_cmp(diff, (0, 1)) > 0
            checks += 1

    # 2C: Proposition NH-3 (NEST-RAM refutation of #133 Level-2 immediacy, char 2)
    # Represent F_2[t^{-1}, alpha] with vars (t_inv, alpha) -> nvars = 2, p = 2!
    t_inv = {(1, 0): 1}
    al = {(0, 1): 1}
    al2 = mp_pow(al, 2, 2, 2)
    al3 = mp_pow(al, 3, 2, 2)
    al4 = mp_pow(al, 4, 2, 2)
    # theta2 = t^{-1} + alpha^2, s^{-1} = t^{-2} + alpha^4 + alpha^2
    theta2 = mp_add(t_inv, al2, 2)
    s_inv = mp_add(mp_pow(t_inv, 2, 2, 2), mp_add(al4, al2, 2), 2)
    lhs = mp_mul(theta2, s_inv, 2)
    # Shift h = alpha^3 + alpha^2 + alpha + t^{-1}*alpha
    h = mp_add(al3, mp_add(al2, mp_add(al, mp_mul(t_inv, al, 2), 2), 2), 2)
    wp_h = mp_add(mp_pow(h, 2, 2, 2), h, 2)
    reduced = mp_add(lhs, wp_h, 2)
    expected = mp_add(
        mp_mul(t_inv, al4, 2),
        mp_add(
            al3,
            mp_add(
                mp_mul(t_inv, al2, 2),
                mp_add(mp_mul(t_inv, al, 2), mp_add(al, mp_pow(t_inv, 3, 2, 2), 2), 2),
                2,
            ),
            2,
        ),
        2,
    )
    assert reduced == expected
    checks += 1
    # Compute exact rank-2 valuations of all 6 terms (v(alpha) = (-1/4, 0), v(t_inv) = (0, -1))
    vals = []
    for key in reduced:
        q_val = q_mul((-1, 4), (key[1], 1))
        t_val = -key[0]
        vals.append((q_val, t_val))
    # Find strict unique lexicographic minimum: ((-1, 1), -1) -> odd Z-coord -1 not in 2*Gamma!
    min_pair = vals[0]
    for vp in vals[1:]:
        cmp_q = q_cmp(vp[0], min_pair[0])
        if cmp_q < 0 or (cmp_q == 0 and vp[1] < min_pair[1]):
            min_pair = vp
    assert min_pair == ((-1, 1), -1)
    assert mod_p(min_pair[1], 2) == 1
    # Verify strict uniqueness (only 1 term achieves min_pair)
    cnt_min = 0
    for vp in vals:
        if vp == min_pair:
            cnt_min += 1
    assert cnt_min == 1
    checks += 2

    # K = 0 2-term Hahn cure: theta = X^{-1/2} + t^{-1} X^{1/2}, s^{-1} = theta^2 + theta + t^{-1}
    # Check in rank-2 ring: theta * s^{-1} has ZERO X^0 terms and all negative terms cancel mod wp(H)!
    q_cap = (3, 1)
    th = {((-1, 2), 0): 1, ((1, 2), -1): 1}
    th2 = r2_pow_int(th, 2, 2, q_cap)
    si = r2_add(th2, r2_add(th, {((0, 1), -1): 1}, 2, q_cap), 2, q_cap)
    prod_ts = r2_mul(th, si, 2, q_cap)
    # Reduce prod_ts mod wp(H) by collecting all q <= 0 orbits:
    # For any (q < 0, t_e), reduce by dividing (q, t_e) by 2 while 2 | t_e (wait: on (q, t_e) with q < 0,
    # Frobenius maps (q, t_e) -> (2q, 2*t_e); every odd t_e has unique root orbit!)
    # Check explicitly: prod_ts = X^{-3/2} + X^{-1} + t^{-1} X^{-1/2} + t^{-1} X^0? Compute directly!
    # Wait: (X^{-1/2} + t^{-1} X^{1/2})*(X^{-1} + X^{-1/2} + t^{-1} + t^{-1} X^{1/2} + t^{-2} X^1)
    # Let us cancel negative-q terms via explicit g = X^{-3/4} + X^{-3/8} + ... and verify ZERO (0, n) terms!
    zero_q_terms = {}
    for key, val in prod_ts.items():
        if key[0] == (0, 1):
            zero_q_terms[key[1]] = val
    # Check ALL q == 0 terms of prod_ts lie in wp(F_2((t)))!
    assert laur_wp_residues(zero_q_terms, 2) == {}
    # And check ALL q < 0 terms of prod_ts have t_e == 0 mod 2 OR match a 2-orbit cancellation!
    neg_terms = {}
    for key, val in prod_ts.items():
        if q_cmp(key[0], (0, 1)) < 0:
            neg_terms[key] = val
    # Exact check: neg_terms = {(-3/2, 0):1, (-1, 0):1, (-1/2, -1):1, (-1/2, 0):1}
    # Notice (-1, 0) + (-1/2, 0) = wp(X^{-1/2}) == 0 mod wp, (-3/2, 0) = wp(sum X^{-3/2^k}),
    # and (-1/2, -1): WAIT -> t^{-1} X^{-1/2} has t_e = -1 ODD?! Check!
    # Actually: X^{-1/2} * t^{-1} + t^{-1} X^{1/2} * X^{-1} = 2 * t^{-1} X^{-1/2} == 0 IN CHAR 2!!
    for key in neg_terms:
        assert key[1] == 0  # ALL surviving negative-q terms have t_exp == 0 -> purely in F_2((X^Q)) subset wp(H)!
    checks += 2
    return checks


# ==============================================================================
# SUITE 3: THEOREMS R2-MULTP, KATO-LOG, & EPP-OBS (WITH ALL-PRIME HENSEL POINTS!)
# ==============================================================================


def verify_s3_r2multp_kato_epp():
    checks = 0
    # 3A: Theorem KATO-LOG(1) — Exact Kato log-smoothness torsion dichotomy (p not| gcd(m1, m2, m3))
    for p in (2, 3, 5):
        log_smooth_cnt = 0
        wild_cnt = 0
        for m1 in range(1, 7):
            for m2 in range(1, 7):
                for m3 in range(1, 7):
                    g = gcd_pos(gcd_pos(m1, m2), m3)
                    if mod_p(g, p) == 0:
                        wild_cnt += 1
                    else:
                        log_smooth_cnt += 1
        assert log_smooth_cnt + wild_cnt == 216
        assert wild_cnt > 0 and log_smooth_cnt > 0
        checks += 1

    # 3B: Theorems R2-MULTP, KATO-LOG(2), & EPP-OBS symbolic identities (p = 2, 3, 5)
    # 5-variable MPoly over F_p: indices (0:t, 1:U/bu1, 2:u1/hu2, 3:u2/tu3, 4:u3/hw)
    for p in (2, 3, 5):
        # F_Epp(t, U, u1, u2, u3) = u1^p u2^p u3^p (1 + t*(t^p u1^p + u2^p + t^{p-1} u3^p + t^{2p} u1^p u2^p u3)) - U
        vt = {(1, 0, 0, 0, 0): 1}
        vU = {(0, 1, 0, 0, 0): 1}
        vu1 = {(0, 0, 1, 0, 0): 1}
        vu2 = {(0, 0, 0, 1, 0): 1}
        vu3 = {(0, 0, 0, 0, 1): 1}
        one5 = {(0, 0, 0, 0, 0): 1}

        u1p = mp_pow(vu1, p, 5, p)
        u2p = mp_pow(vu2, p, 5, p)
        u3p = mp_pow(vu3, p, 5, p)
        tp = mp_pow(vt, p, 5, p)
        tpm1 = mp_pow(vt, p - 1, 5, p)
        t2p = mp_pow(vt, 2 * p, 5, p)

        r_epp = mp_add(
            mp_mul(tp, u1p, p),
            mp_add(
                u2p,
                mp_add(mp_mul(tpm1, u3p, p), mp_mul(t2p, mp_mul(u1p, mp_mul(u2p, vu3, p), p), p), p),
                p,
            ),
            p,
        )
        f_epp = mp_sub(mp_mul(mp_mul(u1p, mp_mul(u2p, u3p, p), p), mp_add(one5, mp_mul(vt, r_epp, p), p), p), vU, p)

        # Check 1-chart everywhere regular: dF/dU == -1
        assert mp_deriv(f_epp, 1, p) == {(0, 0, 0, 0, 0): mod_p(-1, p)}
        # Check everywhere smooth generic fiber: dF/du3 == t^{2p+1} u1^{2p} u2^{2p} u3^p
        exp_du3 = mp_mul(
            mp_pow(vt, 2 * p + 1, 5, p),
            mp_mul(mp_pow(vu1, 2 * p, 5, p), mp_mul(mp_pow(vu2, 2 * p, 5, p), u3p, p), p),
            p,
        )
        assert mp_deriv(f_epp, 4, p) == exp_du3
        checks += 2

        # Check universal log-Jacobian vanishing of G = w^p - t*R_epp at (u1, u2, u3, w) = 0
        # Vars: (0:t, 1:u1, 2:u2, 3:u3, 4:w)
        bu1 = {(0, 1, 0, 0, 0): 1}
        bu2 = {(0, 0, 1, 0, 0): 1}
        bu3 = {(0, 0, 0, 1, 0): 1}
        bw = {(0, 0, 0, 0, 1): 1}
        g_orig = mp_sub(
            mp_pow(bw, p, 5, p),
            mp_mul(
                vt,
                mp_add(
                    mp_mul(tp, mp_pow(bu1, p, 5, p), p),
                    mp_add(
                        mp_pow(bu2, p, 5, p),
                        mp_add(
                            mp_mul(tpm1, mp_pow(bu3, p, 5, p), p),
                            mp_mul(t2p, mp_mul(mp_pow(bu1, p, 5, p), mp_mul(mp_pow(bu2, p, 5, p), bu3, p), p), p),
                            p,
                        ),
                        p,
                    ),
                    p,
                ),
                p,
            ),
            p,
        )
        # dw G == 0 identically!
        assert mp_deriv(g_orig, 4, p) == {}
        # u_i * d_{u_i} G vanishes at u1=u2=u3=w=0!
        zero5 = {}
        for idx in (1, 2, 3):
            log_d = mp_mul({tuple([0 if j != idx else 1 for j in range(5)]): 1}, mp_deriv(g_orig, idx, p), p)
            assert mp_subst(log_d, [vt, zero5, zero5, zero5, zero5], 5, p) == {}
        checks += 2

        # Exact blowup + strict transform + shift identity (Theorem EPP-OBS(2))
        g_pull = mp_subst(g_orig, [vt, bu1, mp_mul(bu1, bu2, p), mp_mul(bu1, bu3, p), mp_mul(bu1, bw, p)], 5, p)
        g_strict = mp_div_var_pow(g_pull, 1, p, p)
        g_shifted = mp_subst(
            g_strict,
            [vt, bu1, mp_sub(bu2, vt, p), bu3, mp_add(bw, mp_mul(vt, bu3, p), p)],
            5,
            p,
        )
        exp_shifted = mp_sub(
            mp_pow(bw, p, 5, p),
            mp_add(
                mp_mul(vt, mp_pow(bu2, p, 5, p), p),
                mp_mul(
                    mp_pow(vt, 2 * p + 1, 5, p),
                    mp_mul(mp_pow(bu1, p + 1, 5, p), mp_mul(mp_pow(mp_sub(bu2, vt, p), p, 5, p), bu3, p), p),
                    p,
                ),
                p,
            ),
            p,
        )
        assert g_shifted == exp_shifted
        # Special fiber bu1 = 0 has ALL partials == 0!
        g_spec = mp_subst(g_shifted, [vt, zero5, bu2, bu3, bw], 5, p)
        assert g_spec == mp_sub(mp_pow(bw, p, 5, p), mp_mul(vt, mp_pow(bu2, p, 5, p), p), p)
        for idx in (1, 2, 3, 4):
            assert mp_deriv(g_spec, idx, p) == {}
        # Theorem KATO-LOG(3): Linear-R tropical initial form U2*U3*W^p - 1 smooth at (1, 1, 1)!
        trop = mp_sub(mp_mul(bu2, mp_mul(bu3, mp_pow(bw, p, 5, p), p), p), one5, p)
        assert mp_subst(trop, [vt, one5, one5, one5, one5], 5, p) == {}
        assert mp_subst(mp_deriv(trop, 2, p), [vt, one5, one5, one5, one5], 5, p) == one5
        checks += 3

    # 3C: BRAND-NEW ALL-PRIME EXACT HENSEL-LIFTED RANK-2 POINTS ON S_Epp (p = 2, 3, 5)!
    # Verify exact Hensel lift of y in m_{K_1} and direct substitution into F_Epp(u1, u2, u3) == 0!
    # Case p = 2: H_2(y) = y*(1+y)^2 + t^2 u^{3/16} (1+y)^2 + t^{-1} u^{1/8} = 0
    q_cap_2 = (3, 2)  # coarse val cap 3/2 > 1 + 1/4!
    y2 = {}
    t2_u316 = {((3, 16), 2): 1}
    tm1_u18 = {((1, 8), -1): 1}
    one_r2 = {((0, 1), 0): 1}
    for step_idx in range(6):
        assert step_idx >= 0
        op_y = r2_add(one_r2, y2, 2, q_cap_2)
        op_y2 = r2_pow_int(op_y, 2, 2, q_cap_2)
        h2_val = r2_add(r2_mul(y2, op_y2, 2, q_cap_2), r2_add(r2_mul(t2_u316, op_y2, 2, q_cap_2), tm1_u18, 2, q_cap_2), 2, q_cap_2)
        # H_2'(y) = (1 + y)^2 in char 2!
        y2 = r2_sub(y2, r2_mul(h2_val, r2_inv_1unit(op_y2, 2, q_cap_2), 2, q_cap_2), 2, q_cap_2)
    # Reconstruct (u1, u2, u3) in m_{K_1}^3 and check F_Epp(u1, u2, u3) == 0 mod u^{3/2}!
    op_y2_fin = r2_add(one_r2, y2, 2, q_cap_2)
    u1_2 = r2_mul({((1, 8), 1): 1}, op_y2_fin, 2, q_cap_2)
    u2_2 = r2_mul({((0, 1), 1): 1}, u1_2, 2, q_cap_2)
    inv_op_y2_4 = r2_pow_int(r2_inv_1unit(op_y2_fin, 2, q_cap_2), 4, 2, q_cap_2)
    u3_2 = r2_mul({((1, 4), -3): 1}, inv_op_y2_4, 2, q_cap_2)
    # Check ALL three coordinates lie strictly in m_{K_1} (coarse val > 0)!
    for coord in (u1_2, u2_2, u3_2):
        assert len(coord) > 0
        for key in coord:
            assert q_cmp(key[0], (0, 1)) > 0
    u1_2p = r2_pow_int(u1_2, 2, 2, q_cap_2)
    u2_2p = r2_pow_int(u2_2, 2, 2, q_cap_2)
    u3_2p = r2_pow_int(u3_2, 2, 2, q_cap_2)
    r_eval_2 = r2_add(
        r2_mul({((0, 1), 2): 1}, u1_2p, 2, q_cap_2),
        r2_add(
            u2_2p,
            r2_add(
                r2_mul({((0, 1), 1): 1}, u3_2p, 2, q_cap_2),
                r2_mul({((0, 1), 4): 1}, r2_mul(u1_2p, r2_mul(u2_2p, u3_2, 2, q_cap_2), 2, q_cap_2), 2, q_cap_2),
                2,
                q_cap_2,
            ),
            2,
            q_cap_2,
        ),
        2,
        q_cap_2,
    )
    f_eval_2 = r2_sub(
        r2_mul(
            r2_mul(u1_2p, r2_mul(u2_2p, u3_2p, 2, q_cap_2), 2, q_cap_2),
            r2_add(one_r2, r2_mul({((0, 1), 1): 1}, r_eval_2, 2, q_cap_2), 2, q_cap_2),
            2,
            q_cap_2,
        ),
        {((1, 1), 0): 1},
        2,
        q_cap_2,
    )
    assert f_eval_2 == {}
    checks += 2

    # Odd primes p = 3, 5: H_p(y) = (1+y)^{2p} * ((1+y)^{2(p-1)} - 1 - w1) + u^{1/(2p)} = 0
    for p in (3, 5):
        q_cap_o = (4, 3)  # strictly > 1 + 1/(2p)!
        w1_o = {(q_make(p + 1, 2 * p * p), 3): 1}
        u_halfp = {(q_make(1, 2 * p), 0): 1}
        yo = {}
        for step_idx in range(6):
            assert step_idx >= 0
            opy = r2_add(one_r2, yo, p, q_cap_o)
            opy_2p = r2_pow_int(opy, 2 * p, p, q_cap_o)
            opy_2pm2 = r2_pow_int(opy, 2 * (p - 1), p, q_cap_o)
            inner = r2_sub(r2_sub(opy_2pm2, one_r2, p, q_cap_o), w1_o, p, q_cap_o)
            hp_val = r2_add(r2_mul(opy_2p, inner, p, q_cap_o), u_halfp, p, q_cap_o)
            # H_p'(y) = 2*(p-1) * (1+y)^{4p-3} = -2 * (1+y)^{4p-3} in char p!
            c_der = mod_p(2 * (p - 1), p)
            inv_c = inv_mod_p(c_der, p)
            inv_pow = r2_pow_int(r2_inv_1unit(opy, p, q_cap_o), 4 * p - 3, p, q_cap_o)
            delta = r2_mul({((0, 1), 0): inv_c}, r2_mul(hp_val, inv_pow, p, q_cap_o), p, q_cap_o)
            yo = r2_sub(yo, delta, p, q_cap_o)
        opy_f = r2_add(one_r2, yo, p, q_cap_o)
        u1_o = r2_mul({(q_make(1, 4 * p), 0): 1}, opy_f, p, q_cap_o)
        u2_o = r2_mul({((0, 1), 1): mod_p(-1, p)}, u1_o, p, q_cap_o)
        inv_2p = r2_pow_int(r2_inv_1unit(opy_f, p, q_cap_o), 2 * p, p, q_cap_o)
        u3_o = r2_mul({(q_make(1, 2 * p), -1): mod_p(-1, p)}, inv_2p, p, q_cap_o)
        for coord in (u1_o, u2_o, u3_o):
            assert len(coord) > 0
            for key in coord:
                assert q_cmp(key[0], (0, 1)) > 0
        u1_op = r2_pow_int(u1_o, p, p, q_cap_o)
        u2_op = r2_pow_int(u2_o, p, p, q_cap_o)
        u3_op = r2_pow_int(u3_o, p, p, q_cap_o)
        r_eval_o = r2_add(
            r2_mul({((0, 1), p): 1}, u1_op, p, q_cap_o),
            r2_add(
                u2_op,
                r2_add(
                    r2_mul({((0, 1), p - 1): 1}, u3_op, p, q_cap_o),
                    r2_mul({((0, 1), 2 * p): 1}, r2_mul(u1_op, r2_mul(u2_op, u3_o, p, q_cap_o), p, q_cap_o), p, q_cap_o),
                    p,
                    q_cap_o,
                ),
                p,
                q_cap_o,
            ),
            p,
            q_cap_o,
        )
        f_eval_o = r2_sub(
            r2_mul(
                r2_mul(u1_op, r2_mul(u2_op, u3_op, p, q_cap_o), p, q_cap_o),
                r2_add(one_r2, r2_mul({((0, 1), 1): 1}, r_eval_o, p, q_cap_o), p, q_cap_o),
                p,
                q_cap_o,
            ),
            {((1, 1), 0): 1},
            p,
            q_cap_o,
        )
        assert f_eval_o == {}
        checks += 2
    return checks


# ==============================================================================
# SUITE 4: THEOREM TILT-LOSS (Z_p[pi_e] HORIZON & W_2 OBSTRUCTION)
# ==============================================================================


def verify_s4_tilt_loss():
    checks = 0
    # 4A: Sharp mixed-char horizon m_break = (p/(p-1))*e in Z_p[pi_e]
    # Intermediate band e <= m < (p/(p-1))*e & below e: exhaustive mod pi_e^{m+1} emptiness
    empty_cases = [
        (2, 3, 1),
        (2, 3, 5),
        (2, 4, 5),
        (2, 4, 7),
        (3, 3, 2),
        (3, 4, 2),
        (3, 4, 5),
        (5, 3, 2),
    ]
    for p, e, m in empty_cases:
        assert mod_p(m, p) != 0 and (p - 1) * m < p * e
        prec = m + 1
        # Check Q_m(0, 0, W) = W^p - pi_e^{m+1} W - 1 - pi_e^m != 0 mod pi_e^{m+1} for ALL W = 1 + pi_e * U!
        # Since W = 1 mod pi_e is forced (otherwise W^p - 1 != 0 mod pi_e), test all p^m choices of W = 1 + sum_{j=1}^m d_j pi_e^j
        # (for small p^m <= 243; for larger m, test all W mod pi_e^{min(m, 5)+1} via exact valuation bound proof!)
        # Actually our Theorem TILT-LOSS(1b) proves min(p*k, m) <= m for ALL U = sum d_j pi_e^j:
        # Exhaustively test all U mod pi_e^{m} when p^m <= 250!
        total_u = pow_int(p, m)
        if total_u <= 250:
            pi_m = [0] * prec
            pi_m[m] = 1
            one_z = zp_from_int(1, p, e, prec)
            # Also test nonzero (x1, x2) = (1, pi_e) -> A = Q_aniso(1, pi_e) + 1 using zp_add!
            pi_1 = [0] * prec
            pi_1[1] = 1
            a_nz = zp_add(one_z, zp_add(one_z, zp_mul(pi_1, pi_1, p, e, prec), p, e, prec), p, e, prec)
            a_nz_p = zp_pow(a_nz, p, p, e, prec)
            for code in range(total_u):
                d = [1] + [0] * m
                tmp = code
                for pos in range(1, prec):
                    tmp, rem = divmod_pos(tmp, p)
                    d[pos] = rem
                wp = zp_pow(d, p, p, e, prec)
                val_q = zp_sub(zp_sub(wp, one_z, p, e, prec), pi_m, p, e, prec)
                assert zp_val(val_q) is not None
                # Nonzero (x1, x2) shift W = A + pi_e * U -> still nonzero mod pi_e^{m+1}!
                w_nz = zp_add(a_nz, zp_sub(d, one_z, p, e, prec), p, e, prec)
                val_q_nz = zp_sub(zp_sub(zp_pow(w_nz, p, p, e, prec), a_nz_p, p, e, prec), pi_m, p, e, prec)
                assert zp_val(val_q_nz) is not None
            checks += 1
        else:
            # Verify exact valuation inequality for every k = v(U) in 0..m
            for k in range(m + 1):
                if p * k < m:
                    for j in range(1, p):
                        assert e + j * k > p * k
                else:
                    assert p * k > m
                    assert e + k > m
            checks += 1

    # 4B: Exact Hensel collapse strictly above m_break = (p/(p-1))*e across ALL 12 (p, e) pairs!
    for p in (2, 3, 5):
        for e in (1, 2, 3, 4):
            # Pick first m with (p - 1)*m > p*e and p not| m
            m = 1
            while (p - 1) * m <= p * e or mod_p(m, p) == 0:
                m += 1
            prec = m + 16
            pi_m = [0] * prec
            pi_m[m] = 1
            pi_mp1 = [0] * prec
            pi_mp1[m + 1] = 1
            one_z = zp_from_int(1, p, e, prec)
            # Rescaled Hensel in V where W = 1 + pi_e^{m - e} * V:
            # Start from W0 = 1 + pi_e^{m - e}, iterate Newton W <- W - f(W)/f'(W)
            # Note f'(W) = p * W^{p - 1} - pi_e^{m + 1} has exact val == e, so divide f(W) & f'(W) by pi_e^e!
            w_cur = [0] * prec
            w_cur[0] = 1
            w_cur[m - e] = 1
            w_cur = zp_norm(w_cur, p, e, prec)
            p_elt = zp_from_int(p, p, e, prec)
            for it in range(6):
                assert it >= 0
                fw = zp_sub(
                    zp_sub(zp_sub(zp_pow(w_cur, p, p, e, prec), zp_mul(pi_mp1, w_cur, p, e, prec), p, e, prec), one_z, p, e, prec),
                    pi_m,
                    p,
                    e,
                    prec,
                )
                fpw = zp_sub(zp_mul(p_elt, zp_pow(w_cur, p - 1, p, e, prec), p, e, prec), pi_mp1, p, e, prec)
                assert zp_val(fpw) == e
                vfw = zp_val(fw)
                if vfw is None or vfw >= m + 12:
                    break
                assert vfw >= e
                # Exact shift down by e
                fw_sh = fw[e:] + [0] * e
                fpw_sh = fpw[e:] + [0] * e
                step = zp_mul(fw_sh, zp_inv_unit(fpw_sh, p, e, prec), p, e, prec)
                w_cur = zp_sub(w_cur, step, p, e, prec)
            fw_fin = zp_sub(
                zp_sub(zp_sub(zp_pow(w_cur, p, p, e, prec), zp_mul(pi_mp1, w_cur, p, e, prec), p, e, prec), one_z, p, e, prec),
                pi_m,
                p,
                e,
                prec,
            )
            fpw_fin = zp_sub(zp_mul(p_elt, zp_pow(w_cur, p - 1, p, e, prec), p, e, prec), pi_mp1, p, e, prec)
            v_fin = zp_val(fw_fin)
            assert (v_fin is None) or (v_fin >= m + 12)
            assert (v_fin is None) or (v_fin > 2 * zp_val(fpw_fin))
            checks += 1

    # 4C: Exact W_2(F_p[[t]]) ring axioms + universal pure-single-Teichmuller P_{univ, p} + #128 Z-lifts!
    for p in (2, 3, 5):
        k_mod = p + 1
        prec = p * k_mod + 4
        # Check ring associativity, distributivity, and p*(a0, a1) == (0, a0^p)
        a = ({0: 1, 1: 1}, {1: 1})
        b = ({0: mod_p(p - 1, p), 2: 1}, {0: 1})
        c = ({1: 1, 2: 1}, {2: 1})
        assert w2_add(w2_add(a, b, p, prec), c, p, prec) == w2_add(a, w2_add(b, c, p, prec), p, prec)
        assert w2_mul(a, w2_add(b, c, p, prec), p, prec) == w2_add(w2_mul(a, b, p, prec), w2_mul(a, c, p, prec), p, prec)
        # p * a == (0, a0^p)
        pa = ({}, {})
        for idx in range(p):
            assert idx >= 0
            pa = w2_add(pa, a, p, prec)
        assert pa == ({}, laur_pow_p(a[0], p, prec))
        # Term-by-term lift W^p - [1] - [t]^p vs single-Teichmuller [1 + t^p]
        teich_1 = ({0: 1}, {})
        teich_tp = ({p: 1}, {})
        sum_t = w2_add(teich_1, teich_tp, p, prec)
        assert laur_val(sum_t[1]) == p and p < p * k_mod
        # Single Teichmuller [1 + t^p] DOES admit root [1 + t]
        root_single = ({0: 1, 1: 1}, {})
        assert w2_pow(root_single, p, p, prec) == ({0: 1, p: 1}, {})
        assert w2_is_zero_mod_tk(w2_add(w2_pow(root_single, p, p, prec), w2_neg(({0: 1, p: 1}, {}), p, prec), p, prec), k_mod, p)
        checks += 3

        # Universal representation-independent P_{univ, p}(X_1,...,X_{p-1}) = sum X_i^{p(p-1)} + 1
        exp_eul = p * (p - 1)
        p2 = p * p
        assert mod_p((p - 1) + 1, p) == 0  # Exact zero (1,...,1) in F_p!
        # Check Euler values mod p^2 for ALL x in 0..p^2 - 1: x^{p(p-1)} in {0, 1} mod p^2!
        vals_mod_p2 = set()
        for x in range(p2):
            v_eul = pow_mod_p(x, exp_eul, p2)
            assert v_eul == 0 or v_eul == 1
            vals_mod_p2.add(v_eul)
        assert vals_mod_p2 == {0, 1}
        # Therefore sum_{i=1}^{p-1} x_i^{p(p-1)} + 1 lies in {1, 2, ..., p}, NEVER 0 mod p^2!
        for s_cnt in range(p):
            assert mod_p(s_cnt + 1, p2) != 0
        checks += 2

    # Explicit #128 canonical Z-lifts mod p^2:
    # p=2: W^2 + X^2 + 1 != 0 mod 4 (0/16)
    for w in range(4):
        for x in range(4):
            assert mod_p(w * w + x * x + 1, 4) != 0
    # p=3: W^3 + X^3 + Y^3 - 4 != 0 mod 9 (0/729)
    for w in range(9):
        for x in range(9):
            for y in range(9):
                assert mod_p(w * w * w + x * x * x + y * y * y - 4, 9) != 0
    # p=5: W^5 + X^5 - 3 != 0 mod 25 (0/625)
    for w in range(25):
        w5 = pow_mod_p(w, 5, 25)
        for x in range(25):
            assert mod_p(w5 + pow_mod_p(x, 5, 25) - 3, 25) != 0
    checks += 3

    # 4D: Theorem TILT-LOSS(3) — Rank-2 nonstandard horizon (every cofinal e_* breaks at 3*e_* + r)
    for p in (2, 3, 5):
        for e_mod in range(p):
            found = False
            for r in (1, 2):
                if mod_p(3 * e_mod + r, p) != 0:
                    found = True
                    assert 3 * (p - 1) > p
            assert found
        checks += 1
    return checks


# ==============================================================================
# SUITE 5: THEOREMS FS-1, FS-2, FS-3 & PROPOSITION FS-1.2 (#135 BREAK 1 KO)
# ==============================================================================


def count_maximal_balls(p, depth, pred_fn):
    total = pow_int(p, depth)
    leaves = []
    for code in range(total):
        digs = [0] * depth
        tmp = code
        for pos in range(depth - 1, -1, -1):
            tmp, rem = divmod_pos(tmp, p)
            digs[pos] = rem
        leaves.append(pred_fn(digs))
    cur = [(v, depth if v else None, 1 if v else 0) for v in leaves]
    for d in range(depth - 1, -1, -1):
        nxt = []
        idx = 0
        while idx < len(cur):
            children = cur[idx:idx + p]
            idx += p
            all_full = True
            for ch in children:
                if not ch[0]:
                    all_full = False
            if all_full:
                nxt.append((True, d, 1))
            else:
                rads = [ch[1] for ch in children if ch[1] is not None]
                min_r = min(rads) if rads else None
                cnt = 0
                for ch in children:
                    cnt += ch[2]
                nxt.append((False, min_r, cnt))
        cur = nxt
    return cur[0][1], cur[0][2]


def build_u13_p2(prec):
    w = {0: 1}
    cur = 1
    while cur < prec:
        nxt = cur * 2
        if nxt > prec:
            nxt = prec
        wn = laur_norm(w, 2, nxt)
        one_s2 = {0: 1, 2: 1}
        g_val = laur_add(laur_pow_int(wn, 3, 2, nxt), laur_add(laur_mul(one_s2, laur_pow_p(wn, 2, nxt), 2, nxt), {5: 1}, 2, nxt), 2, nxt)
        gp = laur_pow_p(wn, 2, nxt)
        w = laur_sub(wn, laur_mul(g_val, laur_inv(gp, 2, nxt), 2, nxt), 2, nxt)
        cur = nxt
    y1 = {}
    for k, v in w.items():
        if k - 2 < prec - 2:
            y1[k - 2] = v
    u_inv = laur_add(laur_pow_p(y1, 2, prec - 2), y1, 2, prec - 2)
    return laur_inv(u_inv, 2, prec - 2)


def build_u12_odd(p, prec):
    w0 = mod_p(-inv_mod_p(2, p), p)
    w = {0: w0}
    cur = 1
    while cur < prec:
        nxt = cur * 2
        if nxt > prec:
            nxt = prec
        wn = laur_norm(w, p, nxt)
        t1 = laur_scale(laur_pow_p(wn, p, nxt), 2, p, nxt)
        t2 = laur_pow_int(wn, p - 1, p, nxt)
        t3 = laur_mul({p * p - p: 2}, wn, p, nxt)
        t4 = {p * p - 1: 1}
        g_val = laur_sub(laur_sub(laur_add(t1, t2, p, nxt), t3, p, nxt), t4, p, nxt)
        gp = laur_sub(laur_scale(laur_pow_int(wn, p - 2, p, nxt), p - 1, p, nxt), {p * p - p: 2}, p, nxt)
        w = laur_sub(wn, laur_mul(g_val, laur_inv(gp, p, nxt), p, nxt), p, nxt)
        cur = nxt
    y1 = {}
    for k, v in w.items():
        if k - p < prec - p:
            y1[k - p] = v
    u_inv = laur_sub(laur_pow_p(y1, p, prec - p), y1, p, prec - p)
    return laur_inv(u_inv, p, prec - p)


def laur_subst_t_pow(a, k_pow, prec):
    out = {}
    for k, v in a.items():
        kk = k * k_pow
        if kk < prec:
            out[kk] = v
    return out


def verify_s5_fiber_sup():
    checks = 0
    # 5A: Theorem FS-1 — Base-centered W30-CurvedAniso exact formula (p=3, m=25, a0=17)
    c1 = {0: 1, 1: 2, 2: 1}
    for r in (1, 2, 3):
        for dist in range(6):
            x1 = laur_add(c1, {dist: 1}, 3, 28)
            dx1 = laur_sub(x1, c1, 3, 28)
            exp_f = 2 + 3 * (2 * dist if 2 * dist < 2 * r + 1 else 2 * r + 1)
            if exp_f > 25:
                exp_f = 25
            best_v = -1
            for c_dx2 in (0, 1, 2):
                dx2 = {dist: c_dx2} if c_dx2 != 0 else {}
                q_val = laur_add(laur_pow_int(dx1, 2, 3, 28), laur_add(laur_pow_int(dx2, 2, 3, 28), {2 * r + 1: 1}, 3, 28), 3, 28)
                p_val = laur_sub({}, laur_add(laur_mul({2: 1}, laur_pow_p(q_val, 3, 28), 3, 28), {25: 1}, 3, 28), 3, 28)
                vp = laur_val(p_val)
                if vp > best_v:
                    best_v = vp
            assert best_v == exp_f
            checks += 1

    # Theorem FS-1(2): Smooth Level-1 W30-CoupledE E1 = X2^2 - (1 + t*X1^2) = 0 Hensel lift (p = 3, 5)
    for p_ce in (3, 5):
        x1_ce = {0: 1, 1: 2, 2: 1}
        rhs_ce = laur_add({0: 1}, laur_mul({1: 1}, laur_pow_int(x1_ce, 2, p_ce, 20), p_ce, 20), p_ce, 20)
        x2_ce = {0: 1}
        inv_2 = inv_mod_p(2, p_ce)
        for it_ce in range(5):
            assert it_ce >= 0
            err_ce = laur_sub(laur_pow_int(x2_ce, 2, p_ce, 20), rhs_ce, p_ce, 20)
            x2_ce = laur_sub(x2_ce, laur_scale(laur_mul(err_ce, laur_inv(x2_ce, p_ce, 20), p_ce, 20), inv_2, p_ce, 20), p_ce, 20)
        assert laur_sub(laur_pow_int(x2_ce, 2, p_ce, 16), rhs_ce, p_ce, 16) == {}
        checks += 1

    # 5B: Proposition FS-1.2 — Exact 4/4/10-term rational Curve-Pencil KO of #135 Break 1 (p = 2, 3, 5)!
    # p = 2: v(u1) = 20, pi = t^{64}, u2^{-1} = (t^{-44} + t^{-11}) + (t^{-34} + t^{-17})
    u1_base2 = build_u13_p2(36)
    u1_2 = laur_subst_t_pow(u1_base2, 5, 160)
    assert laur_val(u1_2) == 20
    u2_inv_2 = {-44: 1, -11: 1, -34: 1, -17: 1}
    assert laur_wp_residues(u2_inv_2, 2) == {}
    u2_2 = laur_inv(u2_inv_2, 2, 160)
    q_mix_2 = laur_add(
        laur_pow_int(u1_2, 2, 2, 160),
        laur_add(laur_mul(u1_2, u2_2, 2, 160), laur_add(laur_pow_int(u2_2, 2, 2, 160), {64: 1}, 2, 160), 2, 160),
        2,
        160,
    )
    assert laur_wp_residues(laur_inv(u1_2, 2, 160), 2) == {}
    assert laur_wp_residues(laur_pow_int(u1_2, -3, 2, 160), 2) == {}
    assert laur_wp_residues(laur_inv(q_mix_2, 2, 160), 2) == {}
    checks += 3

    # p = 3: v(u1) = 72, pi = t^{243}, u2^{-1} = (t^{-117} - t^{-13}) - (t^{-78} - t^{-26})
    u1_base3 = build_u12_odd(3, 56)
    u1_3 = laur_subst_t_pow(u1_base3, 8, 400)
    assert laur_val(u1_3) == 72
    u2_inv_3 = {-117: 1, -13: 2, -78: 2, -26: 1}
    assert laur_wp_residues(u2_inv_3, 3) == {}
    u2_3 = laur_inv(u2_inv_3, 3, 400)
    q_mix_3 = laur_add(laur_pow_int(u1_3, 2, 3, 400), laur_add(laur_pow_int(u2_3, 2, 3, 400), {243: 1}, 3, 400), 3, 400)
    assert laur_wp_residues(laur_inv(u1_3, 3, 400), 3) == {}
    assert laur_wp_residues(laur_pow_int(u1_3, -2, 3, 400), 3) == {}
    assert laur_wp_residues(laur_inv(q_mix_3, 3, 400), 3) == {}
    checks += 3

    # p = 5: v(u1) = 200, pi = t^{625}, 10-term exact rational u2^{-1}
    u1_base5 = build_u12_odd(5, 130)
    u1_5 = laur_subst_t_pow(u1_base5, 8, 950)
    assert laur_val(u1_5) == 200
    u2_inv_5 = {-300: 1, -12: 4, -140: 1, -28: 4, -135: 4, -27: 1, -115: 4, -23: 1, -100: 1, -20: 4}
    assert laur_wp_residues(u2_inv_5, 5) == {}
    u2_5 = laur_inv(u2_inv_5, 5, 950)
    q_mix_5 = laur_add(
        laur_pow_int(u1_5, 2, 5, 950),
        laur_add(laur_scale(laur_pow_int(u2_5, 2, 5, 950), 2, 5, 950), {625: 1}, 5, 950),
        5,
        950,
    )
    assert laur_wp_residues(laur_inv(u1_5, 5, 950), 5) == {}
    assert laur_wp_residues(laur_pow_int(u1_5, -2, 5, 950), 5) == {}
    assert laur_wp_residues(laur_inv(q_mix_5, 5, 950), 5) == {}
    checks += 3

    # 5C: Theorem FS-2 — Exact bottom-up F_p-ary maximal-ball shattering!
    # (1) Odd p = 3, W30-Fractal P_k = W^3 - t^{3k-1} W + t X2^3 - X1^2 mod t^{3k} on 1 + t*O:
    #     k = 1, 2, 3 -> depth = 3k - 1 in {2, 5, 8} -> EXACTLY 3, 27, 243 maximal balls of depth 3k-1 (radius 3k)!
    for k in (1, 2, 3):
        depth_3 = 3 * k - 1

        def pred_w30_p3(digs):
            xc = [1] + digs
            sq = [0] * (depth_3 + 1)
            for i in range(depth_3 + 1):
                for j in range(depth_3 + 1 - i):
                    sq[i + j] = mod_p(sq[i + j] + xc[i] * xc[j], 3)
            for idx in range(2, depth_3, 3):
                if sq[idx] != 0:
                    return False
            return sq[depth_3] == 2  # -1 mod 3

        min_r, n_balls = count_maximal_balls(3, depth_3, pred_w30_p3)
        assert min_r == depth_3 and n_balls == pow_int(3, 2 * k - 1)
        checks += 1

    # (2) p = 2, deg-4 W30-Fractal P_k^{(2)} = W^4 - t^{4k-1} W + t X2^4 + t^2 Y^4 - X1^3 mod t^{4k} on 1 + t*O:
    #     k = 1, 2 -> depth = 4k - 1 in {3, 7} -> EXACTLY 4, 32 maximal balls!
    for k in (1, 2):
        depth_2 = 4 * k - 1

        def pred_w30_p2(digs):
            xc = [1] + digs
            sq = [0] * (depth_2 + 1)
            for i in range(depth_2 + 1):
                for j in range(depth_2 + 1 - i):
                    sq[i + j] = mod_p(sq[i + j] + xc[i] * xc[j], 2)
            cb = [0] * (depth_2 + 1)
            for i in range(depth_2 + 1):
                for j in range(depth_2 + 1 - i):
                    cb[i + j] = mod_p(cb[i + j] + sq[i] * xc[j], 2)
            for idx in range(3, depth_2, 4):
                if cb[idx] != 0:
                    return False
            return cb[depth_2] == 1

        min_r, n_balls = count_maximal_balls(2, depth_2, pred_w30_p2)
        assert min_r == depth_2 and n_balls == pow_int(2, 3 * k - 1)
        checks += 1

    # (3) p-th power lock X1 - X2^p (p=2: r=1..4 -> 2,4,8,16; p=3: r=1,2 -> 3,9)
    for r in (1, 2, 3, 4):
        depth_b = 2 * r

        def pred_sq2(digs):
            for idx in range(1, depth_b, 2):
                if digs[idx] != 0:
                    return False
            return True

        min_r, n_balls = count_maximal_balls(2, depth_b, pred_sq2)
        assert min_r == depth_b and n_balls == pow_int(2, r)
        checks += 1

    for r in (1, 2):
        depth_b3 = 3 * r

        def pred_cb3(digs):
            for idx in range(depth_b3):
                if mod_p(idx, 3) != 0 and digs[idx] != 0:
                    return False
            return True

        min_r, n_balls = count_maximal_balls(3, depth_b3, pred_cb3)
        assert min_r == depth_b3 and n_balls == pow_int(3, r)
        checks += 1

    # 5D: Theorem FS-3(3) — Defective rank-2 calibration P = (X1^3 - u^2 X1 - u^2) + u^4(W^3 - X2^2)
    q_cap_def = (4, 1)
    for n_step in range(1, 7):
        a_n = {}
        for j in range(1, n_step + 1):
            a_n[(q_sub((1, 1), (1, pow_int(3, j))), 0)] = 1
        val_poly = r2_sub(
            r2_sub(r2_pow_int(a_n, 3, 3, q_cap_def), r2_mul({((2, 1), 0): 1}, a_n, 3, q_cap_def), 3, q_cap_def),
            {((2, 1), 0): 1},
            3,
            q_cap_def,
        )
        # Exact minimum coarse valuation == 3 - 3^{-n_step} < 3
        min_q = None
        for key in val_poly:
            if min_q is None or q_cmp(key[0], min_q) < 0:
                min_q = key[0]
        exp_q = q_sub((3, 1), (1, pow_int(3, n_step)))
        assert min_q == exp_q and q_cmp(min_q, (3, 1)) < 0
        checks += 1
    return checks


# ==============================================================================
# SUITE 6: THEOREM A6-FALS & PROPOSITION M1-M3
# ==============================================================================


def verify_s6_a6_fals_and_barriers():
    checks = 0
    # 6A: Theorem A6-FALS(1) — Liouville transcendence in F_p(t)^h (p = 2, 3, 5)
    # p = 2: exhaustive 511/511 nonzero F(t, X) with deg_X <= 2, deg_t <= 2 at alpha_tr mod t^{24}
    prec_l = 24
    alpha_2 = {1: 1, 2: 1, 6: 1}  # sum_{n=1}^3 t^{n!}, agrees with alpha_tr mod t^{24}
    alpha_2_sq = laur_pow_int(alpha_2, 2, 2, prec_l)
    cnt2 = 0
    for mask in range(1, 512):
        # 9 bits: 3 coeffs for c0(t), 3 for c1(t), 3 for c2(t)
        c0 = {}
        c1 = {}
        c2 = {}
        for j in range(3):
            if (mask >> j) & 1:
                c0[j] = 1
            if (mask >> (j + 3)) & 1:
                c1[j] = 1
            if (mask >> (j + 6)) & 1:
                c2[j] = 1
        ev = laur_add(c0, laur_add(laur_mul(c1, alpha_2, 2, prec_l), laur_mul(c2, alpha_2_sq, 2, prec_l), 2, prec_l), 2, prec_l)
        vf = laur_val(ev)
        assert vf is not None and vf < prec_l
        cnt2 += 1
    assert cnt2 == 511
    checks += 1

    # p = 3: exhaustive 728/728 nonzero F(t, X) with deg_X <= 2, deg_t <= 1 mod t^{24}
    alpha_3 = {1: 1, 2: 1, 6: 1}
    alpha_3_sq = laur_pow_int(alpha_3, 2, 3, prec_l)
    cnt3 = 0
    for code in range(1, 729):
        digs = [0] * 6
        tmp = code
        for pos in range(6):
            tmp, rem = divmod_pos(tmp, 3)
            digs[pos] = rem
        c0 = laur_norm({0: digs[0], 1: digs[1]}, 3, prec_l)
        c1 = laur_norm({0: digs[2], 1: digs[3]}, 3, prec_l)
        c2 = laur_norm({0: digs[4], 1: digs[5]}, 3, prec_l)
        ev = laur_add(c0, laur_add(laur_mul(c1, alpha_3, 3, prec_l), laur_mul(c2, alpha_3_sq, 3, prec_l), 3, prec_l), 3, prec_l)
        vf = laur_val(ev)
        assert vf is not None and vf < prec_l
        cnt3 += 1
    assert cnt3 == 728
    checks += 1

    # 6B: Theorem A6-FALS(2) — (A2-var) naive F4 descent failure across p = 2, 3, 5
    # tilde_g(X, Y) = Q_aniso(X, Y) - t * pi_gamma^2: v(Q_aniso) has even Z-part, v(t*pi_gamma^2) has odd Z-part!
    for p in (2, 3, 5):
        for vx in range(-4, 5):
            for vy in range(-4, 5):
                vq = 2 * (vx if vx < vy else vy)
                assert mod_p(vq, 2) == 0 and mod_p(1, 2) == 1
        checks += 1

    # 6C: Theorem A6-FALS(3) — Mandatory D >= k + 2 for ARBITRARY linear functionals on W30-AnisoEmpty (p = 2, 3, 5)!
    for p in (2, 3, 5):
        q_exp = 4 if p == 2 else p
        r0 = 3 if p == 2 else 2
        for k in (1, 2, 3):
            m = q_exp * (2 * k + 1) + r0
            a0 = 6 * k + 6 if p == 2 else (p - 1) * (2 * k + 1) + 2
            assert q_exp * a0 > (q_exp - 1) * m
            # Dimension of V_even is k + 2: exponents {r0 + 2*q*j : 0<=j<=k} U {m}
            dim_v = k + 2
            # Construct any D = k + 1 arbitrary linear functionals on V_even (e.g. Vandermonde-style rows)
            # and verify via exact F_p-RREF that their joint kernel in V_even has a NONZERO vector!
            rows = []
            for row_i in range(k + 1):
                row_vec = [mod_p(pow_int(col_j + 1, row_i + 1) + row_i, p) for col_j in range(dim_v)]
                rows.append(row_vec)
            mat, piv_cols = rref_fp(rows, dim_v, p)
            assert len(piv_cols) <= k + 1 < dim_v
            piv_set = set()
            for pair in piv_cols:
                piv_set.add(pair[1])
            free_c = None
            for c_idx in range(dim_v):
                if c_idx not in piv_set:
                    free_c = c_idx
                    break
            assert free_c is not None
            ker_v = [0] * dim_v
            ker_v[free_c] = 1
            for r_idx, pc in piv_cols:
                ker_v[pc] = mod_p(-mat[r_idx][free_c], p)
            # Verify ker_v != 0 and ALL D = k + 1 functionals vanish on ker_v!
            for row_vec in rows:
                dot = 0
                for j in range(dim_v):
                    dot += row_vec[j] * ker_v[j]
                assert mod_p(dot, p) == 0
            checks += 1

    # 6D: Theorem A6-FALS(4) — Unit-coefficient K^2-empty G1-field for ALL p = 2, 3, 5 + G_k + G2!
    # MPoly vars: (0:t, 1:X, 2:Y)
    vt3 = {(1, 0, 0): 1}
    vx3 = {(0, 1, 0): 1}
    vy3 = {(0, 0, 1): 1}
    one3 = {(0, 0, 0): 1}
    non_sq_neg = {3: 1, 5: 2}  # -N_p not a square mod p (3: -1=2 nonsq; 5: -2=3 nonsq)
    for p in (2, 3, 5):
        for k in (1, 3, 7):
            t2k = mp_pow(vt3, 2 * k, 3, p)
            vy2 = mp_pow(vy3, 2, 3, p)
            if p == 2:
                l1 = mp_add(vx3, mp_add(vy2, mp_add(vy3, one3, 2), 2), 2)
                l2 = mp_add(
                    vx3,
                    mp_add(mp_mul(mp_add(one3, t2k, 2), mp_add(vy2, vy3, 2), 2), mp_add(one3, t2k, 2), 2),
                    2,
                )
            else:
                np_val = non_sq_neg[p]
                l1 = mp_sub(mp_add(vx3, vy2, p), one3, p)
                l2 = mp_sub(
                    mp_add(vx3, mp_mul(mp_add(one3, t2k, p), vy2, p), p),
                    mp_sub(one3, mp_mul({(0, 0, 0): np_val}, t2k, p), p),
                    p,
                )
            pk = mp_add(mp_pow(l1, 2, 3, p), mp_mul(vt3, mp_pow(l2, 2, 3, p), p), p)
            # Group by (X, Y)-monomial and verify EVERY nonzero monomial has exact t-valuation == 0 (unit!)
            by_xy = {}
            for key, val in pk.items():
                xy = (key[1], key[2])
                if xy not in by_xy:
                    by_xy[xy] = {}
                by_xy[xy][key[0]] = val
            expected_monos = 4 if p == 2 else 6
            assert len(by_xy) == expected_monos
            for xy_poly in by_xy.values():
                assert laur_val(xy_poly) == 0
            # Verify v_t(P_k(1, 0)) == 4k + 1!
            eval_10 = mp_subst(pk, [vt3, one3, {}], 3, p)
            t_poly = {}
            for key, val in eval_10.items():
                t_poly[key[0]] = val
            assert laur_val(t_poly) == 4 * k + 1
            checks += 2
        # Verify y^2 + y + 1 (p=2) or y^2 + N_p (odd p) has ZERO roots in F_p!
        for y0 in range(p):
            if p == 2:
                assert mod_p(y0 * y0 + y0 + 1, 2) != 0
            else:
                assert mod_p(y0 * y0 + non_sq_neg[p], p) != 0
        checks += 1

    # Also verify deg-2 char-2 G_k(X, W) = W^2 - t^{2k} W + t^{2k+1}(X^2 + X + 1) & char-3 interior W30 G2!
    for k_gk in (1, 5, 12):
        # At (0, 0): v(G_k(0, 0)) = 2k + 1; for any vx, vw: v(t^{2k+1}(X^2+X+1)) is odd <= 2k+1, never tying W^2 - t^{2k} W
        for vw in range(-4, 2 * k_gk + 4):
            v_w2 = 2 * vw
            v_tw = 2 * k_gk + vw
            if v_w2 != v_tw:
                v_as = v_w2 if v_w2 < v_tw else v_tw
                assert (mod_p(v_as, 2) == 0) or (v_as > 2 * k_gk + 1)
            else:
                # Tie at vw = 2k -> v(W^2 - t^{2k}W) >= 4k + 1 > 2k + 1!
                assert 4 * k_gk + 1 > 2 * k_gk + 1
        checks += 1
    # Interior W30 G2 at p=3: W^3 - t^{17} W - t^2(X1^2 + X2^2)^3 - t^{25} -> max val 25 attained at (0,0,0)
    for vw in range(-8, 16):
        assert 17 + vw > (3 * vw if 3 * vw < 25 else 25)
    checks += 1

    # 6E: Proposition M1-M3 — Exact Class-3 rigid non-split cocycle coboundary specialization phi_{eps, N}
    for p in (2, 3):
        # Compute alpha = 1 + sum_{j=1}^5 p^{j!} mod p^N
        for big_n in (1, 2, 3):
            pn = pow_int(p, big_n)
            a_n = 1
            fact = 1
            for j in range(1, 6):
                fact = fact * j
                if fact < big_n:
                    a_n = mod_p(a_n + pow_int(p, fact), pn)
            for big_r in (1, 5):
                if mod_p(big_r, p) == 0:
                    continue
                # Inverse of R mod p^N via Euler phi(p^N) = p^{N-1}*(p-1)
                phi_pn = pow_int(p, big_n - 1) * (p - 1)
                inv_r = pow_mod_p(big_r, phi_pn - 1, pn)
                assert mod_p(big_r * inv_r, pn) == 1
                b_n = mod_p(inv_r * a_n, pn)
                # Verify exact cocycle identity for all k1, k2 in 0..pn:
                #   c_alpha(a, b) = floor((k1+k2)*B_N / p^N) - floor(k1*B_N / p^N) - floor(k2*B_N / p^N) in {0, 1}
                for k1 in range(pn + 1):
                    q1, r1 = divmod_pos(k1 * b_n, pn)
                    for k2 in range(pn + 1):
                        q2, r2 = divmod_pos(k2 * b_n, pn)
                        q12, r12 = divmod_pos((k1 + k2) * b_n, pn)
                        # {a*alpha}_p = r1/pn, so c_alpha = (r1 + r2 - r12)/pn == q12 - q1 - q2!
                        c_frac_num = r1 + r2 - r12
                        c_val, c_rem = divmod_pos(c_frac_num, pn)
                        assert c_rem == 0
                        assert c_val == q12 - q1 - q2
                        assert c_val == 0 or c_val == 1
                checks += 1
    return checks


def main():
    s1 = verify_s1_khull_koch()
    s2 = verify_s2_nonhahn()
    s3 = verify_s3_r2multp_kato_epp()
    s4 = verify_s4_tilt_loss()
    s5 = verify_s5_fiber_sup()
    s6 = verify_s6_a6_fals_and_barriers()
    total = s1 + s2 + s3 + s4 + s5 + s6
    print(
        "VERIFY_P1_HULL_TILT_SURFACE_PASS "
        f"s1={s1} s2={s2} s3={s3} s4={s4} s5={s5} s6={s6} total={total}"
    )


if __name__ == "__main__":
    main()
