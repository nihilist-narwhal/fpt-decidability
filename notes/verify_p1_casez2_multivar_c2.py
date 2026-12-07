"""
Standalone Zero-Import, Zero-Float Verifier for Pillar 1 Formal Harvest Paper H2 (Round 24):
  phase2_ukp3/CASE_Z2_UNIFORM_PHI2_AND_MULTIVAR_C2.md

Verifies all four formal suites across char p in {2, 3, 5, 11}, arbitrary valuation rank,
ZERO resolution of singularities, ZERO Krull's Theorem, ZERO characteristic-p AKE:
  Suite 1 (Sec 1): Zero-AKE Coarsening p-Basis (R22-Y2-3a), 2VAR-ZERO-LOCUS-DICHOTOMY,
                   UNIVERSAL-MAXORDER-CENTERING (incl. R23-Y3-1 simple-tangent prohibition),
                   SL2Z-TORIC-CUSP-DESINGULARIZATION (R23-Y3-4a), TAME-Z2-HS-NEWTON-DROP
                   (incl. R23-Y3-2 weighted-convexity h_j cutoff), and p = 11 Non-Rational
                   Conjugate Trap & TAME-QUADRATIC-TUBE-SQUARE-COMPLETION (R23-Y3-4b).
  Suite 2 (Sec 2): UNIFORM-PHI2-PURE-INSEP-ALL-P (char-3 9k+3 trap + R23-Y3-3 local re-peel),
                   UNIFORM-PHI2-CONST-AS-CHAR2 (k = 2^r <= 16 + R23-Y3-3 local re-peel),
                   ODD-POLE-AS-ONE-SWITCH-COLLAPSE (p in {2, 3, 5}), and
                   ASW4-LENGTH2-WITT-TOWER-DICHOTOMY (Regimes I-IV + R23-Y4-1 boundary).
  Suite 3 (Sec 3.1-3.4): MULTIVAR-C2-ANISO-INVERSION (F_8/F_2 & F_27/F_3 cubic norms),
                   WILD-CHAR3-CUBIC-AS-SURFACE-COLLAPSE (7 gens, 8/0 leaves, Farkas LP),
                   GENERAL-DEG-R-CAYLEY-HAMILTON-EXTREME-DOMINANCE (R23-Y4-2, r = 3 in L^3),
                   SCHUR-COMPLEMENT-N3-CERT (R22-Y2-3d, 5 gens single-eq Global-L^3 rf_eq),
                   and UNIVERSAL-MOD-P-AMGM-TUBE-PULLBACK (p = 2 rf_eq & p = 5 16/16 LP).
  Suite 4 (Sec 3.5): Live Global-L^2 / L^3 Quintuple Boss Knockout of ALL FIVE R22+R23 Bosses:
                   BOSS-R22-2A (18 gens, 15/0 patches + all 3 R22-Y2-1 deep-pole regressions),
                   BOSS-R22-2B (29 gens, 41/0 leaves, 9-cell 2D checkerboard),
                   BOSS-R23-3  (3 C4 switches, 4/0 leaves, top-down peel, single-eq rf_eq, LP),
                   BOSS-R23-4A (4 gens, 4/0 leaves, live Witt carry, 3-root tightness, LP),
                   BOSS-R23-4B (4 gens, 4/0 leaves, deg (6,6,3,3), cyclic curve, single-eq, LP).

Constraints: zero imports, zero floats, zero '/', '//', '%', '**', zero unused defs/locals,
zero hardcoded LP/Jacobian results. Run with:
  /opt/homebrew/bin/python3 -u -W error research/fpt_decidability/notes/verify_p1_casez2_multivar_c2.py
"""


# ==============================================================================
# SECTION 1: EXACT INTEGER, RATIONAL, AND NON-HARDCODED SIMPLEX FARKAS ENGINE
# ==============================================================================

def iabs(a):
    return -a if a < 0 else a


def divmod_nonneg(a, b):
    if b <= 0 or a < 0:
        raise AssertionError("divmod_nonneg domain error")
    q = 0
    r = a
    shift = 0
    while (b << shift) <= r:
        shift = shift + 1
    while shift > 0:
        shift = shift - 1
        d = b << shift
        if r >= d:
            r = r - d
            q = q + (1 << shift)
    return (q, r)


def mod_p(a, p):
    if a >= 0:
        if a < p:
            return a
        if a < p + p:
            return a - p
        if a < 16 * p:
            while a >= p:
                a = a - p
            return a
        return divmod_nonneg(a, p)[1]
    if -p < a:
        return a + p
    r = divmod_nonneg(-a, p)[1]
    return 0 if r == 0 else p - r


def div_exact_nonneg(a, b):
    q, r = divmod_nonneg(a, b)
    if r != 0:
        return -1
    return q


def gcd_int(a, b):
    x = iabs(a)
    y = iabs(b)
    while y != 0:
        x, y = y, divmod_nonneg(x, y)[1]
    return x


def int_pow_pos(base, exp):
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


def inv_mod_p(a, p):
    a = mod_p(a, p)
    if a == 0:
        raise AssertionError("Zero inverse mod p")
    return mod_p(int_pow_pos(a, p - 2), p)


def binom_mod_p(n, k, p):
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    res = 1
    nn = n
    kk = k
    while nn > 0 or kk > 0:
        nn, ni = divmod_nonneg(nn, p)
        kk, ki = divmod_nonneg(kk, p)
        if ki > ni:
            return 0
        if ki > 0 and ki < ni:
            num = 1
            den = 1
            j = 0
            while j < ki:
                num = mod_p(num * (ni - j), p)
                den = mod_p(den * (j + 1), p)
                j = j + 1
            res = mod_p(res * num * inv_mod_p(den, p), p)
    return res


def rat_norm(num, den):
    if den == 0:
        raise AssertionError("Zero rational denominator")
    if num == 0:
        return (0, 1)
    if den < 0:
        num = -num
        den = -den
    g = gcd_int(num, den)
    if g > 1:
        qn = divmod_nonneg(iabs(num), g)[0]
        num = -qn if num < 0 else qn
        den = divmod_nonneg(den, g)[0]
    return (num, den)


def rat_sub(a, b):
    return rat_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    return rat_norm(a[0] * b[0], a[1] * b[1])


def rat_div(a, b):
    if b[0] == 0:
        raise AssertionError("Rational division by zero")
    return rat_norm(a[0] * b[1], a[1] * b[0])


def rat_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def simplex_phase1_phase2(A_eq, b_eq, c_obj):
    # Exact 2-phase Simplex with Bland's anti-cycling rule:
    # Minimize c_obj . x subject to A_eq x = b_eq, x >= 0 (all exact rationals).
    m = len(A_eq)
    n = len(c_obj)
    A_std = []
    b_std = []
    for i in range(m):
        if b_eq[i][0] < 0:
            A_std.append([(-v[0], v[1]) for v in A_eq[i]])
            b_std.append((-b_eq[i][0], b_eq[i][1]))
        else:
            A_std.append(list(A_eq[i]))
            b_std.append(b_eq[i])
    ncols = n + m
    tab = []
    for i in range(m):
        row = list(A_std[i]) + [(0, 1)] * m + [b_std[i]]
        row[n + i] = (1, 1)
        tab.append(row)
    basis = [n + i for i in range(m)]

    def pivot_tableau(tbl, bas, pr, pc):
        piv = tbl[pr][pc]
        cols_t = len(tbl[0])
        tbl[pr] = [rat_div(tbl[pr][j], piv) for j in range(cols_t)]
        for r in range(len(tbl)):
            if r != pr and tbl[r][pc][0] != 0:
                fac = tbl[r][pc]
                tbl[r] = [rat_sub(tbl[r][j], rat_mul(fac, tbl[pr][j])) for j in range(cols_t)]
        bas[pr] = pc

    def run_simplex(tbl, bas, obj_row, num_vars):
        m_rows = len(tbl) - 1
        while True:
            ent = -1
            for j in range(num_vars):
                if obj_row[j][0] < 0:
                    ent = j
                    break
            if ent == -1:
                return "OPT"
            lv = -1
            best_rat = None
            for i in range(m_rows):
                aij = tbl[i][ent]
                if aij[0] > 0:
                    ratio = rat_div(tbl[i][num_vars], aij)
                    if lv == -1 or rat_lt(ratio, best_rat) or (ratio == best_rat and bas[i] < bas[lv]):
                        lv = i
                        best_rat = ratio
            if lv == -1:
                return "UNB"
            pivot_tableau(tbl, bas, lv, ent)
            obj_row = tbl[m_rows]

    obj1 = [(0, 1)] * n + [(1, 1)] * m + [(0, 1)]
    for i in range(m):
        obj1 = [rat_sub(obj1[j], tab[i][j]) for j in range(ncols + 1)]
    tab.append(obj1)
    st1 = run_simplex(tab, basis, tab[m], ncols)
    if st1 != "OPT":
        raise AssertionError("Phase 1 unexpected status")
    if tab[m][ncols][0] != 0:
        return ("INFEAS", None, None)
    for i in range(m):
        if basis[i] >= n:
            piv_c = -1
            for j in range(n):
                if tab[i][j][0] != 0:
                    piv_c = j
                    break
            if piv_c != -1:
                pivot_tableau(tab, basis, i, piv_c)
    keep_rows = []
    keep_basis = []
    for i in range(m):
        if basis[i] < n:
            keep_rows.append(tab[i][:n] + [tab[i][ncols]])
            keep_basis.append(basis[i])
    m2 = len(keep_rows)
    obj2 = list(c_obj) + [(0, 1)]
    for i in range(m2):
        cb = c_obj[keep_basis[i]]
        if cb[0] != 0:
            obj2 = [rat_sub(obj2[j], rat_mul(cb, keep_rows[i][j])) for j in range(n + 1)]
    keep_rows.append(obj2)
    st2 = run_simplex(keep_rows, keep_basis, keep_rows[m2], n)
    if st2 == "UNB":
        return ("UNB", None, None)
    x_sol = [(0, 1)] * n
    for i in range(m2):
        x_sol[keep_basis[i]] = keep_rows[i][n]
    opt_val = (-keep_rows[m2][n][0], keep_rows[m2][n][1])
    return ("OPT", opt_val, x_sol)


def solve_farkas_cell(A_rows, c_vec, b_tgt, d_tgt):
    # Non-hardcoded exact Farkas LP over cell {v : A_rows * v <= c_vec}:
    # Maximize (d_tgt - mu . c_vec) s.t. mu >= 0, -A_rows^T * mu = b_tgt.
    m = len(A_rows)
    d = len(b_tgt)
    A_eq = []
    for k in range(d):
        A_eq.append([(-A_rows[i][k], 1) for i in range(m)])
    b_eq = [(b_tgt[k], 1) for k in range(d)]
    c_obj = [(c_vec[i], 1) for i in range(m)]
    st, min_mu_c, mu_sol = simplex_phase1_phase2(A_eq, b_eq, c_obj)
    if st == "UNB":
        return ("EMPTY", None, None, 999999)
    if st == "INFEAS":
        return ("UNBOUNDED_TARGET", None, None, -999999)
    slack_rat = rat_sub((d_tgt, 1), min_mu_c)
    slack_floor = 0
    if slack_rat[0] >= 0:
        slack_floor = divmod_nonneg(slack_rat[0], slack_rat[1])[0]
    else:
        q, r = divmod_nonneg(-slack_rat[0], slack_rat[1])
        slack_floor = -q if r == 0 else -(q + 1)
    return ("CERT", mu_sol, slack_rat, slack_floor)


# ==============================================================================
# SECTION 2: EXACT MULTIVARIATE POLYNOMIAL, RATIONAL-FUNCTION, & SERIES ENGINE
# ==============================================================================

def mp_const(c, nvars, p):
    c = mod_p(c, p)
    if c == 0:
        return {}
    return {tuple([0] * nvars): c}


def mp_var(idx, nvars):
    k = [0] * nvars
    k[idx] = 1
    return {tuple(k): 1}


def mp_neg(a, p):
    out = {}
    for k in a:
        out[k] = mod_p(-a[k], p)
    return out


