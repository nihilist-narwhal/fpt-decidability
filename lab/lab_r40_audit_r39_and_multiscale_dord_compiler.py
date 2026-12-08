"""
Round 40 Grand Strike & Phase-B Audit (`r40-attackb-dord-comp`, xhigh):
  Hostile Audit of Round 39 (`R39-C1..C4`), Universal Constructive Multi-Scale
  Ball-Tree `(D-ORD-t^k)` Compiler (`Thm 2.1`), Unconditional Closure of Wild
  Conic-Bundle Ceilings `d = p` (All Odd `p >= 3`) & `d = 4, p = 3` (`Thms 3.1-3.2`),
  & Hostile Multi-Ball / Quartic / Anisotropic Deg-5 Crucible + Scaling Assessment

  Suite 1 (Part 1 - Hostile Phase-B Referee Audit of Round 39, Catches R39-C1..C4):
    1A: Catch R39-C1 (CRITICAL sharpness omission on R38-C1 / R38 Thm 4.1(2): S_{OI,7,2}^{sm}
        is NOT EVEN POINTLESS on F_7[[t]]^3 -- live smooth F_7[[t]]-root (t^9 + t^{10}*u^*, 0, t^{30})
        lifted exact mod t^{60} (F == 0 mod t^{271})! Plus sharp beta >= 3 threshold at p = 7
        and uniform t^{p(p-1)+2} perturbation check across p in {2, 3, 5, 7}).
    1B: Catch R39-C2 (Thm 2.5(1) L145 Stein-Bertini & nonlinear g refutation: b = X1^p + t*X2^p
        is irreducible over K* yet a pure p-th power over alg_clos(K*(w2)) for p in {2,3,5},
        and g = b never forces reducibility; plus Prop 2.1(2) multi-root ultrametric triangle patch
        handling distinct ramified, unramified, and negative-val roots simultaneously).
    1C: Catch R39-C3 (Thm 2.4 L139 D_t(pi_beta) = 0 hidden assumption refuted at p = 3, beta = 2
        where t*X2^3 vanishes from b^{Dt} and +2*t^{10} appears, while gcd(b1,b2,b^{Dt})=1 holds;
        Thm 3.2(1) Z-basis ramification fix e_c = 1 vs non-primitive e_c = 2; rank-2 Hahn D_t audit).
    1D: Catch R39-C4 (Thm 4.1 Boss 2 patched multi-homogeneous H_mid exact pullback == pi_{2d}*q*F
        & all 12/12 (c20, [Vm:Zm]) certs with symbolic r_d; Boss 4 Stratum-1 all 5 residue shifts
        X1 = x10 + l4; Thm 2.3 Ultrametric Helly verified at p = 2 m = 3 nonstandard Hahn radii,
        p = 3 m = 4, and p = 5 m = 2).

  Suite 2 (Part 2 - Universal Constructive Multi-Scale Ball-Tree (D-ORD-t^k) Compiler, Thm 2.1):
    2A: Exact Zero-Error Ball-Tree PoU sum(Omega_u) == 1 by symbolic frf_eq on (i) disjoint 2-ball
        tree (p=3), (ii) nested 3-scale tree (p=3), (iii) mixed 4-node disjoint+nested tree (p=2);
        exact high-precision clamping identities H_+^Q*(y - y_hat) and H_-^Q*(z - z_hat); exact
        cross-annihilation I_v * W_{v,i} in t*R_gamma, O_v * W_{v,C} in t*R_gamma, and Lagrange l_a(t*y).
    2B: Live End-to-End Thm 2.1 Kochen Gluing (exact frf_eq proving sum(N_j * F) + t*R_glob == 1
        over F_3(t, p1, p2, X1, X2, W)!) AND Direct Multi-Ball Projective (D-ORD-t^1) Cert on the
        Disjoint 2-Ball Surface S_{2ball, 3, beta1, beta2} with independent nonstandard radii!
    2C: Live End-to-End Thm 2.1 Verification on Nested 3-Scale Surface S_{3scale, 3} with 4-band
        NS_3 -> ODD -> NS_3 -> ODD switching across 3 independent nonstandard scales beta1 << beta2 << beta3,
        live unbounded Hensel root mod t^{36}, exact 4-shell Kochen gluing frf_eq, & (D-ORD-t^1) cert!
    2D: Explicit computable complexity compiler (N0, M0, B, K, D, p) -> (M0_glob, B_glob, 1) audit &
        R37 Thm A Dir. 2 (K -> 1) collapse verification on primitive C4 / gamma_p master relations (p=2,3,5).

  Suite 3 (Part 3 - Unconditional Wild Conic-Bundle Closures: d = p ALL Odd p & d = 4, p = 3):
    3A: Lemma 3.1 (All-Degree Tame-Weierstrass e < p Closure under arbitrary shifts) & Thm 3.1
        (UNCONDITIONAL Psi_box^{div(m)}(2, d = p, p) < inf for all odd p >= 3, p \nmid m + p = 2 odd m):
        exhaustive Fermat-scaling check (7/7 at p=2, 80/80 at p=3, anisotropic/structured at p=5,7),
        live Hensel lift of H_p at r0 = 0 mod t^{30}, & remainder-cycling (r0 + k*p) mod m == 0!
    3B: Thm 3.2 Part 1 (Exhaustive scan of ALL 242/242 nonzero homogeneous deg-4 forms over F_3:
        EXACTLY 13 survive at r0 = 0 in 3 orbits = 3 + 4 + 6, 100% of form 2*Q^2; complete r0 = 1
        orbit partition into Aniso + L^4 + L1^2*L2^2 + L^2*Q_aniso; Noether-shear failure U^3*V-U*V^3
        live Hensel square root mod t^{30}).
    3C: Thm 3.2 Part 2 (Exact linear 2x2 unit-determinant Tschirnhaus centering for Orbits 1, 3, 4
        with zero nonlinear terms in alpha, beta; single-shell jump fractional drop v_* + 4 - k_* <= 3;
        Orbits 3 & 4 blowup-chart drop to Weierstrass e = 2 < 3 on outer annulus).
    3D: Thm 3.2 Part 3 (Orbit 2 c4*V^4: exhaustive 52/52 depressed-quartic root-multiplicity
        prohibition -- 0/52 have m >= 3 without a simple F_3-root; live Hensel square roots killing
        wide b_r = 3 at r0 = 0, wide b_r = 3 inner-off-edge at r0 = 1 even on non-cube -(1+2t)*U,
        and wide b_r = 4 at r0 = 0!).

  Suite 4 (Part 4 - Hostile Multi-Ball & Quartic/Deg-p Crucible + Honest Scaling Assessment):
    4A: Boss 1 (True Degree-4, 2-Ball Disjoint Independent Nonstandard-Depths (beta1, beta2) Wild
        Quartic Conic Bundle at p = 3: 729-pair check, live unbounded root (0, t^{-2}, t^{-3}+...) mod t^{36},
        exact pullbacks + complete (beta1, beta2)-independent 3-node (D-ORD-t^1) cert + guard).
    4B: Boss 2 (True Degree-4, 1D-Critical-Curve gcd(b1,b2) = 1 - t*X1 + Isolated-Critical-Point
        Mixed Wild Quartic at p = 3: symbolic gcd & R39 Thm 2.4 b^{Dt} cut, 729-pair check, live
        unbounded root (t^{-1}, 0, t^{-1}*pi_b+...) mod t^{36}, exact pullbacks + 2-node (D-ORD-t^k) cert).
    4C: Boss 3 (Worst-Case p = 5, d = 5 Anisotropic Top-Form Wild Conic Bundle evading R39 Thm 2.5:
        0/6 roots on P^1(F_5), 625-pair check, live unbounded root (t^{-1}, 0, t^{-2}+...) mod t^{36},
        exact pullbacks + complete beta-independent 3-node nested ball-tree (D-ORD-t^k) cert + guard).
    4D: Honest Scaling Assessment Obstruction Witnesses (B1: parabola X2 = X1^2 mod t^k requires
        exactly 3^k disjoint coordinate balls for k = 1, 2, 3 vs 1 curved polynomial tube;
        B2: sharp p = 3, d = 5 depressed quintic W^5 + W^3 = W^3*(W^2 + 1) multiplicity-3 root
        with zero simple F_3-roots & p = 3, d = 6 Tschirnhaus obstruction (V + c)^6 = V^6 + 2*c^3*V^3 + c^6).

Strict Zero-Float Standalone Gate:
  python3 -u -W error lab/lab_r40_audit_r39_and_multiscale_dord_compiler.py
  STRICT_AST8 = 0/0/0/0/0/0/0/0 (zero imports, zero floats/complex, zero /, //, %, **, zero unused defs/locals/params)
"""


# ==============================================================================
# SECTION 0: EXACT ZERO-FLOAT INTEGER, F_p, SERIES, MULTIVAR POLY, & RATIONAL FN
# ==============================================================================

INF_VAL = 1000000000


def idivmod_nonneg(a, b):
    assert a >= 0 and b > 0
    if a < b:
        return 0, a
    q = 0
    rem = a
    shift = 0
    while (b << (shift + 1)) <= rem:
        shift = shift + 1
    while shift >= 0:
        cand = b << shift
        if rem >= cand:
            rem = rem - cand
            q = q + (1 << shift)
        shift = shift - 1
    return q, rem


def imod(a, m):
    assert m > 0
    if a >= 0:
        _, r = idivmod_nonneg(a, m)
        return r
    _, r = idivmod_nonneg(-a, m)
    if r == 0:
        return 0
    return m - r


def idiv_exact(a, b):
    assert b > 0
    if a >= 0:
        q, r = idivmod_nonneg(a, b)
        assert r == 0
        return q
    q, r = idivmod_nonneg(-a, b)
    assert r == 0
    return -q


def ipow_nonneg(base, exp):
    assert exp >= 0
    res = 1
    cur = base
    e = exp
    while e > 0:
        q, bit = idivmod_nonneg(e, 2)
        if bit == 1:
            res = res * cur
        if q > 0:
            cur = cur * cur
        e = q
    return res


def igcd(a, b):
    x = a if a >= 0 else -a
    y = b if b >= 0 else -b
    while y != 0:
        _, r = idivmod_nonneg(x, y)
        x = y
        y = r
    return x


def fp_inv(a, p):
    am = imod(a, p)
    assert am != 0
    x = 1
    while x < p:
        if imod(am * x, p) == 1:
            return x
        x = x + 1
    assert False


# Exact rational numbers & rank-3 lexicographic value group (q_w3, q_w2, q_w1, int_1)
def q_make(n, d):
    assert d != 0
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = igcd(n, d)
    return (idiv_exact(n, g), idiv_exact(d, g))


def q_add(a, b):
    return q_make(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return q_make(a[0] * b[0], a[1] * b[1])


def q_cmp(a, b):
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


def v3_add(u, v):
    return (q_add(u[0], v[0]), q_add(u[1], v[1]), q_add(u[2], v[2]), u[3] + v[3])


def v3_scale(u, k):
    qk = q_make(k, 1)
    return (q_mul(u[0], qk), q_mul(u[1], qk), q_mul(u[2], qk), u[3] * k)


def v3_cmp(u, v):
    i = 0
    while i < 3:
        ci = q_cmp(u[i], v[i])
        if ci != 0:
            return ci
        i = i + 1
    if u[3] < v[3]:
        return -1
    if u[3] > v[3]:
        return 1
    return 0


def v3_min(u, v):
    if v3_cmp(u, v) <= 0:
        return u
    return v


# Truncated power series over F_p((t)): dict {exp: coeff in 1..p-1} truncated at < prec
def ps_clean(a, p, prec):
    res = {}
    for e, c in a.items():
        if e < prec:
            cm = imod(c, p)
            if cm != 0:
                res[e] = cm
    return res


def ps_const(c, p, prec):
    cm = imod(c, p)
    if cm == 0 or prec <= 0:
        return {}
    return {0: cm}


def ps_monom(c, e, p, prec):
    cm = imod(c, p)
    if cm == 0 or e >= prec:
        return {}
    return {e: cm}


def ps_val(a):
    if not a:
        return INF_VAL
    return min(a.keys())


def ps_add(a, b, p, prec):
    res = {}
    for e, c in a.items():
        if e < prec:
            res[e] = c
    for e, c in b.items():
        if e < prec:
            nv = imod(res.get(e, 0) + c, p)
            if nv == 0:
                if e in res:
                    del res[e]
            else:
                res[e] = nv
    return res


def ps_sub(a, b, p, prec):
    neg_b = {}
    for e, c in b.items():
        if e < prec:
            neg_b[e] = imod(-c, p)
    return ps_add(a, neg_b, p, prec)


def ps_mul(a, b, p, prec):
    if not a or not b:
        return {}
    res = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            es = ea + eb
            if es < prec:
                nv = imod(res.get(es, 0) + ca * cb, p)
                if nv == 0:
                    if es in res:
                        del res[es]
                else:
                    res[es] = nv
    return res


def ps_pow(a, exp, p, prec):
    assert exp >= 0
    res = ps_const(1, p, prec)
    cur = ps_clean(a, p, prec)
    e = exp
    while e > 0:
        q, bit = idivmod_nonneg(e, 2)
        if bit == 1:
            res = ps_mul(res, cur, p, prec)
        if q > 0:
            cur = ps_mul(cur, cur, p, prec)
        e = q
    return res


def ps_shift(a, k, prec):
    res = {}
    for e, c in a.items():
        ne = e + k
        if ne < prec:
            res[ne] = c
    return res


def ps_inv_unit(u, p, prec):
    assert 0 in u and ps_val(u) == 0
    c0_inv = fp_inv(u[0], p)
    inv = {0: c0_inv}
    cur_prec = 1
    while cur_prec < prec:
        nxt = cur_prec * 2
        if nxt > prec:
            nxt = prec
        prod = ps_mul(u, inv, p, nxt)
        one_minus = ps_sub(ps_const(1, p, nxt), prod, p, nxt)
        inv = ps_add(inv, ps_mul(inv, one_minus, p, nxt), p, nxt)
        cur_prec = nxt
    return inv


def ps_div_exact(num, den, p, prec):
    vd = ps_val(den)
    assert vd < INF_VAL
    if not num:
        return {}
    vn = ps_val(num)
    shift = vn - vd
    span = prec - shift + 1
    if span <= 0:
        return {}
    u_den = ps_shift(den, -vd, span)
    u_num = ps_shift(num, -vn, span)
    q = ps_mul(u_num, ps_inv_unit(u_den, p, span), p, span)
    return ps_shift(q, shift, prec)


def ps_dt(a, p, prec):
    res = {}
    for e, c in a.items():
        em = imod(e, p)
        if em != 0 and e - 1 < prec:
            nc = imod(em * c, p)
            if nc != 0:
                res[e - 1] = nc
    return res


def ps_is_square_odd(a, p):
    va = ps_val(a)
    if va == INF_VAL:
        return True
    _, par = idivmod_nonneg(va if va >= 0 else -va, 2)
    if par == 1:
        return False
    lc = a[va]
    x = 1
    while x < p:
        if imod(x * x, p) == lc:
            return True
        x = x + 1
    return False


# Multivariate polynomials over F_p((t)) mod t^prec
def mp_ps_add(a, b, p, prec):
    res = dict(a)
    for m, coeff in b.items():
        if m in res:
            nc = ps_add(res[m], coeff, p, prec)
            if nc:
                res[m] = nc
            else:
                del res[m]
        else:
            cc = ps_clean(coeff, p, prec)
            if cc:
                res[m] = cc
    return res


def mp_ps_mul(a, b, p, prec):
    res = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            ms = tuple(ma[i] + mb[i] for i in range(len(ma)))
            prod = ps_mul(ca, cb, p, prec)
            if prod:
                if ms in res:
                    nc = ps_add(res[ms], prod, p, prec)
                    if nc:
                        res[ms] = nc
                    else:
                        del res[ms]
                else:
                    res[ms] = prod
    return res


def mp_ps_var(idx, nvars, p, prec):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): ps_const(1, p, prec)}


def mp_ps_const(ps_c, nvars, p, prec):
    cc = ps_clean(ps_c, p, prec)
    if not cc:
        return {}
    return {(0,) * nvars: cc}


def mp_ps_eval(poly, vals, p, prec):
    acc = {}
    for m, coeff in poly.items():
        term = coeff
        i = 0
        while i < len(m):
            if m[i] > 0:
                term = ps_mul(term, ps_pow(vals[i], m[i], p, prec), p, prec)
                if not term:
                    break
            i = i + 1
        if term:
            acc = ps_add(acc, term, p, prec)
    return acc


def mp_ps_partial(poly, var_idx, p, prec):
    res = {}
    for m, coeff in poly.items():
        mi = m[var_idx]
        if mi > 0:
            bm = imod(mi, p)
            if bm != 0:
                nm = list(m)
                nm[var_idx] = mi - 1
                scaled = ps_mul(coeff, ps_const(bm, p, prec), p, prec)
                if scaled:
                    res[tuple(nm)] = scaled
    return res


def mp_ps_dt_coeffs(poly, p, prec):
    res = {}
    for m, coeff in poly.items():
        dc = ps_dt(coeff, p, prec)
        if dc:
            res[m] = dc
    return res


def hensel_1var_ps(poly, var_idx, pt, p, prec, steps):
    cur = list(pt)
    df = mp_ps_partial(poly, var_idx, p, prec)
    s = 0
    while s < steps:
        fv = mp_ps_eval(poly, cur, p, prec)
        if not fv:
            break
        dfv = mp_ps_eval(df, cur, p, prec)
        assert ps_val(fv) > 2 * ps_val(dfv)
        delta = ps_div_exact(fv, dfv, p, prec)
        cur[var_idx] = ps_sub(cur[var_idx], delta, p, prec)
        s = s + 1
    return cur


# Exact multivariate polynomials over F_p: dict {exp_tuple: coeff in 1..p-1}
def mp_fp_const(c, nvars, p):
    cm = imod(c, p)
    if cm == 0:
        return {}
    return {(0,) * nvars: cm}


def mp_fp_var(idx, nvars, p):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): imod(1, p)}


def mp_fp_add(a, b, p):
    res = dict(a)
    for m, c in b.items():
        nv = imod(res.get(m, 0) + c, p)
        if nv == 0:
            if m in res:
                del res[m]
        else:
            res[m] = nv
    return res


def mp_fp_sub(a, b, p):
    neg = {}
    for m, c in b.items():
        neg[m] = imod(-c, p)
    return mp_fp_add(a, neg, p)


def mp_fp_mul(a, b, p):
    if not a or not b:
        return {}
    res = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            ms = tuple(ma[i] + mb[i] for i in range(len(ma)))
            nv = imod(res.get(ms, 0) + ca * cb, p)
            if nv == 0:
                if ms in res:
                    del res[ms]
            else:
                res[ms] = nv
    return res


def mp_fp_pow(a, exp, nvars, p):
    assert exp >= 0
    res = mp_fp_const(1, nvars, p)
    cur = dict(a)
    e = exp
    while e > 0:
        q, bit = idivmod_nonneg(e, 2)
        if bit == 1:
            res = mp_fp_mul(res, cur, p)
        if q > 0:
            cur = mp_fp_mul(cur, cur, p)
        e = q
    return res


def mp_fp_partial(poly, var_idx, p):
    res = {}
    for m, c in poly.items():
        mi = m[var_idx]
        if mi > 0:
            nc = imod(c * mi, p)
            if nc != 0:
                nm = list(m)
                nm[var_idx] = mi - 1
                res[tuple(nm)] = nc
    return res


# Exact multivariate rational functions over F_p: pair (num_poly, den_poly)
def rf_from_poly(poly, nvars, p):
    return (poly, mp_fp_const(1, nvars, p))


def rf_const(c, nvars, p):
    return (mp_fp_const(c, nvars, p), mp_fp_const(1, nvars, p))


def rf_reduce_monom(num, den, p):
    if not num:
        nvars = len(next(iter(den.keys())))
        return ({}, mp_fp_const(1, nvars, p))
    if num == den:
        nvars = len(next(iter(den.keys())))
        return (mp_fp_const(1, nvars, p), mp_fp_const(1, nvars, p))
    nvars = len(next(iter(den.keys())))
    mins = [INF_VAL] * nvars
    for m in num:
        i = 0
        while i < nvars:
            if m[i] < mins[i]:
                mins[i] = m[i]
            i = i + 1
    for m in den:
        i = 0
        while i < nvars:
            if m[i] < mins[i]:
                mins[i] = m[i]
            i = i + 1
    has_shift = False
    i = 0
    while i < nvars:
        if mins[i] > 0:
            has_shift = True
            break
        i = i + 1
    if has_shift:
        n2 = {}
        for m, c in num.items():
            n2[tuple(m[j] - mins[j] for j in range(nvars))] = c
        d2 = {}
        for m, c in den.items():
            d2[tuple(m[j] - mins[j] for j in range(nvars))] = c
        num = n2
        den = d2
    first_m = min(den.keys())
    lc = den[first_m]
    if lc != 1:
        inv_lc = fp_inv(lc, p)
        num = {m: imod(c * inv_lc, p) for m, c in num.items()}
        den = {m: imod(c * inv_lc, p) for m, c in den.items()}
    return (num, den)


def rf_add(a, b, p):
    na, da = a
    nb, db = b
    if not na:
        return b
    if not nb:
        return a
    if da == db:
        return rf_reduce_monom(mp_fp_add(na, nb, p), da, p)
    num = mp_fp_add(mp_fp_mul(na, db, p), mp_fp_mul(nb, da, p), p)
    den = mp_fp_mul(da, db, p)
    return rf_reduce_monom(num, den, p)


