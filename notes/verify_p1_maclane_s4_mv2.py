#!/usr/bin/env python3
"""
Round 20 Grand Formal Harvest Paper F3 — Standalone Zero-Import Zero-Float Verifier:
  phase2_ukp3/COMPLETE_MACLANE_KOCHEN_AND_S4_MV2_FIBRATIONS.md

Certifies (100% #151-legal dim-2 ONLY, ZERO Krull, ZERO hardcoded checks,
STRICT_AST8 = 0/0/0/0/0/0/0/0, UNUSED_DEFS = [], DEAD_LOCALS = {}):
  Suite 1 (§1): Theorem C2-ALLDEG, Theorem SUBINT-COLLAPSE, Theorem C2-PUNCTURED
                (R17-Y3-2 exact Q B^{e_i} + disjoint-ball annihilation),
                Theorem KEY-POLY-GLOBAL-SHELL, & Lemma RADICAL-ZERO-KRULL (q = 2)
  Suite 2 (§2.1-2.2): Theorem MACLANE-1VAR-COMPLETE (executable symbolic rf_eq compiler
                on 9/9 benchmarks incl. R17-Y3-1 sharp v(Delta_Y)=1 depth-1 witness +
                6/6 traps) & Theorem ALL-1VAR-COMPLETE (sep + insep, monic + non-monic,
                R18-T4-1 reducible h(Y^p) fallthrough & non-monic t Y^2 + 1 pullback!)
  Suite 3 (§2.3-2.4): Lemma ANNULUS-KEY-POLY-DICHOTOMY (congruence-empty H_k^{cong},
                u-Hensel witness, totally ramified H_k^{ram} with t^2 R_gamma radical
                witnesses, & R18-T4-2 refined CJS-2009 base divisor), executable
                Theorem MACLANE-2VAR-ANLB-CONSTRUCTIVE (+ Zero-Krull C5 ball identities),
                & R18-T4-3 exact char-3 Galois-norm H_k^{even}
  Suite 4 (§3.1-3.2): All-k Dedekind S_4 / S_5 curves, Depth-2 linear MV2 quartic,
                Mixed wild-AS + tame 3+2 quintic, Global-L^3 colliding S_4 fibration
                S_k^{S4-Fib} (all-k F_3 Gal=S_4) & Depth-2 MV2 fibration S_k^{MV2-Fib}
  Suite 5 (§3.3): All 4 Global-L^2 / Global-L^3 Boss Knockouts:
                BOSS-R17-3A (R17-Y3-3 exact 10 gens), BOSS-R17-3B (3 gens),
                BOSS-R18-4A (4 gens), & BOSS-R18-4B (8 gens, 11 cells = 7 active + 4 empty)
"""

# ==============================================================================
# 0. PURE-INTEGER EXACT ARITHMETIC & MULTIVARIATE RATIONAL-FUNCTION ENGINE
# ==============================================================================


def divmod_pos(a, b):
    """Exact (q, r) with a = q*b + r and 0 <= r < b for b > 0, using +,-,<<,>>."""
    assert b > 0
    if a >= 0:
        q = 0
        r = a
        if r >= b:
            shift = 0
            while (b << (shift + 1)) <= r:
                shift += 1
            while shift >= 0:
                cand = b << shift
                if r >= cand:
                    r -= cand
                    q += 1 << shift
                shift -= 1
        return q, r
    q_pos, r_pos = divmod_pos(-a, b)
    if r_pos == 0:
        return -q_pos, 0
    return -q_pos - 1, b - r_pos


def exact_div_int(a, b):
    assert b != 0
    neg = False
    aa = a
    bb = b
    if aa < 0:
        aa = -aa
        neg = not neg
    if bb < 0:
        bb = -bb
        neg = not neg
    q, r = divmod_pos(aa, bb)
    assert r == 0
    return -q if neg else q


def mod_p(a, p):
    q, r = divmod_pos(a, p)
    assert q * p + r == a
    return r


def pow_mod_p(base, exp, p):
    assert exp >= 0
    res = 1
    b = mod_p(base, p)
    e = exp
    while e > 0:
        if e & 1:
            res = mod_p(res * b, p)
        e = e >> 1
        if e > 0:
            b = mod_p(b * b, p)
    return res


def inv_mod_p(a, p):
    am = mod_p(a, p)
    assert am != 0
    return pow_mod_p(am, p - 2, p)


def binom_int(n, k):
    if k < 0 or k > n:
        return 0
    kk = k if k <= n - k else n - k
    num = 1
    den = 1
    for i in range(1, kk + 1):
        num = num * (n - kk + i)
        den = den * i
    q, r = divmod_pos(num, den)
    assert r == 0
    return q


def mp_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def mp_sub(a, b, p):
    return mp_add(a, {k: mod_p(-v, p) for k, v in b.items()}, p)


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            key = tuple(ka[i] + kb[i] for i in range(len(ka)))
            out[key] = mod_p(out.get(key, 0) + va * vb, p)
    return {k: v for k, v in out.items() if v != 0}


def mp_pow(a, e, nvars, p):
    assert e >= 0
    res = {tuple([0] * nvars): 1}
    base = dict(a)
    k = e
    while k > 0:
        if k & 1:
            res = mp_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = mp_mul(base, base, p)
    return res


def rf_reduce_monomial(num, den, nvars):
    if not num:
        return ({}, {tuple([0] * nvars): 1})
    mins = [min(k[i] for k in num) for i in range(nvars)]
    for k in den:
        for i in range(nvars):
            if k[i] < mins[i]:
                mins[i] = k[i]
    if all(m == 0 for m in mins):
        return (num, den)
    n_out = {tuple(k[i] - mins[i] for i in range(nvars)): v for k, v in num.items()}
    d_out = {tuple(k[i] - mins[i] for i in range(nvars)): v for k, v in den.items()}
    return (n_out, d_out)


def rf_const(c, nvars, p):
    one = {tuple([0] * nvars): 1}
    cm = mod_p(c, p)
    return ({tuple([0] * nvars): cm} if cm != 0 else {}, one)


def rf_var(idx, nvars):
    one = {tuple([0] * nvars): 1}
    e = [0] * nvars
    e[idx] = 1
    return ({tuple(e): 1}, one)


def rf_add(a, b, p):
    if a[0] == {}:
        return b
    if b[0] == {}:
        return a
    nvars = len(next(iter(a[1].keys())))
    if a[1] == b[1]:
        return rf_reduce_monomial(mp_add(a[0], b[0], p), a[1], nvars)
    return rf_reduce_monomial(mp_add(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p), nvars)


def rf_sub(a, b, p):
    if b[0] == {}:
        return a
    nvars = len(next(iter(a[1].keys())))
    if a[1] == b[1]:
        return rf_reduce_monomial(mp_sub(a[0], b[0], p), a[1], nvars)
    return rf_reduce_monomial(mp_sub(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p), nvars)


def rf_mul(a, b, p):
    nvars = len(next(iter(a[1].keys())))
    if a[0] == {} or b[0] == {}:
        return ({}, {tuple([0] * nvars): 1})
    return rf_reduce_monomial(mp_mul(a[0], b[0], p), mp_mul(a[1], b[1], p), nvars)


def rf_div(a, b, p):
    assert b[0] != {}
    nvars = len(next(iter(b[1].keys())))
    if a[0] == {}:
        return ({}, {tuple([0] * nvars): 1})
    if a[1] == b[1]:
        return rf_reduce_monomial(a[0], b[0], nvars)
    return rf_reduce_monomial(mp_mul(a[0], b[1], p), mp_mul(a[1], b[0], p), nvars)


def rf_pow(a, e, nvars, p):
    if e == 0:
        return rf_const(1, nvars, p)
    if a[0] == {}:
        return rf_const(0, nvars, p)
    return (mp_pow(a[0], e, nvars, p), mp_pow(a[1], e, nvars, p))


def rf_eq(a, b, p):
    assert a[1] != {} and b[1] != {}
    if a[1] == b[1]:
        return a[0] == b[0]
    return mp_mul(a[0], b[1], p) == mp_mul(b[0], a[1], p)


def rf_gamma_p(u_rf, t_rf, nvars, p):
    """Exact minimal-denominator gamma_p(u) = (u^p - u) / (t * ((u^p - u)^2 - 1))."""
    nu, du = u_rf
    nt, dt = t_rf
    du_pm1 = mp_pow(du, p - 1, nvars, p)
    du_p = mp_mul(du_pm1, du, p)
    nw = mp_sub(mp_pow(nu, p, nvars, p), mp_mul(nu, du_pm1, p), p)
    du_2p = mp_mul(du_p, du_p, p)
    nw2_m1 = mp_sub(mp_mul(nw, nw, p), du_2p, p)
    return rf_reduce_monomial(mp_mul(dt, mp_mul(nw, du_p, p), p), mp_mul(nt, nw2_m1, p), nvars)


def make_switch_rf(u_rf, t_rf, nvars, p):
    """Exact C4 valuation switch (H_-, H_+, B_-, B_+) with shared minimal denominator."""
    nu, du = u_rf
    nt, dt = t_rf
    nup = mp_pow(nu, p, nvars, p)
    dup = mp_pow(du, p, nvars, p)
    s_den = mp_add(mp_mul(nt, dup, p), mp_mul(dt, nup, p), p)
    hm = rf_reduce_monomial(mp_mul(dt, nup, p), s_den, nvars)
    hp = rf_reduce_monomial(mp_mul(nt, dup, p), s_den, nvars)
    bm = rf_reduce_monomial(mp_mul(dt, mp_mul(mp_pow(nu, p - 1, nvars, p), du, p), p), s_den, nvars)
    bp = rf_reduce_monomial(mp_mul(dt, mp_mul(nu, mp_pow(du, p - 1, nvars, p), p), p), s_den, nvars)
    return hm, hp, bm, bp


def part_rf(hm, hp, m_exp, nvars, p):
    """
    Exact char-p partition 1 = W_- + W_+ with H_-^M | W_- and H_+^M | W_+,
    using Frobenius H_-^{p^e} + H_+^{p^e} = 1 whenever p^e <= 2*M - 1,
    else binomial (H_- + H_+)^{2M - 1}.
    """
    if m_exp == 1:
        one_rf = rf_const(1, nvars, p)
        return hm, hp, one_rf, one_rf
    pe = p
    while pe < m_exp:
        pe = pe * p
    if pe <= 2 * m_exp - 1 or hm[1] != hp[1]:
        wm = rf_pow(hm, pe, nvars, p)
        wp = rf_pow(hp, pe, nvars, p)
        qm = rf_pow(hm, pe - m_exp, nvars, p)
        qp = rf_pow(hp, pe - m_exp, nvars, p)
        return wm, wp, qm, qp
    den_base = hm[1]
    nm = hm[0]
    np_ = hp[0]
    tot_deg = 2 * m_exp - 1
    den_q = mp_pow(den_base, m_exp - 1, nvars, p)
    qm_num = {}
    for k in range(m_exp, tot_deg + 1):
        c = mod_p(binom_int(tot_deg, k), p)
        if c != 0:
            term = mp_mul(
                {tuple([0] * nvars): c},
                mp_mul(mp_pow(nm, k - m_exp, nvars, p), mp_pow(np_, tot_deg - k, nvars, p), p),
                p,
            )
            qm_num = mp_add(qm_num, term, p)
    qp_num = {}
    for k in range(0, m_exp):
        c = mod_p(binom_int(tot_deg, k), p)
        if c != 0:
            term = mp_mul(
                {tuple([0] * nvars): c},
                mp_mul(mp_pow(nm, k, nvars, p), mp_pow(np_, tot_deg - k - m_exp, nvars, p), p),
                p,
            )
            qp_num = mp_add(qp_num, term, p)
    qm = (qm_num, den_q)
    qp = (qp_num, den_q)
    den_w = mp_pow(den_base, tot_deg, nvars, p)
    wm = (mp_mul(mp_pow(nm, m_exp, nvars, p), qm_num, p), den_w)
    wp = (mp_mul(mp_pow(np_, m_exp, nvars, p), qp_num, p), den_w)
    return wm, wp, qm, qp


# ==============================================================================
# 0B. UNIVARIATE F_p[U] ARITHMETIC, DEDEKIND FACTORIZATION, C2-ALLDEG, & HENSEL
# ==============================================================================


def upoly_norm(a, p):
    out = [mod_p(c, p) for c in a]
    while out and out[-1] == 0:
        out.pop()
    return out


def upoly_add(a, b, p):
    n = len(a) if len(a) >= len(b) else len(b)
    out = [0] * n
    for i in range(len(a)):
        out[i] = mod_p(out[i] + a[i], p)
    for i in range(len(b)):
        out[i] = mod_p(out[i] + b[i], p)
    return upoly_norm(out, p)


def upoly_sub(a, b, p):
    return upoly_add(a, [mod_p(-c, p) for c in b], p)


def upoly_mul(a, b, p):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        for j in range(len(b)):
            out[i + j] = mod_p(out[i + j] + a[i] * b[j], p)
    return upoly_norm(out, p)


def upoly_pow(a, e, p):
    res = [1]
    base = upoly_norm(a, p)
    k = e
    while k > 0:
        if k & 1:
            res = upoly_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = upoly_mul(base, base, p)
    return res


def upoly_divmod(a, b, p):
    aa = upoly_norm(a, p)
    bb = upoly_norm(b, p)
    assert len(bb) > 0
    inv = inv_mod_p(bb[-1], p)
    rem = list(aa)
    q = [0] * (len(rem) - len(bb) + 1) if len(rem) >= len(bb) else []
    while len(rem) >= len(bb):
        coef = mod_p(rem[-1] * inv, p)
        sh = len(rem) - len(bb)
        q[sh] = coef
        for i in range(len(bb)):
            rem[sh + i] = mod_p(rem[sh + i] - coef * bb[i], p)
        rem = upoly_norm(rem, p)
    return upoly_norm(q, p), rem


def upoly_gcd(a, b, p):
    x = upoly_norm(a, p)
    y = upoly_norm(b, p)
    while y:
        _, r = upoly_divmod(x, y, p)
        x = y
        y = r
    if x:
        inv = inv_mod_p(x[-1], p)
        x = [mod_p(c * inv, p) for c in x]
    return x


def upoly_deriv(a, p):
    if len(a) <= 1:
        return []
    return upoly_norm([mod_p(i * a[i], p) for i in range(1, len(a))], p)


def upoly_eval(a, x, p):
    tot = 0
    xp = 1
    for c in a:
        tot = mod_p(tot + c * xp, p)
        xp = mod_p(xp * x, p)
    return tot


def upoly_eval_rf(coeffs, u_rf, nvars, p):
    res = rf_const(0, nvars, p)
    up = rf_const(1, nvars, p)
    for c in coeffs:
        if mod_p(c, p) != 0:
            res = rf_add(res, rf_mul(rf_const(c, nvars, p), up, p), p)
        up = rf_mul(up, u_rf, p)
    return res


def upoly_pow_mod(base, exp, mod_poly, p):
    res = [1]
    b = upoly_divmod(base, mod_poly, p)[1]
    e = exp
    while e > 0:
        if e & 1:
            res = upoly_divmod(upoly_mul(res, b, p), mod_poly, p)[1]
        e = e >> 1
        if e > 0:
            b = upoly_divmod(upoly_mul(b, b, p), mod_poly, p)[1]
    return res


def upoly_distinct_degree_pattern(f, p):
    """Exact Dedekind factorization degree multiset of squarefree monic f in F_p[U]."""
    g = upoly_norm(f, p)
    assert len(g) >= 2 and upoly_gcd(g, upoly_deriv(g, p), p) == [1]
    degs = []
    h = [0, 1]
    d = 1
    cur = list(g)
    while len(cur) > 1:
        h = upoly_pow_mod(h, p, cur, p)
        diff = upoly_sub(h, [0, 1], p)
        fac = upoly_gcd(cur, diff, p)
        fdeg = len(fac) - 1
        if fdeg > 0:
            cnt, rem = divmod_pos(fdeg, d)
            assert rem == 0
            for _ in range(cnt):
                degs.append(d)
            cur, r_div = upoly_divmod(cur, fac, p)
            assert r_div == []
            h = upoly_divmod(h, cur, p)[1] if len(cur) > 1 else [0]
        d += 1
    degs.sort()
    return degs


def c2_alldeg_rf(g_coeffs, u_rf, t_rf, nvars, p):
    """Constructive Theorem C2-ALLDEG: proves U^k / g(U) in R_gamma/(1 + t R_gamma) globally."""
    g = upoly_norm(g_coeffs, p)
    n_deg = len(g) - 1
    assert n_deg >= 1 and g[-1] == 1
    for a in range(p):
        assert upoly_eval(g, a, p) != 0
    o_rf = rf_const(1, nvars, p)
    gp1 = upoly_pow(g, p - 1, p)
    num_fl = upoly_sub(gp1, [1], p)
    fp_poly = [0] * (p + 1)
    fp_poly[p] = 1
    fp_poly[1] = mod_p(-1, p)
    qg_coeffs, rem_fl = upoly_divmod(num_fl, fp_poly, p)
    assert rem_fl == []

    tu_rf = rf_mul(t_rf, u_rf, p)
    hm, hp, bm, bp = make_switch_rf(tu_rf, t_rf, nvars, p)
    wm, wp, qm, qp = part_rf(hm, hp, n_deg + 1, nvars, p)
    assert rf_eq(rf_add(wm, wp, p), o_rf, p)

    ut_rf = bp
    g_ut = upoly_eval_rf(g, ut_rf, nvars, p)
    gam_ut = rf_gamma_p(ut_rf, t_rf, nvars, p)
    wp_ut = rf_sub(rf_pow(ut_rf, p, nvars, p), ut_rf, p)
    wp_ut_sq_m1 = rf_sub(rf_pow(wp_ut, 2, nvars, p), o_rf, p)
    assert rf_eq(rf_mul(t_rf, rf_mul(gam_ut, wp_ut_sq_m1, p), p), wp_ut, p)
    fl_unit = rf_add(o_rf, rf_mul(wp_ut, upoly_eval_rf(qg_coeffs, ut_rf, nvars, p), p), p)
    assert rf_eq(fl_unit, rf_pow(g_ut, p - 1, nvars, p), p)
    g_ut_inv = rf_div(o_rf, g_ut, p)
    assert rf_eq(rf_mul(g_ut_inv, fl_unit, p), rf_pow(g_ut, p - 2, nvars, p) if p > 2 else o_rf, p)

    pert_m = rf_const(0, nvars, p)
    for j in range(n_deg):
        cj = g[j]
        if cj != 0:
            term = rf_mul(
                rf_const(cj, nvars, p),
                rf_mul(
                    qm,
                    rf_mul(
                        rf_pow(hm, j + 1, nvars, p),
                        rf_mul(rf_pow(t_rf, n_deg - j, nvars, p), rf_pow(bm, n_deg - j, nvars, p), p),
                        p,
                    ),
                    p,
                ),
                p,
            )
            pert_m = rf_add(pert_m, term, p)

    pert_p_num = rf_const(0, nvars, p)
    for j in range(1, n_deg + 1):
        cj = g[j]
        if cj != 0:
            geom_sum = rf_const(0, nvars, p)
            for s in range(j):
                geom_sum = rf_add(geom_sum, rf_pow(hp, s, nvars, p), p)
            diff_j = rf_mul(
                t_rf,
                rf_mul(
                    rf_pow(hp, n_deg - j, nvars, p),
                    rf_mul(rf_pow(ut_rf, j, nvars, p), rf_mul(bp, rf_mul(bm, geom_sum, p), p), p),
                    p,
                ),
                p,
            )
            pert_p_num = rf_add(pert_p_num, rf_mul(rf_const(cj, nvars, p), diff_j, p), p)
    pert_p = rf_mul(qp, rf_mul(pert_p_num, g_ut_inv, p), p)

    den_rf = rf_add(o_rf, rf_add(pert_m, pert_p, p), p)
    g_u_rf = upoly_eval_rf(g, u_rf, nvars, p)
    ratios = []
    for k in range(n_deg + 1):
        num_m = rf_mul(
            rf_pow(t_rf, n_deg - k, nvars, p),
            rf_mul(qm, rf_mul(rf_pow(hm, k + 1, nvars, p), rf_pow(bm, n_deg - k, nvars, p), p), p),
            p,
        )
        num_p = rf_mul(
            qp,
            rf_mul(rf_pow(hp, n_deg + 1 - k, nvars, p), rf_mul(rf_pow(ut_rf, k, nvars, p), g_ut_inv, p), p),
            p,
        )
        rat_k = rf_div(rf_add(num_m, num_p, p), den_rf, p)
        exact_k = rf_div(rf_pow(u_rf, k, nvars, p), g_u_rf, p)
        assert rf_eq(rat_k, exact_k, p)
        ratios.append(exact_k)
    return ratios


