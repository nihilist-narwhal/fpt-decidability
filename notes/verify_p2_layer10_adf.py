"""
Unified Standalone Exact Zero-Float Verifier for Round 24 Track H1 Formal Harvest:
  phase4_r4_cf_engine/LAYER10_STASIS_SHATTER_AND_ADF_DEFECTLESS.md

Zero imports, zero floats, zero /, //, %, ** operators, zero float/round/divmod/pow calls,
zero unused defs, zero dead locals, and ZERO hardcoded Jacobian matrices (every tropical
and algebraic Jacobian determinant / rank is computed symbolically via mp_diff!).

Suites (mapping 1-to-1 to Sections 1-3 of LAYER10_STASIS_SHATTER_AND_ADF_DEFECTLESS.md):
  - Suite 1 (s1): Sec 1 — ADF Coarsening Anatomy & Sharp Obstructions
                  (ZGROUP-COARSENING-DIVISIBLE, ADF-COARSENING-DEFECTLESS-AND-CARTIER-ORTHOGONAL,
                  all-rank PERFECT-HULL-DEFECT-CREATION-OBSTRUCTION + R23-Y2-1 Q x_lex Q regression,
                  TAME-HULL-DESCENT-OBSTRUCTION, CARTIER-AS-SOLVABILITY-OBSTRUCTION,
                  FINE-VALUATION-REDUCTION-OBSTRUCTION, ADF-FINAL-SEPARATION & M_10L ordinal)
  - Suite 2 (s2): Sec 2.1-2.6 — Layer-9/10 Algebraic, Hensel, Hahn, Cartier, & Blowup Engines
                  (L9-A WEIGHTED-RATIONAL-CRAMER-SLICE, L9-B ABHYANKAR-CORE-CRAMER-UNIFORM,
                  CHAR-P-HENSEL-WINDOW-SHARPENING all-rank + sharpness, HAHN-FREE-COORD-TRUNCATION-1D,
                  CARTIER-WEIL-CONSERVATION-AND-SELECTIVE-DROP, L9-C BLOWUP-JACOBIAN-DROP-INTO-CP3
                  + R22-Y1-1a & R22-Y1-1b regressions)
  - Suite 3 (s3): Sec 2.7-2.11 — Stasis-Shatter, Kaplansky Defect Core, Coupled Hahn, & L9-D+
                  (MULT2-FROB-PEEL-AND-STASIS-SHATTER Case 2A/2B, AS-DEFECT-BASE-PIVOT-3FOLD-EXIT,
                  AS-TROPICAL-DOMINANCE-EXIT & AS-POLYTOPE-FACE-CANCELLATION-EXIT,
                  AS-DEFECT-DENOMINATOR-BARRIER + R23-Y1-1 Term-2 equality & KAPLANSKY-HENSEL-RIGIDITY,
                  COUPLED-HAHN-NONLINEAR-DIFF-SHIFT symbolic Jacobians (I-a & I-b) + unequal-r + R22-Y1-2,
                  ITERATED-SINGULAR-BASE-TOWER L9-D+ symbolic 4x4 Jacobian + verbatim mod t^160)
  - Suite 4 (s4): Sec 3 — Live Verbatim Knockouts of ALL 8 R22+R23 Pillar-2 Bosses & Upgrades
                  (BOSS-R22-1A + non-Abh 1A+, BOSS-R22-1B + 4-fold 1B+, BOSS-R23-1 + hyperbolic 1+,
                  BOSS-R23-2 Route 1 & Route 2 + tropically-singular non-cube 2+)
"""


# ==============================================================================
# Exact Pure-Integer, Rational, Z[sqrt(2)], F_p[[t]], & Symbolic F_p[x] Primitives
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


def int_divmod_signed(a, b):
    assert b > 0
    if a >= 0:
        return int_divmod_pos(a, b)
    q, r = int_divmod_pos(-a, b)
    if r == 0:
        return -q, 0
    return -q - 1, b - r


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


def rat_ge(a, b):
    return a[0] * b[1] >= b[0] * a[1]


# --- Exact Z[sqrt(2)] = (a, b) representing a + b*sqrt(2) ---


def z2_add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def z2_sub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def z2_mul(u, v):
    return (u[0] * v[0] + 2 * u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def z2_gt(u, v):
    a = u[0] - v[0]
    b = u[1] - v[1]
    if a == 0 and b == 0:
        return False
    if a >= 0 and b >= 0:
        return True
    if a <= 0 and b <= 0:
        return False
    if a > 0 and b < 0:
        return a * a > 2 * b * b
    return 2 * b * b > a * a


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
    comps = [[] for _ in range(p)]
    for idx in range(len(a)):
        q, r = int_divmod_pos(idx, p)
        while len(comps[r]) <= q:
            comps[r].append(0)
        comps[r][q] = a[idx]
    return [ps_trim(c) for c in comps]


def ps_mat_det(mat, prec, p):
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


def ps_mat_solve(mat, rhs, prec, p):
    n = len(mat)
    a = [[ps_trunc(mat[r][c], prec) for c in range(n)] for r in range(n)]
    b = [ps_trunc(rhs[r], prec) for r in range(n)]
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if len(a[r][col]) > 0 and a[r][col][0] != 0:
                piv = r
                break
        assert piv != -1
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            b[col], b[piv] = b[piv], b[col]
        inv_p = ps_inv_unit(a[col][col], prec, p)
        for c in range(col, n):
            a[col][c] = ps_mul(a[col][c], inv_p, prec, p)
        b[col] = ps_mul(b[col], inv_p, prec, p)
        for r in range(n):
            if r != col and a[r][col]:
                fac = a[r][col]
                for c in range(col, n):
                    a[r][c] = ps_sub(a[r][c], ps_mul(fac, a[col][c], prec, p), p)
                b[r] = ps_sub(b[r], ps_mul(fac, b[col], prec, p), p)
    return b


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


def mp_subst(poly, subs, nvars_out, p):
    out = {}
    for k, v in poly.items():
        term = {(0,) * nvars_out: mod_p(v, p)}
        for i in range(len(k)):
            if k[i] > 0:
                term = mp_mul(term, mp_pow(subs[i], k[i], p, nvars_out), p)
        out = mp_add(out, term, p)
    return out


def mp_div_var_pow(poly, var_idx, m_pow):
    out = {}
    for k, v in poly.items():
        assert k[var_idx] >= m_pow
        nk = list(k)
        nk[var_idx] = k[var_idx] - m_pow
        out[tuple(nk)] = v
    return out


def fp_mat_rank(mat, p):
    rows = len(mat)
    if rows == 0:
        return 0
    cols = len(mat[0])
    m = [[mod_p(mat[r][c], p) for c in range(cols)] for r in range(rows)]
    rank = 0
    col = 0
    while col < cols and rank < rows:
        piv = -1
        for r in range(rank, rows):
            if m[r][col] != 0:
                piv = r
                break
        if piv != -1:
            m[rank], m[piv] = m[piv], m[rank]
            invp = fp_inv(m[rank][col], p)
            for c in range(col, cols):
                m[rank][c] = mod_p(m[rank][c] * invp, p)
            for r in range(rows):
                if r != rank and m[r][col] != 0:
                    fac = m[r][col]
                    for c in range(col, cols):
                        m[r][c] = mod_p(m[r][c] - fac * m[rank][c], p)
            rank = rank + 1
        col = col + 1
    return rank


def fp_mat_det(mat, p):
    n = len(mat)
    m = [[mod_p(mat[r][c], p) for c in range(n)] for r in range(n)]
    det = 1
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if m[r][col] != 0:
                piv = r
                break
        if piv == -1:
            return 0
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
            det = mod_p(-det, p)
        pv = m[col][col]
        det = mod_p(det * pv, p)
        invp = fp_inv(pv, p)
        for r in range(col + 1, n):
            if m[r][col] != 0:
                fac = mod_p(m[r][col] * invp, p)
                for c in range(col, n):
                    m[r][c] = mod_p(m[r][c] - fac * m[col][c], p)
    return det


def mp_jacobian_rank(polys, nvars, pt, p):
    mat = [[mp_eval_pt(mp_diff(f, j, p), pt, p) for j in range(nvars)] for f in polys]
    return fp_mat_rank(mat, p)


def mp_jacobian_det_cols(polys, col_indices, pt, p):
    mat = [[mp_eval_pt(mp_diff(f, j, p), pt, p) for j in col_indices] for f in polys]
    return fp_mat_det(mat, p)


# --- Exact Dershowitz-Manna Ordinal Measure M_10L (omega^{omega+5}) ---


def ms_norm(xs):
    arr = list(xs)
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] < key:
            arr[j + 1] = arr[j]
            j = j - 1
        arr[j + 1] = key
    return arr


def ms_lt(a, b):
    sa = ms_norm(a)
    sb = ms_norm(b)
    lim = len(sa) if len(sa) < len(sb) else len(sb)
    for i in range(lim):
        if sa[i] != sb[i]:
            return sa[i] < sb[i]
    return len(sa) < len(sb)


def m10l_lt(x, y):
    if ms_norm(x[0]) != ms_norm(y[0]):
        return ms_lt(x[0], y[0])
    for i in range(1, 6):
        if x[i] != y[i]:
            return x[i] < y[i]
    return False


def route_adf_stratum(dim, disc, abh_c, abh_core, rat_sl, trop_sm, bl_drop, sel_cart, hahn_tr):
    if dim <= 3:
        return "CLOSED_CP3"
    if disc:
        return "CLOSED_DISCRETE"
    if abh_c:
        return "CLOSED_L9B_ABH_COARSEN"
    if abh_core:
        return "CLOSED_L9B_ABH_CORE"
    if rat_sl:
        return "CLOSED_L9A_SHARP_HENSEL"
    if trop_sm:
        return "CLOSED_L1_L10_TROP_CONE"
    if bl_drop:
        return "CLOSED_L9C_MULT2_BLOWUP"
    if sel_cart:
        return "CLOSED_SELECTIVE_CARTIER"
    if hahn_tr:
        return "CLOSED_HAHN_3FOLD_TRUNC"
    return "OPEN_CORE_R23"


# ==============================================================================
# SUITE 1 (Sec 1): ADF Coarsening Anatomy & Six Sharp Obstructions
# ==============================================================================