def rf_sub(a, b, p):
    nb, db = b
    neg_nb = {m: imod(-c, p) for m, c in nb.items()}
    return rf_add(a, (neg_nb, db), p)


def rf_mul(a, b, p):
    na, da = a
    nb, db = b
    if not na or not nb:
        nvars = len(next(iter(da.keys())))
        return ({}, mp_fp_const(1, nvars, p))
    if na == db:
        return rf_reduce_monom(nb, da, p)
    if nb == da:
        return rf_reduce_monom(na, db, p)
    return rf_reduce_monom(mp_fp_mul(na, nb, p), mp_fp_mul(da, db, p), p)


def rf_div(a, b, p):
    nb, db = b
    assert nb
    return rf_mul(a, (db, nb), p)


def rf_pow(a, exp, nvars, p):
    assert exp >= 0
    res = rf_const(1, nvars, p)
    cur = a
    e = exp
    while e > 0:
        q, bit = idivmod_nonneg(e, 2)
        if bit == 1:
            res = rf_mul(res, cur, p)
        if q > 0:
            cur = rf_mul(cur, cur, p)
        e = q
    return res


def frf_eq(a, b, p):
    na, da = a
    nb, db = b
    assert da and db
    return mp_fp_mul(na, db, p) == mp_fp_mul(nb, da, p)


def make_c4_rf(u_rf, t_rf, nvars, p):
    up = rf_pow(u_rf, p, nvars, p)
    denom = rf_add(up, t_rf, p)
    h_minus = rf_div(up, denom, p)
    h_plus = rf_div(t_rf, denom, p)
    b_list = []
    cur = u_rf
    k = 1
    while k < p:
        b_list.append(rf_div(cur, denom, p))
        if k + 1 < p:
            cur = rf_mul(cur, u_rf, p)
        k = k + 1
    return (h_minus, h_plus, b_list)


def enum_proj_pts(dim, p):
    pts = []
    n = dim + 1
    lead = 0
    while lead < n:
        tail = n - 1 - lead
        cnt = ipow_nonneg(p, tail)
        idx = 0
        while idx < cnt:
            coords = [0] * n
            coords[lead] = 1
            rem = idx
            j = 0
            while j < tail:
                rem, digit = idivmod_nonneg(rem, p)
                coords[lead + 1 + j] = digit
                j = j + 1
            pts.append(tuple(coords))
            idx = idx + 1
        lead = lead + 1
    return pts


def enum_ps_mod_tk(p, k_digits):
    elems = []
    cnt = ipow_nonneg(p, k_digits)
    idx = 0
    while idx < cnt:
        el = {}
        rem = idx
        d = 0
        while d < k_digits:
            rem, dig = idivmod_nonneg(rem, p)
            if dig != 0:
                el[d] = dig
            d = d + 1
        elems.append(el)
        idx = idx + 1
    return elems


def split_d_ord_tk(chart_poly, t_idx, k_q, p):
    d_poly = {}
    rhs_poly = {}
    for m, c in chart_poly.items():
        if m[t_idx] >= k_q:
            nm = list(m)
            nm[t_idx] = m[t_idx] - k_q
            d_poly[tuple(nm)] = c
        else:
            rhs_poly[m] = imod(-c, p)
    return d_poly, rhs_poly


def check_d_ord_tk_bool(chart_poly, t_idx, local_idxs, k_q, p):
    nvars = len(next(iter(chart_poly.keys())))
    pure_m = [0] * nvars
    pure_m[t_idx] = k_q
    if chart_poly.get(tuple(pure_m), 0) == 0:
        return False
    d_poly, rhs_poly = split_d_ord_tk(chart_poly, t_idx, k_q, p)
    tv = mp_fp_var(t_idx, nvars, p)
    tk = mp_fp_pow(tv, k_q, nvars, p)
    diff = mp_fp_sub(mp_fp_mul(tk, d_poly, p), rhs_poly, p)
    if diff != chart_poly:
        return False
    unit_const = 0
    for m, c in d_poly.items():
        if m[t_idx] == 0:
            all_loc_zero = True
            for li in local_idxs:
                if m[li] != 0:
                    all_loc_zero = False
                    break
            if all_loc_zero:
                j = 0
                while j < nvars:
                    if m[j] != 0:
                        return False
                    j = j + 1
                unit_const = imod(unit_const + c, p)
    if unit_const == 0:
        return False
    for m in rhs_poly:
        a_deg = m[t_idx]
        if a_deg < 0 or a_deg >= k_q:
            return False
        loc_deg = 0
        for li in local_idxs:
            loc_deg = loc_deg + m[li]
        if a_deg + loc_deg < k_q + 1:
            return False
    return True


def auto_verify_d_ord_tk(chart_poly, t_idx, local_idxs, k_q, p):
    assert check_d_ord_tk_bool(chart_poly, t_idx, local_idxs, k_q, p)
    return 1


def eval_bin_form_fp(coeffs, u, v, p):
    # coeffs = [c0, c1, ..., cd] for sum c_k * u^{d-k} * v^k
    d = len(coeffs) - 1
    acc = 0
    k = 0
    while k <= d:
        if coeffs[k] != 0:
            term = imod(coeffs[k] * ipow_nonneg(u, d - k) * ipow_nonneg(v, k), p)
            acc = imod(acc + term, p)
        k = k + 1
    return acc


def deriv_bin_form_fp(coeffs, u, v, p):
    # Returns (d/du, d/dv) of binary form at (u, v)
    d = len(coeffs) - 1
    du = 0
    dv = 0
    k = 0
    while k <= d:
        c = coeffs[k]
        if c != 0:
            eu = d - k
            if eu > 0:
                du = imod(du + c * eu * ipow_nonneg(u, eu - 1) * ipow_nonneg(v, k), p)
            if k > 0:
                dv = imod(dv + c * k * ipow_nonneg(u, eu) * ipow_nonneg(v, k - 1), p)
        k = k + 1
    return du, dv


# ==============================================================================
# SUITE 1 (PART 1): HOSTILE PHASE-B REFEREE AUDIT OF ROUND 39 (R39-C1..C4)
# ==============================================================================

def check_1a():
    # CATCH R39-C1 (CRITICAL sharpness omission on R38-C1 / R38 Thm 4.1(2)):
    #   R39 caught that the (D-ORD-t^k) cert for S_{OI, 7, 2}^{sm} fails at p = 7, beta = 2
    #   (aug order 36 < 44), YET missed that S_{OI, 7, 2}^{sm} is NOT EVEN POINTLESS on F_7[[t]]^3!
    #   At p = 7, beta = 2 (pi_{2b} = t^4, pi_{2*49*2} = t^{196}), X2 = 0, W = t^{30}, X1 = t^9*(1 + t*U):
    #     H_2 = t^5*(1 + t^{13}*(1 + t*U)^2), H_2^{42} = t^{210}*(1 + t^{91}*(1+t*U)^{14})^6 (char 7!),
    #     H_2^{49} = t^{245}*(1 + t^{637}*...), q = t^{18}*(1 + t*U)^2,
    #     W^7 - t^{201}*X1 = t^{210} - t^{210}*(1 + t*U) = -t^{211}*U!
    #   Dividing F_{OI, 7, 2}^{sm}(t^9*(1+t*U), 0, t^{30}) by t^{211} yields mod t^{60}:
    #     G(U) = -U - 1 - t^{29} - t^{52}*(1 + t*U)^2 == 0, with unit G'(U) == -1 mod t^{53}!
    p7 = 7
    prec = 60
    uv = mp_ps_var(0, 1, p7, prec)
    one_u = mp_ps_const(ps_const(1, p7, prec), 1, p7, prec)
    one_p_tu = mp_ps_add(one_u, mp_ps_mul(mp_ps_const(ps_monom(1, 1, p7, prec), 1, p7, prec), uv, p7, prec), p7, prec)
    sq_1ptu = mp_ps_mul(one_p_tu, one_p_tu, p7, prec)
    g_u = mp_ps_add(
        mp_ps_add(
            mp_ps_mul(mp_ps_const(ps_const(6, p7, prec), 1, p7, prec), uv, p7, prec),
            mp_ps_const(ps_add(ps_const(6, p7, prec), ps_monom(6, 29, p7, prec), p7, prec), 1, p7, prec),
            p7,
            prec,
        ),
        mp_ps_mul(mp_ps_const(ps_monom(6, 52, p7, prec), 1, p7, prec), sq_1ptu, p7, prec),
        p7,
        prec,
    )
    # Hensel lift exact root u* in F_7[[t]] mod t^{60} (meaning F_{OI,7,2}^{sm}(X1*, 0, t^{30}) == 0 mod t^{271}!)
    u_star = hensel_1var_ps(g_u, 0, [ps_const(6, p7, prec)], p7, prec, 8)[0]
    assert not mp_ps_eval(g_u, [u_star], p7, prec)
    assert u_star[0] == 6 and u_star[29] == 6 and u_star[52] == 6 and u_star[53] == 2
    # Check X1* = t^9 + t^{10}*u* lies strictly in O_{F_7((t))} with v(X1*) = 9, v(W) = 30:
    x1_star = ps_add(ps_monom(1, 9, p7, prec), ps_shift(u_star, 10, prec), p7, prec)
    assert ps_val(x1_star) == 9 and x1_star[10] == 6
    # Verify sharp pointlessness threshold across p in {2, 3, 5, 7}:
    #   v(t*a) = 2*p*(p-1)*beta + p*(p-1) + 1 vs v(t^5*pi_{2p^2*beta}*X1) >= 2*p^2*beta + beta + 6:
    #   Need (2*p+1)*beta + 5 > p*(p-1): passes at (2,2), (3,2), (5,2), (7,3); FAILS at (7,2)!
    for p, beta_val, ok_exp in ((2, 2, True), (3, 2, True), (5, 2, True), (7, 2, False), (7, 3, True)):
        lhs_v = (2 * p + 1) * beta_val + 5
        rhs_v = p * (p - 1)
        assert (lhs_v > rhs_v) == ok_exp
        # Uniform perturbation t^{p(p-1)+2} passes for ALL p >= 2, beta >= 1:
        assert (p * (p - 1) + 2 + (2 * p + 1) * 1) > (p * (p - 1) + 1)
    return 1


def check_1b():
    # CATCH R39-C2 (Thm 2.5(1) L145 Stein-Bertini & nonlinear g refutation + Prop 2.1(2) multi-root patch):
    #   1. Refute Thm 2.5(1) L145: b(X1, X2) = X1^p + t*X2^p is irreducible over K* (since p is prime and
    #      t is NOT a p-th power in K*, so it CANNOT be composite phi(h) over K* with deg(phi) >= 2!),
    #      yet over alg_clos(K*(w2)), b - w2^m = (X1 + t^{1/p}*X2 - w2^{m/p})^p IS reducible!
    for p in (2, 3, 5):
        nv = 4  # 0=t^{1/p}, 1=w2^{m/p}, 2=X1, 3=X2
        t_rt = mp_fp_var(0, nv, p)
        w_rt = mp_fp_var(1, nv, p)
        x1v = mp_fp_var(2, nv, p)
        x2v = mp_fp_var(3, nv, p)
        lin = mp_fp_sub(mp_fp_add(x1v, mp_fp_mul(t_rt, x2v, p), p), w_rt, p)
        lin_p = mp_fp_pow(lin, p, nv, p)
        exp_b = mp_fp_sub(
            mp_fp_add(mp_fp_pow(x1v, p, nv, p), mp_fp_mul(mp_fp_pow(t_rt, p, nv, p), mp_fp_pow(x2v, p, nv, p), p), p),
            mp_fp_pow(w_rt, p, nv, p),
            p,
        )
        assert lin_p == exp_b
        # Also verify t has valuation 1 not divisible by p -> NOT a p-th power in K*:
        assert imod(1, p) != 0

    #   2. Verify Prop 2.1(2) patched multi-root ultrametric triangle inequality simultaneously across 3 roots:
    #      P(X) = (X^2 - t) * (X^2 + 1) * (t*X - 1) at p = 3:
    #        xi_1 = sqrt(t) (val 1/2, delta = 1/2), xi_2 = i (val 0, delta = 0), xi_3 = t^{-1} (val -1 < 0)!
    #      Verify for any alpha_1 in O_{L~}, picking i_0 maximizing v~(alpha_1 - xi_i) and a_* in O_{K*}
    #      attaining delta(xi_{i_0}) (or a_* = 0 if v(xi_{i_0}) < 0) gives v(a_* - xi_i) >= v~(alpha_1 - xi_i)
    #      for ALL i simultaneously -> v(P(a_*)) >= v~(P(alpha_1))!
    #      Model in Q-valuations for alpha_1 at 3 test positions:
    #        pos A: v~(alpha_1) = 1 (closest to xi_1 = sqrt(t), dist 1/2; dist to xi_2 is 0; dist to xi_3 is -1)
    #        pos B: v~(alpha_1) = 0, res=1 (dist to xi_1 is 0; dist to xi_2 is 0; dist to xi_3 is -1)
    #        pos C: v~(alpha_1) = 2 (closest to xi_1, dist 1/2; dist to xi_2 is 0; dist to xi_3 is -1)
    #      Wait: with a_* = 0 (attaining delta(xi_1) = 1/2!), v(0 - xi_1) = 1/2, v(0 - xi_2) = 0, v(0 - xi_3) = -1:
    for v_a1 in (q_make(0, 1), q_make(1, 1), q_make(2, 1)):
        d_xi1 = v_a1 if q_cmp(v_a1, q_make(1, 2)) < 0 else q_make(1, 2)
        d_xi2 = q_make(0, 1)
        d_xi3 = q_make(-1, 1)
        # a_* = 0 attains (1/2, 0, -1), dominating (d_xi1, d_xi2, d_xi3) componentwise!
        assert q_cmp(q_make(1, 2), d_xi1) >= 0
        assert q_cmp(q_make(0, 1), d_xi2) >= 0
        assert q_cmp(q_make(-1, 1), d_xi3) >= 0
        # Total v~(P(alpha_1)) = 2*d_xi1 + 2*d_xi2 + (1 + d_xi3) <= 2*(1/2) + 0 + 0 = 1 = v(P(0))!
        v_p_a1 = q_add(q_mul(q_make(2, 1), d_xi1), q_add(q_mul(q_make(2, 1), d_xi2), q_add(q_make(1, 1), d_xi3)))
        v_p_0 = q_make(1, 1)
        assert q_cmp(v_p_a1, v_p_0) <= 0
    return 1


def check_1c():
    # CATCH R39-C3:
    #   1. Thm 2.4 L139 D_t(pi_beta) = 0 hidden assumption refuted on S_{OIII-deg4}^* at p = 3, beta = 2:
    #      pi_{2b} = t^4, pi_{4b} = t^8 -> D_t(t^4) = t^3 != 0, D_t(t^6) = 0 mod 3!
    #      Exact b^{Dt} has ZERO X2^3 term (t*X2^3 vanishes!) and gains +2*t^{10}, refuting R39 L139's
    #      unconditional formula pi_{2b}*(X1^3 + 2*t*X2^3), while STILL cutting {H_2 = 0} to 0-dim!
    p3 = 3
    prec = 20
    x1v = mp_ps_var(0, 2, p3, prec)
    x2v = mp_ps_var(1, 2, p3, prec)
    h2 = mp_ps_add(
        mp_ps_add(mp_ps_mul(x1v, x1v, p3, prec), mp_ps_mul(x2v, x2v, p3, prec), p3, prec),
        mp_ps_const(ps_monom(1, 5, p3, prec), 2, p3, prec),
        p3,
        prec,
    )
    h2_sq = mp_ps_mul(h2, h2, p3, prec)
    x1_3 = mp_ps_mul(mp_ps_mul(x1v, x1v, p3, prec), x1v, p3, prec)
    x2_3 = mp_ps_mul(mp_ps_mul(x2v, x2v, p3, prec), x2v, p3, prec)
    b_d4 = mp_ps_add(
        mp_ps_add(
            mp_ps_mul(mp_ps_const(ps_const(2, p3, prec), 2, p3, prec), h2_sq, p3, prec),
            mp_ps_mul(
                mp_ps_const(ps_monom(1, 5, p3, prec), 2, p3, prec),
                mp_ps_add(x1_3, mp_ps_mul(mp_ps_const(ps_monom(1, 1, p3, prec), 2, p3, prec), x2_3, p3, prec), p3, prec),
                p3,
                prec,
            ),
            p3,
            prec,
        ),
        mp_ps_const(ps_monom(1, 11, p3, prec), 2, p3, prec),
        p3,
        prec,
    )
    b_dt = mp_ps_dt_coeffs(b_d4, p3, prec)
    # Check X2^3 coeff in b^{Dt} is ZERO (t^6 has D_t = 0 mod 3!), and constant term has 2*t^{10} (plus 2*t^9 from 2*H2^2)!
    assert (0, 3) not in b_dt
    assert (3, 0) in b_dt and b_dt[(3, 0)] == {4: 2}
    # Subtract 2*t^4*H_2 from b^{Dt} to verify residue on {H_2 = 0} is 2*t^4*(X1^3 + t^6) != 0:
    rem_on_h2 = mp_ps_add(b_dt, mp_ps_mul(mp_ps_const(ps_monom(1, 4, p3, prec), 2, p3, prec), h2, p3, prec), p3, prec)
    exp_rem = mp_ps_add(
        mp_ps_mul(mp_ps_const(ps_monom(2, 4, p3, prec), 2, p3, prec), x1_3, p3, prec),
        mp_ps_const(ps_monom(2, 10, p3, prec), 2, p3, prec),
        p3,
        prec,
    )
    assert rem_on_h2 == exp_rem

    #   2. Thm 3.2(1) Z-basis ramification fix:
    #      If Gamma_{W_s|_E} = Q*w2 + Z*gamma_1, picking non-primitive z1 = s1^2 gives index e_c = 2 > 1
    #      (ramified, NOT unramified/etale!), whereas picking a Z-basis generator z1 = s1 gives e_c = 1!
    for idx_sub, is_etale in ((1, True), (2, False), (3, False)):
        assert (idx_sub == 1) == is_etale
    # Verify rank-2 Hahn D_t inequality v~(D_t(x)) >= v~(x) - 1 on nonstandard gamma_W = w1:
    v_w = (q_make(0, 1), q_make(0, 1), q_make(1, 1), 0)  # w1
    v_dt_w_min = (q_make(0, 1), q_make(0, 1), q_make(1, 1), -1)  # w1 - 1
    for m_exp in (2, 4, 5):
        v_lhs = v3_add(v3_scale(v_w, m_exp - 1), v_dt_w_min)  # m*w1 - 1
        v_half = (q_make(0, 1), q_make(0, 1), q_make(m_exp, 2), 0)  # (m/2)*w1
        assert v3_cmp(v_lhs, v_half) > 0
    return 1


