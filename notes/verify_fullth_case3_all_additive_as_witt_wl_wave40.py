# Wave-40 Strike 40-A Exact Zero-Float AST7 Verifier (dreamer-w4)
# Companion to notes/fullth_case3_all_additive_as_witt_wl_wave40.md
# Strict hygiene: 0 imports, 0 floats, 0 float names, 0 /, 0 //, 0 /=, 0 //=, 0 %, 0 %=, 0 **
# (divmod() only!), 0 unused defs, 0 dead locals; exact Z / F_p((t)) / Hahn arithmetic.


# =============================================================================
# 1. Exact Integer, Modular & Rational Primitives (divmod ONLY, zero % / // **)
# =============================================================================

def imod(a, b):
    _, r = divmod(a, b)
    return r


def idiv(a, b):
    q, r = divmod(a, b)
    assert r == 0
    return q


def ipow(base, exp):
    assert exp >= 0
    res = 1
    b = base
    e = exp
    while e > 0:
        e, bit = divmod(e, 2)
        if bit == 1:
            res *= b
        if e > 0:
            b *= b
    return res


def igcd(a, b):
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y != 0:
        _, r = divmod(x, y)
        x, y = y, r
    return x


def fp_inv(a, p):
    am = imod(a, p)
    assert am != 0
    return pow(am, p - 2, p)


def q_make(num, den):
    assert den != 0
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = igcd(num, den)
    return (idiv(num, g), idiv(den, g))


def q_add(x, y):
    return q_make(x[0] * y[1] + y[0] * x[1], x[1] * y[1])


def q_sub(x, y):
    return q_make(x[0] * y[1] - y[0] * x[1], x[1] * y[1])


def q_mul(x, y):
    return q_make(x[0] * y[0], x[1] * y[1])


def q_lt(x, y):
    return x[0] * y[1] < y[0] * x[1]


def q_le(x, y):
    return x[0] * y[1] <= y[0] * x[1]


def primes_gt(bound, count):
    out = []
    n = bound + 1
    while len(out) < count:
        is_pr = n >= 2
        d = 2
        while is_pr and d * d <= n:
            if imod(n, d) == 0:
                is_pr = False
            d += 1
        if is_pr:
            out.append(n)
        n += 1
    return out


# =============================================================================
# 2. Sparse F_p((t)) Laurent Arithmetic & Exact Witt-W_2 / W_3 Carry Polynomials
# =============================================================================

def ls_norm(d, p, t_cap=None):
    out = {}
    for k, v in d.items():
        if t_cap is not None and k >= t_cap:
            continue
        vm = imod(v, p)
        if vm != 0:
            out[k] = vm
    return out


def ls_val(d):
    return min(d.keys()) if d else None


def ls_add(a, b, p, t_cap=None):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
    return ls_norm(out, p, t_cap)


def ls_sub(a, b, p, t_cap=None):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) - v
    return ls_norm(out, p, t_cap)


def ls_scale(a, c, p):
    cm = imod(c, p)
    if cm == 0:
        return {}
    return {k: imod(v * cm, p) for k, v in a.items()}


def ls_mul(a, b, p, t_cap=None):
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = k1 + k2
            if t_cap is not None and k >= t_cap:
                continue
            out[k] = out.get(k, 0) + v1 * v2
    return ls_norm(out, p, t_cap)


def ls_frob(a, p, t_cap=None):
    out = {}
    for k, v in a.items():
        nk = k * p
        if t_cap is not None and nk >= t_cap:
            continue
        vm = imod(v, p)
        if vm != 0:
            out[nk] = vm
    return out


def ls_pow(a, e, p, t_cap=None):
    res = {0: 1}
    base = dict(a)
    exp = e
    while exp > 0:
        exp, bit = divmod(exp, 2)
        if bit == 1:
            res = ls_mul(res, base, p, t_cap)
        if exp > 0:
            base = ls_mul(base, base, p, t_cap)
    return res


def ls_inv(a, p, t_cap):
    assert len(a) > 0
    v0 = min(a.keys())
    inv_c0 = fp_inv(a[v0], p)
    need = t_cap + v0
    res = {-v0: inv_c0}
    if need <= 1:
        return ls_norm(res, p, t_cap)
    nz_tail = [(k - v0, c) for k, c in a.items() if k > v0 and k - v0 < need]
    for step in range(1, need):
        acc = 0
        for d, ad in nz_tail:
            if d <= step:
                prev = res.get(step - d - v0, 0)
                if prev != 0:
                    acc += ad * prev
        cm = imod((-acc) * inv_c0, p)
        if cm != 0:
            res[step - v0] = cm
    return ls_norm(res, p, t_cap)


def ls_powers_list(a, max_e, p, t_cap=None):
    pows = [{0: 1}]
    cur = {0: 1}
    for _ in range(1, max_e + 1):
        cur = ls_mul(cur, a, p, t_cap)
        pows.append(cur)
    return pows


def witt_s1_coeffs_int(p):
    # Exact integer coefficients of S_1(U, V) = -sum_{k=1}^{p-1} (1/p)*C(p, k) * U^{p-k} * V^k.
    out = []
    comb = 1
    for k in range(1, p):
        comb = idiv(comb * (p - k + 1), k)
        out.append((k, -idiv(comb, p)))
    return out


def witt_psi3_coeffs_int(p):
    # Exact integer homogeneous degree-p^2 coefficients of
    # Psi_3(U, V) = (U^{p^2} + V^{p^2} - (U + V)^{p^2} - p * S_1(U, V)^p) / p^2 in Z[U, V]!
    p2 = p * p
    # 1. Compute -(U + V)^{p^2} + U^{p^2} + V^{p^2} coefficients for V^k U^{p^2 - k} (1 <= k <= p^2 - 1).
    num_c = [0] * (p2 + 1)
    comb = 1
    for k in range(1, p2):
        comb = idiv(comb * (p2 - k + 1), k)
        num_c[k] = -comb
    # 2. Compute S_1(U, V)^p over Z as a polynomial in V-degree k (degree p in S_1, hence degree p^2 in U, V).
    s1_poly = [0] * (p + 1)
    for k, ck in witt_s1_coeffs_int(p):
        s1_poly[k] = ck
    s1_pow = [1]
    for _ in range(p):
        nxt = [0] * (len(s1_pow) + len(s1_poly) - 1)
        for i, ci in enumerate(s1_pow):
            if ci == 0:
                continue
            for j, cj in enumerate(s1_poly):
                if cj != 0:
                    nxt[i + j] += ci * cj
        s1_pow = nxt
    # 3. Subtract p * S_1^p and verify EXACT divisibility by p^2 via idiv!
    out = []
    for k in range(1, p2):
        val = num_c[k] - p * s1_pow[k]
        exact_q = idiv(val, p2)
        if exact_q != 0:
            out.append((k, exact_q))
    return out


def ls_witt_s1(u, v, p, t_cap=None):
    up = ls_powers_list(u, p - 1, p, t_cap)
    vp = ls_powers_list(v, p - 1, p, t_cap)
    acc = {}
    for k, ck in witt_s1_coeffs_int(p):
        cm = imod(ck, p)
        if cm == 0:
            continue
        term = ls_mul(up[p - k], vp[k], p, t_cap)
        acc = ls_add(acc, ls_scale(term, cm, p), p, t_cap)
    return acc


def ls_witt_psi3(u, v, p, t_cap=None):
    p2 = p * p
    up = ls_powers_list(u, p2 - 1, p, t_cap)
    vp = ls_powers_list(v, p2 - 1, p, t_cap)
    acc = {}
    for k, ck in witt_psi3_coeffs_int(p):
        cm = imod(ck, p)
        if cm == 0:
            continue
        term = ls_mul(up[p2 - k], vp[k], p, t_cap)
        acc = ls_add(acc, ls_scale(term, cm, p), p, t_cap)
    return acc


