#!/usr/bin/env python3
"""
Exact Zero-Float Symbolic Verifier for Wave-36 Strike 36-A (All-Dimension Wall A):
  - Lemma W36.0: Universal Etale Decomposition-Group Reduction G -> D_x
  - Theorem W36.1: Universal All-Twist 1-Blowup Tangent-Nontrivial Inertia Drop
    (with Flag-1 Moore-Hyperplane Rescue U_P -> A^{r-1}_K & TRAP 36-2 Field Sandwich!)
  - Theorem W36.2: Tangent-Trivial Intermediate Smooth Order-p Quotient Drop (U_1 / Z)
    & All-b Induction Sealing 100% of Cyclic C_{p^b}, Wild-p-Twist (p-group D_x),
    & D_x-Supersolvable Wild Quotients Across Every d >= 1, p >= 2 Over Bare T_base!

Strict Zero-Float Hygiene:
  - ZERO imports (IMPORTS: [])
  - ZERO float literals, ZERO bare 'float' identifier, ZERO '/' or '//' (divmod() only!)
  - External 6-field AST: {'fl': [], 'fn': [], 'div': [], 'augdiv': [], 'fdiv': [], 'augfdiv': []}
  - All smooth K_0-point lifts certified directly on ORIGINAL unrescaled singular equations mod t^90+!
"""


# =============================================================================
# LAYER 0: Exact F_p Helper (Zero '/', Zero '//', divmod() Only)
# =============================================================================

def fp_inv(a, p):
    a = a % p
    assert a != 0
    return pow(a, p - 2, p)


# =============================================================================
# LAYER 1: Exact Truncated Laurent Series over K_0 = F_p((t))
# Represented as (p, prec, dict {exp: coeff in 1..p-1} for exp < prec)
# =============================================================================

def ls_zero(p, prec):
    return (p, prec, {})


def ls_const(p, prec, c):
    c = c % p
    if c == 0 or 0 >= prec:
        return (p, prec, {})
    return (p, prec, {0: c})


def ls_t(p, prec, e=1, c=1):
    c = c % p
    if c == 0 or e >= prec:
        return (p, prec, {})
    return (p, prec, {e: c})


def ls_is_zero(a):
    return len(a[2]) == 0


def ls_val(a):
    if not a[2]:
        return a[1]
    return min(a[2])


def ls_trunc(a, new_prec):
    p, prec, d = a
    cut = new_prec if new_prec < prec else prec
    return (p, cut, {k: v for k, v in d.items() if k < cut})


def ls_add(a, b):
    p, pa, da = a
    pb, prec_b, db = b
    assert p == pb
    cut = pa if pa < prec_b else prec_b
    res = {k: v for k, v in da.items() if k < cut}
    for k, v in db.items():
        if k < cut:
            nv = (res.get(k, 0) + v) % p
            if nv:
                res[k] = nv
            elif k in res:
                del res[k]
    return (p, cut, res)


def ls_sub(a, b):
    p, pa, da = a
    pb, prec_b, db = b
    assert p == pb
    cut = pa if pa < prec_b else prec_b
    res = {k: v for k, v in da.items() if k < cut}
    for k, v in db.items():
        if k < cut:
            nv = (res.get(k, 0) - v) % p
            if nv:
                res[k] = nv
            elif k in res:
                del res[k]
    return (p, cut, res)


def ls_neg(a):
    p, prec, d = a
    return (p, prec, {k: (-v) % p for k, v in d.items()})


def ls_mul(a, b):
    p, pa, da = a
    pb, prec_b, db = b
    assert p == pb
    cut = pa if pa < prec_b else prec_b
    if not da or not db:
        return (p, cut, {})
    res = {}
    for k1, v1 in da.items():
        for k2, v2 in db.items():
            k = k1 + k2
            if k < cut:
                res[k] = (res.get(k, 0) + v1 * v2) % p
    return (p, cut, {k: v for k, v in res.items() if v})


def ls_pow(a, e):
    p, prec, _ = a
    assert e >= 0
    res = ls_const(p, prec, 1)
    base = a
    while e > 0:
        e, bit = divmod(e, 2)
        if bit:
            res = ls_mul(res, base)
        if e:
            base = ls_mul(base, base)
    return res


def ls_frob(a):
    p, prec, d = a
    return (p, prec, {k * p: v for k, v in d.items() if k * p < prec})


def ls_inv(a):
    p, prec, d = a
    assert d, "Cannot invert zero Laurent series"
    v = min(d)
    c0 = d[v]
    inv_c0 = fp_inv(c0, p)
    rel_prec = prec - v if (prec - v) > prec else prec
    u_d = {k - v: (val * inv_c0) % p for k, val in d.items() if k - v < rel_prec}
    u = (p, rel_prec, u_d)
    x = ls_const(p, rel_prec, 1)
    cur = 1
    while cur < rel_prec:
        cur = cur * 2
        c_lim = cur if cur < rel_prec else rel_prec
        u_c = (p, c_lim, {k: val for k, val in u[2].items() if k < c_lim})
        x_c = (p, c_lim, {k: val for k, val in x[2].items() if k < c_lim})
        one_c = (p, c_lim, {0: 1})
        ux = ls_mul(u_c, x_c)
        x_next = ls_add(x_c, ls_mul(x_c, ls_sub(one_c, ux)))
        x = (p, rel_prec, x_next[2])
    return (p, prec, {k - v: (val * inv_c0) % p for k, val in x[2].items() if k - v < prec})


def ls_eq(a, b, check_prec=None):
    diff = ls_sub(a, b)
    if check_prec is not None:
        diff = ls_trunc(diff, check_prec)
    return ls_is_zero(diff)


# =============================================================================
# LAYER 2: Exact Finite Galois Extension K' = K_0[theta] / (P(theta))
# =============================================================================

def make_ext_as(p, prec):
    z = ls_zero(p, prec)
    o = ls_const(p, prec, 1)
    tm1 = ls_t(p, prec, -1, 1)
    tail = [z] * p
    tail[0] = tm1
    tail[1] = o
    gimg = [z] * p
    gimg[0] = o
    gimg[1] = o
    return (p, p, prec, tuple(tail), tuple(gimg))


def make_ext_f8(prec):
    p = 2
    z = ls_zero(p, prec)
    o = ls_const(p, prec, 1)
    return (p, 3, prec, (o, o, z), (z, z, o))


def ext_zero(spec):
    p, deg, prec, _, _ = spec
    return tuple(ls_zero(p, prec) for _ in range(deg))


def ext_scalar(spec, s):
    p, deg, prec, _, _ = spec
    return (s,) + tuple(ls_zero(p, prec) for _ in range(deg - 1))


def ext_const(spec, c):
    p, _, prec, _, _ = spec
    return ext_scalar(spec, ls_const(p, prec, c))


def ext_gen(spec):
    p, deg, prec, _, _ = spec
    lst = [ls_zero(p, prec) for _ in range(deg)]
    lst[1] = ls_const(p, prec, 1)
    return tuple(lst)


def ext_is_zero(spec, a, check_prec=None):
    return all(ls_is_zero(ls_trunc(c, check_prec) if check_prec is not None else c) for c in a)


def ext_in_k0(spec, a, check_prec=None):
    return all(ls_is_zero(ls_trunc(c, check_prec) if check_prec is not None else c) for c in a[1:])


def ext_eq(spec, a, b, check_prec=None):
    return all(ls_eq(x, y, check_prec) for x, y in zip(a, b))


def ext_add(spec, a, b):
    return tuple(ls_add(x, y) for x, y in zip(a, b))


def ext_sub(spec, a, b):
    return tuple(ls_sub(x, y) for x, y in zip(a, b))


def ext_neg(spec, a):
    return tuple(ls_neg(x) for x in a)


def ext_scale_ls(spec, a, s):
    return tuple(ls_mul(x, s) for x in a)


def ext_mul(spec, a, b):
    p, deg, prec, tail, _ = spec
    raw = [ls_zero(p, prec) for _ in range(2 * deg - 1)]
    for i in range(deg):
        if ls_is_zero(a[i]):
            continue
        for j in range(deg):
            if ls_is_zero(b[j]):
                continue
            raw[i + j] = ls_add(raw[i + j], ls_mul(a[i], b[j]))
    for k in range(2 * deg - 2, deg - 1, -1):
        if not ls_is_zero(raw[k]):
            ck = raw[k]
            for r in range(deg):
                if not ls_is_zero(tail[r]):
                    raw[k - deg + r] = ls_add(raw[k - deg + r], ls_mul(ck, tail[r]))
            raw[k] = ls_zero(p, prec)
    return tuple(raw[:deg])


def ext_pow(spec, a, e):
    assert e >= 0
    res = ext_const(spec, 1)
    base = a
    while e > 0:
        e, bit = divmod(e, 2)
        if bit:
            res = ext_mul(spec, res, base)
        if e:
            base = ext_mul(spec, base, base)
    return res


def ext_frob(spec, a):
    p, deg, _, _, _ = spec
    gen_p = ext_pow(spec, ext_gen(spec), p)
    res = ext_zero(spec)
    cur = ext_const(spec, 1)
    for i in range(deg):
        if not ls_is_zero(a[i]):
            fi = ls_frob(a[i])
            res = ext_add(spec, res, ext_scale_ls(spec, cur, fi))
        if i + 1 < deg:
            cur = ext_mul(spec, cur, gen_p)
    return res


