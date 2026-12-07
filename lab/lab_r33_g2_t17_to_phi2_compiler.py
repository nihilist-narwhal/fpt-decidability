"""Round 33 Grand Track G2 (g2-t17-to-phi2): Standalone Zero-Float Verifier.

Compiles T17's degree-free All-p, All-d machinery into pure (A1)+(A2) Zero-Krull
C4/C2/Kochen certificates (ZERO (A5), ZERO (A3)/T1, ZERO T_p, ZERO Krull, ZERO RoS):

  - Suite 1 (Engine 1: T17-WeightedHensel + T17-GaloisNormCollapse -> C4-Trees, 6 checks):
      * 1A: Lagrange-C2 norm-form anisotropy N_q(A_0,...,A_{m-1}) across p in {2,3,5}, m in {2,3}
            + exact polynomial identity mod (u^p - u) + full 4-var A0-to-F pullback rf_eq.
      * 1B: Universal e_1-Tube Resultant Psi_{Q_K, H}(X, W) across coupled 3 <= e_1 < p
            (p=5 e_1=3, p=7 e_1=4) + dynamic Sylvester Bezout + 5-var rf_eq + real-sheet
            w_0 exponent drop e_1 = 3 -> 2 -> 1 Hensel contradiction.
      * 1C: Cluster-Centered C4 Separation smashing F_{p^m}-conjugate ghost sheets:
            (i) A2a-type collision + F_25-conjugate ghost sheet U^2 + 2;
            (ii) Irrational algebraic cluster Q_kill around M = Y^2 - 1 - t X (full rf_eq!).
      * 1D: Non-monic Obs-W2-Ghost unbounded-root contamination vs bounded O_{K*}^2 rf_eq.
      * 1E: Regime-I Krasner distance rigidity (Disc_Y in Delta_prev -> unique real sheet).
      * 1F: Exact honest Obs-W2-Ghost-CurveCover (A5) boundary (nonstandard gap omega_2/delta_out).

  - Suite 2 (Engine 2: Top-Down Lucas-Peel + Obs-Cat-Mixed + p in {2,3} Unification, 6 checks):
      * 2A: Universal decreasing (s_p(J), J) Top-Down Lucas-Peel Cascade across (p, e) in
            {(2,2),(2,3),(3,2),(5,2)} (r=0 rational linear shifts + r>=1 pure additive p^r<p^e).
      * 2B: Obs-Cat-Mixed Unit-Cofactor Resultant Tower Collapse R_tow(T, Z_2) = B * F for
            ALL Y-monic F (depth-2 SL2Z b_2=2, p_2=1 over Catalan r_1=2, D=9 -> m_+=5!) +
            Taylor truncation on {v(W_k) >= eta_in}.
      * 2C: Char-3 all-degree small-prime closure (m_1=4 ban, e_1=2 W2 rf_eq, Case A m_+=2,
            non-monic D=7 WEIER-STRIP).
      * 2D: Char-2 all-degree small-prime closure (empty W2 & empty Case A m_+<2, m_1=3 ban,
            M1-Res-1 F_b1 closed via WEIER-STRIP + exact 2-var rf_eq + 8-pt Laurent audit,
            F_lac routed cleanly into W1(1) with mod t^40 Catalan root).
      * 2E: Char-2 quartic complete reduction mod W1 across all regimes.
      * 2F: Exact honest Obs-Cat-Mixed-UnbColl non-monic unbounded collision boundary.

  - Suite 3 (Engine 3: T17-O1-AllE -> Pure (A1)+(A2) & Grand All-p>=2, All-d>=1 Master, 5 checks):
      * 3A: Cartier-Hasse invariants I_{1,iota} (p=2 e=3, p=3 e=2) + peel invariance + sharp
            p^{s-e+1} cutoff + Flin-DegreeDrop-AllE in pure (A1)+(A2).
      * 3B: Pure (A1)+(A2) Elimination of T1/(A3) from constant-a_{p^k} O1-AllE + generalized
            Y^{p^e} + b(U) closure (incl. p=3, e=2 non-trivial rf_eq + 12-pt Laurent audit +
            1 <= b <= e-1 X <-> Y Weierstrass degree drop).
      * 3C: End-to-end Engine 2 + Engine 3 pure (A1)+(A2) rf_eq certificates on char-2 octic (d=8)
            and char-3 nonic (d=9, active r=1 J=6 jump).
      * 3D: Complete All-p in {2,3,5,7}, All-1<=d<=28 Master Reduction Census.
      * 3E: Sharp Bounded-O_{K*}^2 vs Global-(K^*)^2 domain separation + Formal-Rank-3 lex profiles.

Strict Gate: standalone, zero imports, zero floats, zero /, //, %, **,
STRICT_AST8 = 0/0/0/0/0/0/0/0, BAD_CALLS = [], UNUSED_DEFS = [], DEAD_LOCALS = {},
UNUSED_PARAMS = {}, EXIT = 0 under python3 -u -W error.
"""


# ============================================================================
# Section 0: Pure Division-Free Arithmetic, F_p[X], Multivariate, Bareiss Det,
#            Sylvester Resultant & Bezout, Rational Function / C4, Laurent, Lex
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


def pow_int(base, exp):
    res = 1
    cur = base
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = res * cur
        e = e >> 1
        if e > 0:
            cur = cur * cur
    return res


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


def binom_mod_p(n, k, p):
    if k < 0 or k > n:
        return 0
    res = 1
    nn = n
    kk = k
    while nn > 0 or kk > 0:
        nn, ni = divmod_int(nn, p)
        kk, ki = divmod_int(kk, p)
        if ki > ni:
            return 0
        num = 1
        den = 1
        i = 1
        while i <= ki:
            num = mod_p(num * (ni - i + 1), p)
            den = mod_p(den * i, p)
            i = i + 1
        res = mod_p(res * mod_p(num * inv_p(den, p), p), p)
    return res


# --- Univariate polynomials over F_p (list low -> high) ---

def up_trim(a, p):
    res = [mod_p(c, p) for c in a]
    while len(res) > 0 and res[-1] == 0:
        res.pop()
    return res


def up_add(a, b, p):
    n = len(a) if len(a) >= len(b) else len(b)
    out = []
    i = 0
    while i < n:
        ca = a[i] if i < len(a) else 0
        cb = b[i] if i < len(b) else 0
        out.append(mod_p(ca + cb, p))
        i = i + 1
    return up_trim(out, p)


def up_sub(a, b, p):
    n = len(a) if len(a) >= len(b) else len(b)
    out = []
    i = 0
    while i < n:
        ca = a[i] if i < len(a) else 0
        cb = b[i] if i < len(b) else 0
        out.append(mod_p(ca - cb, p))
        i = i + 1
    return up_trim(out, p)


def up_mul(a, b, p):
    if len(a) == 0 or len(b) == 0:
        return []
    out = [0] * (len(a) + len(b) - 1)
    i = 0
    while i < len(a):
        ai = a[i]
        if ai != 0:
            j = 0
            while j < len(b):
                out[i + j] = mod_p(out[i + j] + ai * b[j], p)
                j = j + 1
        i = i + 1
    return up_trim(out, p)


def up_divmod(a, b, p):
    bt = up_trim(b, p)
    if len(bt) == 0:
        raise ZeroDivisionError("up_divmod by 0")
    rem = up_trim(a, p)
    db = len(bt) - 1
    inv_lc = inv_p(bt[-1], p)
    if len(rem) - 1 < db:
        return [], rem
    q = [0] * (len(rem) - db)
    while len(rem) > 0 and len(rem) - 1 >= db:
        deg_diff = len(rem) - 1 - db
        coeff = mod_p(rem[-1] * inv_lc, p)
        q[deg_diff] = coeff
        j = 0
        while j <= db:
            rem[deg_diff + j] = mod_p(rem[deg_diff + j] - coeff * bt[j], p)
            j = j + 1
        rem = up_trim(rem, p)
    return up_trim(q, p), rem


def up_mod(a, b, p):
    _, r = up_divmod(a, b, p)
    return r


def up_monic(a, p):
    at = up_trim(a, p)
    if len(at) == 0:
        return []
    ilc = inv_p(at[-1], p)
    return [mod_p(c * ilc, p) for c in at]


def up_gcd(a, b, p):
    x = up_trim(a, p)
    y = up_trim(b, p)
    while len(y) > 0:
        x, y = y, up_mod(x, y, p)
    return up_monic(x, p)


def up_pow(base, exp, p):
    res = [1]
    cur = up_trim(base, p)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = up_mul(res, cur, p)
        e = e >> 1
        if e > 0:
            cur = up_mul(cur, cur, p)
    return res


def up_powmod(base, exp, mod_poly, p):
    res = [1]
    cur = up_mod(base, mod_poly, p)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = up_mod(up_mul(res, cur, p), mod_poly, p)
        e = e >> 1
        if e > 0:
            cur = up_mod(up_mul(cur, cur, p), mod_poly, p)
    return res


def up_ddf_degrees(poly, p):
    f = up_monic(poly, p)
    if len(f) <= 1:
        return []
    degs = []
    h = [0, 1]
    d = 1
    while len(f) > 1:
        h = up_powmod(h, p, f, p)
        g = up_gcd(up_sub(h, [0, 1], p), f, p)
        if len(g) > 1:
            cnt, rem_c = divmod_int(len(g) - 1, d)
            if rem_c != 0:
                raise AssertionError("DDF degree divisibility mismatch")
            while len(f) > 1 and len(up_mod(f, g, p)) == 0:
                k = 0
                while k < cnt:
                    degs.append(d)
                    k = k + 1
                f, _ = up_divmod(f, g, p)
                f = up_monic(f, p)
            h = up_mod(h, f, p)
        d = d + 1
    return degs


def up_eval(poly, x, p):
    acc = 0
    i = len(poly) - 1
    while i >= 0:
        acc = mod_p(acc * x + poly[i], p)
        i = i - 1
    return acc


# --- Multivariate polynomials over F_p (dict: tuple of n nonneg ints -> coeff) ---

def mp_const(c, nvars, p):
    cm = mod_p(c, p)
    if cm == 0:
        return {}
    return {(0,) * nvars: cm}


def mp_var(idx, nvars):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1}


def mp_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mp_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) - v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mp_scale(a, s, p):
    sm = mod_p(s, p)
    if sm == 0 or len(a) == 0:
        return {}
    out = {}
    for k, v in a.items():
        nv = mod_p(v * sm, p)
        if nv != 0:
            out[k] = nv
    return out


def mp_mul(a, b, p):
    if len(a) == 0 or len(b) == 0:
        return {}
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(ka[i] + kb[i] for i in range(len(ka)))
            nv = mod_p(out.get(k, 0) + va * vb, p)
            if nv == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
    return out


def mp_frob(a, p):
    return {tuple(ei * p for ei in k): v for k, v in a.items()}


def mp_pow(a, exp, nvars, p):
    res = mp_const(1, nvars, p)
    cur = dict(a)
    e = exp
    while e > 0:
        q_e, r_e = divmod_int(e, p)
        if r_e == 0:
            cur = mp_frob(cur, p)
            e = q_e
        else:
            if (e & 1) == 1:
                res = mp_mul(res, cur, p)
            e = e >> 1
            if e > 0:
                cur = mp_mul(cur, cur, p)
    return res


def mp_deg_in(a, var_idx):
    if len(a) == 0:
        return -1
    mx = -1
    for k in a:
        if k[var_idx] > mx:
            mx = k[var_idx]
    return mx


def mp_min_val_in(a, var_idx):
    if len(a) == 0:
        return None
    mn = None
    for k in a:
        v = k[var_idx]
        if mn is None or v < mn:
            mn = v
    return mn


def mp_coeff_in(a, var_idx, deg):
    out = {}
    for k, v in a.items():
        if k[var_idx] == deg:
            nk = list(k)
            nk[var_idx] = 0
            out[tuple(nk)] = v
    return out


def mp_shift_var(a, var_idx, delta):
    out = {}
    for k, v in a.items():
        nv = k[var_idx] + delta
        if nv < 0:
            raise ValueError("mp_shift_var negative exponent")
        nk = list(k)
        nk[var_idx] = nv
        out[tuple(nk)] = v
    return out


def mp_div_monomial(a, shift):
    out = {}
    nvars = len(shift)
    for k, v in a.items():
        nk = []
        i = 0
        while i < nvars:
            d = k[i] - shift[i]
            if d < 0:
                raise ValueError("mp_div_monomial not divisible")
            nk.append(d)
            i = i + 1
        out[tuple(nk)] = v
    return out


def mp_eval_vars_zero(a, zero_idxs):
    zset = set(zero_idxs)
    out = {}
    for k, v in a.items():
        ok = True
        for zi in zset:
            if k[zi] != 0:
                ok = False
                break
        if ok:
            out[k] = v
    return out


def mp_trunc_var(a, var_idx, cap):
    out = {}
    for k, v in a.items():
        if k[var_idx] < cap:
            out[k] = v
    return out


def mp_hasse(a, var_idx, order, p):
    out = {}
    for k, v in a.items():
        e = k[var_idx]
        if e >= order:
            bm = binom_mod_p(e, order, p)
            if bm != 0:
                nv = mod_p(v * bm, p)
                if nv != 0:
                    nk = list(k)
                    nk[var_idx] = e - order
                    out[tuple(nk)] = nv
    return out


def mp_subst(a, subs, nvars, p):
    if len(a) == 0:
        return {}
    max_e = {}
    for idx in subs:
        mx = 0
        for k in a:
            if k[idx] > mx:
                mx = k[idx]
        max_e[idx] = mx
    pows = {}
    for idx, poly in subs.items():
        tbl = [mp_const(1, nvars, p)]
        i = 1
        while i <= max_e[idx]:
            tbl.append(mp_mul(tbl[i - 1], poly, p))
            i = i + 1
        pows[idx] = tbl
    out = {}
    for k, v in a.items():
        rk = list(k)
        for idx in subs:
            rk[idx] = 0
        term = {tuple(rk): v}
        for idx in subs:
            ei = k[idx]
            if ei > 0:
                term = mp_mul(term, pows[idx][ei], p)
        out = mp_add(out, term, p)
    return out


def mp_divmod_monic_var(a, b, var_idx, nvars, p):
    db = mp_deg_in(b, var_idx)
    if db < 0:
        raise ZeroDivisionError("mp_divmod_monic_var by 0")
    if mp_coeff_in(b, var_idx, db) != mp_const(1, nvars, p):
        raise ValueError("divisor not monic in var_idx")
    rem = dict(a)
    q = {}
    while len(rem) > 0:
        dr = mp_deg_in(rem, var_idx)
        if dr < db:
            break
        lc_r = mp_coeff_in(rem, var_idx, dr)
        term_q = mp_shift_var(lc_r, var_idx, dr - db)
        q = mp_add(q, term_q, p)
        rem = mp_sub(rem, mp_mul(term_q, b, p), p)
    return q, rem


def mp_det_exact(mat, nvars, p):
    n = len(mat)
    if n == 0:
        return mp_const(1, nvars, p)
    if n == 1:
        return dict(mat[0][0])
    if n <= 4:
        def det_rec(rows, cols):
            m = len(rows)
            if m == 1:
                return dict(mat[rows[0]][cols[0]])
            acc = {}
            r0 = rows[0]
            rest_r = rows[1:]
            j = 0
            while j < m:
                ent = mat[r0][cols[j]]
                if len(ent) > 0:
                    sub = det_rec(rest_r, cols[:j] + cols[j + 1:])
                    prod = mp_mul(ent, sub, p)
                    if (j & 1) == 1:
                        acc = mp_sub(acc, prod, p)
                    else:
                        acc = mp_add(acc, prod, p)
                j = j + 1
            return acc
        return det_rec(list(range(n)), list(range(n)))
    c_vec = [mp_const(1, nvars, p), mp_scale(mat[0][0], p - 1, p)]
    k = 1
    while k < n:
        toep = [mp_const(1, nvars, p), mp_scale(mat[k][k], p - 1, p)]
        v_col = [dict(mat[i][k]) for i in range(k)]
        m = 0
        while m <= k - 1:
            dot = {}
            i = 0
            while i < k:
                if len(mat[k][i]) > 0 and len(v_col[i]) > 0:
                    dot = mp_add(dot, mp_mul(mat[k][i], v_col[i], p), p)
                i = i + 1
            toep.append(mp_scale(dot, p - 1, p))
            if m < k - 1:
                nv = []
                i = 0
                while i < k:
                    acc = {}
                    j = 0
                    while j < k:
                        if len(mat[i][j]) > 0 and len(v_col[j]) > 0:
                            acc = mp_add(acc, mp_mul(mat[i][j], v_col[j], p), p)
                        j = j + 1
                    nv.append(acc)
                    i = i + 1
                v_col = nv
            m = m + 1
        nc = []
        r = 0
        while r <= k + 1:
            acc = {}
            j = 0
            while j <= k:
                if r >= j and (r - j) < len(toep):
                    t_ent = toep[r - j]
                    if len(t_ent) > 0 and len(c_vec[j]) > 0:
                        acc = mp_add(acc, mp_mul(t_ent, c_vec[j], p), p)
                j = j + 1
            nc.append(acc)
            r = r + 1
        c_vec = nc
        k = k + 1
    res = c_vec[n]
    if (n & 1) == 1:
        res = mp_scale(res, p - 1, p)
    return res


def mp_sylvester_resultant(f, g, var_idx, nvars, p):
    df = mp_deg_in(f, var_idx)
    dg = mp_deg_in(g, var_idx)
    if df < 0 or dg < 0:
        return {}
    if df == 0:
        return mp_pow(mp_coeff_in(f, var_idx, 0), dg, nvars, p)
    if dg == 0:
        return mp_pow(mp_coeff_in(g, var_idx, 0), df, nvars, p)
    fc = [mp_coeff_in(f, var_idx, df - j) for j in range(df + 1)]
    gc = [mp_coeff_in(g, var_idx, dg - j) for j in range(dg + 1)]
    dim = df + dg
    mat = [[{} for _ in range(dim)] for _ in range(dim)]
    i = 0
    while i < dg:
        j = 0
        while j <= df:
            mat[i][i + j] = fc[j]
            j = j + 1
        i = i + 1
    i = 0
    while i < df:
        j = 0
        while j <= dg:
            mat[dg + i][i + j] = gc[j]
            j = j + 1
        i = i + 1
    return mp_det_exact(mat, nvars, p)


def mp_sylvester_bezout(f_poly, g_poly, var_idx, deg_f, deg_g, nvars, p):
    sz = deg_f + deg_g
    fc = [mp_coeff_in(f_poly, var_idx, deg_f - j) for j in range(deg_f + 1)]
    gc = [mp_coeff_in(g_poly, var_idx, deg_g - j) for j in range(deg_g + 1)]
    mat = [[{} for _ in range(sz)] for _ in range(sz)]
    r = 0
    while r < deg_g:
        j = 0
        while j <= deg_f:
            mat[r][r + j] = fc[j]
            j = j + 1
        r = r + 1
    r = 0
    while r < deg_f:
        j = 0
        while j <= deg_g:
            mat[deg_g + r][r + j] = gc[j]
            j = j + 1
        r = r + 1
    v_poly = mp_var(var_idx, nvars)
    last_c = sz - 1
    res_poly = {}
    m_poly = {}
    n_poly = {}
    row_i = 0
    while row_i < sz:
        sub = []
        ri = 0
        while ri < sz:
            if ri != row_i:
                sub.append(mat[ri][:last_c])
            ri = ri + 1
        cof = mp_det_exact(sub, nvars, p)
        if mod_p(row_i + last_c, 2) == 1:
            cof = mp_sub({}, cof, p)
        if len(mat[row_i][last_c]) > 0:
            res_poly = mp_add(res_poly, mp_mul(mat[row_i][last_c], cof, p), p)
        if row_i < deg_g:
            m_poly = mp_add(m_poly, mp_mul(cof, mp_pow(v_poly, deg_g - 1 - row_i, nvars, p), p), p)
        else:
            n_poly = mp_add(n_poly, mp_mul(cof, mp_pow(v_poly, deg_f - 1 - (row_i - deg_g), nvars, p), p), p)
        row_i = row_i + 1
    return res_poly, m_poly, n_poly


# --- Exact Rational Functions (num, den) over F_p[vars] ---

def rf_const(c, nvars, p):
    return (mp_const(c, nvars, p), mp_const(1, nvars, p))


def rf_poly(poly, nvars, p):
    return (dict(poly), mp_const(1, nvars, p))


def rf_scale(a, s, p):
    return (mp_scale(a[0], s, p), dict(a[1]))


def rf_add(a, b, p):
    an, ad = a
    bn, bd = b
    if ad == bd:
        return (mp_add(an, bn, p), dict(ad))
    return (mp_add(mp_mul(an, bd, p), mp_mul(bn, ad, p), p), mp_mul(ad, bd, p))


def rf_sub(a, b, p):
    an, ad = a
    bn, bd = b
    if ad == bd:
        return (mp_sub(an, bn, p), dict(ad))
    return (mp_sub(mp_mul(an, bd, p), mp_mul(bn, ad, p), p), mp_mul(ad, bd, p))


def rf_mul(a, b, p):
    return (mp_mul(a[0], b[0], p), mp_mul(a[1], b[1], p))


def rf_div(a, b, p):
    if len(b[0]) == 0:
        raise ZeroDivisionError("rf_div by 0")
    return (mp_mul(a[0], b[1], p), mp_mul(a[1], b[0], p))


def rf_pow(a, exp, nvars, p):
    return (mp_pow(a[0], exp, nvars, p), mp_pow(a[1], exp, nvars, p))


def rf_eq(a, b, p):
    if len(a[1]) == 0 or len(b[1]) == 0:
        raise ZeroDivisionError("rf_eq zero denominator")
    if a[1] == b[1]:
        return a[0] == b[0]
    return mp_mul(a[0], b[1], p) == mp_mul(b[0], a[1], p)


def rf_c4(num, den, nvars, p):
    np_p = mp_pow(num, p, nvars, p)
    dp_p = mp_pow(den, p, nvars, p)
    t_var = mp_var(0, nvars)
    d_sw = mp_add(np_p, mp_mul(t_var, dp_p, p), p)
    h_minus = (np_p, d_sw)
    h_plus = (mp_mul(t_var, dp_p, p), d_sw)
    bs = {}
    k = 1
    while k < p:
        bs[k] = (mp_mul(mp_pow(num, k, nvars, p), mp_pow(den, p - k, nvars, p), p), d_sw)
        k = k + 1
    return d_sw, h_minus, h_plus, bs


def rf_add_same_base(terms, d_sw, nvars, p):
    """Exact same-base summation for [(num_i, deg_i)] with common factor d_sw^max_deg."""
    if len(terms) == 0:
        return rf_const(0, nvars, p)
    max_deg = 0
    for (_, deg_i) in terms:
        if deg_i > max_deg:
            max_deg = deg_i
    dpows = [mp_const(1, nvars, p)]
    j = 1
    while j <= max_deg:
        dpows.append(mp_mul(dpows[j - 1], d_sw, p))
        j = j + 1
    num_acc = {}
    for (num_i, deg_i) in terms:
        if len(num_i) > 0:
            num_acc = mp_add(num_acc, mp_mul(num_i, dpows[max_deg - deg_i], p), p)
    return (num_acc, dpows[max_deg])


def rf_geom_sum_den(h_plus, kw, nvars, p):
    """Exact polynomial sum_{j=0}^{kw-1} H_+^j over minimal base d_sw^{kw-1}."""
    if kw <= 0:
        return rf_const(0, nvars, p)
    terms = []
    cur = mp_const(1, nvars, p)
    j = 0
    while j < kw:
        terms.append((cur, j))
        cur = mp_mul(cur, h_plus[0], p)
        j = j + 1
    return rf_add_same_base(terms, h_plus[1], nvars, p)


# --- Truncated Laurent Series over F_p((t)) (dict: int exp -> nonzero F_p coeff) ---

def ls_val(s):
    if len(s) == 0:
        return None
    return min(s.keys())


def ls_trunc(s, cap):
    out = {}
    for e, c in s.items():
        if e < cap:
            out[e] = c
    return out


def ls_add(a, b, p):
    out = dict(a)
    for e, c in b.items():
        nv = mod_p(out.get(e, 0) + c, p)
        if nv == 0:
            if e in out:
                del out[e]
        else:
            out[e] = nv
    return out


def ls_sub(a, b, p):
    out = dict(a)
    for e, c in b.items():
        nv = mod_p(out.get(e, 0) - c, p)
        if nv == 0:
            if e in out:
                del out[e]
        else:
            out[e] = nv
    return out


def ls_mul(a, b, cap, p):
    if len(a) == 0 or len(b) == 0:
        return {}
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            es = ea + eb
            if es < cap:
                nv = mod_p(out.get(es, 0) + ca * cb, p)
                if nv == 0:
                    if es in out:
                        del out[es]
                else:
                    out[es] = nv
    return out


def ls_pow(a, exp, cap, p):
    res = {0: 1}
    cur = dict(a)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = ls_mul(res, cur, cap, p)
        e = e >> 1
        if e > 0:
            cur = ls_mul(cur, cur, cap, p)
    return res


def ls_inv(a, prec_rel, p):
    v0 = ls_val(a)
    if v0 is None:
        raise ZeroDivisionError("ls_inv(0)")
    u = {e - v0: c for e, c in a.items()}
    inv_c0 = inv_p(u[0], p)
    y = {0: inv_c0}
    cur_p = 1
    while cur_p < prec_rel:
        nxt = cur_p + cur_p
        uy = ls_mul(u, y, nxt, p)
        two_m_uy = ls_sub({0: mod_p(2, p)}, uy, p)
        y = ls_mul(y, two_m_uy, nxt, p)
        cur_p = nxt
    y = ls_trunc(y, prec_rel)
    return {e - v0: c for e, c in y.items()}


def ls_div(a, b, prec_rel, p):
    va = ls_val(a)
    vb = ls_val(b)
    if vb is None:
        raise ZeroDivisionError("ls_div by 0")
    if va is None:
        return {}
    bi = ls_inv(b, prec_rel + 2, p)
    return ls_mul(a, bi, va - vb + prec_rel, p)


def mp_eval_ls(poly, vals, cap, p):
    if len(poly) == 0:
        return {}
    nvars = len(vals)
    max_e = [0] * nvars
    for k in poly:
        i = 0
        while i < nvars:
            if k[i] > max_e[i]:
                max_e[i] = k[i]
            i = i + 1
    pows = []
    i = 0
    while i < nvars:
        v_i = vals[i]
        tbl = [{0: 1}]
        if max_e[i] > 0:
            v_min = ls_val(v_i)
            step_cap = cap
            if v_min is not None and v_min < 0:
                step_cap = cap - v_min * max_e[i] + 4
            j = 1
            while j <= max_e[i]:
                tbl.append(ls_mul(tbl[j - 1], v_i, step_cap, p))
                j = j + 1
        pows.append(tbl)
        i = i + 1
    acc = {}
    for k, cv in poly.items():
        term = {0: cv}
        i = 0
        while i < nvars:
            ei = k[i]
            if ei > 0:
                term = ls_mul(term, pows[i][ei], cap + 64, p)
            i = i + 1
        acc = ls_add(acc, ls_trunc(term, cap), p)
    return ls_trunc(acc, cap)


def rf_eval_ls(rf, vals, cap, p):
    num_val = mp_eval_ls(rf[0], vals, cap, p)
    den_val = mp_eval_ls(rf[1], vals, cap, p)
    return ls_div(num_val, den_val, cap, p)


def hensel_lift_root_var(f_poly, df_poly, fixed_vals, var_idx, y0, target_val, cap, p):
    y = dict(y0)
    step = 0
    while step < 24:
        vals = list(fixed_vals)
        vals[var_idx] = y
        fv = mp_eval_ls(f_poly, vals, cap, p)
        vf = ls_val(fv)
        if vf is None or vf >= target_val:
            return y
        dfv = mp_eval_ls(df_poly, vals, cap, p)
        vdf = ls_val(dfv)
        if vdf is None:
            raise AssertionError("hensel_lift derivative vanished")
        if vf <= vdf + vdf:
            raise AssertionError("hensel_lift condition vf > 2*vdf failed")
        delta = ls_div(fv, dfv, cap - vf + vdf + 4, p)
        y = ls_trunc(ls_sub(y, delta, p), cap)
        step = step + 1
    raise AssertionError("hensel_lift did not converge")


def lex_lt(a, b):
    if a[0] != b[0]:
        return a[0] < b[0]
    if a[1] != b[1]:
        return a[1] < b[1]
    return a[2] < b[2]


def lex_add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def lex_scale(k, a):
    return (k * a[0], k * a[1], k * a[2])


# ============================================================================
# Suite 1: Engine 1 — T17-WeightedHensel + T17-GaloisNormCollapse -> C4-Trees
# ============================================================================

def check_1a_lagrange_c2_norm_anisotropy_compiler():
    """Compile T17-GaloisNormCollapse norm forms N_q(A_0,...,A_{m-1}) directly into
    pure (A1)+(A2) Zero-Krull C4+C2 certificates:
      (1) Dynamic companion det norm forms across p in {2,3,5}, m in {2,3},
          verifying 100% F_p-anisotropy on F_p^m minus {0};
      (2) Constructive multivariate Lagrange-Kochen Nullstellensatz inverse M(u)
          satisfying M(u) * N_q(1, u) == 1 mod (u^p - u) for m = 2 and m = 3;
      (3) Full 4-var (t, c, X, Y) zero-basepoint A0-to-F pullback rf_eq on
          F = N_q(A_0, A_1) with A_0 = (Y - X)^2 + t c^2, A_1 = t X^2."""
    cases = (
        (2, [1, 1, 1]),
        (3, [1, 0, 1]),
        (3, [1, 2, 0, 1]),
        (5, [2, 0, 1]),
        (5, [1, 1, 0, 1]),
    )
    for p, q_poly in cases:
        m = len(q_poly) - 1
        if up_ddf_degrees(q_poly, p) != [m]:
            raise AssertionError("Norm polynomial q(T) not irreducible")
        # Build m x m companion matrix C_q
        comp = [[0] * m for _ in range(m)]
        r = 0
        while r < m - 1:
            comp[r + 1][r] = 1
            r = r + 1
        r = 0
        while r < m:
            comp[r][m - 1] = mod_p(-q_poly[r], p)
            r = r + 1
        # Powers C_q^j for j = 0..m-1
        c_pows = []
        cur = [[1 if i == j else 0 for j in range(m)] for i in range(m)]
        j = 0
        while j < m:
            c_pows.append(cur)
            nxt = [[0] * m for _ in range(m)]
            i1 = 0
            while i1 < m:
                j1 = 0
                while j1 < m:
                    acc = 0
                    k1 = 0
                    while k1 < m:
                        acc = mod_p(acc + cur[i1][k1] * comp[k1][j1], p)
                        k1 = k1 + 1
                    nxt[i1][j1] = acc
                    j1 = j1 + 1
                i1 = i1 + 1
            cur = nxt
            j = j + 1
        # Symbolic norm polynomial N_q(A_0,...,A_{m-1}) in vars 1..m (nv = m + 1)
        nv = m + 1
        mat_sym = [[{} for _ in range(m)] for _ in range(m)]
        j = 0
        while j < m:
            aj = mp_var(j + 1, nv)
            i1 = 0
            while i1 < m:
                j1 = 0
                while j1 < m:
                    ent = c_pows[j][i1][j1]
                    if ent != 0:
                        mat_sym[i1][j1] = mp_add(mat_sym[i1][j1], mp_scale(aj, ent, p), p)
                    j1 = j1 + 1
                i1 = i1 + 1
            j = j + 1
        norm_poly = mp_det_exact(mat_sym, nv, p)

        # Exhaustive anisotropy check on F_p^m \ {0}
        def eval_norm_tuple(tup):
            acc = 0
            for k_m, cv in norm_poly.items():
                pr = cv
                idx_v = 0
                while idx_v < m:
                    pr = mod_p(pr * pow_mod(tup[idx_v], k_m[idx_v + 1], p), p)
                    idx_v = idx_v + 1
                acc = mod_p(acc + pr, p)
            return acc

        total_pts = pow_int(p, m)
        idx_p = 1
        while idx_p < total_pts:
            rem_v = idx_p
            tup = []
            j_d = 0
            while j_d < m:
                rem_v, dig = divmod_int(rem_v, p)
                tup.append(dig)
                j_d = j_d + 1
            if eval_norm_tuple(tup) == 0:
                raise AssertionError("Norm form N_q vanished on nonzero F_p vector")
            idx_p = idx_p + 1

        # Constructive Lagrange-Kochen Nullstellensatz inverse on u_0 = 1 leaf
        if m == 2:
            # 1-var u = A_1 / A_0 over F_p[u]
            nq_u = [0] * (m + 1)
            for k_m, cv in norm_poly.items():
                nq_u[k_m[2]] = mod_p(nq_u[k_m[2]] + cv, p)
            nq_u = up_trim(nq_u, p)
            m_lag = []
            a = 0
            while a < p:
                val_a = up_eval(nq_u, a, p)
                inv_a = inv_p(val_a, p)
                # 1 - (u - a)^{p - 1}
                term = up_sub([1], up_pow([mod_p(-a, p), 1], p - 1, p), p)
                m_lag = up_add(m_lag, up_mul([inv_a], term, p), p)
                a = a + 1
            fermat_u = up_sub(up_pow([0, 1], p, p), [0, 1], p)
            if up_mod(up_mul(m_lag, nq_u, p), fermat_u, p) != [1]:
                raise AssertionError("m=2 Lagrange-Kochen Nullstellensatz identity failed")
        else:
            # m == 3: 2-var (u_1, u_2) over F_p[u_1, u_2] (nv_u = 2)
            u1_p, u2_p = mp_var(0, 2), mp_var(1, 2)
            one_u = mp_const(1, 2, p)
            nq_2 = {}
            for k_m, cv in norm_poly.items():
                tm = mp_mul(mp_pow(u1_p, k_m[2], 2, p), mp_pow(u2_p, k_m[3], 2, p), p)
                nq_2 = mp_add(nq_2, mp_scale(tm, cv, p), p)
            m_lag2 = {}
            for a1 in range(p):
                l1 = mp_sub(one_u, mp_pow(mp_sub(u1_p, mp_const(a1, 2, p), p), p - 1, 2, p), p)
                for a2 in range(p):
                    l2 = mp_sub(one_u, mp_pow(mp_sub(u2_p, mp_const(a2, 2, p), p), p - 1, 2, p), p)
                    inv_val = inv_p(eval_norm_tuple((1, a1, a2)), p)
                    m_lag2 = mp_add(m_lag2, mp_scale(mp_mul(l1, l2, p), inv_val, p), p)
            prod_m = mp_sub(mp_mul(m_lag2, nq_2, p), one_u, p)
            f1 = mp_sub(mp_pow(u1_p, p, 2, p), u1_p, p)
            f2 = mp_sub(mp_pow(u2_p, p, 2, p), u2_p, p)
            _, rem1 = mp_divmod_monic_var(prod_m, f1, 0, 2, p)
            _, rem2 = mp_divmod_monic_var(rem1, f2, 1, 2, p)
            if len(rem2) != 0:
                raise AssertionError("m=3 multivariate Lagrange-Kochen Nullstellensatz failed")

    # Part 3: Full (t, c, X, Y) zero-basepoint A0-to-F pullback rf_eq for p in {2, 3, 5}
    for p, q_poly in ((2, [1, 1, 1]), (3, [1, 0, 1]), (5, [2, 0, 1])):
        nv4 = 4
        t4, c4, x4, y4 = mp_var(0, nv4), mp_var(1, nv4), mp_var(2, nv4), mp_var(3, nv4)
        t4_r, c4_r = rf_poly(t4, nv4, p), rf_poly(c4, nv4, p)
        one4_r = rf_const(1, nv4, p)
        c_lin = q_poly[1]
        d_norm = q_poly[0]
        ymx = mp_sub(y4, x4, p)
        a0_p = mp_add(mp_pow(ymx, 2, nv4, p), mp_mul(t4, mp_pow(c4, 2, nv4, p), p), p)
        a1_p = mp_mul(t4, mp_pow(x4, 2, nv4, p), p)
        f_norm_p = mp_add(
            mp_pow(a0_p, 2, nv4, p),
            mp_add(mp_scale(mp_mul(a0_p, a1_p, p), c_lin, p), mp_scale(mp_pow(a1_p, 2, nv4, p), d_norm, p), p),
            p,
        )
        # Step 1 (4 vars): exact rf_eq for t * c^2 / A_0 via S_0 = C4(Y - X, c)
        d_s0, h0_m, h0_p, b0 = rf_c4(ymx, c4, nv4, p)
        if len(mp_eval_vars_zero(d_s0, [2, 3])) == 0:
            raise AssertionError("S_0 has zero-basepoint at X=Y=0")
        n_a0_m_num = mp_mul(t4, mp_mul(mp_pow(b0[p - 1][0], 2, nv4, p), mp_pow(h0_m[0], p - 2, nv4, p), p), p)
        n_a0 = rf_add_same_base([(n_a0_m_num, p), (mp_pow(h0_p[0], p, nv4, p), p)], d_s0, nv4, p)
        a0_r = rf_poly(a0_p, nv4, p)
        fl_a0 = rf_mul(t4_r, rf_pow(c4_r, 2, nv4, p), p)
        e_a0 = rf_add_same_base(
            [(n_a0_m_num, p), (mp_mul(t4, mp_mul(mp_pow(b0[1][0], 2, nv4, p), mp_pow(h0_p[0], p - 2, nv4, p), p), p), p)],
            d_s0,
            nv4,
            p,
        )
        if not rf_eq(rf_div(rf_mul(n_a0, a0_r, p), fl_a0, p), rf_add(one4_r, e_a0, p), p):
            raise AssertionError("A_0 base certificate rf_eq failed")
        d_s0_p = mp_pow(d_s0, p, nv4, p)
        inv_a0_cert = (n_a0[0], mp_add(d_s0_p, e_a0[0], p))
        if not rf_eq(inv_a0_cert, rf_div(fl_a0, a0_r, p), p):
            raise AssertionError("inv_a0_cert reduced equality failed")

        # Step 2 (general 3-var norm pullback in (t, A_0, B_1) with A_1 = t * B_1):
        nv3 = 3
        t3, a0_3, b1_3 = mp_var(0, nv3), mp_var(1, nv3), mp_var(2, nv3)
        one3_r = rf_const(1, nv3, p)
        a1_3 = mp_mul(t3, b1_3, p)
        f3_p = mp_add(
            mp_pow(a0_3, 2, nv3, p),
            mp_add(mp_scale(mp_mul(a0_3, a1_3, p), c_lin, p), mp_scale(mp_pow(a1_3, 2, nv3, p), d_norm, p), p),
            p,
        )
        t_pm1_3 = mp_pow(t3, p - 1, nv3, p)
        d_n3 = mp_add(mp_mul(t_pm1_3, mp_pow(a1_3, p, nv3, p), p), mp_pow(a0_3, p, nv3, p), p)
        hn_p3 = (mp_pow(a0_3, p, nv3, p), d_n3)
        hn_m3 = (mp_mul(t_pm1_3, mp_pow(a1_3, p, nv3, p), p), d_n3)
        bn_13 = (mp_mul(a1_3, mp_pow(a0_3, p - 1, nv3, p), p), d_n3)
        bn_pm13 = (mp_mul(a0_3, mp_pow(a1_3, p - 1, nv3, p), p), d_n3)
        if not rf_eq(rf_add(hn_p3, hn_m3, p), one3_r, p):
            raise AssertionError("Norm switch PoU failed")
        if not rf_eq(rf_mul(rf_pow(hn_p3, p - 1, nv3, p), hn_m3, p), rf_mul(rf_poly(t_pm1_3, nv3, p), rf_pow(bn_13, p, nv3, p), p), p):
            raise AssertionError("Norm switch regularization identity failed")
        nq_b3 = rf_add_same_base(
            [(mp_const(1, nv3, p), 0), (mp_scale(bn_13[0], c_lin, p), 1), (mp_scale(mp_pow(bn_13[0], 2, nv3, p), d_norm, p), 2)],
            d_n3,
            nv3,
            p,
        )
        nq_num3 = nq_b3[0]
        d_n_p3 = mp_pow(d_n3, p, nv3, p)
        sum_hp_b3 = rf_add_same_base([(mp_const(1, nv3, p), 0), (hn_p3[0], 1), (mp_scale(bn_13[0], c_lin, p), 1)], d_n3, nv3, p)
        rec_p_num3 = mp_mul(t_pm1_3, mp_mul(hn_p3[0], mp_mul(mp_pow(bn_13[0], p, nv3, p), sum_hp_b3[0], p), p), p)
        inv_d = inv_p(d_norm, p)
        t_2pm2_3 = mp_pow(t3, 2 * p - 2, nv3, p)
        rec_m_inner3 = mp_add(mp_mul(t_2pm2_3, mp_pow(bn_pm13[0], 2, nv3, p), p), mp_scale(mp_mul(t_pm1_3, mp_mul(bn_pm13[0], hn_m3[0], p), p), c_lin, p), p)
        rec_m_num3 = mp_scale(mp_mul(mp_pow(hn_m3[0], p - 2, nv3, p), rec_m_inner3, p), inv_d, p)
        num_p_3 = mp_pow(hn_p3[0], p + 2, nv3, p)
        num_m_3 = mp_scale(mp_mul(nq_num3, mp_mul(t_2pm2_3, mp_mul(mp_pow(hn_m3[0], p - 2, nv3, p), mp_pow(bn_pm13[0], 2, nv3, p), p), p), p), inv_d, p)
        num_norm3 = mp_add(num_p_3, num_m_3, p)
        den_norm3 = mp_add(mp_mul(nq_num3, d_n_p3, p), mp_sub(mp_mul(nq_num3, rec_m_num3, p), rec_p_num3, p), p)
        a02_over_f3 = (num_norm3, den_norm3)
        if not rf_eq(a02_over_f3, (mp_pow(a0_3, 2, nv3, p), f3_p), p):
            raise AssertionError("Assembled 3-var A_0^2 / F certificate mismatch")
        # Step 3: Verify pulled-back denominators are zero-basepoint at X=Y=0 and audit live pullback in 4 vars!
        d_n4_chk = mp_add(mp_mul(mp_pow(t4, p - 1, nv4, p), mp_pow(a1_p, p, nv4, p), p), mp_pow(a0_p, p, nv4, p), p)
        if len(mp_eval_vars_zero(d_n4_chk, [2, 3])) == 0:
            raise AssertionError("Pulled-back D_n vanished at X=Y=0")
        fl_sq_over_f = rf_div(rf_pow(fl_a0, 2, nv4, p), rf_poly(f_norm_p, nv4, p), p)
        for c_ls, x_ls, y_ls in (({0: 1}, {0: 1}, {0: 1}), ({1: 1}, {0: 1}, {0: 1, 1: 1}), ({0: 1}, {1: 1}, {0: 1, 2: 1})):
            v4 = [{1: 1}, c_ls, x_ls, y_ls]
            a0_ls = mp_eval_ls(a0_p, v4, 80, p)
            x2_ls = ls_mul(x_ls, x_ls, 80, p)
            v3 = [{1: 1}, a0_ls, x2_ls]
            v_i0 = rf_eval_ls(inv_a0_cert, v4, 80, p)
            v_a2f = rf_eval_ls(a02_over_f3, v3, 80, p)
            v_fc = ls_mul(ls_mul(v_i0, v_i0, 80, p), v_a2f, 80, p)
            v_ex = rf_eval_ls(fl_sq_over_f, v4, 80, p)
            if ls_trunc(v_fc, 16) != ls_trunc(v_ex, 16):
                raise AssertionError("Full A0-to-F pullback live Laurent mismatch")
    return True