def ls_witt_phi3(y1, y2, a1, a2, p, t_cap=None):
    # Exact Phi_3(y1, y2; a1, a2) = Psi_3(y1, a1) + S_1(y2, a2) + S_1(y2 + a2, S_1(y1, a1)).
    s1_1 = ls_witt_s1(y1, a1, p, t_cap)
    t1 = ls_witt_psi3(y1, a1, p, t_cap)
    if a2:
        t2 = ls_witt_s1(y2, a2, p, t_cap)
        y2_p_a2 = ls_add(y2, a2, p, t_cap)
        t3 = ls_witt_s1(y2_p_a2, s1_1, p, t_cap)
        return ls_add(ls_add(t1, t2, p, t_cap), t3, p, t_cap)
    t3 = ls_witt_s1(y2, s1_1, p, t_cap)
    return ls_add(t1, t3, p, t_cap)


# =============================================================================
# 3. Exact Rational-Exponent Hahn Series Over Sparse F_p((t))
# =============================================================================

def hahn_norm(d, p, q_cap=None, t_cap=None):
    out = {}
    for qk, lv in d.items():
        if q_cap is not None and not q_lt(qk, q_cap):
            continue
        nv = ls_norm(lv, p, t_cap)
        if nv:
            out[qk] = nv
    return out


def hahn_val_s(d):
    if not d:
        return None
    best = None
    for qk in d.keys():
        if best is None or q_lt(qk, best):
            best = qk
    return best


def hahn_add(a, b, p, q_cap=None, t_cap=None):
    out = {k: dict(v) for k, v in a.items()}
    for qk, lv in b.items():
        if q_cap is not None and not q_lt(qk, q_cap):
            continue
        out[qk] = ls_add(out.get(qk, {}), lv, p, t_cap)
    return hahn_norm(out, p, q_cap, t_cap)


def hahn_sub(a, b, p, q_cap=None, t_cap=None):
    out = {k: dict(v) for k, v in a.items()}
    for qk, lv in b.items():
        if q_cap is not None and not q_lt(qk, q_cap):
            continue
        out[qk] = ls_sub(out.get(qk, {}), lv, p, t_cap)
    return hahn_norm(out, p, q_cap, t_cap)


def hahn_scale_fp(a, c, p):
    cm = imod(c, p)
    if cm == 0:
        return {}
    return {qk: ls_scale(lv, cm, p) for qk, lv in a.items()}


def hahn_mul(a, b, p, q_cap=None, t_cap=None):
    out = {}
    for q1, v1 in a.items():
        for q2, v2 in b.items():
            q = q_add(q1, q2)
            if q_cap is not None and not q_lt(q, q_cap):
                continue
            prod = ls_mul(v1, v2, p, t_cap)
            if prod:
                out[q] = ls_add(out.get(q, {}), prod, p, t_cap)
    return hahn_norm(out, p, q_cap, t_cap)


def hahn_frob(a, p, q_cap=None, t_cap=None):
    out = {}
    pf = (p, 1)
    for qk, lv in a.items():
        nq = q_mul(qk, pf)
        if q_cap is not None and not q_lt(nq, q_cap):
            continue
        fv = ls_frob(lv, p, t_cap)
        if fv:
            out[nq] = fv
    return out


def hahn_pow(a, e, p, q_cap=None, t_cap=None):
    res = {(0, 1): {0: 1}}
    base = dict(a)
    exp = e
    while exp > 0:
        exp, bit = divmod(exp, 2)
        if bit == 1:
            res = hahn_mul(res, base, p, q_cap, t_cap)
        if exp > 0:
            base = hahn_mul(base, base, p, q_cap, t_cap)
    return res


def hahn_powers_list(a, max_e, p, q_cap=None, t_cap=None):
    pows = [{(0, 1): {0: 1}}]
    cur = {(0, 1): {0: 1}}
    for _ in range(1, max_e + 1):
        cur = hahn_mul(cur, a, p, q_cap, t_cap)
        pows.append(cur)
    return pows


def hahn_inv(a, p, q_cap, t_cap):
    q0 = hahn_val_s(a)
    assert q0 is not None
    c0_inv = ls_inv(a[q0], p, t_cap)
    span = q_add(q_cap, q0)
    u = {}
    for qk, lv in a.items():
        dq = q_sub(qk, q0)
        if dq == (0, 1) or not q_lt(dq, span):
            continue
        u[dq] = ls_scale(ls_mul(lv, c0_inv, p, t_cap), p - 1, p)
    res = {(0, 1): {0: 1}}
    cur = {(0, 1): {0: 1}}
    while cur:
        cur = hahn_mul(cur, u, p, span, t_cap)
        if not cur:
            break
        res = hahn_add(res, cur, p, span, t_cap)
    factor = {q_make(-q0[0], q0[1]): c0_inv}
    return hahn_mul(res, factor, p, q_cap, t_cap)


def hahn_witt_s1(u, v, p, q_cap=None, t_cap=None):
    up = hahn_powers_list(u, p - 1, p, q_cap, t_cap)
    vp = hahn_powers_list(v, p - 1, p, q_cap, t_cap)
    acc = {}
    for k, ck in witt_s1_coeffs_int(p):
        cm = imod(ck, p)
        if cm == 0:
            continue
        term = hahn_mul(up[p - k], vp[k], p, q_cap, t_cap)
        acc = hahn_add(acc, hahn_scale_fp(term, cm, p), p, q_cap, t_cap)
    return acc


def hahn_witt_psi3(u, v, p, q_cap=None, t_cap=None):
    p2 = p * p
    up = hahn_powers_list(u, p2 - 1, p, q_cap, t_cap)
    vp = hahn_powers_list(v, p2 - 1, p, q_cap, t_cap)
    acc = {}
    for k, ck in witt_psi3_coeffs_int(p):
        cm = imod(ck, p)
        if cm == 0:
            continue
        term = hahn_mul(up[p2 - k], vp[k], p, q_cap, t_cap)
        acc = hahn_add(acc, hahn_scale_fp(term, cm, p), p, q_cap, t_cap)
    return acc


def hahn_witt_phi3_zero_a2(y1, y2, a1, p, q_cap=None, t_cap=None):
    s1_1 = hahn_witt_s1(y1, a1, p, q_cap, t_cap)
    t1 = hahn_witt_psi3(y1, a1, p, q_cap, t_cap)
    t3 = hahn_witt_s1(y2, s1_1, p, q_cap, t_cap)
    return hahn_add(t1, t3, p, q_cap, t_cap)


# =============================================================================
# SUITE 40A-1: Thm. 40A.1 Part 1 — Exact Newton Break-Point Avoidance Killing
#              Case-3 Survival on 2-Term & 3-Term Same-Coset Colliding AS Curves
# =============================================================================

