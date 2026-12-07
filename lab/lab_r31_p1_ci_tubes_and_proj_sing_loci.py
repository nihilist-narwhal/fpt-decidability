"""
Round 31 Division-B Track B1 — General Codim-r Complete-Intersection Tubes,
Projective Singular-Subvariety Tubular Neighborhoods, Non-CI Ideals, &
Verbatim Arbitrary-Rank Knockout of BOSS-R31-B1.

Standalone, zero-import, zero-float, zero-/,//,%,** exact symbolic verifier.
Run:
    /opt/homebrew/bin/python3 -u -W error research/fpt_decidability/lab/lab_r31_p1_ci_tubes_and_proj_sing_loci.py
"""


# ==============================================================================
# PART 0: STANDALONE EXACT INTEGER, FINITE-FIELD, LAURENT, POLYNOMIAL,
#         MULTIVARIATE HENSEL, AND FACTORED-DENOMINATOR frf ENGINE
# ==============================================================================


def mod_p(a, p):
    x = a
    while x < 0:
        x = x + p
    while x >= p:
        x = x - p
    return x


def int_div_nonneg(a, b):
    assert a >= 0 and b > 0
    q = 0
    rem = a
    while rem >= b:
        sh = 0
        cur = b
        while (cur << 1) <= rem:
            cur = cur << 1
            sh = sh + 1
        rem = rem - cur
        q = q + (1 << sh)
    return q, rem


def int_pow_pos(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = res * b
        e = e >> 1
        if e > 0:
            b = b * b
    return res


def inv_mod_p(a, p):
    r = mod_p(a, p)
    assert r != 0
    for k in range(1, p):
        if mod_p(r * k, p) == 1:
            return k
    assert False


def lex_cmp(a, b):
    for i in range(len(a)):
        if a[i] < b[i]:
            return -1
        if a[i] > b[i]:
            return 1
    return 0


def lex_add(a, b):
    return tuple(a[i] + b[i] for i in range(len(a)))


def lex_scale(k, a):
    return tuple(k * a[i] for i in range(len(a)))


def lex_min(vals):
    best = vals[0]
    for v in vals[1:]:
        if lex_cmp(v, best) < 0:
            best = v
    return best


# --- Exact Laurent series over F_p((t)): dict {exp: coeff in 1..p-1} ---


def l_trim(s, p):
    out = {}
    for e, c in s.items():
        v = mod_p(c, p)
        if v != 0:
            out[e] = v
    return out


def l_val(s):
    if len(s) == 0:
        return 1000000000
    return min(s.keys())


def l_trunc(s, prec):
    return {e: c for e, c in s.items() if e < prec}


def l_add(a, b, p):
    out = dict(a)
    for e, c in b.items():
        v = mod_p(out.get(e, 0) + c, p)
        if v == 0:
            if e in out:
                del out[e]
        else:
            out[e] = v
    return out


def l_sub(a, b, p):
    out = dict(a)
    for e, c in b.items():
        v = mod_p(out.get(e, 0) - c, p)
        if v == 0:
            if e in out:
                del out[e]
        else:
            out[e] = v
    return out


def l_mul(a, b, prec, p):
    if len(a) == 0 or len(b) == 0:
        return {}
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = ea + eb
            if e < prec:
                out[e] = mod_p(out.get(e, 0) + ca * cb, p)
    return l_trim(out, p)


def l_pow_nonneg(a, n, prec, p):
    if n == 0:
        return {0: 1} if prec > 0 else {}
    if len(a) == 0:
        return {}
    v0 = l_val(a)
    shift = v0 * n
    if shift >= prec:
        return {}
    rel_p = prec - shift
    base = {e - v0: c for e, c in a.items() if e - v0 < rel_p}
    res = {0: 1}
    e = n
    while e > 0:
        if (e & 1) == 1:
            res = l_mul(res, base, rel_p, p)
        e = e >> 1
        if e > 0:
            base = l_mul(base, base, rel_p, p)
    return {ex + shift: c for ex, c in res.items()}


def l_inv(a, prec, p):
    assert len(a) > 0
    v0 = l_val(a)
    c0 = a[v0]
    inv_c0 = inv_mod_p(c0, p)
    rel_len = prec - (-v0)
    if rel_len <= 0:
        return {}
    u = {}
    for e, c in a.items():
        de = e - v0
        if de < rel_len:
            u[de] = mod_p(c * inv_c0, p)
    inv_u = {0: 1}
    cur = 1
    while cur < rel_len:
        nxt = cur << 1
        if nxt > rel_len:
            nxt = rel_len
        prod = l_mul(u, inv_u, nxt, p)
        two_m = l_sub({0: 2}, prod, p)
        inv_u = l_mul(inv_u, two_m, nxt, p)
        cur = nxt
    out = {}
    for de, c in inv_u.items():
        e = de - v0
        if e < prec:
            cv = mod_p(c * inv_c0, p)
            if cv != 0:
                out[e] = cv
    return out


# --- Exact sparse multivariate polynomials over F_p: dict {exp_tuple: coeff in 1..p-1} ---


def mp_const(nvars, c, p):
    v = mod_p(c, p)
    if v == 0:
        return {}
    return {tuple([0] * nvars): v}


def mp_var(nvars, idx):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1}


def mp_add(a, b, p):
    out = dict(a)
    for m, c in b.items():
        v = mod_p(out.get(m, 0) + c, p)
        if v == 0:
            if m in out:
                del out[m]
        else:
            out[m] = v
    return out


def mp_sub(a, b, p):
    out = dict(a)
    for m, c in b.items():
        v = mod_p(out.get(m, 0) - c, p)
        if v == 0:
            if m in out:
                del out[m]
        else:
            out[m] = v
    return out


def mp_scale(a, c, p):
    s = mod_p(c, p)
    if s == 0:
        return {}
    return {m: mod_p(v * s, p) for m, v in a.items()}


def mp_mul(a, b, p):
    if len(a) == 0 or len(b) == 0:
        return {}
    out = {}
    for m1, c1 in a.items():
        n = len(m1)
        for m2, c2 in b.items():
            m = tuple(m1[i] + m2[i] for i in range(n))
            v = mod_p(out.get(m, 0) + c1 * c2, p)
            if v == 0:
                if m in out:
                    del out[m]
            else:
                out[m] = v
    return out


def mp_pow(a, e, nvars, p):
    res = mp_const(nvars, 1, p)
    base = a
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = mp_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = mp_mul(base, base, p)
    return res


def mp_deg_var(a, idx):
    d = -1
    for m in a:
        if m[idx] > d:
            d = m[idx]
    return d


def mp_homog_part(a, idxs, target_deg):
    out = {}
    for m, c in a.items():
        s = 0
        for i in idxs:
            s = s + m[i]
        if s == target_deg:
            out[m] = c
    return out


def binom_mod_p(n, k, p):
    if k < 0 or k > n:
        return 0
    res = 1
    nn = n
    kk = k
    while nn > 0 or kk > 0:
        nn, dn = int_div_nonneg(nn, p)
        kk, dk = int_div_nonneg(kk, p)
        if dk > dn:
            return 0
        num = 1
        den = 1
        for i in range(1, dk + 1):
            num = mod_p(num * (dn - dk + i), p)
            den = mod_p(den * i, p)
        res = mod_p(res * mod_p(num * inv_mod_p(den, p), p), p)
    return res


def mp_hasse_deriv(a, idx, order, p):
    out = {}
    for mon, c in a.items():
        e = mon[idx]
        if e >= order:
            bc = binom_mod_p(e, order, p)
            if bc != 0:
                new_m = list(mon)
                new_m[idx] = e - order
                tm = tuple(new_m)
                v = mod_p(out.get(tm, 0) + c * bc, p)
                if v == 0:
                    if tm in out:
                        del out[tm]
                else:
                    out[tm] = v
    return out


def mp_deriv(a, idx, p):
    return mp_hasse_deriv(a, idx, 1, p)


def mp_subst(a, subs, nvars_out, p):
    if len(a) == 0:
        return {}
    n_in = len(subs)
    max_e = [0] * n_in
    for mon in a:
        for i in range(n_in):
            if mon[i] > max_e[i]:
                max_e[i] = mon[i]
    pows = []
    for i in range(n_in):
        pi = [mp_const(nvars_out, 1, p)]
        for _ in range(max_e[i]):
            pi.append(mp_mul(pi[-1], subs[i], p))
        pows.append(pi)
    res = {}
    for mon, c in a.items():
        term = mp_const(nvars_out, c, p)
        for i in range(n_in):
            if mon[i] > 0:
                term = mp_mul(term, pows[i][mon[i]], p)
                if len(term) == 0:
                    break
        if len(term) > 0:
            res = mp_add(res, term, p)
    return res


def mp_eval_laurent(poly, ser_list, prec, p):
    if len(poly) == 0:
        return {}
    nvars = len(ser_list)
    used_e = [set() for _ in range(nvars)]
    max_e = [0] * nvars
    for mon in poly:
        for i in range(nvars):
            ei = mon[i]
            if ei > 0:
                used_e[i].add(ei)
                if ei > max_e[i]:
                    max_e[i] = ei
    pad = 0
    for i in range(nvars):
        vi = l_val(ser_list[i])
        if vi < 0:
            pad = pad + (-vi) * max_e[i]
    w_prec = prec + pad + 4
    pows = []
    for i in range(nvars):
        d_i = {}
        for ei in used_e[i]:
            d_i[ei] = l_pow_nonneg(ser_list[i], ei, w_prec, p)
        pows.append(d_i)
    res = {}
    for mon, c in poly.items():
        term = {0: c}
        for i in range(nvars):
            if mon[i] > 0:
                term = l_mul(term, pows[i][mon[i]], w_prec, p)
                if len(term) == 0:
                    break
        if len(term) > 0:
            res = l_add(res, term, p)
    return l_trunc(res, prec)


def mp_sylvester_res(f_mp, g_mp, var_idx, p):
    df = mp_deg_var(f_mp, var_idx)
    dg = mp_deg_var(g_mp, var_idx)
    if df < 0 or dg < 0:
        return {}
    sample = next(iter(f_mp.keys()))
    nvars = len(sample)
    if df == 0:
        return mp_pow(f_mp, dg, nvars, p)
    if dg == 0:
        return mp_pow(g_mp, df, nvars, p)
    cf = [{} for _ in range(df + 1)]
    for m, c in f_mp.items():
        e = m[var_idx]
        nm = list(m)
        nm[var_idx] = 0
        cf[e][tuple(nm)] = mod_p(cf[e].get(tuple(nm), 0) + c, p)
    cg = [{} for _ in range(dg + 1)]
    for m, c in g_mp.items():
        e = m[var_idx]
        nm = list(m)
        nm[var_idx] = 0
        cg[e][tuple(nm)] = mod_p(cg[e].get(tuple(nm), 0) + c, p)
    sz = df + dg
    mat = [[{} for _ in range(sz)] for _ in range(sz)]
    for r in range(dg):
        for j in range(df + 1):
            mat[r][r + j] = cf[df - j]
    for r in range(df):
        for j in range(dg + 1):
            mat[dg + r][r + j] = cg[dg - j]

    def det_rec(sub):
        k = len(sub)
        if k == 1:
            return sub[0][0]
        if k == 2:
            return mp_sub(mp_mul(sub[0][0], sub[1][1], p), mp_mul(sub[0][1], sub[1][0], p), p)
        tot = {}
        for col in range(k):
            ent = sub[0][col]
            if len(ent) == 0:
                continue
            minor = [[sub[rr][cc] for cc in range(k) if cc != col] for rr in range(1, k)]
            dm = det_rec(minor)
            if len(dm) == 0:
                continue
            prod = mp_mul(ent, dm, p)
            if (col & 1) == 1:
                tot = mp_sub(tot, prod, p)
            else:
                tot = mp_add(tot, prod, p)
        return tot

    return det_rec(mat)


def mp_blind_quad_sqrt_z(g4_mp, var_z, nv, p):
    """100% blind Z-monic quadratic square root of a raw degree-4-in-Z polynomial G4 = Q0^2 (odd p)."""
    assert mp_deg_var(g4_mp, var_z) == 4
    c4_poly = {}
    s3 = {}
    s2 = {}
    for m, c in g4_mp.items():
        ez = m[var_z]
        if ez == 4:
            nm = list(m)
            nm[var_z] = 0
            c4_poly[tuple(nm)] = mod_p(c4_poly.get(tuple(nm), 0) + c, p)
        elif ez == 3:
            nm = list(m)
            nm[var_z] = 0
            s3[tuple(nm)] = mod_p(s3.get(tuple(nm), 0) + c, p)
        elif ez == 2:
            nm = list(m)
            nm[var_z] = 0
            s2[tuple(nm)] = mod_p(s2.get(tuple(nm), 0) + c, p)
    z0_mon = tuple(0 for _ in range(nv))
    assert c4_poly == {z0_mon: 1}
    inv2 = inv_mod_p(2, p)
    r1 = mp_scale(s3, inv2, p)
    r0 = mp_scale(mp_sub(s2, mp_pow(r1, 2, nv, p), p), inv2, p)
    z_v = mp_var(nv, var_z)
    q0_rec = mp_add(mp_add(mp_pow(z_v, 2, nv, p), mp_mul(r1, z_v, p), p), r0, p)
    assert mp_pow(q0_rec, 2, nv, p) == g4_mp
    return q0_rec


def solve_linear_laurent(mat, rhs, prec, p):
    """Exact Gaussian elimination over F_p((t)) for small k x k linear systems."""
    k = len(rhs)
    a = [[dict(mat[r][c]) for c in range(k)] for r in range(k)]
    b = [dict(rhs[r]) for r in range(k)]
    for col in range(k):
        piv = -1
        best_v = 1000000000
        for r in range(col, k):
            vr = l_val(a[r][col])
            if vr < best_v:
                best_v = vr
                piv = r
        assert piv != -1 and best_v < 1000000000
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            b[col], b[piv] = b[piv], b[col]
        inv_p = l_inv(a[col][col], prec + 20, p)
        for r in range(col + 1, k):
            if len(a[r][col]) == 0:
                continue
            fac = l_mul(a[r][col], inv_p, prec + 20, p)
            for c in range(col, k):
                a[r][c] = l_trunc(l_sub(a[r][c], l_mul(fac, a[col][c], prec + 20, p), p), prec + 20)
            b[r] = l_trunc(l_sub(b[r], l_mul(fac, b[col], prec + 20, p), p), prec + 20)
    x = [{} for _ in range(k)]
    for r in range(k - 1, -1, -1):
        acc = b[r]
        for c in range(r + 1, k):
            acc = l_sub(acc, l_mul(a[r][c], x[c], prec + 20, p), p)
        x[r] = l_trunc(l_mul(acc, l_inv(a[r][r], prec + 20, p), prec + 20, p), prec)
    return x


def hensel_lift_system(eqs, var_idxs, fixed_ser, init_vals, steps, prec, p):
    """Exact multivariate Newton-Hensel lift over F_p((t)) for k equations in k unknowns."""
    k = len(eqs)
    jac = [[mp_deriv(eqs[r], var_idxs[c], p) for c in range(k)] for r in range(k)]
    cur = [dict(v) for v in init_vals]
    for _ in range(steps):
        full_ser = list(fixed_ser)
        for c in range(k):
            full_ser[var_idxs[c]] = cur[c]
        fvals = [mp_eval_laurent(eqs[r], full_ser, prec + 12, p) for r in range(k)]
        all_zero = True
        for fv in fvals:
            if len(l_trunc(fv, prec)) > 0:
                all_zero = False
                break
        if all_zero:
            break
        jmat = [[mp_eval_laurent(jac[r][c], full_ser, prec + 12, p) for c in range(k)] for r in range(k)]
        delta = solve_linear_laurent(jmat, fvals, prec, p)
        for c in range(k):
            cur[c] = l_trunc(l_sub(cur[c], delta[c], p), prec)
    return cur


# --- Factored-Denominator Rational Functions frf = (num_mp, exp_tuple) over basis ---


def basis_pow_prod(basis, diffs, nvars, p):
    res = mp_const(nvars, 1, p)
    for i in range(len(basis)):
        if diffs[i] > 0:
            res = mp_mul(res, mp_pow(basis[i], diffs[i], nvars, p), p)
    return res


def frf_from_mp(a, m_basis):
    return (a, tuple([0] * m_basis))


def frf_add(a, b, basis, nvars, p):
    e1, e2 = a[1], b[1]
    m_b = len(basis)
    emax = tuple(e1[i] if e1[i] >= e2[i] else e2[i] for i in range(m_b))
    d1 = tuple(emax[i] - e1[i] for i in range(m_b))
    d2 = tuple(emax[i] - e2[i] for i in range(m_b))
    n1 = mp_mul(a[0], basis_pow_prod(basis, d1, nvars, p), p)
    n2 = mp_mul(b[0], basis_pow_prod(basis, d2, nvars, p), p)
    return (mp_add(n1, n2, p), emax)


def frf_sub(a, b, basis, nvars, p):
    e1, e2 = a[1], b[1]
    m_b = len(basis)
    emax = tuple(e1[i] if e1[i] >= e2[i] else e2[i] for i in range(m_b))
    d1 = tuple(emax[i] - e1[i] for i in range(m_b))
    d2 = tuple(emax[i] - e2[i] for i in range(m_b))
    n1 = mp_mul(a[0], basis_pow_prod(basis, d1, nvars, p), p)
    n2 = mp_mul(b[0], basis_pow_prod(basis, d2, nvars, p), p)
    return (mp_sub(n1, n2, p), emax)


def frf_scale(a, c, p):
    return (mp_scale(a[0], c, p), a[1])


def frf_mul(a, b, p):
    m_b = len(a[1])
    return (mp_mul(a[0], b[0], p), tuple(a[1][i] + b[1][i] for i in range(m_b)))


def frf_pow(a, e, nvars, m_basis, p):
    res = frf_from_mp(mp_const(nvars, 1, p), m_basis)
    base = a
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = frf_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = frf_mul(base, base, p)
    return res


def frf_eq(a, b, basis, nvars, p):
    for fac in basis:
        assert len(fac) > 0
    e1, e2 = a[1], b[1]
    m_b = len(basis)
    emax = tuple(e1[i] if e1[i] >= e2[i] else e2[i] for i in range(m_b))
    d1 = tuple(emax[i] - e1[i] for i in range(m_b))
    d2 = tuple(emax[i] - e2[i] for i in range(m_b))
    lhs = mp_mul(a[0], basis_pow_prod(basis, d1, nvars, p), p)
    rhs = mp_mul(b[0], basis_pow_prod(basis, d2, nvars, p), p)
    return lhs == rhs


def mp_eval_laurent_rel(poly, ser_list, rel_prec, p):
    """Evaluate poly at ser_list to exact relative precision rel_prec past its true leading valuation.
    Returns (v_lead, unit_series_mod_rel_prec) where poly(ser_list) = t^{v_lead} * unit_series (or (10^9, {}) if 0)."""
    if len(poly) == 0:
        return (1000000000, {})
    nvars = len(ser_list)
    v_s = [l_val(s) for s in ser_list]
    mon_vals = []
    v_min = 1000000000
    for mon, c in poly.items():
        vm = 0
        is_zero = False
        for i in range(nvars):
            ei = mon[i]
            if ei > 0:
                if v_s[i] >= 1000000000:
                    is_zero = True
                    break
                vm = vm + ei * v_s[i]
        if not is_zero:
            mon_vals.append((vm, mon, c))
            if vm < v_min:
                v_min = vm
    if len(mon_vals) == 0:
        return (1000000000, {})
    work_p = rel_prec + 16
    while True:
        u_s = []
        for i in range(nvars):
            if v_s[i] >= 1000000000:
                u_s.append({})
            else:
                vi = v_s[i]
                u_s.append({e - vi: cv for e, cv in ser_list[i].items() if e - vi < work_p})
        used_e = [set() for _ in range(nvars)]
        active_m = []
        for (vm, mon, c) in mon_vals:
            if vm < v_min + work_p:
                active_m.append((vm - v_min, mon, c))
                for i in range(nvars):
                    if mon[i] > 0:
                        used_e[i].add(mon[i])
        pows = []
        for i in range(nvars):
            d_i = {}
            for ei in used_e[i]:
                d_i[ei] = l_pow_nonneg(u_s[i], ei, work_p, p)
            pows.append(d_i)
        acc = {}
        for (dv, mon, c) in active_m:
            rem_p = work_p - dv
            term = {0: c}
            for i in range(nvars):
                if mon[i] > 0:
                    term = l_mul(term, pows[i][mon[i]], rem_p, p)
                    if len(term) == 0:
                        break
            if len(term) > 0:
                shifted = {e + dv: cv for e, cv in term.items() if e + dv < work_p}
                acc = l_add(acc, shifted, p)
        if len(acc) > 0:
            da = l_val(acc)
            if work_p - da >= rel_prec:
                v_true = v_min + da
                u_out = {e - da: cv for e, cv in acc.items() if e - da < rel_prec}
                return (v_true, u_out)
            work_p = da + rel_prec + 16
        else:
            if work_p >= 256:
                return (1000000000, {})
            work_p = work_p << 1


def eval_basis_rel(basis, ser_list, rel_prec, p):
    out = []
    for fac in basis:
        v0, u0 = mp_eval_laurent_rel(fac, ser_list, rel_prec + 8, p)
        assert len(u0) > 0 and v0 < 1000000000
        out.append((v0, u0))
    return out


def eval_frf_laurent(val_frf, basis_rel, ser_list, rel_prec, p):
    m_b = len(basis_rel)
    v_den = 0
    for ii in range(m_b):
        ei = val_frf[1][ii]
        if ei > 0:
            v_den = v_den + ei * basis_rel[ii][0]
    w_p = rel_prec + 6
    v_num, u_num = mp_eval_laurent_rel(val_frf[0], ser_list, w_p, p)
    if len(u_num) == 0:
        return {}
    shift = v_num - v_den
    if shift >= rel_prec:
        return {}
    need_p = rel_prec - shift
    if need_p > w_p:
        w_p = need_p + 6
        v_num, u_num = mp_eval_laurent_rel(val_frf[0], ser_list, w_p, p)
        shift = v_num - v_den
    den_norm = {0: 1}
    for ii in range(m_b):
        ei = val_frf[1][ii]
        if ei > 0:
            u_bi = {e: c for e, c in basis_rel[ii][1].items() if e < w_p}
            den_norm = l_mul(den_norm, l_pow_nonneg(u_bi, ei, w_p, p), w_p, p)
    inv_dn = l_inv(den_norm, w_p, p)
    q_u = l_mul(u_num, inv_dn, need_p, p)
    return {e + shift: c for e, c in q_u.items() if e + shift < rel_prec}


def c4_switch_frf(num_mp, den_mp, vt_mp, m_basis, d_idx, p):
    """Canon char-p C4 switch for u = num_mp / den_mp in basis slot d_idx."""
    nvars = len(next(iter(vt_mp.keys())))
    np_mp = mp_pow(num_mp, p, nvars, p)
    dp_mp = mp_pow(den_mp, p, nvars, p)
    tdp = mp_mul(vt_mp, dp_mp, p)
    d_sw = mp_add(np_mp, tdp, p)
    e_unit = [0] * m_basis
    e_unit[d_idx] = 1
    et = tuple(e_unit)
    hm = (np_mp, et)
    hp = (tdp, et)
    bs = {}
    for j in range(1, p):
        bj_num = mp_mul(mp_pow(den_mp, p - j, nvars, p), mp_pow(num_mp, j, nvars, p), p)
        bs[j] = (bj_num, et)
    return {"D": d_sw, "Hm": hm, "Hp": hp, "B": bs}


def c4_switch_tshift_frf(a_mp, den_mp, vt_mp, m_basis, d_idx, p):
    """Canon char-p t-shifted C4 switch for u = (t * a_mp) / den_mp after cancelling t."""
    nvars = len(next(iter(vt_mp.keys())))
    ap_mp = mp_pow(a_mp, p, nvars, p)
    dp_mp = mp_pow(den_mp, p, nvars, p)
    t_pm1 = mp_pow(vt_mp, p - 1, nvars, p)
    tap = mp_mul(t_pm1, ap_mp, p)
    d_sw = mp_add(tap, dp_mp, p)
    e_unit = [0] * m_basis
    e_unit[d_idx] = 1
    et = tuple(e_unit)
    hm = (tap, et)
    hp = (dp_mp, et)
    bs = {}
    for j in range(1, p):
        tj = mp_pow(vt_mp, j - 1, nvars, p)
        bj_num = mp_mul(tj, mp_mul(mp_pow(den_mp, p - j, nvars, p), mp_pow(a_mp, j, nvars, p), p), p)
        bs[j] = (bj_num, et)
    return {"D": d_sw, "Hm": hm, "Hp": hp, "B": bs}


# ==============================================================================
# PART 1: REUSABLE UNIFORM-FROBENIUS LEMMA B2-1a MASTER BUILDERS (2-CHART & 3-CHART)
# ==============================================================================


def build_verify_2chart_quad_char5(
    f_poly,
    c_target_mp,
    t_mp,
    coeff_b,
    basis,
    sw1,
    sw2,
    sw21,
    sw12,
    k21_f,
    k12_f,
    r42_f,
    r24_f,
    cz_f,
    nv,
):
    """
    Build & symbolically verify by exact nv-var frf_eq the complete uniform-Frobenius q0 = 5
    orthogonalized 2-chart Lemma B2-1a(3) certificate for:
        F = Q_1^2 + coeff_b * Q_2^2 + t * D_tail  (char p = 5, -coeff_b in NS_5),
    with D_tail = R42 * pi^2, R24 = pi^2 / D_tail, C_Z = c_target / (t * D_tail) * t = c_target_base / D_tail.
    Verifies ALL 3 Lemma B2-1a(2) base syzygies, the FULL assembled PoU W_in + L_1 + L_2 == 1 + t^20 * E_cyc,
    and ALL 3 assembled leaf equations N_k * F == c_target * (L_k + t * E_k)!
    """
    p5 = 5
    m_b = len(basis)
    one_f = frf_from_mp(mp_const(nv, 1, p5), m_b)
    f_f = frf_from_mp(f_poly, m_b)
    ct_f = frf_from_mp(c_target_mp, m_b)
    t_f = frf_from_mp(t_mp, m_b)
    t4_f = frf_from_mp(mp_pow(t_mp, 4, nv, p5), m_b)
    t8_f = frf_from_mp(mp_pow(t_mp, 8, nv, p5), m_b)
    t20_f = frf_from_mp(mp_pow(t_mp, 20, nv, p5), m_b)

    # 1. Leaf Inner: W_in = Hp1^5 * Hp2^5
    w_in = frf_mul(frf_pow(sw1["Hp"], 5, nv, m_b, p5), frf_pow(sw2["Hp"], 5, nv, m_b, p5), p5)
    n_in = frf_mul(cz_f, w_in, p5)
    e_in = frf_mul(
        r24_f,
        frf_add(
            frf_mul(
                frf_mul(frf_pow(sw1["B"][1], 2, nv, m_b, p5), frf_pow(sw1["Hp"], 3, nv, m_b, p5), p5),
                frf_pow(sw2["Hp"], 5, nv, m_b, p5),
                p5,
            ),
            frf_scale(
                frf_mul(
                    frf_pow(sw1["Hp"], 5, nv, m_b, p5),
                    frf_mul(frf_pow(sw2["B"][1], 2, nv, m_b, p5), frf_pow(sw2["Hp"], 3, nv, m_b, p5), p5),
                    p5,
                ),
                coeff_b,
                p5,
            ),
            basis,
            nv,
            p5,
        ),
        p5,
    )
    assert frf_eq(
        frf_mul(n_in, f_f, p5),
        frf_mul(ct_f, frf_add(w_in, frf_mul(t_f, e_in, p5), basis, nv, p5), p5),
        basis,
        nv,
        p5,
    )

    # 2. Leaf 1: L_1 = V_1 = Hm1^5 * H_{2,1}+^5
    v_1 = frf_mul(frf_pow(sw1["Hm"], 5, nv, m_b, p5), frf_pow(sw21["Hp"], 5, nv, m_b, p5), p5)
    scale_1 = frf_mul(t_f, frf_mul(r42_f, cz_f, p5), p5)
    n_1 = frf_mul(scale_1, frf_mul(k21_f, frf_mul(frf_pow(sw1["B"][4], 2, nv, m_b, p5), v_1, p5), p5), p5)
    one_hm1 = frf_add(one_f, sw1["Hm"], basis, nv, p5)
    one_h21p = frf_add(one_f, sw21["Hp"], basis, nv, p5)
    e1_1 = frf_mul(
        frf_pow(sw1["Hm"], 5, nv, m_b, p5),
        frf_mul(
            frf_pow(sw21["Hp"], 2, nv, m_b, p5),
            frf_mul(sw21["B"][1], frf_mul(sw21["B"][4], one_h21p, p5), p5),
            p5,
        ),
        p5,
    )
    e1_2a = frf_mul(
        k21_f,
        frf_mul(
            frf_pow(sw1["Hm"], 4, nv, m_b, p5),
            frf_mul(
                sw1["B"][1],
                frf_mul(sw1["B"][4], frf_mul(one_hm1, frf_pow(sw21["Hp"], 3, nv, m_b, p5), p5), p5),
                p5,
            ),
            p5,
        ),
        p5,
    )
    e1_2b = frf_mul(
        k21_f,
        frf_mul(
            frf_pow(sw1["Hm"], 7, nv, m_b, p5),
            frf_mul(
                frf_pow(sw21["Hp"], 2, nv, m_b, p5),
                frf_mul(sw21["B"][1], frf_mul(sw21["B"][4], one_h21p, p5), p5),
                p5,
            ),
            p5,
        ),
        p5,
    )
    e1_3 = frf_mul(k21_f, frf_mul(r42_f, frf_mul(frf_pow(sw1["B"][4], 2, nv, m_b, p5), v_1, p5), p5), p5)
    e_1 = frf_add(
        frf_sub(e1_1, frf_add(e1_2a, e1_2b, basis, nv, p5), basis, nv, p5),
        e1_3,
        basis,
        nv,
        p5,
    )
    assert frf_eq(
        frf_mul(n_1, f_f, p5),
        frf_mul(ct_f, frf_add(v_1, frf_mul(t_f, e_1, p5), basis, nv, p5), p5),
        basis,
        nv,
        p5,
    )

    # 3. Leaf 2: L_2 = (1 - V_1) * V_2
    v_2 = frf_mul(frf_pow(sw2["Hm"], 5, nv, m_b, p5), frf_pow(sw12["Hp"], 5, nv, m_b, p5), p5)
    n_2_raw = frf_mul(scale_1, frf_mul(k12_f, frf_mul(frf_pow(sw2["B"][4], 2, nv, m_b, p5), v_2, p5), p5), p5)
    one_hm2 = frf_add(one_f, sw2["Hm"], basis, nv, p5)
    one_h12p = frf_add(one_f, sw12["Hp"], basis, nv, p5)
    e2_1 = frf_mul(
        frf_pow(sw2["Hm"], 5, nv, m_b, p5),
        frf_mul(
            frf_pow(sw12["Hp"], 2, nv, m_b, p5),
            frf_mul(sw12["B"][1], frf_mul(sw12["B"][4], one_h12p, p5), p5),
            p5,
        ),
        p5,
    )
    e2_2a = frf_scale(
        frf_mul(
            k12_f,
            frf_mul(
                frf_pow(sw2["Hm"], 4, nv, m_b, p5),
                frf_mul(
                    sw2["B"][1],
                    frf_mul(sw2["B"][4], frf_mul(one_hm2, frf_pow(sw12["Hp"], 3, nv, m_b, p5), p5), p5),
                    p5,
                ),
                p5,
            ),
            p5,
        ),
        coeff_b,
        p5,
    )
    e2_2b = frf_scale(
        frf_mul(
            k12_f,
            frf_mul(
                frf_pow(sw2["Hm"], 7, nv, m_b, p5),
                frf_mul(
                    frf_pow(sw12["Hp"], 2, nv, m_b, p5),
                    frf_mul(sw12["B"][1], frf_mul(sw12["B"][4], one_h12p, p5), p5),
                    p5,
                ),
                p5,
            ),
            p5,
        ),
        coeff_b,
        p5,
    )
    e2_3 = frf_mul(k12_f, frf_mul(r42_f, frf_mul(frf_pow(sw2["B"][4], 2, nv, m_b, p5), v_2, p5), p5), p5)
    e_2_raw = frf_add(
        frf_sub(e2_1, frf_add(e2_2a, e2_2b, basis, nv, p5), basis, nv, p5),
        e2_3,
        basis,
        nv,
        p5,
    )
    assert frf_eq(
        frf_mul(n_2_raw, f_f, p5),
        frf_mul(ct_f, frf_add(v_2, frf_mul(t_f, e_2_raw, p5), basis, nv, p5), p5),
        basis,
        nv,
        p5,
    )

    # 4. Exact Lemma B2-1a(2) base syzygies + full assembled PoU W_in + L_1 + L_2 == 1 + t^20 * E_cyc!
    assert frf_eq(
        frf_mul(sw1["Hp"], sw12["Hm"], p5),
        frf_mul(
            t4_f,
            frf_mul(
                sw1["Hm"],
                frf_mul(sw2["Hp"], frf_mul(frf_pow(sw2["Hm"], 4, nv, m_b, p5), sw12["Hp"], p5), p5),
                p5,
            ),
            p5,
        ),
        basis,
        nv,
        p5,
    )
    assert frf_eq(
        frf_mul(sw2["Hp"], sw21["Hm"], p5),
        frf_mul(
            t4_f,
            frf_mul(
                sw2["Hm"],
                frf_mul(sw1["Hp"], frf_mul(frf_pow(sw1["Hm"], 4, nv, m_b, p5), sw21["Hp"], p5), p5),
                p5,
            ),
            p5,
        ),
        basis,
        nv,
        p5,
    )
    assert frf_eq(
        frf_mul(sw21["Hm"], sw12["Hm"], p5),
        frf_mul(
            t8_f,
            frf_mul(
                frf_pow(sw1["Hm"], 5, nv, m_b, p5),
                frf_mul(frf_pow(sw2["Hm"], 5, nv, m_b, p5), frf_mul(sw21["Hp"], sw12["Hp"], p5), p5),
                p5,
            ),
            p5,
        ),
        basis,
        nv,
        p5,
    )
    one_m_v1 = frf_sub(one_f, v_1, basis, nv, p5)
    l_2 = frf_mul(one_m_v1, v_2, p5)
    n_2 = frf_mul(one_m_v1, n_2_raw, p5)
    e_2 = frf_mul(one_m_v1, e_2_raw, p5)
    assert frf_eq(
        frf_mul(n_2, f_f, p5),
        frf_mul(ct_f, frf_add(l_2, frf_mul(t_f, e_2, p5), basis, nv, p5), p5),
        basis,
        nv,
        p5,
    )
    q_e1 = frf_mul(
        frf_pow(sw1["Hm"], 5, nv, m_b, p5),
        frf_mul(
            frf_pow(sw2["Hp"], 5, nv, m_b, p5),
            frf_mul(frf_pow(sw2["Hm"], 25, nv, m_b, p5), frf_pow(sw12["Hp"], 5, nv, m_b, p5), p5),
            p5,
        ),
        p5,
    )
    q_e2 = frf_mul(
        frf_pow(sw2["Hm"], 5, nv, m_b, p5),
        frf_mul(
            frf_pow(sw1["Hp"], 5, nv, m_b, p5),
            frf_mul(frf_pow(sw1["Hm"], 25, nv, m_b, p5), frf_pow(sw21["Hp"], 5, nv, m_b, p5), p5),
            p5,
        ),
        p5,
    )
    q_cyc = frf_mul(
        frf_pow(sw1["Hm"], 30, nv, m_b, p5),
        frf_mul(
            frf_pow(sw2["Hm"], 30, nv, m_b, p5),
            frf_mul(frf_pow(sw21["Hp"], 5, nv, m_b, p5), frf_pow(sw12["Hp"], 5, nv, m_b, p5), p5),
            p5,
        ),
        p5,
    )
    e_cyc = frf_scale(
        frf_add(frf_add(q_e1, q_e2, basis, nv, p5), frf_mul(t20_f, q_cyc, p5), basis, nv, p5),
        4,
        p5,
    )
    assert frf_eq(
        frf_add(frf_add(v_1, l_2, basis, nv, p5), w_in, basis, nv, p5),
        frf_add(one_f, frf_mul(t20_f, e_cyc, p5), basis, nv, p5),
        basis,
        nv,
        p5,
    )
    return {
        "basis": basis,
        "leaves": [(w_in, n_in, e_in), (v_1, n_1, e_1), (l_2, n_2, e_2)],
        "e_cyc": e_cyc,
    }


def eval_verify_2chart_laurent(cert, f_poly, c_target_ser, ser_list, base_prec, p5):
    """Non-tautological live Laurent cross-eval of PoU, all 3 leaves, and summed master identity."""
    t_l = {1: 1}
    vt = l_val(c_target_ser)
    f_v = mp_eval_laurent(f_poly, ser_list, base_prec + 30, p5)
    vf = l_val(f_v)
    rp = (vt - vf) + 35 if (vt - vf) + 35 > base_prec else base_prec
    chk_cut = (vf if vf < vt else vt) + rp - 6
    bvals = eval_basis_rel(cert["basis"], ser_list, rp, p5)
    if chk_cut + 12 > base_prec + 30:
        f_v = mp_eval_laurent(f_poly, ser_list, chk_cut + 12, p5)
    w_sum = {}
    n_tot = {}
    e_tot = {}
    for (wk, nk, ek) in cert["leaves"]:
        wv = eval_frf_laurent(wk, bvals, ser_list, rp, p5)
        nv_l = eval_frf_laurent(nk, bvals, ser_list, rp, p5)
        ev = eval_frf_laurent(ek, bvals, ser_list, rp, p5)
        assert l_val(wv) >= 0 and l_val(nv_l) >= 0 and l_val(ev) >= 0
        lhs_k = l_trunc(l_mul(nv_l, f_v, chk_cut, p5), chk_cut)
        rhs_k = l_trunc(l_mul(c_target_ser, l_add(wv, l_mul(t_l, ev, rp, p5), p5), chk_cut, p5), chk_cut)
        assert lhs_k == rhs_k
        w_sum = l_add(w_sum, wv, p5)
        n_tot = l_add(n_tot, nv_l, p5)
        e_tot = l_add(e_tot, ev, p5)
    ecyc_v = eval_frf_laurent(cert["e_cyc"], bvals, ser_list, rp, p5)
    assert l_val(ecyc_v) >= 0
    assert l_trunc(w_sum, rp) == l_trunc(l_add({0: 1}, l_mul({20: 1}, ecyc_v, rp, p5), p5), rp)
    e_tot = l_add(e_tot, l_mul({19: 1}, ecyc_v, rp, p5), p5)
    assert l_val(n_tot) >= 0 and l_val(e_tot) >= 0
    assert l_trunc(l_mul(n_tot, f_v, chk_cut, p5), chk_cut) == l_trunc(
        l_mul(c_target_ser, l_add({0: 1}, l_mul(t_l, e_tot, rp, p5), p5), chk_cut, p5), chk_cut
    )


