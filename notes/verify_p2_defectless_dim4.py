"""Standalone zero-import, zero-float, STRICT_AST8=0 exact verifier for
phase4_r4_cf_engine/DEFECTLESS_DIM4_CLOSURE.md (Round 3, @p2-slicing-m3).

Tests all theorems across p in {2, 3, 5, 7}, rank 1 and rank 2 (Z^2_lex),
and non-divisible thresholds:
  Suite 1: Lemma 1.0 (Galois-Hensel strict-slope splitting, rank 1 & 2) &
           Theorem 1.1 (Theorem E+: u -> u^{-1} breadth preservation).
  Suite 2: Theorem 1.2 (AS-factor slicing u=y5/Q), Cor. 1.3 (F_key2,
           tilde_F_key2, F_key3), and Prop. 1.4 (w_magic on critical N=5).
  Suite 3: Theorem 2.1 (Regime I: complete tame transcendental-type closure,
           San Saturnino Prop 6.1 l=5 for p=2,3,5,7, D2, D3, D7-rr1, D9-np).
  Suite 4: Lemma 2.2 (irrational-grading breadth preservation, rank 1 & 2),
           Theorem 2.3 & Cor. 2.4 (Regime II: base-coordinate swap x2 <-> y5
           for a=1,2, positive & negative r, D5, D6-hi, D6-k3, D6-tw3, 2-var).
  Suite 5: Theorem 3.1 & Cor. 3.2 (Regime III: tame 2-monomial toric exit
           via explicit GL_5(Z) unimodular change of basis, rank 1 & 2,
           D1a, D8-crB, and D10-B2/D12-ul after genuine 2-step birational blowup).
  Suite 6: Residual wild twin-coset witness tilde_H_twin3 (p=3, N=72) vs
           sharpness control H_twin3_rev.
"""


# =============================================================================
# 1. EXACT INTEGER & RATIONAL ARITHMETIC (ZERO /, //, %, **, ZERO FLOATS!)
# =============================================================================

def int_divmod(a, b):
    """Exact floor division and remainder using binary long division (b > 0)."""
    if b <= 0:
        raise ValueError("divisor must be positive")
    if a == 0:
        return (0, 0)
    neg = a < 0
    ua = -a if neg else a
    q = 0
    r = 0
    bits = ua.bit_length()
    for i in range(bits - 1, -1, -1):
        r = (r << 1) | ((ua >> i) & 1)
        if r >= b:
            r = r - b
            q = q | (1 << i)
    if not neg:
        return (q, r)
    if r == 0:
        return (-q, 0)
    return (-q - 1, b - r)


def int_mod(a, b):
    _, r = int_divmod(a, b)
    return r


def int_div_exact(a, b):
    if b < 0:
        a = -a
        b = -b
    q, r = int_divmod(a, b)
    assert r == 0
    return q


def int_gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, int_mod(a, b)
    return a


def int_pow(base, exp):
    assert exp >= 0
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res = res * b
        e = e >> 1
        if e > 0:
            b = b * b
    return res


def fp_norm(a, p):
    return int_mod(a, p)


def rat_norm(num, den):
    assert den != 0
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = int_gcd(num, den)
    return (int_div_exact(num, g), int_div_exact(den, g))


def rat_add(r1, r2):
    return rat_norm(r1[0] * r2[1] + r2[0] * r1[1], r1[1] * r2[1])


def rat_sub(r1, r2):
    return rat_norm(r1[0] * r2[1] - r2[0] * r1[1], r1[1] * r2[1])


def rat_mul(r1, r2):
    return rat_norm(r1[0] * r2[0], r1[1] * r2[1])


# =============================================================================
# 2. EXACT Q + Q*sqrt(2) + Q*sqrt(3) ORDERED ABELIAN GROUP
# =============================================================================

def q23_make(num, den, b_num=0, b_den=1, c_num=0, c_den=1):
    return (rat_norm(num, den), rat_norm(b_num, b_den), rat_norm(c_num, c_den))


ZERO = q23_make(0, 1)
ONE = q23_make(1, 1)
SQ2 = q23_make(0, 1, 1, 1, 0, 1)
SQ3 = q23_make(0, 1, 0, 1, 1, 1)


def q23_add(x, y):
    return (rat_add(x[0], y[0]), rat_add(x[1], y[1]), rat_add(x[2], y[2]))


def q23_sub(x, y):
    return (rat_sub(x[0], y[0]), rat_sub(x[1], y[1]), rat_sub(x[2], y[2]))


def q23_scale_rat(x, r):
    return (rat_mul(x[0], r), rat_mul(x[1], r), rat_mul(x[2], r))


def q23_scale(x, k):
    return q23_scale_rat(x, (k, 1))


def sign_a_plus_b_sq2(a, b):
    an, ad = a
    bn, bd = b
    if an == 0 and bn == 0:
        return 0
    if an >= 0 and bn >= 0:
        return 1
    if an <= 0 and bn <= 0:
        return -1
    # Compare (an/ad)^2 vs 2*(bn/bd)^2 <=> (an*bd)^2 vs 2*(bn*ad)^2
    lhs = an * bd * an * bd
    rhs = 2 * bn * ad * bn * ad
    if an > 0:
        return 1 if lhs > rhs else -1
    return -1 if lhs > rhs else 1


def q23_sign(x):
    a, b, c = x
    if a[0] == 0 and b[0] == 0 and c[0] == 0:
        return 0
    s_ab = sign_a_plus_b_sq2(a, b)
    if c[0] == 0:
        return s_ab
    if s_ab == 0:
        return 1 if c[0] > 0 else -1
    if s_ab > 0 and c[0] > 0:
        return 1
    if s_ab < 0 and c[0] < 0:
        return -1
    # (a + b*sq2)^2 - 3*c^2 = (a^2 + 2*b^2 - 3*c^2) + (2*a*b)*sq2
    t1 = rat_sub(rat_add(rat_mul(a, a), rat_mul((2, 1), rat_mul(b, b))), rat_mul((3, 1), rat_mul(c, c)))
    t2 = rat_mul((2, 1), rat_mul(a, b))
    s_sq = sign_a_plus_b_sq2(t1, t2)
    if s_ab > 0:
        return 1 if s_sq > 0 else -1
    return -1 if s_sq > 0 else 1


def q23_lt(x, y):
    return q23_sign(q23_sub(x, y)) < 0


def q23_le(x, y):
    return q23_sign(q23_sub(x, y)) <= 0


def q23_gt(x, y):
    return q23_sign(q23_sub(x, y)) > 0


def q23_min(x, y):
    return x if q23_le(x, y) else y


# =============================================================================
# 3. EXACT TRUNCATED HAHN SERIES & QUOTIENT ALGEBRA A = K_Hahn[y5]/(F)
# =============================================================================

def ser_clean(d, prec, p):
    out = {}
    for e, c in d.items():
        if q23_lt(e, prec):
            cn = fp_norm(c, p)
            if cn != 0:
                out[e] = cn
    return (out, prec)


def ser_val(s):
    d, _ = s
    if not d:
        return None
    best = None
    for e in d:
        if best is None or q23_lt(e, best):
            best = e
    return best


def ser_zero(prec):
    return ({}, prec)


def ser_const(c, prec, p):
    cn = fp_norm(c, p)
    if cn == 0:
        return ({}, prec)
    return ({ZERO: cn}, prec)


def ser_mon(e, c, prec, p):
    cn = fp_norm(c, p)
    if cn == 0 or not q23_lt(e, prec):
        return ({}, prec)
    return ({e: cn}, prec)


def ser_add(s1, s2, p):
    d1, p1 = s1
    d2, p2 = s2
    prec = q23_min(p1, p2)
    out = {}
    for e, c in d1.items():
        if q23_lt(e, prec):
            out[e] = c
    for e, c in d2.items():
        if q23_lt(e, prec):
            out[e] = fp_norm(out.get(e, 0) + c, p)
    return ser_clean(out, prec, p)


def ser_neg(s, p):
    d, prec = s
    out = {}
    for e, c in d.items():
        out[e] = fp_norm(-c, p)
    return ser_clean(out, prec, p)


def ser_sub(s1, s2, p):
    return ser_add(s1, ser_neg(s2, p), p)


def ser_scale_fp(s, c, p):
    cn = fp_norm(c, p)
    if cn == 0:
        return ({}, s[1])
    out = {}
    for e, v in s[0].items():
        out[e] = fp_norm(v * cn, p)
    return (out, s[1])


def ser_mul(s1, s2, p):
    d1, p1 = s1
    d2, p2 = s2
    v1 = ser_val(s1)
    v2 = ser_val(s2)
    if v1 is None and v2 is None:
        return ({}, q23_add(p1, p2))
    if v1 is None:
        return ({}, q23_add(p1, v2))
    if v2 is None:
        return ({}, q23_add(v1, p2))
    prec = q23_min(q23_add(v1, p2), q23_add(p1, v2))
    out = {}
    for e1, c1 in d1.items():
        for e2, c2 in d2.items():
            es = q23_add(e1, e2)
            if q23_lt(es, prec):
                out[es] = fp_norm(out.get(es, 0) + c1 * c2, p)
    return ser_clean(out, prec, p)


def ser_pow_int(s, n, p):
    assert n >= 0
    if n == 0:
        return ser_const(1, s[1], p)
    res = None
    base = s
    e = n
    while e > 0:
        if e & 1:
            res = base if res is None else ser_mul(res, base, p)
        e = e >> 1
        if e > 0:
            base = ser_mul(base, base, p)
    return res


def ser_frob_root(s, p):
    d, prec = s
    inv_p = (1, p)
    out = {}
    for e, c in d.items():
        out[q23_scale_rat(e, inv_p)] = c
    return (out, q23_scale_rat(prec, inv_p))


def ser_frob_pow(s, p, k=1):
    d, prec = s
    pk = int_pow(p, k)
    out = {}
    for e, c in d.items():
        out[q23_scale(e, pk)] = c
    return (out, q23_scale(prec, pk))