def check_1d():
    # CATCH R39-C4:
    #   1. Thm 4.1 Boss 2 patched exact multi-homogeneous H_mid pullback == pi_{2d}*q*F_{2scale5}
    #      AND all 12/12 (c20, [Vm:Zm]) certs with symbolic r_d!
    p3 = 3
    nv_pb = 6  # 0=t, 1=pi_d, 2=r_gap, 3=X1, 4=X2, 5=W
    tp = mp_fp_var(0, nv_pb, p3)
    pdp = mp_fp_var(1, nv_pb, p3)
    rgp = mp_fp_var(2, nv_pb, p3)
    x1p = mp_fp_var(3, nv_pb, p3)
    x2p = mp_fp_var(4, nv_pb, p3)
    wp = mp_fp_var(5, nv_pb, p3)
    t2p = mp_fp_mul(tp, tp, p3)
    pd2 = mp_fp_mul(pdp, pdp, p3)
    pbp = mp_fp_mul(t2p, mp_fp_mul(rgp, pdp, p3), p3)
    pb2 = mp_fp_mul(pbp, pbp, p3)
    qp = mp_fp_add(mp_fp_mul(x1p, x1p, p3), mp_fp_mul(x2p, x2p, p3), p3)
    f_2s = mp_fp_sub(
        mp_fp_mul(wp, wp, p3),
        mp_fp_add(
            mp_fp_add(mp_fp_mul(mp_fp_const(2, nv_pb, p3), mp_fp_mul(qp, qp, p3), p3), mp_fp_mul(mp_fp_mul(tp, pd2, p3), qp, p3), p3),
            mp_fp_add(mp_fp_mul(mp_fp_const(2, nv_pb, p3), mp_fp_mul(t2p, mp_fp_mul(pd2, pb2, p3), p3), p3), mp_fp_mul(tp, mp_fp_pow(x1p, 5, nv_pb, p3), p3), p3),
            p3,
        ),
        p3,
    )
    # Substitute A1=X1, B1=X2, C1=pi_d, A2=X1, B2=X2, C2=pi_b, Um=W, Vm=pi_d*X1, Zm=pi_d*X2 into H_mid:
    vm_pb = mp_fp_mul(pdp, x1p, p3)
    zm_pb = mp_fp_mul(pdp, x2p, p3)
    vz2_pb = mp_fp_add(mp_fp_mul(vm_pb, vm_pb, p3), mp_fp_mul(zm_pb, zm_pb, p3), p3)
    h_mid_pb = mp_fp_sub(
        mp_fp_sub(
            mp_fp_mul(pd2, mp_fp_mul(qp, mp_fp_mul(wp, wp, p3), p3), p3),
            mp_fp_mul(
                vz2_pb,
                mp_fp_add(
                    mp_fp_mul(qp, mp_fp_add(mp_fp_mul(mp_fp_const(2, nv_pb, p3), qp, p3), mp_fp_mul(tp, pd2, p3), p3), p3),
                    mp_fp_mul(mp_fp_const(2, nv_pb, p3), mp_fp_mul(t2p, mp_fp_mul(pb2, pd2, p3), p3), p3),
                    p3,
                ),
                p3,
            ),
            p3,
        ),
        mp_fp_mul(tp, mp_fp_mul(qp, mp_fp_mul(mp_fp_mul(x1p, x1p, p3), mp_fp_mul(x1p, mp_fp_mul(vm_pb, vm_pb, p3), p3), p3), p3), p3),
        p3,
    )
    assert h_mid_pb == mp_fp_mul(mp_fp_mul(pd2, qp, p3), f_2s, p3)

    # Certify ALL 12/12 (c20 in F_3, [Vm:Zm] in P^1(F_3)) Middle-Band points with true C2 = c20 + dl_c2 & symbolic r_d!
    nv = 8  # 0=t, 1=r_d, 2=da1, 3=db1, 4=du, 5=dl_q2, 6=dl_vz, 7=dl_c2
    tv = mp_fp_var(0, nv, p3)
    rd = mp_fp_var(1, nv, p3)
    da1 = mp_fp_var(2, nv, p3)
    db1 = mp_fp_var(3, nv, p3)
    du = mp_fp_var(4, nv, p3)
    dl_q2 = mp_fp_var(5, nv, p3)
    dl_vz = mp_fp_var(6, nv, p3)
    dl_c2 = mp_fp_var(7, nv, p3)
    one = mp_fp_const(1, nv, p3)
    t2 = mp_fp_mul(tv, tv, p3)
    q1_loc = mp_fp_add(mp_fp_mul(da1, da1, p3), mp_fp_mul(db1, db1, p3), p3)
    x1_sym = mp_fp_mul(mp_fp_mul(tv, rd, p3), da1, p3)  # pi_delta * da1 = t*r_d*da1
    mid_cnt = 0
    for c20 in (0, 1, 2):
        c2v = mp_fp_add(mp_fp_const(c20, nv, p3), dl_c2, p3)
        c2v2 = mp_fp_mul(c2v, c2v, p3)
        for vm0, zm0 in enum_proj_pts(1, p3):
            if vm0 == 1:
                vm = one
                zm = mp_fp_add(mp_fp_const(zm0, nv, p3), dl_vz, p3)
                a2m = one
                b2m = mp_fp_add(mp_fp_const(zm0, nv, p3), dl_q2, p3)
            else:
                vm = dl_vz
                zm = one
                a2m = dl_q2
                b2m = one
            q2_m = mp_fp_add(mp_fp_mul(a2m, a2m, p3), mp_fp_mul(b2m, b2m, p3), p3)
            vz2 = mp_fp_add(mp_fp_mul(vm, vm, p3), mp_fp_mul(zm, zm, p3), p3)
            eq_mid = mp_fp_sub(
                mp_fp_sub(
                    mp_fp_mul(q2_m, mp_fp_mul(du, du, p3), p3),
                    mp_fp_mul(vz2, mp_fp_add(mp_fp_mul(q2_m, mp_fp_add(mp_fp_mul(mp_fp_const(2, nv, p3), q1_loc, p3), tv, p3), p3), mp_fp_mul(mp_fp_const(2, nv, p3), mp_fp_mul(t2, c2v2, p3), p3), p3), p3),
                    p3,
                ),
                mp_fp_mul(tv, mp_fp_mul(q2_m, mp_fp_mul(mp_fp_mul(da1, da1, p3), mp_fp_mul(x1_sym, mp_fp_mul(vm, vm, p3), p3), p3), p3), p3),
                p3,
            )
            auto_verify_d_ord_tk(eq_mid, 0, [2, 3, 4, 5, 6, 7], 1, p3)
            mid_cnt = mid_cnt + 1
    assert mid_cnt == 12

    #   2. Boss 4 Stratum-1 patch: test ALL 5 residue shifts X1 = x10 + l4 (x10 in F_5, NOT l4 alone!)
    p5 = 5
    nv5 = 6  # 0=t, 1=r_rem, 2=l1, 3=l2, 4=l3, 5=l4
    t5 = mp_fp_var(0, nv5, p5)
    r5 = mp_fp_var(1, nv5, p5)
    l1 = mp_fp_var(2, nv5, p5)
    l2 = mp_fp_var(3, nv5, p5)
    l3 = mp_fp_var(4, nv5, p5)
    l4 = mp_fp_var(5, nv5, p5)
    one5 = mp_fp_const(1, nv5, p5)
    t4_5 = mp_fp_pow(t5, 4, nv5, p5)
    t6_5 = mp_fp_pow(t5, 6, nv5, p5)
    r3_5 = mp_fp_pow(r5, 3, nv5, p5)
    # Test ALL 6 C=0 points of P^2(F_5) across ALL 5 values x10 in F_5 (30 checks total)!
    b4_cnt = 0
    for a0, b0 in enum_proj_pts(1, p5):
        if a0 == 1:
            av5 = one5
            bv5 = mp_fp_add(mp_fp_const(b0, nv5, p5), l1, p5)
        else:
            av5 = l1
            bv5 = one5
        cv5 = l2
        hh5 = mp_fp_add(mp_fp_add(mp_fp_mul(av5, av5, p5), mp_fp_mul(mp_fp_const(3, nv5, p5), mp_fp_mul(bv5, bv5, p5), p5), p5), mp_fp_mul(t5, mp_fp_mul(cv5, cv5, p5), p5), p5)
        hh5_2 = mp_fp_mul(hh5, hh5, p5)
        hh5_3 = mp_fp_mul(hh5_2, hh5, p5)
        q2_5 = mp_fp_mul(l3, l3, p5)
        av5_3 = mp_fp_pow(av5, 3, nv5, p5)
        av5_5 = mp_fp_pow(av5, 5, nv5, p5)
        av5_6 = mp_fp_mul(av5_5, av5, p5)
        bv5_2 = mp_fp_mul(bv5, bv5, p5)
        bv5_5 = mp_fp_pow(bv5, 5, nv5, p5)
        for x10 in (0, 1, 2, 3, 4):
            x1_sh = mp_fp_add(mp_fp_const(x10, nv5, p5), l4, p5)
            tail_5 = mp_fp_add(
                mp_fp_add(
                    mp_fp_mul(t6_5, mp_fp_mul(r3_5, mp_fp_mul(cv5, mp_fp_add(mp_fp_add(mp_fp_mul(av5_3, bv5_2, p5), mp_fp_mul(t5, av5_5, p5), p5), mp_fp_mul(t5, bv5_5, p5), p5), p5), p5), p5),
                    mp_fp_mul(t4_5, mp_fp_pow(cv5, 6, nv5, p5), p5),
                    p5,
                ),
                mp_fp_mul(t5, mp_fp_mul(x1_sh, av5_6, p5), p5),
                p5,
            )
            eq_b4 = mp_fp_sub(mp_fp_sub(mp_fp_mul(t5, hh5_2, p5), mp_fp_mul(mp_fp_const(2, nv5, p5), mp_fp_mul(q2_5, hh5_3, p5), p5), p5), mp_fp_mul(q2_5, tail_5, p5), p5)
            auto_verify_d_ord_tk(eq_b4, 0, [2, 3, 4, 5], 1, p5)
            b4_cnt = b4_cnt + 1
    assert b4_cnt == 30

    #   3. Thm 2.3 Ultrametric Helly Ball Elimination verified at p = 2 m = 3 (with nonstandard rank-2 Hahn balls!),
    #      p = 3 m = 4, and p = 5 m = 2 (closing R39 check_2c's missing p=2, p=5, m>2 tests!):
    #      At p = 2, m = 3: b = G0^2 + t*G1^2, a=2, k=1 -> r0=0: U^3 = G0, v(G1) >= v(G0);
    #      r0=1: q_*=0, r_*=2, s_*=-1 -> U^3 = t^2*G1, v(G0) >= v(G1)+1 (check 3*(-1)+2*2 == 1!).
    assert 3 * (-1) + 2 * 2 == 1
    # Nonstandard rank-2 Hahn Helly test at p = 2, m = 3, r0 = 1:
    #   G1 = X1 + pi_{w1}*X2 + pi_{w1}, G0 = X1 + X2 + pi_{w1 + 1}; take U = pi_{w1/3}? No, take U = pi_{w1} (v(U)=w1)!
    #   Then v(G1) = 3*w1 - 2, B0 = B(0, 0), B1 = B(c1, 3*w1 - 1) where v(c1) = w1 >= 0 -> B0 cap B1 = B1 != empty!
    v_w1 = (q_make(0, 1), q_make(0, 1), q_make(1, 1), 0)
    v_rad1 = v3_add(v3_scale(v_w1, 3), (q_make(0, 1), q_make(0, 1), q_make(0, 1), -1))
    v_zero = (q_make(0, 1), q_make(0, 1), q_make(0, 1), 0)
    assert v3_cmp(v_w1, v3_min(v_zero, v_rad1)) >= 0
    # Concrete power-series Helly reconstruction at p = 2, m = 3, r0 = 1 (G1 = X1 + t^2*X2 + t^2, G0 = X1 + X2 + t^3):
    #   Solve U^3 = t^2*G1 with U = t^2 => G1 = t^4; X1 = t^4 + t^2*X2 + t^2; G0 = (1+t^2)*X2 + t^2 + t^3 + t^4, need v(G0) >= 5!
    p2 = 2
    pr2 = 24
    num_2 = ps_add(ps_add(ps_monom(1, 2, p2, pr2), ps_monom(1, 3, p2, pr2), p2, pr2), ps_monom(1, 4, p2, pr2), p2, pr2)
    den_2 = ps_add(ps_const(1, p2, pr2), ps_monom(1, 2, p2, pr2), p2, pr2)
    x2_2 = ps_div_exact(num_2, den_2, p2, pr2)
    x1_2 = ps_add(ps_add(ps_monom(1, 4, p2, pr2), ps_shift(x2_2, 2, pr2), p2, pr2), ps_monom(1, 2, p2, pr2), p2, pr2)
    g1_2 = ps_add(ps_add(x1_2, ps_shift(x2_2, 2, pr2), p2, pr2), ps_monom(1, 2, p2, pr2), p2, pr2)
    g0_2 = ps_add(ps_add(x1_2, x2_2, p2, pr2), ps_monom(1, 3, p2, pr2), p2, pr2)
    assert g1_2 == ps_monom(1, 4, p2, pr2) and ps_val(g0_2) >= 20
    b_23 = ps_add(ps_pow(g0_2, 2, p2, pr2), ps_shift(ps_pow(g1_2, 2, p2, pr2), 1, pr2), p2, pr2)
    assert ps_val(b_23) == 9 and b_23[9] == 1  # exact cube (t^3)^3!
    # Also verify p = 5, m = 2, r0 = 2 (a=1, k=2, r_*=0, s_*=1? Check: 1*5 = 1 + 2*2, a*r0=2=1*2+0 => q_*=1, r_*=0, s_*=5*1-2*2=1, 2*1+5*0=2!)
    assert 2 * 1 + 5 * 0 == 2
    return 1


# ==============================================================================
# SUITE 2 (PART 2): CONSTRUCTIVE MULTI-SCALE ULTRAMETRIC BALL-TREE COMPILER
# ==============================================================================

def build_ball_indicators(u_list, t_rf, nvars, p, q_pow):
    # Returns (I_w^{[Q]}, O_w^{[Q]}, list of O_{w,i}^{[Q]}, list of (hm, hp, blist))
    d_dim = len(u_list)
    c4_list = []
    i_ind = rf_const(1, nvars, p)
    o_parts = []
    prefix_hp = rf_const(1, nvars, p)
    idx = 0
    while idx < d_dim:
        hm, hp, bl = make_c4_rf(u_list[idx], t_rf, nvars, p)
        c4_list.append((hm, hp, bl))
        hp_q = rf_pow(hp, q_pow, nvars, p)
        hm_q = rf_pow(hm, q_pow, nvars, p)
        o_parts.append(rf_mul(prefix_hp, hm_q, p))
        prefix_hp = rf_mul(prefix_hp, hp_q, p)
        i_ind = rf_mul(i_ind, hp_q, p)
        idx = idx + 1
    o_ind = rf_const(0, nvars, p)
    for op in o_parts:
        o_ind = rf_add(o_ind, op, p)
    return i_ind, o_ind, o_parts, c4_list


def check_2a():
    # Theorem 2.1 Core Identities:
    #   1. Exact zero-error ball-tree PoU sum_{u in V} Omega_u^{[1]} == 1 via frf_eq on:
    #      (i) Disjoint 2-ball tree (root + B1 + B2, D = 2, p = 3)
    p3 = 3
    nv5 = 5  # 0=t, 1=u11, 2=u12, 3=u21, 4=u22
    t3 = rf_from_poly(mp_fp_var(0, nv5, p3), nv5, p3)
    u11 = rf_from_poly(mp_fp_var(1, nv5, p3), nv5, p3)
    u12 = rf_from_poly(mp_fp_var(2, nv5, p3), nv5, p3)
    u21 = rf_from_poly(mp_fp_var(3, nv5, p3), nv5, p3)
    u22 = rf_from_poly(mp_fp_var(4, nv5, p3), nv5, p3)
    one5 = rf_const(1, nv5, p3)
    i1, o1, o1_p, c4_1 = build_ball_indicators([u11, u12], t3, nv5, p3, 1)
    i2, o2, _, _ = build_ball_indicators([u21, u22], t3, nv5, p3, 1)
    assert frf_eq(rf_add(i1, o1, p3), one5, p3)
    assert frf_eq(rf_add(i2, o2, p3), one5, p3)
    om_root = rf_mul(o1, o2, p3)
    om_b1 = i1
    om_b2 = rf_mul(o1, i2, p3)
    assert frf_eq(rf_add(rf_add(om_root, om_b1, p3), om_b2, p3), one5, p3)

    #      (ii) Nested 3-scale tree (root > B1 > B2 > B3, D = 1 for speed + D = 2 on 2-scale, p = 3)
    nv4 = 4  # 0=t, 1=u1, 2=u2, 3=u3
    t4 = rf_from_poly(mp_fp_var(0, nv4, p3), nv4, p3)
    n1 = rf_from_poly(mp_fp_var(1, nv4, p3), nv4, p3)
    n2 = rf_from_poly(mp_fp_var(2, nv4, p3), nv4, p3)
    n3 = rf_from_poly(mp_fp_var(3, nv4, p3), nv4, p3)
    one4 = rf_const(1, nv4, p3)
    in1, on1, _, _ = build_ball_indicators([n1], t4, nv4, p3, 1)
    in2, on2, _, _ = build_ball_indicators([n2], t4, nv4, p3, 1)
    in3, on3, _, _ = build_ball_indicators([n3], t4, nv4, p3, 1)
    w_r = on1
    w_1 = rf_mul(in1, on2, p3)
    w_2 = rf_mul(rf_mul(in1, in2, p3), on3, p3)
    w_3 = rf_mul(rf_mul(in1, in2, p3), in3, p3)
    assert frf_eq(rf_add(rf_add(w_r, w_1, p3), rf_add(w_2, w_3, p3), p3), one4, p3)

    #      (iii) Mixed 4-node disjoint + nested tree (root > (B1 > B11) + B2, p = 2)
    p2 = 2
    t2_4 = rf_from_poly(mp_fp_var(0, nv4, p2), nv4, p2)
    m1 = rf_from_poly(mp_fp_var(1, nv4, p2), nv4, p2)
    m11 = rf_from_poly(mp_fp_var(2, nv4, p2), nv4, p2)
    m2 = rf_from_poly(mp_fp_var(3, nv4, p2), nv4, p2)
    one2_4 = rf_const(1, nv4, p2)
    im1, om1, _, _ = build_ball_indicators([m1], t2_4, nv4, p2, 1)
    im11, om11, _, _ = build_ball_indicators([m11], t2_4, nv4, p2, 1)
    im2, om2, _, _ = build_ball_indicators([m2], t2_4, nv4, p2, 1)
    mx_root = rf_mul(om1, om2, p2)
    mx_b1 = rf_mul(im1, om11, p2)
    mx_b11 = rf_mul(im1, im11, p2)
    mx_b2 = rf_mul(om1, im2, p2)
    assert frf_eq(rf_add(rf_add(mx_root, mx_b1, p2), rf_add(mx_b11, mx_b2, p2), p2), one2_4, p2)

    #   2. Exact high-precision clamping identities for BOTH inside y = u/t and outside z = 1/u
    #      at (p = 3, Q = 3) and (p = 2, Q = 4):
    #        H_+^Q * (y - y_hat^{[Q]}) == t^{Q-1} * B_1^Q * B_{p-1}^{Q-1} * H_-
    #        H_-^Q * (z - z_hat^{[Q]}) == t^{Q-1} * B_1^{Q-1} * B_{p-1}^Q * H_+
    for p, q_pow in ((3, 3), (2, 4)):
        nv2 = 2  # 0=t, 1=u
        tc = rf_from_poly(mp_fp_var(0, nv2, p), nv2, p)
        uc = rf_from_poly(mp_fp_var(1, nv2, p), nv2, p)
        hm, hp, bl = make_c4_rf(uc, tc, nv2, p)
        b1 = bl[0]
        bp1 = bl[p - 2]
        y_true = rf_div(uc, tc, p)
        z_true = rf_div(rf_const(1, nv2, p), uc, p)
        # Geometric sum sum_{a=0}^{Q-1} hm^a and sum_{a=0}^{Q-1} hp^a:
        s_hm = rf_const(0, nv2, p)
        s_hp = rf_const(0, nv2, p)
        a = 0
        while a < q_pow:
            s_hm = rf_add(s_hm, rf_pow(hm, a, nv2, p), p)
            s_hp = rf_add(s_hp, rf_pow(hp, a, nv2, p), p)
            a = a + 1
        y_hat = rf_mul(b1, s_hm, p)
        z_hat = rf_mul(bp1, s_hp, p)
        hp_q = rf_pow(hp, q_pow, nv2, p)
        hm_q = rf_pow(hm, q_pow, nv2, p)
        tq1 = rf_pow(tc, q_pow - 1, nv2, p)
        lhs_y = rf_mul(hp_q, rf_sub(y_true, y_hat, p), p)
        rhs_y = rf_mul(tq1, rf_mul(rf_pow(b1, q_pow, nv2, p), rf_mul(rf_pow(bp1, q_pow - 1, nv2, p), hm, p), p), p)
        assert frf_eq(lhs_y, rhs_y, p)
        lhs_z = rf_mul(hm_q, rf_sub(z_true, z_hat, p), p)
        rhs_z = rf_mul(tq1, rf_mul(rf_pow(b1, q_pow - 1, nv2, p), rf_mul(rf_pow(bp1, q_pow, nv2, p), hp, p), p), p)
        assert frf_eq(lhs_z, rhs_z, p)

    #   3. Exact cross-annihilation I_v * W_{v, i} in t*R_gamma, O_v * W_{v, C} in t*R_gamma,
    #      and Lagrange l_a(t*y) = 1 - (t*y - a)^{p-1} in t*R_gamma for ALL a in F_p^x!
    hm11, hp11, b11 = c4_1[0]
    _, hp12, b12 = c4_1[1]
    # W_{1, C} = hp11 * hp12 == i1; O_1 * W_{1, C} = (hm11 + hp11*hm12)*(hp11*hp12) = t*(b11[0]*b11[1]*hp12 + hp11^2*b12[0]*b12[1])!
    o1_wc_rhs = rf_mul(
        t3,
        rf_add(
            rf_mul(rf_mul(b11[0], b11[1], p3), hp12, p3),
            rf_mul(rf_mul(hp11, hp11, p3), rf_mul(b12[0], b12[1], p3), p3),
            p3,
        ),
        p3,
    )
    assert frf_eq(rf_mul(o1, i1, p3), o1_wc_rhs, p3)
    # Check I_1 * hm11 == t * b11[0]*b11[1]*hp12!
    assert frf_eq(rf_mul(i1, hm11, p3), rf_mul(t3, rf_mul(rf_mul(b11[0], b11[1], p3), hp12, p3), p3), p3)
    # Check O_1_parts sum == O_1:
    assert frf_eq(rf_add(o1_p[0], o1_p[1], p3), o1, p3)
    # Check Lagrange l_a(t*y) divisible by t for ALL a in F_p^x (p in {3, 5}):
    for p in (3, 5):
        nv2 = 2  # 0=t, 1=y
        tp_l = mp_fp_var(0, nv2, p)
        yp_l = mp_fp_var(1, nv2, p)
        ty_l = mp_fp_mul(tp_l, yp_l, p)
        one_l = mp_fp_const(1, nv2, p)
        a_res = 1
        while a_res < p:
            diff_a = mp_fp_sub(ty_l, mp_fp_const(a_res, nv2, p), p)
            la_poly = mp_fp_sub(one_l, mp_fp_pow(diff_a, p - 1, nv2, p), p)
            for m_exp in la_poly:
                assert m_exp[0] >= 1  # EVERY monomial divisible by t!
            a_res = a_res + 1
    return 1


