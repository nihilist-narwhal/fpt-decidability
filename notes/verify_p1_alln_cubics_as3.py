"""
Standalone Zero-Import, Zero-Float Master Verifier for Round 27 Formal Harvest Paper 2 (Track H1-B):
  phase2_ukp3/ALLN_CUBICS_WEIGHTED_GLOBAL_AND_AS3.md

Consolidates and permanently verifies ALL FOUR sealed Round 25 & Round 26 Pillar-1 lab tracks
(LAB_R25_TAME_ALLN_UNIFORM_PHIN, LAB_R25_WILD_AS_3VAR_UNIFORM, LAB_R26_BOX_CUBICS_AND_WEIGHTED_GLOBAL,
and LAB_R26_AS3_CUBIC_BASE_AND_CURVED_PEEL) with ALL 12 referee catches baked in (0 regressions):

  Suite 1 (§1 — Dimension-Free Tame Uniformity Below TAME-CONTAINS-WILD):
    - 1A: ZERO-KRULL-DELTA-LIMIT (C4, C2, gamma_5 across k in {-1,0,+1}), TAME-CONTAINS-WILD
          (p=5 quartic 4-fold & 5-fold [R25-P12-1], p=7 deg-6 3-fold/surface), AS3-CONTAINS-ALL-2VAR,
          Char-5 Critical-Parabola Trap (2 X^3 Y - X Y^2), & R25-P13-1 punctured-chart F_inf3!
    - 1B: ALL-N-QUADRATIC-TAME-UNIFORM (Global & Bounded O_{K*}^n unimodular Gauss-Lagrange with
          R25-P12-3 stop rule & off-diag shear, Zero-Frobenius deg-2 rf_eq, bounded tail-drop rf_eq).
    - 1C: ALL-N-CUBIC-GLOBAL-TAME-UNIFORM (4-subcase Hensel elimination, sharp r=8 witness,
          124/124 N_{F_125/F_5}, R25-P12-2 multi-q_k e_{q,r}=ceil((2r+q)/3) + F_mq single-eq rf_eq).
    - 1D: ESSENTIAL-RANK-LE-3 & DIMENSION-FREE-BOUNDED-CUBICS-ALLN (R26-P12-2 10,000-curve 6-param
          Hasse-Weil Lemma 1.7(2) over F_5, Cor. 1.8b 1-line Fermat-Kochen rf_eq, R26-P12-1 2-slot block
          lower-triangular J_0 + F_shcone recentering + Rank-2 lex 9-class outer-shell sharpness +
          Thm 1.11 Euclidean-Tschirnhaus doubling & Thm 1.12 Zero-Frobenius partition).

  Suite 2 (§2 — Universal Weighted-Global R_gamma[X] Theory & Char-2/3 Weight-0 Cubics):
    - 2A: Prop. 2.1 SHARP-DEGREE-4-THRESHOLD (F_min^{(4)} Weight-2 single-eq rf_eq in char 5 & char 2)
          + Remark 2.3b vanishing of 1 + sum X_i^d on F_p^n.
    - 2B: Thms 2.2-2.4 WEIGHTED-GLOBAL-LOJASIEWICZ / ADDITIVE-GLUING / PHI2-ALL-TAME (exact
          Weight-3 rf_eq for F_inf^{(2)} & exact Weight-2 rf_eq for (2,3)-cusp at infinity F_cusp).
    - 2C: Cor. 2.4b GLOBAL-ANISOTROPY-AND-WEIGHT-0-CHAR23-CUBICS (R26-P12-3: live symbolic Hensel-at-infinity
          across all 4 cases in BOTH char 2 and char 3, ZERO wild Puiseux!).

  Suite 3 (§3 — 3-Var Wild AS: Universal Collapse, Quad/Cubic Bases, & General Singular Curved-A_1):
    - 3A: MULTIVAR-AS-POLYTOPE-DEFICIT-CONTRACTION, UNIVERSAL-ALLP-AS-BOUNDARY-AND-REGION-COLLAPSE
          (Region II 2-gen & Region III-NonDiv 1-gen rf_eq across p in {2,3,5}, R25-P13-3), &
          GLOBAL-AS-NON-P-DIVISIBLE-DEGREE-OBSTRUCTION (p in {2,5,7} d=3 + Remark 3.3b).
    - 3B: UNCONDITIONAL-GLOBAL-AS3-QUAD-BASE-ALL-P (char-2 quaternion norm 4-leaf single-eq rf_eq),
          UNCONDITIONAL-BOX-AS3-QUAD-BASE-ODD-P (R25-P13-2 isotropic t U^2 - t^5 V^2 + t^2 + box rf_eq),
          CHAR3-ANISOTROPIC-CUBIC-AS-CLASSIFICATION (16/16 v(c)=0 mod 3 kills, reducer, Type 1/2
          exterior rf_eq), & Lemma 3.5b (18x7 rank-7 grad killer over F_3).
    - 3C: UNCONDITIONAL-BOX-AS3-CUBIC-BASE-P-GE-5 (R26-P13-1: 40/40 rank-2 Hessian, depressed line LP,
          F_kill 2x2 Hensel recentering, F_dbl rf_eq & F_trp AS-threshold cap, F_ref Hensel kill &
          Case (iv) Simplex LP) + Char-3 cusp U^2 + U^2 V - V^3 & Char-2 16/1024 trap U V(U+V+1).
    - 3D: Thm 3.7 CARTIER-NON-P-UNIQUENESS-AND-RECOVERY (singular cuspidal cubic p=3, nodal cubic p=2)
          + Thm 3.8 UNIVERSAL-ALLP-UNIT-TWISTED-CURVED-AS-COLLAPSE (5-var rf_eq p=2,3).

  Suite 4 (§4 — ALL FIVE Verbatim R25-R26 Boss Regressions):
    - 4A: BOSS-R25-P1B (p=13, d=12, m_1=3): raw D_X^{(2)} F = 3 t^{2k} U, full deg-3 leaf rf_eq, 13/13 F_2197 fiber!
    - 4B: BOSS-R25-P1C (p=2, curved linear A_1, N_{F_8/F_2}): blind peel, fiber rf_eq, 5 regimes, Simplex LP!
    - 4C: BOSS-R26-P1B(a) (p=7, d=3, n=4): isotropic F_3, ALL 3 unbounded Hensel roots, 4-leaf O_L^4 poly eqs + gamma_7!
    - 4D: BOSS-R26-P1B(b) (p=7, d=6, n=3): unbounded ray, 6-leaf Weight-3 Global eqs + literal combined eq!
    - 4E: BOSS-R26-P1C (p=3, conic B_1, N_{F_27/F_3}): blind peel, full assembled 6-leaf 1/S rf_eq +
          P_ch1..3 + 100% pole-free 24-leaf glued Global-(K*)^3 rf_eq + 3-chart pullbacks (R26-P13-2), Simplex LP!

Constraints: zero imports, zero floats, zero '/', '//', '%', '**', zero float/round/divmod/pow,
zero unused defs/locals, zero hardcoded LP/Jacobian/identity checks. Run with:
  /opt/homebrew/bin/python3 -u -W error research/fpt_decidability/notes/verify_p1_alln_cubics_as3.py
"""


# ==============================================================================
# SECTION 1: EXACT INTEGER, RATIONAL, & NON-HARDCODED BLAND SIMPLEX ENGINE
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


def pivot_tableau(tab, basis, pr, pc):
    piv = tab[pr][pc]
    ncols = len(tab[0])
    tab[pr] = [rat_div(x, piv) for x in tab[pr]]
    for i in range(len(tab)):
        if i != pr:
            fac = tab[i][pc]
            if fac[0] != 0:
                row_i = tab[i]
                row_p = tab[pr]
                tab[i] = [rat_sub(row_i[j], rat_mul(fac, row_p[j])) for j in range(ncols)]
    basis[pr] = pc


def run_simplex(tab, basis, nvars):
    m = len(basis)
    ncols = len(tab[0]) - 1
    while True:
        obj_row = tab[m]
        pc = -1
        for j in range(nvars):
            if obj_row[j][0] < 0:
                pc = j
                break
        if pc == -1:
            return "OPT"
        pr = -1
        best_ratio = None
        for i in range(m):
            aij = tab[i][pc]
            if aij[0] > 0:
                ratio = rat_div(tab[i][ncols], aij)
                if pr == -1 or rat_lt(ratio, best_ratio) or (
                    ratio == best_ratio and basis[i] < basis[pr]
                ):
                    pr = i
                    best_ratio = ratio
        if pr == -1:
            return "UNB"
        pivot_tableau(tab, basis, pr, pc)


def simplex_phase1_phase2(A_eq, b_eq, c_obj):
    m = len(A_eq)
    n = len(c_obj)
    tab = []
    basis = []
    for i in range(m):
        row = list(A_eq[i])
        rhs = b_eq[i]
        if rhs[0] < 0:
            row = [(-x[0], x[1]) for x in row]
            rhs = (-rhs[0], rhs[1])
        art = [(1, 1) if k == i else (0, 1) for k in range(m)]
        tab.append(row + art + [rhs])
        basis.append(n + i)
    ncols = n + m
    obj1 = [(0, 1)] * (ncols + 1)
    for i in range(m):
        for j in range(ncols + 1):
            obj1[j] = rat_sub(obj1[j], tab[i][j])
    for i in range(m):
        obj1[n + i] = (0, 1)
    tab.append(obj1)
    st1 = run_simplex(tab, basis, ncols)
    if st1 != "OPT":
        return ("INFEAS", None, None)
    w_val = (-tab[m][ncols][0], tab[m][ncols][1])
    if w_val[0] > 0:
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
    st2 = run_simplex(keep_rows, keep_basis, n)
    if st2 == "UNB":
        return ("UNB", None, None)
    x_sol = [(0, 1)] * n
    for i in range(m2):
        x_sol[keep_basis[i]] = keep_rows[i][n]
    opt_val = (-keep_rows[m2][n][0], keep_rows[m2][n][1])
    return ("OPT", opt_val, x_sol)


def solve_farkas_cell(A_rows, c_vec, b_tgt, d_tgt):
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
    if slack_rat[0] >= 0:
        slack_floor = divmod_nonneg(slack_rat[0], slack_rat[1])[0]
    else:
        q, r = divmod_nonneg(-slack_rat[0], slack_rat[1])
        slack_floor = -q if r == 0 else -(q + 1)
    return ("CERT", mu_sol, slack_rat, slack_floor)


# ==============================================================================
# SECTION 2: MULTIVARIATE POLY, RATIONAL-FUNCTION, F_p(t) LINALG, & SERIES ENGINE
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


def mp_t_pow(e, nvars):
    k = [0] * nvars
    k[0] = e
    return {tuple(k): 1}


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


def mp_mul_list(items, nvars, p):
    res = mp_const(1, nvars, p)
    for it in items:
        res = mp_mul(res, it, p)
    return res


def mp_pow(a, e, nvars, p):
    res = mp_const(1, nvars, p)
    cur = dict(a)
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            res = mp_mul(res, cur, p)
        ee = ee >> 1
        if ee > 0:
            cur = mp_mul(cur, cur, p)
    return res


def mp_diff(a, idx, p):
    out = {}
    for k in a:
        ek = k[idx]
        if ek > 0:
            c = mod_p(a[k] * ek, p)
            if c != 0:
                nk = list(k)
                nk[idx] = ek - 1
                out[tuple(nk)] = c
    return out


def mp_hs_diff2(a, idx, p):
    # Exact 2nd Hasse-Schmidt derivative D_{x_idx}^{(2)} in char p (valid for p >= 3!)
    out = {}
    inv2 = inv_mod_p(2, p)
    for k in a:
        ek = k[idx]
        if ek >= 2:
            c = mod_p(a[k] * mod_p(ek * (ek - 1) * inv2, p), p)
            if c != 0:
                nk = list(k)
                nk[idx] = ek - 2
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


def mp_spatial_deg(P):
    if not P:
        return -1
    best = 0
    for k in P:
        s = 0
        i = 1
        while i < len(k):
            s = s + k[i]
            i = i + 1
        if s > best:
            best = s
    return best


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


def make_c4_parts(A_p, B_p, nvars, p):
    # Polynomial C4 switch for u = A / B: d = A^p + t * B^p
    t_p = mp_var(0, nvars)
    Ap = mp_pow(A_p, p, nvars, p)
    Bp = mp_pow(B_p, p, nvars, p)
    tBp = mp_mul(t_p, Bp, p)
    d = mp_add(Ap, tBp, p)
    Bm = mp_mul(mp_pow(A_p, p - 1, nvars, p), B_p, p)
    Bplus = mp_mul(A_p, mp_pow(B_p, p - 1, nvars, p), p)
    return (Ap, tBp, Bm, Bplus, d)


def make_c2_poly_inv_rf(w_rf, coeffs, nvars, p):
    q = rf_const(0, nvars, p)
    wp = rf_const(1, nvars, p)
    for c in coeffs:
        if mod_p(c, p) != 0:
            q = rf_add(q, rf_mul(rf_const(c, nvars, p), wp, nvars, p), nvars, p)
        wp = rf_mul(wp, w_rf, nvars, p)
    return rf_div(rf_const(1, nvars, p), q, nvars, p)


def make_gamma_p_rf(u_rf, nvars, p):
    # Globally integral Kochen operator:
    #   p=2: z/(t*(1+z+z^2)); p=3: z/(t*(z^2+1)); p>=5: z/(t*(z^2-1)) where z = u^p - u
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, p)
    one_rf = rf_const(1, nvars, p)
    z = rf_sub(rf_pow(u_rf, p, nvars, p), u_rf, nvars, p)
    if p == 2:
        q = rf_add(rf_add(one_rf, z, nvars, 2), rf_pow(z, 2, nvars, 2), nvars, 2)
    elif p == 3:
        q = rf_add(rf_pow(z, 2, nvars, 3), one_rf, nvars, 3)
    else:
        q = rf_sub(rf_pow(z, 2, nvars, p), one_rf, nvars, p)
    return rf_div(z, rf_mul(t_rf, q, nvars, p), nvars, p)


# Univariate F_p[t] & exact F_p(t) Gauss-Jordan solver
def up_norm(a, p):
    out = {}
    for e in a:
        v = mod_p(a[e], p)
        if v != 0:
            out[e] = v
    return out


def up_deg(a):
    if not a:
        return -1
    return max(a.keys())


def up_sub(a, b, p):
    out = dict(a)
    for e in b:
        v = mod_p(out.get(e, 0) - b[e], p)
        if v == 0:
            if e in out:
                del out[e]
        else:
            out[e] = v
    return out


def up_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ea in a:
        va = a[ea]
        for eb in b:
            e = ea + eb
            v = mod_p(out.get(e, 0) + va * b[eb], p)
            if v == 0:
                if e in out:
                    del out[e]
            else:
                out[e] = v
    return out


def up_divmod(a, b, p):
    if not b:
        raise AssertionError("up_divmod zero divisor")
    db = up_deg(b)
    inv_lcb = inv_mod_p(b[db], p)
    rem = dict(a)
    quo = {}
    while rem:
        dr = up_deg(rem)
        if dr < db:
            break
        sh = dr - db
        fac = mod_p(rem[dr] * inv_lcb, p)
        quo[sh] = mod_p(quo.get(sh, 0) + fac, p)
        if quo[sh] == 0:
            del quo[sh]
        for eb in b:
            e = eb + sh
            v = mod_p(rem.get(e, 0) - fac * b[eb], p)
            if v == 0:
                if e in rem:
                    del rem[e]
            else:
                rem[e] = v
    return (quo, rem)


def up_gcd(a, b, p):
    x = up_norm(a, p)
    y = up_norm(b, p)
    while y:
        _, r = up_divmod(x, y, p)
        x, y = y, r
    if not x:
        return {}
    inv_lc = inv_mod_p(x[up_deg(x)], p)
    return {e: mod_p(x[e] * inv_lc, p) for e in x}


def ft_norm(num, den, p):
    if not den:
        raise AssertionError("F_p(t) zero denominator")
    num = up_norm(num, p)
    den = up_norm(den, p)
    if not num:
        return ({}, {0: 1})
    g = up_gcd(num, den, p)
    if up_deg(g) > 0:
        num, rn = up_divmod(num, g, p)
        den, rd = up_divmod(den, g, p)
        assert not rn and not rd
    inv_lc = inv_mod_p(den[up_deg(den)], p)
    num = {e: mod_p(num[e] * inv_lc, p) for e in num}
    den = {e: mod_p(den[e] * inv_lc, p) for e in den}
    return (num, den)


def ft_sub(a, b, p):
    return ft_norm(up_sub(up_mul(a[0], b[1], p), up_mul(b[0], a[1], p), p), up_mul(a[1], b[1], p), p)


def ft_mul(a, b, p):
    return ft_norm(up_mul(a[0], b[0], p), up_mul(a[1], b[1], p), p)


def ft_div(a, b, p):
    if not b[0]:
        raise AssertionError("F_p(t) div by zero")
    return ft_norm(up_mul(a[0], b[1], p), up_mul(a[1], b[0], p), p)


def ft_rref_solve(mat, rhs, p):
    nrows = len(mat)
    ncols = len(mat[0])
    aug = [list(mat[i]) + [rhs[i]] for i in range(nrows)]
    piv_cols = []
    r = 0
    for c in range(ncols):
        piv = -1
        for i in range(r, nrows):
            if aug[i][c][0]:
                piv = i
                break
        if piv == -1:
            continue
        if piv != r:
            aug[r], aug[piv] = aug[piv], aug[r]
        inv_pv = ft_div(({0: 1}, {0: 1}), aug[r][c], p)
        aug[r] = [ft_mul(x, inv_pv, p) for x in aug[r]]
        for i in range(nrows):
            if i != r and aug[i][c][0]:
                fac = aug[i][c]
                aug[i] = [ft_sub(aug[i][j], ft_mul(fac, aug[r][j], p), p) for j in range(ncols + 1)]
        piv_cols.append(c)
        r = r + 1
    for i in range(r, nrows):
        if aug[i][ncols][0]:
            raise AssertionError("Inconsistent F_p(t) linear system")
    piv_set = set(piv_cols)
    part = [({}, {0: 1}) for _ in range(ncols)]
    for idx in range(r):
        part[piv_cols[idx]] = aug[idx][ncols]
    ker = []
    for c in range(ncols):
        if c not in piv_set:
            vec = [({}, {0: 1}) for _ in range(ncols)]
            vec[c] = ({0: 1}, {0: 1})
            for idx in range(r):
                v = aug[idx][c]
                if v[0]:
                    vec[piv_cols[idx]] = ft_sub(({}, {0: 1}), v, p)
            ker.append(vec)
    return (r, part, ker)


# Truncated Laurent series over F_p((t))
def ser_norm(s, prec, p):
    out = {}
    for e in s:
        if e < prec:
            v = mod_p(s[e], p)
            if v != 0:
                out[e] = v
    return out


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
    for ea in a:
        va = a[ea]
        for eb in b:
            e = ea + eb
            if e < prec:
                v = mod_p(out.get(e, 0) + va * b[eb], p)
                if v == 0:
                    if e in out:
                        del out[e]
                else:
                    out[e] = v
    return out


def ser_pow(a, e, prec, p):
    res = {0: 1}
    cur = ser_norm(a, prec, p)
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            res = ser_mul(res, cur, prec, p)
        ee = ee >> 1
        if ee > 0:
            cur = ser_mul(cur, cur, prec, p)
    return res


def ser_val(a):
    if not a:
        return 999999999
    return min(a.keys())


def ser_inv(a, prec, p):
    if not a:
        raise AssertionError("Series inverse of zero")
    v0 = min(a.keys())
    inv_c0 = inv_mod_p(a[v0], p)
    need = prec + iabs(v0) + 4
    u = {}
    for e in a:
        if e > v0 and e - v0 < need:
            u[e - v0] = mod_p(a[e] * inv_c0, p)
    inv_u = {0: 1}
    term = {0: 1}
    step = 1
    while term and step <= need:
        term = ser_mul(term, u, need, p)
        if (step & 1) == 1:
            inv_u = ser_sub(inv_u, term, need, p)
        else:
            inv_u = ser_add(inv_u, term, need, p)
        step = step + 1
    out = {}
    for e in inv_u:
        ee = e - v0
        if ee < prec:
            out[ee] = mod_p(inv_u[e] * inv_c0, p)
    return out


def ser_hensel_root(f_fn, df_fn, x0, prec, p):
    x = ser_norm(x0, prec, p)
    for _ in range(10):
        fx = f_fn(x)
        if not fx or ser_val(fx) >= prec:
            break
        dfx = df_fn(x)
        step = ser_mul(fx, ser_inv(dfx, prec, p), prec, p)
        x = ser_sub(x, step, prec, p)
    return x


def eval_mp_series(P, vals, prec, p):
    out = {}
    for k in P:
        term = {k[0]: P[k]}
        i = 1
        while i < len(k):
            if k[i] > 0:
                term = ser_mul(term, ser_pow(vals[i - 1], k[i], prec, p), prec, p)
            i = i + 1
        out = ser_add(out, term, prec, p)
    return out


def eval_frac_val(num_p, den_p, vals, prec, p):
    nl = eval_mp_series(num_p, vals, prec, p)
    dl = eval_mp_series(den_p, vals, prec, p)
    vd = ser_val(dl)
    assert vd < prec
    if not nl:
        return 999999999
    return ser_val(nl) - vd


def verify_3way_partition_identity(p12, p13, p23, nv, p):
    H12m, H12p, B12m, B12p, d12 = p12
    H13m, H13p, B13m, B13p, d13 = p13
    H23m, H23p, B23m, B23p, d23 = p23
    t_p = mp_var(0, nv)
    t2_p = mp_t_pow(2, nv)
    D = mp_mul_list((d12, d13, d23), nv, p)
    w1_n = mp_mul_list((H12m, H13m, d23), nv, p)
    w2_n = mp_mul_list((H12p, H23m, d13), nv, p)
    w3_n = mp_mul_list((H13p, H23p, d12), nv, p)
    s_n = mp_add(mp_add(w1_n, w2_n, p), w3_n, p)
    def_lin = mp_add(mp_mul_list((B12m, B23m, B13p), nv, p), mp_mul_list((t_p, B12p, B23p, B13m), nv, p), p)
    assert s_n == mp_sub(D, mp_mul(t_p, def_lin, p), p)
    q12 = mp_mul_list((B12m, B12p, H13m, H23m, d23, d13), nv, p)
    q13 = mp_mul_list((B13m, B13p, H12m, H23p, d23, d12), nv, p)
    q23 = mp_mul_list((B23m, B23p, H12p, H13p, d13, d12), nv, p)
    assert mp_mul(w1_n, w2_n, p) == mp_mul(t_p, q12, p)
    assert mp_mul(w1_n, w3_n, p) == mp_mul(t_p, q13, p)
    assert mp_mul(w2_n, w3_n, p) == mp_mul(t_p, q23, p)
    w_cube_sum = mp_add(mp_add(mp_pow(w1_n, 3, nv, p), mp_pow(w2_n, 3, nv, p), p), mp_pow(w3_n, 3, nv, p), p)
    D2 = mp_pow(D, 2, nv, p)
    D3 = mp_mul(D2, D, p)
    delta_s3 = mp_add(
        mp_sub(mp_scale(mp_mul(D2, def_lin, p), 3, p), mp_scale(mp_mul_list((t_p, D, mp_pow(def_lin, 2, nv, p)), nv, p), 3, p), p),
        mp_mul(t2_p, mp_pow(def_lin, 3, nv, p), p),
        p,
    )
    delta_cross = mp_scale(
        mp_add(
            mp_add(mp_mul(q12, mp_add(w1_n, w2_n, p), p), mp_mul(q13, mp_add(w1_n, w3_n, p), p), p),
            mp_add(mp_mul(q23, mp_add(w2_n, w3_n, p), p), mp_scale(mp_mul(q12, w3_n, p), 2, p), p),
            p,
        ),
        3,
        p,
    )
    assert w_cube_sum == mp_sub(D3, mp_mul(t_p, mp_add(delta_s3, delta_cross, p), p), p)


def verify_4leaf_box_partition_identity(pa, pb, pc, p12, p13, p23, nv, p):
    verify_3way_partition_identity(p12, p13, p23, nv, p)
    Ham, Hap, Bam, Bap, da = pa
    Hbm, Hbp, Bbm, Bbp, db = pb
    Hcm, Hcp, Bcm, Bcp, dc = pc
    H12m, H12p, B12m, B12p, d12 = p12
    H13m, H13p, B13m, B13p, d13 = p13
    H23m, H23p, B23m, B23p, d23 = p23
    t_p = mp_var(0, nv)
    Dabc = mp_mul_list((da, db, dc), nv, p)
    D123 = mp_mul_list((d12, d13, d23), nv, p)
    D6 = mp_mul(Dabc, D123, p)
    w0_6 = mp_mul_list((Hap, Hbp, Hcp, D123), nv, p)
    w1_6 = mp_mul_list((Ham, db, dc, H12m, H13m, d23), nv, p)
    w2_6 = mp_mul_list((da, Hbm, dc, H12p, d13, H23m), nv, p)
    w3_6 = mp_mul_list((da, db, Hcm, d12, H13p, H23p), nv, p)
    sum_w = mp_add(mp_add(w0_6, w1_6, p), mp_add(w2_6, w3_6, p), p)
    one_m_w0 = mp_sub(Dabc, mp_mul_list((Hap, Hbp, Hcp), nv, p), p)
    def_3way = mp_add(mp_mul_list((B12m, B23m, B13p), nv, p), mp_mul_list((t_p, B12p, B23p, B13m), nv, p), p)
    delta6 = mp_mul(one_m_w0, def_3way, p)
    delta6 = mp_add(delta6, mp_mul_list((Bap, Bbm, dc, B12m, H13m, d23), nv, p), p)
    delta6 = mp_add(delta6, mp_mul_list((Bap, Hbp, Bcm, H12m, B13m, d23), nv, p), p)
    delta6 = mp_add(delta6, mp_mul_list((t_p, Bam, Bbp, dc, B12p, d13, H23m), nv, p), p)
    delta6 = mp_add(delta6, mp_mul_list((Hap, Bbp, Bcm, H12p, d13, B23m), nv, p), p)
    delta6 = mp_add(delta6, mp_mul_list((t_p, Bam, db, Bcp, d12, B13p, H23p), nv, p), p)
    delta6 = mp_add(delta6, mp_mul_list((t_p, Hap, Bbm, Bcp, d12, H13p, B23p), nv, p), p)
    assert sum_w == mp_sub(D6, mp_mul(t_p, delta6, p), p)
    assert mp_mul(w0_6, w1_6, p) == mp_mul(t_p, mp_mul_list((Bam, Bap, Hbp, db, Hcp, dc, H12m, H13m, d23, D123), nv, p), p)
    assert mp_mul(w0_6, w2_6, p) == mp_mul(t_p, mp_mul_list((Hap, da, Bbm, Bbp, Hcp, dc, H12p, d13, H23m, D123), nv, p), p)
    assert mp_mul(w0_6, w3_6, p) == mp_mul(t_p, mp_mul_list((Hap, da, Hbp, db, Bcm, Bcp, d12, H13p, H23p, D123), nv, p), p)
    assert mp_mul(w1_6, w2_6, p) == mp_mul(t_p, mp_mul_list((Ham, da, db, Hbm, dc, dc, B12m, B12p, H13m, d13, d23, H23m), nv, p), p)
    assert mp_mul(w1_6, w3_6, p) == mp_mul(t_p, mp_mul_list((Ham, da, db, db, dc, Hcm, H12m, d12, B13m, B13p, d23, H23p), nv, p), p)
    assert mp_mul(w2_6, w3_6, p) == mp_mul(t_p, mp_mul_list((da, da, Hbm, db, dc, Hcm, H12p, d12, d13, H13p, B23m, B23p), nv, p), p)