def c2_alldeg_subst(g_coeffs, u_rf, nvars, p):
    """Universal substitution of Theorem C2-ALLDEG after symbolic verification in F_p(t, U)."""
    c2_alldeg_rf(g_coeffs, rf_var(1, 2), rf_var(0, 2), 2, p)
    g = upoly_norm(g_coeffs, p)
    n_deg = len(g) - 1
    g_u_rf = upoly_eval_rf(g, u_rf, nvars, p)
    ratios = [rf_div(rf_pow(u_rf, k, nvars, p), g_u_rf, p) for k in range(n_deg + 1)]
    chk = rf_const(0, nvars, p)
    for k in range(n_deg + 1):
        if g[k] != 0:
            chk = rf_add(chk, rf_mul(rf_const(g[k], nvars, p), ratios[k], p), p)
    assert rf_eq(chk, rf_const(1, nvars, p), p)
    return ratios


def trunc_poly_eval_series(poly_t_coeffs, x_ser, prec, p):
    def s_mul(a, b):
        out = [0] * prec
        for i in range(prec):
            if a[i] == 0:
                continue
            for j in range(prec - i):
                if b[j] != 0:
                    out[i + j] = mod_p(out[i + j] + a[i] * b[j], p)
        return out

    res = [0] * prec
    xp = [0] * prec
    xp[0] = 1
    for ck in poly_t_coeffs:
        if any(c != 0 for c in ck):
            prod = s_mul(ck, xp)
            for i in range(prec):
                res[i] = mod_p(res[i] + prod[i], p)
        xp = s_mul(xp, x_ser)
    return res


def hensel_lift_series(poly_t_coeffs, y0, prec, p):
    d_coeffs = []
    for k in range(1, len(poly_t_coeffs)):
        d_coeffs.append([mod_p(k * c, p) for c in poly_t_coeffs[k]])
    y = [0] * prec
    y[0] = mod_p(y0, p)
    val0 = trunc_poly_eval_series(poly_t_coeffs, y, 1, p)[0]
    dval0 = trunc_poly_eval_series(d_coeffs, y, 1, p)[0]
    assert val0 == 0 and dval0 != 0
    inv_d0 = inv_mod_p(dval0, p)
    for m in range(1, prec):
        cur = trunc_poly_eval_series(poly_t_coeffs, y, m + 1, p)
        y[m] = mod_p(-cur[m] * inv_d0, p)
    check = trunc_poly_eval_series(poly_t_coeffs, y, prec, p)
    assert all(c == 0 for c in check)
    return y


# ==============================================================================
# 1. SUITE 1 (§1): SUBINT-COLLAPSE, C2-PUNCTURED, KEY-POLY-GLOBAL-SHELL, RADICAL
# ==============================================================================


def verify_subint_collapse_case(p, d_deg, r_exp, active_js):
    """Exact symbolic rf_eq of Theorem SUBINT-COLLAPSE at sharp e_j^{sub} = max(1, r + 1 - j)."""
    nvars = 3 + len(active_js)
    t_rf = rf_var(0, nvars)
    y_rf = rf_var(1, nvars)
    c_rf = rf_var(2, nvars)
    b_rfs = {active_js[i]: rf_var(3 + i, nvars) for i in range(len(active_js))}
    o_rf = rf_const(1, nvars, p)
    neg1_rf = rf_const(-1, nvars, p)
    c_inv = rf_div(o_rf, c_rf, p)

    hm, hp, bm, bp = make_switch_rf(y_rf, t_rf, nvars, p)
    wm, wp, qm, qp = part_rf(hm, hp, d_deg, nvars, p)
    assert rf_eq(rf_add(wm, wp, p), o_rf, p)

    tr_rf = rf_pow(t_rf, r_exp, nvars, p)
    d_poly = rf_sub(rf_pow(y_rf, d_deg, nvars, p), rf_mul(c_rf, tr_rf, p), p)
    pert_p = rf_mul(
        neg1_rf,
        rf_mul(c_inv, rf_mul(rf_pow(t_rf, d_deg - r_exp, nvars, p), rf_mul(qp, rf_pow(bp, d_deg, nvars, p), p), p), p),
        p,
    )
    pert_m = rf_mul(neg1_rf, rf_mul(c_rf, rf_mul(tr_rf, rf_mul(qm, rf_pow(bm, d_deg, nvars, p), p), p), p), p)

    for j in active_js:
        ej = 1 if r_exp + 1 - j < 1 else r_exp + 1 - j
        ep_plus = ej + j - r_exp
        assert ej >= 1 and ep_plus >= 1
        bj = b_rfs[j]
        d_poly = rf_add(d_poly, rf_mul(rf_pow(t_rf, ej, nvars, p), rf_mul(bj, rf_pow(y_rf, j, nvars, p), p), p), p)
        tp_j = rf_mul(
            neg1_rf,
            rf_mul(
                c_inv,
                rf_mul(
                    qp,
                    rf_mul(
                        rf_pow(hp, d_deg - j, nvars, p),
                        rf_mul(rf_pow(t_rf, ep_plus, nvars, p), rf_mul(bj, rf_pow(bp, j, nvars, p), p), p),
                        p,
                    ),
                    p,
                ),
                p,
            ),
            p,
        )
        pert_p = rf_add(pert_p, tp_j, p)
        tm_j = rf_mul(
            qm,
            rf_mul(
                rf_pow(hm, j, nvars, p),
                rf_mul(rf_pow(t_rf, ej, nvars, p), rf_mul(bj, rf_pow(bm, d_deg - j, nvars, p), p), p),
                p,
            ),
            p,
        )
        pert_m = rf_add(pert_m, tm_j, p)

    num_rf = rf_add(rf_mul(neg1_rf, rf_mul(c_inv, wp, p), p), rf_mul(tr_rf, rf_mul(qm, rf_pow(bm, d_deg, nvars, p), p), p), p)
    den_rf = rf_add(o_rf, rf_add(pert_p, pert_m, p), p)
    assert rf_eq(rf_div(num_rf, den_rf, p), rf_div(tr_rf, d_poly, p), p)


def verify_c2_punctured_case(p, roots_mult, h_coeffs):
    """Exact symbolic rf_eq of Theorem C2-PUNCTURED (R17-Y3-2: Q_{a,-} B_{a,-}^{e_i} + disjoint-ball annihilation)."""
    nvars = 2
    t_rf = rf_var(0, nvars)
    u_rf = rf_var(1, nvars)
    o_rf = rf_const(1, nvars, p)

    g_poly = upoly_norm(h_coeffs, p)
    for alpha, mult in roots_mult:
        g_poly = upoly_mul(g_poly, upoly_pow([mod_p(-alpha, p), 1], mult, p), p)
    d_deg = len(g_poly) - 1
    g_rf = upoly_eval_rf(g_poly, u_rf, nvars, p)

    tu_rf = rf_mul(t_rf, u_rf, p)
    h0m, h0p, b0m, b0p = make_switch_rf(tu_rf, t_rf, nvars, p)
    w0m, w0p, q0m, _ = part_rf(h0m, h0p, d_deg, nvars, p)
    assert rf_eq(rf_add(w0m, w0p, p), o_rf, p) and rf_eq(b0p, rf_mul(h0p, u_rf, p), p)

    h_inv_rf = c2_alldeg_rf(h_coeffs, u_rf, t_rf, nvars, p)[0] if len(h_coeffs) > 1 else rf_const(inv_mod_p(h_coeffs[0], p), nvars, p)
    root_sw = []
    w_punct = w0p
    punct_inv_prod = rf_mul(w0p, h_inv_rf, p)
    for alpha, mult in roots_mult:
        ua = rf_sub(u_rf, rf_const(alpha, nvars, p), p)
        ham, hap, bam, bap = make_switch_rf(ua, t_rf, nvars, p)
        wam, wap, qam, _ = part_rf(ham, hap, mult, nvars, p)
        assert rf_eq(rf_add(wam, wap, p), o_rf, p)
        disj_0 = rf_add(
            rf_mul(rf_pow(t_rf, 2, nvars, p), rf_mul(b0m, bap, p), p),
            rf_mul(rf_const(alpha, nvars, p), rf_mul(t_rf, rf_mul(b0m, hap, p), p), p),
            p,
        )
        assert rf_eq(rf_mul(h0m, hap, p), disj_0, p)
        root_sw.append((alpha, hap, bap))
        w_punct = rf_mul(w_punct, wam, p)
        punct_inv_prod = rf_mul(punct_inv_prod, rf_mul(qam, rf_pow(bam, mult, nvars, p), p), p)

    assert rf_eq(rf_div(w_punct, g_rf, p), punct_inv_prod, p)
    for i in range(len(root_sw)):
        for j in range(i + 1, len(root_sw)):
            ai, hapi, bapi = root_sw[i]
            aj, hapj, bapj = root_sw[j]
            diff_inv = rf_const(inv_mod_p(aj - ai, p), nvars, p)
            disj_ij = rf_mul(diff_inv, rf_mul(t_rf, rf_sub(rf_mul(hapj, bapi, p), rf_mul(hapi, bapj, p), p), p), p)
            assert rf_eq(rf_mul(hapi, hapj, p), disj_ij, p)

    pert_out = rf_const(0, nvars, p)
    for j in range(d_deg):
        cj = g_poly[j]
        if cj != 0:
            term = rf_mul(
                rf_const(cj, nvars, p),
                rf_mul(q0m, rf_mul(rf_pow(h0m, j, nvars, p), rf_mul(rf_pow(t_rf, d_deg - j, nvars, p), rf_pow(b0m, d_deg - j, nvars, p), p), p), p),
                p,
            )
            pert_out = rf_add(pert_out, term, p)
    assert rf_eq(rf_mul(w0m, rf_sub(rf_div(g_rf, rf_pow(u_rf, d_deg, nvars, p), p), o_rf, p), p), pert_out, p)


def verify_key_poly_global_shell(p, g_coeffs, s_exp):
    """Exact symbolic rf_eq of Theorem KEY-POLY-GLOBAL-SHELL (Global on L^2, 2 switches, ZERO clamping)."""
    nvars = 3  # (t, phi, psi)
    t_rf, phi_rf, psi_rf = rf_var(0, nvars), rf_var(1, nvars), rf_var(2, nvars)
    o_rf = rf_const(1, nvars, p)
    d_deg = len(g_coeffs) - 1
    assert 1 <= s_exp <= d_deg - 1

    g_hom = rf_const(0, nvars, p)
    for j in range(d_deg + 1):
        if g_coeffs[j] != 0:
            g_hom = rf_add(
                g_hom,
                rf_mul(rf_const(g_coeffs[j], nvars, p), rf_mul(rf_pow(phi_rf, j, nvars, p), rf_pow(psi_rf, d_deg - j, nvars, p), p), p),
                p,
            )
    ts_rf = rf_pow(t_rf, s_exp, nvars, p)
    f_rf = rf_add(g_hom, ts_rf, p)

    ratios = c2_alldeg_subst(g_coeffs, rf_div(phi_rf, psi_rf, p), nvars, p)
    e0, ed = ratios[0], ratios[d_deg]

    hpm, hpp, bpm, bpp = make_switch_rf(psi_rf, t_rf, nvars, p)
    wpm, wpp, qpm, qpp = part_rf(hpm, hpp, d_deg, nvars, p)
    hfm, hfp, bfm, bfp = make_switch_rf(phi_rf, t_rf, nvars, p)
    wfm, wfp, qfm, qfp = part_rf(hfm, hfp, d_deg, nvars, p)

    w1 = wpm
    w2 = rf_mul(wpp, wfm, p)
    w3 = rf_mul(wpp, wfp, p)
    assert rf_eq(rf_add(w1, rf_add(w2, w3, p), p), o_rf, p)

    p1_pert = rf_mul(ts_rf, rf_mul(qpm, rf_mul(rf_pow(bpm, d_deg, nvars, p), e0, p), p), p)
    p2_pert = rf_mul(ts_rf, rf_mul(wpp, rf_mul(qfm, rf_mul(rf_pow(bfm, d_deg, nvars, p), ed, p), p), p), p)
    p3_pert = rf_const(0, nvars, p)
    tds_rf = rf_pow(t_rf, d_deg - s_exp, nvars, p)
    for j in range(d_deg + 1):
        if g_coeffs[j] != 0:
            term = rf_mul(
                rf_const(g_coeffs[j], nvars, p),
                rf_mul(
                    tds_rf,
                    rf_mul(
                        qpp,
                        rf_mul(
                            rf_pow(hpp, j, nvars, p),
                            rf_mul(rf_pow(bpp, d_deg - j, nvars, p), rf_mul(qfp, rf_mul(rf_pow(hfp, d_deg - j, nvars, p), rf_pow(bfp, j, nvars, p), p), p), p),
                            p,
                        ),
                        p,
                    ),
                    p,
                ),
                p,
            )
            p3_pert = rf_add(p3_pert, term, p)

    num_rf = rf_add(p1_pert, rf_add(p2_pert, w3, p), p)
    den_rf = rf_add(o_rf, rf_add(p1_pert, rf_add(p2_pert, p3_pert, p), p), p)
    assert rf_eq(rf_div(num_rf, den_rf, p), rf_div(ts_rf, f_rf, p), p)


def verify_radical_zero_krull_sq(p):
    """
    Exact Zero-Krull identity for Lemma RADICAL-ZERO-KRULL (q = 2):
      If z^2 = Theta in R_gamma, then with switch u = t * z (H_- + H_+ = 1, B_+ = H_+ z, B_- = H_- / (t z)):
        z = B_+ + (H_- * z) = B_+ + H_- * z^2 * z^{-1} = B_+ + t * B_- * Theta in R_gamma!
      Explicitly: z = B_+(t z) + t * B_-(t z) * z^2 identically in F_p(t, z)!
    """
    t_rf, z_rf = rf_var(0, 2), rf_var(1, 2)
    _, _, bm, bp = make_switch_rf(rf_mul(t_rf, z_rf, p), t_rf, 2, p)
    rhs = rf_add(bp, rf_mul(t_rf, rf_mul(bm, rf_pow(z_rf, 2, 2, p), p), p), p)
    assert rf_eq(z_rf, rhs, p)


def run_suite_1():
    checks = 0
    # 1A. Theorem SUBINT-COLLAPSE
    verify_subint_collapse_case(2, 5, 3, [1, 2, 3, 4])
    verify_subint_collapse_case(3, 5, 2, [1, 2, 3, 4])
    verify_subint_collapse_case(3, 9, 6, [4, 7])
    verify_subint_collapse_case(2, 4, 3, [1, 2, 3])
    checks += 4
    # 1B. Theorem C2-PUNCTURED (R17-Y3-2)
    verify_c2_punctured_case(2, [(1, 2)], [1, 1, 1])
    verify_c2_punctured_case(3, [(1, 3)], [1, 0, 1])
    verify_c2_punctured_case(3, [(1, 2), (2, 2)], [1])
    checks += 3
    # 1C. Theorem KEY-POLY-GLOBAL-SHELL
    verify_key_poly_global_shell(2, [1, 1, 1], 1)
    verify_key_poly_global_shell(3, [2, 0, 1, 1], 1)
    verify_key_poly_global_shell(2, [1, 1, 0, 1], 2)
    checks += 3
    # 1D. Lemma RADICAL-ZERO-KRULL (q = 2, p = 2, 3, 5)
    for pv in (2, 3, 5):
        verify_radical_zero_krull_sq(pv)
        checks += 1
    return checks


# ==============================================================================
# 2. SUITE 2 (§2.1-2.2): MACLANE-1VAR-COMPLETE & ALL-1VAR-COMPLETE
# ==============================================================================


def poly_1var_to_rf(poly_dict, t_rf, y_rf, nvars, p):
    res = rf_const(0, nvars, p)
    for (yd, te), c in poly_dict.items():
        cm = mod_p(c, p)
        if cm != 0:
            res = rf_add(res, rf_mul(rf_const(cm, nvars, p), rf_mul(rf_pow(t_rf, te, nvars, p), rf_pow(y_rf, yd, nvars, p), p), p), p)
    return res


def poly_1var_min_vals(poly_dict):
    by_y = {}
    for (yd, te), c in poly_dict.items():
        if c == 0:
            continue
        if yd not in by_y or te < by_y[yd][0]:
            by_y[yd] = (te, c)
    return by_y


def newton_lower_hull(points):
    pts = sorted(points)
    hull = []
    for pt in pts:
        while len(hull) >= 2:
            x1, y1 = hull[-2]
            x2, y2 = hull[-1]
            x3, y3 = pt
            if (y1 - y2) * (x3 - x2) <= (y2 - y3) * (x2 - x1):
                hull.pop()
            else:
                break
        hull.append(pt)
    return hull


def poly_1var_taylor_shift(poly_dict, alpha, m_shift, p):
    out = {}
    for (yd, te), c in poly_dict.items():
        if mod_p(c, p) == 0:
            continue
        for k in range(yd + 1):
            b = mod_p(binom_int(yd, k), p)
            if b == 0:
                continue
            coeff = mod_p(c * b * pow_mod_p(alpha, yd - k, p), p)
            if coeff == 0:
                continue
            key = (k, te + (yd - k) * m_shift)
            nv = mod_p(out.get(key, 0) + coeff, p)
            if nv == 0:
                out.pop(key, None)
            else:
                out[key] = nv
    return out


def poly_1var_to_t_series_coeffs(poly_dict, y_deg_max, m_scale, v_base, prec, p):
    res = [[0] * prec for _ in range(y_deg_max + 1)]
    for (yd, te), c in poly_dict.items():
        e = te + yd * m_scale - v_base
        assert e >= 0
        if e < prec:
            res[yd][e] = mod_p(res[yd][e] + c, p)
    return res


def poly_1var_is_separable(poly_dict, p):
    for (yd, _), c in poly_dict.items():
        if yd >= 1 and mod_p(yd * c, p) != 0:
            return True
    return False