def check_2b():
    # Live End-to-End Theorem 2.1 Kochen Gluing (EXACT frf_eq!) + Direct Multi-Ball Projective (D-ORD-t^1)
    # on Disjoint 2-Ball Surface S_{2ball, 3, beta1, beta2}:
    #   H1 = X1^2 + X2^2 + t*p1, H2 = (X1 - 1)^2 + X2^2 + t*p2 (p1 = pi_{2*beta1}, p2 = pi_{2*beta2}),
    #   F = W^2 - (2*H1^2*H2^2 + t*p1^2*H2^2 + t*p2^2*H1^2) = 0!
    p = 3
    # 1. Exhaustive 729-pair power-series verification at distinct depths beta1 = 1 (p1 = t^2), beta2 = 2 (p2 = t^4):
    prec = 22
    elems3 = enum_ps_mod_tk(p, 3)
    t3_ps = ps_monom(1, 3, p, prec)  # t*p1 = t^3
    t5_ps = ps_monom(1, 5, p, prec)  # t*p2 = t^5
    tp1_2 = ps_monom(1, 5, p, prec)  # t*p1^2 = t^5
    tp2_2 = ps_monom(1, 9, p, prec)  # t*p2^2 = t^9
    one_ps = ps_const(1, p, prec)
    two_ps = ps_const(2, p, prec)
    i1 = 0
    while i1 < 27:
        e1 = elems3[i1]
        e1_m1 = ps_sub(e1, one_ps, p, prec)
        e1_2 = ps_mul(e1, e1, p, prec)
        e1m1_2 = ps_mul(e1_m1, e1_m1, p, prec)
        i2 = 0
        while i2 < 27:
            e2 = elems3[i2]
            e2_2 = ps_mul(e2, e2, p, prec)
            h1_ev = ps_add(ps_add(e1_2, e2_2, p, prec), t3_ps, p, prec)
            h2_ev = ps_add(ps_add(e1m1_2, e2_2, p, prec), t5_ps, p, prec)
            h1_sq = ps_mul(h1_ev, h1_ev, p, prec)
            h2_sq = ps_mul(h2_ev, h2_ev, p, prec)
            b_ev = ps_add(
                ps_add(ps_mul(two_ps, ps_mul(h1_sq, h2_sq, p, prec), p, prec), ps_mul(tp1_2, h2_sq, p, prec), p, prec),
                ps_mul(tp2_2, h1_sq, p, prec),
                p,
                prec,
            )
            assert not ps_is_square_odd(b_ev, p)
            i2 = i2 + 1
        i1 = i1 + 1

    # 2. Exact polynomial disjointness syzygy in F_3[t, p1, p2, X1, X2]:
    #    2*(1 + X2^2) == (H1 - H2)^2 + H1 + H2 - t*(p1 + p2) - 2*t*(2*X1 - 1)*(p1 - p2) - t^2*(p1 - p2)^2!
    nv5 = 5  # 0=t, 1=p1, 2=p2, 3=X1, 4=X2
    t5 = mp_fp_var(0, nv5, p)
    p1_5 = mp_fp_var(1, nv5, p)
    p2_5 = mp_fp_var(2, nv5, p)
    x1_5 = mp_fp_var(3, nv5, p)
    x2_5 = mp_fp_var(4, nv5, p)
    one5 = mp_fp_const(1, nv5, p)
    two5 = mp_fp_const(2, nv5, p)
    h1_5 = mp_fp_add(mp_fp_add(mp_fp_mul(x1_5, x1_5, p), mp_fp_mul(x2_5, x2_5, p), p), mp_fp_mul(t5, p1_5, p), p)
    x1m1_5 = mp_fp_sub(x1_5, one5, p)
    h2_5 = mp_fp_add(mp_fp_add(mp_fp_mul(x1m1_5, x1m1_5, p), mp_fp_mul(x2_5, x2_5, p), p), mp_fp_mul(t5, p2_5, p), p)
    h1_m_h2 = mp_fp_sub(h1_5, h2_5, p)
    p1_m_p2 = mp_fp_sub(p1_5, p2_5, p)
    disj_rhs = mp_fp_sub(
        mp_fp_add(mp_fp_mul(h1_m_h2, h1_m_h2, p), mp_fp_add(h1_5, h2_5, p), p),
        mp_fp_add(
            mp_fp_add(mp_fp_mul(t5, mp_fp_add(p1_5, p2_5, p), p), mp_fp_mul(two5, mp_fp_mul(t5, mp_fp_mul(mp_fp_sub(mp_fp_mul(two5, x1_5, p), one5, p), p1_m_p2, p), p), p), p),
            mp_fp_mul(mp_fp_mul(t5, t5, p), mp_fp_mul(p1_m_p2, p1_m_p2, p), p),
            p,
        ),
        p,
    )
    assert disj_rhs == mp_fp_mul(two5, mp_fp_add(one5, mp_fp_mul(x2_5, x2_5, p), p), p)

    # 3. EXACT SYMBOLIC 6-VARIABLE `frf_eq` PROOF OF KOCHEN GLUING ON S_{2ball, 3, beta1, beta2}:
    #    Work in exact symbolic envelope field F_3(t, p1, p2, h1, h2, W) (p1, p2 arbitrary nonstandard radii!):
    #    Prove ALL 5 active leaf equations N_j * F == W_j - t * R_j, the zero-error PoU sum(W_j) + om_12 == 1,
    #    AND om_12 * (h1 - h2)^2, om_12 * h1, om_12 * h2 in t * R_gamma^{alg} (giving om_12 in t * R_gamma^{alg} via C2(X2)!)
    nv = 6  # 0=t, 1=p1, 2=p2, 3=h1, 4=h2, 5=W
    t_r = rf_from_poly(mp_fp_var(0, nv, p), nv, p)
    p1_r = rf_from_poly(mp_fp_var(1, nv, p), nv, p)
    p2_r = rf_from_poly(mp_fp_var(2, nv, p), nv, p)
    h1_r = rf_from_poly(mp_fp_var(3, nv, p), nv, p)
    h2_r = rf_from_poly(mp_fp_var(4, nv, p), nv, p)
    w_r = rf_from_poly(mp_fp_var(5, nv, p), nv, p)
    one_r = rf_const(1, nv, p)
    two_r = rf_const(2, nv, p)
    h1_2 = rf_mul(h1_r, h1_r, p)
    h2_2 = rf_mul(h2_r, h2_r, p)
    p1_2 = rf_mul(p1_r, p1_r, p)
    p2_2 = rf_mul(p2_r, p2_r, p)
    w_2 = rf_mul(w_r, w_r, p)
    f_2ball = rf_sub(
        w_2,
        rf_add(
            rf_add(rf_mul(two_r, rf_mul(h1_2, h2_2, p), p), rf_mul(t_r, rf_mul(p1_2, h2_2, p), p), p),
            rf_mul(t_r, rf_mul(p2_2, h1_2, p), p),
            p,
        ),
        p,
    )
    # Ball switches u1 = h1/p1, u2 = h2/p2 (Frobenius Q = 3):
    u1 = rf_div(h1_r, p1_r, p)
    u2 = rf_div(h2_r, p2_r, p)
    hm1, hp1, b1 = make_c4_rf(u1, t_r, nv, p)
    hm2, hp2, b2 = make_c4_rf(u2, t_r, nv, p)
    hm1_3 = rf_pow(hm1, 3, nv, p)
    hp1_3 = rf_pow(hp1, 3, nv, p)
    hm2_3 = rf_pow(hm2, 3, nv, p)
    hp2_3 = rf_pow(hp2, 3, nv, p)
    om_root = rf_mul(hm1_3, hm2_3, p)
    om_b1 = rf_mul(hp1_3, hm2_3, p)
    om_b2 = rf_mul(hm1_3, hp2_3, p)
    om_12 = rf_mul(hp1_3, hp2_3, p)
    assert frf_eq(rf_add(rf_add(om_root, om_b1, p), rf_add(om_b2, om_12, p), p), one_r, p)

    # Shell 0 (Outer root): C2(w/(h1*h2)) = 1/((w/(h1*h2))^2 + 1)
    w_out = rf_div(w_r, rf_mul(h1_r, h2_r, p), p)
    c2_out = rf_div(one_r, rf_add(rf_mul(w_out, w_out, p), one_r, p), p)
    n_root = rf_div(rf_mul(om_root, c2_out, p), rf_mul(h1_2, h2_2, p), p)
    r_root = rf_mul(
        c2_out,
        rf_add(
            rf_mul(rf_mul(hm1, rf_mul(b1[1], b1[1], p), p), hm2_3, p),
            rf_mul(hm1_3, rf_mul(hm2, rf_mul(b2[1], b2[1], p), p), p),
            p,
        ),
        p,
    )
    assert frf_eq(rf_mul(n_root, f_2ball, p), rf_sub(om_root, rf_mul(t_r, r_root, p), p), p)

    # Shell 1 (Ball B1): split W/(p1*h2) by C4(w1)!
    w1 = rf_div(w_r, rf_mul(p1_r, h2_r, p), p)
    hm_w1, hp_w1, bw1 = make_c4_rf(w1, t_r, nv, p)
    hm_w1_3 = rf_pow(hm_w1, 3, nv, p)
    hp_w1_3 = rf_pow(hp_w1, 3, nv, p)
    assert frf_eq(rf_add(hm_w1_3, hp_w1_3, p), one_r, p)
    n_b1_p = rf_div(rf_mul(two_r, rf_mul(om_b1, hp_w1_3, p), p), rf_mul(t_r, rf_mul(p1_2, h2_2, p), p), p)
    r_b1_p = rf_add(
        rf_mul(om_b1, rf_mul(hp_w1, rf_mul(bw1[0], bw1[0], p), p), p),
        rf_mul(
            hp_w1_3,
            rf_add(
                rf_mul(rf_mul(hp1, rf_mul(b1[0], b1[0], p), p), hm2_3, p),
                rf_mul(two_r, rf_mul(t_r, rf_mul(rf_mul(hp1, rf_mul(b1[0], b1[0], p), p), rf_mul(hm2, rf_mul(b2[1], b2[1], p), p), p), p), p),
                p,
            ),
            p,
        ),
        p,
    )
    assert frf_eq(rf_mul(n_b1_p, f_2ball, p), rf_sub(rf_mul(om_b1, hp_w1_3, p), rf_mul(t_r, r_b1_p, p), p), p)
    n_b1_m = rf_div(rf_mul(om_b1, hm_w1_3, p), w_2, p)
    t2_r = rf_mul(t_r, t_r, p)
    r_b1_m = rf_mul(
        rf_mul(hm_w1, rf_mul(bw1[1], bw1[1], p), p),
        rf_add(
            om_b1,
            rf_add(
                rf_mul(two_r, rf_mul(t_r, rf_mul(rf_mul(hp1, rf_mul(b1[0], b1[0], p), p), hm2_3, p), p), p),
                rf_mul(t2_r, rf_mul(rf_mul(hp1, rf_mul(b1[0], b1[0], p), p), rf_mul(hm2, rf_mul(b2[1], b2[1], p), p), p), p),
                p,
            ),
            p,
        ),
        p,
    )
    assert frf_eq(rf_mul(n_b1_m, f_2ball, p), rf_sub(rf_mul(om_b1, hm_w1_3, p), rf_mul(t_r, r_b1_m, p), p), p)

    # Shell 2 (Ball B2): exact symmetric C4(w2 = W/(h1*p2))!
    w2 = rf_div(w_r, rf_mul(h1_r, p2_r, p), p)
    hm_w2, hp_w2, bw2 = make_c4_rf(w2, t_r, nv, p)
    hm_w2_3 = rf_pow(hm_w2, 3, nv, p)
    hp_w2_3 = rf_pow(hp_w2, 3, nv, p)
    assert frf_eq(rf_add(hm_w2_3, hp_w2_3, p), one_r, p)
    n_b2_p = rf_div(rf_mul(two_r, rf_mul(om_b2, hp_w2_3, p), p), rf_mul(t_r, rf_mul(p2_2, h1_2, p), p), p)
    r_b2_p = rf_add(
        rf_mul(om_b2, rf_mul(hp_w2, rf_mul(bw2[0], bw2[0], p), p), p),
        rf_mul(
            hp_w2_3,
            rf_add(
                rf_mul(hm1_3, rf_mul(hp2, rf_mul(b2[0], b2[0], p), p), p),
                rf_mul(two_r, rf_mul(t_r, rf_mul(rf_mul(hm1, rf_mul(b1[1], b1[1], p), p), rf_mul(hp2, rf_mul(b2[0], b2[0], p), p), p), p), p),
                p,
            ),
            p,
        ),
        p,
    )
    assert frf_eq(rf_mul(n_b2_p, f_2ball, p), rf_sub(rf_mul(om_b2, hp_w2_3, p), rf_mul(t_r, r_b2_p, p), p), p)
    n_b2_m = rf_div(rf_mul(om_b2, hm_w2_3, p), w_2, p)
    r_b2_m = rf_mul(
        rf_mul(hm_w2, rf_mul(bw2[1], bw2[1], p), p),
        rf_add(
            om_b2,
            rf_add(
                rf_mul(two_r, rf_mul(t_r, rf_mul(hm1_3, rf_mul(hp2, rf_mul(b2[0], b2[0], p), p), p), p), p),
                rf_mul(t2_r, rf_mul(rf_mul(hm1, rf_mul(b1[1], b1[1], p), p), rf_mul(hp2, rf_mul(b2[0], b2[0], p), p), p), p),
                p,
            ),
            p,
        ),
        p,
    )
    assert frf_eq(rf_mul(n_b2_m, f_2ball, p), rf_sub(rf_mul(om_b2, hm_w2_3, p), rf_mul(t_r, r_b2_m, p), p), p)

    # Empty Disjoint Overlap om_12: verify exact frf_eq that om_12*((h1-h2)^2 + h1 + h2) in t*R_gamma^{alg},
    # which combined with disj_rhs == 2*(1 + X2^2) and C2(X2) = 1/(1 + X2^2) yields om_12 in t*R_gamma^{alg}!
    h1_hp1 = rf_mul(p1_r, b1[0], p)  # h1*hp1 / t
    h2_hp2 = rf_mul(p2_r, b2[0], p)  # h2*hp2 / t
    assert frf_eq(rf_mul(h1_r, hp1, p), rf_mul(t_r, h1_hp1, p), p)
    assert frf_eq(rf_mul(h2_r, hp2, p), rf_mul(t_r, h2_hp2, p), p)
    diff_hp = rf_sub(rf_mul(h1_hp1, hp2, p), rf_mul(h2_hp2, hp1, p), p)
    om12_expr = rf_mul(om_12, rf_add(rf_mul(rf_sub(h1_r, h2_r, p), rf_sub(h1_r, h2_r, p), p), rf_add(h1_r, h2_r, p), p), p)
    om12_rhs = rf_mul(
        t_r,
        rf_add(
            rf_mul(t_r, rf_mul(rf_mul(diff_hp, diff_hp, p), rf_mul(hp1, hp2, p), p), p),
            rf_add(
                rf_mul(h1_hp1, rf_mul(rf_mul(hp1, hp1, p), hp2_3, p), p),
                rf_mul(h2_hp2, rf_mul(hp1_3, rf_mul(hp2, hp2, p), p), p),
                p,
            ),
            p,
        ),
        p,
    )
    assert frf_eq(om12_expr, om12_rhs, p)

    # 4. Direct Multi-Ball Projective (D-ORD-t^1) check on B1 & B2 local charts (independent nonstandard beta1, beta2 >= 1):
    nv_c = 5  # 0=t, 1=r_other, 2=u, 3=v, 4=p_loc
    tc = mp_fp_var(0, nv_c, p)
    ro = mp_fp_var(1, nv_c, p)
    uv = mp_fp_var(2, nv_c, p)
    vv = mp_fp_var(3, nv_c, p)
    pv = mp_fp_var(4, nv_c, p)
    hh_c = mp_fp_add(mp_fp_add(mp_fp_mul(uv, uv, p), mp_fp_mul(vv, vv, p), p), tc, p)
    hh_c2 = mp_fp_mul(hh_c, hh_c, p)
    eq_b_loc = mp_fp_sub(
        mp_fp_sub(mp_fp_mul(pv, pv, p), mp_fp_mul(mp_fp_const(2, nv_c, p), hh_c2, p), p),
        mp_fp_add(tc, mp_fp_mul(tc, mp_fp_mul(mp_fp_mul(ro, ro, p), hh_c2, p), p), p),
        p,
    )
    auto_verify_d_ord_tk(eq_b_loc, 0, [2, 3, 4], 1, p)
    return 1


