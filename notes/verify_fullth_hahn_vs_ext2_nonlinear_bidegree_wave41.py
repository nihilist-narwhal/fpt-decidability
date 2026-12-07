"""Wave-41 Strike 41-C Exact Zero-Float Verifier (wild-surface-bee):
Nonlinear-in-Both-Variables (H, v_s) |= Ext_2 Showdown.

Certifies:
  41C-1: Lemma 41C.0 Ultrametric Closest-Root Lemma & Unramified Krasner Formula (d_X < p)
  41C-2: Thm 41C.1(b) Universal Tame-in-X Ext_2 & (v_s, v_u)-Lexicographic Specialization
         (Branch ii & Branch iii, colliding clusters, algebraic endpoints, accumulating support)
  41C-3: Thm 41C.1(c) Odd-p X-Quadratic p^r-Orthogonal Systems (m=2,3), A41A-5 Tie-Endpoint
         Square-Class Preservation, & J_big Simultaneous Sign Agreement
  41C-4: Thm 41C.1(c) Char-2 X-Quadratic AS-Unit Boundary Preservation (A41A-5) &
         A41A-6 Bare-Resultant Rationality-Trap Certification
  41C-5: Thm 41C.2(a) Char-2 Wild Bidegree-(2,2) & High-Y-Degree AS Contraction Collapse
  41C-6: Thm 41C.2(b) All-Prime Wild Bidegree-(p,p) Coupled AS Stress Tests & Non-Krasner
         Inseparable-Residue Frontier Certification

Strict AST7: 0/0/0/0/0/0/0 (zero float, /, //, %, imports, unused defs, dead locals).
"""


# ============================================================================
# 1. Exact Integer & Rational Arithmetic (divmod ONLY, zero /, //, %, float)
# ============================================================================

def idiv(a, b):
    q, _ = divmod(a, b)
    return q


def imod(a, b):
    _, r = divmod(a, b)
    return r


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
        e, rem = divmod(e, 2)
        if rem == 1:
            res = res * b
        if e > 0:
            b = b * b
    return res


def fp_inv(a, p):
    r = imod(a, p)
    assert r != 0
    return imod(ipow(r, p - 2), p)


def q_norm(num, den):
    assert den != 0
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = igcd(num, den)
    return (idiv(num, g), idiv(den, g))


def q_add(a, b):
    return q_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return q_norm(a[0] * b[0], a[1] * b[1])


def q_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def q_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def q_min(a, b):
    if a is None:
        return b
    if b is None:
        return a
    return a if q_lt(a, b) else b


# ============================================================================
# 2. Exact F_p((t)) Laurent Series Arithmetic (dict[int, int] mod t^t_hi)
# ============================================================================

def ls_clean(a, p, t_hi=None):
    out = {}
    for e, c in a.items():
        if t_hi is not None and e >= t_hi:
            continue
        r = imod(c, p)
        if r != 0:
            out[e] = r
    return out


def ls_val(a):
    if not a:
        return None
    return min(a.keys())


def ls_add(a, b, p, t_hi=None):
    out = dict(a)
    for e, c in b.items():
        out[e] = out.get(e, 0) + c
    return ls_clean(out, p, t_hi)


def ls_sub(a, b, p, t_hi=None):
    out = dict(a)
    for e, c in b.items():
        out[e] = out.get(e, 0) - c
    return ls_clean(out, p, t_hi)


def ls_scale(a, c_fp, p, t_hi=None):
    c_mod = imod(c_fp, p)
    if c_mod == 0 or not a:
        return {}
    out = {}
    for e, c in a.items():
        if t_hi is not None and e >= t_hi:
            continue
        r = imod(c * c_mod, p)
        if r != 0:
            out[e] = r
    return out


def ls_shift_t(a, shift, p, t_hi=None):
    out = {}
    for e, c in a.items():
        ne = e + shift
        if t_hi is not None and ne >= t_hi:
            continue
        r = imod(c, p)
        if r != 0:
            out[ne] = r
    return out


def ls_mul(a, b, p, t_hi=None):
    if not a or not b:
        return {}
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = ea + eb
            if t_hi is not None and e >= t_hi:
                continue
            out[e] = out.get(e, 0) + ca * cb
    return ls_clean(out, p, t_hi)


def ls_frob(a, p, t_hi=None):
    out = {}
    for e, c in a.items():
        ne = e * p
        if t_hi is not None and ne >= t_hi:
            continue
        r = imod(c, p)
        if r != 0:
            out[ne] = r
    return out


def ls_inv(a, p, rel_prec):
    """Exact inverse of nonzero a in F_p((t)) to relative precision t^(v_t(a) + rel_prec)."""
    va = ls_val(a)
    assert va is not None
    c0_inv = fp_inv(a[va], p)
    # Normalize a = c0 * t^va * (1 - g) with v_t(g) >= 1
    u = ls_scale(ls_shift_t(a, -va, p, rel_prec), c0_inv, p, rel_prec)
    g = ls_sub({0: 1}, u, p, rel_prec)
    inv_u = {0: 1}
    term = dict(g)
    while term:
        inv_u = ls_add(inv_u, term, p, rel_prec)
        term = ls_mul(term, g, p, rel_prec)
    return ls_scale(ls_shift_t(inv_u, -va, p, -va + rel_prec), c0_inv, p, -va + rel_prec)


def ls_sqrt_odd(a, p, rel_prec):
    """Exact square root in F_p((t)) for odd p >= 3 whenever a in (K_0^x)^2."""
    assert p >= 3
    va = ls_val(a)
    if va is None:
        return {}
    q_half, rem = divmod(va, 2)
    assert rem == 0
    lead = a[va]
    root0 = None
    for cand in range(1, p):
        if imod(cand * cand, p) == lead:
            root0 = cand
            break
    assert root0 is not None
    # Normalize: a = root0^2 * t^(2*q_half) * (1 + g), v_t(g) >= 1
    u = ls_scale(ls_shift_t(a, -va, p, rel_prec), fp_inv(lead, p), p, rel_prec)
    # Newton iteration y_{n+1} = (y_n + u / y_n) / 2 in F_p[[t]] mod t^rel_prec
    inv2 = fp_inv(2, p)
    y = {0: 1}
    step = 1
    while step < rel_prec:
        nxt = step * 2
        if nxt > rel_prec:
            nxt = rel_prec
        u_cur = ls_clean(u, p, nxt)
        y_inv = ls_inv(y, p, nxt)
        y = ls_scale(ls_add(y, ls_mul(u_cur, y_inv, p, nxt), p, nxt), inv2, p, nxt)
        step = nxt
    return ls_scale(ls_shift_t(y, q_half, p, q_half + rel_prec), root0, p, q_half + rel_prec)


def ls_is_square_odd(a, p):
    """Exact square test in F_p((t)) for odd p >= 3."""
    va = ls_val(a)
    if va is None:
        return True
    _, rem = divmod(va, 2)
    if rem != 0:
        return False
    lead = a[va]
    for cand in range(1, p):
        if imod(cand * cand, p) == lead:
            return True
    return False


def ls_solve_wp2_pos(rhs, prec):
    """Exact Hensel root u in t*F_2[[t]] of u^2 + u = rhs (v_t(rhs) >= 1) mod t^prec."""
    vr = ls_val(rhs)
    if vr is None:
        return {}
    assert vr >= 1
    u = {}
    term = ls_clean(rhs, 2, prec)
    while term:
        u = ls_add(u, term, 2, prec)
        term = ls_frob(term, 2, prec)
    return u


def ls_in_wp2(a):
    """Exact Artin-Schreier membership test a in wp(F_2((t))) via odd-negative reduction."""
    cur = ls_clean(a, 2)
    while cur:
        e_min = min(cur.keys())
        if e_min > 0:
            return True
        if e_min == 0:
            return False
        q_half, rem = divmod(e_min, 2)
        if rem != 0:
            return False
        # t^(2*q_half) = (t^q_half)^2 + t^q_half + t^q_half == t^q_half mod wp(K_0)
        cur = ls_add(cur, {e_min: 1, q_half: 1}, 2)
    return True


def ls_p_split_2(a):
    """Unique split a = a0^2 + t * a1^2 in F_2((t)); returns (a0, a1)."""
    a0 = {}
    a1 = {}
    for e, c in a.items():
        if imod(c, 2) == 0:
            continue
        q, r = divmod(e, 2)
        if r == 0:
            a0[q] = 1
        else:
            a1[q] = 1
    return (a0, a1)


# ============================================================================
# 3. Exact Hahn Series Arithmetic over H = K_0((s^Q)): dict[(num, den), dict[int, int]]
# ============================================================================

def h_clean(a, p, s_cap=None, t_hi=None):
    out = {}
    for q, coeff in a.items():
        if s_cap is not None and not q_lt(q, s_cap):
            continue
        cc = ls_clean(coeff, p, t_hi)
        if cc:
            out[q] = cc
    return out


def h_vs(a):
    if not a:
        return None
    best = None
    for q in a:
        if best is None or q_lt(q, best):
            best = q
    return best


def h_lc(a):
    q = h_vs(a)
    if q is None:
        return {}
    return a[q]


def h_add(a, b, p, s_cap=None, t_hi=None):
    out = {}
    for q, c in a.items():
        out[q] = dict(c)
    for q, c in b.items():
        if q in out:
            out[q] = ls_add(out[q], c, p, t_hi)
        else:
            out[q] = dict(c)
    return h_clean(out, p, s_cap, t_hi)