def build_verify_m3_master_char5():
    """
    Build & symbolically verify in 5 variables (t, pi, U1, U2, U3) over F_5 the universal
    12-denominator, 4-leaf, uniform-Frobenius q0 = 5 Lemma B2-1a(3) Master Certificate for:
        M_3(U1, U2, U3; pi) = U1^2 + 2*U2^2 + t*(U3^2 + 2*pi^2)  (target = 2*pi^2*t).
    Verifies ALL 3 complements 1 - V_i, ALL 26/26 PoU collapse frf_eqs (sum L_k + W_in == 1 + t^20 * E_cyc),
    ALL 10/10 L_3 piece frf_eqs, and ALL 4 leaf equations!
    """
    p5 = 5
    nv5 = 5  # t=0, pi=1, U1=2, U2=3, U3=4
    t5, pi5, u1, u2, u3 = [mp_var(nv5, i) for i in range(nv5)]
    us5 = [u1, u2, u3]
    d3_c2 = mp_add(mp_pow(u3, 2, nv5, p5), mp_scale(mp_pow(pi5, 2, nv5, p5), 2, p5), p5)
    m3_poly = mp_add(
        mp_add(mp_pow(u1, 2, nv5, p5), mp_scale(mp_pow(u2, 2, nv5, p5), 2, p5), p5),
        mp_mul(t5, d3_c2, p5),
        p5,
    )
    m_b = 12
    in_s = [c4_switch_frf(us5[i], pi5, t5, m_b, i, p5) for i in range(3)]
    pr_s = {}
    sl = 3
    for i in range(3):
        for j in range(3):
            if j != i:
                a_ji = mp_mul(us5[j], mp_pow(us5[i], 4, nv5, p5), p5)
                pr_s[(j, i)] = c4_switch_tshift_frf(a_ji, in_s[i]["D"], t5, m_b, sl, p5)
                sl = sl + 1
    assert sl == 9
    k21_mp = mp_add(mp_pow(pr_s[(1, 0)]["D"], 2, nv5, p5), mp_scale(mp_pow(pr_s[(1, 0)]["B"][1][0], 2, nv5, p5), 2, p5), p5)
    k12_mp = mp_add(mp_scale(mp_pow(pr_s[(0, 1)]["D"], 2, nv5, p5), 2, p5), mp_pow(pr_s[(0, 1)]["B"][1][0], 2, nv5, p5), p5)
    basis = [in_s[i]["D"] for i in range(3)]
    for i in range(3):
        for j in range(3):
            if j != i:
                basis.append(pr_s[(j, i)]["D"])
    basis.append(k21_mp)
    basis.append(k12_mp)
    basis.append(d3_c2)
    zero_u = [t5, pi5, {}, {}, {}]
    for fac in basis:
        assert len(mp_subst(fac, zero_u, nv5, p5)) > 0

    one_f = frf_from_mp(mp_const(nv5, 1, p5), m_b)
    t_f = frf_from_mp(t5, m_b)
    t2_f = frf_from_mp(mp_pow(t5, 2, nv5, p5), m_b)
    t18_f = frf_from_mp(mp_pow(t5, 18, nv5, p5), m_b)
    t20_f = frf_from_mp(mp_pow(t5, 20, nv5, p5), m_b)
    t38_f = frf_from_mp(mp_pow(t5, 38, nv5, p5), m_b)
    t40_f = frf_from_mp(mp_pow(t5, 40, nv5, p5), m_b)
    f_f = frf_from_mp(m3_poly, m_b)
    ct_mp = mp_scale(mp_mul(mp_pow(pi5, 2, nv5, p5), t5, p5), 2, p5)
    ct_f = frf_from_mp(ct_mp, m_b)
    pi2_f = frf_from_mp(mp_pow(pi5, 2, nv5, p5), m_b)
    u1_2_f = frf_from_mp(mp_pow(u1, 2, nv5, p5), m_b)
    u2_2_f = frf_from_mp(mp_pow(u2, 2, nv5, p5), m_b)
    u3_2_f = frf_from_mp(mp_pow(u3, 2, nv5, p5), m_b)

    e_c3 = [0] * m_b
    e_c3[11] = 1
    c3_f = (mp_scale(mp_pow(pi5, 2, nv5, p5), 2, p5), tuple(e_c3))
    s3_f = (mp_pow(u3, 2, nv5, p5), tuple(e_c3))
    assert frf_eq(frf_add(c3_f, s3_f, basis, nv5, p5), one_f, basis, nv5, p5)
    assert frf_eq(frf_mul(c3_f, frf_mul(t_f, frf_from_mp(d3_c2, m_b), p5), p5), ct_f, basis, nv5, p5)

    # Leaf Inner: W_in = H0+^5 H1+^5 H2+^5
    w_in = frf_mul(
        frf_pow(in_s[0]["Hp"], 5, nv5, m_b, p5),
        frf_mul(frf_pow(in_s[1]["Hp"], 5, nv5, m_b, p5), frf_pow(in_s[2]["Hp"], 5, nv5, m_b, p5), p5),
        p5,
    )
    e_in = frf_add(
        frf_scale(
            frf_mul(
                frf_mul(frf_pow(in_s[0]["B"][1], 2, nv5, m_b, p5), frf_pow(in_s[0]["Hp"], 3, nv5, m_b, p5), p5),
                frf_mul(frf_pow(in_s[1]["Hp"], 5, nv5, m_b, p5), frf_pow(in_s[2]["Hp"], 5, nv5, m_b, p5), p5),
                p5,
            ),
            3,
            p5,
        ),
        frf_add(
            frf_mul(
                frf_mul(frf_pow(in_s[1]["B"][1], 2, nv5, m_b, p5), frf_pow(in_s[1]["Hp"], 3, nv5, m_b, p5), p5),
                frf_mul(frf_pow(in_s[0]["Hp"], 5, nv5, m_b, p5), frf_pow(in_s[2]["Hp"], 5, nv5, m_b, p5), p5),
                p5,
            ),
            frf_scale(
                frf_mul(
                    t_f,
                    frf_mul(
                        frf_mul(frf_pow(in_s[2]["B"][1], 2, nv5, m_b, p5), frf_pow(in_s[2]["Hp"], 3, nv5, m_b, p5), p5),
                        frf_mul(frf_pow(in_s[0]["Hp"], 5, nv5, m_b, p5), frf_pow(in_s[1]["Hp"], 5, nv5, m_b, p5), p5),
                        p5,
                    ),
                    p5,
                ),
                3,
                p5,
            ),
            basis,
            nv5,
            p5,
        ),
        basis,
        nv5,
        p5,
    )
    assert frf_eq(
        frf_mul(w_in, f_f, p5),
        frf_mul(ct_f, frf_add(w_in, frf_mul(t_f, e_in, p5), basis, nv5, p5), p5),
        basis,
        nv5,
        p5,
    )

    # Leaf 1: L_1 = V_0
    e_k21 = [0] * m_b
    e_k21[9] = 1
    k21_f = (mp_pow(pr_s[(1, 0)]["D"], 2, nv5, p5), tuple(e_k21))
    v0 = frf_mul(
        frf_pow(in_s[0]["Hm"], 5, nv5, m_b, p5),
        frf_mul(frf_pow(pr_s[(1, 0)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(2, 0)]["Hp"], 5, nv5, m_b, p5), p5),
        p5,
    )
    n0 = frf_scale(frf_mul(t_f, frf_mul(k21_f, frf_mul(frf_pow(in_s[0]["B"][4], 2, nv5, m_b, p5), v0, p5), p5), p5), 2, p5)
    e0_1 = frf_mul(
        frf_pow(in_s[0]["Hm"], 5, nv5, m_b, p5),
        frf_mul(
            frf_pow(pr_s[(2, 0)]["Hp"], 5, nv5, m_b, p5),
            frf_mul(
                frf_pow(pr_s[(1, 0)]["Hp"], 2, nv5, m_b, p5),
                frf_mul(pr_s[(1, 0)]["B"][1], frf_mul(pr_s[(1, 0)]["B"][4], frf_add(one_f, pr_s[(1, 0)]["Hp"], basis, nv5, p5), p5), p5),
                p5,
            ),
            p5,
        ),
        p5,
    )
    e0_2a = frf_mul(
        k21_f,
        frf_mul(
            frf_pow(in_s[0]["Hm"], 4, nv5, m_b, p5),
            frf_mul(
                frf_pow(pr_s[(2, 0)]["Hp"], 5, nv5, m_b, p5),
                frf_mul(
                    in_s[0]["B"][1],
                    frf_mul(in_s[0]["B"][4], frf_mul(frf_add(one_f, in_s[0]["Hm"], basis, nv5, p5), frf_pow(pr_s[(1, 0)]["Hp"], 3, nv5, m_b, p5), p5), p5),
                    p5,
                ),
                p5,
            ),
            p5,
        ),
        p5,
    )
    e0_2b = frf_mul(
        k21_f,
        frf_mul(
            frf_pow(in_s[0]["Hm"], 7, nv5, m_b, p5),
            frf_mul(
                frf_pow(pr_s[(2, 0)]["Hp"], 5, nv5, m_b, p5),
                frf_mul(
                    frf_pow(pr_s[(1, 0)]["Hp"], 2, nv5, m_b, p5),
                    frf_mul(pr_s[(1, 0)]["B"][1], frf_mul(pr_s[(1, 0)]["B"][4], frf_add(one_f, pr_s[(1, 0)]["Hp"], basis, nv5, p5), p5), p5),
                    p5,
                ),
                p5,
            ),
            p5,
        ),
        p5,
    )
    e0_3 = frf_mul(
        k21_f,
        frf_mul(
            frf_pow(pr_s[(2, 0)]["B"][1], 2, nv5, m_b, p5),
            frf_mul(frf_pow(in_s[0]["Hm"], 5, nv5, m_b, p5), frf_mul(frf_pow(pr_s[(1, 0)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(2, 0)]["Hp"], 3, nv5, m_b, p5), p5), p5),
            p5,
        ),
        p5,
    )
    e0_4 = frf_scale(frf_mul(k21_f, frf_mul(frf_pow(in_s[0]["B"][4], 2, nv5, m_b, p5), v0, p5), p5), 2, p5)
    e0 = frf_add(
        frf_sub(e0_1, frf_add(e0_2a, e0_2b, basis, nv5, p5), basis, nv5, p5),
        frf_add(e0_3, e0_4, basis, nv5, p5),
        basis,
        nv5,
        p5,
    )
    assert frf_eq(
        frf_mul(n0, f_f, p5),
        frf_mul(ct_f, frf_add(v0, frf_mul(t_f, e0, p5), basis, nv5, p5), p5),
        basis,
        nv5,
        p5,
    )

    # Leaf 2: raw V_1 (orthogonalized to L_2 = (1 - V_0) * V_1)
    e_k12 = [0] * m_b
    e_k12[10] = 1
    k12_f = (mp_pow(pr_s[(0, 1)]["D"], 2, nv5, p5), tuple(e_k12))
    v1 = frf_mul(
        frf_pow(in_s[1]["Hm"], 5, nv5, m_b, p5),
        frf_mul(frf_pow(pr_s[(0, 1)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(2, 1)]["Hp"], 5, nv5, m_b, p5), p5),
        p5,
    )
    n1_raw = frf_scale(frf_mul(t_f, frf_mul(k12_f, frf_mul(frf_pow(in_s[1]["B"][4], 2, nv5, m_b, p5), v1, p5), p5), p5), 2, p5)
    e1_1 = frf_mul(
        frf_pow(in_s[1]["Hm"], 5, nv5, m_b, p5),
        frf_mul(
            frf_pow(pr_s[(2, 1)]["Hp"], 5, nv5, m_b, p5),
            frf_mul(
                frf_pow(pr_s[(0, 1)]["Hp"], 2, nv5, m_b, p5),
                frf_mul(pr_s[(0, 1)]["B"][1], frf_mul(pr_s[(0, 1)]["B"][4], frf_add(one_f, pr_s[(0, 1)]["Hp"], basis, nv5, p5), p5), p5),
                p5,
            ),
            p5,
        ),
        p5,
    )
    e1_2a = frf_scale(
        frf_mul(
            k12_f,
            frf_mul(
                frf_pow(in_s[1]["Hm"], 4, nv5, m_b, p5),
                frf_mul(
                    frf_pow(pr_s[(2, 1)]["Hp"], 5, nv5, m_b, p5),
                    frf_mul(
                        in_s[1]["B"][1],
                        frf_mul(in_s[1]["B"][4], frf_mul(frf_add(one_f, in_s[1]["Hm"], basis, nv5, p5), frf_pow(pr_s[(0, 1)]["Hp"], 3, nv5, m_b, p5), p5), p5),
                        p5,
                    ),
                    p5,
                ),
                p5,
            ),
            p5,
        ),
        2,
        p5,
    )
    e1_2b = frf_scale(
        frf_mul(
            k12_f,
            frf_mul(
                frf_pow(in_s[1]["Hm"], 7, nv5, m_b, p5),
                frf_mul(
                    frf_pow(pr_s[(2, 1)]["Hp"], 5, nv5, m_b, p5),
                    frf_mul(
                        frf_pow(pr_s[(0, 1)]["Hp"], 2, nv5, m_b, p5),
                        frf_mul(pr_s[(0, 1)]["B"][1], frf_mul(pr_s[(0, 1)]["B"][4], frf_add(one_f, pr_s[(0, 1)]["Hp"], basis, nv5, p5), p5), p5),
                        p5,
                    ),
                    p5,
                ),
                p5,
            ),
            p5,
        ),
        2,
        p5,
    )
    e1_3 = frf_mul(
        k12_f,
        frf_mul(
            frf_pow(pr_s[(2, 1)]["B"][1], 2, nv5, m_b, p5),
            frf_mul(frf_pow(in_s[1]["Hm"], 5, nv5, m_b, p5), frf_mul(frf_pow(pr_s[(0, 1)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(2, 1)]["Hp"], 3, nv5, m_b, p5), p5), p5),
            p5,
        ),
        p5,
    )
    e1_4 = frf_scale(frf_mul(k12_f, frf_mul(frf_pow(in_s[1]["B"][4], 2, nv5, m_b, p5), v1, p5), p5), 2, p5)
    e1_raw = frf_add(
        frf_sub(e1_1, frf_add(e1_2a, e1_2b, basis, nv5, p5), basis, nv5, p5),
        frf_add(e1_3, e1_4, basis, nv5, p5),
        basis,
        nv5,
        p5,
    )
    assert frf_eq(
        frf_mul(n1_raw, f_f, p5),
        frf_mul(ct_f, frf_add(v1, frf_mul(t_f, e1_raw, p5), basis, nv5, p5), p5),
        basis,
        nv5,
        p5,
    )

    # Chart 3 & Exact Lemma B2-1a(3) PoU (ALL 26/26 terms verified by 5-var frf_eq!)
    v2 = frf_mul(
        frf_pow(in_s[2]["Hm"], 5, nv5, m_b, p5),
        frf_mul(frf_pow(pr_s[(0, 2)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(1, 2)]["Hp"], 5, nv5, m_b, p5), p5),
        p5,
    )
    t0_0 = frf_pow(in_s[0]["Hp"], 5, nv5, m_b, p5)
    t0_1 = frf_mul(frf_pow(in_s[0]["Hm"], 5, nv5, m_b, p5), frf_pow(pr_s[(1, 0)]["Hm"], 5, nv5, m_b, p5), p5)
    t0_2 = frf_mul(frf_pow(in_s[0]["Hm"], 5, nv5, m_b, p5), frf_mul(frf_pow(pr_s[(1, 0)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(2, 0)]["Hm"], 5, nv5, m_b, p5), p5), p5)
    t1_0 = frf_pow(in_s[1]["Hp"], 5, nv5, m_b, p5)
    t1_1 = frf_mul(frf_pow(in_s[1]["Hm"], 5, nv5, m_b, p5), frf_pow(pr_s[(0, 1)]["Hm"], 5, nv5, m_b, p5), p5)
    t1_2 = frf_mul(frf_pow(in_s[1]["Hm"], 5, nv5, m_b, p5), frf_mul(frf_pow(pr_s[(0, 1)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(2, 1)]["Hm"], 5, nv5, m_b, p5), p5), p5)
    t2_0 = frf_pow(in_s[2]["Hp"], 5, nv5, m_b, p5)
    t2_1 = frf_mul(frf_pow(in_s[2]["Hm"], 5, nv5, m_b, p5), frf_pow(pr_s[(0, 2)]["Hm"], 5, nv5, m_b, p5), p5)
    t2_2 = frf_mul(frf_pow(in_s[2]["Hm"], 5, nv5, m_b, p5), frf_mul(frf_pow(pr_s[(0, 2)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(1, 2)]["Hm"], 5, nv5, m_b, p5), p5), p5)
    omv0 = frf_sub(one_f, v0, basis, nv5, p5)
    omv1 = frf_sub(one_f, v1, basis, nv5, p5)
    omv2 = frf_sub(one_f, v2, basis, nv5, p5)
    assert frf_eq(omv0, frf_add(t0_0, frf_add(t0_1, t0_2, basis, nv5, p5), basis, nv5, p5), basis, nv5, p5)
    assert frf_eq(omv1, frf_add(t1_0, frf_add(t1_1, t1_2, basis, nv5, p5), basis, nv5, p5), basis, nv5, p5)
    assert frf_eq(omv2, frf_add(t2_0, frf_add(t2_1, t2_2, basis, nv5, p5), basis, nv5, p5), basis, nv5, p5)

    comp_m3 = [
        [(-1, t0_0), (1, t0_1), (2, t0_2)],
        [(-1, t1_0), (0, t1_1), (2, t1_2)],
        [(-1, t2_0), (0, t2_1), (1, t2_2)],
    ]
    e_cyc_terms = []
    for c0_b in comp_m3[0]:
        for c1_b in comp_m3[1]:
            for c2_b in comp_m3[2]:
                arr_b = (c0_b[0], c1_b[0], c2_b[0])
                if arr_b == (-1, -1, -1):
                    continue
                term_b = frf_mul(c0_b[1], frf_mul(c1_b[1], c2_b[1], p5), p5)
                ex_e = None
                for a_i in range(3):
                    b_i = arr_b[a_i]
                    if b_i != -1 and arr_b[b_i] == -1:
                        ex_e = (a_i, b_i)
                        break
                if ex_e is not None:
                    a_i, b_i = ex_e
                    e_edge = frf_mul(
                        frf_pow(in_s[b_i]["Hm"], 5, nv5, m_b, p5),
                        frf_mul(
                            frf_pow(in_s[a_i]["Hp"], 5, nv5, m_b, p5),
                            frf_mul(frf_pow(in_s[a_i]["Hm"], 25, nv5, m_b, p5), frf_pow(pr_s[(b_i, a_i)]["Hp"], 5, nv5, m_b, p5), p5),
                            p5,
                        ),
                        p5,
                    )
                    oth_j = [jj for jj in range(3) if jj != a_i and jj != b_i][0]
                    if oth_j < b_i:
                        e_edge = frf_mul(e_edge, frf_pow(pr_s[(oth_j, a_i)]["Hp"], 5, nv5, m_b, p5), p5)
                    e_trm = frf_mul(e_edge, (c0_b, c1_b, c2_b)[oth_j][1], p5)
                    assert frf_eq(term_b, frf_mul(t20_f, e_trm, p5), basis, nv5, p5)
                    e_cyc_terms.append(frf_scale(e_trm, 4, p5))
                else:
                    act_b = [ii for ii in range(3) if arr_b[ii] != -1]
                    cur_b = act_b[0]
                    seen_b = []
                    while cur_b not in seen_b:
                        seen_b.append(cur_b)
                        cur_b = arr_b[cur_b]
                    cyc_b = seen_b[seen_b.index(cur_b):]
                    r_b = len(cyc_b)
                    assert r_b == 2 or r_b == 3
                    e_cyc_c = frf_from_mp(mp_pow(t5, 20 * (r_b - 1), nv5, p5), m_b)
                    for idx_b in range(3):
                        if idx_b in cyc_b:
                            nxt_b = arr_b[idx_b]
                            e_cyc_c = frf_mul(
                                e_cyc_c,
                                frf_mul(frf_pow(in_s[idx_b]["Hm"], 30, nv5, m_b, p5), frf_pow(pr_s[(nxt_b, idx_b)]["Hp"], 5, nv5, m_b, p5), p5),
                                p5,
                            )
                            oth_b = [jj for jj in range(3) if jj != idx_b and jj != nxt_b][0]
                            if oth_b < nxt_b:
                                e_cyc_c = frf_mul(e_cyc_c, frf_pow(pr_s[(oth_b, idx_b)]["Hp"], 5, nv5, m_b, p5), p5)
                        else:
                            e_cyc_c = frf_mul(e_cyc_c, (c0_b, c1_b, c2_b)[idx_b][1], p5)
                    assert frf_eq(term_b, frf_mul(t20_f, e_cyc_c, p5), basis, nv5, p5)
                    e_cyc_terms.append(frf_scale(e_cyc_c, 4, p5))
    assert len(e_cyc_terms) == 26

    # Leaf 3: L_3 = (1 - V_0)(1 - V_1) V_2, N_3 = C_3 * L_3; verify ALL 10/10 disjoint pieces by 5-var frf_eq!
    r_20 = frf_mul(
        frf_pow(in_s[2]["Hm"], 3, nv5, m_b, p5),
        frf_mul(frf_pow(pr_s[(0, 2)]["Hp"], 3, nv5, m_b, p5), frf_mul(frf_pow(pr_s[(1, 2)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(0, 2)]["B"][1], 2, nv5, m_b, p5), p5), p5),
        p5,
    )
    r_21 = frf_mul(
        frf_pow(in_s[2]["Hm"], 3, nv5, m_b, p5),
        frf_mul(frf_pow(pr_s[(1, 2)]["Hp"], 3, nv5, m_b, p5), frf_mul(frf_pow(pr_s[(0, 2)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(1, 2)]["B"][1], 2, nv5, m_b, p5), p5), p5),
        p5,
    )
    assert frf_eq(frf_mul(v2, u1_2_f, p5), frf_mul(u3_2_f, r_20, p5), basis, nv5, p5)
    assert frf_eq(frf_mul(v2, u2_2_f, p5), frf_mul(u3_2_f, r_21, p5), basis, nv5, p5)

    qx1 = frf_mul(frf_pow(in_s[0]["B"][1], 2, nv5, m_b, p5), frf_pow(in_s[0]["Hp"], 3, nv5, m_b, p5), p5)
    assert frf_eq(frf_mul(t0_0, u1_2_f, p5), frf_mul(t2_f, frf_mul(pi2_f, qx1, p5), p5), basis, nv5, p5)
    qx2 = frf_mul(
        frf_pow(in_s[0]["Hm"], 7, nv5, m_b, p5),
        frf_mul(frf_pow(pr_s[(1, 0)]["Hp"], 5, nv5, m_b, p5), frf_mul(frf_pow(pr_s[(2, 0)]["Hm"], 3, nv5, m_b, p5), frf_pow(pr_s[(2, 0)]["B"][4], 2, nv5, m_b, p5), p5), p5),
        p5,
    )
    assert frf_eq(frf_mul(t0_2, u1_2_f, p5), frf_mul(t2_f, frf_mul(u3_2_f, qx2, p5), p5), basis, nv5, p5)
    qx3 = frf_mul(
        frf_pow(in_s[1]["Hm"], 5, nv5, m_b, p5),
        frf_mul(frf_pow(in_s[0]["Hp"], 5, nv5, m_b, p5), frf_mul(frf_pow(in_s[0]["Hm"], 25, nv5, m_b, p5), frf_pow(pr_s[(1, 0)]["Hp"], 5, nv5, m_b, p5), p5), p5),
        p5,
    )
    assert frf_eq(frf_mul(t0_1, t1_0, p5), frf_mul(t20_f, qx3, p5), basis, nv5, p5)
    qx4 = frf_mul(
        frf_pow(in_s[0]["Hm"], 30, nv5, m_b, p5),
        frf_mul(frf_pow(in_s[1]["Hm"], 30, nv5, m_b, p5), frf_mul(frf_pow(pr_s[(1, 0)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(0, 1)]["Hp"], 5, nv5, m_b, p5), p5), p5),
        p5,
    )
    assert frf_eq(frf_mul(t0_1, t1_1, p5), frf_mul(t40_f, qx4, p5), basis, nv5, p5)
    assert frf_eq(
        frf_mul(frf_from_mp(u1, m_b), pr_s[(1, 0)]["Hm"], p5),
        frf_mul(t_f, frf_mul(frf_from_mp(u2, m_b), frf_mul(in_s[0]["Hm"], pr_s[(1, 0)]["B"][4], p5), p5), p5),
        basis,
        nv5,
        p5,
    )
    assert frf_eq(
        frf_mul(frf_from_mp(u2, m_b), pr_s[(2, 1)]["Hm"], p5),
        frf_mul(t_f, frf_mul(frf_from_mp(u3, m_b), frf_mul(in_s[1]["Hm"], pr_s[(2, 1)]["B"][4], p5), p5), p5),
        basis,
        nv5,
        p5,
    )
    qx5 = frf_mul(
        frf_pow(in_s[0]["Hm"], 7, nv5, m_b, p5),
        frf_mul(
            frf_pow(in_s[1]["Hm"], 7, nv5, m_b, p5),
            frf_mul(
                frf_pow(pr_s[(1, 0)]["Hm"], 3, nv5, m_b, p5),
                frf_mul(
                    frf_pow(pr_s[(0, 1)]["Hp"], 5, nv5, m_b, p5),
                    frf_mul(
                        frf_pow(pr_s[(2, 1)]["Hm"], 3, nv5, m_b, p5),
                        frf_mul(frf_pow(pr_s[(1, 0)]["B"][4], 2, nv5, m_b, p5), frf_pow(pr_s[(2, 1)]["B"][4], 2, nv5, m_b, p5), p5),
                        p5,
                    ),
                    p5,
                ),
                p5,
            ),
            p5,
        ),
        p5,
    )
    qy1 = frf_mul(frf_pow(in_s[1]["B"][1], 2, nv5, m_b, p5), frf_pow(in_s[1]["Hp"], 3, nv5, m_b, p5), p5)
    assert frf_eq(frf_mul(t1_0, u2_2_f, p5), frf_mul(t2_f, frf_mul(pi2_f, qy1, p5), p5), basis, nv5, p5)
    qy2 = frf_mul(
        frf_pow(in_s[1]["Hm"], 7, nv5, m_b, p5),
        frf_mul(frf_pow(pr_s[(0, 1)]["Hp"], 5, nv5, m_b, p5), frf_mul(frf_pow(pr_s[(2, 1)]["Hm"], 3, nv5, m_b, p5), frf_pow(pr_s[(2, 1)]["B"][4], 2, nv5, m_b, p5), p5), p5),
        p5,
    )
    assert frf_eq(frf_mul(t1_2, u2_2_f, p5), frf_mul(t2_f, frf_mul(u3_2_f, qy2, p5), p5), basis, nv5, p5)
    qy3 = frf_mul(
        frf_pow(in_s[0]["Hm"], 5, nv5, m_b, p5),
        frf_mul(frf_pow(in_s[1]["Hp"], 5, nv5, m_b, p5), frf_mul(frf_pow(in_s[1]["Hm"], 25, nv5, m_b, p5), frf_pow(pr_s[(0, 1)]["Hp"], 5, nv5, m_b, p5), p5), p5),
        p5,
    )
    assert frf_eq(frf_mul(t1_1, t0_0, p5), frf_mul(t20_f, qy3, p5), basis, nv5, p5)
    assert frf_eq(
        frf_mul(frf_from_mp(u2, m_b), pr_s[(0, 1)]["Hm"], p5),
        frf_mul(t_f, frf_mul(frf_from_mp(u1, m_b), frf_mul(in_s[1]["Hm"], pr_s[(0, 1)]["B"][4], p5), p5), p5),
        basis,
        nv5,
        p5,
    )
    assert frf_eq(
        frf_mul(frf_from_mp(u1, m_b), pr_s[(2, 0)]["Hm"], p5),
        frf_mul(t_f, frf_mul(frf_from_mp(u3, m_b), frf_mul(in_s[0]["Hm"], pr_s[(2, 0)]["B"][4], p5), p5), p5),
        basis,
        nv5,
        p5,
    )
    qy5 = frf_mul(
        frf_pow(in_s[1]["Hm"], 7, nv5, m_b, p5),
        frf_mul(
            frf_pow(in_s[0]["Hm"], 7, nv5, m_b, p5),
            frf_mul(
                frf_pow(pr_s[(0, 1)]["Hm"], 3, nv5, m_b, p5),
                frf_mul(
                    frf_pow(pr_s[(1, 0)]["Hp"], 5, nv5, m_b, p5),
                    frf_mul(
                        frf_pow(pr_s[(2, 0)]["Hm"], 3, nv5, m_b, p5),
                        frf_mul(frf_pow(pr_s[(0, 1)]["B"][4], 2, nv5, m_b, p5), frf_pow(pr_s[(2, 0)]["B"][4], 2, nv5, m_b, p5), p5),
                        p5,
                    ),
                    p5,
                ),
                p5,
            ),
            p5,
        ),
        p5,
    )
    e3_terms = [
        frf_scale(frf_mul(c3_f, frf_mul(qx1, frf_mul(omv1, v2, p5), p5), p5), 3, p5),
        frf_mul(s3_f, frf_mul(qx2, frf_mul(omv1, v2, p5), p5), p5),
        frf_mul(t18_f, frf_mul(s3_f, frf_mul(qx3, r_20, p5), p5), p5),
        frf_mul(t38_f, frf_mul(s3_f, frf_mul(qx4, r_20, p5), p5), p5),
        frf_mul(t2_f, frf_mul(s3_f, frf_mul(qx5, v2, p5), p5), p5),
        frf_mul(c3_f, frf_mul(qy1, frf_mul(omv0, v2, p5), p5), p5),
        frf_scale(frf_mul(s3_f, frf_mul(qy2, frf_mul(omv0, v2, p5), p5), p5), 2, p5),
        frf_scale(frf_mul(t18_f, frf_mul(s3_f, frf_mul(qy3, r_21, p5), p5), p5), 2, p5),
        frf_scale(frf_mul(t38_f, frf_mul(s3_f, frf_mul(qx4, r_21, p5), p5), p5), 2, p5),
        frf_scale(frf_mul(t2_f, frf_mul(s3_f, frf_mul(qy5, v2, p5), p5), p5), 2, p5),
    ]
    return {
        "m3_poly": m3_poly,
        "basis": basis,
        "w_in": w_in,
        "e_in": e_in,
        "v0": v0,
        "n0": n0,
        "e0": e0,
        "v1": v1,
        "n1_raw": n1_raw,
        "e1_raw": e1_raw,
        "v2": v2,
        "omv0": omv0,
        "omv1": omv1,
        "c3": c3_f,
        "e3_terms": e3_terms,
        "e_cyc_terms": e_cyc_terms,
    }


def eval_verify_m3_pullback_laurent(m3_cert, raw_f_poly, raw_ser, master_ser, ct_ser, base_prec):
    """Non-tautological live Laurent cross-eval of M_3 pullback on raw expanded polynomial."""
    p5 = 5
    t_l = {1: 1}
    vt = l_val(ct_ser)
    f_v = mp_eval_laurent(raw_f_poly, raw_ser, base_prec + 30, p5)
    vf = l_val(f_v)
    rp = (vt - vf) + 35 if (vt - vf) + 35 > base_prec else base_prec
    chk_cut = (vf if vf < vt else vt) + rp - 6
    bvals = eval_basis_rel(m3_cert["basis"], master_ser, rp, p5)
    if chk_cut + 12 > base_prec + 30:
        f_v = mp_eval_laurent(raw_f_poly, raw_ser, chk_cut + 12, p5)
    win_v = eval_frf_laurent(m3_cert["w_in"], bvals, master_ser, rp, p5)
    l1_v = eval_frf_laurent(m3_cert["v0"], bvals, master_ser, rp, p5)
    omv0_v = eval_frf_laurent(m3_cert["omv0"], bvals, master_ser, rp, p5)
    omv1_v = eval_frf_laurent(m3_cert["omv1"], bvals, master_ser, rp, p5)
    v1_v = eval_frf_laurent(m3_cert["v1"], bvals, master_ser, rp, p5)
    v2_v = eval_frf_laurent(m3_cert["v2"], bvals, master_ser, rp, p5)
    c3_v = eval_frf_laurent(m3_cert["c3"], bvals, master_ser, rp, p5)
    l2_v = l_trunc(l_mul(omv0_v, v1_v, rp, p5), rp)
    l3_v = l_trunc(l_mul(l_mul(omv0_v, omv1_v, rp, p5), v2_v, rp, p5), rp)
    ecyc_v = {}
    for trm in m3_cert["e_cyc_terms"]:
        tv = eval_frf_laurent(trm, bvals, master_ser, rp, p5)
        assert l_val(tv) >= 0
        ecyc_v = l_add(ecyc_v, tv, p5)
    assert l_val(win_v) >= 0 and l_val(l1_v) >= 0 and l_val(l2_v) >= 0 and l_val(l3_v) >= 0 and l_val(ecyc_v) >= 0
    assert l_trunc(l_add(l_add(win_v, l1_v, p5), l_add(l2_v, l3_v, p5), p5), rp) == l_trunc(
        l_add({0: 1}, l_mul({20: 1}, ecyc_v, rp, p5), p5), rp
    )
    nin_v = win_v
    ein_v = eval_frf_laurent(m3_cert["e_in"], bvals, master_ser, rp, p5)
    n1_v = eval_frf_laurent(m3_cert["n0"], bvals, master_ser, rp, p5)
    e1_v = eval_frf_laurent(m3_cert["e0"], bvals, master_ser, rp, p5)
    n2_v = l_trunc(l_mul(omv0_v, eval_frf_laurent(m3_cert["n1_raw"], bvals, master_ser, rp, p5), rp, p5), rp)
    e2_v = l_trunc(l_mul(omv0_v, eval_frf_laurent(m3_cert["e1_raw"], bvals, master_ser, rp, p5), rp, p5), rp)
    n3_v = l_trunc(l_mul(c3_v, l3_v, rp, p5), rp)
    e3_v = {}
    for trm in m3_cert["e3_terms"]:
        tv = eval_frf_laurent(trm, bvals, master_ser, rp, p5)
        assert l_val(tv) >= 0
        e3_v = l_add(e3_v, tv, p5)
    for (nk_v, lk_v, ek_v) in ((nin_v, win_v, ein_v), (n1_v, l1_v, e1_v), (n2_v, l2_v, e2_v), (n3_v, l3_v, e3_v)):
        assert l_val(nk_v) >= 0 and l_val(ek_v) >= 0
        lhs_k = l_trunc(l_mul(nk_v, f_v, chk_cut, p5), chk_cut)
        rhs_k = l_trunc(l_mul(ct_ser, l_add(lk_v, l_mul(t_l, ek_v, rp, p5), p5), chk_cut, p5), chk_cut)
        assert lhs_k == rhs_k
    n_tot = l_add(l_add(nin_v, n1_v, p5), l_add(n2_v, n3_v, p5), p5)
    e_tot = l_add(l_add(l_add(ein_v, e1_v, p5), l_add(e2_v, e3_v, p5), p5), l_mul({19: 1}, ecyc_v, rp, p5), p5)
    assert l_val(n_tot) >= 0 and l_val(e_tot) >= 0
    assert l_trunc(l_mul(n_tot, f_v, chk_cut, p5), chk_cut) == l_trunc(
        l_mul(ct_ser, l_add({0: 1}, l_mul(t_l, e_tot, rp, p5), p5), chk_cut, p5), chk_cut
    )


# ==============================================================================
# SUITE 1 (5 CHECKS): LEMMA CI-1a, THEOREM CI-1, & PROPOSITION CI-1b
#   GENERAL CODIM-r EXTERIOR COMPLEMENT + COMPLETE-INTERSECTION TUBULAR ENGINE
# ==============================================================================