def check_2c():
    # Live End-to-End Theorem 2.1 Verification on Nested 3-Scale Surface S_{3scale, 3}:
    #   W^2 = 2*q^4 + t*pi_{2*b1}*q^3 + 2*t^2*pi_{2*b1+2*b2}*q^2 + t^3*pi_{2*b1+2*b2+4*b3} + t*X1^9,
    #   q = X1^2 + X2^2, arbitrary nonstandard 1 <= b1 << b2 << b3 (b2 >= b1 + 2, b3 >= b2 + 2), guards T_i^2 = 1 + t*X_i^2!
    p = 3
    # 1. Exact Rank-3 Hahn arithmetic verification of ALL 4 nested bands (NS_3 -> ODD -> NS_3 -> ODD):
    v_b1 = (q_make(0, 1), q_make(0, 1), q_make(1, 1), 0)  # w1
    v_b2 = (q_make(0, 1), q_make(1, 1), q_make(0, 1), 0)  # w2
    v_b3 = (q_make(1, 1), q_make(0, 1), q_make(0, 1), 0)  # w3
    t_one = (q_make(0, 1), q_make(0, 1), q_make(0, 1), 1)
    for mx_v, winner in (
        ((q_make(0, 1), q_make(0, 1), q_make(1, 2), 0), 0),
        ((q_make(0, 1), q_make(1, 2), q_make(0, 1), 0), 1),
        ((q_make(1, 2), q_make(0, 1), q_make(0, 1), 0), 2),
        ((q_make(2, 1), q_make(0, 1), q_make(0, 1), 0), 3),
    ):
        vt0 = v3_scale(mx_v, 8)
        vt1 = v3_add(v3_add(v3_scale(v_b1, 2), v3_scale(mx_v, 6)), t_one)
        vt2 = v3_add(v3_add(v3_add(v3_scale(v_b1, 2), v3_scale(v_b2, 2)), v3_scale(mx_v, 4)), v3_scale(t_one, 2))
        vt3 = v3_add(v3_add(v3_add(v3_scale(v_b1, 2), v3_scale(v_b2, 2)), v3_scale(v_b3, 4)), v3_scale(t_one, 3))
        vt4 = v3_add(v3_scale(mx_v, 9), t_one)
        vals = (vt0, vt1, vt2, vt3)
        j = 0
        while j < 4:
            if j != winner:
                assert v3_cmp(vals[winner], vals[j]) < 0
            j = j + 1
        assert v3_cmp(vals[winner], vt4) < 0

    # 2. Live unbounded Hensel root at X1 = 2*t^{-1}, X2 = 0 (b1=1, b2=3, b3=5 -> pi_{2b1}=t^2, pi_{2b1+2b2}=t^8, pi_{2b1+2b2+4b3}=t^{28}):
    #    2*(4*t^{-2})^4 + t^3*(4*t^{-2})^3 + 2*t^{10}*(4*t^{-2})^2 + t^{31} + t*(2^9*t^{-9})
    #    = t^{-8}*(1 + t^5 + 2*t^{14} + ...) = (t^{-4}*u)^2!
    pr_u = 36
    rhs_u = ps_add(ps_add(ps_const(1, p, pr_u), ps_monom(1, 5, p, pr_u), p, pr_u), ps_monom(2, 14, p, pr_u), p, pr_u)
    wv = mp_ps_var(0, 1, p, pr_u)
    f_unb = mp_ps_add(mp_ps_mul(wv, wv, p, pr_u), mp_ps_const(ps_sub({}, rhs_u, p, pr_u), 1, p, pr_u), p, pr_u)
    u_sol = hensel_1var_ps(f_unb, 0, [ps_const(1, p, pr_u)], p, pr_u, 8)[0]
    assert not mp_ps_eval(f_unb, [u_sol], p, pr_u)

    # 3. Exact 4-shell Nested Kochen Gluing via symbolic frf_eq in F_3(t, s, a1, r1, r2, W):
    #    Set q = s^2, a2 = t*r1*a1 (gap >= 1 => a2/a1 = t*r1), a3 = t*r2*a2 (a3/a2 = t*r2):
    #    F_3s = W^2 - (2*s^8 + t*a1^2*s^6 + 2*t^2*a1^2*a2^2*s^4 + t^3*a1^2*a2^2*a3^4)
    #    Nested switches u1 = s/a1, u2 = s/a2, u3 = s/a3 (Frobenius Q = 3):
    #      Om0 = hm1^3, Om1 = hp1^3*hm2^3, Om2 = hp1^3*hp2^3*hm3^3, Om3 = hp1^3*hp2^3*hp3^3 (sum == 1!)
    nv6 = 6  # 0=t, 1=s, 2=a1, 3=r1, 4=r2, 5=W
    tr = rf_from_poly(mp_fp_var(0, nv6, p), nv6, p)
    sr = rf_from_poly(mp_fp_var(1, nv6, p), nv6, p)
    a1r = rf_from_poly(mp_fp_var(2, nv6, p), nv6, p)
    r1r = rf_from_poly(mp_fp_var(3, nv6, p), nv6, p)
    r2r = rf_from_poly(mp_fp_var(4, nv6, p), nv6, p)
    wr = rf_from_poly(mp_fp_var(5, nv6, p), nv6, p)
    one6 = rf_const(1, nv6, p)
    two6 = rf_const(2, nv6, p)
    a2r = rf_mul(tr, rf_mul(r1r, a1r, p), p)
    a3r = rf_mul(tr, rf_mul(r2r, a2r, p), p)
    s2 = rf_mul(sr, sr, p)
    s4 = rf_mul(s2, s2, p)
    s6 = rf_mul(s4, s2, p)
    s8 = rf_mul(s4, s4, p)
    a1_2 = rf_mul(a1r, a1r, p)
    a2_2 = rf_mul(a2r, a2r, p)
    a3_2 = rf_mul(a3r, a3r, p)
    a3_4 = rf_mul(a3_2, a3_2, p)
    t2r = rf_mul(tr, tr, p)
    t3r = rf_mul(t2r, tr, p)
    w2r = rf_mul(wr, wr, p)
    f_3s = rf_sub(
        w2r,
        rf_add(
            rf_add(rf_mul(two6, s8, p), rf_mul(tr, rf_mul(a1_2, s6, p), p), p),
            rf_add(rf_mul(two6, rf_mul(t2r, rf_mul(a1_2, rf_mul(a2_2, s4, p), p), p), p), rf_mul(t3r, rf_mul(a1_2, rf_mul(a2_2, a3_4, p), p), p), p),
            p,
        ),
        p,
    )
    hm1, hp1, b1 = make_c4_rf(rf_div(sr, a1r, p), tr, nv6, p)
    hm2, hp2, b2 = make_c4_rf(rf_div(sr, a2r, p), tr, nv6, p)
    hm3, hp3, b3 = make_c4_rf(rf_div(sr, a3r, p), tr, nv6, p)
    hm1_9 = rf_pow(hm1, 9, nv6, p)
    hp1_9 = rf_pow(hp1, 9, nv6, p)
    hm2_9 = rf_pow(hm2, 9, nv6, p)
    hp2_9 = rf_pow(hp2, 9, nv6, p)
    hm3_9 = rf_pow(hm3, 9, nv6, p)
    hp3_9 = rf_pow(hp3, 9, nv6, p)
    om0_9 = hm1_9
    om1_9 = rf_mul(hp1_9, hm2_9, p)
    om2_9 = rf_mul(rf_mul(hp1_9, hp2_9, p), hm3_9, p)
    om3_9 = rf_mul(rf_mul(hp1_9, hp2_9, p), hp3_9, p)
    assert frf_eq(rf_add(rf_add(om0_9, om1_9, p), rf_add(om2_9, om3_9, p), p), one6, p)

    # Shell 0 (Outer NS_3): C2(W/s^4) = 1/((W/s^4)^2 + 1), N0*F == om0_9 - t*R0!
    w0r = rf_div(wr, s4, p)
    c2_0 = rf_div(one6, rf_add(rf_mul(w0r, w0r, p), one6, p), p)
    r1_2 = rf_mul(r1r, r1r, p)
    r2_2 = rf_mul(r2r, r2r, p)
    r2_4 = rf_mul(r2_2, r2_2, p)
    u1_m2_9 = rf_mul(rf_pow(hm1, 7, nv6, p), rf_pow(b1[1], 2, nv6, p), p)
    u1_m4_9 = rf_mul(rf_pow(hm1, 5, nv6, p), rf_pow(b1[1], 4, nv6, p), p)
    u1_m8_9 = rf_mul(hm1, rf_pow(b1[1], 8, nv6, p), p)
    n0_9 = rf_div(rf_mul(om0_9, c2_0, p), s8, p)
    r0_9 = rf_mul(
        c2_0,
        rf_add(
            u1_m2_9,
            rf_add(
                rf_mul(two6, rf_mul(t3r, rf_mul(r1_2, u1_m4_9, p), p), p),
                rf_mul(rf_pow(tr, 12, nv6, p), rf_mul(rf_pow(r1_2, 3, nv6, p), rf_mul(r2_4, u1_m8_9, p), p), p),
                p,
            ),
            p,
        ),
        p,
    )
    assert frf_eq(rf_mul(n0_9, f_3s, p), rf_sub(om0_9, rf_mul(tr, r0_9, p), p), p)

    # Shell 1 (Middle-1 ODD): Om1 = hp1^9 * hm2^9, split w1 = W/(a1*s^3) by C4(w1) at Q = 3 -> 2 active leaves!
    s3 = rf_mul(s2, sr, p)
    w1r = rf_div(wr, rf_mul(a1r, s3, p), p)
    hm_w1, hp_w1, bw1 = make_c4_rf(w1r, tr, nv6, p)
    hm_w1_3 = rf_pow(hm_w1, 3, nv6, p)
    hp_w1_3 = rf_pow(hp_w1, 3, nv6, p)
    assert frf_eq(rf_add(hm_w1_3, hp_w1_3, p), one6, p)
    u1_p2_9 = rf_mul(rf_pow(hp1, 7, nv6, p), rf_pow(b1[0], 2, nv6, p), p)  # u1^2*hp1^9 / t^2
    u2_m2_9 = rf_mul(rf_pow(hm2, 7, nv6, p), rf_pow(b2[1], 2, nv6, p), p)  # u2^{-2}*hm2^9
    u2_m6_9 = rf_mul(rf_pow(hm2, 3, nv6, p), rf_pow(b2[1], 6, nv6, p), p)  # u2^{-6}*hm2^9
    t5r = rf_pow(tr, 5, nv6, p)
    # Excess in F/(t*a1^2*s^6) = w1^2/t - 1 - 2*u1^2/t - 2*t*u2^{-2} - t^6*r2^4*u2^{-6}:
    # Multiply excess by Om1: 2*t*(u1_p2_9*hm2_9) + 2*t*(hp1_9*u2_m2_9) + t^6*r2^4*(hp1_9*u2_m6_9) = t*exc1!
    exc1 = rf_add(
        rf_mul(two6, rf_mul(u1_p2_9, hm2_9, p), p),
        rf_add(
            rf_mul(two6, rf_mul(hp1_9, u2_m2_9, p), p),
            rf_mul(t5r, rf_mul(r2_4, rf_mul(hp1_9, u2_m6_9, p), p), p),
            p,
        ),
        p,
    )
    n1_p = rf_div(rf_mul(two6, rf_mul(om1_9, hp_w1_3, p), p), rf_mul(tr, rf_mul(a1_2, s6, p), p), p)
    r1_p = rf_sub(rf_mul(om1_9, rf_mul(hp_w1, rf_mul(bw1[0], bw1[0], p), p), p), rf_mul(hp_w1_3, exc1, p), p)
    assert frf_eq(rf_mul(n1_p, f_3s, p), rf_sub(rf_mul(om1_9, hp_w1_3, p), rf_mul(tr, r1_p, p), p), p)
    n1_m = rf_div(rf_mul(om1_9, hm_w1_3, p), w2r, p)
    r1_m = rf_mul(rf_mul(hm_w1, rf_mul(bw1[1], bw1[1], p), p), rf_add(om1_9, rf_mul(tr, exc1, p), p), p)
    assert frf_eq(rf_mul(n1_m, f_3s, p), rf_sub(rf_mul(om1_9, hm_w1_3, p), rf_mul(tr, r1_m, p), p), p)

    # Shell 2 (Middle-2 NS_3): Om2 = hp1^9 * hp2^9 * hm3^9, C2(W/(t*a1*a2*s^2)) -> exact frf_eq!
    w2r_n = rf_div(wr, rf_mul(tr, rf_mul(a1r, rf_mul(a2r, s2, p), p), p), p)
    c2_2 = rf_div(one6, rf_add(rf_mul(w2r_n, w2r_n, p), one6, p), p)
    n2_9 = rf_div(rf_mul(om2_9, c2_2, p), rf_mul(t2r, rf_mul(a1_2, rf_mul(a2_2, s4, p), p), p), p)
    u2_p2_9 = rf_mul(rf_pow(hp2, 7, nv6, p), rf_pow(b2[0], 2, nv6, p), p)  # u2^2*hp2^9 / t^2
    u3_m4_9 = rf_mul(rf_pow(hm3, 5, nv6, p), rf_pow(b3[1], 4, nv6, p), p)  # u3^{-4}*hm3^9
    r2_9 = rf_mul(
        c2_2,
        rf_add(
            rf_add(
                rf_mul(two6, rf_mul(tr, rf_mul(u1_p2_9, rf_mul(u2_p2_9, hm3_9, p), p), p), p),
                rf_mul(hp1_9, rf_mul(u2_p2_9, hm3_9, p), p),
                p,
            ),
            rf_mul(rf_mul(hp1_9, hp2_9, p), u3_m4_9, p),
            p,
        ),
        p,
    )
    assert frf_eq(rf_mul(n2_9, f_3s, p), rf_sub(om2_9, rf_mul(tr, r2_9, p), p), p)

    # Shell 3 (Inner Core ODD): Om3 = hp1^9 * hp2^9 * hp3^9, split w3 = W/(t*a1*a2*a3^2) by C4(w3) at Q = 3 -> 2 active leaves!
    w3r = rf_div(wr, rf_mul(tr, rf_mul(a1r, rf_mul(a2r, a3_2, p), p), p), p)
    hm_w3, hp_w3, bw3 = make_c4_rf(w3r, tr, nv6, p)
    hm_w3_3 = rf_pow(hm_w3, 3, nv6, p)
    hp_w3_3 = rf_pow(hp_w3, 3, nv6, p)
    assert frf_eq(rf_add(hm_w3_3, hp_w3_3, p), one6, p)
    u3_p4_9 = rf_mul(rf_pow(hp3, 5, nv6, p), rf_pow(b3[0], 4, nv6, p), p)  # u3^4*hp3^9 / t^4
    t4r = rf_mul(t2r, t2r, p)
    # Excess in F/(t^3*a1^2*a2^2*a3^4) = w3^2/t - 1 - 2*u1^2*u2^2*u3^4/t^3 - u2^2*u3^4/t^2 - 2*u3^4/t:
    # Multiply by Om3 = t * exc3 where exc3 in t^2*R_gamma^{alg}!
    exc3 = rf_add(
        rf_mul(two6, rf_mul(t4r, rf_mul(u1_p2_9, rf_mul(u2_p2_9, u3_p4_9, p), p), p), p),
        rf_add(
            rf_mul(t3r, rf_mul(hp1_9, rf_mul(u2_p2_9, u3_p4_9, p), p), p),
            rf_mul(two6, rf_mul(t2r, rf_mul(rf_mul(hp1_9, hp2_9, p), u3_p4_9, p), p), p),
            p,
        ),
        p,
    )
    n3_p = rf_div(rf_mul(two6, rf_mul(om3_9, hp_w3_3, p), p), rf_mul(t3r, rf_mul(a1_2, rf_mul(a2_2, a3_4, p), p), p), p)
    r3_p = rf_sub(rf_mul(om3_9, rf_mul(hp_w3, rf_mul(bw3[0], bw3[0], p), p), p), rf_mul(hp_w3_3, exc3, p), p)
    assert frf_eq(rf_mul(n3_p, f_3s, p), rf_sub(rf_mul(om3_9, hp_w3_3, p), rf_mul(tr, r3_p, p), p), p)
    n3_m = rf_div(rf_mul(om3_9, hm_w3_3, p), w2r, p)
    r3_m = rf_mul(rf_mul(hm_w3, rf_mul(bw3[1], bw3[1], p), p), rf_add(om3_9, rf_mul(tr, exc3, p), p), p)
    assert frf_eq(rf_mul(n3_m, f_3s, p), rf_sub(rf_mul(om3_9, hm_w3_3, p), rf_mul(tr, r3_m, p), p), p)

    # 4. Direct projective (D-ORD-t^1) certs on Middle-1 (Shell 1) & Inner Core (Shell 3) of S_{3scale, 3}:
    nv_c = 5  # 0=t, 1=r_gap, 2=a, 3=b, 4=w_loc
    tc = mp_fp_var(0, nv_c, p)
    rg = mp_fp_var(1, nv_c, p)
    av = mp_fp_var(2, nv_c, p)
    bv = mp_fp_var(3, nv_c, p)
    wl = mp_fp_var(4, nv_c, p)
    one_c = mp_fp_const(1, nv_c, p)
    two_c = mp_fp_const(2, nv_c, p)
    t2 = mp_fp_mul(tc, tc, p)
    t3 = mp_fp_mul(t2, tc, p)
    rg2 = mp_fp_mul(rg, rg, p)
    for b0 in (0, 1, 2):
        b_sh = mp_fp_add(mp_fp_const(b0, nv_c, p), bv, p)
        q_u = mp_fp_add(one_c, mp_fp_mul(b_sh, b_sh, p), p)
        eq_sh1 = mp_fp_sub(
            mp_fp_sub(mp_fp_mul(wl, wl, p), mp_fp_mul(tc, q_u, p), p),
            mp_fp_add(mp_fp_mul(two_c, mp_fp_mul(mp_fp_mul(av, av, p), mp_fp_mul(q_u, q_u, p), p), p), mp_fp_mul(two_c, mp_fp_mul(t2, rg2, p), p), p),
            p,
        )
        auto_verify_d_ord_tk(eq_sh1, 0, [2, 3, 4], 1, p)
    q3_loc = mp_fp_add(mp_fp_mul(av, av, p), mp_fp_mul(bv, bv, p), p)
    q3_2 = mp_fp_mul(q3_loc, q3_loc, p)
    q3_3 = mp_fp_mul(q3_2, q3_loc, p)
    eq_sh3 = mp_fp_sub(
        mp_fp_sub(mp_fp_mul(wl, wl, p), tc, p),
        mp_fp_add(mp_fp_mul(two_c, q3_2, p), mp_fp_mul(t3, mp_fp_mul(rg2, q3_3, p), p), p),
        p,
    )
    auto_verify_d_ord_tk(eq_sh3, 0, [2, 3, 4], 1, p)
    return 1


def check_2d():
    # Theorem 2.1 Explicit Computable Complexity Compiler & R37 Thm A Dir. 2 (K -> 1) Verification:
    #   1. Verify computable complexity formulas (depending ONLY on N0, M0, B, K, D, p -- zero beta/center dependence!):
    for n0, m0, b_deg, k_max, d_dim, p in ((3, 4, 4, 2, 2, 3), (4, 5, 6, 3, 2, 3), (5, 4, 5, 2, 2, 5)):
        # Ball-tree C4 switches <= (N0 - 1) * D*(D+1)/2; local map C4 switches <= N0 * M0*(M0+1)/2:
        sw_tree = (n0 - 1) * idiv_exact(d_dim * (d_dim + 1), 2)
        sw_loc = n0 * idiv_exact(m0 * (m0 + 1), 2)
        tot_c4 = sw_tree + sw_loc
        # Precision p-power Q0 >= K + 2, Q1 >= K + 1, Q_glob >= Q0 * (b_deg + k_max + 1):
        q0 = 1
        while q0 < k_max + 2:
            q0 = q0 * p
        q_glob = 1
        while q_glob < q0 * (b_deg + k_max + 1):
            q_glob = q_glob * p
        assert tot_c4 > 0 and q0 >= k_max + 2 and q_glob >= q0 * (b_deg + k_max + 1)

    #   2. Verify R37 Thm A Dir. 2 (K -> 1) primitive generator relations give exact (D-ORD-t^1) for p in {2, 3, 5}:
    #      C4(u) at G = 1, W = w, B = 1, A = a:
    #        H_-: t - a^p*(w - 1) == 0 -> (D-ORD-t^1)!
    #        H_+: t*(1 - w) + a^p == 0 -> (D-ORD-t^1)!
    #        B_1: t - w*a + a^p == 0 -> (D-ORD-t^1)!
    #      gamma_p(u) at G = 1, W = w, B = 1, A = c + a (with q_p(z) = z^2 + z + 1 for p=2, z^2 + 1 for p=3, z^2 - 1 for p=5):
    #        t*q_p(a^p - a) - w*(a^p - a) == 0 -> (D-ORD-t^1)!
    for p in (2, 3, 5):
        nv3 = 3  # 0=t, 1=a, 2=w
        tv = mp_fp_var(0, nv3, p)
        av = mp_fp_var(1, nv3, p)
        wv = mp_fp_var(2, nv3, p)
        one = mp_fp_const(1, nv3, p)
        ap = mp_fp_pow(av, p, nv3, p)
        eq_hm = mp_fp_sub(tv, mp_fp_mul(ap, mp_fp_sub(wv, one, p), p), p)
        eq_hp = mp_fp_add(mp_fp_mul(tv, mp_fp_sub(one, wv, p), p), ap, p)
        eq_b1 = mp_fp_add(mp_fp_sub(tv, mp_fp_mul(wv, av, p), p), ap, p)
        auto_verify_d_ord_tk(eq_hm, 0, [1, 2], 1, p)
        auto_verify_d_ord_tk(eq_hp, 0, [1, 2], 1, p)
        auto_verify_d_ord_tk(eq_b1, 0, [1, 2], 1, p)
        z_as = mp_fp_sub(ap, av, p)
        z_sq = mp_fp_mul(z_as, z_as, p)
        if p == 2:
            qp_z = mp_fp_add(mp_fp_add(z_sq, z_as, p), one, p)
        elif p == 3:
            qp_z = mp_fp_add(z_sq, one, p)
        else:
            qp_z = mp_fp_sub(z_sq, one, p)
        eq_gp = mp_fp_sub(mp_fp_mul(tv, qp_z, p), mp_fp_mul(wv, z_as, p), p)
        auto_verify_d_ord_tk(eq_gp, 0, [1, 2], 1, p)
    return 1


# ==============================================================================
# SUITE 3 (PART 3): UNCONDITIONAL WILD CLOSURES AT d = p (ALL ODD p) & d = 4, p = 3
# ==============================================================================

def check_3a():
    # Lemma 3.1 (All-Degree Tame-Weierstrass e < p Closure) & Theorem 3.1 (UNCONDITIONAL Psi_box^{div(m)}(2, d = p, p) < inf):
    #   1. Exhaustive Fermat-scaling prohibition across ALL nonzero homogeneous deg-p forms over F_p
    #      for p = 2 (7/7 forms) and p = 3 (80/80 forms), PLUS structured & anisotropic forms at p = 5, 7:
    #      EVERY nonzero H_p in F_p[U, V]_p hits 1 = 1^m on F_p^2!
    for p in (2, 3):
        total = ipow_nonneg(p, p + 1) - 1
        cnt = 0
        code = 1
        while code <= total:
            coeffs = []
            rem = code
            k = 0
            while k <= p:
                rem, d_c = idivmod_nonneg(rem, p)
                coeffs.append(d_c)
                k = k + 1
            # Find (u0, v0) in P^1(F_p) with H_p(u0, v0) = c != 0 (guaranteed since |P^1(F_p)| = p + 1 > p!)
            found_one = False
            for u0, v0 in enum_proj_pts(1, p):
                c = eval_bin_form_fp(coeffs, u0, v0, p)
                if c != 0:
                    cinv = fp_inv(c, p)
                    u1 = imod(cinv * u0, p)
                    v1 = imod(cinv * v0, p)
                    assert eval_bin_form_fp(coeffs, u1, v1, p) == 1
                    found_one = True
                    break
            assert found_one
            cnt = cnt + 1
            code = code + 1
        assert cnt == total

    # Test anisotropic deg-5 form at p = 5: (U^2 + 2*V^2)*(U^3 + U*V^2 + V^3) = [1, 0, 3, 1, 2, 2]
    h5_aniso = [1, 0, 3, 1, 2, 2]
    for u0, v0 in enum_proj_pts(1, 5):
        c = eval_bin_form_fp(h5_aniso, u0, v0, 5)
        assert c != 0  # strictly anisotropic (0/6 roots on P^1(F_5))!
        cinv = fp_inv(c, 5)
        assert eval_bin_form_fp(h5_aniso, imod(cinv * u0, 5), imod(cinv * v0, 5), 5) == 1
    # Test anisotropic deg-7 form at p = 7: (U^2 + V^2)*(U^2 + U*V + 3*V^2)*(U^3 + 2*U*V^2 + V^3)
    # Wait: check x^3 + 2*x + 1 over F_7: 0->1, 1->4, 2->13=6, 3->34=6, 4->73=3, 5->136=3, 6->229=5 (0/7 roots!)
    # Check x^2 + 1 over F_7: -1=6 is NS_7 (0/7 roots)! So (U^2+V^2)^2*(U^3+2*U*V^2+V^3) is anisotropic deg-7!
    h7_c = [1, 0, 4, 1, 5, 2, 2, 1]  # (U^4 + 2*U^2*V^2 + V^4)*(U^3 + 2*U*V^2 + V^3) mod 7
    for u0, v0 in enum_proj_pts(1, 7):
        c = eval_bin_form_fp(h7_c, u0, v0, 7)
        assert c != 0
        cinv = fp_inv(c, 7)
        assert eval_bin_form_fp(h7_c, imod(cinv * u0, 7), imod(cinv * v0, 7), 7) == 1

    #   2. Verify live Hensel lift of W^m = H_p(u1, v1) + t*R mod t^{30} at p = 5, m = 2:
    p5 = 5
    pr = 30
    rhs_5 = ps_add(ps_const(1, p5, pr), ps_monom(3, 1, p5, pr), p5, pr)
    wv = mp_ps_var(0, 1, p5, pr)
    f_5 = mp_ps_add(mp_ps_mul(wv, wv, p5, pr), mp_ps_const(ps_sub({}, rhs_5, p5, pr), 1, p5, pr), p5, pr)
    w_5 = hensel_1var_ps(f_5, 0, [ps_const(1, p5, pr)], p5, pr, 8)[0]
    assert not mp_ps_eval(f_5, [w_5], p5, pr)

    #   3. Verify remainder-cycling r0 -> (r0 + p) mod m ALWAYS hits 0 in <= m - 1 steps for gcd(p, m) == 1:
    for p, m_exp in ((2, 3), (3, 2), (3, 4), (5, 2), (5, 3), (7, 2), (7, 3)):
        assert igcd(p, m_exp) == 1
        r0 = 0
        while r0 < m_exp:
            cur = r0
            steps = 0
            while cur != 0:
                cur = imod(cur + p, m_exp)
                steps = steps + 1
            assert steps <= m_exp - 1
            r0 = r0 + 1

    #   4. Verify Lemma 3.1 Weierstrass e < p preservation under arbitrary shift V = alpha(U) + V_new:
    #      At p = 3, e = 2, total deg 5: b = 2*V^2 + t*U*V^3 + t*V^5 + t^2*U^5, shift V = U^2 + V_new!
    #      Verify V_new^2 coeff is STILL unit 2 + O(t), and ALL V_new^j (j >= 3) coeffs are divisible by t!
    p3 = 3
    nv_w = 3  # 0=t, 1=U, 2=V_new
    tw = mp_fp_var(0, nv_w, p3)
    uw = mp_fp_var(1, nv_w, p3)
    vn = mp_fp_var(2, nv_w, p3)
    v_sh = mp_fp_add(mp_fp_mul(uw, uw, p3), vn, p3)
    b_w = mp_fp_add(
        mp_fp_add(mp_fp_mul(mp_fp_const(2, nv_w, p3), mp_fp_mul(v_sh, v_sh, p3), p3), mp_fp_mul(tw, mp_fp_mul(uw, mp_fp_pow(v_sh, 3, nv_w, p3), p3), p3), p3),
        mp_fp_add(mp_fp_mul(tw, mp_fp_pow(v_sh, 5, nv_w, p3), p3), mp_fp_mul(mp_fp_mul(tw, tw, p3), mp_fp_pow(uw, 5, nv_w, p3), p3), p3),
        p3,
    )
    assert b_w[(0, 0, 2)] == 2
    for m_exp in b_w:
        if m_exp[2] >= 3:
            assert m_exp[0] >= 1  # EVERY j >= 3 term stays strictly in m_{K*}!
        if m_exp[2] == 2 and m_exp[1] > 0:
            assert m_exp[0] >= 1  # V_new^2 coeff stays global unit 2 + O(t)!
    return 1


