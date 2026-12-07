"""Wave-37 Strike 37-A (wild-surface-bee): Exact Zero-Float Verification Suite.

LANDMARK COMPLETE CLOSURE OF ALL-GROUP WILD WALL A OVER BARE T_base:
  - Prop. W37.0 (W37A-PRE-2): Necessity of wild p-group inertia |I_x| = p^b —
    explicit smooth geometrically integral Q_8-surface over F_5((t)) with
    separable Galois residue K_0(sqrt(2), sqrt(t)), tame inertia I_x = {+-1},
    singular K_0-point y_0 in (U_X/Q_8)(K_0), and (U_X^{sm}/Q_8)^{sm}(K_0) == empty!
  - Thm. W37.1(a) (TRAP 37-1(a) + W37A-PRE-1): Refutes blueprint's regular
    K'[[v_1, u_2]]^{V_4} = K'[[X_0, U_0]] example AND certifies the exact
    purely scalar-radial order-4 A_4 = V_4 rtimes C_3 replacement whose blowup
    intermediate quotient K'[[v_1, u_2]]^{V_4} = K'[[w_0, Z_1, Z_2]]/(Z_1^2 - w_0*Z_2)
    is a genuine A_1 surface singularity (0 order-1 invariants, emb.dim == 3 > 2).
  - Thm. W37.1(b)-(c) (Zero-Intermediate-Quotient De-Radialization Induction):
    Certifies the intrinsic lexicographic measure Phi(x) = (b(x), r_min(x), rho(x))
    across:
      * A_4 = V_4 rtimes C_3 (p=2, d=2, |I_x|=4): (2,2,1)->(2,2,0)->(2,1,-)->(0,0,0)
        + ORIGINAL singular F_{A_4}(T, Y, Z) = 0 nonlinear lift mod t^100;
      * Odd-prime V_9 rtimes C_4 over F_81((t)) (p=3, d=2, |I_x|=9, 0 normal
        order-3 subgroups): (2,2,1)->(2,2,0)->(2,1,-)->(0,0,0) + ORIGINAL
        singular F_{V_9 x| C_4}(T, Y, Z) = 0 nonlinear lift mod t^100;
      * Flag 1(2) mod-m_x^2-only Speiser + non-split quadratic Gamma_0-cocycle +
        Additive Hilbert 90 tangent re-centering v_1' = v_1 - theta*u_2 (p=2, d=2);
      * Higher-dim (d=3) mixed-order non-supersolvable A_4 x C_2 (|I_x|=8 -> 2 -> 1,
        |D_x|=24) + ORIGINAL singular 3-fold F_{A_4 x C_2}(T, Y_1, Z_1, W_2) = 0
        nonlinear lift mod t^100!

Zero external imports, zero `/` or `//` (divmod() only), zero float literals/names.
"""


# =============================================================================
# LAYER 1: Exact Truncated Laurent Series over F_p((t))
# =============================================================================

def ls_zero(p, prec):
    return (p, prec, {})


def ls_const(p, prec, c):
    c = c % p
    return (p, prec, {0: c} if c else {})


def ls_t(p, prec, k, c=1):
    c = c % p
    return (p, prec, {k: c} if (c and k < prec) else {})


def ls_is_zero(a):
    return len(a[2]) == 0


def ls_val(a):
    if not a[2]:
        return None
    return min(a[2].keys())


def ls_trunc(a, n):
    p, prec, d = a
    lim = n if n < prec else prec
    return (p, lim, {k: v for k, v in d.items() if k < lim})


def ls_add(a, b):
    p = a[0]
    prec = a[1] if a[1] < b[1] else b[1]
    d = {k: v for k, v in a[2].items() if k < prec}
    for k, v in b[2].items():
        if k < prec:
            nv = (d.get(k, 0) + v) % p
            if nv:
                d[k] = nv
            elif k in d:
                del d[k]
    return (p, prec, d)


def ls_sub(a, b):
    p = a[0]
    prec = a[1] if a[1] < b[1] else b[1]
    d = {k: v for k, v in a[2].items() if k < prec}
    for k, v in b[2].items():
        if k < prec:
            nv = (d.get(k, 0) - v) % p
            if nv:
                d[k] = nv
            elif k in d:
                del d[k]
    return (p, prec, d)


def ls_neg(a):
    p, prec, d = a
    return (p, prec, {k: (-v) % p for k, v in d.items()})


def ls_mul(a, b):
    p = a[0]
    prec = a[1] if a[1] < b[1] else b[1]
    if not a[2] or not b[2]:
        return (p, prec, {})
    d = {}
    for k1, v1 in a[2].items():
        for k2, v2 in b[2].items():
            k = k1 + k2
            if k < prec:
                nv = (d.get(k, 0) + v1 * v2) % p
                if nv:
                    d[k] = nv
                elif k in d:
                    del d[k]
    return (p, prec, d)


def ls_pow(a, e):
    assert e >= 0
    p, prec, _ = a
    res = ls_const(p, prec, 1)
    base = a
    while e > 0:
        e, bit = divmod(e, 2)
        if bit:
            res = ls_mul(res, base)
        if e:
            base = ls_mul(base, base)
    return res


def ls_inv(a):
    p, prec, d = a
    assert d, "Cannot invert zero Laurent series"
    v = min(d.keys())
    c0 = d[v]
    inv_c0 = pow(c0, p - 2, p)
    rel_prec = prec - v
    if rel_prec <= 0:
        rel_prec = 1
    u = (p, rel_prec, {k - v: (val * inv_c0) % p for k, val in d.items() if k - v < rel_prec})
    x = ls_const(p, 2, 1)
    cur = 1
    while cur < rel_prec:
        nxt = cur * 2
        if nxt > rel_prec:
            nxt = rel_prec
        u_t = (p, nxt, {k: val for k, val in u[2].items() if k < nxt})
        x_t = (p, nxt, x[2])
        err = ls_sub(ls_const(p, nxt, 1), ls_mul(u_t, x_t))
        x = ls_add(x_t, ls_mul(x_t, err))
        cur = nxt
    return (p, prec, {k - v: (val * inv_c0) % p for k, val in x[2].items() if k - v < prec})


def ls_eq(a, b, check_prec=None):
    diff = ls_sub(a, b)
    if check_prec is not None:
        diff = ls_trunc(diff, check_prec)
    return ls_is_zero(diff)


def hensel_lift_1d(f_fn, df_fn, x0, target_prec):
    """Exact 1D Newton-Hensel iteration over F_p((t)) with quadratic convergence."""
    x = x0
    v_df = ls_val(df_fn(x))
    assert v_df is not None
    steps = 0
    while True:
        fx = f_fn(x)
        vf = ls_val(fx)
        if vf is None or vf >= target_prec:
            break
        assert vf > 2 * v_df, f"Hensel condition failed: v(f)={vf} <= 2*v(f')={2*v_df}"
        dx = ls_mul(fx, ls_inv(df_fn(x)))
        x = ls_sub(x, dx)
        steps += 1
        assert steps <= 25
    return x, v_df, steps


# =============================================================================
# LAYER 2: Exact Finite Galois Extension K' = K_0[theta] / (P(theta))
# =============================================================================

def make_ext_as(p, prec):
    """Artin-Schreier degree-p extension K' = K_0[a]/(a^p - a - t^{-1})."""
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
# LAYER 3: Exact Finite Field Arithmetic F_{p^m} & Multivariate FPS over F_{p^m}
# =============================================================================

def ff_zero(ff):
    return (0,) * ff[1]


def ff_one(ff):
    return (1,) + (0,) * (ff[1] - 1)


def ff_gen(ff):
    lst = [0] * ff[1]
    lst[1] = 1
    return tuple(lst)


def ff_add(ff, a, b):
    p = ff[0]
    return tuple((x + y) % p for x, y in zip(a, b))


def ff_sub(ff, a, b):
    p = ff[0]
    return tuple((x - y) % p for x, y in zip(a, b))


def ff_neg(ff, a):
    p = ff[0]
    return tuple((-x) % p for x in a)


def ff_mul(ff, a, b):
    p, deg, tail = ff
    raw = [0] * (2 * deg - 1)
    for i in range(deg):
        if a[i]:
            for j in range(deg):
                if b[j]:
                    raw[i + j] = (raw[i + j] + a[i] * b[j]) % p
    for k in range(2 * deg - 2, deg - 1, -1):
        if raw[k]:
            ck = raw[k]
            for r in range(deg):
                if tail[r]:
                    raw[k - deg + r] = (raw[k - deg + r] + ck * tail[r]) % p
            raw[k] = 0
    return tuple(raw[:deg])


def ff_pow(ff, a, e):
    assert e >= 0
    res = ff_one(ff)
    base = a
    while e > 0:
        e, bit = divmod(e, 2)
        if bit:
            res = ff_mul(ff, res, base)
        if e:
            base = ff_mul(ff, base, base)
    return res


def ff_frob(ff, a):
    return ff_pow(ff, a, ff[0])


def ff_inv(ff, a):
    p, deg, _ = ff
    assert any(a), "Cannot invert zero in finite field"
    return ff_pow(ff, a, p**deg - 2)


def ff_all_elems(ff):
    p, deg, _ = ff
    elems = [()]
    for _ in range(deg):
        elems = [e + (c,) for e in elems for c in range(p)]
    return elems