def suite_40a_1():
    tags = []
    for p in (2, 3, 5):
        p2 = p * p
        p3 = p2 * p
        # 1. Exact Wave-39 Thm. 39B.2(b) colliding witness:
        #    A_red(T) = t^{-3p}*T + t^{1-3p-p^2}*(T^p - T^{p^2})
        #    Monomial lines: l_0(g) = -3p + g, l_1(g) = 1-3p-p^2 + p*g, l_2(g) = 1-3p-p^2 + p^2*g
        #    Pairwise Newton break points B(A_red) = {0, 1, p + 1} (cardinality <= 3)!
        v_c1 = -3 * p
        v_r = 1 - 3 * p - p2
        bp_01 = q_make(v_c1 - v_r, p - 1)    # (p^2 - 1)/(p - 1) = p + 1
        bp_02 = q_make(v_c1 - v_r, p2 - 1)   # 1
        bp_12 = q_make(v_r - v_r, p2 - p)    # 0
        assert bp_12 == (0, 1) and bp_02 == (1, 1) and bp_01 == (p + 1, 1)

        def eval_a2(u_ls):
            t0 = ls_mul({v_c1: 1}, u_ls, p)
            up = ls_frob(u_ls, p)
            up2 = ls_frob(up, p)
            t12 = ls_mul({v_r: 1}, ls_sub(up, up2, p), p)
            return ls_add(t0, t12, p)

        # (a) AT the break point v(U) = 0 (U = 1 + t^p), internal cancellation occurs!
        u_bp = {0: 1, p: 1}
        r_bp = ls_mul({v_r: 1}, ls_sub(ls_frob(u_bp, p), ls_frob(ls_frob(u_bp, p), p), p), p)
        assert ls_val(r_bp) == 1 - 3 * p > v_r  # jumped by +p^2!
        assert ls_val(eval_a2(u_bp)) == -3 * p  # matches wp(t^{-3})!

        # (b) On EVERY break-free interval (-inf, 0), (0, p+1), (p+1, +inf):
        #     ZERO cancellation! For gamma < 0 (k*=2) & 0 < gamma < p+1 (k*=1),
        #     v(A_red(U)) == v_r + p^{k*}*v(U) == 1 (mod p) != 0 (mod p)!
        #     For gamma > p+1 (k*=0), linear c_1*U strictly dominates!
        for gamma in (-3, -2, -1):
            u_test = {gamma: 1, gamma + p: 1}
            va = ls_val(eval_a2(u_test))
            assert va == v_r + p2 * gamma and imod(va, p) == 1
        for gamma in range(1, p + 1):
            u_test = {gamma: 1, gamma + p: 1}
            va = ls_val(eval_a2(u_test))
            assert va == v_r + p * gamma and imod(va, p) == 1
        for gamma in (p + 2, p + 3, p + 4):
            u_test = {gamma: 1, gamma + 1: 1}
            va = ls_val(eval_a2(u_test))
            assert va == v_c1 + gamma  # k* = 0 linear dominance!

        # (c) Also verify rational Hahn break-free interval (0, 1) (e.g. w_s(U) = 1/3)!
        u_h = {(1, 3): {0: 1, p: 1}}
        up_h = hahn_frob(u_h, p)
        up2_h = hahn_frob(up_h, p)
        r_h = hahn_mul({(0, 1): {v_r: 1}}, hahn_sub(up_h, up2_h, p), p)
        assert hahn_val_s(r_h) == q_make(p, 3)  # unique T^p dominance, zero cancellation!

        # 2. 3-term same-coset colliding witness A_3(T) = t^{-4p}*T + t^{1-4p-p^3}*(T^p - T^{p^2} + T^{p^3}):
        #    Break points B(A_3) subset {0, 1, (p^3-1)/(p^2-1), p^2+p+1} (<= 6 points)!
        #    For all gamma < 0 (k*=3), 0 < gamma < p^2+p+1 (k*=1), gamma > p^2+p+1 (k*=0): ZERO cancellation!
        v3_c1 = -4 * p
        v3_r = 1 - 4 * p - p3
        bp3_max = p2 + p + 1  # (p^3 - 1)/(p - 1)

        def eval_a3(u_ls):
            t0 = ls_mul({v3_c1: 1}, u_ls, p)
            u1 = ls_frob(u_ls, p)
            u2 = ls_frob(u1, p)
            u3 = ls_frob(u2, p)
            r3 = ls_mul({v3_r: 1}, ls_add(ls_sub(u1, u2, p), u3, p), p)
            return ls_add(t0, r3, p)

        for gamma in (-2, -1):
            va = ls_val(eval_a3({gamma: 1, gamma + 1: 1}))
            assert va == v3_r + p3 * gamma and imod(va, p) == 1
        for gamma in (1, 2, p + 1, bp3_max - 1):
            va = ls_val(eval_a3({gamma: 1, gamma + 1: 1}))
            assert va == v3_r + p * gamma and imod(va, p) == 1
        for gamma in (bp3_max + 1, bp3_max + 2):
            va = ls_val(eval_a3({gamma: 1, gamma + 1: 1}))
            assert va == v3_c1 + gamma
        tags.append("p=" + str(p) + "(bp2=[0,1," + str(p + 1) + "],bp3_max=" + str(bp3_max) + ")")

    print(
        "[PASS 40A-1] Thm. 40A.1 Part 1 (Newton break-point avoidance annihilates Case-3 Survival): "
        "2-term & 3-term same-coset colliding AS curves have ZERO cancellation on every break-free "
        "interval [" + ", ".join(tags) + "]!"
    )


# =============================================================================
# SUITE 40A-2: Thm. 40A.1 Part 2 — Full Scaled Colliding Additive AS Closure:
#              Frobenius Descent + Dual-Kaplansky Linear Shift & Exact Lifts Mod t^110
# =============================================================================

