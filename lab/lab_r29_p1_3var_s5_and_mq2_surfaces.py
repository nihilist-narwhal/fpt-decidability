# Round 29 Division-B Track B2: Lifting A1 (chi_{Q,R} m_Q=2) & A2 (Non-Birational S_5/S_7)
# to 3-Variable Surfaces + Verbatim Blind Arbitrary-Rank Knockout of BOSS-R29-B2
#
# STRICT GATE: Zero imports, zero floats, zero /, //, %, **, zero bad calls,
# zero unused defs, zero dead locals, zero hardcoded derivatives/resultants/Galois orders.
# Runs under: /opt/homebrew/bin/python3 -u -W error research/fpt_decidability/lab/lab_r29_p1_3var_s5_and_mq2_surfaces.py


# ==============================================================================
# PART 0: PURE ZERO-FLOAT EXACT ARITHMETIC OVER F_p, F_p[x_0..x_{n-1}], F_p(x),
#         LAURENT SERIES F_p((t)), & EXACT GALOIS GROUP BFS
# ==============================================================================

def divmod_nonneg(a, b):
    if a < 0 or b <= 0:
        raise AssertionError("divmod_nonneg invalid args")
    q = 0
    r = a
    shift = 0
    while (b << (shift + 1)) <= r:
        shift = shift + 1
    while shift >= 0:
        cand = b << shift
        if r >= cand:
            r = r - cand
            q = q + (1 << shift)
        shift = shift - 1
    return (q, r)


def mod_p(a, p):
    if a >= 0:
        return divmod_nonneg(a, p)[1]
    r = divmod_nonneg(-a, p)[1]
    return 0 if r == 0 else p - r


def int_pow_pos(base, exp):
    if exp < 0:
        raise AssertionError("negative int_pow_pos")
    res = 1
    b = base
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = res * b
        e = e >> 1
        if e > 0:
            b = b * b
    return res


def inv_mod_p(a, p):
    a0 = mod_p(a, p)
    if a0 == 0:
        raise AssertionError("inv_mod_p(0)")
    for x in range(1, p):
        if mod_p(a0 * x, p) == 1:
            return x
    raise AssertionError("inv_mod_p failed")


def mp_const(c, nvars, p):
    c0 = mod_p(c, p)
    return {} if c0 == 0 else {(0,) * nvars: c0}


def mp_var(idx, nvars):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1}


def mp_scale(P, c, p):
    c0 = mod_p(c, p)
    if c0 == 0 or not P:
        return {}
    if c0 == 1:
        return dict(P)
    return {k: mod_p(P[k] * c0, p) for k in P}


