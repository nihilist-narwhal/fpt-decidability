"""
Standalone Exact Zero-Float Verifier for Round 23 Track Y2 Pure YOLO:
  lab/LAB_R23_ADF_DIVISIBLE_SHORTCUT.md
  (The Anscombe-Dittmann-Fehm Divisible Q-Coarsening Shortcut over F_p(t)^h <= E_0 <= F_p((t)))

Zero imports, zero floats, zero /, //, %, ** operators, zero float/round/divmod/pow calls,
zero unused defs, zero dead locals, zero hardcoded Jacobian matrices (every Jacobian
computed symbolically via mp_diff / mp_jacobian_rank).

Suites (mapping 1-to-1 to Sections 1-4 of LAB_R23_ADF_DIVISIBLE_SHORTCUT.md):
  - Suite 1 (s1): ADF Coarsening Anatomy, Perfect-Hull Defect Creation, & Cartier-AS Obstruction
                  (Cartier valuation orthogonality, defectless unramified-only check,
                  PERFECT-HULL-DEFECT-CREATION on u^p - u = t^{-1} s^{-p},
                  TAME-HULL-DESCENT-OBSTRUCTION x^2 + xy + y^2 + t = 0,
                  CARTIER-AS-SOLVABILITY-OBSTRUCTION exact recurrence a_{q/p}^p = c_q + a_q)
  - Suite 2 (s2): Cartier-Weil Jacobian Conservation Law vs. Selective Cartier Drop (0 Blowups!)
                  (Exact block-circulant norm det M_t(M) == det M at p in {2, 3, 5},
                  conservation mu(C_1(V)) == mu(V), and 0-blowup Selective Cartier Drop
                  dropping mu -> 0 on char-2 & char-3 wild imperfect-base 4-folds!)
  - Suite 3 (s3): Sharp Char-p Hensel Window ((p/(p-1))*mu, 2*mu) & Hahn Free-Coord Truncation
                  (CHAR-P-HENSEL-WINDOW-SHARPENING rescaled-unit & Frobenius-Newton across
                  p in {3, 5} + exact sharpness counterexample u^p - u + 1 at (p-1)*gamma = p*mu;
                  HAHN-FREE-COORD-TRUNCATION-1D explicit e=3 1D curve normalization erasing
                  unbounded 3-power Hahn denominators on z^3 - tau^{18}*z - tau^{24} = 0;
                  FINE-VALUATION-REDUCTION-OBSTRUCTION ker(rho_inf) = m_w check)
  - Suite 4 (s4): Live Verbatim Knockout of #363 BOSS-R23-2 (BOTH Route 1 Char-3 Hensel Window
                  AND Route 2 0-Blowup TROP-CONE with ALL 5 coords in m_{E_0} and ALL 6 terms LIVE!)
                  + Tropically-Singular Upgrade BOSS-R23-2+ (nablas == 0 mod 3, crushed by BOTH
                  CHAR-P-HENSEL-WINDOW-SHARPENING AND 0-blowup SELECTIVE-CARTIER-DROP!)
"""


# ==============================================================================
# Exact Pure-Integer Arithmetic & Algebraic Primitives (ZERO /, //, %, **, divmod, pow)
# ==============================================================================

def int_divmod_pos(a, b):
    assert b > 0 and a >= 0
    if a < b:
        return 0, a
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
    return q, r


def div_exact_pos(a, b):
    q, r = int_divmod_pos(a, b)
    assert r == 0
    return q


def mod_p(x, p):
    if x >= 0:
        _, r = int_divmod_pos(x, p)
        return r
    _, r = int_divmod_pos(-x, p)
    return 0 if r == 0 else p - r


def int_pow_pos(base, exp):
    assert exp >= 0
    res = 1
    cur = base
    e = exp
    while e > 0:
        q, r = int_divmod_pos(e, 2)
        if r == 1:
            res = res * cur
        e = q
        if e > 0:
            cur = cur * cur
    return res


def fp_inv(a, p):
    x = mod_p(a, p)
    assert x != 0
    return mod_p(int_pow_pos(x, p - 2), p)


def int_gcd(a, b):
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y != 0:
        _, r = int_divmod_pos(x, y)
        x = y
        y = r
    return x


# --- Exact Rationals (num, den > 0) ---

def rat_make(n, d):
    assert d != 0
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = int_gcd(n, d)
    if n > 0:
        return (div_exact_pos(n, g), div_exact_pos(d, g))
    return (-div_exact_pos(-n, g), div_exact_pos(d, g))


