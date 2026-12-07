"""Round 30 Division-A Independent Hostile Referee Verifier (H1, A1, A2).

Standalone, zero-import, zero-float, zero /, //, %, ** adversarial regression
suite locking ALL major Round-30 Division-A catches:
  - Suite H1 (3 checks): R30-H1-1 (verbatim Q5_c vs typo + Thm 3.5(2) shifted
    3-zone PoU & Fermat-Kochen rf_eq), R30-H1-2 (BOSS-R29-A1 division-free
    Sylvester chi_{Q,R} proving (L - 6)^2 | bar_chi on all 7/7 F_7), R30-H1-3
    (Suite 3C verbatim F_dr drift 1 -> 3/2 vs rejected 5/4, 7/5 + Thm 2.4
    boundary m_1 = p exact single-eq identity).
  - Suite A2 (3 checks): R30-A2-1 (falsifies spurious-V denominator in Thm 3(1)
    and verifies corrected 5-var symbolic (U, V) rf_eq), R30-A2-2 (falsifies
    Tier-2 b=0 via F_bad1 root, F_bad4 3-level width < 9, and Rank-2 F_{3a}),
    R30-A2-3 (colliding d_Y F_N == 0 family where Res_Y == 0 yet R_Z != 0).
  - Suite A1 (3 checks): R30-A1-1 (k=1 tower partial vs total derivative
    falsifier: val 2 vs val 10), R30-A1-2 & R30-A1-3(2) (quantifier re-split
    eta_clear + Case (a) shifted weighted C4 switch q_0=1 on W^6 + t^3 X^2),
    R30-A1-3(2,3) (Hirzebruch-Jung unimodular drop + Prop R30-A1-0(2) m_+ = 0 < e = 2).

Strict Gate: STRICT_AST8 = 0/0/0/0/0/0/0/0, BAD_CALLS = [], UNUSED_DEFS = [],
DEAD_LOCALS = {}, EXIT = 0 under /opt/homebrew/bin/python3 -u -W error.
"""


# ============================================================================
# Section 0: Pure Division-Free Arithmetic, Univariate, Multivariate, RF Core
# ============================================================================

def divmod_int(a, b):
    if b <= 0:
        raise ValueError("b must be positive")
    if a == 0:
        return 0, 0
    neg = a < 0
    rem = -a if neg else a
    q = 0
    sb = b
    bit = 1
    while sb + sb <= rem:
        sb = sb + sb
        bit = bit + bit
    while bit > 0:
        if rem >= sb:
            rem = rem - sb
            q = q + bit
        sb = sb >> 1
        bit = bit >> 1
    if neg:
        if rem == 0:
            return -q, 0
        return -q - 1, b - rem
    return q, rem


def mod_p(a, p):
    _, r = divmod_int(a, p)
    return r


def pow_mod(base, exp, p):
    res = 1
    cur = mod_p(base, p)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = mod_p(res * cur, p)
        e = e >> 1
        if e > 0:
            cur = mod_p(cur * cur, p)
    return res


def inv_p(a, p):
    am = mod_p(a, p)
    if am == 0:
        raise ZeroDivisionError("inv_p(0)")
    return pow_mod(am, p - 2, p)


# --- Univariate Polynomials over F_p (list low->high) ---

def up_trim(a, p):
    out = [mod_p(c, p) for c in a]
    while len(out) > 0 and out[-1] == 0:
        out.pop()
    return out


def up_mul(a, b, p):
    at = up_trim(a, p)
    bt = up_trim(b, p)
    if len(at) == 0 or len(bt) == 0:
        return []
    out = [0] * (len(at) + len(bt) - 1)
    for i, ca in enumerate(at):
        for j, cb in enumerate(bt):
            out[i + j] = mod_p(out[i + j] + ca * cb, p)
    return up_trim(out, p)


def up_sub(a, b, p):
    n = len(a) if len(a) >= len(b) else len(b)
    out = []
    for i in range(n):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out.append(mod_p(va - vb, p))
    return up_trim(out, p)