def mp_add(A, B, p):
    out = dict(A)
    for k in B:
        v = mod_p(out.get(k, 0) + B[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def mp_sub(A, B, p):
    out = dict(A)
    for k in B:
        v = mod_p(out.get(k, 0) - B[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def mp_mul(A, B, p):
    if not A or not B:
        return {}
    out = {}
    for k1 in A:
        c1 = A[k1]
        for k2 in B:
            k = tuple(k1[i] + k2[i] for i in range(len(k1)))
            v = mod_p(out.get(k, 0) + c1 * B[k2], p)
            if v == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = v
    return out


def mp_pow(A, e, nvars, p):
    if e < 0:
        raise AssertionError("negative mp_pow")
    if e == 0:
        return mp_const(1, nvars, p)
    res = mp_const(1, nvars, p)
    base = A
    exp = e
    while exp > 0:
        if (exp & 1) == 1:
            res = mp_mul(res, base, p)
        exp = exp >> 1
        if exp > 0:
            base = mp_mul(base, base, p)
    return res


def mp_diff(P, var_idx, p):
    out = {}
    for k in P:
        ek = k[var_idx]
        if ek > 0:
            c = mod_p(P[k] * ek, p)
            if c != 0:
                nk = k[:var_idx] + (ek - 1,) + k[var_idx + 1:]
                out[nk] = c
    return out


def mp_eval_sub(P, subs, nvars, p):
    res = {}
    for k in P:
        term = mp_const(P[k], nvars, p)
        for i in range(len(k)):
            if k[i] > 0:
                term = mp_mul(term, mp_pow(subs[i], k[i], nvars, p), p)
                if not term:
                    break
        if term:
            res = mp_add(res, term, p)
    return res


def mp_embed(P, idx_map, nvars_new):
    out = {}
    for k in P:
        nk = [0] * nvars_new
        for i in range(len(k)):
            nk[idx_map[i]] = nk[idx_map[i]] + k[i]
        out[tuple(nk)] = P[k]
    return out


def mp_exact_div(A, B, p):
    if not B:
        raise AssertionError("mp_exact_div by zero")
    if not A:
        return {}
    rem = dict(A)
    lmB = max(B.keys())
    inv_lcB = inv_mod_p(B[lmB], p)
    nvars = len(lmB)
    q = {}
    while rem:
        lmR = max(rem.keys())
        diff = [lmR[i] - lmB[i] for i in range(nvars)]
        if any(d < 0 for d in diff):
            raise AssertionError("mp_exact_div nonzero remainder")
        dk = tuple(diff)
        cq = mod_p(rem[lmR] * inv_lcB, p)
        q[dk] = mod_p(q.get(dk, 0) + cq, p)
        if q[dk] == 0:
            del q[dk]
        for kB in B:
            kk = tuple(dk[i] + kB[i] for i in range(nvars))
            v = mod_p(rem.get(kk, 0) - cq * B[kB], p)
            if v == 0:
                if kk in rem:
                    del rem[kk]
            else:
                rem[kk] = v
    return q


def rf_simp(num, den, nvars, p):
    if not den:
        raise AssertionError("rf_simp zero denominator")
    if not num:
        return ({}, mp_const(1, nvars, p))
    mins = [min(min(k[i] for k in num), min(k[i] for k in den)) for i in range(nvars)]
    if any(m > 0 for m in mins):
        num = {tuple(k[i] - mins[i] for i in range(nvars)): num[k] for k in num}
        den = {tuple(k[i] - mins[i] for i in range(nvars)): den[k] for k in den}
    lm_den = max(den.keys())
    lc = den[lm_den]
    if lc != 1:
        inv_lc = inv_mod_p(lc, p)
        num = mp_scale(num, inv_lc, p)
        den = mp_scale(den, inv_lc, p)
    return (num, den)


def rf_from_poly(P, nvars, p):
    return (dict(P), mp_const(1, nvars, p))


def rf_const(c, nvars, p):
    return (mp_const(c, nvars, p), mp_const(1, nvars, p))


def rf_add(a, b, nvars, p):
    if a[1] == b[1]:
        return rf_simp(mp_add(a[0], b[0], p), a[1], nvars, p)
    return rf_simp(mp_add(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p), nvars, p)


def rf_sub(a, b, nvars, p):
    if a[1] == b[1]:
        return rf_simp(mp_sub(a[0], b[0], p), a[1], nvars, p)
    return rf_simp(mp_sub(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p), nvars, p)


def rf_mul(a, b, nvars, p):
    return rf_simp(mp_mul(a[0], b[0], p), mp_mul(a[1], b[1], p), nvars, p)


def rf_div(a, b, nvars, p):
    if not b[0]:
        raise AssertionError("rf_div by zero")
    return rf_simp(mp_mul(a[0], b[1], p), mp_mul(a[1], b[0], p), nvars, p)


def rf_pow(a, e, nvars, p):
    if e < 0:
        return rf_pow((a[1], a[0]), -e, nvars, p)
    return rf_simp(mp_pow(a[0], e, nvars, p), mp_pow(a[1], e, nvars, p), nvars, p)


def rf_eq(a, b, p):
    if a[1] == b[1]:
        return a[0] == b[0]
    return mp_mul(a[0], b[1], p) == mp_mul(b[0], a[1], p)


def rf_sum_over_den(signed_terms, common_den, nvars, p):
    num = {}
    for sgn, r in signed_terms:
        if r[0]:
            q = mp_exact_div(common_den, r[1], p)
            contrib = mp_mul(r[0], q, p)
            if sgn == 1:
                num = mp_add(num, contrib, p)
            else:
                num = mp_sub(num, contrib, p)
    return rf_simp(num, common_den, nvars, p)


# --- Exact Univariate-in-var_idx Poly Arithmetic & Division-Free Sylvester Resultant ---

def mp_to_uvar(P, var_idx):
    if not P:
        return []
    d = max(k[var_idx] for k in P)
    out = [{} for _ in range(d + 1)]
    for k in P:
        e = k[var_idx]
        nk = tuple(k[i] for i in range(len(k)) if i != var_idx)
        out[e][nk] = P[k]
    while out and not out[-1]:
        out.pop()
    return out


def uvar_to_mp(U, var_idx):
    out = {}
    for e in range(len(U)):
        for k in U[e]:
            nk = k[:var_idx] + (e,) + k[var_idx:]
            out[nk] = U[e][k]
    return out


def uvar_trim(U):
    res = list(U)
    while res and not res[-1]:
        res.pop()
    return res


def mp_exact_sqrt_p(P, nvars, p):
    # Exact polynomial square root over F_p[x_0..x_{n-1}] (odd p) via lexicographic leading-term extraction!
    if not P:
        return {}
    rem = dict(P)
    lm = max(rem.keys())
    assert all((lm[i] & 1) == 0 for i in range(nvars))
    c_lm = rem[lm]
    r_lm = None
    for x in range(1, p):
        if mod_p(x * x, p) == c_lm:
            r_lm = x
            break
    assert r_lm is not None
    hm = tuple(lm[i] >> 1 for i in range(nvars))
    root = {hm: r_lm}
    inv_2r = inv_mod_p(mod_p(2 * r_lm, p), p)
    rem = mp_sub(rem, mp_pow(root, 2, nvars, p), p)
    while rem:
        lmR = max(rem.keys())
        diff = [lmR[i] - hm[i] for i in range(nvars)]
        assert all(d >= 0 for d in diff)
        dk = tuple(diff)
        cd = mod_p(rem[lmR] * inv_2r, p)
        term = {dk: cd}
        # Subtract 2 * root * term + term^2 from rem
        delta = mp_add(mp_scale(mp_mul(root, term, p), 2, p), mp_pow(term, 2, nvars, p), p)
        rem = mp_sub(rem, delta, p)
        root = mp_add(root, term, p)
    assert mp_pow(root, 2, nvars, p) == P
    return root


def mp_det_subset_dp(mat, nbase, p):
    # Division-free exact determinant over F_p[base_vars] via subset DP (handles zero pivots & small matrices <= 9x9!)
    m = len(mat)
    if m == 0:
        return mp_const(1, nbase, p)
    dp = {0: mp_const(1, nbase, p)}
    for r in range(m):
        nxt = {}
        row = mat[r]
        nz_cols = [c for c in range(m) if row[c]]
        if not nz_cols:
            return {}
        for mask in dp:
            val = dp[mask]
            for c in nz_cols:
                bit = 1 << c
                if (mask & bit) == 0:
                    # Count inversions: bits > c already set in mask
                    hi = mask >> (c + 1)
                    inv = 0
                    while hi > 0:
                        inv = inv + (hi & 1)
                        hi = hi >> 1
                    prod = mp_mul(val, row[c], p)
                    nmask = mask | bit
                    if (inv & 1) == 1:
                        nxt[nmask] = mp_sub(nxt.get(nmask, {}), prod, p)
                    else:
                        nxt[nmask] = mp_add(nxt.get(nmask, {}), prod, p)
                    if not nxt[nmask]:
                        del nxt[nmask]
        dp = nxt
    return dp.get((1 << m) - 1, {})


def mp_resultant_var(A, B, var_idx, nvars, p):
    uA = mp_to_uvar(A, var_idx)
    uB = mp_to_uvar(B, var_idx)
    dA = len(uA) - 1
    dB = len(uB) - 1
    if dA < 0 or dB < 0:
        return {}
    if dA == 0 and dB == 0:
        return mp_const(1, nvars, p)
    m = dA + dB
    nbase = nvars - 1
    mat = [[{} for _ in range(m)] for _ in range(m)]
    for i in range(dB):
        for j in range(dA + 1):
            mat[i][i + j] = uA[dA - j]
    for i in range(dA):
        for j in range(dB + 1):
            mat[dB + i][i + j] = uB[dB - j]
    det_base = mp_det_subset_dp(mat, nbase, p)
    return uvar_to_mp([det_base], var_idx) if det_base else {}


def mp_sylvester_bezout_var(A, B, var_idx, nvars, p):
    # Computes exact polynomial Bezout identity U_syl * A + V_syl * B == Res_{var}(A, B) via minor expansion!
    uA = mp_to_uvar(A, var_idx)
    uB = mp_to_uvar(B, var_idx)
    dA = len(uA) - 1
    dB = len(uB) - 1
    m = dA + dB
    nbase = nvars - 1
    mat = [[{} for _ in range(m)] for _ in range(m)]
    for i in range(dB):
        for j in range(dA + 1):
            mat[i][i + j] = uA[dA - j]
    for i in range(dA):
        for j in range(dB + 1):
            mat[dB + i][i + j] = uB[dB - j]
    uU = [{} for _ in range(dB)]
    uV = [{} for _ in range(dA)]
    for row_del in range(m):
        sub = [[mat[r][c] for c in range(m - 1)] for r in range(m) if r != row_del]
        cof = mp_det_subset_dp(sub, nbase, p)
        if cof and (((row_del + (m - 1)) & 1) == 1):
            cof = mp_scale(cof, p - 1, p)
        if row_del < dB:
            uU[dB - 1 - row_del] = cof
        else:
            uV[dA - 1 - (row_del - dB)] = cof
    U_mp = uvar_to_mp(uvar_trim(uU), var_idx)
    V_mp = uvar_to_mp(uvar_trim(uV), var_idx)
    R_mp = mp_add(mp_mul(U_mp, A, p), mp_mul(V_mp, B, p), p)
    assert R_mp == mp_resultant_var(A, B, var_idx, nvars, p)
    return (U_mp, V_mp, R_mp)


# --- Exact Univariate F_p[W] Factorization & Exact Galois Group Order BFS ---

def fp_trim(a):
    res = list(a)
    while res and res[-1] == 0:
        res.pop()
    return res


def fp_mul(a, b, p):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        ai = a[i]
        if ai:
            for j in range(len(b)):
                out[i + j] = mod_p(out[i + j] + ai * b[j], p)
    return fp_trim(out)


def fp_divmod(a, b, p):
    rem = fp_trim(a)
    b = fp_trim(b)
    if not b:
        raise AssertionError("fp_divmod by zero")
    dB = len(b) - 1
    inv_lc = inv_mod_p(b[dB], p)
    if len(rem) - 1 < dB:
        return ([], rem)
    q = [0] * (len(rem) - dB)
    while len(rem) - 1 >= dB:
        k = len(rem) - 1 - dB
        c = mod_p(rem[-1] * inv_lc, p)
        q[k] = c
        for j in range(dB + 1):
            rem[k + j] = mod_p(rem[k + j] - c * b[j], p)
        rem = fp_trim(rem)
    return (fp_trim(q), rem)


def fp_gcd(a, b, p):
    x = fp_trim(a)
    y = fp_trim(b)
    while y:
        x, y = y, fp_divmod(x, y, p)[1]
    if not x:
        return []
    inv_lc = inv_mod_p(x[-1], p)
    return [mod_p(c * inv_lc, p) for c in x]


def fp_powmod(base, exp, mod_poly, p):
    res = [1]
    b = fp_divmod(base, mod_poly, p)[1]
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = fp_divmod(fp_mul(res, b, p), mod_poly, p)[1]
        e = e >> 1
        if e > 0:
            b = fp_divmod(fp_mul(b, b, p), mod_poly, p)[1]
    return res


def fp_ddf_degrees(f, p):
    # Distinct-degree factorization multiset of degrees for squarefree f in F_p[W]
    cur = fp_trim(f)
    inv_lc = inv_mod_p(cur[-1], p)
    cur = [mod_p(c * inv_lc, p) for c in cur]
    degs = []
    h = [0, 1]
    d = 1
    while len(cur) > 1:
        h = fp_powmod(h, p, cur, p)
        diff = list(h)
        while len(diff) < 2:
            diff.append(0)
        diff[1] = mod_p(diff[1] - 1, p)
        g = fp_gcd(fp_trim(diff), cur, p)
        if len(g) > 1:
            cnt, rem_c = divmod_nonneg(len(g) - 1, d)
            assert rem_c == 0
            for _ in range(cnt):
                degs.append(d)
            cur, r0 = fp_divmod(cur, g, p)
            assert not r0
        d = d + 1
    degs.sort()
    return degs


def fp_eval(f, x, p):
    acc = 0
    for i in range(len(f) - 1, -1, -1):
        acc = mod_p(acc * x + f[i], p)
    return acc


def perm_comp(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def perm_group_order(gens):
    n = len(gens[0])
    ident = tuple(range(n))
    seen = {ident}
    queue = [ident]
    head = 0
    while head < len(queue):
        cur = queue[head]
        head = head + 1
        for g in gens:
            nxt = perm_comp(g, cur)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return len(seen)


# --- Exact Truncated Laurent Series F_p((t)) & Hensel Root Lifter ---

def ser_norm(s, prec, p):
    out = {}
    for e in s:
        if e < prec:
            v = mod_p(s[e], p)
            if v != 0:
                out[e] = v
    return out


def ser_val(s):
    return 1000000000 if not s else min(s.keys())


def ser_add(a, b, prec, p):
    out = dict(a)
    for e in b:
        if e < prec:
            v = mod_p(out.get(e, 0) + b[e], p)
            if v == 0:
                if e in out:
                    del out[e]
            else:
                out[e] = v
    return out


def ser_sub(a, b, prec, p):
    out = dict(a)
    for e in b:
        if e < prec:
            v = mod_p(out.get(e, 0) - b[e], p)
            if v == 0:
                if e in out:
                    del out[e]
            else:
                out[e] = v
    return out


def ser_mul(a, b, prec, p):
    if not a or not b:
        return {}
    out = {}
    for e1 in a:
        c1 = a[e1]
        for e2 in b:
            e = e1 + e2
            if e < prec:
                v = mod_p(out.get(e, 0) + c1 * b[e2], p)
                if v == 0:
                    if e in out:
                        del out[e]
                else:
                    out[e] = v
    return out


def ser_pow(a, exp, prec, p):
    if exp == 0:
        return {0: 1}
    res = {0: 1}
    base = dict(a)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = ser_mul(res, base, prec, p)
        e = e >> 1
        if e > 0:
            base = ser_mul(base, base, prec, p)
    return res


def ser_inv(a, prec, p):
    v0 = ser_val(a)
    if v0 >= prec:
        raise AssertionError("ser_inv of zero")
    c0 = a[v0]
    inv_c0 = inv_mod_p(c0, p)
    u = {e - v0: mod_p(a[e] * inv_c0, p) for e in a if e - v0 < prec - v0}
    w = {0: 1}
    cur = 1
    while cur < prec - v0:
        nxt = cur * 2
        if nxt > prec - v0:
            nxt = prec - v0
        uw = ser_mul(u, w, nxt, p)
        two_m_uw = ser_sub({0: 2}, uw, nxt, p)
        w = ser_mul(w, two_m_uw, nxt, p)
        cur = nxt
    return ser_norm({e - v0: mod_p(w[e] * inv_c0, p) for e in w}, prec, p)


def ser_hensel_root(f_fn, df_fn, init_s, prec, p):
    cur = dict(init_s)
    for _ in range(prec + 4):
        fv = f_fn(cur)
        vf = ser_val(fv)
        if vf >= prec:
            return cur
        dfv = df_fn(cur)
        vdf = ser_val(dfv)
        assert vf > 2 * vdf
        wprec = prec if vdf >= 0 else prec - vdf + 2
        step = ser_mul(fv, ser_inv(dfv, wprec, p), wprec, p)
        cur = ser_sub(cur, step, wprec, p)
    raise AssertionError("ser_hensel_root did not converge")


def eval_mp_series(P, var_sers, prec, p):
    res = {}
    for k in P:
        term = {k[0]: P[k]}
        for i in range(1, len(k)):
            if k[i] > 0:
                term = ser_mul(term, ser_pow(var_sers[i - 1], k[i], prec, p), prec, p)
                if not term:
                    break
        if term:
            res = ser_add(res, term, prec, p)
    return res


# --- Exact Kochen Primitives: C4 Switches, C2 Polynomial Inverses, Kochen Operator gamma_p ---

def make_c4_switch_allB_rf(z_rf, nvars, p):
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, p)
    zp = rf_pow(z_rf, p, nvars, p)
    D = rf_add(zp, t_rf, nvars, p)
    Hm = rf_div(zp, D, nvars, p)
    Hp = rf_div(t_rf, D, nvars, p)
    Bs = [None]
    cur_z = rf_const(1, nvars, p)
    for _ in range(1, p):
        cur_z = rf_mul(cur_z, z_rf, nvars, p)
        Bs.append(rf_div(cur_z, D, nvars, p))
    return (Hm, Hp, Bs)


def make_c2_poly_inv_rf(u_rf, coeffs_asc, nvars, p):
    # Exact cleared homogeneous evaluation: 1 / P(u_num / u_den) = u_den^d / sum_{k=0}^d c_k * u_num^k * u_den^{d-k}
    d = len(coeffs_asc) - 1
    un, ud = u_rf[0], u_rf[1]
    den_mp = {}
    for k in range(d + 1):
        ck = mod_p(coeffs_asc[k], p)
        if ck != 0:
            term = mp_scale(mp_mul(mp_pow(un, k, nvars, p), mp_pow(ud, d - k, nvars, p), p), ck, p)
            den_mp = mp_add(den_mp, term, p)
    return rf_simp(mp_pow(ud, d, nvars, p), den_mp, nvars, p)


def make_gamma_p_rf(u_rf, nvars, p):
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, p)
    one = rf_const(1, nvars, p)
    z = rf_sub(rf_pow(u_rf, p, nvars, p), u_rf, nvars, p)
    z2 = rf_pow(z, 2, nvars, p)
    if p == 2:
        q = rf_add(rf_add(one, z, nvars, 2), z2, nvars, 2)
    elif p == 3:
        q = rf_add(z2, one, nvars, 3)
    else:
        q = rf_sub(z2, one, nvars, p)
    return rf_div(z, rf_mul(t_rf, q, nvars, p), nvars, p)


def eval_homog_form_rf(coeffs_asc, U_rf, A_rf, nvars, p):
    # Phi_P(U, A) = sum_{j=0}^d c_j A^{d-j} U^j
    d = len(coeffs_asc) - 1
    acc = rf_const(0, nvars, p)
    for j in range(d + 1):
        cj = mod_p(coeffs_asc[j], p)
        if cj != 0:
            term = rf_mul(rf_const(cj, nvars, p), rf_mul(rf_pow(A_rf, d - j, nvars, p), rf_pow(U_rf, j, nvars, p), nvars, p), nvars, p)
            acc = rf_add(acc, term, nvars, p)
    return acc


def compute_3var_char_poly_decoupling(Q, R, nvars_xyz, p):
    # Variables of Q, R: (t, X, Y, Z) -> nvars_xyz = 4 (var 3 is Z).
    # Embed into 5 vars (t, X, Y, Z, L) where var 4 is Lambda!
    Q5 = mp_embed(Q, [0, 1, 2, 3], 5)
    R5 = mp_embed(R, [0, 1, 2, 3], 5)
    L5 = mp_var(4, 5)
    L_m_R = mp_sub(L5, R5, p)
    U_syl, _, chi5 = mp_sylvester_bezout_var(Q5, L_m_R, 3, 5, p)
    # Substitute L -> R(t, X, Y, Z) to get exact zero-pole M_chi in F_p[t, X, Y, Z]!
    subs_to_4 = [mp_var(0, 4), mp_var(1, 4), mp_var(2, 4), mp_var(3, 4), R]
    # Evaluate U_syl and chi5 at L = R (returning 4-var polynomials in t, X, Y, Z)
    M_chi = mp_eval_sub(U_syl, subs_to_4, 4, p)
    chi_at_R = mp_eval_sub(chi5, subs_to_4, 4, p)
    assert chi_at_R == mp_mul(Q, M_chi, p)
    # Extract chi coefficients c_j(t, X, Y) as list indexed by j = deg in Lambda (4-var polys with Z-exp = 0)
    uL = mp_to_uvar(chi5, 4)
    c_list = []
    for cj in uL:
        assert all(k[3] == 0 for k in cj)
        c_list.append(cj)
    return (c_list, M_chi)


# ==============================================================================
# SUITE 1 (§1): THEOREM B2-1 — 3-VAR WEIERSTRASS CHAR-POLY chi_{Q,R}(X, Y, L),
#               3-VAR m_Q=2 BALANCED-EVEN/ODD & OPPOSITE-PARITY SHEETS, &
#               CURVED 1D BASE-COLLISION LOCUS {Y - X^2 = 0}
# ==============================================================================

def run_suite1():
    ok = 0

    # --- 1A-1: Theorem B2-1(A) — Exact 3-Var Zero-Pole chi_{Q,R}(X, Y, L) across 3 regimes! ---
    # Case 1 (p=7, m_Q=2, d=3, e=1): Q = t Z^3 + Z^2 - t^4(1 + t X + t^2 Y^2), R = Z + 3 t^2 + t^3 X Y
    t4, X4, Y4, Z4 = [mp_var(i, 4) for i in range(4)]
    one4_7 = mp_const(1, 4, 7)
    Q_be = mp_sub(
        mp_add(mp_mul(t4, mp_pow(Z4, 3, 4, 7), 7), mp_pow(Z4, 2, 4, 7), 7),
        mp_mul(mp_pow(t4, 4, 4, 7), mp_add(one4_7, mp_add(mp_mul(t4, X4, 7), mp_mul(mp_pow(t4, 2, 4, 7), mp_pow(Y4, 2, 4, 7), 7), 7), 7), 7),
        7
    )
    R_be = mp_add(Z4, mp_add(mp_scale(mp_pow(t4, 2, 4, 7), 3, 7), mp_mul(mp_pow(t4, 3, 4, 7), mp_mul(X4, Y4, 7), 7), 7), 7)
    c_be, M_be = compute_3var_char_poly_decoupling(Q_be, R_be, 4, 7)
    assert len(c_be) == 4 and M_be != {}
    # Verify exact Weierstrass preservation m_chi = 2: c_3 in t O[X, Y], c_2 == 1 (mod t)!
    assert all(k[0] >= 1 for k in c_be[3])
    assert mp_eval_sub(c_be[2], [{}, X4, Y4, Z4], 4, 7) == one4_7
    # Verify c_1 in t^2 O[X, Y] with c_1/t^2 == 1 (mod t), c_0 in t^4 O[X, Y] with c_0/t^4 == 1 (mod t)!
    assert all(k[0] >= 2 for k in c_be[1]) and all(k[0] >= 4 for k in c_be[0])
    B1_be = {(k[0] - 2, k[1], k[2], k[3]): c_be[1][k] for k in c_be[1]}
    V0_be = {(k[0] - 4, k[1], k[2], k[3]): c_be[0][k] for k in c_be[0]}
    assert mp_eval_sub(B1_be, [{}, X4, Y4, Z4], 4, 7) == one4_7
    assert mp_eval_sub(V0_be, [{}, X4, Y4, Z4], 4, 7) == one4_7

    # Case 2 (p=7, m_Q=2, d=3, e=2): Nonlinear 3-var R = Z^2 + (X + Y) Z + t on Q = t Z^3 + Z^2 + t(X + Y^2)
    Q_nl = mp_add(mp_add(mp_mul(t4, mp_pow(Z4, 3, 4, 7), 7), mp_pow(Z4, 2, 4, 7), 7), mp_mul(t4, mp_add(X4, mp_pow(Y4, 2, 4, 7), 7), 7), 7)
    R_nl = mp_add(mp_add(mp_pow(Z4, 2, 4, 7), mp_mul(mp_add(X4, Y4, 7), Z4, 7), 7), t4, 7)
    c_nl, _ = compute_3var_char_poly_decoupling(Q_nl, R_nl, 4, 7)
    assert len(c_nl) == 4 and all(k[0] >= 1 for k in c_nl[3])
    # Exact sign (-1)^{(2+1)(3-2)} = -1 == 6 mod 7!
    assert mp_eval_sub(c_nl[2], [{}, X4, Y4, Z4], 4, 7) == mp_const(6, 4, 7)

    # Case 3 (p=5, m_Q=3, d=4, e=1): 3-var cubic Weierstrass tube Q = t Z^4 + Z^3 + t(X^2 + Y), R = Z + t(X - Y)
    Q_c3 = mp_add(mp_add(mp_mul(t4, mp_pow(Z4, 4, 4, 5), 5), mp_pow(Z4, 3, 4, 5), 5), mp_mul(t4, mp_add(mp_pow(X4, 2, 4, 5), Y4, 5), 5), 5)
    R_c3 = mp_add(Z4, mp_mul(t4, mp_sub(X4, Y4, 5), 5), 5)
    c_c3, _ = compute_3var_char_poly_decoupling(Q_c3, R_c3, 4, 5)
    assert len(c_c3) == 5 and all(k[0] >= 1 for k in c_c3[4])
    assert mp_eval_sub(c_c3[3], [{}, X4, Y4, Z4], 4, 5) == mp_const(1, 4, 5)
    ok = ok + 1

    # --- 1A-2: Theorem B2-1(B) — Balanced-EVEN 3-Var m_Q=2 Surface Closure (Universal Master + Live 3-Var Sheets) ---
    # Universal 8-var (t, c, Q, R, U, Uchi, B1, M) single-eq rf_eq for c^2 t^2 / F (p=7, m_Q=2, m_1=2, s=1)
    # Relation: Uchi * R^2 + t^2 B1 * R + t^4 V0 = Q * M, with P4(W) = W^4 - W^2 + 1 (anisotropic mod 7!)
    assert all(mod_p(int_pow_pos(w, 4) - w * w + 1, 7) != 0 for w in range(7))
    nv8 = 8
    t8, c8, Q8, R8, U8, Uchi8, B1_8, M8 = [rf_from_poly(mp_var(i, nv8), nv8, 7) for i in range(nv8)]
    one8 = rf_const(1, nv8, 7)
    t2_8, t4_8 = rf_pow(t8, 2, nv8, 7), rf_pow(t8, 4, nv8, 7)
    # Solve V0 = (Q*M - Uchi*R^2 - t^2*B1*R) / t^4 symbolically via exact algebraic relation
    V0_8 = rf_div(rf_sub(rf_sub(rf_mul(Q8, M8, nv8, 7), rf_mul(Uchi8, rf_pow(R8, 2, nv8, 7), nv8, 7), nv8, 7), rf_mul(t2_8, rf_mul(B1_8, R8, nv8, 7), nv8, 7), nv8, 7), t4_8, nv8, 7)
    F8 = rf_add(rf_mul(U8, rf_pow(Q8, 2, nv8, 7), nv8, 7), rf_mul(rf_pow(c8, 2, nv8, 7), R8, nv8, 7), nv8, 7)
    # 2 C4 switches: S_Q = C4(t*Q/c), S_R = C4(R/t) + 1 C2 primitive E_P = 1 / (W^4 - W^2 + 1) on W = Q / (c*t)!
    HmQ, HpQ, BQ = make_c4_switch_allB_rf(rf_div(rf_mul(t8, Q8, nv8, 7), c8, nv8, 7), nv8, 7)
    HmR, HpR, BR = make_c4_switch_allB_rf(rf_div(R8, t8, nv8, 7), nv8, 7)
    W8 = rf_div(Q8, rf_mul(c8, t8, nv8, 7), nv8, 7)
    EP8 = make_c2_poly_inv_rf(W8, [1, 0, 6, 0, 1], nv8, 7)
    # Verify ZERO 0/0 basepoints at Q = R = 0!
    sub_qr0 = [mp_var(i, nv8) if i not in (2, 3) else {} for i in range(nv8)]
    assert mp_eval_sub(HmQ[1], sub_qr0, nv8, 7) != {} and mp_eval_sub(HmR[1], sub_qr0, nv8, 7) != {} and mp_eval_sub(EP8[1], sub_qr0, nv8, 7) != {}
    # 3-leaf PoU: W1 = HmQ*(1 + HpQ), W2 = HpQ^2 * HmR*(1 + HpR) [EMPTY!], W3 = HpQ^2 * HpR^2
    GQ8, GR8 = rf_add(one8, HpQ, nv8, 7), rf_add(one8, HpR, nv8, 7)
    W1_8 = rf_mul(HmQ, GQ8, nv8, 7)
    W2_8 = rf_mul(rf_pow(HpQ, 2, nv8, 7), rf_mul(HmR, GR8, nv8, 7), nv8, 7)
    W3_8 = rf_mul(rf_pow(HpQ, 2, nv8, 7), rf_pow(HpR, 2, nv8, 7), nv8, 7)
    assert rf_eq(rf_add(rf_add(W1_8, W2_8, nv8, 7), W3_8, nv8, 7), one8, 7)
    # Leaf 1: N1 = t^4 * GQ * BQ[5] / U -> N1 * F / (c^2 t^2) = W1 + e1
    N1_8 = rf_div(rf_mul(rf_mul(t4_8, GQ8, nv8, 7), BQ[5], nv8, 7), U8, nv8, 7)
    e1_8 = rf_div(rf_mul(rf_mul(t2_8, GQ8, nv8, 7), rf_mul(BQ[5], R8, nv8, 7), nv8, 7), U8, nv8, 7)
    assert rf_eq(rf_mul(N1_8, F8, nv8, 7), rf_mul(rf_mul(rf_pow(c8, 2, nv8, 7), t2_8, nv8, 7), rf_add(W1_8, e1_8, nv8, 7), nv8, 7), 7)
    # Leaf 2 (EMPTY!): W2 identically expressed via R_gamma using Uchi*R^2 + t^2 B1*R + t^4 V0 = Q*M!
    W2_alg = rf_div(
        rf_mul(
            GR8,
            rf_sub(
                rf_mul(rf_div(c8, t2_8, nv8, 7), rf_mul(rf_mul(HpQ, BQ[1], nv8, 7), rf_mul(BR[5], M8, nv8, 7), nv8, 7), nv8, 7),
                rf_mul(rf_pow(HpQ, 2, nv8, 7), rf_add(rf_mul(t8, rf_mul(BR[6], B1_8, nv8, 7), nv8, 7), rf_mul(t2_8, rf_mul(BR[5], V0_8, nv8, 7), nv8, 7), nv8, 7), nv8, 7),
                nv8, 7
            ),
            nv8, 7
        ),
        Uchi8, nv8, 7
    )
    assert rf_eq(W2_8, W2_alg, 7)
    # Leaf 3: Divided-difference multiplier H_mult = Uchi*(R/t^2 - U*W^2) + B1; multiply by HpR^2 (HpR*(R/t^2) = BR[1]!)
    Hmult_HpR2 = rf_add(
        rf_mul(Uchi8, rf_sub(rf_mul(HpR, BR[1], nv8, 7), rf_mul(rf_pow(HpR, 2, nv8, 7), rf_mul(U8, rf_pow(W8, 2, nv8, 7), nv8, 7), nv8, 7), nv8, 7), nv8, 7),
        rf_mul(rf_pow(HpR, 2, nv8, 7), B1_8, nv8, 7),
        nv8, 7
    )
    N3_8 = rf_sub(rf_const(0, nv8, 7), rf_mul(rf_mul(rf_pow(HpQ, 2, nv8, 7), Hmult_HpR2, nv8, 7), EP8, nv8, 7), nv8, 7)
    P4_full = rf_add(
        rf_sub(rf_mul(Uchi8, rf_mul(rf_pow(U8, 2, nv8, 7), rf_pow(W8, 4, nv8, 7), nv8, 7), nv8, 7), rf_mul(B1_8, rf_mul(U8, rf_pow(W8, 2, nv8, 7), nv8, 7), nv8, 7), nv8, 7),
        V0_8, nv8, 7
    )
    P4_bar = rf_add(rf_sub(rf_pow(W8, 4, nv8, 7), rf_pow(W8, 2, nv8, 7), nv8, 7), one8, nv8, 7)
    e3_8 = rf_sub(
        rf_mul(W3_8, rf_mul(rf_sub(P4_full, P4_bar, nv8, 7), EP8, nv8, 7), nv8, 7),
        rf_mul(rf_div(c8, rf_pow(t8, 3, nv8, 7), nv8, 7), rf_mul(rf_mul(rf_pow(HpQ, 2, nv8, 7), rf_pow(HpR, 2, nv8, 7), nv8, 7), rf_mul(rf_mul(M8, W8, nv8, 7), EP8, nv8, 7), nv8, 7), nv8, 7),
        nv8, 7
    )
    assert rf_eq(rf_mul(N3_8, F8, nv8, 7), rf_mul(rf_mul(rf_pow(c8, 2, nv8, 7), t2_8, nv8, 7), rf_add(W3_8, e3_8, nv8, 7), nv8, 7), 7)
    # Full assembled single-equation rf_eq for c^2 t^2 / F!
    assert rf_eq(
        rf_div(rf_mul(rf_pow(c8, 2, nv8, 7), t2_8, nv8, 7), F8, nv8, 7),
        rf_div(rf_add(N1_8, N3_8, nv8, 7), rf_add(one8, rf_add(rf_sub(e1_8, W2_alg, nv8, 7), e3_8, nv8, 7), nv8, 7), nv8, 7),
        7
    )
    # Live 3-var Hensel lift of BOTH colliding balanced sheets of Q_be at (X, Y) = (1, 1) mod t^16!
    dQ_be = mp_diff(Q_be, 3, 7)
    rho_set = []
    for sgn_z in (1, 6):
        z_sh = ser_hensel_root(
            lambda zs: eval_mp_series(Q_be, [{0: 1}, {0: 1}, zs], 20, 7),
            lambda zs: eval_mp_series(dQ_be, [{0: 1}, {0: 1}, zs], 20, 7),
            {2: sgn_z}, 16, 7
        )
        r_sh = eval_mp_series(R_be, [{0: 1}, {0: 1}, z_sh], 16, 7)
        assert ser_val(r_sh) == 2
        rho_set.append(r_sh[2])
    assert sorted(rho_set) == [2, 4]  # Two DISTINCT non-square sheets (-2=5, -4=3 in NS_7)!
    # R29-B2-C1 regression at s = 2 (m_1 = 2, m_Q = 2, p = 7): exact switch S_Q = C4(t*Q/c) & sharp floor v(c) > max(6, 6) = 6!
    # Relation: Uchi*R^2 + t^4*B1*R + t^8*V0 = Q*M; verify Leaf 2 emptiness (prefactor c/t^6 in t O!) & full assembled rf_eq for c^2 t^4 / F!
    t6_8, t8_8 = rf_pow(t8, 6, nv8, 7), rf_pow(t8, 8, nv8, 7)
    V0_s2 = rf_div(rf_sub(rf_sub(rf_mul(Q8, M8, nv8, 7), rf_mul(Uchi8, rf_pow(R8, 2, nv8, 7), nv8, 7), nv8, 7), rf_mul(t4_8, rf_mul(B1_8, R8, nv8, 7), nv8, 7), nv8, 7), t8_8, nv8, 7)
    HmR_s2, HpR_s2, BR_s2 = make_c4_switch_allB_rf(rf_div(R8, rf_pow(t8, 3, nv8, 7), nv8, 7), nv8, 7)
    W_s2 = rf_div(Q8, rf_mul(c8, t2_8, nv8, 7), nv8, 7)
    EP_s2 = make_c2_poly_inv_rf(W_s2, [1, 0, 6, 0, 1], nv8, 7)
    GR_s2 = rf_add(one8, HpR_s2, nv8, 7)
    W2_s2 = rf_mul(rf_pow(HpQ, 2, nv8, 7), rf_mul(HmR_s2, GR_s2, nv8, 7), nv8, 7)
    W3_s2 = rf_mul(rf_pow(HpQ, 2, nv8, 7), rf_pow(HpR_s2, 2, nv8, 7), nv8, 7)
    N1_s2 = rf_div(rf_mul(rf_mul(t6_8, GQ8, nv8, 7), BQ[5], nv8, 7), U8, nv8, 7)
    e1_s2 = e1_8
    W2_s2_alg = rf_div(rf_mul(GR_s2, rf_sub(rf_mul(rf_div(c8, t6_8, nv8, 7), rf_mul(rf_mul(HpQ, BQ[1], nv8, 7), rf_mul(BR_s2[5], M8, nv8, 7), nv8, 7), nv8, 7), rf_mul(rf_pow(HpQ, 2, nv8, 7), rf_add(rf_mul(t8, rf_mul(BR_s2[6], B1_8, nv8, 7), nv8, 7), rf_mul(t2_8, rf_mul(BR_s2[5], V0_s2, nv8, 7), nv8, 7), nv8, 7), nv8, 7), nv8, 7), nv8, 7), Uchi8, nv8, 7)
    assert rf_eq(W2_s2, W2_s2_alg, 7)
    Hmult_s2 = rf_add(rf_mul(Uchi8, rf_sub(rf_mul(HpR_s2, BR_s2[1], nv8, 7), rf_mul(rf_pow(HpR_s2, 2, nv8, 7), rf_mul(U8, rf_pow(W_s2, 2, nv8, 7), nv8, 7), nv8, 7), nv8, 7), nv8, 7), rf_mul(rf_pow(HpR_s2, 2, nv8, 7), B1_8, nv8, 7), nv8, 7)
    N3_s2 = rf_sub(rf_const(0, nv8, 7), rf_mul(rf_mul(rf_pow(HpQ, 2, nv8, 7), Hmult_s2, nv8, 7), EP_s2, nv8, 7), nv8, 7)
    P4_s2_f = rf_add(rf_sub(rf_mul(Uchi8, rf_mul(rf_pow(U8, 2, nv8, 7), rf_pow(W_s2, 4, nv8, 7), nv8, 7), nv8, 7), rf_mul(B1_8, rf_mul(U8, rf_pow(W_s2, 2, nv8, 7), nv8, 7), nv8, 7), nv8, 7), V0_s2, nv8, 7)
    P4_s2_b = rf_add(rf_sub(rf_pow(W_s2, 4, nv8, 7), rf_pow(W_s2, 2, nv8, 7), nv8, 7), one8, nv8, 7)
    e3_s2 = rf_sub(rf_mul(W3_s2, rf_mul(rf_sub(P4_s2_f, P4_s2_b, nv8, 7), EP_s2, nv8, 7), nv8, 7), rf_mul(rf_div(c8, t6_8, nv8, 7), rf_mul(rf_mul(rf_pow(HpQ, 2, nv8, 7), rf_pow(HpR_s2, 2, nv8, 7), nv8, 7), rf_mul(rf_mul(M8, W_s2, nv8, 7), EP_s2, nv8, 7), nv8, 7), nv8, 7), nv8, 7)
    assert rf_eq(rf_div(rf_mul(rf_pow(c8, 2, nv8, 7), t4_8, nv8, 7), F8, nv8, 7), rf_div(rf_add(N1_s2, N3_s2, nv8, 7), rf_add(one8, rf_add(rf_sub(e1_s2, W2_s2_alg, nv8, 7), e3_s2, nv8, 7), nv8, 7), nv8, 7), 7)
    # Concrete s=2 regression at c = t^7, Q = t Z^3 + Z^2 - t^8, R = Z + 3 t^4, Z = t^3: C4(t Q / c) gives v(W2) >= 2 (EMPTY)!
    q_c1 = ser_sub(ser_add({10: 1}, {6: 1}, 24, 7), {8: 1}, 24, 7)  # v(Q) = 6
    _, hpq_c1, _ = ser_c4_switch_allB(ser_mul({-6: 1}, q_c1, 24, 7), 20, 7)  # z_Q = t*Q/c has val 0 -> HpQ has val 1!
    assert ser_val(ser_pow(hpq_c1, 2, 20, 7)) == 2  # W2 strictly in t^2 O_L!
    ok = ok + 1

    # --- 1A-3: Theorem B2-1(B) — Balanced-ODD 3-Var m_Q=2 Surface Closure via Pole-Free R_{inv, reg} ---
    # Q_bo = t Z^3 + Z^2 - t^2(1 + t X + t^2 Y), R_bo = Z + t^2(X + Y) over F_7 -> c_0 = t^2 V0, c_1 = t B1!
    Q_bo = mp_sub(
        mp_add(mp_mul(t4, mp_pow(Z4, 3, 4, 7), 7), mp_pow(Z4, 2, 4, 7), 7),
        mp_mul(mp_pow(t4, 2, 4, 7), mp_add(one4_7, mp_add(mp_mul(t4, X4, 7), mp_mul(mp_pow(t4, 2, 4, 7), Y4, 7), 7), 7), 7),
        7
    )
    R_bo = mp_add(Z4, mp_mul(mp_pow(t4, 2, 4, 7), mp_add(X4, Y4, 7), 7), 7)
    c_bo, _ = compute_3var_char_poly_decoupling(Q_bo, R_bo, 4, 7)
    assert all(k[0] >= 1 for k in c_bo[3]) and mp_eval_sub(c_bo[2], [{}, X4, Y4, Z4], 4, 7) == one4_7
    assert all(k[0] >= 1 for k in c_bo[1]) and all(k[0] >= 2 for k in c_bo[0])
    V0_bo = {(k[0] - 2, k[1], k[2], k[3]): c_bo[0][k] for k in c_bo[0]}
    assert mp_eval_sub(V0_bo, [{}, X4, Y4, Z4], 4, 7) == mp_const(6, 4, 7)  # -1 mod 7, global unit on O_{K*}^2!
    # Universal 8-var 4-leaf (3 active, 1 empty) zero-basepoint R_{inv, reg} certificate for c^2 t / F (s=0, p=7)!
    V0_bo8 = rf_div(rf_sub(rf_sub(rf_mul(Q8, M8, nv8, 7), rf_mul(Uchi8, rf_pow(R8, 2, nv8, 7), nv8, 7), nv8, 7), rf_mul(t8, rf_mul(B1_8, R8, nv8, 7), nv8, 7), nv8, 7), t2_8, nv8, 7)
    HmQ0, HpQ0, BQ0 = make_c4_switch_allB_rf(rf_div(rf_mul(t8, Q8, nv8, 7), c8, nv8, 7), nv8, 7)
    Hm20, Hp20, B20 = make_c4_switch_allB_rf(rf_div(Q8, c8, nv8, 7), nv8, 7)
    Hm0, Hp0, B0 = make_c4_switch_allB_rf(R8, nv8, 7)
    assert mp_eval_sub(HmQ0[1], sub_qr0, nv8, 7) != {} and mp_eval_sub(Hm20[1], sub_qr0, nv8, 7) != {} and mp_eval_sub(Hm0[1], sub_qr0, nv8, 7) != {}
    # Pole-free regularized inverse R_{inv,reg} = -(Hp0 * B0[1] * Uchi + Hp0^2 * B1) / V0!
    R_inv_reg = rf_div(rf_sub(rf_const(0, nv8, 7), rf_add(rf_mul(rf_mul(Hp0, B0[1], nv8, 7), Uchi8, nv8, 7), rf_mul(rf_pow(Hp0, 2, nv8, 7), B1_8, nv8, 7), nv8, 7), nv8, 7), V0_bo8, nv8, 7)
    assert rf_eq(rf_mul(R_inv_reg, rf_div(R8, t8, nv8, 7), nv8, 7), rf_sub(rf_pow(Hp0, 2, nv8, 7), rf_div(rf_mul(rf_pow(Hp0, 2, nv8, 7), rf_mul(Q8, M8, nv8, 7), nv8, 7), rf_mul(t2_8, V0_bo8, nv8, 7), nv8, 7), nv8, 7), 7)
    # Verify ALL 4 leaves (Leaf 1, Leaf 2 empty, Leaf 3a, Leaf 3b), exact PoU, & literal assembled single-eq rf_eq!
    GQ0 = rf_add(one8, HpQ0, nv8, 7)
    G0_o = rf_add(one8, Hp0, nv8, 7)
    L1_o = rf_mul(HmQ0, GQ0, nv8, 7)
    L2_o = rf_mul(rf_pow(HpQ0, 2, nv8, 7), rf_mul(Hm0, G0_o, nv8, 7), nv8, 7)
    L3a_o = rf_mul(rf_mul(rf_pow(HpQ0, 2, nv8, 7), rf_pow(Hp0, 2, nv8, 7), nv8, 7), rf_mul(Hm20, rf_add(one8, Hp20, nv8, 7), nv8, 7), nv8, 7)
    L3b_o = rf_mul(rf_mul(rf_pow(HpQ0, 2, nv8, 7), rf_pow(Hp0, 2, nv8, 7), nv8, 7), rf_pow(Hp20, 2, nv8, 7), nv8, 7)
    assert rf_eq(rf_add(rf_add(L1_o, L2_o, nv8, 7), rf_add(L3a_o, L3b_o, nv8, 7), nv8, 7), one8, 7)
    # Leaf 1: N1_o = t^3 * GQ0 * BQ0[5] / U -> N1_o * F / (c^2 t) = L1_o + e1_o (e1_o = t^2 * GQ0 * BQ0[5] * R / U in t^2 R_gamma!)
    N1_o = rf_div(rf_mul(rf_mul(rf_pow(t8, 3, nv8, 7), GQ0, nv8, 7), BQ0[5], nv8, 7), U8, nv8, 7)
    e1_o = rf_div(rf_mul(rf_mul(t2_8, GQ0, nv8, 7), rf_mul(BQ0[5], R8, nv8, 7), nv8, 7), U8, nv8, 7)
    assert rf_eq(rf_mul(N1_o, F8, nv8, 7), rf_mul(rf_mul(rf_pow(c8, 2, nv8, 7), t8, nv8, 7), rf_add(L1_o, e1_o, nv8, 7), nv8, 7), 7)
    # Leaf 2 (EMPTY!): L2_o identically expressed in t R_gamma via Uchi*R^2 + t B1*R + t^2 V0 = Q*M!
    L2_o_alg = rf_div(rf_mul(G0_o, rf_sub(rf_mul(c8, rf_mul(rf_mul(HpQ0, BQ0[1], nv8, 7), rf_mul(B0[5], M8, nv8, 7), nv8, 7), nv8, 7), rf_mul(rf_pow(HpQ0, 2, nv8, 7), rf_add(rf_mul(t8, rf_mul(B0[6], B1_8, nv8, 7), nv8, 7), rf_mul(t2_8, rf_mul(B0[5], V0_bo8, nv8, 7), nv8, 7), nv8, 7), nv8, 7), nv8, 7), nv8, 7), Uchi8, nv8, 7)
    assert rf_eq(L2_o, L2_o_alg, 7)
    # Leaf 3a (e3a_o written explicitly via t * Hp0 * B0[1] in t R_gamma, ZERO bare Hp0^2 * R!):
    N3a_o = rf_div(rf_mul(rf_mul(t8, rf_mul(rf_pow(HpQ0, 2, nv8, 7), rf_pow(Hp0, 2, nv8, 7), nv8, 7), nv8, 7), rf_mul(rf_add(one8, Hp20, nv8, 7), B20[5], nv8, 7), nv8, 7), U8, nv8, 7)
    e3a_o = rf_div(rf_mul(rf_mul(t8, rf_mul(rf_pow(HpQ0, 2, nv8, 7), rf_mul(Hp0, B0[1], nv8, 7), nv8, 7), nv8, 7), rf_mul(rf_add(one8, Hp20, nv8, 7), B20[5], nv8, 7), nv8, 7), U8, nv8, 7)
    assert rf_eq(rf_mul(N3a_o, F8, nv8, 7), rf_mul(rf_mul(rf_pow(c8, 2, nv8, 7), t8, nv8, 7), rf_add(L3a_o, e3a_o, nv8, 7), nv8, 7), 7)
    # Leaf 3b:
    N3b_o = rf_mul(rf_mul(rf_pow(HpQ0, 2, nv8, 7), rf_pow(Hp20, 2, nv8, 7), nv8, 7), R_inv_reg, nv8, 7)
    e3b_o = rf_sub(
        rf_mul(t8, rf_mul(rf_mul(rf_pow(HpQ0, 2, nv8, 7), rf_pow(B20[1], 2, nv8, 7), nv8, 7), rf_mul(U8, R_inv_reg, nv8, 7), nv8, 7), nv8, 7),
        rf_div(rf_mul(rf_div(c8, t8, nv8, 7), rf_mul(rf_mul(rf_pow(HpQ0, 2, nv8, 7), rf_pow(Hp0, 2, nv8, 7), nv8, 7), rf_mul(rf_mul(Hp20, B20[1], nv8, 7), M8, nv8, 7), nv8, 7), nv8, 7), V0_bo8, nv8, 7),
        nv8, 7
    )
    assert rf_eq(rf_mul(N3b_o, F8, nv8, 7), rf_mul(rf_mul(rf_pow(c8, 2, nv8, 7), t8, nv8, 7), rf_add(L3b_o, e3b_o, nv8, 7), nv8, 7), 7)
    # Full assembled 4-leaf single-equation rf_eq for c^2 t / F!
    cd_o = mp_mul(mp_mul(mp_mul(mp_pow(HmQ0[1], 2, nv8, 7), mp_pow(Hm0[1], 2, nv8, 7), 7), mp_pow(Hm20[1], 2, nv8, 7), 7), mp_mul(mp_mul(U8[0], Uchi8[0], 7), V0_bo8[0], 7), 7)
    N_o_all = rf_sum_over_den([(1, N1_o), (1, N3a_o), (1, N3b_o)], cd_o, nv8, 7)
    Den_o_all = rf_sum_over_den([(1, one8), (1, e1_o), (-1, L2_o_alg), (1, e3a_o), (1, e3b_o)], cd_o, nv8, 7)
    assert rf_eq(rf_mul(N_o_all, F8, nv8, 7), rf_mul(rf_mul(rf_pow(c8, 2, nv8, 7), t8, nv8, 7), Den_o_all, nv8, 7), 7)
    ok = ok + 1

    # --- 1B-1: Theorem B2-1(C) — 3-Var Opposite-Parity Conjugate 2D Sheets on Pure Linear R = Z - t + t^2 X Y ---
    Q_op = mp_sub(
        mp_add(mp_mul(t4, mp_pow(Z4, 3, 4, 7), 7), mp_pow(Z4, 2, 4, 7), 7),
        mp_mul(mp_pow(t4, 2, 4, 7), mp_add(one4_7, mp_mul(t4, mp_add(one4_7, mp_add(mp_mul(t4, X4, 7), mp_mul(t4, mp_pow(Y4, 2, 4, 7), 7), 7), 7), 7), 7), 7),
        7
    )
    R_op = mp_add(mp_sub(Z4, t4, 7), mp_mul(mp_pow(t4, 3, 4, 7), mp_mul(X4, Y4, 7), 7), 7)
    c_op, _ = compute_3var_char_poly_decoupling(Q_op, R_op, 4, 7)
    # Verify exact Newton-slope Cell-1 split: v(c_1) = 1 (u_1 == 2 mod t), v(c_0) = 3 (u_0 == 6 mod t) -> 2*1 < 3!
    assert all(k[0] >= 1 for k in c_op[1]) and all(k[0] >= 3 for k in c_op[0])
    u1_op = {(k[0] - 1, k[1], k[2], k[3]): c_op[1][k] for k in c_op[1]}
    u0_op = {(k[0] - 3, k[1], k[2], k[3]): c_op[0][k] for k in c_op[0]}
    assert mp_eval_sub(u1_op, [{}, X4, Y4, Z4], 4, 7) == mp_const(2, 4, 7)
    assert mp_eval_sub(u0_op, [{}, X4, Y4, Z4], 4, 7) == mp_const(6, 4, 7)
    # Hensel-lift BOTH 2D sheets at (X, Y) = (1, 2) mod t^16: Sheet 1 EVEN val 2 (res 4), Sheet 2 ODD val 1 (res 5)!
    dQ_op = mp_diff(Q_op, 3, 7)
    sh1 = ser_hensel_root(lambda zs: eval_mp_series(Q_op, [{0: 1}, {0: 2}, zs], 20, 7), lambda zs: eval_mp_series(dQ_op, [{0: 1}, {0: 2}, zs], 20, 7), {1: 1}, 16, 7)
    sh2 = ser_hensel_root(lambda zs: eval_mp_series(Q_op, [{0: 1}, {0: 2}, zs], 20, 7), lambda zs: eval_mp_series(dQ_op, [{0: 1}, {0: 2}, zs], 20, 7), {1: 6}, 16, 7)
    r_sh1 = eval_mp_series(R_op, [{0: 1}, {0: 2}, sh1], 16, 7)
    r_sh2 = eval_mp_series(R_op, [{0: 1}, {0: 2}, sh2], 16, 7)
    assert ser_val(r_sh1) == 2 and r_sh1[2] == 4  # EVEN sheet, -4 = 3 in NS_7!
    assert ser_val(r_sh2) == 1 and r_sh2[1] == 5  # ODD sheet!
    # Verify universal deep-sheet zero-pole identity H_{1+}^2 * (R / t) = t * H_{1+} * B_1[1] -> leaf 4 C2(W^2 + 4) closure!
    _, Hp1_s, B1_s = make_c4_switch_allB_rf(rf_div(R8, t8, nv8, 7), nv8, 7)
    assert rf_eq(rf_mul(rf_pow(Hp1_s, 2, nv8, 7), rf_div(R8, t8, nv8, 7), nv8, 7), rf_mul(t8, rf_mul(Hp1_s, B1_s[1], nv8, 7), nv8, 7), 7)
    u0_8 = rf_div(rf_sub(rf_sub(rf_mul(Q8, M8, nv8, 7), rf_mul(Uchi8, rf_pow(R8, 2, nv8, 7), nv8, 7), nv8, 7), rf_mul(t8, rf_mul(B1_8, R8, nv8, 7), nv8, 7), nv8, 7), rf_pow(t8, 3, nv8, 7), nv8, 7)
    # Deep sheet (v(R) >= 2): R / t^2 = -u0/B1 - (Uchi/B1)*(R/t)*(R/t^2) + Q*M/(t^3*B1), multiplied by Hp1^2 uses Hp1^2*(R/t) = t*Hp1*B1[1]!
    E_deep = make_c2_poly_inv_rf(W8, [4, 0, 1], nv8, 7)  # 1 / (W^2 + 4), anisotropic mod 7 (-4 = 3 in NS_7)!
    assert all(mod_p(w * w + 4, 7) != 0 for w in range(7))
    W_dp = rf_pow(Hp1_s, 2, nv8, 7)
    N_dp = rf_mul(W_dp, E_deep, nv8, 7)
    e_dp = rf_mul(
        E_deep,
        rf_add(
            rf_mul(W_dp, rf_add(rf_mul(rf_sub(U8, one8, nv8, 7), rf_pow(W8, 2, nv8, 7), nv8, 7), rf_sub(rf_sub(rf_const(0, nv8, 7), rf_div(u0_8, B1_8, nv8, 7), nv8, 7), rf_const(4, nv8, 7), nv8, 7), nv8, 7), nv8, 7),
            rf_sub(
                rf_div(rf_mul(W_dp, rf_mul(rf_div(c8, t2_8, nv8, 7), rf_mul(W8, M8, nv8, 7), nv8, 7), nv8, 7), B1_8, nv8, 7),
                rf_div(rf_mul(t8, rf_mul(Uchi8, rf_pow(B1_s[1], 2, nv8, 7), nv8, 7), nv8, 7), B1_8, nv8, 7),
                nv8, 7
            ),
            nv8, 7
        ),
        nv8, 7
    )
    assert rf_eq(rf_mul(N_dp, F8, nv8, 7), rf_mul(rf_mul(rf_pow(c8, 2, nv8, 7), t2_8, nv8, 7), rf_add(W_dp, e_dp, nv8, 7), nv8, 7), 7)
    ok = ok + 1

    # --- 1B-2: NEW 3-Var Curved 1D Base-Collision Locus {B(B + 2) = 0} (BOTH Parabolas {Y = X^2} U {Y = X^2 - 2}!) ---
    # Q_col = t Z^3 + Z^2 - t^2(1 + t(1 + t X)), R_col = Z - t(1 + Y - X^2) over F_7!
    # Off BOTH parabolas (v(B*(B+2)) = 0): v(c_0)=2 == 2*v(c_1) [Balanced Cell 2]!
    # Along BOTH parabolas {Y = X^2} AND {Y = X^2 - 2} (v(B*(B+2)) >= 1): v(c_0) >= 3 > 2 == 2*v(c_1) [Opposite-Parity Cell 1]!
    B_par = mp_sub(Y4, mp_pow(X4, 2, 4, 7), 7)
    B_tot = mp_mul(B_par, mp_add(B_par, mp_const(2, 4, 7), 7), 7)
    Q_col = mp_sub(
        mp_add(mp_mul(t4, mp_pow(Z4, 3, 4, 7), 7), mp_pow(Z4, 2, 4, 7), 7),
        mp_mul(mp_pow(t4, 2, 4, 7), mp_add(one4_7, mp_mul(t4, mp_add(one4_7, mp_mul(t4, X4, 7), 7), 7), 7), 7),
        7
    )
    R_col = mp_sub(Z4, mp_mul(t4, mp_add(one4_7, B_par, 7), 7), 7)
    c_col, _ = compute_3var_char_poly_decoupling(Q_col, R_col, 4, 7)
    assert all(k[0] >= 1 for k in c_col[1]) and all(k[0] >= 2 for k in c_col[0])
    c0_t2 = {(k[0] - 2, k[1], k[2], k[3]): c_col[0][k] for k in c_col[0]}
    # Check c_0 / t^2 (mod t) == B*(B + 2) -> vanishes EXACTLY along BOTH parabolas {Y = X^2} U {Y = X^2 - 2}!
    c0_mod_t = mp_eval_sub(c0_t2, [{}, X4, Y4, Z4], 4, 7)
    assert c0_mod_t == B_tot
    # Composite nonlinear 2D base switch C4(B*(B + 2)) separates Balanced Cell 2 from BOTH Opposite-Parity parabolas with ZERO 0/0!
    HmB, HpB, _ = make_c4_switch_allB_rf(rf_from_poly(B_tot, 4, 7), 4, 7)
    assert mp_eval_sub(HmB[1], [t4, X4, mp_pow(X4, 2, 4, 7), Z4], 4, 7) == t4                      # Nonzero along {Y = X^2}!
    assert mp_eval_sub(HmB[1], [t4, X4, mp_sub(mp_pow(X4, 2, 4, 7), mp_const(2, 4, 7), 7), Z4], 4, 7) == t4  # Nonzero along {Y = X^2 - 2}!
    assert rf_eq(rf_add(HmB, HpB, 4, 7), rf_const(1, 4, 7), 7)
    # Live Hensel verification on BOTH parabolas: (0, 0) on {Y = X^2} AND (0, 5) on {Y = X^2 - 2} give Opposite-Parity (val 1 vs 2)!
    dQ_col = mp_diff(Q_col, 3, 7)
    for y_pt in ({}, {0: 5}):
        s_p = ser_hensel_root(lambda zs: eval_mp_series(Q_col, [{}, y_pt, zs], 18, 7), lambda zs: eval_mp_series(dQ_col, [{}, y_pt, zs], 18, 7), {1: 1}, 14, 7)
        s_m = ser_hensel_root(lambda zs: eval_mp_series(Q_col, [{}, y_pt, zs], 18, 7), lambda zs: eval_mp_series(dQ_col, [{}, y_pt, zs], 18, 7), {1: 6}, 14, 7)
        vals_col = sorted([ser_val(eval_mp_series(R_col, [{}, y_pt, s_p], 14, 7)), ser_val(eval_mp_series(R_col, [{}, y_pt, s_m], 14, 7))])
        assert vals_col == [1, 2]
    ok = ok + 1

    # --- 1B-3: 3-Var Unbounded-Root Capture Obstruction (r_e in m) & Sharp Hensel Threshold Regression ---
    # (a) r_e in m on 3-var surface Q_nl (p=5): R_cap = (1 + t Z)(Z + X + Y^2) -> chi jumps to m_chi = 3 > 2!
    Q_u5 = mp_add(mp_add(mp_mul(t4, mp_pow(Z4, 3, 4, 5), 5), mp_pow(Z4, 2, 4, 5), 5), mp_mul(t4, mp_add(X4, Y4, 5), 5), 5)
    R_cap = mp_mul(mp_add(mp_const(1, 4, 5), mp_mul(t4, Z4, 5), 5), mp_add(Z4, mp_add(X4, mp_pow(Y4, 2, 4, 5), 5), 5), 5)
    c_cap, _ = compute_3var_char_poly_decoupling(Q_u5, R_cap, 4, 5)
    assert all(all(k[0] >= 2 for k in cj) for cj in c_cap)
    c_cap_div = [{(k[0] - 2, k[1], k[2], k[3]): cj[k] for k in cj} for cj in c_cap]
    # After dividing by t^2, leading coeff c_3 / t^2 == 1 (mod t): m_chi jumped from 2 to 3!
    assert mp_eval_sub(c_cap_div[3], [{}, X4, Y4, Z4], 4, 5) == mp_const(1, 4, 5)
    # (b) Sharp 3-var Hensel bound v(c) + s > 2*d_i: Q_h = t Z^3 + Z^2 - t^4*(1 + t X Y), R_h = Z - 1 (p=7, d_i = 2)
    Q_h3 = mp_sub(mp_add(mp_mul(t4, mp_pow(Z4, 3, 4, 7), 7), mp_pow(Z4, 2, 4, 7), 7), mp_mul(mp_pow(t4, 4, 4, 7), mp_add(one4_7, mp_mul(t4, mp_mul(X4, Y4, 7), 7), 7), 7), 7)
    R_h3 = mp_sub(Z4, one4_7, 7)
    # At c = t^5 (5 > 2*d_i = 4), rescaled g(W) = F_h5(1, 1, t^2 + t^3 W) / t^{10} Hensel-lifts W_0 = 0 to an EXACT 3-var root!
    F_h5 = mp_add(mp_pow(Q_h3, 2, 4, 7), mp_mul(mp_pow(t4, 10, 4, 7), R_h3, 7), 7)
    dF_h5 = mp_diff(F_h5, 3, 7)
    def g_h5(ws):
        zs = ser_add({2: 1}, ser_mul({3: 1}, ws, 34, 7), 34, 7)
        fv = eval_mp_series(F_h5, [{0: 1}, {0: 1}, zs], 34, 7)
        return {e - 10: fv[e] for e in fv if e >= 10}
    def dg_h5(ws):
        zs = ser_add({2: 1}, ser_mul({3: 1}, ws, 34, 7), 34, 7)
        dfv = eval_mp_series(dF_h5, [{0: 1}, {0: 1}, zs], 34, 7)
        return {e - 7: dfv[e] for e in dfv if e >= 7}
    w_h5 = ser_hensel_root(g_h5, dg_h5, {}, 20, 7)
    z_h5 = ser_add({2: 1}, ser_mul({3: 1}, w_h5, 28, 7), 28, 7)
    assert ser_val(z_h5) == 2 and ser_val(eval_mp_series(F_h5, [{0: 1}, {0: 1}, z_h5], 30, 7)) >= 28
    ok = ok + 1

    return ok


# ==============================================================================
# SUITE 2 (§2): THEOREM B2-2 — 3-VAR NON-BIRATIONAL ÉTALE S_5 SURFACES (2D TORUS
#               & CURVED PARABOLA), 2D DISCRIMINANT EXCISION, FRACTIONAL-MU EXIT,
#               & SHARP 3-VAR p=5 LINEAR-TUBE RIGIDITY VS. p=7 NONLINEAR SURFACE
# ==============================================================================

def run_suite2():
    ok = 0

    # Canonical non-AS S_5 pair over F_5: P_5(W) = W^5 + 4 W + 2 (5-cycle), Q_5(W) = (W^2 + 2)(W^3 + 3 W + 1) ((2,3)-cycle)
    P5_c = [2, 4, 0, 0, 0, 1]
    Q5_c = fp_mul([2, 0, 1], [1, 1, 0, 1], 5)
    assert fp_ddf_degrees(P5_c, 5) == [5] and fp_ddf_degrees(Q5_c, 5) == [2, 3]
    assert all(fp_eval(P5_c, w, 5) != 0 and fp_eval(Q5_c, w, 5) != 0 for w in range(5))
    # Exact BFS verification of |Gal| = |<(0 1 2 3 4), (0 1)(2 3 4)>|? Wait: (0 1 2 3 4) and (0 1)(2 3) -> cube of (2,3)-cycle is transposition (0 1), generating full S_5 = 120!
    assert perm_group_order([(1, 2, 3, 4, 0), (1, 0, 3, 4, 2)]) == 120

    # --- 2A-1: 3-Var (X, Y)-Varying Étale S_5 Surface F_et^{(3)} with 2D Torus Indicator I(X, Y) = X^4 + Y^4 - X^4 Y^4! ---
    # 1-shot non-birational 4-variable (t, X, Y, Z) single-eq rf_eq using ONLY gamma_5(X), gamma_5(Y), C4(X), C4(Y), C2(P_5), C2(Q_5)!
    nv4 = 4
    t4, X4, Y4, Z4 = [rf_from_poly(mp_var(i, nv4), nv4, 5) for i in range(nv4)]
    one4 = rf_const(1, nv4, 5)
    X4p4, Y4p4 = rf_pow(X4, 4, nv4, 5), rf_pow(Y4, 4, nv4, 5)
    I_xy = rf_sub(rf_add(X4p4, Y4p4, nv4, 5), rf_mul(X4p4, Y4p4, nv4, 5), nv4, 5)
    P5_Z = eval_homog_form_rf(P5_c, Z4, one4, nv4, 5)
    Q5_Z = eval_homog_form_rf(Q5_c, Z4, one4, nv4, 5)
    dPQ_Z = rf_sub(Q5_Z, P5_Z, nv4, 5)
    Pert_et = rf_mul(rf_add(X4, rf_pow(Y4, 2, nv4, 5), nv4, 5), rf_pow(Z4, 2, nv4, 5), nv4, 5)
    F_et3 = rf_add(rf_add(P5_Z, rf_mul(I_xy, dPQ_Z, nv4, 5), nv4, 5), rf_mul(t4, Pert_et, nv4, 5), nv4, 5)
    # Verify symbolic Res_Z(F_et3, dF_et3/dZ) != 0 (mod t) at ALL 25/25 points (a, b) in F_5^2!
    F_et_mod = mp_eval_sub(F_et3[0], [{}, mp_var(1, 4), mp_var(2, 4), mp_var(3, 4)], 4, 5)
    res_et3 = mp_resultant_var(F_et_mod, mp_diff(F_et_mod, 3, 5), 3, 4, 5)
    assert all(mp_eval_sub(res_et3, [{}, mp_const(a, 4, 5), mp_const(b, 4, 5), {}], 4, 5) != {} for a in range(5) for b in range(5))
    # 3-zone 2D partition on O_{K*}^2: Z_10 = HmX^5, Z_01 = HpX^5 * HmY^5, Z_00 = HpX^5 * HpY^5 (Z_10 + Z_01 + Z_00 = 1!)
    HmX, HpX, BX = make_c4_switch_allB_rf(X4, nv4, 5)
    HmY, HpY, BY = make_c4_switch_allB_rf(Y4, nv4, 5)
    gX, gY = make_gamma_p_rf(X4, nv4, 5), make_gamma_p_rf(Y4, nv4, 5)
    Z10 = rf_pow(HmX, 5, nv4, 5)
    Z01 = rf_mul(rf_pow(HpX, 5, nv4, 5), rf_pow(HmY, 5, nv4, 5), nv4, 5)
    Z00 = rf_mul(rf_pow(HpX, 5, nv4, 5), rf_pow(HpY, 5, nv4, 5), nv4, 5)
    assert rf_eq(rf_add(rf_add(Z10, Z01, nv4, 5), Z00, nv4, 5), one4, 5)
    # Exact 2D Fermat-Kochen identities:
    # (1) Z10 * (I_xy - 1) = -Z10 * (1 - X^4)*(1 - Y^4) = t * HmX^4 * BX[4] * gX * ((X^5 - X)^2 - 1) * (1 - Y^4) in t R_gamma!
    zX, zY = rf_sub(rf_pow(X4, 5, nv4, 5), X4, nv4, 5), rf_sub(rf_pow(Y4, 5, nv4, 5), Y4, nv4, 5)
    eta_10 = rf_mul(rf_mul(t4, rf_mul(rf_pow(HmX, 4, nv4, 5), BX[4], nv4, 5), nv4, 5), rf_mul(rf_mul(gX, rf_sub(rf_pow(zX, 2, nv4, 5), one4, nv4, 5), nv4, 5), rf_sub(one4, Y4p4, nv4, 5), nv4, 5), nv4, 5)
    assert rf_eq(rf_mul(Z10, rf_sub(I_xy, one4, nv4, 5), nv4, 5), eta_10, 5)
    # (2) Z01 * (I_xy - 1) = t * HpX^5 * HmY^4 * BY[4] * gY * ((Y^5 - Y)^2 - 1) * (1 - X^4) in t R_gamma!
    eta_01 = rf_mul(rf_mul(t4, rf_mul(rf_pow(HpX, 5, nv4, 5), rf_mul(rf_pow(HmY, 4, nv4, 5), BY[4], nv4, 5), nv4, 5), nv4, 5), rf_mul(rf_mul(gY, rf_sub(rf_pow(zY, 2, nv4, 5), one4, nv4, 5), nv4, 5), rf_sub(one4, X4p4, nv4, 5), nv4, 5), nv4, 5)
    assert rf_eq(rf_mul(Z01, rf_sub(I_xy, one4, nv4, 5), nv4, 5), eta_01, 5)
    # (3) Z00 * I_xy = t^4 * (HpX*BX[1]^4 * HpY^5 + HpX^5 * HpY*BY[1]^4 - t^4 * HpX*BX[1]^4 * HpY*BY[1]^4) in t^4 R_gamma!
    t4_4 = rf_pow(t4, 4, nv4, 5)
    tX4 = rf_mul(HpX, rf_pow(BX[1], 4, nv4, 5), nv4, 5)
    tY4 = rf_mul(HpY, rf_pow(BY[1], 4, nv4, 5), nv4, 5)
    eta_00 = rf_mul(t4_4, rf_sub(rf_add(rf_mul(tX4, rf_pow(HpY, 5, nv4, 5), nv4, 5), rf_mul(rf_pow(HpX, 5, nv4, 5), tY4, nv4, 5), nv4, 5), rf_mul(t4_4, rf_mul(tX4, tY4, nv4, 5), nv4, 5), nv4, 5), nv4, 5)
    assert rf_eq(rf_mul(Z00, I_xy, nv4, 5), eta_00, 5)
    # Assemble exact 1-shot single-equation rf_eq for 1 / F_et3 in R_gamma(O_{K*}^2 x K*)!
    EP5, EQ5 = make_c2_poly_inv_rf(Z4, P5_c, nv4, 5), make_c2_poly_inv_rf(Z4, Q5_c, nv4, 5)
    N_et3 = rf_add(rf_mul(rf_add(Z10, Z01, nv4, 5), EQ5, nv4, 5), rf_mul(Z00, EP5, nv4, 5), nv4, 5)
    e_et3 = rf_add(
        rf_mul(rf_add(eta_10, eta_01, nv4, 5), rf_mul(dPQ_Z, EQ5, nv4, 5), nv4, 5),
        rf_add(rf_mul(eta_00, rf_mul(dPQ_Z, EP5, nv4, 5), nv4, 5), rf_mul(t4, rf_mul(Pert_et, N_et3, nv4, 5), nv4, 5), nv4, 5),
        nv4, 5
    )
    assert rf_eq(rf_div(one4, F_et3, nv4, 5), rf_div(N_et3, rf_add(one4, e_et3, nv4, 5), nv4, 5), 5)
    ok = ok + 1

    # --- 2A-2: 3-Var Curved-Parabola Étale S_5 Surface F_par^{(3)} = P_5(Z) + (Y - X^2)^4 (Q_5 - P_5) + t X Y Z^3! ---
    B_rf = rf_sub(Y4, rf_pow(X4, 2, nv4, 5), nv4, 5)
    B4_rf = rf_pow(B_rf, 4, nv4, 5)
    Pert_par = rf_mul(rf_mul(X4, Y4, nv4, 5), rf_pow(Z4, 3, nv4, 5), nv4, 5)
    F_par3 = rf_add(rf_add(P5_Z, rf_mul(B4_rf, dPQ_Z, nv4, 5), nv4, 5), rf_mul(t4, Pert_par, nv4, 5), nv4, 5)
    F_par_mod = mp_eval_sub(F_par3[0], [{}, mp_var(1, 4), mp_var(2, 4), mp_var(3, 4)], 4, 5)
    res_par3 = mp_resultant_var(F_par_mod, mp_diff(F_par_mod, 3, 5), 3, 4, 5)
    assert all(mp_eval_sub(res_par3, [{}, mp_const(a, 4, 5), mp_const(b, 4, 5), {}], 4, 5) != {} for a in range(5) for b in range(5))
    # 1 nonlinear curve-switch C4(B) + gamma_5(B) + C2(P_5), C2(Q_5) closes 1 / F_par3 in ONE shot!
    HmB, HpB, BB = make_c4_switch_allB_rf(B_rf, nv4, 5)
    gB = make_gamma_p_rf(B_rf, nv4, 5)
    zB = rf_sub(rf_pow(B_rf, 5, nv4, 5), B_rf, nv4, 5)
    ZB_m, ZB_p = rf_pow(HmB, 5, nv4, 5), rf_pow(HpB, 5, nv4, 5)
    assert rf_eq(rf_add(ZB_m, ZB_p, nv4, 5), one4, 5)
    eta_Bm = rf_mul(rf_mul(t4, rf_mul(rf_pow(HmB, 4, nv4, 5), BB[4], nv4, 5), nv4, 5), rf_mul(gB, rf_sub(rf_pow(zB, 2, nv4, 5), one4, nv4, 5), nv4, 5), nv4, 5)
    eta_Bp = rf_mul(t4_4, rf_mul(HpB, rf_pow(BB[1], 4, nv4, 5), nv4, 5), nv4, 5)
    assert rf_eq(rf_mul(ZB_m, rf_sub(B4_rf, one4, nv4, 5), nv4, 5), eta_Bm, 5)
    assert rf_eq(rf_mul(ZB_p, B4_rf, nv4, 5), eta_Bp, 5)
    N_par3 = rf_add(rf_mul(ZB_m, EQ5, nv4, 5), rf_mul(ZB_p, EP5, nv4, 5), nv4, 5)
    e_par3 = rf_add(
        rf_add(rf_mul(eta_Bm, rf_mul(dPQ_Z, EQ5, nv4, 5), nv4, 5), rf_mul(eta_Bp, rf_mul(dPQ_Z, EP5, nv4, 5), nv4, 5), nv4, 5),
        rf_mul(t4, rf_mul(Pert_par, N_par3, nv4, 5), nv4, 5),
        nv4, 5
    )
    assert rf_eq(rf_div(one4, F_par3, nv4, 5), rf_div(N_par3, rf_add(one4, e_par3, nv4, 5), nv4, 5), 5)
    ok = ok + 1

    # --- 2A-3: 3-Var Global Hensel-Bezout Ceiling & 1D Discriminant-Curve Tube Excision ---
    # F_exc = Z^5 + (Y - X^2) Z^3 + t^2 over F_5 -> Res_Z(F_exc, dF_exc/dZ) vanishes on 1D curve {Y = X^2}!
    # Exact 3-var Sylvester-Bezout + weighted-AM-GM rf_eq excising {v(Y - X^2) >= 2}!
    t4_p, X4_p, Y4_p, Z4_p = [mp_var(i, 4) for i in range(4)]
    B_mp5 = mp_sub(Y4_p, mp_pow(X4_p, 2, 4, 5), 5)
    F_exc_mp = mp_add(mp_add(mp_pow(Z4_p, 5, 4, 5), mp_mul(B_mp5, mp_pow(Z4_p, 3, 4, 5), 5), 5), mp_pow(t4_p, 2, 4, 5), 5)
    U_ex, V_ex, R_ex = mp_sylvester_bezout_var(F_exc_mp, mp_diff(F_exc_mp, 3, 5), 3, 4, 5)
    assert mp_add(mp_mul(U_ex, F_exc_mp, 5), mp_mul(V_ex, mp_diff(F_exc_mp, 3, 5), 5), 5) == R_ex
    assert all(k[3] == 0 for k in R_ex)  # Purely in F_5[t, X, Y]!
    # Along {v(Y - X^2) >= 2}, write B = t^2 * b_in -> F_exc = (Z^5 + t^2) + t^2 * b_in * Z^3;
    # Single C4(Z) switch closes t^2 / F_exc via Z^3 / (Z^5 + t^2) = t * B_Z[3] * ...!
    nv3 = 3  # (t, b_in, Z)
    t3, bin3, Z3 = [rf_from_poly(mp_var(i, nv3), nv3, 5) for i in range(nv3)]
    one3 = rf_const(1, nv3, 5)
    t2_3 = rf_pow(t3, 2, nv3, 5)
    F_in3 = rf_add(rf_add(rf_pow(Z3, 5, nv3, 5), t2_3, nv3, 5), rf_mul(t2_3, rf_mul(bin3, rf_pow(Z3, 3, nv3, 5), nv3, 5), nv3, 5), nv3, 5)
    HmZ, HpZ, BZ = make_c4_switch_allB_rf(Z3, nv3, 5)
    G2_Z = rf_add(rf_add(one3, rf_mul(rf_const(2, nv3, 5), HpZ, nv3, 5), nv3, 5), rf_mul(rf_const(3, nv3, 5), rf_pow(HpZ, 2, nv3, 5), nv3, 5), nv3, 5)
    W1_in = rf_mul(rf_pow(HmZ, 2, nv3, 5), G2_Z, nv3, 5)
    W2_in = rf_mul(rf_pow(HpZ, 3, nv3, 5), rf_sub(rf_const(4, nv3, 5), rf_mul(rf_const(3, nv3, 5), HpZ, nv3, 5), nv3, 5), nv3, 5)
    assert rf_eq(rf_add(W1_in, W2_in, nv3, 5), one3, 5)
    N_in = rf_add(rf_mul(rf_mul(t2_3, G2_Z, nv3, 5), rf_mul(BZ[4], BZ[1], nv3, 5), nv3, 5), W2_in, nv3, 5)
    e1_in = rf_mul(G2_Z, rf_add(rf_mul(t2_3, rf_mul(BZ[4], BZ[1], nv3, 5), nv3, 5), rf_mul(t2_3, rf_mul(rf_mul(HmZ, BZ[3], nv3, 5), bin3, nv3, 5), nv3, 5), nv3, 5), nv3, 5)
    e2_in = rf_mul(rf_sub(rf_const(4, nv3, 5), rf_mul(rf_const(3, nv3, 5), HpZ, nv3, 5), nv3, 5), rf_add(rf_mul(t3, rf_mul(rf_pow(BZ[1], 2, nv3, 5), BZ[3], nv3, 5), nv3, 5), rf_mul(rf_pow(t3, 3, nv3, 5), rf_mul(rf_mul(rf_pow(BZ[1], 2, nv3, 5), BZ[1], nv3, 5), bin3, nv3, 5), nv3, 5), nv3, 5), nv3, 5)
    assert rf_eq(rf_div(t2_3, F_in3, nv3, 5), rf_div(N_in, rf_add(one3, rf_add(e1_in, e2_in, nv3, 5), nv3, 5), nv3, 5), 5)
    ok = ok + 1

    # --- 2B-1: 3-Var Fractional-Envelope A_0-Winner (mu_0 = +1 & -1!) + Intermediate-Winner Tame Exit (m_+ = 3 < 5) ---
    # 7-var (t, a0, a1, a2, a3, a4, Z) with mu_0 = +1 (A_0 = t^6 a0, A_j = t^{5-j + s_j} a_j, s=[1,1,1,1]) AND mu_0 = -1!
    nv7 = 7
    t7, a0_7, a1_7, a2_7, a3_7, a4_7, Z7 = [rf_from_poly(mp_var(i, nv7), nv7, 5) for i in range(nv7)]
    one7 = rf_const(1, nv7, 5)
    as7 = [a1_7, a2_7, a3_7, a4_7]
    for mu0 in (1, -1):
        # F_mu = Z^5 + sum_{j=1}^4 t^{(5-j)*mu0 + 1} a_j Z^j + t^{5*mu0 + 1} a0
        t_mu = rf_pow(t7, mu0, nv7, 5)
        z_mu = rf_div(Z7, t_mu, nv7, 5)
        F_mu = rf_add(rf_pow(Z7, 5, nv7, 5), rf_mul(rf_pow(t7, 5 * mu0 + 1, nv7, 5), a0_7, nv7, 5), nv7, 5)
        for j in range(1, 5):
            F_mu = rf_add(F_mu, rf_mul(rf_mul(rf_pow(t7, (5 - j) * mu0 + 1, nv7, 5), as7[j - 1], nv7, 5), rf_pow(Z7, j, nv7, 5), nv7, 5), nv7, 5)
        Hm_m, Hp_m, B_m = make_c4_switch_allB_rf(z_mu, nv7, 5)
        G1_m = rf_add(one7, rf_mul(rf_const(2, nv7, 5), Hp_m, nv7, 5), nv7, 5)
        W2_m = rf_mul(rf_pow(Hp_m, 2, nv7, 5), rf_sub(rf_const(3, nv7, 5), rf_mul(rf_const(2, nv7, 5), Hp_m, nv7, 5), nv7, 5), nv7, 5)
        # Note numerator uses t * a0 (NOT A_0 = t^{5*mu0+1} a0!) matching R28-A2-1 fix!
        N_m = rf_add(rf_mul(rf_mul(t7, a0_7, nv7, 5), rf_mul(G1_m, rf_mul(B_m[4], B_m[1], nv7, 5), nv7, 5), nv7, 5), W2_m, nv7, 5)
        e1_m = rf_mul(t7, rf_mul(B_m[4], rf_mul(B_m[1], a0_7, nv7, 5), nv7, 5), nv7, 5)
        e2_m = rf_mul(t7, rf_mul(B_m[1], B_m[4], nv7, 5), nv7, 5)
        for j in range(1, 5):
            e1_m = rf_add(e1_m, rf_mul(t7, rf_mul(rf_mul(Hm_m, B_m[j], nv7, 5), as7[j - 1], nv7, 5), nv7, 5), nv7, 5)
            aj = 1 if j == 1 else 2
            e2_m = rf_add(e2_m, rf_mul(rf_pow(t7, aj, nv7, 5), rf_mul(rf_mul(rf_pow(Hp_m, 2 - aj, nv7, 5), rf_pow(B_m[1], aj - 1, nv7, 5), nv7, 5), rf_mul(B_m[j - aj + 1], as7[j - 1], nv7, 5), nv7, 5), nv7, 5), nv7, 5)
        e1_m = rf_mul(G1_m, e1_m, nv7, 5)
        e2_m = rf_div(rf_mul(rf_sub(rf_const(3, nv7, 5), rf_mul(rf_const(2, nv7, 5), Hp_m, nv7, 5), nv7, 5), e2_m, nv7, 5), a0_7, nv7, 5)
        A0_mu = rf_mul(rf_pow(t7, 5 * mu0 + 1, nv7, 5), a0_7, nv7, 5)
        assert rf_eq(rf_div(A0_mu, F_mu, nv7, 5), rf_div(N_m, rf_add(one7, rf_add(e1_m, e2_m, nv7, 5), nv7, 5), nv7, 5), 5)
    # 3-var intermediate-winner fractional-mu = 5/2 exit to tame Weierstrass degree m_+ = 3 < 5:
    # F_int = Z^5 + t^5*(1 + t X) Z^3 + t^{13}*(1 + t Y^2) -> rescaling Z = t^3 Z_t gives t^{14}*(t Z_t^5 + (1+t X) Z_t^3 + t^{-1}... wait: t^{14}*(1+t Y^2)):
    F_int3 = mp_add(
        mp_add(mp_pow(Z4_p, 5, 4, 5), mp_mul(mp_pow(t4_p, 5, 4, 5), mp_mul(mp_add(mp_const(1, 4, 5), mp_mul(t4_p, X4_p, 5), 5), mp_pow(Z4_p, 3, 4, 5), 5), 5), 5),
        mp_mul(mp_pow(t4_p, 14, 4, 5), mp_add(mp_const(1, 4, 5), mp_mul(t4_p, mp_pow(Y4_p, 2, 4, 5), 5), 5), 5),
        5
    )
    # Inner disk Z = t^3 Z_t: divide by t^{14} -> F_in_t = t Z_t^5 + (1 + t X) Z_t^3 + (1 + t Y^2) has Weierstrass deg m_+ = 3 < 5!
    F_in_sub = mp_eval_sub(F_int3, [t4_p, X4_p, Y4_p, mp_mul(mp_pow(t4_p, 3, 4, 5), Z4_p, 5)], 4, 5)
    assert all(k[0] >= 14 for k in F_in_sub)
    F_in_norm = {(k[0] - 14, k[1], k[2], k[3]): F_in_sub[k] for k in F_in_sub}
    F_in_mod = mp_eval_sub(F_in_norm, [{}, X4_p, Y4_p, Z4_p], 4, 5)
    assert max(k[3] for k in F_in_mod) == 3  # Strictly tame m_+ = 3 < 5!
    ok = ok + 1

    # --- 2B-2: Sharp 3-Var p=5 Linear-Tube Rigidity vs. p=7 Nonlinear 3-Var Surface-Tube Contrast ---
    # At p = 5: (Z - X - Y^2)*(Z^2 + 2)^2 + t^{10} -> simple linear surface cofactor forces Hensel root mod t^{32}!
    F_rig5 = mp_add(
        mp_mul(mp_sub(Z4_p, mp_add(X4_p, mp_pow(Y4_p, 2, 4, 5), 5), 5), mp_pow(mp_add(mp_pow(Z4_p, 2, 4, 5), mp_const(2, 4, 5), 5), 2, 4, 5), 5),
        mp_pow(t4_p, 10, 4, 5), 5
    )
    dF_rig5 = mp_diff(F_rig5, 3, 5)
    z_r5 = ser_hensel_root(
        lambda zs: eval_mp_series(F_rig5, [{0: 1}, {0: 2}, zs], 36, 5),
        lambda zs: eval_mp_series(dF_rig5, [{0: 1}, {0: 2}, zs], 36, 5),
        {0: 0}, 32, 5  # X + Y^2 = 1 + 4 = 0 mod 5!
    )
    assert ser_val(eval_mp_series(F_rig5, [{0: 1}, {0: 2}, z_r5], 36, 5)) >= 32
    # At p = 7: F_7^{(3)} = (Z^2 - X^2 + t Y^3)^2 * (Z^3 + 2) + c^2 t (5 vars: t, c, X, Y, Z) -> 1-switch Zero-Frob rf_eq!
    assert all(mod_p(int_pow_pos(w, 3) + 2, 7) != 0 for w in range(7))
    nv5 = 5
    t5, c5, X5, Y5, Z5 = [rf_from_poly(mp_var(i, nv5), nv5, 7) for i in range(nv5)]
    one5 = rf_const(1, nv5, 7)
    Q2_7 = rf_add(rf_sub(rf_pow(Z5, 2, nv5, 7), rf_pow(X5, 2, nv5, 7), nv5, 7), rf_mul(t5, rf_pow(Y5, 3, nv5, 7), nv5, 7), nv5, 7)
    U3_7 = rf_add(rf_pow(Z5, 3, nv5, 7), rf_const(2, nv5, 7), nv5, 7)
    c2t_7 = rf_mul(rf_pow(c5, 2, nv5, 7), t5, nv5, 7)
    F7_3 = rf_add(rf_mul(rf_pow(Q2_7, 2, nv5, 7), U3_7, nv5, 7), c2t_7, nv5, 7)
    _, Hp7, B7 = make_c4_switch_allB_rf(rf_div(Q2_7, c5, nv5, 7), nv5, 7)
    EU3_7 = make_c2_poly_inv_rf(Z5, [2, 0, 0, 1], nv5, 7)
    G7 = rf_add(one5, Hp7, nv5, 7)
    N7 = rf_add(rf_mul(rf_mul(t5, G7, nv5, 7), rf_mul(B7[5], EU3_7, nv5, 7), nv5, 7), rf_pow(Hp7, 2, nv5, 7), nv5, 7)
    e7 = rf_add(rf_mul(rf_mul(t5, G7, nv5, 7), rf_mul(B7[5], EU3_7, nv5, 7), nv5, 7), rf_mul(t5, rf_mul(rf_pow(B7[1], 2, nv5, 7), U3_7, nv5, 7), nv5, 7), nv5, 7)
    assert rf_eq(rf_div(c2t_7, F7_3, nv5, 7), rf_div(N7, rf_add(one5, e7, nv5, 7), nv5, 7), 7)
    ok = ok + 1

    # --- 2B-3: 3-Var Zero-Basepoint Mixed-Monomial C2-over-C4 Identity (p=5 & p=7, 1D Curve {U = A = 0}) ---
    P7_c = [2, 6, 0, 0, 0, 0, 0, 1]
    assert fp_ddf_degrees(P7_c, 7) == [7]
    for p_mm, coeffs_mm in [(5, P5_c), (5, Q5_c), (7, P7_c)]:
        nv4m = 4  # (t, U, A, TS)
        t_m, U_m, A_m, TS_m = [rf_from_poly(mp_var(i, nv4m), nv4m, p_mm) for i in range(nv4m)]
        Hm1m, _, _ = make_c4_switch_allB_rf(rf_div(U_m, TS_m, nv4m, p_mm), nv4m, p_mm)
        Hm2m, _, _ = make_c4_switch_allB_rf(rf_div(A_m, TS_m, nv4m, p_mm), nv4m, p_mm)
        D1m = rf_add(rf_pow(U_m, p_mm, nv4m, p_mm), rf_mul(t_m, rf_pow(TS_m, p_mm, nv4m, p_mm), nv4m, p_mm), nv4m, p_mm)
        D2m = rf_add(rf_pow(A_m, p_mm, nv4m, p_mm), rf_mul(t_m, rf_pow(TS_m, p_mm, nv4m, p_mm), nv4m, p_mm), nv4m, p_mm)
        v1m = rf_div(rf_mul(A_m, rf_pow(U_m, p_mm - 1, nv4m, p_mm), nv4m, p_mm), D1m, nv4m, p_mm)
        v2m = rf_div(rf_mul(U_m, rf_pow(A_m, p_mm - 1, nv4m, p_mm), nv4m, p_mm), D2m, nv4m, p_mm)
        assert rf_eq(v1m, rf_mul(rf_div(A_m, U_m, nv4m, p_mm), Hm1m, nv4m, p_mm), p_mm)
        assert rf_eq(v2m, rf_mul(rf_div(U_m, A_m, nv4m, p_mm), Hm2m, nv4m, p_mm), p_mm)
        crev = list(reversed(coeffs_mm))
        Ep1 = make_c2_poly_inv_rf(v1m, crev, nv4m, p_mm)
        E01 = rf_mul(rf_pow(v1m, p_mm, nv4m, p_mm), Ep1, nv4m, p_mm)
        E02 = make_c2_poly_inv_rf(v2m, coeffs_mm, nv4m, p_mm)
        Ep2 = rf_mul(rf_pow(v2m, p_mm, nv4m, p_mm), E02, nv4m, p_mm)
        # Strict non-vanishing at U = A = 0!
        sub0 = [mp_var(0, nv4m), {}, {}, mp_var(3, nv4m)]
        assert mp_eval_sub(Ep1[1], sub0, nv4m, p_mm) != {} and mp_eval_sub(E02[1], sub0, nv4m, p_mm) != {}
        _, _, Bv1 = make_c4_switch_allB_rf(v1m, nv4m, p_mm)
        _, _, Bv2 = make_c4_switch_allB_rf(v2m, nv4m, p_mm)
        for m_exp in range(1, p_mm):
            assert rf_eq(rf_mul(rf_pow(v1m, m_exp, nv4m, p_mm), Ep1, nv4m, p_mm), rf_mul(rf_add(E01, rf_mul(t_m, Ep1, nv4m, p_mm), nv4m, p_mm), Bv1[m_exp], nv4m, p_mm), p_mm)
            assert rf_eq(rf_mul(rf_pow(v2m, m_exp, nv4m, p_mm), E02, nv4m, p_mm), rf_mul(rf_add(Ep2, rf_mul(t_m, E02, nv4m, p_mm), nv4m, p_mm), Bv2[m_exp], nv4m, p_mm), p_mm)
    ok = ok + 1

    return ok


# ==============================================================================
# SUITE 3 (§3): THEOREM B2-3 — UNIVERSAL (X, Y)-VARYING ANISOTROPIC WILD S_5 / S_7
#               3-VAR SURFACE CLOSURE (CURVED-LOCUS MODEL I & 2D-TORUS MODEL II)
# ==============================================================================

def verify_regularized_degp_core_master_rf(p, core_c, diff_c):
    # 5-var (t, U, A, TS, eta): F = Phi_core(U, A) + eta * Phi_diff(U, A) + t * TS^p
    # Verifies ZERO-basepoint 3-leaf regularized Core Master + exact affine-linearity in eta!
    nv = 5
    t, U, A, TS, eta = [rf_from_poly(mp_var(i, nv), nv, p) for i in range(nv)]
    one = rf_const(1, nv, p)
    T = rf_mul(t, rf_pow(TS, p, nv, p), nv, p)
    Phi_c = eval_homog_form_rf(core_c, U, A, nv, p)
    Phi_d = eval_homog_form_rf(diff_c, U, A, nv, p)
    F = rf_add(rf_add(Phi_c, rf_mul(eta, Phi_d, nv, p), nv, p), T, nv, p)
    Hm1, Hp1, B1 = make_c4_switch_allB_rf(rf_div(U, TS, nv, p), nv, p)
    Hm2, Hp2, B2 = make_c4_switch_allB_rf(rf_div(A, TS, nv, p), nv, p)
    D1_mp = mp_add(mp_pow(U[0], p, nv, p), mp_mul(t[0], mp_pow(TS[0], p, nv, p), p), p)
    D2_mp = mp_add(mp_pow(A[0], p, nv, p), mp_mul(t[0], mp_pow(TS[0], p, nv, p), p), p)
    D1_rf, D2_rf = rf_from_poly(D1_mp, nv, p), rf_from_poly(D2_mp, nv, p)
    v1 = rf_div(rf_mul(A, rf_pow(U, p - 1, nv, p), nv, p), D1_rf, nv, p)
    v2 = rf_div(rf_mul(U, rf_pow(A, p - 1, nv, p), nv, p), D2_rf, nv, p)
    crev = list(reversed(core_c))
    Ep1 = make_c2_poly_inv_rf(v1, crev, nv, p)
    E02 = make_c2_poly_inv_rf(v2, core_c, nv, p)
    K1_mp, K2_mp = Ep1[1], E02[1]
    sub0 = [mp_var(0, nv), {}, {}, mp_var(3, nv), mp_var(4, nv)]
    assert mp_eval_sub(K1_mp, sub0, nv, p) != {} and mp_eval_sub(K2_mp, sub0, nv, p) != {}
    # Verify exact K1_mp, K2_mp scaling: Ep1 = sc1 * D1^p / K1, E02 = sc2 * D2^p / K2
    sc1_rf = rf_from_poly(mp_exact_div(Ep1[0], mp_pow(D1_mp, p, nv, p), p), nv, p)
    sc2_rf = rf_from_poly(mp_exact_div(E02[0], mp_pow(D2_mp, p, nv, p), p), nv, p)
    # Frobenius-p PoU: W1 = Hm1^p, W2 = Hp1^p * Hm2^p, W3 = Hp1^p * Hp2^p
    W1 = rf_pow(Hm1, p, nv, p)
    W2 = rf_mul(rf_pow(Hp1, p, nv, p), rf_pow(Hm2, p, nv, p), nv, p)
    W3 = rf_mul(rf_pow(Hp1, p, nv, p), rf_pow(Hp2, p, nv, p), nv, p)
    assert rf_eq(rf_add(rf_add(W1, W2, nv, p), W3, nv, p), one, p)
    # Exact cancelled N1 = t * U^{p^2} * U^{p(p-1)} * TS^p / (D1^p * K1) and N2 similarly!
    N1 = rf_mul(sc1_rf, rf_simp(mp_mul(mp_mul(t[0], mp_pow(TS[0], p, nv, p), p), mp_pow(U[0], 2 * p * p - p, nv, p), p), mp_mul(mp_pow(D1_mp, p, nv, p), K1_mp, p), nv, p), nv, p)
    N2 = rf_mul(sc2_rf, rf_simp(mp_mul(mp_mul(mp_pow(t[0], p + 1, nv, p), mp_pow(TS[0], p * p + p, nv, p), p), mp_pow(A[0], 2 * p * p - p, nv, p), p), mp_mul(mp_mul(mp_pow(D1_mp, p, nv, p), mp_pow(D2_mp, p, nv, p), p), K2_mp, p), nv, p), nv, p)
    assert rf_eq(N1, rf_mul(rf_mul(t, W1, nv, p), rf_mul(rf_pow(B1[p - 1], p, nv, p), Ep1, nv, p), nv, p), p)
    assert rf_eq(N2, rf_mul(rf_mul(t, W2, nv, p), rf_mul(rf_pow(B2[p - 1], p, nv, p), E02, nv, p), nv, p), p)
    # Leaf 1 error e1 = e1_0 + eta * e1_1 assembled over exact common denominator D1^{2p} * K1!
    cd1 = mp_mul(mp_pow(D1_mp, 2 * p, nv, p), K1_mp, p)
    t1_terms = [(1, W1), (1, N1)]
    for j in range(p + 1):
        cj = mod_p(core_c[j], p)
        dj = mod_p(diff_c[j], p)
        v1_pow_E = rf_mul(sc1_rf, rf_simp(mp_mul(mp_mul(mp_pow(A[0], p - j, nv, p), mp_pow(U[0], (p - 1) * (p - j), nv, p), p), mp_pow(D1_mp, j, nv, p), p), K1_mp, nv, p), nv, p)
        if cj != 0 and j >= 1:
            # Hm1^p * (Hm1^j - 1) = (U^{p(p+j)} - U^{p^2} D1^j) / D1^{p+j} = -t * Hm1^{p-1} * B1[p-1] * B1[1] * sum_{a=0}^{j-1} Hm1^a
            geom_num = {}
            for a in range(j):
                geom_num = mp_add(geom_num, mp_mul(mp_pow(U[0], p * a, nv, p), mp_pow(D1_mp, j - 1 - a, nv, p), p), p)
            delta_j = rf_simp(mp_scale(mp_mul(mp_mul(t[0], mp_pow(TS[0], p, nv, p), p), mp_mul(mp_pow(U[0], p * p, nv, p), geom_num, p), p), p - 1, p), mp_pow(D1_mp, p + j, nv, p), nv, p)
            t1_terms.append((1, rf_mul(rf_const(cj, nv, p), rf_mul(delta_j, v1_pow_E, nv, p), nv, p)))
        if dj != 0:
            t1_terms.append((1, rf_mul(rf_mul(eta, rf_const(dj, nv, p), nv, p), rf_mul(rf_pow(Hm1, p + j, nv, p), v1_pow_E, nv, p), nv, p)))
    W1_pe1 = rf_sum_over_den(t1_terms, cd1, nv, p)
    assert rf_eq(rf_mul(rf_sum_over_den([(1, N1)], cd1, nv, p), F, nv, p), rf_mul(T, W1_pe1, nv, p), p)
    # Leaf 2 error e2 = e2_0 + eta * e2_1 assembled over exact common denominator D1^p * D2^{2p} * K2!
    cd2 = mp_mul(mp_mul(mp_pow(D1_mp, p, nv, p), mp_pow(D2_mp, 2 * p, nv, p), p), K2_mp, p)
    Hp1p = rf_pow(Hp1, p, nv, p)
    t2_terms = [(1, W2), (1, N2)]
    for j in range(p + 1):
        cj = mod_p(core_c[j], p)
        dj = mod_p(diff_c[j], p)
        v2_pow_E = rf_mul(sc2_rf, rf_simp(mp_mul(mp_mul(mp_pow(U[0], j, nv, p), mp_pow(A[0], (p - 1) * j, nv, p), p), mp_pow(D2_mp, p - j, nv, p), p), K2_mp, nv, p), nv, p)
        if cj != 0 and j <= p - 1:
            geom_num = {}
            for a in range(p - j):
                geom_num = mp_add(geom_num, mp_mul(mp_pow(A[0], p * a, nv, p), mp_pow(D2_mp, p - j - 1 - a, nv, p), p), p)
            delta_j = rf_mul(Hp1p, rf_simp(mp_scale(mp_mul(mp_mul(t[0], mp_pow(TS[0], p, nv, p), p), mp_mul(mp_pow(A[0], p * p, nv, p), geom_num, p), p), p - 1, p), mp_pow(D2_mp, 2 * p - j, nv, p), nv, p), nv, p)
            t2_terms.append((1, rf_mul(rf_const(cj, nv, p), rf_mul(delta_j, v2_pow_E, nv, p), nv, p)))
        if dj != 0:
            t2_terms.append((1, rf_mul(rf_mul(eta, rf_const(dj, nv, p), nv, p), rf_mul(rf_mul(Hp1p, rf_pow(Hm2, 2 * p - j, nv, p), nv, p), v2_pow_E, nv, p), nv, p)))
    W2_pe2 = rf_sum_over_den(t2_terms, cd2, nv, p)
    assert rf_eq(rf_mul(rf_sum_over_den([(1, N2)], cd2, nv, p), F, nv, p), rf_mul(T, W2_pe2, nv, p), p)
    # Leaf 3 error e3 = e3_0 + eta * e3_1 assembled over exact common denominator D1^p * D2^p!
    cd3 = mp_mul(mp_pow(D1_mp, p, nv, p), mp_pow(D2_mp, p, nv, p), p)
    tp_m1 = rf_pow(t, p - 1, nv, p)
    t3_terms = [(1, W3)]
    for j in range(p + 1):
        cj = mod_p(core_c[j], p)
        dj = mod_p(diff_c[j], p)
        mon = rf_mul(tp_m1, rf_mul(rf_mul(rf_pow(Hp1, p - j, nv, p), rf_pow(B1[1], j, nv, p), nv, p), rf_mul(rf_pow(Hp2, j, nv, p), rf_pow(B2[1], p - j, nv, p), nv, p), nv, p), nv, p)
        if cj != 0:
            t3_terms.append((1, rf_mul(rf_const(cj, nv, p), mon, nv, p)))
        if dj != 0:
            t3_terms.append((1, rf_mul(rf_mul(eta, rf_const(dj, nv, p), nv, p), mon, nv, p)))
    W3_pe3 = rf_sum_over_den(t3_terms, cd3, nv, p)
    assert rf_eq(rf_mul(rf_sum_over_den([(1, W3)], cd3, nv, p), F, nv, p), rf_mul(T, W3_pe3, nv, p), p)
    # For p = 5, also verify full assembled single-equation rf_eq over D1^{2p} D2^{2p} K1 K2!
    if p == 5:
        cd_all = mp_mul(cd1, mp_mul(mp_pow(D2_mp, 2 * p, nv, p), K2_mp, p), p)
        N_all = rf_sum_over_den([(1, N1), (1, N2), (1, W3)], cd_all, nv, p)
        Den_all = rf_sum_over_den([(1, W1_pe1), (1, W2_pe2), (1, W3_pe3)], cd_all, nv, p)
        assert rf_eq(rf_mul(N_all, F, nv, 5), rf_mul(T, Den_all, nv, 5), 5)
    return True


def run_suite3():
    ok = 0

    P5_c = [2, 4, 0, 0, 0, 1]
    Q5_c = fp_mul([2, 0, 1], [1, 1, 0, 1], 5)
    d5_c = [mod_p(Q5_c[i] - P5_c[i], 5) for i in range(6)]
    P7_c = [2, 6, 0, 0, 0, 0, 0, 1]
    Q7_c = fp_mul([1, 0, 1], [3, 1, 0, 0, 0, 1], 7)
    d7_c = [mod_p(Q7_c[i] - P7_c[i], 7) for i in range(8)]

    # --- 3A-1: 2D Nonlinear-Curve Shifted Fermat-Kochen Identity (p=5) & 2D Product-Torus Identity (p=5, 7) ---
    # (a) Shifted nonlinear curve B = Y - X^2 with formal c_k (4 vars: t, ck, X, Y):
    nv4 = 4
    t4, ck4, X4, Y4 = [rf_from_poly(mp_var(i, nv4), nv4, 5) for i in range(nv4)]
    one4 = rf_const(1, nv4, 5)
    B4 = rf_sub(Y4, rf_pow(X4, 2, nv4, 5), nv4, 5)
    Bp4 = rf_sub(B4, ck4, nv4, 5)
    _, Hpinf, Binf = make_c4_switch_allB_rf(rf_mul(t4, Bp4, nv4, 5), nv4, 5)
    Hm0B, _, B0B = make_c4_switch_allB_rf(B4, nv4, 5)
    gB4 = make_gamma_p_rf(B4, nv4, 5)
    Hpinf_B = rf_add(Binf[1], rf_mul(ck4, Hpinf, nv4, 5), nv4, 5)
    assert rf_eq(Hpinf_B, rf_mul(Hpinf, B4, nv4, 5), 5)
    Hpinf_10 = rf_pow(Hpinf, 10, nv4, 5)
    brack = rf_sub(rf_pow(rf_sub(rf_pow(Hpinf_B, 5, nv4, 5), rf_mul(rf_pow(Hpinf, 4, nv4, 5), Hpinf_B, nv4, 5), nv4, 5), 2, nv4, 5), Hpinf_10, nv4, 5)
    lhs_fk = rf_mul(rf_mul(Hpinf_10, Hm0B, nv4, 5), rf_sub(rf_pow(B4, 4, nv4, 5), one4, nv4, 5), nv4, 5)
    rhs_fk = rf_mul(rf_mul(t4, gB4, nv4, 5), rf_mul(B0B[4], brack, nv4, 5), nv4, 5)
    assert rf_eq(lhs_fk, rhs_fk, 5)
    # (b) 2D Product-Torus factorization I_p(X, Y) - 1 == -(1 - X^{p-1})(1 - Y^{p-1}) for p in {5, 7}!
    for p_t in (5, 7):
        _, Xt, Yt = [rf_from_poly(mp_var(i, 3), 3, p_t) for i in range(3)]
        onet = rf_const(1, 3, p_t)
        Xp, Yp = rf_pow(Xt, p_t - 1, 3, p_t), rf_pow(Yt, p_t - 1, 3, p_t)
        Ip = rf_sub(rf_add(Xp, Yp, 3, p_t), rf_mul(Xp, Yp, 3, p_t), 3, p_t)
        assert rf_eq(rf_sub(Ip, onet, 3, p_t), rf_sub(rf_const(0, 3, p_t), rf_mul(rf_sub(onet, Xp, 3, p_t), rf_sub(onet, Yp, 3, p_t), 3, p_t), 3, p_t), p_t)
    ok = ok + 1

    # --- 3A-2: Full 5-Var Zero-Basepoint 3-Leaf Core Master single-eq rf_eq for BOTH P_5 and Q_5! ---
    assert verify_regularized_degp_core_master_rf(5, P5_c, d5_c)
    assert verify_regularized_degp_core_master_rf(5, Q5_c, d5_c)
    ok = ok + 1

    # --- 3B-1: Model I — 3-Var Curved-Parabola (X, Y)-Varying S_5 Surface (Constant-c Global-(K*)^3!) ---
    # B = Y - X^2, A = ck*(B - ck), U = Z + X^2 Y + ck X, S = (B - ck)^6 + 2 cm^6,
    # F_M1 = Phi_{P5}(U, A) + B^4*(Phi_{Q5}(U, A) - Phi_{P5}(U, A)) + t * ck^5 * S^5!
    # Verify exact formal-Rank-2 (t, ck, cm, X, Y, Z) pole-ray cancellation + 1D valley curve {B = ck, U = 0} non-vanishing!
    nv6 = 6  # (t, ck, cm, X, Y, Z)
    t6, ck6, cm6, X6, Y6, Z6 = [rf_from_poly(mp_var(i, nv6), nv6, 5) for i in range(nv6)]
    one6 = rf_const(1, nv6, 5)
    B6 = rf_sub(Y6, rf_pow(X6, 2, nv6, 5), nv6, 5)
    Bp6 = rf_sub(B6, ck6, nv6, 5)
    A6 = rf_mul(ck6, Bp6, nv6, 5)
    U6 = rf_add(rf_add(Z6, rf_mul(rf_pow(X6, 2, nv6, 5), Y6, nv6, 5), nv6, 5), rf_mul(ck6, X6, nv6, 5), nv6, 5)
    S6 = rf_add(rf_pow(Bp6, 6, nv6, 5), rf_mul(rf_const(2, nv6, 5), rf_pow(cm6, 6, nv6, 5), nv6, 5), nv6, 5)
    assert all(mod_p(int_pow_pos(w, 6) + 2, 5) != 0 for w in range(5))
    # C2 inverse E_S = cm^6 / S and complement E_Srev = (B')^6 / S -> E_S^5 * T = t * ck^5 * cm^{30} (exact global constant c!)
    ES6 = make_c2_poly_inv_rf(rf_div(Bp6, cm6, nv6, 5), [2, 0, 0, 0, 0, 0, 1], nv6, 5)
    ES6_rev = rf_sub(one6, rf_mul(rf_const(2, nv6, 5), ES6, nv6, 5), nv6, 5)
    assert rf_eq(ES6, rf_div(rf_pow(cm6, 6, nv6, 5), S6, nv6, 5), 5)
    assert rf_eq(ES6_rev, rf_div(rf_pow(Bp6, 6, nv6, 5), S6, nv6, 5), 5)
    # Pole-ray dominance: (A / (ck*S))^{5-j} * (B')^a = (B')^{-(5*(5-j)-a)} * E_Srev^{5-j} -> b = 5*q + r in [1..25]:
    # Since Hminf6 / z^5 = Hpinf6 / t and Hminf6 / z^r = Binf6[5-r], Hminf6^5 / (B')^{5q+r} = t^{4q+r} Hminf6^{5-q-(r>0)} Hpinf6^q Binf6[5-r] in t^{4q+r} R_gamma!
    Hminf6, Hpinf6, Binf6 = make_c4_switch_allB_rf(rf_mul(t6, Bp6, nv6, 5), nv6, 5)
    for b_ex in (1, 5, 17, 21, 25):
        q_b, r_b = divmod_nonneg(b_ex, 5)
        if r_b == 0:
            expr_b = rf_mul(rf_pow(t6, 4 * q_b, nv6, 5), rf_mul(rf_pow(Hminf6, 5 - q_b, nv6, 5), rf_pow(Hpinf6, q_b, nv6, 5), nv6, 5), nv6, 5)
        else:
            expr_b = rf_mul(rf_pow(t6, 4 * q_b + r_b, nv6, 5), rf_mul(rf_mul(rf_pow(Hminf6, 4 - q_b, nv6, 5), rf_pow(Hpinf6, q_b, nv6, 5), nv6, 5), Binf6[5 - r_b], nv6, 5), nv6, 5)
        assert rf_eq(rf_div(rf_pow(Hminf6, 5, nv6, 5), rf_pow(Bp6, b_ex, nv6, 5), nv6, 5), expr_b, 5)
    # Check ALL denominators strictly nonzero along the ENTIRE 1D valley curve {B = ck, U = 0}!
    # Parameterize 1D valley curve symbolically in (t, ck, cm, X): Y = X^2 + ck, Z = -X^2*(X^2 + ck) - ck*X!
    Y_val = mp_add(mp_pow(X6[0], 2, nv6, 5), ck6[0], 5)
    Z_val = mp_sub(mp_sub({}, mp_mul(mp_pow(X6[0], 2, nv6, 5), Y_val, 5), 5), mp_mul(ck6[0], X6[0], 5), 5)
    sub_val = [t6[0], ck6[0], cm6[0], X6[0], Y_val, Z_val]
    assert mp_eval_sub(Bp6[0], sub_val, nv6, 5) == {} and mp_eval_sub(U6[0], sub_val, nv6, 5) == {}
    TS6_mp = mp_mul(ck6[0], S6[0], 5)
    D1_v = mp_add(mp_pow(U6[0], 5, nv6, 5), mp_mul(t6[0], mp_pow(TS6_mp, 5, nv6, 5), 5), 5)
    D2_v = mp_add(mp_pow(A6[0], 5, nv6, 5), mp_mul(t6[0], mp_pow(TS6_mp, 5, nv6, 5), 5), 5)
    assert mp_eval_sub(S6[0], sub_val, nv6, 5) != {}
    assert mp_eval_sub(D1_v, sub_val, nv6, 5) != {} and mp_eval_sub(D2_v, sub_val, nv6, 5) != {}
    ok = ok + 1

    # --- 3B-2: Model II — True 2D-Torus Coupled (X, Y)-Varying S_5 Surface with Genuine 2D Anisotropic Floor S_{2D}(X, Y)! ---
    # U = Z + X^2 Y + ck X, A = ck*(X^2 + 2 Y^2), S_{2D}(X, Y) = (X^2 + 2 Y^2)^2 + 2 cm^4 (W^2 + 2 rootless over F_5!),
    # F_M2 = Phi_{P5}(U, A) + (X^4 + Y^4 - X^4 Y^4)*(Phi_{Q5}(U, A) - Phi_{P5}(U, A)) + t * ck^5 * S_{2D}^5!
    # Verify exact zero-basepoint C2 certificate cm^4 / S_{2D}(X, Y) in R_gamma(K^*(X, Y)) + live 3-zone (Z10, Z01, Z00) evaluation!
    assert all(mod_p(w * w + 2, 5) != 0 for w in range(5))
    nv4s = 4  # (t, cm, X, Y)
    _, cm_s, X_s, Y_s = [rf_from_poly(mp_var(i, nv4s), nv4s, 5) for i in range(nv4s)]
    Q2d = rf_add(rf_pow(X_s, 2, nv4s, 5), rf_mul(rf_const(2, nv4s, 5), rf_pow(Y_s, 2, nv4s, 5), nv4s, 5), nv4s, 5)
    S2d = rf_add(rf_pow(Q2d, 2, nv4s, 5), rf_mul(rf_const(2, nv4s, 5), rf_pow(cm_s, 4, nv4s, 5), nv4s, 5), nv4s, 5)
    ES2d = make_c2_poly_inv_rf(rf_div(Q2d, rf_pow(cm_s, 2, nv4s, 5), nv4s, 5), [2, 0, 1], nv4s, 5)
    assert rf_eq(ES2d, rf_div(rf_pow(cm_s, 4, nv4s, 5), S2d, nv4s, 5), 5)
    assert mp_eval_sub(ES2d[1], [mp_var(0, nv4s), mp_var(1, nv4s), {}, {}], nv4s, 5) != {}
    assert all(mod_p(x * x + 2 * y * y, 5) != 0 for x in range(5) for y in range(5) if (x, y) != (0, 0))
    # Build concrete F_M2(t, X, Y, Z) at (k=1, m=2) and verify live 3-zone (Z10, Z01, Z00) evaluations + exact valley floor 46!
    t4_m2, X4_m2, Y4_m2, Z4_m2 = [mp_var(i, 4) for i in range(4)]
    Q2d_m2 = mp_add(mp_pow(X4_m2, 2, 4, 5), mp_scale(mp_pow(Y4_m2, 2, 4, 5), 2, 5), 5)
    U_m2 = mp_add(mp_add(Z4_m2, mp_mul(mp_pow(X4_m2, 2, 4, 5), Y4_m2, 5), 5), mp_mul(t4_m2, X4_m2, 5), 5)
    A_m2 = mp_mul(t4_m2, Q2d_m2, 5)
    S2d_m2 = mp_add(mp_pow(Q2d_m2, 2, 4, 5), mp_scale(mp_pow(t4_m2, 8, 4, 5), 2, 5), 5)
    I_m2 = mp_sub(mp_add(mp_pow(X4_m2, 4, 4, 5), mp_pow(Y4_m2, 4, 4, 5), 5), mp_mul(mp_pow(X4_m2, 4, 4, 5), mp_pow(Y4_m2, 4, 4, 5), 5), 5)
    def eval_hm2(coeffs_asc, Ump, Amp):
        acc = {}
        d = len(coeffs_asc) - 1
        for j in range(d + 1):
            cj = mod_p(coeffs_asc[j], 5)
            if cj != 0:
                acc = mp_add(acc, mp_scale(mp_mul(mp_pow(Amp, d - j, 4, 5), mp_pow(Ump, j, 4, 5), 5), cj, 5), 5)
        return acc
    F_m2_c = mp_add(mp_add(eval_hm2(P5_c, U_m2, A_m2), mp_mul(I_m2, eval_hm2(d5_c, U_m2, A_m2), 5), 5), mp_mul(mp_pow(t4_m2, 6, 4, 5), mp_pow(S2d_m2, 5, 4, 5), 5), 5)
    # Test all 3 zones on O_L^2 x O_L: Z10 at (1,0,0) [v=5], Z01 at (t,1,0) [v=5], Z00 at (t,t,4t^2+4t^3) [U=0, v=15], & exact valley (0,0,0) [U=A=0, exact floor 46]!
    assert ser_val(eval_mp_series(F_m2_c, [{0: 1}, {}, {}], 20, 5)) == 5
    assert ser_val(eval_mp_series(F_m2_c, [{1: 1}, {0: 1}, {}], 20, 5)) == 5
    assert ser_val(eval_mp_series(F_m2_c, [{1: 1}, {1: 1}, {2: 4, 3: 4}], 30, 5)) == 15
    assert ser_val(eval_mp_series(F_m2_c, [{}, {}, {}], 60, 5)) == 46
    ok = ok + 1

    # --- 3C-1: 3-Var S_7 (|Gal| = 5040) Surface Core Master (p = 7, P_7 vs Q_7)! ---
    assert fp_ddf_degrees(P7_c, 7) == [7] and fp_ddf_degrees(Q7_c, 7) == [2, 5]
    assert all(fp_eval(P7_c, w, 7) != 0 and fp_eval(Q7_c, w, 7) != 0 for w in range(7))
    # Exact BFS verification of |S_7| = 5040 generated by 7-cycle and (2,5)-cycle (whose 5th power is a transposition!)
    assert perm_group_order([(1, 2, 3, 4, 5, 6, 0), (1, 0, 3, 4, 5, 6, 2)]) == 5040
    assert verify_regularized_degp_core_master_rf(7, P7_c, d7_c)
    assert verify_regularized_degp_core_master_rf(7, Q7_c, d7_c)
    ok = ok + 1

    # --- 3C-2: Live Concrete Laurent Cross-Evaluation of Model I across ALL 3-Var Regimes (k=1, m=2)! ---
    # F_M1(t, X, Y, Z) at ck = t, cm = t^2: exact floor = 5*1 + 30*2 + 1 = 66!
    t4_5, X4_5, Y4_5, Z4_5 = [mp_var(i, 4) for i in range(4)]
    B_c = mp_sub(Y4_5, mp_pow(X4_5, 2, 4, 5), 5)
    Bp_c = mp_sub(B_c, t4_5, 5)
    A_c = mp_mul(t4_5, Bp_c, 5)
    U_c = mp_add(mp_add(Z4_5, mp_mul(mp_pow(X4_5, 2, 4, 5), Y4_5, 5), 5), mp_mul(t4_5, X4_5, 5), 5)
    S_c = mp_add(mp_pow(Bp_c, 6, 4, 5), mp_scale(mp_pow(t4_5, 12, 4, 5), 2, 5), 5)
    # Build Phi_P5(U_c, A_c) + B_c^4 * (Phi_Q5 - Phi_P5) + t^6 * S_c^5 directly in mp_ring!
    def eval_homog_mp(coeffs_asc, U_mp, A_mp):
        acc = {}
        d = len(coeffs_asc) - 1
        for j in range(d + 1):
            cj = mod_p(coeffs_asc[j], 5)
            if cj != 0:
                acc = mp_add(acc, mp_scale(mp_mul(mp_pow(A_mp, d - j, 4, 5), mp_pow(U_mp, j, 4, 5), 5), cj, 5), 5)
        return acc
    F_m1_c = mp_add(
        mp_add(eval_homog_mp(P5_c, U_c, A_c), mp_mul(mp_pow(B_c, 4, 4, 5), eval_homog_mp(d5_c, U_c, A_c), 5), 5),
        mp_mul(mp_pow(t4_5, 6, 4, 5), mp_pow(S_c, 5, 4, 5), 5),
        5
    )
    # Test 5 distinct 3-var regimes:
    # (1) 1D valley curve (X=2, Y=4+t, Z=-(4*(4+t)+2t) = 4+4t): B'=0, U=0 -> EXACT global floor val = 66!
    assert ser_val(eval_mp_series(F_m1_c, [{0: 2}, {0: 4, 1: 1}, {0: 4, 1: 4}], 80, 5)) == 66
    # (2) 1D valley curve at X=0 (X=0, Y=t, Z=0): EXACT global floor val = 66!
    assert ser_val(eval_mp_series(F_m1_c, [{}, {1: 1}, {}], 80, 5)) == 66
    # (3) Off-parabola Q_5 core (X=1, Y=2, Z=0 -> B=1, B'=1-t, v(A)=1, U=2+t, v(U)=0): val = 0!
    assert ser_val(eval_mp_series(F_m1_c, [{0: 1}, {0: 2}, {}], 20, 5)) == 0
    # (4) On-parabola P_5 core (X=1, Y=1, Z=4+t -> B=0, B'=-t, v(A)=2, U=t+t=2t, v(U)=1 -> v(U^5)=5): val = 5!
    assert ser_val(eval_mp_series(F_m1_c, [{0: 1}, {0: 1}, {0: 4, 1: 1}], 20, 5)) == 5
    # (5) Deep pole ray (X=t^{-1}, Y=t^{-3}, Z=0 -> v(B)=-3, v(S)=-18, v(t^6 S^5) = 6 - 90 = -84, v(U)=-5 -> v(U^5)=-25): val = -84!
    assert ser_val(eval_mp_series(F_m1_c, [{-1: 1}, {-3: 1}, {}], 10, 5)) == -84
    ok = ok + 1

    return ok


# ==============================================================================
# SUITE 4 (§4): VERBATIM BLIND ARBITRARY-RANK ZERO-BASEPOINT KNOCKOUT OF
#               #552 BOSS-R29-B2 (p=7, IRREDUCIBLE m_Q=2 3-VAR SURFACE TUBE)
# ==============================================================================

def build_boss_r29_b2_concrete(m_val):
    # Exact expanded F_{R29-B2}(t, X, Y, Z) in F_7[t, X, Y, Z] with c = t^{m_val}:
    # S_0 = X^2 + Y^2 + t, Q_B2 = t*(1+X)*Z^3 + Z^2 - t^2*S_0^2, R_B2 = Z - t*S_0 + 4*t^2,
    # F = (1 + t*Y*Z)*Q_B2^2 + t^{2*m_val}*R_B2
    nv = 4
    t, X, Y, Z = [mp_var(i, nv) for i in range(nv)]
    one = mp_const(1, nv, 7)
    S0 = mp_add(mp_add(mp_pow(X, 2, nv, 7), mp_pow(Y, 2, nv, 7), 7), t, 7)
    Q = mp_sub(
        mp_add(mp_mul(mp_mul(t, mp_add(one, X, 7), 7), mp_pow(Z, 3, nv, 7), 7), mp_pow(Z, 2, nv, 7), 7),
        mp_mul(mp_pow(t, 2, nv, 7), mp_pow(S0, 2, nv, 7), 7),
        7
    )
    R = mp_add(mp_sub(Z, mp_mul(t, S0, 7), 7), mp_scale(mp_pow(t, 2, nv, 7), 4, 7), 7)
    U = mp_add(one, mp_mul(t, mp_mul(Y, Z, 7), 7), 7)
    F = mp_add(mp_mul(U, mp_pow(Q, 2, nv, 7), 7), mp_mul(mp_pow(t, 2 * m_val, nv, 7), R, 7), 7)
    return (F, U, Q, R, S0)


def blind_recover_boss_r29_b2(F_raw):
    # 100% blind zero-knowledge recovery strictly from raw expanded F_raw(t, X, Y, Z) in F_7[t, X, Y, Z]!
    nv = 4
    uF = mp_to_uvar(F_raw, 3)
    assert len(uF) == 8  # deg_Z == 7
    # Embed Z-free coefficients A_j back into 4 vars (with Z-exp = 0)
    As = [uvar_to_mp([uF[j]], 3) for j in range(8)]
    # Step 1: Solve 3 q_3^2 - 2 A_5 q_3 + A_6 = 0 via exact poly square root of D = A_5^2 - 3 A_6!
    D_sq = mp_sub(mp_pow(As[5], 2, nv, 7), mp_scale(As[6], 3, 7), 7)
    sr = mp_exact_sqrt_p(D_sq, nv, 7)
    inv3 = inv_mod_p(3, 7)
    q3_rec = None
    u1_rec = None
    for sgn in (1, 6):
        cand_q3 = mp_scale(mp_add(As[5], mp_scale(sr, sgn, 7), 7), inv3, 7)
        cand_u1 = mp_sub(As[5], mp_scale(cand_q3, 2, 7), 7)
        if mp_mul(cand_u1, mp_pow(cand_q3, 2, nv, 7), 7) == As[7]:
            q3_rec = cand_q3
            u1_rec = cand_u1
            break
    assert q3_rec is not None and u1_rec is not None
    U_rec = mp_add(mp_const(1, nv, 7), mp_mul(u1_rec, mp_var(3, nv), 7), 7)
    # Step 2: Recover q_0 = (1/2) * A_2 = 4 * A_2 (mod 7) and assemble Q_rec = q_3 Z^3 + Z^2 + q_0!
    q0_rec = mp_scale(As[2], 4, 7)
    Z4 = mp_var(3, nv)
    Q_rec = mp_add(mp_add(mp_mul(q3_rec, mp_pow(Z4, 3, nv, 7), 7), mp_pow(Z4, 2, nv, 7), 7), q0_rec, 7)
    # Step 3: Subtract U_rec * Q_rec^2 from F_raw -> t^{2*m_rec} * R_rec; read exact m_rec and R_rec!
    rem = mp_sub(F_raw, mp_mul(U_rec, mp_pow(Q_rec, 2, nv, 7), 7), 7)
    min_t = min(k[0] for k in rem)
    m_rec, r_m = divmod_nonneg(min_t, 2)
    assert r_m == 0 and m_rec >= 4
    R_rec = {(k[0] - min_t, k[1], k[2], k[3]): rem[k] for k in rem}
    assert F_raw == mp_add(mp_mul(U_rec, mp_pow(Q_rec, 2, nv, 7), 7), mp_mul(mp_pow(mp_var(0, nv), 2 * m_rec, nv, 7), R_rec, 7), 7)
    return (m_rec, U_rec, Q_rec, R_rec)


def ser_c4_switch_allB(z_s, prec, p):
    # Exact Laurent-series evaluation of C4(z) = (Hm, Hp, Bs) in F_p((t))
    zp = ser_pow(z_s, p, prec + 12, p)
    D = ser_add(zp, {1: 1}, prec + 12, p)
    invD = ser_inv(D, prec + 12, p)
    Hm = ser_mul(zp, invD, prec, p)
    Hp = ser_mul({1: 1}, invD, prec, p)
    Bs = [None]
    cur = {0: 1}
    for _ in range(1, p):
        cur = ser_mul(cur, z_s, prec + 12, p)
        Bs.append(ser_mul(cur, invD, prec, p))
    return (Hm, Hp, Bs)


def ser_c2_poly_inv(u_s, coeffs_asc, prec, p):
    # Exact Laurent-series evaluation of 1 / P(u) in F_p((t))
    acc = {}
    up = {0: 1}
    for c in coeffs_asc:
        c0 = mod_p(c, p)
        if c0 != 0:
            acc = ser_add(acc, {e: mod_p(up[e] * c0, p) for e in up}, prec + 12, p)
        up = ser_mul(up, u_s, prec + 12, p)
    return ser_inv(acc, prec, p)


def run_suite4():
    ok = 0

    # --- 4A: Verbatim BOSS-R29-B2 Locks B2-1 & B2-2 — D_Q(R) == Z (mod t) Failure & Dynamic 3-Var Phase Transition ---
    F4_c, _, Q4_c, R4_c, S0_c = build_boss_r29_b2_concrete(4)
    # Lock B2-1: Compute exact Bareiss resultant D_Q(R) = Res_W((Q(W) - Q(Z))/(W - Z), R(W)) in 5 vars (t, X, Y, Z, W)!
    _, X5, Y5, Z5, W5 = [mp_var(i, 5) for i in range(5)]
    Q5_Z = mp_embed(Q4_c, [0, 1, 2, 3], 5)
    Q5_W = mp_embed(Q4_c, [0, 1, 2, 4], 5)
    R5_W = mp_embed(R4_c, [0, 1, 2, 4], 5)
    Q_quo5 = mp_exact_div(mp_sub(Q5_W, Q5_Z, 7), mp_sub(W5, Z5, 7), 7)
    DQ_b2 = mp_resultant_var(Q_quo5, R5_W, 4, 5, 7)
    # Verify D_Q(R) == Z (mod t): vanishes on the ENTIRE 2D plane {Z = 0} mod t, killing R28 Thm S4(1a)!
    assert mp_eval_sub(DQ_b2, [{}, X5, Y5, Z5, W5], 5, 7) == Z5
    # Exact 3-var characteristic polynomial chi_{Q,R}(X, Y, L): M_chi == 1, U_chi == 1 (mod t)!
    c_b2, M_b2 = compute_3var_char_poly_decoupling(Q4_c, R4_c, 4, 7)
    assert M_b2 == mp_const(1, 4, 7) and len(c_b2) == 4
    assert all(k[0] >= 1 for k in c_b2[3]) and mp_eval_sub(c_b2[2], [{}, mp_var(1, 4), mp_var(2, 4), mp_var(3, 4)], 4, 7) == mp_const(1, 4, 7)
    # Lock B2-2: Live Hensel lifts mod t^{40} of BOTH conjugate sheets off-origin (1, 1) AND on-origin (0, 0)!
    dQ4_c = mp_diff(Q4_c, 3, 7)
    # Off-origin (1, 1): S_0(1, 1) = 2 + t -> alpha_+ = 2t + ..., R(alpha_+) = 4 t^2 + ... (EVEN); alpha_- = 5t + ..., R(alpha_-) = 3 t + ... (ODD)!
    ap_11 = ser_hensel_root(lambda zs: eval_mp_series(Q4_c, [{0: 1}, {0: 1}, zs], 64, 7), lambda zs: eval_mp_series(dQ4_c, [{0: 1}, {0: 1}, zs], 64, 7), {1: 2}, 58, 7)
    am_11 = ser_hensel_root(lambda zs: eval_mp_series(Q4_c, [{0: 1}, {0: 1}, zs], 64, 7), lambda zs: eval_mp_series(dQ4_c, [{0: 1}, {0: 1}, zs], 64, 7), {1: 5}, 58, 7)
    rp_11 = eval_mp_series(R4_c, [{0: 1}, {0: 1}, ap_11], 40, 7)
    rm_11 = eval_mp_series(R4_c, [{0: 1}, {0: 1}, am_11], 40, 7)
    assert ser_val(rp_11) == 2 and rp_11[2] == 4 and ser_val(rm_11) == 1 and rm_11[1] == 3
    # On-origin (0, 0): S_0(0, 0) = t -> alpha_+ = t^2 + ..., R(alpha_+) = 4 t^2 + ...; alpha_- = 6 t^2 + ..., R(alpha_-) = 2 t^2 + ...!
    ap_00 = ser_hensel_root(lambda zs: eval_mp_series(Q4_c, [{}, {}, zs], 64, 7), lambda zs: eval_mp_series(dQ4_c, [{}, {}, zs], 64, 7), {2: 1}, 58, 7)
    am_00 = ser_hensel_root(lambda zs: eval_mp_series(Q4_c, [{}, {}, zs], 64, 7), lambda zs: eval_mp_series(dQ4_c, [{}, {}, zs], 64, 7), {2: 6}, 58, 7)
    rp_00 = eval_mp_series(R4_c, [{}, {}, ap_00], 40, 7)
    rm_00 = eval_mp_series(R4_c, [{}, {}, am_00], 40, 7)
    assert ser_val(rp_00) == 2 and rp_00[2] == 4 and ser_val(rm_00) == 2 and rm_00[2] == 2
    # Confirm BOTH (0, 0) sheets AND off-origin alpha_+ attain exact floor 2*m + 2 = 10 at m = 4!
    assert ser_val(eval_mp_series(F4_c, [{}, {}, ap_00], 20, 7)) == 10
    assert ser_val(eval_mp_series(F4_c, [{}, {}, am_00], 20, 7)) == 10
    assert ser_val(eval_mp_series(F4_c, [{0: 1}, {0: 1}, ap_11], 20, 7)) == 10
    assert ser_val(eval_mp_series(F4_c, [{0: 1}, {0: 1}, am_11], 20, 7)) == 9
    assert S0_c != {}
    ok = ok + 1

    # --- 4B: Verbatim Locks B2-3 (Sharp m=3 Root!) & B2-4 (Unbounded Root mod t^{80} for m=4, 5!) ---
    # Sharp m = 3: exact bounded Hensel root (0, 0, 2 t^2 + ...) mod t^{60} via rescaled g(W) = F_3(0, 0, t^2 W) / t^8!
    F3_c, _, _, _, _ = build_boss_r29_b2_concrete(3)
    dF3_c = mp_diff(F3_c, 3, 7)
    def g_m3(ws):
        fv = eval_mp_series(F3_c, [{}, {}, ser_mul({2: 1}, ws, 72, 7)], 72, 7)
        return {e - 8: fv[e] for e in fv if e >= 8}
    def dg_m3(ws):
        dfv = eval_mp_series(dF3_c, [{}, {}, ser_mul({2: 1}, ws, 72, 7)], 72, 7)
        return {e - 6: dfv[e] for e in dfv if e >= 6}
    w_m3 = ser_hensel_root(g_m3, dg_m3, {0: 2}, 60, 7)
    z_m3 = ser_mul({2: 1}, w_m3, 64, 7)
    assert ser_val(z_m3) == 2 and z_m3[2] == 2 and ser_val(eval_mp_series(F3_c, [{}, {}, z_m3], 68, 7)) >= 66
    # Lock B2-4: Live unbounded Hensel root (1, 1, -t^{-1} + t^{2m+2} + ...) mod t^{80} for m in {4, 5}!
    for m_u in (4, 5):
        Fu, _, _, _, _ = build_boss_r29_b2_concrete(m_u)
        dFu = mp_diff(Fu, 3, 7)
        wp_u = 104
        def f_ub(ws):
            zs = ser_add({-1: 6}, ws, wp_u, 7)
            return ser_norm(eval_mp_series(Fu, [{0: 1}, {0: 1}, zs], wp_u, 7), 90, 7)
        def df_ub(ws):
            zs = ser_add({-1: 6}, ws, wp_u, 7)
            return ser_norm(eval_mp_series(dFu, [{0: 1}, {0: 1}, zs], wp_u, 7), 90, 7)
        w_ub = ser_hensel_root(f_ub, df_ub, {}, 80, 7)
        z_ub = ser_add({-1: 6}, w_ub, wp_u, 7)
        assert ser_val(z_ub) == -1 and ser_val(w_ub) == 2 * m_u + 2 and ser_val(eval_mp_series(Fu, [{0: 1}, {0: 1}, z_ub], wp_u, 7)) >= 80
    ok = ok + 1

    # --- 4C: 100% Zero-Knowledge Blind Recovery from Raw Expanded deg_Z = 7 F_{R29-B2} across m in {4, 5, 6}! ---
    for m_bl in (4, 5, 6):
        F_tr, U_tr, Q_tr, R_tr, _ = build_boss_r29_b2_concrete(m_bl)
        m_r, U_r, Q_r, R_r = blind_recover_boss_r29_b2(F_tr)
        assert m_r == m_bl and U_r == U_tr and Q_r == Q_tr and R_r == R_tr
    ok = ok + 1

    # --- 4D-1: Exact Formal-Rank-2 Zero-Frobenius Zero-Basepoint 3-Zone / 7-Leaf Certificate of BOSS-R29-B2! ---
    # Verified via exact 4-part pullback: (R1) 5-var Base PoU & Regularized S_inv, (R2) 5-var chi_{Q,R} relations,
    # (R3) Universal Atomic 7-Leaf Master rf_eq (5 active + 2 empty, incl. literal single assembled eq!), (R4) ALL 10 pullback denominators != 0!
    # (R1) & (R2) in 5 formal variables (t, c_sh, X, Y, Z) with c = t^4 * c_sh (arbitrary Rank-2 c in t^4 O_{K*}!):
    nv5 = 5
    t5r, csh5, X5r, Y5r, Z5r = [rf_from_poly(mp_var(i, nv5), nv5, 7) for i in range(nv5)]
    one5r = rf_const(1, nv5, 7)
    t2_5, t3_5, t4_5 = rf_pow(t5r, 2, nv5, 7), rf_pow(t5r, 3, nv5, 7), rf_pow(t5r, 4, nv5, 7)
    c5r = rf_mul(t4_5, csh5, nv5, 7)
    S0_5 = rf_add(rf_add(rf_pow(X5r, 2, nv5, 7), rf_pow(Y5r, 2, nv5, 7), nv5, 7), t5r, nv5, 7)
    Q_5 = rf_sub(
        rf_add(rf_mul(rf_mul(t5r, rf_add(one5r, X5r, nv5, 7), nv5, 7), rf_pow(Z5r, 3, nv5, 7), nv5, 7), rf_pow(Z5r, 2, nv5, 7), nv5, 7),
        rf_mul(t2_5, rf_pow(S0_5, 2, nv5, 7), nv5, 7),
        nv5, 7
    )
    R_5 = rf_add(rf_sub(Z5r, rf_mul(t5r, S0_5, nv5, 7), nv5, 7), rf_mul(rf_const(4, nv5, 7), t2_5, nv5, 7), nv5, 7)
    sh_5 = rf_sub(rf_mul(t5r, S0_5, nv5, 7), rf_mul(rf_const(4, nv5, 7), t2_5, nv5, 7), nv5, 7)
    tx1_5 = rf_mul(t5r, rf_add(one5r, X5r, nv5, 7), nv5, 7)
    Uchi_5 = rf_add(one5r, rf_mul(tx1_5, rf_add(R_5, rf_mul(rf_const(3, nv5, 7), sh_5, nv5, 7), nv5, 7), nv5, 7), nv5, 7)
    c1_5 = rf_add(rf_mul(rf_const(2, nv5, 7), sh_5, nv5, 7), rf_mul(rf_const(3, nv5, 7), rf_mul(tx1_5, rf_pow(sh_5, 2, nv5, 7), nv5, 7), nv5, 7), nv5, 7)
    c0_5 = rf_add(rf_sub(rf_pow(sh_5, 2, nv5, 7), rf_mul(t2_5, rf_pow(S0_5, 2, nv5, 7), nv5, 7), nv5, 7), rf_mul(tx1_5, rf_pow(sh_5, 3, nv5, 7), nv5, 7), nv5, 7)
    assert rf_eq(rf_add(rf_add(rf_mul(Uchi_5, rf_pow(R_5, 2, nv5, 7), nv5, 7), rf_mul(c1_5, R_5, nv5, 7), nv5, 7), c0_5, nv5, 7), Q_5, 7)
    # (R1) 2D Base Switches S_X = C4(X), S_Y = C4(Y), Zero-Frobenius PoU Z1 + Z2 + Z3 = 1, & Regularized S_inv!
    HmX5, HpX5, BX5 = make_c4_switch_allB_rf(X5r, nv5, 7)
    HmY5, HpY5, BY5 = make_c4_switch_allB_rf(Y5r, nv5, 7)
    DX5_mp = mp_add(mp_pow(X5r[0], 7, nv5, 7), t5r[0], 7)
    DY5_mp = mp_add(mp_pow(Y5r[0], 7, nv5, 7), t5r[0], 7)
    u1_5 = rf_div(rf_mul(Y5r, rf_pow(X5r, 6, nv5, 7), nv5, 7), rf_from_poly(DX5_mp, nv5, 7), nv5, 7)
    u2_5 = rf_div(rf_mul(X5r, rf_pow(Y5r, 6, nv5, 7), nv5, 7), rf_from_poly(DY5_mp, nv5, 7), nv5, 7)
    E1_5 = make_c2_poly_inv_rf(u1_5, [1, 0, 1], nv5, 7)
    E2_5 = make_c2_poly_inv_rf(u2_5, [1, 0, 1], nv5, 7)
    K1_5, K2_5 = E1_5[1], E2_5[1]
    HmX_sq_E1 = rf_simp(mp_pow(X5r[0], 14, nv5, 7), K1_5, nv5, 7)
    HmY_sq_E2 = rf_simp(mp_pow(Y5r[0], 14, nv5, 7), K2_5, nv5, 7)
    assert rf_eq(HmX_sq_E1, rf_mul(rf_pow(HmX5, 2, nv5, 7), E1_5, nv5, 7), 7)
    assert rf_eq(HmY_sq_E2, rf_mul(rf_pow(HmY5, 2, nv5, 7), E2_5, nv5, 7), 7)
    GX5, GY5 = rf_add(one5r, HpX5, nv5, 7), rf_add(one5r, HpY5, nv5, 7)
    Z1_5 = rf_mul(HmX5, GX5, nv5, 7)
    Z2_5 = rf_mul(rf_pow(HpX5, 2, nv5, 7), rf_mul(HmY5, GY5, nv5, 7), nv5, 7)
    Z3_5 = rf_mul(rf_pow(HpX5, 2, nv5, 7), rf_pow(HpY5, 2, nv5, 7), nv5, 7)
    assert rf_eq(rf_add(rf_add(Z1_5, Z2_5, nv5, 7), Z3_5, nv5, 7), one5r, 7)
    Sinv1 = rf_mul(GX5, rf_mul(BX5[5], HmX_sq_E1, nv5, 7), nv5, 7)
    Sinv2 = rf_mul(rf_mul(rf_pow(HpX5, 2, nv5, 7), GY5, nv5, 7), rf_mul(BY5[5], HmY_sq_E2, nv5, 7), nv5, 7)
    eS1 = rf_sub(rf_mul(t5r, Sinv1, nv5, 7), rf_mul(rf_mul(t5r, GX5, nv5, 7), rf_mul(rf_add(one5r, HmX5, nv5, 7), rf_mul(rf_mul(BX5[6], BX5[1], nv5, 7), E1_5, nv5, 7), nv5, 7), nv5, 7), nv5, 7)
    eS2 = rf_sub(rf_mul(t5r, Sinv2, nv5, 7), rf_mul(rf_mul(t5r, rf_mul(rf_pow(HpX5, 2, nv5, 7), GY5, nv5, 7), nv5, 7), rf_mul(rf_add(one5r, HmY5, nv5, 7), rf_mul(rf_mul(BY5[6], BY5[1], nv5, 7), E2_5, nv5, 7), nv5, 7), nv5, 7), nv5, 7)
    assert rf_eq(rf_mul(Sinv1, S0_5, nv5, 7), rf_add(Z1_5, eS1, nv5, 7), 7)
    assert rf_eq(rf_mul(Sinv2, S0_5, nv5, 7), rf_add(Z2_5, eS2, nv5, 7), 7)
    dS_Z3 = rf_mul(t2_5, rf_add(rf_mul(rf_pow(BX5[1], 2, nv5, 7), rf_pow(HpY5, 2, nv5, 7), nv5, 7), rf_mul(rf_pow(HpX5, 2, nv5, 7), rf_pow(BY5[1], 2, nv5, 7), nv5, 7), nv5, 7), nv5, 7)
    assert rf_eq(rf_mul(Z3_5, rf_sub(S0_5, t5r, nv5, 7), nv5, 7), dS_Z3, 7)
    # Verify exact integrality of c1_rem, c0_rem (off-origin) and Z3_B1 - Z3, Z3_V0 - Z3 in t R_gamma (on-origin)!
    c1_rem_p = rf_div(rf_sub(c1_5, rf_mul(rf_const(2, nv5, 7), rf_mul(t5r, S0_5, nv5, 7), nv5, 7), nv5, 7), t2_5, nv5, 7)
    c0_rem_p = rf_div(rf_sub(c0_5, rf_mul(rf_const(6, nv5, 7), rf_mul(t3_5, S0_5, nv5, 7), nv5, 7), nv5, 7), t4_5, nv5, 7)
    assert c1_rem_p[1] == mp_const(1, nv5, 7) and c0_rem_p[1] == mp_const(1, nv5, 7)
    Z3_B1_p = rf_add(Z3_5, rf_add(rf_mul(rf_const(2, nv5, 7), rf_div(dS_Z3, t5r, nv5, 7), nv5, 7), rf_mul(rf_mul(t5r, Z3_5, nv5, 7), rf_mul(rf_const(3, nv5, 7), rf_mul(rf_add(one5r, X5r, nv5, 7), rf_pow(rf_sub(S0_5, rf_mul(rf_const(4, nv5, 7), t5r, nv5, 7), nv5, 7), 2, nv5, 7), nv5, 7), nv5, 7), nv5, 7), nv5, 7), nv5, 7)
    Z3_V0_p = rf_add(Z3_5, rf_add(rf_mul(rf_const(6, nv5, 7), rf_div(dS_Z3, t5r, nv5, 7), nv5, 7), rf_mul(rf_add(rf_mul(rf_const(4, nv5, 7), rf_mul(t5r, Z3_5, nv5, 7), nv5, 7), dS_Z3, nv5, 7), rf_mul(rf_add(one5r, X5r, nv5, 7), rf_pow(rf_sub(S0_5, rf_mul(rf_const(4, nv5, 7), t5r, nv5, 7), nv5, 7), 2, nv5, 7), nv5, 7), nv5, 7), nv5, 7), nv5, 7)
    assert rf_eq(rf_mul(t2_5, Z3_B1_p, nv5, 7), rf_mul(Z3_5, c1_5, nv5, 7), 7)
    assert rf_eq(rf_mul(t4_5, Z3_V0_p, nv5, 7), rf_mul(Z3_5, c0_5, nv5, 7), 7)
    # (R4) Verify ALL 10 pullback denominators strictly nonzero at (0,0,0), at R_5 = 0 (1, 1, t*S0 - 4*t^2), AND at Q_5 = 0!
    sub_000 = [t5r[0], csh5[0], {}, {}, {}]
    sub_R0 = [t5r[0], csh5[0], mp_const(1, nv5, 7), mp_const(1, nv5, 7), mp_sub(mp_mul(t5r[0], mp_add(mp_const(2, nv5, 7), t5r[0], 7), 7), mp_scale(t2_5[0], 4, 7), 7)]
    assert mp_eval_sub(R_5[0], sub_R0, nv5, 7) == {}
    DQ_p = mp_add(mp_pow(mp_mul(t5r[0], Q_5[0], 7), 7, nv5, 7), mp_mul(t5r[0], mp_pow(c5r[0], 7, nv5, 7), 7), 7)
    DQ2_p = mp_add(mp_pow(Q_5[0], 7, nv5, 7), mp_mul(t5r[0], mp_pow(c5r[0], 7, nv5, 7), 7), 7)
    D0_p = mp_add(mp_pow(R_5[0], 7, nv5, 7), t5r[0], 7)
    D1_p = mp_add(mp_pow(R_5[0], 7, nv5, 7), mp_pow(t5r[0], 8, nv5, 7), 7)
    ct_p = mp_mul(c5r[0], t5r[0], 7)
    Kdeep_p = mp_add(mp_pow(Q_5[0], 2, nv5, 7), mp_scale(mp_pow(ct_p, 2, nv5, 7), 4, 7), 7)
    KP_p = mp_add(mp_sub(mp_pow(Q_5[0], 4, nv5, 7), mp_mul(mp_pow(Q_5[0], 2, nv5, 7), mp_pow(ct_p, 2, nv5, 7), 7), 7), mp_pow(ct_p, 4, nv5, 7), 7)
    for sub_pt in (sub_000, sub_R0):
        for den_mp in [DX5_mp, DY5_mp, K1_5, K2_5, DQ_p, DQ2_p, D0_p, D1_p, Kdeep_p, KP_p]:
            assert mp_eval_sub(den_mp, sub_pt, nv5, 7) != {}
    # (R3) Universal Atomic 7-Leaf Fiber Master Identity (10 vars: t, csh, Q, R, U, Uchi, S0, Z3, Sinv, c1r)
    # where Z12 = 1 - Z3, eS = Sinv*S0 - Z12, c1 = 2*t*S0 + t^2*c1r, and c0 = Q - Uchi*R^2 - c1*R (chi(R) == Q)!
    nv10 = 10
    ta, csha, Qa, Ra, Ua, Uchia, S0a, Z3a, Sinva, c1ra = [rf_from_poly(mp_var(i, nv10), nv10, 7) for i in range(nv10)]
    onea = rf_const(1, nv10, 7)
    t2a, t3a, t4a = rf_pow(ta, 2, nv10, 7), rf_pow(ta, 3, nv10, 7), rf_pow(ta, 4, nv10, 7)
    ca = rf_mul(t4a, csha, nv10, 7)
    c2a = rf_pow(ca, 2, nv10, 7)
    c2t2a = rf_mul(c2a, t2a, nv10, 7)
    Fa = rf_add(rf_mul(Ua, rf_pow(Qa, 2, nv10, 7), nv10, 7), rf_mul(c2a, Ra, nv10, 7), nv10, 7)
    Z12a = rf_sub(onea, Z3a, nv10, 7)
    eSa = rf_sub(rf_mul(Sinva, S0a, nv10, 7), Z12a, nv10, 7)
    c1a = rf_add(rf_mul(rf_const(2, nv10, 7), rf_mul(ta, S0a, nv10, 7), nv10, 7), rf_mul(t2a, c1ra, nv10, 7), nv10, 7)
    c0a = rf_sub(rf_sub(Qa, rf_mul(Uchia, rf_pow(Ra, 2, nv10, 7), nv10, 7), nv10, 7), rf_mul(c1a, Ra, nv10, 7), nv10, 7)
    c0ra = rf_div(rf_sub(c0a, rf_mul(rf_const(6, nv10, 7), rf_mul(t3a, S0a, nv10, 7), nv10, 7), nv10, 7), t4a, nv10, 7)
    Z3_B1a = rf_div(rf_mul(Z3a, c1a, nv10, 7), t2a, nv10, 7)
    Z3_V0a = rf_div(rf_mul(Z3a, c0a, nv10, 7), t4a, nv10, 7)
    HmQa, HpQa, BQa = make_c4_switch_allB_rf(rf_div(rf_mul(ta, Qa, nv10, 7), ca, nv10, 7), nv10, 7)
    HmQ2a, HpQ2a, BQ2a = make_c4_switch_allB_rf(rf_div(Qa, ca, nv10, 7), nv10, 7)
    Hm0a, Hp0a, B0a = make_c4_switch_allB_rf(Ra, nv10, 7)
    Hm1a, Hp1a, B1a = make_c4_switch_allB_rf(rf_div(Ra, ta, nv10, 7), nv10, 7)
    Wa = rf_div(Qa, rf_mul(ca, ta, nv10, 7), nv10, 7)
    Edeepa = make_c2_poly_inv_rf(Wa, [4, 0, 1], nv10, 7)
    EPa = make_c2_poly_inv_rf(Wa, [1, 0, 6, 0, 1], nv10, 7)
    # Exact cancelled everywhere-integral C2 primitives W^k * E (ZERO bare W, ZERO c/t in denominator!):
    cta_mp = mp_mul(ca[0], ta[0], 7)
    scd_mp = mp_exact_div(Edeepa[0], mp_pow(cta_mp, 2, nv10, 7), 7)
    scp_mp = mp_exact_div(EPa[0], mp_pow(cta_mp, 4, nv10, 7), 7)
    W2_Edeepa = rf_simp(mp_mul(scd_mp, mp_pow(Qa[0], 2, nv10, 7), 7), Edeepa[1], nv10, 7)
    W1_EPa = rf_simp(mp_mul(scp_mp, mp_mul(Qa[0], mp_pow(cta_mp, 3, nv10, 7), 7), 7), EPa[1], nv10, 7)
    W2_EPa = rf_simp(mp_mul(scp_mp, mp_mul(mp_pow(Qa[0], 2, nv10, 7), mp_pow(cta_mp, 2, nv10, 7), 7), 7), EPa[1], nv10, 7)
    W4_EPa = rf_simp(mp_mul(scp_mp, mp_pow(Qa[0], 4, nv10, 7), 7), EPa[1], nv10, 7)
    assert rf_eq(W2_Edeepa, rf_mul(rf_pow(Wa, 2, nv10, 7), Edeepa, nv10, 7), 7)
    assert rf_eq(W1_EPa, rf_mul(Wa, EPa, nv10, 7), 7) and rf_eq(W2_EPa, rf_mul(rf_pow(Wa, 2, nv10, 7), EPa, nv10, 7), 7) and rf_eq(W4_EPa, rf_mul(rf_pow(Wa, 4, nv10, 7), EPa, nv10, 7), 7)
    GQa, GQ2a, G0a, G1a = rf_add(onea, HpQa, nv10, 7), rf_add(onea, HpQ2a, nv10, 7), rf_add(onea, Hp0a, nv10, 7), rf_add(onea, Hp1a, nv10, 7)
    WA1a = rf_mul(HmQa, GQa, nv10, 7)
    WA2a = rf_mul(rf_pow(HpQa, 2, nv10, 7), rf_mul(Hm0a, G0a, nv10, 7), nv10, 7)
    Hpq0a = rf_mul(rf_pow(HpQa, 2, nv10, 7), rf_pow(Hp0a, 2, nv10, 7), nv10, 7)
    WA3a = rf_mul(Hpq0a, rf_mul(rf_mul(Hm1a, G1a, nv10, 7), rf_mul(HmQ2a, GQ2a, nv10, 7), nv10, 7), nv10, 7)
    WA4a = rf_mul(Hpq0a, rf_mul(rf_mul(Hm1a, G1a, nv10, 7), rf_pow(HpQ2a, 2, nv10, 7), nv10, 7), nv10, 7)
    WA5a = rf_mul(Hpq0a, rf_pow(Hp1a, 2, nv10, 7), nv10, 7)
    WB2a = rf_mul(rf_pow(HpQa, 2, nv10, 7), rf_mul(Hm1a, G1a, nv10, 7), nv10, 7)
    WB3a = rf_mul(rf_pow(HpQa, 2, nv10, 7), rf_pow(Hp1a, 2, nv10, 7), nv10, 7)
    # Exact 7-leaf PoU (5 active + 2 empty): WA1 + Z12*(WA2 + WA3 + WA4 + WA5) + Z3*(WB2 + WB3) == 1!
    assert rf_eq(rf_add(WA1a, rf_add(rf_mul(Z12a, rf_add(rf_add(WA2a, WA3a, nv10, 7), rf_add(WA4a, WA5a, nv10, 7), nv10, 7), nv10, 7), rf_mul(Z3a, rf_add(WB2a, WB3a, nv10, 7), nv10, 7), nv10, 7), nv10, 7), onea, 7)
    # Verify ALL 7 leaf equations + exact empty-leaf algebraic identities + literal single assembled 7-leaf rf_eq!
    NA1a = rf_div(rf_mul(rf_mul(t4a, GQa, nv10, 7), BQa[5], nv10, 7), Ua, nv10, 7)
    eA1a = rf_div(rf_mul(rf_mul(t2a, GQa, nv10, 7), rf_mul(BQa[5], Ra, nv10, 7), nv10, 7), Ua, nv10, 7)
    assert rf_eq(rf_mul(NA1a, Fa, nv10, 7), rf_mul(c2t2a, rf_add(WA1a, eA1a, nv10, 7), nv10, 7), 7)
    WA2a_alg = rf_div(rf_mul(G0a, rf_sub(rf_mul(ca, rf_mul(rf_mul(HpQa, BQa[1], nv10, 7), B0a[5], nv10, 7), nv10, 7), rf_mul(rf_pow(HpQa, 2, nv10, 7), rf_add(rf_mul(B0a[6], c1a, nv10, 7), rf_mul(B0a[5], c0a, nv10, 7), nv10, 7), nv10, 7), nv10, 7), nv10, 7), Uchia, nv10, 7)
    assert rf_eq(WA2a, WA2a_alg, 7)
    NA3a = rf_div(rf_mul(rf_mul(t2a, Hpq0a, nv10, 7), rf_mul(rf_mul(Hm1a, G1a, nv10, 7), rf_mul(GQ2a, BQ2a[5], nv10, 7), nv10, 7), nv10, 7), Ua, nv10, 7)
    eA3a = rf_div(rf_mul(rf_mul(ta, rf_mul(rf_pow(HpQa, 2, nv10, 7), rf_mul(Hp0a, B0a[1], nv10, 7), nv10, 7), nv10, 7), rf_mul(rf_mul(Hm1a, G1a, nv10, 7), rf_mul(GQ2a, BQ2a[5], nv10, 7), nv10, 7), nv10, 7), Ua, nv10, 7)
    assert rf_eq(rf_mul(NA3a, Fa, nv10, 7), rf_mul(c2t2a, rf_add(WA3a, eA3a, nv10, 7), nv10, 7), 7)
    NA4a = rf_mul(rf_mul(ta, Hpq0a, nv10, 7), rf_mul(rf_mul(G1a, B1a[6], nv10, 7), rf_pow(HpQ2a, 2, nv10, 7), nv10, 7), nv10, 7)
    eA4a = rf_mul(rf_mul(ta, Hpq0a, nv10, 7), rf_mul(rf_mul(G1a, B1a[6], nv10, 7), rf_mul(rf_pow(BQ2a[1], 2, nv10, 7), Ua, nv10, 7), nv10, 7), nv10, 7)
    assert rf_eq(rf_mul(NA4a, Fa, nv10, 7), rf_mul(c2t2a, rf_add(WA4a, eA4a, nv10, 7), nv10, 7), 7)
    cd_A5 = mp_mul(mp_mul(mp_pow(HmQa[1], 2, nv10, 7), mp_pow(Hm0a[1], 2, nv10, 7), 7), mp_mul(mp_pow(Hm1a[1], 2, nv10, 7), t4a[0], 7), 7)
    rhs_A5a = rf_sum_over_den([
        (1, rf_mul(rf_mul(rf_const(4, nv10, 7), Sinva, nv10, 7), rf_mul(rf_mul(ta, csha, nv10, 7), rf_mul(rf_mul(HpQa, BQa[1], nv10, 7), rf_mul(rf_pow(Hp0a, 2, nv10, 7), rf_pow(Hp1a, 2, nv10, 7), nv10, 7), nv10, 7), nv10, 7), nv10, 7)),
        (-1, rf_mul(rf_mul(rf_const(4, nv10, 7), Sinva, nv10, 7), rf_mul(Hpq0a, rf_mul(ta, rf_mul(Uchia, rf_pow(B1a[1], 2, nv10, 7), nv10, 7), nv10, 7), nv10, 7), nv10, 7)),
        (-1, rf_mul(rf_mul(rf_const(4, nv10, 7), Sinva, nv10, 7), rf_mul(Hpq0a, rf_mul(ta, rf_mul(c1ra, rf_mul(Hp1a, B1a[1], nv10, 7), nv10, 7), nv10, 7), nv10, 7), nv10, 7)),
        (-1, rf_mul(rf_mul(rf_const(4, nv10, 7), Sinva, nv10, 7), rf_mul(Hpq0a, rf_mul(ta, rf_mul(rf_pow(Hp1a, 2, nv10, 7), c0ra, nv10, 7), nv10, 7), nv10, 7), nv10, 7)),
        (-1, rf_mul(rf_mul(eSa, Hpq0a, nv10, 7), rf_mul(Hp1a, B1a[1], nv10, 7), nv10, 7)),
        (1, rf_mul(rf_mul(eSa, Hpq0a, nv10, 7), rf_mul(rf_const(4, nv10, 7), rf_pow(Hp1a, 2, nv10, 7), nv10, 7), nv10, 7)),
    ], cd_A5, nv10, 7)
    assert rf_eq(rf_mul(rf_mul(Z12a, WA5a, nv10, 7), rf_sub(rf_div(Ra, t2a, nv10, 7), rf_const(4, nv10, 7), nv10, 7), nv10, 7), rhs_A5a, 7)
    NA5a = rf_mul(rf_mul(Z12a, WA5a, nv10, 7), Edeepa, nv10, 7)
    eA5a = rf_sum_over_den([
        (1, rf_mul(rf_mul(Z12a, WA5a, nv10, 7), rf_mul(rf_sub(Ua, onea, nv10, 7), W2_Edeepa, nv10, 7), nv10, 7)),
        (1, rf_mul(Edeepa, rhs_A5a, nv10, 7)),
    ], mp_mul(cd_A5, Edeepa[1], 7), nv10, 7)
    assert rf_eq(rf_mul(NA5a, Fa, nv10, 7), rf_mul(c2t2a, rf_add(rf_mul(Z12a, WA5a, nv10, 7), eA5a, nv10, 7), nv10, 7), 7)
    cd_B2 = mp_mul(mp_mul(mp_pow(HmQa[1], 2, nv10, 7), mp_pow(Hm1a[1], 2, nv10, 7), 7), mp_mul(Uchia[0], t4a[0], 7), 7)
    WB2a_alg = rf_sum_over_den([
        (1, rf_div(rf_mul(G1a, rf_mul(rf_mul(Z3a, rf_mul(t2a, csha, nv10, 7), nv10, 7), rf_mul(rf_mul(HpQa, BQa[1], nv10, 7), B1a[5], nv10, 7), nv10, 7), nv10, 7), Uchia, nv10, 7)),
        (-1, rf_div(rf_mul(G1a, rf_mul(rf_pow(HpQa, 2, nv10, 7), rf_mul(ta, rf_mul(B1a[6], Z3_B1a, nv10, 7), nv10, 7), nv10, 7), nv10, 7), Uchia, nv10, 7)),
        (-1, rf_div(rf_mul(G1a, rf_mul(rf_pow(HpQa, 2, nv10, 7), rf_mul(t2a, rf_mul(B1a[5], Z3_V0a, nv10, 7), nv10, 7), nv10, 7), nv10, 7), Uchia, nv10, 7)),
    ], cd_B2, nv10, 7)
    assert rf_eq(rf_mul(Z3a, WB2a, nv10, 7), WB2a_alg, 7)
    cd_B3 = mp_mul(mp_mul(mp_pow(HmQa[1], 2, nv10, 7), mp_pow(Hm1a[1], 2, nv10, 7), 7), mp_mul(EPa[1], t4a[0], 7), 7)
    NB3a = rf_sum_over_den([
        (-1, rf_mul(rf_mul(rf_pow(HpQa, 2, nv10, 7), rf_mul(Z3a, Uchia, nv10, 7), nv10, 7), rf_mul(rf_mul(Hp1a, B1a[1], nv10, 7), EPa, nv10, 7), nv10, 7)),
        (1, rf_mul(rf_mul(rf_pow(HpQa, 2, nv10, 7), rf_mul(Z3a, Uchia, nv10, 7), nv10, 7), rf_mul(rf_pow(Hp1a, 2, nv10, 7), rf_mul(Ua, W2_EPa, nv10, 7), nv10, 7), nv10, 7)),
        (-1, rf_mul(rf_mul(rf_pow(HpQa, 2, nv10, 7), rf_pow(Hp1a, 2, nv10, 7), nv10, 7), rf_mul(Z3_B1a, EPa, nv10, 7), nv10, 7)),
    ], cd_B3, nv10, 7)
    eB3a = rf_sum_over_den([
        (1, rf_mul(WB3a, rf_mul(rf_sub(rf_mul(Uchia, rf_pow(Ua, 2, nv10, 7), nv10, 7), onea, nv10, 7), rf_mul(Z3a, W4_EPa, nv10, 7), nv10, 7), nv10, 7)),
        (-1, rf_mul(WB3a, rf_mul(rf_sub(rf_mul(Z3_B1a, Ua, nv10, 7), Z3a, nv10, 7), W2_EPa, nv10, 7), nv10, 7)),
        (1, rf_mul(WB3a, rf_mul(rf_sub(Z3_V0a, Z3a, nv10, 7), EPa, nv10, 7), nv10, 7)),
        (-1, rf_mul(rf_mul(ta, csha, nv10, 7), rf_mul(rf_mul(Z3a, WB3a, nv10, 7), W1_EPa, nv10, 7), nv10, 7)),
    ], cd_B3, nv10, 7)
    assert rf_eq(rf_mul(NB3a, Fa, nv10, 7), rf_mul(c2t2a, rf_add(rf_mul(Z3a, WB3a, nv10, 7), eB3a, nv10, 7), nv10, 7), 7)
    # Verify LITERAL SINGLE ASSEMBLED 7-LEAF EQUATION c^2 t^2 / F == N_tot / (1 + e_tot) in 10 atomic vars via rf_sum_over_den!
    cd_b2 = mp_mul(
        mp_mul(mp_mul(mp_pow(HmQa[1], 2, nv10, 7), mp_pow(HmQ2a[1], 2, nv10, 7), 7), mp_mul(mp_pow(Hm0a[1], 2, nv10, 7), mp_pow(Hm1a[1], 2, nv10, 7), 7), 7),
        mp_mul(mp_mul(Edeepa[1], EPa[1], 7), mp_mul(mp_mul(Ua[0], Uchia[0], 7), t4a[0], 7), 7),
        7
    )
    N_b2_all = rf_sum_over_den([(1, NA1a), (1, rf_mul(Z12a, NA3a, nv10, 7)), (1, rf_mul(Z12a, NA4a, nv10, 7)), (1, NA5a), (1, NB3a)], cd_b2, nv10, 7)
    Den_b2_all = rf_sum_over_den([(1, onea), (1, eA1a), (-1, rf_mul(Z12a, WA2a_alg, nv10, 7)), (1, rf_mul(Z12a, eA3a, nv10, 7)), (1, rf_mul(Z12a, eA4a, nv10, 7)), (1, eA5a), (-1, WB2a_alg), (1, eB3a)], cd_b2, nv10, 7)
    assert rf_eq(rf_mul(N_b2_all, Fa, nv10, 7), rf_mul(c2t2a, Den_b2_all, nv10, 7), 7)
    ok = ok + 1

    # --- 4D-2: Live Concrete Laurent Cross-Evaluation of the Full Pulled-Back 7-Leaf Certificate (m = 4, 5)! ---
    # Evaluates ALL 6 C4 switches + 4 C2 primitives + ALL 7 leaves directly in F_7((t)) across 9 critical/boundary points!
    pts_b2 = [
        ({}, {}, ap_00),
        ({}, {}, am_00),
        ({0: 1}, {0: 1}, ap_11),
        ({0: 1}, {0: 1}, am_11),
        ({0: 1}, {0: 2}, {0: 1}),
        ({}, {}, {}),
        ({}, {}, {2: 2}),
        ({}, {}, {2: 4}),
        ({0: 1}, {}, {1: 1, 2: 1, 3: 1}),
    ]
    pr = 52
    for m_ev in (4, 5):
        F_ev, U_ev, Q_ev, R_ev, S0_ev = build_boss_r29_b2_concrete(m_ev)
        c_s = {m_ev: 1}
        csh_s = {m_ev - 4: 1}
        c2t2_s = {2 * m_ev + 2: 1}
        for xs, ys, zs in pts_b2:
            # Evaluate base & fiber polynomials in F_7((t))
            S0s = eval_mp_series(S0_ev, [xs, ys, zs], pr + 12, 7)
            Qs = eval_mp_series(Q_ev, [xs, ys, zs], pr + 12, 7)
            Rs = eval_mp_series(R_ev, [xs, ys, zs], pr + 12, 7)
            Us = eval_mp_series(U_ev, [xs, ys, zs], pr + 12, 7)
            Fs = eval_mp_series(F_ev, [xs, ys, zs], pr + 12, 7)
            sh_s = ser_sub(ser_mul({1: 1}, S0s, pr + 12, 7), {2: 4}, pr + 12, 7)
            tx1_s = ser_mul({1: 1}, ser_add({0: 1}, xs, pr + 12, 7), pr + 12, 7)
            Uchis = ser_add({0: 1}, ser_mul(tx1_s, ser_add(Rs, ser_mul({0: 3}, sh_s, pr + 12, 7), pr + 12, 7), pr + 12, 7), pr + 12, 7)
            c1s = ser_add(ser_mul({0: 2}, sh_s, pr + 12, 7), ser_mul({0: 3}, ser_mul(tx1_s, ser_pow(sh_s, 2, pr + 12, 7), pr + 12, 7), pr + 12, 7), pr + 12, 7)
            c0s = ser_add(ser_sub(ser_pow(sh_s, 2, pr + 12, 7), ser_mul({2: 1}, ser_pow(S0s, 2, pr + 12, 7), pr + 12, 7), pr + 12, 7), ser_mul(tx1_s, ser_pow(sh_s, 3, pr + 12, 7), pr + 12, 7), pr + 12, 7)
            # Base switches & regularized S_inv
            HmXs, HpXs, BXs = ser_c4_switch_allB(xs, pr, 7)
            HmYs, HpYs, BYs = ser_c4_switch_allB(ys, pr, 7)
            u1s = ser_mul(ys, BXs[6], pr, 7)
            u2s = ser_mul(xs, BYs[6], pr, 7)
            E1s = ser_c2_poly_inv(u1s, [1, 0, 1], pr, 7)
            E2s = ser_c2_poly_inv(u2s, [1, 0, 1], pr, 7)
            GXs, GYs = ser_add({0: 1}, HpXs, pr, 7), ser_add({0: 1}, HpYs, pr, 7)
            Z1s = ser_mul(HmXs, GXs, pr, 7)
            Z2s = ser_mul(ser_pow(HpXs, 2, pr, 7), ser_mul(HmYs, GYs, pr, 7), pr, 7)
            Z3s = ser_mul(ser_pow(HpXs, 2, pr, 7), ser_pow(HpYs, 2, pr, 7), pr, 7)
            Z12s = ser_add(Z1s, Z2s, pr, 7)
            Sinv1s = ser_mul(GXs, ser_mul(BXs[5], ser_mul(ser_pow(HmXs, 2, pr, 7), E1s, pr, 7), pr, 7), pr, 7)
            Sinv2s = ser_mul(ser_mul(ser_pow(HpXs, 2, pr, 7), GYs, pr, 7), ser_mul(BYs[5], ser_mul(ser_pow(HmYs, 2, pr, 7), E2s, pr, 7), pr, 7), pr, 7)
            Sinvs = ser_add(Sinv1s, Sinv2s, pr, 7)
            eSs = ser_sub(ser_mul(Sinvs, S0s, pr, 7), Z12s, pr, 7)
            assert ser_val(Sinvs) >= 0 and ser_val(eSs) >= 1
            # Fiber switches & C2 primitives
            inv_cs = ser_inv(c_s, pr + 12, 7)
            _, HpQs, BQs = ser_c4_switch_allB(ser_mul({1: 1}, ser_mul(Qs, inv_cs, pr + 12, 7), pr + 12, 7), pr, 7)
            _, HpQ2s, BQ2s = ser_c4_switch_allB(ser_mul(Qs, inv_cs, pr + 12, 7), pr, 7)
            Hm0s, Hp0s, B0s = ser_c4_switch_allB(Rs, pr, 7)
            Hm1s, Hp1s, B1s = ser_c4_switch_allB(ser_mul({-1: 1}, Rs, pr + 12, 7), pr, 7)
            Ws = ser_mul({-1: 1}, ser_mul(Qs, inv_cs, pr + 12, 7), pr + 12, 7)
            Edeeps = ser_c2_poly_inv(Ws, [4, 0, 1], pr, 7)
            EPs = ser_c2_poly_inv(Ws, [1, 0, 6, 0, 1], pr, 7)
            invUs, invUchis = ser_inv(Us, pr, 7), ser_inv(Uchis, pr, 7)
            GQs, GQ2s, G0s, G1s = ser_add({0: 1}, HpQs, pr, 7), ser_add({0: 1}, HpQ2s, pr, 7), ser_add({0: 1}, Hp0s, pr, 7), ser_add({0: 1}, Hp1s, pr, 7)
            Hpq0s = ser_mul(ser_pow(HpQs, 2, pr, 7), ser_pow(Hp0s, 2, pr, 7), pr, 7)
            # Evaluate ALL 5 active numerator pieces & ALL 7 error pieces and verify integrality (N >= 0, e >= 1)!
            NA1s = ser_mul(ser_mul({4: 1}, GQs, pr, 7), ser_mul(BQs[5], invUs, pr, 7), pr, 7)
            eA1s = ser_mul(ser_mul({2: 1}, GQs, pr, 7), ser_mul(BQs[5], ser_mul(Rs, invUs, pr, 7), pr, 7), pr, 7)
            WA2s = ser_mul(ser_pow(HpQs, 2, pr, 7), ser_mul(Hm0s, G0s, pr, 7), pr, 7)
            NA3s = ser_mul(Z12s, ser_mul(ser_mul({2: 1}, Hpq0s, pr, 7), ser_mul(ser_mul(Hm1s, G1s, pr, 7), ser_mul(ser_mul(GQ2s, BQ2s[5], pr, 7), invUs, pr, 7), pr, 7), pr, 7), pr, 7)
            eA3s = ser_mul(Z12s, ser_mul(ser_mul({1: 1}, ser_mul(ser_pow(HpQs, 2, pr, 7), ser_mul(Hp0s, B0s[1], pr, 7), pr, 7), pr, 7), ser_mul(ser_mul(Hm1s, G1s, pr, 7), ser_mul(ser_mul(GQ2s, BQ2s[5], pr, 7), invUs, pr, 7), pr, 7), pr, 7), pr, 7)
            NA4s = ser_mul(Z12s, ser_mul(ser_mul({1: 1}, Hpq0s, pr, 7), ser_mul(ser_mul(G1s, B1s[6], pr, 7), ser_pow(HpQ2s, 2, pr, 7), pr, 7), pr, 7), pr, 7)
            eA4s = ser_mul(Z12s, ser_mul(ser_mul({1: 1}, Hpq0s, pr, 7), ser_mul(ser_mul(G1s, B1s[6], pr, 7), ser_mul(ser_pow(BQ2s[1], 2, pr, 7), Us, pr, 7), pr, 7), pr, 7), pr, 7)
            WA5s = ser_mul(Hpq0s, ser_pow(Hp1s, 2, pr, 7), pr, 7)
            NA5s = ser_mul(ser_mul(Z12s, WA5s, pr, 7), Edeeps, pr, 7)
            c1rs = ser_mul({-2: 1}, ser_sub(c1s, ser_mul({1: 2}, S0s, pr + 12, 7), pr + 12, 7), pr, 7)
            c0rs = ser_mul({-4: 1}, ser_sub(c0s, ser_mul({3: 6}, S0s, pr + 12, 7), pr + 12, 7), pr, 7)
            rhsA5s = ser_sub(
                ser_mul(ser_mul({0: 4}, Sinvs, pr, 7), ser_sub(ser_mul(ser_mul({1: 1}, csh_s, pr, 7), ser_mul(ser_mul(HpQs, BQs[1], pr, 7), ser_mul(ser_pow(Hp0s, 2, pr, 7), ser_pow(Hp1s, 2, pr, 7), pr, 7), pr, 7), pr, 7), ser_mul(Hpq0s, ser_add(ser_add(ser_mul({1: 1}, ser_mul(Uchis, ser_pow(B1s[1], 2, pr, 7), pr, 7), pr, 7), ser_mul({1: 1}, ser_mul(c1rs, ser_mul(Hp1s, B1s[1], pr, 7), pr, 7), pr, 7), pr, 7), ser_mul({1: 1}, ser_mul(ser_pow(Hp1s, 2, pr, 7), c0rs, pr, 7), pr, 7), pr, 7), pr, 7), pr, 7), pr, 7),
                ser_mul(ser_mul(eSs, Hpq0s, pr, 7), ser_sub(ser_mul(Hp1s, B1s[1], pr, 7), ser_mul({0: 4}, ser_pow(Hp1s, 2, pr, 7), pr, 7), pr, 7), pr, 7),
                pr, 7
            )
            eA5s = ser_mul(Edeeps, ser_add(ser_mul(ser_mul(Z12s, WA5s, pr, 7), ser_mul(ser_sub(Us, {0: 1}, pr, 7), ser_pow(Ws, 2, pr, 7), pr, 7), pr, 7), rhsA5s, pr, 7), pr, 7)
            WB2s = ser_mul(Z3s, ser_mul(ser_pow(HpQs, 2, pr, 7), ser_mul(Hm1s, G1s, pr, 7), pr, 7), pr, 7)
            WB3s = ser_mul(ser_pow(HpQs, 2, pr, 7), ser_pow(Hp1s, 2, pr, 7), pr, 7)
            Z3B1s = ser_mul({-2: 1}, ser_mul(Z3s, c1s, pr + 12, 7), pr, 7)
            Z3V0s = ser_mul({-4: 1}, ser_mul(Z3s, c0s, pr + 12, 7), pr, 7)
            Hmults = ser_add(ser_mul(ser_mul(Z3s, Uchis, pr, 7), ser_sub(ser_mul(Hp1s, B1s[1], pr, 7), ser_mul(ser_pow(Hp1s, 2, pr, 7), ser_mul(Us, ser_pow(Ws, 2, pr, 7), pr, 7), pr, 7), pr, 7), pr, 7), ser_mul(ser_pow(Hp1s, 2, pr, 7), Z3B1s, pr, 7), pr, 7)
            NB3s = ser_sub({}, ser_mul(ser_mul(ser_pow(HpQs, 2, pr, 7), Hmults, pr, 7), EPs, pr, 7), pr, 7)
            P4ds = ser_add(ser_sub(ser_mul(ser_sub(ser_mul(Uchis, ser_pow(Us, 2, pr, 7), pr, 7), {0: 1}, pr, 7), ser_mul(Z3s, ser_pow(Ws, 4, pr, 7), pr, 7), pr, 7), ser_mul(ser_sub(ser_mul(Z3B1s, Us, pr, 7), Z3s, pr, 7), ser_pow(Ws, 2, pr, 7), pr, 7), pr, 7), ser_sub(Z3V0s, Z3s, pr, 7), pr, 7)
            eB3s = ser_sub(ser_mul(WB3s, ser_mul(P4ds, EPs, pr, 7), pr, 7), ser_mul(ser_mul({1: 1}, csh_s, pr, 7), ser_mul(ser_mul(Z3s, WB3s, pr, 7), ser_mul(Ws, EPs, pr, 7), pr, 7), pr, 7), pr, 7)
            # Check strict integrality of EVERY numerator piece (>= 0) & EVERY error piece (>= 1)!
            N_all_s = {}
            for np_s in [NA1s, NA3s, NA4s, NA5s, NB3s]:
                assert ser_val(np_s) >= 0
                N_all_s = ser_add(N_all_s, np_s, pr, 7)
            e_all_s = {}
            for ep_s in [eA1s, ser_sub({}, ser_mul(Z12s, WA2s, pr, 7), pr, 7), eA3s, eA4s, eA5s, ser_sub({}, WB2s, pr, 7), eB3s]:
                assert ser_val(ep_s) >= 1
                e_all_s = ser_add(e_all_s, ep_s, pr, 7)
            assert invUchis != {}
            lhs_s = ser_mul(c2t2_s, ser_inv(Fs, pr, 7), 24, 7)
            rhs_s = ser_mul(N_all_s, ser_inv(ser_add({0: 1}, e_all_s, pr, 7), pr, 7), 24, 7)
            assert lhs_s == rhs_s
    ok = ok + 1

    return ok


def main():
    s1 = run_suite1()
    s2 = run_suite2()
    s3 = run_suite3()
    s4 = run_suite4()
    tot = s1 + s2 + s3 + s4
    print("LAB_R29_P1_3VAR_S5_AND_MQ2_SURFACES_PASS s1=" + str(s1) + " s2=" + str(s2) + " s3=" + str(s3) + " s4=" + str(s4) + " total=" + str(tot))


if __name__ == "__main__":
    main()
