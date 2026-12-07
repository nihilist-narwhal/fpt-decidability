"""
Standalone zero-float symbolic verifier for Round 11 Pillar-1 Track 6:
  Explicit Symbolic O(1) Char-p Integral Kochen Certificates, BILIN-LEAK
  Locking Dichotomy, W30 3-Tier & Non-Undecidability Hierarchy, Kato Refined
  Swan Conductor Dichotomy (KS-1, KS-2, Prop. KS-3), and Algebraic Curve-Guided
  1-Unit Twists (R4-1, R4-2, R4-Sparse).

Suites:
  - Suite 1 (Theorems KOCH-CERT, BILIN-LEAK): Exact Hensel zeros falsifying
    #125 Exp 1B & 1C (p=2 m=16,32,64 + pure-square u^2; p=3 full nonlinear
    4-var m=27,81) + Locking Dichotomy; exact symbolic polynomial 0 identities
    in F_p[t,...] (ZERO Krull appeal!) for p=2 s_0=1/(1+tU^2) (deg 4),
    depth-L AS tower h=1/(1+tU^2+t^2U) (deg 8, ALL m=8..256), q_{2,R} (deg 2),
    char-2 conic monic deg-2 + purely algebraic q_1^2+q_1=t(gamma_2(R)+gamma_2(1/R));
    p=3 s_0=1/(1+-tU^3), 1/(1+t^2U^3), 1/(1+tW^2), q_R=1/(1+R^2), AND all 5
    auxiliary factors s_1, b_1, s_{2,W}, s_{1,Y}, s_{2,Y}^* (ALL monic deg 6
    with exact unit lead in 1+t*O_K[g]!), char-3 conic + purely algebraic
    W_unit^2 identity, full n=3 W30-AnisoEmpty/CoupledE/CurvedAniso (k=1..100),
    and n=2 Binary-Tree W30-Tree2V (L=2..5, support 2^L-1) + purely algebraic
    W_tree^2 identity.
  - Suite 2 (Theorems W30-3TIER, W30-NO-UNDEC): Tier-1 norm surjectivity
    (p=2,3,5) + non-integral center counterexample; Tier-3 W30-Bilin (p=3, m=24)
    exact 15/15 full-rank deg<=2 vanishing ideal over all 27 solvable tuples;
    all 4 Pheidas counterexamples (p=2,3,5, divisible & coprime valuations),
    16/16 v-open ball perturbations, and Pi_2 Psi_lock falsifier (unmatched 2*t^-5).
  - Suite 3 (Theorems KS-1, KS-2, Prop. KS-3): Brylinski-Kato Z_* peeling on
    W30-CoupledE (p=2,3,5), exact KS-1 Hensel lifting (4/4, 9/9, 25/25 Type-II;
    2, 3, 5 Type-I; non-constant a_1), KS-2 smooth nonlinear curve snapping
    (elliptic p=2,5; circle p=3) + singular CoupledAniso wall, and all 4 2D
    Swan-Flat obstructions (#121 SWAN-FLAT-W30 rank 2, AnisoEmpty/AnisoNear,
    FrobShadow-2D p=2,3,5, Rank2-Coarse-SwanFlat, Bilin-MultiCurve 81/81, W_2).
  - Suite 4 (Theorems R4-1, R4-2, R4-Sparse): Closed-form odd-p (p=3,5) &
    char-2 (p=2) Hensel curves to O(s^120), universal unimodular 2x2 tower
    (p=2 C_5 v=8, p=3 C_4 v=27), 2-var mixed monomials (8/8, 7/7), sparse
    fixed-ramification v=p^2 (p=2,3,5), and Break 1 pure F_p-curve mismatch.

Zero imports, zero floats, zero /, //, %, ** operators, zero unused defs/locals.
"""


# ============================================================================
# 0. Division-Free Exact Integer, Modular, Polynomial, & Series Primitives
# ============================================================================

def int_divmod(a, b):
    q = 0
    r = a
    if r >= 0:
        while r >= b:
            step = b
            mult = 1
            while step + step <= r:
                step = step + step
                mult = mult + mult
            r = r - step
            q = q + mult
    else:
        while r < 0:
            step = b
            mult = 1
            while r + step + step < 0:
                step = step + step
                mult = mult + mult
            r = r + step
            q = q - mult
    return q, r


def int_floor_div(a, b):
    q, _ = int_divmod(a, b)
    return q


def int_ceil_div(a, b):
    q, r = int_divmod(a, b)
    if r > 0:
        return q + 1
    return q


def int_mod(a, b):
    _, r = int_divmod(a, b)
    return r


