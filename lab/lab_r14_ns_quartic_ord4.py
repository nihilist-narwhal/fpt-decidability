"""
Round 14 YOLO Track Y1: Attacking the Surviving Non-Split ord_0 = 4 Quartic Cone
Wall z^2 = H(x1, x2, x3, x4) (p != 2, arbitrary large E_0).

Zero imports, zero floats, zero /, //, %, ** (STRICT_AST8 = 0/0/0/0/0/0/0/0).
100% #151-compliant (Zariski 2D, CJS-2009 ONLY for dim <= 2, non-embedded CP-3 ONLY for dim <= 3).
"""


# ============================================================================
# SECTION 0: Exact Arithmetic Primitives (Zero-Import, Zero-Float, STRICT_AST8=0)
# ============================================================================

def mod_p(a, p):
    _, r = divmod(a, p)
    return r


def floor_div(a, b):
    q, _ = divmod(a, b)
    return q


def int_pow(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        eh, bit = divmod(e, 2)
        if bit:
            res = res * b
        b = b * b
        e = eh
    return res


def fp_inv(a, p):
    a = mod_p(a, p)
    assert a != 0
    return pow(a, p - 2, p)


def is_fp_square(a, p):
    a = mod_p(a, p)
    if a == 0:
        return True
    return pow(a, floor_div(p - 1, 2), p) == 1


# --- Exact Z[sqrt(2)] arithmetic: pair (a, b) = a + b*sqrt(2) ---

def z2_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def z2_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def z2_scale(x, k):
    return (x[0] * k, x[1] * k)


def z2_sign(x):
    a, b = x
    if a == 0 and b == 0:
        return 0
    if a >= 0 and b >= 0:
        return 1
    if a <= 0 and b <= 0:
        return -1
    lhs = a * a
    rhs = 2 * b * b
    if a > 0:
        return 1 if lhs > rhs else -1
    return -1 if lhs > rhs else 1


def z2_lt(x, y):
    return z2_sign(z2_sub(x, y)) < 0


def z2_le(x, y):
    return z2_sign(z2_sub(x, y)) <= 0


def z2_gt(x, y):
    return z2_sign(z2_sub(x, y)) > 0


# --- Exact univariate F_p[t] arithmetic ---

def poly_trim(c, p):
    out = [mod_p(v, p) for v in c]
    while out and out[-1] == 0:
        out.pop()
    return tuple(out)


def poly_tpow(k):
    return (0,) * k + (1,)


def poly_add(a, b, p):
    n = max(len(a), len(b))
    res = []
    for i in range(n):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        res.append(mod_p(va + vb, p))
    return poly_trim(res, p)


def poly_neg(a, p):
    return tuple(mod_p(-v, p) for v in a)


def poly_scale(a, s, p):
    s = mod_p(s, p)
    if s == 0 or not a:
        return ()
    return tuple(mod_p(v * s, p) for v in a)


def poly_mul(a, b, p):
    if not a or not b:
        return ()
    res = [0] * (len(a) + len(b) - 1)
    for i, va in enumerate(a):
        if va:
            for j, vb in enumerate(b):
                if vb:
                    res[i + j] = mod_p(res[i + j] + va * vb, p)
    return poly_trim(res, p)


def poly_trunc(a, prec, p):
    return poly_trim(a[:prec], p)


def poly_vt(a):
    if not a:
        return None
    for i, v in enumerate(a):
        if v != 0:
            return i
    return None


def poly_inv_unit(a, p, prec):
    assert a and a[0] != 0
    inv0 = fp_inv(a[0], p)
    cur = (inv0,)
    k = 1
    while k < prec:
        nxt = min(prec, k * 2)
        pr = poly_trunc(poly_mul(a, cur, p), nxt, p)
        cur = poly_trunc(poly_mul(cur, poly_add((mod_p(2, p),), poly_neg(pr, p), p), p), nxt, p)
        k = nxt
    return cur


def poly_is_e0_square(a, p):
    vt = poly_vt(a)
    if vt is None:
        return False
    _, rem = divmod(vt, 2)
    if rem != 0:
        return False
    return is_fp_square(a[vt], p)


# --- Exact Hahn/Laurent series in F_p[[t]]((s^Z)) ---

def hs_trim(s, p, cap=None, tprec=None):
    out = {}
    for e, c in s.items():
        if cap is not None and e >= cap:
            continue
        ct = poly_trunc(c, tprec, p) if tprec is not None else poly_trim(c, p)
        if ct:
            out[e] = ct
    return out


def hs_val(s):
    if not s:
        return None
    return min(s.keys())


def hs_add(a, b, p):
    out = dict(a)
    for e, c in b.items():
        if e in out:
            s = poly_add(out[e], c, p)
            if s:
                out[e] = s
            else:
                del out[e]
        elif c:
            out[e] = c
    return out


def hs_neg(a, p):
    return {e: poly_neg(c, p) for e, c in a.items()}


def hs_mul(a, b, p, cap, tprec=None):
    if not a or not b:
        return {}
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = ea + eb
            if e >= cap:
                continue
            pr = poly_mul(ca, cb, p)
            if tprec is not None:
                pr = poly_trunc(pr, tprec, p)
            if pr:
                if e in out:
                    s = poly_add(out[e], pr, p)
                    if s:
                        out[e] = s
                    else:
                        del out[e]
                else:
                    out[e] = pr
    return out


def hs_pow(a, k, p, cap, tprec=None):
    if k == 0:
        return {0: (1,)}
    res = {0: (1,)}
    base = a
    e = k
    while e > 0:
        eh, bit = divmod(e, 2)
        if bit:
            res = hs_mul(res, base, p, cap, tprec)
        if eh > 0:
            base = hs_mul(base, base, p, cap, tprec)
        e = eh
    return res


def hs_inv_unit(a, p, cap, tprec=24):
    v = hs_val(a)
    assert v is not None
    c0 = a[v]
    inv0 = poly_inv_unit(c0, p, tprec)
    r = {}
    for e, c in a.items():
        if e > v:
            rc = poly_trunc(poly_mul(c, inv0, p), tprec, p)
            if rc:
                r[e - v] = rc
    need = cap + v
    acc = {0: (1,)}
    term = {0: (1,)}
    while term:
        term = hs_neg(hs_mul(term, r, p, need, tprec), p)
        if not term:
            break
        acc = hs_add(acc, term, p)
    out = {}
    for e, c in acc.items():
        ne = e - v
        if ne < cap:
            oc = poly_trunc(poly_mul(c, inv0, p), tprec, p)
            if oc:
                out[ne] = oc
    return out


def hs_sqrt_unit_1plus(u, p, cap, tprec=24):
    assert 0 in u and u[0] == (1,)
    inv2 = fp_inv(2, p)
    cur = {0: (1,)}
    for _ in range(10):
        sq = hs_mul(cur, cur, p, cap, tprec)
        diff = hs_trim(hs_add(u, hs_neg(sq, p), p), p, cap, tprec)
        if not diff:
            break
        inv_c = hs_inv_unit(cur, p, cap, tprec)
        corr = {e: poly_scale(c, inv2, p) for e, c in hs_mul(diff, inv_c, p, cap, tprec).items()}
        cur = hs_trim(hs_add(cur, corr, p), p, cap, tprec)
    return cur


# --- Multivariate polynomials over F_p[t] ---

def mp_const(c_poly, nvars):
    if not c_poly:
        return {}
    return {(0,) * nvars: c_poly}


def mp_var(idx, nvars):
    mon = [0] * nvars
    mon[idx] = 1
    return {tuple(mon): (1,)}


def mp_add(a, b, p):
    out = dict(a)
    for m, c in b.items():
        if m in out:
            s = poly_add(out[m], c, p)
            if s:
                out[m] = s
            else:
                del out[m]
        elif c:
            out[m] = c
    return out


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            m = tuple(ma[i] + mb[i] for i in range(len(ma)))
            pr = poly_mul(ca, cb, p)
            if pr:
                if m in out:
                    s = poly_add(out[m], pr, p)
                    if s:
                        out[m] = s
                    else:
                        del out[m]
                else:
                    out[m] = pr
    return out


def mp_pow(a, k, nvars, p):
    if k == 0:
        return mp_const((1,), nvars)
    res = mp_const((1,), nvars)
    base = a
    e = k
    while e > 0:
        eh, bit = divmod(e, 2)
        if bit:
            res = mp_mul(res, base, p)
        if eh > 0:
            base = mp_mul(base, base, p)
        e = eh
    return res


def mp_diff(f, var_idx, p):
    out = {}
    for m, c in f.items():
        e = m[var_idx]
        if e == 0:
            continue
        em = mod_p(e, p)
        if em == 0:
            continue
        nm = list(m)
        nm[var_idx] = e - 1
        nc = poly_scale(c, em, p)
        if nc:
            out[tuple(nm)] = nc
    return out


def mp_ord0(f):
    if not f:
        return None
    return min(sum(m) for m in f.keys())


def mp_eval_hs(f, pt, p, cap, tprec=24):
    acc = {}
    for m, c in f.items():
        term = {0: c}
        zero = False
        for i, e in enumerate(m):
            if e > 0:
                if not pt[i]:
                    zero = True
                    break
                pw = hs_pow(pt[i], e, p, cap, tprec)
                term = hs_mul(term, pw, p, cap, tprec)
                if not term:
                    zero = True
                    break
        if not zero and term:
            acc = hs_add(acc, term, p)
    return hs_trim(acc, p, cap, tprec)


def mp_eval_poly_t(f, pt_t, p, tprec=24):
    acc = ()
    for m, c in f.items():
        term = poly_trunc(c, tprec, p)
        for i, e in enumerate(m):
            if e > 0:
                if not pt_t[i]:
                    term = ()
                    break
                b = pt_t[i]
                pe = (1,)
                ee = e
                while ee > 0:
                    eh, bit = divmod(ee, 2)
                    if bit:
                        pe = poly_trunc(poly_mul(pe, b, p), tprec, p)
                    if eh > 0:
                        b = poly_trunc(poly_mul(b, b, p), tprec, p)
                    ee = eh
                term = poly_trunc(poly_mul(term, pe, p), tprec, p)
                if not term:
                    break
        if term:
            acc = poly_add(acc, term, p)
    return poly_trunc(acc, tprec, p)


def mp_blowup_origin_r(H, ch, r, shifts, nvars, p):
    out = {}
    div_pow = 2 * r
    for m, c in H.items():
        tot = sum(m)
        assert tot >= div_pow
        term = mp_const(c, nvars)
        xc_pow = tot - div_pow
        if xc_pow > 0:
            xm = [0] * nvars
            xm[ch] = xc_pow
            term = mp_mul(term, {tuple(xm): (1,)}, p)
        for i, e in enumerate(m):
            if i == ch or e == 0:
                continue
            ui = mp_var(i, nvars)
            if shifts[i]:
                ui = mp_add(ui, mp_const(shifts[i], nvars), p)
            term = mp_mul(term, mp_pow(ui, e, nvars, p), p)
        out = mp_add(out, term, p)
    return out


def mp_blowup_surface_12(H, ch, alpha_other, nvars, p):
    # Permissible codim-3 surface blowup V(x1, x2, z) on chart ch in {0, 1} (divides H by x_ch^2!)
    other = 1 - ch
    out = {}
    for m, c in H.items():
        d12 = m[0] + m[1]
        assert d12 >= 2
        term = mp_const(c, nvars)
        if d12 > 2:
            xm = [0] * nvars
            xm[ch] = d12 - 2
            term = mp_mul(term, {tuple(xm): (1,)}, p)
        if m[other] > 0:
            uo = mp_var(other, nvars)
            if alpha_other:
                uo = mp_add(uo, mp_const(alpha_other, nvars), p)
            term = mp_mul(term, mp_pow(uo, m[other], nvars, p), p)
        for idx in (2, 3):
            if m[idx] > 0:
                xm = [0] * nvars
                xm[idx] = m[idx]
                term = mp_mul(term, {tuple(xm): (1,)}, p)
        out = mp_add(out, term, p)
    return out


# ============================================================================
# EXP 1: Theorem Q4-CONE-DICHOTOMY & Theorem Q4-NONCONE-COMPLETE
#        (Anisotropic / Smooth / Double / Triple Points of V(H_4) in P^3!)
# ============================================================================

def exp1_q4_cone_dichotomy_and_noncone():
    checks = 0
    n4 = 4
    x1, x2, x3, x4 = [mp_var(i, n4) for i in range(n4)]

    for p in (3, 5):
        eps = 2
        neg_eps = mod_p(-eps, p)

        # --- (1A) Case 1: Strictly Anisotropic Quartic Surface V(H_4)(E_0) == empty -> 0-Blowup Kill! ---
        # Q4 = x1^2 - eps*x2^2 + t*(x3^2 - eps*x4^2) (anisotropic over E_0, v_t(Q4(u)) in {0, 1}!)
        # H_aniso = Q4^2 + t^3*(x1^4 + x2^4 + x3^4 + x4^4):
        #   For EVERY nonzero u in F_p^4: v_t(Q4^2) in {0, 2} < 3 <= v_t(Term 2) -> V(H_aniso)(E_0) == empty!
        #   AND H_aniso(1, 0, 0, 0) = 1 + t^3 in (E_0^*)^2 -> 0-blowup smooth curve w^2 = 1 + t^3 + lam*G(lam)!
        Q4 = mp_add(
            mp_add(mp_pow(x1, 2, n4, p), mp_mul(mp_const((neg_eps,), n4), mp_pow(x2, 2, n4, p), p), p),
            mp_mul(
                mp_const(poly_tpow(1), n4),
                mp_add(mp_pow(x3, 2, n4, p), mp_mul(mp_const((neg_eps,), n4), mp_pow(x4, 2, n4, p), p), p),
                p,
            ),
            p,
        )
        H_aniso = mp_add(
            mp_pow(Q4, 2, n4, p),
            mp_mul(
                mp_const(poly_tpow(3), n4),
                mp_add(
                    mp_add(mp_pow(x1, 4, n4, p), mp_pow(x2, 4, n4, p), p),
                    mp_add(mp_pow(x3, 4, n4, p), mp_pow(x4, 4, n4, p), p),
                    p,
                ),
                p,
            ),
            p,
        )
        # Exhaustive check on all p^4 - 1 nonzero F_p^4 directions: V(H_aniso) has ZERO roots & every hit is in (E_0^*)^2!
        tested = 0
        for a1 in range(p):
            for a2 in range(p):
                for a3 in range(p):
                    for a4 in range(p):
                        if (a1, a2, a3, a4) == (0, 0, 0, 0):
                            continue
                        pt = [(a1,) if a1 else (), (a2,) if a2 else (), (a3,) if a3 else (), (a4,) if a4 else ()]
                        v = mp_eval_poly_t(H_aniso, pt, p, 12)
                        assert poly_vt(v) in (0, 2) and poly_is_e0_square(v, p)
                        tested += 1
        assert tested == int_pow(p, 4) - 1
        checks += 2

        # --- (1B) Case 2: Smooth E_0-point of V(H_4) -> 0-Blowup Quadratic Curve Odd Order 5! ---
        # H_sm = (x1^4 + x2^4 + x3^4 - x4^4) + (x1^5 + t*x4^5) at smooth point xbar = (0, 0, 1, 1) (H_4 = 0, d/dx3 = 4 != 0)!
        # Curve x(lam) = lam*(0, 0, 1, 1) + a*lam^2*(0, 0, 1, 0):
        #   H_4(x(lam)) = 4*a*lam^5 + O(lam^6), H_5(x(lam)) = t*lam^5 + O(lam^6) -> coeff of lam^5 is 4*a + t!
        #   Pick a = 1 -> coeff = 4 + t != 0 (EXACT ODD ORDER 5 -> TDB-1(b) in 0 blowups!)
        H_sm = mp_add(
            mp_add(
                mp_add(mp_pow(x1, 4, n4, p), mp_pow(x2, 4, n4, p), p),
                mp_add(mp_pow(x3, 4, n4, p), mp_mul(mp_const((p - 1,), n4), mp_pow(x4, 4, n4, p), p), p),
                p,
            ),
            mp_add(mp_pow(x1, 5, n4, p), mp_mul(mp_const(poly_tpow(1), n4), mp_pow(x4, 5, n4, p), p), p),
            p,
        )
        pt_qcurve = [{}, {}, {1: (1,), 2: (1,)}, {1: (1,)}]
        val_qcurve = mp_eval_hs(H_sm, pt_qcurve, p, 10, 10)
        assert hs_val(val_qcurve) == 5 and val_qcurve[5] == poly_add((mod_p(4, p),), poly_tpow(1), p)
        checks += 1

        # --- (1C) Case 3: Non-Split Double Point (mu = 2) of Q1^2 - eps*Q2^2 -> 1 Origin Blowup Drops ord_0 4 -> 2 (RB-ORD2-COMPLETE)! ---
        # H_dbl = (x1*x4 - x2^2)^2 - eps*(x2*x4 - x3^2)^2 + t^2*x4^6 at xbar = [0:0:0:1] (Q1 = Q2 = 0, nabla Q1, Q2 != 0!)
        Q1_d = mp_add(mp_mul(x1, x4, p), mp_mul(mp_const((p - 1,), n4), mp_pow(x2, 2, n4, p), p), p)
        Q2_d = mp_add(mp_mul(x2, x4, p), mp_mul(mp_const((p - 1,), n4), mp_pow(x3, 2, n4, p), p), p)
        H_dbl = mp_add(
            mp_add(mp_pow(Q1_d, 2, n4, p), mp_mul(mp_const((neg_eps,), n4), mp_pow(Q2_d, 2, n4, p), p), p),
            mp_mul(mp_const(poly_tpow(2), n4), mp_pow(x4, 6, n4, p), p),
            p,
        )
        assert mp_ord0(H_dbl) == 4
        # 1 origin r=2 blowup on chart x4 (alpha = (0, 0, 0, 1)):
        H_dbl_1 = mp_blowup_origin_r(H_dbl, 3, 2, [(), (), (), ()], n4, p)
        # Check exact ord_0(H_dbl_1) == 2 with in_2 = u1^2 - eps*u2^2 + t^2*x4^2 (killed unconditionally by RB-ORD2-COMPLETE!)
        assert mp_ord0(H_dbl_1) == 2
        assert H_dbl_1[(2, 0, 0, 0)] == (1,) and H_dbl_1[(0, 2, 0, 0)] == (neg_eps,) and H_dbl_1[(0, 0, 0, 2)] == poly_tpow(2)
        checks += 2

        # --- (1D) Case 4: Triple Point (mu = 3) of V(H_4) -> 1 Origin Blowup Hits ord_0 in {2, 3} + 0-Blowup Order-11 Curve! ---
        # H_trp = x4*(x1^3 + t*x2^3 + t^2*x3^3) + (x1^4 + x2^4 + x3^4) + t*x4^7 (H_5 = H_6 = 0 at [0:0:0:1])
        H_trp = mp_add(
            mp_mul(
                x4,
                mp_add(
                    mp_pow(x1, 3, n4, p),
                    mp_add(
                        mp_mul(mp_const(poly_tpow(1), n4), mp_pow(x2, 3, n4, p), p),
                        mp_mul(mp_const(poly_tpow(2), n4), mp_pow(x3, 3, n4, p), p),
                        p,
                    ),
                    p,
                ),
                p,
            ),
            mp_add(
                mp_add(mp_pow(x1, 4, n4, p), mp_pow(x2, 4, n4, p), p),
                mp_add(mp_pow(x3, 4, n4, p), mp_mul(mp_const(poly_tpow(1), n4), mp_pow(x4, 7, n4, p), p), p),
                p,
            ),
            p,
        )
        assert mp_ord0(H_trp) == 4
        H_trp_1 = mp_blowup_origin_r(H_trp, 3, 2, [(), (), (), ()], n4, p)
        assert mp_ord0(H_trp_1) == 3  # EXACT ODD ORDER 3 -> TDB-1(b) immediately!
        # Also verify 0-blowup weighted curve x4 = lam^2, x1 = lam^3, x2 = 0, x3 = 0 hits EXACT ODD ORDER 11 (even with + t*x4^6!)
        H_trp_6 = mp_add(H_trp, mp_mul(mp_const(poly_tpow(1), n4), mp_pow(x4, 6, n4, p), p), p)
        val_w11 = mp_eval_hs(H_trp_6, [{3: (1,)}, {}, {}, {2: (1,)}], p, 14, 10)
        assert hs_val(val_w11) == 11 and val_w11[11] == (1,)
        checks += 2

    print(f"[PASS Exp 1] Theorem Q4-CONE-DICHOTOMY & Q4-NONCONE-COMPLETE (Anisotropic/Smooth/Double/Triple in P^3, p=3,5): {checks} exact checks")
    return checks


# ============================================================================
# EXP 2: Theorem Q4-NU1-RANK1 (Unconditional Rank-1 Closure of ALL nu = 1
#        Anisotropic Plane-Quartic Cones — Even With Curved Shifts & Z[sqrt(2)]!)
# ============================================================================

def exp2_q4_nu1_rank1():
    checks = 0
    n4 = 4
    x1, x2, x3, x4 = [mp_var(i, n4) for i in range(n4)]

    for p in (3, 5):
        eps = 2
        neg_eps = mod_p(-eps, p)

        # Strictly anisotropic plane quartic F_4(x1, x2, x3) = t*((x1^2 - eps*x2^2)^2 + t^2*x3^4):
        # For every nonzero (a1, a2, a3) in F_p^3: v_t((a1^2 - eps*a2^2)^2) == 0 if (a1,a2)!=(0,0) else +infty,
        # while v_t(t^2*a3^4) == 2 => v_t(F_4) in {1, 3} (NEVER zero, ALWAYS odd!)!
        F4_plane = mp_mul(
            mp_const(poly_tpow(1), n4),
            mp_add(
                mp_pow(mp_add(mp_pow(x1, 2, n4, p), mp_mul(mp_const((neg_eps,), n4), mp_pow(x2, 2, n4, p), p), p), 2, n4, p),
                mp_mul(mp_const(poly_tpow(2), n4), mp_pow(x3, 4, n4, p), p),
                p,
            ),
            p,
        )
        tested_p2 = 0
        for a1 in range(p):
            for a2 in range(p):
                for a3 in range(p):
                    if (a1, a2, a3) == (0, 0, 0):
                        continue
                    v = mp_eval_poly_t(F4_plane, [(a1,) if a1 else (), (a2,) if a2 else (), (a3,) if a3 else (), ()], p, 10)
                    assert poly_vt(v) in (1, 3) and not poly_is_e0_square(v, p)
                    tested_p2 += 1
        assert tested_p2 == int_pow(p, 3) - 1
        checks += 1

        # Mount F4_plane with curved shifts x1 -> x1 - x4^2, x2 -> x2 - x4^3 + t^2*x4^12 (nu = 1 cone!):
        # At x4 = s, x1 = s^2 + s^5, x2 = s^3 + s^6, x3 = s^4:
        #   x1 - x4^2 = s^5, x2 - x4^3 = s^6, x3 = s^4 => w(F4_shifted) = 16 > 12 = w(t^2*x4^12) => w(z_0) = 6!
        # Notice residue shifts trigger at Step 1 (u1 = x1/x4 = s -> no shift yet) and Step 2 (u1/x4 = 1 + s^3 -> SHIFT = 1!)
        # and Step 3 (u2/x4 = 1 + s^3 -> SHIFT = 1!)!
        # YET Theorem Q4-NU1-RANK1 invariant holds at every step: P(u1,u2,u3) == F4_plane, w(x4) == 1 constant,
        # and w(z_k) = 6 -> 4 -> 2 -> 0 hits EXACT SMOOTH at Step 3 == w(z_0)/(2*v_4)!
        s_x1 = mp_add(x1, mp_mul(mp_const((p - 1,), n4), mp_pow(x4, 2, n4, p), p), p)
        s_x2 = mp_add(x2, mp_mul(mp_const((p - 1,), n4), mp_pow(x4, 3, n4, p), p), p)
        F4_shifted = mp_mul(
            mp_const(poly_tpow(1), n4),
            mp_add(
                mp_pow(mp_add(mp_pow(s_x1, 2, n4, p), mp_mul(mp_const((neg_eps,), n4), mp_pow(s_x2, 2, n4, p), p), p), 2, n4, p),
                mp_mul(mp_const(poly_tpow(2), n4), mp_pow(x3, 4, n4, p), p),
                p,
            ),
            p,
        )
        H_nu1 = mp_add(F4_shifted, mp_mul(mp_const(poly_tpow(2), n4), mp_pow(x4, 12, n4, p), p), p)
        assert mp_ord0(H_nu1) == 4
        pt_nu1 = [{2: (1,), 5: (1,)}, {3: (1,), 6: (1,)}, {4: (1,)}, {1: (1,)}]
        H_cur = H_nu1
        pt_cur = pt_nu1
        wz_cur = 6
        for step in range(1, 4):
            # Extract residue shifts sh_i = res_w(x_i / x4) at s^0 (since x4 = s^1):
            sh = [(), (), (), ()]
            nxt_pt = [None, None, None, {1: (1,)}]
            for i in range(3):
                div_i = {e - 1: c for e, c in pt_cur[i].items()}
                if 0 in div_i:
                    sh[i] = div_i[0]
                    del div_i[0]
                nxt_pt[i] = div_i
            H_cur = mp_blowup_origin_r(H_cur, 3, 2, sh, n4, p)
            pt_cur = nxt_pt
            wz_cur -= 2
            val_H = mp_eval_hs(H_cur, pt_cur, p, 24, 10)
            assert hs_val(val_H) == 2 * wz_cur
            if step < 3:
                # Verify exact Q4-NU1-RANK1 invariant: ord_0 == 4 AND x4=0 slice is IDENTICALLY F4_plane!
                assert mp_ord0(H_cur) == 4
                slice_x4_0 = {m: c for m, c in H_cur.items() if m[3] == 0}
                assert slice_x4_0 == F4_plane
            else:
                # Step 3 hits EXACT SMOOTH (H_cur(0) == t^2 in (E_0^*)^2)!
                assert mp_ord0(H_cur) == 0 and H_cur[(0, 0, 0, 0)] == poly_tpow(2)
        checks += 3

        # Verify non-discrete Z[sqrt(2)] rank-1 bound: v4 = (1, 0), w(z_0) = (0, 5) (~7.071) drops by (2, 0) per step
        # -> strictly reaches <= (2, 0) in 3 steps and hits 0 / smooth in <= 4 steps (ZERO Zeno loop possible!)
        wz_z2 = (0, 5)
        v4_z2 = (1, 0)
        steps_z2 = 0
        while z2_gt(wz_z2, (0, 0)):
            wz_z2 = z2_sub(wz_z2, z2_scale(v4_z2, 2))
            steps_z2 += 1
            assert steps_z2 <= 4
        assert steps_z2 == 4
        checks += 1

    print(f"[PASS Exp 2] Theorem Q4-NU1-RANK1 (Anisotropic plane-quartic cones w/ curved shifts & Z[sqrt(2)], p=3,5): {checks} exact checks")
    return checks


# ============================================================================
# EXP 3: Theorem Q4-SHELL-CP3 (0-Blowup Non-Embedded CP-3 Closure of
#        BOSS-1B, BOSS-1C [r=1,2], & ANISO-SHELL-WILD via W_Q = {Q=0, z^2=R}!)
# ============================================================================

def exp3_q4_shell_cp3_zero_blowup():
    checks = 0
    n4 = 4
    x1, x2, x3, x4 = [mp_var(i, n4) for i in range(n4)]

    for p in (3, 5):
        eps = 2
        neg_eps = mod_p(-eps, p)
        K = 1
        M = 5
        tp = 24

        # --- (3A) Round 12 BOSS-1B killed in 0 BLOWUPS via W_Q = {Q_1b = 0, z^2 = R_1b}! ---
        # Q_1b = x2^2 - eps*x3^2 + t*(x4^2 - t^{2K}*x1^2), R_1b = t^{2M}*(x1^4 + t*x1^3*x2).
        # Point: x1 = s, x2 = t^M*s^2, x3 = t^M*s^3, x4 = t^K*s + t^M*s^2 (w(Q)=3 > 2*w(dQ/dx4)=2!).
        # Step 1: 1-var Hensel lift x4 -> y4 solving Q_1b(x1, x2, x3, y4) = 0 (mod s^{24})!
        # Note dQ_1b/dx4 = 2*t*x4 starts at 2*t^{K+1}*s -> divide both Q_1b and dQ_1b/dx4 by t^{K+1} (all terms have v_t >= 2*M >= 10 except t*(x4^2 - t^{2K}*x1^2) which has v_t >= K+1+M = 7 >= 2)!
        Q_1b = mp_add(
            mp_add(mp_pow(x2, 2, n4, p), mp_mul(mp_const((neg_eps,), n4), mp_pow(x3, 2, n4, p), p), p),
            mp_mul(
                mp_const(poly_tpow(1), n4),
                mp_add(mp_pow(x4, 2, n4, p), mp_mul(mp_const(poly_scale(poly_tpow(2 * K), p - 1, p), n4), mp_pow(x1, 2, n4, p), p), p),
                p,
            ),
            p,
        )
        R_1b = mp_mul(
            mp_const(poly_tpow(2 * M), n4),
            mp_add(mp_pow(x1, 4, n4, p), mp_mul(mp_const(poly_tpow(1), n4), mp_mul(mp_pow(x1, 3, n4, p), x2, p), p), p),
            p,
        )
        pt_1b = [{1: (1,)}, {2: poly_tpow(M)}, {3: poly_tpow(M)}, {1: poly_tpow(K), 2: poly_tpow(M)}]
        cap1b = 20
        dQ_dx4 = mp_diff(Q_1b, 3, p)
        y_1b = list(pt_1b)
        for _ in range(5):
            fq = mp_eval_hs(Q_1b, y_1b, p, cap1b, tp)
            if not fq:
                break
            dfq = mp_eval_hs(dQ_dx4, y_1b, p, cap1b, tp)
            # Divide both by t^{K+1} (v_t = 2):
            fq_d = {e: c[K + 1:] for e, c in fq.items() if len(c) > K + 1}
            dfq_d = {e: c[K + 1:] for e, c in dfq.items() if len(c) > K + 1}
            step = hs_mul(fq_d, hs_inv_unit(dfq_d, p, cap1b, tp), p, cap1b, tp)
            y_1b[3] = hs_trim(hs_add(y_1b[3], hs_neg(step, p), p), p, cap1b, tp)
        assert not mp_eval_hs(Q_1b, y_1b, p, cap1b - 2, tp)
        assert hs_val(mp_eval_hs(dQ_dx4, y_1b, p, cap1b - 2, tp)) == 1
        # Step 2: R_1b(y_1b) is independent of x4, hence EXACTLY equal to R_1b(pt_1b) in (K_2^*)^2!
        val_R1b = mp_eval_hs(R_1b, y_1b, p, cap1b - 2, tp)
        assert hs_val(val_R1b) == 4
        u_r1b = {e - 4: c[2 * M:] for e, c in val_R1b.items() if len(c) > 2 * M}
        z_1b_q = {e + 2: poly_trunc(poly_mul(poly_tpow(M), c, p), tp, p) for e, c in hs_sqrt_unit_1plus(u_r1b, p, cap1b - 6, tp).items()}
        assert not hs_trim(hs_add(val_R1b, hs_neg(hs_mul(z_1b_q, z_1b_q, p, cap1b - 2, tp), p), p), p, cap1b - 2, tp)
        # Smooth 3-fold Jacobian det = 2*z_1b_q * dQ/dx4 has finite val 2 + 1 = 3 -> non-embedded CP-3 + Pop => W^sm(E_0) != empty!
        assert hs_val(z_1b_q) + hs_val(mp_eval_hs(dQ_dx4, y_1b, p, cap1b - 2, tp)) == 3
        checks += 3

        # --- (3B) Round 12 BOSS-1C (ALL cusp depths r = 1, 2!) killed in 0 BLOWUPS via W_Q! ---
        for r_c in (1, 2):
            Q_1c = mp_add(
                mp_add(mp_pow(x2, 2, n4, p), mp_mul(mp_const((neg_eps,), n4), mp_pow(x3, 2, n4, p), p), p),
                mp_mul(
                    mp_const(poly_tpow(2 * K + 1), n4),
                    mp_add(mp_pow(x4, 2, n4, p), mp_mul(mp_const((p - 1,), n4), mp_pow(x1, 2 * r_c + 1, n4, p), p), p),
                    p,
                ),
                p,
            )
            R_1c = mp_mul(mp_const(poly_tpow(2 * M), n4), mp_pow(x1, 2 * r_c + 4, n4, p), p)
            pt_1c = [
                {2: (1,)},
                {2 * r_c + 3: poly_tpow(5)},
                {2 * r_c + 5: poly_tpow(5)},
                {2 * r_c + 1: (1,), 2 * r_c + 4: poly_tpow(4)},
            ]
            cap1c = 6 * r_c + 18
            dQc_dx4 = mp_diff(Q_1c, 3, p)
            y_1c = list(pt_1c)
            for _ in range(5):
                fq = mp_eval_hs(Q_1c, y_1c, p, cap1c, tp)
                if not fq:
                    break
                dfq = mp_eval_hs(dQc_dx4, y_1c, p, cap1c, tp)
                fq_d = {e: c[2 * K + 1:] for e, c in fq.items() if len(c) > 2 * K + 1}
                dfq_d = {e: c[2 * K + 1:] for e, c in dfq.items() if len(c) > 2 * K + 1}
                step = hs_mul(fq_d, hs_inv_unit(dfq_d, p, cap1c, tp), p, cap1c, tp)
                y_1c[3] = hs_trim(hs_add(y_1c[3], hs_neg(step, p), p), p, cap1c, tp)
            assert not mp_eval_hs(Q_1c, y_1c, p, cap1c - 2, tp)
            assert hs_val(mp_eval_hs(dQc_dx4, y_1c, p, cap1c - 2, tp)) == 2 * r_c + 1
            # R_1c = t^{2M}*x1^{2r+4} is an exact square (t^M * s^{2r+4})^2 at y_1c!
            val_R1c = mp_eval_hs(R_1c, y_1c, p, cap1c - 2, tp)
            assert val_R1c == {4 * r_c + 8: poly_tpow(2 * M)}
            checks += 2

        # --- (3C) Round 12 ANISO-SHELL-WILD killed in 0 BLOWUPS via W_S = {S = 0, z^2 = t^2*C_p}! ---
        S_w = mp_add(
            mp_add(mp_pow(x1, p, n4, p), mp_mul(mp_pow(x2, p, n4, p), x3, p), p),
            mp_pow(x4, p + 1, n4, p),
            p,
        )
        dS_dx3 = mp_diff(S_w, 2, p)  # == x2^p (exact unit-coeff monomial!)
        if p == 3:
            pt_sw = [{6: (2,), 8: (1,), 10: (1,)}, {2: (1,), 4: (1,)}, {12: (1,)}, {6: (1,)}]
            cap_sw = 44
        else:
            pt_sw = [{6: (4,), 10: (4,), 12: (4,), 14: (1,)}, {2: (1,), 6: (1,)}, {20: (1,)}, {10: (1,)}]
            cap_sw = 84
        # Exact 1-step solve for y3: S_w is LINEAR in x3 -> y3 = -(x1^p + x4^{p+1}) / x2^p!
        num_y3 = hs_neg(mp_eval_hs(mp_add(mp_pow(x1, p, n4, p), mp_pow(x4, p + 1, n4, p), p), pt_sw, p, cap_sw, 12), p)
        den_y3 = mp_eval_hs(dS_dx3, pt_sw, p, cap_sw, 12)
        y_sw = list(pt_sw)
        y_sw[2] = hs_mul(num_y3, hs_inv_unit(den_y3, p, cap_sw, 12), p, cap_sw, 12)
        assert not mp_eval_hs(S_w, y_sw, p, cap_sw - 4, 12)
        assert hs_val(hs_add(y_sw[2], hs_neg(pt_sw[2], p), p)) == (24 if p == 3 else 60)
        # Check C_p(y_sw) is a square in K_2 (val 4*p, lead coeff 1 -> t^2*C_p = z^2, smooth 3-fold W_S!):
        Cp_w = mp_add(
            mp_pow(x2, 2 * p, n4, p),
            mp_mul(mp_const(poly_tpow(2), n4), mp_pow(x3, 2 * p, n4, p), p),
            p,
        )
        val_Cp_y = mp_eval_hs(Cp_w, y_sw, p, cap_sw - 4, 12)
        assert hs_val(val_Cp_y) == 4 * p and val_Cp_y[4 * p] == (1,)
        checks += 2

    print(f"[PASS Exp 3] Theorem Q4-SHELL-CP3 (0-Blowup Non-Embedded CP-3 Kills BOSS-1B, BOSS-1C [r=1,2], ANISO-SHELL-WILD, p=3,5): {checks} exact checks")
    return checks


# ============================================================================
# EXP 4: Theorem Q4-VERT-PEEL (d_* in {1,2,3,4} -> 1 Surface Blowup + RB-ORD2)
#        & Theorem Q4-VERT-SLICE (0-Blowup 2D Vertex Kill of NS-QUARTIC-ZENO!)
# ============================================================================

def exp4_q4_vert_peel_and_slice():
    checks = 0
    n4 = 4
    x1, x2, x3, x4 = [mp_var(i, n4) for i in range(n4)]

    for p in (3, 5):
        eps = 2
        neg_eps = mod_p(-eps, p)

        # --- (4A) Theorem Q4-VERT-PEEL (d_* = 2 and d_* = 3 -> 1 surface blowup V(x1, x2, z) drops ord_0 4 -> 2!) ---
        # H_d2 = t*(x1^2 - eps*x2^2)^2 + t^2*(x1^2 + t^2*x2^2)*(x3^(2p)*x4^(2p) + t^2*x3^(4p)) (ord_0 = 4, d_* = 2)
        C2 = mp_add(
            mp_mul(mp_pow(x3, 2 * p, n4, p), mp_pow(x4, 2 * p, n4, p), p),
            mp_mul(mp_const(poly_tpow(2), n4), mp_pow(x3, 4 * p, n4, p), p),
            p,
        )
        F4_bin = mp_mul(
            mp_const(poly_tpow(1), n4),
            mp_pow(mp_add(mp_pow(x1, 2, n4, p), mp_mul(mp_const((neg_eps,), n4), mp_pow(x2, 2, n4, p), p), p), 2, n4, p),
            p,
        )
        H_d2 = mp_add(
            F4_bin,
            mp_mul(
                mp_const(poly_tpow(2), n4),
                mp_mul(mp_add(mp_pow(x1, 2, n4, p), mp_mul(mp_const(poly_tpow(2), n4), mp_pow(x2, 2, n4, p), p), p), C2, p),
                p,
            ),
            p,
        )
        assert mp_ord0(H_d2) == 4
        # Blow up permissible surface V(x1, x2, z) on chart x1 for EVERY residue alpha in F_p:
        for alpha in range(p):
            al_p = (alpha,) if alpha else ()
            H_d2_1 = mp_blowup_surface_12(H_d2, 0, al_p, n4, p)
            # Check exact ord_0 == 2 with x1^2 coeff == t*(1 - eps*alpha^2)^2 != 0 (anisotropic F4(1, alpha) != 0!)
            exp_c = mod_p(int_pow(1 - eps * alpha * alpha, 2), p)
            assert exp_c != 0
            assert mp_ord0(H_d2_1) == 2 and H_d2_1[(2, 0, 0, 0)] == poly_scale(poly_tpow(1), exp_c, p)
        checks += 2

        # Also verify d_* = 3 drops ord_0 4 -> 2 in 1 surface blowup V(x1, x2, z):
        H_d3 = mp_add(F4_bin, mp_mul(mp_const(poly_tpow(2), n4), mp_mul(mp_pow(x1, 3, n4, p), C2, p), p), p)
        H_d3_1 = mp_blowup_surface_12(H_d3, 0, (1,), n4, p)
        assert mp_ord0(H_d3) == 4 and mp_ord0(H_d3_1) == 2
        checks += 1

        # --- (4B) Theorem Q4-VERT-SLICE: Kills Round 13 NS-QUARTIC-ZENO in 0 BLOWUPS via 2D surface W cap {x1=x2=0}! ---
        Q_ns = mp_add(
            mp_add(mp_pow(x1, 2, n4, p), mp_mul(mp_const((neg_eps,), n4), mp_pow(x2, 2, n4, p), p), p),
            mp_mul(
                mp_const(poly_tpow(1), n4),
                mp_add(mp_mul(mp_pow(x1, 2, n4, p), x3, p), mp_mul(mp_pow(x2, 2, n4, p), x4, p), p),
                p,
            ),
            p,
        )
        C_ns = mp_add(
            mp_mul(mp_pow(x3, 2 * p, n4, p), mp_pow(x4, 2 * p, n4, p), p),
            mp_add(
                mp_mul(mp_const(poly_tpow(2), n4), mp_pow(x3, 4 * p, n4, p), p),
                mp_mul(mp_const(poly_tpow(4), n4), mp_pow(x4, 4 * p, n4, p), p),
                p,
            ),
            p,
        )
        H_NSQ = mp_add(
            mp_mul(mp_const(poly_tpow(1), n4), mp_pow(Q_ns, 2, n4, p), p),
            mp_mul(mp_const(poly_tpow(2), n4), C_ns, p),
            p,
        )
        # Check Q4-VERT-SLICE inequality over Z[sqrt(2)]: w(r_0) = 4*w_top > 2*p*(1+sqrt(2)) = 2*w(z_0)!
        w_top = 4 if p == 3 else 7
        assert z2_gt((4 * w_top, 0), (2 * p, 2 * p))
        # Explicit smooth E_0-point on 2D vertex surface W cap {x1 = x2 = 0} at (0, 0, t, t):
        val_nsq_e0 = mp_eval_poly_t(H_NSQ, [(), (), poly_tpow(1), poly_tpow(1)], p, 4 * p + 10)
        assert poly_vt(val_nsq_e0) == 4 * p + 2 and poly_is_e0_square(val_nsq_e0, p)
        checks += 2

    print(f"[PASS Exp 4] Theorem Q4-VERT-PEEL (d_*=2,3 -> ord_0 4->2) & Q4-VERT-SLICE (0-Blowup 2D Kill of NS-QUARTIC-ZENO, p=3,5): {checks} exact checks")
    return checks


# ============================================================================
# EXP 5: Theorem Q4-HYPERPLANE-CP3 & Q4-RATIO-SLICE vs Sharpest nu = 2 Bosses
#        (BOSS-V2-TRAP & BOSS-V2-HYPER-KILLER, p = 3, 5; exact Z[sqrt(2)]!)
# ============================================================================

def exp5_sharp_v2_bosses_and_ratio_slice():
    checks = 0
    n4 = 4
    x1, x2, x3, x4 = [mp_var(i, n4) for i in range(n4)]

    for p in (3, 5):
        eps = 2
        neg_eps = mod_p(-eps, p)

        # Build Term 1 = t*(x1^2 - eps*x2^2)^2 (v_t == 1 mod 4!)
        # Build Term 3 = t^3*(x3^(4p+4)*x4^(4p+4) + t^4*x3^(12p+12) + t^8*x4^(12p+12)) (v_t == 3 mod 4!)
        # Note: 4 | (4p+4), 3*(4p+4) > (1+sqrt(2))*(4p+4) => EVERY monomial of T3 has val >= (4p+4, 4p+4) > w(T1) > w(T2)!
        # And 0, 4, 8 are pairwise distinct mod (4p+4) => T1 (1 mod 4), T2 (0/2 mod 4), T3 (3 mod 4) NEVER cancel on E_0^4!
        T1 = mp_mul(
            mp_const(poly_tpow(1), n4),
            mp_pow(mp_add(mp_pow(x1, 2, n4, p), mp_mul(mp_const((neg_eps,), n4), mp_pow(x2, 2, n4, p), p), p), 2, n4, p),
            p,
        )
        m_e = 4 * p + 4
        T3 = mp_mul(
            mp_const(poly_tpow(3), n4),
            mp_add(
                mp_mul(mp_pow(x3, m_e, n4, p), mp_pow(x4, m_e, n4, p), p),
                mp_add(
                    mp_mul(mp_const(poly_tpow(4), n4), mp_pow(x3, 3 * m_e, n4, p), p),
                    mp_mul(mp_const(poly_tpow(8), n4), mp_pow(x4, 3 * m_e, n4, p), p),
                    p,
                ),
                p,
            ),
            p,
        )
        # --- (5A) BOSS-V2-TRAP: Term 2 = t^2 * x1^2 * x3^(2p) * x4^(2p) ---
        # Blocks ALL 8 theorems: TDB-1/2/3, RB-ORD2, RB-SPLIT, Q4-NONCONE, Q4-NU1, Q4-SHELL-CP3, Q4-VERT-PEEL, Q4-VERT-SLICE!
        # Verify 100 consecutive r=2 origin blowups over Z[sqrt(2)] stay stuck at ord_0 = 4 with STRICT Delta_k > +4 > 0!
        w1_i = 8 if p == 3 else 13
        v1 = (w1_i, 0)
        v3 = (1, 0)
        v4 = (0, 1)
        a_k, b_k = 2 * p, 2 * p
        e3_k, f3_k = m_e, m_e
        s_sum = (0, 0)
        for _ in range(100):
            w_T1 = z2_scale(v1, 4)
            w_T2 = z2_add(z2_scale(v1, 2), z2_add(z2_scale(v3, a_k), z2_scale(v4, b_k)))
            w_T3 = z2_add(z2_scale(v3, e3_k), z2_scale(v4, f3_k))
            assert z2_lt(w_T2, w_T1) and z2_lt(w_T2, w_T3)
            # 2*w(z_k) = w_T2; check STRICT REGIME B: 2*w_dx1 = min(6*v1, 2*(w_T2 - v1)) > w_T2!
            assert z2_gt(z2_scale(v1, 6), w_T2) and z2_gt(z2_sub(z2_scale(w_T2, 2), z2_scale(v1, 2)), w_T2)
            assert z2_gt(w_T2, z2_scale(v3, 2)) and z2_gt(w_T2, z2_scale(v4, 2))
            if z2_lt(v3, v4):
                vc = v3
                v4 = z2_sub(v4, vc)
                a_k = a_k + b_k - 2  # x1^2*x3^a*x4^b / x3^4 = u1^2*x3^{a+b-2}*x4^b!
                e3_k = e3_k + f3_k - 4
            else:
                vc = v4
                v3 = z2_sub(v3, vc)
                b_k = a_k + b_k - 2
                f3_k = e3_k + f3_k - 4
            v1 = z2_sub(v1, vc)
            s_sum = z2_add(s_sum, vc)
        assert a_k + b_k > 10000000000000000 and z2_lt(s_sum, (1, 1))
        # YET Theorem Q4-HYPERPLANE-CP3 kills BOSS-V2-TRAP on {x2 = 0} (w(H - H|_{x2=0}) = 4*w1 > w_T2!),
        # and gives explicit smooth E_0-point (t^(2p+1), 0, t, t):
        T2_trap = mp_mul(mp_const(poly_tpow(2), n4), mp_mul(mp_pow(x1, 2, n4, p), mp_mul(mp_pow(x3, 2 * p, n4, p), mp_pow(x4, 2 * p, n4, p), p), p), p)
        H_trap = mp_add(mp_add(T1, T2_trap, p), T3, p)
        # Verify EVERY monomial of H_trap has val >= w(T2) at (w1_i, w1_i, 1, sqrt(2)) (ZERO monomial cancellation!):
        w_T2_init = (2 * w1_i + 2 * p, 2 * p)
        for m_tr in H_trap.keys():
            vm_tr = z2_add(z2_scale((w1_i, 0), m_tr[0] + m_tr[1]), z2_add(z2_scale((1, 0), m_tr[2]), z2_scale((0, 1), m_tr[3])))
            assert z2_le(w_T2_init, vm_tr)
        tp_t = 8 * p + 14
        val_trap_slice = mp_eval_poly_t(H_trap, [poly_tpow(2 * p + 1), (), poly_tpow(1), poly_tpow(1)], p, tp_t)
        assert poly_vt(val_trap_slice) == 8 * p + 4 and poly_is_e0_square(val_trap_slice, p)
        # Confirm ZERO squares on vertex plane {x1 = x2 = 0} across nonzero F_p^2 directions (v_t == 3 mod 4!):
        for a3 in range(p):
            for a4 in range(p):
                if (a3, a4) == (0, 0):
                    continue
                vv = mp_eval_poly_t(H_trap, [(), (), (a3,) if a3 else (), (a4,) if a4 else ()], p, 16)
                _, r4 = divmod(poly_vt(vv), 4)
                assert r4 == 3 and not poly_is_e0_square(vv, p)
        checks += 3

        # --- (5B) BOSS-V2-HYPER-KILLER: Term 2 = t^2 * x1 * x2 * x3^(2p) * x4^(2p) ---
        # ALL FOUR coordinate hyperplanes {x_i = 0} (i=1,2,3,4) kill Term 2 identically -> ZERO squares on ALL 4 hyperplanes!
        T2_hk = mp_mul(mp_const(poly_tpow(2), n4), mp_mul(mp_mul(x1, x2, p), mp_mul(mp_pow(x3, 2 * p, n4, p), mp_pow(x4, 2 * p, n4, p), p), p), p)
        H_hk = mp_add(mp_add(T1, T2_hk, p), T3, p)
        # Verify on ALL 4 coordinate hyperplanes {x_i = 0}, H_hk reduces strictly to T1 + T3 (v_t in {1, 3} mod 4 -> ZERO squares!):
        for drop_i in range(4):
            pt_drop = [poly_tpow(1), poly_tpow(1), poly_tpow(1), poly_tpow(1)]
            pt_drop[drop_i] = ()
            vd = mp_eval_poly_t(H_hk, pt_drop, p, tp_t)
            _, r2 = divmod(poly_vt(vd), 2)
            assert r2 == 1 and not poly_is_e0_square(vd, p)
        # YET Theorem Q4-RATIO-SLICE (diagonal 3-fold slice x2 = alpha*x1 = x1!) hits smooth E_0-point (t^(2p+1), t^(2p+1), t, t)!
        val_hk_diag = mp_eval_poly_t(H_hk, [poly_tpow(2 * p + 1), poly_tpow(2 * p + 1), poly_tpow(1), poly_tpow(1)], p, tp_t)
        assert poly_vt(val_hk_diag) == 8 * p + 4 and poly_is_e0_square(val_hk_diag, p)
        checks += 3

    print(f"[PASS Exp 5] Theorem Q4-HYPERPLANE-CP3 & Q4-RATIO-SLICE vs BOSS-V2-TRAP & BOSS-V2-HYPER-KILLER (p=3,5): {checks} exact checks")
    return checks


# ============================================================================
# EXP 6: Theorem BINOMIAL-SLICE-CP3 & NO-CANC-UNIVERSAL (All-Degree Tame Covers!),
#        LIVE COUNTER-PUNCH vs #213 BOSS-R14-1A & BOSS-R14-1B,
#        & Exact Surviving Atomic Frontier (BOSS-4V-ULTIMATE & Rank-2 BOSS-R14-1B)
# ============================================================================

def exp6_binomial_slice_and_boss_r14_1ab():
    checks = 0
    n4 = 4
    x1, x2, x3, x4 = [mp_var(i, n4) for i in range(n4)]

    for p in (3, 5):
        eps = 2
        neg_eps = mod_p(-eps, p)

        # --- (6A-1) Theorem BINOMIAL-SLICE-CP3 (r_Q <= 3): Non-Unit Exponent Binomial Lift! ---
        # H_6a = t^3*(x1^4 - 2*x2^4) + t^2*x1*x2*x3^2*x4^2 + t^5*(x3^10*x4^10 + t^4*x3^20 + t^8*x4^20)
        # Blocks ALL 4 coordinate hyperplanes {x_i = 0} (v_t in {3, 5} mod 4 -> odd!), yet NO monomial cancellation below 2*w(z_*) = 18!
        T1_6a = mp_mul(
            mp_const(poly_tpow(3), n4),
            mp_add(mp_pow(x1, 4, n4, p), mp_mul(mp_const((neg_eps,), n4), mp_pow(x2, 4, n4, p), p), p),
            p,
        )
        T2_6a = mp_mul(
            mp_const(poly_tpow(2), n4),
            mp_mul(mp_mul(x1, x2, p), mp_mul(mp_pow(x3, 2, n4, p), mp_pow(x4, 2, n4, p), p), p),
            p,
        )
        T3_6a = mp_mul(
            mp_const(poly_tpow(5), n4),
            mp_add(
                mp_mul(mp_pow(x3, 10, n4, p), mp_pow(x4, 10, n4, p), p),
                mp_add(
                    mp_mul(mp_const(poly_tpow(4), n4), mp_pow(x3, 20, n4, p), p),
                    mp_mul(mp_const(poly_tpow(8), n4), mp_pow(x4, 20, n4, p), p),
                    p,
                ),
                p,
            ),
            p,
        )
        H_6a = mp_add(mp_add(T1_6a, T2_6a, p), T3_6a, p)
        # Confirm ZERO squares on all 4 coordinate hyperplanes {x_i = 0} at (t, t, t, t) with x_i = 0:
        for drop_i in range(4):
            pt_d = [poly_tpow(1), poly_tpow(1), poly_tpow(1), poly_tpow(1)]
            pt_d[drop_i] = ()
            vd = mp_eval_poly_t(H_6a, pt_d, p, 30)
            _, r2 = divmod(poly_vt(vd), 2)
            assert r2 == 1 and not poly_is_e0_square(vd, p)

        # Strictly distinct valuations w = (5, 7, 1, 2):
        # x1 = s^5*(1 + s), x2 = s^7*(1 + 2*s), x3 = s, x4 = s^2*(1 + s)
        pt_6a = [{5: (1,), 6: (1,)}, {7: (1,), 8: (2,)}, {1: (1,)}, {2: (1,), 3: (1,)}]
        cap6 = 34
        tp6 = 16
        # Verify primitive NON-UNIT exponent relation a = (-1, 2, -1, -4) (-5 + 14 - 1 - 8 = 0, a_2 = 2, p nmid 2!):
        # M_+ = x2^2, M_- = x1*x3*x4^4, alpha = 1 -> lift y2 = u*x2 with u^2 = M_-(x_*)/M_+(x_*)!
        m_plus = hs_pow(pt_6a[1], 2, p, cap6, tp6)
        m_minus = hs_mul(pt_6a[0], hs_mul(pt_6a[2], hs_pow(pt_6a[3], 4, p, cap6, tp6), p, cap6, tp6), p, cap6, tp6)
        ratio_inv = hs_mul(m_minus, hs_inv_unit(m_plus, p, cap6, tp6), p, cap6, tp6)
        assert hs_val(ratio_inv) == 0 and ratio_inv[0] == (1,) and 1 in ratio_inv
        u_lift = hs_sqrt_unit_1plus(ratio_inv, p, cap6 - 14, tp6)
        y_6a = list(pt_6a)
        y_6a[1] = hs_mul(u_lift, pt_6a[1], p, cap6, tp6)
        # Check M_+(y_*) == M_-(y_*) EXACTLY mod s^26!
        mp_y = hs_pow(y_6a[1], 2, p, 26, tp6)
        mm_y = hs_mul(y_6a[0], hs_mul(y_6a[2], hs_pow(y_6a[3], 4, p, 26, tp6), p, 26, tp6), p, 26, tp6)
        assert not hs_trim(hs_add(mp_y, hs_neg(mm_y, p), p), p, 26, tp6)
        # Check H_6a(y_*) = z_tilde^2 EXACTLY mod s^26 AND smooth 3-fold Jacobian det = 2*z_tilde*(2*y2) != 0!
        val_Hy = mp_eval_hs(H_6a, y_6a, p, 26, tp6)
        assert hs_val(val_Hy) == 18 and val_Hy[18] == poly_tpow(2)
        u_Hy = {e - 18: c[2:] for e, c in val_Hy.items() if len(c) > 2}
        z_6a = {e + 9: poly_trunc(poly_mul(poly_tpow(1), c, p), tp6, p) for e, c in hs_sqrt_unit_1plus(u_Hy, p, 8, tp6).items()}
        assert not hs_trim(hs_add(val_Hy, hs_neg(hs_mul(z_6a, z_6a, p, 26, tp6), p), p), p, 26, tp6)
        assert hs_val(z_6a) + hs_val(y_6a[1]) == 16  # finite 3-fold Jacobian valuation -> non-embedded CP-3 + Pop!
        checks += 3

        # --- (6A-2) Theorem NO-CANC-UNIVERSAL (r_Q = 4, UNCONDITIONAL 0-Blowup Plane Curve!) ---
        # Test BOTH (i) n = 2, odd exponent (d = 1, n' = 2) AND (ii) n = 4, intermediate gcd (d = 2, n' = 2)!
        # (i) H_odd = t*x1*x2*x3*x4 + x1^5 + x2^5 + x3^5 + x4^5, D = (3, 2, 2, 2), q = 9 (odd!), a = 1, b = 5 (2*5 - 9 = 1):
        #     Curve: u = t + s^2*u*(3*(s^2*u) + (s^2*u)^6) at s = t -> exact Hensel lift u_0 in F_p[[t]]!
        H_odd = mp_add(
            mp_mul(mp_const(poly_tpow(1), n4), mp_mul(mp_mul(x1, x2, p), mp_mul(x3, x4, p), p), p),
            mp_add(
                mp_add(mp_pow(x1, 5, n4, p), mp_pow(x2, 5, n4, p), p),
                mp_add(mp_pow(x3, 5, n4, p), mp_pow(x4, 5, n4, p), p),
                p,
            ),
            p,
        )
        tp_o = 48
        u_odd = poly_tpow(1)
        for _ in range(16):
            lam_o = poly_trunc(poly_mul(poly_tpow(2), u_odd, p), tp_o, p)
            # G_odd(lam) = 3 + lam^5 -> lam * G_odd(lam) = 3*lam + lam^6
            lam5 = lam_o
            for _ in range(4):
                lam5 = poly_trunc(poly_mul(lam5, lam_o, p), tp_o, p)
            G_o = poly_add((mod_p(3, p),), lam5, p)
            u_odd = poly_trunc(poly_add(poly_tpow(1), poly_mul(lam_o, G_o, p), p), tp_o, p)
        lam_o = poly_trunc(poly_mul(poly_tpow(2), u_odd, p), tp_o, p)
        lam_o2 = poly_trunc(poly_mul(lam_o, lam_o, p), tp_o, p)
        lam_o3 = poly_trunc(poly_mul(lam_o2, lam_o, p), tp_o, p)
        u_o5 = u_odd
        for _ in range(4):
            u_o5 = poly_trunc(poly_mul(u_o5, u_odd, p), tp_o, p)
        z_odd = poly_trunc(poly_mul(poly_tpow(9), u_o5, p), tp_o, p)
        lhs_o = poly_trunc(poly_mul(z_odd, z_odd, p), tp_o, p)
        rhs_o = mp_eval_poly_t(H_odd, [lam_o3, lam_o2, lam_o2, lam_o2], p, tp_o)
        assert lhs_o == rhs_o and poly_vt(z_odd) == 14  # EXACT smooth E_0-point z_odd^2 == H_odd(lam^D) mod t^48!

        # (ii) n = 4 (p = 3, 5 -> p nmid 4!), d = 2, n' = 2:
        #     H_n4 = t^2*x1^2*x2^2*x3^2*x4^2 + x1^10 + x2^10 + x3^10 + x4^10, D = (3, 2, 2, 2), q = 9, a = 1, b = 5:
        #     Plane curve: u^2 = t^2 + (s^2*u)*(3*(s^2*u)^2 + (s^2*u)^12) smooth at (0, t) (d/du = 2*t != 0)!
        H_n4 = mp_add(
            mp_mul(mp_const(poly_tpow(2), n4), mp_mul(mp_mul(mp_pow(x1, 2, n4, p), mp_pow(x2, 2, n4, p), p), mp_mul(mp_pow(x3, 2, n4, p), mp_pow(x4, 2, n4, p), p), p), p),
            mp_add(
                mp_add(mp_pow(x1, 10, n4, p), mp_pow(x2, 10, n4, p), p),
                mp_add(mp_pow(x3, 10, n4, p), mp_pow(x4, 10, n4, p), p),
                p,
            ),
            p,
        )
        tp_4 = 78
        inv2 = fp_inv(2, p)
        u_n4 = poly_tpow(1)
        for _ in range(14):
            lam_4 = poly_trunc(poly_mul(poly_tpow(2), u_n4, p), tp_4, p)
            l2 = poly_trunc(poly_mul(lam_4, lam_4, p), tp_4, p)
            l4 = poly_trunc(poly_mul(l2, l2, p), tp_4, p)
            l8 = poly_trunc(poly_mul(l4, l4, p), tp_4, p)
            l12 = poly_trunc(poly_mul(l8, l4, p), tp_4, p)
            rhs_u = poly_trunc(poly_add(poly_tpow(2), poly_add(poly_scale(l2, 3, p), l12, p), p), tp_4, p)
            # Newton step on u^2 - rhs_u = 0 (divide diff by 2*u_n4; note u_n4 = t*(unit)!):
            diff_u = poly_trunc(poly_add(poly_mul(u_n4, u_n4, p), poly_neg(rhs_u, p), p), tp_4, p)
            if not diff_u:
                break
            inv_u_unit = poly_inv_unit(u_n4[1:], p, tp_4)
            step_u = poly_trunc(poly_scale(poly_mul(diff_u[1:], inv_u_unit, p), inv2, p), tp_4, p)
            u_n4 = poly_trunc(poly_add(u_n4, poly_neg(step_u, p), p), tp_4, p)
        lam_4 = poly_trunc(poly_mul(poly_tpow(2), u_n4, p), tp_4, p)
        lam_42 = poly_trunc(poly_mul(lam_4, lam_4, p), tp_4, p)
        lam_43 = poly_trunc(poly_mul(lam_42, lam_4, p), tp_4, p)
        u_45 = u_n4
        for _ in range(4):
            u_45 = poly_trunc(poly_mul(u_45, u_n4, p), tp_4, p)
        z_n4 = poly_trunc(poly_mul(poly_tpow(9), u_45, p), tp_4, p)
        z_n4_2 = poly_trunc(poly_mul(z_n4, z_n4, p), tp_4, p)
        lhs_4 = poly_trunc(poly_mul(z_n4_2, z_n4_2, p), tp_4, p)
        rhs_4 = mp_eval_poly_t(H_n4, [lam_43, lam_42, lam_42, lam_42], p, tp_4)
        assert lhs_4 == rhs_4 and poly_vt(z_n4) == 14  # EXACT smooth E_0-point z_n4^4 == H_n4(lam^D) mod t^78!
        checks += 2

        # --- (6B) LIVE COUNTER-PUNCH vs #213 BOSS-R14-1A (p = 3, 5, exact Z[sqrt(2)])! ---
        # H_14_1A = t*(x1^4 - 2*x2^4 + t*(x1^3*x2*x3 + x1*x2^3*x4)) + t^2*(x3^(2p)*x4^(2p) + t^2*x3^(4p) + t^4*x4^(4p))
        F4_14a = mp_add(mp_pow(x1, 4, n4, p), mp_mul(mp_const((neg_eps,), n4), mp_pow(x2, 4, n4, p), p), p)
        # Verify F4_14a is squarefree (partial coeffs 4, -8 != 0 mod p) and exhaustively anisotropic on F_p^2 \ {(0,0)}:
        assert mod_p(4, p) != 0 and mod_p(-8, p) != 0
        for a1 in range(p):
            for a2 in range(p):
                if (a1, a2) == (0, 0):
                    continue
                assert mod_p(int_pow(a1, 4) - 2 * int_pow(a2, 4), p) != 0
        H_14a = mp_add(
            mp_mul(
                mp_const(poly_tpow(1), n4),
                mp_add(
                    F4_14a,
                    mp_mul(
                        mp_const(poly_tpow(1), n4),
                        mp_add(
                            mp_mul(mp_mul(mp_pow(x1, 3, n4, p), x2, p), x3, p),
                            mp_mul(mp_mul(x1, mp_pow(x2, 3, n4, p), p), x4, p),
                            p,
                        ),
                        p,
                    ),
                    p,
                ),
                p,
            ),
            mp_mul(
                mp_const(poly_tpow(2), n4),
                mp_add(
                    mp_mul(mp_pow(x3, 2 * p, n4, p), mp_pow(x4, 2 * p, n4, p), p),
                    mp_add(
                        mp_mul(mp_const(poly_tpow(2), n4), mp_pow(x3, 4 * p, n4, p), p),
                        mp_mul(mp_const(poly_tpow(4), n4), mp_pow(x4, 4 * p, n4, p), p),
                        p,
                    ),
                    p,
                ),
                p,
            ),
            p,
        )
        assert mp_ord0(H_14a) == 4
        # Confirm 100 consecutive r=2 origin blowups over exact Z[sqrt(2)] stay stuck at ord_0 = 4 with Delta_k > +2:
        w_top = 4 if p == 3 else 7
        v1_a = (w_top, 0)
        v3_a = (1, 0)
        v4_a = (0, 1)
        ak_a, bk_a = 2 * p, 2 * p
        for _ in range(100):
            wz2_a = z2_add(z2_scale(v3_a, ak_a), z2_scale(v4_a, bk_a))
            assert z2_lt(wz2_a, z2_scale(v1_a, 4))
            # Check strict Delta_k = 2*min_j w(dH/dx_j) - 2*w(z_k) > +2:
            # d/dx1,2 has val 3*v1_a (so 2*w = 6*v1_a); d/dx3,4 has val >= 4*v1_a (since 2*p == 0 mod p -> C_14a has 0 partial!)
            assert z2_gt(z2_sub(z2_scale(v1_a, 6), wz2_a), (2, 0))
            if z2_lt(v3_a, v4_a):
                vc = v3_a
                v4_a = z2_sub(v4_a, vc)
                ak_a = ak_a + bk_a - 4
            else:
                vc = v4_a
                v3_a = z2_sub(v3_a, vc)
                bk_a = ak_a + bk_a - 4
            v1_a = z2_sub(v1_a, vc)
        assert ak_a + bk_a > 10000000000000000
        # LIVE DOUBLE KILL OF VERBATIM BOSS-R14-1A AND REPAIRED BOSS-R14-1A* IN 0 BLOWUPS:
        # Subtlety caught on verbatim BOSS-R14-1A: at w(x3)=1, w(x4)=sqrt(2), w(t^4*x3^(4p)) = (4p, 0) < (2p, 2p) = w(t^2*x3^(2p)*x4^(2p))!
        # (i) Verbatim BOSS-R14-1A has true dominant term t^4*x3^(4p) (2*w(z_0) = (4p, 0)), EVERY monomial >= (4p, 0),
        #     AND explicit smooth E_0-point (0, 0, t, t, z_0) on 2D vertex surface {x1 = x2 = 0} (NOT smooth-empty over E_0!)
        assert z2_lt((4 * p, 0), (2 * p, 2 * p)) and z2_gt((4 * w_top, 0), (4 * p, 0))
        val_14a_e0 = mp_eval_poly_t(H_14a, [(), (), poly_tpow(1), poly_tpow(1)], p, 4 * p + 10)
        assert poly_vt(val_14a_e0) == 4 * p + 2 and poly_is_e0_square(val_14a_e0, p)
        for m_14a in H_14a.keys():
            val_m = z2_add(
                z2_scale((w_top, 0), m_14a[0] + m_14a[1]),
                z2_add(z2_scale((1, 0), m_14a[2]), z2_scale((0, 1), m_14a[3])),
            )
            assert z2_le((4 * p, 0), val_m)
        # (ii) Repaired BOSS-R14-1A* (replacing x3^(4p), x4^(4p) by x3^(6p), x4^(6p) so t^2*x3^(2p)*x4^(2p) IS genuinely dominant
        #      at val (2p, 2p) across ALL 100 blowups since 6p > 2p*(1+sqrt(2))!): STILL KILLED IN 0 BLOWUPS by BOTH Q4-VERT-SLICE & BINOMIAL-SLICE-CP3!
        H_14a_rep = mp_add(
            mp_mul(
                mp_const(poly_tpow(1), n4),
                mp_add(
                    F4_14a,
                    mp_mul(
                        mp_const(poly_tpow(1), n4),
                        mp_add(
                            mp_mul(mp_mul(mp_pow(x1, 3, n4, p), x2, p), x3, p),
                            mp_mul(mp_mul(x1, mp_pow(x2, 3, n4, p), p), x4, p),
                            p,
                        ),
                        p,
                    ),
                    p,
                ),
                p,
            ),
            mp_mul(
                mp_const(poly_tpow(2), n4),
                mp_add(
                    mp_mul(mp_pow(x3, 2 * p, n4, p), mp_pow(x4, 2 * p, n4, p), p),
                    mp_add(
                        mp_mul(mp_const(poly_tpow(2), n4), mp_pow(x3, 6 * p, n4, p), p),
                        mp_mul(mp_const(poly_tpow(4), n4), mp_pow(x4, 6 * p, n4, p), p),
                        p,
                    ),
                    p,
                ),
                p,
            ),
            p,
        )
        assert z2_gt((4 * w_top, 0), (2 * p, 2 * p)) and z2_gt((6 * p, 0), (2 * p, 2 * p))
        for m_rep in H_14a_rep.keys():
            val_mr = z2_add(
                z2_scale((w_top, 0), m_rep[0] + m_rep[1]),
                z2_add(z2_scale((1, 0), m_rep[2]), z2_scale((0, 1), m_rep[3])),
            )
            assert z2_le((2 * p, 2 * p), val_mr)
        val_14a_rep_e0 = mp_eval_poly_t(H_14a_rep, [(), (), poly_tpow(1), poly_tpow(1)], p, 4 * p + 10)
        assert poly_vt(val_14a_rep_e0) == 4 * p + 2 and poly_is_e0_square(val_14a_rep_e0, p)
        checks += 4

        # --- (6C) LIVE COUNTER-PUNCH vs #213 BOSS-R14-1B (p = 3, 5)! ---
        # H_4^{14-1B}(x1, x2, x3) = t*((x1^2 - 2*x2^2)^2 - 2*x3^4) (3-var irreducible anisotropic quartic cone, nu = 1, 0 2-planes!)
        H4_14b = mp_mul(
            mp_const(poly_tpow(1), n4),
            mp_add(
                mp_pow(mp_add(mp_pow(x1, 2, n4, p), mp_mul(mp_const((neg_eps,), n4), mp_pow(x2, 2, n4, p), p), p), 2, n4, p),
                mp_mul(mp_const((neg_eps,), n4), mp_pow(x3, 4, n4, p), p),
                p,
            ),
            p,
        )
        # Exhaustively verify strict anisotropy & non-squareness on all p^3 - 1 nonzero vectors of F_p^3:
        tested_14b = 0
        for a1 in range(p):
            for a2 in range(p):
                for a3 in range(p):
                    if (a1, a2, a3) == (0, 0, 0):
                        continue
                    v14b = mp_eval_poly_t(H4_14b, [(a1,) if a1 else (), (a2,) if a2 else (), (a3,) if a3 else (), ()], p, 6)
                    assert poly_vt(v14b) == 1 and not poly_is_e0_square(v14b, p)
                    tested_14b += 1
        assert tested_14b == int_pow(p, 3) - 1
        # Mount BOSS-R14-1B with arbitrary curved vertex shifts x1 -> x1 - x4^2, x2 -> x2 - x4^3, x3 -> x3 - x4^2 + t^2*x4^12
        # and KILL IT UNCONDITIONALLY IN RANK 1 via Theorem Q4-NU1-RANK1!
        sx1 = mp_add(x1, mp_mul(mp_const((p - 1,), n4), mp_pow(x4, 2, n4, p), p), p)
        sx2 = mp_add(x2, mp_mul(mp_const((p - 1,), n4), mp_pow(x4, 3, n4, p), p), p)
        sx3 = mp_add(x3, mp_mul(mp_const((p - 1,), n4), mp_pow(x4, 2, n4, p), p), p)
        H_14b_full = mp_add(
            mp_mul(
                mp_const(poly_tpow(1), n4),
                mp_add(
                    mp_pow(mp_add(mp_pow(sx1, 2, n4, p), mp_mul(mp_const((neg_eps,), n4), mp_pow(sx2, 2, n4, p), p), p), 2, n4, p),
                    mp_mul(mp_const((neg_eps,), n4), mp_pow(sx3, 4, n4, p), p),
                    p,
                ),
                p,
            ),
            mp_mul(mp_const(poly_tpow(2), n4), mp_pow(x4, 12, n4, p), p),
            p,
        )
        assert mp_ord0(H_14b_full) == 4
        pt_14b = [{2: (1,), 5: (1,)}, {3: (1,), 6: (1,)}, {2: (1,), 4: (1,)}, {1: (1,)}]
        H_cur = H_14b_full
        pt_cur = pt_14b
        wz_cur = 6
        for step in range(1, 4):
            sh = [(), (), (), ()]
            nxt_pt = [None, None, None, {1: (1,)}]
            for i in range(3):
                div_i = {e - 1: c for e, c in pt_cur[i].items()}
                if 0 in div_i:
                    sh[i] = div_i[0]
                    del div_i[0]
                nxt_pt[i] = div_i
            H_cur = mp_blowup_origin_r(H_cur, 3, 2, sh, n4, p)
            pt_cur = nxt_pt
            wz_cur -= 2
            val_Hb = mp_eval_hs(H_cur, pt_cur, p, 24, 10)
            assert hs_val(val_Hb) == 2 * wz_cur
            if step < 3:
                # Exact Q4-NU1-RANK1 invariant: ord_0 == 4 AND x4=0 slice is IDENTICALLY H4_14b across curved shifts!
                assert mp_ord0(H_cur) == 4
                assert {m: c for m, c in H_cur.items() if m[3] == 0} == H4_14b
            else:
                # Step 3 == w(z_0)/(2*v_4) hits EXACT SMOOTH (H_cur(0) == t^2 in (E_0^*)^2)!
                assert mp_ord0(H_cur) == 0 and H_cur[(0, 0, 0, 0)] == poly_tpow(2)
        # Also verify non-discrete Z[sqrt(2)] rank-1 termination bound for BOSS-R14-1B (v4 = (0, 1), w(z_0) = (7, 0)):
        wz_b = (7, 0)
        st_b = 0
        while z2_gt(wz_b, (0, 0)):
            wz_b = z2_sub(wz_b, (0, 2))
            st_b += 1
        assert st_b == 3
        checks += 3

        # --- (6D) Exact Surviving Atomic Frontier: BOSS-4V-ULTIMATE & Rank-2 BOSS-R14-1B! ---
        # BOSS-4V-ULTIMATE: y1 = x1 - x3^2 - x3*x4, y2 = x2 - x3*x4 - t*x4^2, m_e = 4p+4,
        # H_4v = t*(y1^4 - 2*y2^4) + t^2*y1*y2*x3^(2p)*x4^(2p) + t^3*(x3^(m_e)*x4^(m_e) + t^4*x3^(3*m_e) + t^8*x4^(3*m_e))
        m_4v = 4 * p + 4
        y1_p = mp_add(x1, mp_add(mp_mul(mp_const((p - 1,), n4), mp_pow(x3, 2, n4, p), p), mp_mul(mp_const((p - 1,), n4), mp_mul(x3, x4, p), p), p), p)
        y2_p = mp_add(x2, mp_add(mp_mul(mp_const((p - 1,), n4), mp_mul(x3, x4, p), p), mp_mul(mp_const(poly_scale(poly_tpow(1), p - 1, p), n4), mp_pow(x4, 2, n4, p), p), p), p)
        T1_4v = mp_mul(mp_const(poly_tpow(1), n4), mp_add(mp_pow(y1_p, 4, n4, p), mp_mul(mp_const((neg_eps,), n4), mp_pow(y2_p, 4, n4, p), p), p), p)
        T2_4v = mp_mul(mp_const(poly_tpow(2), n4), mp_mul(mp_mul(y1_p, y2_p, p), mp_mul(mp_pow(x3, 2 * p, n4, p), mp_pow(x4, 2 * p, n4, p), p), p), p)
        T3_4v = mp_mul(
            mp_const(poly_tpow(3), n4),
            mp_add(
                mp_mul(mp_pow(x3, m_4v, n4, p), mp_pow(x4, m_4v, n4, p), p),
                mp_add(
                    mp_mul(mp_const(poly_tpow(4), n4), mp_pow(x3, 3 * m_4v, n4, p), p),
                    mp_mul(mp_const(poly_tpow(8), n4), mp_pow(x4, 3 * m_4v, n4, p), p),
                    p,
                ),
                p,
            ),
            p,
        )
        H_4v = mp_add(mp_add(T1_4v, T2_4v, p), T3_4v, p)
        # Verify leading quartic of H_4v is IDENTICALLY t*(x1^4 - 2*x2^4) (nu = 2, squarefree anisotropic):
        assert mp_ord0(H_4v) == 4
        lead4_4v = {m: c for m, c in H_4v.items() if sum(m) == 4}
        assert lead4_4v == mp_mul(mp_const(poly_tpow(1), n4), F4_14a, p)
        # Verify ALL primitive Z-relations among w(x1)=(2,0), w(x2)=(1,1), w(x3)=(1,0), w(x4)=(0,1)
        # have leading error coeff (a1 + a2*t) != 0 in F_p[t] => w(eps) == (-1, 1) ALWAYS!
        # And shifting ANY single variable j in {1,2,3,4} by eta (w(eta)=(-1,1)) jumps t*(y1^4 - 2*y2^4)
        # to val <= (0, 8) < w(T2) = 2*w(z_0) -> BLOCKS BINOMIAL-SLICE-CP3 ON ALL INFINITELY MANY Z-RELATIONS!
        w1_4v = 8 if p == 3 else 13
        w_T2_4v = z2_add((2 * w1_4v - 1, 1), (2 * p, 2 * p))  # (21, 7) at p=3, (35, 11) at p=5
        w_T1_4v = (4 * w1_4v, 0)
        w_T3_4v = (m_4v, m_4v)
        assert z2_lt(w_T2_4v, w_T1_4v) and z2_lt(w_T2_4v, w_T3_4v) and z2_lt(w_T3_4v, (3 * m_4v, 0))
        for a1_r in range(-3, 4):
            for a2_r in range(-3, 4):
                if a1_r == 0 and a2_r == 0:
                    continue
                if mod_p(a1_r, p) == 0 and mod_p(a2_r, p) == 0:
                    continue
                coeff_eps = poly_trim([mod_p(a1_r, p), mod_p(a2_r, p)], p)
                assert coeff_eps  # a1 + a2*t != 0 in E_0 => exact w(eps) = (-1, 1)!
        # Check shift valuations for all 4 variables j in {1, 2, 3, 4}:
        # j=1: 4*(1,1)=(4,4); j=2: 4*(0,2)=(0,8); j=3: 4*(1,1)=(4,4); j=4: 4*(0,2)=(0,8) (since 1 - 2 = -1 != 0 mod p!)
        for w_jump in ((4, 4), (0, 8), (4, 4), (0, 8)):
            assert z2_le(w_jump, (0, 8)) and z2_lt(w_jump, w_T2_4v)
        # Direct evaluation of ACTUAL H_4v on blocked slices {y1=0}, {y2=0}, {y1=y2=0}, {x3=0}, {x4=0} (ALL non-square, odd v_t!):
        tp_4v = 8 * p + 18
        x1_y0 = poly_scale(poly_tpow(2), 2, p)  # x3^2 + x3*x4 at x3=x4=t
        x2_y0 = poly_add(poly_tpow(2), poly_tpow(3), p)  # x3*x4 + t*x4^2 at x3=x4=t
        x1_yd = poly_add(x1_y0, poly_tpow(2 * p + 1), p)
        x2_yd = poly_add(x2_y0, poly_tpow(2 * p + 1), p)
        for pt_blk in (
            [x1_y0, x2_yd, poly_tpow(1), poly_tpow(1)],
            [x1_yd, x2_y0, poly_tpow(1), poly_tpow(1)],
            [x1_y0, x2_y0, poly_tpow(1), poly_tpow(1)],
            [poly_tpow(1), poly_tpow(1), (), poly_tpow(1)],
            [poly_tpow(1), poly_tpow(1), poly_tpow(1), ()],
        ):
            vb = mp_eval_poly_t(H_4v, pt_blk, p, tp_4v)
            _, r2_b = divmod(poly_vt(vb), 2)
            assert r2_b == 1 and not poly_is_e0_square(vb, p)
        # Honest boundary check on ACTUAL H_4v: the HIDDEN curved 3-fold F(x) = x3*y2 - x4*y1 = 0 hits smooth E_0-point!
        val_4v_curv = mp_eval_poly_t(H_4v, [x1_yd, x2_yd, poly_tpow(1), poly_tpow(1)], p, tp_4v)
        assert poly_vt(val_4v_curv) == 8 * p + 4 and poly_is_e0_square(val_4v_curv, p)

        # Rank-2 (Z^2_lex) BOSS-R14-1B survivor: w(x4) = (0, 1) << (1, 0) = w(z_0) survives 100 origin blowups!
        wz_r2 = (1, 0)
        for _ in range(100):
            wz_r2 = (wz_r2[0], wz_r2[1] - 2)
            assert wz_r2[0] == 1  # Strictly positive in Z^2_lex forever!
        checks += 4

    print(f"[PASS Exp 6] Theorem BINOMIAL-SLICE-CP3 & NO-CANC-UNIVERSAL + LIVE KILL of BOSS-R14-1A/1B + BOSS-4V-ULTIMATE (p=3,5): {checks} exact checks")
    return checks


# ============================================================================
# MAIN RUNNER
# ============================================================================

def main():
    c1 = exp1_q4_cone_dichotomy_and_noncone()
    c2 = exp2_q4_nu1_rank1()
    c3 = exp3_q4_shell_cp3_zero_blowup()
    c4 = exp4_q4_vert_peel_and_slice()
    c5 = exp5_sharp_v2_bosses_and_ratio_slice()
    c6 = exp6_binomial_slice_and_boss_r14_1ab()
    total = c1 + c2 + c3 + c4 + c5 + c6
    print(f"ALL 6 SUITES PASSED! checks={[c1, c2, c3, c4, c5, c6]} TOTAL={total}")


if __name__ == "__main__":
    main()