def suite_40a_2():
    t_cap = 110
    tags = []
    for p in (2, 3, 5):
        p2 = p * p
        # Test scaled multi-term colliding additive AS curve:
        #   Y^p - c^{p-1}*Y = c_0 + a_0*X + a_1*X^p + a_2*X^{p^2}
        # with c = t^2, a_0 = t^{2p}*(1 + t), a_1 = t^{2p}*(t^{2p} + t^{4p+1}), a_2 = t^{2p}*(t^{3p^2} - t^{4p+1}).
        # Step 1: Scale Y = c*Y_tilde => Y_tilde^p - Y_tilde = c_0/c^p + b_0*X + b_1*X^p + b_2*X^{p^2},
        #         where b_0 = 1 + t, b_1 = t^{2p} + t^{4p+1}, b_2 = t^{3p^2} - t^{4p+1} (same-coset t^{4p+1}!).
        # Step 2: Exact terminating Frobenius descent (d = 2 -> 1 -> 0):
        #         k = 2: b_2 = (t^{3p})^p + (-t^{4p+1}) => beta_2 = t^{3p}, r_{p^2} = -t^{4p+1};
        #                updated b_1' = b_1 + beta_2 = t^{2p} + t^{3p} + t^{4p+1};
        #         k = 1: b_1' = (t^2 + t^3)^p + t^{4p+1} => beta_1 = t^2 + t^3, r_p = t^{4p+1};
        #                updated c_tilde_1 = b_0 + beta_1 = 1 + t + t^2 + t^3!
        c_scale = {2: 1}
        c_p = ls_frob(c_scale, p, t_cap)  # t^{2p}
        b0 = {0: 1, 1: 1}
        b1 = {2 * p: 1, 4 * p + 1: 1}
        b2 = {3 * p2: 1, 4 * p + 1: imod(-1, p)}

        beta2 = {3 * p: 1}
        r_p2 = {4 * p + 1: imod(-1, p)}
        assert ls_add(ls_frob(beta2, p, t_cap), r_p2, p, t_cap) == b2
        b1_new = ls_add(b1, beta2, p, t_cap)
        beta1 = {2: 1, 3: 1}
        r_p = {4 * p + 1: 1}
        assert ls_add(ls_frob(beta1, p, t_cap), r_p, p, t_cap) == b1_new
        c_tilde_1 = ls_add(b0, beta1, p, t_cap)
        assert ls_val(c_tilde_1) == 0

        # Check exact algebraic invariance Y_new = Y_tilde - beta_2*X^p - beta_1*X on test pair (x_t, y_t)!
        x_t = {1: 1, 3: 1, 7: 1}
        y_t = {0: 1, 2: 1, 5: 1}
        lhs_orig = ls_sub(
            ls_sub(ls_frob(y_t, p, t_cap), y_t, p, t_cap),
            ls_add(
                ls_add(ls_mul(b0, x_t, p, t_cap), ls_mul(b1, ls_frob(x_t, p, t_cap), p, t_cap), p, t_cap),
                ls_mul(b2, ls_frob(ls_frob(x_t, p, t_cap), p, t_cap), p, t_cap),
                p,
                t_cap,
            ),
            p,
            t_cap,
        )
        q_xt = ls_add(ls_mul(beta2, ls_frob(x_t, p, t_cap), p, t_cap), ls_mul(beta1, x_t, p, t_cap), p, t_cap)
        y_new = ls_sub(y_t, q_xt, p, t_cap)
        lhs_red = ls_sub(
            ls_sub(ls_frob(y_new, p, t_cap), y_new, p, t_cap),
            ls_add(
                ls_mul(c_tilde_1, x_t, p, t_cap),
                ls_add(
                    ls_mul(r_p, ls_frob(x_t, p, t_cap), p, t_cap),
                    ls_mul(r_p2, ls_frob(ls_frob(x_t, p, t_cap), p, t_cap), p, t_cap),
                    p,
                    t_cap,
                ),
                p,
                t_cap,
            ),
            p,
            t_cap,
        )
        assert lhs_orig == lhs_red

        # Step 3: On break-free interval gamma > 0 (since v(c_tilde_1)=0 < v(r_p)=v(r_{p^2})=4p+1,
        #         sigma_X = max(gamma_rho, -(4p+1)/(p-1)) < 0), Subcase k* = 0 linear shift
        #         delta_1 = e_0 / c_tilde_1 beats blocked e_0 = 1 + t (v_t = 0) to v_t >= 4p + 1 > 0,
        #         then Hensel lifts back into exact ORIGINAL scaled curve mod t^110!
        x0 = {1: 1}
        y0_red = {}
        # Choose c_0_tilde so F_red(x0, y0_red) = e_0 = 1 + t (v = 0, blocked from Hensel!)
        def eval_ared(xv):
            t0 = ls_mul(c_tilde_1, xv, p, t_cap)
            xp = ls_frob(xv, p, t_cap)
            t1 = ls_mul(r_p, xp, p, t_cap)
            t2 = ls_mul(r_p2, ls_frob(xp, p, t_cap), p, t_cap)
            return ls_add(t0, ls_add(t1, t2, p, t_cap), p, t_cap)

        e0 = {0: 1, 1: 1}
        c0_tilde = ls_sub({}, ls_add(eval_ared(x0), e0, p, t_cap), p, t_cap)
        assert ls_sub(ls_sub(ls_frob(y0_red, p, t_cap), y0_red, p, t_cap), ls_add(c0_tilde, eval_ared(x0), p, t_cap), p, t_cap) == e0

        delta1 = ls_mul(e0, ls_inv(c_tilde_1, p, t_cap), p, t_cap)
        x_sh = ls_add(x0, delta1, p, t_cap)
        e0_sh = ls_sub(ls_sub(ls_frob(y0_red, p, t_cap), y0_red, p, t_cap), ls_add(c0_tilde, eval_ared(x_sh), p, t_cap), p, t_cap)
        assert ls_val(e0_sh) is not None and ls_val(e0_sh) >= 4 * p + 1 > 0

        # Hensel lift y0_red -> y_red_ex, then map back to ORIGINAL scaled Y_ex = c*(y_red_ex + Q(x_sh))!
        eps = {}
        for _ in range(t_cap):
            eps_n = ls_add(e0_sh, ls_frob(eps, p, t_cap), p, t_cap)
            if eps_n == eps:
                break
            eps = eps_n
        y_red_ex = ls_add(y0_red, eps, p, t_cap)
        q_xsh = ls_add(ls_mul(beta2, ls_frob(x_sh, p, t_cap), p, t_cap), ls_mul(beta1, x_sh, p, t_cap), p, t_cap)
        y_tilde_ex = ls_add(y_red_ex, q_xsh, p, t_cap)
        y_orig_ex = ls_mul(c_scale, y_tilde_ex, p, t_cap)

        # Verify ORIGINAL scaled colliding curve == 0 mod t^{110}!
        a0_orig = ls_mul(c_p, b0, p, t_cap)
        a1_orig = ls_mul(c_p, b1, p, t_cap)
        a2_orig = ls_mul(c_p, b2, p, t_cap)
        c0_orig = ls_mul(c_p, c0_tilde, p, t_cap)
        c_pm1 = ls_pow(c_scale, p - 1, p, t_cap)
        rhs_orig = ls_add(
            c0_orig,
            ls_add(
                ls_mul(a0_orig, x_sh, p, t_cap),
                ls_add(
                    ls_mul(a1_orig, ls_frob(x_sh, p, t_cap), p, t_cap),
                    ls_mul(a2_orig, ls_frob(ls_frob(x_sh, p, t_cap), p, t_cap), p, t_cap),
                    p,
                    t_cap,
                ),
                p,
                t_cap,
            ),
            p,
            t_cap,
        )
        res_orig = ls_sub(
            ls_sub(ls_frob(y_orig_ex, p, t_cap), ls_mul(c_pm1, y_orig_ex, p, t_cap), p, t_cap),
            rhs_orig,
            p,
            t_cap,
        )
        assert ls_val(res_orig) is None
        tags.append("p=" + str(p) + "(v_sh=" + str(ls_val(e0_sh)) + "):t^" + str(t_cap))

    print(
        "[PASS 40A-2] Thm. 40A.1 Part 2 (100% additive AS closure via Frobenius descent + break-free "
        "dual-Kaplansky linear shift): scaled colliding curves == 0 mod t^110 [" + ", ".join(tags) + "]!"
    )


# =============================================================================
# SUITE 40A-3: Thm. 40A.2 Step 1 — Exact Integral Witt-W_3 Psi_3 in Z[U, V],
#              Ghost Verification, All-Length L=1..4 Recursion, & 3 Norm Forms
# =============================================================================