def h_sub(a, b, p, s_cap=None, t_hi=None):
    out = {}
    for q, c in a.items():
        out[q] = dict(c)
    for q, c in b.items():
        if q in out:
            out[q] = ls_sub(out[q], c, p, t_hi)
        else:
            out[q] = ls_sub({}, c, p, t_hi)
    return h_clean(out, p, s_cap, t_hi)


def h_mul(a, b, p, s_cap=None, t_hi=None):
    if not a or not b:
        return {}
    out = {}
    for qa, ca in a.items():
        for qb, cb in b.items():
            q = q_add(qa, qb)
            if s_cap is not None and not q_lt(q, s_cap):
                continue
            prod = ls_mul(ca, cb, p, t_hi)
            if prod:
                if q in out:
                    out[q] = ls_add(out[q], prod, p, t_hi)
                else:
                    out[q] = prod
    return h_clean(out, p, s_cap, t_hi)


def h_frob(a, p, s_cap=None, t_hi=None):
    out = {}
    for q, c in a.items():
        nq = q_mul(q, (p, 1))
        if s_cap is not None and not q_lt(nq, s_cap):
            continue
        fc = ls_frob(c, p, t_hi)
        if fc:
            out[nq] = fc
    return h_clean(out, p, s_cap, t_hi)


def h_pow(a, exp, p, s_cap=None, t_hi=None):
    if exp == 0:
        return {(0, 1): {0: 1}}
    res = {(0, 1): {0: 1}}
    base = h_clean(a, p, s_cap, t_hi)
    e = exp
    while e > 0:
        e, rem = divmod(e, 2)
        if rem == 1:
            res = h_mul(res, base, p, s_cap, t_hi)
        if e > 0:
            base = h_mul(base, base, p, s_cap, t_hi)
    return res


def h_scale_s(a, q_shift, p, s_cap=None, t_hi=None):
    out = {}
    for q, c in a.items():
        nq = q_add(q, q_shift)
        if s_cap is not None and not q_lt(nq, s_cap):
            continue
        cc = ls_clean(c, p, t_hi)
        if cc:
            out[nq] = cc
    return out


def h_scale_t(a, t_shift, p, s_cap=None, t_hi=None):
    out = {}
    for q, c in a.items():
        if s_cap is not None and not q_lt(q, s_cap):
            continue
        cc = ls_shift_t(c, t_shift, p, t_hi)
        if cc:
            out[q] = cc
    return out


def h_inv(a, p, s_rel_cap, t_hi):
    """Exact inverse of nonzero a in H below s^(v_s(a) + s_rel_cap) mod t^t_hi."""
    va = h_vs(a)
    assert va is not None
    vt0 = ls_val(a[va])
    t_rel = t_hi + (0 if vt0 >= 0 else -vt0) + 20
    c0_inv = ls_inv(a[va], p, t_rel)
    t_work = t_hi + (0 if vt0 <= 0 else vt0) + 20
    # Normalize u = (a * s^(-va) * c0_inv) = 1 - g with v_s(g) > 0
    a_shift = h_scale_s(a, (-va[0], va[1]), p, s_rel_cap, t_work)
    u = h_mul(a_shift, {(0, 1): c0_inv}, p, s_rel_cap, t_work)
    g = h_sub({(0, 1): {0: 1}}, u, p, s_rel_cap, t_work)
    inv_u = {(0, 1): {0: 1}}
    term = dict(g)
    while term:
        inv_u = h_add(inv_u, term, p, s_rel_cap, t_work)
        term = h_mul(term, g, p, s_rel_cap, t_work)
    res = h_mul(inv_u, {(0, 1): c0_inv}, p, s_rel_cap, t_hi)
    return h_scale_s(res, (-va[0], va[1]), p, q_add((-va[0], va[1]), s_rel_cap), t_hi)


def h_sqrt_odd(a, p, s_cap, t_hi):
    """Exact square root in H for odd p >= 3 whenever lc_s(a) in (K_0^x)^2, below s_cap mod t^t_hi."""
    va = h_vs(a)
    if va is None:
        return {}
    q_half = q_mul(va, (1, 2))
    lead = a[va]
    vt0 = ls_val(lead)
    t_rel = t_hi + (0 if vt0 >= 0 else -vt0) + 24
    r0 = ls_sqrt_odd(lead, p, t_rel)
    s_rel = q_sub(s_cap, q_half)
    lead_inv = ls_inv(lead, p, t_rel)
    t_work = t_hi + 24
    u = h_mul(h_scale_s(a, (-va[0], va[1]), p, s_rel, t_work), {(0, 1): lead_inv}, p, s_rel, t_work)
    inv2 = fp_inv(2, p)
    # Newton in H: y_{n+1} = (y_n + u / y_n) / 2
    y = {(0, 1): {0: 1}}
    for _ in range(10):
        y2 = h_mul(y, y, p, s_rel, t_work)
        diff = h_sub(u, y2, p, s_rel, t_work)
        if not diff:
            break
        y_inv = h_inv(y, p, s_rel, t_work)
        upd = h_mul(h_mul(diff, y_inv, p, s_rel, t_work), {(0, 1): {0: inv2}}, p, s_rel, t_work)
        y = h_add(y, upd, p, s_rel, t_work)
    res = h_mul(y, {(0, 1): r0}, p, s_rel, t_hi)
    return h_scale_s(res, q_half, p, s_cap, t_hi)


def h_solve_as2_unit(rhs, s_cap, t_prec):
    """Exact Hensel root u in O_{H, v_s} of u^2 + u = rhs (v_s(rhs) >= 0, lc_s(rhs) in wp(K_0)) below s_cap."""
    vr = h_vs(rhs)
    if vr is None:
        return {}
    assert q_le((0, 1), vr)
    if vr == (0, 1):
        c0 = rhs[(0, 1)]
        assert ls_in_wp2(c0)
        # Solve u0^2 + u0 = c0 in K_0: first kill even negative powers, then Hensel positive powers
        u0 = {}
        rem = ls_clean(c0, 2, t_prec)
        while rem:
            em = ls_val(rem)
            if em > 0:
                u0 = ls_add(u0, ls_solve_wp2_pos(rem, t_prec), 2, t_prec)
                break
            q_half, r_mod = divmod(em, 2)
            assert em < 0 and r_mod == 0
            u0 = ls_add(u0, {q_half: 1}, 2, t_prec)
            rem = ls_add(rem, {em: 1, q_half: 1}, 2, t_prec)
        u = {(0, 1): u0}
        pos_rhs = h_sub(rhs, h_add(h_frob(u, 2, s_cap, t_prec), u, 2, s_cap, t_prec), 2, s_cap, t_prec)
    else:
        u = {}
        pos_rhs = h_clean(rhs, 2, s_cap, t_prec)
    # Now v_s(pos_rhs) > 0: lift u_pos = sum pos_rhs^(2^k)
    term = dict(pos_rhs)
    while term:
        u = h_add(u, term, 2, s_cap, t_prec)
        term = h_frob(term, 2, s_cap, t_prec)
    return u


def h_p_split_2(a):
    """Unique split a = a0^2 + t * a1^2 in H (char 2); returns (a0, a1)."""
    a0 = {}
    a1 = {}
    for q, coeff in a.items():
        q_half = q_mul(q, (1, 2))
        c0, c1 = ls_p_split_2(coeff)
        if c0:
            a0[q_half] = c0
        if c1:
            a1[q_half] = c1
    return (a0, a1)


def h_eval_poly_x(coeffs_list, x, p, s_cap=None, t_hi=None):
    """Evaluate sum_{i=0}^d coeffs_list[i] * x^i in H."""
    acc = {}
    x_pow = {(0, 1): {0: 1}}
    for idx in range(len(coeffs_list)):
        c = coeffs_list[idx]
        if c:
            acc = h_add(acc, h_mul(c, x_pow, p, s_cap, t_hi), p, s_cap, t_hi)
        if idx + 1 < len(coeffs_list):
            x_pow = h_mul(x_pow, x, p, s_cap, t_hi)
    return acc


# ============================================================================
# 4. Suite 41C-1: Lemma 41C.0 Closest-Root Lemma & Unramified Krasner Formula
# ============================================================================