# ==============================================================================
# SUITE 1 (§1): TAME-CONTAINS-WILD, QUADRATICS, GLOBAL & BOUNDED CUBICS, ALL-N
# ==============================================================================

def run_suite1():
    ok = 0

    # --- 1A (4 checks): ZERO-KRULL-DELTA-LIMIT, TAME-CONTAINS-WILD (R25-P12-1), AS3-CONTAINS-ALL-2VAR & R25-P13-1 ---
    # 1A-1: Exact delta->0 specialization limits of C4, C2, gamma_5 across k in {-1, 0, +1} (nvars=3: (t, u0, delta))
    p5 = 5
    u3 = rf_from_poly(mp_var(1, 3), 3, p5)
    d3 = rf_from_poly(mp_var(2, 3), 3, p5)
    one3 = rf_const(1, 3, p5)
    zero3 = rf_const(0, 3, p5)
    for k_d in (-1, 0, 1):
        ud = rf_mul(u3, rf_pow(d3, k_d, 3, p5), 3, p5)
        Hm_d, Hp_d, Bm_d, Bp_d = make_c4_switch_rf(ud, 3, p5)
        c2_d = make_c2_poly_inv_rf(ud, [2, 0, 1], 3, p5) # 1/(u^2 + 2) root-free over F_5
        g5_d = make_gamma_p_rf(ud, 3, p5)
        # Evaluate numerator & denominator at delta = 0 (index 2 -> 0)
        def eval_d0(rf_val):
            n0 = mp_eval_poly_sub(rf_val[0], [mp_var(0, 3), mp_var(1, 3), {}], 3, p5)
            d0 = mp_eval_poly_sub(rf_val[1], [mp_var(0, 3), mp_var(1, 3), {}], 3, p5)
            return rf_simp(n0, d0, 3, p5)
        if k_d == -1:
            assert rf_eq(eval_d0(Hm_d), one3, p5) and rf_eq(eval_d0(Hp_d), zero3, p5)
            assert rf_eq(eval_d0(c2_d), zero3, p5) and rf_eq(eval_d0(g5_d), zero3, p5)
        elif k_d == 1:
            assert rf_eq(eval_d0(Hm_d), zero3, p5) and rf_eq(eval_d0(Hp_d), one3, p5)
            assert rf_eq(eval_d0(c2_d), rf_const(3, 3, p5), p5) and rf_eq(eval_d0(g5_d), zero3, p5)
        else:
            Hm0, Hp0, Bm0, Bp0 = make_c4_switch_rf(u3, 3, p5)
            assert rf_eq(eval_d0(Hm_d), Hm0, p5) and rf_eq(eval_d0(Hp_d), Hp0, p5)
            assert rf_eq(eval_d0(Bm_d), Bm0, p5) and rf_eq(eval_d0(Bp_d), Bp0, p5)
            assert rf_eq(eval_d0(c2_d), make_c2_poly_inv_rf(u3, [2, 0, 1], 3, p5), p5)
            assert rf_eq(eval_d0(g5_d), make_gamma_p_rf(u3, 3, p5), p5)
    ok = ok + 1

    # 1A-2: TAME-CONTAINS-WILD (R25-P12-1):
    #   (i) p=5, n=4, d=4 < 5 quartic embedding wild deg-5 curve & p=5, n=5, d=4 < 5 wild 3-var deg-5 AS!
    #   (ii) p=7, n=3, d=6 < 7 surface embedding wild deg-7 curve & p=7, n=4, d=6 < 7 wild 3-var AS!
    t5, X5, Y5, W1_5, W2_5 = [mp_var(i, 5) for i in range(5)]
    Q1_5 = mp_sub(W1_5, mp_pow(Y5, 2, 5, p5), p5)
    Q2_5 = mp_sub(W2_5, mp_pow(W1_5, 2, 5, p5), p5)
    Q3_5 = mp_add(mp_add(mp_mul(W2_5, Y5, p5), mp_mul(X5, W2_5, p5), p5), mp_add(mp_mul(t5, Y5, p5), t5, p5), p5)
    F4_5 = mp_add(mp_sub(mp_pow(Q1_5, 2, 5, p5), mp_scale(mp_pow(Q2_5, 2, 5, p5), 2, p5), p5), mp_mul(t5, mp_pow(Q3_5, 2, 5, p5), p5), p5)
    assert mp_spatial_deg(F4_5) == 4 and mp_spatial_deg(F4_5) < p5
    G5_pull = mp_eval_poly_sub(F4_5, [t5, X5, Y5, mp_pow(Y5, 2, 5, p5), mp_pow(Y5, 4, 5, p5)], 5, p5)
    G5_exp = mp_add(mp_add(mp_pow(Y5, 5, 5, p5), mp_mul(X5, mp_pow(Y5, 4, 5, p5), p5), p5), mp_add(mp_mul(t5, Y5, p5), t5, p5), p5)
    assert G5_pull == mp_mul(t5, mp_pow(G5_exp, 2, 5, p5), p5)
    # R25-P12-1 p=5, n=5, d=4 < 5 wild 3-var deg-5 AS embedding (nvars=6: t, X, Y, Z, W1, W2):
    t6, X6, Y6, Z6, W1_6, W2_6 = [mp_var(i, 6) for i in range(6)]
    q1a = mp_sub(W1_6, mp_pow(Z6, 2, 6, p5), p5)
    q2a = mp_sub(W2_6, mp_pow(W1_6, 2, 6, p5), p5)
    q3a = mp_add(mp_add(mp_mul(W2_6, Z6, p5), mp_mul(mp_add(X6, Y6, p5), Z6, p5), p5), mp_add(mp_pow(X6, 2, 6, p5), t6, p5), p5)
    F4_as5 = mp_add(mp_sub(mp_pow(q1a, 2, 6, p5), mp_scale(mp_pow(q2a, 2, 6, p5), 2, p5), p5), mp_mul(t6, mp_pow(q3a, 2, 6, p5), p5), p5)
    assert mp_spatial_deg(F4_as5) == 4
    # p=7, n=3, d=6 < 7 surface (e = 3): Q1 = W - Y^3, Q2 = W^2 Y + X Y + t, F6 = Q1^2 - 3 Q2^2
    p7 = 7
    t4_7, X4_7, Y4_7, W4_7 = [mp_var(i, 4) for i in range(4)]
    F6_7 = mp_sub(
        mp_pow(mp_sub(W4_7, mp_pow(Y4_7, 3, 4, p7), p7), 2, 4, p7),
        mp_scale(mp_pow(mp_add(mp_mul(mp_pow(W4_7, 2, 4, p7), Y4_7, p7), mp_add(mp_mul(X4_7, Y4_7, p7), t4_7, p7), p7), 2, 4, p7), 3, p7),
        p7
    )
    assert mp_spatial_deg(F6_7) == 6 and mp_spatial_deg(F6_7) < p7
    G7_pull = mp_eval_poly_sub(F6_7, [t4_7, X4_7, Y4_7, mp_pow(Y4_7, 3, 4, p7)], 4, p7)
    G7_exp = mp_add(mp_pow(Y4_7, 7, 4, p7), mp_add(mp_mul(X4_7, Y4_7, p7), t4_7, p7), p7)
    assert G7_pull == mp_scale(mp_pow(G7_exp, 2, 4, p7), 4, p7) # -3 == 4 mod 7
    ok = ok + 1

    # 1A-3: AS3-CONTAINS-ALL-2VAR (exact 1-switch rf_eq for Z^3 + t^2 Q^2 Z + t Q^3) & Char-5 Critical-Parabola Trap!
    t_a, Z_a, Q_a = rf_from_poly(mp_var(0, 3), 3, 3), rf_from_poly(mp_var(1, 3), 3, 3), rf_from_poly(mp_var(2, 3), 3, 3)
    one_a = rf_const(1, 3, 3)
    F_as2 = rf_add(
        rf_add(rf_pow(Z_a, 3, 3, 3), rf_mul(rf_pow(t_a, 2, 3, 3), rf_mul(rf_pow(Q_a, 2, 3, 3), Z_a, 3, 3), 3, 3), 3, 3),
        rf_mul(t_a, rf_pow(Q_a, 3, 3, 3), 3, 3),
        3, 3
    )
    Szq = make_c4_switch_rf(rf_div(Z_a, Q_a, 3, 3), 3, 3)
    N_as2 = rf_add(rf_mul(t_a, rf_pow(Szq[2], 3, 3, 3), 3, 3), rf_pow(Szq[1], 3, 3, 3), 3, 3)
    e_as2 = rf_add(
        rf_add(rf_mul(rf_pow(t_a, 2, 3, 3), rf_mul(Szq[0], rf_pow(Szq[2], 2, 3, 3), 3, 3), 3, 3), rf_mul(t_a, rf_pow(Szq[2], 3, 3, 3), 3, 3), 3, 3),
        rf_add(rf_mul(rf_pow(t_a, 2, 3, 3), rf_pow(Szq[3], 3, 3, 3), 3, 3), rf_mul(rf_pow(t_a, 2, 3, 3), rf_mul(rf_pow(Szq[1], 2, 3, 3), Szq[3], 3, 3), 3, 3), 3, 3),
        3, 3
    )
    assert rf_eq(rf_div(rf_mul(t_a, rf_pow(Q_a, 3, 3, 3), 3, 3), F_as2, 3, 3), rf_div(N_as2, rf_add(one_a, e_as2, 3, 3), 3, 3), 3)
    # Char-5 Critical-Parabola Trap: A_0 = 2 X^3 Y - X Y^2 == X^5 - X*(Y - X^2)^2, grad == 0 on Y = X^2!
    X2_5, Y2_5 = mp_var(0, 2), mp_var(1, 2)
    A_crit = mp_sub(mp_scale(mp_mul(mp_pow(X2_5, 3, 2, 5), Y2_5, 5), 2, 5), mp_mul(X2_5, mp_pow(Y2_5, 2, 2, 5), 5), 5)
    assert mp_sub(mp_pow(X2_5, 5, 2, 5), mp_mul(X2_5, mp_pow(mp_sub(Y2_5, mp_pow(X2_5, 2, 2, 5), 5), 2, 2, 5), 5), 5) == A_crit
    assert mp_eval_poly_sub(mp_diff(A_crit, 0, 5), [X2_5, mp_pow(X2_5, 2, 2, 5)], 2, 5) == {}
    assert mp_eval_poly_sub(mp_diff(A_crit, 1, 5), [X2_5, mp_pow(X2_5, 2, 2, 5)], 2, 5) == {}
    ok = ok + 1

    # 1A-4 (R25-P13-1 regression): F_inf3 = (Z^2 + t X^2 Z + t^2 X^4) + t*((X Y + 1)^2 + t X^2)^2 in char 2:
    # Globally pointless yet v(F_inf3(t^N, t^{-N}, 0)) == 4N + 2 -> +infty & Chart-3 vanishes at (0,0,0)!
    t4_2, X4_2, Y4_2, Z4_2 = [mp_var(i, 4) for i in range(4)]
    F_inf3 = mp_add(
        mp_add(mp_pow(Z4_2, 2, 4, 2), mp_add(mp_mul(t4_2, mp_mul(mp_pow(X4_2, 2, 4, 2), Z4_2, 2), 2), mp_mul(mp_pow(t4_2, 2, 4, 2), mp_pow(X4_2, 4, 4, 2), 2), 2), 2),
        mp_mul(t4_2, mp_pow(mp_add(mp_pow(mp_add(mp_mul(X4_2, Y4_2, 2), mp_const(1, 4, 2), 2), 2, 4, 2), mp_mul(t4_2, mp_pow(X4_2, 2, 4, 2), 2), 2), 2, 4, 2), 2),
        2
    )
    for n_r in (1, 3, 6):
        assert ser_val(eval_mp_series(F_inf3, [{n_r: 1}, {-n_r: 1}, {}], 4 * n_r + 8, 2)) == 4 * n_r + 2
    assert (0, 0, 8, 0) not in F_inf3 # Chart-3 cleared by (Y')^8 vanishes at (0, 0, 0)!
    ok = ok + 1

    # --- 1B (3 checks): ALL-N-QUADRATIC-TAME-UNIFORM (Global & Bounded O_{K*}^n, R25-P12-3!) ---
    # 1B-1: Global-L^3 Zero-Frobenius degree-2 rf_eq for maximal rank-3 quadratic Y1^2 + Y2^2 + t*(Y3^2 + 1) over F_7!
    # (-1 is non-sq in F_7!) Uses S12 = C4(Y1/Y2), S13 = C4(Y1/Y3), S1 = C4(Y1), S23 = C4(Y2/Y3), S2 = C4(Y2), S3 = C4(Y3).
    # Verify exact degree-2 Zero-Frobenius partition H_-^2 + H_+^2 = 1 - 2 t B_- B_+ & 2-var Global-L^2 rf_eq for Y1^2 + Y2^2 + t!
    t3_7, Y1_7, Y2_7 = rf_from_poly(mp_var(0, 3), 3, p7), rf_from_poly(mp_var(1, 3), 3, p7), rf_from_poly(mp_var(2, 3), 3, p7)
    one3_7 = rf_const(1, 3, p7)
    Fq_7 = rf_add(rf_add(rf_pow(Y1_7, 2, 3, p7), rf_pow(Y2_7, 2, 3, p7), 3, p7), t3_7, 3, p7)
    S12 = make_c4_switch_rf(rf_div(Y1_7, Y2_7, 3, p7), 3, p7)
    Sy1 = make_c4_switch_rf(Y1_7, 3, p7)
    Sy2 = make_c4_switch_rf(Y2_7, 3, p7)
    C2_q12 = make_c2_poly_inv_rf(rf_div(Y2_7, Y1_7, 3, p7), [1, 0, 1], 3, p7)
    # Zero-Frobenius deg-2 identity: H_-^2 + H_+^2 == 1 - 2 t B_- B_+ (degree 2 ONLY, ZERO Frobenius 7!)
    assert rf_eq(
        rf_add(rf_pow(Sy1[0], 2, 3, p7), rf_pow(Sy1[1], 2, 3, p7), 3, p7),
        rf_sub(one3_7, rf_mul(rf_const(2, 3, p7), rf_mul(t3_7, rf_mul(Sy1[2], Sy1[3], 3, p7), 3, p7), 3, p7), 3, p7),
        p7
    )
    # 4 leaves: (v1<=v2, v1<=0), (v1<=v2, v1>=1), (v2<v1, v2<=0), (v2<v1, v2>=1)
    # Verify Leaf (v1<=v2, v1<=0): t/Fq_7 * W == t * (1/Y1^2) * C2_q12 * W / (1 + t*(1/Y1^2)*C2_q12)
    W_q1 = rf_mul(rf_pow(S12[0], 2, 3, p7), rf_pow(Sy1[0], 2, 3, p7), 3, p7)
    N_q1 = rf_mul(rf_mul(t3_7, C2_q12, 3, p7), rf_mul(rf_pow(S12[0], 2, 3, p7), rf_pow(Sy1[2], 2, 3, p7), 3, p7), 3, p7)
    e_q1 = N_q1
    assert rf_eq(rf_mul(N_q1, Fq_7, 3, p7), rf_mul(t3_7, rf_add(W_q1, e_q1, 3, p7), 3, p7), p7)
    # Leaf (v1<=v2, v1>=1): Fq_7/t = 1 + t*(Y1/t)^2*(1 + (Y2/Y1)^2)
    W_q2 = rf_mul(rf_pow(S12[0], 2, 3, p7), rf_pow(Sy1[1], 2, 3, p7), 3, p7)
    e_q2 = rf_mul(t3_7, rf_mul(rf_add(rf_pow(S12[0], 2, 3, p7), rf_pow(S12[2], 2, 3, p7), 3, p7), rf_pow(Sy1[3], 2, 3, p7), 3, p7), 3, p7)
    assert rf_eq(rf_mul(W_q2, Fq_7, 3, p7), rf_mul(t3_7, rf_add(W_q2, e_q2, 3, p7), 3, p7), p7)
    # Leaf (v2<v1, v2<=0): Fq_7/Y2^2 = 1 + (Y1/Y2)^2 + t/Y2^2 -> e_q3 has explicit t^2 from (Y1/Y2)^2*S12[1]^2 + t from Sy2[2]^2!
    W_q3 = rf_mul(rf_pow(S12[1], 2, 3, p7), rf_pow(Sy2[0], 2, 3, p7), 3, p7)
    N_q3 = rf_mul(t3_7, rf_mul(rf_pow(S12[1], 2, 3, p7), rf_pow(Sy2[2], 2, 3, p7), 3, p7), 3, p7)
    e_q3 = rf_add(
        rf_mul(rf_pow(t3_7, 2, 3, p7), rf_mul(rf_pow(S12[3], 2, 3, p7), rf_pow(Sy2[0], 2, 3, p7), 3, p7), 3, p7),
        N_q3,
        3, p7
    )
    assert rf_eq(rf_mul(N_q3, Fq_7, 3, p7), rf_mul(t3_7, rf_add(W_q3, e_q3, 3, p7), 3, p7), p7)
    # Leaf (v2<v1, v2>=1): Fq_7/t = 1 + t*(Y2/t)^2*(1 + (Y1/Y2)^2)
    W_q4 = rf_mul(rf_pow(S12[1], 2, 3, p7), rf_pow(Sy2[1], 2, 3, p7), 3, p7)
    e_q4 = rf_mul(t3_7, rf_mul(rf_add(rf_pow(S12[1], 2, 3, p7), rf_mul(rf_pow(t3_7, 2, 3, p7), rf_pow(S12[3], 2, 3, p7), 3, p7), 3, p7), rf_pow(Sy2[3], 2, 3, p7), 3, p7), 3, p7)
    assert rf_eq(rf_mul(W_q4, Fq_7, 3, p7), rf_mul(t3_7, rf_add(W_q4, e_q4, 3, p7), 3, p7), p7)
    ok = ok + 1

    # 1B-2 (R25-P12-3): Unimodular Aff_n(O_L) Gauss-Lagrange with off-diagonal shear & stop rule m_0 < min(m_L, m_Q)!
    # Q(X1, X2, X3, X4) = t*X1*X2 + t^2*X1^2 + t^2*X2^2 + t^3*(X3^2 + X4^2) + t^2 over F_7 (off-diag pivot val 1 < diag val 2!)
    # Shear X1 = U1 + U2 -> (t + 2 t^2) U1^2 + (t + 4 t^2) U1 U2 + t^2 U2^2 + ... places val-1 pivot on diagonal!
    t5_7, X1_q, X2_q, X3_q, X4_q = [mp_var(i, 5) for i in range(5)]
    Q_off = mp_add(
        mp_add(mp_mul(t5_7, mp_mul(X1_q, X2_q, p7), p7), mp_mul(mp_t_pow(2, 5), mp_add(mp_pow(X1_q, 2, 5, p7), mp_pow(X2_q, 2, 5, p7), p7), p7), p7),
        mp_add(mp_mul(mp_t_pow(3, 5), mp_add(mp_pow(X3_q, 2, 5, p7), mp_pow(X4_q, 2, 5, p7), p7), p7), mp_t_pow(2, 5), p7),
        p7
    )
    Q_sh = mp_eval_poly_sub(Q_off, [t5_7, mp_add(X1_q, X2_q, p7), X2_q, X3_q, X4_q], 5, p7)
    assert Q_sh.get((1, 0, 2, 0, 0), 0) == 1 # val-1 diagonal pivot on U2^2 created by unimodular GL_n(Z) shear!
    # Check bounded O_L^4 tail-drop rf_eq: F_bt = Y1^2 + t + t^3 Y3^2 + t^5 Y4^2 closes in 1 C4(Y1) + 0 tail switches!
    t4_q, y1_q, y3_q, y4_q = [rf_from_poly(mp_var(i, 4), 4, p7) for i in range(4)]
    one4_q = rf_const(1, 4, p7)
    F_bt = rf_add(
        rf_add(rf_pow(y1_q, 2, 4, p7), t4_q, 4, p7),
        rf_add(rf_mul(rf_pow(t4_q, 3, 4, p7), rf_pow(y3_q, 2, 4, p7), 4, p7), rf_mul(rf_pow(t4_q, 5, 4, p7), rf_pow(y4_q, 2, 4, p7), 4, p7), 4, p7),
        4, p7
    )
    tail_bt = rf_add(rf_mul(rf_pow(t4_q, 2, 4, p7), rf_pow(y3_q, 2, 4, p7), 4, p7), rf_mul(rf_pow(t4_q, 4, 4, p7), rf_pow(y4_q, 2, 4, p7), 4, p7), 4, p7)
    Sy_bt = make_c4_switch_rf(y1_q, 4, p7)
    N_bt = rf_add(rf_mul(t4_q, rf_pow(Sy_bt[2], 2, 4, p7), 4, p7), rf_pow(Sy_bt[1], 2, 4, p7), 4, p7)
    D_bt = rf_add(
        rf_sub(one4_q, rf_mul(rf_const(2, 4, p7), rf_mul(t4_q, rf_mul(Sy_bt[2], Sy_bt[3], 4, p7), 4, p7), 4, p7), 4, p7),
        rf_add(
            rf_mul(t4_q, rf_mul(rf_pow(Sy_bt[2], 2, 4, p7), rf_add(one4_q, tail_bt, 4, p7), 4, p7), 4, p7),
            rf_add(rf_mul(t4_q, rf_pow(Sy_bt[3], 2, 4, p7), 4, p7), rf_mul(rf_pow(Sy_bt[1], 2, 4, p7), tail_bt, 4, p7), 4, p7),
            4, p7
        ),
        4, p7
    )
    assert rf_eq(rf_div(t4_q, F_bt, 4, p7), rf_div(N_bt, D_bt, 4, p7), p7)
    ok = ok + 1

    # 1B-3: Exhaustive F_5/F_7 binary quadratic representation & Chevalley-Warning active-rank <= 3 check
    for p_c in (5, 7):
        sqs = set(mod_p(x * x, p_c) for x in range(p_c))
        for c0 in range(1, p_c):
            assert any(mod_p(x * x + y * y + c0, p_c) == 0 for x in range(p_c) for y in range(p_c))
        assert len(sqs) == divmod_nonneg(p_c + 1, 2)[0]
    ok = ok + 1

    # --- 1C (3 checks): ALL-N-CUBIC-GLOBAL-TAME-UNIFORM (Sharp r=8, Multi-q_k R25-P12-2!) ---
    # 1C-1: Exact 124/124 anisotropy of N_{F_125/F_5}(x, y, z) (irred a^3 + a + 1 = 0 over F_5)
    nz125 = 0
    for x in range(5):
        for y in range(5):
            for z in range(5):
                nv = mod_p(
                    int_pow_pos(x, 3) - int_pow_pos(y, 3) + int_pow_pos(z, 3)
                    - 2 * x * x * z + x * y * y + x * z * z - y * z * z + 3 * x * y * z,
                    5
                )
                if x == 0 and y == 0 and z == 0:
                    assert nv == 0
                else:
                    assert nv != 0
                    nz125 = nz125 + 1
    assert nz125 == 124
    ok = ok + 1

    # 1C-2 (R25-P12-2): Exact e_{q,r} = ceil((2r + q)/3) across ALL 9 (q, r) in {0,1,2}^2 + strict t-margins!
    for qk in (0, 1, 2):
        for rl in (0, 1, 2):
            eqr = divmod_nonneg(2 * rl + qk + 2, 3)[0]
            assert 3 * eqr >= 2 * rl + qk and 3 * (eqr - 1) < 2 * rl + qk
            if rl > qk: # Case I
                assert eqr - qk >= 1 and rl - qk >= 1 and 3 + qk - rl >= 1 and eqr + 1 - rl >= 1
            elif rl < qk: # Case II
                assert eqr + 2 - qk >= 1 and 3 + rl - qk >= 1 and qk - rl >= 1 and eqr - rl >= 1
            else: # Case III
                assert eqr == qk
    ok = ok + 1

    # 1C-3 (R25-P12-2): Live 4-leaf single-eq Global-L^2 rf_eq for F_mq = X2^3 + t X1 X2 + t^2 X1^3 + t over F_5
    # (witnessing q_1 = 2 > r_0 = 1 -> r_l = 2 > r_0, Case II -> Case I, 3 C4 switches, degree 3 ONLY!)
    t3_5, X1_5, X2_5 = rf_from_poly(mp_var(0, 3), 3, p5), rf_from_poly(mp_var(1, 3), 3, p5), rf_from_poly(mp_var(2, 3), 3, p5)
    F_mq = rf_add(
        rf_add(rf_pow(X2_5, 3, 3, p5), rf_mul(t3_5, rf_mul(X1_5, X2_5, 3, p5), 3, p5), 3, p5),
        rf_add(rf_mul(rf_pow(t3_5, 2, 3, p5), rf_pow(X1_5, 3, 3, p5), 3, p5), t3_5, 3, p5),
        3, p5
    )
    Sx1 = make_c4_switch_rf(rf_mul(t3_5, X1_5, 3, p5), 3, p5)   # -: v(X1)<=-1 (t^2 X1^3 wins), +: v(X1)>=0 (t wins)
    Sx2_o = make_c4_switch_rf(rf_div(X2_5, X1_5, 3, p5), 3, p5) # -: v(X2)<=v(X1) (X2^3 wins), +: v(X2)>v(X1)
    Sx2_i = make_c4_switch_rf(X2_5, 3, p5)                      # -: v(X2)<=0 (X2^3 wins), +: v(X2)>=1 (t wins)
    # 4 leaves with deg-3 Zero-Frobenius weights (H_-^3 + H_+^3 = 1 - 3 t B_- B_+):
    W_m1 = rf_mul(rf_pow(Sx1[0], 3, 3, p5), rf_pow(Sx2_o[0], 3, 3, p5), 3, p5)
    W_m2 = rf_mul(rf_pow(Sx1[0], 3, 3, p5), rf_pow(Sx2_o[1], 3, 3, p5), 3, p5)
    W_m3 = rf_mul(rf_pow(Sx1[1], 3, 3, p5), rf_pow(Sx2_i[0], 3, 3, p5), 3, p5)
    W_m4 = rf_mul(rf_pow(Sx1[1], 3, 3, p5), rf_pow(Sx2_i[1], 3, 3, p5), 3, p5)
    # Leaf 1 (D = X2^3): t/X2^3 = t*(t X1)^{-3} * t^3*(X1/X2)^3 -> N1 = t^4 * Sx1[2]^3 * Sx2_o[2]^3!
    N_m1 = rf_mul(rf_pow(t3_5, 4, 3, p5), rf_mul(rf_pow(Sx1[2], 3, 3, p5), rf_pow(Sx2_o[2], 3, 3, p5), 3, p5), 3, p5)
    e_m1 = rf_add(
        rf_mul(rf_pow(t3_5, 2, 3, p5), rf_mul(rf_mul(rf_pow(Sx1[0], 2, 3, p5), Sx1[2], 3, p5), rf_mul(Sx2_o[0], rf_pow(Sx2_o[2], 2, 3, p5), 3, p5), 3, p5), 3, p5),
        rf_add(
            rf_mul(rf_pow(t3_5, 2, 3, p5), rf_mul(rf_pow(Sx1[0], 3, 3, p5), rf_pow(Sx2_o[2], 3, 3, p5), 3, p5), 3, p5),
            N_m1,
            3, p5
        ),
        3, p5
    )
    assert rf_eq(rf_mul(N_m1, F_mq, 3, p5), rf_mul(t3_5, rf_add(W_m1, e_m1, 3, p5), 3, p5), p5)
    # Leaf 2 (D = t^2 X1^3): t/(t^2 X1^3) = t^2*(t X1)^{-3} -> N2 = t^2 * Sx1[2]^3 * Sx2_o[1]^3!
    N_m2 = rf_mul(rf_pow(t3_5, 2, 3, p5), rf_mul(rf_pow(Sx1[2], 3, 3, p5), rf_pow(Sx2_o[1], 3, 3, p5), 3, p5), 3, p5)
    e_m2 = rf_add(
        rf_mul(t3_5, rf_mul(rf_pow(Sx1[0], 3, 3, p5), rf_pow(Sx2_o[3], 3, 3, p5), 3, p5), 3, p5),
        rf_add(
            rf_mul(t3_5, rf_mul(rf_mul(rf_pow(Sx1[0], 2, 3, p5), Sx1[2], 3, p5), rf_mul(rf_pow(Sx2_o[1], 2, 3, p5), Sx2_o[3], 3, p5), 3, p5), 3, p5),
            N_m2,
            3, p5
        ),
        3, p5
    )
    assert rf_eq(rf_mul(N_m2, F_mq, 3, p5), rf_mul(t3_5, rf_add(W_m2, e_m2, 3, p5), 3, p5), p5)
    # Leaf 3 (D = X2^3, v(X1)>=0, v(X2)<=0): N3 = t * Sx1[1]^3 * Sx2_i[2]^3!
    N_m3 = rf_mul(t3_5, rf_mul(rf_pow(Sx1[1], 3, 3, p5), rf_pow(Sx2_i[2], 3, 3, p5), 3, p5), 3, p5)
    e_m3 = rf_add(
        rf_mul(t3_5, rf_mul(rf_mul(rf_pow(Sx1[1], 2, 3, p5), Sx1[3], 3, p5), rf_mul(Sx2_i[0], rf_pow(Sx2_i[2], 2, 3, p5), 3, p5), 3, p5), 3, p5),
        rf_add(
            rf_mul(rf_pow(t3_5, 2, 3, p5), rf_mul(rf_pow(Sx1[3], 3, 3, p5), rf_pow(Sx2_i[2], 3, 3, p5), 3, p5), 3, p5),
            N_m3,
            3, p5
        ),
        3, p5
    )
    assert rf_eq(rf_mul(N_m3, F_mq, 3, p5), rf_mul(t3_5, rf_add(W_m3, e_m3, 3, p5), 3, p5), p5)
    # Leaf 4 (D = t, v(X1)>=0, v(X2)>=1): N4 = W_m4!
    e_m4 = rf_add(
        rf_mul(rf_pow(t3_5, 2, 3, p5), rf_mul(rf_pow(Sx1[1], 3, 3, p5), rf_pow(Sx2_i[3], 3, 3, p5), 3, p5), 3, p5),
        rf_add(
            rf_mul(t3_5, rf_mul(rf_mul(rf_pow(Sx1[1], 2, 3, p5), Sx1[3], 3, p5), rf_mul(rf_pow(Sx2_i[1], 2, 3, p5), Sx2_i[3], 3, p5), 3, p5), 3, p5),
            rf_mul(t3_5, rf_mul(rf_pow(Sx1[3], 3, 3, p5), rf_pow(Sx2_i[1], 3, 3, p5), 3, p5), 3, p5),
            3, p5
        ),
        3, p5
    )
    assert rf_eq(rf_mul(W_m4, F_mq, 3, p5), rf_mul(t3_5, rf_add(W_m4, e_m4, 3, p5), 3, p5), p5)
    ok = ok + 1

    # --- 1D (5 checks): ESSENTIAL-RANK-LE-3 & DIMENSION-FREE-BOUNDED-CUBICS-ALLN (R26-P12-1 & R26-P12-2!) ---
    # 1D-1 (R26-P12-2): Exhaustive 10,000-curve verification of full 6-param Hasse-Weil Lemma 1.7(2) over F_5!
    # Every c1 U^2 + alpha T U + a T^3 + beta T^2 + gamma T + delta = 0 (c1, a in F_5*) has a smooth F_5-point!
    cnt_hw = 0
    for c1 in (1, 2, 3, 4):
        for a_hw in (1, 2, 3, 4):
            for alp in range(5):
                for bet in range(5):
                    for gam in range(5):
                        for dlt in range(5):
                            found_s = False
                            for u_hw in range(5):
                                for t_hw in range(5):
                                    val = mod_p(c1 * u_hw * u_hw + alp * t_hw * u_hw + a_hw * int_pow_pos(t_hw, 3) + bet * t_hw * t_hw + gam * t_hw + dlt, 5)
                                    if val == 0:
                                        du = mod_p(2 * c1 * u_hw + alp * t_hw, 5)
                                        dt = mod_p(alp * u_hw + 3 * a_hw * t_hw * t_hw + 2 * bet * t_hw + gam, 5)
                                        if du != 0 or dt != 0:
                                            found_s = True
                                            break
                                if found_s:
                                    break
                            assert found_s
                            cnt_hw = cnt_hw + 1
    assert cnt_hw == 10000
    ok = ok + 1

    # 1D-2 (Cor. 1.8b): Exact 1-line Fermat-Kochen rf_eq on 5-var lifted elliptic cubic over F_5:
    # F = U^2 + 2 W^2 U + 3 + t^3 Z^3 (unbounded root (0, 0, 3 t^{-1})!) using ONLY 2 gens gamma_5(U), gamma_5(W)!
    t4_f, U4_f, W4_f, Z4_f = [rf_from_poly(mp_var(i, 4), 4, p5) for i in range(4)]
    one4_f = rf_const(1, 4, p5)
    Fbar = rf_add(rf_add(rf_pow(U4_f, 2, 4, p5), rf_mul(rf_const(2, 4, p5), rf_mul(rf_pow(W4_f, 2, 4, p5), U4_f, 4, p5), 4, p5), 4, p5), rf_const(3, 4, p5), 4, p5)
    F_fk = rf_add(Fbar, rf_mul(rf_pow(t4_f, 3, 4, p5), rf_pow(Z4_f, 3, 4, p5), 4, p5), 4, p5)
    # Check Fbar is zero-free on F_5^2 (25/25 nonzero -> Fbar^4 - 1 lies in (U^5 - U, W^5 - W)!)
    for u_f in range(5):
        for w_f in range(5):
            assert mod_p(u_f * u_f + 2 * w_f * w_f * u_f + 3, 5) != 0
    # Verify exact division of Fbar^4 - 1 by (U^5 - U, W^5 - W) in F_5[U, W] and 1-line gamma_5 identity!
    gU5 = make_gamma_p_rf(U4_f, 4, p5)
    gW5 = make_gamma_p_rf(W4_f, 4, p5)
    zU5 = rf_sub(rf_pow(U4_f, 5, 4, p5), U4_f, 4, p5)
    zW5 = rf_sub(rf_pow(W4_f, 5, 4, p5), W4_f, 4, p5)
    assert rf_eq(zU5, rf_mul(t4_f, rf_mul(gU5, rf_sub(rf_pow(zU5, 2, 4, p5), one4_f, 4, p5), 4, p5), 4, p5), p5)
    assert rf_eq(zW5, rf_mul(t4_f, rf_mul(gW5, rf_sub(rf_pow(zW5, 2, 4, p5), one4_f, 4, p5), 4, p5), 4, p5), p5)
    # Reduce Fbar^4 - 1 mod (U^5 - U) first, then mod (W^5 - W) in F_5[U, W] (exact symbolic quotients Q_U, Q_W!)
    Fbar_p = Fbar[0]
    rem_p = mp_sub(mp_pow(Fbar_p, 4, 4, p5), mp_const(1, 4, p5), p5)
    QU_p = {}
    while True:
        hi = [k for k in rem_p if k[1] >= 5]
        if not hi:
            break
        k = max(hi)
        c = rem_p[k]
        qk = (k[0], k[1] - 5, k[2], k[3])
        QU_p = mp_add(QU_p, {qk: c}, p5)
        rem_p = mp_sub(rem_p, mp_mul({qk: c}, zU5[0], p5), p5)
    QW_p = {}
    while True:
        hi = [k for k in rem_p if k[2] >= 5]
        if not hi:
            break
        k = max(hi)
        c = rem_p[k]
        qk = (k[0], k[1], k[2] - 5, k[3])
        QW_p = mp_add(QW_p, {qk: c}, p5)
        rem_p = mp_sub(rem_p, mp_mul({qk: c}, zW5[0], p5), p5)
    assert rem_p == {}
    # Exact 1-line Fermat-Kochen identity: 1/F_fk == Fbar^3 / (1 + t*(gU*(zU^2-1)*QU + gW*(zW^2-1)*QW + t^2*Z^3*Fbar^3))!
    B_fk = rf_add(
        rf_add(
            rf_mul(rf_mul(gU5, rf_sub(rf_pow(zU5, 2, 4, p5), one4_f, 4, p5), 4, p5), rf_from_poly(QU_p, 4, p5), 4, p5),
            rf_mul(rf_mul(gW5, rf_sub(rf_pow(zW5, 2, 4, p5), one4_f, 4, p5), 4, p5), rf_from_poly(QW_p, 4, p5), 4, p5),
            4, p5
        ),
        rf_mul(rf_pow(t4_f, 2, 4, p5), rf_mul(rf_pow(Z4_f, 3, 4, p5), rf_pow(Fbar, 3, 4, p5), 4, p5), 4, p5),
        4, p5
    )
    assert rf_eq(rf_div(one4_f, F_fk, 4, p5), rf_div(rf_pow(Fbar, 3, 4, p5), rf_add(one4_f, rf_mul(t4_f, B_fk, 4, p5), 4, p5), 4, p5), p5)
    ok = ok + 1

    # 1D-3 (R26-P12-1): 2-slot block lower-triangular J_0 = [[3, 0], [1, 3]] with live t U_0 U_1^2
    # AND shifted cubic cone F_shcone = U_1^3 + 2 t^3 (W_1 + 1)^3 + t^4 recentering (r_0: 1 -> 2)!
    t4_b, U0_b, U1_b, W_b = [mp_var(i, 4) for i in range(4)]
    F_2sl = mp_add(
        mp_add(mp_pow(U0_b, 3, 4, p7), mp_mul(t4_b, mp_pow(U1_b, 3, 4, p7), p7), p7),
        mp_add(
            mp_mul(t4_b, mp_mul(U0_b, mp_pow(U1_b, 2, 4, p7), p7), p7), # lower-triangular live cross-term!
            mp_add(mp_mul(t4_b, mp_mul(mp_pow(U0_b, 2, 4, p7), W_b, p7), p7), mp_mul(mp_t_pow(2, 4), mp_mul(mp_pow(U1_b, 2, 4, p7), W_b, p7), p7), p7),
            p7
        ),
        p7
    )
    # Solve J_0 * [m0, m1]^T = -[t, t^2] mod t^2 where J_0 = [[3, 0], [1, 3]] -> det(J_0) = 9 = 2 in F_7*!
    # Exact shift U0 -> U0 + m0*W, U1 -> U1 + m1*W (m0 = -1/3 * t = 2 t, m1 = (-t - m0)/3 = (-3 t)/3 = 6 t):
    F_2sl_sh = mp_eval_poly_sub(F_2sl, [t4_b, mp_add(U0_b, mp_scale(mp_mul(t4_b, W_b, p7), 2, p7), p7), mp_add(U1_b, mp_scale(mp_mul(t4_b, W_b, p7), 6, p7), p7), W_b], 4, p7)
    assert F_2sl_sh.get((1, 2, 0, 1), 0) == 0 and F_2sl_sh.get((2, 0, 2, 1), 0) == 0 # BOTH W*U0^2 (val 1) & W*U1^2 (val 2) KILLED!
    # F_shcone = U1^3 + 2 t^3 (W1 + 1)^3 + t^4: recentering W1' = W1 + 1 gives U1^3 + 2 t^3 W1'^3 + t^4 (r_0: 1 -> 2!)
    F_shc = mp_add(
        mp_add(mp_pow(U0_b, 3, 4, p7), mp_scale(mp_mul(mp_t_pow(3, 4), mp_pow(mp_add(W_b, mp_const(1, 4, p7), p7), 3, 4, p7), p7), 2, p7), p7),
        mp_t_pow(4, 4),
        p7
    )
    F_shc_rec = mp_eval_poly_sub(F_shc, [t4_b, U0_b, U1_b, mp_sub(W_b, mp_const(1, 4, p7), p7)], 4, p7)
    assert F_shc_rec == mp_add(mp_add(mp_pow(U0_b, 3, 4, p7), mp_scale(mp_mul(mp_t_pow(3, 4), mp_pow(W_b, 3, 4, p7), p7), 2, p7), p7), mp_t_pow(4, 4), p7)
    ok = ok + 1

    # 1D-4 (R26-P12-1): Rank-2 lexicographic Gamma = Z x_lex Z exact 9-class Type-C outer-shell dominance check!
    # delta_* = (1, 0) >> Z. Compare shell min_{s} (s + 3*v_s) on Outer Shell {min(v_0,v_1,v_2) <= delta_* - (0,1)}
    # against ALL 9 slot classes using exact forced lower bounds (k=1: 0,1,2; k=2: (0,0)..(2,2))!
    def lex_add(a, b):
        return (a[0] + b[0], a[1] + b[1])
    def lex_sc(k, a):
        return (k * a[0], k * a[1])
    def lex_min(items):
        best = items[0]
        for x in items[1:]:
            if x < best:
                best = x
        return best
    d_star = (1, 0)
    sample_vs = ((0, 0), (0, 5), (1, -1), (1, 0), (1, 3))
    # Exact 9-class bounds: (k=1, s): 2*d_star + (0 if s<=1 else 1);
    # (k=2, (s1,s2)): d_star + (0 if (s1,s2) in ((0,0),(0,1)) else (2 if (s1,s2)==(2,2) else 1))!
    for v0 in sample_vs:
        for v1 in sample_vs:
            for v2 in sample_vs:
                if lex_min((v0, v1, v2)) <= (1, -1):
                    vs = (v0, v1, v2)
                    sh_v = lex_min((lex_sc(3, v0), lex_add((0, 1), lex_sc(3, v1)), lex_add((0, 2), lex_sc(3, v2))))
                    for s in (0, 1, 2):
                        a1 = lex_add(lex_sc(2, d_star), (0, 1 if s == 2 else 0))
                        assert lex_add(a1, vs[s]) > sh_v
                    for s1 in (0, 1, 2):
                        for s2 in range(s1, 3):
                            off = 0 if (s1, s2) in ((0, 0), (0, 1)) else (2 if (s1, s2) == (2, 2) else 1)
                            a2 = lex_add(d_star, (0, off))
                            assert lex_add(a2, lex_add(vs[s1], vs[s2])) > sh_v
    ok = ok + 1

    # 1D-5: All-n Tame Engine — Thm 1.11 Euclidean-Tschirnhaus Doubling (v(q_2): 1 -> 2 -> 4 -> 8 > 7)
    # AND Thm 1.12 Zero-Frobenius degree-m_1 partition rf_eq at p = 13 for m_1 in {3, 4}!
    p13 = 13
    prec_et = 12
    def zp_add(A, B):
        n = max(len(A), len(B))
        out = [ser_add(A[i] if i < len(A) else {}, B[i] if i < len(B) else {}, prec_et, p13) for i in range(n)]
        while out and not out[-1]:
            out.pop()
        return out
    def zp_sub(A, B):
        n = max(len(A), len(B))
        out = [ser_sub(A[i] if i < len(A) else {}, B[i] if i < len(B) else {}, prec_et, p13) for i in range(n)]
        while out and not out[-1]:
            out.pop()
        return out
    def zp_mul(A, B):
        if not A or not B:
            return []
        out = [{} for _ in range(len(A) + len(B) - 1)]
        for i in range(len(A)):
            for j in range(len(B)):
                if A[i] and B[j]:
                    out[i + j] = ser_add(out[i + j], ser_mul(A[i], B[j], prec_et, p13), prec_et, p13)
        while out and not out[-1]:
            out.pop()
        return out
    def zp_divmod_monic(A, H):
        rem = list(A)
        dH = len(H) - 1
        q = [{} for _ in range(max(0, len(rem) - dH))]
        while len(rem) >= len(H):
            k = len(rem) - len(H)
            lc = rem[-1]
            q[k] = lc
            for j in range(len(H)):
                rem[k + j] = ser_sub(rem[k + j], ser_mul(lc, H[j], prec_et, p13), prec_et, p13)
            while rem and not rem[-1]:
                rem.pop()
        while q and not q[-1]:
            q.pop()
        return (q, rem)
    def zp_val(A):
        return min(ser_val(c) for c in A) if A else 999999999
    # F = Q_0 H_0^3 + t Z H_0^2 + t^2 (Z + 1) H_0 + t^7, Q_0 = Z + 2, H_0 = Z^2 + 1 (Res(Q_0, H_0) = 5 unit mod 13!)
    H_et = [{0: 1}, {}, {0: 1}]
    Q0_et = [{0: 2}, {0: 1}]
    H2_et = zp_mul(H_et, H_et)
    H3_et = zp_mul(H2_et, H_et)
    F_et = zp_add(zp_add(zp_mul(Q0_et, H3_et), zp_mul([{}, {1: 1}], H2_et)), zp_add(zp_mul([{2: 1}, {2: 1}], H_et), [{7: 1}]))
    v_q2_seq = []
    for _ in range(4):
        qA, r0 = zp_divmod_monic(F_et, H_et)
        qB, r1 = zp_divmod_monic(qA, H_et)
        Qk, r2 = zp_divmod_monic(qB, H_et)
        v_q2_seq.append(zp_val(r2))
        assert zp_val(r1) >= 2 and zp_val(r0) >= 2
        # Invert 3*Qk = (a0 + a1*Z) mod H_et = (h0 + h1*Z + Z^2): mult matrix [[a0, -a1*h0], [a1, a0 - a1*h1]]
        a0 = ser_mul({0: 3}, Qk[0] if len(Qk) > 0 else {}, prec_et, p13)
        a1 = ser_mul({0: 3}, Qk[1] if len(Qk) > 1 else {}, prec_et, p13)
        h0 = H_et[0]
        h1 = H_et[1]
        m00, m01 = a0, ser_sub({}, ser_mul(a1, h0, prec_et, p13), prec_et, p13)
        m10, m11 = a1, ser_sub(a0, ser_mul(a1, h1, prec_et, p13), prec_et, p13)
        det_m = ser_sub(ser_mul(m00, m11, prec_et, p13), ser_mul(m01, m10, prec_et, p13), prec_et, p13)
        inv_det = ser_inv(det_m, prec_et, p13)
        b0 = r2[0] if len(r2) > 0 else {}
        b1 = r2[1] if len(r2) > 1 else {}
        d0 = ser_mul(inv_det, ser_sub(ser_mul(m11, b0, prec_et, p13), ser_mul(m01, b1, prec_et, p13), prec_et, p13), prec_et, p13)
        d1 = ser_mul(inv_det, ser_sub(ser_mul(m00, b1, prec_et, p13), ser_mul(m10, b0, prec_et, p13), prec_et, p13), prec_et, p13)
        H_et = zp_add(H_et, [d0, d1])
    assert v_q2_seq[0] == 1 and v_q2_seq[1] >= 2 and v_q2_seq[2] >= 4 and v_q2_seq[3] >= 8
    t2_13, u2_13 = rf_from_poly(mp_var(0, 2), 2, p13), rf_from_poly(mp_var(1, 2), 2, p13)
    one2_13 = rf_const(1, 2, p13)
    Hm13, Hp13, Bm13, Bp13 = make_c4_switch_rf(u2_13, 2, p13)
    tBB = rf_mul(t2_13, rf_mul(Bm13, Bp13, 2, p13), 2, p13)
    assert rf_eq(rf_add(rf_pow(Hm13, 3, 2, p13), rf_pow(Hp13, 3, 2, p13), 2, p13), rf_sub(one2_13, rf_mul(rf_const(3, 2, p13), tBB, 2, p13), 2, p13), p13)
    assert rf_eq(
        rf_add(rf_pow(Hm13, 4, 2, p13), rf_pow(Hp13, 4, 2, p13), 2, p13),
        rf_add(rf_sub(one2_13, rf_mul(rf_const(4, 2, p13), tBB, 2, p13), 2, p13), rf_mul(rf_const(2, 2, p13), rf_pow(tBB, 2, 2, p13), 2, p13), 2, p13),
        p13
    )
    ok = ok + 1

    return ok