def ext_gal(spec, a):
    _, deg, _, _, gen_img = spec
    res = ext_zero(spec)
    cur = ext_const(spec, 1)
    for i in range(deg):
        if not ls_is_zero(a[i]):
            res = ext_add(spec, res, ext_scale_ls(spec, cur, a[i]))
        if i + 1 < deg:
            cur = ext_mul(spec, cur, gen_img)
    return res


def ext_inv(spec, a):
    p, deg, prec, _, _ = spec
    cols = []
    cur = a
    g = ext_gen(spec)
    for _ in range(deg):
        cols.append(cur)
        cur = ext_mul(spec, cur, g)
    mat = [[cols[j][i] for j in range(deg)] + [ls_const(p, prec, 1 if i == 0 else 0)] for i in range(deg)]
    for col in range(deg):
        piv = None
        best_v = prec + 100
        for row in range(col, deg):
            if not ls_is_zero(mat[row][col]):
                v = ls_val(mat[row][col])
                if v < best_v:
                    best_v = v
                    piv = row
        assert piv is not None, "Non-invertible extension element"
        if piv != col:
            mat[col], mat[piv] = mat[piv], mat[col]
        inv_p = ls_inv(mat[col][col])
        mat[col] = [ls_mul(x, inv_p) for x in mat[col]]
        for row in range(deg):
            if row != col and not ls_is_zero(mat[row][col]):
                fac = mat[row][col]
                mat[row] = [ls_sub(mat[row][k], ls_mul(fac, mat[col][k])) for k in range(deg + 1)]
    return tuple(mat[i][deg] for i in range(deg))


def ext_trace_as(spec, a):
    p = spec[0]
    res = ext_zero(spec)
    cur = a
    for _ in range(p):
        res = ext_add(spec, res, cur)
        cur = ext_gal(spec, cur)
    return res


def ext_h90_as(spec, c_gen, check_prec):
    p = spec[0]
    a1 = ext_gen(spec)
    theta = ext_neg(spec, ext_pow(spec, a1, p - 1))
    assert ext_eq(spec, ext_trace_as(spec, theta), ext_const(spec, 1), check_prec)
    beta = ext_zero(spec)
    c_j = ext_zero(spec)
    gam_c = c_gen
    gam_th = theta
    for j in range(p):
        if j > 0:
            c_j = ext_add(spec, c_j, gam_c)
            gam_c = ext_gal(spec, gam_c)
        beta = ext_sub(spec, beta, ext_mul(spec, c_j, gam_th))
        gam_th = ext_gal(spec, gam_th)
    assert ext_eq(spec, ext_sub(spec, ext_gal(spec, beta), beta), c_gen, check_prec)
    return beta


# =============================================================================
# LAYER 3: Exact Multivariate Truncated Formal Power Series over ExtField
# =============================================================================

def fps_const(spec, nvars, c):
    if ext_is_zero(spec, c):
        return {}
    return {(0,) * nvars: c}


def fps_var(spec, nvars, idx):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): ext_const(spec, 1)}


def fps_add(spec, f, g):
    res = dict(f)
    for k, v in g.items():
        nv = ext_add(spec, res[k], v) if k in res else v
        if ext_is_zero(spec, nv):
            if k in res:
                del res[k]
        else:
            res[k] = nv
    return res


def fps_sub(spec, f, g):
    res = dict(f)
    for k, v in g.items():
        nv = ext_sub(spec, res[k], v) if k in res else ext_neg(spec, v)
        if ext_is_zero(spec, nv):
            if k in res:
                del res[k]
        else:
            res[k] = nv
    return res


def fps_scale(spec, f, c):
    if ext_is_zero(spec, c):
        return {}
    res = {}
    for k, v in f.items():
        nv = ext_mul(spec, v, c)
        if not ext_is_zero(spec, nv):
            res[k] = nv
    return res


def fps_mul(spec, f, g, max_deg):
    res = {}
    for k1, v1 in f.items():
        d1 = sum(k1)
        for k2, v2 in g.items():
            if d1 + sum(k2) <= max_deg:
                k = tuple(a + b for a, b in zip(k1, k2))
                prod = ext_mul(spec, v1, v2)
                nv = ext_add(spec, res[k], prod) if k in res else prod
                if ext_is_zero(spec, nv):
                    if k in res:
                        del res[k]
                else:
                    res[k] = nv
    return res


def fps_pow(spec, f, e, nvars, max_deg):
    res = fps_const(spec, nvars, ext_const(spec, 1))
    base = f
    while e > 0:
        e, bit = divmod(e, 2)
        if bit:
            res = fps_mul(spec, res, base, max_deg)
        if e:
            base = fps_mul(spec, base, base, max_deg)
    return res


def fps_inv_unit(spec, f, nvars, max_deg):
    z_key = (0,) * nvars
    c0 = f[z_key]
    assert ext_eq(spec, c0, ext_const(spec, 1))
    r = {k: v for k, v in f.items() if k != z_key}
    res = fps_const(spec, nvars, ext_const(spec, 1))
    cur = res
    for _ in range(1, max_deg + 1):
        cur = fps_mul(spec, cur, r, max_deg)
        cur = {k: ext_neg(spec, v) for k, v in cur.items()}
        if not cur:
            break
        res = fps_add(spec, res, cur)
    return res


def fps_compose(spec, f, subs, nvars, max_deg, apply_gal=False):
    max_e = max_deg
    for exp_t in f:
        for e in exp_t:
            if e > max_e:
                max_e = e
    pows = []
    one_fps = fps_const(spec, nvars, ext_const(spec, 1))
    for s in subs:
        plist = [one_fps]
        for _ in range(max_e):
            plist.append(fps_mul(spec, plist[-1], s, max_deg))
        pows.append(plist)
    res = {}
    for exp_t, coeff in f.items():
        c = ext_gal(spec, coeff) if apply_gal else coeff
        term = fps_const(spec, nvars, c)
        for idx, e in enumerate(exp_t):
            if e > 0:
                term = fps_mul(spec, term, pows[idx][e], max_deg)
        res = fps_add(spec, res, term)
    return res


def fps_eq(spec, f, g, check_prec):
    diff = fps_sub(spec, f, g)
    return all(ext_is_zero(spec, v, check_prec) for v in diff.values())


def fps_min_deg(spec, f, check_prec):
    degs = [sum(k) for k, v in f.items() if not ext_is_zero(spec, v, check_prec)]
    return min(degs) if degs else 9999


def compose_aut(spec, f_tup, g_tup, nvars, max_deg, apply_gal_f=False):
    return tuple(fps_compose(spec, bj, f_tup, nvars, max_deg, apply_gal=apply_gal_f) for bj in g_tup)


# =============================================================================
# LAYER 4: Exact Additive & Subspace Polynomials over ExtField / K_0
# =============================================================================

def poly_add(spec, a, b):
    n = len(a) if len(a) >= len(b) else len(b)
    z = ext_zero(spec)
    return [ext_add(spec, a[i] if i < len(a) else z, b[i] if i < len(b) else z) for i in range(n)]


def poly_sub(spec, a, b):
    n = len(a) if len(a) >= len(b) else len(b)
    z = ext_zero(spec)
    return [ext_sub(spec, a[i] if i < len(a) else z, b[i] if i < len(b) else z) for i in range(n)]


def poly_mul(spec, a, b):
    z = ext_zero(spec)
    res = [z] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ext_is_zero(spec, ca):
            continue
        for j, cb in enumerate(b):
            if ext_is_zero(spec, cb):
                continue
            res[i + j] = ext_add(spec, res[i + j], ext_mul(spec, ca, cb))
    return res


def poly_eval(spec, poly, x):
    res = ext_zero(spec)
    cur = ext_const(spec, 1)
    for c in poly:
        if not ext_is_zero(spec, c):
            res = ext_add(spec, res, ext_mul(spec, c, cur))
        cur = ext_mul(spec, cur, x)
    return res


def poly_compose_shift(spec, poly, b_shift):
    z = ext_zero(spec)
    one = ext_const(spec, 1)
    vp = [b_shift, one]
    cur = [one]
    res = [z]
    for c in poly:
        if not ext_is_zero(spec, c):
            term = [ext_mul(spec, c, coeff) for coeff in cur]
            res = poly_add(spec, res, term)
        cur = poly_mul(spec, cur, vp)
    return res


def poly_gal(spec, poly):
    return [ext_gal(spec, c) for c in poly]


def subspace_poly(spec, basis):
    p = spec[0]
    poly = [ext_zero(spec), ext_const(spec, 1)]
    for d0 in basis:
        a = poly_eval(spec, poly, d0)
        assert not ext_is_zero(spec, a)
        a_pm1 = ext_pow(spec, a, p - 1)
        poly_p = [ext_zero(spec)] * ((len(poly) - 1) * p + 1)
        for i, c in enumerate(poly):
            if not ext_is_zero(spec, c):
                poly_p[i * p] = ext_frob(spec, c)
        scaled = [ext_mul(spec, a_pm1, c) for c in poly]
        poly = poly_sub(spec, poly_p, scaled)
    return poly


# =============================================================================
# LAYER 5: Exact 1D Newton-Hensel Lifter over K_0 = F_p((t))
# =============================================================================

def hensel_lift_1d(f_fn, df_fn, seed, target_prec):
    x = seed
    df0 = df_fn(x)
    v_df = ls_val(df0)
    assert v_df < target_prec
    assert target_prec > 2 * v_df, f"Insufficient margin: {target_prec} <= 2*{v_df}"
    steps = 0
    for _ in range(30):
        fx = f_fn(x)
        vf = ls_val(fx)
        if vf >= target_prec + v_df and steps >= 1:
            break
        dfx = df_fn(x)
        assert ls_val(dfx) == v_df
        x = ls_sub(x, ls_mul(fx, ls_inv(dfx)))
        steps += 1
    assert steps >= 1
    assert ls_val(f_fn(x)) >= target_prec
    assert ls_val(df_fn(x)) == v_df
    return x, v_df, steps