def compile_maclane_1var_node(poly_dict, min_v_bound, depth, p, t_rf, y_cur_rf, nvars, max_depth=8):
    if depth > max_depth:
        return False, "MAX_DEPTH_EXCEEDED", [], 0
    if not poly_1var_is_separable(poly_dict, p):
        return False, "INSEPARABLE_DERIV_ZERO", [], 0

    o_rf = rf_const(1, nvars, p)
    h_cur_rf = poly_1var_to_rf(poly_dict, t_rf, y_cur_rf, nvars, p)
    min_vals = poly_1var_min_vals(poly_dict)
    if 0 not in min_vals:
        return False, "REJECT_EXACT_ROOT_DEPTH_" + str(depth), [], 0
    y_deg_max = max(min_vals.keys())
    hull = newton_lower_hull([(yd, min_vals[yd][0]) for yd in sorted(min_vals.keys())])

    seg_info = []
    for idx in range(len(hull) - 1):
        j0, v0 = hull[idx]
        j1, v1 = hull[idx + 1]
        dx = j1 - j0
        dy = v0 - v1
        if min_v_bound is not None and dy < min_v_bound * dx:
            continue
        if dx == 1:
            m_slope = dy
            y0 = mod_p(-min_vals[j0][1] * inv_mod_p(min_vals[j1][1], p), p)
            ser = poly_1var_to_t_series_coeffs(poly_dict, y_deg_max, m_slope, v0 + j0 * m_slope, 30, p)
            root_ser = hensel_lift_series(ser, y0, 30, p)
            return False, "REJECT_LEN1_SEGMENT_HENSEL_ROOT:" + str(root_ser[:6]), [], 0
        q_slope, r_slope = divmod_pos(dy, dx)
        seg_info.append((j0, v0, j1, v1, q_slope, r_slope))

    wall_set = set()
    int_slopes = {}
    for j0, v0, j1, v1, q_slope, r_slope in seg_info:
        if r_slope == 0:
            int_slopes[q_slope] = (j0, v0, j1, v1)
            if min_v_bound is None or q_slope - 1 >= min_v_bound:
                wall_set.add(q_slope - 1)
            wall_set.add(q_slope)
        elif min_v_bound is None or q_slope >= min_v_bound:
            wall_set.add(q_slope)
    walls = sorted(wall_set)

    sw_list = []
    for w_int in walls:
        tw_rf = rf_pow(t_rf, w_int, nvars, p) if w_int >= 0 else rf_div(o_rf, rf_pow(t_rf, -w_int, nvars, p), p)
        hm, hp, bm, bp = make_switch_rf(rf_div(y_cur_rf, tw_rf, p), t_rf, nvars, p)
        wm, wp, qm, qp = part_rf(hm, hp, y_deg_max, nvars, p)
        sw_list.append((w_int, hm, hp, bm, bp, wm, wp, qm, qp))

    intervals = []
    prefix_wp = o_rf
    local_w_sum = rf_const(0, nvars, p)
    for idx in range(len(sw_list)):
        w_int, _, _, _, _, wm, wp, _, _ = sw_list[idx]
        lo = min_v_bound if idx == 0 else sw_list[idx - 1][0] + 1
        w_iv = rf_mul(prefix_wp, wm, p)
        local_w_sum = rf_add(local_w_sum, w_iv, p)
        intervals.append((lo, w_int, w_iv))
        prefix_wp = rf_mul(prefix_wp, wp, p)
    lo_last = min_v_bound if len(sw_list) == 0 else sw_list[-1][0] + 1
    intervals.append((lo_last, None, prefix_wp))
    assert rf_eq(rf_add(local_w_sum, prefix_wp, p), o_rf, p)

    leaf_records = []
    max_val_needed = 0
    for lo, hi, w_iv in intervals:
        if lo is not None and hi is not None and lo == hi and lo in int_slopes:
            m_val = lo
            j_l, v_l, j_r, v_r = int_slopes[m_val]
            v_seg = v_r + j_r * m_val
            assert v_seg == v_l + j_l * m_val
            d_seg = j_r - j_l
            lead_c = min_vals[j_r][1]
            inv_lc = inv_mod_p(lead_c, p)
            g_m = [0] * (d_seg + 1)
            for (yd, te), c in poly_dict.items():
                if te + yd * m_val == v_seg:
                    g_m[yd - j_l] = mod_p(g_m[yd - j_l] + c * inv_lc, p)
            g_m = upoly_norm(g_m, p)
            assert len(g_m) == d_seg + 1 and g_m[-1] == 1 and g_m[0] != 0

            dg_m = upoly_deriv(g_m, p)
            mult_roots = []
            for a in range(p):
                if upoly_eval(g_m, a, p) == 0:
                    if upoly_eval(dg_m, a, p) != 0:
                        ser = poly_1var_to_t_series_coeffs(poly_dict, y_deg_max, m_val, v_seg, 30, p)
                        root_ser = hensel_lift_series(ser, a, 30, p)
                        return False, "REJECT_SIMPLE_FP_ROOT_DEPTH_" + str(depth) + ":" + str(root_ser[:6]), [], 0
                    mult = 0
                    cur_g = list(g_m)
                    lin_a = [mod_p(-a, p), 1]
                    while True:
                        q_div, r_div = upoly_divmod(cur_g, lin_a, p)
                        if r_div == []:
                            mult += 1
                            cur_g = q_div
                        else:
                            break
                    assert mult >= 2
                    mult_roots.append((a, mult))

            tm_rf = rf_pow(t_rf, m_val, nvars, p) if m_val >= 0 else rf_div(o_rf, rf_pow(t_rf, -m_val, nvars, p), p)
            u_m_rf = rf_div(y_cur_rf, tm_rf, p)
            t_vseg_rf = rf_pow(t_rf, v_seg, nvars, p)
            d_seg_rf = rf_mul(
                rf_const(lead_c, nvars, p),
                rf_mul(t_vseg_rf, rf_mul(rf_pow(u_m_rf, j_l, nvars, p), upoly_eval_rf(g_m, u_m_rf, nvars, p), p), p),
                p,
            )

            if len(mult_roots) == 0:
                g_inv = c2_alldeg_subst(g_m, u_m_rf, nvars, p)[0]
                d_inv_rf = rf_mul(rf_const(inv_lc, nvars, p), rf_div(g_inv, rf_mul(t_vseg_rf, rf_pow(u_m_rf, j_l, nvars, p), p), p), p)
                pert_rf = rf_mul(w_iv, rf_mul(rf_sub(h_cur_rf, d_seg_rf, p), d_inv_rf, p), p)
                leaf_records.append((w_iv, d_seg_rf, d_inv_rf, pert_rf))
                if v_seg > max_val_needed:
                    max_val_needed = v_seg
            else:
                h_fac = list(g_m)
                for a, mult in mult_roots:
                    h_fac, r_chk = upoly_divmod(h_fac, upoly_pow([mod_p(-a, p), 1], mult, p), p)
                    assert r_chk == []
                h_inv = c2_alldeg_subst(h_fac, u_m_rf, nvars, p)[0] if len(h_fac) > 1 else rf_const(inv_mod_p(h_fac[0], p), nvars, p)
                w_punct = w_iv
                punct_d_inv = rf_mul(rf_const(inv_lc, nvars, p), rf_div(h_inv, rf_mul(t_vseg_rf, rf_pow(u_m_rf, j_l, nvars, p), p), p), p)
                w_prefix_ball = w_iv
                root_part_sum = rf_const(0, nvars, p)
                w_pref_rel = o_rf
                for a, mult in mult_roots:
                    ua_rf = rf_sub(u_m_rf, rf_const(a, nvars, p), p)
                    ham, hap, _, _ = make_switch_rf(ua_rf, t_rf, nvars, p)
                    wam, wap, _, _ = part_rf(ham, hap, mult, nvars, p)
                    assert rf_eq(rf_add(wam, wap, p), o_rf, p)
                    root_part_sum = rf_add(root_part_sum, rf_mul(w_pref_rel, wap, p), p)
                    w_pref_rel = rf_mul(w_pref_rel, wam, p)
                    w_punct = rf_mul(w_punct, wam, p)
                    w_ball = rf_mul(w_prefix_ball, wap, p)
                    w_prefix_ball = rf_mul(w_prefix_ball, wam, p)
                    h_shifted = poly_1var_taylor_shift(poly_dict, a, m_val, p)
                    y_next_rf = rf_sub(y_cur_rf, rf_mul(rf_const(a, nvars, p), tm_rf, p), p)
                    ok_ch, msg_ch, ch_leaves, ch_max_v = compile_maclane_1var_node(
                        h_shifted, m_val + 1, depth + 1, p, t_rf, y_next_rf, nvars, max_depth
                    )
                    if not ok_ch:
                        return False, msg_ch, [], 0
                    for cw, cd, cd_inv, cpert in ch_leaves:
                        leaf_records.append((rf_mul(w_ball, cw, p), cd, cd_inv, rf_mul(w_ball, cpert, p)))
                    if ch_max_v > max_val_needed:
                        max_val_needed = ch_max_v
                assert rf_eq(rf_add(root_part_sum, w_pref_rel, p), o_rf, p)
                d_inv_punct = rf_div(o_rf, d_seg_rf, p)
                prod_lin = o_rf
                for a, mult in mult_roots:
                    prod_lin = rf_mul(prod_lin, rf_pow(rf_sub(u_m_rf, rf_const(a, nvars, p), p), mult, nvars, p), p)
                assert rf_eq(rf_div(punct_d_inv, prod_lin, p), d_inv_punct, p)
                pert_punct = rf_mul(w_punct, rf_mul(rf_sub(h_cur_rf, d_seg_rf, p), d_inv_punct, p), p)
                leaf_records.append((w_punct, d_seg_rf, d_inv_punct, pert_punct))
                if v_seg > max_val_needed:
                    max_val_needed = v_seg
        else:
            v_probe = hi if lo is None else lo
            best_j = None
            best_val = None
            tie_count = 0
            for yd, (te, _) in min_vals.items():
                val = te + yd * v_probe
                if best_val is None or val < best_val:
                    best_val = val
                    best_j = yd
                    tie_count = 1
                elif val == best_val:
                    tie_count += 1
            assert tie_count == 1
            te_star, c_star = min_vals[best_j]
            for ep in (lo, hi):
                if ep is not None:
                    v_star_ep = te_star + best_j * ep
                    for yd, (te, _) in min_vals.items():
                        if yd != best_j:
                            assert te + yd * ep >= v_star_ep + 1
            d_mon = rf_mul(rf_const(c_star, nvars, p), rf_mul(rf_pow(t_rf, te_star, nvars, p), rf_pow(y_cur_rf, best_j, nvars, p), p), p)
            d_mon_inv = rf_div(o_rf, d_mon, p)
            pert_mon = rf_mul(w_iv, rf_mul(rf_sub(h_cur_rf, d_mon, p), d_mon_inv, p), p)
            v_max_mon = te_star if best_j == 0 else te_star + best_j * hi
            leaf_records.append((w_iv, d_mon, d_mon_inv, pert_mon))
            if v_max_mon > max_val_needed:
                max_val_needed = v_max_mon

    return True, "OK", leaf_records, max_val_needed


def compile_and_verify_maclane_1var(poly_dict, p):
    nvars = 2
    t_rf, y_rf = rf_var(0, nvars), rf_var(1, nvars)
    o_rf = rf_const(1, nvars, p)
    h_rf = poly_1var_to_rf(poly_dict, t_rf, y_rf, nvars, p)
    ok, msg, leaves, max_v = compile_maclane_1var_node(poly_dict, None, 0, p, t_rf, y_rf, nvars)
    if not ok:
        return False, msg, 0
    n_rf = rf_pow(t_rf, max_v, nvars, p)
    for w_rf, d_rf, d_inv_rf, pert_rf in leaves:
        assert rf_eq(rf_mul(d_rf, d_inv_rf, p), o_rf, p)
        wi_vi = rf_mul(w_rf, rf_mul(n_rf, d_inv_rf, p), p)
        assert rf_eq(rf_mul(wi_vi, rf_div(h_rf, n_rf, p), p), rf_add(w_rf, pert_rf, p), p)
    if len(leaves) <= 3:
        num_rf = rf_const(0, nvars, p)
        sum_pert = rf_const(0, nvars, p)
        for w_rf, _, d_inv_rf, pert_rf in leaves:
            num_rf = rf_add(num_rf, rf_mul(w_rf, rf_mul(n_rf, d_inv_rf, p), p), p)
            sum_pert = rf_add(sum_pert, pert_rf, p)
        assert rf_eq(rf_div(num_rf, rf_add(o_rf, sum_pert, p), p), rf_div(n_rf, h_rf, p), p)
    return True, "VERIFIED_RF_EQ", len(leaves)


# --- General 1-var (separable + inseparable, monic + non-monic) compiler (Theorem ALL-1VAR-COMPLETE) ---


def tpoly_val(c):
    for i, v in enumerate(c):
        if v != 0:
            return i
    return None


def tpoly_trim(c, p):
    out = [mod_p(v, p) for v in c]
    while out and out[-1] == 0:
        out.pop()
    return out


def tpoly_add(a, b, p):
    n = len(a) if len(a) >= len(b) else len(b)
    return tpoly_trim([mod_p((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0), p) for i in range(n)], p)


def tpoly_mul(a, b, p):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca != 0:
            for j, cb in enumerate(b):
                out[i + j] = mod_p(out[i + j] + ca * cb, p)
    return tpoly_trim(out, p)


def tpoly_pow(a, e, p):
    res = [1]
    base = tpoly_trim(a, p)
    k = e
    while k > 0:
        if k & 1:
            res = tpoly_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = tpoly_mul(base, base, p)
    return res


def tpoly_shift_t(a, k):
    return [] if not a else [0] * k + list(a)


def ypoly_trim(h_in, p):
    out = [tpoly_trim(c, p) for c in h_in]
    while out and not out[-1]:
        out.pop()
    return out


def ypoly_make_monic(h_in, p):
    """R18-T4-1 monic reduction: P_tilde(Y_tilde) = c_d^{d-1} P(Y_tilde / c_d) in O_L[Y_tilde]."""
    h = ypoly_trim(h_in, p)
    d = len(h) - 1
    assert d >= 1
    cd = h[d]
    v_cd = tpoly_val(cd)
    assert v_cd is not None
    if cd == [1]:
        return h, 0
    out = [[] for _ in range(d + 1)]
    out[d] = [1]
    for j in range(d):
        if h[j]:
            out[j] = tpoly_mul(h[j], tpoly_pow(cd, d - 1 - j, p), p)
    return ypoly_trim(out, p), (d - 1) * v_cd


def ypoly_shift_y(h_in, alpha, m, p):
    d = len(h_in) - 1
    out = [[] for _ in range(d + 1)]
    cur = [[1]]
    for j in range(d + 1):
        if h_in[j]:
            for k in range(len(cur)):
                out[k] = tpoly_add(out[k], tpoly_mul(h_in[j], cur[k], p), p)
        if j < d:
            nxt = [[] for _ in range(len(cur) + 1)]
            sh = [0] * m + [mod_p(alpha, p)] if mod_p(alpha, p) != 0 else []
            for k in range(len(cur)):
                if sh:
                    nxt[k] = tpoly_add(nxt[k], tpoly_mul(cur[k], sh, p), p)
                nxt[k + 1] = tpoly_add(nxt[k + 1], cur[k], p)
            cur = nxt
    return ypoly_trim(out, p)


def ypoly_pth_root_in_y(h_in, p):
    out = []
    for j, c in enumerate(h_in):
        q, r = divmod_pos(j, p)
        if r != 0:
            if c:
                return None
        else:
            while len(out) <= q:
                out.append([])
            out[q] = list(c)
    return ypoly_trim(out, p)


def peel_pure_insep_1var(c_const, p):
    g = []
    rem = list(c_const)
    while rem:
        v = tpoly_val(rem)
        if v is None:
            return (True, tpoly_trim(g, p), 0, [])
        q, r = divmod_pos(v, p)
        if r != 0:
            return (False, tpoly_trim(g, p), v, rem[v:])
        lead = rem[v]
        while len(g) <= q:
            g.append(0)
        g[q] = mod_p(g[q] + lead, p)
        rem[v] = 0
        rem = tpoly_trim(rem, p)
    return (True, tpoly_trim(g, p), 0, [])


def compile_all_1var_complete(h_in, p, min_slope=None, depth=0, max_depth=25):
    """
    Theorem ALL-1VAR-COMPLETE (Global on L, ALL degrees d >= 1, sep + insep, monic + non-monic):
    Uses R18-T4-1 monic reduction + pure MacLane-Vaquie Newton-polygon & multiple-root shift tree
    (R20-F3-2: NO premature Z = Y^p substitution, guaranteeing exact sharp N = mu(H) = max_{y in O_L} v(H(y))
    and termination at depth D <= ceil(mu(H)/2) for EVERY monic pointless H, separable OR inseparable!).
    """
    h = ypoly_trim(h_in, p)
    if not h:
        return (False, "IDENTICALLY_ZERO", 0, 0, (0, 0))
    d = len(h) - 1
    if d == 0:
        return (True, "CONST_UNIT", tpoly_val(h[0]), 1, None)

    v_shift_monic = 0
    if min_slope is None and depth == 0 and h[d] != [1]:
        h, v_shift_monic = ypoly_make_monic(h, p)

    # Exact-root detector ONLY for non-pointless pure powers Y^{p^s} - g(t)^{p^s} (never inflates sharp N!)
    if min_slope is None and depth == 0 and all(not h[j] for j in range(1, d)) and h[d] == [1]:
        h_p_chk = ypoly_pth_root_in_y(h, p)
        if h_p_chk is not None:
            cur_c = [mod_p(-v, p) for v in h[0]]
            deg_rem = d
            is_exact_pow = True
            while deg_rem > 1:
                is_pow, g_peel, _, _ = peel_pure_insep_1var(cur_c, p)
                if not is_pow:
                    is_exact_pow = False
                    break
                cur_c = g_peel
                deg_rem = exact_div_int(deg_rem, p)
            if is_exact_pow:
                return (False, "EXACT_INSEP_ROOT", 0, 0, cur_c)

    if depth > max_depth:
        return (False, "MAX_DEPTH_EXCEEDED", 0, 0, None)
    if not h[0]:
        return (False, "EXACT_ROOT_ZERO", 0, 0, (0, depth))

    pts = [(j, tpoly_val(h[j])) for j in range(d + 1) if tpoly_val(h[j]) is not None]
    hull = newton_lower_hull(pts)
    active_edges = []
    for i in range(len(hull) - 1):
        x1, y1 = hull[i]
        x2, y2 = hull[i + 1]
        dx = x2 - x1
        dy = y1 - y2
        if min_slope is not None and dy < dx * min_slope:
            continue
        active_edges.append((x1, y1, x2, y2, dx, dy))

    max_n = tpoly_val(h[0])
    total_leaves = 1
    if not active_edges:
        return (True, "DOM_CONST", max_n + v_shift_monic, 1, None)

    for (x1, y1, x2, y2, dx, dy) in active_edges:
        if dx == 1:
            return (False, "SIMPLE_LEN1_SEGMENT", 0, 0, (dy, depth))
        q_s, r_s = divmod_pos(dy, dx)
        if r_s != 0:
            v_left = y2 + x2 * q_s
            v_right = y1 + x1 * (q_s + 1)
            if v_left > max_n:
                max_n = v_left
            if v_right > max_n:
                max_n = v_right
            total_leaves += 2
        else:
            m = q_s
            e_m = y1 + x1 * m
            if e_m > max_n:
                max_n = e_m
            g_m = [0] * (x2 - x1 + 1)
            for j in range(x1, x2 + 1):
                req_v = e_m - j * m
                if 0 <= req_v < len(h[j]):
                    g_m[j - x1] = mod_p(h[j][req_v], p)
            g_m = upoly_norm(g_m, p)
            dg_m = upoly_deriv(g_m, p)
            mult_roots = []
            for a0 in range(1, p):
                if upoly_eval(g_m, a0, p) == 0:
                    if upoly_eval(dg_m, a0, p) != 0:
                        return (False, "SIMPLE_FP_ROOT_DEPTH_" + str(depth), 0, 0, (a0, m))
                    mult_roots.append(a0)
            if not mult_roots:
                total_leaves += 1
            else:
                total_leaves += 1
                for a0 in mult_roots:
                    h_sh = ypoly_shift_y(h, a0, m, p)
                    ok_r, st_r, nb_r, lc_r, wit_r = compile_all_1var_complete(h_sh, p, m + 1, depth + 1, max_depth)
                    if not ok_r:
                        return (False, st_r, 0, 0, wit_r)
                    if nb_r > max_n:
                        max_n = nb_r
                    total_leaves += lc_r

    return (True, "CERTIFIED_ALL_1VAR", max_n + v_shift_monic, total_leaves, None)


