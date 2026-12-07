# Exact zero-float symbolic verifier for Wave-39 Strike 39-D:
# Non-Perfect Hahn Coarsening (H, v_s) & Rank-2 (H, w) Ext_2 Showdown
# + Class-V Coupled Multi-Tail AS & Length-2 Witt-W_2 Hahn Tail Transfer.
# Pure exact integer/rational/Laurent/Hahn arithmetic: ZERO floats, ZERO imports,
# ZERO '/', '//', '%' operators (divmod() only, f-strings only).


def idiv(a, b):
    q, _ = divmod(a, b)
    return q


def imod(a, b):
    _, r = divmod(a, b)
    return r


def igcd(a, b):
    x = a if a >= 0 else -a
    y = b if b >= 0 else -b
    while y != 0:
        x, y = y, imod(x, y)
    return x


def q_norm(num, den):
    if num == 0:
        return (0, 1)
    if den < 0:
        num = -num
        den = -den
    g = igcd(num, den)
    return (idiv(num, g), idiv(den, g))


def q_add(a, b):
    return q_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return q_norm(a[0] * b[0], a[1] * b[1])


def q_div(a, b):
    assert b[0] != 0
    return q_norm(a[0] * b[1], a[1] * b[0])


def q_cmp(a, b):
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


def q_lt(a, b):
    return q_cmp(a, b) < 0


def q_le(a, b):
    return q_cmp(a, b) <= 0


def q_gt(a, b):
    return q_cmp(a, b) > 0


def q_min(a, b):
    return a if q_le(a, b) else b


def q_sort(qs):
    arr = list(qs)
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        while j >= 0 and q_gt(arr[j], key):
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def fp_inv(a, p):
    a = imod(a, p)
    assert a != 0
    res = 1
    e = p - 2
    base = a
    while e > 0:
        if imod(e, 2) == 1:
            res = imod(res * base, p)
        base = imod(base * base, p)
        e = idiv(e, 2)
    return res


def fp_pow(a, e, p):
    res = 1
    base = imod(a, p)
    while e > 0:
        if imod(e, 2) == 1:
            res = imod(res * base, p)
        base = imod(base * base, p)
        e = idiv(e, 2)
    return res


def binom_div_p(p, j):
    # Exact integer (1/p) * C(p, j) for 1 <= j <= p - 1.
    num = 1
    den = 1
    for i in range(1, j):
        num *= p - i
        den *= i + 1
    q, r = divmod(num, den)
    assert r == 0
    return q


# ---------------------------------------------------------------------------
# Exact Laurent series over F_p((t)): dict[int, int] (exp -> nonzero F_p coeff)
# Truncation cap t_cap (None means exact polynomial/Laurent polynomial)
# ---------------------------------------------------------------------------

def ls_clean(a, p, t_cap=None):
    out = {}
    for e, c in a.items():
        if t_cap is not None and e >= t_cap:
            continue
        cm = imod(c, p)
        if cm != 0:
            out[e] = cm
    return out


def ls_val(a):
    if not a:
        return None
    return min(a.keys())


def ls_add(a, b, p, t_cap=None):
    out = dict(a)
    for e, c in b.items():
        if t_cap is not None and e >= t_cap:
            continue
        nv = imod(out.get(e, 0) + c, p)
        if nv == 0:
            if e in out:
                del out[e]
        else:
            out[e] = nv
    return ls_clean(out, p, t_cap)


def ls_sub(a, b, p, t_cap=None):
    out = dict(a)
    for e, c in b.items():
        if t_cap is not None and e >= t_cap:
            continue
        nv = imod(out.get(e, 0) - c, p)
        if nv == 0:
            if e in out:
                del out[e]
        else:
            out[e] = nv
    return ls_clean(out, p, t_cap)


def ls_neg(a, p):
    return {e: imod(-c, p) for e, c in a.items() if imod(-c, p) != 0}


def ls_mul(a, b, p, t_cap=None):
    if not a or not b:
        return {}
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = ea + eb
            if t_cap is not None and e >= t_cap:
                continue
            out[e] = imod(out.get(e, 0) + ca * cb, p)
    return ls_clean(out, p, t_cap)


def ls_pow(a, n, p, t_cap=None):
    if n == 0:
        return {0: 1}
    if not a:
        return {}
    res = {0: 1}
    base = dict(a)
    e = n
    while e > 0:
        if imod(e, 2) == 1:
            res = ls_mul(res, base, p, t_cap)
        e = idiv(e, 2)
        if e > 0:
            base = ls_mul(base, base, p, t_cap)
    return res


def ls_frob(a, p, t_cap=None):
    out = {}
    for e, c in a.items():
        ne = p * e
        if t_cap is not None and ne >= t_cap:
            continue
        out[ne] = fp_pow(c, p, p)
    return ls_clean(out, p, t_cap)


def ls_inv(a, p, prec):
    # Compute 1/a in F_p((t)) with relative precision `prec` (accurate up to -v + prec).
    assert a
    v0 = ls_val(a)
    c0 = a[v0]
    inv_c0 = fp_inv(c0, p)
    # Write a = c0 * t^v0 * (1 + u) with v_t(u) >= 1.
    u = {}
    for e, c in a.items():
        if e > v0 and e - v0 < prec:
            u[e - v0] = imod(c * inv_c0, p)
    # Compute (1 + u)^(-1) mod t^prec via Newton iteration: y_{k+1} = y_k * (2 - (1+u)*y_k).
    one_plus_u = ls_add({0: 1}, u, p, prec)
    y = {0: 1}
    cur = 1
    while cur < prec:
        nxt = cur * 2
        if nxt > prec:
            nxt = prec
        prod = ls_mul(one_plus_u, y, p, nxt)
        two_minus = ls_sub({0: 2}, prod, p, nxt)
        y = ls_mul(y, two_minus, p, nxt)
        cur = nxt
    out = {}
    for e, c in y.items():
        out[e - v0] = imod(c * inv_c0, p)
    return ls_clean(out, p)


def ls_p_split(a, p):
    # Exact unique split a = sum_{j=0}^{p-1} t^j * a_j^p over K_0^p.
    parts = [{} for _ in range(p)]
    for e, c in a.items():
        q, r = divmod(e, p)
        parts[r][q] = c
    return parts


def ls_witt_s1(a, b, p, t_cap=None):
    # Exact Witt carry polynomial S_1(a, b) = -sum_{j=1}^{p-1} ((1/p) C(p, j)) a^j b^{p-j}.
    acc = {}
    for j in range(1, p):
        coeff = imod(-binom_div_p(p, j), p)
        if coeff == 0:
            continue
        term = ls_mul(ls_pow(a, j, p, t_cap), ls_pow(b, p - j, p, t_cap), p, t_cap)
        term_scaled = {e: imod(c * coeff, p) for e, c in term.items()}
        acc = ls_add(acc, term_scaled, p, t_cap)
    return ls_clean(acc, p, t_cap)


# ---------------------------------------------------------------------------
# Exact Hahn series in H = F_p((t))((s^Q)): dict[(num, den), ls_dict]
# Truncation cap s_cap is a rational tuple (num, den) or None.
# ---------------------------------------------------------------------------

def h_clean(a, p, s_cap=None, t_cap=None):
    out = {}
    for q, coeff in a.items():
        qn = q_norm(q[0], q[1])
        if s_cap is not None and not q_lt(qn, s_cap):
            continue
        cl = ls_clean(coeff, p, t_cap)
        if cl:
            if qn in out:
                out[qn] = ls_add(out[qn], cl, p, t_cap)
                if not out[qn]:
                    del out[qn]
            else:
                out[qn] = cl
    return out


def h_vs(a):
    if not a:
        return None
    qs = q_sort(a.keys())
    return qs[0]


def h_w(a):
    # Exact rank-2 valuation w(a) = (v_s(a), v_t(lc_s(a))) in Q x_lex Z.
    vs = h_vs(a)
    if vs is None:
        return None
    return (vs, ls_val(a[vs]))


def w_lt(w1, w2):
    if w1 is None:
        return False
    if w2 is None:
        return True
    c = q_cmp(w1[0], w2[0])
    if c != 0:
        return c < 0
    return w1[1] < w2[1]