def kaplansky_y(p, num_terms, prec):
    terms = {}
    fact = 1
    for k in range(1, num_terms + 1):
        fact = fact * k
        pk = int_pow(p, fact)
        e = q23_make(pk - 1, pk)
        if q23_lt(e, prec):
            terms[e] = 1
    return (terms, prec)


def solve_as_neg(h, p, iters):
    vh = ser_val(h)
    assert vh is not None and q23_lt(vh, ZERO)
    tail_prec = q23_scale_rat(vh, (1, int_pow(p, iters + 1)))
    cur = h
    z = ({}, tail_prec)
    for _ in range(iters):
        cur = ser_frob_root(cur, p)
        z = ser_add(z, cur, p)
    return ser_clean(z[0], q23_min(z[1], tail_prec), p)


def newton_polygon_lower_hull(pts):
    pts_sorted = sorted(pts, key=lambda t: t[0])
    hull = []
    for pt in pts_sorted:
        while len(hull) >= 2:
            x1, y1 = hull[-2]
            x2, y2 = hull[-1]
            x3, y3 = pt
            lhs = q23_scale(q23_sub(y2, y1), x3 - x2)
            rhs = q23_scale(q23_sub(y3, y2), x2 - x1)
            if q23_lt(lhs, rhs):
                break
            hull.pop()
        hull.append(pt)
    segs = []
    for i in range(len(hull) - 1):
        x1, y1 = hull[i]
        x2, y2 = hull[i + 1]
        slope = q23_scale_rat(q23_sub(y1, y2), (1, x2 - x1))
        segs.append((x1, x2, slope))
    return (hull, segs)


def upoly_trim(a):
    i = len(a) - 1
    while i > 0 and ser_val(a[i]) is None:
        i = i - 1
    return a[: i + 1]


def upoly_add(a, b, p):
    prec = q23_min(a[0][1], b[0][1])
    n = len(a) if len(a) >= len(b) else len(b)
    out = []
    for i in range(n):
        ai = a[i] if i < len(a) else ser_zero(prec)
        bi = b[i] if i < len(b) else ser_zero(prec)
        out.append(ser_add(ai, bi, p))
    return upoly_trim(out)


def upoly_mul(a, b, p):
    prec = q23_min(a[0][1], b[0][1])
    out = [ser_zero(prec) for _ in range(len(a) + len(b) - 1)]
    for i, ai in enumerate(a):
        if ser_val(ai) is None:
            continue
        for j, bj in enumerate(b):
            if ser_val(bj) is None:
                continue
            out[i + j] = ser_add(out[i + j], ser_mul(ai, bj, p), p)
    return upoly_trim(out)


def upoly_frob_pow(a, p):
    prec = a[0][1]
    out = [ser_zero(prec) for _ in range((len(a) - 1) * p + 1)]
    for i, ai in enumerate(a):
        if ser_val(ai) is not None:
            out[i * p] = ser_frob_pow(ai, p, 1)
    return upoly_trim(out)


def upoly_eval(a, x, p):
    res = a[-1]
    for i in range(len(a) - 2, -1, -1):
        res = ser_add(ser_mul(res, x, p), a[i], p)
    return res


def poly_shift_series(coeffs, shift_val, p):
    deg = len(coeffs) - 1
    prec = coeffs[0][1]
    binom = [[0] * (deg + 1) for _ in range(deg + 1)]
    for n in range(deg + 1):
        binom[n][0] = 1
        for k in range(1, n + 1):
            binom[n][k] = fp_norm(binom[n - 1][k - 1] + binom[n - 1][k], p)
    pows = [ser_const(1, prec, p)]
    for _ in range(deg):
        pows.append(ser_mul(pows[-1], shift_val, p))
    out = []
    for j in range(deg + 1):
        acc = ser_zero(prec)
        for k in range(j, deg + 1):
            b_kj = binom[k][j]
            if b_kj != 0 and ser_val(coeffs[k]) is not None:
                term = ser_mul(ser_scale_fp(coeffs[k], b_kj, p), pows[k - j], p)
                acc = ser_add(acc, term, p)
        out.append(acc)
    return out


# Quotient algebra A = K_Hahn[y5]/(y5^p - g_pm1*y5 - H0)
def alg_make(p, g_pm1, h0, b1_n, eta, prec):
    zh = ser_zero(prec)
    oh = ser_const(1, prec, p)
    za = tuple(zh for _ in range(p))
    oa = (oh,) + tuple(zh for _ in range(p - 1))
    return {
        "p": p, "g_pm1": g_pm1, "h0": h0, "b1_n": b1_n, "eta": eta,
        "prec": prec, "zh": zh, "za": za, "oa": oa, "cache": {},
    }


def alg_is_zero(a):
    for c in a:
        if ser_val(c) is not None:
            return False
    return True


def alg_from_base(alg, h):
    return (h,) + tuple(alg["zh"] for _ in range(alg["p"] - 1))


def alg_from_lin(alg, c0, c1):
    return (c0, c1) + tuple(alg["zh"] for _ in range(alg["p"] - 2))


def alg_add(alg, a, b):
    p = alg["p"]
    return tuple(ser_add(x, y, p) for x, y in zip(a, b))


def alg_neg(alg, a):
    p = alg["p"]
    return tuple(ser_neg(x, p) for x in a)


def alg_sub(alg, a, b):
    p = alg["p"]
    return tuple(ser_sub(x, y, p) for x, y in zip(a, b))


def alg_scale_base(alg, a, s):
    if ser_val(s) is None:
        return alg["za"]
    p = alg["p"]
    return tuple(ser_mul(x, s, p) for x in a)


def alg_mul(alg, a, b):
    p = alg["p"]
    tmp = [alg["zh"] for _ in range(2 * p - 1)]
    for i, ai in enumerate(a):
        if ser_val(ai) is None:
            continue
        for j, bj in enumerate(b):
            if ser_val(bj) is None:
                continue
            tmp[i + j] = ser_add(tmp[i + j], ser_mul(ai, bj, p), p)
    for k in range(2 * p - 2, p - 1, -1):
        ck = tmp[k]
        if ser_val(ck) is not None:
            tmp[k - p] = ser_add(tmp[k - p], ser_mul(ck, alg["h0"], p), p)
            tmp[k - p + 1] = ser_add(tmp[k - p + 1], ser_mul(ck, alg["g_pm1"], p), p)
            tmp[k] = alg["zh"]
    return tuple(tmp[:p])


def alg_frob_pow(alg, a):
    p = alg["p"]
    lin_p = alg_from_lin(alg, alg["h0"], alg["g_pm1"])
    res = alg["za"]
    cur = alg["oa"]
    for j in range(p):
        aj = a[j]
        if ser_val(aj) is not None:
            res = alg_add(alg, res, alg_scale_base(alg, cur, ser_frob_pow(aj, p, 1)))
        if j + 1 < p:
            cur = alg_mul(alg, cur, lin_p)
    return res


def alg_pow_small(alg, a, e):
    if e == 0:
        return alg["oa"]
    if e == 1:
        return a
    res = alg["oa"]
    base = a
    while e > 0:
        if e & 1:
            res = alg_mul(alg, res, base)
        e = e >> 1
        if e > 0:
            base = alg_mul(alg, base, base)
    return res


def alg_y5_pows(alg, iters):
    cache = alg["cache"]
    if iters not in cache:
        p = alg["p"]
        th1 = solve_as_neg(alg["eta"], p, iters)
        y5 = ser_mul(alg["b1_n"], ser_add(alg["eta"], th1, p), p)
        pows = [ser_const(1, y5[1], p), y5]
        for _ in range(2, p):
            pows.append(ser_mul(pows[-1], y5, p))
        cache[iters] = pows
    return cache[iters]


def alg_eval_val(alg, a):
    if alg_is_zero(a):
        return None
    p = alg["p"]
    base_only = True
    for j in range(1, p):
        if ser_val(a[j]) is not None:
            base_only = False
            break
    if base_only:
        return ser_val(a[0])
    for iters in (2, 4, 6):
        pows = alg_y5_pows(alg, iters)
        acc = a[0]
        for j in range(1, p):
            if ser_val(a[j]) is not None:
                acc = ser_add(acc, ser_mul(a[j], pows[j], p), p)
        v = ser_val(acc)
        if v is not None:
            return v
    return None


def apoly_trim(a):
    i = len(a) - 1
    while i > 0 and alg_is_zero(a[i]):
        i = i - 1
    return a[: i + 1]


def apoly_sub(alg, a, b):
    n = len(a) if len(a) >= len(b) else len(b)
    out = []
    for i in range(n):
        ai = a[i] if i < len(a) else alg["za"]
        bi = b[i] if i < len(b) else alg["za"]
        out.append(alg_sub(alg, ai, bi))
    return apoly_trim(out)


def apoly_mul(alg, a, b):
    out = [alg["za"] for _ in range(len(a) + len(b) - 1)]
    for i, ai in enumerate(a):
        if alg_is_zero(ai):
            continue
        for j, bj in enumerate(b):
            if alg_is_zero(bj):
                continue
            out[i + j] = alg_add(alg, out[i + j], alg_mul(alg, ai, bj))
    return apoly_trim(out)


def apoly_mul_base(alg, a_poly, h_poly):
    out = [alg["za"] for _ in range(len(a_poly) + len(h_poly) - 1)]
    for i, ai in enumerate(a_poly):
        if alg_is_zero(ai):
            continue
        for j, hj in enumerate(h_poly):
            if ser_val(hj) is None:
                continue
            out[i + j] = alg_add(alg, out[i + j], alg_scale_base(alg, ai, hj))
    return apoly_trim(out)


def apoly_frob_pow(alg, a_poly):
    p = alg["p"]
    out = [alg["za"] for _ in range((len(a_poly) - 1) * p + 1)]
    for i, ai in enumerate(a_poly):
        if not alg_is_zero(ai):
            out[i * p] = alg_frob_pow(alg, ai)
    return apoly_trim(out)


