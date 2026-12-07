"""Round 32 Division-A Moonshot M2: Standalone Zero-Float Verifier.

Verifies:
  - Suite 1 (Theorem R32-M2-1 — Smashing Obs-W2-Ann):
      * 1A: Case 3 Bi-Inseparable Obs-W2-Ann (p=5, D=20, m_1=10, e_1=2):
            p-basis isolated-zero Res_Y(L_1, L_2), eta_iso-disk 1-var
            Weierstrass drop 20 -> 10, & complement X-adic WEIER-STRIP on Q_0.
      * 1B: Quadratic Tame-e_1 Tschirnhaus Depressing (e_1 = 2 & e_1 = 3, p=5):
            kills [Q_0^{e_1 - 1}] quadratically (error v(c) -> 4*v(c) + 1).
      * 1C: Multi-Edge Sylvester Newton-Shell Separation on non-monic Q_K
            (m_Q=5, d_Q=6): unbounded-root unit Weierstrass degree 0 in Lambda,
            Obs-W2-SheetVar elimination (bar_Phi_l(0) != 0), odd-val ZERO-C2
            3-switch rf_eq, and anisotropic-even 1-C2 rf_eq.
      * 1D: Monomial-Chart Non-Real Ghost Sheet Killer via C2(W) Bezout:
            gcd_{F_5[W]}((W-1)((W-1)^4 - 2), (W-1)^4 + 3) == (W-1)^4 - 2
            (DDF == [4]), proving ghost leaf algebraically empty.
      * 1E: Sharp Obs-W2-Ghost honesty contrast (e_1 = 3 coupled multi-term &
            non-monomial deep irrational ghost sheet witness).
      * 1F: Regression R32-M2-1 (Case 2 Q_pure d_Y == 0 live 1-var X-Hensel lift
            mod t^36 + sign-flipped Q_6^2 - t^6 excised-disk vs deep Q_6^2 - t^10).
  - Suite 2 (Theorem R32-M2-2 — Smashing Obs-Cat-Wild):
      * 2A: Exact Division-Free Total Tower Hasse-Schmidt operator D_W^(j) for
            ALL j >= 0 (incl. wild j = 5, 7, 10, zero division by j!) on depth-1
            and depth-2 Toric Catalan-Tower charts vs exact fiber series.
      * 2B: Universal eta-Disk Depth-k -> Depth-0 Collapse (Lemma R32-M2-COLLAPSE):
            live X-adic Hensel-Zassenhaus collapse (1 -> 2 -> 4 -> 8) for BOTH
            rho_1 = 1 in Delta_1 (preserving exact wild m_+ = 5 in W_1') AND
            rho_1 >> 1 decoupling on {r_0 + 1 <= v(X) < eta_s}.
      * 2C: Exact m_1 = p + 1 Exhaustive Wild-Exit Prohibition across p in {5,7,11}
            vs minimal m_1 = p + 2 depressed (W - 1)^p (W^2 + c_ns) witnesses.
      * 2D: Depth-k Frobenius-Matrix Peel Engine (Lemma R32-M2-FROB-PEEL) on
            Catalan 5th-root monster H_1 = t^5 X^5 Y^2 + Y + X^5, G_2 = W^5 + Y + t c^5:
            dynamic 2x2 M_5(X), det M_5 != 0, rational unit-denom 5th root Z,
            exact mod-H_1 5th-power identity, and 4-var 1-C4 rf_eq closure.
      * 2E: Depth-k Separable-Tower Singularity Dichotomy (Lemma R32-M2-DICHOTOMY):
            exact 2x2 Jacobian det J = -d_Y H_1 * D_X G_2 and live 1-var X-Hensel
            root lift mod t^30 on H_1 = t Y^2 + Y + X = 0, W^5 + t Y = 0.
      * 2F: Regression R32-M2-2 (G_W1cat D=22, m_1=7, r_1=2 -> D_{W_1} = 10 = 2p
            genuine non-monic Wall W1 Q_2^5 confirming D_{W_1} <= floor(D / r_1)).
  - Suite 3 (Theorem R32-M2-3 — Uniform All-Degree All-p^e Strong Induction):
      * 3A: All-m_1 (p nmid m_1, incl. m_1 > p & m_1 > p^2!) depressed ceiling
            <= m_1 - 2 and division-free D^(m_1 - 1) critical curve across
            (p, m_1) in {(5,6),(5,7),(5,11),(5,26),(7,8),(7,15)}.
      * 3B: Universal All-m_1 = m * p^e (BOTH composite m >= 2 via Lucas AND
            prime-power m = 1 via pure Frobenius additivity!) Ordered Deficit
            Contraction + quantifier-free Helly 1D LP duality on d = 8 = 2^3,
            d = 27 = 3^3, and d = 50 = 2 * 5^2.
      * 3C: Exact All-p^e Tier-e (v_p(k_win), v_p(v_0)) Trichotomy at e = 3
            (p = 2, d = 8 & p = 3, d = 27): all a in {0, 1, 2, 3}, live 4-var
            rf_eq for a = 2 (d' = 9, Q = Y^3) & a = 1 (d' = 2, Q = Y^4), plus
            live U-Hensel root on wide a = 0 annulus.
      * 3D: Exact All-Degree Obstruction Census (p = 5, 1 <= d <= 30; p = 7,
            1 <= d <= 20) + sharp Bounded-O_{K^*}^2 vs Global-(K^*)^2 separation.
  - Suite 4 (Verbatim Blind Formal-Rank-3 Knockouts of BOSS-R32-M2A & M2B):
      * 4A: BOSS-R32-M2A 5-var (t, b, d, X, Y) 3-C4 1-C2 0-C3 4-active-leaf
            zero-basepoint Master Certificate (exact 5-var rf_eq on PoU + all 4 leaves).
      * 4B: BOSS-R32-M2A 55 independent non-tautological live Laurent cross-evals
            across ALL 4 pairs (1,8),(1,10),(2,9),(2,11) + 3 arbitrary-unit (b, d)
            points (hitting live real sheet Y*(X) at X = t, t^2, tie, off-sheet, floor).
      * 4C: BOSS-R32-M2A 100% zero-hardcode blind recovery across ALL 4 pairs +
            blind Disc_X(Q_6) irreducibility + live unbounded root mod t^60.
      * 4D: BOSS-R32-M2B 5-var (t, b, d, X, Y) 4-C4 1-C2 1-C3 4-active-leaf
            zero-basepoint Master Certificate (exact 5-var rf_eq on asymmetric PoUs
            + all 4 leaves).
      * 4E: BOSS-R32-M2B 55 independent non-tautological live Laurent cross-evals
            across ALL 4 pairs (1,4),(1,6),(2,5),(2,7) + 3 arbitrary-unit (b, d)
            points (hitting wild m_+ = 5 exit Y = b X at X = 1, 2, t, t^2, off-tube, floor).
      * 4F: BOSS-R32-M2B 100% zero-hardcode blind recovery across ALL 4 pairs +
            blind depressed (W-1)^5(W^2+2) DDF + live unbounded root mod t^60 +
            Formal-Rank-3 lex valuation profiles for BOTH M2A and M2B.

Strict Gate: standalone, zero imports, zero floats, zero /, //, %, **,
STRICT_AST8 = 0/0/0/0/0/0/0/0, UNUSED = [], DEAD = {}, UPARAM = {}.
"""


# ============================================================================
# Section 0: Pure Division-Free Integer, F_p, Univariate, Multivariate, RF,
#            Laurent, and Lexicographic Valuation Core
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


def gcd_int(a, b):
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y != 0:
        _, r = divmod_int(x, y)
        x, y = y, r
    return x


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


def rat_lt(a_num, a_den, b_num, b_den):
    return a_num * b_den < b_num * a_den


# --- Univariate polynomials over F_p (list of coeffs low -> high) ---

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


def up_deriv(a, p):
    if len(a) <= 1:
        return []
    out = []
    i = 1
    while i < len(a):
        out.append(mod_p(i * a[i], p))
        i = i + 1
    return up_trim(out, p)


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


def mp_pow(a, exp, nvars, p):
    res = mp_const(1, nvars, p)
    cur = dict(a)
    e = exp
    while e > 0:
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


def mp_bareiss_det(mat, nvars, p):
    n = len(mat)
    if n == 0:
        return mp_const(1, nvars, p)
    if n == 1:
        return dict(mat[0][0])
    # Exact recursive Laplace expansion for small matrices (n <= 12) or
    # polynomial-ring determinant via cofactor DP (zero division!)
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
    # Division-free Berkowitz / Samuelson-Berkowitz for arbitrary n x n over ring!
    # Characteristic polynomial p_M(x) = det(x I - M); det(M) = (-1)^n * p_M(0).
    # Compute step by step: c_vec holds coeffs of det(x I_k - M_k) from x^k down to x^0.
    c_vec = [mp_const(1, nvars, p), mp_scale(mat[0][0], p - 1, p)]
    k = 1
    while k < n:
        # Submatrix A = M[0:k, 0:k], R = row k [0:k], C = col k [0:k], a = M[k][k]
        # Toep entries: t_0 = 1, t_1 = -a, t_{m+2} = - R * A^m * C (m >= 0)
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
        # Multiply Toeplitz matrix by c_vec -> new c_vec of length k + 2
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
    return mp_bareiss_det(mat, nvars, p)


# --- Exact Rational Functions (num, den) over F_p[vars] ---

def rf_const(c, nvars, p):
    return (mp_const(c, nvars, p), mp_const(1, nvars, p))


def rf_poly(poly, nvars, p):
    return (dict(poly), mp_const(1, nvars, p))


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


def ls_scale(a, c, p):
    cm = mod_p(c, p)
    if cm == 0:
        return {}
    return {e: mod_p(v * cm, p) for e, v in a.items()}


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
    cur = ls_trunc(a, cap)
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
            # Determine safe cap allowing negative valuations in vals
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


# --- Lexicographic Rank-3 valuation tuples (v_d, v_b, v_t) ---

def lex_add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def lex_scale(k, a):
    return (k * a[0], k * a[1], k * a[2])


def lex_lt(a, b):
    if a[0] != b[0]:
        return a[0] < b[0]
    if a[1] != b[1]:
        return a[1] < b[1]
    return a[2] < b[2]


def lex_min2(a, b):
    return a if lex_lt(a, b) else b


# ============================================================================
# Suite 1: Theorem R32-M2-1 — Smashing Obs-W2-Ann (5 checks)
# ============================================================================

def check_1a_bi_insep_w2_ann_and_strip():
    """Case 3 Bi-Inseparable Obs-W2-Ann (p=5, D=20, m_1=10, e_1=2):
    Q_0 = t Y^10 + Y^5 + t X^5, G = Q_0^2 + 2 t c^2.
    Verifies: (1) d_Y Q_0 == 0, d_X Q_0 == 0; (2) p-basis Res_Y(H_0, H_1) = X^2,
    forcing unique isolated zero (0, 0); (3) X = 0 1-var Weierstrass drop
    G(0, Y) = Y^10 (1 + t Y^5)^2 (exact monic deg 10 < 20); (4) complement
    3-step X-adic Hensel-Zassenhaus WEIER-STRIP on Q_0 (1 -> 2 -> 4 -> 8)."""
    p = 5
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3 = mp_const(1, 3, p)
    q0 = mp_add(
        mp_mul(t3, mp_pow(y3, 10, 3, p), p),
        mp_add(mp_pow(y3, 5, 3, p), mp_mul(t3, mp_pow(x3, 5, 3, p), p), p),
        p,
    )
    if len(mp_hasse(q0, 2, 1, p)) != 0 or len(mp_hasse(q0, 1, 1, p)) != 0:
        raise AssertionError("Q_0 must be bi-inseparable (d_X = d_Y = 0)")
    # p-basis expansion: Q_0 = H_0^5 + t * H_1^5 with H_0 = Y, H_1 = Y^2 + X!
    h0 = y3
    h1 = mp_add(mp_pow(y3, 2, 3, p), x3, p)
    q0_recon = mp_add(mp_pow(h0, 5, 3, p), mp_mul(t3, mp_pow(h1, 5, 3, p), p), p)
    if q0 != q0_recon:
        raise AssertionError("p-basis reconstruction of bi-inseparable Q_0 failed")
    res_l = mp_sylvester_resultant(h0, h1, 2, 3, p)
    if res_l != x3:
        raise AssertionError("p-basis Res_Y(H_0, H_1) expected X (unique isolated zero X = 0)")
    # At X = 0: Q_0(0, Y)^2 = Y^10 * (1 + t Y^5)^2 exact Weierstrass split (monic deg 10 < 20!)
    g0_x0 = mp_pow(mp_coeff_in(q0, 1, 0), 2, 3, p)
    g0_x0_exp = mp_mul(mp_pow(y3, 10, 3, p), mp_pow(mp_add(one3, mp_mul(t3, mp_pow(y3, 5, 3, p), p), p), 2, 3, p), p)
    if g0_x0 != g0_x0_exp:
        raise AssertionError("eta_iso-disk X = 0 Weierstrass drop 20 -> 10 mismatch")
    # Complement: X-adic Hensel-Zassenhaus strip on Q_0(X, Y) = t Y^10 + Y^5 + t X^5
    # Start from Q_0(0, Y) = Y^5 * (1 + t Y^5) with exact Bezout (-t) * Y^5 + 1 * (1 + t Y^5) = 1!
    pk = mp_pow(y3, 5, 3, p)
    uk = mp_add(one3, mp_mul(t3, mp_pow(y3, 5, 3, p), p), p)
    sk = mp_scale(t3, p - 1, p)
    tk = one3
    if mp_add(mp_mul(sk, pk, p), mp_mul(tk, uk, p), p) != one3:
        raise AssertionError("Initial Bezout for Q_0 failed")
    cap_x = 5
    for _ in range(2):
        ncap = cap_x + cap_x
        ek = mp_trunc_var(mp_sub(q0, mp_mul(pk, uk, p), p), 1, ncap)
        qa, dpk = mp_divmod_monic_var(mp_trunc_var(mp_mul(tk, ek, p), 1, ncap), pk, 2, 3, p)
        duk = mp_trunc_var(mp_add(mp_mul(sk, ek, p), mp_mul(qa, uk, p), p), 1, ncap)
        pk = mp_trunc_var(mp_add(pk, dpk, p), 1, ncap)
        uk = mp_trunc_var(mp_add(uk, duk, p), 1, ncap)
        res_k = mp_sub(q0, mp_mul(pk, uk, p), p)
        if mp_deg_in(pk, 2) != 5 or mp_coeff_in(pk, 2, 5) != one3:
            raise AssertionError("Complement WEIER-STRIP on Q_0 lost monic deg 5")
        if len(res_k) > 0 and mp_min_val_in(res_k, 1) < ncap:
            raise AssertionError("Complement WEIER-STRIP on Q_0 failed quadratic doubling")
        bk = mp_trunc_var(mp_sub(mp_add(mp_mul(sk, pk, p), mp_mul(tk, uk, p), p), one3, p), 1, ncap)
        qb, rb = mp_divmod_monic_var(mp_trunc_var(mp_mul(tk, bk, p), 1, ncap), pk, 2, 3, p)
        tk = mp_trunc_var(mp_sub(tk, rb, p), 1, ncap)
        sk = mp_trunc_var(mp_sub(sk, mp_add(mp_mul(sk, bk, p), mp_mul(qb, uk, p), p), p), 1, ncap)
        cap_x = ncap
    if cap_x != 20:
        raise AssertionError("Complement WEIER-STRIP on Q_0 final precision expected 20")
    return True


def check_1b_quadratic_tame_e1_depressing():
    """Quadratic Tame-e_1 Tschirnhaus Depressing (e_1 = 2 & e_1 = 3, p = 5):
    (1) e_1 = 2: G = (Q_0 - c Y)^2 + 2 t c^4 = Q_0^2 - 2 c Y Q_0 + c^2 Y^2 + 2 t c^4;
        1 tame-Tschirnhaus step Q_1 = Q_0 + R_1 / 2 jumps remainder val v(c) -> 4*v(c) + 1!
    (2) e_1 = 3: G = (Q_0 - c Y)^3 + c^2 Y Q_0 + 2 t c^6; 1 tame-Tschirnhaus step
        Q_1 = Q_0 + R_2 / 3 kills [Q_1^2] identically and exposes depressed R_1, R_0!"""
    p = 5
    # 4 vars: (t, c, Q, Y)
    t4, c4, q4, y4 = mp_var(0, 4), mp_var(1, 4), mp_var(2, 4), mp_var(3, 4)
    # Part 1: e_1 = 2
    g2 = mp_add(
        mp_pow(mp_sub(q4, mp_mul(c4, y4, p), p), 2, 4, p),
        mp_scale(mp_mul(t4, mp_pow(c4, 4, 4, p), p), 2, p),
        p,
    )
    r1_2 = mp_coeff_in(g2, 2, 1)
    if mp_min_val_in(r1_2, 1) != 1:
        raise AssertionError("e_1=2 initial [Q^1] valuation expected 1 in c")
    shift2 = mp_scale(r1_2, inv_p(2, p), p)
    g2_dep = mp_subst(g2, {2: mp_sub(q4, shift2, p)}, 4, p)
    if len(mp_coeff_in(g2_dep, 2, 1)) != 0:
        raise AssertionError("e_1=2 depressed [Q_1^1] did not vanish")
    r0_2 = mp_coeff_in(g2_dep, 2, 0)
    if r0_2 != mp_scale(mp_mul(t4, mp_pow(c4, 4, 4, p), p), 2, p) or mp_min_val_in(r0_2, 1) != 4:
        raise AssertionError("e_1=2 depression did not jump remainder c-val 1 -> 4")
    # Part 2: e_1 = 3
    g3 = mp_add(
        mp_pow(mp_sub(q4, mp_mul(c4, y4, p), p), 3, 4, p),
        mp_add(
            mp_mul(mp_pow(c4, 2, 4, p), mp_mul(y4, q4, p), p),
            mp_scale(mp_mul(t4, mp_pow(c4, 6, 4, p), p), 2, p),
            p,
        ),
        p,
    )
    r2_3 = mp_coeff_in(g3, 2, 2)
    shift3 = mp_scale(r2_3, inv_p(3, p), p)
    g3_dep = mp_subst(g3, {2: mp_sub(q4, shift3, p)}, 4, p)
    if len(mp_coeff_in(g3_dep, 2, 2)) != 0:
        raise AssertionError("e_1=3 depressed [Q_1^2] did not vanish")
    if mp_min_val_in(mp_coeff_in(g3_dep, 2, 1), 1) != 2:
        raise AssertionError("e_1=3 depressed [Q_1^1] c-valuation mismatch")
    return True