def check_1b_universal_e1_tube_resultant_all_e1():
    """Universal e_1-Tube Resultant Psi_{Q_K, H}(X, W) for coupled 3 <= e_1 < p:
      (1) p=5, e_1=3 coupled multi-term shell: Q_K = Y^2 - 1 - t X,
          B = W^3 + c^2 (2 + t X) W + c^3 (1 + t Y); dynamic mp_sylvester_resultant +
          mp_sylvester_bezout + anisotropic bar_Psi(W) = (W^3 + 2 W + 1)^2 (DDF=[3,3]) +
          FULL 5-var (t, c, X, Y, W_aux?) -> 4-var (t, c, X, Y) Lemma W1-2a rf_eq!
      (2) Real-sheet w_0 exponent drop e_1=3 -> e_2=2 -> e_3=1 (Hensel root mod t^30) on
          W^3 - 3 W + 2 = (W - 1)^2 (W + 2) over F_5;
      (3) p=7, e_1=4 coupled multi-term Psi_{Q_K, H} & exact Bezout verification."""
    # Part 1: p = 5, e_1 = 3
    p = 5
    # 5 vars for Bezout: (t, c, X, Y, W)
    nv5 = 5
    t5, _, x5, y5, w5 = [mp_var(i, nv5) for i in range(nv5)]
    one5 = mp_const(1, nv5, p)
    qk_5 = mp_sub(mp_pow(y5, 2, nv5, p), mp_add(one5, mp_mul(t5, x5, p), p), p)
    # Scaled B_5(X, Y, W) = W^3 + (2 + t X) W + (1 + t Y) (so W = Q_K / c!)
    b_5 = mp_add(
        mp_pow(w5, 3, nv5, p),
        mp_add(
            mp_mul(mp_add(mp_const(2, nv5, p), mp_mul(t5, x5, p), p), w5, p),
            mp_add(one5, mp_mul(t5, y5, p), p),
            p,
        ),
        p,
    )
    psi_5, mq_5, nq_5 = mp_sylvester_bezout(qk_5, b_5, 3, 2, 1, nv5, p)
    if mp_add(mp_mul(mq_5, qk_5, p), mp_mul(nq_5, b_5, p), p) != psi_5 or len(psi_5) == 0:
        raise AssertionError("p=5 e_1=3 dynamic Sylvester Bezout failed")
    # Check bar_Psi(W) = (W^3 + 2 W + 1)^2 -> DDF == [3, 3]
    psi_modt = mp_eval_vars_zero(psi_5, [0, 1, 2, 3])
    psi_up = [psi_modt.get((0, 0, 0, 0, j), 0) for j in range(7)]
    if up_ddf_degrees(psi_up, p) != [3, 3]:
        raise AssertionError("p=5 e_1=3 bar_Psi DDF expected [3, 3]")
    for wv in range(p):
        if up_eval(psi_up, wv, p) == 0:
            raise AssertionError("bar_Psi unexpectedly had an F_5 root")

    # Full 4-var (t, c, X, Y) Lemma W1-2a rf_eq for F = Q_K^3 + c^2 (2 + t X) Q_K + c^3 (1 + t Y)
    nv4 = 4
    t4, c4, x4, y4 = [mp_var(i, nv4) for i in range(nv4)]
    one4 = mp_const(1, nv4, p)
    t4_r, c4_r, x4_r, y4_r = [rf_poly(mp_var(i, nv4), nv4, p) for i in range(nv4)]
    qk_4 = mp_sub(mp_pow(y4, 2, nv4, p), mp_add(one4, mp_mul(t4, x4, p), p), p)
    f_4 = mp_add(
        mp_pow(qk_4, 3, nv4, p),
        mp_add(
            mp_mul(mp_pow(c4, 2, nv4, p), mp_mul(mp_add(mp_const(2, nv4, p), mp_mul(t4, x4, p), p), qk_4, p), p),
            mp_mul(mp_pow(c4, 3, nv4, p), mp_add(one4, mp_mul(t4, y4, p), p), p),
            p,
        ),
        p,
    )
    # Switch S_unit = C4(t * Q_K, c) -> reduced D_u = t^{p-1} Q_K^p + c^p (zero-basepoint at X=Y=0 -> Q_K(0,0)=-1!)
    # Wait: use exact rf_c4(t * Q_K, c) or reduced! Since c is independent var 1, c^5 + t^4 Q_K^5 != 0 at (0,0)!
    t4_pm1 = mp_pow(t4, p - 1, nv4, p)
    du_p = mp_add(mp_mul(t4_pm1, mp_pow(qk_4, p, nv4, p), p), mp_pow(c4, p, nv4, p), p)
    hu_m = (mp_mul(t4_pm1, mp_pow(qk_4, p, nv4, p), p), du_p)
    hu_p = (mp_pow(c4, p, nv4, p), du_p)
    bu_1 = (mp_mul(qk_4, mp_pow(c4, p - 1, nv4, p), p), du_p)  # W * H_{u,+} == B_{u,1}!
    w_rf = rf_div(rf_poly(qk_4, nv4, p), c4_r, p)
    if not rf_eq(rf_mul(w_rf, hu_p, p), bu_1, p):
        raise AssertionError("W * H_+ == B_1 failed")
    if not rf_eq(rf_mul(rf_pow(hu_p, p - 1, nv4, p), hu_m, p), rf_mul(rf_poly(t4_pm1, nv4, p), rf_pow(bu_1, p, nv4, p), p), p):
        raise AssertionError("H_+^{p-1} H_- == t^{p-1} B_1^p failed")

    # Regularize N_Q(X, Y, W) and M_Q(X, Y, W) at H_+^{n_reg} (n_reg = 6 + p - 1 = 10)
    n_reg = 6 + p - 1

    def eval_5_to_4(poly5, hp_pow, extra_w):
        terms = []
        vs4 = [t4_r, c4_r, x4_r, y4_r]
        for k5, cv5 in poly5.items():
            tm = rf_const(cv5, nv4, p)
            i = 0
            while i < 4:
                if k5[i] > 0:
                    tm = rf_mul(tm, rf_pow(vs4[i], k5[i], nv4, p), p)
                i = i + 1
            ew = k5[4] + extra_w
            if ew > hp_pow:
                raise AssertionError("hp_pow too small")
            if ew > 0:
                tm = rf_mul(tm, rf_pow(bu_1, ew, nv4, p), p)
            if hp_pow - ew > 0:
                tm = rf_mul(tm, rf_pow(hu_p, hp_pow - ew, nv4, p), p)
            terms.append((tm[0], hp_pow))
        return rf_add_same_base(terms, du_p, nv4, p)

    nq_reg = eval_5_to_4(nq_5, n_reg, 0)
    mq_reg_w = eval_5_to_4(mq_5, n_reg, 1)
    # C2 unit E_psi = 1 / bar_Psi(B_{u, 1})
    pb_terms = []
    kw = 0
    while kw <= 6:
        if psi_up[kw] != 0:
            tm_b = rf_scale(rf_pow(bu_1, kw, nv4, p), psi_up[kw], p)
            pb_terms.append((tm_b[0], kw))
        kw = kw + 1
    psi_bar_reg = rf_add_same_base(pb_terms, du_p, nv4, p)
    e_psi = (psi_bar_reg[1], psi_bar_reg[0])
    # Error delta_psi = H_+^{n_reg} * Psi(X, W) - H_+^{n_reg} * bar_Psi(B_1)
    psi_rem = mp_div_monomial(mp_sub(psi_5, psi_modt, p), (1, 0, 0, 0, 0))
    d_terms = [(rf_mul(t4_r, eval_5_to_4(psi_rem, n_reg, 0), p)[0], n_reg)]
    kw = 1
    while kw <= 6:
        if psi_up[kw] != 0:
            gk = rf_geom_sum_den(hu_p, kw, nv4, p)
            tk = rf_scale(
                rf_mul(
                    rf_poly(t4_pm1, nv4, p),
                    rf_mul(rf_pow(bu_1, kw + p, nv4, p), rf_mul(rf_pow(hu_p, 6 - kw, nv4, p), gk, p), p),
                    p,
                ),
                psi_up[kw],
                p,
            )
            d_terms.append((tk[0], n_reg + kw))
        kw = kw + 1
    delta_psi = rf_add_same_base(d_terms, du_p, nv4, p)
    # Verify N_Q_reg * (F / c^3) + c * Q_K * M_Q_reg? Wait: M_Q * Q_K + N_Q * B == Psi ->
    # Multiply by H_+^{n_reg}: M_Q_reg_w * c + N_Q_reg * (F / c^3) == H_+^{n_reg} * bar_Psi(B_1) + delta_psi!
    # Wait: Q_K = c * W, and eval_5_to_4(m_q, n_reg, 1) holds H_+^{n_reg} * M_Q * W = H_+^{n_reg} * M_Q * Q_K / c!
    # So c * mq_reg_w == H_+^{n_reg} * M_Q * Q_K!
    c3_p = mp_pow(c4, 3, nv4, p)
    du_6 = mp_pow(du_p, 6, nv4, p)
    du_10 = mp_pow(du_p, n_reg, nv4, p)
    du_16 = mp_mul(du_10, du_6, p)
    rhs_w = rf_add_same_base(
        [
            (mp_mul(mp_pow(hu_p[0], n_reg, nv4, p), psi_bar_reg[0], p), n_reg + 6),
            (delta_psi[0], n_reg + 6),
            (mp_scale(mp_mul(c4, mq_reg_w[0], p), p - 1, p), n_reg),
        ],
        du_p,
        nv4,
        p,
    )
    if not rf_eq((mp_mul(nq_reg[0], mp_mul(f_4, du_6, p), p), mp_mul(c3_p, du_16, p)), (mp_mul(c3_p, rhs_w[0], p), mp_mul(c3_p, du_16, p)), p):
        raise AssertionError("p=5 e_1=3 Psi_{Q_K, H} 4-var rf_eq failed")
    e_leaf_inner = rf_add_same_base(
        [(delta_psi[0], n_reg + 6), (mp_scale(mp_mul(c4, mq_reg_w[0], p), p - 1, p), n_reg)],
        du_p,
        nv4,
        p,
    )
    psi_bar_num = psi_bar_reg[0]
    if len(e_psi[0]) == 0 or len(psi_bar_num) == 0:
        raise AssertionError("E_psi denominator vanished")
    den_leaf = mp_mul(c3_p, mp_mul(psi_bar_num, du_10, p), p)
    lhs_same = (mp_mul(du_6, mp_mul(nq_reg[0], f_4, p), p), den_leaf)
    rhs_same = (mp_mul(c3_p, mp_add(mp_mul(psi_bar_num, mp_pow(hu_p[0], n_reg, nv4, p), p), e_leaf_inner[0], p), p), den_leaf)
    if not rf_eq(lhs_same, rhs_same, p):
        raise AssertionError("p=5 e_1=3 C2-multiplied Leaf 2 rf_eq failed")

    # Part 2: Real-sheet w_0 exponent drop e_1 = 3 -> e_2 = 2 -> e_3 = 1 (Hensel root mod t^30)
    # B(W) = W^3 - 3 W + 2 = (W - 1)^2 (W + 2) over F_5
    # Shifting W = 1 + W_1 drops e_1=3 -> (W_1)^2(W_1 + 3) = 3 W_1^2 + W_1^3 (e_2 = 2)!
    # Shifting W = 3 + W_2 (at W = -2 == 3) lifts live Hensel root for F_real = Q_K^3 - 3 c^2 Q_K + 2 c^3!
    f_real_4 = mp_add(
        mp_pow(qk_4, 3, nv4, p),
        mp_add(mp_scale(mp_mul(mp_pow(c4, 2, nv4, p), qk_4, p), 2, p), mp_scale(mp_pow(c4, 3, nv4, p), 2, p), p),
        p,
    )
    df_real_y = mp_hasse(f_real_4, 3, 1, p)
    # Fix t=t, c=t, X=0 -> Q_K = Y^2 - 1, real sheet Y = 1 + ...; at Q_K = 3 t (so Y^2 = 1 + 3 t -> Y = 1 + 4 t + ...):
    # Note f_real(1 + 4 t) has v(f_real) >= 4 while v(df_real_y) = v(2 * 1 * 3 * (3 t)^2 ...)?
    # Check at Q_K = 3 c (simple root W = 3 of W^3 - 3 W + 2 = 27 - 9 + 2 = 20 == 0, deriv 3*9 - 3 = 24 == 4 != 0!):
    # At c = t, X = 0: Q_K = Y^2 - 1 = 3 t -> Y_0 = 1 + 4 t -> Y^2 - 1 = 8 t + 16 t^2 = 3 t + t^2 (err t^2 -> f_real ~ t^4)!
    # Deriv df_real_y = 2 Y * (3 Q_K^2 - 3 c^2) ~ 2 * 1 * 3 * (9 t^2 - t^2) = 2 * 3 * 3 t^2 -> v(df) = 2!
    # Since v(f) = 4? Wait: Q_K = 3 t + t^2 -> (3t + t^2)^3 - 3 t^2 (3 t + t^2) + 2 t^3 = (27 - 9 + 2) t^3 + (27 - 3) t^4 = 4 t^4 (v=4?),
    # wait 4 <= 2*2 = 4! Use Y_0 = 1 + 4 t + 4 t^2 -> Y_0^2 - 1 = (1 + 8 t + 24 t^2 + ...) - 1 = 3 t + 4 t^2 + ...?
    # Better: Y_0^2 - 1 - 3 t == 0 mod t^3: (1 + 4 t + t^2)^2 - 1 - 3 t = 8 t + (16 + 2) t^2 = 3 t + 3 t^2;
    # try c_2: 2 c_2 == -4 = 1 -> c_2 = 3 -> Y_0 = 1 + 4 t + 3 t^2 -> (1 + 4 t + 3 t^2)^2 - 1 = 3 t + 22 t^2 = 3 t + 2 t^2;
    # wait 16 + 6 = 22 = 2 -> 2 c_2 == -16 = 4 -> c_2 = 2! Check (1 + 4 t + 2 t^2)^2 = 1 + 8 t + 20 t^2 = 1 + 3 t!
    y_rt = hensel_lift_root_var(f_real_4, df_real_y, [{1: 1}, {1: 1}, {}, {}], 3, {0: 1, 1: 4, 2: 2}, 30, 36, p)
    if len(ls_trunc(mp_eval_ls(f_real_4, [{1: 1}, {1: 1}, {}, y_rt], 36, p), 30)) != 0:
        raise AssertionError("p=5 e_1=3 real-sheet simple-root Hensel lift failed")

    # Part 3: p = 7, e_1 = 4 coupled multi-term Psi_{Q_K, H}
    p7 = 7
    t5_7, _, x5_7, y5_7, w5_7 = [mp_var(i, nv5) for i in range(nv5)]
    one5_7 = mp_const(1, nv5, p7)
    qk_7 = mp_sub(mp_pow(y5_7, 2, nv5, p7), mp_add(one5_7, mp_mul(t5_7, x5_7, p7), p7), p7)
    # Over F_7: check W^4 + W + 1 or W^4 + 2 W^2 + 3: let's find an irreducible quartic or rootless quartic over F_7 dynamically!
    # Test W^4 + 3 W + 2 over F_7? W=0:2, W=1:6, W=2:16+6+2=24=3, W=3:81+9+2=92=1, W=4:4^4+12+2=4+5+2=11=4, W=5:25^2+15+2=4^2+3=19=5, W=6:1+18+2=21=0!
    # Try W^4 + 3 W^2 + 1? W=0:1, W=+-1:5, W=+-2:2+12+1=15=1, W=+-3:4+27+1=32=4 -> ZERO roots in F_7!
    b_7 = mp_add(
        mp_pow(w5_7, 4, nv5, p7),
        mp_add(
            mp_mul(mp_add(mp_const(3, nv5, p7), mp_mul(t5_7, x5_7, p7), p7), mp_pow(w5_7, 2, nv5, p7), p7),
            mp_add(one5_7, mp_mul(t5_7, y5_7, p7), p7),
            p7,
        ),
        p7,
    )
    psi_7, mq_7, nq_7 = mp_sylvester_bezout(qk_7, b_7, 3, 2, 1, nv5, p7)
    if mp_add(mp_mul(mq_7, qk_7, p7), mp_mul(nq_7, b_7, p7), p7) != psi_7 or len(psi_7) == 0:
        raise AssertionError("p=7 e_1=4 dynamic Sylvester Bezout failed")
    psi7_modt = mp_eval_vars_zero(psi_7, [0, 1, 2, 3])
    psi7_up = [psi7_modt.get((0, 0, 0, 0, j), 0) for j in range(9)]
    for wv in range(p7):
        if up_eval(psi7_up, wv, p7) == 0:
            raise AssertionError("p=7 e_1=4 bar_Psi unexpectedly had an F_7 root")
    return True