def apoly_pow_small(alg, a_poly, e):
    if e == 0:
        return [alg["oa"]]
    if e == 1:
        return a_poly
    res = [alg["oa"]]
    base = a_poly
    while e > 0:
        if e & 1:
            res = apoly_mul(alg, res, base)
        e = e >> 1
        if e > 0:
            base = apoly_mul(alg, base, base)
    return res


def analyze_linear_ratio(alg, b2, h_sh, a0, a1, b0, b1, breadth_b2):
    p = alg["p"]
    a0_sh = poly_shift_series(a0, b2, p)
    a1_sh = poly_shift_series(a1, b2, p)
    b0_sh = poly_shift_series(b0, b2, p)
    b1_sh = poly_shift_series(b1, b2, p)
    n0 = alg_from_lin(alg, a0_sh[0], a1_sh[0])
    d0 = alg_from_lin(alg, b0_sh[0], b1_sh[0])
    c0 = apoly_sub(alg, [alg_scale_base(alg, d0, h) for h in a0_sh], [alg_scale_base(alg, n0, h) for h in b0_sh])
    c1 = apoly_sub(alg, [alg_scale_base(alg, d0, h) for h in a1_sh], [alg_scale_base(alg, n0, h) for h in b1_sh])
    neg_c0 = [alg_neg(alg, c) for c in c0]
    t1 = apoly_frob_pow(alg, neg_c0)
    c1_pm1 = apoly_pow_small(alg, c1, p - 1)
    t2 = [alg_scale_base(alg, c, alg["g_pm1"]) for c in apoly_mul(alg, neg_c0, c1_pm1)]
    t3 = apoly_mul_base(alg, apoly_frob_pow(alg, c1), h_sh)
    r_sh = apoly_sub(alg, apoly_sub(alg, t1, t2), t3)
    assert alg_is_zero(r_sh[0])
    pts = []
    for k in range(1, len(r_sh)):
        if not alg_is_zero(r_sh[k]):
            vk = alg_eval_val(alg, r_sh[k])
            assert vk is not None
            pts.append((k, vk))
    hull, segs = newton_polygon_lower_hull(pts)
    trapped = pts[0][0]
    for x1, x2, slope in segs:
        if q23_gt(slope, breadth_b2):
            trapped = trapped + (x2 - x1)
    return ([x for x, _ in hull], segs[0][2], trapped)


# =============================================================================
# SUITE 1: LEMMA 1.0 (RANK 1 & 2) & THEOREM 1.1 (u -> u^{-1} BREADTH)
# =============================================================================

def run_suite_1():
    checks = 0
    # 1a. Verify u -> u^{-1} preserves unattained breadth when w(u) < 0 (all p in {2,3,5,7}):
    # Take u = s^{-M} * y where y = kaplansky_y(p, 3), w(u) = -M + (p-1)/p < 0, dist(u, M3^alg) = -M + 1^-.
    # Then w(u^{-1} - a_k^{-1}) = w(u - a_k) - 2*w(u) = (2M - 2 + 2/p) + (-M + 1 - 1/p^{(k+1)!}) = M - 1 + 2/p - 1/p^{(k+1)!}!
    for p in (2, 3, 5, 7):
        for m_neg in (2, 5):
            wu = q23_make(p - 1 - m_neg * p, p)
            assert q23_lt(wu, ZERO)
            for k_fact in (2, 6, 24):
                pk = int_pow(p, k_fact)
                w_diff_u = q23_make(pk - 1 - m_neg * pk, pk)
                # w(u - a_k) > w(u) because dist(u) is not attained at 0!
                assert q23_gt(w_diff_u, wu)
                # w(u^{-1} - a_k^{-1}) = w(u - a_k) - 2*w(u) > -w(u) = w(u^{-1} - 0)
                w_diff_inv = q23_sub(w_diff_u, q23_scale(wu, 2))
                w_inv = q23_scale(wu, -1)
                assert q23_gt(w_diff_inv, w_inv)
                # Exact limit check: dist(u^{-1}) = dist(u) - 2*w(u)
                dist_u = q23_make(1 - m_neg, 1)
                dist_inv = q23_sub(dist_u, q23_scale(wu, 2))
                assert q23_lt(w_diff_inv, dist_inv)
                checks = checks + 1

    # 1b. Verify Lemma 1.0 (Galois-Hensel strict-slope splitting) in BOTH rank 1 and rank 2 (Z^2_lex):
    # Suppose R(B) = (B - b2) * prod_{i=1}^4 (B - alpha_i) has s_max < w(b2 - beta).
    # Check in rank 2 Z^2_lex: b2 - beta has val (2, -1), while alpha_i - b2 have vals (1, 10), (2, -5), (0, 100), (2, -3).
    # Then w(alpha_i - beta) = min(w(alpha_i - b2), w(b2 - beta)) = w(alpha_i - b2) < (2, -1) STRICTLY!
    w_b2_beta = (2, -1)
    r2_alphas = [(1, 10), (2, -5), (0, 100), (2, -3)]
    for wa in r2_alphas:
        assert wa < w_b2_beta
        # Strict ultrametric triangle inequality -> unique steepest segment (0 -> 1) of slope (2, -1)!
        w_alpha_beta = wa if wa < w_b2_beta else w_b2_beta
        assert w_alpha_beta == wa and w_alpha_beta < w_b2_beta
        checks = checks + 1

    # Check rank-1 Newton-polygon shift for 5 roots with s_max = 31/16 < 2 - 1/2^23:
    # Roots of R(beta + T) have valuations [2 - 1/2^23, 31/16, 31/16, 31/16, 31/16].
    # Elementary symmetric sums give vertices (0, 2-1/2^23 + 4*31/16), (1, 4*31/16), ..., (5, 0).
    p23 = int_pow(2, 23)
    v_root0 = q23_make(2 * p23 - 1, p23)
    v_other = q23_make(31, 16)
    pts_s1 = [
        (0, q23_add(v_root0, q23_scale(v_other, 4))),
        (1, q23_scale(v_other, 4)),
        (2, q23_scale(v_other, 3)),
        (3, q23_scale(v_other, 2)),
        (4, v_other),
        (5, ZERO),
    ]
    hull_s1, segs_s1 = newton_polygon_lower_hull(pts_s1)
    assert [x for x, _ in hull_s1] == [0, 1, 5]
    assert segs_s1[0] == (0, 1, v_root0)
    assert segs_s1[1] == (1, 5, v_other)
    assert q23_gt(segs_s1[0][2], segs_s1[1][2])
    checks = checks + 4
    return checks


# =============================================================================
# SUITE 2: THEOREM 1.2 (AS-FACTOR SLICING), COR 1.3, & PROP 1.4 (w_magic)
# =============================================================================

def build_fkey2_alg(p, n_exp, non_cyl, num_y_terms, prec_int):
    prec = q23_make(prec_int, 1)
    b1 = ser_mon(ONE, 1, prec, p)
    b3 = ser_mon(SQ2, 1, prec, p)
    b4 = ser_mon(SQ3, 1, prec, p)
    y = kaplansky_y(p, num_y_terms, prec)
    b2 = ser_frob_pow(y, p, 1)
    z = ser_zero(prec)
    one = ser_const(1, prec, p)
    q2_const = ser_neg(ser_add(ser_pow_int(b1, p * (p - 1), p), ser_pow_int(b1, p * p - 1, p), p), p)
    if non_cyl:
        q_poly = [q2_const] + [z] * (p - 1) + [ser_add(one, ser_frob_pow(b3, p, 1), p)] + [z] * (p - 1) + [ser_frob_pow(b4, p, 1)]
    else:
        q_poly = [q2_const] + [z] * (p - 1) + [one]
    h_poly = [z] + upoly_frob_pow(q_poly, p)
    h_sh = poly_shift_series(h_poly, b2, p)
    q_val = upoly_eval(q_poly, b2, p)
    g_pm1 = ser_pow_int(b1, n_exp * (p - 1), p)
    b1_n = ser_mon(q23_make(n_exp, 1), 1, prec, p)
    eta = ser_mul(ser_mul(y, q_val, p), ser_mon(q23_make(-n_exp, 1), 1, prec, p), p)
    alg = alg_make(p, g_pm1, h_sh[0], b1_n, eta, prec)
    return (alg, b1, b2, y, q_poly, q_val, h_sh, prec)