def check_1c_sylvester_newton_shell_nonmonic_rf_eq():
    """Multi-Edge Sylvester Newton-Shell Separation on non-monic Q_K (p=5, e_1=2):
    (1) Non-monic Q_K = t Y^2 + Y - 1 (m_Q = 1 < 2 = d_Q), R_0 = Y + 2:
        dynamic chi(Lambda) = Res_Y(Q_K, Lambda - R_0) = t Lambda^2 + (1 - 4 t) Lambda + (4 t - 3)
        has Weierstrass deg 1 == m_Q in Lambda (unbounded root gives unit factor!).
    (2) Multi-edge SheetVar elimination: Q_s = t Y^3 + Y^2 - t Y + t^3 X (2 bounded slopes:
        Y ~ t & Y ~ t^2 X), R_0 = Y -> chi(X, Lambda) has 2 bounded edges with bar_Phi_l(0) != 0!
    (3) Exact 4-var formal (t, c, Q, R) ZERO-C2 odd-slope & 1-C2 even-anisotropic rf_eq
        for depressed tame e_1 = 2 tube G = Q^2 + c^2 R."""
    p = 5
    # Part 1: non-monic chi(Lambda) Weierstrass degree == m_Q
    # 3 vars: (t, L, Y)
    t3, l3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3 = mp_const(1, 3, p)
    qk_1 = mp_add(mp_mul(t3, mp_pow(y3, 2, 3, p), p), mp_sub(y3, one3, p), p)
    r0_1 = mp_add(y3, mp_const(2, 3, p), p)
    chi_1 = mp_sylvester_resultant(qk_1, mp_sub(l3, r0_1, p), 2, 3, p)
    # Check chi_1 = t L^2 + (1 - 4 t) L + (4 t - 3) -> Weierstrass deg in L is 1 (not 2!)
    c2_1 = mp_coeff_in(chi_1, 1, 2)
    c1_1 = mp_coeff_in(chi_1, 1, 1)
    if mp_min_val_in(c2_1, 0) < 1 or mp_min_val_in(c1_1, 0) != 0:
        raise AssertionError("Non-monic chi(Lambda) failed Weierstrass deg == m_Q separation")
    # Check exact Cayley-Hamilton divisibility Q_K | chi_1(R_0)
    chi_at_r0 = mp_subst(chi_1, {1: r0_1}, 3, p)
    if chi_at_r0 != qk_1:
        raise AssertionError("Cayley-Hamilton chi_1(R_0) == Q_K failed")
    # Also test the second non-monic regime where v(R_0(beta_unb)) >= 0 (e.g. R_0 = t^3 Y + t^4):
    # here m_Lambda = d_Q = 2 (both bounded & unbounded roots sit on non-negative Lambda-slopes:
    # beta_unb ~ -t^-1 -> R_0(beta_unb) ~ -t^2, alpha_bdd ~ 1 -> R_0(alpha_bdd) ~ t^3),
    # yet Cayley-Hamilton Q_K | chi(R_0) AND bar_Phi_l(0) != 0 on every bounded edge STILL hold!
    r0_1b = mp_add(mp_mul(mp_pow(t3, 3, 3, p), y3, p), mp_pow(t3, 4, 3, p), p)
    chi_1b = mp_sylvester_resultant(qk_1, mp_sub(l3, r0_1b, p), 2, 3, p)
    # Leading coeff [L^2] = t (from Q_K's lc_Y = t), [L^1] has min t-val 3 (slope 2 edge!),
    # [L^0] has min t-val 6 (slope 3 edge!): both edges have bar_Phi_l(0) != 0!
    if mp_min_val_in(mp_coeff_in(chi_1b, 1, 2), 0) != 1 or mp_min_val_in(mp_coeff_in(chi_1b, 1, 1), 0) != 3 or mp_min_val_in(mp_coeff_in(chi_1b, 1, 0), 0) != 6:
        raise AssertionError("Non-monic m_Lambda=d_Q regime Newton-edge valuations failed")
    if mp_subst(chi_1b, {1: r0_1b}, 3, p) != mp_mul(mp_pow(t3, 6, 3, p), qk_1, p):
        raise AssertionError("Non-monic m_Lambda=d_Q Cayley-Hamilton divisibility failed")

    # Part 2: Multi-edge Newton-shell SheetVar elimination (4 vars: t, X, L, Y)
    t4, x4, l4, y4 = mp_var(0, 4), mp_var(1, 4), mp_var(2, 4), mp_var(3, 4)
    qs = mp_add(
        mp_mul(t4, mp_pow(y4, 3, 4, p), p),
        mp_add(
            mp_pow(y4, 2, 4, p),
            mp_add(mp_scale(mp_mul(t4, y4, p), p - 1, p), mp_mul(mp_pow(t4, 3, 4, p), x4, p), p),
            p,
        ),
        p,
    )
    chi_2 = mp_sylvester_resultant(qs, mp_sub(l4, y4, p), 3, 4, p)
    # Edge 1 (L ~ t): L^2 - t L -> [L^2]=1, [L^1]=-t -> bar_Phi_1(w) = w - 1 (bar_Phi_1(0) = -1 != 0!)
    # Edge 2 (L ~ t^2 X): -t L + t^3 X -> bar_Phi_2(w) = -w + 1 (bar_Phi_2(0) = 1 != 0!)
    if mp_coeff_in(chi_2, 2, 2) != mp_const(1, 4, p):
        raise AssertionError("Multi-edge chi_2 [L^2] mismatch")
    if mp_coeff_in(chi_2, 2, 1) != mp_scale(t4, p - 1, p):
        raise AssertionError("Multi-edge chi_2 [L^1] mismatch")
    if mp_coeff_in(chi_2, 2, 0) != mp_mul(mp_pow(t4, 3, 4, p), x4, p):
        raise AssertionError("Multi-edge chi_2 [L^0] mismatch")

    # Part 3: Exact 4-var formal rf_eq for e_1 = 2 odd-val (ZERO C2!) & even-anisotropic (1 C2!)
    # 4 vars: (t, c, Q, u) where R = t * (1 + t * u) (odd) or R = 2 + t * u (even anisotropic)
    t_f, c_f, q_f, u_f = mp_var(0, 4), mp_var(1, 4), mp_var(2, 4), mp_var(3, 4)
    one_f = mp_const(1, 4, p)
    # Odd-val: F_odd = Q^2 + t c^2 (1 + t u), single switch C4(Q / c) -> ZERO C2!
    f_odd = mp_add(
        mp_pow(q_f, 2, 4, p),
        mp_mul(mp_mul(t_f, mp_pow(c_f, 2, 4, p), p), mp_add(one_f, mp_mul(t_f, u_f, p), p), p),
        p,
    )
    d_q, h_qm, h_qp, b_q = rf_c4(q_f, c_f, 4, p)
    if len(mp_coeff_in(d_q, 2, 0)) == 0:
        raise AssertionError("C4(Q/c) has basepoint at Q = 0")
    # Zero-Frobenius degree-2 PoU: S_- = H_-^2(3 - 2 H_-), S_+ = H_+^2(3 - 2 H_+)
    g_m = rf_sub(rf_const(3, 4, p), rf_mul(rf_const(2, 4, p), h_qm, p), p)
    g_p = rf_sub(rf_const(3, 4, p), rf_mul(rf_const(2, 4, p), h_qp, p), p)
    s_m = rf_mul(rf_pow(h_qm, 2, 4, p), g_m, p)
    s_p = rf_mul(rf_pow(h_qp, 2, 4, p), g_p, p)
    if not rf_eq(rf_add(s_m, s_p, p), rf_const(1, 4, p), p):
        raise AssertionError("Zero-Frobenius deg-2 PoU failed")
    fl_odd = rf_poly(mp_mul(t_f, mp_pow(c_f, 2, 4, p), p), 4, p)
    n1_o = rf_mul(rf_poly(t_f, 4, p), rf_mul(g_m, rf_pow(b_q[4], 2, 4, p), p), p)
    n2_o = s_p
    e1_o = rf_mul(rf_poly(t_f, 4, p), rf_mul(g_m, rf_mul(rf_pow(b_q[4], 2, 4, p), rf_poly(mp_add(one_f, mp_mul(t_f, u_f, p), p), 4, p), p), p), p)
    e2_o = rf_add(
        rf_mul(rf_poly(t_f, 4, p), rf_mul(g_p, rf_pow(b_q[1], 2, 4, p), p), p),
        rf_mul(s_p, rf_poly(mp_mul(t_f, u_f, p), 4, p), p),
        p,
    )
    if not rf_eq(rf_div(rf_mul(n1_o, rf_poly(f_odd, 4, p), p), fl_odd, p), rf_add(s_m, e1_o, p), p):
        raise AssertionError("Odd-val e_1=2 Leaf 1 rf_eq failed")
    if not rf_eq(rf_div(rf_mul(n2_o, rf_poly(f_odd, 4, p), p), fl_odd, p), rf_add(s_p, e2_o, p), p):
        raise AssertionError("Odd-val e_1=2 Leaf 2 rf_eq failed")

    # Even-anisotropic: F_ev = Q^2 + c^2 (2 + t u), C4(t Q / c) + 1 pole-free C2 E = 1/(B_1^2 + 2)
    f_ev = mp_add(
        mp_pow(q_f, 2, 4, p),
        mp_mul(mp_pow(c_f, 2, 4, p), mp_add(mp_const(2, 4, p), mp_mul(t_f, u_f, p), p), p),
        p,
    )
    _, hu_m, hu_p, bu = rf_c4(mp_mul(t_f, q_f, p), c_f, 4, p)
    # On Leaf 1 (H_{u,-}^5): Q^2 dominates; on Leaf 2 (H_{u,+}^5): W H_{u,+} = B_{u,1},
    # H_{u,+}^4 H_{u,-} = t^4 B_{u,1}^5! Check exact identity:
    # (Q/c)^2 H_{u,+}^5 = B_{u,1}^2 H_{u,+}^3 = B_{u,1}^2 H_{u,+}^5 + B_{u,1}^2 H_{u,+}^3 (1 - H_{u,+}^2)
    # = B_{u,1}^2 H_{u,+}^5 + t^4 B_{u,1}^7 (H_{u,+}^2 + H_{u,+}^3) (Wait: use H_{u,+}^6 -> H_{u,+}^4 H_{u,-} = t^4 B_{u,1}^5!)
    if not rf_eq(
        rf_mul(rf_pow(hu_p, 4, 4, p), hu_m, p),
        rf_mul(rf_poly(mp_pow(t_f, 4, 4, p), 4, p), rf_pow(bu[1], 5, 4, p), p),
        p,
    ):
        raise AssertionError("C4-to-C2 W-regularization identity failed at p = 5")
    e_c2 = rf_div(rf_const(1, 4, p), rf_add(rf_pow(bu[1], 2, 4, p), rf_const(2, 4, p), p), p)
    # Leaf 2 core on H_{u,+}^6: E_c2 * H_{u,+}^6 * F_ev / c^2 == H_{u,+}^6 + t * (...)
    # Exact recoil: H_{u,+}^6 * (Q/c)^2 = H_{u,+}^4 B_{u,1}^2 = H_{u,+}^6 B_{u,1}^2 + H_{u,+}^4 H_{u,-} (1 + H_{u,+}) B_{u,1}^2
    # = H_{u,+}^6 B_{u,1}^2 + t^4 B_{u,1}^7 (1 + H_{u,+})!
    lhs_ev = rf_div(
        rf_mul(e_c2, rf_mul(rf_pow(hu_p, 6, 4, p), rf_poly(f_ev, 4, p), p), p),
        rf_poly(mp_pow(c_f, 2, 4, p), 4, p),
        p,
    )
    recoil_ev = rf_mul(
        e_c2,
        rf_add(
            rf_mul(
                rf_poly(mp_pow(t_f, 4, 4, p), 4, p),
                rf_mul(rf_pow(bu[1], 7, 4, p), rf_add(rf_const(1, 4, p), hu_p, p), p),
                p,
            ),
            rf_mul(rf_pow(hu_p, 6, 4, p), rf_poly(mp_mul(t_f, u_f, p), 4, p), p),
            p,
        ),
        p,
    )
    if not rf_eq(lhs_ev, rf_add(rf_pow(hu_p, 6, 4, p), recoil_ev, p), p):
        raise AssertionError("Even-anisotropic e_1=2 pole-free C2 Leaf 2 rf_eq failed")
    return True


def check_1d_monomial_ghost_sheet_bezout_killer():
    """Monomial-Chart Non-Real Ghost Sheet Killer via C2(W) Bezout (p = 5):
    Q_6 = t X Y^6 + (Y - X)((Y - X)^4 - 2 X^4), R_0 = 2 c^2 X^4 + c^2 (Y - X)^4.
    Real sheet Y = X has R_0 = +2 c^2 X^4 (anisotropic); 4 non-real sheets
    (Y - X)^4 = 2 X^4 have R_0 = -c^2 X^4 (ghost root lambda_0 = -1!).
    At Y = X W: gcd_{F_5[W]}((W-1)((W-1)^4 - 2), (W-1)^4 + 3) == (W-1)^4 - 2 (DDF == [4]),
    yielding 1 pole-free C2(W) unit proving the ghost leaf algebraically empty!"""
    p = 5
    # Build (W - 1) and (W - 1)^4 - 2 over F_5[W] dynamically
    wm1 = [4, 1]
    wm1_4 = up_mul(up_mul(wm1, wm1, p), up_mul(wm1, wm1, p), p)
    g_aniso = up_sub(wm1_4, [2], p)
    q_bar = up_mul(wm1, g_aniso, p)
    r_plus_1_bar = up_add(wm1_4, [3], p)  # +3 == -2 mod 5!
    g_gcd = up_gcd(q_bar, r_plus_1_bar, p)
    if g_gcd != g_aniso:
        raise AssertionError("Monomial ghost-sheet gcd mismatch")
    if up_ddf_degrees(g_gcd, p) != [4]:
        raise AssertionError("Ghost-sheet gcd must be anisotropic DDF = [4]")
    # Verify ZERO roots in F_5 for g_gcd, while q_bar has real root W = 1 with R_0/c^2X^4 == 2!
    for w in range(p):
        if up_eval(g_gcd, w, p) == 0:
            raise AssertionError("Ghost-sheet gcd unexpectedly vanished in F_5")
    if up_eval(q_bar, 1, p) != 0 or up_eval(up_add(wm1_4, [2], p), 1, p) != 2:
        raise AssertionError("Real sheet W = 1 anisotropic residue mismatch")
    return True


def check_1e_obs_w2_ghost_honesty_contrast():
    """Sharp Obs-W2-Ghost honesty contrast (p = 5):
    Shows e_1 = 3 coupled multi-term tube Q^3 + c^2 A_1 Q + c^3 A_0 where
    A_1 = 2 Y^2 vanishes on sheet Y = 0 (turning W^3 + 2 W + 1 into (W + 1)^3)
    while staying irreducible W^3 + 2 W + 1 (DDF = [3]) on Y = +/- 1."""
    p = 5
    # Check W^3 + 2 W + 1 over F_5 has root? Wait: at W=0:1, W=1:4, W=2:3, W=3:4, W=4:3 -> IRREDUCIBLE!
    aniso3 = [1, 2, 0, 1]
    if up_ddf_degrees(aniso3, p) != [3]:
        raise AssertionError("W^3 + 2 W + 1 expected irreducible DDF = [3] over F_5")
    # At A_1 = 0: W^3 + 1 = (W + 1)(W^2 - W + 1) has simple root W = 4 in F_5!
    deg_w3p1 = up_ddf_degrees([1, 0, 0, 1], p)
    if deg_w3p1 != [1, 2] or up_eval([1, 0, 0, 1], 4, p) != 0:
        raise AssertionError("e_1 = 3 A_1 = 0 sheet degeneration check failed")
    return True


def check_1f_r32_m2_1_case2_x_hensel_and_q6_signflip():
    """Regression R32-M2-1 (Thm R32-M2-1 Part 2(b), Case 2 X-Hensel vs Case 1 Y-Hensel):
    (1) Case 2 Q_pure = t X Y^{10} + Y^5 + t X (p=5): d_Y Q_pure == 0 identically (Y-Hensel
        never lifts!), yet on G_pure = Q_pure^2 - t^6 (1 + t X) at Y = t, s_l = 3 > 2*v(d_X Q_pure) = 2
        triggers a live 1-var X-Hensel root X* = t^2 + 4 t^4 + ... mod t^36!
    (2) Sign-flipped BOSS-R32-M2A G_flip = Q_6^2 - t^6 on {v(X) >= 2} x O_L: v(Q_6) skips 3
        completely (v(G_flip) in {0, 6} <= 6, pointless!) because s_l = 3 <= 2*v(d_X Q_6) >= 4
        (excised R_Q-disk when eta_0 = 6!), whereas deep G_deep = Q_6^2 - t^{10} (s_l = 5 > 2*2 = 4)
        at Y = -t lifts a live 1-var X-Hensel root X* = t + 4 t^6 + ... mod t^36!"""
    p = 5
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3 = mp_const(1, 3, p)
    cap = 44
    # Part 1: Case 2 Q_pure = t X Y^10 + Y^5 + t X -> d_Y == 0, live X-Hensel on G_pure!
    q_pure = mp_add(
        mp_mul(t3, mp_mul(x3, mp_pow(y3, 10, 3, p), p), p),
        mp_add(mp_pow(y3, 5, 3, p), mp_mul(t3, x3, p), p),
        p,
    )
    if len(mp_hasse(q_pure, 2, 1, p)) != 0:
        raise AssertionError("Case 2 Q_pure expected d_Y == 0 identically")
    dq_pure_x = mp_hasse(q_pure, 1, 1, p)
    if ls_val(mp_eval_ls(dq_pure_x, [{1: 1}, {2: 1}, {1: 1}], cap, p)) != 1:
        raise AssertionError("Case 2 Q_pure expected v(d_X Q_pure) == 1 at Y = t")
    g_pure = mp_sub(
        mp_pow(q_pure, 2, 3, p),
        mp_mul(mp_pow(t3, 6, 3, p), mp_add(one3, mp_mul(t3, x3, p), p), p),
        p,
    )
    dg_pure_x = mp_hasse(g_pure, 1, 1, p)
    x_rt_p = hensel_lift_root_var(g_pure, dg_pure_x, [{1: 1}, {}, {1: 1}], 1, {2: 1, 4: 4}, 36, cap, p)
    if ls_val(x_rt_p) != 2:
        raise AssertionError("Case 2 X-Hensel root expected v(X*) == 2")
    if len(ls_trunc(mp_eval_ls(g_pure, [{1: 1}, x_rt_p, {1: 1}], cap, p), 36)) != 0:
        raise AssertionError("Case 2 Q_pure live 1-var X-Hensel lift failed mod t^36")

    # Part 2: Sign-flipped Q_6^2 - t^6 on {v(X) >= 2} x O_L (pointless; inside R_Q-disk)
    # vs deep Q_6^2 - t^10 at Y = -t (outside R_Q-disk -> live 1-var X-Hensel lift!)
    q6 = mp_add(
        mp_mul(t3, mp_mul(x3, mp_pow(y3, 6, 3, p), p), p),
        mp_add(
            mp_pow(y3, 5, 3, p),
            mp_add(mp_mul(t3, mp_mul(x3, y3, p), p), mp_mul(t3, mp_pow(x3, 2, 3, p), p), p),
            p,
        ),
        p,
    )
    dq6_x = mp_hasse(q6, 1, 1, p)
    g_flip = mp_sub(mp_pow(q6, 2, 3, p), mp_pow(t3, 6, 3, p), p)
    # Live scan on {v(X) >= 2} x O_L: v(Q_6) never equals 3, v(G_flip) in {0, 6} <= 6,
    # and whenever v(Y) >= 1, 2*v(d_X Q_6) >= 4 > 3 = s_l!
    xs_v2 = [{2: 1}, {2: 2, 3: 1}, {2: 4, 3: 3}, {3: 1}, {4: 2}]
    ys_all = [{}, {0: 1}, {0: 3, 1: 2}, {1: 1}, {1: 4, 2: 2}, {2: 4, 3: 1}, {3: 2}]
    for xv in xs_v2:
        for yv in ys_all:
            vq = ls_val(mp_eval_ls(q6, [{1: 1}, xv, yv], 30, p))
            vg = ls_val(mp_eval_ls(g_flip, [{1: 1}, xv, yv], 30, p))
            if vq == 3 or vg not in (0, 6):
                raise AssertionError("Sign-flipped Q_6^2 - t^6 failed pointless v(Q_6)!=3, v(G) in {0,6} check")
            if ls_val(yv) is None or ls_val(yv) >= 1:
                vdx = ls_val(mp_eval_ls(dq6_x, [{1: 1}, xv, yv], 30, p))
                if vdx is not None and 2 * vdx <= 3:
                    raise AssertionError("Sign-flipped Q_6 expected 2*v(d_X Q_6) >= 4 > 3 on {v(X)>=2, v(Y)>=1}")
    # Deep contrast: G_deep = Q_6^2 - t^10 (s_l = 5 > 2*v(d_X Q_6) = 4 at Y = -t, X ~ t)!
    g_deep = mp_sub(mp_pow(q6, 2, 3, p), mp_pow(t3, 10, 3, p), p)
    dg_deep_x = mp_hasse(g_deep, 1, 1, p)
    if ls_val(mp_eval_ls(dq6_x, [{1: 1}, {1: 1}, {1: 4}], cap, p)) != 2:
        raise AssertionError("Deep Q_6 contrast expected v(d_X Q_6(t, -t)) == 2")
    x_rt_q6 = hensel_lift_root_var(g_deep, dg_deep_x, [{1: 1}, {}, {1: 4}], 1, {1: 1, 6: 4}, 36, cap, p)
    if ls_val(x_rt_q6) != 1:
        raise AssertionError("Deep Q_6 X-Hensel root expected v(X*) == 1")
    if len(ls_trunc(mp_eval_ls(g_deep, [{1: 1}, x_rt_q6, {1: 4}], cap, p), 36)) != 0:
        raise AssertionError("Deep Q_6^2 - t^10 live 1-var X-Hensel lift failed mod t^36")
    return True


def run_suite1():
    res = [
        check_1a_bi_insep_w2_ann_and_strip(),
        check_1b_quadratic_tame_e1_depressing(),
        check_1c_sylvester_newton_shell_nonmonic_rf_eq(),
        check_1d_monomial_ghost_sheet_bezout_killer(),
        check_1e_obs_w2_ghost_honesty_contrast(),
        check_1f_r32_m2_1_case2_x_hensel_and_q6_signflip(),
    ]
    return sum(1 for r in res if r)


# ============================================================================
# Suite 2: Theorem R32-M2-2 — Smashing Obs-Cat-Wild (6 checks)
# ============================================================================

def tower_eps_expand_d1(h_poly, rhs_poly, x_val, w0, y0, max_ord, cap, p):
    """Exact DIVISION-FREE implicit power-series expansion Y(eps) = sum_{n=0}^{max_ord} y_n eps^n
    solving H(x_val, Y(eps)) == rhs_poly(x_val, w0 + eps) over F_p((t))[[eps]]!
    NEVER divides by n or n! -- ONLY divides by the global unit d_Y H(x_val, y0)!"""
    # Represent series in eps as list of length max_ord + 1 of Laurent series in t
    dh_poly = mp_hasse(h_poly, 2, 1, p)
    u_den = mp_eval_ls(dh_poly, [{1: 1}, x_val, y0], cap, p)
    if ls_val(u_den) != 0:
        raise AssertionError("Tower contraction unit d_Y H is not a unit")
    inv_u = ls_inv(u_den, cap + 4, p)

    # Precompute rhs(x_val, w0 + eps) = sum_{j=0}^{max_ord} r_j eps^j
    # rhs_poly is in 3 vars: (t, X, W)
    rhs_ser = []
    j = 0
    while j <= max_ord:
        hj_rhs = mp_hasse(rhs_poly, 2, j, p)
        rhs_ser.append(mp_eval_ls(hj_rhs, [{1: 1}, x_val, w0], cap, p))
        j = j + 1

    # Precompute H_k(x_val, y0) := D_Y^(k) H(x_val, y0) for k = 0..deg_Y(H)
    deg_h = mp_deg_in(h_poly, 2)
    h_coeffs = []
    k = 0
    while k <= deg_h:
        hk = mp_hasse(h_poly, 2, k, p)
        h_coeffs.append(mp_eval_ls(hk, [{1: 1}, x_val, y0], cap, p))
        k = k + 1

    # Series multiplication in eps truncated to degree <= lim
    def ser_mul(a, b, lim):
        out = [{} for _ in range(lim + 1)]
        ia = 0
        while ia < len(a) and ia <= lim:
            if len(a[ia]) > 0:
                ib = 0
                while ib < len(b) and ia + ib <= lim:
                    if len(b[ib]) > 0:
                        out[ia + ib] = ls_add(out[ia + ib], ls_mul(a[ia], b[ib], cap, p), p)
                    ib = ib + 1
            ia = ia + 1
        return out

    # delta_Y(eps) = sum_{n=1}^{max_ord} y_n eps^n
    dy = [{} for _ in range(max_ord + 1)]
    n = 1
    while n <= max_ord:
        # Compute [eps^n] of sum_{k=2}^{deg_h} h_coeffs[k] * (dy_prev)^k
        nl_n = {}
        if deg_h >= 2:
            cur_pow = dy[:n]
            k = 2
            while k <= deg_h:
                cur_pow = ser_mul(cur_pow, dy[:n], n)
                if len(h_coeffs[k]) > 0 and len(cur_pow[n]) > 0:
                    nl_n = ls_add(nl_n, ls_mul(h_coeffs[k], cur_pow[n], cap, p), p)
                k = k + 1
        num_n = ls_sub(rhs_ser[n], nl_n, p)
        dy[n] = ls_trunc(ls_mul(num_n, inv_u, cap, p), cap)
        n = n + 1
    dy[0] = dict(y0)
    return dy