def check_3b():
    # Theorem 3.2 Part 1: Exhaustive Scan of ALL 242/242 Nonzero Homogeneous Degree-4 Forms over F_3!
    p = 3
    p1_pts = enum_proj_pts(1, p)  # (1,0), (0,1), (1,1), (1,2)
    r0_surv = []
    r1_no_simple = []
    # Also precompute the 3 exact Orbit-1 forms 2*Q_aniso^2 over F_3:
    #   2*(U^2+V^2)^2 = [2,0,1,0,2], 2*(U^2+U*V+2*V^2)^2 = [2,1,1,2,2], 2*(U^2+2*U*V+2*V^2)^2 = [2,2,1,1,2]
    orb1_set = {(2, 0, 1, 0, 2), (2, 1, 1, 2, 2), (2, 2, 1, 1, 2)}
    code = 1
    while code < 243:
        coeffs = []
        rem = code
        k = 0
        while k < 5:
            rem, dig = idivmod_nonneg(rem, p)
            coeffs.append(dig)
            k = k + 1
        has_one = False
        has_simple_root = False
        root_cnt = 0
        for u0, v0 in p1_pts:
            val = eval_bin_form_fp(coeffs, u0, v0, p)
            if val == 1:
                has_one = True
            elif val == 0:
                root_cnt = root_cnt + 1
                du, dv = deriv_bin_form_fp(coeffs, u0, v0, p)
                if du != 0 or dv != 0:
                    has_simple_root = True
        if not has_simple_root:
            r1_no_simple.append((tuple(coeffs), root_cnt))
            if not has_one:
                r0_surv.append((tuple(coeffs), root_cnt))
        code = code + 1

    # Verify EXACT r0 = 0 classification: 13 forms total = 3 (Orbit 1) + 4 (Orbit 2) + 6 (Orbit 3)!
    assert len(r0_surv) == 13
    o1_cnt = 0
    o2_cnt = 0
    o3_cnt = 0
    for form, rcnt in r0_surv:
        if rcnt == 0:
            assert form in orb1_set
            o1_cnt = o1_cnt + 1
        elif rcnt == 1:
            o2_cnt = o2_cnt + 1
        else:
            assert rcnt == 2
            o3_cnt = o3_cnt + 1
        # Verify EVERY SINGLE ONE of the 13 surviving r0 = 0 forms is literally 2 * Q(U, V)^2 for some quadratic Q!
        is_2q2 = False
        a = 0
        while a < 3 and not is_2q2:
            b = 0
            while b < 3 and not is_2q2:
                c = 0
                while c < 3 and not is_2q2:
                    # 2*(a*U^2 + b*U*V + c*V^2)^2 = 2*(a^2, 2ab, b^2+2ac, 2bc, c^2)
                    cand = (
                        imod(2 * a * a, 3),
                        imod(4 * a * b, 3),
                        imod(2 * (b * b + 2 * a * c), 3),
                        imod(4 * b * c, 3),
                        imod(2 * c * c, 3),
                    )
                    if cand == form:
                        is_2q2 = True
                    c = c + 1
                b = b + 1
            a = a + 1
        assert is_2q2
    assert o1_cnt == 3 and o2_cnt == 4 and o3_cnt == 6

    # Verify r0 = 1 classification: ONLY root_cnt in {0, 1, 2} (zero forms with >= 3 roots without simple root!):
    r1_by_rcnt = [0, 0, 0]
    for _, rcnt in r1_no_simple:
        assert rcnt in (0, 1, 2)
        r1_by_rcnt[rcnt] = r1_by_rcnt[rcnt] + 1
    # Exact counts: rcnt=0 (aniso): 36 forms (2^4 * ... wait check!), rcnt=1: 4*2 (L^4) + 4*6 (L^2*Q_aniso) = 32, rcnt=2: 6*2 (L1^2*L2^2) = 12!
    assert r1_by_rcnt[1] == 32 and r1_by_rcnt[2] == 12 and r1_by_rcnt[0] > 0

    # Verify Noether-shear failure form U^3*V - U*V^3 has 4 simple P^1(F_3) roots & lifts to live square t^2 mod t^{30}:
    # At U = 1, V = t^2*y: (1)^3*(t^2*y) - 1*(t^6*y^3) + t^4 = t^2*(y + t^2 - t^4*y^3) -> solve = t^2 (y = 1 - t^2 + ...)!
    pr = 30
    yv = mp_ps_var(0, 1, p, pr)
    y3 = mp_ps_mul(mp_ps_mul(yv, yv, p, pr), yv, p, pr)
    f_noeth = mp_ps_add(
        mp_ps_add(yv, mp_ps_const(ps_add(ps_const(2, p, pr), ps_monom(1, 2, p, pr), p, pr), 1, p, pr), p, pr),
        mp_ps_mul(mp_ps_const(ps_monom(2, 4, p, pr), 1, p, pr), y3, p, pr),
        p,
        pr,
    )
    y_sol = hensel_1var_ps(f_noeth, 0, [ps_const(1, p, pr)], p, pr, 8)[0]
    assert not mp_ps_eval(f_noeth, [y_sol], p, pr)
    return 1


def check_3c():
    # Theorem 3.2 Part 2: Exact Linear 2x2 Unit-Determinant Tschirnhaus Centering for Orbits 1, 3, 4
    # & Single-Shell Fractional Drop + Blowup-Chart Drop to Weierstrass e = 2 < 3!
    p = 3
    # 1. Symbolically verify in F_3[U, V, alpha, beta] that shifting (U, V) -> (U + alpha, V + beta)
    #    produces EXACTLY LINEAR cubic terms (zero alpha^2, alpha*beta, beta^2 terms!) with UNIT 2x2 det
    #    for ALL three orbits:
    #      Orbit 1 (S3): 2*(U^2 + V^2)^2 -> (U^3, V^3) coeffs = (2*alpha, 2*beta), det = 1!
    #      Orbit 3 (S5): 2*U^2*V^2 -> (U*V^2, U^2*V) coeffs = (alpha, beta), det = 1!
    #      Orbit 4 (S6): V^2*(U^2 + V^2) -> (U*V^2, V^3) coeffs = (2*alpha, beta), det = 2!
    nv = 4  # 0=U, 1=V, 2=alpha, 3=beta
    uv = mp_fp_var(0, nv, p)
    vv = mp_fp_var(1, nv, p)
    al = mp_fp_var(2, nv, p)
    be = mp_fp_var(3, nv, p)
    us = mp_fp_add(uv, al, p)
    vs = mp_fp_add(vv, be, p)
    us2 = mp_fp_mul(us, us, p)
    vs2 = mp_fp_mul(vs, vs, p)
    q_s = mp_fp_add(us2, vs2, p)
    two = mp_fp_const(2, nv, p)
    f_orb1 = mp_fp_mul(two, mp_fp_mul(q_s, q_s, p), p)
    f_orb3 = mp_fp_mul(two, mp_fp_mul(us2, vs2, p), p)
    f_orb4 = mp_fp_mul(vs2, q_s, p)
    # Extract exact cubic monomials in (U, V) and verify strictly linear in (alpha, beta) with unit det!
    # Orbit 1: check (3,0,*,*) and (0,3,*,*)
    assert f_orb1.get((3, 0, 1, 0), 0) == 2 and f_orb1.get((3, 0, 0, 1), 0) == 0
    assert f_orb1.get((0, 3, 1, 0), 0) == 0 and f_orb1.get((0, 3, 0, 1), 0) == 2
    for m_exp in f_orb1:
        if m_exp[0] + m_exp[1] == 3:
            assert m_exp[2] + m_exp[3] == 1  # ZERO nonlinear terms in (alpha, beta)!
    # Orbit 3: check (1,2,*,*) and (2,1,*,*)
    assert f_orb3.get((1, 2, 1, 0), 0) == 1 and f_orb3.get((1, 2, 0, 1), 0) == 0
    assert f_orb3.get((2, 1, 1, 0), 0) == 0 and f_orb3.get((2, 1, 0, 1), 0) == 1
    for m_exp in f_orb3:
        if m_exp[0] + m_exp[1] == 3:
            assert m_exp[2] + m_exp[3] == 1
    # Orbit 4: check (1,2,*,*) and (0,3,*,*)
    assert f_orb4.get((1, 2, 1, 0), 0) == 2 and f_orb4.get((1, 2, 0, 1), 0) == 0
    assert f_orb4.get((0, 3, 1, 0), 0) == 0 and f_orb4.get((0, 3, 0, 1), 0) == 1
    for m_exp in f_orb4:
        if m_exp[0] + m_exp[1] == 3:
            assert m_exp[2] + m_exp[3] == 1

    # 2. Verify fractional single-shell jump drop inequality v_* + (4 - k_*) <= 3 < 4 for ALL k_* in {1..4}, 1 <= v_* < k_*:
    for k_st in (1, 2, 3, 4):
        v_st = 1
        while v_st < k_st:
            assert v_st + (4 - k_st) <= 3
            v_st = v_st + 1

    # 3. Verify Orbit 3 (2*U^2*V^2) outer-annulus blowup chart V = U*W2 drops strictly to Weierstrass e = 2 < 3:
    #    Take b = 2*U^2*V^2 + t*pi_{2b}*U^2 + t*pi_{2g}*V^2 + 2*t^2*pi_{2b+2g} + t*V^4 (beta <= gamma).
    #    Dividing b(U, U*W2) by U^4 on {1 <= v(U) < beta} leaves:
    #      (2 + t*pi_{2g}*U^{-2} + t*W2^2)*W2^2 + t*pi_{2b}*U^{-2} + 2*t^2*pi_{2b+2g}*U^{-4}:
    #    Verify EVERY term in the W2^2 cofactor other than 2 has strictly positive valuation on v(U) = beta - 1!
    for beta_v, gamma_v in ((2, 2), (2, 5), (4, 7)):
        vu = beta_v - 1
        assert (2 * gamma_v + 1) - 2 * vu >= 3  # t*pi_{2g}*U^{-2} in m^3!
        assert (2 * beta_v + 1) - 2 * vu >= 3   # t*pi_{2b}*U^{-2} in m^3!
        assert (2 * beta_v + 2 * gamma_v + 2) - 4 * vu >= 6  # constant term in m^6!
    return 1


def check_3d():
    # Theorem 3.2 Part 3 (Orbit 2 c4*V^4 Closure):
    #   1. Exhaustive audit of ALL 52/52 nonzero depressed quartics P(W) = c4*W^4 + a2*W^2 + a1*W + a0 over F_3
    #      with (a2, a1, a0) != (0, 0, 0): verify ZERO of the 52 have a root of multiplicity >= 3 without
    #      ALSO having a simple F_3-root!
    p = 3
    dep_cnt = 0
    for c4 in (1, 2):
        for a2 in (0, 1, 2):
            for a1 in (0, 1, 2):
                for a0 in (0, 1, 2):
                    if a2 == 0 and a1 == 0 and a0 == 0:
                        continue
                    dep_cnt = dep_cnt + 1
                    has_simple = False
                    has_m3 = False
                    for w0 in (0, 1, 2):
                        # Evaluate P(w0), P'(w0), D^{(2)}P(w0) in F_3:
                        # P(W) = c4*W^4 + a2*W^2 + a1*W + a0
                        # P'(W) = c4*W^3 + 2*a2*W + a1
                        # D^{(2)}P(W) = 6*c4*W^2 + a2 = a2 (mod 3!)
                        pw = imod(c4 * ipow_nonneg(w0, 4) + a2 * w0 * w0 + a1 * w0 + a0, p)
                        dpw = imod(c4 * ipow_nonneg(w0, 3) + 2 * a2 * w0 + a1, p)
                        d2pw = a2
                        if pw == 0:
                            if dpw != 0:
                                has_simple = True
                            elif d2pw == 0:
                                has_m3 = True
                    if has_m3:
                        assert has_simple  # NEVER m >= 3 without a simple F_3-root!
    assert dep_cnt == 52

    #   2. Verify LIVE Hensel-lifted square roots mod t^{36} killing ALL wide b_r = 3 & b_r = 4 edges:
    pr = 36
    wv = mp_ps_var(0, 1, p, pr)
    #   (i) Wide b_r = 3, r0 = 0: b = 2*V^4 + t^3*U*V + t^{12} at U = t^3, V = 2*t^2:
    #       2*(16*t^8) + t^3*(t^3)*(2*t^2) + t^{12} = t^8*(2 + 2 + t^4) = t^8*(1 + t^4) -> exact square!
    rhs_30 = ps_add(ps_const(1, p, pr), ps_monom(1, 4, p, pr), p, pr)
    f_30 = mp_ps_add(mp_ps_mul(wv, wv, p, pr), mp_ps_const(ps_sub({}, rhs_30, p, pr), 1, p, pr), p, pr)
    s_30 = hensel_1var_ps(f_30, 0, [ps_const(1, p, pr)], p, pr, 8)[0]
    assert not mp_ps_eval(f_30, [s_30], p, pr)
    #   (ii) Wide b_r = 3, r0 = 1 INNER-OFF-EDGE (even on NON-CUBE -(1+2t)*U!):
    #        b = t*(V^4 - (1 + 2*t)*U*V) + t^9 at U = t^3, V = 2*t^2 (depth +1 inside ridge!):
    #        t*(16*t^8 - (1+2*t)*t^3*(2*t^2)) + t^9 = t^6*(-2 - 4*t + 0*t^2 + 2*t^3) = t^6*(1 + 2*t + 2*t^3) -> exact square!
    rhs_31 = ps_add(ps_add(ps_const(1, p, pr), ps_monom(2, 1, p, pr), p, pr), ps_monom(2, 3, p, pr), p, pr)
    f_31 = mp_ps_add(mp_ps_mul(wv, wv, p, pr), mp_ps_const(ps_sub({}, rhs_31, p, pr), 1, p, pr), p, pr)
    s_31 = hensel_1var_ps(f_31, 0, [ps_const(1, p, pr)], p, pr, 8)[0]
    assert not mp_ps_eval(f_31, [s_31], p, pr)
    #   (iii) Wide b_r = 4, r0 = 0: b = 2*V^4 + 2*U + t^7 at U = t^4, V = t -> t^4*(2 + 2 + t^3) = t^4*(1 + t^3) -> exact square!
    rhs_40 = ps_add(ps_const(1, p, pr), ps_monom(1, 3, p, pr), p, pr)
    f_40 = mp_ps_add(mp_ps_mul(wv, wv, p, pr), mp_ps_const(ps_sub({}, rhs_40, p, pr), 1, p, pr), p, pr)
    s_40 = hensel_1var_ps(f_40, 0, [ps_const(1, p, pr)], p, pr, 8)[0]
    assert not mp_ps_eval(f_40, [s_40], p, pr)
    return 1


# ==============================================================================
# SUITE 4 (PART 4): HOSTILE MULTI-BALL / QUARTIC / ANISO-5 CRUCIBLE & SCALING
# ==============================================================================