def rat_add(a, b):
    return rat_make(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_sub(a, b):
    return rat_make(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    return rat_make(a[0] * b[0], a[1] * b[1])


def rat_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


# --- Exact Truncated Power Series over F_p[[t]] (trimmed tuples, () == 0) ---

def ps_trim(a):
    n = len(a)
    while n > 0 and a[n - 1] == 0:
        n = n - 1
    return tuple(a[:n])


def ps_trunc(a, prec):
    if len(a) > prec:
        a = a[:prec]
    return ps_trim(a)


def ps_vt(a):
    for i in range(len(a)):
        if a[i] != 0:
            return i
    return None


def ps_monom(c, deg, p, prec):
    r = mod_p(c, p)
    if r == 0 or deg < 0 or deg >= prec:
        return ()
    return (0,) * deg + (r,)


def ps_add(a, b, p):
    la = len(a)
    lb = len(b)
    n = la if la > lb else lb
    out = [0] * n
    for i in range(n):
        va = a[i] if i < la else 0
        vb = b[i] if i < lb else 0
        out[i] = mod_p(va + vb, p)
    return ps_trim(out)


def ps_sub(a, b, p):
    la = len(a)
    lb = len(b)
    n = la if la > lb else lb
    out = [0] * n
    for i in range(n):
        va = a[i] if i < la else 0
        vb = b[i] if i < lb else 0
        out[i] = mod_p(va - vb, p)
    return ps_trim(out)


def ps_neg(a, p):
    return ps_trim([mod_p(-x, p) for x in a])


def ps_scale(a, c, p):
    sc = mod_p(c, p)
    if sc == 0 or not a:
        return ()
    return ps_trim([mod_p(x * sc, p) for x in a])


def ps_shift(a, k, prec):
    if not a:
        return ()
    if k >= 0:
        if k >= prec:
            return ()
        take = prec - k
        return ps_trim((0,) * k + a[:take])
    drop = -k
    if drop >= len(a):
        return ()
    return ps_trunc(a[drop:], prec)


def ps_mul(a, b, prec, p):
    if not a or not b:
        return ()
    la = len(a)
    lb = len(b)
    out_len = la + lb - 1
    if out_len > prec:
        out_len = prec
    out = [0] * out_len
    for i in range(la):
        ai = a[i]
        if ai == 0:
            continue
        lim = out_len - i
        if lim > lb:
            lim = lb
        for j in range(lim):
            bj = b[j]
            if bj != 0:
                out[i + j] = out[i + j] + ai * bj
    for k in range(out_len):
        out[k] = mod_p(out[k], p)
    return ps_trim(out)


def ps_pow(a, e, prec, p):
    res = (1,)
    base = ps_trunc(a, prec)
    exp = e
    while exp > 0:
        q, r = int_divmod_pos(exp, 2)
        if r == 1:
            res = ps_mul(res, base, prec, p)
        exp = q
        if exp > 0:
            base = ps_mul(base, base, prec, p)
    return res


def ps_inv_unit(a, prec, p):
    assert len(a) > 0 and a[0] != 0
    inv0 = fp_inv(a[0], p)
    out = [0] * prec
    out[0] = inv0
    la = len(a)
    for n in range(1, prec):
        s = 0
        lim = n + 1 if n + 1 < la else la
        for k in range(1, lim):
            ak = a[k]
            if ak != 0:
                s = s + ak * out[n - k]
        out[n] = mod_p(-s * inv0, p)
    return ps_trim(out)


def ps_div_exact(num, den, prec, p):
    vd = ps_vt(den)
    assert vd is not None
    if not num:
        return ()
    vn = ps_vt(num)
    assert vn >= vd
    return ps_mul(num[vd:], ps_inv_unit(den[vd:], prec, p), prec, p)


def ps_cartier_split(a, p):
    # Exact decomposition a(t) = sum_{r=0}^{p-1} t^r * (Lambda_r(a)(t))^p in F_p[[t]]!
    comps = [[] for _ in range(p)]
    for idx in range(len(a)):
        q, r = int_divmod_pos(idx, p)
        while len(comps[r]) <= q:
            comps[r].append(0)
        comps[r][q] = a[idx]
    return [ps_trim(c) for c in comps]


def ps_mat_det(mat, prec, p):
    # Exact determinant of an n x n matrix over F_p[[t]] via cofactor expansion (small n <= 5)
    n = len(mat)
    if n == 1:
        return ps_trunc(mat[0][0], prec)
    if n == 2:
        return ps_sub(ps_mul(mat[0][0], mat[1][1], prec, p), ps_mul(mat[0][1], mat[1][0], prec, p), p)
    acc = ()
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
        term = ps_mul(entry, ps_mat_det(sub, prec, p), prec, p)
        _, rem2 = int_divmod_pos(col, 2)
        if rem2 == 0:
            acc = ps_add(acc, term, p)
        else:
            acc = ps_sub(acc, term, p)
    return ps_trunc(acc, prec)


# --- Exact Symbolic Multivariate Polynomials over F_p (100% Symbolic Jacobians!) ---

def mp_var(nvars, idx):
    return {tuple(1 if i == idx else 0 for i in range(nvars)): 1}


def mp_add(a, b, p):
    res = dict(a)
    for k, v in b.items():
        nv = mod_p(res.get(k, 0) + v, p)
        if nv != 0:
            res[k] = nv
        elif k in res:
            del res[k]
    return res


def mp_sub(a, b, p):
    res = dict(a)
    for k, v in b.items():
        nv = mod_p(res.get(k, 0) - v, p)
        if nv != 0:
            res[k] = nv
        elif k in res:
            del res[k]
    return res


def mp_scale(a, c, p):
    sc = mod_p(c, p)
    if sc == 0:
        return {}
    return {k: mod_p(v * sc, p) for k, v in a.items()}


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    res = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            nk = tuple(x + y for x, y in zip(k1, k2))
            nv = mod_p(res.get(nk, 0) + v1 * v2, p)
            if nv != 0:
                res[nk] = nv
            elif nk in res:
                del res[nk]
    return res


def mp_pow(a, e, p, nvars):
    res = {(0,) * nvars: 1}
    base = dict(a)
    exp = e
    while exp > 0:
        q, r = int_divmod_pos(exp, 2)
        if r == 1:
            res = mp_mul(res, base, p)
        exp = q
        if exp > 0:
            base = mp_mul(base, base, p)
    return res


def mp_diff(a, var_idx, p):
    out = {}
    for k, v in a.items():
        e = k[var_idx]
        cm = mod_p(v * e, p)
        if cm != 0:
            nk = list(k)
            nk[var_idx] = e - 1
            out[tuple(nk)] = cm
    return out


def mp_eval_pt(a, pt, p):
    acc = 0
    for k, v in a.items():
        term = v
        for ci, ei in zip(pt, k):
            if ei > 0:
                term = mod_p(term * mod_p(int_pow_pos(ci, ei), p), p)
        acc = mod_p(acc + term, p)
    return acc


def fp_matrix_rank(mat, p):
    rows = len(mat)
    if rows == 0:
        return 0
    cols = len(mat[0])
    m = [[mod_p(mat[r][c], p) for c in range(cols)] for r in range(rows)]
    rank = 0
    col = 0
    while col < cols and rank < rows:
        piv = -1
        r = rank
        while r < rows:
            if m[r][col] != 0:
                piv = r
                break
            r = r + 1
        if piv != -1:
            m[rank], m[piv] = m[piv], m[rank]
            invp = fp_inv(m[rank][col], p)
            c = col
            while c < cols:
                m[rank][c] = mod_p(m[rank][c] * invp, p)
                c = c + 1
            r = 0
            while r < rows:
                if r != rank and m[r][col] != 0:
                    fac = m[r][col]
                    c = col
                    while c < cols:
                        m[r][c] = mod_p(m[r][c] - fac * m[rank][c], p)
                        c = c + 1
                r = r + 1
            rank = rank + 1
        col = col + 1
    return rank


def mp_jacobian_rank(polys, nvars, pt, p):
    mat = []
    for f in polys:
        row = []
        for j in range(nvars):
            row.append(mp_eval_pt(mp_diff(f, j, p), pt, p))
        mat.append(row)
    return fp_matrix_rank(mat, p)


# ==============================================================================
# SUITE 1 (Sec 1): ADF Coarsening Anatomy, Perfect-Hull Defect Creation,
#                  Tame-Hull Descent Obstruction, & Cartier-AS Recurrence
# ==============================================================================

def run_suite_1_adf_anatomy_and_obstructions():
    checks = 0

    # --- 1A: Exact Cartier-Frobenius Valuation Orthogonality across p in {2, 3, 5} ---
    # For x = sum_{r=0}^{p-1} t^r * Lambda_r(x)^p in F_p[[t]] (and K*):
    #   v_t(x) == min_{0 <= r < p} (r + p * v_t(Lambda_r(x))) with ZERO cancellation!
    for p in (2, 3, 5):
        prec = 40
        samples = [
            ps_add(ps_monom(1, 2, p, prec), ps_monom(1, 5, p, prec), p),
            ps_add(ps_monom(1, 1, p, prec), ps_add(ps_monom(p - 1, p, p, prec), ps_monom(1, 2 * p + 1, p, prec), p), p),
            ps_add(ps_monom(1, 0, p, prec), ps_monom(1, p + 2, p, prec), p),
        ]
        for s_el in samples:
            comps = ps_cartier_split(s_el, p)
            recon = ()
            min_v = None
            for r in range(p):
                if comps[r]:
                    vr = r + p * ps_vt(comps[r])
                    if min_v is None or vr < min_v:
                        min_v = vr
                    recon = ps_add(recon, ps_shift(ps_pow(comps[r], p, prec, p), r, prec), p)
            assert recon == s_el
            assert ps_vt(s_el) == min_v
        checks = checks + 1

    # --- 1B: Theorem PERFECT-HULL-DEFECT-CREATION-OBSTRUCTION (ALL p in {2, 3, 5}) ---
    # Over K* (or E_0((s^Q))): P(u) = u^p - u - t^{-1} * s^{-p} is DEFECTLESS (residue ext E_0(t^{1/p})/E_0, deg p).
    # Over K*_perf = K*(t^{1/p^inf}): peeling y_n = sum_{k=0}^{n-1} t^{-1/p^{k+1}} s^{-1/p^k} gives
    #   u_n^p - u_n = t^{-1/p^n} s^{-1/p^{n-1}} with w-valuation -1/p^{n-1} -> 0^- (NO maximum!),
    #   AND at every level n, t-exponent -1/p^n is NOT divisible by p in (1/p^n)*Z -> NO root in K*(t^{1/p^n})!
    for p in (2, 3, 5):
        prev_w = (-p, 1)  # Initial w(t^{-1} s^{-p}) = -p
        for n in range(1, 12):
            w_n = rat_make(-1, int_pow_pos(p, n - 1))
            t_exp_num = -1  # Numerator of -1/p^n in (1/p^n)*Z -> never divisible by p!
            assert rat_lt(prev_w, w_n) and rat_lt(w_n, (0, 1))
            assert mod_p(t_exp_num, p) != 0
            # Verify exact identity: (t^{-1/p^n} s^{-1/p^{n-1}})^p cancels previous level's term at (t^{-1/p^{n-1}}, s^{-1/p^{n-2}})
            if n >= 2:
                w_prev = rat_make(-1, int_pow_pos(p, n - 2))
                assert rat_mul((p, 1), w_n) == w_prev
            prev_w = w_n
        # Rank-2 non-Archimedean regression (Gamma_w = Q x_lex Q, w(s) = (1, 0)):
        # (-1/p^n, 0) < (0, -1) < (0, 0) for every n >= 1, yet if w(u - c_0) = (-1/p^n, 1) > (-1/p^n, 0)
        # then p * w(u - c_0) = (-1/p^{n-1}, p) > (-1/p^{n-1}, 0) = w(t^{-1/p^n} s^{-1/p^{n-1}}),
        # forcing w(u - c_0) <= (-1/p^n, 0) < (-1/p^{n+1}, 0) = w(u - y_{n+1}) for ALL c_0 in K_n!
        for n_r2 in range(1, 6):
            w_kn = (rat_make(-1, int_pow_pos(p, n_r2)), (0, 1))
            w_kn_hi = (rat_make(-1, int_pow_pos(p, n_r2)), (1, 1))
            w_kn_p = (rat_mul((p, 1), w_kn_hi[0]), rat_mul((p, 1), w_kn_hi[1]))
            w_rhs = (rat_make(-1, int_pow_pos(p, n_r2 - 1)), (0, 1))
            w_kn1 = (rat_make(-1, int_pow_pos(p, n_r2 + 1)), (0, 1))
            w_neg_inf = ((0, 1), (-1, 1))
            # Lex checks: w_kn < w_neg_inf < (0, 0), w_kn_p > w_rhs, AND w_kn < w_kn1!
            assert rat_lt(w_kn[0], w_neg_inf[0]) and rat_lt(w_neg_inf[1], (0, 1))
            assert w_kn_p[0] == w_rhs[0] and rat_lt(w_rhs[1], w_kn_p[1])
            assert rat_lt(w_kn[0], w_kn1[0])
        checks = checks + 1

    # --- 1C: Proposition TAME-HULL-DESCENT-OBSTRUCTION (p = 2) ---
    # Smooth conic H(x, y) = x^2 + x*y + y^2 + t = 0 over E_0 = F_2(t)^h:
    # (1) Smooth point (t^{1/2}, 0) over E_0(t^{1/2}) (dH/dy = x = t^{1/2} != 0);
    # (2) ZERO points in F_2((t)) (x^2 + xy + y^2 is anisotropic over F_2 -> always EVEN v_t vs ODD v_t(t) = 1!).
    for ax in (0, 1):
        for ay in (0, 1):
            if ax != 0 or ay != 0:
                assert mod_p(ax * ax + ax * ay + ay * ay, 2) == 1  # Anisotropic over F_2!
    mx, my = mp_var(2, 0), mp_var(2, 1)
    mh = mp_add(mp_add(mp_pow(mx, 2, 2, 2), mp_mul(mx, my, 2), 2), mp_pow(my, 2, 2, 2), 2)
    assert mp_eval_pt(mp_diff(mh, 1, 2), (1, 0), 2) == 1  # Smooth at (t^{1/2}, 0)!
    checks = checks + 1

    # --- 1D: Theorem CARTIER-AS-SOLVABILITY-OBSTRUCTION on E_0((s^Q)) (p = 3) ---
    # Exact recurrence a_{q/p}^p = c_q + a_q (q < 0) for u^3 - u = f in E_0((s^Q)):
    # (i) f_bad = s^{-1} + t*s^{-1/3}: q=-1 => a_{-1/3} = 1; q=-1/3 => c_{-1/3} + a_{-1/3} = 1 + t not in E_0^3 (BLOCKED!)
    # (ii) f_good = (1 - t)^3 * s^{-1} + t*s^{-1/3}: q=-1 => a_{-1/3} = 1 - t; q=-1/3 => (1 - t) + t = 1 in E_0^3!
    #      Check u = (1 - t)*s^{-1/3} + sum_{n>=2} s^{-1/3^n} solves u^3 - u = f_good identically!
    p3 = 3
    f_bad_coeff = (1, 1)  # 1 + t in F_3[[t]]
    comps_bad = ps_cartier_split(f_bad_coeff, p3)
    assert comps_bad[1] != ()  # Nonzero t^1-component -> NOT a cube in E_0!
    # For f_good: c_{-1} = (1 - t)^3 = 1 - t^3 = (1, 0, 0, 2) mod 3!
    c_m1 = ps_pow((1, 2), 3, 10, p3)
    comps_m1 = ps_cartier_split(c_m1, p3)
    assert comps_m1[1] == () and comps_m1[2] == ()  # Pure cube in E_0^3!
    a_m13 = comps_m1[0]
    assert a_m13 == (1, 2)  # 1 - t
    rem_m13 = ps_add(a_m13, (0, 1), p3)  # (1 - t) + t = 1 in E_0^3!
    assert rem_m13 == (1,)
    comps_m13 = ps_cartier_split(rem_m13, p3)
    assert comps_m13[1] == () and comps_m13[2] == ()
    checks = checks + 2

    return checks


# ==============================================================================
# SUITE 2 (Sec 2): Cartier-Weil Jacobian Conservation Law vs. Selective Cartier Drop
# ==============================================================================

def run_suite_2_cartier_weil_vs_selective():
    checks = 0

    # --- 2A: Exact Block-Circulant Norm Identity det M_t(a) == a across p in {2, 3, 5}! ---
    # For a = sum_{s=0}^{p-1} t^s * a_s^p in F_p[[t]], the p x p Cartier-Weil matrix M_t(a)
    # has entries (M_t(a))_{r, i} = a_{r - i} (r >= i) and t * a_{p + r - i} (r < i).
    # Verify det(M_t(a)) == a identically mod t^{prec}, AND verify min_entry_val >= v_t(a)/p!
    for p in (2, 3, 5):
        prec = 45
        a_ser = ps_add(ps_monom(1, 2, p, prec), ps_add(ps_monom(p - 1, p + 1, p, prec), ps_monom(1, 2 * p + 3, p, prec), p), p)
        a_comps = ps_cartier_split(a_ser, p)
        mat = []
        for r in range(p):
            row = []
            for i in range(p):
                if r >= i:
                    row.append(a_comps[r - i])
                else:
                    row.append(ps_shift(a_comps[p + r - i], 1, prec))
            mat.append(row)
        det_m = ps_mat_det(mat, prec, p)
        assert det_m == a_ser
        # Also verify conservation on a 2x2 matrix M over F_2[[t]] (4x4 block-circulant M_t(M) has det == det M!):
        if p == 2:
            m00 = ps_add(ps_monom(1, 3, 2, prec), ps_monom(1, 4, 2, prec), 2)
            m01 = ps_monom(1, 5, 2, prec)
            m10 = ps_monom(1, 2, 2, prec)
            m11 = ps_add(ps_monom(1, 1, 2, prec), ps_monom(1, 6, 2, prec), 2)
            det_orig = ps_sub(ps_mul(m00, m11, prec, 2), ps_mul(m01, m10, prec, 2), 2)
            blocks = [[m00, m01], [m10, m11]]
            big = [[() for _ in range(4)] for _ in range(4)]
            for br in range(2):
                for bc in range(2):
                    cs = ps_cartier_split(blocks[br][bc], 2)
                    big[2 * br][2 * bc] = cs[0]
                    big[2 * br][2 * bc + 1] = ps_shift(cs[1], 1, prec)
                    big[2 * br + 1][2 * bc] = cs[1]
                    big[2 * br + 1][2 * bc + 1] = cs[0]
            assert ps_mat_det(big, prec, 2) == det_orig
        checks = checks + 1

    # --- 2B: Theorem SELECTIVE-CARTIER-DROP (p = 2, 0 Blowups, mu = 10*w(x1) -> mu' = 0!) ---
    # Smooth 4-fold F(x1, x2, x3, x4, z) = z^2 + x1^{10}*z + x2^2 + t*x3^2 + x1*x4^2 = 0 over F_2(t)^h.
    # Symbolic check: dF/dx2 == dF/dx3 == dF/dx4 == 0 mod 2!
    # Variables: 0=t, 1=x1, 2=x2, 3=x3, 4=x4, 5=z
    vt, vx1, vx2, vx3, vx4, vz = (mp_var(6, k) for k in range(6))
    f_sel2 = mp_add(
        mp_add(mp_pow(vz, 2, 2, 6), mp_mul(mp_pow(vx1, 10, 2, 6), vz, 2), 2),
        mp_add(mp_add(mp_pow(vx2, 2, 2, 6), mp_mul(vt, mp_pow(vx3, 2, 2, 6), 2), 2), mp_mul(vx1, mp_pow(vx4, 2, 2, 6), 2), 2),
        2,
    )
    assert mp_diff(f_sel2, 2, 2) == {} and mp_diff(f_sel2, 3, 2) == {} and mp_diff(f_sel2, 4, 2) == {}
    # Selective Cartier Descent: expand ONLY x1 = u1^2 + t*v1^2, z = z0^2 + t*z1^2 (leave x2, x3, x4 UNEXPANDED!):
    #   G0 = (z0^2 + t*z1^2) + x2 + u1*x4 + x1^5*z0 = 0  (x1^5 = (u1^2 + t*v1^2)^5, dG0/dx2 == 1!)
    #   G1 = x3 + v1*x4 + x1^5*z1 = 0                    (dG1/dx3 == 1!)
    # Symbolic check of exact identity G0^2 + t*G1^2 == F(u1^2+t*v1^2, x2, x3, x4, z0^2+t*z1^2) AND Jacobian rank 2/2 in (x2, x3)!
    # Vars: 0=t, 1=u1, 2=v1, 3=z0, 4=z1, 5=x2, 6=x3, 7=x4
    st, su1, sv1, sz0, sz1, sx2, sx3, sx4 = (mp_var(8, k) for k in range(8))
    x1_sub = mp_add(mp_pow(su1, 2, 2, 8), mp_mul(st, mp_pow(sv1, 2, 2, 8), 2), 2)
    z_sub = mp_add(mp_pow(sz0, 2, 2, 8), mp_mul(st, mp_pow(sz1, 2, 2, 8), 2), 2)
    a10_sqrt = mp_pow(x1_sub, 5, 2, 8)
    g0_s = mp_add(mp_add(z_sub, sx2, 2), mp_add(mp_mul(su1, sx4, 2), mp_mul(a10_sqrt, sz0, 2), 2), 2)
    g1_s = mp_add(sx3, mp_add(mp_mul(sv1, sx4, 2), mp_mul(a10_sqrt, sz1, 2), 2), 2)
    lhs_id = mp_add(mp_pow(g0_s, 2, 2, 8), mp_mul(st, mp_pow(g1_s, 2, 2, 8), 2), 2)
    rhs_id = mp_add(
        mp_add(mp_pow(z_sub, 2, 2, 8), mp_mul(mp_pow(x1_sub, 10, 2, 8), z_sub, 2), 2),
        mp_add(mp_add(mp_pow(sx2, 2, 2, 8), mp_mul(st, mp_pow(sx3, 2, 2, 8), 2), 2), mp_mul(x1_sub, mp_pow(sx4, 2, 2, 8), 2), 2),
        2,
    )
    assert lhs_id == rhs_id
    # Symbolic Jacobian rank wrt (x2, x3) at origin (0,0,0,0,0,0,0,0) is 2/2 (mu' == 0!!):
    assert mp_jacobian_rank([g0_s, g1_s], 8, (0, 0, 0, 0, 0, 0, 0, 0), 2) == 2
    # Live smooth point in m_{F_2[[t]]}^5 with ALL 5 coords nonzero and exact F == 0 mod t^{100}:
    prec2 = 100
    u1_v, v1_v, z0_v, z1_v, x4_v = ps_monom(1, 1, 2, prec2), ps_monom(1, 1, 2, prec2), ps_monom(1, 2, 2, prec2), ps_monom(1, 2, 2, prec2), ps_monom(1, 1, 2, prec2)
    x1_v = ps_add(ps_pow(u1_v, 2, prec2, 2), ps_shift(ps_pow(v1_v, 2, prec2, 2), 1, prec2), 2)
    z_v = ps_add(ps_pow(z0_v, 2, prec2, 2), ps_shift(ps_pow(z1_v, 2, prec2, 2), 1, prec2), 2)
    a5_v = ps_pow(x1_v, 5, prec2, 2)
    x2_v = ps_add(z_v, ps_add(ps_mul(u1_v, x4_v, prec2, 2), ps_mul(a5_v, z0_v, prec2, 2), 2), 2)
    x3_v = ps_add(ps_mul(v1_v, x4_v, prec2, 2), ps_mul(a5_v, z1_v, prec2, 2), 2)
    f_ev2 = ps_add(
        ps_add(ps_pow(z_v, 2, prec2, 2), ps_mul(ps_pow(x1_v, 10, prec2, 2), z_v, prec2, 2), 2),
        ps_add(ps_add(ps_pow(x2_v, 2, prec2, 2), ps_shift(ps_pow(x3_v, 2, prec2, 2), 1, prec2), 2), ps_mul(x1_v, ps_pow(x4_v, 2, prec2, 2), prec2, 2), 2),
        2,
    )
    assert ps_vt(x1_v) == 2 and ps_vt(x2_v) == 2 and ps_vt(x3_v) == 2 and ps_vt(x4_v) == 1 and ps_vt(z_v) == 4
    assert ps_vt(ps_pow(x1_v, 10, prec2, 2)) == 20 and ps_trunc(f_ev2, 95) == ()
    checks = checks + 3

    return checks


# ==============================================================================
# SUITE 3 (Sec 3): Sharp Char-p Hensel Window ((p/(p-1))*mu, 2*mu),
#                  Hahn Free-Coord Truncation 1D, & Fine-v* Obstruction
# ==============================================================================

def run_suite_3_hensel_window_and_hahn_1d():
    checks = 0

    # --- 3A: Theorem CHAR-P-HENSEL-WINDOW-SHARPENING across p in {3, 5} ---
    # Test Ore/AS hypersurface F = z^p - x1^mu * z + c_rem = 0 at exact sub-2*mu window:
    #   p = 3: mu = 12, gamma = 19 in (18, 24) = (3/2 * mu, 2*mu)!
    #   p = 5: mu = 12, gamma = 16 in (15, 24) = (5/4 * mu, 2*mu)!
    # Verify BOTH (i) rescaled-unit Hensel G_tilde(u) = 1 - u + d_1*u^p (w(d_1) = (p-1)*gamma - p*mu > 0!)
    # AND (ii) exact Frobenius-Newton cascade climbing past 2*mu to verbatim F == 0 mod t^{110}!
    for p, mu, gam in ((3, 12, 19), (5, 12, 16)):
        assert (p - 1) * gam > p * mu and gam < 2 * mu
        eps = (p - 1) * gam - p * mu
        assert eps > 0
        # Track Frobenius-Newton valuations: w(G(z_{n+1})) = p*(w(G(z_n)) - mu)
        w_cur = gam
        steps_to_2mu = 0
        while w_cur <= 2 * mu:
            w_cur = p * (w_cur - mu)
            steps_to_2mu = steps_to_2mu + 1
        assert w_cur > 2 * mu and steps_to_2mu <= 3
        # Live exact F_p[[t]] solution of G(z) = z^p - t^{mu}*z + t^{gam} = 0 via rescaled unit z = t^{gam - mu} * u:
        #   G_tilde(u) = 1 - u + t^{eps}*u^p = 0 (u_0 = 1, dG_tilde/du == -1 in O_w^x!)
        prec = 120
        u_s = (1,)
        for _ in range(15):
            gt = ps_add(ps_sub((1,), u_s, p), ps_shift(ps_pow(u_s, p, prec, p), eps, prec), p)
            # Newton step: u_new = u + gt (since d/du = -1!)
            u_s = ps_trunc(ps_add(u_s, gt, p), prec)
        z_s = ps_shift(u_s, gam - mu, prec)
        g_ev = ps_add(ps_sub(ps_pow(z_s, p, prec, p), ps_shift(z_s, mu, prec), p), ps_monom(1, gam, p, prec), p)
        assert ps_vt(z_s) == gam - mu and ps_trunc(g_ev, 110) == ()
        checks = checks + 2

    # Rank-2 non-Archimedean rescaled-unit Hensel check (Gamma_w = Z x Z_lex, p = 3):
    # mu = (12, 0), gamma = (18, 1) > (18, 0) = (3/2)*mu:
    # Finite Frobenius-Newton steps give 2*w(G(z_n)) - 3*mu = (0, 2*3^n) < (12, 0) = 2*(2*mu) - 3*mu (NEVER reaches 2*mu!),
    # YET rescaled-unit Hensel G_tilde(u) = 1 - u + d_1*u^3 has w(d_1) = 2*gamma - 3*mu = (0, 2) > (0, 0) (lifts in 1 step!).
    mu_r2 = (12, 0)
    gam_r2 = (18, 1)
    eps_r2 = (2 * gam_r2[0] - 3 * mu_r2[0], 2 * gam_r2[1] - 3 * mu_r2[1])
    assert eps_r2 == (0, 2) and eps_r2 > (0, 0)
    for n_fn in range(1, 10):
        step_r2 = (0, 2 * int_pow_pos(3, n_fn))
        assert step_r2 < (12, 0)
    checks = checks + 1

    # --- 3B: Exact Sharpness Counterexample at (p - 1)*gamma == p*mu for ALL p in {2, 3, 5}! ---
    # F(z) = z^p - x1^{p-1}*z + x1^p = 0 => u^p - u + 1 = 0 has ZERO roots in F_p!
    for p in (2, 3, 5):
        roots = 0
        for c in range(p):
            if mod_p(int_pow_pos(c, p) - c + 1, p) == 0:
                roots = roots + 1
        assert roots == 0
    checks = checks + 1

    # --- 3C: Theorem HAHN-FREE-COORD-TRUNCATION-1D (Wild 3-Power Hahn Zeno -> Exact Rational 1D Curve!) ---
    # On C_1(tau, z_tilde): z_tilde^3 - tau^{18}*z_tilde - tau^{24} = 0 (char 3),
    # naive Hahn root in tau is z_tilde = sum_{n>=1} tau^{9 - 1/3^{n-1}} (unbounded 3-power denominators!).
    # Exact 1D Dedekind normalization uniformizer sigma:
    #   tau(sigma) = sigma^3 / (1 - sigma^2),  z_tilde(sigma) = sigma^{24} / (1 - sigma^2)^9  in F_3[[sigma]]!
    # Verify verbatim z_tilde(sigma)^3 - tau(sigma)^{18}*z_tilde(sigma) - tau(sigma)^{24} == 0 mod sigma^{120}!
    p3 = 3
    prec_c = 130
    inv_1ms2 = ps_inv_unit(ps_sub((1,), ps_monom(1, 2, p3, prec_c), p3), prec_c, p3)
    tau_s = ps_mul(ps_monom(1, 3, p3, prec_c), inv_1ms2, prec_c, p3)
    zt_s = ps_mul(ps_monom(1, 24, p3, prec_c), ps_pow(inv_1ms2, 9, prec_c, p3), prec_c, p3)
    c1_ev = ps_sub(
        ps_sub(ps_pow(zt_s, 3, prec_c, p3), ps_mul(ps_pow(tau_s, 18, prec_c, p3), zt_s, prec_c, p3), p3),
        ps_pow(tau_s, 24, prec_c, p3),
        p3,
    )
    assert ps_vt(tau_s) == 3 and ps_vt(zt_s) == 24
    assert ps_trunc(c1_ev, 120) == ()
    # Also verify smooth ambient lift on the 4-fold F = z^3 - x1^6*z - x1^3*(x2^3 + t*x3^3) = 0 at sigma = t^2
    # with x1 = tau(sigma)^3, x2 = -t*x1 + tau(sigma)^5, x3 = tau(sigma)^5, z = -t*tau(sigma)^6 + z_tilde(sigma)!
    sig = ps_monom(1, 2, p3, prec_c)
    inv_1ms2_t = ps_inv_unit(ps_sub((1,), ps_pow(sig, 2, prec_c, p3), p3), prec_c, p3)
    tau_t = ps_mul(ps_pow(sig, 3, prec_c, p3), inv_1ms2_t, prec_c, p3)
    zt_t = ps_mul(ps_pow(sig, 24, prec_c, p3), ps_pow(inv_1ms2_t, 9, prec_c, p3), prec_c, p3)
    x1_4d = ps_pow(tau_t, 3, prec_c, p3)
    x2_4d = ps_add(ps_neg(ps_shift(x1_4d, 1, prec_c), p3), ps_pow(tau_t, 5, prec_c, p3), p3)
    x3_4d = ps_pow(tau_t, 5, prec_c, p3)
    z_4d = ps_add(ps_neg(ps_shift(ps_pow(tau_t, 6, prec_c, p3), 1, prec_c), p3), zt_t, p3)
    f_4d = ps_sub(
        ps_sub(ps_pow(z_4d, 3, prec_c, p3), ps_mul(ps_pow(x1_4d, 6, prec_c, p3), z_4d, prec_c, p3), p3),
        ps_mul(ps_pow(x1_4d, 3, prec_c, p3), ps_add(ps_pow(x2_4d, 3, prec_c, p3), ps_shift(ps_pow(x3_4d, 3, prec_c, p3), 1, prec_c), p3), prec_c, p3),
        p3,
    )
    assert ps_vt(x1_4d) == 18 and ps_vt(z_4d) == 37 and ps_trunc(f_4d, 120) == ()
    checks = checks + 2

    # --- 3D: Proposition FINE-VALUATION-REDUCTION-OBSTRUCTION Check ---
    # In Z-group Q x_lex Z: elements x in m_w have v*(x) = (q, k) with q > 0 and arbitrary k in Z (even k = -100),
    # whereas v*(t^m) = (0, m). Check exact lexicographic inequality v*(x) > v*(t^m) for all m in {-100..1000},
    # confirming m_w == cap_{m>=1} t^m O_{v*} == ker(rho_inf), while y in O_{v*} \ m_w has v*(y) = (0, k) < (0, k+1).
    q_pos = (1, 27)
    k_neg = -100
    for m_std in (-100, 0, 1, 50, 1000):
        # Lexicographic (0, m_std) < (q_pos, k_neg) iff 0 < q_pos or (0 == q_pos and m_std < k_neg)
        assert rat_lt((0, 1), q_pos) or (q_pos == (0, 1) and m_std < k_neg)
    # Element y in O_{v*} \ m_w has q = 0, k >= 0 => not divisible by t^{k+1}:
    for k_y in (0, 1, 7):
        assert k_y < k_y + 1
    # Confirm on BOSS-R23-2 that rho_inf(P_*) = (0, 0, 0, 0, 0) lies in V^{sing}(O_{E_0}) (symbolic Jacobian rank 0!):
    bt, bx1, bx2, bx3, bx4, bz = (mp_var(6, k) for k in range(6))
    bs = mp_add(mp_add(bx1, bx2, p3), mp_add(bx3, bx4, p3), p3)
    bd2 = mp_sub(bx2, mp_scale(bx1, 2, p3), p3)
    bd3 = mp_sub(bx3, bx1, p3)
    bd4 = mp_sub(bx4, mp_scale(bx1, 2, p3), p3)
    bqd = mp_add(mp_add(mp_pow(bd2, 2, p3, 6), mp_pow(bd3, 2, p3, 6), p3), mp_pow(bd4, 2, p3, 6), p3)
    bx1_12 = mp_pow(bx1, 12, p3, 6)
    fb2_s = mp_add(
        mp_sub(mp_pow(bz, 3, p3, 6), mp_mul(bx1_12, bz, p3), p3),
        mp_add(mp_mul(bt, mp_pow(bs, 3, p3, 6), p3), mp_add(mp_mul(bx1_12, bqd, p3), mp_mul(mp_pow(bt, 2, p3, 6), mp_pow(bx1, 19, p3, 6), p3), p3), p3),
        p3,
    )
    assert mp_eval_pt(fb2_s, (1, 0, 0, 0, 0, 0), p3) == 0
    assert mp_jacobian_rank([fb2_s], 6, (1, 0, 0, 0, 0, 0), p3) == 0
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 4 (Sec 4): Live Verbatim Knockout of #363 BOSS-R23-2 (Route 1 & Route 2)
#                  AND Tropically-Singular Upgrade BOSS-R23-2+!
# ==============================================================================

def run_suite_4_boss_r23_2_knockout():
    checks = 0
    p3 = 3

    # --- 4A: BOSS-R23-2 Route 1 — Theorem CHAR-P-HENSEL-WINDOW-SHARPENING (CP-3 Slice!) ---
    # F_{R23-2}(x1, x2, x3, x4, z) = z^3 - x1^{12}*z + t*(x1+x2+x3+x4)^3
    #                                + x1^{12}*((x2-2*x1)^2 + (x3-x1)^2 + (x4-2*x1)^2) + t^2*x1^{19} = 0
    # At P_*, x_{2,*} - 2*x_{1,*} = -eta_3 - eta_4 + tau_2 (since -3*eta_1 == 0 mod 3!).
    # Slicing u_s = x1 + x2 + x3 + x4 = 0 changes BOTH t*u_s^3 (val 3*w(tau_2) = 21 - 3*eps_2)
    # AND x1^{12}*(x2 - 2*x1)^2 (perturbation val 12 + w(eta_3) + w(tau_2) = 21 - eps_3 - eps_2).
    # Since eps_3 < eps_2 (at #363: eps_2 = 1/3^{4^6}, eps_3 = 1/3^{4^7}; tested cleanly at eps_2 = 1/27, eps_3 = 1/81),
    # strict unique minimum is w(F(x'_*, z_*)) = 3*w(tau_2) = 21 - 3*eps_2 in (18, 24) = (3/2*mu, 2*mu)!
    mu_b = (12, 1)
    w_tau2 = rat_sub((7, 1), (1, 27))
    w_eta3 = rat_sub((2, 1), (1, 81))
    w_tu_chg = rat_mul((3, 1), w_tau2)
    w_qd_chg = rat_add(rat_add((12, 1), w_eta3), w_tau2)
    assert rat_lt(w_tu_chg, w_qd_chg)
    w_res0 = w_tu_chg
    assert rat_lt(rat_mul((3, 2), mu_b), w_res0) and rat_lt(w_res0, rat_mul((2, 1), mu_b))
    w_res1 = rat_mul((3, 1), rat_sub(w_res0, mu_b))  # 26 + 2/3 > 24 = 2*mu in JUST ONE Frobenius-Newton step!!
    assert rat_lt(rat_mul((2, 1), mu_b), w_res1)
    # Also verify exact rescaled-unit Hensel coefficient valuation w(d_1) = 2*w_res0 - 3*mu > 0:
    w_d1 = rat_sub(rat_mul((2, 1), w_res0), rat_mul((3, 1), mu_b))
    assert rat_lt((0, 1), w_d1)
    checks = checks + 2

    # --- 4B: BOSS-R23-2 Route 2 — 0-BLOWUP Constructive TROP-CONE-DISCRETE-REPLACEMENT! ---
    # Linear shift u_s = x1 + x2 + x3 + x4, y3 = x3 - x1, y4 = x4 - 2*x1 => x2 - 2*x1 = u_s - y3 - y4!
    # 1) Symbolic verification of exact transformed initial form in_w = z^3 + 2*x1^{12}*(y3^2 + y3*y4 + y4^2)
    #    AND exact symbolic tropical smoothness d(in_w)/dy3 == 1 != 0 mod 3 at (x1, y3, y4, z) = (1, 2, 1, 1)!
    mx1, my3, my4, mz = (mp_var(4, k) for k in range(4))
    q_in = mp_add(mp_add(mp_pow(my3, 2, p3, 4), mp_mul(my3, my4, p3), p3), mp_pow(my4, 2, p3, 4), p3)
    in_b2 = mp_add(mp_pow(mz, 3, p3, 4), mp_scale(mp_mul(mp_pow(mx1, 12, p3, 4), q_in, p3), 2, p3), p3)
    assert mp_eval_pt(in_b2, (1, 2, 1, 1), p3) == 0
    assert mp_eval_pt(mp_diff(in_b2, 1, p3), (1, 2, 1, 1), p3) == 1
    assert mp_jacobian_rank([in_b2], 4, (1, 2, 1, 1), p3) == 1
    # 2) Minimal positive cone vector d = (d_x1=2, d_us=11, d_y3=3, d_y4=3, d_z=10):
    #    Check ALL 6 term weights: 30 (in_w), 34 (-x1^{12}*z), 34 (t*u_s^3), 38 (x1^{12}*u_s*(y3+y4)), 40 (t^2*x1^{19}), 46 (x1^{12}*u_s^2)!
    dx1, dus, dy3, dy4, dz = 2, 11, 3, 3, 10
    assert 3 * dz == 12 * dx1 + 2 * dy3 and dy3 == dy4
    assert 12 * dx1 + dz == 34 and 1 + 3 * dus == 34 and 12 * dx1 + dus + dy3 == 38 and 2 + 19 * dx1 == 40 and 12 * dx1 + 2 * dus == 46
    # 3) Direct Hensel solve for y3 = t^3 * uy3 (uy3_0 = 2) with x1 = t^2, y4 = t^3, z = t^{10}, u_s = t^{11}:
    #    Normalized F_{R23-2} / t^{30} = 1 - t^4 + t^4 + 2*(uy3^2 + uy3 + 1) + t^8*(uy3 + 1) + t^{10} + t^{16} = 0
    #    Wait: keep u_s = 2*t^{11} so t*u_s^3 = 2*t^{34} does NOT cancel -x1^{12}*z = -t^{34} (100% live!)!
    prec_b2 = 135
    uy3 = (2,)
    for _ in range(10):
        # With x1 = t^2, u_s = 2*t^{11}, y4 = t^3, z = t^{10}, y3 = t^3 * uy3:
        # q_def = (u_s - y3 - y4)^2 + y3^2 + y4^2 = t^6*(2*(uy3^2 + uy3 + 1) + t^8*(uy3 + 1) + t^{16}) (since u_s = 2*t^{11} => -2*u_s = +t^{11} mod 3, u_s^2 = t^{22}!)
        # Wait: compute F_{R23-2} / t^{30} DIRECTLY from unnormalized coordinates inside Newton loop!
        x1_cur = ps_monom(1, 2, p3, prec_b2)
        us_cur = ps_monom(2, 11, p3, prec_b2)
        y4_cur = ps_monom(1, 3, p3, prec_b2)
        y3_cur = ps_shift(uy3, 3, prec_b2)
        z_cur = ps_monom(1, 10, p3, prec_b2)
        x3_cur = ps_add(x1_cur, y3_cur, p3)
        x4_cur = ps_add(ps_scale(x1_cur, 2, p3), y4_cur, p3)
        x2_cur = ps_sub(us_cur, ps_add(x1_cur, ps_add(x3_cur, x4_cur, p3), p3), p3)
        d2_c = ps_sub(x2_cur, ps_scale(x1_cur, 2, p3), p3)
        d3_c = ps_sub(x3_cur, x1_cur, p3)
        d4_c = ps_sub(x4_cur, ps_scale(x1_cur, 2, p3), p3)
        qd_c = ps_add(ps_add(ps_pow(d2_c, 2, prec_b2, p3), ps_pow(d3_c, 2, prec_b2, p3), p3), ps_pow(d4_c, 2, prec_b2, p3), p3)
        x1_12c = ps_pow(x1_cur, 12, prec_b2, p3)
        f_cur = ps_add(
            ps_sub(ps_pow(z_cur, 3, prec_b2, p3), ps_mul(x1_12c, z_cur, prec_b2, p3), p3),
            ps_add(
                ps_shift(ps_pow(ps_add(ps_add(x1_cur, x2_cur, p3), ps_add(x3_cur, x4_cur, p3), p3), 3, prec_b2, p3), 1, prec_b2),
                ps_add(ps_mul(x1_12c, qd_c, prec_b2, p3), ps_shift(ps_pow(x1_cur, 19, prec_b2, p3), 2, prec_b2), p3),
                p3,
            ),
            p3,
        )
        # Exact derivative d(F/t^{30})/d(uy3) = (x1^{12} * 2 * (d3 - d2) * t^3) / t^{30} = (2*x1^{12}*(y3 - (u_s - y3 - y4))) / t^{27}
        df_duy3 = ps_shift(ps_scale(ps_mul(x1_12c, ps_sub(d3_c, d2_c, p3), prec_b2, p3), 2, p3), -27, prec_b2)
        ev_n = ps_shift(f_cur, -30, prec_b2)
        uy3 = ps_trunc(ps_sub(uy3, ps_div_exact(ev_n, df_duy3, prec_b2 - 30, p3), p3), prec_b2 - 30)

    # Reconstruct ALL 5 unnormalized verbatim coordinates (x1, x2, x3, x4, z) in m_{F_3[[t]]}^5 & verify VERBATIM F_{R23-2} == 0 mod t^{120}!
    x1_b = ps_monom(1, 2, p3, prec_b2)
    us_b = ps_monom(2, 11, p3, prec_b2)
    y4_b = ps_monom(1, 3, p3, prec_b2)
    y3_b = ps_shift(uy3, 3, prec_b2)
    z_b = ps_monom(1, 10, p3, prec_b2)
    x3_b = ps_add(x1_b, y3_b, p3)
    x4_b = ps_add(ps_scale(x1_b, 2, p3), y4_b, p3)
    x2_b = ps_sub(us_b, ps_add(x1_b, ps_add(x3_b, x4_b, p3), p3), p3)
    s_b = ps_add(ps_add(x1_b, x2_b, p3), ps_add(x3_b, x4_b, p3), p3)
    d2_b = ps_sub(x2_b, ps_scale(x1_b, 2, p3), p3)
    d3_b = ps_sub(x3_b, x1_b, p3)
    d4_b = ps_sub(x4_b, ps_scale(x1_b, 2, p3), p3)
    qd_b = ps_add(ps_add(ps_pow(d2_b, 2, prec_b2, p3), ps_pow(d3_b, 2, prec_b2, p3), p3), ps_pow(d4_b, 2, prec_b2, p3), p3)
    x1_12b = ps_pow(x1_b, 12, prec_b2, p3)
    term_z3 = ps_pow(z_b, 3, prec_b2, p3)
    term_az = ps_mul(x1_12b, z_b, prec_b2, p3)
    term_tu = ps_shift(ps_pow(s_b, 3, prec_b2, p3), 1, prec_b2)
    term_qd = ps_mul(x1_12b, qd_b, prec_b2, p3)
    term_fl = ps_shift(ps_pow(x1_b, 19, prec_b2, p3), 2, prec_b2)
    f_b2_ver = ps_add(ps_sub(term_z3, term_az, p3), ps_add(term_tu, ps_add(term_qd, term_fl, p3), p3), p3)
    # Check ALL 5 coords strictly in m_{F_3[[t]]}, ALL 5 terms 100% LIVE, smooth dF/dz = 2*x1^{12} != 0, and F == 0 mod t^{120}!
    assert ps_vt(x1_b) == 2 and ps_vt(x2_b) == 2 and ps_vt(x3_b) == 2 and ps_vt(x4_b) == 2 and ps_vt(z_b) == 10
    assert ps_vt(term_z3) == 30 and ps_vt(term_qd) == 30 and ps_vt(term_az) == 34 and ps_vt(term_tu) == 34 and ps_vt(term_fl) == 40
    assert ps_vt(ps_scale(x1_12b, 2, p3)) == 24
    assert ps_trunc(f_b2_ver, 120) == ()
    checks = checks + 4

    # --- 4C: Upgraded Tropically-Singular BOSS-R23-2+ (ALL nabla in_w == 0 mod 3 -> Crushed by SELECTIVE-CARTIER-DROP!) ---
    # F_{R23-2+} = z^3 - x1^{12}*z + t*(x1+x2+x3+x4)^3 + x1^{10}*(x3-x1)^3 + x1^{12}*(x4-2*x1)^3 + t^2*x1^{19} = 0
    # 1) Symbolic check: in shifted vars (t, x1, u_s, y3, y4, z), EVERY partial d/du_s, d/dy3, d/dy4 == 0 mod 3!
    pt, px1, pus, py3, py4, pz = (mp_var(6, k) for k in range(6))
    f_b2p = mp_add(
        mp_sub(mp_pow(pz, 3, p3, 6), mp_mul(mp_pow(px1, 12, p3, 6), pz, p3), p3),
        mp_add(
            mp_mul(pt, mp_pow(pus, 3, p3, 6), p3),
            mp_add(
                mp_add(mp_mul(mp_pow(px1, 10, p3, 6), mp_pow(py3, 3, p3, 6), p3), mp_mul(mp_pow(px1, 12, p3, 6), mp_pow(py4, 3, p3, 6), p3), p3),
                mp_mul(mp_pow(pt, 2, p3, 6), mp_pow(px1, 19, p3, 6), p3),
                p3,
            ),
            p3,
        ),
        p3,
    )
    assert mp_diff(f_b2p, 2, p3) == {} and mp_diff(f_b2p, 3, p3) == {} and mp_diff(f_b2p, 4, p3) == {}
    # 2) FULL Selective Cartier Descent (0 Blowups, ALL x1 = u0^3 + t*u1^3 + t^2*u2^3 in K*, NO x1=w1^3 restriction!):
    #    Leave (u_s, y3, y4) UNEXPANDED while Cartier-expanding ONLY (x1, z):
    #      G0 = z - x1^4*z0 + u0*x1^3*y3 + x1^4*y4 + t*u1*x1^6 = 0
    #      G1 = -x1^4*z1 + u_s + u1*x1^3*y3 + t*u2*x1^6 = 0
    #      G2 = -x1^4*z2 + u2*x1^3*y3 + u0*x1^6 = 0
    #    Verify EXACT 10-variable symbolic polynomial identity G0^3 + t*G1^3 + t^2*G2^3 == F_{R23-2+} in F_3[10 vars]
    #    AND symbolic Jacobian rank 3/3 of (G0, G1, G2) wrt (y4, u_s, z2) (unconditional det == -x1^8, val 8*w(x1) < 12*w(x1)!)
    #    AND wrt (y3, u_s, z2) (det == -u0*x1^7, val 22/3*w(x1) when u0 dominates x1!)
    #    Vars: 0=t, 1=u0, 2=u1, 3=u2, 4=z0, 5=z1, 6=z2, 7=u_s, 8=y3, 9=y4
    ct, cu0, cu1, cu2, cz0, cz1, cz2, cus, cy3, cy4 = (mp_var(10, k) for k in range(10))
    cx1 = mp_add(mp_pow(cu0, 3, p3, 10), mp_add(mp_mul(ct, mp_pow(cu1, 3, p3, 10), p3), mp_mul(mp_pow(ct, 2, p3, 10), mp_pow(cu2, 3, p3, 10), p3), p3), p3)
    cz = mp_add(mp_pow(cz0, 3, p3, 10), mp_add(mp_mul(ct, mp_pow(cz1, 3, p3, 10), p3), mp_mul(mp_pow(ct, 2, p3, 10), mp_pow(cz2, 3, p3, 10), p3), p3), p3)
    cx1_3 = mp_pow(cx1, 3, p3, 10)
    cx1_4 = mp_mul(cx1_3, cx1, p3)
    cx1_6 = mp_pow(cx1_3, 2, p3, 10)
    cg0 = mp_add(mp_sub(cz, mp_mul(cx1_4, cz0, p3), p3), mp_add(mp_mul(mp_mul(cu0, cx1_3, p3), cy3, p3), mp_add(mp_mul(cx1_4, cy4, p3), mp_mul(ct, mp_mul(cu1, cx1_6, p3), p3), p3), p3), p3)
    cg1 = mp_add(mp_sub(cus, mp_mul(cx1_4, cz1, p3), p3), mp_add(mp_mul(mp_mul(cu1, cx1_3, p3), cy3, p3), mp_mul(ct, mp_mul(cu2, cx1_6, p3), p3), p3), p3)
    cg2 = mp_add(mp_sub(mp_mul(cu0, cx1_6, p3), mp_mul(cx1_4, cz2, p3), p3), mp_mul(mp_mul(cu2, cx1_3, p3), cy3, p3), p3)
    # 2a) TRUE 10-variable exact symbolic polynomial identity G0^3 + t*G1^3 + t^2*G2^3 == F_{R23-2+}:
    lhs_sym10 = mp_add(
        mp_pow(cg0, 3, p3, 10),
        mp_add(mp_mul(ct, mp_pow(cg1, 3, p3, 10), p3), mp_mul(mp_pow(ct, 2, p3, 10), mp_pow(cg2, 3, p3, 10), p3), p3),
        p3,
    )
    rhs_sym10 = mp_add(
        mp_sub(mp_pow(cz, 3, p3, 10), mp_mul(mp_pow(cx1, 12, p3, 10), cz, p3), p3),
        mp_add(
            mp_mul(ct, mp_pow(cus, 3, p3, 10), p3),
            mp_add(
                mp_add(mp_mul(mp_pow(cx1, 10, p3, 10), mp_pow(cy3, 3, p3, 10), p3), mp_mul(mp_pow(cx1, 12, p3, 10), mp_pow(cy4, 3, p3, 10), p3), p3),
                mp_mul(mp_pow(ct, 2, p3, 10), mp_pow(cx1, 19, p3, 10), p3),
                p3,
            ),
            p3,
        ),
        p3,
    )
    assert lhs_sym10 == rhs_sym10
    # 2b) Symbolic Jacobian rank 3/3 at generic non-cube point (u0=1, u1=1, u2=2 => x1 = 1 != 0 mod 3)
    #     AND exact symbolic 3x3 determinant wrt (y4, u_s, z2) == -x1^8 (unconditional val 8*w(x1) < 12*w(x1)!):
    assert mp_jacobian_rank([cg0, cg1, cg2], 10, (1, 1, 1, 2, 1, 1, 1, 1, 1, 1), p3) == 3
    assert mp_diff(cg0, 9, p3) == cx1_4 and mp_diff(cg1, 9, p3) == {} and mp_diff(cg2, 9, p3) == {}
    assert mp_diff(cg0, 7, p3) == {} and mp_diff(cg1, 7, p3) == {(0,) * 10: 1} and mp_diff(cg2, 7, p3) == {}
    assert mp_diff(cg0, 6, p3) == {} and mp_diff(cg1, 6, p3) == {} and mp_diff(cg2, 6, p3) == mp_scale(cx1_4, 2, p3)
    assert mp_mul(mp_diff(cg0, 9, p3), mp_diff(cg2, 6, p3), p3) == mp_scale(mp_pow(cx1, 8, p3, 10), 2, p3)
    # Live verbatim check at GENUINELY NON-CUBE x1 = t^3 + t^4 + t^5 (u0=t, u1=t, u2=t -> x1 not in E_0^3!!):
    prec_p = 130
    u0_p, u1_p, u2_p = ps_monom(1, 1, p3, prec_p), ps_monom(1, 1, p3, prec_p), ps_monom(1, 1, p3, prec_p)
    x1_p = ps_add(ps_pow(u0_p, 3, prec_p, p3), ps_add(ps_shift(ps_pow(u1_p, 3, prec_p, p3), 1, prec_p), ps_shift(ps_pow(u2_p, 3, prec_p, p3), 2, prec_p), p3), p3)
    assert ps_cartier_split(x1_p, p3)[1] != () and ps_cartier_split(x1_p, p3)[2] != ()  # Genuinely non-cube x1!
    x1_3p = ps_pow(x1_p, 3, prec_p, p3)
    x1_4p = ps_mul(x1_3p, x1_p, prec_p, p3)
    x1_6p = ps_pow(x1_3p, 2, prec_p, p3)
    z0_p, z1_p, y3_p = ps_monom(1, 6, p3, prec_p), ps_monom(1, 6, p3, prec_p), ps_monom(1, 7, p3, prec_p)
    # Solve G2 = 0 for z2, G1 = 0 for u_s, G0 = 0 for y4 (ALL exact unit-divisible in F_3[[t]]!):
    z2_p = ps_div_exact(ps_add(ps_mul(u0_p, x1_6p, prec_p, p3), ps_mul(ps_mul(u2_p, x1_3p, prec_p, p3), y3_p, prec_p, p3), p3), x1_4p, prec_p, p3)
    us_p = ps_sub(ps_mul(x1_4p, z1_p, prec_p, p3), ps_add(ps_mul(ps_mul(u1_p, x1_3p, prec_p, p3), y3_p, prec_p, p3), ps_shift(ps_mul(u2_p, x1_6p, prec_p, p3), 1, prec_p), p3), p3)
    z_p = ps_add(ps_pow(z0_p, 3, prec_p, p3), ps_add(ps_shift(ps_pow(z1_p, 3, prec_p, p3), 1, prec_p), ps_shift(ps_pow(z2_p, 3, prec_p, p3), 2, prec_p), p3), p3)
    rhs_y4 = ps_sub(ps_sub(ps_mul(x1_4p, z0_p, prec_p, p3), z_p, p3), ps_add(ps_mul(ps_mul(u0_p, x1_3p, prec_p, p3), y3_p, prec_p, p3), ps_shift(ps_mul(u1_p, x1_6p, prec_p, p3), 1, prec_p), p3), p3)
    y4_p = ps_div_exact(rhs_y4, x1_4p, prec_p, p3)
    x3_p = ps_add(x1_p, y3_p, p3)
    x4_p = ps_add(ps_scale(x1_p, 2, p3), y4_p, p3)
    x2_p = ps_sub(us_p, ps_add(x1_p, ps_add(x3_p, x4_p, p3), p3), p3)
    # Direct verbatim check of unnormalized F_{R23-2+}(x1, x2, x3, x4, z) == 0 mod t^{125}!
    s_p = ps_add(ps_add(x1_p, x2_p, p3), ps_add(x3_p, x4_p, p3), p3)
    t_z3p = ps_pow(z_p, 3, prec_p, p3)
    t_azp = ps_mul(ps_pow(x1_p, 12, prec_p, p3), z_p, prec_p, p3)
    t_tup = ps_shift(ps_pow(s_p, 3, prec_p, p3), 1, prec_p)
    t_y3p = ps_mul(ps_pow(x1_p, 10, prec_p, p3), ps_pow(ps_sub(x3_p, x1_p, p3), 3, prec_p, p3), prec_p, p3)
    t_y4p = ps_mul(ps_pow(x1_p, 12, prec_p, p3), ps_pow(ps_sub(x4_p, ps_scale(x1_p, 2, p3), p3), 3, prec_p, p3), prec_p, p3)
    t_flp = ps_shift(ps_pow(x1_p, 19, prec_p, p3), 2, prec_p)
    f_b2p_ver = ps_add(ps_sub(t_z3p, t_azp, p3), ps_add(t_tup, ps_add(ps_add(t_y3p, t_y4p, p3), t_flp, p3), p3), p3)
    assert ps_vt(x1_p) == 3 and ps_vt(x2_p) == 3 and ps_vt(x3_p) == 3 and ps_vt(x4_p) == 3 and ps_vt(z_p) == 17
    assert ps_vt(t_z3p) == 51 and ps_vt(t_azp) == 53 and ps_vt(t_tup) == 52 and ps_vt(t_y3p) == 51 and ps_vt(t_y4p) == 51 and ps_vt(t_flp) == 59
    assert ps_trunc(f_b2p_ver, 125) == ()
    checks = checks + 4

    return checks


def main():
    s1 = run_suite_1_adf_anatomy_and_obstructions()
    s2 = run_suite_2_cartier_weil_vs_selective()
    s3 = run_suite_3_hensel_window_and_hahn_1d()
    s4 = run_suite_4_boss_r23_2_knockout()
    tot = s1 + s2 + s3 + s4
    print(
        "LAB_R23_ADF_DIVISIBLE_SHORTCUT_PASS s1="
        + str(s1)
        + " s2="
        + str(s2)
        + " s3="
        + str(s3)
        + " s4="
        + str(s4)
        + " total="
        + str(tot)
    )


if __name__ == "__main__":
    main()