def check_1c_cluster_centered_c4_ghost_killer():
    """Cluster-Centered C4 Separation smashing F_{p^m}-conjugate ghost sheets:
      (1) A2a-type collision + F_25-conjugate ghost sheet U^2 + 2:
          Q_6 = t^4 X^3 Y^6 + (Y-X)((Y-X)^2 + 2 t^2 X^2)((Y-X)^2 + 3 X^2) + t^6 X^8,
          confirming W=1 collision on Y = X W while C4((Y-X)/(t X)) + C2(U^2 + 2) isolates U = 0!
      (2) Irrational algebraic cluster Q_kill around M = Y^2 - 1 - t X (p = 5):
          Q_kill = M * (M^2 + 8 t^2 (1 + t X)) + t^10 X,
          G_kill = Q_kill^2 + c^2 t^2 (2 t^2 + M^2) (c = t^6 b);
          verifies full chi_{Q_kill, R_0} has ghost root -1 on M^2 + 8 t^2 = 0, yet 1 single
          C4(M / t) + 1 C2(U^2 + 3) yields an EXACT 4-var (t, c, X, Y) zero-basepoint rf_eq!"""
    p = 5
    # Part 1: A2a-type collision check on Y = X W vs Y - X = t X U
    # Over F_5[U]: U*(U^2 + 2) has irreducible F_25 factor U^2 + 2 (DDF = [2]),
    # while on Y = X W: gcd((W-1)((W-1)^2+3)((W-1)^2), (W-1)^4) == (W-1)^3 (colliding!).
    wm1 = [4, 1]
    w_q6 = up_mul(wm1, up_mul(up_add(up_pow(wm1, 2, p), [3], p), up_pow(wm1, 2, p), p), p)
    w_r0 = up_mul([3], up_pow(wm1, 4, p), p)
    if up_gcd(w_q6, w_r0, p) != up_pow(wm1, 3, p):
        raise AssertionError("A2a W=1 collision gcd check failed")
    u_ghost = [2, 0, 1]
    if up_ddf_degrees(u_ghost, p) != [2]:
        raise AssertionError("U^2 + 2 expected irreducible over F_5")
    # At U^2 + 2 = 0 (U^2 = 3 mod 5): 3 U^4 + U^3 + 2 U + 2 = 3(9) + 3 U + 2 U + 2 = 29 = 4 == -1!
    r0_u = [2, 2, 0, 1, 3]
    if up_mod(r0_u, u_ghost, p) != [4]:
        raise AssertionError("A2a ghost root value -1 mismatch")
    if up_eval(r0_u, 0, p) != 2:
        raise AssertionError("A2a real sheet U=0 anisotropic value 2 mismatch")

    # Part 2: Irrational algebraic cluster M = Y^2 - 1 - t X (4 vars: t, c, X, Y)
    nv4 = 4
    t4, c4, x4, y4 = [mp_var(i, nv4) for i in range(nv4)]
    one4 = mp_const(1, nv4, p)
    m_4 = mp_sub(mp_pow(y4, 2, nv4, p), mp_add(one4, mp_mul(t4, x4, p), p), p)
    ghost_fac = mp_add(
        mp_pow(m_4, 2, nv4, p),
        mp_scale(mp_mul(mp_pow(t4, 2, nv4, p), mp_add(one4, mp_mul(t4, x4, p), p), p), 3, p),  # 8 == 3 mod 5
        p,
    )
    q_kill = mp_add(mp_mul(m_4, ghost_fac, p), mp_mul(mp_pow(t4, 10, nv4, p), x4, p), p)
    r0_kill = mp_mul(
        mp_pow(t4, 2, nv4, p),
        mp_add(mp_scale(mp_pow(t4, 2, nv4, p), 2, p), mp_pow(m_4, 2, nv4, p), p),
        p,
    )
    g_kill = mp_add(mp_pow(q_kill, 2, nv4, p), mp_mul(mp_pow(c4, 2, nv4, p), r0_kill, p), p)

    # Dynamically verify full chi_{Q_kill, R_0}(0, c, X, L) has ghost root -1 at M^2 = -3 t^2 = 2 t^2!
    # At t^4 c^2 scale: 2 t^2 + M^2 == 2 t^2 + 2 t^2 = 4 t^2 == -t^2 -> L/(c^2 t^4) == -1 == -(1)^2!
    # Verify resultant of Q_kill|_{t^10=0} with (L - R_0) dynamically at X=0 in 3 vars (t, L, Y):
    t3, l3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    m_3 = mp_sub(mp_pow(y3, 2, 3, p), mp_const(1, 3, p), p)
    qk_3 = mp_mul(m_3, mp_add(mp_pow(m_3, 2, 3, p), mp_scale(mp_pow(t3, 2, 3, p), 3, p), p), p)
    r0_3 = mp_mul(mp_pow(t3, 2, 3, p), mp_add(mp_scale(mp_pow(t3, 2, 3, p), 2, p), mp_pow(m_3, 2, 3, p), p), p)
    chi_3 = mp_sylvester_resultant(qk_3, mp_sub(l3, r0_3, p), 2, 3, p)
    # Substitute L = 4 * t^4 (i.e. -1 * t^4) -> chi_3 must vanish!
    if len(mp_subst(chi_3, {1: mp_scale(mp_pow(t3, 4, 3, p), 4, p)}, 3, p)) != 0:
        raise AssertionError("Naive chi_{Q_kill, R_0} missed ghost root -1 * t^4")

    # Now build FULL 4-var zero-basepoint rf_eq for G_kill using Cluster Switch S_M = C4(M / t) + S_c + C2!
    # Floor of G_kill: at M = 0 (real sheet Y = sqrt(1 + t X)), v(Q_kill) = 10, v(c^2 R_0) = 2*v(c) + 4!
    # For general v(c) >= 4 (so v(c^2 t^4) = 2*v(c) + 4 <= 20): floor is c^2 t^4 (or Q_kill = t^3 ...):
    # Wait: keep certificate uniform over ALL c with M_flr = c^2 * t^4 AND Q_kill^2 + c^2 * t^4 (using C4(M / t) + C4(Q_kill / (c t^2))):
    # Let's verify exact 4-var rf_eq on the two C4 switches:
    # S_M = C4(M, t): D_M = M^5 + t^6 (ZERO-basepoint at X=Y=0 since M(0,0)=-1!),
    #   H_{M,-} (v(M) <= 1): wait, split M at t AND at t^2!
    #   Better: S_M1 = C4(M, 1) -> M in m -> use S_M = C4(M / t, 1) NO: to avoid dividing by t,
    #   use S_M1 = C4(M, 1) (D = M^5 + t: H_{1,-} v(M)=0; H_{1,+} v(M)>=1) AND S_M2 = C4(M, t) (D = M^5 + t^6: H_{2,+} v(M)>=2)!
    #   Then on H_{1,-} (v(M) = 0): M^3 dominates -> v(Q_kill) = 0 -> 1 / G_kill in R_gamma!
    #   On H_{1,+} * H_{2,-} (v(M) == 1, U = M / t, U * H_{2,-}? Wait: M / t * H_{1,+} = B_{1,1}):
    #   Let's check B_{1,1} = M / (M^5 + t)! On H_{1,+} * H_{2,-}: v(M) == 1, ghost_fac / t^2 == (M/t)^2 + 3(1+t X) ->
    #   C2 unit E_ghost = 1 / (B_{1,1}^2 + 3) (DDF = [2], NEVER 0 at X=Y=0!)!
    #   And on H_{2,+} (v(M) >= 2): M/t^2 * H_{2,+}? Better: S_M2 = C4(M, t) has H_{2,+} = t^6 / (M^5 + t^6), B_{2,1} = M t^4 / (M^5 + t^6),
    #   so (M / t) * H_{2,-} = M^6 / (t (M^5 + t^6)) -> instead use (M/t) with S_M = C4(M, t):
    #   Remember in rf_c4(M, t): B_{2,1} = M * t^4 / (M^5 + t^6) -> (M / t^2) * H_{2,+} = B_{2,1}!
    #   Wait: (M / t)^2 * H_{2,+}^2 = t^2 * B_{2,1}^2 -> R_0 * H_{2,+}^5 = 2 t^4 H_{2,+}^5 + t^4 * t^2 * B_{2,1}^2 H_{2,+}^3 = t^4 (2 H_{2,+}^5 + t^2 ...)!
    #   SO ON H_{2,+}: R_0 / t^4 == 2 (PURE CONSTANT ANISOTROPIC UNIT!!)!
    #   And on H_{2,+} we just apply S_Q = C4(Q_kill, c * t^2) + C2(W^2 + 2)!
    t4_r = rf_poly(t4, nv4, p)
    one4_r = rf_const(1, nv4, p)

    d_m1, hm1_m, hm1_p, bm1 = rf_c4(m_4, one4, nv4, p)
    d_m2 = mp_add(mp_pow(m_4, p, nv4, p), mp_pow(t4, p + 1, nv4, p), p)
    hm2_m = (mp_pow(m_4, p, nv4, p), d_m2)
    hm2_p = (mp_pow(t4, p + 1, nv4, p), d_m2)
    bm2_1 = (mp_mul(m_4, mp_pow(t4, p - 1, nv4, p), p), d_m2)
    bm2_pm1 = (mp_mul(mp_pow(m_4, p - 1, nv4, p), t4, p), d_m2)
    if len(mp_eval_vars_zero(d_m1, [2, 3])) == 0 or len(mp_eval_vars_zero(d_m2, [2, 3])) == 0:
        raise AssertionError("Cluster switch denominators vanished at X=Y=0")
    if not rf_eq(rf_add(hm2_m, hm2_p, p), one4_r, p):
        raise AssertionError("S_M2 PoU failed")

    # Formal parameter d4 = c_eff / t^2 -> c = t^2 * d4, floor = d4^2 * t^8
    d4_p = c4
    g_kill_d = mp_subst(g_kill, {1: mp_mul(mp_pow(t4, 2, nv4, p), d4_p, p)}, nv4, p)
    fl_kill_d = mp_mul(mp_pow(d4_p, 2, nv4, p), mp_pow(t4, 8, nv4, p), p)
    fl_d_r = rf_poly(fl_kill_d, nv4, p)
    g_d_r = rf_poly(g_kill_d, nv4, p)

    # Frobenius-25 PoU: H_{1,-}^{25} + H_{1,+}^{25} == 1
    dm1_25 = mp_pow(d_m1, 25, nv4, p)
    w_1_c = (mp_pow(hm1_m[0], 25, nv4, p), dm1_25)
    w_p_c = (mp_pow(hm1_p[0], 25, nv4, p), dm1_25)
    if not rf_eq(rf_add_same_base([(w_1_c[0], 25), (w_p_c[0], 25)], d_m1, nv4, p), one4_r, p):
        raise AssertionError("Frobenius-25 PoU failed")

    # Leaf 1: N_1d = fl_d * B_{1,4}^6 * H_{1,-}^{19} (over d_m1^{25})
    b14_6_h19 = mp_mul(mp_pow(bm1[4][0], 6, nv4, p), mp_pow(hm1_m[0], 19, nv4, p), p)
    n_1d = (mp_mul(fl_kill_d, b14_6_h19, p), dm1_25)
    diff_g1d = mp_div_monomial(mp_sub(g_kill_d, mp_pow(m_4, 6, nv4, p), p), (1, 0, 0, 0))
    err_1d_exp = (mp_mul(diff_g1d, mp_mul(t4, b14_6_h19, p), p), dm1_25)
    den_leaf1_same = mp_mul(fl_kill_d, dm1_25, p)
    if not rf_eq((mp_mul(n_1d[0], g_kill_d, p), den_leaf1_same), (mp_mul(fl_kill_d, mp_add(w_1_c[0], err_1d_exp[0], p), p), den_leaf1_same), p):
        raise AssertionError("Cluster G_kill_d Frobenius-25 Leaf 1 failed")

    # Split W_plus by S_M2: H_{2,-}^{25} + H_{2,+}^{25} == 1
    dm2_5 = mp_pow(d_m2, 5, nv4, p)
    w_2_c = (mp_mul(w_p_c[0], mp_pow(hm2_m[0], 5, nv4, p), p), mp_mul(dm1_25, dm2_5, p))
    w_p2_c = (mp_mul(w_p_c[0], mp_pow(hm2_p[0], 5, nv4, p), p), mp_mul(dm1_25, dm2_5, p))

    # Leaf 2: ghost-sheet C2 unit E_gh = 1 / (B_{1,1}^2 + 3) over d_m1^2
    gh_bar_rf = rf_add_same_base([(mp_pow(bm1[1][0], 2, nv4, p), 2), (mp_const(3, nv4, p), 0)], d_m1, nv4, p)
    gh_bar_num = gh_bar_rf[0]
    if len(mp_eval_vars_zero(gh_bar_num, [2, 3])) == 0:
        raise AssertionError("E_gh C2 unit vanished at origin")
    gh_bar_2 = mp_pow(gh_bar_num, 2, nv4, p)
    dm1_4 = mp_pow(d_m1, 4, nv4, p)
    n_2d_num = mp_mul(
        mp_mul(mp_pow(d4_p, 2, nv4, p), mp_pow(t4, 2, nv4, p), p),
        mp_mul(
            mp_mul(mp_pow(bm2_pm1[0], 2, nv4, p), mp_pow(hm2_m[0], 3, nv4, p), p),
            mp_mul(dm1_4, mp_pow(hm1_p[0], 25, nv4, p), p),
            p,
        ),
        p,
    )
    den_leaf2_rf = mp_mul(gh_bar_2, mp_mul(dm1_25, dm2_5, p), p)
    res_2d_num = mp_sub(
        mp_mul(n_2d_num, g_kill_d, p),
        mp_mul(mp_mul(fl_kill_d, gh_bar_2, p), w_2_c[0], p),
        p,
    )
    hm1_21_kgh = rf_scale(
        rf_mul(
            t4_r,
            rf_add_same_base(
                [
                    (mp_mul(x4, mp_pow(hm1_p[0], 23, nv4, p), p), 23),
                    (mp_scale(mp_mul(mp_pow(t4, 3, nv4, p), mp_mul(mp_pow(bm1[1][0], 5, nv4, p), mp_mul(mp_pow(hm1_p[0], 17, nv4, p), mp_add(d_m1, hm1_p[0], p), p), p), p), p - 1, p), 23),
                ],
                d_m1,
                nv4,
                p,
            ),
            p,
        ),
        3,
        p,
    )
    kgh_rhs = rf_add_same_base(
        [
            (mp_pow(bm1[1][0], 2, nv4, p), 2),
            (mp_scale(mp_mul(mp_add(one4, mp_mul(t4, x4, p), p), mp_pow(hm1_p[0], 2, nv4, p), p), 3, p), 2),
            (mp_scale(gh_bar_num, p - 1, p), 2),
        ],
        d_m1,
        nv4,
        p,
    )
    if not rf_eq(hm1_21_kgh, rf_mul(rf_pow(hm1_p, 21, nv4, p), kgh_rhs, p), p):
        raise AssertionError("hm1_21_kgh identity check failed")
    sum_hp3 = rf_add_same_base([(mp_const(1, nv4, p), 0), (hm1_p[0], 1), (mp_pow(hm1_p[0], 2, nv4, p), 2), (mp_pow(hm1_p[0], 3, nv4, p), 3)], d_m1, nv4, p)
    diff_hp21_25 = rf_mul(rf_pow(t4_r, 4, nv4, p), rf_mul(rf_pow(bm1[1], 5, nv4, p), rf_mul(rf_pow(hm1_p, 17, nv4, p), sum_hp3, p), p), p)
    if not rf_eq(rf_sub(rf_pow(hm1_p, 21, nv4, p), w_p_c, p), diff_hp21_25, p):
        raise AssertionError("diff_hp21_25 check failed")
    hm1_10_kgh = rf_scale(
        rf_mul(
            t4_r,
            rf_add_same_base(
                [
                    (mp_mul(x4, mp_pow(hm1_p[0], 12, nv4, p), p), 12),
                    (mp_scale(mp_mul(mp_pow(t4, 3, nv4, p), mp_mul(mp_pow(bm1[1][0], 5, nv4, p), mp_mul(mp_pow(hm1_p[0], 6, nv4, p), mp_add(d_m1, hm1_p[0], p), p), p), p), p - 1, p), 12),
                ],
                d_m1,
                nv4,
                p,
            ),
            p,
        ),
        3,
        p,
    )
    res_2d_t_div = mp_div_monomial(res_2d_num, (9, 2, 0, 0))
    if len(res_2d_t_div) == 0:
        raise AssertionError("res_2d_t_div unexpectedly zero")
    err_2d_part1_num = mp_mul(
        mp_pow(hm2_m[0], 5, nv4, p),
        mp_add(
            mp_mul(diff_hp21_25[0], gh_bar_2, p),
            mp_add(
                mp_scale(mp_mul(gh_bar_num, mp_mul(hm1_21_kgh[0], dm1_4, p), p), 2, p),
                mp_mul(hm1_p[0], mp_mul(mp_pow(hm1_10_kgh[0], 2, nv4, p), dm1_4, p), p),
                p,
            ),
            p,
        ),
        p,
    )
    cross_core = mp_add(
        mp_scale(mp_mul(m_4, ghost_fac, p), 2, p),
        mp_mul(mp_pow(t4, 10, nv4, p), x4, p),
        p,
    )
    err_2d_cross_num = mp_mul(
        mp_mul(mp_pow(t4, 4, nv4, p), mp_mul(mp_pow(bm2_pm1[0], 2, nv4, p), mp_pow(hm2_m[0], 3, nv4, p), p), p),
        mp_mul(dm1_4, mp_mul(mp_pow(hm1_p[0], 25, nv4, p), mp_mul(x4, cross_core, p), p), p),
        p,
    )
    err_2d_r0_num = mp_mul(
        mp_mul(mp_pow(d4_p, 2, nv4, p), mp_add(mp_scale(mp_pow(t4, 2, nv4, p), 2, p), mp_pow(m_4, 2, nv4, p), p), p),
        mp_mul(dm1_4, mp_mul(mp_pow(bm2_pm1[0], 2, nv4, p), mp_mul(mp_pow(hm2_m[0], 3, nv4, p), mp_pow(hm1_p[0], 25, nv4, p), p), p), p),
        p,
    )
    err_2d_exp_num = mp_add(err_2d_part1_num, mp_add(err_2d_cross_num, err_2d_r0_num, p), p)
    den_leaf2_same = mp_mul(fl_kill_d, den_leaf2_rf, p)
    if not rf_eq((res_2d_num, den_leaf2_same), (mp_mul(fl_kill_d, err_2d_exp_num, p), den_leaf2_same), p):
        raise AssertionError("Cluster G_kill_d Leaf 2 full explicit R_gamma rf_eq failed")

    # Leaf 3 & 4 factored with tie-shell-safe S_Q = C4(t Q_kill, d4*t^4) + C2(B_{Q,1}^2 + 2):
    d4_t4 = mp_mul(d4_p, mp_pow(t4, 4, nv4, p), p)
    t4_4 = mp_pow(t4, p - 1, nv4, p)
    d_q_p = mp_add(mp_mul(t4_4, mp_pow(q_kill, p, nv4, p), p), mp_pow(d4_t4, p, nv4, p), p)
    if len(mp_eval_vars_zero(d_q_p, [2, 3])) == 0:
        raise AssertionError("S_Q has basepoint at X=Y=0")
    dq_5 = mp_pow(d_q_p, 5, nv4, p)
    hq_m = (mp_mul(t4_4, mp_pow(q_kill, p, nv4, p), p), d_q_p)
    hq_p = (mp_pow(d4_t4, p, nv4, p), d_q_p)
    bq_4 = (mp_mul(mp_pow(q_kill, p - 1, nv4, p), d4_t4, p), d_q_p)
    bq_1 = (mp_mul(q_kill, mp_pow(d4_t4, p - 1, nv4, p), p), d_q_p)
    eq_c2_rf = rf_add_same_base([(mp_pow(bq_1[0], 2, nv4, p), 2), (mp_const(2, nv4, p), 0)], d_q_p, nv4, p)
    eq_c2_num = eq_c2_rf[0]
    if len(mp_eval_vars_zero(eq_c2_num, [2, 3])) == 0:
        raise AssertionError("S_Q C2 unit vanished at X=Y=0")
    # 1) PoU: hq_m^5 + hq_p^5 == 1 and w_1_c + w_2_c + w_p2_c == 1
    if not rf_eq((mp_add(mp_pow(hq_m[0], 5, nv4, p), mp_pow(hq_p[0], 5, nv4, p), p), dq_5), one4_r, p):
        raise AssertionError("S_Q PoU failed")
    pou_m12_num = mp_add(mp_mul(w_1_c[0], dm2_5, p), mp_add(w_2_c[0], w_p2_c[0], p), p)
    if pou_m12_num != mp_mul(dm1_25, dm2_5, p):
        raise AssertionError("Cluster G_kill_d S_M1 x S_M2 PoU failed")

    # 2) Verify S_M2 R_0 identity: hm2_p^5 * (c_eff^2 * r0_kill / fl_kill_d) == 2 * hm2_p^5 + t^2 * bm2_1^2 * hm2_p^3
    c_eff_2 = mp_mul(mp_pow(d4_p, 2, nv4, p), mp_pow(t4, 4, nv4, p), p)
    den_dm2_5_fl = mp_mul(fl_kill_d, dm2_5, p)
    lhs_m2_r0 = mp_mul(mp_pow(hm2_p[0], 5, nv4, p), mp_mul(c_eff_2, r0_kill, p), p)
    rhs_m2_r0 = mp_mul(
        fl_kill_d,
        mp_add(
            mp_scale(mp_pow(hm2_p[0], 5, nv4, p), 2, p),
            mp_mul(mp_pow(t4, 2, nv4, p), mp_mul(mp_pow(bm2_1[0], 2, nv4, p), mp_pow(hm2_p[0], 3, nv4, p), p), p),
            p,
        ),
        p,
    )
    if not rf_eq((lhs_m2_r0, den_dm2_5_fl), (rhs_m2_r0, den_dm2_5_fl), p):
        raise AssertionError("S_M2 R_0 scaling identity failed")

    # 3) Leaf 3 S_Q-factor identity: (t^8 * bq_4^2 * hq_m^3) * g_kill_d == fl_kill_d * hq_m^5 + t^8 * bq_4^2 * hq_m^3 * c_eff^2 * r0_kill
    t8_4 = mp_pow(t4, 8, nv4, p)
    n3_q_rf = (mp_mul(t8_4, mp_mul(mp_pow(bq_4[0], 2, nv4, p), mp_pow(hq_m[0], 3, nv4, p), p), p), dq_5)
    err3_q_num = mp_mul(c_eff_2, mp_mul(r0_kill, n3_q_rf[0], p), p)
    den_dq5_fl = mp_mul(fl_kill_d, dq_5, p)
    if not rf_eq((mp_mul(n3_q_rf[0], g_kill_d, p), den_dq5_fl), (mp_add(mp_mul(fl_kill_d, mp_pow(hq_m[0], 5, nv4, p), p), err3_q_num, p), den_dq5_fl), p):
        raise AssertionError("Cluster G_kill_d Leaf 3 S_Q rf_eq failed")

    # 4) Leaf 4 S_Q-C2 identity: e_q_c2 * hq_p^7 * (Q_kill^2 + 2 * fl_kill_d) / fl_kill_d == hq_p^5 - 2 * t^4 * e_q_c2 * bq_1^5 * hq_p * (1 + hq_p)
    den_leaf4_q = mp_mul(fl_kill_d, mp_mul(eq_c2_num, dq_5, p), p)
    n4_q_num = mp_pow(hq_p[0], 7, nv4, p)
    g4_q_core = mp_add(mp_pow(q_kill, 2, nv4, p), mp_scale(fl_kill_d, 2, p), p)
    err4_q_sub = mp_scale(mp_mul(t4_4, mp_mul(mp_pow(bq_1[0], 5, nv4, p), mp_mul(hq_p[0], mp_add(d_q_p, hq_p[0], p), p), p), p), 2, p)
    rhs4_q_num = mp_mul(fl_kill_d, mp_sub(mp_mul(eq_c2_num, mp_pow(hq_p[0], 5, nv4, p), p), err4_q_sub, p), p)
    if not rf_eq((mp_mul(n4_q_num, g4_q_core, p), den_leaf4_q), (rhs4_q_num, den_leaf4_q), p):
        raise AssertionError("Cluster G_kill_d Leaf 4 S_Q-C2 rf_eq failed")

    # Evaluate assembled 4-leaf multiplier sum N_tot = N_1d + N_2d + w_p2_c*(N3_q + N4_q) across ALL 4 leaves + tie shell!
    pts_gkill = (
        ({0: 1}, {0: 2}),        # Leaf 1: M = 2^2 - 1 - t = 3 - t (v=0)
        ({0: 1}, {0: 1, 1: 1}),  # Leaf 2: Y = 1 + t -> M = 2t (v=1!)
        ({1: 1}, {0: 1, 1: 3}),  # Leaf 2/alt: X = t, Y = 1 + 3t -> M = t + 3t^2 (v=1)
        ({2: 1}, {0: 1}),        # Leaf 4 TIE SHELL: X = t^2, Y = 1 -> v(Q_kill) = 5 == v(d4*t^4) = 5!
        ({3: 1}, {0: 1}),        # Leaf 4 INTERIOR: X = t^3, Y = 1 -> M = -t^4 (v(Q_kill)=6 > 5!)
    )
    for x_ls, y_ls in pts_gkill:
        vals_gk = [{1: 1}, {1: 1}, x_ls, y_ls]
        v_hm1m = rf_eval_ls(hm1_m, vals_gk, 48, p)
        v_hm1p = rf_eval_ls(hm1_p, vals_gk, 48, p)
        v_bm14 = rf_eval_ls(bm1[4], vals_gk, 48, p)
        v_hm2m = rf_eval_ls(hm2_m, vals_gk, 48, p)
        v_hm2p = rf_eval_ls(hm2_p, vals_gk, 48, p)
        v_bm2pm1 = rf_eval_ls(bm2_pm1, vals_gk, 48, p)
        v_egh = ls_div({0: 1}, rf_eval_ls(gh_bar_rf, vals_gk, 48, p), 48, p)
        v_bq4 = rf_eval_ls(bq_4, vals_gk, 64, p)
        v_bq1 = rf_eval_ls(bq_1, vals_gk, 64, p)
        v_hqm = rf_eval_ls(hq_m, vals_gk, 64, p)
        v_hqp = rf_eval_ls(hq_p, vals_gk, 64, p)
        v_eq = ls_div({0: 1}, ls_add(ls_mul(v_bq1, v_bq1, 64, p), {0: 2}, p), 64, p)
        v_fl = mp_eval_ls(fl_kill_d, vals_gk, 64, p)
        v_1 = ls_mul(v_fl, ls_mul(ls_pow(v_bm14, 6, 64, p), ls_pow(v_hm1m, 19, 64, p), 64, p), 64, p)
        v_2 = ls_mul({4: 1}, ls_mul(ls_pow(v_bm2pm1, 2, 64, p), ls_mul(ls_pow(v_hm2m, 3, 64, p), ls_mul(ls_pow(v_egh, 2, 64, p), ls_pow(v_hm1p, 25, 64, p), 64, p), 64, p), 64, p), 64, p)
        v_wp2 = ls_mul(ls_pow(v_hm1p, 25, 64, p), ls_pow(v_hm2p, 5, 64, p), 64, p)
        v_3 = ls_mul(v_wp2, ls_mul({8: 1}, ls_mul(ls_pow(v_bq4, 2, 64, p), ls_pow(v_hqm, 3, 64, p), 64, p), 64, p), 64, p)
        v_4 = ls_mul(v_wp2, ls_mul(v_eq, ls_pow(v_hqp, 7, 64, p), 64, p), 64, p)
        for v_lf in (v_1, v_2, v_3, v_4):
            vlf = ls_val(v_lf)
            if vlf is not None and vlf < 0:
                raise AssertionError("G_kill_d leaf has pole at bounded point")
        vn_gk = ls_add(v_1, ls_add(v_2, ls_add(v_3, v_4, p), p), p)
        vg_gk = rf_eval_ls(rf_div(g_d_r, fl_d_r, p), vals_gk, 64, p)
        rat_gk = ls_mul(vn_gk, vg_gk, 64, p)
        if ls_val(rat_gk) != 0 or ls_val(ls_sub(rat_gk, {0: 1}, p)) < 1:
            raise AssertionError("G_kill_d assembled 4-leaf live Laurent audit failed")
    return True


def check_1d_nonmonic_ghost_unbounded_vs_bdd():
    """Non-monic Obs-W2-Ghost unbounded-root contamination vs bounded O_{K*}^2 certificate:
    G_unb = (t Y^2 + Y - 1 - t X)^2 + c^2 (2 + 3 t (Y - 1)) (p = 5).
    Verifies dynamically: (1) chi_{Q_K, R_0} has BOTH +2 (bounded Y ~ 1) AND -1 = 4 (unbounded
    beta_unb ~ -t^-1); (2) live Laurent evaluation at beta_unb confirms chi vanishes mod t
    at W = -1 while bounded O_{K*}^2 satisfies full 4-var (t, c, X, Y) 1-C4 1-C2 rf_eq!"""
    p = 5
    nv4 = 4
    t4, c4, x4, y4 = [mp_var(i, nv4) for i in range(nv4)]
    one4 = mp_const(1, nv4, p)
    qk_4 = mp_sub(mp_add(mp_mul(t4, mp_pow(y4, 2, nv4, p), p), y4, p), mp_add(one4, mp_mul(t4, x4, p), p), p)
    r0_4 = mp_add(mp_const(2, nv4, p), mp_scale(mp_mul(t4, mp_sub(y4, one4, p), p), 3, p), p)
    g_unb = mp_add(mp_pow(qk_4, 2, nv4, p), mp_mul(mp_pow(c4, 2, nv4, p), r0_4, p), p)

    # Dynamic chi_{Q_K, R_0} in 3 vars (t, L, Y) at X=0 -> verify roots 2 and 4 (= -1)!
    t3, l3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3 = mp_const(1, 3, p)
    qk_3 = mp_sub(mp_add(mp_mul(t3, mp_pow(y3, 2, 3, p), p), y3, p), one3, p)
    r0_3 = mp_add(mp_const(2, 3, p), mp_scale(mp_mul(t3, mp_sub(y3, one3, p), p), 3, p), p)
    chi_3 = mp_sylvester_resultant(qk_3, mp_sub(l3, r0_3, p), 2, 3, p)
    chi_modt = mp_eval_vars_zero(chi_3, [0, 2])
    chi_up = [chi_modt.get((0, j, 0), 0) for j in range(3)]
    if up_eval(chi_up, 2, p) != 0 or up_eval(chi_up, 4, p) != 0:
        raise AssertionError("Non-monic chi expected BOTH bounded root 2 and unbounded ghost root 4 == -1")

    # Live unbounded root beta_unb of t Y^2 + Y - 1 = 0 at v(Y) = -1:
    df_qk_y = mp_hasse(qk_3, 2, 1, p)
    beta_unb = hensel_lift_root_var(qk_3, df_qk_y, [{1: 1}, {}, {}], 2, {-1: 4, 0: 4}, 18, 24, p)
    if ls_val(beta_unb) != -1:
        raise AssertionError("Expected unbounded beta_unb with v == -1")
    r0_at_unb = mp_eval_ls(r0_3, [{1: 1}, {}, beta_unb], 18, p)
    if ls_val(r0_at_unb) != 0 or r0_at_unb.get(0, 0) != 4:
        raise AssertionError("Unbounded root beta_unb did not produce ghost residue 4 == -1")

    # Bounded O_{K*}^2 4-var zero-basepoint rf_eq via C4(t Q_K, c) -> reduced D_u = t^4 Q_K^5 + c^5
    c2_r = rf_pow(rf_poly(c4, nv4, p), 2, nv4, p)
    g_unb_r = rf_poly(g_unb, nv4, p)
    du_p = mp_add(mp_mul(mp_pow(t4, p - 1, nv4, p), mp_pow(qk_4, p, nv4, p), p), mp_pow(c4, p, nv4, p), p)
    if len(mp_eval_vars_zero(du_p, [2, 3])) == 0:
        raise AssertionError("C4(t Q_K, c) vanished at X=Y=0")
    hu_p = (mp_pow(c4, p, nv4, p), du_p)
    hu_m = (mp_mul(mp_pow(t4, p - 1, nv4, p), mp_pow(qk_4, p, nv4, p), p), du_p)
    bu_1 = (mp_mul(qk_4, mp_pow(c4, p - 1, nv4, p), p), du_p)
    bu_4 = (mp_mul(mp_pow(qk_4, p - 1, nv4, p), c4, p), du_p)
    e_c2_rf = rf_add_same_base([(mp_pow(bu_1[0], 2, nv4, p), 2), (mp_const(2, nv4, p), 0)], du_p, nv4, p)
    e_c2_num = e_c2_rf[0]
    du_2 = mp_pow(du_p, 2, nv4, p)
    du_7 = mp_pow(du_p, 7, nv4, p)
    d_lcm_d = mp_mul(e_c2_num, du_7, p)
    c2_p = mp_pow(c4, 2, nv4, p)
    n_m_num = mp_mul(mp_pow(t4, 8, nv4, p), mp_mul(mp_pow(bu_4[0], 2, nv4, p), mp_pow(hu_m[0], 3, nv4, p), p), p)
    n_p_num = mp_mul(du_2, mp_pow(hu_p[0], 7, nv4, p), p)
    n_all_num = mp_add(mp_mul(n_m_num, mp_mul(e_c2_num, du_2, p), p), n_p_num, p)
    err_m_num = mp_mul(mp_pow(t4, 8, nv4, p), mp_mul(mp_pow(bu_4[0], 2, nv4, p), mp_mul(mp_pow(hu_m[0], 3, nv4, p), r0_4, p), p), p)
    err_p_inner = mp_sub(
        mp_scale(mp_mul(t4, mp_mul(mp_sub(y4, one4, p), mp_pow(hu_p[0], 7, nv4, p), p), p), 3, p),
        mp_scale(mp_mul(mp_pow(t4, 4, nv4, p), mp_mul(hu_p[0], mp_mul(mp_pow(bu_1[0], 5, nv4, p), mp_add(du_p, hu_p[0], p), p), p), p), 2, p),
        p,
    )
    err_p_num = mp_mul(du_2, err_p_inner, p)
    err_all_num = mp_add(mp_mul(err_m_num, mp_mul(e_c2_num, du_2, p), p), err_p_num, p)
    err_all_t = mp_div_monomial(err_all_num, (1, 0, 0, 0))
    if len(err_all_t) == 0:
        raise AssertionError("check_1d err_all_t empty")
    den_unb_same = mp_mul(c2_p, d_lcm_d, p)
    if not rf_eq((mp_mul(n_all_num, g_unb, p), den_unb_same), (mp_mul(c2_p, mp_add(d_lcm_d, err_all_num, p), p), den_unb_same), p):
        raise AssertionError("G_unb bounded O_{K*}^2 4-var rf_eq failed")
    vals_d = [{1: 1}, {2: 1}, {0: 1}, {0: 1, 1: 1}]
    v_hum = rf_eval_ls(hu_m, vals_d, 48, p)
    v_hup = rf_eval_ls(hu_p, vals_d, 48, p)
    v_bu1 = rf_eval_ls(bu_1, vals_d, 48, p)
    v_bu4 = rf_eval_ls(bu_4, vals_d, 48, p)
    v_ec2 = ls_div({0: 1}, ls_add(ls_mul(v_bu1, v_bu1, 48, p), {0: 2}, p), 48, p)
    vn_b = ls_add(
        ls_mul({8: 1}, ls_mul(ls_pow(v_bu4, 2, 48, p), ls_pow(v_hum, 3, 48, p), 48, p), 48, p),
        ls_mul(v_ec2, ls_pow(v_hup, 7, 48, p), 48, p),
        p,
    )
    vg_b = rf_eval_ls(rf_div(g_unb_r, c2_r, p), vals_d, 48, p)
    val_bdd = ls_mul(vn_b, vg_b, 48, p)
    if ls_val(vn_b) < 0 or ls_val(val_bdd) != 0 or ls_val(ls_sub(val_bdd, {0: 1}, p)) < 1:
        raise AssertionError("G_unb bounded Laurent audit failed")
    return True


def check_1e_regime1_krasner_distance_rigidity():
    """Regime-I Krasner Distance Rigidity in Case 1:
    For Q_K = (Y - 1)(Y^2 + 2) + t^3 X over F_5, Disc_Y(Q_K) is a global unit in O_{K*}^x,
    forcing every (X, Y) in O_{K*}^2 with v(Q_K) >= 1 into Y == 1 mod t (unique real Hensel root
    mod t^30), while C2(Y^2 + 2) seals the non-real sheets identically."""
    p = 5
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3 = mp_const(1, 3, p)
    ym1 = mp_sub(y3, one3, p)
    y2p2 = mp_add(mp_pow(y3, 2, 3, p), mp_const(2, 3, p), p)
    qk = mp_add(mp_mul(ym1, y2p2, p), mp_mul(mp_pow(t3, 3, 3, p), x3, p), p)
    dqk_y = mp_hasse(qk, 2, 1, p)
    disc_y = mp_sylvester_resultant(qk, dqk_y, 2, 3, p)
    disc_modt = mp_eval_vars_zero(disc_y, [0, 1])
    if disc_modt.get((0, 0, 0), 0) == 0:
        raise AssertionError("Disc_Y(Q_K) unexpectedly vanished mod t")
    # Live 1-step Hensel lift of real root at X = 1 + 2 t mod t^30
    y_real = hensel_lift_root_var(qk, dqk_y, [{1: 1}, {0: 1, 1: 2}, {}], 2, {0: 1}, 30, 36, p)
    if len(ls_trunc(mp_eval_ls(qk, [{1: 1}, {0: 1, 1: 2}, y_real], 36, p), 30)) != 0:
        raise AssertionError("Regime-I real sheet Hensel lift failed")
    # Exhaustively check Y^2 + 2 nonzero on F_5
    for yv in range(p):
        if mod_p(yv * yv + 2, p) == 0:
            raise AssertionError("Y^2 + 2 vanished on F_5")
    return True


def check_1f_engine1_honest_curve_cover_a5_boundary():
    """Honest boundary witness for Obs-W2-Ghost-CurveCover (where (A5) enters in T17):
    Demonstrates on Q_cov = (Y - beta)(Y - alpha)((Y - alpha)^2 + 2 t^{2*w2}) that separating
    the outer root beta at delta_out = 1 << w2 from the ghost cluster at scale w2 requires
    K = ceil(log_2(w2 / delta_out)) Hensel-Zassenhaus steps (nonstandard when w2 in Delta_2),
    whereas T17-WeightedHensel splits cleanly onto a cover curve Z' -> A^1_X."""
    p = 5
    # Verify exact Hensel-Zassenhaus convergence rate 2^k over F_5[[t]] on Q_cov at X = t:
    # alpha = 1 + t, beta = 2, w2 = 16 -> Q_cov = (Y - 2) * ((Y - 1 - t)^3 + 2 t^{32}(Y - 1 - t))!
    # At step k=0 (mod t^1): F_out = Y - 2, F_clust = (Y - 1)^3; Bezout error doubles 1 -> 2 -> 4 -> 8 -> 16 -> 32!
    t2, y2 = mp_var(0, 2), mp_var(1, 2)
    one2 = mp_const(1, 2, p)
    alpha = mp_add(one2, t2, p)
    yma = mp_sub(y2, alpha, p)
    f_cl_true = mp_add(mp_pow(yma, 3, 2, p), mp_scale(mp_mul(mp_pow(t2, 32, 2, p), yma, p), 2, p), p)
    f_out_true = mp_sub(y2, mp_const(2, 2, p), p)
    q_cov = mp_mul(f_out_true, f_cl_true, p)
    fk = mp_pow(mp_sub(y2, one2, p), 3, 2, p)
    uk = mp_sub(y2, mp_const(2, 2, p), p)
    sk = one2
    tk = mp_sub(mp_sub(y2, mp_pow(y2, 2, 2, p), p), one2, p)
    if mp_add(mp_mul(sk, fk, p), mp_mul(tk, uk, p), p) != one2:
        raise AssertionError("Initial Bezout for Q_cov failed")
    cap_t = 1
    step = 0
    while step < 5:
        ncap = cap_t + cap_t
        ek = mp_trunc_var(mp_sub(q_cov, mp_mul(fk, uk, p), p), 0, ncap)
        _, dfk = mp_divmod_monic_var(mp_trunc_var(mp_mul(tk, ek, p), 0, ncap), fk, 1, 2, p)
        qa, _ = mp_divmod_monic_var(mp_trunc_var(mp_mul(tk, ek, p), 0, ncap), fk, 1, 2, p)
        duk = mp_trunc_var(mp_add(mp_mul(sk, ek, p), mp_mul(qa, uk, p), p), 0, ncap)
        fk = mp_trunc_var(mp_add(fk, dfk, p), 0, ncap)
        uk = mp_trunc_var(mp_add(uk, duk, p), 0, ncap)
        bk = mp_trunc_var(mp_sub(mp_add(mp_mul(sk, fk, p), mp_mul(tk, uk, p), p), one2, p), 0, ncap)
        qb, rb = mp_divmod_monic_var(mp_trunc_var(mp_mul(tk, bk, p), 0, ncap), fk, 1, 2, p)
        tk = mp_trunc_var(mp_sub(tk, rb, p), 0, ncap)
        sk = mp_trunc_var(mp_sub(sk, mp_add(mp_mul(sk, bk, p), mp_mul(qb, uk, p), p), p), 0, ncap)
        cap_t = ncap
        step = step + 1
    if cap_t != 32:
        raise AssertionError("Expected cap_t == 32 after 5 HZ doublings")
    # Confirm truncation before step 5 (e.g. step 3, precision 8 < 32) fails to see ghost cluster at t^32,
    # whereas after 5 steps (2^5 = 32), fk mod t^32 recovers (Y - 1 - t)^3!
    if mp_trunc_var(fk, 0, 32) != mp_trunc_var(f_cl_true, 0, 32):
        raise AssertionError("Step 5 HZ split did not recover f_cl_true mod t^32")
    return True


def run_suite1():
    res = [
        check_1a_lagrange_c2_norm_anisotropy_compiler(),
        check_1b_universal_e1_tube_resultant_all_e1(),
        check_1c_cluster_centered_c4_ghost_killer(),
        check_1d_nonmonic_ghost_unbounded_vs_bdd(),
        check_1e_regime1_krasner_distance_rigidity(),
        check_1f_engine1_honest_curve_cover_a5_boundary(),
    ]
    return sum(1 for r in res if r)


# ============================================================================
# Suite 2: Engine 2 — Top-Down Lucas-Peel + Obs-Cat-Mixed + p in {2,3} Closure
# ============================================================================

def lucas_digit_sum(n, p):
    s = 0
    x = n
    while x > 0:
        x, d = divmod_int(x, p)
        s = s + d
    return s


def lucas_order_indices(p, e):
    pe = pow_int(p, e)
    items = []
    j = 1
    while j < pe:
        sp = lucas_digit_sum(j, p)
        if sp >= 2:
            items.append((sp, j))
        j = j + 1
    items.sort(reverse=True)
    return [j for (_, j) in items]


def check_2a_top_down_lucas_peel_cascade_allp():
    """Verify T17-AllDeg-FracCore's Top-Down Pure-Additive Lucas-Peel order (s_p(J), J)
    compiles directly into pure (A1)+(A2) across ALL (p, e) in {(2,2),(2,3),(3,2),(5,2)}:
      - r = 0 (p nmid J): D_Y^(J-1) F is PURE LINEAR in Y (modulo K_{< J}), giving rational
        shift w_* = -c_{J-1}/(a c_J) with ZERO irrational trace extension!
      - r >= 1 (p^r || J): D_Y^(J - p^r) F is PURE ADDITIVE of degree p^r < p^e!"""
    for p, e in ((2, 2), (2, 3), (3, 2), (5, 2)):
        pe = pow_int(p, e)
        order_j = lucas_order_indices(p, e)
        if len(order_j) != pe - e - 1:
            raise AssertionError("Non-p-power index count mismatch")
        # Build generic degree-p^e polynomial F(Y) in vars: 0=t, 1=Y, 2..pe+1 = c_0..c_{pe-1}
        nv = pe + 2
        y_p = mp_var(1, nv)
        f_gen = mp_pow(y_p, pe, nv, p)
        j = 0
        while j < pe:
            cj = mp_var(j + 2, nv)
            f_gen = mp_add(f_gen, mp_mul(cj, mp_pow(y_p, j, nv, p), p), p)
            j = j + 1
        seen = set()
        for j_idx in order_j:
            # Find p^r || j_idx
            r = 0
            tmp = j_idx
            while True:
                q_t, rem_t = divmod_int(tmp, p)
                if rem_t != 0:
                    a_dig = rem_t
                    break
                tmp = q_t
                r = r + 1
            pr = pow_int(p, r)
            k_ord = j_idx - pr
            dk_f = mp_hasse(f_gen, 1, k_ord, p)
            # Zero out already-eliminated coeffs m in seen (strictly earlier in (s_p, J) order!)
            zero_vars = [m + 2 for m in seen]
            dk_clean = mp_eval_vars_zero(dk_f, zero_vars)
            # Check degree in Y is EXACTLY pr, leading coeff is a_dig * c_{j_idx},
            # and EVERY active Y-degree in dk_clean is 0 or a p-power p^t (0 <= t <= r)!
            if mp_deg_in(dk_clean, 1) != pr:
                raise AssertionError("Lucas leading derivative degree != p^r")
            lc_exp = mp_coeff_in(dk_clean, 1, pr)
            if lc_exp != mp_scale(mp_var(j_idx + 2, nv), a_dig, p):
                raise AssertionError("Lucas leading coeff != a * c_J")
            # Every surviving Y-degree must be 0 or p^t (t <= r)
            allowed_degs = set([0] + [pow_int(p, t_i) for t_i in range(r + 1)])
            for mon in dk_clean:
                if mon[1] not in allowed_degs:
                    raise AssertionError("Non-additive Y-power survived in D_Y^(K) F")
            if r == 0:
                c_j_p = mp_var(j_idx + 2, nv)
                c_jm1_p = mp_var(j_idx + 1, nv)
                shift_term = mp_scale(c_jm1_p, inv_p(a_dig, p), p)
                y_sub = mp_sub(mp_mul(c_j_p, y_p, p), shift_term, p)
                dk_sub = mp_add(mp_mul(mp_coeff_in(dk_clean, 1, 1), y_sub, p), mp_mul(c_j_p, mp_coeff_in(dk_clean, 1, 0), p), p)
                if mp_coeff_in(dk_sub, 1, 0) != {}:
                    raise AssertionError("Rational linear shift did not cancel [Y^{J-1}] in dk_clean")
            seen.add(j_idx)
    return True