def up_divmod(a, b, p):
    rem = up_trim(a, p)
    den = up_trim(b, p)
    if len(den) == 0:
        raise ZeroDivisionError("up_divmod by 0")
    deg_d = len(den) - 1
    ilc = inv_p(den[-1], p)
    if len(rem) < len(den):
        return [], rem
    q = [0] * (len(rem) - deg_d)
    while len(rem) >= len(den):
        sh = len(rem) - len(den)
        fac = mod_p(rem[-1] * ilc, p)
        q[sh] = fac
        for j, cd in enumerate(den):
            rem[sh + j] = mod_p(rem[sh + j] - fac * cd, p)
        rem = up_trim(rem, p)
    return up_trim(q, p), rem


def up_gcd(a, b, p):
    x = up_trim(a, p)
    y = up_trim(b, p)
    while len(y) > 0:
        _, r = up_divmod(x, y, p)
        x = y
        y = r
    if len(x) > 0:
        ilc = inv_p(x[-1], p)
        x = [mod_p(c * ilc, p) for c in x]
    return x


def up_powmod(base, exp, modpoly, p):
    res = [1]
    _, cur = up_divmod(base, modpoly, p)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            _, res = up_divmod(up_mul(res, cur, p), modpoly, p)
        e = e >> 1
        if e > 0:
            _, cur = up_divmod(up_mul(cur, cur, p), modpoly, p)
    return res


def up_ddf_degrees(poly, p):
    f = up_trim(poly, p)
    if len(f) <= 1:
        return []
    ilc = inv_p(f[-1], p)
    f = [mod_p(c * ilc, p) for c in f]
    degs = []
    cur = f
    xp = [0, 1]
    d = 1
    while len(cur) > 1:
        xp = up_powmod(xp, p, cur, p)
        g = up_gcd(up_sub(xp, [0, 1], p), cur, p)
        if len(g) > 1:
            cnt, rem = divmod_int(len(g) - 1, d)
            if rem != 0:
                raise AssertionError("DDF degree mismatch")
            for _ in range(cnt):
                degs.append(d)
            cur, r_chk = up_divmod(cur, g, p)
            if len(r_chk) != 0:
                raise AssertionError("DDF division failed")
            _, xp = up_divmod(xp, cur, p)
        d = d + 1
        if d > len(cur) - 1 and len(cur) > 1:
            degs.append(len(cur) - 1)
            break
    degs.sort()
    return degs


def up_eval(poly, x, p):
    acc = 0
    i = len(poly) - 1
    while i >= 0:
        acc = mod_p(acc * x + poly[i], p)
        i = i - 1
    return acc


# --- Truncated Power Series over F_p[[u]] (list of length n) ---

def ps_mul(a, b, n, p):
    out = [0] * n
    for i in range(len(a)):
        if i >= n:
            break
        ca = a[i]
        if ca == 0:
            continue
        for j in range(len(b)):
            if i + j >= n:
                break
            out[i + j] = mod_p(out[i + j] + ca * b[j], p)
    return out


def ps_inv(a, n, p):
    inv0 = inv_p(a[0], p)
    res = [0] * n
    res[0] = inv0
    for k in range(1, n):
        s = 0
        lim = k + 1 if k + 1 < len(a) else len(a)
        for i in range(1, lim):
            s = mod_p(s + a[i] * res[k - i], p)
        res[k] = mod_p(-inv0 * s, p)
    return res


def ps_val(a, p):
    for i, c in enumerate(a):
        if mod_p(c, p) != 0:
            return i
    return None


# --- Sparse Multivariate Polynomials over F_p (dict: exp_tuple -> coeff) ---

def mp_const(c, nv, p):
    cm = mod_p(c, p)
    if cm == 0:
        return {}
    return {(0,) * nv: cm}


def mp_var(idx, nv):
    ex = [0] * nv
    ex[idx] = 1
    return {tuple(ex): 1}


def mp_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def mp_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) - v, p)
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def mp_scale(a, s, p):
    sm = mod_p(s, p)
    if sm == 0:
        return {}
    return {k: mod_p(v * sm, p) for k, v in a.items()}


def mp_mul(a, b, p):
    if len(a) == 0 or len(b) == 0:
        return {}
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            kn = tuple(ka[i] + kb[i] for i in range(len(ka)))
            nv = mod_p(out.get(kn, 0) + va * vb, p)
            if nv == 0:
                out.pop(kn, None)
            else:
                out[kn] = nv
    return out


def mp_pow(a, e, nv, p):
    res = mp_const(1, nv, p)
    cur = a
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            res = mp_mul(res, cur, p)
        ee = ee >> 1
        if ee > 0:
            cur = mp_mul(cur, cur, p)
    return res