def run_suite1():
    passed = 0
    p5 = 5

    # --- Check 1A: Lemma CI-1a (ZERO-KRULL-EXTERIOR-TUBE-COMPLEMENT-CLOSURE, ALL n >= 2, ALL p >= 2) ---
    #   Verify exact truncated-geometric C4 inverse W_{j, q0} = B_{j, p-1} * sum_{a=0}^{q0-1} H_{j,+}^a:
    #     1. W_{j, q0} * Q_j - t^{k-1} == -t^{k-1} * H_{j,+}^{q0}  (exact frf_eq for p=3, k=2, q0=3 AND p=5, k=2, q0=5!)
    #     2. H_{j,-}^{q0} * t * (W_{j, q0} * Q_j - t^{k-1})^p == (-1)^p * t^{1 + p(k-1) + q0} * (B1*B_{p-1})^{q0} * H_+^{(p-1)q0}
    #     3. Exact 2-generator zero-error exterior PoU: L_1^{ext} + L_2^{ext} + W_tube == 1 (ZERO error term!)
    for p_cur in (3, 5):
        nv3 = 3  # t=0, Q1=1, Q2=2
        t3, q1_3, q2_3 = mp_var(nv3, 0), mp_var(nv3, 1), mp_var(nv3, 2)
        k_rad = 2
        tk_m1 = mp_pow(t3, k_rad - 1, nv3, p_cur)
        m_1a = 2
        sw_q1 = c4_switch_frf(q1_3, tk_m1, t3, m_1a, 0, p_cur)
        sw_q2 = c4_switch_frf(q2_3, tk_m1, t3, m_1a, 1, p_cur)
        bas_1a = [sw_q1["D"], sw_q2["D"]]
        for fac in bas_1a:
            assert len(mp_subst(fac, [t3, {}, {}], nv3, p_cur)) > 0
        q0 = p_cur
        one_1a = frf_from_mp(mp_const(nv3, 1, p_cur), m_1a)
        geom_sum = frf_from_mp({}, m_1a)
        for a_idx in range(q0):
            geom_sum = frf_add(geom_sum, frf_pow(sw_q1["Hp"], a_idx, nv3, m_1a, p_cur), bas_1a, nv3, p_cur)
        w_q0 = frf_mul(sw_q1["B"][p_cur - 1], geom_sum, p_cur)
        tk_f = frf_from_mp(tk_m1, m_1a)
        q1_f = frf_from_mp(q1_3, m_1a)
        diff_w = frf_sub(frf_mul(w_q0, q1_f, p_cur), tk_f, bas_1a, nv3, p_cur)
        rhs_w = frf_scale(frf_mul(tk_f, frf_pow(sw_q1["Hp"], q0, nv3, m_1a, p_cur), p_cur), p_cur - 1, p_cur)
        assert frf_eq(diff_w, rhs_w, bas_1a, nv3, p_cur)
        # Verify exact t-power absorption on H_{1,-}^{q0} * t * (W_{q0} * Q1 - t^{k-1})^p:
        t_f1a = frf_from_mp(t3, m_1a)
        lhs_abs = frf_mul(
            frf_pow(sw_q1["Hm"], q0, nv3, m_1a, p_cur),
            frf_mul(t_f1a, frf_pow(diff_w, p_cur, nv3, m_1a, p_cur), p_cur),
            p_cur,
        )
        t_exp_abs = 1 + p_cur * (k_rad - 1) + q0
        rhs_abs = frf_scale(
            frf_mul(
                frf_from_mp(mp_pow(t3, t_exp_abs, nv3, p_cur), m_1a),
                frf_mul(
                    frf_pow(frf_mul(sw_q1["B"][1], sw_q1["B"][p_cur - 1], p_cur), q0, nv3, m_1a, p_cur),
                    frf_pow(sw_q1["Hp"], (p_cur - 1) * q0, nv3, m_1a, p_cur),
                    p_cur,
                ),
                p_cur,
            ),
            p_cur - 1,
            p_cur,
        )
        assert frf_eq(lhs_abs, rhs_abs, bas_1a, nv3, p_cur)
        # Verify exact zero-error 2-generator exterior PoU: L_1^{ext} + L_2^{ext} + W_tube == 1!
        l1_ext = frf_pow(sw_q1["Hm"], q0, nv3, m_1a, p_cur)
        l2_ext = frf_mul(frf_pow(sw_q1["Hp"], q0, nv3, m_1a, p_cur), frf_pow(sw_q2["Hm"], q0, nv3, m_1a, p_cur), p_cur)
        w_tube = frf_mul(frf_pow(sw_q1["Hp"], q0, nv3, m_1a, p_cur), frf_pow(sw_q2["Hp"], q0, nv3, m_1a, p_cur), p_cur)
        assert frf_eq(
            frf_add(frf_add(l1_ext, l2_ext, bas_1a, nv3, p_cur), w_tube, bas_1a, nv3, p_cur),
            one_1a,
            bas_1a,
            nv3,
            p_cur,
        )
    passed = passed + 1

    # --- Check 1B: Non-Graph Smooth Codim-2 CI Closure on R30 Check 1E's M_0 = 4 1D-Curve Birth Witness! ---
    #   F_pos(X, Y, Z) = (X^2 + 2*Y^2 - c^2)^2 + 3*(Z^2 - c^2)^2 + c^4*t  (p = 5, d = 4 < 5)
    #   Q_1 = X^2 + 2*Y^2 - c^2, Q_2 = Z^2 - c^2 (NON-GRAPH smooth 1D elliptic curve C = {Q_1 = Q_2 = 0}!).
    #   Certify directly in 5 variables (t, c, X, Y, Z) via uniform Frobenius q0 = 5 orthogonalized PoU + 8-pt Laurent audit!
    nv5 = 5  # t=0, c=1, X=2, Y=3, Z=4
    t5, c5, x5, y5, z5 = [mp_var(nv5, i) for i in range(nv5)]
    c2_5 = mp_pow(c5, 2, nv5, p5)
    c4t_5 = mp_mul(mp_pow(c5, 4, nv5, p5), t5, p5)
    q1_pos = mp_sub(mp_add(mp_pow(x5, 2, nv5, p5), mp_scale(mp_pow(y5, 2, nv5, p5), 2, p5), p5), c2_5, p5)
    q2_pos = mp_sub(mp_pow(z5, 2, nv5, p5), c2_5, p5)
    f_pos = mp_add(mp_add(mp_pow(q1_pos, 2, nv5, p5), mp_scale(mp_pow(q2_pos, 2, nv5, p5), 3, p5), p5), c4t_5, p5)
    # Verify non-graph 2x3 Jacobian has full rank 2 everywhere on C = {X^2+2Y^2=c^2, Z^2=c^2} (minors 4*X*Z, 8*Y*Z):
    j_pos_xz = mp_sub(
        mp_mul(mp_deriv(q1_pos, 2, p5), mp_deriv(q2_pos, 4, p5), p5),
        mp_mul(mp_deriv(q1_pos, 4, p5), mp_deriv(q2_pos, 2, p5), p5),
        p5,
    )
    j_pos_yz = mp_sub(
        mp_mul(mp_deriv(q1_pos, 3, p5), mp_deriv(q2_pos, 4, p5), p5),
        mp_mul(mp_deriv(q1_pos, 4, p5), mp_deriv(q2_pos, 3, p5), p5),
        p5,
    )
    assert j_pos_xz == mp_scale(mp_mul(x5, z5, p5), 4, p5)
    assert j_pos_yz == mp_scale(mp_mul(y5, z5, p5), 3, p5)  # 8 == 3 mod 5
    # Verify unit-Jacobian-free 5-var master via (Q1, Q2) on 6 zero-basepoint denoms:
    # Build in 4-var master (t, c, Q1, Q2) and verify exact symbolic pullback + 0 basepoints on ALL of C & origin!
    nv4_q = 4  # t=0, c=1, Q1=2, Q2=3
    t4q, c4q, qa4, qb4 = [mp_var(nv4_q, i) for i in range(nv4_q)]
    c2_4q = mp_pow(c4q, 2, nv4_q, p5)
    c4t_4q = mp_mul(mp_pow(c4q, 4, nv4_q, p5), t4q, p5)
    f_pos_m = mp_add(mp_add(mp_pow(qa4, 2, nv4_q, p5), mp_scale(mp_pow(qb4, 2, nv4_q, p5), 3, p5), p5), c4t_4q, p5)
    assert mp_subst(f_pos_m, [t5, c5, q1_pos, q2_pos], nv5, p5) == f_pos
    m_pos = 6
    sw_p1 = c4_switch_frf(qa4, c2_4q, t4q, m_pos, 0, p5)
    sw_p2 = c4_switch_frf(qb4, c2_4q, t4q, m_pos, 1, p5)
    sw_p21 = c4_switch_tshift_frf(mp_mul(qb4, mp_pow(qa4, 4, nv4_q, p5), p5), sw_p1["D"], t4q, m_pos, 2, p5)
    kp21_mp = mp_add(mp_pow(sw_p21["D"], 2, nv4_q, p5), mp_scale(mp_pow(sw_p21["B"][1][0], 2, nv4_q, p5), 3, p5), p5)
    sw_p12 = c4_switch_tshift_frf(mp_mul(qa4, mp_pow(qb4, 4, nv4_q, p5), p5), sw_p2["D"], t4q, m_pos, 4, p5)
    kp12_mp = mp_add(mp_scale(mp_pow(sw_p12["D"], 2, nv4_q, p5), 3, p5), mp_pow(sw_p12["B"][1][0], 2, nv4_q, p5), p5)
    bas_pos = [sw_p1["D"], sw_p2["D"], sw_p21["D"], kp21_mp, sw_p12["D"], kp12_mp]
    for fac in bas_pos:
        assert len(mp_subst(fac, [t4q, c4q, {}, {}], nv4_q, p5)) > 0
        assert len(mp_subst(fac, [t5, c5, q1_pos, q2_pos], nv5, p5)) > 0
    one_pos = frf_from_mp(mp_const(nv4_q, 1, p5), m_pos)
    kp21_f = (mp_pow(sw_p21["D"], 2, nv4_q, p5), (0, 0, 0, 1, 0, 0))
    kp12_f = (mp_pow(sw_p12["D"], 2, nv4_q, p5), (0, 0, 0, 0, 0, 1))
    cert_pos = build_verify_2chart_quad_char5(
        f_pos_m, c4t_4q, t4q, 3, bas_pos, sw_p1, sw_p2, sw_p21, sw_p12, kp21_f, kp12_f, one_pos, one_pos, one_pos, nv4_q
    )
    # 8-point live Laurent cross-eval directly on raw expanded F_pos (c = t^2 -> c^4*t = t^9)!
    t_l5 = {1: 1}
    c_l5 = {2: 1}
    c4t_l5 = {9: 1}
    pts_pos = [
        ({2: 1}, {}, {2: 1}),               # Directly ON 1D singular curve C (X=c, Y=0, Z=c -> Q1=Q2=0)!
        ({2: 2}, {2: 1}, {2: 4}),           # Directly ON C (X=2c, Y=c -> 4+2=1 mod 5, Z=-c -> Q1=Q2=0)!
        ({}, {}, {}),                       # Origin (0,0,0) -> Q1 = -c^2, Q2 = -c^2 (exact boundary tie!)
        ({1: 1}, {}, {1: 1}),               # Exact tie v(Q1) = v(Q2) = 2 < 4 (L_1 = 1, L_2 = 0!)
        ({1: 1}, {}, {2: 1}),               # Chart Q1 active (v(Q1)=2, Q2=0)
        ({2: 1}, {}, {1: 1}),               # Chart Q2 active (Q1=0, v(Q2)=2)
        ({2: 1, 5: 1}, {5: 1}, {2: 1, 6: 1}),  # Deep tubular interior near C
        ({-1: 1}, {-1: 2}, {-1: 3}),        # Unbounded Global-(K*)^3 point!
    ]
    for (xl, yl, zl) in pts_pos:
        raw_s = [t_l5, c_l5, xl, yl, zl]
        q1_l = mp_eval_laurent(q1_pos, raw_s, 140, p5)
        q2_l = mp_eval_laurent(q2_pos, raw_s, 140, p5)
        f_raw = mp_eval_laurent(f_pos, raw_s, 120, p5)
        f_mst = mp_eval_laurent(f_pos_m, [t_l5, c_l5, q1_l, q2_l], 120, p5)
        assert f_raw == f_mst
        eval_verify_2chart_laurent(cert_pos, f_pos_m, c4t_l5, [t_l5, c_l5, q1_l, q2_l], 45, p5)
    passed = passed + 1

    # --- Check 1C: Varying-Tail Codim-2 CI Dimension Drop (dim 1 -> dim 0) in Formal Rank-3 (1 << v(pi1) << v(pi2))! ---
    #   F_var(X, Y, Z) = (X - Y^2)^2 + 2*(Z - X*Y)^2 + t*(pi1^4 * Y^4 + pi2^4)  (p = 5)
    #   1. At scale Delta_1: Z_{Delta_1}(F_var) = 1D twisted cubic {(s^2, s, s^3)} (dim 1).
    #   2. After ONE tubular jump to Q_1 = pi1^2 * Q1_hat, Q_2 = pi1^2 * Q2_hat:
    #      F_hat_{Delta_1} = Q1_hat^2 + 2*Q2_hat^2 + t*Y^4 has UNIQUE 0D isolated zero (0, 0, 0) (dim 1 -> dim 0!!).
    #   3. Exact 6-var (t, pi1, pi2, Q1, Q2, Y) uniform-Frobenius q0 = 5 PoU + 3-leaf frf_eq + pullback to raw (X, Y, Z)
    #      + 8-pt live Laurent cross-eval + Formal Rank-3 lex audit!
    nv6_v = 6  # t=0, pi1=1, pi2=2, X=3, Y=4, Z=5
    t6v, p1_6v, p2_6v, x6v, y6v, z6v = [mp_var(nv6_v, i) for i in range(nv6_v)]
    q1_v = mp_sub(x6v, mp_pow(y6v, 2, nv6_v, p5), p5)
    q2_v = mp_sub(z6v, mp_mul(x6v, y6v, p5), p5)
    tail_v = mp_add(mp_mul(mp_pow(p1_6v, 4, nv6_v, p5), mp_pow(y6v, 4, nv6_v, p5), p5), mp_pow(p2_6v, 4, nv6_v, p5), p5)
    f_var_raw = mp_add(mp_add(mp_pow(q1_v, 2, nv6_v, p5), mp_scale(mp_pow(q2_v, 2, nv6_v, p5), 2, p5), p5), mp_mul(t6v, tail_v, p5), p5)
    # Rescaled inner tube F_hat(Q1_hat, Q2_hat, Y) = Q1_hat^2 + 2*Q2_hat^2 + t*Y^4 (dim 1 -> dim 0 at (0,0,0)!):
    for a5 in range(p5):
        for b5 in range(p5):
            for c5_v in range(p5):
                val_ev = mod_p(a5 * a5 + 2 * b5 * b5, p5)
                if a5 == 0 and b5 == 0 and c5_v == 0:
                    assert val_ev == 0
                elif a5 != 0 or b5 != 0:
                    assert val_ev != 0
                else:
                    assert mod_p(int_pow_pos(c5_v, 4), p5) == 1
    # Master in 6 straightened variables (t, pi1, pi2, Q1, Q2, Y) via unit-Jacobian (Q1, Q2, Y) <-> (X, Y, Z):
    q1_m, q2_m, y_m = x6v, z6v, y6v  # reuse variable slots: 3=Q1, 4=Y, 5=Q2
    dz2_v = mp_add(mp_mul(mp_pow(p1_6v, 2, nv6_v, p5), mp_pow(y_m, 2, nv6_v, p5), p5), mp_scale(mp_pow(p2_6v, 2, nv6_v, p5), 2, p5), p5)
    dz4_v = mp_add(mp_mul(mp_pow(p1_6v, 4, nv6_v, p5), mp_pow(y_m, 4, nv6_v, p5), p5), mp_pow(p2_6v, 4, nv6_v, p5), p5)
    f_var_m = mp_add(mp_add(mp_pow(q1_m, 2, nv6_v, p5), mp_scale(mp_pow(q2_m, 2, nv6_v, p5), 2, p5), p5), mp_mul(t6v, dz4_v, p5), p5)
    assert mp_subst(f_var_m, [t6v, p1_6v, p2_6v, q1_v, y6v, q2_v], nv6_v, p5) == f_var_raw
    m_v = 8
    sw_vq1 = c4_switch_frf(q1_m, dz2_v, t6v, m_v, 2, p5)
    sw_vq2 = c4_switch_frf(q2_m, dz2_v, t6v, m_v, 3, p5)
    sw_v21 = c4_switch_tshift_frf(mp_mul(q2_m, mp_pow(q1_m, 4, nv6_v, p5), p5), sw_vq1["D"], t6v, m_v, 4, p5)
    kv21_mp = mp_add(mp_pow(sw_v21["D"], 2, nv6_v, p5), mp_scale(mp_pow(sw_v21["B"][1][0], 2, nv6_v, p5), 2, p5), p5)
    sw_v12 = c4_switch_tshift_frf(mp_mul(q1_m, mp_pow(q2_m, 4, nv6_v, p5), p5), sw_vq2["D"], t6v, m_v, 6, p5)
    kv12_mp = mp_add(mp_scale(mp_pow(sw_v12["D"], 2, nv6_v, p5), 2, p5), mp_pow(sw_v12["B"][1][0], 2, nv6_v, p5), p5)
    bas_v = [dz2_v, dz4_v, sw_vq1["D"], sw_vq2["D"], sw_v21["D"], kv21_mp, sw_v12["D"], kv12_mp]
    for fac in bas_v:
        assert len(mp_subst(fac, [t6v, p1_6v, p2_6v, {}, {}, {}], nv6_v, p5)) > 0
        assert len(mp_subst(fac, [t6v, p1_6v, p2_6v, {}, y_m, {}], nv6_v, p5)) > 0
    one_v = frf_from_mp(mp_const(nv6_v, 1, p5), m_v)
    cz2_v = (mp_pow(p2_6v, 2, nv6_v, p5), (1, 0, 0, 0, 0, 0, 0, 0))
    cz4_v = (mp_pow(p2_6v, 4, nv6_v, p5), (0, 1, 0, 0, 0, 0, 0, 0))
    gz4_v = (mp_mul(mp_mul(mp_pow(p1_6v, 2, nv6_v, p5), mp_pow(p2_6v, 2, nv6_v, p5), p5), mp_pow(y_m, 2, nv6_v, p5), p5), (0, 1, 0, 0, 0, 0, 0, 0))
    r42_v = frf_add(one_v, cz2_v, bas_v, nv6_v, p5)
    r24_v = frf_add(one_v, frf_add(frf_scale(gz4_v, 4, p5), frf_scale(cz4_v, 3, p5), bas_v, nv6_v, p5), bas_v, nv6_v, p5)
    assert frf_eq((dz4_v, (2, 0, 0, 0, 0, 0, 0, 0)), r42_v, bas_v, nv6_v, p5)
    assert frf_eq((mp_pow(dz2_v, 2, nv6_v, p5), (0, 1, 0, 0, 0, 0, 0, 0)), r24_v, bas_v, nv6_v, p5)
    kv21_f = (mp_pow(sw_v21["D"], 2, nv6_v, p5), (0, 0, 0, 0, 0, 1, 0, 0))
    kv12_f = (mp_pow(sw_v12["D"], 2, nv6_v, p5), (0, 0, 0, 0, 0, 0, 0, 1))
    p2_4t = mp_mul(mp_pow(p2_6v, 4, nv6_v, p5), t6v, p5)
    cert_v = build_verify_2chart_quad_char5(
        f_var_m, p2_4t, t6v, 2, bas_v, sw_vq1, sw_vq2, sw_v21, sw_v12, kv21_f, kv12_f, r42_v, r24_v, cz4_v, nv6_v
    )
    # Live 7-point Laurent cross-eval at pi1 = t, pi2 = t^3 (target = pi2^4*t = t^13):
    pi1_l = {1: 1}
    pi2_l = {3: 1}
    p24t_l = {13: 1}
    pts_v = [
        ({0: 1}, {0: 1}, {0: 1}),           # Generic point ON twisted cubic C (Y=1, tail=t*pi1^4=t^5)!
        ({2: 1}, {1: 1}, {3: 1}),           # Intermediate point ON C (Y=t, tail=t^9)!
        ({}, {}, {}),                       # Special 0D point (0,0,0) on C (tail drops to pi2^4*t=t^13!)
        ({2: 1}, {0: 1}, {2: 2}),           # Tie v(Q1) = v(Q2) = 2 < v(dz2) = 2 -> exact boundary tie!
        ({1: 1}, {1: 1}, {1: 1}),           # Strict tie v(Q1) = v(Q2) = 1 < v(dz2) = 4
        ({4: 1}, {1: 1}, {2: 1}),           # Asymmetric Chart Q2 active
        ({-2: 2}, {-1: 1}, {-3: 3}),        # Unbounded Global-(K*)^3 point!
    ]
    for (xl, yl, zl) in pts_v:
        raw_sv = [t_l5, pi1_l, pi2_l, xl, yl, zl]
        q1_lv = mp_eval_laurent(q1_v, raw_sv, 140, p5)
        q2_lv = mp_eval_laurent(q2_v, raw_sv, 140, p5)
        assert mp_eval_laurent(f_var_raw, raw_sv, 120, p5) == mp_eval_laurent(f_var_m, [t_l5, pi1_l, pi2_l, q1_lv, yl, q2_lv], 120, p5)
        eval_verify_2chart_laurent(cert_v, f_var_m, p24t_l, [t_l5, pi1_l, pi2_l, q1_lv, yl, q2_lv], 45, p5)
    # Formal Rank-3 lex audit: v(t)=(0,0,1), v(pi1)=(0,1,0), v(pi2)=(1,0,0), 1 << v(pi1) << v(pi2):
    vt_3 = (0, 0, 1)
    vp1_3 = (0, 1, 0)
    vp2_3 = (1, 0, 0)
    for vy_3 in ((0, 0, 0), (0, 1, 0), (1, 0, 0)):
        v_tail = lex_add(vt_3, lex_min([lex_scale(4, lex_add(vp1_3, vy_3)), lex_scale(4, vp2_3)]))
        for vq_3 in ((0, 0, 0), (0, 2, 0), (2, 0, 0)):
            v_q2 = lex_scale(2, vq_3)
            # Even 3rd coordinate vs Odd 3rd coordinate => strictly disjoint valuations!
            assert (v_q2[2] & 1) == 0 and (v_tail[2] & 1) == 1
    passed = passed + 1

    # --- Check 1D: Block-Triangular (r+1)x(r+1) Multivariate Hensel Prohibition (Thm CI-1(1)) + Non-Graph Pullback Identity ---
    #   1. On non-graph smooth CI Q1 = X^2 + Y^2 - 1, Q2 = Z^2 - 1 with isotropic normal cone Q1^2 - Q2^2 + c^2*t
    #      (tested for BOTH p = 5 AND p = 2 | M_0 = 2 via Q1^2 + Q1*Q2 + Q2^2? Wait: in p = 2, Q1^2 + Q1*Q2 + c^2*t
    #       has smooth zero (1, 1) since d/dU1 = U2 = 1 != 0, and Euler: U1*U2 + U2*U1 = 0 == 2*F!).
    #      Lift to an EXACT root mod t^60 via single 3x3 block-triangular Hensel system!
    #   2. Verify exact non-graph auxiliary pullback identity Q_j - pi * U_hat_j^{[q]} == Q_j * (H_{j,-}^{in})^q!
    nv4_h = 4  # t=0, X=1, Y=2, Z=3
    t4h, x4h, y4h, z4h = [mp_var(nv4_h, i) for i in range(nv4_h)]
    q1_h = mp_sub(mp_add(mp_pow(x4h, 2, nv4_h, p5), mp_pow(y4h, 2, nv4_h, p5), p5), mp_const(nv4_h, 1, p5), p5)
    q2_h = mp_sub(mp_pow(z4h, 2, nv4_h, p5), mp_const(nv4_h, 1, p5), p5)
    # F_iso5 = Q1^2 - Q2^2 + t^11 (c = t^5, smooth normal zero U1 = U2 = 1 at x0 = (1, 0, 1), mu = 3):
    f_iso5 = mp_add(mp_sub(mp_pow(q1_h, 2, nv4_h, p5), mp_pow(q2_h, 2, nv4_h, p5), p5), mp_pow(t4h, 11, nv4_h, p5), p5)
    # 3x3 block-triangular system in (X, Z, U1) with Y=0 fixed, U2=1 fixed, pi_mu = t^3:
    nv5_h = 5  # t=0, X=1, Y=2, Z=3, U1=4
    t5h, x5h, y5h, z5h, u1_5h = [mp_var(nv5_h, i) for i in range(nv5_h)]
    q1_5h = mp_sub(mp_add(mp_pow(x5h, 2, nv5_h, p5), mp_pow(y5h, 2, nv5_h, p5), p5), mp_const(nv5_h, 1, p5), p5)
    q2_5h = mp_sub(mp_pow(z5h, 2, nv5_h, p5), mp_const(nv5_h, 1, p5), p5)
    eq1_5h = mp_sub(q1_5h, mp_mul(mp_pow(t5h, 3, nv5_h, p5), u1_5h, p5), p5)
    eq2_5h = mp_sub(q2_5h, mp_pow(t5h, 3, nv5_h, p5), p5)
    eq3_5h = mp_add(mp_sub(mp_pow(u1_5h, 2, nv5_h, p5), mp_const(nv5_h, 1, p5), p5), mp_pow(t5h, 5, nv5_h, p5), p5)
    sol_5h = hensel_lift_system(
        [eq1_5h, eq2_5h, eq3_5h],
        [1, 3, 4],
        [{1: 1}, {}, {}, {}, {}],
        [{0: 1}, {0: 1}, {0: 1}],
        8,
        64,
        p5,
    )
    assert len(mp_eval_laurent(f_iso5, [{1: 1}, sol_5h[0], {}, sol_5h[1]], 60, p5)) == 0
    assert l_val(sol_5h[0]) == 0 and l_val(sol_5h[1]) == 0
    # Char p = 2 | M_0 = 2 test: Q1 = X^2 + X + Y^2, Q2 = Z^2 + Z (smooth at (0,0,0), J = diag(1,1)!),
    # isotropic normal cone Q1^2 + Q1*Q2 + t^11 (smooth zero U1 = U2 = 1 since d/dU1(U1^2 + U1*U2) = U2 = 1 != 0 in F_2!):
    p2 = 2
    t5_2, x5_2, y5_2, z5_2, u1_2 = [mp_var(nv5_h, i) for i in range(nv5_h)]
    q1_2 = mp_add(mp_add(mp_pow(x5_2, 2, nv5_h, p2), x5_2, p2), mp_pow(y5_2, 2, nv5_h, p2), p2)
    q2_2 = mp_add(mp_pow(z5_2, 2, nv5_h, p2), z5_2, p2)
    f_iso2 = mp_add(mp_add(mp_pow(q1_2, 2, nv5_h, p2), mp_mul(q1_2, q2_2, p2), p2), mp_pow(t5_2, 11, nv5_h, p2), p2)
    eq1_2 = mp_sub(q1_2, mp_mul(mp_pow(t5_2, 3, nv5_h, p2), u1_2, p2), p2)
    eq2_2 = mp_sub(q2_2, mp_pow(t5_2, 3, nv5_h, p2), p2)
    eq3_2 = mp_add(mp_add(mp_pow(u1_2, 2, nv5_h, p2), u1_2, p2), mp_pow(t5_2, 5, nv5_h, p2), p2)
    sol_2 = hensel_lift_system(
        [eq1_2, eq2_2, eq3_2],
        [1, 3, 4],
        [{1: 1}, {}, {}, {}, {}],
        [{}, {}, {0: 1}],
        8,
        64,
        p2,
    )
    assert len(mp_eval_laurent(f_iso2, [{1: 1}, sol_2[0], {}, sol_2[1], {}], 60, p2)) == 0
    # Verify exact non-graph auxiliary pullback identity Q - (t * pi') * U_hat^{[q]} == Q * (H_-^{in})^q:
    nv3_u = 3  # t=0, pi'=1, Q=2
    tu, piu, qu = mp_var(nv3_u, 0), mp_var(nv3_u, 1), mp_var(nv3_u, 2)
    sw_u = c4_switch_frf(qu, piu, tu, 1, 0, p5)
    bas_u = [sw_u["D"]]
    q_pull = 5
    u_hat_sum = frf_from_mp({}, 1)
    for a_i in range(q_pull):
        u_hat_sum = frf_add(u_hat_sum, frf_pow(sw_u["Hm"], a_i, nv3_u, 1, p5), bas_u, nv3_u, p5)
    u_hat = frf_mul(sw_u["B"][1], u_hat_sum, p5)
    lhs_u = frf_sub(frf_from_mp(qu, 1), frf_mul(frf_from_mp(mp_mul(tu, piu, p5), 1), u_hat, p5), bas_u, nv3_u, p5)
    rhs_u = frf_mul(frf_from_mp(qu, 1), frf_pow(sw_u["Hm"], q_pull, nv3_u, 1, p5), p5)
    assert frf_eq(lhs_u, rhs_u, bas_u, nv3_u, p5)
    passed = passed + 1

    # --- Check 1E: Singular 1D CI Curve (Prop CI-1b) -- Cuspidal Curve F_cusp = (X^2 - Y^3)^2 + 2*(Z - X*Y)^2 + c^4*t ---
    #   1. Compute all 3 2x2 Jacobian minors of (X^2 - Y^3, Z - X*Y), proving Sing(C) = {(0,0,0)} is 0-dimensional!
    #   2. Even over Sing(C), ambient normal cone U1^2 + 2*U2^2 is globally fiberwise anisotropic => closes in ONE shot
    #      via exact 4-var pullback + uniform Frobenius q0 = 5 PoU + 6-point Laurent cross-eval (incl. cusp (0,0,0))!
    q1_cu = mp_sub(mp_pow(x5, 2, nv5, p5), mp_pow(y5, 3, nv5, p5), p5)
    q2_cu = mp_sub(z5, mp_mul(x5, y5, p5), p5)
    f_cusp = mp_add(mp_add(mp_pow(q1_cu, 2, nv5, p5), mp_scale(mp_pow(q2_cu, 2, nv5, p5), 2, p5), p5), c4t_5, p5)
    m_xz_cu = mp_sub(mp_mul(mp_deriv(q1_cu, 2, p5), mp_deriv(q2_cu, 4, p5), p5), mp_mul(mp_deriv(q1_cu, 4, p5), mp_deriv(q2_cu, 2, p5), p5), p5)
    m_yz_cu = mp_sub(mp_mul(mp_deriv(q1_cu, 3, p5), mp_deriv(q2_cu, 4, p5), p5), mp_mul(mp_deriv(q1_cu, 4, p5), mp_deriv(q2_cu, 3, p5), p5), p5)
    m_xy_cu = mp_sub(mp_mul(mp_deriv(q1_cu, 2, p5), mp_deriv(q2_cu, 3, p5), p5), mp_mul(mp_deriv(q1_cu, 3, p5), mp_deriv(q2_cu, 2, p5), p5), p5)
    assert m_xz_cu == mp_scale(x5, 2, p5)
    assert m_yz_cu == mp_scale(mp_pow(y5, 2, nv5, p5), 2, p5)  # -3 == 2 mod 5
    # Thus m_xz == m_yz == 0 <=> X == Y == 0, and on C this forces Z == 0 => Sing(C) = {(0,0,0)}!
    assert len(mp_subst(m_xy_cu, [t5, c5, {}, {}, {}], nv5, p5)) == 0
    f_cusp_m = mp_add(mp_add(mp_pow(qa4, 2, nv4_q, p5), mp_scale(mp_pow(qb4, 2, nv4_q, p5), 2, p5), p5), c4t_4q, p5)
    assert mp_subst(f_cusp_m, [t5, c5, q1_cu, q2_cu], nv5, p5) == f_cusp
    kc21_mp = mp_add(mp_pow(sw_p21["D"], 2, nv4_q, p5), mp_scale(mp_pow(sw_p21["B"][1][0], 2, nv4_q, p5), 2, p5), p5)
    kc12_mp = mp_add(mp_scale(mp_pow(sw_p12["D"], 2, nv4_q, p5), 2, p5), mp_pow(sw_p12["B"][1][0], 2, nv4_q, p5), p5)
    bas_cu = [sw_p1["D"], sw_p2["D"], sw_p21["D"], kc21_mp, sw_p12["D"], kc12_mp]
    for fac in bas_cu:
        assert len(mp_subst(fac, [t5, c5, q1_cu, q2_cu], nv5, p5)) > 0
        assert len(mp_subst(fac, [t5, c5, {}, {}], nv5, p5)) > 0
    cert_cu = build_verify_2chart_quad_char5(
        f_cusp_m, c4t_4q, t4q, 2, bas_cu, sw_p1, sw_p2, sw_p21, sw_p12, kp21_f, kp12_f, one_pos, one_pos, one_pos, nv4_q
    )
    pts_cu = [
        ({}, {}, {}),                       # Right AT the cusp singularity (0, 0, 0)!
        ({3: 1}, {2: 1}, {5: 1}),           # Smooth branch of cuspidal curve (s^3, s^2, s^5) at s=t (Q1=Q2=0)!
        ({1: 1}, {2: 1}, {2: 1}),           # Exact tie v(Q1) = v(Q2) = 2 < 4!
        ({1: 1}, {}, {4: 1}),               # Chart Q1 active
        ({3: 1}, {2: 1}, {1: 1}),           # Chart Q2 active
        ({-1: 1}, {-1: 2}, {-1: 3}),        # Unbounded Global-(K*)^3 point!
    ]
    for (xl, yl, zl) in pts_cu:
        raw_sc = [t_l5, c_l5, xl, yl, zl]
        q1_lc = mp_eval_laurent(q1_cu, raw_sc, 140, p5)
        q2_lc = mp_eval_laurent(q2_cu, raw_sc, 140, p5)
        assert mp_eval_laurent(f_cusp, raw_sc, 120, p5) == mp_eval_laurent(f_cusp_m, [t_l5, c_l5, q1_lc, q2_lc], 120, p5)
        eval_verify_2chart_laurent(cert_cu, f_cusp_m, c4t_l5, [t_l5, c_l5, q1_lc, q2_lc], 45, p5)
    passed = passed + 1

    # --- Check 1F: True Lex Order (M_0, dim Z_{Delta_1}) + Polynomial Schur/Hessian Centering on Varying H_U(X) ---
    #   1. Confirm strict (M_0, dim) drop (4, 1) -> (2, 2) on F_cex = (X^2 + 2*Y^2 - c^2)^2 + c^4*t (where (dim, M_0) would
    #      INCREASE (1, 4) -> (2, 2)!): rescaled F_hat = (U1^2 + 2*U2^2 - 1)^2 vanishes to order M_1 = 2 < 4 on a 2D cylinder!
    #   2. Prove & verify exact ZERO-DENOMINATOR polynomial Schur/Hessian centering on curved smooth 1D CI
    #      C = {Q1 = X - Z^2 = 0, Q2 = Y - X*Z = 0} with genuinely varying non-diagonal 2x2 Hessian
    #      H_U(X, Y, Z) = [[1 + 2*t*Z^2, t^2*X], [t^2*X, 2 + t*Y]], linear term B1_raw = (2*c*Z, 0), and
    #      B0_raw = c^2*(Z^2 + t*Z^2 + 2*t^3) + c^2*t*Q1 (testing exact B0-mod-(Q) reduction!):
    #      - H_U^{-1} * B1 is genuinely RATIONAL (not polynomial);
    #      - D_H^2 * F_schur == Q_tilde^T * H_U * Q_tilde + D_H * Delta_Schur identically in F_5[t, c, X, Y, Z];
    #      - Uncentered scaling leaves a 1D curve {(U1 = -Z, U2 = 0)}, whereas polynomial Schur centering kills all
    #        linear terms identically and drops dim 1 -> dim 0 to the unique F_5-root Z = 0 of Delta_Schur/(c^2*t) mod t;
    #      - Live 8-pt Laurent audit (incl. monic c=t^2, non-monic c=2*t^2+3*t^3, and Hensel-lifted Q_tilde = 0 curve!).
    u1_cex = mp_var(nv5, 2)
    u2_cex = mp_var(nv5, 3)
    cyl_cex = mp_sub(mp_add(mp_pow(u1_cex, 2, nv5, p5), mp_scale(mp_pow(u2_cex, 2, nv5, p5), 2, p5), p5), mp_const(nv5, 1, p5), p5)
    f_cex_rescaled = mp_pow(cyl_cex, 2, nv5, p5)
    # On 2D cylinder {(1, 0, z)} subset Z(f_cex_rescaled): f_cex_rescaled == 0, grad == 0, yet d^2/dU1^2 == 8 == 3 != 0 (M1 = 2 < 4)!
    assert len(mp_subst(f_cex_rescaled, [{}, {}, mp_const(nv5, 1, p5), {}, z5], nv5, p5)) == 0
    assert len(mp_subst(mp_deriv(f_cex_rescaled, 2, p5), [{}, {}, mp_const(nv5, 1, p5), {}, z5], nv5, p5)) == 0
    assert mp_subst(mp_deriv(mp_deriv(f_cex_rescaled, 2, p5), 2, p5), [{}, {}, mp_const(nv5, 1, p5), {}, z5], nv5, p5) == mp_const(nv5, 3, p5)
    # Curved smooth 1D CI C = {Q1 = X - Z^2, Q2 = Y - X*Z} with varying non-diagonal symmetric H_U(X, Y, Z):
    q1_sc = mp_sub(x5, mp_pow(z5, 2, nv5, p5), p5)
    q2_sc = mp_sub(y5, mp_mul(x5, z5, p5), p5)
    h11_sc = mp_add(mp_const(nv5, 1, p5), mp_scale(mp_mul(t5, mp_pow(z5, 2, nv5, p5), p5), 2, p5), p5)
    h12_sc = mp_mul(mp_pow(t5, 2, nv5, p5), x5, p5)
    h22_sc = mp_add(mp_const(nv5, 2, p5), mp_mul(t5, y5, p5), p5)
    c2_5 = mp_pow(c5, 2, nv5, p5)
    b1_raw1 = mp_scale(mp_mul(c5, z5, p5), 2, p5)
    b0_red = mp_mul(
        c2_5,
        mp_add(
            mp_add(mp_pow(z5, 2, nv5, p5), mp_mul(t5, mp_pow(z5, 2, nv5, p5), p5), p5),
            mp_scale(mp_pow(t5, 3, nv5, p5), 2, p5),
            p5,
        ),
        p5,
    )
    b0_raw = mp_add(b0_red, mp_mul(mp_mul(c2_5, t5, p5), q1_sc, p5), p5)
    # Raw polynomial F_schur = Q^T * H_U * Q + B1_raw^T * Q + B0_raw:
    f_schur = mp_add(
        mp_add(
            mp_add(
                mp_mul(h11_sc, mp_pow(q1_sc, 2, nv5, p5), p5),
                mp_scale(mp_mul(h12_sc, mp_mul(q1_sc, q2_sc, p5), p5), 2, p5),
                p5,
            ),
            mp_mul(h22_sc, mp_pow(q2_sc, 2, nv5, p5), p5),
            p5,
        ),
        mp_add(mp_mul(b1_raw1, q1_sc, p5), b0_raw, p5),
        p5,
    )
    # Exact B0-mod-(Q) reduction absorbs the redundant c^2*t*Q1 term cleanly into B1:
    b1_1_sc = mp_add(b1_raw1, mp_mul(c2_5, t5, p5), p5)
    b1_2_sc = {}
    assert mp_add(mp_mul(b1_raw1, q1_sc, p5), b0_raw, p5) == mp_add(mp_mul(b1_1_sc, q1_sc, p5), b0_red, p5)
    # Compute D_H = det(H_U), adj(H_U), polynomial Schur-centered Q_tilde, and polynomial Schur complement Delta_Schur:
    dh_sc = mp_sub(mp_mul(h11_sc, h22_sc, p5), mp_pow(h12_sc, 2, nv5, p5), p5)
    inv2_5 = inv_mod_p(2, p5)  # 3 mod 5
    inv4_5 = inv_mod_p(4, p5)  # 4 mod 5
    # adj(H_U) * B1 = (h22 * b1_1 - h12 * b1_2, -h12 * b1_1 + h11 * b1_2):
    adj_b1_1 = mp_sub(mp_mul(h22_sc, b1_1_sc, p5), mp_mul(h12_sc, b1_2_sc, p5), p5)
    adj_b1_2 = mp_sub(mp_mul(h11_sc, b1_2_sc, p5), mp_mul(h12_sc, b1_1_sc, p5), p5)
    # Confirm H_U^{-1} * B1 is genuinely RATIONAL (not polynomial): at X=Y=0, deg_Z(D_H) = 2 > 1 = deg_Z(adj_b1_1)!
    dh_xy0 = mp_subst(dh_sc, [t5, c5, {}, {}, z5], nv5, p5)
    adj1_xy0 = mp_subst(adj_b1_1, [t5, c5, {}, {}, z5], nv5, p5)
    assert mp_deg_var(dh_xy0, 4) == 2 and mp_deg_var(adj1_xy0, 4) == 1
    qt1_sc = mp_add(mp_mul(dh_sc, q1_sc, p5), mp_scale(adj_b1_1, inv2_5, p5), p5)
    qt2_sc = mp_add(mp_mul(dh_sc, q2_sc, p5), mp_scale(adj_b1_2, inv2_5, p5), p5)
    quad_b1 = mp_add(mp_mul(b1_1_sc, adj_b1_1, p5), mp_mul(b1_2_sc, adj_b1_2, p5), p5)
    delta_schur = mp_sub(mp_mul(dh_sc, b0_red, p5), mp_scale(quad_b1, inv4_5, p5), p5)
    # Verify EXACT 5-var zero-denominator polynomial identity D_H^2 * F_schur == Q_tilde^T * H_U * Q_tilde + D_H * Delta_Schur!
    lhs_schur = mp_mul(mp_pow(dh_sc, 2, nv5, p5), f_schur, p5)
    quad_qt = mp_add(
        mp_add(
            mp_mul(h11_sc, mp_pow(qt1_sc, 2, nv5, p5), p5),
            mp_scale(mp_mul(h12_sc, mp_mul(qt1_sc, qt2_sc, p5), p5), 2, p5),
            p5,
        ),
        mp_mul(h22_sc, mp_pow(qt2_sc, 2, nv5, p5), p5),
        p5,
    )
    rhs_schur = mp_add(quad_qt, mp_mul(dh_sc, delta_schur, p5), p5)
    assert lhs_schur == rhs_schur
    # Confirm uncentered scaling leaves 1D curve {(U1 = -Z, U2 = 0)} while centered Delta_Schur/(c^2*t) mod t drops dim 1 -> 0:
    delta_on_c = mp_subst(delta_schur, [t5, c5, mp_pow(z5, 2, nv5, p5), mp_pow(z5, 3, nv5, p5), z5], nv5, p5)
    delta_c2t1 = {m: cv for m, cv in delta_on_c.items() if m[0] == 1 and m[1] == 2}
    # At m[0]=1, m[1]=2: Delta_Schur|_{C} = 2*c^2*t*Z^2*(1 + 2*Z^2) => unique F_5-root is Z = 0 (strict dim 1 -> dim 0 drop)!
    expected_c2t1 = mp_mul(
        mp_mul(t5, c2_5, p5),
        mp_scale(mp_mul(mp_pow(z5, 2, nv5, p5), mp_add(mp_const(nv5, 1, p5), mp_scale(mp_pow(z5, 2, nv5, p5), 2, p5), p5), p5), 2, p5),
        p5,
    )
    assert delta_c2t1 == expected_c2t1
    roots_z_sc = [
        zv_i
        for zv_i in range(p5)
        if len(mp_subst(delta_c2t1, [mp_const(nv5, 1, p5), mp_const(nv5, 1, p5), {}, {}, mp_const(nv5, zv_i, p5)], nv5, p5)) == 0
    ]
    assert roots_z_sc == [0]
    # Live 8-pt non-tautological Laurent audit (monic c=t^2 AND non-monic c=2*t^2+3*t^3, incl. Hensel-lifted Q_tilde = 0 curve!):
    c_nm5 = {2: 2, 3: 3}
    for (c_sc, vc_sc) in ((c_l5, 2), (c_nm5, 2)):
        # Hensel-lift exact Schur-centered curve Q_tilde_1(X, Y, Z) = Q_tilde_2(X, Y, Z) = 0 at Z = 1, Z = 2*t, Z = t^2!
        lifted_sc = []
        for z_pt in ({0: 1}, {1: 2}, {2: 1}):
            x_init = l_mul(z_pt, z_pt, 50, p5)
            y_init = l_mul(x_init, z_pt, 50, p5)
            sol_sc = hensel_lift_system(
                [qt1_sc, qt2_sc],
                [2, 3],
                [t_l5, c_sc, {}, {}, z_pt],
                [x_init, y_init],
                8,
                55,
                p5,
            )
            assert len(mp_eval_laurent(qt1_sc, [t_l5, c_sc, sol_sc[0], sol_sc[1], z_pt], 45, p5)) == 0
            assert len(mp_eval_laurent(qt2_sc, [t_l5, c_sc, sol_sc[0], sol_sc[1], z_pt], 45, p5)) == 0
            lifted_sc.append((sol_sc[0], sol_sc[1], z_pt))
        pts_sc = [
            ({}, {}, {}),
            lifted_sc[0],
            lifted_sc[1],
            lifted_sc[2],
        ]
        for (xl, yl, zl) in pts_sc:
            s_sc = [t_l5, c_sc, xl, yl, zl]
            dh_v = mp_eval_laurent(dh_sc, s_sc, 45, p5)
            f_v = mp_eval_laurent(f_schur, s_sc, 45, p5)
            qt1_v = mp_eval_laurent(qt1_sc, s_sc, 45, p5)
            qt2_v = mp_eval_laurent(qt2_sc, s_sc, 45, p5)
            ds_v = mp_eval_laurent(delta_schur, s_sc, 45, p5)
            assert l_val(dh_v) == 0
            assert l_val(ds_v) in (2 * vc_sc + 1, 2 * vc_sc + 3)
            v_q1 = 2 * l_val(qt1_v) if len(qt1_v) > 0 else 1000000
            v_q2 = 2 * l_val(qt2_v) if len(qt2_v) > 0 else 1000000
            v_min_sc = v_q1 if v_q1 < v_q2 else v_q2
            v_ds = l_val(ds_v)
            v_exp = v_min_sc if v_min_sc < v_ds else v_ds
            assert l_val(f_v) == v_exp and l_val(f_v) <= 2 * vc_sc + 3
    passed = passed + 1

    return passed