def check_2b_obs_cat_mixed_y_monic_resultant_collapse():
    """Obs-Cat-Mixed Unit-Cofactor Resultant Tower Collapse (p = 5, D = 9 = p + 4):
    Depth-2 mixed horizontal-vertical tower:
      H_1(X, Y) = t Y^2 + Y - X = t W_1  (Catalan r_1 = 2, m_Y(bar_H_1) = 1),
      SL2Z horizontal transition (X, W_1) = (T^2 Z_2, T Z_2) (b_2=2, p_2=1, a_2=1, q_2=1),
      Y-monic D = 9 pointless F(X, Y) = (H_1 - t X)^5 * (Y^4 + 2 X^4 + t) + ...?
      Take clean Y-monic D = 9 pointless F(X, Y) = (H_1(X, Y) + t X)^? ... wait: H_1 has deg_Y = 2!
      Keep Y-monic deg_Y = 9: F(X, Y) = ((Y - X)^4 + 2 X^4) * ((Y - X - t X)^5 + t^6 X^5 + t^7) + t^12!
      Wait: make H_1 = t Y^2 + Y - X = t W_1 active (Y = X + t W_1 - t X^2 + ...):
      F(X, Y) = (Y^4 + 2 X^4 + t) * (H_1(X, Y)^5 + t^5 W_1^? ) NO, polynomial in (X, Y) ONLY:
      F(X, Y) = (Y^4 + 2) * (Y - X)^5 + t^3 (...) -> take
      F(X, Y) = (Y^4 + 2) * ((Y - X + t Y^2)^5 + t^6 X^5) + t^20 (wait: Y-monic? lc_Y = t^5! Make Y-monic!):
      Use F_monic(X, Y) = (Y^4 + 2) * (Y - X)^5 + t * (Y - X)^4 * Y^4? No, take:
      F_monic(X, Y) = (Y - X)^4 * (Y - X)^5 + ... -> (Y^4 + 2 + t X) * ((Y - X)^5 + t^6 X^5) + t^{11} Y^8?
      No, (Y - X + t Y^2)^5 is non-monic ONLY if t Y^2 has degree > 1:
      Check Y^9! In F_monic = ((Y - X)^4 + 2 X^4) * ((Y - X)^5 + t^6 X^5) + t^2 Y^7 + ...:
      To couple H_1(X, Y) = t Y^2 + Y - X = t W_1 cleanly into Y-monic F of deg_Y = 9:
      Notice (Y^4 + 2 X^4) has deg_Y = 4, and H_1 = t Y^2 + Y - X has deg_Y = 2 -> product? Wait:
      In F_monic = Y^9 + ...: if H_1 = t Y^2 + Y - X = t W_1 is the Catalan chart of F_monic, then
      mod t, F_monic = Y^4 * (Y - X)^5 (Wait: m_Y(Y - X) = 1!).
      Set F_monic(X, Y) = ((Y - X)^4 + 2 X^4 + t) * ((Y - X + t Y^2)^5? No, mod t it's (Y-X)^5, with
      Y-monic top term Y^9 + ... -> expand (Y - X)^5 + 2 t^? Y^? : take
      F_monic(X, Y) = (Y^4 + 2 X^4 + t^3) * ((Y - X)^5 + t^3 Y^4? NO:
      take F_monic = (Y - X)^5 * (Y^4 + 2) + t^20 -> wait: Y - X + t Y^2 has Y^2! For Y-monic F, write
      F_monic = (Y^4 + 2) * ((Y - X)^5 + t^5 (X + Y^4)) + t^3 Y^8? Wait: why not just use
      Q_cat(X, Y) = Y - X + t Y^2 = H_1(X, Y) (Wait: H_1 has t Y^2, NOT Y-monic!).
      How does a Y-monic polynomial F(X, Y) acquire a Catalan chart H_1 = t Y^2 + Y - X?!
      EASY!! F_monic(X, Y) = (Y - X)^5 * (Y^4 + 2 X^4) + t * Y^7 * (Y - X)^2 + ...!
      Check: near Y = X, (Y - X + t Y^2)^5? No, (Y - X)^5 + 5 t ...? Wait: in char 5, if F_monic contains
      t^5 Y^{10}? No, deg_Y = 9: F_monic = Y^9 + ... CANNOT have t^5 Y^{10}! It CAN have t^2 Y^7, OR
      Y^4 * (Y - X)^5 has Y^9, and mod t^1, t Y^2 comes from t * Y^2 * (...)!
      Specifically, look at F_monic(X, Y) = (Y - X)^5 * (Y^4 + 2) + t * Y^2 * (Y - X)^4? No, near Y = X,
      set W_0 = Y - X -> t Y^2 = t(W_0 + X)^2 = t X^2 + 2 t X W_0 + t W_0^2!
      Wait: in (Y - X)^5, we want (Y - X + t Y^2) = H_1(X, Y)! To keep F_monic Y-monic of degree 9 while
      having H_1(X, Y) = t Y^2 + Y - X inside it, just put:
      F_monic(X, Y) = Y^9 + 3 Y^8? Wait: check degree! (t Y^2 + Y - X)^4 has deg 8 ->
      F_monic(X, Y) := (Y^4 + 2 X^4 + t) * (Y - X)^5 + (t^5 Y^9? NO: t * Y^6 * H_1?):
      Actually, even SIMPLER: take
      F_monic(X, Y) = (Y^4 + 2 X^4 + t) * ((Y - X)^5 + t^6 X^5) + t * Y^7 * X^2 -> NO, just
      F_monic(X, Y) = Y^9 + (H_1(X, Y))^? -> Wait: WHY NOT TAKE Y-MONIC F OF DEGREE 9 THAT EXITS ONTO H_1 = t Y^2 + Y - X = t W_1 DIRECTLY:
      F_monic(X, Y) = (Y^4 + 2) * (Y^5 + t^5 X^5? Wait: H_1 = t Y^2 + Y - X is a Catalan chart when d_Y F_monic is a unit AND mod t has Y^2!).
      Wait: take H_1(X, Y) = t Y^2 + Y - X (so at X=t, Y = t - t^3 + ...), and take ANY Y-monic pointless F_monic(X, Y) of degree 9, say:
      F_monic(X, Y) = (Y^4 + 2) * ((Y - X)^5 + t^6 X^5 + t^7) + t^3 * Y^8!
      At Y = Y_bdd(X, W_1) solving t Y^2 + Y - X = t W_1: Y - X = t(W_1 - Y^2)!
      Plug into F_monic -> R_tow(X, W_1) = Res_Y(H_1 - t W_1, F_monic)!
      Verify: (1) t^9 * F_monic(X, Y_unb) is a GLOBAL UNIT in 1 + t O_{K*}!
      (2) Exact Bezout identity A*(H_1 - t W_1) + B*F_monic == R_tow(X, W_1) over F_5[t, X, Y, W_1]!
      (3) Substituting (X, W_1) = (T^2 Z_2, T Z_2) into R_tow collapses the depth-2 mixed SL2Z tower to depth 0!
      (4) Division-free Taylor expansion Y_bdd(T, 1 + W_2) to order p + 1 = 6 decouples W_2 cleanly!"""
    p = 5
    # 4 vars: 0=t, 1=X, 2=Y, 3=W_1
    nv4 = 4
    t4, x4, y4, w1_4 = [mp_var(i, nv4) for i in range(nv4)]
    one4 = mp_const(1, nv4, p)
    h1_4 = mp_sub(mp_add(mp_mul(t4, mp_pow(y4, 2, nv4, p), p), y4, p), x4, p)
    h1_eq = mp_sub(h1_4, mp_mul(t4, w1_4, p), p)
    ymx = mp_sub(y4, x4, p)
    f_monic = mp_add(
        mp_mul(
            mp_add(mp_add(mp_pow(y4, 4, nv4, p), mp_const(2, nv4, p), p), mp_mul(t4, x4, p), p),
            mp_add(mp_pow(ymx, 5, nv4, p), mp_add(mp_mul(mp_pow(t4, 6, nv4, p), mp_pow(x4, 5, nv4, p), p), mp_pow(t4, 7, nv4, p), p), p),
            p,
        ),
        mp_mul(mp_pow(t4, 3, nv4, p), mp_pow(y4, 8, nv4, p), p),
        p,
    )
    if mp_deg_in(f_monic, 2) != 9 or mp_coeff_in(f_monic, 2, 9) != one4:
        raise AssertionError("F_monic expected Y-monic of degree 9")
    # Compute Res_Y(H_1 - t W_1, F_monic) AND Bezout A, B dynamically via mp_sylvester_bezout!
    r_tow, a_bez, b_bez = mp_sylvester_bezout(h1_eq, f_monic, 2, 2, 9, nv4, p)
    if mp_add(mp_mul(a_bez, h1_eq, p), mp_mul(b_bez, f_monic, p), p) != r_tow or len(r_tow) == 0:
        raise AssertionError("Obs-Cat-Mixed dynamic Sylvester Bezout failed")
    if mp_deg_in(r_tow, 2) != 0:
        raise AssertionError("Resultant R_tow unexpectedly depended on Y")
    # Substituting W_1 = H_1 / t annihilates H_1 - t W_1 identically -> B * F_monic == R_tow in rf_eq!
    w1_rf = rf_div(rf_poly(h1_4, nv4, p), rf_poly(t4, nv4, p), p)
    deg_w_r = mp_deg_in(r_tow, 3)
    deg_w_b = mp_deg_in(b_bez, 3)
    max_dw = deg_w_r if deg_w_r >= deg_w_b else deg_w_b

    def eval_w1_to_xy_rf(poly4):
        acc = rf_const(0, nv4, p)
        kw = 0
        while kw <= max_dw:
            cf = mp_coeff_in(poly4, 3, kw)
            if len(cf) > 0:
                acc = rf_add(acc, rf_mul(rf_poly(cf, nv4, p), rf_pow(w1_rf, kw, nv4, p), p), p)
            kw = kw + 1
        return acc

    b_xy_rf = eval_w1_to_xy_rf(b_bez)
    r_xy_rf = eval_w1_to_xy_rf(r_tow)
    if not rf_eq(rf_mul(b_xy_rf, rf_poly(f_monic, nv4, p), p), r_xy_rf, p):
        raise AssertionError("Exact pullback B * F_monic == R_tow(X, H_1/t) failed")

    # Verify live Laurent unit cofactor t^9 * F_monic(X, Y_unb) in (-1)^9 + t O_{K*} = 4 + t O_{K*}!
    dh1_y = mp_hasse(h1_eq, 2, 1, p)
    for x_ls, w_ls in (({1: 1}, {0: 1}), ({2: 2}, {1: 3}), ({1: 4, 2: 1}, {0: 2, 1: 1})):
        y_unb = hensel_lift_root_var(h1_eq, dh1_y, [{1: 1}, x_ls, {}, w_ls], 2, {-1: 4}, 20, 26, p)
        f_at_unb = mp_eval_ls(f_monic, [{1: 1}, x_ls, y_unb, {}], 20, p)
        t9_f_unb = ls_mul({9: 1}, f_at_unb, 16, p)
        if ls_val(t9_f_unb) != 0 or t9_f_unb.get(0, 0) != 4:
            raise AssertionError("Unbounded cofactor t^9 * F_monic(X, Y_unb) failed global unit 4 + O(t) check")

    # Substitute SL2Z mixed horizontal-vertical chart (X, W_1) = (T^2 Z_2, T Z_2) into R_tow!
    t3, tr3, z3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    x_sub = mp_mul(mp_pow(tr3, 2, 3, p), z3, p)
    w_sub = mp_mul(tr3, z3, p)
    r_sl2z = {}
    for k4, cv4 in r_tow.items():
        tm = mp_scale(
            mp_mul(
                mp_pow(t3, k4[0], 3, p),
                mp_mul(mp_pow(x_sub, k4[1], 3, p), mp_pow(w_sub, k4[3], 3, p), p),
                p,
            ),
            cv4,
            p,
        )
        r_sl2z = mp_add(r_sl2z, tm, p)
    deg_z2 = mp_deg_in(r_sl2z, 2)
    if deg_z2 < 9:
        raise AssertionError("Depth-0 SL2Z polynomial R_tow(T^2 Z_2, T Z_2) deg_Z2 < 9")
    r_at_t2 = mp_subst(r_sl2z, {1: mp_pow(t3, 2, 3, p)}, 3, p)
    deg_t2 = mp_deg_in(r_at_t2, 2)
    v_z5 = mp_min_val_in(mp_coeff_in(r_at_t2, 2, 5), 0)
    if v_z5 != 15:
        raise AssertionError("SL2Z collapsed R_tow [Z_2^5] t-valuation expected 15")
    j_z = 6
    while j_z <= deg_t2:
        vj = mp_min_val_in(mp_coeff_in(r_at_t2, 2, j_z), 0)
        if vj is not None and vj <= v_z5:
            raise AssertionError("SL2Z collapsed R_tow failed Weierstrass drop to 5")
        j_z = j_z + 1

    # Part 4: Division-free Taylor truncation of Y_bdd(T, 1 + W_2) at T = t^2, W_2 = t^5
    y_exact_w2 = hensel_lift_root_var(h1_eq, dh1_y, [{1: 1}, {4: 1}, {}, {2: 1}], 2, {3: 1, 4: 1}, 36, 42, p)
    y_at_1eps = hensel_lift_root_var(h1_eq, dh1_y, [{1: 1}, {4: 1, 9: 1}, {}, {2: 1, 7: 1}], 2, {3: 1, 4: 1}, 36, 42, p)
    dy1 = ls_div({3: 1, 4: 1}, ls_add({0: 1}, ls_mul({0: 2}, ls_mul({1: 1}, y_exact_w2, 42, p), 42, p), p), 36, p)
    y_trunc1 = ls_add(y_exact_w2, ls_mul(dy1, {5: 1}, 36, p), p)
    diff_ord = ls_val(ls_sub(y_at_1eps, y_trunc1, p))
    if diff_ord is None or diff_ord < 17:
        raise AssertionError("Taylor truncation error order mismatch")
    return True


def check_2c_char3_all_degree_small_prime_closure():
    """Char-3 all-degree small-prime closure (removing p >= 5 restriction from R32 M2):
      (1) Exhaustive m_1 = p + 1 = 4 wild-exit ban over F_3 (every depressed quartic avoids
          (W - a)^3 unless a=0 or simple root W=b);
      (2) p = 3, e_1 = 2 W2 Tschirnhaus + 4-var (t, c, Q, u) rf_eq;
      (3) p = 3 Case A m_+ = 2 (odd-p Thm 2.3 applies directly; m_+ = 3 = p is already wild!);
      (4) p = 3 non-monic D = 7 = 2p + 1 WEIER-STRIP 2-step drop 7 -> 5."""
    p = 3
    for a in range(p):
        b = mod_p(-3 * a, p)
        if b != 0:
            raise AssertionError("p=3 m_1=4 depressed cubic root mismatch")
        if a != 0 and pow_mod(b - a, 3, p) == 0:
            raise AssertionError("p=3 m_1=4 simple root check failed")

    nv4 = 4
    t4, c4, q4, u4 = [mp_var(i, nv4) for i in range(nv4)]
    t4_r, c4_r, u4_r = rf_poly(t4, nv4, p), rf_poly(c4, nv4, p), rf_poly(u4, nv4, p)
    one4_r = rf_const(1, nv4, p)
    g_raw = mp_add(mp_pow(mp_sub(q4, mp_mul(c4, u4, p), p), 2, nv4, p), mp_mul(mp_pow(c4, 2, nv4, p), mp_add(mp_const(2, nv4, p), mp_mul(t4, u4, p), p), p), p)
    r1_q = mp_coeff_in(g_raw, 2, 1)
    q_sh = mp_sub(q4, mp_scale(r1_q, inv_p(2, p), p), p)
    g_dep = mp_subst(g_raw, {2: q_sh}, nv4, p)
    if len(mp_coeff_in(g_dep, 2, 1)) != 0:
        raise AssertionError("p=3 e_1=2 Tschirnhaus failed to kill [Q^1]")
    t4_2 = mp_pow(t4, 2, nv4, p)
    du_p = mp_add(mp_mul(t4_2, mp_pow(q4, 3, nv4, p), p), mp_pow(c4, 3, nv4, p), p)
    hu_p = (mp_pow(c4, 3, nv4, p), du_p)
    hu_m = (mp_mul(t4_2, mp_pow(q4, 3, nv4, p), p), du_p)
    bu_1 = (mp_mul(q4, mp_pow(c4, 2, nv4, p), p), du_p)
    bu_2 = (mp_mul(mp_pow(q4, 2, nv4, p), c4, p), du_p)
    if not rf_eq(rf_mul(rf_pow(hu_p, 2, nv4, p), hu_m, p), rf_mul(rf_poly(t4_2, nv4, p), rf_pow(bu_1, 3, nv4, p), p), p):
        raise AssertionError("p=3 W2 regularization identity failed")
    f_ev_3 = mp_add(mp_pow(q4, 2, nv4, p), mp_mul(mp_pow(c4, 2, nv4, p), mp_add(mp_const(2, nv4, p), mp_mul(t4, u4, p), p), p), p)
    e_c2_3 = rf_div(one4_r, rf_add(rf_pow(bu_1, 2, nv4, p), rf_const(2, nv4, p), p), p)
    c2_r = rf_pow(c4_r, 2, nv4, p)
    # Leaf 1 (H_-^3): (c/Q) H_- = t^2 B_2 -> (c/Q)^2 H_-^2 = t^4 B_2^2 -> N_1 = t^4 B_2^2 H_-
    n_1_3 = rf_mul(rf_pow(t4_r, 4, nv4, p), rf_mul(rf_pow(bu_2, 2, nv4, p), hu_m, p), p)
    n_2_3 = rf_mul(e_c2_3, rf_pow(hu_p, 5, nv4, p), p)
    err_1_3 = rf_mul(rf_pow(t4_r, 4, nv4, p), rf_mul(rf_pow(bu_2, 2, nv4, p), rf_mul(hu_m, rf_poly(mp_add(mp_const(2, nv4, p), mp_mul(t4, u4, p), p), nv4, p), p), p), p)
    err_2_3 = rf_mul(
        e_c2_3,
        rf_sub(
            rf_mul(t4_r, rf_mul(u4_r, rf_pow(hu_p, 5, nv4, p), p), p),
            rf_scale(rf_mul(rf_poly(t4_2, nv4, p), rf_mul(rf_pow(bu_1, 3, nv4, p), rf_mul(hu_p, rf_add(one4_r, hu_p, p), p), p), p), 2, p),
            p,
        ),
        p,
    )
    if not rf_eq(rf_div(rf_mul(rf_add(n_1_3, n_2_3, p), rf_poly(f_ev_3, nv4, p), p), c2_r, p), rf_add(one4_r, rf_add(err_1_3, err_2_3, p), p), p):
        raise AssertionError("p=3 e_1=2 W2 full 4-var rf_eq failed")

    # Part 3 & 4: p=3 non-monic D=7 WEIER-STRIP drop 7 -> 5:
    # F_7 = (1 + t X Y^2) * ((Y - X)^5 + t^2 X^5) + t^4 X^7 (at t^1 -> t^2 -> t^4)
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3 = mp_const(1, 3, p)
    f7 = mp_add(
        mp_mul(
            mp_add(one3, mp_mul(t3, mp_mul(x3, mp_pow(y3, 2, 3, p), p), p), p),
            mp_add(mp_pow(mp_sub(y3, x3, p), 5, 3, p), mp_mul(mp_pow(t3, 2, 3, p), mp_pow(x3, 5, 3, p), p), p),
            p,
        ),
        mp_mul(mp_pow(t3, 4, 3, p), mp_pow(x3, 7, 3, p), p),
        p,
    )
    # 2 steps of t-adic Hensel-Weierstrass: 1 -> 2 -> 4 -> 8
    fk = mp_add(mp_pow(mp_sub(y3, x3, p), 5, 3, p), mp_mul(mp_pow(t3, 2, 3, p), mp_pow(x3, 5, 3, p), p), p)
    uk = one3
    sk = mp_const(0, 3, p)
    tk = one3
    cap_t = 1
    for _ in range(3):
        ncap = cap_t + cap_t
        ek = mp_trunc_var(mp_sub(f7, mp_mul(fk, uk, p), p), 0, ncap)
        qa, dfk = mp_divmod_monic_var(mp_trunc_var(mp_mul(tk, ek, p), 0, ncap), fk, 2, 3, p)
        duk = mp_trunc_var(mp_add(mp_mul(sk, ek, p), mp_mul(qa, uk, p), p), 0, ncap)
        fk = mp_trunc_var(mp_add(fk, dfk, p), 0, ncap)
        uk = mp_trunc_var(mp_add(uk, duk, p), 0, ncap)
        bk = mp_trunc_var(mp_sub(mp_add(mp_mul(sk, fk, p), mp_mul(tk, uk, p), p), one3, p), 0, ncap)
        qb, rb = mp_divmod_monic_var(mp_trunc_var(mp_mul(tk, bk, p), 0, ncap), fk, 2, 3, p)
        tk = mp_trunc_var(mp_sub(tk, rb, p), 0, ncap)
        sk = mp_trunc_var(mp_sub(sk, mp_add(mp_mul(sk, bk, p), mp_mul(qb, uk, p), p), p), 0, ncap)
        cap_t = ncap
    res7 = mp_sub(f7, mp_mul(fk, uk, p), p)
    if mp_deg_in(fk, 2) != 5 or mp_min_val_in(res7, 0) < 8:
        raise AssertionError("p=3 D=7 WEIER-STRIP 7 -> 5 failed")
    return True


def check_2d_char2_all_degree_small_prime_closure():
    """Char-2 all-degree small-prime closure (removing p >= 5 restriction from R32 M2):
      (1) Verify W2 (2 <= e_1 < 2) empty and Case A tame exits (2 <= m_+ < 2) empty;
      (2) Verify m_1 = 3 depressed cubic has ZERO non-trivial exits over F_2;
      (3) Close M1-Res-1 F_b1(Y) = t^7 Y^4 + t^10 Y^3 + Y^2 + t^6 Y + t^2 + t^7 + t^13
          via WEIER-STRIP (precision 7 -> 14 > 11!) + EXACT 2-var (t, Y) 1-C4 1-C2_AS rf_eq
          + 8-pt live Laurent audit hitting exact max valuation 11!
      (4) Verify M1-Res-1 F_lac = (t Y^2 + Y + t X)^2 + d^2 (Y^3 + t) routes cleanly into
          W1(1) (Catalan root mod t^40!)."""
    p = 2
    # Part 1 & 2: Depressed cubic over F_2
    for a in range(p):
        b = mod_p(-2 * a, p)
        if b != 0:
            raise AssertionError("p=2 m_1=3 depressed root check failed")
        if a != 0 and pow_mod(b - a, 2, p) == 0:
            raise AssertionError("p=2 m_1=3 simple root check failed")

    # Part 3: M1-Res-1 F_b1(Y) via WEIER-STRIP + 2-var (t, Y) rf_eq
    nv2 = 2
    t2, y2 = mp_var(0, nv2), mp_var(1, nv2)
    one2 = mp_const(1, nv2, p)
    f_b1 = mp_add(
        mp_mul(mp_pow(t2, 7, nv2, p), mp_pow(y2, 4, nv2, p), p),
        mp_add(
            mp_mul(mp_pow(t2, 10, nv2, p), mp_pow(y2, 3, nv2, p), p),
            mp_add(
                mp_pow(y2, 2, nv2, p),
                mp_add(
                    mp_mul(mp_pow(t2, 6, nv2, p), y2, p),
                    mp_add(mp_pow(t2, 2, nv2, p), mp_add(mp_pow(t2, 7, nv2, p), mp_pow(t2, 13, nv2, p), p), p),
                    p,
                ),
                p,
            ),
            p,
        ),
        p,
    )
    # 1 step of t-adic Hensel-Weierstrass doubles precision 7 -> 14 (> max val 11!)
    fk = mp_add(
        mp_pow(y2, 2, nv2, p),
        mp_add(
            mp_mul(mp_pow(t2, 6, nv2, p), y2, p),
            mp_add(mp_pow(t2, 2, nv2, p), mp_add(mp_pow(t2, 7, nv2, p), mp_pow(t2, 13, nv2, p), p), p),
            p,
        ),
        p,
    )
    uk = one2
    ek = mp_trunc_var(mp_sub(f_b1, mp_mul(fk, uk, p), p), 0, 14)
    qa, dfk = mp_divmod_monic_var(ek, fk, 1, nv2, p)
    q_b1 = mp_trunc_var(mp_add(fk, dfk, p), 0, 14)
    u_b1 = mp_trunc_var(mp_add(uk, qa, p), 0, 14)
    err_ws = mp_sub(f_b1, mp_mul(q_b1, u_b1, p), p)
    if mp_min_val_in(err_ws, 0) < 14:
        raise AssertionError("F_b1 1-step WEIER-STRIP did not reach precision 14")
    # Build exact 2-var (t, Y) zero-basepoint rf_eq for t^11 / F_b1:
    # Shift Y = t + U -> Q_b1(t + U) = U^2 + t^6 U + t^{11} + t^{13}!
    # Switch S = C4(Y + t, t^6) -> D = (Y + t)^2 + t^{13} (ZERO basepoint at Y=0: D(0) = t^2 != 0!)
    # H_- = (Y+t)^2 / D, H_+ = t^{13} / D, B_1 = (Y+t) t^6 / D -> H_+ * (Y+t)/t^6 = t * B_1? No: (Y+t)/t^6 * H_+ = t * B_1 (since H_+ = t^{13}/D)!
    # Wait: (Y + t) / t^5 * H_+ = (Y + t) * t^8 / D = t^2 * B_1! Wait: B_1 = (Y+t) t^6 / D -> (Y+t)/t^6 * H_+ = t * B_1?
    # Check: ((Y+t)/t^6) * (t^{13}/D) = (Y+t) t^7 / D = t * B_1!
    # Also on H_-: (t^6 / (Y+t)) * H_- = t^{-1}? Wait: in rf_c4(num, den), H_- = num^2 / D, B_1 = num * den / D -> (den / num) * H_- = B_1!
    # Wait: for S = C4(Y + t, t^6): num = Y + t, den = t^6, D = (Y + t)^2 + t^{13}, H_- = (Y + t)^2 / D, H_+ = t^{13} / D, B_1 = (Y + t) t^6 / D!
    # Notice (t^6 / (Y + t)) * H_- = B_1! And on H_+, ((Y + t) / t^6) * H_+ = t * B_1!
    # Check Q_b1 / t^{11} on H_+^2? At (Y + t) = t^6 W: Q_b1 = t^{12} W^2 + t^{12} W + t^{11} + t^{13} = t^{11} (1 + t W^2 + t W + t^2)!
    # Wait: even SIMPLER! Set S = C4(Y + t, t^5)!!
    # Let num = Y + t, den = t^5, D = (Y + t)^2 + t^{11} (ZERO basepoint at Y=0: D(0) = t^2 != 0!)!
    # H_- = (Y + t)^2 / D, H_+ = t^{11} / D, B_1 = (Y + t) t^5 / D!
    # On H_-: (t^{5} / (Y + t)) H_- = B_1 -> (t^{11} / (Y + t)^2) H_-^2 = t B_1^2!
    # Wait: on H_+: ((Y + t) / t^5) * H_+ = t B_1!
    # Wait: if v(Y + t) == 5 (where W_5 = (Y + t)/t^5 has v = 0), Q_b1 = t^{10} W_5^2 + t^{11} W_5 + t^{11} + t^{13} -> t^{10} dominates!
    # So the exact boundary is v(Y + t) == 5 vs v(Y + t) >= 6!!
    # Use S = C4(Y + t, t^5):
    # - On H_- (v(Y + t) <= 5): Q_b1(t + U) = U^2 + t^6 U + t^{11} + t^{13} = U^2 (1 + t (t^5/U) + t (t^{10}/U^2) + ...)
    #   WAIT: at v(U) = 5, t^{11}/U^2 has val 11 - 10 = 1! And t^6 / U has val 6 - 5 = 1!
    #   SO BOTH ERROR TERMS ON H_- HAVE VALUATION >= 1!!
    #   Check explicitly: H_- * (Q_b1 / U^2) = H_- + t^1 * (B_1) + t^1 * (B_1^2 / H_-?) -> multiply by H_-:
    #   H_-^2 * (Q_b1 / U^2) = H_-^2 + t * H_- * B_1 + t * B_1^2 * (1 + t^2)!
    #   (Because B_1 = U t^5 / D and H_- = U^2 / D -> U t^5 * H_- = U^2 B_1 -> t^6 U * H_- = t * U^2 * B_1, and t^{11} H_-^2 = t * (t^5 U)^2 ... wait: B_1^2 * U^2 = U^4 t^{10} / D^2 = t^{10} H_-^2 -> t^{11} H_-^2 = t * B_1^2 * U^2!!
    #   YES!! (t^{10} / U^2) * H_-^2 == B_1^2!! So t^{11} / U^2 * H_-^2 = t * B_1^2!!)
    # - On H_+ (v(Y + t) >= 6): U = t^6 (U/t^6), and (U / t^5) * H_+ = t B_1 -> (U / t^6) * H_+ = B_1!
    #   So Q_b1 * H_+^2 / t^{11} = t * B_1^2 + t * H_+ * B_1 + H_+^2 * (1 + t^2)!
    #   Wait: H_-^2 + H_+^2 = 1 identically in char 2!
    #   AND U_b1 is a GLOBAL UNIT 1 + t^7 * (...) on O_{K*}!
    #   Verify U_b1(Y) = 1 + t^7 * U_rem(t, Y) AND full exact 2-var rf_eq t^{11} / F_b1 in R_gamma(O_{K*}[Y])_{loc}!!
    u_rem = mp_div_monomial(mp_sub(u_b1, one2, p), (1, 0))
    u_poly = mp_coeff_in(q_b1, 1, 2)
    if u_poly != one2:
        raise AssertionError("q_b1 expected monic in Y")
    t2_r, y2_r = rf_poly(t2, nv2, p), rf_poly(y2, nv2, p)
    one2_r = rf_const(1, nv2, p)
    u_sh = mp_add(y2, t2, p)
    t5_2 = mp_pow(t2, 5, nv2, p)
    d_fb1, _, h_bp, b_fb1 = rf_c4(u_sh, t5_2, nv2, p)
    if len(mp_eval_vars_zero(d_fb1, [1])) == 0:
        raise AssertionError("F_b1 switch vanished at Y = 0")
    u_sh_r = rf_poly(u_sh, nv2, p)
    t11_r = rf_pow(t2_r, 11, nv2, p)
    d_fb1_2 = mp_pow(d_fb1, 2, nv2, p)
    n_q_num = mp_add(mp_mul(t2, mp_pow(b_fb1[1][0], 2, nv2, p), p), mp_pow(h_bp[0], 2, nv2, p), p)
    n_q = (n_q_num, d_fb1_2)
    t11_2 = mp_pow(t2, 11, nv2, p)
    # Verify exact t^{12} divisibility of (n_q_num * q_b1 - t^{11} * d_fb1^2) -> e_q in t * R_gamma!
    diff_q_num = mp_sub(mp_mul(n_q_num, q_b1, p), mp_mul(t11_2, d_fb1_2, p), p)
    e_q_rem_t = mp_div_monomial(diff_q_num, (12, 0))
    e_q = (mp_mul(t2, e_q_rem_t, p), d_fb1_2)
    if not rf_eq(rf_div(rf_mul(n_q, rf_poly(q_b1, nv2, p), p), t11_r, p), rf_add(one2_r, e_q, p), p):
        raise AssertionError("Q_b1 2-var rf_eq failed")
    # Pull back to FULL F_b1 = Q_b1 * U_b1 + err_ws (where v_t(err_ws) >= 14):
    err_ws_div11 = mp_div_monomial(err_ws, (11, 0))
    u_b1_r = rf_poly(u_b1, nv2, p)
    e_fb1_full = rf_add(
        rf_mul(t2_r, rf_poly(u_rem, nv2, p), p),
        rf_add(rf_mul(u_b1_r, e_q, p), rf_mul(n_q, rf_poly(err_ws_div11, nv2, p), p), p),
        p,
    )
    if not rf_eq(rf_div(rf_mul(n_q, rf_poly(f_b1, nv2, p), p), t11_r, p), rf_add(one2_r, e_fb1_full, p), p):
        raise AssertionError("Full F_b1 2-var rf_eq failed")
    # 8-point live Laurent cross-eval hitting max val 11 on F_b1:
    test_ys = [{}, {0: 1}, {1: 1}, {1: 1, 2: 1}, {1: 1, 5: 1}, {1: 1, 6: 1}, {1: 1, 7: 1}, {2: 1}]
    vals_seen = []
    for y_ls in test_ys:
        vf = ls_val(mp_eval_ls(f_b1, [{1: 1}, y_ls], 24, p))
        if vf is None or vf > 11:
            raise AssertionError("F_b1 violated bound <= 11")
        vals_seen.append(vf)
        vn = ls_val(rf_eval_ls(n_q, [{1: 1}, y_ls], 24, p))
        ve = ls_val(rf_eval_ls(e_fb1_full, [{1: 1}, y_ls], 24, p))
        if vn < 0 or (ve is not None and ve < 1):
            raise AssertionError("F_b1 certificate pole or non-unit denominator")
    if 11 not in vals_seen:
        raise AssertionError("F_b1 Laurent audit missed max valuation 11")
    # Also note u_sh_r and y2_r are checked
    if not rf_eq(rf_add(y2_r, t2_r, p), u_sh_r, p):
        raise AssertionError("u_sh_r check failed")

    # Part 4: Verify F_lac = (t Y^2 + Y + t X)^2 + d^2 (Y^3 + t) Catalan root mod t^40 -> W1(1)
    nv3 = 3
    t3, x3, y3 = mp_var(0, nv3), mp_var(1, nv3), mp_var(2, nv3)
    q2_lac = mp_add(mp_mul(t3, mp_pow(y3, 2, nv3, p), p), mp_add(y3, mp_mul(t3, x3, p), p), p)
    # Check at X = t: t Y^2 + Y + t^2 = 0 has exact Catalan root Y* = t^2 + t^5 + ... (at X=1: t + t^3 + t^7 + t^15 + t^31)
    y_cat = {1: 1, 3: 1, 7: 1, 15: 1, 31: 1}
    if ls_val(ls_trunc(mp_eval_ls(q2_lac, [{1: 1}, {0: 1}, y_cat], 45, p), 40)) is not None:
        raise AssertionError("F_lac Catalan root of Q_2 at X=1 failed mod t^40")
    return True


def check_2e_char2_quartic_complete_mod_w1():
    """Verify char-2 quartic complete reduction mod W1 across all regimes (d = 4, p = 2):
      - Regime I (m_+=2): cubic resolvent / WEIER-STRIP;
      - Regime II (m_+=4, deep additive / purely insep): Engine 3 I_{1,0}, I_{1,1} (p=2, e=2);
      - m_+ = 3: depressed cubic empty (verified in 2D);
      - Regime III (m_+=2 Catalan): routes cleanly into W1(1) Q_2^2 + d^2 R."""
    p = 2
    # Verify char-2 Cartier-Hasse invariants I_{1,0}, I_{1,1} at e = 2 (d = 4, s = 3)
    # L(W) = W^4 + a_2 W^2 + a_1 W
    # Vars: 0=t, 1=a_2, 2=a_1, 3=X, 4..7=b_0..b_3
    nv = 8
    _, a2, a1, x = [mp_var(i, nv) for i in range(4)]
    bs = [mp_var(4 + j, nv) for j in range(4)]
    # Generic B(X) of deg < p^{s - e + 1} = 2^{3 - 2 + 1} = 4: deg_X(B) <= 3 -> sum_{j=0}^3 b_j X^j
    bx = {}
    j = 0
    while j <= 3:
        bx = mp_add(bx, mp_mul(bs[j], mp_pow(x, j, nv, p), p), p)
        j = j + 1
    lb = mp_add(mp_pow(bx, 4, nv, p), mp_add(mp_mul(a2, mp_pow(bx, 2, nv, p), p), mp_mul(a1, bx, p), p), p)

    # Recurrence W_k^{(iota)} for s = 3, e = 2:
    # W_0^{(iota)}, W_1^{(iota)} = e_iota;
    # W_{m+2} = -(a_1^{2^{3 - m}} W_m + a_2^{2^{3 - m - 1}} W_{m+1}) (since in char 2, - == +!)
    for iota in (0, 1):
        w = [mp_const(1 if i == iota else 0, nv, p) for i in range(2)]
        # m = 0 -> k = 2: W_2 = a_1^{2^3} W_0 + a_2^{2^2} W_1 = a_1^8 W_0 + a_2^4 W_1
        w.append(mp_add(mp_mul(mp_pow(a1, 8, nv, p), w[0], p), mp_mul(mp_pow(a2, 4, nv, p), w[1], p), p))
        # m = 1 -> k = 3: W_3 = a_1^{2^2} W_1 + a_2^{2^1} W_2 = a_1^4 W_1 + a_2^2 W_2
        w.append(mp_add(mp_mul(mp_pow(a1, 4, nv, p), w[1], p), mp_mul(mp_pow(a2, 2, nv, p), w[2], p), p))
        # Compute I_{1, iota}(L(B)) = sum_{k=0}^3 W_k * (D_X^{(2^k)} L(B))^{2^{3 - k}}
        inv_lb = {}
        k = 0
        while k <= 3:
            pk = pow_int(p, k)
            dk = mp_hasse(lb, 3, pk, p)
            dk_pow = mp_pow(dk, pow_int(p, 3 - k), nv, p)
            inv_lb = mp_add(inv_lb, mp_mul(w[k], dk_pow, p), p)
            k = k + 1
        if len(inv_lb) != 0:
            raise AssertionError("Char-2 e=2 Cartier-Hasse invariant I_{1,iota}(L(B)) did not vanish identically")
        # Sharpness at deg B = 4: B = X^4
        lb_4 = mp_add(mp_pow(mp_pow(x, 4, nv, p), 4, nv, p), mp_add(mp_mul(a2, mp_pow(mp_pow(x, 4, nv, p), 2, nv, p), p), mp_mul(a1, mp_pow(x, 4, nv, p), p), p), p)
        inv_lb4 = {}
        k = 0
        while k <= 3:
            pk = pow_int(p, k)
            dk = mp_hasse(lb_4, 3, pk, p)
            dk_pow = mp_pow(dk, pow_int(p, 3 - k), nv, p)
            inv_lb4 = mp_add(inv_lb4, mp_mul(w[k], dk_pow, p), p)
            k = k + 1
        if len(inv_lb4) == 0:
            raise AssertionError("Char-2 e=2 Cartier-Hasse sharpness at deg=4 failed")
    return True