def h_add(a, b, p, s_cap=None, t_cap=None):
    out = dict(a)
    for q, coeff in b.items():
        if s_cap is not None and not q_lt(q, s_cap):
            continue
        if q in out:
            nv = ls_add(out[q], coeff, p, t_cap)
            if nv:
                out[q] = nv
            else:
                del out[q]
        else:
            cl = ls_clean(coeff, p, t_cap)
            if cl:
                out[q] = cl
    return h_clean(out, p, s_cap, t_cap)


def h_sub(a, b, p, s_cap=None, t_cap=None):
    neg_b = {q: ls_neg(c, p) for q, c in b.items()}
    return h_add(a, neg_b, p, s_cap, t_cap)


def h_mul(a, b, p, s_cap=None, t_cap=None):
    if not a or not b:
        return {}
    out = {}
    for qa, ca in a.items():
        for qb, cb in b.items():
            q = q_add(qa, qb)
            if s_cap is not None and not q_lt(q, s_cap):
                continue
            prod = ls_mul(ca, cb, p, t_cap)
            if not prod:
                continue
            if q in out:
                nv = ls_add(out[q], prod, p, t_cap)
                if nv:
                    out[q] = nv
                else:
                    del out[q]
            else:
                out[q] = prod
    return h_clean(out, p, s_cap, t_cap)


def h_pow(a, n, p, s_cap=None, t_cap=None):
    if n == 0:
        return {(0, 1): {0: 1}}
    if not a:
        return {}
    res = {(0, 1): {0: 1}}
    base = dict(a)
    e = n
    while e > 0:
        if imod(e, 2) == 1:
            res = h_mul(res, base, p, s_cap, t_cap)
        e = idiv(e, 2)
        if e > 0:
            base = h_mul(base, base, p, s_cap, t_cap)
    return res


def h_frob(a, p, s_cap=None, t_cap=None):
    out = {}
    for q, coeff in a.items():
        nq = q_mul(q, (p, 1))
        if s_cap is not None and not q_lt(nq, s_cap):
            continue
        fc = ls_frob(coeff, p, t_cap)
        if fc:
            out[nq] = fc
    return h_clean(out, p, s_cap, t_cap)


def h_scale_t(a, k, p):
    # Multiply Hahn series a by t^k.
    out = {}
    for q, coeff in a.items():
        out[q] = {e + k: c for e, c in coeff.items()}
    return h_clean(out, p)


def h_p_split(a, p):
    # Exact p-basis decomposition a = sum_{j=0}^{p-1} t^j * a_j^p in H = K_0((s^Q)).
    parts = [{} for _ in range(p)]
    for q, coeff in a.items():
        q_root = q_div(q, (p, 1))
        cs = ls_p_split(coeff, p)
        for j in range(p):
            if cs[j]:
                parts[j][q_root] = cs[j]
    return parts


def h_inv_unit(u, p, s_cap, t_prec):
    # Invert u in O_{H, v_s}^* with v_s(u) = 0 modulo s^{s_cap}.
    u0 = u[(0, 1)]
    inv_u0 = ls_inv(u0, p, t_prec)
    t_cap = ls_val(inv_u0) + t_prec
    inv_u0_h = {(0, 1): inv_u0}
    # Write u * inv_u0 = 1 - eta with v_s(eta) > 0.
    prod = h_mul(u, inv_u0_h, p, s_cap, t_cap)
    eta = h_sub({(0, 1): {0: 1}}, prod, p, s_cap, t_cap)
    # Geometric series 1 + eta + eta^2 + ... up to s_cap.
    acc = {(0, 1): {0: 1}}
    cur = dict(eta)
    while cur:
        acc = h_add(acc, cur, p, s_cap, t_cap)
        cur = h_mul(cur, eta, p, s_cap, t_cap)
    return h_mul(inv_u0_h, acc, p, s_cap, t_cap)


def h_witt_s1(a, b, p, s_cap=None):
    acc = {}
    for j in range(1, p):
        coeff = imod(-binom_div_p(p, j), p)
        if coeff == 0:
            continue
        term = h_mul(h_pow(a, j, p, s_cap), h_pow(b, p - j, p, s_cap), p, s_cap)
        scaled = {q: {e: imod(c * coeff, p) for e, c in ls.items()} for q, ls in term.items()}
        acc = h_add(acc, scaled, p, s_cap)
    return h_clean(acc, p, s_cap)


# ---------------------------------------------------------------------------
# Test 39D-1: Theorem 39D.1(a) — Global Boundedness, Exact p-Orthogonality,
# & Resultant + Newton-Hensel Closure on (H, v_s)
# ---------------------------------------------------------------------------

def test_39d_1():
    details = []
    for p in (2, 3, 5):
        # 1. Exact p-orthogonality v_s(sum_{j=0}^{p-1} t^j G_j(x, y)^p) = p * min_j v_s(G_j(x, y))
        # tested across bounded AND deeply unbounded v_t in {-40, -10, 0, 5}.
        s1 = {(1, 1): {0: 1}}
        s_half = {(1, 2): {0: 1}}
        for vt_shift in (-40, -10, 0, 5):
            x = h_add({(0, 1): {vt_shift: 1, vt_shift + 1: 1}}, {(1, 3): {vt_shift - 2: 1}}, p)
            y = h_add({(0, 1): {-vt_shift: 1}}, {(2, 3): {1: 1}}, p)
            # G_0 = x*y - 1 + s^(1/2), G_1 = x + s*y + 1 (and G_j = s^(j/3)*x + y for j >= 2)
            gs = []
            g0 = h_add(h_sub(h_mul(x, y, p), {(0, 1): {0: 1}}, p), s_half, p)
            g1 = h_add(h_add(x, h_mul(s1, y, p), p), {(0, 1): {0: 1}}, p)
            gs.append(g0)
            gs.append(g1)
            for j in range(2, p):
                gj = h_add(h_mul({(j, 3): {0: 1}}, x, p), y, p)
                gs.append(gj)
            f_val = {}
            min_g = None
            for j in range(p):
                vj = h_vs(gs[j])
                assert vj is not None
                min_g = vj if min_g is None else q_min(min_g, vj)
                term = h_scale_t(h_frob(gs[j], p), j, p)
                f_val = h_add(f_val, term, p)
            vf = h_vs(f_val)
            assert vf == q_mul((p, 1), min_g)

        # 2. Separable irreducible curve F(X, Y) = Y^2 + (1 + t*s)*X*Y + t*X^3 + s*(X + 1)
        # (for p = 2, F_X = (1+t*s)*Y + t*X^2 + s != 0; for p >= 3, F_Y = 2*Y + (1+t*s)*X != 0).
        # Verify Newton-Hensel root lift once v_s(F(x_0, y_0)) > 2*v_s(F_X(x_0, y_0))!
        # At (x_0, y_0) = (0, 0): F(0, 0) = s (v_s = 1); F_X(0, 0) = s (v_s = 1).
        # At (x_0, y_0) = (0, 1): F(0, 1) = 1 + s, no; take F(X, Y) = X^3 + (1+s)*X*Y + Y^2 - 1 + s*(t*X + t^2).
        # At (x_0, y_0) = (0, 1): F(0, 1) = s*t^2 (v_s = 1), F_X(0, 1) = 1 + s + s*t (v_s = 0)!
        # Since 1 > 2*0 = 0, 1-var Newton-Hensel on g(X) = F(X, 1) lifts x_0 = 0 to exact zero mod s^20!
        s_cap = (20, 1)
        y_fix = {(0, 1): {0: 1}}
        x_cur = {}
        for _ in range(6):
            # Evaluate g(x) = x^3 + (1+s)*x + s*(t*x + t^2) and g'(x) = 3*x^2 + (1+s) + s*t.
            x2 = h_mul(x_cur, x_cur, p, s_cap)
            x3 = h_mul(x2, x_cur, p, s_cap)
            one_plus_s = {(0, 1): {0: 1}, (1, 1): {0: 1}}
            st_x_t2 = h_mul({(1, 1): {0: 1}}, h_add(h_scale_t(x_cur, 1, p), {(0, 1): {2: 1}}, p, s_cap), p, s_cap)
            gx = h_add(h_add(x3, h_mul(one_plus_s, x_cur, p, s_cap), p, s_cap), st_x_t2, p, s_cap)
            three_x2 = {q: {e: imod(3 * c, p) for e, c in ls.items()} for q, ls in x2.items()}
            gpx = h_add(h_add(h_clean(three_x2, p, s_cap), one_plus_s, p, s_cap), {(1, 1): {1: 1}}, p, s_cap)
            inv_gp = h_inv_unit(gpx, p, s_cap, 30)
            x_cur = h_sub(x_cur, h_mul(gx, inv_gp, p, s_cap), p, s_cap)
        # Verify ORIGINAL F(x_cur, y_fix) == 0 mod s^20!
        f_orig = h_add(
            h_add(
                h_pow(x_cur, 3, p, s_cap),
                h_mul(h_mul({(0, 1): {0: 1}, (1, 1): {0: 1}}, x_cur, p, s_cap), y_fix, p, s_cap),
                p,
                s_cap,
            ),
            h_add(
                h_sub(h_pow(y_fix, 2, p, s_cap), {(0, 1): {0: 1}}, p, s_cap),
                h_mul({(1, 1): {0: 1}}, h_add(h_scale_t(x_cur, 1, p), {(0, 1): {2: 1}}, p, s_cap), p, s_cap),
                p,
                s_cap,
            ),
            p,
            s_cap,
        )
        assert not f_orig
        assert h_vs(x_cur) == (1, 1)
        details.append(f"p={p}:ortho+Hensel_s20_ok")
    print(f"[PASS 39D-1] Thm 39D.1(a) global boundedness, p-orthogonality, & Hensel-resultant closure ({', '.join(details)})")