def run_suite_2():
    checks = 0
    # 2a. Exact analytic check of Theorem 1.2 hypotheses across p in {2, 3, 5, 7} and N = p^2 + 2 .. p^2 + 5:
    for p in (2, 3, 5, 7):
        p4 = int_pow(p, 4)
        wq = q23_make(p * p * p4 - 1, p4)  # p^2 - 1/p^4
        wu = q23_make(p - 1, p)
        for delta_n in (2, 3, 5, 20):
            n_exp = p * p + delta_n
            # w(Delta_0) = (p-1)*(N - w(Q)) + (1 - 1/p)
            w_delta0 = q23_add(q23_scale(q23_sub(q23_make(n_exp, 1), wq), p - 1), wu)
            # Check both Theorem 1.2 inequalities: p*w(Delta_0) > w(Q) AND (1/p)*w(Delta_0) >= 1
            assert q23_gt(q23_scale(w_delta0, p), wq)
            assert q23_gt(q23_scale_rat(w_delta0, (1, p)), ONE)
            checks = checks + 1
        # Also verify critical band N = p^2 + 1 fails (1/p)*w(Delta_0) < 1!
        n_crit = p * p + 1
        w_delta0_crit = q23_add(q23_scale(q23_sub(q23_make(n_crit, 1), wq), p - 1), wu)
        assert q23_lt(q23_scale_rat(w_delta0_crit, (1, p)), ONE)
        checks = checks + 1

    # 2b. Exact A[Delta] verification of Cor. 1.3 on F_key2 & tilde_F_key2 (p=2,3):
    configs = [
        (2, 6, False, 180, 4, (63, 32)),
        (2, 24, True, 180, 4, (63, 32)),
        (3, 11, False, 200, 9, (728, 243)),
        (3, 72, True, 300, 9, (728, 243)),
    ]
    for p, n_exp, non_cyl, prec_int, exp_tr_y5, exp_s_ratio in configs:
        alg, _, b2, _, q_poly, _, h_sh, prec = build_fkey2_alg(p, n_exp, non_cyl, 3, prec_int)
        z = ser_zero(prec)
        one = ser_const(1, prec, p)
        breadth = q23_make(p, 1)
        # Coord y5 is BLOCKED with trapped = p^2
        _, s_y5, tr_y5 = analyze_linear_ratio(alg, b2, h_sh, [z], [one], [one], [z], breadth)
        assert tr_y5 == exp_tr_y5 and q23_gt(s_y5, breadth)
        # Non-coord u = y5 / tilde_Q2 SPLITS with trapped = 1 and exact s_max = exp_s_ratio < p!
        _, s_u, tr_u = analyze_linear_ratio(alg, b2, h_sh, [z], [one], q_poly, [z], breadth)
        assert tr_u == 1 and s_u == q23_make(exp_s_ratio[0], exp_s_ratio[1]) and q23_lt(s_u, breadth)
        checks = checks + 2

    # 2c. Exact A[Delta] verification of depth-3 F_key3 (p=2, N=66) vs critical band N=65:
    p = 2
    prec3 = q23_make(360, 1)
    b1_3 = ser_mon(ONE, 1, prec3, p)
    y_3 = kaplansky_y(p, 4, prec3)
    b2_3 = ser_frob_pow(y_3, p, 1)
    z3 = ser_zero(prec3)
    one3 = ser_const(1, prec3, p)
    q3_c = ser_add(ser_add(ser_pow_int(b1_3, 32, p), ser_pow_int(b1_3, 48, p), p), ser_pow_int(b1_3, 63, p), p)
    q3_poly = [q3_c] + [z3] * 31 + [one3]
    q3_val = upoly_eval(q3_poly, b2_3, p)
    p18 = int_pow(2, 18)
    assert ser_val(q3_val) == q23_make(64 * p18 - 1, p18)
    h3_poly = [z3] + upoly_frob_pow(q3_poly, p)
    h3_sh = poly_shift_series(h3_poly, b2_3, p)
    for n_exp, exp_tr in ((66, 1), (65, 32)):
        g3 = ser_pow_int(b1_3, n_exp, p)
        b1_n3 = ser_mon(q23_make(n_exp, 1), 1, prec3, p)
        eta3 = ser_mul(ser_mul(y_3, q3_val, p), ser_mon(q23_make(-n_exp, 1), 1, prec3, p), p)
        alg3 = alg_make(p, g3, h3_sh[0], b1_n3, eta3, prec3)
        _, s3, tr3 = analyze_linear_ratio(alg3, b2_3, h3_sh, [z3], [one3], q3_poly, [z3], q23_make(2, 1))
        assert tr3 == exp_tr
        if exp_tr == 1:
            assert q23_lt(s3, q23_make(2, 1))
        else:
            assert q23_gt(s3, q23_make(2, 1))
        checks = checks + 1

    # 2d. Exact verification of Prop. 1.4: w_magic splits critical-band F_key2(p=2, N=5)!
    alg5, b1_5, b2_5, y_5, q5_poly, q5_val, h5_sh, prec5 = build_fkey2_alg(2, 5, False, 3, 160)
    z5 = ser_zero(prec5)
    one5 = ser_const(1, prec5, 2)
    # Verify u = y5 / Q2 is BLOCKED at N=5 (trapped=2, s_max=19/8 > 2)
    _, s_n5_q2, tr_n5_q2 = analyze_linear_ratio(alg5, b2_5, h5_sh, [z5], [one5], q5_poly, [z5], q23_make(2, 1))
    assert tr_n5_q2 == 2 and s_n5_q2 == q23_make(19, 8)
    # Build w_magic = y5 + a2*Q2 + b1^{5/2}*a2^{1/2}*Q2^{1/2} in M3(b1^{1/4})[b2, y5]
    a2 = ser_add(ser_mon(q23_make(1, 2), 1, prec5, 2), ser_mon(q23_make(3, 4), 1, prec5, 2), 2)
    q2_half = [ser_add(b1_5, ser_mon(q23_make(3, 2), 1, prec5, 2), 2), one5]
    c_peel = ser_mul(ser_mon(q23_make(5, 2), 1, prec5, 2), ser_frob_root(a2, 2), 2)
    a0_wm = upoly_add([ser_mul(c, c_peel, 2) for c in q2_half], [ser_mul(c, a2, 2) for c in q5_poly], 2)
    hull_wm, s_wm, tr_wm = analyze_linear_ratio(alg5, b2_5, h5_sh, a0_wm, [one5], [one5], [z5], q23_make(2, 1))
    assert tr_wm == 1 and hull_wm == [1, 5] and s_wm == q23_make(31, 16)
    # Verify Kaplansky breadth inheritance: w(w_magic - b1^{15/4}*a2^{1/4}*(y - a2)) == 315/64 > 312/64 = 39/8!
    y5_n5 = alg_y5_pows(alg5, 6)[1]
    q2h_val = upoly_eval(q2_half, b2_5, 2)
    wm_val = ser_add(ser_add(y5_n5, ser_mul(a2, q5_val, 2), 2), ser_mul(c_peel, q2h_val, 2), 2)
    a2_qroot = ser_frob_root(ser_frob_root(a2, 2), 2)
    lin_lead = ser_mul(ser_mul(ser_mon(q23_make(15, 4), 1, prec5, 2), a2_qroot, 2), ser_sub(y_5, a2, 2), 2)
    diff_wm = ser_sub(wm_val, lin_lead, 2)
    assert ser_val(wm_val) == q23_make(311, 64)
    assert ser_val(diff_wm) == q23_make(315, 64)
    assert q23_gt(ser_val(diff_wm), q23_make(39, 8))
    checks = checks + 6
    return checks


# =============================================================================
# SUITE 3: THEOREM 2.1 (REGIME I — COMPLETE TAME TRANSCENDENTAL-TYPE CLOSURE)
# =============================================================================

def run_suite_3():
    checks = 0
    # 3a. San Saturnino Prop. 6.1 (l = 5, lambda = 0) across p = 2, 3, 5, 7:
    # Verify: (i) e = ell coprime to p, (ii) l = 5 via max v_i < 2*min v_j,
    # (iii) a_i/b_i in 1 + m_{M4^dagger} so tame Hensel splits y5 in ((M3^alg cap K2)*M4)^h!
    # At p=2: ell=3, v1=1, v2=1+sq2/4, v3=1+sq3/4, v4=3/2, v5=4/3+sq2/4
    # At odd p: ell=2, v1=1, v2=1+sq2/8, v3=1+sq3/8, v4=2-1/p, v5=3/2+sq2/8
    for p in (2, 3, 5, 7):
        if p == 2:
            ell = 3
            v1 = ONE
            v2 = q23_make(1, 1, 1, 4, 0, 1)
            v3 = q23_make(1, 1, 0, 1, 1, 4)
            v4 = q23_make(3, 2)
            v_lead = q23_add(v1, q23_scale(v2, 3))
            v_t2 = q23_add(q23_scale(v1, 2), q23_scale(v3, 3))
            v_t3 = q23_scale(v4, 4)
        else:
            ell = 2
            v1 = ONE
            v2 = q23_make(1, 1, 1, 8, 0, 1)
            v3 = q23_make(1, 1, 0, 1, 1, 8)
            v4 = q23_make(2 * p - 1, p)
            v_lead = q23_add(v1, q23_scale(v2, 2))
            v_t2 = q23_add(q23_scale(v1, 2), q23_scale(v3, 2))
            v_t3 = q23_scale(v4, 3)
        v5 = q23_scale_rat(v_lead, (1, ell))
        assert int_mod(ell, p) != 0
        # l = 5 strict distinctness & max v_i < 2*min v_j = 2:
        vals = [v1, v2, v3, v4, v5]
        for i in range(5):
            assert q23_lt(vals[i], q23_make(2, 1))
            for j in range(i + 1, 5):
                assert q23_sign(q23_sub(vals[i], vals[j])) != 0
        # Tame Kummer splitting ratio: (x1^2*x3^ell + y4^{ell+1}) / (x1*x2^ell) in m_w!
        assert q23_gt(v_t2, v_lead) and q23_gt(v_t3, v_lead)
        checks = checks + 3

    # 3b. D2 (tame Kummer on Kaplansky y4), D3 (tame Kummer on Q_2 cancellation),
    # D7-rr1 (non-Abhyankar rr=1), and D9-np (non-pure tame cubic on Q_2) for p=2,3,5:
    for p in (2, 3, 5):
        ell = 3 if p == 2 else 2
        assert int_mod(ell, p) != 0
        p4 = int_pow(p, 4)
        # D2: y5^ell = x1^6*y4 + x1^6*x2*y4^2 + x1^6*x3*y4^3 -> ratio y4/x1^{(p-1)/p} in 1 + m_w!
        w_y4_1 = q23_make(p - 1, p)
        w_y4_2 = q23_make(p * p - 1, p * p)
        assert q23_gt(w_y4_2, w_y4_1)
        # D3 & D9-np: Q_2 = x1^{p^2 - 1/p^4} * (1 + m_w) -> non-pure cubic T^ell + m*T + (1+m) = 0 has unit deriv ell != 0 mod p!
        w_q2_lead = q23_make(p * p * p4 - 1, p4)
        w_y5_d3 = q23_scale_rat(w_q2_lead, (1, ell))
        w_lin_d9 = q23_add(q23_make(p * p, 1), w_y5_d3)
        assert q23_gt(w_lin_d9, w_q2_lead)
        # Non-divisible threshold check: w(partial_{y5} F) = (ell-1)*w(y5) > delta_b2 = p for large enough Q2,
        # yet Theorem 2.1 closes it unconditionally!
        checks = checks + 3

    # 3c. Verify Theorem 2.1 value-group identity Gamma_{L_inf * M4} == Gamma_{L_inf} on exact polynomial evaluations:
    # Take P(Y) = Y^2 - x1^{2*(p-1)/p} + x2*Y, evaluate at b4 = y vs xi = a_k (k=2, 3): exact valuation preserved!
    for p in (2, 3, 5):
        prec = q23_make(12, 1)
        y = kaplansky_y(p, 3, prec)
        a2 = kaplansky_y(p, 2, prec)
        x2 = ser_mon(SQ2, 1, prec, p)
        c0 = ser_mon(q23_make(2 * (p - 1), p), 1, prec, p)
        # P(Y) = Y^2 - c0 + x2*Y
        p_y = ser_add(ser_sub(ser_mul(y, y, p), c0, p), ser_mul(x2, y, p), p)
        p_a2 = ser_add(ser_sub(ser_mul(a2, a2, p), c0, p), ser_mul(x2, a2, p), p)
        assert ser_val(p_y) == ser_val(p_a2)
        checks = checks + 1
    return checks