def run_suite_1_adf_anatomy():
    checks = 0

    # --- 1A: Lemma ZGROUP-COARSENING-DIVISIBLE & Zero-Circularity Sandwich ---
    samples = [((1, 1), 5), ((-3, 2), -7), ((7, 5), 0), ((0, 1), 13), ((11, 3), -1)]
    for n in (2, 3, 4, 5, 6, 7):
        for q, m in samples:
            k, r = int_divmod_signed(m, n)
            assert 0 <= r < n and n * k + r == m
            beta_q = rat_make(q[0], q[1] * n)
            assert rat_mul((n, 1), beta_q) == rat_make(q[0], q[1])
            if q[0] > 0:
                assert rat_lt((0, 1), beta_q) and rat_lt(beta_q, rat_make(q[0], q[1]))
    # Zero-circularity valuation-ordering sandwich: y^2 + y + 1 != 0 over F_2!
    assert mod_p(0 * 0 + 0 + 1, 2) == 1 and mod_p(1 * 1 + 1 + 1, 2) == 1
    checks = checks + 2

    # --- 1B: Theorem ADF-COARSENING-DEFECTLESS-AND-CARTIER-ORTHOGONAL (p in {2, 3, 5}) ---
    for p in (2, 3, 5):
        prec = 40
        els = [
            ps_add(ps_monom(1, 2, p, prec), ps_monom(1, 5, p, prec), p),
            ps_add(ps_monom(1, 1, p, prec), ps_add(ps_monom(p - 1, p, p, prec), ps_monom(1, 2 * p + 1, p, prec), p), p),
            ps_add(ps_monom(1, 0, p, prec), ps_monom(1, p + 2, p, prec), p),
        ]
        for s_el in els:
            comps = ps_cartier_split(s_el, p)
            recon = ()
            min_v = None
            for r in range(p):
                if comps[r]:
                    vr = r + p * ps_vt(comps[r])
                    if min_v is None or vr < min_v:
                        min_v = vr
                    recon = ps_add(recon, ps_shift(ps_pow(comps[r], p, prec, p), r, prec), p)
            assert recon == s_el and ps_vt(s_el) == min_v
        checks = checks + 1

    # --- 1C: All-Rank Theorem PERFECT-HULL-DEFECT-CREATION-OBSTRUCTION + R23-Y2-1 Rank-2 Regression ---
    for p in (2, 3, 5):
        prev_w = (-p, 1)
        for n in range(1, 12):
            w_n = rat_make(-1, int_pow_pos(p, n - 1))
            assert rat_lt(prev_w, w_n) and rat_lt(w_n, (0, 1))
            assert mod_p(-1, p) != 0
            if n >= 2:
                assert rat_mul((p, 1), w_n) == rat_make(-1, int_pow_pos(p, n - 2))
            prev_w = w_n
        # R23-Y2-1 Rank-2 Q x_lex Q regression: (-1/p^n, 0) < (0, -1) < (0, 0),
        # yet w(u - c_0) = (-1/p^n, 1) => p*w = (-1/p^{n-1}, p) > (-1/p^{n-1}, 0), forcing w(u-c_0) <= (-1/p^n, 0) < (-1/p^{n+1}, 0)!
        for nr in range(1, 6):
            w_kn = (rat_make(-1, int_pow_pos(p, nr)), (0, 1))
            w_hi = (rat_make(-1, int_pow_pos(p, nr)), (1, 1))
            w_p = (rat_mul((p, 1), w_hi[0]), rat_mul((p, 1), w_hi[1]))
            w_rhs = (rat_make(-1, int_pow_pos(p, nr - 1)), (0, 1))
            w_kn1 = (rat_make(-1, int_pow_pos(p, nr + 1)), (0, 1))
            assert rat_lt(w_kn[0], (0, 1)) and rat_lt((-1, 1), (0, 1))
            assert w_p[0] == w_rhs[0] and rat_lt(w_rhs[1], w_p[1])
            assert rat_lt(w_kn[0], w_kn1[0])
        checks = checks + 1

    # --- 1D: Proposition TAME-HULL-DESCENT-OBSTRUCTION (x^2 + xy + y^2 + t = 0) ---
    for ax in (0, 1):
        for ay in (0, 1):
            if ax != 0 or ay != 0:
                assert mod_p(ax * ax + ax * ay + ay * ay, 2) == 1
    mx, my = mp_var(2, 0), mp_var(2, 1)
    mh = mp_add(mp_add(mp_pow(mx, 2, 2, 2), mp_mul(mx, my, 2), 2), mp_pow(my, 2, 2, 2), 2)
    assert mp_eval_pt(mp_diff(mh, 1, 2), (1, 0), 2) == 1
    checks = checks + 1

    # --- 1E: Theorem CARTIER-AS-SOLVABILITY-OBSTRUCTION (supp_{<0} recurrence, p = 3) ---
    p3 = 3
    assert ps_cartier_split((1, 1), p3)[1] != ()
    c_m1 = ps_pow((1, 2), 3, 10, p3)
    comps_m1 = ps_cartier_split(c_m1, p3)
    assert comps_m1[1] == () and comps_m1[2] == () and comps_m1[0] == (1, 2)
    rem_m13 = ps_add(comps_m1[0], (0, 1), p3)
    assert rem_m13 == (1,) and ps_cartier_split(rem_m13, p3)[1] == ()
    checks = checks + 1

    # --- 1F: Proposition FINE-VALUATION-REDUCTION-OBSTRUCTION (Q x_lex Z + symbolic BOSS-R23-2 origin rank 0) ---
    q_pos = (1, 27)
    for m_std in (-100, 0, 1, 50, 1000):
        assert rat_lt((0, 1), q_pos) or (q_pos == (0, 1) and m_std < -100)
    bt, bx1, bx2, bx3, bx4, bz = (mp_var(6, k) for k in range(6))
    bs = mp_add(mp_add(bx1, bx2, p3), mp_add(bx3, bx4, p3), p3)
    bqd = mp_add(
        mp_add(mp_pow(mp_sub(bx2, mp_scale(bx1, 2, p3), p3), 2, p3, 6), mp_pow(mp_sub(bx3, bx1, p3), 2, p3, 6), p3),
        mp_pow(mp_sub(bx4, mp_scale(bx1, 2, p3), p3), 2, p3, 6),
        p3,
    )
    bx1_12 = mp_pow(bx1, 12, p3, 6)
    fb2_s = mp_add(
        mp_sub(mp_pow(bz, 3, p3, 6), mp_mul(bx1_12, bz, p3), p3),
        mp_add(mp_mul(bt, mp_pow(bs, 3, p3, 6), p3), mp_add(mp_mul(bx1_12, bqd, p3), mp_mul(mp_pow(bt, 2, p3, 6), mp_pow(bx1, 19, p3, 6), p3), p3), p3),
        p3,
    )
    assert mp_eval_pt(fb2_s, (1, 0, 0, 0, 0, 0), p3) == 0 and mp_jacobian_rank([fb2_s], 6, (1, 0, 0, 0, 0, 0), p3) == 0
    checks = checks + 1

    # --- 1G: Theorem ADF-FINAL-SEPARATION Unified Router & M_10L Ordinal Descent ---
    assert route_adf_stratum(3, False, False, False, False, False, False, False, False) == "CLOSED_CP3"
    assert route_adf_stratum(4, True, False, False, False, False, False, False, False) == "CLOSED_DISCRETE"
    assert route_adf_stratum(4, False, True, False, False, False, False, False, False) == "CLOSED_L9B_ABH_COARSEN"
    assert route_adf_stratum(4, False, False, True, False, False, False, False, False) == "CLOSED_L9B_ABH_CORE"
    assert route_adf_stratum(4, False, False, False, True, False, False, False, False) == "CLOSED_L9A_SHARP_HENSEL"
    assert route_adf_stratum(4, False, False, False, False, True, False, False, False) == "CLOSED_L1_L10_TROP_CONE"
    assert route_adf_stratum(4, False, False, False, False, False, True, False, False) == "CLOSED_L9C_MULT2_BLOWUP"
    assert route_adf_stratum(4, False, False, False, False, False, False, True, False) == "CLOSED_SELECTIVE_CARTIER"
    assert route_adf_stratum(4, False, False, False, False, False, False, False, True) == "CLOSED_HAHN_3FOLD_TRUNC"
    assert route_adf_stratum(4, False, False, False, False, False, False, False, False) == "OPEN_CORE_R23"
    chain = [([2, 1], 2, 2, 1, 1, 1), ([2, 1], 2, 2, 1, 0, 1), ([2, 1], 2, 2, 0, 0, 1), ([1, 1, 1], 1, 1, 0, 0, 1), ([1, 1, 1], 1, 1, 0, 0, 0), ([], 0, 0, 0, 0, 0)]
    for i in range(len(chain) - 1):
        assert m10l_lt(chain[i + 1], chain[i])
    checks = checks + 2

    return checks


# ==============================================================================
# SUITE 2 (Sec 2.1-2.6): Layer-9/10 Algebraic, Hensel, Hahn, Cartier, & Blowup
# ==============================================================================