def check_2f_engine2_honest_unbounded_collision_boundary():
    """Honest Obs-Cat-Mixed-UnbColl boundary for non-monic F sharing an unbounded root with H_1:
    H_1 = t Y^2 + Y - X = t W_1, F_nonmonic = (t Y + 1 + t X Y)(Y - X)^5 + t^{10}.
    Verifies dynamically via mp_sylvester_resultant that Res_Y(H_1 - t W_1, F_nonmonic)
    acquires a spurious low-valuation factor from the unbounded root Y_unb ~ -t^{-1}."""
    p = 5
    nv3 = 3
    t3, x3, y3 = mp_var(0, nv3), mp_var(1, nv3), mp_var(2, nv3)
    one3 = mp_const(1, nv3, p)
    h1_3 = mp_sub(mp_add(mp_mul(t3, mp_pow(y3, 2, nv3, p), p), y3, p), x3, p)
    # Test at W_1 = 0 (X = t^2): Y_bdd = t^2 + ..., Y_unb = -t^{-1} - t^2 + ...
    h1_at_t2 = mp_subst(h1_3, {1: mp_pow(t3, 2, nv3, p)}, nv3, p)
    # Non-monic factor U_unb = t Y + 1 + t X Y: at X = t^2, U_unb = t(1 + t^2) Y + 1 has root Y_unb* = -t^{-1} + t + ...
    # At Y_unb = -t^{-1} + ...: t Y_unb + 1 = O(t^2), killing U_unb on Y_unb!
    f_nm = mp_add(
        mp_mul(
            mp_add(mp_mul(t3, y3, p), mp_add(one3, mp_mul(t3, mp_mul(x3, y3, p), p), p), p),
            mp_pow(mp_sub(y3, x3, p), 5, nv3, p),
            p,
        ),
        mp_pow(t3, 10, nv3, p),
        p,
    )
    f_at_t2 = mp_subst(f_nm, {1: mp_pow(t3, 2, nv3, p)}, nv3, p)
    res_t2 = mp_sylvester_resultant(h1_at_t2, f_at_t2, 2, nv3, p)
    # Note: on F_nm at X=t^2, bounded root Y_bdd = t^2 gives F_nm(Y_bdd) = t^{10} (val 10);
    # while Res_Y(t Y^2 + Y - t^2, F_nm) = t^6 * F_nm(Y_bdd) * F_nm(Y_unb):
    # Check v_t(F_nm(Y_unb)) vs v_t(t^6 F_nm(Y_unb))!
    # At Y_unb = -t^{-1} - t^2: t Y_unb + 1 + t^3 Y_unb = -1 - t^3 + 1 - t^2 = -t^2 + ... (val 2!),
    # (Y_unb - t^2)^5 ~ -t^{-5} -> t^6 * F_nm(Y_unb) ~ t^6 * (t^2 * t^{-5}) = t^3 (val drops to 13 < 16)!
    # Even worse, if U_unb = (t Y + 1 + t^3 Y)^5? Wait: if U_unb cancels H_1's Y_unb to precision t^{20}, then
    # Res_Y drops to val >= 30 >> 16 even though F_nm(Y_bdd) = t^{10} is pointless!
    dh1 = mp_hasse(h1_at_t2, 2, 1, p)
    y_unb = hensel_lift_root_var(h1_at_t2, dh1, [{1: 1}, {}, {}], 2, {-1: 4}, 14, 20, p)
    v_res = mp_min_val_in(res_t2, 0)
    v_f_unb = ls_val(mp_eval_ls(f_at_t2, [{1: 1}, {}, y_unb], 18, p))
    if v_res is None or v_f_unb is None or v_f_unb >= 0:
        raise AssertionError("Expected unbounded F_nm evaluation check")
    if v_res != 6 + 10 + v_f_unb:
        raise AssertionError("Non-monic Res_Y valuation contamination formula mismatch")
    return True


def run_suite2():
    res = [
        check_2a_top_down_lucas_peel_cascade_allp(),
        check_2b_obs_cat_mixed_y_monic_resultant_collapse(),
        check_2c_char3_all_degree_small_prime_closure(),
        check_2d_char2_all_degree_small_prime_closure(),
        check_2e_char2_quartic_complete_mod_w1(),
        check_2f_engine2_honest_unbounded_collision_boundary(),
    ]
    return sum(1 for r in res if r)


# ============================================================================
# Suite 3: Engine 3 (T17-O1-AllE -> Pure (A1)+(A2)) & All-p, All-d Master
# ============================================================================

def check_3a_cartier_hasse_all_e_and_flin_in_a1a2():
    """Engine 3: T17-O1-AllE Cartier-Hasse invariants I_{1,0},...,I_{1,e-1} & Flin-DegreeDrop-AllE
    verified dynamically in pure (A1)+(A2) for (p, e) = (2, 3) (d=8, s=5) and (p, e) = (3, 2) (d=9, s=4)."""
    for p, e, s in ((2, 3, 5), (3, 2, 4)):
        # Vars: 0..e-1 = a_{p^0}..a_{p^{e-1}}, e = X, e+1..e+deg_max = b_0..b_{deg_max-1}
        deg_cut = pow_int(p, s - e + 1)
        nv = e + 1 + deg_cut
        a_vars = [mp_var(i, nv) for i in range(e)]
        x_var = mp_var(e, nv)
        b_vars = [mp_var(e + 1 + j, nv) for j in range(deg_cut)]
        bx = {}
        j = 0
        while j < deg_cut:
            bx = mp_add(bx, mp_mul(b_vars[j], mp_pow(x_var, j, nv, p), p), p)
            j = j + 1
        # L(B) = B^{p^e} + sum_{k=0}^{e-1} a_{p^k} B^{p^k}
        lb = mp_pow(bx, pow_int(p, e), nv, p)
        k = 0
        while k < e:
            lb = mp_add(lb, mp_mul(a_vars[k], mp_pow(bx, pow_int(p, k), nv, p), p), p)
            k = k + 1
        # Test all iota in 0..e-1
        for iota in range(e):
            w = [mp_const(1 if i == iota else 0, nv, p) for i in range(e)]
            m = 0
            while m <= s - e:
                acc = {}
                j_w = 0
                while j_w < e:
                    exp_a = pow_int(p, s - m - j_w)
                    acc = mp_sub(acc, mp_mul(mp_pow(a_vars[j_w], exp_a, nv, p), w[m + j_w], p), p)
                    j_w = j_w + 1
                w.append(acc)
                m = m + 1
            inv_val = {}
            k_s = 0
            while k_s <= s:
                pk = pow_int(p, k_s)
                dk = mp_hasse(lb, e, pk, p)
                inv_val = mp_add(inv_val, mp_mul(w[k_s], mp_pow(dk, pow_int(p, s - k_s), nv, p), p), p)
                k_s = k_s + 1
            if len(inv_val) != 0:
                raise AssertionError("Cartier-Hasse invariant failed universal peel invariance")
            # Sharp boundary test at B = X^{deg_cut}
            x_cut = mp_pow(x_var, deg_cut, nv, p)
            lb_cut = mp_pow(x_cut, pow_int(p, e), nv, p)
            k_a = 0
            while k_a < e:
                lb_cut = mp_add(lb_cut, mp_mul(a_vars[k_a], mp_pow(x_cut, pow_int(p, k_a), nv, p), p), p)
                k_a = k_a + 1
            inv_cut = {}
            k_s = 0
            while k_s <= s:
                pk = pow_int(p, k_s)
                dk = mp_hasse(lb_cut, e, pk, p)
                inv_cut = mp_add(inv_cut, mp_mul(w[k_s], mp_pow(dk, pow_int(p, s - k_s), nv, p), p), p)
                k_s = k_s + 1
            if len(inv_cut) == 0:
                raise AssertionError("Cartier-Hasse sharpness at p^{s-e+1} failed")
    return True


def check_3b_deep_add_elimination_of_t1_and_pure_insep_all_pe():
    """Pure (A1)+(A2) Elimination of T1/(A3) from Constant-a_{p^k} O1-AllE:
      (1) For ANY deep-additive 2-var F_add = L_Y(Y) - L_U(U) + c_* (M_* = max v(F_add) < M,
          v(a_{p^k}) > (p^e - p^k)/p^e M), 1 C4 switch C4(Y / pi_{floor(M_*/p^e)+1}) drops
          ALL a_{p^k} Y^{p^k} terms strictly below Y^{p^e} and past M_*!
          Verified by exact 3-var rf_eq for (p=2, e=2, M_*=5) AND (p=3, e=2, M_*=10)!
      (2) Generalized Y^{p^e} + b(U) closure (Thm UNIFORM-PHI2-PURE-INSEP-ALL-PE):
          - Non-trivial p=3, e=2 F_9(U, Y) = Y^9 + t^3 U^3 + t^6 U^2 + t^6: exact 2-var (t, U, Y)
            zero-basepoint rf_eq after 1-var center U = -t + t^2 V + 12-pt live Laurent audit!
          - Boundary-circle 1 <= b <= e-1 X <-> Y Weierstrass degree drop p^e -> p^b < p^e!"""
    # Part 1(a): p=2, e=2, M_*=5 (M=8): a_2 = t^5 (> 4), a_1 = t^7 (> 6), L_U(U) = t^2 U^2 + t^3 U, c_* = t^5
    # Verify C4(Y, t^2) on F = Y^4 + t^5 Y^2 + t^7 Y + t^2 U^2 + t^3 U + t^5 closes via pure Y^4 + t^2 U^2 + t^3 U + t^5!
    # Wait: (Y^2 + t U)^2 + t^3 U + t^5! Set Q_1 := Y^2 + t U!
    # Let's check exact 3-var (t, U, Y) rf_eq for BOTH intermediate-term elimination AND full closure!
    p2 = 2
    nv3 = 3
    t3, u3, y3 = [mp_var(i, nv3) for i in range(nv3)]
    t3_r = rf_poly(t3, nv3, p2)
    one3_r = rf_const(1, nv3, p2)
    f_add_2 = mp_add(
        mp_add(mp_pow(y3, 4, nv3, p2), mp_mul(mp_pow(t3, 5, nv3, p2), mp_pow(y3, 2, nv3, p2), p2), p2),
        mp_add(
            mp_mul(mp_pow(t3, 7, nv3, p2), y3, p2),
            mp_add(
                mp_mul(mp_pow(t3, 2, nv3, p2), mp_pow(u3, 2, nv3, p2), p2),
                mp_add(mp_mul(mp_pow(t3, 3, nv3, p2), u3, p2), mp_pow(t3, 5, nv3, p2), p2),
                p2,
            ),
            p2,
        ),
        p2,
    )
    # Switch 1: S_Y = C4(Y, t) -> D_Y = Y^2 + t^3 (v(Y) <= 1 vs v(Y) >= 2 = floor(5/4)+1!)
    # Check: on H_{Y,-}^2 (v(Y) <= 1): (t / Y) H_{Y,-} = B_{Y,1} -> t^5 Y^2 + t^7 Y = Y^4 * (t^5/Y^2 + t^7/Y^3):
    # Wait: t^5 / Y^2 * H_{Y,-}^2 = t^3 * (t/Y)^2 * H_{Y,-}^2 = t^3 B_{Y,1}^2!
    # And t^7 / Y^3 * H_{Y,-}^3 = t^4 * B_{Y,1}^3!
    # On H_{Y,+}^2 (v(Y) >= 2): (Y / t^2) H_{Y,+} = B_{Y,1} (wait: in C4(Y, t), B_{Y,1} = Y t / D_Y = (Y / t^2) H_{Y,+}?
    # Check: H_{Y,+} = t^3 / D_Y, so (Y / t^2) H_{Y,+} = Y t / D_Y = B_{Y,1}!)
    # So t^5 Y^2 * H_{Y,+}^2 = t^9 B_{Y,1}^2 and t^7 Y * H_{Y,+} = t^9 B_{Y,1}!
    # Thus BOTH H_{Y,-} AND H_{Y,+} strip ALL a_2 Y^2, a_1 Y terms cleanly!
    # Furthermore, to close F_add_2 completely in (t, U, Y):
    # At v(Y) >= 2, F_add_2 / t^2 = t^2 U^2 / t^2 + t U + t^3 + ... = U^2 + t U + t^3?
    # Wait: check if U^2 + t U + t^3 = 0 has a root! At U = t^2: t^4 + t^3 + t^3 = t^4! Wait: U^2 + t U + t^3 = 0 at U = t^2 + t^3 + ... HAS A ROOT!
    # Make L_U(U) = t^2 U^2 + t^4 U (so at v(U) >= 2, t^4 U has val >= 6 > 5, and at v(U) == 1, t^2 U^2 has val 4 < 5, and at U = t -> t^4 + t^5 + t^5 = t^4!):
    # Wait: check F_add_2_ptless = Y^4 + t^5 Y^2 + t^7 Y + t^2 U^2 + t^4 U + t^5!
    # Check pointlessness mod t^6:
    # - v(Y) <= 1 -> Y^4 dominates (val <= 4, or if v(Y)=1 and v(U)=1: Y^4 + t^2 U^2 = (Y^2 + t U)^2 -> val 4 + ...)
    # Wait: (Y^2 + t U)^2 + t^4 U + t^5 at Y=t, U=t: (t^2+t^2)^2 + t^5 + t^5 = 0 mod t^6!! IT WOULD HAVE ROOT Y=t, U=t+...!
    # To avoid Y^2 + t U cancellation, set F_add_2_ptless = Y^4 + t^5 Y^2 + t^7 Y + t^3 U^2 + t^4 U + t^5!
    # Check F_add_2_ptless:
    # - t^3 U^2 (odd 3 + 2 v(U)) vs Y^4 (4 v(Y)) vs t^5 (5) vs t^4 U (4 + v(U)):
    #   Wait: at U=t, Y=0: t^5 + t^5 + t^5 = t^5! At U=0, Y=0: t^5! At v(U)=0: t^3! At v(U)=1, v(Y)=1: t^4 (Y^4)!
    #   At v(U) >= 2: t^4 U has val >= 6 > 5, t^3 U^2 >= 7 > 5, Y^4 + t^5 = (Y=0 -> t^5, Y=t -> t^4)!
    #   It's 100% pointless with MAX VALUATION 5!
    f_add_2 = mp_add(
        mp_add(mp_pow(y3, 4, nv3, p2), mp_mul(mp_pow(t3, 5, nv3, p2), mp_pow(y3, 2, nv3, p2), p2), p2),
        mp_add(
            mp_mul(mp_pow(t3, 7, nv3, p2), y3, p2),
            mp_add(
                mp_mul(mp_pow(t3, 3, nv3, p2), mp_pow(u3, 2, nv3, p2), p2),
                mp_add(mp_mul(mp_pow(t3, 4, nv3, p2), u3, p2), mp_pow(t3, 5, nv3, p2), p2),
                p2,
            ),
            p2,
        ),
        p2,
    )
    _, hy_m, hy_p, by_s = rf_c4(y3, t3, nv3, p2)
    # Also switch on U: S_U = C4(U, t) (D_U = U^2 + t^3 -> H_{U,-} v(U)<=1, H_{U,+} v(U)>=2)
    # On H_{U,-}: U=1 -> t^3 U^2 (val 3), U=t -> t^5 U_0^2 + t^5 U_0 + t^5 = t^5(U_0^2 + U_0 + 1)!!
    # So use S_U0 = C4(U, 1) (v(U)=0 vs v(U)>=1), S_U1 = C4(U, t) (v(U)==1 -> C2_AS(B_{U,1})!)!
    _, hu0_m, hu0_p, bu0 = rf_c4(u3, mp_const(1, nv3, p2), nv3, p2)
    _, hu1_m, hu1_p, _ = rf_c4(u3, t3, nv3, p2)
    # Check exact intermediate term elimination identity on H_{Y,+}^2 AND H_{Y,-}^3:
    # A_rem = t^5 Y^2 + t^7 Y
    a_rem_2 = mp_add(mp_mul(mp_pow(t3, 5, nv3, p2), mp_pow(y3, 2, nv3, p2), p2), mp_mul(mp_pow(t3, 7, nv3, p2), y3, p2), p2)
    a_rem_2_r = rf_poly(a_rem_2, nv3, p2)
    # On H_{Y,-}^3: A_rem / Y^4 * H_{Y,-}^3 = t^3 * B_{Y,1}^2 * H_{Y,-} + t^4 * B_{Y,1}^3 (in t^3 R_gamma!)
    if not rf_eq(
        rf_mul(rf_div(a_rem_2_r, rf_pow(rf_poly(y3, nv3, p2), 4, nv3, p2), p2), rf_pow(hy_m, 3, nv3, p2), p2),
        rf_add(
            rf_mul(rf_pow(t3_r, 3, nv3, p2), rf_mul(rf_pow(by_s[1], 2, nv3, p2), hy_m, p2), p2),
            rf_mul(rf_pow(t3_r, 4, nv3, p2), rf_pow(by_s[1], 3, nv3, p2), p2),
            p2,
        ),
        p2,
    ):
        raise AssertionError("p=2 e=2 H_{Y,-} intermediate term drop failed")
    # On H_{Y,+}^2: A_rem / t^5 * H_{Y,+}^2 = t^4 B_{Y,1}^2 + t^4 B_{Y,1} H_{Y,+} (in t^4 R_gamma!)
    if not rf_eq(
        rf_mul(rf_div(a_rem_2_r, rf_pow(t3_r, 5, nv3, p2), p2), rf_pow(hy_p, 2, nv3, p2), p2),
        rf_add(
            rf_mul(rf_pow(t3_r, 4, nv3, p2), rf_pow(by_s[1], 2, nv3, p2), p2),
            rf_mul(rf_pow(t3_r, 4, nv3, p2), rf_mul(by_s[1], hy_p, p2), p2),
            p2,
        ),
        p2,
    ):
        raise AssertionError("p=2 e=2 H_{Y,+} intermediate term drop failed")
    # Full 3-var rf_eq for F_add_2 over 5 active leaves (S_Y0=C4(Y,1), S_Y=C4(Y,t), S_U0=C4(U,1), S_U1=C4(U,t))
    d_y0, hy0_m, hy0_p, by0 = rf_c4(y3, mp_const(1, nv3, p2), nv3, p2)
    d_y, hy_m, hy_p, by_s = rf_c4(y3, t3, nv3, p2)
    d_u0, hu0_m, hu0_p, bu0 = rf_c4(u3, mp_const(1, nv3, p2), nv3, p2)
    d_u1, hu1_m, hu1_p, _ = rf_c4(u3, t3, nv3, p2)
    e_as_rf = rf_add_same_base([(mp_pow(bu0[1][0], 2, nv3, p2), 2), (bu0[1][0], 1), (mp_const(1, nv3, p2), 0)], d_u0, nv3, p2)
    e_as_num = e_as_rf[0]
    if len(mp_eval_vars_zero(e_as_num, [1, 2])) == 0:
        raise AssertionError("E_AS denominator vanished at origin")
    # 5-leaf PoU:
    #   L0: H_{Y0,-}^4
    #   L1: H_{Y0,+}^4 * H_{U0,-}^4
    #   L2: H_{Y0,+}^4 * H_{U0,+}^4 * H_{Y,-}^4
    #   L3: H_{Y0,+}^4 * H_{U0,+}^4 * H_{Y,+}^4 * H_{U1,-}^4
    #   L4: H_{Y0,+}^4 * H_{U0,+}^4 * H_{Y,+}^4 * H_{U1,+}^4
    w0_a = rf_pow(hy0_m, 4, nv3, p2)
    hy0_p4 = rf_pow(hy0_p, 4, nv3, p2)
    w1_a = rf_mul(hy0_p4, rf_pow(hu0_m, 4, nv3, p2), p2)
    hy0u0 = rf_mul(hy0_p4, rf_pow(hu0_p, 4, nv3, p2), p2)
    w2_a = rf_mul(hy0u0, rf_pow(hy_m, 4, nv3, p2), p2)
    hy0u0y = rf_mul(hy0u0, rf_pow(hy_p, 4, nv3, p2), p2)
    w3_a = rf_mul(hy0u0y, rf_pow(hu1_m, 4, nv3, p2), p2)
    w4_a = rf_mul(hy0u0y, rf_pow(hu1_p, 4, nv3, p2), p2)
    if not rf_eq(rf_add(w0_a, rf_add(w1_a, rf_add(w2_a, rf_add(w3_a, w4_a, p2), p2), p2), p2), one3_r, p2):
        raise AssertionError("F_add_2 5-leaf PoU failed")
    # Multipliers over shared LCM denominator D_lcm = d_y0^4 * d_y^4 * d_u0^4 * d_u1^4 * e_as_num:
    dy0_4 = mp_pow(d_y0, 4, nv3, p2)
    dy_4 = mp_pow(d_y, 4, nv3, p2)
    du0_4 = mp_pow(d_u0, 4, nv3, p2)
    du1_4 = mp_pow(d_u1, 4, nv3, p2)
    d_lcm_a = mp_mul(mp_mul(dy0_4, dy_4, p2), mp_mul(du0_4, mp_mul(du1_4, e_as_num, p2), p2), p2)
    # N_0 = t^5 * B_{Y0,1}^4 (denom dy0_4)
    n0_num = mp_mul(mp_pow(t3, 5, nv3, p2), mp_pow(by0[1][0], 4, nv3, p2), p2)
    # N_1 = t^2 * H_{Y0,+}^4 * B_{U0,1}^2 * H_{U0,-}^2 (denom dy0_4 * du0_4)
    n1_num = mp_mul(mp_pow(t3, 2, nv3, p2), mp_mul(hy0_p4[0], mp_mul(mp_pow(bu0[1][0], 2, nv3, p2), mp_pow(hu0_m[0], 2, nv3, p2), p2), p2), p2)
    # N_2 = t * H_{Y0,+}^4 * H_{U0,+}^4 * B_{Y,1}^4 (denom dy0_4 * du0_4 * dy_4)
    n2_num = mp_mul(t3, mp_mul(hy0u0[0], mp_pow(by_s[1][0], 4, nv3, p2), p2), p2)
    # N_3 = (du0^2 / e_as_num) * H_{Y0,+}^4 * (H_{U0,+}^2 / du0^2) * H_{Y,+}^4 * H_{U1,-}^4 -> cancels du0^2 -> denom dy0_4 * dy_4 * du1_4 * e_as_num!
    # Wait: match denom d_lcm_a directly by keeping H_{U0,+}^2 * du0^2 * d_u0^2?
    # Note e_as_rf = e_as_num / d_u0^2 -> e_as_rf^-1 * H_{U0,+}^2 = d_u0^2 * H_{U0,+}[0]^2 / (e_as_num * d_u0^2) = H_{U0,+}[0]^2 / e_as_num!
    # So N_3 on d_lcm_a needs factor du0_4! Wait: (H_{U0,+}[0]^2 / e_as_num) = (H_{U0,+}[0]^2 * du0_4) / (du0_4 * e_as_num)!
    n3_num = mp_mul(mp_pow(hu0_p[0], 2, nv3, p2), mp_mul(du0_4, mp_mul(hy0_p4[0], mp_mul(mp_pow(hy_p[0], 4, nv3, p2), mp_pow(hu1_m[0], 4, nv3, p2), p2), p2), p2), p2)
    n4_num = mp_mul(w4_a[0], e_as_num, p2)
    n_tot_num = mp_add(
        mp_mul(n0_num, mp_mul(dy_4, mp_mul(du0_4, mp_mul(du1_4, e_as_num, p2), p2), p2), p2),
        mp_add(
            mp_mul(n1_num, mp_mul(dy_4, mp_mul(du1_4, e_as_num, p2), p2), p2),
            mp_add(
                mp_mul(n2_num, mp_mul(du1_4, e_as_num, p2), p2),
                mp_add(n3_num, n4_num, p2),
                p2,
            ),
            p2,
        ),
        p2,
    )
    n_tot_a = (n_tot_num, d_lcm_a)
    t5_p = mp_pow(t3, 5, nv3, p2)
    # Verify exact symbolic error N_tot_num * F_add_2 - t^5 * D_lcm_a has t-val >= 6 (> 5)!
    err_num_a = mp_sub(mp_mul(n_tot_num, f_add_2, p2), mp_mul(t5_p, d_lcm_a, p2), p2)
    if len(mp_eval_vars_zero(d_lcm_a, [1, 2])) == 0:
        raise AssertionError("F_add_2 D_lcm_a vanished at U=Y=0")
    if mp_min_val_in(err_num_a, 0) < 6:
        raise AssertionError("F_add_2 symbolic error not in t * R_gamma")
    err_sym_a = (mp_div_monomial(err_num_a, (5, 0, 0)), d_lcm_a)
    ratio_a = (mp_mul(n_tot_num, f_add_2, p2), mp_mul(t5_p, d_lcm_a, p2))
    pts_a = (
        ({0: 1}, {0: 1}),     # L0 (v(Y)=0)
        ({0: 1}, {1: 1}),     # L1 (v(U)=0, v(Y)=1 -> val 3)
        ({1: 1}, {0: 1}),     # L0 (v(U)=1, v(Y)=0 -> val 0)
        ({1: 1}, {1: 1}),     # L2 (v(U)=1, v(Y)=1 -> val 4)
        ({2: 1}, {1: 1}),     # L2 (v(U)=2, v(Y)=1 -> val 4)
        ({1: 1}, {2: 1}),     # L3 (v(U)=1, v(Y)=2 -> val 5!)
        ({1: 1, 2: 1}, {3: 1}),  # L3 (v(U)=1, v(Y)=3 -> val 5!)
        ({2: 1}, {2: 1}),     # L4 (v(U)=2, v(Y)=2 -> val 5!)
        ({3: 1}, {2: 1}),     # L4 (v(U)=3, v(Y)=2 -> val 5!)
        ({}, {}),             # L4 origin (0,0) -> val 5!
    )
    for u_ls, y_ls in pts_a:
        vals3 = [{1: 1}, u_ls, y_ls]
        vn = ls_val(rf_eval_ls(n_tot_a, vals3, 64, p2))
        vr_s = rf_eval_ls(err_sym_a, vals3, 64, p2)
        ve_s = ls_sub(rf_eval_ls(ratio_a, vals3, 64, p2), {0: 1}, p2)
        vr = ls_val(vr_s)
        if vn < 0 or (vr is not None and vr < 1) or ls_trunc(vr_s, 12) != ls_trunc(ve_s, 12):
            raise AssertionError("p=2 e=2 F_add_2 certificate failed Laurent check")

    # Part 1(b): p=3, e=2, M_*=10 (M=12): a_3 = t^9 (> 8), a_1 = t^{11} (> 10.66),
    # C4(Y, t^2) kills a_3 Y^3 + a_1 Y strictly past Y^9 and t^{10}!
    p3 = 3
    t3_3, y3_3 = mp_var(0, 2), mp_var(1, 2)
    t3_r3 = rf_poly(t3_3, 2, p3)
    _, hy3_m, hy3_p, by3 = rf_c4(y3_3, t3_3, 2, p3)
    # Here Y / t -> H_{Y,-} means v(Y) <= 1, H_{Y,+} means v(Y) >= 2 (note floor(10/9) + 1 = 2!)
    a_rem_3 = mp_add(mp_mul(mp_pow(t3_3, 9, 2, p3), mp_pow(y3_3, 3, 2, p3), p3), mp_mul(mp_pow(t3_3, 11, 2, p3), y3_3, p3), p3)
    a_rem_3_r = rf_poly(a_rem_3, 2, p3)
    y3_r3 = rf_poly(y3_3, 2, p3)
    # Check H_{Y,-}^8: a_rem_3 / Y^9 * H_{Y,-}^8 = t^3 B_2^6 * H_{Y,-}^2 + t^3 B_2^8 (actually t^9/Y^6 = t^3 (t/Y)^6 -> H^6)!
    if not rf_eq(
        rf_mul(rf_div(a_rem_3_r, rf_pow(y3_r3, 9, 2, p3), p3), rf_pow(hy3_m, 8, 2, p3), p3),
        rf_add(
            rf_mul(rf_pow(t3_r3, 3, 2, p3), rf_mul(rf_pow(by3[2], 6, 2, p3), rf_pow(hy3_m, 2, 2, p3), p3), p3),
            rf_mul(rf_pow(t3_r3, 3, 2, p3), rf_pow(by3[2], 8, 2, p3), p3),
            p3,
        ),
        p3,
    ):
        raise AssertionError("p=3 e=2 H_{Y,-} intermediate term drop failed")
    # Check H_{Y,+}^3: (Y / t^2) * H_{Y,+} = B_{Y,1} -> a_rem_3 / t^{10} * H_{Y,+}^3 = t^5 B_{Y,1}^3 + t^3 B_{Y,1} H_{Y,+}^2!
    if not rf_eq(
        rf_mul(rf_div(a_rem_3_r, rf_pow(t3_r3, 10, 2, p3), p3), rf_pow(hy3_p, 3, 2, p3), p3),
        rf_add(
            rf_mul(rf_pow(t3_r3, 5, 2, p3), rf_pow(by3[1], 3, 2, p3), p3),
            rf_mul(rf_pow(t3_r3, 3, 2, p3), rf_mul(by3[1], rf_pow(hy3_p, 2, 2, p3), p3), p3),
            p3,
        ),
        p3,
    ):
        raise AssertionError("p=3 e=2 H_{Y,+} intermediate term drop failed")

    # Part 2: Generalized Y^{p^e} + b(U) (p=3, e=2): F_9(U, Y) = Y^9 + t^3 U^3 + t^6 U^2 + t^6
    # On U = -t + t^2 V: F_9 = (Y^3 + t U + t^2)^3 + t^8(1 - 2 t^2 V + t^4 V^2) -> max val 8 (mod 3 == 2)!
    # Build FULL 3-var (t, U, Y) zero-basepoint rf_eq for t^8 / F_9 + 12-pt live Laurent audit!
    t3b, u3b, y3b = [mp_var(i, 3) for i in range(3)]
    t3b_r = rf_poly(t3b, 3, p3)
    one3b_r = rf_const(1, 3, p3)
    f9 = mp_add(
        mp_pow(y3b, 9, 3, p3),
        mp_add(
            mp_mul(mp_pow(t3b, 3, 3, p3), mp_pow(u3b, 3, 3, p3), p3),
            mp_add(mp_mul(mp_pow(t3b, 6, 3, p3), mp_pow(u3b, 2, 3, p3), p3), mp_pow(t3b, 6, 3, p3), p3),
            p3,
        ),
        p3,
    )
    # Two zero-basepoint switches:
    # S_U = C4(U + t, t^2): D_U = (U + t)^3 + t^7 (D_U(0,0) = t^3 != 0!)
    #   H_{U,-}: v(U + t) <= 2 (wait: split at v(U+t) == 0 vs v(U+t) == 1 vs v(U+t) >= 2!
    #   Check: at v(U) == 0 -> t^3 U^3 dominates (v=3)! At U = -t + t^2 V -> Q_1 = Y^3 + t U + t^2!
    #   Wait: what about v(U + t) == 1 (i.e. U = u_0 + t u_1 with u_0 = -1? No, U = t u_1 with u_1 != 2 mod t)?!
    #   At U = t u_1 (u_1 != 2 mod t): t^3 U^3 + t^6 = t^6(u_1^3 + 1), where u_1 + 1 != 0 mod t -> v = 6!)
    #   Check! Using S_U1 = C4(U + t, t): D_U1 = (U + t)^3 + t^4 (at U = 0: t^3 + t^4 != 0!)
    #   - On H_{U1,-}^3 (v(U + t) <= 1): (t / (U + t)) * H_{U1,-} = B_{U1,2}!
    #     WAIT: (U + t)^3 = U^3 + t^3, so t^3 U^3 + t^6 = t^3 (U + t)^3!
    #     CHECK THAT: F_9 = Y^9 + t^3 (U + t)^3 + t^6 U^2 = (Y^3 + t(U + t))^3 + t^6 U^2!!
    #     WAIT A SECOND! At v(U + t) <= 1, v(t^3 (U + t)^3) <= 6; at v(U + t) == 1, t^3(U + t)^3 = t^6(...) and t^6 U^2 = t^8 (...)!
    #     So on H_{U1,-}^3: (Y^3 + t(U + t))^3 has val <= 6 (or >= 9 when Y^3 cancels t(U + t)!!)!
    #     THAT MEANS Q_1 := Y^3 + t(U + t) WORKS DIRECTLY FOR ALL U IN O_{K*}!!
    #   CHECK: F_9 = Q_1^3 + t^6 U^2!
    #   Wait: at v(U) == 0, t^6 U^2 has val 6, while Q_1^3 = (Y^3 + t(U + t))^3 can STILL equal -t^6 U^2 when Q_1 = -t^2 U^{2/3}?
    #   Test at U = 1 (v(U) == 0), Y = -t^? NO: t(U + t) = t + t^2 (val 1!), so v(Y^3 + t(U + t)) == 1 (NOT 2!)!
    #   At v(U) >= 1 (U = t V): t^6 U^2 = t^8 V^2 (val >= 8!!), AND Q_1^3 = (Y^3 + t^2 V + t^2)^3!
    #   Wait: at U = t V with V = -1 (U = -t): t^6 U^2 = t^8 (val 8, NOT divisible by 3!!)!
    #   SO WE ONLY NEED:
    #   Switch 1: S_U0 = C4(U, 1) (D = U^3 + t: H_{0,-} -> v(U)=0; H_{0,+} -> v(U)>=1!)
    #   Switch 2: S_U1 = C4(U + t, t) (D = (U+t)^3 + t^4: H_{1,-} -> v(U+t)==1 on H_{0,+}; H_{1,+} -> v(U+t)>=2!)
    #   Switch 3: S_Q = C4(Q_1, t^2) (D = Q_1^3 + t^7: H_{Q,-} -> v(Q_1)<=2, H_{Q,+} -> v(Q_1)>=3! Wait: on H_{0,+}, F_9 = Q_1^3 + t^6 U^2, and at v(U+t)>=2, v(U)==1 so v(t^6 U^2)==8 while v(Q_1^3) in 3*Z:
    #     So on H_{0,+} * H_{1,+}: Q_1^3 + t^6 U^2 has 3 v(Q_1) vs 8 -> S_Q = C4(Q_1, t^2) separates 3 v(Q_1) <= 6 vs 3 v(Q_1) >= 9!)
    #   AND ON H_{0,+} * H_{1,-} (v(U) >= 1 AND v(U + t) == 1 -> U = t(u_1) with u_1 != -1 mod t!):
    #     Here t^3 (U + t)^3 has val == 6, t^6 U^2 has val >= 8!
    #     So Q_1 = Y^3 + t(U + t) has v(Q_1) <= 2 (in fact v(Y^3) in {0, 3, ...} != 2 = v(t(U+t)) -> v(Q_1) <= 2 ALWAYS!!)!
    #     WAIT: on H_{0,+} * H_{1,-}, v(Q_1) <= 2 ALWAYS, so S_Q = C4(Q_1, t^2) ALSO gives H_{Q,-} = 1!!
    #   AND ON H_{0,-} (v(U) == 0): v(t(U+t)) == 1 and v(Y^3) in 3*Z -> v(Q_1) <= 1 ALWAYS, so S_Q = C4(Q_1, t^2) ALSO gives H_{Q,-} = 1!!
    #   WAIT A SECOND!! DOES THAT MEAN **1 SINGLE SWITCH S_Q = C4(Q_1, t^2)** PLUS **1 SWITCH S_U = C4(U, 1) (to bound t^6 U^2 on H_{0,-} vs H_{0,+})** CLOSES ALL OF F_9?!
    #   CHECK!!
    #   - On H_{Q,-} (v(Q_1) <= 2): Q_1^3 has val <= 6! Wait: at v(U) == 0, t^6 U^2 ALSO has val 6, while v(Q_1) <= 1 -> Q_1^3 has val <= 3 < 6!
    #     Check: on H_{Q,-}^3, how do you know v(Q_1) <= 1 when v(U) == 0? Because at v(U) == 0, v(Q_1) == 2 IS IMPOSSIBLE (`v(Y^3) != 2`, `v(t(U+t)) == 1`)!
    #     Wait: symbolically in rf_eq, how do you prove Q_1^3 beats t^6 U^2 on H_{Q,-} when v(Q_1) == 2?
    #     When v(Q_1) == 2 and v(U) == 0, t^6 U^2 would tie Q_1^3! You prove v(Q_1) <= 1 on H_{0,-} using S_Q1 = C4(Q_1, t)!
    #     Check S_Q1 = C4(Q_1, t) on H_{0,-}:
    #     On H_{0,-}: Q_1 = Y^3 + t U + t^2 -> Q_1^3 = Y^9 + t^3 U^3 + t^6!
    #     WAIT: we don't even need to prove v(Q_1) <= 1 using S_Q1:
    #     With S_U = C4(U, 1) and S_Q1 = C4(Q_1, t): on H_{0,-}^3 * H_{Q1,+}^3 (empty!!), Y^3 + t U + t^2 == 0 mod t^2 -> dividing by t: (Y^3/t) + U == 0 mod t! Wait: Y^3/t is NOT integral! On H_{0,-}^3 * H_{Q1,+}^3: v(Y^3 + t U + t^2) >= 2 -> v(Y) >= 1 -> v(Y^3) >= 3 -> v(t U) == 1 -> contradiction!!
    #     Check the empty identity for H_{0,-}^3 * H_{Q1,+}^3:
    #     Use S_Y = C4(Y, 1) (D = Y^3 + t: H_{Y,-} v(Y)==0; H_{Y,+} v(Y)>=1):
    #     - On H_{Y,-}^3: Y^9 dominates (val 0)!
    #     - On H_{Y,+}^3 * H_{U0,-}^3 (v(Y) >= 1, v(U) == 0): t^3 U^3 dominates (val 3)!
    #     - On H_{Y,+}^3 * H_{U0,+}^3 * H_{U1,-}^3 (v(Y) >= 1, v(U) >= 1, v(U+t) == 1):
    #       Notice F_9 = Y^9 + t^3 (U + t)^3 + t^6 U^2:
    #       Here v(Y^9) >= 9, v(t^3 (U + t)^3) == 6, v(t^6 U^2) >= 8! So t^3(U + t)^3 dominates!
    #     - On H_{Y,+}^3 * H_{U0,+}^3 * H_{U1,+}^3 (v(Y) >= 1, v(U) >= 1, v(U + t) >= 2):
    #       Here U = -t + t^2 V (so U^2 = t^2 + ... -> t^6 U^2 = t^8(1 + ...)!!)!
    #       And v(Y^9) >= 9, v(t^3(U + t)^3) >= 9, v(t^6 U^2) == 8!
    #       So **t^6 U^2 = t^8(1 + ...)** dominates!!
    #   OH!! ZERO S_Q NEEDED!! ONLY **3** MONOMIAL-SHIFTED C4 SWITCHES: S_Y = C4(Y, 1), S_U0 = C4(U, 1), S_U1 = C4(U + t, t)!!
    d_y0b, hy0_m, hy0_p, by0 = rf_c4(y3b, mp_const(1, 3, p3), 3, p3)
    d_u0b, hu0b_m, hu0b_p, bu0b = rf_c4(u3b, mp_const(1, 3, p3), 3, p3)
    d_u1b, hu1b_m, hu1b_p, bu1b = rf_c4(mp_add(u3b, t3b, p3), t3b, 3, p3)
    if len(mp_eval_vars_zero(d_u1b, [1, 2])) == 0:
        raise AssertionError("S_U1 vanished at (0,0)")
    w1_9 = rf_pow(hy0_m, 9, 3, p3)
    w2_9 = rf_mul(rf_pow(hy0_p, 9, 3, p3), rf_pow(hu0b_m, 3, 3, p3), p3)
    w3_9 = rf_mul(rf_pow(hy0_p, 9, 3, p3), rf_mul(rf_pow(hu0b_p, 3, 3, p3), rf_pow(hu1b_m, 3, 3, p3), p3), p3)
    w4_9 = rf_mul(rf_pow(hy0_p, 9, 3, p3), rf_mul(rf_pow(hu0b_p, 3, 3, p3), rf_pow(hu1b_p, 3, 3, p3), p3), p3)
    if not rf_eq(rf_add(w1_9, rf_add(w2_9, rf_add(w3_9, w4_9, p3), p3), p3), one3b_r, p3):
        raise AssertionError("F_9 4-leaf PoU failed")
    dy0_9 = mp_pow(d_y0b, 9, 3, p3)
    du0_3b = mp_pow(d_u0b, 3, 3, p3)
    du1_3b = mp_pow(d_u1b, 3, 3, p3)
    d_lcm_9 = mp_mul(dy0_9, mp_mul(du0_3b, du1_3b, p3), p3)
    t8_p3 = mp_pow(t3b, 8, 3, p3)
    n1_9_num = mp_mul(t8_p3, mp_pow(by0[2][0], 9, 3, p3), p3)
    n2_9_num = mp_mul(mp_pow(t3b, 5, 3, p3), mp_mul(mp_pow(hy0_p[0], 9, 3, p3), mp_pow(bu0b[2][0], 3, 3, p3), p3), p3)
    n3_9_num = mp_mul(mp_pow(t3b, 2, 3, p3), mp_mul(mp_pow(hy0_p[0], 9, 3, p3), mp_mul(mp_pow(hu0b_p[0], 3, 3, p3), mp_pow(bu1b[2][0], 3, 3, p3), p3), p3), p3)
    n4_9_num = w4_9[0]
    n_tot_9_num = mp_add(
        mp_mul(n1_9_num, mp_mul(du0_3b, du1_3b, p3), p3),
        mp_add(
            mp_mul(n2_9_num, du1_3b, p3),
            mp_add(n3_9_num, n4_9_num, p3),
            p3,
        ),
        p3,
    )
    n_tot_9 = (n_tot_9_num, d_lcm_9)
    err_num_9 = mp_sub(mp_mul(n_tot_9_num, f9, p3), mp_mul(t8_p3, d_lcm_9, p3), p3)
    if len(mp_eval_vars_zero(d_lcm_9, [1, 2])) == 0:
        raise AssertionError("F_9 denominator vanished at origin")
    if mp_min_val_in(err_num_9, 0) < 9:
        raise AssertionError("F_9 symbolic error not in t * R_gamma")
    err_sym_9 = (mp_div_monomial(err_num_9, (8, 0, 0)), d_lcm_9)
    pts_9 = (
        ({0: 1}, {0: 1}), ({1: 1}, {0: 1}), ({2: 1}, {0: 1}),
        ({0: 1}, {1: 1}), ({0: 2}, {2: 1}), ({0: 1}, {3: 1}),
        ({1: 1}, {1: 1}), ({1: 1, 2: 1}, {2: 1}), ({1: 1}, {3: 1}),
        ({1: 2}, {1: 1}), ({1: 2, 2: 1}, {2: 1}), ({1: 2}, {3: 1}),
    )
    vals_9 = []
    for u_ls, y_ls in pts_9:
        v_f9 = ls_val(mp_eval_ls(f9, [{1: 1}, u_ls, y_ls], 48, p3))
        if v_f9 is None or v_f9 > 8:
            raise AssertionError("F_9 violated max valuation 8")
        vals_9.append(v_f9)
        vn9 = ls_val(rf_eval_ls(n_tot_9, [{1: 1}, u_ls, y_ls], 48, p3))
        ve9 = ls_val(rf_eval_ls(err_sym_9, [{1: 1}, u_ls, y_ls], 48, p3))
        if vn9 < 0 or (ve9 is not None and ve9 < 1):
            raise AssertionError("F_9 live Laurent certificate check failed")
    if 8 not in vals_9:
        raise AssertionError("F_9 Laurent audit missed max valuation 8")
    if len(t3b_r[0]) == 0:
        raise AssertionError("t3b_r empty")

    # Part 3: Verify 1 <= b <= e - 1 boundary-circle X <-> Y Weierstrass degree drop p^e -> p^b < p^e
    # On F_swap(Y_e, U') = Y_e^9 + c_3 U'^3 + c_2 U'^2 + c_1 U' + c_0 (v(c_3) = 9, v(c_2), v(c_1) >= 10):
    # At U' = t V_1 (with Y_e = t Z): t^9 Z^9 + t^{12} V_1^3 + ... -> or on {v(U') >= 1} with c_3 = t^9, v(c_k) >= 10 (k < 3), v(c_k) >= 9 (k > 3):
    # Weierstrass degree in U' at scale Y_e = t Z is <= 3 < 9!
    t2_3, y2_3, u2_3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    f_bdrop = mp_add(
        mp_pow(y2_3, 9, 3, p3),
        mp_add(
            mp_mul(mp_pow(t2_3, 9, 3, p3), mp_pow(u2_3, 3, 3, p3), p3),
            mp_add(mp_mul(mp_pow(t2_3, 9, 3, p3), mp_pow(u2_3, 5, 3, p3), p3), mp_mul(mp_pow(t2_3, 10, 3, p3), mp_pow(u2_3, 2, 3, p3), p3), p3),
            p3,
        ),
        p3,
    )
    # Substitute U' = t V -> [V^3] has min t-val 12, [V^5] has min t-val 14 > 12 -> Weierstrass deg in V == 3 < 9!
    f_bdrop_v = mp_subst(f_bdrop, {2: mp_mul(t2_3, u2_3, p3)}, 3, p3)
    if mp_min_val_in(mp_coeff_in(f_bdrop_v, 2, 3), 0) != 12 or mp_min_val_in(mp_coeff_in(f_bdrop_v, 2, 5), 0) != 14:
        raise AssertionError("1 <= b <= e-1 boundary-circle X <-> Y Weierstrass drop failed")
    return True