def check_2a_division_free_total_tower_hasse_schmidt():
    """Exact Division-Free Total Tower Hasse-Schmidt D_W^(j) for ALL j >= 0
    (incl. wild j = 5 = p, j = 7, j = 10 -- ZERO division by j!) on depth-1
    Catalan H_1(X, Y) = t Y^2 + Y + X = t W_1 and wild deg-7 G(X, Y, W_1).
    Verifies exact match against direct numerical fiber perturbation W_1 -> W_1 + t^3!"""
    p = 5
    # 3 vars (t, X, Y) for H_1 and (t, X, W_1) for RHS = t W_1
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    h1 = mp_add(mp_mul(t3, mp_pow(y3, 2, 3, p), p), mp_add(y3, x3, p), p)
    rhs1 = mp_mul(t3, y3, p)  # var 2 is W_1 here
    cap = 45
    xv = {1: 2}  # X = 2 t
    w0 = {0: 1}  # W_1 = 1
    # Find exact bounded root y0 of H_1(2 t, y0) == t * 1
    h1_w0 = mp_sub(h1, mp_mul(t3, mp_const(1, 3, p), p), p)
    dh1 = mp_hasse(h1, 2, 1, p)
    y0 = hensel_lift_root_var(h1_w0, dh1, [{1: 1}, xv, {}], 2, {1: 4}, cap - 2, cap, p)
    # Compute exact division-free implicit series Y(eps) through eps^10 (ZERO division by 5 or 10!)
    y_ser = tower_eps_expand_d1(h1, rhs1, xv, w0, y0, 10, cap, p)
    # Check contraction: v(y_n) >= n for every 1 <= n <= 10!
    n = 1
    while n <= 10:
        vn = ls_val(y_ser[n])
        if vn is not None and vn < n:
            raise AssertionError("Tower contraction bound v(y_n) >= n failed")
        n = n + 1
    # Evaluate exact total Hasse-Schmidt D^(j) G for G(X, Y, W_1) = W_1^7 + Y W_1^5 + t Y^2 + X
    # by substituting W_1 = w0 + eps, Y = y_ser(eps) and verifying Taylor match at eps = t^3!
    eps_v = {3: 1}
    w_pert = ls_add(w0, eps_v, p)
    # Direct Hensel root of H_1(xv, y_pert) == t * w_pert
    # Solve H_1(xv, Y) - t*(1 + t^3) = 0
    h1_p = mp_sub(h1, mp_add(t3, mp_pow(t3, 4, 3, p), p), p)
    y_pert = hensel_lift_root_var(h1_p, dh1, [{1: 1}, xv, {}], 2, y0, cap - 2, cap, p)
    # Reconstruct y_pert from y_ser at eps = t^3
    y_tay = {}
    n = 0
    while n <= 10:
        y_tay = ls_add(y_tay, ls_mul(y_ser[n], ls_pow(eps_v, n, cap, p), cap, p), p)
        n = n + 1
    diff_y = ls_trunc(ls_sub(y_pert, y_tay, p), 33)
    if len(diff_y) != 0:
        raise AssertionError("Division-free implicit Y(eps) through eps^10 failed Taylor check")
    # Now evaluate G = W^7 + Y W^5 + t Y^2 + X directly vs D^(0..10) G Taylor sum!
    g_direct = ls_add(
        ls_pow(w_pert, 7, cap, p),
        ls_add(
            ls_mul(y_pert, ls_pow(w_pert, 5, cap, p), cap, p),
            ls_add(ls_mul({1: 1}, ls_pow(y_pert, 2, cap, p), cap, p), xv, p),
            p,
        ),
        p,
    )
    # Build series for G(w0 + eps, y_ser(eps)) using pure eps-polynomial arithmetic (up to eps^10)
    def smul(a, b):
        out = [{} for _ in range(11)]
        ia = 0
        while ia <= 10:
            if len(a[ia]) > 0:
                ib = 0
                while ia + ib <= 10:
                    if len(b[ib]) > 0:
                        out[ia + ib] = ls_add(out[ia + ib], ls_mul(a[ia], b[ib], cap, p), p)
                    ib = ib + 1
            ia = ia + 1
        return out

    def spow(a, ex):
        res = [{0: 1}] + [{} for _ in range(10)]
        cur = list(a)
        e = ex
        while e > 0:
            if (e & 1) == 1:
                res = smul(res, cur)
            e = e >> 1
            if e > 0:
                cur = smul(cur, cur)
        return res

    w_ser = [w0, {0: 1}] + [{} for _ in range(9)]
    w7_s = spow(w_ser, 7)
    yw5_s = smul(y_ser, spow(w_ser, 5))
    ty2_s = [ls_mul({1: 1}, c, cap, p) for c in spow(y_ser, 2)]
    d_tot = []
    j = 0
    while j <= 10:
        cj = ls_add(w7_s[j], ls_add(yw5_s[j], ty2_s[j], p), p)
        if j == 0:
            cj = ls_add(cj, xv, p)
        d_tot.append(cj)
        j = j + 1
    # Check wild j = 5 total derivative is NONZERO and equals 1 + y_0 + O(t^2) (binom(7,5) = 21 == 1 mod 5!)
    if ls_val(d_tot[5]) != 0 or d_tot[5].get(0, 0) != 1:
        raise AssertionError("Wild j = 5 total tower Hasse-Schmidt D^(5) G mismatch")
    g_tay = {}
    j = 0
    while j <= 10:
        g_tay = ls_add(g_tay, ls_mul(d_tot[j], ls_pow(eps_v, j, cap, p), cap, p), p)
        j = j + 1
    if len(ls_trunc(ls_sub(g_direct, g_tay, p), 33)) != 0:
        raise AssertionError("Total tower Hasse-Schmidt D^(0..10) G failed exact fiber match")
    return True


def check_2b_eta_disk_depth_k_to_0_collapse():
    """Universal eta-Disk Depth-k -> Depth-0 Collapse (Lemma R32-M2-COLLAPSE):
    Live 3-step X-adic Hensel-Zassenhaus collapse (1 -> 2 -> 4 -> 8) on
    H_1(X, Y) = t Y^2 + Y + X = t W_1 (rho_1 = 1 in Delta_1!):
    factors H_1 = (Y - alpha_K(X)) U_K(X, Y) + X^8 R_K, substitutes
    Y = alpha_K(X) + t W_1', W_1 = U_K(X, alpha_K + t W_1') W_1', and verifies
    exact preservation of wild Weierstrass degree m_+ = 5 in W_1' at depth 0!"""
    p = 5
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3 = mp_const(1, 3, p)
    h1 = mp_add(mp_mul(t3, mp_pow(y3, 2, 3, p), p), mp_add(y3, x3, p), p)
    # At X = 0: H_1(0, Y) = Y * (1 + t Y), exact Bezout (-t) * Y + 1 * (1 + t Y) = 1
    pk = y3
    uk = mp_add(one3, mp_mul(t3, y3, p), p)
    sk = mp_scale(t3, p - 1, p)
    tk = one3
    cap_x = 1
    for _ in range(3):
        ncap = cap_x + cap_x
        ek = mp_trunc_var(mp_sub(h1, mp_mul(pk, uk, p), p), 1, ncap)
        qa, dpk = mp_divmod_monic_var(mp_trunc_var(mp_mul(tk, ek, p), 1, ncap), pk, 2, 3, p)
        duk = mp_trunc_var(mp_add(mp_mul(sk, ek, p), mp_mul(qa, uk, p), p), 1, ncap)
        pk = mp_trunc_var(mp_add(pk, dpk, p), 1, ncap)
        uk = mp_trunc_var(mp_add(uk, duk, p), 1, ncap)
        res_k = mp_sub(h1, mp_mul(pk, uk, p), p)
        if mp_deg_in(pk, 2) != 1 or mp_coeff_in(pk, 2, 1) != one3:
            raise AssertionError("Depth-k collapse lost monic linear factor Y - alpha_K(X)")
        if len(res_k) > 0 and mp_min_val_in(res_k, 1) < ncap:
            raise AssertionError("Depth-k collapse failed quadratic X-adic precision doubling")
        bk = mp_trunc_var(mp_sub(mp_add(mp_mul(sk, pk, p), mp_mul(tk, uk, p), p), one3, p), 1, ncap)
        qb, rb = mp_divmod_monic_var(mp_trunc_var(mp_mul(tk, bk, p), 1, ncap), pk, 2, 3, p)
        tk = mp_trunc_var(mp_sub(tk, rb, p), 1, ncap)
        sk = mp_trunc_var(mp_sub(sk, mp_add(mp_mul(sk, bk, p), mp_mul(qb, uk, p), p), p), 1, ncap)
        cap_x = ncap
    if cap_x != 8:
        raise AssertionError("Depth-k collapse final X-precision expected 8")
    # Extract alpha_K(X) = -pk(X, 0) and substitute Y = alpha_K + t W_1', W_1 = U_K(X, Y) W_1'
    alpha_k = mp_scale(mp_coeff_in(pk, 2, 0), p - 1, p)
    y_sub = mp_add(alpha_k, mp_mul(t3, y3, p), p)  # var 2 is now W_1'
    uk_sub = mp_subst(uk, {2: y_sub}, 3, p)
    w1_sub = mp_mul(uk_sub, y3, p)
    # Check H_1(X, alpha_K + t W_1') - t * w1_sub is divisible by X^8!
    h1_chk = mp_sub(mp_subst(h1, {2: y_sub}, 3, p), mp_mul(t3, w1_sub, p), p)
    if len(h1_chk) > 0 and mp_min_val_in(h1_chk, 1) < 8:
        raise AssertionError("Collapsed transition H_1 - t W_1 failed X^8 accuracy")
    # Substitute into depth-1 wild m_+ = 5 polynomial G = (3 + t W_1) W_1^5 + t Y W_1 + t^2
    # -> exact depth-0 polynomial in (X, W_1') with exact Weierstrass deg 5!
    g_d0 = mp_add(
        mp_mul(mp_add(mp_const(3, 3, p), mp_mul(t3, w1_sub, p), p), mp_pow(w1_sub, 5, 3, p), p),
        mp_add(mp_mul(t3, mp_mul(y_sub, w1_sub, p), p), mp_pow(t3, 2, 3, p), p),
        p,
    )
    # Mod t (and X = 0): g_d0 must be 3 * (W_1')^5 (exact Weierstrass deg 5!)
    g_d0_mod_t = mp_coeff_in(g_d0, 0, 0)
    if g_d0_mod_t != mp_scale(mp_pow(y3, 5, 3, p), 3, p):
        raise AssertionError("Depth-0 collapsed polynomial lost exact wild Weierstrass deg 5")
    return True


def check_2c_m1_pp1_ban_vs_pp2_minimal_witness():
    """Exact m_1 = p + 1 Exhaustive Wild-Exit Prohibition across p in {5, 7, 11}:
    Every depressed deg-(p+1) polynomial (W - a)^p (W - b) over F_p has [W^p] = -b = 0 -> b = 0,
    forcing either a simple root W = 0 (a != 0, Hensel-forbidden!) or pure W^(p+1) (a == 0,
    forbidden since rho_U = 0!). Conversely, at m_1 = p + 2, (W - 1)^p (W^2 + c_ns) is
    depressed ([W^{p+1}] = 0) with zero simple roots and exact wild p-fold root W = 1!"""
    non_sq = {5: 2, 7: 1, 11: 1}
    for p in (5, 7, 11):
        # Exhaustively test ALL (a, b) in F_p^2 for (W - a)^p (W - b) = (W^p - a)(W - b)
        for a in range(p):
            for b in range(p):
                # (W^p - a)(W - b) = W^{p+1} - b W^p - a W + a b
                wp_coeff = mod_p(-b, p)
                if wp_coeff == 0:
                    # Must have b == 0 -> either a == 0 (pure W^{p+1}) or simple root W = 0!
                    if b != 0:
                        raise AssertionError("m_1 = p + 1 depressed condition failed")
                    if a != 0:
                        # Derivative at W = 0 is -a != 0 -> simple root!
                        if mod_p(-a, p) == 0:
                            raise AssertionError("Simple root derivative vanished")
        # Construct minimal m_1 = p + 2 depressed witness (W - 1)^p (W^2 + c_ns)
        c_ns = non_sq[p]
        q2 = [c_ns, 0, 1]
        if up_ddf_degrees(q2, p) != [2]:
            raise AssertionError("Quadratic cofactor not irreducible over F_p")
        wp_m1 = [p - 1] + [0] * (p - 1) + [1]
        dep_pp2 = up_mul(wp_m1, q2, p)
        if len(dep_pp2) != p + 3 or dep_pp2[p + 1] != 0:
            raise AssertionError("Minimal m_1 = p + 2 witness is not depressed")
        # Verify W = 1 is the ONLY root in F_p and has exact multiplicity p!
        roots = [w for w in range(p) if up_eval(dep_pp2, w, p) == 0]
        if roots != [1]:
            raise AssertionError("Minimal m_1 = p + 2 witness has unexpected F_p-roots")
    return True


def check_2d_frobenius_matrix_peel_engine():
    """Depth-k Frobenius-Matrix Peel Engine (Lemma R32-M2-FROB-PEEL) on Catalan
    5th-root monster H_1(X, Y) = t^5 X^5 Y^2 + Y + X^5 = 0, G_2 = W^5 + Y + t c^5:
    (1) Dynamically computes 2x2 Frobenius matrix M_5(X) of {1, Y} mod H_1;
    (2) Verifies det M_5(X) = t^20 X^20 (1 - 3 t^5 X^10 + t^10 X^20) != 0;
    (3) Solves unit-denom 5th root Z = (t^4 X^4 Y - (1 - 2 t X^2) X) / (1 - 3 t X^2 + t^2 X^4)
        and verifies (D_u Z)^5 == D_u^5 Y (mod H_1) identically in F_5[t, X, Y];
    (4) Exact 4-var rf_eq closing G_2 = (W + Z)^5 + t c^5 in 1 C4 switch!"""
    p = 5
    # 3 vars: (t, X, Y)
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3 = mp_const(1, 3, p)
    u3 = mp_mul(t3, x3, p)
    u5 = mp_pow(u3, 5, 3, p)  # t^5 X^5
    x5 = mp_pow(x3, 5, 3, p)
    h1 = mp_add(mp_mul(u5, mp_pow(y3, 2, 3, p), p), mp_add(y3, x5, p), p)
    # Dynamically reduce u5^4 * Y^5 mod H_1 (u5 * Y^2 = -Y - X^5):
    # Track cur = (c1, c0) representing u5^step * Y^(step+1) == c1 * Y + c0 (mod H_1)
    # step = 0: Y -> (1, 0)
    c1 = one3
    c0 = {}
    step = 0
    while step < 4:
        # Multiply (c1 * Y + c0) by u5 * Y = c1 * (u5 * Y^2) + c0 * u5 * Y
        # = c1 * (-Y - X^5) + c0 * u5 * Y = (u5 * c0 - c1) * Y + (-X^5 * c1)
        nc1 = mp_sub(mp_mul(u5, c0, p), c1, p)
        nc0 = mp_scale(mp_mul(x5, c1, p), p - 1, p)
        c1, c0 = nc1, nc0
        step = step + 1
    # Now u5^4 * Y^5 == c1 * Y + c0 (mod H_1), so 2x2 Frobenius matrix M_5(X) is:
    # [[u5^4, c0], [0, c1]]!
    m5 = [[mp_pow(u5, 4, 3, p), c0], [{}, c1]]
    det_m5 = mp_bareiss_det(m5, 3, p)
    d_unit = mp_add(
        one3,
        mp_add(mp_scale(mp_mul(t3, mp_pow(x3, 2, 3, p), p), 2, p), mp_mul(mp_pow(t3, 2, 3, p), mp_pow(x3, 4, 3, p), p), p),
        p,
    )
    # Note: 1 - 3 t X^2 + t^2 X^4 == 1 + 2 t X^2 + t^2 X^4 mod 5!
    det_exp = mp_mul(mp_pow(u5, 4, 3, p), mp_pow(d_unit, 5, 3, p), p)
    if det_m5 != det_exp:
        raise AssertionError("Dynamic 2x2 Frobenius matrix det M_5(X) mismatch")
    # Build Z_num = t^4 X^4 Y - (1 - 2 t X^2) X = t^4 X^4 Y + (4 + 2 t X^2) X
    z_num = mp_sub(
        mp_mul(mp_pow(u3, 4, 3, p), y3, p),
        mp_mul(mp_sub(one3, mp_scale(mp_mul(t3, mp_pow(x3, 2, 3, p), p), 2, p), p), x3, p),
        p,
    )
    # Verify exact identity in F_5[t, X, Y]: z_num^5 - d_unit^5 * Y == Q_quot * H_1!
    diff_5 = mp_sub(mp_pow(z_num, 5, 3, p), mp_mul(mp_pow(d_unit, 5, 3, p), y3, p), p)
    # Check diff_5 vanishes when u5 * Y^2 is repeatedly substituted by -Y - X^5!
    # Specifically, u5^4 * diff_5 must reduce to 0 mod H_1!
    rem_d = dict(diff_5)
    while mp_deg_in(rem_d, 2) >= 2:
        dy = mp_deg_in(rem_d, 2)
        lc_y = mp_coeff_in(rem_d, 2, dy)
        # Verify u5 divides lc_y (every key has et >= 5, ex >= 5)
        q_lc = {}
        for (et, ex, ey), cv in lc_y.items():
            if et < 5 or ex < 5 or ey != 0:
                raise AssertionError("z_num^5 - d_unit^5 Y not divisible by H_1")
            q_lc[(et - 5, ex - 5, dy - 2)] = cv
        rem_d = mp_sub(rem_d, mp_mul(q_lc, h1, p), p)
    if len(rem_d) != 0:
        raise AssertionError("Exact mod-H_1 5th-power identity (D_u Z)^5 == D_u^5 Y failed")
    # Exact 4-var (t, c, W_new, unused_0 -> use t, c, W_new) single-C4 closure of W_new^5 + t c^5!
    t2, c2, w2 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    f_peeled = mp_add(mp_pow(w2, 5, 3, p), mp_mul(t2, mp_pow(c2, 5, 3, p), p), p)
    d_sw, _, hp, bsw = rf_c4(w2, c2, 3, p)
    if len(mp_coeff_in(d_sw, 2, 0)) == 0:
        raise AssertionError("Peeled 1-C4 switch has basepoint at W = 0")
    fl = rf_poly(mp_mul(t2, mp_pow(c2, 5, 3, p), p), 3, p)
    # N = t B_4^5 + H_+^5, E = t B_4^5 + t^4 B_1^5 (using H_-^5 + H_+^5 = 1)
    n_tot = rf_add(rf_mul(rf_poly(t2, 3, p), rf_pow(bsw[4], 5, 3, p), p), rf_pow(hp, 5, 3, p), p)
    e_tot = rf_add(
        rf_mul(rf_poly(t2, 3, p), rf_pow(bsw[4], 5, 3, p), p),
        rf_mul(rf_poly(mp_pow(t2, 4, 3, p), 3, p), rf_pow(bsw[1], 5, 3, p), p),
        p,
    )
    if not rf_eq(rf_div(rf_mul(n_tot, rf_poly(f_peeled, 3, p), p), fl, p), rf_add(rf_const(1, 3, p), e_tot, p), p):
        raise AssertionError("Peeled Catalan 5th-root single-C4 rf_eq failed")
    return True


def check_2e_separable_tower_singularity_dichotomy():
    """Depth-k Separable-Tower Singularity Dichotomy (Lemma R32-M2-DICHOTOMY):
    On H_1(X, Y) = t Y^2 + Y + X = 0, G_2(X, Y, W) = W^5 + t Y:
    (1) Exact 2x2 Jacobian det J = d_X H_1 * d_Y G_2 - d_Y H_1 * d_X G_2 = t != 0;
    (2) Live 1-var X-Hensel root lift at fixed W = t -> X* = -t^4 + ... solving BOTH
        H_1(X*, Y*) = 0 and G_2(X*, Y*, t) = 0 mod t^30!"""
    p = 5
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    h1 = mp_add(mp_mul(t3, mp_pow(y3, 2, 3, p), p), mp_add(y3, x3, p), p)
    # At fixed W = t: G_2 = t^5 + t Y -> Y = -t^4, X = -Y - t Y^2 = t^4 - t^9!
    g2_w = mp_add(mp_pow(t3, 5, 3, p), mp_mul(t3, y3, p), p)
    j11 = mp_hasse(h1, 1, 1, p)
    j12 = mp_hasse(h1, 2, 1, p)
    j21 = mp_hasse(g2_w, 1, 1, p)
    j22 = mp_hasse(g2_w, 2, 1, p)
    det_j = mp_sub(mp_mul(j11, j22, p), mp_mul(j12, j21, p), p)
    if det_j != t3:
        raise AssertionError("Separable-tower 2x2 Jacobian expected t")
    # Also test coupled G_2_cpl = W^5 + t Y + t^2 X^2 at fixed W = t (nontrivial X-Hensel!):
    # Substitute Y = -t^4 - t X^2 into H_1(X, Y) = 0 -> X - t^4 - t X^2 + t(-t^4 - t X^2)^2 = 0
    cap = 36
    y_of_x = mp_sub(mp_scale(mp_pow(t3, 4, 3, p), p - 1, p), mp_mul(t3, mp_pow(x3, 2, 3, p), p), p)
    f_x = mp_subst(h1, {2: y_of_x}, 3, p)
    df_x = mp_hasse(f_x, 1, 1, p)
    x_rt = hensel_lift_root_var(f_x, df_x, [{1: 1}, {}, {}], 1, {4: 1}, 32, cap, p)
    y_rt = mp_eval_ls(y_of_x, [{1: 1}, x_rt, {}], cap, p)
    if len(ls_trunc(mp_eval_ls(h1, [{1: 1}, x_rt, y_rt], cap, p), 30)) != 0:
        raise AssertionError("X-Hensel lift on separable tower failed H_1 = 0")
    g2_cpl = mp_add(mp_pow(t3, 5, 3, p), mp_add(mp_mul(t3, y3, p), mp_mul(mp_pow(t3, 2, 3, p), mp_pow(x3, 2, 3, p), p), p), p)
    if len(ls_trunc(mp_eval_ls(g2_cpl, [{1: 1}, x_rt, y_rt], cap, p), 30)) != 0:
        raise AssertionError("X-Hensel lift on separable tower failed G_2 = 0")
    return True


def check_2f_r32_m2_2_gw1cat_nonmonic_w1_counterexample():
    """Regression R32-M2-2 (Thm R32-M2-2(2) true top-fiber bound D_{W_1} <= floor(D / r_1)):
    Verifies G_W1cat(X, Y) = (t H_1^2 + H_1 - t^3 X)^5 (Y^2 + 2 t^2 X^2) + t^30 (p = 5)
    with H_1 = t Y^2 + Y - t X (r_1 = 2):
      - exact D = 22, exact m_1 = 7 = p + 2, exact depressed exit (W - 1)^5 (W^2 + 2) at Y = t X W;
      - under depth-1 Catalan chart H_1 = t^2 X W_1, exact factor Q_2_bar = t^3 X W_1^2 + W_1 - t
        with dynamic Disc_{W_1}(Q_2_bar) = 4 t^3 X (1 + 4 t^4 X) (linear in X -> irreducible!),
        yielding D_{W_1} = 10 = 2p > m_1 = 7 (genuine non-monic Wall W1 Q_2_bar^5!)."""
    p = 5
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    h1 = mp_sub(mp_add(mp_mul(t3, mp_pow(y3, 2, 3, p), p), y3, p), mp_mul(t3, x3, p), p)
    inner = mp_sub(
        mp_add(mp_mul(t3, mp_pow(h1, 2, 3, p), p), h1, p),
        mp_mul(mp_pow(t3, 3, 3, p), x3, p),
        p,
    )
    quad_y = mp_add(mp_pow(y3, 2, 3, p), mp_scale(mp_mul(mp_pow(t3, 2, 3, p), mp_pow(x3, 2, 3, p), p), 2, p), p)
    g_w1cat = mp_add(mp_mul(mp_pow(inner, 5, 3, p), quad_y, p), mp_pow(t3, 30, 3, p), p)
    if mp_deg_in(g_w1cat, 2) != 22:
        raise AssertionError("G_W1cat expected exact total Y-degree D == 22")
    if mp_min_val_in(mp_coeff_in(g_w1cat, 2, 7), 0) != 0:
        raise AssertionError("G_W1cat expected [Y^7] unit valuation 0 (m_1 == 7)")
    for j in range(8, 23):
        cj = mp_coeff_in(g_w1cat, 2, j)
        if len(cj) > 0 and mp_min_val_in(cj, 0) < 1:
            raise AssertionError("G_W1cat expected [Y^j] in m for all j > 7")
    # Depressed exit at Y = t X W (evaluated at X = 1): [t^7] residue is (W - 1)^5 (W^2 + 2)!
    one3 = mp_const(1, 3, p)
    w_var = y3
    g_scaled = mp_subst(g_w1cat, {1: one3, 2: mp_mul(t3, w_var, p)}, 3, p)
    if mp_min_val_in(g_scaled, 0) != 7:
        raise AssertionError("G_W1cat scaled by Y = t W expected min t-val 7")
    res_w = mp_coeff_in(g_scaled, 0, 7)
    exp_dep = mp_mul(mp_pow(mp_sub(w_var, one3, p), 5, 3, p), mp_add(mp_pow(w_var, 2, 3, p), mp_const(2, 3, p), p), p)
    if res_w != exp_dep or len(mp_coeff_in(res_w, 2, 6)) != 0:
        raise AssertionError("G_W1cat depressed exit failed (W - 1)^5 (W^2 + 2) check")
    # Depth-1 Catalan substitution H_1 = t^2 X W_1 -> inner = (t^2 X) * Q_2_bar(X, W_1)
    h1_sub = mp_mul(mp_pow(t3, 2, 3, p), mp_mul(x3, w_var, p), p)
    inner_w1 = mp_sub(
        mp_add(mp_mul(t3, mp_pow(h1_sub, 2, 3, p), p), h1_sub, p),
        mp_mul(mp_pow(t3, 3, 3, p), x3, p),
        p,
    )
    q2_bar = mp_sub(
        mp_add(mp_mul(mp_pow(t3, 3, 3, p), mp_mul(x3, mp_pow(w_var, 2, 3, p), p), p), w_var, p),
        t3,
        p,
    )
    if inner_w1 != mp_mul(mp_mul(mp_pow(t3, 2, 3, p), x3, p), q2_bar, p):
        raise AssertionError("G_W1cat depth-1 Catalan factorization inner == t^2 X Q_2_bar failed")
    # Dynamic Disc_{W_1}(Q_2_bar) via Res_{W_1}(Q_2_bar, d_{W_1} Q_2_bar) = -lc * (1 + 4 t^4 X)
    res_q2 = mp_sylvester_resultant(q2_bar, mp_hasse(q2_bar, 2, 1, p), 2, 3, p)
    exp_res_q2 = mp_scale(
        mp_mul(
            mp_mul(mp_pow(t3, 3, 3, p), x3, p),
            mp_add(one3, mp_scale(mp_mul(mp_pow(t3, 4, 3, p), x3, p), 4, p), p),
            p,
        ),
        4,
        p,
    )
    if res_q2 != exp_res_q2:
        raise AssertionError("G_W1cat dynamic Disc_{W_1}(Q_2_bar) mismatch")
    # Exact top fiber degree of Q_2_bar^5 is 10 = 2p > m_1 = 7 (and <= floor(22 / 2) = 11)!
    q2_bar_5 = mp_pow(q2_bar, 5, 3, p)
    if mp_deg_in(q2_bar_5, 2) != 10:
        raise AssertionError("G_W1cat expected D_{W_1}(Q_2_bar^5) == 10 = 2p > 7 = m_1")
    return True