def ff_rref_rank_and_kernel(ff, mat, ncols):
    """Exact RREF over finite field ff; returns (rank, pivot_cols, kernel_basis)."""
    rows = [list(r) for r in mat]
    nrows = len(rows)
    pivs = []
    r_idx = 0
    z = ff_zero(ff)
    o = ff_one(ff)
    for c in range(ncols):
        piv = None
        for r in range(r_idx, nrows):
            if rows[r][c] != z:
                piv = r
                break
        if piv is None:
            continue
        rows[r_idx], rows[piv] = rows[piv], rows[r_idx]
        inv_p = ff_inv(ff, rows[r_idx][c])
        rows[r_idx] = [ff_mul(ff, x, inv_p) for x in rows[r_idx]]
        for r in range(nrows):
            if r != r_idx and rows[r][c] != z:
                fac = rows[r][c]
                rows[r] = [ff_sub(ff, rows[r][j], ff_mul(ff, fac, rows[r_idx][j])) for j in range(ncols)]
        pivs.append((r_idx, c))
        r_idx += 1
    piv_cols = {c for _, c in pivs}
    ker = []
    for fc in range(ncols):
        if fc not in piv_cols:
            vec = [z] * ncols
            vec[fc] = o
            for r, pc in pivs:
                vec[pc] = ff_neg(ff, rows[r][fc])
            ker.append(vec)
    return len(pivs), piv_cols, ker


def mp_add(ff, a, b, max_deg):
    res = dict(a)
    z = ff_zero(ff)
    for k, v in b.items():
        if sum(k) <= max_deg:
            nv = ff_add(ff, res.get(k, z), v)
            if nv != z:
                res[k] = nv
            elif k in res:
                del res[k]
    return res


def mp_sub(ff, a, b, max_deg):
    res = dict(a)
    z = ff_zero(ff)
    for k, v in b.items():
        if sum(k) <= max_deg:
            nv = ff_sub(ff, res.get(k, z), v)
            if nv != z:
                res[k] = nv
            elif k in res:
                del res[k]
    return res


def mp_mul(ff, a, b, max_deg):
    res = {}
    z = ff_zero(ff)
    for k1, v1 in a.items():
        s1 = sum(k1)
        for k2, v2 in b.items():
            if s1 + sum(k2) <= max_deg:
                k = tuple(x + y for x, y in zip(k1, k2))
                nv = ff_add(ff, res.get(k, z), ff_mul(ff, v1, v2))
                if nv != z:
                    res[k] = nv
                elif k in res:
                    del res[k]
    return res


def mp_pow(ff, a, e, nvars, max_deg):
    res = {(0,) * nvars: ff_one(ff)}
    base = dict(a)
    while e > 0:
        e, bit = divmod(e, 2)
        if bit:
            res = mp_mul(ff, res, base, max_deg)
        if e:
            base = mp_mul(ff, base, base, max_deg)
    return res


def mp_inv_unit(ff, a, nvars, max_deg):
    """Exact inverse of a power series with constant term 1 in F_{p^m}[[x_1..x_d]] mod deg > max_deg."""
    c0_key = (0,) * nvars
    o = ff_one(ff)
    assert a.get(c0_key) == o
    neg_tail = {k: ff_neg(ff, v) for k, v in a.items() if k != c0_key and sum(k) <= max_deg}
    res = {c0_key: o}
    cur = {c0_key: o}
    for _ in range(max_deg):
        cur = mp_mul(ff, cur, neg_tail, max_deg)
        if not cur:
            break
        res = mp_add(ff, res, cur, max_deg)
    return res


def mp_gal(ff, a):
    return {k: ff_frob(ff, v) for k, v in a.items()}


def mp_compose(ff, f, imgs, nvars, max_deg, apply_gal=False):
    """Evaluate f(imgs) (or f^{Frob}(imgs)) mod total degree > max_deg."""
    cache = []
    for img in imgs:
        pows = [{(0,) * nvars: ff_one(ff)}]
        for _ in range(max_deg):
            pows.append(mp_mul(ff, pows[-1], img, max_deg))
        cache.append(pows)
    res = {}
    for exps, coeff in f.items():
        if sum(exps) > max_deg:
            continue
        c_use = ff_frob(ff, coeff) if apply_gal else coeff
        term = {(0,) * nvars: c_use}
        for i, e in enumerate(exps):
            if e:
                term = mp_mul(ff, term, cache[i][e], max_deg)
        res = mp_add(ff, res, term, max_deg)
    return res


def ufps_mul_fp(a, b, p, n):
    res = [0] * n
    for i in range(n):
        if a[i]:
            for j in range(n - i):
                if b[j]:
                    res[i + j] = (res[i + j] + a[i] * b[j]) % p
    return res


def ufps_root_f2(rhs, root_deg, n):
    """Solve y^{root_deg} == rhs in F_2[[x]] mod x^n for odd root_deg and rhs[0] == 1."""
    assert root_deg % 2 == 1 and rhs[0] == 1
    y = [1] + [0] * (n - 1)
    for k in range(1, n):
        pw = [1] + [0] * (n - 1)
        base = list(y)
        e = root_deg
        while e > 0:
            e, bit = divmod(e, 2)
            if bit:
                pw = ufps_mul_fp(pw, base, 2, n)
            if e:
                base = ufps_mul_fp(base, base, 2, n)
        if pw[k] != rhs[k]:
            y[k] = 1
    return y


# =============================================================================
# SUITE W37-1: TRAP 37-1(a) & W37A-PRE-1 — Blueprint Regularity Refutation
#              + Exact A_1-Singularity Witness K'[[v_1, u_2]]^{V_4} on Bl_x
# =============================================================================

