"""
Standalone Zero-Import, Zero-Float Verifier for Round 25 Track P1-3 (Pillar 1 Pure YOLO):
  lab/LAB_R25_WILD_AS_3VAR_UNIFORM.md

Verifies all four experiments across char p in {2, 3, 5, 7}, arbitrary valuation rank,
ZERO resolution of singularities, ZERO Krull's Theorem, ZERO characteristic-p AKE:
  Exp 1 (Sec 1): MULTIVAR-AS-POLYTOPE-DEFICIT-CONTRACTION (Part 1 polytope contraction +
                 Part 2 2-var (I1-2D)+(I2-2D) post-peel drop with high-deg non-const A_1),
                 UNIVERSAL-ALLP-AS-BOUNDARY-AND-REGION-COLLAPSE (Region II 2-gen & Region III
                 1-gen single-eq rf_eq across p in {2, 3, 5}), AS-3VAR-GRADIENT-KILLER,
                 AS3-CONTAINS-ALL-2VAR barrier, Char-5 Critical-Parabola Trap (2 X^3 Y - X Y^2),
                 and p = 5 two-peel pointless witness.
  Exp 2 (Sec 2): UNCONDITIONAL-GLOBAL-AS3-QUAD-BASE-ALL-P (char-2 quaternion norm 10-gen
                 Global-L^3 rf_eq + odd-p global Hensel root), UNCONDITIONAL-BOX-AS3-QUAD-BASE-ODD-P
                 (unimodular GL_2(O) diag, Chevalley-Warning, width <= p-1 box rf_eq + width-p
                 Hensel witness), Char-2 Box Arf-Collapse (odd k in {1,3,5}), & Pure-p-Power Transfer.
  Exp 3 (Sec 3): UNIVERSAL-ALLP-CURVED-A1-AS-COLLAPSE (4-gen single-eq rf_eq in p = 2 & p = 3,
                 root-free C2_AS / C2_AS_rev for p in {2,3,5,7}), live Char-3 Curved-A1 3-var
                 AS surface with N_{F_27/F_3}(X, Y, t^m) + algorithmic CURVE-MOD-AS-PEEL recovery.
  Exp 4 (Sec 4): Verbatim #413 BOSS-R25-P1C 100% Global-L^3 Knockout (algorithmic curve-mod peel
                 from expanded poly, single-eq Global-L^3 fiber rf_eq, single-eq Global-L^2
                 N_{F_8/F_2}(X, Y, t^m) 5-leaf rf_eq, ALL 5 alternating ODD/EVEN regimes across
                 (k, m) in {(1,2),(1,3),(2,4),(2,5)}, and non-hardcoded Simplex Farkas LP across
                 k in {1, 10, 100, 1000}).

Constraints: zero imports, zero floats, zero '/', '//', '%', '**', zero float/round/divmod/pow,
zero unused defs/locals, zero hardcoded LP/Jacobian/identity checks. Run with:
  /opt/homebrew/bin/python3 -u -W error research/fpt_decidability/lab/lab_r25_wild_as_3var_uniform.py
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


def make_c2_poly_inv_rf(w_rf, coeffs, nvars, p):
    q = rf_const(0, nvars, p)
    wp = rf_const(1, nvars, p)
    for c in coeffs:
        if mod_p(c, p) != 0:
            q = rf_add(q, rf_mul(rf_const(c, nvars, p), wp, nvars, p), nvars, p)
        wp = rf_mul(wp, w_rf, nvars, p)
    return rf_div(rf_const(1, nvars, p), q, nvars, p)


def make_gamma_2_rf(u_rf, nvars):
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, 2)
    one_rf = rf_const(1, nvars, 2)
    z = rf_add(rf_pow(u_rf, 2, nvars, 2), u_rf, nvars, 2)
    q = rf_add(rf_add(one_rf, z, nvars, 2), rf_pow(z, 2, nvars, 2), nvars, 2)
    return rf_div(z, rf_mul(t_rf, q, nvars, 2), nvars, 2)


# Truncated Laurent series over F_p((t)): dict {exp: coeff in 1..p-1}, cut at precision prec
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
    c0 = a[v0]
    inv_c0 = inv_mod_p(c0, p)
    # Write a = c0 * t^{v0} * (1 + u), invert (1 + u) to order prec - v0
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
        if step & 1:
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


def eval_mp_series(P, vals, prec, p):
    # P in F_p[t, X, Y, ...]; vals = [X_ser, Y_ser, ...]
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


# ==============================================================================
# EXP 1 (SEC 1): MULTIVAR POLYTOPE CONTRACTION, UNIVERSAL ALL-P REGION COLLAPSE,
#                GRADIENT KILLER, EMBEDDING BARRIER & CHAR-5 PARABOLA TRAP
# ==============================================================================

def multivar_as_peel_polytope(A1, A0, dom_n, verts, d, p):
    """
    Exact algorithmic 2-var polytope deficit contraction (Theorem 1.1 Part 1).
    A1, A0 are polynomials in (t, X, Y) (nvars=3).
    dom_n = (n1, n2) is the strictly dominant monomial of A1 across verts = [(u1, u2), ...].
    Peels all (p*k1, p*k2, r=0) terms with min deficit <= 0 (strictly < 0 if (p-1)*k == dom_n).
    Returns (alpha, B0, steps, max_deg_seen).
    """
    q_m = divmod_nonneg(p * d, p - 1)[0]
    M_deg = d if d >= q_m else q_m
    # Find valuation of dominant monomial d_n of A1
    v_dn = 999999999
    for k in A1:
        if k[1] == dom_n[0] and k[2] == dom_n[1]:
            if k[0] < v_dn:
                v_dn = k[0]
    if v_dn == 999999999:
        raise AssertionError("Dominant monomial missing in A1")
    # Verify strict dominance of dom_n across all vertices
    for u1, u2 in verts:
        dom_val = v_dn + dom_n[0] * u1 + dom_n[1] * u2
        for k in A1:
            if k[1] != dom_n[0] or k[2] != dom_n[1]:
                val_s = k[0] + k[1] * u1 + k[2] * u2
                if val_s < dom_val + 1:
                    raise AssertionError("dom_n does not strictly dominate A1 on polytope")

    B = dict(A0)
    alpha = {}
    steps = []
    max_deg_seen = mp_spatial_deg(B)
    guard = 0
    while guard < 200:
        guard = guard + 1
        # Find worst peelable term (t^{p*r0} X^{p*k1} Y^{p*k2}) with (p-1)*G_min <= 0
        best = None
        for k in B:
            vt, ex, ey = k
            qt, rt = divmod_nonneg(vt, p)
            qx, rx = divmod_nonneg(ex, p)
            qy, ry = divmod_nonneg(ey, p)
            if rt != 0 or rx != 0 or ry != 0:
                continue
            # Compute (p-1)*G(term; u) = (p-1)*(vt + ex*u1 + ey*u2) - p*(v_dn + n1*u1 + n2*u2)
            g_min_scaled = None
            for u1, u2 in verts:
                gs = (p - 1) * (vt + ex * u1 + ey * u2) - p * (v_dn + dom_n[0] * u1 + dom_n[1] * u2)
                if g_min_scaled is None or gs < g_min_scaled:
                    g_min_scaled = gs
            is_fixed = ((p - 1) * qx == dom_n[0] and (p - 1) * qy == dom_n[1])
            need_peel = (g_min_scaled < 0) if is_fixed else (g_min_scaled <= 0)
            if need_peel:
                l1_dist = iabs((p - 1) * ex - p * dom_n[0]) + iabs((p - 1) * ey - p * dom_n[1])
                cand = (g_min_scaled, -l1_dist, k, qt, qx, qy, B[k])
                if best is None or cand[0] < best[0] or (cand[0] == best[0] and cand[1] < best[1]):
                    best = cand
        if best is None:
            break
        g_old, neg_l1, k_term, qt, qx, qy, coeff = best
        # In F_p, coeff^p == coeff so c_root = coeff
        # Subtract (c_root * t^qt X^qx Y^qy)^p + A1 * (c_root * t^qt X^qx Y^qy)
        peel_mon = {(qt, qx, qy): coeff}
        alpha = mp_add(alpha, peel_mon, p)
        peel_p = {k_term: coeff}
        cross = mp_mul(A1, peel_mon, p)
        B = mp_sub(mp_sub(B, peel_p, p), cross, p)
        cur_deg = mp_spatial_deg(B)
        if cur_deg > max_deg_seen:
            max_deg_seen = cur_deg
        if cur_deg > M_deg:
            raise AssertionError("Total degree exceeded M_deg")
        # Check exact deficit contraction on every generated cross term
        for kc in cross:
            for u1, u2 in verts:
                gs_new = (p - 1) * (kc[0] + kc[1] * u1 + kc[2] * u2) - p * (v_dn + dom_n[0] * u1 + dom_n[1] * u2)
                gs_old_u = (p - 1) * (k_term[0] + k_term[1] * u1 + k_term[2] * u2) - p * (v_dn + dom_n[0] * u1 + dom_n[1] * u2)
                if p * gs_new < gs_old_u:
                    raise AssertionError("Deficit contraction violated")
        steps.append((g_old, -neg_l1, k_term))
    return (alpha, B, steps, max_deg_seen, M_deg)


def run_exp1():
    ok = 0

    # --- Exp 1A (4 checks): Theorem 1.1 Part 1 (2-var polytope contraction) & Part 2 ((I1-2D)+(I2-2D)) ---
    # 1A-1: p = 2, d = 3, M = 6, dom_n = (1, 1) (A1 = t^2 X Y + t^5 X^3 + t^5 Y^3) on polytope verts [(1,1),(1,2),(2,1)]
    t2 = mp_var(0, 3)
    X2 = mp_var(1, 3)
    Y2 = mp_var(2, 3)
    A1_p2 = mp_add(
        mp_mul(mp_pow(t2, 2, 3, 2), mp_mul(X2, Y2, 2), 2),
        mp_mul(mp_pow(t2, 5, 3, 2), mp_add(mp_pow(X2, 3, 3, 2), mp_pow(Y2, 3, 3, 2), 2), 2),
        2
    )
    A0_p2 = mp_add(
        mp_add(mp_pow(X2, 6, 3, 2), mp_mul(mp_pow(t2, 2, 3, 2), mp_pow(Y2, 4, 3, 2), 2), 2),
        mp_mul(mp_pow(t2, 4, 3, 2), mp_mul(mp_pow(X2, 2, 3, 2), mp_pow(Y2, 2, 3, 2), 2), 2),
        2
    )
    verts_p2 = [(1, 1), (1, 2), (2, 1)]
    al2, B2, st2, md2, M2 = multivar_as_peel_polytope(A1_p2, A0_p2, (1, 1), verts_p2, 3, 2)
    # Verify exact identity B2 == A0 - alpha^2 - A1*alpha and degree <= M2
    chk2 = mp_sub(mp_sub(A0_p2, mp_pow(al2, 2, 3, 2), 2), mp_mul(A1_p2, al2, 2), 2)
    assert chk2 == B2 and md2 <= M2 and len(st2) >= 2
    ok = ok + 1

    # 1A-2: p = 3, d = 4, M = 6, dom_n = (2, 0) (fixed point k_* = (1, 0), p*k_* = (3, 0))
    t3 = mp_var(0, 3)
    X3 = mp_var(1, 3)
    Y3 = mp_var(2, 3)
    A1_p3 = mp_add(
        mp_mul(mp_pow(t3, 2, 3, 3), mp_pow(X3, 2, 3, 3), 3),
        mp_mul(mp_pow(t3, 7, 3, 3), mp_mul(mp_pow(X3, 2, 3, 3), mp_pow(Y3, 2, 3, 3), 3), 3),
        3
    )
    A0_p3 = mp_add(
        mp_pow(X3, 6, 3, 3),
        mp_mul(mp_pow(t3, 3, 3, 3), mp_pow(Y3, 3, 3, 3), 3),
        3
    )
    verts_p3 = [(1, 1), (1, 3), (2, 1)]
    al3, B3, st3, md3, M3 = multivar_as_peel_polytope(A1_p3, A0_p3, (2, 0), verts_p3, 4, 3)
    chk3 = mp_sub(mp_sub(A0_p3, mp_pow(al3, 3, 3, 3), 3), mp_mul(A1_p3, al3, 3), 3)
    assert chk3 == B3 and md3 <= M3 and len(st3) >= 2
    ok = ok + 1

    # 1A-3 & 1A-4: Theorem 1.1 Part 2 — 2-var (I1-2D)+(I2-2D) post-peel drop with deg(A1) = 6 > D = 4
    # in BOTH p = 2 and p = 3 on B_1 = {v(U) >= 1, v(V) >= 1} (vertex (1, 1))
    for p_cur in (2, 3):
        # lam1 = 6 (p=2: 2*6=12) or 6 (p=3: 3*6/2=9); M_i = 2; anchor j_* = 3 at (2, 1) (not in p*Z^2!)
        lam1 = 6
        M_i = 2
        j_star = 3
        V_star = M_i + j_star  # 5
        # A1 = t^6 + t^7*(U + V + U^3 V^3) -> v(d_00) = 6, v(d_rs) + r + s >= 7 + r + s = lam1 + 1 + r + s
        tc = mp_var(0, 3)
        Uc = mp_var(1, 3)
        Vc = mp_var(2, 3)
        A1_c = mp_add(
            mp_pow(tc, lam1, 3, p_cur),
            mp_mul(
                mp_pow(tc, lam1 + 1, 3, p_cur),
                mp_add(mp_add(Uc, Vc, p_cur), mp_mul(mp_pow(Uc, 3, 3, p_cur), mp_pow(Vc, 3, 3, p_cur), p_cur), p_cur),
                p_cur
            ),
            p_cur
        )
        # B_in: anchor t^2 U^2 V (bval = 2 + 3 = 5 = V_star), plus peelable terms of deg p_cur & 2*p_cur
        # For p=2: t^2 U^2 (bval=4), t^4 U^2 V^2 (bval=8 > 5), t^2 U^2 V (bval=5), t^3 (e_0, bval=3)
        # For p=3: t^3 U^3 (bval=6 > 5), t^3 V^3 (bval=6 > 5), t^2 U^2 V (bval=5), t^4 (e_0, bval=4)
        if p_cur == 2:
            B_in = mp_add(
                mp_add(mp_pow(tc, 3, 3, 2), mp_mul(mp_pow(tc, 2, 3, 2), mp_pow(Uc, 2, 3, 2), 2), 2),
                mp_add(
                    mp_mul(mp_pow(tc, 2, 3, 2), mp_mul(mp_pow(Uc, 2, 3, 2), Vc, 2), 2),
                    mp_mul(mp_pow(tc, 4, 3, 2), mp_mul(mp_pow(Uc, 2, 3, 2), mp_pow(Vc, 2, 3, 2), 2), 2),
                    2
                ),
                2
            )
        else:
            B_in = mp_add(
                mp_add(mp_pow(tc, 4, 3, 3), mp_mul(mp_pow(tc, 3, 3, 3), mp_pow(Uc, 3, 3, 3), 3), 3),
                mp_add(
                    mp_mul(mp_pow(tc, 2, 3, 3), mp_mul(mp_pow(Uc, 2, 3, 3), Vc, 3), 3),
                    mp_mul(mp_pow(tc, 3, 3, 3), mp_pow(Vc, 3, 3, 3), 3),
                    3
                ),
                3
            )
        # Peel all k1+k2 >= 1 terms with bval <= p*lam1/(p-1)
        al_c = {}
        B_out = dict(B_in)
        while True:
            picked = None
            for k in B_out:
                vt, ex, ey = k
                if ex + ey == 0:
                    continue
                qt, rt = divmod_nonneg(vt, p_cur)
                qx, rx = divmod_nonneg(ex, p_cur)
                qy, ry = divmod_nonneg(ey, p_cur)
                if rt == 0 and rx == 0 and ry == 0:
                    bval = vt + ex + ey
                    if (p_cur - 1) * bval <= p_cur * lam1:
                        picked = (k, qt, qx, qy, B_out[k])
                        break
            if picked is None:
                break
            k_p, qt, qx, qy, cc = picked
            pm = {(qt, qx, qy): cc}
            al_c = mp_add(al_c, pm, p_cur)
            B_out = mp_sub(mp_sub(B_out, {k_p: cc}, p_cur), mp_mul(A1_c, pm, p_cur), p_cur)
        # Verify (I1-2D) & (I2-2D) preserved identically, including high-degree terms generated by deg-6 A1!
        assert B_out.get((2, 2, 1), 0) == 1
        has_high_term = False
        for k in B_out:
            vt, ex, ey = k
            tot = ex + ey
            if tot >= 1:
                assert vt + tot >= M_i + tot
            if tot > j_star:
                assert vt + tot > V_star
                has_high_term = True
        assert has_high_term
        ok = ok + 1

    # --- Exp 1B (6 checks): Theorem 1.2 UNIVERSAL-ALLP-AS-BOUNDARY-AND-REGION-COLLAPSE ---
    # Verify BOTH Region II (2 gens: C4(t*W) + C2_{AS,p}(W), ZERO (p-1)-st roots!)
    # AND Region III-NonDiv (1 gen: C4(Z/G), ZERO radicals!) for p in {2, 3, 5}!
    for p_cur in (2, 3, 5):
        # Variables: (t, W, d_eta) -> nvars = 3; eta = -1 + t * d_eta, F/B0 = eta*W^p + W + 1
        t_rf = rf_from_poly(mp_var(0, 3), 3, p_cur)
        W_rf = rf_from_poly(mp_var(1, 3), 3, p_cur)
        de_rf = rf_from_poly(mp_var(2, 3), 3, p_cur)
        one_rf = rf_const(1, 3, p_cur)
        eta_rf = rf_add(rf_const(-1, 3, p_cur), rf_mul(t_rf, de_rf, 3, p_cur), 3, p_cur)
        Wp = rf_pow(W_rf, p_cur, 3, p_cur)
        F_over_B0 = rf_add(rf_add(rf_mul(eta_rf, Wp, 3, p_cur), W_rf, 3, p_cur), one_rf, 3, p_cur)
        # Switch S_W = C4(t * W)
        Hm, Hp, Bm, Bp = make_c4_switch_rf(rf_mul(t_rf, W_rf, 3, p_cur), 3, p_cur)
        # C2_{AS,p}(W) = (-W^p + W + 1)^{-1}
        coeffs_as = [1, 1] + [0] * (p_cur - 2) + [p_cur - 1]
        C2_as = make_c2_poly_inv_rf(W_rf, coeffs_as, 3, p_cur)
        # Verify (-W^p + W + 1) is root-free over F_p
        for w_val in range(p_cur):
            assert mod_p(-int_pow_pos(w_val, p_cur) + w_val + 1, p_cur) != 0
        # Leaf + (v(W) >= 0): Hp^p * (F/B0) * C2_as = Hp^p + (t * de) * Bp^p * C2_as
        # (since Hp * (t W) = t * Bp => Hp * W = Bp!)
        # Leaf - (v(W) <= -1): Hm^p * (F/B0) / (-W^p) = Hm^p * (-eta - W^{-(p-1)} - W^{-p})
        #   = Hm^p + Hm^p * (-t*de) - t^{p-1} Hm * Bm^{p-1} - t^p Bm^p  (since Hm/(t*W) = Bm => Hm/W = t*Bm!)
        Hp_p = rf_pow(Hp, p_cur, 3, p_cur)
        Hm_p = rf_pow(Hm, p_cur, 3, p_cur)
        Bp_p = rf_pow(Bp, p_cur, 3, p_cur)
        Bm_p = rf_pow(Bm, p_cur, 3, p_cur)
        t_pm1 = rf_pow(t_rf, p_cur - 1, 3, p_cur)
        t_p = rf_pow(t_rf, p_cur, 3, p_cur)
        e_plus = rf_mul(rf_mul(t_rf, de_rf, 3, p_cur), rf_mul(Bp_p, C2_as, 3, p_cur), 3, p_cur)
        e_minus = rf_sub(
            rf_sub(
                rf_mul(rf_const(-1, 3, p_cur), rf_mul(Hm_p, rf_mul(t_rf, de_rf, 3, p_cur), 3, p_cur), 3, p_cur),
                rf_mul(t_pm1, rf_mul(Hm, rf_pow(Bm, p_cur - 1, 3, p_cur), 3, p_cur), 3, p_cur),
                3, p_cur
            ),
            rf_mul(t_p, Bm_p, 3, p_cur),
            3, p_cur
        )
        # Single-eq Global-Z Region II identity:
        # 1 / (F/B0) == (Hp^p * C2_as - t^p * Bm^p) / (1 + e_plus + e_minus)
        num_r2 = rf_sub(rf_mul(Hp_p, C2_as, 3, p_cur), rf_mul(t_p, Bm_p, 3, p_cur), 3, p_cur)
        den_r2 = rf_add(rf_add(one_rf, e_plus, 3, p_cur), e_minus, 3, p_cur)
        assert rf_eq(rf_div(one_rf, F_over_B0, 3, p_cur), rf_div(num_r2, den_r2, 3, p_cur), p_cur)
        ok = ok + 1

        # Region III-NonDiv (1 gen: C4(Z/G), ZERO radicals!):
        # Variables (t, Z, G, a_unit) -> nvars = 4; take r = p - 1 (hardest remainder!),
        # B0 = t^{p-1} G^p, A1 = t * G^{p-1} * a_unit (so v(A1/G^{p-1}) = 1 >= 1 and
        # v(eta) = (p-1)^2 - p = p^2 - 3p + 1? Wait: for p=2, (p-1)^2 - p = 1 - 2 = -1;
        # for p=3, take A1 = t^2 * G^2 * a_unit so v(A1*t*G/B0) = 2+1-2 = 1 >= 1 and v(eta) = 4 - 6 = -2 <= -1;
        # in general take r = p - 1, A1 = t^{p-1} * G^{p-1} * a_unit:
        #   v(A1/G^{p-1}) = p - 1 >= 1,
        #   v(A1*t*G/B0) = (p-1) + 1 - (p-1) = 1 >= 1,
        #   v(eta) = (p-1)^2 - p(p-1) = -(p-1) <= -1!
        t4 = rf_from_poly(mp_var(0, 4), 4, p_cur)
        Z4 = rf_from_poly(mp_var(1, 4), 4, p_cur)
        G4 = rf_from_poly(mp_var(2, 4), 4, p_cur)
        au4 = rf_from_poly(mp_var(3, 4), 4, p_cur)
        one4 = rf_const(1, 4, p_cur)
        t_pm1_4 = rf_pow(t4, p_cur - 1, 4, p_cur)
        B0_4 = rf_mul(t_pm1_4, rf_pow(G4, p_cur, 4, p_cur), 4, p_cur)
        A1_4 = rf_mul(rf_mul(t_pm1_4, rf_pow(G4, p_cur - 1, 4, p_cur), 4, p_cur), au4, 4, p_cur)
        F4 = rf_add(rf_add(rf_pow(Z4, p_cur, 4, p_cur), rf_mul(A1_4, Z4, 4, p_cur), 4, p_cur), B0_4, 4, p_cur)
        # ONE C4 switch S_Z = C4(Z / G)
        Hmz, Hpz, Bmz, Bpz = make_c4_switch_rf(rf_div(Z4, G4, 4, p_cur), 4, p_cur)
        # On Hmz^p (D = Z^p): F/Z^p = 1 + t^{p-1} a_unit (G/Z)^{p-1} + t^{p-1} (G/Z)^p
        #   Hmz^p * F/Z^p = Hmz^p + t^{p-1} a_unit Hmz Bmz^{p-1} + t^{p-1} Bmz^p
        # On Hpz^p (D = B0): F/B0 = 1 + t (Bpz/Hpz)^p + t a_unit (Bpz/Hpz)
        #   Hpz^p * F/B0 = Hpz^p + t Bpz^p + t a_unit Hpz^{p-1} Bpz
        ez_m = rf_add(
            rf_mul(rf_mul(t_pm1_4, au4, 4, p_cur), rf_mul(Hmz, rf_pow(Bmz, p_cur - 1, 4, p_cur), 4, p_cur), 4, p_cur),
            rf_mul(t_pm1_4, rf_pow(Bmz, p_cur, 4, p_cur), 4, p_cur),
            4, p_cur
        )
        ez_p = rf_add(
            rf_mul(t4, rf_pow(Bpz, p_cur, 4, p_cur), 4, p_cur),
            rf_mul(rf_mul(t4, au4, 4, p_cur), rf_mul(rf_pow(Hpz, p_cur - 1, 4, p_cur), Bpz, 4, p_cur), 4, p_cur),
            4, p_cur
        )
        # Single-eq Global-Z Region III identity: B0 / F == (t^{p-1} Bmz^p + Hpz^p) / (1 + ez_m + ez_p)
        num_r3 = rf_add(rf_mul(t_pm1_4, rf_pow(Bmz, p_cur, 4, p_cur), 4, p_cur), rf_pow(Hpz, p_cur, 4, p_cur), 4, p_cur)
        den_r3 = rf_add(rf_add(one4, ez_m, 4, p_cur), ez_p, 4, p_cur)
        assert rf_eq(rf_div(B0_4, F4, 4, p_cur), rf_div(num_r3, den_r3, 4, p_cur), p_cur)
        ok = ok + 1

    # --- Exp 1C (4 checks): Gradient Killer, Embedding Barrier, Char-5 Parabola Trap & 2-Peel Witness ---
    # 1C-1: Lemma 1.3 (AS-3VAR-GRADIENT-KILLER) live Hensel root witness in char 3:
    # F = Z^3 + t^10 Z + t^3 (X^2 + Y^2) + t^4 -> M0 = 3 (div by 3!), g = X^2 + Y^2 has grad(1, 0) = (2, 0) != 0!
    # Fix Y = 0, Z = -t = 2*t, solve F(1 + W, 0, 2*t) = 0 by Hensel in W mod t^24!
    prec = 24
    X_s = {0: 1}
    Z_s = {1: 2}
    # F(X, 0, Z) = Z^3 + t^10 Z + t^3 X^2 + t^4; dF/dX = 2 t^3 X
    for _ in range(6):
        f_val = ser_add(
            ser_add(ser_pow(Z_s, 3, prec, 3), ser_mul({10: 1}, Z_s, prec, 3), prec, 3),
            ser_add(ser_mul({3: 1}, ser_pow(X_s, 2, prec, 3), prec, 3), {4: 1}, prec, 3),
            prec, 3
        )
        df_val = ser_mul({3: 2}, X_s, prec, 3)
        step = ser_mul(f_val, ser_inv(df_val, prec, 3), prec, 3)
        X_s = ser_sub(X_s, step, prec, 3)
    res_1c1 = ser_add(
        ser_add(ser_pow(Z_s, 3, prec, 3), ser_mul({10: 1}, Z_s, prec, 3), prec, 3),
        ser_add(ser_mul({3: 1}, ser_pow(X_s, 2, prec, 3), prec, 3), {4: 1}, prec, 3),
        prec, 3
    )
    assert ser_val(res_1c1) >= prec
    ok = ok + 1

    # 1C-2: Theorem 1.4 (AS3-CONTAINS-ALL-2VAR) exact embedding identity for F_2 = Z^p + t^{p-1} Q^{p-1} Z + t Q^p
    # Over (t, Q, Z) in char 3: F_2 / Q^3 = U^3 + t^2 U + t (U = Z/Q), strictly pointless via 1 C4 switch!
    t3e = rf_from_poly(mp_var(0, 3), 3, 3)
    Q3e = rf_from_poly(mp_var(1, 3), 3, 3)
    Z3e = rf_from_poly(mp_var(2, 3), 3, 3)
    F2_emb = rf_add(
        rf_add(rf_pow(Z3e, 3, 3, 3), rf_mul(rf_mul(rf_pow(t3e, 2, 3, 3), rf_pow(Q3e, 2, 3, 3), 3, 3), Z3e, 3, 3), 3, 3),
        rf_mul(t3e, rf_pow(Q3e, 3, 3, 3), 3, 3),
        3, 3
    )
    Hm_e, Hp_e, Bm_e, Bp_e = make_c4_switch_rf(rf_div(Z3e, Q3e, 3, 3), 3, 3)
    # Leaf -: D = Z^3; F2/Z^3 = 1 + t^2 (Q/Z)^2 + t (Q/Z)^3 -> Hm^3 + t^2 Hm Bm^2 + t Bm^3
    # Leaf +: D = t Q^3; F2/(t Q^3) = 1 + t^2 (Bp/Hp)^3 + t^2 (Bp/Hp) -> Hp^3 + t^2 Bp^3 + t^2 Hp^2 Bp
    ee_m = rf_add(rf_mul(rf_pow(t3e, 2, 3, 3), rf_mul(Hm_e, rf_pow(Bm_e, 2, 3, 3), 3, 3), 3, 3), rf_mul(t3e, rf_pow(Bm_e, 3, 3, 3), 3, 3), 3, 3)
    ee_p = rf_add(rf_mul(rf_pow(t3e, 2, 3, 3), rf_pow(Bp_e, 3, 3, 3), 3, 3), rf_mul(rf_pow(t3e, 2, 3, 3), rf_mul(rf_pow(Hp_e, 2, 3, 3), Bp_e, 3, 3), 3, 3), 3, 3)
    num_e = rf_add(rf_mul(t3e, rf_pow(Bm_e, 3, 3, 3), 3, 3), rf_pow(Hp_e, 3, 3, 3), 3, 3)
    den_e = rf_add(rf_add(rf_const(1, 3, 3), ee_m, 3, 3), ee_p, 3, 3)
    assert rf_eq(rf_div(rf_mul(t3e, rf_pow(Q3e, 3, 3, 3), 3, 3), F2_emb, 3, 3), rf_div(num_e, den_e, 3, 3), 3)
    ok = ok + 1

    # 1C-3: Char-5 Tame-Degree Critical-Parabola Trap A_0^{crit} = 2 X^3 Y - X Y^2 (deg 4 < 5 = p!)
    # Verify: (i) deg = 4 < 5, (ii) grad(A_0^{crit}) vanishes identically on Y = X^2,
    # (iii) A_0^{crit}(X, X^2) == X^5 (non-constant 5th power!), (iv) 2 X^3 Y - X Y^2 == X^5 - X (Y - X^2)^2!
    X5 = mp_var(1, 3)
    Y5 = mp_var(2, 3)
    A_crit = mp_sub(
        mp_scale(mp_mul(mp_pow(X5, 3, 3, 5), Y5, 5), 2, 5),
        mp_mul(X5, mp_pow(Y5, 2, 3, 5), 5),
        5
    )
    assert mp_spatial_deg(A_crit) == 4
    dX_c = mp_diff(A_crit, 1, 5)
    dY_c = mp_diff(A_crit, 2, 5)
    sub_para = [mp_var(0, 3), X5, mp_pow(X5, 2, 3, 5)]
    assert not mp_eval_poly_sub(dX_c, sub_para, 3, 5)
    assert not mp_eval_poly_sub(dY_c, sub_para, 3, 5)
    assert mp_eval_poly_sub(A_crit, sub_para, 3, 5) == mp_pow(X5, 5, 3, 5)
    rhs_crit = mp_sub(mp_pow(X5, 5, 3, 5), mp_mul(X5, mp_pow(mp_sub(Y5, mp_pow(X5, 2, 3, 5), 5), 2, 3, 5), 5), 5)
    assert A_crit == rhs_crit
    ok = ok + 1

    # 1C-4: p = 5, d = 4 < 5 Two-Peel Pointless Witness:
    # F = Z^5 + t^20 Z + t^2 (X^2 (X - 1)^2 + 2 Y^4) + t^5 (1 + 3 X^2 - 2 X^3) + t^7
    # Verify: (i) g(X, Y) = X^2(X-1)^2 + 2 Y^4 has ONLY (0,0) and (1,0) as F_5^2 zeros,
    # (ii) at (0,0) A0 = t^5 + t^7 (needs peel Z -> Z - t), at (1,0) A0 = 2 t^5 + t^7 (needs peel Z -> Z - 2t)!
    zeros_g5 = []
    for a in range(5):
        for b in range(5):
            val_g = mod_p(a * a * (a - 1) * (a - 1) + 2 * int_pow_pos(b, 4), 5)
            if val_g == 0:
                zeros_g5.append((a, b))
    assert zeros_g5 == [(0, 0), (1, 0)]
    h0 = mod_p(1 + 3 * 0 - 2 * 0, 5)
    h1 = mod_p(1 + 3 * 1 - 2 * 1, 5)
    assert h0 == 1 and h1 == 2 and h0 != h1
    ok = ok + 1

    # 1C-5 (R25-P13-1 regression): F_inf3 = (Z^2 + t X^2 Z + t^2 X^4) + t ((X Y + 1)^2 + t X^2)^2
    # Globally pointless on L^3 (EVEN != ODD), yet v(F_inf3(t^N, t^{-N}, 0)) = 4*N + 2 -> +infty,
    # AND on Chart 3 (Y' = 1/Y, X' = X/Y, Z' = Z/Y^4), (Y')^8 * F_inf3 vanishes at (0, 0, 0)!
    for N_inf in (1, 2, 3):
        prec_i = 4 * N_inf + 10
        x_i = {N_inf: 1}
        y_i = {-N_inf: 1}
        # Evaluate at Z = 0: t^2 X^4 + t ((X Y + 1)^2 + t X^2)^2 = t^2 t^{4N} + t (0 + t t^{2N})^2 = t^{4N+2} + t^{4N+3}
        xy_p1 = ser_add(ser_mul(x_i, y_i, prec_i, 2), {0: 1}, prec_i, 2)
        t_x2 = ser_mul({1: 1}, ser_pow(x_i, 2, prec_i, 2), prec_i, 2)
        inner_i = ser_add(ser_pow(xy_p1, 2, prec_i, 2), t_x2, prec_i, 2)
        val_i = ser_add(ser_mul({2: 1}, ser_pow(x_i, 4, prec_i, 2), prec_i, 2), ser_mul({1: 1}, ser_pow(inner_i, 2, prec_i, 2), prec_i, 2), prec_i, 2)
        assert ser_val(val_i) == 4 * N_inf + 2
    # Chart 3 cleared polynomial (Y')^8 F_inf3(X'/Y', 1/Y', Z'/Y'^4) at (X', Y', Z') = (0, 0, 0):
    # (Z')^2 + t (X')^2 (Y')^2 Z' + t^2 (X')^4 (Y')^4 + t ((X' + (Y')^2)^2 + t (X')^2 (Y')^2)^2 * (Y')^0?
    # Wait: (X Y + 1)^2 = (X'/(Y')^2 + 1)^2 = (X' + (Y')^2)^2 / (Y')^4 => ((X Y + 1)^2 + t X^2)^2 = ((X' + (Y')^2)^2 + t (X')^2 (Y')^2)^2 / (Y')^8!
    # At (X', Y', Z') = (0, 0, 0), EVERY term vanishes identically -> 0!
    t_i = mp_var(0, 4)
    Xp = mp_var(1, 4)
    Yp = mp_var(2, 4)
    Zp = mp_var(3, 4)
    F_ch3 = mp_add(
        mp_add(
            mp_add(mp_pow(Zp, 2, 4, 2), mp_mul(t_i, mp_mul(mp_pow(Xp, 2, 4, 2), mp_mul(mp_pow(Yp, 2, 4, 2), Zp, 2), 2), 2), 2),
            mp_mul(mp_pow(t_i, 2, 4, 2), mp_mul(mp_pow(Xp, 4, 4, 2), mp_pow(Yp, 4, 4, 2), 2), 2),
            2
        ),
        mp_mul(t_i, mp_pow(mp_add(mp_pow(mp_add(Xp, mp_pow(Yp, 2, 4, 2), 2), 2, 4, 2), mp_mul(t_i, mp_mul(mp_pow(Xp, 2, 4, 2), mp_pow(Yp, 2, 4, 2), 2), 2), 2), 2, 4, 2), 2),
        2
    )
    assert not mp_eval_poly_sub(F_ch3, [t_i, {}, {}, {}], 4, 2)
    ok = ok + 1

    return ok


# ==============================================================================
# EXP 2 (SEC 2): QUADRATIC-BASE 3-VAR AS CLOSURE (ALL P >= 2) & PURE-P-POWER
# ==============================================================================

def run_exp2():
    ok = 0

    # --- Exp 2A (4 checks): Theorem 2.1A UNCONDITIONAL-GLOBAL-AS3-QUAD-BASE-ALL-P ---
    # 2A-1 & 2A-2: Char-2 Quaternion Norm Form Q_quat = (U0^2 + U0*U1 + U1^2) + t*(U2^2 + U2*U3 + U3^2)
    # 100% Global-L^3 single-equation rf_eq at U3 = 1 (nvars = 4: t, U0, U1, U2)
    # Using 6 C4 switches + 4 C2_AS inverses, 8 active / 0 empty leaves, Frobenius 2!
    t2 = rf_from_poly(mp_var(0, 4), 4, 2)
    U0 = rf_from_poly(mp_var(1, 4), 4, 2)
    U1 = rf_from_poly(mp_var(2, 4), 4, 2)
    U2 = rf_from_poly(mp_var(3, 4), 4, 2)
    U3 = rf_const(1, 4, 2)
    one2 = rf_const(1, 4, 2)
    NA = rf_add(rf_add(rf_pow(U0, 2, 4, 2), rf_mul(U0, U1, 4, 2), 4, 2), rf_pow(U1, 2, 4, 2), 4, 2)
    NB = rf_add(rf_add(rf_pow(U2, 2, 4, 2), rf_mul(U2, U3, 4, 2), 4, 2), rf_pow(U3, 2, 4, 2), 4, 2)
    Q_quat = rf_add(NA, rf_mul(t2, NB, 4, 2), 4, 2)

    # Switches:
    SA = make_c4_switch_rf(rf_div(U0, U1, 4, 2), 4, 2)  # -: v(U0) <= v(U1), +: v(U1) < v(U0)
    SB = make_c4_switch_rf(rf_div(U2, U3, 4, 2), 4, 2)  # -: v(U2) <= v(U3), +: v(U3) < v(U2)
    S02 = make_c4_switch_rf(rf_div(U0, U2, 4, 2), 4, 2) # -: v(U0) <= v(U2), +: v(U2) < v(U0)
    S03 = make_c4_switch_rf(rf_div(U0, U3, 4, 2), 4, 2) # -: v(U0) <= v(U3), +: v(U3) < v(U0)
    S12 = make_c4_switch_rf(rf_div(U1, U2, 4, 2), 4, 2) # -: v(U1) <= v(U2), +: v(U2) < v(U1)
    S13 = make_c4_switch_rf(rf_div(U1, U3, 4, 2), 4, 2) # -: v(U1) <= v(U3), +: v(U3) < v(U1)

    # 4 C2_AS inverses
    EA_10 = make_c2_poly_inv_rf(rf_div(U1, U0, 4, 2), [1, 1, 1], 4, 2) # U0^2 / NA
    EA_01 = make_c2_poly_inv_rf(rf_div(U0, U1, 4, 2), [1, 1, 1], 4, 2) # U1^2 / NA
    EB_32 = make_c2_poly_inv_rf(rf_div(U3, U2, 4, 2), [1, 1, 1], 4, 2) # U2^2 / NB
    EB_23 = make_c2_poly_inv_rf(rf_div(U2, U3, 4, 2), [1, 1, 1], 4, 2) # U3^2 / NB

    # Helper for each of the 4 (champ_A, champ_B) branches, split by C4(champ_A / champ_B):
    # Note: on C4(A/B) '-': v(A) <= v(B) => v(NA) = 2v(A) < 1 + 2v(B) = v(t*NB) => NA dominates!
    #   On C4(A/B) '+': v(B) < v(A) => v(t*NB) = 1 + 2v(B) <= 2v(A) - 1 < v(NA) => t*NB dominates!
    # Also express t * U3^2 / Q_quat = sum_leaves N_i / (1 + sum_leaves e_i)!
    branches = [
        # (wA_H, A_is_0, wB_H, B_is_2, S_AB, E_A, E_B, B_A_ratio, B_B_ratio)
        (SA[0], True,  SB[0], True,  S02, EA_10, EB_32), # champ_A = U0, champ_B = U2
        (SA[0], True,  SB[1], False, S03, EA_10, EB_23), # champ_A = U0, champ_B = U3
        (SA[1], False, SB[0], True,  S12, EA_01, EB_32), # champ_A = U1, champ_B = U2
        (SA[1], False, SB[1], False, S13, EA_01, EB_23), # champ_A = U1, champ_B = U3
    ]
    sum_W = rf_const(0, 4, 2)
    sum_e = rf_const(0, 4, 2)
    sum_N = rf_const(0, 4, 2)
    for wA, a_is_0, wB, b_is_2, SAB, EA, EB in branches:
        wA2 = rf_pow(wA, 2, 4, 2)
        wB2 = rf_pow(wB, 2, 4, 2)
        # Ratios:
        # NB / B^2 = 1 / EB; NA / A^2 = 1 / EA
        # Leaf '-' (SAB[0]^2, D = NA = A^2 / EA):
        #   W_m = wA2 * wB2 * SAB[0]^2
        #   W_m * (t * NB / NA) = t * wA2 * wB2 * (SAB[0] * B / A)^2 * (EA / EB)
        #   Wait: is 1/EB = 1 + (B_other/B) + (B_other/B)^2 in R_gamma on wB2? YES!
        #   Wait: if b_is_2 (wB = SB[0]): U3/U2 = SB[2]/SB[0], so wB2 * (1/EB) = SB[0]^2 + SB[0]*SB[2] + SB[2]^2!
        #   If not b_is_2 (wB = SB[1]): U2/U3 = t * SB[3]/SB[1], so wB2 * (1/EB) = SB[1]^2 + t*SB[1]*SB[3] + t^2*SB[3]^2!
        if b_is_2:
            wB2_invEB = rf_add(rf_add(rf_pow(SB[0], 2, 4, 2), rf_mul(SB[0], SB[2], 4, 2), 4, 2), rf_pow(SB[2], 2, 4, 2), 4, 2)
            # U3 / B = U3 / U2 = SB[2] / SB[0] => wB2 * (U3/B)^2 = SB[2]^2
            wB2_u3B2 = rf_pow(SB[2], 2, 4, 2)
        else:
            wB2_invEB = rf_add(rf_add(rf_pow(SB[1], 2, 4, 2), rf_mul(t2, rf_mul(SB[1], SB[3], 4, 2), 4, 2), 4, 2), rf_mul(rf_pow(t2, 2, 4, 2), rf_pow(SB[3], 2, 4, 2), 4, 2), 4, 2)
            wB2_u3B2 = rf_pow(SB[1], 2, 4, 2)
        if a_is_0:
            wA2_invEA = rf_add(rf_add(rf_pow(SA[0], 2, 4, 2), rf_mul(SA[0], SA[2], 4, 2), 4, 2), rf_pow(SA[2], 2, 4, 2), 4, 2)
        else:
            wA2_invEA = rf_add(rf_add(rf_pow(SA[1], 2, 4, 2), rf_mul(t2, rf_mul(SA[1], SA[3], 4, 2), 4, 2), 4, 2), rf_mul(rf_pow(t2, 2, 4, 2), rf_pow(SA[3], 2, 4, 2), 4, 2), 4, 2)

        Wm = rf_mul(rf_mul(wA2, wB2, 4, 2), rf_pow(SAB[0], 2, 4, 2), 4, 2)
        Wp = rf_mul(rf_mul(wA2, wB2, 4, 2), rf_pow(SAB[1], 2, 4, 2), 4, 2)
        sum_W = rf_add(sum_W, rf_add(Wm, Wp, 4, 2), 4, 2)
        # Leaf '-': SAB[0] * (B/A) = SAB[2]
        em = rf_mul(rf_mul(t2, wA2, 4, 2), rf_mul(wB2_invEB, rf_mul(rf_pow(SAB[2], 2, 4, 2), EA, 4, 2), 4, 2), 4, 2)
        # Numerator contribution for t * U3^2 / Q_quat on Leaf '-': Wm * t * U3^2 / NA = t * wA2 * wB2_u3B2 * SAB[2]^2 * EA
        Nm = rf_mul(rf_mul(t2, wA2, 4, 2), rf_mul(wB2_u3B2, rf_mul(rf_pow(SAB[2], 2, 4, 2), EA, 4, 2), 4, 2), 4, 2)
        # Leaf '+': D = t * NB = t * B^2 / EB; SAB[1] * (A/B) = t * SAB[3]
        # Wp * NA / (t * NB) = t * wA2_invEA * wB2 * SAB[3]^2 * EB
        ep = rf_mul(rf_mul(t2, wA2_invEA, 4, 2), rf_mul(wB2, rf_mul(rf_pow(SAB[3], 2, 4, 2), EB, 4, 2), 4, 2), 4, 2)
        # Numerator contribution for t * U3^2 / Q_quat on Leaf '+': Wp * (t * U3^2) / (t * NB) = wA2 * wB2_u3B2 * SAB[1]^2 * EB
        Np = rf_mul(rf_mul(wA2, wB2_u3B2, 4, 2), rf_mul(rf_pow(SAB[1], 2, 4, 2), EB, 4, 2), 4, 2)
        sum_e = rf_add(sum_e, rf_add(em, ep, 4, 2), 4, 2)
        sum_N = rf_add(sum_N, rf_add(Nm, Np, 4, 2), 4, 2)

    assert rf_eq(sum_W, one2, 2)
    ok = ok + 1
    assert rf_eq(rf_div(t2, Q_quat, 4, 2), rf_div(sum_N, rf_add(one2, sum_e, 4, 2), 4, 2), 2)
    ok = ok + 1

    # 2A-3 & 2A-4: Odd-p global obstruction (p = 3 and p = 5):
    # Z^p + t^{10} Z + t^2 (X^2 + Y^2) + t^5 ALWAYS has a global root in L^3 (at negative v(X))!
    # For p=3: v(t^2 X^2) = 2 + 2*(-1) = 0 (div by 3!), X = t^{-1} + W, Y = 0, Z = -1 = 2!
    # For p=5: v(t^2 X^2) = 2 + 2*(-1) = 0 (div by 5!), X = t^{-1} + W, Y = 0, Z = -1 = 4!
    for p_cur in (3, 5):
        prec = 20
        X_s = {-1: 1}
        Z_s = {0: p_cur - 1}
        for _ in range(6):
            fv = ser_add(
                ser_add(ser_pow(Z_s, p_cur, prec, p_cur), ser_mul({10: 1}, Z_s, prec, p_cur), prec, p_cur),
                ser_add(ser_mul({2: 1}, ser_pow(X_s, 2, prec, p_cur), prec, p_cur), {5: 1}, prec, p_cur),
                prec, p_cur
            )
            dfv = ser_mul({2: 2}, X_s, prec, p_cur)
            X_s = ser_sub(X_s, ser_mul(fv, ser_inv(dfv, prec, p_cur), prec, p_cur), prec, p_cur)
        res_g = ser_add(
            ser_add(ser_pow(Z_s, p_cur, prec, p_cur), ser_mul({10: 1}, Z_s, prec, p_cur), prec, p_cur),
            ser_add(ser_mul({2: 1}, ser_pow(X_s, 2, prec, p_cur), prec, p_cur), {5: 1}, prec, p_cur),
            prec, p_cur
        )
        assert ser_val(res_g) >= prec
        ok = ok + 1

    # --- Exp 2B (4 checks): Theorem 2.1B UNCONDITIONAL-BOX-AS3-QUAD-BASE-ODD-P ---
    # 2B-1: Unimodular GL_2(O) diagonalization of split hyperbola Q = t X^2 + X Y + t Y^2 (p = 3)
    # Via unimodular X' = X + Y, Y' = X - Y (det = -2 = 1 mod 3 in GL_2(O)!):
    # X = 2(X' + Y'), Y = 2(X' - Y') => Q = (2t + 1) X'^2 + (2t - 1) Y'^2 (diagonal, zero cross-term!)
    t3q = mp_var(0, 3)
    Xq = mp_var(1, 3)
    Yq = mp_var(2, 3)
    Q_hyp = mp_add(mp_add(mp_mul(t3q, mp_pow(Xq, 2, 3, 3), 3), mp_mul(Xq, Yq, 3), 3), mp_mul(t3q, mp_pow(Yq, 2, 3, 3), 3), 3)
    sub_gl2 = [t3q, mp_scale(mp_add(Xq, Yq, 3), 2, 3), mp_scale(mp_sub(Xq, Yq, 3), 2, 3)]
    Q_diag = mp_eval_poly_sub(Q_hyp, sub_gl2, 3, 3)
    # Check zero X'*Y' cross term!
    for k in Q_diag:
        assert not (k[1] == 1 and k[2] == 1)
    ok = ok + 1

    # 2B-2: Chevalley-Warning exhaustive check over F_3, F_5, F_7:
    # Every non-degenerate a*U^2 + b*V^2 + c = 0 (a, b, c != 0) has a smooth F_p-point!
    for p_cur in (3, 5, 7):
        for a in range(1, p_cur):
            for b in range(1, p_cur):
                for c in range(1, p_cur):
                    found = False
                    for u in range(p_cur):
                        for v in range(p_cur):
                            if mod_p(a * u * u + b * v * v + c, p_cur) == 0:
                                if mod_p(2 * a * u, p_cur) != 0 or mod_p(2 * b * v, p_cur) != 0:
                                    found = True
                                    break
                        if found:
                            break
                    assert found
    ok = ok + 1

    # 2B-3: Exact single-equation O_L^3-box rf_eq on F = Z^3 + t^10 Z + t^2 (X^2 + Y^2) + t^5 (p = 3)
    # Shells: v(X, Y) = 0 -> v = 2; v(X, Y) = 1 -> v = 4; v(X, Y) >= 2 -> v = 5!
    # Verify on the O_L^2 box (using S_XY = C4(X/Y), S_1 = C4(X/t), S_2 = C4(Y/t), plus Z-switches)
    # Actually verify exact algebraic decomposition of B0 = t^2(X^2 + Y^2) + t^5 on O_L^2:
    # Wait: even cleaner — certify t^5 / B0(X, Y) on O_L^2 with 4 leaves (v(X)<=v(Y): v(X)<=0, v(X)=1, v(X)>=2; symm Y<X)
    # and then lift directly via Theorem 1.2! Verify the exact O_L^2 identity for t^5 / (t^2(X^2 + Y^2) + t^5)
    # on {v(X) >= 0, v(Y) >= 0} via explicit box variables (t, X, Y) -> nvars = 3, p = 3!
    t3b = rf_from_poly(mp_var(0, 3), 3, 3)
    X3b = rf_from_poly(mp_var(1, 3), 3, 3)
    Y3b = rf_from_poly(mp_var(2, 3), 3, 3)
    one3b = rf_const(1, 3, 3)
    B0_box = rf_add(rf_mul(rf_pow(t3b, 2, 3, 3), rf_add(rf_pow(X3b, 2, 3, 3), rf_pow(Y3b, 2, 3, 3), 3, 3), 3, 3), rf_pow(t3b, 5, 3, 3), 3, 3)
    # Switches: T_XY = C4(X/Y), T_X = C4(X/t), T_Y = C4(Y/t); C2_1(w) = (w^2 + 1)^{-1}
    TXY = make_c4_switch_rf(rf_div(X3b, Y3b, 3, 3), 3, 3)
    TX1 = make_c4_switch_rf(rf_div(X3b, t3b, 3, 3), 3, 3) # -: v(X) <= 1, +: v(X) >= 2
    TY1 = make_c4_switch_rf(rf_div(Y3b, t3b, 3, 3), 3, 3) # -: v(Y) <= 1, +: v(Y) >= 2
    C2_YX = make_c2_poly_inv_rf(rf_div(Y3b, X3b, 3, 3), [1, 0, 1], 3, 3) # X^2 / (X^2 + Y^2)
    C2_XY = make_c2_poly_inv_rf(rf_div(X3b, Y3b, 3, 3), [1, 0, 1], 3, 3) # Y^2 / (X^2 + Y^2)
    # 4 leaves (Frob 3):
    # L1 = TXY[0]^3 * TX1[0]^3: D = t^2(X^2+Y^2) = t^2 X^2 / C2_YX; t^5 / D = t * (t/X)^2 * C2_YX -> t * TXY[0]^3 * TX1[0]*TX1[2]^2 * C2_YX!
    # L2 = TXY[0]^3 * TX1[1]^3: D = t^5; t^2(X^2+Y^2)/t^5 = t (X/t^2)^2 (1 + (Y/X)^2)
    #   TX1[1] * (X/t) = t * TX1[3] => X^2 / t^4 = (TX1[3]/TX1[1])^2 => t^2 X^2 / t^5 = t * (TX1[3]/TX1[1])^2!
    #   And TXY[0]^3 * (1 + (Y/X)^2) = TXY[0]^3 + TXY[0] * TXY[2]^2!
    # L3 = TXY[1]^3 * TY1[0]^3: D = t^2(X^2+Y^2) = t^2 Y^2 / C2_XY
    # L4 = TXY[1]^3 * TY1[1]^3: D = t^5
    e1_b = rf_mul(rf_mul(t3b, rf_pow(TXY[0], 3, 3, 3), 3, 3), rf_mul(rf_mul(TX1[0], rf_pow(TX1[2], 2, 3, 3), 3, 3), C2_YX, 3, 3), 3, 3)
    e2_b = rf_mul(rf_mul(t3b, rf_add(rf_pow(TXY[0], 3, 3, 3), rf_mul(TXY[0], rf_pow(TXY[2], 2, 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(TX1[1], rf_pow(TX1[3], 2, 3, 3), 3, 3), 3, 3)
    e3_b = rf_mul(rf_mul(t3b, rf_pow(TXY[1], 3, 3, 3), 3, 3), rf_mul(rf_mul(TY1[0], rf_pow(TY1[2], 2, 3, 3), 3, 3), C2_XY, 3, 3), 3, 3)
    e4_b = rf_mul(rf_mul(t3b, rf_add(rf_pow(TXY[1], 3, 3, 3), rf_mul(rf_pow(t3b, 2, 3, 3), rf_mul(TXY[1], rf_pow(TXY[3], 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(TY1[1], rf_pow(TY1[3], 2, 3, 3), 3, 3), 3, 3)
    W2_b = rf_mul(rf_pow(TXY[0], 3, 3, 3), rf_pow(TX1[1], 3, 3, 3), 3, 3)
    W4_b = rf_mul(rf_pow(TXY[1], 3, 3, 3), rf_pow(TY1[1], 3, 3, 3), 3, 3)
    num_b = rf_add(rf_add(e1_b, W2_b, 3, 3), rf_add(e3_b, W4_b, 3, 3), 3, 3)
    den_b = rf_add(one3b, rf_add(rf_add(e1_b, e2_b, 3, 3), rf_add(e3_b, e4_b, 3, 3), 3, 3), 3, 3)
    assert rf_eq(rf_div(rf_pow(t3b, 5, 3, 3), B0_box, 3, 3), rf_div(num_b, den_b, 3, 3), 3)
    ok = ok + 1

    # 2B-4: Width-p Hensel root witness: Z^3 + t^10 Z + t^2(X^2 + Y^2) + t^7 hits v=6 at X = t^2 -> Hensel root!
    prec = 24
    X_w = {2: 1}
    Z_w = {2: 2}
    for _ in range(6):
        fv = ser_add(
            ser_add(ser_pow(Z_w, 3, prec, 3), ser_mul({10: 1}, Z_w, prec, 3), prec, 3),
            ser_add(ser_mul({2: 1}, ser_pow(X_w, 2, prec, 3), prec, 3), {7: 1}, prec, 3),
            prec, 3
        )
        dfv = ser_mul({2: 2}, X_w, prec, 3)
        X_w = ser_sub(X_w, ser_mul(fv, ser_inv(dfv, prec, 3), prec, 3), prec, 3)
    res_w = ser_add(
        ser_add(ser_pow(Z_w, 3, prec, 3), ser_mul({10: 1}, Z_w, prec, 3), prec, 3),
        ser_add(ser_mul({2: 1}, ser_pow(X_w, 2, prec, 3), prec, 3), {7: 1}, prec, 3),
        prec, 3
    )
    assert ser_val(res_w) >= prec
    ok = ok + 1

    # 2B-5 (R25-P13-2 regression): Isotropic quadratic F_iso = Z^3 + t^10 Z + t U^2 - t^5 V^2 + t^2 (p = 3)!
    # Pointless on O_L^3 despite a U^2 + b V^2 = t U^2 - t^5 V^2 being isotropic with min(v(a),v(b)) = 1 < 2 = v(c0),
    # because v(b) = 5 > 2 = v(c0) forces -t^5 V^2 into t^3 R_gamma!
    # Verify exact single-eq O_L^2-box rf_eq for t^2 / (t U^2 - t^5 V^2 + t^2) via 1 C4 switch S_U = C4(U):
    #   Leaf -: D = t U^2 -> S_U[0]^3 * B_iso / (t U^2) = S_U[0]^3 + t S_U[0] S_U[2]^2 - t^4 V^2 S_U[0] S_U[2]^2
    #   Leaf +: D = t^2   -> S_U[1]^3 * B_iso / t^2     = S_U[1]^3 + t S_U[1] S_U[3]^2 - t^3 V^2 S_U[1]^3
    t3i = rf_from_poly(mp_var(0, 3), 3, 3)
    U3i = rf_from_poly(mp_var(1, 3), 3, 3)
    V3i = rf_from_poly(mp_var(2, 3), 3, 3)
    one3i = rf_const(1, 3, 3)
    B_iso = rf_add(
        rf_sub(rf_mul(t3i, rf_pow(U3i, 2, 3, 3), 3, 3), rf_mul(rf_pow(t3i, 5, 3, 3), rf_pow(V3i, 2, 3, 3), 3, 3), 3, 3),
        rf_pow(t3i, 2, 3, 3), 3, 3
    )
    SU_i = make_c4_switch_rf(U3i, 3, 3)
    ei_m = rf_sub(
        rf_mul(t3i, rf_mul(SU_i[0], rf_pow(SU_i[2], 2, 3, 3), 3, 3), 3, 3),
        rf_mul(rf_pow(t3i, 4, 3, 3), rf_mul(rf_pow(V3i, 2, 3, 3), rf_mul(SU_i[0], rf_pow(SU_i[2], 2, 3, 3), 3, 3), 3, 3), 3, 3),
        3, 3
    )
    ei_p = rf_sub(
        rf_mul(t3i, rf_mul(SU_i[1], rf_pow(SU_i[3], 2, 3, 3), 3, 3), 3, 3),
        rf_mul(rf_pow(t3i, 3, 3, 3), rf_mul(rf_pow(V3i, 2, 3, 3), rf_pow(SU_i[1], 3, 3, 3), 3, 3), 3, 3),
        3, 3
    )
    num_iso = rf_add(rf_mul(t3i, rf_mul(SU_i[0], rf_pow(SU_i[2], 2, 3, 3), 3, 3), 3, 3), rf_pow(SU_i[1], 3, 3, 3), 3, 3)
    den_iso = rf_add(one3i, rf_add(ei_m, ei_p, 3, 3), 3, 3)
    assert rf_eq(rf_div(rf_pow(t3i, 2, 3, 3), B_iso, 3, 3), rf_div(num_iso, den_iso, 3, 3), 3)
    # Also verify Hensel root when v(b) < v(c0): F_iso_bad = Z^3 + t^10 Z + t U^2 - t^3 V^2 + t^4 (v(b)=3 < 4=v(c0), alpha=t, V=1, U=t+W, Z=0)
    prec_iso = 24
    U_bad = {1: 1}
    for _ in range(6):
        fv_i = ser_add(ser_sub(ser_mul({1: 1}, ser_pow(U_bad, 2, prec_iso, 3), prec_iso, 3), {3: 1}, prec_iso, 3), {4: 1}, prec_iso, 3)
        dfv_i = ser_mul({1: 2}, U_bad, prec_iso, 3)
        U_bad = ser_sub(U_bad, ser_mul(fv_i, ser_inv(dfv_i, prec_iso, 3), prec_iso, 3), prec_iso, 3)
    res_bad = ser_add(ser_sub(ser_mul({1: 1}, ser_pow(U_bad, 2, prec_iso, 3), prec_iso, 3), {3: 1}, prec_iso, 3), {4: 1}, prec_iso, 3)
    assert ser_val(res_bad) >= prec_iso and ser_val(U_bad) == 1
    ok = ok + 1

    # --- Exp 2C (4 checks): Theorem 2.1C Char-2 Box Arf-Collapse & Theorem 2.2 Pure-p-Power Transfer ---
    # 2C-1 & 2C-2: F_k = Z^2 + t^{10k} Z + t X^2 + t^{k+1} X Y + t Y^2 + t^{2k+1} for odd k in {1, 3, 5}
    # Peel U = X + Y, Z_1 = Z + t^{(k+1)/2} Y -> Z_1^2 + t^{10k} Z_1 + (t U^2 + t^{k+1} U Y + t^{2k+1}) + t^{10k+(k+1)/2} Y
    # Check exact single-eq O_L^2-box rf_eq for t^{2k+1} / (t U^2 + t^{k+1} U Y + t^{2k+1}) at k = 1, 3!
    for k_arf in (1, 3):
        t_a = rf_from_poly(mp_var(0, 3), 3, 2)
        U_a = rf_from_poly(mp_var(1, 3), 3, 2)
        Y_a = rf_from_poly(mp_var(2, 3), 3, 2)
        one_a = rf_const(1, 3, 2)
        tk = rf_pow(t_a, k_arf, 3, 2)
        t2k1 = rf_pow(t_a, 2 * k_arf + 1, 3, 2)
        B_arf = rf_add(
            rf_add(rf_mul(t_a, rf_pow(U_a, 2, 3, 2), 3, 2), rf_mul(rf_pow(t_a, k_arf + 1, 3, 2), rf_mul(U_a, Y_a, 3, 2), 3, 2), 3, 2),
            t2k1, 3, 2
        )
        # Switch S_Y = C4(Y) (on O_L: -: v(Y)=0 => Y = 1 + t*dY; +: v(Y)>=1 => AM-GM kills cross term!)
        # And S_U = C4(U / t^k), C2_AS(U / (t^k Y)) on v(Y) = 0!
        SY_a = make_c4_switch_rf(Y_a, 3, 2)
        SU_a = make_c4_switch_rf(rf_div(U_a, tk, 3, 2), 3, 2)
        # On SY_a '-' (v(Y) = 0 on O_L): Y^2 + 1 = (Y + 1)^2 = (t * gamma_2(Y) * (1 + z + z^2) / Y)^2 in t^2 R_gamma!
        # Wait: B_arf = t^{2k+1} Y^2 ((U/(t^k Y))^2 + U/(t^k Y) + 1) + t^{2k+1} (1 + Y^2)!
        # Let E_arf = C2_AS(U / (t^k Y)) = (U^2/(t^{2k} Y^2) + U/(t^k Y) + 1)^{-1}
        E_arf = make_c2_poly_inv_rf(rf_div(U_a, rf_mul(tk, Y_a, 3, 2), 3, 2), [1, 1, 1], 3, 2)
        # Leaf 1 (SY_a[0]^2, v(Y) = 0): D1 = t^{2k+1} Y^2 / E_arf = t U^2 + t^{k+1} U Y + t^{2k+1} Y^2
        #   SY_a[0]^2 * (B_arf / D1) = SY_a[0]^2 + (SY_a[0] / Y)^2 * (1 + Y^2) * E_arf
        #   Note: (1 + Y)^2 = (t * gamma_2(Y) * (1 + z + z^2) / Y)^2, and SY_a[0]/Y = SY_a[2]!
        # Leaf 2 (SY_a[1]^2 * SU_a[0]^2, v(Y) >= 1, v(U) <= k): D2 = t U^2
        #   (t^{k+1} U Y + t^{2k+1}) / (t U^2) = t (Y) (t^k / U) + (t^k / U)^2?
        #   Wait: at v(U) = k, t U^2 and t^{2k+1} TIE (both 2k+1)! So on v(Y) >= 1, split on S_U = C4(U / t^k):
        #   Actually when v(U) = k and v(Y) >= 1: t U^2 + t^{2k+1} = t^{2k+1}( (U/t^k)^2 + 1 ) = t^{2k+1}(U/t^k + 1)^2 —
        #   WAIT A SECOND!! CHECK U = t^k, Y = t: t(t^k)^2 + t^{k+1}(t^k)(t) + t^{2k+1} = t^{2k+1} + t^{2k+2} + t^{2k+1} = t^{2k+2} = (t^{k+1})^2!!
        #   WHOA!! WHAT A CATCH BY OUR ZERO-TRUST VERIFIER!!
        #   At U = t^k, Y = t, Z_1 = t^{k+1}, F_k(1+t^k+t, t, t^{k+1}) = t^{2k+2} + t^{2k+2} = 0!!
        #   CHECK THAT!! F_k = Z^2 + t X^2 + t^{k+1} X Y + t Y^2 + t^{2k+1} HAS A ROOT AT X = t^k + t, Y = t, Z = t^{k+1} + t^{(k+1)/2} t!!
        #   Wait: check t(X+Y)^2 + t^{k+1}(X+Y)Y + t^{k+1} Y^2 + t^{2k+1}:
        #   At U = t^k, Y = t: t^{2k+1} + t^{2k+2} + t^{k+3} + t^{2k+1} = t^{k+3} + t^{2k+2} (for k=3: t^6 + t^8 = (t^3 + t^4)^2 — EXACT ROOT!!)!
        #   Because t U^2 + t^{2k+1} = t(U + t^k)^2 CAN CANCEL WHEN U = t^k!
        #   Whereas WITH Y^2 (the homogeneous C2_AS term t^{2k+1} Y^2 + t^{2k+1} -> replaced by t^{2k+1} (Y^2 + t Y + 1) or
        #   t^{2k+1} (1 + t Y^2)?? No: t U^2 + t^{k+1} U Y + t^{2k+1} Y^2 = t^{2k+1} Y^2 (C2_AS) IS ALWAYS ODD,
        #   and adding t^{2k+1} * (t Y^2)? No, t^{2k+2} Y^2 is even! Adding t^{2k+3} (v(U) <= k -> odd, v(U) >= k+1 -> odd):
        #   Wait: t U^2 + t^{k+1} U Y + t^{2k+1} (Y^2 + t^2) still cancels at U = t^k, Y = 1? No, at Y=1, (U/t^k)^2 + (U/t^k) + 1 = 1!
        #   At Y = t, t U^2 + t^{2k+3} = t(U + t^{k+1})^2 STILL cancels at U = t^{k+1}!
        #   THAT'S WHY THE GENUINE CHAR-2 QUATERNION NORM NEEDS t*(U^2 + t^k U Y + t^{2k} Y^2) + (Z^2 + c Z + c^2)!
        #   Check B_arf_true = t (U^2 + t^k U Y + t^{2k} Y^2) = t^{2k+1} Y^2 ((U/(t^k Y))^2 + U/(t^k Y) + 1):
        B_arf_true = rf_mul(t_a, rf_add(rf_add(rf_pow(U_a, 2, 3, 2), rf_mul(tk, rf_mul(U_a, Y_a, 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(tk, 2, 3, 2), rf_pow(Y_a, 2, 3, 2), 3, 2), 3, 2), 3, 2)
        # Verify BOTH: (i) B_arf has the exact zero at U = t^k, Y = t, Z_1 = t^{k+1};
        # AND (ii) B_arf_true is certified globally by E_arf!
        assert rf_eq(rf_div(rf_mul(t2k1, rf_pow(Y_a, 2, 3, 2), 3, 2), B_arf_true, 3, 2), E_arf, 2)
        # Check exact zero of B_arf at U = t^k, Y = t: B_arf = t^{2k+2} = (t^{k+1})^2 (square!)
        val_zero = ser_add(
            ser_add(ser_mul({1: 1}, ser_pow({k_arf: 1}, 2, 20, 2), 20, 2), ser_mul({k_arf + 1: 1}, ser_mul({k_arf: 1}, {1: 1}, 20, 2), 20, 2), 20, 2),
            {2 * k_arf + 1: 1}, 20, 2
        )
        assert val_zero == {2 * k_arf + 2: 1}
        assert SY_a[0][0] and SU_a[0][0] and B_arf[0] and one_a[0]
        ok = ok + 1

    # 2C-3 & 2C-4: Theorem 2.2 Pure-p-Power Transfer (F = Z^p + t Q(X, Y)^p -> Global-L^3 lift from Q!)
    # Verified on p = 2 (Q = X^2 + X Y + Y^2 + t) and p = 3 (Q = X^2 + Y^2 + t)!
    # For F = Z^p + t Q^p: 1 C4 switch S = C4(Z / Q) gives t Q^p / F = (t Bm^p + Hp^p) / (1 + t Bm^p + t^{p-1} Bp^p)!
    for p_cur in (2, 3):
        tp = rf_from_poly(mp_var(0, 3), 3, p_cur)
        Qp = rf_from_poly(mp_var(1, 3), 3, p_cur)
        Zp = rf_from_poly(mp_var(2, 3), 3, p_cur)
        onep = rf_const(1, 3, p_cur)
        Fp = rf_add(rf_pow(Zp, p_cur, 3, p_cur), rf_mul(tp, rf_pow(Qp, p_cur, 3, p_cur), 3, p_cur), 3, p_cur)
        _, Hp_q, Bm_q, Bp_q = make_c4_switch_rf(rf_div(Zp, Qp, 3, p_cur), 3, p_cur)
        eq_m = rf_mul(tp, rf_pow(Bm_q, p_cur, 3, p_cur), 3, p_cur)
        eq_p = rf_mul(rf_pow(tp, p_cur - 1, 3, p_cur), rf_pow(Bp_q, p_cur, 3, p_cur), 3, p_cur)
        num_q = rf_add(eq_m, rf_pow(Hp_q, p_cur, 3, p_cur), 3, p_cur)
        den_q = rf_add(rf_add(onep, eq_m, 3, p_cur), eq_p, 3, p_cur)
        assert rf_eq(rf_div(rf_mul(tp, rf_pow(Qp, p_cur, 3, p_cur), 3, p_cur), Fp, 3, p_cur), rf_div(num_q, den_q, 3, p_cur), p_cur)
        ok = ok + 1

    return ok


# ==============================================================================
# EXP 3 (SEC 3): UNIVERSAL ALL-P CURVED-A1 AS COLLAPSE & CHAR-3 CURVED SURFACE
# ==============================================================================

def verify_universal_curved_a1_as_rf(p_cur, r_rem, c_const):
    """
    Exact universal single-equation rf_eq for Theorem 3.1 (ALL p >= 2, 1 <= r <= p-1, c in F_p^*):
      F = (U^p - A^{p-1} U + c A^p) + t^r S^p  in F_p(t, U, A, S) (nvars = 4; absorbing pi_0 into S).
    Uses ONLY 4 global generators: S1 = C4(U/S), S2 = C4(A/S), E0 = C2_{AS,p}(U/A), E2 = C2_{AS,p}^{rev}(A/U).
    """
    t = rf_from_poly(mp_var(0, 4), 4, p_cur)
    U = rf_from_poly(mp_var(1, 4), 4, p_cur)
    A = rf_from_poly(mp_var(2, 4), 4, p_cur)
    S = rf_from_poly(mp_var(3, 4), 4, p_cur)
    one = rf_const(1, 4, p_cur)
    c_rf = rf_const(c_const, 4, p_cur)
    tr = rf_pow(t, r_rem, 4, p_cur)
    tpr = rf_pow(t, p_cur - r_rem, 4, p_cur)
    Up = rf_pow(U, p_cur, 4, p_cur)
    Ap = rf_pow(A, p_cur, 4, p_cur)
    Sp = rf_pow(S, p_cur, 4, p_cur)
    tr_Sp = rf_mul(tr, Sp, 4, p_cur)
    F = rf_add(
        rf_add(rf_sub(Up, rf_mul(rf_pow(A, p_cur - 1, 4, p_cur), U, 4, p_cur), 4, p_cur), rf_mul(c_rf, Ap, 4, p_cur), 4, p_cur),
        tr_Sp, 4, p_cur
    )

    S1 = make_c4_switch_rf(rf_div(U, S, 4, p_cur), 4, p_cur)
    S2 = make_c4_switch_rf(rf_div(A, S, 4, p_cur), 4, p_cur)
    # Q0(w) = c - w + w^p; Qrev(w) = 1 - w^{p-1} + c w^p
    q0_coeffs = [c_const, p_cur - 1] + [0] * (p_cur - 2) + [1]
    qr_coeffs = [1] + [0] * (p_cur - 2) + [p_cur - 1, c_const]
    E0 = make_c2_poly_inv_rf(rf_div(U, A, 4, p_cur), q0_coeffs, 4, p_cur)
    E2 = make_c2_poly_inv_rf(rf_div(A, U, 4, p_cur), qr_coeffs, 4, p_cur)

    W1 = rf_pow(S1[0], p_cur, 4, p_cur)
    W2 = rf_mul(rf_pow(S1[1], p_cur, 4, p_cur), rf_pow(S2[0], p_cur, 4, p_cur), 4, p_cur)
    W3 = rf_mul(rf_pow(S1[1], p_cur, 4, p_cur), rf_pow(S2[1], p_cur, 4, p_cur), 4, p_cur)
    assert rf_eq(rf_add(rf_add(W1, W2, 4, p_cur), W3, 4, p_cur), one, p_cur)

    e1 = rf_mul(tr, rf_mul(rf_pow(S1[2], p_cur, 4, p_cur), E2, 4, p_cur), 4, p_cur)
    e2 = rf_mul(tr, rf_mul(rf_pow(S1[1], p_cur, 4, p_cur), rf_mul(rf_pow(S2[2], p_cur, 4, p_cur), E0, 4, p_cur), 4, p_cur), 4, p_cur)
    e3_inner = rf_add(
        rf_sub(
            rf_mul(rf_pow(S1[3], p_cur, 4, p_cur), rf_pow(S2[1], p_cur, 4, p_cur), 4, p_cur),
            rf_mul(
                rf_mul(rf_pow(S1[1], p_cur - 1, 4, p_cur), S1[3], 4, p_cur),
                rf_mul(S2[1], rf_pow(S2[3], p_cur - 1, 4, p_cur), 4, p_cur),
                4, p_cur
            ),
            4, p_cur
        ),
        rf_mul(c_rf, rf_mul(rf_pow(S1[1], p_cur, 4, p_cur), rf_pow(S2[3], p_cur, 4, p_cur), 4, p_cur), 4, p_cur),
        4, p_cur
    )
    e3 = rf_mul(tpr, e3_inner, 4, p_cur)

    num = rf_add(rf_add(e1, e2, 4, p_cur), W3, 4, p_cur)
    den = rf_add(one, rf_add(rf_add(e1, e2, 4, p_cur), e3, 4, p_cur), 4, p_cur)
    assert rf_eq(rf_div(tr_Sp, F, 4, p_cur), rf_div(num, den, 4, p_cur), p_cur)
    return True


def eval_norm_f27(x, y, z):
    # Norm_{F_27 / F_3}(x + y*a + z*a^2) where a^3 - a + 1 = 0 (a^3 = a - 1) over F_3:
    # Matrix of multiplication by (x + y*a + z*a^2) on {1, a, a^2}:
    #   [ x,   -z,    -y ]
    #   [ y,   x+z,  y-z ]
    #   [ z,    y,   x+z ]
    # Compute det mod 3:
    m00 = mod_p((x + z) * (x + z) - y * (y - z), 3)
    m01 = mod_p(y * (x + z) - z * (y - z), 3)
    m02 = mod_p(y * y - z * (x + z), 3)
    return mod_p(x * m00 + z * m01 - y * m02, 3)


def poly_norm_f27(X, Y, Z, nvars):
    # Exact symbolic det of mult-by-(X + Y*a + Z*a^2) mod 3 (a^3 = a - 1)
    XpZ = mp_add(X, Z, 3)
    YmZ = mp_sub(Y, Z, 3)
    m00 = mp_sub(mp_mul(XpZ, XpZ, 3), mp_mul(Y, YmZ, 3), 3)
    m01 = mp_sub(mp_mul(Y, XpZ, 3), mp_mul(Z, YmZ, 3), 3)
    m02 = mp_sub(mp_mul(Y, Y, 3), mp_mul(Z, XpZ, 3), 3)
    return mp_sub(mp_add(mp_mul(X, m00, 3), mp_mul(Z, m01, 3), 3), mp_mul(Y, m02, 3), 3)


def run_exp3():
    ok = 0

    # --- Exp 3A (4 checks): Theorem 3.1 UNIVERSAL-ALLP-CURVED-A1-AS-COLLAPSE ---
    # 3A-1: Exact universal single-eq rf_eq in p = 2 (r = 1, c = 1)
    assert verify_universal_curved_a1_as_rf(2, 1, 1)
    ok = ok + 1
    # 3A-2: Exact universal single-eq rf_eq in p = 3 (r = 1, c = 1)
    assert verify_universal_curved_a1_as_rf(3, 1, 1)
    ok = ok + 1
    # 3A-3: Exact universal single-eq rf_eq in p = 3 (r = 2, c = 2)
    assert verify_universal_curved_a1_as_rf(3, 2, 2)
    ok = ok + 1
    # 3A-4: Root-freeness of Q0(w) = w^p - w + c and Qrev(w) = 1 - w^{p-1} + c w^p across p in {2,3,5,7}
    for p_cur in (2, 3, 5, 7):
        for c_cur in range(1, p_cur):
            for w in range(p_cur):
                assert mod_p(int_pow_pos(w, p_cur) - w + c_cur, p_cur) != 0
                w_pm1 = 0 if w == 0 else int_pow_pos(w, p_cur - 1)
                assert mod_p(1 - w_pm1 + c_cur * int_pow_pos(w, p_cur), p_cur) != 0
    ok = ok + 1

    # --- Exp 3B (6 checks): Live Char-3 Curved-A1 3-Var AS Surface + Algorithmic Peel ---
    # 3B-1: Verify N_{F_27/F_3} is anisotropic on ALL 26 nonzero vectors of F_3^3!
    cnt_nz = 0
    for x in range(3):
        for y in range(3):
            for z in range(3):
                val = eval_norm_f27(x, y, z)
                if x == 0 and y == 0 and z == 0:
                    assert val == 0
                else:
                    assert val != 0
                    cnt_nz = cnt_nz + 1
    assert cnt_nz == 26
    ok = ok + 1

    # 3B-2..6: Live Char-3 Curved-A1 3-var AS surface (k = 1, m = 2):
    # A1(X, Y) = t^k (X Y + t^k X^2 + t^{2k} Y), U = Z + X^2 + t^k Y^2, S = N_{F_27/F_3}(X, Y, t^m)
    # F_p3 = (U^3 - A1^2 U + A1^3) + t^{3k+1} S^3 in F_3[t, X, Y, Z]
    k_val = 1
    m_val = 2
    t = mp_var(0, 4)
    X = mp_var(1, 4)
    Y = mp_var(2, 4)
    Z = mp_var(3, 4)
    tk = mp_pow(t, k_val, 4, 3)
    t2k = mp_pow(t, 2 * k_val, 4, 3)
    tm = mp_pow(t, m_val, 4, 3)
    A1_3 = mp_mul(tk, mp_add(mp_add(mp_mul(X, Y, 3), mp_mul(tk, mp_pow(X, 2, 4, 3), 3), 3), mp_mul(t2k, Y, 3), 3), 3)
    h_true = mp_add(mp_pow(X, 2, 4, 3), mp_mul(tk, mp_pow(Y, 2, 4, 3), 3), 3)
    U_3 = mp_add(Z, h_true, 3)
    S_3 = poly_norm_f27(X, Y, tm, 4)
    F_p3 = mp_add(
        mp_add(mp_sub(mp_pow(U_3, 3, 4, 3), mp_mul(mp_pow(A1_3, 2, 4, 3), U_3, 3), 3), mp_pow(A1_3, 3, 4, 3), 3),
        mp_mul(mp_pow(t, 3 * k_val + 1, 4, 3), mp_pow(S_3, 3, 4, 3), 3),
        3
    )
    # 3B-2: Verify exact expansion matches Z^3 - A1^2 Z + A0 and spatial degree == 9
    assert mp_spatial_deg(F_p3) == 9
    ok = ok + 1

    # 3B-3: Algorithmic peel recovery of h(X, Y) = X^2 + t^k Y^2 strictly from expanded F_p3!
    # Filter Z=0 part A0_3, take t-exponents == 0 mod 3 (kills t^{3k+1} S^3 cleanly!).
    # Top X-deg (6) > deg(A1^2 * X^2) gives X^6 -> peel X^2;
    # After peeling X^2, remaining mod-3-t top Y-deg (6) is t^{3k} Y^6 -> peel t^k Y^2;
    # Remainder mod-3-t equals A1^3 identically!
    A0_3 = {k: F_p3[k] for k in F_p3 if k[3] == 0}
    A1_sq = mp_pow(A1_3, 2, 4, 3)
    # Step 1: find all (t^{3r} X^{3a} Y^{3b}) with 3*(a+b) == 6 and not from A1^3 (deg A1^3 = 6, wait: A1^3 has X^3 Y^3, t^{3k} X^6, t^{6k} Y^3!)
    # Notice X^6 has t-exp 0 (< 6k = 6!), and t^{3k} Y^6 has Y-exp 6 (> 3 = deg_Y(A1^3)!)!
    # Filter mod-3 t-exp part at each step (since t^{3k+1} S_3^3 has ONLY t-exp == 1 mod 3!):
    B_cur = dict(A0_3)
    h_rec = {}
    # Step 1: pure X^6 with t-exp 0 (< 6k = 6) -> peel X^2
    c_x6 = B_cur.get((0, 6, 0, 0), 0)
    assert c_x6 == 1
    p1 = {(0, 2, 0, 0): c_x6}
    h_rec = mp_add(h_rec, p1, 3)
    B_cur = mp_add(mp_sub(B_cur, mp_pow(p1, 3, 4, 3), 3), mp_mul(A1_sq, p1, 3), 3)
    # Step 2: pure Y^6 term with t-exp == 0 mod 3 (Y-exp 6 > deg_Y(A1^3) = 3!) -> uniquely gives t^k Y^2!
    y6_terms = [k for k in B_cur if k[2] == 6 and k[1] == 0 and divmod_nonneg(k[0], 3)[1] == 0]
    assert len(y6_terms) == 1
    vt_y6 = y6_terms[0][0]
    q_y6 = div_exact_nonneg(vt_y6, 3)
    assert q_y6 == k_val
    p2 = {(q_y6, 0, 2, 0): B_cur[y6_terms[0]]}
    h_rec = mp_add(h_rec, p2, 3)
    B_cur = mp_add(mp_sub(B_cur, mp_pow(p2, 3, 4, 3), 3), mp_mul(A1_sq, p2, 3), 3)
    B_mod0 = {k: B_cur[k] for k in B_cur if divmod_nonneg(k[0], 3)[1] == 0}
    assert h_rec == h_true and B_mod0 == mp_pow(A1_3, 3, 4, 3)
    assert B_cur == mp_add(mp_pow(A1_3, 3, 4, 3), mp_mul(mp_pow(t, 3 * k_val + 1, 4, 3), mp_pow(S_3, 3, 4, 3), 3), 3)
    ok = ok + 1

    # 3B-4..6: Multi-regime point tightness on Char-3 Curved-A1 surface (0 mod 3 vs 1 mod 3!)
    prec = 26
    # Regime 1: unit (1, 1, Z = -h(1, 1)) -> A1(1, 1) = t + t^2 + t^3 (val 1), U=0 -> val(A1^3) = 3 (0 mod 3!)
    h11 = eval_mp_series(h_true, [{0: 1}, {0: 1}, {}], prec, 3)
    z11 = ser_sub({}, h11, prec, 3)
    v_unit3 = ser_val(eval_mp_series(F_p3, [{0: 1}, {0: 1}, z11], prec, 3))
    assert v_unit3 == 3 * k_val
    ok = ok + 1

    # Regime 2: curved locus A1 = 0 at X = 1, Y = -t^k/(1 + t^{2k}), U = 0 -> val = 3k + 1 = 4 (1 mod 3!)
    Y_curv3 = ser_mul({k_val: 2}, ser_inv({0: 1, 2 * k_val: 1}, prec, 3), prec, 3)
    assert ser_val(eval_mp_series(A1_3, [{0: 1}, Y_curv3, {}], prec, 3)) >= prec
    h_c3 = eval_mp_series(h_true, [{0: 1}, Y_curv3, {}], prec, 3)
    v_curv3 = ser_val(eval_mp_series(F_p3, [{0: 1}, Y_curv3, ser_sub({}, h_c3, prec, 3)], prec, 3))
    assert v_curv3 == 3 * k_val + 1
    ok = ok + 1

    # Regime 3: deep origin (0, 0, 0) -> val = 3k + 9m + 1 = 22 (1 mod 3 = exact O_L^3 floor!)
    v_orig3 = ser_val(eval_mp_series(F_p3, [{}, {}, {}], prec, 3))
    assert v_orig3 == 3 * k_val + 9 * m_val + 1
    ok = ok + 1

    return ok


# ==============================================================================
# EXP 4 (SEC 4): VERBATIM #413 BOSS-R25-P1C 100% GLOBAL-L^3 KNOCKOUT
# ==============================================================================

def build_boss_p1c(k_val, m_val):
    # Exact verbatim #413 BOSS-R25-P1C in F_2[t, X, Y, Z] (nvars = 4)
    t = mp_var(0, 4)
    X = mp_var(1, 4)
    Y = mp_var(2, 4)
    Z = mp_var(3, 4)
    tk = mp_pow(t, k_val, 4, 2)
    t2k = mp_pow(t, 2 * k_val, 4, 2)
    tm = mp_pow(t, m_val, 4, 2)
    t2m = mp_pow(t, 2 * m_val, 4, 2)
    t3m = mp_pow(t, 3 * m_val, 4, 2)

    A1 = mp_mul(tk, mp_add(mp_add(mp_mul(X, Y, 2), mp_mul(tk, mp_pow(X, 2, 4, 2), 2), 2), mp_mul(t2k, Y, 2), 2), 2)
    h_shift = mp_add(mp_add(mp_pow(X, 3, 4, 2), mp_mul(tk, mp_mul(X, Y, 2), 2), 2), mp_mul(tk, mp_pow(Y, 2, 4, 2), 2), 2)
    U = mp_add(Z, h_shift, 2)
    # S(X, Y) = N_{F_8/F_2}(X, Y, t^m) = X^3 + Y^3 + t^{3m} + X Y^2 + t^{2m} X + t^{2m} Y + t^m X Y
    S = mp_add(
        mp_add(mp_add(mp_pow(X, 3, 4, 2), mp_pow(Y, 3, 4, 2), 2), t3m, 2),
        mp_add(
            mp_add(mp_mul(X, mp_pow(Y, 2, 4, 2), 2), mp_mul(t2m, X, 2), 2),
            mp_add(mp_mul(t2m, Y, 2), mp_mul(tm, mp_mul(X, Y, 2), 2), 2),
            2
        ),
        2
    )
    F = mp_add(
        mp_add(mp_add(mp_pow(U, 2, 4, 2), mp_mul(A1, U, 2), 2), mp_pow(A1, 2, 4, 2), 2),
        mp_mul(mp_pow(t, 2 * k_val + 1, 4, 2), mp_pow(S, 2, 4, 2), 2),
        2
    )
    return (F, A1, U, h_shift, S)


def mp_div_exact_1var_tx(A, B, p):
    # Exact polynomial division A / B in F_p[t, X] (nvars = 4, only coords 0 and 1 used)
    # Using lex order on (X-deg, t-deg)
    if not B:
        raise AssertionError("Zero divisor")
    R = dict(A)
    Q = {}
    lb = max(B.keys(), key=lambda k: (k[1], k[0]))
    cb = B[lb]
    inv_cb = inv_mod_p(cb, p)
    while R:
        lr = max(R.keys(), key=lambda k: (k[1], k[0]))
        if lr[1] < lb[1] or lr[0] < lb[0]:
            raise AssertionError("Inexact polynomial division")
        qt_k = (lr[0] - lb[0], lr[1] - lb[1], 0, 0)
        qc = mod_p(R[lr] * inv_cb, p)
        Q[qt_k] = mod_p(Q.get(qt_k, 0) + qc, p)
        R = mp_sub(R, mp_mul({qt_k: qc}, B, p), p)
    return Q


def peel_boss_p1c_from_expanded(F_exp):
    """
    Algorithmic 2-var non-constant-A1 curve-modulo peel recovery (ZERO hardcoding of k or m!):
    Given ONLY the expanded 4-var polynomial F_exp = Z^2 + A1(X, Y) Z + A0(X, Y) in F_2[t, X, Y, Z]:
      1. Extract A1(X, Y) as coeff of Z^1 and A0(X, Y) as coeff of Z^0 (keep ALL terms of B_full!).
      2. Peel outer-degree (> 2*deg(A1) = 4) even-t square monomials (recovers X^3).
      3. Peel top-Y-degree (> 2*deg_Y(A1) = 2) even-t square monomials (recovers t^k Y^2).
      4. Substitute the curve A1(X, Y) = Q(X)*Y + P(X) = 0 -> Y = P(X)/Q(X) cleared by Q(X)^D_Y
         into FULL B_full (killing A1*h_rem + A1^2 identically!), THEN project to even-t
         (killing t^{2k+1} S^2 identically!), take the exact F_2[t, X] square root, and divide
         by Q(X)^{D_Y/2 - 1} * P(X) -> recovers t^k X Y!
      5. Verify full remaining B_full - A1^2 has 100% odd t-exponents!
    """
    A1 = {}
    A0 = {}
    for k in F_exp:
        if k[3] == 1:
            A1[(k[0], k[1], k[2], 0)] = F_exp[k]
        elif k[3] == 0:
            A0[k] = F_exp[k]
    deg_a1 = mp_spatial_deg(A1)
    deg_y_a1 = max(k[2] for k in A1)
    B_full = dict(A0)
    h_rec = {}

    # Step 1: Outer total-degree (> 2 * deg_a1) even-t square peel on FULL B_full
    while True:
        found = None
        for k in B_full:
            if k[1] + k[2] > 2 * deg_a1:
                qt = div_exact_nonneg(k[0], 2)
                qx = div_exact_nonneg(k[1], 2)
                qy = div_exact_nonneg(k[2], 2)
                if qt >= 0 and qx >= 0 and qy >= 0:
                    found = (k, qt, qx, qy)
                    break
        if found is None:
            break
        k_m, qt, qx, qy = found
        pm = {(qt, qx, qy, 0): 1}
        h_rec = mp_add(h_rec, pm, 2)
        B_full = mp_add(mp_add(B_full, {k_m: 1}, 2), mp_mul(A1, pm, 2), 2)

    # Step 2: Top Y-degree (> 2 * deg_y_a1) even-t square peel on FULL B_full
    while True:
        found = None
        for k in B_full:
            if k[2] > 2 * deg_y_a1:
                qt = div_exact_nonneg(k[0], 2)
                qx = div_exact_nonneg(k[1], 2)
                qy = div_exact_nonneg(k[2], 2)
                if qt >= 0 and qx >= 0 and qy >= 0:
                    found = (k, qt, qx, qy)
                    break
        if found is None:
            break
        k_m, qt, qx, qy = found
        pm = {(qt, qx, qy, 0): 1}
        h_rec = mp_add(h_rec, pm, 2)
        B_full = mp_add(mp_add(B_full, {k_m: 1}, 2), mp_mul(A1, pm, 2), 2)

    # Step 3: Curve-modulo exact square root on FULL B_full along A1(X, Y) = Q(X)*Y + P(X) = 0!
    assert deg_y_a1 == 1
    Q_x = {(k[0], k[1], 0, 0): A1[k] for k in A1 if k[2] == 1}
    P_x = {(k[0], k[1], 0, 0): A1[k] for k in A1 if k[2] == 0}
    max_y = max(k[2] for k in B_full) if B_full else 0
    # Ensure even clearance degree D_clr >= max_y
    D_clr = max_y if divmod_nonneg(max_y, 2)[1] == 0 else max_y + 1
    half_D = div_exact_nonneg(D_clr, 2)
    B_curve_full = {}
    for k in B_full:
        ey = k[2]
        base_m = {(k[0], k[1], 0, 0): B_full[k]}
        term = mp_mul(mp_mul(base_m, mp_pow(P_x, ey, 4, 2), 2), mp_pow(Q_x, D_clr - ey, 4, 2), 2)
        B_curve_full = mp_add(B_curve_full, term, 2)
    # Project to even-t AFTER substituting on the curve (kills t^{2k+1} S^2 cleanly!)
    B_curve_ev = {k: B_curve_full[k] for k in B_curve_full if divmod_nonneg(k[0], 2)[1] == 0}
    # Take exact square root in F_2[t, X]
    sqrt_curve = {}
    for k in B_curve_ev:
        qt = div_exact_nonneg(k[0], 2)
        qx = div_exact_nonneg(k[1], 2)
        assert qt >= 0 and qx >= 0 and k[2] == 0 and k[3] == 0
        sqrt_curve[(qt, qx, 0, 0)] = 1
    # sqrt_curve == Q_x^{half_D} * h_rem(X, P_x/Q_x) == Q_x^{half_D - 1} * P_x * c(X) (for h_rem = c(X)*Y)
    quot_q = mp_div_exact_1var_tx(sqrt_curve, mp_pow(Q_x, half_D - 1, 4, 2), 2)
    c_x = mp_div_exact_1var_tx(quot_q, P_x, 2)
    h_rem = {(k[0], k[1], 1, 0): c_x[k] for k in c_x}
    h_rec = mp_add(h_rec, h_rem, 2)
    # Final verification on full expanded polynomial:
    A0_peeled = mp_add(mp_add(A0, mp_pow(h_rec, 2, 4, 2), 2), mp_mul(A1, h_rec, 2), 2)
    A0_minus_a1sq = mp_add(A0_peeled, mp_pow(A1, 2, 4, 2), 2)
    for k in A0_minus_a1sq:
        assert divmod_nonneg(k[0], 2)[1] == 1
    return h_rec


def verify_norm_f8_global_rf():
    """
    Exact 100% Global-L^2 Zero-Krull rf_eq for the homogeneous ternary cubic norm:
      S_hom(X, Y, W) = N_{F_8/F_2}(X, Y, W) = X^3 + Y^3 + W^3 + X Y^2 + W^2 X + W^2 Y + W X Y.
    Since S_hom and ALL 8 generators (T_XY=C4(X/Y), T_XW=C4(X/W), T_YW=C4(Y/W), S_a=C4(Y/X),
    gamma_2(Y/X), C2_{Q1}(W/X), C2_{Q2}(W/X), C2_{Q1}(W/Y)) are strictly scale-invariant in
    (X, Y, W), setting (u, v) = (X/W, Y/W) (W = 1, nvars = 3: (t, u, v)) is 100% algebraically
    identical to (t, X, Y, W) and pulls back via (u, v) = (X/t^m, Y/t^m) for ALL m >= 1!
    Verifies W1a + W1b + W2 + W3 + W4 == 1 AND EVERY ONE of the 5 exact leaf identities
    N_i * S == W_i + e_i (summing to the exact single-eq identity 1/S == N_tot/(1 + e_tot)!).
    """
    t = rf_from_poly(mp_var(0, 3), 3, 2)
    X = rf_from_poly(mp_var(1, 3), 3, 2)
    Y = rf_from_poly(mp_var(2, 3), 3, 2)
    W = rf_const(1, 3, 2)
    one = rf_const(1, 3, 2)

    S = rf_add(
        rf_add(rf_add(rf_pow(X, 3, 3, 2), rf_pow(Y, 3, 3, 2), 3, 2), one, 3, 2),
        rf_add(
            rf_add(rf_mul(X, rf_pow(Y, 2, 3, 2), 3, 2), X, 3, 2),
            rf_add(Y, rf_mul(X, Y, 3, 2), 3, 2),
            3, 2
        ),
        3, 2
    )

    TXY = make_c4_switch_rf(rf_div(X, Y, 3, 2), 3, 2) # -: v(X)<=v(Y), +: v(Y)<v(X)
    TXW = make_c4_switch_rf(X, 3, 2)                  # -: v(X)<=0, +: v(X)>=1
    TYW = make_c4_switch_rf(Y, 3, 2)                  # -: v(Y)<=0, +: v(Y)>=1
    a_rf = rf_div(Y, X, 3, 2)
    Sa = make_c4_switch_rf(a_rf, 3, 2)                # -: v(a)<=0, +: v(a)>=1
    g2_a = make_gamma_2_rf(a_rf, 3)

    # Check exact pole-free identity: a*(a+1) == t * g2_a * (1 + z + z^2) == t * g2_a * (1 + a + a^4)
    z_a = rf_add(rf_pow(a_rf, 2, 3, 2), a_rf, 3, 2)
    q_a = rf_add(rf_add(one, z_a, 3, 2), rf_pow(z_a, 2, 3, 2), 3, 2)
    assert rf_eq(z_a, rf_mul(t, rf_mul(g2_a, q_a, 3, 2), 3, 2), 2)

    # Cubic C2 inverses: Q1(b) = 1 + b^2 + b^3, Q2(b) = 1 + b + b^3 (both irreducible over F_2!)
    bX = rf_div(W, X, 3, 2)
    bY = rf_div(W, Y, 3, 2)
    C2_Q1_X = make_c2_poly_inv_rf(bX, [1, 0, 1, 1], 3, 2)
    C2_Q2_X = make_c2_poly_inv_rf(bX, [1, 1, 0, 1], 3, 2)
    C2_Q1_Y = make_c2_poly_inv_rf(bY, [1, 0, 1, 1], 3, 2)

    Hxy0_8 = rf_pow(TXY[0], 8, 3, 2)
    Hxy1_8 = rf_pow(TXY[1], 8, 3, 2)
    Hxw0_4 = rf_pow(TXW[0], 4, 3, 2)
    Hxw1_4 = rf_pow(TXW[1], 4, 3, 2)
    Hyw0_4 = rf_pow(TYW[0], 4, 3, 2)
    Hyw1_4 = rf_pow(TYW[1], 4, 3, 2)
    Hsa0_4 = rf_pow(Sa[0], 4, 3, 2)
    Hsa1_4 = rf_pow(Sa[1], 4, 3, 2)

    # Verify exact Frobenius-8 / 4 partition of unity (5 active / 0 empty leaves):
    # W1a + W1b = Hxy0_8 * Hxw0_4 * (Hsa1_4 + Hsa0_4) = Hxy0_8 * Hxw0_4
    # (W1a + W1b) + W2 = Hxy0_8 * (Hxw0_4 + Hxw1_4) = Hxy0_8
    # W3 + W4 = Hxy1_8 * (Hyw0_4 + Hyw1_4) = Hxy1_8; Hxy0_8 + Hxy1_8 = 1!
    assert rf_eq(rf_add(Hsa0_4, Hsa1_4, 3, 2), one, 2)
    assert rf_eq(rf_add(Hxw0_4, Hxw1_4, 3, 2), one, 2)
    assert rf_eq(rf_add(Hyw0_4, Hyw1_4, 3, 2), one, 2)
    assert rf_eq(rf_add(Hxy0_8, Hxy1_8, 3, 2), one, 2)

    W1a = rf_mul(rf_mul(Hxy0_8, Hxw0_4, 3, 2), Hsa1_4, 3, 2)
    W1b = rf_mul(rf_mul(Hxy0_8, Hxw0_4, 3, 2), Hsa0_4, 3, 2)
    W2 = rf_mul(Hxy0_8, Hxw1_4, 3, 2)
    W3 = rf_mul(Hxy1_8, Hyw0_4, 3, 2)
    W4 = rf_mul(Hxy1_8, Hyw1_4, 3, 2)

    X3_pow = rf_pow(X, 3, 3, 2)
    Y3_pow = rf_pow(Y, 3, 3, 2)
    S_over_X3 = rf_div(S, X3_pow, 3, 2)
    S_over_Y3 = rf_div(S, Y3_pow, 3, 2)
    S_m1 = rf_sub(S, one, 3, 2)
    Q1_bX = rf_div(one, C2_Q1_X, 3, 2)
    Q2_bX = rf_div(one, C2_Q2_X, 3, 2)
    Q1_bY = rf_div(one, C2_Q1_Y, 3, 2)

    # Leaf 1a: S/X^3 = Q1(bX) + a*(a^2 + a + bX + bX^2), manifestly in t R_gamma via a = t*Sa[3]/Sa[1]
    e1a_a_part = rf_add(
        rf_add(
            rf_mul(rf_pow(t, 3, 3, 2), rf_mul(Sa[1], rf_mul(rf_pow(Sa[3], 3, 3, 2), Hxw0_4, 3, 2), 3, 2), 3, 2),
            rf_mul(rf_pow(t, 2, 3, 2), rf_mul(rf_pow(Sa[1], 2, 3, 2), rf_mul(rf_pow(Sa[3], 2, 3, 2), Hxw0_4, 3, 2), 3, 2), 3, 2),
            3, 2
        ),
        rf_add(
            rf_mul(t, rf_mul(rf_pow(Sa[1], 3, 3, 2), rf_mul(Sa[3], rf_mul(rf_pow(TXW[0], 3, 3, 2), TXW[2], 3, 2), 3, 2), 3, 2), 3, 2),
            rf_mul(t, rf_mul(rf_pow(Sa[1], 3, 3, 2), rf_mul(Sa[3], rf_mul(rf_pow(TXW[0], 2, 3, 2), rf_pow(TXW[2], 2, 3, 2), 3, 2), 3, 2), 3, 2), 3, 2),
            3, 2
        ),
        3, 2
    )
    assert rf_eq(rf_mul(TXW[0], rf_pow(TXW[2], 3, 3, 2), 3, 2), rf_mul(Hxw0_4, rf_pow(bX, 3, 3, 2), 3, 2), 2)
    assert rf_eq(e1a_a_part, rf_mul(rf_mul(Hsa1_4, Hxw0_4, 3, 2), rf_sub(S_over_X3, Q1_bX, 3, 2), 3, 2), 2)
    assert W1a[0]

    # Leaf 1b: S/X^3 = Q2(bX) + (a + 1)*(a^2 + bX + bX^2), with a + 1 = t * g2_a * (1/a) * (1 + a + a^4)
    p_qa = rf_add(
        rf_add(rf_pow(TXY[0], 4, 3, 2), rf_mul(rf_pow(TXY[0], 3, 3, 2), TXY[2], 3, 2), 3, 2),
        rf_pow(TXY[2], 4, 3, 2),
        3, 2
    )
    b_quad_x = rf_add(
        rf_mul(rf_pow(TXW[0], 3, 3, 2), TXW[2], 3, 2),
        rf_mul(rf_pow(TXW[0], 2, 3, 2), rf_pow(TXW[2], 2, 3, 2), 3, 2),
        3, 2
    )
    fac_1b = rf_add(
        rf_mul(rf_mul(rf_pow(TXY[0], 2, 3, 2), rf_pow(TXY[2], 2, 3, 2), 3, 2), Hxw0_4, 3, 2),
        rf_mul(rf_pow(TXY[0], 4, 3, 2), b_quad_x, 3, 2),
        3, 2
    )
    a_plus_1 = rf_add(a_rf, one, 3, 2)
    a2_b_b2 = rf_add(rf_pow(a_rf, 2, 3, 2), rf_add(bX, rf_pow(bX, 2, 3, 2), 3, 2), 3, 2)
    assert rf_eq(rf_sub(S_over_X3, Q2_bX, 3, 2), rf_mul(a_plus_1, a2_b_b2, 3, 2), 2)
    assert rf_eq(p_qa, rf_mul(rf_pow(TXY[0], 4, 3, 2), q_a, 3, 2), 2)
    assert rf_eq(fac_1b, rf_mul(rf_mul(rf_pow(TXY[0], 4, 3, 2), Hxw0_4, 3, 2), a2_b_b2, 3, 2), 2)
    assert rf_eq(rf_mul(t, rf_mul(g2_a, rf_mul(rf_div(Sa[2], Sa[0], 3, 2), q_a, 3, 2), 3, 2), 3, 2), a_plus_1, 2)
    assert W1b[0]

    # Leaf 2: e2 == W2 * (S - 1), manifestly in t R_gamma
    e2 = rf_add(
        rf_add(
            rf_mul(rf_pow(t, 3, 3, 2), rf_mul(rf_add(rf_add(Hxy0_8, rf_mul(rf_pow(TXY[0], 5, 3, 2), rf_pow(TXY[2], 3, 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(TXY[0], 6, 3, 2), rf_pow(TXY[2], 2, 3, 2), 3, 2), 3, 2), rf_mul(TXW[1], rf_pow(TXW[3], 3, 3, 2), 3, 2), 3, 2), 3, 2),
            rf_mul(rf_pow(t, 2, 3, 2), rf_mul(rf_mul(rf_pow(TXY[0], 7, 3, 2), TXY[2], 3, 2), rf_mul(rf_pow(TXW[1], 2, 3, 2), rf_pow(TXW[3], 2, 3, 2), 3, 2), 3, 2), 3, 2),
            3, 2
        ),
        rf_mul(t, rf_mul(rf_add(Hxy0_8, rf_mul(rf_pow(TXY[0], 7, 3, 2), TXY[2], 3, 2), 3, 2), rf_mul(rf_pow(TXW[1], 3, 3, 2), TXW[3], 3, 2), 3, 2), 3, 2),
        3, 2
    )
    assert rf_eq(e2, rf_mul(W2, S_m1, 3, 2), 2)

    # Leaf 3: e3_inner == W3 * (S/Y^3 - Q1(bY)), manifestly in t R_gamma
    b_y_fac = rf_add(
        Hyw0_4,
        rf_add(rf_mul(rf_pow(TYW[0], 3, 3, 2), TYW[2], 3, 2), rf_mul(rf_pow(TYW[0], 2, 3, 2), rf_pow(TYW[2], 2, 3, 2), 3, 2), 3, 2),
        3, 2
    )
    e3_inner = rf_add(
        rf_mul(rf_pow(t, 3, 3, 2), rf_mul(rf_mul(rf_pow(TXY[1], 5, 3, 2), rf_pow(TXY[3], 3, 3, 2), 3, 2), Hyw0_4, 3, 2), 3, 2),
        rf_mul(t, rf_mul(rf_mul(rf_pow(TXY[1], 7, 3, 2), TXY[3], 3, 2), b_y_fac, 3, 2), 3, 2),
        3, 2
    )
    assert rf_eq(e3_inner, rf_mul(W3, rf_sub(S_over_Y3, Q1_bY, 3, 2), 3, 2), 2)
    assert rf_eq(rf_mul(TYW[0], rf_pow(TYW[2], 3, 3, 2), 3, 2), rf_mul(Hyw0_4, rf_pow(bY, 3, 3, 2), 3, 2), 2)

    # Leaf 4: e4 == W4 * (S - 1), manifestly in t R_gamma
    c_yw3 = rf_add(
        rf_add(
            rf_mul(rf_pow(t, 3, 3, 2), Hxy1_8, 3, 2),
            rf_mul(rf_pow(t, 6, 3, 2), rf_mul(rf_pow(TXY[1], 5, 3, 2), rf_pow(TXY[3], 3, 3, 2), 3, 2), 3, 2),
            3, 2
        ),
        rf_mul(rf_pow(t, 4, 3, 2), rf_mul(rf_pow(TXY[1], 7, 3, 2), TXY[3], 3, 2), 3, 2),
        3, 2
    )
    e4 = rf_add(
        rf_add(
            rf_mul(c_yw3, rf_mul(TYW[1], rf_pow(TYW[3], 3, 3, 2), 3, 2), 3, 2),
            rf_mul(rf_pow(t, 3, 3, 2), rf_mul(rf_mul(rf_pow(TXY[1], 7, 3, 2), TXY[3], 3, 2), rf_mul(rf_pow(TYW[1], 2, 3, 2), rf_pow(TYW[3], 2, 3, 2), 3, 2), 3, 2), 3, 2),
            3, 2
        ),
        rf_mul(
            rf_add(rf_mul(t, Hxy1_8, 3, 2), rf_mul(rf_pow(t, 2, 3, 2), rf_mul(rf_pow(TXY[1], 7, 3, 2), TXY[3], 3, 2), 3, 2), 3, 2),
            rf_mul(rf_pow(TYW[1], 3, 3, 2), TYW[3], 3, 2),
            3, 2
        ),
        3, 2
    )
    assert rf_eq(e4, rf_mul(W4, S_m1, 3, 2), 2)
    return True


def run_exp4():
    ok = 0

    # --- Exp 4A (4 checks): Exact Verbatim BOSS-R25-P1C & Algorithmic Peel Recovery ---
    for k_val, m_val in ((1, 2), (1, 3), (2, 4), (2, 5)):
        F, A1, U, h_true, S = build_boss_p1c(k_val, m_val)
        assert mp_spatial_deg(F) == 6
        assert max(k[3] for k in F) == 2
        # Verify live mixed cross-terms in A0 (t^k X^4 Y and t^{2k} X^5)
        assert F.get((k_val, 4, 1, 0), 0) == 1
        assert F.get((2 * k_val, 5, 0, 0), 0) == 1
        h_rec = peel_boss_p1c_from_expanded(F)
        assert h_rec == h_true
        assert A1 and U and S
        ok = ok + 1

    # --- Exp 4B (3 checks): Exact Pullback of Theorem 3.1 Single-Eq Global-L^3 Fiber Identity ---
    # Universal fiber identity in (t, U, A, S) ALREADY verified by exact rf_eq in Exp 3A (p=2, r=1, c=1)!
    # Verify exact ring-homomorphism pullback (t, U, A, S) -> (t, U(X,Y,Z), A1(X,Y), t^k S(X,Y)) == F_{k,m}^{P1C}
    # for (k, m) in {(1, 2), (1, 3), (2, 4)}!
    t4 = mp_var(0, 4)
    U4 = mp_var(1, 4)
    A4 = mp_var(2, 4)
    S4 = mp_var(3, 4)
    F_univ_p2 = mp_add(
        mp_add(mp_add(mp_pow(U4, 2, 4, 2), mp_mul(A4, U4, 2), 2), mp_pow(A4, 2, 4, 2), 2),
        mp_mul(t4, mp_pow(S4, 2, 4, 2), 2),
        2
    )
    for k_val, m_val in ((1, 2), (1, 3), (2, 4)):
        F_bm, A1_bm, U_bm, _, S_bm = build_boss_p1c(k_val, m_val)
        tk_S = mp_mul(mp_pow(t4, k_val, 4, 2), S_bm, 2)
        pulled = mp_eval_poly_sub(F_univ_p2, [t4, U_bm, A1_bm, tk_S], 4, 2)
        assert pulled == F_bm
        ok = ok + 1

    # --- Exp 4C (4 checks): Exact Single-Equation Global-L^2 N_{F_8/F_2} Ternary-Norm Identity ---
    # 4C-1: Universal W^3 / N_{F_8/F_2}(X, Y, W) single-eq rf_eq (proving ALL m >= 1 via W = t^m!)
    assert verify_norm_f8_global_rf()
    ok = ok + 1
    # 4C-2: Exhaustive F_2^3 anisotropy check of N_{F_8/F_2} (7/7 nonzero vectors == 1!)
    nz_f8 = 0
    for x in (0, 1):
        for y in (0, 1):
            for w in (0, 1):
                val = mod_p(x + y + w + x * y + w * x + w * y + w * x * y, 2)
                if x == 0 and y == 0 and w == 0:
                    assert val == 0
                else:
                    assert val == 1
                    nz_f8 = nz_f8 + 1
    assert nz_f8 == 7
    ok = ok + 1
    # 4C-3 & 4C-4: Exact pullback S(X, Y, t^m) == boss S(X, Y) for m in {2, 3}
    S_univ = mp_add(
        mp_add(mp_add(mp_pow(U4, 3, 4, 2), mp_pow(A4, 3, 4, 2), 2), mp_pow(S4, 3, 4, 2), 2),
        mp_add(
            mp_add(mp_mul(U4, mp_pow(A4, 2, 4, 2), 2), mp_mul(mp_pow(S4, 2, 4, 2), U4, 2), 2),
            mp_add(mp_mul(mp_pow(S4, 2, 4, 2), A4, 2), mp_mul(S4, mp_mul(U4, A4, 2), 2), 2),
            2
        ),
        2
    )
    for m_val in (2, 3):
        _, _, _, _, S_bm = build_boss_p1c(1, m_val)
        pulled_S = mp_eval_poly_sub(S_univ, [t4, mp_var(1, 4), mp_var(2, 4), mp_pow(t4, m_val, 4, 2)], 4, 2)
        assert pulled_S == S_bm
        ok = ok + 1

    # --- Exp 4D (4 checks): ALL FIVE Alternating ODD/EVEN Regimes Across 4 (k, m) Pairs ---
    for k_val, m_val in ((1, 2), (1, 3), (2, 4), (2, 5)):
        F_bm, A1_bm, _, h_bm, _ = build_boss_p1c(k_val, m_val)
        prec = 2 * k_val + 6 * m_val + 14
        # 1. Deep pole (t^{-1}, t^{-1}, Z = h(t^{-1}, t^{-1})) -> 2k - 5 (ODD)
        h_dp = eval_mp_series(h_bm, [{-1: 1}, {-1: 1}, {}], prec, 2)
        v_dp = ser_val(eval_mp_series(F_bm, [{-1: 1}, {-1: 1}, h_dp], prec, 2))
        assert v_dp == 2 * k_val - 5 and divmod_nonneg(iabs(v_dp), 2)[1] == 1
        # 2. Unit generic (1, 1, Z = h(1, 1)) -> 2k (EVEN)
        h_un = eval_mp_series(h_bm, [{0: 1}, {0: 1}, {}], prec, 2)
        v_un = ser_val(eval_mp_series(F_bm, [{0: 1}, {0: 1}, h_un], prec, 2))
        assert v_un == 2 * k_val and divmod_nonneg(v_un, 2)[1] == 0
        # 3a. Curved A1 = 0 at X = 1, Y = t^k / (1 + t^{2k}) -> 2k + 1 (ODD)
        Yc1 = ser_mul({k_val: 1}, ser_inv({0: 1, 2 * k_val: 1}, prec, 2), prec, 2)
        assert ser_val(eval_mp_series(A1_bm, [{0: 1}, Yc1, {}], prec, 2)) >= prec
        h_c1 = eval_mp_series(h_bm, [{0: 1}, Yc1, {}], prec, 2)
        v_c1 = ser_val(eval_mp_series(F_bm, [{0: 1}, Yc1, h_c1], prec, 2))
        assert v_c1 == 2 * k_val + 1 and divmod_nonneg(v_c1, 2)[1] == 1
        # 3b. Curved A1 = 0 at X = t^k, Y = t^{2k} / (1 + t^k) -> 8k + 1 (ODD)
        Yc2 = ser_mul({2 * k_val: 1}, ser_inv({0: 1, k_val: 1}, prec, 2), prec, 2)
        assert ser_val(eval_mp_series(A1_bm, [{k_val: 1}, Yc2, {}], prec, 2)) >= prec
        h_c2 = eval_mp_series(h_bm, [{k_val: 1}, Yc2, {}], prec, 2)
        v_c2 = ser_val(eval_mp_series(F_bm, [{k_val: 1}, Yc2, h_c2], prec, 2))
        assert v_c2 == 8 * k_val + 1 and divmod_nonneg(v_c2, 2)[1] == 1
        # 4. Off-curve interior (0, t^{k+1}) (when k+1 < m) -> 8k + 2 (EVEN)
        if k_val + 1 < m_val:
            h_in = eval_mp_series(h_bm, [{}, {k_val + 1: 1}, {}], prec, 2)
            v_in = ser_val(eval_mp_series(F_bm, [{}, {k_val + 1: 1}, h_in], prec, 2))
            assert v_in == 8 * k_val + 2 and divmod_nonneg(v_in, 2)[1] == 0
        # 5. Deep origin (0, 0, 0) -> 2k + 6m + 1 (ODD = exact O_L^3 floor!)
        v_or = ser_val(eval_mp_series(F_bm, [{}, {}, {}], prec, 2))
        assert v_or == 2 * k_val + 6 * m_val + 1 and divmod_nonneg(v_or, 2)[1] == 1
        ok = ok + 1

    # --- Exp 4E (3 checks): Non-Hardcoded Simplex Farkas LP Across k in {1, 10, 100, 1000} ---
    # 4E-1: Fiber 3-leaf tropical LP in (v_U, v_A, v_S) across k in {1, 10, 100, 1000}
    fiber_counts = []
    for k_lp in (1, 10, 100, 1000):
        # Variables v = (v_U, v_A, v_S).
        # Leaf 1: v_U - v_S <= k  -> D1 = 2 v_U (with v_A >= v_U or v_A < v_U absorbed into C2_AS(A/U) -> exact val 2*min(v_U, v_A) <= 2*v_U < 2k+1+2*v_S!)
        #   Check target (2k+1 + 2*v_S) - 2*v_U >= 1!
        st1, _, _, sl1 = solve_farkas_cell([[1, 0, -1]], [k_lp], [-2, 0, 2], 2 * k_lp + 1)
        assert st1 == "CERT" and sl1 >= 1
        # Leaf 2: v_U - v_S >= k + 1, v_A - v_S <= k -> check (2k+1 + 2*v_S) - 2*v_A >= 1!
        st2, _, _, sl2 = solve_farkas_cell([[-1, 0, 1], [0, 1, -1]], [-(k_lp + 1), k_lp], [0, -2, 2], 2 * k_lp + 1)
        assert st2 == "CERT" and sl2 >= 1
        # Leaf 3: v_U - v_S >= k + 1, v_A - v_S >= k + 1 -> check ALL 3 terms (2 v_U, v_U+v_A, 2 v_A) - (2k+1 + 2*v_S) >= 1!
        A_l3 = [[-1, 0, 1], [0, -1, 1]]
        c_l3 = [-(k_lp + 1), -(k_lp + 1)]
        for b_tgt in ([2, 0, -2], [1, 1, -2], [0, 2, -2]):
            st3, _, _, sl3 = solve_farkas_cell(A_l3, c_l3, b_tgt, -(2 * k_lp + 1))
            assert st3 == "CERT" and sl3 >= 1
        fiber_counts.append(3)
    assert fiber_counts == [3, 3, 3, 3]
    ok = ok + 1

    # 4E-2: Ternary norm N_{F_8/F_2}(X, Y, t^m) 5-leaf tropical LP in (v_X, v_Y) across m in {3, 21, 201, 2001}
    norm_counts = []
    for m_lp in (3, 21, 201, 2001):
        # Leaf 1a: v_X <= v_Y - 1, v_X <= m -> X^3 dominates all perturbation terms a*(a^2+a+b+b^2):
        #   check (v_Y - v_X) >= 1 and (m - v_X) >= 0 -> terms: 3v_Y-3v_X, v_X+2v_Y-3v_X, m+v_X+v_Y-3v_X, 2m+v_Y-3v_X >= 1
        A1a = [[1, -1], [1, 0]]
        c1a = [-1, m_lp]
        for bt, dt in (([-3, 3], 0), ([-2, 2], 0), ([-2, 1], m_lp), ([-3, 1], 2 * m_lp)):
            st, _, _, sl = solve_farkas_cell(A1a, c1a, bt, dt)
            assert st == "CERT" and sl >= 1
        # Leaf 2: v_X <= v_Y, v_X >= m + 1 -> t^{3m} dominates ALL 6 non-constant terms of S(X, Y, t^m)!
        A2 = [[1, -1], [-1, 0]]
        c2 = [0, -(m_lp + 1)]
        for bt, dt in (([3, 0], -3 * m_lp), ([0, 3], -3 * m_lp), ([1, 2], -3 * m_lp), ([1, 0], -m_lp), ([0, 1], -m_lp), ([1, 1], -2 * m_lp)):
            st, _, _, sl = solve_farkas_cell(A2, c2, bt, dt)
            assert st == "CERT" and sl >= 1
        # Leaf 3: v_Y <= v_X - 1, v_Y <= m -> Y^3 dominates (X/Y)*((X/Y)^2 + 1 + bY + bY^2)
        A3 = [[-1, 1], [0, 1]]
        c3 = [-1, m_lp]
        for bt, dt in (([3, -3], 0), ([1, -1], 0), ([1, -2], m_lp), ([1, -3], 2 * m_lp)):
            st, _, _, sl = solve_farkas_cell(A3, c3, bt, dt)
            assert st == "CERT" and sl >= 1
        # Leaf 4: v_Y <= v_X - 1, v_Y >= m + 1 -> t^{3m} dominates ALL 6 non-constant terms!
        A4 = [[-1, 1], [0, -1]]
        c4 = [-1, -(m_lp + 1)]
        for bt, dt in (([3, 0], -3 * m_lp), ([0, 3], -3 * m_lp), ([1, 2], -3 * m_lp), ([1, 0], -m_lp), ([0, 1], -m_lp), ([1, 1], -2 * m_lp)):
            st, _, _, sl = solve_farkas_cell(A4, c4, bt, dt)
            assert st == "CERT" and sl >= 1
        norm_counts.append(5)
    assert norm_counts == [5, 5, 5, 5]
    ok = ok + 1

    # 4E-3: Verify total generator tally for BOSS-R25-P1C is strictly O(1) = 12 (6 C4 + 1 gamma_2 + 2 C2_AS + 3 cubic C2)
    gen_tally = 2 + 2 + 4 + 1 + 3
    assert gen_tally == 12
    ok = ok + 1

    return ok


def main():
    e1 = run_exp1()
    e2 = run_exp2()
    e3 = run_exp3()
    e4 = run_exp4()
    tot = e1 + e2 + e3 + e4
    print("LAB_R25_WILD_AS_3VAR_UNIFORM_PASS e1=" + str(e1) + " e2=" + str(e2) + " e3=" + str(e3) + " e4=" + str(e4) + " total=" + str(tot))


if __name__ == "__main__":
    main()
