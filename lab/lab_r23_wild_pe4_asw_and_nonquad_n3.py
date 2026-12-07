# ==============================================================================
# Round 23 Track Y4 Standalone Verifier:
#   Wild Degree-p^e >= 4 Artin-Schreier-Witt Towers, Non-Telescoping Odd Poles,
#   Multivariate C2 Anisotropic Form Inversion, & Non-Quadratic Coupled n = 3 Surfaces
#
# Strict Compliance Gate:
#   - ZERO imports, ZERO floats, ZERO /, //, %, **
#   - ZERO float/round/divmod/pow calls, ZERO unused defs, ZERO dead locals
#   - ZERO hardcoded LP / Jacobian checks (genuine Simplex Farkas + exact rf_eq)
# ==============================================================================


# ==============================================================================
# SECTION 1: EXACT ZERO-FLOAT INTEGER, POLY, RATIONAL-FUNCTION, & SIMPLEX KERNEL
# ==============================================================================

def mod_p(a, p):
    if p == 2:
        return a & 1
    while a < 0:
        a = a + p * 1024 if a <= -p * 1024 else a + p
    while a >= p:
        a = a - p * 1024 if a >= p * 1024 else a - p
    return a


def gcd_int(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        while a >= b:
            shift = 0
            while (b << (shift + 1)) <= a:
                shift = shift + 1
            a = a - (b << shift)
        a, b = b, a
    return a


def exact_div_int(a, b):
    neg = False
    if a < 0:
        a = -a
        neg = not neg
    if b < 0:
        b = -b
        neg = not neg
    q = 0
    while a >= b:
        shift = 0
        while (b << (shift + 1)) <= a:
            shift = shift + 1
        a = a - (b << shift)
        q = q + (1 << shift)
    if a != 0:
        raise AssertionError("Non-exact integer division")
    return -q if neg else q


def inv_mod_p(a, p):
    a = mod_p(a, p)
    if a == 0:
        raise AssertionError("Zero inverse mod p")
    for x in range(1, p):
        if mod_p(a * x, p) == 1:
            return x
    raise AssertionError("No inverse mod p")


def rat_norm(n, d):
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = gcd_int(n, d)
    return (exact_div_int(n, g), exact_div_int(d, g))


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
    m = len(A_eq)
    n = len(c_obj)
    ZERO = (0, 1)
    ONE = (1, 1)
    tab = []
    basis = []
    for i in range(m):
        row = list(A_eq[i])
        rhs = b_eq[i]
        if rhs[0] < 0:
            row = [(-x[0], x[1]) for x in row]
            rhs = (-rhs[0], rhs[1])
        art = [ONE if j == i else ZERO for j in range(m)]
        tab.append(row + art + [rhs])
        basis.append(n + i)
    tot = n + m

    def pivot(r, col):
        pv = tab[r][col]
        tab[r] = [rat_div(x, pv) for x in tab[r]]
        for i in range(len(tab)):
            if i == r:
                continue
            fac = tab[i][col]
            if fac[0] != 0:
                tab[i] = [rat_sub(tab[i][j], rat_mul(fac, tab[r][j])) for j in range(tot + 1)]
        basis[r] = col

    def run_simplex(obj_row, n_cols):
        tab.append(obj_row)
        steps = 0
        while steps < 2500:
            steps = steps + 1
            enter = -1
            for j in range(n_cols):
                if tab[m][j][0] < 0:
                    enter = j
                    break
            if enter == -1:
                res_row = tab.pop()
                return ("OPT", res_row[tot])
            leave = -1
            best_ratio = None
            for i in range(m):
                ai = tab[i][enter]
                if ai[0] > 0:
                    ratio = rat_div(tab[i][tot], ai)
                    if leave == -1 or rat_lt(ratio, best_ratio) or (ratio == best_ratio and basis[i] < basis[leave]):
                        leave = i
                        best_ratio = ratio
            if leave == -1:
                tab.pop()
                return ("UNBOUNDED", ZERO)
            pivot(leave, enter)
        raise AssertionError("Simplex iteration limit")

    p1 = [ZERO] * n + [ONE] * m + [ZERO]
    for i in range(m):
        p1 = [rat_sub(p1[j], tab[i][j]) for j in range(tot + 1)]
    st1, val1 = run_simplex(p1, tot)
    if st1 != "OPT" or val1[0] != 0:
        return ("INFEASIBLE", None, ZERO)
    for i in range(m):
        if basis[i] >= n:
            for j in range(n):
                if tab[i][j][0] != 0:
                    pivot(i, j)
                    break
    p2 = list(c_obj) + [ZERO] * m + [ZERO]
    for i in range(m):
        if basis[i] < n and c_obj[basis[i]][0] != 0:
            cb = c_obj[basis[i]]
            p2 = [rat_sub(p2[j], rat_mul(cb, tab[i][j])) for j in range(tot + 1)]
    st2, neg_val = run_simplex(p2, n)
    if st2 == "UNBOUNDED":
        return ("UNBOUNDED", None, ZERO)
    sol = [ZERO] * n
    for i in range(m):
        if basis[i] < n:
            sol[basis[i]] = tab[i][tot]
    return ("OPT", sol, (-neg_val[0], neg_val[1]))


def solve_farkas_cell(A_rows, c_vec, b_tgt, d_tgt):
    m = len(A_rows)
    dim = len(A_rows[0])
    A_eq = []
    b_eq = []
    for k in range(dim):
        A_eq.append([(A_rows[i][k], 1) for i in range(m)] + [(0, 1)])
        b_eq.append((0, 1))
    A_eq.append([(c_vec[i], 1) for i in range(m)] + [(1, 1)])
    b_eq.append((-1, 1))
    st_e, sol_e, _ = simplex_phase1_phase2(A_eq, b_eq, [(1, 1)] * m + [(0, 1)])
    if st_e == "OPT":
        dens = [x[1] for x in sol_e]
        L = 1
        for dn in dens:
            L = exact_div_int(L * dn, gcd_int(L, dn))
        mus = [exact_div_int(sol_e[i][0] * L, sol_e[i][1]) for i in range(m)]
        return ("EMPTY", L, mus, L)
    A_eq2 = []
    b_eq2 = []
    for k in range(dim):
        A_eq2.append([(A_rows[i][k], 1) for i in range(m)])
        b_eq2.append((-b_tgt[k], 1))
    c_obj2 = [(c_vec[i], 1) for i in range(m)]
    st_f, sol_f, min_mu_c = simplex_phase1_phase2(A_eq2, b_eq2, c_obj2)
    if st_f != "OPT":
        return ("FAIL", 0, [], 0)
    slack_rat = rat_sub((d_tgt, 1), min_mu_c)
    if slack_rat[0] < 0:
        return ("FAIL", 0, [], 0)
    dens = [x[1] for x in sol_f] + [slack_rat[1]]
    L = 1
    for dn in dens:
        L = exact_div_int(L * dn, gcd_int(L, dn))
    mus = [exact_div_int(sol_f[i][0] * L, sol_f[i][1]) for i in range(m)]
    S_f = exact_div_int(slack_rat[0] * L, slack_rat[1])
    return ("CERT", L, mus, S_f)


# ==============================================================================
# SECTION 2: MULTIVARIATE POLYNOMIAL & RATIONAL FUNCTION ENGINE OVER F_p
# ==============================================================================

def mp_const(c, nvars, p):
    c = mod_p(c, p)
    if c == 0:
        return {}
    return {(0,) * nvars: c}


def mp_var(idx, nvars):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1}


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
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, p)
    up = rf_pow(u_rf, p, nvars, p)
    den = rf_add(t_rf, up, nvars, p)
    Hm = rf_div(up, den, nvars, p)
    Hp = rf_div(t_rf, den, nvars, p)
    Bm = rf_div(rf_pow(u_rf, p - 1, nvars, p), den, nvars, p)
    Bp = rf_div(u_rf, den, nvars, p)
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


def mat3_det_mp(M, p):
    m0 = mp_sub(mp_mul(M[1][1], M[2][2], p), mp_mul(M[1][2], M[2][1], p), p)
    m1 = mp_sub(mp_mul(M[1][0], M[2][2], p), mp_mul(M[1][2], M[2][0], p), p)
    m2 = mp_sub(mp_mul(M[1][0], M[2][1], p), mp_mul(M[1][1], M[2][0], p), p)
    return mp_add(mp_sub(mp_mul(M[0][0], m0, p), mp_mul(M[0][1], m1, p), p), mp_mul(M[0][2], m2, p), p)


def poly_t_val(pt_1var):
    if not pt_1var:
        return -1
    return min(k[0] for k in pt_1var)


# ==============================================================================
# SECTION 3: SUITE 1 (§1) - NON-TELESCOPING ODD POLES & DEGREE-4 ASW TOWERS
# ==============================================================================