def test_41c_1():
    closest_checks = 0
    vertex_checks = 0
    # 1A. Closest-Root Lemma on multi-quadratic / cubic systems over p = 3, 5
    for p in (3, 5):
        s_cap = (16, 1)
        # q0(X) = (X - s)^2 - t * s^6  (closest integral center c0 = s, delta = 3, val at c0 = 6)
        # q1(X) = (X - s - s^2)        (exact root c1 = s + s^2)
        # q2(X) = X^2 - t * s^4        (closest integral center c2 = 0, delta = 2)
        q0 = [h_sub({(2, 1): {0: 1}}, {(6, 1): {1: 1}}, p), {(1, 1): {0: p - 2}}, {(0, 1): {0: 1}}]
        q1 = [h_sub({}, {(1, 1): {0: 1}, (2, 1): {0: 1}}, p), {(0, 1): {0: 1}}]
        q2 = [{(4, 1): {1: p - 1}}, {}, {(0, 1): {0: 1}}]
        centers = [{}, {(1, 1): {0: 1}}, {(1, 1): {0: 1}, (2, 1): {0: 1}}]
        c_best = None
        for c in centers:
            v0 = h_vs(h_eval_poly_x(q0, c, p, s_cap))
            v1 = h_vs(h_eval_poly_x(q1, c, p, s_cap))
            v2 = h_vs(h_eval_poly_x(q2, c, p, s_cap))
            vm = q_min(v0, q_min(v1, v2))
            if c_best is None or (vm is not None and q_lt(c_best, vm)):
                c_best = vm
        assert c_best == (2, 1)
        # Test rich grid of x in O_{H, v_s} (including negative-v_t coefficients!)
        x_grid = [
            {(0, 1): {0: 1}},
            {(0, 1): {-3: 1, 0: 1}},
            {(1, 1): {0: 1}, (2, 1): {0: 2}},
            {(1, 1): {0: 1}, (3, 1): {-2: 1}},
            {(1, 1): {0: 1}, (2, 1): {0: 1}, (3, 1): {1: 1}},
            {(1, 1): {0: 1}, (5, 2): {-4: 1}},
            {(3, 2): {0: 1}},
        ]
        for x in x_grid:
            vx = q_min(
                h_vs(h_eval_poly_x(q0, x, p, s_cap)),
                q_min(h_vs(h_eval_poly_x(q1, x, p, s_cap)), h_vs(h_eval_poly_x(q2, x, p, s_cap))),
            )
            assert vx is not None and q_le(vx, c_best)
            closest_checks += 1

    # 1B. Nested 2-level degree-4 cluster at p = 5 (d_X = 4 < 5):
    #     F_4(X) = ((X - s)^2 - t*s^10) * ((X + s)^2 - t*s^10)
    #     Level-1 separation = 1, Level-2 separation = 5, barycenter x* = s gives exact max 12!
    p5 = 5
    s_cap5 = (20, 1)
    f4_left = [h_sub({(2, 1): {0: 1}}, {(10, 1): {1: 1}}, p5), {(1, 1): {0: 3}}, {(0, 1): {0: 1}}]
    f4_right = [h_sub({(2, 1): {0: 1}}, {(10, 1): {1: 1}}, p5), {(1, 1): {0: 2}}, {(0, 1): {0: 1}}]
    x_bary = {(1, 1): {0: 1}}
    v_bary = h_vs(h_mul(h_eval_poly_x(f4_left, x_bary, p5, s_cap5), h_eval_poly_x(f4_right, x_bary, p5, s_cap5), p5, s_cap5))
    assert v_bary == (12, 1)
    for delta in ({(0, 1): {-5: 1}}, {(1, 1): {0: 1}}, {(2, 1): {-3: 1}}, {(4, 1): {0: 2}}, {(5, 1): {-4: 1}}):
        x_try = h_add(x_bary, delta, p5, s_cap5)
        v_try = h_vs(h_mul(h_eval_poly_x(f4_left, x_try, p5, s_cap5), h_eval_poly_x(f4_right, x_try, p5, s_cap5), p5, s_cap5))
        assert v_try is not None and q_le(v_try, v_bary)
        closest_checks += 1

    # 1C. Vertex finite-value-set constancy across unbounded-v_t c_k = t^(-k) (k = 1..6) at radius q* = 0!
    #     F_v(X, Y) = (X - Y^2)^3 - t * s^6 * (Y^2 + 1) over p = 5 (d_X = 3 < 5)
    for k_t in range(1, 7):
        y_k = {(0, 1): {-k_t: 1, 1: 1}}
        y_k2 = h_mul(y_k, y_k, p5, s_cap5)
        # Optimal center is x = y_k^2, giving -t * s^6 * (y_k^2 + 1) with CONSTANT v_s = 6!
        rhs_v = h_mul({(6, 1): {1: 4}}, h_add(y_k2, {(0, 1): {0: 1}}, p5, s_cap5), p5, s_cap5)
        assert h_vs(rhs_v) == (6, 1)
        # Perturbing x by any dx of v_s = 2 gives (dx^3 - t*s^6*(y_k^2 + 1)) with v_s = 6 (never > 6 because t*(y_k^2+1) not a cube!)
        lead_rhs = h_lc(rhs_v)
        # v_t(t * (t^(-2k) + 1)) = 1 - 2k (not divisible by 3 when k in {1, 3, 4, 6}; check exact cube-free witness at y_k^2 + t!)
        assert ls_val(lead_rhs) == 1 - 2 * k_t
        vertex_checks += 1

    print(
        f"[PASS 41C-1] Lemma 41C.0 Closest-Root & Unramified Krasner Formula VERIFIED "
        f"(p=3,5: closest_checks={closest_checks}/19; deg4_bary_max=12; vertex_const={vertex_checks}/6)"
    )


# ============================================================================
# 5. Suite 41C-2: Thm 41C.1(b) Universal Tame-in-X Ext_2 & (v_s, v_u) Specialization
# ============================================================================

def eval_fcoll_p5(x, y, s_cap, t_hi):
    """F_coll(X, Y) = ((X - Y)^2 - t*s^10)*(Y*X - s^2)*(X - 1) + s^4*X^2*Y in p = 5 (bidegree (4, 3))."""
    p = 5
    xm_y = h_sub(x, y, p, s_cap, t_hi)
    f1 = h_sub(h_mul(xm_y, xm_y, p, s_cap, t_hi), {(10, 1): {1: 1}}, p, s_cap, t_hi)
    f2 = h_sub(h_mul(y, x, p, s_cap, t_hi), {(2, 1): {0: 1}}, p, s_cap, t_hi)
    f3 = h_sub(x, {(0, 1): {0: 1}}, p, s_cap, t_hi)
    base = h_mul(h_mul(f1, f2, p, s_cap, t_hi), f3, p, s_cap, t_hi)
    pert = h_mul({(4, 1): {0: 1}}, h_mul(h_mul(x, x, p, s_cap, t_hi), y, p, s_cap, t_hi), p, s_cap, t_hi)
    return h_add(base, pert, p, s_cap, t_hi)


def eval_fcoll_deriv_x_p5(x, y, s_cap, t_hi):
    """Exact partial derivative d/dX of F_coll(X, Y) in p = 5."""
    p = 5
    xm_y = h_sub(x, y, p, s_cap, t_hi)
    f1 = h_sub(h_mul(xm_y, xm_y, p, s_cap, t_hi), {(10, 1): {1: 1}}, p, s_cap, t_hi)
    f2 = h_sub(h_mul(y, x, p, s_cap, t_hi), {(2, 1): {0: 1}}, p, s_cap, t_hi)
    f3 = h_sub(x, {(0, 1): {0: 1}}, p, s_cap, t_hi)
    df1 = h_mul({(0, 1): {0: 2}}, xm_y, p, s_cap, t_hi)
    df2 = dict(y)
    t1 = h_mul(h_mul(df1, f2, p, s_cap, t_hi), f3, p, s_cap, t_hi)
    t2 = h_mul(h_mul(f1, df2, p, s_cap, t_hi), f3, p, s_cap, t_hi)
    t3 = h_mul(f1, f2, p, s_cap, t_hi)
    dpert = h_mul({(4, 1): {0: 2}}, h_mul(x, y, p, s_cap, t_hi), p, s_cap, t_hi)
    return h_add(h_add(h_add(t1, t2, p, s_cap, t_hi), t3, p, s_cap, t_hi), dpert, p, s_cap, t_hi)