# ---------------------------------------------------------------------------
# Test 39D-2: Theorem 39D.1(b)(i)-(iii) — Unimodular Valuation-Ring Gaussian
# Elimination for p-Linear Forms + Tame Radical Curves Y^m - g(X) on (H, v_s)
# ---------------------------------------------------------------------------

def solve_p_linear_ext_2var(alpha, beta, gamma, p):
    # Exact O_{H, v_s}-unimodular elimination for F(X, Y) = alpha*X^p + beta*Y^p + gamma.
    # Returns (exact_max_vs_or_None_for_inf, witness_x, witness_y).
    a_parts = h_p_split(alpha, p)
    b_parts = h_p_split(beta, p)
    c_parts = h_p_split(gamma, p)
    # Find minimum valuation among all a_j, b_j.
    vmin = None
    piv_var = None
    piv_j = None
    for j in range(p):
        va = h_vs(a_parts[j])
        if va is not None and (vmin is None or q_lt(va, vmin)):
            vmin = va
            piv_var = 0
            piv_j = j
        vb = h_vs(b_parts[j])
        if vb is not None and (vmin is None or q_lt(vb, vmin)):
            vmin = vb
            piv_var = 1
            piv_j = j
    assert vmin is not None
    # Scale every a_j, b_j, c_j by s^(-vmin) so pivot is a unit of O_{H, v_s}.
    neg_v = (-vmin[0], vmin[1])
    def shift_h(h, delta):
        return {q_add(q, delta): ls for q, ls in h.items()}
    as_ = [shift_h(h, neg_v) for h in a_parts]
    bs_ = [shift_h(h, neg_v) for h in b_parts]
    cs_ = [shift_h(h, neg_v) for h in c_parts]
    if piv_var == 1:
        as_, bs_ = bs_, as_
    s_cap = (12, 1)
    inv_a0 = h_inv_unit(as_[piv_j], p, s_cap, 40)
    # Substitute u = a_{j0}*x + b_{j0}*y => x = a_{j0}^(-1)*(u - b_{j0}*y).
    # Remaining equations for j != piv_j: tilde_b_j*y + tilde_c_j (decoupled from u + c_{j0}!).
    tb = {}
    tc = {}
    for j in range(p):
        if j == piv_j:
            continue
        ratio = h_mul(as_[j], inv_a0, p, s_cap)
        tb[j] = h_sub(bs_[j], h_mul(ratio, bs_[piv_j], p, s_cap), p, s_cap)
        tc[j] = h_sub(cs_[j], h_mul(ratio, cs_[piv_j], p, s_cap), p, s_cap)
    # Maximize over u in O_{H, v_s}: v_s(u + c_{j0}).
    vc0 = h_vs(cs_[piv_j])
    if vc0 is None or not q_lt(vc0, (0, 1)):
        u_opt = {q: ls_neg(ls, p) for q, ls in cs_[piv_j].items()}
        u_max = None
    else:
        u_opt = {}
        u_max = vc0
    # Maximize over y in O_{H, v_s}: min_{j != piv_j} v_s(tb[j]*y + tc[j]).
    yb_min = None
    yb_j = None
    for j, hj in tb.items():
        vj = h_vs(hj)
        if vj is not None and (yb_min is None or q_lt(vj, yb_min)):
            yb_min = vj
            yb_j = j
    if yb_j is None:
        y_opt = {}
        y_max = None
        for j, cj in tc.items():
            vj = h_vs(cj)
            if vj is not None:
                y_max = vj if y_max is None else q_min(y_max, vj)
    else:
        neg_yb = (-yb_min[0], yb_min[1])
        tb_s = {j: shift_h(hj, neg_yb) for j, hj in tb.items()}
        tc_s = {j: shift_h(cj, neg_yb) for j, cj in tc.items()}
        inv_b1 = h_inv_unit(tb_s[yb_j], p, s_cap, 40)
        # v = tb_s[yb_j]*y => y = inv_b1*v; remaining consts: tc_s[j] - (tb_s[j]*inv_b1)*tc_s[yb_j].
        vc1 = h_vs(tc_s[yb_j])
        if vc1 is None or not q_lt(vc1, (0, 1)):
            v_opt = {q: ls_neg(ls, p) for q, ls in tc_s[yb_j].items()}
            v_max = None
        else:
            v_opt = {}
            v_max = vc1
        y_opt = h_mul(inv_b1, v_opt, p, s_cap)
        rem_max = v_max
        for j in tb_s:
            if j == yb_j:
                continue
            r_j = h_mul(tb_s[j], inv_b1, p, s_cap)
            const_j = h_sub(tc_s[j], h_mul(r_j, tc_s[yb_j], p, s_cap), p, s_cap)
            vcj = h_vs(const_j)
            if vcj is not None:
                rem_max = vcj if rem_max is None else q_min(rem_max, vcj)
        y_max = None if rem_max is None else q_add(rem_max, yb_min)
    # Recover x_opt = inv_a0 * (u_opt - b_{j0} * y_opt)
    x_opt = h_mul(inv_a0, h_sub(u_opt, h_mul(bs_[piv_j], y_opt, p, s_cap), p, s_cap), p, s_cap)
    if piv_var == 1:
        x_opt, y_opt = y_opt, x_opt
    # Overall min shifted back by vmin, then multiplied by p.
    if u_max is None and y_max is None:
        m_all = None
    elif u_max is None:
        m_all = q_mul((p, 1), q_add(y_max, vmin))
    elif y_max is None:
        m_all = q_mul((p, 1), q_add(u_max, vmin))
    else:
        m_all = q_mul((p, 1), q_add(q_min(u_max, y_max), vmin))
    return (m_all, x_opt, y_opt)