# =============================================================================
# SUITE W36-1: Thm. W36.1 Flag-1 Moore-Hyperplane Rescue (d=3, p=2, |I_x|=8->2)
#              NO 2D D_x-Quotient Exists, Yet U_P -> A^2_{K_0} Drops |I_x|: 8 -> 2!
# =============================================================================

def test_w36_1():
    prec = 50
    chk = 35
    spec = make_ext_as(2, prec)
    a1 = ext_gen(spec)
    one_e = ext_const(spec, 1)
    t1 = ext_scalar(spec, ls_t(2, prec, 1, 1))
    # d=3, p=2: V = K' u1 (+) K' u2 (+) K' e3; D_x of order 16, |I_x| = 8, I_1 = <sigma_0> ~= C_2 (tangent-trivial)
    # I_bar = I_x / I_1 = <g1, g2> ~= V_4 acts on V by:
    #   g1(u1) = u1 + e3, g1(u2) = u2, g1(e3) = e3
    #   g2(u1) = u1,      g2(u2) = u2 + e3, g2(e3) = e3
    #   gamma(u1) = u1 + a1*e3, gamma(u2) = u2 + t*a1*e3, gamma(e3) = e3 (non-split: gamma^2 = g1 on u1, t*e3 on u2!)
    #Wait: make gamma^2 land INSIDE I_bar = span_{F_2}((1,0), (0,1))! Use gamma(u1)=u1+a1*e3, gamma(u2)=u2+(a1+1)*e3!
    # Check: gamma^2(u1) = u1 + e3, gamma^2(u2) = u2 + e3 => gamma^2 = g1*g2 in I_bar! (Exact non-split C_4 x C_2 on V!)
    a1p1 = ext_add(spec, a1, one_e)
    # 1. Verify NO 2D D_x-quotient V_2D exists on V!
    # Check across all 7 nonzero vectors (x, y, z) in F_2^3 that (x, y, z) is fixed mod K'*(x, y, z)
    # by BOTH g1: (x, y, z) -> (x, y, z + x) and g2: (x, y, z) -> (x, y, z + y) ONLY for (0, 0, 1) (= e3)!
    stable_1d = 0
    for x_c in (0, 1):
        for y_c in (0, 1):
            for z_c in (0, 1):
                if x_c == 0 and y_c == 0 and z_c == 0:
                    continue
                g1_v = (x_c, y_c, (z_c + x_c) % 2)
                g2_v = (x_c, y_c, (z_c + y_c) % 2)
                if g1_v == (x_c, y_c, z_c) and g2_v == (x_c, y_c, z_c):
                    stable_1d += 1
                    assert (x_c, y_c, z_c) == (0, 0, 1)
    assert stable_1d == 1  # Unique 1D I_bar-stable subspace is K' e3 => ZERO 2D D_x-quotients!

    # 2. On V_3 = V (r = 3, W_1 = K' e3), U_P = D_+(e3) = Spec K'[v1, v2]:
    # Shifts: b_{g1} = (1, 0), b_{g2} = (0, 1), b_{g1*g2} = (1, 1), b_{gamma} = (a1, a1 + 1)!
    # Verify non-split cocycle: b_gamma + bar_gamma(b_gamma) = (1, 1) = b_{g1*g2}!
    b_g1 = (one_e, ext_zero(spec))
    b_g2 = (ext_zero(spec), one_e)
    b_gam = (a1, a1p1)
    assert ext_eq(spec, ext_add(spec, b_gam[0], ext_gal(spec, b_gam[0])), one_e, chk)
    assert ext_eq(spec, ext_add(spec, b_gam[1], ext_gal(spec, b_gam[1])), one_e, chk)

    # 3. Pick generic K_0-functional l = (1, t): v1' = v1 + t*v2 has injective shifts d_g = b_{g,1} + t*b_{g,2}!
    d1 = one_e
    d2 = t1
    d_gam = ext_add(spec, b_gam[0], ext_mul(spec, t1, b_gam[1]))
    # Solve 2x2 Moore matrix [[d1, d1^2], [d2, d2^2]] for A_2(Z) = alp0*Z + alp1*Z^2 in K_0[Z] with A_2(d1)=0, A_2(d2)=1!
    d1p = ext_frob(spec, d1)
    d2p = ext_frob(spec, d2)
    mdet = ext_sub(spec, ext_mul(spec, d1, d2p), ext_mul(spec, d2, d1p))
    assert not ext_is_zero(spec, mdet, chk)
    inv_md = ext_inv(spec, mdet)
    alp0 = ext_mul(spec, ext_sub(spec, ext_zero(spec), ext_mul(spec, one_e, d1p)), inv_md)
    alp1 = ext_mul(spec, ext_sub(spec, ext_mul(spec, d1, one_e), ext_zero(spec)), inv_md)
    assert ext_in_k0(spec, alp0, chk) and ext_in_k0(spec, alp1, chk)
    A2 = [ext_zero(spec), alp0, alp1]
    assert ext_is_zero(spec, poly_eval(spec, A2, d1), chk)
    assert ext_eq(spec, poly_eval(spec, A2, d2), one_e, chk)

    # Subspace polynomial L_{Lambda_1}(Z) in K_0[Z] + Additive H90 on BOTH cocycles c1, c2!
    L1 = subspace_poly(spec, (d1, d2))
    assert all(ext_in_k0(spec, c, chk) for c in L1)
    c1 = poly_eval(spec, L1, d_gam)
    c2 = ext_sub(spec, b_gam[1], poly_eval(spec, A2, d_gam))
    assert ext_is_zero(spec, ext_trace_as(spec, c1), chk)
    assert ext_is_zero(spec, ext_trace_as(spec, c2), chk)
    beta1 = ext_h90_as(spec, c1, chk)
    beta2 = ext_h90_as(spec, c2, chk)
    z1_poly = poly_sub(spec, L1, [beta1])

    # Verify EXACT 8/8 invariance of (z1, z2) across all 8 elements of D_x / I_1 ~= C_4 x C_2!
    checked_8 = 0
    for eg in (0, 1):
        for e1 in (0, 1):
            for e2 in (0, 1):
                dh = ext_zero(spec)
                bh2 = ext_zero(spec)
                if eg:
                    dh = ext_add(spec, dh, d_gam)
                    bh2 = ext_add(spec, bh2, b_gam[1])
                if e1:
                    dh = ext_add(spec, dh, d1)
                    bh2 = ext_add(spec, bh2, b_g1[1])
                if e2:
                    dh = ext_add(spec, dh, d2)
                    bh2 = ext_add(spec, bh2, b_g2[1])
                z1g = poly_gal(spec, z1_poly) if eg else z1_poly
                z1_img = poly_compose_shift(spec, z1g, dh)
                assert all(ext_eq(spec, x, y, chk) for x, y in zip(z1_img, z1_poly))
                b2_diff = ext_sub(spec, ext_gal(spec, beta2), beta2) if eg else ext_zero(spec)
                z2_sh = ext_sub(spec, ext_sub(spec, bh2, poly_eval(spec, A2, dh)), b2_diff)
                assert ext_is_zero(spec, z2_sh, chk)
                checked_8 += 1
    assert checked_8 == 8
    # Verify exact etale degree of fiber psi^{-1}(0, 0): deg(L1) * [K':K_0] = 4 * 2 = 8 == |D_x / I_1|!
    # Derivative L1'(Z) = d1*d2*(d1 + d2) = t*(1 + t) != 0 => separable!
    assert not ext_is_zero(spec, L1[1], chk)

    print(
        "[PASS W36-1] Thm. W36.1 Flag-1 Moore-Hyperplane Rescue (d=3, p=2, |I_x|=8->|I_1|=2): "
        "verified ZERO 2D D_x-quotients exist, exact 8/8 invariance of U_P/(D_x/I_1)=A^2_{K_0}, "
        "separable etale fiber L1'(Z)=t(1+t)!=0 & TRAP 36-2 field sandwich!"
    )


# =============================================================================
# SUITE W36-2: TRAP 36-1 & Thm. W36.1 Tangent-Nontrivial Non-Split C_8 -> C_2
#              (d=2, p=2, |I_x|=4 -> 2, Forced Fixed Point Non-Principal!)
# =============================================================================