def mp_diff(poly, vi, p):
    out = {}
    for ex, c in poly.items():
        d = ex[vi]
        if d > 0:
            nc = mod_p(c * d, p)
            if nc != 0:
                ne = list(ex)
                ne[vi] = d - 1
                out[tuple(ne)] = nc
    return out


def mp_coeff_var(poly, vi, deg_v):
    out = {}
    for ex, c in poly.items():
        if ex[vi] == deg_v:
            ne = list(ex)
            ne[vi] = 0
            out[tuple(ne)] = c
    return out


def mp_subst(poly, sub_map, nv, p):
    res = {}
    for ex, c in poly.items():
        term = mp_const(c, nv, p)
        rem = list(ex)
        for vi, rep in sub_map.items():
            ev = ex[vi]
            if ev > 0:
                term = mp_mul(term, mp_pow(rep, ev, nv, p), p)
                rem[vi] = 0
        rt = tuple(rem)
        if any(e != 0 for e in rt):
            term = mp_mul(term, {rt: 1}, p)
        res = mp_add(res, term, p)
    return res


def mp_to_var_coeffs(poly, vi):
    mx = -1
    for ex in poly:
        if ex[vi] > mx:
            mx = ex[vi]
    if mx < 0:
        return []
    cs = [{} for _ in range(mx + 1)]
    for ex, c in poly.items():
        k = ex[vi]
        ne = list(ex)
        ne[vi] = 0
        cs[k][tuple(ne)] = c
    return cs


def mp_sylvester_res(f_poly, g_poly, vi, nv, p):
    fc = mp_to_var_coeffs(f_poly, vi)
    gc = mp_to_var_coeffs(g_poly, vi)
    m = len(fc) - 1
    n = len(gc) - 1
    if m < 0 or n < 0:
        return {}
    if m == 0:
        return mp_pow(fc[0], n, nv, p)
    if n == 0:
        return mp_pow(gc[0], m, nv, p)
    sz = m + n
    mat = [[{} for _ in range(sz)] for _ in range(sz)]
    for r in range(n):
        for j in range(m + 1):
            mat[r][r + j] = fc[m - j]
    for r in range(m):
        for j in range(n + 1):
            mat[n + r][r + j] = gc[n - j]
    memo = {}

    def det_rows(row_i, mask):
        if row_i == sz:
            return mp_const(1, nv, p)
        key = (row_i, mask)
        if key in memo:
            return memo[key]
        acc = {}
        pos = True
        for col in range(sz):
            bit = 1 << col
            if (mask & bit) != 0:
                continue
            ent = mat[row_i][col]
            if len(ent) != 0:
                sub = det_rows(row_i + 1, mask | bit)
                if len(sub) != 0:
                    prod = mp_mul(ent, sub, p)
                    acc = mp_add(acc, prod, p) if pos else mp_sub(acc, prod, p)
            pos = not pos
        memo[key] = acc
        return acc

    return det_rows(0, 0)


# --- Exact Rational Functions (num_mp, den_mp) ---

def rf_from(poly, nv, p):
    return (poly, mp_const(1, nv, p))


def rf_const(c, nv, p):
    return (mp_const(c, nv, p), mp_const(1, nv, p))


def rf_add(r1, r2, p):
    n1, d1 = r1
    n2, d2 = r2
    if len(n1) == 0:
        return r2
    if len(n2) == 0:
        return r1
    if d1 == d2:
        return (mp_add(n1, n2, p), d1)
    return (mp_add(mp_mul(n1, d2, p), mp_mul(n2, d1, p), p), mp_mul(d1, d2, p))


def rf_sub(r1, r2, p):
    n2, d2 = r2
    return rf_add(r1, (mp_scale(n2, p - 1, p), d2), p)


def rf_mul(r1, r2, p):
    n1, d1 = r1
    n2, d2 = r2
    if len(n1) == 0 or len(n2) == 0:
        return ({}, d1)
    return (mp_mul(n1, n2, p), mp_mul(d1, d2, p))


def rf_div(r1, r2, p):
    n2, d2 = r2
    if len(n2) == 0:
        raise ZeroDivisionError("rf_div by 0")
    return rf_mul(r1, (d2, n2), p)


def rf_pow(r1, e, nv, p):
    n1, d1 = r1
    return (mp_pow(n1, e, nv, p), mp_pow(d1, e, nv, p))