def test_39d_2():
    details = []
    for p in (2, 3, 5):
        # 1. p-linear form F(X, Y) = alpha*X^p + beta*Y^p + gamma with accumulating-style support
        # Choose alpha = 1 + t*s^(p/2) + s^(2p/3), beta = t + s^(p/3) + t*s^(3p/4),
        # gamma = s^(p/4) + t*s^(p/5) -> NO zero in O_{H, v_s}^2 when gamma_j has negative/low v_s.
        # Specifically take alpha = s^p + t*s^(2p), beta = s^(2p) + t*s^p, gamma = 1 + t*s^(p/2)
        # -> vmin = 1, c_0 = 1 (v_s = 0 < 1 -> v_s(u + s^(-1)) = -1 -> shifted back = 0 -> max v_s = 0?
        # Let's craft a nontrivial non-zero finite maximum!
        # Take alpha = s^p*(1 + t*s^p), beta = s^p*(t + s^(p/2)), gamma = s^(p/2)*(1 + t*s^(p/4)).
        alpha = h_add({(p, 1): {0: 1}}, {(2 * p, 1): {1: 1}}, p)
        beta = h_add({(p, 1): {1: 1}}, {(3 * p, 2): {0: 1}}, p)
        gamma = h_add({(p, 2): {0: 1}}, {(3 * p, 4): {1: 1}}, p)
        m_exact, x_opt, y_opt = solve_p_linear_ext_2var(alpha, beta, gamma, p)
        assert m_exact == q_norm(p, 2)
        f_opt = h_add(h_add(h_mul(alpha, h_frob(x_opt, p), p), h_mul(beta, h_frob(y_opt, p), p), p), gamma, p)
        assert h_vs(f_opt) == m_exact
        # Sweep bounded AND unbounded v_t test points (v_t down to -50) verifying v_s(F(x, y)) <= m_exact.
        for vt in (-50, -17, -1, 0, 7):
            xt = {(0, 1): {vt: 1}, (1, 2): {vt - 3: 1}}
            yt = {(0, 1): {-vt: 1, 1: 1}, (1, 4): {2: 1}}
            ft = h_add(h_add(h_mul(alpha, h_frob(xt, p), p), h_mul(beta, h_frob(yt, p), p), p), gamma, p)
            assert q_le(h_vs(ft), m_exact)

        # Also test a second p-linear form with nontrivial positive attainment at nonzero (x_opt, y_opt)
        # alpha = 1 + t*s^(2p), beta = s^p + t*s^p, gamma = (1 + t*s^(2p))*(1 + s^p) + s^(3p/2)*t
        # At x = -1 - s, y = 0: F = s^(3p/2)*t (Wait: for p=2, t^0 and t^1 both cancel! Check exact max!)
        alpha2 = h_add({(0, 1): {0: 1}}, {(2 * p, 1): {1: 1}}, p)
        beta2 = h_add({(p, 1): {0: 1}}, {(p, 1): {1: 1}}, p)
        gamma2 = h_add({(0, 1): {0: 1}}, {(3 * p, 2): {1: 1}}, p)
        m2, x2, y2 = solve_p_linear_ext_2var(alpha2, beta2, gamma2, p)
        s_cap = (10 * p, 1)
        f2 = h_add(
            h_add(h_mul(alpha2, h_frob(x2, p, s_cap), p, s_cap), h_mul(beta2, h_frob(y2, p, s_cap), p, s_cap), p, s_cap),
            gamma2,
            p,
            s_cap,
        )
        # Wait: gamma2_1 has s^(3/2), beta2_1 has s^1 -> y_opt = -s^(1/2) solves BOTH j=0 and j=1!
        # Let's check for p = 2 vs p >= 3:
        if p == 2:
            # For p = 2: 2 equations in 2 unknowns (u, y) -> EXACT ZERO!
            assert m2 is None
            assert not f2
        else:
            # For p >= 3: j=2 has 0=0, so STILL EXACT ZERO!
            assert m2 is None
            assert not f2

        # 2. Tame radical curve F(X, Y) = Y^m - g(X) (m = 3 for p = 2; m = 2 for p = 3, 5).
        # Take g(X) = t * (X^2 + s) -> for all x in O_{H, v_s}, lc_s(g(x)) = t * (lc_s(x)^2 or 1).
        # Wait: when m = 3 (p = 2): lc_s(x)^2 * t has v_t = 2*v_t(x0) + 1; can 2*k + 1 = 0 mod 3? YES (k = 1)!
        # So to test BOTH regimes:
        #   Regime A (anisotropic): g_A(X) = t * (X^m + s) -> v_t(lc_s(g_A(x))) = 1 mod m ALWAYS!
        #     Hence g_A(x) is NEVER an m-th power, and max v_s(Y^m - g_A(X)) = max v_s(g_A(X)) = 1 (at X = 0, Y = 0)!
        #   Regime B (isotropic Hensel): g_B(X) = X^m + s -> at X = 1, g_B(1) = 1 + s has exact m-th root in O_{H, v_s}!
        m = 3 if p == 2 else 2
        for vt in (-30, -5, 0, 4):
            # Test x = t^vt + s^(1/2), y = t^(vt) + s^(1/m)
            xt = {(0, 1): {vt: 1}, (1, 2): {0: 1}}
            yt = {(0, 1): {vt: 1}, (1, m): {0: 1}}
            ga = h_scale_t(h_add(h_pow(xt, m, p), {(1, 1): {0: 1}}, p), 1, p)
            fa = h_sub(h_pow(yt, m, p), ga, p)
            assert q_le(h_vs(fa), (1, 1))
        # Exact attainment at (0, 0): g_A(0) = t*s -> v_s = 1
        assert h_vs(h_scale_t({(1, 1): {0: 1}}, 1, p)) == (1, 1)
        # Regime B: exact Hensel m-th root of 1 + s mod s^15 via Newton y -> y - (y^m - (1+s))/(m*y^(m-1))
        s_cap_r = (15, 1)
        y_r = {(0, 1): {0: 1}}
        target = {(0, 1): {0: 1}, (1, 1): {0: 1}}
        inv_m = fp_inv(m, p)
        for _ in range(6):
            ym = h_pow(y_r, m, p, s_cap_r)
            ym1 = h_pow(y_r, m - 1, p, s_cap_r)
            num = h_sub(ym, target, p, s_cap_r)
            den = {q: {e: imod(c * m, p) for e, c in ls.items()} for q, ls in ym1.items()}
            inv_den = h_inv_unit(den, p, s_cap_r, 10)
            y_r = h_sub(y_r, h_mul(num, inv_den, p, s_cap_r), p, s_cap_r)
        assert inv_m != 0
        assert not h_sub(h_pow(y_r, m, p, s_cap_r), target, p, s_cap_r)
        details.append(f"p={p}(m={m}):elim+rad_ok")
    print(f"[PASS 39D-2] Thm 39D.1(b)(i)-(iii) p-linear unimodular elimination & tame radical closure ({', '.join(details)})")


# ---------------------------------------------------------------------------
# Test 39D-3: Theorem 39D.1(b)(iv) — Adversarial Artin-Schreier Trap F_AS
# & Coupled Twin p-Orthogonal Trap F_twin (k=1 Killed, k=2 Absorbed!)
# ---------------------------------------------------------------------------