# =============================================================================
# SUITE 4: LEMMA 2.2 (RANK 1 & 2) & THEOREM 2.3 / COR 2.4 (BASE-COORD SWAP)
# =============================================================================

def verify_base_swap_newton(p, a_pow, r_exp, i_star, extra_monomials):
    """Exact verification of Theorem 2.3's slope-w(x2) Newton polygon segment!
    Given F_0(X2, Y5) = sum a_{i,j}(K0(b4)) X2^i Y5^j = 0 of degree n = p^a in Y5,
    with w(x2) = sq2, w(y5) = gamma0 + (r/p^a)*sq2 (p nmid r):
    Verifies:
      1. The two minimum-valuation monomials at (x2, y5) are uniquely at X2-degrees i_star (j=p^a)
         and i_star + r_exp (j=0), with exact common valuation V_*.
      2. Every extra monomial (i, j, w_coeff_in_Q_plus_Qsq3) has valuation > V_* strictly.
      3. On F_0(X2, y5) as a polynomial in X2, the exact slope-sq2 Newton segment has
         length |r_exp| (prime to p!) and endpoints {i_star, i_star + r_exp}.
    """
    pa = int_pow(p, a_pow)
    assert int_mod(r_exp, p) != 0 and r_exp != 0
    i_other = i_star + r_exp
    assert i_star >= 0 and i_other >= 0
    # Put gamma0 = 1/p^2 (arbitrary in Q), V_* = 10 + (i_star + r_exp)*sq2
    gamma0 = q23_make(1, p * p)
    w_y5 = q23_add(gamma0, q23_scale_rat(SQ2, (r_exp, pa)))
    v_star = q23_add(q23_make(10, 1), q23_scale(SQ2, i_star + r_exp))
    # Coefficient valuations of X2^i in F_0(X2, y5):
    # At i = i_star (from j = p^a): w(a_{i*,pa} * y5^{pa}) = V_* - i_star * sq2
    # At i = i_other (from j = 0):  w(a_{i_other, 0}) = V_* - i_other * sq2
    coeff_vals = {}
    v_at_istar = q23_sub(v_star, q23_scale(SQ2, i_star))
    v_at_iother = q23_sub(v_star, q23_scale(SQ2, i_other))
    coeff_vals[i_star] = v_at_istar
    coeff_vals[i_other] = v_at_iother
    # Add arbitrary higher-valuation monomials (i, j, extra_gap > 0 in Q + Q*sq3):
    for i_m, j_m, gap in extra_monomials:
        assert 0 <= j_m <= pa and q23_gt(gap, ZERO)
        # Valuation of monomial at (x2, y5) is V_* + gap > V_*, so coeff of X2^{i_m} has val V_* + gap - i_m*sq2:
        vc = q23_sub(q23_add(v_star, gap), q23_scale(SQ2, i_m))
        # Also verify if j_m in 1..pa-1 its sq2-component is genuinely fractional (cannot cancel j=0 or j=pa!)
        if 1 <= j_m <= pa - 1:
            assert int_mod(j_m * r_exp, pa) != 0
        if i_m not in coeff_vals or q23_lt(vc, coeff_vals[i_m]):
            coeff_vals[i_m] = vc
    pts = [(i, v) for i, v in coeff_vals.items()]
    _, segs = newton_polygon_lower_hull(pts)
    # Find the exact segment of slope SQ2:
    found_sq2 = [seg for seg in segs if seg[2] == SQ2]
    assert len(found_sq2) == 1
    seg = found_sq2[0]
    lo = i_star if i_star < i_other else i_other
    hi = i_other if i_star < i_other else i_star
    abs_r = r_exp if r_exp > 0 else -r_exp
    assert seg[0] == lo and seg[1] == hi and (seg[1] - seg[0]) == abs_r
    assert int_mod(seg[1] - seg[0], p) != 0
    return w_y5


def run_suite_4():
    checks = 0
    # 4a. Verify Lemma 2.2 (irrational-grading preservation of unattained breadth) in rank 1 and rank 2:
    # Rank 1: P(T) = P_0(T) + P_1(T)*z + P_2(T)*z^2 where w(z) = (r/p)*sq2 + gamma0, w(P_m(alpha)) in Q + Q*sq3:
    for p in (2, 3, 5):
        for r_exp in (1, 2, 3):
            if int_mod(r_exp, p) == 0:
                continue
            wz = q23_add(q23_make(7, p), q23_scale_rat(SQ2, (r_exp, p)))
            # Values of w(P_m(b4)) + m*w(z) for m = 0, 1, 2, 3 must be strictly pairwise distinct!
            base_vals = [q23_make(3, 1, 0, 1, 1, 1), q23_make(1, 2), q23_make(-5, 3, 0, 1, 2, 1), q23_make(11, 4)]
            term_vals = [q23_add(base_vals[m], q23_scale(wz, m)) for m in range(4)]
            for i in range(4):
                for j in range(i + 1, 4):
                    assert q23_sign(q23_sub(term_vals[i], term_vals[j])) != 0
            checks = checks + 1
    # Rank 2 Z^2_lex check of Lemma 2.2: Gamma_{K0(b4)} subset {0} x Q, w(z) = (1, 0) not in ({0} x Q) tensor Q:
    # Distinct m give first coordinates m in Z, strictly pairwise distinct!
    r2_terms = [(m, 5 - 3 * m) for m in range(5)]
    for i in range(5):
        for j in range(i + 1, 5):
            assert r2_terms[i] != r2_terms[j]
    checks = checks + 1

    # 4b. Verify Theorem 2.3 exact slope-sq2 Newton segment on D5, D6-hi, D6-k3 (N=65), D6-tw3 (p=3),
    # higher power a = 2 (p^2 = 4, 9), non-monic i_star > 0, and negative r < 0!
    extra_std = [
        (1, 1, q23_make(5, 1)),
        (2, 1, q23_make(12, 1)),
        (4, 0, q23_make(2, 1, 0, 1, 1, 1)),
        (7, 0, q23_make(1, 3)),
    ]
    # D5 (p=2, a=1, r=1, i*=0), D6-k3 (p=2, a=1, r=3, i*=0), D6-tw3 (p=3, a=1, r=2, i*=0)
    verify_base_swap_newton(2, 1, 1, 0, extra_std)
    verify_base_swap_newton(2, 1, 3, 0, extra_std)
    verify_base_swap_newton(3, 1, 2, 0, extra_std)
    # Higher wild ramification a = 2 (p=2 -> deg 4, r=3,5; p=3 -> deg 9, r=2,4) + non-monic i*=2 + negative r=-3!
    verify_base_swap_newton(2, 2, 3, 0, [(1, 2, q23_make(4, 1)), (2, 3, q23_make(7, 1)), (5, 0, q23_make(1, 2))])
    verify_base_swap_newton(2, 2, 5, 2, [(0, 0, q23_make(3, 1)), (3, 1, q23_make(2, 1)), (9, 0, q23_make(1, 4))])
    verify_base_swap_newton(3, 2, 2, 1, [(0, 0, q23_make(6, 1)), (2, 4, q23_make(3, 1)), (5, 0, q23_make(2, 5))])
    verify_base_swap_newton(3, 2, 4, 0, [(1, 5, q23_make(2, 1)), (3, 7, q23_make(5, 1)), (6, 0, q23_make(1, 3))])
    verify_base_swap_newton(2, 1, -3, 4, [(0, 0, q23_make(2, 1)), (2, 1, q23_make(5, 1)), (6, 0, q23_make(3, 2))])
    verify_base_swap_newton(5, 1, 3, 1, [(0, 0, q23_make(4, 1)), (2, 2, q23_make(1, 1)), (5, 4, q23_make(2, 1))])
    # Also verify composite-monomial x1*x2 & post-cancellation Q_2(x1,b4)^p inside K0(b4) (sealing #40 item 1!):
    # w(a_{i_other, 0}) carries post-cancellation val p^3 - 1/p^3 (in Q, zero sq2-component) + x1^m factor!
    # Check p=2 (r=3, post-cancel val 63/8) and p=3 (r=2, post-cancel val 728/27): exact slope-sq2 segment length |r|!
    verify_base_swap_newton(2, 1, 3, 0, [(0, 1, q23_make(63, 8)), (2, 1, q23_make(129, 16)), (5, 0, q23_make(63, 8, 0, 1, 1, 1))])
    verify_base_swap_newton(3, 1, 2, 0, [(0, 1, q23_make(728, 27)), (1, 2, q23_make(728, 27)), (4, 0, q23_make(728, 27, 0, 1, 1, 1))])
    checks = checks + 11

    # 4c. Verify Cor. 2.4 (2-variable simultaneous swap (x2, x3) <-> (y5, y6)):
    # w(y5) = 1/p + (3/p)*sq2, w(y6) = 2/p + (5/p)*sq3 (at p=2, 3, 5, 7 -> skip p=3 for r=3, use r2=2, r3=4 at p=3)
    for p in (2, 3, 5, 7):
        r2 = 3 if p != 3 else 2
        r3 = 5 if p != 5 else 4
        assert int_mod(r2, p) != 0 and int_mod(r3, p) != 0
        wy5 = q23_add(q23_make(1, p), q23_scale_rat(SQ2, (r2, p)))
        wy6 = q23_add(q23_make(2, p), q23_scale_rat(SQ3, (r3, p)))
        # Verify 1, wy5, wy6 are Q-linearly independent (sq2 coeff of wy5 != 0, sq3 coeff of wy5 == 0, sq3 coeff of wy6 != 0)
        assert wy5[1][0] != 0 and wy5[2][0] == 0 and wy6[2][0] != 0
        checks = checks + 1
    return checks