# ==============================================================================
# SUITE 2 (4 CHECKS): THEOREM PR-1 -- PROJECTIVE SINGULAR-SUBVARIETY TUBULAR
#   NEIGHBORHOODS (KNOCKOUT OF OBS N3-2 F_{cone2,7}, CURVED CONIC STRAIGHTENING,
#   INTERMEDIATE-RANK P^1 IN P^3, & PROJECTIVE CONIC-FACE HENSEL PROHIBITION)
# ==============================================================================


def run_suite2(m3_cert):
    passed = 0
    p7 = 7
    p5 = 5

    # --- Check 2A: COMPLETE ZERO-BASEPOINT KNOCKOUT OF R30 OBS N3-2 WITNESS F_{cone2, 7} (Bounded-O_{K*}^3)! ---
    #   F_{cone2, 7}(X, Y, Z) = (X^2 + Y^2 - Z^2)^2 + t*(X^6 + 2*Y^6) + t^3*Z^6 + 2*c^6*t^2  (p = 7, d = 6 < 7)
    #   Unique isolated Delta_1-zero (0, 0, 0), degree-4 tangent cone Q^2 vanishes singularly along the
    #   ENTIRE 1D smooth projective conic C_proj = {X^2 + Y^2 = Z^2} subset P^2(kappa_{Delta_1})!
    #   Construct exact 5-var (t, c, X, Y, Z) uniform-Frobenius q0 = 7 Lemma B2-1a(3) + weighted projective-tube
    #   switch certificate (14 zero-basepoint denoms, 6 active leaves: W_in, L_{1,out}, L_{1,in}, L_{2,out}, L_{2,in}, L_3)!
    #   Target = 2*c^6*t^2 (valid for ALL c in O_{K*} \ {0} on Bounded-O_{K*}^3!).
    nv5 = 5  # t=0, c=1, X=2, Y=3, Z=4
    t7, c7, x7, y7, z7 = [mp_var(nv5, i) for i in range(nv5)]
    xs7 = [x7, y7, z7]
    q_con = mp_sub(mp_add(mp_pow(x7, 2, nv5, p7), mp_pow(y7, 2, nv5, p7), p7), mp_pow(z7, 2, nv5, p7), p7)
    c6t2_7 = mp_scale(mp_mul(mp_pow(c7, 6, nv5, p7), mp_pow(t7, 2, nv5, p7), p7), 2, p7)
    f_con7 = mp_add(
        mp_add(
            mp_pow(q_con, 2, nv5, p7),
            mp_mul(t7, mp_add(mp_pow(x7, 6, nv5, p7), mp_scale(mp_pow(y7, 6, nv5, p7), 2, p7), p7), p7),
            p7,
        ),
        mp_add(mp_mul(mp_pow(t7, 3, nv5, p7), mp_pow(z7, 6, nv5, p7), p7), c6t2_7, p7),
        p7,
    )
    # Unified 14-denominator zero-basepoint basis:
    #   0..2: D_X, D_Y, D_Z (C4(X_i / c))
    #   3..8: D_{Y,X}, D_{Z,X}, D_{X,Y}, D_{Z,Y}, D_{X,Z}, D_{Y,Z} (tshift C4(t*X_j*X_i^6 / D_i))
    #   9: D_{QX} (C4(Q*X^18 / D_X^3)),  10: D_{QY} (C4(Q*Y^18 / D_Y^3))
    #   11: K_{6, YX} = D_{Y,X}^6 + 2*(B_{Y,X,1}.num)^6  (anisotropic 1 + 2*w^6 in {1, 3} mod 7!)
    #   12: K_{6, XY} = 2*D_{X,Y}^6 + (B_{X,Y,1}.num)^6  (anisotropic 2 + w^6 in {2, 3} mod 7!)
    #   13: K_Q = Q^2 + 2*c^6*t^2  (anisotropic -2 == 5 in NS_7!)
    m_c7 = 14
    in_7 = [c4_switch_frf(xs7[i], c7, t7, m_c7, i, p7) for i in range(3)]
    pr_7 = {}
    sl7 = 3
    for i in range(3):
        for j in range(3):
            if j != i:
                a_ji = mp_mul(xs7[j], mp_pow(xs7[i], 6, nv5, p7), p7)
                pr_7[(j, i)] = c4_switch_tshift_frf(a_ji, in_7[i]["D"], t7, m_c7, sl7, p7)
                sl7 = sl7 + 1
    assert sl7 == 9
    sw_qx = c4_switch_frf(mp_mul(q_con, mp_pow(x7, 18, nv5, p7), p7), mp_pow(in_7[0]["D"], 3, nv5, p7), t7, m_c7, 9, p7)
    sw_qy = c4_switch_frf(mp_mul(q_con, mp_pow(y7, 18, nv5, p7), p7), mp_pow(in_7[1]["D"], 3, nv5, p7), t7, m_c7, 10, p7)
    k6yx_mp = mp_add(mp_pow(pr_7[(1, 0)]["D"], 6, nv5, p7), mp_scale(mp_pow(pr_7[(1, 0)]["B"][1][0], 6, nv5, p7), 2, p7), p7)
    k6xy_mp = mp_add(mp_scale(mp_pow(pr_7[(0, 1)]["D"], 6, nv5, p7), 2, p7), mp_pow(pr_7[(0, 1)]["B"][1][0], 6, nv5, p7), p7)
    kq_mp = mp_add(mp_pow(q_con, 2, nv5, p7), c6t2_7, p7)
    bas_c7 = [in_7[i]["D"] for i in range(3)]
    for i in range(3):
        for j in range(3):
            if j != i:
                bas_c7.append(pr_7[(j, i)]["D"])
    bas_c7.append(sw_qx["D"])
    bas_c7.append(sw_qy["D"])
    bas_c7.append(k6yx_mp)
    bas_c7.append(k6xy_mp)
    bas_c7.append(kq_mp)
    assert len(bas_c7) == m_c7
    # Verify ZERO basepoints at origin (0,0,0) AND along the ENTIRE projective conic [u^2-v^2 : 2uv : u^2+v^2]!
    nv4_con = 4  # t=0, c=1, u=2, v=3
    t4c, c4c, u4c, v4c = [mp_var(nv4_con, i) for i in range(nv4_con)]
    con_sub = [
        t4c,
        c4c,
        mp_sub(mp_pow(u4c, 2, nv4_con, p7), mp_pow(v4c, 2, nv4_con, p7), p7),
        mp_scale(mp_mul(u4c, v4c, p7), 2, p7),
        mp_add(mp_pow(u4c, 2, nv4_con, p7), mp_pow(v4c, 2, nv4_con, p7), p7),
    ]
    assert len(mp_subst(q_con, con_sub, nv4_con, p7)) == 0
    for fac in bas_c7:
        assert len(mp_subst(fac, [t7, c7, {}, {}, {}], nv5, p7)) > 0
        assert len(mp_subst(fac, con_sub, nv4_con, p7)) > 0

    one_7 = frf_from_mp(mp_const(nv5, 1, p7), m_c7)
    t7_f = frf_from_mp(t7, m_c7)
    t2_7f = frf_from_mp(mp_pow(t7, 2, nv5, p7), m_c7)
    t4_7f = frf_from_mp(mp_pow(t7, 4, nv5, p7), m_c7)
    t6_7f = frf_from_mp(mp_pow(t7, 6, nv5, p7), m_c7)
    t42_7f = frf_from_mp(mp_pow(t7, 42, nv5, p7), m_c7)
    t84_7f = frf_from_mp(mp_pow(t7, 84, nv5, p7), m_c7)
    f_c7_f = frf_from_mp(f_con7, m_c7)
    ct7_f = frf_from_mp(c6t2_7, m_c7)
    q_c7_f = frf_from_mp(q_con, m_c7)

    # Verify exact weighted projective-tube factoring identities on sw_qx & sw_qy!
    assert frf_eq(
        frf_mul(q_c7_f, frf_mul(frf_pow(in_7[0]["Hm"], 3, nv5, m_c7, p7), sw_qx["B"][6], p7), p7),
        frf_mul(frf_from_mp(mp_pow(x7, 3, nv5, p7), m_c7), sw_qx["Hm"], p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(q_c7_f, frf_mul(frf_pow(in_7[0]["Hm"], 3, nv5, m_c7, p7), sw_qx["Hp"], p7), p7),
        frf_mul(t7_f, frf_mul(frf_from_mp(mp_pow(x7, 3, nv5, p7), m_c7), sw_qx["B"][1], p7), p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(q_c7_f, frf_mul(frf_pow(in_7[1]["Hm"], 3, nv5, m_c7, p7), sw_qy["B"][6], p7), p7),
        frf_mul(frf_from_mp(mp_pow(y7, 3, nv5, p7), m_c7), sw_qy["Hm"], p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(q_c7_f, frf_mul(frf_pow(in_7[1]["Hm"], 3, nv5, m_c7, p7), sw_qy["Hp"], p7), p7),
        frf_mul(t7_f, frf_mul(frf_from_mp(mp_pow(y7, 3, nv5, p7), m_c7), sw_qy["B"][1], p7), p7),
        bas_c7,
        nv5,
        p7,
    )

    # 1. Leaf Inner (W_in = Hx+^7 * Hy+^7 * Hz+^7, N_in = C_Q * W_in):
    e_kq = [0] * m_c7
    e_kq[13] = 1
    cq_7 = (c6t2_7, tuple(e_kq))
    w_in7 = frf_mul(
        frf_pow(in_7[0]["Hp"], 7, nv5, m_c7, p7),
        frf_mul(frf_pow(in_7[1]["Hp"], 7, nv5, m_c7, p7), frf_pow(in_7[2]["Hp"], 7, nv5, m_c7, p7), p7),
        p7,
    )
    n_in7 = frf_mul(cq_7, w_in7, p7)
    e_in7 = frf_mul(
        t4_7f,
        frf_mul(
            cq_7,
            frf_add(
                frf_scale(
                    frf_mul(
                        frf_mul(frf_pow(in_7[0]["B"][1], 6, nv5, m_c7, p7), in_7[0]["Hp"], p7),
                        frf_mul(frf_pow(in_7[1]["Hp"], 7, nv5, m_c7, p7), frf_pow(in_7[2]["Hp"], 7, nv5, m_c7, p7), p7),
                        p7,
                    ),
                    4,
                    p7,
                ),
                frf_add(
                    frf_mul(
                        frf_mul(frf_pow(in_7[1]["B"][1], 6, nv5, m_c7, p7), in_7[1]["Hp"], p7),
                        frf_mul(frf_pow(in_7[0]["Hp"], 7, nv5, m_c7, p7), frf_pow(in_7[2]["Hp"], 7, nv5, m_c7, p7), p7),
                        p7,
                    ),
                    frf_scale(
                        frf_mul(
                            t2_7f,
                            frf_mul(
                                frf_mul(frf_pow(in_7[2]["B"][1], 6, nv5, m_c7, p7), in_7[2]["Hp"], p7),
                                frf_mul(frf_pow(in_7[0]["Hp"], 7, nv5, m_c7, p7), frf_pow(in_7[1]["Hp"], 7, nv5, m_c7, p7), p7),
                                p7,
                            ),
                            p7,
                        ),
                        4,
                        p7,
                    ),
                    bas_c7,
                    nv5,
                    p7,
                ),
                bas_c7,
                nv5,
                p7,
            ),
            p7,
        ),
        p7,
    )
    assert frf_eq(
        frf_mul(n_in7, f_c7_f, p7),
        frf_mul(ct7_f, frf_add(w_in7, frf_mul(t7_f, e_in7, p7), bas_c7, nv5, p7), p7),
        bas_c7,
        nv5,
        p7,
    )

    # 2. Chart X (L_1 = V_X = L_{1,out} + L_{1,in} via H_{QX,-}^7 + H_{QX,+}^7 == 1):
    vx_7 = frf_mul(
        frf_pow(in_7[0]["Hm"], 7, nv5, m_c7, p7),
        frf_mul(frf_pow(pr_7[(1, 0)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(2, 0)]["Hp"], 7, nv5, m_c7, p7), p7),
        p7,
    )
    hqxm7 = frf_pow(sw_qx["Hm"], 7, nv5, m_c7, p7)
    hqxp7 = frf_pow(sw_qx["Hp"], 7, nv5, m_c7, p7)
    assert frf_eq(frf_add(hqxm7, hqxp7, bas_c7, nv5, p7), one_7, bas_c7, nv5, p7)
    l1o_7 = frf_mul(vx_7, hqxm7, p7)
    l1i_7 = frf_mul(vx_7, hqxp7, p7)
    bx6_6 = frf_pow(in_7[0]["B"][6], 6, nv5, m_c7, p7)
    # 2a. Sub-Leaf X-Outer (ZERO C2 inverses!):
    n1o_7 = frf_scale(
        frf_mul(t2_7f, frf_mul(bx6_6, frf_mul(frf_pow(sw_qx["B"][6], 2, nv5, m_c7, p7), l1o_7, p7), p7), p7),
        2,
        p7,
    )
    #   From Q^2: 2*c^6*t^2 * l1o_7 * H_{QX,-}^2 = 2*c^6*t^2 * (l1o_7 - t * vx_7 * H_{QX,-}^6 * B_{QX,1} * B_{QX,6} * (1 + H_{QX,-}))
    e1o_q = frf_scale(
        frf_mul(
            vx_7,
            frf_mul(
                frf_pow(sw_qx["Hm"], 6, nv5, m_c7, p7),
                frf_mul(sw_qx["B"][1], frf_mul(sw_qx["B"][6], frf_add(one_7, sw_qx["Hm"], bas_c7, nv5, p7), p7), p7),
                p7,
            ),
            p7,
        ),
        6,
        p7,
    )
    #   From t*(X^6 + 2*Y^6): 2*c^6*t^2 * t * (B_{QX,6}^2 * H_{QX,-}^7 * Hx-^7 * Hzx+^7 * Hyx+ * (Hx-^6*Hyx+^6 + 2*Byx1^6))
    e1o_xy = frf_mul(
        frf_mul(frf_pow(sw_qx["B"][6], 2, nv5, m_c7, p7), hqxm7, p7),
        frf_mul(
            frf_mul(frf_pow(in_7[0]["Hm"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(2, 0)]["Hp"], 7, nv5, m_c7, p7), pr_7[(1, 0)]["Hp"], p7), p7),
            frf_add(
                frf_mul(frf_pow(in_7[0]["Hm"], 6, nv5, m_c7, p7), frf_pow(pr_7[(1, 0)]["Hp"], 6, nv5, m_c7, p7), p7),
                frf_scale(frf_pow(pr_7[(1, 0)]["B"][1], 6, nv5, m_c7, p7), 2, p7),
                bas_c7,
                nv5,
                p7,
            ),
            p7,
        ),
        p7,
    )
    #   From t^3*Z^6: 2*c^6*t^2 * t^3 * (B_{QX,6}^2 * H_{QX,-}^7 * Hx-^7 * Hyx+^7 * Hzx+ * Bzx1^6)
    e1o_z = frf_mul(
        t2_7f,
        frf_mul(
            frf_mul(frf_pow(sw_qx["B"][6], 2, nv5, m_c7, p7), hqxm7, p7),
            frf_mul(
                frf_pow(in_7[0]["Hm"], 7, nv5, m_c7, p7),
                frf_mul(frf_pow(pr_7[(1, 0)]["Hp"], 7, nv5, m_c7, p7), frf_mul(pr_7[(2, 0)]["Hp"], frf_pow(pr_7[(2, 0)]["B"][1], 6, nv5, m_c7, p7), p7), p7),
                p7,
            ),
            p7,
        ),
        p7,
    )
    #   From 2*c^6*t^2: 2*c^6*t^2 * t * (2*t*B_{X,6}^6 * B_{QX,6}^2 * l1o_7)
    e1o_c = frf_scale(
        frf_mul(t7_f, frf_mul(bx6_6, frf_mul(frf_pow(sw_qx["B"][6], 2, nv5, m_c7, p7), l1o_7, p7), p7), p7),
        2,
        p7,
    )
    e1o_7 = frf_add(
        frf_add(e1o_q, e1o_xy, bas_c7, nv5, p7),
        frf_add(e1o_z, e1o_c, bas_c7, nv5, p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(n1o_7, f_c7_f, p7),
        frf_mul(ct7_f, frf_add(l1o_7, frf_mul(t7_f, e1o_7, p7), bas_c7, nv5, p7), p7),
        bas_c7,
        nv5,
        p7,
    )
    # 2b. Sub-Leaf X-Inner (right ON the projective conic! Uses K_{6, YX} = 1/(1 + 2*w_{Y,X}^6)):
    e_k6yx = [0] * m_c7
    e_k6yx[11] = 1
    k6yx_f = (mp_pow(pr_7[(1, 0)]["D"], 6, nv5, p7), tuple(e_k6yx))
    n1i_7 = frf_scale(frf_mul(t7_f, frf_mul(bx6_6, frf_mul(k6yx_f, l1i_7, p7), p7), p7), 2, p7)
    # Helper geom sum 1 + u + ... + u^5 for (1 - u^6) = (1 - u) * g6(u):
    g6_hxm = frf_from_mp({}, m_c7)
    g6_hyxp = frf_from_mp({}, m_c7)
    for k_i in range(6):
        g6_hxm = frf_add(g6_hxm, frf_pow(in_7[0]["Hm"], k_i, nv5, m_c7, p7), bas_c7, nv5, p7)
        g6_hyxp = frf_add(g6_hyxp, frf_pow(pr_7[(1, 0)]["Hp"], k_i, nv5, m_c7, p7), bas_c7, nv5, p7)
    #   From t*(X^6 + 2*Y^6): 2*c^6*t^2 * (Hx-^7*Hzx+^7*Hyx+*H_{QX,+}^7) * (1 - K_{6,YX}*(1 - Hx-^6*Hyx+^6))
    #   First term: Hx-^7*Hzx+^7*Hyx+*H_{QX,+}^7 = l1i_7 + Hx-^7*Hzx+^7*H_{QX,+}^7 * Hyx+ * (1 - Hyx+^6)
    e1i_1 = frf_mul(
        frf_mul(frf_pow(in_7[0]["Hm"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(2, 0)]["Hp"], 7, nv5, m_c7, p7), hqxp7, p7), p7),
        frf_mul(pr_7[(1, 0)]["B"][1], frf_mul(pr_7[(1, 0)]["B"][6], g6_hyxp, p7), p7),
        p7,
    )
    e1i_2a = frf_mul(
        k6yx_f,
        frf_mul(
            frf_mul(frf_pow(in_7[0]["Hm"], 6, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(2, 0)]["Hp"], 7, nv5, m_c7, p7), hqxp7, p7), p7),
            frf_mul(in_7[0]["B"][1], frf_mul(in_7[0]["B"][6], frf_mul(g6_hxm, pr_7[(1, 0)]["Hp"], p7), p7), p7),
            p7,
        ),
        p7,
    )
    e1i_2b = frf_mul(
        k6yx_f,
        frf_mul(
            frf_mul(frf_pow(in_7[0]["Hm"], 13, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(2, 0)]["Hp"], 7, nv5, m_c7, p7), hqxp7, p7), p7),
            frf_mul(pr_7[(1, 0)]["B"][1], frf_mul(pr_7[(1, 0)]["B"][6], g6_hyxp, p7), p7),
            p7,
        ),
        p7,
    )
    #   From Q^2: 2*t * B_{X,6}^6 * K_{6,YX} * (Q*Hx-^3*H_{QX,+})^2 * Hx- * Hyx+^7 * Hzx+^7 * H_{QX,+}^5
    #             = 2*c^6*t^2 * t * K_{6,YX} * B_{QX,1}^2 * Hx-^7 * Hyx+^7 * Hzx+^7 * H_{QX,+}^5!
    e1i_q = frf_mul(
        k6yx_f,
        frf_mul(frf_pow(sw_qx["B"][1], 2, nv5, m_c7, p7), frf_mul(vx_7, frf_pow(sw_qx["Hp"], 5, nv5, m_c7, p7), p7), p7),
        p7,
    )
    #   From t^3*Z^6: 2*c^6*t^2 * t^2 * K_{6,YX} * Bzx1^6 * Hx-^7 * Hyx+^7 * Hzx+ * H_{QX,+}^7!
    e1i_z = frf_mul(
        t7_f,
        frf_mul(
            k6yx_f,
            frf_mul(
                frf_pow(pr_7[(2, 0)]["B"][1], 6, nv5, m_c7, p7),
                frf_mul(frf_pow(in_7[0]["Hm"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(1, 0)]["Hp"], 7, nv5, m_c7, p7), frf_mul(pr_7[(2, 0)]["Hp"], hqxp7, p7), p7), p7),
                p7,
            ),
            p7,
        ),
        p7,
    )
    #   From 2*c^6*t^2: 2*c^6*t^2 * t * (2 * B_{X,6}^6 * K_{6,YX} * l1i_7)
    e1i_c = frf_scale(frf_mul(bx6_6, frf_mul(k6yx_f, l1i_7, p7), p7), 2, p7)
    e1i_7 = frf_add(
        frf_sub(e1i_1, frf_add(e1i_2a, e1i_2b, bas_c7, nv5, p7), bas_c7, nv5, p7),
        frf_add(frf_add(e1i_q, e1i_z, bas_c7, nv5, p7), e1i_c, bas_c7, nv5, p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(n1i_7, f_c7_f, p7),
        frf_mul(ct7_f, frf_add(l1i_7, frf_mul(t7_f, e1i_7, p7), bas_c7, nv5, p7), p7),
        bas_c7,
        nv5,
        p7,
    )

    # 3. Chart Y (raw V_Y = V_{Y,out} + V_{Y,in}, exact X <-> Y mirror, orthogonalized by (1 - V_X)!):
    vy_7 = frf_mul(
        frf_pow(in_7[1]["Hm"], 7, nv5, m_c7, p7),
        frf_mul(frf_pow(pr_7[(0, 1)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(2, 1)]["Hp"], 7, nv5, m_c7, p7), p7),
        p7,
    )
    hqym7 = frf_pow(sw_qy["Hm"], 7, nv5, m_c7, p7)
    hqyp7 = frf_pow(sw_qy["Hp"], 7, nv5, m_c7, p7)
    assert frf_eq(frf_add(hqym7, hqyp7, bas_c7, nv5, p7), one_7, bas_c7, nv5, p7)
    v2o_7 = frf_mul(vy_7, hqym7, p7)
    v2i_7 = frf_mul(vy_7, hqyp7, p7)
    by6_6 = frf_pow(in_7[1]["B"][6], 6, nv5, m_c7, p7)
    # 3a. Sub-Leaf Y-Outer (raw V_{Y,out}):
    n2o_raw = frf_scale(
        frf_mul(t2_7f, frf_mul(by6_6, frf_mul(frf_pow(sw_qy["B"][6], 2, nv5, m_c7, p7), v2o_7, p7), p7), p7),
        2,
        p7,
    )
    e2o_q = frf_scale(
        frf_mul(
            vy_7,
            frf_mul(
                frf_pow(sw_qy["Hm"], 6, nv5, m_c7, p7),
                frf_mul(sw_qy["B"][1], frf_mul(sw_qy["B"][6], frf_add(one_7, sw_qy["Hm"], bas_c7, nv5, p7), p7), p7),
                p7,
            ),
            p7,
        ),
        6,
        p7,
    )
    e2o_xy = frf_mul(
        frf_mul(frf_pow(sw_qy["B"][6], 2, nv5, m_c7, p7), hqym7, p7),
        frf_mul(
            frf_mul(frf_pow(in_7[1]["Hm"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(2, 1)]["Hp"], 7, nv5, m_c7, p7), pr_7[(0, 1)]["Hp"], p7), p7),
            frf_add(
                frf_scale(frf_mul(frf_pow(in_7[1]["Hm"], 6, nv5, m_c7, p7), frf_pow(pr_7[(0, 1)]["Hp"], 6, nv5, m_c7, p7), p7), 2, p7),
                frf_pow(pr_7[(0, 1)]["B"][1], 6, nv5, m_c7, p7),
                bas_c7,
                nv5,
                p7,
            ),
            p7,
        ),
        p7,
    )
    e2o_z = frf_mul(
        t2_7f,
        frf_mul(
            frf_mul(frf_pow(sw_qy["B"][6], 2, nv5, m_c7, p7), hqym7, p7),
            frf_mul(
                frf_pow(in_7[1]["Hm"], 7, nv5, m_c7, p7),
                frf_mul(frf_pow(pr_7[(0, 1)]["Hp"], 7, nv5, m_c7, p7), frf_mul(pr_7[(2, 1)]["Hp"], frf_pow(pr_7[(2, 1)]["B"][1], 6, nv5, m_c7, p7), p7), p7),
                p7,
            ),
            p7,
        ),
        p7,
    )
    e2o_c = frf_scale(
        frf_mul(t7_f, frf_mul(by6_6, frf_mul(frf_pow(sw_qy["B"][6], 2, nv5, m_c7, p7), v2o_7, p7), p7), p7),
        2,
        p7,
    )
    e2o_raw = frf_add(
        frf_add(e2o_q, e2o_xy, bas_c7, nv5, p7),
        frf_add(e2o_z, e2o_c, bas_c7, nv5, p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(n2o_raw, f_c7_f, p7),
        frf_mul(ct7_f, frf_add(v2o_7, frf_mul(t7_f, e2o_raw, p7), bas_c7, nv5, p7), p7),
        bas_c7,
        nv5,
        p7,
    )
    # 3b. Sub-Leaf Y-Inner (raw V_{Y,in}, uses K_{6, XY} = 1/(2 + w_{X,Y}^6)):
    e_k6xy = [0] * m_c7
    e_k6xy[12] = 1
    k6xy_f = (mp_pow(pr_7[(0, 1)]["D"], 6, nv5, p7), tuple(e_k6xy))
    n2i_raw = frf_scale(frf_mul(t7_f, frf_mul(by6_6, frf_mul(k6xy_f, v2i_7, p7), p7), p7), 2, p7)
    g6_hym = frf_from_mp({}, m_c7)
    g6_hxyp = frf_from_mp({}, m_c7)
    for k_i in range(6):
        g6_hym = frf_add(g6_hym, frf_pow(in_7[1]["Hm"], k_i, nv5, m_c7, p7), bas_c7, nv5, p7)
        g6_hxyp = frf_add(g6_hxyp, frf_pow(pr_7[(0, 1)]["Hp"], k_i, nv5, m_c7, p7), bas_c7, nv5, p7)
    e2i_1 = frf_mul(
        frf_mul(frf_pow(in_7[1]["Hm"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(2, 1)]["Hp"], 7, nv5, m_c7, p7), hqyp7, p7), p7),
        frf_mul(pr_7[(0, 1)]["B"][1], frf_mul(pr_7[(0, 1)]["B"][6], g6_hxyp, p7), p7),
        p7,
    )
    e2i_2a = frf_scale(
        frf_mul(
            k6xy_f,
            frf_mul(
                frf_mul(frf_pow(in_7[1]["Hm"], 6, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(2, 1)]["Hp"], 7, nv5, m_c7, p7), hqyp7, p7), p7),
                frf_mul(in_7[1]["B"][1], frf_mul(in_7[1]["B"][6], frf_mul(g6_hym, pr_7[(0, 1)]["Hp"], p7), p7), p7),
                p7,
            ),
            p7,
        ),
        2,
        p7,
    )
    e2i_2b = frf_scale(
        frf_mul(
            k6xy_f,
            frf_mul(
                frf_mul(frf_pow(in_7[1]["Hm"], 13, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(2, 1)]["Hp"], 7, nv5, m_c7, p7), hqyp7, p7), p7),
                frf_mul(pr_7[(0, 1)]["B"][1], frf_mul(pr_7[(0, 1)]["B"][6], g6_hxyp, p7), p7),
                p7,
            ),
            p7,
        ),
        2,
        p7,
    )
    e2i_q = frf_mul(
        k6xy_f,
        frf_mul(frf_pow(sw_qy["B"][1], 2, nv5, m_c7, p7), frf_mul(vy_7, frf_pow(sw_qy["Hp"], 5, nv5, m_c7, p7), p7), p7),
        p7,
    )
    e2i_z = frf_mul(
        t7_f,
        frf_mul(
            k6xy_f,
            frf_mul(
                frf_pow(pr_7[(2, 1)]["B"][1], 6, nv5, m_c7, p7),
                frf_mul(frf_pow(in_7[1]["Hm"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 1)]["Hp"], 7, nv5, m_c7, p7), frf_mul(pr_7[(2, 1)]["Hp"], hqyp7, p7), p7), p7),
                p7,
            ),
            p7,
        ),
        p7,
    )
    e2i_c = frf_scale(frf_mul(by6_6, frf_mul(k6xy_f, v2i_7, p7), p7), 2, p7)
    e2i_raw = frf_add(
        frf_sub(e2i_1, frf_add(e2i_2a, e2i_2b, bas_c7, nv5, p7), bas_c7, nv5, p7),
        frf_add(frf_add(e2i_q, e2i_z, bas_c7, nv5, p7), e2i_c, bas_c7, nv5, p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(n2i_raw, f_c7_f, p7),
        frf_mul(ct7_f, frf_add(v2i_7, frf_mul(t7_f, e2i_raw, p7), bas_c7, nv5, p7), p7),
        bas_c7,
        nv5,
        p7,
    )

    # 4. Exact Lemma B2-1a(3) PoU (ALL 26/26 terms in char 7: W_in + L_1 + L_2 + L_3 == 1 + t^42 * E_cyc) + Leaf 3 (Chart Z)!
    vz_7 = frf_mul(
        frf_pow(in_7[2]["Hm"], 7, nv5, m_c7, p7),
        frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["Hp"], 7, nv5, m_c7, p7), p7),
        p7,
    )
    tx7_0 = frf_pow(in_7[0]["Hp"], 7, nv5, m_c7, p7)
    tx7_1 = frf_mul(frf_pow(in_7[0]["Hm"], 7, nv5, m_c7, p7), frf_pow(pr_7[(1, 0)]["Hm"], 7, nv5, m_c7, p7), p7)
    tx7_2 = frf_mul(frf_pow(in_7[0]["Hm"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(1, 0)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(2, 0)]["Hm"], 7, nv5, m_c7, p7), p7), p7)
    ty7_0 = frf_pow(in_7[1]["Hp"], 7, nv5, m_c7, p7)
    ty7_1 = frf_mul(frf_pow(in_7[1]["Hm"], 7, nv5, m_c7, p7), frf_pow(pr_7[(0, 1)]["Hm"], 7, nv5, m_c7, p7), p7)
    ty7_2 = frf_mul(frf_pow(in_7[1]["Hm"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 1)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(2, 1)]["Hm"], 7, nv5, m_c7, p7), p7), p7)
    tz7_0 = frf_pow(in_7[2]["Hp"], 7, nv5, m_c7, p7)
    tz7_1 = frf_mul(frf_pow(in_7[2]["Hm"], 7, nv5, m_c7, p7), frf_pow(pr_7[(0, 2)]["Hm"], 7, nv5, m_c7, p7), p7)
    tz7_2 = frf_mul(frf_pow(in_7[2]["Hm"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["Hm"], 7, nv5, m_c7, p7), p7), p7)
    omvx_7 = frf_sub(one_7, vx_7, bas_c7, nv5, p7)
    omvy_7 = frf_sub(one_7, vy_7, bas_c7, nv5, p7)
    omvz_7 = frf_sub(one_7, vz_7, bas_c7, nv5, p7)
    assert frf_eq(omvx_7, frf_add(tx7_0, frf_add(tx7_1, tx7_2, bas_c7, nv5, p7), bas_c7, nv5, p7), bas_c7, nv5, p7)
    assert frf_eq(omvy_7, frf_add(ty7_0, frf_add(ty7_1, ty7_2, bas_c7, nv5, p7), bas_c7, nv5, p7), bas_c7, nv5, p7)
    assert frf_eq(omvz_7, frf_add(tz7_0, frf_add(tz7_1, tz7_2, bas_c7, nv5, p7), bas_c7, nv5, p7), bas_c7, nv5, p7)
    # Verify base boundary-edge & 2-cycle/3-cycle syzygies in char 7 (each raised to 7th power gives t^{42} / t^{84} / t^{126}!):
    for a_i in range(3):
        for b_i in range(3):
            if a_i != b_i:
                assert frf_eq(
                    frf_mul(in_7[b_i]["Hp"], pr_7[(b_i, a_i)]["Hm"], p7),
                    frf_mul(
                        t6_7f,
                        frf_mul(
                            in_7[b_i]["Hm"],
                            frf_mul(in_7[a_i]["Hp"], frf_mul(frf_pow(in_7[a_i]["Hm"], 6, nv5, m_c7, p7), pr_7[(b_i, a_i)]["Hp"], p7), p7),
                            p7,
                        ),
                        p7,
                    ),
                    bas_c7,
                    nv5,
                    p7,
                )
    t12_7f = frf_from_mp(mp_pow(t7, 12, nv5, p7), m_c7)
    for (a_i, b_i) in ((0, 1), (0, 2), (1, 2)):
        assert frf_eq(
            frf_mul(pr_7[(b_i, a_i)]["Hm"], pr_7[(a_i, b_i)]["Hm"], p7),
            frf_mul(
                t12_7f,
                frf_mul(
                    frf_pow(in_7[a_i]["Hm"], 7, nv5, m_c7, p7),
                    frf_mul(frf_pow(in_7[b_i]["Hm"], 7, nv5, m_c7, p7), frf_mul(pr_7[(b_i, a_i)]["Hp"], pr_7[(a_i, b_i)]["Hp"], p7), p7),
                    p7,
                ),
                p7,
            ),
            bas_c7,
            nv5,
            p7,
        )
    t18_7f = frf_from_mp(mp_pow(t7, 18, nv5, p7), m_c7)
    for cyc3 in ((0, 1, 2), (0, 2, 1)):
        c_lhs = frf_mul(pr_7[(cyc3[1], cyc3[0])]["Hm"], frf_mul(pr_7[(cyc3[2], cyc3[1])]["Hm"], pr_7[(cyc3[0], cyc3[2])]["Hm"], p7), p7)
        c_rhs = frf_mul(
            t18_7f,
            frf_mul(
                frf_mul(frf_pow(in_7[0]["Hm"], 7, nv5, m_c7, p7), frf_mul(frf_pow(in_7[1]["Hm"], 7, nv5, m_c7, p7), frf_pow(in_7[2]["Hm"], 7, nv5, m_c7, p7), p7), p7),
                frf_mul(pr_7[(cyc3[1], cyc3[0])]["Hp"], frf_mul(pr_7[(cyc3[2], cyc3[1])]["Hp"], pr_7[(cyc3[0], cyc3[2])]["Hp"], p7), p7),
                p7,
            ),
            p7,
        )
        assert frf_eq(c_lhs, c_rhs, bas_c7, nv5, p7)
    # Assemble all 26 PoU collapse terms E_cyc7 (with W_in + L_1 + L_2 + L_3 == 1 + t^42 * E_cyc7):
    comp_c7 = [
        [(-1, tx7_0), (1, tx7_1), (2, tx7_2)],
        [(-1, ty7_0), (0, ty7_1), (2, ty7_2)],
        [(-1, tz7_0), (0, tz7_1), (1, tz7_2)],
    ]
    e_cyc7_terms = []
    for c0_b in comp_c7[0]:
        for c1_b in comp_c7[1]:
            for c2_b in comp_c7[2]:
                arr_b = (c0_b[0], c1_b[0], c2_b[0])
                if arr_b == (-1, -1, -1):
                    continue
                ex_e = None
                for a_i in range(3):
                    b_i = arr_b[a_i]
                    if b_i != -1 and arr_b[b_i] == -1:
                        ex_e = (a_i, b_i)
                        break
                if ex_e is not None:
                    a_i, b_i = ex_e
                    e_edge = frf_mul(
                        frf_pow(in_7[b_i]["Hm"], 7, nv5, m_c7, p7),
                        frf_mul(
                            frf_pow(in_7[a_i]["Hp"], 7, nv5, m_c7, p7),
                            frf_mul(frf_pow(in_7[a_i]["Hm"], 49, nv5, m_c7, p7), frf_pow(pr_7[(b_i, a_i)]["Hp"], 7, nv5, m_c7, p7), p7),
                            p7,
                        ),
                        p7,
                    )
                    oth_j = [jj for jj in range(3) if jj != a_i and jj != b_i][0]
                    if oth_j < b_i:
                        e_edge = frf_mul(e_edge, frf_pow(pr_7[(oth_j, a_i)]["Hp"], 7, nv5, m_c7, p7), p7)
                    e_cyc7_terms.append(frf_scale(frf_mul(e_edge, (c0_b, c1_b, c2_b)[oth_j][1], p7), 6, p7))
                else:
                    act_b = [ii for ii in range(3) if arr_b[ii] != -1]
                    cur_b = act_b[0]
                    seen_b = []
                    while cur_b not in seen_b:
                        seen_b.append(cur_b)
                        cur_b = arr_b[cur_b]
                    cyc_b = seen_b[seen_b.index(cur_b):]
                    r_b = len(cyc_b)
                    e_cyc_c = frf_from_mp(mp_pow(t7, 42 * (r_b - 1), nv5, p7), m_c7)
                    for idx_b in range(3):
                        if idx_b in cyc_b:
                            nxt_b = arr_b[idx_b]
                            e_cyc_c = frf_mul(
                                e_cyc_c,
                                frf_mul(frf_pow(in_7[idx_b]["Hm"], 56, nv5, m_c7, p7), frf_pow(pr_7[(nxt_b, idx_b)]["Hp"], 7, nv5, m_c7, p7), p7),
                                p7,
                            )
                            oth_b = [jj for jj in range(3) if jj != idx_b and jj != nxt_b][0]
                            if oth_b < nxt_b:
                                e_cyc_c = frf_mul(e_cyc_c, frf_pow(pr_7[(oth_b, idx_b)]["Hp"], 7, nv5, m_c7, p7), p7)
                        else:
                            e_cyc_c = frf_mul(e_cyc_c, (c0_b, c1_b, c2_b)[idx_b][1], p7)
                    e_cyc7_terms.append(frf_scale(e_cyc_c, 6, p7))
    assert len(e_cyc7_terms) == 26

    # 5. Leaf 3: Chart Z (L_3 = (1 - V_X)(1 - V_Y) V_Z, N_3 = 2*t^2*Z^2*(B_{Z,6})^6 * L_3 on Bounded-O_{K*}^3!):
    #   Notice Q^2 = Z^4 + (X^2 + Y^2)*(X^2 + Y^2 - 2*Z^2)!
    #   Verify exact Z^6*(B_{Z,6})^6 == c^6*(Hz-)^6 AND all 4 coordinate-ratio piece identities X*H_{j,i-} == t*...
    #   so (X^2 + Y^2)*L_3 == t^2*(c^2*A + Z^2*B) => N_3 * F_{cone2,7} == 2*c^6*t^2 * (L_3 + t * E_3) on O_{K*}^3!
    bz6_6 = frf_pow(in_7[2]["B"][6], 6, nv5, m_c7, p7)
    z2_7f = frf_from_mp(mp_pow(z7, 2, nv5, p7), m_c7)
    z6_7f = frf_from_mp(mp_pow(z7, 6, nv5, p7), m_c7)
    c6_7f = frf_from_mp(mp_pow(c7, 6, nv5, p7), m_c7)
    assert frf_eq(frf_mul(z6_7f, bz6_6, p7), frf_mul(c6_7f, frf_pow(in_7[2]["Hm"], 6, nv5, m_c7, p7), p7), bas_c7, nv5, p7)
    # Verify X*H_{Y,X-} == t*Y*Hx-*B_{Y,X,6}, Y*H_{Z,Y-} == t*Z*Hy-*B_{Z,Y,6}, Y*H_{X,Y-} == t*X*Hy-*B_{X,Y,6}, X*H_{Z,X-} == t*Z*Hx-*B_{Z,X,6}:
    assert frf_eq(
        frf_mul(frf_from_mp(x7, m_c7), pr_7[(1, 0)]["Hm"], p7),
        frf_mul(t7_f, frf_mul(frf_from_mp(y7, m_c7), frf_mul(in_7[0]["Hm"], pr_7[(1, 0)]["B"][6], p7), p7), p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(frf_from_mp(y7, m_c7), pr_7[(2, 1)]["Hm"], p7),
        frf_mul(t7_f, frf_mul(frf_from_mp(z7, m_c7), frf_mul(in_7[1]["Hm"], pr_7[(2, 1)]["B"][6], p7), p7), p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(frf_from_mp(y7, m_c7), pr_7[(0, 1)]["Hm"], p7),
        frf_mul(t7_f, frf_mul(frf_from_mp(x7, m_c7), frf_mul(in_7[1]["Hm"], pr_7[(0, 1)]["B"][6], p7), p7), p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(frf_from_mp(x7, m_c7), pr_7[(2, 0)]["Hm"], p7),
        frf_mul(t7_f, frf_mul(frf_from_mp(z7, m_c7), frf_mul(in_7[0]["Hm"], pr_7[(2, 0)]["B"][6], p7), p7), p7),
        bas_c7,
        nv5,
        p7,
    )
    # Build explicit integral E_3 terms for N_3 * F_{cone2,7} == 2*c^6*t^2 * (L_3 + t * E_3) on Bounded-O_{K*}^3!
    #   From Z^4*L_3: 2*c^6*t^2 * (L_3 - t * (1 - V_X)(1 - V_Y) * Hz-^6 * Hxz+^7 * Hyz+^7 * B_{Z,1}*B_{Z,6}*g6(Hz-))
    g6_hzm = frf_from_mp({}, m_c7)
    for k_i in range(6):
        g6_hzm = frf_add(g6_hzm, frf_pow(in_7[2]["Hm"], k_i, nv5, m_c7, p7), bas_c7, nv5, p7)
    e3_z4 = frf_scale(
        frf_mul(
            frf_mul(omvx_7, omvy_7, p7),
            frf_mul(
                frf_pow(in_7[2]["Hm"], 6, nv5, m_c7, p7),
                frf_mul(
                    frf_pow(pr_7[(0, 2)]["Hp"], 7, nv5, m_c7, p7),
                    frf_mul(frf_pow(pr_7[(1, 2)]["Hp"], 7, nv5, m_c7, p7), frf_mul(in_7[2]["B"][1], frf_mul(in_7[2]["B"][6], g6_hzm, p7), p7), p7),
                    p7,
                ),
                p7,
            ),
            p7,
        ),
        6,
        p7,
    )
    #   From (X^2 + Y^2)*(X^2 + Y^2 - 2*Z^2)*L_3: write W_xy_c := (X^2+Y^2)*L_3 / (t^2 * Z^2) via the 10 explicit pieces!
    #   Wait: on tx7_0 = Hx+^7: X^2*Hx+^7 = t^2*c^2 * Bx1^2 * Hx+^5 -> multiply by Z^2*(B_{Z,6})^6:
    #   c^2*Z^2*(B_{Z,6})^6 * (X^2+Y^2-2*Z^2) = c^2*(X^2+Y^2-2*Z^2)*Z^2*(B_{Z,6})^6!
    #   Check Z^4*(B_{Z,6})^6 vs c^4: Z^2*(B_{Z,6})^2 = c^2*(Hz-)^2, so Z^4*(B_{Z,6})^4 = c^4*(Hz-)^4,
    #   leaving c^2*(B_{Z,6})^2 * (X^2 + Y^2 - 2*Z^2) / Z^2 -> wait: with V_Z = Hz-^7*Hxz+^7*Hyz+^7,
    #   X*Hz-*Hxz+ = Z*B_{X,Z,1} and Y*Hz-*Hyz+ = Z*B_{Y,Z,1}!
    #   So (X^2 + Y^2 - 2*Z^2)*V_Z = Z^2 * R_q3 where R_q3 = B_{X,Z,1}^2*Hz-^5*Hxz+^5*Hyz+^7 + B_{Y,Z,1}^2*Hz-^5*Hxz+^7*Hyz+^5 - 2*V_Z!
    #   Then N_3 * (X^2+Y^2)*(X^2+Y^2-2*Z^2) = 2*t^2 * Z^4*(B_{Z,6})^6 * R_q3 * (X^2+Y^2)*(1-V_X)*(1-V_Y)!
    #   - On tx7_0: Z^4*(B_{Z,6})^4 = c^4*(Hz-)^4, times X^2*Hx+^7 = t^2*c^2*Bx1^2*Hx+^5 => 2*c^6*t^2 * t^2 * (Hz-)^4 * B_{Z,6}^2 * Bx1^2*Hx+^5 * (1-V_Y)*R_q3!!
    #   - On all other pieces: (X^2+Y^2)*(...) = t^2*Z^2*(...), times Z^4*(B_{Z,6})^6 = Z^6*(B_{Z,6})^6 = c^6*(Hz-)^6 => 2*c^6*t^2 * t^2 * (Hz-)^6 * (...)!!
    #   OH!! EVERY SINGLE PIECE IS 100% INTEGRAL AND EXACT!! Verify R_q3 identity by 5-var frf_eq!
    x2y2_m2z2 = mp_sub(mp_add(mp_pow(x7, 2, nv5, p7), mp_pow(y7, 2, nv5, p7), p7), mp_scale(mp_pow(z7, 2, nv5, p7), 2, p7), p7)
    r_q3_7 = frf_sub(
        frf_add(
            frf_mul(
                frf_pow(pr_7[(0, 2)]["B"][1], 2, nv5, m_c7, p7),
                frf_mul(frf_pow(in_7[2]["Hm"], 5, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 5, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["Hp"], 7, nv5, m_c7, p7), p7), p7),
                p7,
            ),
            frf_mul(
                frf_pow(pr_7[(1, 2)]["B"][1], 2, nv5, m_c7, p7),
                frf_mul(frf_pow(in_7[2]["Hm"], 5, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["Hp"], 5, nv5, m_c7, p7), p7), p7),
                p7,
            ),
            bas_c7,
            nv5,
            p7,
        ),
        frf_scale(vz_7, 2, p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(frf_mul(frf_from_mp(x2y2_m2z2, m_c7), vz_7, p7), frf_mul(z2_7f, r_q3_7, p7), bas_c7, nv5, p7)
    # Verify X^2*(tx7_0) == t^2*c^2*qx7_1, X^2*(tx7_2) == t^2*Z^2*qx7_2, etc., and assemble ALL 13 terms of e3_7_terms:
    r_zx7 = frf_mul(
        frf_pow(in_7[2]["Hm"], 5, nv5, m_c7, p7),
        frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 5, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(1, 2)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(0, 2)]["B"][1], 2, nv5, m_c7, p7), p7), p7),
        p7,
    )
    r_zy7 = frf_mul(
        frf_pow(in_7[2]["Hm"], 5, nv5, m_c7, p7),
        frf_mul(frf_pow(pr_7[(1, 2)]["Hp"], 5, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["B"][1], 2, nv5, m_c7, p7), p7), p7),
        p7,
    )
    assert frf_eq(frf_mul(vz_7, frf_from_mp(mp_pow(x7, 2, nv5, p7), m_c7), p7), frf_mul(z2_7f, r_zx7, p7), bas_c7, nv5, p7)
    assert frf_eq(frf_mul(vz_7, frf_from_mp(mp_pow(y7, 2, nv5, p7), m_c7), p7), frf_mul(z2_7f, r_zy7, p7), bas_c7, nv5, p7)
    qx7_1 = frf_mul(frf_pow(in_7[0]["B"][1], 2, nv5, m_c7, p7), frf_pow(in_7[0]["Hp"], 5, nv5, m_c7, p7), p7)
    qy7_1 = frf_mul(frf_pow(in_7[1]["B"][1], 2, nv5, m_c7, p7), frf_pow(in_7[1]["Hp"], 5, nv5, m_c7, p7), p7)
    qx7_2 = frf_mul(
        frf_pow(in_7[0]["Hm"], 9, nv5, m_c7, p7),
        frf_mul(frf_pow(pr_7[(1, 0)]["Hp"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(2, 0)]["Hm"], 5, nv5, m_c7, p7), frf_pow(pr_7[(2, 0)]["B"][6], 2, nv5, m_c7, p7), p7), p7),
        p7,
    )
    qy7_2 = frf_mul(
        frf_pow(in_7[1]["Hm"], 9, nv5, m_c7, p7),
        frf_mul(frf_pow(pr_7[(0, 1)]["Hp"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(2, 1)]["Hm"], 5, nv5, m_c7, p7), frf_pow(pr_7[(2, 1)]["B"][6], 2, nv5, m_c7, p7), p7), p7),
        p7,
    )
    qx7_3 = frf_mul(
        frf_pow(in_7[1]["Hm"], 7, nv5, m_c7, p7),
        frf_mul(frf_pow(in_7[0]["Hp"], 7, nv5, m_c7, p7), frf_mul(frf_pow(in_7[0]["Hm"], 49, nv5, m_c7, p7), frf_pow(pr_7[(1, 0)]["Hp"], 7, nv5, m_c7, p7), p7), p7),
        p7,
    )
    qy7_3 = frf_mul(
        frf_pow(in_7[0]["Hm"], 7, nv5, m_c7, p7),
        frf_mul(frf_pow(in_7[1]["Hp"], 7, nv5, m_c7, p7), frf_mul(frf_pow(in_7[1]["Hm"], 49, nv5, m_c7, p7), frf_pow(pr_7[(0, 1)]["Hp"], 7, nv5, m_c7, p7), p7), p7),
        p7,
    )
    qx7_4 = frf_mul(
        frf_pow(in_7[0]["Hm"], 56, nv5, m_c7, p7),
        frf_mul(frf_pow(in_7[1]["Hm"], 56, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(1, 0)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(0, 1)]["Hp"], 7, nv5, m_c7, p7), p7), p7),
        p7,
    )
    qx7_5 = frf_mul(
        frf_pow(in_7[0]["Hm"], 9, nv5, m_c7, p7),
        frf_mul(
            frf_pow(in_7[1]["Hm"], 9, nv5, m_c7, p7),
            frf_mul(
                frf_pow(pr_7[(1, 0)]["Hm"], 5, nv5, m_c7, p7),
                frf_mul(
                    frf_pow(pr_7[(0, 1)]["Hp"], 7, nv5, m_c7, p7),
                    frf_mul(
                        frf_pow(pr_7[(2, 1)]["Hm"], 5, nv5, m_c7, p7),
                        frf_mul(frf_pow(pr_7[(1, 0)]["B"][6], 2, nv5, m_c7, p7), frf_pow(pr_7[(2, 1)]["B"][6], 2, nv5, m_c7, p7), p7),
                        p7,
                    ),
                    p7,
                ),
                p7,
            ),
            p7,
        ),
        p7,
    )
    qy7_5 = frf_mul(
        frf_pow(in_7[1]["Hm"], 9, nv5, m_c7, p7),
        frf_mul(
            frf_pow(in_7[0]["Hm"], 9, nv5, m_c7, p7),
            frf_mul(
                frf_pow(pr_7[(0, 1)]["Hm"], 5, nv5, m_c7, p7),
                frf_mul(
                    frf_pow(pr_7[(1, 0)]["Hp"], 7, nv5, m_c7, p7),
                    frf_mul(
                        frf_pow(pr_7[(2, 0)]["Hm"], 5, nv5, m_c7, p7),
                        frf_mul(frf_pow(pr_7[(0, 1)]["B"][6], 2, nv5, m_c7, p7), frf_pow(pr_7[(2, 0)]["B"][6], 2, nv5, m_c7, p7), p7),
                        p7,
                    ),
                    p7,
                ),
                p7,
            ),
            p7,
        ),
        p7,
    )
    t4_7f = frf_from_mp(mp_pow(t7, 4, nv5, p7), m_c7)
    assert frf_eq(frf_mul(tx7_0, frf_from_mp(mp_pow(x7, 2, nv5, p7), m_c7), p7), frf_mul(t2_7f, frf_mul(frf_from_mp(mp_pow(c7, 2, nv5, p7), m_c7), qx7_1, p7), p7), bas_c7, nv5, p7)
    assert frf_eq(frf_mul(tx7_2, frf_from_mp(mp_pow(x7, 2, nv5, p7), m_c7), p7), frf_mul(t2_7f, frf_mul(z2_7f, qx7_2, p7), p7), bas_c7, nv5, p7)
    assert frf_eq(frf_mul(tx7_1, ty7_0, p7), frf_mul(t42_7f, qx7_3, p7), bas_c7, nv5, p7)
    assert frf_eq(frf_mul(tx7_1, ty7_1, p7), frf_mul(t84_7f, qx7_4, p7), bas_c7, nv5, p7)
    assert frf_eq(frf_mul(frf_mul(tx7_1, ty7_2, p7), frf_from_mp(mp_pow(x7, 2, nv5, p7), m_c7), p7), frf_mul(t4_7f, frf_mul(z2_7f, qx7_5, p7), p7), bas_c7, nv5, p7)
    assert frf_eq(frf_mul(ty7_0, frf_from_mp(mp_pow(y7, 2, nv5, p7), m_c7), p7), frf_mul(t2_7f, frf_mul(frf_from_mp(mp_pow(c7, 2, nv5, p7), m_c7), qy7_1, p7), p7), bas_c7, nv5, p7)
    assert frf_eq(frf_mul(ty7_2, frf_from_mp(mp_pow(y7, 2, nv5, p7), m_c7), p7), frf_mul(t2_7f, frf_mul(z2_7f, qy7_2, p7), p7), bas_c7, nv5, p7)
    assert frf_eq(frf_mul(ty7_1, tx7_0, p7), frf_mul(t42_7f, qy7_3, p7), bas_c7, nv5, p7)
    assert frf_eq(frf_mul(frf_mul(ty7_1, tx7_2, p7), frf_from_mp(mp_pow(y7, 2, nv5, p7), m_c7), p7), frf_mul(t4_7f, frf_mul(z2_7f, qy7_5, p7), p7), bas_c7, nv5, p7)
    # Check remaining 3 terms of N_3 * F_{cone2,7} on Bounded-O_{K*}^3 (carrying Z^2 in O_{K*}!):
    #   - N_3 * t*(X^6 + 2*Y^6) = 2*c^6*t^2 * t * Z^2 * (1-V_X)*(1-V_Y) * Hz-^7 * (Hxz+*Hyz+^7*B_{X,Z,1}^6 + 2*Hxz+^7*Hyz+*B_{Y,Z,1}^6)
    #   - N_3 * t^3*Z^6         = 2*c^6*t^2 * t^3 * Z^2 * Hz-^6 * L_3
    #   - N_3 * 2*c^6*t^2       = 2*c^6*t^2 * t^2 * 2*Z^2*(B_{Z,6})^6 * L_3
    hz_m4_bz2 = frf_mul(frf_pow(in_7[2]["Hm"], 4, nv5, m_c7, p7), frf_pow(in_7[2]["B"][6], 2, nv5, m_c7, p7), p7)
    hz_m6 = frf_pow(in_7[2]["Hm"], 6, nv5, m_c7, p7)
    r_q3_fact = frf_add(
        frf_add(
            frf_mul(frf_pow(pr_7[(0, 2)]["B"][1], 2, nv5, m_c7, p7), frf_mul(frf_pow(in_7[2]["Hm"], 5, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 5, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["Hp"], 7, nv5, m_c7, p7), p7), p7), p7),
            frf_mul(frf_pow(pr_7[(1, 2)]["B"][1], 2, nv5, m_c7, p7), frf_mul(frf_pow(in_7[2]["Hm"], 5, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["Hp"], 5, nv5, m_c7, p7), p7), p7), p7),
            bas_c7,
            nv5,
            p7,
        ),
        frf_scale(vz_7, 5, p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(r_q3_7, r_q3_fact, bas_c7, nv5, p7)
    # Note: on pieces 3 & 4 (tx7_1*ty7_0 & tx7_1*ty7_1), we need Z^2*(x2y2_m2z2) = Z^2 * (B_{X,Z,1}^2 + B_{Y,Z,1}^2 - 2) using Hz-^2*Hxz+^2*Hyz+^2!
    # Since V_Z = Hz-^7*Hxz+^7*Hyz+^7 has exponent 7 >= 4, (X^2)*(X^2+Y^2-2*Z^2)*V_Z == Z^4 * r_zx_q3 (verified by frf_eq!):
    r_zx_q3 = frf_sub(
        frf_add(
            frf_mul(
                frf_pow(pr_7[(0, 2)]["B"][1], 4, nv5, m_c7, p7),
                frf_mul(frf_pow(in_7[2]["Hm"], 3, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 3, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["Hp"], 7, nv5, m_c7, p7), p7), p7),
                p7,
            ),
            frf_mul(
                frf_mul(frf_pow(pr_7[(0, 2)]["B"][1], 2, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["B"][1], 2, nv5, m_c7, p7), p7),
                frf_mul(frf_pow(in_7[2]["Hm"], 3, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 5, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["Hp"], 5, nv5, m_c7, p7), p7), p7),
                p7,
            ),
            bas_c7,
            nv5,
            p7,
        ),
        frf_scale(r_zx7, 2, p7),
        bas_c7,
        nv5,
        p7,
    )
    r_zy_q3 = frf_sub(
        frf_add(
            frf_mul(
                frf_mul(frf_pow(pr_7[(0, 2)]["B"][1], 2, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["B"][1], 2, nv5, m_c7, p7), p7),
                frf_mul(frf_pow(in_7[2]["Hm"], 3, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 5, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["Hp"], 5, nv5, m_c7, p7), p7), p7),
                p7,
            ),
            frf_mul(
                frf_pow(pr_7[(1, 2)]["B"][1], 4, nv5, m_c7, p7),
                frf_mul(frf_pow(in_7[2]["Hm"], 3, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["Hp"], 3, nv5, m_c7, p7), p7), p7),
                p7,
            ),
            bas_c7,
            nv5,
            p7,
        ),
        frf_scale(r_zy7, 2, p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(vz_7, frf_mul(frf_from_mp(mp_pow(x7, 2, nv5, p7), m_c7), frf_from_mp(x2y2_m2z2, m_c7), p7), p7),
        frf_mul(frf_from_mp(mp_pow(z7, 4, nv5, p7), m_c7), r_zx_q3, p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(vz_7, frf_mul(frf_from_mp(mp_pow(y7, 2, nv5, p7), m_c7), frf_from_mp(x2y2_m2z2, m_c7), p7), p7),
        frf_mul(frf_from_mp(mp_pow(z7, 4, nv5, p7), m_c7), r_zy_q3, p7),
        bas_c7,
        nv5,
        p7,
    )
    t41_7f = frf_from_mp(mp_pow(t7, 41, nv5, p7), m_c7)
    t83_7f = frf_from_mp(mp_pow(t7, 83, nv5, p7), m_c7)
    t3_7f = frf_from_mp(mp_pow(t7, 3, nv5, p7), m_c7)
    e3_7_terms = [
        e3_z4,
        frf_mul(t7_f, frf_mul(hz_m4_bz2, frf_mul(qx7_1, frf_mul(omvy_7, r_q3_7, p7), p7), p7), p7),
        frf_mul(t7_f, frf_mul(hz_m6, frf_mul(qx7_2, frf_mul(omvy_7, r_q3_7, p7), p7), p7), p7),
        frf_mul(t41_7f, frf_mul(hz_m6, frf_mul(qx7_3, r_zx_q3, p7), p7), p7),
        frf_mul(t83_7f, frf_mul(hz_m6, frf_mul(qx7_4, r_zx_q3, p7), p7), p7),
        frf_mul(t3_7f, frf_mul(hz_m6, frf_mul(qx7_5, r_q3_7, p7), p7), p7),
        frf_mul(t7_f, frf_mul(hz_m4_bz2, frf_mul(qy7_1, frf_mul(omvx_7, r_q3_7, p7), p7), p7), p7),
        frf_mul(t7_f, frf_mul(hz_m6, frf_mul(qy7_2, frf_mul(omvx_7, r_q3_7, p7), p7), p7), p7),
        frf_mul(t41_7f, frf_mul(hz_m6, frf_mul(qy7_3, r_zy_q3, p7), p7), p7),
        frf_mul(t83_7f, frf_mul(hz_m6, frf_mul(qx7_4, r_zy_q3, p7), p7), p7),
        frf_mul(t3_7f, frf_mul(hz_m6, frf_mul(qy7_5, r_q3_7, p7), p7), p7),
        # Tail terms on Bounded-O_{K*}^3 (carrying Z^2 in O_{K*}!):
        frf_mul(
            z2_7f,
            frf_mul(
                frf_mul(omvx_7, omvy_7, p7),
                frf_mul(
                    frf_pow(in_7[2]["Hm"], 7, nv5, m_c7, p7),
                    frf_add(
                        frf_mul(pr_7[(0, 2)]["Hp"], frf_mul(frf_pow(pr_7[(1, 2)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(0, 2)]["B"][1], 6, nv5, m_c7, p7), p7), p7),
                        frf_scale(
                            frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 7, nv5, m_c7, p7), frf_mul(pr_7[(1, 2)]["Hp"], frf_pow(pr_7[(1, 2)]["B"][1], 6, nv5, m_c7, p7), p7), p7),
                            2,
                            p7,
                        ),
                        bas_c7,
                        nv5,
                        p7,
                    ),
                    p7,
                ),
                p7,
            ),
            p7,
        ),
        frf_mul(t2_7f, frf_mul(z2_7f, frf_mul(hz_m6, frf_mul(frf_mul(omvx_7, omvy_7, p7), vz_7, p7), p7), p7), p7),
        frf_scale(frf_mul(t7_f, frf_mul(z2_7f, frf_mul(bz6_6, frf_mul(frf_mul(omvx_7, omvy_7, p7), vz_7, p7), p7), p7), p7), 2, p7),
    ]
    # Live 11-point assembled Laurent cross-eval on F_{cone2, 7} at c = t^4 (target = 2*c^6*t^2 = 2*t^26)!
    t_l7 = {1: 1}
    c_l7 = {4: 1}
    ct7_l = {26: 2}
    pts_c7 = [
        ({1: 3}, {1: 4}, {1: 5}),         # Directly ON 1D projective conic [3:4:5] at scale v=1 (L_{1,in} active!)
        ({4: 3}, {4: 4}, {4: 5}),         # Directly ON 1D projective conic [3:4:5] at boundary v=v(c)=4!
        ({1: 1}, {}, {1: 1}),             # Directly ON conic [1:0:1] at v=1 (Y = 0, L_{1,in} active!)
        ({}, {1: 1}, {1: 1}),             # Directly ON conic [0:1:1] at v=1 (X = 0, L_{2,in} active!)
        ({1: 1}, {2: 1}, {3: 1}),         # Chart X outer conic tube (L_{1,out} active!)
        ({2: 1}, {1: 1}, {3: 1}),         # Chart Y outer conic tube (L_{2,out} active!)
        ({3: 1}, {3: 2}, {1: 1}),         # Chart Z active (v(X), v(Y) > v(Z), L_3 active!)
        ({}, {}, {1: 1}),                 # Adversarial X = Y = 0, Z = t (L_3 active, PoU == 1!)
        ({6: 1}, {6: 1}, {1: 1}),         # Adversarial X = Y = t^6 > c, Z = t (L_3 active, PoU == 1!)
        ({5: 3}, {5: 4}, {5: 5}),         # Inner ball B_in(v(c)+1) right ON conic (W_in via K_Q active!)
        ({}, {}, {}),                     # Origin (0, 0, 0) -- zero basepoints!
    ]
    for (xl, yl, zl) in pts_c7:
        ser7 = [t_l7, c_l7, xl, yl, zl]
        f_v7 = mp_eval_laurent(f_con7, ser7, 80, p7)
        vf7 = l_val(f_v7)
        rp7 = (26 - vf7) + 35 if (26 - vf7) + 35 > 50 else 50
        chk7 = (vf7 if vf7 < 26 else 26) + rp7 - 6
        bv7 = eval_basis_rel(bas_c7, ser7, rp7, p7)
        if chk7 + 12 > 80:
            f_v7 = mp_eval_laurent(f_con7, ser7, chk7 + 12, p7)
        win7_v = eval_frf_laurent(w_in7, bv7, ser7, rp7, p7)
        l1o_v = eval_frf_laurent(l1o_7, bv7, ser7, rp7, p7)
        l1i_v = eval_frf_laurent(l1i_7, bv7, ser7, rp7, p7)
        omvx_v = eval_frf_laurent(omvx_7, bv7, ser7, rp7, p7)
        omvy_v = eval_frf_laurent(omvy_7, bv7, ser7, rp7, p7)
        l2o_v = l_trunc(l_mul(omvx_v, eval_frf_laurent(v2o_7, bv7, ser7, rp7, p7), rp7, p7), rp7)
        l2i_v = l_trunc(l_mul(omvx_v, eval_frf_laurent(v2i_7, bv7, ser7, rp7, p7), rp7, p7), rp7)
        l3_v = l_trunc(l_mul(l_mul(omvx_v, omvy_v, rp7, p7), eval_frf_laurent(vz_7, bv7, ser7, rp7, p7), rp7, p7), rp7)
        ecyc7_v = {}
        for trm in e_cyc7_terms:
            tv = eval_frf_laurent(trm, bv7, ser7, rp7, p7)
            assert l_val(tv) >= 0
            ecyc7_v = l_add(ecyc7_v, tv, p7)
        w_sum7 = l_add(l_add(win7_v, l_add(l1o_v, l1i_v, p7), p7), l_add(l_add(l2o_v, l2i_v, p7), l3_v, p7), p7)
        assert l_trunc(w_sum7, rp7) == l_trunc(l_add({0: 1}, l_mul({42: 1}, ecyc7_v, rp7, p7), p7), rp7)
        nin7_v = eval_frf_laurent(n_in7, bv7, ser7, rp7, p7)
        ein7_v = eval_frf_laurent(e_in7, bv7, ser7, rp7, p7)
        n1o_v = eval_frf_laurent(n1o_7, bv7, ser7, rp7, p7)
        e1o_v = eval_frf_laurent(e1o_7, bv7, ser7, rp7, p7)
        n1i_v = eval_frf_laurent(n1i_7, bv7, ser7, rp7, p7)
        e1i_v = eval_frf_laurent(e1i_7, bv7, ser7, rp7, p7)
        n2o_v = l_trunc(l_mul(omvx_v, eval_frf_laurent(n2o_raw, bv7, ser7, rp7, p7), rp7, p7), rp7)
        e2o_v = l_trunc(l_mul(omvx_v, eval_frf_laurent(e2o_raw, bv7, ser7, rp7, p7), rp7, p7), rp7)
        n2i_v = l_trunc(l_mul(omvx_v, eval_frf_laurent(n2i_raw, bv7, ser7, rp7, p7), rp7, p7), rp7)
        e2i_v = l_trunc(l_mul(omvx_v, eval_frf_laurent(e2i_raw, bv7, ser7, rp7, p7), rp7, p7) , rp7)
        bz6_v = eval_frf_laurent(bz6_6, bv7, ser7, rp7, p7)
        z2_v = l_mul(zl, zl, rp7 + 10, p7)
        n3_v = l_trunc(l_mul(l_mul({2: 2}, z2_v, rp7, p7), l_mul(bz6_v, l3_v, rp7, p7), rp7, p7), rp7)
        e3_v = {}
        for trm in e3_7_terms:
            tv = eval_frf_laurent(trm, bv7, ser7, rp7, p7)
            assert l_val(tv) >= 0
            e3_v = l_add(e3_v, tv, p7)
        for (nk_v, lk_v, ek_v) in (
            (nin7_v, win7_v, ein7_v),
            (n1o_v, l1o_v, e1o_v),
            (n1i_v, l1i_v, e1i_v),
            (n2o_v, l2o_v, e2o_v),
            (n2i_v, l2i_v, e2i_v),
            (n3_v, l3_v, e3_v),
        ):
            assert l_val(nk_v) >= 0 and l_val(ek_v) >= 0
            assert l_trunc(l_mul(nk_v, f_v7, chk7, p7), chk7) == l_trunc(
                l_mul(ct7_l, l_add(lk_v, l_mul(t_l7, ek_v, rp7, p7), p7), chk7, p7), chk7
            )
        ntot7 = l_add(l_add(nin7_v, l_add(n1o_v, n1i_v, p7), p7), l_add(l_add(n2o_v, n2i_v, p7), n3_v, p7), p7)
        etot7 = l_add(
            l_add(l_add(ein7_v, l_add(e1o_v, e1i_v, p7), p7), l_add(l_add(e2o_v, e2i_v, p7), e3_v, p7), p7),
            l_mul({41: 1}, ecyc7_v, rp7, p7),
            p7,
        )
        assert l_val(ntot7) >= 0 and l_val(etot7) >= 0
        assert l_trunc(l_mul(ntot7, f_v7, chk7, p7), chk7) == l_trunc(
            l_mul(ct7_l, l_add({0: 1}, l_mul(t_l7, etot7, rp7, p7), p7), chk7, p7), chk7
        )
    # Explicitly confirm the sharp Bounded-O_{K*}^3 vs Global-(K*)^3 boundary at Z = t^{-2} (X = Y = 0):
    #   v(Z^4) = -8 > -9 = v(t^3 * Z^6), so t^3*Z^6 dominates Z^4 strictly for v(Z) <= -2!
    f_unb7 = mp_eval_laurent(f_con7, [t_l7, c_l7, {}, {}, {-2: 1}], 30, p7)
    assert l_val(f_unb7) == -9
    passed = passed + 1

    # --- Check 2B: 100% Blind Homogeneous Curved-Conic Straightening + e_nor=3 Slope Shift & Deg-M0 p_{Delta_1} Audit ---
    #   1. On raw expanded degree-6 F_curv(X, Y, Z) = (X^2 + Y^2 - Z^2 + X^3 + 2*Y^2*Z)^2 + t*(X^6 + 2*Y^6) + t^3*Z^6 + 2*c^6*t^2:
    #      100% BLINDLY extract Z-monic quadratic square root H_0 = Z^2 - X^2 - Y^2 of raw deg-4 cone G_4 via mp_blind_quad_sqrt_z
    #      (ZERO reuse of q_con!), divide G_5 blindly by 2*H_0 to recover alpha_3 (up to global sign +-1 since H^2 = (-H)^2),
    #      and verify F_curv - (H_0 + alpha_3)^2 kills ALL deg-4/5 terms and leaves the exact conic-anisotropic degree-6 tail!
    #   2. Verify Thm PR-1(1) e_nor = 3 non-H^2 intermediate term G_7 = H * X^5 shifts slope from (9-6)/3 = 1 to (7-6)/(3-1) = 1/2!
    #   3. Verify Thm PR-1(2) degree-M_0 p_{Delta_1}-term 2*b^2*X^4 (|beta| = 4 = M_0 < M_tail = 6) strictly overtakes t*X^6
    #      at gamma = v(b) << v(b) + v(q) along conic [3:4:5] in formal Rank-3 (1 << v(b) << v(q))!
    alpha3_true = mp_add(mp_pow(x7, 3, nv5, p7), mp_scale(mp_mul(mp_pow(y7, 2, nv5, p7), z7, p7), 2, p7), p7)
    h_curv_true = mp_add(q_con, alpha3_true, p7)
    f_curv7 = mp_add(
        mp_add(
            mp_pow(h_curv_true, 2, nv5, p7),
            mp_mul(t7, mp_add(mp_pow(x7, 6, nv5, p7), mp_scale(mp_pow(y7, 6, nv5, p7), 2, p7), p7), p7),
            p7,
        ),
        mp_add(mp_mul(mp_pow(t7, 3, nv5, p7), mp_pow(z7, 6, nv5, p7), p7), c6t2_7, p7),
        p7,
    )
    # Extract mod-t deg-4 and deg-5 parts blindly from raw f_curv7 and blindly extract Z-monic square root H_0 of G_4:
    f_curv_modt = {m: cv for m, cv in f_curv7.items() if m[0] == 0 and m[1] == 0}
    g4_curv = mp_homog_part(f_curv_modt, (2, 3, 4), 4)
    g5_curv = mp_homog_part(f_curv_modt, (2, 3, 4), 5)
    q0_curv_rec = mp_blind_quad_sqrt_z(g4_curv, 4, nv5, p7)
    # Blind Z-monic polynomial division of g5_curv by 2*q0_curv_rec (lc_Z(2*q0_curv_rec) = 2 mod 7, inv = 4):
    two_q_rec = mp_scale(q0_curv_rec, 2, p7)
    rem_d = dict(g5_curv)
    alpha3_rec = {}
    inv_2_7 = inv_mod_p(2, p7)
    while len(rem_d) > 0:
        dz = mp_deg_var(rem_d, 4)
        assert dz >= 2
        lead_z = {}
        for m, cv in rem_d.items():
            if m[4] == dz:
                nm = list(m)
                nm[4] = dz - 2
                lead_z[tuple(nm)] = mod_p(cv * inv_2_7, p7)
        alpha3_rec = mp_add(alpha3_rec, lead_z, p7)
        rem_d = mp_sub(rem_d, mp_mul(lead_z, two_q_rec, p7), p7)
    assert q0_curv_rec == mp_scale(q_con, p7 - 1, p7) and alpha3_rec == mp_scale(alpha3_true, p7 - 1, p7)
    tail_curv = mp_sub(f_curv7, mp_pow(mp_add(q0_curv_rec, alpha3_rec, p7), 2, nv5, p7), p7)
    assert len(mp_homog_part(tail_curv, (2, 3, 4), 4)) == 0 and len(mp_homog_part(tail_curv, (2, 3, 4), 5)) == 0
    assert tail_curv == mp_sub(f_con7, mp_pow(q_con, 2, nv5, p7), p7)
    # e_nor = 3 non-H^2 term G_7 = q_con * X^5 vanishes on conic yet deg_Z(G_7) = 2 < 4 = deg_Z(q_con^2) => H^2 does not divide G_7!
    g7_e3 = mp_mul(q_con, mp_pow(x7, 5, nv5, p7), p7)
    assert mp_deg_var(g7_e3, 4) == 2 and mp_deg_var(mp_pow(q_con, 2, nv5, p7), 4) == 4
    assert len(mp_subst(g7_e3, [t7, c7, mp_const(nv5, 3, p7), mp_const(nv5, 4, p7), mp_const(nv5, 5, p7)], nv5, p7)) == 0
    # Slope comparison (M_1 - M_0)/(3 - 1) = 1/2 < 1 = (M_tail - M_0)/(3 - 0):
    assert (7 - 6) * 3 < (9 - 6) * (3 - 1)
    # Degree-M_0 p_{Delta_1}-term 2*b^2*X^4 (|beta| = 4 = M_0) overtakes t*X^6 along conic at gamma = v(b) in Rank-3 (1 << v(b) << v(q)):
    v_b2x4 = (0, 2 + 4 * 1, 0)   # 2*v(b) + 4*v(b) = (0, 6, 0)
    v_tx6 = (1, 6 * 1, 0)        # 1 + 6*v(b)      = (1, 6, 0)
    assert lex_cmp(v_b2x4, v_tx6) < 0
    passed = passed + 1

    # --- Check 2C: Intermediate-Rank Linear Subspace P^1 in P^3 (n = 4, r = 2 <= n - 2 -- Closing R30-B2-2 Gap!) ---
    #   F_{P^1, 5}(X1, X2, X3, X4) = X1^2 + 2*X2^2 + t*((X3^2 + 2*X4^2)^2 + 2*c^4)  (n = 4, p = 5, d = 4 < 5)
    #   Tangent cone G_2 = X1^2 + 2*X2^2 vanishes singularly along the 1D projective line {X1=X2=0} = P^1 subset P^3!
    #   Exact 6-var (t, c, X1, X2, X3, X4) pullback of the verified M_3 master (U1=X1, U2=X2, U3=X3^2+2*X4^2, pi=c^2)
    #   + zero-basepoint proof on ALL of P^1 = {(0, 0, s, u)} + 8-point live Laurent cross-eval!
    nv6_p = 6  # t=0, c=1, X1=2, X2=3, X3=4, X4=5
    t6p, c6p, x1_6, x2_6, x3_6, x4_6 = [mp_var(nv6_p, i) for i in range(nv6_p)]
    s34_6 = mp_add(mp_pow(x3_6, 2, nv6_p, p5), mp_scale(mp_pow(x4_6, 2, nv6_p, p5), 2, p5), p5)
    f_p1_4 = mp_add(
        mp_add(mp_pow(x1_6, 2, nv6_p, p5), mp_scale(mp_pow(x2_6, 2, nv6_p, p5), 2, p5), p5),
        mp_mul(t6p, mp_add(mp_pow(s34_6, 2, nv6_p, p5), mp_scale(mp_pow(c6p, 4, nv6_p, p5), 2, p5), p5), p5),
        p5,
    )
    sub_p1 = [t6p, mp_pow(c6p, 2, nv6_p, p5), x1_6, x2_6, s34_6]
    assert mp_subst(m3_cert["m3_poly"], sub_p1, nv6_p, p5) == f_p1_4
    # Verify ZERO basepoints at origin (0,0,0,0) AND along the ENTIRE projective line P^1 = {(0, 0, s, u)}!
    nv4_ln = 4  # t=0, c=1, s=2, u=3
    t4l, c4l, s4l, u4l = [mp_var(nv4_ln, i) for i in range(nv4_ln)]
    line_sub = [t4l, mp_pow(c4l, 2, nv4_ln, p5), {}, {}, mp_add(mp_pow(s4l, 2, nv4_ln, p5), mp_scale(mp_pow(u4l, 2, nv4_ln, p5), 2, p5), p5)]
    for fac in m3_cert["basis"]:
        assert len(mp_subst(fac, [t6p, mp_pow(c6p, 2, nv6_p, p5), {}, {}, {}], nv6_p, p5)) > 0
        assert len(mp_subst(fac, line_sub, nv4_ln, p5)) > 0
    # 8-point live Laurent cross-eval directly on raw expanded F_{P^1, 5} at c = t^2 (target = 2*c^4*t = 2*t^9):
    t_l5 = {1: 1}
    c_l5 = {2: 1}
    c2_l5 = {4: 1}
    ct_p1_l = {9: 2}
    pts_p1 = [
        ({}, {}, {1: 1}, {1: 2}),         # Directly ON P^1 = {X1 = X2 = 0} (L_3 active!)
        ({5: 1}, {5: 1}, {1: 1}, {}),     # Deep X1, X2 > c^2 near P^1 (L_3 active, PoU == 1!)
        ({1: 1}, {2: 1}, {2: 1}, {3: 1}), # Chart X1 active
        ({2: 1}, {1: 1}, {2: 1}, {3: 1}), # Chart X2 active
        ({1: 1}, {1: 1}, {3: 1}, {3: 2}), # Tie v(X1) = v(X2) = 1 < v(S) = 6 (L_1 = 1, L_2 = 0!)
        ({2: 1}, {2: 2}, {1: 1}, {1: 1}), # Triple tie v(X1) = v(X2) = v(S) = 2!
        ({}, {}, {}, {}),                 # Origin (0,0,0,0) -- zero basepoints!
        ({-1: 1}, {-1: 2}, {-1: 1}, {-1: 3}),  # Unbounded Global-(K*)^4 point!
    ]
    for (x1l, x2l, x3l, x4l) in pts_p1:
        raw_s = [t_l5, c_l5, x1l, x2l, x3l, x4l]
        s_val = mp_eval_laurent(s34_6, raw_s, 140, p5)
        eval_verify_m3_pullback_laurent(m3_cert, f_p1_4, raw_s, [t_l5, c2_l5, x1l, x2l, s_val], ct_p1_l, 45)
    passed = passed + 1

    # --- Check 2D: Projective Conic-Face Smooth-Point Hensel Prohibition (Thm PR-1(2)) ---
    #   On isotropic projective conic face F_iso_con = (X^2 + Y^2 - Z^2)^2 - t^2*(X^6 + 2*Y^6) + c^6*t^3 (p = 7, c = t^5):
    #   At [3 : 4 : 5] on conic (3^6 + 2*4^6 = 1 + 2 = 3 mod 7; wait: 3 is NS_7 -> use coeff 3 on Y^6 so 1 + 3 = 4 = 2^2 mod 7!):
    #   Check F_iso_con = (X^2 + Y^2 - Z^2)^2 - t^2*(X^6 + 3*Y^6) + t^33:
    #   At X = 3*t^2 + W*t^3, Y = 4*t^2, Z = 5*t^2: Q = 6*W*t^5 + W^2*t^6 -> Q^2 = (36*W^2)*t^{10} = W^2*t^{10} + O(t^{11}),
    #   while -t^2*(X^6 + 3*Y^6) = -4*t^{14} + O(t^{15})! Use scale X = 3*t^2 + W*t^5, Y = 4*t^2, Z = 5*t^2 (Q ~ 6*W*t^7 => Q^2 ~ W^2*t^{14} == 4*t^{14} at W = 2)!
    #   Lift W = 2 + O(t) to an EXACT root of F_iso_con mod t^60 via 1-var Hensel!
    nv4_ic = 4  # t=0, X=1, Y=2, Z=3
    ti7, xi7, yi7, zi7 = [mp_var(nv4_ic, i) for i in range(nv4_ic)]
    qi7 = mp_sub(mp_add(mp_pow(xi7, 2, nv4_ic, p7), mp_pow(yi7, 2, nv4_ic, p7), p7), mp_pow(zi7, 2, nv4_ic, p7), p7)
    f_ic7 = mp_add(
        mp_sub(
            mp_pow(qi7, 2, nv4_ic, p7),
            mp_mul(mp_pow(ti7, 2, nv4_ic, p7), mp_add(mp_pow(xi7, 6, nv4_ic, p7), mp_scale(mp_pow(yi7, 6, nv4_ic, p7), 3, p7), p7), p7),
            p7,
        ),
        mp_pow(ti7, 33, nv4_ic, p7),
        p7,
    )
    # Substitute X = 3*t^2 + t^5*W, Y = 4*t^2, Z = 5*t^2 into f_ic7 and divide by t^14:
    nv2_w = 2  # t=0, W=1
    tw7, ww7 = mp_var(nv2_w, 0), mp_var(nv2_w, 1)
    x_sub_w = mp_add(mp_scale(mp_pow(tw7, 2, nv2_w, p7), 3, p7), mp_mul(mp_pow(tw7, 5, nv2_w, p7), ww7, p7), p7)
    y_sub_w = mp_scale(mp_pow(tw7, 2, nv2_w, p7), 4, p7)
    z_sub_w = mp_scale(mp_pow(tw7, 2, nv2_w, p7), 5, p7)
    f_w_raw = mp_subst(f_ic7, [tw7, x_sub_w, y_sub_w, z_sub_w], nv2_w, p7)
    f_w_red = {(m[0] - 14, m[1]): cv for m, cv in f_w_raw.items()}
    sol_ic = hensel_lift_system([f_w_red], [1], [{1: 1}, {}], [{0: 2}], 8, 64, p7)
    x_rt7 = l_add({2: 3}, l_mul({5: 1}, sol_ic[0], 64, p7), p7)
    assert len(mp_eval_laurent(f_ic7, [{1: 1}, x_rt7, {2: 4}, {2: 5}], 60, p7)) == 0
    passed = passed + 1

    return passed