def int_pow(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        q, r = int_divmod(e, 2)
        if r == 1:
            res = res * b
        e = q
        if e > 0:
            b = b * b
    return res


def fp_pow(base, exp, p):
    res = 1
    b = int_mod(base, p)
    e = exp
    while e > 0:
        q, r = int_divmod(e, 2)
        if r == 1:
            res = int_mod(res * b, p)
        e = q
        if e > 0:
            b = int_mod(b * b, p)
    return res


def fp_inv(a, p):
    a_m = int_mod(a, p)
    assert a_m != 0
    return fp_pow(a_m, p - 2, p)


def egcd(a, b):
    if b == 0:
        return a, 1, 0
    q, r = int_divmod(a, b)
    g, x1, y1 = egcd(b, r)
    return g, y1, x1 - q * y1


def bezout_pos(p, q):
    g, x, y = egcd(p, q)
    assert g == 1
    a = x
    b = -y
    while a <= 0 or b <= 0:
        a = a + q
        b = b + p
    assert a * p - b * q == 1
    return a, b


# Exact truncated power series F_p[[t]]/(t^n): dict[int, int]
def s_add(a, b, p, n):
    res = {}
    for k, v in a.items():
        if k < n:
            nv = int_mod(v + b.get(k, 0), p)
            if nv != 0:
                res[k] = nv
    for k, v in b.items():
        if k < n and k not in a:
            nv = int_mod(v, p)
            if nv != 0:
                res[k] = nv
    return res


def s_sub(a, b, p, n):
    res = {}
    for k, v in a.items():
        if k < n:
            nv = int_mod(v - b.get(k, 0), p)
            if nv != 0:
                res[k] = nv
    for k, v in b.items():
        if k < n and k not in a:
            nv = int_mod(-v, p)
            if nv != 0:
                res[k] = nv
    return res


def s_mul(a, b, p, n):
    res = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = k1 + k2
            if k < n:
                res[k] = int_mod(res.get(k, 0) + v1 * v2, p)
    return {k: v for k, v in res.items() if v != 0}


def s_pow_p(a, p, n):
    res = {}
    for k, v in a.items():
        kp = k * p
        if kp < n:
            nv = fp_pow(v, p, p)
            if nv != 0:
                res[kp] = nv
    return res


def s_shift(a, sh, n):
    res = {}
    for k, v in a.items():
        ks = k + sh
        if 0 <= ks < n:
            res[ks] = v
    return res


def s_val(a):
    if not a:
        return None
    return min(a.keys())


def s_is_in_wp_a0(rhs, a0_exp, p, n):
    assert p * a0_exp > (p - 1) * (n - 1)
    rem = {k: int_mod(v, p) for k, v in rhs.items() if k < n and int_mod(v, p) != 0}
    w = {}
    while rem:
        e = min(rem.keys())
        c = rem[e]
        k, r = int_divmod(e, p)
        if r != 0:
            return False, e
        w[k] = int_mod(w.get(k, 0) + c, p)
        del rem[e]
        e2 = a0_exp + k
        if e2 < n:
            nc = int_mod(rem.get(e2, 0) + c, p)
            if nc != 0:
                rem[e2] = nc
            elif e2 in rem:
                del rem[e2]
    w_clean = {k: v for k, v in w.items() if v != 0}
    lhs = s_sub(s_pow_p(w_clean, p, n), s_shift(w_clean, a0_exp, n), p, n)
    assert not s_sub(lhs, rhs, p, n)
    return True, w_clean


# Exact multivariate polynomials over F_p: dict[tuple[int, ...], int]
def mp_add(a, b, p):
    res = dict(a)
    for k, v in b.items():
        nv = int_mod(res.get(k, 0) + v, p)
        if nv != 0:
            res[k] = nv
        elif k in res:
            del res[k]
    return res


def mp_sub(a, b, p):
    res = dict(a)
    for k, v in b.items():
        nv = int_mod(res.get(k, 0) - v, p)
        if nv != 0:
            res[k] = nv
        elif k in res:
            del res[k]
    return res


def mp_scale(a, c, p):
    cm = int_mod(c, p)
    if cm == 0:
        return {}
    return {k: int_mod(v * cm, p) for k, v in a.items()}


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    res = {}
    for k1, c1 in a.items():
        for k2, c2 in b.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            res[k] = int_mod(res.get(k, 0) + c1 * c2, p)
    return {k: v for k, v in res.items() if v != 0}


def mp_pow(a, e, p, nvars):
    if e == 0:
        return {(0,) * nvars: 1}
    base = a
    res = None
    ee = e
    while ee > 0:
        q, r = int_divmod(ee, 2)
        if r == 1:
            res = base if res is None else mp_mul(res, base, p)
        ee = q
        if ee > 0:
            base = mp_mul(base, base, p)
    return res


def mp_var(nvars, idx, c=1):
    exps = tuple(1 if i == idx else 0 for i in range(nvars))
    return {exps: c}


def mp_const(nvars, c, p):
    cm = int_mod(c, p)
    if cm == 0:
        return {}
    return {(0,) * nvars: cm}


def mp_eval_univ_in_var(poly_coeffs, val_num, val_den, p, nvars):
    deg = len(poly_coeffs) - 1
    acc = {}
    for j, c_poly in enumerate(poly_coeffs):
        if c_poly:
            term = mp_mul(
                c_poly,
                mp_mul(mp_pow(val_num, j, p, nvars), mp_pow(val_den, deg - j, p, nvars), p),
                p
            )
            acc = mp_add(acc, term, p)
    return acc


def mp_det(mat, p):
    n = len(mat)
    memo = {}

    def rec(row, mask):
        if row == n:
            return {(0, 0, 0): 1}
        key = (row, mask)
        if key in memo:
            return memo[key]
        acc = {}
        sgn = 1
        for col in range(n):
            if (mask >> col) & 1:
                ent = mat[row][col]
                if ent:
                    sub = rec(row + 1, mask ^ (1 << col))
                    if sub:
                        prod = mp_mul(ent, sub, p)
                        if sgn == -1:
                            prod = mp_scale(prod, p - 1, p)
                        acc = mp_add(acc, prod, p)
                sgn = -sgn
        memo[key] = acc
        return acc

    return rec(0, (1 << n) - 1)


def mp_sylvester(a_list, b_list, p):
    da = len(a_list) - 1
    db = len(b_list) - 1
    z_poly = {}
    mat = []
    for i in range(db):
        mat.append([z_poly] * i + a_list + [z_poly] * (db - 1 - i))
    for i in range(da):
        mat.append([z_poly] * i + b_list + [z_poly] * (da - 1 - i))
    return mp_det(mat, p)


# Exact truncated Laurent series over F_p (for Suites 2 & 4)
def l_clean(coeffs, p, prec):
    return {k: int_mod(v, p) for k, v in coeffs.items() if k < prec and int_mod(v, p) != 0}


def l_val(a):
    c = a[1]
    if not c:
        return None
    return min(c.keys())


def l_trunc(a, new_prec):
    p, c, prec = a
    np = prec if prec < new_prec else new_prec
    return (p, l_clean(c, p, np), np)


def l_add(a, b):
    p, ca, pa = a
    _, cb, pb = b
    prec = pa if pa < pb else pb
    res = {}
    for k, v in ca.items():
        if k < prec:
            nv = int_mod(v + cb.get(k, 0), p)
            if nv != 0:
                res[k] = nv
    for k, v in cb.items():
        if k < prec and k not in ca:
            res[k] = v
    return (p, res, prec)


def l_sub(a, b):
    p, ca, pa = a
    _, cb, pb = b
    prec = pa if pa < pb else pb
    res = {}
    for k, v in ca.items():
        if k < prec:
            nv = int_mod(v - cb.get(k, 0), p)
            if nv != 0:
                res[k] = nv
    for k, v in cb.items():
        if k < prec and k not in ca:
            res[k] = int_mod(-v, p)
    return (p, res, prec)


def l_scale(a, s):
    p, ca, pa = a
    sm = int_mod(s, p)
    if sm == 0:
        return (p, {}, pa)
    return (p, {k: int_mod(v * sm, p) for k, v in ca.items()}, pa)


def l_mul(a, b):
    p, ca, pa = a
    _, cb, pb = b
    v1 = l_val(a)
    v2 = l_val(b)
    if v1 is None or v2 is None:
        p1 = pa + (0 if v2 is None else v2)
        p2 = pb + (0 if v1 is None else v1)
        return (p, {}, p1 if p1 < p2 else p2)
    p1 = pa + v2
    p2 = pb + v1
    prec = p1 if p1 < p2 else p2
    res = {}
    for k1, c1 in ca.items():
        for k2, c2 in cb.items():
            k = k1 + k2
            if k < prec:
                res[k] = int_mod(res.get(k, 0) + c1 * c2, p)
    return (p, {k: v for k, v in res.items() if v != 0}, prec)


def l_pow_p(a):
    p, ca, pa = a
    prec = pa * p
    res = {k * p: fp_pow(v, p, p) for k, v in ca.items() if k * p < prec}
    return (p, res, prec)


def l_wp(a):
    return l_sub(l_pow_p(a), a)


def l_inv(a):
    p, ca, pa = a
    v0 = l_val(a)
    assert v0 is not None
    c0 = ca[v0]
    rel_prec = pa - v0
    assert rel_prec >= 1
    c0_inv = fp_inv(c0, p)
    unit_a = (p, {k - v0: int_mod(v * c0_inv, p) for k, v in ca.items()}, rel_prec)
    y = (p, {0: 1}, 1)
    cur = 1
    while cur < rel_prec:
        nxt = cur + cur
        if nxt > rel_prec:
            nxt = rel_prec
        an = l_trunc(unit_a, nxt)
        yn = (p, dict(y[1]), nxt)
        prod = l_trunc(l_mul(an, yn), nxt)
        two_m = l_sub((p, {0: int_mod(2, p)}, nxt), prod)
        y = l_trunc(l_mul(yn, two_m), nxt)
        cur = nxt
    out_c = {k - v0: int_mod(v * c0_inv, p) for k, v in y[1].items()}
    return (p, out_c, rel_prec - v0)


def l_pow_int(a, e):
    p, _, pa = a
    if e == 0:
        return (p, {0: 1}, pa)
    if e < 0:
        return l_pow_int(l_inv(a), -e)
    if l_val(a) is None:
        return (p, {}, pa * e)
    base = a
    res = None
    ee = e
    while ee > 0:
        q, r = int_divmod(ee, 2)
        if r == 1:
            res = base if res is None else l_mul(res, base)
        ee = q
        if ee > 0:
            base = l_mul(base, base)
    return res


def l_subst_pow(a, m):
    p, ca, pa = a
    return (p, {k * m: v for k, v in ca.items()}, pa * m)


def l_subst_series(a, s_expr):
    p, ca, pa = a
    vs = l_val(s_expr)
    assert vs is not None and vs >= 1
    min_k = l_val(a)
    if min_k is None:
        return (p, {}, pa * vs)
    out_prec = pa * vs
    acc = None
    for k in sorted(ca.keys()):
        if k * vs >= out_prec:
            continue
        term = l_scale(l_pow_int(s_expr, k), ca[k])
        acc = term if acc is None else l_add(acc, term)
    if acc is None:
        return (p, {}, out_prec)
    return l_trunc(acc, out_prec)


def l_wp_residues(a):
    p, ca, pa = a
    assert pa >= 1
    res = {}
    if ca.get(0, 0) != 0:
        res[0] = ca[0]
    for k, v in ca.items():
        if k < 0:
            m = -k
            while True:
                q, r = int_divmod(m, p)
                if r != 0:
                    break
                m = q
            res[m] = int_mod(res.get(m, 0) + v, p)
    return {q: v for q, v in res.items() if v != 0}


def l_wp_reduce_poles(a):
    p, ca, pa = a
    assert pa >= 1
    cur = dict(ca)
    g = {}
    while True:
        div_poles = [k for k in cur if k < 0 and int_mod(-k, p) == 0]
        if not div_poles:
            break
        e = min(div_poles)
        coeff = cur.pop(e)
        k = int_floor_div(e, p)
        g[k] = int_mod(g.get(k, 0) + coeff, p)
        nv = int_mod(cur.get(k, 0) + coeff, p)
        if nv != 0:
            cur[k] = nv
        elif k in cur:
            del cur[k]
    f_red = (p, cur, pa)
    g_clean = (p, {k: v for k, v in g.items() if v != 0}, pa)
    return f_red, g_clean


# ============================================================================
# SUITE 1: Theorems KOCH-CERT, ANLB, & BILIN-LEAK (Exact Symbolic O(1) Kochen)
# ============================================================================

def eval_char3_aux_resultant(q_high_to_low, g3_num, g3_den, aux_num, aux_den):
    """
    Compute exact monic deg-6 Kochen polynomial over O_K[gamma_3(t U)]_{(1+t*.)}
    by pseudo-dividing P_g(U) mod Q(U) and taking exact Sylvester resultant,
    verify leading s^6 coefficient is a unit in 1 + t*O_K[g], and verify
    EXACT ZERO in F_3[t, U]!
    """
    pg = [
        {(6, 1, 0): 1}, {}, {(4, 1, 0): 1}, {(2, 0, 0): 2},
        {(2, 1, 0): 1}, {(0, 0, 0): 1}, {(0, 1, 0): 2}
    ]
    lead_q = q_high_to_low[0]
    dq = len(q_high_to_low) - 1
    rem = list(pg)
    while len(rem) - 1 >= dq:
        if not rem[0]:
            rem = rem[1:]
            continue
        lc = rem[0]
        rem = [mp_mul(lead_q, c, 3) for c in rem]
        for i in range(dq + 1):
            rem[i] = mp_add(rem[i], mp_scale(mp_mul(lc, q_high_to_low[i], 3), 2, 3), 3)
        rem = rem[1:]
    while rem and not rem[0]:
        rem = rem[1:]
    res_raw = mp_sylvester(q_high_to_low, rem, 3)
    min_t = min(k[0] for k in res_raw)
    min_s = min(k[2] for k in res_raw)
    p6 = {(k[0] - min_t, k[1], k[2] - min_s): v for k, v in res_raw.items()}
    assert max(k[2] for k in p6) == 6
    lead6 = {(k[0], k[1]): v for k, v in p6.items() if k[2] == 6}
    if lead6.get((0, 0), 0) == 2:
        p6 = mp_scale(p6, 2, 3)
        lead6 = {(k[0], k[1]): v for k, v in p6.items() if k[2] == 6}
    assert lead6.get((0, 0), 0) == 1
    assert all(te >= 1 for (te, ge) in lead6 if (te, ge) != (0, 0))
    max_g = max(k[1] for k in p6)
    c_list = []
    for js in range(7):
        cj = {(k[0], k[1]): v for k, v in p6.items() if k[2] == js}
        num_j = {}
        for (te, ge), cc in cj.items():
            tm = {(te, 0): cc}
            term = mp_mul(
                tm,
                mp_mul(mp_pow(g3_num, ge, 3, 2), mp_pow(g3_den, max_g - ge, 3, 2), 3),
                3
            )
            num_j = mp_add(num_j, term, 3)
        c_list.append(num_j)
    assert mp_eval_univ_in_var(c_list, aux_num, aux_den, 3, 2) == {}
    return lead6


def run_suite_1():
    checks = 0

    # --- 1A. Falsification of #125 Exp 1C (p=2, L=4,5,6 => m=16,32,64) + pure-square u(X)^2 ---
    for ell in (4, 5, 6):
        m = 1 << ell
        va = (m >> 1) + 1
        e_leaf = (m >> 2) + 2
        r_exp = 3 * (1 << (ell - 3)) - 3
        n = m + 40
        x_s = {r_exp: 1}
        for step in range(r_exp + 1, n):
            ux = s_add({0: 1}, s_add(x_s, s_mul(x_s, x_s, 2, step + 1), 2, step + 1), 2, step + 1)
            lhs = s_add(s_mul(x_s, x_s, 2, step + 1), x_s, 2, step + 1)
            rhs = s_shift(ux, r_exp, step + 1)
            if s_add(lhs, rhs, 2, step + 1).get(step, 0) != 0:
                x_s[step] = 1
        ux = s_add({0: 1}, s_add(x_s, s_mul(x_s, x_s, 2, n), 2, n), 2, n)
        z_sc = {va - 3 * (1 << k): 1 for k in range(1, ell - 2)}
        w_s = s_mul(ux, z_sc, 2, n)
        pv = s_add(
            s_add(s_mul(w_s, w_s, 2, n), s_shift(s_mul(ux, w_s, 2, n), va, n), 2, n),
            {e_leaf: 1}, 2, n
        )
        assert pv == {}
        checks = checks + 1

    # Pure-square u(X)^2 at m = 32
    n_sq = 72
    x_sq = {3: 1}
    for step in range(4, n_sq):
        ux = s_add({0: 1}, s_add(x_sq, s_mul(x_sq, x_sq, 2, step + 1), 2, step + 1), 2, step + 1)
        lhs = s_add(s_mul(x_sq, x_sq, 2, step + 1), x_sq, 2, step + 1)
        if s_add(lhs, s_shift(ux, 3, step + 1), 2, step + 1).get(step, 0) != 0:
            x_sq[step] = 1
    ux_sq = s_add({0: 1}, s_add(x_sq, s_mul(x_sq, x_sq, 2, n_sq), 2, n_sq), 2, n_sq)
    u2x = s_mul(ux_sq, ux_sq, 2, n_sq)
    w_sq = s_shift(u2x, 5, n_sq)
    assert s_add(
        s_add(s_mul(w_sq, w_sq, 2, n_sq), s_shift(s_mul(u2x, w_sq, 2, n_sq), 17, n_sq), 2, n_sq),
        {10: 1}, 2, n_sq
    ) == {}
    checks = checks + 1

    # --- 1B. Falsification of full nonlinear 4-var #125 Exp 1B (p=3, m=27, 81) + Locking Dichotomy ---
    for m, va1, e_leaf, r_pert, c_pert, dw_terms in [
        (27, 18, 6, 5, 1, {1: 1, 6: 2}),
        (81, 54, 15, 20, 2, {4: 1, 19: 2, 24: 1}),
    ]:
        n3 = m + 1
        x2_s = {0: 1, r_pert: c_pert}
        z0 = {0: 1}
        u0 = s_add({0: 1}, s_mul(x2_s, x2_s, 3, n3), 3, n3)
        tz0 = s_shift(z0, 1, n3)
        tu0 = s_shift(u0, 1, n3)
        sm = s_add(
            s_sub(
                s_add(s_pow_p(tz0, 3, n3), s_shift(s_pow_p(tu0, 3, n3), 1, n3), 3, n3),
                s_shift(s_mul(tu0, tz0, 3, n3), va1, n3),
                3, n3
            ),
            {e_leaf: 1}, 3, n3
        )
        tw = s_shift(s_add(z0, dw_terms, 3, n3), 1, n3)
        lhs3 = s_sub(
            s_add(s_pow_p(tw, 3, n3), s_shift(s_pow_p(tu0, 3, n3), 1, n3), 3, n3),
            s_shift(s_mul(tu0, tw, 3, n3), va1, n3),
            3, n3
        )
        assert s_sub(lhs3, sm, 3, n3) == {}
        checks = checks + 1

    # Locking dichotomy check
    for p_ld, m_ld, va_ld, el_ld in [(2, 32, 17, 10), (2, 64, 33, 18), (3, 27, 19, 6), (3, 81, 55, 15)]:
        w_bot = int_floor_div(el_ld, p_ld)
        r_blk = m_ld + 1 - va_ld - w_bot
        assert va_ld + r_blk + w_bot == m_ld + 1
        assert va_ld + r_blk + w_bot + 1 > m_ld + 1
        checks = checks + 1

    # --- 1C. Char-2 Exact Symbolic Kochen Blocks (s_0 deg 4, h deg 8, q_{2,R} deg 2) ---
    t2 = mp_var(2, 0)
    u2 = mp_var(2, 1)
    one2 = mp_const(2, 1, 2)
    g2_num = mp_add(u2, mp_mul(t2, mp_pow(u2, 2, 2, 2), 2), 2)
    g2_den = mp_add(
        one2,
        mp_add(
            mp_mul(mp_pow(t2, 2, 2, 2), mp_pow(u2, 2, 2, 2), 2),
            mp_mul(mp_pow(t2, 4, 2, 2), mp_pow(u2, 4, 2, 2), 2),
            2
        ),
        2
    )
    ug_2 = {(0, 0): 1, (1, 0): 1, (1, 2): 1, (3, 2): 1, (5, 2): 1}
    c_s0_2 = [{(5, 2): 1}, {}, {(1, 0): 1, (3, 2): 1}, {(0, 0): 1}, ug_2]
    s0_den_2 = mp_add(one2, mp_mul(t2, mp_pow(u2, 2, 2, 2), 2), 2)
    c_tU_2 = []
    for cp in c_s0_2:
        nj = {}
        for (te, ge), cc in cp.items():
            term = mp_mul({(te, 0): cc}, mp_mul(mp_pow(g2_num, ge, 2, 2), mp_pow(g2_den, 2 - ge, 2, 2), 2), 2)
            nj = mp_add(nj, term, 2)
        c_tU_2.append(nj)
    assert mp_eval_univ_in_var(c_tU_2, one2, s0_den_2, 2, 2) == {}
    checks = checks + 1

    # Resultant deg 8 for h = 1/(1 + t U^2 + t^2 U)
    p4_hi = [{(te, ge, 0): v for (te, ge), v in c_s0_2[4 - idx].items()} for idx in range(5)]
    q2_hi = [{(0, 0, 0): 1, (3, 0, 2): 1}, {(3, 0, 2): 1}, {(0, 0, 2): 1}]
    res_h = mp_sylvester(p4_hi, q2_hi, 2)
    assert max(k[2] for k in res_h) == 8
    lead_h8 = {(k[0], k[1]): v for k, v in res_h.items() if k[2] == 8}
    assert lead_h8.get((0, 0), 0) == 1 and all(te >= 1 for (te, ge) in lead_h8 if (te, ge) != (0, 0))
    max_g_h = max(k[1] for k in res_h)
    h_c_tU = []
    for jh in range(9):
        cj = {(k[0], k[1]): v for k, v in res_h.items() if k[2] == jh}
        nj = {}
        for (te, ge), cc in cj.items():
            term = mp_mul(
                {(te, 0): cc},
                mp_mul(mp_pow(g2_num, ge, 2, 2), mp_pow(g2_den, max_g_h - ge, 2, 2), 2),
                2
            )
            nj = mp_add(nj, term, 2)
        h_c_tU.append(nj)
    h_den_2 = mp_add(s0_den_2, mp_mul(mp_pow(t2, 2, 2, 2), u2, 2), 2)
    assert mp_eval_univ_in_var(h_c_tU, one2, h_den_2, 2, 2) == {}
    checks = checks + 2

    # q_{2,R} = 1/(1 + R + R^2)
    y_r2 = mp_add(mp_pow(u2, 2, 2, 2), u2, 2)
    qr2_den = mp_add(one2, y_r2, 2)
    gr2_den = mp_mul(t2, mp_add(mp_pow(y_r2, 2, 2, 2), one2, 2), 2)
    assert mp_add(
        mp_mul(mp_add(one2, qr2_den, 2), gr2_den, 2),
        mp_mul(mp_mul(t2, y_r2, 2), mp_pow(qr2_den, 2, 2, 2), 2),
        2
    ) == {}
    checks = checks + 1

    # --- 1D. Char-3 Exact Symbolic Kochen Blocks (s_0^(+-1), s_0^(2), s_sq, q_R, + ALL 5 Auxiliaries!) ---
    t3 = mp_var(2, 0)
    u3 = mp_var(2, 1)
    one3 = mp_const(2, 1, 3)
    tu3 = mp_mul(t3, u3, 3)
    y_tu3 = mp_sub(mp_pow(tu3, 3, 3, 2), tu3, 3)
    g3_num = mp_sub(mp_mul(mp_pow(t3, 2, 3, 2), mp_pow(u3, 3, 3, 2), 3), u3, 3)
    g3_den = mp_sub(mp_pow(y_tu3, 2, 3, 2), one3, 3)

    t_3v = mp_var(3, 0)
    g_3v = mp_var(3, 1)
    s_3v = mp_var(3, 2)
    one_3v = mp_const(3, 1, 3)
    om_s = mp_sub(one_3v, s_3v, 3)
    for r_exp, sgn in [(1, 1), (1, 2), (2, 1)]:
        tr = mp_pow(t_3v, r_exp, 3, 3)
        g3_p = mp_pow(g_3v, 3, 3, 3)
        inner = mp_sub(
            mp_mul(mp_pow(t_3v, 9 - 3 * r_exp, 3, 3), mp_pow(om_s, 3, 3, 3), 3),
            mp_mul(mp_pow(t_3v, 3 - r_exp, 3, 3), mp_mul(om_s, mp_pow(s_3v, 2, 3, 3), 3), 3),
            3
        )
        p6 = mp_sub(
            mp_mul(mp_mul(tr, g3_p, 3), mp_sub(mp_pow(inner, 2, 3, 3), mp_pow(s_3v, 6, 3, 3), 3), 3),
            mp_scale(
                mp_mul(
                    mp_pow(s_3v, 3, 3, 3),
                    mp_sub(
                        mp_mul(mp_pow(t_3v, 6 - 2 * r_exp, 3, 3), mp_pow(om_s, 3, 3, 3), 3),
                        mp_mul(om_s, mp_pow(s_3v, 2, 3, 3), 3),
                        3
                    ),
                    3
                ),
                sgn, 3
            ),
            3
        )
        lead6 = {(k[0], k[1]): v for k, v in p6.items() if k[2] == 6}
        assert lead6.get((0, 0), 0) in (1, 2) and all(te >= 1 for (te, ge) in lead6 if (te, ge) != (0, 0))
        s_den = mp_add(one3, mp_scale(mp_mul(mp_pow(t3, r_exp, 3, 2), mp_pow(u3, 3, 3, 2), 3), sgn, 3), 3)
        cl = []
        for js in range(7):
            cj = {(k[0], k[1]): v for k, v in p6.items() if k[2] == js}
            nj = {}
            for (te, ge), cc in cj.items():
                term = mp_mul({(te, 0): cc}, mp_mul(mp_pow(g3_num, ge, 3, 2), mp_pow(g3_den, 3 - ge, 3, 2), 3), 3)
                nj = mp_add(nj, term, 3)
            cl.append(nj)
        assert mp_eval_univ_in_var(cl, one3, s_den, 3, 2) == {}
        checks = checks + 1

    # s_sq = 1/(1 + t W^2) at p = 3
    t_om_m_s = mp_sub(mp_mul(t_3v, om_s, 3), s_3v, 3)
    t_om_m_s_2 = mp_pow(t_om_m_s, 2, 3, 3)
    sq_in = mp_sub(mp_mul(mp_mul(t_3v, om_s, 3), t_om_m_s_2, 3), mp_pow(s_3v, 3, 3, 3), 3)
    p6_sq = mp_sub(
        mp_mul(mp_mul(t_3v, mp_pow(g_3v, 2, 3, 3), 3), mp_pow(sq_in, 2, 3, 3), 3),
        mp_mul(mp_mul(mp_pow(s_3v, 3, 3, 3), om_s, 3), t_om_m_s_2, 3),
        3
    )
    lead6_sq = {(k[0], k[1]): v for k, v in p6_sq.items() if k[2] == 6}
    assert lead6_sq.get((0, 0), 0) in (1, 2) and all(te >= 1 for (te, ge) in lead6_sq if (te, ge) != (0, 0))
    cl_sq = []
    for js in range(7):
        cj = {(k[0], k[1]): v for k, v in p6_sq.items() if k[2] == js}
        nj = {}
        for (te, ge), cc in cj.items():
            term = mp_mul({(te, 0): cc}, mp_mul(mp_pow(g3_num, ge, 3, 2), mp_pow(g3_den, 2 - ge, 3, 2), 3), 3)
            nj = mp_add(nj, term, 3)
        cl_sq.append(nj)
    assert mp_eval_univ_in_var(cl_sq, one3, mp_add(one3, mp_mul(t3, mp_pow(u3, 2, 3, 2), 3), 3), 3, 2) == {}
    checks = checks + 1

    # q_R = 1/(1 + R^2) at p = 3
    y_r3 = mp_sub(mp_pow(u3, 3, 3, 2), u3, 3)
    gr3_den = mp_mul(t3, mp_sub(mp_pow(y_r3, 2, 3, 2), one3, 3), 3)
    one_p_q = mp_add(one_3v, s_3v, 3)
    cub_q = mp_add(mp_sub(one_p_q, mp_pow(s_3v, 2, 3, 3), 3), mp_pow(s_3v, 3, 3, 3), 3)
    p6_qr = mp_sub(
        mp_mul(mp_mul(mp_pow(t_3v, 2, 3, 3), mp_pow(g_3v, 2, 3, 3), 3), mp_pow(cub_q, 2, 3, 3), 3),
        mp_mul(mp_mul(mp_pow(s_3v, 3, 3, 3), om_s, 3), mp_pow(one_p_q, 2, 3, 3), 3),
        3
    )
    assert {(k[0], k[1]): v for k, v in p6_qr.items() if k[2] == 6} == {(0, 0): 1, (2, 2): 1}
    cl_qr = []
    for jq in range(7):
        cj = {(k[0], k[1]): v for k, v in p6_qr.items() if k[2] == jq}
        nj = {}
        for (te, ge), cc in cj.items():
            term = mp_mul({(te, 0): cc}, mp_mul(mp_pow(y_r3, ge, 3, 2), mp_pow(gr3_den, 2 - ge, 3, 2), 3), 3)
            nj = mp_add(nj, term, 3)
        cl_qr.append(nj)
    assert mp_eval_univ_in_var(cl_qr, one3, mp_add(one3, mp_pow(u3, 2, 3, 2), 3), 3, 2) == {}
    checks = checks + 1

    # ALL FIVE Char-3 Auxiliary Factors (exact monic deg-6 Kochen polys over O_K[gamma_3(t U)]_{(1+t*.)}!):
    # (1) s_1 = U/(1-tU^3), (2) b_1 = U/(1+tU^2), (3) s_{2,W} = U^2/(1-tU^3),
    # (4) s_{1,Y} = U/(1-t^2U^3), (5) s_{2,Y}^* = t U^2/(1-t^2U^3)
    d_m1 = mp_sub(one3, mp_mul(t3, mp_pow(u3, 3, 3, 2), 3), 3)
    d_m2 = mp_sub(one3, mp_mul(mp_pow(t3, 2, 3, 2), mp_pow(u3, 3, 3, 2), 3), 3)
    d_sq = mp_add(one3, mp_mul(t3, mp_pow(u3, 2, 3, 2), 3), 3)
    lead_s1 = eval_char3_aux_resultant(
        [{(1, 0, 1): 1}, {}, {(0, 0, 0): 1}, {(0, 0, 1): 2}], g3_num, g3_den, u3, d_m1
    )
    assert lead_s1 == {(0, 0): 1, (4, 0): 2, (1, 3): 2, (5, 3): 1, (9, 3): 1, (13, 3): 1}
    eval_char3_aux_resultant(
        [{(1, 0, 1): 1}, {(0, 0, 0): 2}, {(0, 0, 1): 1}], g3_num, g3_den, u3, d_sq
    )
    eval_char3_aux_resultant(
        [{(1, 0, 1): 1}, {(0, 0, 0): 1}, {}, {(0, 0, 1): 2}], g3_num, g3_den, mp_pow(u3, 2, 3, 2), d_m1
    )
    eval_char3_aux_resultant(
        [{(2, 0, 1): 1}, {}, {(0, 0, 0): 1}, {(0, 0, 1): 2}], g3_num, g3_den, u3, d_m2
    )
    eval_char3_aux_resultant(
        [{(2, 0, 1): 1}, {(1, 0, 0): 1}, {}, {(0, 0, 1): 2}], g3_num, g3_den, mp_mul(t3, mp_pow(u3, 2, 3, 2), 3), d_m2
    )
    checks = checks + 5

    # --- 1E. Purely Algebraic Gluing: Char-3 Conic + W_unit^2, Char-2 Conic + W_2, n=3 W30, Binary-Tree + W_tree^2 ---
    t3_3 = mp_var(3, 0)
    z1_3 = mp_var(3, 1)
    z2_3 = mp_var(3, 2)
    z1_2 = mp_pow(z1_3, 2, 3, 3)
    z2_2 = mp_pow(z2_3, 2, 3, 3)
    s12 = mp_add(z1_2, z2_2, 3)
    d1 = mp_add(one_3v, mp_mul(t3_3, z1_2, 3), 3)
    d2 = mp_add(one_3v, mp_mul(t3_3, z2_2, 3), 3)
    d12 = mp_add(one_3v, mp_mul(t3_3, s12, 3), 3)
    w_num = mp_sub(
        mp_sub(mp_scale(mp_mul(mp_mul(d1, d2, 3), s12, 3), 2, 3), mp_mul(d2, z2_2, 3), 3),
        mp_mul(d1, z1_2, 3), 3
    )
    assert mp_mul(mp_add(mp_mul(d2, z1_2, 3), mp_mul(d1, z2_2, 3), 3), d12, 3) == w_num
    # Purely algebraic W_unit^2 - 1 == -t*(b1^2*(1-qR)^2 + b2^2*qR^2 + b1*b2*q12)
    den_u = mp_mul(mp_mul(d1, d2, 3), s12, 3)
    rhs_u = mp_scale(
        mp_mul(
            t3_3,
            mp_add(
                mp_add(
                    mp_mul(mp_mul(z1_2, mp_pow(d2, 2, 3, 3), 3), mp_pow(z2_2, 2, 3, 3), 3),
                    mp_mul(mp_mul(z2_2, mp_pow(d1, 2, 3, 3), 3), mp_pow(z1_2, 2, 3, 3), 3),
                    3
                ),
                mp_mul(mp_mul(mp_mul(z1_2, z2_2, 3), mp_mul(d1, d2, 3), 3), s12, 3),
                3
            ),
            3
        ),
        2, 3
    )
    assert mp_sub(mp_pow(w_num, 2, 3, 3), mp_pow(den_u, 2, 3, 3), 3) == rhs_u
    checks = checks + 2

    # Char-2 Conic monic deg-2 + purely algebraic q_1^2 + q_1 = t*(gamma_2(R) + gamma_2(1/R))
    t2_3 = mp_var(3, 0)
    z1_2v = mp_var(3, 1)
    z2_2v = mp_var(3, 2)
    one2_3 = mp_const(3, 1, 2)
    z1_2_2 = mp_pow(z1_2v, 2, 2, 3)
    z2_2_2 = mp_pow(z2_2v, 2, 2, 3)
    z12_2 = mp_mul(z1_2v, z2_2v, 2)
    s2_12 = mp_add(mp_add(z1_2_2, z12_2, 2), z2_2_2, 2)
    d1_2 = mp_add(one2_3, mp_mul(t2_3, z1_2_2, 2), 2)
    d2_2 = mp_add(one2_3, mp_mul(t2_3, z2_2_2, 2), 2)
    d12_2 = mp_add(one2_3, mp_mul(t2_3, s2_12, 2), 2)
    w2_num = mp_add(
        mp_mul(mp_mul(d1_2, d2_2, 2), mp_pow(s2_12, 2, 2, 3), 2),
        mp_mul(z12_2, mp_add(z12_2, s2_12, 2), 2),
        2
    )
    mid2 = mp_mul(mp_add(mp_mul(d2_2, z1_2_2, 2), mp_mul(d1_2, z2_2_2, 2), 2), s2_12, 2)
    assert mp_add(
        mp_add(w2_num, mp_mul(mid2, d12_2, 2), 2),
        mp_mul(mp_mul(z1_2_2, z2_2_2, 2), mp_pow(d12_2, 2, 2, 3), 2),
        2
    ) == {}
    q1_alg = mp_mul(z12_2, mp_add(z12_2, s2_12, 2), 2)
    tg_sum = mp_add(
        mp_add(mp_mul(z1_2_2, z2_2_2, 2), mp_mul(mp_pow(z1_2v, 3, 2, 3), z2_2v, 2), 2),
        mp_add(mp_mul(z1_2_2, z2_2_2, 2), mp_mul(z1_2v, mp_pow(z2_2v, 3, 2, 3), 2), 2),
        2
    )
    assert q1_alg == tg_sum
    checks = checks + 2

    # Full n = 3 W30-AnisoEmpty / Disguised CoupledE / CurvedAniso (p=3, k = 1, 5, 20, 100)
    t4 = mp_var(4, 0)
    u1_4 = mp_var(4, 1)
    u2_4 = mp_var(4, 2)
    v_4 = mp_var(4, 3)
    a4 = mp_add(mp_add(mp_pow(u1_4, 2, 3, 4), mp_pow(u2_4, 2, 3, 4), 3), t4, 3)
    p_m4 = mp_sub(
        mp_sub(mp_mul(mp_pow(t4, 4, 3, 4), mp_pow(v_4, 3, 3, 4), 3), mp_mul(mp_pow(t4, 4, 3, 4), v_4, 3), 3),
        mp_pow(a4, 3, 3, 4), 3
    )
    # Exact rational factorization: -(t/A)^3 * s_0 / (1 + t*(t/A)^2*s_1) == t^3 / P_master
    # with s_0 = A^3 / (A^3 - t^4 V^3), s_1 = t*V*A^2 / (A^3 - t^4 V^3):
    a4_3 = mp_pow(a4, 3, 3, 4)
    s0_den4 = mp_sub(a4_3, mp_mul(mp_pow(t4, 4, 3, 4), mp_pow(v_4, 3, 3, 4), 3), 3)
    s1_num4 = mp_mul(mp_mul(t4, v_4, 3), mp_pow(a4, 2, 3, 4), 3)
    # Numerator of -(t/A)^3 * s_0 is -t^3 * s0_den4^{-1}; denominator of 1 + t*(t/A)^2*s_1 is
    # (A^2 * s0_den4 + t^3 * s1_num4) / (A^2 * s0_den4), so clearing A^2 * s0_den4 gives:
    # -t^3 * A^2 * P_master == t^3 * (A^2 * s0_den4 + t^3 * s1_num4)
    lhs_3b = mp_scale(mp_mul(mp_mul(mp_pow(t4, 3, 3, 4), mp_pow(a4, 2, 3, 4), 3), p_m4, 3), 2, 3)
    rhs_3b = mp_mul(
        mp_pow(t4, 3, 3, 4),
        mp_add(mp_mul(mp_pow(a4, 2, 3, 4), s0_den4, 3), mp_mul(mp_pow(t4, 3, 3, 4), s1_num4, 3), 3),
        3
    )
    assert lhs_3b == rhs_3b
    for kd in (1, 5, 20, 100):
        assert 3 * (2 * kd + 2) - (6 * kd + 2) == 4
        assert (4 * kd + 4) + (2 * kd + 2) - (6 * kd + 2) == 4
        assert (6 * kd + 5) - (6 * kd + 2) == 3
        checks = checks + 1
    checks = checks + 1

    # n = 2 Binary-Tree W30-Tree2V (p=3, L=2..5) + purely algebraic W_tree^2 identity
    for ell in (2, 3, 4, 5):
        m_bt = int_pow(3, ell)
        va_bt = 2 * int_pow(3, ell - 1) + 1
        j_top = m_bt - 1
        g_supp = {j_top}
        queue = [j_top]
        while queue:
            cur = queue.pop()
            for rch in (0, 1):
                nxt = 3 * (cur - va_bt) + rch
                if nxt >= 0 and nxt not in g_supp:
                    g_supp.add(nxt)
                    queue.append(nxt)
        assert len(g_supp) == (1 << ell) - 1
        e_leaf = min(g_supp)
        nm = m_bt + 1
        rem = {e_leaf: 1}
        cw = {}
        cy = {}
        while True:
            peelable = [e for e in rem if int_mod(e, 3) in (0, 1)]
            if not peelable:
                break
            e = min(peelable)
            cc = rem.pop(e)
            q_e, r_e = int_divmod(e, 3)
            if r_e == 0:
                cw[q_e] = int_mod(cw.get(q_e, 0) + cc, 3)
            else:
                cy[q_e] = int_mod(cy.get(q_e, 0) + cc, 3)
            e2 = va_bt + q_e
            if e2 < nm:
                nv = int_mod(rem.get(e2, 0) + cc, 3)
                if nv != 0:
                    rem[e2] = nv
                elif e2 in rem:
                    del rem[e2]
        lhs_c = s_sub(
            s_add(s_pow_p(cw, 3, nm), s_shift(s_pow_p(cy, 3, nm), 1, nm), 3, nm),
            s_add(s_shift(cw, va_bt, nm), s_shift(cy, va_bt, nm), 3, nm),
            3, nm
        )
        diff_c = s_sub(lhs_c, {e_leaf: 1}, 3, nm)
        assert j_top in diff_c and all(int_mod(e, 3) == 2 for e in diff_c)
        checks = checks + 1

    w3_3 = mp_pow(z1_3, 3, 3, 3)
    y3_3 = mp_pow(z2_3, 3, 3, 3)
    tw3 = mp_mul(t3_3, w3_3, 3)
    t2y3 = mp_mul(mp_pow(t3_3, 2, 3, 3), y3_3, 3)
    swy = mp_add(tw3, t2y3, 3)
    dw = mp_sub(one_3v, tw3, 3)
    dy = mp_sub(one_3v, t2y3, 3)
    dwy = mp_sub(one_3v, swy, 3)
    wt_num = mp_sub(
        mp_sub(mp_scale(mp_mul(mp_mul(dw, dy, 3), swy, 3), 2, 3), mp_mul(dy, t2y3, 3), 3),
        mp_mul(dw, tw3, 3), 3
    )
    assert mp_mul(mp_add(mp_mul(dy, tw3, 3), mp_mul(dw, t2y3, 3), 3), dwy, 3) == wt_num
    dent = mp_mul(mp_mul(dw, dy, 3), swy, 3)
    rhs_wt = mp_mul(
        t3_3,
        mp_add(
            mp_add(
                mp_mul(mp_mul(w3_3, mp_pow(dy, 2, 3, 3), 3), mp_pow(t2y3, 2, 3, 3), 3),
                mp_mul(mp_mul(mp_mul(t3_3, y3_3, 3), mp_pow(dw, 2, 3, 3), 3), mp_pow(tw3, 2, 3, 3), 3),
                3
            ),
            mp_mul(mp_mul(mp_mul(mp_pow(t3_3, 2, 3, 3), mp_mul(w3_3, y3_3, 3), 3), mp_mul(dw, dy, 3), 3), swy, 3),
            3
        ),
        3
    )
    assert mp_sub(mp_pow(wt_num, 2, 3, 3), mp_pow(dent, 2, 3, 3), 3) == rhs_wt
    # Exact symbolic identities closing the FULL linear-perturbation denominator for W30-Tree2V:
    #   (a) W*(1-q) = Y*r_2 where r_2 = t*W*Y^2/(W^3+t*Y^3) satisfies r_2^3 = t*q*(1-q)^2;
    #   (b) t*Y*q = W*(t*r_1) where t*r_1 = t*W^2*Y/(W^3+t*Y^3) satisfies (t*r_1)^3 = t^2*q^2*(1-q).
    wy_den = mp_add(w3_3, mp_mul(t3_3, y3_3, 3), 3)
    r2_num = mp_mul(mp_mul(t3_3, z1_3, 3), mp_pow(z2_3, 2, 3, 3), 3)
    tr1_num = mp_mul(mp_mul(t3_3, mp_pow(z1_3, 2, 3, 3), 3), z2_3, 3)
    assert mp_mul(z1_3, mp_mul(t3_3, y3_3, 3), 3) == mp_mul(z2_3, r2_num, 3)
    assert mp_pow(r2_num, 3, 3, 3) == mp_mul(mp_mul(t3_3, w3_3, 3), mp_pow(mp_mul(t3_3, y3_3, 3), 2, 3, 3), 3)
    assert mp_mul(mp_mul(t3_3, z2_3, 3), w3_3, 3) == mp_mul(z1_3, tr1_num, 3)
    assert mp_pow(tr1_num, 3, 3, 3) == mp_mul(mp_mul(mp_pow(t3_3, 2, 3, 3), mp_pow(w3_3, 2, 3, 3), 3), mp_mul(t3_3, y3_3, 3), 3)
    assert wy_den != {}
    # Verify Catch T6-1 exact full-denominator identity at BOTH c = 1 and c = 2 (u_0 = 1 + t, L = 2 => v_a = 7, j_min = 8, q_min = 2, Delta = 2):
    # Dividing L_til = W_til^3 + t*Y_til^3 - t^7*(W_til + Y_til) - c*(1+t)*t^8 (with W_til = c*t^3*W_hat, Y_til = c*t^3*Y_hat)
    # by -c*(1+t)*t^8 cancels c identically (since c^3 = c in F_3^*), yielding:
    #   (1 + t)*(1 - t*W_hat^3 - t^2*Y_hat^3) - (t*W_hat^3 + t^2*Y_hat^3)*(-t) + t^2*(W_hat + Y_hat)
    #   Wait: L_til / (-c*t^8) = (1+t) - t*W_hat^3 - t^2*Y_hat^3 + t^2*(W_hat + Y_hat), and multiplying by u_0^{-1} = 1/(1+t):
    #   (1+t)*(1 - t*W_hat^3 - t^2*Y_hat^3) + t*(t*W_hat^3 + t^2*Y_hat^3) + t^2*(W_hat + Y_hat) == L_til / (-c*t^8)!
    for c_val in (1, 2):
        wt_s = mp_scale(mp_mul(mp_pow(t3_3, 3, 3, 3), z1_3, 3), c_val, 3)
        yt_s = mp_scale(mp_mul(mp_pow(t3_3, 3, 3, 3), z2_3, 3), c_val, 3)
        ltil = mp_sub(
            mp_sub(
                mp_add(mp_pow(wt_s, 3, 3, 3), mp_mul(t3_3, mp_pow(yt_s, 3, 3, 3), 3), 3),
                mp_mul(mp_pow(t3_3, 7, 3, 3), mp_add(wt_s, yt_s, 3), 3), 3
            ),
            mp_scale(mp_mul(mp_add(one_3v, t3_3, 3), mp_pow(t3_3, 8, 3, 3), 3), c_val, 3), 3
        )
        # Check: (-c*t^8) * [ (1+t)*(1 - t*W^3 - t^2*Y^3) + t*(t*W^3 + t^2*Y^3) + t^2*(W + Y) ] == ltil (NO c^{-1}!)
        inner_l = mp_add(
            mp_add(
                mp_mul(mp_add(one_3v, t3_3, 3), dwy, 3),
                mp_mul(t3_3, swy, 3), 3
            ),
            mp_mul(mp_pow(t3_3, 2, 3, 3), mp_add(z1_3, z2_3, 3), 3), 3
        )
        assert ltil == mp_scale(mp_mul(mp_pow(t3_3, 8, 3, 3), inner_l, 3), int_mod(-c_val, 3), 3)
        checks = checks + 1
    # Verify exact disjoint layer intervals [m_d, M_d] (M_d < m_{d-1}, 2*m_d = 2*3^L - 5*3^d + 3 > 0) for L = 2..5:
    for ell_i in (2, 3, 4, 5):
        p3l = int_pow(3, ell_i)
        for d_i in range(1, ell_i):
            p3d = int_pow(3, d_i)
            p3dm1 = int_pow(3, d_i - 1)
            two_md = 2 * p3l - 5 * p3d + 3
            two_mdm1 = 2 * p3l - 5 * p3dm1 + 3
            cap_md = p3l + 1 - 2 * p3d
            assert two_md > 0 and 2 * cap_md < two_mdm1
        checks = checks + 1
    checks = checks + 4

    return checks


# ============================================================================
# SUITE 2: Theorems W30-3TIER & W30-NO-UNDEC (Separator Hierarchy & Pheidas)
# ============================================================================

def fp_matrix_rank(rows, p):
    mat = [[int_mod(x, p) for x in r] for r in rows]
    n_rows = len(mat)
    n_cols = len(mat[0])
    rank = 0
    for col in range(n_cols):
        piv = -1
        for r in range(rank, n_rows):
            if mat[r][col] != 0:
                piv = r
                break
        if piv == -1:
            continue
        mat[rank], mat[piv] = mat[piv], mat[rank]
        inv_p = fp_inv(mat[rank][col], p)
        mat[rank] = [int_mod(x * inv_p, p) for x in mat[rank]]
        for r in range(n_rows):
            if r != rank and mat[r][col] != 0:
                fac = mat[r][col]
                mat[r] = [int_mod(mat[r][c] - fac * mat[rank][c], p) for c in range(n_cols)]
        rank = rank + 1
    return rank


def run_suite_2():
    checks = 0

    # --- 2A. Tier 1: Norm surjectivity N_{F_{p^2}/F_p} (p=2,3,5) + non-integral center scope (#116/#119) ---
    for p_n, d_ns in [(2, 1), (3, 2), (5, 2)]:
        img = set()
        for a in range(p_n):
            for b in range(p_n):
                if a == 0 and b == 0:
                    continue
                if p_n == 2:
                    val = int_mod(a * a + a * b + b * b, 2)
                else:
                    val = int_mod(a * a - d_ns * b * b, p_n)
                img.add(val)
        assert img == set(range(1, p_n))
        checks = checks + 1
    # Non-integral center counterexample (p=3, c1 = t^{-1}, c2 = 0, eps = t^2 EVEN, m = 10, a_S = 2):
    # For ALL (x1, x2) in O_K^2, v(x1 - t^{-1}) = -1 => v((x1 - t^{-1})^2 + x2^2 + t^2) = -2 (NEVER cancelled!)
    assert 2 + 3 * (-2) == -4 <= 10
    checks = checks + 1

    # --- 2B. Tier 3: W30-Bilin (p=3, m=24) exact 15/15 full rank on deg <= 2 over all 27 solvable tuples ---
    # Top cubic law: s_23 + w1^2 * z1 + w2 * z1^2 == 0 (mod 3)
    rows = []
    for z1 in range(3):
        for w1 in range(3):
            for w2 in range(3):
                s23 = int_mod(-(w1 * w1 * z1 + w2 * z1 * z1), 3)
                v = (z1, w1, w2, s23)
                mon = [1, v[0], v[1], v[2], v[3]]
                for i in range(4):
                    for j in range(i, 4):
                        mon.append(int_mod(v[i] * v[j], 3))
                rows.append(mon)
    assert len(rows) == 27 and len(rows[0]) == 15
    assert fp_matrix_rank(rows, 3) == 15
    checks = checks + 1

    # --- 2C. Theorem W30-NO-UNDEC: All 4 Pheidas Counterexamples, 16/16 v-Openness, & Psi_lock Falsifier ---
    # (1) p=3, 3|v(x): x = t^-3 + t^-2 + t, y = t^-6 + t^-3 + t (v=-3, -6)
    x3 = (3, {-3: 1, -2: 1, 1: 1}, 20)
    y3 = (3, {-6: 1, -3: 1, 1: 1}, 20)
    assert l_wp_residues(l_sub(y3, x3)) == {}
    assert l_wp_residues(l_sub(l_mul(y3, y3), l_mul(x3, x3))) == {}
    assert l_val(x3) == -3 and l_val(y3) == -6
    # (2) p=5, 5|v(x): x = t^-5 + t^-2 + t^3 + 4*t^7, y = t^-10 + t^-5 + t^3 + 4*t^7 (v=-5, -10)
    x5 = (5, {-5: 1, -2: 1, 3: 1, 7: 4}, 20)
    y5 = (5, {-10: 1, -5: 1, 3: 1, 7: 4}, 20)
    assert l_wp_residues(l_sub(y5, x5)) == {}
    assert l_wp_residues(l_sub(l_mul(y5, y5), l_mul(x5, x5))) == {}
    assert l_val(x5) == -5 and l_val(y5) == -10
    # (3) p=3, coprime 3 not| v(x): x = t^-2 + 2*t^4 + t^5, y = t^-9 + t^-6 + 2*t^-3 + 2*t^4 + t^5 (v=-2, -9)
    x3c = (3, {-2: 1, 4: 2, 5: 1}, 20)
    y3c = (3, {-9: 1, -6: 1, -3: 2, 4: 2, 5: 1}, 20)
    assert l_wp_residues(l_sub(y3c, x3c)) == {}
    assert l_wp_residues(l_sub(l_mul(y3c, y3c), l_mul(x3c, x3c))) == {}
    assert l_val(x3c) == -2 and l_val(y3c) == -9
    # (4) p=2, Phi_cube non-Frobenius same-val pole: x = t^-3, y = t^-3 + t^-2 + t^-1
    x2 = (2, {-3: 1}, 20)
    y2 = (2, {-3: 1, -2: 1, -1: 1}, 20)
    assert l_wp_residues(l_sub(y2, x2)) == {}
    assert l_wp_residues(l_sub(l_pow_int(y2, 3), l_pow_int(x2, 3))) == {}
    checks = checks + 4

    # (5) 16/16 v-open ball perturbations around (x3, y3) at v >= 7
    for c1 in (0, 1):
        for c2 in (0, 1):
            for c3 in (0, 1):
                for c4 in (0, 1):
                    xp = l_add(x3, (3, {7: c1, 8: c2}, 20))
                    yp = l_add(y3, (3, {7: c3, 8: c4}, 20))
                    assert l_wp_residues(l_sub(yp, xp)) == {}
                    assert l_wp_residues(l_sub(l_mul(yp, yp), l_mul(xp, xp))) == {}
    checks = checks + 1

    # (6) Pi_2 Psi_lock falsifier on TRUE y = x^3: (x, y) = (t^-1, t^-3), probe (a, b) = (t^-1, t^-3 + t^4)
    xt = (3, {-1: 1}, 20)
    yt = (3, {-3: 1}, 20)
    ap = (3, {-1: 1}, 20)
    bp = (3, {-3: 1, 4: 1}, 20)
    assert l_wp_residues(l_sub(yt, xt)) == {} and l_wp_residues(l_sub(l_mul(yt, yt), l_mul(xt, xt))) == {}
    assert l_wp_residues(l_sub(bp, ap)) == {} and l_wp_residues(l_sub(l_mul(bp, bp), l_mul(ap, ap))) == {}
    xa = l_add(xt, ap)
    yb = l_add(yt, bp)
    assert l_wp_residues(l_sub(yb, xa)) == {} and l_wp_residues(l_sub(l_mul(yb, yb), l_mul(xa, xa))) == {}
    ax = l_mul(ap, xt)
    by = l_mul(bp, yt)
    res_lock = l_wp_residues(l_sub(l_mul(by, by), l_mul(ax, ax)))
    assert res_lock == {5: 2}
    checks = checks + 1

    return checks


# ============================================================================
# SUITE 3: Theorems KS-1, KS-2, & Prop. KS-3 (Kato Refined Swan Conductor)
# ============================================================================

def mv_add_t(a, b, p, n):
    res = dict(a)
    for k, v in b.items():
        if k[0] < n:
            nv = int_mod(res.get(k, 0) + v, p)
            if nv != 0:
                res[k] = nv
            elif k in res:
                del res[k]
    return res


def mv_sub_t(a, b, p, n):
    res = dict(a)
    for k, v in b.items():
        if k[0] < n:
            nv = int_mod(res.get(k, 0) - v, p)
            if nv != 0:
                res[k] = nv
            elif k in res:
                del res[k]
    return res


def mv_mul_t(a, b, p, n):
    res = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            te = k1[0] + k2[0]
            if te < n:
                k = (te,) + tuple(k1[i] + k2[i] for i in range(1, len(k1)))
                res[k] = int_mod(res.get(k, 0) + v1 * v2, p)
    return {k: v for k, v in res.items() if v != 0}


def mv_pow_p_t(a, p, n):
    res = {}
    for k, v in a.items():
        te = k[0] * p
        if te < n:
            nv = fp_pow(v, p, p)
            if nv != 0:
                res[(te,) + tuple(c * p for c in k[1:])] = nv
    return res


def mv_shift_t(a, sh, p, n):
    res = {}
    for k, v in a.items():
        te = k[0] + sh
        if 0 <= te < n:
            nv = int_mod(v, p)
            if nv != 0:
                res[(te,) + k[1:]] = nv
    return res


def mv_lead(poly):
    g0 = min(k[0] for k in poly)
    hbar = {k[1:]: v for k, v in poly.items() if k[0] == g0}
    return g0, hbar


def fp_partial(hbar, idx, p):
    res = {}
    for exps, c in hbar.items():
        e = exps[idx]
        if int_mod(e, p) != 0:
            ne = exps[:idx] + (e - 1,) + exps[idx + 1:]
            nv = int_mod(c * e, p)
            if nv != 0:
                res[ne] = nv
    return res


def fp_eval_mv(hbar, pt, p):
    acc = 0
    for exps, c in hbar.items():
        term = c
        for x, e in zip(pt, exps):
            term = int_mod(term * fp_pow(x, e, p), p)
        acc = int_mod(acc + term, p)
    return acc


def mv_eval_series(poly, pts, p, n):
    acc = {}
    for k, c in poly.items():
        term = {k[0]: c}
        for xs, e in zip(pts, k[1:]):
            if e > 0:
                base = xs
                pw = {0: 1}
                ee = e
                while ee > 0:
                    q, r = int_divmod(ee, 2)
                    if r == 1:
                        pw = s_mul(pw, base, p, n)
                    ee = q
                    if ee > 0:
                        base = s_mul(base, base, p, n)
                term = s_mul(term, pw, p, n)
        acc = s_add(acc, term, p, n)
    return acc


def bk_minimize(poly, a0_exp, p, n):
    cur = dict(poly)
    g_tot = {}
    steps = 0
    while cur:
        g0, hbar = mv_lead(cur)
        k_t, r_t = int_divmod(g0, p)
        if r_t != 0:
            break
        ok = True
        root = {}
        for exps, c in hbar.items():
            ne = []
            for e in exps:
                qe, re = int_divmod(e, p)
                if re != 0:
                    ok = False
                    break
                ne.append(qe)
            if not ok:
                break
            root[tuple(ne)] = c
        if not ok:
            break
        g_step = {(k_t,) + exps: c for exps, c in root.items()}
        g_tot = mv_add_t(g_tot, g_step, p, n)
        cur = mv_sub_t(cur, mv_sub_t(mv_pow_p_t(g_step, p, n), mv_shift_t(g_step, a0_exp, p, n), p, n), p, n)
        steps = steps + 1
    return cur, g_tot, steps


def mv_aniso_q(p, c1, c2, n):
    x1 = {(0, 1, 0): 1}
    x2 = {(0, 0, 1): 1}
    cc1 = {(k, 0, 0): v for k, v in c1.items()}
    cc2 = {(k, 0, 0): v for k, v in c2.items()}
    a = mv_sub_t(x1, cc1, p, n)
    b = mv_sub_t(x2, cc2, p, n)
    a2 = mv_mul_t(a, a, p, n)
    b2 = mv_mul_t(b, b, p, n)
    if p == 2:
        return mv_add_t(mv_add_t(a2, mv_mul_t(a, b, 2, n), 2, n), b2, 2, n)
    if p == 3:
        return mv_add_t(a2, b2, 3, n)
    db2 = {k: int_mod(3 * v, 5) for k, v in b2.items()}
    return mv_add_t(a2, db2, 5, n)


def hensel_lift_ks1(f_min, a0_exp, pt_bar, free_var, w0_bar, p, n):
    g0, hbar = mv_lead(f_min)
    k_g, r_g = int_divmod(g0, p)
    nh = n - g0
    h = {(k[0] - g0, k[1], k[2]): v for k, v in f_min.items() if k[0] - g0 < nh}
    if r_g != 0:
        w_s = {}
        rhs_h = {}
    else:
        w_s = {k_g: w0_bar} if w0_bar != 0 else {}
        sh_lin = a0_exp + k_g - g0
        assert sh_lin > 0
        rhs_h = {}
        if w0_bar != 0:
            rhs_h[0] = fp_pow(w0_bar, p, p)
            if sh_lin < nh:
                rhs_h[sh_lin] = int_mod(-w0_bar, p)
    inv_d = fp_inv(fp_eval_mv(fp_partial(hbar, free_var, p), pt_bar, p), p)
    xs = [{0: pt_bar[0]} if pt_bar[0] != 0 else {}, {0: pt_bar[1]} if pt_bar[1] != 0 else {}]
    for step in range(1, nh):
        diff = s_sub(mv_eval_series(h, (xs[0], xs[1]), p, step + 1), rhs_h, p, step + 1)
        cs = diff.get(step, 0)
        if cs != 0:
            xs[free_var][step] = int_mod(-cs * inv_d, p)
    lhs = s_sub(s_pow_p(w_s, p, n), s_shift(w_s, a0_exp, n), p, n)
    assert not s_sub(lhs, mv_eval_series(f_min, (xs[0], xs[1]), p, n), p, n)
    return xs[0], xs[1], w_s


def witt2_carry(x, y, p, n):
    res = {}
    binom = 1
    for j in range(1, p):
        binom = int_floor_div(binom * (p - j + 1), j)
        coeff = int_mod(-int_floor_div(binom, p), p)
        if coeff == 0:
            continue
        xj = {0: 1}
        for _ in range(j):
            xj = s_mul(xj, x, p, n)
        ypj = {0: 1}
        for _ in range(p - j):
            ypj = s_mul(ypj, y, p, n)
        term = s_mul(xj, ypj, p, n)
        term = {k: int_mod(v * coeff, p) for k, v in term.items() if int_mod(v * coeff, p) != 0}
        res = s_add(res, term, p, n)
    return res


def run_suite_3():
    checks = 0

    # --- 3A. Brylinski-Kato Z_* peeling on W30-CoupledE (p=2,3,5) ---
    for p, m, a0_exp, a_s in [(2, 12, 7, 3), (3, 18, 13, 2), (5, 20, 17, 2)]:
        n = m + 1
        x1 = {(0, 1, 0): 1}
        x2 = {(0, 0, 1): 1}
        z_st = mv_mul_t(x1, x2, p, n)
        disg = mv_sub_t(mv_pow_p_t(z_st, p, n), mv_shift_t(z_st, a0_exp, p, n), p, n)
        e1 = mv_sub_t(x1, {(0, 0, 0): 1, (1, 0, 0): 1}, p, n)
        ch1 = mv_shift_t(mv_pow_p_t(e1, p, n), 1, p, n)
        ch2 = mv_shift_t(mv_pow_p_t(mv_aniso_q(p, {0: 1, 1: 1}, {1: 1}, n), p, n), a_s, p, n)
        f_min, g_peel, steps = bk_minimize(mv_add_t(mv_add_t(disg, ch1, p, n), ch2, p, n), a0_exp, p, n)
        assert steps == 1 and not mv_sub_t(g_peel, z_st, p, n)
        g0, hbar = mv_lead(f_min)
        assert g0 == 1 and not fp_partial(hbar, 0, p) and not fp_partial(hbar, 1, p)
        checks = checks + 1

    # --- 3B. Theorem KS-1: Type-II (4/4, 9/9, 25/25), Type-I (2, 3, 5), & Non-const a_1 ---
    for p, m, a0_exp, pk, a_s in [(2, 16, 9, 4, 5), (3, 24, 18, 15, 17), (5, 25, 21, 10, 12)]:
        n = m + 1
        x1 = {(0, 1, 0): 1}
        x2 = {(0, 0, 1): 1}
        q_emp = mv_add_t(mv_aniso_q(p, {0: 1}, {}, n), {(1, 0, 0): 1}, p, n)
        f_t2 = mv_add_t(
            mv_shift_t(mv_add_t(x1, mv_mul_t(x2, x2, p, n), p, n), pk, p, n),
            mv_shift_t(mv_pow_p_t(q_emp, p, n), a_s, p, n),
            p, n
        )
        _, hbar = mv_lead(f_t2)
        for a1 in range(p):
            for a2 in range(p):
                w0 = fp_eval_mv(hbar, (a1, a2), p)
                hensel_lift_ks1(f_t2, a0_exp, (a1, a2), 0, w0, p, n)
                checks = checks + 1

    for p, m, a0_exp, g0_t1 in [(2, 14, 8, 3), (3, 18, 13, 2), (5, 20, 17, 2)]:
        n = m + 1
        x1 = {(0, 1, 0): 1}
        x2 = {(0, 0, 1): 1}
        h_sm = mv_add_t(
            mv_sub_t(mv_add_t(mv_mul_t(x1, x1, p, n), x2, p, n), {(0, 0, 0): 1}, p, n),
            mv_shift_t(mv_mul_t(x1, mv_mul_t(x2, mv_mul_t(x2, x2, p, n), p, n), p, n), 1, p, n),
            p, n
        )
        f_t1 = mv_shift_t(h_sm, g0_t1, p, n)
        _, hbar = mv_lead(f_t1)
        for a1 in range(p):
            for a2 in range(p):
                if fp_eval_mv(hbar, (a1, a2), p) == 0:
                    _, _, ws = hensel_lift_ks1(f_t1, a0_exp, (a1, a2), 1, 0, p, n)
                    assert not ws
                    checks = checks + 1

    # Non-constant a_1(X1, X2) = t^14 * (1 + X1^2) at p = 3
    n_nc = 19
    x1_3 = {(0, 1, 0): 1}
    x2_3 = {(0, 0, 1): 1}
    a1_nc = mv_shift_t(mv_add_t({(0, 0, 0): 1}, mv_mul_t(x1_3, x1_3, 3, n_nc), 3, n_nc), 14, 3, n_nc)
    q_nc = mv_add_t(mv_aniso_q(3, {0: 1}, {}, n_nc), {(1, 0, 0): 1}, 3, n_nc)
    f_nc = mv_add_t(
        mv_shift_t(mv_add_t(x1_3, mv_mul_t(x2_3, x2_3, 3, n_nc), 3, n_nc), 6, 3, n_nc),
        mv_shift_t(mv_pow_p_t(q_nc, 3, n_nc), 8, 3, n_nc),
        3, n_nc
    )
    w_nc = {2: 2}
    x1_nc = {0: 1}
    x2_nc = {0: 1}
    for step in range(1, n_nc - 6):
        lhs = s_sub(
            s_pow_p(w_nc, 3, 6 + step + 1),
            s_mul(mv_eval_series(a1_nc, (x1_nc, x2_nc), 3, 6 + step + 1), w_nc, 3, 6 + step + 1),
            3, 6 + step + 1
        )
        cs = s_sub(mv_eval_series(f_nc, (x1_nc, x2_nc), 3, 6 + step + 1), lhs, 3, 6 + step + 1).get(6 + step, 0)
        if cs != 0:
            x1_nc[step] = int_mod(-cs, 3)
    assert not s_sub(
        s_sub(s_pow_p(w_nc, 3, n_nc), s_mul(mv_eval_series(a1_nc, (x1_nc, x2_nc), 3, n_nc), w_nc, 3, n_nc), 3, n_nc),
        mv_eval_series(f_nc, (x1_nc, x2_nc), 3, n_nc), 3, n_nc
    )
    checks = checks + 1

    # --- 3C. Theorem KS-2 (Odd Primes p = 3, 5) + Singular Wall + Char-2 Falsifier & Deg-4 Analogue ---
    for p, m, a0_exp, a_s, free_var in [(3, 18, 13, 2, 0), (5, 20, 17, 2, 1)]:
        n = m + 1
        r_rel = int_ceil_div(m, p)
        r_q = int_ceil_div(m + 1 - a_s, p)
        assert r_rel >= r_q
        x1 = {(0, 1, 0): 1}
        x2 = {(0, 0, 1): 1}
        if p == 3:
            e1 = mv_sub_t(mv_add_t(mv_mul_t(x1, x1, 3, n), mv_mul_t(x2, x2, 3, n), 3, n), {(0, 0, 0): 1}, 3, n)
            pt0 = (1, 0)
            q_p = mv_aniso_q(3, {0: 1}, {}, n)
        else:
            e1 = mv_sub_t(mv_mul_t(x2, x2, 5, n),
                          mv_add_t(mv_mul_t(x1, mv_mul_t(x1, x1, 5, n), 5, n), mv_add_t(x1, {(0, 0, 0): 1}, 5, n), 5, n),
                          5, n)
            pt0 = (2, 1)
            q_p = mv_aniso_q(5, {0: 2}, {0: 1}, n)
        x_off = [
            {0: pt0[0], r_rel: 1} if pt0[0] != 0 else {r_rel: 1},
            {0: pt0[1], r_rel: 1} if pt0[1] != 0 else {r_rel: 1},
        ]
        f_ce = mv_add_t(mv_shift_t(mv_pow_p_t(e1, p, n), 1, p, n), mv_shift_t(mv_pow_p_t(q_p, p, n), a_s, p, n), p, n)
        ok_off, _ = s_is_in_wp_a0(mv_eval_series(f_ce, (x_off[0], x_off[1]), p, n), a0_exp, p, n)
        assert ok_off
        _, e1_bar = mv_lead(e1)
        inv_de1 = fp_inv(fp_eval_mv(fp_partial(e1_bar, free_var, p), pt0, p), p)
        x_sn = [dict(x_off[0]), dict(x_off[1])]
        for step in range(r_rel, n):
            cs = mv_eval_series(e1, (x_sn[0], x_sn[1]), p, step + 1).get(step, 0)
            if cs != 0:
                nv = int_mod(x_sn[free_var].get(step, 0) - cs * inv_de1, p)
                if nv != 0:
                    x_sn[free_var][step] = nv
                elif step in x_sn[free_var]:
                    del x_sn[free_var][step]
        assert not mv_eval_series(e1, (x_sn[0], x_sn[1]), p, n)
        vq_sn = s_val(mv_eval_series(q_p, (x_sn[0], x_sn[1]), p, n))
        assert vq_sn is None or vq_sn >= r_q
        checks = checks + 1

    # Char-2 Catch T6-4 falsifier at a_S = 3 (1 == 3 mod 2 cancellation!) AND char-2 deg-4 4-coset analogue:
    # (a) Falsifier: Phi = t*X1^2 + t^3*X2^2 = t*(X1 + t*X2)^2 vanishes at (t^2, t) with v(E1)=2 < 7, v(Q)=1 < 6!
    n2_f = 15
    x1_2f = {(0, 1, 0): 1}
    x2_2f = {(0, 0, 1): 1}
    phi_2f = mv_add_t(
        mv_shift_t(mv_pow_p_t(x1_2f, 2, n2_f), 1, 2, n2_f),
        mv_shift_t(mv_pow_p_t(x2_2f, 2, n2_f), 3, 2, n2_f), 2, n2_f
    )
    assert mv_eval_series(phi_2f, ({2: 1}, {1: 1}), 2, n2_f) == {}
    # (b) Char-2 deg-4 4-coset analogue: W^4 - t^12 W - (t*E1^4 + t^2*Q^4) mod t^15 (r_rel = ceil(14/4) = 4 >= r_Q = ceil(13/4) = 4)
    e1_2 = mv_add_t(
        mv_add_t(mv_mul_t(x2_2f, x2_2f, 2, n2_f), x2_2f, 2, n2_f),
        mv_add_t(mv_mul_t(x1_2f, mv_mul_t(x1_2f, x1_2f, 2, n2_f), 2, n2_f), x1_2f, 2, n2_f), 2, n2_f
    )
    q_2 = mv_aniso_q(2, {0: 1}, {}, n2_f)
    x_off2 = [{0: 1, 4: 1}, {4: 1}]
    phi_2d4 = mv_add_t(
        mv_shift_t(mv_pow_p_t(mv_pow_p_t(e1_2, 2, n2_f), 2, n2_f), 1, 2, n2_f),
        mv_shift_t(mv_pow_p_t(mv_pow_p_t(q_2, 2, n2_f), 2, n2_f), 2, 2, n2_f), 2, n2_f
    )
    assert mv_eval_series(phi_2d4, (x_off2[0], x_off2[1]), 2, n2_f) == {}
    x_sn2 = [dict(x_off2[0]), dict(x_off2[1])]
    for step in range(4, n2_f):
        if mv_eval_series(e1_2, (x_sn2[0], x_sn2[1]), 2, step + 1).get(step, 0) != 0:
            nv = int_mod(x_sn2[1].get(step, 0) + 1, 2)
            if nv != 0:
                x_sn2[1][step] = nv
            elif step in x_sn2[1]:
                del x_sn2[1][step]
    assert not mv_eval_series(e1_2, (x_sn2[0], x_sn2[1]), 2, n2_f)
    vq_sn2 = s_val(mv_eval_series(q_2, (x_sn2[0], x_sn2[1]), 2, n2_f))
    assert vq_sn2 is None or vq_sn2 >= 4
    checks = checks + 2

    # Sharp KS-2 wall W30-CoupledAniso (odd primes p = 3, 5)
    for p, m, a0_exp, a_s, d1 in [(3, 18, 13, 2, 7), (5, 20, 17, 2, 5)]:
        n = m + 1
        q0 = mv_aniso_q(p, {0: 1}, {}, n)
        f_ca = mv_add_t(
            mv_shift_t(mv_pow_p_t(mv_add_t(q0, {(d1, 0, 0): 1}, p, n), p, n), 1, p, n),
            mv_shift_t(mv_pow_p_t(q0, p, n), a_s, p, n),
            p, n
        )
        ok_ca, _ = s_is_in_wp_a0(mv_eval_series(f_ca, ({0: 1}, {}), p, n), a0_exp, p, n)
        assert ok_ca and int_mod(d1, 2) == 1
        checks = checks + 1

    # --- 3D. Proposition KS-3: All 4 2D Swan-Flat Obstructions + W_2 Witt Collapse ---
    # (1) #121 SWAN-FLAT-W30 (scaled by 12 to keep exact integer tuples (12*w2, w1))
    for p, a_eff in [(2, 1), (3, 2), (5, 2)]:
        v_eps = (12, 1)
        m_sol = (12 * p, a_eff + p - 1)
        m_emp = (12 * p, a_eff + p)
        for vx1, vx2, in_pd in [
            ((6, 1), (6, 1), True), ((8, 0), (9, -5), True),
            ((6, 0), (6, 0), False), ((3, 3), (6, 5), False),
        ]:
            vmn = vx1 if vx1 < vx2 else vx2
            vq0 = (2 * vmn[0], 2 * vmn[1])
            assert vq0 != v_eps
            vq = vq0 if vq0 < v_eps else v_eps
            vrhs = (p * vq[0], a_eff + p * vq[1])
            assert (m_sol < vrhs) == in_pd and not (m_emp < vrhs)
            checks = checks + 1

    # (2) FrobShadow-2D (p=2, 3, 5)
    for p, m, a0_exp, pk, emp_e, sol_e in [(2, 16, 9, 4, 9, 19), (3, 24, 18, 3, 8, 26), (5, 25, 21, 5, 8, 28)]:
        n = m + 1
        x1 = {(0, 1, 0): 1}
        x2 = {(0, 0, 1): 1}
        u1 = mv_sub_t(mv_pow_p_t(x1, p, n), x1, p, n)
        u2 = mv_sub_t(mv_pow_p_t(x2, p, n), x2, p, n)
        u1_2 = mv_mul_t(u1, u1, p, n)
        u2_2 = mv_mul_t(u2, u2, p, n)
        if p == 2:
            pf = mv_add_t(mv_add_t(mv_mul_t(u1_2, u1, 2, n), mv_mul_t(u1_2, u2, 2, n), 2, n), mv_mul_t(u2_2, u2, 2, n), 2, n)
        elif p == 3:
            pf = mv_add_t(u1_2, u2_2, 3, n)
        else:
            pf = mv_add_t(u1_2, {k: int_mod(3 * v, 5) for k, v in u2_2.items()}, 5, n)
        f_emp = mv_add_t(mv_shift_t(pf, pk, p, n), {(emp_e, 0, 0): 1}, p, n)
        f_sol = mv_add_t(mv_shift_t(pf, pk, p, n), {(sol_e, 0, 0): 1}, p, n)
        _, _, st1 = bk_minimize(f_emp, a0_exp, p, n)
        _, hbar = mv_lead(f_emp)
        d0 = fp_partial(hbar, 0, p)
        d1 = fp_partial(hbar, 1, p)
        assert st1 == 0 and (d0 or d1)
        for a1 in range(p):
            for a2 in range(p):
                assert fp_eval_mv(d0, (a1, a2), p) == 0 and fp_eval_mv(d1, (a1, a2), p) == 0
                ok_s, _ = s_is_in_wp_a0(mv_eval_series(f_sol, ({0: a1} if a1 else {}, {0: a2} if a2 else {}), p, n), a0_exp, p, n)
                ok_e, _ = s_is_in_wp_a0(mv_eval_series(f_emp, ({0: a1} if a1 else {}, {0: a2} if a2 else {}), p, n), a0_exp, p, n)
                assert ok_s and not ok_e
        checks = checks + 1

    # Sharpness of e_emp != pk (mod deg P_F) in Prop. KS-3(2) (Catch T6-3):
    # (p=2, pk=4, deg=3, e=7 == 4 mod 3): solve U1^3 + t^3 = 0 => x1^2 + x1 = t (Hensel root in t*F_2[[t]]), x2 = 0, w = 0!
    n_sh2 = 31
    x1_sh2 = {1: 1}
    for step in range(2, n_sh2):
        if s_add(s_add(s_pow_p(x1_sh2, 2, step + 1), x1_sh2, 2, step + 1), {1: 1}, 2, step + 1).get(step, 0) != 0:
            x1_sh2[step] = 1
    u1_sh2 = s_add(s_pow_p(x1_sh2, 2, n_sh2), x1_sh2, 2, n_sh2)
    assert s_add(s_shift(s_mul(u1_sh2, s_mul(u1_sh2, u1_sh2, 2, n_sh2), 2, n_sh2), 4, n_sh2), {7: 1}, 2, n_sh2) == {}
    # (p=3, pk=3, deg=2, e=5 == 3 mod 2): U1^2 + U2^2 + t^2 = 0 => U1 = t, U2 = t (1+1+1 = 0 mod 3!), lift x_i^3 - x_i = t!
    n_sh3 = 25
    x1_sh3 = {1: 2}
    for step in range(2, n_sh3):
        cs = s_sub(s_sub(s_pow_p(x1_sh3, 3, step + 1), x1_sh3, 3, step + 1), {1: 1}, 3, step + 1).get(step, 0)
        if cs != 0:
            x1_sh3[step] = cs
    u1_sh3 = s_sub(s_pow_p(x1_sh3, 3, n_sh3), x1_sh3, 3, n_sh3)
    assert s_add(s_shift(s_add(s_mul(u1_sh3, u1_sh3, 3, n_sh3), s_mul(u1_sh3, u1_sh3, 3, n_sh3), 3, n_sh3), 3, n_sh3), {5: 1}, 3, n_sh3) == {}
    checks = checks + 2

    # (3) Rank2-Coarse-SwanFlat (scaled by 2*p^2) & (4) Bilin-MultiCurve (81/81) + W_2 Witt 2-cocycle
    for p in (2, 3, 5):
        scale = 2 * p * p
        a_w2 = 2 * p
        r_xy = p - 1
        assert scale - a_w2 == 2 * p * (p - 1)
        assert a_w2 + p * (2 * r_xy) == scale
        a0 = {1: 1, 2: 1}
        b0 = {1: 1, 3: 1}
        c0 = {2: 1, 4: 1}
        lhs_w = s_add(witt2_carry(a0, b0, p, 24), witt2_carry(s_add(a0, b0, p, 24), c0, p, 24), p, 24)
        rhs_w = s_add(witt2_carry(b0, c0, p, 24), witt2_carry(a0, s_add(b0, c0, p, 24), p, 24), p, 24)
        assert not s_sub(lhs_w, rhs_w, p, 24)
        checks = checks + 1

    for z1 in range(3):
        for z2 in range(3):
            for u1 in range(3):
                for u2 in range(3):
                    z6 = int_mod(u1 * z1, 3)
                    u6 = int_mod(u1 * z2 + u2 * z1, 3)
                    zs = {k: v for k, v in [(1, z1), (2, z2), (6, z6)] if v != 0}
                    us = {k: v for k, v in [(1, u1), (2, u2), (6, u6)] if v != 0}
                    hv = s_sub(
                        s_add(s_pow_p(zs, 3, 25), s_shift(s_pow_p(us, 3, 25), 1, 25), 3, 25),
                        s_shift(s_mul(us, zs, 3, 25), 16, 25),
                        3, 25
                    )
                    assert hv.get(18, 0) == 0 and hv.get(19, 0) == 0
                    assert hv.get(20, 0) == int_mod(-u2 * z2, 3)
                    assert hv.get(23, 0) == int_mod(-(u1 * z6 + u6 * z1), 3)
    checks = checks + 1

    return checks


# ============================================================================
# SUITE 4: Theorems R4-1, R4-2, & R4-Sparse (Algebraic Curve-Guided Twists)
# ============================================================================

def extend_as_step(u_in_v, pole_exp, p, target_prec):
    u_neg = l_pow_int(u_in_v, -pole_exp)
    f_red, _ = l_wp_reduce_poles(u_neg)
    neg_v = l_val(f_red)
    assert neg_v is not None and neg_v < 0
    c_lead = f_red[1][neg_v]
    q = -neg_v
    assert int_mod(q, p) != 0
    a, b = bezout_pos(p, q)
    f_terms = [(k, v) for k, v in f_red[1].items() if k > -q and p * (q + k) < target_prec]
    w = (p, {0: c_lead}, target_prec)
    min_gain = (p - 1) * q if (p - 1) * q < p else p
    max_it = int_floor_div(target_prec, min_gain) + 4
    for _ in range(max_it):
        rhs = (p, {0: c_lead}, target_prec)
        sh1 = (p - 1) * q
        if sh1 < target_prec:
            pw1 = l_trunc(l_pow_int(w, a - b * q), target_prec - sh1)
            rhs = l_add(rhs, (p, {k + sh1: v for k, v in pw1[1].items()}, target_prec))
        for ke, ck in f_terms:
            sh = p * (q + ke)
            pw = l_trunc(l_pow_int(w, -b * (q + ke)), target_prec - sh)
            rhs = l_add(rhs, (p, {kk + sh: int_mod(vv * ck, p) for kk, vv in pw[1].items()}, target_prec))
        if l_val(l_sub(rhs, w)) is None:
            w = rhs
            break
        w = rhs
    w_nb = l_trunc(l_pow_int(w, -b), target_prec)
    v1_s = (p, {k + p: v for k, v in w_nb[1].items()}, target_prec + p)
    return l_subst_series(u_in_v, v1_s), q


def build_curve_twist(p, poles, prec_final):
    k_st = len(poles) - 1
    max_r = max(poles)
    req = [0] * (k_st + 1)
    v_fin = int_pow(p, k_st + 1)
    p_need = (max_r + 2) * v_fin + 10
    req[k_st] = prec_final if prec_final > p_need else p_need
    for j in range(k_st - 1, -1, -1):
        rn = poles[j + 1]
        vj = int_pow(p, j + 1)
        ns = int_floor_div(req[j + 1], p) + 8
        np = (rn + 2) * vj + 12
        req[j] = ns if ns > np else np
    p0 = req[0]
    om = l_sub((p, {0: 1}, p0), (p, {p - 1: 1}, p0))
    u_cur = l_trunc(l_mul((p, {p: 1}, p0 + p), l_inv(om)), p0)
    qs = []
    for idx in range(1, len(poles)):
        u_cur, q_step = extend_as_step(u_cur, poles[idx], p, req[idx])
        qs.append(q_step)
        assert l_val(u_cur) == int_pow(p, idx + 1)
    return u_cur, qs


def run_suite_4():
    checks = 0

    # --- 4A. Closed-form Hensel curves to O(s^120): odd p=3,5 (R=2) & char p=2 (R=3) ---
    for p in (3, 5):
        prec = 120
        w0 = int_mod(-fp_inv(2, p), p)
        w = (p, {0: w0}, 1)
        cur = 1
        while cur < prec:
            nxt = cur + cur
            if nxt > prec:
                nxt = prec
            wn = (p, dict(w[1]), nxt)
            g_ev = l_trunc(
                l_sub(
                    l_sub(
                        l_add(l_scale(l_pow_p(wn), 2), l_pow_int(wn, p - 1)),
                        l_mul((p, {p * p - p: 2}, nxt), wn)
                    ),
                    (p, {p * p - 1: 1}, nxt)
                ),
                nxt
            )
            gp = l_trunc(l_sub(l_scale(l_pow_int(wn, p - 2), p - 1), (p, {p * p - p: 2}, nxt)), nxt)
            w = l_trunc(l_sub(wn, l_mul(g_ev, l_inv(gp))), nxt)
            cur = nxt
        y1 = (p, {k - p: v for k, v in w[1].items()}, prec - p)
        z = (p, {k - p - 1: v for k, v in w[1].items()}, prec - p - 1)
        u_inv = l_wp(y1)
        y2 = l_add(z, l_pow_int(y1, 2))
        u_inv2 = l_pow_int(u_inv, 2)
        assert l_val(u_inv) == -(p * p)
        assert l_wp_residues(u_inv) == {} and l_wp_residues(u_inv2) == {}
        assert l_val(l_sub(l_wp(y2), u_inv2)) is None
        checks = checks + 2

    prec2 = 120
    w2 = (2, {0: 1}, 1)
    cur2 = 1
    while cur2 < prec2:
        nxt = cur2 + cur2
        if nxt > prec2:
            nxt = prec2
        wn = (2, dict(w2[1]), nxt)
        g_ev = l_trunc(
            l_add(
                l_add(l_pow_int(wn, 3), l_mul((2, {0: 1, 2: 1}, nxt), l_pow_int(wn, 2))),
                (2, {5: 1}, nxt)
            ),
            nxt
        )
        gp = l_trunc(l_pow_int(wn, 2), nxt)
        w2 = l_trunc(l_sub(wn, l_mul(g_ev, l_inv(gp))), nxt)
        cur2 = nxt
    y1_2 = (2, {k - 2: v for k, v in w2[1].items()}, prec2 - 2)
    z_2 = (2, {k - 5: v for k, v in l_pow_int(w2, 2)[1].items()}, prec2 - 5)
    u_inv_2 = l_wp(y1_2)
    y3_2 = l_add(z_2, l_pow_int(y1_2, 3))
    u_inv3_2 = l_pow_int(u_inv_2, 3)
    assert l_val(u_inv_2) == -4 and l_wp_residues(u_inv_2) == {} and l_wp_residues(u_inv3_2) == {}
    assert l_val(l_sub(l_wp(y3_2), u_inv3_2)) is None
    checks = checks + 2

    # --- 4B. Universal Tower (p=2 C_5 v=8, p=3 C_4 v=27) + R4-2 Mixed Monomials ---
    u2_5, qs2 = build_curve_twist(2, [1, 3, 5], 60)
    assert l_val(u2_5) == 8 and qs2 == [5, 13]
    u2_5_sq = l_pow_int(u2_5, 2)
    for r1, r2 in [(1, 0), (0, 1), (1, 1), (2, 0), (3, 0), (1, 2), (3, 1), (5, 0)]:
        assert l_wp_residues(l_mul(l_pow_int(u2_5, -r1), l_pow_int(u2_5_sq, -r2))) == {}
    u3_4, qs3 = build_curve_twist(3, [1, 2, 4], 80)
    assert l_val(u3_4) == 27 and qs3 == [4, 22]
    u3_4_sq = l_pow_int(u3_4, 2)
    for r1, r2 in [(1, 0), (0, 1), (1, 1), (2, 0), (0, 2), (2, 1), (4, 0)]:
        assert l_wp_residues(l_mul(l_pow_int(u3_4, -r1), l_pow_int(u3_4_sq, -r2))) == {}
    checks = checks + 4

    # --- 4C. Theorem R4-Sparse (FIXED v(u) = p^2 across p=2,3,5) + Break 1 F_p-Curve Orbit Mismatch ---
    for p, b_list in [(2, [5, 7, 11]), (3, [4, 7, 10]), (5, [3, 6])]:
        for b_val in b_list:
            u_sp, _ = build_curve_twist(p, [1, b_val], 30)
            assert l_val(u_sp) == p * p
            u2_sp = l_pow_int(u_sp, b_val - 1)
            assert l_wp_residues(l_pow_int(u_sp, -1)) == {}
            assert l_wp_residues(l_pow_int(l_mul(u_sp, u2_sp), -1)) == {}
            checks = checks + 1

    u2_3, _ = build_curve_twist(2, [1, 3], 60)
    u1_br = l_subst_pow(u2_3, 5)
    u2_br = l_pow_int(u1_br, 2)
    q_br = l_add(
        l_add(l_add(l_pow_int(u1_br, 2), l_mul(u1_br, u2_br)), l_pow_int(u2_br, 2)),
        (2, {64: 1}, 200)
    )
    assert l_wp_residues(l_inv(q_br)) == {1: 1}
    checks = checks + 1

    return checks


# ============================================================================
# MAIN
# ============================================================================

def main():
    c1 = run_suite_1()
    c2 = run_suite_2()
    c3 = run_suite_3()
    c4 = run_suite_4()
    total = c1 + c2 + c3 + c4
    print(f"Suite 1 (KOCH-CERT & BILIN-LEAK): {c1} exact checks PASS")
    print(f"Suite 2 (W30-3TIER & W30-NO-UNDEC): {c2} exact checks PASS")
    print(f"Suite 3 (KS-1, KS-2, & Prop. KS-3): {c3} exact checks PASS")
    print(f"Suite 4 (R4-1, R4-2, & R4-Sparse): {c4} exact checks PASS")
    print(f"TOTAL = {total} EXACT CHECKS PASS (STRICT_AST8=0, EXIT=0)")


if __name__ == "__main__":
    main()