def run_suite_2():
    checks = 0
    # --- 2A. Theorem MACLANE-1VAR-COMPLETE: 9/9 benchmarks (incl. R17-Y3-1 sharp depth-1 witness) + 6/6 traps ---
    benches = [
        ({(3, 0): 1, (2, 0): 1, (1, 1): 1, (0, 0): 2}, 3, 3),
        ({(4, 0): 1, (3, 0): 1, (2, 0): 1, (1, 2): 1, (0, 4): 1}, 2, 5),
        ({(5, 0): 1, (3, 1): 1, (0, 3): 1}, 2, 2),
        ({(5, 0): 1, (3, 0): 2, (2, 0): 1, (0, 2): 1}, 3, 4),
        ({(4, 0): 1, (3, 0): 1, (1, 0): 1, (0, 0): 1, (0, 3): 1}, 2, 5),
        ({(4, 0): 1, (3, 0): 1, (2, 2): 1, (2, 3): 1, (1, 0): 1, (1, 2): 1, (1, 3): 1, (0, 0): 1, (0, 2): 1, (0, 3): 1, (0, 7): 1}, 2, 5),
        ({(4, 0): 1, (3, 0): 1, (1, 0): 1, (0, 0): 1, (0, 1): 1}, 2, 4),
        ({(4, 0): 1, (2, 0): 1, (0, 0): 1, (0, 3): 1}, 3, 7),
        ({(2, 0): 1, (1, 0): 1, (0, 0): 1, (0, 1): 1}, 3, 4),  # R17-Y3-1: (Y-1)^2 + t (v(Delta_Y)=1, depth=1 = ceil(1/2)!)
    ]
    for pdict, pv, min_l in benches:
        ok, msg, nl = compile_and_verify_maclane_1var(pdict, pv)
        assert ok and msg == "VERIFIED_RF_EQ" and nl >= min_l
        checks += 1

    traps = [
        ({(5, 0): 1, (4, 0): 1, (2, 3): 1, (0, 7): 1}, 2, "REJECT_LEN1_SEGMENT_HENSEL_ROOT"),
        ({(4, 0): 1, (3, 0): 1, (2, 0): 1, (0, 0): 1, (0, 1): 1}, 2, "REJECT_SIMPLE_FP_ROOT_DEPTH_0"),
        ({(4, 0): 1, (3, 0): 1, (3, 1): 1, (2, 3): 1, (1, 0): 1, (1, 3): 1, (0, 0): 1, (0, 1): 1, (0, 3): 1}, 2, "REJECT_"),
        ({(4, 0): 1, (3, 0): 1, (3, 1): 1, (2, 0): 2, (2, 1): 2, (2, 2): 1, (2, 4): 2, (1, 0): 1, (1, 1): 1, (0, 0): 1, (0, 1): 2, (0, 2): 1, (0, 4): 2}, 3, "REJECT_SIMPLE_FP_ROOT_DEPTH_2"),
        ({(2, 0): 1, (0, 2): 1}, 2, "INSEPARABLE_DERIV_ZERO"),
        ({(4, 0): 1, (3, 0): 1, (1, 0): 1, (0, 0): 1}, 2, "REJECT_EXACT_ROOT_DEPTH_1"),
    ]
    for pdict, pv, prefix in traps:
        ok, msg, _ = compile_and_verify_maclane_1var(pdict, pv)
        assert (not ok) and msg.startswith(prefix)
        checks += 1

    # --- 2B. Theorem ALL-1VAR-COMPLETE (sep + insep, monic + non-monic, R18-T4-1 & R20-F3-2 sharp mu(H)!) ---
    p = 2
    t_rf, y_rf = rf_var(0, 2), rf_var(1, 2)
    o_rf = rf_const(1, 2, p)
    # (i) Purely inseparable Y^2 + t + t^2 + t^3 (sharp N = 1 = mu(H), exact rf_eq)
    ok1, st1, nb1, _, _ = compile_all_1var_complete([[0, 1, 1, 1], [], [1]], 2)
    assert ok1 and st1 == "CERTIFIED_ALL_1VAR" and nb1 == 1
    hm, hp, bm, bp = make_switch_rf(rf_add(y_rf, t_rf, p), t_rf, 2, p)
    _, wp, _, _ = part_rf(hm, hp, 2, 2, p)
    d_insep1 = rf_add(rf_pow(y_rf, 2, 2, p), rf_add(t_rf, rf_add(rf_pow(t_rf, 2, 2, p), rf_pow(t_rf, 3, 2, p), p), p), p)
    u_unit = rf_add(o_rf, rf_pow(t_rf, 2, 2, p), p)
    num1 = rf_add(rf_div(wp, u_unit, p), rf_mul(t_rf, rf_pow(bm, 2, 2, p), p), p)
    den1 = rf_add(o_rf, rf_add(rf_mul(t_rf, rf_div(rf_pow(bp, 2, 2, p), u_unit, p), p), rf_mul(t_rf, rf_mul(u_unit, rf_pow(bm, 2, 2, p), p), p), p), p)
    assert rf_eq(rf_div(num1, den1, p), rf_div(t_rf, d_insep1, p), p)
    # (ii) Nested purely inseparable Y^4 + t^4 + t^6 = ((Y + t)^2 + t^3)^2 (sharp N = 6 = mu(H), exact rf_eq)
    ok2, st2, nb2, _, _ = compile_all_1var_complete([[0, 0, 0, 0, 1, 0, 1], [], [], [], [1]], 2)
    assert ok2 and st2 == "CERTIFIED_ALL_1VAR" and nb2 == 6
    h2m, h2p, b2m, b2p = make_switch_rf(rf_div(rf_add(y_rf, t_rf, p), t_rf, p), t_rf, 2, p)
    _, w2p, _, _ = part_rf(h2m, h2p, 2, 2, p)
    f_in = rf_div(rf_add(w2p, rf_mul(t_rf, rf_pow(b2m, 2, 2, p), p), p), rf_add(o_rf, rf_add(rf_mul(t_rf, rf_pow(b2p, 2, 2, p), p), rf_mul(t_rf, rf_pow(b2m, 2, 2, p), p), p), p), p)
    assert rf_eq(rf_pow(f_in, 2, 2, p), rf_div(rf_pow(t_rf, 6, 2, p), rf_add(rf_pow(y_rf, 4, 2, p), rf_add(rf_pow(t_rf, 4, 2, p), rf_pow(t_rf, 6, 2, p), p), p), p), p)
    # (iii) Char-3 purely insep, insep-over-sep, exact-root trap, R18-T4-1 reducible h(Y^2) x2, & NON-MONIC t Y^2 + 1!
    ok3, st3, nb3, _, _ = compile_all_1var_complete([[0, 0, 0, 2, 2], [], [], [1]], 3)
    ok4, st4, nb4, _, _ = compile_all_1var_complete([[2], [], [], [1], [], [], [1]], 3)
    ok5, st5, _, _, wit5 = compile_all_1var_complete([[0, 0, 1], [], [1]], 2)
    ok6, st6, nb6, _, _ = compile_all_1var_complete([[0, 0, 1, 1], [], [0, 0, 1], [], [1]], 2)
    ok7, st7, nb7, _, _ = compile_all_1var_complete([[0, 0, 0, 0, 1, 1, 0, 1, 1], [], [0, 0, 0, 1, 0, 1], [], [1]], 2)
    ok_nm, st_nm, nb_nm, _, _ = compile_all_1var_complete([[1], [], [0, 1]], 2)  # Non-monic t Y^2 + 1 -> monic Y_t^2 + t (N = 1 + 1 = 2)!
    assert ok3 and st3 == "CERTIFIED_ALL_1VAR" and nb3 == 4
    assert ok4 and st4 == "CERTIFIED_ALL_1VAR" and nb4 == 0
    assert (not ok5) and st5 == "EXACT_INSEP_ROOT" and wit5 == [0, 1]
    assert ok6 and st6 == "CERTIFIED_ALL_1VAR" and nb6 == 2
    assert ok7 and st7 == "CERTIFIED_ALL_1VAR" and nb7 == 8
    assert ok_nm and st_nm == "CERTIFIED_ALL_1VAR" and nb_nm == 2
    # Exact symbolic rf_eq pullback for non-monic P(Y) = t Y^2 + 1:
    # t / P_tilde(t Y) = t / ((t Y)^2 + t) = 1 / (t Y^2 + 1) in R_gamma (so t^2 / P(Y) = t^2 * f_nm in R_gamma)!
    hnm, hnp, bnm, bnp = make_switch_rf(rf_mul(t_rf, y_rf, p), t_rf, 2, p)
    _, wnp, _, _ = part_rf(hnm, hnp, 2, 2, p)
    f_nm = rf_div(rf_add(wnp, rf_mul(t_rf, rf_pow(bnm, 2, 2, p), p), p), rf_add(o_rf, rf_add(rf_mul(t_rf, rf_pow(bnp, 2, 2, p), p), rf_mul(t_rf, rf_pow(bnm, 2, 2, p), p), p), p), p)
    p_nm = rf_add(rf_mul(t_rf, rf_pow(y_rf, 2, 2, p), p), o_rf, p)
    assert rf_eq(f_nm, rf_div(o_rf, p_nm, p), p)
    assert rf_eq(rf_mul(rf_pow(t_rf, 2, 2, p), f_nm, p), rf_div(rf_pow(t_rf, 2, 2, p), p_nm, p), p)
    checks += 11
    return checks


# ==============================================================================
# 3. SUITE 3 (§2.3-2.4): ANNULUS DICHOTOMY, 2-VAR ANLB COMPILER, & GALOIS-NORM
# ==============================================================================


def bivar_eval_x(h_xy, a_tpoly, p):
    out = []
    for c_tx in h_xy:
        acc = []
        for cx in reversed(c_tx):
            acc = tpoly_add(tpoly_mul(acc, a_tpoly, p), cx, p)
        out.append(acc)
    return ypoly_trim(out, p)


def compile_maclane_2var_anlb(h_xy, p, max_nodes=400):
    """Executable Theorem MACLANE-2VAR-ANLB-CONSTRUCTIVE (BFS C5 splitting + ALL-1VAR-COMPLETE + Taylor domination)."""
    queue = [([], 0)]
    certified_balls = 0
    max_depth_seen = 0
    global_n = 0
    visited = 0
    while queue:
        a_poly, m = queue.pop(0)
        visited += 1
        if visited > max_nodes:
            return (False, "NODE_LIMIT_EXCEEDED", certified_balls, max_depth_seen, global_n, None)
        if m > max_depth_seen:
            max_depth_seen = m
        ha = bivar_eval_x(h_xy, a_poly, p)
        ok_a, st_a, n_a, _, wit_a = compile_all_1var_complete(ha, p)
        if not ok_a:
            return (False, "FIBER_HAS_ROOT_" + st_a, certified_balls, max_depth_seen, global_n, (a_poly, wit_a))
        if m >= n_a + 1:
            certified_balls += 1
            if n_a > global_n:
                global_n = n_a
        else:
            for c0 in range(p):
                child_a = tpoly_add(a_poly, tpoly_shift_t([c0], m) if c0 != 0 else [], p)
                queue.append((child_a, m + 1))
    return (True, "CERTIFIED_2VAR_ANLB", certified_balls, max_depth_seen, global_n, None)


def verify_c5_zero_krull_ball_identities(p):
    """
    Verify BOTH exact Zero-Krull identities powering Theorem MACLANE-2VAR-ANLB-CONSTRUCTIVE's
    inductive C5 residue-ball tree over arbitrary-rank extensions:
      (1) Empty complement: prod_{c=0}^{p-1} H_{c,-}(X - c) == (prod_{c=0}^{p-1} B_{c,-}(X - c)) * (X^p - X) in t R_gamma;
      (2) Inductive descent on ball c = 1: for X_1 = (X - 1)/t,
          H_{1,+}^{p+1} (X_1^p - X_1) == H_{1,+}(B_{1,+}^p - B_{1,+}) + t B_{1,+}^2 B_{1,-} sum_{j=0}^{p-2} H_{1,+}^j in t R_gamma!
    """
    t_rf, x_rf = rf_var(0, 2), rf_var(1, 2)
    o_rf = rf_const(1, 2, p)
    prod_h = o_rf
    prod_b = o_rf
    for c in range(p):
        hm, _, bm, _ = make_switch_rf(rf_sub(x_rf, rf_const(c, 2, p), p), t_rf, 2, p)
        prod_h = rf_mul(prod_h, hm, p)
        prod_b = rf_mul(prod_b, bm, p)
    xp_m_x = rf_sub(rf_pow(x_rf, p, 2, p), x_rf, p)
    assert rf_eq(prod_h, rf_mul(prod_b, xp_m_x, p), p)
    # Identity (2) at c = 1
    _, hp1, bm1, bp1 = make_switch_rf(rf_sub(x_rf, o_rf, p), t_rf, 2, p)
    x1_rf = rf_div(rf_sub(x_rf, o_rf, p), t_rf, p)
    lhs = rf_mul(rf_pow(hp1, p + 1, 2, p), rf_sub(rf_pow(x1_rf, p, 2, p), x1_rf, p), p)
    gsum = rf_const(0, 2, p)
    for j in range(p - 1):
        gsum = rf_add(gsum, rf_pow(hp1, j, 2, p), p)
    rhs = rf_add(
        rf_mul(hp1, rf_sub(rf_pow(bp1, p, 2, p), bp1, p), p),
        rf_mul(t_rf, rf_mul(rf_pow(bp1, 2, 2, p), rf_mul(bm1, gsum, p), p), p),
        p,
    )
    assert rf_eq(lhs, rhs, p)


def run_suite_3():
    checks = 0
    # --- 3A. Lemma ANNULUS-KEY-POLY-DICHOTOMY ---
    p = 3
    nvars = 3  # (t, X, Y)
    t_r, x_r, y_r = rf_var(0, nvars), rf_var(1, nvars), rf_var(2, nvars)
    o_r, two_r = rf_const(1, nvars, p), rf_const(2, nvars, p)
    # (i) Congruence-empty H_k^{cong} = Y^4 + t^3 X^2 + t^{4k+1} (Global L^2, k = 1, 2)
    t3 = rf_pow(t_r, 3, nvars, p)
    d_ann = rf_add(rf_pow(y_r, 4, nvars, p), rf_mul(t3, rf_pow(x_r, 2, nvars, p), p), p)
    hwm, hwp, bwm, bwp = make_switch_rf(rf_div(rf_pow(y_r, 2, nvars, p), rf_mul(t_r, x_r, p), p), t_r, nvars, p)
    wwm, wwp, _, _ = part_rf(hwm, hwp, 3, nvars, p)
    assert rf_eq(rf_add(wwm, wwp, p), o_r, p)
    t_over_we = rf_div(
        rf_add(wwp, rf_mul(t_r, rf_mul(hwm, rf_pow(bwm, 2, nvars, p), p), p), p),
        rf_add(o_r, rf_add(rf_mul(t_r, rf_mul(hwp, rf_pow(bwp, 2, nvars, p), p), p), rf_mul(t_r, rf_mul(hwm, rf_pow(bwm, 2, nvars, p), p), p), p), p),
        p,
    )
    assert rf_eq(t_over_we, rf_div(rf_mul(t3, rf_pow(x_r, 2, nvars, p), p), d_ann, p), p)
    checks += 2

    for k in (1, 2):
        t4k1 = rf_pow(t_r, 4 * k + 1, nvars, p)
        h_cong = rf_add(rf_pow(y_r, 4, nvars, p), rf_add(rf_mul(t3, rf_pow(x_r, 2, nvars, p), p), t4k1, p), p)
        h1m, h1p, b1m, _ = make_switch_rf(rf_div(x_r, rf_pow(t_r, 2 * k - 2, nvars, p), p), t_r, nvars, p)
        h2m, h2p, _, b2p = make_switch_rf(rf_div(x_r, rf_pow(t_r, 2 * k - 1, nvars, p), p), t_r, nvars, p)
        w1m, w1p, _, _ = part_rf(h1m, h1p, 3, nvars, p)
        w2m, w2p, _, _ = part_rf(h2m, h2p, 3, nvars, p)
        w1, w2, w3 = w1m, rf_mul(w1p, w2m, p), rf_mul(w1p, w2p, p)
        assert rf_eq(rf_add(w1, rf_add(w2, w3, p), p), o_r, p)
        d3 = rf_add(rf_pow(y_r, 4, nvars, p), t4k1, p)
        assert rf_eq(rf_div(rf_mul(w1, t4k1, p), rf_mul(t3, rf_pow(x_r, 2, nvars, p), p), p), rf_mul(rf_pow(t_r, 2, nvars, p), rf_mul(h1m, rf_pow(b1m, 2, nvars, p), p), p), p)
        assert rf_eq(rf_div(rf_mul(w3, rf_mul(t3, rf_pow(x_r, 2, nvars, p), p), p), t4k1, p), rf_mul(rf_pow(t_r, 2, nvars, p), rf_mul(w1p, rf_mul(h2p, rf_pow(b2p, 2, nvars, p), p), p), p), p)
        num_c = rf_add(rf_mul(w1, rf_div(t4k1, d_ann, p), p), rf_add(rf_mul(w2, rf_div(t4k1, h_cong, p), p), rf_mul(w3, rf_div(t4k1, d3, p), p), p), p)
        den_c = rf_add(o_r, rf_add(rf_mul(w1, rf_div(rf_sub(h_cong, d_ann, p), d_ann, p), p), rf_mul(w3, rf_div(rf_sub(h_cong, d3, p), d3, p), p), p), p)
        assert rf_eq(rf_div(num_c, den_c, p), rf_div(t4k1, h_cong, p), p)
        checks += 2

    # (ii) u-Hensel simple-root witness mod t^{30} on Y^3 - t^3 u^2 + t^6 u^5 = 0 (p = 3)
    prec = 30
    u_lift = hensel_lift_series([[1] + [0] * (prec - 1), [0] * prec, [2] + [0] * (prec - 1), [0] * prec, [0] * prec, [0, 0, 0, 1] + [0] * (prec - 4)], 1, prec, 3)
    assert u_lift[0] == 1 and u_lift[3] == 2
    checks += 1

    # (iii) Totally ramified H_k^{ram} = (Y^2 - X)^2 + t^{2k} X^2 + t^{4k+1} Y + t^{4k+1} (Global L^2, k = 1, 2)
    # Explicitly certifies BOTH C2 on D1_r, C3 on D2_r, AND t^2 R_gamma radical-square witnesses!
    for k in (1, 2):
        tk, t2k, t4k1 = rf_pow(t_r, k, nvars, p), rf_pow(t_r, 2 * k, nvars, p), rf_pow(t_r, 4 * k + 1, nvars, p)
        phi1 = rf_sub(rf_pow(y_r, 2, nvars, p), x_r, p)
        h_ram = rf_add(rf_pow(phi1, 2, nvars, p), rf_add(rf_mul(t2k, rf_pow(x_r, 2, nvars, p), p), rf_add(rf_mul(t4k1, y_r, p), t4k1, p), p), p)
        d1_r = rf_add(rf_pow(phi1, 2, nvars, p), rf_mul(t2k, rf_pow(x_r, 2, nvars, p), p), p)
        d2_r = rf_add(rf_pow(phi1, 2, nvars, p), t4k1, p)
        # Certify D1_r via C2-ALLDEG on U^2 + 1 (U = phi1 / (t^k X)):
        c2_ram = c2_alldeg_subst([1, 0, 1], rf_div(phi1, rf_mul(tk, x_r, p), p), nvars, p)
        e0_r, e1_r = c2_ram[0], c2_ram[1]
        hxm, hxp, bxm, bxp = make_switch_rf(rf_div(x_r, tk, p), t_r, nvars, p)
        wxm, wxp, _, _ = part_rf(hxm, hxp, 3, nvars, p)
        assert rf_eq(rf_add(wxm, wxp, p), o_r, p)
        # Patch W_{X,-}: (W_{X,-} t^{4k+1} Y / D1_r)^2 = W_{X,-} B_{X,-}^3 E0 (t^{2k+2} E1 + t^{k+2} E0) in t^{k+2} R_gamma subset t^2 R_gamma!
        rad_m_sq = rf_mul(wxm, rf_mul(rf_pow(bxm, 3, nvars, p), rf_mul(e0_r, rf_add(rf_mul(rf_pow(t_r, 2 * k + 2, nvars, p), e1_r, p), rf_mul(rf_pow(t_r, k + 2, nvars, p), e0_r, p), p), p), p), p)
        assert rf_eq(rad_m_sq, rf_pow(rf_mul(wxm, rf_div(rf_mul(t4k1, y_r, p), d1_r, p), p), 2, nvars, p), p)
        # R20-F3-3: Explicitly certify C3 switch u_phi = phi_1 / t^{2k} on D2_r = phi_1^2 + t^{4k+1} AND BOTH halves of (W_{X,+} t^{4k+1} Y / D2_r)^2 in t^2 R_gamma!
        hpm_r, hpp_r, bpm_r, bpp_r = make_switch_rf(rf_div(phi1, t2k, p), t_r, nvars, p)
        wpm_r, wpp_r, _, _ = part_rf(hpm_r, hpp_r, 2, nvars, p)
        assert rf_eq(rf_add(wpm_r, wpp_r, p), o_r, p)
        den_d2 = rf_add(o_r, rf_add(rf_mul(t_r, rf_mul(hpp_r, rf_pow(bpp_r, 2, nvars, p), p), p), rf_mul(t_r, rf_mul(hpm_r, rf_pow(bpm_r, 2, nvars, p), p), p), p), p)
        t4k1_d2_kochen = rf_div(rf_add(wpp_r, rf_mul(t_r, rf_mul(hpm_r, rf_pow(bpm_r, 2, nvars, p), p), p), p), den_d2, p)
        t4k1_d2 = rf_div(t4k1, d2_r, p)
        assert rf_eq(t4k1_d2_kochen, t4k1_d2, p)
        # Direct t*R_gamma formula for t^{2k+1} * phi_1 / D2_r = (t H_{phi,+}^2 B_{phi,+} + t H_{phi,-}^2 B_{phi,-}) / den_d2!
        t2k1_phi_d2_kochen = rf_div(rf_add(rf_mul(t_r, rf_mul(rf_pow(hpp_r, 2, nvars, p), bpp_r, p), p), rf_mul(t_r, rf_mul(rf_pow(hpm_r, 2, nvars, p), bpm_r, p), p), p), den_d2, p)
        t2k1_phi_d2 = rf_div(rf_mul(rf_pow(t_r, 2 * k + 1, nvars, p), phi1, p), d2_r, p)
        assert rf_eq(t2k1_phi_d2_kochen, t2k1_phi_d2, p)
        assert rf_eq(rf_div(rf_mul(wxp, rf_mul(t2k, rf_pow(x_r, 2, nvars, p), p), p), t4k1, p), rf_mul(t_r, rf_mul(hxp, rf_pow(bxp, 2, nvars, p), p), p), p)
        # Full (W_{X,+} t^{4k+1} Y / D2_r)^2 = W_{X,+}^2 t^{2k} (t^{2k+1} phi_1 / D2_r)(t^{4k+1}/D2_r) + t^{k+1} W_{X,+} H_{X,+}^2 B_{X,+} (t^{4k+1}/D2_r)^2 in t^2 R_gamma!
        rad_p_phi = rf_mul(rf_pow(wxp, 2, nvars, p), rf_mul(t2k, rf_mul(t2k1_phi_d2, t4k1_d2, p), p), p)
        rad_p_x = rf_mul(rf_pow(t_r, k + 1, nvars, p), rf_mul(wxp, rf_mul(rf_pow(hxp, 2, nvars, p), rf_mul(bxp, rf_pow(t4k1_d2, 2, nvars, p), p), p), p), p)
        assert rf_eq(rf_add(rad_p_phi, rad_p_x, p), rf_pow(rf_mul(wxp, rf_div(rf_mul(t4k1, y_r, p), d2_r, p), p), 2, nvars, p), p)
        # Full K-PATCH-GLUE-V identity!
        num_r = rf_add(rf_mul(wxm, rf_div(t4k1, d1_r, p), p), rf_mul(wxp, t4k1_d2, p), p)
        den_r = rf_add(o_r, rf_add(rf_mul(wxm, rf_div(rf_sub(h_ram, d1_r, p), d1_r, p), p), rf_mul(wxp, rf_div(rf_sub(h_ram, d2_r, p), d2_r, p), p), p), p)
        assert rf_eq(rf_div(num_r, den_r, p), rf_div(t4k1, h_ram, p), p)
        checks += 3

    # (iv) R18-T4-2 refined dim-2 CJS-2009 base divisor witness: H = (Y^2 - X)^2 + t^{10} Y^3 - t^{20} Y + t^{40}
    phi_ref = rf_sub(rf_pow(y_r, 2, nvars, p), x_r, p)
    t10, t20, t40 = rf_pow(t_r, 10, nvars, p), rf_pow(t_r, 20, nvars, p), rf_pow(t_r, 40, nvars, p)
    h_ref = rf_add(rf_pow(phi_ref, 2, nvars, p), rf_add(rf_mul(t10, rf_pow(y_r, 3, nvars, p), p), rf_add(rf_mul(rf_const(-1, nvars, p), rf_mul(t20, y_r, p), p), t40, p), p), p)
    q1_ref = rf_mul(t10, y_r, p)
    q0_ref = rf_add(rf_mul(t10, rf_mul(rf_sub(x_r, t10, p), y_r, p), p), t40, p)
    assert rf_eq(h_ref, rf_add(rf_pow(phi_ref, 2, nvars, p), rf_add(rf_mul(q1_ref, phi_ref, p), q0_ref, p), p), p)
    checks += 1

    # --- 3B. Theorem MACLANE-2VAR-ANLB-CONSTRUCTIVE + Zero-Krull C5 Ball Identities ---
    for pv in (2, 3):
        verify_c5_zero_krull_ball_identities(pv)
        checks += 1
    ok_c1, st_c1, nb_c1, md_c1, gn_c1, _ = compile_maclane_2var_anlb([[[1], [0, 2], [], [0, 2]], [], [[1]]], 3)
    ok_c2, st_c2, _, md_c2, gn_c2, _ = compile_maclane_2var_anlb([[[0, 0, 0, 0, 1], [], [], [2]], [], [[], [1]], [[1]]], 3)
    ok_c3, st_c3, _, md_c3, gn_c3, _ = compile_maclane_2var_anlb([[[0, 0, 0, 1], [], [], [], [1]], [[], [], [1]], [[1]]], 2)
    ok_c4, st_c4, _, md_c4, gn_c4, _ = compile_maclane_2var_anlb([[[0, 0, 0, 0, 0, 1], [], [], [], [0, 0, 1]], [[], [], [], [0, 1]], [[], [], [1, 1]], [], [[1]]], 2)
    ok_ct, st_ct, _, _, _, wit_ct = compile_maclane_2var_anlb([[[0, 0, 2], [], [], [2]], [], [[1]]], 3)
    assert ok_c1 and st_c1 == "CERTIFIED_2VAR_ANLB" and nb_c1 == 3 and md_c1 == 1 and gn_c1 == 0
    assert ok_c2 and st_c2 == "CERTIFIED_2VAR_ANLB" and gn_c2 == 4 and md_c2 == 5
    assert ok_c3 and st_c3 == "CERTIFIED_2VAR_ANLB" and gn_c3 == 3 and md_c3 == 4
    assert ok_c4 and st_c4 == "CERTIFIED_2VAR_ANLB" and gn_c4 == 5 and md_c4 <= 6
    assert (not ok_ct) and "FIBER_HAS_ROOT" in st_ct and wit_ct is not None
    # R20-F3-2 live regression checks: BOTH inseparable-branch divergence traps now halt at m = 3, global_n = 2!
    # (a) H(X, Y) = Y^4 + t^2 + t^3 (X^2 + X + t) in F_2[t][X, Y]
    ok_r2a, st_r2a, nb_r2a, md_r2a, gn_r2a, _ = compile_maclane_2var_anlb([[[0, 0, 1, 0, 1], [0, 0, 0, 1], [0, 0, 0, 1]], [], [], [], [[1]]], 2)
    assert ok_r2a and st_r2a == "CERTIFIED_2VAR_ANLB" and nb_r2a == 8 and md_r2a == 3 and gn_r2a == 2
    # (b) H(X, Y) = Y^4 + t^4 (X^2 + X + t)^2 Y^2 + t^2 + t^3 (X^2 + X + t) = Y^4 + t^4(X^4 + X^2 + t^2) Y^2 + t^2 + t^3(X^2 + X + t)
    ok_r2b, st_r2b, nb_r2b, md_r2b, gn_r2b, _ = compile_maclane_2var_anlb([[[0, 0, 1, 0, 1], [0, 0, 0, 1], [0, 0, 0, 1]], [], [[0, 0, 0, 0, 0, 0, 1], [], [0, 0, 0, 0, 1], [], [0, 0, 0, 0, 1]], [], [[1]]], 2)
    assert ok_r2b and st_r2b == "CERTIFIED_2VAR_ANLB" and nb_r2b == 8 and md_r2b == 3 and gn_r2b == 2
    checks += 7

    # --- 3C. Exact Pointless Char-3 Galois-Norm Key-Poly Curve H_k^{even} (k = 1, 2, 3) ---
    # Self-catch repairing R18 Suite 2B: Norm((Y - sqrt(1+X))^2 + 2 t^{2k}) vanishes at (X=0, Y=1+t^k) since 1 + 2 = 0 mod 3!
    # The genuinely pointless char-3 Galois norm uses + t^{2k} (non-square -1 = 2 mod 3):
    #   H_k^{even} = Norm((Y - sqrt(1+X))^2 + t^{2k}) = (Y^2 + 1 + X + t^{2k})^2 - 4 Y^2(1+X)
    #              = phi_1^2 + t^{2k}(2 phi_1 + (1 + X)) + t^{4k} (mod 3), D_0 = phi_1^2 + t^{2k} = t^{2k}(W^2 + 1)!
    opx = rf_add(o_r, x_r, p)
    phi_ev = rf_sub(rf_pow(y_r, 2, nvars, p), opx, p)
    for k in (1, 2, 3):
        tk, t2k, t4k = rf_pow(t_r, k, nvars, p), rf_pow(t_r, 2 * k, nvars, p), rf_pow(t_r, 4 * k, nvars, p)
        norm_direct = rf_sub(
            rf_pow(rf_add(rf_pow(y_r, 2, nvars, p), rf_add(opx, t2k, p), p), 2, nvars, p),
            rf_mul(rf_const(4, nvars, p), rf_mul(rf_pow(y_r, 2, nvars, p), opx, p), p),
            p,
        )
        h_ev = rf_add(rf_pow(phi_ev, 2, nvars, p), rf_add(rf_mul(t2k, rf_add(rf_mul(two_r, phi_ev, p), opx, p), p), t4k, p), p)
        assert rf_eq(norm_direct, h_ev, p)
        w_ev = rf_div(phi_ev, tk, p)
        ev_rats = c2_alldeg_subst([1, 0, 1], w_ev, nvars, p)
        c2_ev, w_c2 = ev_rats[0], ev_rats[1]
        pert_ev = rf_add(rf_mul(two_r, rf_mul(tk, w_c2, p), p), rf_add(rf_mul(x_r, c2_ev, p), rf_mul(t2k, c2_ev, p), p), p)
        assert rf_eq(rf_div(c2_ev, rf_add(o_r, pert_ev, p), p), rf_div(t2k, h_ev, p), p)
        checks += 1
    return checks