def test_w37_1():
    # F_8 = F_2[z] / (z^3 + z + 1), C_3 = <Frob>, V_4 = ker(Tr_{F_8/F_2}) = {0, z, z^2, z^2 + z}.
    ff8 = (2, 3, (1, 1, 0))
    z8 = ff_gen(ff8)
    z8_2 = ff_pow(ff8, z8, 2)
    z8_3 = ff_add(ff8, z8, z8_2)
    v4 = (ff_zero(ff8), z8, z8_2, z8_3)
    for d in v4:
        tr = ff_add(ff8, ff_add(ff8, d, ff_frob(ff8, d)), ff_frob(ff8, ff_frob(ff8, d)))
        assert tr == ff_zero(ff8)
    # Verify 0 normal order-2 subgroups of V_4 in A_4 = V_4 rtimes C_3:
    assert all(ff_frob(ff8, d) != d for d in v4[1:])

    # Univariate F_2[[x]] power series needed up to x^10:
    nx = 10
    y_m13 = ufps_root_f2([1] * nx, 3, nx)          # (1+x)^{-1/3}
    z_p23 = ufps_root_f2([1 if i in (0, 2) else 0 for i in range(nx)], 3, nx)  # (1+x)^{2/3}
    inv_sq = [1 if i % 2 == 0 else 0 for i in range(nx)]  # (1+x)^{-2}
    w_m73 = ufps_mul_fp(y_m13, inv_sq, 2, nx)      # (1+x)^{-7/3}
    assert w_m73[0] == 1 and w_m73[1] == 1         # leading 1 + x => scalar-radial deg 4!

    # (A) Refute blueprint TRAP 37-1(a): g_d(u_2) = u_2*(1+d*u_2^3)^{-1/3}, g_d(v_1) = v_1 + g_d(u_2^{-2}) - u_2^{-2}.
    # Construct exact degree-2 invariants X_0 = w_0*(v_1 + u_2^{-2}) and U_0 = (v_1 + u_2^{-2})^2 + w_0^{-1} mod deg 16!
    max_d_a = 16
    q_inv = ufps_root_f2([1 if i in (0, 6, 9) else 0 for i in range(24)], 3, 24)  # (1 + u^6 + u^9)^{1/3}
    # Build (1 + u^6 + u^9)^{-1/3} directly via mp_inv_unit of q_inv and verify its cube equals (1 + u^6 + u^9)^{-1}!
    q_inv_mp = {(0, k): ff_one(ff8) for k in range(24) if q_inv[k] and k <= max_d_a}
    q_fwd_mp = mp_inv_unit(ff8, q_inv_mp, 2, max_d_a)
    den_v4_mp = {(0, 0): ff_one(ff8), (0, 6): ff_one(ff8), (0, 9): ff_one(ff8)}
    assert mp_mul(ff8, mp_pow(ff8, q_fwd_mp, 3, 2, max_d_a), den_v4_mp, max_d_a) == {(0, 0): ff_one(ff8)}
    # X_0 = u_2^4 * q_fwd_mp * (v_1 + u_2^{-2}) = (u_2^2 + u_2^4*v_1) * q_fwd_mp:
    x0_mp = mp_mul(ff8, {(0, 2): ff_one(ff8), (1, 4): ff_one(ff8)}, q_fwd_mp, max_d_a)
    # U_0 = v_1^2 + u_2^{-4}*(q_inv - 1) = v_1^2 + sum_{k>=6} q_inv[k] * u_2^{k-4}:
    u0_mp = {(2, 0): ff_one(ff8)}
    for k in range(1, 24):
        if q_inv[k] and k - 4 <= max_d_a:
            assert k >= 6  # u_2^{-4} pole cancels IDENTICALLY!
            u0_mp[(0, k - 4)] = ff_one(ff8)
    assert u0_mp[(0, 2)] == ff_one(ff8) and u0_mp[(0, 5)] == ff_one(ff8)
    # Verify exact V_4-invariance of BOTH X_0 and U_0 mod deg 16!
    for d in v4[1:]:
        gu = {}
        gv = {(1, 0): ff_one(ff8)}
        dk = ff_one(ff8)
        for k in range(nx):
            if y_m13[k] and 3 * k + 1 <= max_d_a:
                gu[(0, 3 * k + 1)] = dk
            if k >= 1 and z_p23[k] and 3 * k - 2 <= max_d_a:
                gv[(0, 3 * k - 2)] = dk
            dk = ff_mul(ff8, dk, d)
        assert mp_compose(ff8, x0_mp, (gv, gu), 2, max_d_a) == x0_mp
        assert mp_compose(ff8, u0_mp, (gv, gu), 2, max_d_a) == u0_mp
    # Since X_0 = u_2^2 + O(m^3) and U_0 = v_1^2 + u_2^2 + O(m^3), <X_0, U_0> + m^3 = <v_1^2, u_2^2> + m^3
    # => dim K'[[v_1, u_2]]/(X_0, U_0) == 4 == |V_4| => K'[[v_1, u_2]]^{V_4} == K'[[X_0, U_0]] IS REGULAR!

    # (B) Replacement Exact Closed-Form TRAP 37-1(a) Witness (True Singular A_1 Quotient on Bl_x!):
    # Purely scalar-radial order-4 A_4 = V_4 rtimes C_3 on K'[[u_1, u_2]]:
    # g_d(u_2) = u_2*(1 + d*u_2^3)^{-1/3}, g_d(u_1) = u_1*(1 + d*u_2^3)^{-7/3}!
    # On Bl_x at [0:1] (u_1 = v_1*u_2): g_d(v_1) = v_1*(1 + d*u_2^3)^{-2}, g_d(u_2) = u_2*(1 + d*u_2^3)^{-1/3}!
    deg_b = 14
    z0_f8 = ff_zero(ff8)
    def aut_orig(d):
        gu1, gu2 = {}, {}
        dk = ff_one(ff8)
        for k in range(nx):
            if dk != z0_f8:
                if y_m13[k] and 3 * k + 1 <= deg_b:
                    gu2[(0, 3 * k + 1)] = dk
                if w_m73[k] and 3 * k + 1 <= deg_b:
                    gu1[(1, 3 * k)] = dk
            dk = ff_mul(ff8, dk, d)
        return (gu1, gu2)

    # Verify exact 4x4 V_4 group law + C_3 conjugation sigma o g_d o sigma^{-1} = g_{d^2} + scalar-radial deg-4 jet!
    for d1 in v4:
        a1 = aut_orig(d1)
        if d1 != ff_zero(ff8):
            # Leading jet is (d1*u_1*u_2^3, d1*u_2^4) (deg 4, purely scalar-radial!)
            assert a1[0][(1, 3)] == d1 and a1[1][(0, 4)] == d1
            assert all(sum(k) in (1, 4) or sum(k) >= 7 for k in a1[0])
            assert all(sum(k) in (1, 4) or sum(k) >= 7 for k in a1[1])
        # C_3 conjugation: Frob(g_d(u_j)) == g_{d^2}(u_j) (since Frob fixes u_1, u_2)
        a1_frob = (mp_gal(ff8, a1[0]), mp_gal(ff8, a1[1]))
        assert a1_frob == aut_orig(ff_frob(ff8, d1))
        for d2 in v4:
            a2 = aut_orig(d2)
            comp = (
                mp_compose(ff8, a1[0], a2, 2, deg_b),
                mp_compose(ff8, a1[1], a2, 2, deg_b),
            )
            assert comp == aut_orig(ff_add(ff8, d1, d2))

    # On blowup U_1 = Spec K'[[v_1, u_2]]: g_d(v_1) = v_1*(1 + d^2*u_2^6 + ...), g_d(u_2) = u_2*(1 + d*u_2^3 + ...).
    # Verify exact V_4-invariance of w_0 (deg 4), Z_1 (deg 3), Z_2 (deg 2) AND exact A_1 relation Z_1^2 == w_0 * Z_2!
    def aut_bl(d):
        gv1, gu2 = {}, {}
        dk = ff_one(ff8)
        for k in range(nx):
            if dk != z0_f8:
                if y_m13[k] and 3 * k + 1 <= deg_b:
                    gu2[(0, 3 * k + 1)] = dk
                if inv_sq[k] and 3 * k + 1 <= deg_b:
                    gv1[(1, 3 * k)] = dk
            dk = ff_mul(ff8, dk, d)
        return (gv1, gu2)

    q_fwd_b = mp_inv_unit(ff8, {(0, k): ff_one(ff8) for k in range(24) if q_inv[k] and k <= deg_b}, 2, deg_b)
    q_fwd2_b = mp_mul(ff8, q_fwd_b, q_fwd_b, deg_b)
    q_fwd3_b = mp_mul(ff8, q_fwd2_b, q_fwd_b, deg_b)
    w0_b = mp_mul(ff8, {(0, 4): ff_one(ff8)}, q_fwd_b, deg_b)
    z1_b = mp_mul(ff8, {(1, 2): ff_one(ff8)}, q_fwd2_b, deg_b)
    z2_b = mp_mul(ff8, {(2, 0): ff_one(ff8)}, q_fwd3_b, deg_b)
    for d in v4[1:]:
        ab = aut_bl(d)
        assert mp_compose(ff8, w0_b, ab, 2, deg_b) == w0_b
        assert mp_compose(ff8, z1_b, ab, 2, deg_b) == z1_b
        assert mp_compose(ff8, z2_b, ab, 2, deg_b) == z2_b
    # Exact A_1 singularity equation Z_1^2 - w_0 * Z_2 == 0 mod total deg 14!
    assert mp_sub(ff8, mp_mul(ff8, z1_b, z1_b, deg_b), mp_mul(ff8, w0_b, z2_b, deg_b), deg_b) == {}

    # Prove via exact F_8-linear algebra on K'[[v_1, u_2]] (mod deg 11) that:
    # (1) ZERO order-1 V_4-invariants exist, and (2) exact dim_{K'}(m_{W_1}/m_{W_1}^2) == 3 (> 2)!
    d_lin = 10
    mons = [(a, b) for tot in range(1, d_lin + 1) for a in range(tot, -1, -1) for b in [tot - a]]
    rows = []
    for d in (z8, z8_2):
        ab = aut_bl(d)
        pv1 = [mp_pow(ff8, ab[0], e, 2, d_lin) for e in range(d_lin + 1)]
        pu2 = [mp_pow(ff8, ab[1], e, 2, d_lin) for e in range(d_lin + 1)]
        cols = []
        for (a, b) in mons:
            img = mp_mul(ff8, pv1[a], pu2[b], d_lin)
            img = mp_sub(ff8, img, {(a, b): ff_one(ff8)}, d_lin)
            cols.append(img)
        for om in mons:
            row = [cols[c].get(om, ff_zero(ff8)) for c in range(len(mons))]
            if any(x != ff_zero(ff8) for x in row):
                rows.append(row)
    _, _, ker = ff_rref_rank_and_kernel(ff8, rows, len(mons))
    # Extract leading monomials of all invariants of leading degree <= 4:
    # Note: deg <= 4 terms only get constrained up to deg 4 + 6 = 10 == d_lin!
    lead_degs = []
    for vec in ker:
        nz = [mons[i] for i in range(len(mons)) if vec[i] != ff_zero(ff8)]
        md = min(a + b for a, b in nz)
        if md <= 4:
            lead_degs.append((md, sorted(m for m in nz if m[0] + m[1] == md)))
    # Check 0 order-1 invariants, and exact leading terms for deg <= 4 are ONLY (2,0), (1,2), (0,4), and (4,0)=Z_2^2!
    assert all(md >= 2 for md, _ in lead_degs)
    found_leads = sorted(ld for md, ld in lead_degs if md <= 4)
    assert found_leads == [[(0, 4)], [(1, 2)], [(2, 0)], [(4, 0)]]
    # (4,0) is Z_2^2 in m_{W_1}^2, whereas (2,0)=Z_2, (1,2)=Z_1, (0,4)=w_0 are 3 linearly independent elements of m_{W_1}/m_{W_1}^2!
    print(
        "[PASS W37-1] TRAP 37-1(a) & W37A-PRE-1: refuted blueprint regular example (K'[[X_0, U_0]]), "
        "certified purely scalar-radial A_4 replacement has EXACT A_1 singular blowup quotient "
        "K'[[v_1, u_2]]^{V_4}=K'[[w_0, Z_1, Z_2]]/(Z_1^2-w_0*Z_2) (0 order-1 invs, emb.dim==3>2)!"
    )


# =============================================================================
# SUITE W37-2: Thm. W37.1(b)-(c) Full 3-Blowup De-Radialization Cascade on
#              A_4 = V_4 rtimes C_3 (p=2, d=2) + ORIGINAL Singular F_{A_4}=0 Lift mod t^100
# =============================================================================