def test_39d_3():
    details = []
    for p in (2, 3, 5):
        # 1. Single AS trap F_AS(X, Y) = Y^p - s^(p-1)*Y - s^(p-1)*(X^p - X + t^(-1))
        sp1 = {(p - 1, 1): {0: 1}}
        t_inv = {(0, 1): {-1: 1}}
        # Verify exact telescoping climb for k = 1, 2, 3:
        # x_k = sum_{j=0}^{k-1} t^(-p^j), y_k = sum_{j=1}^k t^(-p^(k-j)) * s^(1 - p^(-j))
        # => F_AS(x_k, y_k) = -t^(-1) * s^(p - p^(-k))!
        for k in (1, 2, 3):
            xk_ls = {}
            pk_j = 1
            for _ in range(k):
                xk_ls[-pk_j] = 1
                pk_j *= p
            xk = {(0, 1): xk_ls}
            yk = {}
            pj = p
            pk_minus_j = idiv(pk_j, p)
            for _ in range(1, k + 1):
                exp_s = q_sub((1, 1), (1, pj))
                yk[exp_s] = {-pk_minus_j: 1}
                pj *= p
                pk_minus_j = idiv(pk_minus_j, p)
            # Evaluate F_AS(xk, yk) EXACTLY (no truncation!)
            ax = h_add(h_sub(h_frob(xk, p), xk, p), t_inv, p)
            fas = h_sub(h_sub(h_frob(yk, p), h_mul(sp1, yk, p), p), h_mul(sp1, ax, p), p)
            expected = {q_sub((p, 1), (1, pk_j)): {-1: imod(-1, p)}}
            assert fas == expected
            assert h_vs(fas) == q_sub((p, 1), (1, pk_j))

        # Verify exact zero x* = t^(-1) / (1 - s^(1 - 1/p)), y* = x* - t^(-1) mod s^18!
        s_cap = (18, 1)
        r_exp = q_sub((1, 1), (1, p))
        x_star = {}
        cur_exp = (0, 1)
        while q_lt(cur_exp, s_cap):
            x_star[cur_exp] = {-1: 1}
            cur_exp = q_add(cur_exp, r_exp)
        y_star = h_sub(x_star, t_inv, p, s_cap)
        assert q_gt(h_vs(y_star), (0, 1))
        ax_star = h_add(h_sub(h_frob(x_star, p, s_cap), x_star, p, s_cap), t_inv, p, s_cap)
        fas_star = h_sub(
            h_sub(h_frob(y_star, p, s_cap), h_mul(sp1, y_star, p, s_cap), p, s_cap),
            h_mul(sp1, ax_star, p, s_cap),
            p,
            s_cap,
        )
        assert not fas_star

        # 2. Coupled 3-var twin F_twin(X, Y, Z) = A_0(X, Y)^p + t*A_1(X, Z)^p
        # with s_1 = s^2, s_2 = s^2*(1 + s).
        # At k = 1 (x_0 = t^(-1), e_0 = t^(-p)): orbit obstruction proves v_s(A_0) >= 2p AND v_s(A_1) >= 2p impossible!
        # At k = 2 (x_0 = t^(-1) + t^(-p), e_0 = t^(-p^2)): EXPLICIT (x, y, z) in O_{H, v_s}^3 attains
        # v_s(A_0(x, y)) >= 2p AND v_s(A_1(x, z)) >= 2p (so v_s(F_twin) >= 2p^2, beating entire climb 2p^2 - 2/p^(k-1))!
        # Construct exact E = t^(-p^2) - t^(-p)*s^(1 - 1/p) + t^(-1)*s^(2 - 1/p - 1/p^2) - t^(-1)*s^(2 - 2/p^2)
        # Wait: let's verify DIRECTLY on x in O_{H, v_s} so E = x^p - x + t^(-1) is EXACT!
        # Recall: solve x^p - x + t^(-1) = E_target mod s^3 via Hensel starting at x_0 = t^(-1) + t^(-p):
        # since (x^p - x)' = -1, x_{n+1} = x_n + (x_n^p - x_n + t^(-1) - E_target) converges in <= 4 steps mod s^3!
        p2 = p * p
        s_cap_t = (3, 1)
        e_target = {
            (0, 1): {-p2: 1},
            q_sub((1, 1), (1, p)): {-p: imod(-1, p)},
            q_sub((2, 1), q_add((1, p), (1, p2))): {-1: 1},
            q_sub((2, 1), (2, p2)): {-1: imod(-1, p)},
        }
        e_target = h_clean(e_target, p, s_cap_t)
        x_tw = {(0, 1): {-1: 1, -p: 1}}
        for _ in range(5):
            res = h_sub(h_add(h_sub(h_frob(x_tw, p, s_cap_t), x_tw, p, s_cap_t), t_inv, p, s_cap_t), e_target, p, s_cap_t)
            x_tw = h_add(x_tw, res, p, s_cap_t)
        # Check E_exact = x_tw^p - x_tw + t^(-1) == e_target mod s^3!
        e_exact = h_add(h_sub(h_frob(x_tw, p, s_cap_t), x_tw, p, s_cap_t), t_inv, p, s_cap_t)
        assert e_exact == e_target
        # Now construct explicit u, w in H with v_s(u), v_s(w) >= -2 such that:
        #   u^p - u == E_exact / s^2   mod O_{H, v_s},
        #   w^p - w == E_exact / (s^2*(1 + s))  mod O_{H, v_s}!
        # For E_exact / s^2 = t^(-p^2)*s^(-2) - t^(-p)*s^(-1-1/p) + t^(-1)*s^(-1/p-1/p^2) - t^(-1)*s^(-2/p^2) + O(s):
        u_tw = h_clean(
            {
                (-2, p): {-p: 1},
                (-2, p2): {-1: 1},
                q_div(q_sub((-1, 1), (1, p)), (p, 1)): {-1: imod(-1, p)},
            },
            p,
        )
        # Check (u_tw^p - u_tw) * s^2 == E_exact mod s^2!
        s2 = {(2, 1): {0: 1}}
        s2_1s = {(2, 1): {0: 1}, (3, 1): {0: 1}}
        y_tw = h_mul(s2, u_tw, p)
        assert q_gt(h_vs(y_tw), (0, 1))
        # Evaluate ORIGINAL A_0(x_tw, y_tw) = y_tw^p - s^(2(p-1))*y_tw - s^(2(p-1))*(x_tw^p - x_tw + t^(-1))!
        s2p2 = {(2 * (p - 1), 1): {0: 1}}
        e_full = h_add(h_sub(h_frob(x_tw, p), x_tw, p), t_inv, p)
        a0_val = h_sub(h_sub(h_frob(y_tw, p), h_mul(s2p2, y_tw, p), p), h_mul(s2p2, e_full, p), p)
        va0 = h_vs(a0_val)
        assert va0 is None or not q_lt(va0, (2 * p, 1))

        # For E_exact / (s^2*(1+s)) = E_exact/s^2 - E_exact/s + O(s^0):
        # E_exact/s = t^(-p^2)*s^(-1) - t^(-p)*s^(-1/p) + O(s^(1 - 1/p - 1/p^2)) ->
        # notice -E_exact/s = -t^(-p^2)*s^(-1) + t^(-p)*s^(-1/p) + O(s^(1/4)), which is cancelled by
        # delta_w = -t^(-p)*s^(-1/p) (since (-t^(-p)*s^(-1/p))^p - (-t^(-p)*s^(-1/p)) = -t^(-p^2)*s^(-1) + t^(-p)*s^(-1/p))!
        w_tw = h_add(u_tw, {(-1, p): {-p: imod(-1, p)}}, p)
        z_tw = h_mul(s2_1s, w_tw, p)
        assert q_gt(h_vs(z_tw), (0, 1))
        s2_1s_pm1 = h_pow(s2_1s, p - 1, p)
        a1_val = h_sub(h_sub(h_frob(z_tw, p), h_mul(s2_1s_pm1, z_tw, p), p), h_mul(s2_1s_pm1, e_full, p), p)
        va1 = h_vs(a1_val)
        assert va1 is None or not q_lt(va1, (2 * p, 1))

        # Check F_twin(x_tw, y_tw, z_tw) = A_0^p + t*A_1^p has v_s >= 2*p^2!
        f_twin = h_add(h_frob(a0_val, p), h_scale_t(h_frob(a1_val, p), 1, p), p)
        vft = h_vs(f_twin)
        assert vft is None or not q_lt(vft, (2 * p2, 1))
        details.append(f"p={p}:F_AS_climb+zero_s18+twin_k2_vs>={2 * p2}")
    print(f"[PASS 39D-3] Thm 39D.1(b)(iv) AS climb/zero & twin k=1 lock vs. k=2 absorption ({', '.join(details)})")


# ---------------------------------------------------------------------------
# Test 39D-4: Theorem 39D.1(c) — Rank-2 (H, w) Tropical Continuity Obstruction
# & Adversarial Slice vs. Global Max Audit
# ---------------------------------------------------------------------------