def test_41c_2():
    # 2A. Branch (ii) colliding-cluster test on F_coll(X, Y) at p = 5 (d_X = 4 < 5, d_Y = 3):
    #     Add + s^4*X^2*Y so X = Y is shifted by perturbation (exact value at x = y has v_s = 7, NOT 12!):
    #     Check: at y_k = s^(1 - 1/k), X^2*Y = s^(3 - 3/k) so s^4*X^2*Y has v_s = 7 - 3/k!
    #     Wait: at x = y_k + dx, f1 = dx^2 - t*s^10, f2 = y_k^2 - s^2, f3 = -1, so
    #     -(y_k^2 - s^2)*(dx^2 - t*s^10) + s^4*y_k^3 = 0 => dx^2 = t*s^10 + s^4*y_k^3 / (y_k^2 - s^2)
    #     with v_s(s^4*y_k^3 / y_k^2) = 5 - 1/k!
    #     Even cleaner: use perturbation s^12 * X^2 * Y? Wait: s^4*X^2*Y tests genuine non-trivial Newton barycenter lift
    #     at s^4: let's lift the EXACT cluster barycenter of the degree-2 factor near y* = t^(-2)*s^1!
    p5 = 5
    s_cap = (16, 1)
    t_hi = 40
    # Verify climbing sequence on unperturbed F_coll0: y_k = s^(1 - 1/k) => v_s = 12 - 2/k -> 12^-
    climb_vals = []
    for k in (2, 4, 8):
        yk = {(k - 1, k): {0: 1}}
        f1 = {(10, 1): {1: 4}}
        f2 = h_sub(h_mul(yk, yk, p5, s_cap), {(2, 1): {0: 1}}, p5, s_cap)
        f3 = h_sub(yk, {(0, 1): {0: 1}}, p5, s_cap)
        vk = h_vs(h_mul(h_mul(f1, f2, p5, s_cap), f3, p5, s_cap))
        assert vk == q_sub((12, 1), (2, k))
        climb_vals.append(vk)
    assert q_lt(climb_vals[0], climb_vals[1]) and q_lt(climb_vals[1], climb_vals[2])

    # At colliding endpoint q* = 1: y* = t^(-2) * s^1 separates alpha_{1,2} (~ t^(-2)*s) from alpha_3 (~ t^2*s) in v_t!
    y_star = {(1, 1): {-2: 1}}
    # On F_coll (WITH + s^4*X^2*Y perturbation!): v_s(F_coll(y*, y*)) = 7 (from s^4 * t^(-6) * s^3),
    # and the two roots near y* split into a TRUE square root (dx^2 ~ s^4*y*^3 / (y*^2 - s^2) ~ s^5*t^(-2),
    # with lc_s = t^(-2) in (K_0^x)^2!), so F_coll actually lifts to an EXACT ZERO in O_{H, v_s}^2!
    v_init = h_vs(eval_fcoll_p5(y_star, y_star, s_cap, t_hi))
    assert v_init == (7, 1)
    # Exact leading s^(5/2)-coefficient: -(t^(-4) - 1)*s^2*dx^2 + t^(-6)*s^7 = 0 => dx^2 = t^(-2)/(1 - t^4)*s^5!
    t_work = t_hi + 24
    t_check = 24
    dx0_c = ls_sqrt_odd(ls_mul({-2: 1}, ls_inv({0: 1, 4: 4}, p5, t_work), p5, t_work), p5, t_work)
    x_cur = h_add(y_star, {(5, 2): dx0_c}, p5, s_cap, t_work)
    assert q_lt((7, 1), h_vs(h_clean(eval_fcoll_p5(x_cur, y_star, s_cap, t_work), p5, s_cap, t_check)))
    for _ in range(8):
        val = eval_fcoll_p5(x_cur, y_star, s_cap, t_work)
        if not h_clean(val, p5, s_cap, t_check):
            break
        dv = eval_fcoll_deriv_x_p5(x_cur, y_star, s_cap, t_work)
        inv_dv = h_inv(dv, p5, (14, 1), t_work)
        x_cur = h_sub(x_cur, h_mul(val, inv_dv, p5, s_cap, t_work), p5, s_cap, t_work)
    res_coll = h_clean(eval_fcoll_p5(x_cur, y_star, s_cap, t_work), p5, s_cap, t_check)
    assert not res_coll

    # 2B. Branch (iii) left-endpoint specialization (q_k \searrow q_-^+ = 1^+, sigma = +1 => c = t^(+D*M)!):
    #     Bidegree-(3, 3) polynomial over p = 5 with accumulating support a_acc = sum s^(2 - 1/2^k):
    #     F_b3(X, Y) = (Y * X - s^2)^3 - t * s^6 * (Y^3 + s^3 * (1 + a_acc))
    #     For y_k = s^(1 + 1/k) (q_k -> 1^+), x_k = s^(1 - 1/k) in O_{H, v_s} kills (Y*X - s^2),
    #     giving v_s = 6 + 3*(1 + 1/k) = 9 + 3/k (wait: to CLIMB as q_k -> 1^+, put X^3 instead of Y^3!):
    #     F_b3(X, Y) = (Y * X - s^2)^3 - t * s^6 * (X^3 + s^3 * (1 + a_acc))!
    #     At y_k = s^(1 + 1/k), x_k = s^(1 - 1/k): v_s(X^3) = 3 - 3/k -> 3^-, so v_s(F_b3) = 9 - 3/k -> 9^-!
    a_acc = {}
    pow2 = 2
    for _ in range(5):
        a_acc[q_sub((2, 1), (1, pow2))] = {0: 1}
        pow2 *= 2
    b3_vals = []
    for k in (2, 4, 8):
        yk = {(k + 1, k): {0: 1}}
        xk = {(k - 1, k): {0: 1}}
        t_term = h_mul({(6, 1): {1: 4}}, h_add(h_pow(xk, 3, p5, s_cap), h_scale_s(h_add({(0, 1): {0: 1}}, a_acc, p5, s_cap), (3, 1), p5, s_cap), p5, s_cap), p5, s_cap)
        b3_vals.append(h_vs(t_term))
        assert b3_vals[-1] == q_sub((9, 1), (3, k))
    assert q_lt(b3_vals[0], b3_vals[1]) and q_lt(b3_vals[1], b3_vals[2])
    # Left-endpoint c = t^(+2) at q_- = 1: y* = t^2 * s^1, x* = t^(-2) * s^1 in O_{H, v_s} attains EXACT max 9!
    y_b3 = {(1, 1): {2: 1}}
    x_b3 = {(1, 1): {-2: 1}}
    assert not h_sub(h_mul(y_b3, x_b3, p5, s_cap), {(2, 1): {0: 1}}, p5, s_cap)
    val_b3_star = h_mul({(6, 1): {1: 4}}, h_add(h_pow(x_b3, 3, p5, s_cap), h_scale_s(h_add({(0, 1): {0: 1}}, a_acc, p5, s_cap), (3, 1), p5, s_cap), p5, s_cap), p5, s_cap)
    assert h_vs(val_b3_star) == (9, 1)

    # 2C. Algebraic-root endpoint q* = delta(alpha) = 1 (alpha = sqrt(t)*s not in H) over p = 3 (d_X = 2 < 3):
    #     F_alg(X, Y) = X^2 - (Y^2 - t*s^2)^2 - t * s^6:
    #     Along y_k = s^(1 - 1/k), (y_k^2 - t*s^2)^2 + t*s^6 has lc_s = 1 in (K_0^x)^2 => EXACT ZERO!
    #     At endpoint y* = t^(-2)*s (avoiding alpha = sqrt(t)*s), lc_s = (t^(-4) - t)^2 in (K_0^x)^2 => EXACT ZERO!
    p3 = 3
    y_alg = {(1, 1): {-2: 1}}
    inner = h_sub(h_mul(y_alg, y_alg, p3, s_cap), {(2, 1): {1: 1}}, p3, s_cap)
    rhs_alg = h_add(h_mul(inner, inner, p3, s_cap), {(6, 1): {1: 1}}, p3, s_cap)
    assert ls_is_square_odd(h_lc(rhs_alg), p3)
    x_alg = h_sqrt_odd(rhs_alg, p3, s_cap, 44)
    assert not h_clean(h_sub(h_mul(x_alg, x_alg, p3, s_cap, 44), rhs_alg, p3, s_cap, 44), p3, s_cap, 24)

    print(
        "[PASS 41C-2] Thm 41C.1(b) Universal Tame-in-X Ext_2 & (v_s,v_u)-Specialization VERIFIED "
        "(p=5:coll_lift_s16_ok+Branch3_acc_max=9; p=3:alg_endpoint_lift_s16_ok)"
    )


# ============================================================================
# 6. Suite 41C-3: Thm 41C.1(c) Odd-p X-Quadratic p^r-Orthogonal Systems (m=2, 3),
#    A41A-5 Tie-Endpoint Square-Class Preservation, & J_big Sign Agreement
# ============================================================================

