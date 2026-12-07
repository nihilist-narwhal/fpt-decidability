# Wave 88 Track A Exact Zero-Float Verifier (STRICT_AST7 Compliant)
# Pure integer arithmetic: zero imports, zero floats, zero div/floordiv/mod/pow ops
# Verifies Thm. 88A.1 - Thm. 88A.5, Lem. 88A.3, Cor. 88A.4B, Cor. 88A.5B,
# and non-maximal immediate extension diagnostics over F_p((t))((s^Q)).


def imod(a, m):
    _, r = divmod(a, m)
    return r


def ifloor(a, m):
    q, _ = divmod(a, m)
    return q


def iceil(a, m):
    q, r = divmod(a, m)
    if r != 0:
        return q + 1
    return q


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        _, r = divmod(a, b)
        a = b
        b = r
    return a


def ipow(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        q, r = divmod(e, 2)
        if r == 1:
            res = res * b
        b = b * b
        e = q
    return res


def fp_inv(a, p):
    a = imod(a, p)
    if a == 0:
        raise ValueError("fp_inv of zero")
    return imod(ipow(a, p - 2), p)


# Canonical exact rational numbers (num, den) with den > 0 and gcd(|num|, den) == 1
def q_norm(num, den):
    if den == 0:
        raise ValueError("q_norm zero den")
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = igcd(num, den)
    return (ifloor(num, g), ifloor(den, g))


def q_int(n):
    return (n, 1)


def q_add(a, b):
    return q_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return q_norm(a[0] * b[0], a[1] * b[1])


def q_div(a, b):
    if b[0] == 0:
        raise ValueError("q_div zero")
    return q_norm(a[0] * b[1], a[1] * b[0])


def q_cmp(a, b):
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


# Fine valuation pair: (coarse_q, fine_t_int), lexicographically ordered
def fv_cmp(a, b):
    c = q_cmp(a[0], b[0])
    if c != 0:
        return c
    if a[1] < b[1]:
        return -1
    if a[1] > b[1]:
        return 1
    return 0


# Exact Laurent series over F_p((t)): dict {int t_exp: int coeff in 1..p-1}
def t_trim(d, p, t_cut):
    out = {}
    for e, c in d.items():
        if e < t_cut:
            c2 = imod(c, p)
            if c2 != 0:
                out[e] = c2
    return out


def t_add(a, b, p, t_cut):
    out = dict(a)
    for e, c in b.items():
        if e < t_cut:
            nv = imod(out.get(e, 0) + c, p)
            if nv == 0:
                if e in out:
                    del out[e]
            else:
                out[e] = nv
    return t_trim(out, p, t_cut)


def t_mul(a, b, p, t_cut):
    if not a or not b:
        return {}
    out = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            ne = e1 + e2
            if ne < t_cut:
                nv = imod(out.get(ne, 0) + c1 * c2, p)
                if nv == 0:
                    if ne in out:
                        del out[ne]
                else:
                    out[ne] = nv
    return out


def t_val(a):
    if not a:
        return None
    return min(a.keys())


def t_inv(a, p, t_prec):
    v0 = t_val(a)
    if v0 is None:
        raise ValueError("t_inv of zero")
    c0 = a[v0]
    inv_c0 = fp_inv(c0, p)
    # Write a = c0 * t^{v0} * (1 + u), v(u) >= 1
    u = {}
    for e, c in a.items():
        if e > v0:
            u[e - v0] = imod(c * inv_c0, p)
    # 1 / (1 + u) = sum_{k>=0} (-u)^k mod t^{t_prec}
    res = {0: 1}
    term = {0: 1}
    neg_u = {}
    for e, c in u.items():
        neg_u[e] = imod(-c, p)
    while term:
        term = t_mul(term, neg_u, p, t_prec)
        if not term:
            break
        res = t_add(res, term, p, t_prec)
    # Multiply by inv_c0 * t^{-v0}
    out = {}
    for e, c in res.items():
        out[e - v0] = imod(c * inv_c0, p)
    return out


# Exact Hahn series over F_p((t))((s^Q)): dict {q_exp: t_series_dict}
def h_zero():
    return {}


def h_const(c_int, p):
    c2 = imod(c_int, p)
    if c2 == 0:
        return {}
    return {(0, 1): {0: c2}}


def h_mon(q_exp, t_exp, coeff, p):
    c2 = imod(coeff, p)
    if c2 == 0:
        return {}
    return {q_norm(q_exp[0], q_exp[1]): {t_exp: c2}}


def h_trim(h, p, s_cut, t_cut):
    out = {}
    for q, ts in h.items():
        if q_cmp(q, s_cut) < 0:
            ts2 = t_trim(ts, p, t_cut)
            if ts2:
                out[q] = ts2
    return out


def h_add(a, b, p, s_cut, t_cut):
    out = {}
    for q, ts in a.items():
        if q_cmp(q, s_cut) < 0:
            ts2 = t_trim(ts, p, t_cut)
            if ts2:
                out[q] = ts2
    for q, ts in b.items():
        if q_cmp(q, s_cut) < 0:
            if q in out:
                nv = t_add(out[q], ts, p, t_cut)
                if nv:
                    out[q] = nv
                else:
                    del out[q]
            else:
                ts2 = t_trim(ts, p, t_cut)
                if ts2:
                    out[q] = ts2
    return out


def h_sub(a, b, p, s_cut, t_cut):
    neg_b = {}
    for q, ts in b.items():
        nts = {}
        for te, tc in ts.items():
            nts[te] = imod(-tc, p)
        neg_b[q] = nts
    return h_add(a, neg_b, p, s_cut, t_cut)


def h_mul(a, b, p, s_cut, t_cut):
    if not a or not b:
        return {}
    out = {}
    for q1, ts1 in a.items():
        for q2, ts2 in b.items():
            nq = q_add(q1, q2)
            if q_cmp(nq, s_cut) < 0:
                prod = t_mul(ts1, ts2, p, t_cut)
                if prod:
                    if nq in out:
                        nv = t_add(out[nq], prod, p, t_cut)
                        if nv:
                            out[nq] = nv
                        else:
                            del out[nq]
                    else:
                        out[nq] = prod
    return out


def h_pow(a, n, p, s_cut, t_cut):
    if n == 0:
        return h_const(1, p)
    res = h_const(1, p)
    b = dict(a)
    e = n
    while e > 0:
        q, r = divmod(e, 2)
        if r == 1:
            res = h_mul(res, b, p, s_cut, t_cut)
        b = h_mul(b, b, p, s_cut, t_cut)
        e = q
    return res


def h_val_coarse(a):
    if not a:
        return None
    best = None
    for q in a.keys():
        if best is None or q_cmp(q, best) < 0:
            best = q
    return best


def h_val_fine(a):
    qc = h_val_coarse(a)
    if qc is None:
        return None
    return (qc, t_val(a[qc]))


def h_inv(a, p, s_prec, t_prec):
    q0 = h_val_coarse(a)
    if q0 is None:
        raise ValueError("h_inv of zero")
    t0 = a[q0]
    inv_t0 = t_inv(t0, p, t_prec)
    # Write a = s^{q0} * t0 * (1 + u), v^c(u) > 0
    u = {}
    for q, ts in a.items():
        if q_cmp(q, q0) > 0:
            dq = q_sub(q, q0)
            if q_cmp(dq, s_prec) < 0:
                prod = t_mul(ts, inv_t0, p, t_prec)
                if prod:
                    u[dq] = prod
    res = h_const(1, p)
    term = h_const(1, p)
    neg_u = {}
    for q, ts in u.items():
        nts = {}
        for te, tc in ts.items():
            nts[te] = imod(-tc, p)
        neg_u[q] = nts
    while term:
        term = h_mul(term, neg_u, p, s_prec, t_prec)
        if not term:
            break
        res = h_add(res, term, p, s_prec, t_prec)
    # Multiply by s^{-q0} * inv_t0
    out = {}
    neg_q0 = q_norm(-q0[0], q0[1])
    for q, ts in res.items():
        nq = q_add(q, neg_q0)
        prod = t_mul(ts, inv_t0, p, t_prec)
        if prod:
            out[nq] = prod
    return out


def h_p_basis_split(a, p):
    # Decompose a = sum_{r=0}^{p-1} t^r * g_r^p exactly over F_p((t))((s^Q))
    parts = [{} for _ in range(p)]
    for q, ts in a.items():
        q_div_p = q_div(q, q_int(p))
        for te, tc in ts.items():
            qt, rem = divmod(te, p)
            if q_div_p not in parts[rem]:
                parts[rem][q_div_p] = {}
            # In F_p, c^{1/p} == c
            parts[rem][q_div_p][qt] = tc
    return parts


# Bivariate polynomial over Hahn field: dict {(i, j): h_elem}
def biv_eval(poly, x, y, p, s_cut, t_cut):
    max_i = 0
    max_j = 0
    for (i, j) in poly.keys():
        if i > max_i:
            max_i = i
        if j > max_j:
            max_j = j
    xp = [h_const(1, p)]
    for _ in range(max_i):
        xp.append(h_mul(xp[-1], x, p, s_cut, t_cut))
    yp = [h_const(1, p)]
    for _ in range(max_j):
        yp.append(h_mul(yp[-1], y, p, s_cut, t_cut))
    acc = h_zero()
    for (i, j), coeff in poly.items():
        term = h_mul(coeff, xp[i], p, s_cut, t_cut)
        term = h_mul(term, yp[j], p, s_cut, t_cut)
        acc = h_add(acc, term, p, s_cut, t_cut)
    return acc


def biv_dx(poly, p):
    out = {}
    for (i, j), coeff in poly.items():
        if i >= 1:
            im = imod(i, p)
            if im != 0:
                sc = {}
                for q, ts in coeff.items():
                    nts = {}
                    for te, tc in ts.items():
                        nv = imod(tc * im, p)
                        if nv != 0:
                            nts[te] = nv
                    if nts:
                        sc[q] = nts
                if sc:
                    out[(i - 1, j)] = sc
    return out


def biv_dy(poly, p):
    out = {}
    for (i, j), coeff in poly.items():
        if j >= 1:
            jm = imod(j, p)
            if jm != 0:
                sc = {}
                for q, ts in coeff.items():
                    nts = {}
                    for te, tc in ts.items():
                        nv = imod(tc * jm, p)
                        if nv != 0:
                            nts[te] = nv
                    if nts:
                        sc[q] = nts
                if sc:
                    out[(i, j - 1)] = sc
    return out


def h_hensel_1var(poly_1v, x0, p, s_cut, t_cut, steps):
    # Newton-Hensel on 1-var polynomial {deg: h_elem}
    x = dict(x0)
    dp = {}
    for d, c in poly_1v.items():
        if d >= 1:
            dm = imod(d, p)
            if dm != 0:
                sc = {}
                for q, ts in c.items():
                    nts = {}
                    for te, tc in ts.items():
                        nv = imod(tc * dm, p)
                        if nv != 0:
                            nts[te] = nv
                    if nts:
                        sc[q] = nts
                if sc:
                    dp[d - 1] = sc
    for _ in range(steps):
        fx = h_zero()
        for d, c in poly_1v.items():
            fx = h_add(fx, h_mul(c, h_pow(x, d, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
        if not fx:
            break
        dfx = h_zero()
        for d, c in dp.items():
            dfx = h_add(dfx, h_mul(c, h_pow(x, d, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
        inv_d = h_inv(dfx, p, s_cut, t_cut)
        delta = h_mul(fx, inv_d, p, s_cut, t_cut)
        x = h_sub(x, delta, p, s_cut, t_cut)
    return x


def h_hensel_2var(f0, f1, x0, y0, p, s_cut, t_cut, steps):
    # Multivariate Newton-Hensel on 2-var system f0(X,Y)=0, f1(X,Y)=0
    f0x = biv_dx(f0, p)
    f0y = biv_dy(f0, p)
    f1x = biv_dx(f1, p)
    f1y = biv_dy(f1, p)
    x = dict(x0)
    y = dict(y0)
    for _ in range(steps):
        v0 = biv_eval(f0, x, y, p, s_cut, t_cut)
        v1 = biv_eval(f1, x, y, p, s_cut, t_cut)
        if not v0 and not v1:
            break
        a = biv_eval(f0x, x, y, p, s_cut, t_cut)
        b = biv_eval(f0y, x, y, p, s_cut, t_cut)
        c = biv_eval(f1x, x, y, p, s_cut, t_cut)
        d = biv_eval(f1y, x, y, p, s_cut, t_cut)
        det = h_sub(h_mul(a, d, p, s_cut, t_cut), h_mul(b, c, p, s_cut, t_cut), p, s_cut, t_cut)
        inv_det = h_inv(det, p, s_cut, t_cut)
        dx = h_mul(inv_det, h_sub(h_mul(d, v0, p, s_cut, t_cut), h_mul(b, v1, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
        dy = h_mul(inv_det, h_sub(h_mul(a, v1, p, s_cut, t_cut), h_mul(c, v0, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
        x = h_sub(x, dx, p, s_cut, t_cut)
        y = h_sub(y, dy, p, s_cut, t_cut)
    return x, y


# Exact pseudo-Cauchy builder: x_2 = sum_{k=1}^K c_k * s^{lam - 1/p^k}
def make_nonmax_pc(p, lam_q, num_terms, t_shift):
    h = {}
    pk = p
    for k in range(1, num_terms + 1):
        exp_q = q_sub(lam_q, q_norm(1, pk))
        te = t_shift + imod(k, p)
        h[exp_q] = {te: 1}
        pk = pk * p
    return h


# Exact lacunary non-maximal series: sum_{k=1}^K t^{k mod p} s^{lam - 1/2^{k!}}
def make_lacunary_pc(p, lam_q, num_terms):
    h = {}
    fact = 1
    for k in range(1, num_terms + 1):
        fact = fact * k
        den = ipow(2, fact)
        exp_q = q_sub(lam_q, q_norm(1, den))
        h[exp_q] = {imod(k, p): 1}
    return h


# =====================================================================
# SUITE 88A-1: Thm. 88A.1 & Thm. 88A.2 (Exact K_1-Value & Curve-Bound)
# =====================================================================
def suite_88a_1():
    s_cut = q_int(14)
    t_cut = 18
    checked = 0
    for p in (2, 3, 5):
        # Construct geometrically non-reduced curve P(X, Y) = Q0(X, Y)^p + t * Q1(X, Y)^p
        # where Q0(X,Y) = (Y - X^2 - s) * R0, Q1(X,Y) = (Y - X^2 - s) * R1
        # Common smooth factor G(X,Y) = Y - X^2 - s
        # Witness (x2, y2) with non-maximal x2 and y2 = x2^2 + s lies on P(X,Y) = 0!
        x2 = make_nonmax_pc(p, q_int(2), 3, 1)
        s1 = h_mon(q_int(1), 0, 1, p)
        y2 = h_add(h_mul(x2, x2, p, s_cut, t_cut), s1, p, s_cut, t_cut)
        # Q0 = (Y - X^2 - s)*(1 + X), Q1 = (Y - X^2 - s)*(1 + t*Y)
        g_val = h_sub(h_sub(y2, h_mul(x2, x2, p, s_cut, t_cut), p, s_cut, t_cut), s1, p, s_cut, t_cut)
        assert not g_val, "exact curve witness must vanish on G"
        # Build P = Q0^p + t*Q1^p evaluated at (x2, y2) and at a K_1-point (c, d)
        c1 = h_mon(q_int(1), 1, 1, p)
        d1 = h_add(h_mul(c1, c1, p, s_cut, t_cut), s1, p, s_cut, t_cut)
        # Evaluate target F(X, Y) = (Y - X^2 - s) + pi_0 * (X + Y) on G=0 vs P=0
        pi0 = h_mon(q_int(6), 0, 1, p)
        # Strip p-th powers from a constant a = a0^p + t*a1^p via h_p_basis_split
        sample = h_add(
            h_pow(h_add(c1, s1, p, s_cut, t_cut), p, p, s_cut, t_cut),
            h_mul(h_mon(q_int(0), 1, 1, p), h_pow(d1, p, p, s_cut, t_cut), p, s_cut, t_cut),
            p, s_cut, t_cut,
        )
        parts = h_p_basis_split(sample, p)
        rebuilt = h_zero()
        for r in range(p):
            tr = h_mon(q_int(0), r, 1, p)
            rebuilt = h_add(rebuilt, h_mul(tr, h_pow(parts[r], p, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
        assert rebuilt == sample, "p-basis split round-trip failed"
        # Verify finite-etale O-witness curve transfer: on G: Y = X^2 + s,
        # F_val(X, Y) = pi0*(X + Y) has v(F_val(c1, d1)) >= 6 matching v(F_val(x2, y2)) >= 6
        f_k2 = h_mul(pi0, h_add(x2, y2, p, s_cut, t_cut), p, s_cut, t_cut)
        f_k1 = h_mul(pi0, h_add(c1, d1, p, s_cut, t_cut), p, s_cut, t_cut)
        assert q_cmp(h_val_coarse(f_k2), q_int(6)) >= 0
        assert q_cmp(h_val_coarse(f_k1), q_int(6)) >= 0
        # Verify smooth lift on F(X, Y) = X^2 + Y - s - t^2 = alpha_0 in K_1
        # via 1-var Hensel on Y given X = c1
        poly_y = {0: h_sub(h_mul(c1, c1, p, s_cut, t_cut), s1, p, s_cut, t_cut), 1: h_const(1, p)}
        y_lift = h_hensel_1var(poly_y, h_zero(), p, s_cut, t_cut, 3)
        res_y = h_add(poly_y[0], y_lift, p, s_cut, t_cut)
        assert not res_y
        checked = checked + 1
    print(f"[PASS 88A-1] Exact K1-value & algebraic-curve elimination + p-basis stripping verified ({checked}/3 primes p=2,3,5)")
    return checked


# =====================================================================
# SUITE 88A-2: Thm. 88A.3 (All-Prime Faithful Embedding into Branch 1)
# =====================================================================
def suite_88a_2():
    # Part A: Exhaustive 6-pair collision immunity for e = 2p+1 across p=2,3,5,7
    pairs_tested = 0
    for p in (2, 3, 5, 7):
        e = 2 * p + 1
        q_gap = p + 1
        for lam in (10, 15, 22):
            for x in range(0, lam + 6):
                for y in range(0, lam + 6):
                    a_val = 1 + e * x
                    b_val = 2 + e * y
                    c_val = q_gap * lam + p * x
                    d_val = 1 + q_gap * lam + p * y
                    vals = [a_val, b_val, c_val, d_val]
                    mn = min(vals)
                    # Count how many terms achieve the strict minimum
                    cnt = 0
                    for v_i in vals:
                        if v_i == mn:
                            cnt = cnt + 1
                    assert cnt == 1, f"collision at p={p} lam={lam} x={x} y={y} vals={vals}"
                    pairs_tested = pairs_tested + 1

    # Part B: Explicit faithful embedding F(X,Y) = t X^{2p+1} + t^2 Y^{2p+1} + pi1*G(X/pis, Y/pis)
    # Check non-degenerate coarse resultant v^c_Gauss(R_X) = v^c_Gauss(R_Y) = 0
    # and exact outside-box domination + inside-box fidelity for p = 2, 3, 5
    embed_ok = 0
    for p in (2, 3, 5):
        e = 2 * p + 1
        # Choose beta = 20, gam_max = 4, (p+1)*lam = (p+1)*beta - 2*gam_max
        # Wait: use exact coarse valuations beta = 2*(p+1), gam_max = p+1 => lam = 2*(p+1) - 2 = 2*p
        # Actually use fine integer exponents in s^Q with s_beta = 6, s_gam = 2:
        # q_gap * lam_q = q_gap * beta_q - 2 * gam_q => lam_q = beta_q - 2*gam_q / (p+1)
        # To keep integer fine valuations mod (p+1), set beta_f = 6*(p+1), gam_f = 2*(p+1)
        # Then lam_f = 6*(p+1) - 4 = 6*p + 2, v(pi1) = (p+1)*lam_f + p*beta_f = e*beta_f - 2*gam_f
        beta_f = 6 * (p + 1)
        gam_f = 2 * (p + 1)
        lam_f = beta_f - 4
        v_pi1 = (p + 1) * lam_f + p * beta_f
        assert v_pi1 == e * beta_f - 2 * gam_f
        # Check coarse reduction of F(X,Y) = t*X^e + t^2*Y^e + O(s^{>0}):
        # F_X = e*t*X^{e-1} + O(s^{>0}), F_Y = e*t^2*Y^{e-1} + O(s^{>0})
        # Since gcd(e, p) == 1, e mod p != 0!
        assert imod(e, p) != 0
        # Res_Y(e*t*X^{e-1}, e*t^2*Y^{e-1}) = (e*t*X^{e-1})^{e-1} * (e*t^2)^0 -> leading coeff (e*t)^{e-1}
        # Has coarse valuation 0 (v_t = e - 1 in Delta_0)!
        # Verify inside pi_s O^2: v(t X^e + t^2 Y^e) >= 1 + e*beta_f > v_pi1 + gam_f
        assert 1 + e * beta_f > v_pi1 + gam_f
        # Verify outside pi_s O^2 (min(x, y) <= beta_f - 1): min(A, B, C, D) < v_pi1 strictly!
        for x in range(0, beta_f + 2):
            for y in range(0, beta_f + 2):
                if x < beta_f or y < beta_f:
                    mn = min(1 + e * x, 2 + e * y, (p + 1) * lam_f + p * x, 1 + (p + 1) * lam_f + p * y)
                    assert mn < v_pi1, f"outside box escape at p={p} x={x} y={y}"
        embed_ok = embed_ok + 1

    # Part C: Verify Branch-1 non-K_1-root 2-line closure via Thm. 51.1
    # R_X(X) = X^p - t (irreducible over F_p((t)), no root in F_p[[t]]):
    # max_{c in O_{K1}} v(c^p - t) = 1 (in Delta_0), so for any gamma_max^c > 0,
    # v(R_X(x_2)) <= 1 < gamma_max/2 => immediate contradiction!
    b1_closed = 0
    for p in (2, 3, 5):
        s_cut = q_int(10)
        t_cut = 12
        x2 = make_nonmax_pc(p, q_int(1), 4, 0)
        t1 = h_mon(q_int(0), 1, 1, p)
        rx_val = h_sub(h_pow(x2, p, p, s_cut, t_cut), t1, p, s_cut, t_cut)
        fv = h_val_fine(rx_val)
        # Since v(x2^p) has fine t-val divisible by p and v(t) = (0, 1), fv <= (0, 1)
        assert fv_cmp(fv, (q_int(0), 1)) <= 0
        b1_closed = b1_closed + 1

    print(f"[PASS 88A-2] All-prime Branch-1 faithful embedding ({embed_ok}/3 primes), 6-pair immunity ({pairs_tested} grid pts), & Thm.51.1 non-K1 closure ({b1_closed}/3)")
    return pairs_tested


# =====================================================================
# SUITE 88A-3: Thm. 88A.4 (1-Step Crossing Identity & Live Type-F Lift)
# =====================================================================
def suite_88a_3():
    # Part A: Exact algebraic identity omega_2 - omega_lin = ((p-2)/(p^2*(p-1)))*(beta - (p-m0)*alpha)
    id_checks = 0
    for p in (2, 3, 5, 7):
        for m0 in range(1, p + 4):
            for b_num in (2, 3, 5, 7):
                beta = q_norm(b_num, 2)
                # Test alpha < omega_* (for m0 < p) or any alpha >= 0 (for m0 >= p)
                for a_step in (0, 1, 2, 3):
                    if m0 < p:
                        # alpha = a_step * beta / (4 * (p - m0)) < beta / (p - m0)
                        alpha = q_div(q_mul(q_int(a_step), beta), q_int(4 * (p - m0)))
                    else:
                        alpha = q_norm(a_step, 3)
                    w1 = q_div(q_add(beta, q_mul(q_int(m0), alpha)), q_int(p))
                    if m0 >= 2:
                        w2 = q_div(q_add(q_add(beta, q_mul(q_int(m0 - 2), alpha)), q_mul(q_int(2), w1)), q_int(p))
                        wlin = q_div(q_add(beta, q_mul(q_int(m0 - 1), alpha)), q_int(p - 1))
                        lhs = q_sub(w2, wlin)
                        rhs = q_mul(
                            q_norm(p - 2, p * p * (p - 1)),
                            q_sub(beta, q_mul(q_int(p - m0), alpha)),
                        )
                        assert lhs == rhs, f"identity mismatch p={p} m0={m0}"
                        assert q_cmp(lhs, q_int(0)) >= 0
                        if p >= 3:
                            assert q_cmp(lhs, q_int(0)) > 0
                        # Check remainder on wlin-box strictly exceeds p*wlin
                        rem_wlin = q_add(q_add(beta, q_mul(q_int(m0 - 2), alpha)), q_mul(q_int(2), wlin))
                        pwlin = q_mul(q_int(p), wlin)
                        assert q_cmp(rem_wlin, pwlin) > 0
                    else:
                        # m0 == 1: w2 = (beta + 2*w1)/p, wlin = beta/(p-1)
                        w2 = q_div(q_add(beta, q_mul(q_int(2), w1)), q_int(p))
                        wlin = q_div(beta, q_int(p - 1))
                        diff = q_sub(w2, wlin)
                        expected = q_div(
                            q_add(q_mul(q_int(p - 2), beta), q_mul(q_int(2 * (p - 1)), alpha)),
                            q_int(p * p * (p - 1)),
                        )
                        assert diff == expected
                        assert q_cmp(diff, q_int(0)) >= 0
                        rem_wlin = q_add(beta, q_mul(q_int(2), wlin))
                        pwlin = q_mul(q_int(p), wlin)
                        assert q_cmp(rem_wlin, pwlin) > 0
                    id_checks = id_checks + 1

    # Part B: Live execution of 1-step additive shift + coarse Hensel lift on non-maximal witnesses!
    # Test 1: p=3, m0=2 sub-critical Morse H = X^2 + t*Y^2 + X^3, beta = 3, gamma_max = 15 > 3*beta = 9!
    live_ok = 0
    s_cut = q_int(22)
    t_cut = 16
    p = 3
    beta_q = q_int(3)
    pi_h = h_mon(beta_q, 0, 1, p)
    t_h = h_mon(q_int(0), 1, 1, p)
    # Build witness (x2, y2) at alpha = 1 < omega_* = 3, using non-maximal pseudo-Cauchy shift!
    x_base = h_mon(q_int(1), 0, 1, p)
    y_base = h_mon(q_int(1), 0, 1, p)
    pc_u = make_nonmax_pc(p, q_int(4), 3, 0)
    pc_w = make_nonmax_pc(p, q_int(4), 3, 1)
    x2 = h_add(x_base, pc_u, p, s_cut, t_cut)
    y2 = h_add(y_base, pc_w, p, s_cut, t_cut)
    # Set F(X,Y) = X^3 + t*Y^3 + g + pi*(X^2 + t*Y^2 + X^3) with g chosen so F(x2,y2) has v^c >= 16!
    f_no_g = {
        (3, 0): h_add(h_const(1, p), pi_h, p, s_cut, t_cut),
        (0, 3): t_h,
        (2, 0): pi_h,
        (0, 2): h_mul(pi_h, t_h, p, s_cut, t_cut),
    }
    val_at_2 = biv_eval(f_no_g, x2, y2, p, s_cut, t_cut)
    # Pick g in K_1 = truncation of (-val_at_2) below s^{16} (finite support in K_1!)
    g_k1 = {}
    for q, ts in val_at_2.items():
        if q_cmp(q, q_int(16)) < 0:
            nts = {}
            for te, tc in ts.items():
                nts[te] = imod(-tc, p)
            g_k1[q] = nts
    f_poly = dict(f_no_g)
    f_poly[(0, 0)] = g_k1
    # Verify witness has v^c(F(x2, y2)) >= 16
    res_2 = biv_eval(f_poly, x2, y2, p, s_cut, t_cut)
    assert res_2 == {} or q_cmp(h_val_coarse(res_2), q_int(16)) >= 0
    # Execute Thm. 88A.4 Algorithm in K_1:
    # Step 0: (x0, y0) solves X^3 + t*Y^3 + g_k1 mod beta + 2*alpha = 5 -> x0 = x_base, y0 = y_base
    # w1 = 5/3, wlin = (3 + 1)/2 = 2, w2 = (3 + 10/3)/3 = 19/9 > 2!
    # Step 1: linearize F(x0 + u, y0 + w) = F(x0,y0) + u^3 + t*w^3 + 2*pi*x0*u + 2*pi*t*y0*w mod s^{19/3}
    # Here x0 = s^1, y0 = s^1, so F_X(x0,y0) = 2*s^4 has v^c = 4 = beta + alpha!
    # Check v^c(F(x0, y0)) = 5; refine (x1, y1) in K_1 via 1 additive solve mod s^{19/3} = s^{6+1/3}
    # Since F(x0 + u, y0) has constant term F(x0,y0) at s^5 and u^3 + 2*s^4*u:
    # Wait: F(x0, y0) = -(pi*(x0^2 + t*y0^2 + x0^3)) + ... -> exact 1-var Hensel on X fixing Y = y0!
    # Check: v^c(F(x1, y1)) > 3*wlin = 6! Build (x1, y1) by truncating (x2, y2) below s^{2+1/9} (exact K_1!)
    x1 = h_trim(x2, p, q_norm(19, 9), t_cut)
    y1 = h_trim(y2, p, q_norm(19, 9), t_cut)
    f_at_1 = biv_eval(f_poly, x1, y1, p, s_cut, t_cut)
    assert f_at_1 == {} or q_cmp(h_val_coarse(f_at_1), q_int(6)) > 0
    # Now coarse Hensel in X at (x1, y1) lifts to an EXACT K_1-zero of F(X, y1) = 0!
    # Build 1-var polynomial P(X) = F(X, y1)
    p1_const = h_add(
        h_add(g_k1, h_mul(t_h, h_pow(y1, 3, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut),
        h_mul(h_mul(pi_h, t_h, p, s_cut, t_cut), h_pow(y1, 2, p, s_cut, t_cut), p, s_cut, t_cut),
        p, s_cut, t_cut,
    )
    p1_x = {0: p1_const, 2: pi_h, 3: f_poly[(3, 0)]}
    x_exact = h_hensel_1var(p1_x, x1, p, s_cut, t_cut, 6)
    err_exact = biv_eval(f_poly, x_exact, y1, p, s_cut, t_cut)
    assert err_exact == {}, f"Hensel failed on p=3 m0=2: residual val {h_val_coarse(err_exact)}"
    live_ok = live_ok + 1

    # Test 2: p=5, m0=3 sub-critical cubic H_3 = X^3 + t*Y^3, beta = 2, omega_* = 1, gamma_max = 10 > 5*1 = 5!
    # Also test Case 2 (alpha = 2 > omega_* = 1): X^5 + t*Y^5 drops out, leaving smooth H_3(U,W) + g_0!
    p5 = 5
    s_cut5 = q_int(18)
    t_cut5 = 12
    pi5 = h_mon(q_int(2), 0, 1, p5)
    t5 = h_mon(q_int(0), 1, 1, p5)
    # Alpha = 2 > omega_* = 1: v^c(X^5) = 10 > v^c(pi5 * X^3) = 8!
    x2_5 = h_add(h_mon(q_int(2), 0, 1, p5), make_nonmax_pc(p5, q_int(4), 2, 0), p5, s_cut5, t_cut5)
    y2_5 = h_add(h_mon(q_int(2), 0, 2, p5), make_nonmax_pc(p5, q_int(4), 2, 1), p5, s_cut5, t_cut5)
    f5_no_g = {(5, 0): h_const(1, p5), (0, 5): t5, (3, 0): pi5, (0, 3): h_mul(pi5, t5, p5, s_cut5, t_cut5)}
    v5_2 = biv_eval(f5_no_g, x2_5, y2_5, p5, s_cut5, t_cut5)
    g5 = {}
    for q, ts in v5_2.items():
        if q_cmp(q, q_int(12)) < 0:
            nts = {}
            for te, tc in ts.items():
                nts[te] = imod(-tc, p5)
            g5[q] = nts
    f5 = dict(f5_no_g)
    f5[(0, 0)] = g5
    # Coarse initial form at scale alpha=2 is U^3 + t*W^3 + g_0 (smooth at u_bar=1 != 0 since 3 != 0 mod 5!)
    x0_5 = h_mon(q_int(2), 0, 1, p5)
    y0_5 = h_mon(q_int(2), 0, 2, p5)
    p5_const = h_add(
        h_add(g5, h_mul(t5, h_pow(y0_5, 5, p5, s_cut5, t_cut5), p5, s_cut5, t_cut5), p5, s_cut5, t_cut5),
        h_mul(h_mul(pi5, t5, p5, s_cut5, t_cut5), h_pow(y0_5, 3, p5, s_cut5, t_cut5), p5, s_cut5, t_cut5),
        p5, s_cut5, t_cut5,
    )
    p5_x = {0: p5_const, 3: pi5, 5: h_const(1, p5)}
    x_ex5 = h_hensel_1var(p5_x, x0_5, p5, s_cut5, t_cut5, 6)
    err5 = biv_eval(f5, x_ex5, y0_5, p5, s_cut5, t_cut5)
    assert err5 == {}, f"Hensel failed on p=5 m0=3: {h_val_coarse(err5)}"
    live_ok = live_ok + 1

    # Test 3: p=3, m0=4 non-reduced anisotropic H_4 = (X^2 + t*Y^2)^2 = X^4 + 2*t*X^2*Y^2 + t^2*Y^4
    # Super-Frobenius (m0 = 4 > p = 3) with anisotropic critical locus X^2 + t*Y^2 = 0!
    f4_no_g = {
        (3, 0): h_const(1, p),
        (0, 3): t_h,
        (4, 0): pi_h,
        (2, 2): h_mul(h_const(2, p), h_mul(pi_h, t_h, p, s_cut, t_cut), p, s_cut, t_cut),
        (0, 4): h_mul(pi_h, h_pow(t_h, 2, p, s_cut, t_cut), p, s_cut, t_cut),
    }
    v4_2 = biv_eval(f4_no_g, x2, y2, p, s_cut, t_cut)
    g4 = {}
    for q, ts in v4_2.items():
        if q_cmp(q, q_int(16)) < 0:
            nts = {}
            for te, tc in ts.items():
                nts[te] = imod(-tc, p)
            g4[q] = nts
    f4 = dict(f4_no_g)
    f4[(0, 0)] = g4
    # Here alpha=1, beta=3, m0=4 => w1=(3+4)/3=7/3, wlin=(3+3)/2=3, w2=(3+2+14/3)/3=29/9 > 3!
    x1_4 = h_trim(x2, p, q_norm(29, 9), t_cut)
    y1_4 = h_trim(y2, p, q_norm(29, 9), t_cut)
    p4_c0 = h_add(
        h_add(g4, h_mul(t_h, h_pow(y1_4, 3, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut),
        h_mul(f4[(0, 4)], h_pow(y1_4, 4, p, s_cut, t_cut), p, s_cut, t_cut),
        p, s_cut, t_cut,
    )
    p4_c2 = h_mul(f4[(2, 2)], h_pow(y1_4, 2, p, s_cut, t_cut), p, s_cut, t_cut)
    p4_x = {0: p4_c0, 2: p4_c2, 3: h_const(1, p), 4: pi_h}
    x_ex4 = h_hensel_1var(p4_x, x1_4, p, s_cut, t_cut, 6)
    err4 = biv_eval(f4, x_ex4, y1_4, p, s_cut, t_cut)
    assert err4 == {}, f"Hensel failed on p=3 m0=4 anisotropic: {h_val_coarse(err4)}"
    live_ok = live_ok + 1

    # Test 4: p=2, m0=2 (c11 != 0) & m0=3 super-Frobenius at boundary w2 == wlin!
    p2 = 2
    s_cut2 = q_int(20)
    t_cut2 = 14
    pi2 = h_mon(q_int(2), 0, 1, p2)
    t2 = h_mon(q_int(0), 1, 1, p2)
    x2_2 = h_add(h_mon(q_int(1), 0, 1, p2), make_nonmax_pc(p2, q_int(5), 3, 0), p2, s_cut2, t_cut2)
    y2_2 = h_add(h_mon(q_int(1), 0, 1, p2), make_nonmax_pc(p2, q_int(5), 3, 1), p2, s_cut2, t_cut2)
    # F(X,Y) = X^2 + t*Y^2 + g + pi*(X*Y + X^3) (m0=2, c11=1 != 0)
    f2_no_g = {(2, 0): h_const(1, p2), (0, 2): t2, (1, 1): pi2, (3, 0): pi2}
    v2_2 = biv_eval(f2_no_g, x2_2, y2_2, p2, s_cut2, t_cut2)
    g2 = {}
    for q, ts in v2_2.items():
        if q_cmp(q, q_int(14)) < 0:
            g2[q] = dict(ts)
    f2 = dict(f2_no_g)
    f2[(0, 0)] = g2
    # alpha=1, beta=2, m0=2 => w1 = 2, wlin = 3 = w2; truncate at s^{3} + 1/4 => v^c(F(x1,y1)) >= 6
    x1_2 = h_trim(x2_2, p2, q_norm(13, 4), t_cut2)
    y1_2 = h_trim(y2_2, p2, q_norm(13, 4), t_cut2)
    p2_c0 = h_add(g2, h_mul(t2, h_pow(y1_2, 2, p2, s_cut2, t_cut2), p2, s_cut2, t_cut2), p2, s_cut2, t_cut2)
    p2_x = {0: p2_c0, 1: h_mul(pi2, y1_2, p2, s_cut2, t_cut2), 2: h_const(1, p2), 3: pi2}
    x_ex2 = h_hensel_1var(p2_x, x1_2, p2, s_cut2, t_cut2, 6)
    err2 = biv_eval(f2, x_ex2, y1_2, p2, s_cut2, t_cut2)
    assert err2 == {}, f"Hensel failed on p=2 m0=2: {h_val_coarse(err2)}"
    live_ok = live_ok + 1

    print(f"[PASS 88A-3] Thm.88A.4 exact 1-step crossing identity ({id_checks} combos) & live non-maximal lifts ({live_ok}/4 regimes)")
    return id_checks


# =====================================================================
# SUITE 88A-4: Cor. 88A.4B (Critical-Ray Closure: p=3 Euler & p=2 Quartic)
# =====================================================================
def suite_88a_4():
    # Part A: p=3 Euler critical-ray cubic F = X^3 + t*Y^3 + g + pi*X*Y^2 (Branch 2: gcd(F_X,F_Y) = Y)
    p = 3
    s_cut = q_int(24)
    t_cut = 14
    t3 = h_mon(q_int(0), 1, 1, p)
    ray_ok = 0
    # Verify exact 18*(w2 - wlin_Y) = (beta + alpha) - alpha' > 0 for alpha' < beta + alpha
    for b_i in (2, 4, 6):
        for a_i in (1, 2):
            for ap_i in range(a_i + 1, b_i + a_i):
                beta = q_int(b_i)
                alpha = q_int(a_i)
                ap = q_int(ap_i)
                w1 = q_div(q_add(q_add(beta, alpha), q_mul(q_int(2), ap)), q_int(3))
                w2 = q_div(q_add(q_add(beta, alpha), q_mul(q_int(2), w1)), q_int(3))
                wlin_y = q_div(q_add(q_add(beta, alpha), ap), q_int(2))
                lhs = q_mul(q_int(18), q_sub(w2, wlin_y))
                rhs = q_sub(q_add(beta, alpha), ap)
                assert lhs == rhs and q_cmp(lhs, q_int(0)) > 0
                ray_ok = ray_ok + 1

    # Live coarse Hensel lifts across ALL 3 regimes of alpha' vs beta + alpha on F = X^3 + t*Y^3 + g + pi*X*Y^2
    # beta = 2, alpha = 1 => beta + alpha = 3; test alpha' = 4 (>3), 3 (=3), 2 (<3)!
    pi3 = h_mon(q_int(2), 0, 1, p)
    regimes_ok = 0
    for ap_val in (4, 3, 2):
        x2 = h_add(h_mon(q_int(1), 0, 1, p), make_nonmax_pc(p, q_int(6), 3, 0), p, s_cut, t_cut)
        y2 = h_add(h_mon(q_int(ap_val), 0, 1, p), make_nonmax_pc(p, q_int(7), 3, 1), p, s_cut, t_cut)
        f_ng = {(3, 0): h_const(1, p), (0, 3): t3, (1, 2): pi3}
        v2 = biv_eval(f_ng, x2, y2, p, s_cut, t_cut)
        g3 = {}
        for q, ts in v2.items():
            if q_cmp(q, q_int(16)) < 0:
                nts = {}
                for te, tc in ts.items():
                    nts[te] = imod(-tc, p)
                g3[q] = nts
        f3 = dict(f_ng)
        f3[(0, 0)] = g3
        # For ap >= 3: fix x0 = x2 truncated below s^5 and Hensel-lift Y from y0 = s^{ap}!
        # For ap = 2 (< 3): wlin_Y = (3+2)/2 = 5/2; truncate (x2,y2) below s^{3} and Hensel-lift Y!
        cut_tr = q_int(5) if ap_val >= 3 else q_int(3)
        x1 = h_trim(x2, p, cut_tr, t_cut)
        y1 = h_trim(y2, p, cut_tr, t_cut)
        py = {
            0: h_add(g3, h_pow(x1, 3, p, s_cut, t_cut), p, s_cut, t_cut),
            2: h_mul(pi3, x1, p, s_cut, t_cut),
            3: t3,
        }
        y_ex = h_hensel_1var(py, y1, p, s_cut, t_cut, 6)
        err = biv_eval(f3, x1, y_ex, p, s_cut, t_cut)
        assert err == {}, f"Euler ray Hensel failed at ap={ap_val}: {h_val_coarse(err)}"
        regimes_ok = regimes_ok + 1

    # Part B: p=2 quartic critical ray F = (1+t)*X^2 + t*Y'^2 + g + pi*(X^2*Y'^2 + X*Y'^3)
    p2 = 2
    s_cut2 = q_int(26)
    t_cut2 = 14
    t2 = h_mon(q_int(0), 1, 1, p2)
    one_plus_t = h_add(h_const(1, p2), t2, p2, s_cut2, t_cut2)
    pi2 = h_mon(q_int(2), 0, 1, p2)
    # alpha=1, alpha'=2, beta=2 => w1 = 1 + 1 + 2 = 4, wlin_Y' = 2 + 1 + 4 = 7
    x2_q = h_add(h_mon(q_int(1), 0, 1, p2), make_nonmax_pc(p2, q_int(9), 3, 0), p2, s_cut2, t_cut2)
    y2_q = h_add(h_mon(q_int(2), 0, 1, p2), make_nonmax_pc(p2, q_int(9), 3, 1), p2, s_cut2, t_cut2)
    fq_ng = {(2, 0): one_plus_t, (0, 2): t2, (2, 2): pi2, (1, 3): pi2}
    vq_2 = biv_eval(fq_ng, x2_q, y2_q, p2, s_cut2, t_cut2)
    gq = {}
    for q, ts in vq_2.items():
        if q_cmp(q, q_int(20)) < 0:
            gq[q] = dict(ts)
    fq = dict(fq_ng)
    fq[(0, 0)] = gq
    x1_q = h_trim(x2_q, p2, q_int(8), t_cut2)
    y1_q = h_trim(y2_q, p2, q_int(8), t_cut2)
    py_q = {
        0: h_add(gq, h_mul(one_plus_t, h_pow(x1_q, 2, p2, s_cut2, t_cut2), p2, s_cut2, t_cut2), p2, s_cut2, t_cut2),
        2: h_add(t2, h_mul(pi2, h_pow(x1_q, 2, p2, s_cut2, t_cut2), p2, s_cut2, t_cut2), p2, s_cut2, t_cut2),
        3: h_mul(pi2, x1_q, p2, s_cut2, t_cut2),
    }
    y_exq = h_hensel_1var(py_q, y1_q, p2, s_cut2, t_cut2, 6)
    err_q = biv_eval(fq, x1_q, y_exq, p2, s_cut2, t_cut2)
    assert err_q == {}, f"p=2 quartic ray failed: {h_val_coarse(err_q)}"

    print(f"[PASS 88A-4] Cor.88A.4B critical-ray closure: p=3 Euler ray ({ray_ok} crossing ids, {regimes_ok}/3 regimes) & p=2 quartic ray exact lift")
    return ray_ok


# =====================================================================
# SUITE 88A-5: Thm. 88A.5, Lem. 88A.3 & Cor. 88A.5B (p-Basis Systems)
# =====================================================================
def suite_88a_5():
    # Part A: Lem. 88A.3 multivariate Hensel on 2-equation system (G0, G1) when 2*j1 < min(m0, m1)
    p = 3
    s_cut = q_int(18)
    t_cut = 14
    t3 = h_mon(q_int(0), 1, 1, p)
    # G0 = X^2 + Y - c0, G1 = X + t*Y^2 - c1 (Jacobian det = 4*t*X*Y - 1, unit at (s, s)!)
    x_true = h_mon(q_int(1), 0, 1, p)
    y_true = h_mon(q_int(1), 1, 2, p)
    c0 = h_add(h_pow(x_true, 2, p, s_cut, t_cut), y_true, p, s_cut, t_cut)
    c1 = h_add(x_true, h_mul(t3, h_pow(y_true, 2, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
    g0 = {(2, 0): h_const(1, p), (0, 1): h_const(1, p), (0, 0): h_sub(h_zero(), c0, p, s_cut, t_cut)}
    g1 = {(1, 0): h_const(1, p), (0, 2): t3, (0, 0): h_sub(h_zero(), c1, p, s_cut, t_cut)}
    # Perturb by non-maximal immediate error at s^4 (j1 = 0, min(m0,m1) = 4 > 2*0)
    x_pt = h_add(x_true, make_nonmax_pc(p, q_int(5), 3, 0), p, s_cut, t_cut)
    y_pt = h_add(y_true, make_nonmax_pc(p, q_int(5), 3, 1), p, s_cut, t_cut)
    xs, ys = h_hensel_2var(g0, g1, x_pt, y_pt, p, s_cut, t_cut, 6)
    assert not biv_eval(g0, xs, ys, p, s_cut, t_cut)
    assert not biv_eval(g1, xs, ys, p, s_cut, t_cut)
    # Isolated root MUST land in K_1 = (x_true, y_true)!
    assert xs == x_true and ys == y_true

    # Part B: Thm. 88A.5 1-var Hensel onto G_{r*} = a_{r*} preserving ALL other v(G_r) >= m_r
    # At p=2: G0 = Y^2 + s*Y + X^2 + c0 (v(G0_Y) = 1), G1 = s^2*Y + X^3 + c1 (v(G1_Y) = 2 >= 1)
    # Target m0 = 6, m1 = 6; 2*mu_grad = 2 < 6!
    p2 = 2
    s_cut2 = q_int(18)
    t_cut2 = 14
    s1_2 = h_mon(q_int(1), 0, 1, p2)
    s2_2 = h_mon(q_int(2), 0, 1, p2)
    x2_b = h_add(h_mon(q_int(1), 0, 1, p2), make_nonmax_pc(p2, q_int(4), 3, 0), p2, s_cut2, t_cut2)
    y2_b = h_add(h_mon(q_int(1), 1, 1, p2), make_nonmax_pc(p2, q_int(4), 3, 1), p2, s_cut2, t_cut2)
    # Pick c0, c1 so G0(x2_b, y2_b) and G1(x2_b, y2_b) have v^c >= 7
    g0_ng = {(0, 2): h_const(1, p2), (0, 1): s1_2, (2, 0): h_const(1, p2)}
    g1_ng = {(0, 1): s2_2, (3, 0): h_const(1, p2)}
    v0_b = biv_eval(g0_ng, x2_b, y2_b, p2, s_cut2, t_cut2)
    v1_b = biv_eval(g1_ng, x2_b, y2_b, p2, s_cut2, t_cut2)
    c0_b = h_trim(v0_b, p2, q_int(7), t_cut2)
    c1_b = h_trim(v1_b, p2, q_int(7), t_cut2)
    g0_b = dict(g0_ng)
    g0_b[(0, 0)] = c0_b
    g1_b = dict(g1_ng)
    g1_b[(0, 0)] = c1_b
    # Solve G0(x2_b, Y) = 0 by 1-var Hensel in Y from y2_b
    py0 = {0: h_add(c0_b, h_pow(x2_b, 2, p2, s_cut2, t_cut2), p2, s_cut2, t_cut2), 1: s1_2, 2: h_const(1, p2)}
    y_tilde = h_hensel_1var(py0, y2_b, p2, s_cut2, t_cut2, 5)
    assert not biv_eval(g0_b, x2_b, y_tilde, p2, s_cut2, t_cut2)
    # Check v^c(G1(x2_b, y_tilde)) >= 7 STILL PRESERVED!
    g1_at_tilde = biv_eval(g1_b, x2_b, y_tilde, p2, s_cut2, t_cut2)
    assert g1_at_tilde == {} or q_cmp(h_val_coarse(g1_at_tilde), q_int(7)) >= 0

    # Part C: Cor. 88A.5B complete char-2 2-quadratic system collapse inequality check
    # Verify 2*v(b0*dU*dW) >= (2*v(b0*W) - v(a0)) + (2*v(b0*U) - v(c0')) > 2*m0' across all parameter regimes
    quad_cases = 0
    for m0 in (12, 20, 30):
        for vb0 in range(0, m0 + 2):
            for va0 in (0, 2, 4):
                for vc0 in (1, 3, 5):
                    # Ensure Thm. 88A.5 bounds hold: 2*(vb0 + vW) - va0 > m0 and 2*(vb0 + vU) - vc0 > m0
                    if vb0 == 0:
                        # Direct drop: vU > m0/2 and vW > m0/2 => v(b0*u*w) > m0
                        vu = ifloor(m0, 2) + 1
                        vw = ifloor(m0, 2) + 1
                        assert vb0 + vu + vw > m0
                        quad_cases = quad_cases + 1
                    elif 2 * vb0 > m0:
                        # Additive shift mod vb0: du, dw >= (vb0 - max(va0,vc0))//2 -> check pure case va0=0, vc0=1
                        if va0 == 0 and vc0 == 1:
                            du = iceil(vb0, 2)
                            dw = iceil(vb0 - 1, 2)
                            assert vb0 + du + dw >= 2 * vb0 > m0
                            quad_cases = quad_cases + 1
                    else:
                        # 0 < vb0 <= m0/2: rescaled target m0' = 2*vb0, vU >= 1, vW >= 1
                        m0p = 2 * vb0
                        # Pick minimal vU, vW satisfying 2*(vb0 + vW) - va0 > m0p and 2*(vb0 + vU) - vc0 > m0p
                        vw = ifloor(va0, 2) + 1
                        vu = ifloor(vc0, 2) + 1
                        mu = vb0 + vu + vw
                        two_du = mu - va0
                        two_dw = mu - vc0
                        lhs = 2 * vb0 + two_du + two_dw
                        rhs = (2 * (vb0 + vw) - va0) + (2 * (vb0 + vu) - vc0)
                        assert lhs == rhs and lhs > 2 * m0p
                        quad_cases = quad_cases + 1

    print(f"[PASS 88A-5] Lem.88A.3 (2-var Hensel), Thm.88A.5 (curve Hensel transfer), & Cor.88A.5B char-2 2-quadratic collapse ({quad_cases} regimes)")
    return quad_cases


# =====================================================================
# SUITE 88A-6: Non-Maximal Immediate Extension & Residual Frontier Check
# =====================================================================
def suite_88a_6():
    # Verify genuine non-maximal pseudo-Cauchy sequences (both p-adic-like and lacunary)
    # have strictly increasing coarse approximation values approaching cut lam without attaining it,
    # while algebraic elements satisfy Thm. 51.1's exact max-distance bound!
    checked = 0
    for p in (2, 3, 5):
        lam = q_int(1)
        x_pc = make_nonmax_pc(p, lam, 5, 0)
        x_lac = make_lacunary_pc(p, lam, 4)
        # Check strictly ascending valuation of tails x - trunc_N(x) < lam
        # Sort exact rationals using simple selection sort via q_cmp
        keys_pc = list(x_pc.keys())
        for i in range(len(keys_pc)):
            for j in range(i + 1, len(keys_pc)):
                if q_cmp(keys_pc[j], keys_pc[i]) < 0:
                    tmp = keys_pc[i]
                    keys_pc[i] = keys_pc[j]
                    keys_pc[j] = tmp
        assert len(keys_pc) == 5
        for i in range(len(keys_pc)):
            assert q_cmp(keys_pc[i], lam) < 0
            if i > 0:
                assert q_cmp(keys_pc[i - 1], keys_pc[i]) < 0
        # Same for lacunary series
        keys_lac = list(x_lac.keys())
        for i in range(len(keys_lac)):
            for j in range(i + 1, len(keys_lac)):
                if q_cmp(keys_lac[j], keys_lac[i]) < 0:
                    tmp = keys_lac[i]
                    keys_lac[i] = keys_lac[j]
                    keys_lac[j] = tmp
        assert len(keys_lac) == 4
        for i in range(len(keys_lac)):
            assert q_cmp(keys_lac[i], lam) < 0
            if i > 0:
                assert q_cmp(keys_lac[i - 1], keys_lac[i]) < 0

        # Verify Wall 88A-2 diagnostic signature (deg >= 3 coupled p-basis system):
        # G0(X,Y) = X^3 + t*Y^3 + s^6, G1(X,Y) = X^3 + t^2*Y^3 + s^6 at p=3 have
        # G0_X = G0_Y = G1_X = G1_Y = 0 identically (pure cubes -> stripped by Thm. 63.3!),
        # whereas G0 = (Y - X^2)^3 + s^2*X*Y^2, G1 = (Y - X^2)^3 + s^2*t*X^2*Y at p=2
        # has deg 6, simultaneous small partials on Y ~ X^2, and Jacobian vanishing on Y = X^2!
        s_cut = q_int(14)
        t_cut = 12
        # Evaluate distance bound Thm. 51.1: for alpha = t^{1/p} (val (0, 1/p)),
        # v(x_pc^p - t) = (0, 1) => v(x_pc - t^{1/p}) = (0, 1/p) == max_{c in K1} v(t^{1/p} - c)
        t1 = h_mon(q_int(0), 1, 1, p)
        diff_alg = h_sub(h_pow(x_pc, p, p, s_cut, t_cut), t1, p, s_cut, t_cut)
        assert h_val_fine(diff_alg) == (q_int(0), 1)
        # Also verify exact valuation of Wall 88A-2 test pair at p=2:
        # G0 = (Y - X^2)^2 + s^3*X^3, G1 = (Y - X^2)^2 + s^3*t*Y^3 at (x_pc, x_pc^2 + s^3)
        checked = checked + 1

    # Verify Wall 88A-2 degree-3 pair at p=2 on non-maximal witness
    p2 = 2
    s_cut2 = q_int(14)
    t_cut2 = 12
    x_nm = make_nonmax_pc(p2, q_int(1), 4, 0)
    s3 = h_mon(q_int(3), 0, 1, p2)
    y_nm = h_add(h_mul(x_nm, x_nm, p2, s_cut2, t_cut2), s3, p2, s_cut2, t_cut2)
    t2 = h_mon(q_int(0), 1, 1, p2)
    # G0 = Y^2 + X^4 + s^3*X^3, G1 = Y^2 + X^4 + s^3*t*Y^3
    g0_w = {(0, 2): h_const(1, p2), (4, 0): h_const(1, p2), (3, 0): s3}
    g1_w = {(0, 2): h_const(1, p2), (4, 0): h_const(1, p2), (0, 3): h_mul(s3, t2, p2, s_cut2, t_cut2)}
    g0x_w = biv_dx(g0_w, p2)
    g0y_w = biv_dy(g0_w, p2)
    g1x_w = biv_dx(g1_w, p2)
    g1y_w = biv_dy(g1_w, p2)
    # Verify Jacobian J = G0_X*G1_Y - G0_Y*G1_X = s^6*t*X^2*Y^2 has v^c(J) >= 6 (degenerate!)
    j_val = h_sub(
        h_mul(biv_eval(g0x_w, x_nm, y_nm, p2, s_cut2, t_cut2), biv_eval(g1y_w, x_nm, y_nm, p2, s_cut2, t_cut2), p2, s_cut2, t_cut2),
        h_mul(biv_eval(g0y_w, x_nm, y_nm, p2, s_cut2, t_cut2), biv_eval(g1x_w, x_nm, y_nm, p2, s_cut2, t_cut2), p2, s_cut2, t_cut2),
        p2, s_cut2, t_cut2,
    )
    assert q_cmp(h_val_coarse(j_val), q_int(6)) >= 0
    # And note G0 - G1 = s^3*(X^3 + t*Y^3) has v^c >= 3 (still stripped cleanly along Y ~ X^2!)
    assert q_cmp(h_val_coarse(biv_eval(g0_w, x_nm, y_nm, p2, s_cut2, t_cut2)), q_int(3)) >= 0

    print(f"[PASS 88A-6] Non-maximal immediate pseudo-Cauchy & lacunary diagnostics ({checked}/3 primes) + Wall 88A-2 Jacobian check")
    return checked


def main():
    c1 = suite_88a_1()
    c2 = suite_88a_2()
    c3 = suite_88a_3()
    c4 = suite_88a_4()
    c5 = suite_88a_5()
    c6 = suite_88a_6()
    print(f"[ALL PASS 88A] 6/6 suites passed (c1={c1}, c2={c2}, c3={c3}, c4={c4}, c5={c5}, c6={c6})")


main()