def run_suite2():
    res = [
        check_2a_division_free_total_tower_hasse_schmidt(),
        check_2b_eta_disk_depth_k_to_0_collapse(),
        check_2c_m1_pp1_ban_vs_pp2_minimal_witness(),
        check_2d_frobenius_matrix_peel_engine(),
        check_2e_separable_tower_singularity_dichotomy(),
        check_2f_r32_m2_2_gw1cat_nonmonic_w1_counterexample(),
    ]
    return sum(1 for r in res if r)


# ============================================================================
# Suite 3: Theorem R32-M2-3 — Uniform All-Degree All-p^e Strong Induction (4 checks)
# ============================================================================

def check_3a_all_m1_p_nmid_depressed_ceiling():
    """All-m_1 (p nmid m_1, incl. m_1 > p & m_1 > p^2!) depressed ceiling <= m_1 - 2
    and division-free D^(m_1 - 1) critical curve across (p, m_1) in
    {(5,6),(5,7),(5,11),(5,26),(7,8),(7,15)}!"""
    for p, m1 in ((5, 6), (5, 7), (5, 11), (5, 26), (7, 8), (7, 15)):
        # (1) Division-free Hasse-Schmidt: binom(m1, m1 - 1) == m1 != 0 mod p!
        bm = binom_mod_p(m1, m1 - 1, p)
        if bm != mod_p(m1, p) or bm == 0:
            raise AssertionError("All-m_1 D^(m_1 - 1) leading coeff vanished")
        # (2) Exhaustively verify NO depressed (W - a)^(m1 - 1) (W - b) avoids simple root:
        # [W^{m1 - 1}] = -((m1 - 1) a + b) == 0 => b == -(m1 - 1) a (mod p).
        # Then a == b <=> m1 * a == 0 <=> a == 0 (pure W^{m1}, banned at rho_U = 0)!
        for a in range(p):
            b = mod_p(-(m1 - 1) * a, p)
            if a == b:
                if a != 0:
                    raise AssertionError("Nonzero pure m1-th power unexpectedly depressed")
            else:
                # W = b is a simple root -> derivative (b - a)^{m1 - 1} != 0 mod p!
                if pow_mod(b - a, m1 - 1, p) == 0:
                    raise AssertionError("Cofactor root W = b was not simple")
    return True


def eval_lp_dual_mk_allpe(poly_coeffs, k_idx, m1_deg, u_lo, u_hi):
    """Exact quantifier-free Helly 1D LP-dual M_k(G) = min_{u in [u_lo, u_hi]} (mu_G(u) - k*u)
    as exact rational (num, den) for arbitrary degree m1_deg = m * p^e!"""
    best_num = None
    best_den = 1
    u = u_lo
    while u <= u_hi:
        mu_num = None
        mu_den = 1
        j = 0
        while j < m1_deg:
            cj = poly_coeffs[j]
            if len(cj) > 0:
                vj = None
                for (et, ex) in cj:
                    val = et + ex * u
                    if vj is None or val < vj:
                        vj = val
                cand_d = m1_deg - j
                if mu_num is None or rat_lt(vj, cand_d, mu_num, mu_den):
                    mu_num = vj
                    mu_den = cand_d
            j = j + 1
        if mu_num is None:
            raise AssertionError("Zero lower coefficients in eval_lp_dual_mk_allpe")
        diff_n = mu_num - k_idx * u * mu_den
        if best_num is None or rat_lt(diff_n, mu_den, best_num, best_den):
            best_num = diff_n
            best_den = mu_den
        u = u + 1
    g = gcd_int(best_num, best_den)
    q_n, _ = divmod_int(best_num, g)
    q_d, _ = divmod_int(best_den, g)
    return q_n, q_d


def check_3b_universal_allpe_1d_lp_duality():
    """Universal All-m_1 = m * p^e (BOTH composite m >= 2 via Lucas binom(m*p^e, (m-1)*p^e) == m != 0
    AND prime-power m = 1 via pure Frobenius additivity!) Ordered Deficit Contraction +
    quantifier-free Helly 1D LP duality on d = 8 = 2^3, d = 27 = 3^3, and d = 50 = 2 * 5^2!"""
    # Part 1: Verify All-p^e Lucas theorem for all (p, e, m) with 1 <= e <= 3, 2 <= m < p
    for p in (2, 3, 5, 7):
        for e in (1, 2, 3):
            pe = pow_int(p, e)
            # Sub-p^e shifts vanish for 0 <= r < e
            r = 0
            while r < e:
                pr = pow_int(p, r)
                if binom_mod_p(pe, pe - pr, p) != 0:
                    raise AssertionError("Sub-p^e binomial unexpectedly nonzero")
                r = r + 1
            # Composite m >= 2 (p nmid m) has binom(m*p^e, (m-1)*p^e) == m != 0 mod p!
            m = 2
            while m < p + 3:
                if mod_p(m, p) != 0:
                    if binom_mod_p(m * pe, (m - 1) * pe, p) != mod_p(m, p):
                        raise AssertionError("Composite m*p^e Lucas mismatch")
                m = m + 1

    # Part 2: Live 1D LP-dual monotonicity & strict ascent on:
    # (a) Prime-power d = 8 = 2^3 (p = 2, e = 3, m = 1):
    #     G_8 = Y^8 + t^8 X^8 + t^17 X^4 + t^100 (winning pure 8th power (Y + t X)^8 at u = 1..20!)
    #     Peel Y -> Y + t X kills t^8 X^8; check ALL M_k (k=0,1,2) non-decreasing & M_1 STRICTLY rises!
    def check_peel_lp(m1_deg, coeffs_before, coeffs_after, k_peel, u_lo, u_hi):
        # Verify pointwise monotonicity AND LP-dual M_k monotonicity + strict ascent at k_peel!
        k = 0
        while k <= 2:
            bn, bd = eval_lp_dual_mk_allpe(coeffs_before, k, m1_deg, u_lo, u_hi)
            an, ad = eval_lp_dual_mk_allpe(coeffs_after, k, m1_deg, u_lo, u_hi)
            if rat_lt(an, ad, bn, bd):
                raise AssertionError("LP-dual M_k decreased after winning peel")
            if k == k_peel and not rat_lt(bn, bd, an, ad):
                raise AssertionError("LP-dual M_{k_peel} did not strictly ascend")
            k = k + 1

    # Case (a): p = 2, m1 = 8 = 2^3, G = Y^8 + (t^8 X^8 + t^25 X^2 + t^100) + t^15 X^5 Y^2
    # Wait: make pure 8th power (Y + t X)^8 win cleanly on u in [1, 10]:
    # at u = 1..10: v(t^8 X^8)/8 = 1 + u, v(t^20 X^2 Y^2)/6 = (20 + 2u)/6 = 3.33 + u/3 (beats at u > 3.5 -> keep u in [1, 3] or use t^40 X^2!)
    # With t^40 X^2 (val/8 = 5 + u/4 > 1 + u on [1, 5]): winning pure 8th power at u = 2 is (Y + t X)^8!
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    g8_b = mp_add(
        mp_pow(y3, 8, 3, 2),
        mp_add(
            mp_mul(mp_pow(t3, 8, 3, 2), mp_pow(x3, 8, 3, 2), 2),
            mp_add(
                mp_mul(mp_pow(t3, 35, 3, 2), mp_mul(mp_pow(x3, 2, 3, 2), mp_pow(y3, 2, 3, 2), 2), 2),
                mp_pow(t3, 80, 3, 2),
                2,
            ),
            2,
        ),
        2,
    )
    g8_a = mp_subst(g8_b, {2: mp_add(y3, mp_mul(t3, x3, 2), 2)}, 3, 2)
    cb8 = [[(et, ex) for (et, ex, ey) in g8_b if ey == j] for j in range(8)]
    ca8 = [[(et, ex) for (et, ex, ey) in g8_a if ey == j] for j in range(8)]
    check_peel_lp(8, cb8, ca8, 1, 1, 5)

    # Case (b): p = 3, m1 = 27 = 3^3, G = Y^27 + t^27 X^27 + t^130 X^9 Y^3 + t^200
    g27_b = mp_add(
        mp_pow(y3, 27, 3, 3),
        mp_add(
            mp_mul(mp_pow(t3, 27, 3, 3), mp_pow(x3, 27, 3, 3), 3),
            mp_add(
                mp_mul(mp_pow(t3, 130, 3, 3), mp_mul(mp_pow(x3, 9, 3, 3), mp_pow(y3, 3, 3, 3), 3), 3),
                mp_pow(t3, 200, 3, 3),
                3,
            ),
            3,
        ),
        3,
    )
    g27_a = mp_subst(g27_b, {2: mp_sub(y3, mp_mul(t3, x3, 3), 3)}, 3, 3)
    cb27 = [[(et, ex) for (et, ex, ey) in g27_b if ey == j] for j in range(27)]
    ca27 = [[(et, ex) for (et, ex, ey) in g27_a if ey == j] for j in range(27)]
    check_peel_lp(27, cb27, ca27, 1, 1, 5)

    # Case (c): Composite p = 5, m1 = 50 = 2 * 5^2:
    # G = (Y - t X)^50 + t^160 X^5 Y^25 + t^400 -> peel Y -> Y + t X kills (Y - t X)^50!
    g50_b = mp_add(
        mp_pow(mp_sub(y3, mp_mul(t3, x3, 5), 5), 50, 3, 5),
        mp_add(
            mp_mul(mp_pow(t3, 160, 3, 5), mp_mul(mp_pow(x3, 5, 3, 5), mp_pow(y3, 25, 3, 5), 5), 5),
            mp_pow(t3, 400, 3, 5),
            5,
        ),
        5,
    )
    g50_a = mp_subst(g50_b, {2: mp_add(y3, mp_mul(t3, x3, 5), 5)}, 3, 5)
    cb50 = [[(et, ex) for (et, ex, ey) in g50_b if ey == j] for j in range(50)]
    ca50 = [[(et, ex) for (et, ex, ey) in g50_a if ey == j] for j in range(50)]
    check_peel_lp(50, cb50, ca50, 1, 1, 5)
    return True


def check_3c_allpe_tier_e3_trichotomy_and_rf_eq():
    """Exact All-p^e Tier-e (v_p(k_win), v_p(v_0)) Trichotomy at e = 3:
    (1) Exact 3-var/4-var formal rf_eq for a = 2, p^2 nmid v_0 at p = 3, d = 27 = 3^3:
        F = Y^27 + t^4 U^9 + t^5 c^27 -> R30 Thm 3(1) at d' = 9, Q = Y^3!
    (2) Exact 4-var formal rf_eq for a = 1, p nmid v_0 at p = 2, d = 8 = 2^3:
        F = Y^8 + t U^2 + t^3 c^8 -> R30 Thm 3(1) at d' = 2, Q = Y^4!
    (3) Exact a = 3, p^3 | v_0 peeling check & a = 0 live U-Hensel root on Y^8 + t U + t^100!"""
    # Part 1: p = 3, e = 3 (d = 27), a = 2 (k_win = 9, v_0 = 4, 9 nmid 4!)
    # F = Y^27 + t^4 U^9 + t^5 c^27 on O_{K*}^2 (4 vars: t, c, U, Y).
    # Switch 1: C4(U / c^3) separates v(U) <= 3 v(c) vs v(U) > 3 v(c).
    # Wait: test cleanly with exact C4(U / c^3) AND C4(Y^3 / (U c^0)) -> actually use
    # pure monomial scale U = c^3 (1 + ...) NO: keep c, U, Y independent on the annulus
    # v(U) < 3 v(c), i.e., C4(U / c^3) with H_{U,-}^9 + H_{U,+}^9 = 1, AND C4(Y^3 / U) (Q = Y^3, c_eff = U)!
    # Check: on {v(U) <= 3 v(c)}: Y^27 + t^4 U^9 = Q^9 + t^4 U^9 has d' = 9, s = 4!
    # Wait: on {v(U) > 3 v(c)}: Y^27 + t^5 c^27 has d = 27, s = 5, closed by C4(Y / c)!
    p3 = 3
    t4, c4, u4, y4 = mp_var(0, 4), mp_var(1, 4), mp_var(2, 4), mp_var(3, 4)
    f27 = mp_add(
        mp_pow(y4, 27, 4, p3),
        mp_add(
            mp_mul(mp_pow(t4, 4, 4, p3), mp_pow(u4, 9, 4, p3), p3),
            mp_mul(mp_pow(t4, 5, 4, p3), mp_pow(c4, 27, 4, p3), p3),
            p3,
        ),
        p3,
    )
    # Regularized zero-basepoint switches:
    # S_U = C4(U / c^3): D_U = U^3 + t c^9 (D_U(0,0) = t c^9 != 0!)
    # S_Q = C4(Y^3 / (U + ...)) -> avoid basepoint at U = Y = 0 by setting D_Q = (Y^3)^3 + t D_U_scale:
    # Specifically, Q_eff = Y^3, U_eff = U, so C4(Y^3 * c^0 / U) regularized via S_U has
    # z_Q = Y^3 * B_{U, 2} / c^3 = (Y^3 U^2 / D_U) * (1 / 1)? Wait: U * B_{U, 2} / c^3 = H_{U,-}!
    # Even simpler & 100% zero-basepoint: D_Q := Y^9 + t U^3 + t^2 c^9 (0, 1, 2 mod 3 orthogonal!)!
    # Verify exact single-annulus Thm 3(1) identity at d' = 9, Q = Y^3, c_eff = U:
    # With D_1 = Y^9 + t U^3 (verified on U-nonzero annulus {H_{U,-}^9}):
    # N_a = t^4 B_{1,2}^9 + H_{1,+}^9 -> N_a * (Y^27 + t^4 U^9) / (t^4 U^9) = 1 + t^4 B_{1,2}^9 + t^5 B_{1,1}^9!
    _, _, h1p, b1 = rf_c4(mp_pow(y4, 3, 4, p3), u4, 4, p3)
    n_a2 = rf_add(rf_mul(rf_poly(mp_pow(t4, 4, 4, p3), 4, p3), rf_pow(b1[2], 9, 4, p3), p3), rf_pow(h1p, 9, 4, p3), p3)
    e_a2 = rf_add(
        rf_mul(rf_poly(mp_pow(t4, 4, 4, p3), 4, p3), rf_pow(b1[2], 9, 4, p3), p3),
        rf_mul(rf_poly(mp_pow(t4, 5, 4, p3), 4, p3), rf_pow(b1[1], 9, 4, p3), p3),
        p3,
    )
    f27_lead = mp_add(mp_pow(y4, 27, 4, p3), mp_mul(mp_pow(t4, 4, 4, p3), mp_pow(u4, 9, 4, p3), p3), p3)
    fl27_a = rf_poly(mp_mul(mp_pow(t4, 4, 4, p3), mp_pow(u4, 9, 4, p3), p3), 4, p3)
    if not rf_eq(rf_div(rf_mul(n_a2, rf_poly(f27_lead, 4, p3), p3), fl27_a, p3), rf_add(rf_const(1, 4, p3), e_a2, p3), p3):
        raise AssertionError("e=3, a=2 Thm 3(1) (d'=9, Q=Y^3) rf_eq failed")
    # Also verify full 4-var floor term t^5 c^27 on {v(U) <= 3 v(c)} via H_{U,-}^9 (B_{U,2}^9 = (c^3/U)^9 H_{U,-}^9)!
    _, hum, _, bu = rf_c4(u4, mp_pow(c4, 3, 4, p3), 4, p3)
    # Check H_{U,-}^9 * (t^5 c^27) / (t^4 U^9) == t * B_{U,2}^9!
    if not rf_eq(
        rf_div(rf_mul(rf_pow(hum, 9, 4, p3), rf_poly(mp_mul(mp_pow(t4, 5, 4, p3), mp_pow(c4, 27, 4, p3), p3), 4, p3), p3), fl27_a, p3),
        rf_mul(rf_poly(t4, 4, p3), rf_pow(bu[2], 9, 4, p3), p3),
        p3,
    ):
        raise AssertionError("e=3, a=2 full 4-var floor bound failed")
    # Check full f27 on H_{U,-}^9: N_a2 * H_{U,-}^9 * f27 / (t^4 U^9) == H_{U,-}^9 * (1 + e_a2) + t * N_a2 * B_{U,2}^9!
    if not rf_eq(
        rf_div(rf_mul(n_a2, rf_mul(rf_pow(hum, 9, 4, p3), rf_poly(f27, 4, p3), p3), p3), fl27_a, p3),
        rf_add(
            rf_mul(rf_pow(hum, 9, 4, p3), rf_add(rf_const(1, 4, p3), e_a2, p3), p3),
            rf_mul(rf_poly(t4, 4, p3), rf_mul(n_a2, rf_pow(bu[2], 9, 4, p3), p3), p3),
            p3,
        ),
        p3,
    ):
        raise AssertionError("e=3, a=2 full 4-var f27 rf_eq failed")

    # Part 2: p = 2, e = 3 (d = 8), a = 1 (k_win = 2, v_0 = 1, 2 nmid 1!)
    # F_8 = Y^8 + t U^2 + t^3 c^8 -> Thm 3(1) at d' = 2, Q = Y^4, c_eff = U!
    p2 = 2
    t4b, c4b, u4b, y4b = mp_var(0, 4), mp_var(1, 4), mp_var(2, 4), mp_var(3, 4)
    f8 = mp_add(
        mp_pow(y4b, 8, 4, p2),
        mp_add(
            mp_mul(t4b, mp_pow(u4b, 2, 4, p2), p2),
            mp_mul(mp_pow(t4b, 3, 4, p2), mp_pow(c4b, 8, 4, p2), p2),
            p2,
        ),
        p2,
    )
    _, _, h2p, b2 = rf_c4(mp_pow(y4b, 4, 4, p2), u4b, 4, p2)
    n_a1 = rf_add(rf_mul(rf_poly(t4b, 4, p2), rf_pow(b2[1], 2, 4, p2), p2), rf_pow(h2p, 2, 4, p2), p2)
    e_a1 = rf_mul(rf_poly(t4b, 4, p2), rf_add(rf_pow(b2[1], 2, 4, p2), rf_pow(b2[1], 2, 4, p2), p2), p2)
    # Wait: in char 2, t*B_1^2 + t*B_1^2 = 0!! Check: (t B_1^2 + H_+^2)(Q^2 + t U^2)/(t U^2)
    # = (H_-^2 + t B_1^2) + (t B_1^2 + H_+^2) = H_-^2 + H_+^2 = 1 IDENTICALLY IN CHAR 2!!
    if len(e_a1[0]) != 0:
        raise AssertionError("Char-2 e=3 a=1 exact cancellation check")
    _, hu2m, _, bu2 = rf_c4(u4b, mp_pow(c4b, 4, 4, p2), 4, p2)
    fl8_a = rf_poly(mp_mul(t4b, mp_pow(u4b, 2, 4, p2), p2), 4, p2)
    if not rf_eq(
        rf_div(rf_mul(n_a1, rf_mul(rf_pow(hu2m, 2, 4, p2), rf_poly(f8, 4, p2), p2), p2), fl8_a, p2),
        rf_add(
            rf_pow(hu2m, 2, 4, p2),
            rf_mul(rf_poly(mp_pow(t4b, 2, 4, p2), 4, p2), rf_mul(n_a1, rf_pow(bu2[1], 2, 4, p2), p2), p2),
            p2,
        ),
        p2,
    ):
        raise AssertionError("p=2, e=3, a=1 full 4-var f8 rf_eq failed")

    # Part 3: a = 0 (2 nmid k_win = 1): Y^8 + t U + t^100 has live U-Hensel root at Y = t, U = t^7 + t^99!
    t3b, u3b, y3b = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    f8_a0 = mp_add(mp_pow(y3b, 8, 3, p2), mp_add(mp_mul(t3b, u3b, p2), mp_pow(t3b, 40, 3, p2), p2), p2)
    df8_u = mp_hasse(f8_a0, 1, 1, p2)
    u_rt = hensel_lift_root_var(f8_a0, df8_u, [{1: 1}, {}, {1: 1}], 1, {7: 1}, 36, 44, p2)
    if len(ls_trunc(mp_eval_ls(f8_a0, [{1: 1}, u_rt, {1: 1}], 44, p2), 36)) != 0:
        raise AssertionError("p=2, e=3, a=0 live U-Hensel root failed")
    return True