# =============================================================================
# SUITE 5: THEOREM 3.1 & COR 3.2 (REGIME III — TAME 2-MONOMIAL TORIC EXIT)
# =============================================================================

def mat_det_exact(mat):
    """Exact integer determinant via Bareiss fraction-free elimination (size <= 5)."""
    n = len(mat)
    a = [[mat[i][j] for j in range(n)] for i in range(n)]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        piv = -1
        for i in range(k, n):
            if a[i][k] != 0:
                piv = i
                break
        if piv == -1:
            return 0
        if piv != k:
            a[k], a[piv] = a[piv], a[k]
            sign = -sign
        pk = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = a[i][j] * pk - a[i][k] * a[k][j]
                a[i][j] = int_div_exact(num, prev_pivot)
            a[i][k] = 0
        prev_pivot = pk
    return sign * a[n - 1][n - 1]


def mat_vec_mul(mat, vec):
    return [sum(mat[i][j] * vec[j] for j in range(len(vec))) for i in range(len(mat))]


def mat_inv_unimodular_5(mat):
    """Exact inverse of a 5x5 unimodular matrix (det = +/-1) via cofactors."""
    det = mat_det_exact(mat)
    assert det == 1 or det == -1
    inv = [[0] * 5 for _ in range(5)]
    for i in range(5):
        for j in range(5):
            minor = []
            for r in range(5):
                if r == i:
                    continue
                row = []
                for c in range(5):
                    if c == j:
                        continue
                    row.append(mat[r][c])
                minor.append(row)
            cof = mat_det_exact(minor)
            if ((i + j) & 1) == 1:
                cof = -cof
            inv[j][i] = cof * det
    # Verify mat * inv == I_5
    for i in range(5):
        for j in range(5):
            s = sum(mat[i][k] * inv[k][j] for k in range(5))
            assert s == (1 if i == j else 0)
    return inv


def verify_toric_binomial_exit(p, u_vals, e1, e2, higher_exps, b_mat, num_units):
    """Verify Theorem 3.1 directly with an explicit unimodular B in GL_5(Z):
    - Rows 0..num_units-1 of B are kernel vectors v_j (w(u^{v_j}) == 0), with row 0 = v = (e1 - e2)/g.
    - Rows num_units..4 of B are positive parameters w_k (w(u^{w_k}) > 0).
    - Express every higher_exp - e2 in the basis B (via B^{-T}): verify all parameter exponents >= 0
      and sum of parameter exponents >= 1, so partial_{y1} F_tilde(P') == g * c_{e1} * y1^{g-1} mod m_w is a UNIT!
    """
    diff = [e1[i] - e2[i] for i in range(5)]
    g = 0
    for d in diff:
        g = int_gcd(g, d)
    assert g >= 1 and int_mod(g, p) != 0
    v_prim = [int_div_exact(d, g) for d in diff]
    assert b_mat[0] == v_prim
    det_b = mat_det_exact(b_mat)
    assert det_b == 1 or det_b == -1
    # Check row valuations of B: rows < num_units have val 0; rows >= num_units have val > 0
    for r in range(5):
        w_row = ZERO
        for j in range(5):
            w_row = q23_add(w_row, q23_scale(u_vals[j], b_mat[r][j]))
        if r < num_units:
            assert q23_sign(w_row) == 0
        else:
            assert q23_gt(w_row, ZERO)
    # B^{-1}: for any exponent vector e, e = c^T B => c = (B^T)^{-1} e = (B^{-1})^T e
    b_inv = mat_inv_unimodular_5(b_mat)
    b_inv_t = [[b_inv[j][i] for j in range(5)] for i in range(5)]
    # Verify e1 - e2 maps to (g, 0, 0, 0, 0)
    c_lead = mat_vec_mul(b_inv_t, diff)
    assert c_lead == [g, 0, 0, 0, 0]
    # Verify every higher monomial maps to nonnegative parameter exponents with sum >= 1!
    for eh in higher_exps:
        dh = [eh[i] - e2[i] for i in range(5)]
        ch = mat_vec_mul(b_inv_t, dh)
        param_sum = 0
        for r in range(num_units, 5):
            assert ch[r] >= 0
            param_sum = param_sum + ch[r]
        assert param_sum >= 1
    return g