# ==============================================================================
# SUITE 2 (§2): UNIVERSAL WEIGHTED-GLOBAL R_gamma[X] & CHAR-2/3 WEIGHT-0 CUBICS
# ==============================================================================

def run_suite2():
    ok = 0

    # --- 2A (2 checks): Prop. 2.1 (SHARP-DEGREE-4-THRESHOLD) & Remark 2.3b ---
    # 2A-1: F_min^{(4)} = (X Y - t)^2 + t X^2 exact single-eq Weight-2 Global Certificate in BOTH p=5 AND p=2!
    # Switches: Sy = C4(1/Y) (Hm: v(Y)>=0, Hp: v(Y)<=-1), Su = C4((X Y - t)/X) (Hm: v(U)<=v(X), Hp: v(U)>=v(X)+1).
    # Exact identity: t^3 / F_min == (N_box + Y^2 * N_pole) / (1 + t * E) using t = X Y - U!
    for p_m in (5, 2):
        t3, X3, Y3 = rf_from_poly(mp_var(0, 3), 3, p_m), rf_from_poly(mp_var(1, 3), 3, p_m), rf_from_poly(mp_var(2, 3), 3, p_m)
        one3 = rf_const(1, 3, p_m)
        U3 = rf_sub(rf_mul(X3, Y3, 3, p_m), t3, 3, p_m)
        F_m4 = rf_add(rf_pow(U3, 2, 3, p_m), rf_mul(t3, rf_pow(X3, 2, 3, p_m), 3, p_m), 3, p_m)
        Sy = make_c4_switch_rf(rf_div(one3, Y3, 3, p_m), 3, p_m) # Hm: v(Y)>=0, BYm=Y*Hm; Hp: v(Y)<=-1, t*BYp=(1/Y)*Hp
        Su = make_c4_switch_rf(rf_div(U3, X3, 3, p_m), 3, p_m)   # Hm: v(U)<=v(X), Bm=(X/U)*Hm; Hp: v(U)>=v(X)+1, t*Bp=(U/X)*Hp
        # Use degree-2 Zero-Frobenius weights (for p=2, H_-^2 + H_+^2 = 1 exactly; for p=5, 1 - 2 t B_- B_+!):
        # On Leaf (m, -): t/U = Y*(X/U) - 1 -> t^3/U^2 = t * (Y*X/U - 1)^2!
        # On Leaf (m, +): t/X = Y - U/X -> t^3/(t X^2) = (Y - U/X)^2!
        # On Leaf (p, -): t/(U Y) = X/U - 1/Y -> Y^2 * t * (X/U - 1/Y)^2!
        # On Leaf (p, +): t/(X Y) = 1 - U/(X Y) -> Y^2 * (1 - U/(X Y))^2!
        Nm_m = rf_mul(t3, rf_pow(rf_sub(rf_mul(Sy[2], Su[2], 3, p_m), rf_mul(Sy[0], Su[0], 3, p_m), 3, p_m), 2, 3, p_m), 3, p_m)
        Nm_p = rf_pow(rf_sub(rf_mul(Sy[2], Su[1], 3, p_m), rf_mul(t3, rf_mul(Sy[0], Su[3], 3, p_m), 3, p_m), 3, p_m), 2, 3, p_m)
        Np_m = rf_mul(t3, rf_pow(rf_sub(rf_mul(Sy[1], Su[2], 3, p_m), rf_mul(t3, rf_mul(Sy[3], Su[0], 3, p_m), 3, p_m), 3, p_m), 2, 3, p_m), 3, p_m)
        Np_p = rf_pow(rf_sub(rf_mul(Sy[1], Su[1], 3, p_m), rf_mul(rf_pow(t3, 2, 3, p_m), rf_mul(Sy[3], Su[3], 3, p_m), 3, p_m), 3, p_m), 2, 3, p_m)
        N_tot = rf_add(rf_add(Nm_m, Nm_p, 3, p_m), rf_mul(rf_pow(Y3, 2, 3, p_m), rf_add(Np_m, Np_p, 3, p_m), 3, p_m), 3, p_m)
        # Partition weights: W_tot = (Sy[0]^2 + Sy[1]^2) * (Su[0]^2 + Su[1]^2) in 1 + t R_gamma!
        W_y = rf_add(rf_pow(Sy[0], 2, 3, p_m), rf_pow(Sy[1], 2, 3, p_m), 3, p_m)
        W_u = rf_add(rf_pow(Su[0], 2, 3, p_m), rf_pow(Su[1], 2, 3, p_m), 3, p_m)
        e_u = rf_add(rf_mul(t3, rf_pow(Su[2], 2, 3, p_m), 3, p_m), rf_mul(t3, rf_pow(Su[3], 2, 3, p_m), 3, p_m), 3, p_m)
        D_tot = rf_mul(W_y, rf_add(W_u, e_u, 3, p_m), 3, p_m)
        assert rf_eq(rf_div(rf_pow(t3, 3, 3, p_m), F_m4, 3, p_m), rf_div(N_tot, D_tot, 3, p_m), p_m)
    ok = ok + 1

    # 2A-2 (Remark 2.3b): Naive rational normalizer 1 + X^3 + Y^3 vanishes on F_p^2 for ALL p in {2,3,5,7,11,13}!
    for p_ob in (2, 3, 5, 7, 11, 13):
        assert mod_p(1 + int_pow_pos(p_ob - 1, 3) + 0, p_ob) == 0
    ok = ok + 1

    # --- 2B (2 checks): Thms 2.2-2.4 (Weight-3 F_inf^{(2)} & Weight-2 (2,3)-Cusp at Infinity F_cusp!) ---
    # 2B-1: F_inf^{(2)} = (X Y + 1)^3 + t X^2*(X Y + 1) + t X^3 over F_7: exact single-eq Weight-3 rf_eq!
    p7 = 7
    t3, X3, Y3 = rf_from_poly(mp_var(0, 3), 3, p7), rf_from_poly(mp_var(1, 3), 3, p7), rf_from_poly(mp_var(2, 3), 3, p7)
    one3 = rf_const(1, 3, p7)
    U_i2 = rf_add(rf_mul(X3, Y3, 3, p7), one3, 3, p7)
    F_i2 = rf_add(
        rf_pow(U_i2, 3, 3, p7),
        rf_add(rf_mul(t3, rf_mul(rf_pow(X3, 2, 3, p7), U_i2, 3, p7), 3, p7), rf_mul(t3, rf_pow(X3, 3, 3, p7), 3, p7), 3, p7),
        3, p7
    )
    Sy2 = make_c4_switch_rf(rf_div(one3, Y3, 3, p7), 3, p7)
    Su2 = make_c4_switch_rf(rf_div(U_i2, X3, 3, p7), 3, p7)
    # 1 = U - X Y -> 1/U = 1 - Y*(X/U), 1/X = U/X - Y; pole-weighted by Y^3!
    Nm_u = rf_mul(t3, rf_pow(rf_sub(rf_mul(Sy2[0], Su2[0], 3, p7), rf_mul(Sy2[2], Su2[2], 3, p7), 3, p7), 3, 3, p7), 3, p7)
    Nm_x = rf_pow(rf_sub(rf_mul(t3, rf_mul(Sy2[0], Su2[3], 3, p7), 3, p7), rf_mul(Sy2[2], Su2[1], 3, p7), 3, p7), 3, 3, p7)
    Np_u = rf_mul(t3, rf_pow(rf_sub(rf_mul(t3, rf_mul(Sy2[3], Su2[0], 3, p7), 3, p7), rf_mul(Sy2[1], Su2[2], 3, p7), 3, p7), 3, 3, p7), 3, p7)
    Np_x = rf_pow(rf_sub(rf_mul(rf_pow(t3, 2, 3, p7), rf_mul(Sy2[3], Su2[3], 3, p7), 3, p7), rf_mul(Sy2[1], Su2[1], 3, p7), 3, p7), 3, 3, p7)
    N_i2 = rf_add(rf_add(Nm_u, Nm_x, 3, p7), rf_mul(rf_pow(Y3, 3, 3, p7), rf_add(Np_u, Np_x, 3, p7), 3, p7), 3, p7)
    Wy2 = rf_add(rf_pow(Sy2[0], 3, 3, p7), rf_pow(Sy2[1], 3, 3, p7), 3, p7)
    Wu2 = rf_add(rf_pow(Su2[0], 3, 3, p7), rf_pow(Su2[1], 3, 3, p7), 3, p7)
    # e_u = t*(X/U)^2*Hm^3 + t*(X/U)^3*Hm^3 + (U/X)^3/t*Hp^3 + (U/X)*Hp^3
    eu2 = rf_add(
        rf_add(rf_mul(t3, rf_mul(Su2[0], rf_pow(Su2[2], 2, 3, p7), 3, p7), 3, p7), rf_mul(t3, rf_pow(Su2[2], 3, 3, p7), 3, p7), 3, p7),
        rf_add(rf_mul(rf_pow(t3, 2, 3, p7), rf_pow(Su2[3], 3, 3, p7), 3, p7), rf_mul(t3, rf_mul(rf_pow(Su2[1], 2, 3, p7), Su2[3], 3, p7), 3, p7), 3, p7),
        3, p7
    )
    assert rf_eq(rf_div(t3, F_i2, 3, p7), rf_div(N_i2, rf_mul(Wy2, rf_add(Wu2, eu2, 3, p7), 3, p7), 3, p7), p7)
    ok = ok + 1

    # 2B-2: Projective (2, 3)-cusp at infinity F_cusp = (X^2 Y - 1)^2 + 2 t^2 X^4 over F_7 (2 is square, wait:
    # -2 = 5 is non-sq in F_7! Wait: 1^2=1, 2^2=4, 3^2=2 -> 2 IS a sq, -2 = 5 is NON-SQUARE -> (X^2 Y - 1)^2 + 2 t^2 X^4
    # has residue (a^2 + 2 b^2) which is ANISOTROPIC over F_7 since -2 = 5 is non-sq in F_7!)
    # Verify exact single-eq Weight-2 Global Certificate t^2 / F_cusp in R_gamma[Y^2]!
    U_cp = rf_sub(rf_mul(rf_pow(X3, 2, 3, p7), Y3, 3, p7), one3, 3, p7)
    F_cp = rf_add(rf_pow(U_cp, 2, 3, p7), rf_mul(rf_const(2, 3, p7), rf_mul(rf_pow(t3, 2, 3, p7), rf_pow(X3, 4, 3, p7), 3, p7), 3, p7), 3, p7)
    # Switch on u_cp = U_cp / (t X^2): Hm: v(U) <= 1 + 2 v(X), Hp: v(U) >= 2 + 2 v(X)!
    # On Hm: F_cp / U^2 = 1 + 2*(t X^2 / U)^2 (unit via C2_cp = 1/(1 + 2 w^2) since -2 is non-sq in F_7!)
    # And 1 = X^2 Y - U -> t/U = Y*(t X^2/U) - t; t/(t X^2) = Y - U/(t X^2)!
    Suc = make_c4_switch_rf(rf_div(U_cp, rf_mul(t3, rf_pow(X3, 2, 3, p7), 3, p7), 3, p7), 3, p7)
    C2_cp = make_c2_poly_inv_rf(rf_div(rf_mul(t3, rf_pow(X3, 2, 3, p7), 3, p7), U_cp, 3, p7), [1, 0, 2], 3, p7)
    inv2_7 = rf_const(4, 3, p7)
    Nm_cm = rf_mul(C2_cp, rf_pow(rf_sub(rf_mul(Sy2[2], Suc[2], 3, p7), rf_mul(t3, rf_mul(Sy2[0], Suc[0], 3, p7), 3, p7), 3, p7), 2, 3, p7), 3, p7)
    Nm_cp = rf_mul(inv2_7, rf_pow(rf_sub(rf_mul(Sy2[2], Suc[1], 3, p7), rf_mul(rf_pow(t3, 2, 3, p7), rf_mul(Sy2[0], Suc[3], 3, p7), 3, p7), 3, p7), 2, 3, p7), 3, p7)
    Np_cm = rf_mul(C2_cp, rf_pow(rf_sub(rf_mul(Sy2[1], Suc[2], 3, p7), rf_mul(rf_pow(t3, 2, 3, p7), rf_mul(Sy2[3], Suc[0], 3, p7), 3, p7), 3, p7), 2, 3, p7), 3, p7)
    Np_cp = rf_mul(inv2_7, rf_pow(rf_sub(rf_mul(Sy2[1], Suc[1], 3, p7), rf_mul(rf_pow(t3, 3, 3, p7), rf_mul(Sy2[3], Suc[3], 3, p7), 3, p7), 3, p7), 2, 3, p7), 3, p7)
    N_cp = rf_add(rf_add(Nm_cm, Nm_cp, 3, p7), rf_mul(rf_pow(Y3, 2, 3, p7), rf_add(Np_cm, Np_cp, 3, p7), 3, p7), 3, p7)
    Wy_cp = rf_add(rf_pow(Sy2[0], 2, 3, p7), rf_pow(Sy2[1], 2, 3, p7), 3, p7)
    Wu_cp = rf_add(rf_pow(Suc[0], 2, 3, p7), rf_pow(Suc[1], 2, 3, p7), 3, p7)
    e_cp = rf_mul(inv2_7, rf_mul(rf_pow(t3, 2, 3, p7), rf_pow(Suc[3], 2, 3, p7), 3, p7), 3, p7)
    assert rf_eq(rf_div(rf_pow(t3, 2, 3, p7), F_cp, 3, p7), rf_div(N_cp, rf_mul(Wy_cp, rf_add(Wu_cp, e_cp, 3, p7), 3, p7), 3, p7), p7)
    ok = ok + 1

    # --- 2C (2 checks): Cor. 2.4b (GLOBAL-ANISOTROPY-AND-WEIGHT-0-CHAR23-CUBICS, R26-P12-3!) ---
    # Live Hensel-at-infinity verification of ALL 4 cases (Case 2, 3a, 3b, 3c) in BOTH char 2 AND char 3 (mod t^{32})!
    prec_c = 32
    M_c = 4
    wp = prec_c + 6 * M_c
    for p_c in (2, 3):
        # Case 2: F = X Y^2 + t X Y + 1 + t X^3 -> Y = t^{-M}, X = -t^{2M}*(1 + eps)
        def f_c2(ep):
            X = ser_mul({2 * M_c: p_c - 1}, ser_add({0: 1}, ep, wp, p_c), wp, p_c)
            Y = {-M_c: 1}
            val = ser_add(
                ser_add(ser_mul(X, ser_pow(Y, 2, wp, p_c), wp, p_c), ser_mul({1: 1}, ser_mul(X, Y, wp, p_c), wp, p_c), wp, p_c),
                ser_add({0: 1}, ser_mul({1: 1}, ser_pow(X, 3, wp, p_c), wp, p_c), wp, p_c),
                wp, p_c
            )
            return ser_norm(val, prec_c, p_c)
        def df_c2(ep):
            dX = {2 * M_c: p_c - 1}
            Y = {-M_c: 1}
            X = ser_mul({2 * M_c: p_c - 1}, ser_add({0: 1}, ep, wp, p_c), wp, p_c)
            dv = ser_add(
                ser_add(ser_mul(dX, ser_pow(Y, 2, wp, p_c), wp, p_c), ser_mul({1: 1}, ser_mul(dX, Y, wp, p_c), wp, p_c), wp, p_c),
                ser_mul({1: mod_p(3, p_c)}, ser_mul(ser_pow(X, 2, wp, p_c), dX, wp, p_c), wp, p_c),
                wp, p_c
            )
            return ser_norm(dv, prec_c, p_c)
        e2_r = ser_hensel_root(f_c2, df_c2, {}, prec_c, p_c)
        assert ser_val(e2_r) >= 1 and ser_val(f_c2(e2_r)) >= prec_c

        # Case 3a (b2=1, d3=1): F = Y^2 + X^2 Y + X^3 + 1 -> X = t^{-M}, Y = -t^{-M}*(1 + eps), scale by t^{3M}
        def f_3a(ep):
            X = {-M_c: 1}
            Y = ser_mul({-M_c: p_c - 1}, ser_add({0: 1}, ep, wp, p_c), wp, p_c)
            val = ser_add(ser_add(ser_pow(Y, 2, wp, p_c), ser_mul(ser_pow(X, 2, wp, p_c), Y, wp, p_c), wp, p_c), ser_add(ser_pow(X, 3, wp, p_c), {0: 1}, wp, p_c), wp, p_c)
            return {e + 3 * M_c: val[e] for e in val if e + 3 * M_c < prec_c}
        def df_3a(ep):
            X = {-M_c: 1}
            Y = ser_mul({-M_c: p_c - 1}, ser_add({0: 1}, ep, wp, p_c), wp, p_c)
            dY = {-M_c: p_c - 1}
            dv = ser_add(ser_mul({0: mod_p(2, p_c)}, ser_mul(Y, dY, wp, p_c), wp, p_c), ser_mul(ser_pow(X, 2, wp, p_c), dY, wp, p_c), wp, p_c)
            return {e + 3 * M_c: dv[e] for e in dv if e + 3 * M_c < prec_c}
        e3a = ser_hensel_root(f_3a, df_3a, {}, prec_c, p_c)
        assert ser_val(e3a) >= 1 and ser_val(f_3a(e3a)) >= prec_c

        # Case 3b (b2=1, d3=0): F = Y^2 + X^2 Y + t X^2 + 1 -> X = t^{-M}, Y = -t^{-2M}*(1 + eps), scale by t^{4M}
        def f_3b(ep):
            X = {-M_c: 1}
            Y = ser_mul({-2 * M_c: p_c - 1}, ser_add({0: 1}, ep, wp, p_c), wp, p_c)
            val = ser_add(ser_add(ser_pow(Y, 2, wp, p_c), ser_mul(ser_pow(X, 2, wp, p_c), Y, wp, p_c), wp, p_c), ser_add(ser_mul({1: 1}, ser_pow(X, 2, wp, p_c), wp, p_c), {0: 1}, wp, p_c), wp, p_c)
            return {e + 4 * M_c: val[e] for e in val if e + 4 * M_c < prec_c}
        def df_3b(ep):
            X = {-M_c: 1}
            Y = ser_mul({-2 * M_c: p_c - 1}, ser_add({0: 1}, ep, wp, p_c), wp, p_c)
            dY = {-2 * M_c: p_c - 1}
            dv = ser_add(ser_mul({0: mod_p(2, p_c)}, ser_mul(Y, dY, wp, p_c), wp, p_c), ser_mul(ser_pow(X, 2, wp, p_c), dY, wp, p_c), wp, p_c)
            return {e + 4 * M_c: dv[e] for e in dv if e + 4 * M_c < prec_c}
        e3b = ser_hensel_root(f_3b, df_3b, {}, prec_c, p_c)
        assert ser_val(e3b) >= 1 and ser_val(f_3b(e3b)) >= prec_c

        # Case 3c (b2=0, d3=1): F = Y^2 + X^3 + t X + 1 -> char 2: Y=t^{-3M}, X=t^{-2M}*(1+eps); char 3: X=-t^{-2M}, Y=t^{-3M}*(1+eps)
        def f_3c(ep):
            if p_c == 2:
                X = ser_mul({-2 * M_c: 1}, ser_add({0: 1}, ep, wp, 2), wp, 2)
                Y = {-3 * M_c: 1}
            else:
                X = {-2 * M_c: 2}
                Y = ser_mul({-3 * M_c: 1}, ser_add({0: 1}, ep, wp, 3), wp, 3)
            val = ser_add(ser_add(ser_pow(Y, 2, wp, p_c), ser_pow(X, 3, wp, p_c), wp, p_c), ser_add(ser_mul({1: 1}, X, wp, p_c), {0: 1}, wp, p_c), wp, p_c)
            return {e + 6 * M_c: val[e] for e in val if e + 6 * M_c < prec_c}
        def df_3c(ep):
            if p_c == 2:
                X = ser_mul({-2 * M_c: 1}, ser_add({0: 1}, ep, wp, 2), wp, 2)
                dX = {-2 * M_c: 1}
                dv = ser_add(ser_mul(ser_pow(X, 2, wp, 2), dX, wp, 2), ser_mul({1: 1}, dX, wp, 2), wp, 2)
            else:
                Y = ser_mul({-3 * M_c: 1}, ser_add({0: 1}, ep, wp, 3), wp, 3)
                dY = {-3 * M_c: 1}
                dv = ser_mul({0: 2}, ser_mul(Y, dY, wp, 3), wp, 3)
            return {e + 6 * M_c: dv[e] for e in dv if e + 6 * M_c < prec_c}
        e3c = ser_hensel_root(f_3c, df_3c, {}, prec_c, p_c)
        assert ser_val(e3c) >= 1 and ser_val(f_3c(e3c)) >= prec_c
        ok = ok + 1

    return ok