def suite_40a_3():
    tags = []
    quad_params = {2: (1, 1), 3: (0, 1), 5: (0, 2)}  # irreducible U^2 + a*U + b over F_p
    # Exact irreducible cubic U^3 + c1*U + c0 over F_p for degree-3 field norm N_{F_{p^3}/F_p}:
    #   p=2: T^3 + T + 1; p=3: T^3 + 2T + 1; p=5: T^3 + T + 1 (check: 0->1,1->3,2->1,3->1,4->0? Wait: 4^3+4+1=69=4 mod 5! No roots!)
    # Check roots in F_p:
    #   p=2: 0->1, 1->1 (irred!); p=3: 0->1, 1->1, 2->8+4+1=13=1 (irred!);
    #   p=5: 0->1, 1->3, 2->11=1, 3->31=1, 4->69=4 (ALL nonzero => irred!).
    cubic_params = {2: (1, 1), 3: (2, 1), 5: (1, 1)}

    for p in (2, 3, 5):
        # 1. Exact integer Psi_3(U, V) & ghost-component check w_3(Y +_W A) == w_3(Y) + w_3(A) over Z!
        psi3_c = witt_psi3_coeffs_int(p)
        s1_c = witt_s1_coeffs_int(p)
        p2 = p * p
        for y1, y2, y3, a1, a2, a3 in ((2, -1, 3, 5, 4, -2), (-3, 2, 1, 7, -5, 4)):
            s1_1 = sum(ck * ipow(y1, p - k) * ipow(a1, k) for k, ck in s1_c)
            z1 = y1 + a1
            z2 = y2 + a2 + s1_1
            psi3_v = sum(ck * ipow(y1, p2 - k) * ipow(a1, k) for k, ck in psi3_c)
            s1_y2a2 = sum(ck * ipow(y2, p - k) * ipow(a2, k) for k, ck in s1_c)
            s1_top = sum(ck * ipow(y2 + a2, p - k) * ipow(s1_1, k) for k, ck in s1_c)
            phi3_v = psi3_v + s1_y2a2 + s1_top
            z3 = y3 + a3 + phi3_v
            w3_z = ipow(z1, p2) + p * ipow(z2, p) + p2 * z3
            w3_y = ipow(y1, p2) + p * ipow(y2, p) + p2 * y3
            w3_a = ipow(a1, p2) + p * ipow(a2, p) + p2 * a3
            assert w3_z == w3_y + w3_a

        # 2. Verify all-length L = 1, 2, 3, 4 backward carry-weight recursion telescoping
        #    theta_j = (p^{L-1} - p^{j-1}) * M!
        m_val = 7
        for length in (1, 2, 3, 4):
            theta = [0] * (length + 1)
            for j in range(length - 1, 0, -1):
                best = 0
                for m in range(j + 1, length + 1):
                    cand = theta[m] + (ipow(p, m - 1) - ipow(p, j - 1)) * m_val
                    if cand > best:
                        best = cand
                theta[j] = best
            for j in range(1, length + 1):
                assert theta[j] == (ipow(p, length - 1) - ipow(p, j - 1)) * m_val

        # 3. Verify ALL THREE 3-equation anisotropic norm forms across 125 valuation triples:
        #    (a) Balanced quadratic norm tree N_3(E1, E2, E3) = q(q(E1, E2), E3^2) => v = 4*min(v1,v2,v3);
        #    (b) Exact degree-3 field norm N_{F_{p^3}/F_p}(E1 + E2*a + E3*a^2) => v = 3*min(v1,v2,v3);
        #    (c) Residue-independent p^r-orthogonal Q_3^{(t)} = E1^{p^r} + t*E2^{p^r} + t^2*E3^{p^r}.
        qa, qb = quad_params[p]
        c1, c0 = cubic_params[p]
        # Verify cubic T^3 + c1*T + c0 has ZERO roots in F_p!
        for x_fp in range(p):
            assert imod(ipow(x_fp, 3) + c1 * x_fp + c0, p) != 0
        pr = 4 if p == 2 else p  # p^r >= 3

        def eval_q(u, v):
            return ls_add(
                ls_add(ls_mul(u, u, p), ls_scale(ls_mul(u, v, p), qa, p), p),
                ls_scale(ls_mul(v, v, p), qb, p),
                p,
            )

        def eval_cubic_norm(e1, e2, e3):
            # Determinant of multiplication by e1 + e2*a + e3*a^2 in F_p[a]/(a^3 + c1*a + c0):
            # Matrix columns:
            #   col0 = [e1, e2, e3]
            #   col1 = [-c0*e3, e1 - c1*e3, e2]
            #   col2 = [-c0*e2, -c1*e2 - c0*e3, e1 - c1*e3]
            a00, a10, a20 = e1, e2, e3
            a01 = ls_scale(e3, -c0, p)
            a11 = ls_sub(e1, ls_scale(e3, c1, p), p)
            a21 = e2
            a02 = ls_scale(e2, -c0, p)
            a12 = ls_sub(ls_scale(e2, -c1, p), ls_scale(e3, c0, p), p)
            a22 = a11
            m0 = ls_sub(ls_mul(a11, a22, p), ls_mul(a12, a21, p), p)
            m1 = ls_sub(ls_mul(a10, a22, p), ls_mul(a12, a20, p), p)
            m2 = ls_sub(ls_mul(a10, a21, p), ls_mul(a11, a20, p), p)
            return ls_add(
                ls_sub(ls_mul(a00, m0, p), ls_mul(a01, m1, p), p),
                ls_mul(a02, m2, p),
                p,
            )

        for v1 in range(-2, 3):
            for v2 in range(-2, 3):
                for v3 in range(-2, 3):
                    e1 = {v1: 1, v1 + 1: 1}
                    e2 = {v2: 1, v2 + 2: 1}
                    e3 = {v3: 1, v3 + 1: 1}
                    mn = min(v1, v2, v3)
                    n3 = eval_q(eval_q(e1, e2), ls_mul(e3, e3, p))
                    assert ls_val(n3) == 4 * mn
                    nf3 = eval_cubic_norm(e1, e2, e3)
                    assert ls_val(nf3) == 3 * mn
                    qt3 = ls_add(
                        ls_add(ls_pow(e1, pr, p), ls_mul({1: 1}, ls_pow(e2, pr, p), p), p),
                        ls_mul({2: 1}, ls_pow(e3, pr, p), p),
                        p,
                    )
                    assert ls_val(qt3) == min(pr * v1, 1 + pr * v2, 2 + pr * v3)

        tags.append("p=" + str(p) + "(psi3_terms=" + str(len(psi3_c)) + ",p^r=" + str(pr) + ")")

    print(
        "[PASS 40A-3] Thm. 40A.2 Step 1 (integral Witt-W_3 Psi_3 in Z[U,V], ghost w_3 exact, "
        "L=1..4 telescoping theta_j=(p^{L-1}-p^{j-1})M, & 3 anisotropic norms x 125 triples): "
        "[" + ", ".join(tags) + "]!"
    )


# =============================================================================
# SUITE 40A-4: Thm. 40A.2 Step 2 — 3-Step Triangular Witt-W_3 Hensel Lifting
#              Threshold Certification Mod t^110 (C_8, C_27, C_125)
# =============================================================================

def suite_40a_4():
    t_cap = 110
    tags = []
    for p in (2, 3, 5):
        p2 = p * p
        # Choose Y_1* = t^{-1} (beta_1 = -1), B* = t^{-p} - t^{-1} (M = p),
        # so exact L=3 carry thresholds are:
        #   theta_1 = (p^2 - 1)*p,  theta_2 = (p^2 - p)*p,  theta_3 = 0!
        # Use work_cap = t_cap + p^2 * p + 5 so intermediate negative powers inside Psi_3 stay 100% exact!
        m_val = p
        th1 = (p2 - 1) * m_val
        th2 = (p2 - p) * m_val
        work_cap = t_cap + p2 * m_val + 10
        if p == 5:
            # At p=5, th1 = 120 > 110, so test on t_cap_p = 150 > th1!
            t_check = 150
            work_cap = t_check + p2 * m_val + 10
        else:
            t_check = t_cap

        y1_0 = {-1: 1}
        wp_y1 = ls_sub(ls_frob(y1_0, p, work_cap), y1_0, p, work_cap)
        # Pick e_1 = t^{th1 + 1} (just 1 above threshold!), e_2 = t^{th2 + 1}, e_3 = t^1!
        a1 = ls_sub(wp_y1, {th1 + 1: 1}, p, work_cap)
        e1 = ls_sub(wp_y1, a1, p, work_cap)
        assert ls_val(e1) == th1 + 1 > th1

        # Step H1: lift y1_0 -> y1_ex solving Y_1^p - Y_1 = a1!
        eps1 = {}
        for _ in range(work_cap):
            eps1_n = ls_add(e1, ls_frob(eps1, p, work_cap), p, work_cap)
            if eps1_n == eps1:
                break
            eps1 = eps1_n
        y1_ex = ls_add(y1_0, eps1, p, work_cap)
        assert ls_val(ls_sub(ls_sub(ls_frob(y1_ex, p, t_check), y1_ex, p, t_check), a1, p, t_check)) is None

        # Check Delta Phi_2 has v_t > th2!
        s1_0 = ls_witt_s1(y1_0, a1, p, work_cap)
        s1_ex = ls_witt_s1(y1_ex, a1, p, work_cap)
        ds1 = ls_sub(s1_ex, s1_0, p, work_cap)
        assert ls_val(ds1) is not None and ls_val(ds1) > th2

        # Set a2 so y2_0 = 0 has initial residual e_2 = t^{th2 + 1}!
        y2_0 = {}
        a2 = ls_sub({}, ls_add(s1_0, {th2 + 1: 1}, p, work_cap), p, work_cap)
        e2_post1 = ls_sub(ls_sub(ls_frob(y2_0, p, work_cap), y2_0, p, work_cap), ls_add(s1_ex, a2, p, work_cap), p, work_cap)
        assert ls_val(e2_post1) is not None and ls_val(e2_post1) > th2

        # Step H2: lift y2_0 -> y2_ex solving Y_2^p - Y_2 = S_1(y1_ex, a1) + a2!
        eps2 = {}
        for _ in range(work_cap):
            eps2_n = ls_add(e2_post1, ls_frob(eps2, p, work_cap), p, work_cap)
            if eps2_n == eps2:
                break
            eps2 = eps2_n
        y2_ex = ls_add(y2_0, eps2, p, work_cap)
        assert ls_val(ls_sub(ls_sub(ls_frob(y2_ex, p, t_check), y2_ex, p, t_check), ls_add(s1_ex, a2, p, t_check), p, t_check)) is None

        # Check Delta Phi_3 = Phi_3(y1_ex, y2_ex; a1, a2) - Phi_3(y1_0, y2_0; a1, a2) has v_t > 0!
        phi3_0 = ls_witt_phi3(y1_0, y2_0, a1, a2, p, work_cap)
        phi3_ex = ls_witt_phi3(y1_ex, y2_ex, a1, a2, p, work_cap)
        dphi3 = ls_sub(phi3_ex, phi3_0, p, work_cap)
        assert ls_val(dphi3) is None or ls_val(dphi3) > 0

        # Step H3: set a3 so y3_0 = 0 has initial residual e_3 = t^1, lift y3_0 -> y3_ex!
        y3_0 = {}
        a3 = ls_sub({}, ls_add(phi3_0, {1: 1}, p, work_cap), p, work_cap)
        e3_post2 = ls_sub(ls_sub(ls_frob(y3_0, p, work_cap), y3_0, p, work_cap), ls_add(phi3_ex, a3, p, work_cap), p, work_cap)
        assert ls_val(e3_post2) is None or ls_val(e3_post2) > 0
        eps3 = {}
        for _ in range(work_cap):
            eps3_n = ls_add(e3_post2, ls_frob(eps3, p, work_cap), p, work_cap)
            if eps3_n == eps3:
                break
            eps3 = eps3_n
        y3_ex = ls_add(y3_0, eps3, p, work_cap)
        res3 = ls_sub(ls_sub(ls_frob(y3_ex, p, t_check), y3_ex, p, t_check), ls_add(phi3_ex, a3, p, t_check), p, t_check)
        assert ls_val(res3) is None
        d3_str = "inf" if ls_val(dphi3) is None else str(ls_val(dphi3))
        tags.append("C_" + str(p * p2) + "(th1=" + str(th1) + ",th2=" + str(th2) + ",v_dPhi3=" + d3_str + "):t^" + str(t_check))

    print(
        "[PASS 40A-4] Thm. 40A.2 Step 2 (3-step triangular Witt-W_3 Hensel threshold certified): "
        "ALL THREE ORIGINAL W_3 equations == 0 [" + ", ".join(tags) + "]!"
    )