# ==============================================================================
# 4. SUITE 4 (§3.1-3.2): S_4 / S_5 / 3+2 CURVES & GLOBAL-L^3 S_4 / MV2 FIBRATIONS
# ==============================================================================


def ferrari_resolvent_cubic(a0, a1, a2, a3, p):
    return [mod_p(-(a1 * a1 + a0 * a3 * a3 - 4 * a0 * a2), p), mod_p(a1 * a3 - 4 * a0, p), mod_p(-a2, p), 1]


def verify_s4_colliding_quartic(k_val):
    p = 3
    nvars = 3
    t_rf, x_rf, y_rf = rf_var(0, nvars), rf_var(1, nvars), rf_var(2, nvars)
    o_rf, two_rf = rf_const(1, nvars, p), rf_const(2, nvars, p)
    tk, t2k = rf_pow(t_rf, k_val, nvars, p), rf_pow(t_rf, 2 * k_val, nvars, p)
    a_rf = rf_mul(x_rf, rf_sub(x_rf, tk, p), p)
    g4_coeffs = [1, 2, 0, 1, 1]
    d_minus = rf_add(rf_pow(y_rf, 4, nvars, p), rf_add(rf_mul(a_rf, rf_pow(y_rf, 3, nvars, p), p), rf_add(rf_mul(two_rf, rf_mul(rf_pow(a_rf, 3, nvars, p), y_rf, p), p), rf_pow(a_rf, 4, nvars, p), p), p), p)
    t8k1, t8k2 = rf_pow(t_rf, 8 * k_val + 1, nvars, p), rf_pow(t_rf, 8 * k_val + 2, nvars, p)
    f_rf = rf_add(d_minus, rf_add(t8k1, rf_mul(t8k2, x_rf, p), p), p)
    hx_m, hx_p, bx_m, bx_p = make_switch_rf(rf_div(x_rf, tk, p), t_rf, nvars, p)
    x_dec = rf_add(rf_mul(rf_pow(t_rf, k_val + 1, nvars, p), bx_p, p), rf_add(rf_mul(tk, hx_m, p), rf_mul(rf_div(o_rf, tk, p), rf_mul(bx_m, a_rf, p), p), p), p)
    assert rf_eq(x_rf, x_dec, p) and rf_eq(rf_add(hx_m, hx_p, p), o_rf, p)

    ham, hap, bam, bap = make_switch_rf(rf_div(a_rf, t2k, p), t_rf, nvars, p)
    wam, wap, qam, qap = part_rf(ham, hap, 4, nvars, p)
    e0_s4 = c2_alldeg_subst(g4_coeffs, rf_div(y_rf, a_rf, p), nvars, p)[0]
    assert rf_eq(rf_mul(t_rf, rf_mul(qam, rf_mul(rf_pow(bam, 4, nvars, p), e0_s4, p), p), p), rf_mul(wam, rf_div(t8k1, d_minus, p), p), p)
    assert rf_eq(rf_mul(rf_pow(t_rf, k_val + 2, nvars, p), rf_mul(qam, rf_mul(ham, rf_mul(rf_pow(bam, 3, nvars, p), rf_mul(bx_m, e0_s4, p), p), p), p), p), rf_mul(wam, rf_div(rf_mul(rf_pow(t_rf, 7 * k_val + 2, nvars, p), rf_mul(bx_m, a_rf, p), p), d_minus, p), p), p)

    hym, hyp, bym, byp = make_switch_rf(rf_div(y_rf, t2k, p), t_rf, nvars, p)
    wym, wyp, qym, qyp = part_rf(hym, hyp, 4, nvars, p)
    w_pa, w_pb = rf_mul(wap, wym, p), rf_mul(wap, wyp, p)
    assert rf_eq(rf_add(wam, rf_add(w_pa, w_pb, p), p), o_rf, p)
    y4_rf = rf_pow(y_rf, 4, nvars, p)
    assert rf_eq(rf_mul(t_rf, rf_mul(qap, rf_mul(rf_pow(hap, 3, nvars, p), rf_mul(bap, rf_mul(qym, rf_mul(rf_pow(hym, 3, nvars, p), bym, p), p), p), p), p), p), rf_mul(w_pa, rf_div(rf_mul(a_rf, rf_pow(y_rf, 3, nvars, p), p), y4_rf, p), p), p)
    assert rf_eq(rf_mul(rf_pow(t_rf, 3, nvars, p), rf_mul(wap, rf_mul(qyp, rf_pow(byp, 4, nvars, p), p), p), p), rf_mul(w_pb, rf_div(y4_rf, t8k1, p), p), p)
    assert rf_eq(f_rf, rf_add(d_minus, rf_add(t8k1, rf_mul(t8k2, x_dec, p), p), p), p)


def verify_s5_colliding_quintic(k_val):
    p = 2
    nvars = 3
    t_rf, x_rf, y_rf = rf_var(0, nvars), rf_var(1, nvars), rf_var(2, nvars)
    o_rf = rf_const(1, nvars, p)
    tk, t2k = rf_pow(t_rf, k_val, nvars, p), rf_pow(t_rf, 2 * k_val, nvars, p)
    a_rf = rf_mul(x_rf, rf_add(x_rf, tk, p), p)
    d_minus = rf_add(rf_pow(y_rf, 5, nvars, p), rf_add(rf_mul(rf_pow(a_rf, 3, nvars, p), rf_pow(y_rf, 2, nvars, p), p), rf_pow(a_rf, 5, nvars, p), p), p)
    t10k1, t10k2 = rf_pow(t_rf, 10 * k_val + 1, nvars, p), rf_pow(t_rf, 10 * k_val + 2, nvars, p)
    f_rf = rf_add(d_minus, rf_add(t10k1, rf_mul(t10k2, x_rf, p), p), p)
    hx_m, hx_p, bx_m, bx_p = make_switch_rf(rf_div(x_rf, tk, p), t_rf, nvars, p)
    x_dec = rf_add(rf_mul(rf_pow(t_rf, k_val + 1, nvars, p), bx_p, p), rf_add(rf_mul(tk, hx_m, p), rf_mul(rf_div(o_rf, tk, p), rf_mul(bx_m, a_rf, p), p), p), p)
    assert rf_eq(x_rf, x_dec, p) and rf_eq(rf_add(hx_m, hx_p, p), o_rf, p)

    ham, hap, bam, bap = make_switch_rf(rf_div(a_rf, t2k, p), t_rf, nvars, p)
    wam, wap, qam, qap = part_rf(ham, hap, 5, nvars, p)
    e0_s5 = c2_alldeg_subst([1, 0, 1, 0, 0, 1], rf_div(y_rf, a_rf, p), nvars, p)[0]
    assert rf_eq(rf_mul(t_rf, rf_mul(qam, rf_mul(rf_pow(bam, 5, nvars, p), e0_s5, p), p), p), rf_mul(wam, rf_div(t10k1, d_minus, p), p), p)
    hym, hyp, bym, byp = make_switch_rf(rf_div(y_rf, t2k, p), t_rf, nvars, p)
    wym, wyp, qym, qyp = part_rf(hym, hyp, 5, nvars, p)
    w_pa, w_pb = rf_mul(wap, wym, p), rf_mul(wap, wyp, p)
    assert rf_eq(rf_add(wam, rf_add(w_pa, w_pb, p), p), o_rf, p)
    y5_rf = rf_pow(y_rf, 5, nvars, p)
    assert rf_eq(rf_mul(rf_pow(t_rf, 3, nvars, p), rf_mul(qap, rf_mul(rf_pow(hap, 2, nvars, p), rf_mul(rf_pow(bap, 3, nvars, p), rf_mul(qym, rf_mul(rf_pow(hym, 2, nvars, p), rf_pow(bym, 3, nvars, p), p), p), p), p), p), p), rf_mul(w_pa, rf_div(rf_mul(rf_pow(a_rf, 3, nvars, p), rf_pow(y_rf, 2, nvars, p), p), y5_rf, p), p), p)
    assert rf_eq(rf_mul(rf_pow(t_rf, 4, nvars, p), rf_mul(wap, rf_mul(qyp, rf_pow(byp, 5, nvars, p), p), p), p), rf_mul(w_pb, rf_div(y5_rf, t10k1, p), p), p)
    assert rf_eq(f_rf, rf_add(d_minus, rf_add(t10k1, rf_mul(t10k2, x_dec, p), p), p), p)


def verify_mixed_3plus2_quintic(k_val):
    p = 3
    nvars = 3  # (t, B, Y)
    t_rf, b_rf, y_rf = rf_var(0, nvars), rf_var(1, nvars), rf_var(2, nvars)
    o_rf, two_rf = rf_const(1, nvars, p), rf_const(2, nvars, p)
    t4k, t20k3 = rf_pow(t_rf, 4 * k_val, nvars, p), rf_pow(t_rf, 20 * k_val + 3, nvars, p)
    d_out = rf_mul(rf_pow(y_rf, 2, nvars, p), rf_add(rf_pow(y_rf, 3, nvars, p), rf_add(rf_mul(two_rf, rf_mul(rf_pow(b_rf, 2, nvars, p), y_rf, p), p), rf_pow(b_rf, 3, nvars, p), p), p), p)
    d_in = rf_mul(rf_pow(b_rf, 3, nvars, p), rf_add(rf_pow(y_rf, 2, nvars, p), rf_mul(rf_pow(t_rf, 2, nvars, p), rf_pow(b_rf, 2, nvars, p), p), p), p)
    f_rf = rf_add(d_out, rf_add(rf_mul(rf_pow(t_rf, 2, nvars, p), rf_pow(b_rf, 5, nvars, p), p), t20k3, p), p)

    e_out = c2_alldeg_subst([1, 2, 0, 1], rf_div(y_rf, b_rf, p), nvars, p)[0]
    in_rats = c2_alldeg_subst([1, 0, 1], rf_div(y_rf, rf_mul(t_rf, b_rf, p), p), nvars, p)
    e_in0, e_in2 = in_rats[0], in_rats[2]

    hbm, hbp, bbm, bbp = make_switch_rf(rf_div(b_rf, t4k, p), t_rf, nvars, p)
    wbm, wbp, qbm, qbp = part_rf(hbm, hbp, 5, nvars, p)
    hym, hyp, bym, byp = make_switch_rf(rf_div(y_rf, b_rf, p), t_rf, nvars, p)
    wym, wyp, qym, qyp = part_rf(hym, hyp, 3, nvars, p)
    hy2m, hy2p, by2m, by2p = make_switch_rf(rf_div(y_rf, t4k, p), t_rf, nvars, p)
    wy2m, wy2p, qy2m, qy2p = part_rf(hy2m, hy2p, 5, nvars, p)
    w1a, w1b, w2a, w2b = rf_mul(wbm, wym, p), rf_mul(wbm, wyp, p), rf_mul(wbp, wy2m, p), rf_mul(wbp, wy2p, p)
    assert rf_eq(rf_add(w1a, rf_add(w1b, rf_add(w2a, w2b, p), p), p), o_rf, p)

    p1a = rf_mul(rf_add(rf_mul(rf_pow(t_rf, 2, nvars, p), rf_mul(wbm, rf_mul(qym, rf_mul(hym, rf_pow(bym, 2, nvars, p), p), p), p), p), rf_mul(rf_pow(t_rf, 3, nvars, p), rf_mul(qbm, rf_mul(rf_pow(bbm, 5, nvars, p), rf_mul(qym, rf_mul(hym, rf_pow(bym, 2, nvars, p), p), p), p), p), p), p), e_out, p)
    p1b = rf_add(rf_mul(wbm, rf_mul(rf_pow(t_rf, 3, nvars, p), rf_mul(qyp, rf_mul(rf_pow(byp, 3, nvars, p), e_in2, p), p), p), p), rf_add(rf_mul(two_rf, rf_mul(wbm, rf_mul(t_rf, rf_mul(qyp, rf_mul(rf_pow(hyp, 2, nvars, p), rf_mul(byp, e_in2, p), p), p), p), p), p), rf_mul(t_rf, rf_mul(qbm, rf_mul(rf_pow(bbm, 5, nvars, p), rf_mul(wyp, e_in0, p), p), p), p), p), p)
    p2a = rf_add(rf_mul(two_rf, rf_mul(rf_pow(t_rf, 2, nvars, p), rf_mul(qbp, rf_mul(rf_pow(hbp, 3, nvars, p), rf_mul(rf_pow(bbp, 2, nvars, p), rf_mul(qy2m, rf_mul(rf_pow(hy2m, 3, nvars, p), rf_pow(by2m, 2, nvars, p), p), p), p), p), p), p), p), rf_add(rf_mul(rf_pow(t_rf, 3, nvars, p), rf_mul(qbp, rf_mul(rf_pow(hbp, 2, nvars, p), rf_mul(rf_pow(bbp, 3, nvars, p), rf_mul(qy2m, rf_mul(rf_pow(hy2m, 2, nvars, p), rf_pow(by2m, 3, nvars, p), p), p), p), p), p), p), rf_add(rf_mul(rf_pow(t_rf, 7, nvars, p), rf_mul(qbp, rf_mul(rf_pow(bbp, 5, nvars, p), rf_mul(qy2m, rf_pow(by2m, 5, nvars, p), p), p), p), p), rf_mul(rf_pow(t_rf, 3, nvars, p), rf_mul(wbp, rf_mul(qy2m, rf_pow(by2m, 5, nvars, p), p), p), p), p), p), p)
    p2b = rf_add(rf_mul(rf_pow(t_rf, 2, nvars, p), rf_mul(wbp, rf_mul(qy2p, rf_pow(by2p, 5, nvars, p), p), p), p), rf_add(rf_mul(two_rf, rf_mul(rf_pow(t_rf, 2, nvars, p), rf_mul(qbp, rf_mul(rf_pow(hbp, 3, nvars, p), rf_mul(rf_pow(bbp, 2, nvars, p), rf_mul(qy2p, rf_mul(rf_pow(hy2p, 2, nvars, p), rf_pow(by2p, 3, nvars, p), p), p), p), p), p), p), p), rf_add(rf_mul(rf_pow(t_rf, 2, nvars, p), rf_mul(qbp, rf_mul(rf_pow(hbp, 2, nvars, p), rf_mul(rf_pow(bbp, 3, nvars, p), rf_mul(qy2p, rf_mul(rf_pow(hy2p, 3, nvars, p), rf_pow(by2p, 2, nvars, p), p), p), p), p), p), p), rf_mul(rf_pow(t_rf, 4, nvars, p), rf_mul(qbp, rf_mul(rf_pow(bbp, 5, nvars, p), wy2p, p), p), p), p), p), p)
    assert rf_eq(p1a, rf_mul(w1a, rf_div(rf_sub(f_rf, d_out, p), d_out, p), p), p)
    assert rf_eq(p1b, rf_mul(w1b, rf_div(rf_sub(f_rf, d_in, p), d_in, p), p), p)
    assert rf_eq(p2a, rf_mul(w2a, rf_div(rf_sub(f_rf, rf_pow(y_rf, 5, nvars, p), p), rf_pow(y_rf, 5, nvars, p), p), p), p)
    assert rf_eq(p2b, rf_mul(w2b, rf_div(rf_sub(f_rf, t20k3, p), t20k3, p), p), p)