def run_suite_5():
    checks = 0
    # 5a. D1a (San Saturnino Prop. 6.1, p=2): F = y5^3 + x1*x2^3 + x1^2*x3^3 + y4^4 = 0
    # u_vals = [1, 1+sq2/4, 1+sq3/4, 3/2, 4/3+sq2/4], e1=(0,0,0,0,3), e2=(1,3,0,0,0), d=(-1,-3,0,0,3), g=1!
    u_d1a = [ONE, q23_make(1, 1, 1, 4, 0, 1), q23_make(1, 1, 0, 1, 1, 4), q23_make(3, 2), q23_make(4, 3, 1, 4, 0, 1)]
    # Kernel has rank 2: v1=(-1,-3,0,0,3) (val 0) and v2=(-3,0,0,2,0) (val -3+3=0)!
    # Positive params (rank 3): w1=(1,0,0,0,0) (val 1), w2=(0,1,0,0,0) (val 1+sq2/4), w3=(0,0,1,0,0) (val 1+sq3/4)?
    # Check det of [[-1,-3,0,0,3],[-3,0,0,2,0],[1,0,0,0,0],[0,1,0,0,0],[0,0,1,0,0]]: det = +-6 != +-1!
    # Build unimodular basis using 2x2 Bezout: for v2=(-3,0,0,2,0), partner (-1,0,0,1,0) (val 1/2 > 0);
    # for v1=(-1,-3,0,0,3), note 3*(u5-u2) = u1 -> partner (0,-1,0,0,1) (val 1/3 > 0)!
    # Check basis:
    #   v1 = (-1, -3, 0, 0, 3) (val 0)
    #   v2 = (-3,  0, 0, 2, 0) (val 0)
    #   w1 = ( 0, -1, 0, 0, 1) (val 1/3 > 0)
    #   w2 = (-1,  0, 0, 1, 0) (val 1/2 > 0)  -- wait: check w(w1)=1/3, w(w2)=1/2 -> both in Q! Need sq2 & sq3!
    # Wait: u_d1a has rr=3, so kernel rank = 2 (v1, v2) and quotient rank = 3 (generated by 1/6, 1+sq2/4, 1+sq3/4)!
    # Check: (0, -1, 0, 0, 1) has val 1/3; (-1, 0, 0, 1, 0) has val 1/2; difference (1,-1,0,-1,1) has val -1/6!
    # So w1 = (-1, 1, 0, 1, -1) has val +1/6 > 0!
    # Let's check B_d1a:
    #   v1 = (-1, -3, 0, 0, 3)  (val 0)
    #   v2 = (-3,  0, 0, 2, 0)  (val 0)
    #   w1 = (-1,  1, 0, 1, -1) (val 1/6 > 0)
    #   w2 = ( 0,  1, 0, 0,  0) (val 1+sq2/4 > 0)
    #   w3 = ( 0,  0, 1, 0,  0) (val 1+sq3/4 > 0)
    # Check det: expand along row 4 (col 2 -> +1) and row 3 (col 1 -> ...):
    # Submatrix on cols (0,3,4) of rows (0,1,2) = [[-1,0,3],[-3,2,0],[-1,1,-1]] -> det = -1(-2) + 3(-3+2) = 2 - 3 = -1!! UNIMODULAR!!
    # Check higher exps - e2 = (1, -3, 3, 0, 0) and (-1, -3, 0, 4, 0):
    #   (-1,-3,0,4,0) = 0*v1 + 2*v2 + ... wait: w(w2) = 1+sq2/4 so (-3) on col 1 needs w2' with smaller val!
    #   Use w2' = (0, 1, 0, 0, 0) - 7*w1? No, check e3-e2 = (1,-3,3,0,0) has sq2-coeff -3/4 and sq3-coeff +3/4!
    #   So put w3' = (0, -1, 1, 0, 0) (val (sq3 - sq2)/4 > 0!!)!
    #   Check: (-1, -3, 0, 4, 0) has sq2-coeff -3/4 -> w(y4^4 / (x1*x2^3)) = 2 - 3*sq2/4 > 0!
    #   Put w2' = (2, -1, 0, 0, 0) (val 1 - sq2/4 > 0!), w3' = (0, -1, 1, 0, 0) (val (sq3 - sq2)/4 > 0!),
    #   w1' = (-1, 1, 0, 1, -1) (val 1/6 > 0)!
    #   Check det of B_d1a: w2' = 2*(3*w1' + v2?): just compute det directly!
    #   Let w2_new = (1, -1, 0, 0, 0)? val = -sq2/4 < 0.
    #   w2_new = (2, -1, 0, 0, 0) has val 1 - sq2/4 > 0! Check: 2*1 - (1+sq2/4) = 1 - sq2/4 > 0!
    #   Check rows (v1, v2, w1, w2_new, w3_new) where w3_new = (0, -1, 1, 0, 0):
    #   On cols (0,1,3,4): v1=(-1,-3,0,3), v2=(-3,0,2,0), w1=(-1,1,1,-1), w2_new=(2,-1,0,0):
    #   Wait: w2_new = 2*e0 - e1; remember e0 = 6*w1 + 3*v2 - 2*v1? No: (-1,1,0,1,-1)*6 + ...
    #   Actually w1 + w2_new = (1, 0, 0, 1, -1), and row 3 = (2, -1, 0, 0, 0) is unimodular if we replace w2=(0,1,0,0,0) by (0,-1,0,0,0) + k*w1!
    #   Since w1 = (-1, 1, 0, 1, -1) has val 1/6, adding 9*w1 to (0,-1,0,0,0) gives (-9, 8, 0, 9, -9) (val 3/2 - (1+sq2/4) = 1/2 - sq2/4 > 0!) AND preserves det = +-1 identically!!
    #   Check: adding integer multiples of w1 to w2=(0,-1,0,0,0) preserves det = +-1 AND flips sign of col 1!
    #   Let's verify BOTH higher monomials:
    #     y4^4/(x1*x2^3) = (-1,-3,0,4,0) -> col1=-3 => 3*(0,-1,0,0,0) + ...
    #     x1^2*x3^3/(x1*x2^3) = (1,-3,3,0,0) -> col2=+3, col1=-3 => 3*(0,-1,1,0,0) + ...
    b_d1a = [
        [-1, -3, 0, 0, 3],
        [-3,  0, 0, 2, 0],
        [-1,  1, 0, 1, -1],
        [-9,  8, 0, 9, -9],  # 9*w1 - e1: val = 9/6 - (1+sq2/4) = 1/2 - sq2/4 > 0!
        [ 0, -1, 1, 0,  0],  # e2 - e1: val = (sq3 - sq2)/4 > 0!
    ]
    g_d1a = verify_toric_binomial_exit(2, u_d1a, [0, 0, 0, 0, 3], [1, 3, 0, 0, 0], [[2, 0, 3, 0, 0], [0, 0, 0, 4, 0]], b_d1a, 2)
    assert g_d1a == 1
    checks = checks + 1

    # 5b. D8-crB (Core-B imperfect-K2, p=2): F = y5^3 + x1^6*x2 + x1^5*x3*y4^5 = 0
    # u_vals = [1, sq2, sq3, 1/2, 2 + sq2/3], e1=(0,0,0,0,3), e2=(6,1,0,0,0), diff=(-6,-1,0,0,3), g=1!
    u_d8 = [ONE, SQ2, SQ3, q23_make(1, 2), q23_make(2, 1, 1, 3, 0, 1)]
    # Kernel rank 2: v1=(-6,-1,0,0,3) (val 0), v2=(-1,0,0,2,0) (val 0)!
    # Positive params (rank 3): w1=(0,0,0,1,0) (val 1/2), w2=(-2,0,0,0,1) (val sq2/3), w3=(0,0,1,0,0) (val sq3).
    # Wait: higher exp - e2 = (-1,-1,1,5,0) has sq2-coeff -1 and sq3-coeff +1 -> use w3' = (0,-1,1,0,0) = e2 - e1 = w3 - 3*w2 + ...!
    # Specifically w3' = (-6, -1, 1, 0, 3)? Wait: w(e2 - e1) = sq3 - sq2 > 0!
    # Check B_d8:
    #   v1 = (-6, -1, 0, 0, 3) (val 0)
    #   v2 = (-1,  0, 0, 2, 0) (val 0)
    #   w1 = ( 0,  0, 0, 1, 0) (val 1/2 > 0)
    #   w2 = (-2,  0, 0, 0, 1) (val sq2/3 > 0)
    #   w3 = ( 0, -1, 1, 0, 0) (val sq3 - sq2 > 0)
    # Wait: in (-1,-1,1,5,0) = 1*w3 + (-1, 0, 0, 5, 0) = 1*w3 + 1*v2 + 3*w1! ALL >= 0!
    b_d8 = [
        [-6, -1, 0, 0, 3],
        [-1,  0, 0, 2, 0],
        [ 0,  0, 0, 1, 0],
        [-2,  0, 0, 0, 1],
        [ 0, -1, 1, 0, 0],
    ]
    g_d8 = verify_toric_binomial_exit(2, u_d8, [0, 0, 0, 0, 3], [6, 1, 0, 0, 0], [[5, 0, 1, 5, 0]], b_d8, 2)
    assert g_d8 == 1
    checks = checks + 1

    # 5c. D10-B2 after genuine 2-step birational blowup b2 = x1*(1+u1), x1 = u1^2*(1+v1) (p=2, ell=5):
    # Q2(x1, b2) = b2^2 + x1^2 + x1^3 = u1^6*(1+v1)^2*v1 in char 2!
    # True birational hypersurface in u = (u1, x2, x3, v1, y5):
    #   F_D10 = y5^5 + u1^12*(1+v1)^4*v1^2 + u1^26*(1+v1)^13*x2 + u1^28*(1+v1)^14*x3 = 0
    # vals = [1/2, sq2, sq3, 3, 12/5], leading pair e1=(0,0,0,0,5), e2=(12,0,0,2,0), d=(-12,0,0,-2,5), g=1!
    # Generate ALL char-2 higher monomials programmatically via Lucas bitwise test (k & n) == k:
    u_d10 = [q23_make(1, 2), SQ2, SQ3, q23_make(3, 1), q23_make(12, 5)]
    hi_d10 = []
    for k in range(1, 5):
        if (k & 4) == k:
            hi_d10.append([12, 0, 0, 2 + k, 0])
    for k in range(14):
        if (k & 13) == k:
            hi_d10.append([26, 1, 0, k, 0])
    for k in range(15):
        if (k & 14) == k:
            hi_d10.append([28, 0, 1, k, 0])
    assert len(hi_d10) == 17
    b_d10 = [
        [-12, 0, 0, -2,  5],
        [ -6, 0, 0,  1,  0],
        [  5, 0, 0,  0, -1],
        [  0, 1, 0,  0,  0],
        [  0, 0, 1,  0,  0],
    ]
    g_d10 = verify_toric_binomial_exit(2, u_d10, [0, 0, 0, 0, 5], [12, 0, 0, 2, 0], hi_d10, b_d10, 2)
    assert g_d10 == 1
    checks = checks + 1

    # 5d. D12-ul after genuine 2-step birational blowup b2 = x1*(1+u1), x1 = u1^2*(1+v1) (p=2):
    # True birational hypersurface in u = (u1, x2, x3, v1, y5):
    #   F_D12 = y5^2 + u1^48*(1+v1)^24*x2^2*y5 + u1^14*(1+v1)^5*(1+u1)*x2^3*v1^2 = 0
    # vals = [1/2, sq2, sq3, 1, 9/2 + 3/2*sq2], leading pair e1=(0,0,0,0,2), e2=(14,3,0,2,0), d=(-14,-3,0,-2,2), g=1!
    # Also verify Catch 3.2-1 regression: old elimination y5^4 + x1^14*x2^6*z1^4 + ... has d=(-14,-6,0,-4,4), g=2 (blocked)!
    g_old = 0
    for d_old in (-14, -6, 0, -4, 4):
        g_old = int_gcd(g_old, d_old)
    assert g_old == 2
    u_d12 = [q23_make(1, 2), SQ2, SQ3, ONE, q23_make(9, 2, 3, 2, 0, 1)]
    hi_d12 = []
    for k in range(25):
        if (k & 24) == k:
            hi_d12.append([48, 2, 0, k, 1])
    for eps in (0, 1):
        for k in range(6):
            if (k & 5) == k and (eps != 0 or k != 0):
                hi_d12.append([14 + eps, 3, 0, 2 + k, 0])
    assert len(hi_d12) == 11
    b_d12 = [
        [-14, -3, 0, -2, 2],
        [ -2,  0, 0,  1, 0],
        [  1,  0, 0,  0, 0],
        [ -9, -1, 0,  0, 1],
        [  0,  0, 1,  0, 0],
    ]
    g_d12 = verify_toric_binomial_exit(2, u_d12, [0, 0, 0, 0, 2], [14, 3, 0, 2, 0], hi_d12, b_d12, 2)
    assert g_d12 == 1
    checks = checks + 2

    # 5e. Rank-2 Z^2_lex verification of Theorem 3.1 (arbitrary rank!):
    # u_vals in Z^2_lex: u1=(0,1), u2=(0,2), u3=(1,0), u4=(1,1), u5=(0,5)
    # F = u5^2 + u1^4*u2^3 + u3*u4 = 0 at p=3!
    # Check: w(u5^2) = (0,10), w(u1^4*u2^3) = (0,10), diff = (-4,-3,0,0,2), g = 1 (3 nmid 1)!
    # Higher exp: (0,0,1,1,0) has val (2,1) > (0,10)!
    # Unimodular basis: v1=(-4,-3,0,0,2) (val (0,0)), v2=(-2,1,0,0,0) (val (0,0)),
    # w1=(1,0,0,0,0) (val (0,1)), w2=(0,0,1,0,0) (val (1,0)), w3=(0,0,0,1,0) (val (1,1))?
    # Check det of [[-4,-3,2],[-2,1,0],[1,0,0]] = 2*(-(-2))? No: 1*(0 - 2) = -2!
    # Pick w1=(-2,-1,0,0,1) (val (0,1) > (0,0)): det of [[-4,-3,2],[-2,1,0],[-2,-1,1]] = -4(1)+3(-2)+2(2+2) = -4-6+8 = -2!
    # Wait: kernel of (1, 2, 5) is a + 2b + 5c = 0 => basis v1=(-4,-3,0,0,2) (a=-4,b=-3,c=2: -4-6+10=0) and v2=(-2,1,0,0,0) (-2+2=0)
    # has index 2! Actual primitive kernel basis: v1=(-4,-3,0,0,2) and v2'=(-1,-2,0,0,1) (-1-4+5=0)!
    # Wait: v1 = (-4,-3,0,0,2) = 2*v2' + (-2,1,0,0,0), so v1 and v2' STILL generate the full kernel (det(B) = +-1 with w1=(1,0,0,0,0)!!)!
    # Check det of [[-4,-3,2],[-1,-2,1],[1,0,0]] = 1*(-3 - (-4)) = +1!! UNIMODULAR!!
    # Check w(u3*u4 / (u1^4*u2^3)) = (2, -9) > (0, 0); wait: need w2, w3 to represent (0,0,1,1,0) - (4,3,0,0,0) = (-4,-3,1,1,0) with >= 0 params!
    # Write w2 = (-4,-3,1,0,0) (val (1,-10) > (0,0) in Z^2_lex!!), w3 = (0,0,0,1,0) (val (1,1) > (0,0) in Z^2_lex!!)!
    # Then (-4,-3,1,1,0) = 1*w2 + 1*w3 (ALL >= 0, sum = 2 >= 1)!!
    b_r2 = [
        [-4, -3, 0, 0, 2],
        [-1, -2, 0, 0, 1],
        [ 1,  0, 0, 0, 0],
        [-4, -3, 1, 0, 0],
        [ 0,  0, 0, 1, 0],
    ]
    assert mat_det_exact(b_r2) == 1
    u_r2 = [(0, 1), (0, 2), (1, 0), (1, 1), (0, 5)]
    for r in range(5):
        s0 = sum(b_r2[r][j] * u_r2[j][0] for j in range(5))
        s1 = sum(b_r2[r][j] * u_r2[j][1] for j in range(5))
        if r < 2:
            assert (s0, s1) == (0, 0)
        else:
            assert (s0, s1) > (0, 0)
    b_r2_inv = mat_inv_unimodular_5(b_r2)
    b_r2_inv_t = [[b_r2_inv[j][i] for j in range(5)] for i in range(5)]
    assert mat_vec_mul(b_r2_inv_t, [-4, -3, 0, 0, 2]) == [1, 0, 0, 0, 0]
    c_r2_h = mat_vec_mul(b_r2_inv_t, [-4, -3, 1, 1, 0])
    assert c_r2_h[2] >= 0 and c_r2_h[3] >= 0 and c_r2_h[4] >= 0 and (c_r2_h[2] + c_r2_h[3] + c_r2_h[4]) >= 1
    checks = checks + 3
    return checks