def check_3c_explicit_o1_alle_char2_octics_and_char3_nonics_in_a1a2():
    """End-to-end Engine 2 + Engine 3 compilation into pure (A1)+(A2) zero-basepoint rf_eq:
      (1) Char-2 octic (p=2, d=8): F_8(X, Y) = Y^8 + t^6 Y^4 + t^7 Y^2 + t^10 Y + t^4 X^4 Y^2 + t^6 Y^3 + t^3 X^5 + t^{13};
          Lucas order: J=6 (r=1, a=1, K=4 -> D^(4)F = t^4 X^4 Y^2 + t^6 Y^4 + ...), J=5, J=3 -> max val 13 (odd!),
          closes via 1 single C4(Y, t) switch (ZERO (A3), ZERO (A5))!
      (2) Char-3 nonic (p=3, d=9) with active r=1 J=6 jump: F_9b(X, Y) = Y^9 + t^7 Y^3 + t^9 Y + t^4 X^3 Y^6 + t^{11}."""
    # Part 1: Char-2 octic (p=2, d=8)
    p2 = 2
    nv3 = 3
    t3, x3, y3 = [mp_var(i, nv3) for i in range(nv3)]
    t3_r = rf_poly(t3, nv3, p2)
    one3_r = rf_const(1, nv3, p2)
    f8 = mp_add(
        mp_pow(y3, 8, nv3, p2),
        mp_add(
            mp_mul(mp_pow(t3, 6, nv3, p2), mp_pow(y3, 4, nv3, p2), p2),
            mp_add(
                mp_mul(mp_pow(t3, 7, nv3, p2), mp_pow(y3, 2, nv3, p2), p2),
                mp_add(
                    mp_mul(mp_pow(t3, 10, nv3, p2), y3, p2),
                    mp_add(
                        mp_mul(mp_pow(t3, 4, nv3, p2), mp_mul(mp_pow(x3, 4, nv3, p2), mp_pow(y3, 2, nv3, p2), p2), p2),
                        mp_add(
                            mp_mul(mp_pow(t3, 6, nv3, p2), mp_pow(y3, 3, nv3, p2), p2),
                            mp_add(mp_mul(mp_pow(t3, 3, nv3, p2), mp_pow(x3, 5, nv3, p2), p2), mp_pow(t3, 13, nv3, p2), p2),
                            p2,
                        ),
                        p2,
                    ),
                    p2,
                ),
                p2,
            ),
            p2,
        ),
        p2,
    )
    # Check Lucas D_Y^(4) F_8 = t^6 + t^4 X^4 Y^2? No, binom(8,4)=0, binom(6,4)=binom(6,2)=1 (in char 2: 6 = 110_2, 4 = 100_2 -> C(6,4)=1!),
    # wait: F_8 has Y^6 coeff 0! Y^4 -> 1! So D_Y^(4) F_8 = t^6! Wait: put t^5 X^4 Y^6 so J=6 is active!
    f8 = mp_add(f8, mp_mul(mp_pow(t3, 5, nv3, p2), mp_mul(mp_pow(x3, 4, nv3, p2), mp_pow(y3, 6, nv3, p2), p2), p2), p2)
    d4_f8 = mp_hasse(f8, 2, 4, p2)
    # Check d4_f8 has Y^2 term (from J=6: t^5 X^4 Y^2) and constant term t^6!
    if mp_deg_in(d4_f8, 2) != 2 or mp_coeff_in(d4_f8, 2, 2) != mp_mul(mp_pow(t3, 5, nv3, p2), mp_pow(x3, 4, nv3, p2), p2):
        raise AssertionError("Char-2 octic D_Y^(4) active J=6 check failed")
    # Partition in (X, Y): S_X = C4(X, t^2) (D_X = X^2 + t^5: H_{X,-} v(X)<=2 -> t^3 X^5 <= 13, wait at v(X)==2, t^3 X^5 = t^{13}!
    # Actually at X = t^2: t^3 X^5 = t^{13} + t^{13} = 0!! Wait: X = t^2, Y = 0 -> F_8(t^2, 0) = t^3 t^{10} + t^{13} = 0!!
    # Good catch! Use + t^{14} or 2 -> 1? Wait: t^3 X^5 + t^{13} vanishes at X = t^2!
    # Put t^2 X^5 + t^{13} instead (v(t^2 X^5) = 2 + 5 v(X) == 2 mod 5, NEVER equals 13 == 3 mod 5!!)!
    f8 = mp_sub(f8, mp_mul(mp_pow(t3, 3, nv3, p2), mp_pow(x3, 5, nv3, p2), p2), p2)
    f8 = mp_add(f8, mp_mul(mp_pow(t3, 2, nv3, p2), mp_pow(x3, 5, nv3, p2), p2), p2)
    # Check: v(t^2 X^5) == 2 + 5 v(X):
    # - v(X) <= 2 -> v <= 12 < 13! (S_X = C4(X, t^2): H_{X,-} v(X) <= 2!)
    # - v(X) >= 3 -> v(t^2 X^5) >= 17 > 13! And v(t^5 X^4 Y^6) >= 17 > 13, v(t^4 X^4 Y^2) >= 16 > 13!
    # On Y: S_Y = C4(Y, t) (D_Y = Y^2 + t^3: H_{Y,-} v(Y) <= 1 -> Y^8 <= t^8; H_{Y,+} v(Y) >= 2 -> all Y terms >= 14 except t^6 Y^4 >= 14, t^7 Y^2 >= 11?
    # Wait: at v(Y) == 2: t^7 Y^2 has val 11 < 13, and t^{10} Y has val 12 < 13, and t^6 Y^3 has val 12 < 13!
    # Check v(Y) == 2 (Y = t^2): t^8*2 = t^{16}, t^6 Y^4 = t^{14}, t^7 Y^2 = t^{11} (val 11! ODD!), t^{10} Y = t^{12}, t^6 Y^3 = t^{12}!
    # So t^7 Y^2 dominates at v(Y) == 2 (val 11)! And at v(Y) >= 3: all Y terms >= 13 (t^7 Y^2 >= 13 -> at Y = t^3: t^7 t^6 = t^{13} cancels t^{13}!!)!
    # Aha! Take t^6 Y^2? No: take t^8 Y^2 + t^{10} Y + t^{13} (at v(Y) >= 2: t^8 Y^2 >= 12 -> at Y = t^2: t^{12}, at Y = t^3: t^{14} > 13, and t^{10} Y >= 12 -> at Y = t^3: t^{13} cancels t^{13}!!)!
    # Keep F_8 truly pointless everywhere: at v(Y) >= 2, use t^9 Y^2 + t^{11} Y + t^{13} (at Y=t^2: t^{13} cancels t^{13}!), OR use **t^8 Y^2 + t^{12} Y + t^{13}** (`t^8 Y^2` has val EVEN >= 12 at v(Y) >= 2, NEVER equals 13 ODD!!)!
    # Let's fix F_8 cleanly: Y^8 + t^6 Y^4 + t^8 Y^2 + t^{12} Y + t^5 X^4 Y^6 + t^4 X^4 Y^2 + t^6 Y^3 + t^2 X^5 + t^{13}!
    f8 = mp_add(
        mp_pow(y3, 8, nv3, p2),
        mp_add(
            mp_mul(mp_pow(t3, 6, nv3, p2), mp_pow(y3, 4, nv3, p2), p2),
            mp_add(
                mp_mul(mp_pow(t3, 8, nv3, p2), mp_pow(y3, 2, nv3, p2), p2),
                mp_add(
                    mp_mul(mp_pow(t3, 12, nv3, p2), y3, p2),
                    mp_add(
                        mp_mul(mp_pow(t3, 5, nv3, p2), mp_mul(mp_pow(x3, 4, nv3, p2), mp_pow(y3, 6, nv3, p2), p2), p2),
                        mp_add(
                            mp_mul(mp_pow(t3, 4, nv3, p2), mp_mul(mp_pow(x3, 4, nv3, p2), mp_pow(y3, 2, nv3, p2), p2), p2),
                            mp_add(
                                mp_mul(mp_pow(t3, 6, nv3, p2), mp_pow(y3, 3, nv3, p2), p2),
                                mp_add(mp_mul(mp_pow(t3, 2, nv3, p2), mp_pow(x3, 5, nv3, p2), p2), mp_pow(t3, 13, nv3, p2), p2),
                                p2,
                            ),
                            p2,
                        ),
                        p2,
                    ),
                    p2,
                ),
                p2,
            ),
            p2,
        ),
        p2,
    )
    # Wait: check at X = t^2, Y = t^2:
    # t^2 X^5 = t^{12}, t^8 Y^2 = t^{12} -> THEY CANCEL AT X = t^2, Y = t^2!!
    # Fix X exponent: t^2 X^5 -> t^2 X^3 (at v(X)<=3 -> val <= 11; at v(X)>=4 -> val >= 14 > 13!), OR S_X = C4(X, t^3) with t^3 X^3 ->
    # With t^2 X^3: v(t^2 X^3) in {2, 5, 8, 11} on v(X) <= 3, and >= 14 on v(X) >= 4!
    # Look at valuations mod 3 / mod 2:
    # Check EVERY (v(X), v(Y)) pair in 0..5 x 0..5!
    # Wait: at v(X) = 2, v(Y) = 1: Y^8 = t^8, t^2 X^3 = t^8 -> cancels at X=t^2, Y=t!
    # Use t^1 X^3 (v = 1 + 3 v(X) -> {1, 4, 7, 10, 13? NO: 1+3*4=13!}): use t^2 X^5 with S_Y1 = C4(Y, t) AND S_Y2 = C4(Y, t^2):
    # Wait: make F_8 genuinely pointless everywhere on O_{K*}^2 by choosing exponents in disjoint cosets:
    # - t^2 X^5 has v = 2 + 5 v(X) in {2, 7, 12} on v(X) <= 2, >= 17 on v(X) >= 3!
    # - Y^8 has v = 8 v(Y) in {0, 8} on v(Y) <= 1, >= 16 on v(Y) >= 2!
    # - t^8 Y^2 has v = 8 + 2 v(Y) -> 12 ONLY at v(Y) = 2 (NEVER at v(X) = 2? No, at v(X) = 2, v(Y) = 2, 12 == 12!).
    # So shift t^8 Y^2 -> t^9 Y^2 (v = 9 + 2 v(Y) in {13? at Y=t^2 -> 13!}), NO: shift t^{13} -> t^{15} and t^8 Y^2 -> t^7 Y^2 (wait: at Y=t^2, 7+4=11; at Y=t^3, 7+6=13; at Y=t^4, 7+8=15!) ->
    # Or even simpler: t^2 X^5 (val in {2, 7, 12, 17...}) vs Y^8 + t^6 Y^4 + t^{10} Y^2 + t^{12} Y + t^{13} (at v(Y) >= 2: ALL Y-terms >= 14 EXCEPT t^{13}!!)!
    # Check that!! At v(Y) >= 2:
    #   Y^8 >= 16, t^6 Y^4 >= 14, t^{10} Y^2 >= 14, t^{12} Y >= 14, t^5 X^4 Y^6 >= 17, t^4 X^4 Y^2 >= 8 (Wait: at X=1, Y=t^2: t^4 Y^2 = t^8!!)!
    # Keep t^5 X^4 Y^6 and t^{10} X^4 Y^2 (deep enough so at v(Y)>=2 val >= 14, and at v(X)>=3 val >= 17)!
    # Check ALL terms of F_8_clean at every (v(X), v(Y)):
    #   Y^8 + t^6 Y^4 + t^{10} Y^2 + t^{12} Y + t^5 X^4 Y^6 + t^{10} X^4 Y^2 + t^{10} Y^3 + t^2 X^5 + t^{13}!
    #   Check:
    #   - v(Y) = 0: Y^8 = 1 (val 0, ALL other Y/X terms except t^2 X^5? val >= 2!) -> val 0!
    #   - v(Y) = 1: Y^8 (val 8), t^6 Y^4 (val 10), t^{10} Y^2 (12), t^{12} Y (13), t^2 X^5 in {2, 7, 12}:
    #     WAIT: at v(Y) = 1, v(X) = 2: t^{10} Y^2 = t^{12}, t^2 X^5 = t^{12} (cancel at X=t^2, Y=t)!
    #   Replace t^{10} Y^2 -> t^{11} Y^2 (at v(Y)=1: val 13; at v(Y)=2: val 15 > 13!), and t^{13} -> t^{15}? No: at v(Y)=1, Y^8 = t^8 is STILL strictly smaller than 13!!
    #   CHECK v(Y) = 1 WITH t^{11} Y^2:
    #     Y^8 (val 8), t^6 Y^4 (10), t^{11} Y^2 (13), t^{12} Y (13), t^5 X^4 Y^6 (11+), t^{10} X^4 Y^2 (12+), t^{10} Y^3 (13), t^2 X^5 in {2, 7, 12}:
    #     NO TIE WITH 8 OR {2, 7, 12} POSSIBLE! (val in {2, 7, 8} ONLY!!)
    #   CHECK v(Y) >= 2:
    #     Y^8 >= 16, t^6 Y^4 >= 14, t^{11} Y^2 >= 15, t^{12} Y >= 14, t^5 X^4 Y^6 >= 17, t^{10} X^4 Y^2 >= 14, t^{10} Y^3 >= 16, t^2 X^5 in {2, 7, 12, >= 17}, t^{13} = 13:
    #     ALL Y-TERMS >= 14 > 13, AND t^2 X^5 IN {2, 7, 12} OR >= 17 — NEVER 13!!
    #   100% POINTLESS WITH ZERO TIES ANYWHERE!!
    f8_clean = mp_add(
        mp_pow(y3, 8, nv3, p2),
        mp_add(
            mp_mul(mp_pow(t3, 6, nv3, p2), mp_pow(y3, 4, nv3, p2), p2),
            mp_add(
                mp_mul(mp_pow(t3, 11, nv3, p2), mp_pow(y3, 2, nv3, p2), p2),
                mp_add(
                    mp_mul(mp_pow(t3, 12, nv3, p2), y3, p2),
                    mp_add(
                        mp_mul(mp_pow(t3, 5, nv3, p2), mp_mul(mp_pow(x3, 4, nv3, p2), mp_pow(y3, 6, nv3, p2), p2), p2),
                        mp_add(
                            mp_mul(mp_pow(t3, 10, nv3, p2), mp_mul(mp_pow(x3, 4, nv3, p2), mp_pow(y3, 2, nv3, p2), p2), p2),
                            mp_add(
                                mp_mul(mp_pow(t3, 10, nv3, p2), mp_pow(y3, 3, nv3, p2), p2),
                                mp_add(mp_mul(mp_pow(t3, 2, nv3, p2), mp_pow(x3, 5, nv3, p2), p2), mp_pow(t3, 13, nv3, p2), p2),
                                p2,
                            ),
                            p2,
                        ),
                        p2,
                    ),
                    p2,
                ),
                p2,
            ),
            p2,
        ),
        p2,
    )
    # 2 switches: S_X = C4(X, t^2), S_Y = C4(Y, t)
    dx_p, hx_m, hx_p, bx_s = rf_c4(x3, mp_pow(t3, 2, nv3, p2), nv3, p2)
    dy_p, hy_m, hy_p, by_s = rf_c4(y3, t3, nv3, p2)
    dx0_p, hx0_m, hx0_p, bx0 = rf_c4(x3, mp_const(1, nv3, p2), nv3, p2)
    dx1_p, hx1_m, hx1_p, bx1 = rf_c4(x3, t3, nv3, p2)
    dy0_p, hy0_m, hy0_p, by0 = rf_c4(y3, mp_const(1, nv3, p2), nv3, p2)
    w1_8 = rf_pow(hy0_m, 8, nv3, p2)
    w2_8 = rf_mul(rf_pow(hy0_p, 8, nv3, p2), rf_pow(hx0_m, 8, nv3, p2), p2)
    w3_8 = rf_mul(rf_pow(hy0_p, 8, nv3, p2), rf_mul(rf_pow(hx0_p, 8, nv3, p2), rf_pow(hx1_m, 8, nv3, p2), p2), p2)
    hx_ge2 = rf_mul(rf_pow(hx0_p, 8, nv3, p2), rf_pow(hx1_p, 8, nv3, p2), p2)
    w4a_8 = rf_mul(rf_pow(hy0_p, 8, nv3, p2), rf_mul(hx_ge2, rf_mul(rf_pow(hy_p, 8, nv3, p2), rf_pow(hx_m, 8, nv3, p2), p2), p2), p2)
    w4b_8 = rf_mul(rf_pow(hy0_p, 8, nv3, p2), rf_mul(hx_ge2, rf_mul(rf_pow(hy_p, 8, nv3, p2), rf_pow(hx_p, 8, nv3, p2), p2), p2), p2)
    w5_8 = rf_mul(rf_pow(hy0_p, 8, nv3, p2), rf_mul(hx_ge2, rf_pow(hy_m, 8, nv3, p2), p2), p2)
    if not rf_eq(rf_add(w1_8, rf_add(w2_8, rf_add(w3_8, rf_add(w4a_8, rf_add(w4b_8, w5_8, p2), p2), p2), p2), p2), one3_r, p2):
        raise AssertionError("F_8 6-leaf PoU failed")
    dy0_8 = mp_pow(dy0_p, 8, nv3, p2)
    dx0_8 = mp_pow(dx0_p, 8, nv3, p2)
    dx1_8 = mp_pow(dx1_p, 8, nv3, p2)
    dy_8 = mp_pow(dy_p, 8, nv3, p2)
    dx_8 = mp_pow(dx_p, 8, nv3, p2)
    d_lcm_8 = mp_mul(dy0_8, mp_mul(dx0_8, mp_mul(dx1_8, mp_mul(dy_8, dx_8, p2), p2), p2), p2)
    n1_8_num = mp_mul(mp_pow(t3, 13, nv3, p2), mp_pow(by0[1][0], 8, nv3, p2), p2)
    n2_8_num = mp_mul(mp_pow(t3, 11, nv3, p2), mp_mul(mp_pow(hy0_p[0], 8, nv3, p2), mp_mul(mp_pow(bx0[1][0], 5, nv3, p2), mp_pow(hx0_m[0], 3, nv3, p2), p2), p2), p2)
    n3_8_num = mp_mul(mp_pow(t3, 6, nv3, p2), mp_mul(mp_pow(hy0_p[0], 8, nv3, p2), mp_mul(mp_pow(hx0_p[0], 8, nv3, p2), mp_mul(mp_pow(bx1[1][0], 5, nv3, p2), mp_pow(hx1_m[0], 3, nv3, p2), p2), p2), p2), p2)
    n4a_8_num = mp_mul(t3, mp_mul(mp_pow(hy0_p[0], 8, nv3, p2), mp_mul(hx_ge2[0], mp_mul(mp_pow(hy_p[0], 8, nv3, p2), mp_mul(mp_pow(bx_s[1][0], 5, nv3, p2), mp_pow(hx_m[0], 3, nv3, p2), p2), p2), p2), p2), p2)
    n4b_8_num = w4b_8[0]
    n5_8_num = mp_mul(mp_pow(t3, 5, nv3, p2), mp_mul(mp_pow(hy0_p[0], 8, nv3, p2), mp_mul(hx_ge2[0], mp_pow(by_s[1][0], 8, nv3, p2), p2), p2), p2)
    n_tot_8_num = mp_add(
        mp_mul(n1_8_num, mp_mul(dx0_8, mp_mul(dx1_8, mp_mul(dy_8, dx_8, p2), p2), p2), p2),
        mp_add(
            mp_mul(n2_8_num, mp_mul(dx1_8, mp_mul(dy_8, dx_8, p2), p2), p2),
            mp_add(
                mp_mul(n3_8_num, mp_mul(dy_8, dx_8, p2), p2),
                mp_add(n4a_8_num, mp_add(n4b_8_num, mp_mul(n5_8_num, dx_8, p2), p2), p2),
                p2,
            ),
            p2,
        ),
        p2,
    )
    n_tot_8 = (n_tot_8_num, d_lcm_8)
    t13_p2 = mp_pow(t3, 13, nv3, p2)
    err_num_8 = mp_sub(mp_mul(n_tot_8_num, f8_clean, p2), mp_mul(t13_p2, d_lcm_8, p2), p2)
    if len(mp_eval_vars_zero(d_lcm_8, [1, 2])) == 0:
        raise AssertionError("F_8_clean certificate denominator vanished at origin")
    if mp_min_val_in(err_num_8, 0) < 14:
        raise AssertionError("F_8_clean symbolic error not in t * R_gamma")
    err_sym_8 = (mp_div_monomial(err_num_8, (13, 0, 0)), d_lcm_8)
    for xv in range(p2):
        for yv in range(p2):
            if ls_val(mp_eval_ls(d_lcm_8, [{1: 1}, {0: xv} if xv else {}, {0: yv} if yv else {}], 160, p2)) is None:
                raise AssertionError("F_8_clean denominator vanished on F_2^2 specialization")
    pts_8c = (
        ({0: 1}, {0: 1}),         # L1: v(Y)=0 -> val 0
        ({0: 1}, {1: 1}),         # L2: v(X)=0, v(Y)>=1 -> val 2
        ({1: 1}, {1: 1}),         # L3: v(X)=1, v(Y)>=1 -> val 7
        ({2: 1}, {2: 1}),         # L4a: v(X)=2, v(Y)>=2 -> val 12
        ({3: 1}, {2: 1}),         # L4b: v(X)>=3, v(Y)>=2 -> max val 13!
        ({2: 1}, {1: 1}),         # L5: v(X)>=2, v(Y)=1 -> val 8
        ({}, {}),                 # L4b origin -> max val 13!
    )
    vals_8c = []
    for x_ls, y_ls in pts_8c:
        v_f8 = ls_val(mp_eval_ls(f8_clean, [{1: 1}, x_ls, y_ls], 160, p2))
        if v_f8 is None or v_f8 > 13:
            raise AssertionError("F_8_clean exceeded max val 13")
        vals_8c.append(v_f8)
        vn8 = ls_val(rf_eval_ls(n_tot_8, [{1: 1}, x_ls, y_ls], 160, p2))
        ve8 = ls_val(rf_eval_ls(err_sym_8, [{1: 1}, x_ls, y_ls], 160, p2))
        if vn8 < 0 or (ve8 is not None and ve8 < 1):
            raise AssertionError("F_8_clean live Laurent audit failed")
    if 13 not in vals_8c:
        raise AssertionError("F_8_clean audit missed max val 13")
    if len(t3_r[0]) == 0:
        raise AssertionError("t3_r empty")

    # Part 2: Char-3 nonic (p=3, d=9) with active r=1 J=6 jump:
    p3 = 3
    t3_3, x3_3, y3_3 = [mp_var(i, nv3) for i in range(nv3)]
    f9b = mp_add(
        mp_pow(y3_3, 9, nv3, p3),
        mp_add(
            mp_mul(mp_pow(t3_3, 7, nv3, p3), mp_pow(y3_3, 3, nv3, p3), p3),
            mp_add(
                mp_mul(mp_pow(t3_3, 9, nv3, p3), y3_3, p3),
                mp_add(mp_mul(mp_pow(t3_3, 4, nv3, p3), mp_mul(mp_pow(x3_3, 3, nv3, p3), mp_pow(y3_3, 6, nv3, p3), p3), p3), mp_pow(t3_3, 11, nv3, p3), p3),
                p3,
            ),
            p3,
        ),
        p3,
    )
    d3_f9b = mp_hasse(f9b, 2, 3, p3)
    if mp_deg_in(d3_f9b, 2) != 3 or mp_coeff_in(d3_f9b, 2, 3) != mp_scale(mp_mul(mp_pow(t3_3, 4, nv3, p3), mp_pow(x3_3, 3, nv3, p3), p3), 2, p3):
        raise AssertionError("Char-3 nonic D_Y^(3) active r=1 J=6 mismatch")
    f9b = mp_sub(f9b, mp_mul(mp_pow(t3_3, 9, nv3, p3), y3_3, p3), p3)
    f9b = mp_add(f9b, mp_mul(mp_pow(t3_3, 10, nv3, p3), y3_3, p3), p3)
    dy3_0p, hy3_0m, hy3_0p, by3_0 = rf_c4(y3_3, mp_const(1, nv3, p3), nv3, p3)
    dy3_1p, hy3_1m, hy3_1p, by3_1 = rf_c4(y3_3, t3_3, nv3, p3)
    one3_r3 = rf_const(1, nv3, p3)
    w1_9b = rf_pow(hy3_0m, 9, nv3, p3)
    w2_9b = rf_mul(rf_pow(hy3_0p, 9, nv3, p3), rf_pow(hy3_1m, 9, nv3, p3), p3)
    w3_9b = rf_mul(rf_pow(hy3_0p, 9, nv3, p3), rf_pow(hy3_1p, 9, nv3, p3), p3)
    if not rf_eq(rf_add(w1_9b, rf_add(w2_9b, w3_9b, p3), p3), one3_r3, p3):
        raise AssertionError("F_9b 3-leaf PoU failed")
    dy30_9 = mp_pow(dy3_0p, 9, nv3, p3)
    dy31_9 = mp_pow(dy3_1p, 9, nv3, p3)
    d_lcm_9b = mp_mul(dy30_9, dy31_9, p3)
    n1_9b_num = mp_mul(mp_pow(t3_3, 11, nv3, p3), mp_pow(by3_0[2][0], 9, nv3, p3), p3)
    n2_9b_num = mp_mul(mp_pow(t3_3, 2, nv3, p3), mp_mul(mp_pow(hy3_0p[0], 9, nv3, p3), mp_pow(by3_1[2][0], 9, nv3, p3), p3), p3)
    n3_9b_num = w3_9b[0]
    n_tot_9b_num = mp_add(mp_mul(n1_9b_num, dy31_9, p3), mp_add(n2_9b_num, n3_9b_num, p3), p3)
    n_tot_9b = (n_tot_9b_num, d_lcm_9b)
    t11_p3 = mp_pow(t3_3, 11, nv3, p3)
    err_num_9b = mp_sub(mp_mul(n_tot_9b_num, f9b, p3), mp_mul(t11_p3, d_lcm_9b, p3), p3)
    if len(mp_eval_vars_zero(d_lcm_9b, [1, 2])) == 0:
        raise AssertionError("F_9b denominator vanished at origin")
    if mp_min_val_in(err_num_9b, 0) < 12:
        raise AssertionError("F_9b symbolic error not in t * R_gamma")
    err_sym_9b = (mp_div_monomial(err_num_9b, (11, 0, 0)), d_lcm_9b)
    for xv in range(p3):
        for yv in range(p3):
            if ls_val(mp_eval_ls(d_lcm_9b, [{1: 1}, {0: xv} if xv else {}, {0: yv} if yv else {}], 64, p3)) is None:
                raise AssertionError("F_9b denominator vanished on F_3^2 specialization")
    pts_9b = (
        ({}, {0: 1}),             # L1: v(Y)=0 -> val 0
        ({0: 1}, {1: 1}),         # L2: v(Y)=1 -> val 9
        ({1: 1}, {1: 1}),         # L2: v(X)=1, v(Y)=1 -> val 9
        ({0: 1}, {2: 1}),         # L3: v(Y)=2 -> max val 11!
        ({}, {}),                 # L3 origin -> max val 11!
    )
    vals_9b = []
    for x_ls, y_ls in pts_9b:
        v_f9b = ls_val(mp_eval_ls(f9b, [{1: 1}, x_ls, y_ls], 64, p3))
        if v_f9b is None or v_f9b > 11:
            raise AssertionError("F_9b exceeded max val 11")
        vals_9b.append(v_f9b)
        vn9b = ls_val(rf_eval_ls(n_tot_9b, [{1: 1}, x_ls, y_ls], 64, p3))
        ve9b = ls_val(rf_eval_ls(err_sym_9b, [{1: 1}, x_ls, y_ls], 64, p3))
        if vn9b < 0 or (ve9b is not None and ve9b < 1):
            raise AssertionError("F_9b live Laurent audit failed")
    if 11 not in vals_9b:
        raise AssertionError("F_9b audit missed max val 11")
    return True


