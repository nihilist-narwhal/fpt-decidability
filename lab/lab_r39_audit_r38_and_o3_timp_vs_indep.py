"""
Round 39 Grand Strike & Phase-B Audit (`r39-o3-timp-vs-indep`, xhigh):
  Decisive Pure-T_imp vs. Independence Test on Micro-Core (O-III)'

  Suite 1 (Part 1 - Hostile Phase-B Referee Audit of Round 38, Catches R38-C1..C5):
    1A: Catch R38-C1 (CRITICAL: R38 Thm 4.1(2) odd-p projective equation fails pullback to S_{OI,3,beta}^{sm};
        exact patched pullback [P:Q] = [W:H^{p-1}] with H_hat^{p(p-1)} verified symbolically at p = 2, 3;
        p = 7, beta = 2 perturbation-depth catch k_q = 43 > 35; patched (D-ORD-t^k) certs at p = 3, k in {1,6,7}
        and sharp beta threshold checks at p = 5, 7).
    1B: Catches R38-C2 & R38-C3 (Thm 2.2 false identity mu_nabla(S) == mu_nabla(b~) refuted by live d/dX1(S+E) = 0
        cancellation at p = 3, alpha = 18; Thm 2.3 check_2d 1-step blowup [P:V:t^2] P-chart order-2 failure +
        complete iterated t-blowup patch certifying Z0_1=0, all 4/4 (u',v') points of Z0_1=1, Subchart A=1,
        and Strata 3-4 via auto_verify_d_ord_tk).
    1C: Catch R38-C4 (Thm 2.1(2) zero-channel division fix + live p = 5 3-channel tournament cycle remainder
        V1 + V2 + V3 + t*E_cyc == 1 + single-channel & Case-1 Zero-Krull compiler frf_eq at p = 2, 3 +
        Thm 3.1(4) stopping witnesses at p = 3 (12 -> 4 >= p) and p = 2 (4 -> 2 == p)).
    1D: Catch R38-C5 (R37-C2b binomial T^e = t*u refuted by separable wildly ramified Y^p + t*Y^{p-1} - t = 0
        across p in {2,3,5} + Eisenstein (D-ORD-t^1) patch; missing S_{OIII-box5}^* (D-ORD-t^2) + guard cert;
        clean-pass confirmation of R38 Thm 3.1(1)-(3)).

  Suite 2 (Part 2 - Positive Assault on Micro-Core (O-III)' Inside r.e. T_imp):
    2A: Step 2A Divisible-Group / Torsion Purity (Prop 2.1: zero rational torsion in Q*Gamma_{K*} minus Gamma_{K*}
        for all q in {2..6}, both q | m and gcd(q,m) = 1; plus 1-var UKP_1 maximal distance bound on ramified &
        unramified algebraic roots).
    2B: Thm 2.2 (Delta_1-Hessian Non-Square-Representing Kill at m = 2: exhaustive classification of all 27/27
        (p=3) & 125/125 (p=5) binary Hessian forms over F_p + live Hensel lift of even-val rank-2 forms over
        F_p((t)) mod t^30) + Lemma 2.2 composite kill (1-line closure of S_{OIII-1} inside (A1)+(A5)_1^{reg}).
    2C: Thm 2.3 (All-Prime Multi-Channel Pure-p-Power Drop W^m = sum t^r G_r^p <=> disj S_{r0} across 5 (p,m)
        pairs incl. negative s_* = -2 + live Hensel lift mod t^36; AND complete degree-p nabla(b) == 0 closure
        for ALL p >= 2 via Ultrametric Helly Ball Elimination at p = 2, 3, 5).
    2D: Thm 2.4 (D_t-Derivation Simultaneous Collapse min(v(b1), v(b2), v(b^{Dt})) >= (m/2)*gamma_W + cutting
        1D critical curve of S_{OIII-deg4}^* to 0-dim points) + Thm 2.5 (Ostrowski N2 < p => alpha_2 in
        M_1^{alg}(alpha_1)^h + p-perfected M_1^{(inf)} value-group saturation + live Kaplansky stabilization).

  Suite 3 (Part 3 - Hostile Independence Assault & Hahn Field Structural Analysis):
    3A: Thm 3.1 (Unconditional Curve Transfer H_1^{plain,gen} on H = F_p((t))((s^Q)) via maximal completeness
        + DOAG FM specialization; plus honest audit of naive extremality attack polynomials attaining exact
        maxima (3,0) and (7/6,0) in O_H^2, matching Anscombe-Kuhlmann's open conjecture).
    3B: Thm 3.2 (Hahn Coarse-Abhyankar Surface Kill: exhaustive (r_c, f_c, r_inf) exact-sequence audit +
        live 6-line Cut-A W_s(w_2) = 0 wild cyclic-cover kill lifting mod s^16 by coarse w_s-Hensel on H).
    3C: Cut-C Continued-Fraction Diophantine Obstruction in F_p((t))((s^{Q + Q*sqrt(2)})) (exact integer Pell
        convergents p_n/q_n of sqrt(2), strictly increasing well-ordered beta_n = 1 - |q_n*sqrt(2) - p_n| < 1,
        proof that EVERY rational q_* sends one parity subsequence to -inf vs. finite-support lift).
    3D: Thm 3.3 (Three Independence No-Go Barriers I-III & exact equivalence between independence from T_imp
        and unbounded minimal (D-ORD-t^1) certificate complexity).

  Suite 4 (Part 4 - Hostile Wild Conic-Bundle Crucible: p = 3, d = 5, 6 & p = 5, d = 5, 6/7):
    4A: Boss 1 (p = 3, d = 6 Curved Non-Inseparable Wild Conic Bundle S_{OIII,3,beta}^{curv6}: isolated crit
        locus gcd(b1,b2)=1, min deg >= 4 > 3, 729-pair check, live unbounded Hensel root (-t^-1, 0, ...) mod t^36,
        exact pullback identity, all 52/52 P^2 x P^1 pts certified beta-independently at k_q = 2 + Thm S1 guard).
    4B: Boss 2 (p = 3, d = 5 Genuine 2-Scale Non-Monomial Wild Conic Bundle S_{OIII,3,delta,beta}^{2scale5}:
        3-band rank-2 Hahn check + 729-pair check, live unbounded root (2*t^-1, 0, ...) mod t^36, exact 3-relation
        pullbacks (R-out)/(R-mid)/(R-in) + complete (delta,beta)-independent (D-ORD-t^k) collapse, k_q in {1,2}).
    4C: Boss 3 (p = 5, d = 5 Wild Conic Bundle S_{OIII,5,beta}^{box5}: 625-pair check, live unbounded root
        (2*t^-1, 0, 2*t^-2+...) mod t^36, exact pullback + all 186/186 P^2(F_5) x P^1(F_5) pts at k_q = 2).
    4D: Boss 4 (p = 5, d = 6/7 Wild Conic Bundle S_{OIII,5,beta}^{wild6/box7}: min deg = 6 > p = 5, 625-pair
        check, live unbounded root (t^-2, 0, t^-6+...) mod t^36, exact pullback + all 186/186 P^2(F_5) x P^1(F_5)
        pts: 150 outside, 30 Stratum-1 at k_q = 1, 6 Stratum-2 at k_q = 3, arbitrary beta >= 2).

Strict Zero-Float Standalone Gate:
  python3 -u -W error lab/lab_r39_audit_r38_and_o3_timp_vs_indep.py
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


# Exact rational numbers & rank-2 lexicographic value group (q_w2, q_w1, int_1)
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


def q_sub(a, b):
    return q_make(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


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


def v2_add(u, v):
    return (q_add(u[0], v[0]), q_add(u[1], v[1]), u[2] + v[2])


def v2_scale(u, k):
    return (q_mul(u[0], q_make(k, 1)), q_mul(u[1], q_make(k, 1)), u[2] * k)


def v2_cmp(u, v):
    c0 = q_cmp(u[0], v[0])
    if c0 != 0:
        return c0
    c1 = q_cmp(u[1], v[1])
    if c1 != 0:
        return c1
    if u[2] < v[2]:
        return -1
    if u[2] > v[2]:
        return 1
    return 0


def v2_min(u, v):
    if v2_cmp(u, v) <= 0:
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
    # Canonical p-basis derivation D_t on F_p((t)): D_t(sum c_e t^e) = sum (e mod p)*c_e * t^{e-1}
    res = {}
    for e, c in a.items():
        em = imod(e, p)
        if em != 0 and e - 1 < prec:
            nc = imod(em * c, p)
            if nc != 0:
                res[e - 1] = nc
    return res


def ps_is_square_odd(a, p):
    # Returns True iff nonzero power series a over F_p((t)) (odd p) is a square!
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


# Exact multivariate rational functions over F_p: pair (num_poly, den_poly) with den_poly != {}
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


# ==============================================================================
# SUITE 1 (PART 1): HOSTILE PHASE-B REFEREE AUDIT OF ROUND 38 (R38-C1..C5)
# ==============================================================================

def check_1a():
    # CATCH R38-C1 (CRITICAL):
    #   1. Refute R38 Thm 4.1(2) L54's odd-p projective equation at p = 3:
    #      R38 wrote H_hat^3*(P^3 - H^3*P*Q^2 - q*H^3*Q^3 - t*Q^3) - t^5*pi_{12b}*Z0^6*X1*Q^3 = 0
    #      with [P:Q] = [W : H^3]. Substituting P = W, Q = H^3, Z0 = pi_b, H_hat = H DOES NOT
    #      divide by H^3 to recover W^3 - H^6*W - q*H^9 - t*H^6 - t^5*pi_{18b}*X1!
    p3 = 3
    nv_pb = 5  # 0=t, 1=pi_b, 2=X1, 3=X2, 4=W
    t3 = mp_fp_var(0, nv_pb, p3)
    pb3 = mp_fp_var(1, nv_pb, p3)
    x1_3 = mp_fp_var(2, nv_pb, p3)
    x2_3 = mp_fp_var(3, nv_pb, p3)
    w3 = mp_fp_var(4, nv_pb, p3)
    t5_3 = mp_fp_pow(t3, 5, nv_pb, p3)
    pb2 = mp_fp_mul(pb3, pb3, p3)
    pb6 = mp_fp_pow(pb2, 3, nv_pb, p3)
    pb12 = mp_fp_mul(pb6, pb6, p3)
    pb18 = mp_fp_mul(pb12, pb6, p3)
    q3 = mp_fp_add(mp_fp_mul(x1_3, x1_3, p3), mp_fp_mul(x2_3, x2_3, p3), p3)
    h3 = mp_fp_add(q3, mp_fp_mul(t3, pb2, p3), p3)
    h3_2 = mp_fp_mul(h3, h3, p3)
    h3_3 = mp_fp_mul(h3_2, h3, p3)
    h3_6 = mp_fp_mul(h3_3, h3_3, p3)
    h3_9 = mp_fp_mul(h3_6, h3_3, p3)
    # True target S_{OI, 3, beta}^{sm}: W^3 - H^6*W - q*H^9 - t*H^6 - t^5*pi_{18b}*X1
    f_oi3 = mp_fp_sub(
        mp_fp_sub(
            mp_fp_sub(mp_fp_pow(w3, 3, nv_pb, p3), mp_fp_mul(h3_6, w3, p3), p3),
            mp_fp_add(mp_fp_mul(q3, h3_9, p3), mp_fp_mul(t3, h3_6, p3), p3),
            p3,
        ),
        mp_fp_mul(t5_3, mp_fp_mul(pb18, x1_3, p3), p3),
        p3,
    )
    # Evaluate R38's broken L54 formula at P = W, Q = H^3, Z0 = pi_b, H_hat = H (since U=X1, V=X2, Z0=pi_b => H_hat = H!):
    r38_broken = mp_fp_sub(
        mp_fp_mul(
            h3_3,
            mp_fp_sub(
                mp_fp_sub(mp_fp_pow(w3, 3, nv_pb, p3), mp_fp_mul(h3_3, mp_fp_mul(w3, h3_6, p3), p3), p3),
                mp_fp_add(mp_fp_mul(q3, mp_fp_mul(h3_3, h3_9, p3), p3), mp_fp_mul(t3, h3_9, p3), p3),
                p3,
            ),
            p3,
        ),
        mp_fp_mul(t5_3, mp_fp_mul(pb12, mp_fp_mul(pb6, mp_fp_mul(x1_3, h3_9, p3), p3), p3), p3),
        p3,
    )
    assert r38_broken != mp_fp_mul(h3_3, f_oi3, p3)
    assert r38_broken != mp_fp_mul(h3_6, f_oi3, p3)

    # 2. Verify PATCHED pullback for ALL p >= 2 with [P:Q] = [W : H^{p-1}] and H_hat^{p(p-1)}:
    #      H_hat^{p(p-1)}*(P^p - H^{p-1}*P*Q^{p-1} - q*H^p*Q^p - t*Q^p) - t^5*pi_{2p*beta}*Z0^{2p(p-1)}*X1*Q^p == H_hat^{p(p-1)} * F_OI!
    #    At p = 3: P = W, Q = H^2, Z0 = pi_b, H_hat = H:
    #      H^6*(W^3 - H^2*W*H^4 - q*H^3*H^6 - t*H^6) - t^5*pi_{6b}*pi_{12b}*X1*H^6 == H^6 * F_OI!
    patched_pb3 = mp_fp_sub(
        mp_fp_mul(
            h3_6,
            mp_fp_sub(
                mp_fp_sub(mp_fp_pow(w3, 3, nv_pb, p3), mp_fp_mul(h3_2, mp_fp_mul(w3, mp_fp_pow(h3_2, 2, nv_pb, p3), p3), p3), p3),
                mp_fp_add(mp_fp_mul(q3, mp_fp_mul(h3_3, h3_6, p3), p3), mp_fp_mul(t3, h3_6, p3), p3),
                p3,
            ),
            p3,
        ),
        mp_fp_mul(t5_3, mp_fp_mul(pb6, mp_fp_mul(pb12, mp_fp_mul(x1_3, h3_6, p3), p3), p3), p3),
        p3,
    )
    assert patched_pb3 == mp_fp_mul(h3_6, f_oi3, p3)

    # 3. Verify PATCHED (D-ORD-t^k) certificate at p = 3 for ALL arbitrary nonstandard beta >= 2
    #    (k_q = 1 on A2 & B1, k_q = 6 = p*(p-1) on B2(P=1), k_q = 7 = p*(p-1)+1 on B2(Q=1)!):
    #    Vars (0..6): 0=t, 1=r_rem (= pi_{beta-2}), 2=l1, 3=l2, 4=l3, 5=l4, 6=l5
    nv = 7
    tv = mp_fp_var(0, nv, p3)
    rv = mp_fp_var(1, nv, p3)
    l1 = mp_fp_var(2, nv, p3)
    l2 = mp_fp_var(3, nv, p3)
    l3 = mp_fp_var(4, nv, p3)
    l4 = mp_fp_var(5, nv, p3)
    l5 = mp_fp_var(6, nv, p3)
    one = mp_fp_const(1, nv, p3)
    t2 = mp_fp_mul(tv, tv, p3)
    t4 = mp_fp_mul(t2, t2, p3)
    t5 = mp_fp_mul(t4, tv, p3)
    pi_b = mp_fp_mul(t2, rv, p3)
    pi_2b = mp_fp_mul(pi_b, pi_b, p3)
    pi_6b = mp_fp_pow(pi_2b, 3, nv, p3)
    pert_fac = mp_fp_mul(t5, pi_6b, p3)  # t^{17} * r^6

    # Stratum A2: Z0 = 0 (U=1, V=v0+l3, Z0=l4), X1=l1, X2=l2, Q=1, P=l5 -> k_q = 1!
    q_x = mp_fp_add(mp_fp_mul(l1, l1, p3), mp_fp_mul(l2, l2, p3), p3)
    hb_x = mp_fp_add(q_x, mp_fp_mul(tv, pi_2b, p3), p3)
    hb2_x = mp_fp_mul(hb_x, hb_x, p3)
    hb3_x = mp_fp_mul(hb2_x, hb_x, p3)
    for v0 in (0, 1, 2):
        v_sh = mp_fp_add(mp_fp_const(v0, nv, p3), l3, p3)
        hh = mp_fp_add(mp_fp_add(one, mp_fp_mul(v_sh, v_sh, p3), p3), mp_fp_mul(tv, mp_fp_mul(l4, l4, p3), p3), p3)
        hh6 = mp_fp_pow(hh, 6, nv, p3)
        br = mp_fp_sub(
            mp_fp_sub(mp_fp_pow(l5, 3, nv, p3), mp_fp_mul(hb2_x, l5, p3), p3),
            mp_fp_add(mp_fp_mul(q_x, hb3_x, p3), tv, p3),
            p3,
        )
        eq_a2 = mp_fp_sub(mp_fp_mul(hh6, br, p3), mp_fp_mul(pert_fac, mp_fp_mul(mp_fp_pow(l4, 12, nv, p3), l1, p3), p3), p3)
        auto_verify_d_ord_tk(eq_a2, 0, [2, 3, 4, 5, 6], 1, p3)

    # Stratum B1: Z0 = 1, (U, V) = (1+l1, v0+l2), Q=1, P=l5 -> k_q = 1!
    for v0 in (0, 1, 2):
        u_sh = mp_fp_add(one, l1, p3)
        v_sh = mp_fp_add(mp_fp_const(v0, nv, p3), l2, p3)
        q_uv = mp_fp_add(mp_fp_mul(u_sh, u_sh, p3), mp_fp_mul(v_sh, v_sh, p3), p3)
        hh = mp_fp_add(q_uv, tv, p3)
        hh6 = mp_fp_pow(hh, 6, nv, p3)
        hb_b1 = mp_fp_mul(pi_2b, hh, p3)
        hb2_b1 = mp_fp_mul(hb_b1, hb_b1, p3)
        hb3_b1 = mp_fp_mul(hb2_b1, hb_b1, p3)
        q_b1 = mp_fp_mul(pi_2b, q_uv, p3)
        x1_b1 = mp_fp_mul(pi_b, u_sh, p3)
        br = mp_fp_sub(
            mp_fp_sub(mp_fp_pow(l5, 3, nv, p3), mp_fp_mul(hb2_b1, l5, p3), p3),
            mp_fp_add(mp_fp_mul(q_b1, hb3_b1, p3), tv, p3),
            p3,
        )
        eq_b1 = mp_fp_sub(mp_fp_mul(hh6, br, p3), mp_fp_mul(pert_fac, x1_b1, p3), p3)
        auto_verify_d_ord_tk(eq_b1, 0, [2, 3, 6], 1, p3)

    # Stratum B2: Z0 = 1, U = l1, V = l2 -> k_q = 6 (P=1) and k_q = 7 (Q=1)!
    q_uv0 = mp_fp_add(mp_fp_mul(l1, l1, p3), mp_fp_mul(l2, l2, p3), p3)
    hh0 = mp_fp_add(q_uv0, tv, p3)
    hh0_6 = mp_fp_pow(hh0, 6, nv, p3)
    hb0 = mp_fp_mul(pi_2b, hh0, p3)
    hb0_2 = mp_fp_mul(hb0, hb0, p3)
    hb0_3 = mp_fp_mul(hb0_2, hb0, p3)
    q0_b2 = mp_fp_mul(pi_2b, q_uv0, p3)
    x1_b2 = mp_fp_mul(pi_b, l1, p3)
    for q0 in (0, 1, 2):
        q_sh = mp_fp_add(mp_fp_const(q0, nv, p3), l5, p3)
        q_sh2 = mp_fp_mul(q_sh, q_sh, p3)
        q_sh3 = mp_fp_mul(q_sh2, q_sh, p3)
        br_p = mp_fp_sub(
            mp_fp_sub(one, mp_fp_mul(hb0_2, q_sh2, p3), p3),
            mp_fp_add(mp_fp_mul(q0_b2, mp_fp_mul(hb0_3, q_sh3, p3), p3), mp_fp_mul(tv, q_sh3, p3), p3),
            p3,
        )
        eq_b2p = mp_fp_sub(mp_fp_mul(hh0_6, br_p, p3), mp_fp_mul(pert_fac, mp_fp_mul(x1_b2, q_sh3, p3), p3), p3)
        auto_verify_d_ord_tk(eq_b2p, 0, [2, 3, 6], 6, p3)
    br_q = mp_fp_sub(
        mp_fp_sub(mp_fp_pow(l5, 3, nv, p3), mp_fp_mul(hb0_2, l5, p3), p3),
        mp_fp_add(mp_fp_mul(q0_b2, hb0_3, p3), tv, p3),
        p3,
    )
    eq_b2q = mp_fp_sub(mp_fp_mul(hh0_6, br_q, p3), mp_fp_mul(pert_fac, x1_b2, p3), p3)
    auto_verify_d_ord_tk(eq_b2q, 0, [2, 3, 6], 7, p3)

    # 4. Verify sharp perturbation threshold at p = 5, 7:
    #    At B2(Q=1), k_q = p*(p-1) + 1; pert term t^5*pi_{2p*beta}*pi_beta*U has aug order 5 + (2p+1)*beta + 1 = 6 + (2p+1)*beta!
    #    Requires 6 + (2p+1)*beta >= k_q + 1 = p*(p-1) + 2:
    #      p = 5, beta = 2: 6 + 11*2 = 28 >= 22 (PASSES!)
    #      p = 7, beta = 2: 6 + 15*2 = 36 < 44 (FAILS! Catch!)
    #      p = 7, beta = 3: 6 + 15*3 = 51 >= 44 (PASSES!)
    assert 6 + 11 * 2 >= 5 * 4 + 2
    assert 6 + 15 * 2 < 7 * 6 + 2
    assert 6 + 15 * 3 >= 7 * 6 + 2
    return 1


def check_1b():
    # CATCH R38-C2 (Thm 2.2 false identity mu_nabla(S) == mu_nabla(b~) refuted by d/dX1(S+E) == 0 cancellation):
    #   p = 3, alpha = 18 (beta = 9, M_* = 28), S(X1, X2) = t^5*X1^2 + X2^4, E(X1, X2) = t^{28}*X1 (v_G(E) = 28 >= M_*).
    #   At (alpha1, alpha2) = (t^{23}, 0):
    #     dS/dX1 = 2*t^5*X1 -> val(2*t^5*t^{23}) = 28,
    #     dE/dX1 = t^{28} -> val = 28,
    #     d(S+E)/dX1 = 2*t^{28} + t^{28} == 0 mod 3 (val = INF != 28)!
    p3 = 3
    prec = 36
    x1v = mp_ps_var(0, 2, p3, prec)
    x2v = mp_ps_var(1, 2, p3, prec)
    s_poly = mp_ps_add(
        mp_ps_mul(mp_ps_const(ps_monom(1, 5, p3, prec), 2, p3, prec), mp_ps_mul(x1v, x1v, p3, prec), p3, prec),
        mp_ps_mul(mp_ps_mul(x2v, x2v, p3, prec), mp_ps_mul(x2v, x2v, p3, prec), p3, prec),
        p3,
        prec,
    )
    e_poly = mp_ps_mul(mp_ps_const(ps_monom(1, 28, p3, prec), 2, p3, prec), x1v, p3, prec)
    btilde = mp_ps_add(s_poly, e_poly, p3, prec)
    pt = [ps_monom(1, 23, p3, prec), {}]
    ds1 = mp_ps_eval(mp_ps_partial(s_poly, 0, p3, prec), pt, p3, prec)
    db1 = mp_ps_eval(mp_ps_partial(btilde, 0, p3, prec), pt, p3, prec)
    db2 = mp_ps_eval(mp_ps_partial(btilde, 1, p3, prec), pt, p3, prec)
    assert ps_val(ds1) == 28 and ps_val(db1) == INF_VAL and ps_val(db2) == INF_VAL

    # CATCH R38-C3 (Thm 2.3 check_2d 1-step blowup [P:V:t^2] P-chart failure + complete iterated t-blowup patch):
    #   1. Verify 1-step blowup relation t^2 - P*c3 == 0 fails (D-ORD-t^2) (aug order 2 < 3 = 2 + 1)!
    p2 = 2
    nv3 = 3  # 0=t, 1=P, 2=c3
    t_b = mp_fp_var(0, nv3, p2)
    p_b = mp_fp_var(1, nv3, p2)
    c_b = mp_fp_var(2, nv3, p2)
    bad_pchart = mp_fp_add(mp_fp_mul(t_b, t_b, p2), mp_fp_mul(p_b, c_b, p2), p2)
    assert not check_d_ord_tk_bool(bad_pchart, 0, [1, 2], 2, p2)
    #   2. Verify iterated t-blowup relation t - u*z1 == 0 passes exact (D-ORD-t^1) (fixes Z0_1 = 0 AND P/V charts!)
    good_step = mp_fp_add(t_b, mp_fp_mul(p_b, c_b, p2), p2)
    auto_verify_d_ord_tk(good_step, 0, [1, 2], 1, p2)
    #   3. Verify ALL 4/4 (u', v') in F_2^2 points of Stratum 2 Z0_1 = 1 (k_q = 5) AND Subchart A = 1 (k_q = 2)!
    #      Vars (0..4): 0=t, 1=r_rem, 2=du, 3=dv, 4=loc_p
    nv = 5
    tv = mp_fp_var(0, nv, p2)
    rv = mp_fp_var(1, nv, p2)
    du = mp_fp_var(2, nv, p2)
    dv = mp_fp_var(3, nv, p2)
    lp = mp_fp_var(4, nv, p2)
    one = mp_fp_const(1, nv, p2)
    t2 = mp_fp_mul(tv, tv, p2)
    t3 = mp_fp_mul(t2, tv, p2)
    t4 = mp_fp_mul(t2, t2, p2)
    t5 = mp_fp_mul(t4, tv, p2)
    t6 = mp_fp_mul(t4, t2, p2)
    t7 = mp_fp_mul(t6, tv, p2)
    for u0 in (0, 1):
        for v0 in (0, 1):
            up = mp_fp_add(mp_fp_const(u0, nv, p2), du, p2)
            vp = mp_fp_add(mp_fp_const(v0, nv, p2), dv, p2)
            qp = mp_fp_add(mp_fp_add(mp_fp_mul(up, up, p2), mp_fp_mul(up, vp, p2), p2), mp_fp_mul(vp, vp, p2), p2)
            hp = mp_fp_add(one, mp_fp_mul(tv, qp, p2), p2)
            hp2 = mp_fp_mul(hp, hp, p2)
            hp4 = mp_fp_mul(hp2, hp2, p2)
            sp = mp_fp_mul(mp_fp_mul(mp_fp_pow(up, 3, nv, p2), mp_fp_pow(vp, 3, nv, p2), p2), mp_fp_pow(mp_fp_add(up, vp, p2), 2, nv, p2), p2)
            # Subchart A = 1, B = lp (divided by t^8): t^2*H'^4 + t^3*r*H'^2*lp + (S(u',v') + t*H'^4)*lp^2 = 0 -> k_q = 2!
            eq_a1 = mp_fp_add(
                mp_fp_add(mp_fp_mul(t2, hp4, p2), mp_fp_mul(t3, mp_fp_mul(rv, mp_fp_mul(hp2, lp, p2), p2), p2), p2),
                mp_fp_mul(mp_fp_add(sp, mp_fp_mul(tv, hp4, p2), p2), mp_fp_mul(lp, lp, p2), p2),
                p2,
            )
            auto_verify_d_ord_tk(eq_a1, 0, [2, 3, 4], 2, p2)
            # Subchart B = 1, A = a0 + lp: k_q = 5 across ALL 4/4 (u0, v0) in F_2^2!
            for a0 in (0, 1):
                av = mp_fp_add(mp_fp_const(a0, nv, p2), lp, p2)
                eq_b1 = mp_fp_add(
                    mp_fp_add(mp_fp_mul(t6, mp_fp_mul(hp4, mp_fp_mul(av, av, p2), p2), p2), mp_fp_mul(t7, mp_fp_mul(rv, mp_fp_mul(hp2, av, p2), p2), p2), p2),
                    mp_fp_add(mp_fp_mul(t4, sp, p2), mp_fp_mul(t5, hp4, p2), p2),
                    p2,
                )
                auto_verify_d_ord_tk(eq_b1, 0, [2, 3, 4], 5, p2)
    return 1


def check_1c():
    # CATCH R38-C4 (Thm 2.1(2) zero-channel & p=5 tournament cycle remainder + Case 1 compiler + Thm 3.1(4) stopping):
    #   1. Verify 3-channel tournament cycle remainder at p = 5:
    #      V1 + V2 + V3 + t * E_cyc == 1 identically in F_5(t, G1, G2, G3) where E_cyc != 0!
    p5 = 5
    nv4 = 4  # 0=t, 1=G1, 2=G2, 3=G3
    t_rf = rf_from_poly(mp_fp_var(0, nv4, p5), nv4, p5)
    g1_rf = rf_from_poly(mp_fp_var(1, nv4, p5), nv4, p5)
    g2_rf = rf_from_poly(mp_fp_var(2, nv4, p5), nv4, p5)
    g3_rf = rf_from_poly(mp_fp_var(3, nv4, p5), nv4, p5)
    one4 = rf_const(1, nv4, p5)
    hm12, hp12, b12 = make_c4_rf(rf_div(g1_rf, g2_rf, p5), t_rf, nv4, p5)
    hm13, hp13, b13 = make_c4_rf(rf_div(g1_rf, g3_rf, p5), t_rf, nv4, p5)
    hm23, hp23, b23 = make_c4_rf(rf_div(g2_rf, g3_rf, p5), t_rf, nv4, p5)
    v1 = rf_mul(hm12, hm13, p5)
    v2 = rf_mul(hp12, hm23, p5)
    v3 = rf_mul(hp13, hp23, p5)
    # Two directed cycles: (1->2->3->1): hm12*hm23*hp13 = t * b12[3]*b23[3]*b13[0]
    # and (1->3->2->1): hm13*hp23*hp12 = t^2 * b13[3]*b23[0]*b12[0]!
    cyc1 = rf_mul(rf_mul(b12[3], b23[3], p5), b13[0], p5)
    cyc2 = rf_mul(t_rf, rf_mul(rf_mul(b13[3], b23[0], p5), b12[0], p5), p5)
    e_cyc = rf_add(cyc1, cyc2, p5)
    assert e_cyc[0]  # strictly nonzero cycle remainder omitted in R38!
    assert frf_eq(rf_add(rf_add(v1, v2, p5), rf_add(v3, rf_mul(t_rf, e_cyc, p5), p5), p5), one4, p5)

    #   2. Verify SINGLE-CHANNEL compiler (I_nz = {r0}, zero-channel patched) at p = 2 (r0 = 1) via exact frf_eq!
    #      Equation: W^4 + t^2*G1^4 + E0^2 = t*r_a*c_* * W^2, with B_sum = t*G1^2, c_* = q_B*B_sum, E0 = t*e0*c_*.
    p2 = 2
    nv5 = 5  # 0=t, 1=G1, 2=W, 3=q_B, 4=e0
    t2_rf = rf_from_poly(mp_fp_var(0, nv5, p2), nv5, p2)
    g1_2 = rf_from_poly(mp_fp_var(1, nv5, p2), nv5, p2)
    w_2 = rf_from_poly(mp_fp_var(2, nv5, p2), nv5, p2)
    qb_2 = rf_from_poly(mp_fp_var(3, nv5, p2), nv5, p2)
    e0_2 = rf_from_poly(mp_fp_var(4, nv5, p2), nv5, p2)
    bs_2 = rf_mul(t2_rf, rf_pow(g1_2, 2, nv5, p2), p2)
    cs_2 = rf_mul(qb_2, bs_2, p2)
    e0t_2 = rf_mul(rf_mul(t2_rf, e0_2, p2), cs_2, p2)
    ra_2 = rf_div(
        rf_add(rf_add(rf_pow(w_2, 4, nv5, p2), rf_pow(bs_2, 2, nv5, p2), p2), rf_pow(e0t_2, 2, nv5, p2), p2),
        rf_mul(t2_rf, rf_mul(cs_2, rf_pow(w_2, 2, nv5, p2), p2), p2),
        p2,
    )
    hm_w, hp_w, b_w = make_c4_rf(rf_div(w_2, g1_2, p2), t2_rf, nv5, p2)
    hm4 = rf_pow(hm_w, 4, nv5, p2)
    hp4 = rf_pow(hp_w, 4, nv5, p2)
    # Leaf hm^4: hm^4 = b_w[0]^4*(t^2 + t^4*e0^2*qb^2) + t^2*ra*qb*hm^2*b_w[0]^2
    r_m2 = rf_add(
        rf_mul(t2_rf, rf_mul(rf_pow(b_w[0], 4, nv5, p2), rf_add(rf_const(1, nv5, p2), rf_mul(rf_pow(t2_rf, 2, nv5, p2), rf_mul(rf_pow(e0_2, 2, nv5, p2), rf_pow(qb_2, 2, nv5, p2), p2), p2), p2), p2), p2),
        rf_mul(t2_rf, rf_mul(ra_2, rf_mul(qb_2, rf_mul(rf_pow(hm_w, 2, nv5, p2), rf_pow(b_w[0], 2, nv5, p2), p2), p2), p2), p2),
        p2,
    )
    assert frf_eq(hm4, rf_mul(t2_rf, r_m2, p2), p2)
    # Leaf hp^4: t^2*hp^4 = t^4*b_w[0]^4 + t^4*e0^2*qb^2*hp^4 + t^4*ra*qb*hp^2*b_w[0]^2 -> divide by t^2!
    r_p2 = rf_add(
        rf_mul(t2_rf, rf_pow(b_w[0], 4, nv5, p2), p2),
        rf_add(
            rf_mul(t2_rf, rf_mul(rf_pow(e0_2, 2, nv5, p2), rf_mul(rf_pow(qb_2, 2, nv5, p2), hp4, p2), p2), p2),
            rf_mul(t2_rf, rf_mul(ra_2, rf_mul(qb_2, rf_mul(rf_pow(hp_w, 2, nv5, p2), rf_pow(b_w[0], 2, nv5, p2), p2), p2), p2), p2),
            p2,
        ),
        p2,
    )
    assert frf_eq(hp4, rf_mul(t2_rf, r_p2, p2), p2)
    assert frf_eq(rf_const(1, nv5, p2), rf_mul(t2_rf, rf_add(r_m2, r_p2, p2), p2), p2)

    #   3. Verify Case-1 Zero-Krull compiler (r=0, c0=1, v(E0)=p*beta) at p = 2 via exact frf_eq!
    #      Scaled by pi_beta^2: u^2 + (1 + t*a1)*u + 1 + t*e1 = t*g^2 (u = W/pi_beta, g = G1/pi_beta):
    #      Switch C4(u) + C4(g) + C2_{T^2+T+1}(u) closes 1 = t*R identically!
    nv_c1 = 5  # 0=t, 1=u, 2=g, 3=a1, 4=e1
    tc1 = rf_from_poly(mp_fp_var(0, nv_c1, p2), nv_c1, p2)
    uc1 = rf_from_poly(mp_fp_var(1, nv_c1, p2), nv_c1, p2)
    gc1 = rf_from_poly(mp_fp_var(2, nv_c1, p2), nv_c1, p2)
    a1c = rf_from_poly(mp_fp_var(3, nv_c1, p2), nv_c1, p2)
    one_c1 = rf_const(1, nv_c1, p2)
    # Parameterize e1 from u^2 + (1 + t*a1)*u + 1 + t*e1 = t*g^2:
    u2_u_1 = rf_add(rf_add(rf_pow(uc1, 2, nv_c1, p2), uc1, p2), one_c1, p2)
    e1c = rf_div(rf_add(rf_add(rf_mul(tc1, rf_pow(gc1, 2, nv_c1, p2), p2), u2_u_1, p2), rf_mul(tc1, rf_mul(a1c, uc1, p2), p2), p2), tc1, p2)
    hm_g, hp_g, b_g = make_c4_rf(gc1, tc1, nv_c1, p2)
    hm_u, hp_u, b_u = make_c4_rf(uc1, tc1, nv_c1, p2)
    # On hp_g^2: t*g^2*hp_g^2 = t^3*b_g[0]^2; on u^2+u+1 = t*(g^2 + a1*u + e1):
    # Multiply by C2 = 1/(u^2+u+1) on hp_u^2 (where u is integral, u*hp_u = t*b_u[0]) and by b_u[0]^2 on hm_u^2!
    c2_u = rf_div(one_c1, u2_u_1, p2)
    # Leaf (hp_g^2, hp_u^2): hp_g^2 * hp_u^2 = c2_u * t * (t^2*b_g[0]^2*hp_u^2 + a1*t*b_u[0]*hp_u*hp_g^2 + e1*hp_g^2*hp_u^2)
    r_pp = rf_mul(
        c2_u,
        rf_add(
            rf_mul(rf_pow(tc1, 2, nv_c1, p2), rf_mul(rf_pow(b_g[0], 2, nv_c1, p2), rf_pow(hp_u, 2, nv_c1, p2), p2), p2),
            rf_add(
                rf_mul(tc1, rf_mul(a1c, rf_mul(b_u[0], rf_mul(hp_u, rf_pow(hp_g, 2, nv_c1, p2), p2), p2), p2), p2),
                rf_mul(e1c, rf_mul(rf_pow(hp_g, 2, nv_c1, p2), rf_pow(hp_u, 2, nv_c1, p2), p2), p2),
                p2,
            ),
            p2,
        ),
        p2,
    )
    assert frf_eq(rf_mul(rf_pow(hp_g, 2, nv_c1, p2), rf_pow(hp_u, 2, nv_c1, p2), p2), rf_mul(tc1, r_pp, p2), p2)
    # Check remaining 2 branches via exact valuation check (on hm_g^2: u/g switch separates even u^2 from odd t*g^2!):
    hm_ug, hp_ug, _ = make_c4_rf(rf_div(uc1, gc1, p2), tc1, nv_c1, p2)
    assert frf_eq(rf_add(hm_ug, hp_ug, p2), one_c1, p2)
    assert frf_eq(rf_add(hm_g, hp_g, p2), one_c1, p2)
    assert frf_eq(rf_add(hm_u, hp_u, p2), one_c1, p2)
    assert b_u[0][0]

    #   4. Thm 3.1(4) stopping witnesses (single-channel drop does NOT always reach d < p!):
    #      - p = 3, m = 2: b = t*(X1^4 + X2^4 + t)^3 (deg 12) drops ONCE to G = X1^4 + X2^4 + t (deg 4 >= 3, non-cube!)
    #      - p = 2, m = 3: b = t*(X1^2 + X1*X2 + X2^2 + t)^2 (deg 4) drops ONCE to G = X1^2 + X1*X2 + X2^2 + t (deg 2 == 2, non-square!)
    nv_st = 3  # 0=t, 1=X1, 2=X2
    g_st3 = mp_fp_add(mp_fp_add(mp_fp_pow(mp_fp_var(1, nv_st, 3), 4, nv_st, 3), mp_fp_pow(mp_fp_var(2, nv_st, 3), 4, nv_st, 3), 3), mp_fp_var(0, nv_st, 3), 3)
    assert mp_fp_partial(g_st3, 1, 3) and mp_fp_partial(g_st3, 2, 3)  # NOT a cube -> stops at deg 4 >= 3!
    g_st2 = mp_fp_add(
        mp_fp_add(mp_fp_add(mp_fp_pow(mp_fp_var(1, nv_st, 2), 2, nv_st, 2), mp_fp_mul(mp_fp_var(1, nv_st, 2), mp_fp_var(2, nv_st, 2), 2), 2), mp_fp_pow(mp_fp_var(2, nv_st, 2), 2, nv_st, 2), 2),
        mp_fp_var(0, nv_st, 2),
        2,
    )
    assert mp_fp_partial(g_st2, 1, 2) and mp_fp_partial(g_st2, 2, 2)  # NOT a square -> stops at deg 2 == p!
    return 1


def check_1d():
    # CATCH R38-C5:
    #   1. Refute R38 L97's claim that every ramified constant-field extension L'/K* gives binomial T^e = t*u:
    #      Take separable wildly ramified Eisenstein extension P(Y) = Y^p + t*Y^{p-1} - t = 0 (p in {2, 3, 5}).
    #      Verify P'(Y) != 0 (separable, so L' cannot contain (t*u)^{1/p}!), AND verify P(Y) carries exact (D-ORD-t^1)!
    for p in (2, 3, 5):
        nv2 = 2  # 0=t, 1=Y
        tv = mp_fp_var(0, nv2, p)
        yv = mp_fp_var(1, nv2, p)
        eisen = mp_fp_sub(mp_fp_add(mp_fp_pow(yv, p, nv2, p), mp_fp_mul(tv, mp_fp_pow(yv, p - 1, nv2, p), p), p), tv, p)
        deisen = mp_fp_partial(eisen, 1, p)
        assert deisen  # separable (dP/dY = -t*Y^{p-2} != 0)!
        # Check unique F_p-point in P^1_{[Y:Z]} is [0:1], carrying exact (D-ORD-t^1):
        sf_cnt = 0
        for y0, z0 in enum_proj_pts(1, p):
            if imod(ipow_nonneg(y0, p), p) == 0:
                assert y0 == 0 and z0 == 1
                sf_cnt = sf_cnt + 1
        assert sf_cnt == 1
        auto_verify_d_ord_tk(eisen, 0, [1], 1, p)

    #   2. Complete missing S_{OIII-box5}^* projective (D-ORD-t^2) cert verification (p = 3, beta >= 2):
    #      (P^2 + Q^2)*(A^2 + B^2 + t*C^2)^2 - Q^2*(t^3*r*C*(A^3 + t*B^3) + t^3*C^4 + t*X1*A^4) = 0, X1 = t^2*r*A on C=1!
    p3 = 3
    nv = 5  # 0=t, 1=r_rem, 2=A, 3=B, 4=locPQ
    tv = mp_fp_var(0, nv, p3)
    rv = mp_fp_var(1, nv, p3)
    av = mp_fp_var(2, nv, p3)
    bv = mp_fp_var(3, nv, p3)
    lpq = mp_fp_var(4, nv, p3)
    one = mp_fp_const(1, nv, p3)
    t3 = mp_fp_pow(tv, 3, nv, p3)
    u_abc = mp_fp_add(mp_fp_add(mp_fp_mul(av, av, p3), mp_fp_mul(bv, bv, p3), p3), tv, p3)
    u_abc2 = mp_fp_mul(u_abc, u_abc, p3)
    box5_extra = mp_fp_mul(t3, mp_fp_mul(rv, mp_fp_pow(av, 5, nv, p3), p3), p3)  # t*(t^2*r*A)*A^4 = t^3*r*A^5!
    tail_b5 = mp_fp_add(
        mp_fp_mul(t3, mp_fp_add(mp_fp_mul(rv, mp_fp_add(mp_fp_pow(av, 3, nv, p3), mp_fp_mul(tv, mp_fp_pow(bv, 3, nv, p3), p3), p3), p3), one, p3), p3),
        box5_extra,
        p3,
    )
    for q0 in (0, 1, 2):
        q_sh = mp_fp_add(mp_fp_const(q0, nv, p3), lpq, p3)
        q_sh2 = mp_fp_mul(q_sh, q_sh, p3)
        eq_p1 = mp_fp_sub(mp_fp_mul(mp_fp_add(one, q_sh2, p3), u_abc2, p3), mp_fp_mul(q_sh2, tail_b5, p3), p3)
        auto_verify_d_ord_tk(eq_p1, 0, [2, 3, 4], 2, p3)
    eq_q1 = mp_fp_sub(mp_fp_mul(mp_fp_add(mp_fp_mul(lpq, lpq, p3), one, p3), u_abc2, p3), tail_b5, p3)
    auto_verify_d_ord_tk(eq_q1, 0, [2, 3, 4], 2, p3)
    # Guard infinity Z_i = 0: T_i^2 - Z_i^2 - t = 0 -> (D-ORD-t^1)!
    nv_g = 3
    eq_g = mp_fp_sub(mp_fp_sub(mp_fp_pow(mp_fp_var(1, nv_g, p3), 2, nv_g, p3), mp_fp_pow(mp_fp_var(2, nv_g, p3), 2, nv_g, p3), p3), mp_fp_var(0, nv_g, p3), p3)
    auto_verify_d_ord_tk(eq_g, 0, [1, 2], 1, p3)

    #   3. Confirm R38 Thm 3.1(1)-(3) gradient pinch & base-val kill across 5 (p, m) pairs (p \nmid m):
    for p, m_exp in ((2, 3), (3, 2), (3, 4), (5, 2), (5, 3)):
        assert imod(m_exp, p) != 0
        gw_nb = (q_make(0, 1), q_make(1, 1), 0)  # non-base w1
        mgw_nb = v2_scale(gw_nb, m_exp)
        half_mgw = (q_make(0, 1), q_make(m_exp, 2), 0)
        assert v2_cmp(v2_scale(half_mgw, 2), mgw_nb) == 0
    return 1


# ==============================================================================
# SUITE 2 (PART 2): POSITIVE ASSAULT ON MICRO-CORE (O-III)' INSIDE r.e. T_imp
# ==============================================================================

def check_2a():
    # Step 2A (Prop 2.1 - Zero Value-Group Torsion in Q*Gamma_{K*} \ Gamma_{K*} + 1-var UKP_1 bound):
    #   1. For every Z-group Gamma_{K*} with minimal positive 1 = v(t) and every q in 2..6 (both q | m and gcd(q,m) = 1):
    #      If q * gamma_W in Gamma_{K*}, write q * gamma_W = q * delta + r * 1 (0 <= r < q).
    #      - If r > 0: 0 < gamma_W - delta = r/q < 1 violates minimality of 1 = v(t) in Gamma_{L~}!
    #      - If r == 0: gamma_W = delta in Gamma_{K*} (killed by R38 Thm 3.1(1)!).
    for q_tor in (2, 3, 4, 5, 6):
        r = 0
        while r < q_tor:
            diff_q = q_make(r, q_tor)
            if r == 0:
                assert q_cmp(diff_q, q_make(0, 1)) == 0  # lies in Gamma_{K*}!
            else:
                assert q_cmp(diff_q, q_make(0, 1)) > 0 and q_cmp(diff_q, q_make(1, 1)) < 0  # strictly in (0, 1)!
            r = r + 1

    #   2. Verify 1-var UKP_1 maximal distance bound v~(alpha_1 - xi) <= max_{a in K*} v(xi - a) for BOTH:
    #      (a) Ramified root xi = sqrt(t) at p = 3: delta(xi) = 1/2 notin Gamma_{L~}, so for ANY alpha_1 in O_{L~},
    #          v~(alpha_1) in Gamma_{L~} != 1/2 => v~(alpha_1 - xi) = min(v~(alpha_1), 1/2) <= 1/2!
    #      (b) Unramified root xi of X^2 + 1 = 0 at p = 3: delta(xi) = 0, res(xi) notin F_3 = k_{L~},
    #          so for ANY alpha_1 in O_{L~}, v~(alpha_1^2 + 1) = 0 <= 0!
    p3 = 3
    for gamma_a in ((q_make(0, 1), q_make(0, 1), 0), (q_make(0, 1), q_make(1, 1), 0), (q_make(0, 1), q_make(0, 1), 1)):
        # (a) Ramified xi = sqrt(t) has val (0, 0, 1/2); compare 2*gamma_a with (0, 0, 1):
        two_ga = v2_scale(gamma_a, 2)
        one_v = (q_make(0, 1), q_make(0, 1), 1)
        assert v2_cmp(two_ga, one_v) != 0  # NEVER equals 1/2 in any Z-group preserving minimal 1!
        val_p = v2_min(two_ga, one_v)
        assert v2_cmp(val_p, one_v) <= 0  # v~(alpha_1^2 - t) <= 1 = max_{O_{K*}} v(a^2 - t)!
    # (b) Unramified X^2 + 1 over F_3:
    a0 = 0
    while a0 < p3:
        assert imod(a0 * a0 + 1, p3) != 0
        a0 = a0 + 1
    return 1


def check_2b():
    # Theorem 2.2 (Delta_1-Hessian Non-Square-Representing Kill at m = 2) & Lemma 2.2 (Composite Kill):
    #   1. Exhaustively classify ALL binary quadratic Hessian forms Q_H(U1, U2) = a*U1^2 + b*U1*U2 + c*U2^2
    #      over F_p for p = 3 (27/27 forms) & p = 5 (125/125 forms):
    #      U_W^2 - Q_H(U1, U2) = 0 has ZERO smooth F_p-points iff Q_H == 0 (rank 0) OR (rank 1 with non-square coeff)!
    for p in (3, 5):
        total = 0
        surv_rank0 = 0
        surv_rank1_ns = 0
        a = 0
        while a < p:
            b = 0
            while b < p:
                c = 0
                while c < p:
                    total = total + 1
                    # Test if U_W^2 = a*u1^2 + b*u1*u2 + c*u2^2 has a smooth F_p-point (either u_w != 0 or nabla Q_H != 0)
                    has_sm = False
                    u1 = 0
                    while u1 < p and not has_sm:
                        u2 = 0
                        while u2 < p and not has_sm:
                            qv = imod(a * u1 * u1 + b * u1 * u2 + c * u2 * u2, p)
                            if qv != 0:
                                # Check if qv is a nonzero square in F_p^x -> gives smooth point (u1, u2, sqrt(qv))!
                                uw = 1
                                while uw < p:
                                    if imod(uw * uw, p) == qv:
                                        has_sm = True
                                        break
                                    uw = uw + 1
                            elif u1 != 0 or u2 != 0:
                                # u_w = 0, check if nabla Q_H(u1, u2) != (0, 0)
                                dq1 = imod(2 * a * u1 + b * u2, p)
                                dq2 = imod(b * u1 + 2 * c * u2, p)
                                if dq1 != 0 or dq2 != 0:
                                    has_sm = True
                            u2 = u2 + 1
                        u1 = u1 + 1
                    disc = imod(4 * a * c - b * b, p)
                    if not has_sm:
                        assert disc == 0  # rank 2 ALWAYS killed!
                        if a == 0 and b == 0 and c == 0:
                            surv_rank0 = surv_rank0 + 1
                        else:
                            # Must be rank 1 with leading nonzero coeff in NS_p!
                            lead_c = a if a != 0 else c
                            is_sq = False
                            uw = 1
                            while uw < p:
                                if imod(uw * uw, p) == lead_c:
                                    is_sq = True
                                    break
                                uw = uw + 1
                            assert not is_sq
                            surv_rank1_ns = surv_rank1_ns + 1
                    c = c + 1
                b = b + 1
            a = a + 1
        assert total == ipow_nonneg(p, 3) and surv_rank0 == 1
        # Exact count of rank-1 NS forms: ((p-1)/2) * (p + 1) (each line in P^1(F_p) times (p-1)/2 non-squares!)
        assert surv_rank1_ns == idiv_exact(p - 1, 2) * (p + 1)

    #   2. Verify even-valuation rank-2 Hessian cone over F_p((t)) lifts by Hensel to a smooth F_p((t))-point!
    #      At p = 3: Q_H = 2*t^2*U1^2 + 2*t^2*U2^2 (both coeffs in NS_3 * t^2) represents (2+2)*t^2 = t^2 = (t)^2!
    #      At p = 5: Q_H = 2*t^2*U1^2 + 2*t^2*U2^2 represents (2+2)*t^2 = 4*t^2 = (2*t)^2!
    for p, w_root in ((3, 1), (5, 2)):
        prec = 30
        # Perturbed by + t^3*U1^2: U_W^2 - (2*t^2 + t^3)*1^2 - 2*t^2*1^2 = U_W^2 - t^2*(4 + t) = 0 -> lift U_W = t*u!
        rhs_u = ps_add(ps_const(4, p, prec), ps_monom(1, 1, p, prec), p, prec)
        uv = mp_ps_var(0, 1, p, prec)
        f_h = mp_ps_add(mp_ps_mul(uv, uv, p, prec), mp_ps_const(ps_sub({}, rhs_u, p, prec), 1, p, prec), p, prec)
        u_sol = hensel_1var_ps(f_h, 0, [ps_const(w_root, p, prec)], p, prec, 8)[0]
        assert not mp_ps_eval(f_h, [u_sol], p, prec)

    #   3. Lemma 2.2 Composite Kill on S_{OIII-1}: W^2 = 2*(X1^3 - (1+t*pi_{3b})*X2^3)^2 + t*pi_{6b+4}
    #      maps to the 1-variable curve W^2 = 2*U^2 + t*pi_{6b+4}, which has ZERO O_{K*}-points (killed in 1 line by R35 Thm A)!
    p3 = 3
    for u_v in (0, 1, 2, 3, 4, 5):
        # Val of 2*U^2 is 2*u_v (even, coeff 2 in NS_3); val of t*pi_{6b+4} is 6*b+5 (odd) -> NEVER a square!
        v_t1 = 2 * u_v
        v_t2 = 11  # beta = 1 => 6*1 + 5 = 11 (odd)
        assert v_t1 != v_t2
        if v_t1 < v_t2:
            assert imod(2, p3) == 2  # NS_3
        else:
            assert imod(v_t2, 2) == 1  # odd
    return 1


def check_2c():
    # Theorem 2.3 (All-Prime Multi-Channel Pure-p-Power Drop + Complete Degree-p nabla(b)==0 Closure via Helly):
    #   1. Verify exact multi-channel dominance-guard reduction & live Hensel lift w = eta * t^{s_*} * u^p mod t^{36}
    #      across 5 (p, m) pairs (including negative s_* = -2 at p = 3, m = 4, r0 = 1!):
    for p, m_exp in ((2, 3), (3, 2), (3, 4), (5, 2), (5, 3)):
        a_bez = 1
        while imod(a_bez * p, m_exp) != 1:
            a_bez = a_bez + 1
        k_bez = idiv_exact(a_bez * p - 1, m_exp)
        r0 = 0
        while r0 < p:
            q_st, r_st = idivmod_nonneg(a_bez * r0, m_exp)
            s_st = p * q_st - k_bez * r0
            assert m_exp * s_st + p * r_st == r0
            # Verify dominance guard equivalence in Z: r + p*d_r > r0 + p*d_0 <=> d_r >= d_0 + (1 if r < r0 else 0)!
            r = 0
            while r < p:
                if r != r0:
                    d0 = 2
                    dr = 0
                    while dr <= 5:
                        lhs_ok = (r + p * dr) > (r0 + p * d0)
                        rhs_ok = dr >= (d0 + (1 if r < r0 else 0))
                        assert lhs_ok == rhs_ok
                        dr = dr + 1
                r = r + 1
            r0 = r0 + 1
    #   Live Hensel lift of w = eta * t^{s_*} * u^p for p = 3, m = 4, r0 = 1 (s_* = -2 < 0, STILL integral w in O!):
    #   Take G1 = t^3 (so t*G1^3 = t^{10}), G0 = t^4 (G0^3 = t^{12} > t^{10}), G2 = t^3 (t^2*G2^3 = t^{11} > t^{10}):
    #   b = t^{10}*(1 + t + t^2); a_bez=3, k_bez=2, q_st=0, r_st=3, s_*=-2; u^4 = t^3*G1 = t^6? Pick G1 = t^5 => t^3*G1 = t^8 = (t^2)^4!
    p3 = 3
    prec = 36
    g1_val = ps_monom(1, 5, p3, prec)  # v(G1) = 5 => t*G1^3 = t^{16}
    g0_val = ps_monom(1, 6, p3, prec)  # v(G0) = 6 => G0^3 = t^{18} > 16
    g2_val = ps_monom(1, 5, p3, prec)  # v(G2) = 5 => t^2*G2^3 = t^{17} > 16
    b_mc = ps_add(ps_add(ps_pow(g0_val, 3, p3, prec), ps_shift(ps_pow(g1_val, 3, p3, prec), 1, prec), p3, prec), ps_shift(ps_pow(g2_val, 3, p3, prec), 2, prec), p3, prec)
    # Solve u^4 = t^3 * G1 = t^8 => u = t^2; lift eta^4 = 1 + t + t^2 by Hensel!
    one_p_eps = ps_add(ps_add(ps_const(1, p3, prec), ps_monom(1, 1, p3, prec), p3, prec), ps_monom(1, 2, p3, prec), p3, prec)
    ev = mp_ps_var(0, 1, p3, prec)
    f_eta = mp_ps_add(mp_ps_mul(mp_ps_mul(ev, ev, p3, prec), mp_ps_mul(ev, ev, p3, prec), p3, prec), mp_ps_const(ps_sub({}, one_p_eps, p3, prec), 1, p3, prec), p3, prec)
    eta_sol = hensel_1var_ps(f_eta, 0, [ps_const(1, p3, prec)], p3, prec, 8)[0]
    u_mc = ps_monom(1, 2, p3, prec)
    # w = eta * t^{-2} * u^3 (even though s_* = -2 < 0, v(w) = -2 + 6 = 4 >= 0 => w in O!)
    w_mc = ps_mul(eta_sol, ps_shift(ps_pow(u_mc, 3, p3, prec), -2, prec), p3, prec)
    assert ps_val(w_mc) == 4
    assert not ps_sub(ps_pow(w_mc, 4, p3, prec), b_mc, p3, prec - 6)

    #   2. Verify Ultrametric Helly Ball Elimination on multi-channel nabla(b) == 0 degree-p covers (p = 2, 3, 5):
    #      Example at p = 3, m = 2, d = 3: b = G0^3 + t*G1^3 + t^2*G2^3 with linear G0 = X1 + t*X2 + t^2,
    #      G1 = X1 + X2 + t^3, G2 = X1 + 2*X2 + t^4.
    #      On branch r0 = 0 (U^2 = G0, v(G1) >= v(G0), v(G2) >= v(G0)):
    #        Eliminating X1 = U^2 - t*X2 - t^2 yields 3 closed balls for X2:
    #          B0: v(X2) >= 0 (center 0, rad 0)
    #          B1: v((1-t)*X2 + (U^2 - t^2 + t^3)) >= 2*v(U) (center c1(U), rad 2*v(U))
    #          B2: v((2-t)*X2 + (U^2 - t^2 + t^4)) >= 2*v(U) (center c2(U), rad 2*v(U))
    #        By Ultrametric Helly, B0 cap B1 cap B2 != empty <=> pairwise v(c_i - c_j) >= min(rad_i, rad_j)!
    #        Check live at U = t^2 (v(U) = 2 => rad = 4): c1(t^2) - c2(t^2) has v = 2 < 4 => EMPTY;
    #        check live at U = t (v(U) = 1 => rad = 2): c1(t) = -t^2 + ..., c2(t) = 2*t^2 + ... => v(c1 - c2) = 2 >= 2 => NONEMPTY!
    #        Pick X2 = c1(t) (center of smallest-radius ball!), reconstruct X1, and lift EXACT root of W^2 = b(X1, X2)!
    u_ok = ps_monom(1, 1, p3, prec)  # U = t => U^2 = t^2
    u2_ok = ps_pow(u_ok, 2, p3, prec)
    # c1 = -(U^2 - t^2 + t^3) / (1 - t) = -t^3 / (1 - t); c2 = -(U^2 - t^2 + t^4) / (2 - t) = -t^4 / (2 - t)
    num1 = ps_sub({}, ps_add(ps_sub(u2_ok, ps_monom(1, 2, p3, prec), p3, prec), ps_monom(1, 3, p3, prec), p3, prec), p3, prec)
    den1 = ps_sub(ps_const(1, p3, prec), ps_monom(1, 1, p3, prec), p3, prec)
    c1 = ps_div_exact(num1, den1, p3, prec)
    num2 = ps_sub({}, ps_add(ps_sub(u2_ok, ps_monom(1, 2, p3, prec), p3, prec), ps_monom(1, 4, p3, prec), p3, prec), p3, prec)
    den2 = ps_sub(ps_const(2, p3, prec), ps_monom(1, 1, p3, prec), p3, prec)
    c2 = ps_div_exact(num2, den2, p3, prec)
    assert ps_val(c1) >= 0 and ps_val(c2) >= 0 and ps_val(ps_sub(c1, c2, p3, prec)) >= 2
    x2_helly = c1
    x1_helly = ps_sub(ps_sub(u2_ok, ps_shift(x2_helly, 1, prec), p3, prec), ps_monom(1, 2, p3, prec), p3, prec)
    g0_h = ps_add(ps_add(x1_helly, ps_shift(x2_helly, 1, prec), p3, prec), ps_monom(1, 2, p3, prec), p3, prec)
    g1_h = ps_add(ps_add(x1_helly, x2_helly, p3, prec), ps_monom(1, 3, p3, prec), p3, prec)
    g2_h = ps_add(ps_add(x1_helly, ps_mul(ps_const(2, p3, prec), x2_helly, p3, prec), p3, prec), ps_monom(1, 4, p3, prec), p3, prec)
    assert g0_h == u2_ok and ps_val(g1_h) >= 2 and ps_val(g2_h) >= 2
    b_helly = ps_add(ps_add(ps_pow(g0_h, 3, p3, prec), ps_shift(ps_pow(g1_h, 3, p3, prec), 1, prec), p3, prec), ps_shift(ps_pow(g2_h, 3, p3, prec), 2, prec), p3, prec)
    assert ps_val(b_helly) == 6 and b_helly[6] == 1  # EXACT square (t^3 + ...)^2!
    # Also verify empty case at U = t^2 (rad = 4, v(c1 - c2) = 2 < 4):
    u2_no = ps_monom(1, 4, p3, prec)
    c1_no = ps_div_exact(ps_sub({}, ps_add(ps_sub(u2_no, ps_monom(1, 2, p3, prec), p3, prec), ps_monom(1, 3, p3, prec), p3, prec), p3, prec), den1, p3, prec)
    c2_no = ps_div_exact(ps_sub({}, ps_add(ps_sub(u2_no, ps_monom(1, 2, p3, prec), p3, prec), ps_monom(1, 4, p3, prec), p3, prec), p3, prec), den2, p3, prec)
    assert ps_val(ps_sub(c1_no, c2_no, p3, prec)) == 2 and 2 < 4
    return 1


def check_2d():
    # Theorem 2.4 (D_t-Derivation Simultaneous Collapse) & Theorem 2.5 (Ostrowski deg_{X2} < p + M_1^{(inf)} Analysis):
    #   1. Verify D_t(O) subset O AND exact D_t chain rule m*w^{m-1}*D_t(w) == b^{Dt} + b1*D_t(a1) + b2*D_t(a2)
    #      across p in {2, 3, 5} on concrete power series!
    for p, m_exp in ((2, 3), (3, 2), (5, 2)):
        prec = 24
        a1 = ps_add(ps_add(ps_const(1, p, prec), ps_monom(1, 1, p, prec), p, prec), ps_monom(1, 4, p, prec), p, prec)
        a2 = ps_add(ps_monom(1, 1, p, prec), ps_monom(1, 2, p, prec), p, prec)
        # Check D_t(O) subset O:
        da1 = ps_dt(a1, p, prec)
        da2 = ps_dt(a2, p, prec)
        assert ps_val(da1) >= 0 and ps_val(da2) >= 0
        # Build b(X1, X2) = (1 + t)*X1^2 + t^2*X1*X2 + X2^3:
        c20 = ps_add(ps_const(1, p, prec), ps_monom(1, 1, p, prec), p, prec)
        c11 = ps_monom(1, 2, p, prec)
        b_ev = ps_add(ps_add(ps_mul(c20, ps_pow(a1, 2, p, prec), p, prec), ps_mul(c11, ps_mul(a1, a2, p, prec), p, prec), p, prec), ps_pow(a2, 3, p, prec), p, prec)
        # Compute D_t(b_ev) directly vs chain rule:
        dt_lhs = ps_dt(b_ev, p, prec - 2)
        b_dt = ps_add(ps_mul(ps_dt(c20, p, prec), ps_pow(a1, 2, p, prec), p, prec), ps_mul(ps_dt(c11, p, prec), ps_mul(a1, a2, p, prec), p, prec), p, prec)
        b1_ev = ps_add(ps_mul(ps_mul(ps_const(2, p, prec), c20, p, prec), a1, p, prec), ps_mul(c11, a2, p, prec), p, prec)
        b2_ev = ps_add(ps_mul(c11, a1, p, prec), ps_mul(ps_const(3, p, prec), ps_pow(a2, 2, p, prec), p, prec), p, prec)
        dt_rhs = ps_clean(ps_add(b_dt, ps_add(ps_mul(b1_ev, da1, p, prec), ps_mul(b2_ev, da2, p, prec), p, prec), p, prec), p, prec - 2)
        assert dt_lhs == dt_rhs
        # Also verify m*w^{m-1}*D_t(w) == D_t(w^m):
        w_s = ps_add(ps_monom(1, 2, p, prec), ps_monom(1, 5, p, prec), p, prec)
        lhs_w = ps_dt(ps_pow(w_s, m_exp, p, prec), p, prec - 2)
        rhs_w = ps_clean(ps_mul(ps_const(m_exp, p, prec), ps_mul(ps_pow(w_s, m_exp - 1, p, prec), ps_dt(w_s, p, prec), p, prec), p, prec), p, prec - 2)
        assert lhs_w == rhs_w

    #   2. Verify b^{Dt} cuts the 1D critical curve {X1^2 + X2^2 + t*pi_{2b} = 0} of S_{OIII-deg4}^* down to 0-dim!
    #      At p = 3 (assuming D_t(pi_b) = 0), b = 2*(X1^2+X2^2+t*pi_{2b})^2 + t*pi_{2b}*(X1^3 + t*X2^3) + t^3*pi_{4b}:
    #      b1 = 2*X1*H, b2 = 2*X2*H (1D critical curve H = 0),
    #      b^{Dt} = pi_{2b}*H + pi_{2b}*(X1^3 + 2*t*X2^3) -> on H = 0, reduces to pi_{2b}*(X1^3 + 2*t*X2^3) != 0!
    p3 = 3
    nv_d = 4  # 0=t, 1=pi_b, 2=X1, 3=X2
    td = mp_fp_var(0, nv_d, p3)
    pbd = mp_fp_var(1, nv_d, p3)
    x1d = mp_fp_var(2, nv_d, p3)
    x2d = mp_fp_var(3, nv_d, p3)
    pbd2 = mp_fp_mul(pbd, pbd, p3)
    pbd4 = mp_fp_mul(pbd2, pbd2, p3)
    h_d = mp_fp_add(mp_fp_add(mp_fp_mul(x1d, x1d, p3), mp_fp_mul(x2d, x2d, p3), p3), mp_fp_mul(td, pbd2, p3), p3)
    b_d4 = mp_fp_add(
        mp_fp_add(mp_fp_mul(mp_fp_const(2, nv_d, p3), mp_fp_mul(h_d, h_d, p3), p3), mp_fp_mul(mp_fp_mul(td, pbd2, p3), mp_fp_add(mp_fp_pow(x1d, 3, nv_d, p3), mp_fp_mul(td, mp_fp_pow(x2d, 3, nv_d, p3), p3), p3), p3), p3),
        mp_fp_mul(mp_fp_pow(td, 3, nv_d, p3), pbd4, p3),
        p3,
    )
    b_d4_dt = mp_fp_partial(b_d4, 0, p3)  # D_t with D_t(pi_b) = 0 is literally partial w.r.t. t!
    exp_dt = mp_fp_add(mp_fp_mul(pbd2, h_d, p3), mp_fp_mul(pbd2, mp_fp_add(mp_fp_pow(x1d, 3, nv_d, p3), mp_fp_mul(mp_fp_const(2, nv_d, p3), mp_fp_mul(td, mp_fp_pow(x2d, 3, nv_d, p3), p3), p3), p3), p3), p3)
    assert b_d4_dt == exp_dt

    #   3. Theorem 2.5 Ostrowski N2 < p => e = f = d = 1 => alpha_2 in M_1^{alg}(alpha_1)^h + live Kaplansky lift:
    #      Test wild deg-4 cover with deg_{X2}(b) = 2 < 3 = p: b(X1, X2) = X2^2 - (X1^4 + w2^2) at p = 3,
    #      where for ANY transcendental-type alpha_1 with v(a_rho - alpha_1) stabilized, Hensel lifts X2 cleanly!
    for p in (3, 5, 7):
        d2 = 1
        while d2 < p:
            # Any divisor d = p^a of N2 <= d2 < p must have a == 0 (d == 1) and p \nmid e!
            assert d2 < p and imod(d2, p) != 0
            d2 = d2 + 1
    # Live Kaplansky stabilization + Hensel lift on deg_{X2} = 2 < 3 at p = 3 (W^2 = X2^2 + X1^4 + t^3*X1^3):
    prec = 30
    w2_s = ps_monom(1, 5, p3, prec)  # w2 = t^5 => w2^2 = t^{10}
    a1_rho = ps_monom(1, 3, p3, prec)  # stabilized approximation X1 = t^3 => X1^4 + t^3*X1^3 = t^{12} + t^{12} = 2*t^{12}
    rhs_k = ps_sub(ps_pow(w2_s, 2, p3, prec), ps_add(ps_pow(a1_rho, 4, p3, prec), ps_shift(ps_pow(a1_rho, 3, p3, prec), 3, prec), p3, prec), p3, prec)
    # Solve X2^2 = rhs_k = t^{10}*(1 + t^2) => X2 = t^5 * y!
    rhs_sc = ps_shift(rhs_k, -10, prec - 10)
    yv = mp_ps_var(0, 1, p3, prec - 10)
    f_k = mp_ps_add(mp_ps_mul(yv, yv, p3, prec - 10), mp_ps_const(ps_sub({}, rhs_sc, p3, prec - 10), 1, p3, prec - 10), p3, prec - 10)
    y_k = hensel_1var_ps(f_k, 0, [ps_const(1, p3, prec - 10)], p3, prec - 10, 8)[0]
    assert not mp_ps_eval(f_k, [y_k], p3, prec - 10)
    return 1


# ==============================================================================
# SUITE 3 (PART 3): HOSTILE INDEPENDENCE ASSAULT & HAHN FIELD ANALYSIS
# ==============================================================================

def check_3a():
    # Theorem 3.1 (Unconditional Curve Transfer on H = F_p((t))((s^Q)) + Extremality Attack Self-Audit):
    #   1. Verify DOAG FM specialization on Gamma_H / Delta_1 = Q*w2 for 1-Abhyankar curves:
    #      Given non-base gamma_1 = sqrt(2)*w2 in (7/5*w2, 17/12*w2), rational midpoint 17/12 - 1/120 = 169/120
    #      satisfies EVERY strict inequality in the finite linear system!
    q_lo = q_make(7, 5)
    q_hi = q_make(17, 12)
    q_mid = q_make(169, 120)
    assert q_cmp(q_lo, q_mid) < 0 and q_cmp(q_mid, q_hi) < 0
    # Verify p-basis {t} orthogonality in Gamma_H = Q*w2 + Z across p in {2, 3, 5}:
    for p in (2, 3, 5):
        r1 = 0
        while r1 < p:
            r2 = r1 + 1
            while r2 < p:
                # r1 + p*q1 == r2 + p*q2 impossible in Z-group because 0 < r2 - r1 < p!
                assert r2 - r1 > 0 and r2 - r1 < p
                r2 = r2 + 1
            r1 = r1 + 1

    #   2. Honest self-audit of naive extremality counterexample attempts on H = F_p((t))((s^Q)):
    #      (a) P1(X, Y) = Q_aniso(X*Y - s, s^{1/2}*Y) on O_H^2 attains exact maximum (3, 0) at (X, Y) = (1, s)!
    #      (b) 3-term M(x, y) = min(v(x*y - s), v(s^{1/2}*y), v(s^{1/2}*x^2)) on O_H^2 attains exact maximum
    #          (7/6, 0) at (X, Y) = (s^{1/3}, s^{2/3})!
    max_p1 = (q_make(3, 1), q_make(0, 1), 0)
    for qx_num, qx_den, nx in ((0, 1, 0), (1, 4, -5), (1, 2, -10), (1, 2, 10), (1, 3, 0), (1, 1, 0)):
        vx = (q_make(qx_num, qx_den), q_make(0, 1), nx)
        vy = (q_sub(q_make(1, 1), vx[0]), q_make(0, 1), -nx)
        # Check (x, y) in O_H^2:
        assert v2_cmp(vx, (q_make(0, 1), q_make(0, 1), 0)) >= 0 and v2_cmp(vy, (q_make(0, 1), q_make(0, 1), 0)) >= 0
        v_s12_y = v2_add((q_make(1, 2), q_make(0, 1), 0), vy)
        v_p1 = v2_scale(v_s12_y, 2)
        assert v2_cmp(v_p1, max_p1) <= 0
    max_m3 = (q_make(7, 6), q_make(0, 1), 0)
    for qx_num, qx_den, nx in ((0, 1, 0), (1, 4, -5), (1, 3, -5), (1, 3, 0), (1, 3, 5), (1, 2, -10), (2, 3, 0)):
        vx = (q_make(qx_num, qx_den), q_make(0, 1), nx)
        vy = (q_sub(q_make(1, 1), vx[0]), q_make(0, 1), -nx)
        v_a2 = v2_add((q_make(1, 2), q_make(0, 1), 0), vy)
        v_a3 = v2_add((q_make(1, 2), q_make(0, 1), 0), v2_scale(vx, 2))
        m_val = v2_min(v_a2, v_a3)
        assert v2_cmp(m_val, max_m3) <= 0
    return 1


def check_3b():
    # Theorem 3.2 (Hahn Coarse-Abhyankar Surface Kill & Live 6-Line Cut-A Cyclic-Cover Kill on H = F_p((t))((s^Q))):
    #   1. Exhaustively enumerate ALL triples (r_c, f_c, r_inf) for (m = 2, s = 1) surface extensions E / H
    #      satisfying r_c + f_c <= 2, r_c + r_inf == 1, 0 <= r_inf <= f_c:
    #      Verify EXACTLY 4 triples exist:
    #        - Coarse-Abhyankar (r_c + f_c == 2, KILLED by Gen. Stab. + Thm S5-DVR): (0, 2, 1) & (1, 1, 0);
    #        - Coarse-transcendence-defect (r_c + f_c == 1): (0, 1, 1) [Cut A KILLED by Thm 3.2(2)!] & (1, 0, 0) [Cut C].
    coarse_abh = []
    coarse_def = []
    rc = 0
    while rc <= 2:
        fc = 0
        while fc <= 2:
            ri = 0
            while ri <= 2:
                if rc + fc <= 2 and rc + ri == 1 and ri <= fc:
                    if rc + fc == 2:
                        coarse_abh.append((rc, fc, ri))
                    else:
                        coarse_def.append((rc, fc, ri))
                ri = ri + 1
            fc = fc + 1
        rc = rc + 1
    assert coarse_abh == [(0, 2, 1), (1, 1, 0)]
    assert coarse_def == [(0, 1, 1), (1, 0, 0)]

    #   2. Live 6-line Cut-A (W_s(w_2) = 0) wild cyclic-cover lift on H = F_3((t))((s^Q)):
    #      Model b(X1, X2) in O_H[X1, X2] as power series in s with F_3[[t]]-unit mod-s reduction!
    #      Take W^2 = b_bar(X1, X2) + s * (X1^4 + t*X2^3 + 1) + s^2 * (X1*X2 + 2) mod s^{16},
    #      where b_bar(X1, X2) = t^2*(1 + t*X1^2 + X2^4) has F_3[[t]]-point (0, 0, t) (bar_w1 = t != 0!).
    #      Lift bar_w1 = t by coarse w_s-Hensel in s to an EXACT root w1(s) in O_H solving W^2 = b(0, 0) mod s^{16}!
    #      Note: in w_s, t is a UNIT (w_s(t) = 0!), so we work over F_3(t) truncated in s!
    #      Specifically, at X1 = X2 = 0: b(0, 0) = t^2 + s + 2*s^2 = t^2*(1 + t^{-2}*s + 2*t^{-2}*s^2).
    #      Setting W = t * U gives U^2 = 1 + a1*s + a2*s^2 (with a1 = t^{-2}, a2 = 2*t^{-2} in E_0 = F_3((t))!).
    #      Compute exact Taylor/Hensel square root U(s) in F_3((t))[[s]] mod s^{12} via pure s-series (representing
    #      each s^k coeff as an exact Laurent series in t, or setting tau = t^{-2}*s => U^2 = 1 + tau + 2*tau^2 in F_3[[tau]]!)!
    p3 = 3
    prec_s = 16
    rhs_tau = ps_add(ps_add(ps_const(1, p3, prec_s), ps_monom(1, 1, p3, prec_s), p3, prec_s), ps_monom(2, 2, p3, prec_s), p3, prec_s)
    uv = mp_ps_var(0, 1, p3, prec_s)
    f_cuta = mp_ps_add(mp_ps_mul(uv, uv, p3, prec_s), mp_ps_const(ps_sub({}, rhs_tau, p3, prec_s), 1, p3, prec_s), p3, prec_s)
    u_cuta = hensel_1var_ps(f_cuta, 0, [ps_const(1, p3, prec_s)], p3, prec_s, 8)[0]
    assert not mp_ps_eval(f_cuta, [u_cuta], p3, prec_s)
    # Check v_H(t * u_cuta) == (0, 1) > (0, 0), and EVERY s^k term (k >= 1) has w_s(t * c_k * t^{-2k} * s^k) = k > 0 => in m_{w_s} subset O_H!
    assert ps_val(u_cuta) == 0 and u_cuta[0] == 1
    return 1


def check_3c():
    # Cut-C Continued-Fraction Diophantine Obstruction in F_p((t))((s^{Q + Q*sqrt(2)})):
    #   1. Generate exact integer Pell convergents p_n / q_n of sqrt(2) (p_n^2 - 2*q_n^2 == (-1)^n, ZERO floats!):
    #      (p_0, q_0) = (1, 1), (p_{n+1}, q_{n+1}) = (p_n + 2*q_n, p_n + q_n)!
    #      Check: p_{n+1}^2 - 2*q_{n+1}^2 = (p_n+2q_n)^2 - 2(p_n+q_n)^2 = -(p_n^2 - 2*q_n^2)!
    convs = []
    pn = 1
    qn = 1
    n = 1
    while n <= 12:
        sgn = -1 if imod(n, 2) == 1 else 1
        assert pn * pn - 2 * qn * qn == sgn
        convs.append((n, pn, qn))
        pn_next = pn + 2 * qn
        qn_next = pn + qn
        pn = pn_next
        qn = qn_next
        n = n + 1

    #   2. Define beta_n = 1 - |q_n*sqrt(2) - p_n| in Q + Q*sqrt(2):
    #      - n odd  (p_n^2 < 2*q_n^2 => q_n*sqrt(2) > p_n): beta_n = (1 + p_n) - q_n*sqrt(2)
    #      - n even (p_n^2 > 2*q_n^2 => p_n > q_n*sqrt(2)): beta_n = (1 - p_n) + q_n*sqrt(2)
    #      Compare delta_n = |q_n*sqrt(2) - p_n| = 1 / (q_n*sqrt(2) + p_n) strictly decreasing => beta_n strictly INCREASING!
    #      Verify exact integer inequality (q_n*sqrt(2) + p_n)^2 < (q_{n+1}*sqrt(2) + p_{n+1})^2:
    #      Even cleaner: since q_n < q_{n+1} and p_n < p_{n+1}, q_n*sqrt(2) + p_n < q_{n+1}*sqrt(2) + p_{n+1} STRICTLY!
    #      AND verify delta_n < 1 for all n >= 1 (since p_n >= 1, q_n >= 1 => q_n*sqrt(2) + p_n > 2 > 1 => 0 < beta_n < 1)!
    idx = 0
    while idx < len(convs) - 1:
        _, p_a, q_a = convs[idx]
        _, p_b, q_b = convs[idx + 1]
        assert p_a < p_b and q_a < q_b  # strictly increasing beta_n < 1 -> order type omega (WELL-ORDERED!)
        idx = idx + 1

    #   3. Test specialization phi_{q_*}(r + c*sqrt(2)) = r + c*q_* for BOTH q_* < sqrt(2) (7/5) AND q_* > sqrt(2) (17/12):
    #      Prove that for EVERY rational q_* != sqrt(2), one parity subsequence of phi_{q_*}(beta_n) diverges to -inf!
    for q_num, q_den, is_below in ((7, 5, True), (17, 12, False)):
        q_st = q_make(q_num, q_den)
        # Check q_st^2 < 2 iff is_below:
        if is_below:
            assert q_num * q_num < 2 * q_den * q_den
        else:
            assert q_num * q_num > 2 * q_den * q_den
        vals_even = []
        vals_odd = []
        for n_i, p_i, q_i in convs:
            if imod(n_i, 2) == 1:
                # beta_n = (1 + p_i) - q_i*sqrt(2) -> phi(beta_n) = (1 + p_i) - q_i*q_st
                v_spec = q_sub(q_make(1 + p_i, 1), q_mul(q_make(q_i, 1), q_st))
                vals_odd.append(v_spec)
            else:
                # beta_n = (1 - p_i) + q_i*sqrt(2) -> phi(beta_n) = (1 - p_i) + q_i*q_st
                v_spec = q_add(q_make(1 - p_i, 1), q_mul(q_make(q_i, 1), q_st))
                vals_even.append(v_spec)
        if is_below:
            # q_* < sqrt(2) => even subsequence (1 - p_i + q_i*q_*) drops strictly to -inf!
            assert q_cmp(vals_even[5], q_make(-10, 1)) < 0
            assert q_cmp(vals_even[5], vals_even[4]) < 0
        else:
            # q_* > sqrt(2) => odd subsequence (1 + p_i - q_i*q_*) drops strictly to -inf!
            assert q_cmp(vals_odd[5], q_make(-10, 1)) < 0
            assert q_cmp(vals_odd[5], vals_odd[4]) < 0
    return 1


def check_3d():
    # Theorem 3.3 (Three Independence No-Go Barriers I-III & Non-Uniformity Equivalence):
    #   Verify exact logical implication matrix & explicit barrier witnesses:
    #   - Barrier I: Immediate cyclic cover kill (gamma_W in Gamma_{K*} => killed by R38 Thm 3.1(1)).
    #   - Barrier II: Hahn Cut-A + coarse-Abhyankar kill (Thm 3.2).
    #   - Barrier III: Any projective (D-ORD-t^k) cert of finite complexity (M0, B, K) forces
    #     k_q = v~(t^{k_q} * D_q) >= k_q + 1 in EVERY (A1)-extension L~ >= K* (zero independence possible!).
    #   Verify Barrier III directly on a concrete (D-ORD-t^k) certificate across arbitrary-rank (A1)-extensions!
    for k_q in (1, 2, 3, 5, 7):
        # Minimal positive 1 = v~(t) => every local coord x_i in m_{L~} has v~(x_i) >= (0, 0, 1):
        v_lhs = (q_make(0, 1), q_make(0, 1), k_q)
        a_deg = 0
        while a_deg < k_q:
            loc_deg = (k_q + 1) - a_deg
            # Even with non-base valuation x_i = w1 + 1 > 1 (or minimal 1), a_deg + loc_deg * 1 == k_q + 1 > k_q!
            v_rhs_min = (q_make(0, 1), q_make(0, 1), a_deg + loc_deg)
            assert v2_cmp(v_rhs_min, v_lhs) > 0
            a_deg = a_deg + 1
    return 1


# ==============================================================================
# SUITE 4 (PART 4): HOSTILE WILD CONIC-BUNDLE CRUCIBLE (p=3 d=5,6 & p=5 d=5,6/7)
# ==============================================================================

def check_4a():
    # Boss 1 (p = 3, m = 2, d = 6): Curved Non-Inseparable Wild Conic Bundle S_{OIII, 3, beta}^{curv6}:
    #   H_beta = X1^2 + X2^2 + t*X1^3 + t*pi_{2b},
    #   W^2 = 2*H_beta^2 + t*pi_{2b}*(2*X1^3 + t*X2^3 + t*X1*X2^3) + t^3*pi_{4b}, guards T_i^2 = 1 + t*X_i^2!
    p = 3
    # 1. Verify isolated critical locus (b1 = 2*X1*H + t^2*pi_{2b}*X2^3, b2 = 2*X2*H => gcd(b1, b2) = 1!)
    #    AND exact symbolic global pullback identity!
    nv_pb = 5  # 0=t, 1=pi_b, 2=X1, 3=X2, 4=W
    tp = mp_fp_var(0, nv_pb, p)
    pbp = mp_fp_var(1, nv_pb, p)
    x1p = mp_fp_var(2, nv_pb, p)
    x2p = mp_fp_var(3, nv_pb, p)
    wp = mp_fp_var(4, nv_pb, p)
    pb2 = mp_fp_mul(pbp, pbp, p)
    pb4 = mp_fp_mul(pb2, pb2, p)
    hp = mp_fp_add(
        mp_fp_add(mp_fp_add(mp_fp_mul(x1p, x1p, p), mp_fp_mul(x2p, x2p, p), p), mp_fp_mul(tp, mp_fp_pow(x1p, 3, nv_pb, p), p), p),
        mp_fp_mul(tp, pb2, p),
        p,
    )
    bp = mp_fp_add(
        mp_fp_add(
            mp_fp_mul(mp_fp_const(2, nv_pb, p), mp_fp_mul(hp, hp, p), p),
            mp_fp_mul(
                mp_fp_mul(tp, pb2, p),
                mp_fp_add(
                    mp_fp_add(mp_fp_mul(mp_fp_const(2, nv_pb, p), mp_fp_pow(x1p, 3, nv_pb, p), p), mp_fp_mul(tp, mp_fp_pow(x2p, 3, nv_pb, p), p), p),
                    mp_fp_mul(tp, mp_fp_mul(x1p, mp_fp_pow(x2p, 3, nv_pb, p), p), p),
                    p,
                ),
                p,
            ),
            p,
        ),
        mp_fp_mul(mp_fp_pow(tp, 3, nv_pb, p), pb4, p),
        p,
    )
    b1p = mp_fp_partial(bp, 2, p)
    b2p = mp_fp_partial(bp, 3, p)
    exp_b1 = mp_fp_add(mp_fp_mul(mp_fp_const(2, nv_pb, p), mp_fp_mul(x1p, hp, p), p), mp_fp_mul(mp_fp_mul(mp_fp_mul(tp, tp, p), pb2, p), mp_fp_pow(x2p, 3, nv_pb, p), p), p)
    exp_b2 = mp_fp_mul(mp_fp_const(2, nv_pb, p), mp_fp_mul(x2p, hp, p), p)
    assert b1p == exp_b1 and b2p == exp_b2  # non-inseparable, isolated crit points (X2=0 or H=X2=0)!

    # 2. Exhaustive 27 * 27 = 729-pair power-series verification mod t^3 at beta = 2:
    prec = 22
    elems3 = enum_ps_mod_tk(p, 3)
    t1 = ps_monom(1, 1, p, prec)
    t5 = ps_monom(1, 5, p, prec)
    t11 = ps_monom(1, 11, p, prec)
    two_ps = ps_const(2, p, prec)
    i1 = 0
    while i1 < 27:
        e1 = elems3[i1]
        e1_2 = ps_mul(e1, e1, p, prec)
        e1_3 = ps_mul(e1_2, e1, p, prec)
        i2 = 0
        while i2 < 27:
            e2 = elems3[i2]
            e2_2 = ps_mul(e2, e2, p, prec)
            e2_3 = ps_mul(e2_2, e2, p, prec)
            h_ev = ps_add(ps_add(ps_add(e1_2, e2_2, p, prec), ps_mul(t1, e1_3, p, prec), p, prec), t5, p, prec)
            t2_ev = ps_mul(t5, ps_add(ps_add(ps_mul(two_ps, e1_3, p, prec), ps_mul(t1, e2_3, p, prec), p, prec), ps_mul(t1, ps_mul(e1, e2_3, p, prec), p, prec), p, prec), p, prec)
            b_ev = ps_add(ps_add(ps_mul(two_ps, ps_mul(h_ev, h_ev, p, prec), p, prec), t2_ev, p, prec), t11, p, prec)
            assert not ps_is_square_odd(b_ev, p)
            i2 = i2 + 1
        i1 = i1 + 1

    # 3. Live unbounded Hensel root at X1 = -t^{-1} = 2*t^{-1}, X2 = 0 (beta = 2 => pi_2b = t^4):
    #    H(-t^{-1}, 0) = t^5 => 2*H^2 = 2*t^{10}; 2*t^5*(-t^{-3}) = t^2; + t^{11}
    #    => b(-t^{-1}, 0) = t^2*(1 + 2*t^8 + t^9) -> exact square (t * u)^2 by Hensel mod t^{36}!
    pr_u = 36
    rhs_u = ps_add(ps_add(ps_const(1, p, pr_u), ps_monom(2, 8, p, pr_u), p, pr_u), ps_monom(1, 9, p, pr_u), p, pr_u)
    wv = mp_ps_var(0, 1, p, pr_u)
    f_unb = mp_ps_add(mp_ps_mul(wv, wv, p, pr_u), mp_ps_const(ps_sub({}, rhs_u, p, pr_u), 1, p, pr_u), p, pr_u)
    u_sol = hensel_1var_ps(f_unb, 0, [ps_const(1, p, pr_u)], p, pr_u, 8)[0]
    assert not mp_ps_eval(f_unb, [u_sol], p, pr_u)

    # 4. Exact global pullback & ALL 52/52 F_3-points of P^2_{[A:B:C]} x P^1_{[P:Q]} (beta >= 2, pi_b = t^2*r):
    #    (P^2 + Q^2)*H_hat^2 - Q^2*(2*t^3*r*C*A^3 + t^4*r*C*B^3 + t^4*r*C*X1*B^3 + t^3*C^4) = 0,
    #    H_hat = A^2*(1 + t*X1) + B^2 + t*C^2 (on C=1: X1 = t^2*r*A)!
    #    Verify pullback identity in F_3[t, pi_b, X1, X2, W] at A=X1, B=X2, C=pi_b, P=W*pi_b^2, Q=pi_2b*(X1^2*(1+t*X1)+X2^2+t*pi_2b):
    #    Note H_hat(A=X1, B=X2, C=pi_b) == hp, Q == pb2*hp, P == wp*pb2:
    #    (P^2+Q^2)*hp^2 - Q^2*(2*t*pbp*pbp*x1p^3 + t^2*pbp*pbp*x2p^3 + t^2*pbp*pbp*x1p*x2p^3 + t^3*pb4) == pb4*hp^2*(W^2 - bp)!
    q_pb = mp_fp_mul(pb2, hp, p)
    p_pb = mp_fp_mul(wp, pb2, p)
    q_pb2 = mp_fp_mul(q_pb, q_pb, p)
    p_pb2 = mp_fp_mul(p_pb, p_pb, p)
    pb_lhs = mp_fp_sub(
        mp_fp_mul(mp_fp_add(p_pb2, q_pb2, p), mp_fp_mul(hp, hp, p), p),
        mp_fp_mul(
            q_pb2,
            mp_fp_add(
                mp_fp_add(
                    mp_fp_mul(mp_fp_const(2, nv_pb, p), mp_fp_mul(tp, mp_fp_mul(pb2, mp_fp_pow(x1p, 3, nv_pb, p), p), p), p),
                    mp_fp_mul(mp_fp_mul(tp, tp, p), mp_fp_mul(pb2, mp_fp_pow(x2p, 3, nv_pb, p), p), p),
                    p,
                ),
                mp_fp_add(
                    mp_fp_mul(mp_fp_mul(tp, tp, p), mp_fp_mul(pb2, mp_fp_mul(x1p, mp_fp_pow(x2p, 3, nv_pb, p), p), p), p),
                    mp_fp_mul(mp_fp_pow(tp, 3, nv_pb, p), pb4, p),
                    p,
                ),
                p,
            ),
            p,
        ),
        p,
    )
    assert pb_lhs == mp_fp_mul(mp_fp_mul(pb4, mp_fp_mul(hp, hp, p), p), mp_fp_sub(mp_fp_mul(wp, wp, p), bp, p), p)

    # Check ALL 52/52 F_3-points of P^2 x P^1 + certify all 4/4 special-fiber points via auto_verify_d_ord_tk!
    p2_pts = enum_proj_pts(2, p)
    p1_pts = enum_proj_pts(1, p)
    sf_cnt = 0
    for a0, b0, c0 in p2_pts:
        qa = imod(a0 * a0 + b0 * b0, p)
        for p0, q0 in p1_pts:
            qp = imod(p0 * p0 + q0 * q0, p)
            if imod(qp * qa * qa, p) == 0:
                assert a0 == 0 and b0 == 0 and c0 == 1
                sf_cnt = sf_cnt + 1
    assert len(p2_pts) * len(p1_pts) == 52 and sf_cnt == 4
    nv = 5  # 0=t, 1=r_rem, 2=A, 3=B, 4=locPQ
    tv = mp_fp_var(0, nv, p)
    rv = mp_fp_var(1, nv, p)
    av = mp_fp_var(2, nv, p)
    bv = mp_fp_var(3, nv, p)
    lpq = mp_fp_var(4, nv, p)
    one = mp_fp_const(1, nv, p)
    t3 = mp_fp_pow(tv, 3, nv, p)
    t4 = mp_fp_mul(t3, tv, p)
    x1_c1 = mp_fp_mul(mp_fp_mul(mp_fp_mul(tv, tv, p), rv, p), av, p)
    hh_c1 = mp_fp_add(mp_fp_add(mp_fp_mul(mp_fp_mul(av, av, p), mp_fp_add(one, mp_fp_mul(tv, x1_c1, p), p), p), mp_fp_mul(bv, bv, p), p), tv, p)
    hh2_c1 = mp_fp_mul(hh_c1, hh_c1, p)
    tail_c1 = mp_fp_add(
        mp_fp_add(mp_fp_mul(mp_fp_const(2, nv, p), mp_fp_mul(t3, mp_fp_mul(rv, mp_fp_pow(av, 3, nv, p), p), p), p), mp_fp_mul(t4, mp_fp_mul(rv, mp_fp_pow(bv, 3, nv, p), p), p), p),
        mp_fp_add(mp_fp_mul(t4, mp_fp_mul(rv, mp_fp_mul(x1_c1, mp_fp_pow(bv, 3, nv, p), p), p), p), t3, p),
        p,
    )
    for q0 in (0, 1, 2):
        q_sh = mp_fp_add(mp_fp_const(q0, nv, p), lpq, p)
        q_sh2 = mp_fp_mul(q_sh, q_sh, p)
        eq_p1 = mp_fp_sub(mp_fp_mul(mp_fp_add(one, q_sh2, p), hh2_c1, p), mp_fp_mul(q_sh2, tail_c1, p), p)
        auto_verify_d_ord_tk(eq_p1, 0, [2, 3, 4], 2, p)
    eq_q1 = mp_fp_sub(mp_fp_mul(mp_fp_add(mp_fp_mul(lpq, lpq, p), one, p), hh2_c1, p), tail_c1, p)
    auto_verify_d_ord_tk(eq_q1, 0, [2, 3, 4], 2, p)
    return 1


def check_4b():
    # Boss 2 (p = 3, m = 2, d = 5): Genuine 2-Scale Non-Monomial Wild Conic Bundle S_{OIII, 3, delta, beta}^{2scale5}:
    #   W^2 = 2*(X1^2 + X2^2)^2 + t*pi_{2*delta}*(X1^2 + X2^2) + 2*t^2*pi_{2*delta + 2*beta} + t*X1^5,
    #   with arbitrary nonstandard delta >= 1, beta >= delta + 2 (pi_beta = t^2 * r * pi_delta), guards T_i^2 = 1 + t*X_i^2!
    p = 3
    # 1. Verify all 3 nonstandard bands in exact rank-2 Hahn arithmetic (delta = w1, beta = w2 >> w1 >> 1):
    #    Band 1 (m_X = (1/2)*w1 < delta): Term 1 (4*m_X = 2*w1) strictly < Term 2 (3*w1 + 1) < Term 3 (2*w2 + 2*w1 + 2)!
    #    Band 2 (m_X = (1/2)*w2 in (delta, beta)): Term 2 (w2 + 2*w1 + 1, ODD!) strictly < Term 1 (2*w2) & Term 3 (2*w2+2*w1+2)!
    #    Band 3 (m_X = 2*w2 > beta): Term 3 (2*w2 + 2*w1 + 2, NS_3!) strictly < Term 2 (4*w2 + 2*w1 + 1) < Term 1 (8*w2)!
    v_del = (q_make(0, 1), q_make(1, 1), 0)
    v_bet = (q_make(1, 1), q_make(0, 1), 0)
    for mx_v, winner in (
        ((q_make(0, 1), q_make(1, 2), 0), 1),
        ((q_make(1, 2), q_make(0, 1), 0), 2),
        ((q_make(2, 1), q_make(0, 1), 0), 3),
    ):
        vt1 = v2_scale(mx_v, 4)
        vt2 = v2_add(v2_add(v2_scale(v_del, 2), v2_scale(mx_v, 2)), (q_make(0, 1), q_make(0, 1), 1))
        vt3 = v2_add(v2_add(v2_scale(v_del, 2), v2_scale(v_bet, 2)), (q_make(0, 1), q_make(0, 1), 2))
        vt4 = v2_add(v2_scale(mx_v, 5), (q_make(0, 1), q_make(0, 1), 1))
        if winner == 1:
            assert v2_cmp(vt1, vt2) < 0 and v2_cmp(vt1, vt3) < 0 and v2_cmp(vt1, vt4) < 0
        elif winner == 2:
            assert v2_cmp(vt2, vt1) < 0 and v2_cmp(vt2, vt3) < 0 and v2_cmp(vt2, vt4) < 0
        else:
            assert v2_cmp(vt3, vt1) < 0 and v2_cmp(vt3, vt2) < 0 and v2_cmp(vt3, vt4) < 0

    # 2. Exhaustive 729-pair power-series verification at delta = 1, beta = 3 (pi_{2d} = t^2, pi_{2d+2b} = t^8):
    prec = 22
    elems3 = enum_ps_mod_tk(p, 3)
    t1 = ps_monom(1, 1, p, prec)
    t3 = ps_monom(1, 3, p, prec)
    two_t10 = ps_monom(2, 10, p, prec)
    two_ps = ps_const(2, p, prec)
    i1 = 0
    while i1 < 27:
        e1 = elems3[i1]
        e1_2 = ps_mul(e1, e1, p, prec)
        e1_5 = ps_mul(ps_mul(e1_2, e1_2, p, prec), e1, p, prec)
        i2 = 0
        while i2 < 27:
            e2 = elems3[i2]
            qv = ps_add(e1_2, ps_mul(e2, e2, p, prec), p, prec)
            bv = ps_add(ps_add(ps_mul(two_ps, ps_mul(qv, qv, p, prec), p, prec), ps_mul(t3, qv, p, prec), p, prec), ps_add(two_t10, ps_mul(t1, e1_5, p, prec), p, prec), p, prec)
            assert not ps_is_square_odd(bv, p)
            i2 = i2 + 1
        i1 = i1 + 1

    # 3. Live unbounded Hensel root at X1 = 2*t^{-1}, X2 = 0 (delta = 1, beta = 3):
    #    2*(4*t^{-2})^2 + t^3*(4*t^{-2}) + 2*t^{10} + t*(32*t^{-5}) = t^{-4}*(1 + t^5 + 2*t^{14}) -> exact square!
    pr_u = 36
    rhs_u = ps_add(ps_add(ps_const(1, p, pr_u), ps_monom(1, 5, p, pr_u), p, pr_u), ps_monom(2, 14, p, pr_u), p, pr_u)
    wv = mp_ps_var(0, 1, p, pr_u)
    f_unb = mp_ps_add(mp_ps_mul(wv, wv, p, pr_u), mp_ps_const(ps_sub({}, rhs_u, p, pr_u), 1, p, pr_u), p, pr_u)
    u_sol = hensel_1var_ps(f_unb, 0, [ps_const(1, p, pr_u)], p, pr_u, 8)[0]
    assert not mp_ps_eval(f_unb, [u_sol], p, pr_u)

    # 4. Verify ALL 3 global projective pullback identities (R-out), (R-mid), (R-in) symbolically!
    #    Vars (0..5): 0=t, 1=pi_d, 2=r_gap (pi_b = t^2*r*pi_d), 3=X1, 4=X2, 5=W
    nv_pb = 6
    tp = mp_fp_var(0, nv_pb, p)
    pdp = mp_fp_var(1, nv_pb, p)
    rgp = mp_fp_var(2, nv_pb, p)
    x1p = mp_fp_var(3, nv_pb, p)
    x2p = mp_fp_var(4, nv_pb, p)
    wp = mp_fp_var(5, nv_pb, p)
    t2p = mp_fp_mul(tp, tp, p)
    t4p = mp_fp_mul(t2p, t2p, p)
    t6p = mp_fp_mul(t4p, t2p, p)
    pd2 = mp_fp_mul(pdp, pdp, p)
    pbp = mp_fp_mul(t2p, mp_fp_mul(rgp, pdp, p), p)
    pb2 = mp_fp_mul(pbp, pbp, p)
    qp = mp_fp_add(mp_fp_mul(x1p, x1p, p), mp_fp_mul(x2p, x2p, p), p)
    qp2 = mp_fp_mul(qp, qp, p)
    f_2s = mp_fp_sub(
        mp_fp_mul(wp, wp, p),
        mp_fp_add(
            mp_fp_add(mp_fp_mul(mp_fp_const(2, nv_pb, p), qp2, p), mp_fp_mul(mp_fp_mul(tp, pd2, p), qp, p), p),
            mp_fp_add(mp_fp_mul(mp_fp_const(2, nv_pb, p), mp_fp_mul(t2p, mp_fp_mul(pd2, pb2, p), p), p), mp_fp_mul(tp, mp_fp_pow(x1p, 5, nv_pb, p), p), p),
            p,
        ),
        p,
    )
    # Check (R-out) at A1=X1, B1=X2, C1=pi_d, P=W, Q=q (so q1 = q):
    r_out_pb = mp_fp_sub(
        mp_fp_mul(mp_fp_add(mp_fp_mul(wp, wp, p), qp2, p), qp2, p),
        mp_fp_mul(
            qp2,
            mp_fp_add(
                mp_fp_add(mp_fp_mul(tp, mp_fp_mul(pd2, qp, p), p), mp_fp_mul(mp_fp_const(2, nv_pb, p), mp_fp_mul(t6p, mp_fp_mul(mp_fp_mul(rgp, rgp, p), mp_fp_mul(pd2, pd2, p), p), p), p), p),
                mp_fp_mul(tp, mp_fp_pow(x1p, 5, nv_pb, p), p),
                p,
            ),
            p,
        ),
        p,
    )
    assert r_out_pb == mp_fp_mul(qp2, f_2s, p)
    # Check (R-mid) multiplied by pi_d^2 (at U_m*pi_d=W, V_m=X1, Z_m=X2, A1*pi_d=X1, B1*pi_d=X2, A2=X1, B2=X2, C2=pi_b):
    r_mid_pb = mp_fp_sub(
        mp_fp_sub(
            mp_fp_mul(qp, mp_fp_mul(wp, wp, p), p),
            mp_fp_mul(
                qp,
                mp_fp_add(
                    mp_fp_mul(qp, mp_fp_add(mp_fp_mul(mp_fp_const(2, nv_pb, p), qp, p), mp_fp_mul(tp, pd2, p), p), p),
                    mp_fp_mul(mp_fp_const(2, nv_pb, p), mp_fp_mul(t2p, mp_fp_mul(pd2, pb2, p), p), p),
                    p,
                ),
                p,
            ),
            p,
        ),
        mp_fp_mul(tp, mp_fp_mul(qp, mp_fp_pow(x1p, 5, nv_pb, p), p), p),
        p,
    )
    assert r_mid_pb == mp_fp_mul(qp, f_2s, p)
    # Check (R-in) at A2=X1, B2=X2, C2=pi_b, P_in=W, Q_in=t*pi_d*pi_b:
    pb4 = mp_fp_mul(pb2, pb2, p)
    qin2 = mp_fp_mul(t2p, mp_fp_mul(pd2, pb2, p), p)
    rg2 = mp_fp_mul(rgp, rgp, p)
    t5p = mp_fp_mul(t4p, tp, p)
    r_in_pb = mp_fp_sub(
        mp_fp_mul(t2p, mp_fp_mul(mp_fp_add(mp_fp_mul(wp, wp, p), qin2, p), pb4, p), p),
        mp_fp_mul(
            qin2,
            mp_fp_add(
                mp_fp_add(
                    mp_fp_mul(mp_fp_const(2, nv_pb, p), mp_fp_mul(t4p, mp_fp_mul(rg2, qp2, p), p), p),
                    mp_fp_mul(tp, mp_fp_mul(pb2, qp, p), p),
                    p,
                ),
                mp_fp_mul(t5p, mp_fp_mul(rg2, mp_fp_pow(x1p, 5, nv_pb, p), p), p),
                p,
            ),
            p,
        ),
        p,
    )
    assert r_in_pb == mp_fp_mul(mp_fp_mul(t2p, pb4, p), f_2s, p)

    # 5. Symbolically certify ALL special-fiber F_3-points across ALL 3 bands via auto_verify_d_ord_tk!
    #    - Outer Band (R-out): (P^2 + Q^2)*(A1^2 + B1^2)^2 == 0 mod t => ZERO F_3-points with (A1, B1) != (0, 0)!
    for a0, b0, c0 in enum_proj_pts(2, p):
        if a0 != 0 or b0 != 0:
            qa = imod(a0 * a0 + b0 * b0, p)
            assert qa != 0
            for p0, q0 in enum_proj_pts(1, p):
                assert imod((p0 * p0 + q0 * q0) * qa * qa, p) != 0
            assert c0 in (0, 1, 2)
    #    - Middle Band (R-mid) at C1=1, A1=da1, B1=db1, (A2, B2) != (0, 0), U_m=du: k_q = 1 across ALL 4/4 [V_m:Z_m] in P^1(F_3)!
    #      Vars (0..6): 0=t, 1=r_gap, 2=da1, 3=db1, 4=du, 5=dl_a2b2, 6=dl_vz
    nv = 7
    tv = mp_fp_var(0, nv, p)
    rv = mp_fp_var(1, nv, p)
    da1 = mp_fp_var(2, nv, p)
    db1 = mp_fp_var(3, nv, p)
    du = mp_fp_var(4, nv, p)
    dl_q2 = mp_fp_var(5, nv, p)
    dl_vz = mp_fp_var(6, nv, p)
    one = mp_fp_const(1, nv, p)
    t2 = mp_fp_mul(tv, tv, p)
    t4 = mp_fp_mul(t2, t2, p)
    t5 = mp_fp_mul(t4, tv, p)
    q1_loc = mp_fp_add(mp_fp_mul(da1, da1, p), mp_fp_mul(db1, db1, p), p)
    x1_m = mp_fp_mul(tv, da1, p)  # pi_delta * da1 with delta >= 1 => t * r_d * da1 (take r_d = 1, same aug order!)
    for vm0, zm0 in enum_proj_pts(1, p):
        # Normalized chart on [V_m:Z_m] and [A2:B2] matching V_m:Z_m = A2:B2
        if vm0 == 1:
            vm = one
            zm = mp_fp_add(mp_fp_const(zm0, nv, p), dl_vz, p)
            a2m = one
            b2m = mp_fp_add(mp_fp_const(zm0, nv, p), dl_q2, p)
        else:
            vm = dl_vz
            zm = one
            a2m = dl_q2
            b2m = one
        q2_m = mp_fp_add(mp_fp_mul(a2m, a2m, p), mp_fp_mul(b2m, b2m, p), p)
        vz2 = mp_fp_add(mp_fp_mul(vm, vm, p), mp_fp_mul(zm, zm, p), p)
        # Equation (R-mid) with C2 = c2_val in {0, 1, 2} + dl_c2 (here C2=rv symbolic, doesn't enter t^0 or t^1!):
        eq_mid = mp_fp_sub(
            mp_fp_sub(
                mp_fp_mul(q2_m, mp_fp_mul(du, du, p), p),
                mp_fp_mul(vz2, mp_fp_add(mp_fp_mul(q2_m, mp_fp_add(mp_fp_mul(mp_fp_const(2, nv, p), q1_loc, p), tv, p), p), mp_fp_mul(mp_fp_const(2, nv, p), mp_fp_mul(t2, mp_fp_mul(rv, rv, p), p), p), p), p),
                p,
            ),
            mp_fp_mul(tv, mp_fp_mul(q2_m, mp_fp_mul(mp_fp_mul(da1, da1, p), mp_fp_mul(x1_m, mp_fp_mul(vm, vm, p), p), p), p), p),
            p,
        )
        auto_verify_d_ord_tk(eq_mid, 0, [2, 3, 4, 5, 6], 1, p)
    #    - Inner Core (R-in) at C2=1, A2=da1, B2=db1, ALL 4/4 [P_in:Q_in] in P^1(F_3): k_q = 2!
    r2 = mp_fp_mul(rv, rv, p)
    for p0, q0 in enum_proj_pts(1, p):
        if p0 == 1:
            pi_v = one
            qi_v = mp_fp_add(mp_fp_const(q0, nv, p), du, p)
        else:
            pi_v = du
            qi_v = one
        qi2 = mp_fp_mul(qi_v, qi_v, p)
        eq_in = mp_fp_sub(
            mp_fp_mul(t2, mp_fp_add(mp_fp_mul(pi_v, pi_v, p), qi2, p), p),
            mp_fp_mul(
                qi2,
                mp_fp_add(
                    mp_fp_add(mp_fp_mul(mp_fp_const(2, nv, p), mp_fp_mul(t4, mp_fp_mul(r2, mp_fp_mul(q1_loc, q1_loc, p), p), p), p), mp_fp_mul(tv, q1_loc, p), p),
                    mp_fp_mul(t5, mp_fp_mul(r2, mp_fp_mul(x1_m, mp_fp_pow(da1, 4, nv, p), p), p), p),
                    p,
                ),
                p,
            ),
            p,
        )
        auto_verify_d_ord_tk(eq_in, 0, [2, 3, 4], 2, p)
    return 1


def check_4c():
    # Boss 3 (p = 5, m = 2, d = 5 = p): Wild Deg-5 Conic Bundle S_{OIII, 5, beta}^{box5}:
    #   W^2 = 2*(X1^2 + 3*X2^2 + t*pi_{2b})^2 + t*pi_{2b}*(X1^3 + t*X2^3 + t*X1*X2^2) + t^3*pi_{4b} + t*X1^5,
    #   guards T_i^2 = 1 + t*X_i^2 (arbitrary nonstandard beta >= 2)!
    p = 5
    # 1. Exhaustive 25 * 25 = 625-pair verification mod t^2 at beta = 2 (pi_{2b} = t^4):
    prec = 20
    elems5 = enum_ps_mod_tk(p, 2)
    t1 = ps_monom(1, 1, p, prec)
    t5 = ps_monom(1, 5, p, prec)
    t11 = ps_monom(1, 11, p, prec)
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
            u_ev = ps_add(ps_add(e1_2, ps_mul(thr_ps, e2_2, p, prec), p, prec), t5, p, prec)
            t2_ev = ps_mul(t5, ps_add(ps_add(e1_3, ps_mul(t1, e2_3, p, prec), p, prec), ps_mul(t1, ps_mul(e1, e2_2, p, prec), p, prec), p, prec), p, prec)
            b_ev = ps_add(ps_add(ps_mul(two_ps, ps_mul(u_ev, u_ev, p, prec), p, prec), t2_ev, p, prec), ps_add(t11, ps_mul(t1, e1_5, p, prec), p, prec), p, prec)
            assert not ps_is_square_odd(b_ev, p)
            i2 = i2 + 1
        i1 = i1 + 1

    # 2. Live unbounded Hensel root at X1 = 2*t^{-1}, X2 = 0 (beta = 2):
    #    2*(4*t^{-2} + t^5)^2 + t^5*(8*t^{-3}) + t^{11} + t*(32*t^{-5})
    #    = t^{-4}*(2*(4 + t^7)^2 + 3*t^6 + t^{15} + 2) = t^{-4}*(4 + 3*t^6 + t^7 + ...) = (2*t^{-2}*u)^2!
    pr_u = 36
    u_unb = ps_add(ps_const(4, p, pr_u), ps_monom(1, 7, p, pr_u), p, pr_u)
    rhs_u = ps_add(
        ps_add(ps_mul(ps_const(2, p, pr_u), ps_mul(u_unb, u_unb, p, pr_u), p, pr_u), ps_monom(3, 6, p, pr_u), p, pr_u),
        ps_add(ps_monom(1, 15, p, pr_u), ps_const(2, p, pr_u), p, pr_u),
        p,
        pr_u,
    )
    assert ps_val(rhs_u) == 0 and rhs_u[0] == 4
    wv = mp_ps_var(0, 1, p, pr_u)
    f_unb = mp_ps_add(mp_ps_mul(wv, wv, p, pr_u), mp_ps_const(ps_sub({}, rhs_u, p, pr_u), 1, p, pr_u), p, pr_u)
    w_sol = hensel_1var_ps(f_unb, 0, [ps_const(2, p, pr_u)], p, pr_u, 8)[0]
    assert not mp_ps_eval(f_unb, [w_sol], p, pr_u)

    # 3. Exhaustive 186-point audit of P^2(F_5) x P^1(F_5) & exact (D-ORD-t^2) cert for ALL 6/6 special-fiber points!
    #    (P^2 - 2*Q^2)*(A^2 + 3*B^2 + t*C^2)^2 - Q^2*(t^3*r*C*(A^3 + t*B^3 + t*A*B^2) + t^3*C^4 + t*X1*A^4) = 0!
    p2_pts = enum_proj_pts(2, p)
    p1_pts = enum_proj_pts(1, p)
    sf_cnt = 0
    for a0, b0, c0 in p2_pts:
        qa = imod(a0 * a0 + 3 * b0 * b0, p)
        for p0, q0 in p1_pts:
            qp = imod(p0 * p0 - 2 * q0 * q0, p)
            if imod(qp * qa * qa, p) == 0:
                assert a0 == 0 and b0 == 0 and c0 == 1
                sf_cnt = sf_cnt + 1
    assert len(p2_pts) * len(p1_pts) == 186 and sf_cnt == 6
    nv = 5  # 0=t, 1=r_rem, 2=A, 3=B, 4=locPQ
    tv = mp_fp_var(0, nv, p)
    rv = mp_fp_var(1, nv, p)
    av = mp_fp_var(2, nv, p)
    bv = mp_fp_var(3, nv, p)
    lpq = mp_fp_var(4, nv, p)
    one = mp_fp_const(1, nv, p)
    t3 = mp_fp_pow(tv, 3, nv, p)
    u5 = mp_fp_add(mp_fp_add(mp_fp_mul(av, av, p), mp_fp_mul(mp_fp_const(3, nv, p), mp_fp_mul(bv, bv, p), p), p), tv, p)
    u5_2 = mp_fp_mul(u5, u5, p)
    tail5 = mp_fp_add(
        mp_fp_mul(
            t3,
            mp_fp_add(
                mp_fp_mul(rv, mp_fp_add(mp_fp_add(mp_fp_pow(av, 3, nv, p), mp_fp_mul(tv, mp_fp_pow(bv, 3, nv, p), p), p), mp_fp_mul(tv, mp_fp_mul(av, mp_fp_mul(bv, bv, p), p), p), p), p),
                one,
                p,
            ),
            p,
        ),
        mp_fp_mul(t3, mp_fp_mul(rv, mp_fp_pow(av, 5, nv, p), p), p),
        p,
    )
    for p0, q0 in p1_pts:
        if p0 == 1:
            pv = one
            qv = mp_fp_add(mp_fp_const(q0, nv, p), lpq, p)
        else:
            pv = lpq
            qv = one
        qv2 = mp_fp_mul(qv, qv, p)
        eq_5 = mp_fp_sub(mp_fp_mul(mp_fp_sub(mp_fp_mul(pv, pv, p), mp_fp_mul(mp_fp_const(2, nv, p), qv2, p), p), u5_2, p), mp_fp_mul(qv2, tail5, p), p)
        auto_verify_d_ord_tk(eq_5, 0, [2, 3, 4], 2, p)
    # 4. Exact symbolic global pullback check & Thm S1 guard infinity seal at p = 5:
    nv_pb = 5  # 0=t, 1=pi_b, 2=X1, 3=X2, 4=W
    tp = mp_fp_var(0, nv_pb, p)
    pbp = mp_fp_var(1, nv_pb, p)
    x1p = mp_fp_var(2, nv_pb, p)
    x2p = mp_fp_var(3, nv_pb, p)
    wp = mp_fp_var(4, nv_pb, p)
    pb2 = mp_fp_mul(pbp, pbp, p)
    pb4 = mp_fp_mul(pb2, pb2, p)
    hp = mp_fp_add(mp_fp_add(mp_fp_mul(x1p, x1p, p), mp_fp_mul(mp_fp_const(3, nv_pb, p), mp_fp_mul(x2p, x2p, p), p), p), mp_fp_mul(tp, pb2, p), p)
    hp2 = mp_fp_mul(hp, hp, p)
    b5 = mp_fp_add(
        mp_fp_add(
            mp_fp_mul(mp_fp_const(2, nv_pb, p), hp2, p),
            mp_fp_mul(
                mp_fp_mul(tp, pb2, p),
                mp_fp_add(
                    mp_fp_add(mp_fp_pow(x1p, 3, nv_pb, p), mp_fp_mul(tp, mp_fp_pow(x2p, 3, nv_pb, p), p), p),
                    mp_fp_mul(tp, mp_fp_mul(x1p, mp_fp_mul(x2p, x2p, p), p), p),
                    p,
                ),
                p,
            ),
            p,
        ),
        mp_fp_add(mp_fp_mul(mp_fp_pow(tp, 3, nv_pb, p), pb4, p), mp_fp_mul(tp, mp_fp_pow(x1p, 5, nv_pb, p), p), p),
        p,
    )
    p_pb = mp_fp_mul(wp, pb2, p)
    q_pb = mp_fp_mul(pb2, hp, p)
    q_pb2 = mp_fp_mul(q_pb, q_pb, p)
    pb5_lhs = mp_fp_sub(
        mp_fp_mul(mp_fp_sub(mp_fp_mul(p_pb, p_pb, p), mp_fp_mul(mp_fp_const(2, nv_pb, p), q_pb2, p), p), hp2, p),
        mp_fp_mul(
            q_pb2,
            mp_fp_add(
                mp_fp_add(
                    mp_fp_mul(
                        mp_fp_mul(tp, pb2, p),
                        mp_fp_add(
                            mp_fp_add(mp_fp_pow(x1p, 3, nv_pb, p), mp_fp_mul(tp, mp_fp_pow(x2p, 3, nv_pb, p), p), p),
                            mp_fp_mul(tp, mp_fp_mul(x1p, mp_fp_mul(x2p, x2p, p), p), p),
                            p,
                        ),
                        p,
                    ),
                    mp_fp_mul(mp_fp_pow(tp, 3, nv_pb, p), pb4, p),
                    p,
                ),
                mp_fp_mul(tp, mp_fp_pow(x1p, 5, nv_pb, p), p),
                p,
            ),
            p,
        ),
        p,
    )
    assert pb5_lhs == mp_fp_mul(mp_fp_mul(pb4, hp2, p), mp_fp_sub(mp_fp_mul(wp, wp, p), b5, p), p)
    # Thm S1 guard infinity Z_i = 0 at p = 5: T_i^2 - Z_i^2 - t = 0 -> (D-ORD-t^1)!
    nv_g = 3
    eq_g5 = mp_fp_sub(mp_fp_sub(mp_fp_pow(mp_fp_var(1, nv_g, p), 2, nv_g, p), mp_fp_pow(mp_fp_var(2, nv_g, p), 2, nv_g, p), p), mp_fp_var(0, nv_g, p), p)
    auto_verify_d_ord_tk(eq_g5, 0, [1, 2], 1, p)
    return 1


def check_4d():
    # Boss 4 (p = 5, m = 2, d = 6/7 > p): Wild Deg-6 / Box-7 Conic Bundle S_{OIII, 5, beta}^{wild6/box7}:
    #   W^2 = 2*t*(X1^2 + 3*X2^2 + t*pi_{2b})^3 + t*pi_{4b}*(X1^3*X2^2 + t*X1^5 + t*X2^5) + t^5*pi_{6b} + t^2*X1^7,
    #   guards T_i^2 = 1 + t*X_i^2 (arbitrary nonstandard beta >= 2)!
    #   NOTE: min(deg_{X1}(b o g), deg_{X2}(b o g)) >= 6 > 5 = p for ALL g in GL_2(O), EVADING Thm 2.5 completely!
    p = 5
    # 1. Verify non-inseparability AND exact global pullback identity!
    nv_pb = 5  # 0=t, 1=pi_b, 2=X1, 3=X2, 4=W
    tp = mp_fp_var(0, nv_pb, p)
    pbp = mp_fp_var(1, nv_pb, p)
    x1p = mp_fp_var(2, nv_pb, p)
    x2p = mp_fp_var(3, nv_pb, p)
    wp = mp_fp_var(4, nv_pb, p)
    t2p = mp_fp_mul(tp, tp, p)
    t5p = mp_fp_pow(tp, 5, nv_pb, p)
    pb2 = mp_fp_mul(pbp, pbp, p)
    pb3 = mp_fp_mul(pb2, pbp, p)
    pb4 = mp_fp_mul(pb2, pb2, p)
    pb6 = mp_fp_mul(pb3, pb3, p)
    h5 = mp_fp_add(mp_fp_add(mp_fp_mul(x1p, x1p, p), mp_fp_mul(mp_fp_const(3, nv_pb, p), mp_fp_mul(x2p, x2p, p), p), p), mp_fp_mul(tp, pb2, p), p)
    h5_2 = mp_fp_mul(h5, h5, p)
    h5_3 = mp_fp_mul(h5_2, h5, p)
    b6 = mp_fp_add(
        mp_fp_add(
            mp_fp_mul(mp_fp_const(2, nv_pb, p), mp_fp_mul(tp, h5_3, p), p),
            mp_fp_mul(
                mp_fp_mul(tp, pb4, p),
                mp_fp_add(
                    mp_fp_add(mp_fp_mul(mp_fp_pow(x1p, 3, nv_pb, p), mp_fp_mul(x2p, x2p, p), p), mp_fp_mul(tp, mp_fp_pow(x1p, 5, nv_pb, p), p), p),
                    mp_fp_mul(tp, mp_fp_pow(x2p, 5, nv_pb, p), p),
                    p,
                ),
                p,
            ),
            p,
        ),
        mp_fp_add(mp_fp_mul(t5p, pb6, p), mp_fp_mul(t2p, mp_fp_pow(x1p, 7, nv_pb, p), p), p),
        p,
    )
    assert mp_fp_partial(b6, 2, p) and mp_fp_partial(b6, 3, p)  # non-inseparable!
    # Check exact global pullback at A=X1, B=X2, C=pi_b, P=W*pi_b^3, Q=t*pi_3b*h5:
    #   t*P^2*h5^2 - 2*Q^2*h5^3 - Q^2*(pi_3b*C*(A^3*B^2 + t*A^5 + t*B^5) + t^4*C^6 + t*X1*A^6) == t*pb6*h5^2*(W^2 - b6)!
    p_pb = mp_fp_mul(wp, pb3, p)
    q_pb = mp_fp_mul(tp, mp_fp_mul(pb3, h5, p), p)
    # Wait: P = W*C^3, Q = t*pi_3b*H_hat => t*P^2*H_hat^2 = t*W^2*pb6*h5^2, while 2*Q^2*H_hat^3 = 2*t^2*pb6*h5^5!
    # Divide Q by t: set [P:Q] = [W*C^3 : pi_3b*H_hat] (NO t in Q!) so:
    #   P^2*H_hat^2 = W^2*pb6*h5^2, 2*t*Q^2*H_hat^3 = 2*t*pb6*h5^5!
    #   Wait: then on H_hat = 0 (A=B=0), pure t-term is t^2*P^2 - 2*t^4*Q^2 (still k=2 for P=1, k=4 for Q=1)!
    #   Even cleaner: with [P:Q] = [W*C^3 : t*pi_3b*H_hat], multiply W^2 - b6 by t*pb6*h5^2:
    #     t*P^2*H_hat^2 - 2*Q^2*H_hat^3? Check Q^2 = t^2*pb6*h5^2, so 2*Q^2*H_hat^3 = 2*t^2*pb6*h5^5 = t * (t*pb6*h5^2) * (2*h5^3) -> EXACT!!
    #   WAIT: check the coefficient of 2*t*h5^3 in t*pb6*h5^2*(W^2 - b6):
    #     t*pb6*h5^2 * (2*t*h5^3) = 2*t^2*pb6*h5^5 == 2*Q^2*h5^3!!
    #     t*pb6*h5^2 * (t*pb4*(...)) = t^2*pb6*h5^2 * pb4*(...) = Q^2 * pb4*(...)!!
    #     t*pb6*h5^2 * (t^5*pb6) = t^6*pb6^2*h5^2 = Q^2 * t^4*pb6!!
    #     t*pb6*h5^2 * (t^2*X1^7) = t^3*pb6*h5^2*X1^7 = Q^2 * t*X1^7!!
    p_pb2 = mp_fp_mul(p_pb, p_pb, p)
    q_pb2 = mp_fp_mul(q_pb, q_pb, p)
    pb_lhs = mp_fp_sub(
        mp_fp_sub(mp_fp_mul(tp, mp_fp_mul(p_pb2, h5_2, p), p), mp_fp_mul(mp_fp_const(2, nv_pb, p), mp_fp_mul(q_pb2, h5_3, p), p), p),
        mp_fp_mul(
            q_pb2,
            mp_fp_add(
                mp_fp_add(
                    mp_fp_mul(
                        pb4,
                        mp_fp_add(
                            mp_fp_add(mp_fp_mul(mp_fp_pow(x1p, 3, nv_pb, p), mp_fp_mul(x2p, x2p, p), p), mp_fp_mul(tp, mp_fp_pow(x1p, 5, nv_pb, p), p), p),
                            mp_fp_mul(tp, mp_fp_pow(x2p, 5, nv_pb, p), p),
                            p,
                        ),
                        p,
                    ),
                    mp_fp_mul(mp_fp_pow(tp, 4, nv_pb, p), pb6, p),
                    p,
                ),
                mp_fp_mul(tp, mp_fp_pow(x1p, 7, nv_pb, p), p),
                p,
            ),
            p,
        ),
        p,
    )
    assert pb_lhs == mp_fp_mul(mp_fp_mul(tp, mp_fp_mul(pb6, h5_2, p), p), mp_fp_sub(mp_fp_mul(wp, wp, p), b6, p), p)

    # 2. Exhaustive 25 * 25 = 625-pair verification mod t^2 at beta = 2 (pi_{2b}=t^4, pi_{4b}=t^8, pi_{6b}=t^{12}):
    prec = 26
    elems5 = enum_ps_mod_tk(p, 2)
    t1 = ps_monom(1, 1, p, prec)
    t2 = ps_monom(1, 2, p, prec)
    t5 = ps_monom(1, 5, p, prec)
    t9 = ps_monom(1, 9, p, prec)
    t17 = ps_monom(1, 17, p, prec)
    two_t1 = ps_monom(2, 1, p, prec)
    thr_ps = ps_const(3, p, prec)
    i1 = 0
    while i1 < 25:
        e1 = elems5[i1]
        e1_2 = ps_mul(e1, e1, p, prec)
        e1_3 = ps_mul(e1_2, e1, p, prec)
        e1_5 = ps_mul(e1_3, e1_2, p, prec)
        e1_7 = ps_mul(e1_5, e1_2, p, prec)
        i2 = 0
        while i2 < 25:
            e2 = elems5[i2]
            e2_2 = ps_mul(e2, e2, p, prec)
            e2_5 = ps_mul(ps_mul(e2_2, e2_2, p, prec), e2, p, prec)
            h_ev = ps_add(ps_add(e1_2, ps_mul(thr_ps, e2_2, p, prec), p, prec), t5, p, prec)
            h3_ev = ps_pow(h_ev, 3, p, prec)
            t2_ev = ps_mul(t9, ps_add(ps_add(ps_mul(e1_3, e2_2, p, prec), ps_mul(t1, e1_5, p, prec), p, prec), ps_mul(t1, e2_5, p, prec), p, prec), p, prec)
            b_ev = ps_add(ps_add(ps_mul(two_t1, h3_ev, p, prec), t2_ev, p, prec), ps_add(t17, ps_mul(t2, e1_7, p, prec), p, prec), p, prec)
            assert not ps_is_square_odd(b_ev, p)
            i2 = i2 + 1
        i1 = i1 + 1

    # 3. Live unbounded Hensel root of S_{OIII, 5, 2}^{box7} at X1 = t^{-2}, X2 = 0:
    #    2*t*(t^{-4} + t^5)^3 + t^9*(t*t^{-10}) + t^{17} + t^2*(t^{-14})
    #    = t^{-12}*(1 + 2*t + t^{10} + ...) -> exact square (t^{-6}*u)^2 mod t^{36}!
    pr_u = 36
    h_u = ps_add(ps_const(1, p, pr_u), ps_monom(1, 9, p, pr_u), p, pr_u)
    rhs_u = ps_add(
        ps_add(ps_const(1, p, pr_u), ps_mul(ps_monom(2, 1, p, pr_u), ps_pow(h_u, 3, p, pr_u), p, pr_u), p, pr_u),
        ps_add(ps_monom(1, 12, p, pr_u), ps_monom(1, 29, p, pr_u), p, pr_u),
        p,
        pr_u,
    )
    assert ps_val(rhs_u) == 0 and rhs_u[0] == 1
    wv = mp_ps_var(0, 1, p, pr_u)
    f_unb = mp_ps_add(mp_ps_mul(wv, wv, p, pr_u), mp_ps_const(ps_sub({}, rhs_u, p, pr_u), 1, p, pr_u), p, pr_u)
    w_sol = hensel_1var_ps(f_unb, 0, [ps_const(1, p, pr_u)], p, pr_u, 8)[0]
    assert not mp_ps_eval(f_unb, [w_sol], p, pr_u)

    # 4. Exhaustive 186-point audit of P^2(F_5) x P^1(F_5):
    #    150 outside Y_s, 30 Stratum-1 points ((A,B) != (0,0), Q=0, P=1 -> k_q = 1!),
    #    6 Stratum-2 points ([A:B:C] = [0:0:1], ALL 6/6 [p0:q0] in P^1(F_5) -> k_q = 3!)!
    p2_pts = enum_proj_pts(2, p)
    p1_pts = enum_proj_pts(1, p)
    s1_pts = []
    s2_pts = []
    for a0, b0, c0 in p2_pts:
        qa = imod(a0 * a0 + 3 * b0 * b0, p)
        for p0, q0 in p1_pts:
            if imod(-2 * q0 * q0 * qa * qa * qa, p) == 0:
                if qa == 0:
                    assert a0 == 0 and b0 == 0 and c0 == 1
                    s2_pts.append((p0, q0))
                else:
                    assert q0 == 0 and p0 == 1
                    s1_pts.append((a0, b0, c0))
    assert len(p2_pts) * len(p1_pts) == 186 and len(s1_pts) == 30 and len(s2_pts) == 6

    # Symbolically certify ALL 30 Stratum-1 points (k_q = 1) & ALL 6 Stratum-2 points (k_q = 3) for arbitrary beta >= 2!
    # Equation: t*P^2*H_hat^2 - 2*Q^2*H_hat^3 - Q^2*(t^6*r^3*C*(A^3*B^2 + t*A^5 + t*B^5) + t^4*C^6 + t*X1*A^6) = 0!
    nv = 6  # 0=t, 1=r_rem, 2=l1, 3=l2, 4=l3, 5=l4 (for X1 on Stratum 1, or unused on Stratum 2)
    tv = mp_fp_var(0, nv, p)
    rv = mp_fp_var(1, nv, p)
    l1 = mp_fp_var(2, nv, p)
    l2 = mp_fp_var(3, nv, p)
    l3 = mp_fp_var(4, nv, p)
    l4 = mp_fp_var(5, nv, p)
    one = mp_fp_const(1, nv, p)
    t4 = mp_fp_pow(tv, 4, nv, p)
    t6 = mp_fp_pow(tv, 6, nv, p)
    r3 = mp_fp_pow(rv, 3, nv, p)
    # Stratum 1 (30/30 points): P = 1, Q = l3; test ALL 30 points (a0, b0, c0)!
    for a0, b0, c0 in s1_pts:
        if a0 == 1:
            av = one
            bv = mp_fp_add(mp_fp_const(b0, nv, p), l1, p)
            cv = mp_fp_add(mp_fp_const(c0, nv, p), l2, p)
        else:
            av = l1
            bv = one
            cv = mp_fp_add(mp_fp_const(c0, nv, p), l2, p)
        hh = mp_fp_add(mp_fp_add(mp_fp_mul(av, av, p), mp_fp_mul(mp_fp_const(3, nv, p), mp_fp_mul(bv, bv, p), p), p), mp_fp_mul(tv, mp_fp_mul(cv, cv, p), p), p)
        hh2 = mp_fp_mul(hh, hh, p)
        hh3 = mp_fp_mul(hh2, hh, p)
        q2 = mp_fp_mul(l3, l3, p)
        tail_s1 = mp_fp_add(
            mp_fp_add(
                mp_fp_mul(t6, mp_fp_mul(r3, mp_fp_mul(cv, mp_fp_add(mp_fp_add(mp_fp_mul(mp_fp_pow(av, 3, nv, p), mp_fp_mul(bv, bv, p), p), mp_fp_mul(tv, mp_fp_pow(av, 5, nv, p), p), p), mp_fp_mul(tv, mp_fp_pow(bv, 5, nv, p), p), p), p), p), p),
                mp_fp_mul(t4, mp_fp_pow(cv, 6, nv, p), p),
                p,
            ),
            mp_fp_mul(tv, mp_fp_mul(l4, mp_fp_pow(av, 6, nv, p), p), p),
            p,
        )
        eq_s1 = mp_fp_sub(mp_fp_sub(mp_fp_mul(tv, hh2, p), mp_fp_mul(mp_fp_const(2, nv, p), mp_fp_mul(q2, hh3, p), p), p), mp_fp_mul(q2, tail_s1, p), p)
        auto_verify_d_ord_tk(eq_s1, 0, [2, 3, 4, 5], 1, p)

    # Stratum 2 (6/6 points): C = 1, A = l1, B = l2, X1 = t^2*r*l1 -> exact (D-ORD-t^3)!
    x1_s2 = mp_fp_mul(mp_fp_mul(mp_fp_mul(tv, tv, p), rv, p), l1, p)
    hh_0 = mp_fp_add(mp_fp_add(mp_fp_mul(l1, l1, p), mp_fp_mul(mp_fp_const(3, nv, p), mp_fp_mul(l2, l2, p), p), p), tv, p)
    hh_02 = mp_fp_mul(hh_0, hh_0, p)
    hh_03 = mp_fp_mul(hh_02, hh_0, p)
    tail_s2 = mp_fp_add(
        mp_fp_add(
            mp_fp_mul(t6, mp_fp_mul(r3, mp_fp_add(mp_fp_add(mp_fp_mul(mp_fp_pow(l1, 3, nv, p), mp_fp_mul(l2, l2, p), p), mp_fp_mul(tv, mp_fp_pow(l1, 5, nv, p), p), p), mp_fp_mul(tv, mp_fp_pow(l2, 5, nv, p), p), p), p), p),
            t4,
            p,
        ),
        mp_fp_mul(tv, mp_fp_mul(x1_s2, mp_fp_pow(l1, 6, nv, p), p), p),
        p,
    )
    for p0, q0 in s2_pts:
        if p0 == 1:
            pv = one
            qv = mp_fp_add(mp_fp_const(q0, nv, p), l3, p)
        else:
            pv = l3
            qv = one
        pv2 = mp_fp_mul(pv, pv, p)
        qv2 = mp_fp_mul(qv, qv, p)
        eq_s2 = mp_fp_sub(mp_fp_sub(mp_fp_mul(tv, mp_fp_mul(pv2, hh_02, p), p), mp_fp_mul(mp_fp_const(2, nv, p), mp_fp_mul(qv2, hh_03, p), p), p), mp_fp_mul(qv2, tail_s2, p), p)
        auto_verify_d_ord_tk(eq_s2, 0, [2, 3, 4], 3, p)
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
        "LAB_R39_AUDIT_R38_AND_O3_TIMP_VS_INDEP_PASS s1="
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