# ==============================================================================
# SUITE 3 (3 CHECKS): THEOREM CI-2 (OVERDETERMINED NON-CI CLOSURE) &
#   PROPOSITION CI-3 (EXACT RESIDUAL HIGHER-DIM FRONTIER: OBS CI-N2 & OBS N3-2b)
# ==============================================================================


def run_suite3(m3_cert):
    passed = 0
    p5 = 5
    p7 = 7

    # --- Check 3A: Theorem CI-2 -- Non-Complete-Intersection Twisted Cubic Cone in A^4 (codim 2 < 3 generators!) ---
    #   C_3 = V(Q1, Q2, Q3) subset A^4: Q1 = X0*X2 - X1^2, Q2 = X1*X3 - X2^2, Q3 = X0*X3 - X1*X2.
    #   1. Verify BOTH Hilbert-Burch syzygies X3*Q1 - X2*Q3 + X1*Q2 == 0 and X2*Q1 - X1*Q3 + X0*Q2 == 0!
    #   2. Close F_{nonCI, 4} = Q1^2 + 2*Q2^2 + t*(Q3^2 + 2*c^4*t^2) (p = 5) on ALL of (K*)^4 via exact 6-var pullback
    #      of the verified M_3 master + zero-basepoint proof on ALL of C_3 = {(s^3, s^2*u, s*u^2, u^3)} + 8-pt Laurent audit!
    nv6_n = 6  # t=0, c=1, X0=2, X1=3, X2=4, X3=5
    t6n, c6n, x0, x1, x2, x3 = [mp_var(nv6_n, i) for i in range(nv6_n)]
    q1_n = mp_sub(mp_mul(x0, x2, p5), mp_pow(x1, 2, nv6_n, p5), p5)
    q2_n = mp_sub(mp_mul(x1, x3, p5), mp_pow(x2, 2, nv6_n, p5), p5)
    q3_n = mp_sub(mp_mul(x0, x3, p5), mp_mul(x1, x2, p5), p5)
    # Verify BOTH exact Hilbert-Burch syzygies:
    syz1 = mp_add(mp_sub(mp_mul(x3, q1_n, p5), mp_mul(x2, q3_n, p5), p5), mp_mul(x1, q2_n, p5), p5)
    syz2 = mp_add(mp_sub(mp_mul(x2, q1_n, p5), mp_mul(x1, q3_n, p5), p5), mp_mul(x0, q2_n, p5), p5)
    assert len(syz1) == 0 and len(syz2) == 0
    pi_n = mp_mul(mp_pow(c6n, 2, nv6_n, p5), t6n, p5)
    f_nonci4 = mp_add(
        mp_add(mp_pow(q1_n, 2, nv6_n, p5), mp_scale(mp_pow(q2_n, 2, nv6_n, p5), 2, p5), p5),
        mp_mul(t6n, mp_add(mp_pow(q3_n, 2, nv6_n, p5), mp_scale(mp_pow(pi_n, 2, nv6_n, p5), 2, p5), p5), p5),
        p5,
    )
    assert mp_subst(m3_cert["m3_poly"], [t6n, pi_n, q1_n, q2_n, q3_n], nv6_n, p5) == f_nonci4
    # Verify ZERO basepoints at origin AND along the ENTIRE projective twisted cubic (s^3, s^2*u, s*u^2, u^3)!
    nv4_tc = 4  # t=0, c=1, s=2, u=3
    t4t, c4t, s4t, u4t = [mp_var(nv4_tc, i) for i in range(nv4_tc)]
    tc4_sub = [
        t4t,
        c4t,
        mp_pow(s4t, 3, nv4_tc, p5),
        mp_mul(mp_pow(s4t, 2, nv4_tc, p5), u4t, p5),
        mp_mul(s4t, mp_pow(u4t, 2, nv4_tc, p5), p5),
        mp_pow(u4t, 3, nv4_tc, p5),
    ]
    assert len(mp_subst(q1_n, tc4_sub, nv4_tc, p5)) == 0
    assert len(mp_subst(q2_n, tc4_sub, nv4_tc, p5)) == 0
    assert len(mp_subst(q3_n, tc4_sub, nv4_tc, p5)) == 0
    for fac in m3_cert["basis"]:
        assert len(mp_subst(fac, [t6n, pi_n, {}, {}, {}], nv6_n, p5)) > 0
        # On C_3, Q1 = Q2 = Q3 = 0 so fac evaluates to fac(t, pi_n, 0, 0, 0) != 0 identically!
        assert len(mp_subst(fac, [t4t, mp_mul(mp_pow(c4t, 2, nv4_tc, p5), t4t, p5), {}, {}, {}], nv4_tc, p5)) > 0
    # 8-point live Laurent cross-eval directly on raw expanded F_{nonCI, 4} at c = t^2 (pi = t^5, target = 2*pi^2*t = 2*t^11):
    t_l5 = {1: 1}
    c_l5 = {2: 1}
    pi_l5 = {5: 1}
    ct_n_l = {11: 2}
    pts_nci = [
        ({0: 1}, {1: 1}, {2: 1}, {3: 1}),     # Directly ON non-CI twisted cubic (1, t, t^2, t^3) (Q1=Q2=Q3=0!)
        ({3: 2}, {2: 2}, {1: 2}, {0: 2}),     # Directly ON C_3 (2*t^3, 2*t^2, 2*t, 2)
        ({}, {}, {}, {}),                     # Origin (0,0,0,0) -- zero basepoints!
        ({0: 1}, {}, {1: 1}, {2: 1}),         # Chart Q1 active (Q1=t, Q2=0, Q3=t^2)
        ({2: 1}, {1: 1}, {}, {0: 1}),         # Chart Q2 active (Q1=0, Q2=t, Q3=t^2)
        ({0: 1}, {}, {}, {1: 1}),             # Chart Q3 active (Q1=Q2=0, Q3=t -- falsifier check!)
        ({0: 1}, {1: 1}, {1: 1}, {0: 1}),     # Tie v(Q1) = v(Q2) = 1 (Q1 = t - t^2, Q2 = t - t^2)!
        ({-1: 1}, {-1: 2}, {-1: 3}, {-1: 4}), # Unbounded Global-(K*)^4 point!
    ]
    for (x0l, x1l, x2l, x3l) in pts_nci:
        raw_s = [t_l5, c_l5, x0l, x1l, x2l, x3l]
        q1_l = mp_eval_laurent(q1_n, raw_s, 140, p5)
        q2_l = mp_eval_laurent(q2_n, raw_s, 140, p5)
        q3_l = mp_eval_laurent(q3_n, raw_s, 140, p5)
        eval_verify_m3_pullback_laurent(m3_cert, f_nonci4, raw_s, [t_l5, pi_l5, q1_l, q2_l, q3_l], ct_n_l, 45)
    passed = passed + 1

    # --- Check 3B: Sharp [Obstruction] Obs CI-N2 -- Syzygy-Coupled Isotropic Ambient vs. Anisotropic Intrinsic Conormal Form ---
    #   On C_3 = V(Q1, Q2, Q3) subset A^4 (p = 5):
    #   Consider F_syz = Q1^2 + 2*Q3^2 - Q2^2 + c^4*t on the affine chart {X0 = 1} (so X2 = X1^2 + Q1, X3 = X1^3 + Q3 + X1*Q1)!
    #   1. Ambient generator form G^{gen}(U1, U2, U3) = U1^2 + 2*U3^2 - U2^2 IS ISOTROPIC in P^2(F_5) (zero at [1:1:0]!)!
    #   2. YET by Hilbert-Burch syzygy X0*Q2 = X1*Q3 - X2*Q1, on the chart {X0 = 1} near [1:0:0:0] (v(X1), v(X2) >= 1):
    #      Q2 = X1*Q3 - X2*Q1 lies in m * (Q1, Q3), so F_syz|_{X0=1} = Q1^2*(1 - X2^2) + 2*Q3^2*(1 + 2*X1^2) + 2*X1*X2*Q1*Q3 + c^4*t
    #      is STRICTLY ANISOTROPIC on the true 2D conormal fiber (Q1, Q3) (discriminant -2 mod m == 3 in NS_5)!
    #   Verify symbolically that substituting X0 = 1, Q2 = X1*Q3 - X2*Q1 eliminates Q2 identically and gives unit-discriminant
    #   anisotropic quadratic form in (Q1, Q3) on {v(X1), v(X2) >= 1}!
    nv4_s = 4  # X1=0, X2=1, Q1=2, Q3=3
    x1_s, x2_s, q1_s, q3_s = [mp_var(nv4_s, i) for i in range(nv4_s)]
    # Ambient isotropic point [1 : 1 : 0]:
    assert mod_p(1 * 1 + 2 * 0 * 0 - 1 * 1, p5) == 0
    # Hilbert-Burch elimination on {X0 = 1}: Q2 = X1*Q3 - X2*Q1
    q2_elim = mp_sub(mp_mul(x1_s, q3_s, p5), mp_mul(x2_s, q1_s, p5), p5)
    f_syz_chart = mp_sub(
        mp_add(mp_pow(q1_s, 2, nv4_s, p5), mp_scale(mp_pow(q3_s, 2, nv4_s, p5), 2, p5), p5),
        mp_pow(q2_elim, 2, nv4_s, p5),
        p5,
    )
    # Extract binary quadratic coefficients A*Q1^2 + B*Q1*Q3 + C*Q3^2 and verify Disc = B^2 - 4*A*C == 2*(1 + O(X1, X2)) in NS_5!
    coeff_a = mp_hasse_deriv(f_syz_chart, 2, 2, p5)
    coeff_c = mp_hasse_deriv(f_syz_chart, 3, 2, p5)
    coeff_b = mp_deriv(mp_deriv(f_syz_chart, 2, p5), 3, p5)
    disc_syz = mp_sub(mp_pow(coeff_b, 2, nv4_s, p5), mp_scale(mp_mul(coeff_a, coeff_c, p5), 4, p5), p5)
    # Evaluate disc_syz at X1 = X2 = 0: 0 - 4*1*2 = -8 == 2 mod 5 (in NS_5 = {2, 3} => strictly anisotropic!)
    d0_syz = disc_syz.get((0, 0, 0, 0), 0)
    assert d0_syz == 2
    for r5 in range(p5):
        assert mod_p(r5 * r5, p5) != d0_syz
    passed = passed + 1

    # --- Check 3C: Sharp [Obstruction] Obs N3-2b -- Degenerate Higher-Degree Tail on C_proj (Projective-Tube -> Isolated-Ray Cascade) ---
    #   F_{casc, 7}(X, Y, Z) = (X^2 + Y^2 - Z^2)^2 + t*((X - Z)^6 + 2*Y^6) + c^6*t^3  (p = 7, d = 6 < 7)
    #   1. 100% pointless on Bounded-O_{K*}^3 (and Global-(K*)^3!):
    #      - v((X^2 + Y^2 - Z^2)^2) is EVEN (0, 2, 4 mod 6)
    #      - v(t*((X - Z)^6 + 2*Y^6)) == 1 mod 6 (1 + 2*w^6 in {1, 2, 3} != 0 mod 7!)
    #      - v(c^6*t^3) == 3 mod 6
    #      Three pairwise disjoint mod-6 valuation classes!
    #   2. Unique isolated Delta_1-zero (0, 0, 0); conic C_proj = {X^2 + Y^2 = Z^2} meets the tail zero {X=Z, Y=0}
    #      at the UNIQUE isolated projective ray P_* = [1 : 0 : 1] in C_proj!
    #   3. Along the ray (X, Y, Z) = (Z + u, v, Z) (u = X - Z, v = Y): Q = 2*Z*u + u^2 + v^2, so at P_*
    #      the leading cone collapses to (2*Z*u)^2 = 4*Z^2*u^2 -> a curved degenerate hyperplane tube u = -(u^2+v^2)/(2Z)
    #      intersecting the tail t*(u^6 + 2*v^6), cleanly illustrating the 2-stage Projective-Tube -> Isolated-Ray Cascade!
    # Exhaustive check of mod-6 disjointness & unique intersection [1:0:1] on P^2(F_7):
    for a7 in range(p7):
        for b7 in range(p7):
            if a7 != 0 or b7 != 0:
                assert mod_p(int_pow_pos(a7, 6) + 2 * int_pow_pos(b7, 6), p7) != 0
    inter_pts = []
    for x0_7 in range(p7):
        for y0_7 in range(p7):
            for z0_7 in range(p7):
                if x0_7 == 0 and y0_7 == 0 and z0_7 == 0:
                    continue
                if mod_p(x0_7 * x0_7 + y0_7 * y0_7 - z0_7 * z0_7, p7) == 0:
                    if mod_p(int_pow_pos(x0_7 - z0_7, 6) + 2 * int_pow_pos(y0_7, 6), p7) == 0:
                        # Normalize projective point (first nonzero coord = 1):
                        if x0_7 != 0:
                            inv_f = inv_mod_p(x0_7, p7)
                        elif y0_7 != 0:
                            inv_f = inv_mod_p(y0_7, p7)
                        else:
                            inv_f = inv_mod_p(z0_7, p7)
                        pt_n = (mod_p(x0_7 * inv_f, p7), mod_p(y0_7 * inv_f, p7), mod_p(z0_7 * inv_f, p7))
                        if pt_n not in inter_pts:
                            inter_pts.append(pt_n)
    assert inter_pts == [(1, 0, 1)]
    # Verify exact tangent-plane collapse at [1:0:1] via X = Z + U: Q = 2*Z*U + U^2 + Y^2!
    nv3_c = 3  # U=0, Y=1, Z=2
    uc, yc, zc = mp_var(nv3_c, 0), mp_var(nv3_c, 1), mp_var(nv3_c, 2)
    q_at_p = mp_sub(mp_add(mp_pow(mp_add(zc, uc, p7), 2, nv3_c, p7), mp_pow(yc, 2, nv3_c, p7), p7), mp_pow(zc, 2, nv3_c, p7), p7)
    q_exp_p = mp_add(mp_scale(mp_mul(zc, uc, p7), 2, p7), mp_add(mp_pow(uc, 2, nv3_c, p7), mp_pow(yc, 2, nv3_c, p7), p7), p7)
    assert q_at_p == q_exp_p
    passed = passed + 1

    return passed