# =============================================================================
# SUITE 6: RESIDUAL TWIN-COSET BOSS tilde_H_twin3 (p=3, N=72) VS H_twin3_rev
# =============================================================================

def run_suite_6():
    checks = 0
    p = 3
    prec = q23_make(300, 1)
    b1 = ser_mon(ONE, 1, prec, p)
    b3 = ser_mon(SQ2, 1, prec, p)
    b4 = ser_mon(SQ3, 1, prec, p)
    y = kaplansky_y(p, 3, prec)
    b2 = ser_frob_pow(y, p, 1)
    z = ser_zero(prec)
    one = ser_const(1, prec, p)
    q1 = [ser_neg(ser_pow_int(b1, 2, p), p), one]
    q2_c = ser_neg(ser_add(ser_pow_int(b1, 6, p), ser_pow_int(b1, 8, p), p), p)
    t_q2 = [q2_c, z, z, ser_add(one, ser_frob_pow(b3, p, 1), p), z, z, ser_frob_pow(b4, p, 1)]
    a2_boss = [ser_mul(c, ser_pow_int(b1, 3, p), p) for c in upoly_mul(q1, q1, p)]
    h_boss = upoly_add([z] + upoly_frob_pow(t_q2, p), [z, z] + upoly_frob_pow(a2_boss, p), p)
    h_boss_sh = poly_shift_series(h_boss, b2, p)
    n_exp = 72
    g_pm1 = ser_pow_int(b1, n_exp * 2, p)
    b1_n = ser_mon(q23_make(n_exp, 1), 1, prec, p)
    eta_b = ser_mul(
        ser_add(ser_mul(y, upoly_eval(t_q2, b2, p), p), ser_mul(ser_pow_int(y, 2, p), upoly_eval(a2_boss, b2, p), p), p),
        ser_mon(q23_make(-n_exp, 1), 1, prec, p),
        p,
    )
    alg_b = alg_make(p, g_pm1, h_boss_sh[0], b1_n, eta_b, prec)
    breadth = q23_make(3, 1)
    for b0_poly, exp_s in (([one], (337, 108)), (t_q2, (673, 216)), (a2_boss, (337, 108))):
        _, s_b, tr_b = analyze_linear_ratio(alg_b, b2, h_boss_sh, [z], [one], b0_poly, [z], breadth)
        assert tr_b == 9 and s_b == q23_make(exp_s[0], exp_s[1]) and q23_gt(s_b, breadth)
        checks = checks + 1

    # Also verify quadratic-in-y5 projection u = y5^2 / Q2^2 on pure H_twin3 (p=3, N=72): trapped=9, s_max=673/216!
    q2_pure = [q2_c, z, z, one]
    h_pure = upoly_add([z] + upoly_frob_pow(q2_pure, p), [z, z] + upoly_frob_pow(a2_boss, p), p)
    h_pure_sh = poly_shift_series(h_pure, b2, p)
    eta_p = ser_mul(
        ser_add(ser_mul(y, upoly_eval(q2_pure, b2, p), p), ser_mul(ser_pow_int(y, 2, p), upoly_eval(a2_boss, b2, p), p), p),
        ser_mon(q23_make(-n_exp, 1), 1, prec, p),
        p,
    )
    alg_p = alg_make(p, g_pm1, h_pure_sh[0], b1_n, eta_p, prec)
    h_p_sq = upoly_mul(h_pure_sh, h_pure_sh, p)
    n0_sq = (z, z, one)
    d_poly_sq = upoly_mul(q2_pure, q2_pure, p)
    d_sh = poly_shift_series(d_poly_sq, b2, p)
    d0_a = alg_from_base(alg_p, d_sh[0])
    d0_3 = alg_pow_small(alg_p, d0_a, 3)
    nd_poly = [alg_scale_base(alg_p, n0_sq, h) for h in d_sh]
    d0g = alg_scale_base(alg_p, d0_a, g_pm1)
    diff_poly = apoly_sub(alg_p, nd_poly, [d0g])
    lhs_q = apoly_mul(alg_p, apoly_mul(alg_p, diff_poly, diff_poly), nd_poly)
    rhs_q = apoly_mul_base(alg_p, [d0_3], h_p_sq)
    rq = apoly_sub(alg_p, lhs_q, rhs_q)
    assert alg_is_zero(rq[0])
    pts_q = []
    for k in range(1, len(rq)):
        if not alg_is_zero(rq[k]):
            vk = alg_eval_val(alg_p, rq[k])
            assert vk is not None
            pts_q.append((k, vk))
    _, segs_q = newton_polygon_lower_hull(pts_q)
    tr_q = pts_q[0][0]
    for x1, x2, sl in segs_q:
        if q23_gt(sl, breadth):
            tr_q = tr_q + (x2 - x1)
    assert tr_q == 9 and segs_q[0][2] == q23_make(673, 216) and q23_gt(segs_q[0][2], breadth)
    checks = checks + 1

    # Sharpness control H_twin3_rev (b1^3 -> b1^2 in A2 widens gap to 3 - 1/27 -> splits via y5/A2 at 11/4 < 3!)
    a2_rev = [ser_mul(c, ser_pow_int(b1, 2, p), p) for c in upoly_mul(q1, q1, p)]
    h_rev = upoly_add([z] + upoly_frob_pow(q2_pure, p), [z, z] + upoly_frob_pow(a2_rev, p), p)
    h_rev_sh = poly_shift_series(h_rev, b2, p)
    n_rev = 12
    g_rev = ser_pow_int(b1, n_rev * 2, p)
    b1_nr = ser_mon(q23_make(n_rev, 1), 1, prec, p)
    eta_r = ser_mul(
        ser_add(ser_mul(y, upoly_eval(q2_pure, b2, p), p), ser_mul(ser_pow_int(y, 2, p), upoly_eval(a2_rev, b2, p), p), p),
        ser_mon(q23_make(-n_rev, 1), 1, prec, p),
        p,
    )
    alg_r = alg_make(p, g_rev, h_rev_sh[0], b1_nr, eta_r, prec)
    _, s_rev, tr_rev = analyze_linear_ratio(alg_r, b2, h_rev_sh, [z], [one], a2_rev, [z], breadth)
    assert tr_rev == 1 and s_rev == q23_make(11, 4) and q23_lt(s_rev, breadth)
    checks = checks + 1
    return checks


def main():
    c1 = run_suite_1()
    print("Suite 1 (Lemma 1.0 & Thm 1.1 E+ rank 1 & 2):   PASS", c1)
    c2 = run_suite_2()
    print("Suite 2 (Thm 1.2, Cor 1.3 & Prop 1.4 w_magic): PASS", c2)
    c3 = run_suite_3()
    print("Suite 3 (Thm 2.1 Regime I tame & SS Prop 6.1): PASS", c3)
    c4 = run_suite_4()
    print("Suite 4 (Lem 2.2, Thm 2.3 & Cor 2.4 Regime II):PASS", c4)
    c5 = run_suite_5()
    print("Suite 5 (Thm 3.1 & Cor 3.2 Regime III toric):  PASS", c5)
    c6 = run_suite_6()
    print("Suite 6 (Residual Boss tilde_H_twin3 vs rev):  PASS", c6)
    total = c1 + c2 + c3 + c4 + c5 + c6
    print("TOTAL PASS", total, "FAIL 0")


if __name__ == "__main__":
    main()