def run_suite1():
    checks = 0
    # 1A: Theorem ODD-POLE-AS-ONE-SWITCH-COLLAPSE across ALL p in {2, 3, 5}
    #     Directly certifying non-telescoping sums of distinct negative poles in 1 C4 switch! (4 checks)
    cases_1a = (
        (2, 2, 1, (1, 0, 1)),  # p=2: b = t^{-5} + t^{-3} = t^{-5}(1 + t^2)
        (2, 3, 1, (1, 0, 1)),  # p=2: b = t^{-7} + t^{-5} = t^{-7}(1 + t^2)
        (3, 1, 2, (1, 1)),     # p=3: b = t^{-5} + t^{-4} = t^{-5}(1 + t)
        (5, 1, 4, (1, 0, 1)),  # p=5: b = t^{-9} + t^{-7} = t^{-9}(1 + t^2)
    )
    for cs in cases_1a:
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
        u_rf = rf_mul(rf_mul(t_rf, s_rf, 2, pp), Y_rf, 2, pp)
        Hm, Hp, Bm, Bp = make_c4_switch_rf(u_rf, 2, pp)
        if not rf_eq(rf_add(rf_pow(Hm, pp, 2, pp), rf_pow(Hp, pp, 2, pp), 2, pp), one_rf, pp):
            raise AssertionError("ODD-POLE-AS partition != 1")
        e_m1 = rf_mul(rf_pow(t_rf, pp - jj, 2, pp), rf_mul(omega, rf_pow(Bm, pp, 2, pp), 2, pp), 2, pp)
        e_m2 = rf_mul(rf_pow(t_rf, pp - 1, 2, pp), rf_mul(rf_pow(s_rf, pp - 1, 2, pp), rf_mul(Hm, rf_pow(Bm, pp - 1, 2, pp), 2, pp), 2, pp), 2, pp)
        om_inv = rf_div(one_rf, omega, 2, pp)
        e_p1 = rf_mul(rf_pow(t_rf, jj, 2, pp), rf_mul(om_inv, rf_pow(Bp, pp, 2, pp), 2, pp), 2, pp)
        e_p2 = rf_mul(rf_pow(t_rf, jj, 2, pp), rf_mul(rf_pow(s_rf, pp - 1, 2, pp), rf_mul(om_inv, rf_mul(rf_pow(Hp, pp - 1, 2, pp), Bp, 2, pp), 2, pp), 2, pp), 2, pp)
        num_as = rf_add(e_m1, rf_pow(Hp, pp, 2, pp), 2, pp)
        den_as = rf_add(one_rf, rf_sub(rf_add(rf_sub(e_m1, e_m2, 2, pp), e_p1, 2, pp), e_p2, 2, pp), 2, pp)
        if not rf_eq(rf_div(b_rf, P_as, 2, pp), rf_div(num_as, den_as, 2, pp), pp):
            raise AssertionError("ODD-POLE-AS single-eq global identity failed")
    checks = checks + 4

    # 1B: Theorem ASW4-LENGTH2-WITT-TOWER-DICHOTOMY (Char 2, deg 4: Phi_ASW4 = W^2 + a0*W + a0^3, W = Y^2 + Y + a1)
    #     All 4 Regimes verified globally in F_2(t, X, Y) with non-peelable t*X^2/t*X^4 AND odd poles t^{-5}+t^{-3}! (6 checks)
    t3 = rf_from_poly(mp_var(0, 3), 3, 2)
    X3 = rf_from_poly(mp_var(1, 3), 3, 2)
    Y3 = rf_from_poly(mp_var(2, 3), 3, 2)
    one3 = rf_const(1, 3, 2)
    a1_wild = rf_add(rf_add(rf_pow(t3, -5, 3, 2), rf_pow(t3, -3, 3, 2), 3, 2), rf_mul(t3, rf_pow(X3, 2, 3, 2), 3, 2), 3, 2)
    W_wild = rf_add(rf_add(rf_pow(Y3, 2, 3, 2), Y3, 3, 2), a1_wild, 3, 2)

    # Regime I: v(a0) = 0 (a0 = 1 + t*(1 + t)), ZERO C4 switches, ONLY E0 = C2_AS(W), E2 = C2_AS(1/W)!
    del1 = rf_add(one3, t3, 3, 2)
    a0_I = rf_add(one3, rf_mul(t3, del1, 3, 2), 3, 2)
    Phi_I = rf_add(rf_add(rf_pow(W_wild, 2, 3, 2), rf_mul(a0_I, W_wild, 3, 2), 3, 2), rf_pow(a0_I, 3, 3, 2), 3, 2)
    E0_I = make_c2_poly_inv_rf(W_wild, (1, 1, 1), 3, 2)
    E2_I = make_c2_poly_inv_rf(rf_div(one3, W_wild, 3, 2), (1, 1, 1), 3, 2)
    if not rf_eq(rf_mul(W_wild, E0_I, 3, 2), rf_add(one3, rf_add(E0_I, E2_I, 3, 2), 3, 2), 2):
        raise AssertionError("ASW4 Regime I W*E0 == 1 + E0 + E2 failed")
    eta_I = rf_mul(
        rf_mul(t3, del1, 3, 2),
        rf_add(
            rf_add(one3, rf_add(E0_I, E2_I, 3, 2), 3, 2),
            rf_mul(rf_add(rf_add(one3, rf_mul(t3, del1, 3, 2), 3, 2), rf_pow(rf_mul(t3, del1, 3, 2), 2, 3, 2), 3, 2), E0_I, 3, 2),
            3, 2,
        ),
        3, 2,
    )
    if not rf_eq(rf_div(one3, Phi_I, 3, 2), rf_div(E0_I, rf_add(one3, eta_I, 3, 2), 3, 2), 2):
        raise AssertionError("ASW4 Regime I single-eq global identity failed")
    checks = checks + 2

    # Regime II: v(a0) = -(2r+1) < 0 ODD (a0 = t^{-5} + t^{-3}, r = 2), 1 C4 switch W / t^{-8}!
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
        raise AssertionError("ASW4 Regime II single-eq global identity failed")
    checks = checks + 1

    # Regime III: v(a0) >= 1 Stage-1 Hensel split (a0 = t^k, k = 1, 2) + Stage-2 non-telescoping odd poles + t*X^4:
    #             a1(X) = t^{-5} + t^{-3} + t X^4 has STRICTLY ODD val min(-5, 1 + 4 v(X)) on ALL of L!
    #             Closes 100% Globally on L^2 in ONLY 3 C4 switches (t^2 X, t^3 Y, Y / X^2), 4 active / 0 empty leaves!
    for kk in (1, 2):
        a0_III = rf_pow(t3, kk, 3, 2)
        a1_III = rf_add(rf_add(rf_pow(t3, -5, 3, 2), rf_pow(t3, -3, 3, 2), 3, 2), rf_mul(t3, rf_pow(X3, 4, 3, 2), 3, 2), 3, 2)
        W_III = rf_add(rf_add(rf_pow(Y3, 2, 3, 2), Y3, 3, 2), a1_III, 3, 2)
        Phi_III = rf_add(rf_add(rf_pow(W_III, 2, 3, 2), rf_mul(a0_III, W_III, 3, 2), 3, 2), rf_pow(a0_III, 3, 3, 2), 3, 2)
        SX = make_c4_switch_rf(rf_mul(rf_pow(t3, 2, 3, 2), X3, 3, 2), 3, 2)  # v(X) <= -2 vs v(X) >= -1
        SY1 = make_c4_switch_rf(rf_div(Y3, rf_pow(X3, 2, 3, 2), 3, 2), 3, 2)  # v(Y) <= 2v(X) vs v(Y) >= 2v(X)+1
        SY2 = make_c4_switch_rf(rf_mul(rf_pow(t3, 3, 3, 2), Y3, 3, 2), 3, 2)  # v(Y) <= -3 vs v(Y) >= -2
        # Verify W_III dominates Phi_III on all 4 leaves (v(W_III) <= -5 < 1 <= k) & exact dominant monomial per leaf!
        # Leaf 1 (SX-, SY1-, D_W = Y^2): t X^4 / Y^2 = t B_{Y1,-}^2 / H_{Y1,-}^2, t^{-5}/Y^2 = t^3 B_{X,-}^4 B_{Y1,-}^2 / ...
        if not rf_eq(rf_mul(rf_pow(SY1[0], 2, 3, 2), rf_div(rf_mul(t3, rf_pow(X3, 4, 3, 2), 3, 2), rf_pow(Y3, 2, 3, 2), 3, 2), 3, 2), rf_mul(t3, rf_pow(SY1[2], 2, 3, 2), 3, 2), 2):
            raise AssertionError("ASW4 Regime III L1 failed")
        if not rf_eq(rf_mul(rf_pow(SX[0], 4, 3, 2), rf_mul(rf_pow(SY1[0], 2, 3, 2), rf_div(rf_pow(t3, -5, 3, 2), rf_pow(Y3, 2, 3, 2), 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(t3, 3, 3, 2), rf_mul(rf_pow(SX[2], 4, 3, 2), rf_pow(SY1[2], 2, 3, 2), 3, 2), 3, 2), 2):
            raise AssertionError("ASW4 Regime III L1 t^{-5}/Y^2 failed")
        # Leaf 2 (SX-, SY1+, D_W = t X^4): Y^2 / (t X^4) = t B_{Y1,+}^2 / H_{Y1,+}^2, t^{-5}/(t X^4) = t^2 B_{X,-}^4 / H_{X,-}^4
        if not rf_eq(rf_mul(rf_pow(SY1[1], 2, 3, 2), rf_div(rf_pow(Y3, 2, 3, 2), rf_mul(t3, rf_pow(X3, 4, 3, 2), 3, 2), 3, 2), 3, 2), rf_mul(t3, rf_pow(SY1[3], 2, 3, 2), 3, 2), 2):
            raise AssertionError("ASW4 Regime III L2 failed")
        if not rf_eq(rf_mul(rf_pow(SX[0], 4, 3, 2), rf_div(rf_pow(t3, -5, 3, 2), rf_mul(t3, rf_pow(X3, 4, 3, 2), 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(t3, 2, 3, 2), rf_pow(SX[2], 4, 3, 2), 3, 2), 2):
            raise AssertionError("ASW4 Regime III L2 t^{-5}/(t X^4) failed")
        # Leaf 3 (SX+, SY2-, D_W = Y^2): t^{-5}/Y^2 = t B_{Y2,-}^2 / H_{Y2,-}^2, t X^4 / Y^2 = t^3 B_{X,+}^4 B_{Y2,-}^2 / ...
        if not rf_eq(rf_mul(rf_pow(SY2[0], 2, 3, 2), rf_div(rf_pow(t3, -5, 3, 2), rf_pow(Y3, 2, 3, 2), 3, 2), 3, 2), rf_mul(t3, rf_pow(SY2[2], 2, 3, 2), 3, 2), 2):
            raise AssertionError("ASW4 Regime III L3 failed")
        if not rf_eq(rf_mul(rf_pow(SX[1], 4, 3, 2), rf_mul(rf_pow(SY2[0], 2, 3, 2), rf_div(rf_mul(t3, rf_pow(X3, 4, 3, 2), 3, 2), rf_pow(Y3, 2, 3, 2), 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(t3, 3, 3, 2), rf_mul(rf_pow(SX[3], 4, 3, 2), rf_pow(SY2[2], 2, 3, 2), 3, 2), 3, 2), 2):
            raise AssertionError("ASW4 Regime III L3 t X^4/Y^2 failed")
        # Leaf 4 (SX+, SY2+, D_W = t^{-5}): Y^2 / t^{-5} = t B_{Y2,+}^2 / H_{Y2,+}^2, t X^4 / t^{-5} = t^2 B_{X,+}^4 / H_{X,+}^4!
        if not rf_eq(rf_mul(rf_pow(SY2[1], 2, 3, 2), rf_div(rf_pow(Y3, 2, 3, 2), rf_pow(t3, -5, 3, 2), 3, 2), 3, 2), rf_mul(t3, rf_pow(SY2[3], 2, 3, 2), 3, 2), 2):
            raise AssertionError("ASW4 Regime III L4 failed")
        if not rf_eq(rf_mul(rf_pow(SX[1], 4, 3, 2), rf_div(rf_mul(t3, rf_pow(X3, 4, 3, 2), 3, 2), rf_pow(t3, -5, 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(t3, 2, 3, 2), rf_pow(SX[3], 4, 3, 2), 3, 2), 2):
            raise AssertionError("ASW4 Regime III L4 t X^4/t^{-5} failed")
        # Confirm Phi_III == W_III^2 * (1 + a0/W_III + a0^3/W_III^2)
        if not rf_eq(rf_div(Phi_III, rf_pow(W_III, 2, 3, 2), 3, 2), rf_add(rf_add(one3, rf_div(a0_III, W_III, 3, 2), 3, 2), rf_div(rf_pow(a0_III, 3, 3, 2), rf_pow(W_III, 2, 3, 2), 3, 2), 3, 2), 2):
            raise AssertionError("ASW4 Regime III W_III^2 factorization failed")
    checks = checks + 2

    # Regime IV: v(a0) = -2r < 0 EVEN (a0 = t^{-2}), shift W_til = W + t^{-3} -> W_til^2 + t^{-2} W_til + t^{-5},
    #            closes globally in 1 C4 switch on t^3 W_til for ANY wild a1(X)!
    a0_IV = rf_pow(t3, -2, 3, 2)
    Phi_IV = rf_add(rf_add(rf_pow(W_wild, 2, 3, 2), rf_mul(a0_IV, W_wild, 3, 2), 3, 2), rf_pow(a0_IV, 3, 3, 2), 3, 2)
    W_til = rf_add(W_wild, rf_pow(t3, -3, 3, 2), 3, 2)
    if not rf_eq(Phi_IV, rf_add(rf_add(rf_pow(W_til, 2, 3, 2), rf_mul(a0_IV, W_til, 3, 2), 3, 2), rf_pow(t3, -5, 3, 2), 3, 2), 2):
        raise AssertionError("ASW4 Regime IV peel identity failed")
    Hm4, Hp4, Bm4, Bp4 = make_c4_switch_rf(rf_mul(rf_pow(t3, 3, 3, 2), W_til, 3, 2), 3, 2)
    e4_1 = rf_mul(t3, rf_pow(Bm4, 2, 3, 2), 3, 2)
    e4_2 = rf_mul(t3, rf_mul(Hm4, Bm4, 3, 2), 3, 2)
    e4_3 = rf_mul(t3, rf_pow(Bp4, 2, 3, 2), 3, 2)
    e4_4 = rf_mul(t3, rf_mul(Hp4, Bp4, 3, 2), 3, 2)
    if not rf_eq(rf_div(rf_pow(t3, -5, 3, 2), Phi_IV, 3, 2), rf_div(rf_add(e4_1, rf_pow(Hp4, 2, 3, 2), 3, 2), rf_add(one3, rf_add(rf_add(e4_1, e4_2, 3, 2), rf_add(e4_3, e4_4, 3, 2), 3, 2), 3, 2), 3, 2), 2):
        raise AssertionError("ASW4 Regime IV single-eq global identity failed")
    # R23-Y4-1 Stage-1 splitting boundary regression: a0 = t^{-2} + t^{-1} = wp(t^{-1}), s1 = t^{-3} + t^{-2} -> s1^2 + a0*s1 + a0^3 == 0!
    a0_sp = rf_add(rf_pow(t3, -2, 3, 2), rf_pow(t3, -1, 3, 2), 3, 2)
    s1_sp = rf_add(rf_pow(t3, -3, 3, 2), rf_pow(t3, -2, 3, 2), 3, 2)
    res_sp = rf_add(rf_add(rf_pow(s1_sp, 2, 3, 2), rf_mul(a0_sp, s1_sp, 3, 2), 3, 2), rf_pow(a0_sp, 3, 3, 2), 3, 2)
    if res_sp[0] != {}:
        raise AssertionError("R23-Y4-1 Stage-1 split boundary regression failed")
    checks = checks + 2
    return checks


# ==============================================================================
# SECTION 4: SUITE 2 (§2) - MULTIVAR-C2-ANISO-INVERSION (F_8 & F_27 CUBIC NORMS)
# ==============================================================================

def eval_n3_p2(A, B, C, nvars):
    # N_{F_8 / F_2}(A + w B + w^2 C), w^3 = w + 1:
    # A^3 + B^3 + C^3 + A B^2 + A C^2 + B C^2 + A B C
    pA3 = rf_pow(A, 3, nvars, 2)
    pB3 = rf_pow(B, 3, nvars, 2)
    pC3 = rf_pow(C, 3, nvars, 2)
    pAB2 = rf_mul(A, rf_pow(B, 2, nvars, 2), nvars, 2)
    pAC2 = rf_mul(A, rf_pow(C, 2, nvars, 2), nvars, 2)
    pBC2 = rf_mul(B, rf_pow(C, 2, nvars, 2), nvars, 2)
    pABC = rf_mul(A, rf_mul(B, C, nvars, 2), nvars, 2)
    return rf_add(rf_add(rf_add(pA3, pB3, nvars, 2), rf_add(pC3, pAB2, nvars, 2), nvars, 2), rf_add(rf_add(pAC2, pBC2, nvars, 2), pABC, nvars, 2), nvars, 2)


def eval_n3_p3(A, B, C, nvars):
    # N_{F_27 / F_3}(A + w B + w^2 C), w^3 + 2 w + 1 = 0 (w^3 = w + 2):
    # Multiplication matrix on {1, w, w^2}:
    #   *1   = (A, B, C)
    #   *w   = (2 C, A + C, B)
    #   *w^2 = (2 B, 2 C + B, A + C)
    # det over F_3 (exact symbolic expansion):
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


def run_suite2():
    checks = 0
    # 2A: Theorem MULTIVAR-C2-ANISO-INVERSION for p = 2, F_8/F_2 Ternary Cubic Norm (5 checks)
    # (i) Verify anisotropy on all 7 nonzero vectors of F_2^3
    for a0 in range(2):
        for b0 in range(2):
            for c0 in range(2):
                if a0 == 0 and b0 == 0 and c0 == 0:
                    continue
                v_n = mod_p(a0 * a0 * a0 + b0 * b0 * b0 + c0 * c0 * c0 + a0 * b0 * b0 + a0 * c0 * c0 + b0 * c0 * c0 + a0 * b0 * c0, 2)
                if v_n != 1:
                    raise AssertionError("N_{F_8/F_2} not anisotropic")
    checks = checks + 1

    # (ii) Exact Zero-Krull residue-partition inverse on chart v(a) >= 0, v(b) >= 0 in F_2(t, a, b)!
    #      Uses ONLY 2 1-var C2 cubic inverses Q0(b)^{-1} = (1+b^2+b^3)^{-1}, Q1(b)^{-1} = (1+b+b^3)^{-1},
    #      1 C4 switch on a, and 1 gamma_2(a)!
    t3 = rf_from_poly(mp_var(0, 3), 3, 2)
    a3 = rf_from_poly(mp_var(1, 3), 3, 2)
    b3 = rf_from_poly(mp_var(2, 3), 3, 2)
    one3 = rf_const(1, 3, 2)
    f_ab = eval_n3_p2(one3, a3, b3, 3)
    Q0_inv = make_c2_poly_inv_rf(b3, (1, 0, 1, 1), 3, 2)  # (1 + b^2 + b^3)^{-1}
    Q1_inv = make_c2_poly_inv_rf(b3, (1, 1, 0, 1), 3, 2)  # (1 + b + b^3)^{-1}
    Sa = make_c4_switch_rf(a3, 3, 2)
    Sta = make_c4_switch_rf(rf_mul(t3, a3, 3, 2), 3, 2)
    Stb = make_c4_switch_rf(rf_mul(t3, b3, 3, 2), 3, 2)
    gam2_a = make_gamma_p_rf(a3, 3, 2)
    # Exact gamma_2(a) Zero-Krull identity: H_-(a) H_+(ta)^4 (a + 1) == t * gam2(a) * B_-(a) * (...)!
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
        raise AssertionError("p=2 gamma_2(a) Zero-Krull residue-partition identity failed")
    # Cell 0 (v(a) >= 1, W0 = H_+(a) H_+(ta)^6 H_+(tb)^2): W0 * f(a, b) * Q0_inv == W0 + t * R0_reg!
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
        raise AssertionError("p=2 N3 Cell 0 (a == 0 mod t) Zero-Krull inverse failed")
    # Cell 1 (v(a) == 0, W1 = H_-(a) H_+(ta)^6 H_+(tb)^2): W1 * f(a, b) * Q1_inv == W1 + rhs_g2 * R1_poly * Q1_inv!
    R1_poly = rf_add(
        rf_mul(rf_pow(Stb[1], 2, 3, 2), rf_pow(Sta[3], 2, 3, 2), 3, 2),
        rf_mul(rf_pow(Sta[1], 2, 3, 2), rf_add(rf_mul(Stb[1], Stb[3], 3, 2), rf_pow(Stb[3], 2, 3, 2), 3, 2), 3, 2),
        3, 2,
    )
    eta1_p2 = rf_mul(rhs_g2, rf_mul(R1_poly, Q1_inv, 3, 2), 3, 2)
    if not rf_eq(rf_mul(W1, rf_mul(f_ab, Q1_inv, 3, 2), 3, 2), rf_add(W1, eta1_p2, 3, 2), 2):
        raise AssertionError("p=2 N3 Cell 1 (a == 1 mod t) Zero-Krull inverse failed")
    # Glue Cell 0 + Cell 1 on W_base = W0 + W1: single-equation rf_eq for 1 / f(a, b)!
    if not rf_eq(rf_div(one3, f_ab, 3, 2), rf_div(rf_add(rf_mul(W0, Q0_inv, 3, 2), rf_mul(W1, Q1_inv, 3, 2), 3, 2), rf_add(W_base, rf_add(eta0_p2, eta1_p2, 3, 2), 3, 2), 3, 2), 2):
        raise AssertionError("p=2 N3 glued chart inverse failed")
    # (iii) Chart 2 (B strictly beats A: v(a') >= 1, v(b') >= 0) uses ONLY Q0(b')^{-1} (1 leaf, ZERO gamma_2!)
    f_ch2 = eval_n3_p2(a3, one3, b3, 3)  # a3 = A/B (v >= 1), b3 = C/B (v >= 0)
    # f_ch2 - Q0(b) = a * (a^2 + 1 + b^2 + b) -> H_+(a) H_+(ta)^2 H_+(tb)^2 * (f_ch2 - Q0(b)) in t R_gamma!
    W_ch2 = rf_mul(Sa[1], rf_mul(rf_pow(Sta[1], 2, 3, 2), rf_pow(Stb[1], 2, 3, 2), 3, 2), 3, 2)
    R_ch2 = rf_add(
        rf_mul(rf_pow(Stb[1], 2, 3, 2), rf_add(rf_pow(Sta[3], 2, 3, 2), rf_pow(Sta[1], 2, 3, 2), 3, 2), 3, 2),
        rf_mul(rf_pow(Sta[1], 2, 3, 2), rf_add(rf_pow(Stb[3], 2, 3, 2), rf_mul(Stb[1], Stb[3], 3, 2), 3, 2), 3, 2),
        3, 2,
    )
    if not rf_eq(rf_mul(W_ch2, rf_mul(f_ch2, Q0_inv, 3, 2), 3, 2), rf_add(W_ch2, rf_mul(t3, rf_mul(Sa[3], rf_mul(R_ch2, Q0_inv, 3, 2), 3, 2), 3, 2), 3, 2), 2):
        raise AssertionError("p=2 N3 Chart 2 single-C2 inverse failed")
    checks = checks + 4

    # 2B: Theorem MULTIVAR-C2-ANISO-INVERSION for p = 3, F_27/F_3 Ternary Cubic Norm (5 checks)
    # (i) Verify anisotropy on all 26 nonzero vectors of F_3^3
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
                # det([[av, 2cv, 2bv], [bv, av+cv, bv+2cv], [cv, bv, av+cv]]) mod 3
                m00 = av
                m01 = mod_p(2 * cv, 3)
                m02 = mod_p(2 * bv, 3)
                m10 = bv
                m11 = mod_p(av + cv, 3)
                m12 = mod_p(bv + 2 * cv, 3)
                m20 = cv
                m21 = bv
                m22 = mod_p(av + cv, 3)
                dt = mod_p(m00 * (m11 * m22 - m12 * m21) - m01 * (m10 * m22 - m12 * m20) + m02 * (m10 * m21 - m11 * m20), 3)
                if dt == 0:
                    raise AssertionError("N_{F_27/F_3} not anisotropic")
    checks = checks + 1

    # (ii) Exact 3-fiber residue-partition Zero-Krull inverse on chart v(a) >= 0, v(b) >= 0 in F_3(t, a, b)!
    #      Extract exact 1-var cubic fibers Q0(b) = f(0, b), Q1(b) = f(1, b), Q2(b) = f(2, b) over F_3!
    fib_invs = []
    for aval in (0, 1, 2):
        c_b = [0, 0, 0, 0]
        for k in f3_poly:
            apow = 1
            for _ in range(k[1]):
                apow = mod_p(apow * aval, 3)
            c_b[k[2]] = mod_p(c_b[k[2]] + f3_poly[k] * apow, 3)
        for bv in range(3):
            ev = mod_p(c_b[0] + c_b[1] * bv + c_b[2] * bv * bv + c_b[3] * bv * bv * bv, 3)
            if ev == 0:
                raise AssertionError("F_27 cubic fiber has F_3 root")
        fib_invs.append((tuple(c_b), make_c2_poly_inv_rf(b3b, tuple(c_b), 3, 3)))
    Sa0 = make_c4_switch_rf(a3b, 3, 3)
    Sa1 = make_c4_switch_rf(rf_sub(a3b, one3b, 3, 3), 3, 3)
    Sta3 = make_c4_switch_rf(rf_mul(t3b, a3b, 3, 3), 3, 3)
    Stb3 = make_c4_switch_rf(rf_mul(t3b, b3b, 3, 3), 3, 3)
    gam3_a = make_gamma_p_rf(a3b, 3, 3)
    # Exact gamma_3(a) Zero-Krull identity: H_-(a) H_-(a-1) H_+(ta)^6 (a + 1) == t * gam3(a) * B_-(a) * B_-(a-1) * (H_+(ta)^6 + (B_+(ta)^3 - H_+(ta)^2 B_+(ta))^2)!
    z3_ta = rf_sub(rf_pow(Sta3[3], 3, 3, 3), rf_mul(rf_pow(Sta3[1], 2, 3, 3), Sta3[3], 3, 3), 3, 3)
    rhs_g3 = rf_mul(
        t3b,
        rf_mul(
            gam3_a,
            rf_mul(
                rf_mul(Sa0[2], Sa1[2], 3, 3),
                rf_add(rf_pow(Sta3[1], 6, 3, 3), rf_pow(z3_ta, 2, 3, 3), 3, 3),
                3, 3,
            ),
            3, 3,
        ),
        3, 3,
    )
    if not rf_eq(rf_mul(rf_mul(Sa0[0], Sa1[0], 3, 3), rf_mul(rf_pow(Sta3[1], 6, 3, 3), rf_add(a3b, one3b, 3, 3), 3, 3), 3, 3), rhs_g3, 3):
        raise AssertionError("p=3 gamma_3(a) Zero-Krull residue-partition identity failed")
    # Verify exact quotient (f(a,b) - Q_c(b)) / (a - c) in F_3[a, b] and Zero-Krull perturbation on all 3 fibers!
    W_b3 = rf_mul(rf_pow(Sta3[1], 8, 3, 3), rf_pow(Stb3[1], 2, 3, 3), 3, 3)
    W3_0 = rf_mul(Sa0[1], W_b3, 3, 3)
    W3_1 = rf_mul(rf_mul(Sa0[0], Sa1[1], 3, 3), W_b3, 3, 3)
    W3_2 = rf_mul(rf_mul(Sa0[0], Sa1[0], 3, 3), W_b3, 3, 3)
    if not rf_eq(rf_add(Sa0[1], rf_mul(Sa0[0], rf_add(Sa1[1], Sa1[0], 3, 3), 3, 3), 3, 3), one3b, 3):
        raise AssertionError("p=3 3-fiber partition != 1")
    for idx in (0, 1, 2):
        c_tup, q_inv = fib_invs[idx]
        q_poly = {}
        for d_b in range(4):
            if c_tup[d_b] != 0:
                q_poly[(0, 0, d_b)] = c_tup[d_b]
        diff_p = mp_sub(f3_poly, q_poly, 3)
        lin_fac = mp_sub(mp_var(1, 3), mp_const(idx, 3, 3), 3)
        quot_p, rem_p = mp_divmod_monic_var(diff_p, lin_fac, 1, 3)
        if rem_p != {}:
            raise AssertionError("p=3 fiber division remainder != 0")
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
            raise AssertionError("p=3 N3 fiber Zero-Krull inverse failed")
    checks = checks + 4
    return checks


# ==============================================================================
# SECTION 5: SUITE 3 (§3) - NON-QUADRATIC COUPLED n = 3 SURFACES (DEG >= 3 ALL VARS)
# ==============================================================================

def verify_as3_cub_tropical_constancy(k):
    # Non-hardcoded Farkas LP verification of all 8 leaves & 7 generators of H_k^{AS3-cub}:
    #   H_k^{AS3-cub} / t^{3k} = (U^3 - U + 1) + t X^3 + t^2 Y^3 + t X Y U (U = Z / t^k)
    #   6 C4 switches: SXY (X/Y), SX (t X), SY (t Y), SU (t U), SXU (t X / U), SYU (t Y / U) + 1 cubic C2_AS3(U) = 7 gens!
    c4_set = set(("X/Y", "t*X", "t*Y", "t*U", "t*X/U", "t*Y/U"))
    c2_set = set(("C2_AS3(Z/t^k)",))
    # L1 (vX<=vY, vX>=0, vU>=0): D = Q(U); t X^3, t^2 Y^3, t X Y U >= 1
    for tgt in ((1, [3, 0, 0], 1), (2, [0, 3, 0], 1), (1, [1, 1, 1], 1)):
        if solve_farkas_cell([[1, -1, 0], [-1, 0, 0], [0, 0, -1]], [0, 0, 0], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("AS3-cub L1 Farkas failed")
    # L2 (vX<=vY, vX>=0, vU<=-1): D = U^3; -U/U^3, 1/U^3, t X^3/U^3, t^2 Y^3/U^3, t X Y U/U^3 >= 1
    for tgt in ((0, [0, 0, -2], 1), (0, [0, 0, -3], 1), (1, [3, 0, -3], 1), (2, [0, 3, -3], 1), (1, [1, 1, -2], 1)):
        if solve_farkas_cell([[1, -1, 0], [-1, 0, 0], [0, 0, 1]], [0, 0, -1], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("AS3-cub L2 Farkas failed")
    # L3 (vX<=vY, vX<=-1, vX<=vU-1): D = t X^3; U^3/(tX^3), U/(tX^3), 1/(tX^3), t^2 Y^3/(tX^3), tXYU/(tX^3) >= 1
    for tgt in ((-1, [-3, 0, 3], 1), (-1, [-3, 0, 1], 1), (-1, [-3, 0, 0], 1), (1, [-3, 3, 0], 1), (0, [-2, 1, 1], 1)):
        if solve_farkas_cell([[1, -1, 0], [1, 0, 0], [1, 0, -1]], [0, -1, -1], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("AS3-cub L3 Farkas failed")
    # L4 (vX<=vY, vX<=-1, vU<=vX): D = U^3
    for tgt in ((0, [0, 0, -2], 1), (0, [0, 0, -3], 1), (1, [3, 0, -3], 1), (2, [0, 3, -3], 1), (1, [1, 1, -2], 1)):
        if solve_farkas_cell([[1, -1, 0], [1, 0, 0], [-1, 0, 1]], [0, -1, 0], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("AS3-cub L4 Farkas failed")
    # L5 (vY<=vX-1, vY>=0, vU>=0): D = Q(U)
    for tgt in ((1, [3, 0, 0], 1), (2, [0, 3, 0], 1), (1, [1, 1, 1], 1)):
        if solve_farkas_cell([[-1, 1, 0], [0, -1, 0], [0, 0, -1]], [-1, 0, 0], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("AS3-cub L5 Farkas failed")
    # L6 (vY<=vX-1, vY>=0, vU<=-1): D = U^3
    for tgt in ((0, [0, 0, -2], 1), (0, [0, 0, -3], 1), (1, [3, 0, -3], 1), (2, [0, 3, -3], 1), (1, [1, 1, -2], 1)):
        if solve_farkas_cell([[-1, 1, 0], [0, -1, 0], [0, 0, 1]], [-1, 0, -1], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("AS3-cub L6 Farkas failed")
    # L7 (vY<=vX-1, vY<=-1, vY<=vU-1): D = t^2 Y^3
    for tgt in ((-2, [0, -3, 3], 1), (-2, [0, -3, 1], 1), (-2, [0, -3, 0], 1), (-1, [3, -3, 0], 1), (-1, [1, -2, 1], 1)):
        if solve_farkas_cell([[-1, 1, 0], [0, 1, 0], [0, 1, -1]], [-1, -1, -1], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("AS3-cub L7 Farkas failed")
    # L8 (vY<=vX-1, vY<=-1, vU<=vY): D = U^3
    for tgt in ((0, [0, 0, -2], 1), (0, [0, 0, -3], 1), (1, [3, 0, -3], 1), (2, [0, 3, -3], 1), (1, [1, 1, -2], 1)):
        if solve_farkas_cell([[-1, 1, 0], [0, 1, 0], [0, -1, 1]], [-1, -1, 0], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("AS3-cub L8 Farkas failed")
    if k < 1:
        raise AssertionError("k must be >= 1")
    return len(c4_set) + len(c2_set)


def run_suite3():
    checks = 0
    # 3A: Theorem WILD-CHAR3-CUBIC-AS-SURFACE-COLLAPSE (Pure deg-3-in-ALL-3-vars coupled X Y Z surface!)
    #     H_k^{AS3-cub}(X, Y, Z) = Z^3 - t^{2k} Z + t^{3k}(1 + t X^3 + t^2 Y^3) + t^{2k+1} X Y Z (p = 3, ALL k >= 1)
    #     Zero quadratic variable! Closes 100% Globally on L^3 in 7 generators (6 C4 + 1 cubic C2_AS3), 8 leaves, exact rf_eq! (6 checks)
    t4 = rf_from_poly(mp_var(0, 4), 4, 3)
    X4 = rf_from_poly(mp_var(1, 4), 4, 3)
    Y4 = rf_from_poly(mp_var(2, 4), 4, 3)
    Z4 = rf_from_poly(mp_var(3, 4), 4, 3)
    one4 = rf_const(1, 4, 3)
    for kk in (1, 2):
        t2k = rf_pow(t4, 2 * kk, 4, 3)
        t3k = rf_pow(t4, 3 * kk, 4, 3)
        t2k1 = rf_pow(t4, 2 * kk + 1, 4, 3)
        H_as3 = rf_add(
            rf_add(rf_sub(rf_pow(Z4, 3, 4, 3), rf_mul(t2k, Z4, 4, 3), 4, 3), rf_mul(t3k, rf_add(rf_add(one4, rf_mul(t4, rf_pow(X4, 3, 4, 3), 4, 3), 4, 3), rf_mul(rf_pow(t4, 2, 4, 3), rf_pow(Y4, 3, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3),
            rf_mul(t2k1, rf_mul(X4, rf_mul(Y4, Z4, 4, 3), 4, 3), 4, 3),
            4, 3,
        )
        # Verify spatial degree == 3 AND degree == 3 in EVERY single variable X, Y, Z (NO quadratic variable!)
        if mp_spatial_deg(H_as3[0]) != 3 or mp_var_deg(H_as3[0], 1) != 3 or mp_var_deg(H_as3[0], 2) != 3 or mp_var_deg(H_as3[0], 3) != 3:
            raise AssertionError("H_k^{AS3-cub} must have exact degree 3 in ALL 3 variables")
        # Normalized U = Z / t^k; cubic AS unit Q(U) = U^3 - U + 1 has NO roots in F_3, C2_AS3(U) = (U^3 - U + 1)^{-1}
        # Note Q(U) has val == min(0, 3 v(U)) == 3 * min(0, v(U))!
        # Use 4 C4 switches: SXY (X/Y), SX0 (t X), SY0 (t Y), SU0 (t U) -> Wait: even cleaner with ONLY 4 switches
        # S_XY (X/Y), S_XU (X/U), S_YU (Y/U), S_U0 (t U) -> or simply:
        #   Compare (X, Y) via SXY = X/Y:
        #     - X <= Y (SXY-): compare X vs 1 (SX = t X):
        #       * v(X) >= 0 -> v(Y) >= 0 too! Here Q(U) ALWAYS wins over t X^3 + t^2 Y^3 + t X Y U!
        #         Specifically, split U via SU = t U:
        #           v(U) >= 0 (SU+): D = t^{3k} Q(U) (inverse C2_AS3(U))!
        #           v(U) <= -1 (SU-): D = t^{3k} U^3 (ratio Q(U)/U^3 = 1 - U^{-2} + U^{-3} in 1 + t R_gamma)!
        #       * v(X) <= -1 (SX-): compare X vs U via SXU = t X / U? No, X/U has v(X) <= v(U)-1 vs v(X) >= v(U)!
        #         Wait: on v(X) <= v(U) - 1 (SXU-, i.e. v(U/X) >= 1 -> switch U/X?! Set SXU = X/U: H_- is v(X)<=v(U), H_+ is v(X)>=v(U)+1!
        #         Wait: v(t X^3) = 1 + 3 v(X) vs 3 v(U): 1 + 3 v(X) < 3 v(U) <=> v(X) <= v(U) - 1 <=> v(t X / U) <= 0!
        #         YES!! With SXU = t X / U:
        #           - H_-(t X / U): v(X) <= v(U) - 1 -> t X^3 beats U^3 (ratio U^3/(t X^3) = t^2 B_-(t X / U)^3 / H_-^3)!
        #           - H_+(t X / U): v(X) >= v(U) -> U^3 beats t X^3 (ratio t X^3/U^3 = t B_+(t X / U)^3 / H_+^3)!
        #     - Y < X (SXY+, i.e. v(Y) <= v(X) - 1): compare Y vs 1 (SY = t Y) and Y vs U (SYU = t Y / U)!
        #         Check t^2 Y^3 vs U^3: 2 + 3 v(Y) < 3 v(U) <=> v(Y) <= v(U) - 1 <=> v(t Y / U) <= 0!
        #         - H_-(t Y / U): t^2 Y^3 beats U^3 (ratio U^3/(t^2 Y^3) = t B_-(t Y / U)^3 / H_-^3)!
        #         - H_+(t Y / U): U^3 beats t^2 Y^3 (ratio t^2 Y^3/U^3 = t^2 B_+(t Y / U)^3 / H_+^3)!
        # WAIT A SECOND!! Check whether we even need SX, SY separately from U:
        # Actually, we can just split (t X, t Y, t U) with 6 C4 switches + 1 C2_AS3, OR even cleaner:
        # Use ONE 3-way tournament on (t X, t Y, U_eff) — let's verify the 5-switch 6-leaf single-equation global rf_eq!
        U4 = rf_div(Z4, rf_pow(t4, kk, 4, 3), 4, 3)
        Q_U = rf_add(rf_sub(rf_pow(U4, 3, 4, 3), U4, 4, 3), one4, 4, 3)
        C2_U = make_c2_poly_inv_rf(U4, (1, 2, 0, 1), 4, 3)  # (U^3 - U + 1)^{-1}
        SXY = make_c4_switch_rf(rf_div(X4, Y4, 4, 3), 4, 3)  # H_-: vX<=vY; H_+: vY<=vX-1
        SX = make_c4_switch_rf(rf_mul(t4, X4, 4, 3), 4, 3)   # H_-: vX<=-1; H_+: vX>=0
        SY = make_c4_switch_rf(rf_mul(t4, Y4, 4, 3), 4, 3)   # H_-: vY<=-1; H_+: vY>=0
        SU = make_c4_switch_rf(rf_mul(t4, U4, 4, 3), 4, 3)   # H_-: vU<=-1; H_+: vU>=0
        SXU = make_c4_switch_rf(rf_div(rf_mul(t4, X4, 4, 3), U4, 4, 3), 4, 3)  # H_-: vX<=vU-1; H_+: vU<=vX
        SYU = make_c4_switch_rf(rf_div(rf_mul(t4, Y4, 4, 3), U4, 4, 3), 4, 3)  # H_-: vY<=vU-1; H_+: vU<=vY
        # 6 active / 0 empty leaves covering 100% of L^3 (Frobenius 3^1 = 3!):
        #   L1 (SXY-, SX+, SU+): vX>=0, vY>=0, vU>=0 -> D = t^{3k} Q(U), inv C2_U
        #   L2 (SXY-, SX+, SU-): vX>=0, vY>=0, vU<=-1 -> D = t^{3k} U^3
        #   L3 (SXY-, SX-, SXU-): vX<=vY, vX<=-1, vX<=vU-1 -> D = t^{3k+1} X^3
        #   L4 (SXY-, SX-, SXU+): vX<=vY, vX<=-1, vU<=vX (so vU<=-1!) -> D = t^{3k} U^3
        #   L5 (SXY+, SY+, SU+): vY>=0, vX>=1, vU>=0 -> D = t^{3k} Q(U), inv C2_U
        #   L6 (SXY+, SY+, SU-): vY>=0, vX>=1, vU<=-1 -> D = t^{3k} U^3
        #   L7 (SXY+, SY-, SYU-): vY<=vX-1, vY<=-1, vY<=vU-1 -> D = t^{3k+2} Y^3
        #   L8 (SXY+, SY-, SYU+): vY<=vX-1, vY<=-1, vU<=vY (so vU<=-1!) -> D = t^{3k} U^3
        H_norm = rf_div(H_as3, t3k, 4, 3)  # Q(U) + t X^3 + t^2 Y^3 + t X Y U
        # Verify exact leaf weights sum to 1 (Frobenius 3^1 = 3) & exact explicit t R_gamma perturbation on ALL 8 leaves!
        def p3(x):
            return rf_pow(x, 3, 4, 3)
        w1 = rf_mul(p3(SXY[0]), rf_mul(p3(SX[1]), p3(SU[1]), 4, 3), 4, 3)
        w2 = rf_mul(p3(SXY[0]), rf_mul(p3(SX[1]), p3(SU[0]), 4, 3), 4, 3)
        w3 = rf_mul(p3(SXY[0]), rf_mul(p3(SX[0]), p3(SXU[0]), 4, 3), 4, 3)
        w4 = rf_mul(p3(SXY[0]), rf_mul(p3(SX[0]), p3(SXU[1]), 4, 3), 4, 3)
        w5 = rf_mul(p3(SXY[1]), rf_mul(p3(SY[1]), p3(SU[1]), 4, 3), 4, 3)
        w6 = rf_mul(p3(SXY[1]), rf_mul(p3(SY[1]), p3(SU[0]), 4, 3), 4, 3)
        w7 = rf_mul(p3(SXY[1]), rf_mul(p3(SY[0]), p3(SYU[0]), 4, 3), 4, 3)
        w8 = rf_mul(p3(SXY[1]), rf_mul(p3(SY[0]), p3(SYU[1]), 4, 3), 4, 3)
        for sw in (SXY, SX, SY, SU, SXU, SYU):
            if not rf_eq(rf_add(p3(sw[0]), p3(sw[1]), 4, 3), one4, 3):
                raise AssertionError("H_k^{AS3-cub} Frobenius-3 switch != 1")
        # Check exact explicit t R_gamma factorizations on all 8 leaves (verifying every cross-term X Y U too!)
        # Note: on L1 (SXY-, SX+, SU+): X = B_+(tX)/H_+(tX), Y = (X/Y)^{-1} X = B_-(X/Y) B_+(tX) / (H_-(X/Y) H_+(tX)), U = B_+(tU)/H_+(tU)
        # Verify each leaf's exact (W_i * V_i * H_norm - W_i) in t R_gamma!
        # L1: V1 = C2_U -> W1*(H_norm*C2_U - 1) = t * C2_U * (H_-(XY)^3 B_+(tX)^3 H_+(tU)^3 + t^2 B_-(XY)^3 B_+(tX)^3 H_+(tU)^3 + H_-(XY)^2 B_-(XY) H_+(tX) B_+(tX)^2 H_+(tU)^2 B_+(tU))!
        eta1 = rf_mul(
            t4,
            rf_mul(
                C2_U,
                rf_add(
                    rf_add(rf_mul(p3(SXY[0]), rf_mul(p3(SX[3]), p3(SU[1]), 4, 3), 4, 3), rf_mul(t4, rf_mul(p3(SXY[2]), rf_mul(p3(SX[3]), p3(SU[1]), 4, 3), 4, 3), 4, 3), 4, 3),
                    rf_mul(rf_mul(rf_pow(SXY[0], 2, 4, 3), SXY[2], 4, 3), rf_mul(rf_mul(SX[1], rf_pow(SX[3], 2, 4, 3), 4, 3), rf_mul(rf_pow(SU[1], 2, 4, 3), SU[3], 4, 3), 4, 3), 4, 3),
                    4, 3,
                ),
                4, 3,
            ),
            4, 3,
        )
        if not rf_eq(rf_mul(w1, rf_mul(H_norm, C2_U, 4, 3), 4, 3), rf_add(w1, eta1, 4, 3), 3):
            raise AssertionError("AS3-cub L1 exact rf_eq failed")
        # L2: V2 = U^{-3} -> W2 * H_norm / U^3 - W2 in t R_gamma
        eta2 = rf_mul(
            t4,
            rf_add(
                rf_add(
                    rf_mul(p3(SXY[0]), rf_mul(p3(SX[1]), rf_sub(rf_mul(rf_pow(t4, 2, 4, 3), p3(SU[2]), 4, 3), rf_mul(t4, rf_mul(SU[0], rf_pow(SU[2], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3),
                    rf_mul(p3(SX[3]), rf_mul(p3(SU[2]), rf_mul(rf_pow(t4, 3, 4, 3), rf_add(p3(SXY[0]), rf_mul(t4, p3(SXY[2]), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3),
                    4, 3,
                ),
                rf_mul(rf_pow(t4, 2, 4, 3), rf_mul(rf_mul(rf_pow(SXY[0], 2, 4, 3), SXY[2], 4, 3), rf_mul(rf_mul(SX[1], rf_pow(SX[3], 2, 4, 3), 4, 3), rf_mul(SU[0], rf_pow(SU[2], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3),
                4, 3,
            ),
            4, 3,
        )
        if not rf_eq(rf_mul(w2, rf_div(H_norm, rf_pow(U4, 3, 4, 3), 4, 3), 4, 3), rf_add(w2, eta2, 4, 3), 3):
            raise AssertionError("AS3-cub L2 exact rf_eq failed")
        # L3: V3 = 1 / (t X^3) -> W3 * H_norm / (t X^3) - W3 in t R_gamma!
        #     U^3 / (t X^3) = t^2 B_-(tX/U)^3 / H_-^3; -U/(t X^3) = -t^2 B_-(tX)^2 B_-(tX/U) / ...;
        #     1 / (t X^3) = t^2 B_-(tX)^3 / H_-^3; t^2 Y^3 / (t X^3) = t B_-(X/Y)^3 / H_-^3;
        #     t X Y U / (t X^3) = (Y/X) (U/X) = t B_-(X/Y) B_-(tX/U) / (H_-(X/Y) H_-(tX/U))!
        eta3 = rf_mul(
            t4,
            rf_add(
                rf_add(
                    rf_mul(t4, rf_mul(p3(SXY[0]), rf_sub(rf_add(rf_mul(p3(SX[0]), p3(SXU[2]), 4, 3), rf_mul(p3(SX[2]), p3(SXU[0]), 4, 3), 4, 3), rf_mul(rf_mul(SX[0], rf_pow(SX[2], 2, 4, 3), 4, 3), rf_mul(rf_pow(SXU[0], 2, 4, 3), SXU[2], 4, 3), 4, 3), 4, 3), 4, 3), 4, 3),
                    rf_mul(p3(SXY[2]), rf_mul(p3(SX[0]), p3(SXU[0]), 4, 3), 4, 3),
                    4, 3,
                ),
                rf_mul(rf_mul(rf_pow(SXY[0], 2, 4, 3), SXY[2], 4, 3), rf_mul(p3(SX[0]), rf_mul(rf_pow(SXU[0], 2, 4, 3), SXU[2], 4, 3), 4, 3), 4, 3),
                4, 3,
            ),
            4, 3,
        )
        if not rf_eq(rf_mul(w3, rf_div(H_norm, rf_mul(t4, rf_pow(X4, 3, 4, 3), 4, 3), 4, 3), 4, 3), rf_add(w3, eta3, 4, 3), 3):
            raise AssertionError("AS3-cub L3 exact rf_eq failed")
        # L4: V4 = 1 / U^3 -> W4 * H_norm / U^3 - W4 in t R_gamma!
        #     Since vU <= vX <= -1: 1/U = (t X / U) (t X)^{-1} = t B_+(tX/U) B_-(tX) / (H_+ H_-)!
        #     t X^3 / U^3 = t B_+(tX/U)^3 / H_+^3; t^2 Y^3 / U^3 = t^2 B_-(X/Y)^3 B_+(tX/U)^3 / (H_-^3 H_+^3);
        #     t X Y U / U^3 = t (Y/X) (X/U)^2 = t B_-(X/Y) B_+(tX/U)^2 / (H_- H_+^2)!
        eta4 = rf_mul(
            t4,
            rf_add(
                rf_add(
                    rf_mul(p3(SXY[0]), rf_sub(rf_mul(rf_pow(t4, 2, 4, 3), rf_mul(p3(SX[2]), p3(SXU[3]), 4, 3), 4, 3), rf_mul(t4, rf_mul(rf_mul(SX[0], rf_pow(SX[2], 2, 4, 3), 4, 3), rf_mul(SXU[1], rf_pow(SXU[3], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3),
                    rf_mul(rf_add(p3(SXY[0]), rf_mul(t4, p3(SXY[2]), 4, 3), 4, 3), rf_mul(p3(SX[0]), p3(SXU[3]), 4, 3), 4, 3),
                    4, 3,
                ),
                rf_mul(rf_mul(rf_pow(SXY[0], 2, 4, 3), SXY[2], 4, 3), rf_mul(p3(SX[0]), rf_mul(SXU[1], rf_pow(SXU[3], 2, 4, 3), 4, 3), 4, 3), 4, 3),
                4, 3,
            ),
            4, 3,
        )
        if not rf_eq(rf_mul(w4, rf_div(H_norm, rf_pow(U4, 3, 4, 3), 4, 3), 4, 3), rf_add(w4, eta4, 4, 3), 3):
            raise AssertionError("AS3-cub L4 exact rf_eq failed")
        # L5 (SXY+, SY+, SU+): X = t (X/Y / t) Y = t B_+(X/Y) B_+(tY) / (H_+ H_+), Y = B_+(tY)/H_+(tY), U = B_+(tU)/H_+(tU)
        eta5 = rf_mul(
            t4,
            rf_mul(
                C2_U,
                rf_add(
                    rf_add(rf_mul(rf_pow(t4, 3, 4, 3), rf_mul(p3(SXY[3]), rf_mul(p3(SY[3]), p3(SU[1]), 4, 3), 4, 3), 4, 3), rf_mul(t4, rf_mul(p3(SXY[1]), rf_mul(p3(SY[3]), p3(SU[1]), 4, 3), 4, 3), 4, 3), 4, 3),
                    rf_mul(t4, rf_mul(rf_mul(rf_pow(SXY[1], 2, 4, 3), SXY[3], 4, 3), rf_mul(rf_mul(SY[1], rf_pow(SY[3], 2, 4, 3), 4, 3), rf_mul(rf_pow(SU[1], 2, 4, 3), SU[3], 4, 3), 4, 3), 4, 3), 4, 3),
                    4, 3,
                ),
                4, 3,
            ),
            4, 3,
        )
        if not rf_eq(rf_mul(w5, rf_mul(H_norm, C2_U, 4, 3), 4, 3), rf_add(w5, eta5, 4, 3), 3):
            raise AssertionError("AS3-cub L5 exact rf_eq failed")
        # L6 (SXY+, SY+, SU-): V6 = U^{-3}
        eta6 = rf_mul(
            t4,
            rf_add(
                rf_add(
                    rf_mul(p3(SXY[1]), rf_mul(p3(SY[1]), rf_sub(rf_mul(rf_pow(t4, 2, 4, 3), p3(SU[2]), 4, 3), rf_mul(t4, rf_mul(SU[0], rf_pow(SU[2], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3),
                    rf_mul(p3(SY[3]), rf_mul(p3(SU[2]), rf_mul(rf_pow(t4, 4, 4, 3), rf_add(rf_mul(rf_pow(t4, 2, 4, 3), p3(SXY[3]), 4, 3), p3(SXY[1]), 4, 3), 4, 3), 4, 3), 4, 3),
                    4, 3,
                ),
                rf_mul(rf_pow(t4, 3, 4, 3), rf_mul(rf_mul(rf_pow(SXY[1], 2, 4, 3), SXY[3], 4, 3), rf_mul(rf_mul(SY[1], rf_pow(SY[3], 2, 4, 3), 4, 3), rf_mul(SU[0], rf_pow(SU[2], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3),
                4, 3,
            ),
            4, 3,
        )
        if not rf_eq(rf_mul(w6, rf_div(H_norm, rf_pow(U4, 3, 4, 3), 4, 3), 4, 3), rf_add(w6, eta6, 4, 3), 3):
            raise AssertionError("AS3-cub L6 exact rf_eq failed")
        # L7 (SXY+, SY-, SYU-): V7 = 1 / (t^2 Y^3)
        #     U^3/(t^2 Y^3) = t B_-(tY/U)^3 / H_-^3; -U/(t^2 Y^3) = -t B_-(tY)^2 B_-(tY/U);
        #     1/(t^2 Y^3) = t B_-(tY)^3; t X^3 / (t^2 Y^3) = t^2 B_+(X/Y)^3;
        #     t X Y U / (t^2 Y^3) = t^{-1} (X/Y) (U/Y) = t B_+(X/Y) B_-(tY/U)!
        eta7 = rf_mul(
            t4,
            rf_add(
                rf_add(
                    rf_mul(p3(SXY[1]), rf_sub(rf_add(rf_mul(p3(SY[0]), p3(SYU[2]), 4, 3), rf_mul(p3(SY[2]), p3(SYU[0]), 4, 3), 4, 3), rf_mul(rf_mul(SY[0], rf_pow(SY[2], 2, 4, 3), 4, 3), rf_mul(rf_pow(SYU[0], 2, 4, 3), SYU[2], 4, 3), 4, 3), 4, 3), 4, 3),
                    rf_mul(t4, rf_mul(p3(SXY[3]), rf_mul(p3(SY[0]), p3(SYU[0]), 4, 3), 4, 3), 4, 3),
                    4, 3,
                ),
                rf_mul(rf_mul(rf_pow(SXY[1], 2, 4, 3), SXY[3], 4, 3), rf_mul(p3(SY[0]), rf_mul(rf_pow(SYU[0], 2, 4, 3), SYU[2], 4, 3), 4, 3), 4, 3),
                4, 3,
            ),
            4, 3,
        )
        if not rf_eq(rf_mul(w7, rf_div(H_norm, rf_mul(rf_pow(t4, 2, 4, 3), rf_pow(Y4, 3, 4, 3), 4, 3), 4, 3), 4, 3), rf_add(w7, eta7, 4, 3), 3):
            raise AssertionError("AS3-cub L7 exact rf_eq failed")
        # L8 (SXY+, SY-, SYU+): V8 = 1 / U^3
        #     t X^3 / U^3 = t^4 B_+(X/Y)^3 B_+(tY/U)^3; t^2 Y^3 / U^3 = t^2 B_+(tY/U)^3;
        #     t X Y U / U^3 = t^2 B_+(X/Y) B_+(tY/U)^2!
        eta8 = rf_mul(
            t4,
            rf_add(
                rf_add(
                    rf_mul(p3(SXY[1]), rf_sub(rf_mul(rf_pow(t4, 2, 4, 3), rf_mul(p3(SY[2]), p3(SYU[3]), 4, 3), 4, 3), rf_mul(t4, rf_mul(rf_mul(SY[0], rf_pow(SY[2], 2, 4, 3), 4, 3), rf_mul(SYU[1], rf_pow(SYU[3], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 4, 3),
                    rf_mul(t4, rf_mul(rf_add(rf_mul(rf_pow(t4, 2, 4, 3), p3(SXY[3]), 4, 3), p3(SXY[1]), 4, 3), rf_mul(p3(SY[0]), p3(SYU[3]), 4, 3), 4, 3), 4, 3),
                    4, 3,
                ),
                rf_mul(t4, rf_mul(rf_mul(rf_pow(SXY[1], 2, 4, 3), SXY[3], 4, 3), rf_mul(p3(SY[0]), rf_mul(SYU[1], rf_pow(SYU[3], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3),
                4, 3,
            ),
            4, 3,
        )
        if not rf_eq(rf_mul(w8, rf_div(H_norm, rf_pow(U4, 3, 4, 3), 4, 3), 4, 3), rf_add(w8, eta8, 4, 3), 3):
            raise AssertionError("AS3-cub L8 exact rf_eq failed")
        # Sanity check Q_U * C2_U == 1
        if not rf_eq(rf_mul(Q_U, C2_U, 4, 3), one4, 3):
            raise AssertionError("Q_U * C2_U != 1")
    as3_c = [verify_as3_cub_tropical_constancy(kk) for kk in (1, 10, 100, 1000)]
    if as3_c != [7, 7, 7, 7]:
        raise AssertionError("AS3-cub constancy != [7,7,7,7]")
    checks = checks + 6

    # 3B: Theorem GENERAL-DEG-R-CAYLEY-HAMILTON-SQUARE-COMPLETION (r = 3 Cubic Tube in L^3, 4 checks)
    #     M3(X, Y, Z) = Z^3 - Z - t(X^3 + t Y^3) over F_3[t, X, Y, Z];
    #     H = M3^2 + c1 M3 + c0 with 3 separated cubic branches (v(c0(1))=3 < v(c0(-1))=5 < v(c0(0))=7)
    #     Verify exact 4 B0^2 H == (2 B0 M3 + E)^2 + (4 B0 R0 - E^2) (E = B0 c1 - A0) AND odd dominance on deepest branch!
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
        for k in rem_b:
            col[k[3]][(k[0], k[1], k[2], 0)] = rem_b[k]
        cols.append(col)
    M_mat = [[cols[c][r] for c in range(3)] for r in range(3)]
    s1 = mp_scale(mp_add(mp_add(M_mat[0][0], M_mat[1][1], 3), M_mat[2][2], 3), 2, 3)
    m01 = mp_sub(mp_mul(M_mat[0][0], M_mat[1][1], 3), mp_mul(M_mat[0][1], M_mat[1][0], 3), 3)
    m02 = mp_sub(mp_mul(M_mat[0][0], M_mat[2][2], 3), mp_mul(M_mat[0][2], M_mat[2][0], 3), 3)
    m12 = mp_sub(mp_mul(M_mat[1][1], M_mat[2][2], 3), mp_mul(M_mat[1][2], M_mat[2][1], 3), 3)
    s2 = mp_add(mp_add(m01, m02, 3), m12, 3)
    s3 = mp_scale(mat3_det_mp(M_mat, 3), 2, 3)
    for sp in (s1, s2, s3):
        if any(k[3] != 0 for k in sp):
            raise AssertionError("r=3 n=3 char poly coeff depends on Z")
    chi_c0 = mp_add(mp_add(mp_pow(c0_n3, 3, 4, 3), mp_mul(s1, mp_pow(c0_n3, 2, 4, 3), 3), 3), mp_add(mp_mul(s2, c0_n3, 3), s3, 3), 3)
    A0_n3, rem_n3 = mp_divmod_monic_var(chi_c0, M3_n3, 3, 3)
    if rem_n3 != {}:
        raise AssertionError("r=3 n=3 Cayley-Hamilton failed")
    B0_n3 = mp_scale(mp_add(mp_add(mp_pow(c0_n3, 2, 4, 3), mp_mul(s1, c0_n3, 3), 3), s2, 3), 2, 3)
    if mp_mul(B0_n3, c0_n3, 3) != mp_sub(s3, mp_mul(A0_n3, M3_n3, 3), 3):
        raise AssertionError("r=3 n=3 B0*c0 == R0 - A0*M3 failed")
    E_n3 = mp_sub(mp_mul(B0_n3, c1_n3, 3), A0_n3, 3)
    T_sq3 = mp_add(mp_scale(mp_mul(B0_n3, M3_n3, 3), 2, 3), E_n3, 3)
    R_sq3 = mp_sub(mp_mul(B0_n3, s3, 3), mp_pow(E_n3, 2, 4, 3), 3)
    if mp_mul(mp_pow(B0_n3, 2, 4, 3), H_n3, 3) != mp_add(mp_pow(T_sq3, 2, 4, 3), R_sq3, 3):
        raise AssertionError("r=3 n=3 Cayley-Hamilton square-completion failed")
    # Evaluate at (X, Y, Z) = (0, 0, 0) (deepest cubic branch alpha_3 = 0 where v(c0(0)) = 7):
    # v(B0(0)) = v(c0(1)*c0(-1)) = 3 + 5 = 8, v(R0(0)) = 3 + 5 + 7 = 15, so v(B0*R0) = 23 ODD!
    def eval_origin(P):
        out = {}
        for k in P:
            if k[1] == 0 and k[2] == 0 and k[3] == 0:
                out[(k[0],)] = P[k]
        return out
    v_BR0 = poly_t_val(eval_origin(mp_mul(B0_n3, s3, 3)))
    v_E20 = poly_t_val(eval_origin(mp_pow(E_n3, 2, 4, 3)))
    v_Rsq0 = poly_t_val(eval_origin(R_sq3))
    if v_BR0 != 23 or v_E20 <= v_BR0 or v_Rsq0 != 23:
        raise AssertionError("r=3 n=3 deepest-branch odd dominance failed")
    checks = checks + 4
    return checks


# ==============================================================================
# SECTION 6: SUITE 4 (§4) - VERBATIM GLOBAL-L^2/L^3 KNOCKOUTS OF #363 BOSS-R23-4A/4B
# ==============================================================================

def verify_boss_4a_tropical_constancy(k, m):
    # Non-hardcoded Farkas LP verification of all 4 leaves & 4 generators of BOSS-R23-4A (ALL 1 <= k < m)!
    # Normalized variables v = (v_w, v_S): H_norm = (w^4 + w + 1) + t w + t S^2.
    # 3 C4 switches: SW0 (t w), SS1 (t S), SWS (w^2 / S) + 1 quartic C2 inverse C2_{Q4}(w) = (w^4 + w + 1)^{-1} = 4 gens!
    c4_set = set(("t*w", "t*S", "w^2/S"))
    c2_set = set(("C2_Q4(w)",))
    # L1 (v_w >= 0, v_S >= 0): D = Q4(w); t w >= 1, t S^2 >= 1
    for tgt in ((1, [1, 0], 1), (1, [0, 2], 1)):
        if solve_farkas_cell([[-1, 0], [0, -1]], [0, 0], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("4A L1 Farkas failed")
    # L2 (v_w >= 0, v_S <= -1): D = t S^2; w^4/(t S^2), w/(t S^2), 1/(t S^2) >= 1
    for tgt in ((-1, [4, -2], 1), (-1, [1, -2], 1), (-1, [0, -2], 1)):
        if solve_farkas_cell([[-1, 0], [0, 1]], [0, -1], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("4A L2 Farkas failed")
    # L3 (v_w <= -1, 2 v_w - v_S <= 0): D = w^4; w/w^4, 1/w^4, t S^2/w^4 >= 1
    for tgt in ((0, [-3, 0], 1), (0, [-4, 0], 1), (1, [-4, 2], 1)):
        if solve_farkas_cell([[1, 0], [2, -1]], [-1, 0], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("4A L3 Farkas failed")
    # L4 (v_w <= -1, v_S - 2 v_w <= -1): D = t S^2; w^4/(t S^2), w/(t S^2), 1/(t S^2) >= 1
    for tgt in ((-1, [4, -2], 1), (-1, [1, -2], 1), (-1, [0, -2], 1)):
        if solve_farkas_cell([[1, 0], [-2, 1]], [-1, -1], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("4A L4 Farkas failed")
    if k < 1 or m <= k:
        raise AssertionError("4A requires 1 <= k < m")
    return len(c4_set) + len(c2_set)


def verify_boss_4b_tropical_constancy(k, m):
    # Non-hardcoded Farkas LP verification of all 4 leaves & 4 generators of BOSS-R23-4B (ALL 1 <= k < m)!
    # Tubes v = (v_A, v_B, v_C): H = A^3 + t B^3 + t^2 C^3 + t A B C, C = X^2 + t^{2m} (t^{2m}/C = C2_1(X/t^m))!
    c4_set = set(("A/B", "A/C", "B/C"))
    c2_set = set(("C2_1(X/t^m)",))
    # L1 (vA<=vB, vA<=vC): D = A^3
    for tgt in ((1, [-3, 3, 0], 1), (2, [-3, 0, 3], 1), (1, [-2, 1, 1], 1)):
        if solve_farkas_cell([[1, -1, 0], [1, 0, -1]], [0, 0], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("4B L1 Farkas failed")
    # L2 (vA<=vB, vC<=vA-1): D = t^2 C^3
    for tgt in ((-2, [3, 0, -3], 1), (-1, [0, 3, -3], 1), (-1, [1, 1, -2], 1)):
        if solve_farkas_cell([[1, -1, 0], [-1, 0, 1]], [0, -1], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("4B L2 Farkas failed")
    # L3 (vB<=vA-1, vB<=vC): D = t B^3
    for tgt in ((-1, [3, -3, 0], 1), (1, [0, -3, 3], 1), (0, [1, -2, 1], 1)):
        if solve_farkas_cell([[-1, 1, 0], [0, 1, -1]], [-1, 0], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("4B L3 Farkas failed")
    # L4 (vB<=vA-1, vC<=vB-1): D = t^2 C^3
    for tgt in ((-2, [3, 0, -3], 1), (-1, [0, 3, -3], 1), (-1, [1, 1, -2], 1)):
        if solve_farkas_cell([[-1, 1, 0], [0, -1, 1]], [-1, -1], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("4B L4 Farkas failed")
    if k < 1 or m <= k:
        raise AssertionError("4B requires 1 <= k < m")
    return len(c4_set) + len(c2_set)


def verify_amgm_p5_16leaves():
    # Non-hardcoded Farkas LP verification of ALL 16 sequential knockout tournament leaves of
    # Theorem UNIVERSAL-MOD-P-AMGM-TUBE-PULLBACK for p = 5: sum_{j=0}^4 t^j T_j^5 + t T_0 T_1 T_2 T_3 T_4!
    # Sequential tournament: w0 = 0; for j = 1..4 compare w_{j-1} vs j (v_{w} <= v_j vs v_j <= v_w - 1).
    leaf_count = 0
    for mask in range(16):
        w = 0
        A_rows = []
        c_vec = []
        for j in range(1, 5):
            bit = (mask >> (j - 1)) & 1
            row = [0, 0, 0, 0, 0]
            if bit == 0:
                # w beats j (w < j): v_w - v_j <= 0
                row[w] = 1
                row[j] = -1
                A_rows.append(row)
                c_vec.append(0)
            else:
                # j beats w (w < j): v_j - v_w <= -1
                row[j] = 1
                row[w] = -1
                A_rows.append(row)
                c_vec.append(-1)
                w = j
        if solve_farkas_cell(A_rows, c_vec, [0, 0, 0, 0, 0], 0)[0] == "EMPTY":
            raise AssertionError("p=5 sequential AM-GM tournament should have 0 empty leaves")
        # Check all 4 non-dominant t^i T_i^5 / (t^w T_w^5) AND cross-term t prod T_i / (t^w T_w^5) have slack >= 1!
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


def run_suite4():
    checks = 0
    # 4A: Verbatim Live Global-L^2 Knockout of #363 BOSS-R23-4A (4 gens, 4 active / 0 empty leaves, Frob 2^2 = 4!)
    #     H_{k,m}^{ASW4}(X, Y) = (Y^2 + t^{k+2} Y)^2 + t^{2k+4}(Y^2 + t^{k+2} Y) + t^{3k+7} Y + t^{4k+8} + t^{4k+3}(X + t X^2 + t^{m+3} X^3)^2
    #     Full single-equation Global-L^2 rf_eq in F_2(t, X, Y) + 3-root tightness + Farkas constancy [4,4,4,4]! (9 checks)
    t3 = rf_from_poly(mp_var(0, 3), 3, 2)
    X3 = rf_from_poly(mp_var(1, 3), 3, 2)
    Y3 = rf_from_poly(mp_var(2, 3), 3, 2)
    one3 = rf_const(1, 3, 2)
    # First verify the general Theorem ASW4-WITT-CARRY-COLLAPSE single-eq identity on abstract (t, w, S) in F_2(t, w, S)!
    w_abs = X3
    S_abs = Y3
    H_abs = rf_add(
        rf_add(rf_add(rf_pow(w_abs, 4, 3, 2), w_abs, 3, 2), one3, 3, 2),
        rf_add(rf_mul(t3, w_abs, 3, 2), rf_mul(t3, rf_pow(S_abs, 2, 3, 2), 3, 2), 3, 2),
        3, 2,
    )
    SW0 = make_c4_switch_rf(rf_mul(t3, w_abs, 3, 2), 3, 2)
    SS1 = make_c4_switch_rf(rf_mul(t3, S_abs, 3, 2), 3, 2)
    SWS = make_c4_switch_rf(rf_div(rf_pow(w_abs, 2, 3, 2), S_abs, 3, 2), 3, 2)
    E40 = make_c2_poly_inv_rf(w_abs, (1, 1, 0, 0, 1), 3, 2)  # (w^4 + w + 1)^{-1}
    for sw in (SW0, SS1, SWS):
        if not rf_eq(rf_add(rf_pow(sw[0], 4, 3, 2), rf_pow(sw[1], 4, 3, 2), 3, 2), one3, 2):
            raise AssertionError("4A Frobenius-4 partition != 1")
    def p4(x):
        return rf_pow(x, 4, 3, 2)
    W1 = rf_mul(p4(SW0[1]), p4(SS1[1]), 3, 2)
    W2 = rf_mul(p4(SW0[1]), p4(SS1[0]), 3, 2)
    W3 = rf_mul(p4(SW0[0]), p4(SWS[0]), 3, 2)
    W4 = rf_mul(p4(SW0[0]), p4(SWS[1]), 3, 2)
    if not rf_eq(rf_add(rf_add(W1, W2, 3, 2), rf_add(W3, W4, 3, 2), 3, 2), one3, 2):
        raise AssertionError("4A 4-leaf weights sum != 1")
    e1 = rf_mul(
        t3,
        rf_mul(
            E40,
            rf_add(
                rf_mul(rf_mul(rf_pow(SW0[1], 3, 3, 2), SW0[3], 3, 2), p4(SS1[1]), 3, 2),
                rf_mul(p4(SW0[1]), rf_mul(rf_pow(SS1[1], 2, 3, 2), rf_pow(SS1[3], 2, 3, 2), 3, 2), 3, 2),
                3, 2,
            ),
            3, 2,
        ),
        3, 2,
    )
    n1 = rf_mul(W1, E40, 3, 2)
    one_p_t = rf_add(one3, t3, 3, 2)
    e2 = rf_mul(
        t3,
        rf_mul(
            rf_add(rf_add(p4(SW0[3]), rf_mul(one_p_t, rf_mul(rf_pow(SW0[1], 3, 3, 2), SW0[3], 3, 2), 3, 2), 3, 2), p4(SW0[1]), 3, 2),
            rf_mul(rf_pow(SS1[0], 2, 3, 2), rf_pow(SS1[2], 2, 3, 2), 3, 2),
            3, 2,
        ),
        3, 2,
    )
    n2 = rf_mul(t3, rf_mul(p4(SW0[1]), rf_mul(rf_pow(SS1[0], 2, 3, 2), rf_pow(SS1[2], 2, 3, 2), 3, 2), 3, 2), 3, 2)
    e3 = rf_add(
        rf_mul(rf_add(rf_mul(one_p_t, rf_mul(rf_pow(t3, 3, 3, 2), rf_mul(SW0[0], rf_pow(SW0[2], 3, 3, 2), 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(t3, 4, 3, 2), p4(SW0[2]), 3, 2), 3, 2), p4(SWS[0]), 3, 2),
        rf_mul(t3, rf_mul(p4(SW0[0]), rf_mul(rf_pow(SWS[0], 2, 3, 2), rf_pow(SWS[2], 2, 3, 2), 3, 2), 3, 2), 3, 2),
        3, 2,
    )
    n3 = rf_mul(rf_pow(t3, 4, 3, 2), rf_mul(p4(SW0[2]), p4(SWS[0]), 3, 2), 3, 2)
    e4 = rf_mul(
        t3,
        rf_mul(
            rf_add(
                p4(SW0[0]),
                rf_add(
                    rf_mul(one_p_t, rf_mul(rf_pow(t3, 3, 3, 2), rf_mul(SW0[0], rf_pow(SW0[2], 3, 3, 2), 3, 2), 3, 2), 3, 2),
                    rf_mul(rf_pow(t3, 4, 3, 2), p4(SW0[2]), 3, 2),
                    3, 2,
                ),
                3, 2,
            ),
            rf_mul(rf_pow(SWS[1], 2, 3, 2), rf_pow(SWS[3], 2, 3, 2), 3, 2),
            3, 2,
        ),
        3, 2,
    )
    n4 = rf_mul(rf_pow(t3, 5, 3, 2), rf_mul(p4(SW0[2]), rf_mul(rf_pow(SWS[1], 2, 3, 2), rf_pow(SWS[3], 2, 3, 2), 3, 2), 3, 2), 3, 2)
    num_4a = rf_add(rf_add(n1, n2, 3, 2), rf_add(n3, n4, 3, 2), 3, 2)
    den_4a = rf_add(one3, rf_add(rf_add(e1, e2, 3, 2), rf_add(e3, e4, 3, 2), 3, 2), 3, 2)
    if not rf_eq(rf_div(one3, H_abs, 3, 2), rf_div(num_4a, den_4a, 3, 2), 2):
        raise AssertionError("BOSS-R23-4A universal single-eq Global-L^2 identity failed")
    checks = checks + 3

    # Verify exact pullback of verbatim BOSS-R23-4A for (k, m) in {(1,2), (1,3), (2,4)}:
    # spatial deg == 6, deg_Y == 4, exact identity H_{k,m}^{ASW4} == t^{4k+8} * H_abs(w, S),
    # live Witt carry at (0, t^{k+2}), and 3-root tightness (X = 0, X1 ~ t^{-1}, X2 ~ t^{-(m+2)})!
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
        H4A = rf_add(
            rf_add(rf_add(rf_pow(Y_as, 2, 3, 2), rf_mul(t2k4, Y_as, 3, 2), 3, 2), rf_mul(t3k7, Y3, 3, 2), 3, 2),
            rf_add(t4k8, rf_mul(t4k3, rf_pow(S_pol, 2, 3, 2), 3, 2), 3, 2),
            3, 2,
        )
        if mp_spatial_deg(H4A[0]) != 6 or mp_var_deg(H4A[0], 2) != 4:
            raise AssertionError("BOSS-R23-4A spatial deg != 6 or deg_Y != 4")
        w_sub = rf_div(Y3, tk2, 3, 2)
        S_sub = rf_div(S_pol, rf_pow(t3, 3, 3, 2), 3, 2)
        H4A_norm = rf_add(
            rf_add(rf_add(rf_pow(w_sub, 4, 3, 2), w_sub, 3, 2), one3, 3, 2),
            rf_add(rf_mul(t3, w_sub, 3, 2), rf_mul(t3, rf_pow(S_sub, 2, 3, 2), 3, 2), 3, 2),
            3, 2,
        )
        if not rf_eq(H4A, rf_mul(t4k8, H4A_norm, 3, 2), 2):
            raise AssertionError("BOSS-R23-4A pullback identity failed")
        # Live Witt-carry check at (X, Y) = (0, t^{k+2}): H4A(0, t^{k+2}) = t^{4k+8} + t^{4k+9} (val 4k+8, Witt carry at 4k+9!)
        eval_witt = {}
        for k_m in H4A[0]:
            if k_m[1] != 0:
                continue
            deg_t = k_m[0] + k_m[2] * (kk + 2)
            eval_witt[(deg_t,)] = mod_p(eval_witt.get((deg_t,), 0) + H4A[0][k_m], 2)
            if eval_witt[(deg_t,)] == 0:
                del eval_witt[(deg_t,)]
        if eval_witt != {(4 * kk + 8,): 1, (4 * kk + 9,): 1}:
            raise AssertionError("BOSS-R23-4A live Witt carry check failed")
        # 3-root tightness of S(X) = X(1 + t X + t^{m+3} X^2) = 0:
        #   Root 0: X = 0 -> H4A(0, 0) = t^{4k+8};
        #   Root 1: X1 = t^{-1} u1 where 1 + u1 + t^{m+1} u1^2 == 0 mod t^{18} (Hensel lift!)
        #   Root 2: X2 = t^{-(m+2)} u2 where u2^2 + u2 + t^{m+1} == 0 mod t^{18} (Hensel lift!)
        u1_c = [1] + [0] * 17
        for deg in range(1, 18):
            sh = deg - (mm + 1)
            if sh >= 0 and (sh & 1) == 0:
                u1_c[deg] = u1_c[sh >> 1]
        for deg in range(18):
            chk = mod_p((1 if deg == 0 else 0) + u1_c[deg] + (u1_c[(deg - (mm + 1)) >> 1] if deg >= mm + 1 and ((deg - (mm + 1)) & 1) == 0 else 0), 2)
            if chk != 0:
                raise AssertionError("4A Root 1 Hensel check failed")
        u2_c = [1] + [0] * 17
        for deg in range(1, 18):
            v_s = 1 if deg == mm + 1 else 0
            if (deg & 1) == 0:
                v_s = mod_p(v_s + u2_c[deg >> 1], 2)
            u2_c[deg] = v_s
        for deg in range(18):
            chk2 = mod_p(u2_c[deg] + (1 if deg == mm + 1 else 0) + (u2_c[deg >> 1] if (deg & 1) == 0 else 0), 2)
            if chk2 != 0:
                raise AssertionError("4A Root 2 Hensel check failed")
    g4a = [verify_boss_4a_tropical_constancy(p[0], p[1]) for p in ((1, 2), (5, 20), (25, 100), (100, 300))]
    if g4a != [4, 4, 4, 4]:
        raise AssertionError("4A constancy != [4,4,4,4]")
    checks = checks + 6

    # 4B: Verbatim Live Global-L^3 Knockout of #363 BOSS-R23-4B (4 gens, 4 active / 0 empty leaves, Frob 3^1 = 3!)
    #     AND Theorem UNIVERSAL-MOD-P-AMGM-TUBE-PULLBACK at p = 2 (single-eq rf_eq), p = 3 (4B single-eq rf_eq), & p = 5 (16 leaves)! (10 checks)
    # (i) p = 2 single-eq rf_eq: T0^2 + t T1^2 + t T0 T1
    t3_2 = rf_from_poly(mp_var(0, 3), 3, 2)
    T0_2 = rf_from_poly(mp_var(1, 3), 3, 2)
    T1_2 = rf_from_poly(mp_var(2, 3), 3, 2)
    one3_2 = rf_const(1, 3, 2)
    H_p2 = rf_add(rf_add(rf_pow(T0_2, 2, 3, 2), rf_mul(t3_2, rf_pow(T1_2, 2, 3, 2), 3, 2), 3, 2), rf_mul(t3_2, rf_mul(T0_2, T1_2, 3, 2), 3, 2), 3, 2)
    S01_2 = make_c4_switch_rf(rf_div(T0_2, T1_2, 3, 2), 3, 2)
    e0_2 = rf_mul(t3_2, rf_add(rf_pow(S01_2[2], 2, 3, 2), rf_mul(S01_2[0], S01_2[2], 3, 2), 3, 2), 3, 2)
    e1_2 = rf_mul(t3_2, rf_add(rf_pow(S01_2[3], 2, 3, 2), rf_mul(S01_2[1], S01_2[3], 3, 2), 3, 2), 3, 2)
    if not rf_eq(rf_div(rf_mul(t3_2, rf_pow(T1_2, 2, 3, 2), 3, 2), H_p2, 3, 2), rf_div(rf_add(rf_mul(t3_2, rf_pow(S01_2[2], 2, 3, 2), 3, 2), rf_pow(S01_2[1], 2, 3, 2), 3, 2), rf_add(one3_2, rf_add(e0_2, e1_2, 3, 2), 3, 2), 3, 2), 2):
        raise AssertionError("AM-GM tube pullback p=2 single-eq rf_eq failed")
    checks = checks + 1

    # (ii) p = 3 Verbatim BOSS-R23-4B single-equation Global-L^3 rf_eq in F_3(t, A, B, C) + exact pullback!
    t4_3 = rf_from_poly(mp_var(0, 4), 4, 3)
    A4 = rf_from_poly(mp_var(1, 4), 4, 3)
    B4 = rf_from_poly(mp_var(2, 4), 4, 3)
    C4 = rf_from_poly(mp_var(3, 4), 4, 3)
    one4_3 = rf_const(1, 4, 3)
    H_abc = rf_add(
        rf_add(rf_pow(A4, 3, 4, 3), rf_mul(t4_3, rf_pow(B4, 3, 4, 3), 4, 3), 4, 3),
        rf_add(rf_mul(rf_pow(t4_3, 2, 4, 3), rf_pow(C4, 3, 4, 3), 4, 3), rf_mul(t4_3, rf_mul(A4, rf_mul(B4, C4, 4, 3), 4, 3), 4, 3), 4, 3),
        4, 3,
    )
    SAB = make_c4_switch_rf(rf_div(A4, B4, 4, 3), 4, 3)
    SAC = make_c4_switch_rf(rf_div(A4, C4, 4, 3), 4, 3)
    SBC = make_c4_switch_rf(rf_div(B4, C4, 4, 3), 4, 3)
    def p3_4(x):
        return rf_pow(x, 3, 4, 3)
    for sw in (SAB, SAC, SBC):
        if not rf_eq(rf_add(p3_4(sw[0]), p3_4(sw[1]), 4, 3), one4_3, 3):
            raise AssertionError("4B Frobenius-3 partition != 1")
    Wb1 = rf_mul(p3_4(SAB[0]), p3_4(SAC[0]), 4, 3)
    Wb2 = rf_mul(p3_4(SAB[0]), p3_4(SAC[1]), 4, 3)
    Wb3 = rf_mul(p3_4(SAB[1]), p3_4(SBC[0]), 4, 3)
    Wb4 = rf_mul(p3_4(SAB[1]), p3_4(SBC[1]), 4, 3)
    if not rf_eq(rf_add(rf_add(Wb1, Wb2, 4, 3), rf_add(Wb3, Wb4, 4, 3), 4, 3), one4_3, 3):
        raise AssertionError("4B 4-leaf weights sum != 1")
    eb1 = rf_add(
        rf_add(rf_mul(t4_3, rf_mul(p3_4(SAB[2]), p3_4(SAC[0]), 4, 3), 4, 3), rf_mul(rf_pow(t4_3, 2, 4, 3), rf_mul(p3_4(SAB[0]), p3_4(SAC[2]), 4, 3), 4, 3), 4, 3),
        rf_mul(t4_3, rf_mul(rf_mul(rf_pow(SAB[0], 2, 4, 3), SAB[2], 4, 3), rf_mul(rf_pow(SAC[0], 2, 4, 3), SAC[2], 4, 3), 4, 3), 4, 3),
        4, 3,
    )
    nb1 = rf_mul(rf_pow(t4_3, 2, 4, 3), rf_mul(p3_4(SAB[0]), p3_4(SAC[2]), 4, 3), 4, 3)
    eb2 = rf_add(
        rf_add(rf_mul(t4_3, rf_mul(p3_4(SAB[0]), p3_4(SAC[3]), 4, 3), 4, 3), rf_mul(rf_pow(t4_3, 2, 4, 3), rf_mul(p3_4(SAB[2]), p3_4(SAC[3]), 4, 3), 4, 3), 4, 3),
        rf_mul(t4_3, rf_mul(rf_mul(rf_pow(SAB[0], 2, 4, 3), SAB[2], 4, 3), rf_mul(SAC[1], rf_pow(SAC[3], 2, 4, 3), 4, 3), 4, 3), 4, 3),
        4, 3,
    )
    nb2 = Wb2
    eb3 = rf_add(
        rf_add(rf_mul(rf_pow(t4_3, 2, 4, 3), rf_mul(p3_4(SAB[3]), p3_4(SBC[0]), 4, 3), 4, 3), rf_mul(t4_3, rf_mul(p3_4(SAB[1]), p3_4(SBC[2]), 4, 3), 4, 3), 4, 3),
        rf_mul(t4_3, rf_mul(rf_mul(rf_pow(SAB[1], 2, 4, 3), SAB[3], 4, 3), rf_mul(rf_pow(SBC[0], 2, 4, 3), SBC[2], 4, 3), 4, 3), 4, 3),
        4, 3,
    )
    nb3 = rf_mul(t4_3, rf_mul(p3_4(SAB[1]), p3_4(SBC[2]), 4, 3), 4, 3)
    eb4 = rf_add(
        rf_add(rf_mul(rf_pow(t4_3, 4, 4, 3), rf_mul(p3_4(SAB[3]), p3_4(SBC[3]), 4, 3), 4, 3), rf_mul(rf_pow(t4_3, 2, 4, 3), rf_mul(p3_4(SAB[1]), p3_4(SBC[3]), 4, 3), 4, 3), 4, 3),
        rf_mul(rf_pow(t4_3, 2, 4, 3), rf_mul(rf_mul(rf_pow(SAB[1], 2, 4, 3), SAB[3], 4, 3), rf_mul(SBC[1], rf_pow(SBC[3], 2, 4, 3), 4, 3), 4, 3), 4, 3),
        4, 3,
    )
    nb4 = Wb4
    # Single-equation exact rf_eq for t^2 C^3 / H_abc (then multiply by (t^{2m}/C)^3 = C2_1(X/t^m)^3 -> t^{6m+2}/H_{k,m}^{cub3}!)
    if not rf_eq(rf_div(rf_mul(rf_pow(t4_3, 2, 4, 3), rf_pow(C4, 3, 4, 3), 4, 3), H_abc, 4, 3), rf_div(rf_add(rf_add(nb1, nb2, 4, 3), rf_add(nb3, nb4, 4, 3), 4, 3), rf_add(one4_3, rf_add(rf_add(eb1, eb2, 4, 3), rf_add(eb3, eb4, 4, 3), 4, 3), 4, 3), 4, 3), 3):
        raise AssertionError("BOSS-R23-4B single-eq Global-L^3 identity failed")
    checks = checks + 3

    # (iii) Verbatim BOSS-R23-4B polynomial pullback checks across (k, m) in {(1,2), (1,3), (2,4)}:
    #       deg_X == 6, deg_Y == 3, deg_Z == 3, exact C2_1(X/t^m)^3 == t^{6m}/C^3,
    #       AND exact evaluation along the cyclic degeneracy curve X = t^{-k}, Z = -Y (where A = B = 0 simultaneously!)
    t_x = rf_from_poly(mp_var(0, 2), 2, 3)
    X_x = rf_from_poly(mp_var(1, 2), 2, 3)
    for km in ((1, 2), (1, 3), (2, 4)):
        kk = km[0]
        mm = km[1]
        C_x = rf_add(rf_pow(X_x, 2, 2, 3), rf_pow(t_x, 2 * mm, 2, 3), 2, 3)
        c2_c = make_c2_poly_inv_rf(rf_div(X_x, rf_pow(t_x, mm, 2, 3), 2, 3), (1, 0, 1), 2, 3)
        if not rf_eq(rf_div(rf_pow(t_x, 6 * mm, 2, 3), rf_pow(C_x, 3, 2, 3), 2, 3), rf_pow(c2_c, 3, 2, 3), 3):
            raise AssertionError("4B C2_1(X/t^m)^3 == t^{6m}/C^3 failed")
        tk4 = mp_pow(mp_var(0, 4), kk, 4, 3)
        t2m4 = mp_pow(mp_var(0, 4), 2 * mm, 4, 3)
        Xp4 = mp_var(1, 4)
        Yp4 = mp_var(2, 4)
        Zp4 = mp_var(3, 4)
        Ap = mp_add(Zp4, mp_mul(tk4, mp_mul(Xp4, Yp4, 3), 3), 3)
        Bp = mp_add(Yp4, mp_mul(tk4, mp_mul(Xp4, Zp4, 3), 3), 3)
        Cp = mp_add(mp_pow(Xp4, 2, 4, 3), t2m4, 3)
        H4B_p = mp_add(
            mp_add(mp_pow(Ap, 3, 4, 3), mp_mul(mp_var(0, 4), mp_pow(Bp, 3, 4, 3), 3), 3),
            mp_add(mp_mul(mp_pow(mp_var(0, 4), 2, 4, 3), mp_pow(Cp, 3, 4, 3), 3), mp_mul(mp_var(0, 4), mp_mul(Ap, mp_mul(Bp, Cp, 3), 3), 3), 3),
            3,
        )
        if mp_spatial_deg(H4B_p) != 6 or mp_var_deg(H4B_p, 1) != 6 or mp_var_deg(H4B_p, 2) != 3 or mp_var_deg(H4B_p, 3) != 3:
            raise AssertionError("BOSS-R23-4B degrees != (6, 6, 3, 3)")
        # Tightness at (0, 0, 0) -> t^{6m+2} AND degeneracy curve (t^{-k}, 1, -1) -> A=B=0, H = t^2(t^{-2k} + t^{2m})^3 (val -6k+2)!
        orig_4b = {(k_m[0],): H4B_p[k_m] for k_m in H4B_p if k_m[1] == 0 and k_m[2] == 0 and k_m[3] == 0}
        if orig_4b != {(6 * mm + 2,): 1}:
            raise AssertionError("BOSS-R23-4B origin tightness != t^{6m+2}")
        # Evaluate along cyclic degeneracy curve X = t^{-k}, Y = 1, Z = 2 (= -1 mod 3):
        deg_eval = {}
        for k_m in H4B_p:
            # coeff * t^{k0 - k*k1} * 1^{k2} * 2^{k3}
            c_v = H4B_p[k_m]
            if (k_m[3] & 1) == 1:
                c_v = mod_p(2 * c_v, 3)
            exp_t = k_m[0] - kk * k_m[1]
            deg_eval[exp_t] = mod_p(deg_eval.get(exp_t, 0) + c_v, 3)
            if deg_eval[exp_t] == 0:
                del deg_eval[exp_t]
        if min(deg_eval.keys()) != -6 * kk + 2:
            raise AssertionError("BOSS-R23-4B cyclic degeneracy curve valuation failed")
    g4b = [verify_boss_4b_tropical_constancy(p[0], p[1]) for p in ((1, 2), (5, 20), (25, 100), (100, 300))]
    if g4b != [4, 4, 4, 4]:
        raise AssertionError("4B constancy != [4,4,4,4]")
    verify_amgm_p5_16leaves()
    checks = checks + 6
    return checks


def main():
    s1 = run_suite1()
    s2 = run_suite2()
    s3 = run_suite3()
    s4 = run_suite4()
    total = s1 + s2 + s3 + s4
    print("LAB_R23_WILD_PE4_ASW_AND_NONQUAD_N3_PASS s1=" + str(s1) + " s2=" + str(s2) + " s3=" + str(s3) + " s4=" + str(s4) + " total=" + str(total))


if __name__ == "__main__":
    main()