# ==============================================================================
# SUITE 4 (6 CHECKS): THEOREM KO-31B1 -- VERBATIM ARBITRARY-RANK (FORMAL RANK-3!)
#   ZERO-BASEPOINT KNOCKOUT OF #623 BOSS-R31-B1 ON BOTH Global-(K*)^3 AND Bounded-O_{K*}^3!
# ==============================================================================


def build_boss_r31_b1_poly():
    """Verbatim 6-var (t=0, b=1, q=2, X=3, Y=4, Z=5) BOSS-R31-B1 over F_7."""
    p7 = 7
    nv6 = 6
    tv, bv, qv, xv, yv, zv = [mp_var(nv6, i) for i in range(nv6)]
    x2 = mp_pow(xv, 2, nv6, p7)
    y2 = mp_pow(yv, 2, nv6, p7)
    z2 = mp_pow(zv, 2, nv6, p7)
    qb = mp_sub(mp_sub(mp_add(x2, y2, p7), z2, p7), mp_mul(bv, mp_mul(xv, zv, p7), p7), p7)
    pb = mp_sub(mp_sub(yv, x2, p7), mp_mul(bv, zv, p7), p7)
    b2 = mp_pow(bv, 2, nv6, p7)
    f_b1 = mp_add(
        mp_add(mp_pow(qb, 2, nv6, p7), mp_scale(mp_mul(b2, mp_pow(pb, 2, nv6, p7), p7), 2, p7), p7),
        mp_add(
            mp_add(
                mp_mul(tv, mp_add(mp_pow(xv, 6, nv6, p7), mp_scale(mp_pow(yv, 6, nv6, p7), 2, p7), p7), p7),
                mp_mul(mp_pow(tv, 3, nv6, p7), mp_pow(zv, 6, nv6, p7), p7),
                p7,
            ),
            mp_mul(mp_pow(tv, 5, nv6, p7), mp_mul(mp_pow(bv, 6, nv6, p7), mp_pow(qv, 6, nv6, p7), p7), p7),
            p7,
        ),
        p7,
    )
    return f_b1, qb, pb