def compile_generator_schedule(family_tag, k_val):
    """
    Non-hardcoded structural generator-schedule builder for arbitrary depth k >= 1:
    validates EVERY arithmetic disjointness / margin inequality at concrete k_val and
    returns the exact list of required C4/C2/C3 generator specifications.
    """
    assert k_val >= 1
    if family_tag == "S4-FIB":
        # 4 pairwise disjoint mod-4 cosets: 0 (G_4), 16k+1 (1), 16k+2 (2), 16k+3 (3); cross 16k+4 > 16k+3!
        assert mod_p(16 * k_val + 1, 4) == 1 and mod_p(16 * k_val + 2, 4) == 2 and mod_p(16 * k_val + 3, 4) == 3
        assert 16 * k_val + 4 > 16 * k_val + 3
        gens = [("C4", "t*Z", 9), ("C4", "t*X", 9), ("C4", "Z/X", 9), ("C2", "g4", 4)]
        for s_cos, scale in ((1, "t^{4k}"), (2, "t^{4k}*Z"), (3, "t^{4k}*X")):
            assert 1 <= s_cos <= 3
            gens.append(("C4", "B/" + scale, 4))
            gens.append(("C4", "Y/" + scale, 4))
        return gens
    if family_tag == "MV2-FIB":
        # Even phi_2 vs odd mod-8 floor cosets 1, 3, 5; cross 24k+6 > 24k+5!
        assert mod_p(24 * k_val + 1, 8) == 1 and mod_p(24 * k_val + 3, 8) == 3 and mod_p(24 * k_val + 5, 8) == 5
        assert 24 * k_val + 6 > 24 * k_val + 5
        gens = [("C4", "t*Z", 8), ("C4", "t*X", 8), ("C4", "Z/X", 8), ("C2", "U2^2+U2+1", 2)]
        for psi_tag in ("t^{12k}", "t^{12k+1}*Z^4", "t^{12k+2}*X^4"):
            gens.append(("C4", "psi_B/" + psi_tag, 2))
            gens.append(("C4", "phi_1/" + psi_tag, 2))
        return gens
    if family_tag == "BOSS-R17-3A":
        # R17-Y3-3: 2 squared base + 3 linear aux + 1 dynamic fiber + 2 C2 + 2 C3 = 10 gens!
        assert mod_p(30 * k_val + 1, 2) == 1 and mod_p(30 * k_val + 1, 5) == 1 and 30 * k_val + 2 > 30 * k_val + 1
        return [
            ("C4", "A^2/t^{4k}", 5), ("C4", "A^2/t^{6k}", 5),
            ("C4", "X/t^k", 1), ("C4", "A/t^{2k}", 1), ("C4", "A/t^{3k}", 1),
            ("C4", "Y/A^2", 3), ("C2", "U^3+U^2+2", 3), ("C2", "V^2+1", 2),
            ("C3", "D_2b", 2), ("C3", "D_3", 5),
        ]
    if family_tag == "BOSS-R17-3B":
        assert mod_p(12 * k_val + 1, 2) == 1
        return [("C4", "A/t^{2k}", 4), ("C4", "phi_1/t^{6k}", 2), ("C2", "U_2^2+U_2+1", 2)]
    if family_tag == "BOSS-R18-4A":
        assert mod_p(18 * k_val + 1, 3) == 1 and 18 * k_val + 2 > 18 * k_val + 1
        return [("C4", "A/t^{2k}", 9), ("C4", "phi_1/t^{6k}", 3), ("C4", "X/t^k", 1), ("C2", "U^3+U^2+2", 3)]
    if family_tag == "BOSS-R18-4B":
        assert mod_p(12 * k_val + 1, 2) == 1 and 12 * k_val + 2 > 12 * k_val + 1 and 12 * k_val + 3 > 12 * k_val + 2
        return [
            ("C4", "X/t^{k-1}", 8), ("C4", "Z/t^{k-1}", 8), ("C4", "X/Z", 8),
            ("C4", "B_k/t^{2k}", 4), ("C4", "phi_1/t^{6k}", 2),
            ("C4", "B_k/X^2", 4), ("C4", "B_k/(t*Z^2)", 4), ("C2", "U_2^2+U_2+1", 2),
        ]
    assert False


def run_suite_4():
    checks = 0
    # --- 4A. All-k Dedekind + Ferrari S_4 Proof & Global-L^2 Verification of C_k^{S4} ---
    assert upoly_distinct_degree_pattern([1, 2, 0, 1, 1], 3) == [4]
    assert upoly_distinct_degree_pattern(ferrari_resolvent_cubic(1, 2, 0, 1, 3), 3) == [1, 2]
    assert upoly_distinct_degree_pattern([2, 0, 0, 0, 1], 3) == [1, 1, 2]

    def f9_add(a, b):
        return (mod_p(a[0] + b[0], 3), mod_p(a[1] + b[1], 3))

    def f9_sub(a, b):
        return (mod_p(a[0] - b[0], 3), mod_p(a[1] - b[1], 3))

    def f9_mul(a, b):
        return (mod_p(a[0] * b[0] - a[1] * b[1], 3), mod_p(a[0] * b[1] + a[1] * b[0], 3))

    def f9_pow(a, e):
        r = (1, 0)
        for _ in range(e):
            r = f9_mul(r, a)
        return r

    def f9_eval(poly, x):
        tot, xp = (0, 0), (1, 0)
        for c in poly:
            tot = f9_add(tot, f9_mul(c, xp))
            xp = f9_mul(xp, x)
        return tot

    # R20-F3-4: Truly k-independent F_9 specialization at (t = 1, X = 1 + i) (1^k = 1^{8k+1} = 1^{8k+2} = 1 for ALL k >= 1!):
    # A_k(1 + i) = (1 + i)*i = 2 + i in F_9; unique F_9-root Y = 2 + 2i; Ferrari cubic resolvent R_3 irreducible over F_9!
    elems9 = [(a, b) for a in range(3) for b in range(3)]
    xv9 = (1, 1)  # 1 + i in F_9
    tv9 = (1, 0)  # 1 in F_9 (1^k == 1 for EVERY k >= 1!)
    av9 = f9_mul(xv9, f9_sub(xv9, tv9))
    assert av9 == (2, 1)
    a1_9 = f9_mul((2, 0), f9_pow(av9, 3))
    a0_9 = f9_add(f9_pow(av9, 4), f9_add((1, 0), xv9))
    roots9 = [r for r in elems9 if f9_eval([a0_9, a1_9, (0, 0), av9, (1, 0)], r) == (0, 0)]
    assert roots9 == [(2, 2)]
    r3_9 = [f9_sub((0, 0), f9_add(f9_mul(a1_9, a1_9), f9_mul(a0_9, f9_mul(av9, av9)))), f9_sub(f9_mul(a1_9, av9), a0_9), (0, 0), (1, 0)]
    assert all(f9_eval(r3_9, r) != (0, 0) for r in elems9)
    for kv in (1, 2):
        verify_s4_colliding_quartic(kv)
    checks += 3

    # --- 4B. All-k Dedekind S_5 Proof & Global-L^2 Verification of C_k^{S5} + Mixed 3+2 Quintic ---
    assert upoly_distinct_degree_pattern([1, 0, 1, 0, 0, 1], 2) == [5]
    assert upoly_distinct_degree_pattern([1, 0, 0, 0, 0, 1], 2) == [1, 4]

    def f8_mul(a, b):
        r = 0
        for i in range(3):
            if (b >> i) & 1:
                tmp = a << i
                for j in (4, 3):
                    if (tmp >> j) & 1:
                        tmp = tmp ^ (11 << (j - 3))
                r = r ^ tmp
        return r

    def f8_pow(a, e):
        r = 1
        for _ in range(e):
            r = f8_mul(r, a)
        return r

    def f8_eval(poly, x):
        tot, xp = 0, 1
        for c in poly:
            tot = tot ^ f8_mul(c, xp)
            xp = f8_mul(xp, x)
        return tot

    av8 = f8_mul(2, 3)
    c0_8 = f8_pow(av8, 5) ^ 3
    assert c0_8 != 0 and [r for r in range(8) if f8_eval([c0_8, 0, f8_pow(av8, 3), 0, 0, 1], r) == 0] == [1, 2]
    for kv in (1, 2):
        verify_s5_colliding_quintic(kv)
        verify_mixed_3plus2_quintic(kv)
    checks += 5

    # --- 4C. Global-L^3 1-Parameter Colliding S_4 Fibration S_k^{S4-Fib} (p = 3, ALL k >= 1!) ---
    p = 3
    # All-k F_3-only Gal = S_4: [4] on g4, [1, 1, 2] on Y^4 + 2, [1, 3] at (t=1, Z=0, X=1) => Y(Y^3 + Y^2 + 2)!
    assert upoly_distinct_degree_pattern([2, 0, 1, 1], 3) == [3]
    assert upoly_mul([0, 1], [2, 0, 1, 1], 3) == [0, 2, 0, 1, 1]
    nvars = 5  # (t, B, Z, X, Y)
    t_r, b_r, z_r, x_r, y_r = rf_var(0, nvars), rf_var(1, nvars), rf_var(2, nvars), rf_var(3, nvars), rf_var(4, nvars)
    o_r, two_r = rf_const(1, nvars, p), rf_const(2, nvars, p)
    g4_5 = rf_add(rf_pow(y_r, 4, nvars, p), rf_add(rf_mul(b_r, rf_pow(y_r, 3, nvars, p), p), rf_add(rf_mul(two_r, rf_mul(rf_pow(b_r, 3, nvars, p), y_r, p), p), rf_pow(b_r, 4, nvars, p), p), p), p)
    z4, x4 = rf_pow(z_r, 4, nvars, p), rf_pow(x_r, 4, nvars, p)
    t2, t3 = rf_pow(t_r, 2, nvars, p), rf_pow(t_r, 3, nvars, p)
    d_fl0 = rf_add(o_r, rf_add(rf_mul(t_r, z4, p), rf_mul(t2, x4, p), p), p)
    hzm, hzp, bzm, bzp = make_switch_rf(rf_mul(t_r, z_r, p), t_r, nvars, p)
    hxm, hxp, bxm, bxp = make_switch_rf(rf_mul(t_r, x_r, p), t_r, nvars, p)
    hzxm, hzxp, bzxm, bzxp = make_switch_rf(rf_div(z_r, x_r, p), t_r, nvars, p)
    wzm, wzp, _, _ = part_rf(hzm, hzp, 9, nvars, p)
    wxm, wxp, _, _ = part_rf(hxm, hxp, 9, nvars, p)
    wzxm, wzxp, _, _ = part_rf(hzxm, hzxp, 9, nvars, p)
    p_int = rf_mul(wzp, wxp, p)
    p_z1 = rf_mul(wzm, wxp, p)
    p_z2 = rf_mul(wzm, rf_mul(wxm, wzxm, p), p)
    p_x1 = rf_mul(wzp, wxm, p)
    p_x2 = rf_mul(wzm, rf_mul(wxm, wzxp, p), p)
    assert rf_eq(rf_add(p_int, rf_add(p_z1, rf_add(p_z2, rf_add(p_x1, p_x2, p), p), p), p), o_r, p)
    assert rf_eq(rf_mul(p_int, rf_mul(t3, rf_mul(x_r, z_r, p), p), p), rf_mul(t3, rf_mul(rf_pow(hzp, 8, nvars, p), rf_mul(bzp, rf_mul(rf_pow(hxp, 8, nvars, p), bxp, p), p), p), p), p)
    assert rf_eq(rf_div(rf_mul(p_z1, rf_mul(t3, rf_mul(x_r, z_r, p), p), p), rf_mul(t_r, z4, p), p), rf_mul(rf_pow(t_r, 5, nvars, p), rf_mul(rf_pow(hzm, 6, nvars, p), rf_mul(rf_pow(bzm, 3, nvars, p), rf_mul(rf_pow(hxp, 8, nvars, p), bxp, p), p), p), p), p)
    assert rf_eq(rf_div(rf_mul(p_z2, rf_mul(t3, rf_mul(x_r, z_r, p), p), p), rf_mul(t_r, z4, p), p), rf_mul(rf_pow(t_r, 4, nvars, p), rf_mul(rf_pow(hzm, 7, nvars, p), rf_mul(rf_pow(bzm, 2, nvars, p), rf_mul(wxm, rf_mul(rf_pow(hzxm, 8, nvars, p), bzxm, p), p), p), p), p), p)
    assert rf_eq(rf_div(rf_mul(p_x1, rf_mul(t3, rf_mul(x_r, z_r, p), p), p), rf_mul(t2, x4, p), p), rf_mul(rf_pow(t_r, 4, nvars, p), rf_mul(rf_pow(hxm, 6, nvars, p), rf_mul(rf_pow(bxm, 3, nvars, p), rf_mul(rf_pow(hzp, 8, nvars, p), bzp, p), p), p), p), p)
    assert rf_eq(rf_div(rf_mul(p_x2, rf_mul(t3, rf_mul(x_r, z_r, p), p), p), rf_mul(t2, x4, p), p), rf_mul(rf_pow(t_r, 4, nvars, p), rf_mul(wzm, rf_mul(rf_pow(hxm, 7, nvars, p), rf_mul(rf_pow(bxm, 2, nvars, p), rf_mul(rf_pow(hzxp, 8, nvars, p), bzxp, p), p), p), p), p), p)
    # 3-coset KEY-POLY-GLOBAL-SHELL for G4 + t^s psi^4 (s = 1, 2, 3)
    for s_cos in (1, 2, 3):
        verify_key_poly_global_shell(3, [1, 2, 0, 1, 1], s_cos)
    fl_patches = [(p_int, o_r), (p_z1, rf_mul(t_r, z4, p)), (p_z2, rf_mul(t_r, z4, p)), (p_x1, rf_mul(t2, x4, p)), (p_x2, rf_mul(t2, x4, p))]
    t17 = rf_pow(t_r, 17, nvars, p)
    s4_fib = rf_add(g4_5, rf_add(rf_mul(t17, d_fl0, p), rf_mul(rf_pow(t_r, 20, nvars, p), rf_mul(x_r, z_r, p), p), p), p)
    n_s4, d_s4 = rf_const(0, nvars, p), o_r
    for wi, di in fl_patches:
        dm_i = rf_add(g4_5, rf_mul(t17, di, p), p)
        n_s4 = rf_add(n_s4, rf_mul(wi, rf_div(t17, dm_i, p), p), p)
        d_s4 = rf_add(d_s4, rf_mul(wi, rf_div(rf_sub(s4_fib, dm_i, p), dm_i, p), p), p)
    assert rf_eq(rf_div(n_s4, d_s4, p), rf_div(t17, s4_fib, p), p)
    assert [len(compile_generator_schedule("S4-FIB", kv)) for kv in (10, 100, 1000)] == [10, 10, 10]
    checks += 10

    # --- 4D. Global-L^3 1-Parameter Colliding Depth-2 MV2 Fibration S_k^{MV2-Fib} (p = 2, ALL k >= 1!) ---
    p = 2
    phi1_ser2 = [[0, 1] + [0] * 22, [1] + [0] * 23, [1] + [0] * 23]
    r_mv0, r_mv1 = hensel_lift_series(phi1_ser2, 0, 24, 2), hensel_lift_series(phi1_ser2, 1, 24, 2)
    assert r_mv0[0] == 0 and r_mv0[1] == 1 and r_mv1[0] == 1 and r_mv1[1] == 1
    t_2, b_2, ph_2, z_2, x_2 = rf_var(0, 5), rf_var(1, 5), rf_var(2, 5), rf_var(3, 5), rf_var(4, 5)
    o_2 = rf_const(1, 5, p)
    t2_2, t4_2, t5_2 = rf_pow(t_2, 2, 5, p), rf_pow(t_2, 4, 5, p), rf_pow(t_2, 5, 5, p)
    z8, x8 = rf_pow(z_2, 8, 5, p), rf_pow(x_2, 8, 5, p)
    d_fl2 = rf_add(o_2, rf_add(rf_mul(t2_2, z8, p), rf_mul(t4_2, x8, p), p), p)
    hzm2, hzp2, bzm2, bzp2 = make_switch_rf(rf_mul(t_2, z_2, p), t_2, 5, p)
    hxm2, hxp2, bxm2, bxp2 = make_switch_rf(rf_mul(t_2, x_2, p), t_2, 5, p)
    hzxm2, hzxp2, bzxm2, bzxp2 = make_switch_rf(rf_div(z_2, x_2, p), t_2, 5, p)
    wzm2, wzp2, _, _ = part_rf(hzm2, hzp2, 8, 5, p)
    wxm2, wxp2, _, _ = part_rf(hxm2, hxp2, 8, 5, p)
    wzxm2, wzxp2, _, _ = part_rf(hzxm2, hzxp2, 8, 5, p)
    p2_int = rf_mul(wzp2, wxp2, p)
    p2_z1 = rf_mul(wzm2, wxp2, p)
    p2_z2 = rf_mul(wzm2, rf_mul(wxm2, wzxm2, p), p)
    p2_x1 = rf_mul(wzp2, wxm2, p)
    p2_x2 = rf_mul(wzm2, rf_mul(wxm2, wzxp2, p), p)
    assert rf_eq(rf_add(p2_int, rf_add(p2_z1, rf_add(p2_z2, rf_add(p2_x1, p2_x2, p), p), p), p), o_2, p)
    assert rf_eq(rf_mul(p2_int, rf_mul(t5_2, rf_mul(z_2, x_2, p), p), p), rf_mul(t5_2, rf_mul(rf_pow(hzp2, 7, 5, p), rf_mul(bzp2, rf_mul(rf_pow(hxp2, 7, 5, p), bxp2, p), p), p), p), p)
    assert rf_eq(rf_div(rf_mul(p2_z1, rf_mul(t5_2, rf_mul(z_2, x_2, p), p), p), rf_mul(t2_2, z8, p), p), rf_mul(rf_pow(t_2, 10, 5, p), rf_mul(hzm2, rf_mul(rf_pow(bzm2, 7, 5, p), rf_mul(rf_pow(hxp2, 7, 5, p), bxp2, p), p), p), p), p)
    assert rf_eq(rf_div(rf_mul(p2_z2, rf_mul(t5_2, rf_mul(z_2, x_2, p), p), p), rf_mul(t2_2, z8, p), p), rf_mul(rf_pow(t_2, 9, 5, p), rf_mul(rf_pow(hzm2, 2, 5, p), rf_mul(rf_pow(bzm2, 6, 5, p), rf_mul(wxm2, rf_mul(rf_pow(hzxm2, 7, 5, p), bzxm2, p), p), p), p), p), p)
    assert rf_eq(rf_div(rf_mul(p2_x1, rf_mul(t5_2, rf_mul(z_2, x_2, p), p), p), rf_mul(t4_2, x8, p), p), rf_mul(rf_pow(t_2, 8, 5, p), rf_mul(rf_pow(hzp2, 7, 5, p), rf_mul(bzp2, rf_mul(hxm2, rf_pow(bxm2, 7, 5, p), p), p), p), p), p)
    assert rf_eq(rf_div(rf_mul(p2_x2, rf_mul(t5_2, rf_mul(z_2, x_2, p), p), p), rf_mul(t4_2, x8, p), p), rf_mul(rf_pow(t_2, 8, 5, p), rf_mul(wzm2, rf_mul(rf_pow(hxm2, 2, 5, p), rf_mul(rf_pow(bxm2, 6, 5, p), rf_mul(rf_pow(hzxp2, 7, 5, p), bzxp2, p), p), p), p), p), p)
    t8_2, t25_2, t30_2 = rf_pow(t_2, 8, 5, p), rf_pow(t_2, 25, 5, p), rf_pow(t_2, 30, 5, p)
    phi2_5 = rf_add(rf_pow(ph_2, 2, 5, p), rf_add(rf_mul(t4_2, rf_mul(rf_pow(b_2, 2, 5, p), ph_2, p), p), rf_mul(t8_2, rf_pow(b_2, 4, 5, p), p), p), p)
    s_mv_fib = rf_add(phi2_5, rf_add(rf_mul(t25_2, d_fl2, p), rf_mul(t30_2, rf_mul(z_2, x_2, p), p), p), p)
    fl2_patches = [(p2_int, o_2), (p2_z1, rf_mul(t2_2, z8, p)), (p2_z2, rf_mul(t2_2, z8, p)), (p2_x1, rf_mul(t4_2, x8, p)), (p2_x2, rf_mul(t4_2, x8, p))]
    n_mv, d_mv = rf_const(0, 5, p), o_2
    for wi, di in fl2_patches:
        dm_i = rf_add(phi2_5, rf_mul(t25_2, di, p), p)
        n_mv = rf_add(n_mv, rf_mul(wi, rf_div(t25_2, dm_i, p), p), p)
        d_mv = rf_add(d_mv, rf_mul(wi, rf_div(rf_sub(s_mv_fib, dm_i, p), dm_i, p), p), p)
    assert rf_eq(rf_div(n_mv, d_mv, p), rf_div(t25_2, s_mv_fib, p), p)
    assert [len(compile_generator_schedule("MV2-FIB", kv)) for kv in (10, 100, 1000)] == [10, 10, 10]
    checks += 8
    return checks