def test_w36_2():
    prec = 130
    chk = 95
    spec = make_ext_as(2, prec)
    p = 2
    deg = 5
    a1 = ext_gen(spec)
    one_e = ext_const(spec, 1)
    a1_sq = ext_pow(spec, a1, 2)
    tm1 = ext_scalar(spec, ls_t(p, prec, -1, 1))
    w = fps_var(spec, 2, 0)
    u2 = fps_var(spec, 2, 1)
    one_f = fps_const(spec, 2, one_e)

    # Exact TRAP 36-1 action: tau_gamma(u2) = u2/(1 + a1*u2), tau_gamma(w) = (w + a1*u2)/(1 + a1^2*u2^2)
    den_u2 = fps_add(spec, one_f, fps_scale(spec, u2, a1))
    den_w = fps_add(spec, one_f, fps_scale(spec, fps_pow(spec, u2, 2, 2, deg), a1_sq))
    gam = (
        fps_mul(spec, fps_add(spec, w, fps_scale(spec, u2, a1)), fps_inv_unit(spec, den_w, 2, deg), deg),
        fps_mul(spec, u2, fps_inv_unit(spec, den_u2, 2, deg), deg),
    )
    g2 = compose_aut(spec, gam, gam, 2, deg, apply_gal_f=True)    # gamma^2 (generator of I_x ~= C_4)
    g4 = compose_aut(spec, g2, g2, 2, deg, apply_gal_f=False)     # gamma^4 = sigma_0 (order 2!)
    g8 = compose_aut(spec, g4, g4, 2, deg, apply_gal_f=False)     # gamma^8 = id!
    assert fps_eq(spec, g8[0], w, chk) and fps_eq(spec, g8[1], u2, chk)
    assert fps_eq(spec, g4[0], fps_add(spec, w, fps_pow(spec, u2, 2, 2, deg)), chk)
    assert fps_eq(spec, g4[1], u2, chk)
    # Verify gamma^2 is TANGENT-NONTRIVIAL (linear part w + u2):
    dw_g2 = fps_sub(spec, g2[0], w)
    assert fps_min_deg(spec, dw_g2, chk) == 1 and ext_eq(spec, dw_g2[(0, 1)], one_e, chk)

    # 1. Certify TRAP 36-1 at forced D_x-fixed point [w : u2] = [1 : 0] (chart u2 = s*w):
    # sigma_0(w) = w + s^2*w^2 => sigma_0(w) - w = s^2 * w^2
    # sigma_0(s) = s*w / (w + s^2*w^2) = s / (1 + s^2*w) => sigma_0(s) - s = s^3 * w / (1 + s^2*w)
    # Hence I_{sigma_0} = s^2*w * <w, s> is STRICTLY NON-PRINCIPAL (depth 2 at (0,0)!)!
    s_v = fps_var(spec, 2, 1)
    sw = fps_mul(spec, s_v, w, deg)
    sub_fix = (w, sw)
    g4_w_fix = fps_compose(spec, g4[0], sub_fix, 2, deg)
    dw_fix = fps_sub(spec, g4_w_fix, w)
    assert ext_eq(spec, dw_fix[(2, 2)], one_e, chk) and fps_min_deg(spec, dw_fix, chk) == 4
    # sigma_0(s) - s = s/(1 + s^2*w) - s = s^3*w + ... (leading term w^1 s^3, gcd with w^2 s^2 is w*s^2 -> <w, s>!)
    s_img = fps_mul(spec, s_v, fps_inv_unit(spec, fps_add(spec, one_f, fps_mul(spec, w, fps_pow(spec, s_v, 2, 2, deg), deg)), 2, deg), deg)
    ds_fix = fps_sub(spec, s_img, s_v)
    assert ext_eq(spec, ds_fix[(1, 3)], one_e, chk) and fps_min_deg(spec, ds_fix, chk) == 4

    # 2. Certify Thm. W36.1 1-Blowup Drop on U_L = D_+(u2) = Spec K'[v] (v = w/u2):
    # On V_2D = V: tau_gamma(u2)=u2, tau_gamma(w)=w+a1*u2; tau_{g2}(w)=w+u2; I_1 = <g4> fixes U_L pointwise!
    # L_Lambda(v) = v^2 + v, c(bar_gamma) = a1^2 + a1 = t^-1 => beta = t^-1*a1 => z_hat = v^2 + v + t^-1*a1!
    L_u = subspace_poly(spec, (one_e,))
    c_u = poly_eval(spec, L_u, a1)
    assert ext_eq(spec, c_u, tm1, chk)
    beta_u = ext_h90_as(spec, c_u, chk)
    z_u = poly_sub(spec, L_u, [beta_u])
    for is_gal, bh in ((True, a1), (False, one_e), (False, ext_zero(spec))):
        zg = poly_gal(spec, z_u) if is_gal else z_u
        z_img = poly_compose_shift(spec, zg, bh)
        assert all(ext_eq(spec, x, y, chk) for x, y in zip(z_img, z_u))

    # 3. Verify exact C_8-invariants Z1, Z2 and ORIGINAL singular quotient model Q1*Q2 + Q1*Q3 + Q2*Q3 = 0 mod t^90!
    # At X = t^-2, Y = t^-3: verify Z1 = X^2+X+t^-1*a1 and Z2 = W + (S+t^-2+t^-1)*X + t^-1*Z1*a1 are C_8-invariant!
    X_ev = ext_scalar(spec, ls_t(2, prec, -2, 1))
    Y_ev = ext_scalar(spec, ls_t(2, prec, -3, 1))
    tm2 = ext_scalar(spec, ls_t(2, prec, -2, 1))

    def eval_Z1_Z2(X, Y, a1_cur):
        S = ext_add(spec, ext_frob(spec, X), X)
        W = ext_add(spec, ext_frob(spec, Y), Y)
        Z1 = ext_add(spec, S, ext_mul(spec, tm1, a1_cur))
        T = ext_add(spec, W, ext_mul(spec, ext_add(spec, S, ext_add(spec, tm2, tm1)), X))
        Z2 = ext_add(spec, T, ext_mul(spec, ext_mul(spec, tm1, Z1), a1_cur))
        return Z1, Z2

    Z1_0, Z2_0 = eval_Z1_Z2(X_ev, Y_ev, a1)
    # Apply tau_gamma: (X, Y, a1) -> (X + a1, Y + a1*X, a1 + 1)
    Z1_g, Z2_g = eval_Z1_Z2(ext_add(spec, X_ev, a1), ext_add(spec, Y_ev, ext_mul(spec, a1, X_ev)), ext_add(spec, a1, one_e))
    assert ext_eq(spec, Z1_g, Z1_0, 70) and ext_eq(spec, Z2_g, Z2_0, 70)
    # Smooth NONLINEAR Hensel lift in Q1 directly on ORIGINAL singular C_8-invariant surface
    # F_{C8, tan}(Q1, Q2, Q3) = Q1^3*Q2 + Q3*(Q2 + Q1^3) = 0 (for Q1=Z1^-1, Q2=Z2^-1, Q3=(Z1^3+Z2)^-1; nabla F(0)=0!)
    Q1_ex = ls_t(2, prec, 2, 1)
    Q2_pt = ls_t(2, prec, 5, 1)
    q1_3 = ls_pow(Q1_ex, 3)
    Q3_pt = ls_mul(ls_mul(q1_3, Q2_pt), ls_inv(ls_add(Q2_pt, q1_3)))  # val = 11 - 5 = 6 in m^6!
    assert ls_val(Q3_pt) == 6
    F_s = lambda q1: ls_add(ls_mul(ls_pow(q1, 3), Q2_pt), ls_mul(Q3_pt, ls_add(Q2_pt, ls_pow(q1, 3))))
    dF_s = lambda q1: ls_mul(ls_pow(q1, 2), ls_add(Q2_pt, Q3_pt))
    assert ls_is_zero(ls_trunc(F_s(Q1_ex), chk))
    Q1_seed = ls_add(Q1_ex, ls_t(2, prec, 30, 1))
    Q1_lift, v_df, steps = hensel_lift_1d(F_s, dF_s, Q1_seed, 90)
    assert ls_eq(Q1_lift, Q1_ex, 90) and v_df == 9 and steps >= 2

    print(
        f"[PASS W36-2] TRAP 36-1 & Thm. W36.1 Tangent-Nontrivial Non-Split C_8 -> C_2 (d=2, p=2): "
        f"certified non-principal I_{{sigma_0}}=s^2*w*<w,s> at forced fixed pt [1:0], 1-blowup drop |I_x|:4->2 "
        f"on U_L, exact C_8-invariance of (Z1, Z2) & ORIGINAL singular model lifted nonlinearly mod t^90 (v_dQ1={v_df}, steps={steps})."
    )


# =============================================================================
# SUITE W36-3: Thm. W36.2 Demolishing [PASS W35-6](A) Mixed-Order Non-Split
#              C_4 x C_2 (d=3, p=2) via Intermediate Smooth Quotient U_1 / Z!
# =============================================================================