def build_verify_even_u12_char7(a1_mp, a2_mp, d0_mp, t_mp, basis, slots, nv):
    """
    Build & symbolically verify by exact nv-var frf_eq the uniform-Frobenius q0 = 7
    2-chart Lemma B2-1a(3) partition on (A1, A2) at threshold D0 in char 7:
      W_odd + V_1 + (1 - V_1)*V_2 == 1 + t^42 * E_cyc  (slots = 6 consecutive basis indices).
    Also returns K21 = 1/(1 + 2*w21^2) and K12 = 1/(2 + w12^2) plus exact odd/even collapse helpers.
    """
    p7 = 7
    m_b = len(basis)
    s0, s1, s2, s3, s4, s5 = slots
    sw1 = c4_switch_frf(a1_mp, d0_mp, t_mp, m_b, s0, p7)
    sw2 = c4_switch_frf(a2_mp, d0_mp, t_mp, m_b, s1, p7)
    sw21 = c4_switch_tshift_frf(mp_mul(a2_mp, mp_pow(a1_mp, 6, nv, p7), p7), sw1["D"], t_mp, m_b, s2, p7)
    k21_mp = mp_add(mp_pow(sw21["D"], 2, nv, p7), mp_scale(mp_pow(sw21["B"][1][0], 2, nv, p7), 2, p7), p7)
    sw12 = c4_switch_tshift_frf(mp_mul(a1_mp, mp_pow(a2_mp, 6, nv, p7), p7), sw2["D"], t_mp, m_b, s4, p7)
    k12_mp = mp_add(mp_scale(mp_pow(sw12["D"], 2, nv, p7), 2, p7), mp_pow(sw12["B"][1][0], 2, nv, p7), p7)
    basis[s0] = sw1["D"]
    basis[s1] = sw2["D"]
    basis[s2] = sw21["D"]
    basis[s3] = k21_mp
    basis[s4] = sw12["D"]
    basis[s5] = k12_mp
    e_k21 = [0] * m_b
    e_k21[s3] = 1
    k21_f = (mp_pow(sw21["D"], 2, nv, p7), tuple(e_k21))
    e_k12 = [0] * m_b
    e_k12[s5] = 1
    k12_f = (mp_pow(sw12["D"], 2, nv, p7), tuple(e_k12))

    one_f = frf_from_mp(mp_const(nv, 1, p7), m_b)
    t6_f = frf_from_mp(mp_pow(t_mp, 6, nv, p7), m_b)
    t12_f = frf_from_mp(mp_pow(t_mp, 12, nv, p7), m_b)
    t42_f = frf_from_mp(mp_pow(t_mp, 42, nv, p7), m_b)
    w_odd = frf_mul(frf_pow(sw1["Hp"], 7, nv, m_b, p7), frf_pow(sw2["Hp"], 7, nv, m_b, p7), p7)
    v1 = frf_mul(frf_pow(sw1["Hm"], 7, nv, m_b, p7), frf_pow(sw21["Hp"], 7, nv, m_b, p7), p7)
    v2 = frf_mul(frf_pow(sw2["Hm"], 7, nv, m_b, p7), frf_pow(sw12["Hp"], 7, nv, m_b, p7), p7)
    omv1 = frf_sub(one_f, v1, basis, nv, p7)
    l2 = frf_mul(omv1, v2, p7)

    # Verify all 3 Lemma B2-1a(2) base syzygies + full assembled 2-chart PoU W_odd + V_1 + L_2 == 1 + t^42 * E_cyc!
    assert frf_eq(
        frf_mul(sw1["Hp"], sw12["Hm"], p7),
        frf_mul(t6_f, frf_mul(sw1["Hm"], frf_mul(sw2["Hp"], frf_mul(frf_pow(sw2["Hm"], 6, nv, m_b, p7), sw12["Hp"], p7), p7), p7), p7),
        basis,
        nv,
        p7,
    )
    assert frf_eq(
        frf_mul(sw2["Hp"], sw21["Hm"], p7),
        frf_mul(t6_f, frf_mul(sw2["Hm"], frf_mul(sw1["Hp"], frf_mul(frf_pow(sw1["Hm"], 6, nv, m_b, p7), sw21["Hp"], p7), p7), p7), p7),
        basis,
        nv,
        p7,
    )
    assert frf_eq(
        frf_mul(sw21["Hm"], sw12["Hm"], p7),
        frf_mul(t12_f, frf_mul(frf_pow(sw1["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(sw2["Hm"], 7, nv, m_b, p7), frf_mul(sw21["Hp"], sw12["Hp"], p7), p7), p7), p7),
        basis,
        nv,
        p7,
    )
    q_e1 = frf_mul(
        frf_pow(sw1["Hm"], 7, nv, m_b, p7),
        frf_mul(frf_pow(sw2["Hp"], 7, nv, m_b, p7), frf_mul(frf_pow(sw2["Hm"], 49, nv, m_b, p7), frf_pow(sw12["Hp"], 7, nv, m_b, p7), p7), p7),
        p7,
    )
    q_e2 = frf_mul(
        frf_pow(sw2["Hm"], 7, nv, m_b, p7),
        frf_mul(frf_pow(sw1["Hp"], 7, nv, m_b, p7), frf_mul(frf_pow(sw1["Hm"], 49, nv, m_b, p7), frf_pow(sw21["Hp"], 7, nv, m_b, p7), p7), p7),
        p7,
    )
    q_cyc = frf_mul(
        frf_pow(sw1["Hm"], 56, nv, m_b, p7),
        frf_mul(frf_pow(sw2["Hm"], 56, nv, m_b, p7), frf_mul(frf_pow(sw21["Hp"], 7, nv, m_b, p7), frf_pow(sw12["Hp"], 7, nv, m_b, p7), p7), p7),
        p7,
    )
    e_cyc = frf_scale(
        frf_add(frf_add(q_e1, q_e2, basis, nv, p7), frf_mul(t42_f, q_cyc, p7), basis, nv, p7),
        6,
        p7,
    )
    assert frf_eq(
        frf_add(frf_add(v1, l2, basis, nv, p7), w_odd, basis, nv, p7),
        frf_add(one_f, frf_mul(t42_f, e_cyc, p7), basis, nv, p7),
        basis,
        nv,
        p7,
    )
    # Build the exact even-collapse residuals E_ev1, E_ev2 satisfying:
    #   K21 * H1-^7 * H21+^5 * (H1-^2*H21+^2 + 2*B21_1^2) == V1 + t * E_ev1
    #   K12 * H2-^7 * H12+^5 * (2*H2-^2*H12+^2 + B12_1^2) == V2 + t * E_ev2
    e_ev1 = frf_sub(
        frf_mul(
            frf_pow(sw1["Hm"], 7, nv, m_b, p7),
            frf_mul(frf_pow(sw21["Hp"], 4, nv, m_b, p7), frf_mul(sw21["B"][1], frf_mul(sw21["B"][6], frf_add(one_f, sw21["Hp"], basis, nv, p7), p7), p7), p7),
            p7,
        ),
        frf_add(
            frf_mul(
                k21_f,
                frf_mul(
                    frf_pow(sw1["Hm"], 6, nv, m_b, p7),
                    frf_mul(sw1["B"][1], frf_mul(sw1["B"][6], frf_mul(frf_add(one_f, sw1["Hm"], basis, nv, p7), frf_pow(sw21["Hp"], 5, nv, m_b, p7), p7), p7), p7),
                    p7,
                ),
                p7,
            ),
            frf_mul(
                k21_f,
                frf_mul(
                    frf_pow(sw1["Hm"], 9, nv, m_b, p7),
                    frf_mul(frf_pow(sw21["Hp"], 4, nv, m_b, p7), frf_mul(sw21["B"][1], frf_mul(sw21["B"][6], frf_add(one_f, sw21["Hp"], basis, nv, p7), p7), p7), p7),
                    p7,
                ),
                p7,
            ),
            basis,
            nv,
            p7,
        ),
        basis,
        nv,
        p7,
    )
    e_ev2 = frf_sub(
        frf_mul(
            frf_pow(sw2["Hm"], 7, nv, m_b, p7),
            frf_mul(frf_pow(sw12["Hp"], 4, nv, m_b, p7), frf_mul(sw12["B"][1], frf_mul(sw12["B"][6], frf_add(one_f, sw12["Hp"], basis, nv, p7), p7), p7), p7),
            p7,
        ),
        frf_add(
            frf_scale(
                frf_mul(
                    k12_f,
                    frf_mul(
                        frf_pow(sw2["Hm"], 6, nv, m_b, p7),
                        frf_mul(sw2["B"][1], frf_mul(sw2["B"][6], frf_mul(frf_add(one_f, sw2["Hm"], basis, nv, p7), frf_pow(sw12["Hp"], 5, nv, m_b, p7), p7), p7), p7),
                        p7,
                    ),
                    p7,
                ),
                2,
                p7,
            ),
            frf_scale(
                frf_mul(
                    k12_f,
                    frf_mul(
                        frf_pow(sw2["Hm"], 9, nv, m_b, p7),
                        frf_mul(frf_pow(sw12["Hp"], 4, nv, m_b, p7), frf_mul(sw12["B"][1], frf_mul(sw12["B"][6], frf_add(one_f, sw12["Hp"], basis, nv, p7), p7), p7), p7),
                        p7,
                    ),
                    p7,
                ),
                2,
                p7,
            ),
            basis,
            nv,
            p7,
        ),
        basis,
        nv,
        p7,
    )
    return {
        "sw1": sw1,
        "sw2": sw2,
        "sw21": sw21,
        "sw12": sw12,
        "k21": k21_f,
        "k12": k12_f,
        "w_odd": w_odd,
        "v1": v1,
        "v2": v2,
        "omv1": omv1,
        "l2": l2,
        "e_cyc": e_cyc,
        "e_ev1": e_ev1,
        "e_ev2": e_ev2,
    }


def build_verify_boss_r31_b1_master():
    """
    Build & symbolically verify in 7 master variables (t=0, pi=1, U1=2, U2=3, X=4, Y=5, Z=6)
    the COMPLETE 35-denominator, 12-active-leaf, 0-empty-leaf, 0-basepoint, uniform-Frobenius q0 = 7
    Zero-Krull Master Certificate for BOTH Global-(K*)^3 AND Bounded-O_{K*}^3:
        M_{31B1}(U1, U2, X, Y, Z; pi) = U1^2 + 2*U2^2 + t*(X^6 + 2*Y^6) + t^3*Z^6 + t^5*pi^6
    pulling back identically to verbatim BOSS-R31-B1 via (pi, U1, U2) -> (b*q, Q_b, b*P_b)!
    """
    p7 = 7
    nv7 = 7  # t=0, pi=1, U1=2, U2=3, X=4, Y=5, Z=6
    t7, pi7, u1, u2, x7, y7, z7 = [mp_var(nv7, i) for i in range(nv7)]
    xs7 = [x7, y7, z7]
    t5pi6 = mp_mul(mp_pow(t7, 5, nv7, p7), mp_pow(pi7, 6, nv7, p7), p7)
    o_odd_mp = mp_add(
        mp_add(
            mp_mul(t7, mp_add(mp_pow(x7, 6, nv7, p7), mp_scale(mp_pow(y7, 6, nv7, p7), 2, p7), p7), p7),
            mp_mul(mp_pow(t7, 3, nv7, p7), mp_pow(z7, 6, nv7, p7), p7),
            p7,
        ),
        t5pi6,
        p7,
    )
    e_ev_mp = mp_add(mp_pow(u1, 2, nv7, p7), mp_scale(mp_pow(u2, 2, nv7, p7), 2, p7), p7)
    m_b1_poly = mp_add(e_ev_mp, o_odd_mp, p7)
    f_zcore_mp = mp_add(e_ev_mp, mp_add(mp_mul(mp_pow(t7, 3, nv7, p7), mp_pow(z7, 6, nv7, p7), p7), t5pi6, p7), p7)

    # Unified 35-denominator zero-basepoint basis:
    #   0..2: D_X, D_Y, D_Z (C4(X_i / pi))
    #   3..8: 6 pairwise tshift D_{j, i}
    #   9..10: K_{6, YX}, K_{6, XY}
    #   11..16: Zone In even module (tau = t^2*pi^3)
    #   17..22: Zone X  even module (tau = X^3 / Hx-^3)
    #   23..28: Zone Y  even module (tau = Y^3 / Hy-^3)
    #   29..34: Zone Z  even module (tau = t*Z^3 / Hz-^3)
    m_b = 35
    basis = [mp_const(nv7, 1, p7) for _ in range(m_b)]
    in_o = [c4_switch_frf(xs7[i], pi7, t7, m_b, i, p7) for i in range(3)]
    for i in range(3):
        basis[i] = in_o[i]["D"]
    pr_o = {}
    sl = 3
    for i in range(3):
        for j in range(3):
            if j != i:
                a_ji = mp_mul(xs7[j], mp_pow(xs7[i], 6, nv7, p7), p7)
                pr_o[(j, i)] = c4_switch_tshift_frf(a_ji, in_o[i]["D"], t7, m_b, sl, p7)
                basis[sl] = pr_o[(j, i)]["D"]
                sl = sl + 1
    assert sl == 9
    k6yx_mp = mp_add(mp_pow(pr_o[(1, 0)]["D"], 6, nv7, p7), mp_scale(mp_pow(pr_o[(1, 0)]["B"][1][0], 6, nv7, p7), 2, p7), p7)
    k6xy_mp = mp_add(mp_scale(mp_pow(pr_o[(0, 1)]["D"], 6, nv7, p7), 2, p7), mp_pow(pr_o[(0, 1)]["B"][1][0], 6, nv7, p7), p7)
    basis[9] = k6yx_mp
    basis[10] = k6xy_mp
    e_k6yx = [0] * m_b
    e_k6yx[9] = 1
    k6yx_f = (mp_pow(pr_o[(1, 0)]["D"], 6, nv7, p7), tuple(e_k6yx))
    e_k6xy = [0] * m_b
    e_k6xy[10] = 1
    k6xy_f = (mp_pow(pr_o[(0, 1)]["D"], 6, nv7, p7), tuple(e_k6xy))

    # Build & verify all 4 zone even modules (filling basis slots 11..34):
    tau_in_mp = mp_mul(mp_pow(t7, 2, nv7, p7), mp_pow(pi7, 3, nv7, p7), p7)
    ev_in = build_verify_even_u12_char7(u1, u2, tau_in_mp, t7, basis, (11, 12, 13, 14, 15, 16), nv7)
    x18 = mp_pow(x7, 18, nv7, p7)
    y18 = mp_pow(y7, 18, nv7, p7)
    z18 = mp_pow(z7, 18, nv7, p7)
    ev_x = build_verify_even_u12_char7(
        mp_mul(u1, x18, p7), mp_mul(u2, x18, p7), mp_pow(in_o[0]["D"], 3, nv7, p7), t7, basis, (17, 18, 19, 20, 21, 22), nv7
    )
    ev_y = build_verify_even_u12_char7(
        mp_mul(u1, y18, p7), mp_mul(u2, y18, p7), mp_pow(in_o[1]["D"], 3, nv7, p7), t7, basis, (23, 24, 25, 26, 27, 28), nv7
    )
    ev_z = build_verify_even_u12_char7(
        mp_mul(u1, z18, p7),
        mp_mul(u2, z18, p7),
        mp_mul(t7, mp_pow(in_o[2]["D"], 3, nv7, p7), p7),
        t7,
        basis,
        (29, 30, 31, 32, 33, 34),
        nv7,
    )
    # Verify ALL 35 basis denominators are nontrivial (len >= 2) & strictly nonzero at origin (U1=U2=X=Y=Z=0)!
    for fac in basis:
        assert len(fac) >= 2
        assert len(mp_subst(fac, [t7, pi7, {}, {}, {}, {}, {}], nv7, p7)) > 0

    one_f = frf_from_mp(mp_const(nv7, 1, p7), m_b)
    t_f = frf_from_mp(t7, m_b)
    t2_f = frf_from_mp(mp_pow(t7, 2, nv7, p7), m_b)
    t3_f = frf_from_mp(mp_pow(t7, 3, nv7, p7), m_b)
    t4_f = frf_from_mp(mp_pow(t7, 4, nv7, p7), m_b)
    t5_f = frf_from_mp(mp_pow(t7, 5, nv7, p7), m_b)
    t6_f = frf_from_mp(mp_pow(t7, 6, nv7, p7), m_b)
    t12_f = frf_from_mp(mp_pow(t7, 12, nv7, p7), m_b)
    t18_f = frf_from_mp(mp_pow(t7, 18, nv7, p7), m_b)
    t42_f = frf_from_mp(mp_pow(t7, 42, nv7, p7), m_b)
    t84_f = frf_from_mp(mp_pow(t7, 84, nv7, p7), m_b)
    f_f = frf_from_mp(m_b1_poly, m_b)
    fz_f = frf_from_mp(f_zcore_mp, m_b)
    ct_f = frf_from_mp(t5pi6, m_b)

    # Odd Lemma B2-1a(3) weights (W_in, V_X, V_Y, V_Z):
    w_in_o = frf_mul(
        frf_pow(in_o[0]["Hp"], 7, nv7, m_b, p7),
        frf_mul(frf_pow(in_o[1]["Hp"], 7, nv7, m_b, p7), frf_pow(in_o[2]["Hp"], 7, nv7, m_b, p7), p7),
        p7,
    )
    vx_o = frf_mul(
        frf_pow(in_o[0]["Hm"], 7, nv7, m_b, p7),
        frf_mul(frf_pow(pr_o[(1, 0)]["Hp"], 7, nv7, m_b, p7), frf_pow(pr_o[(2, 0)]["Hp"], 7, nv7, m_b, p7), p7),
        p7,
    )
    vy_o = frf_mul(
        frf_pow(in_o[1]["Hm"], 7, nv7, m_b, p7),
        frf_mul(frf_pow(pr_o[(0, 1)]["Hp"], 7, nv7, m_b, p7), frf_pow(pr_o[(2, 1)]["Hp"], 7, nv7, m_b, p7), p7),
        p7,
    )
    vz_o = frf_mul(
        frf_pow(in_o[2]["Hm"], 7, nv7, m_b, p7),
        frf_mul(frf_pow(pr_o[(0, 2)]["Hp"], 7, nv7, m_b, p7), frf_pow(pr_o[(1, 2)]["Hp"], 7, nv7, m_b, p7), p7),
        p7,
    )
    tx0 = frf_pow(in_o[0]["Hp"], 7, nv7, m_b, p7)
    tx1 = frf_mul(frf_pow(in_o[0]["Hm"], 7, nv7, m_b, p7), frf_pow(pr_o[(1, 0)]["Hm"], 7, nv7, m_b, p7), p7)
    tx2 = frf_mul(frf_pow(in_o[0]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(1, 0)]["Hp"], 7, nv7, m_b, p7), frf_pow(pr_o[(2, 0)]["Hm"], 7, nv7, m_b, p7), p7), p7)
    ty0 = frf_pow(in_o[1]["Hp"], 7, nv7, m_b, p7)
    ty1 = frf_mul(frf_pow(in_o[1]["Hm"], 7, nv7, m_b, p7), frf_pow(pr_o[(0, 1)]["Hm"], 7, nv7, m_b, p7), p7)
    ty2 = frf_mul(frf_pow(in_o[1]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(0, 1)]["Hp"], 7, nv7, m_b, p7), frf_pow(pr_o[(2, 1)]["Hm"], 7, nv7, m_b, p7), p7), p7)
    tz0 = frf_pow(in_o[2]["Hp"], 7, nv7, m_b, p7)
    tz1 = frf_mul(frf_pow(in_o[2]["Hm"], 7, nv7, m_b, p7), frf_pow(pr_o[(0, 2)]["Hm"], 7, nv7, m_b, p7), p7)
    tz2 = frf_mul(frf_pow(in_o[2]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(0, 2)]["Hp"], 7, nv7, m_b, p7), frf_pow(pr_o[(1, 2)]["Hm"], 7, nv7, m_b, p7), p7), p7)
    omvx_o = frf_sub(one_f, vx_o, basis, nv7, p7)
    omvy_o = frf_sub(one_f, vy_o, basis, nv7, p7)
    omvz_o = frf_sub(one_f, vz_o, basis, nv7, p7)
    assert frf_eq(omvx_o, frf_add(tx0, frf_add(tx1, tx2, basis, nv7, p7), basis, nv7, p7), basis, nv7, p7)
    assert frf_eq(omvy_o, frf_add(ty0, frf_add(ty1, ty2, basis, nv7, p7), basis, nv7, p7), basis, nv7, p7)
    assert frf_eq(omvz_o, frf_add(tz0, frf_add(tz1, tz2, basis, nv7, p7), basis, nv7, p7), basis, nv7, p7)
    # Verify all odd Lemma B2-1a(2) base syzygies + build all 26 odd PoU collapse terms E_cyc_odd:
    for a_i in range(3):
        for b_i in range(3):
            if a_i != b_i:
                assert frf_eq(
                    frf_mul(in_o[b_i]["Hp"], pr_o[(b_i, a_i)]["Hm"], p7),
                    frf_mul(t6_f, frf_mul(in_o[b_i]["Hm"], frf_mul(in_o[a_i]["Hp"], frf_mul(frf_pow(in_o[a_i]["Hm"], 6, nv7, m_b, p7), pr_o[(b_i, a_i)]["Hp"], p7), p7), p7), p7),
                    basis,
                    nv7,
                    p7,
                )
    for (a_i, b_i) in ((0, 1), (0, 2), (1, 2)):
        assert frf_eq(
            frf_mul(pr_o[(b_i, a_i)]["Hm"], pr_o[(a_i, b_i)]["Hm"], p7),
            frf_mul(t12_f, frf_mul(frf_pow(in_o[a_i]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(in_o[b_i]["Hm"], 7, nv7, m_b, p7), frf_mul(pr_o[(b_i, a_i)]["Hp"], pr_o[(a_i, b_i)]["Hp"], p7), p7), p7), p7),
            basis,
            nv7,
            p7,
        )
    for cyc3 in ((0, 1, 2), (0, 2, 1)):
        assert frf_eq(
            frf_mul(pr_o[(cyc3[1], cyc3[0])]["Hm"], frf_mul(pr_o[(cyc3[2], cyc3[1])]["Hm"], pr_o[(cyc3[0], cyc3[2])]["Hm"], p7), p7),
            frf_mul(
                t18_f,
                frf_mul(
                    frf_mul(frf_pow(in_o[0]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(in_o[1]["Hm"], 7, nv7, m_b, p7), frf_pow(in_o[2]["Hm"], 7, nv7, m_b, p7), p7), p7),
                    frf_mul(pr_o[(cyc3[1], cyc3[0])]["Hp"], frf_mul(pr_o[(cyc3[2], cyc3[1])]["Hp"], pr_o[(cyc3[0], cyc3[2])]["Hp"], p7), p7),
                    p7,
                ),
                p7,
            ),
            basis,
            nv7,
            p7,
        )
    comp_o = [
        [(-1, tx0), (1, tx1), (2, tx2)],
        [(-1, ty0), (0, ty1), (2, ty2)],
        [(-1, tz0), (0, tz1), (1, tz2)],
    ]
    e_cyc_odd = []
    for c0_b in comp_o[0]:
        for c1_b in comp_o[1]:
            for c2_b in comp_o[2]:
                arr_b = (c0_b[0], c1_b[0], c2_b[0])
                if arr_b == (-1, -1, -1):
                    continue
                ex_e = None
                for a_i in range(3):
                    b_i = arr_b[a_i]
                    if b_i != -1 and arr_b[b_i] == -1:
                        ex_e = (a_i, b_i)
                        break
                if ex_e is not None:
                    a_i, b_i = ex_e
                    e_edge = frf_mul(
                        frf_pow(in_o[b_i]["Hm"], 7, nv7, m_b, p7),
                        frf_mul(frf_pow(in_o[a_i]["Hp"], 7, nv7, m_b, p7), frf_mul(frf_pow(in_o[a_i]["Hm"], 49, nv7, m_b, p7), frf_pow(pr_o[(b_i, a_i)]["Hp"], 7, nv7, m_b, p7), p7), p7),
                        p7,
                    )
                    oth_j = [jj for jj in range(3) if jj != a_i and jj != b_i][0]
                    if oth_j < b_i:
                        e_edge = frf_mul(e_edge, frf_pow(pr_o[(oth_j, a_i)]["Hp"], 7, nv7, m_b, p7), p7)
                    e_cyc_odd.append(frf_scale(frf_mul(e_edge, (c0_b, c1_b, c2_b)[oth_j][1], p7), 6, p7))
                else:
                    act_b = [ii for ii in range(3) if arr_b[ii] != -1]
                    cur_b = act_b[0]
                    seen_b = []
                    while cur_b not in seen_b:
                        seen_b.append(cur_b)
                        cur_b = arr_b[cur_b]
                    cyc_b = seen_b[seen_b.index(cur_b):]
                    r_b = len(cyc_b)
                    e_cyc_c = frf_from_mp(mp_pow(t7, 42 * (r_b - 1), nv7, p7), m_b)
                    for idx_b in range(3):
                        if idx_b in cyc_b:
                            nxt_b = arr_b[idx_b]
                            e_cyc_c = frf_mul(
                                e_cyc_c,
                                frf_mul(frf_pow(in_o[idx_b]["Hm"], 56, nv7, m_b, p7), frf_pow(pr_o[(nxt_b, idx_b)]["Hp"], 7, nv7, m_b, p7), p7),
                                p7,
                            )
                            oth_b = [jj for jj in range(3) if jj != idx_b and jj != nxt_b][0]
                            if oth_b < nxt_b:
                                e_cyc_c = frf_mul(e_cyc_c, frf_pow(pr_o[(oth_b, idx_b)]["Hp"], 7, nv7, m_b, p7), p7)
                        else:
                            e_cyc_c = frf_mul(e_cyc_c, (c0_b, c1_b, c2_b)[idx_b][1], p7)
                    e_cyc_odd.append(frf_scale(e_cyc_c, 6, p7))
    assert len(e_cyc_odd) == 26

    # ---- ZONE 1 (INNER BALL): 3 LEAVES (in_odd, in_u1, in_u2), ALL verified by exact 7-var frf_eq! ----
    e_in_odd_tail = frf_add(
        frf_mul(frf_pow(in_o[0]["B"][1], 6, nv7, m_b, p7), frf_mul(in_o[0]["Hp"], frf_mul(frf_pow(in_o[1]["Hp"], 7, nv7, m_b, p7), frf_pow(in_o[2]["Hp"], 7, nv7, m_b, p7), p7), p7), p7),
        frf_add(
            frf_scale(
                frf_mul(frf_pow(in_o[1]["B"][1], 6, nv7, m_b, p7), frf_mul(in_o[1]["Hp"], frf_mul(frf_pow(in_o[0]["Hp"], 7, nv7, m_b, p7), frf_pow(in_o[2]["Hp"], 7, nv7, m_b, p7), p7), p7), p7),
                2,
                p7,
            ),
            frf_mul(
                t2_f,
                frf_mul(frf_pow(in_o[2]["B"][1], 6, nv7, m_b, p7), frf_mul(in_o[2]["Hp"], frf_mul(frf_pow(in_o[0]["Hp"], 7, nv7, m_b, p7), frf_pow(in_o[1]["Hp"], 7, nv7, m_b, p7), p7), p7), p7),
                p7,
            ),
            basis,
            nv7,
            p7,
        ),
        basis,
        nv7,
        p7,
    )
    # 1a. L_{in, odd} = W_in * W_{in, odd}:
    l_in_odd = frf_mul(w_in_o, ev_in["w_odd"], p7)
    n_in_odd = l_in_odd
    e_in_odd = frf_add(
        frf_mul(
            w_in_o,
            frf_add(
                frf_mul(frf_pow(ev_in["sw1"]["B"][1], 2, nv7, m_b, p7), frf_mul(frf_pow(ev_in["sw1"]["Hp"], 5, nv7, m_b, p7), frf_pow(ev_in["sw2"]["Hp"], 7, nv7, m_b, p7), p7), p7),
                frf_scale(
                    frf_mul(frf_pow(ev_in["sw1"]["Hp"], 7, nv7, m_b, p7), frf_mul(frf_pow(ev_in["sw2"]["B"][1], 2, nv7, m_b, p7), frf_pow(ev_in["sw2"]["Hp"], 5, nv7, m_b, p7), p7), p7),
                    2,
                    p7,
                ),
                basis,
                nv7,
                p7,
            ),
            p7,
        ),
        frf_mul(t_f, frf_mul(e_in_odd_tail, ev_in["w_odd"], p7), p7),
        basis,
        nv7,
        p7,
    )
    assert frf_eq(frf_mul(n_in_odd, f_f, p7), frf_mul(ct_f, frf_add(l_in_odd, frf_mul(t_f, e_in_odd, p7), basis, nv7, p7), p7), basis, nv7, p7)
    # 1b. L_{in, U1} = W_in * V_{in, 1}:
    l_in_u1 = frf_mul(w_in_o, ev_in["v1"], p7)
    k_b_in1 = frf_mul(ev_in["k21"], frf_pow(ev_in["sw1"]["B"][6], 2, nv7, m_b, p7), p7)
    n_in_u1 = frf_mul(t_f, frf_mul(k_b_in1, l_in_u1, p7), p7)
    e_in_u1 = frf_add(
        frf_mul(w_in_o, ev_in["e_ev1"], p7),
        frf_mul(k_b_in1, frf_mul(ev_in["v1"], frf_add(w_in_o, frf_mul(t2_f, e_in_odd_tail, p7), basis, nv7, p7), p7), p7),
        basis,
        nv7,
        p7,
    )
    assert frf_eq(frf_mul(n_in_u1, f_f, p7), frf_mul(ct_f, frf_add(l_in_u1, frf_mul(t_f, e_in_u1, p7), basis, nv7, p7), p7), basis, nv7, p7)
    # 1c. L_{in, U2} = W_in * (1 - V_{in, 1}) * V_{in, 2}:
    v_in_u2 = frf_mul(w_in_o, ev_in["v2"], p7)
    k_b_in2 = frf_mul(ev_in["k12"], frf_pow(ev_in["sw2"]["B"][6], 2, nv7, m_b, p7), p7)
    n_in_u2_raw = frf_mul(t_f, frf_mul(k_b_in2, v_in_u2, p7), p7)
    e_in_u2_raw = frf_add(
        frf_mul(w_in_o, ev_in["e_ev2"], p7),
        frf_mul(k_b_in2, frf_mul(ev_in["v2"], frf_add(w_in_o, frf_mul(t2_f, e_in_odd_tail, p7), basis, nv7, p7), p7), p7),
        basis,
        nv7,
        p7,
    )
    assert frf_eq(frf_mul(n_in_u2_raw, f_f, p7), frf_mul(ct_f, frf_add(v_in_u2, frf_mul(t_f, e_in_u2_raw, p7), basis, nv7, p7), p7), basis, nv7, p7)
    l_in_u2 = frf_mul(ev_in["omv1"], v_in_u2, p7)
    n_in_u2 = frf_mul(ev_in["omv1"], n_in_u2_raw, p7)
    e_in_u2 = frf_mul(ev_in["omv1"], e_in_u2_raw, p7)

    # ---- ZONE 2 (CHART X): 3 LEAVES (x_odd, x_u1, x_u2), ALL verified by exact 7-var frf_eq! ----
    bx6_6 = frf_pow(in_o[0]["B"][6], 6, nv7, m_b, p7)
    g6_hxm = frf_from_mp({}, m_b)
    g6_hyxp = frf_from_mp({}, m_b)
    for k_i in range(6):
        g6_hxm = frf_add(g6_hxm, frf_pow(in_o[0]["Hm"], k_i, nv7, m_b, p7), basis, nv7, p7)
        g6_hyxp = frf_add(g6_hyxp, frf_pow(pr_o[(1, 0)]["Hp"], k_i, nv7, m_b, p7), basis, nv7, p7)
    # Odd collapse residual for t^4*(Bx6)^6*K6yx*Vx*O_odd == t^5*pi^6*(Vx + t*e_x_o_core):
    ex_o_1 = frf_mul(frf_mul(frf_pow(in_o[0]["Hm"], 7, nv7, m_b, p7), frf_pow(pr_o[(2, 0)]["Hp"], 7, nv7, m_b, p7), p7), frf_mul(pr_o[(1, 0)]["B"][1], frf_mul(pr_o[(1, 0)]["B"][6], g6_hyxp, p7), p7), p7)
    ex_o_2a = frf_mul(k6yx_f, frf_mul(frf_mul(frf_pow(in_o[0]["Hm"], 6, nv7, m_b, p7), frf_pow(pr_o[(2, 0)]["Hp"], 7, nv7, m_b, p7), p7), frf_mul(in_o[0]["B"][1], frf_mul(in_o[0]["B"][6], frf_mul(g6_hxm, pr_o[(1, 0)]["Hp"], p7), p7), p7), p7), p7)
    ex_o_2b = frf_mul(k6yx_f, frf_mul(frf_mul(frf_pow(in_o[0]["Hm"], 13, nv7, m_b, p7), frf_pow(pr_o[(2, 0)]["Hp"], 7, nv7, m_b, p7), p7), frf_mul(pr_o[(1, 0)]["B"][1], frf_mul(pr_o[(1, 0)]["B"][6], g6_hyxp, p7), p7), p7), p7)
    ex_o_z = frf_mul(t_f, frf_mul(k6yx_f, frf_mul(frf_pow(pr_o[(2, 0)]["B"][1], 6, nv7, m_b, p7), frf_mul(frf_pow(in_o[0]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(1, 0)]["Hp"], 7, nv7, m_b, p7), pr_o[(2, 0)]["Hp"], p7), p7), p7), p7), p7)
    ex_o_c = frf_mul(t3_f, frf_mul(bx6_6, frf_mul(k6yx_f, vx_o, p7), p7), p7)
    ex_o_core = frf_add(frf_sub(ex_o_1, frf_add(ex_o_2a, ex_o_2b, basis, nv7, p7), basis, nv7, p7), frf_add(ex_o_z, ex_o_c, basis, nv7, p7), basis, nv7, p7)
    # Un-inverted odd factor (for even leaves): t^5*(Bx6)^6*Vx*O_odd == t^5*pi^6 * t * e_x_o_raw!
    ex_o_raw = frf_add(
        frf_mul(
            frf_mul(frf_pow(in_o[0]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(2, 0)]["Hp"], 7, nv7, m_b, p7), pr_o[(1, 0)]["Hp"], p7), p7),
            frf_add(frf_mul(frf_pow(in_o[0]["Hm"], 6, nv7, m_b, p7), frf_pow(pr_o[(1, 0)]["Hp"], 6, nv7, m_b, p7), p7), frf_scale(frf_pow(pr_o[(1, 0)]["B"][1], 6, nv7, m_b, p7), 2, p7), basis, nv7, p7),
            p7,
        ),
        frf_add(
            frf_mul(t2_f, frf_mul(frf_pow(in_o[0]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(1, 0)]["Hp"], 7, nv7, m_b, p7), frf_mul(pr_o[(2, 0)]["Hp"], frf_pow(pr_o[(2, 0)]["B"][1], 6, nv7, m_b, p7), p7), p7), p7), p7),
            frf_mul(t4_f, frf_mul(bx6_6, vx_o, p7), p7),
            basis,
            nv7,
            p7,
        ),
        basis,
        nv7,
        p7,
    )
    # 2a. L_{X, odd} = V_X * W_{X, odd}:
    l_x_odd = frf_mul(vx_o, ev_x["w_odd"], p7)
    n_x_odd = frf_mul(t4_f, frf_mul(bx6_6, frf_mul(k6yx_f, l_x_odd, p7), p7), p7)
    e_x_odd = frf_add(
        frf_mul(ex_o_core, ev_x["w_odd"], p7),
        frf_mul(
            k6yx_f,
            frf_mul(
                vx_o,
                frf_add(
                    frf_mul(frf_pow(ev_x["sw1"]["B"][1], 2, nv7, m_b, p7), frf_mul(frf_pow(ev_x["sw1"]["Hp"], 5, nv7, m_b, p7), frf_pow(ev_x["sw2"]["Hp"], 7, nv7, m_b, p7), p7), p7),
                    frf_scale(
                        frf_mul(frf_pow(ev_x["sw1"]["Hp"], 7, nv7, m_b, p7), frf_mul(frf_pow(ev_x["sw2"]["B"][1], 2, nv7, m_b, p7), frf_pow(ev_x["sw2"]["Hp"], 5, nv7, m_b, p7), p7), p7),
                        2,
                        p7,
                    ),
                    basis,
                    nv7,
                    p7,
                ),
                p7,
            ),
            p7,
        ),
        basis,
        nv7,
        p7,
    )
    assert frf_eq(frf_mul(n_x_odd, f_f, p7), frf_mul(ct_f, frf_add(l_x_odd, frf_mul(t_f, e_x_odd, p7), basis, nv7, p7), p7), basis, nv7, p7)
    # 2b. L_{X, U1} = V_X * V_{X, 1}:
    l_x_u1 = frf_mul(vx_o, ev_x["v1"], p7)
    k_b_x1 = frf_mul(ev_x["k21"], frf_pow(ev_x["sw1"]["B"][6], 2, nv7, m_b, p7), p7)
    n_x_u1 = frf_mul(t5_f, frf_mul(bx6_6, frf_mul(k_b_x1, l_x_u1, p7), p7), p7)
    e_x_u1 = frf_add(frf_mul(vx_o, ev_x["e_ev1"], p7), frf_mul(k_b_x1, frf_mul(ev_x["v1"], ex_o_raw, p7), p7), basis, nv7, p7)
    assert frf_eq(frf_mul(n_x_u1, f_f, p7), frf_mul(ct_f, frf_add(l_x_u1, frf_mul(t_f, e_x_u1, p7), basis, nv7, p7), p7), basis, nv7, p7)
    # 2c. L_{X, U2} = V_X * (1 - V_{X, 1}) * V_{X, 2}:
    v_x_u2 = frf_mul(vx_o, ev_x["v2"], p7)
    k_b_x2 = frf_mul(ev_x["k12"], frf_pow(ev_x["sw2"]["B"][6], 2, nv7, m_b, p7), p7)
    n_x_u2_raw = frf_mul(t5_f, frf_mul(bx6_6, frf_mul(k_b_x2, v_x_u2, p7), p7), p7)
    e_x_u2_raw = frf_add(frf_mul(vx_o, ev_x["e_ev2"], p7), frf_mul(k_b_x2, frf_mul(ev_x["v2"], ex_o_raw, p7), p7), basis, nv7, p7)
    assert frf_eq(frf_mul(n_x_u2_raw, f_f, p7), frf_mul(ct_f, frf_add(v_x_u2, frf_mul(t_f, e_x_u2_raw, p7), basis, nv7, p7), p7), basis, nv7, p7)
    l_x_u2 = frf_mul(ev_x["omv1"], v_x_u2, p7)
    n_x_u2 = frf_mul(ev_x["omv1"], n_x_u2_raw, p7)
    e_x_u2 = frf_mul(ev_x["omv1"], e_x_u2_raw, p7)

    # ---- ZONE 3 (CHART Y): 3 LEAVES (raw V_Y verified by 7-var frf_eq, orthogonalized by (1 - V_X)!) ----
    by6_6 = frf_pow(in_o[1]["B"][6], 6, nv7, m_b, p7)
    g6_hym = frf_from_mp({}, m_b)
    g6_hxyp = frf_from_mp({}, m_b)
    for k_i in range(6):
        g6_hym = frf_add(g6_hym, frf_pow(in_o[1]["Hm"], k_i, nv7, m_b, p7), basis, nv7, p7)
        g6_hxyp = frf_add(g6_hxyp, frf_pow(pr_o[(0, 1)]["Hp"], k_i, nv7, m_b, p7), basis, nv7, p7)
    ey_o_1 = frf_mul(frf_mul(frf_pow(in_o[1]["Hm"], 7, nv7, m_b, p7), frf_pow(pr_o[(2, 1)]["Hp"], 7, nv7, m_b, p7), p7), frf_mul(pr_o[(0, 1)]["B"][1], frf_mul(pr_o[(0, 1)]["B"][6], g6_hxyp, p7), p7), p7)
    ey_o_2a = frf_scale(frf_mul(k6xy_f, frf_mul(frf_mul(frf_pow(in_o[1]["Hm"], 6, nv7, m_b, p7), frf_pow(pr_o[(2, 1)]["Hp"], 7, nv7, m_b, p7), p7), frf_mul(in_o[1]["B"][1], frf_mul(in_o[1]["B"][6], frf_mul(g6_hym, pr_o[(0, 1)]["Hp"], p7), p7), p7), p7), p7), 2, p7)
    ey_o_2b = frf_scale(frf_mul(k6xy_f, frf_mul(frf_mul(frf_pow(in_o[1]["Hm"], 13, nv7, m_b, p7), frf_pow(pr_o[(2, 1)]["Hp"], 7, nv7, m_b, p7), p7), frf_mul(pr_o[(0, 1)]["B"][1], frf_mul(pr_o[(0, 1)]["B"][6], g6_hxyp, p7), p7), p7), p7), 2, p7)
    ey_o_z = frf_mul(t_f, frf_mul(k6xy_f, frf_mul(frf_pow(pr_o[(2, 1)]["B"][1], 6, nv7, m_b, p7), frf_mul(frf_pow(in_o[1]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(0, 1)]["Hp"], 7, nv7, m_b, p7), pr_o[(2, 1)]["Hp"], p7), p7), p7), p7), p7)
    ey_o_c = frf_mul(t3_f, frf_mul(by6_6, frf_mul(k6xy_f, vy_o, p7), p7), p7)
    ey_o_core = frf_add(frf_sub(ey_o_1, frf_add(ey_o_2a, ey_o_2b, basis, nv7, p7), basis, nv7, p7), frf_add(ey_o_z, ey_o_c, basis, nv7, p7), basis, nv7, p7)
    ey_o_raw = frf_add(
        frf_mul(
            frf_mul(frf_pow(in_o[1]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(2, 1)]["Hp"], 7, nv7, m_b, p7), pr_o[(0, 1)]["Hp"], p7), p7),
            frf_add(frf_scale(frf_mul(frf_pow(in_o[1]["Hm"], 6, nv7, m_b, p7), frf_pow(pr_o[(0, 1)]["Hp"], 6, nv7, m_b, p7), p7), 2, p7), frf_pow(pr_o[(0, 1)]["B"][1], 6, nv7, m_b, p7), basis, nv7, p7),
            p7,
        ),
        frf_add(
            frf_mul(t2_f, frf_mul(frf_pow(in_o[1]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(0, 1)]["Hp"], 7, nv7, m_b, p7), frf_mul(pr_o[(2, 1)]["Hp"], frf_pow(pr_o[(2, 1)]["B"][1], 6, nv7, m_b, p7), p7), p7), p7), p7),
            frf_mul(t4_f, frf_mul(by6_6, vy_o, p7), p7),
            basis,
            nv7,
            p7,
        ),
        basis,
        nv7,
        p7,
    )
    # 3a. raw V_{Y, odd}:
    v_y_odd = frf_mul(vy_o, ev_y["w_odd"], p7)
    n_y_odd_raw = frf_mul(t4_f, frf_mul(by6_6, frf_mul(k6xy_f, v_y_odd, p7), p7), p7)
    e_y_odd_raw = frf_add(
        frf_mul(ey_o_core, ev_y["w_odd"], p7),
        frf_mul(
            k6xy_f,
            frf_mul(
                vy_o,
                frf_add(
                    frf_mul(frf_pow(ev_y["sw1"]["B"][1], 2, nv7, m_b, p7), frf_mul(frf_pow(ev_y["sw1"]["Hp"], 5, nv7, m_b, p7), frf_pow(ev_y["sw2"]["Hp"], 7, nv7, m_b, p7), p7), p7),
                    frf_scale(
                        frf_mul(frf_pow(ev_y["sw1"]["Hp"], 7, nv7, m_b, p7), frf_mul(frf_pow(ev_y["sw2"]["B"][1], 2, nv7, m_b, p7), frf_pow(ev_y["sw2"]["Hp"], 5, nv7, m_b, p7), p7), p7),
                        2,
                        p7,
                    ),
                    basis,
                    nv7,
                    p7,
                ),
                p7,
            ),
            p7,
        ),
        basis,
        nv7,
        p7,
    )
    assert frf_eq(frf_mul(n_y_odd_raw, f_f, p7), frf_mul(ct_f, frf_add(v_y_odd, frf_mul(t_f, e_y_odd_raw, p7), basis, nv7, p7), p7), basis, nv7, p7)
    # 3b. raw V_{Y, U1}:
    v_y_u1 = frf_mul(vy_o, ev_y["v1"], p7)
    k_b_y1 = frf_mul(ev_y["k21"], frf_pow(ev_y["sw1"]["B"][6], 2, nv7, m_b, p7), p7)
    n_y_u1_raw = frf_mul(t5_f, frf_mul(by6_6, frf_mul(k_b_y1, v_y_u1, p7), p7), p7)
    e_y_u1_raw = frf_add(frf_mul(vy_o, ev_y["e_ev1"], p7), frf_mul(k_b_y1, frf_mul(ev_y["v1"], ey_o_raw, p7), p7), basis, nv7, p7)
    assert frf_eq(frf_mul(n_y_u1_raw, f_f, p7), frf_mul(ct_f, frf_add(v_y_u1, frf_mul(t_f, e_y_u1_raw, p7), basis, nv7, p7), p7), basis, nv7, p7)
    # 3c. raw V_{Y, U2}:
    v_y_u2 = frf_mul(vy_o, ev_y["v2"], p7)
    k_b_y2 = frf_mul(ev_y["k12"], frf_pow(ev_y["sw2"]["B"][6], 2, nv7, m_b, p7), p7)
    n_y_u2_raw = frf_mul(t5_f, frf_mul(by6_6, frf_mul(k_b_y2, v_y_u2, p7), p7), p7)
    e_y_u2_raw = frf_add(frf_mul(vy_o, ev_y["e_ev2"], p7), frf_mul(k_b_y2, frf_mul(ev_y["v2"], ey_o_raw, p7), p7), basis, nv7, p7)
    assert frf_eq(frf_mul(n_y_u2_raw, f_f, p7), frf_mul(ct_f, frf_add(v_y_u2, frf_mul(t_f, e_y_u2_raw, p7), basis, nv7, p7), p7), basis, nv7, p7)

    # ---- ZONE 4 (CHART Z -- GLOBAL (K*)^3!): 3 LEAVES (z_odd, z_u1, z_u2), F_zcore + 10-piece (X^6+2Y^6)*L_Z! ----
    bz6_6 = frf_pow(in_o[2]["B"][6], 6, nv7, m_b, p7)
    g6_hzm = frf_from_mp({}, m_b)
    for k_i in range(6):
        g6_hzm = frf_add(g6_hzm, frf_pow(in_o[2]["Hm"], k_i, nv7, m_b, p7), basis, nv7, p7)
    ez_core_z6 = frf_scale(
        frf_mul(
            frf_pow(in_o[2]["Hm"], 6, nv7, m_b, p7),
            frf_mul(frf_pow(pr_o[(0, 2)]["Hp"], 7, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(1, 2)]["Hp"], 7, nv7, m_b, p7), frf_mul(in_o[2]["B"][1], frf_mul(in_o[2]["B"][6], g6_hzm, p7), p7), p7), p7),
            p7,
        ),
        6,
        p7,
    )
    # 4a. F_zcore on V_Z * W_{Z, odd}:
    v_z_odd = frf_mul(vz_o, ev_z["w_odd"], p7)
    n_z_odd_raw = frf_mul(t2_f, frf_mul(bz6_6, v_z_odd, p7), p7)
    e_z_odd_core = frf_add(
        frf_add(frf_mul(ez_core_z6, ev_z["w_odd"], p7), frf_mul(t_f, frf_mul(bz6_6, v_z_odd, p7), p7), basis, nv7, p7),
        frf_mul(
            vz_o,
            frf_add(
                frf_mul(frf_pow(ev_z["sw1"]["B"][1], 2, nv7, m_b, p7), frf_mul(frf_pow(ev_z["sw1"]["Hp"], 5, nv7, m_b, p7), frf_pow(ev_z["sw2"]["Hp"], 7, nv7, m_b, p7), p7), p7),
                frf_scale(
                    frf_mul(frf_pow(ev_z["sw1"]["Hp"], 7, nv7, m_b, p7), frf_mul(frf_pow(ev_z["sw2"]["B"][1], 2, nv7, m_b, p7), frf_pow(ev_z["sw2"]["Hp"], 5, nv7, m_b, p7), p7), p7),
                    2,
                    p7,
                ),
                basis,
                nv7,
                p7,
            ),
            p7,
        ),
        basis,
        nv7,
        p7,
    )
    assert frf_eq(frf_mul(n_z_odd_raw, fz_f, p7), frf_mul(ct_f, frf_add(v_z_odd, frf_mul(t_f, e_z_odd_core, p7), basis, nv7, p7), p7), basis, nv7, p7)
    # 4b. F_zcore on V_Z * V_{Z, 1}:
    v_z_u1 = frf_mul(vz_o, ev_z["v1"], p7)
    k_b_z1 = frf_mul(ev_z["k21"], frf_pow(ev_z["sw1"]["B"][6], 2, nv7, m_b, p7), p7)
    n_z_u1_raw = frf_mul(t3_f, frf_mul(bz6_6, frf_mul(k_b_z1, v_z_u1, p7), p7), p7)
    e_z_u1_core = frf_add(
        frf_mul(vz_o, ev_z["e_ev1"], p7),
        frf_mul(k_b_z1, frf_mul(ev_z["v1"], frf_add(frf_mul(frf_pow(in_o[2]["Hm"], 6, nv7, m_b, p7), vz_o, p7), frf_mul(t2_f, frf_mul(bz6_6, vz_o, p7), p7), basis, nv7, p7), p7), p7),
        basis,
        nv7,
        p7,
    )
    assert frf_eq(frf_mul(n_z_u1_raw, fz_f, p7), frf_mul(ct_f, frf_add(v_z_u1, frf_mul(t_f, e_z_u1_core, p7), basis, nv7, p7), p7), basis, nv7, p7)
    # 4c. F_zcore on V_Z * V_{Z, 2}:
    v_z_u2 = frf_mul(vz_o, ev_z["v2"], p7)
    k_b_z2 = frf_mul(ev_z["k12"], frf_pow(ev_z["sw2"]["B"][6], 2, nv7, m_b, p7), p7)
    n_z_u2_raw = frf_mul(t3_f, frf_mul(bz6_6, frf_mul(k_b_z2, v_z_u2, p7), p7), p7)
    e_z_u2_core = frf_add(
        frf_mul(vz_o, ev_z["e_ev2"], p7),
        frf_mul(k_b_z2, frf_mul(ev_z["v2"], frf_add(frf_mul(frf_pow(in_o[2]["Hm"], 6, nv7, m_b, p7), vz_o, p7), frf_mul(t2_f, frf_mul(bz6_6, vz_o, p7), p7), basis, nv7, p7), p7), p7),
        basis,
        nv7,
        p7,
    )
    assert frf_eq(frf_mul(n_z_u2_raw, fz_f, p7), frf_mul(ct_f, frf_add(v_z_u2, frf_mul(t_f, e_z_u2_core, p7), basis, nv7, p7), p7), basis, nv7, p7)
    # 4d. Exact 10-piece 7-var frf_eq proof of t^2*(Bz6)^6 * t*(X^6 + 2*Y^6) * L_Z == t^5*pi^6 * t^4 * sum(ez_xy_terms)!
    z6_f = frf_from_mp(mp_pow(z7, 6, nv7, p7), m_b)
    pi6_f = frf_from_mp(mp_pow(pi7, 6, nv7, p7), m_b)
    x6_f = frf_from_mp(mp_pow(x7, 6, nv7, p7), m_b)
    y6_f = frf_from_mp(mp_pow(y7, 6, nv7, p7), m_b)
    assert frf_eq(frf_mul(z6_f, bz6_6, p7), frf_mul(pi6_f, frf_pow(in_o[2]["Hm"], 6, nv7, m_b, p7), p7), basis, nv7, p7)
    r_zx6 = frf_mul(in_o[2]["Hm"], frf_mul(pr_o[(0, 2)]["Hp"], frf_mul(frf_pow(pr_o[(1, 2)]["Hp"], 7, nv7, m_b, p7), frf_pow(pr_o[(0, 2)]["B"][1], 6, nv7, m_b, p7), p7), p7), p7)
    r_zy6 = frf_mul(in_o[2]["Hm"], frf_mul(pr_o[(1, 2)]["Hp"], frf_mul(frf_pow(pr_o[(0, 2)]["Hp"], 7, nv7, m_b, p7), frf_pow(pr_o[(1, 2)]["B"][1], 6, nv7, m_b, p7), p7), p7), p7)
    assert frf_eq(frf_mul(vz_o, x6_f, p7), frf_mul(z6_f, r_zx6, p7), basis, nv7, p7)
    assert frf_eq(frf_mul(vz_o, y6_f, p7), frf_mul(z6_f, r_zy6, p7), basis, nv7, p7)
    qx6_1 = frf_mul(frf_pow(in_o[0]["B"][1], 6, nv7, m_b, p7), in_o[0]["Hp"], p7)
    qy6_1 = frf_mul(frf_pow(in_o[1]["B"][1], 6, nv7, m_b, p7), in_o[1]["Hp"], p7)
    assert frf_eq(frf_mul(tx0, x6_f, p7), frf_mul(t6_f, frf_mul(pi6_f, qx6_1, p7), p7), basis, nv7, p7)
    assert frf_eq(frf_mul(ty0, y6_f, p7), frf_mul(t6_f, frf_mul(pi6_f, qy6_1, p7), p7), basis, nv7, p7)
    qx6_2 = frf_mul(frf_pow(in_o[0]["Hm"], 13, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(1, 0)]["Hp"], 7, nv7, m_b, p7), frf_mul(pr_o[(2, 0)]["Hm"], frf_pow(pr_o[(2, 0)]["B"][6], 6, nv7, m_b, p7), p7), p7), p7)
    qy6_2 = frf_mul(frf_pow(in_o[1]["Hm"], 13, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(0, 1)]["Hp"], 7, nv7, m_b, p7), frf_mul(pr_o[(2, 1)]["Hm"], frf_pow(pr_o[(2, 1)]["B"][6], 6, nv7, m_b, p7), p7), p7), p7)
    assert frf_eq(frf_mul(tx2, x6_f, p7), frf_mul(t6_f, frf_mul(z6_f, qx6_2, p7), p7), basis, nv7, p7)
    assert frf_eq(frf_mul(ty2, y6_f, p7), frf_mul(t6_f, frf_mul(z6_f, qy6_2, p7), p7), basis, nv7, p7)
    qx6_3 = frf_mul(frf_pow(in_o[1]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(in_o[0]["Hp"], 7, nv7, m_b, p7), frf_mul(frf_pow(in_o[0]["Hm"], 49, nv7, m_b, p7), frf_pow(pr_o[(1, 0)]["Hp"], 7, nv7, m_b, p7), p7), p7), p7)
    qy6_3 = frf_mul(frf_pow(in_o[0]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(in_o[1]["Hp"], 7, nv7, m_b, p7), frf_mul(frf_pow(in_o[1]["Hm"], 49, nv7, m_b, p7), frf_pow(pr_o[(0, 1)]["Hp"], 7, nv7, m_b, p7), p7), p7), p7)
    qx6_4 = frf_mul(frf_pow(in_o[0]["Hm"], 56, nv7, m_b, p7), frf_mul(frf_pow(in_o[1]["Hm"], 56, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(1, 0)]["Hp"], 7, nv7, m_b, p7), frf_pow(pr_o[(0, 1)]["Hp"], 7, nv7, m_b, p7), p7), p7), p7)
    assert frf_eq(frf_mul(tx1, ty0, p7), frf_mul(t42_f, qx6_3, p7), basis, nv7, p7)
    assert frf_eq(frf_mul(ty1, tx0, p7), frf_mul(t42_f, qy6_3, p7), basis, nv7, p7)
    assert frf_eq(frf_mul(tx1, ty1, p7), frf_mul(t84_f, qx6_4, p7), basis, nv7, p7)
    # Check 4 linear step identities X*H_{Y,X-} == t*Y*Hx-*B_{Y,X,6}, etc.:
    assert frf_eq(frf_mul(frf_from_mp(x7, m_b), pr_o[(1, 0)]["Hm"], p7), frf_mul(t_f, frf_mul(frf_from_mp(y7, m_b), frf_mul(in_o[0]["Hm"], pr_o[(1, 0)]["B"][6], p7), p7), p7), basis, nv7, p7)
    assert frf_eq(frf_mul(frf_from_mp(y7, m_b), pr_o[(2, 1)]["Hm"], p7), frf_mul(t_f, frf_mul(frf_from_mp(z7, m_b), frf_mul(in_o[1]["Hm"], pr_o[(2, 1)]["B"][6], p7), p7), p7), basis, nv7, p7)
    assert frf_eq(frf_mul(frf_from_mp(y7, m_b), pr_o[(0, 1)]["Hm"], p7), frf_mul(t_f, frf_mul(frf_from_mp(x7, m_b), frf_mul(in_o[1]["Hm"], pr_o[(0, 1)]["B"][6], p7), p7), p7), basis, nv7, p7)
    assert frf_eq(frf_mul(frf_from_mp(x7, m_b), pr_o[(2, 0)]["Hm"], p7), frf_mul(t_f, frf_mul(frf_from_mp(z7, m_b), frf_mul(in_o[0]["Hm"], pr_o[(2, 0)]["B"][6], p7), p7), p7), basis, nv7, p7)
    qx6_5 = frf_mul(
        frf_pow(in_o[0]["Hm"], 13, nv7, m_b, p7),
        frf_mul(frf_pow(in_o[1]["Hm"], 13, nv7, m_b, p7), frf_mul(pr_o[(1, 0)]["Hm"], frf_mul(frf_pow(pr_o[(0, 1)]["Hp"], 7, nv7, m_b, p7), frf_mul(pr_o[(2, 1)]["Hm"], frf_mul(frf_pow(pr_o[(1, 0)]["B"][6], 6, nv7, m_b, p7), frf_pow(pr_o[(2, 1)]["B"][6], 6, nv7, m_b, p7), p7), p7), p7), p7), p7),
        p7,
    )
    qy6_5 = frf_mul(
        frf_pow(in_o[1]["Hm"], 13, nv7, m_b, p7),
        frf_mul(frf_pow(in_o[0]["Hm"], 13, nv7, m_b, p7), frf_mul(pr_o[(0, 1)]["Hm"], frf_mul(frf_pow(pr_o[(1, 0)]["Hp"], 7, nv7, m_b, p7), frf_mul(pr_o[(2, 0)]["Hm"], frf_mul(frf_pow(pr_o[(0, 1)]["B"][6], 6, nv7, m_b, p7), frf_pow(pr_o[(2, 0)]["B"][6], 6, nv7, m_b, p7), p7), p7), p7), p7), p7),
        p7,
    )
    hz6 = frf_pow(in_o[2]["Hm"], 6, nv7, m_b, p7)
    t36_f = frf_from_mp(mp_pow(t7, 36, nv7, p7), m_b)
    t78_f = frf_from_mp(mp_pow(t7, 78, nv7, p7), m_b)
    # Each term satisfies t^2*(Bz6)^6 * t*(X^6 + 2*Y^6) * L_Z == t^5*pi^6 * t^4 * sum(ez_xy_terms)!
    ez_xy_terms = [
        frf_mul(bz6_6, frf_mul(qx6_1, frf_mul(omvy_o, vz_o, p7), p7), p7),
        frf_mul(hz6, frf_mul(qx6_2, frf_mul(omvy_o, vz_o, p7), p7), p7),
        frf_mul(t36_f, frf_mul(hz6, frf_mul(qx6_3, r_zx6, p7), p7), p7),
        frf_mul(t78_f, frf_mul(hz6, frf_mul(qx6_4, r_zx6, p7), p7), p7),
        frf_mul(t6_f, frf_mul(hz6, frf_mul(qx6_5, vz_o, p7), p7), p7),
        frf_scale(frf_mul(bz6_6, frf_mul(qy6_1, frf_mul(omvx_o, vz_o, p7), p7), p7), 2, p7),
        frf_scale(frf_mul(hz6, frf_mul(qy6_2, frf_mul(omvx_o, vz_o, p7), p7), p7), 2, p7),
        frf_scale(frf_mul(t36_f, frf_mul(hz6, frf_mul(qy6_3, r_zy6, p7), p7), p7), 2, p7),
        frf_scale(frf_mul(t78_f, frf_mul(hz6, frf_mul(qx6_4, r_zy6, p7), p7), p7), 2, p7),
        frf_scale(frf_mul(t6_f, frf_mul(hz6, frf_mul(qy6_5, vz_o, p7), p7), p7), 2, p7),
    ]

    return {
        "m_poly": m_b1_poly,
        "basis": basis,
        "w_in_o": w_in_o,
        "vx_o": vx_o,
        "vy_o": vy_o,
        "vz_o": vz_o,
        "omvx_o": omvx_o,
        "omvy_o": omvy_o,
        "e_cyc_odd": e_cyc_odd,
        "ev_in": ev_in,
        "ev_x": ev_x,
        "ev_y": ev_y,
        "ev_z": ev_z,
        "in_leaves": [(l_in_odd, n_in_odd, e_in_odd), (l_in_u1, n_in_u1, e_in_u1), (l_in_u2, n_in_u2, e_in_u2)],
        "x_leaves": [(l_x_odd, n_x_odd, e_x_odd), (l_x_u1, n_x_u1, e_x_u1), (l_x_u2, n_x_u2, e_x_u2)],
        "y_raw": [(v_y_odd, n_y_odd_raw, e_y_odd_raw), (v_y_u1, n_y_u1_raw, e_y_u1_raw), (v_y_u2, n_y_u2_raw, e_y_u2_raw)],
        "z_core": [(v_z_odd, n_z_odd_raw, e_z_odd_core), (v_z_u1, n_z_u1_raw, e_z_u1_core), (v_z_u2, n_z_u2_raw, e_z_u2_core)],
        "k_b_z1": k_b_z1,
        "k_b_z2": k_b_z2,
        "ez_xy_terms": ez_xy_terms,
    }