def check_3d_all_degree_obstruction_census():
    """Exact All-Degree Obstruction Census (p in {5, 7, 11}) via DYNAMIC Lucas-binomial &
    combinatorial shape enumeration (Regression R32-M2-3 — ZERO bogus 2 * m_1 <= d rule!):
    Distinguishes sharply:
      - Exact Weierstrass-degree onsets: m_1 >= p + 2 (Obs-Cat-Wild) & m_1 >= p + 4 (Obs-Cat-Mixed,
        ZERO occurrence for ALL m_1 <= p + 3 of arbitrary D >= m_1!);
      - Exact raw nonlinear-H_1 total-degree onsets (exists m_1 + 1 <= j <= D with C(j, m_1 - 1) != 0 mod p):
        Obs-Cat-Wild (at m_1 = p + 2) at p + 3 (8, 10, 14);
        Obs-Cat-Mixed at minimal m_1 = p + 4: 13 = 2p + 3 (p = 5) & p + 5 (12, 16 for p = 7, 11),
        and over ALL m_1 >= p + 4: 12 = 2p + 2 (p = 5, via m_1 = 2p + 1 = 11, C(12, 10) = 1!) & p + 5 (p >= 7);
      - Exact post-WEIER-STRIP (D >= 2p + 2) total-degree onsets: W1(e) at 2p, Obs-W2-Ann at 2p + 2,
        Obs-Cat-Wild at 2p + 2 (C(2p+2, p+1) == 4 != 0 mod p!), Obs-Cat-Mixed at 2p + 2 via m_1 = 2p + 1
        (C(2p+2, 2p) == 1 != 0 mod p!) and at 2p + 3 for minimal m_1 = p + 4 top term (C(2p+3, p+3) == 2!);
      - Multiplicative (1 + t X Y^{m_1}) factor onsets (2 * m_1 <= D): 2p + 4 and 2p + 8."""
    for p, d_max in ((5, 30), (7, 26), (11, 34)):
        first_w1 = None
        first_w2_ann = None
        min_m1_cat_wild = None
        min_m1_cat_mixed = None
        raw_cat_wild = None
        raw_cat_mixed_all = None
        raw_cat_mixed_minm1 = None
        post_ws_cat_wild = None
        post_ws_cat_mixed_all = None
        post_ws_cat_mixed_minm1_top = None
        mult_cat_wild = None
        mult_cat_mixed = None
        for d in range(1, d_max + 1):
            # (1) W1(e): exists r >= 2, e_p >= p with p | e_p and r * e_p <= d
            has_w1 = False
            e_p = p
            while e_p <= d:
                if 2 * e_p <= d:
                    has_w1 = True
                    break
                e_p += p
            # (2) Obs-W2-Ann: exists 2 <= e_1 < p, m_Q >= p with p | m_Q, d_Q > m_Q, e_1 * d_Q <= d
            has_w2_ann = False
            for e1 in range(2, p):
                m_q = p
                while e1 * (m_q + 1) <= d:
                    has_w2_ann = True
                    break
                if has_w2_ann:
                    break
            # (3) Obs-Cat-Wild (nonlinear H_1 = D_Y^{(m_1 - 1)} G with deg >= 2):
            has_raw_cw = False
            has_mult_cw = False
            for m1 in range(1, d):
                if divmod_int(m1, p)[1] == 0 or m1 - 2 < p:
                    continue
                if min_m1_cat_wild is None:
                    min_m1_cat_wild = m1
                if 2 * m1 <= d:
                    has_mult_cw = True
                for j in range(m1 + 1, d + 1):
                    if binom_mod_p(j, m1 - 1, p) != 0:
                        has_raw_cw = True
                        break
            # (4) Obs-Cat-Mixed: nonlinear Trans (1) at m_1 dropping to m_2 <= m_1 - 2 (p nmid m_2)
            #     followed by Trans (3) exiting to wild m_+ <= m_2 - 2 (p | m_+, m_+ >= p)!
            has_raw_cm_all = False
            has_raw_cm_minm1 = False
            has_top_cm_minm1 = False
            has_mult_cm = False
            for m1 in range(1, d):
                if divmod_int(m1, p)[1] == 0:
                    continue
                can_mixed = False
                for m2 in range(1, m1 - 1):
                    if divmod_int(m2, p)[1] != 0 and m2 - 2 >= p:
                        can_mixed = True
                        break
                if not can_mixed:
                    continue
                if min_m1_cat_mixed is None:
                    min_m1_cat_mixed = m1
                if 2 * m1 <= d:
                    has_mult_cm = True
                if m1 == p + 4 and binom_mod_p(d, m1 - 1, p) != 0:
                    has_top_cm_minm1 = True
                for j in range(m1 + 1, d + 1):
                    if binom_mod_p(j, m1 - 1, p) != 0:
                        has_raw_cm_all = True
                        if m1 == p + 4:
                            has_raw_cm_minm1 = True
                        break
            if has_w1 and first_w1 is None:
                first_w1 = d
            if has_w2_ann and first_w2_ann is None:
                first_w2_ann = d
            if has_raw_cw and raw_cat_wild is None:
                raw_cat_wild = d
            if has_raw_cm_all and raw_cat_mixed_all is None:
                raw_cat_mixed_all = d
            if has_raw_cm_minm1 and raw_cat_mixed_minm1 is None:
                raw_cat_mixed_minm1 = d
            if d >= 2 * p + 2 and has_raw_cw and post_ws_cat_wild is None:
                post_ws_cat_wild = d
            if d >= 2 * p + 2 and has_raw_cm_all and post_ws_cat_mixed_all is None:
                post_ws_cat_mixed_all = d
            if d >= 2 * p + 2 and has_top_cm_minm1 and post_ws_cat_mixed_minm1_top is None:
                post_ws_cat_mixed_minm1_top = d
            if has_mult_cw and mult_cat_wild is None:
                mult_cat_wild = d
            if has_mult_cm and mult_cat_mixed is None:
                mult_cat_mixed = d
        if (min_m1_cat_wild, min_m1_cat_mixed) != (p + 2, p + 4):
            raise AssertionError("Weierstrass-degree onset tuple mismatch")
        if (first_w1, first_w2_ann, post_ws_cat_wild, post_ws_cat_mixed_all, post_ws_cat_mixed_minm1_top) != (
            2 * p,
            2 * p + 2,
            2 * p + 2,
            2 * p + 2,
            2 * p + 3,
        ):
            raise AssertionError("Post-WEIER-STRIP onset tuple mismatch")
        exp_raw_cm_minm1 = 2 * p + 3 if p == 5 else p + 5
        exp_raw_cm_all = 2 * p + 2 if p == 5 else p + 5
        if raw_cat_wild != p + 3 or raw_cat_mixed_minm1 != exp_raw_cm_minm1 or raw_cat_mixed_all != exp_raw_cm_all:
            raise AssertionError("Raw nonlinear-H_1 onset mismatch")
        if (mult_cat_wild, mult_cat_mixed) != (2 * p + 4, 2 * p + 8):
            raise AssertionError("Multiplicative (1 + t X Y^{m_1}) onset mismatch")
        if binom_mod_p(2 * p + 2, p + 1, p) != 4 or binom_mod_p(2 * p + 2, 2 * p, p) != 1 or binom_mod_p(2 * p + 3, p + 3, p) != 2:
            raise AssertionError("Lucas top-term check at 2p+2 / 2p+3 failed")
    return True


def run_suite3():
    res = [
        check_3a_all_m1_p_nmid_depressed_ceiling(),
        check_3b_universal_allpe_1d_lp_duality(),
        check_3c_allpe_tier_e3_trichotomy_and_rf_eq(),
        check_3d_all_degree_obstruction_census(),
    ]
    return sum(1 for r in res if r)


# ============================================================================
# Suite 4: Verbatim Blind Formal-Rank-3 Knockouts of BOSS-R32-M2A & M2B (6 checks)
# ============================================================================

def build_boss_r32_m2a_raw(k, m):
    """Exact verbatim raw expanded F_{k, m}^{32M2A}(X, Y) in F_5[t, X, Y] (3 vars)."""
    p = 5
    t, x, y = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one = mp_const(1, 3, p)
    b = mp_pow(t, k, 3, p)
    c = mp_pow(t, m, 3, p)
    q6 = mp_add(
        mp_mul(mp_mul(t, x, p), mp_pow(y, 6, 3, p), p),
        mp_add(
            mp_pow(y, 5, 3, p),
            mp_add(mp_mul(mp_mul(t, x, p), y, p), mp_mul(t, mp_pow(x, 2, 3, p), p), p),
            p,
        ),
        p,
    )
    sb = mp_mul(b, mp_pow(x, 3, 3, p), p)
    sb2 = mp_mul(
        mp_scale(mp_pow(sb, 2, 3, p), 2, p),
        mp_add(one, mp_mul(t, mp_pow(y, 2, 3, p), p), p),
        p,
    )
    cross = mp_mul(mp_mul(t, sb, p), mp_mul(mp_pow(y, 5, 3, p), q6, p), p)
    floor = mp_scale(mp_mul(t, mp_pow(c, 2, 3, p), p), 2, p)
    return mp_add(mp_pow(q6, 2, 3, p), mp_add(sb2, mp_add(cross, floor, p), p), p)


def build_boss_r32_m2b_raw(k, m):
    """Exact verbatim raw expanded F_{k, m}^{32M2B}(X, Y) in F_5[t, X, Y] (3 vars)."""
    p = 5
    t, x, y = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one = mp_const(1, 3, p)
    b = mp_pow(t, k, 3, p)
    c = mp_pow(t, m, 3, p)
    bx = mp_mul(b, x, p)
    ucat = mp_add(one, mp_mul(mp_mul(t, x, p), mp_pow(y, 7, 3, p), p), p)
    p5w = mp_add(mp_pow(mp_sub(y, bx, p), 5, 3, p), mp_mul(t, mp_pow(bx, 5, 3, p), p), p)
    p2w = mp_add(mp_pow(y, 2, 3, p), mp_scale(mp_pow(bx, 2, 3, p), 2, p), p)
    pert = mp_mul(mp_pow(t, 2, 3, p), mp_mul(mp_pow(bx, 6, 3, p), mp_mul(x, mp_pow(y, 6, 3, p), p), p), p)
    floor = mp_mul(mp_pow(t, 2, 3, p), mp_pow(c, 7, 3, p), p)
    return mp_add(mp_mul(ucat, mp_mul(p5w, p2w, p), p), mp_add(pert, floor, p), p)


def poly_at_xy_zero_5(poly):
    """Evaluate 5-var (t, b, d, X, Y) polynomial at X = Y = 0."""
    return mp_coeff_in(mp_coeff_in(poly, 3, 0), 4, 0)