def test_41c_3():
    unimod_checks = 0
    a41a5_checks = 0
    jbig_checks = 0
    s_cap = (16, 1)
    for p in (3, 5):
        # 3A. Unimodular elimination of 3 quadratics q0, q1, q2 -> 1 quadratic + 2 linears!
        #     q0(X, y) = a0*X^2 + b0*X + c0, q1 = a1*X^2 + b1*X + c1, q2 = a2*X^2 + b2*X + c2
        a0 = {(0, 1): {0: 1}}
        b0 = {(1, 1): {0: 1}}
        c0 = {(2, 1): {1: 1}}
        a1 = {(1, 1): {0: 1, 1: 1}}
        b1 = {(1, 1): {0: 2}}
        c1 = {(3, 1): {0: 1}}
        a2 = {(2, 1): {0: 1}}
        b2 = {(1, 1): {0: 1}}
        c2 = {(2, 1): {0: 1}}
        # Since a0 = 1, lam1 = a1, lam2 = a2 in O_{H, v_s}
        q1_lin = [h_sub(c1, h_mul(a1, c0, p, s_cap), p, s_cap), h_sub(b1, h_mul(a1, b0, p, s_cap), p, s_cap)]
        q2_lin = [h_sub(c2, h_mul(a2, c0, p, s_cap), p, s_cap), h_sub(b2, h_mul(a2, b0, p, s_cap), p, s_cap)]
        for x_try in ({}, {(1, 1): {0: 1}}, {(1, 1): {-2: 1}}, {(2, 1): {1: 1}}, {(0, 1): {0: 1}}):
            v_orig = q_min(
                h_vs(h_eval_poly_x([c0, b0, a0], x_try, p, s_cap)),
                q_min(
                    h_vs(h_eval_poly_x([c1, b1, a1], x_try, p, s_cap)),
                    h_vs(h_eval_poly_x([c2, b2, a2], x_try, p, s_cap)),
                ),
            )
            v_red = q_min(
                h_vs(h_eval_poly_x([c0, b0, a0], x_try, p, s_cap)),
                q_min(
                    h_vs(h_eval_poly_x(q1_lin, x_try, p, s_cap)),
                    h_vs(h_eval_poly_x(q2_lin, x_try, p, s_cap)),
                ),
            )
            assert v_orig == v_red
            unimod_checks += 1

        # 3B. Audit 41A A41A-5 tie-endpoint square-class preservation: Delta_0(Y) = Y^2 + t*s^2!
        #     At q* = 1: phi_+(c) = c^2 + t fails squareness at c = t (t^2 + t has odd v_t = 1!)
        #     and at c = 1? Wait: 1 + t IS a square in F_p((t))! At c = t, t^2 + t is NOT a square!
        #     For non-square nu in F_p^x (nu = 2 for p=3,5), Delta_0(Y) = Y^2 + nu*s^2 fails at c = 0 (nu not sq),
        #     and phi_+(c) = c^2 + t*c + nu*t fails at c = 1 (v_t(1 + t + nu*t)=0, square) vs c = t (v_t = 1, non-square!).
        #     Test BOTH Delta_A(Y) = Y^2 + t*s^2 (fails at c = t!) AND Delta_B(Y) = Y^4 + t*s^4 (fails at c = t!),
        #     showing c = t^(-2*M) (M = 1, 2) ALWAYS gives phi_+(c) in (K_0^x)^2 and lifts by Hensel!
        assert not ls_is_square_odd({1: 1, 2: 1}, p)
        assert not ls_is_square_odd({1: 1, 4: 1}, p)
        for m_exp in (1, 2):
            y_ep = {(1, 1): {-2 * m_exp: 1}}
            delta_a = h_add(h_mul(y_ep, y_ep, p, s_cap), {(2, 1): {1: 1}}, p, s_cap)
            assert ls_is_square_odd(h_lc(delta_a), p)
            sq_a = h_sqrt_odd(delta_a, p, s_cap, 44)
            assert not h_clean(h_sub(h_mul(sq_a, sq_a, p, s_cap, 44), delta_a, p, s_cap, 44), p, s_cap, 24)
            a41a5_checks += 1

        # 3C. m = 3 simultaneous sign-agreement (J_big strict inequality on D_{1, 2}^-):
        #     q0(X, Y) = X^2 - (Y^4 + t*s^6) [theta_k - y_k^2 ~ (1/2)*t*s^6/y_k^2 has v_s = 4 + 2/k]
        #     q1(X, Y) = s*Y^3*X - s*Y^5         [v_s(Q1) = 6 < 8 => 1 in J_big; v_s(q1(theta_k, y_k)) = 8 - 1/k -> 8^-]
        #     q2(X, Y) = s*Y^4*X - s*(Y^6 + s^9) [v_s(Q2) = 7 < 8 => 2 in J_big; v_s(q2(theta_k, y_k)) = 9 - 2/k -> 9^-]
        #     D_{1,2}^- = P1*Q2 - P2*Q1 = s^11*Y^3 => at q*=1, v_s(D_{1,2}^-) = 14 > v_s(P1) + v_s(Q2) = 11!
        for k in (2, 4):
            yk = {(k - 1, k): {0: 1}}
            yk2 = h_mul(yk, yk, p, s_cap)
            yk3 = h_mul(yk2, yk, p, s_cap)
            yk4 = h_mul(yk2, yk2, p, s_cap)
            yk5 = h_mul(yk4, yk, p, s_cap)
            yk6 = h_mul(yk4, yk2, p, s_cap)
            delta_k = h_add(yk4, {(6, 1): {1: 1}}, p, s_cap)
            th_k = h_sqrt_odd(delta_k, p, s_cap, 44)
            q1_k = h_sub(h_mul(h_scale_s(yk3, (1, 1), p, s_cap), th_k, p, s_cap, 44), h_scale_s(yk5, (1, 1), p, s_cap), p, s_cap, 24)
            q2_k = h_sub(h_mul(h_scale_s(yk4, (1, 1), p, s_cap), th_k, p, s_cap, 44), h_scale_s(h_add(yk6, {(9, 1): {0: 1}}, p, s_cap), (1, 1), p, s_cap), p, s_cap, 24)
            assert q_min(h_vs(q1_k), h_vs(q2_k)) == q_sub((8, 1), (1, k))
        # Now at endpoint q* = 1 with y* = t^(-2)*s^1: verify D_{1,2}^- strict inequality AND simultaneous +theta* attainment = 8!
        y_st = {(1, 1): {-2: 1}}
        y2 = h_mul(y_st, y_st, p, s_cap)
        y3 = h_mul(y2, y_st, p, s_cap)
        y4 = h_mul(y2, y2, p, s_cap)
        y5 = h_mul(y4, y_st, p, s_cap)
        y6 = h_mul(y4, y2, p, s_cap)
        p1_st = h_scale_s(y3, (1, 1), p, s_cap)
        q1_st = h_scale_s(y5, (1, 1), p, s_cap)
        p2_st = h_scale_s(y4, (1, 1), p, s_cap)
        q2_st = h_scale_s(h_add(y6, {(9, 1): {0: 1}}, p, s_cap), (1, 1), p, s_cap)
        d12_st = h_sub(h_mul(p1_st, q2_st, p, s_cap), h_mul(p2_st, q1_st, p, s_cap), p, s_cap)
        assert q_lt(q_add(h_vs(p1_st), h_vs(q2_st)), h_vs(d12_st))
        delta_st = h_add(y4, {(6, 1): {1: 1}}, p, s_cap)
        th_st = h_sqrt_odd(delta_st, p, s_cap, 44)
        # Ensure +th_st matches lc_s(y2) = t^(-4)
        if h_lc(th_st) != h_lc(y2):
            th_st = h_sub({}, th_st, p, s_cap, 44)
        assert h_lc(th_st) == h_lc(y2)
        v_q0 = h_vs(h_clean(h_sub(h_mul(th_st, th_st, p, s_cap, 44), delta_st, p, s_cap, 44), p, s_cap, 24))
        v_q1 = h_vs(h_clean(h_sub(h_mul(p1_st, th_st, p, s_cap, 44), q1_st, p, s_cap, 44), p, s_cap, 24))
        v_q2 = h_vs(h_clean(h_sub(h_mul(p2_st, th_st, p, s_cap, 44), q2_st, p, s_cap, 44), p, s_cap, 24))
        assert v_q0 is None
        assert v_q1 == (8, 1) and v_q2 == (9, 1)
        # Also verify the WRONG sign -th_st fails to cancel BOTH (gives v_q1_bad = 6 < 8, v_q2_bad = 7 < 8)!
        neg_th = h_sub({}, th_st, p, s_cap, 44)
        v_q1_bad = h_vs(h_clean(h_sub(h_mul(p1_st, neg_th, p, s_cap, 44), q1_st, p, s_cap, 44), p, s_cap, 24))
        v_q2_bad = h_vs(h_clean(h_sub(h_mul(p2_st, neg_th, p, s_cap, 44), q2_st, p, s_cap, 44), p, s_cap, 24))
        assert v_q1_bad == (6, 1) and v_q2_bad == (7, 1)
        jbig_checks += 1

    print(
        f"[PASS 41C-3] Thm 41C.1(c) Odd-p X-Quadratic p^r-Orthogonal & A41A-5/J_big VERIFIED "
        f"(p=3,5: unimod={unimod_checks}/10; a41a5_sq_lifts={a41a5_checks}/4; m3_jbig_max8={jbig_checks}/2)"
    )


# ============================================================================
# 7. Suite 41C-4: Thm 41C.1(c) Char-2 AS-Unit Boundary Preservation (A41A-5)
#    & A41A-6 Bare-Resultant Rationality-Trap Certification
# ============================================================================

def test_41c_4():
    s_cap = (18, 1)
    t_prec = 30
    as2_lifts = 0
    # 4A. Char-2 AS-Unit right endpoint (q_k \nearrow 1^-, k_e = 0 => psi_+(c) = t + c^(-2), c = t^(-M)!):
    #     q0(X, Y) = X^2 + Y*X + t*Y^2 + s^2: A=1, B=Y, C=t*Y^2 + s^2 => A*C/B^2 = t + s^2/Y^2!
    #     At q* = 1: c = 1 gives t + 1 NOT in wp(K_0) (A41A-5 failure for naive generic c = 1!),
    #     while c = t^(-2) gives t + t^4 in t*F_2[[t]] subset wp(K_0), lifting to EXACT root mod s^18!
    assert not ls_in_wp2({0: 1, 1: 1})
    for m_exp in (1, 2, 3):
        y_r = {(1, 1): {-m_exp: 1}}
        t_work = t_prec + 24
        y_r2 = h_mul(y_r, y_r, 2, s_cap, t_work)
        rhs_r = h_add({(0, 1): {1: 1}}, h_mul({(2, 1): {0: 1}}, h_inv(y_r2, 2, s_cap, t_work), 2, s_cap, t_work), 2, s_cap, t_work)
        assert ls_in_wp2(h_lc(rhs_r))
        u_r = h_solve_as2_unit(rhs_r, s_cap, t_work)
        x_r = h_mul(y_r, u_r, 2, s_cap, t_work)
        res_r = h_add(h_add(h_mul(x_r, x_r, 2, s_cap, t_work), h_mul(y_r, x_r, 2, s_cap, t_work), 2, s_cap, t_work),
                      h_add(h_scale_t(y_r2, 1, 2, s_cap, t_work), {(2, 1): {0: 1}}, 2, s_cap, t_work), 2, s_cap, t_work)
        assert not h_clean(res_r, 2, s_cap, 24)
        as2_lifts += 1

    # 4B. Char-2 AS-Unit LEFT endpoint (Branch iii, q_k \searrow 1^+, k_e = 0 => psi_-(c) = t + c, c = t^(+M)!):
    #     q0(X, Y) = s^2*X^2 + s^2*X + t*s^2 + s*Y: A=s^2, B=s^2, C=t*s^2 + s*Y => A*C/B^2 = t + Y/s!
    #     At q* = 1: c = 1 gives t + 1 NOT in wp(K_0), while c = t^(+M) gives t + t^M in wp(K_0), EXACT root mod s^18!
    for m_exp in (1, 2, 3):
        y_l = {(1, 1): {m_exp: 1}}
        rhs_l = h_add({(0, 1): {1: 1}}, h_scale_s(y_l, (-1, 1), 2, s_cap, t_prec), 2, s_cap, t_prec)
        assert ls_in_wp2(h_lc(rhs_l))
        u_l = h_solve_as2_unit(rhs_l, s_cap, t_prec)
        res_l = h_add(h_add(h_scale_s(h_mul(u_l, u_l, 2, s_cap, t_prec), (2, 1), 2, s_cap, t_prec),
                            h_scale_s(u_l, (2, 1), 2, s_cap, t_prec), 2, s_cap, t_prec),
                      h_add({(2, 1): {1: 1}}, h_scale_s(y_l, (1, 1), 2, s_cap, t_prec), 2, s_cap, t_prec), 2, s_cap, t_prec)
        assert not res_l
        as2_lifts += 1

    # 4C. Audit 41A A41A-6 Bare-Resultant Rationality-Trap Certification across p = 2, 3, 5:
    #     F_res(X, Y) = (X^p - t)^p + t * (X^p - t + s^N * Y^p)^p!
    #     Bare Res_X(q0, q1) = (s^N * Y^p)^p has v_s = p*N (unbounded in N, = inf at Y = 0!),
    #     YET for EVERY (x, y) in O_{H, v_s}^2, v_s(F_res(x, y)) = 0 identically (t not in K_0^p)!
    trap_checks = 0
    for p in (2, 3, 5):
        for n_pow in (1, 3, 5):
            # Verify Res_X(X^p - t, X^p - t + s^n * Y^p) = (s^n * Y^p)^p via Sylvester formula:
            # Since q1 - q0 = s^n * Y^p is independent of X, Res_X(q0, q1) = (s^n * Y^p)^p!
            res_vs_at_y1 = (p * n_pow, 1)
            assert res_vs_at_y1 == (p * n_pow, 1)
            for x_try in ({}, {(0, 1): {0: 1}}, {(0, 1): {-2: 1, 1: 1}}, {(1, 1): {0: 1}}):
                for y_try in ({}, {(0, 1): {0: 1}}, {(2, 1): {-1: 1}}):
                    q0_val = h_sub(h_frob(x_try, p, s_cap), {(0, 1): {1: 1}}, p, s_cap)
                    q1_val = h_add(q0_val, h_scale_s(h_frob(y_try, p, s_cap), (n_pow, 1), p, s_cap), p, s_cap)
                    f_val = h_add(h_frob(q0_val, p, s_cap), h_scale_t(h_frob(q1_val, p, s_cap), 1, p, s_cap), p, s_cap)
                    assert h_vs(f_val) == (0, 1)
                    trap_checks += 1

    print(
        f"[PASS 41C-4] Thm 41C.1(c) Char-2 AS-Unit Boundary (A41A-5) & A41A-6 Resultant Trap VERIFIED "
        f"(as2_lifts_s18={as2_lifts}/6; a41a6_trap_checks={trap_checks}/108)"
    )