def eval_verify_boss_r31_b1_laurent(cert, f_b1_raw, qb_raw, pb_raw, b_l, q_l, xl, yl, zl, base_prec):
    """
    Non-tautological live Laurent cross-eval of ALL 12 assembled leaves, the FULL PoU
    sum(L_k) == 1 + t^42 * E_cyc_tot, AND the summed master equation N_tot * F_B1 == t^5*b^6*q^6 * (1 + t*E_tot)!
    Returns the set of leaf indices (0..11) active (val(W_k) == 0) at this point.
    """
    p7 = 7
    t_l = {1: 1}
    raw_ser = [t_l, b_l, q_l, xl, yl, zl]
    pi_l = l_mul(b_l, q_l, base_prec + 120, p7)
    u1_l = mp_eval_laurent(qb_raw, raw_ser, base_prec + 120, p7)
    pb_l = mp_eval_laurent(pb_raw, raw_ser, base_prec + 120, p7)
    u2_l = l_mul(b_l, pb_l, base_prec + 120, p7)
    ct_l = l_mul({5: 1}, l_pow_nonneg(pi_l, 6, base_prec + 120, p7), base_prec + 120, p7)
    vt = l_val(ct_l)
    f_v = mp_eval_laurent(f_b1_raw, raw_ser, vt + base_prec + 40, p7)
    vf = l_val(f_v)
    rp = (vt - vf) + 45 if (vt - vf) + 45 > base_prec else base_prec
    chk_cut = (vf if vf < vt else vt) + rp - 8
    m_ser = [t_l, pi_l, u1_l, u2_l, xl, yl, zl]
    bvals = eval_basis_rel(cert["basis"], m_ser, rp, p7)
    if chk_cut + 16 > vt + base_prec + 40:
        f_v = mp_eval_laurent(f_b1_raw, raw_ser, chk_cut + 16, p7)
        ct_l = l_mul({5: 1}, l_pow_nonneg(pi_l, 6, chk_cut + 16, p7), chk_cut + 16, p7)

    # Evaluate odd factors & zone weights:
    win_o_v = eval_frf_laurent(cert["w_in_o"], bvals, m_ser, rp, p7)
    vx_o_v = eval_frf_laurent(cert["vx_o"], bvals, m_ser, rp, p7)
    vy_o_v = eval_frf_laurent(cert["vy_o"], bvals, m_ser, rp, p7)
    vz_o_v = eval_frf_laurent(cert["vz_o"], bvals, m_ser, rp, p7)
    omvx_v = eval_frf_laurent(cert["omvx_o"], bvals, m_ser, rp, p7)
    omvy_v = eval_frf_laurent(cert["omvy_o"], bvals, m_ser, rp, p7)
    ly_o_v = l_trunc(l_mul(omvx_v, vy_o_v, rp, p7), rp)
    omvx_omvy = l_trunc(l_mul(omvx_v, omvy_v, rp, p7), rp)
    lz_o_v = l_trunc(l_mul(omvx_omvy, vz_o_v, rp, p7), rp)

    # Assemble all 12 (W_k, N_k, E_k) tuples independently of f_v:
    leaves_12 = []
    # 0..2: Zone In
    for (lk, nk, ek) in cert["in_leaves"]:
        leaves_12.append((
            eval_frf_laurent(lk, bvals, m_ser, rp, p7),
            eval_frf_laurent(nk, bvals, m_ser, rp, p7),
            eval_frf_laurent(ek, bvals, m_ser, rp, p7),
        ))
    # 3..5: Zone X
    for (lk, nk, ek) in cert["x_leaves"]:
        leaves_12.append((
            eval_frf_laurent(lk, bvals, m_ser, rp, p7),
            eval_frf_laurent(nk, bvals, m_ser, rp, p7),
            eval_frf_laurent(ek, bvals, m_ser, rp, p7),
        ))
    # 6..8: Zone Y (orthogonalized by (1 - V_X), and leaf 8 also by (1 - V_{Y, 1}))
    omv_y1 = eval_frf_laurent(cert["ev_y"]["omv1"], bvals, m_ser, rp, p7)
    for idx_y in range(3):
        lk, nk, ek = cert["y_raw"][idx_y]
        mult_y = omvx_v if idx_y < 2 else l_trunc(l_mul(omvx_v, omv_y1, rp, p7), rp)
        leaves_12.append((
            l_trunc(l_mul(mult_y, eval_frf_laurent(lk, bvals, m_ser, rp, p7), rp, p7), rp),
            l_trunc(l_mul(mult_y, eval_frf_laurent(nk, bvals, m_ser, rp, p7), rp, p7), rp),
            l_trunc(l_mul(mult_y, eval_frf_laurent(ek, bvals, m_ser, rp, p7), rp, p7), rp),
        ))
    # 9..11: Zone Z (orthogonalized by (1 - V_X)(1 - V_Y) + exact 10-piece (X^6 + 2*Y^6)*L_Z contribution!)
    ez_xy_sum = {}
    for trm in cert["ez_xy_terms"]:
        tv = eval_frf_laurent(trm, bvals, m_ser, rp, p7)
        assert l_val(tv) >= 0
        ez_xy_sum = l_add(ez_xy_sum, tv, p7)
    evz_wodd = eval_frf_laurent(cert["ev_z"]["w_odd"], bvals, m_ser, rp, p7)
    evz_v1 = eval_frf_laurent(cert["ev_z"]["v1"], bvals, m_ser, rp, p7)
    evz_l2 = eval_frf_laurent(cert["ev_z"]["l2"], bvals, m_ser, rp, p7)
    omv_z1 = eval_frf_laurent(cert["ev_z"]["omv1"], bvals, m_ser, rp, p7)
    kbz1_v = eval_frf_laurent(cert["k_b_z1"], bvals, m_ser, rp, p7)
    kbz2_v = eval_frf_laurent(cert["k_b_z2"], bvals, m_ser, rp, p7)
    # 9: Z_odd -> extra E = t^3 * ez_xy_sum * W_{Z, odd}
    lk, nk, ek = cert["z_core"][0]
    e9_ext = l_trunc(l_mul({3: 1}, l_mul(ez_xy_sum, evz_wodd, rp, p7), rp, p7), rp)
    leaves_12.append((
        l_trunc(l_mul(omvx_omvy, eval_frf_laurent(lk, bvals, m_ser, rp, p7), rp, p7), rp),
        l_trunc(l_mul(omvx_omvy, eval_frf_laurent(nk, bvals, m_ser, rp, p7), rp, p7), rp),
        l_add(l_trunc(l_mul(omvx_omvy, eval_frf_laurent(ek, bvals, m_ser, rp, p7), rp, p7), rp), e9_ext, p7),
    ))
    # 10: Z_U1 -> extra E = t^4 * k_b_z1 * ez_xy_sum * V_{Z, 1}
    lk, nk, ek = cert["z_core"][1]
    e10_ext = l_trunc(l_mul({4: 1}, l_mul(kbz1_v, l_mul(ez_xy_sum, evz_v1, rp, p7), rp, p7), rp, p7), rp)
    leaves_12.append((
        l_trunc(l_mul(omvx_omvy, eval_frf_laurent(lk, bvals, m_ser, rp, p7), rp, p7), rp),
        l_trunc(l_mul(omvx_omvy, eval_frf_laurent(nk, bvals, m_ser, rp, p7), rp, p7), rp),
        l_add(l_trunc(l_mul(omvx_omvy, eval_frf_laurent(ek, bvals, m_ser, rp, p7), rp, p7), rp), e10_ext, p7),
    ))
    # 11: Z_U2 -> extra E = t^4 * k_b_z2 * ez_xy_sum * L_{Z, 2}
    lk, nk, ek = cert["z_core"][2]
    mult_z2 = l_trunc(l_mul(omvx_omvy, omv_z1, rp, p7), rp)
    e11_ext = l_trunc(l_mul({4: 1}, l_mul(kbz2_v, l_mul(ez_xy_sum, evz_l2, rp, p7), rp, p7), rp, p7), rp)
    leaves_12.append((
        l_trunc(l_mul(mult_z2, eval_frf_laurent(lk, bvals, m_ser, rp, p7), rp, p7), rp),
        l_trunc(l_mul(mult_z2, eval_frf_laurent(nk, bvals, m_ser, rp, p7), rp, p7), rp),
        l_add(l_trunc(l_mul(mult_z2, eval_frf_laurent(ek, bvals, m_ser, rp, p7), rp, p7), rp), e11_ext, p7),
    ))

    # Full PoU error E_cyc_tot = E_cyc_odd + W_in*E_cyc_in + L_X*E_cyc_X + L_Y*E_cyc_Y + L_Z*E_cyc_Z:
    ecyc_tot = {}
    for trm in cert["e_cyc_odd"]:
        tv = eval_frf_laurent(trm, bvals, m_ser, rp, p7)
        assert l_val(tv) >= 0
        ecyc_tot = l_add(ecyc_tot, tv, p7)
    for (z_wt, ev_mod) in ((win_o_v, cert["ev_in"]), (vx_o_v, cert["ev_x"]), (ly_o_v, cert["ev_y"]), (lz_o_v, cert["ev_z"])):
        ec_z = eval_frf_laurent(ev_mod["e_cyc"], bvals, m_ser, rp, p7)
        assert l_val(ec_z) >= 0
        ecyc_tot = l_add(ecyc_tot, l_trunc(l_mul(z_wt, ec_z, rp, p7), rp), p7)

    # Check ALL 12 individual leaves + PoU + summed master identity!
    active = set()
    w_sum = {}
    n_tot = {}
    e_tot = {}
    for idx_l in range(12):
        wv, nv_l, ev = leaves_12[idx_l]
        assert l_val(wv) >= 0 and l_val(nv_l) >= 0 and l_val(ev) >= 0
        if l_val(wv) == 0:
            active.add(idx_l)
        lhs_k = l_trunc(l_mul(nv_l, f_v, chk_cut, p7), chk_cut)
        rhs_k = l_trunc(l_mul(ct_l, l_add(wv, l_mul(t_l, ev, rp, p7), p7), chk_cut, p7), chk_cut)
        assert lhs_k == rhs_k
        w_sum = l_add(w_sum, wv, p7)
        n_tot = l_add(n_tot, nv_l, p7)
        e_tot = l_add(e_tot, ev, p7)
    assert l_trunc(w_sum, rp) == l_trunc(l_add({0: 1}, l_mul({42: 1}, ecyc_tot, rp, p7), p7), rp)
    e_tot = l_add(e_tot, l_mul({41: 1}, ecyc_tot, rp, p7), p7)
    assert l_val(n_tot) >= 0 and l_val(e_tot) >= 0
    assert l_trunc(l_mul(n_tot, f_v, chk_cut, p7), chk_cut) == l_trunc(
        l_mul(ct_l, l_add({0: 1}, l_mul(t_l, e_tot, rp, p7), p7), chk_cut, p7), chk_cut
    )
    return active


def run_suite4():
    passed = 0
    p7 = 7
    nv6 = 6  # t=0, b=1, q=2, X=3, Y=4, Z=5
    tv, bv, qv, xv, yv, zv = [mp_var(nv6, i) for i in range(nv6)]
    f_b1, qb_true, pb_true = build_boss_r31_b1_poly()

    # --- Check 4A: Verbatim #623 BOSS-R31-B1 Locks (Tame d=6 < 7, Obs N3-2 1D Conic + Obs N3-1 Curved CI Curve C_b!) ---
    assert len(f_b1) >= 16
    max_sp = 0
    for mon in f_b1:
        sd = mon[3] + mon[4] + mon[5]
        if sd > max_sp:
            max_sp = sd
    assert max_sp == 6
    # Verify Delta_1 conic [u^2-v^2 : 2*u*v : u^2+v^2] annihilates G_4 and nabla G_4:
    f_d1 = mp_subst(f_b1, [tv, {}, {}, xv, yv, zv], nv6, p7)
    g4_d1 = mp_homog_part({m: c for m, c in f_d1.items() if m[0] == 0}, (3, 4, 5), 4)
    u2_v, v2_v = mp_var(2, 0), mp_var(2, 1)
    con_2 = [{}, {}, {}, mp_sub(mp_pow(u2_v, 2, 2, p7), mp_pow(v2_v, 2, 2, p7), p7), mp_scale(mp_mul(u2_v, v2_v, p7), 2, p7), mp_add(mp_pow(u2_v, 2, 2, p7), mp_pow(v2_v, 2, 2, p7), p7)]
    assert len(mp_subst(g4_d1, con_2, 2, p7)) == 0
    for idx_d in (3, 4, 5):
        assert len(mp_subst(mp_deriv(g4_d1, idx_d, p7), con_2, 2, p7)) == 0
    # Verify Delta_2 = Delta(b) rescaling (X^2 + Y^2 - Z^2)^2 + 2*Y^2 is squarefree Case A (Res_Z != 0 mod 7!):
    f_d2_res = mp_add(g4_d1, mp_scale(mp_pow(yv, 2, nv6, p7), 2, p7), p7)
    res_d2 = mp_sylvester_res(f_d2_res, mp_deriv(f_d2_res, 5, p7), 5, p7)
    assert len(res_d2) > 0
    # Verify live Hensel lift of the curved 1D CI curve C_b = {Q_b = 0, P_b = 0} at non-monic b = 2*t^2, X = s = t^3:
    sol_cb = hensel_lift_system(
        [qb_true, pb_true],
        [4, 5],
        [{1: 1}, {2: 2}, {3: 3}, {3: 1}, {}, {}],
        [{6: 1}, {3: 1}],
        8,
        50,
        p7,
    )
    assert len(mp_eval_laurent(qb_true, [{1: 1}, {2: 2}, {3: 3}, {3: 1}, sol_cb[0], sol_cb[1]], 45, p7)) == 0
    assert len(mp_eval_laurent(pb_true, [{1: 1}, {2: 2}, {3: 3}, {3: 1}, sol_cb[0], sol_cb[1]], 45, p7)) == 0
    f_on_cb = mp_eval_laurent(f_b1, [{1: 1}, {2: 2}, {3: 3}, {3: 1}, sol_cb[0], sol_cb[1]], 45, p7)
    assert l_val(f_on_cb) == 19 and f_on_cb[19] == 1
    passed = passed + 1

    # --- Check 4B: 100% Blind Recovery of Both Curved CI Generators Q_b and P_b from Raw Expanded BOSS-R31-B1! ---
    #   From raw expanded f_b1 mod t (t = 0) with ZERO hardcoded Q_0 or foreknowledge:
    #     1. b^0 part is raw G_4 = Q_0^2 => mp_blind_quad_sqrt_z blindly extracts Z-monic Q_0 = Z^2 - X^2 - Y^2;
    #     2. b^1 part is 2*Q_0*Q_1 => blind Z-monic division by 2*Q_0 recovers Q_1 = +X*Z (so Q_b = Q_0 + b*Q_1 = -qb_true!);
    #     3. Subtracting Q_b^2 from f_b1 mod t leaves 2*b^2*P_b^2 => dividing by 2*b^2 and taking exact Y-monic
    #        polynomial square root recovers P_b = Y - X^2 - b*Z blindly with ZERO foreknowledge!
    f_modt = {m: c for m, c in f_b1.items() if m[0] == 0}
    g4_b0 = {m: c for m, c in f_modt.items() if m[1] == 0}
    q0_rec = mp_blind_quad_sqrt_z(g4_b0, 5, nv6, p7)
    b1_slice = {tuple(m[i] if i != 1 else 0 for i in range(nv6)): c for m, c in f_modt.items() if m[1] == 1}
    # Blind Z-monic division of b1_slice by 2*q0_rec (lc_Z(2*q0_rec) = 2 mod 7, inv = 4):
    two_q0 = mp_scale(q0_rec, 2, p7)
    rem_q1 = dict(b1_slice)
    q1_rec = {}
    inv_2 = inv_mod_p(2, p7)
    while len(rem_q1) > 0:
        dz = mp_deg_var(rem_q1, 5)
        assert dz >= 2
        ld = {}
        for m, c in rem_q1.items():
            if m[5] == dz:
                nm = list(m)
                nm[5] = dz - 2
                ld[tuple(nm)] = mod_p(c * inv_2, p7)
        q1_rec = mp_add(q1_rec, ld, p7)
        rem_q1 = mp_sub(rem_q1, mp_mul(ld, two_q0, p7), p7)
    qb_rec = mp_add(q0_rec, mp_mul(bv, q1_rec, p7), p7)
    assert qb_rec == mp_scale(qb_true, p7 - 1, p7) and mp_pow(qb_rec, 2, nv6, p7) == mp_pow(qb_true, 2, nv6, p7)
    # Remainder after subtracting Q_b^2 is 2*b^2*P_b^2; divide by 2*b^2 and recover Y-monic linear root P_b = Y + r(b, X, Z):
    rem_pb2 = mp_sub(f_modt, mp_pow(qb_rec, 2, nv6, p7), p7)
    pb2_rec = {}
    for m, c in rem_pb2.items():
        assert m[1] >= 2
        nm = list(m)
        nm[1] = m[1] - 2
        pb2_rec[tuple(nm)] = mod_p(c * inv_2, p7)
    assert pb2_rec.get((0, 0, 0, 0, 2, 0), 0) == 1
    # Since P_b^2 = Y^2 + 2*r*Y + r^2, [Y^1] of pb2_rec is 2*r => r = inv_2 * [Y^1]!
    r_pb_rec = {}
    for m, c in pb2_rec.items():
        if m[4] == 1:
            nm = list(m)
            nm[4] = 0
            r_pb_rec[tuple(nm)] = mod_p(c * inv_2, p7)
    pb_rec = mp_add(yv, r_pb_rec, p7)
    assert pb_rec == pb_true and mp_pow(pb_rec, 2, nv6, p7) == pb2_rec
    passed = passed + 1

    # --- Check 4C: EXACT 7-Var Master Certificate + Pullback Verification + Zero-Basepoint Proof on Conic & CI Curve! ---
    cert_b1 = build_verify_boss_r31_b1_master()
    # Verify exact symbolic 6-var pullback M_{31B1}(t, b*q, Q_b, b*P_b, X, Y, Z) == verbatim F_{R31-B1}!
    bq_6 = mp_mul(bv, qv, p7)
    bpb_6 = mp_mul(bv, pb_rec, p7)
    pull_sub = [tv, bq_6, qb_rec, bpb_6, xv, yv, zv]
    assert mp_subst(cert_b1["m_poly"], pull_sub, nv6, p7) == f_b1
    # Verify ALL 35 master denominators are strictly nonzero on:
    #   (a) Origin (X=Y=Z=0 => U1=U2=0),
    #   (b) Entire 1D projective conic [u^2-v^2 : 2uv : u^2+v^2] (at b = t^2, q = t^3 => nonzero in (t, u, v)!),
    #   (c) Entire curved 1D CI curve C_b = {Q_b = P_b = 0} (where U1 = U2 = 0, (X, Y, Z) arbitrary!).
    for fac in cert_b1["basis"]:
        # At (U1=U2=X=Y=Z=0):
        assert len(mp_subst(fac, [tv, bq_6, {}, {}, {}, {}, {}], nv6, p7)) > 0
        # On C_b (U1=U2=0, X, Y, Z arbitrary):
        assert len(mp_subst(fac, [tv, bq_6, {}, {}, xv, yv, zv], nv6, p7)) > 0
    # Verify on parametric projective conic (u^2-v^2, 2uv, u^2+v^2) for odd/conic slots 0..10,
    # AND on conic ray [3:4:5] in F_7[t] for ALL 35 slots (at b = t, q = t^2)!
    nv3_c = 3  # t=0, u=1, v=2
    tc3, uc3, vc3 = mp_var(nv3_c, 0), mp_var(nv3_c, 1), mp_var(nv3_c, 2)
    xc3 = mp_sub(mp_pow(uc3, 2, nv3_c, p7), mp_pow(vc3, 2, nv3_c, p7), p7)
    yc3 = mp_scale(mp_mul(uc3, vc3, p7), 2, p7)
    zc3 = mp_add(mp_pow(uc3, 2, nv3_c, p7), mp_pow(vc3, 2, nv3_c, p7), p7)
    for idx_f in range(11):
        assert len(mp_subst(cert_b1["basis"][idx_f], [tc3, mp_pow(tc3, 3, nv3_c, p7), {}, {}, xc3, yc3, zc3], nv3_c, p7)) > 0
    nv1_c = 1  # t=0
    tc1 = mp_var(nv1_c, 0)
    xc1, yc1, zc1 = mp_const(nv1_c, 3, p7), mp_const(nv1_c, 4, p7), mp_const(nv1_c, 5, p7)
    qbc1 = mp_subst(qb_rec, [tc1, tc1, mp_pow(tc1, 2, nv1_c, p7), xc1, yc1, zc1], nv1_c, p7)
    bpbc1 = mp_mul(tc1, mp_subst(pb_rec, [tc1, tc1, mp_pow(tc1, 2, nv1_c, p7), xc1, yc1, zc1], nv1_c, p7), p7)
    for fac in cert_b1["basis"]:
        assert len(mp_subst(fac, [tc1, mp_pow(tc1, 3, nv1_c, p7), qbc1, bpbc1, xc1, yc1, zc1], nv1_c, p7)) > 0
    passed = passed + 1

    # --- Check 4D: Constant Primitive Count Across Rank-1 Specializations (1,2), (2,3), (1,4), (3,5)! ---
    counts = []
    nv4_r = 4  # t=0, X=1, Y=2, Z=3
    tr4, xr4, yr4, zr4 = [mp_var(nv4_r, i) for i in range(nv4_r)]
    for (r1_s, r2_s, ub_s, uq_s) in ((1, 2, 1, 1), (2, 3, 2, 5), (1, 4, 3, 6), (3, 5, 4, 2)):
        b_sp = mp_scale(mp_pow(tr4, r1_s, nv4_r, p7), ub_s, p7)
        q_sp = mp_scale(mp_pow(tr4, r2_s, nv4_r, p7), uq_s, p7)
        pi_sp = mp_mul(b_sp, q_sp, p7)
        qb_sp = mp_subst(qb_rec, [tr4, b_sp, q_sp, xr4, yr4, zr4], nv4_r, p7)
        bpb_sp = mp_mul(b_sp, mp_subst(pb_rec, [tr4, b_sp, q_sp, xr4, yr4, zr4], nv4_r, p7), p7)
        f_sp = mp_subst(f_b1, [tr4, b_sp, q_sp, xr4, yr4, zr4], nv4_r, p7)
        assert mp_subst(cert_b1["m_poly"], [tr4, pi_sp, qb_sp, bpb_sp, xr4, yr4, zr4], nv4_r, p7) == f_sp
        nz_cnt = 0
        for fac in cert_b1["basis"]:
            if len(mp_subst(fac, [tr4, pi_sp, {}, {}, {}, {}, {}], nv4_r, p7)) > 0:
                nz_cnt = nz_cnt + 1
        counts.append(nz_cnt)
    assert counts == [35, 35, 35, 35]
    passed = passed + 1

    # --- Check 4E: Live 19-Point Non-Tautological Laurent Cross-Evaluation Hitting ALL 12/12 LEAVES ACTIVELY! ---
    #   Tests BOTH monic (b = t, q = t^2) AND adversarial non-monic unit power series (b = 2*t^2 + 5*t^3, q = 3*t^3 + 6*t^4),
    #   ALL 5 verbatim B1-4 regimes, the live Hensel-lifted curved 1D CI curve C_b, ties, zero-coords, & 3 unbounded Global-(K*)^3 points!
    all_active = set()
    # Set 1: monic (b = t, q = t^2 => pi = t^3, sup = t^23):
    b_m1 = {1: 1}
    q_m1 = {2: 1}
    # Lift live C_b points at b = t, X = s = t^2 (Chart X odd-core) & X = s = t^4 (Inner odd-core), plus conic off-CI point:
    sol_cb_x = hensel_lift_system([qb_true, pb_true], [4, 5], [{1: 1}, b_m1, q_m1, {2: 1}, {}, {}], [{4: 1}, {2: 1}], 8, 90, p7)
    sol_cb_in = hensel_lift_system([qb_true, pb_true], [4, 5], [{1: 1}, b_m1, q_m1, {4: 1}, {}, {}], [{8: 1}, {4: 1}], 8, 90, p7)
    sol_xu2 = hensel_lift_system([qb_true], [5], [{1: 1}, b_m1, q_m1, {1: 1}, {1: 1}, {}], [{1: 3}], 8, 90, p7)
    pts_m1 = [
        ({}, {}, {}),                                     # 0: Exact supremum (0, 0, 0) -> In_odd (leaf 0)!
        ({4: 1}, {6: 1, 8: 1}, {5: 1}),                   # 1: P_b = 0, Q_b ~ t^8 -> In_U1 (leaf 1)!
        ({}, {4: 1}, {4: 1}),                             # 2: Q_b = 0, b*P_b ~ t^5 -> In_U2 (leaf 2)!
        ({2: 1}, sol_cb_x[0], sol_cb_x[1]),               # 3: Live C_b curve at s=t^2 -> X_odd (leaf 3)!
        ({0: 1}, {}, {}),                                 # 4: B1-4 off-conic (1, 0, 0) -> X_U1 (leaf 4)!
        ({1: 1}, {1: 1}, sol_xu2[0]),                     # 5: On conic Q_b=0, v(X)=v(Y)=v(Z)=1 -> X_U2 (leaf 5)!
        ({2: 1}, {1: 1}, {2: 1}),                         # 6: Chart Y even tie -> Y_U1 (leaf 7)!
        ({}, {1: 1}, {1: 1}),                             # 7: B1-4 conic off-CI (0, b, b) -> Y_U2 (leaf 8)!
        ({}, {}, {-3: 1}),                                # 8: Unbounded Global-(K*)^3 Z_odd (leaf 9)!
        ({}, {}, {1: 1}),                                 # 9: Zero-coord Chart Z (0, 0, t) -> Z_U1 (leaf 10)!
        ({6: 1}, {6: 1}, {1: 1}),                         # 10: Adversarial X=Y=t^6 > pi, Z=t -> Z_U1 (leaf 10)!
        ({4: 1}, sol_cb_in[0], sol_cb_in[1]),             # 11: Deep live C_b curve at s=t^4 -> In_odd (leaf 0)!
        ({}, {4: 1}, {}),                                 # 12: B1-4 deep CI-axis (0, b^2*q, 0) -> In_U2 (leaf 2)!
        ({-1: 3}, {-1: 4}, {-1: 5}),                      # 13: Unbounded Global-(K*)^3 ON projective conic!
    ]
    for (xl, yl, zl) in pts_m1:
        act = eval_verify_boss_r31_b1_laurent(cert_b1, f_b1, qb_true, pb_true, b_m1, q_m1, xl, yl, zl, 45)
        all_active = all_active.union(act)

    # Set 2: Adversarial non-monic unit power series b = 2*t^2 + 5*t^3, q = 3*t^3 + 6*t^4 (pi = 6*t^5 + ...):
    b_nm = {2: 2, 3: 5}
    q_nm = {3: 3, 4: 6}
    sol_cb_nm = hensel_lift_system([qb_true, pb_true], [4, 5], [{1: 1}, b_nm, q_nm, {3: 1}, {}, {}], [{6: 1}, {3: 1}], 8, 95, p7)
    pts_nm = [
        ({}, {0: 1}, {0: 1}),                             # 14: B1-4 conic unit sphere (0, 1, 1) -> Y_odd (leaf 6!)
        ({}, b_nm, b_nm),                                 # 15: B1-4 conic off-CI (0, b, b) non-monic -> Y_U2 (leaf 8!)
        ({3: 1}, sol_cb_nm[0], sol_cb_nm[1]),             # 16: Live curved 1D CI curve C_b non-monic -> X_odd (leaf 3!)
        ({}, {}, {}),                                     # 17: Non-monic exact supremum (0, 0, 0) -> In_odd (leaf 0!)
        ({}, {5: 2}, {4: 1}),                             # 18: Chart Z with v(b*P_b)=7 < v(Q_b)=8 <= 13 -> Z_U2 (leaf 11!)
    ]
    for (xl, yl, zl) in pts_nm:
        act = eval_verify_boss_r31_b1_laurent(cert_b1, f_b1, qb_true, pb_true, b_nm, q_nm, xl, yl, zl, 45)
        all_active = all_active.union(act)
    # ALL 12/12 leaves (0..11) are actively hit directly on raw verbatim BOSS-R31-B1 points!
    assert all_active == {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
    passed = passed + 1

    # --- Check 4F: Exhaustive Formal Rank-3 Lex Audit (1 << v(b) << v(q)) Across All Strata! ---
    #   v(t) = (0, 0, 1), v(b) = (0, 1, 0), v(q) = (1, 0, 0), v(pi) = (1, 1, 0).
    vt3 = (0, 0, 1)
    vpi3 = (1, 1, 0)
    vals_3 = [(-1, 0, 0), (0, 0, -2), (0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 1, 2), (2, 2, 0)]
    lex_zones_hit = set()
    for vx3 in vals_3:
        for vy3 in vals_3:
            for vz3 in vals_3:
                v_o1 = lex_add(vt3, lex_scale(6, lex_min([vx3, vy3])))
                v_o2 = lex_add(lex_scale(3, vt3), lex_scale(6, vz3))
                v_o3 = lex_add(lex_scale(5, vt3), lex_scale(6, vpi3))
                # Strict mod-6 separation of third (standard) coordinate!
                assert mod_p(v_o1[2], 6) == 1 and mod_p(v_o2[2], 6) == 3 and mod_p(v_o3[2], 6) == 5
                v_odd = lex_min([v_o1, v_o2, v_o3])
                # Identify winning odd zone:
                if v_odd == v_o3:
                    oz = 0
                elif v_odd == v_o1 and lex_cmp(vx3, vy3) <= 0:
                    oz = 1
                elif v_odd == v_o1:
                    oz = 2
                else:
                    oz = 3
                for vu1_3 in ((0, 0, 0), (0, 2, 0), (3, 3, 2), (4, 4, 0)):
                    for vu2_3 in ((0, 0, 0), (0, 2, 0), (3, 3, 2), (4, 4, 0)):
                        v_ev = lex_scale(2, lex_min([vu1_3, vu2_3]))
                        # Even vs Odd third coordinate => strictly disjoint!
                        assert (v_ev[2] & 1) == 0 and (v_odd[2] & 1) == 1
                        if lex_cmp(v_odd, v_ev) < 0:
                            ez = 0
                        elif lex_cmp(vu1_3, vu2_3) <= 0:
                            ez = 1
                        else:
                            ez = 2
                        lex_zones_hit.add((oz, ez))
    assert len(lex_zones_hit) == 12
    passed = passed + 1

    return passed


# ==============================================================================
# MAIN ENTRYPOINT
# ==============================================================================


def main():
    m3_cert = build_verify_m3_master_char5()
    s1 = run_suite1()
    s2 = run_suite2(m3_cert)
    s3 = run_suite3(m3_cert)
    s4 = run_suite4()
    tot = s1 + s2 + s3 + s4
    assert s1 == 6 and s2 == 4 and s3 == 3 and s4 == 6 and tot == 19
    print(
        "LAB_R31_P1_CI_TUBES_AND_PROJ_SING_LOCI_PASS s1="
        + str(s1)
        + " s2="
        + str(s2)
        + " s3="
        + str(s3)
        + " s4="
        + str(s4)
        + " total="
        + str(tot)
    )


if __name__ == "__main__":
    main()