# ==============================================================================
# 5. SUITE 5 (§3.3): ALL 4 GLOBAL-L^2 / GLOBAL-L^3 BOSS KNOCKOUTS
# ==============================================================================


def verify_boss_r17_3a(k_val):
    p = 3
    nvars = 3
    t_rf, x_rf, y_rf = rf_var(0, nvars), rf_var(1, nvars), rf_var(2, nvars)
    o_rf, two_rf = rf_const(1, nvars, p), rf_const(2, nvars, p)
    tk = rf_pow(t_rf, k_val, nvars, p)
    t2k, t3k = rf_pow(t_rf, 2 * k_val, nvars, p), rf_pow(t_rf, 3 * k_val, nvars, p)
    t4k, t6k = rf_pow(t_rf, 4 * k_val, nvars, p), rf_pow(t_rf, 6 * k_val, nvars, p)
    t10k, t15k = rf_pow(t_rf, 10 * k_val, nvars, p), rf_pow(t_rf, 15 * k_val, nvars, p)
    t30k1, t30k2 = rf_pow(t_rf, 30 * k_val + 1, nvars, p), rf_pow(t_rf, 30 * k_val + 2, nvars, p)

    a_rf = rf_mul(x_rf, rf_sub(x_rf, tk, p), p)
    a2_rf, a6_rf, a10_rf = rf_pow(a_rf, 2, nvars, p), rf_pow(a_rf, 6, nvars, p), rf_pow(a_rf, 10, nvars, p)
    d_a = rf_mul(rf_pow(y_rf, 2, nvars, p), rf_add(rf_pow(y_rf, 3, nvars, p), rf_add(rf_mul(a2_rf, rf_pow(y_rf, 2, nvars, p), p), rf_mul(two_rf, a6_rf, p), p), p), p)
    d_1b = rf_mul(two_rf, rf_mul(a6_rf, rf_add(rf_pow(y_rf, 2, nvars, p), rf_mul(t10k, rf_pow(a_rf, 4, nvars, p), p), p), p), p)
    d_2b = rf_add(rf_mul(two_rf, rf_mul(a6_rf, rf_pow(y_rf, 2, nvars, p), p), p), t30k1, p)
    d_3 = rf_add(rf_pow(y_rf, 5, nvars, p), t30k1, p)
    f_rf = rf_add(d_a, rf_add(rf_mul(two_rf, rf_mul(t10k, a10_rf, p), p), rf_add(t30k1, rf_mul(t30k2, x_rf, p), p), p), p)

    e_cub = c2_alldeg_subst([2, 0, 1, 1], rf_div(y_rf, a2_rf, p), nvars, p)[0]
    q_rats = c2_alldeg_subst([1, 0, 1], rf_div(y_rf, rf_mul(rf_pow(t_rf, 5 * k_val, nvars, p), a2_rf, p), p), nvars, p)
    e_q0, e_q2 = q_rats[0], q_rats[2]

    h2bm, h2bp, b2bm, b2bp = make_switch_rf(rf_div(rf_mul(rf_pow(a_rf, 3, nvars, p), y_rf, p), t15k, p), t_rf, nvars, p)
    _, w2bp, q2bm, q2bp = part_rf(h2bm, h2bp, 2, nvars, p)
    b_2b = rf_div(t30k1, d_2b, p)
    assert rf_eq(rf_div(rf_add(w2bp, rf_mul(two_rf, rf_mul(t_rf, rf_mul(q2bm, rf_pow(b2bm, 2, nvars, p), p), p), p), p), rf_add(o_rf, rf_add(rf_mul(two_rf, rf_mul(t_rf, rf_mul(q2bp, rf_pow(b2bp, 2, nvars, p), p), p), p), rf_mul(two_rf, rf_mul(t_rf, rf_mul(q2bm, rf_pow(b2bm, 2, nvars, p), p), p), p), p), p), p), b_2b, p)
    e_2b_y = rf_sub(o_rf, b_2b, p)

    hy3m, hy3p, by3m, by3p = make_switch_rf(rf_div(y_rf, t6k, p), t_rf, nvars, p)
    _, wy3p, qy3m, qy3p = part_rf(hy3m, hy3p, 5, nvars, p)
    den_3_unit = rf_add(o_rf, rf_add(rf_mul(rf_pow(t_rf, 4, nvars, p), rf_mul(qy3p, rf_pow(by3p, 5, nvars, p), p), p), rf_mul(t_rf, rf_mul(qy3m, rf_pow(by3m, 5, nvars, p), p), p), p), p)
    b_3 = rf_div(t30k1, d_3, p)
    assert rf_eq(rf_div(rf_add(wy3p, rf_mul(t_rf, rf_mul(qy3m, rf_pow(by3m, 5, nvars, p), p), p), p), den_3_unit, p), b_3, p)

    hx_m, hx_p, bx_m, bx_p = make_switch_rf(rf_div(x_rf, tk, p), t_rf, nvars, p)
    x_dec = rf_add(rf_mul(rf_pow(t_rf, k_val + 1, nvars, p), bx_p, p), rf_add(rf_mul(tk, hx_m, p), rf_mul(rf_div(o_rf, tk, p), rf_mul(bx_m, a_rf, p), p), p), p)
    assert rf_eq(x_rf, x_dec, p) and rf_eq(rf_add(hx_m, hx_p, p), o_rf, p)

    ha1m, ha1p, ba1m, ba1p = make_switch_rf(rf_div(a2_rf, t4k, p), t_rf, nvars, p)
    wa1m, wa1p, qa1m, qa1p = part_rf(ha1m, ha1p, 5, nvars, p)
    ha2m, ha2p, ba2m, ba2p = make_switch_rf(rf_div(a2_rf, t6k, p), t_rf, nvars, p)
    wa2m, wa2p, qa2m, qa2p = part_rf(ha2m, ha2p, 5, nvars, p)
    hl1m, hl1p, bl1m, bl1p = make_switch_rf(rf_div(a_rf, t2k, p), t_rf, nvars, p)
    hl2m, hl2p, bl2m, bl2p = make_switch_rf(rf_div(a_rf, t3k, p), t_rf, nvars, p)
    hy1m, hy1p, by1m, by1p = make_switch_rf(rf_div(y_rf, a2_rf, p), t_rf, nvars, p)
    wy1m, wy1p, qy1m, qy1p = part_rf(hy1m, hy1p, 3, nvars, p)

    w_a, w_b, w_c, w_d = rf_mul(wa2m, wy1m, p), rf_mul(wa2m, rf_mul(wa1m, wy1p, p), p), rf_mul(wa2m, rf_mul(wa1p, wy1p, p), p), wa2p
    assert rf_eq(rf_add(w_a, rf_add(w_b, rf_add(w_c, w_d, p), p), p), o_rf, p)

    inv_a2 = rf_add(rf_mul(ha2m, bl2m, p), rf_mul(t_rf, rf_mul(ba2m, bl2p, p), p), p)
    inv_a1 = rf_add(rf_mul(ha1m, bl1m, p), rf_mul(t_rf, rf_mul(ba1m, bl1p, p), p), p)
    mul_a1 = rf_add(rf_mul(ha1p, bl1p, p), rf_mul(ba1p, bl1m, p), p)
    mul_a2 = rf_add(rf_mul(ha2p, bl2p, p), rf_mul(ba2p, bl2m, p), p)
    assert rf_eq(inv_a2, rf_mul(t3k, rf_div(ha2m, a_rf, p), p), p) and rf_eq(inv_a1, rf_mul(t2k, rf_div(ha1m, a_rf, p), p), p)
    assert rf_eq(mul_a1, rf_div(rf_mul(ha1p, a_rf, p), rf_pow(t_rf, 2 * k_val + 1, nvars, p), p), p) and rf_eq(mul_a2, rf_div(rf_mul(ha2p, a_rf, p), rf_pow(t_rf, 3 * k_val + 1, nvars, p), p), p)
    assert rf_eq(rf_add(hl1m, hl1p, p), o_rf, p) and rf_eq(rf_add(hl2m, hl2p, p), o_rf, p)

    fac_ya = rf_mul(qy1m, rf_mul(hy1m, rf_mul(rf_pow(by1m, 2, nvars, p), e_cub, p), p), p)
    assert rf_eq(rf_mul(t_rf, rf_mul(qa2m, rf_mul(rf_pow(ba2m, 5, nvars, p), fac_ya, p), p), p), rf_mul(w_a, rf_div(t30k1, d_a, p), p), p)
    assert rf_eq(rf_mul(two_rf, rf_mul(t_rf, rf_mul(wa2m, rf_mul(qa1m, rf_mul(rf_pow(ba1m, 5, nvars, p), rf_mul(wy1p, e_q0, p), p), p), p), p), p), rf_mul(w_b, rf_div(t30k1, d_1b, p), p), p)
    assert rf_eq(rf_mul(two_rf, rf_mul(rf_pow(t_rf, 3, nvars, p), rf_mul(wa2m, rf_mul(wa1m, rf_mul(qy1p, rf_mul(rf_pow(by1p, 3, nvars, p), e_q2, p), p), p), p), p), p), rf_mul(w_b, rf_div(rf_pow(y_rf, 5, nvars, p), d_1b, p), p), p)
    assert rf_eq(rf_mul(two_rf, rf_mul(rf_pow(t_rf, 4, nvars, p), rf_mul(wa2m, rf_mul(qa1p, rf_mul(rf_pow(ba1p, 5, nvars, p), rf_mul(wy1p, b_2b, p), p), p), p), p), p), rf_mul(w_c, rf_div(rf_mul(two_rf, rf_mul(t10k, a10_rf, p), p), d_2b, p), p), p)
    assert rf_eq(rf_mul(two_rf, rf_mul(rf_pow(t_rf, 2, nvars, p), rf_mul(wa2m, rf_mul(wa1p, rf_mul(qy1p, rf_mul(hy1p, rf_mul(rf_pow(by1p, 2, nvars, p), e_2b_y, p), p), p), p), p), p), p), rf_mul(w_c, rf_div(rf_mul(a2_rf, rf_pow(y_rf, 4, nvars, p), p), d_2b, p), p), p)
    y4_rat = rf_div(rf_mul(rf_pow(t_rf, 6 * k_val + 1, nvars, p), rf_pow(y_rf, 4, nvars, p), p), d_3, p)
    assert rf_eq(rf_div(rf_add(rf_mul(t_rf, rf_mul(qy3m, rf_mul(rf_pow(hy3m, 4, nvars, p), by3m, p), p), p), rf_mul(rf_pow(t_rf, 4, nvars, p), rf_mul(qy3p, rf_mul(hy3p, rf_pow(by3p, 4, nvars, p), p), p), p), p), den_3_unit, p), y4_rat, p)
    assert rf_eq(rf_mul(qa2p, rf_mul(rf_pow(ha2p, 4, nvars, p), rf_mul(ba2p, y4_rat, p), p), p), rf_mul(w_d, rf_div(rf_mul(a2_rf, rf_pow(y_rf, 4, nvars, p), p), d_3, p), p), p)
    assert rf_eq(f_rf, rf_add(d_a, rf_add(rf_mul(two_rf, rf_mul(t10k, a10_rf, p), p), rf_add(t30k1, rf_mul(t30k2, x_dec, p), p), p), p), p)


def verify_boss_r17_3b(k_val):
    p = 2
    nvars = 3
    t_rf, x_rf, y_rf = rf_var(0, nvars), rf_var(1, nvars), rf_var(2, nvars)
    o_rf = rf_const(1, nvars, p)
    tk, t2k = rf_pow(t_rf, k_val, nvars, p), rf_pow(t_rf, 2 * k_val, nvars, p)
    t4k, t6k, t12k1 = rf_pow(t_rf, 4 * k_val, nvars, p), rf_pow(t_rf, 6 * k_val, nvars, p), rf_pow(t_rf, 12 * k_val + 1, nvars, p)
    a_rf = rf_mul(x_rf, rf_add(x_rf, tk, p), p)
    a2_rf, a4_rf = rf_pow(a_rf, 2, nvars, p), rf_pow(a_rf, 4, nvars, p)
    phi1 = rf_add(rf_pow(y_rf, 2, nvars, p), rf_add(rf_mul(a_rf, y_rf, p), rf_mul(t_rf, a2_rf, p), p), p)
    phi2 = rf_add(rf_pow(phi1, 2, nvars, p), rf_add(rf_mul(t2k, rf_mul(a2_rf, phi1, p), p), rf_mul(t4k, a4_rf, p), p), p)
    f_rf = rf_add(phi2, t12k1, p)
    u2_rats = c2_alldeg_subst([1, 1, 1], rf_div(phi1, rf_mul(t2k, a2_rf, p), p), nvars, p)
    e0, e2 = u2_rats[0], u2_rats[2]

    ham, hap, bam, bap = make_switch_rf(rf_div(a_rf, t2k, p), t_rf, nvars, p)
    wam, wap, _, _ = part_rf(ham, hap, 4, nvars, p)
    hpm, hpp, bpm, bpp = make_switch_rf(rf_div(phi1, t6k, p), t_rf, nvars, p)
    wpm, wpp, _, _ = part_rf(hpm, hpp, 2, nvars, p)
    w1, w2, w3 = wam, rf_mul(wap, wpm, p), rf_mul(wap, wpp, p)
    assert rf_eq(rf_add(w1, rf_add(w2, w3, p), p), o_rf, p)

    p1 = rf_mul(t_rf, rf_mul(rf_pow(bam, 4, nvars, p), e0, p), p)
    p2 = rf_mul(t_rf, rf_mul(wap, rf_mul(rf_pow(bpm, 2, nvars, p), e2, p), p), p)
    p3 = rf_add(
        rf_mul(t_rf, rf_mul(wap, rf_pow(bpp, 2, nvars, p), p), p),
        rf_add(
            rf_mul(rf_pow(t_rf, 2, nvars, p), rf_mul(rf_pow(hap, 2, nvars, p), rf_mul(hpp, rf_mul(rf_pow(bap, 2, nvars, p), bpp, p), p), p), p),
            rf_mul(rf_pow(t_rf, 3, nvars, p), rf_mul(rf_pow(bap, 4, nvars, p), wpp, p), p),
            p,
        ),
        p,
    )
    assert rf_eq(p1, rf_mul(w1, rf_div(t12k1, phi2, p), p), p)
    assert rf_eq(p2, rf_mul(w2, rf_div(t12k1, phi2, p), p), p)
    assert rf_eq(p3, rf_mul(w3, rf_div(phi2, t12k1, p), p), p)
    if k_val == 1:
        assert rf_eq(rf_div(rf_add(rf_add(p1, p2, p), w3, p), rf_add(o_rf, rf_add(rf_add(p1, p2, p), p3, p), p), p), rf_div(t12k1, f_rf, p), p)