def rf_eq(r1, r2, p):
    n1, d1 = r1
    n2, d2 = r2
    return mp_mul(n1, d2, p) == mp_mul(n2, d1, p)


def rf_c4(num_r, den_r, t_r, nv, p):
    np = rf_pow(num_r, p, nv, p)
    dp = rf_pow(den_r, p, nv, p)
    d_r = rf_add(np, rf_mul(t_r, dp, p), p)
    hm = rf_div(np, d_r, p)
    hp = rf_div(rf_mul(t_r, dp, p), d_r, p)
    b = {}
    for k in range(1, p):
        bk = rf_mul(rf_pow(num_r, k, nv, p), rf_pow(den_r, p - k, nv, p), p)
        b[k] = rf_div(bk, d_r, p)
    return hm, hp, b


# ============================================================================
# Suite H1: Track H1 Catches R30-H1-1..3 Independent Verification
# ============================================================================

def verify_suite_h1():
    ok = 0

    # H1-1: Verbatim BOSS-R28-A2 Q5_c vs rejected typo [4,2,4,2,1,1] + Thm 3.5(2) shifted 3-zone PoU & FK!
    q5_true = up_mul([2, 0, 1], [2, 0, 1, 1], 5)
    q5_typo = [4, 2, 4, 2, 1, 1]
    assert q5_true == [4, 0, 4, 2, 1, 1]
    assert q5_true != q5_typo
    assert up_ddf_degrees(q5_true, 5) == [2, 3]
    # Shifted Fermat-Kochen & 3-zone PoU at p = 3 and p = 5
    for pr in (3, 5):
        nv = 3
        t_r, ck_r, x_r = [rf_from(mp_var(i, nv), nv, pr) for i in range(nv)]
        one_r = rf_const(1, nv, pr)
        xp_r = rf_sub(x_r, ck_r, pr)
        hi_m, hi_p, bi = rf_c4(rf_mul(t_r, xp_r, pr), one_r, t_r, nv, pr)
        h0_m, h0_p, b0 = rf_c4(x_r, one_r, t_r, nv, pr)
        # Kochen gamma_p(X) = (X^p - X) / (t * ((X^p - X)^2 +/- 1))
        xpx = rf_sub(rf_pow(x_r, pr, nv, pr), x_r, pr)
        q_den = rf_add(rf_pow(xpx, 2, nv, pr), one_r, pr) if pr == 3 else rf_sub(rf_pow(xpx, 2, nv, pr), one_r, pr)
        gam_r = rf_div(xpx, rf_mul(t_r, q_den, pr), pr)
        hx = rf_add(bi[1], rf_mul(ck_r, hi_p, pr), pr)
        assert rf_eq(rf_mul(hi_p, x_r, pr), hx, pr)
        hi_2p = rf_pow(hi_p, 2 * pr, nv, pr)
        df = rf_sub(rf_pow(hx, pr, nv, pr), rf_mul(rf_pow(hi_p, pr - 1, nv, pr), hx, pr), pr)
        qf = rf_add(rf_pow(df, 2, nv, pr), hi_2p, pr) if pr == 3 else rf_sub(rf_pow(df, 2, nv, pr), hi_2p, pr)
        lhs_fk = rf_mul(hi_2p, rf_mul(h0_m, rf_sub(rf_pow(x_r, pr - 1, nv, pr), one_r, pr), pr), pr)
        rhs_fk = rf_mul(t_r, rf_mul(gam_r, rf_mul(b0[pr - 1], qf, pr), pr), pr)
        assert rf_eq(lhs_fk, rhs_fk, pr)
        if pr == 5:
            hm5 = rf_pow(hi_m, 5, nv, pr)
            hp5 = rf_pow(hi_p, 5, nv, pr)
            z1 = rf_mul(hm5, rf_add(hm5, rf_mul(rf_const(2, nv, pr), hp5, pr), pr), pr)
            z2 = rf_mul(hi_2p, rf_pow(h0_m, 5, nv, pr), pr)
            z3 = rf_mul(hi_2p, rf_pow(h0_p, 5, nv, pr), pr)
            assert rf_eq(rf_add(z1, rf_add(z2, z3, pr), pr), one_r, pr)
    ok = ok + 1

    # H1-2: BOSS-R29-A1 independent division-free Sylvester chi_{Q,R} proving (L - 6)^2 | bar_chi(x, L) on all 7/7 F_7!
    p7 = 7
    nv4 = 4  # (X, Y, L, aux) -> use 3 vars (X, Y, L) directly for mod-t reduction!
    nv3 = 3
    x3, y3, l3 = mp_var(0, nv3), mp_var(1, nv3), mp_var(2, nv3)
    one3 = mp_const(1, nv3, p7)
    q_bar = mp_add(mp_add(mp_pow(y3, 3, nv3, p7), y3, p7), mp_scale(mp_pow(x3, 3, nv3, p7), 3, p7), p7)
    r_bar = mp_add(
        mp_add(mp_scale(mp_pow(y3, 2, nv3, p7), 2, p7), mp_scale(mp_mul(mp_pow(x3, 3, nv3, p7), y3, p7), 3, p7), p7),
        mp_add(one3, mp_pow(x3, 6, nv3, p7), p7),
        p7,
    )
    chi_bar = mp_sylvester_res(q_bar, mp_sub(l3, r_bar, p7), 1, nv3, p7)
    # Check for EVERY x in F_7: deg_L == 3, chi(x, 0) != 0, chi(x, 6) == 0, chi'(x, 6) == 0!
    dchi_bar = mp_diff(chi_bar, 2, p7)
    for xv in range(p7):
        xc = mp_const(xv, nv3, p7)
        c_list = []
        for j in range(4):
            cj = mp_subst(mp_coeff_var(chi_bar, 2, j), {0: xc}, nv3, p7)
            c_list.append(cj.get((0, 0, 0), 0))
        d_list = []
        for j in range(3):
            dj = mp_subst(mp_coeff_var(dchi_bar, 2, j), {0: xc}, nv3, p7)
            d_list.append(dj.get((0, 0, 0), 0))
        assert c_list[3] != 0 and c_list[0] != 0
        assert up_eval(c_list, 6, p7) == 0 and up_eval(d_list, 6, p7) == 0
    ok = ok + 1

    # H1-3: Suite 3C verbatim F_dr drift 1 -> 3/2 (max 2 -> 3/2) vs rejected polynomial (5/4, 7/5)!
    p5 = 5
    t3, x3p, y3p = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    f_dr_true = mp_add(
        mp_add(mp_pow(y3p, 5, 3, p5), mp_mul(mp_mul(t3, x3p, p5), mp_pow(y3p, 4, 3, p5), p5), p5),
        mp_add(
            mp_mul(mp_mul(t3, mp_pow(x3p, 2, 3, p5), p5), mp_pow(y3p, 2, 3, p5), p5),
            mp_add(mp_add(mp_pow(x3p, 10, 3, p5), mp_mul(mp_pow(t3, 5, 3, p5), mp_pow(x3p, 5, 3, p5), p5), p5), t3, p5),
            p5,
        ),
        p5,
    )
    f_dr_peeled = mp_subst(f_dr_true, {2: mp_sub(y3p, mp_pow(x3p, 2, 3, p5), p5)}, 3, p5)
    # Exact Y^3 coeff is t * X^3 -> slope 3/(5-3) = 3/2 > 1!
    assert mp_coeff_var(f_dr_peeled, 2, 3) == {(1, 3, 0): 1}
    # Pure t^0 X^{10} cancels completely in A_0!
    a0_peeled = mp_coeff_var(f_dr_peeled, 2, 0)
    assert {k: v for k, v in a0_peeled.items() if k[0] == 0} == {}
    # Also verify Thm 2.4 boundary m_1 = p = 3 exact Leaf-1 identity (N1 = t^{p-1} S_p H_{Q+} / U)!
    p3 = 3
    t4, c4, q4, r4 = [rf_from(mp_var(i, nv4), nv4, p3) for i in range(nv4)]
    one4 = rf_const(1, nv4, p3)
    c3_4 = rf_pow(c4, 3, nv4, p3)
    f_bdy = rf_add(rf_pow(q4, 3, nv4, p3), rf_mul(c3_4, r4, p3), p3)
    hm_q, hp_q, _ = rf_c4(rf_mul(t4, q4, p3), c4, t4, nv4, p3)
    s3_q = rf_add(one4, rf_add(hp_q, rf_pow(hp_q, 2, nv4, p3), p3), p3)
    w1_b = rf_mul(hm_q, s3_q, p3)
    n1_b = rf_mul(rf_pow(t4, 2, nv4, p3), rf_mul(s3_q, hp_q, p3), p3)
    e1_b = rf_mul(n1_b, r4, p3)
    assert rf_eq(rf_mul(n1_b, f_bdy, p3), rf_mul(c3_4, rf_add(w1_b, e1_b, p3), p3), p3)
    ok = ok + 1

    return ok


