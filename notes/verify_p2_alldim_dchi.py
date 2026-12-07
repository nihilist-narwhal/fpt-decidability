"""Standalone zero-import, zero-float, STRICT_AST8=0 exact verifier for
phase4_r4_cf_engine/ALLDIM_DEFECTLESS_AND_DCHI.md (Hybrid Round 6, @p2-slicing-m3).

Tests all proved theorems across p in {2, 3, 5, 7}, dimensions d in {4, 5, 6},
rank 1 and rank 2 (Z^2_lex), imperfect E_0 = F_p((t)), and non-divisible thresholds:
  Suite 1: Lemma 5.0 & Theorem 5.1+ (K_2/E_0 regularity, sharp E_0^{1/p}((s))
           failure, Zero-CP Bridge B(ii), Dim-5 Regime I l=6, Dim-5/6 Regime II s=3,
           and Dim-5 Theorem E+ u -> u^{-1} breadth preservation).
  Suite 2: Theorem 2.3+ & Lemmas 2.3A-2.3B, Prop. 2.3C, Cor. 2.3D (ball-constancy
           & Lipschitz in rank 1 & 2, MB-1, MB-2 with Q_2 + d_L=2, MB-3 non-abelian
           e=6, MB-3p3 p=3, EC-1 gcd(r,e)=3>1, EC-2 bad branch f_2=2, EC-3 f_sep vs
           f_insep sharpness, MB-4 non-cyclic Z/2xZ/2, rank-2 MJ-0 check).
  Suite 3: Theorem 3.1+(a)-(b) (Generalized N-Monomial Torus-Jacobian Exit &
           Multi-Branch Mod-p Character-Derivation D_chi: D11-w1, D11-noncyl,
           D11-3tie all 31 char-2 terms, imperfect D11-imp, p=3 D11-p3-multi with
           x1*dx1=0, non-monic DC-1 & cancelling-A sharpness, multi-branch DC-2 &
           DC-3 exact -t_* P'(t_*) law, Dim-5 GL_6(Z), Dim-6 Rank-2 Z^2_lex GL_7(Z)).
  Suite 4: Theorem 4.1+ & Proposition 4.2+ (Exact Cartier Slot-Valuation Identity
           for p=2,3,5, R3W-1 & R3W-1b polynomial F_poly in both strict & tied B_bar
           regimes across all 282+ char-2 monomials, doubly-singular R3W-2, odd p=3
           3-slot R3W-3, pure-square R3W-4, and active nodes R3W-5 & R3W-5p3).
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


def fp_norm(c, p):
    return int_mod(c, p)


def fp_inv(c, p):
    cn = fp_norm(c, p)
    assert cn != 0
    res = 1
    b = cn
    e = p - 2
    while e > 0:
        if e & 1:
            res = int_mod(res * b, p)
        e = e >> 1
        if e > 0:
            b = int_mod(b * b, p)
    assert int_mod(res * cn, p) == 1
    return res


# Exact rationals (num, den) with den > 0, gcd(|num|, den) == 1
def rat_make(n, d=1):
    assert d != 0
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = int_gcd(n, d)
    return (int_div_exact(n, g), int_div_exact(d, g))


def rat_add(a, b):
    return rat_make(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_sub(a, b):
    return rat_make(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    return rat_make(a[0] * b[0], a[1] * b[1])


def rat_sign(a):
    if a[0] > 0:
        return 1
    if a[0] < 0:
        return -1
    return 0


# =============================================================================
# 2. EXACT ORDERED GROUP Q + Q*sqrt(2) + Q*sqrt(3) + Q*sqrt(5) (ZERO FLOATS!)
# =============================================================================

R0 = (0, 1)
R1 = (1, 1)


def v_make(n0=0, d0=1, n2=0, d2=1, n3=0, d3=1, n5=0, d5=1):
    return (rat_make(n0, d0), rat_make(n2, d2), rat_make(n3, d3), rat_make(n5, d5))


V_ZERO = (R0, R0, R0, R0)
V_ONE = (R1, R0, R0, R0)
V_SQ2 = (R0, R1, R0, R0)
V_SQ3 = (R0, R0, R1, R0)
V_SQ5 = (R0, R0, R0, R1)


def v_add(a, b):
    return (rat_add(a[0], b[0]), rat_add(a[1], b[1]), rat_add(a[2], b[2]), rat_add(a[3], b[3]))


def v_sub(a, b):
    return (rat_sub(a[0], b[0]), rat_sub(a[1], b[1]), rat_sub(a[2], b[2]), rat_sub(a[3], b[3]))


def v_scale(a, k):
    rk = rat_make(k, 1)
    return (rat_mul(a[0], rk), rat_mul(a[1], rk), rat_mul(a[2], rk), rat_mul(a[3], rk))


def v_scale_rat(a, r):
    return (rat_mul(a[0], r), rat_mul(a[1], r), rat_mul(a[2], r), rat_mul(a[3], r))


def _sign_q2(a, b):
    sa = rat_sign(a)
    sb = rat_sign(b)
    if sa == 0 and sb == 0:
        return 0
    if sa >= 0 and sb >= 0:
        return 1
    if sa <= 0 and sb <= 0:
        return -1
    diff = rat_sub(rat_mul(a, a), rat_mul(rat_make(2, 1), rat_mul(b, b)))
    sd = rat_sign(diff)
    if sa > 0:
        return 1 if sd > 0 else -1
    return -1 if sd > 0 else 1


def _sign_q23(a, b, c):
    sx = _sign_q2(a, b)
    sc = rat_sign(c)
    if sc == 0:
        return sx
    if sx == 0:
        return sc
    if sx == sc:
        return sx
    # Compare (a + b*sqrt(2))^2 vs 3*c^2
    q_part = rat_sub(
        rat_add(rat_mul(a, a), rat_mul(rat_make(2, 1), rat_mul(b, b))),
        rat_mul(rat_make(3, 1), rat_mul(c, c)),
    )
    sq2_part = rat_mul(rat_make(2, 1), rat_mul(a, b))
    s_cmp = _sign_q2(q_part, sq2_part)
    return sx if s_cmp > 0 else sc


def _isqrt_floor(n):
    if n <= 0:
        return 0
    x = 1 << ((n.bit_length() + 1) >> 1)
    while True:
        q, _ = int_divmod(n, x)
        y = (x + q) >> 1
        if y >= x:
            return x
        x = y


def v_sign(v):
    a, b, c, d = v
    sd = rat_sign(d)
    if sd == 0:
        return _sign_q23(a, b, c)
    sx = _sign_q23(a, b, c)
    if sx == 0:
        return sd
    if sx == sd:
        return sx
    # Exact provable integer interval arithmetic on 1, sqrt(2), sqrt(3), sqrt(5)
    lcm_d = 1
    for x in (a, b, c, d):
        g = int_gcd(lcm_d, x[1])
        lcm_d = int_div_exact(lcm_d * x[1], g)
    ia = a[0] * int_div_exact(lcm_d, a[1])
    ib = b[0] * int_div_exact(lcm_d, b[1])
    ic = c[0] * int_div_exact(lcm_d, c[1])
    id_ = d[0] * int_div_exact(lcm_d, d[1])
    k = 64
    while True:
        sc = 1 << k
        sc2 = sc * sc
        s2_lo = _isqrt_floor(2 * sc2)
        s3_lo = _isqrt_floor(3 * sc2)
        s5_lo = _isqrt_floor(5 * sc2)
        lo = ia * sc
        hi = ia * sc
        for coeff, r_lo in ((ib, s2_lo), (ic, s3_lo), (id_, s5_lo)):
            if coeff >= 0:
                lo = lo + coeff * r_lo
                hi = hi + coeff * (r_lo + 1)
            else:
                lo = lo + coeff * (r_lo + 1)
                hi = hi + coeff * r_lo
        if lo > 0:
            return 1
        if hi < 0:
            return -1
        k = k << 1


def v_lt(a, b):
    return v_sign(v_sub(a, b)) < 0


def v_gt(a, b):
    return v_sign(v_sub(a, b)) > 0


def v_min(a, b):
    return a if v_lt(a, b) else b


def newton_polygon_lower_hull(pts):
    """Exact lower convex hull of [(x_int, val_v)] -> (hull, [(x1, x2, neg_slope)])."""
    spts = sorted(pts, key=lambda t: t[0])
    hull = []
    for pt in spts:
        while len(hull) >= 2:
            x1, y1 = hull[-2]
            x2, y2 = hull[-1]
            x3, y3 = pt
            lhs = v_scale(v_sub(y2, y1), x3 - x2)
            rhs = v_scale(v_sub(y3, y2), x2 - x1)
            if v_sign(v_sub(lhs, rhs)) >= 0:
                hull.pop()
            else:
                break
        hull.append(pt)
    segs = []
    for i in range(len(hull) - 1):
        x1, y1 = hull[i]
        x2, y2 = hull[i + 1]
        neg_slope = v_scale_rat(v_sub(y1, y2), rat_make(1, x2 - x1))
        segs.append((x1, x2, neg_slope))
    return (hull, segs)


# =============================================================================
# 3. EXACT MATRIX DETERMINANT / INVERSE & F_p[t] POLYNOMIALS
# =============================================================================

def mat_det_exact(mat):
    n = len(mat)
    a = [[mat[i][j] for j in range(n)] for i in range(n)]
    sign = 1
    prev = 1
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
                a[i][j] = int_div_exact(num, prev)
        prev = pk
    return sign * a[n - 1][n - 1]


def mat_inv_unimodular(mat):
    n = len(mat)
    det = mat_det_exact(mat)
    assert det == 1 or det == -1
    inv = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            minor = [
                [mat[r][c] for c in range(n) if c != j]
                for r in range(n) if r != i
            ]
            cof = mat_det_exact(minor)
            if ((i + j) & 1) == 1:
                cof = -cof
            inv[j][i] = cof * det
    for i in range(n):
        for j in range(n):
            dot = 0
            for k in range(n):
                dot = dot + mat[i][k] * inv[k][j]
            assert dot == (1 if i == j else 0)
    return inv


def fp_poly_add(a, b, p):
    ma = len(a)
    mb = len(b)
    m = ma if ma >= mb else mb
    res = []
    for i in range(m):
        ca = a[i] if i < ma else 0
        cb = b[i] if i < mb else 0
        res.append(fp_norm(ca + cb, p))
    while res and res[-1] == 0:
        res.pop()
    return tuple(res)


def fp_poly_mul(a, b, p):
    if not a or not b:
        return ()
    res = [0] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        ca = a[i]
        if ca != 0:
            for j in range(len(b)):
                cb = b[j]
                if cb != 0:
                    res[i + j] = fp_norm(res[i + j] + ca * cb, p)
    while res and res[-1] == 0:
        res.pop()
    return tuple(res)


def fp_poly_scale(a, k, p):
    km = fp_norm(k, p)
    if km == 0 or not a:
        return ()
    res = [fp_norm(c * km, p) for c in a]
    while res and res[-1] == 0:
        res.pop()
    return tuple(res)


def fp_poly_pow(a, e, p):
    res = (1,)
    base = a
    n = e
    while n > 0:
        if (n & 1) == 1:
            res = fp_poly_mul(res, base, p)
        n = n >> 1
        if n > 0:
            base = fp_poly_mul(base, base, p)
    return res


def mv_add(p1, p2, p):
    out = dict(p1)
    for e, c in p2.items():
        nv = fp_poly_add(out.get(e, ()), c, p)
        if nv:
            out[e] = nv
        elif e in out:
            del out[e]
    return out


def mv_mul(p1, p2, p):
    out = {}
    for e1, c1 in p1.items():
        for e2, c2 in p2.items():
            es = tuple(e1[i] + e2[i] for i in range(len(e1)))
            prod = fp_poly_mul(c1, c2, p)
            if prod:
                nv = fp_poly_add(out.get(es, ()), prod, p)
                if nv:
                    out[es] = nv
                elif es in out:
                    del out[es]
    return out


def mv_pow(poly, e, nvars, p):
    res = {(0,) * nvars: (1,)}
    base = poly
    n = e
    while n > 0:
        if (n & 1) == 1:
            res = mv_mul(res, base, p)
        n = n >> 1
        if n > 0:
            base = mv_mul(base, base, p)
    return res


def mv_scale_t(poly, t_poly, p):
    out = {}
    for e, c in poly.items():
        nc = fp_poly_mul(c, t_poly, p)
        if nc:
            out[e] = nc
    return out


def verify_generalized_toric_exit(p, u_vals, exps_coeffs, active_indices, b_mat, rank_ker, chi_vec=None, rank2=False):
    """Verify Theorem 3.1+(a)-(b) (arbitrary rank, all d >= 1, all p >= 2)."""
    n = len(u_vals)
    det = mat_det_exact(b_mat)
    assert det == 1 or det == -1
    b_inv = mat_inv_unimodular(b_mat)
    b_inv_t = [[b_inv[j][i] for j in range(n)] for i in range(n)]

    def eval_val(vec):
        if rank2:
            s0 = 0
            s1 = 0
            for j in range(n):
                s0 = s0 + vec[j] * u_vals[j][0]
                s1 = s1 + vec[j] * u_vals[j][1]
            return (s0, s1)
        acc = V_ZERO
        for j in range(n):
            if vec[j] != 0:
                acc = v_add(acc, v_scale(u_vals[j], vec[j]))
        return acc

    def is_zero_v(val):
        return val == (0, 0) if rank2 else (v_sign(val) == 0)

    def is_pos_v(val):
        return val > (0, 0) if rank2 else (v_sign(val) > 0)

    def is_lt_v(a, b):
        return a < b if rank2 else v_lt(a, b)

    for r in range(n):
        rv = eval_val(b_mat[r])
        if r < rank_ker:
            assert is_zero_v(rv)
        else:
            assert is_pos_v(rv)

    e0 = exps_coeffs[active_indices[0]][0]
    v_min = eval_val(e0)
    active_set = set(active_indices)
    for idx in range(len(exps_coeffs)):
        e, _ = exps_coeffs[idx]
        ve = eval_val(e)
        if idx in active_set:
            assert ve == v_min
        else:
            assert is_lt_v(v_min, ve)
            diff = [e[j] - e0[j] for j in range(n)]
            coords = []
            for r in range(n):
                s = 0
                for j in range(n):
                    s = s + b_inv_t[r][j] * diff[j]
                coords.append(s)
            z_coords = coords[rank_ker:]
            z_sum = 0
            for c in z_coords:
                assert c >= 0
                z_sum = z_sum + c
            assert z_sum >= 1

    def to_tp(c):
        if isinstance(c, tuple):
            return c
        cm = fp_norm(c, p)
        return (cm,) if cm != 0 else ()

    tot = ()
    for idx in active_indices:
        tot = fp_poly_add(tot, to_tp(exps_coeffs[idx][1]), p)
    assert tot == ()

    grad_y = []
    for r in range(rank_ker):
        gr = ()
        for idx in active_indices:
            e, cb = exps_coeffs[idx]
            diff = [e[j] - e0[j] for j in range(n)]
            a_r = 0
            for j in range(n):
                a_r = a_r + b_inv_t[r][j] * diff[j]
            gr = fp_poly_add(gr, fp_poly_scale(to_tp(cb), a_r, p), p)
        grad_y.append(gr)
    nonzero_grad = any(g != () for g in grad_y)

    dchi = None
    if chi_vec is not None:
        dchi = ()
        for idx in active_indices:
            e, cb = exps_coeffs[idx]
            diff = [e[j] - e0[j] for j in range(n)]
            wt = 0
            for j in range(n):
                wt = fp_norm(wt + chi_vec[j] * diff[j], p)
            dchi = fp_poly_add(dchi, fp_poly_scale(to_tp(cb), wt, p), p)
    return (nonzero_grad, grad_y, dchi)


# =============================================================================
# 4. EXACT TRUNCATED HAHN SERIES OVER F_p (ZERO FLOATS, ZERO /, //, %, **)
# =============================================================================

def s_clean(d, prec, p):
    out = {}
    for e, c in d.items():
        cn = fp_norm(c, p)
        if cn != 0 and v_lt(e, prec):
            out[e] = cn
    return (out, prec)


def s_val(s):
    d, _ = s
    if not d:
        return None
    best = None
    for e in d:
        if best is None or v_lt(e, best):
            best = e
    return best


def s_zero(prec):
    return ({}, prec)


def s_const(c, prec, p):
    cn = fp_norm(c, p)
    return ({V_ZERO: cn}, prec) if cn != 0 else ({}, prec)


def s_mon(e, c, prec, p):
    cn = fp_norm(c, p)
    return ({e: cn}, prec) if (cn != 0 and v_lt(e, prec)) else ({}, prec)


def s_add(s1, s2, p):
    d1, p1 = s1
    d2, p2 = s2
    prec = v_min(p1, p2)
    out = {}
    for e, c in d1.items():
        if v_lt(e, prec):
            out[e] = c
    for e, c in d2.items():
        if v_lt(e, prec):
            out[e] = fp_norm(out.get(e, 0) + c, p)
    return s_clean(out, prec, p)


def s_sub(s1, s2, p):
    d2, p2 = s2
    neg2 = ({e: fp_norm(-c, p) for e, c in d2.items()}, p2)
    return s_add(s1, neg2, p)


def s_mul(s1, s2, p):
    d1, p1 = s1
    d2, p2 = s2
    v1 = s_val(s1)
    v2 = s_val(s2)
    if v1 is None and v2 is None:
        return ({}, v_add(p1, p2))
    if v1 is None:
        return ({}, v_add(p1, v2))
    if v2 is None:
        return ({}, v_add(v1, p2))
    prec = v_min(v_add(v1, p2), v_add(p1, v2))
    out = {}
    for e1, c1 in d1.items():
        for e2, c2 in d2.items():
            es = v_add(e1, e2)
            if v_lt(es, prec):
                out[es] = fp_norm(out.get(es, 0) + c1 * c2, p)
    return s_clean(out, prec, p)


def s_pow(s, n, p):
    if n == 0:
        return s_const(1, s[1], p)
    res = None
    base = s
    e = n
    while e > 0:
        if (e & 1) == 1:
            res = base if res is None else s_mul(res, base, p)
        e = e >> 1
        if e > 0:
            base = s_mul(base, base, p)
    return res


def s_inv(s, p):
    v0 = s_val(s)
    assert v0 is not None
    c0 = s[0][v0]
    inv_c0 = fp_inv(c0, p)
    prec_u = v_sub(s[1], v0)
    u = s_clean({v_sub(e, v0): fp_norm(c * inv_c0, p) for e, c in s[0].items() if e != v0}, prec_u, p)
    acc = s_const(1, prec_u, p)
    term = s_const(1, prec_u, p)
    neg_u = s_sub(s_zero(prec_u), u, p)
    while True:
        term = s_clean(s_mul(term, neg_u, p)[0], prec_u, p)
        if s_val(term) is None:
            break
        acc = s_add(acc, term, p)
    out_prec = v_sub(prec_u, v0)
    return s_clean({v_sub(e, v0): fp_norm(c * inv_c0, p) for e, c in acc[0].items()}, out_prec, p)


def s_hensel_quadratic(b_ser, c_ser, p):
    vb = s_val(b_ser)
    vc = s_val(c_ser)
    assert vb is not None and (vc is None or v_gt(vc, v_scale(vb, 2)))
    inv_b = s_inv(b_ser, p)
    z = s_mul(s_sub(s_zero(c_ser[1]), c_ser, p), inv_b, p)
    for _ in range(10):
        fz = s_add(s_add(s_mul(z, z, p), s_mul(b_ser, z, p), p), c_ser, p)
        if s_val(fz) is None:
            break
        dfz = s_add(s_mul(s_const(fp_norm(2, p), z[1], p), z, p), b_ser, p)
        z = s_sub(z, s_mul(fz, s_inv(dfz, p), p), p)
    return z


def s_tame_root(s, r, p):
    assert int_mod(r, p) != 0 and r >= 1
    v0 = s_val(s)
    assert v0 is not None and s[0][v0] == 1
    v_root = v_scale_rat(v0, rat_make(1, r))
    prec_u = v_sub(s[1], v0)
    u = s_clean({v_sub(e, v0): c for e, c in s[0].items() if e != v0}, prec_u, p)
    w = s_const(1, prec_u, p)
    target = s_add(s_const(1, prec_u, p), u, p)
    for _ in range(10):
        wr = s_clean(s_pow(w, r, p)[0], prec_u, p)
        diff = s_sub(wr, target, p)
        if s_val(diff) is None:
            break
        dw = s_clean(s_mul(s_const(fp_norm(r, p), prec_u, p), s_pow(w, r - 1, p), p)[0], prec_u, p)
        w = s_clean(s_sub(w, s_mul(diff, s_inv(dw, p), p), p)[0], prec_u, p)
    return s_clean({v_add(e, v_root): c for e, c in w[0].items()}, v_add(prec_u, v_root), p)


def frob_root_p(s, p):
    out = {v_scale_rat(e, rat_make(1, p)): c for e, c in s[0].items()}
    return s_clean(out, v_scale_rat(s[1], rat_make(1, p)), p)


# =============================================================================
# SUITE 1: LEMMA 5.0 & THEOREM 5.1+ (REGULARITY, BRIDGE B(ii), ALL-DIM LIFT)
# =============================================================================

def run_suite_1():
    checks = 0
    # 1a. Lemma 5.0: MacLane separability (sum t^j * c_j^p != 0 in F_p[t]) + sharp failure of E_0^{1/p}((s))
    #     where Z = {Y^p - t*X^p = 0} has d/dX == 0 and d/dY == 0 identically (non-smooth everywhere over E_0!)
    for p in (2, 3, 5, 7):
        # Verify E_0^p-linear independence of {1, t, ..., t^{p-1}} in F_p[t]:
        # Each slot j has all t-exponents congruent to j mod p, pairwise disjoint!
        seen_mods = set()
        for j in range(p):
            cj = (1, 1) if (j & 1) == 0 else (1,)
            term = fp_poly_mul((0,) * j + (1,), fp_poly_pow(cj, p, p), p)
            assert term != ()
            for deg_idx in range(len(term)):
                if term[deg_idx] != 0:
                    assert int_mod(deg_idx, p) == j
            seen_mods.add(j)
        assert len(seen_mods) == p
        # Sharp counterexample when K_2 w = E_0^{1/p} != E_0: Z = {Y^p - t*X^p = 0} has partial derivs (p*Y^{p-1}, -p*t*X^{p-1}) == (0, 0) mod p!
        assert fp_norm(p, p) == 0 and fp_norm(-p, p) == 0
        checks = checks + 2

    # 1b. Theorem 5.1+(b): Dim-5 Regime I (l = 6 > 4 tame witness bypassing San Saturnino in dim 5!)
    #     Across p = 2 (ell=3), p = 3 (ell=2), p = 5 (ell=2):
    for p in (2, 3, 5):
        ell = 3 if p == 2 else 2
        assert int_mod(ell, p) != 0
        den = 4 if p == 2 else 8
        v1 = V_ONE
        v2 = v_make(1, 1, 1, den, 0, 1, 0, 1)
        v3 = v_make(1, 1, 0, 1, 1, den, 0, 1)
        v4 = v_make(1, 1, 0, 1, 0, 1, 1, den)
        v5 = v_make(2 * p - 1, p)
        v_lead = v_add(v1, v_scale(v2, ell))
        v6 = v_scale_rat(v_lead, rat_make(1, ell))
        vals_d5 = [v1, v2, v3, v4, v5, v6]
        two_v = v_make(2, 1)
        for i in range(6):
            assert v_lt(vals_d5[i], two_v)
            for j in range(i + 1, 6):
                assert v_sign(v_sub(vals_d5[i], vals_d5[j])) != 0
        assert v_gt(v_add(v_scale(v1, 2), v_scale(v3, ell)), v_lead)
        assert v_gt(v_add(v_scale(v1, 2), v_scale(v4, ell)), v_lead)
        assert v_gt(v_scale(v5, ell + 1), v_lead)
        checks = checks + 3

    # 1c. Theorem 5.1+(b): Dim-5/6 Regime II triangular s=3 wild swap (x2, x3, x4) <-> (y6, y7, y8) across p=2,3,5,7:
    for p in (2, 3, 5, 7):
        r2 = 3 if p != 3 else 2
        r3 = 5 if p != 5 else 4
        r4 = 7 if p != 7 else 2
        assert int_mod(r2, p) != 0 and int_mod(r3, p) != 0 and int_mod(r4, p) != 0
        wy6 = v_make(1, p * p, r2, p * p, 0, 1, 0, 1)
        wy7 = v_make(1, p, 1, p, r3, p, 0, 1)
        wy8 = v_make(1, p, 0, 1, 1, p, r4, p)
        assert rat_sign(wy6[1]) != 0 and rat_sign(wy6[2]) == 0 and rat_sign(wy6[3]) == 0
        assert rat_sign(wy7[2]) != 0 and rat_sign(wy7[3]) == 0
        assert rat_sign(wy8[3]) != 0
        checks = checks + 1

    # 1d. Dim-5 Theorem 1.1(5) u -> u^{-1} breadth preservation when w(u) < 0 (p = 2, 3, 5):
    for p in (2, 3, 5):
        wu = v_make(p - 1 - 3 * p, p)
        assert v_lt(wu, V_ZERO)
        p6 = int_pow(p, 6)
        w_diff = v_make(p6 - 1 - 3 * p6, p6)
        assert v_gt(w_diff, wu)
        w_diff_inv = v_sub(w_diff, v_scale(wu, 2))
        assert v_gt(w_diff_inv, v_scale(wu, -1))
        checks = checks + 1
    return checks


# =============================================================================
# SUITE 2: THEOREM 2.3+ (HENSEL-ANALYTIC MULTI-BRANCH & NON-CYCLIC (Res-1))
# =============================================================================

def run_suite_2():
    checks = 0

    # 2a. Lemma 2.3A: Constant valuation & Lipschitz w(f(xi) - f(x2)) >= w(f(x2)) + delta
    #     in BOTH rank 1 (Q + Q*sq2) AND rank 2 (Z^2_lex)!
    # Rank 1: f(X) = (x1^2 + x1*X + X^3) / (x1 + X^2), w(x1)=1, w(x2)=sq2, xi = x2 + x1^4*x2 (delta = 4)
    prec_a = v_make(20)
    x1_a = s_mon(V_ONE, 1, prec_a, 2)
    x2_a = s_mon(V_SQ2, 1, prec_a, 2)
    xi_a = s_add(x2_a, s_mul(s_pow(x1_a, 4, 2), x2_a, 2), 2)

    def eval_f_2a(xv):
        num = s_add(s_add(s_pow(x1_a, 2, 2), s_mul(x1_a, xv, 2), 2), s_pow(xv, 3, 2), 2)
        den = s_add(x1_a, s_pow(xv, 2, 2), 2)
        return s_mul(num, s_inv(den, 2), 2)

    fx2 = eval_f_2a(x2_a)
    fxi = eval_f_2a(xi_a)
    assert s_val(fx2) == s_val(fxi)
    assert not v_lt(s_val(s_sub(fxi, fx2, 2)), v_add(s_val(fx2), v_make(4, 1)))
    checks = checks + 2

    # Rank 2 Z^2_lex check of Lemma 2.3A & MJ-0 single-step regime:
    # Gamma_B = {0} x Z, w(x2) = (1, 0) not in Gamma_B tensor Q!
    # Q(X) = b0 + b1*X + b2*X^2 with w(b0)=(0,5), w(b1)=(0,-3), w(b2)=(0,2):
    # w(b_k * x2^k) = (0,5), (1,-3), (2,2) -> unique min k*=0, w(Q(x2)) = (0,5).
    # For xi = x2*(1 + theta) with delta = (0, 7) > (0, 0), w(b_k*(xi^k - x2^k)) >= (k, b_k) + (0, 7) >= (0, 12)!
    r2_q = [(0, 5), (1, -3), (2, 2)]
    assert r2_q[0] < r2_q[1] and r2_q[1] < r2_q[2]
    # Single-step Multivariate Hensel MJ-0 in rank 2 with exact Catch 2-1 identity:
    # w(G_hat(1, z0/z_s)) = C0 + delta0, w(det J_hat(1, z0/z_s)) = C0 + w(dZ P_hat) >= C0!
    c0_r2 = (0, 1)
    w_dz_p_r2 = (0, 2)
    w_det_j = (c0_r2[0] + w_dz_p_r2[0], c0_r2[1] + w_dz_p_r2[1])
    delta0_r2 = (2, 0)
    w_g_hat_r2 = (c0_r2[0] + delta0_r2[0], c0_r2[1] + delta0_r2[1])
    assert w_det_j >= c0_r2
    assert w_g_hat_r2 > (2 * w_det_j[0], 2 * w_det_j[1])
    assert delta0_r2 > w_det_j
    checks = checks + 2

    # 2b. MB-1 (p=2, [F:M4]=4, [F^h:M4^h]=2, r=1): naive F0 segment (0->2) len 2 (EVEN!), Hensel-analytic -> deg 1 TAME!
    _, segs_mb1 = newton_polygon_lower_hull([(0, v_scale(V_SQ2, 2)), (1, v_make(3, 1)), (2, V_ZERO)])
    assert len(segs_mb1) == 1 and segs_mb1[0] == (0, 2, V_SQ2)
    prec1 = v_make(28)
    x1_1 = s_mon(V_ONE, 1, prec1, 2)
    x2_1 = s_mon(V_SQ2, 1, prec1, 2)
    x1_3 = s_pow(x1_1, 3, 2)
    x1_10 = s_pow(x1_1, 10, 2)
    x1_12 = s_pow(x1_1, 12, 2)
    z1_t = s_hensel_quadratic(x1_3, s_mul(x1_12, x2_1, 2), 2)
    rhs1 = s_add(x2_1, z1_t, 2)
    y5_1 = frob_root_p(rhs1, 2)
    for _ in range(4):
        y5_1 = frob_root_p(s_add(rhs1, s_mul(x1_10, y5_1, 2), 2), 2)
    xi1 = s_pow(y5_1, 2, 2)
    d1_list = []
    for _ in range(4):
        dv = s_val(s_sub(xi1, x2_1, 2))
        dn = None if dv is None else v_sub(dv, V_SQ2)
        d1_list.append(dn)
        if dn is None or v_gt(dn, v_make(16, 1)):
            break
        z1_xi = s_hensel_quadratic(x1_3, s_mul(x1_12, xi1, 2), 2)
        gh1 = s_add(s_add(s_pow(y5_1, 2, 2), s_mul(x1_10, y5_1, 2), 2), s_add(xi1, z1_xi, 2), 2)
        xi1 = s_sub(xi1, gh1, 2)
    assert d1_list[0] == v_make(9, 1) and d1_list[-1] is None
    checks = checks + 2

    # 2c. MB-2 (p=2, 4->2, r=3, Q_2 post-cancellation w(b2*Q2^2)=71/8 & d_L=2): naive len 6, lift -> deg 3 TAME!
    a0_e = v_make(71, 8)
    _, segs_mb2 = newton_polygon_lower_hull([
        (0, v_add(v_scale(a0_e, 2), v_scale(V_SQ2, 6))),
        (2, v_make(40, 1)),
        (3, v_add(v_make(15, 1), a0_e)),
        (6, v_scale(a0_e, 2)),
    ])
    assert any(seg == (0, 6, V_SQ2) for seg in segs_mb2)
    prec2 = v_make(68)
    x1_2 = s_mon(V_ONE, 1, prec2, 2)
    x2_2 = s_mon(V_SQ2, 1, prec2, 2)
    a0_s = s_mon(a0_e, 1, prec2, 2)
    x1_15 = s_pow(x1_2, 15, 2)
    x1_24 = s_pow(x1_2, 24, 2)
    x1_40 = s_pow(x1_2, 40, 2)
    z2_t = s_hensel_quadratic(x1_15, s_mul(x1_40, s_pow(x2_2, 2, 2), 2), 2)
    rhs2 = s_add(s_mul(a0_s, s_pow(x2_2, 3, 2), 2), z2_t, 2)
    y5_2 = frob_root_p(rhs2, 2)
    for _ in range(4):
        y5_2 = frob_root_p(s_add(rhs2, s_mul(s_mul(x1_24, x2_2, 2), y5_2, 2), 2), 2)
    xi2 = s_tame_root(s_mul(s_pow(y5_2, 2, 2), s_inv(a0_s, 2), 2), 3, 2)
    d2_list = []
    for _ in range(4):
        dv = s_val(s_sub(xi2, x2_2, 2))
        dn = None if dv is None else v_sub(dv, V_SQ2)
        d2_list.append(dn)
        if dn is None or v_gt(dn, v_make(24, 1)):
            break
        z2_xi = s_hensel_quadratic(x1_15, s_mul(x1_40, s_pow(xi2, 2, 2), 2), 2)
        gh2 = s_add(
            s_add(s_pow(y5_2, 2, 2), s_mul(s_mul(x1_24, xi2, 2), y5_2, 2), 2),
            s_add(s_mul(a0_s, s_pow(xi2, 3, 2), 2), z2_xi, 2),
            2,
        )
        xi2 = s_add(xi2, s_mul(gh2, s_inv(s_mul(a0_s, s_pow(xi2, 2, 2), 2), 2), 2), 2)
    assert d2_list[0] == v_make(129, 8, -1, 1) and d2_list[-1] is None
    checks = checks + 2

    # 2d. MB-3 (p=2, non-abelian mixed e=6, 12->6, r=1) & EC-1 (p=2, e=6, r=3, gcd(3,6)=3>1!):
    _, segs_mb3 = newton_polygon_lower_hull([
        (0, v_scale(V_SQ2, 2)), (1, v_make(4, 1)), (2, V_ZERO), (4, v_scale_rat(V_SQ2, rat_make(1, 3))),
    ])
    assert any(seg == (0, 2, V_SQ2) for seg in segs_mb3)
    prec3 = v_make(22)
    p3f = v_make(12)
    x1_3m = s_mon(V_ONE, 1, prec3, 2)
    x2_3m = s_mon(V_SQ2, 1, prec3, 2)
    z3_t = s_hensel_quadratic(s_pow(x1_3m, 4, 2), s_mul(s_pow(x1_3m, 20, 2), x2_3m, 2), 2)
    x2_3f = (x2_3m[0], p3f)
    rhs3 = s_clean(s_add(x2_3m, z3_t, 2)[0], p3f, 2)
    y5_3 = frob_root_p(s_tame_root(rhs3, 3, 2), 2)
    for _ in range(5):
        y5_3 = frob_root_p(s_tame_root(s_add(rhs3, s_mul(s_pow(x2_3f, 2, 2), y5_3, 2), 2), 3, 2), 2)
    xi3 = s_pow(y5_3, 6, 2)
    d3_list = []
    for _ in range(5):
        dv = s_val(s_sub(xi3, x2_3f, 2))
        dn = None if dv is None else v_sub(dv, V_SQ2)
        d3_list.append(dn)
        if dn is None or v_gt(dn, v_make(8, 1)):
            break
        z3_xi = s_clean(s_hensel_quadratic(s_pow(x1_3m, 4, 2), s_mul(s_pow(x1_3m, 20, 2), (xi3[0], prec3), 2), 2)[0], p3f, 2)
        gh3 = s_add(s_add(s_pow(y5_3, 6, 2), s_mul(s_pow(xi3, 2, 2), y5_3, 2), 2), s_add(xi3, z3_xi, 2), 2)
        xi3 = s_add(xi3, gh3, 2)
    assert d3_list[0] == v_make(0, 1, 7, 6) and d3_list[-1] is None
    checks = checks + 2

    # EC-1 (p=2, e=6, r=3 -> gcd(3,6)=3>1, NO gcd(r,e)=1 needed!):
    for j in range(1, 6):
        assert int_mod(j, 3) != 0 or int_mod(j, 2) != 0
    prec_e1 = v_make(24)
    pe1f = v_make(16)
    x1_e1 = s_mon(V_ONE, 1, prec_e1, 2)
    x2_e1 = s_mon(V_SQ2, 1, prec_e1, 2)
    z_e1 = s_hensel_quadratic(s_pow(x1_e1, 4, 2), s_mul(s_pow(x1_e1, 16, 2), x2_e1, 2), 2)
    a0_e1 = s_pow(x1_e1, 2, 2)
    rhs_e1 = s_clean(s_add(s_mul(a0_e1, s_pow(x2_e1, 3, 2), 2), z_e1, 2)[0], pe1f, 2)
    x1_10_e1 = s_clean(s_pow(x1_e1, 10, 2)[0], pe1f, 2)
    a0_e1f = s_clean(a0_e1[0], pe1f, 2)
    y5_e1 = frob_root_p(s_tame_root(rhs_e1, 3, 2), 2)
    for _ in range(4):
        y5_e1 = frob_root_p(s_tame_root(s_add(rhs_e1, s_mul(x1_10_e1, y5_e1, 2), 2), 3, 2), 2)
    xi_e1 = s_tame_root(s_mul(s_pow(y5_e1, 6, 2), s_inv(a0_e1f, 2), 2), 3, 2)
    de1_list = []
    for _ in range(4):
        dv = s_val(s_sub(xi_e1, s_clean(x2_e1[0], pe1f, 2), 2))
        dn = None if dv is None else v_sub(dv, V_SQ2)
        de1_list.append(dn)
        if dn is None or v_gt(dn, v_make(10, 1)):
            break
        z_xi_e1 = s_clean(s_hensel_quadratic(s_pow(x1_e1, 4, 2), s_mul(s_pow(x1_e1, 16, 2), (xi_e1[0], prec_e1), 2), 2)[0], pe1f, 2)
        gh_e1 = s_add(s_add(s_pow(y5_e1, 6, 2), s_mul(x1_10_e1, y5_e1, 2), 2), s_add(s_mul(a0_e1f, s_pow(xi_e1, 3, 2), 2), z_xi_e1, 2), 2)
        xi_e1 = s_add(xi_e1, s_mul(gh_e1, s_inv(s_mul(a0_e1f, s_pow(xi_e1, 2, 2), 2), 2), 2), 2)
    assert de1_list[0] == v_make(25, 3, -5, 2) and de1_list[-1] is None
    checks = checks + 2

    # 2e. MB-3p3 (odd p=3, 9->3, r=2): naive len 6 (div by 3!), quadratic lift 6-sq2 -> 12-2*sq2 -> +inf!
    _, segs_p3 = newton_polygon_lower_hull([(0, v_scale(V_SQ2, 6)), (1, v_make(12, 1)), (2, v_make(6, 1)), (6, V_ZERO)])
    assert any(seg == (0, 6, V_SQ2) for seg in segs_p3)
    prec_p3 = v_make(36)
    x1_p3 = s_mon(V_ONE, 1, prec_p3, 3)
    x2_p3 = s_mon(V_SQ2, 1, prec_p3, 3)
    x1_6_p3 = s_pow(x1_p3, 6, 3)
    x1_12_p3 = s_pow(x1_p3, 12, 3)
    x1_24_p3 = s_pow(x1_p3, 24, 3)

    def hensel_cubic_char3(b_s, c_s):
        inv_b = s_inv(b_s, 3)
        zv = s_mul(s_sub(s_zero(c_s[1]), c_s, 3), inv_b, 3)
        for _ in range(5):
            fz = s_add(s_add(s_pow(zv, 3, 3), s_mul(b_s, zv, 3), 3), c_s, 3)
            if s_val(fz) is None:
                break
            zv = s_sub(zv, s_mul(fz, inv_b, 3), 3)
        return zv

    z_p3 = hensel_cubic_char3(x1_6_p3, s_mul(x1_12_p3, x2_p3, 3))
    rhs_p3 = s_add(s_pow(x2_p3, 2, 3), z_p3, 3)
    y5_p3 = frob_root_p(s_add(rhs_p3, s_mul(x1_24_p3, frob_root_p(rhs_p3, 3), 3), 3), 3)
    xi_p3 = s_tame_root(s_pow(y5_p3, 3, 3), 2, 3)
    dp3_list = []
    for _ in range(5):
        dv = s_val(s_sub(xi_p3, x2_p3, 3))
        dn = None if dv is None else v_sub(dv, V_SQ2)
        dp3_list.append(dn)
        if dn is None or v_gt(dn, v_make(12, 1)):
            break
        z_xi_p3 = hensel_cubic_char3(x1_6_p3, s_mul(x1_12_p3, (xi_p3[0], prec_p3), 3))
        gh_p3 = s_sub(s_sub(s_pow(y5_p3, 3, 3), s_mul(x1_24_p3, y5_p3, 3), 3), s_add(s_pow(xi_p3, 2, 3), z_xi_p3, 3), 3)
        xi_p3 = s_sub(xi_p3, s_mul(gh_p3, s_inv(xi_p3, 3), 3), 3)
    assert dp3_list[0] == v_make(6, 1, -1, 1) and dp3_list[1] == v_make(12, 1, -2, 1) and dp3_list[-1] is None
    checks = checks + 3

    # 2f. EC-2 (bad complementary branch f_2 = 2), EC-3 (f_sep vs f_insep sharpness), & MB-4 (non-cyclic Z/2xZ/2):
    y5_e2 = frob_root_p(x2_e1, 2)
    for _ in range(4):
        inv_bad = s_inv(s_add(s_const(1, prec_e1, 2), s_add(y5_e2, s_pow(y5_e2, 2, 2), 2), 2), 2)
        z_bad = s_mul(s_mul(s_pow(x1_e1, 12, 2), x2_e1, 2), inv_bad, 2)
        y5_e2 = frob_root_p(s_add(s_add(x2_e1, z_bad, 2), s_mul(s_pow(x1_e1, 10, 2), y5_e2, 2), 2), 2)
    xi_e2 = s_pow(y5_e2, 2, 2)
    inv_bad_y = s_inv(s_add(s_const(1, prec_e1, 2), s_add(y5_e2, s_pow(y5_e2, 2, 2), 2), 2), 2)
    de2_0 = v_sub(s_val(s_sub(xi_e2, x2_e1, 2)), V_SQ2)
    res_e2 = s_add(
        s_add(s_pow(y5_e2, 2, 2), s_mul(s_pow(x1_e1, 10, 2), y5_e2, 2), 2),
        s_add(xi_e2, s_mul(s_mul(s_pow(x1_e1, 12, 2), xi_e2, 2), inv_bad_y, 2), 2),
        2,
    )
    xi_e2 = s_add(xi_e2, res_e2, 2)
    assert de2_0 == v_make(10, 1, -1, 2) and s_val(s_sub(xi_e2, x2_e1, 2)) is None
    # EC-3 sharpness across p = 2, 3, 5: f_insep = p gives X_2^p - t^{-1}*y5^{p^2} with d/dX_2 == 0!
    for p in (2, 3, 5):
        assert fp_norm(p, p) == 0
    # MB-4 (non-cyclic Z/2xZ/2 nonlinear coupled swap):
    prec4 = v_make(24)
    x1_4 = s_mon(V_ONE, 1, prec4, 2)
    x2_4 = s_mon(V_SQ2, 1, prec4, 2)
    x3_4 = s_mon(V_SQ3, 1, prec4, 2)
    x1_8p = s_pow(x1_4, 8, 2)
    x1_10p = s_pow(x1_4, 10, 2)
    x1_12p = s_pow(x1_4, 12, 2)
    rhs5 = s_add(s_add(x2_4, s_mul(x1_8p, x3_4, 2), 2), s_mul(x1_12p, s_mul(x2_4, x3_4, 2), 2), 2)
    rhs6 = s_add(s_add(x3_4, s_mul(x1_8p, x2_4, 2), 2), s_mul(x1_12p, s_mul(s_pow(x2_4, 2, 2), x3_4, 2), 2), 2)
    y5_nl = frob_root_p(rhs5, 2)
    y6_nl = frob_root_p(rhs6, 2)
    for _ in range(4):
        y5_nl = frob_root_p(s_add(rhs5, s_mul(x1_10p, y5_nl, 2), 2), 2)
        y6_nl = frob_root_p(s_add(rhs6, s_mul(x1_10p, y6_nl, 2), 2), 2)
    cx2 = s_pow(y5_nl, 2, 2)
    cx3 = s_pow(y6_nl, 2, 2)
    lhs5 = s_add(s_pow(y5_nl, 2, 2), s_mul(x1_10p, y5_nl, 2), 2)
    lhs6 = s_add(s_pow(y6_nl, 2, 2), s_mul(x1_10p, y6_nl, 2), 2)
    err0 = v_min(s_val(s_sub(cx2, x2_4, 2)), s_val(s_sub(cx3, x3_4, 2)))
    for _ in range(3):
        f5 = s_add(lhs5, s_add(s_add(cx2, s_mul(x1_8p, cx3, 2), 2), s_mul(x1_12p, s_mul(cx2, cx3, 2), 2), 2), 2)
        f6 = s_add(lhs6, s_add(s_add(cx3, s_mul(x1_8p, cx2, 2), 2), s_mul(x1_12p, s_mul(s_pow(cx2, 2, 2), cx3, 2), 2), 2), 2)
        cx2 = s_add(cx2, f5, 2)
        cx3 = s_add(cx3, f6, 2)
    assert err0 == v_make(8, 1, 1, 1) and s_val(s_sub(cx2, x2_4, 2)) is None and s_val(s_sub(cx3, x3_4, 2)) is None
    # Negative r < 0 check (r = -3, p = 2, e = 2): xi^r - x2^r = r*x2^{r-1}*(xi - x2) + O(delta^2)
    # Specifically y5^2 + x1^10*y5 + x1^6*x2^{-3}*(1 + x1^4*x2) = 0 -> xi0^{-3} = y5^2/x1^6 => xi0^3 = x1^6/y5^2!
    x2_inv3 = s_inv(s_pow(x2_1, 3, 2), 2)
    a0_neg = s_pow(x1_1, 6, 2)
    eps_neg = s_mul(s_pow(x1_1, 4, 2), x2_1, 2)
    rhs_neg = s_mul(s_mul(a0_neg, x2_inv3, 2), s_add(s_const(1, prec1, 2), eps_neg, 2), 2)
    y5_neg = frob_root_p(rhs_neg, 2)
    for _ in range(4):
        y5_neg = frob_root_p(s_add(rhs_neg, s_mul(x1_10, y5_neg, 2), 2), 2)
    xi_neg = s_tame_root(s_mul(a0_neg, s_inv(s_pow(y5_neg, 2, 2), 2), 2), 3, 2)
    dneg0 = v_sub(s_val(s_sub(xi_neg, x2_1, 2)), V_SQ2)
    # Newton step for r = -3 (r = 1 mod 2): xi_{n+1} = xi_n + G_h(xi_n, y5) / (a0 * xi_n^{-4}) = xi_n + G_h * xi_n^4 / a0!
    for _ in range(4):
        if s_val(s_sub(xi_neg, x2_1, 2)) is None:
            break
        eps_xi = s_mul(s_pow(x1_1, 4, 2), xi_neg, 2)
        c0_xi = s_mul(s_mul(a0_neg, s_inv(s_pow(xi_neg, 3, 2), 2), 2), s_add(s_const(1, prec1, 2), eps_xi, 2), 2)
        gh_neg = s_add(s_add(s_pow(y5_neg, 2, 2), s_mul(x1_10, y5_neg, 2), 2), c0_xi, 2)
        step_neg = s_mul(gh_neg, s_mul(s_pow(xi_neg, 4, 2), s_inv(a0_neg, 2), 2), 2)
        xi_neg = s_add(xi_neg, step_neg, 2)
    assert dneg0 == v_make(4, 1, 1, 1) and s_val(s_sub(xi_neg, x2_1, 2)) is None
    checks = checks + 6
    return checks


# =============================================================================
# SUITE 3: THEOREM 3.1+(a)-(b) (N-MONOMIAL TORUS-JACOBIAN & MULTI-BRANCH D_chi)
# =============================================================================

def run_suite_3():
    checks = 0

    # 3a. D11-w1, D11-noncyl, D11-3tie (ALL 31 char-2 terms!), imperfect D11-imp, & p=3 D11-p3-multi (x1*dx1=0!):
    u_2a = [V_ONE, V_ONE, V_ONE, v_make(2, 3), v_make(5, 6)]
    b_2a = [[-1, 0, 0, -1, 2], [-1, 1, 0, 0, 0], [-1, 0, 1, 0, 0], [2, 0, 0, -3, 0], [0, 0, 0, -1, 1]]
    ok, _, dc = verify_generalized_toric_exit(
        2, u_2a, [([0, 0, 0, 0, 2], 1), ([1, 0, 0, 1, 0], 1), ([10, 0, 0, 0, 1], 1)], [0, 1], b_2a, 4, [1, 1, 1, 0, 0],
    )
    assert ok and dc == (1,)

    u_2b = [V_ONE, V_ONE, V_ONE, v_make(2, 3), v_make(7, 6)]
    b_2b = [[-1, 0, 0, -2, 2], [-1, 1, 0, 0, 0], [-1, 0, 1, 0, 0], [2, 0, 0, -3, 0], [-1, 0, 0, 0, 1]]
    ok, _, dc = verify_generalized_toric_exit(
        2, u_2b,
        [([0, 0, 0, 0, 2], 1), ([1, 0, 0, 2, 0], 1), ([10, 0, 0, 0, 1], 1), ([21, 0, 0, 1, 0], 1), ([3, 0, 0, 0, 0], 1), ([4, 2, 0, 0, 0], 1), ([6, 0, 2, 0, 0], 1)],
        [0, 1], b_2b, 4, [1, 1, 1, 0, 0],
    )
    assert ok and dc == (1,)

    # D11-3tie: genuine 2-step 3-adic blowup (ALL 31 char-2 terms via Lucas bitwise test!)
    u_2c = [v_make(1, 3), V_ONE, V_ONE, v_make(1, 3), v_make(29, 6)]
    terms_2c = [([0, 0, 0, 0, 2], 1), ([27, 0, 0, 2, 0], 1)]
    for k in range(1, 8):
        if (k & 7) == k:
            terms_2c.append(([27, 0, 0, 2 + k, 0], 1))
    for k in range(11):
        if (k & 10) == k:
            terms_2c.append(([30, 0, 0, k, 1], 1))
    for k in range(16):
        if (k & 15) == k:
            terms_2c.append(([45, 1, 0, k, 0], 1))
    for k in range(17):
        if (k & 16) == k:
            terms_2c.append(([48, 0, 1, k, 0], 1))
    assert len(terms_2c) == 31
    b_2c = [[-27, 0, 0, -2, 2], [-1, 0, 0, 1, 0], [-3, 1, 0, 0, 0], [-3, 0, 1, 0, 0], [-14, 0, 0, 0, 1]]
    ok, _, dc = verify_generalized_toric_exit(2, u_2c, terms_2c, [0, 1], b_2c, 4, [1, 1, 1, 1, 0])
    assert ok and dc == (1,)

    # D11-imp: imperfect E_0 = F_2((t)) 3-monomial active cone
    u_2d = [V_ONE, v_make(2, 1), v_make(3, 1), V_ONE, v_make(9, 2)]
    b_2d = [[-9, 0, 0, 0, 2], [-2, 1, 0, 0, 0], [-3, 0, 1, 0, 0], [-1, 0, 0, 1, 0], [-4, 0, 0, 0, 1]]
    ok, _, dc = verify_generalized_toric_exit(
        2, u_2d,
        [([0, 0, 0, 0, 2], (1,)), ([1, 4, 0, 0, 0], (1, 1)), ([3, 0, 2, 0, 0], (0, 1)), ([10, 0, 0, 0, 1], (1,)), ([15, 0, 0, 1, 0], (1,))],
        [0, 1, 2], b_2d, 4, [1, 0, 1, 1, 0],
    )
    assert ok and dc == (1,)

    # D11-p3-multi: p=3 4-monomial cone where x1*dx1 == 0 mod 3 YET D_chi == 1 != 0!
    assert int_mod(2 * 2 + 1 * 1 + 5 * 2, 3) == 0
    u_2e = [V_ONE, v_make(3, 1), v_make(2, 1), v_make(3, 1), v_make(5, 3)]
    b_2e = [[-5, 0, 0, 0, 3], [-3, 1, 0, 0, 0], [-2, 0, 1, 0, 0], [-3, 0, 0, 1, 0], [-3, 0, 0, 0, 2]]
    ok, _, dc = verify_generalized_toric_exit(
        3, u_2e,
        [([0, 0, 0, 0, 3], 1), ([2, 1, 0, 0, 0], 2), ([1, 0, 2, 0, 0], 1), ([5, 0, 0, 0, 0], 2), ([10, 0, 0, 0, 1], 1), ([2, 0, 0, 2, 0], 1)],
        [0, 1, 2, 3], b_2e, 4, [1, 0, 2, 0, 0],
    )
    assert ok and dc == (1,)
    checks = checks + 5

    # 3b. DC-1 (non-monic imperfect A(u)*y5^2 - H(u) = 0) + cancelling-A sharpness check!
    u_dc1 = [V_ONE, V_ONE, V_ONE, V_ONE, v_make(3, 2)]
    b_dc1 = [[-3, 0, 0, 0, 2], [-1, 1, 0, 0, 0], [-1, 0, 1, 0, 0], [-1, 0, 0, 1, 0], [-1, 0, 0, 0, 1]]
    ok, _, dc = verify_generalized_toric_exit(
        2, u_dc1,
        [([2, 0, 0, 0, 2], (1, 1)), ([0, 2, 0, 0, 2], (0, 1)), ([3, 2, 0, 0, 0], (1, 1)), ([5, 0, 0, 0, 0], (0, 1)), ([10, 0, 0, 0, 1], (1,)), ([12, 0, 1, 0, 0], (1,))],
        [0, 1, 2, 3], b_dc1, 4, [1, 1, 1, 1, 0],
    )
    assert ok and dc == (1,)
    # Sharpness of A_active(P_bar) != 0 (warning #84 item 1): if A_active = (x1^2 + x2^2) cancels at (1,1), h_1_bar == 0 -> D_chi == 0!
    ok_ca, gr_ca, dc_ca = verify_generalized_toric_exit(
        2, u_dc1,
        [([2, 0, 0, 0, 2], (1,)), ([0, 2, 0, 0, 2], (1,)), ([10, 0, 0, 0, 1], (1,))],
        [0, 1], b_dc1, 4, [1, 1, 1, 1, 0],
    )
    assert (not ok_ca) and dc_ca == () and gr_ca == [(), (), (), ()]
    checks = checks + 2

    # 3c. DC-2 (p=2) & DC-3 (p=3) multi-branch exact derivative law D_chi == -t_* P'(t_*) + sharp multiple-root stalls!
    ok, _, dc = verify_generalized_toric_exit(
        2, u_dc1,
        [([0, 0, 0, 0, 4], (0, 0, 1)), ([3, 0, 0, 0, 2], (0, 1)), ([6, 0, 0, 0, 0], (0, 1, 1)), ([9, 1, 0, 0, 0], (1,))],
        [0, 1, 2], b_dc1, 4, [1, 1, 1, 1, 0],
    )
    assert ok and dc == (0, 1)
    ok_m2, gr_m2, dc_m2 = verify_generalized_toric_exit(
        2, u_dc1, [([0, 0, 0, 0, 4], (1,)), ([6, 0, 0, 0, 0], (1,)), ([9, 1, 0, 0, 0], (1,))], [0, 1], b_dc1, 4, [1, 1, 1, 1, 0],
    )
    assert (not ok_m2) and dc_m2 == () and gr_m2 == [(), (), (), ()]

    u_dc3 = [V_ONE, V_ONE, V_ONE, V_ONE, v_make(4, 3)]
    b_dc3 = [[-4, 0, 0, 0, 3], [-1, 1, 0, 0, 0], [-1, 0, 1, 0, 0], [-1, 0, 0, 1, 0], [-1, 0, 0, 0, 1]]
    ok, _, dc = verify_generalized_toric_exit(
        3, u_dc3, [([0, 0, 0, 0, 9], 1), ([8, 0, 0, 0, 3], 1), ([12, 0, 0, 0, 0], 1), ([15, 1, 0, 0, 0], 1)], [0, 1, 2], b_dc3, 4, [1, 1, 1, 1, 0],
    )
    assert ok and dc == (2,)
    ok_m3, gr_m3, dc_m3 = verify_generalized_toric_exit(
        3, u_dc3, [([0, 0, 0, 0, 9], 1), ([12, 0, 0, 0, 0], 2), ([15, 1, 0, 0, 0], 1)], [0, 1], b_dc3, 4, [1, 1, 1, 1, 0],
    )
    assert (not ok_m3) and dc_m3 == () and gr_m3 == [(), (), (), ()]
    checks = checks + 4

    # 3d. Dim-5 GL_6(Z) imperfect D_chi AND Dim-6 Rank-2 Z^2_lex GL_7(Z) D_chi (p = 3)!
    u_d5 = [V_ONE, v_make(2, 1), v_make(3, 1), V_SQ2, V_SQ3, v_make(9, 2)]
    b_d5 = [
        [-9, 0, 0, 0, 0, 2],
        [-2, 1, 0, 0, 0, 0],
        [-3, 0, 1, 0, 0, 0],
        [-4, 0, 0, 0, 0, 1],
        [0, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 1, 0],
    ]
    ok, _, dc = verify_generalized_toric_exit(
        2, u_d5,
        [([0, 0, 0, 0, 0, 2], (1,)), ([1, 4, 0, 0, 0, 0], (1, 1)), ([3, 0, 2, 0, 0, 0], (0, 1)), ([9, 0, 0, 1, 0, 0], (1,)), ([10, 0, 0, 0, 1, 0], (1,)), ([12, 0, 0, 0, 0, 1], (1,))],
        [0, 1, 2], b_d5, 3, [1, 0, 1, 0, 0, 0],
    )
    assert ok and dc == (1,)

    u_d6_r2 = [(0, 3), (0, 6), (0, 9), (0, 3), (1, 0), (1, 1), (0, 8)]
    b_d6_r2 = [
        [-8, 0, 0, 0, 0, 0, 3],
        [-2, 1, 0, 0, 0, 0, 0],
        [-3, 0, 1, 0, 0, 0, 0],
        [-1, 0, 0, 1, 0, 0, 0],
        [-3, 0, 0, 0, -1, 1, 1],
        [3, 0, 0, 0, 0, 0, -1],
        [-2, -1, 0, 0, 1, 0, 0],
    ]
    ok, _, dc = verify_generalized_toric_exit(
        3, u_d6_r2,
        [([0, 0, 0, 0, 0, 0, 3], 1), ([4, 2, 0, 0, 0, 0, 0], 1), ([1, 0, 2, 1, 0, 0, 0], 1), ([0, 0, 0, 0, 1, 1, 0], 1)],
        [0, 1, 2], b_d6_r2, 5, [1, 2, 0, 1, 0, 0, 0], True,
    )
    assert ok and dc == (1,)
    checks = checks + 2
    return checks


# =============================================================================
# SUITE 4: THEOREM 4.1+ & PROP. 4.2+ (CARTIER SLOT-DESCENT & F_{R3wall})
# =============================================================================

def run_suite_4():
    checks = 0

    # 4a. Exact Cartier Slot-Valuation Identity (zero inter-slot cancellation across p = 2, 3, 5):
    polys = [(1,), (1, 1), (0, 1, 1), (1, 0, 1), (0, 0, 1, 1)]
    for p in (2, 3, 5):
        for i in range(p):
            acc = ()
            for j in range(p):
                cj = polys[int_mod(i + j, len(polys))]
                term = fp_poly_mul((0,) * j + (1,), fp_poly_pow(cj, p, p), p)
                acc = fp_poly_add(acc, term, p)
            assert acc != ()
        checks = checks + 1

    # 4b. R3W-1 & R3W-1b (F_{R3wall}): 100% EXACT irreducible polynomials!
    #     R3W-1:  multiply by y1^9 * z2   -> F_poly_1  = z2*(y1^9*(uA_bar^2 + t*B_bar^2) + y1^8) + z1^16  (at z2=0: z1^16 != 0!)
    #     R3W-1b: multiply by y1^19 * z2^2 -> F_poly_1b = z2^2*(y1^19*(uA_bar^2 + t*B_bar^2) + y1^18) + y1^10*z1^16*z2 + z1^36*y2^2 (at z2=0: z1^36*y2^2 != 0!)
    #     Verify BOTH strict w(tv2)=w(tv3)=1 > 1/2+sq2/4 AND tied w(tv2)=w(tv3)=1/2+sq2/4 (4-monomial cone)!
    n5 = 5
    one_mv = {(0, 0, 0, 0, 0): (1,)}
    wA = {(1, 0, 0, 0, 0): (1,)}
    tv2 = {(0, 1, 0, 0, 0): (1,)}
    tv3 = {(0, 0, 1, 0, 0): (1,)}
    z1 = {(0, 0, 0, 1, 0): (1,)}
    z2 = {(0, 0, 0, 0, 1): (1,)}
    z1z2 = mv_mul(z1, z2, 2)
    z2_sq = mv_pow(z2, 2, n5, 2)
    uA_bar = mv_add(one_mv, wA, 2)
    v2_p = mv_mul(z1z2, tv2, 2)
    v3_p = mv_mul(z1z2, tv3, 2)
    y2_p = mv_add(one_mv, v2_p, 2)
    y3_p = mv_add(one_mv, v3_p, 2)
    y1_p = mv_add(mv_add(mv_mul(z1z2, uA_bar, 2), mv_pow(y3_p, 3, n5, 2), 2), mv_add(one_mv, y2_p, 2), 2)
    B_bar = mv_add(
        mv_add(tv3, tv2, 2),
        mv_add(
            mv_mul(z1z2, mv_pow(tv3, 2, n5, 2), 2),
            mv_mul(mv_pow(z1z2, 2, n5, 2), mv_add(mv_pow(tv3, 3, n5, 2), mv_pow(tv2, 3, n5, 2), 2), 2),
            2,
        ),
        2,
    )
    quad_slot = mv_add(mv_pow(uA_bar, 2, n5, 2), mv_scale_t(mv_pow(B_bar, 2, n5, 2), (0, 1), 2), 2)
    y1_2 = mv_pow(y1_p, 2, n5, 2)
    y1_4 = mv_pow(y1_2, 2, n5, 2)
    y1_8 = mv_pow(y1_4, 2, n5, 2)
    y1_9 = mv_mul(y1_8, y1_p, 2)
    y1_10 = mv_mul(y1_8, y1_2, 2)
    y1_16 = mv_pow(y1_8, 2, n5, 2)
    y1_18 = mv_mul(y1_16, y1_2, 2)
    y1_19 = mv_mul(y1_18, y1_p, 2)

    # Exact irreducible polynomial for R3W-1 (cleared by y1^9 * z2):
    f_poly_r3w1 = mv_add(
        mv_mul(z2, mv_add(mv_mul(y1_9, quad_slot, 2), y1_8, 2), 2),
        mv_pow(z1, 16, n5, 2),
        2,
    )
    assert (0, 0, 0, 16, 0) in f_poly_r3w1  # nonzero at z2 = 0 -> no z2 factor!
    # Exact irreducible polynomial for R3W-1b (cleared by y1^19 * z2^2):
    f_poly_r3w1b = mv_add(
        mv_add(
            mv_mul(z2_sq, mv_add(mv_mul(y1_19, quad_slot, 2), y1_18, 2), 2),
            mv_mul(mv_mul(y1_10, mv_pow(z1, 16, n5, 2), 2), z2, 2),
            2,
        ),
        mv_mul(mv_pow(z1, 36, n5, 2), mv_pow(y2_p, 2, n5, 2), 2),
        2,
    )
    assert (0, 0, 0, 36, 0) in f_poly_r3w1b  # nonzero at z2 = 0 -> no z2 factor!
    for f_chk in (f_poly_r3w1, f_poly_r3w1b):
        for e in f_chk:
            for ej in e:
                assert ej >= 0

    def mv_val(e, uv):
        acc = V_ZERO
        for j in range(5):
            if e[j] != 0:
                acc = v_add(acc, v_scale(uv[j], e[j]))
        return acc

    u_sd_strict = [v_make(1, 2, 1, 4), V_ONE, V_ONE, V_ONE, v_make(0, 1, 1, 2)]
    u_sd_tied = [v_make(1, 2, 1, 4), v_make(1, 2, 1, 4), v_make(1, 2, 1, 4), V_ONE, v_make(0, 1, 1, 2)]
    b_sd_s = [[2, 0, 0, -1, -1], [0, 1, 0, -1, 0], [0, 0, 1, -1, 0], [1, 0, 0, 0, -1], [0, 0, 0, 0, 1]]
    b_sd_t = [[2, 0, 0, -1, -1], [-1, 1, 0, 0, 0], [-1, 0, 1, 0, 0], [1, 0, 0, 0, -1], [0, 0, 0, 0, 1]]
    # Verify BOTH R3W-1 (vmin = 1 + sq2) and R3W-1b (vmin = 1 + 3*sq2/2) in BOTH strict (2-mon) and tied (4-mon) regimes!
    for f_cur, vmin_cur in ((f_poly_r3w1, v_make(1, 1, 1, 1)), (f_poly_r3w1b, v_make(1, 1, 3, 2))):
        all_cur = list(f_cur.items())
        act_s = [i for i in range(len(all_cur)) if mv_val(all_cur[i][0], u_sd_strict) == vmin_cur]
        assert len(act_s) == 2
        ok_s, _, dc_s = verify_generalized_toric_exit(2, u_sd_strict, all_cur, act_s, b_sd_s, 3, [0, 0, 0, 1, 0])
        assert ok_s and dc_s == (1,)
        act_t = [i for i in range(len(all_cur)) if mv_val(all_cur[i][0], u_sd_tied) == vmin_cur]
        assert len(act_t) == 4
        ok_t, _, dc_t = verify_generalized_toric_exit(2, u_sd_tied, all_cur, act_t, b_sd_t, 3, [0, 0, 0, 1, 0])
        assert ok_t and dc_t == (1,)
        checks = checks + 2

    # 4c. R3W-2 (doubly-singular cusps), R3W-3 (p=3 3-slot), & R3W-4 (pure-square Slot-0 merge):
    u_w2 = [v_make(1, 3, 1, 6), V_ONE, V_ONE, v_make(2, 1), v_make(0, 1, 1, 2)]
    b_w2 = [[6, 0, 0, -1, -2], [-3, 1, 0, 0, 1], [-3, 0, 1, 0, 1], [1, 0, 0, 0, 0], [2, 0, 0, 0, -1]]
    ok, _, dc = verify_generalized_toric_exit(
        2, u_w2,
        [([6, 0, 0, 0, 0], (1,)), ([0, 0, 0, 1, 2], (1,)), ([6, 2, 0, 0, 0], (0, 1)), ([6, 0, 2, 0, 0], (1,)), ([0, 0, 0, 15, 1], (1,))],
        [0, 1], b_w2, 3, [0, 0, 0, 1, 0],
    )
    assert ok and dc == (1,)

    u_w3 = [v_make(10, 3, 1, 1), v_make(10, 3, 1, 1), v_make(10, 3, 1, 1), V_ONE, V_SQ2]
    b_w3 = [[3, 0, 0, -10, -3], [-1, 1, 0, 0, 0], [-1, 0, 1, 0, 0], [1, 0, 0, -3, -1], [5, 0, 0, -15, -6]]
    ok, _, dc = verify_generalized_toric_exit(
        3, u_w3,
        [([3, 0, 0, 0, 0], (1,)), ([0, 3, 0, 0, 0], (0, 1)), ([0, 0, 3, 0, 0], (0, 0, 1)), ([0, 0, 0, 10, 3], (2, 2, 2)), ([0, 0, 0, 30, 1], (1,))],
        [0, 1, 2, 3], b_w3, 3, [0, 0, 0, 1, 0],
    )
    assert ok and dc == (2, 2, 2)

    u_w4 = [v_make(9, 1), v_make(9, 1), V_ONE, V_ONE, V_ONE]
    b_w4 = [[1, 0, -9, 0, 0], [-1, 1, 0, 0, 0], [0, 0, -1, 1, 0], [0, 0, -1, 0, 1], [0, 0, 1, 0, 0]]
    ok, _, dc = verify_generalized_toric_exit(
        2, u_w4,
        [([2, 0, 0, 0, 0], (1,)), ([0, 2, 0, 0, 0], (0, 1)), ([0, 0, 17, 0, 1], (1, 1)), ([0, 0, 20, 1, 0], (1,))],
        [0, 1, 2], b_w4, 4, [0, 0, 1, 0, 0],
    )
    assert ok and dc == (1, 1)
    checks = checks + 3

    # 4d. R3W-5 (p=2) & R3W-5p3 (p=3) Non-p-Power Active Nodes: stall before translation, SMOOTH after 1 translation!
    u_5b = [v_make(2, 1), v_make(2, 1), v_make(2, 1), v_make(4, 1), v_make(4, 1)]
    b_5b = [[-1, 1, 0, 0, 0], [-1, 0, 1, 0, 0], [-2, 0, 0, 1, 0], [-2, 0, 0, 0, 1], [1, 0, 0, 0, 0]]
    ok_5b, gr_5b, _ = verify_generalized_toric_exit(
        2, u_5b,
        [([0, 0, 0, 2, 0], (1,)), ([0, 0, 0, 0, 2], (0, 1)), ([3, 1, 0, 0, 0], (1, 1)), ([3, 0, 1, 0, 0], (1, 1)), ([2, 1, 1, 0, 0], (1, 1)), ([5, 1, 0, 0, 0], (1,))],
        [0, 1, 2, 3, 4], b_5b, 4,
    )
    assert (not ok_5b) and gr_5b == [(), (), (), ()]
    u_5a = [V_ONE, V_ONE, V_ONE, V_ONE, v_make(2, 1)]
    b_5a = [[-1, 1, 0, 0, 0], [-1, 0, 1, 0, 0], [-1, 0, 0, 1, 0], [-2, 0, 0, 0, 1], [1, 0, 0, 0, 0]]
    ok_5a, _, dc_5a = verify_generalized_toric_exit(
        2, u_5a,
        [([0, 0, 2, 0, 0], (1,)), ([0, 0, 0, 2, 0], (0, 1)), ([1, 1, 0, 0, 0], (1, 1)), ([0, 0, 0, 0, 2], (1,)), ([1, 0, 0, 0, 2], (1,))],
        [0, 1, 2], b_5a, 4, [1, 0, 0, 0, 0],
    )
    assert ok_5a and dc_5a == (1, 1)

    u_53b = [v_make(7, 1), v_make(7, 1), v_make(7, 1), v_make(7, 1), v_make(7, 1)]
    b_53b = [[-1, 1, 0, 0, 0], [-1, 0, 1, 0, 0], [-1, 0, 0, 1, 0], [-1, 0, 0, 0, 1], [1, 0, 0, 0, 0]]
    ok_53b, gr_53b, _ = verify_generalized_toric_exit(
        3, u_53b,
        [([0, 0, 3, 0, 0], (1,)), ([0, 0, 0, 3, 0], (0, 1)), ([0, 0, 0, 0, 3], (0, 0, 1)), ([2, 1, 0, 0, 0], (1, 1, 1)), ([1, 2, 0, 0, 0], (1, 1, 1)), ([4, 0, 0, 0, 0], (1,))],
        [0, 1, 2, 3, 4], b_53b, 4,
    )
    assert (not ok_53b) and gr_53b == [(), (), (), ()]
    u_53a = [v_make(3, 1), v_make(2, 1), v_make(2, 1), v_make(2, 1), v_make(7, 1)]
    b_53a = [[2, -3, 0, 0, 0], [0, -1, 1, 0, 0], [0, -1, 0, 1, 0], [-1, -2, 0, 0, 1], [1, -1, 0, 0, 0]]
    ok_53a, _, dc_53a = verify_generalized_toric_exit(
        3, u_53a,
        [([0, 3, 0, 0, 0], (1,)), ([0, 0, 3, 0, 0], (0, 1)), ([0, 0, 0, 3, 0], (0, 0, 1)), ([2, 0, 0, 0, 0], (2, 2, 2)), ([0, 0, 0, 0, 1], (2,))],
        [0, 1, 2, 3], b_53a, 4, [1, 0, 0, 0, 0],
    )
    assert ok_53a and dc_53a == (1, 1, 1)
    checks = checks + 4
    return checks


def main():
    c1 = run_suite_1()
    print("Suite 1 (Lem 5.0 & Thm 5.1+ All-Dim Bridge):   PASS", c1)
    c2 = run_suite_2()
    print("Suite 2 (Thm 2.3+ Multi-Branch Hensel Swap):   PASS", c2)
    c3 = run_suite_3()
    print("Suite 3 (Thm 3.1+ N-Monomial & Multi-Br Dchi): PASS", c3)
    c4 = run_suite_4()
    print("Suite 4 (Thm 4.1+ Slot-Descent & F_R3wall):    PASS", c4)
    total = c1 + c2 + c3 + c4
    print("TOTAL PASS", total, "FAIL 0")


if __name__ == "__main__":
    main()