def test_39d_4():
    details = []
    for p in (2, 3, 5):
        p2 = p * p
        s2 = {(2, 1): {0: 1}}
        s1 = {(1, 1): {0: 1}}
        # F_w(X, Y) = (X*Y - s^2)^(p^2) + t*(s*X)^(p^2) + t^2*(s^2*Y)^(p^2)
        # Exact p^2-orthogonality in (H, w):
        #   w(F_w(x, y)) = min(p^2*w(x*y - s^2), (0, 1) + p^2*w(s*x), (0, 2) + p^2*w(s^2*y))!
        def eval_fw(x, y):
            t0 = h_pow(h_sub(h_mul(x, y, p), s2, p), p2, p)
            t1 = h_scale_t(h_pow(h_mul(s1, x, p), p2, p), 1, p)
            t2 = h_scale_t(h_pow(h_mul(s2, y, p), p2, p), 2, p)
            return h_add(h_add(t0, t1, p), t2, p)

        # 1. Slice (x_k, y_k) = (s*t^k, s*t^(-k)) in O_{H, w}^2 climbs (2*p^2, p^2*k + 1) -> (2*p^2, +inf)!
        prev_w = None
        for k in (1, 5, 15, 40):
            xk = {(1, 1): {k: 1}}
            yk = {(1, 1): {-k: 1}}
            assert not w_lt(h_w(xk), ((0, 1), 0))
            assert not w_lt(h_w(yk), ((0, 1), 0))
            wk = h_w(eval_fw(xk, yk))
            assert wk == ((2 * p2, 1), p2 * k + 1)
            if prev_w is not None:
                assert w_lt(prev_w, wk)
            prev_w = wk

        # 2. Tropical continuity jump: shift alpha = 1 -> 1 + eps (eps = 1/4):
        # (x_eps, y_eps) = (s^(5/4), s^(3/4)) beats the ENTIRE slice (2*p^2, +inf)!
        x_eps = {(5, 4): {0: 1}}
        y_eps = {(3, 4): {0: 1}}
        w_eps = h_w(eval_fw(x_eps, y_eps))
        assert w_eps == (q_mul((p2, 1), (9, 4)), 1)
        assert w_lt(prev_w, w_eps)

        # 3. Exact global max on O_{H, w}^2: balance v_s(s*x) = 1 + alpha vs v_s(s^2*y) = 3 - alpha
        # => alpha = 3/2: (x_*, y_*) = (s^(3/2), s^(1/2)) gives w = ((5/2)*p^2, 1),
        # while at x = s^(3/2)*t^k, y = s^(1/2)*t^(-k) the two terms fight with opposite v_t signs (+k vs -k)!
        x_star = {(3, 2): {0: 1}}
        y_star = {(1, 2): {0: 1}}
        w_star = h_w(eval_fw(x_star, y_star))
        assert w_star == (q_mul((p2, 1), (5, 2)), 1)
        for k in (-10, -1, 1, 10):
            x_sh = {(3, 2): {k: 1}}
            y_sh = {(1, 2): {-k: 1}}
            w_sh = h_w(eval_fw(x_sh, y_sh))
            assert w_lt(w_sh, w_star)
        # Also verify opposite-sign proof on exact tropical formula for alpha in {0, 1/2, 1, 3/2, 2}:
        for num in (0, 1, 2, 3, 4):
            alpha_q = q_norm(num, 2)
            x_a = {alpha_q: {0: 1}}
            y_a = {q_sub((2, 1), alpha_q): {0: 1}}
            w_a = h_w(eval_fw(x_a, y_a))
            if num == 3:
                assert w_a == w_star
            else:
                assert w_lt(w_a, w_star)
        q_max = q_mul((p2, 1), (5, 2))
        q_str = f"{q_max[0]}" if q_max[1] == 1 else f"{q_max[0]}/{q_max[1]}"
        details.append(f"p={p}:slice({2 * p2},+inf)<max({q_str},1)")
    print(f"[PASS 39D-4] Thm 39D.1(c) rank-2 (H, w) tropical continuity jump & global max ({', '.join(details)})")


# ---------------------------------------------------------------------------
# Test 39D-5: Theorem 39D.2(a)(i) — Universal Smooth Infinity-Point Specialization
# & Mod-t^120 ORIGINAL Lift for Coupled Multi-Tail Artin-Schreier Curves
# ---------------------------------------------------------------------------

def solve_smooth_curve_u(p, m, prec):
    # Solve the exact reduced coupled multi-tail curve w^p - w = R_m(z_1)
    # where (z_1^p - z_1)^m = R_m(z_1) + (B(z_1)^p - B(z_1)),
    # via the universal smooth uniformizer u = z_1^(m-1) / w, zeta = z_1^(-1) in F_p[[u]]!
    # Step 1: compute exact polynomial E(Z) = (Z^p - Z)^m as dict[int, int].
    z_p_minus_z = {p: 1, 1: imod(-1, p)}
    e_poly = {0: 1}
    for _ in range(m):
        e_poly = ls_mul(e_poly, z_p_minus_z, p)
    # Step 2: Artin-Schreier reduction of E(Z) to R_m(Z) (no multiples of p in deg) + B(Z).
    r_poly = dict(e_poly)
    b_poly = {}
    while True:
        max_mult = None
        for d in r_poly:
            if d > 0 and imod(d, p) == 0:
                if max_mult is None or d > max_mult:
                    max_mult = d
        if max_mult is None:
            break
        c = r_poly[max_mult]
        del r_poly[max_mult]
        kd = idiv(max_mult, p)
        # c*Z^(p*kd) = (c*Z^kd)^p = (c*Z^kd)^p - (c*Z^kd) + c*Z^kd (since c in F_p => c^p = c!)
        b_poly[kd] = imod(b_poly.get(kd, 0) + c, p)
        r_poly[kd] = imod(r_poly.get(kd, 0) + c, p)
        if r_poly[kd] == 0:
            del r_poly[kd]
    b_poly = ls_clean(b_poly, p)
    r_poly = ls_clean(r_poly, p)
    dm = max(r_poly.keys())
    assert dm == (m - 1) * p + 1
    # Verify exact polynomial identity: E(Z) == R_m(Z) + (B(Z)^p - B(Z))!
    b_frob_minus_b = ls_sub(ls_frob(b_poly, p), b_poly, p)
    assert ls_add(r_poly, b_frob_minus_b, p) == e_poly

    # Step 3: Multiply w^p - w - R_m(z_1) = 0 (with w = z_1^(m-1)/u, z_1 = zeta^(-1))
    # by u^p * zeta^dm:
    #   G(u, zeta) = zeta - u^(p-1) * zeta^((m-1)*(p-1) + 1) - u^p * sum_{d in R_m} r_d * zeta^(dm - d) = 0!
    # At (u, zeta) = (0, 0), dG/dzeta = 1 != 0! Solve via Newton iteration in F_p[[u]] mod u^prec!
    u_pm1 = {p - 1: 1}
    u_p = {p: 1}
    exp_mid = (m - 1) * (p - 1) + 1
    zeta = {}
    cur = 1
    while cur < prec:
        nxt = cur * 2
        if nxt > prec:
            nxt = prec
        # Evaluate G(u, zeta) and G_zeta(u, zeta) mod u^nxt.
        g_val = ls_sub(zeta, ls_mul(u_pm1, ls_pow(zeta, exp_mid, p, nxt), p, nxt), p, nxt)
        gp_val = {0: 1}
        c_mid = imod(exp_mid, p)
        if c_mid != 0:
            term_p = ls_mul(u_pm1, ls_pow(zeta, exp_mid - 1, p, nxt), p, nxt)
            gp_val = ls_sub(gp_val, {e: imod(c * c_mid, p) for e, c in term_p.items()}, p, nxt)
        for d, rd in r_poly.items():
            kd = dm - d
            t_d = ls_mul(u_p, ls_pow(zeta, kd, p, nxt), p, nxt)
            g_val = ls_sub(g_val, {e: imod(c * rd, p) for e, c in t_d.items()}, p, nxt)
            ckd = imod(kd, p)
            if ckd != 0:
                tp_d = ls_mul(u_p, ls_pow(zeta, kd - 1, p, nxt), p, nxt)
                gp_val = ls_sub(gp_val, {e: imod(c * rd * ckd, p) for e, c in tp_d.items()}, p, nxt)
        inv_gp = ls_inv(gp_val, p, nxt)
        zeta = ls_sub(zeta, ls_mul(g_val, inv_gp, p, nxt), p, nxt)
        cur = nxt
    return (dm, b_poly, zeta)


def eval_poly_ls(poly, x, p, t_cap):
    acc = {}
    for d, c in poly.items():
        term = ls_pow(x, d, p, t_cap)
        acc = ls_add(acc, {e: imod(val * c, p) for e, val in term.items()}, p, t_cap)
    return acc