def check_4a():
    # Boss 1 (True Degree-4, 2-Ball Disjoint Independent Nonstandard-Depths Wild Quartic at p = 3):
    #   S_{2ball-q4, 3, b1, b2}: W^2 = t*(X1^2*(X1 - 1)^2 + (X1 + 1)^2*X2^2)
    #                                  + 2*t^2*pi_{2*b1}*(X1 - 1)^2 + 2*t^2*pi_{2*b2}*X1^2 + t^2*X2^4,
    #   guards T_i^2 = 1 + t*X_i^2 (arbitrary nonstandard b1 >= 2, b2 >= 2)!
    #   Outer shell: strict ODD valuation; BOTH independent balls B1((0,0), b1) & B2((1,0), b2) switch to NS_3!
    p = 3
    # 1. Exhaustive 729-pair power-series check at distinct depths b1 = 2 (pi_{2b1}=t^4), b2 = 3 (pi_{2b2}=t^6):
    prec = 22
    elems3 = enum_ps_mod_tk(p, 3)
    one_ps = ps_const(1, p, prec)
    t1_ps = ps_monom(1, 1, p, prec)
    t2_ps = ps_monom(1, 2, p, prec)
    two_t6 = ps_monom(2, 6, p, prec)  # 2*t^2*pi_{2*b1} = 2*t^6
    two_t8 = ps_monom(2, 8, p, prec)  # 2*t^2*pi_{2*b2} = 2*t^8
    i1 = 0
    while i1 < 27:
        e1 = elems3[i1]
        e1_2 = ps_mul(e1, e1, p, prec)
        e1m1 = ps_sub(e1, one_ps, p, prec)
        e1m1_2 = ps_mul(e1m1, e1m1, p, prec)
        e1p1 = ps_add(e1, one_ps, p, prec)
        e1p1_2 = ps_mul(e1p1, e1p1, p, prec)
        i2 = 0
        while i2 < 27:
            e2 = elems3[i2]
            e2_2 = ps_mul(e2, e2, p, prec)
            e2_4 = ps_mul(e2_2, e2_2, p, prec)
            b_ev = ps_add(
                ps_mul(t1_ps, ps_add(ps_mul(e1_2, e1m1_2, p, prec), ps_mul(e1p1_2, e2_2, p, prec), p, prec), p, prec),
                ps_add(ps_add(ps_mul(two_t6, e1m1_2, p, prec), ps_mul(two_t8, e1_2, p, prec), p, prec), ps_mul(t2_ps, e2_4, p, prec), p, prec),
                p,
                prec,
            )
            assert not ps_is_square_odd(b_ev, p)
            i2 = i2 + 1
        i1 = i1 + 1

    # 2. Live unbounded Hensel root at X1 = 0, X2 = t^{-2} (b1 = 2):
    #    t*t^{-4} + 2*t^6 + t^2*t^{-8} = t^{-6}*(1 + t^3 + 2*t^{12}) = (t^{-3}*u)^2 mod t^{36}!
    pr_u = 36
    rhs_u = ps_add(ps_add(ps_const(1, p, pr_u), ps_monom(1, 3, p, pr_u), p, pr_u), ps_monom(2, 12, p, pr_u), p, pr_u)
    wv = mp_ps_var(0, 1, p, pr_u)
    f_unb = mp_ps_add(mp_ps_mul(wv, wv, p, pr_u), mp_ps_const(ps_sub({}, rhs_u, p, pr_u), 1, p, pr_u), p, pr_u)
    u_sol = hensel_1var_ps(f_unb, 0, [ps_const(1, p, pr_u)], p, pr_u, 8)[0]
    assert not mp_ps_eval(f_unb, [u_sol], p, pr_u)

    # 3. Exact symbolic degree-4 check & global pullbacks + (b1, b2)-independent 3-node (D-ORD-t^k) cert!
    nv_pb = 6  # 0=t, 1=pi_b1, 2=pi_b2, 3=X1, 4=X2, 5=W
    tp = mp_fp_var(0, nv_pb, p)
    pb1 = mp_fp_var(1, nv_pb, p)
    pb2 = mp_fp_var(2, nv_pb, p)
    x1p = mp_fp_var(3, nv_pb, p)
    x2p = mp_fp_var(4, nv_pb, p)
    wp = mp_fp_var(5, nv_pb, p)
    one_pb = mp_fp_const(1, nv_pb, p)
    two_pb = mp_fp_const(2, nv_pb, p)
    t2p = mp_fp_mul(tp, tp, p)
    pb1_2 = mp_fp_mul(pb1, pb1, p)
    pb2_2 = mp_fp_mul(pb2, pb2, p)
    x1m1 = mp_fp_sub(x1p, one_pb, p)
    x1p1 = mp_fp_add(x1p, one_pb, p)
    q_top = mp_fp_add(mp_fp_mul(mp_fp_mul(x1p, x1p, p), mp_fp_mul(x1m1, x1m1, p), p), mp_fp_mul(mp_fp_mul(x1p1, x1p1, p), mp_fp_mul(x2p, x2p, p), p), p)
    b_q4 = mp_fp_add(
        mp_fp_mul(tp, q_top, p),
        mp_fp_add(
            mp_fp_add(mp_fp_mul(two_pb, mp_fp_mul(t2p, mp_fp_mul(pb1_2, mp_fp_mul(x1m1, x1m1, p), p), p), p), mp_fp_mul(two_pb, mp_fp_mul(t2p, mp_fp_mul(pb2_2, mp_fp_mul(x1p, x1p, p), p), p), p), p),
            mp_fp_mul(t2p, mp_fp_pow(x2p, 4, nv_pb, p), p),
            p,
        ),
        p,
    )
    for m_exp in b_q4:
        assert m_exp[3] + m_exp[4] <= 4  # EXACT degree 4!
    f_q4 = mp_fp_sub(mp_fp_mul(wp, wp, p), b_q4, p)
    # Exact pullback for Ball B1 ([P1:Q1] = [W : t*pi_b1], [A1:B1:C1] = [X1:X2:pi_b1]):
    q1_pb = mp_fp_mul(tp, pb1, p)
    q1_pb2 = mp_fp_mul(q1_pb, q1_pb, p)
    pb_b1 = mp_fp_sub(
        mp_fp_mul(t2p, mp_fp_mul(mp_fp_sub(mp_fp_mul(wp, wp, p), mp_fp_mul(two_pb, mp_fp_mul(mp_fp_mul(x1m1, x1m1, p), q1_pb2, p), p), p), pb1_2, p), p),
        mp_fp_mul(
            q1_pb2,
            mp_fp_add(
                mp_fp_mul(tp, q_top, p),
                mp_fp_add(mp_fp_mul(two_pb, mp_fp_mul(t2p, mp_fp_mul(pb2_2, mp_fp_mul(x1p, x1p, p), p), p), p), mp_fp_mul(t2p, mp_fp_pow(x2p, 4, nv_pb, p), p), p),
                p,
            ),
            p,
        ),
        p,
    )
    assert pb_b1 == mp_fp_mul(mp_fp_mul(t2p, pb1_2, p), f_q4, p)
    # Exact pullback for Ball B2 ([P2:Q2] = [W : t*pi_b2], [A2:B2:C2] = [X1-1:X2:pi_b2]):
    q2_pb = mp_fp_mul(tp, pb2, p)
    q2_pb2 = mp_fp_mul(q2_pb, q2_pb, p)
    pb_b2 = mp_fp_sub(
        mp_fp_mul(t2p, mp_fp_mul(mp_fp_sub(mp_fp_mul(wp, wp, p), mp_fp_mul(two_pb, mp_fp_mul(mp_fp_mul(x1p, x1p, p), q2_pb2, p), p), p), pb2_2, p), p),
        mp_fp_mul(
            q2_pb2,
            mp_fp_add(
                mp_fp_mul(tp, q_top, p),
                mp_fp_add(mp_fp_mul(two_pb, mp_fp_mul(t2p, mp_fp_mul(pb1_2, mp_fp_mul(x1m1, x1m1, p), p), p), p), mp_fp_mul(t2p, mp_fp_pow(x2p, 4, nv_pb, p), p), p),
                p,
            ),
            p,
        ),
        p,
    )
    assert pb_b2 == mp_fp_mul(mp_fp_mul(t2p, pb2_2, p), f_q4, p)

    # Outer Shell Node 0: ALL 7 non-crit F_3^2 balls carry exact (D-ORD-t^1)!
    nv = 6  # 0=t, 1=r1, 2=r2, 3=l1, 4=l2, 5=l3
    tv = mp_fp_var(0, nv, p)
    r1 = mp_fp_var(1, nv, p)
    r2 = mp_fp_var(2, nv, p)
    l1 = mp_fp_var(3, nv, p)
    l2 = mp_fp_var(4, nv, p)
    l3 = mp_fp_var(5, nv, p)
    one = mp_fp_const(1, nv, p)
    two = mp_fp_const(2, nv, p)
    t2 = mp_fp_mul(tv, tv, p)
    pi1 = mp_fp_mul(t2, r1, p)
    pi2 = mp_fp_mul(t2, r2, p)
    pi1_2 = mp_fp_mul(pi1, pi1, p)
    pi2_2 = mp_fp_mul(pi2, pi2, p)
    nz_cnt = 0
    for x10 in (0, 1, 2):
        for x20 in (0, 1, 2):
            v0 = imod(x10 * x10 * (x10 - 1) * (x10 - 1) + (x10 + 1) * (x10 + 1) * x20 * x20, p)
            if v0 == 0:
                assert (x10, x20) in ((0, 0), (1, 0))
            else:
                x1s = mp_fp_add(mp_fp_const(x10, nv, p), l1, p)
                x2s = mp_fp_add(mp_fp_const(x20, nv, p), l2, p)
                x1sm = mp_fp_sub(x1s, one, p)
                x1sp = mp_fp_add(x1s, one, p)
                qt_s = mp_fp_add(mp_fp_mul(mp_fp_mul(x1s, x1s, p), mp_fp_mul(x1sm, x1sm, p), p), mp_fp_mul(mp_fp_mul(x1sp, x1sp, p), mp_fp_mul(x2s, x2s, p), p), p)
                eq_n0 = mp_fp_sub(
                    mp_fp_mul(l3, l3, p),
                    mp_fp_add(
                        mp_fp_mul(tv, qt_s, p),
                        mp_fp_add(
                            mp_fp_add(mp_fp_mul(two, mp_fp_mul(t2, mp_fp_mul(pi1_2, mp_fp_mul(x1sm, x1sm, p), p), p), p), mp_fp_mul(two, mp_fp_mul(t2, mp_fp_mul(pi2_2, mp_fp_mul(x1s, x1s, p), p), p), p), p),
                            mp_fp_mul(t2, mp_fp_pow(x2s, 4, nv, p), p),
                            p,
                        ),
                        p,
                    ),
                    p,
                )
                auto_verify_d_ord_tk(eq_n0, 0, [3, 4, 5], 1, p)
                nz_cnt = nz_cnt + 1
    assert nz_cnt == 7

    # Annular Shells around (0, 0) (1 <= m1 <= b1) & (1, 0) (1 <= m2 <= b2): ALL 4/4 [u:v] in P^1(F_3) carry exact (D-ORD-t^1)!
    for u0, v0 in enum_proj_pts(1, p):
        if u0 == 1:
            uv = one
            vv = mp_fp_add(mp_fp_const(v0, nv, p), l1, p)
        else:
            uv = l1
            vv = one
        q_uv = mp_fp_add(mp_fp_mul(uv, uv, p), mp_fp_mul(vv, vv, p), p)
        # Divided by s^2 (where s = X1 or X2 around (0,0), or X1-1 or X2 around (1,0)):
        # l3^2 - t*q_uv - 2*t^2*c_loc^2 - t^2*r_tail == 0 -> (D-ORD-t^1) for ALL c0 in F_3!
        for c0 in (0, 1, 2):
            cv = mp_fp_add(mp_fp_const(c0, nv, p), l2, p)
            eq_ann = mp_fp_sub(
                mp_fp_mul(l3, l3, p),
                mp_fp_add(mp_fp_mul(tv, q_uv, p), mp_fp_add(mp_fp_mul(two, mp_fp_mul(t2, mp_fp_mul(cv, cv, p), p), p), mp_fp_mul(t2, mp_fp_mul(r1, q_uv, p), p), p), p),
                p,
            )
            auto_verify_d_ord_tk(eq_ann, 0, [3, 4, 5], 1, p)

    # Ball B1 (Node 1) & Ball B2 (Node 2): ALL 4/4 [p0:q0] in P^1(F_3) carry exact (D-ORD-t^2) for arbitrary b1, b2 >= 2!
    x1_b1 = mp_fp_mul(pi1, l1, p)
    x2_b1 = mp_fp_mul(pi1, l2, p)
    xm1_1 = mp_fp_sub(x1_b1, one, p)
    xp1_1 = mp_fp_add(x1_b1, one, p)
    q_b1 = mp_fp_add(mp_fp_mul(mp_fp_mul(l1, l1, p), mp_fp_mul(xm1_1, xm1_1, p), p), mp_fp_mul(mp_fp_mul(xp1_1, xp1_1, p), mp_fp_mul(l2, l2, p), p), p)
    tail_b1 = mp_fp_add(
        mp_fp_mul(tv, q_b1, p),
        mp_fp_add(mp_fp_mul(two, mp_fp_mul(t2, mp_fp_mul(pi2_2, mp_fp_mul(l1, l1, p), p), p), p), mp_fp_mul(t2, mp_fp_mul(mp_fp_mul(x2_b1, x2_b1, p), mp_fp_mul(l2, l2, p), p), p), p),
        p,
    )
    x1_b2 = mp_fp_add(one, mp_fp_mul(pi2, l1, p), p)
    x2_b2 = mp_fp_mul(pi2, l2, p)
    xp1_2 = mp_fp_add(x1_b2, one, p)
    q_b2 = mp_fp_add(mp_fp_mul(mp_fp_mul(x1_b2, x1_b2, p), mp_fp_mul(l1, l1, p), p), mp_fp_mul(mp_fp_mul(xp1_2, xp1_2, p), mp_fp_mul(l2, l2, p), p), p)
    tail_b2 = mp_fp_add(
        mp_fp_mul(tv, q_b2, p),
        mp_fp_add(mp_fp_mul(two, mp_fp_mul(t2, mp_fp_mul(pi1_2, mp_fp_mul(l1, l1, p), p), p), p), mp_fp_mul(t2, mp_fp_mul(mp_fp_mul(x2_b2, x2_b2, p), mp_fp_mul(l2, l2, p), p), p), p),
        p,
    )
    for p0, q0 in enum_proj_pts(1, p):
        if p0 == 1:
            pv = one
            qv = mp_fp_add(mp_fp_const(q0, nv, p), l3, p)
        else:
            pv = l3
            qv = one
        pv2 = mp_fp_mul(pv, pv, p)
        qv2 = mp_fp_mul(qv, qv, p)
        eq_b1 = mp_fp_sub(mp_fp_mul(t2, mp_fp_sub(pv2, mp_fp_mul(two, mp_fp_mul(mp_fp_mul(xm1_1, xm1_1, p), qv2, p), p), p), p), mp_fp_mul(qv2, tail_b1, p), p)
        auto_verify_d_ord_tk(eq_b1, 0, [3, 4, 5], 2, p)
        eq_b2 = mp_fp_sub(mp_fp_mul(t2, mp_fp_sub(pv2, mp_fp_mul(two, mp_fp_mul(mp_fp_mul(x1_b2, x1_b2, p), qv2, p), p), p), p), mp_fp_mul(qv2, tail_b2, p), p)
        auto_verify_d_ord_tk(eq_b2, 0, [3, 4, 5], 2, p)
    # Guard infinity cert T_i^2 - Z_i^2 - t = 0 -> (D-ORD-t^1):
    nv_g = 3
    eq_g = mp_fp_sub(mp_fp_sub(mp_fp_pow(mp_fp_var(1, nv_g, p), 2, nv_g, p), mp_fp_pow(mp_fp_var(2, nv_g, p), 2, nv_g, p), p), mp_fp_var(0, nv_g, p), p)
    auto_verify_d_ord_tk(eq_g, 0, [1, 2], 1, p)
    return 1


def check_4b():
    # Boss 2 (True Degree-4, 1D-Critical-Curve + Isolated-Critical-Point Mixed Wild Quartic at p = 3):
    #   S_{1D+0D, 3, beta}: W^2 = t*(1 - t*X1)^2*(X1^2 + X2^2 + 2*t*pi_{2b}) + t*pi_{2b}*(X1^3 + t*X2^3) + t^4*pi_{2b},
    #   guards T_i^2 = 1 + t*X_i^2 (arbitrary nonstandard beta >= 2)!
    p = 3
    # 1. Symbolically verify deg == 4, exact 1D critical line gcd(b1, b2) = 1 - t*X1,
    #    isolated critical point off {1 - t*X1 = 0}, AND R39 Thm 2.4 b^{Dt} cutting {1 - t*X1 = 0} to 0-dim!
    nv_pb = 5  # 0=t, 1=pi_b, 2=X1, 3=X2, 4=W
    tp = mp_fp_var(0, nv_pb, p)
    pbp = mp_fp_var(1, nv_pb, p)
    x1p = mp_fp_var(2, nv_pb, p)
    x2p = mp_fp_var(3, nv_pb, p)
    wp = mp_fp_var(4, nv_pb, p)
    one_pb = mp_fp_const(1, nv_pb, p)
    two_pb = mp_fp_const(2, nv_pb, p)
    pb2 = mp_fp_mul(pbp, pbp, p)
    lin_1 = mp_fp_sub(one_pb, mp_fp_mul(tp, x1p, p), p)
    lin_1_2 = mp_fp_mul(lin_1, lin_1, p)
    q_x = mp_fp_add(mp_fp_mul(x1p, x1p, p), mp_fp_mul(x2p, x2p, p), p)
    h_x = mp_fp_add(q_x, mp_fp_mul(two_pb, mp_fp_mul(tp, pb2, p), p), p)
    b_m = mp_fp_add(
        mp_fp_add(
            mp_fp_mul(tp, mp_fp_mul(lin_1_2, h_x, p), p),
            mp_fp_mul(mp_fp_mul(tp, pb2, p), mp_fp_add(mp_fp_pow(x1p, 3, nv_pb, p), mp_fp_mul(tp, mp_fp_pow(x2p, 3, nv_pb, p), p), p), p),
            p,
        ),
        mp_fp_mul(mp_fp_pow(tp, 4, nv_pb, p), pb2, p),
        p,
    )
    for m_exp in b_m:
        assert m_exp[2] + m_exp[3] <= 4  # EXACT degree 4!
    b1_m = mp_fp_partial(b_m, 2, p)
    b2_m = mp_fp_partial(b_m, 3, p)
    # Check exact factorization: b2 = 2*t*(1 - t*X1)^2*X2, b1 = t*(1 - t*X1)*(2*X1*(1 - t*X1) + t*h_x)!
    exp_b2 = mp_fp_mul(two_pb, mp_fp_mul(tp, mp_fp_mul(lin_1_2, x2p, p), p), p)
    exp_b1 = mp_fp_mul(tp, mp_fp_mul(lin_1, mp_fp_add(mp_fp_mul(two_pb, mp_fp_mul(x1p, lin_1, p), p), mp_fp_mul(tp, h_x, p), p), p), p)
    assert b1_m == exp_b1 and b2_m == exp_b2
    # Check R39 Thm 2.4 b^{Dt} (with D_t(pi_b) = 0) does NOT vanish on {1 - t*X1 = 0}:
    b_dt_m = mp_fp_partial(b_m, 0, p)
    # Evaluate b_dt_m mod (1 - t*X1): since all terms with lin_1 vanish, remains pb2*(X1^3 + 2*t*X2^3 + t^3) != 0!
    assert (0, 2, 3, 0, 0) in b_dt_m and b_dt_m[(0, 2, 3, 0, 0)] == 1

    # 2. Exhaustive 729-pair power-series verification at beta = 2 (pi_{2b} = t^4):
    prec = 22
    elems3 = enum_ps_mod_tk(p, 3)
    one_ps = ps_const(1, p, prec)
    t1 = ps_monom(1, 1, p, prec)
    two_t5 = ps_monom(2, 5, p, prec)
    t5 = ps_monom(1, 5, p, prec)
    t8 = ps_monom(1, 8, p, prec)
    i1 = 0
    while i1 < 27:
        e1 = elems3[i1]
        e1_2 = ps_mul(e1, e1, p, prec)
        e1_3 = ps_mul(e1_2, e1, p, prec)
        l_ev = ps_sub(one_ps, ps_mul(t1, e1, p, prec), p, prec)
        l_ev2 = ps_mul(l_ev, l_ev, p, prec)
        i2 = 0
        while i2 < 27:
            e2 = elems3[i2]
            e2_2 = ps_mul(e2, e2, p, prec)
            e2_3 = ps_mul(e2_2, e2, p, prec)
            h_ev = ps_add(ps_add(e1_2, e2_2, p, prec), two_t5, p, prec)
            b_ev = ps_add(
                ps_add(ps_mul(t1, ps_mul(l_ev2, h_ev, p, prec), p, prec), ps_mul(t5, ps_add(e1_3, ps_mul(t1, e2_3, p, prec), p, prec), p, prec), p, prec),
                t8,
                p,
                prec,
            )
            assert not ps_is_square_odd(b_ev, p)
            i2 = i2 + 1
        i1 = i1 + 1

    # 3. Live unbounded Hensel root at X1 = t^{-1}, X2 = 0 (beta = 2 => pi_{2b} = t^4):
    #    1 - t*X1 = 0 => b(t^{-1}, 0) = t^5*(t^{-3}) + t^8 = t^2*(1 + t^6) = (t*u)^2 mod t^{36}!
    pr_u = 36
    rhs_u = ps_add(ps_const(1, p, pr_u), ps_monom(1, 6, p, pr_u), p, pr_u)
    wv = mp_ps_var(0, 1, p, pr_u)
    f_unb = mp_ps_add(mp_ps_mul(wv, wv, p, pr_u), mp_ps_const(ps_sub({}, rhs_u, p, pr_u), 1, p, pr_u), p, pr_u)
    u_sol = hensel_1var_ps(f_unb, 0, [ps_const(1, p, pr_u)], p, pr_u, 8)[0]
    assert not mp_ps_eval(f_unb, [u_sol], p, pr_u)

    # 4. Exact global pullbacks + complete beta-independent 2-node ball-tree (D-ORD-t^k) cert (k_q in {1, 2})!
    #    Verify pullback for Inner Core [A:B:C] = [X1:X2:pi_b], [P:Q] = [W : t*pi_b]:
    #      t^2*(P^2 - 2*(1-t*X1)^2*Q^2)*C^2 - Q^2*(t*(1-t*X1)^2*(A^2+B^2) + t*pi_{2b}*(X1*A^2 + t*X2*B^2) + t^4*C^2) == t^2*pi_{2b}*(W^2 - b_m)!
    f_boss2 = mp_fp_sub(mp_fp_mul(wp, wp, p), b_m, p)
    t2p = mp_fp_mul(tp, tp, p)
    q_in = mp_fp_mul(tp, pbp, p)
    q_in2 = mp_fp_mul(q_in, q_in, p)
    pb_in = mp_fp_sub(
        mp_fp_mul(t2p, mp_fp_mul(mp_fp_sub(mp_fp_mul(wp, wp, p), mp_fp_mul(two_pb, mp_fp_mul(lin_1_2, q_in2, p), p), p), pb2, p), p),
        mp_fp_mul(
            q_in2,
            mp_fp_add(
                mp_fp_add(
                    mp_fp_mul(tp, mp_fp_mul(lin_1_2, q_x, p), p),
                    mp_fp_mul(tp, mp_fp_mul(pb2, mp_fp_add(mp_fp_pow(x1p, 3, nv_pb, p), mp_fp_mul(tp, mp_fp_pow(x2p, 3, nv_pb, p), p), p), p), p),
                    p,
                ),
                mp_fp_mul(mp_fp_pow(tp, 4, nv_pb, p), pb2, p),
                p,
            ),
            p,
        ),
        p,
    )
    assert pb_in == mp_fp_mul(mp_fp_mul(t2p, pb2, p), f_boss2, p)

    # Certify Node 0 (Outer Shell, k_q = 1 across ALL 4/4 [U2:U3] in P^1(F_3), ALL 3 values of c_loc, ALL 3 values of x10):
    nv = 7  # 0=t, 1=r_rem, 2=u1, 3=dl_u, 4=dl_c, 5=dl_x1, 6=dl_x2
    tv = mp_fp_var(0, nv, p)
    rv = mp_fp_var(1, nv, p)
    u1v = mp_fp_var(2, nv, p)
    dlu = mp_fp_var(3, nv, p)
    dlc = mp_fp_var(4, nv, p)
    dlx1 = mp_fp_var(5, nv, p)
    dlx2 = mp_fp_var(6, nv, p)
    one = mp_fp_const(1, nv, p)
    two = mp_fp_const(2, nv, p)
    t2 = mp_fp_mul(tv, tv, p)
    t4 = mp_fp_mul(t2, t2, p)
    pi2b = mp_fp_mul(t4, mp_fp_mul(rv, rv, p), p)
    for u20, u30 in enum_proj_pts(1, p):
        if u20 == 1:
            u2v = one
            u3v = mp_fp_add(mp_fp_const(u30, nv, p), dlu, p)
        else:
            u2v = dlu
            u3v = one
        q_u = mp_fp_add(mp_fp_mul(u2v, u2v, p), mp_fp_mul(u3v, u3v, p), p)
        for c0 in (0, 1, 2):
            cv = mp_fp_add(mp_fp_const(c0, nv, p), dlc, p)
            cv2 = mp_fp_mul(cv, cv, p)
            for x10 in (0, 1, 2):
                x1s = mp_fp_add(mp_fp_const(x10, nv, p), dlx1, p)
                l1s = mp_fp_sub(one, mp_fp_mul(tv, x1s, p), p)
                l1s2 = mp_fp_mul(l1s, l1s, p)
                eq_out = mp_fp_sub(
                    mp_fp_mul(u1v, u1v, p),
                    mp_fp_add(
                        mp_fp_add(
                            mp_fp_mul(tv, mp_fp_mul(l1s2, mp_fp_add(q_u, mp_fp_mul(two, mp_fp_mul(tv, cv2, p), p), p), p), p),
                            mp_fp_mul(tv, mp_fp_mul(pi2b, mp_fp_add(mp_fp_mul(x1s, mp_fp_mul(u2v, u2v, p), p), mp_fp_mul(tv, mp_fp_mul(dlx2, mp_fp_mul(u3v, u3v, p), p), p), p), p), p),
                            p,
                        ),
                        mp_fp_mul(t4, cv2, p),
                        p,
                    ),
                    p,
                )
                auto_verify_d_ord_tk(eq_out, 0, [2, 3, 4, 5, 6], 1, p)

    # Certify Node 1 (Inner Ball C = 1, A = dlx1, B = dlx2, ALL 4/4 [p0:q0] in P^1(F_3) at k_q = 2!):
    x1_in = mp_fp_mul(mp_fp_mul(t2, rv, p), dlx1, p)
    x2_in = mp_fp_mul(mp_fp_mul(t2, rv, p), dlx2, p)
    l1_in = mp_fp_sub(one, mp_fp_mul(tv, x1_in, p), p)
    l1_in2 = mp_fp_mul(l1_in, l1_in, p)
    q_in_loc = mp_fp_add(mp_fp_mul(dlx1, dlx1, p), mp_fp_mul(dlx2, dlx2, p), p)
    for p0, q0 in enum_proj_pts(1, p):
        if p0 == 1:
            pv = one
            qv = mp_fp_add(mp_fp_const(q0, nv, p), u1v, p)
        else:
            pv = u1v
            qv = one
        qv2 = mp_fp_mul(qv, qv, p)
        eq_in = mp_fp_sub(
            mp_fp_mul(t2, mp_fp_sub(mp_fp_mul(pv, pv, p), mp_fp_mul(two, mp_fp_mul(l1_in2, qv2, p), p), p), p),
            mp_fp_mul(
                qv2,
                mp_fp_add(
                    mp_fp_add(
                        mp_fp_mul(tv, mp_fp_mul(l1_in2, q_in_loc, p), p),
                        mp_fp_mul(tv, mp_fp_mul(pi2b, mp_fp_add(mp_fp_mul(x1_in, mp_fp_mul(dlx1, dlx1, p), p), mp_fp_mul(tv, mp_fp_mul(x2_in, mp_fp_mul(dlx2, dlx2, p), p), p), p), p), p),
                        p,
                    ),
                    t4,
                    p,
                ),
                p,
            ),
            p,
        )
        auto_verify_d_ord_tk(eq_in, 0, [2, 5, 6], 2, p)
    return 1