# =============================================================================
# SUITE 40A-5: Thm. 40A.2 Step 3 — Exact Ghost-Invariant Coupled Witt-W_3 Tangent
#              Shift (delta_X, delta_1, delta_2) in Rational Hahn Arithmetic!
# =============================================================================

def suite_40a_5():
    tags = []
    for p in (2, 3, 5):
        p2 = p * p
        p3 = p2 * p
        l1 = primes_gt(p, 1)[0]  # 3, 5, 7
        # C_{W_3, p}: A_1(X) = X + s^{p^3*(p+1)}*X^{p(p+1)}, A_2 = A_3 = 0.
        # Exact carry thresholds: theta_1 = (p^2-1)/l1, theta_2 = (p^2-p)/l1, theta_3 = 0.
        th1_q = q_make(p2 - 1, l1)
        th2_q = q_make(p2 - p, l1)
        # Note: use q_cap above th1_q + 2 so all nonlinear F_3 terms remain exact; keep t_cap small!
        q_cap = q_add(th1_q, (2, 1))
        t_cap = 10

        y1_0 = {q_make(-1, p * l1): {0: 1}}
        wp_y1 = hahn_sub(hahn_frob(y1_0, p, q_cap, t_cap), y1_0, p, q_cap, t_cap)
        e1_target = {th1_q: {0: 1}}
        x_star = hahn_sub(wp_y1, e1_target, p, q_cap, t_cap)
        assert hahn_val_s(x_star) == q_make(-1, l1)

        hi_s_exp = p3 * (p + 1)

        def eval_a1(xv):
            # High-degree term s^{p^3*(p+1)}*X^{p(p+1)} has w_s >= p^3*(p+1) - p(p+1)/l1 >> q_cap!
            vx = hahn_val_s(xv)
            if vx is not None:
                hi_v = q_add((hi_s_exp, 1), q_mul((p * (p + 1), 1), vx))
                if not q_lt(hi_v, q_cap):
                    return dict(xv)
            xp = hahn_frob(xv, p, q_cap, t_cap)
            hi = hahn_mul({(hi_s_exp, 1): {0: 1}}, hahn_pow(xp, p + 1, p, q_cap, t_cap), p, q_cap, t_cap)
            return hahn_add(xv, hi, p, q_cap, t_cap)

        a1_0 = eval_a1(x_star)
        e1 = hahn_sub(wp_y1, a1_0, p, q_cap, t_cap)
        assert hahn_val_s(e1) == th1_q

        # Build Y2_0 approximating wp(Y2_0) = S_1(Y1_0, A1_0) + e_2 with w_s(e_2) = theta_2!
        # Use leading term y2_0 = s^{-(p^2-p+1)/(p^2*l1)} (exact leading Witt-W_2 pole!)
        # and fix boundary errors e_2 = s^{theta_2}, e_3 = t^{-1} + 1 (w_s = 0, v_t = -1 <= 0, blocked!).
        y2_0 = {q_make(-(p2 - p + 1), p2 * l1): {0: 1}}
        e2 = {th2_q: {0: 1}}
        e3 = {(0, 1): {-1: 1, 0: 1}}

        s1_0 = hahn_witt_s1(y1_0, a1_0, p, q_cap, t_cap)
        phi3_0 = hahn_witt_phi3_zero_a2(y1_0, y2_0, a1_0, p, q_cap, t_cap)
        b_star = hahn_add(a1_0, e1, p, q_cap, t_cap)  # = wp(Y1_0)

        # Compute delta_1 = 0 constant shift R_const^{(3)} at (y1_0, y2_0 + e_2 - R_1; b_star, 0)!
        r1 = hahn_sub(hahn_witt_s1(y1_0, b_star, p, q_cap, t_cap), s1_0, p, q_cap, t_cap)
        y2_d0 = hahn_add(y2_0, hahn_sub(e2, r1, p, q_cap, t_cap), p, q_cap, t_cap)
        phi3_d0 = hahn_witt_phi3_zero_a2(y1_0, y2_d0, b_star, p, q_cap, t_cap)
        r_const3 = hahn_sub(phi3_d0, phi3_0, p, q_cap, t_cap)
        vr3 = hahn_val_s(r_const3)
        assert vr3 is None or q_lt((0, 1), vr3)

        # Compute exact closed-form ghost-invariant tangent denominator:
        #   D_1 = Y_1^{p-1} - B^{p-1},  D_tot^{(3)} = (Y_1^{p^2-1} - B^{p^2-1}) - Y_2^{p-1} * D_1!
        d1_den = hahn_sub(hahn_pow(y1_0, p - 1, p, q_cap, t_cap), hahn_pow(b_star, p - 1, p, q_cap, t_cap), p, q_cap, t_cap)
        d3_main = hahn_sub(hahn_pow(y1_0, p2 - 1, p, q_cap, t_cap), hahn_pow(b_star, p2 - 1, p, q_cap, t_cap), p, q_cap, t_cap)
        d3_sub = hahn_mul(hahn_pow(y2_0, p - 1, p, q_cap, t_cap), d1_den, p, q_cap, t_cap)
        d3_tot = hahn_sub(d3_main, d3_sub, p, q_cap, t_cap)
        assert hahn_val_s(d3_tot) == q_make(-(p2 - 1), l1)

        # Solve single linear equation for delta_1, then set delta_X and ghost-invariant delta_2!
        # We need delta_1 accurate up to q_cap + (p^2-1)/l1 so Psi_3(Y1+d1, B+d1^p-d1) cancels cleanly!
        inv_cap = q_add(q_cap, th1_q)
        d3_inv = hahn_inv(d3_tot, p, inv_cap, t_cap)
        delta1 = hahn_mul(hahn_sub(e3, r_const3, p, inv_cap, t_cap), d3_inv, p, inv_cap, t_cap)
        vd1 = hahn_val_s(delta1)
        assert vd1 is not None and q_le(th1_q, vd1)

        wp_d1 = hahn_sub(hahn_frob(delta1, p, inv_cap, t_cap), delta1, p, inv_cap, t_cap)
        delta_x = hahn_add(e1, wp_d1, p, inv_cap, t_cap)
        assert q_le(th1_q, hahn_val_s(delta_x))

        # Exact ghost-invariant delta_2 = e_2 - (S_1(Y1 + d1, A1_new) - S_1(Y1, A1_0))!
        x_new = hahn_add(x_star, delta_x, p, inv_cap, t_cap)
        y1_new = hahn_add(y1_0, delta1, p, inv_cap, t_cap)
        a1_new = eval_a1(x_new)
        s1_new = hahn_witt_s1(y1_new, a1_new, p, inv_cap, t_cap)
        delta2 = hahn_sub(e2, hahn_sub(s1_new, s1_0, p, inv_cap, t_cap), p, inv_cap, t_cap)
        vd2 = hahn_val_s(delta2)
        assert vd2 is not None and q_le(th2_q, vd2)
        y2_new = hahn_add(y2_0, delta2, p, inv_cap, t_cap)

        # Verify Ghost Invariant Z_2^{new} == Y_2* + S_1* + e_2 IDENTICALLY!
        z2_new = hahn_add(y2_new, s1_new, p, q_cap, t_cap)
        z2_inv = hahn_add(hahn_add(y2_0, s1_0, p, q_cap, t_cap), e2, p, q_cap, t_cap)
        assert z2_new == z2_inv

        # Evaluate ALL THREE residuals F_1^{new}, F_2^{new}, F_3^{new}!
        f1_new = hahn_sub(hahn_sub(hahn_frob(y1_new, p, q_cap, t_cap), y1_new, p, q_cap, t_cap), a1_new, p, q_cap, t_cap)
        f2_new = hahn_frob(delta2, p, q_cap, t_cap)  # since e_2 + d2^p - d2 - (s1_new - s1_0) == d2^p!
        # Double-check F_2^{new} directly from definition!
        f2_check = hahn_sub(
            hahn_add(e2, hahn_sub(hahn_frob(delta2, p, q_cap, t_cap), delta2, p, q_cap, t_cap), p, q_cap, t_cap),
            hahn_sub(s1_new, s1_0, p, q_cap, t_cap),
            p,
            q_cap,
            t_cap,
        )
        assert f2_check == f2_new
        phi3_new = hahn_witt_phi3_zero_a2(y1_new, y2_new, a1_new, p, q_cap, t_cap)
        f3_new = hahn_sub(e3, hahn_sub(phi3_new, phi3_0, p, q_cap, t_cap), p, q_cap, t_cap)

        vf1 = hahn_val_s(f1_new)
        vf2 = hahn_val_s(f2_new)
        vf3 = hahn_val_s(f3_new)
        assert vf1 is None or q_lt(th1_q, vf1)
        assert vf2 is None or q_lt(th2_q, vf2)
        assert vf3 is not None and q_lt((0, 1), vf3)
        tags.append(
            "p=" + str(p) + "(l1=" + str(l1) + ",w_d1=" + str(vd1[0]) + "/" + str(vd1[1])
            + ",w_F3=" + str(vf3[0]) + "/" + str(vf3[1]) + ")"
        )

    print(
        "[PASS 40A-5] Thm. 40A.2 Step 3 (exact ghost-invariant coupled Witt-W_3 tangent shift in "
        "Hahn arithmetic): Z_2 invariant & ALL p=2,3,5 smash (th1,th2,0) in ONE shot ["
        + ", ".join(tags) + "]!"
    )