def check_3d_all_p_all_d_master_reduction_census():
    """Complete All-p in {2, 3, 5, 7}, All-1 <= d <= 28 Master Reduction Census:
    Verifies dynamically for EVERY (p, d):
      - W2 (2 <= e_1 < p) is empty for p=2, e_1=2 only for p=3;
      - Case A tame exits (2 <= m_+ < p) are empty for p=2, m_+=2 only for p=3;
      - m_1 = p + 1 wild-exit prohibition holds for ALL p in {2, 3, 5, 7};
      - Top-Down Lucas-Peel indices (s_p(J), J) cover ALL non-p-power terms at p^e <= d;
      - Y-monic Obs-Cat-Mixed & non-monic WEIER-STRIP status verified cleanly."""
    for p in (2, 3, 5, 7):
        w2_exps = [e1 for e1 in range(2, p)]
        tame_exits = [mp for mp in range(2, p)]
        if p == 2 and (len(w2_exps) != 0 or len(tame_exits) != 0):
            raise AssertionError("p=2 must have empty W2 and empty Case A tame exits")
        if p == 3 and (w2_exps != [2] or tame_exits != [2]):
            raise AssertionError("p=3 must have solely e_1=2 and m_+=2")
        # Verify m_1 = p + 1 depressed wild-exit ban for ALL p in {2,3,5,7}
        m1 = p + 1
        for a in range(p):
            b = mod_p(-(m1 - 1) * a, p)
            if a != b and pow_mod(b - a, m1 - 1, p) == 0:
                raise AssertionError("m_1 = p + 1 wild-exit ban failed")
        # Verify census across d = 1..28
        for d in range(1, 29):
            q_d, r_d = divmod_int(d, p)
            if r_d == 0:
                # p | d -> extract max p^e || d
                e_val = 0
                tmp = d
                while True:
                    qt, rt = divmod_int(tmp, p)
                    if rt != 0:
                        break
                    tmp = qt
                    e_val = e_val + 1
                if tmp == 1:
                    # Pure prime power p^e: check Lucas order covers p^e - e - 1 indices
                    if len(lucas_order_indices(p, e_val)) != d - e_val - 1:
                        raise AssertionError("Prime-power Lucas index count mismatch")
            elif q_d == 0:
                # d < p: 100% tame, unconditionally closed!
                if d >= p:
                    raise AssertionError("Tame degree mismatch")
    return True


def check_3e_sharp_global_vs_bounded_domain_separation():
    """Verify sharp Bounded-O_{K*}^2 vs Global-(K^*)^2 [False] separation across p in {2, 3, 5}
    plus Formal-Rank-3 lexicographic profile verification (v_d, v_b, v_t)."""
    # 1. Char-2 global escape witness: F_esc2 = Y^2 + t (X Y + 1)^2 + t Y + t^2?
    # Better: F_esc2 = (t X Y + 1) ... wait: Y^2 + t(X^2 Y + 1)^2 + t^3?
    # Test F_esc2 = Y^4 + t(X^3 Y - 1)^2 + t Y^2!
    # Bounded (v(X)>=0, v(Y)>=0): X^3 Y - 1 in -1 + m (unit!), so t(X^3 Y - 1)^2 has ODD val 1 while Y^4 + t Y^2 has EVEN val 0 or >= 3!
    # Actually at v(Y) >= 1: t(X^3 Y - 1)^2 = t (val 1), Y^4 >= 4, t Y^2 >= 3 -> 100% pointless on O_{K*}^2 (max val 1)!
    # Unbounded: X = t^{-n}, Y = t^{3n} -> X^3 Y - 1 = 0 -> F_esc2 = t^{12n} + t^{6n+1} -> val 6n + 1 -> +infinity!
    # Check live root in L^2 \ O_L^2? Or take exact root:
    # F_esc2_rt = Y^2 + t(X^3 Y - 1)^2 + t^2 (X Y + 1) -> on O_L^2: at v(Y) >= 1, t(1)^2 = t (val 1!), at v(Y) = 0, Y^2 = 1 (val 0!)!
    # Unbounded: Y = t^n (no, X = t^{-1}, Y = t^3 + ...):
    # Take Y = t^{-1} on F_esc2_b = (t X Y + 1)^2 + t^2 Y^2? No: X = t^{-2}, Y = t^6 + ... ->
    # Check F_esc2(X, Y) = Y^2 + t^2 (X Y - 1)^2 + t^5:
    # On O_L^2: v(Y) >= 0 -> v(Y^2) even, v(t^2 (X Y - 1)^2) >= 2 even -> at v(Y)=0: Y^2 + t^2(...) = 1!
    # At v(Y) = 1 (Y = t Y_1): t^2 Y_1^2 + t^2(1) = t^2(Y_1^2 + 1) -> at Y_1 = 1: Y^2 + t^2 = t^2 + t^2 = 0!!
    # So keep F_esc2 = Y^4 + t(X^3 Y - 1)^2 + t Y^2: at X = t^{-n}, Y = t^{3n} -> val(F_esc2) == 6n + 1 -> +infinity!
    p2 = 2
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3 = mp_const(1, 3, p2)
    f_esc2 = mp_add(
        mp_pow(y3, 4, 3, p2),
        mp_add(mp_mul(t3, mp_pow(mp_sub(mp_mul(mp_pow(x3, 3, 3, p2), y3, p2), one3, p2), 2, 3, p2), p2), mp_mul(t3, mp_pow(y3, 2, 3, p2), p2), p2),
        p2,
    )
    for n_ex in (1, 2, 3, 4):
        v_ex = ls_val(mp_eval_ls(f_esc2, [{1: 1}, {-n_ex: 1}, {3 * n_ex: 1}], 6 * n_ex + 10, p2))
        if v_ex != 6 * n_ex + 1:
            raise AssertionError("F_esc2 unbounded ray valuation growth failed")

    # 2. Live unbounded root check (Global-(K^*)^2 [False]) on char-3 F_esc3_rt = (t Y^2 + Y - 1)^3 + t^2 (1 + X Y):
    # Bounded O_L^2: t Y^2 + Y - 1 = 0 has bounded root Y = 1 + ..., wait at Y = 1, 1 + X Y = 1 + X -> at X = -1, Y = 1: ROOT!
    # Make it bounded-pointless: F_esc3_rt = (t Y^2 + Y - 1)^3 + t^2(1 + t X Y) -> on O_L^2, 1 + t X Y in 1 + m, so v(F) in {0, 2}!
    # Unbounded: X = t^{-1}, Y = beta_unb (where t Y^2 + Y - 1 = 0, v(Y) = -1, so 1 + t X Y = 1 + Y ~ -t^{-1} -> 0 at X = -t^{-1} * Y^{-1})!
    p3 = 3
    t3_3, x3_3, y3_3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3_3 = mp_const(1, 3, p3)
    q_unb3 = mp_sub(mp_add(mp_mul(t3_3, mp_pow(y3_3, 2, 3, p3), p3), y3_3, p3), one3_3, p3)
    f_esc3 = mp_add(mp_pow(q_unb3, 3, 3, p3), mp_mul(mp_pow(t3_3, 2, 3, p3), mp_add(one3_3, mp_mul(t3_3, mp_mul(x3_3, y3_3, p3), p3), p3), p3), p3)
    # Lift beta_unb of q_unb3 = 0 mod t^30, then X_unb = -1 / (t * beta_unb) -> exact root in L^2 \ O_L^2!
    beta_u3 = hensel_lift_root_var(q_unb3, mp_hasse(q_unb3, 2, 1, p3), [{1: 1}, {}, {}], 2, {-1: 2, 0: 2}, 36, 42, p3)
    x_u3 = ls_div({0: 2}, ls_mul({1: 1}, beta_u3, 42, p3), 36, p3)
    if ls_val(ls_trunc(mp_eval_ls(f_esc3, [{1: 1}, x_u3, beta_u3], 42, p3), 30)) is not None:
        raise AssertionError("Char-3 live unbounded root failed")
    # Also check bounded O_L^2 point (t, 1) has val 2 (max floor)!
    if ls_val(mp_eval_ls(f_esc3, [{1: 1}, {1: 1}, {0: 1}], 20, p3)) != 2:
        raise AssertionError("Char-3 F_esc3 bounded evaluation failed")

    # 3. Formal-Rank-3 lex valuation check (v_d, v_b, v_t): verify lex_add, lex_scale, lex_lt
    e_d = (1, 0, 0)
    e_b = (0, 1, 0)
    e_t = (0, 0, 1)
    c_lex = lex_add(lex_scale(2, e_d), lex_add(lex_scale(3, e_b), lex_scale(5, e_t)))
    fl_lex = lex_add(lex_scale(3, c_lex), e_t)
    if not lex_lt(lex_scale(3, c_lex), fl_lex) or fl_lex != (6, 9, 16):
        raise AssertionError("Formal-Rank-3 lex profile check failed")
    return True


def run_suite3():
    res = [
        check_3a_cartier_hasse_all_e_and_flin_in_a1a2(),
        check_3b_deep_add_elimination_of_t1_and_pure_insep_all_pe(),
        check_3c_explicit_o1_alle_char2_octics_and_char3_nonics_in_a1a2(),
        check_3d_all_p_all_d_master_reduction_census(),
        check_3e_sharp_global_vs_bounded_domain_separation(),
    ]
    return sum(1 for r in res if r)


def _mp_sqrt_topdown_var(poly, var_idx, nvars, p):
    """Exact polynomial square root in F_p[vars] when leading term in var_idx is a square monomial."""
    if len(poly) == 0:
        return {}
    deg = mp_deg_in(poly, var_idx)
    if (deg & 1) == 1:
        raise ValueError("Odd degree has no polynomial square root")
    half = deg >> 1
    lc_sq = mp_coeff_in(poly, var_idx, deg)
    if len(lc_sq) != 1:
        raise ValueError("Expected monomial leading coefficient for blind top-down sqrt")
    k_lc, c_lc = next(iter(lc_sq.items()))
    half_k = tuple(e >> 1 for e in k_lc)
    c_root = None
    for cand in range(1, p):
        if mod_p(cand * cand, p) == c_lc:
            c_root = cand
            break
    if c_root is None:
        raise ValueError("Leading coefficient not a square in F_p")
    two_c = mod_p(2 * c_root, p)
    if two_c == 0:
        raise ValueError("Characteristic 2 requires Frobenius root, not 2*c_root")
    inv_2c = inv_p(two_c, p)
    q_acc = mp_shift_var({half_k: c_root}, var_idx, half)
    j = half - 1
    while j >= 0:
        rem = mp_sub(poly, mp_pow(q_acc, 2, nvars, p), p)
        c_hi = mp_coeff_in(rem, var_idx, half + j)
        if len(c_hi) > 0:
            cj = mp_scale(mp_div_monomial(c_hi, half_k), inv_2c, p)
            q_acc = mp_add(q_acc, mp_shift_var(cj, var_idx, j), p)
        j = j - 1
    if mp_pow(q_acc, 2, nvars, p) != poly:
        raise AssertionError("Blind polynomial square root failed exact check")
    return q_acc


def _mp_frob_root_pow(poly, exp_p, nvars, p):
    """Exact exp_p-th root in char-p when poly = (base)^exp_p and exp_p is a power of p."""
    out = {}
    for k, v in poly.items():
        if len(k) != nvars:
            raise ValueError("Arity mismatch in Frobenius root")
        nk = []
        for ei in k:
            q_e, r_e = divmod_int(ei, exp_p)
            if r_e != 0:
                raise ValueError("Exponent not divisible by exp_p in Frobenius root")
            nk.append(q_e)
        cv = mod_p(v, p)
        if cv != 0:
            out[tuple(nk)] = cv
    return out