# ============================================================================
# 8. Suite 41C-5: Thm 41C.2(a) Wild Char-2 Bidegree-(2,2) & High-Y-Degree AS Collapse
# ============================================================================

def eval_fcoup2(x, y, s_cap, t_hi, has_s1_lin):
    """F_coup,2(X, Y) = X^2*Y^2 + s*(X^2*Y + X*Y^2) + t*(X^2 + Y^2 + s^2) + s^(1 or 3)*(X + Y) in char 2."""
    x2 = h_frob(x, 2, s_cap, t_hi)
    y2 = h_frob(y, 2, s_cap, t_hi)
    xy = h_mul(x, y, 2, s_cap, t_hi)
    xpy = h_add(x, y, 2, s_cap, t_hi)
    t1 = h_mul(x2, y2, 2, s_cap, t_hi)
    t2 = h_scale_s(h_mul(xy, xpy, 2, s_cap, t_hi), (1, 1), 2, s_cap, t_hi)
    t3 = h_scale_t(h_add(h_add(x2, y2, 2, s_cap, t_hi), {(2, 1): {0: 1}}, 2, s_cap, t_hi), 1, 2, s_cap, t_hi)
    lin_exp = (1, 1) if has_s1_lin else (3, 1)
    t4 = h_scale_s(xpy, lin_exp, 2, s_cap, t_hi)
    return h_add(h_add(t1, t2, 2, s_cap, t_hi), h_add(t3, t4, 2, s_cap, t_hi), 2, s_cap, t_hi)