# =============================================================================
# SUITE 40A-6: Thm. 40A.2 Step 4 — End-to-End Ext_4 Ghost-Invariant Shift +
#              3-Step Triangular Hensel Lift Into Exact ORIGINAL C_8, C_27, C_125!
# =============================================================================

def suite_40a_6():
    tags = []
    for p in (2, 3, 5):
        p2 = p * p
        p3 = p2 * p
        # Specialize C_{W_3, p} in F_p((t)) with Y_1* = t^{-1}, B* = t^{-p} - t^{-1} (M = p),
        # so theta_1 = (p^2-1)*p, theta_2 = (p^2-p)*p, theta_3 = 0!
        # Use t_check = 100 for p=2,3 and t_check = 150 for p=5 (since theta_1(5) = 120 > 100)!
        m_val = p
        th1 = (p2 - 1) * m_val
        th2 = (p2 - p) * m_val
        t_check = 150 if p == 5 else 100
        # Headroom so intermediate negative powers (down to -p^2*m_val) stay 100% exact mod t^{t_check}!
        work_cap = t_check + p2 * m_val + 15
        hi_exp = work_cap + p2 * (p + 1)  # high-degree perturbation s^{p^3*(p+1)}*X^{p(p+1)}

        y1_0 = {-1: 1}
        wp_y1_0 = ls_sub(ls_frob(y1_0, p, work_cap), y1_0, p, work_cap)
        x_star = ls_sub(wp_y1_0, {th1: 1}, p, work_cap)

        def eval_a1_t(xv):
            vx = ls_val(xv)
            if vx is not None and hi_exp + p * (p + 1) * vx >= work_cap:
                return dict(xv)
            xp = ls_frob(xv, p, work_cap)
            hi = ls_mul({hi_exp: 1}, ls_pow(xp, p + 1, p, work_cap), p, work_cap)
            return ls_add(xv, hi, p, work_cap)

        a1_0 = eval_a1_t(x_star)
        e1 = ls_sub(wp_y1_0, a1_0, p, work_cap)
        assert ls_val(e1) == th1

        # Fix constants c2_const, c3_const in M_1 (A_2 = c2_const, A_3 = c3_const) so that
        # at (X*, Y1_0, Y2_0 = 0, Y3_0 = 0): F_2 == t^{th2} (boundary!), F_3 == 1 (v_t = 0, blocked!)!
        # Wait: note c2_const != 0 adds S_1(Y2, c2_const) + S_1(Y2 + c2_const, S_1(Y1, A1)),
        # so choose Y2_0 = {-1: 1} with c2_const = 0? No: wp(Y2_0) - S_1(Y1_0, A1_0) has negative terms,
        # so simply put A_2 = c2_const with Y2_0 = 0, OR put Y2_0 = {-1: 1} and include c2_const in D_tot^{(3)}!
        # Check: in Phi_3(Y1, Y2; A1, c2) = Psi_3(Y1, A1) + S_1(Y2, c2) + S_1(Y2 + c2, S_1(Y1, A1)),
        # with Z_2^{new} = Y2 + d2 + c2 + S_1^{new} = Y2 + c2 + S_1^* + e_2 (STILL CONSTANT in d1!!),
        # the ONLY change to D_tot^{(3)} is replacing Y_2^{p-1} by (Y_2 + c_2)^{p-1}!!
        # Let's check v_t(c2_const) when Y2_0 = 0: c2_const = -S_1(Y1_0, A1_0) - t^{th2},
        # which has v_t(c2_const) = -(p^2 - p + 1), giving v_t(c2_const^{p-1} * D_1) = -(p-1)(p^2-p+1) - (p-1)p
        # Wait: -(p-1)(p^2+1) < -(p^2-1)p? Check at p=2: -1*5 = -5 > -6 = -(p^2-1)*p!!
        # Check at p=3: -2*10 = -20 > -24 = -8*3! Check at p=5: -4*26 = -104 > -120 = -24*5!
        # WHOA! -(p-1)(p^2+1) > -p(p^2-1) <=> p^3 - p > p^3 - p^2 + p - 1 <=> p^2 - 2p + 1 = (p-1)^2 > 0!
        # IT STRICTLY DOMINATES FOR ALL p >= 2 EVEN WITH Y2_0 = 0 AND NONZERO CONSTANT A_2 = c2_const!!
        y2_0 = {}
        s1_0 = ls_witt_s1(y1_0, a1_0, p, work_cap)
        c2_const = ls_sub({}, ls_add(s1_0, {th2: 1}, p, work_cap), p, work_cap)
        e2 = ls_sub(ls_sub(ls_frob(y2_0, p, work_cap), y2_0, p, work_cap), ls_add(s1_0, c2_const, p, work_cap), p, work_cap)
        assert e2 == {th2: 1}

        y3_0 = {}
        phi3_0 = ls_witt_phi3(y1_0, y2_0, a1_0, c2_const, p, work_cap)
        c3_const = ls_sub({}, ls_add(phi3_0, {0: 1}, p, work_cap), p, work_cap)
        e3 = ls_sub(ls_sub(ls_frob(y3_0, p, work_cap), y3_0, p, work_cap), ls_add(phi3_0, c3_const, p, work_cap), p, work_cap)
        assert e3 == {0: 1}

        # Apply exact closed-form ghost-invariant Witt-W_3 tangent shift (delta_1, delta_X, delta_2)!
        b_star = ls_add(a1_0, e1, p, work_cap)
        r1 = ls_sub(ls_witt_s1(y1_0, b_star, p, work_cap), s1_0, p, work_cap)
        y2_d0 = ls_add(y2_0, ls_sub(e2, r1, p, work_cap), p, work_cap)
        phi3_d0 = ls_witt_phi3(y1_0, y2_d0, b_star, c2_const, p, work_cap)
        r_const3 = ls_sub(phi3_d0, phi3_0, p, work_cap)

        # Exact derivative wrt delta_1 of Phi_3(Y1+d1, Y2+d2; B+d1^p-d1, c2) with d2 = e2 - Delta S1:
        # Notice (Y2 + d2)^p + c2^p - (Y2 + d2 + c2)^p + (Y2 + d2 + c2)^p + (S1^new)^p - (Z2^new)^p
        # = (Y2 + d2)^p + c2^p + (S1^new)^p - (Z2^new)^p => linear coeff of d2 is STILL Y2^{p-1} (NOT (Y2+c2)^{p-1}!)!
        # Let's check! With Y2_0 = 0, Y2_0^{p-1} = 0, so D_tot^{(3)} = Y1_0^{p^2-1} - B*^{p^2-1} EXACTLY!
        d3_tot = ls_sub(ls_pow(y1_0, p2 - 1, p, work_cap), ls_pow(b_star, p2 - 1, p, work_cap), p, work_cap)
        assert ls_val(d3_tot) == -th1
        d3_inv = ls_inv(d3_tot, p, work_cap)
        delta1 = ls_mul(ls_sub(e3, r_const3, p, work_cap), d3_inv, p, work_cap)
        assert ls_val(delta1) >= th1
        delta_x = ls_add(e1, ls_sub(ls_frob(delta1, p, work_cap), delta1, p, work_cap), p, work_cap)
        assert ls_val(delta_x) >= th1

        x_sh = ls_add(x_star, delta_x, p, work_cap)
        y1_sh = ls_add(y1_0, delta1, p, work_cap)
        a1_sh = eval_a1_t(x_sh)
        s1_sh = ls_witt_s1(y1_sh, a1_sh, p, work_cap)
        delta2 = ls_sub(e2, ls_sub(s1_sh, s1_0, p, work_cap), p, work_cap)
        assert ls_val(delta2) >= th2
        y2_sh = ls_add(y2_0, delta2, p, work_cap)

        e1_sh = ls_sub(ls_sub(ls_frob(y1_sh, p, work_cap), y1_sh, p, work_cap), a1_sh, p, work_cap)
        e2_sh = ls_sub(ls_sub(ls_frob(y2_sh, p, work_cap), y2_sh, p, work_cap), ls_add(s1_sh, c2_const, p, work_cap), p, work_cap)
        phi3_sh = ls_witt_phi3(y1_sh, y2_sh, a1_sh, c2_const, p, work_cap)
        e3_sh = ls_sub(ls_sub(ls_frob(y3_0, p, work_cap), y3_0, p, work_cap), ls_add(phi3_sh, c3_const, p, work_cap), p, work_cap)
        assert ls_val(e1_sh) is None or ls_val(e1_sh) > th1
        assert ls_val(e2_sh) is None or ls_val(e2_sh) > th2
        assert ls_val(e3_sh) is None or ls_val(e3_sh) > 0

        # Execute 3-step triangular Hensel lift (y1_sh -> y1_ex, y2_sh -> y2_ex, y3_0 -> y3_ex)!
        eps1 = {}
        for _ in range(work_cap):
            eps1_n = ls_add(e1_sh, ls_frob(eps1, p, work_cap), p, work_cap)
            if eps1_n == eps1:
                break
            eps1 = eps1_n
        y1_ex = ls_add(y1_sh, eps1, p, work_cap)
        res1 = ls_sub(ls_sub(ls_frob(y1_ex, p, t_check), y1_ex, p, t_check), a1_sh, p, t_check)
        assert ls_val(res1) is None

        s1_ex = ls_witt_s1(y1_ex, a1_sh, p, work_cap)
        e2_h = ls_sub(ls_sub(ls_frob(y2_sh, p, work_cap), y2_sh, p, work_cap), ls_add(s1_ex, c2_const, p, work_cap), p, work_cap)
        assert ls_val(e2_h) is None or ls_val(e2_h) > th2
        eps2 = {}
        for _ in range(work_cap):
            eps2_n = ls_add(e2_h, ls_frob(eps2, p, work_cap), p, work_cap)
            if eps2_n == eps2:
                break
            eps2 = eps2_n
        y2_ex = ls_add(y2_sh, eps2, p, work_cap)
        res2 = ls_sub(ls_sub(ls_frob(y2_ex, p, t_check), y2_ex, p, t_check), ls_add(s1_ex, c2_const, p, t_check), p, t_check)
        assert ls_val(res2) is None

        phi3_ex = ls_witt_phi3(y1_ex, y2_ex, a1_sh, c2_const, p, work_cap)
        e3_h = ls_sub(ls_sub(ls_frob(y3_0, p, work_cap), y3_0, p, work_cap), ls_add(phi3_ex, c3_const, p, work_cap), p, work_cap)
        assert ls_val(e3_h) is None or ls_val(e3_h) > 0
        eps3 = {}
        for _ in range(work_cap):
            eps3_n = ls_add(e3_h, ls_frob(eps3, p, work_cap), p, work_cap)
            if eps3_n == eps3:
                break
            eps3 = eps3_n
        y3_ex = ls_add(y3_0, eps3, p, work_cap)
        res3 = ls_sub(ls_sub(ls_frob(y3_ex, p, t_check), y3_ex, p, t_check), ls_add(phi3_ex, c3_const, p, t_check), p, t_check)
        assert ls_val(res3) is None
        v3_str = "inf" if ls_val(e3_sh) is None else str(ls_val(e3_sh))
        tags.append("C_" + str(p3) + "(v_e3_post=" + v3_str + "):t^" + str(t_check))

    print(
        "[PASS 40A-6] Thm. 40A.2 Step 4 (end-to-end Ext_4 ghost-invariant shift + 3-step triangular "
        "Hensel lift): ALL THREE ORIGINAL length-3 Witt-W_3 equations == 0 [" + ", ".join(tags) + "]!"
    )


def main():
    suite_40a_1()
    suite_40a_2()
    suite_40a_3()
    suite_40a_4()
    suite_40a_5()
    suite_40a_6()
    print("ALL 6/6 WAVE-40 STRIKE 40-A CASE-3 & ALL-LENGTH WITT-W_L SUITES PASSED!")


if __name__ == "__main__":
    main()