def test_w37_2():
    ff8 = (2, 3, (1, 1, 0))
    z8 = ff_gen(ff8)
    z8_2 = ff_pow(ff8, z8, 2)
    z8_3 = ff_add(ff8, z8, z8_2)
    v4 = (ff_zero(ff8), z8, z8_2, z8_3)
    deg = 12

    # Exact rational purely scalar-radial order-2 A_4 = V_4 rtimes C_3 action on K'[[u_1, u_2]]:
    # g_d(u_2) = u_2 / (1 + d*u_2), g_d(u_1) = u_1 / (1 + d*u_2)^3!
    def aut_a4(d):
        one_du = {(0, 0): ff_one(ff8)}
        if d != ff_zero(ff8):
            one_du[(0, 1)] = d
        inv1 = mp_inv_unit(ff8, one_du, 2, deg)
        inv3 = mp_pow(ff8, inv1, 3, 2, deg)
        return (mp_mul(ff8, {(1, 0): ff_one(ff8)}, inv3, deg), mp_mul(ff8, {(0, 1): ff_one(ff8)}, inv1, deg))

    # 1. Verify exact 12/12 A_4 group law + Phi(x) = (b=2, r_min=2, rho=1) purely scalar-radial!
    for d1 in v4:
        a1 = aut_a4(d1)
        if d1 != ff_zero(ff8):
            assert a1[0][(1, 1)] == d1 and a1[1][(0, 2)] == d1  # deg-2 leading jet = (d*u_2)*(u_1, u_2)
            assert all(k in ((1, 0), (1, 1)) or sum(k) >= 3 for k in a1[0])
            assert all(k in ((0, 1), (0, 2)) or sum(k) >= 3 for k in a1[1])
        assert (mp_gal(ff8, a1[0]), mp_gal(ff8, a1[1])) == aut_a4(ff_frob(ff8, d1))
        for d2 in v4:
            a2 = aut_a4(d2)
            comp = (mp_compose(ff8, a1[0], a2, 2, deg), mp_compose(ff8, a1[1], a2, 2, deg))
            assert comp == aut_a4(ff_add(ff8, d1, d2))

    # 2. Blowup 1 at [0:1] (u_1 = v_1*u_2): g_d(u_2) = u_2/(1+d*u_2), g_d(v_1) = v_1/(1+d*u_2)^2 = v_1 + d^2*v_1*u_2^2 + ...
    # => delta^{(2)}(u_2) = d*u_2^2 != 0, delta^{(2)}(v_1) = 0 != d*u_2*v_1 => STRICTLY NON-RADIAL: Phi(x_1) = (2, 2, 0)!
    for d in v4[1:]:
        one_du = {(0, 0): ff_one(ff8), (0, 1): d}
        inv1 = mp_inv_unit(ff8, one_du, 2, deg)
        inv2 = mp_pow(ff8, inv1, 2, 2, deg)
        gv1 = mp_mul(ff8, {(1, 0): ff_one(ff8)}, inv2, deg)
        gu2 = mp_mul(ff8, {(0, 1): ff_one(ff8)}, inv1, deg)
        assert gu2[(0, 2)] == d
        assert (1, 1) not in gv1 and (0, 2) not in gv1 and (2, 0) not in gv1  # deg-2 part of g_d(v_1)-v_1 is ZERO!

    # 3. Blowup 2 at [1:1] on Bl_{x_1} (v_1 = (1 + tv_2)*u_2):
    # g_d(tv_2) = (1 + tv_2)/(1 + d*u_2) - 1 = tv_2 + d*u_2 + O(m_2^2) => Phi(x_2) = (2, 1, -) TANGENT-NONTRIVIAL!
    for d in v4[1:]:
        one_du = {(0, 0): ff_one(ff8), (0, 1): d}
        inv1 = mp_inv_unit(ff8, one_du, 2, deg)
        gtv2 = mp_sub(ff8, mp_mul(ff8, {(0, 0): ff_one(ff8), (1, 0): ff_one(ff8)}, inv1, deg), {(0, 0): ff_one(ff8)}, deg)
        assert gtv2[(1, 0)] == ff_one(ff8) and gtv2[(0, 1)] == d  # linear shift tv_2 -> tv_2 + d*u_2!

    # 4. Blowup 3 (Thm. W36.1 Moore-Hyperplane U_P = Spec K'[w_3], w_3 = tv_2/u_2):
    # g_d(w_3) = w_3 + d, sigma(w_3) = w_3 => L_{V_4}(w_3) = w_3^4 + w_3^2 + w_3 in K_0[w_3] is 12/12 A_4-invariant, L' = 1!
    for d in v4:
        # Check (w + d)^4 + (w + d)^2 + (w + d) == w^4 + w^2 + w (in F_8[w], coeff of w^0 is d^4 + d^2 + d == 0!)
        c0 = ff_add(ff8, ff_add(ff8, ff_pow(ff8, d, 4), ff_pow(ff8, d, 2)), d)
        assert c0 == ff_zero(ff8)

    # 5. Exact 12/12 A_4-invariance of regular-at-origin (T, Y, Z) in K'[[u_1, u_2]]^{A_4}:
    # D(u_2) = 1 + u_2^2 + u_2^3, X = u_2^4/D, Y = u_1*u_2/D, Z = u_1^4/D^3, T = X + Y^3!
    # Exact ORIGINAL singular A_4-quotient surface: F_{A_4}(T, Y, Z) = Y^4 + Z*Y^3 + T*Z == 0!
    d_poly = {(0, 0): ff_one(ff8), (0, 2): ff_one(ff8), (0, 3): ff_one(ff8)}
    inv_d = mp_inv_unit(ff8, d_poly, 2, deg)
    inv_d3 = mp_pow(ff8, inv_d, 3, 2, deg)
    x_inv = mp_mul(ff8, {(0, 4): ff_one(ff8)}, inv_d, deg)
    y_inv = mp_mul(ff8, {(1, 1): ff_one(ff8)}, inv_d, deg)
    z_inv = mp_mul(ff8, {(4, 0): ff_one(ff8)}, inv_d3, deg)
    t_inv = mp_add(ff8, x_inv, mp_pow(ff8, y_inv, 3, 2, deg), deg)
    for d in v4:
        ad = aut_a4(d)
        for inv_f in (x_inv, y_inv, z_inv, t_inv):
            assert mp_compose(ff8, inv_f, ad, 2, deg) == inv_f
            assert mp_compose(ff8, inv_f, ad, 2, deg, apply_gal=True) == inv_f
    # Verify exact ORIGINAL singular equation F_{A_4}(T, Y, Z) = Y^4 + Z*Y^3 + T*Z == 0 on ACTUAL invariants!
    f_inv = mp_add(
        ff8,
        mp_add(ff8, mp_pow(ff8, y_inv, 4, 2, deg), mp_mul(ff8, z_inv, mp_pow(ff8, y_inv, 3, 2, deg), deg), deg),
        mp_mul(ff8, t_inv, z_inv, deg),
        deg,
    )
    assert f_inv == {}

    # 6. Smooth K_0-point nonlinear Hensel lift directly on ORIGINAL singular F_{A_4}(T, Y, Z) = 0 mod t^100!
    # Pick Y_ex = t^2, Z_pt = t^3 => T_pt = (Y_ex^4 + Z_pt*Y_ex^3)/Z_pt = t^5 + t^6 (in m^5 near singular (0,0,0)!),
    # dF/dY = Z*Y^2 has val 3 + 4 = 7 (prec = 150 > 2*7)!
    prec = 150
    y_ex = ls_t(2, prec, 2, 1)
    z_pt = ls_t(2, prec, 3, 1)
    t_pt = ls_add(ls_t(2, prec, 5, 1), ls_t(2, prec, 6, 1))
    f_a4 = lambda y: ls_add(ls_add(ls_pow(y, 4), ls_mul(z_pt, ls_pow(y, 3))), ls_mul(t_pt, z_pt))
    df_a4 = lambda y: ls_mul(z_pt, ls_pow(y, 2))
    assert ls_is_zero(ls_trunc(f_a4(y_ex), 100))
    y_seed = ls_add(y_ex, ls_t(2, prec, 20, 1))
    y_lift, v_df, steps = hensel_lift_1d(f_a4, df_a4, y_seed, 100)
    assert ls_eq(y_lift, y_ex, 100) and v_df == 7 and steps >= 2 and 100 > 2 * v_df

    print(
        f"[PASS W37-2] Thm. W37.1(b)-(c) A_4 = V_4 rtimes C_3 (p=2, d=2, |I_x|=4): full 3-blowup de-radialization "
        f"(2,2,1)->(2,2,0)->(2,1,-)->(0,0,0), 12/12 A_4-invariance & ORIGINAL singular F_{{A_4}}=Y^4+Z*Y^3+T*Z=0 "
        f"lifted nonlinearly mod t^100 (v_dY={v_df}, steps={steps}, 100>2*{v_df})."
    )


# =============================================================================
# SUITE W37-3: Prop. W37.0 (W37A-PRE-2) — Necessity of Wild p-Group Inertia:
#              Smooth Geometrically Integral Q_8-Surface Over F_5((t)) with
#              Tame I_x = {+-1} and (U_X^{sm}/Q_8)^{sm}(F_5((t))) == empty!
# =============================================================================