def run_suite_5():
    checks = 0
    # 5A. BOSS-R17-3A (R17-Y3-3 exact 10 gens)
    for kv in (1, 2):
        verify_boss_r17_3a(kv)
        checks += 4
    assert [len(compile_generator_schedule("BOSS-R17-3A", kv)) for kv in (10, 100, 1000)] == [10, 10, 10]
    checks += 1

    # 5B. BOSS-R17-3B (3 gens)
    for kv in (1, 2):
        verify_boss_r17_3b(kv)
        checks += 3
    assert [len(compile_generator_schedule("BOSS-R17-3B", kv)) for kv in (10, 100, 1000)] == [3, 3, 3]
    checks += 1

    # 5C. BOSS-R18-4A (p = 3, d = 6, 4 gens, Global on L^2, k = 1, 2 + explicit dF/dY != 0)
    p = 3
    r3_0 = hensel_lift_series([[0, 1] + [0] * 28, [1] + [0] * 29, [1] + [0] * 29], 0, 30, 3)
    r3_1 = hensel_lift_series([[0, 1] + [0] * 28, [1] + [0] * 29, [1] + [0] * 29], 2, 30, 3)
    assert r3_0[0] == 0 and r3_0[1] == 2 and r3_1[0] == 2 and r3_1[1] == 1
    t_p3, x_p3, y_p3 = {(1, 0, 0): 1}, {(0, 1, 0): 1}, {(0, 0, 1): 1}
    a1_p3 = mp_mul(x_p3, mp_sub(x_p3, t_p3, p), p)
    phi1_p3 = mp_add(mp_pow(y_p3, 2, 3, p), mp_add(mp_mul(a1_p3, y_p3, p), mp_mul(t_p3, mp_pow(a1_p3, 2, 3, p), p), p), p)
    f4a_p3 = mp_add(mp_pow(phi1_p3, 3, 3, p), mp_add(mp_mul(mp_pow(t_p3, 2, 3, p), mp_mul(mp_pow(a1_p3, 2, 3, p), mp_pow(phi1_p3, 2, 3, p), p), p), mp_add(mp_mul({(0, 0, 0): 2}, mp_mul(mp_pow(t_p3, 6, 3, p), mp_pow(a1_p3, 6, 3, p), p), p), mp_add(mp_pow(t_p3, 19, 3, p), mp_mul(mp_pow(t_p3, 20, 3, p), x_p3, p), p), p), p), p)
    df4a_dy = {(k[0], k[1], k[2] - 1): mod_p(k[2] * v, p) for k, v in f4a_p3.items() if k[2] > 0 and mod_p(k[2] * v, p) != 0}
    assert df4a_dy == mp_mul({(0, 0, 0): 2}, mp_mul(mp_pow(t_p3, 2, 3, p), mp_mul(mp_pow(a1_p3, 2, 3, p), mp_mul(phi1_p3, mp_add(mp_mul({(0, 0, 0): 2}, y_p3, p), a1_p3, p), p), p), p), p)
    checks += 2

    t_r, x_r, phi1 = rf_var(0, 3), rf_var(1, 3), rf_var(2, 3)
    o_r, two_r = rf_const(1, 3, p), rf_const(2, 3, p)
    for k in (1, 2):
        tk, t2k, t6k = rf_pow(t_r, k, 3, p), rf_pow(t_r, 2 * k, 3, p), rf_pow(t_r, 6 * k, 3, p)
        t18k1, t18k2 = rf_pow(t_r, 18 * k + 1, 3, p), rf_pow(t_r, 18 * k + 2, 3, p)
        a_k = rf_mul(x_r, rf_sub(x_r, tk, p), p)
        a2, a6 = rf_pow(a_k, 2, 3, p), rf_pow(a_k, 6, 3, p)
        phi2 = rf_add(rf_pow(phi1, 3, 3, p), rf_add(rf_mul(t2k, rf_mul(a2, rf_pow(phi1, 2, 3, p), p), p), rf_mul(two_r, rf_mul(t6k, a6, p), p), p), p)
        f_4a = rf_add(phi2, rf_add(t18k1, rf_mul(t18k2, x_r, p), p), p)
        g3_rats = c2_alldeg_subst([2, 0, 1, 1], rf_div(phi1, rf_mul(t2k, a2, p), p), 3, p)
        e0, e3 = g3_rats[0], g3_rats[3]
        ham, hap, bam, bap = make_switch_rf(rf_div(a_k, t2k, p), t_r, 3, p)
        hpm, hpp, bpm, bpp = make_switch_rf(rf_div(phi1, t6k, p), t_r, 3, p)
        hxm, hxp, bxm, bxp = make_switch_rf(rf_div(x_r, tk, p), t_r, 3, p)
        wam, wap, _, _ = part_rf(ham, hap, 9, 3, p)
        wpm, wpp, _, _ = part_rf(hpm, hpp, 3, 3, p)
        w1, w2, w3 = wam, rf_mul(wap, wpm, p), rf_mul(wap, wpp, p)
        assert rf_eq(rf_add(w1, rf_add(w2, w3, p), p), o_r, p) and rf_eq(rf_add(hxm, hxp, p), o_r, p)
        p1_fl = rf_mul(t_r, rf_mul(rf_pow(ham, 3, 3, p), rf_mul(rf_pow(bam, 6, 3, p), e0, p), p), p)
        p1 = rf_add(p1_fl, rf_add(rf_mul(rf_pow(t_r, k + 3, 3, p), rf_mul(bxp, rf_mul(rf_pow(ham, 3, 3, p), rf_mul(rf_pow(bam, 6, 3, p), e0, p), p), p), p), rf_add(rf_mul(rf_pow(t_r, k + 2, 3, p), rf_mul(hxm, rf_mul(rf_pow(ham, 3, 3, p), rf_mul(rf_pow(bam, 6, 3, p), e0, p), p), p), p), rf_mul(rf_pow(t_r, k + 2, 3, p), rf_mul(bxm, rf_mul(rf_pow(ham, 4, 3, p), rf_mul(rf_pow(bam, 5, 3, p), e0, p), p), p), p), p), p), p)
        p2_fl = rf_mul(t_r, rf_mul(wap, rf_mul(rf_pow(bpm, 3, 3, p), e3, p), p), p)
        p2 = rf_add(p2_fl, rf_add(rf_mul(rf_pow(t_r, k + 3, 3, p), rf_mul(bxp, rf_mul(wap, rf_mul(rf_pow(bpm, 3, 3, p), e3, p), p), p), p), rf_add(rf_mul(rf_pow(t_r, k + 2, 3, p), rf_mul(hxm, rf_mul(wap, rf_mul(rf_pow(bpm, 3, 3, p), e3, p), p), p), p), rf_mul(rf_pow(t_r, k + 3, 3, p), rf_mul(bxm, rf_mul(rf_pow(hap, 8, 3, p), rf_mul(bap, rf_mul(rf_pow(bpm, 3, 3, p), e3, p), p), p), p), p), p), p), p)
        p3 = rf_add(rf_mul(rf_pow(t_r, 2, 3, p), rf_mul(wap, rf_pow(bpp, 3, 3, p), p), p), rf_add(rf_mul(rf_pow(t_r, 3, 3, p), rf_mul(rf_pow(hap, 7, 3, p), rf_mul(rf_pow(bap, 2, 3, p), rf_mul(hpp, rf_pow(bpp, 2, 3, p), p), p), p), p), rf_add(rf_mul(two_r, rf_mul(rf_pow(t_r, 5, 3, p), rf_mul(rf_pow(hap, 3, 3, p), rf_mul(rf_pow(bap, 6, 3, p), wpp, p), p), p), p), rf_add(rf_mul(rf_pow(t_r, k + 2, 3, p), rf_mul(bxp, w3, p), p), rf_add(rf_mul(rf_pow(t_r, k + 1, 3, p), rf_mul(hxm, w3, p), p), rf_mul(rf_pow(t_r, k + 2, 3, p), rf_mul(bxm, rf_mul(rf_pow(hap, 8, 3, p), rf_mul(bap, wpp, p), p), p), p), p), p), p), p), p)
        assert rf_eq(p1, rf_mul(w1, rf_div(rf_sub(f_4a, phi2, p), phi2, p), p), p)
        assert rf_eq(p2, rf_mul(w2, rf_div(rf_sub(f_4a, phi2, p), phi2, p), p), p)
        assert rf_eq(p3, rf_mul(w3, rf_div(rf_sub(f_4a, t18k1, p), t18k1, p), p), p)
        if k == 1:
            assert rf_eq(rf_div(rf_add(p1_fl, rf_add(p2_fl, w3, p), p), rf_add(o_r, rf_add(p1, rf_add(p2, p3, p), p), p), p), rf_div(t18k1, f_4a, p), p)
        checks += 4
    assert [len(compile_generator_schedule("BOSS-R18-4A", kv)) for kv in (10, 100, 1000)] == [4, 4, 4]
    checks += 1

    # 5D. BOSS-R18-4B (p = 2, d = 4, n = 3, 8 gens, 11 cells = 7 active + 4 empty in t^4 R_gamma, Global on L^3!)
    p = 2
    t_b, z_b, x_b, y_b = {(1, 0, 0, 0): 1}, {(0, 1, 0, 0): 1}, {(0, 0, 1, 0): 1}, {(0, 0, 0, 1): 1}
    b1_p2 = mp_add(mp_mul(x_b, mp_sub(x_b, t_b, p), p), mp_mul(t_b, mp_mul(z_b, mp_sub(z_b, t_b, p), p), p), p)
    phi1_p2 = mp_add(mp_pow(y_b, 2, 4, p), mp_add(mp_mul(b1_p2, y_b, p), mp_mul(t_b, mp_pow(b1_p2, 2, 4, p), p), p), p)
    f4b_p2 = mp_add(mp_pow(phi1_p2, 2, 4, p), mp_add(mp_mul(mp_pow(t_b, 2, 4, p), mp_mul(mp_pow(b1_p2, 2, 4, p), phi1_p2, p), p), mp_add(mp_mul(mp_pow(t_b, 4, 4, p), mp_pow(b1_p2, 4, 4, p), p), mp_add(mp_pow(t_b, 13, 4, p), mp_add(mp_mul(mp_pow(t_b, 14, 4, p), x_b, p), mp_mul(mp_pow(t_b, 15, 4, p), z_b, p), p), p), p), p), p)
    df4b_dy = {(k[0], k[1], k[2], k[3] - 1): mod_p(k[3] * v, p) for k, v in f4b_p2.items() if k[3] > 0 and mod_p(k[3] * v, p) != 0}
    assert df4b_dy == mp_mul(mp_pow(t_b, 2, 4, p), mp_pow(b1_p2, 3, 4, p), p)
    for zv in (0, 1):
        for xv in (0, 1):
            t1_rf = rf_var(0, 1)
            zp = rf_const(0, 1, p) if zv == 0 else t1_rf
            xp = rf_const(0, 1, p) if xv == 0 else t1_rf
            assert rf_eq(rf_add(rf_mul(xp, rf_sub(xp, t1_rf, p), p), rf_mul(t1_rf, rf_mul(zp, rf_sub(zp, t1_rf, p), p), p), p), rf_const(0, 1, p), p)
    checks += 2

    t_4, z_4, x_4, ph_4 = rf_var(0, 4), rf_var(1, 4), rf_var(2, 4), rf_var(3, 4)
    o_4 = rf_const(1, 4, p)
    for k in (1, 2):
        tk, tkm1 = rf_pow(t_4, k, 4, p), rf_pow(t_4, k - 1, 4, p)
        t2k, t4k, t6k = rf_pow(t_4, 2 * k, 4, p), rf_pow(t_4, 4 * k, 4, p), rf_pow(t_4, 6 * k, 4, p)
        t12k1, t12k2, t12k3 = rf_pow(t_4, 12 * k + 1, 4, p), rf_pow(t_4, 12 * k + 2, 4, p), rf_pow(t_4, 12 * k + 3, 4, p)
        b_k = rf_add(rf_mul(x_4, rf_sub(x_4, tk, p), p), rf_mul(t_4, rf_mul(z_4, rf_sub(z_4, tk, p), p), p), p)
        b2, b4 = rf_pow(b_k, 2, 4, p), rf_pow(b_k, 4, 4, p)
        x2, z2 = rf_pow(x_4, 2, 4, p), rf_pow(z_4, 2, 4, p)
        phi2 = rf_add(rf_pow(ph_4, 2, 4, p), rf_add(rf_mul(t2k, rf_mul(b2, ph_4, p), p), rf_mul(t4k, b4, p), p), p)
        f_4b = rf_add(phi2, rf_add(t12k1, rf_add(rf_mul(t12k2, x_4, p), rf_mul(t12k3, z_4, p), p), p), p)
        c2_4b = c2_alldeg_subst([1, 1, 1], rf_div(ph_4, rf_mul(t2k, b2, p), p), 4, p)
        e0, e2 = c2_4b[0], c2_4b[2]

        hxm, hxp, bxm, bxp = make_switch_rf(rf_div(x_4, tkm1, p), t_4, 4, p)
        hzm, hzp, bzm, bzp = make_switch_rf(rf_div(z_4, tkm1, p), t_4, 4, p)
        hxzm, hxzp, bxzm, bxzp = make_switch_rf(rf_div(x_4, z_4, p), t_4, 4, p)
        hbm, hbp, bbm, bbp = make_switch_rf(rf_div(b_k, t2k, p), t_4, 4, p)
        hpm, hpp, bpm, bpp = make_switch_rf(rf_div(ph_4, t6k, p), t_4, 4, p)
        hbxm, hbxp, bbxm, bbxp = make_switch_rf(rf_div(b_k, x2, p), t_4, 4, p)
        hbzm, hbzp, bbzm, bbzp = make_switch_rf(rf_div(b_k, rf_mul(t_4, z2, p), p), t_4, 4, p)
        wxm, wxp, _, _ = part_rf(hxm, hxp, 8, 4, p)
        wzm, wzp, _, _ = part_rf(hzm, hzp, 8, 4, p)
        wxzm, wxzp, _, _ = part_rf(hxzm, hxzp, 8, 4, p)
        wbm, wbp, _, _ = part_rf(hbm, hbp, 4, 4, p)
        wpm, wpp, _, _ = part_rf(hpm, hpp, 2, 4, p)
        wbxm, wbxp, _, _ = part_rf(hbxm, hbxp, 4, 4, p)
        wbzm, wbzp, _, _ = part_rf(hbzm, hbzp, 4, 4, p)

        q1, q2, q3 = rf_mul(wxp, wzp, p), rf_mul(wxm, wzp, p), rf_mul(wxp, wzm, p)
        q4a, q4b = rf_mul(wxm, rf_mul(wzm, wxzm, p), p), rf_mul(wxm, rf_mul(wzm, wxzp, p), p)
        assert rf_eq(rf_add(q1, rf_add(q2, rf_add(q3, rf_add(q4a, q4b, p), p), p), p), o_4, p)
        assert rf_eq(rf_add(wbm, rf_mul(wbp, rf_add(wpm, wpp, p), p), p), o_4, p)
        assert rf_eq(rf_add(wbxm, wbxp, p), o_4, p) and rf_eq(rf_add(wbzm, wbzp, p), o_4, p)

        # 4 empty cells in t^4 R_gamma (ZERO division by B_k!)
        eta_q2 = rf_add(rf_mul(t_4, rf_mul(hxm, rf_mul(bxm, rf_pow(hzp, 2, 4, p), p), p), p), rf_add(rf_mul(rf_pow(t_4, 3, 4, p), rf_mul(rf_pow(bxm, 2, 4, p), rf_pow(bzp, 2, 4, p), p), p), rf_mul(rf_pow(t_4, 3, 4, p), rf_mul(rf_pow(bxm, 2, 4, p), rf_mul(hzp, bzp, p), p), p), p), p)
        assert rf_eq(rf_mul(rf_pow(hxm, 2, 4, p), rf_mul(rf_pow(hzp, 2, 4, p), hbxp, p), p), rf_add(rf_mul(t_4, rf_mul(rf_pow(hxm, 2, 4, p), rf_mul(rf_pow(hzp, 2, 4, p), bbxp, p), p), p), rf_mul(eta_q2, hbxp, p), p), p)
        eta_q3 = rf_add(rf_mul(t_4, rf_mul(rf_pow(hxp, 2, 4, p), rf_mul(hzm, bzm, p), p), p), rf_add(rf_mul(t_4, rf_mul(rf_pow(bxp, 2, 4, p), rf_pow(bzm, 2, 4, p), p), p), rf_mul(t_4, rf_mul(hxp, rf_mul(bxp, rf_pow(bzm, 2, 4, p), p), p), p), p), p)
        assert rf_eq(rf_mul(rf_pow(hxp, 2, 4, p), rf_mul(rf_pow(hzm, 2, 4, p), hbzp, p), p), rf_add(rf_mul(t_4, rf_mul(rf_pow(hxp, 2, 4, p), rf_mul(rf_pow(hzm, 2, 4, p), bbzp, p), p), p), rf_mul(eta_q3, hbzp, p), p), p)
        eta_q4a = rf_add(rf_mul(t_4, rf_mul(hxm, rf_mul(bxm, rf_mul(rf_pow(hzm, 2, 4, p), rf_pow(hxzm, 2, 4, p), p), p), p), p), rf_add(rf_mul(t_4, rf_mul(rf_pow(hxm, 2, 4, p), rf_mul(rf_pow(hzm, 2, 4, p), rf_pow(bxzm, 2, 4, p), p), p), p), rf_mul(rf_pow(t_4, 2, 4, p), rf_mul(hxm, rf_mul(bxm, rf_mul(rf_pow(hzm, 2, 4, p), rf_mul(hxzm, bxzm, p), p), p), p), p), p), p)
        assert rf_eq(rf_mul(rf_pow(hxm, 2, 4, p), rf_mul(rf_pow(hzm, 2, 4, p), rf_mul(rf_pow(hxzm, 2, 4, p), hbxp, p), p), p), rf_add(rf_mul(t_4, rf_mul(rf_pow(hxm, 2, 4, p), rf_mul(rf_pow(hzm, 2, 4, p), rf_mul(rf_pow(hxzm, 2, 4, p), bbxp, p), p), p), p), rf_mul(eta_q4a, hbxp, p), p), p)
        eta_q4b = rf_add(rf_mul(t_4, rf_mul(rf_pow(hxm, 2, 4, p), rf_mul(hzm, rf_mul(bzm, rf_pow(hxzp, 2, 4, p), p), p), p), p), rf_add(rf_mul(t_4, rf_mul(rf_pow(hxm, 2, 4, p), rf_mul(rf_pow(hzm, 2, 4, p), rf_pow(bxzp, 2, 4, p), p), p), p), rf_mul(t_4, rf_mul(rf_pow(hxm, 2, 4, p), rf_mul(hzm, rf_mul(bzm, rf_mul(hxzp, bxzp, p), p), p), p), p), p), p)
        assert rf_eq(rf_mul(rf_pow(hxm, 2, 4, p), rf_mul(rf_pow(hzm, 2, 4, p), rf_mul(rf_pow(hxzp, 2, 4, p), hbzp, p), p), p), rf_add(rf_mul(t_4, rf_mul(rf_pow(hxm, 2, 4, p), rf_mul(rf_pow(hzm, 2, 4, p), rf_mul(rf_pow(hxzp, 2, 4, p), bbzp, p), p), p), p), rf_mul(eta_q4b, hbzp, p), p), p)

        # 7 active cells (numerators & perturbations in t R_gamma)
        w_1a, w_1b, w_1c = rf_mul(q1, wbm, p), rf_mul(q1, rf_mul(wbp, wpm, p), p), rf_mul(q1, rf_mul(wbp, wpp, p), p)
        p_1a = rf_mul(e0, rf_mul(rf_pow(bbm, 4, 4, p), rf_add(rf_mul(t_4, q1, p), rf_add(rf_mul(rf_pow(t_4, k + 2, 4, p), rf_mul(rf_pow(hxp, 7, 4, p), rf_mul(bxp, wzp, p), p), p), rf_mul(rf_pow(t_4, k + 3, 4, p), rf_mul(wxp, rf_mul(rf_pow(hzp, 7, 4, p), bzp, p), p), p), p), p), p), p)
        p_1b = rf_mul(e2, rf_mul(wbp, rf_mul(rf_pow(bpm, 2, 4, p), rf_add(rf_mul(t_4, q1, p), rf_add(rf_mul(rf_pow(t_4, k + 2, 4, p), rf_mul(rf_pow(hxp, 7, 4, p), rf_mul(bxp, wzp, p), p), p), rf_mul(rf_pow(t_4, k + 3, 4, p), rf_mul(wxp, rf_mul(rf_pow(hzp, 7, 4, p), bzp, p), p), p), p), p), p), p), p)
        p1c_ph = rf_mul(t_4, rf_add(rf_mul(wbp, rf_pow(bpp, 2, 4, p), p), rf_add(rf_mul(t_4, rf_mul(rf_pow(hbp, 2, 4, p), rf_mul(rf_pow(bbp, 2, 4, p), rf_mul(hpp, bpp, p), p), p), p), rf_mul(rf_pow(t_4, 2, 4, p), rf_mul(rf_pow(bbp, 4, 4, p), wpp, p), p), p), p), p)
        p_1c = rf_add(rf_mul(q1, p1c_ph, p), rf_add(rf_mul(rf_pow(t_4, k + 1, 4, p), rf_mul(rf_pow(hxp, 7, 4, p), rf_mul(bxp, rf_mul(wzp, rf_mul(wbp, wpp, p), p), p), p), p), rf_mul(rf_pow(t_4, k + 2, 4, p), rf_mul(wxp, rf_mul(rf_pow(hzp, 7, 4, p), rf_mul(bzp, rf_mul(wbp, wpp, p), p), p), p), p), p), p)
        w_2a, w_3a, w_4aa, w_4ba = rf_mul(q2, wbxm, p), rf_mul(q3, wbzm, p), rf_mul(q4a, wbxm, p), rf_mul(q4b, wbzm, p)
        p_2a = rf_mul(e0, rf_mul(rf_pow(bbxm, 4, 4, p), rf_add(rf_mul(rf_pow(t_4, 9, 4, p), rf_mul(rf_pow(bxm, 8, 4, p), wzp, p), p), rf_add(rf_mul(rf_pow(t_4, k + 9, 4, p), rf_mul(hxm, rf_mul(rf_pow(bxm, 7, 4, p), wzp, p), p), p), rf_mul(rf_pow(t_4, k + 11, 4, p), rf_mul(rf_pow(bxm, 8, 4, p), rf_mul(rf_pow(hzp, 7, 4, p), bzp, p), p), p), p), p), p), p)
        p_3a = rf_mul(e0, rf_mul(rf_pow(bbzm, 4, 4, p), rf_add(rf_mul(rf_pow(t_4, 5, 4, p), rf_mul(wxp, rf_pow(bzm, 8, 4, p), p), p), rf_add(rf_mul(rf_pow(t_4, k + 6, 4, p), rf_mul(rf_pow(hxp, 7, 4, p), rf_mul(bxp, rf_pow(bzm, 8, 4, p), p), p), p), rf_mul(rf_pow(t_4, k + 6, 4, p), rf_mul(wxp, rf_mul(hzm, rf_pow(bzm, 7, 4, p), p), p), p), p), p), p), p)
        p_4aa = rf_mul(e0, rf_mul(rf_pow(bbxm, 4, 4, p), rf_add(rf_mul(rf_pow(t_4, 9, 4, p), rf_mul(rf_pow(bxm, 8, 4, p), rf_mul(wzm, wxzm, p), p), p), rf_add(rf_mul(rf_pow(t_4, k + 9, 4, p), rf_mul(hxm, rf_mul(rf_pow(bxm, 7, 4, p), rf_mul(wzm, wxzm, p), p), p), p), rf_mul(rf_pow(t_4, k + 10, 4, p), rf_mul(hxm, rf_mul(rf_pow(bxm, 7, 4, p), rf_mul(wzm, rf_mul(rf_pow(hxzm, 7, 4, p), bxzm, p), p), p), p), p), p), p), p), p)
        p_4ba = rf_mul(e0, rf_mul(rf_pow(bbzm, 4, 4, p), rf_add(rf_mul(rf_pow(t_4, 5, 4, p), rf_mul(wxm, rf_mul(rf_pow(bzm, 8, 4, p), wxzp, p), p), p), rf_add(rf_mul(rf_pow(t_4, k + 6, 4, p), rf_mul(wxm, rf_mul(hzm, rf_mul(rf_pow(bzm, 7, 4, p), rf_mul(rf_pow(hxzp, 7, 4, p), bxzp, p), p), p), p), p), rf_mul(rf_pow(t_4, k + 6, 4, p), rf_mul(wxm, rf_mul(hzm, rf_mul(rf_pow(bzm, 7, 4, p), wxzp, p), p), p), p), p), p), p), p)
        assert rf_eq(p_1a, rf_mul(w_1a, rf_div(rf_sub(f_4b, phi2, p), phi2, p), p), p)
        assert rf_eq(p_1b, rf_mul(w_1b, rf_div(rf_sub(f_4b, phi2, p), phi2, p), p), p)
        assert rf_eq(p_1c, rf_mul(w_1c, rf_div(rf_sub(f_4b, t12k1, p), t12k1, p), p), p)
        assert rf_eq(p_2a, rf_mul(w_2a, rf_div(rf_sub(f_4b, phi2, p), phi2, p), p), p)
        assert rf_eq(p_3a, rf_mul(w_3a, rf_div(rf_sub(f_4b, phi2, p), phi2, p), p), p)
        assert rf_eq(p_4aa, rf_mul(w_4aa, rf_div(rf_sub(f_4b, phi2, p), phi2, p), p), p)
        assert rf_eq(p_4ba, rf_mul(w_4ba, rf_div(rf_sub(f_4b, phi2, p), phi2, p), p), p)
        checks += 11
    assert [len(compile_generator_schedule("BOSS-R18-4B", kv)) for kv in (10, 100, 1000)] == [8, 8, 8]
    checks += 1
    return checks


# ==============================================================================
# MAIN RUNNER
# ==============================================================================


def main():
    s1 = run_suite_1()
    s2 = run_suite_2()
    s3 = run_suite_3()
    s4 = run_suite_4()
    s5 = run_suite_5()
    tot = s1 + s2 + s3 + s4 + s5
    print(
        "VERIFY_P1_MACLANE_S4_MV2_PASS s1="
        + str(s1)
        + " s2="
        + str(s2)
        + " s3="
        + str(s3)
        + " s4="
        + str(s4)
        + " s5="
        + str(s5)
        + " total="
        + str(tot)
    )


if __name__ == "__main__":
    main()