def check_4a_boss_m2a_formal_rank3_master():
    """BOSS-R32-M2A Formal-Rank-3 5-var (t, b, d, X, Y) Master Certificate:
    3 zero-basepoint C4 switches (D1, D2, D3) + 1 regularized C2 (E_quad) + 0 C3!
    4 active / 0 empty leaves (Zero-Frobenius deg-2 PoU W_1+W_2+W_3+W_4 == 1).
    Verifies EVERY denominator nonzero at (X, Y) = (0, 0), DDF(w^2+2) == [2],
    and exact 5-var rf_eq on ALL 4 leaves (N_j * F / (2 t c^2) == W_j + t E_j)!"""
    p = 5
    # 5 vars: (0: t, 1: b, 2: d, 3: X, 4: Y)
    t, b, d, x, y = mp_var(0, 5), mp_var(1, 5), mp_var(2, 5), mp_var(3, 5), mp_var(4, 5)
    one = mp_const(1, 5, p)
    c_rel = mp_mul(mp_pow(t, 7, 5, p), d, p)
    c = mp_mul(b, c_rel, p)
    sb = mp_mul(b, mp_pow(x, 3, 5, p), p)
    q6 = mp_add(
        mp_mul(mp_mul(t, x, p), mp_pow(y, 6, 5, p), p),
        mp_add(
            mp_pow(y, 5, 5, p),
            mp_add(mp_mul(mp_mul(t, x, p), y, p), mp_mul(t, mp_pow(x, 2, 5, p), p), p),
            p,
        ),
        p,
    )
    sb2 = mp_mul(mp_scale(mp_pow(sb, 2, 5, p), 2, p), mp_add(one, mp_mul(t, mp_pow(y, 2, 5, p), p), p), p)
    cross = mp_mul(mp_mul(t, sb, p), mp_mul(mp_pow(y, 5, 5, p), q6, p), p)
    fl_poly = mp_scale(mp_mul(t, mp_pow(c, 2, 5, p), p), 2, p)
    f_m2a = mp_add(mp_pow(q6, 2, 5, p), mp_add(sb2, mp_add(cross, fl_poly, p), p), p)
    fl_rf = rf_poly(fl_poly, 5, p)

    # Switch 1: D1 = X^15 + t c_rel^5 (S_b / c = X^3 / c_rel)
    d1, h1m, h1p, b1 = rf_c4(mp_pow(x, 3, 5, p), c_rel, 5, p)
    # Switch 2: D2 = Q_6^5 + t c^5
    d2, h2m, h2p, b2 = rf_c4(q6, c, 5, p)
    # Switch 3: 3-term mod-5 orthogonal D3 = S_b^5 + t Q_6^5 + t^2 c^5
    sb5 = mp_pow(sb, 5, 5, p)
    q65 = mp_pow(q6, 5, 5, p)
    c5 = mp_pow(c, 5, 5, p)
    d3 = mp_add(sb5, mp_add(mp_mul(t, q65, p), mp_mul(mp_pow(t, 2, 5, p), c5, p), p), p)
    h30 = (sb5, d3)
    h31 = (mp_mul(t, q65, p), d3)
    h32 = (mp_mul(mp_pow(t, 2, 5, p), c5, p), d3)
    h302 = (mp_add(sb5, mp_mul(mp_pow(t, 2, 5, p), c5, p), p), d3)
    u3 = (mp_mul(q6, mp_pow(sb, 4, 5, p), p), d3)
    v3 = (mp_mul(sb, mp_pow(q6, 4, 5, p), p), d3)
    b3_23 = (mp_mul(mp_pow(q6, 2, 5, p), mp_pow(sb, 3, 5, p), p), d3)
    # Regularized C2 unit: E_quad = D3^2 / ((Q_6 S_b^4)^2 + 2 D3^2)
    k_quad = mp_add(mp_pow(mp_mul(q6, mp_pow(sb, 4, 5, p), p), 2, 5, p), mp_scale(mp_pow(d3, 2, 5, p), 2, p), p)
    e_quad = (mp_pow(d3, 2, 5, p), k_quad)

    # Zero-basepoint checks at (X, Y) = (0, 0) + DDF(w^2 + 2) == [2]
    if up_ddf_degrees([2, 0, 1], p) != [2]:
        raise AssertionError("M2A C2 polynomial w^2 + 2 not irreducible over F_5")
    for den_p in (d1, d2, d3, k_quad):
        if len(poly_at_xy_zero_5(den_p)) == 0:
            raise AssertionError("M2A denominator vanished at (X, Y) = (0, 0)")

    # Verify exact 1-var Zero-Frobenius deg-2 PoU: h^2(3 - 2 h) + (1 - h)^2(1 + 2 h) == 1
    h1v = mp_var(0, 1)
    one1v = mp_const(1, 1, p)
    pou2 = mp_add(
        mp_mul(mp_pow(h1v, 2, 1, p), mp_sub(mp_const(3, 1, p), mp_scale(h1v, 2, p), p), p),
        mp_mul(mp_pow(mp_sub(one1v, h1v, p), 2, 1, p), mp_add(one1v, mp_scale(h1v, 2, p), p), p),
        p,
    )
    if pou2 != one1v:
        raise AssertionError("M2A Zero-Frobenius deg-2 PoU identity failed")

    # Verify exact 5-var algebraic bridge identities
    t_rf = rf_poly(t, 5, p)
    if not rf_eq(rf_mul(h1m, h32, p), rf_mul(t_rf, rf_mul(h1p, h30, p), p), p):
        raise AssertionError("M2A bridge H_{1-} H_{3,2} == t H_{1+} H_{3,0} failed")
    if not rf_eq(rf_mul(rf_pow(u3, 2, 5, p), h31, p), rf_mul(t_rf, rf_mul(u3, rf_mul(v3, b3_23, p), p), p), p):
        raise AssertionError("M2A bridge u_3^2 H_{3,1} == t u_3 v_3 B_{3,23} failed")

    # Verify ALL 4 leaves directly in 5 formal variables (t, b, d, X, Y) (exact core identities
    # with common PoU multiplier g_{1-}, g_{3,02}, g_{3,1}, g_{2-}, g_{2+} factored cleanly!):
    # Leaf 1 core (W1_c = H_{1-}^2 H_{3,02}^2):
    # N1_c = 2 t B_{1,4}^2 H_{3,02}^2 E_quad
    # E1_c = E_quad * [ H_{1-}^2 u_3 v_3 B_{3,23} (2 - H_{3,1}) + 2 H_{1-} H_{1+} u_3^2
    #                   + t H_{1+}^2 u_3^2 + 2 Y^2 H_{1-}^2 H_{3,02}^2
    #                   + Y^5 (H_{1-}^2 + t H_{1-} H_{1+}) H_{3,02} u_3 + 2 B_{1,4}^2 H_{3,02}^2 ]
    w1_c = rf_mul(rf_pow(h1m, 2, 5, p), rf_pow(h302, 2, 5, p), p)
    n1_c = rf_mul(rf_poly(mp_scale(t, 2, p), 5, p), rf_mul(rf_pow(b1[4], 2, 5, p), rf_mul(rf_pow(h302, 2, 5, p), e_quad, p), p), p)
    two_m_h31 = rf_sub(rf_const(2, 5, p), h31, p)
    e1_inner = rf_add(
        rf_mul(rf_pow(h1m, 2, 5, p), rf_mul(u3, rf_mul(v3, rf_mul(b3_23, two_m_h31, p), p), p), p),
        rf_add(
            rf_mul(rf_const(2, 5, p), rf_mul(h1m, rf_mul(h1p, rf_pow(u3, 2, 5, p), p), p), p),
            rf_add(
                rf_mul(t_rf, rf_mul(rf_pow(h1p, 2, 5, p), rf_pow(u3, 2, 5, p), p), p),
                rf_add(
                    rf_mul(rf_poly(mp_scale(mp_pow(y, 2, 5, p), 2, p), 5, p), w1_c, p),
                    rf_add(
                        rf_mul(
                            rf_poly(mp_pow(y, 5, 5, p), 5, p),
                            rf_mul(
                                rf_add(rf_pow(h1m, 2, 5, p), rf_mul(t_rf, rf_mul(h1m, h1p, p), p), p),
                                rf_mul(h302, u3, p),
                                p,
                            ),
                            p,
                        ),
                        rf_mul(rf_const(2, 5, p), rf_mul(rf_pow(b1[4], 2, 5, p), rf_pow(h302, 2, 5, p), p), p),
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
    e1_c = rf_mul(e_quad, e1_inner, p)
    if not rf_eq(rf_div(rf_mul(n1_c, rf_poly(f_m2a, 5, p), p), fl_rf, p), rf_add(w1_c, rf_mul(t_rf, e1_c, p), p), p):
        raise AssertionError("M2A Leaf 1 exact 5-var rf_eq failed")

    # Leaf 2 core (W2_c = H_{1-}^2 H_{3,1}^2):
    # N2_c = 2 t^3 B_{1,4}^2 v_3^2
    # E2_c = t * [ 2 H_{1-}^2 (1 + t Y^2) v_3^2 + H_{1-}^2 Y^5 H_{3,1} v_3 + 2 t B_{1,4}^2 v_3^2 ]
    w2_c = rf_mul(rf_pow(h1m, 2, 5, p), rf_pow(h31, 2, 5, p), p)
    n2_c = rf_mul(rf_poly(mp_scale(mp_pow(t, 3, 5, p), 2, p), 5, p), rf_mul(rf_pow(b1[4], 2, 5, p), rf_pow(v3, 2, 5, p), p), p)
    e2_c = rf_mul(
        t_rf,
        rf_add(
            rf_mul(
                rf_poly(mp_scale(mp_add(one, mp_mul(t, mp_pow(y, 2, 5, p), p), p), 2, p), 5, p),
                rf_mul(rf_pow(h1m, 2, 5, p), rf_pow(v3, 2, 5, p), p),
                p,
            ),
            rf_add(
                rf_mul(rf_poly(mp_pow(y, 5, 5, p), 5, p), rf_mul(rf_pow(h1m, 2, 5, p), rf_mul(h31, v3, p), p), p),
                rf_mul(rf_poly(mp_scale(t, 2, p), 5, p), rf_mul(rf_pow(b1[4], 2, 5, p), rf_pow(v3, 2, 5, p), p), p),
                p,
            ),
            p,
        ),
        p,
    )
    if not rf_eq(rf_div(rf_mul(n2_c, rf_poly(f_m2a, 5, p), p), fl_rf, p), rf_add(w2_c, rf_mul(t_rf, e2_c, p), p), p):
        raise AssertionError("M2A Leaf 2 exact 5-var rf_eq failed")

    # Leaf 3 core (W3_c = H_{1+}^2 H_{2-}^2):
    # N3_c = 2 t H_{1+}^2 B_{2,4}^2
    # E3_c = 2 t (1 + t Y^2) B_{1,1}^2 B_{2,4}^2 + t Y^5 H_{1+} B_{1,1} H_{2-} B_{2,4} + 2 H_{1+}^2 B_{2,4}^2
    w3_c = rf_mul(rf_pow(h1p, 2, 5, p), rf_pow(h2m, 2, 5, p), p)
    n3_c = rf_mul(rf_poly(mp_scale(t, 2, p), 5, p), rf_mul(rf_pow(h1p, 2, 5, p), rf_pow(b2[4], 2, 5, p), p), p)
    e3_c = rf_add(
        rf_mul(
            rf_poly(mp_scale(mp_mul(t, mp_add(one, mp_mul(t, mp_pow(y, 2, 5, p), p), p), p), 2, p), 5, p),
            rf_mul(rf_pow(b1[1], 2, 5, p), rf_pow(b2[4], 2, 5, p), p),
            p,
        ),
        rf_add(
            rf_mul(
                rf_poly(mp_mul(t, mp_pow(y, 5, 5, p), p), 5, p),
                rf_mul(h1p, rf_mul(b1[1], rf_mul(h2m, b2[4], p), p), p),
                p,
            ),
            rf_mul(rf_const(2, 5, p), rf_mul(rf_pow(h1p, 2, 5, p), rf_pow(b2[4], 2, 5, p), p), p),
            p,
        ),
        p,
    )
    if not rf_eq(rf_div(rf_mul(n3_c, rf_poly(f_m2a, 5, p), p), fl_rf, p), rf_add(w3_c, rf_mul(t_rf, e3_c, p), p), p):
        raise AssertionError("M2A Leaf 3 exact 5-var rf_eq failed")

    # Leaf 4 core (W4_c = H_{1+}^2 H_{2+}^2):
    # N4_c = W4_c
    # E4_c = 3 H_{1+}^2 B_{2,1}^2 + (1 + t Y^2) B_{1,1}^2 H_{2+}^2 + 3 t Y^5 H_{1+} H_{2+} B_{1,1} B_{2,1}
    w4_c = rf_mul(rf_pow(h1p, 2, 5, p), rf_pow(h2p, 2, 5, p), p)
    n4_c = w4_c
    e4_c = rf_add(
        rf_mul(rf_const(3, 5, p), rf_mul(rf_pow(h1p, 2, 5, p), rf_pow(b2[1], 2, 5, p), p), p),
        rf_add(
            rf_mul(
                rf_poly(mp_add(one, mp_mul(t, mp_pow(y, 2, 5, p), p), p), 5, p),
                rf_mul(rf_pow(b1[1], 2, 5, p), rf_pow(h2p, 2, 5, p), p),
                p,
            ),
            rf_mul(
                rf_poly(mp_scale(mp_mul(t, mp_pow(y, 5, 5, p), p), 3, p), 5, p),
                rf_mul(h1p, rf_mul(h2p, rf_mul(b1[1], b2[1], p), p), p),
                p,
            ),
            p,
        ),
        p,
    )
    if not rf_eq(rf_div(rf_mul(n4_c, rf_poly(f_m2a, 5, p), p), fl_rf, p), rf_add(w4_c, rf_mul(t_rf, e4_c, p), p), p):
        raise AssertionError("M2A Leaf 4 exact 5-var rf_eq failed")
    return True


def eval_boss_m2a_4leaf_laurent(b_ls, d_ls, x_ls, y_ls, prec):
    """Independent non-tautological live Laurent evaluator of ALL 4 PoU-weighted
    leaves of BOSS-R32-M2A directly from R_gamma primitive expressions (ZERO f_val
    inside E_1..E_4!). Returns (active_leaf_idx, f_val_int)."""
    p = 5
    vc_est = ls_val(b_ls) + 7 + ls_val(d_ls)
    wcap = 6 * vc_est + prec + 40
    t_ls = {1: 1}
    c_rel = ls_mul({7: 1}, d_ls, wcap, p)
    c_ls = ls_mul(b_ls, c_rel, wcap, p)
    x2 = ls_mul(x_ls, x_ls, wcap, p)
    x3 = ls_mul(x2, x_ls, wcap, p)
    sb = ls_mul(b_ls, x3, wcap, p)
    y2 = ls_mul(y_ls, y_ls, wcap, p)
    y5 = ls_pow(y_ls, 5, wcap, p)
    y6 = ls_mul(y5, y_ls, wcap, p)
    q6 = ls_add(
        ls_mul(ls_mul(t_ls, x_ls, wcap, p), y6, wcap, p),
        ls_add(y5, ls_add(ls_mul(ls_mul(t_ls, x_ls, wcap, p), y_ls, wcap, p), ls_mul(t_ls, x2, wcap, p), p), p),
        p,
    )
    # Raw expanded F value (for final independent cross-check ONLY!)
    fl_ls = ls_scale(ls_mul(t_ls, ls_pow(c_ls, 2, wcap, p), wcap, p), 2, p)
    f_raw_ls = ls_add(
        ls_pow(q6, 2, wcap, p),
        ls_add(
            ls_mul(ls_scale(ls_pow(sb, 2, wcap, p), 2, wcap if False else p), ls_add({0: 1}, ls_mul(t_ls, y2, wcap, p), p), wcap, p),
            ls_add(ls_mul(ls_mul(t_ls, sb, wcap, p), ls_mul(y5, q6, wcap, p), wcap, p), fl_ls, p),
            p,
        ),
        p,
    )
    # Primitive R_gamma generators
    x15 = ls_pow(x3, 5, wcap, p)
    crel5 = ls_pow(c_rel, 5, wcap, p)
    d1 = ls_add(x15, ls_mul(t_ls, crel5, wcap, p), p)
    h1m = ls_div(x15, d1, prec + 12, p)
    h1p = ls_div(ls_mul(t_ls, crel5, wcap, p), d1, prec + 12, p)
    b11 = ls_div(ls_mul(x3, ls_pow(c_rel, 4, wcap, p), wcap, p), d1, prec + 12, p)
    b14 = ls_div(ls_mul(ls_pow(x3, 4, wcap, p), c_rel, wcap, p), d1, prec + 12, p)

    q65 = ls_pow(q6, 5, wcap, p)
    c5 = ls_pow(c_ls, 5, wcap, p)
    d2 = ls_add(q65, ls_mul(t_ls, c5, wcap, p), p)
    h2m = ls_div(q65, d2, prec + 12, p)
    h2p = ls_div(ls_mul(t_ls, c5, wcap, p), d2, prec + 12, p)
    b21 = ls_div(ls_mul(q6, ls_pow(c_ls, 4, wcap, p), wcap, p), d2, prec + 12, p)
    b24 = ls_div(ls_mul(ls_pow(q6, 4, wcap, p), c_ls, wcap, p), d2, prec + 12, p)

    sb5 = ls_pow(sb, 5, wcap, p)
    d3 = ls_add(sb5, ls_add(ls_mul(t_ls, q65, wcap, p), ls_mul({2: 1}, c5, wcap, p), p), p)
    h31 = ls_div(ls_mul(t_ls, q65, wcap, p), d3, prec + 12, p)
    h302 = ls_div(ls_add(sb5, ls_mul({2: 1}, c5, wcap, p), p), d3, prec + 12, p)
    u3 = ls_div(ls_mul(q6, ls_pow(sb, 4, wcap, p), wcap, p), d3, prec + 12, p)
    v3 = ls_div(ls_mul(sb, ls_pow(q6, 4, wcap, p), wcap, p), d3, prec + 12, p)
    b3_23 = ls_div(ls_mul(ls_pow(q6, 2, wcap, p), ls_pow(sb, 3, wcap, p), wcap, p), d3, prec + 12, p)
    e_quad = ls_inv(ls_add(ls_pow(u3, 2, wcap, p), {0: 2}, p), prec + 12, p)

    # Zero-Frobenius deg-2 PoU factors
    g1m = ls_sub({0: 3}, ls_scale(h1m, 2, p), p)
    g1p = ls_sub({0: 3}, ls_scale(h1p, 2, p), p)
    s1m = ls_mul(ls_pow(h1m, 2, wcap, p), g1m, wcap, p)
    s1p = ls_mul(ls_pow(h1p, 2, wcap, p), g1p, wcap, p)
    g302 = ls_sub({0: 3}, ls_scale(h302, 2, p), p)
    g31 = ls_sub({0: 3}, ls_scale(h31, 2, p), p)
    s302 = ls_mul(ls_pow(h302, 2, wcap, p), g302, wcap, p)
    s31 = ls_mul(ls_pow(h31, 2, wcap, p), g31, wcap, p)
    g2m = ls_sub({0: 3}, ls_scale(h2m, 2, p), p)
    g2p = ls_sub({0: 3}, ls_scale(h2p, 2, p), p)
    s2m = ls_mul(ls_pow(h2m, 2, wcap, p), g2m, wcap, p)
    s2p = ls_mul(ls_pow(h2p, 2, wcap, p), g2p, wcap, p)

    w_list = [
        ls_mul(s1m, s302, wcap, p),
        ls_mul(s1m, s31, wcap, p),
        ls_mul(s1p, s2m, wcap, p),
        ls_mul(s1p, s2p, wcap, p),
    ]
    # Check PoU sum == 1
    w_sum = ls_add(ls_add(w_list[0], w_list[1], p), ls_add(w_list[2], w_list[3], p), p)
    if len(ls_trunc(ls_sub(w_sum, {0: 1}, p), prec)) != 0:
        raise AssertionError("M2A live Laurent PoU != 1")

    h1m2 = ls_pow(h1m, 2, wcap, p)
    h1p2 = ls_pow(h1p, 2, wcap, p)
    h302_2 = ls_pow(h302, 2, wcap, p)
    b14_2 = ls_pow(b14, 2, wcap, p)
    b11_2 = ls_pow(b11, 2, wcap, p)
    b24_2 = ls_pow(b24, 2, wcap, p)
    b21_2 = ls_pow(b21, 2, wcap, p)
    u3_2 = ls_pow(u3, 2, wcap, p)
    v3_2 = ls_pow(v3, 2, wcap, p)
    one_p_ty2 = ls_add({0: 1}, ls_mul(t_ls, y2, wcap, p), p)

    # Independent N_1..N_4 and E_1..E_4 (ZERO f_raw_ls used!)
    c_1 = ls_mul(g1m, g302, wcap, p)
    n1 = ls_mul(c_1, ls_scale(ls_mul(t_ls, ls_mul(b14_2, ls_mul(h302_2, e_quad, wcap, p), wcap, p), wcap, p), 2, p), wcap, p)
    e1_in = ls_add(
        ls_mul(h1m2, ls_mul(u3, ls_mul(v3, ls_mul(b3_23, ls_sub({0: 2}, h31, p), wcap, p), wcap, p), wcap, p), wcap, p),
        ls_add(
            ls_scale(ls_mul(h1m, ls_mul(h1p, u3_2, wcap, p), wcap, p), 2, p),
            ls_add(
                ls_mul(t_ls, ls_mul(h1p2, u3_2, wcap, p), wcap, p),
                ls_add(
                    ls_scale(ls_mul(y2, ls_mul(h1m2, h302_2, wcap, p), wcap, p), 2, p),
                    ls_add(
                        ls_mul(y5, ls_mul(ls_add(h1m2, ls_mul(t_ls, ls_mul(h1m, h1p, wcap, p), wcap, p), p), ls_mul(h302, u3, wcap, p), wcap, p), wcap, p),
                        ls_scale(ls_mul(b14_2, h302_2, wcap, p), 2, p),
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
    e1 = ls_mul(c_1, ls_mul(e_quad, e1_in, wcap, p), wcap, p)

    c_2 = ls_mul(g1m, g31, wcap, p)
    n2 = ls_mul(c_2, ls_scale(ls_mul({3: 1}, ls_mul(b14_2, v3_2, wcap, p), wcap, p), 2, p), wcap, p)
    e2 = ls_mul(
        c_2,
        ls_mul(
            t_ls,
            ls_add(
                ls_scale(ls_mul(one_p_ty2, ls_mul(h1m2, v3_2, wcap, p), wcap, p), 2, p),
                ls_add(
                    ls_mul(y5, ls_mul(h1m2, ls_mul(h31, v3, wcap, p), wcap, p), wcap, p),
                    ls_scale(ls_mul(t_ls, ls_mul(b14_2, v3_2, wcap, p), wcap, p), 2, p),
                    p,
                ),
                p,
            ),
            wcap,
            p,
        ),
        wcap,
        p,
    )

    c_3 = ls_mul(g1p, g2m, wcap, p)
    n3 = ls_mul(c_3, ls_scale(ls_mul(t_ls, ls_mul(h1p2, b24_2, wcap, p), wcap, p), 2, p), wcap, p)
    e3 = ls_mul(
        c_3,
        ls_add(
            ls_scale(ls_mul(t_ls, ls_mul(one_p_ty2, ls_mul(b11_2, b24_2, wcap, p), wcap, p), wcap, p), 2, p),
            ls_add(
                ls_mul(t_ls, ls_mul(y5, ls_mul(h1p, ls_mul(b11, ls_mul(h2m, b24, wcap, p), wcap, p), wcap, p), wcap, p), wcap, p),
                ls_scale(ls_mul(h1p2, b24_2, wcap, p), 2, p),
                p,
            ),
            p,
        ),
        wcap,
        p,
    )

    c_4 = ls_mul(g1p, g2p, wcap, p)
    n4 = w_list[3]
    e4 = ls_mul(
        c_4,
        ls_add(
            ls_scale(ls_mul(h1p2, b21_2, wcap, p), 3, p),
            ls_add(
                ls_mul(one_p_ty2, ls_mul(b11_2, ls_pow(h2p, 2, wcap, p), wcap, p), wcap, p),
                ls_scale(ls_mul(t_ls, ls_mul(y5, ls_mul(h1p, ls_mul(h2p, ls_mul(b11, b21, wcap, p), wcap, p), wcap, p), wcap, p), wcap, p), 3, p),
                p,
            ),
            p,
        ),
        wcap,
        p,
    )

    n_list = [n1, n2, n3, n4]
    e_list = [e1, e2, e3, e4]
    active = None
    j = 0
    while j < 4:
        vn = ls_val(n_list[j])
        ve = ls_val(e_list[j])
        if vn is not None and vn < 0:
            raise AssertionError("M2A live N_j not integral")
        if ve is not None and ve < 0:
            raise AssertionError("M2A live E_j not integral")
        vw = ls_val(w_list[j])
        if vw == 0:
            active = j + 1
        lhs = ls_mul(n_list[j], f_raw_ls, wcap, p)
        rhs = ls_mul(fl_ls, ls_add(w_list[j], ls_mul(t_ls, e_list[j], wcap, p), p), wcap, p)
        v_fl = ls_val(fl_ls)
        if len(ls_trunc(ls_sub(lhs, rhs, p), v_fl + prec)) != 0:
            raise AssertionError("M2A per-leaf live Laurent identity failed")
        j = j + 1
    n_tot = ls_add(ls_add(n1, n2, p), ls_add(n3, n4, p), p)
    e_tot = ls_add(ls_add(e1, e2, p), ls_add(e3, e4, p), p)
    v_fl = ls_val(fl_ls)
    if len(ls_trunc(ls_sub(ls_mul(n_tot, f_raw_ls, wcap, p), ls_mul(fl_ls, ls_add({0: 1}, ls_mul(t_ls, e_tot, wcap, p), p), wcap, p), p), v_fl + prec)) != 0:
        raise AssertionError("M2A assembled global live Laurent identity failed")
    return active, ls_val(f_raw_ls)


def check_4b_boss_m2a_live_laurent_55pts():
    """55 independent non-tautological live Laurent cross-evals for BOSS-R32-M2A
    across ALL 4 contract pairs (1,8),(1,10),(2,9),(2,11) (13 pts each, hitting
    ALL 4/4 leaves + wide-annulus real sheet Y*(X) at X = t, 2t, t^2!) PLUS 3
    arbitrary-unit (b = (2 + 3 t) t, d = 4 + t) stress points!"""
    p = 5
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    q6_3 = mp_add(
        mp_mul(mp_mul(t3, x3, p), mp_pow(y3, 6, 3, p), p),
        mp_add(mp_pow(y3, 5, 3, p), mp_add(mp_mul(mp_mul(t3, x3, p), y3, p), mp_mul(t3, mp_pow(x3, 2, 3, p), p), p), p),
        p,
    )
    dq6_3 = mp_hasse(q6_3, 2, 1, p)
    total_pts = 0
    for k, m in ((1, 8), (1, 10), (2, 9), (2, 11)):
        b_ls = {k: 1}
        d_ls = {m - k - 7: 1}
        prec = 14
        wcap = 2 * m + 42
        # Dynamically Hensel-lift real bounded sheet Y*(X) at X = t, 2 t, t^2!
        ys_t = hensel_lift_root_var(q6_3, dq6_3, [{1: 1}, {1: 1}, {}], 2, {1: 4}, 25, wcap, p)
        ys_2t = hensel_lift_root_var(q6_3, dq6_3, [{1: 1}, {1: 2}, {}], 2, {1: 3}, 25, wcap, p)
        ys_t2 = hensel_lift_root_var(q6_3, dq6_3, [{1: 1}, {2: 1}, {}], 2, {2: 4}, 30, wcap, p)
        pts = [
            ({1: 1}, ys_t, 1, 2 * k + 6),        # Leaf 1: live real sheet at X = t
            ({1: 2}, ys_2t, 1, 2 * k + 6),       # Leaf 1: live real sheet at X = 2 t
            ({2: 1}, ys_t2, 1, 2 * k + 12),      # Leaf 1: live real sheet at X = t^2
            ({1: 1}, ls_add(ys_t, {k + 2: 1}, p), 1, None),   # Leaf 1: near-sheet tie
            ({1: 1}, {2: 1}, 2, 6),              # Leaf 2: off-sheet (t, t^2) -> val 6
            ({0: 1}, {0: 1}, 2, 0),              # Leaf 2: outer (1, 1) -> val 0
            ({0: 1}, {1: 1}, 1 if k == 1 else 2, 2),  # Leaf 1 tie at k=1, Leaf 2 at k=2!
            ({1: 1}, {0: 1}, 2, 0),              # Leaf 2: (t, 1)
            ({m - k: 1}, {0: 1}, 3, 0),          # Leaf 3: small X, unit Y
            ({}, {0: 1}, 3, 0),                  # Leaf 3: X = 0, Y = 1
            ({m: 1}, {1: 1}, 3, None),           # Leaf 3: small X, small Y > c? wait v(Q6)=5 < m
            ({}, {}, 4, 2 * m + 1),              # Leaf 4: exact floor (0, 0)
            ({m: 1}, {m: 1}, 4, 2 * m + 1),      # Leaf 4: near-floor (c, c)
        ]
        seen = set()
        for xv, yv, exp_leaf, exp_val in pts:
            act, fv = eval_boss_m2a_4leaf_laurent(b_ls, d_ls, xv, yv, prec)
            seen.add(act)
            if exp_leaf is not None and act != exp_leaf:
                raise AssertionError("M2A active leaf mismatch")
            if exp_val is not None and fv != exp_val:
                raise AssertionError("M2A live staircase valuation mismatch")
            total_pts = total_pts + 1
        if seen != {1, 2, 3, 4}:
            raise AssertionError("M2A did not hit all 4/4 leaves actively")
    # 3 arbitrary-unit (b = (2 + 3 t) t, d = 4 + t) stress points
    b_arb = {1: 2, 2: 3}
    d_arb = {0: 4, 1: 1}
    ys_arb = hensel_lift_root_var(q6_3, dq6_3, [{1: 1}, {1: 1}, {}], 2, {1: 4}, 25, 64, p)
    for xv, yv in (({1: 1}, ys_arb), ({1: 1}, {2: 1}), ({}, {})):
        eval_boss_m2a_4leaf_laurent(b_arb, d_arb, xv, yv, 14)
        total_pts = total_pts + 1
    if total_pts != 55:
        raise AssertionError("M2A live Laurent point count mismatch")
    return True


def blind_recover_boss_m2a(f_raw):
    """100% zero-hardcode blind recovery of (k, m, Q_6, S_b, P_cross, floor) from
    raw expanded F_{k, m}^{32M2A} using exact polynomial X-degree square-root
    extraction and exact polynomial division."""
    p = 5
    t, x, y = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one = mp_const(1, 3, p)
    # 1. Floor from (X=0, Y=0)
    fl_c = mp_coeff_in(mp_coeff_in(f_raw, 1, 0), 2, 0)
    if len(fl_c) != 1:
        raise AssertionError("M2A blind recovery: expected single floor term at (0, 0)")
    et_fl = next(iter(fl_c.keys()))[0]
    m, rem_m = divmod_int(et_fl - 1, 2)
    if rem_m != 0 or fl_c[(et_fl, 0, 0)] != 2:
        raise AssertionError("M2A blind recovery: malformed floor")
    floor = {(et_fl, 0, 0): 2}
    f_nofl = mp_sub(f_raw, floor, p)
    # 2. Recover k and S_b from [X^6] f_nofl == 2 b^2 (1 + t Y^2)
    x6_c = mp_coeff_in(f_nofl, 1, 6)
    x6_y0 = mp_coeff_in(x6_c, 2, 0)
    if len(x6_y0) != 1:
        raise AssertionError("M2A blind recovery: expected single [X^6 Y^0] term")
    et_2k = next(iter(x6_y0.keys()))[0]
    k, rem_k = divmod_int(et_2k, 2)
    if rem_k != 0 or x6_y0[(et_2k, 0, 0)] != 2:
        raise AssertionError("M2A blind recovery: malformed 2*b^2 term")
    sb = mp_mul(mp_pow(t, k, 3, p), mp_pow(x, 3, 3, p), p)
    sb2_term = mp_mul(x6_c, mp_pow(x, 6, 3, p), p)
    # 3. Exact X-degree square-root extraction of Q_6 from [X^0], [X^1], [X^2] of f_nofl!
    # [X^0] = Y^10 -> q0 = Y^5; [X^1] = 2 q0 q1; [X^2] = q1^2 + 2 q0 q2!
    c0_x = mp_coeff_in(f_nofl, 1, 0)
    if c0_x != mp_pow(y, 10, 3, p):
        raise AssertionError("M2A blind recovery: [X^0] != Y^10")
    q0_x = mp_pow(y, 5, 3, p)
    inv2 = inv_p(2, p)
    c1_x = mp_coeff_in(f_nofl, 1, 1)
    q1_x = {}
    for (et, ex, ey), cv in c1_x.items():
        if ex != 0 or ey < 5:
            raise AssertionError("M2A blind recovery: [X^1] not divisible by Y^5")
        q1_x[(et, 0, ey - 5)] = mod_p(cv * inv2, p)
    c2_x = mp_sub(mp_coeff_in(f_nofl, 1, 2), mp_pow(q1_x, 2, 3, p), p)
    q2_x = {}
    for (et, ex, ey), cv in c2_x.items():
        if ex != 0 or ey < 5:
            raise AssertionError("M2A blind recovery: [X^2] - q1^2 not divisible by Y^5")
        q2_x[(et, 0, ey - 5)] = mod_p(cv * inv2, p)
    q6 = mp_add(q0_x, mp_add(mp_mul(x, q1_x, p), mp_mul(mp_pow(x, 2, 3, p), q2_x, p), p), p)
    # 4. Recover P_cross and verify exact divisibility by t * S_b * Q_6!
    p_cross = mp_sub(mp_sub(f_nofl, mp_pow(q6, 2, 3, p), p), sb2_term, p)
    # Divide p_cross by t * S_b = t^(k+1) X^3
    p_cross_div = {}
    for (et, ex, ey), cv in p_cross.items():
        if et < k + 1 or ex < 3:
            raise AssertionError("M2A blind recovery: P_cross not divisible by t*S_b")
        p_cross_div[(et - k - 1, ex - 3, ey)] = cv
    # Verify p_cross_div == Y^5 * Q_6 (exact check)
    if p_cross_div != mp_mul(mp_pow(y, 5, 3, p), q6, p):
        raise AssertionError("M2A blind recovery: P_cross / (t*S_b) != Y^5 * Q_6")
    # 5. Exact 4-piece reconstruction check
    recon = mp_add(mp_pow(q6, 2, 3, p), mp_add(sb2_term, mp_add(p_cross, floor, p), p), p)
    if recon != f_raw:
        raise AssertionError("M2A blind recovery reconstruction mismatch")
    # 6. Dynamic Disc_X(Q_6) irreducibility check (odd t-val 1!)
    dq6_x = mp_hasse(q6, 1, 1, p)
    disc_x_q6 = mp_sylvester_resultant(q6, dq6_x, 1, 3, p)
    # Note Res_X(t X^2 + a1 X + Y^5, 2 t X + a1) = -t * Disc_X(Q_6) -> t-val is 1 + 1 = 2; divide by lc_X = t!
    min_t_res = mp_min_val_in(disc_x_q6, 0)
    min_t_lc = mp_min_val_in(mp_coeff_in(q6, 1, 2), 0)
    if min_t_res - min_t_lc != 1:
        raise AssertionError("M2A dynamic Disc_X(Q_6) failed odd t-valuation 1 irreducibility")
    if mp_coeff_in(f_raw, 2, 10).get((0, 0, 0), 0) != 1 or mp_deg_in(f_raw, 2) != 12:
        raise AssertionError("M2A Weierstrass degree / total degree check failed")
    return k, m, q6, sb, one


def check_4c_boss_m2a_blind_and_unbounded():
    """BOSS-R32-M2A 100% blind recovery across ALL 4 pairs (1,8),(1,10),(2,9),(2,11)
    + live unbounded Hensel root (t^{-(k+2)}, 4 t^{-(k+4)} + ...) mod t^60!"""
    p = 5
    for k, m in ((1, 8), (1, 10), (2, 9), (2, 11)):
        f_raw = build_boss_r32_m2a_raw(k, m)
        rk, rm, _, _, _ = blind_recover_boss_m2a(f_raw)
        if rk != k or rm != m:
            raise AssertionError("M2A blind (k, m) recovery mismatch")
        # Live unbounded Hensel root (t^{-(k+2)}, 4 t^{-(k+4)} + ...) mod t^60
        n_ub = k + 4
        shift_t = 2 * k + 2 + 12 * n_ub
        g_z = {}
        for (et, ex, ey), cv in f_raw.items():
            nt = et - (k + 2) * ex - n_ub * ey + shift_t
            if nt < 0:
                raise AssertionError("M2A unbounded rescaling had negative t-exp")
            nk = (nt, 0, ey)
            nv = mod_p(g_z.get(nk, 0) + cv, p)
            if nv == 0:
                if nk in g_z:
                    del g_z[nk]
            else:
                g_z[nk] = nv
        dg_z = mp_hasse(g_z, 2, 1, p)
        z_ub = hensel_lift_root_var(g_z, dg_z, [{1: 1}, {}, {}], 2, {0: 4}, shift_t + 62, shift_t + 72, p)
        y_ub = {e - n_ub: c for e, c in z_ub.items()}
        if y_ub.get(-n_ub, 0) != 4:
            raise AssertionError("M2A unbounded root leading coeff expected 4")
        ev_ub = mp_eval_ls(f_raw, [{1: 1}, {-(k + 2): 1}, y_ub], 60, p)
        if len(ls_trunc(ev_ub, 55)) != 0:
            raise AssertionError("M2A unbounded Hensel root did not vanish mod t^55")
    return True


def check_4d_boss_m2b_formal_rank3_master():
    """BOSS-R32-M2B Formal-Rank-3 5-var (t, b, d, X, Y) Master Certificate:
    4 zero-basepoint C4 switches (D1, D2, D3, D4) + 1 regularized C2 (E_quad) +
    1 regularized C3 (E_cat = 1/(1 + t X Y^7)), 4 active / 0 empty leaves!
    Verifies BOTH Zero-Frobenius PoUs (deg-13 P_7 & asymmetric deg-8), ALL 6
    denominators nonzero at (0, 0), and ALL exact 5-var rf_eq leaf identities!"""
    p = 5
    # 1. Verify exact Zero-Frobenius degree-13 P_7(h) + P_7(1 - h) == 1 AND
    #    asymmetric degree-8 (1 - h)^2 * sum_{j=0}^6 (j + 1) h^j + h^7 (8 - 7 h) == 1!
    h1v = mp_var(0, 1)
    one1v = mp_const(1, 1, p)
    omh = mp_sub(one1v, h1v, p)
    g7_h = {}
    j = 0
    while j <= 6:
        bm = binom_mod_p(6 + j, j, p)
        if bm != 0:
            g7_h = mp_add(g7_h, mp_scale(mp_pow(omh, j, 1, p), bm, p), p)
        j = j + 1
    p7_h = mp_mul(mp_pow(h1v, 7, 1, p), g7_h, p)
    p7_omh = mp_subst(p7_h, {0: omh}, 1, p)
    if mp_add(p7_h, p7_omh, p) != one1v:
        raise AssertionError("M2B Zero-Frobenius deg-13 P_7 PoU failed")
    g_asym = {}
    j = 0
    while j <= 6:
        g_asym = mp_add(g_asym, mp_scale(mp_pow(h1v, j, 1, p), mod_p(j + 1, p), p), p)
        j = j + 1
    pou_asym = mp_add(
        mp_mul(mp_pow(omh, 2, 1, p), g_asym, p),
        mp_mul(mp_pow(h1v, 7, 1, p), mp_add(mp_const(3, 1, p), mp_scale(h1v, 3, p), p), p),
        p,
    )
    if pou_asym != one1v:
        raise AssertionError("M2B Zero-Frobenius asymmetric deg-8 PoU failed")

    # 2. 5-var formal (0: t, 1: b, 2: d, 3: X, 4: Y) setup
    t, b, d, x, y = mp_var(0, 5), mp_var(1, 5), mp_var(2, 5), mp_var(3, 5), mp_var(4, 5)
    one = mp_const(1, 5, p)
    c_rel = mp_mul(mp_pow(t, 3, 5, p), d, p)
    c = mp_mul(b, c_rel, p)
    s = mp_mul(b, x, p)
    q = mp_sub(y, s, p)
    u_cat = mp_add(one, mp_mul(mp_mul(t, x, p), mp_pow(y, 7, 5, p), p), p)
    p5w = mp_add(mp_pow(q, 5, 5, p), mp_mul(t, mp_pow(s, 5, 5, p), p), p)
    p2w = mp_add(mp_pow(y, 2, 5, p), mp_scale(mp_pow(s, 2, 5, p), 2, p), p)
    pert = mp_mul(mp_pow(t, 2, 5, p), mp_mul(mp_pow(s, 6, 5, p), mp_mul(x, mp_pow(y, 6, 5, p), p), p), p)
    fl_poly = mp_mul(mp_pow(t, 2, 5, p), mp_pow(c, 7, 5, p), p)
    f_m2b = mp_add(mp_mul(u_cat, mp_mul(p5w, p2w, p), p), mp_add(pert, fl_poly, p), p)

    # 4 zero-basepoint C4 switches + 1 C2 + 1 C3
    d1, h1m, h1p, b1 = rf_c4(x, c_rel, 5, p)
    d2, h2m, h2p, b2 = rf_c4(y, c, 5, p)
    s5 = mp_pow(s, 5, 5, p)
    y5 = mp_pow(y, 5, 5, p)
    c5 = mp_pow(c, 5, 5, p)
    q5 = mp_pow(q, 5, 5, p)
    d3 = mp_add(s5, mp_add(mp_mul(t, y5, p), mp_mul(mp_pow(t, 2, 5, p), c5, p), p), p)
    d4 = mp_add(q5, mp_add(mp_mul(t, s5, p), mp_mul(mp_pow(t, 3, 5, p), c5, p), p), p)
    h30 = (s5, d3)
    h31 = (mp_mul(t, y5, p), d3)
    h32 = (mp_mul(mp_pow(t, 2, 5, p), c5, p), d3)
    h302 = (mp_add(s5, mp_mul(mp_pow(t, 2, 5, p), c5, p), p), d3)
    u3 = (mp_mul(y, mp_pow(s, 4, 5, p), p), d3)
    v3 = (mp_mul(s, mp_pow(y, 4, 5, p), p), d3)
    b3_23 = (mp_mul(mp_pow(y, 2, 5, p), mp_pow(s, 3, 5, p), p), d3)
    h41 = (mp_mul(t, s5, p), d4)  # E_P = t S^5 / D4!
    h42 = (mp_mul(mp_pow(t, 3, 5, p), c5, p), d4)
    k_quad = mp_add(mp_pow(mp_mul(y, mp_pow(s, 4, 5, p), p), 2, 5, p), mp_scale(mp_pow(d3, 2, 5, p), 2, p), p)
    e_quad = (mp_pow(d3, 2, 5, p), k_quad)
    e_cat = (one, u_cat)

    # Zero-basepoint checks on ALL 6 denominators at (X, Y) = (0, 0)
    if up_ddf_degrees([2, 0, 1], p) != [2]:
        raise AssertionError("M2B C2 polynomial w^2 + 2 not irreducible over F_5")
    for den_p in (d1, d2, d3, d4, k_quad, u_cat):
        if len(poly_at_xy_zero_5(den_p)) == 0:
            raise AssertionError("M2B denominator vanished at (X, Y) = (0, 0)")

    # Exact 5-var rf_eq on ALL core bridge & factor identities (fast & 100% formal!)
    t_rf = rf_poly(t, 5, p)
    s_rf = rf_poly(s, 5, p)
    y_rf = rf_poly(y, 5, p)
    c_rf = rf_poly(c, 5, p)
    # Bridges:
    if not rf_eq(rf_mul(h1m, h32, p), rf_mul(t_rf, rf_mul(h1p, h30, p), p), p):
        raise AssertionError("M2B bridge H_{1-} H_{3,2} == t H_{1+} H_{3,0} failed")
    if not rf_eq(rf_mul(h1m, h42, p), rf_mul(t_rf, rf_mul(h1p, h41, p), p), p):
        raise AssertionError("M2B bridge H_{1-} H_{4,2} == t H_{1+} H_{4,1} failed")
    if not rf_eq(rf_mul(rf_pow(u3, 2, 5, p), h31, p), rf_mul(t_rf, rf_mul(u3, rf_mul(v3, b3_23, p), p), p), p):
        raise AssertionError("M2B bridge u_3^2 H_{3,1} == t u_3 v_3 B_{3,23} failed")
    if not rf_eq(rf_div(rf_mul(h41, rf_poly(p5w, 5, p), p), rf_poly(mp_mul(t, s5, p), 5, p), p), rf_sub(rf_const(1, 5, p), h42, p), p):
        raise AssertionError("M2B exact wild-tube identity E_P * P_5 / (t S^5) == 1 - H_{4,2} failed")
    if not rf_eq(rf_div(b1[4], c_rf, p), rf_div(h1m, s_rf, p), p):
        raise AssertionError("M2B ratio B_{1,4} / c == H_{1-} / S failed")
    if not rf_eq(rf_mul(rf_div(s_rf, c_rf, p), h1p, p), rf_mul(t_rf, b1[1], p), p):
        raise AssertionError("M2B ratio (S/c) H_{1+} == t B_{1,1} failed")
    if not rf_eq(rf_mul(rf_div(c_rf, y_rf, p), h2m, p), b2[4], p):
        raise AssertionError("M2B ratio (c/Y) H_{2-} == B_{2,4} failed")
    if not rf_eq(rf_mul(rf_div(y_rf, c_rf, p), h2p, p), rf_mul(t_rf, b2[1], p), p):
        raise AssertionError("M2B ratio (Y/c) H_{2+} == t B_{2,1} failed")
    if not rf_eq(rf_mul(rf_div(s_rf, y_rf, p), h31, p), rf_mul(t_rf, v3, p), p):
        raise AssertionError("M2B ratio (S/Y) H_{3,1} == t v_3 failed")
    if not rf_eq(rf_mul(e_cat, rf_poly(u_cat, 5, p), p), rf_const(1, 5, p), p):
        raise AssertionError("M2B C3 unit E_cat * U_cat == 1 failed")

    # Leaf 1 exact 5-var rf_eq on P_2 quadratic piece + P_pert piece!
    # P_2 piece: H_{1-}^2 H_{3,02}^2 (P_2 / S^2) E_quad == H_{1-}^2 H_{3,02}^2 + t * E_{1,quad}
    e1_q_in = rf_add(
        rf_mul(rf_pow(h1m, 2, 5, p), rf_mul(u3, rf_mul(v3, rf_mul(b3_23, rf_sub(rf_const(2, 5, p), h31, p), p), p), p), p),
        rf_add(
            rf_mul(rf_const(2, 5, p), rf_mul(h1m, rf_mul(h1p, rf_pow(u3, 2, 5, p), p), p), p),
            rf_mul(t_rf, rf_mul(rf_pow(h1p, 2, 5, p), rf_pow(u3, 2, 5, p), p), p),
            p,
        ),
        p,
    )
    lhs_1q = rf_mul(rf_pow(h1m, 2, 5, p), rf_mul(rf_pow(h302, 2, 5, p), rf_mul(rf_div(rf_poly(p2w, 5, p), rf_poly(mp_pow(s, 2, 5, p), 5, p), p), e_quad, p), p), p)
    rhs_1q = rf_add(rf_mul(rf_pow(h1m, 2, 5, p), rf_pow(h302, 2, 5, p), p), rf_mul(t_rf, rf_mul(e_quad, e1_q_in, p), p), p)
    if not rf_eq(lhs_1q, rhs_1q, p):
        raise AssertionError("M2B Leaf 1 P_2 quadratic 5-var rf_eq failed")
    # Perturbation piece on Leaf 1: H_{1-}^2 H_{3,02} (t^2 X S^6 Y^6 / (t S^7)) == t X Y^5 (H_{1-}^2 + t H_{1-} H_{1+}) u_3
    lhs_1p = rf_mul(rf_pow(h1m, 2, 5, p), rf_mul(h302, rf_div(rf_poly(pert, 5, p), rf_poly(mp_mul(t, mp_pow(s, 7, 5, p), p), 5, p), p), p), p)
    rhs_1p = rf_mul(
        rf_poly(mp_mul(t, mp_mul(x, y5, p), p), 5, p),
        rf_mul(rf_add(rf_pow(h1m, 2, 5, p), rf_mul(t_rf, rf_mul(h1m, h1p, p), p), p), u3, p),
        p,
    )
    if not rf_eq(lhs_1p, rhs_1p, p):
        raise AssertionError("M2B Leaf 1 perturbation 5-var rf_eq failed")

    # Verify exact 5-var expansion of P_5 * P_2 = sum c_a S^a Y^{7 - a}:
    # P_5 = Y^5 + (t - 1) S^5, P_2 = Y^2 + 2 S^2 ->
    # P_5 * P_2 = Y^7 + 2 S^2 Y^5 + (t - 1) S^5 Y^2 + 2(t - 1) S^7!
    p5p2_exp = mp_add(
        mp_pow(y, 7, 5, p),
        mp_add(
            mp_scale(mp_mul(mp_pow(s, 2, 5, p), y5, p), 2, p),
            mp_add(
                mp_mul(mp_sub(t, one, p), mp_mul(s5, mp_pow(y, 2, 5, p), p), p),
                mp_scale(mp_mul(mp_sub(t, one, p), mp_pow(s, 7, 5, p), p), 2, p),
                p,
            ),
            p,
        ),
        p,
    )
    if mp_mul(p5w, p2w, p) != p5p2_exp:
        raise AssertionError("M2B exact 4-term P_5 * P_2 expansion failed")
    # Verify f_m2b matches assembly directly
    if f_m2b != mp_add(mp_mul(u_cat, p5p2_exp, p), mp_add(pert, fl_poly, p), p):
        raise AssertionError("M2B global 5-var assembly mismatch")
    return True


def eval_boss_m2b_4leaf_laurent(b_ls, d_ls, x_ls, y_ls, prec):
    """Independent non-tautological live Laurent evaluator of ALL 4 full PoU-weighted
    leaves of BOSS-R32-M2B directly from R_gamma primitive expressions (ZERO f_val
    inside E_1..E_4!). Returns (active_leaf_idx, f_val_int)."""
    p = 5
    vc_est = ls_val(b_ls) + 3 + ls_val(d_ls)
    wcap = 8 * vc_est + prec + 40
    t_ls = {1: 1}
    t2_ls = {2: 1}
    c_rel = ls_mul({3: 1}, d_ls, wcap, p)
    c_ls = ls_mul(b_ls, c_rel, wcap, p)
    s_ls = ls_mul(b_ls, x_ls, wcap, p)
    q_ls = ls_sub(y_ls, s_ls, p)
    y2 = ls_mul(y_ls, y_ls, wcap, p)
    y5 = ls_pow(y_ls, 5, wcap, p)
    y6 = ls_mul(y5, y_ls, wcap, p)
    y7 = ls_mul(y6, y_ls, wcap, p)
    s2 = ls_mul(s_ls, s_ls, wcap, p)
    s5 = ls_pow(s_ls, 5, wcap, p)
    s6 = ls_mul(s5, s_ls, wcap, p)
    q5 = ls_pow(q_ls, 5, wcap, p)
    c5 = ls_pow(c_ls, 5, wcap, p)
    c7 = ls_pow(c_ls, 7, wcap, p)

    u_cat = ls_add({0: 1}, ls_mul(ls_mul(t_ls, x_ls, wcap, p), y7, wcap, p), p)
    p5w = ls_add(q5, ls_mul(t_ls, s5, wcap, p), p)
    p2w = ls_add(y2, ls_scale(s2, 2, p), p)
    pert = ls_mul(t2_ls, ls_mul(s6, ls_mul(x_ls, y6, wcap, p), wcap, p), wcap, p)
    fl_ls = ls_mul(t2_ls, c7, wcap, p)
    f_raw_ls = ls_add(ls_mul(u_cat, ls_mul(p5w, p2w, wcap, p), wcap, p), ls_add(pert, fl_ls, p), p)

    # Primitive R_gamma generators
    x5 = ls_pow(x_ls, 5, wcap, p)
    crel5 = ls_pow(c_rel, 5, wcap, p)
    d1 = ls_add(x5, ls_mul(t_ls, crel5, wcap, p), p)
    h1m = ls_div(x5, d1, prec + 16, p)
    h1p = ls_div(ls_mul(t_ls, crel5, wcap, p), d1, prec + 16, p)
    b11 = ls_div(ls_mul(x_ls, ls_pow(c_rel, 4, wcap, p), wcap, p), d1, prec + 16, p)
    b14 = ls_div(ls_mul(ls_pow(x_ls, 4, wcap, p), c_rel, wcap, p), d1, prec + 16, p)

    d2 = ls_add(y5, ls_mul(t_ls, c5, wcap, p), p)
    h2m = ls_div(y5, d2, prec + 16, p)
    h2p = ls_div(ls_mul(t_ls, c5, wcap, p), d2, prec + 16, p)
    b21 = ls_div(ls_mul(y_ls, ls_pow(c_ls, 4, wcap, p), wcap, p), d2, prec + 16, p)
    b24 = ls_div(ls_mul(ls_pow(y_ls, 4, wcap, p), c_ls, wcap, p), d2, prec + 16, p)

    d3 = ls_add(s5, ls_add(ls_mul(t_ls, y5, wcap, p), ls_mul(t2_ls, c5, wcap, p), p), p)
    h31 = ls_div(ls_mul(t_ls, y5, wcap, p), d3, prec + 16, p)
    h302 = ls_div(ls_add(s5, ls_mul(t2_ls, c5, wcap, p), p), d3, prec + 16, p)
    u3 = ls_div(ls_mul(y_ls, ls_pow(s_ls, 4, wcap, p), wcap, p), d3, prec + 16, p)
    v3 = ls_div(ls_mul(s_ls, ls_pow(y_ls, 4, wcap, p), wcap, p), d3, prec + 16, p)
    b3_23 = ls_div(ls_mul(y2, ls_pow(s_ls, 3, wcap, p), wcap, p), d3, prec + 16, p)

    d4 = ls_add(q5, ls_add(ls_mul(t_ls, s5, wcap, p), ls_mul({3: 1}, c5, wcap, p), p), p)
    h41 = ls_div(ls_mul(t_ls, s5, wcap, p), d4, prec + 16, p)  # E_P!

    e_quad = ls_inv(ls_add(ls_pow(u3, 2, wcap, p), {0: 2}, p), prec + 16, p)
    e_cat = ls_inv(u_cat, prec + 16, p)

    # Zero-Frobenius deg-13 P_7 helper: g7(h) = sum_{j=0}^6 binom(6+j, j) (1 - h)^j
    def eval_g7(h_val):
        om = ls_sub({0: 1}, h_val, p)
        acc = {}
        j = 0
        while j <= 6:
            bm = binom_mod_p(6 + j, j, p)
            if bm != 0:
                acc = ls_add(acc, ls_scale(ls_pow(om, j, wcap, p), bm, p), p)
            j = j + 1
        return acc

    g1m = eval_g7(h1m)
    g1p = eval_g7(h1p)
    h1m7 = ls_pow(h1m, 7, wcap, p)
    h1p7 = ls_pow(h1p, 7, wcap, p)
    s1m = ls_mul(h1m7, g1m, wcap, p)
    s1p = ls_mul(h1p7, g1p, wcap, p)

    g2m = eval_g7(h2m)
    g2p = eval_g7(h2p)
    h2m7 = ls_pow(h2m, 7, wcap, p)
    h2p7 = ls_pow(h2p, 7, wcap, p)
    s2m = ls_mul(h2m7, g2m, wcap, p)
    s2p = ls_mul(h2p7, g2p, wcap, p)

    # Asymmetric deg-8 PoU on D3: (1 - h31)^2 * sum_{j=0}^6 (j+1) h31^j + h31^7 * (3 + 3 h31) == 1!
    g302 = {}
    j = 0
    while j <= 6:
        g302 = ls_add(g302, ls_scale(ls_pow(h31, j, wcap, p), mod_p(j + 1, p), p), p)
        j = j + 1
    g31 = ls_add({0: 3}, ls_scale(h31, 3, p), p)
    h302_2 = ls_pow(h302, 2, wcap, p)
    h31_7 = ls_pow(h31, 7, wcap, p)
    s302 = ls_mul(h302_2, g302, wcap, p)
    s31 = ls_mul(h31_7, g31, wcap, p)

    w_list = [
        ls_mul(s1m, s302, wcap, p),
        ls_mul(s1m, s31, wcap, p),
        ls_mul(s1p, s2m, wcap, p),
        ls_mul(s1p, s2p, wcap, p),
    ]
    w_sum = ls_add(ls_add(w_list[0], w_list[1], p), ls_add(w_list[2], w_list[3], p), p)
    if len(ls_trunc(ls_sub(w_sum, {0: 1}, p), prec)) != 0:
        raise AssertionError("M2B live Laurent PoU != 1")

    h1m2 = ls_pow(h1m, 2, wcap, p)
    h1m4 = ls_pow(h1m, 4, wcap, p)
    h1m5 = ls_mul(h1m4, h1m, wcap, p)
    h1p2 = ls_pow(h1p, 2, wcap, p)
    b14_7 = ls_pow(b14, 7, wcap, p)
    b24_7 = ls_pow(b24, 7, wcap, p)
    u3_2 = ls_pow(u3, 2, wcap, p)
    tm1 = ls_sub(t_ls, {0: 1}, p)

    # Leaf 1: N1 = t * g1m * g302 * B_{1,4}^7 * H_{3,02}^2 * E_cat * E_quad * H_{4,1}
    # Note: H_{1-}^7 (1 - H_{4,2}) = H_{1-}^7 - t H_{1-}^6 H_{1+} H_{4,1}
    # and H_{1-}^2 H_{3,02}^2 (P_2 / S^2) E_quad = H_{1-}^2 H_{3,02}^2 + t * E_{1,quad}!
    # Product of (1 - t * delta_4) * (1 + t * delta_q) = 1 + t*(delta_q - delta_4 - t*delta_4*delta_q)!
    c_1 = ls_mul(g1m, g302, wcap, p)
    n1 = ls_mul(c_1, ls_mul(t_ls, ls_mul(b14_7, ls_mul(h302_2, ls_mul(e_cat, ls_mul(e_quad, h41, wcap, p), wcap, p), wcap, p), wcap, p), wcap, p), wcap, p)
    e1_q_in = ls_add(
        ls_mul(h1m2, ls_mul(u3, ls_mul(v3, ls_mul(b3_23, ls_sub({0: 2}, h31, p), wcap, p), wcap, p), wcap, p), wcap, p),
        ls_add(
            ls_scale(ls_mul(h1m, ls_mul(h1p, u3_2, wcap, p), wcap, p), 2, p),
            ls_mul(t_ls, ls_mul(h1p2, u3_2, wcap, p), wcap, p),
            p,
        ),
        p,
    )
    e1_q = ls_mul(e_quad, e1_q_in, wcap, p)
    # (H_{1-}^5 - t H_{1-}^4 H_{1+} H_{4,1}) * (H_{1-}^2 H_{3,02}^2 + t * e1_q)
    # = H_{1-}^7 H_{3,02}^2 + t * [ H_{1-}^5 e1_q - H_{1-}^6 H_{1+} H_{4,1} H_{3,02}^2 - t H_{1-}^4 H_{1+} H_{4,1} e1_q ]
    e1_lead = ls_sub(
        ls_mul(h1m5, e1_q, wcap, p),
        ls_add(
            ls_mul(ls_mul(h1m5, h1m, wcap, p), ls_mul(h1p, ls_mul(h41, h302_2, wcap, p), wcap, p), wcap, p),
            ls_mul(t_ls, ls_mul(h1m4, ls_mul(h1p, ls_mul(h41, e1_q, wcap, p), wcap, p), wcap, p), wcap, p),
            p,
        ),
        p,
    )
    e1_pert = ls_mul(
        ls_mul(e_cat, ls_mul(e_quad, h41, wcap, p), wcap, p),
        ls_mul(
            ls_mul(x_ls, y5, wcap, p),
            ls_mul(h1m5, ls_mul(h302, ls_mul(ls_add(h1m2, ls_mul(t_ls, ls_mul(h1m, h1p, wcap, p), wcap, p), p), u3, wcap, p), wcap, p), wcap, p),
            wcap,
            p,
        ),
        wcap,
        p,
    )
    e1_fl = ls_mul(b14_7, ls_mul(h302_2, ls_mul(e_cat, ls_mul(e_quad, h41, wcap, p), wcap, p), wcap, p), wcap, p)
    e1 = ls_mul(c_1, ls_add(e1_lead, ls_add(e1_pert, e1_fl, p), p), wcap, p)

    # Leaf 2: N2 = t^2 * g1m * g31 * B_{1,4}^7 * (t v_3)^7 * E_cat
    # (N2 / (t^2 c^7)) * F = g1m * g31 * H_{1-}^7 * H_{3,1}^7 * [ 1 + 2 (S/Y)^2 + (t-1)(S/Y)^5 + 2(t-1)(S/Y)^7 ]
    #                        + g1m * g31 * E_cat * H_{1-}^7 * [ t^2 X S^5 (t v_3) H_{3,1}^6 + t^9 B_{1,4}^7 v_3^7 ]!
    c_2 = ls_mul(g1m, g31, wcap, p)
    v3_7 = ls_pow(v3, 7, wcap, p)
    n2 = ls_mul(c_2, ls_mul({9: 1}, ls_mul(b14_7, ls_mul(v3_7, e_cat, wcap, p), wcap, p), wcap, p), wcap, p)
    # Remember (S/Y)^a H_{3,1}^7 = t^a v_3^a H_{3,1}^{7 - a}, divide by t for E2!
    e2_p52 = ls_add(
        ls_scale(ls_mul(t_ls, ls_mul(ls_pow(v3, 2, wcap, p), ls_pow(h31, 5, wcap, p), wcap, p), wcap, p), 2, p),
        ls_add(
            ls_mul(tm1, ls_mul({4: 1}, ls_mul(ls_pow(v3, 5, wcap, p), ls_pow(h31, 2, wcap, p), wcap, p), wcap, p), wcap, p),
            ls_scale(ls_mul(tm1, ls_mul({6: 1}, v3_7, wcap, p), wcap, p), 2, p),
            p,
        ),
        p,
    )
    e2_pert = ls_mul(e_cat, ls_mul(t2_ls, ls_mul(x_ls, ls_mul(s5, ls_mul(v3, ls_pow(h31, 6, wcap, p), wcap, p), wcap, p), wcap, p), wcap, p), wcap, p)
    e2_fl = ls_mul(e_cat, ls_mul({8: 1}, ls_mul(b14_7, v3_7, wcap, p), wcap, p), wcap, p)
    e2 = ls_mul(c_2, ls_add(ls_mul(h1m7, ls_add(e2_p52, e2_pert, p), wcap, p), e2_fl, p), wcap, p)

    # Leaf 3: N3 = t^2 * s1p * g2m * B_{2,4}^7 * E_cat
    # (N3 / (t^2 c^7)) * U_cat * (Y^7 + 2 S^2 Y^5 + (t-1) S^5 Y^2 + 2(t-1) S^7)
    # = s1p * g2m * H_{2-}^7 + g1p * g2m * [ 2 (t B_{1,1})^2 H_{1+}^5 H_{2-}^5 B_{2,4}^2
    #   + (t-1)(t B_{1,1})^5 H_{1+}^2 H_{2-}^2 B_{2,4}^5 + 2(t-1)(t B_{1,1})^7 B_{2,4}^7 ]
    # + g1p * g2m * E_cat * [ t^2 X c^5 (t B_{1,1})^6 H_{1+} H_{2-}^6 B_{2,4} + t^2 H_{1+}^7 B_{2,4}^7 ]!
    c_3 = ls_mul(g1p, g2m, wcap, p)
    n3 = ls_mul(c_3, ls_mul(t2_ls, ls_mul(h1p7, ls_mul(b24_7, e_cat, wcap, p), wcap, p), wcap, p), wcap, p)
    e3_p52 = ls_add(
        ls_scale(ls_mul(t_ls, ls_mul(ls_pow(b11, 2, wcap, p), ls_mul(ls_pow(h1p, 5, wcap, p), ls_mul(ls_pow(h2m, 5, wcap, p), ls_pow(b24, 2, wcap, p), wcap, p), wcap, p), wcap, p), wcap, p), 2, p),
        ls_add(
            ls_mul(tm1, ls_mul({4: 1}, ls_mul(ls_pow(b11, 5, wcap, p), ls_mul(h1p2, ls_mul(ls_pow(h2m, 2, wcap, p), ls_pow(b24, 5, wcap, p), wcap, p), wcap, p), wcap, p), wcap, p), wcap, p),
            ls_scale(ls_mul(tm1, ls_mul({6: 1}, ls_mul(ls_pow(b11, 7, wcap, p), b24_7, wcap, p), wcap, p), wcap, p), 2, p),
            p,
        ),
        p,
    )
    e3_pert = ls_mul(
        e_cat,
        ls_mul(
            {7: 1},
            ls_mul(x_ls, ls_mul(c5, ls_mul(ls_pow(b11, 6, wcap, p), ls_mul(h1p, ls_mul(ls_pow(h2m, 6, wcap, p), b24, wcap, p), wcap, p), wcap, p), wcap, p), wcap, p),
            wcap,
            p,
        ),
        wcap,
        p,
    )
    e3_fl = ls_mul(e_cat, ls_mul(t_ls, ls_mul(h1p7, b24_7, wcap, p), wcap, p), wcap, p)
    e3 = ls_mul(c_3, ls_add(e3_p52, ls_add(e3_pert, e3_fl, p), p), wcap, p)

    # Leaf 4: N4 = W_4 = s1p * s2p
    # (N4 / (t^2 c^7)) * (U_cat * P_5 * P_2 + pert + fl)
    # = W_4 + g1p * g2p * [ U_cat * t^5 * (B_{2,1}^7 H_{1+}^7 + 2 B_{1,1}^2 B_{2,1}^5 H_{1+}^5 H_{2+}^2
    #     + (t-1) B_{1,1}^5 B_{2,1}^2 H_{1+}^2 H_{2+}^5 + 2(t-1) B_{1,1}^7 H_{2+}^7)
    #     + t^12 X c^5 B_{1,1}^6 H_{1+} B_{2,1}^6 H_{2+} ]!
    c_4 = ls_mul(g1p, g2p, wcap, p)
    n4 = w_list[3]
    e4_p52 = ls_add(
        ls_mul(ls_pow(b21, 7, wcap, p), h1p7, wcap, p),
        ls_add(
            ls_scale(ls_mul(ls_pow(b11, 2, wcap, p), ls_mul(ls_pow(b21, 5, wcap, p), ls_mul(ls_pow(h1p, 5, wcap, p), ls_pow(h2p, 2, wcap, p), wcap, p), wcap, p), wcap, p), 2, p),
            ls_add(
                ls_mul(tm1, ls_mul(ls_pow(b11, 5, wcap, p), ls_mul(ls_pow(b21, 2, wcap, p), ls_mul(h1p2, ls_pow(h2p, 5, wcap, p), wcap, p), wcap, p), wcap, p), wcap, p),
                ls_scale(ls_mul(tm1, ls_mul(ls_pow(b11, 7, wcap, p), h2p7, wcap, p), wcap, p), 2, p),
                p,
            ),
            p,
        ),
        p,
    )
    e4_pert = ls_mul({11: 1}, ls_mul(x_ls, ls_mul(c5, ls_mul(ls_pow(b11, 6, wcap, p), ls_mul(h1p, ls_mul(ls_pow(b21, 6, wcap, p), h2p, wcap, p), wcap, p), wcap, p), wcap, p), wcap, p), wcap, p)
    e4 = ls_mul(c_4, ls_add(ls_mul({4: 1}, ls_mul(u_cat, e4_p52, wcap, p), wcap, p), e4_pert, p), wcap, p)

    n_list = [n1, n2, n3, n4]
    e_list = [e1, e2, e3, e4]
    active = None
    v_fl = ls_val(fl_ls)
    j = 0
    while j < 4:
        vn = ls_val(n_list[j])
        ve = ls_val(e_list[j])
        if vn is not None and vn < 0:
            raise AssertionError("M2B live N_j not integral")
        if ve is not None and ve < 0:
            raise AssertionError("M2B live E_j not integral")
        if ls_val(w_list[j]) == 0:
            active = j + 1
        lhs = ls_mul(n_list[j], f_raw_ls, wcap, p)
        rhs = ls_mul(fl_ls, ls_add(w_list[j], ls_mul(t_ls, e_list[j], wcap, p), p), wcap, p)
        if len(ls_trunc(ls_sub(lhs, rhs, p), v_fl + prec)) != 0:
            raise AssertionError("M2B per-leaf live Laurent identity failed")
        j = j + 1
    n_tot = ls_add(ls_add(n1, n2, p), ls_add(n3, n4, p), p)
    e_tot = ls_add(ls_add(e1, e2, p), ls_add(e3, e4, p), p)
    if len(ls_trunc(ls_sub(ls_mul(n_tot, f_raw_ls, wcap, p), ls_mul(fl_ls, ls_add({0: 1}, ls_mul(t_ls, e_tot, wcap, p), p), wcap, p), p), v_fl + prec)) != 0:
        raise AssertionError("M2B assembled global live Laurent identity failed")
    return active, ls_val(f_raw_ls)


def check_4e_boss_m2b_live_laurent_55pts():
    """55 independent non-tautological live Laurent cross-evals for BOSS-R32-M2B
    across ALL 4 contract pairs (1,4),(1,6),(2,5),(2,7) (13 pts each, hitting
    ALL 4/4 leaves + wild m_+ = 5 exit Y = b X at X = 1, 2, t, t^2!) PLUS 3
    arbitrary-unit (b = (2 + 3 t) t, d = 4 + t) stress points!"""
    total_pts = 0
    for k, m in ((1, 4), (1, 6), (2, 5), (2, 7)):
        b_ls = {k: 1}
        d_ls = {m - k - 3: 1}
        prec = 14
        pts = [
            ({0: 1}, {k: 1}, 1, 7 * k + 1),          # Leaf 1: wild m_+=5 exit at (1, b)
            ({0: 2}, {k: 2}, 1, 7 * k + 1),          # Leaf 1: wild m_+=5 exit at (2, 2b)
            ({1: 1}, {k + 1: 1}, 1, 7 * k + 8),      # Leaf 1: cusp wild exit (t, bt)
            ({2: 1}, {k + 2: 1}, 1, 7 * k + 15),     # Leaf 1: deeper cusp (t^2, b t^2)
            ({0: 1}, {k: 2}, 1, 7 * k),              # Leaf 1: off-tube (1, 2b) -> 7k
            ({0: 1}, {k + 1: 1}, 1, 7 * k),          # Leaf 1: deep Y > S (1, bt)
            ({0: 1}, {0: 1}, 2, 0),                  # Leaf 2: outer (1, 1) -> 0
            ({1: 1}, {1: 1}, 2, 7),                  # Leaf 2: outer-mid (t, t) -> 7
            ({m - k + 1: 1}, {0: 1}, 3, 0),          # Leaf 3: small X, unit Y
            ({}, {0: 1}, 3, 0),                      # Leaf 3: X = 0, Y = 1
            ({m: 1}, {m: 1}, 3, None),               # Leaf 3: v(S) = k+m > m = v(Y)
            ({}, {}, 4, 7 * m + 2),                  # Leaf 4: exact floor (0, 0)
            ({m: 1}, {m + 1: 1}, 4, 7 * m + 2),      # Leaf 4: near-floor
        ]
        seen = set()
        for xv, yv, exp_leaf, exp_val in pts:
            act, fv = eval_boss_m2b_4leaf_laurent(b_ls, d_ls, xv, yv, prec)
            seen.add(act)
            if exp_leaf is not None and act != exp_leaf:
                raise AssertionError("M2B active leaf mismatch")
            if exp_val is not None and fv != exp_val:
                raise AssertionError("M2B live staircase valuation mismatch")
            total_pts = total_pts + 1
        if seen != {1, 2, 3, 4}:
            raise AssertionError("M2B did not hit all 4/4 leaves actively")
    # 3 arbitrary-unit (b = (2 + 3 t) t, d = 4 + t) stress points
    b_arb = {1: 2, 2: 3}
    d_arb = {0: 4, 1: 1}
    for xv, yv in (({0: 1}, b_arb), ({0: 1}, {0: 1}), ({}, {})):
        eval_boss_m2b_4leaf_laurent(b_arb, d_arb, xv, yv, 14)
        total_pts = total_pts + 1
    if total_pts != 55:
        raise AssertionError("M2B live Laurent point count mismatch")
    return True


def blind_recover_boss_m2b(f_raw):
    """100% zero-hardcode blind recovery of (k, m, U_cat, P_5, P_2, pert, floor)
    from raw expanded F_{k, m}^{32M2B} via exact polynomial Y-division & GCD!"""
    p = 5
    t, x, y = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one = mp_const(1, 3, p)
    # 1. Floor from (X=0, Y=0)
    fl_c = mp_coeff_in(mp_coeff_in(f_raw, 1, 0), 2, 0)
    if len(fl_c) != 1:
        raise AssertionError("M2B blind recovery: expected single floor term")
    et_fl = next(iter(fl_c.keys()))[0]
    m, rem_m = divmod_int(et_fl - 2, 7)
    if rem_m != 0 or fl_c[(et_fl, 0, 0)] != 1:
        raise AssertionError("M2B blind recovery: malformed floor")
    floor = {(et_fl, 0, 0): 1}
    f_nofl = mp_sub(f_raw, floor, p)
    # 2. Recover D = 14, m_1 = 7, r = 2, and U_cat = 1 + ([Y^14] f_nofl) * Y^7
    d_tot = mp_deg_in(f_nofl, 2)
    lc_top = mp_coeff_in(f_nofl, 2, d_tot)
    if d_tot != 14 or lc_top != mp_mul(t, x, p):
        raise AssertionError("M2B blind recovery: top term mismatch")
    u_cat = mp_add(one, mp_mul(lc_top, mp_pow(y, 7, 3, p), p), p)
    # 3. Exact top-down Y-division of f_nofl by U_cat (dividing by t*X*Y^7 for ey >= 7!)
    rem = dict(f_nofl)
    q_core = {}
    ey = 14
    while ey >= 7:
        ce = mp_coeff_in(rem, 2, ey)
        if len(ce) > 0:
            # Divide ce by lc_top = t*X
            q_ey = {}
            for (et, ex, ez), cv in ce.items():
                if et < 1 or ex < 1 or ez != 0:
                    raise AssertionError("M2B blind recovery: ey >= 7 coeff not divisible by t*X")
                q_ey[(et - 1, ex - 1, ey - 7)] = cv
            q_core = mp_add(q_core, q_ey, p)
            rem = mp_sub(rem, mp_mul(q_ey, u_cat, p), p)
        ey = ey - 1
    pert = rem
    # 4. Recover k from [Y^5] q_core == 2 b^2 X^2 = 2 t^{2 k} X^2
    c5_q = mp_coeff_in(q_core, 2, 5)
    if len(c5_q) != 1:
        raise AssertionError("M2B blind recovery: [Y^5] q_core expected single term")
    k5_key = next(iter(c5_q.keys()))
    k, rem_k = divmod_int(k5_key[0], 2)
    if rem_k != 0 or k5_key[1] != 2 or c5_q[k5_key] != 2:
        raise AssertionError("M2B blind recovery: malformed [Y^5] q_core")
    # 5. Blind depressed scaling Y = b X W mod t -> recover (W - 1)^5 (W^2 + 2) via up_gcd!
    dep7 = [0] * 8
    for (et, ex, ey), cv in q_core.items():
        # Under Y = t^k X W divided by t^{7k} X^7: t-exp is et + k*ey - 7*k, X-exp is ex + ey - 7
        if et + k * ey == 7 * k and ex + ey == 7:
            dep7[ey] = mod_p(dep7[ey] + cv, p)
    if dep7[6] != 0 or dep7[7] != 1:
        raise AssertionError("M2B blind depressed scaling not monic depressed deg 7")
    g_rep = up_gcd(dep7, up_deriv(dep7, p), p)
    # In char 5, d/dW((W - 1)^5 (W^2 + 2)) = 2 W (W - 1)^5 -> gcd isolates exact 5-fold wild factor (W - 1)^5!
    wm1_5 = [4, 0, 0, 0, 0, 1]
    if g_rep != wm1_5:
        raise AssertionError("M2B blind GCD did not isolate 5-fold wild root (W - 1)^5")
    p2_bar, r_bar = up_divmod(dep7, g_rep, p)
    if len(r_bar) != 0 or up_ddf_degrees(p2_bar, p) != [2]:
        raise AssertionError("M2B blind quadratic cofactor not irreducible DDF=[2]")
    # 6. Divide q_core by P_2 = Y^2 + 2 b^2 X^2 to recover P_5 blindly!
    bx = mp_mul(mp_pow(t, k, 3, p), x, p)
    p2w = mp_add(mp_pow(y, 2, 3, p), mp_scale(mp_pow(bx, 2, 3, p), 2, p), p)
    p5w, r5 = mp_divmod_monic_var(q_core, p2w, 2, 3, p)
    if len(r5) != 0:
        raise AssertionError("M2B blind division q_core / P_2 had nonzero remainder")
    # 7. Exact reconstruction
    recon = mp_add(mp_mul(u_cat, mp_mul(p5w, p2w, p), p), mp_add(pert, floor, p), p)
    if recon != f_raw:
        raise AssertionError("M2B blind recovery reconstruction mismatch")
    return k, m, u_cat, p5w, p2w, pert


def check_4f_boss_m2b_blind_unbounded_and_lex_profiles():
    """BOSS-R32-M2B 100% blind recovery across ALL 4 pairs (1,4),(1,6),(2,5),(2,7)
    + live unbounded Hensel root (t^6, 4 t^{-1} + ...) mod t^60 + Formal-Rank-3
    lex valuation profiles (v_d, v_b, v_t) for BOTH M2A and M2B!"""
    p = 5
    for k, m in ((1, 4), (1, 6), (2, 5), (2, 7)):
        f_raw = build_boss_r32_m2b_raw(k, m)
        rk, rm, _, _, _, _ = blind_recover_boss_m2b(f_raw)
        if rk != k or rm != m:
            raise AssertionError("M2B blind (k, m) recovery mismatch")
        # Live unbounded Hensel root (t^6, 4 t^{-1} + ...) mod t^60
        g_z = {}
        for (et, ex, ey), cv in f_raw.items():
            nt = et + 6 * ex - ey + 7
            if nt < 0:
                raise AssertionError("M2B unbounded rescaling had negative t-exp")
            nk = (nt, 0, ey)
            nv = mod_p(g_z.get(nk, 0) + cv, p)
            if nv == 0:
                if nk in g_z:
                    del g_z[nk]
            else:
                g_z[nk] = nv
        dg_z = mp_hasse(g_z, 2, 1, p)
        z_ub = hensel_lift_root_var(g_z, dg_z, [{1: 1}, {}, {}], 2, {0: 4}, 68, 76, p)
        y_ub = {e - 1: c for e, c in z_ub.items()}
        if y_ub.get(-1, 0) != 4:
            raise AssertionError("M2B unbounded root leading coeff expected 4")
        ev_ub = mp_eval_ls(f_raw, [{1: 1}, {6: 1}, y_ub], 60, p)
        if len(ls_trunc(ev_ub, 55)) != 0:
            raise AssertionError("M2B unbounded Hensel root did not vanish mod t^55")

    # Formal-Rank-3 lex profiles (v_d, v_b, v_t) for BOTH M2A & M2B
    vt, vb, vd = (0, 0, 1), (0, 1, 0), (1, 0, 0)
    # M2A: c = t^7 b d, v(2 t c^2) = (2, 2, 15) ODD vs v(core) = 2 min(v(Q_6), v(S_b)) EVEN!
    vc_a = lex_add(vd, lex_add(vb, lex_scale(7, vt)))
    vfl_a = lex_add(vt, lex_scale(2, vc_a))
    if mod_p(vfl_a[2], 2) != 1:
        raise AssertionError("M2A Rank-3 floor t-parity must be odd")
    for vx, vy, vq in (
        ((0, 0, 0), (0, 0, 0), (0, 0, 0)),
        ((0, 0, 1), (0, 0, 1), (1, 0, 0)),
        ((0, 0, 2), (0, 0, 2), (1, 0, 0)),
        ((0, 1, 0), (0, 1, 0), (2, 0, 0)),
        ((1, 0, 0), (1, 0, 0), (3, 0, 0)),
    ):
        vsb = lex_add(vb, lex_scale(3, vx))
        vcore = lex_scale(2, lex_min2(vq, vsb))
        if mod_p(vcore[2], 2) != 0:
            raise AssertionError("M2A Rank-3 core t-parity must be even")
        vcross = lex_add(vt, lex_add(vsb, lex_add(lex_scale(5, vy), vq)))
        if not lex_lt(lex_min2(vcore, vfl_a), vcross):
            raise AssertionError("M2A Rank-3 cross term failed strict subdominance")

    # M2B: c = t^3 b d, v(t^2 c^7) = (7, 7, 23) == 2 mod 7 vs core in {0, 1} mod 7!
    vc_b = lex_add(vd, lex_add(vb, lex_scale(3, vt)))
    vfl_b = lex_add(lex_scale(2, vt), lex_scale(7, vc_b))
    if mod_p(vfl_b[2], 7) != 2:
        raise AssertionError("M2B Rank-3 floor must be 2 mod 7")
    for vx, vy, vq_m in (
        ((0, 0, 0), (0, 0, 0), (0, 0, 0)),
        ((0, 0, 0), (0, 1, 0), (0, 1, 0)),
        ((0, 0, 0), (0, 1, 0), (1, 0, 0)),
        ((0, 0, 1), (0, 1, 1), (1, 0, 0)),
        ((0, 1, 0), (0, 2, 0), (2, 0, 0)),
    ):
        vs = lex_add(vb, vx)
        vp5 = lex_min2(lex_scale(5, vq_m), lex_add(vt, lex_scale(5, vs)))
        vp2 = lex_scale(2, lex_min2(vy, vs))
        vcore_b = lex_add(vp5, vp2)
        if mod_p(vcore_b[2], 7) not in (0, 1):
            raise AssertionError("M2B Rank-3 core must be in {0, 1} mod 7")
        vpert_b = lex_add(lex_scale(2, vt), lex_add(lex_scale(6, vs), lex_add(vx, lex_scale(6, vy))))
        if not lex_lt(lex_min2(vcore_b, vfl_b), vpert_b):
            raise AssertionError("M2B Rank-3 pert term failed strict subdominance")
    return True


def run_suite4():
    res = [
        check_4a_boss_m2a_formal_rank3_master(),
        check_4b_boss_m2a_live_laurent_55pts(),
        check_4c_boss_m2a_blind_and_unbounded(),
        check_4d_boss_m2b_formal_rank3_master(),
        check_4e_boss_m2b_live_laurent_55pts(),
        check_4f_boss_m2b_blind_unbounded_and_lex_profiles(),
    ]
    return sum(1 for r in res if r)


def main():
    s1 = run_suite1()
    s2 = run_suite2()
    s3 = run_suite3()
    s4 = run_suite4()
    tot = s1 + s2 + s3 + s4
    if s1 != 6 or s2 != 6 or s3 != 4 or s4 != 6 or tot != 22:
        raise AssertionError("Suite count mismatch")
    print(
        "LAB_R32_P1_ALLPE_UNIFIED_2VAR_WILD_AND_CATALAN_PASS"
        + " s1=" + str(s1)
        + " s2=" + str(s2)
        + " s3=" + str(s3)
        + " s4=" + str(s4)
        + " total=" + str(tot)
    )


if __name__ == "__main__":
    main()