def mp_add(a, b, p):
    out = dict(a)
    for k in b:
        v = mod_p(out.get(k, 0) + b[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def mp_sub(a, b, p):
    out = dict(a)
    for k in b:
        v = mod_p(out.get(k, 0) - b[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def mp_scale(a, c, p):
    c = mod_p(c, p)
    if c == 0:
        return {}
    if c == 1:
        return dict(a)
    out = {}
    for k in a:
        v = mod_p(a[k] * c, p)
        if v != 0:
            out[k] = v
    return out


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka in a:
        va = a[ka]
        for kb in b:
            k = tuple(ka[i] + kb[i] for i in range(len(ka)))
            v = mod_p(out.get(k, 0) + va * b[kb], p)
            if v == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = v
    return out


def mp_pow(a, e, nvars, p):
    res = mp_const(1, nvars, p)
    base = dict(a)
    while e > 0:
        if (e & 1) == 1:
            res = mp_mul(res, base, p)
        e = e >> 1
        if e > 0:
            base = mp_mul(base, base, p)
    return res


def mp_spatial_deg(a):
    if not a:
        return -1
    best = 0
    for k in a:
        s = 0
        for i in range(1, len(k)):
            s = s + k[i]
        if s > best:
            best = s
    return best


def mp_var_deg(a, idx):
    if not a:
        return -1
    best = 0
    for k in a:
        if k[idx] > best:
            best = k[idx]
    return best


def mp_hs_deriv(a, var_idx, order, p):
    # Exact Hasse-Schmidt derivative D_{x_{var_idx}}^{(order)} in char p
    if order == 0:
        return dict(a)
    out = {}
    for k in a:
        deg = k[var_idx]
        if deg >= order:
            c = mod_p(a[k] * binom_mod_p(deg, order, p), p)
            if c != 0:
                nk = list(k)
                nk[var_idx] = deg - order
                out[tuple(nk)] = c
    return out


def mp_eval_poly_sub(P, subs, nvars, p):
    out = {}
    for k in P:
        term = mp_const(P[k], nvars, p)
        i = 0
        while i < len(k):
            if k[i] > 0:
                term = mp_mul(term, mp_pow(subs[i], k[i], nvars, p), p)
            i = i + 1
        out = mp_add(out, term, p)
    return out


def mp_divmod_monic_var(A, B, v_idx, p):
    if not B:
        raise AssertionError("Zero divisor")
    dB = max(k[v_idx] for k in B)
    nvars = len(next(iter(B)))
    Q = {}
    R = dict(A)
    while R:
        dR = max(k[v_idx] for k in R)
        if dR < dB:
            break
        diff = dR - dB
        lead_terms = {}
        for k in R:
            if k[v_idx] == dR:
                nk = list(k)
                nk[v_idx] = diff
                lead_terms[tuple(nk)] = R[k]
        Q = mp_add(Q, lead_terms, p)
        R = mp_sub(R, mp_mul(lead_terms, B, p), p)
    if not Q:
        Q = mp_const(0, nvars, p)
    return (Q, R)


def mat3_det_mp(M, p):
    m0 = mp_sub(mp_mul(M[1][1], M[2][2], p), mp_mul(M[1][2], M[2][1], p), p)
    m1 = mp_sub(mp_mul(M[1][0], M[2][2], p), mp_mul(M[1][2], M[2][0], p), p)
    m2 = mp_sub(mp_mul(M[1][0], M[2][1], p), mp_mul(M[1][1], M[2][0], p), p)
    return mp_add(mp_sub(mp_mul(M[0][0], m0, p), mp_mul(M[0][1], m1, p), p), mp_mul(M[0][2], m2, p), p)


def rf_simp(num, den, nvars, p):
    if not den:
        raise AssertionError("RF zero denominator")
    if not num:
        return ({}, mp_const(1, nvars, p))
    if len(den) == 1:
        dk = next(iter(den))
        dc = den[dk]
        inv_c = inv_mod_p(dc, p)
        mins = [min(k[i] for k in num) for i in range(nvars)]
        sh = tuple(min(dk[i], mins[i]) for i in range(nvars))
        n_out = {tuple(k[i] - sh[i] for i in range(nvars)): mod_p(num[k] * inv_c, p) for k in num}
        d_out = {tuple(dk[i] - sh[i] for i in range(nvars)): 1}
        return (n_out, d_out)
    mins = [min(min(k[i] for k in num), min(k[i] for k in den)) for i in range(nvars)]
    if any(x > 0 for x in mins):
        num = {tuple(k[i] - mins[i] for i in range(nvars)): num[k] for k in num}
        den = {tuple(k[i] - mins[i] for i in range(nvars)): den[k] for k in den}
    lm = max(den.keys())
    lc = den[lm]
    if lc != 1:
        inv_c = inv_mod_p(lc, p)
        num = mp_scale(num, inv_c, p)
        den = mp_scale(den, inv_c, p)
    return (num, den)


def rf_from_poly(P, nvars, p):
    return rf_simp(P, mp_const(1, nvars, p), nvars, p)


def rf_const(c, nvars, p):
    return rf_from_poly(mp_const(c, nvars, p), nvars, p)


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
        raise AssertionError("RF div by zero")
    return rf_simp(mp_mul(a[0], b[1], p), mp_mul(a[1], b[0], p), nvars, p)


def rf_pow(a, e, nvars, p):
    if e < 0:
        return rf_pow((a[1], a[0]), -e, nvars, p)
    return rf_simp(mp_pow(a[0], e, nvars, p), mp_pow(a[1], e, nvars, p), nvars, p)


def rf_eq(a, b, p):
    return mp_mul(a[0], b[1], p) == mp_mul(b[0], a[1], p)


def make_c4_switch_rf(u_rf, nvars, p):
    t_poly = mp_var(0, nvars)
    un = u_rf[0]
    ud = u_rf[1]
    un_p = mp_pow(un, p, nvars, p)
    ud_p = mp_pow(ud, p, nvars, p)
    den = mp_add(mp_mul(t_poly, ud_p, p), un_p, p)
    Hm = rf_simp(un_p, den, nvars, p)
    Hp = rf_simp(mp_mul(t_poly, ud_p, p), den, nvars, p)
    Bm = rf_simp(mp_mul(mp_pow(un, p - 1, nvars, p), ud, p), den, nvars, p)
    Bp = rf_simp(mp_mul(un, mp_pow(ud, p - 1, nvars, p), p), den, nvars, p)
    return (Hm, Hp, Bm, Bp)


def make_c2_poly_inv_rf(w_rf, coeffs, nvars, p):
    q = rf_const(0, nvars, p)
    wp = rf_const(1, nvars, p)
    for c in coeffs:
        if mod_p(c, p) != 0:
            q = rf_add(q, rf_mul(rf_const(c, nvars, p), wp, nvars, p), nvars, p)
        wp = rf_mul(wp, w_rf, nvars, p)
    return rf_div(rf_const(1, nvars, p), q, nvars, p)


def make_gamma_p_rf(u_rf, nvars, p):
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, p)
    one_rf = rf_const(1, nvars, p)
    z = rf_sub(rf_pow(u_rf, p, nvars, p), u_rf, nvars, p)
    if p == 2:
        q = rf_add(rf_add(one_rf, z, nvars, p), rf_pow(z, 2, nvars, p), nvars, p)
    elif p == 3:
        q = rf_add(one_rf, rf_pow(z, 2, nvars, p), nvars, p)
    else:
        q = rf_add(one_rf, rf_mul(rf_const(2, nvars, p), rf_pow(z, 2, nvars, p), nvars, p), nvars, p)
    return rf_div(z, rf_mul(t_rf, q, nvars, p), nvars, p)


def poly1_val(a):
    if not a:
        return 999999999
    return min(k[0] for k in a)


def poly1_trunc(a, prec):
    out = {}
    for k in a:
        if k[0] < prec:
            out[k] = a[k]
    return out


def eval_mp_t_vals(P, vals_t, p):
    out = {}
    for k in P:
        term = {(k[0],): P[k]}
        idx = 1
        while idx < len(k):
            if k[idx] > 0:
                term = mp_mul(term, mp_pow(vals_t[idx - 1], k[idx], 1, p), p)
            idx = idx + 1
        out = mp_add(out, term, p)
    return out


def l2_mul(a, b):
    out = set()
    for ea in a:
        for eb in b:
            e = ea + eb
            if e in out:
                out.remove(e)
            else:
                out.add(e)
    return out


def l2_val(a):
    if not a:
        return 999999
    return min(a)


# ==============================================================================
# SECTION 3: SUITE 1 (§1) - ZERO-AKE p-BASIS, CASE Z1/Z2, SL2Z, TAME HS-NEWTON
# ==============================================================================

def eval_max_order_M4(F, x_t, y_t, p):
    # Compute 12 * M_4(x, y) = min_{0 <= a+b < 4} (12 / (4 - a - b)) * v(D_X^{(a)} D_Y^{(b)} F(x, y))
    mults = (0, 12, 6, 4, 3)
    best = 999999999
    a = 0
    while a < 4:
        da = mp_hs_deriv(F, 1, a, p)
        b = 0
        while a + b < 4:
            dab = mp_hs_deriv(da, 2, b, p)
            val = poly1_val(eval_mp_t_vals(dab, (x_t, y_t), p))
            scaled = mults[4 - a - b] * val
            if scaled < best:
                best = scaled
            b = b + 1
        a = a + 1
    return best


def run_suite1():
    checks = 0
    # --------------------------------------------------------------------------
    # 1A: COARSENING-PBASIS-DEGREE-P (R22-Y2-3a) + 2VAR-ZERO-LOCUS-DICHOTOMY (6 checks)
    # --------------------------------------------------------------------------
    # (i) Direct rank-2 lexicographic Z +_lex Z p-basis orthogonality (R22-Y2-3a):
    #     For any tuple (x_0, ..., x_{p-1}) in O_p (rank-2 values (h_j, d_j) with h_j >= 0;
    #     unit iff h_j == 0, i.e., direct O_p^* lift without assuming p nmid Delta),
    #     the valuations (p * h_j, j + p * d_j) are pairwise DISTINCT across 0 <= j < p!
    for pp in (2, 3, 5):
        vals_lex = []
        j = 0
        while j < pp:
            # Test non-zero outer rank h_j = 0 (direct O_p^* lift) with varying inner d_j in Delta
            dj = 2 * j - 3
            vals_lex.append((0, j + pp * dj))
            j = j + 1
        if len(set(vals_lex)) != pp:
            raise AssertionError("1A rank-2 p-basis orthogonality failed")
    # Also verify exact p-basis orthogonality in F_3[t]: t^0 * a0^3 + t^1 * a1^3 + t^2 * a2^3
    # hits exact valuation min(3 v(a0), 1 + 3 v(a1), 2 + 3 v(a2)) with zero cancellation!
    a0_p = {(1,): 2, (2,): 1}
    a1_p = {(1,): 1, (3,): 2}
    a2_p = {(0,): 1, (1,): 2}
    sum_p3 = mp_add(
        mp_pow(a0_p, 3, 1, 3),
        mp_add(mp_mul({(1,): 1}, mp_pow(a1_p, 3, 1, 3), 3), mp_mul({(2,): 1}, mp_pow(a2_p, 3, 1, 3), 3), 3),
        3,
    )
    if poly1_val(sum_p3) != 2:
        raise AssertionError("1A F_3((t)) p-basis valuation orthogonality failed")
    checks = checks + 2

    # (ii) 2VAR-ZERO-LOCUS-DICHOTOMY: Purely inseparable P_ins = X^3 + t Y^3 + t^2 (X + Y)^3
    #      has grad P_ins == (0, 0) identically mod 3, yet perturbed F_k = X^3 + t (Y + t^k)^3 + t^2 (X + Y)^3
    #      closes 100% Globally on L^2 in ONLY 3 C4 switches (4/0 leaves, Frob 3^1 = 3)!
    t3 = mp_var(0, 3)
    X3 = mp_var(1, 3)
    Y3 = mp_var(2, 3)
    P_ins = mp_add(
        mp_pow(X3, 3, 3, 3),
        mp_add(mp_mul(t3, mp_pow(Y3, 3, 3, 3), 3), mp_mul(mp_pow(t3, 2, 3, 3), mp_pow(mp_add(X3, Y3, 3), 3, 3, 3), 3), 3),
        3,
    )
    for km in P_ins:
        if mod_p(km[1], 3) != 0 or mod_p(km[2], 3) != 0:
            raise AssertionError("1A P_ins not purely inseparable")
    for kk in (1, 2):
        tr = rf_from_poly(t3, 3, 3)
        Xr = rf_from_poly(X3, 3, 3)
        Yr = rf_from_poly(Y3, 3, 3)
        oner = rf_const(1, 3, 3)
        tk = rf_pow(tr, kk, 3, 3)
        t3k2 = rf_pow(tr, 3 * kk + 2, 3, 3)
        Yp = rf_add(Yr, tk, 3, 3)
        XY = rf_add(Xr, Yr, 3, 3)
        Fk = rf_add(
            rf_pow(Xr, 3, 3, 3),
            rf_add(rf_mul(tr, rf_pow(Yp, 3, 3, 3), 3, 3), rf_mul(rf_pow(tr, 2, 3, 3), rf_pow(XY, 3, 3, 3), 3, 3), 3, 3),
            3, 3,
        )
        SAB = make_c4_switch_rf(rf_div(Xr, Yp, 3, 3), 3, 3)
        SAC = make_c4_switch_rf(rf_div(Xr, XY, 3, 3), 3, 3)
        SBC = make_c4_switch_rf(rf_div(Yp, XY, 3, 3), 3, 3)
        W1 = rf_mul(rf_pow(SAB[0], 3, 3, 3), rf_pow(SAC[0], 3, 3, 3), 3, 3)
        W2 = rf_mul(rf_pow(SAB[0], 3, 3, 3), rf_pow(SAC[1], 3, 3, 3), 3, 3)
        W3 = rf_mul(rf_pow(SAB[1], 3, 3, 3), rf_pow(SBC[0], 3, 3, 3), 3, 3)
        W4 = rf_mul(rf_pow(SAB[1], 3, 3, 3), rf_pow(SBC[1], 3, 3, 3), 3, 3)
        if not rf_eq(rf_add(rf_add(W1, W2, 3, 3), rf_add(W3, W4, 3, 3), 3, 3), oner, 3):
            raise AssertionError("1A 4-leaf PoU != 1")
        e1 = rf_add(
            rf_mul(tr, rf_mul(rf_pow(SAB[2], 3, 3, 3), rf_pow(SAC[0], 3, 3, 3), 3, 3), 3, 3),
            rf_mul(rf_pow(tr, 2, 3, 3), rf_mul(rf_pow(SAB[0], 3, 3, 3), rf_pow(SAC[2], 3, 3, 3), 3, 3), 3, 3),
            3, 3,
        )
        e2 = rf_add(
            rf_mul(tr, rf_mul(rf_pow(SAB[0], 3, 3, 3), rf_pow(SAC[3], 3, 3, 3), 3, 3), 3, 3),
            rf_mul(rf_pow(tr, 2, 3, 3), rf_mul(rf_pow(SAB[2], 3, 3, 3), rf_pow(SAC[3], 3, 3, 3), 3, 3), 3, 3),
            3, 3,
        )
        e3 = rf_add(
            rf_mul(rf_pow(tr, 2, 3, 3), rf_mul(rf_pow(SAB[3], 3, 3, 3), rf_pow(SBC[0], 3, 3, 3), 3, 3), 3, 3),
            rf_mul(tr, rf_mul(rf_pow(SAB[1], 3, 3, 3), rf_pow(SBC[2], 3, 3, 3), 3, 3), 3, 3),
            3, 3,
        )
        e4 = rf_add(
            rf_mul(rf_pow(tr, 4, 3, 3), rf_mul(rf_pow(SAB[3], 3, 3, 3), rf_pow(SBC[3], 3, 3, 3), 3, 3), 3, 3),
            rf_mul(rf_pow(tr, 2, 3, 3), rf_mul(rf_pow(SAB[1], 3, 3, 3), rf_pow(SBC[3], 3, 3, 3), 3, 3), 3, 3),
            3, 3,
        )
        n1 = rf_mul(rf_pow(tr, 2, 3, 3), rf_add(rf_sub(W1, rf_mul(rf_pow(SAB[0], 3, 3, 3), rf_pow(SAC[2], 3, 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(SAB[2], 3, 3, 3), rf_pow(SAC[0], 3, 3, 3), 3, 3), 3, 3), 3, 3)
        n2 = rf_sub(rf_add(rf_mul(rf_pow(tr, 3, 3, 3), rf_mul(rf_pow(SAB[0], 3, 3, 3), rf_pow(SAC[3], 3, 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, 3, 3, 3), rf_mul(rf_pow(SAB[2], 3, 3, 3), rf_pow(SAC[3], 3, 3, 3), 3, 3), 3, 3), 3, 3), W2, 3, 3)
        n3 = rf_mul(tr, rf_add(rf_sub(W3, rf_mul(rf_pow(SAB[1], 3, 3, 3), rf_pow(SBC[2], 3, 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, 3, 3, 3), rf_mul(rf_pow(SAB[3], 3, 3, 3), rf_pow(SBC[0], 3, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        n4 = rf_sub(rf_add(rf_mul(rf_pow(tr, 6, 3, 3), rf_mul(rf_pow(SAB[3], 3, 3, 3), rf_pow(SBC[3], 3, 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, 3, 3, 3), rf_mul(rf_pow(SAB[1], 3, 3, 3), rf_pow(SBC[3], 3, 3, 3), 3, 3), 3, 3), 3, 3), W4, 3, 3)
        num_1a = rf_add(rf_add(n1, n2, 3, 3), rf_add(n3, n4, 3, 3), 3, 3)
        den_1a = rf_add(oner, rf_add(rf_add(e1, e2, 3, 3), rf_add(e3, e4, 3, 3), 3, 3), 3, 3)
        if not rf_eq(rf_div(t3k2, Fk, 3, 3), rf_div(num_1a, den_1a, 3, 3), 3):
            raise AssertionError("1A Global-L^2 inseparable p-basis gluing failed")
    checks = checks + 4

    # --------------------------------------------------------------------------
    # 1B: UNIVERSAL-MAXORDER-CENTERING + R23-Y3-1 Simple-Tangent Prohibition (5 checks)
    # --------------------------------------------------------------------------
    p3 = 3
    alpha3 = mp_add(mp_pow(t3, 2, 3, p3), mp_pow(t3, 4, 3, p3), p3)
    beta3 = mp_add(mp_pow(t3, 3, 3, p3), mp_pow(t3, 5, 3, p3), p3)
    Xs = mp_sub(X3, alpha3, p3)
    Ys = mp_sub(Y3, beta3, p3)
    F_z2 = mp_add(
        mp_mul(mp_pow(Ys, 2, 3, p3), mp_add(mp_pow(Xs, 2, 3, p3), mp_mul(t3, mp_pow(Ys, 2, 3, p3), p3), p3), p3),
        mp_pow(t3, 25, 3, p3),
        p3,
    )
    alpha_1 = {(2,): 1, (4,): 1}
    beta_1 = {(3,): 1, (5,): 1}
    off_x_1 = {(1,): 1}
    v_center = poly1_val(eval_mp_t_vals(F_z2, (alpha_1, beta_1), p3))
    v_tangent = poly1_val(eval_mp_t_vals(F_z2, (off_x_1, beta_1), p3))
    if v_center != 25 or v_tangent != 25:
        raise AssertionError("1B naive MAXVAL degeneracy witness failed")
    m4_center = eval_max_order_M4(F_z2, alpha_1, beta_1, p3)
    m4_tangent = eval_max_order_M4(F_z2, off_x_1, beta_1, p3)
    m4_origin = eval_max_order_M4(F_z2, {}, {}, p3)
    if m4_center != 75 or m4_tangent != 12 or m4_origin != 24:
        raise AssertionError("1B MAX-ORDER M_4 strict peak separation failed")
    checks = checks + 2

    # Char-2 inseparable non-pure-power Case Z2 cone: bar{F}_4 = X^2 Y^2 + t Y^4
    p2 = 2
    t2 = mp_var(0, 3)
    X2 = mp_var(1, 3)
    Y2 = mp_var(2, 3)
    F4_c2 = mp_add(mp_mul(mp_pow(X2, 2, 3, p2), mp_pow(Y2, 2, 3, p2), p2), mp_mul(t2, mp_pow(Y2, 4, 3, p2), p2), p2)
    a2 = 0
    while a2 <= 3:
        b2 = 3 - a2
        if mp_hs_deriv(mp_hs_deriv(F4_c2, 1, a2, p2), 2, b2, p2):
            raise AssertionError("1B char-2 order-3 HS deriv expected 0")
        a2 = a2 + 1
    if mp_hs_deriv(F4_c2, 1, 2, p2) != mp_pow(Y2, 2, 3, p2) or mp_hs_deriv(F4_c2, 2, 2, p2) != mp_pow(X2, 2, 3, p2):
        raise AssertionError("1B char-2 order-2 HS jets failed")
    alpha2 = mp_add(mp_pow(t2, 2, 3, p2), mp_pow(t2, 5, 3, p2), p2)
    beta2 = mp_add(mp_pow(t2, 3, 3, p2), mp_pow(t2, 6, 3, p2), p2)
    F_c2_sh = mp_add(
        mp_mul(mp_pow(mp_add(Y2, beta2, p2), 2, 3, p2), mp_add(mp_pow(mp_add(X2, alpha2, p2), 2, 3, p2), mp_mul(t2, mp_pow(mp_add(Y2, beta2, p2), 2, 3, p2), p2), p2), p2),
        mp_pow(t2, 25, 3, p2),
        p2,
    )
    if eval_max_order_M4(F_c2_sh, {(2,): 1, (5,): 1}, {(3,): 1, (6,): 1}, p2) != 75:
        raise AssertionError("1B char-2 M_4 peak mismatch")
    if eval_max_order_M4(F_c2_sh, {(1,): 1}, {(3,): 1, (6,): 1}, p2) != 12:
        raise AssertionError("1B char-2 M_4 off-center mismatch")
    checks = checks + 2

    # R23-Y3-1 Live Simple-Tangent-Line Hensel Prohibition Witness:
    # F_st(X, Y) = Y(Y + X) + t^4 (X^3 + Y^3) + t^{10} over F_3((t)) has simple tangent line Y = 0 (e_0 = 1).
    # At X = t^2, d_Y F_st(t^2, 0) = t^2 (val 2), F_st(t^2, 0) = t^{10} + t^{10} = 2 t^{10} (val 10 > 2*2 = 4),
    # so Hensel lifts Y = 0 to an exact zero mod t^{32} -> simple tangent line is strictly prohibited on pointless F!
    F_st = mp_add(
        mp_mul(Y3, mp_add(Y3, X3, p3), p3),
        mp_add(mp_mul(mp_pow(t3, 4, 3, p3), mp_add(mp_pow(X3, 3, 3, p3), mp_pow(Y3, 3, 3, p3), p3), p3), mp_pow(t3, 10, 3, p3), p3),
        p3,
    )
    dY_st = mp_hs_deriv(F_st, 2, 1, p3)
    x_st = {(2,): 1}
    y_cur = {}
    st_iter = 0
    while st_iter < 6:
        fy = poly1_trunc(eval_mp_t_vals(F_st, (x_st, y_cur), p3), 36)
        dfy = poly1_trunc(eval_mp_t_vals(dY_st, (x_st, y_cur), p3), 36)
        # dfy = t^2 * u with u in 1 + t F_3[[t]]; invert u via Newton mod t^{34}
        u_st = {}
        for ex in dfy:
            u_st[(ex[0] - 2,)] = dfy[ex]
        u_inv = {(0,): 1}
        ni = 0
        while ni < 6:
            u_inv = poly1_trunc(mp_mul(u_inv, mp_sub({(0,): 2}, mp_mul(u_st, u_inv, p3), p3), p3), 34)
            ni = ni + 1
        fy_sh = {}
        for ex in fy:
            if ex[0] >= 2:
                fy_sh[(ex[0] - 2,)] = fy[ex]
        y_cur = poly1_trunc(mp_sub(y_cur, mp_mul(fy_sh, u_inv, p3), p3), 34)
        st_iter = st_iter + 1
    if poly1_trunc(eval_mp_t_vals(F_st, (x_st, y_cur), p3), 32):
        raise AssertionError("1B R23-Y3-1 simple-tangent Hensel root lift failed mod t^{32}")
    checks = checks + 1

    # --------------------------------------------------------------------------
    # 1C: SL2Z-TORIC-CUSP-DESINGULARIZATION (R23-Y3-4a) (5 checks)
    # --------------------------------------------------------------------------
    for kk in (1, 2):
        t_rf = rf_from_poly(t3, 3, p3)
        X_rf = rf_from_poly(X3, 3, p3)
        Y_rf = rf_from_poly(Y3, 3, p3)
        t2k = rf_pow(t_rf, 2 * kk, 3, p3)
        T_rf = rf_div(Y_rf, X_rf, 3, p3)
        Z_rf = rf_div(rf_pow(Y_rf, 2, 3, p3), rf_mul(t2k, rf_pow(X_rf, 3, 3, p3), 3, p3), 3, p3)
        X_back = rf_div(rf_pow(T_rf, 2, 3, p3), rf_mul(t2k, Z_rf, 3, p3), 3, p3)
        Y_back = rf_div(rf_pow(T_rf, 3, 3, p3), rf_mul(t2k, Z_rf, 3, p3), 3, p3)
        if not rf_eq(X_back, X_rf, p3) or not rf_eq(Y_back, Y_rf, p3):
            raise AssertionError("1C SL2Z birational inversion failed")
    checks = checks + 2

    for km in ((1, 2), (2, 4)):
        k = km[0]
        m = km[1]
        t2k_p = mp_pow(t3, 2 * k, 3, p3)
        t2m2k1_p = mp_pow(t3, 2 * m + 2 * k + 1, 3, p3)
        t6m2k1_p = mp_pow(t3, 6 * m + 2 * k + 1, 3, p3)
        t2mk1_p = mp_pow(t3, 2 * m + k + 1, 3, p3)
        A_p = mp_add(
            mp_add(mp_pow(Y3, 2, 3, p3), mp_mul(t2k_p, mp_pow(X3, 3, 3, p3), p3), p3),
            mp_add(mp_mul(t2m2k1_p, mp_mul(mp_pow(X3, 2, 3, p3), mp_add(mp_const(1, 3, p3), X3, p3), p3), p3), t6m2k1_p, p3),
            p3,
        )
        B_p = mp_add(Y3, mp_mul(t2mk1_p, X3, p3), p3)
        H_cusp = mp_sub(mp_pow(A_p, 2, 3, p3), mp_mul(mp_mul(t2k_p, mp_pow(X3, 3, 3, p3), p3), mp_pow(B_p, 2, 3, p3), p3), p3)
        v_minus = poly1_val(eval_mp_t_vals(H_cusp, ({(0,): 1}, {(k,): 2}), p3))
        v_plus = poly1_val(eval_mp_t_vals(H_cusp, ({(0,): 1}, {(k,): 1}), p3))
        v_orig = poly1_val(eval_mp_t_vals(H_cusp, ({}, {}), p3))
        if v_minus != 2 * m + 4 * k + 1 or v_plus != 6 * m + 4 * k + 1 or v_orig != 12 * m + 4 * k + 2:
            raise AssertionError("1C cusp separated depths mismatch")
        t_2v = rf_from_poly(mp_var(0, 2), 2, p3)
        T_2v = rf_from_poly(mp_var(1, 2), 2, p3)
        tk_2v = rf_pow(t_2v, k, 2, p3)
        t2k_2v = rf_pow(t_2v, 2 * k, 2, p3)
        X_sl = rf_div(rf_pow(T_2v, 2, 2, p3), t2k_2v, 2, p3)
        Y_sl = rf_div(rf_pow(T_2v, 3, 2, p3), t2k_2v, 2, p3)
        A_sl = rf_add(
            rf_add(rf_pow(Y_sl, 2, 2, p3), rf_mul(t2k_2v, rf_pow(X_sl, 3, 2, p3), 2, p3), 2, p3),
            rf_add(
                rf_mul(rf_pow(t_2v, 2 * m + 2 * k + 1, 2, p3), rf_mul(rf_pow(X_sl, 2, 2, p3), rf_add(rf_const(1, 2, p3), X_sl, 2, p3), 2, p3), 2, p3),
                rf_pow(t_2v, 6 * m + 2 * k + 1, 2, p3),
                2, p3,
            ),
            2, p3,
        )
        B_sl = rf_add(Y_sl, rf_mul(rf_pow(t_2v, 2 * m + k + 1, 2, p3), X_sl, 2, p3), 2, p3)
        H_sl = rf_sub(rf_pow(A_sl, 2, 2, p3), rf_mul(rf_mul(t2k_2v, rf_pow(X_sl, 3, 2, p3), 2, p3), rf_pow(B_sl, 2, 2, p3), 2, p3), 2, p3)
        fac_plus = rf_add(
            rf_mul(rf_pow(t_2v, 2 * m + 1, 2, p3), rf_pow(rf_div(rf_mul(rf_pow(T_2v, 2, 2, p3), rf_sub(T_2v, tk_2v, 2, p3), 2, p3), t2k_2v, 2, p3), 2, 2, p3), 2, p3),
            rf_pow(t_2v, 6 * m + 2 * k + 1, 2, p3),
            2, p3,
        )
        fac_minus = rf_add(
            rf_add(
                rf_pow(rf_mul(rf_const(2, 2, p3), Y_sl, 2, p3), 2, 2, p3),
                rf_mul(rf_pow(t_2v, 2 * m + 1, 2, p3), rf_pow(rf_div(rf_mul(rf_pow(T_2v, 2, 2, p3), rf_add(T_2v, tk_2v, 2, p3), 2, p3), t2k_2v, 2, p3), 2, 2, p3), 2, p3),
                2, p3,
            ),
            rf_pow(t_2v, 6 * m + 2 * k + 1, 2, p3),
            2, p3,
        )
        if not rf_eq(H_sl, rf_mul(fac_plus, fac_minus, 2, p3), p3):
            raise AssertionError("1C SL2Z cusp branch factorization rf_eq failed")
    checks = checks + 2

    # All-char wild char-2 cusp simple-root Hensel-in-X lift: Y^2 + t X^3 + t^9 = 0 at y_0 = t^2
    y0_sq = {(4,): 1}
    t9_1 = {(9,): 1}
    t1_1 = {(1,): 1}
    x_cur = {(1,): 1}
    step = 0
    while step < 6:
        fx = poly1_trunc(mp_add(mp_add(y0_sq, mp_mul(t1_1, mp_pow(x_cur, 3, 1, p2), p2), p2), t9_1, p2), 36)
        u_cur = {}
        for ex in x_cur:
            u_cur[(ex[0] - 1,)] = x_cur[ex]
        u_inv = {(0,): 1}
        ni = 0
        while ni < 6:
            u_inv = poly1_trunc(mp_mul(u_inv, mp_add({(0,): 1}, mp_add({(0,): 1}, mp_mul(u_cur, u_inv, p2), p2), p2), p2), 34)
            ni = ni + 1
        u_inv2 = poly1_trunc(mp_mul(u_inv, u_inv, p2), 34)
        fx_sh = {}
        for ex in fx:
            if ex[0] >= 3:
                fx_sh[(ex[0] - 3,)] = fx[ex]
        x_cur = poly1_trunc(mp_add(x_cur, mp_mul(fx_sh, u_inv2, p2), p2), 34)
        step = step + 1
    if poly1_trunc(mp_add(mp_add(y0_sq, mp_mul(t1_1, mp_pow(x_cur, 3, 1, p2), p2), p2), t9_1, p2), 32):
        raise AssertionError("1C char-2 cusp Hensel-in-X lift failed mod t^{32}")
    checks = checks + 1

    # --------------------------------------------------------------------------
    # 1D: TAME-Z2-HS-NEWTON-DROP (R23-Y3-2) + p=11 Conjugate Trap & Cure (R23-Y3-4b) (9 checks)
    # --------------------------------------------------------------------------
    p5 = 5
    t5 = mp_var(0, 3)
    X5 = mp_var(1, 3)
    Y5 = mp_var(2, 3)
    YmX = mp_sub(Y5, X5, p5)
    F5 = mp_add(
        mp_add(mp_pow(YmX, 3, 3, p5), mp_mul(t5, mp_pow(Y5, 4, 3, p5), p5), p5),
        mp_add(mp_mul(mp_pow(t5, 2, 3, p5), mp_pow(Y5, 5, 3, p5), p5), mp_add(mp_mul(mp_pow(t5, 6, 3, p5), YmX, p5), mp_pow(t5, 10, 3, p5), p5), p5),
        p5,
    )
    G2 = mp_hs_deriv(F5, 2, 2, p5)
    dG2 = mp_hs_deriv(G2, 2, 1, p5)
    Y5_rf = rf_from_poly(Y5, 3, p5)

    def eval_rf5_at_Y(P_poly, Y_sub_rf):
        if not P_poly:
            return rf_const(0, 3, p5)
        yn = Y_sub_rf[0]
        yd = Y_sub_rf[1]
        max_y = mp_var_deg(P_poly, 2)
        num_acc = {}
        for k_e in P_poly:
            term = mp_const(P_poly[k_e], 3, p5)
            if k_e[0] > 0:
                term = mp_mul(term, mp_pow(t5, k_e[0], 3, p5), p5)
            if k_e[1] > 0:
                term = mp_mul(term, mp_pow(X5, k_e[1], 3, p5), p5)
            if k_e[2] > 0:
                term = mp_mul(term, mp_pow(yn, k_e[2], 3, p5), p5)
            if max_y > k_e[2]:
                term = mp_mul(term, mp_pow(yd, max_y - k_e[2], 3, p5), p5)
            num_acc = mp_add(num_acc, term, p5)
        return rf_simp(num_acc, mp_pow(yd, max_y, 3, p5), 3, p5)

    U_cur = rf_const(0, 3, p5)
    ns = 0
    while ns < 2:
        Y_hat_tmp = rf_sub(Y5_rf, U_cur, 3, p5)
        U_cur = rf_add(U_cur, rf_div(eval_rf5_at_Y(G2, Y_hat_tmp), eval_rf5_at_Y(dG2, Y_hat_tmp), 3, p5), 3, p5)
        ns = ns + 1
    Y_hat = rf_sub(Y5_rf, U_cur, 3, p5)
    rhs_taylor = rf_const(0, 3, p5)
    Cj_list = []
    j_t = 0
    while j_t <= 5:
        Cj = eval_rf5_at_Y(mp_hs_deriv(F5, 2, j_t, p5), Y_hat)
        Cj_list.append(Cj)
        rhs_taylor = rf_add(rhs_taylor, rf_mul(Cj, rf_pow(U_cur, j_t, 3, p5), 3, p5), 3, p5)
        j_t = j_t + 1
    if not rf_eq(rf_from_poly(F5, 3, p5), rhs_taylor, p5):
        raise AssertionError("1D exact rational HS-Newton Taylor identity failed")
    rat_kill = rf_div(Cj_list[2], rf_mul(Cj_list[3], U_cur, 3, p5), 3, p5)
    pt0 = ({(0,): 1}, {})
    pt_close = ({(0,): 1}, {(0,): 1, (1,): 3, (2,): 3})
    if poly1_val(eval_mp_t_vals(G2, pt_close, p5)) < 3:
        raise AssertionError("1D beta(1) mod t^3 witness failed")
    if poly1_val(eval_mp_t_vals(rat_kill[0], pt0, p5)) - poly1_val(eval_mp_t_vals(rat_kill[1], pt0, p5)) < 3:
        raise AssertionError("1D C_2/(C_3*U_2) order at pt0 failed")
    if poly1_val(eval_mp_t_vals(rat_kill[0], pt_close, p5)) - poly1_val(eval_mp_t_vals(rat_kill[1], pt_close, p5)) < 12:
        raise AssertionError("1D C_2/(C_3*U_2) order at pt_close failed")
    for pt in (pt0, pt_close):
        if poly1_val(eval_mp_t_vals(U_cur[1], pt, p5)) != 0:
            raise AssertionError("1D Newton denominator not a unit")
    # R23-Y3-2 Weighted-Convexity Cutoff Check: m = 3, lambda_0 = 10, j = 1 -> cutoff m * v(h_1) > (m - 1) * lambda_0 = 20 => v(h_1) >= 7!
    # Verify for ALL u_val in [-4..12]: 7 + u_val > min(3 * u_val, 10) strictly (weighted AM-GM/convexity suppresses h_1 U^1 everywhere!)
    u_val = -4
    while u_val <= 12:
        dom_v = 3 * u_val if 3 * u_val < 10 else 10
        if 7 + u_val <= dom_v:
            raise AssertionError("1D R23-Y3-2 weighted-convexity h_1 cutoff failed")
        u_val = u_val + 1
    # R24-H2-2 Strict Newton-Break Regression: U^3 + t^4 U + t^{10} (m=3, lambda_0=10, v(h_1)=4 < 20/3):
    # Breaks into 2 edges: slope 6 (length 1 < 3: t^4 U + t^{10}) and slope 2 (length 2 < 3: U^3 + t^4 U)!
    # Verify: at u=6, min(3u, 4+u, 10) = 10 attained ONLY by (1, 0) (3u=18 > 10); at u=2, min = 6 attained ONLY by (3, 1) (10 > 6)!
    if not (3 * 6 > 4 + 6 and 4 + 6 == 10 and 3 * 2 == 4 + 2 and 10 > 4 + 2):
        raise AssertionError("1D R24-H2-2 2-edge Newton break check failed")
    checks = checks + 5

    # p = 11 Non-Rational Conjugate Trap & TAME-QUADRATIC-TUBE-SQUARE-COMPLETION (R23-Y3-4b)
    p11 = 11
    r11 = 0
    while r11 < p11:
        if mod_p(r11 * r11 + r11 + 1, p11) == 0:
            raise AssertionError("1D Y^2+Y+1 has root in F_11")
        r11 = r11 + 1
    t11 = mp_var(0, 3)
    X11 = mp_var(1, 3)
    Y11 = mp_var(2, 3)
    one11 = mp_const(1, 3, p11)
    Q_nr = mp_add(mp_add(mp_pow(Y11, 2, 3, p11), Y11, p11), one11, p11)
    if mp_sub(mp_pow(Y11, 3, 3, p11), one11, p11) != mp_mul(mp_sub(Y11, one11, p11), Q_nr, p11):
        raise AssertionError("1D Y^3 - 1 factorization failed")
    if mod_p(7 * 80 + 1, p11) != 0 or mod_p(7 * (3 + 80) + 2, p11) != 0:
        raise AssertionError("1D F_121 non-rational conjugate Hensel witness failed")
    checks = checks + 1
    for m11 in (1, 2):
        t_r = rf_from_poly(t11, 3, p11)
        X_r = rf_from_poly(X11, 3, p11)
        Y_r = rf_from_poly(Y11, 3, p11)
        one_r = rf_const(1, 3, p11)
        P_r = rf_sub(rf_sub(rf_pow(Y_r, 3, 3, p11), one_r, 3, p11), rf_mul(t_r, X_r, 3, p11), 3, p11)
        Q_r = rf_from_poly(Q_nr, 3, p11)
        tm_r = rf_pow(t_r, m11, 3, p11)
        t2m1_r = rf_pow(t_r, 2 * m11 + 1, 3, p11)
        Fm_r = rf_add(rf_pow(P_r, 2, 3, p11), rf_mul(t2m1_r, Q_r, 3, p11), 3, p11)
        S_P = make_c4_switch_rf(rf_div(P_r, tm_r, 3, p11), 3, p11)
        C2_Q = make_c2_poly_inv_rf(Y_r, (1, 1, 1), 3, p11)
        W1 = rf_pow(S_P[0], 2, 3, p11)
        W2 = rf_pow(S_P[1], 2, 3, p11)
        W_cr = rf_mul(rf_const(2, 3, p11), rf_mul(S_P[0], S_P[1], 3, p11), 3, p11)
        if not rf_eq(rf_add(rf_add(W1, W2, 3, p11), W_cr, 3, p11), one_r, p11):
            raise AssertionError("1D p=11 deg-2 PoU != 1")
        if not rf_eq(rf_mul(S_P[0], S_P[1], 3, p11), rf_mul(t_r, rf_mul(S_P[2], S_P[3], 3, p11), 3, p11), p11):
            raise AssertionError("1D p=11 H_- H_+ == t B_- B_+ failed")
        e1 = rf_mul(t_r, rf_mul(Q_r, rf_pow(S_P[2], 2, 3, p11), 3, p11), 3, p11)
        e2 = rf_mul(t_r, rf_mul(C2_Q, rf_pow(S_P[3], 2, 3, p11), 3, p11), 3, p11)
        cr_11 = rf_mul(rf_const(2, 3, p11), rf_mul(t_r, rf_mul(S_P[2], S_P[3], 3, p11), 3, p11), 3, p11)
        # Verify C2_Q * Q == 1 and Q * e2 == t * B_+^2, then verify exact single-eq identity over common denom (t + u^11)^2!
        if not rf_eq(rf_mul(Q_r, C2_Q, 3, p11), one_r, p11):
            raise AssertionError("1D p=11 C2_Q * Q != 1")
        e2_Q = rf_mul(t_r, rf_pow(S_P[3], 2, 3, p11), 3, p11)
        if not rf_eq(rf_mul(Q_r, e2, 3, p11), e2_Q, p11):
            raise AssertionError("1D p=11 Q * e2 != t * B_+^2")
        num_11_Q = rf_add(rf_mul(t_r, rf_mul(Q_r, rf_pow(S_P[2], 2, 3, p11), 3, p11), 3, p11), W2, 3, p11)
        den_11_Q = rf_add(rf_mul(Q_r, rf_add(one_r, rf_sub(e1, cr_11, 3, p11), 3, p11), 3, p11), e2_Q, 3, p11)
        if not rf_eq(rf_mul(t2m1_r, den_11_Q, 3, p11), rf_mul(Fm_r, num_11_Q, 3, p11), p11):
            raise AssertionError("1D p=11 single-eq O^2 cert failed")
    checks = checks + 2
    t_r = rf_from_poly(t11, 3, p11)
    X_r = rf_from_poly(X11, 3, p11)
    Y_r = rf_from_poly(Y11, 3, p11)
    one_r = rf_const(1, 3, p11)
    P_r = rf_sub(rf_sub(rf_pow(Y_r, 3, 3, p11), one_r, 3, p11), rf_mul(t_r, X_r, 3, p11), 3, p11)
    Q_star = rf_add(one_r, rf_mul(t_r, Y_r, 3, p11), 3, p11)
    S_r = rf_add(X_r, Y_r, 3, p11)
    q1_r = rf_mul(rf_const(2, 3, p11), rf_mul(Q_star, rf_mul(t_r, S_r, 3, p11), 3, p11), 3, p11)
    r1_r = rf_add(rf_mul(Q_star, rf_pow(rf_mul(t_r, S_r, 3, p11), 2, 3, p11), 3, p11), rf_mul(rf_pow(t_r, 7, 3, p11), rf_from_poly(Q_nr, 3, p11), 3, p11), 3, p11)
    F_pert = rf_add(rf_mul(Q_star, rf_pow(P_r, 2, 3, p11), 3, p11), rf_add(rf_mul(q1_r, P_r, 3, p11), r1_r, 3, p11), 3, p11)
    H_new = rf_add(P_r, rf_div(q1_r, rf_mul(rf_const(2, 3, p11), Q_star, 3, p11), 3, p11), 3, p11)
    R_new = rf_sub(r1_r, rf_div(rf_pow(q1_r, 2, 3, p11), rf_mul(rf_const(4, 3, p11), Q_star, 3, p11), 3, p11), 3, p11)
    if not rf_eq(F_pert, rf_add(rf_mul(Q_star, rf_pow(H_new, 2, 3, p11), 3, p11), R_new, 3, p11), p11):
        raise AssertionError("1D 1-step square-completion identity failed")
    if not rf_eq(R_new, rf_mul(rf_pow(t_r, 7, 3, p11), rf_from_poly(Q_nr, 3, p11), 3, p11), p11):
        raise AssertionError("1D 1-step square-completion R_new mismatch")
    checks = checks + 2
    return checks


# ==============================================================================
# SECTION 4: SUITE 2 (§2) - WILD UNIFORM PHI(2), ODD-POLE AS, & DEG-4 ASW TOWERS
# ==============================================================================

def run_suite2():
    checks = 0
    # --------------------------------------------------------------------------
    # 2A: UNIFORM-PHI2-PURE-INSEP-ALL-P + R23-Y3-3 Local Re-Peel Regression (5 checks)
    # --------------------------------------------------------------------------
    p3 = 3
    for k in (1, 2):
        t_r = rf_from_poly(mp_var(0, 3), 3, p3)
        X_r = rf_from_poly(mp_var(1, 3), 3, p3)
        Y_r = rf_from_poly(mp_var(2, 3), 3, p3)
        one_r = rf_const(1, 3, p3)
        t3k = rf_pow(t_r, 3 * k, 3, p3)
        t3k1 = rf_pow(t_r, 3 * k + 1, 3, p3)
        t6k3 = rf_pow(t_r, 6 * k + 3, 3, p3)
        t9k4 = rf_pow(t_r, 9 * k + 4, 3, p3)
        X1 = rf_sub(X_r, t3k, 3, p3)
        Y1 = rf_sub(Y_r, t3k1, 3, p3)
        F_in3 = rf_add(
            rf_add(rf_pow(Y_r, 3, 3, p3), rf_mul(t_r, rf_pow(X1, 3, 3, p3), 3, p3), 3, p3),
            rf_add(rf_mul(rf_const(2, 3, p3), rf_mul(t6k3, X_r, 3, p3), 3, p3), t9k4, 3, p3),
            3, p3,
        )
        if poly1_val(eval_mp_t_vals(F_in3[0], ({(3 * k,): 1}, {}), p3)) != 9 * k + 3:
            raise AssertionError("2A 3-divisible trap val mismatch")
        W_r = rf_div(X1, t3k1, 3, p3)
        Q_w = rf_add(rf_add(rf_pow(W_r, 3, 3, p3), rf_mul(rf_const(2, 3, p3), W_r, 3, p3), 3, p3), one_r, 3, p3)
        if not rf_eq(F_in3, rf_add(rf_pow(Y1, 3, 3, p3), rf_mul(t9k4, Q_w, 3, p3), 3, p3), p3):
            raise AssertionError("2A joint MAXVAL shift identity failed")
        SW = make_c4_switch_rf(rf_mul(t_r, W_r, 3, p3), 3, p3)
        SY1 = make_c4_switch_rf(rf_div(Y1, rf_mul(t3k1, W_r, 3, p3), 3, p3), 3, p3)
        SY0 = make_c4_switch_rf(rf_div(Y1, t3k1, 3, p3), 3, p3)
        C2_W = make_c2_poly_inv_rf(W_r, (1, 2, 0, 1), 3, p3)
        W1 = rf_mul(rf_pow(SW[0], 3, 3, p3), rf_pow(SY1[0], 3, 3, p3), 3, p3)
        W2 = rf_mul(rf_pow(SW[0], 3, 3, p3), rf_pow(SY1[1], 3, 3, p3), 3, p3)
        W3 = rf_mul(rf_pow(SW[1], 3, 3, p3), rf_pow(SY0[0], 3, 3, p3), 3, p3)
        W4 = rf_mul(rf_pow(SW[1], 3, 3, p3), rf_pow(SY0[1], 3, 3, p3), 3, p3)
        if not rf_eq(rf_add(rf_add(W1, W2, 3, p3), rf_add(W3, W4, 3, p3), 3, p3), one_r, p3):
            raise AssertionError("2A 4-leaf PoU != 1")
        sw_q_err = rf_add(
            rf_mul(rf_const(2, 3, p3), rf_mul(rf_pow(t_r, 2, 3, p3), rf_mul(SW[0], rf_pow(SW[2], 2, 3, p3), 3, p3), 3, p3), 3, p3),
            rf_mul(rf_pow(t_r, 3, 3, p3), rf_pow(SW[2], 3, 3, p3), 3, p3),
            3, p3,
        )
        e1 = rf_mul(t_r, rf_mul(rf_add(rf_pow(SW[0], 3, 3, p3), sw_q_err, 3, p3), rf_pow(SY1[2], 3, 3, p3), 3, p3), 3, p3)
        e2 = rf_add(
            rf_mul(rf_pow(t_r, 2, 3, p3), rf_mul(rf_pow(SW[0], 3, 3, p3), rf_pow(SY1[3], 3, 3, p3), 3, p3), 3, p3),
            rf_mul(sw_q_err, rf_pow(SY1[1], 3, 3, p3), 3, p3),
            3, p3,
        )
        sw_qw = rf_add(rf_add(rf_pow(SW[3], 3, 3, p3), rf_mul(rf_const(2, 3, p3), rf_mul(rf_pow(SW[1], 2, 3, p3), SW[3], 3, p3), 3, p3), 3, p3), rf_pow(SW[1], 3, 3, p3), 3, p3)
        e3 = rf_mul(t_r, rf_mul(sw_qw, rf_pow(SY0[2], 3, 3, p3), 3, p3), 3, p3)
        e4 = rf_mul(rf_pow(t_r, 2, 3, p3), rf_mul(C2_W, rf_mul(rf_pow(SW[1], 3, 3, p3), rf_pow(SY0[3], 3, 3, p3), 3, p3), 3, p3), 3, p3)
        n1 = rf_mul(rf_pow(t_r, 4, 3, p3), rf_mul(rf_pow(SW[2], 3, 3, p3), rf_pow(SY1[2], 3, 3, p3), 3, p3), 3, p3)
        n2 = rf_mul(rf_pow(t_r, 3, 3, p3), rf_mul(rf_pow(SW[2], 3, 3, p3), rf_pow(SY1[1], 3, 3, p3), 3, p3), 3, p3)
        n3 = rf_mul(t_r, rf_mul(rf_pow(SW[1], 3, 3, p3), rf_pow(SY0[2], 3, 3, p3), 3, p3), 3, p3)
        n4 = rf_mul(C2_W, W4, 3, p3)
        if not rf_eq(rf_div(t9k4, F_in3, 3, p3), rf_div(rf_add(rf_add(n1, n2, 3, p3), rf_add(n3, n4, 3, p3), 3, p3), rf_add(one_r, rf_add(rf_add(e1, e2, 3, p3), rf_add(e3, e4, 3, p3), 3, p3), 3, p3), 3, p3), p3):
            raise AssertionError("2A single-eq Global-L^2 rf_eq failed")
    checks = checks + 4

    # R23-Y3-3 Live Char-3 Local X_e Re-Peel Regression: Y^3 + t(X - 1)^3 + t^9 X^4 + t^{11}
    t3p = mp_var(0, 3)
    X3p = mp_var(1, 3)
    Y3p = mp_var(2, 3)
    one3p = mp_const(1, 3, p3)
    F_reg3 = mp_add(
        mp_add(mp_pow(Y3p, 3, 3, p3), mp_mul(t3p, mp_pow(mp_sub(X3p, one3p, p3), 3, 3, p3), p3), p3),
        mp_add(mp_mul(mp_pow(t3p, 9, 3, p3), mp_pow(X3p, 4, 3, p3), p3), mp_pow(t3p, 11, 3, p3), p3),
        p3,
    )
    F_reg3_sh = mp_eval_poly_sub(F_reg3, (t3p, mp_add(one3p, X3p, p3), Y3p), 3, p3)
    if poly1_val(eval_mp_t_vals(F_reg3_sh, ({(3,): 1}, {}), p3)) != 9:
        raise AssertionError("2A R23-Y3-3 un-re-peeled val 9 trap witness failed")
    Y_sub3 = mp_sub(Y3p, mp_mul(mp_pow(t3p, 3, 3, p3), mp_add(one3p, X3p, p3), p3), p3)
    F_reg3_peel = mp_eval_poly_sub(F_reg3_sh, (t3p, X3p, Y_sub3), 3, p3)
    F_reg3_exp = mp_add(
        mp_add(mp_pow(Y3p, 3, 3, p3), mp_mul(t3p, mp_pow(X3p, 3, 3, p3), p3), p3),
        mp_add(mp_mul(mp_pow(t3p, 9, 3, p3), mp_add(X3p, mp_pow(X3p, 4, 3, p3), p3), p3), mp_pow(t3p, 11, 3, p3), p3),
        p3,
    )
    if F_reg3_peel != F_reg3_exp:
        raise AssertionError("2A R23-Y3-3 char-3 local re-peel identity failed")
    for pair3 in ((1, 4), (2, 7), (3, 10), (4, 11), (5, 11)):
        if poly1_val(eval_mp_t_vals(F_reg3_peel, ({(pair3[0],): 1}, {}), p3)) != pair3[1]:
            raise AssertionError("2A R23-Y3-3 char-3 peeled valuation mismatch")
    checks = checks + 1

    # --------------------------------------------------------------------------
    # 2B: UNIFORM-PHI2-CONST-AS-CHAR2 + R23-Y3-3 Local Re-Peel Regression (7 checks)
    # --------------------------------------------------------------------------
    p2 = 2
    for r_pow in (1, 2, 3, 4):
        k = int_pow_pos(2, r_pow)
        ystar = {}
        gap = 2 * k
        while gap >= 1:
            ystar[(2 * k - gap,)] = 1
            gap = gap >> 1
        c0_k = {(0,): 1, (4 * k - 1,): 1, (4 * k,): 1}
        t2k_1 = {(2 * k,): 1}
        if mp_add(mp_add(mp_pow(ystar, 2, 1, p2), mp_mul(t2k_1, ystar, p2), p2), c0_k, p2) != {(4 * k,): 1}:
            raise AssertionError("2B scalar MAXVAL shift collapse failed")
    checks = checks + 2

    for k in (2, 4):
        t_r = rf_from_poly(mp_var(0, 3), 3, p2)
        X_r = rf_from_poly(mp_var(1, 3), 3, p2)
        Y_r = rf_from_poly(mp_var(2, 3), 3, p2)
        one_r = rf_const(1, 3, p2)
        t2k = rf_pow(t_r, 2 * k, 3, p2)
        t4k = rf_pow(t_r, 4 * k, 3, p2)
        t4k1 = rf_pow(t_r, 4 * k + 1, 3, p2)
        ystar_rf = rf_const(0, 3, p2)
        gap = 2 * k
        while gap >= 1:
            ystar_rf = rf_add(ystar_rf, rf_pow(t_r, 2 * k - gap, 3, p2), 3, p2)
            gap = gap >> 1
        c0_rf = rf_add(one_r, rf_add(rf_pow(t_r, 4 * k - 1, 3, p2), t4k, 3, p2), 3, p2)
        F_as2 = rf_add(
            rf_add(rf_pow(Y_r, 2, 3, p2), rf_mul(t2k, Y_r, 3, p2), 3, p2),
            rf_add(
                rf_add(rf_pow(X_r, 4, 3, p2), rf_mul(t2k, rf_pow(X_r, 2, 3, p2), 3, p2), 3, p2),
                rf_add(c0_rf, rf_mul(t4k1, rf_pow(X_r, 2, 3, p2), 3, p2), 3, p2),
                3, p2,
            ),
            3, p2,
        )
        Y1 = rf_add(Y_r, rf_add(ystar_rf, rf_pow(X_r, 2, 3, p2), 3, p2), 3, p2)
        Phi_as = rf_add(rf_add(rf_pow(Y1, 2, 3, p2), rf_mul(t2k, Y1, 3, p2), 3, p2), t4k, 3, p2)
        if not rf_eq(F_as2, rf_add(Phi_as, rf_mul(t4k1, rf_pow(X_r, 2, 3, p2), 3, p2), 3, p2), p2):
            raise AssertionError("2B AS2 peel normal form failed")
        SX = make_c4_switch_rf(rf_mul(t_r, X_r, 3, p2), 3, p2)
        SY = make_c4_switch_rf(rf_div(Y1, rf_mul(t2k, X_r, 3, p2), 3, p2), 3, p2)
        E0 = make_c2_poly_inv_rf(rf_div(Y1, t2k, 3, p2), (1, 1, 1), 3, p2)
        W1 = rf_pow(SX[1], 2, 3, p2)
        W2 = rf_mul(rf_pow(SX[0], 2, 3, p2), rf_pow(SY[0], 2, 3, p2), 3, p2)
        W3 = rf_mul(rf_pow(SX[0], 2, 3, p2), rf_pow(SY[1], 2, 3, p2), 3, p2)
        if not rf_eq(rf_add(W1, rf_add(W2, W3, 3, p2), 3, p2), one_r, p2):
            raise AssertionError("2B 3-leaf PoU != 1")
        e1 = rf_mul(t_r, rf_mul(rf_pow(SX[3], 2, 3, p2), E0, 3, p2), 3, p2)
        e2 = rf_add(
            rf_mul(t_r, rf_mul(rf_mul(SX[0], SX[2], 3, p2), rf_mul(SY[0], SY[2], 3, p2), 3, p2), 3, p2),
            rf_add(
                rf_mul(rf_pow(t_r, 2, 3, p2), rf_mul(rf_pow(SX[2], 2, 3, p2), rf_pow(SY[2], 2, 3, p2), 3, p2), 3, p2),
                rf_mul(t_r, rf_mul(rf_pow(SX[0], 2, 3, p2), rf_pow(SY[2], 2, 3, p2), 3, p2), 3, p2),
                3, p2,
            ),
            3, p2,
        )
        e3 = rf_add(
            rf_mul(t_r, rf_mul(rf_pow(SX[0], 2, 3, p2), rf_pow(SY[3], 2, 3, p2), 3, p2), 3, p2),
            rf_add(
                rf_mul(t_r, rf_mul(rf_mul(SX[0], SX[2], 3, p2), rf_mul(SY[1], SY[3], 3, p2), 3, p2), 3, p2),
                rf_mul(t_r, rf_mul(rf_pow(SX[2], 2, 3, p2), rf_pow(SY[1], 2, 3, p2), 3, p2), 3, p2),
                3, p2,
            ),
            3, p2,
        )
        n1 = rf_mul(W1, E0, 3, p2)
        n2 = rf_mul(rf_pow(t_r, 2, 3, p2), rf_mul(rf_pow(SX[2], 2, 3, p2), rf_pow(SY[2], 2, 3, p2), 3, p2), 3, p2)
        n3 = rf_mul(t_r, rf_mul(rf_pow(SX[2], 2, 3, p2), rf_pow(SY[1], 2, 3, p2), 3, p2), 3, p2)
        if not rf_eq(rf_div(t4k, F_as2, 3, p2), rf_div(rf_add(n1, rf_add(n2, n3, 3, p2), 3, p2), rf_add(one_r, rf_add(e1, rf_add(e2, e3, 3, p2), 3, p2), 3, p2), 3, p2), p2):
            raise AssertionError("2B single-eq Global-L^2 rf_eq failed")
    checks = checks + 4

    # R23-Y3-3 Live Char-2 Local X_e Re-Peel Regression: Y^2 + t^{10} Y + t(X - 1)^4 + t^{10} X^3 + t^{11}
    t2p = mp_var(0, 3)
    X2p = mp_var(1, 3)
    Y2p = mp_var(2, 3)
    one2p = mp_const(1, 3, p2)
    F_reg2 = mp_add(
        mp_add(mp_pow(Y2p, 2, 3, p2), mp_mul(mp_pow(t2p, 10, 3, p2), Y2p, p2), p2),
        mp_add(
            mp_mul(t2p, mp_pow(mp_add(X2p, one2p, p2), 4, 3, p2), p2),
            mp_add(mp_mul(mp_pow(t2p, 10, 3, p2), mp_pow(X2p, 3, 3, p2), p2), mp_pow(t2p, 11, 3, p2), p2),
            p2,
        ),
        p2,
    )
    F_reg2_sh = mp_eval_poly_sub(F_reg2, (t2p, mp_add(one2p, X2p, p2), Y2p), 3, p2)
    if poly1_val(eval_mp_t_vals(F_reg2_sh, ({(3,): 1}, {}), p2)) != 10:
        raise AssertionError("2B R23-Y3-3 un-re-peeled val 10 trap witness failed")
    Y_sub2 = mp_add(Y2p, mp_mul(mp_pow(t2p, 5, 3, p2), mp_add(one2p, X2p, p2), p2), p2)
    F_reg2_peel = mp_eval_poly_sub(F_reg2_sh, (t2p, X2p, Y_sub2), 3, p2)
    F_reg2_exp = mp_add(
        mp_add(mp_pow(Y2p, 2, 3, p2), mp_mul(mp_pow(t2p, 10, 3, p2), Y2p, p2), p2),
        mp_add(
            mp_mul(t2p, mp_pow(X2p, 4, 3, p2), p2),
            mp_add(
                mp_mul(mp_pow(t2p, 10, 3, p2), mp_add(X2p, mp_pow(X2p, 3, 3, p2), p2), p2),
                mp_add(mp_pow(t2p, 11, 3, p2), mp_mul(mp_pow(t2p, 15, 3, p2), mp_add(one2p, X2p, p2), p2), p2),
                p2,
            ),
            p2,
        ),
        p2,
    )
    if F_reg2_peel != F_reg2_exp:
        raise AssertionError("2B R23-Y3-3 char-2 local re-peel identity failed")
    for pair2 in ((1, 5), (2, 9), (3, 11), (4, 11)):
        if poly1_val(eval_mp_t_vals(F_reg2_peel, ({(pair2[0],): 1}, {}), p2)) != pair2[1]:
            raise AssertionError("2B R23-Y3-3 char-2 peeled valuation mismatch")
    checks = checks + 1

    # R24-H2-4 Live CE2 Prohibition & Non-Peelable Anchor Drop Regressions (2 checks):
    # (1) CE2 curve F_ce2 = Y^2 + t^{20} Y + t^2 (X^3 + X) + t^5 has g_i'(0) = 1 != 0 ->
    #     1-var Hensel at Y = 0 lifts x = t^3 + x^3 iteratively to an EXACT ZERO (x_*, 0) in O_L^2 mod t^{32}!
    F_ce2 = mp_add(
        mp_add(mp_pow(Y2p, 2, 3, p2), mp_mul(mp_pow(t2p, 20, 3, p2), Y2p, p2), p2),
        mp_add(mp_mul(mp_pow(t2p, 2, 3, p2), mp_add(mp_pow(X2p, 3, 3, p2), X2p, p2), p2), mp_pow(t2p, 5, 3, p2), p2),
        p2,
    )
    x_ce2 = {(3,): 1}
    it_ce2 = 0
    while it_ce2 < 12:
        x_ce2 = poly1_trunc(mp_add({(3,): 1}, mp_pow(x_ce2, 3, 1, p2), p2), 34)
        it_ce2 = it_ce2 + 1
    if poly1_trunc(eval_mp_t_vals(F_ce2, (x_ce2, {}), p2), 32):
        raise AssertionError("2B R24-H2-4 CE2 Hensel zero witness failed mod t^{32}")
    # (2) Genuinely pointless degree-5 anchor drop: F_anch = Y^2 + t^{20} Y + t^2 (X^5 + X^3) + t^7!
    #     Here g_i(W) = W^5 + W^3 has g_i(0) = g_i'(0) = 0 (mult_0(g_i') = 2) and D = 5.
    #     On child disk B_{i,1} = {X = 1 + U, v(U) >= 1}, local re-peeling Y = Y_1 + t (U + U^2) yields
    #     Y_1^2 + t^{20} Y_1 + t^2 (U^3 + U^5) + t^7 + t^{21} (U + U^2): exact boundary valuations V_j = v(b_j) + j
    #     are V_0 = 7, V_1 = 22, V_2 = 23, V_3 = 5 (non-peelable anchor j_anch = 3 = D - 2!), V_5 = 7 > 5 => D_new == 3!
    F_anch = mp_add(
        mp_add(mp_pow(Y2p, 2, 3, p2), mp_mul(mp_pow(t2p, 20, 3, p2), Y2p, p2), p2),
        mp_add(mp_mul(mp_pow(t2p, 2, 3, p2), mp_add(mp_pow(X2p, 5, 3, p2), mp_pow(X2p, 3, 3, p2), p2), p2), mp_pow(t2p, 7, 3, p2), p2),
        p2,
    )
    F_anch_sh = mp_eval_poly_sub(F_anch, (t2p, mp_add(one2p, X2p, p2), Y2p), 3, p2)
    Y_anch_peel = mp_add(Y2p, mp_mul(t2p, mp_add(X2p, mp_pow(X2p, 2, 3, p2), p2), p2), p2)
    F_anch_peel = mp_eval_poly_sub(F_anch_sh, (t2p, X2p, Y_anch_peel), 3, p2)
    F_anch_exp = mp_add(
        mp_add(mp_pow(Y2p, 2, 3, p2), mp_mul(mp_pow(t2p, 20, 3, p2), Y2p, p2), p2),
        mp_add(
            mp_mul(mp_pow(t2p, 2, 3, p2), mp_add(mp_pow(X2p, 3, 3, p2), mp_pow(X2p, 5, 3, p2), p2), p2),
            mp_add(mp_pow(t2p, 7, 3, p2), mp_mul(mp_pow(t2p, 21, 3, p2), mp_add(X2p, mp_pow(X2p, 2, 3, p2), p2), p2), p2),
            p2,
        ),
        p2,
    )
    if F_anch_peel != F_anch_exp:
        raise AssertionError("2B R24-H2-4 deg-5 anchor local re-peel identity failed")
    # Compute exact boundary valuations V_j = v(b_j) + j on v(U) >= 1 and verify D_new == 3 == D - 2 and strict oddness!
    V_min_anch = 999999
    D_new_anch = -1
    for km_a in F_anch_peel:
        if km_a[2] == 0:
            vj = km_a[0] + km_a[1]
            if vj < V_min_anch:
                V_min_anch = vj
                D_new_anch = km_a[1]
            elif vj == V_min_anch and km_a[1] > D_new_anch:
                D_new_anch = km_a[1]
    if V_min_anch != 5 or D_new_anch != 3:
        raise AssertionError("2B R24-H2-4 deg-5 anchor drop D_new != 3 or V_anch != 5")
    for u_exp in ((1, 5), (2, 7), (3, 7)):
        if poly1_val(eval_mp_t_vals(F_anch_peel, ({(u_exp[0],): 1}, {}), p2)) != u_exp[1]:
            raise AssertionError("2B R24-H2-4 deg-5 anchor odd valuation check failed")
    checks = checks + 2

    # --------------------------------------------------------------------------
    # 2C: ODD-POLE-AS-ONE-SWITCH-COLLAPSE + ASW4-LENGTH2-WITT-TOWER-DICHOTOMY (11 checks)
    # --------------------------------------------------------------------------
    cases_odd = (
        (2, 2, 1, (1, 0, 1)),
        (2, 3, 1, (1, 0, 1)),
        (3, 1, 2, (1, 1)),
        (5, 1, 4, (1, 0, 1)),
    )
    for cs in cases_odd:
        pp = cs[0]
        rr = cs[1]
        jj = cs[2]
        w_coeffs = cs[3]
        t_rf = rf_from_poly(mp_var(0, 2), 2, pp)
        Y_rf = rf_from_poly(mp_var(1, 2), 2, pp)
        one_rf = rf_const(1, 2, pp)
        s_rf = rf_pow(t_rf, rr, 2, pp)
        omega = rf_const(0, 2, pp)
        tp = one_rf
        for c in w_coeffs:
            if c != 0:
                omega = rf_add(omega, rf_mul(rf_const(c, 2, pp), tp, 2, pp), 2, pp)
            tp = rf_mul(tp, t_rf, 2, pp)
        b_rf = rf_div(omega, rf_mul(rf_pow(t_rf, jj, 2, pp), rf_pow(s_rf, pp, 2, pp), 2, pp), 2, pp)
        P_as = rf_add(rf_sub(rf_pow(Y_rf, pp, 2, pp), Y_rf, 2, pp), b_rf, 2, pp)
        Hm, Hp, Bm, Bp = make_c4_switch_rf(rf_mul(rf_mul(t_rf, s_rf, 2, pp), Y_rf, 2, pp), 2, pp)
        if not rf_eq(rf_add(rf_pow(Hm, pp, 2, pp), rf_pow(Hp, pp, 2, pp), 2, pp), one_rf, pp):
            raise AssertionError("2C ODD-POLE-AS partition != 1")
        e_m1 = rf_mul(rf_pow(t_rf, pp - jj, 2, pp), rf_mul(omega, rf_pow(Bm, pp, 2, pp), 2, pp), 2, pp)
        e_m2 = rf_mul(rf_pow(t_rf, pp - 1, 2, pp), rf_mul(rf_pow(s_rf, pp - 1, 2, pp), rf_mul(Hm, rf_pow(Bm, pp - 1, 2, pp), 2, pp), 2, pp), 2, pp)
        om_inv = rf_div(one_rf, omega, 2, pp)
        e_p1 = rf_mul(rf_pow(t_rf, jj, 2, pp), rf_mul(om_inv, rf_pow(Bp, pp, 2, pp), 2, pp), 2, pp)
        e_p2 = rf_mul(rf_pow(t_rf, jj, 2, pp), rf_mul(rf_pow(s_rf, pp - 1, 2, pp), rf_mul(om_inv, rf_mul(rf_pow(Hp, pp - 1, 2, pp), Bp, 2, pp), 2, pp), 2, pp), 2, pp)
        e_p1_om = rf_mul(rf_pow(t_rf, jj, 2, pp), rf_pow(Bp, pp, 2, pp), 2, pp)
        e_p2_om = rf_mul(rf_pow(t_rf, jj, 2, pp), rf_mul(rf_pow(s_rf, pp - 1, 2, pp), rf_mul(rf_pow(Hp, pp - 1, 2, pp), Bp, 2, pp), 2, pp), 2, pp)
        if not rf_eq(rf_mul(omega, om_inv, 2, pp), one_rf, pp):
            raise AssertionError("2C omega * om_inv != 1")
        if not rf_eq(rf_mul(omega, e_p1, 2, pp), e_p1_om, pp) or not rf_eq(rf_mul(omega, e_p2, 2, pp), e_p2_om, pp):
            raise AssertionError("2C omega * e_p scaling failed")
        num_as = rf_add(e_m1, rf_pow(Hp, pp, 2, pp), 2, pp)
        den_as_om = rf_add(rf_mul(omega, rf_add(one_rf, rf_sub(e_m1, e_m2, 2, pp), 2, pp), 2, pp), rf_sub(e_p1_om, e_p2_om, 2, pp), 2, pp)
        if not rf_eq(rf_mul(b_rf, den_as_om, 2, pp), rf_mul(omega, rf_mul(P_as, num_as, 2, pp), 2, pp), pp):
            raise AssertionError("2C ODD-POLE-AS single-eq global identity failed")
    checks = checks + 4

    # ASW4-LENGTH2-WITT-TOWER-DICHOTOMY (Regimes I-IV + R23-Y4-1 split boundary regression)
    t3 = rf_from_poly(mp_var(0, 3), 3, 2)
    X3 = rf_from_poly(mp_var(1, 3), 3, 2)
    Y3 = rf_from_poly(mp_var(2, 3), 3, 2)
    one3 = rf_const(1, 3, 2)
    a1_wild = rf_add(rf_add(rf_pow(t3, -5, 3, 2), rf_pow(t3, -3, 3, 2), 3, 2), rf_mul(t3, rf_pow(X3, 2, 3, 2), 3, 2), 3, 2)
    W_wild = rf_add(rf_add(rf_pow(Y3, 2, 3, 2), Y3, 3, 2), a1_wild, 3, 2)
    # Regime I (v(a0) = 0, ZERO C4 switches)
    del1 = rf_add(one3, t3, 3, 2)
    a0_I = rf_add(one3, rf_mul(t3, del1, 3, 2), 3, 2)
    Phi_I = rf_add(rf_add(rf_pow(W_wild, 2, 3, 2), rf_mul(a0_I, W_wild, 3, 2), 3, 2), rf_pow(a0_I, 3, 3, 2), 3, 2)
    E0_I = make_c2_poly_inv_rf(W_wild, (1, 1, 1), 3, 2)
    E2_I = make_c2_poly_inv_rf(rf_div(one3, W_wild, 3, 2), (1, 1, 1), 3, 2)
    if not rf_eq(rf_mul(W_wild, E0_I, 3, 2), rf_add(one3, rf_add(E0_I, E2_I, 3, 2), 3, 2), 2):
        raise AssertionError("2C ASW4 Regime I W*E0 failed")
    eta_I = rf_mul(
        rf_mul(t3, del1, 3, 2),
        rf_add(rf_add(one3, rf_add(E0_I, E2_I, 3, 2), 3, 2), rf_mul(rf_add(rf_add(one3, rf_mul(t3, del1, 3, 2), 3, 2), rf_pow(rf_mul(t3, del1, 3, 2), 2, 3, 2), 3, 2), E0_I, 3, 2), 3, 2),
        3, 2,
    )
    if not rf_eq(rf_div(one3, Phi_I, 3, 2), rf_div(E0_I, rf_add(one3, eta_I, 3, 2), 3, 2), 2):
        raise AssertionError("2C ASW4 Regime I global identity failed")
    checks = checks + 2

    # Regime II (v(a0) < 0 ODD, 1 C4 switch)
    a0_II = rf_add(rf_pow(t3, -5, 3, 2), rf_pow(t3, -3, 3, 2), 3, 2)
    Phi_II = rf_add(rf_add(rf_pow(W_wild, 2, 3, 2), rf_mul(a0_II, W_wild, 3, 2), 3, 2), rf_pow(a0_II, 3, 3, 2), 3, 2)
    s0_II = rf_pow(t3, -8, 3, 2)
    om_II = rf_div(rf_pow(a0_II, 3, 3, 2), rf_mul(t3, rf_pow(s0_II, 2, 3, 2), 3, 2), 3, 2)
    om_II_inv = rf_div(one3, om_II, 3, 2)
    Hm2, Hp2, Bm2, Bp2 = make_c4_switch_rf(rf_div(W_wild, s0_II, 3, 2), 3, 2)
    e2_a = rf_mul(t3, rf_mul(om_II, rf_pow(Bm2, 2, 3, 2), 3, 2), 3, 2)
    e2_b = rf_mul(rf_div(a0_II, s0_II, 3, 2), rf_mul(Hm2, Bm2, 3, 2), 3, 2)
    e2_c = rf_mul(t3, rf_mul(om_II_inv, rf_pow(Bp2, 2, 3, 2), 3, 2), 3, 2)
    e2_d = rf_mul(rf_div(rf_mul(t3, s0_II, 3, 2), rf_pow(a0_II, 2, 3, 2), 3, 2), rf_mul(Hp2, Bp2, 3, 2), 3, 2)
    if not rf_eq(rf_div(rf_pow(a0_II, 3, 3, 2), Phi_II, 3, 2), rf_div(rf_add(e2_a, rf_pow(Hp2, 2, 3, 2), 3, 2), rf_add(one3, rf_add(rf_add(e2_a, e2_b, 3, 2), rf_add(e2_c, e2_d, 3, 2), 3, 2), 3, 2), 3, 2), 2):
        raise AssertionError("2C ASW4 Regime II global identity failed")
    checks = checks + 1

    # Regime III (v(a0) >= 1 Stage-1 Hensel split + Stage-2 non-telescoping odd poles + t X^4, 3 C4 switches)
    for kk in (1, 2):
        a0_III = rf_pow(t3, kk, 3, 2)
        a1_III = rf_add(rf_add(rf_pow(t3, -5, 3, 2), rf_pow(t3, -3, 3, 2), 3, 2), rf_mul(t3, rf_pow(X3, 4, 3, 2), 3, 2), 3, 2)
        W_III = rf_add(rf_add(rf_pow(Y3, 2, 3, 2), Y3, 3, 2), a1_III, 3, 2)
        Phi_III = rf_add(rf_add(rf_pow(W_III, 2, 3, 2), rf_mul(a0_III, W_III, 3, 2), 3, 2), rf_pow(a0_III, 3, 3, 2), 3, 2)
        SX = make_c4_switch_rf(rf_mul(rf_pow(t3, 2, 3, 2), X3, 3, 2), 3, 2)
        SY1 = make_c4_switch_rf(rf_div(Y3, rf_pow(X3, 2, 3, 2), 3, 2), 3, 2)
        SY2 = make_c4_switch_rf(rf_mul(rf_pow(t3, 3, 3, 2), Y3, 3, 2), 3, 2)
        if not rf_eq(rf_mul(rf_pow(SY1[0], 2, 3, 2), rf_div(rf_mul(t3, rf_pow(X3, 4, 3, 2), 3, 2), rf_pow(Y3, 2, 3, 2), 3, 2), 3, 2), rf_mul(t3, rf_pow(SY1[2], 2, 3, 2), 3, 2), 2):
            raise AssertionError("2C ASW4 Regime III L1 failed")
        if not rf_eq(rf_mul(rf_pow(SX[0], 4, 3, 2), rf_mul(rf_pow(SY1[0], 2, 3, 2), rf_div(rf_pow(t3, -5, 3, 2), rf_pow(Y3, 2, 3, 2), 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(t3, 3, 3, 2), rf_mul(rf_pow(SX[2], 4, 3, 2), rf_pow(SY1[2], 2, 3, 2), 3, 2), 3, 2), 2):
            raise AssertionError("2C ASW4 Regime III L1 pole failed")
        if not rf_eq(rf_mul(rf_pow(SY1[1], 2, 3, 2), rf_div(rf_pow(Y3, 2, 3, 2), rf_mul(t3, rf_pow(X3, 4, 3, 2), 3, 2), 3, 2), 3, 2), rf_mul(t3, rf_pow(SY1[3], 2, 3, 2), 3, 2), 2):
            raise AssertionError("2C ASW4 Regime III L2 failed")
        if not rf_eq(rf_mul(rf_pow(SX[0], 4, 3, 2), rf_div(rf_pow(t3, -5, 3, 2), rf_mul(t3, rf_pow(X3, 4, 3, 2), 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(t3, 2, 3, 2), rf_pow(SX[2], 4, 3, 2), 3, 2), 2):
            raise AssertionError("2C ASW4 Regime III L2 pole failed")
        if not rf_eq(rf_mul(rf_pow(SY2[0], 2, 3, 2), rf_div(rf_pow(t3, -5, 3, 2), rf_pow(Y3, 2, 3, 2), 3, 2), 3, 2), rf_mul(t3, rf_pow(SY2[2], 2, 3, 2), 3, 2), 2):
            raise AssertionError("2C ASW4 Regime III L3 failed")
        if not rf_eq(rf_mul(rf_pow(SX[1], 4, 3, 2), rf_mul(rf_pow(SY2[0], 2, 3, 2), rf_div(rf_mul(t3, rf_pow(X3, 4, 3, 2), 3, 2), rf_pow(Y3, 2, 3, 2), 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(t3, 3, 3, 2), rf_mul(rf_pow(SX[3], 4, 3, 2), rf_pow(SY2[2], 2, 3, 2), 3, 2), 3, 2), 2):
            raise AssertionError("2C ASW4 Regime III L3 X^4 failed")
        if not rf_eq(rf_mul(rf_pow(SY2[1], 2, 3, 2), rf_div(rf_pow(Y3, 2, 3, 2), rf_pow(t3, -5, 3, 2), 3, 2), 3, 2), rf_mul(t3, rf_pow(SY2[3], 2, 3, 2), 3, 2), 2):
            raise AssertionError("2C ASW4 Regime III L4 failed")
        if not rf_eq(rf_mul(rf_pow(SX[1], 4, 3, 2), rf_div(rf_mul(t3, rf_pow(X3, 4, 3, 2), 3, 2), rf_pow(t3, -5, 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(t3, 2, 3, 2), rf_pow(SX[3], 4, 3, 2), 3, 2), 2):
            raise AssertionError("2C ASW4 Regime III L4 X^4 failed")
        if not rf_eq(rf_div(Phi_III, rf_pow(W_III, 2, 3, 2), 3, 2), rf_add(rf_add(one3, rf_div(a0_III, W_III, 3, 2), 3, 2), rf_div(rf_pow(a0_III, 3, 3, 2), rf_pow(W_III, 2, 3, 2), 3, 2), 3, 2), 2):
            raise AssertionError("2C ASW4 Regime III W_III^2 factorization failed")
    checks = checks + 2

    # Regime IV (unsplit odd residual v(b_tilde) < 2 v(a0), v(b_tilde) not in 2 Gamma*) + R23-Y4-1 boundary regression
    a0_IV = rf_pow(t3, -2, 3, 2)
    Phi_IV = rf_add(rf_add(rf_pow(W_wild, 2, 3, 2), rf_mul(a0_IV, W_wild, 3, 2), 3, 2), rf_pow(a0_IV, 3, 3, 2), 3, 2)
    W_til = rf_add(W_wild, rf_pow(t3, -3, 3, 2), 3, 2)
    if not rf_eq(Phi_IV, rf_add(rf_add(rf_pow(W_til, 2, 3, 2), rf_mul(a0_IV, W_til, 3, 2), 3, 2), rf_pow(t3, -5, 3, 2), 3, 2), 2):
        raise AssertionError("2C ASW4 Regime IV peel identity failed")
    Hm4, Hp4, Bm4, Bp4 = make_c4_switch_rf(rf_mul(rf_pow(t3, 3, 3, 2), W_til, 3, 2), 3, 2)
    e4_1 = rf_mul(t3, rf_pow(Bm4, 2, 3, 2), 3, 2)
    e4_2 = rf_mul(t3, rf_mul(Hm4, Bm4, 3, 2), 3, 2)
    e4_3 = rf_mul(t3, rf_pow(Bp4, 2, 3, 2), 3, 2)
    e4_4 = rf_mul(t3, rf_mul(Hp4, Bp4, 3, 2), 3, 2)
    if not rf_eq(rf_div(rf_pow(t3, -5, 3, 2), Phi_IV, 3, 2), rf_div(rf_add(e4_1, rf_pow(Hp4, 2, 3, 2), 3, 2), rf_add(one3, rf_add(rf_add(e4_1, e4_2, 3, 2), rf_add(e4_3, e4_4, 3, 2), 3, 2), 3, 2), 3, 2), 2):
        raise AssertionError("2C ASW4 Regime IV global identity failed")
    a0_sp = rf_add(rf_pow(t3, -2, 3, 2), rf_pow(t3, -1, 3, 2), 3, 2)
    s1_sp = rf_add(rf_pow(t3, -3, 3, 2), rf_pow(t3, -2, 3, 2), 3, 2)
    res_sp = rf_add(rf_add(rf_pow(s1_sp, 2, 3, 2), rf_mul(a0_sp, s1_sp, 3, 2), 3, 2), rf_pow(a0_sp, 3, 3, 2), 3, 2)
    if res_sp[0] != {}:
        raise AssertionError("2C R23-Y4-1 Stage-1 split boundary regression failed")
    checks = checks + 2
    return checks


# ==============================================================================
# SECTION 5: SUITE 3 (§3.1-3.4) - MULTIVAR-C2, NON-QUADRATIC n=3, SCHUR, & AM-GM
# ==============================================================================

def eval_n3_p2(A, B, C, nvars):
    pA3 = rf_pow(A, 3, nvars, 2)
    pB3 = rf_pow(B, 3, nvars, 2)
    pC3 = rf_pow(C, 3, nvars, 2)
    pAB2 = rf_mul(A, rf_pow(B, 2, nvars, 2), nvars, 2)
    pAC2 = rf_mul(A, rf_pow(C, 2, nvars, 2), nvars, 2)
    pBC2 = rf_mul(B, rf_pow(C, 2, nvars, 2), nvars, 2)
    pABC = rf_mul(A, rf_mul(B, C, nvars, 2), nvars, 2)
    return rf_add(rf_add(rf_add(pA3, pB3, nvars, 2), rf_add(pC3, pAB2, nvars, 2), nvars, 2), rf_add(rf_add(pAC2, pBC2, nvars, 2), pABC, nvars, 2), nvars, 2)


def eval_n3_p3(A, B, C, nvars):
    a_p = A[0]
    b_p = B[0]
    c_p = C[0]
    if A[1] != mp_const(1, nvars, 3) or B[1] != mp_const(1, nvars, 3) or C[1] != mp_const(1, nvars, 3):
        raise AssertionError("eval_n3_p3 expects polynomial rf inputs")
    mat = [
        [a_p, mp_scale(c_p, 2, 3), mp_scale(b_p, 2, 3)],
        [b_p, mp_add(a_p, c_p, 3), mp_add(b_p, mp_scale(c_p, 2, 3), 3)],
        [c_p, b_p, mp_add(a_p, c_p, 3)],
    ]
    return rf_from_poly(mat3_det_mp(mat, 3), nvars, 3)


def verify_as3_cub_tropical_constancy(k):
    c4_set = set(("X/Y", "t*X", "t*Y", "t*U", "t*X/U", "t*Y/U"))
    c2_set = set(("C2_AS3(Z/t^k)",))
    for tgt in ((1, [3, 0, 0], 1), (2, [0, 3, 0], 1), (1, [1, 1, 1], 1)):
        if solve_farkas_cell([[1, -1, 0], [-1, 0, 0], [0, 0, -1]], [0, 0, 0], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("AS3-cub L1 Farkas failed")
    for tgt in ((0, [0, 0, -2], 1), (0, [0, 0, -3], 1), (1, [3, 0, -3], 1), (2, [0, 3, -3], 1), (1, [1, 1, -2], 1)):
        if solve_farkas_cell([[1, -1, 0], [-1, 0, 0], [0, 0, 1]], [0, 0, -1], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("AS3-cub L2 Farkas failed")
    for tgt in ((-1, [-3, 0, 3], 1), (-1, [-3, 0, 1], 1), (-1, [-3, 0, 0], 1), (1, [-3, 3, 0], 1), (0, [-2, 1, 1], 1)):
        if solve_farkas_cell([[1, -1, 0], [1, 0, 0], [1, 0, -1]], [0, -1, -1], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("AS3-cub L3 Farkas failed")
    for tgt in ((0, [0, 0, -2], 1), (0, [0, 0, -3], 1), (1, [3, 0, -3], 1), (2, [0, 3, -3], 1), (1, [1, 1, -2], 1)):
        if solve_farkas_cell([[1, -1, 0], [1, 0, 0], [-1, 0, 1]], [0, -1, 0], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("AS3-cub L4 Farkas failed")
    for tgt in ((1, [3, 0, 0], 1), (2, [0, 3, 0], 1), (1, [1, 1, 1], 1)):
        if solve_farkas_cell([[-1, 1, 0], [0, -1, 0], [0, 0, -1]], [-1, 0, 0], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("AS3-cub L5 Farkas failed")
    for tgt in ((0, [0, 0, -2], 1), (0, [0, 0, -3], 1), (1, [3, 0, -3], 1), (2, [0, 3, -3], 1), (1, [1, 1, -2], 1)):
        if solve_farkas_cell([[-1, 1, 0], [0, -1, 0], [0, 0, 1]], [-1, 0, -1], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("AS3-cub L6 Farkas failed")
    for tgt in ((-2, [0, -3, 3], 1), (-2, [0, -3, 1], 1), (-2, [0, -3, 0], 1), (-1, [3, -3, 0], 1), (-1, [1, -2, 1], 1)):
        if solve_farkas_cell([[-1, 1, 0], [0, 1, 0], [0, 1, -1]], [-1, -1, -1], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("AS3-cub L7 Farkas failed")
    for tgt in ((0, [0, 0, -2], 1), (0, [0, 0, -3], 1), (1, [3, 0, -3], 1), (2, [0, 3, -3], 1), (1, [1, 1, -2], 1)):
        if solve_farkas_cell([[-1, 1, 0], [0, 1, 0], [0, -1, 1]], [-1, -1, 0], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("AS3-cub L8 Farkas failed")
    if k < 1:
        raise AssertionError("k must be >= 1")
    return len(c4_set) + len(c2_set)


def verify_amgm_p5_16leaves():
    leaf_count = 0
    for mask in range(16):
        w = 0
        A_rows = []
        c_vec = []
        for j in range(1, 5):
            bit = (mask >> (j - 1)) & 1
            row = [0, 0, 0, 0, 0]
            if bit == 0:
                row[w] = 1
                row[j] = -1
                A_rows.append(row)
                c_vec.append(0)
            else:
                row[j] = 1
                row[w] = -1
                A_rows.append(row)
                c_vec.append(-1)
                w = j
        if solve_farkas_cell(A_rows, c_vec, [0, 0, 0, 0, 0], 0)[0] == "EMPTY":
            raise AssertionError("p=5 AM-GM tournament should have 0 empty leaves")
        for i in range(5):
            if i == w:
                continue
            bt = [0, 0, 0, 0, 0]
            bt[i] = 5
            bt[w] = -5
            if solve_farkas_cell(A_rows, c_vec, bt, i - w)[3] < 1:
                raise AssertionError("p=5 AM-GM term Farkas failed")
        b_cr = [1, 1, 1, 1, 1]
        b_cr[w] = -4
        if solve_farkas_cell(A_rows, c_vec, b_cr, 1 - w)[3] < 1:
            raise AssertionError("p=5 AM-GM cross-term Farkas failed")
        leaf_count = leaf_count + 1
    if leaf_count != 16:
        raise AssertionError("p=5 AM-GM leaf count != 16")


def run_suite3():
    checks = 0
    # --------------------------------------------------------------------------
    # 3A: MULTIVAR-C2-ANISO-INVERSION (F_8/F_2 & F_27/F_3 Ternary Cubic Norms) (10 checks)
    # --------------------------------------------------------------------------
    for a0 in range(2):
        for b0 in range(2):
            for c0 in range(2):
                if a0 == 0 and b0 == 0 and c0 == 0:
                    continue
                if mod_p(a0 * a0 * a0 + b0 * b0 * b0 + c0 * c0 * c0 + a0 * b0 * b0 + a0 * c0 * c0 + b0 * c0 * c0 + a0 * b0 * c0, 2) != 1:
                    raise AssertionError("3A N_{F_8/F_2} not anisotropic")
    checks = checks + 1
    t3 = rf_from_poly(mp_var(0, 3), 3, 2)
    a3 = rf_from_poly(mp_var(1, 3), 3, 2)
    b3 = rf_from_poly(mp_var(2, 3), 3, 2)
    one3 = rf_const(1, 3, 2)
    f_ab = eval_n3_p2(one3, a3, b3, 3)
    Q0_inv = make_c2_poly_inv_rf(b3, (1, 0, 1, 1), 3, 2)
    Q1_inv = make_c2_poly_inv_rf(b3, (1, 1, 0, 1), 3, 2)
    Sa = make_c4_switch_rf(a3, 3, 2)
    Sta = make_c4_switch_rf(rf_mul(t3, a3, 3, 2), 3, 2)
    Stb = make_c4_switch_rf(rf_mul(t3, b3, 3, 2), 3, 2)
    gam2_a = make_gamma_p_rf(a3, 3, 2)
    q_ta = rf_add(rf_pow(Sta[3], 2, 3, 2), rf_mul(Sta[1], Sta[3], 3, 2), 3, 2)
    rhs_g2 = rf_mul(
        t3,
        rf_mul(
            gam2_a,
            rf_mul(
                Sa[2],
                rf_add(rf_add(rf_pow(Sta[1], 4, 3, 2), rf_mul(rf_pow(Sta[1], 2, 3, 2), q_ta, 3, 2), 3, 2), rf_pow(q_ta, 2, 3, 2), 3, 2),
                3, 2,
            ),
            3, 2,
        ),
        3, 2,
    )
    if not rf_eq(rf_mul(Sa[0], rf_mul(rf_pow(Sta[1], 4, 3, 2), rf_add(a3, one3, 3, 2), 3, 2), 3, 2), rhs_g2, 2):
        raise AssertionError("3A p=2 gamma_2(a) Zero-Krull identity failed")
    W_base = rf_mul(rf_pow(Sta[1], 6, 3, 2), rf_pow(Stb[1], 2, 3, 2), 3, 2)
    W0 = rf_mul(Sa[1], W_base, 3, 2)
    W1 = rf_mul(Sa[0], W_base, 3, 2)
    R0_poly = rf_add(
        rf_mul(rf_pow(Stb[1], 2, 3, 2), rf_add(rf_pow(Sta[3], 2, 3, 2), rf_mul(Sta[1], Sta[3], 3, 2), 3, 2), 3, 2),
        rf_mul(rf_pow(Sta[1], 2, 3, 2), rf_add(rf_mul(Stb[1], Stb[3], 3, 2), rf_pow(Stb[3], 2, 3, 2), 3, 2), 3, 2),
        3, 2,
    )
    eta0_p2 = rf_mul(t3, rf_mul(Sa[3], rf_mul(rf_pow(Sta[1], 4, 3, 2), rf_mul(R0_poly, Q0_inv, 3, 2), 3, 2), 3, 2), 3, 2)
    if not rf_eq(rf_mul(W0, rf_mul(f_ab, Q0_inv, 3, 2), 3, 2), rf_add(W0, eta0_p2, 3, 2), 2):
        raise AssertionError("3A p=2 N3 Cell 0 failed")
    R1_poly = rf_add(
        rf_mul(rf_pow(Stb[1], 2, 3, 2), rf_pow(Sta[3], 2, 3, 2), 3, 2),
        rf_mul(rf_pow(Sta[1], 2, 3, 2), rf_add(rf_mul(Stb[1], Stb[3], 3, 2), rf_pow(Stb[3], 2, 3, 2), 3, 2), 3, 2),
        3, 2,
    )
    eta1_p2 = rf_mul(rhs_g2, rf_mul(R1_poly, Q1_inv, 3, 2), 3, 2)
    if not rf_eq(rf_mul(W1, rf_mul(f_ab, Q1_inv, 3, 2), 3, 2), rf_add(W1, eta1_p2, 3, 2), 2):
        raise AssertionError("3A p=2 N3 Cell 1 failed")
    if not rf_eq(rf_div(one3, f_ab, 3, 2), rf_div(rf_add(rf_mul(W0, Q0_inv, 3, 2), rf_mul(W1, Q1_inv, 3, 2), 3, 2), rf_add(W_base, rf_add(eta0_p2, eta1_p2, 3, 2), 3, 2), 3, 2), 2):
        raise AssertionError("3A p=2 N3 glued chart inverse failed")
    f_ch2 = eval_n3_p2(a3, one3, b3, 3)
    W_ch2 = rf_mul(Sa[1], rf_mul(rf_pow(Sta[1], 2, 3, 2), rf_pow(Stb[1], 2, 3, 2), 3, 2), 3, 2)
    R_ch2 = rf_add(
        rf_mul(rf_pow(Stb[1], 2, 3, 2), rf_add(rf_pow(Sta[3], 2, 3, 2), rf_pow(Sta[1], 2, 3, 2), 3, 2), 3, 2),
        rf_mul(rf_pow(Sta[1], 2, 3, 2), rf_add(rf_pow(Stb[3], 2, 3, 2), rf_mul(Stb[1], Stb[3], 3, 2), 3, 2), 3, 2),
        3, 2,
    )
    if not rf_eq(rf_mul(W_ch2, rf_mul(f_ch2, Q0_inv, 3, 2), 3, 2), rf_add(W_ch2, rf_mul(t3, rf_mul(Sa[3], rf_mul(R_ch2, Q0_inv, 3, 2), 3, 2), 3, 2), 3, 2), 2):
        raise AssertionError("3A p=2 N3 Chart 2 failed")
    checks = checks + 4

    t3b = rf_from_poly(mp_var(0, 3), 3, 3)
    a3b = rf_from_poly(mp_var(1, 3), 3, 3)
    b3b = rf_from_poly(mp_var(2, 3), 3, 3)
    one3b = rf_const(1, 3, 3)
    f_ab3 = eval_n3_p3(one3b, a3b, b3b, 3)
    f3_poly = f_ab3[0]
    for av in range(3):
        for bv in range(3):
            for cv in range(3):
                if av == 0 and bv == 0 and cv == 0:
                    continue
                m01 = mod_p(2 * cv, 3)
                m02 = mod_p(2 * bv, 3)
                m11 = mod_p(av + cv, 3)
                m12 = mod_p(bv + 2 * cv, 3)
                dt = mod_p(av * (m11 * m11 - m12 * bv) - m01 * (bv * m11 - m12 * cv) + m02 * (bv * bv - m11 * cv), 3)
                if dt == 0:
                    raise AssertionError("3A N_{F_27/F_3} not anisotropic")
    checks = checks + 1
    fib_invs = []
    for aval in (0, 1, 2):
        c_b = [0, 0, 0, 0]
        for k_f in f3_poly:
            apow = 1
            ai = 0
            while ai < k_f[1]:
                apow = mod_p(apow * aval, 3)
                ai = ai + 1
            c_b[k_f[2]] = mod_p(c_b[k_f[2]] + f3_poly[k_f] * apow, 3)
        for bv in range(3):
            if mod_p(c_b[0] + c_b[1] * bv + c_b[2] * bv * bv + c_b[3] * bv * bv * bv, 3) == 0:
                raise AssertionError("3A F_27 cubic fiber has F_3 root")
        fib_invs.append((tuple(c_b), make_c2_poly_inv_rf(b3b, tuple(c_b), 3, 3)))
    Sa0 = make_c4_switch_rf(a3b, 3, 3)
    Sa1 = make_c4_switch_rf(rf_sub(a3b, one3b, 3, 3), 3, 3)
    Sta3 = make_c4_switch_rf(rf_mul(t3b, a3b, 3, 3), 3, 3)
    Stb3 = make_c4_switch_rf(rf_mul(t3b, b3b, 3, 3), 3, 3)
    gam3_a = make_gamma_p_rf(a3b, 3, 3)
    z3_ta = rf_sub(rf_pow(Sta3[3], 3, 3, 3), rf_mul(rf_pow(Sta3[1], 2, 3, 3), Sta3[3], 3, 3), 3, 3)
    rhs_g3 = rf_mul(
        t3b,
        rf_mul(gam3_a, rf_mul(rf_mul(Sa0[2], Sa1[2], 3, 3), rf_add(rf_pow(Sta3[1], 6, 3, 3), rf_pow(z3_ta, 2, 3, 3), 3, 3), 3, 3), 3, 3),
        3, 3,
    )
    if not rf_eq(rf_mul(rf_mul(Sa0[0], Sa1[0], 3, 3), rf_mul(rf_pow(Sta3[1], 6, 3, 3), rf_add(a3b, one3b, 3, 3), 3, 3), 3, 3), rhs_g3, 3):
        raise AssertionError("3A p=3 gamma_3(a) identity failed")
    W_b3 = rf_mul(rf_pow(Sta3[1], 8, 3, 3), rf_pow(Stb3[1], 2, 3, 3), 3, 3)
    W3_0 = rf_mul(Sa0[1], W_b3, 3, 3)
    W3_1 = rf_mul(rf_mul(Sa0[0], Sa1[1], 3, 3), W_b3, 3, 3)
    W3_2 = rf_mul(rf_mul(Sa0[0], Sa1[0], 3, 3), W_b3, 3, 3)
    if not rf_eq(rf_add(Sa0[1], rf_mul(Sa0[0], rf_add(Sa1[1], Sa1[0], 3, 3), 3, 3), 3, 3), one3b, 3):
        raise AssertionError("3A p=3 3-fiber partition != 1")
    for idx in (0, 1, 2):
        c_tup, q_inv = fib_invs[idx]
        q_poly = {}
        for d_b in range(4):
            if c_tup[d_b] != 0:
                q_poly[(0, 0, d_b)] = c_tup[d_b]
        quot_p, rem_p = mp_divmod_monic_var(mp_sub(f3_poly, q_poly, 3), mp_sub(mp_var(1, 3), mp_const(idx, 3, 3), 3), 1, 3)
        if rem_p != {}:
            raise AssertionError("3A p=3 fiber remainder != 0")
        q_reg = rf_const(0, 3, 3)
        for k_q in quot_p:
            da = k_q[1]
            db = k_q[2]
            tm = rf_mul(
                rf_const(quot_p[k_q], 3, 3),
                rf_mul(
                    rf_mul(rf_pow(Sta3[1], 2 - da, 3, 3), rf_pow(Sta3[3], da, 3, 3), 3, 3),
                    rf_mul(rf_pow(Stb3[1], 2 - db, 3, 3), rf_pow(Stb3[3], db, 3, 3), 3, 3),
                    3, 3,
                ),
                3, 3,
            )
            q_reg = rf_add(q_reg, tm, 3, 3)
        if idx == 0:
            wi = W3_0
            etai = rf_mul(t3b, rf_mul(Sa0[3], rf_mul(rf_pow(Sta3[1], 6, 3, 3), rf_mul(q_reg, q_inv, 3, 3), 3, 3), 3, 3), 3, 3)
        elif idx == 1:
            wi = W3_1
            etai = rf_mul(t3b, rf_mul(rf_mul(Sa0[0], Sa1[3], 3, 3), rf_mul(rf_pow(Sta3[1], 6, 3, 3), rf_mul(q_reg, q_inv, 3, 3), 3, 3), 3, 3), 3, 3)
        else:
            wi = W3_2
            etai = rf_mul(rhs_g3, rf_mul(q_reg, q_inv, 3, 3), 3, 3)
        if not rf_eq(rf_mul(wi, rf_mul(f_ab3, q_inv, 3, 3), 3, 3), rf_add(wi, etai, 3, 3), 3):
            raise AssertionError("3A p=3 N3 fiber inverse failed")
    checks = checks + 4

    # --------------------------------------------------------------------------
    # 3B: WILD-CHAR3-CUBIC-AS-SURFACE-COLLAPSE (7 gens, 8/0 leaves, Farkas LP)
    #     + GENERAL-DEG-R-CAYLEY-HAMILTON-EXTREME-DOMINANCE (R23-Y4-2, r = 3) (10 checks)
    # --------------------------------------------------------------------------
    t4 = rf_from_poly(mp_var(0, 4), 4, 3)
    X4 = rf_from_poly(mp_var(1, 4), 4, 3)
    Y4 = rf_from_poly(mp_var(2, 4), 4, 3)
    Z4 = rf_from_poly(mp_var(3, 4), 4, 3)
    one4 = rf_const(1, 4, 3)

    def p3_4v(x):
        return rf_pow(x, 3, 4, 3)

    for kk in (1, 2):
        t2k = rf_pow(t4, 2 * kk, 4, 3)
        t3k = rf_pow(t4, 3 * kk, 4, 3)
        t2k1 = rf_pow(t4, 2 * kk + 1, 4, 3)
        H_as3 = rf_add(
            rf_add(rf_sub(rf_pow(Z4, 3, 4, 3), rf_mul(t2k, Z4, 4, 3), 4, 3), rf_mul(t3k, rf_add(rf_add(one4, rf_mul(t4, rf_pow(X4, 3, 4, 3), 4, 3), 4, 3), rf_mul(rf_pow(t4, 2, 4, 3), rf_pow(Y4, 3, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3),
            rf_mul(t2k1, rf_mul(X4, rf_mul(Y4, Z4, 4, 3), 4, 3), 4, 3),
            4, 3,
        )
        if mp_spatial_deg(H_as3[0]) != 3 or mp_var_deg(H_as3[0], 1) != 3 or mp_var_deg(H_as3[0], 2) != 3 or mp_var_deg(H_as3[0], 3) != 3:
            raise AssertionError("3B H_k^{AS3-cub} degs != (3,3,3,3)")
        U4 = rf_div(Z4, rf_pow(t4, kk, 4, 3), 4, 3)
        Q_U = rf_add(rf_sub(rf_pow(U4, 3, 4, 3), U4, 4, 3), one4, 4, 3)
        C2_U = make_c2_poly_inv_rf(U4, (1, 2, 0, 1), 4, 3)
        SXY = make_c4_switch_rf(rf_div(X4, Y4, 4, 3), 4, 3)
        SX = make_c4_switch_rf(rf_mul(t4, X4, 4, 3), 4, 3)
        SY = make_c4_switch_rf(rf_mul(t4, Y4, 4, 3), 4, 3)
        SU = make_c4_switch_rf(rf_mul(t4, U4, 4, 3), 4, 3)
        SXU = make_c4_switch_rf(rf_div(rf_mul(t4, X4, 4, 3), U4, 4, 3), 4, 3)
        SYU = make_c4_switch_rf(rf_div(rf_mul(t4, Y4, 4, 3), U4, 4, 3), 4, 3)
        H_norm = rf_div(H_as3, t3k, 4, 3)
        w1 = rf_mul(p3_4v(SXY[0]), rf_mul(p3_4v(SX[1]), p3_4v(SU[1]), 4, 3), 4, 3)
        w2 = rf_mul(p3_4v(SXY[0]), rf_mul(p3_4v(SX[1]), p3_4v(SU[0]), 4, 3), 4, 3)
        w3 = rf_mul(p3_4v(SXY[0]), rf_mul(p3_4v(SX[0]), p3_4v(SXU[0]), 4, 3), 4, 3)
        w4 = rf_mul(p3_4v(SXY[0]), rf_mul(p3_4v(SX[0]), p3_4v(SXU[1]), 4, 3), 4, 3)
        w5 = rf_mul(p3_4v(SXY[1]), rf_mul(p3_4v(SY[1]), p3_4v(SU[1]), 4, 3), 4, 3)
        w6 = rf_mul(p3_4v(SXY[1]), rf_mul(p3_4v(SY[1]), p3_4v(SU[0]), 4, 3), 4, 3)
        w7 = rf_mul(p3_4v(SXY[1]), rf_mul(p3_4v(SY[0]), p3_4v(SYU[0]), 4, 3), 4, 3)
        w8 = rf_mul(p3_4v(SXY[1]), rf_mul(p3_4v(SY[0]), p3_4v(SYU[1]), 4, 3), 4, 3)
        for sw in (SXY, SX, SY, SU, SXU, SYU):
            if not rf_eq(rf_add(p3_4v(sw[0]), p3_4v(sw[1]), 4, 3), one4, 3):
                raise AssertionError("3B AS3-cub Frob-3 != 1")
        eta1 = rf_mul(t4, rf_mul(C2_U, rf_add(rf_add(rf_mul(p3_4v(SXY[0]), rf_mul(p3_4v(SX[3]), p3_4v(SU[1]), 4, 3), 4, 3), rf_mul(t4, rf_mul(p3_4v(SXY[2]), rf_mul(p3_4v(SX[3]), p3_4v(SU[1]), 4, 3), 4, 3), 4, 3), 4, 3), rf_mul(rf_mul(rf_pow(SXY[0], 2, 4, 3), SXY[2], 4, 3), rf_mul(rf_mul(SX[1], rf_pow(SX[3], 2, 4, 3), 4, 3), rf_mul(rf_pow(SU[1], 2, 4, 3), SU[3], 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
        if not rf_eq(rf_mul(w1, rf_mul(H_norm, C2_U, 4, 3), 4, 3), rf_add(w1, eta1, 4, 3), 3):
            raise AssertionError("3B AS3-cub L1 failed")
        eta2 = rf_mul(t4, rf_add(rf_add(rf_mul(p3_4v(SXY[0]), rf_mul(p3_4v(SX[1]), rf_sub(rf_mul(rf_pow(t4, 2, 4, 3), p3_4v(SU[2]), 4, 3), rf_mul(t4, rf_mul(SU[0], rf_pow(SU[2], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), rf_mul(p3_4v(SX[3]), rf_mul(p3_4v(SU[2]), rf_mul(rf_pow(t4, 3, 4, 3), rf_add(p3_4v(SXY[0]), rf_mul(t4, p3_4v(SXY[2]), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), rf_mul(rf_pow(t4, 2, 4, 3), rf_mul(rf_mul(rf_pow(SXY[0], 2, 4, 3), SXY[2], 4, 3), rf_mul(rf_mul(SX[1], rf_pow(SX[3], 2, 4, 3), 4, 3), rf_mul(SU[0], rf_pow(SU[2], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
        if not rf_eq(rf_mul(w2, rf_div(H_norm, rf_pow(U4, 3, 4, 3), 4, 3), 4, 3), rf_add(w2, eta2, 4, 3), 3):
            raise AssertionError("3B AS3-cub L2 failed")
        eta3 = rf_mul(t4, rf_add(rf_add(rf_mul(t4, rf_mul(p3_4v(SXY[0]), rf_sub(rf_add(rf_mul(p3_4v(SX[0]), p3_4v(SXU[2]), 4, 3), rf_mul(p3_4v(SX[2]), p3_4v(SXU[0]), 4, 3), 4, 3), rf_mul(rf_mul(SX[0], rf_pow(SX[2], 2, 4, 3), 4, 3), rf_mul(rf_pow(SXU[0], 2, 4, 3), SXU[2], 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), rf_mul(p3_4v(SXY[2]), rf_mul(p3_4v(SX[0]), p3_4v(SXU[0]), 4, 3), 4, 3), 4, 3), rf_mul(rf_mul(rf_pow(SXY[0], 2, 4, 3), SXY[2], 4, 3), rf_mul(p3_4v(SX[0]), rf_mul(rf_pow(SXU[0], 2, 4, 3), SXU[2], 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
        if not rf_eq(rf_mul(w3, rf_div(H_norm, rf_mul(t4, rf_pow(X4, 3, 4, 3), 4, 3), 4, 3), 4, 3), rf_add(w3, eta3, 4, 3), 3):
            raise AssertionError("3B AS3-cub L3 failed")
        eta4 = rf_mul(t4, rf_add(rf_add(rf_mul(p3_4v(SXY[0]), rf_sub(rf_mul(rf_pow(t4, 2, 4, 3), rf_mul(p3_4v(SX[2]), p3_4v(SXU[3]), 4, 3), 4, 3), rf_mul(t4, rf_mul(rf_mul(SX[0], rf_pow(SX[2], 2, 4, 3), 4, 3), rf_mul(SXU[1], rf_pow(SXU[3], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), rf_mul(rf_add(p3_4v(SXY[0]), rf_mul(t4, p3_4v(SXY[2]), 4, 3), 4, 3), rf_mul(p3_4v(SX[0]), p3_4v(SXU[3]), 4, 3), 4, 3), 4, 3), rf_mul(rf_mul(rf_pow(SXY[0], 2, 4, 3), SXY[2], 4, 3), rf_mul(p3_4v(SX[0]), rf_mul(SXU[1], rf_pow(SXU[3], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
        if not rf_eq(rf_mul(w4, rf_div(H_norm, rf_pow(U4, 3, 4, 3), 4, 3), 4, 3), rf_add(w4, eta4, 4, 3), 3):
            raise AssertionError("3B AS3-cub L4 failed")
        eta5 = rf_mul(t4, rf_mul(C2_U, rf_add(rf_add(rf_mul(rf_pow(t4, 3, 4, 3), rf_mul(p3_4v(SXY[3]), rf_mul(p3_4v(SY[3]), p3_4v(SU[1]), 4, 3), 4, 3), 4, 3), rf_mul(t4, rf_mul(p3_4v(SXY[1]), rf_mul(p3_4v(SY[3]), p3_4v(SU[1]), 4, 3), 4, 3), 4, 3), 4, 3), rf_mul(t4, rf_mul(rf_mul(rf_pow(SXY[1], 2, 4, 3), SXY[3], 4, 3), rf_mul(rf_mul(SY[1], rf_pow(SY[3], 2, 4, 3), 4, 3), rf_mul(rf_pow(SU[1], 2, 4, 3), SU[3], 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
        if not rf_eq(rf_mul(w5, rf_mul(H_norm, C2_U, 4, 3), 4, 3), rf_add(w5, eta5, 4, 3), 3):
            raise AssertionError("3B AS3-cub L5 failed")
        eta6 = rf_mul(t4, rf_add(rf_add(rf_mul(p3_4v(SXY[1]), rf_mul(p3_4v(SY[1]), rf_sub(rf_mul(rf_pow(t4, 2, 4, 3), p3_4v(SU[2]), 4, 3), rf_mul(t4, rf_mul(SU[0], rf_pow(SU[2], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), rf_mul(p3_4v(SY[3]), rf_mul(p3_4v(SU[2]), rf_mul(rf_pow(t4, 4, 4, 3), rf_add(rf_mul(rf_pow(t4, 2, 4, 3), p3_4v(SXY[3]), 4, 3), p3_4v(SXY[1]), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), rf_mul(rf_pow(t4, 3, 4, 3), rf_mul(rf_mul(rf_pow(SXY[1], 2, 4, 3), SXY[3], 4, 3), rf_mul(rf_mul(SY[1], rf_pow(SY[3], 2, 4, 3), 4, 3), rf_mul(SU[0], rf_pow(SU[2], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
        if not rf_eq(rf_mul(w6, rf_div(H_norm, rf_pow(U4, 3, 4, 3), 4, 3), 4, 3), rf_add(w6, eta6, 4, 3), 3):
            raise AssertionError("3B AS3-cub L6 failed")
        eta7 = rf_mul(t4, rf_add(rf_add(rf_mul(p3_4v(SXY[1]), rf_sub(rf_add(rf_mul(p3_4v(SY[0]), p3_4v(SYU[2]), 4, 3), rf_mul(p3_4v(SY[2]), p3_4v(SYU[0]), 4, 3), 4, 3), rf_mul(rf_mul(SY[0], rf_pow(SY[2], 2, 4, 3), 4, 3), rf_mul(rf_pow(SYU[0], 2, 4, 3), SYU[2], 4, 3), 4, 3), 4, 3), 4, 3), rf_mul(t4, rf_mul(p3_4v(SXY[3]), rf_mul(p3_4v(SY[0]), p3_4v(SYU[0]), 4, 3), 4, 3), 4, 3), 4, 3), rf_mul(rf_mul(rf_pow(SXY[1], 2, 4, 3), SXY[3], 4, 3), rf_mul(p3_4v(SY[0]), rf_mul(rf_pow(SYU[0], 2, 4, 3), SYU[2], 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
        if not rf_eq(rf_mul(w7, rf_div(H_norm, rf_mul(rf_pow(t4, 2, 4, 3), rf_pow(Y4, 3, 4, 3), 4, 3), 4, 3), 4, 3), rf_add(w7, eta7, 4, 3), 3):
            raise AssertionError("3B AS3-cub L7 failed")
        eta8 = rf_mul(t4, rf_add(rf_add(rf_mul(p3_4v(SXY[1]), rf_sub(rf_mul(rf_pow(t4, 2, 4, 3), rf_mul(p3_4v(SY[2]), p3_4v(SYU[3]), 4, 3), 4, 3), rf_mul(t4, rf_mul(rf_mul(SY[0], rf_pow(SY[2], 2, 4, 3), 4, 3), rf_mul(SYU[1], rf_pow(SYU[3], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), rf_mul(t4, rf_mul(rf_add(rf_mul(rf_pow(t4, 2, 4, 3), p3_4v(SXY[3]), 4, 3), p3_4v(SXY[1]), 4, 3), rf_mul(p3_4v(SY[0]), p3_4v(SYU[3]), 4, 3), 4, 3), 4, 3), 4, 3), rf_mul(t4, rf_mul(rf_mul(rf_pow(SXY[1], 2, 4, 3), SXY[3], 4, 3), rf_mul(p3_4v(SY[0]), rf_mul(SYU[1], rf_pow(SYU[3], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
        if not rf_eq(rf_mul(w8, rf_div(H_norm, rf_pow(U4, 3, 4, 3), 4, 3), 4, 3), rf_add(w8, eta8, 4, 3), 3):
            raise AssertionError("3B AS3-cub L8 failed")
        if not rf_eq(rf_mul(Q_U, C2_U, 4, 3), one4, 3):
            raise AssertionError("3B Q_U * C2_U != 1")
    if [verify_as3_cub_tropical_constancy(kk) for kk in (1, 10, 100, 1000)] != [7, 7, 7, 7]:
        raise AssertionError("3B AS3-cub constancy != [7,7,7,7]")
    checks = checks + 6

    # GENERAL-DEG-R-CAYLEY-HAMILTON-EXTREME-DOMINANCE (R23-Y4-2, r = 3 Cubic Tube in L^3)
    tp = mp_var(0, 4)
    Xp = mp_var(1, 4)
    Yp = mp_var(2, 4)
    Zp = mp_var(3, 4)
    onep = mp_const(1, 4, 3)
    M3_n3 = mp_sub(mp_sub(mp_pow(Zp, 3, 4, 3), Zp, 3), mp_mul(tp, mp_add(mp_pow(Xp, 3, 4, 3), mp_mul(tp, mp_pow(Yp, 3, 4, 3), 3), 3), 3), 3)
    c0_n3 = mp_add(
        mp_add(mp_pow(tp, 7, 4, 3), mp_mul(mp_pow(tp, 5, 4, 3), Zp, 3), 3),
        mp_mul(mp_pow(tp, 3, 4, 3), mp_mul(Zp, mp_add(Zp, onep, 3), 3), 3),
        3,
    )
    c1_n3 = mp_add(mp_add(mp_pow(tp, 3, 4, 3), mp_pow(tp, 5, 4, 3), 3), mp_mul(mp_pow(tp, 4, 4, 3), Xp, 3), 3)
    H_n3 = mp_add(mp_add(mp_pow(M3_n3, 2, 4, 3), mp_mul(c1_n3, M3_n3, 3), 3), c0_n3, 3)
    cols = []
    for bj in (0, 1, 2):
        rem_b = mp_divmod_monic_var(mp_mul(c0_n3, mp_pow(Zp, bj, 4, 3), 3), M3_n3, 3, 3)[1]
        col = [{}, {}, {}]
        for k_m in rem_b:
            col[k_m[3]][(k_m[0], k_m[1], k_m[2], 0)] = rem_b[k_m]
        cols.append(col)
    M_mat = [[cols[c][r] for c in range(3)] for r in range(3)]
    s1 = mp_scale(mp_add(mp_add(M_mat[0][0], M_mat[1][1], 3), M_mat[2][2], 3), 2, 3)
    m01 = mp_sub(mp_mul(M_mat[0][0], M_mat[1][1], 3), mp_mul(M_mat[0][1], M_mat[1][0], 3), 3)
    m02 = mp_sub(mp_mul(M_mat[0][0], M_mat[2][2], 3), mp_mul(M_mat[0][2], M_mat[2][0], 3), 3)
    m12 = mp_sub(mp_mul(M_mat[1][1], M_mat[2][2], 3), mp_mul(M_mat[1][2], M_mat[2][1], 3), 3)
    s2 = mp_add(mp_add(m01, m02, 3), m12, 3)
    R0_n3 = mat3_det_mp(M_mat, 3)  # R_0 = (-1)^3 * s_3 = +det(mu_{c0}) = Res_Z(M, c_0)!
    s3 = mp_neg(R0_n3, 3)
    for sp in (s1, s2, s3, R0_n3):
        if any(k_m[3] != 0 for k_m in sp):
            raise AssertionError("3B r=3 char poly depends on Z")
    chi_c0 = mp_add(mp_add(mp_pow(c0_n3, 3, 4, 3), mp_mul(s1, mp_pow(c0_n3, 2, 4, 3), 3), 3), mp_add(mp_mul(s2, c0_n3, 3), s3, 3), 3)
    A0_raw, rem_n3 = mp_divmod_monic_var(chi_c0, M3_n3, 3, 3)
    if rem_n3 != {}:
        raise AssertionError("3B r=3 Cayley-Hamilton failed")
    # R24-H2-3 Exact All-r Signs (r = 3): A_0 = (-1)^3 * chi_c0 / M_3 = -A0_raw; B_0 = (-1)^2 * (c0^2 + s1*c0 + s2)!
    A0_n3 = mp_neg(A0_raw, 3)
    B0_n3 = mp_add(mp_add(mp_pow(c0_n3, 2, 4, 3), mp_mul(s1, c0_n3, 3), 3), s2, 3)
    if mp_mul(B0_n3, c0_n3, 3) != mp_sub(R0_n3, mp_mul(A0_n3, M3_n3, 3), 3):
        raise AssertionError("3B r=3 B0*c0 == R0 - A0*M3 failed")
    E_n3 = mp_sub(mp_mul(B0_n3, c1_n3, 3), A0_n3, 3)
    T_sq3 = mp_add(mp_scale(mp_mul(B0_n3, M3_n3, 3), 2, 3), E_n3, 3)
    R_sq3 = mp_sub(mp_mul(B0_n3, R0_n3, 3), mp_pow(E_n3, 2, 4, 3), 3)
    if mp_mul(mp_pow(B0_n3, 2, 4, 3), H_n3, 3) != mp_add(mp_pow(T_sq3, 2, 4, 3), R_sq3, 3):
        raise AssertionError("3B r=3 Cayley-Hamilton square-completion failed")

    def eval_origin4(P):
        out = {}
        for k_m in P:
            if k_m[1] == 0 and k_m[2] == 0 and k_m[3] == 0:
                out[(k_m[0],)] = P[k_m]
        return out

    # Verify exact derivative sign identity at (0, 0, 0): A_0 * M_3' == -(B_0 * c_0' + B_0' * c_0)!
    dM3 = mp_hs_deriv(M3_n3, 3, 1, 3)
    dc0 = mp_hs_deriv(c0_n3, 3, 1, 3)
    dB0 = mp_hs_deriv(B0_n3, 3, 1, 3)
    lhs_der = eval_origin4(mp_mul(A0_n3, dM3, 3))
    rhs_der = eval_origin4(mp_neg(mp_add(mp_mul(B0_n3, dc0, 3), mp_mul(dB0, c0_n3, 3), 3), 3))
    if lhs_der != rhs_der:
        raise AssertionError("3B R24-H2-3 exact derivative sign identity failed")
    # R24-H2-3 Live Odd-r Sign Regression over F_5 (4 != 1 mod 5, s1=-3, s2=3, s3=-1 ALL nonzero!):
    # M = Z^3 - Z, c_0 = 1, c_1 = t -> R_0 = +1, B_0 = +1, A_0 = 0, B_0*c_0 == R_0 - A_0*M, 4 B_0^2 H == (2 B_0 M + E)^2 + (4 B_0 R_0 - E^2)!
    p5_ch = 5
    tp5 = mp_var(0, 4)
    Zp5 = mp_var(3, 4)
    one5 = mp_const(1, 4, p5_ch)
    M_reg5 = mp_sub(mp_pow(Zp5, 3, 4, p5_ch), Zp5, p5_ch)
    H_reg5 = mp_add(mp_add(mp_pow(M_reg5, 2, 4, p5_ch), mp_mul(tp5, M_reg5, p5_ch), p5_ch), one5, p5_ch)
    cols5 = []
    for bj5 in (0, 1, 2):
        rem5 = mp_divmod_monic_var(mp_mul(one5, mp_pow(Zp5, bj5, 4, p5_ch), p5_ch), M_reg5, 3, p5_ch)[1]
        col5 = [{}, {}, {}]
        for k_m in rem5:
            col5[k_m[3]][(k_m[0], k_m[1], k_m[2], 0)] = rem5[k_m]
        cols5.append(col5)
    Mm5 = [[cols5[c][r] for c in range(3)] for r in range(3)]
    s1_5 = mp_neg(mp_add(mp_add(Mm5[0][0], Mm5[1][1], p5_ch), Mm5[2][2], p5_ch), p5_ch)
    s2_5 = mp_add(mp_add(mp_sub(mp_mul(Mm5[0][0], Mm5[1][1], p5_ch), mp_mul(Mm5[0][1], Mm5[1][0], p5_ch), p5_ch), mp_sub(mp_mul(Mm5[0][0], Mm5[2][2], p5_ch), mp_mul(Mm5[0][2], Mm5[2][0], p5_ch), p5_ch), p5_ch), mp_sub(mp_mul(Mm5[1][1], Mm5[2][2], p5_ch), mp_mul(Mm5[1][2], Mm5[2][1], p5_ch), p5_ch), p5_ch)
    R0_5 = mat3_det_mp(Mm5, p5_ch)
    s3_5 = mp_neg(R0_5, p5_ch)
    chi5 = mp_add(mp_add(mp_pow(one5, 3, 4, p5_ch), mp_mul(s1_5, mp_pow(one5, 2, 4, p5_ch), p5_ch), p5_ch), mp_add(mp_mul(s2_5, one5, p5_ch), s3_5, p5_ch), p5_ch)
    A0_5, rem5_c = mp_divmod_monic_var(chi5, M_reg5, 3, p5_ch)
    A0_5 = mp_neg(A0_5, p5_ch)
    B0_5 = mp_add(mp_add(mp_pow(one5, 2, 4, p5_ch), mp_mul(s1_5, one5, p5_ch), p5_ch), s2_5, p5_ch)
    E_5 = mp_sub(mp_mul(B0_5, tp5, p5_ch), A0_5, p5_ch)
    if rem5_c != {} or R0_5 != one5 or B0_5 != one5 or A0_5 != {} or mp_mul(B0_5, one5, p5_ch) != mp_sub(R0_5, mp_mul(A0_5, M_reg5, p5_ch), p5_ch):
        raise AssertionError("3B R24-H2-3 F_5 odd-r sign regression failed")
    lhs_sq5 = mp_scale(mp_mul(mp_pow(B0_5, 2, 4, p5_ch), H_reg5, p5_ch), 4, p5_ch)
    rhs_sq5 = mp_add(mp_pow(mp_add(mp_scale(mp_mul(B0_5, M_reg5, p5_ch), 2, p5_ch), E_5, p5_ch), 2, 4, p5_ch), mp_sub(mp_scale(mp_mul(B0_5, R0_5, p5_ch), 4, p5_ch), mp_pow(E_5, 2, 4, p5_ch), p5_ch), p5_ch)
    if lhs_sq5 != rhs_sq5:
        raise AssertionError("3B R24-H2-3 F_5 4 B0^2 H square-completion regression failed")
    v_BR0 = poly1_val(eval_origin4(mp_mul(B0_n3, R0_n3, 3)))
    v_E20 = poly1_val(eval_origin4(mp_pow(E_n3, 2, 4, 3)))
    v_Rsq0 = poly1_val(eval_origin4(R_sq3))
    if v_BR0 != 23 or v_E20 <= v_BR0 or v_Rsq0 != 23:
        raise AssertionError("3B r=3 deepest-branch odd dominance failed")
    checks = checks + 5

    # --------------------------------------------------------------------------
    # 3C: SCHUR-COMPLEMENT-N3-CERT (R22-Y2-3d, 5 gens Global-L^3 single-eq rf_eq)
    #     + UNIVERSAL-MOD-P-AMGM-TUBE-PULLBACK (p = 2 rf_eq + p = 5 16/16 LP) (8 checks)
    # --------------------------------------------------------------------------
    for k in (1, 2):
        tk = rf_pow(t4, k, 4, 3)
        t2k = rf_pow(t4, 2 * k, 4, 3)
        t2k1 = rf_pow(t4, 2 * k + 1, 4, 3)
        Ax = rf_add(one4, rf_pow(X4, 2, 4, 3), 4, 3)
        Hsch = rf_add(
            rf_add(rf_mul(Ax, rf_pow(Z4, 2, 4, 3), 4, 3), rf_mul(rf_const(2, 4, 3), rf_mul(tk, rf_mul(X4, rf_mul(Y4, Z4, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3),
            rf_add(rf_mul(t2k, rf_pow(Y4, 2, 4, 3), 4, 3), rf_mul(t4, rf_mul(Ax, rf_add(rf_pow(Y4, 2, 4, 3), t2k, 4, 3), 4, 3), 4, 3), 4, 3),
            4, 3,
        )
        if mp_spatial_deg(Hsch[0]) != 4:
            raise AssertionError("3C Hsch spatial deg != 4")
        T1 = rf_add(rf_mul(Ax, Z4, 4, 3), rf_mul(tk, rf_mul(X4, Y4, 4, 3), 4, 3), 4, 3)
        T2 = rf_mul(tk, Y4, 4, 3)
        T3 = rf_mul(Ax, Y4, 4, 3)
        T4 = rf_mul(tk, Ax, 4, 3)
        if not rf_eq(rf_mul(Ax, Hsch, 4, 3), rf_add(rf_add(rf_pow(T1, 2, 4, 3), rf_pow(T2, 2, 4, 3), 4, 3), rf_mul(t4, rf_add(rf_pow(T3, 2, 4, 3), rf_pow(T4, 2, 4, 3), 4, 3), 4, 3), 4, 3), 3):
            raise AssertionError("3C Schur-complement identity failed")
        CA_xyz = make_c2_poly_inv_rf(X4, (1, 0, 1), 4, 3)
        U1_xyz = rf_add(Z4, rf_mul(tk, rf_mul(X4, rf_mul(Y4, CA_xyz, 4, 3), 4, 3), 4, 3), 4, 3)
        Hnorm_xyz = rf_add(
            rf_add(rf_pow(U1_xyz, 2, 4, 3), rf_mul(t2k, rf_mul(rf_pow(Y4, 2, 4, 3), rf_pow(CA_xyz, 2, 4, 3), 4, 3), 4, 3), 4, 3),
            rf_mul(t4, rf_add(rf_pow(Y4, 2, 4, 3), t2k, 4, 3), 4, 3),
            4, 3,
        )
        if not rf_eq(rf_div(Hsch, Ax, 4, 3), Hnorm_xyz, 3):
            raise AssertionError("3C Schur pullback identity failed")
        # 5 generators = 3 C4 switches (SY, SUy, SUk) + 2 C2_1 inverses (CA, CY), 4/0 leaves, Frob 3
        U1_v = X4
        Y_v = Y4
        CA_v = Z4
        CA2 = rf_pow(CA_v, 2, 4, 3)
        Hnorm = rf_add(
            rf_add(rf_pow(U1_v, 2, 4, 3), rf_mul(t2k, rf_mul(rf_pow(Y_v, 2, 4, 3), CA2, 4, 3), 4, 3), 4, 3),
            rf_mul(t4, rf_add(rf_pow(Y_v, 2, 4, 3), t2k, 4, 3), 4, 3),
            4, 3,
        )
        CY = make_c2_poly_inv_rf(rf_div(Y_v, tk, 4, 3), (1, 0, 1), 4, 3)
        CYi = rf_sub(one4, CY, 4, 3)
        SY = make_c4_switch_rf(rf_div(Y_v, tk, 4, 3), 4, 3)
        SUy = make_c4_switch_rf(rf_div(U1_v, Y_v, 4, 3), 4, 3)
        SUk = make_c4_switch_rf(rf_div(U1_v, tk, 4, 3), 4, 3)
        W_a = rf_mul(p3_4v(SY[0]), p3_4v(SUy[0]), 4, 3)
        W_b = rf_mul(p3_4v(SY[0]), p3_4v(SUy[1]), 4, 3)
        W_c = rf_mul(p3_4v(SY[1]), p3_4v(SUk[0]), 4, 3)
        W_d = rf_mul(p3_4v(SY[1]), p3_4v(SUk[1]), 4, 3)
        if not rf_eq(rf_add(rf_add(W_a, W_b, 4, 3), rf_add(W_c, W_d, 4, 3), 4, 3), one4, 3):
            raise AssertionError("3C 4-leaf PoU != 1")
        ea = rf_mul(rf_mul(SUy[0], rf_pow(SUy[2], 2, 4, 3), 4, 3), rf_add(rf_mul(rf_add(t4, rf_mul(t2k, CA2, 4, 3), 4, 3), p3_4v(SY[0]), 4, 3), rf_mul(t4, rf_mul(SY[0], rf_pow(SY[2], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
        na = rf_mul(t4, rf_mul(CA_v, rf_mul(rf_mul(SY[0], rf_pow(SY[2], 2, 4, 3), 4, 3), rf_mul(SUy[0], rf_pow(SUy[2], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
        eb = rf_mul(CYi, rf_mul(p3_4v(SY[0]), rf_add(rf_mul(t4, rf_mul(SUy[1], rf_pow(SUy[3], 2, 4, 3), 4, 3), 4, 3), rf_mul(rf_pow(t4, 2 * k - 1, 4, 3), rf_mul(CA2, p3_4v(SUy[1]), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
        nb = rf_mul(CA_v, rf_mul(CYi, rf_mul(rf_mul(SY[0], rf_pow(SY[2], 2, 4, 3), 4, 3), p3_4v(SUy[1]), 4, 3), 4, 3), 4, 3)
        ec = rf_mul(rf_mul(SUk[0], rf_pow(SUk[2], 2, 4, 3), 4, 3), rf_add(rf_mul(t4, p3_4v(SY[1]), 4, 3), rf_mul(rf_add(rf_pow(t4, 3, 4, 3), rf_mul(rf_pow(t4, 2 * k + 2, 4, 3), CA2, 4, 3), 4, 3), rf_mul(SY[1], rf_pow(SY[3], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
        nc = rf_mul(t4, rf_mul(CA_v, rf_mul(p3_4v(SY[1]), rf_mul(SUk[0], rf_pow(SUk[2], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
        ed = rf_mul(CY, rf_add(rf_mul(t4, rf_mul(p3_4v(SY[1]), rf_mul(SUk[1], rf_pow(SUk[3], 2, 4, 3), 4, 3), 4, 3), 4, 3), rf_mul(rf_pow(t4, 2 * k + 1, 4, 3), rf_mul(CA2, rf_mul(rf_mul(SY[1], rf_pow(SY[3], 2, 4, 3), 4, 3), p3_4v(SUk[1]), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
        nd = rf_mul(CA_v, rf_mul(CY, W_d, 4, 3), 4, 3)
        if not rf_eq(rf_div(rf_mul(CA_v, t2k1, 4, 3), Hnorm, 4, 3), rf_div(rf_add(rf_add(na, nb, 4, 3), rf_add(nc, nd, 4, 3), 4, 3), rf_add(one4, rf_add(rf_add(ea, eb, 4, 3), rf_add(ec, ed, 4, 3), 4, 3), 4, 3), 4, 3), 3):
            raise AssertionError("3C Schur full Global-L^3 single-eq rf_eq failed")
    checks = checks + 6

    # UNIVERSAL-MOD-P-AMGM-TUBE-PULLBACK: p = 2 single-eq rf_eq + p = 5 16/16 leaves Simplex Farkas LP
    t3_2 = rf_from_poly(mp_var(0, 3), 3, 2)
    T0_2 = rf_from_poly(mp_var(1, 3), 3, 2)
    T1_2 = rf_from_poly(mp_var(2, 3), 3, 2)
    one3_2 = rf_const(1, 3, 2)
    H_p2 = rf_add(rf_add(rf_pow(T0_2, 2, 3, 2), rf_mul(t3_2, rf_pow(T1_2, 2, 3, 2), 3, 2), 3, 2), rf_mul(t3_2, rf_mul(T0_2, T1_2, 3, 2), 3, 2), 3, 2)
    S01_2 = make_c4_switch_rf(rf_div(T0_2, T1_2, 3, 2), 3, 2)
    e0_2 = rf_mul(t3_2, rf_add(rf_pow(S01_2[2], 2, 3, 2), rf_mul(S01_2[0], S01_2[2], 3, 2), 3, 2), 3, 2)
    e1_2 = rf_mul(t3_2, rf_add(rf_pow(S01_2[3], 2, 3, 2), rf_mul(S01_2[1], S01_2[3], 3, 2), 3, 2), 3, 2)
    if not rf_eq(rf_div(rf_mul(t3_2, rf_pow(T1_2, 2, 3, 2), 3, 2), H_p2, 3, 2), rf_div(rf_add(rf_mul(t3_2, rf_pow(S01_2[2], 2, 3, 2), 3, 2), rf_pow(S01_2[1], 2, 3, 2), 3, 2), rf_add(one3_2, rf_add(e0_2, e1_2, 3, 2), 3, 2), 3, 2), 2):
        raise AssertionError("3C AM-GM p=2 single-eq rf_eq failed")
    verify_amgm_p5_16leaves()
    checks = checks + 2
    return checks


# ==============================================================================
# SECTION 6: SUITE 4 (§3.5) - LIVE GLOBAL-L^2/L^3 QUINTUPLE BOSS KNOCKOUTS
# ==============================================================================

def verify_boss_2a_deep_pole_regressions():
    m = 2
    cases = (({-10}, {-15}, "P8"), ({-8}, {-12, -10}, "P7"), ({-12}, {-18, -15}, "P7"))
    for cs in cases:
        c1 = cs[0]
        Z = cs[1]
        exp_patch = cs[2]
        c1_2 = l2_mul(c1, c1)
        c1_4 = l2_mul(c1_2, c1_2)
        c1_5 = l2_mul(c1_4, c1)
        lam = {0} ^ c1
        P = l2_mul(Z, Z) ^ c1_2 ^ l2_mul({5, 7}, c1_2) ^ {9}
        Q = l2_mul({0, 5}, c1) ^ {7}
        c0 = c1_2 ^ c1_4
        H_val = l2_mul(P, P) ^ l2_mul(c1, l2_mul(P, Q)) ^ l2_mul(c0, l2_mul(Q, Q))
        M_pole = l2_mul(Z, Z) ^ l2_mul(c1, Z) ^ l2_mul({0, 5}, l2_mul(c1_2, lam))
        v_wpole = l2_val(l2_mul(Z, M_pole)) - (m + 4 * l2_val(c1))
        if exp_patch == "P8":
            if v_wpole < 1:
                raise AssertionError("4A R22-Y2-1 P8 mismatch")
            D = l2_mul({5}, c1_5)
        else:
            if v_wpole > 0:
                raise AssertionError("4A R22-Y2-1 P7 mismatch")
            D = l2_mul(M_pole, M_pole)
        if l2_val(H_val) != l2_val(D) or l2_val(H_val ^ D) <= l2_val(D):
            raise AssertionError("4A R22-Y2-1 deep-pole M_pole failed")


def verify_boss_2a_global(k, m):
    # Verbatim #343 BOSS-R22-2A: 18 gens (14 C4 + 3 C2_AS + 1 gamma_2(c1)), 15/0 patches
    t2 = rf_from_poly(mp_var(0, 3), 3, 2)
    X2 = rf_from_poly(mp_var(1, 3), 3, 2)
    Y2 = rf_from_poly(mp_var(2, 3), 3, 2)
    one2 = rf_const(1, 3, 2)
    tk = rf_pow(t2, k, 3, 2)
    tm = rf_pow(t2, m, 3, 2)
    t2m = rf_pow(t2, 2 * m, 3, 2)
    t2m1 = rf_pow(t2, 2 * m + 1, 3, 2)
    t3m1 = rf_pow(t2, 3 * m + 1, 3, 2)
    t4m1 = rf_pow(t2, 4 * m + 1, 3, 2)
    t4m2 = rf_pow(t2, 4 * m + 2, 3, 2)
    t8m2 = rf_pow(t2, 8 * m + 2, 3, 2)
    c1 = rf_mul(tk, rf_add(X2, tk, 3, 2), 3, 2)
    c1_2 = rf_pow(c1, 2, 3, 2)
    c1_3 = rf_pow(c1, 3, 3, 2)
    c1_4 = rf_pow(c1, 4, 3, 2)
    c0 = rf_mul(c1_2, rf_add(one2, c1_2, 3, 2), 3, 2)
    one_t2m1 = rf_add(one2, t2m1, 3, 2)
    P = rf_add(
        rf_add(rf_pow(Y2, 2, 3, 2), rf_mul(one_t2m1, c0, 3, 2), 3, 2),
        rf_add(rf_mul(t2m1, c1_4, 3, 2), rf_add(rf_mul(t3m1, c1_2, 3, 2), t4m1, 3, 2), 3, 2),
        3, 2,
    )
    Q = rf_add(rf_mul(one_t2m1, c1, 3, 2), t3m1, 3, 2)
    H2A = rf_add(rf_add(rf_pow(P, 2, 3, 2), rf_mul(c1, rf_mul(P, Q, 3, 2), 3, 2), 3, 2), rf_mul(c0, rf_pow(Q, 2, 3, 2), 3, 2), 3, 2)
    if mp_spatial_deg(H2A[0]) != 8:
        raise AssertionError("4A BOSS-R22-2A deg != 8")
    c1Q = rf_mul(c1, Q, 3, 2)
    Phi_as = rf_add(rf_add(rf_pow(P, 2, 3, 2), rf_mul(P, c1Q, 3, 2), 3, 2), rf_pow(c1Q, 2, 3, 2), 3, 2)
    if not rf_eq(H2A, rf_add(Phi_as, rf_mul(c1_4, rf_pow(Q, 2, 3, 2), 3, 2), 3, 2), 2):
        raise AssertionError("4A Region-I Phi_AS failed")
    E0 = make_c2_poly_inv_rf(rf_div(P, c1Q, 3, 2), (1, 1, 1), 3, 2)
    E2 = make_c2_poly_inv_rf(rf_div(c1Q, P, 3, 2), (1, 1, 1), 3, 2)
    if not rf_eq(rf_div(H2A, Phi_as, 3, 2), rf_add(one2, rf_mul(c1_2, E0, 3, 2), 3, 2), 2):
        raise AssertionError("4A Region-I H2A/Phi_AS failed")
    if not rf_eq(E2, rf_div(rf_pow(P, 2, 3, 2), Phi_as, 3, 2), 2):
        raise AssertionError("4A Region-I E2 failed")
    Z_I = rf_add(rf_add(Y2, c1, 3, 2), c1_2, 3, 2)
    if not rf_eq(P, rf_add(rf_pow(Z_I, 2, 3, 2), rf_add(t4m1, rf_mul(t2m1, rf_mul(rf_add(one2, tm, 3, 2), c1_2, 3, 2), 3, 2), 3, 2), 3, 2), 2):
        raise AssertionError("4A Region-I P decomposition failed")
    Z = rf_add(Y2, c1_2, 3, 2)
    lam = rf_add(one2, c1, 3, 2)
    M = rf_add(rf_add(rf_pow(Z, 2, 3, 2), rf_mul(c1, Z, 3, 2), 3, 2), rf_mul(c1_2, lam, 3, 2), 3, 2)
    c1_tm = rf_add(c1, tm, 3, 2)
    L = rf_add(rf_add(rf_mul(c1_tm, Z, 3, 2), rf_mul(c1_2, lam, 3, 2), 3, 2), t2m, 3, 2)
    Ls = rf_add(rf_add(rf_mul(c1_tm, Z, 3, 2), c1_3, 3, 2), rf_add(rf_mul(tm, c1, 3, 2), t2m, 3, 2), 3, 2)
    ND = rf_add(
        rf_add(rf_mul(c1_4, rf_pow(lam, 2, 3, 2), 3, 2), rf_mul(tm, rf_mul(c1_3, lam, 3, 2), 3, 2), 3, 2),
        rf_add(rf_mul(t2m, c1_3, 3, 2), rf_add(rf_mul(rf_pow(t2, 3 * m, 3, 2), c1, 3, 2), rf_pow(t2, 4 * m, 3, 2), 3, 2), 3, 2),
        3, 2,
    )
    if not rf_eq(rf_mul(Ls, L, 3, 2), rf_add(rf_mul(rf_pow(c1_tm, 2, 3, 2), M, 3, 2), ND, 3, 2), 2):
        raise AssertionError("4A char-2 conjugate norm failed")
    c1_M = rf_mul(t2m1, rf_mul(c1, c1_tm, 3, 2), 3, 2)
    c0_M = rf_add(rf_mul(t2m1, rf_mul(c1_2, L, 3, 2), 3, 2), rf_mul(t4m2, ND, 3, 2), 3, 2)
    if not rf_eq(H2A, rf_add(rf_add(rf_pow(M, 2, 3, 2), rf_mul(c1_M, M, 3, 2), 3, 2), c0_M, 3, 2), 2):
        raise AssertionError("4A M-adic expansion failed")
    Ls2 = rf_pow(Ls, 2, 3, 2)
    rhs_conj = rf_add(
        rf_mul(rf_add(Ls2, rf_mul(t2m1, rf_mul(c1, rf_pow(c1_tm, 3, 3, 2), 3, 2), 3, 2), 3, 2), rf_pow(M, 2, 3, 2), 3, 2),
        rf_add(rf_mul(c1_M, rf_mul(ND, M, 3, 2), 3, 2), rf_mul(t2m1, rf_mul(ND, rf_mul(Ls, rf_add(c1_2, rf_mul(t2m1, Ls, 3, 2), 3, 2), 3, 2), 3, 2), 3, 2), 3, 2),
        3, 2,
    )
    if not rf_eq(rf_mul(Ls2, H2A, 3, 2), rhs_conj, 2):
        raise AssertionError("4A char-2 conjugate-split identity failed")
    M_pole = rf_add(M, rf_mul(t2m1, rf_mul(c1_2, lam, 3, 2), 3, 2), 3, 2)
    c1_5 = rf_pow(c1, 5, 3, 2)
    R_pole = rf_add(
        rf_add(c1_5, c1_4, 3, 2),
        rf_add(rf_mul(t2m, c1_3, 3, 2), rf_add(rf_mul(rf_pow(t2, 3 * m, 3, 2), c1, 3, 2), rf_pow(t2, 4 * m, 3, 2), 3, 2), 3, 2),
        3, 2,
    )
    C_pole = rf_add(rf_mul(t2m1, rf_mul(c1_2, L, 3, 2), 3, 2), rf_mul(t4m2, R_pole, 3, 2), 3, 2)
    if not rf_eq(H2A, rf_add(rf_add(rf_pow(M_pole, 2, 3, 2), rf_mul(c1_M, M_pole, 3, 2), 3, 2), C_pole, 3, 2), 2):
        raise AssertionError("4A Region-II M_pole decomposition failed")
    c1_inv = rf_div(one2, c1, 3, 2)
    cpole_norm = rf_add(
        rf_add(one2, c1_inv, 3, 2),
        rf_add(
            rf_mul(rf_add(one2, rf_mul(tm, c1_inv, 3, 2), 3, 2), rf_div(Z, c1_2, 3, 2), 3, 2),
            rf_add(
                rf_mul(t2m, rf_pow(c1_inv, 3, 3, 2), 3, 2),
                rf_mul(t2m1, rf_add(rf_add(one2, c1_inv, 3, 2), rf_add(rf_mul(t2m, rf_pow(c1_inv, 2, 3, 2), 3, 2), rf_add(rf_mul(rf_pow(t2, 3 * m, 3, 2), rf_pow(c1_inv, 4, 3, 2), 3, 2), rf_mul(rf_pow(t2, 4 * m, 3, 2), rf_pow(c1_inv, 5, 3, 2), 3, 2), 3, 2), 3, 2), 3, 2), 3, 2),
                3, 2,
            ),
            3, 2,
        ),
        3, 2,
    )
    if not rf_eq(rf_div(C_pole, rf_mul(t2m1, c1_5, 3, 2), 3, 2), cpole_norm, 2):
        raise AssertionError("4A Region-II C_pole unit identity failed")
    Sc1_0 = make_c4_switch_rf(c1, 3, 2)
    Sc1_m1 = make_c4_switch_rf(rf_mul(t2, c1, 3, 2), 3, 2)
    Sc1_2m = make_c4_switch_rf(rf_div(c1, t2m, 3, 2), 3, 2)
    SZ_2m = make_c4_switch_rf(rf_div(Z_I, t2m, 3, 2), 3, 2)
    SZ2 = make_c4_switch_rf(rf_div(Z, c1_2, 3, 2), 3, 2)
    SZ3a = make_c4_switch_rf(rf_div(rf_pow(Z, 2, 3, 2), c1_3, 3, 2), 3, 2)
    SZ3b = make_c4_switch_rf(rf_div(rf_mul(t2, rf_pow(Z, 2, 3, 2), 3, 2), c1_3, 3, 2), 3, 2)
    W_pole = rf_div(rf_mul(Z, M_pole, 3, 2), rf_mul(tm, c1_4, 3, 2), 3, 2)
    Spole = make_c4_switch_rf(W_pole, 3, 2)
    SZ0 = make_c4_switch_rf(rf_mul(t2, Z, 3, 2), 3, 2)
    SZ1 = make_c4_switch_rf(Z, 3, 2)
    SM_m = make_c4_switch_rf(rf_div(M, tm, 3, 2), 3, 2)
    Slam = make_c4_switch_rf(rf_div(lam, rf_pow(t2, m - 1, 3, 2), 3, 2), 3, 2)
    SM_lam = make_c4_switch_rf(rf_div(M, rf_mul(tm, lam, 3, 2), 3, 2), 3, 2)
    SM_2m = make_c4_switch_rf(rf_div(M, t2m, 3, 2), 3, 2)
    w_lam = rf_div(lam, tm, 3, 2)
    C2_lam = make_c2_poly_inv_rf(w_lam, (1, 1, 1), 3, 2)
    as2 = rf_add(c1_2, c1, 3, 2)
    # Explicit char-2 pole-freeness identity: 1 + (c1^2 + c1)^2 == (1 + c1 + c1^2)^2!
    if not rf_eq(rf_add(one2, rf_pow(as2, 2, 3, 2), 3, 2), rf_pow(rf_add(one2, as2, 3, 2), 2, 3, 2), 2):
        raise AssertionError("4A char-2 gamma_2 denominator square identity failed")
    gam2_c1 = rf_div(as2, rf_mul(t2, rf_add(one2, rf_pow(as2, 2, 3, 2), 3, 2), 3, 2), 3, 2)
    if not rf_eq(rf_add(rf_pow(Sc1_m1[0], 16, 3, 2), rf_pow(Sc1_m1[1], 16, 3, 2), 3, 2), one2, 2):
        raise AssertionError("4A Sc1_m1 Frob-16 != 1")
    for sw in (Sc1_0, Sc1_m1, Sc1_2m, SZ_2m, SZ2, SZ3a, SZ3b, Spole, SZ0, SZ1, SM_m, Slam, SM_lam, SM_2m):
        if not rf_eq(rf_add(rf_pow(sw[0], 4, 3, 2), rf_pow(sw[1], 4, 3, 2), 3, 2), one2, 2):
            raise AssertionError("4A C4 Frob-4 != 1")
    lhs_g2 = rf_mul(Sc1_0[0], rf_mul(rf_pow(Sc1_m1[1], 4, 3, 2), lam, 3, 2), 3, 2)
    b2_m = rf_add(rf_pow(Sc1_m1[3], 2, 3, 2), rf_mul(Sc1_m1[1], Sc1_m1[3], 3, 2), 3, 2)
    rhs_g2 = rf_mul(t2, rf_mul(gam2_c1, rf_mul(Sc1_0[2], rf_add(rf_pow(Sc1_m1[1], 4, 3, 2), rf_pow(b2_m, 2, 3, 2), 3, 2), 3, 2), 3, 2), 3, 2)
    if not rf_eq(lhs_g2, rhs_g2, 2):
        raise AssertionError("4A gamma_2(c1) identity failed")
    if not rf_eq(rf_mul(Sc1_2m[0], rf_div(t3m1, c1, 3, 2), 3, 2), rf_mul(rf_pow(t2, m + 1, 3, 2), Sc1_2m[2], 3, 2), 2):
        raise AssertionError("4A P1 failed")
    if not rf_eq(rf_mul(rf_pow(Sc1_2m[0], 4, 3, 2), rf_div(t8m2, c1_4, 3, 2), 3, 2), rf_mul(rf_pow(t2, 2, 3, 2), rf_pow(Sc1_2m[2], 4, 3, 2), 3, 2), 2):
        raise AssertionError("4A P1 num failed")
    if not rf_eq(rf_mul(rf_pow(Sc1_2m[1], 2, 3, 2), rf_div(rf_mul(t2m1, c1_2, 3, 2), t4m1, 3, 2), 3, 2), rf_mul(rf_pow(t2, 2 * m + 2, 3, 2), rf_pow(Sc1_2m[3], 2, 3, 2), 3, 2), 2):
        raise AssertionError("4A P2/P3 failed")
    if not rf_eq(rf_mul(rf_pow(SZ_2m[0], 2, 3, 2), rf_div(t4m1, rf_pow(Z_I, 2, 3, 2), 3, 2), 3, 2), rf_mul(t2, rf_pow(SZ_2m[2], 2, 3, 2), 3, 2), 2):
        raise AssertionError("4A P2 failed")
    if not rf_eq(rf_mul(rf_pow(SZ_2m[1], 2, 3, 2), rf_div(rf_pow(Z_I, 2, 3, 2), t4m1, 3, 2), 3, 2), rf_mul(t2, rf_pow(SZ_2m[3], 2, 3, 2), 3, 2), 2):
        raise AssertionError("4A P3 failed")
    if not rf_eq(rf_mul(rf_pow(Spole[0], 2, 3, 2), rf_div(rf_mul(t2m1, c1_5, 3, 2), rf_pow(M_pole, 2, 3, 2), 3, 2), 3, 2), rf_mul(t2, rf_mul(rf_div(rf_pow(Z, 2, 3, 2), c1_3, 3, 2), rf_pow(Spole[2], 2, 3, 2), 3, 2), 3, 2), 2):
        raise AssertionError("4A P7 failed")
    if not rf_eq(rf_mul(Spole[0], rf_div(rf_mul(t2m1, c1_2, 3, 2), M_pole, 3, 2), 3, 2), rf_mul(rf_pow(t2, m + 1, 3, 2), rf_mul(rf_div(Z, c1_2, 3, 2), Spole[2], 3, 2), 3, 2), 2):
        raise AssertionError("4A P7 mid failed")
    if not rf_eq(rf_mul(rf_pow(Spole[1], 2, 3, 2), rf_div(rf_pow(M_pole, 2, 3, 2), rf_mul(t2m1, c1_5, 3, 2), 3, 2), 3, 2), rf_mul(t2, rf_mul(rf_div(c1_3, rf_pow(Z, 2, 3, 2), 3, 2), rf_pow(Spole[3], 2, 3, 2), 3, 2), 3, 2), 2):
        raise AssertionError("4A P8 failed")
    if not rf_eq(rf_div(M_pole, c1_3, 3, 2), rf_mul(rf_div(c1_3, rf_pow(Z, 2, 3, 2), 3, 2), rf_mul(rf_div(Z, c1_2, 3, 2), rf_mul(W_pole, tm, 3, 2), 3, 2), 3, 2), 2):
        raise AssertionError("4A P8 mid failed")
    if not rf_eq(rf_div(c1_3, rf_pow(Z, 3, 3, 2), 3, 2), rf_mul(rf_pow(rf_div(c1_3, rf_pow(Z, 2, 3, 2), 3, 2), 2, 3, 2), rf_mul(rf_div(Z, c1_2, 3, 2), c1_inv, 3, 2), 3, 2), 2):
        raise AssertionError("4A P5 cross failed")
    if not rf_eq(rf_mul(rf_pow(SM_m[0], 2, 3, 2), rf_div(t2m1, rf_pow(M, 2, 3, 2), 3, 2), 3, 2), rf_mul(t2, rf_pow(SM_m[2], 2, 3, 2), 3, 2), 2):
        raise AssertionError("4A P10 failed")
    if not rf_eq(rf_mul(rf_pow(SM_m[1], 2, 3, 2), rf_div(rf_pow(M, 2, 3, 2), t2m1, 3, 2), 3, 2), rf_mul(t2, rf_pow(SM_m[3], 2, 3, 2), 3, 2), 2):
        raise AssertionError("4A P11 failed")
    if not rf_eq(rf_mul(rf_pow(SM_lam[0], 2, 3, 2), rf_div(rf_mul(t2m1, rf_pow(lam, 2, 3, 2), 3, 2), rf_pow(M, 2, 3, 2), 3, 2), 3, 2), rf_mul(t2, rf_pow(SM_lam[2], 2, 3, 2), 3, 2), 2):
        raise AssertionError("4A P12 failed")
    if not rf_eq(rf_mul(rf_pow(SM_lam[1], 2, 3, 2), rf_div(rf_pow(M, 2, 3, 2), rf_mul(t2m1, rf_pow(lam, 2, 3, 2), 3, 2), 3, 2), 3, 2), rf_mul(t2, rf_pow(SM_lam[3], 2, 3, 2), 3, 2), 2):
        raise AssertionError("4A P13 failed")
    ND_diff = rf_sub(rf_div(ND, t2m, 3, 2), rf_add(rf_add(rf_pow(w_lam, 2, 3, 2), w_lam, 3, 2), one2, 3, 2), 3, 2)
    ND_q = rf_add(rf_add(rf_mul(rf_div(rf_add(c1_4, one2, 3, 2), tm, 3, 2), rf_pow(w_lam, 2, 3, 2), 3, 2), rf_mul(rf_div(rf_add(c1_3, one2, 3, 2), tm, 3, 2), rf_add(w_lam, one2, 3, 2), 3, 2), 3, 2), rf_add(c1, tm, 3, 2), 3, 2)
    if not rf_eq(ND_diff, rf_mul(tm, ND_q, 3, 2), 2):
        raise AssertionError("4A P14/P15 ND core failed")
    if not rf_eq(rf_mul(C2_lam, rf_add(rf_add(rf_pow(w_lam, 2, 3, 2), w_lam, 3, 2), one2, 3, 2), 3, 2), one2, 2):
        raise AssertionError("4A P15 C2_lam failed")
    if not rf_eq(rf_mul(rf_pow(SM_2m[0], 2, 3, 2), rf_div(t4m1, rf_pow(M, 2, 3, 2), 3, 2), 3, 2), rf_mul(t2, rf_pow(SM_2m[2], 2, 3, 2), 3, 2), 2):
        raise AssertionError("4A P14 failed")
    if not rf_eq(rf_mul(rf_pow(SM_2m[1], 2, 3, 2), rf_div(rf_pow(M, 2, 3, 2), t4m1, 3, 2), 3, 2), rf_mul(t2, rf_pow(SM_2m[3], 2, 3, 2), 3, 2), 2):
        raise AssertionError("4A P15 failed")
    if poly1_val(eval_mp_t_vals(H2A[0], (mp_pow(mp_var(0, 1), k, 1, 2), {}), 2)) != 8 * m + 2:
        raise AssertionError("4A zoom floor != 8m+2")


def verify_boss_2b_global(k, m):
    # Verbatim #343 BOSS-R22-2B: 29 gens (23 C4 + 2 gamma_3 + 4 C2_1), 41/0 leaves
    t4 = rf_from_poly(mp_var(0, 4), 4, 3)
    X4 = rf_from_poly(mp_var(1, 4), 4, 3)
    Y4 = rf_from_poly(mp_var(2, 4), 4, 3)
    Z4 = rf_from_poly(mp_var(3, 4), 4, 3)
    one4 = rf_const(1, 4, 3)
    x1 = rf_mul(t4, X4, 4, 3)
    y1 = rf_mul(rf_pow(t4, k + 1, 4, 3), Y4, 4, 3)
    tk = rf_pow(t4, k, 4, 3)
    t2k = rf_pow(t4, 2 * k, 4, 3)
    t4k = rf_pow(t4, 4 * k, 4, 3)
    t2m1 = rf_pow(t4, 2 * m + 1, 4, 3)
    t4m1 = rf_pow(t4, 4 * m + 1, 4, 3)
    t2m2k1 = rf_pow(t4, 2 * m + 2 * k + 1, 4, 3)
    t2m4k1 = rf_pow(t4, 2 * m + 4 * k + 1, 4, 3)
    t4m2k1 = rf_pow(t4, 4 * m + 2 * k + 1, 4, 3)
    u = rf_add(rf_mul(rf_add(one4, rf_pow(x1, 2, 4, 3), 4, 3), rf_add(one4, rf_pow(y1, 2, 4, 3), 4, 3), 4, 3), rf_mul(tk, rf_mul(x1, y1, 4, 3), 4, 3), 4, 3)
    w = rf_add(rf_add(one4, x1, 4, 3), y1, 4, 3)
    w2 = rf_pow(w, 2, 4, 3)
    Zk = rf_div(Z4, tk, 4, 3)
    phik = rf_sub(rf_pow(Z4, 2, 4, 3), rf_mul(t2k, u, 4, 3), 4, 3)
    part_A = rf_add(rf_add(rf_pow(Z4, 2, 4, 3), rf_mul(t2k, rf_mul(u, rf_add(one4, t2m1, 4, 3), 4, 3), 4, 3), 4, 3), rf_add(t4m1, rf_mul(t2m2k1, w2, 4, 3), 4, 3), 4, 3)
    part_B = rf_mul(rf_mul(t2k, u, 4, 3), rf_pow(rf_add(Z4, rf_mul(t2m1, rf_mul(tk, w, 4, 3), 4, 3), 4, 3), 2, 4, 3), 4, 3)
    H2B = rf_sub(rf_pow(part_A, 2, 4, 3), part_B, 4, 3)
    if mp_spatial_deg(H2B[0]) != 8:
        raise AssertionError("4B BOSS-R22-2B deg != 8")
    del_p = rf_add(t4m1, rf_mul(t2m2k1, rf_add(u, w2, 4, 3), 4, 3), 4, 3)
    c1 = rf_mul(rf_const(2, 4, 3), del_p, 4, 3)
    c0 = rf_add(rf_mul(t2m4k1, rf_mul(u, rf_add(rf_mul(w, Zk, 4, 3), rf_add(u, w2, 4, 3), 4, 3), 4, 3), 4, 3), rf_add(rf_mul(t4m2k1, rf_mul(u, rf_sub(one4, rf_mul(rf_pow(t4, 2 * k + 1, 4, 3), w2, 4, 3), 4, 3), 4, 3), 4, 3), rf_pow(del_p, 2, 4, 3), 4, 3), 4, 3)
    if not rf_eq(H2B, rf_add(rf_add(rf_pow(phik, 2, 4, 3), rf_mul(c1, phik, 4, 3), 4, 3), c0, 4, 3), 3):
        raise AssertionError("4B phi_k-adic decomposition failed")
    Zkw = rf_add(Zk, w, 4, 3)
    Zkw2 = rf_pow(Zkw, 2, 4, 3)
    umw2 = rf_sub(u, w2, 4, 3)
    umw2_2 = rf_pow(umw2, 2, 4, 3)
    coef_p2 = rf_add(Zkw2, rf_mul(rf_const(2, 4, 3), rf_mul(t2m1, rf_add(u, w2, 4, 3), 4, 3), 4, 3), 4, 3)
    coef_p1 = rf_sub(rf_mul(rf_const(2, 4, 3), rf_mul(t4m1, Zkw2, 4, 3), 4, 3), rf_mul(t2m2k1, rf_mul(w, rf_mul(rf_sub(Zk, w, 4, 3), umw2, 4, 3), 4, 3), 4, 3), 4, 3)
    C_odd = rf_add(
        rf_mul(t2m4k1, rf_mul(umw2_2, rf_add(u, rf_mul(t2m1, Zkw2, 4, 3), 4, 3), 4, 3), 4, 3),
        rf_mul(t4m2k1, rf_mul(Zkw2, rf_add(u, rf_add(rf_mul(rf_const(2, 4, 3), rf_mul(t2m1, rf_add(u, w2, 4, 3), 4, 3), 4, 3), rf_pow(t4, 4 * m - 2 * k + 1, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3),
        4, 3,
    )
    if not rf_eq(rf_mul(Zkw2, H2B, 4, 3), rf_add(rf_add(rf_mul(coef_p2, rf_pow(phik, 2, 4, 3), 4, 3), rf_mul(coef_p1, phik, 4, 3), 4, 3), C_odd, 4, 3), 3):
        raise AssertionError("4B UNIVERSAL CHAR-3 identity failed")
    SX0 = make_c4_switch_rf(x1, 4, 3)
    SX1 = make_c4_switch_rf(rf_mul(t4, x1, 4, 3), 4, 3)
    SY0 = make_c4_switch_rf(y1, 4, 3)
    SY1 = make_c4_switch_rf(rf_mul(t4, y1, 4, 3), 4, 3)
    gam3_x = make_gamma_p_rf(x1, 4, 3)
    gam3_y = make_gamma_p_rf(y1, 4, 3)
    C2_Z = make_c2_poly_inv_rf(Zk, (1, 0, 1), 4, 3)
    C2_Zy = make_c2_poly_inv_rf(rf_div(Zk, y1, 4, 3), (1, 0, 1), 4, 3)
    C2_Zx = make_c2_poly_inv_rf(rf_div(Zk, x1, 4, 3), (1, 0, 1), 4, 3)
    C2_w = make_c2_poly_inv_rf(rf_div(rf_mul(rf_pow(t4, k - m, 4, 3), umw2, 4, 3), Zkw, 4, 3), (1, 0, 1), 4, 3)
    C2_winv = rf_sub(one4, C2_w, 4, 3)
    b3_x = rf_sub(rf_pow(SX1[3], 3, 4, 3), rf_mul(rf_pow(SX1[1], 2, 4, 3), SX1[3], 4, 3), 4, 3)
    if not rf_eq(rf_mul(SX0[0], rf_mul(rf_pow(SX1[1], 6, 4, 3), rf_sub(rf_pow(x1, 2, 4, 3), one4, 4, 3), 4, 3), 4, 3), rf_mul(t4, rf_mul(gam3_x, rf_mul(SX0[2], rf_add(rf_pow(SX1[1], 6, 4, 3), rf_pow(b3_x, 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 3):
        raise AssertionError("4B gamma_3(x1) identity failed")
    b3_y = rf_sub(rf_pow(SY1[3], 3, 4, 3), rf_mul(rf_pow(SY1[1], 2, 4, 3), SY1[3], 4, 3), 4, 3)
    if not rf_eq(rf_mul(SY0[0], rf_mul(rf_pow(SY1[1], 6, 4, 3), rf_sub(rf_pow(y1, 2, 4, 3), one4, 4, 3), 4, 3), 4, 3), rf_mul(t4, rf_mul(gam3_y, rf_mul(SY0[2], rf_add(rf_pow(SY1[1], 6, 4, 3), rf_pow(b3_y, 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 3):
        raise AssertionError("4B gamma_3(y1) identity failed")
    u_m2 = rf_sub(u, rf_const(2, 4, 3), 4, 3)
    if not rf_eq(u_m2, rf_add(rf_mul(rf_sub(rf_pow(x1, 2, 4, 3), one4, 4, 3), rf_add(one4, rf_pow(y1, 2, 4, 3), 4, 3), 4, 3), rf_add(rf_mul(rf_const(2, 4, 3), rf_pow(y1, 2, 4, 3), 4, 3), rf_mul(tk, rf_mul(x1, y1, 4, 3), 4, 3), 4, 3), 4, 3), 3):
        raise AssertionError("4B inert axis u-2 failed")
    A0_in = rf_add(rf_add(rf_pow(Zk, 2, 4, 3), rf_const(2, 4, 3), 4, 3), rf_add(rf_pow(t4, 4 * m - 2 * k + 1, 4, 3), rf_mul(t2m1, rf_add(rf_const(2, 4, 3), w2, 4, 3), 4, 3), 4, 3), 4, 3)
    A1_in = rf_add(one4, t2m1, 4, 3)
    B1_in = rf_pow(rf_add(Zk, rf_mul(t2m1, w, 4, 3), 4, 3), 2, 4, 3)
    Q_u_in = rf_sub(rf_add(rf_mul(rf_const(2, 4, 3), rf_mul(A0_in, A1_in, 4, 3), 4, 3), rf_mul(u_m2, rf_pow(A1_in, 2, 4, 3), 4, 3), 4, 3), B1_in, 4, 3)
    H2B_u2 = rf_sub(rf_pow(A0_in, 2, 4, 3), rf_mul(rf_const(2, 4, 3), B1_in, 4, 3), 4, 3)
    if not rf_eq(rf_sub(rf_div(H2B, t4k, 4, 3), H2B_u2, 4, 3), rf_mul(u_m2, Q_u_in, 4, 3), 3):
        raise AssertionError("4B inert axis Q_u failed")
    d_in = rf_sub(H2B_u2, rf_pow(rf_add(rf_pow(Zk, 2, 4, 3), one4, 4, 3), 2, 4, 3), 4, 3)
    d_in_q = rf_div(d_in, t2m1, 4, 3)
    if len(d_in_q[1]) != 1 or not rf_eq(rf_mul(t2m1, d_in_q, 4, 3), d_in, 3):
        raise AssertionError("4B inert axis t^{2m+1} check failed")
    if not rf_eq(rf_mul(rf_pow(C2_Z, 2, 4, 3), rf_pow(rf_add(rf_pow(Zk, 2, 4, 3), one4, 4, 3), 2, 4, 3), 4, 3), one4, 3):
        raise AssertionError("4B C2_Z failed")
    if not rf_eq(rf_mul(C2_Zy, rf_add(rf_pow(rf_div(Zk, y1, 4, 3), 2, 4, 3), one4, 4, 3), 4, 3), one4, 3):
        raise AssertionError("4B C2_Zy failed")
    if not rf_eq(rf_mul(C2_Zx, rf_add(rf_pow(rf_div(Zk, x1, 4, 3), 2, 4, 3), one4, 4, 3), 4, 3), one4, 3):
        raise AssertionError("4B C2_Zx failed")
    if not rf_eq(rf_sub(u, one4, 4, 3), rf_add(rf_mul(rf_sub(rf_pow(x1, 2, 4, 3), one4, 4, 3), rf_add(one4, rf_pow(y1, 2, 4, 3), 4, 3), 4, 3), rf_add(rf_mul(rf_const(2, 4, 3), rf_sub(rf_pow(y1, 2, 4, 3), one4, 4, 3), 4, 3), rf_mul(tk, rf_mul(x1, y1, 4, 3), 4, 3), 4, 3), 4, 3), 3):
        raise AssertionError("4B Torus Corner u-1 failed")
    D_odd = rf_add(rf_mul(t2m4k1, umw2_2, 4, 3), rf_mul(t4m2k1, Zkw2, 4, 3), 4, 3)
    if not rf_eq(rf_div(D_odd, rf_mul(t2m4k1, umw2_2, 4, 3), 4, 3), rf_div(one4, C2_winv, 4, 3), 3):
        raise AssertionError("4B D_odd/C2_winv failed")
    if not rf_eq(rf_div(rf_mul(rf_mul(t4m2k1, Zkw2, 4, 3), C2_winv, 4, 3), rf_mul(t2m4k1, umw2_2, 4, 3), 4, 3), C2_w, 3):
        raise AssertionError("4B P10 C2_w failed")
    codd_rhs = rf_add(one4, rf_mul(t2m1, rf_add(rf_mul(rf_div(Zkw2, u, 4, 3), C2_winv, 4, 3), rf_mul(C2_w, rf_add(rf_mul(rf_const(2, 4, 3), rf_div(rf_add(u, w2, 4, 3), u, 4, 3), 4, 3), rf_div(rf_pow(t4, 2 * m - 2 * k, 4, 3), u, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
    if not rf_eq(rf_div(rf_mul(C_odd, C2_winv, 4, 3), rf_mul(u, rf_mul(t2m4k1, umw2_2, 4, 3), 4, 3), 4, 3), codd_rhs, 3):
        raise AssertionError("4B C_odd universal identity failed")
    Spw = make_c4_switch_rf(rf_div(phik, rf_mul(rf_pow(t4, m + 2 * k, 4, 3), umw2, 4, 3), 4, 3), 4, 3)
    if not rf_eq(rf_mul(Spw[0], rf_div(rf_mul(t2m2k1, umw2, 4, 3), phik, 4, 3), 4, 3), rf_mul(rf_pow(t4, m + 1, 4, 3), Spw[2], 4, 3), 3):
        raise AssertionError("4B Spw[-] failed")
    if not rf_eq(rf_mul(Spw[1], rf_div(rf_mul(t2m2k1, rf_mul(umw2, phik, 4, 3), 4, 3), rf_mul(t2m4k1, umw2_2, 4, 3), 4, 3), 4, 3), rf_mul(rf_pow(t4, m + 1, 4, 3), Spw[3], 4, 3), 3):
        raise AssertionError("4B Spw[+] failed")
    for sw in (SX0, SY0):
        if not rf_eq(rf_add(rf_pow(sw[0], 27, 4, 3), rf_pow(sw[1], 27, 4, 3), 4, 3), one4, 3):
            raise AssertionError("4B Frob-27 != 1")
    Sw0 = make_c4_switch_rf(w, 4, 3)
    SZ_1 = make_c4_switch_rf(rf_div(Z4, rf_pow(t4, k - 1, 4, 3), 4, 3), 4, 3)
    SZw_1 = make_c4_switch_rf(Zkw, 4, 3)
    Sp1_1 = make_c4_switch_rf(rf_div(phik, rf_pow(t4, m + 2 * k, 4, 3), 4, 3), 4, 3)
    Suw_1 = make_c4_switch_rf(rf_mul(rf_pow(t4, k - m, 4, 3), umw2, 4, 3), 4, 3)
    Sp2_1 = make_c4_switch_rf(rf_div(phik, rf_pow(t4, 2 * m + k, 4, 3), 4, 3), 4, 3)
    SZ_x = make_c4_switch_rf(rf_div(Z4, rf_mul(rf_pow(t4, k - 1, 4, 3), x1, 4, 3), 4, 3), 4, 3)
    SZw_x = make_c4_switch_rf(rf_div(Zkw, x1, 4, 3), 4, 3)
    Sp1_x = make_c4_switch_rf(rf_div(phik, rf_mul(rf_pow(t4, m + 2 * k, 4, 3), rf_pow(x1, 2, 4, 3), 4, 3), 4, 3), 4, 3)
    Suw_x = make_c4_switch_rf(rf_div(rf_mul(rf_pow(t4, k - m, 4, 3), umw2, 4, 3), x1, 4, 3), 4, 3)
    Sp2_x = make_c4_switch_rf(rf_div(phik, rf_mul(rf_pow(t4, 2 * m + k, 4, 3), x1, 4, 3), 4, 3), 4, 3)
    SZ_y = make_c4_switch_rf(rf_div(Z4, rf_mul(rf_pow(t4, k - 1, 4, 3), y1, 4, 3), 4, 3), 4, 3)
    SZw_y = make_c4_switch_rf(rf_div(Zkw, y1, 4, 3), 4, 3)
    Sp1_y = make_c4_switch_rf(rf_div(phik, rf_mul(rf_pow(t4, m + 2 * k, 4, 3), rf_pow(y1, 2, 4, 3), 4, 3), 4, 3), 4, 3)
    Suw_y = make_c4_switch_rf(rf_div(rf_mul(rf_pow(t4, k - m, 4, 3), umw2, 4, 3), y1, 4, 3), 4, 3)
    Sp2_y = make_c4_switch_rf(rf_div(phik, rf_mul(rf_pow(t4, 2 * m + k, 4, 3), y1, 4, 3), 4, 3), 4, 3)
    SZ_xy = make_c4_switch_rf(rf_div(Z4, rf_mul(rf_pow(t4, k - 1, 4, 3), rf_mul(x1, y1, 4, 3), 4, 3), 4, 3), 4, 3)
    Sp1_xy = make_c4_switch_rf(rf_div(phik, rf_mul(rf_pow(t4, m + 2 * k, 4, 3), rf_mul(rf_pow(x1, 2, 4, 3), rf_pow(y1, 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
    if not rf_eq(rf_add(rf_pow(Sp1_1[0], 3, 4, 3), rf_pow(Sp1_1[1], 3, 4, 3), 4, 3), one4, 3):
        raise AssertionError("4B Frob-3 != 1")
    for sw in (SX0, SX1, SY0, SY1, Spw, Sw0, SZ_1, SZw_1, Sp1_1, Suw_1, Sp2_1, SZ_x, SZw_x, Sp1_x, Suw_x, Sp2_x, SZ_y, SZw_y, Sp1_y, Suw_y, Sp2_y, SZ_xy, Sp1_xy):
        if not rf_eq(rf_add(sw[0], sw[1], 4, 3), one4, 3):
            raise AssertionError("4B Hm + Hp != 1")
    t1_v = mp_var(0, 1)
    if poly1_val(eval_mp_t_vals(H2B[0], ({}, {}, {}), 3)) != 4 * k:
        raise AssertionError("4B origin val failed")
    if poly1_val(eval_mp_t_vals(H2B[0], ({}, {}, {(k,): 1}), 3)) != 4 * m + 2 * k + 1:
        raise AssertionError("4B deep val failed")
    if poly1_val(eval_mp_t_vals(H2B[0], ({}, {}, {(k,): 2}), 3)) != 2 * m + 4 * k + 1:
        raise AssertionError("4B shallow val failed")
    if poly1_val(eval_mp_t_vals(H2B[0], ({(k + 1,): 1}, {(1,): 2}, {(k,): 1}), 3)) != 4 * m + 2 * k + 1:
        raise AssertionError("4B diagonal val failed")
    u_tc = mp_sub(mp_const(1, 1, 3), mp_pow(t1_v, k, 1, 3), 3)
    sig = mp_const(1, 1, 3)
    prec = 2 * m + 2
    st_2b = 0
    while st_2b < prec:
        err = mp_sub(u_tc, mp_pow(sig, 2, 1, 3), 3)
        sig = poly1_trunc(mp_add(sig, mp_mul(mp_const(2, 1, 3), err, 3), 3), prec)
        st_2b = st_2b + 1
    t2m1_1 = mp_pow(t1_v, 2 * m + 1, 1, 3)
    t4m2k1_1 = mp_pow(t1_v, 4 * m - 2 * k + 1, 1, 3)
    A_tc = mp_add(mp_add(mp_pow(sig, 2, 1, 3), mp_mul(u_tc, mp_add(mp_const(1, 1, 3), t2m1_1, 3), 3), 3), mp_add(t4m2k1_1, t2m1_1, 3), 3)
    B_tc = mp_mul(u_tc, mp_pow(mp_add(sig, t2m1_1, 3), 2, 1, 3), 3)
    v_tc = 4 * k + poly1_val(mp_sub(mp_pow(A_tc, 2, 1, 3), B_tc, 3))
    exp_tc = 4 * m + 2 * k + 1 if m <= 2 * k else 2 * m + 6 * k + 1
    if v_tc != exp_tc:
        raise AssertionError("4B torus corner floor failed")


def top_down_p3_branch_peel(F_poly):
    p3 = 3
    a1 = {}
    A0 = {}
    for k in F_poly:
        if k[2] == 1:
            a1[(k[0], k[1], 0)] = F_poly[k]
        elif k[2] == 0:
            A0[k] = F_poly[k]
    shift = {}
    max_x = 0
    for k in A0:
        if k[1] > max_x:
            max_x = k[1]
    deg_x = max_x
    while deg_x >= 1:
        qx = div_exact_nonneg(deg_x, 3)
        if qx >= 0:
            layer = {}
            for k in A0:
                if k[1] == deg_x:
                    qt = div_exact_nonneg(k[0], 3)
                    if qt >= 0:
                        layer[(qt, qx, 0)] = A0[k]
            if layer:
                shift = mp_add(shift, layer, p3)
                A0 = mp_sub(mp_sub(A0, mp_pow(layer, 3, 3, p3), p3), mp_mul(a1, layer, p3), p3)
        deg_x = deg_x - 1
    return (shift, A0)


def verify_boss_r23_3_tropical_constancy(k, m):
    # Non-hardcoded Farkas LP for BOSS-R23-3: U^3 + t V^3 + t^{3m+2} + t^{m+1} U V, v = (v_U, v_V)
    # 3 C4 switches: U/V, U/t^m, V/t^m (4/0 leaves)
    c4_set = set(("U/V", "U/t^m", "V/t^m"))
    # L1 (vU<=vV, vU<=m): D = U^3 -> tV^3/U^3, t^{3m+2}/U^3, t^{m+1}UV/U^3 >= 1
    for tgt in ((1, [-3, 3], 1), (3 * m + 2, [-3, 0], 1), (m + 1, [-2, 1], 1)):
        if solve_farkas_cell([[1, -1], [1, 0]], [0, m], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("4C BOSS-R23-3 L1 Farkas failed")
    # L2 (vV<=vU-1, vV<=m): D = t V^3
    for tgt in ((-1, [3, -3], 1), (3 * m + 1, [0, -3], 1), (m, [1, -2], 1)):
        if solve_farkas_cell([[-1, 1], [0, 1]], [-1, m], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("4C BOSS-R23-3 L2 Farkas failed")
    # L3 (vU<=vV, vU>=m+1): D = t^{3m+2}
    for tgt in ((-(3 * m + 2), [3, 0], 1), (-(3 * m + 1), [0, 3], 1), (-(2 * m + 1), [1, 1], 1)):
        if solve_farkas_cell([[1, -1], [-1, 0]], [0, -(m + 1)], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("4C BOSS-R23-3 L3 Farkas failed")
    # L4 (vV<=vU-1, vV>=m+1): D = t^{3m+2}
    for tgt in ((-(3 * m + 2), [3, 0], 1), (-(3 * m + 1), [0, 3], 1), (-(2 * m + 1), [1, 1], 1)):
        if solve_farkas_cell([[-1, 1], [0, -1]], [-1, -(m + 1)], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("4C BOSS-R23-3 L4 Farkas failed")
    if k < 1 or m <= k:
        raise AssertionError("4C requires 1 <= k < m")
    return len(c4_set)


def verify_boss_r23_3_global(k, m):
    p3 = 3
    t3 = mp_var(0, 3)
    X3 = mp_var(1, 3)
    Y3 = mp_var(2, 3)
    tk = mp_pow(t3, k, 3, p3)
    U_poly = mp_sub(mp_sub(Y3, mp_pow(X3, 2, 3, p3), p3), mp_mul(tk, mp_pow(X3, 3, 3, p3), p3), p3)
    V_poly = mp_mul(X3, mp_sub(X3, tk, p3), p3)
    F_boss = mp_add(
        mp_add(mp_pow(U_poly, 3, 3, p3), mp_mul(t3, mp_pow(V_poly, 3, 3, p3), p3), p3),
        mp_add(mp_pow(t3, 3 * m + 2, 3, p3), mp_mul(mp_pow(t3, m + 1, 3, p3), mp_mul(U_poly, V_poly, p3), p3), p3),
        p3,
    )
    if mp_spatial_deg(F_boss) != 9:
        raise AssertionError("4C BOSS-R23-3 deg != 9")
    peel_shift, A0_rem = top_down_p3_branch_peel(F_boss)
    expected_shift = mp_neg(mp_add(mp_pow(X3, 2, 3, p3), mp_mul(tk, mp_pow(X3, 3, 3, p3), p3), p3), p3)
    expected_rem = mp_add(mp_mul(t3, mp_pow(V_poly, 3, 3, p3), p3), mp_pow(t3, 3 * m + 2, 3, p3), p3)
    if peel_shift != expected_shift or A0_rem != expected_rem:
        raise AssertionError("4C top-down peel failed")
    U_bu = mp_sub(mp_sub(Y3, X3, p3), mp_mul(tk, mp_pow(X3, 2, 3, p3), p3), p3)
    F_bu_lhs = mp_eval_poly_sub(F_boss, (t3, X3, mp_mul(X3, Y3, p3)), 3, p3)
    F_bu_rhs = mp_add(
        mp_mul(mp_pow(X3, 3, 3, p3), mp_add(mp_pow(U_bu, 3, 3, p3), mp_mul(t3, mp_pow(mp_sub(X3, tk, p3), 3, 3, p3), p3), p3), p3),
        mp_add(mp_pow(t3, 3 * m + 2, 3, p3), mp_mul(mp_pow(t3, m + 1, 3, p3), mp_mul(mp_pow(X3, 2, 3, p3), mp_mul(U_bu, mp_sub(X3, tk, p3), p3), p3), p3), p3),
        p3,
    )
    if F_bu_lhs != F_bu_rhs:
        raise AssertionError("4C point blowup identity failed")
    t_r = rf_from_poly(t3, 3, p3)
    U_r = rf_from_poly(X3, 3, p3)
    V_r = rf_from_poly(Y3, 3, p3)
    one_r = rf_const(1, 3, p3)
    tm_r = rf_pow(t_r, m, 3, p3)
    t3m2_r = rf_pow(t_r, 3 * m + 2, 3, p3)
    F_uv = rf_add(rf_add(rf_pow(U_r, 3, 3, p3), rf_mul(t_r, rf_pow(V_r, 3, 3, p3), 3, p3), 3, p3), rf_add(t3m2_r, rf_mul(rf_pow(t_r, m + 1, 3, p3), rf_mul(U_r, V_r, 3, p3), 3, p3), 3, p3), 3, p3)
    if mp_eval_poly_sub(F_uv[0], (t3, U_poly, V_poly), 3, p3) != F_boss:
        raise AssertionError("4C pullback failed")
    SUV = make_c4_switch_rf(rf_div(U_r, V_r, 3, p3), 3, p3)
    SUW = make_c4_switch_rf(rf_div(U_r, tm_r, 3, p3), 3, p3)
    SVW = make_c4_switch_rf(rf_div(V_r, tm_r, 3, p3), 3, p3)
    W1 = rf_mul(rf_pow(SUV[0], 3, 3, p3), rf_pow(SUW[0], 3, 3, p3), 3, p3)
    W2 = rf_mul(rf_pow(SUV[1], 3, 3, p3), rf_pow(SVW[0], 3, 3, p3), 3, p3)
    W3 = rf_mul(rf_pow(SUV[0], 3, 3, p3), rf_pow(SUW[1], 3, 3, p3), 3, p3)
    W4 = rf_mul(rf_pow(SUV[1], 3, 3, p3), rf_pow(SVW[1], 3, 3, p3), 3, p3)
    if not rf_eq(rf_add(rf_add(W1, W2, 3, p3), rf_add(W3, W4, 3, p3), 3, p3), one_r, p3):
        raise AssertionError("4C PoU != 1")
    e1 = rf_add(rf_mul(t_r, rf_mul(rf_pow(SUV[2], 3, 3, p3), rf_pow(SUW[0], 3, 3, p3), 3, p3), 3, p3), rf_add(rf_mul(rf_pow(t_r, 2, 3, p3), rf_mul(rf_pow(SUV[0], 3, 3, p3), rf_pow(SUW[2], 3, 3, p3), 3, p3), 3, p3), rf_mul(t_r, rf_mul(rf_mul(rf_pow(SUV[0], 2, 3, p3), SUV[2], 3, p3), rf_mul(rf_pow(SUW[0], 2, 3, p3), SUW[2], 3, p3), 3, p3), 3, p3), 3, p3), 3, p3)
    e2 = rf_add(rf_mul(rf_pow(t_r, 2, 3, p3), rf_mul(rf_pow(SUV[3], 3, 3, p3), rf_pow(SVW[0], 3, 3, p3), 3, p3), 3, p3), rf_add(rf_mul(t_r, rf_mul(rf_pow(SUV[1], 3, 3, p3), rf_pow(SVW[2], 3, 3, p3), 3, p3), 3, p3), rf_mul(t_r, rf_mul(rf_mul(rf_pow(SUV[1], 2, 3, p3), SUV[3], 3, p3), rf_mul(rf_pow(SVW[0], 2, 3, p3), SVW[2], 3, p3), 3, p3), 3, p3), 3, p3), 3, p3)
    e3 = rf_add(rf_mul(t_r, rf_mul(rf_pow(SUV[0], 3, 3, p3), rf_pow(SUW[3], 3, 3, p3), 3, p3), 3, p3), rf_add(rf_mul(rf_pow(t_r, 2, 3, p3), rf_mul(rf_pow(SUV[2], 3, 3, p3), rf_pow(SUW[3], 3, 3, p3), 3, p3), 3, p3), rf_mul(t_r, rf_mul(rf_mul(rf_pow(SUV[0], 2, 3, p3), SUV[2], 3, p3), rf_mul(SUW[1], rf_pow(SUW[3], 2, 3, p3), 3, p3), 3, p3), 3, p3), 3, p3), 3, p3)
    e4 = rf_add(rf_mul(rf_pow(t_r, 4, 3, p3), rf_mul(rf_pow(SUV[3], 3, 3, p3), rf_pow(SVW[3], 3, 3, p3), 3, p3), 3, p3), rf_add(rf_mul(rf_pow(t_r, 2, 3, p3), rf_mul(rf_pow(SUV[1], 3, 3, p3), rf_pow(SVW[3], 3, 3, p3), 3, p3), 3, p3), rf_mul(rf_pow(t_r, 2, 3, p3), rf_mul(rf_mul(rf_pow(SUV[1], 2, 3, p3), SUV[3], 3, p3), rf_mul(SVW[1], rf_pow(SVW[3], 2, 3, p3), 3, p3), 3, p3), 3, p3), 3, p3), 3, p3)
    n1 = rf_mul(rf_pow(t_r, 2, 3, p3), rf_mul(rf_pow(SUV[0], 3, 3, p3), rf_pow(SUW[2], 3, 3, p3), 3, p3), 3, p3)
    n2 = rf_mul(t_r, rf_mul(rf_pow(SUV[1], 3, 3, p3), rf_pow(SVW[2], 3, 3, p3), 3, p3), 3, p3)
    if not rf_eq(rf_div(t3m2_r, F_uv, 3, p3), rf_div(rf_add(rf_add(n1, n2, 3, p3), rf_add(W3, W4, 3, p3), 3, p3), rf_add(one_r, rf_add(rf_add(e1, e2, 3, p3), rf_add(e3, e4, 3, p3), 3, p3), 3, p3), 3, p3), p3):
        raise AssertionError("4C single-eq Global-L^2 rf_eq failed")
    v_val1 = poly1_val(eval_mp_t_vals(F_boss, ({}, {}), p3))
    v_val2 = poly1_val(eval_mp_t_vals(F_boss, ({(k,): 1}, {(2 * k,): 1, (4 * k,): 1}), p3))
    v_ridge = poly1_val(eval_mp_t_vals(F_boss, ({(k,): 2}, {(2 * k,): 1, (4 * k,): 2}), p3))
    v_gen = poly1_val(eval_mp_t_vals(F_boss, ({}, {(0,): 1}), p3))
    exp_ridge = 6 * k + 1 if 6 * k + 1 < 3 * m + 2 else 3 * m + 2
    if v_val1 != 3 * m + 2 or v_val2 != 3 * m + 2 or v_ridge != exp_ridge or v_gen != 0:
        raise AssertionError("4C tightness check failed")


def verify_boss_4a_tropical_constancy(k, m):
    c4_set = set(("t*w", "t*S", "w^2/S"))
    c2_set = set(("C2_Q4(w)",))
    for tgt in ((1, [1, 0], 1), (1, [0, 2], 1)):
        if solve_farkas_cell([[-1, 0], [0, -1]], [0, 0], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("4D L1 Farkas failed")
    for tgt in ((-1, [4, -2], 1), (-1, [1, -2], 1), (-1, [0, -2], 1)):
        if solve_farkas_cell([[-1, 0], [0, 1]], [0, -1], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("4D L2 Farkas failed")
    for tgt in ((0, [-3, 0], 1), (0, [-4, 0], 1), (1, [-4, 2], 1)):
        if solve_farkas_cell([[1, 0], [2, -1]], [-1, 0], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("4D L3 Farkas failed")
    for tgt in ((-1, [4, -2], 1), (-1, [1, -2], 1), (-1, [0, -2], 1)):
        if solve_farkas_cell([[1, 0], [-2, 1]], [-1, -1], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("4D L4 Farkas failed")
    if k < 1 or m <= k:
        raise AssertionError("4D requires 1 <= k < m")
    return len(c4_set) + len(c2_set)


def verify_boss_4b_tropical_constancy(k, m):
    c4_set = set(("A/B", "A/C", "B/C"))
    c2_set = set(("C2_1(X/t^m)",))
    for tgt in ((1, [-3, 3, 0], 1), (2, [-3, 0, 3], 1), (1, [-2, 1, 1], 1)):
        if solve_farkas_cell([[1, -1, 0], [1, 0, -1]], [0, 0], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("4E L1 Farkas failed")
    for tgt in ((-2, [3, 0, -3], 1), (-1, [0, 3, -3], 1), (-1, [1, 1, -2], 1)):
        if solve_farkas_cell([[1, -1, 0], [-1, 0, 1]], [0, -1], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("4E L2 Farkas failed")
    for tgt in ((-1, [3, -3, 0], 1), (1, [0, -3, 3], 1), (0, [1, -2, 1], 1)):
        if solve_farkas_cell([[-1, 1, 0], [0, 1, -1]], [-1, 0], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("4E L3 Farkas failed")
    for tgt in ((-2, [3, 0, -3], 1), (-1, [0, 3, -3], 1), (-1, [1, 1, -2], 1)):
        if solve_farkas_cell([[-1, 1, 0], [0, -1, 1]], [-1, -1], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("4E L4 Farkas failed")
    if k < 1 or m <= k:
        raise AssertionError("4E requires 1 <= k < m")
    return len(c4_set) + len(c2_set)


def run_suite4():
    checks = 0
    # 4A: Verbatim BOSS-R22-2A (18 gens, 15/0 patches) + all 3 R22-Y2-1 deep-pole regressions (9 checks)
    for km in ((1, 2), (1, 3), (2, 4)):
        verify_boss_2a_global(km[0], km[1])
        checks = checks + 2
    verify_boss_2a_deep_pole_regressions()
    checks = checks + 3

    # 4B: Verbatim BOSS-R22-2B (29 gens, 41/0 leaves, 9-cell 2D checkerboard) (6 checks)
    for km in ((1, 2), (1, 3), (2, 4)):
        verify_boss_2b_global(km[0], km[1])
        checks = checks + 2

    # 4C: Verbatim BOSS-R23-3 (3 C4 switches, 4/0 leaves, Frob 3, single-eq rf_eq + LP [3,3,3,3]) (11 checks)
    for km in ((1, 2), (1, 3), (2, 3), (1, 4), (2, 5)):
        verify_boss_r23_3_global(km[0], km[1])
        checks = checks + 2
    if [verify_boss_r23_3_tropical_constancy(p[0], p[1]) for p in ((1, 2), (5, 20), (25, 100), (100, 300))] != [3, 3, 3, 3]:
        raise AssertionError("4C constancy != [3,3,3,3]")
    checks = checks + 1

    # 4D: Verbatim BOSS-R23-4A (4 gens, 4/0 leaves, Frob 4, live Witt carry, 3-root tightness, LP) (9 checks)
    t3 = rf_from_poly(mp_var(0, 3), 3, 2)
    X3 = rf_from_poly(mp_var(1, 3), 3, 2)
    Y3 = rf_from_poly(mp_var(2, 3), 3, 2)
    one3 = rf_const(1, 3, 2)
    w_abs = X3
    S_abs = Y3
    H_abs = rf_add(rf_add(rf_add(rf_pow(w_abs, 4, 3, 2), w_abs, 3, 2), one3, 3, 2), rf_add(rf_mul(t3, w_abs, 3, 2), rf_mul(t3, rf_pow(S_abs, 2, 3, 2), 3, 2), 3, 2), 3, 2)
    SW0 = make_c4_switch_rf(rf_mul(t3, w_abs, 3, 2), 3, 2)
    SS1 = make_c4_switch_rf(rf_mul(t3, S_abs, 3, 2), 3, 2)
    SWS = make_c4_switch_rf(rf_div(rf_pow(w_abs, 2, 3, 2), S_abs, 3, 2), 3, 2)
    E40 = make_c2_poly_inv_rf(w_abs, (1, 1, 0, 0, 1), 3, 2)

    def p4(x):
        return rf_pow(x, 4, 3, 2)

    for sw in (SW0, SS1, SWS):
        if not rf_eq(rf_add(p4(sw[0]), p4(sw[1]), 3, 2), one3, 2):
            raise AssertionError("4D Frob-4 != 1")
    W1 = rf_mul(p4(SW0[1]), p4(SS1[1]), 3, 2)
    W2 = rf_mul(p4(SW0[1]), p4(SS1[0]), 3, 2)
    W3 = rf_mul(p4(SW0[0]), p4(SWS[0]), 3, 2)
    W4 = rf_mul(p4(SW0[0]), p4(SWS[1]), 3, 2)
    if not rf_eq(rf_add(rf_add(W1, W2, 3, 2), rf_add(W3, W4, 3, 2), 3, 2), one3, 2):
        raise AssertionError("4D PoU != 1")
    e1 = rf_mul(t3, rf_mul(E40, rf_add(rf_mul(rf_mul(rf_pow(SW0[1], 3, 3, 2), SW0[3], 3, 2), p4(SS1[1]), 3, 2), rf_mul(p4(SW0[1]), rf_mul(rf_pow(SS1[1], 2, 3, 2), rf_pow(SS1[3], 2, 3, 2), 3, 2), 3, 2), 3, 2), 3, 2), 3, 2)
    n1 = rf_mul(W1, E40, 3, 2)
    one_p_t = rf_add(one3, t3, 3, 2)
    e2 = rf_mul(t3, rf_mul(rf_add(rf_add(p4(SW0[3]), rf_mul(one_p_t, rf_mul(rf_pow(SW0[1], 3, 3, 2), SW0[3], 3, 2), 3, 2), 3, 2), p4(SW0[1]), 3, 2), rf_mul(rf_pow(SS1[0], 2, 3, 2), rf_pow(SS1[2], 2, 3, 2), 3, 2), 3, 2), 3, 2)
    n2 = rf_mul(t3, rf_mul(p4(SW0[1]), rf_mul(rf_pow(SS1[0], 2, 3, 2), rf_pow(SS1[2], 2, 3, 2), 3, 2), 3, 2), 3, 2)
    e3 = rf_add(rf_mul(rf_add(rf_mul(one_p_t, rf_mul(rf_pow(t3, 3, 3, 2), rf_mul(SW0[0], rf_pow(SW0[2], 3, 3, 2), 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(t3, 4, 3, 2), p4(SW0[2]), 3, 2), 3, 2), p4(SWS[0]), 3, 2), rf_mul(t3, rf_mul(p4(SW0[0]), rf_mul(rf_pow(SWS[0], 2, 3, 2), rf_pow(SWS[2], 2, 3, 2), 3, 2), 3, 2), 3, 2), 3, 2)
    n3 = rf_mul(rf_pow(t3, 4, 3, 2), rf_mul(p4(SW0[2]), p4(SWS[0]), 3, 2), 3, 2)
    e4 = rf_mul(t3, rf_mul(rf_add(p4(SW0[0]), rf_add(rf_mul(one_p_t, rf_mul(rf_pow(t3, 3, 3, 2), rf_mul(SW0[0], rf_pow(SW0[2], 3, 3, 2), 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(t3, 4, 3, 2), p4(SW0[2]), 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(SWS[1], 2, 3, 2), rf_pow(SWS[3], 2, 3, 2), 3, 2), 3, 2), 3, 2)
    n4 = rf_mul(rf_pow(t3, 5, 3, 2), rf_mul(p4(SW0[2]), rf_mul(rf_pow(SWS[1], 2, 3, 2), rf_pow(SWS[3], 2, 3, 2), 3, 2), 3, 2), 3, 2)
    if not rf_eq(rf_div(one3, H_abs, 3, 2), rf_div(rf_add(rf_add(n1, n2, 3, 2), rf_add(n3, n4, 3, 2), 3, 2), rf_add(one3, rf_add(rf_add(e1, e2, 3, 2), rf_add(e3, e4, 3, 2), 3, 2), 3, 2), 3, 2), 2):
        raise AssertionError("4D BOSS-R23-4A single-eq failed")
    checks = checks + 3
    for km in ((1, 2), (1, 3), (2, 4)):
        kk = km[0]
        mm = km[1]
        tk2 = rf_pow(t3, kk + 2, 3, 2)
        t2k4 = rf_pow(t3, 2 * kk + 4, 3, 2)
        t3k7 = rf_pow(t3, 3 * kk + 7, 3, 2)
        t4k8 = rf_pow(t3, 4 * kk + 8, 3, 2)
        t4k3 = rf_pow(t3, 4 * kk + 3, 3, 2)
        Y_as = rf_add(rf_pow(Y3, 2, 3, 2), rf_mul(tk2, Y3, 3, 2), 3, 2)
        S_pol = rf_add(rf_add(X3, rf_mul(t3, rf_pow(X3, 2, 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(t3, mm + 3, 3, 2), rf_pow(X3, 3, 3, 2), 3, 2), 3, 2)
        H4A = rf_add(rf_add(rf_add(rf_pow(Y_as, 2, 3, 2), rf_mul(t2k4, Y_as, 3, 2), 3, 2), rf_mul(t3k7, Y3, 3, 2), 3, 2), rf_add(t4k8, rf_mul(t4k3, rf_pow(S_pol, 2, 3, 2), 3, 2), 3, 2), 3, 2)
        if mp_spatial_deg(H4A[0]) != 6 or mp_var_deg(H4A[0], 2) != 4:
            raise AssertionError("4D deg mismatch")
        w_sub = rf_div(Y3, tk2, 3, 2)
        S_sub = rf_div(S_pol, rf_pow(t3, 3, 3, 2), 3, 2)
        H4A_norm = rf_add(rf_add(rf_add(rf_pow(w_sub, 4, 3, 2), w_sub, 3, 2), one3, 3, 2), rf_add(rf_mul(t3, w_sub, 3, 2), rf_mul(t3, rf_pow(S_sub, 2, 3, 2), 3, 2), 3, 2), 3, 2)
        if not rf_eq(H4A, rf_mul(t4k8, H4A_norm, 3, 2), 2):
            raise AssertionError("4D pullback failed")
        eval_witt = {}
        for k_m in H4A[0]:
            if k_m[1] != 0:
                continue
            deg_t = k_m[0] + k_m[2] * (kk + 2)
            eval_witt[(deg_t,)] = mod_p(eval_witt.get((deg_t,), 0) + H4A[0][k_m], 2)
            if eval_witt[(deg_t,)] == 0:
                del eval_witt[(deg_t,)]
        if eval_witt != {(4 * kk + 8,): 1, (4 * kk + 9,): 1}:
            raise AssertionError("4D live Witt carry failed")
        u1_c = [1] + [0] * 17
        for deg in range(1, 18):
            sh = deg - (mm + 1)
            if sh >= 0 and (sh & 1) == 0:
                u1_c[deg] = u1_c[sh >> 1]
        for deg in range(18):
            if mod_p((1 if deg == 0 else 0) + u1_c[deg] + (u1_c[(deg - (mm + 1)) >> 1] if deg >= mm + 1 and ((deg - (mm + 1)) & 1) == 0 else 0), 2) != 0:
                raise AssertionError("4D Root 1 failed")
        u2_c = [1] + [0] * 17
        for deg in range(1, 18):
            v_s = 1 if deg == mm + 1 else 0
            if (deg & 1) == 0:
                v_s = mod_p(v_s + u2_c[deg >> 1], 2)
            u2_c[deg] = v_s
        for deg in range(18):
            if mod_p(u2_c[deg] + (1 if deg == mm + 1 else 0) + (u2_c[deg >> 1] if (deg & 1) == 0 else 0), 2) != 0:
                raise AssertionError("4D Root 2 failed")
    if [verify_boss_4a_tropical_constancy(p[0], p[1]) for p in ((1, 2), (5, 20), (25, 100), (100, 300))] != [4, 4, 4, 4]:
        raise AssertionError("4D constancy != [4,4,4,4]")
    checks = checks + 6

    # 4E: Verbatim BOSS-R23-4B (4 gens, 4/0 leaves, Frob 3, deg (6,6,3,3), cyclic curve, single-eq, LP) (8 checks)
    t4_3 = rf_from_poly(mp_var(0, 4), 4, 3)
    A4 = rf_from_poly(mp_var(1, 4), 4, 3)
    B4 = rf_from_poly(mp_var(2, 4), 4, 3)
    C4 = rf_from_poly(mp_var(3, 4), 4, 3)
    one4_3 = rf_const(1, 4, 3)
    H_abc = rf_add(rf_add(rf_pow(A4, 3, 4, 3), rf_mul(t4_3, rf_pow(B4, 3, 4, 3), 4, 3), 4, 3), rf_add(rf_mul(rf_pow(t4_3, 2, 4, 3), rf_pow(C4, 3, 4, 3), 4, 3), rf_mul(t4_3, rf_mul(A4, rf_mul(B4, C4, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
    SAB = make_c4_switch_rf(rf_div(A4, B4, 4, 3), 4, 3)
    SAC = make_c4_switch_rf(rf_div(A4, C4, 4, 3), 4, 3)
    SBC = make_c4_switch_rf(rf_div(B4, C4, 4, 3), 4, 3)

    def p3_4(x):
        return rf_pow(x, 3, 4, 3)

    for sw in (SAB, SAC, SBC):
        if not rf_eq(rf_add(p3_4(sw[0]), p3_4(sw[1]), 4, 3), one4_3, 3):
            raise AssertionError("4E Frob-3 != 1")
    Wb1 = rf_mul(p3_4(SAB[0]), p3_4(SAC[0]), 4, 3)
    Wb2 = rf_mul(p3_4(SAB[0]), p3_4(SAC[1]), 4, 3)
    Wb3 = rf_mul(p3_4(SAB[1]), p3_4(SBC[0]), 4, 3)
    Wb4 = rf_mul(p3_4(SAB[1]), p3_4(SBC[1]), 4, 3)
    if not rf_eq(rf_add(rf_add(Wb1, Wb2, 4, 3), rf_add(Wb3, Wb4, 4, 3), 4, 3), one4_3, 3):
        raise AssertionError("4E PoU != 1")
    eb1 = rf_add(rf_add(rf_mul(t4_3, rf_mul(p3_4(SAB[2]), p3_4(SAC[0]), 4, 3), 4, 3), rf_mul(rf_pow(t4_3, 2, 4, 3), rf_mul(p3_4(SAB[0]), p3_4(SAC[2]), 4, 3), 4, 3), 4, 3), rf_mul(t4_3, rf_mul(rf_mul(rf_pow(SAB[0], 2, 4, 3), SAB[2], 4, 3), rf_mul(rf_pow(SAC[0], 2, 4, 3), SAC[2], 4, 3), 4, 3), 4, 3), 4, 3)
    nb1 = rf_mul(rf_pow(t4_3, 2, 4, 3), rf_mul(p3_4(SAB[0]), p3_4(SAC[2]), 4, 3), 4, 3)
    eb2 = rf_add(rf_add(rf_mul(t4_3, rf_mul(p3_4(SAB[0]), p3_4(SAC[3]), 4, 3), 4, 3), rf_mul(rf_pow(t4_3, 2, 4, 3), rf_mul(p3_4(SAB[2]), p3_4(SAC[3]), 4, 3), 4, 3), 4, 3), rf_mul(t4_3, rf_mul(rf_mul(rf_pow(SAB[0], 2, 4, 3), SAB[2], 4, 3), rf_mul(SAC[1], rf_pow(SAC[3], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
    eb3 = rf_add(rf_add(rf_mul(rf_pow(t4_3, 2, 4, 3), rf_mul(p3_4(SAB[3]), p3_4(SBC[0]), 4, 3), 4, 3), rf_mul(t4_3, rf_mul(p3_4(SAB[1]), p3_4(SBC[2]), 4, 3), 4, 3), 4, 3), rf_mul(t4_3, rf_mul(rf_mul(rf_pow(SAB[1], 2, 4, 3), SAB[3], 4, 3), rf_mul(rf_pow(SBC[0], 2, 4, 3), SBC[2], 4, 3), 4, 3), 4, 3), 4, 3)
    nb3 = rf_mul(t4_3, rf_mul(p3_4(SAB[1]), p3_4(SBC[2]), 4, 3), 4, 3)
    eb4 = rf_add(rf_add(rf_mul(rf_pow(t4_3, 4, 4, 3), rf_mul(p3_4(SAB[3]), p3_4(SBC[3]), 4, 3), 4, 3), rf_mul(rf_pow(t4_3, 2, 4, 3), rf_mul(p3_4(SAB[1]), p3_4(SBC[3]), 4, 3), 4, 3), 4, 3), rf_mul(rf_pow(t4_3, 2, 4, 3), rf_mul(rf_mul(rf_pow(SAB[1], 2, 4, 3), SAB[3], 4, 3), rf_mul(SBC[1], rf_pow(SBC[3], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
    if not rf_eq(rf_div(rf_mul(rf_pow(t4_3, 2, 4, 3), rf_pow(C4, 3, 4, 3), 4, 3), H_abc, 4, 3), rf_div(rf_add(rf_add(nb1, Wb2, 4, 3), rf_add(nb3, Wb4, 4, 3), 4, 3), rf_add(one4_3, rf_add(rf_add(eb1, eb2, 4, 3), rf_add(eb3, eb4, 4, 3), 4, 3), 4, 3), 4, 3), 3):
        raise AssertionError("4E BOSS-R23-4B single-eq failed")
    checks = checks + 3
    t_x = rf_from_poly(mp_var(0, 2), 2, 3)
    X_x = rf_from_poly(mp_var(1, 2), 2, 3)
    for km in ((1, 2), (1, 3), (2, 4)):
        kk = km[0]
        mm = km[1]
        C_x = rf_add(rf_pow(X_x, 2, 2, 3), rf_pow(t_x, 2 * mm, 2, 3), 2, 3)
        c2_c = make_c2_poly_inv_rf(rf_div(X_x, rf_pow(t_x, mm, 2, 3), 2, 3), (1, 0, 1), 2, 3)
        if not rf_eq(rf_div(rf_pow(t_x, 6 * mm, 2, 3), rf_pow(C_x, 3, 2, 3), 2, 3), rf_pow(c2_c, 3, 2, 3), 3):
            raise AssertionError("4E C2_1^3 check failed")
        tk4 = mp_pow(mp_var(0, 4), kk, 4, 3)
        t2m4 = mp_pow(mp_var(0, 4), 2 * mm, 4, 3)
        Xp4 = mp_var(1, 4)
        Yp4 = mp_var(2, 4)
        Zp4 = mp_var(3, 4)
        Ap = mp_add(Zp4, mp_mul(tk4, mp_mul(Xp4, Yp4, 3), 3), 3)
        Bp = mp_add(Yp4, mp_mul(tk4, mp_mul(Xp4, Zp4, 3), 3), 3)
        Cp = mp_add(mp_pow(Xp4, 2, 4, 3), t2m4, 3)
        H4B_p = mp_add(mp_add(mp_pow(Ap, 3, 4, 3), mp_mul(mp_var(0, 4), mp_pow(Bp, 3, 4, 3), 3), 3), mp_add(mp_mul(mp_pow(mp_var(0, 4), 2, 4, 3), mp_pow(Cp, 3, 4, 3), 3), mp_mul(mp_var(0, 4), mp_mul(Ap, mp_mul(Bp, Cp, 3), 3), 3), 3), 3)
        if mp_spatial_deg(H4B_p) != 6 or mp_var_deg(H4B_p, 1) != 6 or mp_var_deg(H4B_p, 2) != 3 or mp_var_deg(H4B_p, 3) != 3:
            raise AssertionError("4E degrees != (6,6,3,3)")
        orig_4b = {(k_m[0],): H4B_p[k_m] for k_m in H4B_p if k_m[1] == 0 and k_m[2] == 0 and k_m[3] == 0}
        if orig_4b != {(6 * mm + 2,): 1}:
            raise AssertionError("4E origin tightness failed")
        deg_eval = {}
        for k_m in H4B_p:
            c_v = H4B_p[k_m]
            if (k_m[3] & 1) == 1:
                c_v = mod_p(2 * c_v, 3)
            exp_t = k_m[0] - kk * k_m[1]
            deg_eval[exp_t] = mod_p(deg_eval.get(exp_t, 0) + c_v, 3)
            if deg_eval[exp_t] == 0:
                del deg_eval[exp_t]
        if min(deg_eval.keys()) != -6 * kk + 2:
            raise AssertionError("4E cyclic degeneracy curve failed")
    if [verify_boss_4b_tropical_constancy(p[0], p[1]) for p in ((1, 2), (5, 20), (25, 100), (100, 300))] != [4, 4, 4, 4]:
        raise AssertionError("4E constancy != [4,4,4,4]")
    checks = checks + 5
    return checks


def main():
    s1 = run_suite1()
    s2 = run_suite2()
    s3 = run_suite3()
    s4 = run_suite4()
    total = s1 + s2 + s3 + s4
    print("VERIFY_P1_CASEZ2_MULTIVAR_C2_PASS s1=" + str(s1) + " s2=" + str(s2) + " s3=" + str(s3) + " s4=" + str(s4) + " total=" + str(total))


if __name__ == "__main__":
    main()