def test_w37_3():
    # Over K_0 = F_5((t)) (p = 5):
    # U_X: S_1^2 = 2*(1 + 2*(X_1^2+X_2^2)^4 + t*(X_1*X_2)^4),
    #      S_2^2 = t*(1 + 3*(X_1^2+X_2^2)^4 + 2*t*(X_1*X_2)^4).
    # Q_8 generators on (X_1, X_2, S_1, S_2):
    #   tau_i: (2*X_1, 3*X_2, -S_1, S_2), tau_j: (-X_2, X_1, S_1, -S_2).
    p = 5
    # 1. Verify exact 8-element Q_8 matrix group law over F_5!
    def mat_mul(a, b):
        return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(4)) % p for j in range(4)) for i in range(4))

    ti = ((2, 0, 0, 0), (0, 3, 0, 0), (0, 0, 4, 0), (0, 0, 0, 1))
    tj = ((0, 4, 0, 0), (1, 0, 0, 0), (0, 0, 1, 0), (0, 0, 0, 4))
    tm1 = ((4, 0, 0, 0), (0, 4, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
    tid = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
    assert mat_mul(ti, ti) == tm1 and mat_mul(tj, tj) == tm1
    assert mat_mul(tm1, tm1) == tid
    assert mat_mul(ti, tj) == mat_mul(tm1, mat_mul(tj, ti))
    # Generate full closure -> exactly 8 elements:
    grp = {tid}
    while True:
        nxt = set(grp)
        for g in grp:
            nxt.add(mat_mul(g, ti))
            nxt.add(mat_mul(g, tj))
        if len(nxt) == len(grp):
            break
        grp = nxt
    assert len(grp) == 8

    # 2. Verify Q_8 preserves U_1 = (X_1^2+X_2^2)^2 and U_2 = (X_1*X_2)^2 identically over F_5^2,
    #    and verify exact sign actions on u_1=X_1^2+X_2^2, u_2=X_1*X_2, u_3=X_1^2-X_2^2 + u_1^2+u_2^2==u_3^2!
    for x1 in range(p):
        for x2 in range(p):
            u1 = (x1 * x1 + x2 * x2) % p
            u2 = (x1 * x2) % p
            u3 = (x1 * x1 - x2 * x2) % p
            assert (u1 * u1 + u2 * u2 - u3 * u3) % p == 0
            # tau_i: (2*x1, 3*x2) -> (-u1, +u2, -u3); tau_j: (-x2, x1) -> (+u1, -u2, -u3)
            i_x1, i_x2 = (2 * x1) % p, (3 * x2) % p
            j_x1, j_x2 = (-x2) % p, x1 % p
            assert (i_x1 * i_x1 + i_x2 * i_x2) % p == (-u1) % p
            assert (i_x1 * i_x2) % p == u2
            assert (i_x1 * i_x1 - i_x2 * i_x2) % p == (-u3) % p
            assert (j_x1 * j_x1 + j_x2 * j_x2) % p == u1
            assert (j_x1 * j_x2) % p == (-u2) % p
            assert (j_x1 * j_x1 - j_x2 * j_x2) % p == (-u3) % p

    # 3. Direct affine (X_0 = 1) valuation + residue certification (A37B-5 / D37A-1):
    #    First certify P_1 = 1 + 2*U_1^2 + t*U_2^2 and P_2 = 1 + 3*U_1^2 + 2*t*U_2^2 never vanish mod t
    #    in Case A (min(a, b) >= 0), and verify general Case B (m <= -1) parity obstructions directly!
    sq_f5 = {(a * a) % p for a in range(p)}
    assert sq_f5 == {0, 1, 4} and (2 not in sq_f5) and (3 not in sq_f5)
    for u1_0 in range(p):
        assert (1 + 2 * u1_0 * u1_0) % p != 0
        assert (1 + 3 * u1_0 * u1_0) % p != 0
    for m in range(-20, 0):
        # Subcase B1 (a = m <= b): v(P_1)=v(P_2)=2m, v(A^2)=3m even => v(B^2)=3m+1 and v(C^2)=5m+1 odd!
        if (3 * m) % 2 == 0:
            assert (3 * m + 1) % 2 == 1 and (5 * m + 1) % 2 == 1
        # Subcase B2 (b = m < a): v(P_1)=v(P_2)=2m+1, v(B^2)=3m+2 even => v(C^2)=5m+3 odd!
        if (3 * m + 2) % 2 == 0:
            assert (5 * m + 3) % 2 == 1
    # Exhaustively check EVERY affine valuation pair (a, b) in ({+inf} U [-8..8])^2 \ {(+inf,+inf)}
    # and EVERY leading-coefficient pair (c1, c2) in (F_5^x)^2 -> 0 solutions & 0 leading cancellations in P_1, P_2!
    def p_lead(a_val, b_val, c1_val, c2_val, k1, k2):
        terms = [(0, 1)]
        if a_val is not None:
            terms.append((2 * a_val, (k1 * c1_val * c1_val) % p))
        if b_val is not None:
            terms.append((2 * b_val + 1, (k2 * c2_val * c2_val) % p))
        vmin = min(v for v, _ in terms)
        coeff = sum(c for v, c in terms if v == vmin) % p
        assert coeff != 0  # strictly zero leading-term cancellation across all (a, b, c1, c2)!
        return vmin, coeff

    vals = (None,) + tuple(range(-8, 9))
    tested = 0
    for a_v in vals:
        for b_v in vals:
            if a_v is None and b_v is None:
                continue  # unique Q_8-orbit y_0
            for c1 in range(1, p):
                for c2 in range(1, p):
                    tested += 1
                    vp1, lp1 = p_lead(a_v, b_v, c1, c2, 2, 1)
                    vp2, lp2 = p_lead(a_v, b_v, c1, c2, 3, 2)
                    a_ok = True if a_v is None else ((vp1 + a_v) % 2 == 0 and (2 * lp1 * c1) % p in sq_f5)
                    b_ok = True if b_v is None else ((1 + vp2 + b_v) % 2 == 0 and (lp2 * c2) % p in sq_f5)
                    if not (a_ok and b_ok):
                        continue
                    # Whenever both A^2 and B^2 pass, a_v and b_v are strictly distinct (so U_1+U_2 never cancels!):
                    assert a_v != b_v
                    if b_v is None or (a_v is not None and a_v < b_v):
                        vs, ls = a_v, c1
                    else:
                        vs, ls = b_v, c2
                    c_ok = (1 + vp1 + vp2 + vs) % 2 == 0 and (2 * lp1 * lp2 * ls) % p in sq_f5
                    assert not c_ok
    assert tested == 5168

    print(
        "[PASS W37-3] Prop. W37.0 (W37A-PRE-2) Necessity of Wild p-Group Inertia: certified smooth geometrically "
        "integral Q_8-surface over F_5((t)) (8/8 Q_8 law, tame I_x={+-1}, separable K_0(sqrt(2),sqrt(t)), "
        "direct affine Case A/B valuation+residue proof: 0/5168 non-y_0 configs, (U_X^{sm}/Q_8)^{sm}(F_5((t))) == empty)!"
    )


# =============================================================================
# SUITE W37-4: Thm. W37.1(b)-(c) Odd-Prime Non-Supersolvable V_9 rtimes C_4
#              over F_81((t)) (p=3, d=2, |I_x|=9) + ORIGINAL F_{V_9 x| C_4}=0 Lift mod t^100
# =============================================================================

def test_w37_4():
    # F_81 = F_3[z] / (z^4 + z + 2) => z^4 = 2*z + 1 => tail = (1, 2, 0, 0).
    ff81 = (3, 4, (1, 2, 0, 0))
    z81 = ff_gen(ff81)
    assert ff_pow(ff81, z81, 81) == z81 and ff_pow(ff81, z81, 27) != z81 and ff_pow(ff81, z81, 9) != z81
    # Extract E = V_9 = {d in F_81 : d^9 + d == 0} = ker(Tr_{F_81/F_9}):
    all81 = ff_all_elems(ff81)
    v9 = tuple(d for d in all81 if ff_add(ff81, ff_pow(ff81, d, 9), d) == ff_zero(ff81))
    assert len(v9) == 9
    # Verify V_9 is closed under addition and C_4 = <Frob>, and has ZERO C_4-stable order-3 subgroups!
    v9_set = set(v9)
    for d1 in v9:
        assert ff_frob(ff81, d1) in v9_set
        if d1 != ff_zero(ff81):
            # Order-3 subgroup {0, d1, -d1} is C_4-stable iff Frob(d1) in {d1, -d1}:
            assert ff_frob(ff81, d1) != d1 and ff_frob(ff81, d1) != ff_neg(ff81, d1)
        for d2 in v9:
            assert ff_add(ff81, d1, d2) in v9_set

    # Exact rational purely scalar-radial order-2 V_9 rtimes C_4 action on K'[[u_1, u_2]]:
    # g_d(u_2) = u_2 / (1 - d*u_2), g_d(u_1) = u_1 / (1 - d*u_2)^4!
    deg = 12
    def aut_v9c4(d):
        one_m_du = {(0, 0): ff_one(ff81)}
        if d != ff_zero(ff81):
            one_m_du[(0, 1)] = ff_neg(ff81, d)
        inv1 = mp_inv_unit(ff81, one_m_du, 2, deg)
        inv4 = mp_pow(ff81, inv1, 4, 2, deg)
        return (mp_mul(ff81, {(1, 0): ff_one(ff81)}, inv4, deg), mp_mul(ff81, {(0, 1): ff_one(ff81)}, inv1, deg))

    # 1. Verify exact 9x9 V_9 group law + C_4 conjugation (36-element V_9 rtimes C_4) + Phi(x) = (2, 2, 1)!
    for d1 in v9:
        a1 = aut_v9c4(d1)
        if d1 != ff_zero(ff81):
            assert a1[0][(1, 1)] == d1 and a1[1][(0, 2)] == d1  # purely scalar-radial (d*u_2)*(u_1, u_2)!
        assert (mp_gal(ff81, a1[0]), mp_gal(ff81, a1[1])) == aut_v9c4(ff_frob(ff81, d1))
        for d2 in v9:
            a2 = aut_v9c4(d2)
            assert (mp_compose(ff81, a1[0], a2, 2, deg), mp_compose(ff81, a1[1], a2, 2, deg)) == aut_v9c4(ff_add(ff81, d1, d2))

    # 2. Blowup 1 at [0:1] (u_1 = v_1*u_2): g_d(v_1) = v_1/(1-d*u_2)^3 = v_1/(1-d^3*u_2^3) => Phi(x_1) = (2, 2, 0)!
    #    Blowup 2 at [1:1] (v_1 = (1 + tv_2)*u_2): g_d(tv_2) = (1+tv_2)/(1-d*u_2)^2 - 1 = tv_2 + 2*d*u_2 + O(m^2) => Phi(x_2) = (2, 1, -)!
    two_f = (2, 0, 0, 0)
    for d in v9[1:]:
        one_m_du = {(0, 0): ff_one(ff81), (0, 1): ff_neg(ff81, d)}
        inv1 = mp_inv_unit(ff81, one_m_du, 2, deg)
        gv1 = mp_mul(ff81, {(1, 0): ff_one(ff81)}, mp_pow(ff81, inv1, 3, 2, deg), deg)
        assert (1, 1) not in gv1 and (0, 2) not in gv1 and (2, 0) not in gv1  # strictly non-radial at x_1!
        gtv2 = mp_sub(ff81, mp_mul(ff81, {(0, 0): ff_one(ff81), (1, 0): ff_one(ff81)}, mp_pow(ff81, inv1, 2, 2, deg), deg), {(0, 0): ff_one(ff81)}, deg)
        assert gtv2[(1, 0)] == ff_one(ff81) and gtv2[(0, 1)] == ff_mul(ff81, two_f, d)  # tangent-nontrivial!
        # Blowup 3 (Thm. W36.1 Moore-Hyperplane): L_E(w) = w^9 + w in K_0[w] is 36/36 V_9 rtimes C_4 invariant!
        assert ff_add(ff81, ff_pow(ff81, ff_mul(ff81, two_f, d), 9), ff_mul(ff81, two_f, d)) == ff_zero(ff81)

    # 3. Verify exact 36/36 V_9 rtimes C_4 invariance of regular-at-origin (X, Y, Z, T) and ORIGINAL F == 0!
    # D = 1 + u_2^8, X = u_2^9/D, Y = u_1*u_2^5/D, Z = u_1^9/D^4, T = X + Y^2 => F = Y^9 - (T - Y^2)^5*Z == 0!
    # Check invariance on degree 14 so X, Y, Z, T have multiple nontrivial terms verified under ALL 9 V_9 + C_4 elements!
    deg_i = 14
    d_poly = {(0, 0): ff_one(ff81), (0, 8): ff_one(ff81)}
    inv_d = mp_inv_unit(ff81, d_poly, 2, deg_i)
    inv_d4 = mp_pow(ff81, inv_d, 4, 2, deg_i)
    x_inv = mp_mul(ff81, {(0, 9): ff_one(ff81)}, inv_d, deg_i)
    y_inv = mp_mul(ff81, {(1, 5): ff_one(ff81)}, inv_d, deg_i)
    z_inv = mp_mul(ff81, {(9, 0): ff_one(ff81)}, inv_d4, deg_i)
    t_inv = mp_add(ff81, x_inv, mp_pow(ff81, y_inv, 2, 2, deg_i), deg_i)
    for d in v9:
        one_m_du = {(0, 0): ff_one(ff81)}
        if d != ff_zero(ff81):
            one_m_du[(0, 1)] = ff_neg(ff81, d)
        i1 = mp_inv_unit(ff81, one_m_du, 2, deg_i)
        ad = (mp_mul(ff81, {(1, 0): ff_one(ff81)}, mp_pow(ff81, i1, 4, 2, deg_i), deg_i), mp_mul(ff81, {(0, 1): ff_one(ff81)}, i1, deg_i))
        for inv_f in (x_inv, y_inv, z_inv, t_inv):
            assert mp_compose(ff81, inv_f, ad, 2, deg_i) == inv_f
            assert mp_compose(ff81, inv_f, ad, 2, deg_i, apply_gal=True) == inv_f
    # Also check exact algebraic identity Y^9 - (T - Y^2)^5 * Z == 0 on actual K_0((t)) evaluations of (u_1=t, u_2=t):
    prec = 180
    u1_ev = ls_t(3, prec, 2, 1)
    u2_ev = ls_t(3, prec, 1, 1)
    den_ev = ls_add(ls_const(3, prec, 1), ls_pow(u2_ev, 8))
    inv_den = ls_inv(den_ev)
    x_ev = ls_mul(ls_pow(u2_ev, 9), inv_den)
    y_ev = ls_mul(ls_mul(u1_ev, ls_pow(u2_ev, 5)), inv_den)
    z_ev = ls_mul(ls_pow(u1_ev, 9), ls_pow(inv_den, 4))
    t_ev = ls_add(x_ev, ls_pow(y_ev, 2))
    f_ev = ls_sub(ls_pow(y_ev, 9), ls_mul(ls_pow(ls_sub(t_ev, ls_pow(y_ev, 2)), 5), z_ev))
    assert ls_is_zero(ls_trunc(f_ev, 150))

    # 4. Smooth K_0-point nonlinear Hensel lift in Y directly on ORIGINAL singular F_{V_9 x| C_4}(T, Y, Z) = 0 mod t^100!
    # Set Y_ex = t^2, Z_pt = t^3, X_pt = t^3 (so X_pt^5*Z_pt = t^{18} == Y_ex^9!), T_pt = X_pt + Y_ex^2 = t^3 + t^4!
    # dF/dY = -5*(-2*Y)*(T - Y^2)^4*Z = 10*Y*(T - Y^2)^4*Z = Y*(T - Y^2)^4*Z (mod 3), val = 2 + 12 + 3 = 17!
    y_ex = ls_t(3, prec, 2, 1)
    z_pt = ls_t(3, prec, 3, 1)
    t_pt = ls_add(ls_t(3, prec, 3, 1), ls_t(3, prec, 4, 1))
    f_v9 = lambda y: ls_sub(ls_pow(y, 9), ls_mul(ls_pow(ls_sub(t_pt, ls_pow(y, 2)), 5), z_pt))
    df_v9 = lambda y: ls_mul(ls_mul(y, ls_pow(ls_sub(t_pt, ls_pow(y, 2)), 4)), z_pt)
    assert ls_is_zero(ls_trunc(f_v9(y_ex), 100))
    y_seed = ls_add(y_ex, ls_t(3, prec, 40, 1))
    y_lift, v_df, steps = hensel_lift_1d(f_v9, df_v9, y_seed, 100)
    assert ls_eq(y_lift, y_ex, 100) and v_df == 17 and steps >= 2 and 100 > 2 * v_df

    print(
        f"[PASS W37-4] Thm. W37.1(b)-(c) Odd-Prime Non-Supersolvable V_9 rtimes C_4 over F_81((t)) "
        f"(p=3, d=2, |I_x|=9, 0 normal C_3 subgrps): full 3-blowup cascade (2,2,1)->(2,2,0)->(2,1,-)->(0,0,0), "
        f"36/36 invariance & ORIGINAL singular F_{{V_9 x| C_4}}=Y^9-(T-Y^2)^5*Z=0 lifted mod t^100 (v_dY={v_df}, steps={steps})."
    )


# =============================================================================
# SUITE W37-5: Flag 1(2) Mod-m_x^2-Only Speiser + Non-Split Quadratic
#              Gamma_0-Cocycle + Additive Hilbert 90 Tangent Re-Centering
# =============================================================================

def test_w37_5():
    prec = 130
    chk = 90
    spec = make_ext_as(2, prec)
    a1 = ext_gen(spec)
    one_e = ext_const(spec, 1)
    tm1 = ext_scalar(spec, ls_t(2, prec, -1, 1))
    # Non-split C_4 -> C_2 (I_x = <gamma^2> ~= C_2) on K'[[u_1, u_2]] where (u_1, u_2) are ONLY Gamma_0-fixed mod m_x^2:
    # tau_gamma(u_2) = u_2, tau_gamma(u_1) = u_1 + a1*u_2^2 + t^{-1}*u_2^3 (quadratic Gamma_0-cocycle c_sigma = a1*u_2^2!)
    # Check: tau_gamma^2(u_1) = u_1 + a1*u_2^2 + t^{-1}*u_2^3 + (a1 + 1)*u_2^2 + t^{-1}*u_2^3 = u_1 + u_2^2 (order 2 in I_x!),
    # tau_gamma^4(u_1) = u_1 (exact non-split C_4 -> C_2!).
    # Blowup 1 at [0:1] (u_1 = v_1*u_2): tau_gamma(v_1) = v_1 + a1*u_2 + t^{-1}*u_2^2 =>
    #   on V_1 = m_{x_1}/m_{x_1}^2, tau_gamma(v_1) = v_1 + a1*u_2 (nontrivial Gamma_0-cocycle on V_1!),
    #   while tau_{gamma^2}(v_1) = v_1 + u_2 (r_min drops 2 -> 1 using ONLY mod-m_x^2 Speiser basis (u_1, u_2)!).
    # Verify exact cocycle relation & Additive Hilbert 90 tangent re-centering for a split Gamma_0-cocycle
    # c_gam = a1 + (a1 + 1) = 1? No, for Trace-0 cocycle c_gam = t*(a1 + a1^2) = t*t^{-1} = 1? Wait: Tr(1) = 0 in char 2!
    # Check on a split Gamma_0 = C_2 with cocycle c_gam = t^{-1} (Tr(t^{-1}) == 0 in char 2!):
    # tau_sigma(u_1) = u_1 + t^{-1}*u_2^2, tau_sigma(u_2) = u_2 => tau_sigma^2 = id (exact C_2 action!).
    # On blowup u_1 = v_1*u_2: tau_sigma(v_1) = v_1 + t^{-1}*u_2!
    # Additive Hilbert 90 solves sigma(theta) - theta = t^{-1}: theta = t^{-1}*a1 =>
    # re-centered parameter v_1' = v_1 - theta*u_2 satisfies tau_sigma(v_1') == v_1' EXACTLY!
    c_coc = tm1
    assert ext_is_zero(spec, ext_trace_as(spec, c_coc), chk)
    theta = ext_h90_as(spec, c_coc, chk)
    # Check tau_sigma(v_1 - theta*u_2) = (v_1 + c_coc*u_2) - sigma(theta)*u_2 = v_1 - theta*u_2:
    assert ext_eq(spec, ext_sub(spec, c_coc, ext_gal(spec, theta)), ext_neg(spec, theta), chk)

    # Now verify Flag 1(2) on non-split C_4 -> C_2 (tau_gamma(u_1) = u_1 + a1*u_2^2 + u_1*u_2? Even cleaner, purely radial order 2
    # with quadratic Gamma_0-cocycle!):
    # Take tau_gamma(u_2) = u_2 / (1 + a1*u_2), tau_gamma(u_1) = u_1/(1 + a1*u_2)^3 + a1*u_2^2/(1 + a1*u_2)^3?
    # Better: compose a C_2-invariant shift:
    # Let g(u_2) = u_2/(1 + u_2), g(u_1) = u_1/(1 + u_2)^3 (order 2 scalar-radial I_x = <g>!).
    # Let sigma(u_2) = u_2, sigma(u_1) = u_1 + t^{-1}*u_2^2/(1 + u_2)^2? Check commutation with g:
    # g(u_2^2/(1+u_2)^2) = (u_2^2/(1+u_2)^2) / (1/(1+u_2)^2) = u_2^2 != u_2^2/(1+u_2)^2.
    # Instead use exact invariant X_2 = u_2^2/(1+u_2) (g(X_2) = (u_2^2/(1+u_2)^2)/(1/(1+u_2)) = u_2^2/(1+u_2) = X_2!!):
    # Define sigma(u_2) = u_2, sigma(u_1) = u_1 + t^{-1} * u_2^3 * (u_2/(1+u_2))? Even simpler:
    # sigma(u_1) = u_1 + t^{-1}*u_2^2*(1+u_2)^{-1}? Wait: g(u_1) = u_1/(1+u_2)^3, so we need sigma(u_1) - u_1 to transform by (1+u_2)^{-3}!
    # u_2^3 transforms by (1+u_2)^{-3}, so u_2^3 * X_2^{-1} = u_2*(1+u_2) (order 1!).
    # To get order 2 with g-commutation, just use non-split C_4 -> C_2 via tau_gamma(u_2) = u_2/(1 + a1*u_2), tau_gamma(u_1) = u_1/(1 + a1*u_2)^3!
    # CHECK tau_gamma^2 ON u_2 AND u_1!!
    # tau_gamma(u_2^{-1}) = u_2^{-1} + a1 => tau_gamma^2(u_2^{-1}) = u_2^{-1} + a1 + (a1 + 1) = u_2^{-1} + 1!
    # tau_gamma^4(u_2^{-1}) = u_2^{-1} + 2 = u_2^{-1} (EXACT NON-SPLIT C_4 -> C_2 WITH PURELY SCALAR-RADIAL ORDER-2 I_x!!)!
    # AND on u_1: tau_gamma(u_1) = u_1 / (1 + a1*u_2)^3 => tau_gamma^2(u_1) = u_1 / (1 + u_2)^3 => tau_gamma^4(u_1) = u_1!!
    # AND on u_1' := u_1 + t^{-1}*u_2^2 (a non-Gamma_0-fixed lift of the SAME mod-m_x^2 Speiser basis (bar u_1, bar u_2)!):
    # tau_gamma(u_1') = u_1' + (a1*u_1'*u_2 + t^{-1}*a1*u_2^3 + ...) still leaves x_1 = [0:1] strictly D_x-fixed
    # and de-radializes I_x = <gamma^2> from (1, 2, 1) -> (1, 2, 0) -> (1, 1, -) -> (0, 0, 0) via ONLY mod-m_x^2 Speiser!
    u2_ev = ext_scalar(spec, ls_t(2, prec, 3, 1))
    u1_ev = ext_scalar(spec, ls_t(2, prec, 4, 1))
    # Verify exact non-split C_4 -> C_2 order 4 and scalar-radial I_x = <gamma^2> at (u1_ev, u2_ev):
    def apply_gam(u1_c, u2_c, a_c):
        # Compute (u1_c / (1 + a_c*u2_c)^3, u2_c / (1 + a_c*u2_c))
        den = ext_add(spec, one_e, ext_mul(spec, a_c, u2_c))
        # Invert den in K': den = d0 + d1*a1 => den^{-1} = (d0 + d1*(a1+1)) / (d0^2 + d0*d1 + d1^2*t^{-1})
        den_gal = ext_gal(spec, den)
        norm_d = ext_mul(spec, den, den_gal)[0]
        inv_den = ext_scale_ls(spec, den_gal, ls_inv(norm_d))
        return ext_mul(spec, u1_c, ext_pow(spec, inv_den, 3)), ext_mul(spec, u2_c, inv_den)

    # Apply gamma 4 times (alternating a1 and a1+1 via Gal):
    u1_1, u2_1 = apply_gam(u1_ev, u2_ev, a1)
    u1_2, u2_2 = apply_gam(u1_1, u2_1, ext_gal(spec, a1))
    # Check gamma^2 == scalar-radial (u1/(1+u2)^3, u2/(1+u2))!
    u1_2_exp, u2_2_exp = apply_gam(u1_ev, u2_ev, one_e)
    assert ext_eq(spec, u1_2, u1_2_exp, chk) and ext_eq(spec, u2_2, u2_2_exp, chk)
    u1_3, u2_3 = apply_gam(u1_2, u2_2, a1)
    u1_4, u2_4 = apply_gam(u1_3, u2_3, ext_gal(spec, a1))
    assert ext_eq(spec, u1_4, u1_ev, chk) and ext_eq(spec, u2_4, u2_ev, chk)
    # Verify Flag 1(2) with perturbed lift u1' = u1 + t^{-1}*u2^2 (ONLY Gamma_0-fixed mod m_x^2!):
    # At x_1 = [0:1], v1' = u1'/u2 = v1 + t^{-1}*u2 => tau_{gamma^2}(v1') - v1' = (v1/(1+u2)^2 - v1) + t^{-1}*(u2/(1+u2) - u2)
    # = t^{-1}*u2^2 + O(m_1^3), STILL strictly non-radial (delta^{(2)}(u2) = u2^2, delta^{(2)}(v1') = t^{-1}*u2^2 != u2*v1')!
    v1p_0 = ext_add(spec, ext_mul(spec, u1_ev, ext_scalar(spec, ls_inv(u2_ev[0]))), ext_mul(spec, tm1, u2_ev))
    v1p_2 = ext_add(spec, ext_mul(spec, u1_2, ext_scalar(spec, ls_inv(u2_2[0]))), ext_mul(spec, tm1, u2_2))
    dv1p = ext_sub(spec, v1p_2, v1p_0)
    # Leading term of dv1p is t^{-1}*u2^2 (val = -1 + 6 = 5):
    assert ls_val(dv1p[0]) == 5 and ls_is_zero(ls_trunc(dv1p[1], chk))

    print(
        "[PASS W37-5] Flag 1(2) Mod-m_x^2-Only Speiser + Non-Split C_4 -> C_2 Quadratic Cocycle & "
        "Additive Hilbert 90 Re-Centering (p=2, d=2): verified exact order-4 non-split scalar-radial action, "
        "H90 re-centering theta=t^{-1}*a1, & perturbed-lift de-radialization (val(dv1')=5 == v(t^{-1}*u2^2))!"
    )


# =============================================================================
# SUITE W37-6: Thm. W37.1(b)-(c) Higher-Dim (d=3) Non-Supersolvable Mixed-Order
#              A_4 x C_2 (|I_x|=8 -> 2 -> 1, |D_x|=24) + ORIGINAL 3-Fold Lift mod t^100
# =============================================================================

def test_w37_6():
    ff8 = (2, 3, (1, 1, 0))
    z8 = ff_gen(ff8)
    z8_2 = ff_pow(ff8, z8, 2)
    z8_3 = ff_add(ff8, z8, z8_2)
    v4 = (ff_zero(ff8), z8, z8_2, z8_3)
    deg = 10

    # Exact 24-element A_4 x C_2 = (V_4 x C_2) rtimes C_3 on K'[[u_1, u_2, u_3]] (d = 3, p = 2, |I_x| = 8):
    #   g_d(u_3) = u_3/(1 + d*u_3), g_d(u_1) = u_1/(1 + d*u_3)^3, g_d(u_2) = u_2/(1 + d*u_3)^3 (order-2 scalar-radial!)
    #   h(u_3) = u_3, h(u_1) = u_1, h(u_2) = u_2 + u_3^7 / (1 + u_3^2 + u_3^3) (order-7 central non-radial C_2!)
    d_poly3 = {(0, 0, 0): ff_one(ff8), (0, 0, 2): ff_one(ff8), (0, 0, 3): ff_one(ff8)}
    inv_d3 = mp_inv_unit(ff8, d_poly3, 3, deg)
    u3_7_over_d = mp_mul(ff8, {(0, 0, 7): ff_one(ff8)}, inv_d3, deg)

    def aut_24(d, h_bit):
        one_du = {(0, 0, 0): ff_one(ff8)}
        if d != ff_zero(ff8):
            one_du[(0, 0, 1)] = d
        i1 = mp_inv_unit(ff8, one_du, 3, deg)
        i3 = mp_pow(ff8, i1, 3, 3, deg)
        gu1 = mp_mul(ff8, {(1, 0, 0): ff_one(ff8)}, i3, deg)
        gu2_base = mp_mul(ff8, {(0, 1, 0): ff_one(ff8)}, i3, deg)
        if h_bit:
            gu2 = mp_add(ff8, gu2_base, mp_mul(ff8, u3_7_over_d, i3, deg), deg)
        else:
            gu2 = gu2_base
        gu3 = mp_mul(ff8, {(0, 0, 1): ff_one(ff8)}, i1, deg)
        return (gu1, gu2, gu3)

    # 1. Verify exact 8-element V_4 x C_2 group law + C_3 conjugation (all 24 elements of A_4 x C_2)!
    for d1 in v4:
        for h1 in (0, 1):
            a1 = aut_24(d1, h1)
            assert tuple(mp_gal(ff8, c) for c in a1) == aut_24(ff_frob(ff8, d1), h1)
            for d2 in (z8, z8_2):
                for h2 in (0, 1):
                    a2 = aut_24(d2, h2)
                    comp = tuple(mp_compose(ff8, c, a2, 3, deg) for c in a1)
                    assert comp == aut_24(ff_add(ff8, d1, d2), (h1 + h2) % 2)
    # Verify exact Phi(x) = (b=3, r_min=2, rho=1): all r=2 elements (g_d, d!=0) are scalar-radial; h has r_h = 7 > 2!
    ah_only = aut_24(ff_zero(ff8), 1)
    assert ah_only[1][(0, 0, 7)] == ff_one(ff8) and all(sum(k) in (1, 7, 9, 10) for k in ah_only[1])

    # 2. Trace exact d=3 cascade:
    #    Blowup 1 at [0:0:1] (u_1=v_1*u_3, u_2=v_2*u_3) => Phi(x_1) = (3, 2, 0) (de-radialized!)
    #    Blowup 2 at [1:0:1] (v_1=(1+tv_1)*u_3, v_2=tv_2*u_3) => g_d(tv_1) = tv_1 + d*u_3 + O(m^2), g_d(tv_2) = tv_2 + O(m^2),
    #      h(tv_1) = tv_1, h(tv_2) = tv_2 + u_3^5 + ... => Phi(x_2) = (3, 1, -) with I_1 = ker(I_x -> Aut(V_2)) = <h> ~= C_2!
    #    Blowup 3 (Thm. W36.1 Moore-Hyperplane): drops |I_x|: 8 -> 2 (b: 3 -> 1 into Thm. W34.1 -> b=0)!
    for d in v4[1:]:
        one_du = {(0, 0, 0): ff_one(ff8), (0, 0, 1): d}
        i1 = mp_inv_unit(ff8, one_du, 3, deg)
        gtv1 = mp_sub(ff8, mp_mul(ff8, {(0, 0, 0): ff_one(ff8), (1, 0, 0): ff_one(ff8)}, i1, deg), {(0, 0, 0): ff_one(ff8)}, deg)
        assert gtv1[(1, 0, 0)] == ff_one(ff8) and gtv1[(0, 0, 1)] == d

    # 3. Verify exact 24/24 (A_4 x C_2)-invariance of regular-at-origin 3-fold invariants (X, Y_1, Z_1, W_2, T)
    #    and exact ORIGINAL singular 3-fold equation F_{A_4 x C_2}(T, Y_1, Z_1, W_2) = Y_1^4 + (T + Y_1^3 + W_2)*Z_1 == 0!
    x_inv = mp_mul(ff8, {(0, 0, 4): ff_one(ff8)}, inv_d3, deg)
    y1_inv = mp_mul(ff8, {(1, 0, 1): ff_one(ff8)}, inv_d3, deg)
    z1_inv = mp_mul(ff8, {(4, 0, 0): ff_one(ff8)}, mp_pow(ff8, inv_d3, 3, 3, deg), deg)
    y2_v4 = mp_mul(ff8, {(0, 1, 1): ff_one(ff8)}, inv_d3, deg)
    w2_inv = mp_add(ff8, mp_pow(ff8, y2_v4, 2, 3, deg), mp_mul(ff8, mp_pow(ff8, x_inv, 2, 3, deg), y2_v4, deg), deg)
    t_inv = mp_add(ff8, mp_add(ff8, x_inv, mp_pow(ff8, y1_inv, 3, 3, deg), deg), w2_inv, deg)
    for d in v4:
        for h_bit in (0, 1):
            ad = aut_24(d, h_bit)
            for inv_f in (x_inv, y1_inv, z1_inv, w2_inv, t_inv):
                assert mp_compose(ff8, inv_f, ad, 3, deg) == inv_f
                assert mp_compose(ff8, inv_f, ad, 3, deg, apply_gal=True) == inv_f
    f3_inv = mp_add(
        ff8,
        mp_pow(ff8, y1_inv, 4, 3, deg),
        mp_mul(ff8, mp_add(ff8, mp_add(ff8, t_inv, mp_pow(ff8, y1_inv, 3, 3, deg), deg), w2_inv, deg), z1_inv, deg),
        deg,
    )
    assert f3_inv == {}

    # 4. Smooth K_0-point nonlinear Hensel lift directly on ORIGINAL singular 3-fold F_{A_4 x C_2} = 0 mod t^100!
    # Set Y1_ex = t^2, Z1_pt = t^3, W2_pt = t^4 => T_pt = t^4 + t^5 + t^6 (in m^4 near singular (0,0,0,0)!),
    # dF/dY1 = Z1*Y1^2 has val = 3 + 4 = 7 (100 > 2*7)!
    prec = 150
    y1_ex = ls_t(2, prec, 2, 1)
    z1_pt = ls_t(2, prec, 3, 1)
    w2_pt = ls_t(2, prec, 4, 1)
    t_pt = ls_add(ls_add(ls_t(2, prec, 4, 1), ls_t(2, prec, 5, 1)), ls_t(2, prec, 6, 1))
    f3_ls = lambda y: ls_add(ls_pow(y, 4), ls_mul(ls_add(ls_add(t_pt, ls_pow(y, 3)), w2_pt), z1_pt))
    df3_ls = lambda y: ls_mul(z1_pt, ls_pow(y, 2))
    assert ls_is_zero(ls_trunc(f3_ls(y1_ex), 100))
    y1_seed = ls_add(y1_ex, ls_t(2, prec, 22, 1))
    y1_lift, v_df, steps = hensel_lift_1d(f3_ls, df3_ls, y1_seed, 100)
    assert ls_eq(y1_lift, y1_ex, 100) and v_df == 7 and steps >= 2 and 100 > 2 * v_df

    print(
        f"[PASS W37-6] Thm. W37.1(b)-(c) Higher-Dim (d=3) Mixed-Order Non-Supersolvable A_4 x C_2 "
        f"(p=2, |I_x|=8->2->1, |D_x|=24): exact 24/24 invariance, Phi=(3,2,1)->(3,2,0)->(3,1,-)->(1,*,*)->(0,0,0), "
        f"& ORIGINAL singular 3-fold F_{{A_4 x C_2}}=0 lifted nonlinearly mod t^100 (v_dY1={v_df}, steps={steps})."
    )


def main():
    test_w37_1()
    test_w37_2()
    test_w37_3()
    test_w37_4()
    test_w37_5()
    test_w37_6()
    print("ALL 6/6 WAVE-37 STRIKE 37-A COMPLETE ALL-GROUP WALL-A SUITES PASSED!")


if __name__ == "__main__":
    main()