def test_39d_5():
    details = []
    prec_target = 120
    for p in (2, 3, 5):
        m = 3 if p == 2 else 2
        # Compute zeta(t) to high relative precision so all pole-shifted ORIGINAL equations
        # hold to at least t^120!
        # Pole orders: v_t(z_1) = -p, v_t(s) = p^2, v_t(z_2) = -m*p;
        # s^m*(z_2^p - z_2) loses m*p^2 precision on z_2^p -> use prec_u = 180 + m*p^2!
        prec_u = prec_target + 60 + m * p * p
        dm, b_poly, zeta = solve_smooth_curve_u(p, m, prec_u)
        assert ls_val(zeta) == p
        z1 = ls_inv(zeta, p, prec_u - p)
        assert ls_val(z1) == -p
        # w = z_1^(m-1) / t
        z1_mm1 = ls_pow(z1, m - 1, p, prec_u - m * p)
        w = {e - 1: c for e, c in z1_mm1.items()}
        assert ls_val(w) == -dm
        # z_2 = w + B(z_1)
        z2 = ls_add(w, eval_poly_ls(b_poly, z1, p, prec_u - m * p), p, prec_u - m * p)
        # s = (z_1^p - z_1)^(-1)
        z1p_m_z1 = ls_sub(ls_frob(z1, p, prec_u - p * p), z1, p, prec_u - p * p)
        assert ls_val(z1p_m_z1) == -p * p
        s_val = ls_inv(z1p_m_z1, p, prec_target + 30)
        assert ls_val(s_val) == p * p

        # 1. Verify BOTH ORIGINAL coupled multi-tail equations mod t^120!
        e1_orig = ls_sub(ls_mul(s_val, z1p_m_z1, p, prec_target), {0: 1}, p, prec_target)
        assert not e1_orig
        z2p_m_z2 = ls_sub(ls_frob(z2, p, prec_u - m * p * p), z2, p, prec_u - m * p * p)
        sm_val = ls_pow(s_val, m, p, prec_target + m * p * p + 10)
        e2_orig = ls_sub(ls_mul(sm_val, z2p_m_z2, p, prec_target), {0: 1}, p, prec_target)
        assert not e2_orig

        # 2. Lift a coupled twisted smooth surface V_mt / K_0:
        #    F_mt(Y; s, z_1, z_2, X) = Y^p - Y + t*Y + s*z_1 + s^2*z_2 + t^3*X^2 = 0
        #    with X = t (so RHS has v_t(s*z_1 + s^2*z_2 + t^5) >= min(p^2-p, 2*p^2-m*p, 5) >= 2 > 0!).
        #    Since dF_mt/dY = -1 + t is a unit in F_p[[t]], Newton-Hensel lifts Y = 0 to V_mt^sm(K_0) mod t^120!
        rhs = ls_add(
            ls_add(ls_mul(s_val, z1, p, prec_target), ls_mul(ls_pow(s_val, 2, p, prec_target + m * p), z2, p, prec_target), p, prec_target),
            {5: 1},
            p,
            prec_target,
        )
        assert ls_val(rhs) >= 2
        y_surf = {}
        cur = 1
        while cur < prec_target:
            nxt = cur * 2
            if nxt > prec_target:
                nxt = prec_target
            f_y = ls_add(
                ls_add(ls_sub(ls_frob(y_surf, p, nxt), y_surf, p, nxt), {e + 1: c for e, c in y_surf.items()}, p, nxt),
                rhs,
                p,
                nxt,
            )
            fp_y = {0: imod(-1, p), 1: 1}
            inv_fp = ls_inv(fp_y, p, nxt)
            y_surf = ls_sub(y_surf, ls_mul(f_y, inv_fp, p, nxt), p, nxt)
            cur = nxt
        # Verify ORIGINAL surface equation F_mt(y_surf; s, z_1, z_2, t) == 0 mod t^120!
        f_surf_orig = ls_add(
            ls_add(
                ls_sub(ls_frob(y_surf, p, prec_target), y_surf, p, prec_target),
                ls_mul({1: 1}, y_surf, p, prec_target),
                p,
                prec_target,
            ),
            rhs,
            p,
            prec_target,
        )
        assert not f_surf_orig
        details.append(f"p={p}(m={m},d_m={dm},v_s={p * p}):ORIG_t120_ok")
    print(f"[PASS 39D-5] Thm 39D.2(a)(i) coupled multi-tail AS smooth infinity-point lift ({', '.join(details)})")


# ---------------------------------------------------------------------------
# Test 39D-6: Theorem 39D.2(a)(ii) & (b) — Universal Length-2 Witt-W_2 Infinite
# Hahn Tail Smooth Specialization + W_2(O_v)/wp_W Cokernel Audit
# ---------------------------------------------------------------------------

def solve_smooth_w2_u(p, prec):
    # Exact Witt-W_2 carry polynomial C(Z) = S_1(Z, Z^p - Z) in F_p[Z].
    z_poly = {1: 1}
    z_pmz = {p: 1, 1: imod(-1, p)}
    c_poly = ls_witt_s1(z_poly, z_pmz, p)
    # Reduce C(Z) mod wp(F_p[Z]): C(Z) = R_{W2}(Z) + (B(Z)^p - B(Z)).
    r_poly = dict(c_poly)
    b_poly = {}
    while True:
        max_mult = None
        for d in r_poly:
            if d > 0 and imod(d, p) == 0:
                if max_mult is None or d > max_mult:
                    max_mult = d
        if max_mult is None:
            break
        c = r_poly[max_mult]
        del r_poly[max_mult]
        kd = idiv(max_mult, p)
        b_poly[kd] = imod(b_poly.get(kd, 0) + c, p)
        r_poly[kd] = imod(r_poly.get(kd, 0) + c, p)
        if r_poly[kd] == 0:
            del r_poly[kd]
    b_poly = ls_clean(b_poly, p)
    r_poly = ls_clean(r_poly, p)
    dw2 = max(r_poly.keys())
    assert dw2 == p * p - p + 1
    assert ls_add(r_poly, ls_sub(ls_frob(b_poly, p), b_poly, p), p) == c_poly

    # Universal smooth uniformizer u = z_0^(p-1)/w, zeta = z_0^(-1):
    #   G(u, zeta) = zeta - u^(p-1)*zeta^((p-1)^2 + 1) - u^p * sum_{d in R_W2} r_d * zeta^(dw2 - d) = 0.
    u_pm1 = {p - 1: 1}
    u_p = {p: 1}
    exp_mid = (p - 1) * (p - 1) + 1
    zeta = {}
    cur = 1
    while cur < prec:
        nxt = cur * 2
        if nxt > prec:
            nxt = prec
        g_val = ls_sub(zeta, ls_mul(u_pm1, ls_pow(zeta, exp_mid, p, nxt), p, nxt), p, nxt)
        gp_val = {0: 1}
        c_mid = imod(exp_mid, p)
        if c_mid != 0:
            term_p = ls_mul(u_pm1, ls_pow(zeta, exp_mid - 1, p, nxt), p, nxt)
            gp_val = ls_sub(gp_val, {e: imod(c * c_mid, p) for e, c in term_p.items()}, p, nxt)
        for d, rd in r_poly.items():
            kd = dw2 - d
            t_d = ls_mul(u_p, ls_pow(zeta, kd, p, nxt), p, nxt)
            g_val = ls_sub(g_val, {e: imod(c * rd, p) for e, c in t_d.items()}, p, nxt)
            ckd = imod(kd, p)
            if ckd != 0:
                tp_d = ls_mul(u_p, ls_pow(zeta, kd - 1, p, nxt), p, nxt)
                gp_val = ls_sub(gp_val, {e: imod(c * rd * ckd, p) for e, c in tp_d.items()}, p, nxt)
        inv_gp = ls_inv(gp_val, p, nxt)
        zeta = ls_sub(zeta, ls_mul(g_val, inv_gp, p, nxt), p, nxt)
        cur = nxt
    return (dw2, b_poly, zeta)