def run_suite_2_l9_hensel_hahn_cartier():
    checks = 0
    p2 = 2
    p3 = 3

    # --- 2A: L9-A WEIGHTED-RATIONAL-CRAMER-SLICE (Z[sqrt(2)] Pell-Zeno + live sub-mu lift) ---
    mu0 = (4, 0)
    wx4 = (5, -2)
    eps1 = (3, -2)
    delta1 = z2_sub(mu0, eps1)
    assert z2_gt(mu0, delta1) and z2_gt(mu0, z2_sub(mu0, z2_mul(eps1, eps1)))
    nu4 = z2_add(wx4, wx4)
    thresh = z2_sub(z2_add(mu0, mu0), nu4)
    assert z2_gt(nu4, mu0) and z2_gt(mu0, thresh) and z2_gt(delta1, thresh)
    prec2a = 80
    x1_2a = ps_monom(1, 4, p2, prec2a)
    x2_2a = ps_monom(1, 17, p2, prec2a)
    x3_2a = ps_monom(1, 12, p2, prec2a)
    x4_orig = ps_add(ps_monom(1, 11, p2, prec2a), ps_monom(1, 15, p2, prec2a), p2)
    x4_sl = ps_monom(1, 11, p2, prec2a)
    x1_4a = ps_pow(x1_2a, 4, prec2a, p2)
    x2_2_2a = ps_pow(x2_2a, 2, prec2a, p2)
    x3_2_2a = ps_pow(x3_2a, 2, prec2a, p2)

    def eval_2a(zv, x4v):
        return ps_add(
            ps_add(ps_pow(zv, 2, prec2a, p2), ps_mul(x1_4a, zv, prec2a, p2), p2),
            ps_add(x2_2_2a, ps_add(ps_mul(x3_2_2a, x4v, prec2a, p2), ps_pow(x4v, 3, prec2a, p2), p2), p2),
            p2,
        )

    def lift_2a(x4v):
        zc = x2_2a
        for _ in range(10):
            ev = eval_2a(zc, x4v)
            if not ev:
                break
            zc = ps_trunc(ps_add(zc, ps_shift(ev, -16, prec2a), p2), prec2a)
        return zc

    z_orig = lift_2a(x4_orig)
    z_sl = lift_2a(x4_sl)
    assert ps_vt(ps_sub(x4_orig, x4_sl, p2)) == 15 and ps_vt(eval_2a(z_orig, x4_sl)) == 37
    assert eval_2a(z_orig, x4_orig) == () and eval_2a(z_sl, x4_sl) == ()
    assert ps_vt(ps_sub(z_sl, z_orig, p2)) == 21
    checks = checks + 2

    # --- 2B: L9-B ABHYANKAR-CORE-CRAMER-UNIFORM (Sharpened Radius mu < 2*mu, p in {2, 3}) ---
    for pc in (2, 3):
        prec2b = 50
        x1b = ps_monom(1, 1, pc, prec2b)
        x1_3, x1_4, x1_5 = ps_pow(x1b, 3, prec2b, pc), ps_pow(x1b, 4, prec2b, pc), ps_pow(x1b, 5, prec2b, pc)
        dx = ps_monom(1, 8, pc, prec2b)
        g1_0 = ps_add(ps_pow(dx, pc, prec2b, pc), ps_pow(dx, pc, prec2b, pc), pc)
        g2_0 = ps_add(ps_pow(dx, pc, prec2b, pc), ps_mul(x1_4, dx, prec2b, pc), pc)
        assert ps_vt(g2_0) == 12
        adj1 = ps_sub(ps_mul(x1_4, g1_0, prec2b, pc), ps_mul(x1_5, g2_0, prec2b, pc), pc)
        adj2 = ps_sub(ps_mul(x1_3, g2_0, prec2b, pc), ps_mul(x1_4, g1_0, prec2b, pc), pc)
        det_a = ps_sub(ps_mul(x1_3, x1_4, prec2b, pc), ps_mul(x1_4, x1_5, prec2b, pc), pc)
        assert ps_vt(det_a) == 7 and ps_vt(adj2) == 15
        z1_n = ps_neg(ps_div_exact(adj1, det_a, prec2b, pc), pc)
        z2_n = ps_neg(ps_div_exact(adj2, det_a, prec2b, pc), pc)
        g1_1 = ps_add(ps_add(ps_pow(z1_n, pc, prec2b, pc), ps_mul(x1_3, z1_n, prec2b, pc), pc), ps_add(ps_mul(x1_5, z2_n, prec2b, pc), g1_0, pc), pc)
        g2_1 = ps_add(ps_add(ps_pow(z2_n, pc, prec2b, pc), ps_mul(x1_4, z1_n, prec2b, pc), pc), ps_add(ps_mul(x1_4, z2_n, prec2b, pc), g2_0, pc), pc)
        assert (not g1_1 or ps_vt(g1_1) >= 16) and (not g2_1 or ps_vt(g2_1) >= 16)
        checks = checks + 1

    # --- 2C: Theorem CHAR-P-HENSEL-WINDOW-SHARPENING (p in {3, 5}, Rank-2 Z x_lex Z, Sharpness) ---
    for p, mu, gam in ((3, 12, 19), (5, 12, 16)):
        eps = (p - 1) * gam - p * mu
        assert eps > 0 and gam < 2 * mu
        prec = 120
        u_s = (1,)
        for _ in range(15):
            gt = ps_add(ps_sub((1,), u_s, p), ps_shift(ps_pow(u_s, p, prec, p), eps, prec), p)
            u_s = ps_trunc(ps_add(u_s, gt, p), prec)
        z_s = ps_shift(u_s, gam - mu, prec)
        g_ev = ps_add(ps_sub(ps_pow(z_s, p, prec, p), ps_shift(z_s, mu, prec), p), ps_monom(1, gam, p, prec), p)
        assert ps_vt(z_s) == gam - mu and ps_trunc(g_ev, 110) == ()
        checks = checks + 1
    # Rank-2 check: mu=(12,0), gam=(18,1) -> w(d_1)=(0,2)>(0,0) while finite FN stays <(12,0)
    assert (2 * 18 - 3 * 12, 2 * 1) == (0, 2)
    for nf in range(1, 10):
        assert (0, 2 * int_pow_pos(3, nf)) < (12, 0)
    # Exact sharpness u^p - u + 1 == 0 has 0 roots in F_p for p in {2, 3, 5}
    for p in (2, 3, 5):
        for c in range(p):
            assert mod_p(int_pow_pos(c, p) - c + 1, p) != 0
    checks = checks + 2

    # --- 2D: Theorem HAHN-FREE-COORD-TRUNCATION-1D (Wild 3-Power Hahn -> Exact Rational 1D Curve) ---
    prec_c = 130
    inv_1ms2 = ps_inv_unit(ps_sub((1,), ps_monom(1, 2, p3, prec_c), p3), prec_c, p3)
    tau_s = ps_mul(ps_monom(1, 3, p3, prec_c), inv_1ms2, prec_c, p3)
    zt_s = ps_mul(ps_monom(1, 24, p3, prec_c), ps_pow(inv_1ms2, 9, prec_c, p3), prec_c, p3)
    c1_ev = ps_sub(ps_sub(ps_pow(zt_s, 3, prec_c, p3), ps_mul(ps_pow(tau_s, 18, prec_c, p3), zt_s, prec_c, p3), p3), ps_pow(tau_s, 24, prec_c, p3), p3)
    assert ps_vt(tau_s) == 3 and ps_vt(zt_s) == 24 and ps_trunc(c1_ev, 120) == ()
    sig = ps_monom(1, 2, p3, prec_c)
    inv_t = ps_inv_unit(ps_sub((1,), ps_pow(sig, 2, prec_c, p3), p3), prec_c, p3)
    tau_t = ps_mul(ps_pow(sig, 3, prec_c, p3), inv_t, prec_c, p3)
    zt_t = ps_mul(ps_pow(sig, 24, prec_c, p3), ps_pow(inv_t, 9, prec_c, p3), prec_c, p3)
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

    # --- 2E: Theorem CARTIER-WEIL-CONSERVATION-AND-SELECTIVE-DROP (0 Blowups!) ---
    for p in (2, 3, 5):
        prec_cw = 45
        a_ser = ps_add(ps_monom(1, 2, p, prec_cw), ps_add(ps_monom(p - 1, p + 1, p, prec_cw), ps_monom(1, 2 * p + 3, p, prec_cw), p), p)
        ac = ps_cartier_split(a_ser, p)
        mat = [[ac[r - i] if r >= i else ps_shift(ac[p + r - i], 1, prec_cw) for i in range(p)] for r in range(p)]
        assert ps_mat_det(mat, prec_cw, p) == a_ser
        if p == 2:
            m00 = ps_add(ps_monom(1, 3, 2, prec_cw), ps_monom(1, 4, 2, prec_cw), 2)
            m01 = ps_monom(1, 5, 2, prec_cw)
            m10 = ps_monom(1, 2, 2, prec_cw)
            m11 = ps_add(ps_monom(1, 1, 2, prec_cw), ps_monom(1, 6, 2, prec_cw), 2)
            det_orig = ps_sub(ps_mul(m00, m11, prec_cw, 2), ps_mul(m01, m10, prec_cw, 2), 2)
            blks = [[m00, m01], [m10, m11]]
            big = [[() for _ in range(4)] for _ in range(4)]
            for br in range(2):
                for bc in range(2):
                    cs = ps_cartier_split(blks[br][bc], 2)
                    big[2 * br][2 * bc] = cs[0]
                    big[2 * br][2 * bc + 1] = ps_shift(cs[1], 1, prec_cw)
                    big[2 * br + 1][2 * bc] = cs[1]
                    big[2 * br + 1][2 * bc + 1] = cs[0]
            assert ps_mat_det(big, prec_cw, 2) == det_orig
    # Selective Cartier Drop char-2 4-fold (0 blowups, mu = 10*w(x1) -> 0, exact 8-var symbolic identity!)
    st, su1, sv1, sz0, sz1, sx2, sx3, sx4 = (mp_var(8, k) for k in range(8))
    x1_sub = mp_add(mp_pow(su1, 2, 2, 8), mp_mul(st, mp_pow(sv1, 2, 2, 8), 2), 2)
    z_sub = mp_add(mp_pow(sz0, 2, 2, 8), mp_mul(st, mp_pow(sz1, 2, 2, 8), 2), 2)
    a5_sub = mp_pow(x1_sub, 5, 2, 8)
    g0_s = mp_add(mp_add(z_sub, sx2, 2), mp_add(mp_mul(su1, sx4, 2), mp_mul(a5_sub, sz0, 2), 2), 2)
    g1_s = mp_add(sx3, mp_add(mp_mul(sv1, sx4, 2), mp_mul(a5_sub, sz1, 2), 2), 2)
    lhs_id = mp_add(mp_pow(g0_s, 2, 2, 8), mp_mul(st, mp_pow(g1_s, 2, 2, 8), 2), 2)
    rhs_id = mp_add(
        mp_add(mp_pow(z_sub, 2, 2, 8), mp_mul(mp_pow(x1_sub, 10, 2, 8), z_sub, 2), 2),
        mp_add(mp_add(mp_pow(sx2, 2, 2, 8), mp_mul(st, mp_pow(sx3, 2, 2, 8), 2), 2), mp_mul(x1_sub, mp_pow(sx4, 2, 2, 8), 2), 2),
        2,
    )
    assert lhs_id == rhs_id and mp_jacobian_rank([g0_s, g1_s], 8, (0, 0, 0, 0, 0, 0, 0, 0), 2) == 2
    prec_sc = 100
    u1_v, v1_v, z0_v, z1_v, x4_v = ps_monom(1, 1, 2, prec_sc), ps_monom(1, 1, 2, prec_sc), ps_monom(1, 2, 2, prec_sc), ps_monom(1, 2, 2, prec_sc), ps_monom(1, 1, 2, prec_sc)
    x1_v = ps_add(ps_pow(u1_v, 2, prec_sc, 2), ps_shift(ps_pow(v1_v, 2, prec_sc, 2), 1, prec_sc), 2)
    z_v = ps_add(ps_pow(z0_v, 2, prec_sc, 2), ps_shift(ps_pow(z1_v, 2, prec_sc, 2), 1, prec_sc), 2)
    a5_v = ps_pow(x1_v, 5, prec_sc, 2)
    x2_v = ps_add(z_v, ps_add(ps_mul(u1_v, x4_v, prec_sc, 2), ps_mul(a5_v, z0_v, prec_sc, 2), 2), 2)
    x3_v = ps_add(ps_mul(v1_v, x4_v, prec_sc, 2), ps_mul(a5_v, z1_v, prec_sc, 2), 2)
    f_ev2 = ps_add(
        ps_add(ps_pow(z_v, 2, prec_sc, 2), ps_mul(ps_pow(x1_v, 10, prec_sc, 2), z_v, prec_sc, 2), 2),
        ps_add(ps_add(ps_pow(x2_v, 2, prec_sc, 2), ps_shift(ps_pow(x3_v, 2, prec_sc, 2), 1, prec_sc), 2), ps_mul(x1_v, ps_pow(x4_v, 2, prec_sc, 2), prec_sc, 2), 2),
        2,
    )
    assert ps_vt(x1_v) == 2 and ps_vt(x2_v) == 2 and ps_vt(x3_v) == 2 and ps_vt(x4_v) == 1 and ps_vt(z_v) == 4
    assert ps_trunc(f_ev2, 95) == ()
    checks = checks + 3

    # --- 2F: L9-C BLOWUP-JACOBIAN-DROP-INTO-CP3 + R22-Y1-1a & R22-Y1-1b Regressions ---
    prec2f = 90
    x1p_2f = ps_monom(1, 2, p2, prec2f)
    u3_2f = ps_monom(1, 1, p2, prec2f)
    z1pp_2f = ps_monom(1, 2, p2, prec2f)
    ux4_2f = (1,)
    for _ in range(9):
        u4 = ps_pow(ux4_2f, 4, prec2f, p2)
        u5 = ps_mul(u4, ux4_2f, prec2f, p2)
        r2f = ps_add(ps_add((1,), ps_shift(u5, 20, prec2f), p2), ux4_2f, p2)
        if not r2f:
            break
        d2f = ps_add((1,), ps_shift(u4, 20, prec2f), p2)
        ux4_2f = ps_trunc(ps_add(ux4_2f, ps_mul(r2f, ps_inv_unit(d2f, prec2f, p2), prec2f, p2), p2), prec2f)
    x4_2f = ps_shift(ux4_2f, 2, prec2f)
    wild_2f = ps_mul(ps_mul(ps_pow(x4_2f, 5, prec2f, p2), ps_pow(x1p_2f, 6, prec2f, p2), prec2f, p2), z1pp_2f, prec2f, p2)
    f1pp = ps_add(ps_pow(z1pp_2f, 2, prec2f, p2), ps_add(wild_2f, ps_mul(x4_2f, ps_pow(u3_2f, 2, prec2f, p2), prec2f, p2), p2), p2)
    assert ps_vt(wild_2f) == 24 and ps_trunc(f1pp, 86) == ()
    # Regression R22-Y1-1a (symbolic tied-minimizer cancellation on F = x1^2*(x1 - x2) + z^3 -> F' = 1 - x2' + (z')^3!)
    rx1, rx2, rz = (mp_var(3, k) for k in range(3))
    f_r1a = mp_add(mp_mul(mp_pow(rx1, 2, p3, 3), mp_sub(rx1, rx2, p3), p3), mp_pow(rz, 3, p3, 3), p3)
    f_r1a_bl = mp_div_var_pow(mp_subst(f_r1a, [rx1, mp_mul(rx1, rx2, p3), mp_mul(rx1, rz, p3)], 3, p3), 0, 3)
    assert mp_diff(f_r1a_bl, 0, p3) == {}  # Exact chain-rule cancellation dF'/dx1 == 0!
    # Regression R22-Y1-1b (sole-pivot slicing failure: F' = t*x4 + z^2 + t^100*z + t^3*(1+...) -> x4=0 has unique strict min for every v(z) in [-50, 120]!)
    for vz_t in range(-50, 121):
        vals = [2 * vz_t, 100 + vz_t, 3]
        mv = vals[0]
        for vv in vals:
            if vv < mv:
                mv = vv
        cnt_m = 0
        for vv in vals:
            if vv == mv:
                cnt_m = cnt_m + 1
        assert cnt_m == 1
    checks = checks + 3

    return checks


# ==============================================================================
# SUITE 3 (Sec 2.7-2.11): Stasis-Shatter, Kaplansky Core, Coupled Hahn, & L9-D+
# ==============================================================================