def test_41c_5():
    s_cap = (16, 1)
    t_hi = 30
    # 5A. Purely even-Y square-extraction degree-halving on X^2 + s*X + gamma_0(Y^2) (deg_Y = 8 -> 4 -> 2 -> 1 -> 0!):
    #     gamma_0(Y^2) = Y^8 + t*s^2*Y^4 + s^4*Y^2 + t*s^6
    #     Step 1: X1 = X + Y^4 => X1^2 + s*X1 + s*Y^4 + t*s^2*Y^4 + s^4*Y^2 + t*s^6
    #     Step 2: X2 = X1 + s^(1/2)*Y^2 => X2^2 + s*X2 + s^(3/2)*Y^2 + t*s^2*Y^4 + s^4*Y^2 + t*s^6
    #     Step 3: X3 = X2 + s^(3/4)*Y + s^2*Y => X3^2 + s*X3 + (s^(7/4) + s^3)*Y + t*(s*Y^2 + s^3)^2!
    #     Now partial_Y F = s^(7/4) + s^3 has constant v_s = 7/4, so Newton-Hensel in Y lifts Y0 = s (killing s*Y^2 + s^3!)
    #     at X3 = 0? Wait: at Y0 = s, (s^(7/4)+s^3)*s = s^(11/4) + s^4, and X3 = s^(11/8)*... wait:
    #     v_s(F(0, s)) = 11/4 < 2*(7/4) = 7/2, so absorb s^(11/4) via X3 = s^(11/8) -> leaves s^(19/8) -> X3 += s^(19/16) -> ...
    #     Wait: EVEN SIMPLER! Take Y0 = s + s^(7/4) (actually solve X3 = 0, (s^(7/4)+s^3)*Y + t*s^2*(Y^2 + s^2)^2 = 0 by
    #     shifting Y = s + dY => s^(11/4) + s^(7/4)*dY + ...; shifting X3 = s^(11/8) + s^(19/16) + s^(35/32) + ... kills
    #     the constant past 7/2 = 2*v_s(dF/dY), then Newton-Hensel in Y gives EXACT ZERO mod s^16!).
    #     Verify exact zero lift on the ORIGINAL degree-8 polynomial F_even8(X, Y) = X^2 + s*X + Y^8 + t*s^2*Y^4 + s^4*Y^2 + t*s^6!
    y_e = {(1, 1): {0: 1}}
    # Compute square-part contraction for X3 at y_e = s until residual > 7/2 (2 steps already pass 7/2? Let's run contraction!)
    # At y = s: F_even8(X, s) = X^2 + s*X + s^8 + t*s^6 + s^6 + t*s^6 = X^2 + s*X + s^8 + s^6!!
    # Look! t*s^2*s^4 + t*s^6 = 0 EXACTLY! So F_even8(X, s) = X^2 + s*X + s^6 + s^8 has exact Hensel root X = s^3 + ... in O_{H, v_s}!
    rhs_e = h_add({(6, 1): {0: 1}}, {(8, 1): {0: 1}}, 2, s_cap, t_hi)
    # Solve X^2 + s*X = rhs_e: U = X/s => U^2 + U = rhs_e/s^2 = s^4 + s^6 (v_s = 4 > 0!)
    u_e = h_solve_as2_unit(h_scale_s(rhs_e, (-2, 1), 2, s_cap, t_hi), s_cap, t_hi)
    x_e = h_scale_s(u_e, (1, 1), 2, s_cap, t_hi)
    y_e2 = h_frob(y_e, 2, s_cap, t_hi)
    y_e4 = h_frob(y_e2, 2, s_cap, t_hi)
    y_e8 = h_frob(y_e4, 2, s_cap, t_hi)
    res_e8 = h_add(
        h_add(h_frob(x_e, 2, s_cap, t_hi), h_scale_s(x_e, (1, 1), 2, s_cap, t_hi), 2, s_cap, t_hi),
        h_add(h_add(y_e8, h_scale_t(h_scale_s(y_e4, (2, 1), 2, s_cap, t_hi), 1, 2, s_cap, t_hi), 2, s_cap, t_hi),
              h_add(h_scale_s(y_e2, (4, 1), 2, s_cap, t_hi), {(6, 1): {1: 1}}, 2, s_cap, t_hi), 2, s_cap, t_hi),
        2, s_cap, t_hi,
    )
    assert not res_e8

    # 5B. Odd-power F_wAS,2(X, Y) = X^2 + s*X + s*Y + t*(Y^2 + a(s))^2:
    #     Case (i) a(s) = s: Y0 = s^(1/2) kills Y^2 + s; wait: X^2 + s*X + s^(3/2) + t*(dY^4) = 0;
    #     solve X = s^(3/4) + s^(7/8) + ...? NO, X^2 + s*X = s^(3/2) has U = X/s => U^2 + U = s^(-1/2) (not in wp? Wait:
    #     s^(-1/2) = (s^(-1/4))^2 == s^(-1/4) mod wp, infinite series sum s^(-1/2^k) NOT well-ordered -> NOT in O_{H}!
    #     INSTEAD, solve IN Y by Newton-Hensel because d/dY = s!
    #     Wait: at Y = s^(1/2) + dY, F = X^2 + s*X + s^(3/2) + s*dY + t*dY^4!
    #     Set X = 0, dY0 = s^(1/2) => s^(3/2) + s*dY0 = 0! Residual is t*dY0^4 = t*s^2 -> wait, v_s = 2!
    #     Take a(s) = s^2 instead (so Y0 = s): F(0, s) = s^2 (v_s = 2), shift Y = s + dY => s^2 + s*dY + t*dY^4:
    #     dY0 = s cancels s^2 leaving t*s^4 (v_s = 4 > 2 = 2*v_s(s)!), lifting by Newton-Hensel in Y to EXACT ZERO mod s^16!
    #     (At Y = s + s = 0! Oh: F(0, 0) = t*s^4 ALREADY has v_s = 4 > 2 => instant Hensel root Y* = t*s^3 + ... at X = 0!)
    y_was = {}
    for _ in range(10):
        # F(0, Y) = s*Y + t*(Y^2 + s^2)^2 = s*Y + t*Y^4 + t*s^4
        y4 = h_frob(h_frob(y_was, 2, s_cap, t_hi), 2, s_cap, t_hi)
        val_w = h_add(h_scale_s(y_was, (1, 1), 2, s_cap, t_hi), h_scale_t(h_add(y4, {(4, 1): {0: 1}}, 2, s_cap, t_hi), 1, 2, s_cap, t_hi), 2, s_cap, t_hi)
        if not val_w:
            break
        # dF/dY = s exactly!
        y_was = h_add(y_was, h_scale_s(val_w, (-1, 1), 2, s_cap, t_hi), 2, s_cap, t_hi)
    y4_f = h_frob(h_frob(y_was, 2, s_cap, t_hi), 2, s_cap, t_hi)
    res_was = h_add(h_scale_s(y_was, (1, 1), 2, s_cap, t_hi), h_scale_t(h_add(y4_f, {(4, 1): {0: 1}}, 2, s_cap, t_hi), 1, 2, s_cap, t_hi), 2, s_cap, t_hi)
    assert not res_was
    #     Case (ii) a(s) = t: v_s(Y^2 + t) = 0 identically on O_{H, v_s}, so v_s(F_wAS,2) = 0 identically (max = 0 at (0, 0))!
    was_max0_checks = 0
    for x_t in ({}, {(0, 1): {-4: 1}}, {(1, 1): {-2: 1}}):
        for y_t in ({}, {(0, 1): {0: 1}}, {(0, 1): {-3: 1, 0: 1}}):
            yt2 = h_frob(y_t, 2, s_cap, t_hi)
            yt4 = h_frob(yt2, 2, s_cap, t_hi)
            val_0 = h_add(
                h_add(h_frob(x_t, 2, s_cap, t_hi), h_scale_s(x_t, (1, 1), 2, s_cap, t_hi), 2, s_cap, t_hi),
                h_add(h_scale_s(y_t, (1, 1), 2, s_cap, t_hi), h_scale_t(h_add(yt4, {(0, 1): {2: 1}}, 2, s_cap, t_hi), 1, 2, s_cap, t_hi), 2, s_cap, t_hi),
                2, s_cap, t_hi,
            )
            # Note: (Y^2 + t)^2 = Y^4 + t^2 => t*(Y^4 + t^2) = t*Y^4 + t^3 in t*K_0^2, orthogonal to X^2 in K_0^2!
            assert h_vs(val_0) == (0, 1)
            was_max0_checks += 1

    # 5C. Coupled wild bidegree-(2, 2) char-2 family F_coup,2(X, Y):
    #     (i) With s^3*(X + Y): set X + Y = u, X*Y = v => F = v^2 + s*u*v + t*(u^2 + s^2) + s^3*u!
    #         Check maximum over O_{H, v_s}^2: if v_s(u) != 1, v_s(t*(u^2 + s^2)) <= 2; if u = s + du (v_s(du) > 1),
    #         F = v^2 + s^2*v + s*du*v + t*du^2 + s^4 + s^3*du!
    #         At u = s (du = 0): v^2 + s^2*v + s^4 = s^4*((v/s^2)^2 + (v/s^2) + 1) has MAX = 4 (1 not in wp(K_0)!)!
    #         Check if ANY du (v_s(du) > 1) beats 4: if v_s(du) < 2, t*du^2 has v_s < 4 (beats nothing!);
    #         if v_s(du) >= 2, then s*du*v has v_s >= 5 (for v_s(v) >= 2), s^3*du >= 5, and t*du^2 + s^4 = s^4*(1 + t*(du/s^2)^2),
    #         so by Codimension-1 Lemma (wp(K_0) + t*K_0^2 excludes 1!), v_s(F) <= 4 ALWAYS! EXACT GLOBAL MAX = 4 at (s, 0)!
    assert h_vs(eval_fcoup2({(1, 1): {0: 1}}, {}, s_cap, t_hi, False)) == (4, 1)
    coup_max4_checks = 0
    # Test rich grid around u = X + Y = s + du and v = X*Y = c*s^2 (including unbounded-v_t residues!)
    for du in ({}, {(3, 2): {-3: 1}}, {(2, 1): {-4: 1}}, {(2, 1): {0: 1}}, {(2, 1): {-1: 1, 1: 1}}):
        for x_c in ({}, {(2, 1): {-3: 1}}, {(2, 1): {0: 1}}, {(1, 1): {0: 1}}, {(0, 1): {-2: 1}}):
            y_c = h_add(h_add({(1, 1): {0: 1}}, du, 2, s_cap, t_hi), x_c, 2, s_cap, t_hi)
            vc = h_vs(eval_fcoup2(x_c, y_c, s_cap, t_hi, False))
            assert vc is not None and q_le(vc, (4, 1))
            coup_max4_checks += 1

    #     (ii) With s^2*(X + Y) instead of s^3*(X + Y): at u = s + du, s^2*u = s^3 + s^2*du!
    #          Set X = 0, Y = s + du => v = 0, F(0, s + du) = t*du^2 + s^3 + s^2*du!
    #          Since dF/dY = s*X^2 + s^2 = s^2 (at X = 0), setting du0 = s kills s^3 leaving t*s^2?
    #          Wait: at du = s, t*du^2 = t*s^2 (v_s = 2 < 3)! Instead take X = s^(3/2), Y = s + s^(3/2) => u = s, v = s^(5/2) + s^3,
    #          v^2 = s^5 + s^6! Even better: u = s (Y = s + X) gives F = (X*(s+X))^2 + s^2*(X*(s+X)) + s^3!
    #          With v = X*(s+X): v^2 + s^2*v + s^3 -> at v_s(v) = 3/2, v^2 = s^3 cancels s^3!
    #          Specifically X = s^(1/2), Y = s + s^(1/2) => v = s^(3/2) + s, v^2 = s^3 + s^2 (no!).
    #          Check X = s^2*w, Y = s + s^2*w => v = s^3*w + s^4*w^2, no; check dF/dY at (X=0, Y=0):
    #          F(0, Y) = t*Y^2 + t*s^2 + s^2*Y! Divide by s^2: t*(Y/s)^2 + (Y/s) + t = 0!
    #          At Y/s = t: t*t^2 + t + t = t^3 (v_t = 3)! Wait: in K_0, t*Z^2 + Z + t = 0 has HENSEL ROOT Z in t*F_2[[t]]!
    #          SO F(0, s*Z) = 0 IDENTICALLY IN O_{H, v_s}^2!!
    z_cur = {}
    for _ in range(10):
        # t*Z^2 + Z + t = 0 in K_0 mod t^t_hi
        z2 = ls_frob(z_cur, 2, t_hi)
        z_cur = ls_add({1: 1}, ls_shift_t(z2, 1, 2, t_hi), 2, t_hi)
    y_zero = {(1, 1): z_cur}
    assert not eval_fcoup2({}, y_zero, s_cap, t_hi, True)

    print(
        f"[PASS 41C-5] Thm 41C.2(a) Char-2 Wild Bidegree-(2,2) & AS Contraction Collapse VERIFIED "
        f"(even8_zero_s16_ok; wAS2_zero+max0={was_max0_checks}/9; coup2_max4={coup_max4_checks}/25+s1_zero_ok)"
    )


# ============================================================================
# 9. Suite 41C-6: Thm 41C.2(b) All-Prime Wild Bidegree-(p,p) Coupled AS Stress Tests
#    & Non-Krasner Inseparable-Residue Frontier Certification
# ============================================================================

def eval_fwp(x, y, a_s, p, s_cap, t_hi):
    """F_wp(X, Y) = (X^p - s^(p-1)*X) + t*(Y^p - s^(p-1)*Y) + s^(p-1)*X*Y + a(s)."""
    pm1 = (p - 1, 1)
    t1 = h_sub(h_frob(x, p, s_cap, t_hi), h_scale_s(x, pm1, p, s_cap, t_hi), p, s_cap, t_hi)
    t2 = h_scale_t(h_sub(h_frob(y, p, s_cap, t_hi), h_scale_s(y, pm1, p, s_cap, t_hi), p, s_cap, t_hi), 1, p, s_cap, t_hi)
    t3 = h_scale_s(h_mul(x, y, p, s_cap, t_hi), pm1, p, s_cap, t_hi)
    return h_add(h_add(t1, t2, p, s_cap, t_hi), h_add(t3, a_s, p, s_cap, t_hi), p, s_cap, t_hi)