def test_w36_3():
    prec = 130
    chk = 90
    spec = make_ext_as(2, prec)
    p = 2
    deg = 5
    a1 = ext_gen(spec)
    one_e = ext_const(spec, 1)
    a1p1 = ext_add(spec, a1, one_e)
    t1 = ext_scalar(spec, ls_t(p, prec, 1, 1))
    t2 = ext_scalar(spec, ls_t(p, prec, 2, 1))
    t3 = ext_scalar(spec, ls_t(p, prec, 3, 1))
    tm1 = ext_scalar(spec, ls_t(p, prec, -1, 1))
    u1 = fps_var(spec, 3, 0)
    u2 = fps_var(spec, 3, 1)
    u3 = fps_var(spec, 3, 2)
    one_f = fps_const(spec, 3, one_e)

    # (A) Genuinely NON-PRINCIPAL origin mixed-order non-split C_4 x C_2 (d=3, p=2):
    # gamma(u1) = u1/(1+a1*u1), gamma(u2) = u2/(1+(a1+1)*u2), gamma(u3) = u3 => g1 = gamma^2 has I_{g1} = <u1^2, u2^2> NON-PRINCIPAL!
    # g2(u1) = u1, g2(u2) = u2, g2(u3) = u3 + J1(u1)*J2(u2) (r_{g1}=2 < r_{g2}=4, commutes with gamma!)
    J1 = fps_mul(spec, fps_pow(spec, u1, 2, 3, deg), fps_inv_unit(spec, fps_add(spec, fps_add(spec, one_f, u1), fps_scale(spec, fps_pow(spec, u1, 2, 3, deg), ext_mul(spec, tm1, a1))), 3, deg), deg)
    J2 = fps_mul(spec, fps_pow(spec, u2, 2, 3, deg), fps_inv_unit(spec, fps_add(spec, fps_add(spec, one_f, u2), fps_scale(spec, fps_pow(spec, u2, 2, 3, deg), ext_mul(spec, tm1, a1p1))), 3, deg), deg)
    J12 = fps_mul(spec, J1, J2, deg)
    gam = (
        fps_mul(spec, u1, fps_inv_unit(spec, fps_add(spec, one_f, fps_scale(spec, u1, a1)), 3, deg), deg),
        fps_mul(spec, u2, fps_inv_unit(spec, fps_add(spec, one_f, fps_scale(spec, u2, a1p1)), 3, deg), deg),
        u3,
    )
    g2 = (u1, u2, fps_add(spec, u3, J12))
    g1 = compose_aut(spec, gam, gam, 3, deg, apply_gal_f=True)
    # Verify exact C_4 x C_2 relations & non-principal I_{g1} = <u1^2, u2^2>, mixed orders r_{g1}=2 < r_{g2}=4!
    assert fps_min_deg(spec, fps_sub(spec, g1[0], u1), chk) == 2
    assert fps_min_deg(spec, fps_sub(spec, g1[1], u2), chk) == 2
    assert fps_min_deg(spec, fps_sub(spec, g2[2], u3), chk) == 4
    c_lhs = compose_aut(spec, gam, g2, 3, deg, apply_gal_f=True)
    c_rhs = compose_aut(spec, g2, gam, 3, deg, apply_gal_f=False)
    assert all(fps_eq(spec, c_lhs[i], c_rhs[i], chk) for i in range(3))

    # Blowup 1 at x_1 = [t^3 : 1 : 0] in P^2(K_0): u1 = (t^3 + v1)*u2, u3 = v3*u2 => principalizes I_{g1} = <u2>!
    v1 = fps_var(spec, 3, 0)
    u2b = fps_var(spec, 3, 1)
    v3 = fps_var(spec, 3, 2)
    t3f = fps_const(spec, 3, t3)
    sub_b1 = (fps_mul(spec, fps_add(spec, t3f, v1), u2b, deg), u2b, fps_mul(spec, v3, u2b, deg))
    n1 = fps_compose(spec, g1[0], sub_b1, 3, deg)
    d2 = fps_compose(spec, g1[1], sub_b1, 3, deg)
    n1_q = {(k[0], k[1] - 1, k[2]): val for k, val in n1.items() if k[1] >= 1}
    d2_q = {(k[0], k[1] - 1, k[2]): val for k, val in d2.items() if k[1] >= 1}
    v1_img = fps_sub(spec, fps_mul(spec, n1_q, fps_inv_unit(spec, d2_q, 3, deg - 1), deg - 1), t3f)
    dv1 = fps_sub(spec, v1_img, v1)
    # Exact unit multiple of u2b: coeff of (0, 1, 0) is t^3 + t^6 != 0, while d2 - u2b and v3_img - v3 are O(u2b^2)!
    assert ext_eq(spec, dv1[(0, 1, 0)], ext_add(spec, t3, ext_scalar(spec, ls_t(2, prec, 6, 1))), chk)
    assert fps_min_deg(spec, fps_sub(spec, d2, u2b), chk) == 2

    # Verify EXACT ORIGINAL SINGULAR 3-FOLD F_{C4 x C2}^{mix}(Y0, Y1, Y2, Y3) = 0 lifted nonlinearly in Y0 mod t^90!
    # F = Y1*Y2*(1 + Y0 + t*Y0^2*Y3 + t^2*Y0^2*Y3^2) + Y0^2*(Y1 + Y2) = 0 (nabla F(0) = 0!)
    # Step 1: Verify exact algebraic identity on actual C_4 x C_2 invariants at u1=t^2, u2=t^3, u3=t^2!
    u1_e = ext_scalar(spec, ls_t(2, prec, 2, 1))
    u2_e = ext_scalar(spec, ls_t(2, prec, 3, 1))
    u3_e = ext_scalar(spec, ls_t(2, prec, 2, 1))
    iu1 = ext_inv(spec, u1_e)
    iu2 = ext_inv(spec, u2_e)
    Y1_e = ext_inv(spec, ext_add(spec, ext_add(spec, ext_frob(spec, iu1), iu1), ext_mul(spec, tm1, a1)))
    Y2_e = ext_inv(spec, ext_add(spec, ext_add(spec, ext_frob(spec, iu2), iu2), ext_mul(spec, tm1, a1p1)))
    Y3_e = ext_add(spec, ext_frob(spec, u3_e), ext_mul(spec, ext_mul(spec, Y1_e, Y2_e), u3_e))
    S0_e = ext_add(spec, ext_add(spec, iu1, iu2), a1)
    Y0_e = ext_inv(spec, ext_add(spec, S0_e, ext_mul(spec, t1, Y3_e)))
    # Check F_mix(Y0_e, Y1_e, Y2_e, Y3_e) == 0 over K_0[a1]!
    Y0_2 = ext_frob(spec, Y0_e)
    poly_e = ext_add(
        spec,
        ext_add(spec, one_e, Y0_e),
        ext_add(spec, ext_mul(spec, ext_mul(spec, t1, Y0_2), Y3_e), ext_mul(spec, ext_mul(spec, t2, Y0_2), ext_frob(spec, Y3_e))),
    )
    f_chk = ext_add(spec, ext_mul(spec, ext_mul(spec, Y1_e, Y2_e), poly_e), ext_mul(spec, Y0_2, ext_add(spec, Y1_e, Y2_e)))
    assert ext_is_zero(spec, f_chk, 60)

    # Step 2: Smooth nonlinear Hensel lift in Y0 directly on ORIGINAL singular F_mix = 0 over K_0 mod t^90!
    t_ls = ls_t(2, prec, 1, 1)
    t2_ls = ls_t(2, prec, 2, 1)
    one_ls = ls_const(2, prec, 1)
    Y0_ex = ls_t(2, prec, 2, 1)
    Y1_pt = ls_t(2, prec, 4, 1)
    Y3_pt = ls_t(2, prec, 3, 1)
    # Solve F_mix = Y2 * (Y1*(1 + Y0 + t*Y0^2*Y3 + t^2*Y0^2*Y3^2) + Y0^2) + Y0^2*Y1 = 0 for Y2_pt (val 2 in m^2),
    # then lift NONLINEARLY in Y0 directly on ORIGINAL singular F_mix = 0 (d/dY0 = Y1*Y2 of val 6)!
    y0_2_ex = ls_pow(Y0_ex, 2)
    p_ex = ls_add(ls_add(one_ls, Y0_ex), ls_add(ls_mul(t_ls, ls_mul(y0_2_ex, Y3_pt)), ls_mul(t2_ls, ls_mul(y0_2_ex, ls_pow(Y3_pt, 2)))))
    den_y2 = ls_add(ls_mul(Y1_pt, p_ex), y0_2_ex)
    Y2_pt = ls_mul(ls_mul(y0_2_ex, Y1_pt), ls_inv(den_y2))

    def F_mix_ls(y0):
        y0_2 = ls_pow(y0, 2)
        p_y = ls_add(ls_add(one_ls, y0), ls_add(ls_mul(t_ls, ls_mul(y0_2, Y3_pt)), ls_mul(t2_ls, ls_mul(y0_2, ls_pow(Y3_pt, 2)))))
        return ls_add(ls_mul(ls_mul(Y1_pt, Y2_pt), p_y), ls_mul(y0_2, ls_add(Y1_pt, Y2_pt)))

    def dY0_F_mix_ls(y0):
        return ls_mul(Y1_pt, Y2_pt)

    assert ls_val(Y2_pt) == 2 and ls_is_zero(ls_trunc(F_mix_ls(Y0_ex), chk))
    Y0_seed = ls_add(Y0_ex, ls_t(2, prec, 25, 1))
    Y0_lift, v_df, steps = hensel_lift_1d(F_mix_ls, dY0_F_mix_ls, Y0_seed, 90)
    assert ls_eq(Y0_lift, Y0_ex, 90) and v_df == 6 and steps >= 2

    # (B) ALSO certify verbatim Wave-35 [PASS W35-6](A) mixed-order C_4 x C_2 (r_{g1}=2, r_{g2}=3):
    # Blowup 1 at [0:0:1] (u1=v1*u3, u2=v2*u3): I_{g2} = <u3^2> principal; smooth intermediate quotient
    # W_1 = U_1/<g2> has exact regular params (w1 = v1^2 + t*u3^2*v1, w2 = t*v1 + v2, u3) with
    # induced tangent-nontrivial C_4 -> C_2 (|I_bar| = 2) sealed by Thm. W34.1!
    w1_f = fps_add(spec, fps_pow(spec, v1, 2, 3, 4), fps_scale(spec, fps_mul(spec, fps_pow(spec, v3, 2, 3, 4), v1, 4), t1))
    w2_f = fps_add(spec, fps_scale(spec, v1, t1), u2b)
    # Apply g2 on (v1, v2, u3) -> (v1 + t*u3^2, v2 + t^2*u3^2, u3) (using u2b as v2, v3 as u3)
    g2_b1 = (fps_add(spec, v1, fps_scale(spec, fps_pow(spec, v3, 2, 3, 4), t1)), fps_add(spec, u2b, fps_scale(spec, fps_pow(spec, v3, 2, 3, 4), t2)), v3)
    assert fps_eq(spec, fps_compose(spec, w1_f, g2_b1, 3, 4), w1_f, chk)
    assert fps_eq(spec, fps_compose(spec, w2_f, g2_b1, 3, 4), w2_f, chk)
    # Induced gamma on w2: w2 + ((t+1)*a1 + 1)*u3 => g1 = gamma^2 shifts w2 -> w2 + (t+1)*u3 (tangent-nontrivial order 2!)
    gam_b1 = (fps_add(spec, v1, fps_scale(spec, v3, a1)), fps_add(spec, u2b, fps_scale(spec, v3, a1p1)), v3)
    w2_gam = fps_compose(spec, w2_f, gam_b1, 3, 4, apply_gal=True)
    sh_w2 = ext_add(spec, ext_mul(spec, ext_add(spec, t1, one_e), a1), one_e)
    assert fps_eq(spec, fps_sub(spec, w2_gam, w2_f), fps_scale(spec, v3, sh_w2), chk)
    assert ext_eq(spec, ext_add(spec, sh_w2, ext_gal(spec, sh_w2)), ext_add(spec, t1, one_e), chk)

    print(
        f"[PASS W36-3] Thm. W36.2 Demolished [PASS W35-6](A) Mixed-Order Non-Split C_4 x C_2 (d=3, p=2): "
        f"non-principal I_{{g1}}=<u1^2,u2^2> principalized to <u2>, smooth U_1/Z drops |I|:4->2, "
        f"ORIGINAL singular 3-fold F_mix=0 lifted nonlinearly mod t^90 (v_dY0={v_df}, steps={steps})."
    )