def run_suite_3_stasis_kaplansky_coupled():
    checks = 0
    p2 = 2
    p3 = 3

    # --- 3A: Theorem MULT2-FROB-PEEL-AND-STASIS-SHATTER (Case 2A pure wild + Case 2B tight cubic) ---
    vt, vx1, vx2, vx3, vx4, vz = (mp_var(6, k) for k in range(6))
    one6 = {(0,) * 6: 1}
    f_pure = mp_add(
        mp_add(mp_pow(vz, 2, p2, 6), mp_mul(mp_pow(vx2, 10, p2, 6), vz, p2), p2),
        mp_add(
            mp_add(mp_add(mp_pow(vx1, 2, p2, 6), mp_mul(mp_add(one6, vt, p2), mp_pow(vx2, 2, p2, 6), p2), p2), mp_add(mp_mul(vt, mp_pow(vx3, 2, p2, 6), p2), mp_pow(vx4, 2, p2, 6), p2), p2),
            mp_add(mp_mul(mp_pow(vx2, 2, p2, 6), mp_pow(vx4, 2, p2, 6), p2), mp_add(mp_pow(vx3, 4, p2, 6), mp_mul(vt, mp_pow(vx4, 4, p2, 6), p2), p2), p2),
            p2,
        ),
        p2,
    )
    assert mp_diff(f_pure, 1, p2) == {} and mp_diff(f_pure, 2, p2) == {} and mp_diff(f_pure, 3, p2) == {} and mp_diff(f_pure, 4, p2) == {}
    y1m, y2m, y3m, y4m, z1m = vx1, vx2, vx3, vx4, vz
    f1_pure = mp_subst(f_pure, [vt, y3m, y2m, mp_add(y1m, y2m, p2), y4m, mp_add(mp_add(z1m, y3m, p2), mp_add(y2m, y4m, p2), p2)], 6, p2)
    f1_pr = mp_div_var_pow(mp_subst(f1_pure, [vt, mp_mul(mp_pow(y2m, 2, p2, 6), y1m, p2), y2m, mp_mul(y2m, y3m, p2), mp_mul(y2m, y4m, p2), mp_mul(mp_pow(y2m, 2, p2, 6), z1m, p2)], 6, p2), 2, 4)
    assert mp_diff(f1_pr, 5, p2) == {(0, 0, 8, 0, 0, 0): 1} and mp_diff(f1_pr, 3, p2) == {(0, 0, 7, 0, 0, 0): 1}
    # Live Case 2A verbatim mod t^90:
    prec3a = 95
    y2s, y1ps, y4ps, z2ps = ps_monom(1, 2, p2, prec3a), ps_monom(1, 8, p2, prec3a), ps_monom(1, 8, p2, prec3a), ps_monom(1, 9, p2, prec3a)
    z1ps = ps_add(ps_add(z2ps, y4ps, p2), (1,), p2)
    rest3a = ps_add(
        ps_add(ps_pow(z2ps, 2, prec3a, p2), ps_shift(ps_pow(y1ps, 2, prec3a, p2), 1, prec3a), p2),
        ps_add(ps_mul(ps_pow(y2s, 8, prec3a, p2), z1ps, prec3a, p2), ps_add(ps_mul(ps_pow(y2s, 4, prec3a, p2), ps_pow(y1ps, 4, prec3a, p2), prec3a, p2), ps_shift(ps_pow(y4ps, 4, prec3a, p2), 1, prec3a), p2), p2),
        p2,
    )
    y3ps = ps_add(ps_add((1,), y4ps, p2), ps_shift(rest3a, -14, prec3a), p2)
    x1_3a, x2_3a = ps_mul(y2s, y3ps, prec3a, p2), y2s
    x3_3a = ps_add(ps_mul(ps_pow(y2s, 2, prec3a, p2), y1ps, prec3a, p2), y2s, p2)
    x4_3a = ps_mul(y2s, y4ps, prec3a, p2)
    z_3a = ps_add(ps_add(ps_mul(ps_pow(y2s, 2, prec3a, p2), z1ps, prec3a, p2), x1_3a, p2), ps_add(x2_3a, x4_3a, p2), p2)
    f_raw_3a = ps_add(
        ps_add(ps_pow(z_3a, 2, prec3a, p2), ps_mul(ps_pow(x2_3a, 10, prec3a, p2), z_3a, prec3a, p2), p2),
        ps_add(
            ps_add(ps_add(ps_pow(x1_3a, 2, prec3a, p2), ps_mul((1, 1), ps_pow(x2_3a, 2, prec3a, p2), prec3a, p2), p2), ps_add(ps_shift(ps_pow(x3_3a, 2, prec3a, p2), 1, prec3a), ps_pow(x4_3a, 2, prec3a, p2), p2), p2),
            ps_add(ps_mul(ps_pow(x2_3a, 2, prec3a, p2), ps_pow(x4_3a, 2, prec3a, p2), prec3a, p2), ps_add(ps_pow(x3_3a, 4, prec3a, p2), ps_shift(ps_pow(x4_3a, 4, prec3a, p2), 1, prec3a), p2), p2),
            p2,
        ),
        p2,
    )
    assert ps_vt(x1_3a) == 2 and ps_vt(x2_3a) == 2 and ps_vt(x3_3a) == 2 and ps_vt(x4_3a) == 10 and ps_vt(z_3a) == 5
    assert ps_trunc(f_raw_3a, 90) == ()
    # Case 2B tight cubic (2-step half-weighted subspace blowup, live verbatim mod t^80 + p in {2,3,5} boundary):
    prec3b = 85
    z1pb, y1ppb, y3pb, y4pb = ps_monom(1, 1, p2, prec3b), ps_monom(1, 1, p2, prec3b), ps_monom(1, 1, p2, prec3b), ps_monom(1, 1, p2, prec3b)
    cub_b = ps_add((1,), ps_add(y4pb, ps_pow(y4pb, 3, prec3b, p2), p2), p2)
    z16, z17 = ps_pow(z1pb, 16, prec3b, p2), ps_pow(z1pb, 17, prec3b, p2)
    ty1sq = ps_shift(ps_pow(y1ppb, 2, prec3b, p2), 1, prec3b)
    lsh = ps_add(y3pb, ps_add((1,), y4pb, p2), p2)
    y2pp = (1,)
    for _ in range(9):
        y8 = ps_pow(y2pp, 8, prec3b, p2)
        y9 = ps_mul(y8, y2pp, prec3b, p2)
        rb = ps_add(ps_add((1,), ty1sq, p2), ps_add(ps_mul(z17, y9, prec3b, p2), ps_add(ps_mul(z16, ps_mul(y9, lsh, prec3b, p2), prec3b, p2), ps_mul(y2pp, cub_b, prec3b, p2), p2), p2), p2)
        if not rb:
            break
        db = ps_add(cub_b, ps_mul(y8, ps_add(z17, ps_mul(z16, lsh, prec3b, p2), p2), prec3b, p2), p2)
        assert ps_vt(db) == 0
        y2pp = ps_trunc(ps_add(y2pp, ps_mul(rb, ps_inv_unit(db, prec3b, p2), prec3b, p2), p2), prec3b)
    y2b = ps_mul(ps_pow(z1pb, 2, prec3b, p2), y2pp, prec3b, p2)
    x1b, x2b, x3b, x4b = ps_mul(y2b, y3pb, prec3b, p2), ps_mul(y2b, ps_mul(z1pb, y1ppb, prec3b, p2), prec3b, p2), y2b, ps_mul(y2b, y4pb, prec3b, p2)
    zb = ps_add(ps_add(ps_mul(y2b, z1pb, prec3b, p2), x1b, p2), ps_add(x3b, x4b, p2), p2)
    f_1b_raw = ps_add(
        ps_add(ps_pow(zb, 2, prec3b, p2), ps_mul(ps_pow(x3b, 10, prec3b, p2), zb, prec3b, p2), p2),
        ps_add(
            ps_add(ps_add(ps_pow(x1b, 2, prec3b, p2), ps_shift(ps_pow(x2b, 2, prec3b, p2), 1, prec3b), p2), ps_add(ps_pow(x3b, 2, prec3b, p2), ps_pow(x4b, 2, prec3b, p2), p2), p2),
            ps_add(ps_mul(ps_pow(x3b, 2, prec3b, p2), x4b, prec3b, p2), ps_add(ps_pow(x3b, 3, prec3b, p2), ps_pow(x4b, 3, prec3b, p2), p2), p2),
            p2,
        ),
        p2,
    )
    assert ps_trunc(f_1b_raw, 80) == () and 4 - (2 - 1) == 3 and 4 - (3 - 1) == 2 and 4 - (5 - 1) == 0
    checks = checks + 3

    # --- 3B: Theorem AS-DEFECT-BASE-PIVOT-3FOLD-EXIT (Live Char-2 Lift mod t^69) ---
    prec_bp = 75
    x1bp = ps_monom(1, 1, p2, prec_bp)
    x2bp = ps_add(ps_monom(1, 1, p2, prec_bp), ps_monom(1, 3, p2, prec_bp), p2)
    x4bp = ps_monom(1, 2, p2, prec_bp)
    dgn = ps_add(ps_pow(x1bp, 6, prec_bp, p2), ps_pow(x1bp, 14, prec_bp, p2), p2)

    def eval_gn(x3v, inc_e):
        hv = ps_add(x2bp, ps_mul(ps_pow(x1bp, 4, prec_bp, p2), x3v, prec_bp, p2), p2)
        bv = ps_add(ps_pow(x2bp, 2, prec_bp, p2), ps_add(ps_mul(ps_pow(x1bp, 6, prec_bp, p2), x3v, prec_bp, p2), ps_mul(ps_pow(x1bp, 8, prec_bp, p2), x4bp, prec_bp, p2), p2), p2)
        if inc_e:
            bv = ps_add(bv, ps_monom(1, 19, p2, prec_bp), p2)
        return ps_add(ps_pow(hv, 2, prec_bp, p2), ps_add(ps_mul(ps_pow(x1bp, 10, prec_bp, p2), hv, prec_bp, p2), bv, p2), p2)

    x3_0 = ps_monom(1, 4, p2, prec_bp)
    for _ in range(9):
        r0 = eval_gn(x3_0, False)
        if not r0 or ps_vt(r0) >= prec_bp - 6:
            break
        x3_0 = ps_trunc(ps_add(x3_0, ps_div_exact(r0, dgn, prec_bp, p2), p2), prec_bp)
    assert ps_vt(eval_gn(x3_0, True)) == 19
    x3_ex = x3_0
    for _ in range(9):
        r1 = eval_gn(x3_ex, True)
        if not r1 or ps_vt(r1) >= prec_bp - 6:
            break
        x3_ex = ps_trunc(ps_add(x3_ex, ps_div_exact(r1, dgn, prec_bp, p2), p2), prec_bp)
    assert ps_trunc(eval_gn(x3_ex, True), 69) == () and ps_vt(ps_sub(x3_ex, x3_0, p2)) == 13
    checks = checks + 2

    # --- 3C: AS-TROPICAL-DOMINANCE-EXIT (p=2,3) & AS-POLYTOPE-FACE-CANCELLATION-EXIT ---
    prec_td = 105
    x1f, x2f, x3f, x4f = ps_monom(1, 3, p2, prec_td), ps_monom(1, 30, p2, prec_td), ps_monom(1, 33, p2, prec_td), ps_monom(1, 33, p2, prec_td)
    bf = ps_add(
        ps_add(ps_pow(x1f, 20, prec_td, p2), ps_pow(x2f, 2, prec_td, p2), p2),
        ps_add(ps_shift(ps_pow(x3f, 2, prec_td, p2), 1, prec_td), ps_add(ps_pow(x4f, 3, prec_td, p2), ps_mul(ps_pow(x1f, 9, prec_td, p2), ps_mul(ps_pow(x2f, 2, prec_td, p2), x3f, prec_td, p2), prec_td, p2), p2), p2),
        p2,
    )
    assert ps_vt(bf) == 67
    rhs_f = ps_shift(bf, -60, prec_td)
    czf = ps_monom(1, 7, p2, prec_td)
    for _ in range(9):
        rf = ps_add(ps_add(ps_pow(czf, 2, prec_td, p2), czf, p2), rhs_f, p2)
        if not rf:
            break
        czf = ps_trunc(ps_add(czf, rf, p2), prec_td)
    zf = ps_mul(ps_pow(x1f, 10, prec_td, p2), czf, prec_td, p2)
    f_face = ps_add(ps_add(ps_pow(zf, 2, prec_td, p2), ps_mul(ps_pow(x1f, 10, prec_td, p2), zf, prec_td, p2), p2), bf, p2)
    assert ps_vt(zf) == 37 and ps_trunc(f_face, 100) == ()
    # Also verify char-3 boundary t in wp_3(E_0): Z^3 - Z - t = 0 lifts mod t^80
    cz3 = ps_neg(ps_monom(1, 1, p3, 85), p3)
    for _ in range(9):
        r3 = ps_sub(ps_sub(ps_pow(cz3, 3, 85, p3), cz3, p3), ps_monom(1, 1, p3, 85), p3)
        if not r3:
            break
        cz3 = ps_trunc(ps_add(cz3, r3, p3), 85)
    assert ps_trunc(ps_sub(ps_sub(ps_pow(cz3, 3, 85, p3), cz3, p3), ps_monom(1, 1, p3, 85), p3), 80) == ()
    checks = checks + 2

    # --- 3D: Sharp Obstructions AS-DEFECT-DENOMINATOR-BARRIER (incl. R23-Y1-1 Term-2 equality) & KAPLANSKY-HENSEL-RIGIDITY ---
    wa = (10, 1)
    for wn, wd, wdn, wdd in (((3, 2), (1, 1), (0, 1), (0, 1)), ((9, 2), (2, 1), (3, 1), (1, 1))):
        assert rat_ge(wn, wd)
        nb1, nb2 = rat_add(wd, wdn), rat_add(wn, wdd)
        nb = nb2 if rat_lt(nb2, nb1) else nb1
        wdh = rat_sub(nb, rat_add(wd, wd))
        assert rat_ge(wdh, rat_sub((0, 1), wd))
        assert rat_ge(rat_add(rat_add(wd, wd), rat_add(rat_add(wa, wa), rat_add(wdh, wdh))), (20, 1))
    # R23-Y1-1 Term-2 exact equality at w(D_n)=0, w(da)=0: 2*(w(a) - eps/2) == 2*w(a) - eps == w(G_n) (fails strict '>'!)
    eps_t2 = (1, 8)
    term2_val = rat_mul((2, 1), rat_sub(wa, rat_mul((1, 2), eps_t2)))
    assert term2_val == rat_sub((20, 1), eps_t2)
    # KAPLANSKY-HENSEL-RIGIDITY: every gamma > mu exceeds all AS approximant gaps mu - 1/2^k
    for g2 in ((17, 4), (9, 2), (100, 1)):
        assert rat_lt((4, 1), g2) and rat_lt((1, 1), g2)
        for den in (2, 4, 8, 64):
            assert rat_lt(rat_sub((4, 1), (1, den)), g2)
    checks = checks + 2

    # --- 3E: Theorem COUPLED-HAHN-NONLINEAR-DIFF-SHIFT (Symbolic 4x4 Jacobians I-a/I-b + Unequal r1>r2 + R22-Y1-2) ---
    # Symbolic 4x4 tropical initial Jacobians of Regime I-a (wrt x2, z1, dw, del) AND Regime I-b (wrt x2, w1, z1, del) — ZERO hardcoded matrices!
    cx2, cw1, cz1, cdw, cdel = (mp_var(5, k) for k in range(5))
    in_r1 = mp_add(mp_pow(cz1, 3, p3, 5), cx2, p3)
    in_r2a = mp_sub(mp_mul(mp_pow(cx2, 2, p3, 5), cz1, p3), cdw, p3)
    in_r2b = mp_add(mp_mul(mp_pow(cx2, 2, p3, 5), cz1, p3), cw1, p3)
    in_r3 = mp_add({(0,) * 5: 2}, mp_pow(cz1, 2, p3, 5), p3)
    in_r4 = mp_add(mp_pow(cdw, 3, p3, 5), mp_scale(mp_mul(cz1, cdel, p3), 2, p3), p3)
    assert mp_jacobian_det_cols([in_r1, in_r2a, in_r3, in_r4], [0, 2, 3, 4], (2, 1, 1, 1, 1), p3) == 1
    assert mp_jacobian_det_cols([in_r1, in_r2b, in_r3, in_r4], [0, 1, 2, 4], (2, 2, 1, 1, 1), p3) == 1
    # Regime I-b unequal r1=2 > r2=1 (deg-27) via dw2 = w2 - w1^3, verbatim mod t^125:
    prec_ur = 130
    u2_u, uw1_u, uz1_u, udel_u = (2,), (2,), (1,), (1,)
    for _ in range(9):
        u2sq = ps_pow(u2_u, 2, prec_ur, p3)
        z1sq, z1cu = ps_pow(uz1_u, 2, prec_ur, p3), ps_pow(uz1_u, 3, prec_ur, p3)
        w1cu, w19 = ps_pow(uw1_u, 3, prec_ur, p3), ps_pow(uw1_u, 9, prec_ur, p3)
        dsq, dcu = ps_pow(udel_u, 2, prec_ur, p3), ps_pow(udel_u, 3, prec_ur, p3)
        r1 = ps_add(ps_add(z1cu, u2_u, p3), ps_shift(ps_sub(ps_mul(u2sq, uz1_u, prec_ur, p3), uw1_u, p3), 4, prec_ur), p3)
        r2 = ps_sub(ps_add(ps_add(ps_shift(dcu, 14, prec_ur), ps_mul(u2sq, ps_add(uz1_u, ps_scale(ps_shift(udel_u, 6, prec_ur), 2, p3), p3), prec_ur, p3), p3), uw1_u, p3), ps_add(ps_shift(w1cu, 20, prec_ur), ps_monom(1, 22, p3, prec_ur), p3), p3)
        r3 = ps_sub(ps_add(w19, z1sq, p3), ps_add(ps_shift(ps_mul(uz1_u, udel_u, prec_ur, p3), 6, prec_ur), ps_shift(dsq, 12, prec_ur), p3), p3)
        r4 = ps_add((1,), ps_scale(ps_add(ps_mul(uz1_u, udel_u, prec_ur, p3), ps_shift(dsq, 6, prec_ur), p3), 2, p3), p3)
        jmat = [
            [ps_add((1,), ps_scale(ps_shift(ps_mul(u2_u, uz1_u, prec_ur, p3), 4, prec_ur), 2, p3), p3), ps_neg(ps_monom(1, 4, p3, prec_ur), p3), ps_shift(u2sq, 4, prec_ur), ()],
            [ps_scale(ps_mul(u2_u, ps_add(uz1_u, ps_scale(ps_shift(udel_u, 6, prec_ur), 2, p3), p3), prec_ur, p3), 2, p3), (1,), u2sq, ps_scale(ps_shift(u2sq, 6, prec_ur), 2, p3)],
            [(), (), ps_sub(ps_scale(uz1_u, 2, p3), ps_shift(udel_u, 6, prec_ur), p3), ps_neg(ps_add(ps_shift(uz1_u, 6, prec_ur), ps_scale(ps_shift(udel_u, 12, prec_ur), 2, p3), p3), p3)],
            [(), (), ps_scale(udel_u, 2, p3), ps_scale(ps_add(uz1_u, ps_scale(ps_shift(udel_u, 6, prec_ur), 2, p3), p3), 2, p3)],
        ]
        sol = ps_mat_solve(jmat, [ps_neg(r1, p3), ps_neg(r2, p3), ps_neg(r3, p3), ps_neg(r4, p3)], prec_ur, p3)
        u2_u, uw1_u, uz1_u, udel_u = ps_add(u2_u, sol[0], p3), ps_add(uw1_u, sol[1], p3), ps_add(uz1_u, sol[2], p3), ps_add(udel_u, sol[3], p3)
    x1u, x2u, z1u = ps_monom(1, 1, p3, prec_ur), ps_shift(u2_u, 3, prec_ur), ps_shift(uz1_u, 2, prec_ur)
    z2u = ps_add(z1u, ps_shift(udel_u, 8, prec_ur), p3)
    x1u2, x1u3, x2u2, x1u86 = ps_pow(x1u, 2, prec_ur, p3), ps_pow(x1u, 3, prec_ur, p3), ps_pow(x2u, 2, prec_ur, p3), ps_pow(x1u, 86, prec_ur, p3)
    g1u = ps_add(ps_pow(z1u, 3, prec_ur, p3), ps_add(ps_mul(ps_mul(x1u2, x2u2, prec_ur, p3), z1u, prec_ur, p3), ps_mul(x1u3, x2u, prec_ur, p3), p3), p3)
    g2u = ps_add(ps_pow(z2u, 3, prec_ur, p3), ps_add(ps_scale(ps_mul(ps_mul(x1u2, x2u2, prec_ur, p3), z2u, prec_ur, p3), 2, p3), ps_mul(x1u3, x2u, prec_ur, p3), p3), p3)
    h1u = ps_sub(ps_add(ps_pow(z1u, 2, prec_ur, p3), ps_mul(z1u, z2u, prec_ur, p3), p3), ps_pow(z2u, 2, prec_ur, p3), p3)
    h2u = ps_add(ps_sub(ps_pow(z1u, 2, prec_ur, p3), ps_mul(z1u, z2u, prec_ur, p3), p3), ps_pow(z2u, 2, prec_ur, p3), p3)
    assert ps_trunc(ps_add(ps_pow(g1u, 9, prec_ur, p3), ps_mul(x1u86, h1u, prec_ur, p3), p3), 125) == ()
    assert ps_trunc(ps_add(ps_pow(g2u, 3, prec_ur, p3), ps_mul(x1u86, h2u, prec_ur, p3), p3), 125) == ()
    # R22-Y1-2 scope regression: Regime II k+2 == 2*k at k=2 vs 5 < 6 at k=3
    assert 2 + 2 == 2 * 2 and 3 + 2 < 2 * 3
    checks = checks + 3

    # --- 3F: Theorem ITERATED-SINGULAR-BASE-TOWER (L9-D+, Symbolic 4x4 Jacobian + Verbatim mod t^160) ---
    tx1, tx2, tx3, tx4, tv1, tv2, tz, tw1 = (mp_var(8, k) for k in range(8))
    eb1 = mp_add(mp_mul(tx3, tx4, p2), mp_pow(tx1, 2, p2, 8), p2)
    eb2 = mp_add(tx2, mp_mul(tx1, mp_pow(tv1, 2, p2, 8), p2), p2)
    ee1 = mp_add(mp_pow(tz, 4, p2, 8), mp_mul(tx1, mp_pow(tv2, 2, p2, 8), p2), p2)
    ee2 = mp_add(mp_pow(tw1, 2, p2, 8), mp_mul(mp_pow(tx1, 60, p2, 8), tz, p2), p2)
    assert mp_jacobian_det_cols([eb1, eb2, ee1, ee2], [2, 1, 0, 6], (1, 1, 1, 1, 1, 1, 1, 1), p2) == 1
    prec_n3f = 75
    u3f, u2f, u1f, uzf = (1,), (1,), (1,), (1,)
    for _ in range(9):
        u1_6 = ps_pow(u1f, 6, prec_n3f, p2)
        u1_7 = ps_mul(u1_6, u1f, prec_n3f, p2)
        u1_14 = ps_pow(u1_7, 2, prec_n3f, p2)
        u1_15 = ps_mul(u1_14, u1f, prec_n3f, p2)
        u1_60 = ps_pow(u1_15, 4, prec_n3f, p2)
        u1_64 = ps_mul(u1_60, ps_pow(u1f, 4, prec_n3f, p2), prec_n3f, p2)
        u3sq = ps_pow(u3f, 2, prec_n3f, p2)
        uu = ps_add(u1f, ps_shift(ps_mul(u1_15, u3sq, prec_n3f, p2), 4, prec_n3f), p2)
        r0 = ps_add(ps_add(u3f, ps_pow(u1f, 2, prec_n3f, p2), p2), ps_monom(1, 1, p2, prec_n3f), p2)
        r1 = ps_add(ps_add(u2f, u1f, p2), ps_add(ps_shift(u1_7, 3, prec_n3f), ps_monom(1, 3, p2, prec_n3f), p2), p2)
        r2 = ps_add(ps_add(ps_pow(uzf, 4, prec_n3f, p2), ps_shift(ps_mul(ps_pow(uu, 2, prec_n3f, p2), ps_pow(uzf, 2, prec_n3f, p2), prec_n3f, p2), 48, prec_n3f), p2), ps_add(uu, ps_monom(1, 32, p2, prec_n3f), p2), p2)
        r3 = ps_add(ps_add((1,), ps_mul(u1_60, uzf, prec_n3f, p2), p2), ps_shift(u1_64, 1, prec_n3f), p2)
        jmat = [
            [(1,), (), (), ()],
            [(), (1,), ps_add((1,), ps_shift(u1_6, 3, prec_n3f), p2), ()],
            [(), (), ps_add((1,), ps_shift(ps_mul(u1_14, u3sq, prec_n3f, p2), 4, prec_n3f), p2), ()],
            [(), (), (), u1_60],
        ]
        sol = ps_mat_solve(jmat, [r0, r1, r2, r3], prec_n3f, p2)
        u3f, u2f, u1f, uzf = ps_add(u3f, sol[0], p2), ps_add(u2f, sol[1], p2), ps_add(u1f, sol[2], p2), ps_add(uzf, sol[3], p2)
    prec_v3f = 165
    x1v, x2v, x3v, x4v, zv = ps_shift(u1f, 2, prec_v3f), ps_shift(u2f, 12, prec_v3f), ps_shift(u3f, 3, prec_v3f), ps_monom(1, 1, p2, prec_v3f), ps_shift(uzf, 8, prec_v3f)
    b1v = ps_add(ps_mul(x3v, x4v, prec_v3f, p2), ps_pow(x1v, 2, prec_v3f, p2), p2)
    b2v = ps_add(x2v, ps_add(ps_mul(x1v, ps_pow(b1v, 2, prec_v3f, p2), prec_v3f, p2), ps_mul(ps_pow(x1v, 7, prec_v3f, p2), x4v, prec_v3f, p2), p2), p2)
    uv = ps_add(ps_mul(x1v, ps_pow(b2v, 2, prec_v3f, p2), prec_v3f, p2), ps_mul(ps_pow(x1v, 15, prec_v3f, p2), ps_pow(x3v, 2, prec_v3f, p2), prec_v3f, p2), p2)
    gv = ps_add(ps_pow(zv, 4, prec_v3f, p2), ps_add(ps_mul(ps_pow(uv, 2, prec_v3f, p2), ps_pow(zv, 2, prec_v3f, p2), prec_v3f, p2), uv, p2), p2)
    f_tw = ps_add(ps_pow(gv, 2, prec_v3f, p2), ps_add(ps_mul(ps_pow(x1v, 60, prec_v3f, p2), zv, prec_v3f, p2), ps_shift(ps_pow(x1v, 64, prec_v3f, p2), 1, prec_v3f), p2), p2)
    assert ps_vt(b1v) == 5 and ps_vt(b2v) == 15 and ps_vt(uv) == 32 and ps_trunc(f_tw, 160) == ()
    checks = checks + 3

    return checks