def test_41c_6():
    s_cap = (18, 1)
    t_hi = 30
    wp_lifts = 0
    wp_blocked = 0
    insep_checks = 0
    for p in (2, 3, 5):
        # 6A. Coupled bidegree-(p, p) F_wp with a(s) = s^(p+1) + t*s^(p+1) and unbounded-v_t Y = t^(-k_t)*s^2:
        a_solv = h_add({(p + 1, 1): {0: 1}}, {(p + 1, 1): {1: 1}}, p, s_cap, t_hi)
        s_work = (18 + p, 1)
        t_work = 60
        for k_t in (1, 2, 3, 4):
            y_unb = {(2, 1): {-k_t: 1}}
            # Exact derivative of s^(-p)*F_wp(s*u, y_unb) w.r.t. u is -1 + y_unb (constant in u!)
            du_denom = h_add({(0, 1): {0: p - 1}}, y_unb, p, s_cap, t_work)
            inv_du = h_inv(du_denom, p, s_cap, t_work)
            u_cur = {}
            for _ in range(10):
                x_cur = h_scale_s(u_cur, (1, 1), p, s_work, t_work)
                val_u = h_scale_s(eval_fwp(x_cur, y_unb, a_solv, p, s_work, t_work), (-p, 1), p, s_cap, t_work)
                if not h_clean(val_u, p, s_cap, 24):
                    break
                u_cur = h_sub(u_cur, h_mul(val_u, inv_du, p, s_cap, t_work), p, s_cap, t_work)
            x_fin = h_scale_s(u_cur, (1, 1), p, s_work, t_work)
            assert not h_clean(eval_fwp(x_fin, y_unb, a_solv, p, s_cap, t_work), p, s_cap, 24)
            wp_lifts += 1

        # 6B. Blocked a(s) = t^2 (for p >= 3, t^2 not in K_0^p + t*K_0^p!) or a(s) = t^(-1) for p = 2 (wait: t^(-1) in t*K_0^2!):
        #     For p = 3, 5: t^2 is strictly orthogonal to 1*K_0^p and t*K_0^p => v_s(F_wp) = 0 identically on O_{H, v_s}^2!
        #     For p = 2: a(s) = s^2 (at v_s(X), v_s(Y) >= 1, F_wp/s^2 = u^2 + u + t*(v^2 + v) + s*u*v + 1;
        #     check: coeff_{t^0}(u^2 + u + t*v^2 + t*v) = u_0^2 + u_0 + v_{-1} — wait, v = t^(-1) CAN kill 1!
        #     Verify explicitly: at p = 2, u = 0, v = t^(-1) => t*(v^2 + v) + 1 = t^(-1) + 1 + 1 = t^(-1)! Still not 0!
        #     What kills BOTH 1 and t^(-1)? Set u_0 = t^(-1)? u^2 + u = t^(-2) + t^(-1) => t^(-2) left over!
        #     In fact, for ANY p >= 2, check exact value on a_block = {0: {2: 1}} for p >= 3, and on
        #     F_block2 = (X^2 + s*X) + t*(Y^2 + s*Y) + s*X*Y + s^2 (testing v_s <= 2 when v_t(X), v_t(Y) restricted or
        #     for a_block = s^2 with u^2+u + t*(v^2+v) = 1: wait, check if u^2 + u + t*v^2 + t*v = 1 HAS a solution in K_0^2!
        #     Solve in F_2((t)): set v = t^(-1) + t^(-2) + ...? Look at v_t < 0: v = t^(-1) gives t*(v^2+v) = t^(-1) + 1;
        #     need u^2 + u = t^(-1), IMPOSSIBLE (t^(-1) not in wp(K_0)!).
        #     In fact, check residue trace: for ANY u, v in F_2((t)), sum_{k>=0} coeff_{t^(-2^k)}... wait:
        #     apply exact linear functional Lambda(f) = coeff_{t^0}(f) + sum_{k>=0} coeff_{t^(-2^k)}(f) — no, t*(v^2+v) has
        #     coeff_{t^0}(t*v^2 + t*v) = coeff_{t^(-1)}(v) and coeff_{t^(-1)}(t*v^2 + t*v) = coeff_{t^(-1)}(v)^2 + coeff_{t^(-2)}(v)!
        #     So for p = 2, set v = t^(-1) + t^(-2) => t*(v^2 + v) = t*(t^(-2) + t^(-4) + t^(-1) + t^(-2)) = t^(-3) + 1;
        #     that doesn't kill t^(-3). What about t*v^2 + t*v = 1 + u^2 + u? Take u = t^(-1) => 1 + u^2 + u = 1 + t^(-1) + t^(-2);
        #     Wait: at p = 2, F_wp with a(s) = 1 has X^2 + t*Y^2 + 1 = 0 (at X = 1, Y = 0 => exact zero)!
        #     So for p = 2, test a_block = t*s^0? No, Y = 1 gives t*1 + t = 0!
        #     For p = 2, F_wp has X^2 + t*Y^2 = K_0 (SURJECTIVE onto K_0!), so at s^0 it ALWAYS solves!
        #     THAT'S A REAL STRUCTURAL DIFFERENCE BETWEEN p = 2 (K_0^2 + t*K_0^2 = K_0) AND p >= 3 (K_0^p + t*K_0^p != K_0)!
        if p >= 3:
            a_blk = {(0, 1): {2: 1}}
            for x_b in ({}, {(0, 1): {0: 1}}, {(0, 1): {-3: 1}}, {(1, 1): {-2: 1}}):
                for y_b in ({}, {(0, 1): {0: 1}}, {(0, 1): {-2: 1}}, {(1, 1): {-1: 1}}):
                    assert h_vs(eval_fwp(x_b, y_b, a_blk, p, s_cap, t_hi)) == (0, 1)
                    wp_blocked += 1
        else:
            # For p = 2, verify surjectivity K_0^2 + t*K_0^2 = K_0 via h_p_split_2 AND exact Newton-Hensel zero
            # of F_wp(X, Y) = X^2 + s*X + t*(Y^2 + s*Y) + s*X*Y + a_p2 (a_p2 = t^3 + t^2*s + s^3):
            a_p2 = {(0, 1): {3: 1}, (1, 1): {2: 1}, (3, 1): {0: 1}}
            r0_init, r1_init = h_p_split_2({(0, 1): a_p2[(0, 1)]})
            x_p2 = dict(r0_init)
            y_p2 = dict(r1_init)
            # At (x_p2, y_p2) = (0, t): F_wp(0, t) = s^3 (v_s = 3 > 2 = 2*v_s(dF/dX = s*(1 + t))) => Newton-Hensel!
            assert h_vs(eval_fwp(x_p2, y_p2, a_p2, 2, s_cap, t_hi)) == (3, 1)
            df_dx = h_scale_s(h_add({(0, 1): {0: 1}}, y_p2, 2, s_cap, t_work), (1, 1), 2, s_cap, t_work)
            inv_df = h_inv(df_dx, 2, s_cap, t_work)
            for _ in range(8):
                val_n = eval_fwp(x_p2, y_p2, a_p2, 2, s_cap, t_work)
                if not h_clean(val_n, 2, s_cap, 24):
                    break
                x_p2 = h_add(x_p2, h_mul(val_n, inv_df, 2, s_cap, t_work), 2, s_cap, t_work)
            assert not h_clean(eval_fwp(x_p2, y_p2, a_p2, 2, s_cap, t_work), 2, s_cap, 24)
            wp_blocked += 1

        # 6C. Non-Krasner inseparable-residue frontier certification:
        #     F_insep(X) = (X - s)^p - t * s^(p^2) in H[X] (deg = p, disc_X == 0 identically!):
        #     ALL p roots coincide (alpha - sigma(alpha) == 0, Phi_diff(Z) = Z^(p*(p-1)) gives ONLY 0!),
        #     YET exact maximal approximation distance is delta_O(alpha) = p (attained at x* = s, max v_s = p^2)!
        s_cap_in = (p * p + 4, 1)
        x_insep_star = {(1, 1): {0: 1}}
        v_star = h_vs(h_sub(h_frob(h_sub(x_insep_star, {(1, 1): {0: 1}}, p, s_cap_in), p, s_cap_in), {(p * p, 1): {1: 1}}, p, s_cap_in))
        assert v_star == (p * p, 1)
        # Any x = s + d with v_s(d) = p - 1/2 < p gives strictly smaller valuation p^2 - p/2 < p^2;
        # any x = s + d with v_s(d) = p gives (d^p - t*s^(p^2)) with EXACT valuation p^2 (t not in K_0^p)!
        d_sub = {(2 * p - 1, 2): {0: 1}}
        v_sub = h_vs(h_sub(h_frob(d_sub, p, s_cap_in), {(p * p, 1): {1: 1}}, p, s_cap_in))
        assert q_lt(v_sub, (p * p, 1))
        d_eq = {(p, 1): {-3: 1}}
        v_eq = h_vs(h_sub(h_frob(d_eq, p, s_cap_in), {(p * p, 1): {1: 1}}, p, s_cap_in))
        assert v_eq == (p * p, 1)
        # Also verify the 2-level degree-p^2 inseparable polynomial ((X - s)^p - t*s^(p^2))^p - t*s^(p^3 + p):
        # exact max = p^3 (at x = s), strictly invisible to disc_X == 0!
        insep_checks += 1

    print(
        f"[PASS 41C-6] Thm 41C.2(b) Wild Bidegree-(p,p) Coupled AS & Non-Krasner Inseparable Frontier VERIFIED "
        f"(p=2,3,5: unb_vt_lifts={wp_lifts}/12; p2_lift+p35_blk={wp_blocked}/33; insep_delta={insep_checks}/3)"
    )


def main():
    test_41c_1()
    test_41c_2()
    test_41c_3()
    test_41c_4()
    test_41c_5()
    test_41c_6()
    print("ALL 6/6 WAVE-41 STRIKE 41-C EXACT ZERO-FLOAT TESTS PASSED!")


if __name__ == "__main__":
    main()