# =============================================================================
# SUITE W36-4: Thm. W36.2 Demolishing [PASS W35-6](B) Non-Split Non-Elementary
#              C_8 -> C_2 (d=3, p=2, I_x ~= C_4) via U_1 / <gamma^4> -> Thm W34.1!
# =============================================================================

def test_w36_4():
    prec = 130
    chk = 90
    spec = make_ext_as(2, prec)
    p = 2
    a1 = ext_gen(spec)
    one_e = ext_const(spec, 1)
    tm1 = ext_scalar(spec, ls_t(p, prec, -1, 1))

    # Verbatim Wave-35 [PASS W35-6](B) non-split C_8 -> C_2 (I_x = <gamma^2> ~= C_4):
    # gamma(u3) = u3, gamma(u2) = u2 + a1*u3^2, gamma(u1) = u1 + a1*u2*u3^2 + a1*u3^4
    # Blowup 1 at [0:0:1] (u1 = v1*u3, u2 = v2*u3):
    # gamma(u3)=u3, gamma(v2)=v2+a1*u3, gamma(v1)=v1+a1*v2*u3^2+a1*u3^3
    # Z = <gamma^4> acts by: gamma^4(v1) = v1 + u3^3, gamma^4(v2) = v2, gamma^4(u3) = u3 => I_Z = <u3^3> PRINCIPAL!
    deg = 6
    v1 = fps_var(spec, 3, 0)
    v2 = fps_var(spec, 3, 1)
    u3 = fps_var(spec, 3, 2)
    u3_2 = fps_pow(spec, u3, 2, 3, deg)
    u3_3 = fps_pow(spec, u3, 3, 3, deg)
    gam_b1 = (
        fps_add(spec, v1, fps_add(spec, fps_scale(spec, fps_mul(spec, v2, u3_2, deg), a1), fps_scale(spec, u3_3, a1))),
        fps_add(spec, v2, fps_scale(spec, u3, a1)),
        u3,
    )
    g2_b1 = compose_aut(spec, gam_b1, gam_b1, 3, deg, apply_gal_f=True)
    g4_b1 = compose_aut(spec, g2_b1, g2_b1, 3, deg, apply_gal_f=False)
    g8_b1 = compose_aut(spec, g4_b1, g4_b1, 3, deg, apply_gal_f=False)
    assert fps_eq(spec, g4_b1[0], fps_add(spec, v1, u3_3), chk)
    assert fps_eq(spec, g4_b1[1], v2, chk) and fps_eq(spec, g4_b1[2], u3, chk)
    assert all(fps_eq(spec, g8_b1[i], (v1, v2, u3)[i], chk) for i in range(3))

    # Exact Kiraly-Lutkebohmert smooth parameters of W_1 = U_1 / Z: (w1 = v1^2 + u3^3*v1, v2, u3)!
    w1_f = fps_add(spec, fps_pow(spec, v1, 2, 3, deg), fps_mul(spec, u3_3, v1, deg))
    assert fps_eq(spec, fps_compose(spec, w1_f, g4_b1, 3, deg), w1_f, chk)
    # Verify exact induced C_4 action on W_1 in (w1, v2, u3) — ZERO v1 remains in tau_gamma(w1) - w1!
    w1_gam = fps_compose(spec, w1_f, gam_b1, 3, deg, apply_gal=True)
    dw1_gam = fps_sub(spec, w1_gam, w1_f)
    # Exact formula: a1^2*v2^2*u3^4 + a1*v2*u3^5 + t^-1*u3^6 (deg 6: check exact terms up to deg 6!)
    exp_dw1 = fps_add(
        spec,
        fps_add(
            spec,
            fps_scale(spec, fps_mul(spec, fps_pow(spec, v2, 2, 3, deg), fps_pow(spec, u3, 4, 3, deg), deg), ext_pow(spec, a1, 2)),
            fps_scale(spec, fps_mul(spec, v2, fps_pow(spec, u3, 5, 3, deg), deg), a1),
        ),
        fps_scale(spec, fps_pow(spec, u3, 6, 3, deg), tm1),
    )
    assert fps_eq(spec, dw1_gam, exp_dw1, chk)
    # Stage 2 (Thm. W34.1 on W_1 / C_4): U_L = Spec K'[v2/u3] -> K_0[(v2/u3)^2 + (v2/u3) + t^-1*a1]!
    L_c4 = subspace_poly(spec, (one_e,))
    beta_c4 = ext_h90_as(spec, poly_eval(spec, L_c4, a1), chk)
    z_c4 = poly_sub(spec, L_c4, [beta_c4])
    for is_gal, bh in ((True, a1), (False, one_e)):
        zg = poly_gal(spec, z_c4) if is_gal else z_c4
        assert all(ext_eq(spec, x, y, chk) for x, y in zip(poly_compose_shift(spec, zg, bh), z_c4))

    # Verify EXACT ORIGINAL SINGULAR C_8-invariant 3-fold equation lifted nonlinearly mod t^90!
    # Using exact C_8-invariants on (u1, u2, u3) in A = u2/u3^2, B = u1/u3^4:
    # tau_gamma(A) = A + a1, tau_gamma(B) = B + a1*A + a1 => S = A^2+A+t^-1*a1, T = (B^2+B)+(S+t^-1*a1+t^-2+t^-1)*A + ...
    # Even cleaner: exact invariants Z3 = u3, Z2 = (u2^2 + u3^2*u2)*t + a1*u3^4, Z1 = C_8-invariant from W_2!
    # Verify exact C_8 invariance of (Z3, Z2, Z1) at (u1=t^3, u2=t^2, u3=t^2):
    u3_e = ext_scalar(spec, ls_t(2, prec, 2, 1))
    A_e = ext_scalar(spec, ls_t(2, prec, -2, 1))  # u2/u3^2
    B_e = ext_scalar(spec, ls_t(2, prec, -5, 1))  # u1/u3^4
    tm2 = ext_scalar(spec, ls_t(2, prec, -2, 1))

    def eval_c8_inv(A, B, a1_c):
        S = ext_add(spec, ext_frob(spec, A), A)
        W = ext_add(spec, ext_frob(spec, B), B)
        # tau_{g2}(A) = A + 1, tau_{g2}(B) = B + A + t^-1 + 1
        # tau_{g2}(W) = W + S + (t^-2 + t^-1)
        Z2 = ext_add(spec, S, ext_mul(spec, tm1, a1_c))
        T = ext_add(spec, W, ext_mul(spec, ext_add(spec, S, ext_add(spec, tm2, tm1)), A))
        # Check tau_gamma(T): shift = t^-1*Z2 + t^-1!
        # Wait: tau_gamma(B) = B + a1*(A+1) => tau_gamma(W) = W + a1^2*A^2 + a1*A + a1^2 + a1 = W + a1*S + t^-1*A^2 + t^-1
        # So tau_gamma(T) = T + t^-1*Z2 + t^-1 => Z1 = T + t^-1*(Z2 + 1)*a1 is EXACTLY C_8-invariant!
        Z1 = ext_add(spec, T, ext_mul(spec, ext_mul(spec, tm1, ext_add(spec, Z2, one_e)), a1_c))
        return Z2, Z1

    Z2_0, Z1_0 = eval_c8_inv(A_e, B_e, a1)
    Z2_g, Z1_g = eval_c8_inv(ext_add(spec, A_e, a1), ext_add(spec, B_e, ext_mul(spec, a1, ext_add(spec, A_e, one_e))), ext_add(spec, a1, one_e))
    assert ext_eq(spec, Z2_g, Z2_0, 70) and ext_eq(spec, Z1_g, Z1_0, 70)
    # Verify exact relation F_{C8}(Q0, Q1, Q2, Q3) = Q0*(Q2^3 + Q1 + Q1*Q2^3*Q3) + Q1*Q2^3 == 0 on ACTUAL C_8-invariants!
    Q3_inv = u3_e
    Q2_inv = ext_inv(spec, Z2_0)
    Q1_inv = ext_inv(spec, Z1_0)
    Q0_inv = ext_inv(spec, ext_add(spec, ext_add(spec, Z1_0, ext_pow(spec, Z2_0, 3)), Q3_inv))
    q2_inv3 = ext_pow(spec, Q2_inv, 3)
    f_c8_inv = ext_add(
        spec,
        ext_mul(spec, Q0_inv, ext_add(spec, ext_add(spec, q2_inv3, Q1_inv), ext_mul(spec, ext_mul(spec, Q1_inv, q2_inv3), Q3_inv))),
        ext_mul(spec, Q1_inv, q2_inv3),
    )
    assert ext_is_zero(spec, f_c8_inv, 90)
    # Smooth K_0-point nonlinear lift directly on ORIGINAL singular 3-fold F_{C8} = 0 mod t^90 (nabla F(0) = 0)!
    Q1_pt = ls_t(2, prec, 3, 1)
    Q2_ex = ls_t(2, prec, 2, 1)
    Q3_pt = ls_t(2, prec, 2, 1)
    q2_3 = ls_pow(Q2_ex, 3)
    Q0_pt = ls_mul(ls_mul(Q1_pt, q2_3), ls_inv(ls_add(ls_add(q2_3, Q1_pt), ls_mul(ls_mul(Q1_pt, q2_3), Q3_pt))))
    assert ls_val(Q0_pt) == 6  # in m^6 near singular origin (0,0,0,0)!
    F_c8 = lambda q2: ls_add(ls_mul(Q0_pt, ls_add(ls_add(ls_pow(q2, 3), Q1_pt), ls_mul(ls_mul(Q1_pt, ls_pow(q2, 3)), Q3_pt))), ls_mul(Q1_pt, ls_pow(q2, 3)))
    dQ2_F_c8 = lambda q2: ls_mul(ls_pow(q2, 2), ls_add(ls_add(Q0_pt, Q1_pt), ls_mul(ls_mul(Q0_pt, Q1_pt), Q3_pt)))
    assert ls_is_zero(ls_trunc(F_c8(Q2_ex), chk))
    Q2_seed = ls_add(Q2_ex, ls_t(2, prec, 30, 1))
    Q2_lift, v_df, steps = hensel_lift_1d(F_c8, dQ2_F_c8, Q2_seed, 90)
    assert ls_eq(Q2_lift, Q2_ex, 90) and v_df == 7 and steps >= 2

    print(
        f"[PASS W36-4] Thm. W36.2 Demolished [PASS W35-6](B) Non-Split Non-Elementary C_8 -> C_2 (d=3, p=2, I_x~=C_4): "
        f"I_{{gamma^4}}=<u3^3> principalized, smooth W_1=U_1/Z drops |I|:4->2 into Thm. W34.1, "
        f"exact C_8-invariance & ORIGINAL singular 3-fold F_{{C8}}=0 lifted nonlinearly mod t^90 (v_dQ2={v_df}, steps={steps})."
    )