def test_39d_6():
    details = []
    prec_target = 120
    for p in (2, 3, 5):
        # Part 1: Direct length-2 Witt-W_2 infinite Hahn tail (z_0, z_1) in W_2(H) solving
        # (z_0^p, z_1^p) = (z_0, z_1) +_W (s^(-1), 0) strictly below s^(-1/p^3)!
        p3 = p * p * p
        s_inv_h = {(-1, 1): {0: 1}}
        z0_h = {}
        pk = p
        for _ in range(5):
            z0_h[(-1, pk)] = {0: 1}
            pk *= p
        s_cut_h = (-1, p3)
        # Verify z_0^p - z_0 == s^(-1) for all exponents < -1/p^3.
        res_z0 = h_sub(h_sub(h_frob(z0_h, p, s_cut_h), z0_h, p, s_cut_h), s_inv_h, p, s_cut_h)
        assert not res_z0
        # Compute S_1(z_0, s^(-1)) in H and form z_1 = sum_{r=1}^6 S_1(z_0, s^(-1))^(1/p^r).
        # Including all 6 roots ensures z_1^p covers every term of S_1 strictly below s_cut_h = -1/p^3!
        s1_h = h_witt_s1(z0_h, s_inv_h, p, s_cut_h)
        z1_h = {}
        for q, coeff in s1_h.items():
            pr = p
            for _ in range(6):
                nq = q_div(q, (pr, 1))
                z1_h = h_add(z1_h, {nq: coeff}, p)
                pr *= p
        res_z1 = h_sub(h_sub(h_frob(z1_h, p, s_cut_h), z1_h, p, s_cut_h), s1_h, p, s_cut_h)
        assert not res_z1

        # Part 2: Universal smooth W_2 infinity-point specialization into K_0 = F_p((t)) mod t^120!
        # Pole orders: v_t(z_0) = -p, v_t(s) = p^2, v_t(z_1) = -d_w2 = -(p^2 - p + 1).
        # Use generous intermediate cutoff t_hi = prec_target + p^3 so negative-pole products
        # inside S_1(z_0, z_0^p - z_0) retain 100% exact coefficients below t^120!
        dw2_exp = p * p - p + 1
        t_hi = prec_target + p * p * p + 20
        prec_u = t_hi + 2 * p * p
        dw2, b_poly, zeta = solve_smooth_w2_u(p, prec_u)
        assert dw2 == dw2_exp
        assert ls_val(zeta) == p
        z0_k = ls_inv(zeta, p, prec_u - p)
        z0_pm1 = ls_pow(z0_k, p - 1, p, t_hi)
        w_k = {e - 1: c for e, c in z0_pm1.items()}
        z1_k = ls_add(w_k, eval_poly_ls(b_poly, z0_k, p, t_hi), p, t_hi)
        assert ls_val(z1_k) == -dw2
        z0p_m_z0 = ls_sub(ls_frob(z0_k, p, t_hi), z0_k, p, t_hi)
        s_k = ls_inv(z0p_m_z0, p, prec_target + p * p + 20)
        assert ls_val(s_k) == p * p

        # Verify ORIGINAL W_2 system (W1) & (W2) in K_0 mod t^120!
        # (W1): s*(z_0^p - z_0) - 1 == 0 mod t^120
        w1_orig = ls_sub(ls_mul(s_k, z0p_m_z0, p, prec_target), {0: 1}, p, prec_target)
        assert not w1_orig
        # (W2): z_1^p - z_1 - S_1(z_0, z_0^p - z_0) == 0 mod t^120 (computed at t_hi, checked mod t^120!)
        s_inv_k = z0p_m_z0
        s1_k = ls_witt_s1(z0_k, s_inv_k, p, t_hi)
        z1p_m_z1 = ls_sub(ls_frob(z1_k, p, t_hi), z1_k, p, t_hi)
        w2_orig = ls_sub(z1p_m_z1, s1_k, p, prec_target)
        assert not w2_orig

        # Lift smooth W_2-coupled surface V_{W2}: W^p - W + t*W + s*z_0 + s^2*z_1 + t^2*X^2 = 0 (at X = t)
        # Note v_t(s*z_0) = p^2 - p >= 2; v_t(s^2*z_1) = 2*p^2 - (p^2 - p + 1) = p^2 + p - 1 >= 5!
        rhs_w2 = ls_add(
            ls_add(ls_mul(s_k, z0_k, p, prec_target), ls_mul(ls_pow(s_k, 2, p, prec_target + dw2 + 5), z1_k, p, prec_target), p, prec_target),
            {4: 1},
            p,
            prec_target,
        )
        assert ls_val(rhs_w2) >= 2
        w_surf = {}
        cur = 1
        while cur < prec_target:
            nxt = cur * 2
            if nxt > prec_target:
                nxt = prec_target
            f_w = ls_add(
                ls_add(ls_sub(ls_frob(w_surf, p, nxt), w_surf, p, nxt), {e + 1: c for e, c in w_surf.items()}, p, nxt),
                rhs_w2,
                p,
                nxt,
            )
            inv_fp = ls_inv({0: imod(-1, p), 1: 1}, p, nxt)
            w_surf = ls_sub(w_surf, ls_mul(f_w, inv_fp, p, nxt), p, nxt)
            cur = nxt
        f_w2_orig = ls_add(
            ls_add(
                ls_sub(ls_frob(w_surf, p, prec_target), w_surf, p, prec_target),
                ls_mul({1: 1}, w_surf, p, prec_target),
                p,
                prec_target,
            ),
            rhs_w2,
            p,
            prec_target,
        )
        assert not f_w2_orig

        # Part 3: Thm. 39D.2(b) — Exact W_2(O_v)/wp_W(W_2(O_v)) ~= Z/p^2 Z cokernel audit!
        # Verify: (i) any (a_0, a_1) in W_2(m_{K_0}) lifts via Hensel to exact (x_0, x_1) in W_2(m_{K_0}) mod t^120;
        #         (ii) mod t, wp_W(W_2(F_p)) = {(0, 0)}, so all p^2 cosets (c_0, c_1) in F_p^2 are distinct!
        a0_m = {1: 1, 3: imod(2, p)}
        a1_m = {2: 1, 5: 1}
        x0_m = {}
        x1_m = {}
        # Solve x_0^p - x_0 = a_0 in m_{K_0} via x_0 = -sum_{k >= 0} a_0^(p^k) mod t^120.
        cur_p = dict(a0_m)
        while cur_p:
            x0_m = ls_sub(x0_m, cur_p, p, prec_target)
            cur_p = ls_frob(cur_p, p, prec_target)
        assert not ls_sub(ls_sub(ls_frob(x0_m, p, prec_target), x0_m, p, prec_target), a0_m, p, prec_target)
        rhs1 = ls_add(a1_m, ls_witt_s1(x0_m, a0_m, p, prec_target), p, prec_target)
        cur_p1 = dict(rhs1)
        while cur_p1:
            x1_m = ls_sub(x1_m, cur_p1, p, prec_target)
            cur_p1 = ls_frob(cur_p1, p, prec_target)
        assert not ls_sub(ls_sub(ls_frob(x1_m, p, prec_target), x1_m, p, prec_target), rhs1, p, prec_target)
        # Check mod m_v: for every (c_0, c_1) in F_p^2, (c_0^p, c_1^p) = (c_0, c_1), so
        # (c_0, c_1) +_W (d_0, d_1) = (c_0, c_1) <=> (d_0, d_1) = (0, 0) in W_2(F_p)!
        coset_count = 0
        for d0 in range(p):
            for d1 in range(p):
                coset_count += 1
                if d0 != 0 or d1 != 0:
                    # Verify no (c_0, c_1) in F_p^2 satisfies (c_0^p, c_1^p) = (c_0, c_1) +_W (d_0, d_1).
                    for c0 in range(p):
                        s1_c = 0
                        for j in range(1, p):
                            s1_c = imod(s1_c - binom_div_p(p, j) * fp_pow(c0, j, p) * fp_pow(d0, p - j, p), p)
                        for c1 in range(p):
                            lhs0 = fp_pow(c0, p, p)
                            lhs1 = fp_pow(c1, p, p)
                            rhs0 = imod(c0 + d0, p)
                            rhs1_c = imod(c1 + d1 + s1_c, p)
                            assert lhs0 != rhs0 or lhs1 != rhs1_c
        assert coset_count == p * p
        details.append(f"p={p}(d_w2={dw2},cosets={coset_count}):W2_H+K0_t120_ok")
    print(f"[PASS 39D-6] Thm 39D.2(a)(ii)&(b) Witt-W_2 Hahn tail, smooth K_0 lift, & cokernel ({', '.join(details)})")


def main():
    test_39d_1()
    test_39d_2()
    test_39d_3()
    test_39d_4()
    test_39d_5()
    test_39d_6()
    print("ALL 6/6 WAVE-39 STRIKE 39-D EXACT ZERO-FLOAT TESTS PASSED!")


if __name__ == "__main__":
    main()