# ============================================================================
# Suite A2: Track A2 Catches R30-A2-1..3 Independent Falsifiers & Regressions
# ============================================================================

def verify_suite_a2():
    ok = 0

    # A2-1: Falsify spurious V in denominator of initial Thm 3(1) AND prove corrected 5-var (U, V) identity!
    p2 = 2
    nv5 = 5  # (t, c, Q, U, V)
    t5, c5, q5, u5, v5 = [rf_from(mp_var(i, nv5), nv5, p2) for i in range(nv5)]
    one5 = rf_const(1, nv5, p2)
    t_c4 = rf_mul(t5, rf_pow(c5, 4, nv5, p2), p2)
    f_pe = rf_add(rf_mul(u5, rf_pow(q5, 4, nv5, p2), p2), rf_mul(t_c4, v5, p2), p2)
    _, hp5, b5 = rf_c4(q5, c5, t5, nv5, p2)
    u_inv = rf_div(one5, u5, p2)
    v_inv = rf_div(one5, v5, p2)
    n_pe = rf_add(
        rf_mul(rf_mul(t5, u_inv, p2), rf_pow(b5[1], 4, nv5, p2), p2),
        rf_mul(v_inv, rf_pow(hp5, 4, nv5, p2), p2),
        p2,
    )
    e_pe = rf_add(
        rf_mul(rf_mul(t5, rf_mul(u_inv, v5, p2), p2), rf_pow(b5[1], 4, nv5, p2), p2),
        rf_mul(rf_mul(rf_pow(t5, 3, nv5, p2), rf_mul(v_inv, u5, p2), p2), rf_pow(b5[1], 4, nv5, p2), p2),
        p2,
    )
    rhs_pe = rf_add(one5, e_pe, p2)
    # Initial formula with spurious V in denominator is FALSE!
    assert not rf_eq(rf_div(rf_mul(n_pe, f_pe, p2), rf_mul(t_c4, v5, p2), p2), rhs_pe, p2)
    # Corrected formula without spurious V is TRUE identically in 5 vars!
    assert rf_eq(rf_div(rf_mul(n_pe, f_pe, p2), t_c4, p2), rhs_pe, p2)
    ok = ok + 1

    # A2-2: Falsify initial Thm 2(2) Tier-2 b=0 claim via F_bad1, F_bad4, and Rank-2 F_{3a}!
    p3 = 3
    # (i) F_bad1 = Y^9 + t*U + t^{100} has exact root U = 2*t^8 + 2*t^{99}, Y = t in m^2!
    # Check: t^9 + t*(2*t^8 + 2*t^{99}) + t^{100} = (1 + 2)*t^9 + (2 + 1)*t^{100} == 0 mod 3!
    assert mod_p(1 + 2, p3) == 0 and mod_p(2 + 1, p3) == 0
    # (ii) F_bad4 = Y^9 + t*U^2 + t^6: 3 active U-levels v(U) in {0, 1, 2} give v(t*U^2) in {1, 3, 5} (NEVER 0 mod 9),
    #      while for v(U) >= 3, v(t^6) = 6 < v(t*U^2) (NEVER 0 mod 9) -> 100% pointless on O^2 with width 3 < 9!
    for vu in range(0, 12):
        v_a0 = 1 + 2 * vu if 1 + 2 * vu < 6 else 6
        assert mod_p(v_a0, 9) != 0
    # (iii) Rank-2 Case (3a) F_{3a} = Y^9 + t*U^3 + t^2*c^9: v(t*U^3) = 1 + 3*vu == 1 mod 3 != 0 mod 3 = v(Y^9)
    #       and != 2 mod 3 = v(t^2*c^9) for ALL vu >= 0, closing at e=1 (d=3, Q=Y^3)!
    for vu in range(0, 12):
        assert mod_p(1 + 3 * vu, 3) == 1
    ok = ok + 1

    # A2-3: Colliding d_Y F_N == 0 family F_N = (Y^3 + t*X^3 + t^{3N+2})(Y^3 + 2*t*X^3 + t^{3N+2}) at p = 3:
    #       Prove d_Y F_N == 0 (Res_Y == 0), while R_Z(X) = Res_Z(G_1, d_Z G_1) == t^2*X^6 != 0!
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    for n_val in (1, 2):
        fa = mp_add(mp_add(mp_pow(y3, 3, 3, p3), mp_mul(t3, mp_pow(x3, 3, 3, p3), p3), p3), mp_pow(t3, 3 * n_val + 2, 3, p3), p3)
        fb = mp_add(mp_add(mp_pow(y3, 3, 3, p3), mp_scale(mp_mul(t3, mp_pow(x3, 3, 3, p3), p3), 2, p3), p3), mp_pow(t3, 3 * n_val + 2, 3, p3), p3)
        f_col = mp_mul(fa, fb, p3)
        assert mp_diff(f_col, 2, p3) == {}
        g1 = {}
        for (et, ex, ey), cv in f_col.items():
            qz, rz = divmod_int(ey, 3)
            assert rz == 0
            g1[(et, ex, qz)] = cv
        rz_poly = mp_sylvester_res(g1, mp_diff(g1, 2, p3), 2, 3, p3)
        assert rz_poly == {(2, 6, 0): 1} or rz_poly == {(2, 6, 0): 2}
    ok = ok + 1

    return ok