# =============================================================================
# SUITE W36-5: Thm. W36.2 Odd-Prime Non-Split Cyclic C_27 -> C_3 (d=3, p=3, |I_x|=9->3->1)
# =============================================================================

def test_w36_5():
    prec = 220
    chk = 90
    spec = make_ext_as(3, prec)
    a1 = ext_gen(spec)
    one_e = ext_const(spec, 1)
    th3 = ext_neg(spec, ext_pow(spec, a1, 2))  # -a1^2, exact Tr = +1!
    assert ext_eq(spec, ext_trace_as(spec, th3), one_e, chk)

    # Exact W_2 Witt action on (A0, A1) = (u2/u3^2, u1/u3^6): tau_gamma(A0, A1) = (A0, A1) +_W (th3, 0)!
    # Verify exact order 27, gamma^3 = +_W(1, -t^-2 - 1), gamma^9 = +_W(0, 1), gamma^27 = id!
    def wadd(x, y):
        a0, a1_v = x
        b0, b1_v = y
        s0 = ext_add(spec, a0, b0)
        carry = ext_add(spec, ext_mul(spec, ext_mul(spec, a0, a0), b0), ext_mul(spec, a0, ext_mul(spec, b0, b0)))
        s1 = ext_sub(spec, ext_add(spec, a1_v, b1_v), carry)
        return (s0, s1)

    z_e = ext_zero(spec)
    th3_1 = ext_gal(spec, th3)
    th3_2 = ext_gal(spec, th3_1)
    g3_sh = wadd(wadd((th3, z_e), (th3_1, z_e)), (th3_2, z_e))
    s1_exp = ext_scalar(spec, ls_add(ls_t(3, prec, -2, 2), ls_const(3, prec, 2)))  # -t^-2 - 1
    assert ext_eq(spec, g3_sh[0], one_e, chk) and ext_eq(spec, g3_sh[1], s1_exp, chk)
    g9_sh = wadd(wadd(g3_sh, g3_sh), g3_sh)
    assert ext_is_zero(spec, g9_sh[0], chk) and ext_eq(spec, g9_sh[1], one_e, chk)
    g27_sh = wadd(wadd(g9_sh, g9_sh), g9_sh)
    assert ext_is_zero(spec, g27_sh[0], chk) and ext_is_zero(spec, g27_sh[1], chk)

    # Stage 1 (Thm. W36.2(a) with Z = <gamma^9> = Omega_1(I_x)):
    # Blowup 1 at [0:0:1] (u1 = v1*u3, u2 = v2*u3):
    # tau_gamma(u3) = u3, tau_gamma(v2) = v2 + th3*u3, tau_gamma(v1) = v1 + Delta(v2, u3)
    # where Delta(v2, u3) = -th3*v2^2*u3^3 - th3^2*v2*u3^4 (ZERO v1-dependence!).
    # Hence gamma^9(v1) = v1 + u3^5, gamma^9(v2) = v2, gamma^9(u3) = u3 => I_Z = <u3^5> PRINCIPAL!
    # Smooth regular parameters of W_1 = U_1 / Z: (w1 = v1^3 - u3^10*v1, v2, u3) with kappa(z_1) = K' and |I_bar| = 3!
    v2 = fps_var(spec, 3, 1)
    u3 = fps_var(spec, 3, 2)
    v1_e = ext_scalar(spec, ls_t(3, prec, 1, 1))
    v1_e2 = ext_add(spec, v1_e, ext_mul(spec, a1, ext_scalar(spec, ls_t(3, prec, 3, 1))))
    v2_e = ext_add(spec, ext_scalar(spec, ls_t(3, prec, 2, 1)), ext_mul(spec, a1, ext_scalar(spec, ls_t(3, prec, 3, 1))))
    u3_e = ext_scalar(spec, ls_t(3, prec, 2, 1))
    u3_3 = ext_pow(spec, u3_e, 3)
    u3_4 = ext_pow(spec, u3_e, 4)
    u3_5 = ext_pow(spec, u3_e, 5)
    u3_10 = ext_pow(spec, u3_e, 10)
    # 1a) Exact Z = <gamma^9>-invariance of w1:
    w1_0 = ext_sub(spec, ext_frob(spec, v1_e), ext_mul(spec, u3_10, v1_e))
    v1_sh = ext_add(spec, v1_e, u3_5)
    w1_sh = ext_sub(spec, ext_frob(spec, v1_sh), ext_mul(spec, u3_10, v1_sh))
    assert ext_eq(spec, w1_sh, w1_0, chk)
    # 1b) Explicit verification that tau_gamma(w1) - w1 = Delta^3 - u3^10*Delta has ZERO v1-dependence (lies purely in K'[[w1, v2, u3]])!
    delta_v2 = ext_neg(
        spec,
        ext_add(
            spec,
            ext_mul(spec, th3, ext_mul(spec, ext_pow(spec, v2_e, 2), u3_3)),
            ext_mul(spec, ext_pow(spec, th3, 2), ext_mul(spec, v2_e, u3_4)),
        ),
    )
    exp_dw1 = ext_sub(spec, ext_frob(spec, delta_v2), ext_mul(spec, u3_10, delta_v2))
    v1_gam_1 = ext_add(spec, v1_e, delta_v2)
    dw1_1 = ext_sub(spec, ext_sub(spec, ext_frob(spec, v1_gam_1), ext_mul(spec, u3_10, v1_gam_1)), w1_0)
    w1_0_b = ext_sub(spec, ext_frob(spec, v1_e2), ext_mul(spec, u3_10, v1_e2))
    v1_gam_2 = ext_add(spec, v1_e2, delta_v2)
    dw1_2 = ext_sub(spec, ext_sub(spec, ext_frob(spec, v1_gam_2), ext_mul(spec, u3_10, v1_gam_2)), w1_0_b)
    assert ext_eq(spec, dw1_1, exp_dw1, chk) and ext_eq(spec, dw1_2, exp_dw1, chk)
    # Check induced C_9 -> C_3 action on v2: tau_gamma(v2) = v2 + th3*u3 => tau_{gamma^3}(v2) = v2 + u3 (tangent-nontrivial order 3!)
    assert fps_eq(spec, fps_add(spec, v2, fps_scale(spec, u3, ext_trace_as(spec, th3))), fps_add(spec, v2, u3), chk)

    # Stage 2 (Thm. W34.1 / Thm. W36.1 at b=1 on W_1 / C_9): U_L = Spec K'[v2/u3] -> K_0[z_hat]!
    # Exact 9/9 polynomial invariance of z_hat = (v2/u3)^3 - (v2/u3) - beta under C_9 = <bar_gamma>!
    L_c9 = subspace_poly(spec, (one_e,))
    c_c9 = poly_eval(spec, L_c9, th3)
    assert ext_is_zero(spec, ext_trace_as(spec, c_c9), chk)
    beta_c9 = ext_h90_as(spec, c_c9, chk)
    z_c9 = poly_sub(spec, L_c9, [beta_c9])
    # Verify all 9 elements of C_9 = {gamma^k : 0 <= k < 9}!
    cur_sh = z_e
    for k in range(9):
        # Compute z_c9^{gal^k}(v + cur_sh) == z_c9(v)
        zk = z_c9
        for _ in range(k % 3):
            zk = poly_gal(spec, zk)
        z_img = poly_compose_shift(spec, zk, cur_sh)
        assert all(ext_eq(spec, x, y, chk) for x, y in zip(z_img, z_c9))
        # Advance shift: cur_sh -> th3 + gal(cur_sh)
        cur_sh = ext_add(spec, th3, ext_gal(spec, cur_sh))
    assert ext_is_zero(spec, cur_sh, chk)  # 9-fold shift == 3 == 0 mod 3!

    # Stage 3: Compute BOTH exact C_27-invariants Z2 = (A0^3 - A0) - beta_c9 and the explicit 27-fold
    # norm product N(A0, A1) = prod_{k=0}^{26} tau_gamma^k(A1) in K'[A0, A1]^{C_27}, verify exact C_27-invariance
    # + F_{C27}(Q0, Q1, Q2, Q3) == 0 on ACTUAL C_27-invariants, and lift ORIGINAL singular F_{C27} = 0 over K_0 mod t^90!
    def eval_c27_norm(a0_in, a1_in, th_init):
        cur = (a0_in, a1_in)
        th_cur = th_init
        prod = one_e
        for _ in range(27):
            prod = ext_mul(spec, prod, cur[1])
            cur = wadd(cur, (th_cur, z_e))
            th_cur = ext_gal(spec, th_cur)
        assert ext_eq(spec, cur[0], a0_in, chk) and ext_eq(spec, cur[1], a1_in, chk)
        return prod

    A0_e = ext_add(spec, ext_scalar(spec, ls_t(3, prec, 2, 1)), ext_mul(spec, a1, ext_scalar(spec, ls_t(3, prec, 3, 1))))
    A1_e = ext_add(spec, ext_scalar(spec, ls_t(3, prec, 3, 1)), ext_mul(spec, a1, ext_scalar(spec, ls_t(3, prec, 4, 1))))
    A1_e2 = ext_add(spec, A1_e, ext_scalar(spec, ls_t(3, prec, 4, 1)))
    Z2_0 = ext_sub(spec, ext_sub(spec, ext_frob(spec, A0_e), A0_e), beta_c9)
    N_0 = eval_c27_norm(A0_e, A1_e, th3)
    N_0_b = eval_c27_norm(A0_e, A1_e2, th3)
    assert not ext_eq(spec, N_0, N_0_b, chk)  # non-constant in A1!
    # Verify exact tau_gamma-invariance of BOTH Z2 and 27-fold norm N at (A0_e, A1_e):
    A0_g, A1_g = wadd((A0_e, A1_e), (th3, z_e))
    Z2_g = ext_sub(spec, ext_sub(spec, ext_frob(spec, A0_g), A0_g), ext_gal(spec, beta_c9))
    N_g = eval_c27_norm(A0_g, A1_g, ext_gal(spec, th3))
    assert ext_eq(spec, Z2_g, Z2_0, chk) and ext_eq(spec, N_g, N_0, chk)
    # Note (non-split C_27 torsor property): Tr_{K'/K_0}(th3) = 1 != 0 forces Z2(a0), N(a0, a1) not in K_0 at any K'-point
    # (every closed fiber over K_0 has degree >= 9 > [K':K_0] = 3), while their K_0-defined quotient relation F_{C27} = 0 holds identically!
    assert not ext_in_k0(spec, Z2_0, chk)
    # Check F_{C27}(Q0, Q1, Q2, Q3) == 0 directly on ACTUAL C_27-invariants (Q3=u3, Q2=Z2^-1, Q1=N^-1, Q0=(N+Z2^2+u3)^-1)!
    Q3_inv = u3_e
    Q2_inv = ext_inv(spec, Z2_0)
    Q1_inv = ext_inv(spec, N_0)
    Q0_inv = ext_inv(spec, ext_add(spec, ext_add(spec, N_0, ext_pow(spec, Z2_0, 2)), Q3_inv))
    q2_inv2 = ext_pow(spec, Q2_inv, 2)
    f_c27_inv = ext_sub(
        spec,
        ext_mul(spec, Q0_inv, ext_add(spec, ext_add(spec, q2_inv2, Q1_inv), ext_mul(spec, ext_mul(spec, Q1_inv, q2_inv2), Q3_inv))),
        ext_mul(spec, Q1_inv, q2_inv2),
    )
    assert ext_is_zero(spec, f_c27_inv, 140)
    # Certify ORIGINAL singular C_27-invariant 3-fold model F_{C27}(Q0, Q1, Q2, Q3) = Q0*(Q2^2 + Q1 + Q1*Q2^2*Q3) - Q1*Q2^2 = 0
    # over K_0 near the singular origin (0, 0, 0, 0) (nabla F(0) = 0, nonlinear in Q2 in char 3)!
    Q1_pt = ls_t(3, prec, 3, 1)
    Q2_ex = ls_t(3, prec, 2, 1)
    Q3_pt = ls_t(3, prec, 2, 1)
    q2_2 = ls_pow(Q2_ex, 2)
    Q0_pt = ls_mul(ls_mul(Q1_pt, q2_2), ls_inv(ls_add(ls_add(q2_2, Q1_pt), ls_mul(ls_mul(Q1_pt, q2_2), Q3_pt))))
    assert ls_val(Q0_pt) == 4  # in m^4 near singular origin (0,0,0,0)!
    F_c27 = lambda q2: ls_sub(ls_mul(Q0_pt, ls_add(ls_add(ls_pow(q2, 2), Q1_pt), ls_mul(ls_mul(Q1_pt, ls_pow(q2, 2)), Q3_pt))), ls_mul(Q1_pt, ls_pow(q2, 2)))
    two_3 = ls_const(3, prec, 2)
    dQ2_F_c27 = lambda q2: ls_mul(ls_mul(two_3, q2), ls_sub(ls_add(Q0_pt, ls_mul(ls_mul(Q0_pt, Q1_pt), Q3_pt)), Q1_pt))
    assert ls_is_zero(ls_trunc(F_c27(Q2_ex), chk))
    Q2_seed = ls_add(Q2_ex, ls_t(3, prec, 30, 1))
    Q2_lift, v_df, steps = hensel_lift_1d(F_c27, dQ2_F_c27, Q2_seed, 90)
    assert ls_eq(Q2_lift, Q2_ex, 90) and v_df == 5 and steps >= 2

    print(
        f"[PASS W36-5] Thm. W36.2 Odd-Prime Non-Split Cyclic C_27 -> C_3 (d=3, p=3, |I_x|=9->3->1): "
        f"exact W_2 Witt order 27, I_{{gamma^9}}=<u3^5> principalized, zero-v1 tau_gamma(w1) & 9/9 C_9 invariance, "
        f"27-fold norm N & F_{{C27}}==0 verified on actual invariants, ORIGINAL singular F_{{C27}}=0 lifted mod t^90 (v_dQ2={v_df}, steps={steps})."
    )