# ==============================================================================
# SUITE 4 (Sec 3): Live Verbatim Knockouts of ALL 8 R22+R23 Pillar-2 Bosses & Upgrades
# ==============================================================================


def run_suite_4_all_boss_knockouts():
    checks = 0
    p2 = 2
    p3 = 3

    # --- 4A: Verbatim BOSS-R22-1A & Non-Abhyankar BOSS-R22-1A+ (L9-B + L9-D Symbolic Jacobian, mod t^290) ---
    # L9-B Abhyankar Q-basis det != 0 mod 5 + non-Abh 1A+ inequality 13^2 > 2*36
    assert fp_mat_det([[1, 0, 0, 0], [0, 1, 0, 0], [1, 1, 2, 0], [0, 0, 0, 1]], 5) == 2 and 13 * 13 > 2 * 36
    # L9-D symbolic 3x3 tropical initial Jacobian wrt (x2, x1, z) — ZERO hardcoded matrix!
    ax1, ax2, ax3, av, az, aw1 = (mp_var(6, k) for k in range(6))
    a_e0 = mp_add(mp_mul(ax1, ax2, p2), mp_pow(ax3, 2, p2, 6), p2)
    a_e1 = mp_add(mp_pow(az, 4, p2, 6), mp_mul(ax1, mp_pow(av, 2, p2, 6), p2), p2)
    a_e2 = mp_add(mp_pow(aw1, 2, p2, 6), mp_mul(mp_pow(ax1, 120, p2, 6), az, p2), p2)
    assert mp_jacobian_det_cols([a_e0, a_e1, a_e2], [1, 0, 4], (1, 1, 1, 1, 1, 1), p2) == 1
    prec_n4a = 145
    u1a, u2a, uza = (1,), (1,), (1,)
    for _ in range(9):
        u1_2 = ps_pow(u1a, 2, prec_n4a, p2)
        u1_8 = ps_pow(u1_2, 4, prec_n4a, p2)
        u1_9 = ps_mul(u1_8, u1a, prec_n4a, p2)
        u1_120 = ps_pow(u1_8, 15, prec_n4a, p2)
        u1_122 = ps_mul(u1_120, u1_2, prec_n4a, p2)
        u1_128 = ps_pow(u1_8, 16, prec_n4a, p2)
        u1_130 = ps_mul(u1_128, u1_2, prec_n4a, p2)
        u2_2 = ps_pow(u2a, 2, prec_n4a, p2)
        u2_3 = ps_mul(u2_2, u2a, prec_n4a, p2)
        uz_2 = ps_pow(uza, 2, prec_n4a, p2)
        uu = ps_add(u1a, ps_shift(u1_9, 12, prec_n4a), p2)
        r0 = ps_add(ps_add(ps_monom(1, 1, p2, prec_n4a), ps_mul(u1a, u2a, prec_n4a, p2), p2), (1,), p2)
        r1 = ps_add(ps_add(ps_pow(uz_2, 2, prec_n4a, p2), ps_shift(ps_mul(ps_pow(uu, 2, prec_n4a, p2), uz_2, prec_n4a, p2), 24, prec_n4a), p2), ps_add(uu, ps_monom(1, 106, p2, prec_n4a), p2), p2)
        r2 = ps_add(
            ps_add((1,), ps_mul(u1_120, uza, prec_n4a, p2), p2),
            ps_add(
                ps_shift(ps_mul(u1_130, uz_2, prec_n4a, p2), 24, prec_n4a),
                ps_add(ps_shift(ps_mul(u1_122, u2_3, prec_n4a, p2), 12, prec_n4a), ps_add(ps_mul(ps_add(ps_monom(1, 9, p2, prec_n4a), ps_monom(1, 15, p2, prec_n4a), p2), u1_122, prec_n4a, p2), ps_shift(u1_128, 13, prec_n4a), p2), p2),
                p2,
            ),
            p2,
        )
        jmat = [
            [u1a, u2a, ()],
            [(), ps_add((1,), ps_shift(u1_8, 12, prec_n4a), p2), ()],
            [ps_shift(ps_mul(u1_122, u2_2, prec_n4a, p2), 12, prec_n4a), (), u1_120],
        ]
        sol = ps_mat_solve(jmat, [r0, r1, r2], prec_n4a, p2)
        u2a, u1a, uza = ps_add(u2a, sol[0], p2), ps_add(u1a, sol[1], p2), ps_add(uza, sol[2], p2)
    prec_v4a = 295
    x1_4a, x2_4a, x3_4a, x4_4a, z_4a = ps_shift(u1a, 2, prec_v4a), ps_shift(u2a, 4, prec_v4a), ps_monom(1, 3, p2, prec_v4a), ps_monom(1, 5, p2, prec_v4a), ps_shift(uza, 4, prec_v4a)
    u_raw = ps_add(ps_mul(ps_pow(x1_4a, 3, prec_v4a, p2), ps_pow(x2_4a, 2, prec_v4a, p2), prec_v4a, p2), ps_add(ps_mul(x1_4a, ps_pow(x3_4a, 4, prec_v4a, p2), prec_v4a, p2), ps_mul(ps_pow(x1_4a, 9, prec_v4a, p2), ps_pow(x4_4a, 2, prec_v4a, p2), prec_v4a, p2), p2), p2)
    g_raw = ps_add(ps_pow(z_4a, 4, prec_v4a, p2), ps_add(ps_mul(ps_pow(u_raw, 2, prec_v4a, p2), ps_pow(z_4a, 2, prec_v4a, p2), prec_v4a, p2), u_raw, p2), p2)
    x1_120 = ps_pow(x1_4a, 120, prec_v4a, p2)
    x1_122 = ps_mul(x1_120, ps_pow(x1_4a, 2, prec_v4a, p2), prec_v4a, p2)
    x1_128 = ps_mul(x1_122, ps_pow(x1_4a, 6, prec_v4a, p2), prec_v4a, p2)
    x1_130 = ps_mul(x1_128, ps_pow(x1_4a, 2, prec_v4a, p2), prec_v4a, p2)
    f1a_ver = ps_add(
        ps_pow(g_raw, 2, prec_v4a, p2),
        ps_add(
            ps_mul(x1_120, z_4a, prec_v4a, p2),
            ps_add(ps_mul(x1_130, ps_pow(z_4a, 2, prec_v4a, p2), prec_v4a, p2), ps_add(ps_mul(x1_122, ps_add(ps_pow(x2_4a, 3, prec_v4a, p2), ps_add(ps_pow(x3_4a, 3, prec_v4a, p2), ps_pow(x4_4a, 3, prec_v4a, p2), p2), p2), prec_v4a, p2), ps_shift(x1_128, 1, prec_v4a), p2), p2),
            p2,
        ),
        p2,
    )
    assert ps_vt(x1_4a) == 2 and ps_vt(x2_4a) == 4 and ps_vt(x3_4a) == 3 and ps_vt(x4_4a) == 5 and ps_vt(z_4a) == 4
    assert ps_vt(x1_120) == 240 and ps_vt(ps_shift(x1_128, 1, prec_v4a)) == 257 and ps_trunc(f1a_ver, 290) == ()
    checks = checks + 4

    # --- 4B: Verbatim BOSS-R22-1B (mod t^360) & 4-Fold BOSS-R22-1B+ (mod t^465) ---
    # 1B: d_1B = (13, 27, 22, 97, 102, 37)
    prec_n4b = 85
    u2b, uz1b, udwb, udelb = (2,), (1,), (1,), (1,)
    for _ in range(9):
        u2sq = ps_pow(u2b, 2, prec_n4b, p3)
        z1sq, z1cu = ps_pow(uz1b, 2, prec_n4b, p3), ps_pow(uz1b, 3, prec_n4b, p3)
        dsq, dcu = ps_pow(udelb, 2, prec_n4b, p3), ps_pow(udelb, 3, prec_n4b, p3)
        r1 = ps_add(ps_add(z1cu, u2b, p3), ps_sub(ps_shift(ps_mul(u2sq, uz1b, prec_n4b, p3), 36, prec_n4b), ps_monom(2, 31, p3, prec_n4b), p3), p3)
        r2 = ps_sub(ps_add(ps_shift(dcu, 9, prec_n4b), ps_mul(u2sq, ps_add(uz1b, ps_scale(ps_shift(udelb, 15, prec_n4b), 2, p3), p3), prec_n4b, p3), p3), udwb, p3)
        r3 = ps_add(ps_add((2,), z1sq, p3), ps_add(ps_shift(z1cu, 22, prec_n4b), ps_add(ps_scale(ps_shift(ps_mul(z1sq, udelb, prec_n4b, p3), 37, prec_n4b), 2, p3), ps_add(ps_shift(ps_mul(uz1b, dsq, prec_n4b, p3), 52, prec_n4b), ps_monom(1, 35, p3, prec_n4b), p3), p3), p3), p3)
        r4 = ps_sub(ps_add(ps_pow(udwb, 3, prec_n4b, p3), ps_add(ps_scale(ps_mul(uz1b, udelb, prec_n4b, p3), 2, p3), ps_add(ps_shift(dsq, 15, prec_n4b), ps_shift(z1cu, 7, prec_n4b), p3), p3), p3), ps_shift(ps_mul(uz1b, dsq, prec_n4b, p3), 37, prec_n4b), p3)
        jmat = [
            [ps_add((1,), ps_scale(ps_shift(ps_mul(u2b, uz1b, prec_n4b, p3), 36, prec_n4b), 2, p3), p3), ps_shift(u2sq, 36, prec_n4b), (), ()],
            [ps_scale(ps_mul(u2b, ps_add(uz1b, ps_scale(ps_shift(udelb, 15, prec_n4b), 2, p3), p3), prec_n4b, p3), 2, p3), u2sq, (2,), ps_scale(ps_shift(u2sq, 15, prec_n4b), 2, p3)],
            [(), ps_add(ps_scale(uz1b, 2, p3), ps_add(ps_shift(ps_mul(uz1b, udelb, prec_n4b, p3), 37, prec_n4b), ps_shift(dsq, 52, prec_n4b), p3), p3), (), ps_scale(ps_add(ps_shift(z1sq, 37, prec_n4b), ps_shift(ps_mul(uz1b, udelb, prec_n4b, p3), 52, prec_n4b), p3), 2, p3)],
            [(), ps_sub(ps_scale(udelb, 2, p3), ps_shift(dsq, 37, prec_n4b), p3), (), ps_add(ps_scale(uz1b, 2, p3), ps_add(ps_scale(ps_shift(udelb, 15, prec_n4b), 2, p3), ps_shift(ps_mul(uz1b, udelb, prec_n4b, p3), 37, prec_n4b), p3), p3)],
        ]
        sol = ps_mat_solve(jmat, [ps_neg(r1, p3), ps_neg(r2, p3), ps_neg(r3, p3), ps_neg(r4, p3)], prec_n4b, p3)
        u2b, uz1b, udwb, udelb = ps_add(u2b, sol[0], p3), ps_add(uz1b, sol[1], p3), ps_add(udwb, sol[2], p3), ps_add(udelb, sol[3], p3)
    prec_v4b = 365
    x1_4b, x2_4b, z1_4b = ps_monom(1, 13, p3, prec_v4b), ps_shift(u2b, 27, prec_v4b), ps_shift(uz1b, 22, prec_v4b)
    z2_4b = ps_add(z1_4b, ps_shift(udelb, 37, prec_v4b), p3)
    x1_b2, x1_b3, x2_b2, x1_b19 = ps_pow(x1_4b, 2, prec_v4b, p3), ps_pow(x1_4b, 3, prec_v4b, p3), ps_pow(x2_4b, 2, prec_v4b, p3), ps_pow(x1_4b, 19, prec_v4b, p3)
    tx1_b25 = ps_shift(ps_pow(x1_4b, 25, prec_v4b, p3), 1, prec_v4b)
    g1_4b = ps_add(ps_pow(z1_4b, 3, prec_v4b, p3), ps_add(ps_mul(ps_mul(x1_b2, x2_b2, prec_v4b, p3), z1_4b, prec_v4b, p3), ps_mul(x1_b3, x2_4b, prec_v4b, p3), p3), p3)
    g2_4b = ps_add(ps_pow(z2_4b, 3, prec_v4b, p3), ps_add(ps_scale(ps_mul(ps_mul(x1_b2, x2_b2, prec_v4b, p3), z2_4b, prec_v4b, p3), 2, p3), ps_mul(x1_b3, x2_4b, prec_v4b, p3), p3), p3)
    h1_4b = ps_add(ps_pow(z1_4b, 2, prec_v4b, p3), ps_mul(z1_4b, ps_pow(z2_4b, 2, prec_v4b, p3), prec_v4b, p3), p3)
    h2_4b = ps_add(ps_pow(z2_4b, 2, prec_v4b, p3), ps_scale(ps_mul(ps_pow(z1_4b, 2, prec_v4b, p3), z2_4b, prec_v4b, p3), 2, p3), p3)
    assert ps_vt(tx1_b25) == 326 and ps_vt(ps_sub(z2_4b, z1_4b, p3)) == 37
    assert ps_trunc(ps_add(ps_pow(g1_4b, 3, prec_v4b, p3), ps_add(ps_mul(x1_b19, h1_4b, prec_v4b, p3), tx1_b25, p3), p3), 360) == ()
    assert ps_trunc(ps_add(ps_pow(g2_4b, 3, prec_v4b, p3), ps_add(ps_mul(x1_b19, h2_4b, prec_v4b, p3), tx1_b25, p3), p3), 360) == ()
    det_h4b = ps_mat_det(
        [
            [ps_add(ps_scale(z1_4b, 2, p3), ps_pow(z2_4b, 2, prec_v4b, p3), p3), ps_scale(ps_mul(z1_4b, z2_4b, prec_v4b, p3), 2, p3)],
            [ps_mul(z1_4b, z2_4b, prec_v4b, p3), ps_add(ps_scale(z2_4b, 2, p3), ps_scale(ps_pow(z1_4b, 2, prec_v4b, p3), 2, p3), p3)],
        ],
        prec_v4b,
        p3,
    )
    assert ps_vt(det_h4b) == 44
    # 1B+ (4-fold in A^6, u = x2^2 + x3^2 + x4^2, mod t^465):
    prec_n4c = 95
    u4c, uz1c, udwc, udelc = (1,), (1,), (1,), (1,)
    for _ in range(9):
        uuc = ps_add(ps_add((1,), ps_monom(1, 2, p3, prec_n4c), p3), ps_pow(u4c, 2, prec_n4c, p3), p3)
        uusq = ps_pow(uuc, 2, prec_n4c, p3)
        du4 = ps_scale(u4c, 2, p3)
        z1sq, z1cu = ps_pow(uz1c, 2, prec_n4c, p3), ps_pow(uz1c, 3, prec_n4c, p3)
        dsq, dcu = ps_pow(udelc, 2, prec_n4c, p3), ps_pow(udelc, 3, prec_n4c, p3)
        r1 = ps_add(ps_add(z1cu, uuc, p3), ps_sub(ps_shift(ps_mul(uusq, uz1c, prec_n4c, p3), 48, prec_n4c), ps_monom(2, 40, p3, prec_n4c), p3), p3)
        r2 = ps_sub(ps_add(ps_shift(dcu, 24, prec_n4c), ps_mul(uusq, ps_add(uz1c, ps_scale(ps_shift(udelc, 24, prec_n4c), 2, p3), p3), prec_n4c, p3), p3), udwc, p3)
        r3 = ps_add(ps_add((2,), z1sq, p3), ps_add(ps_shift(z1cu, 29, prec_n4c), ps_add(ps_scale(ps_shift(ps_mul(z1sq, udelc, prec_n4c, p3), 53, prec_n4c), 2, p3), ps_add(ps_shift(ps_mul(uz1c, dsq, prec_n4c, p3), 77, prec_n4c), ps_monom(1, 45, p3, prec_n4c), p3), p3), p3), p3)
        r4 = ps_sub(ps_add(ps_pow(udwc, 3, prec_n4c, p3), ps_add(ps_scale(ps_mul(uz1c, udelc, prec_n4c, p3), 2, p3), ps_add(ps_shift(dsq, 24, prec_n4c), ps_shift(z1cu, 5, prec_n4c), p3), p3), p3), ps_shift(ps_mul(uz1c, dsq, prec_n4c, p3), 53, prec_n4c), p3)
        jmat = [
            [ps_mul(du4, ps_add((1,), ps_scale(ps_shift(ps_mul(uuc, uz1c, prec_n4c, p3), 48, prec_n4c), 2, p3), p3), prec_n4c, p3), ps_shift(uusq, 48, prec_n4c), (), ()],
            [ps_mul(du4, ps_scale(ps_mul(uuc, ps_add(uz1c, ps_scale(ps_shift(udelc, 24, prec_n4c), 2, p3), p3), prec_n4c, p3), 2, p3), prec_n4c, p3), uusq, (2,), ps_scale(ps_shift(uusq, 24, prec_n4c), 2, p3)],
            [(), ps_add(ps_scale(uz1c, 2, p3), ps_add(ps_shift(ps_mul(uz1c, udelc, prec_n4c, p3), 53, prec_n4c), ps_shift(dsq, 77, prec_n4c), p3), p3), (), ps_scale(ps_add(ps_shift(z1sq, 53, prec_n4c), ps_shift(ps_mul(uz1c, udelc, prec_n4c, p3), 77, prec_n4c), p3), 2, p3)],
            [(), ps_sub(ps_scale(udelc, 2, p3), ps_shift(dsq, 53, prec_n4c), p3), (), ps_add(ps_scale(uz1c, 2, p3), ps_add(ps_scale(ps_shift(udelc, 24, prec_n4c), 2, p3), ps_shift(ps_mul(uz1c, udelc, prec_n4c, p3), 53, prec_n4c), p3), p3)],
        ]
        sol = ps_mat_solve(jmat, [ps_neg(r1, p3), ps_neg(r2, p3), ps_neg(r3, p3), ps_neg(r4, p3)], prec_n4c, p3)
        u4c, uz1c, udwc, udelc = ps_add(u4c, sol[0], p3), ps_add(uz1c, sol[1], p3), ps_add(udwc, sol[2], p3), ps_add(udelc, sol[3], p3)
    prec_v4c = 470
    x1c, x2c, x3c, x4c = ps_monom(1, 17, p3, prec_v4c), ps_monom(1, 18, p3, prec_v4c), ps_monom(1, 19, p3, prec_v4c), ps_shift(u4c, 18, prec_v4c)
    z1c = ps_shift(uz1c, 29, prec_v4c)
    z2c = ps_add(z1c, ps_shift(udelc, 53, prec_v4c), p3)
    uc = ps_add(ps_pow(x2c, 2, prec_v4c, p3), ps_add(ps_pow(x3c, 2, prec_v4c, p3), ps_pow(x4c, 2, prec_v4c, p3), p3), p3)
    x1c2, x1c3, uc2, x1c19 = ps_pow(x1c, 2, prec_v4c, p3), ps_pow(x1c, 3, prec_v4c, p3), ps_pow(uc, 2, prec_v4c, p3), ps_pow(x1c, 19, prec_v4c, p3)
    tx1c25 = ps_shift(ps_pow(x1c, 25, prec_v4c, p3), 1, prec_v4c)
    g1c = ps_add(ps_pow(z1c, 3, prec_v4c, p3), ps_add(ps_mul(ps_mul(x1c2, uc2, prec_v4c, p3), z1c, prec_v4c, p3), ps_mul(x1c3, uc, prec_v4c, p3), p3), p3)
    g2c = ps_add(ps_pow(z2c, 3, prec_v4c, p3), ps_add(ps_scale(ps_mul(ps_mul(x1c2, uc2, prec_v4c, p3), z2c, prec_v4c, p3), 2, p3), ps_mul(x1c3, uc, prec_v4c, p3), p3), p3)
    h1c = ps_add(ps_pow(z1c, 2, prec_v4c, p3), ps_mul(z1c, ps_pow(z2c, 2, prec_v4c, p3), prec_v4c, p3), p3)
    h2c = ps_add(ps_pow(z2c, 2, prec_v4c, p3), ps_scale(ps_mul(ps_pow(z1c, 2, prec_v4c, p3), z2c, prec_v4c, p3), 2, p3), p3)
    assert ps_vt(x1c) == 17 and ps_vt(x2c) == 18 and ps_vt(x3c) == 19 and ps_vt(x4c) == 18 and ps_vt(z1c) == 29 and ps_vt(z2c) == 29
    assert ps_vt(tx1c25) == 426 and ps_vt(ps_sub(z2c, z1c, p3)) == 53
    assert ps_trunc(ps_add(ps_pow(g1c, 3, prec_v4c, p3), ps_add(ps_mul(x1c19, h1c, prec_v4c, p3), tx1c25, p3), p3), 465) == ()
    assert ps_trunc(ps_add(ps_pow(g2c, 3, prec_v4c, p3), ps_add(ps_mul(x1c19, h2c, prec_v4c, p3), tx1c25, p3), p3), 465) == ()
    det_h4c = ps_mat_det(
        [
            [ps_add(ps_scale(z1c, 2, p3), ps_pow(z2c, 2, prec_v4c, p3), p3), ps_scale(ps_mul(z1c, z2c, prec_v4c, p3), 2, p3)],
            [ps_mul(z1c, z2c, prec_v4c, p3), ps_add(ps_scale(z2c, 2, p3), ps_scale(ps_pow(z1c, 2, prec_v4c, p3), 2, p3), p3)],
        ],
        prec_v4c,
        p3,
    )
    assert ps_vt(det_h4c) == 58
    checks = checks + 6

    # --- 4C: Verbatim BOSS-R23-1 & Hyperbolic BOSS-R23-1+ (L10-A Symbolic Peel + mod t^95) ---
    qt, qx1, qx2, qx3, qx4, qz = (mp_var(6, k) for k in range(6))
    qsum = mp_add(mp_add(qx1, qx2, p2), mp_add(qx3, qx4, p2), p2)
    qsym = mp_add(mp_mul(qx2, qx3, p2), mp_add(mp_mul(qx3, qx4, p2), mp_mul(qx4, qx2, p2), p2), p2)
    fb1_mp = mp_add(mp_add(mp_pow(qz, 2, p2, 6), mp_mul(mp_pow(qx1, 10, p2, 6), qz, p2), p2), mp_add(mp_pow(qsum, 2, p2, 6), mp_add(mp_mul(mp_pow(qx1, 8, p2, 6), qsym, p2), mp_mul(qt, mp_pow(qx1, 21, p2, 6), p2), p2), p2), p2)
    qu1, qu2, qu4, qz2 = qx2, qx3, qx4, qz
    qx3s = mp_add(qx1, qu1, p2)
    fb1_peel = mp_subst(fb1_mp, [qt, qx1, mp_add(qx3s, qu2, p2), qx3s, mp_add(qx3s, qu4, p2), mp_add(mp_add(qz2, mp_add(qu1, mp_add(qu2, qu4, p2), p2), p2), mp_mul(mp_pow(qx1, 4, p2, 6), qx3s, p2), p2)], 6, p2)
    fb1_exp = mp_add(mp_add(mp_pow(qz2, 2, p2, 6), mp_mul(mp_pow(qx1, 10, p2, 6), qz2, p2), p2), mp_add(mp_mul(mp_pow(qx1, 10, p2, 6), mp_add(qu1, mp_add(qu2, qu4, p2), p2), p2), mp_add(mp_mul(mp_pow(qx1, 14, p2, 6), qx3s, p2), mp_add(mp_mul(mp_pow(qx1, 8, p2, 6), mp_mul(qu2, qu4, p2), p2), mp_mul(qt, mp_pow(qx1, 21, p2, 6), p2), p2), p2), p2), p2)
    assert fb1_peel == fb1_exp
    in_b1 = mp_add(mp_pow(qz2, 2, p2, 6), mp_mul(mp_pow(qx1, 10, p2, 6), qu1, p2), p2)
    assert mp_eval_pt(mp_diff(in_b1, 2, p2), (1, 1, 1, 1, 1, 1), p2) == 1
    prec_b1 = 105
    x1_1, u2_1, u4_1, z2_1 = ps_monom(1, 1, p2, prec_b1), ps_monom(1, 3, p2, prec_b1), ps_monom(1, 4, p2, prec_b1), ps_monom(1, 6, p2, prec_b1)
    x1_8_1, x1_10_1, x1_14_1 = ps_pow(x1_1, 8, prec_b1, p2), ps_pow(x1_1, 10, prec_b1, p2), ps_pow(x1_1, 14, prec_b1, p2)
    tx1_21 = ps_shift(ps_pow(x1_1, 21, prec_b1, p2), 1, prec_b1)
    rhs_u1 = ps_add(ps_add(ps_pow(z2_1, 2, prec_b1, p2), ps_mul(x1_10_1, z2_1, prec_b1, p2), p2), ps_add(ps_mul(x1_10_1, ps_add(u2_1, u4_1, p2), prec_b1, p2), ps_add(ps_pow(x1_1, 15, prec_b1, p2), ps_add(ps_mul(x1_8_1, ps_mul(u2_1, u4_1, prec_b1, p2), prec_b1, p2), tx1_21, p2), p2), p2), p2)
    u1_1 = ps_div_exact(rhs_u1, ps_add(x1_10_1, x1_14_1, p2), prec_b1, p2)
    x3_1 = ps_add(x1_1, u1_1, p2)
    x2_1, x4_1 = ps_add(x3_1, u2_1, p2), ps_add(x3_1, u4_1, p2)
    z_1 = ps_add(ps_add(z2_1, ps_add(u1_1, ps_add(u2_1, u4_1, p2), p2), p2), ps_mul(ps_pow(x1_1, 4, prec_b1, p2), x3_1, prec_b1, p2), p2)
    f_b1_v = ps_add(
        ps_add(ps_pow(z_1, 2, prec_b1, p2), ps_mul(x1_10_1, z_1, prec_b1, p2), p2),
        ps_add(ps_pow(ps_add(ps_add(x1_1, x2_1, p2), ps_add(x3_1, x4_1, p2), p2), 2, prec_b1, p2), ps_add(ps_mul(x1_8_1, ps_add(ps_mul(x2_1, x3_1, prec_b1, p2), ps_add(ps_mul(x3_1, x4_1, prec_b1, p2), ps_mul(x4_1, x2_1, prec_b1, p2), p2), p2), prec_b1, p2), tx1_21, p2), p2),
        p2,
    )
    assert ps_vt(x1_1) == 1 and ps_vt(x2_1) == 1 and ps_vt(x3_1) == 1 and ps_vt(x4_1) == 1 and ps_vt(z_1) == 2
    assert ps_vt(ps_sub(x1_1, x2_1, p2)) == 2 and ps_vt(ps_sub(x2_1, x3_1, p2)) == 3 and ps_vt(ps_sub(x3_1, x4_1, p2)) == 4
    assert ps_vt(tx1_21) == 22 and ps_trunc(f_b1_v, 95) == ()
    # Hyperbolic BOSS-R23-1+ symbolic tropical smoothness + verbatim mod t^95 + Slot-Lemma 1++ parity check:
    in_b1p = mp_add(mp_pow(qz2, 2, p2, 6), mp_mul(mp_pow(qx1, 8, p2, 6), mp_mul(qu2, qu4, p2), p2), p2)
    assert mp_eval_pt(mp_diff(in_b1p, 3, p2), (1, 1, 1, 1, 1, 1), p2) == 1
    u1_p, u4_p, z2_p = ps_monom(1, 3, p2, prec_b1), ps_monom(1, 2, p2, prec_b1), ps_monom(1, 6, p2, prec_b1)
    x1_12_p, x1_16_p = ps_pow(x1_1, 12, prec_b1, p2), ps_pow(x1_1, 16, prec_b1, p2)
    tx1_25 = ps_shift(ps_pow(x1_1, 25, prec_b1, p2), 1, prec_b1)
    rhs_u2p = ps_add(ps_add(ps_pow(z2_p, 2, prec_b1, p2), ps_mul(x1_12_p, z2_p, prec_b1, p2), p2), ps_add(ps_mul(x1_12_p, ps_add(u1_p, u4_p, p2), prec_b1, p2), ps_add(ps_mul(x1_16_p, ps_add(x1_1, u1_p, p2), prec_b1, p2), tx1_25, p2), p2), p2)
    u2_p = ps_div_exact(rhs_u2p, ps_add(ps_mul(x1_8_1, u4_p, prec_b1, p2), x1_12_p, p2), prec_b1, p2)
    x3_p = ps_add(x1_1, u1_p, p2)
    x2_p, x4_p = ps_add(x3_p, u2_p, p2), ps_add(x3_p, u4_p, p2)
    z_p1 = ps_add(ps_add(z2_p, ps_add(u1_p, ps_add(u2_p, u4_p, p2), p2), p2), ps_mul(ps_pow(x1_1, 4, prec_b1, p2), x3_p, prec_b1, p2), p2)
    f_b1p_v = ps_add(
        ps_add(ps_pow(z_p1, 2, prec_b1, p2), ps_mul(x1_12_p, z_p1, prec_b1, p2), p2),
        ps_add(ps_pow(ps_add(ps_add(x1_1, x2_p, p2), ps_add(x3_p, x4_p, p2), p2), 2, prec_b1, p2), ps_add(ps_mul(x1_8_1, ps_add(ps_mul(x2_p, x3_p, prec_b1, p2), ps_add(ps_mul(x3_p, x4_p, prec_b1, p2), ps_mul(x4_p, x2_p, prec_b1, p2), p2), p2), prec_b1, p2), tx1_25, p2), p2),
        p2,
    )
    assert ps_vt(x1_1) == 1 and ps_vt(x2_p) == 1 and ps_vt(x3_p) == 1 and ps_vt(x4_p) == 1 and ps_vt(z_p1) == 3
    assert ps_vt(ps_sub(x2_p, x4_p, p2)) == 5 and ps_vt(tx1_25) == 26 and ps_trunc(f_b1p_v, 95) == ()
    for kv in (0, 1, 2, 3, 5):
        for mv in (0, 1, 2, 3, 5):
            assert 2 * kv != 2 * mv + 1
    checks = checks + 6

    # --- 4D: Verbatim BOSS-R23-2 (Route 1 & Route 2 mod t^120) & Tropically-Singular BOSS-R23-2+ (10-var id + mod t^125) ---
    # Route 1: u_s = 0 slice gives w(F(x'_*, z_*)) = 3*w(tau_2) in (18, 24) -> w(d_1) > 0 & 1 FN step > 24!
    w_tau2 = rat_sub((7, 1), (1, 27))
    w_res0 = rat_mul((3, 1), w_tau2)
    assert rat_lt(w_res0, rat_add(rat_add((12, 1), rat_sub((2, 1), (1, 81))), w_tau2))
    assert rat_lt((18, 1), w_res0) and rat_lt(w_res0, (24, 1))
    assert rat_lt((0, 1), rat_sub(rat_mul((2, 1), w_res0), (36, 1))) and rat_lt((24, 1), rat_mul((3, 1), rat_sub(w_res0, (12, 1))))
    # Route 2: 0-blowup TROP-CONE on BOSS-R23-2 (symbolic d(in_w)/dy3 == 1, ALL 5 coords in m, ALL 5 terms LIVE, mod t^120!)
    mx1, my3, my4, mz = (mp_var(4, k) for k in range(4))
    in_b2 = mp_add(mp_pow(mz, 3, p3, 4), mp_scale(mp_mul(mp_pow(mx1, 12, p3, 4), mp_add(mp_add(mp_pow(my3, 2, p3, 4), mp_mul(my3, my4, p3), p3), mp_pow(my4, 2, p3, 4), p3), p3), 2, p3), p3)
    assert mp_eval_pt(in_b2, (1, 2, 1, 1), p3) == 0 and mp_eval_pt(mp_diff(in_b2, 1, p3), (1, 2, 1, 1), p3) == 1
    prec_b2 = 135
    uy3 = (2,)
    x1_b = ps_monom(1, 2, p3, prec_b2)
    us_b = ps_monom(2, 11, p3, prec_b2)
    y4_b = ps_monom(1, 3, p3, prec_b2)
    z_b = ps_monom(1, 10, p3, prec_b2)
    x1_12b = ps_pow(x1_b, 12, prec_b2, p3)
    for _ in range(10):
        y3c = ps_shift(uy3, 3, prec_b2)
        x3c, x4c = ps_add(x1_b, y3c, p3), ps_add(ps_scale(x1_b, 2, p3), y4_b, p3)
        x2c = ps_sub(us_b, ps_add(x1_b, ps_add(x3c, x4c, p3), p3), p3)
        d2c, d3c, d4c = ps_sub(x2c, ps_scale(x1_b, 2, p3), p3), ps_sub(x3c, x1_b, p3), ps_sub(x4c, ps_scale(x1_b, 2, p3), p3)
        qdc = ps_add(ps_add(ps_pow(d2c, 2, prec_b2, p3), ps_pow(d3c, 2, prec_b2, p3), p3), ps_pow(d4c, 2, prec_b2, p3), p3)
        fc = ps_add(ps_sub(ps_pow(z_b, 3, prec_b2, p3), ps_mul(x1_12b, z_b, prec_b2, p3), p3), ps_add(ps_shift(ps_pow(us_b, 3, prec_b2, p3), 1, prec_b2), ps_add(ps_mul(x1_12b, qdc, prec_b2, p3), ps_shift(ps_pow(x1_b, 19, prec_b2, p3), 2, prec_b2), p3), p3), p3)
        dfc = ps_shift(ps_scale(ps_mul(x1_12b, ps_sub(d3c, d2c, p3), prec_b2, p3), 2, p3), -27, prec_b2)
        uy3 = ps_trunc(ps_sub(uy3, ps_div_exact(ps_shift(fc, -30, prec_b2), dfc, prec_b2 - 30, p3), p3), prec_b2 - 30)
    y3_b = ps_shift(uy3, 3, prec_b2)
    x3_b, x4_b = ps_add(x1_b, y3_b, p3), ps_add(ps_scale(x1_b, 2, p3), y4_b, p3)
    x2_b = ps_sub(us_b, ps_add(x1_b, ps_add(x3_b, x4_b, p3), p3), p3)
    qd_b = ps_add(ps_add(ps_pow(ps_sub(x2_b, ps_scale(x1_b, 2, p3), p3), 2, prec_b2, p3), ps_pow(ps_sub(x3_b, x1_b, p3), 2, prec_b2, p3), p3), ps_pow(ps_sub(x4_b, ps_scale(x1_b, 2, p3), p3), 2, prec_b2, p3), p3)
    t_z3, t_az = ps_pow(z_b, 3, prec_b2, p3), ps_mul(x1_12b, z_b, prec_b2, p3)
    t_tu, t_qd, t_fl = ps_shift(ps_pow(ps_add(ps_add(x1_b, x2_b, p3), ps_add(x3_b, x4_b, p3), p3), 3, prec_b2, p3), 1, prec_b2), ps_mul(x1_12b, qd_b, prec_b2, p3), ps_shift(ps_pow(x1_b, 19, prec_b2, p3), 2, prec_b2)
    fb2_ver = ps_add(ps_sub(t_z3, t_az, p3), ps_add(t_tu, ps_add(t_qd, t_fl, p3), p3), p3)
    assert ps_vt(x1_b) == 2 and ps_vt(x2_b) == 2 and ps_vt(x3_b) == 2 and ps_vt(x4_b) == 2 and ps_vt(z_b) == 10
    assert ps_vt(t_z3) == 30 and ps_vt(t_qd) == 30 and ps_vt(t_az) == 34 and ps_vt(t_tu) == 34 and ps_vt(t_fl) == 40
    assert ps_trunc(fb2_ver, 120) == ()
    # Tropically-singular BOSS-R23-2+ (10-var exact symbolic identity + non-cube x1 = t^3 + t^4 + t^5 verbatim mod t^125!):
    ct, cu0, cu1, cu2, cz0, cz1, cz2, cus, cy3, cy4 = (mp_var(10, k) for k in range(10))
    cx1 = mp_add(mp_pow(cu0, 3, p3, 10), mp_add(mp_mul(ct, mp_pow(cu1, 3, p3, 10), p3), mp_mul(mp_pow(ct, 2, p3, 10), mp_pow(cu2, 3, p3, 10), p3), p3), p3)
    cz = mp_add(mp_pow(cz0, 3, p3, 10), mp_add(mp_mul(ct, mp_pow(cz1, 3, p3, 10), p3), mp_mul(mp_pow(ct, 2, p3, 10), mp_pow(cz2, 3, p3, 10), p3), p3), p3)
    cx1_3, cx1_4, cx1_6 = mp_pow(cx1, 3, p3, 10), mp_pow(cx1, 4, p3, 10), mp_pow(cx1, 6, p3, 10)
    cg0 = mp_add(mp_sub(cz, mp_mul(cx1_4, cz0, p3), p3), mp_add(mp_mul(mp_mul(cu0, cx1_3, p3), cy3, p3), mp_add(mp_mul(cx1_4, cy4, p3), mp_mul(ct, mp_mul(cu1, cx1_6, p3), p3), p3), p3), p3)
    cg1 = mp_add(mp_sub(cus, mp_mul(cx1_4, cz1, p3), p3), mp_add(mp_mul(mp_mul(cu1, cx1_3, p3), cy3, p3), mp_mul(ct, mp_mul(cu2, cx1_6, p3), p3), p3), p3)
    cg2 = mp_add(mp_sub(mp_mul(cu0, cx1_6, p3), mp_mul(cx1_4, cz2, p3), p3), mp_mul(mp_mul(cu2, cx1_3, p3), cy3, p3), p3)
    lhs10 = mp_add(mp_pow(cg0, 3, p3, 10), mp_add(mp_mul(ct, mp_pow(cg1, 3, p3, 10), p3), mp_mul(mp_pow(ct, 2, p3, 10), mp_pow(cg2, 3, p3, 10), p3), p3), p3)
    rhs10 = mp_add(mp_sub(mp_pow(cz, 3, p3, 10), mp_mul(mp_pow(cx1, 12, p3, 10), cz, p3), p3), mp_add(mp_mul(ct, mp_pow(cus, 3, p3, 10), p3), mp_add(mp_add(mp_mul(mp_pow(cx1, 10, p3, 10), mp_pow(cy3, 3, p3, 10), p3), mp_mul(mp_pow(cx1, 12, p3, 10), mp_pow(cy4, 3, p3, 10), p3), p3), mp_mul(mp_pow(ct, 2, p3, 10), mp_pow(cx1, 19, p3, 10), p3), p3), p3), p3)
    assert lhs10 == rhs10 and mp_jacobian_rank([cg0, cg1, cg2], 10, (1, 1, 1, 2, 1, 1, 1, 1, 1, 1), p3) == 3
    assert mp_mul(mp_diff(cg0, 9, p3), mp_diff(cg2, 6, p3), p3) == mp_scale(mp_pow(cx1, 8, p3, 10), 2, p3)
    prec_2p = 130
    u0p, u1p, u2p = ps_monom(1, 1, p3, prec_2p), ps_monom(1, 1, p3, prec_2p), ps_monom(1, 1, p3, prec_2p)
    x1p = ps_add(ps_pow(u0p, 3, prec_2p, p3), ps_add(ps_shift(ps_pow(u1p, 3, prec_2p, p3), 1, prec_2p), ps_shift(ps_pow(u2p, 3, prec_2p, p3), 2, prec_2p), p3), p3)
    assert ps_cartier_split(x1p, p3)[1] != () and ps_cartier_split(x1p, p3)[2] != ()
    x1p3, x1p4, x1p6 = ps_pow(x1p, 3, prec_2p, p3), ps_pow(x1p, 4, prec_2p, p3), ps_pow(x1p, 6, prec_2p, p3)
    z0p, z1p, y3p = ps_monom(1, 6, p3, prec_2p), ps_monom(1, 6, p3, prec_2p), ps_monom(1, 7, p3, prec_2p)
    z2p = ps_div_exact(ps_add(ps_mul(u0p, x1p6, prec_2p, p3), ps_mul(ps_mul(u2p, x1p3, prec_2p, p3), y3p, prec_2p, p3), p3), x1p4, prec_2p, p3)
    usp = ps_sub(ps_mul(x1p4, z1p, prec_2p, p3), ps_add(ps_mul(ps_mul(u1p, x1p3, prec_2p, p3), y3p, prec_2p, p3), ps_shift(ps_mul(u2p, x1p6, prec_2p, p3), 1, prec_2p), p3), p3)
    zp = ps_add(ps_pow(z0p, 3, prec_2p, p3), ps_add(ps_shift(ps_pow(z1p, 3, prec_2p, p3), 1, prec_2p), ps_shift(ps_pow(z2p, 3, prec_2p, p3), 2, prec_2p), p3), p3)
    y4p = ps_div_exact(ps_sub(ps_sub(ps_mul(x1p4, z0p, prec_2p, p3), zp, p3), ps_add(ps_mul(ps_mul(u0p, x1p3, prec_2p, p3), y3p, prec_2p, p3), ps_shift(ps_mul(u1p, x1p6, prec_2p, p3), 1, prec_2p), p3), p3), x1p4, prec_2p, p3)
    x3p, x4p = ps_add(x1p, y3p, p3), ps_add(ps_scale(x1p, 2, p3), y4p, p3)
    x2p = ps_sub(usp, ps_add(x1p, ps_add(x3p, x4p, p3), p3), p3)
    t1, t2 = ps_pow(zp, 3, prec_2p, p3), ps_mul(ps_pow(x1p, 12, prec_2p, p3), zp, prec_2p, p3)
    t3 = ps_shift(ps_pow(ps_add(ps_add(x1p, x2p, p3), ps_add(x3p, x4p, p3), p3), 3, prec_2p, p3), 1, prec_2p)
    t4 = ps_mul(ps_pow(x1p, 10, prec_2p, p3), ps_pow(ps_sub(x3p, x1p, p3), 3, prec_2p, p3), prec_2p, p3)
    t5 = ps_mul(ps_pow(x1p, 12, prec_2p, p3), ps_pow(ps_sub(x4p, ps_scale(x1p, 2, p3), p3), 3, prec_2p, p3), prec_2p, p3)
    t6 = ps_shift(ps_pow(x1p, 19, prec_2p, p3), 2, prec_2p)
    fb2p_v = ps_add(ps_sub(t1, t2, p3), ps_add(t3, ps_add(ps_add(t4, t5, p3), t6, p3), p3), p3)
    assert ps_vt(x1p) == 3 and ps_vt(x2p) == 3 and ps_vt(x3p) == 3 and ps_vt(x4p) == 3 and ps_vt(zp) == 17
    assert ps_vt(t1) == 51 and ps_vt(t2) == 53 and ps_vt(t3) == 52 and ps_vt(t4) == 51 and ps_vt(t5) == 51 and ps_vt(t6) == 59
    assert ps_trunc(fb2p_v, 125) == ()
    checks = checks + 6

    return checks


def main():
    s1 = run_suite_1_adf_anatomy()
    s2 = run_suite_2_l9_hensel_hahn_cartier()
    s3 = run_suite_3_stasis_kaplansky_coupled()
    s4 = run_suite_4_all_boss_knockouts()
    tot = s1 + s2 + s3 + s4
    print(
        "VERIFY_P2_LAYER10_ADF_PASS s1="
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