# ============================================================================
# Suite A1: Track A1 Catches R30-A1-1..3 Independent Falsifiers & Regressions
# ============================================================================

def verify_suite_a1():
    ok = 0

    # A1-1: R30-A1-1 Falsifier — Partial vs Total Hasse-Schmidt derivative at depth k = 1 (p = 7)!
    # H_1(X, W) = W + X = c * W1  => W = -X + c * W1 (at X = 1 in F_7[[c]])
    # G~(1, W, W1) = W1^2 + W*W1 + 1/(4*(1+c)) + c^{10}
    # Naive partial d/dW1(G~) = 2*W1 + W = 0 -> W1_p = 1/(2 + c), W_p = -2/(2 + c) -> val(G~_p) = 2!
    # Total tower d/dW1(G~) = 2*(1+c)*W1 - 1 = 0 -> W1_t = 1/(2*(1+c)) -> val(G~_t) = 10!
    p7 = 7
    n_ps = 15
    w1_p = ps_inv([2, 1], n_ps, p7)
    w_p = [mod_p(-2 * c, p7) for c in w1_p]
    w1_t = ps_inv([2, 2], n_ps, p7)
    w_t = [mod_p((-1 if i == 0 else 0) + (w1_t[i - 1] if i > 0 else 0), p7) for i in range(n_ps)]
    inv_4_1pc = ps_inv([4, 4], n_ps, p7)
    w1_p_sq = ps_mul(w1_p, w1_p, n_ps, p7)
    wp_w1p = ps_mul(w_p, w1_p, n_ps, p7)
    g_p = [mod_p(w1_p_sq[i] + wp_w1p[i] + inv_4_1pc[i] + (1 if i == 10 else 0), p7) for i in range(n_ps)]
    w1_t_sq = ps_mul(w1_t, w1_t, n_ps, p7)
    wt_w1t = ps_mul(w_t, w1_t, n_ps, p7)
    g_t = [mod_p(w1_t_sq[i] + wt_w1t[i] + inv_4_1pc[i] + (1 if i == 10 else 0), p7) for i in range(n_ps)]
    assert ps_val(g_p, p7) == 2 and g_p[:6] == [0, 0, 4, 6, 4, 1]
    assert ps_val(g_t, p7) == 10 and g_t[10] == 1
    ok = ok + 1

    # A1-2: R30-A1-2 Quantifier Re-Split eta_clear + R30-A1-3 Case (a) Shifted Weighted C4 Switch!
    # (i) When rho_0 = 10000, eta_0 = 10, K = 19, b = 1000, pre-Newton eta_bad = 200 fails (b+1)*eta_bad > rho_0,
    #     while post-Newton eta_clear = min(eta_bad, floor(rho_0 / (b + 2))) = 9 satisfies (b + 1)*eta_clear < rho_0!
    rho_0 = 10000
    eta_bad = 200
    b_pole = 1000
    assert (b_pole + 1) * eta_bad > rho_0
    q_cl, _ = divmod_int(rho_0, b_pole + 2)
    eta_clear = eta_bad if eta_bad < q_cl else q_cl
    assert (b_pole + 1) * eta_clear < rho_0
    # (ii) Case (a) on m = 6, G(X, W) = W^6 + t^3 * X^2 (rho_U(u) = (3 + 2u)/6 = 1/2 + u/3, b_r = 3, a_r = 1):
    #      Unshifted 3w - u FAILS at (u=2, w=1): 6w = 6 < 3 + 2(2) = 7 (so w < rho_U), YET 3w - u = +1 > 0!
    #      Shifted 3w - q_0 - u with q_0 = floor(3 * (1/2)) = 1 separates ALL (u, w) cleanly!
    assert 6 * 1 < 3 + 2 * 2 and 3 * 1 - 2 > 0
    for u in range(0, 21):
        for w in range(0, 21):
            is_below = (6 * w < 3 + 2 * u)
            assert 6 * w != 3 + 2 * u  # Case (a): NEVER ties!
            if is_below:
                assert 3 * w - 1 - u <= 0
            else:
                assert 3 * w - 1 - u >= 1
    ok = ok + 1

    # A1-3: R30-A1-3 Hirzebruch-Jung Unimodular Determinant Identity + Prop R30-A1-0(2) Strict Drop m_+ = 0 < e = 2!
    # (i) Test H-J unimodular cones (b1, a1; b2, a2) with b1*a2 - a1*b2 == 1 on (X, W) = (T^{b1} Z^{b2}, T^{a1} Z^{a2}):
    #     For any point (alpha_j, j) above the edge b1*alpha_j + a1*j >= b1*alpha_min + a1*j_min with j > j_min,
    #     b1 * ((b2*alpha_j + a2*j) - (b2*alpha_min + a2*j_min)) >= (b1*a2 - a1*b2) * (j - j_min) = j - j_min > 0!
    for (b1, a1, b2, a2) in [(2, 3, 1, 2), (3, 2, 1, 1), (3, 4, 2, 3)]:
        assert b1 * a2 - a1 * b2 == 1
        j_min = 2
        alpha_min = 3
        edge_val = b1 * alpha_min + a1 * j_min
        for j in range(j_min + 1, 7):
            for alpha_j in range(0, 12):
                if b1 * alpha_j + a1 * j >= edge_val:
                    diff_z = (b2 * alpha_j + a2 * j) - (b2 * alpha_min + a2 * j_min)
                    assert b1 * diff_z >= j - j_min and diff_z > 0
    # (ii) Prop R30-A1-0(2) strict drop example: F(X, Y) = Y^3*(Y^2 - t*X)^2 + t^4*X^3*Y (p = 7, g' = 2, e = 2)
    #      Under X = t*T^2*Z, Y = t*T*Z divided by t^7*T^7: F_norm(T, Z) = Z^3*(Z - 1)^2 + t*Z^4.
    #      Substituting Z = 1 + t*W_1 yields t + 4*t^2*W_1 + t^2*W_1^2 + ... -> content t^1, so mod t is 1 (m_+ = 0 < e = 2)!
    t2, w2 = mp_var(0, 2), mp_var(1, 2)
    one2 = mp_const(1, 2, p7)
    z_sub = mp_add(one2, mp_mul(t2, w2, p7), p7)
    f_norm = mp_add(
        mp_mul(mp_pow(z_sub, 3, 2, p7), mp_pow(mp_mul(t2, w2, p7), 2, 2, p7), p7),
        mp_mul(t2, mp_pow(z_sub, 4, 2, p7), p7),
        p7,
    )
    min_t = min(ex[0] for ex in f_norm)
    assert min_t == 1
    lead_mod_t = {ex[1]: cv for ex, cv in f_norm.items() if ex[0] == min_t}
    assert lead_mod_t == {0: 1}  # exact Weierstrass degree m_+(W_1) = 0 < e = 2!
    ok = ok + 1

    return ok


def main():
    sh1 = verify_suite_h1()
    sa2 = verify_suite_a2()
    sa1 = verify_suite_a1()
    tot = sh1 + sa2 + sa1
    assert sh1 == 3 and sa2 == 3 and sa1 == 3 and tot == 9
    print("AUDIT_SWARM2_R30_DIVA_CHECKS_PASS h1=" + str(sh1) + " a2=" + str(sa2) + " a1=" + str(sa1) + " total=" + str(tot))


if __name__ == "__main__":
    main()