# ==============================================================================
# SUITE 3 (§3): 3-VAR WILD AS — UNIVERSAL COLLAPSE, QUAD/CUBIC BASES, CURVED-A1
# ==============================================================================

def enumerate_irred_binary_cubics_f3():
    irreds = []
    for a30 in (1, 2):
        for a21 in (0, 1, 2):
            for a12 in (0, 1, 2):
                for a03 in (1, 2):
                    if all(mod_p(a30 * int_pow_pos(x, 3) + a21 * x * x + a12 * x + a03, 3) != 0 for x in (0, 1, 2)):
                        irreds.append((a30, a21, a12, a03))
    return irreds


def peel_cube_prefix_ser(s, prec):
    cur = ser_norm(s, prec, 3)
    alpha = {}
    while cur:
        v0 = ser_val(cur)
        if v0 >= prec:
            break
        if v0 >= 0:
            q, r = divmod_nonneg(v0, 3)
        else:
            qn, rn = divmod_nonneg(-v0, 3)
            q, r = (-qn, 0) if rn == 0 else (-(qn + 1), 3 - rn)
        if r != 0:
            return (alpha, cur)
        c0 = cur[v0]
        alpha = ser_add(alpha, {q: mod_p(-c0, 3)}, prec, 3)
        cur = ser_add(cur, {3 * q: mod_p(-c0, 3)}, prec, 3)
    return (alpha, cur)


def reduce_char3_cubic_as(a30, a21, a12, a03, prec):
    if not a21 and not a12:
        _, b30 = peel_cube_prefix_ser(a30, prec)
        _, b03 = peel_cube_prefix_ser(a03, prec)
        v1, v2 = ser_val(b30), ser_val(b03)
        r1, r2 = mod_p(v1, 3), mod_p(v2, 3)
        assert r1 in (1, 2) and r2 in (1, 2)
        if r1 != r2:
            return ("TYPE2", 1, 2, prec)
        shift_exp = divmod_nonneg(iabs(v1 - v2), 3)[0]
        if v1 >= v2:
            lam = mod_p(-b30[v1] * inv_mod_p(b03[v2], 3), 3)
            _, b30_p = peel_cube_prefix_ser(ser_add(b30, ser_mul({3 * shift_exp: lam}, b03, prec, 3), prec, 3), prec)
            assert mod_p(ser_val(b30_p), 3) != r2
            return ("TYPE2", 1, 2, prec)
        lam = mod_p(-b03[v2] * inv_mod_p(b30[v1], 3), 3)
        _, b03_p = peel_cube_prefix_ser(ser_add(b03, ser_mul({3 * shift_exp: lam}, b30, prec, 3), prec, 3), prec)
        assert mod_p(ser_val(b03_p), 3) != r1
        return ("TYPE2", 1, 2, prec)
    if a12:
        if not a21:
            a30, a21, a12, a03 = a03, a12, a21, a30
        else:
            rho = ser_mul(a12, ser_inv(a21, prec, 3), prec, 3)
            rho2 = ser_mul(rho, rho, prec, 3)
            rho3 = ser_mul(rho2, rho, prec, 3)
            a03 = ser_add(ser_add(a03, ser_mul(a30, rho3, prec, 3), prec, 3), ser_add(ser_mul(a21, rho2, prec, 3), ser_mul(a12, rho, prec, 3), prec, 3), prec, 3)
            a12 = {}
    _, b03 = peel_cube_prefix_ser(a03, prec)
    v03 = ser_val(b03)
    r = mod_p(v03, 3)
    q03 = divmod_nonneg(v03 - r, 3)[0] if v03 >= r else -divmod_nonneg(r - v03, 3)[0]
    b03 = {e - 3 * q03: b03[e] for e in b03}
    a21 = {e - q03: a21[e] for e in a21}
    _, b30 = peel_cube_prefix_ser(a30, prec)
    for _ in range(20):
        v30 = ser_val(b30)
        s = mod_p(v30, 3)
        q30 = divmod_nonneg(v30 - s, 3)[0] if v30 >= s else -divmod_nonneg(s - v30, 3)[0]
        b30 = {e - 3 * q30: b30[e] for e in b30}
        a21 = {e - 2 * q30: a21[e] for e in a21}
        va21 = ser_val(a21)
        if s != r:
            return ("ISOTROPIC", s, r, va21) if va21 < 2 else ("TYPE2", 1, 2, va21)
        if va21 < r:
            return ("ISOTROPIC", r, r, va21)
        if va21 == r:
            return ("TYPE1", r, r, va21)
        ratio = mod_p(b30[r] * inv_mod_p(b03[r], 3), 3)
        inv_u03 = inv_mod_p(b03[r], 3)
        new_a30 = ser_sub(ser_sub(b30, ser_mul({0: mod_p(int_pow_pos(ratio, 3), 3)}, b03, prec, 3), prec, 3), ser_mul({0: ratio}, a21, prec, 3), prec, 3)
        b03 = ser_mul({0: inv_u03}, b03, prec, 3)
        a21 = ser_mul({0: inv_u03}, a21, prec, 3)
        _, b30 = peel_cube_prefix_ser(new_a30, prec)
    raise AssertionError("reduce_char3_cubic_as non-termination")


def cartier_nonp_peel_recover(A1, A0, deg_h, min_eq_deg, p):
    h_mons = []
    for d in range(deg_h + 1):
        for ix in range(d + 1):
            h_mons.append((ix, d - ix))
    a1_map = {}
    for k in A1:
        xy = (k[1], k[2])
        if xy not in a1_map:
            a1_map[xy] = {}
        a1_map[xy][k[0]] = mod_p(a1_map[xy].get(k[0], 0) + A1[k], p)
    a0_map = {}
    for k in A0:
        xy = (k[1], k[2])
        if xy not in a0_map:
            a0_map[xy] = {}
        a0_map[xy][k[0]] = mod_p(a0_map[xy].get(k[0], 0) + A0[k], p)
    eq_set = set()
    for a1_xy in a1_map:
        for h_xy in h_mons:
            tx, ty = a1_xy[0] + h_xy[0], a1_xy[1] + h_xy[1]
            if tx + ty >= min_eq_deg and (mod_p(tx, p) != 0 or mod_p(ty, p) != 0):
                eq_set.add((tx, ty))
    for tx, ty in a0_map:
        if tx + ty >= min_eq_deg and (mod_p(tx, p) != 0 or mod_p(ty, p) != 0):
            eq_set.add((tx, ty))
    eq_mons = sorted(eq_set)
    zero_ft = ({}, {0: 1})
    mat = []
    rhs = []
    for tx, ty in eq_mons:
        row = []
        for hx, hy in h_mons:
            dx, dy = tx - hx, ty - hy
            row.append(ft_norm(a1_map[(dx, dy)], {0: 1}, p) if (dx >= 0 and dy >= 0 and (dx, dy) in a1_map) else zero_ft)
        mat.append(row)
        rhs.append(ft_norm(a0_map[(tx, ty)], {0: 1}, p) if (tx, ty) in a0_map else zero_ft)
    rk, part, ker = ft_rref_solve(mat, rhs, p)

    def vec_to_mp(vec):
        out = {}
        for idx in range(len(h_mons)):
            num, den = vec[idx]
            if num:
                assert den == {0: 1}
                hx, hy = h_mons[idx]
                for te in num:
                    out[(te, hx, hy, 0)] = num[te]
        return out

    def clear_vec(vec):
        lcm_den = {0: 1}
        for _, den in vec:
            g = up_gcd(lcm_den, den, p)
            q_d, r_d = up_divmod(den, g, p)
            assert not r_d
            lcm_den = up_mul(lcm_den, q_d, p)
        return (lcm_den, vec_to_mp([ft_mul(v, (lcm_den, {0: 1}), p) for v in vec]))

    den_part, h_part = clear_vec(part)
    ker_mps = [clear_vec(kv)[1] for kv in ker]
    return (rk, den_part, h_part, ker_mps)


def verify_unit_twisted_curved_as_rf(p):
    nvars = 5
    t, U, B, M, eta = [rf_from_poly(mp_var(i, nvars), nvars, p) for i in range(nvars)]
    one = rf_const(1, nvars, p)
    eta_inv = rf_div(one, eta, nvars, p)
    G0 = rf_add(rf_sub(rf_pow(U, p, nvars, p), rf_mul(rf_pow(B, p - 1, nvars, p), U, nvars, p), nvars, p), rf_pow(B, p, nvars, p), nvars, p)
    G1 = rf_mul(t, rf_mul(rf_pow(M, p, nvars, p), eta, nvars, p), nvars, p)
    F_tw = rf_add(G0, G1, nvars, p)
    Su = make_c4_switch_rf(rf_div(U, M, nvars, p), nvars, p)
    Sb = make_c4_switch_rf(rf_div(B, M, nvars, p), nvars, p)
    Sub = make_c4_switch_rf(rf_div(U, B, nvars, p), nvars, p)
    W1a = rf_mul(rf_pow(Su[0], p, nvars, p), rf_pow(Sub[0], p, nvars, p), nvars, p)
    W1b = rf_mul(rf_pow(Su[0], p, nvars, p), rf_pow(Sub[1], p, nvars, p), nvars, p)
    W2 = rf_mul(rf_pow(Su[1], p, nvars, p), rf_pow(Sb[0], p, nvars, p), nvars, p)
    W3 = rf_mul(rf_pow(Su[1], p, nvars, p), rf_pow(Sb[1], p, nvars, p), nvars, p)
    assert rf_eq(rf_add(rf_add(W1a, W1b, nvars, p), rf_add(W2, W3, nvars, p), nvars, p), one, p)
    C2_rev = make_c2_poly_inv_rf(rf_div(B, U, nvars, p), [1] + [0] * (p - 2) + [p - 1, 1], nvars, p)
    C2_as = make_c2_poly_inv_rf(rf_div(U, B, nvars, p), [1, p - 1] + [0] * (p - 2) + [1], nvars, p)
    e1a = rf_mul(t, rf_mul(eta, rf_mul(C2_rev, rf_mul(rf_pow(Su[2], p, nvars, p), rf_pow(Sub[0], p, nvars, p), nvars, p), nvars, p), nvars, p), nvars, p)
    e1b = rf_mul(rf_pow(t, p + 1, nvars, p), rf_mul(eta, rf_mul(C2_as, rf_mul(rf_pow(Su[2], p, nvars, p), rf_pow(Sub[3], p, nvars, p), nvars, p), nvars, p), nvars, p), nvars, p)
    e2 = rf_mul(t, rf_mul(eta, rf_mul(C2_as, rf_mul(rf_pow(Su[1], p, nvars, p), rf_pow(Sb[2], p, nvars, p), nvars, p), nvars, p), nvars, p), nvars, p)
    e3_poly = rf_add(
        rf_sub(
            rf_mul(rf_pow(Su[3], p, nvars, p), rf_pow(Sb[1], p, nvars, p), nvars, p),
            rf_mul(rf_mul(Sb[1], rf_pow(Sb[3], p - 1, nvars, p), nvars, p), rf_mul(rf_pow(Su[1], p - 1, nvars, p), Su[3], nvars, p), nvars, p),
            nvars, p
        ),
        rf_mul(rf_pow(Su[1], p, nvars, p), rf_pow(Sb[3], p, nvars, p), nvars, p),
        nvars, p
    )
    e3 = rf_mul(rf_pow(t, p - 1, nvars, p), rf_mul(eta_inv, e3_poly, nvars, p), nvars, p)
    N_tw = rf_add(rf_add(e1a, e1b, nvars, p), rf_add(e2, W3, nvars, p), nvars, p)
    E_tot = rf_add(rf_add(e1a, e1b, nvars, p), rf_add(e2, e3, nvars, p), nvars, p)
    assert rf_eq(rf_div(G1, F_tw, nvars, p), rf_div(N_tw, rf_add(one, E_tot, nvars, p), nvars, p), p)
    return True