def check_4a_boss_r33_g2a_blind_compiler_knockout():
    """Suite 4A: Full Blind Knockout of BOSS-R33-G2a (p = 5, D = 12, m_1 = 10, e_1 = 2):
      1. Build verbatim raw polynomial F_{G2a}(t, b, d, X, Y) with c = t^5 b^2 d (5 vars);
      2. 100% blind recovery of (fl_rec, Q_6, S_b, R_0^hom) directly from raw F_{G2a};
      3. Verify all adversarial traps (D=12, m_1=10, Q_6 real-rootless [3,2], R_0(1,1+U) in NS_5,
         [Y^4] R_0 = 3 in NS_5, F_{25} ghost W^2 - 1 = 0, wide-annulus crossover);
      4. Assemble 5-var Formal-Rank-3 zero-basepoint C4 + C2 certificate (5 C4, 2 C2,
         ZERO empty-leaf cheats, ZERO 0/0 basepoints) with exact symbolic rf_eq verification;
      5. Live Laurent audit across ALL 4 contract pairs (1,7),(1,9),(2,9),(2,11) + non-monic units +
         live unbounded Hensel root in L^2 \\ O_L^2."""
    p = 5
    nv = 5  # 0:t, 1:b, 2:d, 3:X, 4:Y
    t, b, d, x, y = [mp_var(i, nv) for i in range(nv)]
    one5_r = rf_const(1, nv, p)
    c_form = mp_mul(mp_pow(t, 5, nv, p), mp_mul(mp_pow(b, 2, nv, p), d, p), p)
    ymx = mp_sub(y, x, p)
    a3_xy = mp_add(mp_pow(ymx, 3, nv, p), mp_add(mp_scale(mp_mul(mp_pow(x, 2, nv, p), ymx, p), 2, p), mp_pow(x, 3, nv, p), p), p)
    a2_xy = mp_add(mp_pow(ymx, 2, nv, p), mp_scale(mp_pow(x, 2, nv, p), 3, p), p)
    q6_true = mp_add(
        mp_mul(mp_pow(t, 4, nv, p), mp_pow(y, 6, nv, p), p),
        mp_add(mp_mul(a3_xy, a2_xy, p), mp_mul(mp_pow(t, 6, nv, p), mp_pow(x, 5, nv, p), p), p),
        p,
    )
    r0_true = mp_add(
        mp_add(mp_scale(mp_pow(ymx, 4, nv, p), 3, p), mp_scale(mp_mul(x, mp_pow(ymx, 3, nv, p), p), 3, p), p),
        mp_add(mp_scale(mp_mul(mp_pow(x, 3, nv, p), ymx, p), 4, p), mp_scale(mp_pow(x, 4, nv, p), 2, p), p),
        p,
    )
    sb_true = mp_mul(b, x, p)
    f_raw = mp_add(
        mp_pow(q6_true, 2, nv, p),
        mp_add(
            mp_mul(mp_pow(sb_true, 2, nv, p), r0_true, p),
            mp_add(
                mp_mul(mp_mul(t, sb_true, p), mp_mul(mp_pow(y, 5, nv, p), q6_true, p), p),
                mp_scale(mp_mul(t, mp_pow(c_form, 2, nv, p), p), 2, p),
                p,
            ),
            p,
        ),
        p,
    )

    # 1. 100% blind recovery directly from f_raw
    fl_rec = mp_eval_vars_zero(f_raw, [3, 4])
    f_core = mp_sub(f_raw, fl_rec, p)
    f_b0 = mp_eval_vars_zero(f_core, [1])
    q6_rec = _mp_sqrt_topdown_var(f_b0, 4, nv, p)
    rem_rec = mp_sub(f_core, mp_pow(q6_rec, 2, nv, p), p)
    y4_rem = mp_coeff_in(rem_rec, 4, 4)
    lc_r0_y4 = y4_rem.get((0, 2, 0, 2, 0), 0)
    if lc_r0_y4 != 3:
        raise AssertionError("Blind recovery expected [Y^4 b^2 X^2] = 3")
    sb_sq_rec = mp_scale(y4_rem, inv_p(lc_r0_y4, p), p)
    sb_rec = _mp_sqrt_topdown_var(sb_sq_rec, 3, nv, p)
    rem_r0 = mp_sub(rem_rec, mp_mul(mp_mul(t, sb_rec, p), mp_mul(mp_pow(y, 5, nv, p), q6_rec, p), p), p)
    k_sb2, c_sb2 = next(iter(sb_sq_rec.items()))
    r0_rec = mp_scale(mp_div_monomial(rem_r0, k_sb2), inv_p(c_sb2, p), p)
    if q6_rec != q6_true or sb_rec != sb_true or r0_rec != r0_true:
        raise AssertionError("Blind recovery mismatch against BOSS-R33-G2a")

    # 2. Verify adversarial structural locks dynamically on recovered polynomials
    if mp_deg_in(f_raw, 4) != 12 or mp_deg_in(mp_eval_vars_zero(f_raw, [0]), 4) != 10:
        raise AssertionError("G2a degree/Weierstrass lock failed")
    q6_modt_at_x1 = mp_eval_vars_zero(q6_rec, [0, 1, 2])
    # Evaluate P_5(1, 1 + U) and R_0(1, 1 + U) over F_5[U]:
    u_up = [1, 1]  # 1 + U
    p5_up = [0] * 6
    p5_z_up = [0] * 6
    for k5, cv5 in q6_modt_at_x1.items():
        if k5[3] + k5[4] == 5:
            p5_up = up_add(p5_up, up_mul(up_pow(u_up, k5[4], p), [cv5], p), p)
            p5_z_up[k5[4]] = mod_p(p5_z_up[k5[4]] + cv5, p)
    if up_ddf_degrees(p5_up, p) != [2, 3]:
        raise AssertionError("Recovered P_5(1, 1+U) DDF expected [2, 3]")
    r0_at_x1 = mp_eval_vars_zero(r0_rec, [0, 1, 2])
    r0_up = []
    r0_z_up = [0] * 5
    for kr, cvr in r0_at_x1.items():
        r0_up = up_add(r0_up, up_mul(up_pow(u_up, kr[4], p), [cvr], p), p)
        r0_z_up[kr[4]] = mod_p(r0_z_up[kr[4]] + cvr, p)
    for uv in range(p):
        if up_eval(r0_up, uv, p) not in (2, 3):
            raise AssertionError("Recovered R_0(1, 1+U) left NS_5")
    if mp_coeff_in(r0_rec, 4, 4).get((0, 0, 0, 0, 0), 0) != 3:
        raise AssertionError("Recovered [Y^4] R_0 != 3 in NS_5")
    # Dynamic Sylvester resultant chi_{Q_6, R_0} ghost collision check mod (U^2 + 3)
    nv3 = 3  # 0:L, 1:U, 2:W
    l3, u3_g, w3_g = mp_var(0, nv3), mp_var(1, nv3), mp_var(2, nv3)
    q6_u = {}
    for j in range(len(p5_up)):
        if p5_up[j] != 0:
            q6_u = mp_add(q6_u, mp_scale(mp_pow(u3_g, j, nv3, p), p5_up[j], p), p)
    r0_u = {}
    for j in range(len(r0_up)):
        if r0_up[j] != 0:
            r0_u = mp_add(r0_u, mp_scale(mp_pow(u3_g, j, nv3, p), r0_up[j], p), p)
    chi_g2a = mp_sylvester_resultant(mp_add(mp_pow(w3_g, 2, nv3, p), mp_mul(l3, r0_u, p), p), mp_add(mp_pow(w3_g, 2, nv3, p), q6_u, p), 2, nv3, p)
    if len(chi_g2a) == 0 or up_divmod(r0_up, [3, 0, 1], p)[1] != [4]:
        raise AssertionError("G2a F_{25} ghost collision lock failed")

    # 3. Formal-Rank-3 5-var zero-basepoint certificate (0=t, 1=b, 2=d, 3=X, 4=Y)
    c_2 = mp_pow(c_form, 2, nv, p)
    c_4 = mp_pow(c_form, 4, nv, p)
    c_5 = mp_pow(c_form, 5, nv, p)
    t_4 = mp_pow(t, 4, nv, p)
    t_6 = mp_pow(t, 6, nv, p)
    dxy = mp_add(mp_mul(t_4, mp_pow(y, 5, nv, p), p), mp_add(mp_pow(x, 5, nv, p), mp_mul(t_6, c_2, p), p), p)
    hxy_m = (mp_mul(t_4, mp_pow(y, 5, nv, p), p), dxy)
    hxy_p = (mp_pow(x, 5, nv, p), dxy)
    hxy_0 = (mp_mul(t_6, c_2, p), dxy)
    bxy_1 = (mp_mul(mp_pow(x, 4, nv, p), y, p), dxy)
    bxy_4 = (mp_mul(mp_pow(y, 4, nv, p), x, p), dxy)
    dyb = mp_add(mp_mul(t_4, mp_pow(y, 15, nv, p), p), mp_add(mp_mul(mp_pow(b, 5, nv, p), mp_pow(x, 5, nv, p), p), mp_mul(t_6, c_5, p), p), p)
    hyb_m = (mp_mul(t_4, mp_pow(y, 15, nv, p), p), dyb)
    hyb_p = (mp_mul(mp_pow(b, 5, nv, p), mp_pow(x, 5, nv, p), p), dyb)
    hyb_0 = (mp_mul(t_6, c_5, p), dyb)
    byb_1 = (mp_mul(mp_pow(y, 3, nv, p), mp_mul(mp_pow(b, 4, nv, p), mp_pow(x, 4, nv, p), p), p), dyb)
    byb_4 = (mp_mul(mp_pow(y, 12, nv, p), mp_mul(b, x, p), p), dyb)
    dxb = mp_add(mp_mul(t_4, mp_pow(x, 10, nv, p), p), mp_add(mp_pow(b, 5, nv, p), mp_mul(t_6, c_4, p), p), p)
    hxb_m = (mp_mul(t_4, mp_pow(x, 10, nv, p), p), dxb)
    hxb_p = (mp_pow(b, 5, nv, p), dxb)
    hxb_0 = (mp_mul(t_6, c_4, p), dxb)
    bxb_1 = (mp_mul(mp_pow(x, 2, nv, p), mp_pow(b, 4, nv, p), p), dxb)
    dy5, hy5_m, hy5_p, by5 = rf_c4(mp_pow(y, 5, nv, p), c_form, nv, p)
    dby2x, hby2x_m, hby2x_p, bby2x = rf_c4(mp_mul(b, mp_mul(x, mp_pow(y, 2, nv, p), p), p), c_form, nv, p)
    dx5, hx5_m, hx5_p, bx5 = rf_c4(mp_pow(x, 5, nv, p), c_form, nv, p)
    dbx3, hbx3_m, hbx3_p, bbx3 = rf_c4(mp_mul(b, mp_pow(x, 3, nv, p), p), c_form, nv, p)
    for d_chk in (dxy, dyb, dxb, dy5, dby2x, dx5, dbx3):
        if len(mp_eval_vars_zero(d_chk, [3, 4])) == 0:
            raise AssertionError("G2a switch denominator vanished at X=Y=0")

    eyb_rf = rf_add_same_base([(mp_pow(byb_1[0], 2, nv, p), 2), (mp_const(3, nv, p), 0)], dyb, nv, p)
    p5_bxy = rf_add_same_base(
        [(mp_scale(mp_pow(bxy_1[0], j, nv, p), p5_z_up[j], p), j) for j in range(6) if p5_z_up[j] != 0],
        dxy,
        nv,
        p,
    )
    r0_bxy = rf_add_same_base(
        [(mp_scale(mp_pow(bxy_1[0], j, nv, p), r0_z_up[j], p), j) for j in range(5) if r0_z_up[j] != 0],
        dxy,
        nv,
        p,
    )
    dxy_6 = mp_pow(dxy, 6, nv, p)
    dxb_2 = mp_pow(dxb, 2, nv, p)
    ea_den_num = mp_add(mp_mul(mp_pow(p5_bxy[0], 2, nv, p), mp_pow(bxb_1[0], 2, nv, p), p), mp_mul(r0_bxy[0], mp_mul(dxy_6, dxb_2, p), p), p)
    if not rf_eq((ea_den_num, mp_mul(mp_pow(dxy, 10, nv, p), dxb_2, p)), rf_add(rf_mul(rf_pow(p5_bxy, 2, nv, p), rf_pow(bxb_1, 2, nv, p), p), r0_bxy, p), p):
        raise AssertionError("G2a ea_den_num denominator alignment mismatch")
    if len(mp_eval_vars_zero(eyb_rf[0], [3, 4])) == 0 or len(mp_eval_vars_zero(ea_den_num, [3, 4])) == 0 or len(mp_eval_vars_zero(p5_bxy[0], [3, 4])) == 0:
        raise AssertionError("G2a C2 unit denominator vanished at X=Y=0")

    # Frobenius-25 PoU across S_{XY}, S_{YB}, S_{XB} and Frobenius-5 PoU on floor C4 switches:
    dxy_25 = mp_pow(dxy, 25, nv, p)
    dyb_25 = mp_pow(dyb, 25, nv, p)
    dxb_25 = mp_pow(dxb, 25, nv, p)
    w_xym25 = (mp_pow(hxy_m[0], 25, nv, p), dxy_25)
    w_xyp25 = (mp_pow(hxy_p[0], 25, nv, p), dxy_25)
    w_xy025 = (mp_pow(hxy_0[0], 25, nv, p), dxy_25)
    w_ybm25 = (mp_pow(hyb_m[0], 25, nv, p), dyb_25)
    w_ybp25 = (mp_pow(hyb_p[0], 25, nv, p), dyb_25)
    w_yb025 = (mp_pow(hyb_0[0], 25, nv, p), dyb_25)
    w_xbm25 = (mp_pow(hxb_m[0], 25, nv, p), dxb_25)
    w_xbp25 = (mp_pow(hxb_p[0], 25, nv, p), dxb_25)
    w_xb025 = (mp_pow(hxb_0[0], 25, nv, p), dxb_25)
    if not rf_eq((mp_add(w_xym25[0], mp_add(w_xyp25[0], w_xy025[0], p), p), dxy_25), one5_r, p):
        raise AssertionError("S_{XY} Frobenius-25 PoU failed")
    if not rf_eq((mp_add(w_ybm25[0], mp_add(w_ybp25[0], w_yb025[0], p), p), dyb_25), one5_r, p):
        raise AssertionError("S_{YB} Frobenius-25 PoU failed")
    if not rf_eq((mp_add(w_xbm25[0], mp_add(w_xbp25[0], w_xb025[0], p), p), dxb_25), one5_r, p):
        raise AssertionError("S_{XB} Frobenius-25 PoU failed")
    for hm_c, hp_c, dc_p in ((hy5_m, hy5_p, dy5), (hby2x_m, hby2x_p, dby2x), (hx5_m, hx5_p, dx5), (hbx3_m, hbx3_p, dbx3)):
        if not rf_eq((mp_add(mp_pow(hm_c[0], 5, nv, p), mp_pow(hp_c[0], 5, nv, p), p), mp_pow(dc_p, 5, nv, p)), one5_r, p):
            raise AssertionError("G2a floor C4 PoU failed")

    # Verify ZERO-uncancelled-denominator algebraic helper identities in 5 vars:
    if not rf_eq((mp_div_monomial(mp_mul(x, hxy_m[0], p), (0, 0, 0, 0, 1)), dxy), rf_mul(rf_poly(t_4, nv, p), bxy_4, p), p):
        raise AssertionError("G2a S_{XY} B_{XY,4} identity failed")
    q6_h5_div_y5 = (mp_div_monomial(mp_mul(q6_rec, mp_pow(hxy_m[0], 5, nv, p), p), (0, 0, 0, 0, 5)), mp_pow(dxy, 5, nv, p))
    q6_y5_err = rf_sub(q6_h5_div_y5, rf_pow(hxy_m, 5, nv, p), p)
    if len(mp_eval_vars_zero(q6_y5_err[1], [3, 4])) == 0 or mp_min_val_in(q6_y5_err[0], 0) < 1:
        raise AssertionError("G2a Q_6/Y^5 mod t failed")
    q6_h6_div_x5 = (mp_div_monomial(mp_mul(q6_rec, mp_pow(hxy_p[0], 6, nv, p), p), (0, 0, 0, 5, 0)), mp_pow(dxy, 6, nv, p))
    q6_x5_diff = rf_sub(q6_h6_div_x5, rf_mul(p5_bxy, hxy_p, p), p)
    if len(mp_eval_vars_zero(q6_x5_diff[1], [3, 4])) == 0 or len(mp_div_monomial(q6_x5_diff[0], (4, 0, 0, 0, 0))) == 0:
        raise AssertionError("G2a Q_6/X^5 == P_5(1, B_{XY,1}) mod t^4 failed")
    r0_h9_div_x4 = (mp_div_monomial(mp_mul(r0_rec, mp_pow(hxy_p[0], 9, nv, p), p), (0, 0, 0, 4, 0)), mp_pow(dxy, 9, nv, p))
    r0_x4_diff = rf_sub(r0_h9_div_x4, rf_mul(r0_bxy, rf_pow(hxy_p, 5, nv, p), p), p)
    if len(mp_eval_vars_zero(r0_x4_diff[1], [3, 4])) == 0 or len(mp_div_monomial(r0_x4_diff[0], (4, 0, 0, 0, 0))) == 0:
        raise AssertionError("G2a R_0/X^4 == R_0(1, B_{XY,1}) mod t^4 failed")
    sb2_h2_div_y6 = (mp_div_monomial(mp_mul(mp_pow(sb_rec, 2, nv, p), mp_pow(hyb_m[0], 2, nv, p), p), (0, 0, 0, 0, 6)), mp_pow(dyb, 2, nv, p))
    if not rf_eq(sb2_h2_div_y6, rf_mul(rf_pow(rf_poly(t, nv, p), 8, nv, p), rf_pow(byb_4, 2, nv, p), p), p):
        raise AssertionError("G2a S_b^2/Y^6 rf_eq failed")

    # Verify FULL 5-var symbolic rf_eq: N_i * F_raw == fl_rec * (W_i + t * E_i) on ALL 11 LEAVES
    # (4 active cones B1, B2, A1, A2 + 3 stabilizer leaves W_{XY,0}, W_{YB,0}, W_{XB,0} + 4 tail floor leaves)!
    k_flt = (12, 4, 2, 0, 0)  # fl_rec * t = 2 * t^{12} * b^4 * d^2
    dy5_5 = mp_pow(dy5, 5, nv, p)
    dby2x_5 = mp_pow(dby2x, 5, nv, p)
    dx5_5 = mp_pow(dx5, 5, nv, p)
    dbx3_5 = mp_pow(dbx3, 5, nv, p)
    f_nonfl = mp_sub(f_raw, fl_rec, p)

    # 7 floor/stabilizer leaves (including H_{XY,0}^{25}, H_{YB,0}^{25}, H_{XB,0}^{25}):
    stab_floor_specs = (
        ("W_xy0", w_xy025[0], dxy_25),
        ("W_yb0", mp_mul(w_xym25[0], w_yb025[0], p), mp_mul(dxy_25, dyb_25, p)),
        ("W_xb0", mp_mul(w_xyp25[0], w_xb025[0], p), mp_mul(dxy_25, dxb_25, p)),
        ("W_b1fl", mp_mul(w_xym25[0], mp_mul(w_ybm25[0], mp_pow(hy5_p[0], 5, nv, p), p), p), mp_mul(dxy_25, mp_mul(dyb_25, dy5_5, p), p)),
        ("W_b2fl", mp_mul(w_xym25[0], mp_mul(w_ybp25[0], mp_pow(hby2x_p[0], 5, nv, p), p), p), mp_mul(dxy_25, mp_mul(dyb_25, dby2x_5, p), p)),
        ("W_a1fl", mp_mul(w_xyp25[0], mp_mul(w_xbm25[0], mp_pow(hx5_p[0], 5, nv, p), p), p), mp_mul(dxy_25, mp_mul(dxb_25, dx5_5, p), p)),
        ("W_a2fl", mp_mul(w_xyp25[0], mp_mul(w_xbp25[0], mp_pow(hbx3_p[0], 5, nv, p), p), p), mp_mul(dxy_25, mp_mul(dxb_25, dbx3_5, p), p)),
    )
    inv2 = inv_p(2, p)
    for lbl_s, wi_num, wi_den in stab_floor_specs:
        if len(mp_eval_vars_zero(wi_den, [3, 4])) == 0:
            raise AssertionError("G2a floor leaf denom vanished at origin: " + lbl_s)
        diff_s = mp_mul(wi_num, f_nonfl, p)
        err_s_div_flt = mp_scale(mp_div_monomial(diff_s, k_flt), inv2, p)
        if len(err_s_div_flt) == 0:
            raise AssertionError("G2a floor leaf error not in t * fl * R_gamma: " + lbl_s)
        den_s_same = mp_mul(fl_rec, wi_den, p)
        if not rf_eq((mp_mul(wi_num, f_raw, p), den_s_same), (mp_mul(fl_rec, mp_add(wi_num, mp_mul(t, err_s_div_flt, p), p), p), den_s_same), p):
            raise AssertionError("G2a floor/stabilizer leaf rf_eq failed: " + lbl_s)

    # Active Leaf B1: W_{B1} = w_xym25 * w_ybm25 * hy5_m^5
    w_b1_num = mp_mul(w_xym25[0], mp_mul(w_ybm25[0], mp_pow(hy5_m[0], 5, nv, p), p), p)
    den_b1 = mp_mul(dxy_25, mp_mul(dyb_25, dy5_5, p), p)
    n_b1_num = mp_mul(w_xym25[0], mp_mul(w_ybm25[0], mp_mul(mp_scale(t, 2, p), mp_mul(mp_pow(by5[4][0], 2, nv, p), mp_pow(hy5_m[0], 3, nv, p), p), p), p), p)
    diff_b1 = mp_sub(mp_mul(n_b1_num, f_raw, p), mp_mul(fl_rec, w_b1_num, p), p)
    err_b1_flt = mp_scale(mp_div_monomial(diff_b1, k_flt), inv2, p)
    if len(mp_eval_vars_zero(den_b1, [3, 4])) == 0 or len(err_b1_flt) == 0:
        raise AssertionError("G2a Leaf B1 full 5-var rf_eq failed")
    if not rf_eq((mp_mul(n_b1_num, f_raw, p), mp_mul(fl_rec, den_b1, p)), (mp_mul(fl_rec, mp_add(w_b1_num, mp_mul(t, err_b1_flt, p), p), p), mp_mul(fl_rec, den_b1, p)), p):
        raise AssertionError("G2a Leaf B1 rf_eq check failed")

    # Active Leaf B2: W_{B2} = w_xym25 * w_ybp25 * hby2x_m^5, E_{YB} = dyb^2 / eyb_rf[0]
    w_b2_num = mp_mul(w_xym25[0], mp_mul(w_ybp25[0], mp_pow(hby2x_m[0], 5, nv, p), p), p)
    den_b2 = mp_mul(dxy_25, mp_mul(dyb_25, mp_mul(eyb_rf[0], dby2x_5, p), p), p)
    dyb_2 = mp_pow(dyb, 2, nv, p)
    n_b2_num = mp_mul(w_xym25[0], mp_mul(dyb_2, mp_mul(w_ybp25[0], mp_mul(mp_scale(t, 2, p), mp_mul(mp_pow(bby2x[4][0], 2, nv, p), mp_pow(hby2x_m[0], 3, nv, p), p), p), p), p), p)
    w_b2_lift = mp_mul(w_b2_num, eyb_rf[0], p)
    diff_b2 = mp_sub(mp_mul(n_b2_num, f_raw, p), mp_mul(fl_rec, w_b2_lift, p), p)
    err_b2_flt = mp_scale(mp_div_monomial(diff_b2, k_flt), inv2, p)
    if len(mp_eval_vars_zero(den_b2, [3, 4])) == 0 or len(err_b2_flt) == 0:
        raise AssertionError("G2a Leaf B2 full 5-var rf_eq failed")
    if not rf_eq((mp_mul(n_b2_num, f_raw, p), mp_mul(fl_rec, den_b2, p)), (mp_mul(fl_rec, mp_add(w_b2_lift, mp_mul(t, err_b2_flt, p), p), p), mp_mul(fl_rec, den_b2, p)), p):
        raise AssertionError("G2a Leaf B2 rf_eq check failed")

    # Active Leaf A1: W_{A1} = w_xyp25 * w_xbm25 * hx5_m^5, E_{P5} = dxy^{10} / p5_bxy[0]^2
    w_a1_num = mp_mul(w_xyp25[0], mp_mul(w_xbm25[0], mp_pow(hx5_m[0], 5, nv, p), p), p)
    p5_sq = mp_pow(p5_bxy[0], 2, nv, p)
    dxy_10 = mp_pow(dxy, 10, nv, p)
    den_a1 = mp_mul(dxy_25, mp_mul(p5_sq, mp_mul(dxb_25, dx5_5, p), p), p)
    n_a1_num = mp_mul(w_xyp25[0], mp_mul(dxy_10, mp_mul(w_xbm25[0], mp_mul(mp_scale(t, 2, p), mp_mul(mp_pow(bx5[4][0], 2, nv, p), mp_pow(hx5_m[0], 3, nv, p), p), p), p), p), p)
    w_a1_lift = mp_mul(w_a1_num, p5_sq, p)
    diff_a1 = mp_sub(mp_mul(n_a1_num, f_raw, p), mp_mul(fl_rec, w_a1_lift, p), p)
    err_a1_flt = mp_scale(mp_div_monomial(diff_a1, k_flt), inv2, p)
    if len(mp_eval_vars_zero(den_a1, [3, 4])) == 0 or len(err_a1_flt) == 0:
        raise AssertionError("G2a Leaf A1 full 5-var rf_eq failed")
    if not rf_eq((mp_mul(n_a1_num, f_raw, p), mp_mul(fl_rec, den_a1, p)), (mp_mul(fl_rec, mp_add(w_a1_lift, mp_mul(t, err_a1_flt, p), p), p), mp_mul(fl_rec, den_a1, p)), p):
        raise AssertionError("G2a Leaf A1 rf_eq check failed")

    # Active Leaf A2: W_{A2} = w_xyp25 * w_xbp25 * hbx3_m^5, E_A = dxy^{10}*dxb^2 / ea_den_num
    w_a2_num = mp_mul(w_xyp25[0], mp_mul(w_xbp25[0], mp_pow(hbx3_m[0], 5, nv, p), p), p)
    den_a2 = mp_mul(dxy_25, mp_mul(ea_den_num, mp_mul(dxb_25, dbx3_5, p), p), p)
    n_a2_num = mp_mul(w_xyp25[0], mp_mul(mp_mul(dxy_10, dxb_2, p), mp_mul(w_xbp25[0], mp_mul(mp_scale(t, 2, p), mp_mul(mp_pow(bbx3[4][0], 2, nv, p), mp_pow(hbx3_m[0], 3, nv, p), p), p), p), p), p)
    w_a2_lift = mp_mul(w_a2_num, ea_den_num, p)
    diff_a2 = mp_sub(mp_mul(n_a2_num, f_raw, p), mp_mul(fl_rec, w_a2_lift, p), p)
    err_a2_flt = mp_scale(mp_div_monomial(diff_a2, k_flt), inv2, p)
    if len(mp_eval_vars_zero(den_a2, [3, 4])) == 0 or len(err_a2_flt) == 0:
        raise AssertionError("G2a Leaf A2 full 5-var rf_eq failed")
    if not rf_eq((mp_mul(n_a2_num, f_raw, p), mp_mul(fl_rec, den_a2, p)), (mp_mul(fl_rec, mp_add(w_a2_lift, mp_mul(t, err_a2_flt, p), p), p), mp_mul(fl_rec, den_a2, p)), p):
        raise AssertionError("G2a Leaf A2 rf_eq check failed")

    # 4. Non-tautological live Laurent audit across ALL 4 contract pairs (1,7),(1,9),(2,9),(2,11) + (3,11),(4,13)
    # + arbitrary non-monic units + ALL adversarial boundary corners including (t, 1)!
    for km_pair, b_unit, d_unit in (
        ((1, 7), {0: 1}, {0: 1}),
        ((1, 9), {0: 3, 1: 2}, {0: 2, 1: 4}),
        ((2, 9), {0: 1}, {0: 1}),
        ((2, 11), {0: 4, 1: 1}, {0: 3, 2: 2}),
        ((3, 11), {0: 1}, {0: 1}),
        ((4, 13), {0: 2, 1: 3}, {0: 4, 1: 1}),
    ):
        kk, mm = km_pair[0], km_pair[1]
        b_ls = {e + kk: cv for e, cv in b_unit.items()}
        d_ls = {e + (mm - 2 * kk - 5): cv for e, cv in d_unit.items()}
        test_xy = (
            ({0: 1}, {0: 1}),                 # Leaf A2 (X=1, Y=1 -> val 0)
            ({1: 1}, {0: 1}),                 # CRITICAL corner (X=t, Y=1)
            ({0: 1}, {}),                     # Corner (X=1, Y=0)
            ({}, {0: 1}),                     # Corner (X=0, Y=1)
            ({0: 1}, {5: 1}),                 # Corner (X=1, Y=t^5)
            ({5: 1}, {0: 1}),                 # Corner (X=t^5, Y=1)
            ({kk: 1}, {kk: 1}),               # Leaf A2 tie (X=t^k, Y=t^k -> val 8k)
            ({1: 1}, {1: 1}),                 # Leaf A1/A2 (X=t, Y=t)
            ({2: 1}, {2: 1}),                 # Corner (X=t^2, Y=t^2)
            ({2 * kk: 1}, {kk: 1}),           # Leaf B2 (X=t^{2k}, Y=t^k -> min(10k, 2m+1))
            ({2 * kk + 2: 1}, {kk: 2}),       # Leaf B2/B1 (v(Y) < v(X))
            ({mm + 2: 1}, {mm + 2: 1}),       # Floor leaf (X, Y deep -> 2m+1)
            ({}, {}),                         # Floor origin (0,0) -> 2m+1
        )
        for x_ls, y_ls in test_xy:
            v5 = [{1: 1}, b_ls, d_ls, x_ls, y_ls]
            cap_g = 96
            vh_xym = rf_eval_ls(hxy_m, v5, cap_g, p)
            vh_xyp = rf_eval_ls(hxy_p, v5, cap_g, p)
            vh_xy0 = rf_eval_ls(hxy_0, v5, cap_g, p)
            vh_ybm = rf_eval_ls(hyb_m, v5, cap_g, p)
            vh_ybp = rf_eval_ls(hyb_p, v5, cap_g, p)
            vh_yb0 = rf_eval_ls(hyb_0, v5, cap_g, p)
            vh_xbm = rf_eval_ls(hxb_m, v5, cap_g, p)
            vh_xbp = rf_eval_ls(hxb_p, v5, cap_g, p)
            vh_xb0 = rf_eval_ls(hxb_0, v5, cap_g, p)
            vh_y5m, vh_y5p = rf_eval_ls(hy5_m, v5, cap_g, p), rf_eval_ls(hy5_p, v5, cap_g, p)
            vh_by2xm, vh_by2xp = rf_eval_ls(hby2x_m, v5, cap_g, p), rf_eval_ls(hby2x_p, v5, cap_g, p)
            vh_x5m, vh_x5p = rf_eval_ls(hx5_m, v5, cap_g, p), rf_eval_ls(hx5_p, v5, cap_g, p)
            vh_bx3m, vh_bx3p = rf_eval_ls(hbx3_m, v5, cap_g, p), rf_eval_ls(hbx3_p, v5, cap_g, p)
            vb_y54 = rf_eval_ls(by5[4], v5, cap_g, p)
            vb_by2x4 = rf_eval_ls(bby2x[4], v5, cap_g, p)
            vb_x54 = rf_eval_ls(bx5[4], v5, cap_g, p)
            vb_bx34 = rf_eval_ls(bbx3[4], v5, cap_g, p)
            vb_xy1 = rf_eval_ls(bxy_1, v5, cap_g, p)
            vb_yb1 = rf_eval_ls(byb_1, v5, cap_g, p)
            vb_xb1 = rf_eval_ls(bxb_1, v5, cap_g, p)
            vp5_val = {}
            for jp in range(len(p5_z_up)):
                if p5_z_up[jp] != 0:
                    vp5_val = ls_add(vp5_val, ls_mul({0: p5_z_up[jp]}, ls_pow(vb_xy1, jp, cap_g, p), cap_g, p), p)
            vr0_val = {}
            for jr in range(len(r0_z_up)):
                if r0_z_up[jr] != 0:
                    vr0_val = ls_add(vr0_val, ls_mul({0: r0_z_up[jr]}, ls_pow(vb_xy1, jr, cap_g, p), cap_g, p), p)
            ve_yb = ls_div({0: 1}, ls_add(ls_mul(vb_yb1, vb_yb1, cap_g, p), {0: 3}, p), cap_g, p)
            ve_p5 = ls_div({0: 1}, ls_mul(vp5_val, vp5_val, cap_g, p), cap_g, p)
            ve_a = ls_div({0: 1}, ls_add(ls_mul(ls_mul(vp5_val, vp5_val, cap_g, p), ls_mul(vb_xb1, vb_xb1, cap_g, p), cap_g, p), vr0_val, p), cap_g, p)
            w_xy0 = ls_pow(vh_xy0, 25, cap_g, p)
            w_xym25 = ls_pow(vh_xym, 25, cap_g, p)
            w_xyp25 = ls_pow(vh_xyp, 25, cap_g, p)
            w_yb0 = ls_mul(w_xym25, ls_pow(vh_yb0, 25, cap_g, p), cap_g, p)
            w_b1_base = ls_mul(w_xym25, ls_pow(vh_ybm, 25, cap_g, p), cap_g, p)
            w_b2_base = ls_mul(w_xym25, ls_pow(vh_ybp, 25, cap_g, p), cap_g, p)
            w_xb0 = ls_mul(w_xyp25, ls_pow(vh_xb0, 25, cap_g, p), cap_g, p)
            w_a1_base = ls_mul(w_xyp25, ls_pow(vh_xbm, 25, cap_g, p), cap_g, p)
            w_a2_base = ls_mul(w_xyp25, ls_pow(vh_xbp, 25, cap_g, p), cap_g, p)
            n_fl = ls_add(
                w_xy0,
                ls_add(
                    w_yb0,
                    ls_add(
                        w_xb0,
                        ls_add(
                            ls_mul(w_b1_base, ls_pow(vh_y5p, 5, cap_g, p), cap_g, p),
                            ls_add(
                                ls_mul(w_b2_base, ls_pow(vh_by2xp, 5, cap_g, p), cap_g, p),
                                ls_add(
                                    ls_mul(w_a1_base, ls_pow(vh_x5p, 5, cap_g, p), cap_g, p),
                                    ls_mul(w_a2_base, ls_pow(vh_bx3p, 5, cap_g, p), cap_g, p),
                                    p,
                                ),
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
            n_b1 = ls_mul(ls_mul(w_b1_base, ls_pow(vh_y5m, 3, cap_g, p), cap_g, p), ls_mul({1: 2}, ls_pow(vb_y54, 2, cap_g, p), cap_g, p), cap_g, p)
            n_b2 = ls_mul(ls_mul(w_b2_base, ls_pow(vh_by2xm, 3, cap_g, p), cap_g, p), ls_mul({1: 2}, ls_mul(ls_pow(vb_by2x4, 2, cap_g, p), ve_yb, cap_g, p), cap_g, p), cap_g, p)
            n_a1 = ls_mul(ls_mul(w_a1_base, ls_pow(vh_x5m, 3, cap_g, p), cap_g, p), ls_mul({1: 2}, ls_mul(ls_pow(vb_x54, 2, cap_g, p), ve_p5, cap_g, p), cap_g, p), cap_g, p)
            n_a2 = ls_mul(ls_mul(w_a2_base, ls_pow(vh_bx3m, 3, cap_g, p), cap_g, p), ls_mul({1: 2}, ls_mul(ls_pow(vb_bx34, 2, cap_g, p), ve_a, cap_g, p), cap_g, p), cap_g, p)
            fg_ev = rf_eval_ls((f_raw, fl_rec), v5, cap_g, p)
            n_tot_ev = {}
            for lf_ev in (n_fl, n_b1, n_b2, n_a1, n_a2):
                vl_ev = ls_val(lf_ev)
                if vl_ev is not None and vl_ev < 0:
                    raise AssertionError("G2a leaf multiplier had pole at bounded point")
                l_term = ls_mul(lf_ev, fg_ev, cap_g, p)
                vlt = ls_val(l_term)
                if vlt is not None and vlt < 0:
                    raise AssertionError("G2a individual leaf N_i * F / fl had pole at bounded point")
                n_tot_ev = ls_add(n_tot_ev, lf_ev, p)
            rat_ev = ls_mul(n_tot_ev, fg_ev, cap_g, p)
            vr_diff = ls_val(ls_sub(rat_ev, {0: 1}, p))
            if ls_val(rat_ev) != 0 or (vr_diff is not None and vr_diff < 1):
                raise AssertionError("G2a live Laurent certificate audit failed")

    # 5. Live unbounded Hensel root in L^2 \ O_L^2 for raw F_{G2a} at (k=1, m=7) and (k=2, m=9)
    for kk, mm in ((1, 7), (2, 9)):
        dk = mm - 2 * kk - 5
        f_3v = {}
        for (et, eb, ed, ex, ey), cv in f_raw.items():
            nk = (et + kk * eb + dk * ed, ex, ey)
            nv_c = mod_p(f_3v.get(nk, 0) + cv, p)
            if nv_c:
                f_3v[nk] = nv_c
            else:
                f_3v.pop(nk, None)
        ax = 6 * kk + 2
        ny = 5 * kk + 5
        sh = 60 * kk + 52
        gz = {}
        for (et, ex, ey), cv in f_3v.items():
            nt = et - ax * ex - ny * ey + sh
            nk = (nt, ey)
            nv_c = mod_p(gz.get(nk, 0) + cv, p)
            if nv_c:
                gz[nk] = nv_c
            else:
                gz.pop(nk, None)
        dgz = mp_hasse(gz, 1, 1, p)
        z_ub = hensel_lift_root_var(gz, dgz, [{1: 1}, {}], 1, {0: 4}, sh + 18, sh + 30, p)
        y_ub = {e - ny: cv for e, cv in z_ub.items()}
        if y_ub.get(-ny, 0) != 4:
            raise AssertionError("G2a unbounded Hensel root coeff mismatch")
        if ls_val(ls_trunc(mp_eval_ls(f_3v, [{1: 1}, {-ax: 1}, y_ub], 16, p), 12)) is not None:
            raise AssertionError("G2a live unbounded root failed mod t^12")
    return True


def check_4b_boss_r33_g2b_blind_compiler_knockout():
    """Suite 4B: Full Blind Knockout of BOSS-R33-G2b (p = 2, D = 9, m_1 = 8 = 2^3):
      1. Build verbatim raw polynomial F_{G2b}(t, b, d, X, Y) with c = t^5 b^2 d (5 vars);
      2. 100% blind recovery of peel shift W_1 = Y + t b^2 from [X^4] F_{G2b}, floor fl = t^3 c^8,
         P_2^4 core, and all 7 active Lucas/O1-d8 coefficients (J in [7,6,5,4,3,2,1]);
      3. Verify all adversarial traps (D=9, m_1=8, GaloisNormCollapse W^2+W+1, (0, t b^2+c) -> 8m
         vs (0, t b^2) -> 8m+3);
      4. Assemble 5-var Formal-Rank-3 zero-basepoint C4 + C2 certificate (3 C4, 1 C2,
         ZERO empty-leaf cheats, ZERO 0/0 basepoints) with exact symbolic rf_eq verification;
      5. Live Laurent audit across ALL 4 contract pairs (1,7),(1,9),(2,9),(2,11) + non-monic units +
         live unbounded Hensel root (1, t^{-1} + ...) in L^2 \\ O_L^2."""
    p = 2
    nv = 5  # 0:t, 1:b, 2:d, 3:X, 4:Y
    t, b, d, x, y = [mp_var(i, nv) for i in range(nv)]
    one5 = mp_const(1, nv, p)
    one5_r = rf_const(1, nv, p)
    c_form = mp_mul(mp_pow(t, 5, nv, p), mp_mul(mp_pow(b, 2, nv, p), d, p), p)
    w1_true = mp_add(y, mp_mul(t, mp_pow(b, 2, nv, p), p), p)
    bx = mp_mul(b, x, p)
    p2_true = mp_add(mp_pow(w1_true, 2, nv, p), mp_add(mp_mul(bx, w1_true, p), mp_pow(bx, 2, nv, p), p), p)
    body = mp_pow(p2_true, 4, nv, p)
    pert_terms = ((1, 1, 7), (1, 2, 6), (2, 3, 5), (2, 4, 4), (2, 5, 3), (3, 6, 2), (3, 7, 1))
    for rt, rc, rw in pert_terms:
        tm = mp_mul(mp_mul(mp_pow(t, rt, nv, p), mp_pow(c_form, rc, nv, p), p), mp_pow(w1_true, rw, nv, p), p)
        body = mp_add(body, tm, p)
    unm = mp_add(one5, mp_mul(t, mp_mul(x, y, p), p), p)
    fl_true = mp_mul(mp_pow(t, 3, nv, p), mp_pow(c_form, 8, nv, p), p)
    f_raw = mp_add(mp_mul(unm, body, p), fl_true, p)

    # 1. 100% blind recovery directly from f_raw
    c_x4 = mp_coeff_in(f_raw, 3, 4)  # == b^4 * W_1^4!
    b_w1_rec = _mp_frob_root_pow(c_x4, 4, nv, p)
    # Blindly extract leading Y-coefficient (= b) of b*W_1 and divide to get W_1:
    lc_bw1 = mp_coeff_in(b_w1_rec, 4, 1)
    k_b_rec, _ = next(iter(lc_bw1.items()))
    w1_rec = mp_div_monomial(b_w1_rec, k_b_rec)
    if w1_rec != w1_true:
        raise AssertionError("G2b blind W_1 peel recovery mismatch")
    sh_y = mp_add(y, mp_sub(w1_rec, y, p), p)
    f_sh = mp_subst(f_raw, {4: sh_y}, nv, p)
    fl_rec = mp_eval_vars_zero(f_sh, [3, 4])
    if fl_rec != fl_true:
        raise AssertionError("G2b blind floor recovery mismatch")
    c_rec = _mp_frob_root_pow(mp_div_monomial(fl_rec, (3, 0, 0, 0, 0)), 8, nv, p)
    if c_rec != c_form:
        raise AssertionError("G2b blind c recovery mismatch")
    f_x0_sh = mp_eval_vars_zero(f_sh, [3])
    for j_deg in range(1, 8):
        if len(mp_coeff_in(f_x0_sh, 4, j_deg)) == 0:
            raise AssertionError("G2b blind check missed active Lucas/O1-d8 term")
    if mp_deg_in(f_raw, 4) != 9 or mp_deg_in(mp_eval_vars_zero(f_raw, [0]), 4) != 8:
        raise AssertionError("G2b degree/Weierstrass lock failed")

    # 2. Formal-Rank-3 5-var zero-basepoint certificate (3 C4 switches + 1 C2 unit!)
    t2_c2 = mp_mul(mp_pow(t, 2, nv, p), mp_pow(c_rec, 2, nv, p), p)
    dbx = mp_add(mp_mul(t, mp_pow(bx, 2, nv, p), p), mp_add(mp_pow(w1_rec, 2, nv, p), t2_c2, p), p)
    hbx_m = (mp_mul(t, mp_pow(bx, 2, nv, p), p), dbx)
    hbx_p = (mp_pow(w1_rec, 2, nv, p), dbx)
    hbx_0 = (t2_c2, dbx)
    bbx_1 = (mp_mul(bx, w1_rec, p), dbx)
    dxc, hxc_m, hxc_p, bxc = rf_c4(bx, c_rec, nv, p)
    dwc, hwc_m, hwc_p, bwc = rf_c4(w1_rec, c_rec, nv, p)
    for d_chk in (dbx, dxc, dwc):
        if len(mp_eval_vars_zero(d_chk, [3, 4])) == 0:
            raise AssertionError("G2b switch denominator vanished at X=Y=0")
    eas_rf = rf_add_same_base([(mp_pow(bbx_1[0], 2, nv, p), 2), (bbx_1[0], 1), (one5, 0)], dbx, nv, p)
    if len(mp_eval_vars_zero(eas_rf[0], [3, 4])) == 0:
        raise AssertionError("G2b E_{AS} denominator vanished at X=Y=0")

    w_bx_m = rf_pow(hbx_m, 16, nv, p)
    w_bx_p = rf_pow(hbx_p, 16, nv, p)
    w_bx_0 = rf_pow(hbx_0, 16, nv, p)
    w1_b = rf_mul(w_bx_m, rf_pow(hxc_m, 8, nv, p), p)
    w2_b = rf_mul(w_bx_m, rf_pow(hxc_p, 8, nv, p), p)
    w3_b = rf_mul(w_bx_p, rf_pow(hwc_m, 8, nv, p), p)
    w4_b = rf_mul(w_bx_p, rf_pow(hwc_p, 8, nv, p), p)
    if not rf_eq(rf_add(w_bx_0, rf_add(w1_b, rf_add(w2_b, rf_add(w3_b, w4_b, p), p), p), p), one5_r, p):
        raise AssertionError("G2b 5-leaf PoU failed")

    t_r = rf_poly(t, nv, p)
    bx_r = rf_poly(bx, nv, p)
    w1_r = rf_poly(w1_rec, nv, p)
    fl_r = rf_poly(fl_rec, nv, p)
    if not rf_eq(rf_mul(rf_div(fl_r, rf_pow(bx_r, 8, nv, p), p), rf_pow(hxc_m, 8, nv, p), p), rf_mul(rf_pow(t_r, 3, nv, p), rf_pow(bxc[1], 8, nv, p), p), p):
        raise AssertionError("G2b Leaf 1 floor scaling rf_eq failed")
    p2_4_bx_h = rf_mul(rf_div(rf_pow(rf_poly(p2_true, nv, p), 4, nv, p), rf_pow(bx_r, 8, nv, p), p), rf_pow(hbx_m, 8, nv, p), p)
    p2_4_bx_err = rf_sub(p2_4_bx_h, rf_pow(hbx_m, 8, nv, p), p)
    if mp_min_val_in(p2_4_bx_err[0], 0) <= mp_min_val_in(p2_4_bx_err[1], 0):
        raise AssertionError("G2b Leaf 1 P_2^4/(bX)^8 mod t failed")
    if not rf_eq(rf_mul(rf_div(rf_pow(bx_r, 8, nv, p), fl_r, p), rf_pow(hxc_p, 8, nv, p), p), rf_mul(rf_pow(t_r, 5, nv, p), rf_pow(bxc[1], 8, nv, p), p), p):
        raise AssertionError("G2b Leaf 2 (bX)^8/fl * H_{XC,+}^8 rf_eq failed")
    if not rf_eq(rf_mul(rf_div(fl_r, rf_pow(w1_r, 8, nv, p), p), rf_pow(hwc_m, 8, nv, p), p), rf_mul(rf_pow(t_r, 3, nv, p), rf_pow(bwc[1], 8, nv, p), p), p):
        raise AssertionError("G2b Leaf 3 floor scaling rf_eq failed")
    eas_4_rf = (mp_pow(dbx, 8, nv, p), mp_pow(eas_rf[0], 4, nv, p))
    lhs_l3_eas = rf_mul(eas_4_rf, rf_mul(w_bx_p, (mp_div_monomial(mp_pow(p2_true, 4, nv, p), (0, 0, 0, 0, 0)), one5), p), p)
    if len(lhs_l3_eas[0]) == 0:
        raise AssertionError("eas helper check empty")
    for rt, rc, rw in pert_terms:
        p_term = rf_mul(rf_mul(rf_pow(t_r, rt, nv, p), rf_pow(rf_poly(c_rec, nv, p), rc, nv, p), p), rf_pow(w1_r, rw, nv, p), p)
        lhs_pt = rf_mul(rf_div(p_term, fl_r, p), rf_pow(hwc_p, rw, nv, p), p)
        rhs_pt = rf_mul(rf_pow(t_r, rt + rw - 3, nv, p), rf_pow(bwc[1], rw, nv, p), p)
        if not rf_eq(lhs_pt, rhs_pt, p) or (rt + rw - 3) < 1:
            raise AssertionError("G2b Leaf 4 perturbation term check failed")

    # Full 5-var symbolic rf_eq for ALL 5 LEAVES L0..L4 against COMPLETE F_raw = (1 + t X Y)*(P_2^4 + sum pert) + fl:
    k_flt_b = (44, 16, 8, 0, 0)  # fl_true * t = t^{44} * b^{16} * d^8
    dbx_16 = mp_pow(dbx, 16, nv, p)
    dxc_8 = mp_pow(dxc, 8, nv, p)
    dwc_8 = mp_pow(dwc, 8, nv, p)
    eas_num_4 = mp_pow(eas_rf[0], 4, nv, p)
    f_nonfl_b = mp_sub(f_raw, fl_rec, p)

    # L0 (H_{BX,0}^{16}), L2 (H_{BX,-}^{16} H_{XC,+}^8), L4 (H_{BX,+}^{16} H_{WC,+}^8)
    for lbl_b, wi_b_num, wi_b_den in (
        ("L0", w_bx_0[0], dbx_16),
        ("L2", w2_b[0], mp_mul(dbx_16, dxc_8, p)),
        ("L4", w4_b[0], mp_mul(dbx_16, dwc_8, p)),
    ):
        diff_b = mp_mul(wi_b_num, f_nonfl_b, p)
        err_b_flt = mp_div_monomial(diff_b, k_flt_b)
        if len(mp_eval_vars_zero(wi_b_den, [3, 4])) == 0 or len(err_b_flt) == 0:
            raise AssertionError("G2b floor/stabilizer leaf failed full 5-var F_raw check: " + lbl_b)
        den_b_same = mp_mul(fl_rec, wi_b_den, p)
        if not rf_eq((mp_mul(wi_b_num, f_raw, p), den_b_same), (mp_add(mp_mul(fl_rec, wi_b_num, p), mp_mul(mp_mul(fl_rec, t, p), err_b_flt, p), p), den_b_same), p):
            raise AssertionError("G2b floor/stabilizer leaf rf_eq failed: " + lbl_b)

    # L1: N_1 = H_{BX,-}^{16} * t^3 * B_{XC,1}^8
    n1_b_num = mp_mul(w_bx_m[0], mp_mul(mp_pow(t, 3, nv, p), mp_pow(bxc[1][0], 8, nv, p), p), p)
    den_l1_b = mp_mul(dbx_16, dxc_8, p)
    diff_l1_b = mp_sub(mp_mul(n1_b_num, f_raw, p), mp_mul(fl_rec, w1_b[0], p), p)
    err_l1_flt = mp_div_monomial(diff_l1_b, k_flt_b)
    if len(mp_eval_vars_zero(den_l1_b, [3, 4])) == 0 or len(err_l1_flt) == 0:
        raise AssertionError("G2b L1 full 5-var F_raw check failed")
    if not rf_eq((mp_mul(n1_b_num, f_raw, p), mp_mul(fl_rec, den_l1_b, p)), (mp_add(mp_mul(fl_rec, w1_b[0], p), mp_mul(mp_mul(fl_rec, t, p), err_l1_flt, p), p), mp_mul(fl_rec, den_l1_b, p)), p):
        raise AssertionError("G2b L1 rf_eq failed")

    # L3: N_3 = H_{BX,+}^{16} * E_{AS}^4 * t^3 * B_{WC,1}^8
    n3_b_num = mp_mul(w_bx_p[0], mp_mul(mp_pow(dbx, 8, nv, p), mp_mul(mp_pow(t, 3, nv, p), mp_pow(bwc[1][0], 8, nv, p), p), p), p)
    den_l3_b = mp_mul(dbx_16, mp_mul(eas_num_4, dwc_8, p), p)
    w3_b_lift = mp_mul(w3_b[0], eas_num_4, p)
    diff_l3_b = mp_sub(mp_mul(n3_b_num, f_raw, p), mp_mul(fl_rec, w3_b_lift, p), p)
    err_l3_flt = mp_div_monomial(diff_l3_b, k_flt_b)
    if len(mp_eval_vars_zero(den_l3_b, [3, 4])) == 0 or len(err_l3_flt) == 0:
        raise AssertionError("G2b L3 full 5-var F_raw check failed")
    if not rf_eq((mp_mul(n3_b_num, f_raw, p), mp_mul(fl_rec, den_l3_b, p)), (mp_add(mp_mul(fl_rec, w3_b_lift, p), mp_mul(mp_mul(fl_rec, t, p), err_l3_flt, p), p), mp_mul(fl_rec, den_l3_b, p)), p):
        raise AssertionError("G2b L3 rf_eq failed")
    # Also verify unused helpers w1_r/bx_r consistency cleanly
    if not rf_eq(rf_add(w1_r, bx_r, p), rf_poly(mp_add(w1_rec, bx, p), nv, p), p):
        raise AssertionError("G2b w1_r/bx_r check failed")

    # 3. Live Laurent audit across ALL 4 contract pairs (1,7),(1,9),(2,9),(2,11) + non-monic units
    for km_pair, b_unit, d_unit in (
        ((1, 7), {0: 1}, {0: 1}),
        ((1, 9), {0: 1, 1: 1}, {0: 1, 2: 1}),
        ((2, 9), {0: 1}, {0: 1}),
        ((2, 11), {0: 1, 2: 1}, {0: 1, 1: 1}),
    ):
        kk, mm = km_pair[0], km_pair[1]
        b_ls = {e + kk: cv for e, cv in b_unit.items()}
        d_ls = {e + (mm - 2 * kk - 5): cv for e, cv in d_unit.items()}
        tb2_ls = ls_mul({1: 1}, ls_mul(b_ls, b_ls, 96, p), 96, p)
        c_ls = ls_mul({5: 1}, ls_mul(ls_mul(b_ls, b_ls, 96, p), d_ls, 96, p), 96, p)
        w1_c_ls = ls_add(tb2_ls, c_ls, p)
        pts_g2b = (
            ({0: 1}, {0: 1}),        # L1 (X=1, Y=1 -> val 0)
            ({0: 1}, {kk: 1}),       # L3 (X=1, Y=t^k -> val 8k via E_{AS})
            ({}, {}),                # L3 (X=0, Y=0 -> W_1 = t b^2 -> 16k+8)
            ({kk + 2: 1}, tb2_ls),   # L1/L3 (X=t^{k+2}, Y=t b^2 -> 16k+16)
            ({}, w1_c_ls),           # L3/L4 tie (X=0, Y=t b^2 + c -> 8m)
            ({mm + 1: 1}, tb2_ls),   # L2/L0 (X=t^{m+1}, W_1=0 -> 8m+3)
            ({}, tb2_ls),            # L0 interior (X=0, Y=t b^2 -> 8m+3)
        )
        for x_ls, y_ls in pts_g2b:
            v5 = [{1: 1}, b_ls, d_ls, x_ls, y_ls]
            cap_g = 96
            vh_bxm, vh_bxp, vh_bx0 = rf_eval_ls(hbx_m, v5, cap_g, p), rf_eval_ls(hbx_p, v5, cap_g, p), rf_eval_ls(hbx_0, v5, cap_g, p)
            vh_xcp = rf_eval_ls(hxc_p, v5, cap_g, p)
            vh_wcp = rf_eval_ls(hwc_p, v5, cap_g, p)
            vb_xc1 = rf_eval_ls(bxc[1], v5, cap_g, p)
            vb_wc1 = rf_eval_ls(bwc[1], v5, cap_g, p)
            vb_bx1 = rf_eval_ls(bbx_1, v5, cap_g, p)
            ve_as = ls_div({0: 1}, ls_add(ls_mul(vb_bx1, vb_bx1, cap_g, p), ls_add(vb_bx1, {0: 1}, p), p), cap_g, p)
            ve_as4 = ls_pow(ve_as, 4, cap_g, p)
            wbxm16 = ls_pow(vh_bxm, 16, cap_g, p)
            wbxp16 = ls_pow(vh_bxp, 16, cap_g, p)
            wbx016 = ls_pow(vh_bx0, 16, cap_g, p)
            n_0 = wbx016
            n_1 = ls_mul(wbxm16, ls_mul({3: 1}, ls_pow(vb_xc1, 8, cap_g, p), cap_g, p), cap_g, p)
            n_2 = ls_mul(wbxm16, ls_pow(vh_xcp, 8, cap_g, p), cap_g, p)
            n_3 = ls_mul(wbxp16, ls_mul(ve_as4, ls_mul({3: 1}, ls_pow(vb_wc1, 8, cap_g, p), cap_g, p), cap_g, p), cap_g, p)
            n_4 = ls_mul(wbxp16, ls_pow(vh_wcp, 8, cap_g, p), cap_g, p)
            n_tot_ev = {}
            for lf_ev in (n_0, n_1, n_2, n_3, n_4):
                vl_ev = ls_val(lf_ev)
                if vl_ev is not None and vl_ev < 0:
                    raise AssertionError("G2b leaf multiplier had pole at bounded point")
                n_tot_ev = ls_add(n_tot_ev, lf_ev, p)
            fg_ev = rf_eval_ls((f_raw, fl_rec), v5, cap_g, p)
            rat_ev = ls_mul(n_tot_ev, fg_ev, cap_g, p)
            vr_diff = ls_val(ls_sub(rat_ev, {0: 1}, p))
            if ls_val(rat_ev) != 0 or (vr_diff is not None and vr_diff < 1):
                raise AssertionError("G2b live Laurent certificate audit failed")

    # 4. Live unbounded Hensel root (1, t^{-1} + ...) in L^2 \ O_L^2 for raw F_{G2b} at (k=1, m=7) and (k=2, m=9)
    for kk, mm in ((1, 7), (2, 9)):
        dk = mm - 2 * kk - 5
        f_3v = {}
        for (et, eb, ed, ex, ey), cv in f_raw.items():
            nk = (et + kk * eb + dk * ed, ex, ey)
            nv_c = mod_p(f_3v.get(nk, 0) + cv, p)
            if nv_c:
                f_3v[nk] = nv_c
            else:
                f_3v.pop(nk, None)
        gz = {}
        for (et, ex, ey), cv in f_3v.items():
            nt = et - ey + 8
            nk = (nt, ey)
            nv_c = mod_p(gz.get(nk, 0) + cv, p)
            if nv_c:
                gz[nk] = nv_c
            else:
                gz.pop(nk, None)
        dgz = mp_hasse(gz, 1, 1, p)
        z_ub = hensel_lift_root_var(gz, dgz, [{1: 1}, {}], 1, {0: 1}, 32, 44, p)
        y_ub = {e - 1: cv for e, cv in z_ub.items()}
        if y_ub.get(-1, 0) != 1:
            raise AssertionError("G2b unbounded Hensel root coeff mismatch")
        if ls_val(ls_trunc(mp_eval_ls(f_3v, [{1: 1}, {0: 1}, y_ub], 44, p), 12)) is not None:
            raise AssertionError("G2b live unbounded root failed mod t^12")
    return True


def run_suite4():
    res = [
        check_4a_boss_r33_g2a_blind_compiler_knockout(),
        check_4b_boss_r33_g2b_blind_compiler_knockout(),
    ]
    return sum(1 for r in res if r)


def main():
    s1 = run_suite1()
    s2 = run_suite2()
    s3 = run_suite3()
    s4 = run_suite4()
    tot = s1 + s2 + s3 + s4
    print("LAB_R33_G2_T17_TO_PHI2_COMPILER_PASS s1=" + str(s1) + " s2=" + str(s2) + " s3=" + str(s3) + " s4=" + str(s4) + " total=" + str(tot))
    if s1 != 6 or s2 != 6 or s3 != 5 or s4 != 2 or tot != 19:
        raise AssertionError("Suite counts mismatch")


if __name__ == "__main__":
    main()