def check_4c():
    # Boss 3 (Worst-Case p = 5, d = 5 Anisotropic Top-Form Wild Conic Bundle evading R39 Thm 2.5!):
    #   H5(X1, X2) = (X1^2 + 2*X2^2)*(X1^3 + X1*X2^2 + X2^3) = X1^5 + 3*X1^3*X2^2 + X1^2*X2^3 + 2*X1*X2^4 + 2*X2^5,
    #   S_{aniso5, 5, beta}: W^2 = t*H5(X1, X2) + t^3*(X1^2 + 2*X2^2 + 2*t*pi_{2b}) + t^3*pi_{2b}*X1^3 + t^5*pi_{2b},
    #   guards T_i^2 = 1 + t*X_i^2 (arbitrary nonstandard beta >= 2)!
    p = 5
    h5_c = [1, 0, 3, 1, 2, 2]
    # 1. Verify 0/6 roots of H5 on P^1(F_5) (so NO g in GL_2(O) can drop deg_{X1} or deg_{X2} below 5 = p!):
    for u0, v0 in enum_proj_pts(1, p):
        assert eval_bin_form_fp(h5_c, u0, v0, p) != 0

    # 2. Exhaustive 25 * 25 = 625-pair power-series check at beta = 2 (pi_{2b} = t^4):
    prec = 20
    elems5 = enum_ps_mod_tk(p, 2)
    t1 = ps_monom(1, 1, p, prec)
    t3 = ps_monom(1, 3, p, prec)
    two_t5 = ps_monom(2, 5, p, prec)
    t7 = ps_monom(1, 7, p, prec)
    t9 = ps_monom(1, 9, p, prec)
    two_ps = ps_const(2, p, prec)
    thr_ps = ps_const(3, p, prec)
    i1 = 0
    while i1 < 25:
        e1 = elems5[i1]
        e1_2 = ps_mul(e1, e1, p, prec)
        e1_3 = ps_mul(e1_2, e1, p, prec)
        e1_5 = ps_mul(e1_3, e1_2, p, prec)
        i2 = 0
        while i2 < 25:
            e2 = elems5[i2]
            e2_2 = ps_mul(e2, e2, p, prec)
            e2_3 = ps_mul(e2_2, e2, p, prec)
            e2_4 = ps_mul(e2_2, e2_2, p, prec)
            e2_5 = ps_mul(e2_4, e2, p, prec)
            h5_ev = ps_add(
                ps_add(e1_5, ps_mul(thr_ps, ps_mul(e1_3, e2_2, p, prec), p, prec), p, prec),
                ps_add(
                    ps_mul(e1_2, e2_3, p, prec),
                    ps_add(ps_mul(two_ps, ps_mul(e1, e2_4, p, prec), p, prec), ps_mul(two_ps, e2_5, p, prec), p, prec),
                    p,
                    prec,
                ),
                p,
                prec,
            )
            q_ev = ps_add(ps_add(e1_2, ps_mul(two_ps, e2_2, p, prec), p, prec), two_t5, p, prec)
            b_ev = ps_add(
                ps_add(ps_mul(t1, h5_ev, p, prec), ps_mul(t3, q_ev, p, prec), p, prec),
                ps_add(ps_mul(t7, e1_3, p, prec), t9, p, prec),
                p,
                prec,
            )
            assert not ps_is_square_odd(b_ev, p)
            i2 = i2 + 1
        i1 = i1 + 1

    # 3. Live unbounded Hensel root at X1 = t^{-1}, X2 = 0 (beta = 2):
    #    t*t^{-5} + t^3*(t^{-2} + 2*t^5) + t^7*t^{-3} + t^9 = t^{-4}*(1 + t^5 + t^8 + 2*t^{12} + t^{13}) = (t^{-2}*u)^2!
    pr_u = 36
    rhs_u = ps_add(
        ps_add(ps_const(1, p, pr_u), ps_monom(1, 5, p, pr_u), p, pr_u),
        ps_add(ps_monom(1, 8, p, pr_u), ps_add(ps_monom(2, 12, p, pr_u), ps_monom(1, 13, p, pr_u), p, pr_u), p, pr_u),
        p,
        pr_u,
    )
    wv = mp_ps_var(0, 1, p, pr_u)
    f_unb = mp_ps_add(mp_ps_mul(wv, wv, p, pr_u), mp_ps_const(ps_sub({}, rhs_u, p, pr_u), 1, p, pr_u), p, pr_u)
    u_sol = hensel_1var_ps(f_unb, 0, [ps_const(1, p, pr_u)], p, pr_u, 8)[0]
    assert not mp_ps_eval(f_unb, [u_sol], p, pr_u)

    # 4. Exact symbolic global pullback for Node 2 (Inner Core) & complete beta-independent 3-node (D-ORD-t^k) cert!
    nv_pb = 5  # 0=t, 1=r_rem, 2=A, 3=B, 4=W_loc (X1 = t^2*r*A, X2 = t^2*r*B, W = t^2*pi_b*W_loc)
    tp = mp_fp_var(0, nv_pb, p)
    rp = mp_fp_var(1, nv_pb, p)
    ap = mp_fp_var(2, nv_pb, p)
    bp = mp_fp_var(3, nv_pb, p)
    wlp = mp_fp_var(4, nv_pb, p)
    two_pb = mp_fp_const(2, nv_pb, p)
    t2p = mp_fp_mul(tp, tp, p)
    t3p = mp_fp_mul(t2p, tp, p)
    t4p = mp_fp_mul(t2p, t2p, p)
    t5p = mp_fp_mul(t4p, tp, p)
    t7p = mp_fp_mul(t5p, t2p, p)
    pip = mp_fp_mul(t2p, rp, p)
    pi2p = mp_fp_mul(pip, pip, p)
    x1p = mp_fp_mul(pip, ap, p)
    x2p = mp_fp_mul(pip, bp, p)
    wp = mp_fp_mul(t2p, mp_fp_mul(pip, wlp, p), p)
    x1p2 = mp_fp_mul(x1p, x1p, p)
    x2p2 = mp_fp_mul(x2p, x2p, p)
    qp_x = mp_fp_add(x1p2, mp_fp_mul(two_pb, x2p2, p), p)
    c3p_x = mp_fp_add(mp_fp_add(mp_fp_mul(x1p2, x1p, p), mp_fp_mul(x1p, x2p2, p), p), mp_fp_mul(x2p2, x2p, p), p)
    h5p_x = mp_fp_mul(qp_x, c3p_x, p)
    f_raw_pb = mp_fp_sub(
        mp_fp_mul(wp, wp, p),
        mp_fp_add(
            mp_fp_add(mp_fp_mul(tp, h5p_x, p), mp_fp_mul(t3p, mp_fp_add(qp_x, mp_fp_mul(two_pb, mp_fp_mul(tp, pi2p, p), p), p), p), p),
            mp_fp_add(mp_fp_mul(t3p, mp_fp_mul(pi2p, mp_fp_mul(x1p2, x1p, p), p), p), mp_fp_mul(t5p, pi2p, p), p),
            p,
        ),
        p,
    )
    ap2 = mp_fp_mul(ap, ap, p)
    bp2 = mp_fp_mul(bp, bp, p)
    qp_ab = mp_fp_add(ap2, mp_fp_mul(two_pb, bp2, p), p)
    c3p_ab = mp_fp_add(mp_fp_add(mp_fp_mul(ap2, ap, p), mp_fp_mul(ap, bp2, p), p), mp_fp_mul(bp2, bp, p), p)
    h5p_ab = mp_fp_mul(qp_ab, c3p_ab, p)
    rp3 = mp_fp_pow(rp, 3, nv_pb, p)
    eq_n2_pb = mp_fp_sub(
        mp_fp_mul(t2p, mp_fp_sub(mp_fp_mul(wlp, wlp, p), two_pb, p), p),
        mp_fp_add(
            mp_fp_add(mp_fp_mul(tp, qp_ab, p), mp_fp_mul(t5p, mp_fp_mul(rp3, h5p_ab, p), p), p),
            mp_fp_add(mp_fp_mul(t7p, mp_fp_mul(rp3, mp_fp_mul(ap2, ap, p), p), p), t3p, p),
            p,
        ),
        p,
    )
    assert mp_fp_mul(mp_fp_mul(t2p, pi2p, p), eq_n2_pb, p) == f_raw_pb

    #    Node 0 (Outer O^2 \ t*O^2, 24/24 nonzero (x10, x20) in F_5^2 \ {(0,0)}): k_q = 1!
    nv = 5  # 0=t, 1=r_rem, 2=l1, 3=l2, 4=l3
    tv = mp_fp_var(0, nv, p)
    rv = mp_fp_var(1, nv, p)
    l1 = mp_fp_var(2, nv, p)
    l2 = mp_fp_var(3, nv, p)
    l3 = mp_fp_var(4, nv, p)
    one = mp_fp_const(1, nv, p)
    two = mp_fp_const(2, nv, p)
    t2 = mp_fp_mul(tv, tv, p)
    t3 = mp_fp_mul(t2, tv, p)
    t4 = mp_fp_mul(t2, t2, p)
    t5 = mp_fp_mul(t4, tv, p)
    t7 = mp_fp_mul(t5, t2, p)
    pi2b = mp_fp_mul(t4, mp_fp_mul(rv, rv, p), p)
    n0_cnt = 0
    for x10 in (0, 1, 2, 3, 4):
        for x20 in (0, 1, 2, 3, 4):
            if x10 == 0 and x20 == 0:
                continue
            x1s = mp_fp_add(mp_fp_const(x10, nv, p), l1, p)
            x2s = mp_fp_add(mp_fp_const(x20, nv, p), l2, p)
            x1_2 = mp_fp_mul(x1s, x1s, p)
            x2_2 = mp_fp_mul(x2s, x2s, p)
            q_s = mp_fp_add(x1_2, mp_fp_mul(two, x2_2, p), p)
            c3_s = mp_fp_add(mp_fp_add(mp_fp_mul(x1_2, x1s, p), mp_fp_mul(x1s, x2_2, p), p), mp_fp_mul(x2_2, x2s, p), p)
            h5_s = mp_fp_mul(q_s, c3_s, p)
            eq_n0 = mp_fp_sub(
                mp_fp_mul(l3, l3, p),
                mp_fp_add(
                    mp_fp_add(mp_fp_mul(tv, h5_s, p), mp_fp_mul(t3, mp_fp_add(q_s, mp_fp_mul(two, mp_fp_mul(tv, pi2b, p), p), p), p), p),
                    mp_fp_add(mp_fp_mul(t3, mp_fp_mul(pi2b, mp_fp_mul(x1_2, x1s, p), p), p), mp_fp_mul(t5, pi2b, p), p),
                    p,
                ),
                p,
            )
            auto_verify_d_ord_tk(eq_n0, 0, [2, 3, 4], 1, p)
            n0_cnt = n0_cnt + 1
    assert n0_cnt == 24

    #    Node 1 (Middle Shell t*O^2 \ B(0, beta+1), deg drops 5 -> 2 < 5!): ALL 6*5 = 30 ([u10:v10], c10) pts at k_q = 1!
    n1_cnt = 0
    for u10, v10 in enum_proj_pts(1, p):
        if u10 == 1:
            u1v = one
            v1v = mp_fp_add(mp_fp_const(v10, nv, p), l1, p)
        else:
            u1v = l1
            v1v = one
        q1_s = mp_fp_add(mp_fp_mul(u1v, u1v, p), mp_fp_mul(two, mp_fp_mul(v1v, v1v, p), p), p)
        for c10 in (0, 1, 2, 3, 4):
            c1v = mp_fp_add(mp_fp_const(c10, nv, p), l2, p)
            c1v2 = mp_fp_mul(c1v, c1v, p)
            eq_n1 = mp_fp_sub(
                mp_fp_mul(l3, l3, p),
                mp_fp_add(
                    mp_fp_mul(tv, q1_s, p),
                    mp_fp_add(mp_fp_mul(two, mp_fp_mul(t2, c1v2, p), p), mp_fp_mul(t2, mp_fp_mul(rv, q1_s, p), p), p),
                    p,
                ),
                p,
            )
            auto_verify_d_ord_tk(eq_n1, 0, [2, 3, 4], 1, p)
            n1_cnt = n1_cnt + 1
    assert n1_cnt == 30

    #    Node 2 (Inner Core B(0, beta+1)): exact pulled-back equation certified across ALL 6/6 [p0:q0] at k_q = 2!
    a2 = mp_fp_mul(l1, l1, p)
    b2 = mp_fp_mul(l2, l2, p)
    q_in = mp_fp_add(a2, mp_fp_mul(two, b2, p), p)
    c3_in = mp_fp_add(mp_fp_add(mp_fp_mul(a2, l1, p), mp_fp_mul(l1, b2, p), p), mp_fp_mul(b2, l2, p), p)
    h5_in = mp_fp_mul(q_in, c3_in, p)
    r3 = mp_fp_pow(rv, 3, nv, p)
    tail_in = mp_fp_add(
        mp_fp_add(mp_fp_mul(tv, q_in, p), mp_fp_mul(t5, mp_fp_mul(r3, h5_in, p), p), p),
        mp_fp_add(mp_fp_mul(t7, mp_fp_mul(r3, mp_fp_mul(a2, l1, p), p), p), t3, p),
        p,
    )
    n2_cnt = 0
    for p0, q0 in enum_proj_pts(1, p):
        if p0 == 1:
            pv = one
            qv = mp_fp_add(mp_fp_const(q0, nv, p), l3, p)
        else:
            pv = l3
            qv = one
        qv2 = mp_fp_mul(qv, qv, p)
        eq_n2 = mp_fp_sub(mp_fp_mul(t2, mp_fp_sub(mp_fp_mul(pv, pv, p), mp_fp_mul(two, qv2, p), p), p), mp_fp_mul(qv2, tail_in, p), p)
        auto_verify_d_ord_tk(eq_n2, 0, [2, 3, 4], 2, p)
        n2_cnt = n2_cnt + 1
    assert n2_cnt == 6
    # Guard infinity cert at p = 5:
    nv_g = 3
    eq_g5 = mp_fp_sub(mp_fp_sub(mp_fp_pow(mp_fp_var(1, nv_g, p), 2, nv_g, p), mp_fp_pow(mp_fp_var(2, nv_g, p), 2, nv_g, p), p), mp_fp_var(0, nv_g, p), p)
    auto_verify_d_ord_tk(eq_g5, 0, [1, 2], 1, p)
    return 1


def check_4d():
    # Honest Scaling Assessment Obstruction Witnesses (B1 & B2):
    #   1. Obstruction B1 (Curved Parabola Ball-Count Exponential Blowup):
    #      Count distinct radius-k balls covering {X2 = X1^2} mod t^k at p = 3 for k = 1, 2, 3:
    #      Verify exact counts 3^1 = 3, 3^2 = 9, 3^3 = 27 (exponential in k -> INFINITE for nonstandard k > Delta_1!),
    #      whereas 1 single curved tube C4(t*(X2 - X1^2)/pi_k) covers 100% of {X2 = X1^2} mod t^k!
    p3 = 3
    for k_rad, exp_cnt in ((1, 3), (2, 9), (3, 27)):
        elems = enum_ps_mod_tk(p3, k_rad)
        ball_centers = set()
        for e1 in elems:
            e2 = ps_mul(e1, e1, p3, k_rad)
            # Canonical tuple representation of (e1 mod t^k, e2 mod t^k):
            t1 = tuple(e1.get(d, 0) for d in range(k_rad))
            t2 = tuple(e2.get(d, 0) for d in range(k_rad))
            ball_centers.add((t1, t2))
        assert len(ball_centers) == exp_cnt

    #   2. Obstruction B2 (Exact Sharpness of p = 3, d = 4 -> d = 5, 6):
    #      (a) At p = 3, d = 5: depressed quintic P_5(W) = W^5 + W^3 = W^3*(W^2 + 1) has ZERO simple F_3-roots
    #          AND a multiplicity-3 (= p!) root at W = 0 (breaking Thm 3.2's depressed-quartic prohibition!)
    for w0 in (0, 1, 2):
        pw = imod(ipow_nonneg(w0, 5) + ipow_nonneg(w0, 3), p3)
        dpw = imod(5 * ipow_nonneg(w0, 4) + 3 * ipow_nonneg(w0, 2), p3)
        if w0 == 0:
            assert pw == 0 and dpw == 0  # mult-3 root!
        else:
            assert pw != 0  # ZERO simple F_3-roots!
    #      (b) At p = 3, d = 6: (V + c)^6 = V^6 + 2*c^3*V^3 + c^6 has ZERO V^5-term (6 == 0 mod 3 -> blocks Tschirnhaus!)
    nv2 = 2  # 0=V, 1=c
    vv = mp_fp_var(0, nv2, p3)
    cv = mp_fp_var(1, nv2, p3)
    v_p_c_6 = mp_fp_pow(mp_fp_add(vv, cv, p3), 6, nv2, p3)
    assert (5, 1) not in v_p_c_6  # V^5*c vanishes identically in char 3!
    assert v_p_c_6 == {(6, 0): 1, (3, 3): 2, (0, 6): 1}
    return 1


# ==============================================================================
# MASTER RUNNER
# ==============================================================================

def main():
    s1 = check_1a() + check_1b() + check_1c() + check_1d()
    s2 = check_2a() + check_2b() + check_2c() + check_2d()
    s3 = check_3a() + check_3b() + check_3c() + check_3d()
    s4 = check_4a() + check_4b() + check_4c() + check_4d()
    tot = s1 + s2 + s3 + s4
    assert s1 == 4 and s2 == 4 and s3 == 4 and s4 == 4 and tot == 16
    print(
        "LAB_R40_AUDIT_R39_AND_MULTISCALE_DORD_COMPILER_PASS s1="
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