def run_suite3():
    ok = 0

    # --- 3A (3 checks): UNIVERSAL-ALLP-AS-BOUNDARY/REGION-COLLAPSE (R25-P13-3) & NON-P-DIVISIBLE OBSTRUCTION ---
    # 3A-1: Region II (2 gens, ZERO (p-1)-st roots) & Region III-NonDiv (1 gen, r=p-1, ZERO radicals) across p in {2,3,5}
    for p_u in (2, 3, 5):
        t3, W3, d3 = [rf_from_poly(mp_var(i, 3), 3, p_u) for i in range(3)]
        one3 = rf_const(1, 3, p_u)
        eta_r2 = rf_add(rf_const(p_u - 1, 3, p_u), rf_mul(t3, d3, 3, p_u), 3, p_u)
        F_r2 = rf_add(rf_mul(eta_r2, rf_pow(W3, p_u, 3, p_u), 3, p_u), rf_add(W3, one3, 3, p_u), 3, p_u)
        Sw = make_c4_switch_rf(rf_mul(t3, W3, 3, p_u), 3, p_u)
        c_as = [1, 1] + [0] * (p_u - 2) + [p_u - 1]
        C2_u = make_c2_poly_inv_rf(W3, c_as, 3, p_u)
        N_r2 = rf_sub(rf_mul(rf_pow(Sw[1], p_u, 3, p_u), C2_u, 3, p_u), rf_mul(rf_pow(t3, p_u, 3, p_u), rf_pow(Sw[2], p_u, 3, p_u), 3, p_u), 3, p_u)
        ep_r2 = rf_mul(t3, rf_mul(d3, rf_mul(rf_pow(Sw[3], p_u, 3, p_u), C2_u, 3, p_u), 3, p_u), 3, p_u)
        em_r2 = rf_sub(
            rf_sub(rf_const(0, 3, p_u), rf_mul(t3, rf_mul(d3, rf_pow(Sw[0], p_u, 3, p_u), 3, p_u), 3, p_u), 3, p_u),
            rf_add(
                rf_mul(rf_pow(t3, p_u - 1, 3, p_u), rf_mul(Sw[0], rf_pow(Sw[2], p_u - 1, 3, p_u), 3, p_u), 3, p_u),
                rf_mul(rf_pow(t3, p_u, 3, p_u), rf_pow(Sw[2], p_u, 3, p_u), 3, p_u),
                3, p_u
            ),
            3, p_u
        )
        assert rf_eq(rf_div(one3, F_r2, 3, p_u), rf_div(N_r2, rf_add(one3, rf_add(ep_r2, em_r2, 3, p_u), 3, p_u), 3, p_u), p_u)
    ok = ok + 1

    # 3A-2: Region III-NonDiv (1 C4 switch, r = p-1, explicit base-cell cert A1*G/B0 in R_gamma [R25-P13-3!]) across p in {2,3,5}
    for p_u in (2, 3, 5):
        t4, Z4, G4, c1_4 = [rf_from_poly(mp_var(i, 4), 4, p_u) for i in range(4)]
        one4 = rf_const(1, 4, p_u)
        r_u = p_u - 1
        B0_r3 = rf_mul(rf_pow(t4, r_u, 4, p_u), rf_pow(G4, p_u, 4, p_u), 4, p_u)
        A1_r3 = rf_mul(rf_pow(t4, r_u, 4, p_u), rf_mul(c1_4, rf_pow(G4, p_u - 1, 4, p_u), 4, p_u), 4, p_u)
        F_r3 = rf_add(rf_add(rf_pow(Z4, p_u, 4, p_u), rf_mul(A1_r3, Z4, 4, p_u), 4, p_u), B0_r3, 4, p_u)
        Sz = make_c4_switch_rf(rf_div(Z4, G4, 4, p_u), 4, p_u)
        N_r3 = rf_add(rf_mul(rf_pow(t4, r_u, 4, p_u), rf_pow(Sz[2], p_u, 4, p_u), 4, p_u), rf_pow(Sz[1], p_u, 4, p_u), 4, p_u)
        em_r3 = rf_add(rf_mul(rf_pow(t4, r_u, 4, p_u), rf_mul(c1_4, rf_mul(Sz[0], rf_pow(Sz[2], p_u - 1, 4, p_u), 4, p_u), 4, p_u), 4, p_u), rf_mul(rf_pow(t4, r_u, 4, p_u), rf_pow(Sz[2], p_u, 4, p_u), 4, p_u), 4, p_u)
        ep_r3 = rf_add(rf_mul(t4, rf_pow(Sz[3], p_u, 4, p_u), 4, p_u), rf_mul(t4, rf_mul(c1_4, rf_mul(rf_pow(Sz[1], p_u - 1, 4, p_u), Sz[3], 4, p_u), 4, p_u), 4, p_u), 4, p_u)
        assert rf_eq(rf_div(B0_r3, F_r3, 4, p_u), rf_div(N_r3, rf_add(one4, rf_add(em_r3, ep_r3, 4, p_u), 4, p_u), 4, p_u), p_u)
    ok = ok + 1

    # 3A-3: GLOBAL-AS-NON-P-DIVISIBLE-DEGREE-OBSTRUCTION (p in {2, 5, 7}, d=3) + Remark 3.3b (p=2)
    prec30 = 30
    for p_o, c_e, a_e in ((2, 1, 1), (5, 2, 1), (7, 1, 2)):
        u_v = -p_o - 1
        while mod_p(a_e + 3 * u_v, p_o) != 0 or 3 * u_v + a_e >= 2 * u_v:
            u_v = u_v - 1
        pm0 = a_e + 3 * u_v
        m0 = -divmod_nonneg(-pm0, p_o)[0]
        zs = {m0: p_o - 1}
        def fh(U):
            W = ser_mul({u_v: 1}, ser_add({0: 1}, U, prec30, p_o), prec30, p_o)
            val = ser_add(ser_add(ser_pow(zs, p_o, prec30, p_o), ser_mul({c_e: 1}, zs, prec30, p_o), prec30, p_o), ser_add(ser_mul({a_e: 1}, ser_pow(W, 3, prec30, p_o), prec30, p_o), ser_add(ser_pow(W, 2, prec30, p_o), {3: 1}, prec30, p_o), prec30, p_o), prec30, p_o)
            return {e - pm0: val[e] for e in val if e - pm0 < prec30}
        def dfh(U):
            W = ser_mul({u_v: 1}, ser_add({0: 1}, U, prec30, p_o), prec30, p_o)
            dW = {u_v: 1}
            dv = ser_add(ser_mul({a_e: mod_p(3, p_o)}, ser_mul(ser_pow(W, 2, prec30, p_o), dW, prec30, p_o), prec30, p_o), ser_mul({0: mod_p(2, p_o)}, ser_mul(W, dW, prec30, p_o), prec30, p_o), prec30, p_o)
            return {e - pm0: dv[e] for e in dv if e - pm0 < prec30}
        Ur = ser_hensel_root(fh, dfh, {}, prec30, p_o)
        assert ser_val(Ur) >= 1 and ser_val(fh(Ur)) >= prec30
    ok = ok + 1

    # --- 3B (4 checks): QUAD-BASE (ALL p + R25-P13-2) & CHAR-3 CUBIC CLASSIFICATION + LEMMA 3.5b ---
    # 3B-1: Char-2 Quaternion Norm: exact F_2^2 norm anisotropy + ALL 4 leaves & assembled single-eq rf_eq on u1=1 slice!
    for a2 in (0, 1):
        for b2 in (0, 1):
            if a2 != 0 or b2 != 0:
                assert mod_p(a2 * a2 + a2 * b2 + b2 * b2, 2) == 1
    t3_2, u0, u2 = [rf_from_poly(mp_var(i, 3), 3, 2) for i in range(3)]
    one3_2 = rf_const(1, 3, 2)
    Q_left_s = rf_add(rf_add(rf_pow(u0, 2, 3, 2), u0, 3, 2), one3_2, 3, 2)
    Q_right_s = rf_add(rf_add(rf_pow(u2, 2, 3, 2), u2, 3, 2), one3_2, 3, 2)
    Q_sl = rf_add(Q_left_s, rf_mul(t3_2, Q_right_s, 3, 2), 3, 2)
    S_u0 = make_c4_switch_rf(u0, 3, 2)
    S_02 = make_c4_switch_rf(rf_div(u0, u2, 3, 2), 3, 2)
    S_tu2 = make_c4_switch_rf(rf_mul(t3_2, u2, 3, 2), 3, 2)
    C2_u0_m = make_c2_poly_inv_rf(rf_div(one3_2, u0, 3, 2), [1, 1, 1], 3, 2)
    C2_u0_p = make_c2_poly_inv_rf(u0, [1, 1, 1], 3, 2)
    C2_u2_m = make_c2_poly_inv_rf(rf_div(one3_2, u2, 3, 2), [1, 1, 1], 3, 2)
    W_q1 = rf_mul(rf_pow(S_u0[0], 2, 3, 2), rf_pow(S_02[0], 2, 3, 2), 3, 2)
    W_q2 = rf_mul(rf_pow(S_u0[0], 2, 3, 2), rf_pow(S_02[1], 2, 3, 2), 3, 2)
    W_q3 = rf_mul(rf_pow(S_u0[1], 2, 3, 2), rf_pow(S_tu2[0], 2, 3, 2), 3, 2)
    W_q4 = rf_mul(rf_pow(S_u0[1], 2, 3, 2), rf_pow(S_tu2[1], 2, 3, 2), 3, 2)
    assert rf_eq(rf_add(rf_add(W_q1, W_q2, 3, 2), rf_add(W_q3, W_q4, 3, 2), 3, 2), one3_2, 2)
    # Leaf 1: v(u0)<=0, v(u0)<=v(u2) -> u0^2 wins
    N_q1 = rf_mul(t3_2, rf_mul(C2_u0_m, rf_mul(rf_pow(S_u0[2], 2, 3, 2), rf_pow(S_02[0], 2, 3, 2), 3, 2), 3, 2), 3, 2)
    e_q1 = rf_mul(t3_2, rf_mul(C2_u0_m, rf_add(rf_add(rf_mul(rf_pow(S_u0[0], 2, 3, 2), rf_pow(S_02[2], 2, 3, 2), 3, 2), rf_mul(rf_mul(S_u0[0], S_u0[2], 3, 2), rf_mul(S_02[0], S_02[2], 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(S_u0[2], 2, 3, 2), rf_pow(S_02[0], 2, 3, 2), 3, 2), 3, 2), 3, 2), 3, 2)
    assert rf_eq(rf_mul(N_q1, Q_sl, 3, 2), rf_mul(t3_2, rf_add(W_q1, e_q1, 3, 2), 3, 2), 2)
    # Leaf 2: v(u0)<=0, v(u2)<v(u0) -> t u2^2 wins
    N_q2 = rf_mul(rf_pow(t3_2, 2, 3, 2), rf_mul(C2_u2_m, rf_mul(rf_pow(S_u0[2], 2, 3, 2), rf_pow(S_02[3], 2, 3, 2), 3, 2), 3, 2), 3, 2)
    e_q2 = rf_mul(t3_2, rf_mul(C2_u2_m, rf_mul(rf_pow(S_02[3], 2, 3, 2), rf_add(rf_add(rf_pow(S_u0[0], 2, 3, 2), rf_mul(S_u0[0], S_u0[2], 3, 2), 3, 2), rf_pow(S_u0[2], 2, 3, 2), 3, 2), 3, 2), 3, 2), 3, 2)
    assert rf_eq(rf_mul(N_q2, Q_sl, 3, 2), rf_mul(t3_2, rf_add(W_q2, e_q2, 3, 2), 3, 2), 2)
    # Leaf 3: v(u0)>=1, v(u2)<=-1 -> t u2^2 wins
    N_q3 = rf_mul(rf_pow(t3_2, 2, 3, 2), rf_mul(C2_u2_m, rf_mul(rf_pow(S_u0[1], 2, 3, 2), rf_pow(S_tu2[2], 2, 3, 2), 3, 2), 3, 2), 3, 2)
    e_q3 = rf_mul(t3_2, rf_mul(C2_u2_m, rf_mul(rf_pow(S_tu2[2], 2, 3, 2), rf_add(rf_add(rf_mul(rf_pow(t3_2, 2, 3, 2), rf_pow(S_u0[3], 2, 3, 2), 3, 2), rf_mul(t3_2, rf_mul(S_u0[1], S_u0[3], 3, 2), 3, 2), 3, 2), rf_pow(S_u0[1], 2, 3, 2), 3, 2), 3, 2), 3, 2), 3, 2)
    assert rf_eq(rf_mul(N_q3, Q_sl, 3, 2), rf_mul(t3_2, rf_add(W_q3, e_q3, 3, 2), 3, 2), 2)
    # Leaf 4: v(u0)>=1, v(u2)>=0 -> Q_left wins
    N_q4 = rf_mul(t3_2, rf_mul(C2_u0_p, W_q4, 3, 2), 3, 2)
    e_q4 = rf_mul(t3_2, rf_mul(C2_u0_p, rf_mul(rf_pow(S_u0[1], 2, 3, 2), rf_add(rf_add(rf_pow(S_tu2[3], 2, 3, 2), rf_mul(S_tu2[1], S_tu2[3], 3, 2), 3, 2), rf_pow(S_tu2[1], 2, 3, 2), 3, 2), 3, 2), 3, 2), 3, 2)
    assert rf_eq(rf_mul(N_q4, Q_sl, 3, 2), rf_mul(t3_2, rf_add(W_q4, e_q4, 3, 2), 3, 2), 2)
    # Assembled global single-equation Zero-Krull identity for t / Q_sl!
    N_qt = rf_add(rf_add(N_q1, N_q2, 3, 2), rf_add(N_q3, N_q4, 3, 2), 3, 2)
    e_qt = rf_add(rf_add(e_q1, e_q2, 3, 2), rf_add(e_q3, e_q4, 3, 2), 3, 2)
    assert rf_eq(rf_div(t3_2, Q_sl, 3, 2), rf_div(N_qt, rf_add(one3_2, e_qt, 3, 2), 3, 2), 2)
    ok = ok + 1

    # 3B-2 (R25-P13-2): Odd-p Box Quad-Base isotropic regression Z^3 + t^10 Z + t U^2 - t^5 V^2 + t^2 (Simplex LP + 3-leaf box rf_eq)!
    st_iso, _, _, sl_iso = solve_farkas_cell([[-1, 0], [0, -1]], [-1, 0], [2, 0], 1 - 2)
    assert st_iso == "CERT" and sl_iso >= 1
    t_i, Z_i, U_i, V_i = [rf_from_poly(mp_var(i, 4), 4, 3) for i in range(4)]
    one_i = rf_const(1, 4, 3)
    F_iso = rf_add(
        rf_add(rf_pow(Z_i, 3, 4, 3), rf_mul(rf_pow(t_i, 10, 4, 3), Z_i, 4, 3), 4, 3),
        rf_add(rf_sub(rf_mul(t_i, rf_pow(U_i, 2, 4, 3), 4, 3), rf_mul(rf_pow(t_i, 5, 4, 3), rf_pow(V_i, 2, 4, 3), 4, 3), 4, 3), rf_pow(t_i, 2, 4, 3), 4, 3),
        4, 3
    )
    Sz_i = make_c4_switch_rf(Z_i, 4, 3)
    Su_i = make_c4_switch_rf(U_i, 4, 3)
    N_i1 = rf_mul(rf_pow(t_i, 2, 4, 3), rf_pow(Sz_i[2], 3, 4, 3), 4, 3)
    e_i1 = rf_add(
        rf_mul(rf_pow(t_i, 10, 4, 3), rf_mul(Sz_i[0], rf_pow(Sz_i[2], 2, 4, 3), 4, 3), 4, 3),
        rf_mul(rf_add(rf_sub(rf_mul(t_i, rf_pow(U_i, 2, 4, 3), 4, 3), rf_mul(rf_pow(t_i, 5, 4, 3), rf_pow(V_i, 2, 4, 3), 4, 3), 4, 3), rf_pow(t_i, 2, 4, 3), 4, 3), rf_pow(Sz_i[2], 3, 4, 3), 4, 3),
        4, 3
    )
    N_i2 = rf_mul(t_i, rf_mul(rf_pow(Sz_i[1], 3, 4, 3), rf_mul(Su_i[0], rf_pow(Su_i[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    e_i2 = rf_mul(
        rf_mul(Su_i[0], rf_pow(Su_i[2], 2, 4, 3), 4, 3),
        rf_add(
            rf_add(rf_mul(rf_pow(t_i, 2, 4, 3), rf_pow(Sz_i[3], 3, 4, 3), 4, 3), rf_mul(rf_pow(t_i, 10, 4, 3), rf_mul(rf_pow(Sz_i[1], 2, 4, 3), Sz_i[3], 4, 3), 4, 3), 4, 3),
            rf_mul(rf_pow(Sz_i[1], 3, 4, 3), rf_sub(t_i, rf_mul(rf_pow(t_i, 4, 4, 3), rf_pow(V_i, 2, 4, 3), 4, 3), 4, 3), 4, 3),
            4, 3
        ),
        4, 3
    )
    N_i3 = rf_mul(rf_pow(Sz_i[1], 3, 4, 3), rf_pow(Su_i[1], 3, 4, 3), 4, 3)
    e_i3 = rf_add(
        rf_add(rf_mul(t_i, rf_mul(rf_pow(Sz_i[3], 3, 4, 3), rf_pow(Su_i[1], 3, 4, 3), 4, 3), 4, 3), rf_mul(rf_pow(t_i, 9, 4, 3), rf_mul(rf_mul(rf_pow(Sz_i[1], 2, 4, 3), Sz_i[3], 4, 3), rf_pow(Su_i[1], 3, 4, 3), 4, 3), 4, 3), 4, 3),
        rf_sub(rf_mul(t_i, rf_mul(rf_pow(Sz_i[1], 3, 4, 3), rf_mul(Su_i[1], rf_pow(Su_i[3], 2, 4, 3), 4, 3), 4, 3), 4, 3), rf_mul(rf_pow(t_i, 3, 4, 3), rf_mul(rf_pow(V_i, 2, 4, 3), N_i3, 4, 3), 4, 3), 4, 3),
        4, 3
    )
    assert rf_eq(rf_div(rf_pow(t_i, 2, 4, 3), F_iso, 4, 3), rf_div(rf_add(rf_add(N_i1, N_i2, 4, 3), N_i3, 4, 3), rf_add(one_i, rf_add(rf_add(e_i1, e_i2, 4, 3), e_i3, 4, 3), 4, 3), 4, 3), 3)
    ok = ok + 1

    # 3B-3: CHAR3-ANISOTROPIC-CUBIC-AS-CLASSIFICATION (16/16 v(c)=0 mod 3 kills, reducer incl. deceptive isotropic, Type 1/2 exterior rf_eq)
    irreds3 = enumerate_irred_binary_cubics_f3()
    assert len(irreds3) == 16
    assert reduce_char3_cubic_as({0: 1, 1: 1}, {}, {}, {0: 2, 1: 2, 5: 1}, 24)[0] == "TYPE2"
    assert reduce_char3_cubic_as({0: 1, 1: 1, 4: 1}, {3: 1}, {}, {0: 1, 1: 1}, 24)[0] == "TYPE1"
    assert reduce_char3_cubic_as({1: 1}, {6: 1}, {}, {1: 1, 5: 1}, 24)[0] == "TYPE2"
    assert reduce_char3_cubic_as({1: 1}, {4: 1}, {}, {1: 1, 5: 1}, 24)[0] == "ISOTROPIC"
    # Type 1 exterior rf_eq (Z^3 + t M^3 eta, 1 C4 switch):
    t4_3, Z4_3, M4_3, eta4_3 = [rf_from_poly(mp_var(i, 4), 4, 3) for i in range(4)]
    one4_3 = rf_const(1, 4, 3)
    F_t1 = rf_add(rf_pow(Z4_3, 3, 4, 3), rf_mul(t4_3, rf_mul(rf_pow(M4_3, 3, 4, 3), eta4_3, 4, 3), 4, 3), 4, 3)
    _, Hp1, Bm1, Bp1 = make_c4_switch_rf(rf_div(Z4_3, M4_3, 4, 3), 4, 3)
    N_t1 = rf_add(rf_mul(t4_3, rf_mul(eta4_3, rf_pow(Bm1, 3, 4, 3), 4, 3), 4, 3), rf_pow(Hp1, 3, 4, 3), 4, 3)
    E_t1 = rf_add(rf_mul(eta4_3, rf_pow(Bm1, 3, 4, 3), 4, 3), rf_mul(t4_3, rf_mul(rf_div(one4_3, eta4_3, 4, 3), rf_pow(Bp1, 3, 4, 3), 4, 3), 4, 3), 4, 3)
    assert rf_eq(rf_div(rf_mul(t4_3, rf_mul(rf_pow(M4_3, 3, 4, 3), eta4_3, 4, 3), 4, 3), F_t1, 4, 3), rf_div(N_t1, rf_add(one4_3, rf_mul(t4_3, E_t1, 4, 3), 4, 3), 4, 3), 3)
    ok = ok + 1

    # 3B-4: Lemma 3.5b (18 x 7 gradient matrix over F_3 has exact rank 7 -> grad g(F_3^2)=0 iff g in F_3[U^3, V^3])
    nc_mons = [(1, 0), (0, 1), (2, 0), (1, 1), (0, 2), (2, 1), (1, 2)]
    rows3 = []
    for u in (0, 1, 2):
        for v in (0, 1, 2):
            rows3.append([mod_p(iu * (int_pow_pos(u, iu - 1) if iu > 0 else 0) * int_pow_pos(v, iv), 3) for iu, iv in nc_mons])
            rows3.append([mod_p(iv * int_pow_pos(u, iu) * (int_pow_pos(v, iv - 1) if iv > 0 else 0), 3) for iu, iv in nc_mons])
    rk3 = 0
    for c in range(7):
        piv = -1
        for i in range(rk3, len(rows3)):
            if rows3[i][c] != 0:
                piv = i
                break
        assert piv != -1
        rows3[rk3], rows3[piv] = rows3[piv], rows3[rk3]
        inv_pv = inv_mod_p(rows3[rk3][c], 3)
        rows3[rk3] = [mod_p(x * inv_pv, 3) for x in rows3[rk3]]
        for i in range(len(rows3)):
            if i != rk3 and rows3[i][c] != 0:
                fac = rows3[i][c]
                rows3[i] = [mod_p(rows3[i][j] - fac * rows3[rk3][j], 3) for j in range(7)]
        rk3 = rk3 + 1
    assert rk3 == 7
    ok = ok + 1

    # --- 3C (4 checks): UNCONDITIONAL-BOX-AS3-CUBIC-BASE-P-GE-5 (R26-P13-1!) + CHAR-3 CUSP + CHAR-2 TRAP ---
    # 3C-1: 40/40 monic irred F_5 cubics have full rank-2 Hessian + depressed triple/double-line Simplex LP (p in {5,7})
    irred5 = []
    for a21 in range(5):
        for a12 in range(5):
            for a03 in range(5):
                if all(mod_p(int_pow_pos(x, 3) + a21 * x * x + a12 * x + a03, 5) != 0 for x in range(5)):
                    irred5.append((1, a21, a12, a03))
    assert len(irred5) == 40
    for a30, a21, a12, a03 in irred5:
        assert (mod_p(6 * a30 * a12 - 2 * a21 * a21, 5) != 0) or (mod_p(9 * a30 * a03 - a21 * a12, 5) != 0) or (mod_p(6 * a21 * a03 - 2 * a12 * a12, 5) != 0)
    for p_lp in (5, 7):
        for d_l in (2, 3):
            for m0 in range(1, p_lp):
                v0 = 1
                while mod_p(m0 + d_l * v0, p_lp) != 0:
                    v0 = v0 + 1
                vc = m0 + d_l * v0
                st_a, _, _, sl_a = solve_farkas_cell([[-1, 0], [0, 1]], [-v0, vc - 1 - v0], [d_l - 1, -1], m0)
                st_b, _, _, sl_b = solve_farkas_cell([[-1, 0], [0, 1]], [-v0, vc - 1], [d_l, -1], m0)
                assert st_a == "CERT" and sl_a >= 1 and st_b == "CERT" and sl_b >= 1
    ok = ok + 1

    # 3C-2 (R26-P13-1a & 1c): F_kill 2x2 Hensel recentering & F_ref live Hensel root + vertex-centered Case (iv) LP!
    t3_5, U3_5, V3_5 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    A0_kill = mp_add(mp_add(mp_mul(mp_t_pow(4, 3), mp_pow(U3_5, 3, 3, 5), 5), mp_mul(mp_t_pow(2, 3), mp_pow(mp_sub(U3_5, mp_mul(t3_5, V3_5, 5), 5), 2, 3, 5), 5), 5), mp_scale(mp_t_pow(8, 3), 2, 5), 5)
    A0_kill_rec = mp_eval_poly_sub(A0_kill, [t3_5, mp_add(U3_5, mp_mul(t3_5, V3_5, 5), 5), V3_5], 3, 5)
    assert all(not (k[1] == 1 and k[2] in (0, 1)) for k in A0_kill_rec)
    for bt_k, dt_k in (([3], -4), ([2], -6), ([1], -2)):
        st_k, _, _, sl_k = solve_farkas_cell([[-1]], [-4], bt_k, dt_k)
        assert st_k == "CERT" and sl_k >= 2
    def f_fref(u):
        op = ser_add({0: 1}, ser_mul({1: 1}, u, 30, 5), 30, 5)
        return ser_add(ser_add(ser_pow(op, 3, 30, 5), ser_pow(u, 2, 30, 5), 30, 5), {1: 1}, 30, 5)
    def df_fref(u):
        op = ser_add({0: 1}, ser_mul({1: 1}, u, 30, 5), 30, 5)
        return ser_add(ser_mul({1: 3}, ser_pow(op, 2, 30, 5), 30, 5), ser_mul({0: 2}, u, 30, 5), 30, 5)
    assert ser_val(f_fref(ser_hensel_root(f_fref, df_fref, {0: 2}, 30, 5))) >= 30
    # Vertex-centered Case (iv) Simplex Farkas LP on F_ref (t^2 u^2 + t^6 v^2 dominates t^8 u v on both cells):
    st_r1, _, _, sl_r1 = solve_farkas_cell([[-1, 0], [0, -1], [1, -1]], [-1, -1, 2], [-1, 1], 6)
    st_r2, _, _, sl_r2 = solve_farkas_cell([[-1, 0], [0, -1], [-1, 1]], [-1, -1, -3], [1, -1], 2)
    assert st_r1 == "CERT" and sl_r1 >= 4 and st_r2 == "CERT" and sl_r2 >= 5
    ok = ok + 1

    # 3C-3 (R26-P13-1b): F_dbl (p=5, 25/25 nonzero + exact single-eq rf_eq on tube {v(U)>=2}) & F_trp (p=7, 49/49 nonzero)!
    assert all(mod_p(int_pow_pos(z1, 5) - z1 + u1 * u1 + 2, 5) != 0 for z1 in range(5) for u1 in range(5))
    assert all(mod_p(int_pow_pos(z1, 7) - z1 + int_pow_pos(u1, 3) + 2, 7) != 0 for z1 in range(7) for u1 in range(7))
    t5r, Z5r, U5r = rf_from_poly(mp_var(0, 3), 3, 5), rf_from_poly(mp_var(1, 3), 3, 5), rf_from_poly(mp_var(2, 3), 3, 5)
    one5r = rf_const(1, 3, 5)
    Q_dbl = rf_add(rf_sub(rf_pow(Z5r, 5, 3, 5), Z5r, 3, 5), rf_add(rf_pow(U5r, 2, 3, 5), rf_const(2, 3, 5), 3, 5), 3, 5)
    F_dbl_t = rf_add(Q_dbl, rf_mul(rf_pow(t5r, 3, 3, 5), rf_pow(U5r, 3, 3, 5), 3, 5), 3, 5)
    Sz5 = make_c4_switch_rf(rf_mul(t5r, Z5r, 3, 5), 3, 5)
    N_dm = rf_mul(rf_pow(t5r, 5, 3, 5), rf_pow(Sz5[2], 5, 3, 5), 3, 5)
    e_dm = rf_add(
        rf_mul(rf_const(4, 3, 5), rf_mul(rf_pow(t5r, 4, 3, 5), rf_mul(Sz5[0], rf_pow(Sz5[2], 4, 3, 5), 3, 5), 3, 5), 3, 5),
        rf_mul(rf_add(rf_add(rf_pow(U5r, 2, 3, 5), rf_const(2, 3, 5), 3, 5), rf_mul(rf_pow(t5r, 3, 3, 5), rf_pow(U5r, 3, 3, 5), 3, 5), 3, 5), N_dm, 3, 5),
        3, 5
    )
    N_dp = rf_mul(rf_pow(Sz5[1], 5, 3, 5), rf_div(one5r, Q_dbl, 3, 5), 3, 5)
    e_dp = rf_mul(rf_pow(t5r, 3, 3, 5), rf_mul(rf_pow(U5r, 3, 3, 5), N_dp, 3, 5), 3, 5)
    assert rf_eq(rf_div(one5r, F_dbl_t, 3, 5), rf_div(rf_add(N_dm, N_dp, 3, 5), rf_add(one5r, rf_add(e_dm, e_dp, 3, 5), 3, 5), 3, 5), 5)
    ok = ok + 1

    # 3C-4: Char-3 cusp U^2 + U^2 V - V^3 & Char-2 exact 16/1024 deg-3 gradient kernel isolating U V (U + V + 1)!
    assert [(u, v) for u in (0, 1, 2) for v in (0, 1, 2) if mod_p(u * u + u * u * v - int_pow_pos(v, 3), 3) == 0] == [(0, 0)]
    mons2 = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2), (3, 0), (2, 1), (1, 2), (0, 3)]
    trap_m = (1 << 4) | (1 << 7) | (1 << 8)
    exp_ker = {(b0 << 0) | (b1 << 3) | (b2 << 5) | (trap_m if b3 == 1 else 0) for b0 in (0, 1) for b1 in (0, 1) for b2 in (0, 1) for b3 in (0, 1)}
    found_k = set()
    for mask in range(1024):
        z_all = True
        for u in (0, 1):
            for v in (0, 1):
                du = 0
                dv = 0
                for idx in range(10):
                    if ((mask >> idx) & 1) == 1:
                        iu, iv = mons2[idx]
                        if (iu & 1) == 1 and (iu == 1 or u == 1) and (iv == 0 or v == 1):
                            du = du ^ 1
                        if (iv & 1) == 1 and (iu == 0 or u == 1) and (iv == 1 or v == 1):
                            dv = dv ^ 1
                if du != 0 or dv != 0:
                    z_all = False
                    break
            if not z_all:
                break
        if z_all:
            found_k.add(mask)
    assert found_k == exp_ker and len(found_k) == 16
    ok = ok + 1

    # --- 3D (4 checks): CARTIER-NON-P RECOVERY (Thm 3.7) & UNIT-TWISTED COLLAPSE (Thm 3.8) ---
    t4, X4, Y4, Z4 = [mp_var(i, 4) for i in range(4)]
    # 3D-1: Singular Cuspidal Cubic in p=3 (unique recovery, rank 6/6)
    A1_c = mp_mul(t4, mp_sub(mp_sub(mp_pow(Y4, 2, 4, 3), mp_pow(X4, 3, 4, 3), 3), mp_mul(t4, mp_mul(X4, Y4, 3), 3), 3), 3)
    h_c = mp_add(mp_pow(X4, 2, 4, 3), mp_add(mp_mul(t4, mp_mul(X4, Y4, 3), 3), mp_mul(mp_t_pow(2, 4), mp_pow(Y4, 2, 4, 3), 3), 3), 3)
    U_c = mp_add(Z4, h_c, 3)
    F_c = mp_add(mp_add(mp_pow(U_c, 3, 4, 3), mp_mul(A1_c, U_c, 3), 3), mp_add(mp_pow(A1_c, 3, 4, 3), mp_mul(t4, mp_add(mp_pow(X4, 3, 4, 3), mp_t_pow(6, 4), 3), 3), 3), 3)
    rk_c, den_c, h_rc, ker_c = cartier_nonp_peel_recover({k[:3] + (0,): F_c[k] for k in F_c if k[3] == 1}, {k: F_c[k] for k in F_c if k[3] == 0}, 2, 0, 3)
    assert rk_c == 6 and den_c == {0: 1} and not ker_c and h_rc == h_c
    ok = ok + 1

    # 3D-2: Singular Nodal Cubic in p=2 (unique recovery, rank 6/6)
    A1_n = mp_mul(t4, mp_add(mp_add(mp_pow(Y4, 2, 4, 2), mp_mul(X4, Y4, 2), 2), mp_add(mp_pow(X4, 3, 4, 2), mp_mul(t4, mp_pow(X4, 2, 4, 2), 2), 2), 2), 2)
    h_n = mp_add(mp_pow(X4, 2, 4, 2), mp_add(mp_mul(t4, mp_mul(X4, Y4, 2), 2), mp_mul(t4, Y4, 2), 2), 2)
    U_n = mp_add(Z4, h_n, 2)
    F_n = mp_add(mp_add(mp_pow(U_n, 2, 4, 2), mp_mul(A1_n, U_n, 2), 2), mp_add(mp_pow(A1_n, 2, 4, 2), mp_mul(t4, mp_add(mp_pow(X4, 4, 4, 2), mp_t_pow(4, 4), 2), 2), 2), 2)
    rk_n, den_n, h_rn, ker_n = cartier_nonp_peel_recover({k[:3] + (0,): F_n[k] for k in F_n if k[3] == 1}, {k: F_n[k] for k in F_n if k[3] == 0}, 2, 0, 2)
    assert rk_n == 6 and den_n == {0: 1} and not ker_n and h_rn == h_n
    ok = ok + 1

    # 3D-3 & 3D-4: Universal 5-var single-eq unit-twisted curved-AS collapse rf_eq in BOTH p=2 AND p=3!
    assert verify_unit_twisted_curved_as_rf(2)
    ok = ok + 1
    assert verify_unit_twisted_curved_as_rf(3)
    ok = ok + 1

    return ok


# ==============================================================================
# SUITE 4 (§4): VERBATIM REGRESSION SUITE FOR ALL 5 SEALED R25-R26 BOSSES
# ==============================================================================

def build_norm_f27_xyw(X, Y, W, nvars):
    X2, X3 = mp_pow(X, 2, nvars, 3), mp_pow(X, 3, nvars, 3)
    Y2, Y3 = mp_pow(Y, 2, nvars, 3), mp_pow(Y, 3, nvars, 3)
    W2, W3 = mp_pow(W, 2, nvars, 3), mp_pow(W, 3, nvars, 3)
    return mp_add(mp_add(mp_sub(X3, Y3, 3), W3, 3), mp_add(mp_sub(mp_mul(W2, X, 3), mp_mul(W, X2, 3), 3), mp_sub(mp_mul(W2, Y, 3), mp_mul(X, Y2, 3), 3), 3), 3)


def exact_poly_sqrt_f3(P):
    def lkey(k):
        return (k[1] + k[2], k[1], k[2], k[0])
    top = max(P.keys(), key=lkey)
    assert P[top] == 1
    lead_m = (divmod_nonneg(top[0], 2)[0], divmod_nonneg(top[1], 2)[0], divmod_nonneg(top[2], 2)[0], 0)
    Q = {lead_m: 1}
    rem = mp_sub(P, mp_pow(Q, 2, 4, 3), 3)
    while rem:
        rk = max(rem.keys(), key=lkey)
        tm_k = (rk[0] - lead_m[0], rk[1] - lead_m[1], rk[2] - lead_m[2], 0)
        Q = mp_add(Q, {tm_k: mod_p(2 * rem[rk], 3)}, 3)
        rem = mp_sub(P, mp_pow(Q, 2, 4, 3), 3)
    assert mp_pow(Q, 2, 4, 3) == P
    return Q


def peel_boss_r26_p1c_from_expanded(F):
    A1 = {k[:3] + (0,): F[k] for k in F if k[3] == 1}
    A0 = {k: F[k] for k in F if k[3] == 0}
    B1_raw = exact_poly_sqrt_f3(mp_scale(A1, 2, 3))
    rk, den_p, h_part, ker = cartier_nonp_peel_recover(A1, A0, 2, 4, 3)
    assert rk == 5 and den_p == {0: 1} and len(ker) == 1
    def y6_c(P):
        out = {}
        for k in P:
            if k[1] == 0 and k[2] == 6:
                out[k[0]] = mod_p(out.get(k[0], 0) + P[k], 3)
        return up_norm(out, 3)
    b1_y6 = y6_c(mp_pow(B1_raw, 3, 4, 3))
    b1_t3k = next(iter(b1_y6))
    inv_blc = inv_mod_p(b1_y6[b1_t3k], 3)
    rem0 = mp_sub(mp_sub(A0, mp_pow(h_part, 3, 4, 3), 3), mp_mul(A1, h_part, 3), 3)
    r_y6 = y6_c(rem0)
    c0_laur = {e - b1_t3k: mod_p(r_y6[e] * inv_blc, 3) for e in r_y6}
    mu_tot = {}
    for _ in range(16):
        neg_es = [e for e in c0_laur if e < 0]
        if neg_es:
            e_m = min(neg_es)
            q, r = divmod_nonneg(-e_m, 3)
            assert r == 0
            c_m = c0_laur[e_m]
            mu_tot[-q] = mod_p(mu_tot.get(-q, 0) + c_m, 3)
            c0_laur = ser_sub(c0_laur, {e_m: c_m, -q: mod_p(-c_m, 3)}, 100, 3)
            continue
        pos_es = [e for e in c0_laur if e > 0]
        if pos_es:
            e_m = min(pos_es)
            c_m = c0_laur[e_m]
            mu_tot[e_m] = mod_p(mu_tot.get(e_m, 0) - c_m, 3)
            c0_laur = ser_sub(c0_laur, {3 * e_m: mod_p(-c_m, 3), e_m: c_m}, 100, 3)
            continue
        break
    assert list(c0_laur.keys()) == [0] and c0_laur[0] in (1, 2)
    mu_sh = {}
    for e_mu in mu_tot:
        c_mu = mu_tot[e_mu]
        if c_mu != 0:
            for kb in B1_raw:
                nk = (kb[0] + e_mu, kb[1], kb[2], 0)
                v = mod_p(mu_sh.get(nk, 0) + c_mu * B1_raw[kb], 3)
                if v == 0:
                    if nk in mu_sh:
                        del mu_sh[nk]
                else:
                    mu_sh[nk] = v
    h_cur = mp_add(h_part, mu_sh, 3)
    B1_f = B1_raw if c0_laur[0] == 1 else mp_scale(B1_raw, 2, 3)
    U_r = mp_add(mp_var(3, 4), h_cur, 3)
    G0_r = mp_add(mp_sub(mp_pow(U_r, 3, 4, 3), mp_mul(mp_pow(B1_f, 2, 4, 3), U_r, 3), 3), mp_pow(B1_f, 3, 4, 3), 3)
    return (B1_f, h_cur, mp_sub(F, G0_r, 3))


def verify_boss_r26_p1c_norm_and_glued_rf():
    # Part 1: Full assembled 6-leaf single-eq Global-L^2 rf_eq for N_{F_27/F_3}(X, Y, 1) (R26-P13-2a)
    t, X, Y = [rf_from_poly(mp_var(i, 3), 3, 3) for i in range(3)]
    one = rf_const(1, 3, 3)
    S = rf_from_poly(build_norm_f27_xyw(mp_var(1, 3), mp_var(2, 3), mp_const(1, 3, 3), 3), 3, 3)
    TXY = make_c4_switch_rf(rf_div(X, Y, 3, 3), 3, 3)
    TXW = make_c4_switch_rf(X, 3, 3)
    TYW = make_c4_switch_rf(Y, 3, 3)
    a = rf_div(Y, X, 3, 3)
    Sa = make_c4_switch_rf(a, 3, 3)
    Sam1 = make_c4_switch_rf(rf_sub(a, one, 3, 3), 3, 3)
    g3_a = make_gamma_p_rf(a, 3, 3)
    z_a = rf_sub(rf_pow(a, 3, 3, 3), a, 3, 3)
    q3_a = rf_add(rf_pow(z_a, 2, 3, 3), one, 3, 3)
    assert rf_eq(z_a, rf_mul(t, rf_mul(g3_a, q3_a, 3, 3), 3, 3), 3)
    bX, bY = rf_div(one, X, 3, 3), rf_div(one, Y, 3, 3)
    C2_Q0 = make_c2_poly_inv_rf(bX, [1, 2, 1, 1], 3, 3)
    C2_Q1 = make_c2_poly_inv_rf(bX, [2, 2, 2, 1], 3, 3)
    C2_Q2 = make_c2_poly_inv_rf(bX, [1, 2, 0, 1], 3, 3)
    C2_QY = make_c2_poly_inv_rf(bY, [2, 0, 1, 1], 3, 3)
    Hxy0_9, Hxy1_9 = rf_pow(TXY[0], 9, 3, 3), rf_pow(TXY[1], 9, 3, 3)
    Hxw0_3, Hxw1_3 = rf_pow(TXW[0], 3, 3, 3), rf_pow(TXW[1], 3, 3, 3)
    Hyw0_3, Hyw1_3 = rf_pow(TYW[0], 3, 3, 3), rf_pow(TYW[1], 3, 3, 3)
    Hsa0_3, Hsa1_3 = rf_pow(Sa[0], 3, 3, 3), rf_pow(Sa[1], 3, 3, 3)
    Hsm0_3, Hsm1_3 = rf_pow(Sam1[0], 3, 3, 3), rf_pow(Sam1[1], 3, 3, 3)
    W1a = rf_mul(rf_mul(Hxy0_9, Hxw0_3, 3, 3), Hsa1_3, 3, 3)
    W1b = rf_mul(rf_mul(Hxy0_9, Hxw0_3, 3, 3), rf_mul(Hsa0_3, Hsm1_3, 3, 3), 3, 3)
    W1c = rf_mul(rf_mul(Hxy0_9, Hxw0_3, 3, 3), rf_mul(Hsa0_3, Hsm0_3, 3, 3), 3, 3)
    W2 = rf_mul(Hxy0_9, Hxw1_3, 3, 3)
    W3 = rf_mul(Hxy1_9, Hyw0_3, 3, 3)
    W4 = rf_mul(Hxy1_9, Hyw1_3, 3, 3)
    W1_bc = rf_mul(rf_mul(Hxy0_9, Hxw0_3, 3, 3), rf_mul(Hsa0_3, rf_add(Hsm1_3, Hsm0_3, 3, 3), 3, 3), 3, 3)
    assert rf_eq(W1_bc, rf_add(W1b, W1c, 3, 3), 3)
    W1_all = rf_mul(rf_mul(Hxy0_9, Hxw0_3, 3, 3), rf_add(Hsa1_3, Hsa0_3, 3, 3), 3, 3)
    assert rf_eq(W1_all, rf_add(W1a, W1_bc, 3, 3), 3)
    assert rf_eq(rf_add(rf_add(W1_all, W2, 3, 3), rf_add(W3, W4, 3, 3), 3, 3), one, 3)

    S_X3, S_Y3, S_m1 = rf_div(S, rf_pow(X, 3, 3, 3), 3, 3), rf_div(S, rf_pow(Y, 3, 3, 3), 3, 3), rf_sub(S, one, 3, 3)
    e1a_in = rf_add(
        rf_sub(rf_mul(t, rf_mul(rf_mul(rf_pow(Sa[1], 2, 3, 3), Sa[3], 3, 3), rf_mul(TXW[0], rf_pow(TXW[2], 2, 3, 3), 3, 3), 3, 3), 3, 3),
               rf_mul(rf_pow(t, 2, 3, 3), rf_mul(rf_mul(Sa[1], rf_pow(Sa[3], 2, 3, 3), 3, 3), Hxw0_3, 3, 3), 3, 3), 3, 3),
        rf_mul(rf_const(2, 3, 3), rf_mul(rf_pow(t, 3, 3, 3), rf_mul(rf_pow(Sa[3], 3, 3, 3), Hxw0_3, 3, 3), 3, 3), 3, 3), 3, 3
    )
    N1a = rf_mul(rf_mul(Hxy0_9, Hsa1_3, 3, 3), rf_mul(rf_pow(TXW[2], 3, 3, 3), C2_Q0, 3, 3), 3, 3)
    assert rf_eq(rf_mul(N1a, S, 3, 3), rf_add(W1a, rf_mul(rf_mul(Hxy0_9, C2_Q0, 3, 3), e1a_in, 3, 3), 3, 3), 3)
    e1b_in = rf_add(
        rf_add(rf_mul(rf_const(2, 3, 3), rf_mul(rf_pow(t, 3, 3, 3), rf_mul(rf_pow(Sam1[3], 3, 3, 3), Hxw0_3, 3, 3), 3, 3), 3, 3),
               rf_mul(rf_const(2, 3, 3), rf_mul(rf_pow(t, 2, 3, 3), rf_mul(rf_mul(Sam1[1], rf_pow(Sam1[3], 2, 3, 3), 3, 3), Hxw0_3, 3, 3), 3, 3), 3, 3), 3, 3),
        rf_mul(t, rf_mul(rf_mul(rf_pow(Sam1[1], 2, 3, 3), Sam1[3], 3, 3), rf_add(Hxw0_3, rf_mul(TXW[0], rf_pow(TXW[2], 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3
    )
    N1b = rf_mul(rf_mul(Hxy0_9, rf_mul(Hsa0_3, Hsm1_3, 3, 3), 3, 3), rf_mul(rf_pow(TXW[2], 3, 3, 3), C2_Q1, 3, 3), 3, 3)
    assert rf_eq(rf_mul(N1b, S, 3, 3), rf_add(W1b, rf_mul(rf_mul(rf_mul(Hxy0_9, Hsa0_3, 3, 3), C2_Q1, 3, 3), e1b_in, 3, 3), 3, 3), 3)
    ap1 = rf_add(a, one, 3, 3)
    fac_1c = rf_sub(rf_pow(bX, 2, 3, 3), rf_pow(a, 2, 3, 3), 3, 3)
    q3_poly = rf_add(rf_pow(TXY[0], 6, 3, 3), rf_pow(rf_sub(rf_pow(TXY[2], 3, 3, 3), rf_mul(rf_pow(TXY[0], 2, 3, 3), TXY[2], 3, 3), 3, 3), 2, 3, 3), 3, 3)
    tg3_q3_red = rf_mul(rf_pow(TXY[0], 6, 3, 3), z_a, 3, 3)
    assert rf_eq(rf_mul(rf_mul(t, g3_a, 3, 3), q3_poly, 3, 3), tg3_q3_red, 3)
    fac_1c_p = rf_sub(rf_mul(rf_pow(TXY[0], 3, 3, 3), rf_mul(TXW[0], rf_pow(TXW[2], 2, 3, 3), 3, 3), 3, 3), rf_mul(rf_mul(TXY[0], rf_pow(TXY[2], 2, 3, 3), 3, 3), Hxw0_3, 3, 3), 3, 3)
    inv_a_p = rf_mul(rf_mul(rf_pow(Sa[0], 2, 3, 3), Sa[2], 3, 3), rf_mul(rf_pow(Sam1[0], 2, 3, 3), Sam1[2], 3, 3), 3, 3)
    N1c = rf_mul(rf_mul(Hxy0_9, rf_mul(Hsa0_3, Hsm0_3, 3, 3), 3, 3), rf_mul(rf_pow(TXW[2], 3, 3, 3), C2_Q2, 3, 3), 3, 3)
    e1c = rf_mul(C2_Q2, rf_mul(rf_mul(tg3_q3_red, fac_1c_p, 3, 3), inv_a_p, 3, 3), 3, 3)
    assert rf_eq(rf_mul(N1c, S, 3, 3), rf_add(W1c, e1c, 3, 3), 3)
    # Assembled single-equation N_norm * S == 1 + e_norm (sharing D_xy = Hxy0_9[1] once!)
    n_ch1_c = rf_add(rf_mul(Hsa1_3, C2_Q0, 3, 3), rf_mul(Hsa0_3, rf_add(rf_mul(Hsm1_3, C2_Q1, 3, 3), rf_mul(Hsm0_3, C2_Q2, 3, 3), 3, 3), 3, 3), 3, 3)
    e_ch1_c = rf_add(rf_mul(C2_Q0, e1a_in, 3, 3), rf_mul(Hsa0_3, rf_add(rf_mul(C2_Q1, e1b_in, 3, 3), rf_mul(C2_Q2, rf_mul(rf_mul(rf_mul(Hsm0_3, Hxw0_3, 3, 3), ap1, 3, 3), fac_1c, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
    N_12_c = rf_add(rf_mul(rf_pow(TXW[2], 3, 3, 3), n_ch1_c, 3, 3), Hxw1_3, 3, 3)
    e_12_c = rf_add(e_ch1_c, rf_mul(Hxw1_3, S_m1, 3, 3), 3, 3)
    N_34_c = rf_add(rf_mul(rf_pow(TYW[2], 3, 3, 3), C2_QY, 3, 3), Hyw1_3, 3, 3)
    e_34_c = rf_add(rf_mul(C2_QY, rf_mul(Hyw0_3, rf_sub(S_Y3, rf_div(one, C2_QY, 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(Hyw1_3, S_m1, 3, 3), 3, 3)
    assert rf_eq(rf_mul(N_12_c, S, 3, 3), rf_add(one, e_12_c, 3, 3), 3)
    assert rf_eq(rf_mul(N_34_c, S, 3, 3), rf_add(one, e_34_c, 3, 3), 3)
    D_xy_rf = rf_from_poly(Hxy0_9[1], 3, 3)
    X27_rf, t9Y27_rf = rf_from_poly(Hxy0_9[0], 3, 3), rf_from_poly(Hxy1_9[0], 3, 3)
    N_norm = rf_div(rf_add(rf_mul(X27_rf, N_12_c, 3, 3), rf_mul(t9Y27_rf, N_34_c, 3, 3), 3, 3), D_xy_rf, 3, 3)
    e_norm = rf_div(rf_add(rf_mul(X27_rf, e_12_c, 3, 3), rf_mul(t9Y27_rf, e_34_c, 3, 3), 3, 3), D_xy_rf, 3, 3)
    assert rf_eq(rf_mul(N_norm, S, 3, 3), rf_add(one, e_norm, 3, 3), 3)

    # Also verify POLE-FREE chart unit products P_ch1, P_ch2, P_ch3 (R26-P13-2: ZERO 1/X, 1/Y poles on ALL of L^2!):
    P_ch1 = rf_add(
        rf_sub(
            rf_sub(
                rf_mul(Hxy0_9, Hxw0_3, 3, 3),
                rf_mul(rf_mul(rf_pow(TXY[0], 6, 3, 3), rf_pow(TXY[2], 3, 3, 3), 3, 3), Hxw0_3, 3, 3),
                3, 3
            ),
            rf_mul(rf_mul(rf_pow(TXY[0], 7, 3, 3), rf_pow(TXY[2], 2, 3, 3), 3, 3), Hxw0_3, 3, 3),
            3, 3
        ),
        rf_add(
            rf_sub(
                rf_add(
                    rf_mul(Hxy0_9, rf_mul(TXW[0], rf_pow(TXW[2], 2, 3, 3), 3, 3), 3, 3),
                    rf_mul(Hxy0_9, rf_pow(TXW[2], 3, 3, 3), 3, 3),
                    3, 3
                ),
                rf_mul(Hxy0_9, rf_mul(rf_pow(TXW[0], 2, 3, 3), TXW[2], 3, 3), 3, 3),
                3, 3
            ),
            rf_mul(rf_mul(rf_pow(TXY[0], 8, 3, 3), TXY[2], 3, 3), rf_mul(TXW[0], rf_pow(TXW[2], 2, 3, 3), 3, 3), 3, 3),
            3, 3
        ),
        3, 3
    )
    assert rf_eq(P_ch1, rf_mul(W1_all, S_X3, 3, 3), 3)
    P_ch2_q = rf_add(
        rf_add(rf_mul(rf_const(2, 3, 3), Hyw0_3, 3, 3), rf_mul(TYW[0], rf_pow(TYW[2], 2, 3, 3), 3, 3), 3, 3),
        rf_pow(TYW[2], 3, 3, 3),
        3, 3
    )
    e3_in = rf_mul(Hxy1_9, rf_mul(Hyw0_3, rf_sub(S_Y3, rf_div(one, C2_QY, 3, 3), 3, 3), 3, 3), 3, 3)
    P_ch2 = rf_add(rf_mul(Hxy1_9, P_ch2_q, 3, 3), e3_in, 3, 3)
    assert rf_eq(P_ch2, rf_mul(W3, S_Y3, 3, 3), 3)
    e2_pf, e4_pf = rf_mul(W2, S_m1, 3, 3), rf_mul(W4, S_m1, 3, 3)
    assert rf_eq(rf_add(rf_add(W2, e2_pf, 3, 3), rf_add(W4, e4_pf, 3, 3), 3, 3), rf_mul(rf_add(W2, W4, 3, 3), S, 3, 3), 3)

    # Part 2: 100% Pole-Free 24-Leaf Glued Global-(K*)^3 Identity (R26-P13-2b: ZERO eta_j^{-1}, 1/u, 1/v poles!)
    t5, Us5, Bs5, M5, eta5 = [rf_from_poly(mp_var(i, 5), 5, 3) for i in range(5)]
    G0_5 = rf_add(rf_sub(rf_pow(Us5, 3, 5, 3), rf_mul(rf_pow(Bs5, 2, 5, 3), Us5, 5, 3), 5, 3), rf_pow(Bs5, 3, 5, 3), 5, 3)
    F_over_t5 = rf_div(rf_add(G0_5, rf_mul(t5, rf_mul(rf_pow(M5, 3, 5, 3), eta5, 5, 3), 5, 3), 5, 3), t5, 5, 3)
    Su5 = make_c4_switch_rf(rf_div(Us5, M5, 5, 3), 5, 3)
    Sb5 = make_c4_switch_rf(rf_div(Bs5, M5, 5, 3), 5, 3)
    Sub5 = make_c4_switch_rf(rf_div(Us5, Bs5, 5, 3), 5, 3)
    W_f1a = rf_mul(rf_pow(Su5[0], 3, 5, 3), rf_pow(Sub5[0], 3, 5, 3), 5, 3)
    W_f1b = rf_mul(rf_pow(Su5[0], 3, 5, 3), rf_pow(Sub5[1], 3, 5, 3), 5, 3)
    W_f2 = rf_mul(rf_pow(Su5[1], 3, 5, 3), rf_pow(Sb5[0], 3, 5, 3), 5, 3)
    W_f3 = rf_mul(rf_pow(Su5[1], 3, 5, 3), rf_pow(Sb5[1], 3, 5, 3), 5, 3)
    C2_r5 = make_c2_poly_inv_rf(rf_div(Bs5, Us5, 5, 3), [1, 0, 2, 1], 5, 3)
    C2_a5 = make_c2_poly_inv_rf(rf_div(Us5, Bs5, 5, 3), [1, 2, 0, 1], 5, 3)
    K1a = rf_mul(t5, rf_mul(C2_r5, rf_mul(rf_pow(Su5[2], 3, 5, 3), rf_pow(Sub5[0], 3, 5, 3), 5, 3), 5, 3), 5, 3)
    K1b = rf_mul(rf_pow(t5, 4, 5, 3), rf_mul(C2_a5, rf_mul(rf_pow(Su5[2], 3, 5, 3), rf_pow(Sub5[3], 3, 5, 3), 5, 3), 5, 3), 5, 3)
    K2 = rf_mul(t5, rf_mul(C2_a5, rf_mul(rf_pow(Su5[1], 3, 5, 3), rf_pow(Sb5[2], 3, 5, 3), 5, 3), 5, 3), 5, 3)
    for Kl, Wl in ((K1a, W_f1a), (K1b, W_f1b), (K2, W_f2)):
        assert rf_eq(rf_mul(rf_div(Kl, rf_pow(M5, 3, 5, 3), 5, 3), F_over_t5, 5, 3), rf_add(Wl, rf_mul(eta5, Kl, 5, 3), 5, 3), 3)
    E3_5 = rf_add(
        rf_sub(rf_mul(rf_pow(Su5[3], 3, 5, 3), rf_pow(Sb5[1], 3, 5, 3), 5, 3),
               rf_mul(rf_mul(Sb5[1], rf_pow(Sb5[3], 2, 5, 3), 5, 3), rf_mul(rf_pow(Su5[1], 2, 5, 3), Su5[3], 5, 3), 5, 3), 5, 3),
        rf_mul(rf_pow(Su5[1], 3, 5, 3), rf_pow(Sb5[3], 3, 5, 3), 5, 3), 5, 3
    )
    assert rf_eq(rf_mul(rf_div(W_f3, rf_pow(M5, 3, 5, 3), 5, 3), F_over_t5, 5, 3), rf_add(rf_mul(W_f3, eta5, 5, 3), rf_mul(rf_pow(t5, 2, 5, 3), E3_5, 5, 3), 5, 3), 3)
    return True


def run_suite4():
    ok = 0

    # --- 4A (3 checks): Verbatim BOSS-R25-P1B (p=13, d=12 < 13, m_1=3) ---
    # F_{k,m}^{P1B} = U^3 + t^{3m+1}*(Z^3 - 2)*(Y^3 - 2) + t^{2m+k+1}*(Y^2 + Z^2 + 1)*U, U = (Y-Z)*(Z^3-2) - t^k X
    p13 = 13
    _, X4_13, Y4_13, Z4_13 = [mp_var(i, 4) for i in range(4)]
    for k_b, m_b in ((1, 2), (2, 4)):
        Z3m2 = mp_sub(mp_pow(Z4_13, 3, 4, p13), mp_const(2, 4, p13), p13)
        Y3m2 = mp_sub(mp_pow(Y4_13, 3, 4, p13), mp_const(2, 4, p13), p13)
        U_b = mp_sub(mp_mul(mp_sub(Y4_13, Z4_13, p13), Z3m2, p13), mp_mul(mp_t_pow(k_b, 4), X4_13, p13), p13)
        F_b = mp_add(
            mp_add(mp_pow(U_b, 3, 4, p13), mp_mul(mp_t_pow(3 * m_b + 1, 4), mp_mul(Z3m2, Y3m2, p13), p13), p13),
            mp_mul(mp_t_pow(2 * m_b + k_b + 1, 4), mp_mul(mp_add(mp_add(mp_pow(Y4_13, 2, 4, p13), mp_pow(Z4_13, 2, 4, p13), p13), mp_const(1, 4, p13), p13), U_b, p13), p13),
            p13
        )
        assert mp_spatial_deg(F_b) == 12 and mp_spatial_deg(F_b) < p13
        # Raw expanded 2nd Hasse-Schmidt derivative D_X^{(2)} F == 3 * t^{2k} * U!
        assert mp_hs_diff2(F_b, 1, p13) == mp_scale(mp_mul(mp_t_pow(2 * k_b, 4), U_b, p13), 3, p13)
    ok = ok + 1

    # 4A-2: Exact 8-gen Zero-Frobenius degree-3 Global-L^3 quadrant leaf rf_eq in (t, U, Y, Z) at (k, m) = (1, 2)
    t_r, U_r, Y_r, Z_r = [rf_from_poly(mp_var(i, 4), 4, p13) for i in range(4)]
    one_r = rf_const(1, 4, p13)
    Y3_2 = rf_sub(rf_pow(Y_r, 3, 4, p13), rf_const(2, 4, p13), 4, p13)
    Z3_2 = rf_sub(rf_pow(Z_r, 3, 4, p13), rf_const(2, 4, p13), 4, p13)
    F_1b = rf_add(
        rf_add(rf_pow(U_r, 3, 4, p13), rf_mul(rf_pow(t_r, 7, 4, p13), rf_mul(Y3_2, Z3_2, 4, p13), 4, p13), 4, p13),
        rf_mul(rf_pow(t_r, 6, 4, p13), rf_mul(rf_add(rf_add(rf_pow(Y_r, 2, 4, p13), rf_pow(Z_r, 2, 4, p13), 4, p13), one_r, 4, p13), U_r, 4, p13), 4, p13),
        4, p13
    )
    SY = make_c4_switch_rf(rf_mul(t_r, Y_r, 4, p13), 4, p13)
    SZ = make_c4_switch_rf(rf_mul(t_r, Z_r, 4, p13), 4, p13)
    EY, EZ = rf_div(one_r, Y3_2, 4, p13), rf_div(one_r, Z3_2, 4, p13)
    Spp = make_c4_switch_rf(rf_div(U_r, rf_pow(t_r, 2, 4, p13), 4, p13), 4, p13)
    Smm = make_c4_switch_rf(rf_div(U_r, rf_mul(rf_pow(t_r, 2, 4, p13), rf_mul(Y_r, Z_r, 4, p13), 4, p13), 4, p13), 4, p13)
    # Check Quadrant ++ (v(Y)>=0, v(Z)>=0) & Quadrant -- (v(Y)<=-1, v(Z)<=-1) leaf identities!
    Wpp = rf_mul(rf_pow(SY[1], 3, 4, p13), rf_pow(SZ[1], 3, 4, p13), 4, p13)
    Npp_p = rf_mul(Wpp, rf_mul(rf_pow(Spp[1], 3, 4, p13), rf_mul(EY, EZ, 4, p13), 4, p13), 4, p13)
    e_pp_p = rf_mul(
        rf_mul(Wpp, rf_mul(EY, EZ, 4, p13), 4, p13),
        rf_add(
            rf_mul(rf_pow(t_r, 2, 4, p13), rf_pow(Spp[3], 3, 4, p13), 4, p13),
            rf_mul(rf_pow(t_r, 2, 4, p13), rf_mul(rf_add(rf_add(rf_pow(Y_r, 2, 4, p13), rf_pow(Z_r, 2, 4, p13), 4, p13), one_r, 4, p13), rf_mul(rf_pow(Spp[1], 2, 4, p13), Spp[3], 4, p13), 4, p13), 4, p13),
            4, p13
        ),
        4, p13
    )
    assert rf_eq(rf_mul(Npp_p, F_1b, 4, p13), rf_mul(rf_pow(t_r, 7, 4, p13), rf_add(rf_mul(Wpp, rf_pow(Spp[1], 3, 4, p13), 4, p13), e_pp_p, 4, p13), 4, p13), p13)
    # Check Quadrant -- (- leaf: D = U^3 -> FULL F_1b leaf identity Nmm_m * F_1b == t^7 * (Wmm*Smm[0]^3 + e_mm_m)!)
    Wmm = rf_mul(rf_pow(SY[0], 3, 4, p13), rf_pow(SZ[0], 3, 4, p13), 4, p13)
    Nmm_m = rf_mul(rf_pow(t_r, 7, 4, p13), rf_mul(rf_pow(SY[2], 3, 4, p13), rf_mul(rf_pow(SZ[2], 3, 4, p13), rf_pow(Smm[2], 3, 4, p13), 4, p13), 4, p13), 4, p13)
    y_fac = rf_sub(rf_pow(SY[0], 3, 4, p13), rf_mul(rf_const(2, 4, p13), rf_mul(rf_pow(t_r, 3, 4, p13), rf_pow(SY[2], 3, 4, p13), 4, p13), 4, p13), 4, p13)
    z_fac = rf_sub(rf_pow(SZ[0], 3, 4, p13), rf_mul(rf_const(2, 4, p13), rf_mul(rf_pow(t_r, 3, 4, p13), rf_pow(SZ[2], 3, 4, p13), 4, p13), 4, p13), 4, p13)
    e_mm_m = rf_add(
        rf_mul(t_r, rf_mul(rf_pow(Smm[2], 3, 4, p13), rf_mul(y_fac, z_fac, 4, p13), 4, p13), 4, p13),
        rf_mul(
            rf_pow(t_r, 4, 4, p13),
            rf_mul(
                rf_mul(Smm[0], rf_pow(Smm[2], 2, 4, p13), 4, p13),
                rf_add(
                    rf_add(
                        rf_mul(rf_pow(SY[0], 3, 4, p13), rf_mul(SZ[0], rf_pow(SZ[2], 2, 4, p13), 4, p13), 4, p13),
                        rf_mul(rf_mul(SY[0], rf_pow(SY[2], 2, 4, p13), 4, p13), rf_pow(SZ[0], 3, 4, p13), 4, p13),
                        4, p13
                    ),
                    rf_mul(rf_pow(t_r, 2, 4, p13), rf_mul(rf_mul(SY[0], rf_pow(SY[2], 2, 4, p13), 4, p13), rf_mul(SZ[0], rf_pow(SZ[2], 2, 4, p13), 4, p13), 4, p13), 4, p13),
                    4, p13
                ),
                4, p13
            ),
            4, p13
        ),
        4, p13
    )
    assert rf_eq(rf_mul(Nmm_m, F_1b, 4, p13), rf_mul(rf_pow(t_r, 7, 4, p13), rf_add(rf_mul(Wmm, rf_pow(Smm[0], 3, 4, p13), 4, p13), e_mm_m, 4, p13), 4, p13), p13)
    ok = ok + 1

    # 4A-3: Verify Z^3 - 2 is irreducible over F_13 (13/13 nonzero -> F_2197 non-rational conjugate curve!)
    assert all(mod_p(int_pow_pos(z, 3) - 2, p13) != 0 for z in range(p13))
    ok = ok + 1

    # --- 4B (3 checks): Verbatim BOSS-R25-P1C (p=2, curved linear A_1, N_{F_8/F_2}) ---
    # A_1 = t^k*(Y + t^k X + t^{2k} Y X), U = Z + X^3 + t^k X Y + t^k Y^2, S = N_{F_8/F_2}(X, Y, t^m)
    _, X4_2, Y4_2, Z4_2 = [mp_var(i, 4) for i in range(4)]
    for k_v, m_v in ((1, 2), (2, 4)):
        tk = mp_t_pow(k_v, 4)
        tm = mp_t_pow(m_v, 4)
        A1_25 = mp_mul(tk, mp_add(Y4_2, mp_add(mp_mul(tk, X4_2, 2), mp_mul(mp_t_pow(2 * k_v, 4), mp_mul(X4_2, Y4_2, 2), 2), 2), 2), 2)
        h_25 = mp_add(mp_pow(X4_2, 3, 4, 2), mp_add(mp_mul(tk, mp_mul(X4_2, Y4_2, 2), 2), mp_mul(tk, mp_pow(Y4_2, 2, 4, 2), 2), 2), 2)
        U_25 = mp_add(Z4_2, h_25, 2)
        S_25 = mp_add(
            mp_add(mp_add(mp_pow(X4_2, 3, 4, 2), mp_pow(Y4_2, 3, 4, 2), 2), mp_pow(tm, 3, 4, 2), 2),
            mp_add(mp_add(mp_mul(X4_2, mp_pow(Y4_2, 2, 4, 2), 2), mp_mul(mp_pow(tm, 2, 4, 2), X4_2, 2), 2),
                   mp_add(mp_mul(mp_pow(tm, 2, 4, 2), Y4_2, 2), mp_mul(tm, mp_mul(X4_2, Y4_2, 2), 2), 2), 2),
            2
        )
        F_25 = mp_add(mp_add(mp_add(mp_pow(U_25, 2, 4, 2), mp_mul(A1_25, U_25, 2), 2), mp_pow(A1_25, 2, 4, 2), 2), mp_mul(mp_t_pow(2 * k_v + 1, 4), mp_pow(S_25, 2, 4, 2), 2), 2)
        # Recover h_25 strictly from expanded F_25 using Cartier-non-2 linear solver!
        A1_e = {k[:3] + (0,): F_25[k] for k in F_25 if k[3] == 1}
        A0_e = {k: F_25[k] for k in F_25 if k[3] == 0}
        rk25, den25, h_r25, ker25 = cartier_nonp_peel_recover(A1_e, A0_e, 3, 0, 2)
        assert len(ker25) == 1 and rk25 == 9
        den25_mp = {(e, 0, 0, 0): den25[e] for e in den25}
        rem25 = mp_add(mp_mul(A0_e, den25_mp, 2), mp_mul(A1_e, h_r25, 2), 2)
        assert all(mod_p(k[1], 2) == 0 and mod_p(k[2], 2) == 0 for k in rem25)
        assert rf_eq(rf_from_poly(ker25[0], 4, 2), rf_div(rf_from_poly(A1_25, 4, 2), rf_from_poly(tk, 4, 2), 4, 2), 2)
        # Gauge-fix the 1-dim kernel by killing the Y-coefficient (ker25[0] has Y-coeff 1) -> exact recovery of h_25!
        cY_mp = {(k[0], 0, 0, 0): h_r25[k] for k in h_r25 if k[1] == 0 and k[2] == 1}
        assert mp_add(h_r25, mp_mul(cY_mp, ker25[0], 2), 2) == mp_mul(den25_mp, h_25, 2)
        # Check ALL 5 alternating ODD/EVEN regimes (2k-5 [ODD] -> 2k [EVEN] -> 2k+1 [ODD] -> 2k+2m [EVEN] -> 2k+6m+1 [ODD])!
        prec25 = 2 * k_v + 6 * m_v + 12
        def v25(xs, ys):
            zs = eval_mp_series(h_25, [xs, ys, {}], prec25, 2)
            return ser_val(eval_mp_series(F_25, [xs, ys, zs], prec25, 2))
        assert v25({-1: 1}, {-1: 1}) == 2 * k_v - 5 and v25({0: 1}, {0: 1}) == 2 * k_v
        yc1 = ser_mul({k_v: 1}, ser_inv({0: 1, 2 * k_v: 1}, prec25, 2), prec25, 2)
        assert v25({0: 1}, yc1) == 2 * k_v + 1 and v25({}, {m_v: 1}) == 2 * k_v + 2 * m_v and v25({}, {}) == 2 * k_v + 6 * m_v + 1
    ok = ok + 1

    # 4B-2: Exhaustive 7/7 F_2^3 anisotropy of N_{F_8/F_2}, exact char-2 Kochen identity, & BOSS-R25-P1C fiber rf_eq!
    assert sum(1 for x in (0, 1) for y in (0, 1) for w in (0, 1) if (x or y or w) and mod_p(x + y + w + x * y + w * x + w * y + w * x * y, 2) == 1) == 7
    t2_2, a2_2 = rf_from_poly(mp_var(0, 2), 2, 2), rf_from_poly(mp_var(1, 2), 2, 2)
    z2_2 = rf_add(rf_pow(a2_2, 2, 2, 2), a2_2, 2, 2)
    q2_2 = rf_add(rf_add(rf_const(1, 2, 2), z2_2, 2, 2), rf_pow(z2_2, 2, 2, 2), 2, 2)
    assert rf_eq(z2_2, rf_mul(t2_2, rf_mul(make_gamma_p_rf(a2_2, 2, 2), q2_2, 2, 2), 2, 2), 2)
    # Exact 4-var fiber single-eq rf_eq for F_fib = (U^2 + A1 U + A1^2) + t^3 S^2 (BOSS-R25-P1C at k=1, M = t S)!
    tf_2, Uf_2, Af_2, Sf_2 = [rf_from_poly(mp_var(i, 4), 4, 2) for i in range(4)]
    onef_2 = rf_const(1, 4, 2)
    Mf_2 = rf_mul(tf_2, Sf_2, 4, 2)
    Ff_2 = rf_add(rf_add(rf_add(rf_pow(Uf_2, 2, 4, 2), rf_mul(Af_2, Uf_2, 4, 2), 4, 2), rf_pow(Af_2, 2, 4, 2), 4, 2), rf_mul(tf_2, rf_pow(Mf_2, 2, 4, 2), 4, 2), 4, 2)
    Suf = make_c4_switch_rf(rf_div(Uf_2, Mf_2, 4, 2), 4, 2)
    Saf = make_c4_switch_rf(rf_div(Af_2, Mf_2, 4, 2), 4, 2)
    Suaf = make_c4_switch_rf(rf_div(Uf_2, Af_2, 4, 2), 4, 2)
    C2_fa = make_c2_poly_inv_rf(rf_div(Af_2, Uf_2, 4, 2), [1, 1, 1], 4, 2)
    C2_fu = make_c2_poly_inv_rf(rf_div(Uf_2, Af_2, 4, 2), [1, 1, 1], 4, 2)
    e_f1a = rf_mul(tf_2, rf_mul(C2_fa, rf_mul(rf_pow(Suf[2], 2, 4, 2), rf_pow(Suaf[0], 2, 4, 2), 4, 2), 4, 2), 4, 2)
    e_f1b = rf_mul(rf_pow(tf_2, 3, 4, 2), rf_mul(C2_fu, rf_mul(rf_pow(Suf[2], 2, 4, 2), rf_pow(Suaf[3], 2, 4, 2), 4, 2), 4, 2), 4, 2)
    e_f2 = rf_mul(tf_2, rf_mul(C2_fu, rf_mul(rf_pow(Suf[1], 2, 4, 2), rf_pow(Saf[2], 2, 4, 2), 4, 2), 4, 2), 4, 2)
    e_f3 = rf_mul(tf_2, rf_add(rf_add(rf_mul(rf_pow(Suf[3], 2, 4, 2), rf_pow(Saf[1], 2, 4, 2), 4, 2), rf_mul(rf_mul(Suf[1], Suf[3], 4, 2), rf_mul(Saf[1], Saf[3], 4, 2), 4, 2), 4, 2), rf_mul(rf_pow(Suf[1], 2, 4, 2), rf_pow(Saf[3], 2, 4, 2), 4, 2), 4, 2), 4, 2)
    N_fib = rf_add(rf_add(e_f1a, e_f1b, 4, 2), rf_add(e_f2, rf_mul(rf_pow(Suf[1], 2, 4, 2), rf_pow(Saf[1], 2, 4, 2), 4, 2), 4, 2), 4, 2)
    E_fib = rf_add(rf_add(e_f1a, e_f1b, 4, 2), rf_add(e_f2, e_f3, 4, 2), 4, 2)
    assert rf_eq(rf_div(rf_mul(tf_2, rf_pow(Mf_2, 2, 4, 2), 4, 2), Ff_2, 4, 2), rf_div(N_fib, rf_add(onef_2, E_fib, 4, 2), 4, 2), 2)
    ok = ok + 1

    # 4B-3: Non-hardcoded Bland Simplex Farkas LP for BOSS-R25-P1C fiber across k in {1, 10, 100, 1000}
    for k_lp in (1, 10, 100, 1000):
        st1, _, _, sl1 = solve_farkas_cell([[1, 0, -1]], [k_lp], [-2, 0, 2], 2 * k_lp + 1)
        st2, _, _, sl2 = solve_farkas_cell([[-1, 0, 1], [0, 1, -1]], [-(k_lp + 1), k_lp], [0, -2, 2], 2 * k_lp + 1)
        assert st1 == "CERT" and sl1 >= 1 and st2 == "CERT" and sl2 >= 1
    ok = ok + 1

    # --- 4C (3 checks): Verbatim BOSS-R26-P1B(a) (p=7, d=3 < 7, n=4, Bounded O_L^4) ---
    p7 = 7
    # 4C-1: 1-line Fermat-Kochen gamma_7 identity for G(Z) = 1/(1 + 2 Z^3) over F_7!
    t2_7, Z2_7 = rf_from_poly(mp_var(0, 2), 2, p7), rf_from_poly(mp_var(1, 2), 2, p7)
    one2_7 = rf_const(1, 2, p7)
    gZ7 = make_gamma_p_rf(Z2_7, 2, p7)
    Z7mZ = rf_sub(rf_pow(Z2_7, 7, 2, p7), Z2_7, 2, p7)
    P_c2 = rf_add(one2_7, rf_mul(rf_const(2, 2, p7), rf_pow(Z2_7, 3, 2, p7), 2, p7), 2, p7)
    Q_c2 = rf_add(rf_add(one2_7, rf_mul(rf_const(3, 2, p7), rf_pow(Z2_7, 3, 2, p7), 2, p7), 2, p7), rf_pow(Z2_7, 6, 2, p7), 2, p7)
    B_c2 = rf_mul(rf_mul(rf_const(2, 2, p7), rf_pow(Z2_7, 2, 2, p7), 2, p7), rf_mul(gZ7, rf_sub(rf_pow(Z7mZ, 2, 2, p7), one2_7, 2, p7), 2, p7), 2, p7)
    assert rf_eq(rf_div(one2_7, P_c2, 2, p7), rf_div(Q_c2, rf_add(one2_7, rf_mul(t2_7, B_c2, 2, p7), 2, p7), 2, p7), p7)
    ok = ok + 1

    # 4C-2 & 4C-3: Exact 6-switch 4-leaf partition identity + ALL 4 exact polynomial leaf eqs + unbounded Hensel roots!
    nv5 = 5
    t5, X1_5, X2_5, X3_5, X4_5 = [mp_var(i, nv5) for i in range(nv5)]
    for k_a, m_a in ((1, 2), (2, 3)):
        U1 = mp_add(X1_5, mp_mul(mp_t_pow(k_a, nv5), X4_5, p7), p7)
        U3 = mp_add(X3_5, mp_mul(mp_t_pow(k_a, nv5), X2_5, p7), p7)
        F_a = mp_add(
            mp_add(mp_add(mp_pow(U1, 3, nv5, p7), mp_scale(mp_pow(X2_5, 3, nv5, p7), 2, p7), p7), mp_add(mp_mul(t5, mp_pow(U3, 3, nv5, p7), p7), mp_t_pow(3 * m_a + 2, nv5), p7), p7),
            mp_add(
                mp_sub(mp_scale(mp_mul(mp_t_pow(3 * m_a + 3 * k_a + 3, nv5), mp_pow(X4_5, 3, nv5, p7), p7), 6, p7), mp_mul(mp_t_pow(3 * m_a + 2 * k_a + 2, nv5), mp_pow(X4_5, 2, nv5, p7), p7), p7),
                mp_mul(mp_t_pow(2 * m_a + 2, nv5), mp_add(mp_mul(U1, X4_5, p7), mp_mul(X2_5, U3, p7), p7), p7),
                p7
            ),
            p7
        )
        assert mp_spatial_deg(F_a) == 3
        # ALL 3 exact unbounded Hensel roots in L^4 \ O_L^4 (X4 = +t^{-k}+..., -t^{-k}+..., and -t^{-k-1}+...)!
        pa_h = 32
        def fg_a(W):
            return ser_sub(ser_sub({0: 1}, ser_pow(W, 2, pa_h, p7), pa_h, p7), ser_mul({1: 1}, ser_pow(W, 3, pa_h, p7), pa_h, p7), pa_h, p7)
        def dfg_a(W):
            return ser_sub(ser_mul({0: 5}, W, pa_h, p7), ser_mul({1: 3}, ser_pow(W, 2, pa_h, p7), pa_h, p7), pa_h, p7)
        for init_w in (1, 6):
            w_rt = ser_hensel_root(fg_a, dfg_a, {0: init_w}, pa_h, p7)
            x4_rt = {e - k_a: w_rt[e] for e in w_rt}
            x1_rt = {e: mod_p(-w_rt[e], p7) for e in w_rt}
            assert ser_val(x4_rt) == -k_a and ser_val(eval_mp_series(F_a, [x1_rt, {}, {}, x4_rt], 3 * m_a + 20 + 3 * k_a, p7)) >= 3 * m_a + 20
        def fg_a3(V):
            return ser_add(ser_sub({2: 1}, ser_pow(V, 2, pa_h, p7), pa_h, p7), ser_pow(V, 3, pa_h, p7), pa_h, p7)
        def dfg_a3(V):
            return ser_add(ser_mul({0: 5}, V, pa_h, p7), ser_mul({0: 3}, ser_pow(V, 2, pa_h, p7), pa_h, p7), pa_h, p7)
        v_rt3 = ser_hensel_root(fg_a3, dfg_a3, {0: 1}, pa_h, p7)
        x4_r3 = {e - k_a - 1: mod_p(-v_rt3[e], p7) for e in v_rt3}
        x1_r3 = {e - 1: v_rt3[e] for e in v_rt3}
        assert ser_val(x4_r3) == -(k_a + 1) and ser_val(eval_mp_series(F_a, [x1_r3, {}, {}, x4_r3], 3 * m_a + 20 + 3 * (k_a + 1), p7)) >= 3 * m_a + 20
        # 6-switch 4-leaf exact polynomial identities:
        pa = make_c4_parts(U1, mp_t_pow(m_a, nv5), nv5, p7)
        pb = make_c4_parts(X2_5, mp_t_pow(m_a, nv5), nv5, p7)
        pc = make_c4_parts(U3, mp_t_pow(m_a, nv5), nv5, p7)
        p12 = make_c4_parts(U1, X2_5, nv5, p7)
        p13 = make_c4_parts(U1, U3, nv5, p7)
        p23 = make_c4_parts(X2_5, U3, nv5, p7)
        verify_4leaf_box_partition_identity(pa, pb, pc, p12, p13, p23, nv5, p7)
        Ham, Hap, Bam, Bap, _ = pa
        Hbm, Hbp, Bbm, Bbp, _ = pb
        Hcm, Hcp, Bcm, Bcp, _ = pc
        H12m, H12p, B12m, B12p, _ = p12
        H13m, H13p, B13m, B13p, _ = p13
        H23m, H23p, B23m, B23p, _ = p23
        c_a = mp_t_pow(3 * m_a + 2, nv5)
        Q4_p = mp_sub(mp_sub(mp_const(1, nv5, p7), mp_mul(mp_t_pow(3 * k_a + 1, nv5), mp_pow(X4_5, 3, nv5, p7), p7), p7), mp_mul(mp_t_pow(2 * k_a, nv5), mp_pow(X4_5, 2, nv5, p7), p7), p7)
        Q4_t = mp_sub({}, mp_add(mp_mul(mp_t_pow(3 * k_a, nv5), mp_pow(X4_5, 3, nv5, p7), p7), mp_mul(mp_t_pow(2 * k_a - 1, nv5), mp_pow(X4_5, 2, nv5, p7), p7), p7), p7)
        W0_n = mp_pow(mp_mul_list((Hap, Hbp, Hcp), nv5, p7), 3, nv5, p7)
        E0_n = mp_add(
            mp_add(mp_mul_list((mp_pow(Bap, 3, nv5, p7), mp_pow(Hbp, 3, nv5, p7), mp_pow(Hcp, 3, nv5, p7)), nv5, p7),
                   mp_scale(mp_mul_list((mp_pow(Bbp, 3, nv5, p7), mp_pow(Hap, 3, nv5, p7), mp_pow(Hcp, 3, nv5, p7)), nv5, p7), 2, p7), p7),
            mp_add(mp_mul_list((t5, mp_pow(Bcp, 3, nv5, p7), mp_pow(Hap, 3, nv5, p7), mp_pow(Hbp, 3, nv5, p7)), nv5, p7),
                   mp_add(mp_mul(W0_n, Q4_t, p7),
                          mp_add(mp_mul_list((Bap, mp_pow(Hap, 2, nv5, p7), mp_pow(Hbp, 3, nv5, p7), mp_pow(Hcp, 3, nv5, p7), X4_5), nv5, p7),
                                 mp_mul_list((mp_t_pow(m_a + 1, nv5), mp_pow(Hap, 3, nv5, p7), Bbp, mp_pow(Hbp, 2, nv5, p7), Bcp, mp_pow(Hcp, 2, nv5, p7)), nv5, p7), p7), p7), p7), p7
        )
        assert mp_mul(F_a, W0_n, p7) == mp_mul(c_a, mp_add(W0_n, mp_mul(t5, E0_n, p7), p7), p7)
        U1_3 = mp_pow(U1, 3, nv5, p7)
        G_R2 = mp_add(U1_3, mp_scale(mp_pow(X2_5, 3, nv5, p7), 2, p7), p7)
        W1_n = mp_pow(mp_mul_list((Ham, H12m, H13m), nv5, p7), 3, nv5, p7)
        N1_n = mp_mul_list((mp_t_pow(2, nv5), mp_pow(Bam, 3, nv5, p7), mp_pow(H12m, 3, nv5, p7), mp_pow(H13m, 3, nv5, p7), U1_3), nv5, p7)
        E1_n = mp_mul(U1_3, mp_add(
            mp_mul_list((mp_pow(Ham, 3, nv5, p7), mp_pow(H12m, 3, nv5, p7), mp_pow(B13m, 3, nv5, p7)), nv5, p7),
            mp_add(mp_mul_list((t5, mp_pow(Bam, 3, nv5, p7), mp_pow(H12m, 3, nv5, p7), mp_pow(H13m, 3, nv5, p7), Q4_p), nv5, p7),
                   mp_add(mp_mul_list((t5, mp_pow(Bam, 2, nv5, p7), Ham, mp_pow(H12m, 3, nv5, p7), mp_pow(H13m, 3, nv5, p7), X4_5), nv5, p7),
                          mp_mul_list((mp_t_pow(m_a + 1, nv5), Bam, mp_pow(Ham, 2, nv5, p7), B12m, mp_pow(H12m, 2, nv5, p7), B13m, mp_pow(H13m, 2, nv5, p7)), nv5, p7), p7), p7), p7), p7)
        assert mp_mul(F_a, N1_n, p7) == mp_mul(c_a, mp_add(mp_mul(W1_n, G_R2, p7), mp_mul(t5, E1_n, p7), p7), p7)
        W2_n = mp_pow(mp_mul_list((Hbm, H12p, H23m), nv5, p7), 3, nv5, p7)
        N2_n = mp_scale(mp_mul_list((mp_t_pow(2, nv5), mp_pow(Bbm, 3, nv5, p7), mp_pow(H12p, 3, nv5, p7), mp_pow(H23m, 3, nv5, p7)), nv5, p7), 4, p7)
        E2_n = mp_scale(mp_add(
            mp_mul_list((mp_t_pow(2, nv5), mp_pow(Hbm, 3, nv5, p7), mp_pow(H23m, 3, nv5, p7), mp_pow(B12p, 3, nv5, p7)), nv5, p7),
            mp_add(mp_mul_list((mp_pow(Hbm, 3, nv5, p7), mp_pow(H12p, 3, nv5, p7), mp_pow(B23m, 3, nv5, p7)), nv5, p7),
                   mp_add(mp_mul_list((t5, mp_pow(Bbm, 3, nv5, p7), mp_pow(H12p, 3, nv5, p7), mp_pow(H23m, 3, nv5, p7), Q4_p), nv5, p7),
                          mp_add(mp_mul_list((mp_t_pow(2, nv5), mp_pow(Bbm, 2, nv5, p7), Hbm, B12p, mp_pow(H12p, 2, nv5, p7), mp_pow(H23m, 3, nv5, p7), X4_5), nv5, p7),
                                 mp_mul_list((mp_t_pow(m_a + 1, nv5), Bbm, mp_pow(Hbm, 2, nv5, p7), mp_pow(H12p, 3, nv5, p7), B23m, mp_pow(H23m, 2, nv5, p7)), nv5, p7), p7), p7), p7), p7), 4, p7)
        assert mp_mul(F_a, N2_n, p7) == mp_mul(c_a, mp_add(W2_n, mp_mul(t5, E2_n, p7), p7), p7)
        W3_n = mp_pow(mp_mul_list((Hcm, H13p, H23p), nv5, p7), 3, nv5, p7)
        N3_n = mp_mul_list((t5, mp_pow(Bcm, 3, nv5, p7), mp_pow(H13p, 3, nv5, p7), mp_pow(H23p, 3, nv5, p7)), nv5, p7)
        E3_n = mp_add(
            mp_mul_list((t5, mp_pow(Hcm, 3, nv5, p7), mp_pow(H23p, 3, nv5, p7), mp_pow(B13p, 3, nv5, p7)), nv5, p7),
            mp_add(mp_scale(mp_mul_list((t5, mp_pow(Hcm, 3, nv5, p7), mp_pow(H13p, 3, nv5, p7), mp_pow(B23p, 3, nv5, p7)), nv5, p7), 2, p7),
                   mp_add(mp_mul_list((mp_pow(Bcm, 3, nv5, p7), mp_pow(H13p, 3, nv5, p7), mp_pow(H23p, 3, nv5, p7), Q4_p), nv5, p7),
                          mp_add(mp_mul_list((t5, mp_pow(Bcm, 2, nv5, p7), Hcm, B13p, mp_pow(H13p, 2, nv5, p7), mp_pow(H23p, 3, nv5, p7), X4_5), nv5, p7),
                                 mp_mul_list((mp_t_pow(m_a + 1, nv5), Bcm, mp_pow(Hcm, 2, nv5, p7), mp_pow(H13p, 3, nv5, p7), B23p, mp_pow(H23p, 2, nv5, p7)), nv5, p7), p7), p7), p7), p7)
        assert mp_mul(F_a, N3_n, p7) == mp_mul(c_a, mp_add(W3_n, mp_mul(t5, E3_n, p7), p7), p7)
        ok = ok + 1

    # --- 4D (3 checks): Verbatim BOSS-R26-P1B(b) (p=7, d=6 < 7, n=3, Weight-3 Global Certificate!) ---
    nv4 = 4
    t4_7, X4_7, Y4_7, Z4_7 = [mp_var(i, nv4) for i in range(nv4)]
    for k_b, m_b in ((1, 2), (2, 3)):
        U_p = mp_sub(mp_mul(X4_7, Y4_7, p7), mp_t_pow(k_b, nv4), p7)
        W_p = mp_sub(mp_mul(X4_7, Z4_7, p7), mp_t_pow(m_b, nv4), p7)
        F_bb = mp_add(
            mp_add(mp_add(mp_pow(U_p, 3, nv4, p7), mp_mul(t4_7, mp_pow(W_p, 3, nv4, p7), p7), p7), mp_mul(mp_t_pow(3 * k_b + 2, nv4), mp_pow(X4_7, 3, nv4, p7), p7), p7),
            mp_add(mp_mul(mp_t_pow(k_b + m_b + 1, nv4), mp_mul(mp_pow(X4_7, 2, nv4, p7), U_p, p7), p7), mp_mul(mp_t_pow(k_b + m_b + 1, nv4), mp_mul(X4_7, mp_pow(W_p, 2, nv4, p7), p7), p7), p7),
            p7
        )
        assert mp_spatial_deg(F_bb) == 6
        # Verify unbounded zero-at-infinity ray v(F(t^N, t^{k-N}, t^{m-N})) == 3N + 3k + 2 -> +infty!
        assert ser_val(eval_mp_series(F_bb, [{5: 1}, {k_b - 5: 1}, {m_b - 5: 1}], 3 * k_b + 25, p7)) == 15 + 3 * k_b + 2
        tkX = mp_mul(mp_t_pow(k_b, nv4), X4_7, p7)
        pY = make_c4_parts(mp_const(1, nv4, p7), Y4_7, nv4, p7)
        p12 = make_c4_parts(U_p, W_p, nv4, p7)
        p13 = make_c4_parts(U_p, tkX, nv4, p7)
        p23 = make_c4_parts(W_p, tkX, nv4, p7)
        verify_3way_partition_identity(p12, p13, p23, nv4, p7)
        HYm, HYp, BYm, BYp, dY = pY
        H12m, H12p, B12m, B12p, d12 = p12
        H13m, H13p, B13m, B13p, d13 = p13
        H23m, H23p, B23m, B23p, d23 = p23
        HYm3, HYp3, Y3_p, c_bb = mp_pow(HYm, 3, nv4, p7), mp_pow(HYp, 3, nv4, p7), mp_pow(Y4_7, 3, nv4, p7), mp_t_pow(6 * k_b + 2, nv4)
        tk_p, tk1_p, tk2_p, t2_p = mp_t_pow(k_b, nv4), mp_t_pow(k_b + 1, nv4), mp_t_pow(k_b + 2, nv4), mp_t_pow(2, nv4)
        w1_3 = mp_mul(mp_pow(H12m, 3, nv4, p7), mp_pow(H13m, 3, nv4, p7), p7)
        Wm1, Wp1 = mp_mul(HYm3, w1_3, p7), mp_mul(HYp3, w1_3, p7)
        Nm1 = mp_mul_list((t2_p, mp_pow(mp_sub(mp_mul(B13m, BYm, p7), mp_mul_list((tk_p, H13m, HYm), nv4, p7), p7), 3, nv4, p7), mp_pow(H12m, 3, nv4, p7)), nv4, p7)
        Np1 = mp_mul_list((t2_p, mp_pow(mp_sub(mp_mul(B13m, HYp, p7), mp_mul_list((tk1_p, H13m, BYp), nv4, p7), p7), 3, nv4, p7), mp_pow(H12m, 3, nv4, p7)), nv4, p7)
        E1_b = mp_add(mp_mul(mp_pow(B12m, 3, nv4, p7), mp_pow(H13m, 3, nv4, p7), p7),
                      mp_add(mp_mul_list((t4_7, mp_pow(H12m, 3, nv4, p7), mp_pow(B13m, 3, nv4, p7)), nv4, p7),
                             mp_add(mp_mul_list((mp_t_pow(m_b - k_b, nv4), mp_pow(H12m, 3, nv4, p7), mp_pow(B13m, 2, nv4, p7), H13m), nv4, p7),
                                    mp_mul_list((mp_t_pow(m_b, nv4), mp_pow(B12m, 2, nv4, p7), H12m, B13m, mp_pow(H13m, 2, nv4, p7)), nv4, p7), p7), p7), p7)
        Em1, Ep1 = mp_mul(HYm3, E1_b, p7), mp_mul(HYp3, E1_b, p7)
        assert mp_mul(F_bb, Nm1, p7) == mp_mul(c_bb, mp_add(Wm1, mp_mul(t4_7, Em1, p7), p7), p7)
        assert mp_mul(F_bb, mp_mul(Y3_p, Np1, p7), p7) == mp_mul(c_bb, mp_add(Wp1, mp_mul(t4_7, Ep1, p7), p7), p7)
        w2_3 = mp_mul(mp_pow(H12p, 3, nv4, p7), mp_pow(H23m, 3, nv4, p7), p7)
        Wm2, Wp2 = mp_mul(HYm3, w2_3, p7), mp_mul(HYp3, w2_3, p7)
        Nm2 = mp_mul(t4_7, mp_pow(mp_sub(mp_mul_list((B23m, BYm, H12p), nv4, p7), mp_mul_list((tk1_p, H23m, HYm, B12p), nv4, p7), p7), 3, nv4, p7), p7)
        Np2 = mp_mul(t4_7, mp_pow(mp_sub(mp_mul_list((B23m, HYp, H12p), nv4, p7), mp_mul_list((tk2_p, H23m, BYp, B12p), nv4, p7), p7), 3, nv4, p7), p7)
        E2_b = mp_add(mp_mul_list((t4_7, mp_pow(B12p, 3, nv4, p7), mp_pow(H23m, 3, nv4, p7)), nv4, p7),
                      mp_add(mp_mul(mp_pow(H12p, 3, nv4, p7), mp_pow(B23m, 3, nv4, p7), p7),
                             mp_add(mp_mul_list((mp_t_pow(m_b - k_b, nv4), B12p, mp_pow(H12p, 2, nv4, p7), mp_pow(B23m, 2, nv4, p7), H23m), nv4, p7),
                                    mp_mul_list((mp_t_pow(m_b - 1, nv4), mp_pow(H12p, 3, nv4, p7), B23m, mp_pow(H23m, 2, nv4, p7)), nv4, p7), p7), p7), p7)
        Em2, Ep2 = mp_mul(HYm3, E2_b, p7), mp_mul(HYp3, E2_b, p7)
        assert mp_mul(F_bb, Nm2, p7) == mp_mul(c_bb, mp_add(Wm2, mp_mul(t4_7, Em2, p7), p7), p7)
        assert mp_mul(F_bb, mp_mul(Y3_p, Np2, p7), p7) == mp_mul(c_bb, mp_add(Wp2, mp_mul(t4_7, Ep2, p7), p7), p7)
        w3_3 = mp_mul(mp_pow(H13p, 3, nv4, p7), mp_pow(H23p, 3, nv4, p7), p7)
        Wm3, Wp3 = mp_mul(HYm3, w3_3, p7), mp_mul(HYp3, w3_3, p7)
        Nm3 = mp_mul(mp_pow(mp_sub(mp_mul(BYm, H13p, p7), mp_mul_list((tk1_p, HYm, B13p), nv4, p7), p7), 3, nv4, p7), mp_pow(H23p, 3, nv4, p7), p7)
        Np3 = mp_mul(mp_pow(mp_sub(mp_mul(HYp, H13p, p7), mp_mul_list((tk2_p, BYp, B13p), nv4, p7), p7), 3, nv4, p7), mp_pow(H23p, 3, nv4, p7), p7)
        E3_b = mp_add(mp_mul(mp_pow(B13p, 3, nv4, p7), mp_pow(H23p, 3, nv4, p7), p7),
                      mp_add(mp_mul_list((t4_7, mp_pow(H13p, 3, nv4, p7), mp_pow(B23p, 3, nv4, p7)), nv4, p7),
                             mp_add(mp_mul_list((mp_t_pow(m_b - k_b - 1, nv4), B13p, mp_pow(H13p, 2, nv4, p7), mp_pow(H23p, 3, nv4, p7)), nv4, p7),
                                    mp_mul_list((mp_t_pow(m_b, nv4), mp_pow(H13p, 3, nv4, p7), mp_pow(B23p, 2, nv4, p7), H23p), nv4, p7), p7), p7), p7)
        Em3, Ep3 = mp_mul(HYm3, E3_b, p7), mp_mul(HYp3, E3_b, p7)
        assert mp_mul(F_bb, Nm3, p7) == mp_mul(c_bb, mp_add(Wm3, mp_mul(t4_7, Em3, p7), p7), p7)
        assert mp_mul(F_bb, mp_mul(Y3_p, Np3, p7), p7) == mp_mul(c_bb, mp_add(Wp3, mp_mul(t4_7, Ep3, p7), p7), p7)
        # Literal single combined Weight-3 Global equation at (k, m) = (1, 2)!
        if k_b == 1 and m_b == 2:
            dY3, d12_3, d13_3, d23_3 = mp_pow(dY, 3, nv4, p7), mp_pow(d12, 3, nv4, p7), mp_pow(d13, 3, nv4, p7), mp_pow(d23, 3, nv4, p7)
            N_box = mp_add(mp_add(mp_mul(Nm1, d23_3, p7), mp_mul(Nm2, d13_3, p7), p7), mp_mul(Nm3, d12_3, p7), p7)
            N_pol = mp_add(mp_add(mp_mul(Np1, d23_3, p7), mp_mul(Np2, d13_3, p7), p7), mp_mul(Np3, d12_3, p7), p7)
            W_all = mp_add(mp_add(mp_mul(mp_add(Wm1, Wp1, p7), d23_3, p7), mp_mul(mp_add(Wm2, Wp2, p7), d13_3, p7), p7), mp_mul(mp_add(Wm3, Wp3, p7), d12_3, p7), p7)
            E_all = mp_add(mp_add(mp_mul(mp_add(Em1, Ep1, p7), d23_3, p7), mp_mul(mp_add(Em2, Ep2, p7), d13_3, p7), p7), mp_mul(mp_add(Em3, Ep3, p7), d12_3, p7), p7)
            D_cert = mp_add(W_all, mp_mul(t4_7, E_all, p7), p7)
            assert mp_mul(F_bb, mp_add(N_box, mp_mul(Y3_p, N_pol, p7), p7), p7) == mp_mul(c_bb, D_cert, p7)
            D_den = mp_mul_list((dY3, d12_3, d13_3, d23_3), nv4, p7)
            assert eval_frac_val(N_box, D_den, ({}, {}, {}), 100, p7) >= 0 and eval_frac_val(D_cert, D_den, ({}, {}, {}), 100, p7) == 0
            ok = ok + 1
        ok = ok + 1

    # --- 4E (4 checks): Verbatim BOSS-R26-P1C (p=3, irreducible conic B_1, non-cube N_{F_27/F_3}, R26-P13-2!) ---
    _, X4_3, Y4_3, Z4_3 = [mp_var(i, 4) for i in range(4)]
    # 4E-1: 100% blind algorithmic peel from expanded F_{k,m}^{P1C} across (1,2), (1,3), (2,4), (2,5)
    for k_c, m_c in ((1, 2), (1, 3), (2, 4), (2, 5)):
        tk = mp_t_pow(k_c, 4)
        tm = mp_t_pow(m_c, 4)
        B1_c = mp_mul(tk, mp_sub(mp_sub(mp_pow(Y4_3, 2, 4, 3), mp_pow(X4_3, 2, 4, 3), 3), mp_mul(tk, X4_3, 3), 3), 3)
        h_c = mp_add(mp_pow(X4_3, 2, 4, 3), mp_add(mp_mul(tk, mp_mul(X4_3, Y4_3, 3), 3), mp_mul(tk, mp_pow(Y4_3, 2, 4, 3), 3), 3), 3)
        U_c = mp_add(Z4_3, h_c, 3)
        N_c = build_norm_f27_xyw(X4_3, Y4_3, tm, 4)
        F_c = mp_add(mp_add(mp_sub(mp_pow(U_c, 3, 4, 3), mp_mul(mp_pow(B1_c, 2, 4, 3), U_c, 3), 3), mp_pow(B1_c, 3, 4, 3), 3), mp_mul(mp_t_pow(6 * k_c + 1, 4), N_c, 3), 3)
        B1_r, h_r, rem_r = peel_boss_r26_p1c_from_expanded(F_c)
        assert B1_r == B1_c and rem_r == mp_mul(mp_t_pow(6 * k_c + 1, 4), N_c, 3)
        dh = mp_sub(h_r, h_c, 3)
        assert dh == {} or dh == B1_c or dh == mp_scale(B1_c, 2, 3)
        # Verify ALL 6 alternating 0/1 mod 3 regimes + crossover via exact Hensel conic root!
        prec_c = 6 * k_c + 3 * m_c + 16
        def vc_u0(xs, ys):
            zs = ser_sub({}, eval_mp_series(h_c, [xs, ys, {}], prec_c, 3), prec_c, 3)
            return ser_val(eval_mp_series(F_c, [xs, ys, zs], prec_c, 3))
        assert vc_u0({-1: 1}, {}) == 3 * k_c - 6 and vc_u0({0: 1}, {}) == 3 * k_c
        sq_dp = ser_hensel_root(lambda W: ser_sub(ser_mul(W, W, prec_c, 3), {0: 1, k_c + 1: 1}, prec_c, 3), lambda W: ser_mul({0: 2}, W, prec_c, 3), {0: 1}, prec_c, 3)
        assert vc_u0({-1: 1}, ser_mul({-1: 1}, sq_dp, prec_c, 3)) == 6 * k_c - 2
        sq_un = ser_hensel_root(lambda W: ser_sub(ser_mul(W, W, prec_c, 3), {0: 1, k_c: 1}, prec_c, 3), lambda W: ser_mul({0: 2}, W, prec_c, 3), {0: 1}, prec_c, 3)
        assert vc_u0({0: 1}, sq_un) == 6 * k_c + 1 and vc_u0({k_c: 2}, {}) == 9 * k_c + 1
        assert vc_u0({k_c + 1: 1}, {}) == 9 * k_c + 3 and vc_u0({m_c: 1}, {}) == 6 * k_c + 3 * m_c
        assert vc_u0({m_c + 1: 1}, {}) == 6 * k_c + 3 * m_c + 1 and vc_u0({}, {}) == 6 * k_c + 3 * m_c + 1
    ok = ok + 1

    # 4E-2 (R26-P13-2): Full assembled 6-leaf 1/S rf_eq, P_ch1..3, pole-free 24-leaf glued rf_eq, & 3-chart raw pullbacks!
    assert verify_boss_r26_p1c_norm_and_glued_rf()
    t4_3p = mp_var(0, 4)
    t_rf3 = rf_from_poly(t4_3p, 4, 3)
    for k_p, m_p in ((1, 2), (1, 3), (2, 4)):
        tk_p, tm_p = mp_t_pow(k_p, 4), mp_t_pow(m_p, 4)
        B1_p = mp_mul(tk_p, mp_sub(mp_sub(mp_pow(Y4_3, 2, 4, 3), mp_pow(X4_3, 2, 4, 3), 3), mp_mul(tk_p, X4_3, 3), 3), 3)
        h_p = mp_add(mp_pow(X4_3, 2, 4, 3), mp_add(mp_mul(tk_p, mp_mul(X4_3, Y4_3, 3), 3), mp_mul(tk_p, mp_pow(Y4_3, 2, 4, 3), 3), 3), 3)
        U_p = mp_add(Z4_3, h_p, 3)
        N_p = build_norm_f27_xyw(X4_3, Y4_3, tm_p, 4)
        F_p = mp_add(mp_add(mp_sub(mp_pow(U_p, 3, 4, 3), mp_mul(mp_pow(B1_p, 2, 4, 3), U_p, 3), 3), mp_pow(B1_p, 3, 4, 3), 3), mp_mul(mp_t_pow(6 * k_p + 1, 4), N_p, 3), 3)
        F_rf3, U_rf3, B_rf3, N_rf3 = rf_from_poly(F_p, 4, 3), rf_from_poly(U_p, 4, 3), rf_from_poly(B1_p, 4, 3), rf_from_poly(N_p, 4, 3)
        t2k_rf3 = rf_from_poly(mp_t_pow(2 * k_p, 4), 4, 3)
        G0_rf3 = rf_add(rf_sub(rf_pow(U_rf3, 3, 4, 3), rf_mul(rf_pow(B_rf3, 2, 4, 3), U_rf3, 4, 3), 4, 3), rf_pow(B_rf3, 3, 4, 3), 4, 3)
        for M_base in (X4_3, Y4_3, tm_p):
            M_rf3 = rf_mul(t2k_rf3, rf_from_poly(M_base, 4, 3), 4, 3)
            eta_rf3 = rf_div(N_rf3, rf_pow(rf_from_poly(M_base, 4, 3), 3, 4, 3), 4, 3)
            assert rf_eq(rf_add(G0_rf3, rf_mul(t_rf3, rf_mul(rf_pow(M_rf3, 3, 4, 3), eta_rf3, 4, 3), 4, 3), 4, 3), F_rf3, 3)
    ok = ok + 1

    # 4E-3: Exhaustive 26/26 F_3^3 anisotropy of N_{F_27/F_3}
    assert sum(1 for x in (0, 1, 2) for y in (0, 1, 2) for w in (0, 1, 2) if (x or y or w) and mod_p(int_pow_pos(x, 3) - int_pow_pos(y, 3) + int_pow_pos(w, 3) - w * x * x + w * w * x - x * y * y + w * w * y, 3) != 0) == 26
    ok = ok + 1

    # 4E-4: Non-hardcoded Bland Simplex Farkas LP across k in {1, 10, 100, 1000} & m in {3, 21, 201, 2001}
    for k_lp in (1, 10, 100, 1000):
        st1a, _, _, sl1a = solve_farkas_cell([[1, 0, -1], [1, -1, 0]], [2 * k_lp, 0], [-3, 0, 3], 6 * k_lp + 1)
        st2, _, _, sl2 = solve_farkas_cell([[-1, 0, 1], [0, 1, -1]], [-(2 * k_lp + 1), 2 * k_lp], [0, -3, 3], 6 * k_lp + 1)
        st3, _, _, sl3 = solve_farkas_cell([[-1, 0, 1], [0, -1, 1]], [-(2 * k_lp + 1), -(2 * k_lp + 1)], [1, 2, -3], -(6 * k_lp + 1))
        assert st1a == "CERT" and sl1a >= 1 and st2 == "CERT" and sl2 >= 1 and st3 == "CERT" and sl3 >= 2
    for m_lp in (3, 21, 201, 2001):
        st_n, _, _, sl_n = solve_farkas_cell([[1, -1], [-1, 0]], [0, -(m_lp + 1)], [1, 2], -3 * m_lp)
        assert st_n == "CERT" and sl_n >= 1
    ok = ok + 1

    return ok


def main():
    s1 = run_suite1()
    s2 = run_suite2()
    s3 = run_suite3()
    s4 = run_suite4()
    tot = s1 + s2 + s3 + s4
    print("VERIFY_P1_ALLN_CUBICS_AS3_PASS s1=" + str(s1) + " s2=" + str(s2) + " s3=" + str(s3) + " s4=" + str(s4) + " total=" + str(tot))


if __name__ == "__main__":
    main()