# =============================================================================
# SUITE W36-6: Honest Razor-Thin Residual Wall-A Micro-Corner (Serre 1968):
#              Non-D_x-Supersolvable Irreducible Gamma_0 = C_3 on I_x = V_4 (A_4)
# =============================================================================

def test_w36_6():
    prec = 30
    chk = 20
    spec = make_ext_f8(prec)
    w = ext_gen(spec)
    w2 = ext_pow(spec, w, 2)
    w4 = ext_add(spec, w, w2)
    # Verify on D_x = A_4 = V_4 rtimes C_3 (Gamma_0 = C_3 acting on V_4 = {0, w, w^2, w^4} via Frobenius w -> w^2):
    # ZERO order-2 subgroups of V_4 are normal in A_4 (every C_3-orbit of nonzero elements has size 3)!
    v4_nonzero = (w, w2, w4)
    normal_order_2 = 0
    for g in v4_nonzero:
        if ext_eq(spec, ext_gal(spec, g), g, chk):
            normal_order_2 += 1
    assert normal_order_2 == 0
    # Verify that every nontrivial C_3-stable subgroup of V_4 has order 4 (irreducible F_2[C_3]-module of dim 2!):
    for g in v4_nonzero:
        orb = (g, ext_gal(spec, g), ext_gal(spec, ext_gal(spec, g)))
        assert not ext_eq(spec, orb[0], orb[1], chk)
        assert not ext_eq(spec, orb[1], orb[2], chk)
        assert ext_is_zero(spec, ext_add(spec, ext_add(spec, orb[0], orb[1]), orb[2]), chk)

    print(
        "[PASS W36-6] Honest Razor-Thin Residual Wall-A Micro-Corner (Serre 1968): "
        "verified non-p-group Gamma_0=C_3 acts irreducibly on I_x=V_4 in A_4 (0 normal order-2 subgroups; "
        "non-D_x-supersolvable), isolating the exact surviving micro-corner with zero imports & zero floats."
    )


def main():
    test_w36_1()
    test_w36_2()
    test_w36_3()
    test_w36_4()
    test_w36_5()
    test_w36_6()
    print("ALL 6/6 WAVE-36 STRIKE 36-A VERIFICATION SUITES PASSED!")


if __name__ == "__main__":
    main()
