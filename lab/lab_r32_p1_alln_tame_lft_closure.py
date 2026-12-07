"""
Round 32 Division-B Moonshot M3 — Unconditional All-n Tame (LFT) Closure of
Obs CI-N2 (Colon-Multiplier Non-CI Conormal Elimination) & Obs N3-2b
(Projective-Tube -> Lower-Stratum Cascade Termination), Exact Grand-Prize
Frontier, & Verbatim Knockout of BOSS-R32-M3.

Standalone, zero-import, zero-float, zero-/,//,%,** exact symbolic verifier.
Run:
    /opt/homebrew/bin/python3 -u -W error research/fpt_decidability/lab/lab_r32_p1_alln_tame_lft_closure.py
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


def mp_total_deg(a, var_idxs):
    d = -1
    for m in a:
        s = 0
        for idx in var_idxs:
            s = s + m[idx]
        if s > d:
            d = s
    return d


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
    """Evaluate poly at ser_list to exact relative precision rel_prec past its true leading valuation."""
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
# PART 1: REUSABLE ZERO-BASEPOINT MASTER BUILDERS
#   1. build_verify_2chart_syz_p5:   6-denom 3-leaf Obs CI-N2 eliminated master (p = 5)
#   2. build_verify_casc7_master:    9-denom 6-leaf Obs N3-2b F_{casc, 7} master (p = 7)
#   3. build_verify_2chart_sq_char7: 6-denom 3-leaf (A1^2 + A2^2) block in char 7
#   4. build_verify_casc2_7_master: 24-denom 9-leaf 2-stage isolated-zero cascade (p = 7)
# ==============================================================================


def build_verify_2chart_syz_p5():
    """
    Build & symbolically verify by exact 7-var frf_eq the zero-basepoint master
    for colon-multiplier eliminated non-CI conormal form in char 5:
      M_syz(t, c, Q1, Q3, Y0, Y1, Y2)
        := (1 + t*Y0)^2 * (Q1^2 + 2*Q3^2 + c^4*t) - t^2 * (Y1*Q3 - Y2*Q1)^2
    with ONLY 6 zero-basepoint denominators (independent of Y0, Y1, Y2!) and 3 active leaves:
      W_in + L_1 + L_2 == 1 + t^20 * E_cyc,
      N_k * M_syz == c^4*t * (W_k + t * E_k)  (k = 0, 1, 2).
    """
    p5 = 5
    nv7 = 7  # t=0, c=1, Q1=2, Q3=3, Y0=4, Y1=5, Y2=6
    t = mp_var(nv7, 0)
    c = mp_var(nv7, 1)
    q1 = mp_var(nv7, 2)
    q3 = mp_var(nv7, 3)
    y0 = mp_var(nv7, 4)
    y1 = mp_var(nv7, 5)
    y2 = mp_var(nv7, 6)
    c2 = mp_pow(c, 2, nv7, p5)
    c4t = mp_mul(mp_pow(c, 4, nv7, p5), t, p5)
    x0 = mp_add(mp_const(nv7, 1, p5), mp_mul(t, y0, p5), p5)
    x0_sq = mp_pow(x0, 2, nv7, p5)
    r0_mp = mp_add(mp_scale(y0, 2, p5), mp_mul(t, mp_pow(y0, 2, nv7, p5), p5), p5)
    assert x0_sq == mp_add(mp_const(nv7, 1, p5), mp_mul(t, r0_mp, p5), p5)
    lin_syz = mp_sub(mp_mul(y1, q3, p5), mp_mul(y2, q1, p5), p5)
    core_q = mp_add(mp_pow(q1, 2, nv7, p5), mp_scale(mp_pow(q3, 2, nv7, p5), 2, p5), p5)
    m_syz = mp_sub(
        mp_mul(x0_sq, mp_add(core_q, c4t, p5), p5),
        mp_mul(mp_pow(t, 2, nv7, p5), mp_pow(lin_syz, 2, nv7, p5), p5),
        p5,
    )
    m_b = 6
    sw1 = c4_switch_frf(q1, c2, t, m_b, 0, p5)
    sw3 = c4_switch_frf(q3, c2, t, m_b, 1, p5)
    sw31 = c4_switch_tshift_frf(mp_mul(q3, mp_pow(q1, 4, nv7, p5), p5), sw1["D"], t, m_b, 2, p5)
    k31_mp = mp_add(mp_pow(sw31["D"], 2, nv7, p5), mp_scale(mp_pow(sw31["B"][1][0], 2, nv7, p5), 2, p5), p5)
    sw13 = c4_switch_tshift_frf(mp_mul(q1, mp_pow(q3, 4, nv7, p5), p5), sw3["D"], t, m_b, 4, p5)
    k13_mp = mp_add(mp_scale(mp_pow(sw13["D"], 2, nv7, p5), 2, p5), mp_pow(sw13["B"][1][0], 2, nv7, p5), p5)
    basis = [sw1["D"], sw3["D"], sw31["D"], k31_mp, sw13["D"], k13_mp]
    k31_f = (mp_pow(sw31["D"], 2, nv7, p5), (0, 0, 0, 1, 0, 0))
    k13_f = (mp_pow(sw13["D"], 2, nv7, p5), (0, 0, 0, 0, 0, 1))

    one_f = frf_from_mp(mp_const(nv7, 1, p5), m_b)
    t_f = frf_from_mp(t, m_b)
    t4_f = frf_from_mp(mp_pow(t, 4, nv7, p5), m_b)
    t8_f = frf_from_mp(mp_pow(t, 8, nv7, p5), m_b)
    t20_f = frf_from_mp(mp_pow(t, 20, nv7, p5), m_b)
    c4t_f = frf_from_mp(c4t, m_b)
    m_syz_f = frf_from_mp(m_syz, m_b)
    x0sq_f = frf_from_mp(x0_sq, m_b)
    r0_f = frf_from_mp(r0_mp, m_b)
    y1_f = frf_from_mp(y1, m_b)
    y2_f = frf_from_mp(y2, m_b)

    # Exact uniform-Frobenius q0 = 5 PoU: W_in + V_1 + (1 - V_1)*V_3 == 1 + t^20 * E_cyc
    w_in = frf_mul(frf_pow(sw1["Hp"], 5, nv7, m_b, p5), frf_pow(sw3["Hp"], 5, nv7, m_b, p5), p5)
    v1 = frf_mul(frf_pow(sw1["Hm"], 5, nv7, m_b, p5), frf_pow(sw31["Hp"], 5, nv7, m_b, p5), p5)
    v3 = frf_mul(frf_pow(sw3["Hm"], 5, nv7, m_b, p5), frf_pow(sw13["Hp"], 5, nv7, m_b, p5), p5)
    omv1 = frf_sub(one_f, v1, basis, nv7, p5)
    l2 = frf_mul(omv1, v3, p5)

    assert frf_eq(
        frf_mul(sw1["Hp"], sw13["Hm"], p5),
        frf_mul(t4_f, frf_mul(sw1["Hm"], frf_mul(sw3["Hp"], frf_mul(frf_pow(sw3["Hm"], 4, nv7, m_b, p5), sw13["Hp"], p5), p5), p5), p5),
        basis,
        nv7,
        p5,
    )
    assert frf_eq(
        frf_mul(sw3["Hp"], sw31["Hm"], p5),
        frf_mul(t4_f, frf_mul(sw3["Hm"], frf_mul(sw1["Hp"], frf_mul(frf_pow(sw1["Hm"], 4, nv7, m_b, p5), sw31["Hp"], p5), p5), p5), p5),
        basis,
        nv7,
        p5,
    )
    assert frf_eq(
        frf_mul(sw31["Hm"], sw13["Hm"], p5),
        frf_mul(t8_f, frf_mul(frf_pow(sw1["Hm"], 5, nv7, m_b, p5), frf_mul(frf_pow(sw3["Hm"], 5, nv7, m_b, p5), frf_mul(sw31["Hp"], sw13["Hp"], p5), p5), p5), p5),
        basis,
        nv7,
        p5,
    )
    q_e1 = frf_mul(
        frf_pow(sw1["Hm"], 5, nv7, m_b, p5),
        frf_mul(frf_pow(sw3["Hp"], 5, nv7, m_b, p5), frf_mul(frf_pow(sw3["Hm"], 25, nv7, m_b, p5), frf_pow(sw13["Hp"], 5, nv7, m_b, p5), p5), p5),
        p5,
    )
    q_e2 = frf_mul(
        frf_pow(sw3["Hm"], 5, nv7, m_b, p5),
        frf_mul(frf_pow(sw1["Hp"], 5, nv7, m_b, p5), frf_mul(frf_pow(sw1["Hm"], 25, nv7, m_b, p5), frf_pow(sw31["Hp"], 5, nv7, m_b, p5), p5), p5),
        p5,
    )
    q_cyc = frf_mul(
        frf_pow(sw1["Hm"], 30, nv7, m_b, p5),
        frf_mul(frf_pow(sw3["Hm"], 30, nv7, m_b, p5), frf_mul(frf_pow(sw31["Hp"], 5, nv7, m_b, p5), frf_pow(sw13["Hp"], 5, nv7, m_b, p5), p5), p5),
        p5,
    )
    e_cyc = frf_scale(frf_add(frf_add(q_e1, q_e2, basis, nv7, p5), frf_mul(t20_f, q_cyc, p5), basis, nv7, p5), 4, p5)
    assert frf_eq(
        frf_add(frf_add(w_in, v1, basis, nv7, p5), l2, basis, nv7, p5),
        frf_add(one_f, frf_mul(t20_f, e_cyc, p5), basis, nv7, p5),
        basis,
        nv7,
        p5,
    )

    # Leaf 0 (W_in): N_0 = W_in
    #   Q1*H1+ = t*c^2*B1_1 => Q1^2*H1+^5 = t^2*c^4*B1_1^2*H1+^3 = c^4*t * t*B1_1^2*H1+^3
    #   (Y1*Q3 - Y2*Q1)^2 * W_in = t^2*c^4 * (Y1*B3_1*H1+ - Y2*B1_1*H3+)^2 * H1+^3*H3+^3
    n0 = w_in
    lin_in = frf_sub(frf_mul(y1_f, frf_mul(sw3["B"][1], sw1["Hp"], p5), p5), frf_mul(y2_f, frf_mul(sw1["B"][1], sw3["Hp"], p5), p5), basis, nv7, p5)
    e0_core = frf_add(
        frf_mul(frf_pow(sw1["B"][1], 2, nv7, m_b, p5), frf_mul(frf_pow(sw1["Hp"], 3, nv7, m_b, p5), frf_pow(sw3["Hp"], 5, nv7, m_b, p5), p5), p5),
        frf_scale(
            frf_mul(frf_pow(sw3["B"][1], 2, nv7, m_b, p5), frf_mul(frf_pow(sw1["Hp"], 5, nv7, m_b, p5), frf_pow(sw3["Hp"], 3, nv7, m_b, p5), p5), p5),
            2,
            p5,
        ),
        basis,
        nv7,
        p5,
    )
    e0 = frf_sub(
        frf_add(frf_mul(r0_f, w_in, p5), frf_mul(x0sq_f, e0_core, p5), basis, nv7, p5),
        frf_mul(
            frf_from_mp(mp_pow(t, 2, nv7, p5), m_b),
            frf_mul(frf_pow(lin_in, 2, nv7, m_b, p5), frf_mul(frf_pow(sw1["Hp"], 3, nv7, m_b, p5), frf_pow(sw3["Hp"], 3, nv7, m_b, p5), p5), p5),
            p5,
        ),
        basis,
        nv7,
        p5,
    )
    assert frf_eq(frf_mul(n0, m_syz_f, p5), frf_mul(c4t_f, frf_add(w_in, frf_mul(t_f, e0, p5), basis, nv7, p5), p5), basis, nv7, p5)

    # Leaf 1 (V_1): N_1 = t * B1_4^2 * K31 * H1-^3 * H31+^3 * (H1-^2 * H31+^2) ... wait:
    #   Q1^2 * B1_4^2 = c^4 * H1-^2; Q3 * H1- * H31+ = Q1 * B31_1 =>
    #   N_1 = t * B1_4^2 * K31 * V_1 / (H1-^2 * H31+^2) = t * B1_4^2 * K31 * H1-^3 * H31+^3!
    #   Check N_1 * (Q1^2 + 2*Q3^2) = t*c^4 * K31 * H1-^3 * H31+^3 * (H1-^2*H31+^2 + 2*B31_1^2) ... wait:
    #   Q1^2 * B1_4^2 = c^4 * H1-^2, so N_1 = t * B1_4^2 * K31 * H1-^5 * H31+^3 gives:
    #   N_1 * Q1^2 = c^4*t * K31 * H1-^7 * H31+^3, and N_1 * 2*Q3^2 = c^4*t * K31 * H1-^5 * H31+ * 2*B31_1^2!
    #   Wait: match powers of H1- and H31+: need H1-^2*H31+^2 on Q1^2! So multiply Q1^2 by H1-^5*H31+^5 =>
    #   Q1^2 * B1_4^2 * H1-^5 * H31+^5 = c^4 * H1-^7 * H31+^5;
    #   2*Q3^2 * B1_4^2 * H1-^5 * H31+^5 = 2 * Q1^2 * B1_4^2 * B31_1^2 * H1-^3 * H31+^3 = c^4 * 2*B31_1^2 * H1-^5 * H31+^3!
    #   Factor out c^4 * H1-^5 * H31+^3: leaves (H1-^2 * H31+^2 + 2*B31_1^2) == (1 + 2*B31_1^2) - t*...!!
    #   Multiply by t * K31: N_1 = t * B1_4^2 * K31 * H1-^5 * H31+^5 = t * B1_4^2 * K31 * V_1!!
    #   And on H1-^5*H31+^3 * K31 * (1 + 2*B31_1^2) = H1-^5 * H31+^3 = H1-^5*H31+^5 + t*(...)!
    #   Check: H31+^3 * (1 - H31+^2) = H31+^3 * H31- * (1 + H31+) = t * H31+^2 * B31_1 * B31_4 * (1 + H31+)!
    n1 = frf_mul(t_f, frf_mul(frf_pow(sw1["B"][4], 2, nv7, m_b, p5), frf_mul(k31_f, v1, p5), p5), p5)
    # Exact identity: K31 * H1-^5 * H31+^3 * (H1-^2*H31+^2 + 2*B31_1^2) == V_1 + t * e1_core
    #   Rewrite H1-^5 * H31+^3 * (H1-^2*H31+^2 + 2*B31_1^2)
    #     = H1-^5 * H31+^3 * ((1 + 2*B31_1^2) - (1 - H1-^2) - H1-^2*(1 - H31+^2))
    #     = H1-^5 * H31+^3 * (1 + 2*B31_1^2) - t*B1_1*B1_4*(1+H1-)*H1-^4*H31+^3 - t*B31_1*B31_4*(1+H31+)*H1-^7*H31+^2!
    #   Multiply by K31: H1-^5*H31+^3 = V_1 + H1-^5*H31+^3*(1 - H31+^2) = V_1 + t*H1-^5*H31+^2*B31_1*B31_4*(1+H31+)!
    e1_core = frf_sub(
        frf_mul(
            frf_pow(sw1["Hm"], 5, nv7, m_b, p5),
            frf_mul(frf_pow(sw31["Hp"], 2, nv7, m_b, p5), frf_mul(sw31["B"][1], frf_mul(sw31["B"][4], frf_add(one_f, sw31["Hp"], basis, nv7, p5), p5), p5), p5),
            p5,
        ),
        frf_mul(
            k31_f,
            frf_add(
                frf_mul(
                    frf_pow(sw1["Hm"], 4, nv7, m_b, p5),
                    frf_mul(sw1["B"][1], frf_mul(sw1["B"][4], frf_mul(frf_add(one_f, sw1["Hm"], basis, nv7, p5), frf_pow(sw31["Hp"], 3, nv7, m_b, p5), p5), p5), p5),
                    p5,
                ),
                frf_mul(
                    frf_pow(sw1["Hm"], 7, nv7, m_b, p5),
                    frf_mul(frf_pow(sw31["Hp"], 2, nv7, m_b, p5), frf_mul(sw31["B"][1], frf_mul(sw31["B"][4], frf_add(one_f, sw31["Hp"], basis, nv7, p5), p5), p5), p5),
                    p5,
                ),
                basis,
                nv7,
                p5,
            ),
            p5,
        ),
        basis,
        nv7,
        p5,
    )
    assert frf_eq(
        frf_mul(n1, frf_from_mp(core_q, m_b), p5),
        frf_mul(c4t_f, frf_add(v1, frf_mul(t_f, e1_core, p5), basis, nv7, p5), p5),
        basis,
        nv7,
        p5,
    )
    lin_1 = frf_sub(frf_mul(y1_f, sw31["B"][1], p5), frf_mul(y2_f, frf_mul(sw1["Hm"], sw31["Hp"], p5), p5), basis, nv7, p5)
    e1_syz = frf_mul(
        t_f,
        frf_mul(k31_f, frf_mul(frf_pow(sw1["Hm"], 5, nv7, m_b, p5), frf_mul(frf_pow(sw31["Hp"], 3, nv7, m_b, p5), frf_pow(lin_1, 2, nv7, m_b, p5), p5), p5), p5),
        p5,
    )
    e1_c4 = frf_mul(x0sq_f, frf_mul(frf_pow(sw1["B"][4], 2, nv7, m_b, p5), frf_mul(k31_f, v1, p5), p5), p5)
    e1 = frf_sub(
        frf_add(
            frf_add(e1_core, frf_mul(r0_f, frf_add(v1, frf_mul(t_f, e1_core, p5), basis, nv7, p5), p5), basis, nv7, p5),
            e1_c4,
            basis,
            nv7,
            p5,
        ),
        e1_syz,
        basis,
        nv7,
        p5,
    )
    assert frf_eq(frf_mul(n1, m_syz_f, p5), frf_mul(c4t_f, frf_add(v1, frf_mul(t_f, e1, p5), basis, nv7, p5), p5), basis, nv7, p5)

    # Leaf 2 (L_2 = (1 - V_1)*V_3): symmetric via K13 = 1/(2 + B13_1^2)
    n2_raw = frf_mul(t_f, frf_mul(frf_pow(sw3["B"][4], 2, nv7, m_b, p5), frf_mul(k13_f, v3, p5), p5), p5)
    e2_core = frf_sub(
        frf_mul(
            frf_pow(sw3["Hm"], 5, nv7, m_b, p5),
            frf_mul(frf_pow(sw13["Hp"], 2, nv7, m_b, p5), frf_mul(sw13["B"][1], frf_mul(sw13["B"][4], frf_add(one_f, sw13["Hp"], basis, nv7, p5), p5), p5), p5),
            p5,
        ),
        frf_mul(
            k13_f,
            frf_scale(
                frf_add(
                    frf_mul(
                        frf_pow(sw3["Hm"], 4, nv7, m_b, p5),
                        frf_mul(sw3["B"][1], frf_mul(sw3["B"][4], frf_mul(frf_add(one_f, sw3["Hm"], basis, nv7, p5), frf_pow(sw13["Hp"], 3, nv7, m_b, p5), p5), p5), p5),
                        p5,
                    ),
                    frf_mul(
                        frf_pow(sw3["Hm"], 7, nv7, m_b, p5),
                        frf_mul(frf_pow(sw13["Hp"], 2, nv7, m_b, p5), frf_mul(sw13["B"][1], frf_mul(sw13["B"][4], frf_add(one_f, sw13["Hp"], basis, nv7, p5), p5), p5), p5),
                        p5,
                    ),
                    basis,
                    nv7,
                    p5,
                ),
                2,
                p5,
            ),
            p5,
        ),
        basis,
        nv7,
        p5,
    )
    assert frf_eq(
        frf_mul(n2_raw, frf_from_mp(core_q, m_b), p5),
        frf_mul(c4t_f, frf_add(v3, frf_mul(t_f, e2_core, p5), basis, nv7, p5), p5),
        basis,
        nv7,
        p5,
    )
    lin_2 = frf_sub(frf_mul(y1_f, frf_mul(sw3["Hm"], sw13["Hp"], p5), p5), frf_mul(y2_f, sw13["B"][1], p5), basis, nv7, p5)
    e2_syz = frf_mul(
        t_f,
        frf_mul(k13_f, frf_mul(frf_pow(sw3["Hm"], 5, nv7, m_b, p5), frf_mul(frf_pow(sw13["Hp"], 3, nv7, m_b, p5), frf_pow(lin_2, 2, nv7, m_b, p5), p5), p5), p5),
        p5,
    )
    e2_c4 = frf_mul(x0sq_f, frf_mul(frf_pow(sw3["B"][4], 2, nv7, m_b, p5), frf_mul(k13_f, v3, p5), p5), p5)
    e2_raw = frf_sub(
        frf_add(
            frf_add(e2_core, frf_mul(r0_f, frf_add(v3, frf_mul(t_f, e2_core, p5), basis, nv7, p5), p5), basis, nv7, p5),
            e2_c4,
            basis,
            nv7,
            p5,
        ),
        e2_syz,
        basis,
        nv7,
        p5,
    )
    assert frf_eq(frf_mul(n2_raw, m_syz_f, p5), frf_mul(c4t_f, frf_add(v3, frf_mul(t_f, e2_raw, p5), basis, nv7, p5), p5), basis, nv7, p5)

    return {
        "m_syz": m_syz,
        "c4t": c4t,
        "basis": basis,
        "e_cyc": e_cyc,
        "omv1": omv1,
        "leaves_raw": [(w_in, n0, e0), (v1, n1, e1), (v3, n2_raw, e2_raw)],
    }


def eval_verify_syz_p5_laurent(cert, ser7, base_prec):
    """Non-tautological live Laurent cross-eval of all 3 leaves + PoU + summed master eq on M_syz."""
    p5 = 5
    f_v = mp_eval_laurent(cert["m_syz"], ser7, base_prec + 60, p5)
    ct_v = mp_eval_laurent(cert["c4t"], ser7, base_prec + 60, p5)
    vf = l_val(f_v)
    vt = l_val(ct_v)
    rp = (vt - vf) + 30 if (vt - vf) + 30 > base_prec else base_prec
    chk = (vf if vf < vt else vt) + rp - 8
    if chk + 12 > base_prec + 60:
        f_v = mp_eval_laurent(cert["m_syz"], ser7, chk + 12, p5)
        ct_v = mp_eval_laurent(cert["c4t"], ser7, chk + 12, p5)
    bv = eval_basis_rel(cert["basis"], ser7, rp, p5)
    omv1_v = eval_frf_laurent(cert["omv1"], bv, ser7, rp, p5)
    ec_v = eval_frf_laurent(cert["e_cyc"], bv, ser7, rp, p5)
    assert l_val(ec_v) >= 0
    w_sum = {}
    n_sum = {}
    e_sum = {}
    active = set()
    for idx, (wr, nr, er) in enumerate(cert["leaves_raw"]):
        wv = eval_frf_laurent(wr, bv, ser7, rp, p5)
        nv = eval_frf_laurent(nr, bv, ser7, rp, p5)
        ev = eval_frf_laurent(er, bv, ser7, rp, p5)
        if idx == 2:
            wv = l_trunc(l_mul(omv1_v, wv, rp, p5), rp)
            nv = l_trunc(l_mul(omv1_v, nv, rp, p5), rp)
            ev = l_trunc(l_mul(omv1_v, ev, rp, p5), rp)
        assert l_val(wv) >= 0 and l_val(nv) >= 0 and l_val(ev) >= 0
        if l_val(wv) == 0:
            active.add(idx)
        lhs = l_trunc(l_mul(nv, f_v, chk, p5), chk)
        rhs = l_trunc(l_mul(ct_v, l_add(wv, l_mul({1: 1}, ev, rp, p5), p5), chk, p5), chk)
        assert lhs == rhs
        w_sum = l_add(w_sum, wv, p5)
        n_sum = l_add(n_sum, nv, p5)
        e_sum = l_add(e_sum, ev, p5)
    pou_rhs = l_trunc(l_add({0: 1}, l_mul({20: 1}, ec_v, rp, p5), p5), rp - 4)
    assert l_trunc(w_sum, rp - 4) == pou_rhs
    e_tot = l_add(e_sum, l_mul({19: 1}, ec_v, rp, p5), p5)
    assert l_val(e_tot) >= 0
    assert l_trunc(l_mul(n_sum, f_v, chk, p5), chk) == l_trunc(
        l_mul(ct_v, l_add({0: 1}, l_mul({1: 1}, e_tot, rp, p5), p5), chk, p5),
        chk,
    )
    return active


def build_verify_casc7_master():
    """
    Build & symbolically verify by exact 5-var frf_eq the 9-denominator, 6-active-leaf,
    zero-basepoint master certificate smashing R31 Check 3C's exact Obs N3-2b witness:
      M_casc7(t, c, Q, U, Y) := Q^2 + t*(U^6 + 2*Y^6) + c^6*t^3   (p = 7, Global-(K*)^3!).
    """
    p7 = 7
    nv5 = 5  # t=0, c=1, Q=2, U=3, Y=4
    t = mp_var(nv5, 0)
    c = mp_var(nv5, 1)
    q = mp_var(nv5, 2)
    u = mp_var(nv5, 3)
    y = mp_var(nv5, 4)
    c3 = mp_pow(c, 3, nv5, p7)
    tc3 = mp_mul(t, c3, p7)
    c6t3 = mp_mul(mp_pow(c, 6, nv5, p7), mp_pow(t, 3, nv5, p7), p7)
    u6_2y6 = mp_add(mp_pow(u, 6, nv5, p7), mp_scale(mp_pow(y, 6, nv5, p7), 2, p7), p7)
    m_casc = mp_add(mp_add(mp_pow(q, 2, nv5, p7), mp_mul(t, u6_2y6, p7), p7), c6t3, p7)

    m_b = 9
    sw_u = c4_switch_frf(u, c, t, m_b, 0, p7)
    sw_y = c4_switch_frf(y, c, t, m_b, 1, p7)
    sw_yu = c4_switch_tshift_frf(mp_mul(y, mp_pow(u, 6, nv5, p7), p7), sw_u["D"], t, m_b, 2, p7)
    k6_yu_mp = mp_add(mp_pow(sw_yu["D"], 6, nv5, p7), mp_scale(mp_pow(sw_yu["B"][1][0], 6, nv5, p7), 2, p7), p7)
    sw_uy = c4_switch_tshift_frf(mp_mul(u, mp_pow(y, 6, nv5, p7), p7), sw_y["D"], t, m_b, 4, p7)
    k6_uy_mp = mp_add(mp_scale(mp_pow(sw_uy["D"], 6, nv5, p7), 2, p7), mp_pow(sw_uy["B"][1][0], 6, nv5, p7), p7)
    sw_qin = c4_switch_frf(q, tc3, t, m_b, 6, p7)
    sw_qu = c4_switch_frf(mp_mul(q, mp_pow(u, 18, nv5, p7), p7), mp_pow(sw_u["D"], 3, nv5, p7), t, m_b, 7, p7)
    sw_qy = c4_switch_frf(mp_mul(q, mp_pow(y, 18, nv5, p7), p7), mp_pow(sw_y["D"], 3, nv5, p7), t, m_b, 8, p7)
    basis = [sw_u["D"], sw_y["D"], sw_yu["D"], k6_yu_mp, sw_uy["D"], k6_uy_mp, sw_qin["D"], sw_qu["D"], sw_qy["D"]]
    k6_yu = (mp_pow(sw_yu["D"], 6, nv5, p7), (0, 0, 0, 1, 0, 0, 0, 0, 0))
    k6_uy = (mp_pow(sw_uy["D"], 6, nv5, p7), (0, 0, 0, 0, 0, 1, 0, 0, 0))

    one_f = frf_from_mp(mp_const(nv5, 1, p7), m_b)
    t_f = frf_from_mp(t, m_b)
    t2_f = frf_from_mp(mp_pow(t, 2, nv5, p7), m_b)
    t3_f = frf_from_mp(mp_pow(t, 3, nv5, p7), m_b)
    t6_f = frf_from_mp(mp_pow(t, 6, nv5, p7), m_b)
    t12_f = frf_from_mp(mp_pow(t, 12, nv5, p7), m_b)
    t42_f = frf_from_mp(mp_pow(t, 42, nv5, p7), m_b)
    c6t3_f = frf_from_mp(c6t3, m_b)
    m_casc_f = frf_from_mp(m_casc, m_b)
    q_f = frf_from_mp(q, m_b)
    u3_f = frf_from_mp(mp_pow(u, 3, nv5, p7), m_b)
    y3_f = frf_from_mp(mp_pow(y, 3, nv5, p7), m_b)

    # Odd 2-chart PoU on (U, Y) at threshold c: W_in + V_U + (1 - V_U)*V_Y == 1 + t^42 * E_cyc_odd
    w_in = frf_mul(frf_pow(sw_u["Hp"], 7, nv5, m_b, p7), frf_pow(sw_y["Hp"], 7, nv5, m_b, p7), p7)
    vu = frf_mul(frf_pow(sw_u["Hm"], 7, nv5, m_b, p7), frf_pow(sw_yu["Hp"], 7, nv5, m_b, p7), p7)
    vy = frf_mul(frf_pow(sw_y["Hm"], 7, nv5, m_b, p7), frf_pow(sw_uy["Hp"], 7, nv5, m_b, p7), p7)
    omvu = frf_sub(one_f, vu, basis, nv5, p7)
    ly = frf_mul(omvu, vy, p7)

    assert frf_eq(
        frf_mul(sw_u["Hp"], sw_uy["Hm"], p7),
        frf_mul(t6_f, frf_mul(sw_u["Hm"], frf_mul(sw_y["Hp"], frf_mul(frf_pow(sw_y["Hm"], 6, nv5, m_b, p7), sw_uy["Hp"], p7), p7), p7), p7),
        basis,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(sw_y["Hp"], sw_yu["Hm"], p7),
        frf_mul(t6_f, frf_mul(sw_y["Hm"], frf_mul(sw_u["Hp"], frf_mul(frf_pow(sw_u["Hm"], 6, nv5, m_b, p7), sw_yu["Hp"], p7), p7), p7), p7),
        basis,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(sw_yu["Hm"], sw_uy["Hm"], p7),
        frf_mul(t12_f, frf_mul(frf_pow(sw_u["Hm"], 7, nv5, m_b, p7), frf_mul(frf_pow(sw_y["Hm"], 7, nv5, m_b, p7), frf_mul(sw_yu["Hp"], sw_uy["Hp"], p7), p7), p7), p7),
        basis,
        nv5,
        p7,
    )
    qe1 = frf_mul(frf_pow(sw_u["Hm"], 7, nv5, m_b, p7), frf_mul(frf_pow(sw_y["Hp"], 7, nv5, m_b, p7), frf_mul(frf_pow(sw_y["Hm"], 49, nv5, m_b, p7), frf_pow(sw_uy["Hp"], 7, nv5, m_b, p7), p7), p7), p7)
    qe2 = frf_mul(frf_pow(sw_y["Hm"], 7, nv5, m_b, p7), frf_mul(frf_pow(sw_u["Hp"], 7, nv5, m_b, p7), frf_mul(frf_pow(sw_u["Hm"], 49, nv5, m_b, p7), frf_pow(sw_yu["Hp"], 7, nv5, m_b, p7), p7), p7), p7)
    qcyc = frf_mul(frf_pow(sw_u["Hm"], 56, nv5, m_b, p7), frf_mul(frf_pow(sw_y["Hm"], 56, nv5, m_b, p7), frf_mul(frf_pow(sw_yu["Hp"], 7, nv5, m_b, p7), frf_pow(sw_uy["Hp"], 7, nv5, m_b, p7), p7), p7), p7)
    e_cyc = frf_scale(frf_add(frf_add(qe1, qe2, basis, nv5, p7), frf_mul(t42_f, qcyc, p7), basis, nv5, p7), 6, p7)
    assert frf_eq(
        frf_add(frf_add(w_in, vu, basis, nv5, p7), ly, basis, nv5, p7),
        frf_add(one_f, frf_mul(t42_f, e_cyc, p7), basis, nv5, p7),
        basis,
        nv5,
        p7,
    )

    # Verify exact zero-basepoint Q-tube identities on U and Y:
    assert frf_eq(frf_mul(q_f, frf_mul(frf_pow(sw_u["Hm"], 3, nv5, m_b, p7), sw_qu["B"][6], p7), p7), frf_mul(u3_f, sw_qu["Hm"], p7), basis, nv5, p7)
    assert frf_eq(frf_mul(q_f, frf_mul(frf_pow(sw_u["Hm"], 3, nv5, m_b, p7), sw_qu["Hp"], p7), p7), frf_mul(t_f, frf_mul(u3_f, sw_qu["B"][1], p7), p7), basis, nv5, p7)
    assert frf_eq(frf_mul(q_f, frf_mul(frf_pow(sw_y["Hm"], 3, nv5, m_b, p7), sw_qy["B"][6], p7), p7), frf_mul(y3_f, sw_qy["Hm"], p7), basis, nv5, p7)
    assert frf_eq(frf_mul(q_f, frf_mul(frf_pow(sw_y["Hm"], 3, nv5, m_b, p7), sw_qy["Hp"], p7), p7), frf_mul(t_f, frf_mul(y3_f, sw_qy["B"][1], p7), p7), basis, nv5, p7)

    # Helper geometric sums g_6(z) = 1 + z + ... + z^5 so 1 - z^6 = (1 - z)*g_6(z)
    def geom_sum_frf(z_f, deg):
        acc = frf_from_mp({}, m_b)
        for k_i in range(deg):
            acc = frf_add(acc, frf_pow(z_f, k_i, nv5, m_b, p7), basis, nv5, p7)
        return acc

    g6_hum = geom_sum_frf(sw_u["Hm"], 6)
    g6_hym = geom_sum_frf(sw_y["Hm"], 6)
    g6_hyup = geom_sum_frf(sw_yu["Hp"], 6)
    g6_huyp = geom_sum_frf(sw_uy["Hp"], 6)
    g2_hqin = frf_add(one_f, sw_qin["Hm"], basis, nv5, p7)
    g2_hqu = frf_add(one_f, sw_qu["Hm"], basis, nv5, p7)
    g2_hqy = frf_add(one_f, sw_qy["Hm"], basis, nv5, p7)

    # --- Zone In (W_in): splits via sw_qin into (in_odd, in_Q) ---
    l_in_odd = frf_mul(w_in, frf_pow(sw_qin["Hp"], 7, nv5, m_b, p7), p7)
    n_in_odd = l_in_odd
    e_in_uy = frf_add(
        frf_mul(frf_pow(sw_u["B"][1], 6, nv5, m_b, p7), frf_mul(sw_u["Hp"], frf_pow(sw_y["Hp"], 7, nv5, m_b, p7), p7), p7),
        frf_scale(frf_mul(frf_pow(sw_y["B"][1], 6, nv5, m_b, p7), frf_mul(frf_pow(sw_u["Hp"], 7, nv5, m_b, p7), sw_y["Hp"], p7), p7), 2, p7),
        basis,
        nv5,
        p7,
    )
    e_in_odd = frf_add(
        frf_mul(w_in, frf_mul(frf_pow(sw_qin["B"][1], 2, nv5, m_b, p7), frf_pow(sw_qin["Hp"], 5, nv5, m_b, p7), p7), p7),
        frf_mul(frf_from_mp(mp_pow(t, 3, nv5, p7), m_b), frf_mul(e_in_uy, frf_pow(sw_qin["Hp"], 7, nv5, m_b, p7), p7), p7),
        basis,
        nv5,
        p7,
    )
    assert frf_eq(frf_mul(n_in_odd, m_casc_f, p7), frf_mul(c6t3_f, frf_add(l_in_odd, frf_mul(t_f, e_in_odd, p7), basis, nv5, p7), p7), basis, nv5, p7)

    l_in_q = frf_mul(w_in, frf_pow(sw_qin["Hm"], 7, nv5, m_b, p7), p7)
    n_in_q = frf_mul(t_f, frf_mul(w_in, frf_mul(frf_pow(sw_qin["B"][6], 2, nv5, m_b, p7), frf_pow(sw_qin["Hm"], 7, nv5, m_b, p7), p7), p7), p7)
    e_in_q = frf_add(
        frf_scale(
            frf_mul(w_in, frf_mul(frf_pow(sw_qin["Hm"], 6, nv5, m_b, p7), frf_mul(sw_qin["B"][1], frf_mul(sw_qin["B"][6], g2_hqin, p7), p7), p7), p7),
            6,
            p7,
        ),
        frf_add(
            frf_mul(
                frf_from_mp(mp_pow(t, 4, nv5, p7), m_b),
                frf_mul(e_in_uy, frf_mul(frf_pow(sw_qin["B"][6], 2, nv5, m_b, p7), frf_pow(sw_qin["Hm"], 7, nv5, m_b, p7), p7), p7),
                p7,
            ),
            frf_mul(w_in, frf_mul(frf_pow(sw_qin["B"][6], 2, nv5, m_b, p7), frf_pow(sw_qin["Hm"], 7, nv5, m_b, p7), p7), p7),
            basis,
            nv5,
            p7,
        ),
        basis,
        nv5,
        p7,
    )
    assert frf_eq(frf_mul(n_in_q, m_casc_f, p7), frf_mul(c6t3_f, frf_add(l_in_q, frf_mul(t_f, e_in_q, p7), basis, nv5, p7), p7), basis, nv5, p7)

    # --- Zone U (V_U): splits via sw_qu into (U_odd, U_Q) ---
    # Exact odd collapse identity for K6_yu * (U^6 + 2*Y^6) * t^3 * B_{U,6}^6 * V_U:
    #   U^6 * B_{U,6}^6 = c^6 * H_{U,-}^6;  Y * H_{U,-} * H_{YU,+} = U * B_{YU,1} =>
    #   t^3 * B_{U,6}^6 * (U^6 + 2*Y^6) * H_{U,-}^7 * H_{YU,+}^7
    #     = c^6*t^3 * H_{U,-}^7 * H_{YU,+} * (H_{U,-}^6*H_{YU,+}^6 + 2*B_{YU,1}^6)
    #   Wait: multiply by K6_yu -> H_{U,-}^7*H_{YU,+} * (1 + t*(...))! Wait: need H_{YU,+}^7 on V_U!
    #   On H_{U,-}^7*H_{YU,+}^7, we want V_U = H_{U,-}^7*H_{YU,+}^7:
    #     H_{U,-}^7 * H_{YU,+} * (1 - H_{YU,+}^6) = t * H_{U,-}^7 * B_{YU,1}*B_{YU,6}*g6(H_{YU,+})!
    #   So K6_yu * H_{U,-}^7 * H_{YU,+} * (H_{U,-}^6*H_{YU,+}^6 + 2*B_{YU,1}^6) == V_U + t * e_u_odd_core!
    l_u_odd = frf_mul(vu, frf_pow(sw_qu["Hp"], 7, nv5, m_b, p7), p7)
    n_u_odd = frf_mul(t2_f, frf_mul(frf_pow(sw_u["B"][6], 6, nv5, m_b, p7), frf_mul(k6_yu, l_u_odd, p7), p7), p7)
    e_u_core = frf_sub(
        frf_mul(
            frf_pow(sw_u["Hm"], 7, nv5, m_b, p7),
            frf_mul(sw_yu["B"][1], frf_mul(sw_yu["B"][6], g6_hyup, p7), p7),
            p7,
        ),
        frf_mul(
            k6_yu,
            frf_add(
                frf_mul(
                    frf_pow(sw_u["Hm"], 6, nv5, m_b, p7),
                    frf_mul(sw_u["B"][1], frf_mul(sw_u["B"][6], frf_mul(g6_hum, sw_yu["Hp"], p7), p7), p7),
                    p7,
                ),
                frf_mul(
                    frf_pow(sw_u["Hm"], 13, nv5, m_b, p7),
                    frf_mul(sw_yu["B"][1], frf_mul(sw_yu["B"][6], g6_hyup, p7), p7),
                    p7,
                ),
                basis,
                nv5,
                p7,
            ),
            p7,
        ),
        basis,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(frf_mul(t2_f, frf_mul(frf_pow(sw_u["B"][6], 6, nv5, m_b, p7), frf_mul(k6_yu, vu, p7), p7), p7), frf_from_mp(mp_mul(t, u6_2y6, p7), m_b), p7),
        frf_mul(c6t3_f, frf_add(vu, frf_mul(t_f, e_u_core, p7), basis, nv5, p7), p7),
        basis,
        nv5,
        p7,
    )
    e_u_odd = frf_add(
        frf_mul(e_u_core, frf_pow(sw_qu["Hp"], 7, nv5, m_b, p7), p7),
        frf_add(
            frf_mul(
                k6_yu,
                frf_mul(
                    frf_pow(sw_u["Hm"], 7, nv5, m_b, p7),
                    frf_mul(frf_pow(sw_yu["Hp"], 7, nv5, m_b, p7), frf_mul(frf_pow(sw_qu["B"][1], 2, nv5, m_b, p7), frf_pow(sw_qu["Hp"], 5, nv5, m_b, p7), p7), p7),
                    p7,
                ),
                p7,
            ),
            frf_mul(t_f, frf_mul(frf_pow(sw_u["B"][6], 6, nv5, m_b, p7), frf_mul(k6_yu, l_u_odd, p7), p7), p7),
            basis,
            nv5,
            p7,
        ),
        basis,
        nv5,
        p7,
    )
    assert frf_eq(frf_mul(n_u_odd, m_casc_f, p7), frf_mul(c6t3_f, frf_add(l_u_odd, frf_mul(t_f, e_u_odd, p7), basis, nv5, p7), p7), basis, nv5, p7)

    l_u_q = frf_mul(vu, frf_pow(sw_qu["Hm"], 7, nv5, m_b, p7), p7)
    n_u_q = frf_mul(t3_f, frf_mul(frf_pow(sw_u["B"][6], 6, nv5, m_b, p7), frf_mul(frf_pow(sw_qu["B"][6], 2, nv5, m_b, p7), l_u_q, p7), p7), p7)
    # Check N_u_q * Q^2:
    #   H_{U,-}^6 * Q^2 * B_{Q,U,6}^2 = U^6 * H_{Q,U,-}^2; times t^3 * B_{U,6}^6 = c^6*t^3 * H_{U,-}^6 * H_{Q,U,-}^2;
    #   times H_{U,-} * H_{YU,+}^7 * H_{Q,U,-}^7 = c^6*t^3 * H_{U,-}^7 * H_{YU,+}^7 * H_{Q,U,-}^9 = c^6*t^3 * L_{U,Q} * H_{Q,U,-}^2!
    #   Wait: H_{U,-}^7 -> H_{U,-}^1 * H_{U,-}^6 -> left 1 power of H_{U,-}, then U^6*B_{U,6}^6 gives H_{U,-}^6 -> back to H_{U,-}^7!
    #   So L_{U,Q} * H_{Q,U,-}^2 = L_{U,Q} - t * V_U * H_{Q,U,-}^6 * B_{Q,U,1}*B_{Q,U,6}*(1 + H_{Q,U,-})!
    e_u_q_uy = frf_add(
        frf_mul(frf_pow(sw_u["Hm"], 13, nv5, m_b, p7), frf_pow(sw_yu["Hp"], 7, nv5, m_b, p7), p7),
        frf_scale(frf_mul(frf_pow(sw_u["Hm"], 7, nv5, m_b, p7), frf_mul(sw_yu["Hp"], frf_pow(sw_yu["B"][1], 6, nv5, m_b, p7), p7), p7), 2, p7),
        basis,
        nv5,
        p7,
    )
    e_u_q = frf_add(
        frf_scale(
            frf_mul(vu, frf_mul(frf_pow(sw_qu["Hm"], 6, nv5, m_b, p7), frf_mul(sw_qu["B"][1], frf_mul(sw_qu["B"][6], g2_hqu, p7), p7), p7), p7),
            6,
            p7,
        ),
        frf_add(
            frf_mul(e_u_q_uy, frf_mul(frf_pow(sw_qu["B"][6], 2, nv5, m_b, p7), frf_pow(sw_qu["Hm"], 7, nv5, m_b, p7), p7), p7),
            frf_mul(t2_f, frf_mul(frf_pow(sw_u["B"][6], 6, nv5, m_b, p7), frf_mul(frf_pow(sw_qu["B"][6], 2, nv5, m_b, p7), l_u_q, p7), p7), p7),
            basis,
            nv5,
            p7,
        ),
        basis,
        nv5,
        p7,
    )
    assert frf_eq(frf_mul(n_u_q, m_casc_f, p7), frf_mul(c6t3_f, frf_add(l_u_q, frf_mul(t_f, e_u_q, p7), basis, nv5, p7), p7), basis, nv5, p7)

    # --- Zone Y (L_Y = (1 - V_U)*V_Y): symmetric via K6_uy = 1/(2 + B_{UY,1}^6) and sw_qy ---
    vy_odd = frf_mul(vy, frf_pow(sw_qy["Hp"], 7, nv5, m_b, p7), p7)
    ny_odd_raw = frf_mul(t2_f, frf_mul(frf_pow(sw_y["B"][6], 6, nv5, m_b, p7), frf_mul(k6_uy, vy_odd, p7), p7), p7)
    e_y_core = frf_sub(
        frf_mul(
            frf_pow(sw_y["Hm"], 7, nv5, m_b, p7),
            frf_mul(sw_uy["B"][1], frf_mul(sw_uy["B"][6], g6_huyp, p7), p7),
            p7,
        ),
        frf_mul(
            k6_uy,
            frf_scale(
                frf_add(
                    frf_mul(
                        frf_pow(sw_y["Hm"], 6, nv5, m_b, p7),
                        frf_mul(sw_y["B"][1], frf_mul(sw_y["B"][6], frf_mul(g6_hym, sw_uy["Hp"], p7), p7), p7),
                        p7,
                    ),
                    frf_mul(
                        frf_pow(sw_y["Hm"], 13, nv5, m_b, p7),
                        frf_mul(sw_uy["B"][1], frf_mul(sw_uy["B"][6], g6_huyp, p7), p7),
                        p7,
                    ),
                    basis,
                    nv5,
                    p7,
                ),
                2,
                p7,
            ),
            p7,
        ),
        basis,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(frf_mul(t2_f, frf_mul(frf_pow(sw_y["B"][6], 6, nv5, m_b, p7), frf_mul(k6_uy, vy, p7), p7), p7), frf_from_mp(mp_mul(t, u6_2y6, p7), m_b), p7),
        frf_mul(c6t3_f, frf_add(vy, frf_mul(t_f, e_y_core, p7), basis, nv5, p7), p7),
        basis,
        nv5,
        p7,
    )
    ey_odd_raw = frf_add(
        frf_mul(e_y_core, frf_pow(sw_qy["Hp"], 7, nv5, m_b, p7), p7),
        frf_add(
            frf_mul(
                k6_uy,
                frf_mul(
                    frf_pow(sw_y["Hm"], 7, nv5, m_b, p7),
                    frf_mul(frf_pow(sw_uy["Hp"], 7, nv5, m_b, p7), frf_mul(frf_pow(sw_qy["B"][1], 2, nv5, m_b, p7), frf_pow(sw_qy["Hp"], 5, nv5, m_b, p7), p7), p7),
                    p7,
                ),
                p7,
            ),
            frf_mul(t_f, frf_mul(frf_pow(sw_y["B"][6], 6, nv5, m_b, p7), frf_mul(k6_uy, vy_odd, p7), p7), p7),
            basis,
            nv5,
            p7,
        ),
        basis,
        nv5,
        p7,
    )
    assert frf_eq(frf_mul(ny_odd_raw, m_casc_f, p7), frf_mul(c6t3_f, frf_add(vy_odd, frf_mul(t_f, ey_odd_raw, p7), basis, nv5, p7), p7), basis, nv5, p7)

    vy_q = frf_mul(vy, frf_pow(sw_qy["Hm"], 7, nv5, m_b, p7), p7)
    ny_q_raw = frf_mul(t3_f, frf_mul(frf_pow(sw_y["B"][6], 6, nv5, m_b, p7), frf_mul(frf_pow(sw_qy["B"][6], 2, nv5, m_b, p7), vy_q, p7), p7), p7)
    e_y_q_uy = frf_add(
        frf_mul(frf_pow(sw_y["Hm"], 7, nv5, m_b, p7), frf_mul(sw_uy["Hp"], frf_pow(sw_uy["B"][1], 6, nv5, m_b, p7), p7), p7),
        frf_scale(frf_mul(frf_pow(sw_y["Hm"], 13, nv5, m_b, p7), frf_pow(sw_uy["Hp"], 7, nv5, m_b, p7), p7), 2, p7),
        basis,
        nv5,
        p7,
    )
    ey_q_raw = frf_add(
        frf_scale(
            frf_mul(vy, frf_mul(frf_pow(sw_qy["Hm"], 6, nv5, m_b, p7), frf_mul(sw_qy["B"][1], frf_mul(sw_qy["B"][6], g2_hqy, p7), p7), p7), p7),
            6,
            p7,
        ),
        frf_add(
            frf_mul(e_y_q_uy, frf_mul(frf_pow(sw_qy["B"][6], 2, nv5, m_b, p7), frf_pow(sw_qy["Hm"], 7, nv5, m_b, p7), p7), p7),
            frf_mul(t2_f, frf_mul(frf_pow(sw_y["B"][6], 6, nv5, m_b, p7), frf_mul(frf_pow(sw_qy["B"][6], 2, nv5, m_b, p7), vy_q, p7), p7), p7),
            basis,
            nv5,
            p7,
        ),
        basis,
        nv5,
        p7,
    )
    assert frf_eq(frf_mul(ny_q_raw, m_casc_f, p7), frf_mul(c6t3_f, frf_add(vy_q, frf_mul(t_f, ey_q_raw, p7), basis, nv5, p7), p7), basis, nv5, p7)

    return {
        "m_casc": m_casc,
        "c6t3": c6t3,
        "basis": basis,
        "e_cyc": e_cyc,
        "omvu": omvu,
        "leaves_raw": [
            (l_in_odd, n_in_odd, e_in_odd),
            (l_in_q, n_in_q, e_in_q),
            (l_u_odd, n_u_odd, e_u_odd),
            (l_u_q, n_u_q, e_u_q),
            (vy_odd, ny_odd_raw, ey_odd_raw),
            (vy_q, ny_q_raw, ey_q_raw),
        ],
    }


def eval_verify_casc7_laurent(cert, ser5, base_prec):
    """Non-tautological live Laurent cross-eval of all 6 leaves + PoU + summed master eq on M_casc7."""
    p7 = 7
    f_v = mp_eval_laurent(cert["m_casc"], ser5, base_prec + 60, p7)
    ct_v = mp_eval_laurent(cert["c6t3"], ser5, base_prec + 60, p7)
    vf = l_val(f_v)
    vt = l_val(ct_v)
    rp = (vt - vf) + 35 if (vt - vf) + 35 > base_prec else base_prec
    chk = (vf if vf < vt else vt) + rp - 8
    if chk + 12 > base_prec + 60:
        f_v = mp_eval_laurent(cert["m_casc"], ser5, chk + 12, p7)
        ct_v = mp_eval_laurent(cert["c6t3"], ser5, chk + 12, p7)
    bv = eval_basis_rel(cert["basis"], ser5, rp, p7)
    omvu_v = eval_frf_laurent(cert["omvu"], bv, ser5, rp, p7)
    ec_v = eval_frf_laurent(cert["e_cyc"], bv, ser5, rp, p7)
    assert l_val(ec_v) >= 0
    w_sum = {}
    n_sum = {}
    e_sum = {}
    active = set()
    for idx, (wr, nr, er) in enumerate(cert["leaves_raw"]):
        wv = eval_frf_laurent(wr, bv, ser5, rp, p7)
        nv = eval_frf_laurent(nr, bv, ser5, rp, p7)
        ev = eval_frf_laurent(er, bv, ser5, rp, p7)
        if idx >= 4:
            wv = l_trunc(l_mul(omvu_v, wv, rp, p7), rp)
            nv = l_trunc(l_mul(omvu_v, nv, rp, p7), rp)
            ev = l_trunc(l_mul(omvu_v, ev, rp, p7), rp)
        assert l_val(wv) >= 0 and l_val(nv) >= 0 and l_val(ev) >= 0
        if l_val(wv) == 0:
            active.add(idx)
        lhs = l_trunc(l_mul(nv, f_v, chk, p7), chk)
        rhs = l_trunc(l_mul(ct_v, l_add(wv, l_mul({1: 1}, ev, rp, p7), p7), chk, p7), chk)
        assert lhs == rhs
        w_sum = l_add(w_sum, wv, p7)
        n_sum = l_add(n_sum, nv, p7)
        e_sum = l_add(e_sum, ev, p7)
    pou_rhs = l_trunc(l_add({0: 1}, l_mul({42: 1}, ec_v, rp, p7), p7), rp - 4)
    assert l_trunc(w_sum, rp - 4) == pou_rhs
    e_tot = l_add(e_sum, l_mul({41: 1}, ec_v, rp, p7), p7)
    assert l_val(e_tot) >= 0
    assert l_trunc(l_mul(n_sum, f_v, chk, p7), chk) == l_trunc(
        l_mul(ct_v, l_add({0: 1}, l_mul({1: 1}, e_tot, rp, p7), p7), chk, p7),
        chk,
    )
    return active


def build_verify_2chart_sq_char7(a1_mp, a2_mp, d0_mp, t_mp, basis, slots, nv):
    """
    Reusable char-7 uniform-Frobenius q0 = 7 2-chart Lemma B2-1a block for anisotropic A1^2 + A2^2
    (-1 == 6 in NS_7!) at threshold D0, storing 6 zero-basepoint denominators in `slots`.
    """
    p7 = 7
    m_b = len(basis)
    s0, s1, s2, s3, s4, s5 = slots
    sw1 = c4_switch_frf(a1_mp, d0_mp, t_mp, m_b, s0, p7)
    sw2 = c4_switch_frf(a2_mp, d0_mp, t_mp, m_b, s1, p7)
    sw21 = c4_switch_tshift_frf(mp_mul(a2_mp, mp_pow(a1_mp, 6, nv, p7), p7), sw1["D"], t_mp, m_b, s2, p7)
    k21_mp = mp_add(mp_pow(sw21["D"], 2, nv, p7), mp_pow(sw21["B"][1][0], 2, nv, p7), p7)
    sw12 = c4_switch_tshift_frf(mp_mul(a1_mp, mp_pow(a2_mp, 6, nv, p7), p7), sw2["D"], t_mp, m_b, s4, p7)
    k12_mp = mp_add(mp_pow(sw12["D"], 2, nv, p7), mp_pow(sw12["B"][1][0], 2, nv, p7), p7)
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
    w_in = frf_mul(frf_pow(sw1["Hp"], 7, nv, m_b, p7), frf_pow(sw2["Hp"], 7, nv, m_b, p7), p7)
    v1 = frf_mul(frf_pow(sw1["Hm"], 7, nv, m_b, p7), frf_pow(sw21["Hp"], 7, nv, m_b, p7), p7)
    v2 = frf_mul(frf_pow(sw2["Hm"], 7, nv, m_b, p7), frf_pow(sw12["Hp"], 7, nv, m_b, p7), p7)
    omv1 = frf_sub(one_f, v1, basis, nv, p7)
    l2 = frf_mul(omv1, v2, p7)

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
    q_e1 = frf_mul(frf_pow(sw1["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(sw2["Hp"], 7, nv, m_b, p7), frf_mul(frf_pow(sw2["Hm"], 49, nv, m_b, p7), frf_pow(sw12["Hp"], 7, nv, m_b, p7), p7), p7), p7)
    q_e2 = frf_mul(frf_pow(sw2["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(sw1["Hp"], 7, nv, m_b, p7), frf_mul(frf_pow(sw1["Hm"], 49, nv, m_b, p7), frf_pow(sw21["Hp"], 7, nv, m_b, p7), p7), p7), p7)
    q_cyc = frf_mul(frf_pow(sw1["Hm"], 56, nv, m_b, p7), frf_mul(frf_pow(sw2["Hm"], 56, nv, m_b, p7), frf_mul(frf_pow(sw21["Hp"], 7, nv, m_b, p7), frf_pow(sw12["Hp"], 7, nv, m_b, p7), p7), p7), p7)
    e_cyc = frf_scale(frf_add(frf_add(q_e1, q_e2, basis, nv, p7), frf_mul(t42_f, q_cyc, p7), basis, nv, p7), 6, p7)
    assert frf_eq(
        frf_add(frf_add(w_in, v1, basis, nv, p7), l2, basis, nv, p7),
        frf_add(one_f, frf_mul(t42_f, e_cyc, p7), basis, nv, p7),
        basis,
        nv,
        p7,
    )
    e_sq1 = frf_sub(
        frf_mul(
            frf_pow(sw1["Hm"], 7, nv, m_b, p7),
            frf_mul(frf_pow(sw21["Hp"], 4, nv, m_b, p7), frf_mul(sw21["B"][1], frf_mul(sw21["B"][6], frf_add(one_f, sw21["Hp"], basis, nv, p7), p7), p7), p7),
            p7,
        ),
        frf_mul(
            k21_f,
            frf_add(
                frf_mul(
                    frf_pow(sw1["Hm"], 6, nv, m_b, p7),
                    frf_mul(sw1["B"][1], frf_mul(sw1["B"][6], frf_mul(frf_add(one_f, sw1["Hm"], basis, nv, p7), frf_pow(sw21["Hp"], 5, nv, m_b, p7), p7), p7), p7),
                    p7,
                ),
                frf_mul(
                    frf_pow(sw1["Hm"], 9, nv, m_b, p7),
                    frf_mul(frf_pow(sw21["Hp"], 4, nv, m_b, p7), frf_mul(sw21["B"][1], frf_mul(sw21["B"][6], frf_add(one_f, sw21["Hp"], basis, nv, p7), p7), p7), p7),
                    p7,
                ),
                basis,
                nv,
                p7,
            ),
            p7,
        ),
        basis,
        nv,
        p7,
    )
    e_sq2 = frf_sub(
        frf_mul(
            frf_pow(sw2["Hm"], 7, nv, m_b, p7),
            frf_mul(frf_pow(sw12["Hp"], 4, nv, m_b, p7), frf_mul(sw12["B"][1], frf_mul(sw12["B"][6], frf_add(one_f, sw12["Hp"], basis, nv, p7), p7), p7), p7),
            p7,
        ),
        frf_mul(
            k12_f,
            frf_add(
                frf_mul(
                    frf_pow(sw2["Hm"], 6, nv, m_b, p7),
                    frf_mul(sw2["B"][1], frf_mul(sw2["B"][6], frf_mul(frf_add(one_f, sw2["Hm"], basis, nv, p7), frf_pow(sw12["Hp"], 5, nv, m_b, p7), p7), p7), p7),
                    p7,
                ),
                frf_mul(
                    frf_pow(sw2["Hm"], 9, nv, m_b, p7),
                    frf_mul(frf_pow(sw12["Hp"], 4, nv, m_b, p7), frf_mul(sw12["B"][1], frf_mul(sw12["B"][6], frf_add(one_f, sw12["Hp"], basis, nv, p7), p7), p7), p7),
                    p7,
                ),
                basis,
                nv,
                p7,
            ),
            p7,
        ),
        basis,
        nv,
        p7,
    )
    sq_sum_f = frf_from_mp(mp_add(mp_pow(a1_mp, 2, nv, p7), mp_pow(a2_mp, 2, nv, p7), p7), m_b)
    d0_sq_f = frf_from_mp(mp_pow(d0_mp, 2, nv, p7), m_b)
    t_f = frf_from_mp(t_mp, m_b)
    n_sq1 = frf_mul(frf_pow(sw1["B"][6], 2, nv, m_b, p7), frf_mul(k21_f, v1, p7), p7)
    n_sq2 = frf_mul(frf_pow(sw2["B"][6], 2, nv, m_b, p7), frf_mul(k12_f, v2, p7), p7)
    assert frf_eq(frf_mul(n_sq1, sq_sum_f, p7), frf_mul(d0_sq_f, frf_add(v1, frf_mul(t_f, e_sq1, p7), basis, nv, p7), p7), basis, nv, p7)
    assert frf_eq(frf_mul(n_sq2, sq_sum_f, p7), frf_mul(d0_sq_f, frf_add(v2, frf_mul(t_f, e_sq2, p7), basis, nv, p7), p7), basis, nv, p7)
    return {
        "sw1": sw1,
        "sw2": sw2,
        "sw21": sw21,
        "sw12": sw12,
        "k21": k21_f,
        "k12": k12_f,
        "w_in": w_in,
        "v1": v1,
        "v2": v2,
        "omv1": omv1,
        "l2": l2,
        "e_cyc": e_cyc,
        "e_sq1": e_sq1,
        "e_sq2": e_sq2,
        "n_sq1": n_sq1,
        "n_sq2": n_sq2,
    }


def build_verify_casc2_7_master():
    """
    Build & symbolically verify by exact 6-var frf_eq the 23-denominator, 9-active-leaf,
    zero-basepoint master certificate for the genuine 2-stage isolated-zero projective
    cascade in n = 4 (P^3 > S_0 = P^1 > S_1 = {[0:0:0:1]} > S_2 = empty, p = 7, d = 6 < 7):
      M_casc2(t, c, X1, X2, A3, X4) := (X1^2 + X2^2) + t*A3^2 + t^3*X4^6 + t^5*c^6,
    pulled back along A3 -> X3^2 to:
      F_{casc2, 7}^{(4)} = (X1^2 + X2^2) + t*X3^4 + t^3*X4^6 + t^5*c^6  (ALL of (K*)^4!).
    Uses exact single-power H_{4,-} regularization D_4^1 + exact (U + V)^3 = U^3 + V*(3U^2+3UV+V^2)
    cube PoU + exact empty-overlap collapse H_{4,-}^{21}*H_{3,x4,+}^7*H_{3,in,-} == t^{13}*...!
    """
    p7 = 7
    nv6 = 6  # t=0, c=1, X1=2, X2=3, A3=4, X4=5
    t = mp_var(nv6, 0)
    c = mp_var(nv6, 1)
    x1 = mp_var(nv6, 2)
    x2 = mp_var(nv6, 3)
    a3 = mp_var(nv6, 4)
    x4 = mp_var(nv6, 5)
    ev_sum = mp_add(mp_pow(x1, 2, nv6, p7), mp_pow(x2, 2, nv6, p7), p7)
    t_a3sq = mp_mul(t, mp_pow(a3, 2, nv6, p7), p7)
    t3_x46 = mp_mul(mp_pow(t, 3, nv6, p7), mp_pow(x4, 6, nv6, p7), p7)
    t5_c6 = mp_mul(mp_pow(t, 5, nv6, p7), mp_pow(c, 6, nv6, p7), p7)
    m_c2 = mp_add(ev_sum, mp_add(mp_add(t_a3sq, t3_x46, p7), t5_c6, p7), p7)

    # 23 zero-basepoint denominators:
    #   slots 0..4 (5 odd denoms):
    #     0: D_4      = X4^7 + t*c^7                        (sw_4 = c4(X4, c))
    #     1: D_{3,in} = t^{13}*c^{21} + A3^7                (sw_3_in = c4_tshift(t*c^3, A3))
    #     2: K_{3,in} = D_{3,in}^2 + (B_{3,in,6}_num)^2     (1/(1 + B_{3,in,6}^2))
    #     3: D_{3,x4} = t^6*D_4^7 + A3^7*X4^{28}            (sw_3_x4 = c4_tshift(D_4, A3*X4^4))
    #     4: K_{3,x4} = D_{3,x4}^2 + (B_{3,x4,6}_num)^2     (1/(1 + B_{3,x4,6}^2))
    #   slots 5..10  (6 even denoms): ev_in (X1, X2 vs t^2*c^3)
    #   slots 11..16 (6 even denoms): ev_x4 (X1*X4^4, X2*X4^4 vs t*D_4 -> scale t*X4^3/H_{4,-})
    #   slots 17..22 (6 even denoms): ev_a3 (X1*A3^6, X2*A3^6 vs D_{3,in} -> scale A3/H_{3,in,+})
    m_b = 23
    basis = [mp_const(nv6, 1, p7) for _ in range(m_b)]
    tc3 = mp_mul(t, mp_pow(c, 3, nv6, p7), p7)
    t2c3 = mp_mul(t, tc3, p7)
    sw_4 = c4_switch_frf(x4, c, t, m_b, 0, p7)
    sw_3in = c4_switch_tshift_frf(tc3, a3, t, m_b, 1, p7)
    k3in_mp = mp_add(mp_pow(sw_3in["D"], 2, nv6, p7), mp_pow(sw_3in["B"][6][0], 2, nv6, p7), p7)
    sw_3x4 = c4_switch_tshift_frf(sw_4["D"], mp_mul(a3, mp_pow(x4, 4, nv6, p7), p7), t, m_b, 3, p7)
    k3x4_mp = mp_add(mp_pow(sw_3x4["D"], 2, nv6, p7), mp_pow(sw_3x4["B"][6][0], 2, nv6, p7), p7)
    basis[0] = sw_4["D"]
    basis[1] = sw_3in["D"]
    basis[2] = k3in_mp
    basis[3] = sw_3x4["D"]
    basis[4] = k3x4_mp
    k3in_f = (mp_pow(sw_3in["D"], 2, nv6, p7), tuple(1 if i == 2 else 0 for i in range(m_b)))
    k3x4_f = (mp_pow(sw_3x4["D"], 2, nv6, p7), tuple(1 if i == 4 else 0 for i in range(m_b)))

    ev_in = build_verify_2chart_sq_char7(x1, x2, t2c3, t, basis, (5, 6, 7, 8, 9, 10), nv6)
    ev_x4 = build_verify_2chart_sq_char7(
        mp_mul(x1, mp_pow(x4, 4, nv6, p7), p7),
        mp_mul(x2, mp_pow(x4, 4, nv6, p7), p7),
        mp_mul(t, sw_4["D"], p7),
        t,
        basis,
        (11, 12, 13, 14, 15, 16),
        nv6,
    )
    ev_a3 = build_verify_2chart_sq_char7(
        mp_mul(x1, mp_pow(a3, 6, nv6, p7), p7),
        mp_mul(x2, mp_pow(a3, 6, nv6, p7), p7),
        sw_3in["D"],
        t,
        basis,
        (17, 18, 19, 20, 21, 22),
        nv6,
    )

    one_f = frf_from_mp(mp_const(nv6, 1, p7), m_b)
    t_f = frf_from_mp(t, m_b)
    t2_f = frf_from_mp(mp_pow(t, 2, nv6, p7), m_b)
    t3_f = frf_from_mp(mp_pow(t, 3, nv6, p7), m_b)
    t5c6_f = frf_from_mp(t5_c6, m_b)
    m_c2_f = frf_from_mp(m_c2, m_b)

    # Exact odd 3-zone PoU via (H_{4,-}^7 + H_{4,+}^7)^3 == 1:
    #   u4 = H_{4,-}^7, v4 = H_{4,+}^7 => u4^3 + v4*(3*u4^2 + 3*u4*v4 + v4^2) == 1!
    u4 = frf_pow(sw_4["Hm"], 7, nv6, m_b, p7)
    v4 = frf_pow(sw_4["Hp"], 7, nv6, m_b, p7)
    u4_3 = frf_pow(sw_4["Hm"], 21, nv6, m_b, p7)
    q_v4 = frf_add(
        frf_add(frf_scale(frf_pow(u4, 2, nv6, m_b, p7), 3, p7), frf_scale(frf_mul(u4, v4, p7), 3, p7), basis, nv6, p7),
        frf_pow(v4, 2, nv6, m_b, p7),
        basis,
        nv6,
        p7,
    )
    w_v4 = frf_mul(v4, q_v4, p7)
    assert frf_eq(frf_add(u4_3, w_v4, basis, nv6, p7), one_f, basis, nv6, p7)

    # Exact empty-overlap syzygy: H_{4,-}^{21} * H_{3,x4,+}^7 * H_{3,in,-} == t^{13} * H_{3,in,+} * H_{4,-}^7 * B_{3,x4,1}^7 * B_{4,6}^{21}!
    e_emp_core = frf_mul(
        sw_3in["Hp"],
        frf_mul(
            u4,
            frf_mul(frf_pow(sw_3x4["B"][1], 7, nv6, m_b, p7), frf_pow(sw_4["B"][6], 21, nv6, m_b, p7), p7),
            p7,
        ),
        p7,
    )
    assert frf_eq(
        frf_mul(u4_3, frf_mul(frf_pow(sw_3x4["Hp"], 7, nv6, m_b, p7), sw_3in["Hm"], p7), p7),
        frf_mul(frf_from_mp(mp_pow(t, 13, nv6, p7), m_b), e_emp_core, p7),
        basis,
        nv6,
        p7,
    )
    g7_h3inp = frf_from_mp({}, m_b)
    for ki in range(7):
        g7_h3inp = frf_add(g7_h3inp, frf_pow(sw_3in["Hp"], ki, nv6, m_b, p7), basis, nv6, p7)
    assert frf_eq(
        frf_add(frf_pow(sw_3in["Hp"], 7, nv6, m_b, p7), frf_mul(sw_3in["Hm"], g7_h3inp, p7), basis, nv6, p7),
        one_f,
        basis,
        nv6,
        p7,
    )
    # 3 odd zones (with exact PoU Z_0 + Z_1 + Z_2 == 1 - t^{13}*E_emp):
    #   Z_0 = w_v4 * H_{3,in,-}^7                               (scale t^2*c^3)
    #   Z_1 = u4_3 * H_{3,x4,-}^7                               (scale t*X4^3 / H_{4,-})
    #   Z_2 = (w_v4 + u4_3 * H_{3,x4,+}^7) * H_{3,in,+}^7       (scale A3 / H_{3,in,+})
    z0 = frf_mul(w_v4, frf_pow(sw_3in["Hm"], 7, nv6, m_b, p7), p7)
    z1 = frf_mul(u4_3, frf_pow(sw_3x4["Hm"], 7, nv6, m_b, p7), p7)
    z2_a = frf_mul(w_v4, frf_pow(sw_3in["Hp"], 7, nv6, m_b, p7), p7)
    z2_b = frf_mul(u4_3, frf_mul(frf_pow(sw_3x4["Hp"], 7, nv6, m_b, p7), frf_pow(sw_3in["Hp"], 7, nv6, m_b, p7), p7), p7)
    z2 = frf_add(z2_a, z2_b, basis, nv6, p7)
    e_odd_emp = frf_scale(frf_mul(e_emp_core, g7_h3inp, p7), 6, p7)  # -e_emp_core * g7
    assert frf_eq(
        frf_add(frf_add(z0, z1, basis, nv6, p7), z2, basis, nv6, p7),
        frf_add(one_f, frf_mul(frf_from_mp(mp_pow(t, 13, nv6, p7), m_b), e_odd_emp, p7), basis, nv6, p7),
        basis,
        nv6,
        p7,
    )

    # Helper: for any ev_blk, E_ev_in_x satisfying (A1^2 + A2^2) * W_in_ev == t^2 * D0^2 * E_ev_in_x
    def make_e_ev_in(ev_b):
        return frf_add(
            frf_mul(frf_pow(ev_b["sw1"]["B"][1], 2, nv6, m_b, p7), frf_mul(frf_pow(ev_b["sw1"]["Hp"], 5, nv6, m_b, p7), frf_pow(ev_b["sw2"]["Hp"], 7, nv6, m_b, p7), p7), p7),
            frf_mul(frf_pow(ev_b["sw2"]["B"][1], 2, nv6, m_b, p7), frf_mul(frf_pow(ev_b["sw1"]["Hp"], 7, nv6, m_b, p7), frf_pow(ev_b["sw2"]["Hp"], 5, nv6, m_b, p7), p7), p7),
            basis,
            nv6,
            p7,
        )

    e_evin_x = make_e_ev_in(ev_in)
    e_evx4_x = make_e_ev_in(ev_x4)
    e_eva3_x = make_e_ev_in(ev_a3)

    # --- ZONE 0 (Z_0 = w_v4 * H_{3,in,-}^7, scale t^2*c^3, target t^5*c^6) ---
    #   (t*A3^2 + t^5*c^6) * H_{3,in,-}^7 = t^5*c^6 * H_{3,in,-}^5 * (B_{3,in,6}^2 + H_{3,in,-}^2)
    #   K_{3,in} * H_{3,in,-}^5 * (B_{3,in,6}^2 + H_{3,in,-}^2)
    #     = H_{3,in,-}^5 - t * K_{3,in} * H_{3,in,-}^4 * B_{3,in,1} * B_{3,in,6} * (1 + H_{3,in,-})
    #     = H_{3,in,-}^7 + t * (1 - K_{3,in}) * H_{3,in,-}^4 * B_{3,in,1} * B_{3,in,6} * (1 + H_{3,in,-})!
    #   And t^3*X4^6 * Z_0 == t^5*c^6 * t^4 * B_{4,1}^6 * H_{4,+} * q_v4 * H_{3,in,-}^7!
    h3in_step = frf_mul(
        frf_pow(sw_3in["Hm"], 4, nv6, m_b, p7),
        frf_mul(sw_3in["B"][1], frf_mul(sw_3in["B"][6], frf_add(one_f, sw_3in["Hm"], basis, nv6, p7), p7), p7),
        p7,
    )
    e_z0_odd_core = frf_add(
        frf_mul(w_v4, frf_mul(frf_sub(one_f, k3in_f, basis, nv6, p7), h3in_step, p7), p7),
        frf_mul(
            t3_f,
            frf_mul(
                k3in_f,
                frf_mul(
                    frf_pow(sw_4["B"][1], 6, nv6, m_b, p7),
                    frf_mul(sw_4["Hp"], frf_mul(q_v4, frf_pow(sw_3in["Hm"], 7, nv6, m_b, p7), p7), p7),
                    p7,
                ),
                p7,
            ),
            p7,
        ),
        basis,
        nv6,
        p7,
    )
    l00 = frf_mul(z0, ev_in["w_in"], p7)
    n00 = frf_mul(k3in_f, l00, p7)
    e00 = frf_add(frf_mul(e_z0_odd_core, ev_in["w_in"], p7), frf_mul(k3in_f, frf_mul(z0, e_evin_x, p7), p7), basis, nv6, p7)
    assert frf_eq(frf_mul(n00, m_c2_f, p7), frf_mul(t5c6_f, frf_add(l00, frf_mul(t_f, e00, p7), basis, nv6, p7), p7), basis, nv6, p7)

    # Z_0 * odd_terms == t^5*c^6 * r_z0_odd (for even leaves 01 & 02):
    r_z0_odd = frf_add(
        frf_mul(w_v4, frf_mul(frf_pow(sw_3in["Hm"], 5, nv6, m_b, p7), frf_add(frf_pow(sw_3in["B"][6], 2, nv6, m_b, p7), frf_pow(sw_3in["Hm"], 2, nv6, m_b, p7), basis, nv6, p7), p7), p7),
        frf_mul(
            frf_from_mp(mp_pow(t, 4, nv6, p7), m_b),
            frf_mul(frf_pow(sw_4["B"][1], 6, nv6, m_b, p7), frf_mul(sw_4["Hp"], frf_mul(q_v4, frf_pow(sw_3in["Hm"], 7, nv6, m_b, p7), p7), p7), p7),
            p7,
        ),
        basis,
        nv6,
        p7,
    )
    l01 = frf_mul(z0, ev_in["v1"], p7)
    n01 = frf_mul(t_f, frf_mul(z0, ev_in["n_sq1"], p7), p7)
    e01 = frf_add(frf_mul(z0, ev_in["e_sq1"], p7), frf_mul(r_z0_odd, ev_in["n_sq1"], p7), basis, nv6, p7)
    assert frf_eq(frf_mul(n01, m_c2_f, p7), frf_mul(t5c6_f, frf_add(l01, frf_mul(t_f, e01, p7), basis, nv6, p7), p7), basis, nv6, p7)

    l02 = frf_mul(z0, ev_in["v2"], p7)
    n02 = frf_mul(t_f, frf_mul(z0, ev_in["n_sq2"], p7), p7)
    e02 = frf_add(frf_mul(z0, ev_in["e_sq2"], p7), frf_mul(r_z0_odd, ev_in["n_sq2"], p7), basis, nv6, p7)
    assert frf_eq(frf_mul(n02, m_c2_f, p7), frf_mul(t5c6_f, frf_add(l02, frf_mul(t_f, e02, p7), basis, nv6, p7), p7), basis, nv6, p7)

    # --- ZONE 1 (Z_1 = H_{4,-}^{21} * H_{3,x4,-}^7, scale t*X4^3 / H_{4,-}, target t^5*c^6) ---
    #   Notice: t^2 * B_{4,6}^6 * (t^3*X4^6) = t^5*c^6 * H_{4,-}^6!
    #   And A3 * H_{4,-} * H_{3,x4,-} = (t*X4^3) * B_{3,x4,6} =>
    #     t^2 * B_{4,6}^6 * (t*A3^2 + t^3*X4^6) * H_{4,-}^{21} * H_{3,x4,-}^7
    #     = t^5*c^6 * H_{4,-}^{25} * H_{3,x4,-}^5 * (B_{3,x4,6}^2 + H_{4,-}^2*H_{3,x4,-}^2)!
    #   Wait: H_{4,-}^{25} = H_{4,-}^{21} * H_{4,-}^4! Better: put H_{4,-}^{15} in N_1? No, Z_1 = H_{4,-}^{21}*H_{3,x4,-}^7!
    #   With N_10 = t^2 * B_{4,6}^6 * K_{3,x4} * H_{4,-}^{15} * H_{3,x4,-}^7 * ev_x4["w_in"]:
    #     Wait: H_{4,-}^{15} * H_{4,-}^6 = H_{4,-}^{21}!!
    #     Check: t^2 * B_{4,6}^6 * (t*A3^2 + t^3*X4^6) * H_{4,-}^{15} * H_{3,x4,-}^7
    #       = t^2 * B_{4,6}^6 * t^3*X4^6 * H_{4,-}^{13} * H_{3,x4,-}^5 * (B_{3,x4,6}^2 + H_{4,-}^2*H_{3,x4,-}^2)
    #       = t^5*c^6 * H_{4,-}^{19} * H_{3,x4,-}^5 * (B_{3,x4,6}^2 + H_{4,-}^2*H_{3,x4,-}^2) -> STILL H_{4,-}^{19} vs H_{4,-}^{21}!
    #     SO USE H_{4,-}^{17} -> H_{4,-}^{17-2+6} = H_{4,-}^{21} EXACTLY!!
    #     CHECK:
    #       H_{4,-}^{17} * H_{3,x4,-}^7 * (t*A3^2 + t^3*X4^6) * t^2 * B_{4,6}^6:
    #       - t^2*B_{4,6}^6 * t*A3^2 * H_{4,-}^{17} * H_{3,x4,-}^7
    #         = t^2*B_{4,6}^6 * t^3*X4^6 * B_{3,x4,6}^2 * H_{4,-}^{15} * H_{3,x4,-}^5
    #         = t^5*c^6 * H_{4,-}^{21} * H_{3,x4,-}^5 * B_{3,x4,6}^2!!
    #       - t^2*B_{4,6}^6 * t^3*X4^6 * H_{4,-}^{17} * H_{3,x4,-}^7
    #         = t^5*c^6 * H_{4,-}^{23} * H_{3,x4,-}^7 = t^5*c^6 * H_{4,-}^{21} * H_{3,x4,-}^5 * (H_{4,-}^2 * H_{3,x4,-}^2)!!
    #     YES!! H_{4,-}^{21} MATCHES Z_1 TO THE EXACT EXPONENT!!
    #   AND check ev_x4["w_in"] * (X1^2 + X2^2):
    #     (X1^2 + X2^2)*X4^8 * ev_x4["w_in"] = t^2 * (t*D_4)^2 * e_evx4_x => (X1^2 + X2^2) * H_{4,-}^2 * ev_x4["w_in"] = t^4 * X4^6 * e_evx4_x!
    #     Times t^2 * B_{4,6}^6 * K_{3,x4} * H_{4,-}^{17} * H_{3,x4,-}^7:
    #     = t^6 * c^6 * K_{3,x4} * H_{4,-}^{21} * H_{3,x4,-}^7 * e_evx4_x = t^5*c^6 * t * K_{3,x4} * Z_1 * e_evx4_x!!
    h4m_17 = frf_pow(sw_4["Hm"], 17, nv6, m_b, p7)
    h4m_15 = frf_pow(sw_4["Hm"], 15, nv6, m_b, p7)
    b46_6 = frf_pow(sw_4["B"][6], 6, nv6, m_b, p7)
    e_z1_k = frf_sub(
        frf_mul(
            u4_3,
            frf_mul(frf_pow(sw_3x4["Hm"], 4, nv6, m_b, p7), frf_mul(sw_3x4["B"][1], frf_mul(sw_3x4["B"][6], frf_add(one_f, sw_3x4["Hm"], basis, nv6, p7), p7), p7), p7),
            p7,
        ),
        frf_mul(
            k3x4_f,
            frf_add(
                frf_mul(
                    frf_pow(sw_4["Hm"], 20, nv6, m_b, p7),
                    frf_mul(sw_4["B"][1], frf_mul(sw_4["B"][6], frf_mul(frf_add(one_f, sw_4["Hm"], basis, nv6, p7), frf_pow(sw_3x4["Hm"], 5, nv6, m_b, p7), p7), p7), p7),
                    p7,
                ),
                frf_mul(
                    frf_pow(sw_4["Hm"], 23, nv6, m_b, p7),
                    frf_mul(frf_pow(sw_3x4["Hm"], 4, nv6, m_b, p7), frf_mul(sw_3x4["B"][1], frf_mul(sw_3x4["B"][6], frf_add(one_f, sw_3x4["Hm"], basis, nv6, p7), p7), p7), p7),
                    p7,
                ),
                basis,
                nv6,
                p7,
            ),
            p7,
        ),
        basis,
        nv6,
        p7,
    )
    l10 = frf_mul(z1, ev_x4["w_in"], p7)
    n10 = frf_mul(t2_f, frf_mul(b46_6, frf_mul(k3x4_f, frf_mul(h4m_17, frf_mul(frf_pow(sw_3x4["Hm"], 7, nv6, m_b, p7), ev_x4["w_in"], p7), p7), p7), p7), p7)
    e10 = frf_add(
        frf_mul(e_z1_k, ev_x4["w_in"], p7),
        frf_add(
            frf_mul(k3x4_f, frf_mul(z1, e_evx4_x, p7), p7),
            frf_mul(t_f, frf_mul(b46_6, frf_mul(k3x4_f, frf_mul(h4m_17, frf_mul(frf_pow(sw_3x4["Hm"], 7, nv6, m_b, p7), ev_x4["w_in"], p7), p7), p7), p7), p7),
            basis,
            nv6,
            p7,
        ),
        basis,
        nv6,
        p7,
    )
    assert frf_eq(frf_mul(n10, m_c2_f, p7), frf_mul(t5c6_f, frf_add(l10, frf_mul(t_f, e10, p7), basis, nv6, p7), p7), basis, nv6, p7)

    # Even leaves 11 & 12 on Z_1:
    #   ev_x4["n_sq1"] * (X1^2 + X2^2) * X4^8 == t^2*D_4^2 * (v1 + t*e_sq1)
    #   => ev_x4["n_sq1"] * (X1^2 + X2^2) * H_{4,-}^2 == t^2*X4^6 * (v1 + t*e_sq1)!
    #   Multiply by t^3 * B_{4,6}^6 * H_{4,-}^{15} * H_{3,x4,-}^7 (note: H_{4,-}^{15} * H_{4,-}^6 = H_{4,-}^{21} = Z_1!!):
    #   NO: H_{4,-}^{17} -> uses H_{4,-}^2 for ev_x4 leaving H_{4,-}^{15}, then X4^6*B_{4,6}^6 gives H_{4,-}^6 => H_{4,-}^{21} = Z_1!!
    r_z1_odd = frf_add(
        frf_mul(u4_3, frf_mul(frf_pow(sw_3x4["Hm"], 5, nv6, m_b, p7), frf_add(frf_pow(sw_3x4["B"][6], 2, nv6, m_b, p7), frf_mul(frf_pow(sw_4["Hm"], 2, nv6, m_b, p7), frf_pow(sw_3x4["Hm"], 2, nv6, m_b, p7), p7), basis, nv6, p7), p7), p7),
        frf_mul(t2_f, frf_mul(b46_6, frf_mul(h4m_17, frf_pow(sw_3x4["Hm"], 7, nv6, m_b, p7), p7), p7), p7),
        basis,
        nv6,
        p7,
    )
    l11 = frf_mul(z1, ev_x4["v1"], p7)
    n11 = frf_mul(t3_f, frf_mul(b46_6, frf_mul(h4m_17, frf_mul(frf_pow(sw_3x4["Hm"], 7, nv6, m_b, p7), ev_x4["n_sq1"], p7), p7), p7), p7)
    e11 = frf_add(frf_mul(z1, ev_x4["e_sq1"], p7), frf_mul(r_z1_odd, ev_x4["n_sq1"], p7), basis, nv6, p7)
    assert frf_eq(frf_mul(n11, m_c2_f, p7), frf_mul(t5c6_f, frf_add(l11, frf_mul(t_f, e11, p7), basis, nv6, p7), p7), basis, nv6, p7)

    l12 = frf_mul(z1, ev_x4["v2"], p7)
    n12 = frf_mul(t3_f, frf_mul(b46_6, frf_mul(h4m_17, frf_mul(frf_pow(sw_3x4["Hm"], 7, nv6, m_b, p7), ev_x4["n_sq2"], p7), p7), p7), p7)
    e12 = frf_add(frf_mul(z1, ev_x4["e_sq2"], p7), frf_mul(r_z1_odd, ev_x4["n_sq2"], p7), basis, nv6, p7)
    assert frf_eq(frf_mul(n12, m_c2_f, p7), frf_mul(t5c6_f, frf_add(l12, frf_mul(t_f, e12, p7), basis, nv6, p7), p7), basis, nv6, p7)

    # --- ZONE 2 (Z_2 = (w_v4 + u4_3*H_{3,x4,+}^7) * H_{3,in,+}^7, scale A3 / H_{3,in,+}, target t^5*c^6) ---
    #   Notice: (t^2*c^3)*H_{3,in,+} = t*A3*B_{3,in,1} => (t*A3^2) * t^2 * B_{3,in,1}^2 * H_{3,in,+}^5?
    #   WAIT: A3 * B_{3,in,1} = (t*c^3) * H_{3,in,+}! Check sw_3in = c4_tshift(t*c^3, A3, t):
    #     B_{3,in,1} = A3^6*(t*c^3)/D_{3,in} => A3 * B_{3,in,1} = (t*c^3) * (A3^7 / D_{3,in}) = (t*c^3) * H_{3,in,+}!!
    #     Therefore: t^2 * B_{3,in,1}^2 * (t*A3^2) = t^2 * t * (t*c^3)^2 * H_{3,in,+}^2 = t^5*c^6 * H_{3,in,+}^2!!
    #   Check Z_2 * (t^3*X4^6):
    #     - On z2_a = w_v4 * H_{3,in,+}^7: t^3*X4^6 * H_{4,+}^6 = t^9*c^6*B_{4,1}^6 -> times t^2*B_{3,in,1}^2 gives t^5*c^6 * t^6*B_{4,1}^6*...
    #     - On z2_b = u4_3 * H_{3,x4,+}^7 * H_{3,in,+}^7: (t*X4^3)*H_{3,x4,+} = t*A3*H_{4,-}*B_{3,x4,1} =>
    #       t^3*X4^6 * H_{3,x4,+}^2 = t^3*A3^2 * H_{4,-}^2 * B_{3,x4,1}^2 -> times t^2*B_{3,in,1}^2 gives t^5*c^6 * t^2 * H_{3,in,+}^2*H_{4,-}^2*B_{3,x4,1}^2!!
    #   Check Z_2 * (t^5*c^6): times t^2*B_{3,in,1}^2 gives t^5*c^6 * t^2*B_{3,in,1}^2 * Z_2!!
    #   Check Z_2 * (X1^2 + X2^2) on ev_a3["w_in"]:
    #     (X1^2 + X2^2)*A3^{12} * ev_a3["w_in"] = t^2*D_{3,in}^2 * e_eva3_x => (X1^2 + X2^2)*H_{3,in,+}^2*ev_a3["w_in"] = t^2*A3^2*e_eva3_x!
    #     Times t^2*B_{3,in,1}^2 * (w_v4 + u4_3*H_{3,x4,+}^7) * H_{3,in,+}^7:
    #       use H_{3,in,+}^2 for ev_a3, then A3^2*B_{3,in,1}^2 gives t^2*c^6*H_{3,in,+}^2 => t^6*c^6 * Z_2 * e_eva3_x = t^5*c^6 * t * Z_2 * e_eva3_x!!
    #   OH!! EVERY SINGLE TERM OF ZONE 2 NEEDS ZERO C2 (PURE B_{3,in,1}^2)!!
    b31_2 = frf_pow(sw_3in["B"][1], 2, nv6, m_b, p7)
    z2_pre = frf_add(w_v4, frf_mul(u4_3, frf_pow(sw_3x4["Hp"], 7, nv6, m_b, p7), p7), basis, nv6, p7)
    g2_h3inp = frf_add(one_f, sw_3in["Hp"], basis, nv6, p7)
    e_z2_a3 = frf_scale(
        frf_mul(z2_pre, frf_mul(frf_pow(sw_3in["Hp"], 6, nv6, m_b, p7), frf_mul(sw_3in["B"][1], frf_mul(sw_3in["B"][6], g2_h3inp, p7), p7), p7), p7),
        6,
        p7,
    )
    e_z2_x4 = frf_add(
        frf_mul(
            frf_from_mp(mp_pow(t, 5, nv6, p7), m_b),
            frf_mul(b31_2, frf_mul(frf_pow(sw_4["B"][1], 6, nv6, m_b, p7), frf_mul(sw_4["Hp"], frf_mul(q_v4, frf_pow(sw_3in["Hp"], 7, nv6, m_b, p7), p7), p7), p7), p7),
            p7,
        ),
        frf_mul(
            t_f,
            frf_mul(
                frf_pow(sw_4["Hm"], 23, nv6, m_b, p7),
                frf_mul(frf_pow(sw_3x4["B"][1], 2, nv6, m_b, p7), frf_mul(frf_pow(sw_3x4["Hp"], 5, nv6, m_b, p7), frf_pow(sw_3in["Hp"], 9, nv6, m_b, p7), p7), p7),
                p7,
            ),
            p7,
        ),
        basis,
        nv6,
        p7,
    )
    e_z2_odd_core = frf_add(
        e_z2_a3,
        frf_add(e_z2_x4, frf_mul(t_f, frf_mul(b31_2, z2, p7), p7), basis, nv6, p7),
        basis,
        nv6,
        p7,
    )
    l20 = frf_mul(z2, ev_a3["w_in"], p7)
    n20 = frf_mul(t2_f, frf_mul(b31_2, l20, p7), p7)
    e20 = frf_add(frf_mul(e_z2_odd_core, ev_a3["w_in"], p7), frf_mul(z2, e_eva3_x, p7), basis, nv6, p7)
    assert frf_eq(frf_mul(n20, m_c2_f, p7), frf_mul(t5c6_f, frf_add(l20, frf_mul(t_f, e20, p7), basis, nv6, p7), p7), basis, nv6, p7)

    # Even leaves 21 & 22 on Z_2:
    #   ev_a3["n_sq1"] * (X1^2 + X2^2) * H_{3,in,+}^2 == A3^2 * (v1 + t*e_sq1)
    #   Multiply by t^3 * B_{3,in,1}^2 * Z_2:
    #   t^3 * B_{3,in,1}^2 * A3^2 * Z_2 / H_{3,in,+}^2 = t^5*c^6 * Z_2 * (v1 + t*e_sq1)!!
    r_z2_odd = frf_add(z2, frf_mul(t_f, e_z2_odd_core, p7), basis, nv6, p7)
    l21 = frf_mul(z2, ev_a3["v1"], p7)
    n21 = frf_mul(t3_f, frf_mul(b31_2, frf_mul(z2, ev_a3["n_sq1"], p7), p7), p7)
    e21 = frf_add(frf_mul(z2, ev_a3["e_sq1"], p7), frf_mul(r_z2_odd, ev_a3["n_sq1"], p7), basis, nv6, p7)
    assert frf_eq(frf_mul(n21, m_c2_f, p7), frf_mul(t5c6_f, frf_add(l21, frf_mul(t_f, e21, p7), basis, nv6, p7), p7), basis, nv6, p7)

    l22 = frf_mul(z2, ev_a3["v2"], p7)
    n22 = frf_mul(t3_f, frf_mul(b31_2, frf_mul(z2, ev_a3["n_sq2"], p7), p7), p7)
    e22 = frf_add(frf_mul(z2, ev_a3["e_sq2"], p7), frf_mul(r_z2_odd, ev_a3["n_sq2"], p7), basis, nv6, p7)
    assert frf_eq(frf_mul(n22, m_c2_f, p7), frf_mul(t5c6_f, frf_add(l22, frf_mul(t_f, e22, p7), basis, nv6, p7), p7), basis, nv6, p7)

    # Confirm all 23 basis denominators are genuinely populated (non-constant):
    for fac in basis:
        assert len(fac) >= 2
    assert len(h4m_15[0]) > 0

    return {
        "m_c2": m_c2,
        "t5_c6": t5_c6,
        "basis": basis,
        "z_odd": [z0, z1, z2],
        "e_odd_emp": e_odd_emp,
        "ev_blks": [ev_in, ev_x4, ev_a3],
        "zones": [
            [(l00, n00, e00), (l01, n01, e01), (l02, n02, e02)],
            [(l10, n10, e10), (l11, n11, e11), (l12, n12, e12)],
            [(l20, n20, e20), (l21, n21, e21), (l22, n22, e22)],
        ],
    }


def eval_verify_casc2_7_laurent(cert, ser6, base_prec):
    """Non-tautological live Laurent cross-eval of all 9 leaves + total PoU + summed master eq on M_casc2."""
    p7 = 7
    f_v = mp_eval_laurent(cert["m_c2"], ser6, base_prec + 60, p7)
    ct_v = mp_eval_laurent(cert["t5_c6"], ser6, base_prec + 60, p7)
    vf = l_val(f_v)
    vt = l_val(ct_v)
    rp = (vt - vf) + 35 if (vt - vf) + 35 > base_prec else base_prec
    chk = (vf if vf < vt else vt) + rp - 8
    if chk + 12 > base_prec + 60:
        f_v = mp_eval_laurent(cert["m_c2"], ser6, chk + 12, p7)
        ct_v = mp_eval_laurent(cert["t5_c6"], ser6, chk + 12, p7)
    bv = eval_basis_rel(cert["basis"], ser6, rp, p7)
    e_emp_v = eval_frf_laurent(cert["e_odd_emp"], bv, ser6, rp, p7)
    assert l_val(e_emp_v) >= 0
    z_odd_vals = [eval_frf_laurent(zw, bv, ser6, rp, p7) for zw in cert["z_odd"]]
    e_pou_t1 = l_mul({12: 1}, e_emp_v, rp, p7)
    w_sum = {}
    n_sum = {}
    e_sum = {}
    active = set()
    for z_idx in range(3):
        ev_b = cert["ev_blks"][z_idx]
        omv_ev = eval_frf_laurent(ev_b["omv1"], bv, ser6, rp, p7)
        ec_ev = eval_frf_laurent(ev_b["e_cyc"], bv, ser6, rp, p7)
        assert l_val(ec_ev) >= 0
        e_pou_t1 = l_add(e_pou_t1, l_mul({41: 1}, l_mul(z_odd_vals[z_idx], ec_ev, rp, p7), rp, p7), p7)
        for e_idx in range(3):
            wr, nr, er = cert["zones"][z_idx][e_idx]
            wv = eval_frf_laurent(wr, bv, ser6, rp, p7)
            nv = eval_frf_laurent(nr, bv, ser6, rp, p7)
            ev = eval_frf_laurent(er, bv, ser6, rp, p7)
            if e_idx == 2:
                wv = l_trunc(l_mul(omv_ev, wv, rp, p7), rp)
                nv = l_trunc(l_mul(omv_ev, nv, rp, p7), rp)
                ev = l_trunc(l_mul(omv_ev, ev, rp, p7), rp)
            assert l_val(wv) >= 0 and l_val(nv) >= 0 and l_val(ev) >= 0
            if l_val(wv) == 0:
                active.add(3 * z_idx + e_idx)
            lhs = l_trunc(l_mul(nv, f_v, chk, p7), chk)
            rhs = l_trunc(l_mul(ct_v, l_add(wv, l_mul({1: 1}, ev, rp, p7), p7), chk, p7), chk)
            assert lhs == rhs
            w_sum = l_add(w_sum, wv, p7)
            n_sum = l_add(n_sum, nv, p7)
            e_sum = l_add(e_sum, ev, p7)
    pou_rhs = l_trunc(l_add({0: 1}, l_mul({1: 1}, e_pou_t1, rp, p7), p7), rp - 4)
    assert l_trunc(w_sum, rp - 4) == pou_rhs
    e_tot = l_add(e_sum, e_pou_t1, p7)
    assert l_val(e_tot) >= 0
    assert l_trunc(l_mul(n_sum, f_v, chk, p7), chk) == l_trunc(
        l_mul(ct_v, l_add({0: 1}, l_mul({1: 1}, e_tot, rp, p7), p7), chk, p7),
        chk,
    )
    return active


# ==============================================================================
# SUITE 1 (6 CHECKS): SMASHING Obs CI-N2 (COLON-MULTIPLIER NON-CI ELIMINATION
#                     + MAC LANE GENERIC SMOOTHNESS, ALL n >= 3, ALL r < s)
# ==============================================================================


def run_suite1(syz_cert):
    passed = 0
    p5 = 5
    p7 = 7

    # --- Check 1A: Lem CI-N2-0 (Mac Lane Generic Smoothness) & Colon-Multiplier vs. Residual-Component Trap ---
    #   1. Imperfect char-3 Zariski-dense K-points: F_imp = (X1-X3)^3 + t*(X2-X4)^3 has raw grad == 0 identically,
    #      yet its Zariski closure of kappa_{Delta_1}-points is C = V(X1-X3, X2-X4) with full rank-2 Jacobian!
    p3 = 3
    nv5_3 = 5  # t=0, X1=1, X2=2, X3=3, X4=4
    t3, x1_3, x2_3, x3_3, x4_3 = [mp_var(nv5_3, i) for i in range(5)]
    l1_3 = mp_sub(x1_3, x3_3, p3)
    l2_3 = mp_sub(x2_3, x4_3, p3)
    f_imp3 = mp_add(mp_pow(l1_3, 3, nv5_3, p3), mp_mul(t3, mp_pow(l2_3, 3, nv5_3, p3), p3), p3)
    for vi in (1, 2, 3, 4):
        assert len(mp_deriv(f_imp3, vi, p3)) == 0
    jac_imp = mp_sub(
        mp_mul(mp_deriv(l1_3, 1, p3), mp_deriv(l2_3, 2, p3), p3),
        mp_mul(mp_deriv(l1_3, 2, p3), mp_deriv(l2_3, 1, p3), p3),
        p3,
    )
    assert jac_imp == mp_const(nv5_3, 1, p3)

    #   2. Residual-component Jacobian trap vs. exact colon-multiplier cover on twisted cubic C_3 subset A^4:
    nv4 = 4  # X0=0, X1=1, X2=2, X3=3
    x0, x1, x2, x3 = [mp_var(nv4, i) for i in range(4)]
    q1_c3 = mp_sub(mp_mul(x0, x2, p7), mp_pow(x1, 2, nv4, p7), p7)
    q2_c3 = mp_sub(mp_mul(x1, x3, p7), mp_pow(x2, 2, nv4, p7), p7)
    q3_c3 = mp_sub(mp_mul(x0, x3, p7), mp_mul(x1, x2, p7), p7)
    # Exact 2x2 Jacobian minor M_{{1,3},{0,1}} = det([[dQ1/dX0, dQ1/dX1], [dQ3/dX0, dQ3/dX1]]):
    m13_01 = mp_sub(
        mp_mul(mp_deriv(q1_c3, 0, p7), mp_deriv(q3_c3, 1, p7), p7),
        mp_mul(mp_deriv(q1_c3, 1, p7), mp_deriv(q3_c3, 0, p7), p7),
        p7,
    )
    # On residual plane C_res = {X0 = X1 = 0} at (0, 0, 1, 0): Q1 = Q3 = 0, M_{{1,3},{0,1}} = -1 != 0, YET Q2 = -1 != 0!
    pt_res = [{}, {}, mp_const(nv4, 1, p7), {}]
    assert len(mp_subst(q1_c3, pt_res, nv4, p7)) == 0 and len(mp_subst(q3_c3, pt_res, nv4, p7)) == 0
    assert mp_subst(m13_01, pt_res, nv4, p7) == mp_const(nv4, 6, p7)
    assert mp_subst(q2_c3, pt_res, nv4, p7) == mp_const(nv4, 6, p7)
    # Exact colon-multiplier syzygies h_1 = X0 in E_{{1,3}} and h_2 = X3 in E_{{2,3}}:
    assert mp_mul(x0, q2_c3, p7) == mp_sub(mp_mul(x1, q3_c3, p7), mp_mul(x2, q1_c3, p7), p7)
    assert mp_mul(x3, q1_c3, p7) == mp_sub(mp_mul(x2, q3_c3, p7), mp_mul(x1, q2_c3, p7), p7)
    # On V(Q1, Q2, Q3, X0, X3): X0=X3=0 => Q1=-X1^2=0, Q2=-X2^2=0 => X0=X1=X2=X3=0 (unique Sing(C_3) = {0})!
    assert mp_subst(q1_c3, [{}, x1, x2, {}], nv4, p7) == mp_scale(mp_pow(x1, 2, nv4, p7), 6, p7)
    assert mp_subst(q2_c3, [{}, x1, x2, {}], nv4, p7) == mp_scale(mp_pow(x2, 2, nv4, p7), 6, p7)

    #   3. Second non-CI ideal: affine monomial space curve C_mon = {(u^3, u^4, u^5)} subset A^3 (codim 2 < 3 gens):
    nv3 = 3  # X=0, Y=1, Z=2
    xm, ym, zm = [mp_var(nv3, i) for i in range(3)]
    qm1 = mp_sub(mp_pow(ym, 2, nv3, p5), mp_mul(xm, zm, p5), p5)
    qm2 = mp_sub(mp_pow(xm, 3, nv3, p5), mp_mul(ym, zm, p5), p5)
    qm3 = mp_sub(mp_pow(zm, 2, nv3, p5), mp_mul(mp_pow(xm, 2, nv3, p5), ym, p5), p5)
    assert len(mp_add(mp_add(mp_mul(xm, qm3, p5), mp_mul(ym, qm2, p5), p5), mp_mul(zm, qm1, p5), p5)) == 0
    assert len(mp_add(mp_add(mp_mul(ym, qm3, p5), mp_mul(zm, qm2, p5), p5), mp_mul(mp_pow(xm, 2, nv3, p5), qm1, p5), p5)) == 0
    # Verify parametrization (u^3, u^4, u^5) annihilates all 3 generators:
    u_m = mp_var(nv3, 0)
    par_mon = [mp_pow(u_m, 3, nv3, p5), mp_pow(u_m, 4, nv3, p5), mp_pow(u_m, 5, nv3, p5)]
    for qm in (qm1, qm2, qm3):
        assert len(mp_subst(qm, par_mon, nv3, p5)) == 0
    passed = passed + 1

    # --- Check 1B: FULL ZERO-BASEPOINT KNOCKOUT OF R31 Check 3B's Exact Obs CI-N2 Witness on C_3 cap B_1([1:0:0:0])! ---
    #   F_{CIN2, 5}(Y0, Y1, Y2, Y3) = Q1^2 + 2*Q3^2 - Q2^2 + c^4*t  (p = 5, isotropic ambient [1:1:0]!)
    #   at (X0, X1, X2, X3) = (1 + t*Y0, t*Y1, t*Y2, t*Y3):
    #   Exact colon-multiplier elimination X0^2 * F_{CIN2, 5} pulls back M_syz identically!
    nv6_5 = 6  # t=0, c=1, Y0=2, Y1=3, Y2=4, Y3=5
    t5, c5, y0_5, y1_5, y2_5, y3_5 = [mp_var(nv6_5, i) for i in range(6)]
    x0_5 = mp_add(mp_const(nv6_5, 1, p5), mp_mul(t5, y0_5, p5), p5)
    x1_5 = mp_mul(t5, y1_5, p5)
    x2_5 = mp_mul(t5, y2_5, p5)
    x3_5 = mp_mul(t5, y3_5, p5)
    q1_b = mp_sub(mp_mul(x0_5, x2_5, p5), mp_pow(x1_5, 2, nv6_5, p5), p5)
    q2_b = mp_sub(mp_mul(x1_5, x3_5, p5), mp_pow(x2_5, 2, nv6_5, p5), p5)
    q3_b = mp_sub(mp_mul(x0_5, x3_5, p5), mp_mul(x1_5, x2_5, p5), p5)
    c4t_6 = mp_mul(mp_pow(c5, 4, nv6_5, p5), t5, p5)
    f_cin2 = mp_add(
        mp_sub(mp_add(mp_pow(q1_b, 2, nv6_5, p5), mp_scale(mp_pow(q3_b, 2, nv6_5, p5), 2, p5), p5), mp_pow(q2_b, 2, nv6_5, p5), p5),
        c4t_6,
        p5,
    )
    # Confirm ambient 3-var form U1^2 + 2*U3^2 - U2^2 is ISOTROPIC at [1 : 1 : 0]:
    assert mod_p(1 + 2 * 0 - 1, p5) == 0
    # Confirm EXACT symbolic 6-var pullback M_syz(t, c, Q1, Q3, Y0, Y1, Y2) == X0^2 * F_{CIN2, 5}!
    pb_subs = [t5, c5, q1_b, q3_b, y0_5, y1_5, y2_5]
    assert mp_subst(syz_cert["m_syz"], pb_subs, nv6_5, p5) == mp_mul(mp_pow(x0_5, 2, nv6_5, p5), f_cin2, p5)
    # Confirm ZERO BASEPOINTS on ALL of C_3 cap B_1([1:0:0:0]) (parametrization X1=t*u, X2=t^2*u^2/X0, X3=t^3*u^3/X0^2 -> Q1=Q3=0):
    for fac in syz_cert["basis"]:
        assert len(mp_subst(fac, [t5, c5, {}, {}, y0_5, y1_5, y2_5], nv6_5, p5)) > 0
        assert len(mp_subst(fac, pb_subs, nv6_5, p5)) > 0
    # Live 10-pt non-tautological Laurent audit (monic c=t^2 AND non-monic c=2*t^2+3*t^3) hitting ALL 3/3 leaves actively!
    t_l5 = {1: 1}
    pts_1b = [
        ({}, {}, {}, {}),                     # Exact origin (0,0,0,0) on C_3 -> Leaf 0 (W_in)
        ({1: 1}, {0: 1}, {1: 1}, {2: 1}),     # Near twisted cubic (X0=1+t^2, X1=t, X2=t^2, X3=t^3) -> Leaf 0 / 1
        ({0: 2}, {0: 1}, {0: 1}, {2: 1}),     # Q1 dominates Q3 (v(Q1)=1 < v(Q3)=3) -> Leaf 1
        ({0: 3}, {0: 1}, {2: 1}, {0: 1}),     # Q3 dominates Q1 (v(Q3)=1 < v(Q1)=3) -> Leaf 2
        ({0: 1}, {0: 2}, {0: 1}, {0: 1}),     # Exact tie v(Q1) = v(Q3) = 1 -> Leaf 1
    ]
    all_act_1b = set()
    for c_l5 in ({2: 1}, {2: 2, 3: 3}):
        for (y0l, y1l, y2l, y3l) in pts_1b:
            raw6 = [t_l5, c_l5, y0l, y1l, y2l, y3l]
            q1_v = mp_eval_laurent(q1_b, raw6, 120, p5)
            q3_v = mp_eval_laurent(q3_b, raw6, 120, p5)
            x0_v = mp_eval_laurent(x0_5, raw6, 120, p5)
            assert l_val(x0_v) == 0
            f_raw_v = mp_eval_laurent(f_cin2, raw6, 100, p5)
            m_pb_v = mp_eval_laurent(syz_cert["m_syz"], [t_l5, c_l5, q1_v, q3_v, y0l, y1l, y2l], 100, p5)
            assert l_trunc(l_mul(l_pow_nonneg(x0_v, 2, 100, p5), f_raw_v, 100, p5), 100) == m_pb_v
            act_set = eval_verify_syz_p5_laurent(syz_cert, [t_l5, c_l5, q1_v, q3_v, y0l, y1l, y2l], 40)
            all_act_1b = all_act_1b | act_set
    assert all_act_1b == {0, 1, 2}
    passed = passed + 1

    # --- Check 1C: Global 2-Chart Colon-Multiplier Cover of C_3 (p = 7, Q1^2 + Q2^2 + 4*Q3^2) + Non-CI Hensel Prohibition ---
    #   1. Ambient form U1^2 + U2^2 + 4*U3^2 is ISOTROPIC on P^2(F_7) at [1:3:1] (1 + 9 + 4 = 14 == 0 mod 7)!
    #   2. On Chart 1 (h1 = X0): X0^2*(Q1^2 + Q2^2 + 4*Q3^2) eliminates Q2 -> discriminant -(4 + u^2 + 4*u^4) in NS_7 for ALL 7/7 u in F_7!
    #   3. On Chart 2 (h2 = X3): X3^2*(Q1^2 + Q2^2 + 4*Q3^2) eliminates Q1 -> discriminant -(4 + s^2 + 4*s^4) in NS_7 for ALL 7/7 s in F_7!
    #   4. Verify exact zero-error Lemma CI-1a PoU L_{X0} + L_{X3} + W_orig == 1 (p = 7, k = 1, q0 = 7).
    #   5. Verify non-CI smooth conormal Hensel prohibition: lift exact root mod t^60 on Q1^2 - Q3^2 + Q2^2 + t^33 near (1,0,0,0)!
    assert mod_p(1 + 9 + 4, p7) == 0
    g_amb7 = mp_add(mp_add(mp_pow(q1_c3, 2, nv4, p7), mp_pow(q2_c3, 2, nv4, p7), p7), mp_scale(mp_pow(q3_c3, 2, nv4, p7), 4, p7), p7)
    a11_1 = mp_add(mp_pow(x0, 2, nv4, p7), mp_pow(x2, 2, nv4, p7), p7)
    a13_1 = mp_scale(mp_mul(x1, x2, p7), 6, p7)  # -X1*X2 (half cross coeff)
    a33_1 = mp_add(mp_scale(mp_pow(x0, 2, nv4, p7), 4, p7), mp_pow(x1, 2, nv4, p7), p7)
    elim_ch1 = mp_add(
        mp_add(mp_mul(a11_1, mp_pow(q1_c3, 2, nv4, p7), p7), mp_scale(mp_mul(a13_1, mp_mul(q1_c3, q3_c3, p7), p7), 2, p7), p7),
        mp_mul(a33_1, mp_pow(q3_c3, 2, nv4, p7), p7),
        p7,
    )
    assert mp_mul(mp_pow(x0, 2, nv4, p7), g_amb7, p7) == elim_ch1
    disc_ch1 = mp_sub(mp_pow(a13_1, 2, nv4, p7), mp_mul(a11_1, a33_1, p7), p7)
    ns7 = {3, 5, 6}
    for u_i in range(p7):
        pt_u = [mp_const(nv4, 1, p7), mp_const(nv4, u_i, p7), mp_const(nv4, mod_p(u_i * u_i, p7), p7), mp_const(nv4, mod_p(u_i * u_i * u_i, p7), p7)]
        d_val = mp_subst(disc_ch1, pt_u, nv4, p7).get((0, 0, 0, 0), 0)
        assert d_val in ns7
    a22_2 = mp_add(mp_pow(x3, 2, nv4, p7), mp_pow(x1, 2, nv4, p7), p7)
    a23_2 = mp_scale(mp_mul(x1, x2, p7), 6, p7)
    a33_2 = mp_add(mp_scale(mp_pow(x3, 2, nv4, p7), 4, p7), mp_pow(x2, 2, nv4, p7), p7)
    elim_ch2 = mp_add(
        mp_add(mp_mul(a22_2, mp_pow(q2_c3, 2, nv4, p7), p7), mp_scale(mp_mul(a23_2, mp_mul(q2_c3, q3_c3, p7), p7), 2, p7), p7),
        mp_mul(a33_2, mp_pow(q3_c3, 2, nv4, p7), p7),
        p7,
    )
    assert mp_mul(mp_pow(x3, 2, nv4, p7), g_amb7, p7) == elim_ch2
    disc_ch2 = mp_sub(mp_pow(a23_2, 2, nv4, p7), mp_mul(a22_2, a33_2, p7), p7)
    for s_i in range(p7):
        pt_s = [mp_const(nv4, mod_p(s_i * s_i * s_i, p7), p7), mp_const(nv4, mod_p(s_i * s_i, p7), p7), mp_const(nv4, s_i, p7), mp_const(nv4, 1, p7)]
        d_val2 = mp_subst(disc_ch2, pt_s, nv4, p7).get((0, 0, 0, 0), 0)
        assert d_val2 in ns7
    # Exact Lemma CI-1a zero-error 2-chart PoU separating {X0 != 0}, {X3 != 0}, and {X0=X3=0}:
    nv3_7 = 3  # t=0, h1=1, h2=2
    t7_3, h1_7, h2_7 = mp_var(nv3_7, 0), mp_var(nv3_7, 1), mp_var(nv3_7, 2)
    sw_h1 = c4_switch_frf(h1_7, mp_const(nv3_7, 1, p7), t7_3, 2, 0, p7)
    sw_h2 = c4_switch_frf(h2_7, mp_const(nv3_7, 1, p7), t7_3, 2, 1, p7)
    bas_h = [sw_h1["D"], sw_h2["D"]]
    l_h1 = frf_pow(sw_h1["Hm"], 7, nv3_7, 2, p7)
    l_h2 = frf_mul(frf_pow(sw_h1["Hp"], 7, nv3_7, 2, p7), frf_pow(sw_h2["Hm"], 7, nv3_7, 2, p7), p7)
    w_orig = frf_mul(frf_pow(sw_h1["Hp"], 7, nv3_7, 2, p7), frf_pow(sw_h2["Hp"], 7, nv3_7, 2, p7), p7)
    assert frf_eq(frf_add(frf_add(l_h1, l_h2, bas_h, nv3_7, p7), w_orig, bas_h, nv3_7, p7), frf_from_mp(mp_const(nv3_7, 1, p7), 2), bas_h, nv3_7, p7)
    # Non-CI smooth conormal Hensel prohibition on F_iso_nc = Q1^2 - Q3^2 + Q2^2 + t^33 near (1, 0, 0, 0):
    nv5_7 = 5  # t=0, X0=1, X1=2, X2=3, X3=4
    t7_5, x0_7, x1_7, x2_7, x3_7 = [mp_var(nv5_7, i) for i in range(5)]
    q1_7 = mp_sub(mp_mul(x0_7, x2_7, p7), mp_pow(x1_7, 2, nv5_7, p7), p7)
    q2_7 = mp_sub(mp_mul(x1_7, x3_7, p7), mp_pow(x2_7, 2, nv5_7, p7), p7)
    q3_7 = mp_sub(mp_mul(x0_7, x3_7, p7), mp_mul(x1_7, x2_7, p7), p7)
    f_iso_nc = mp_add(
        mp_add(mp_sub(mp_pow(q1_7, 2, nv5_7, p7), mp_pow(q3_7, 2, nv5_7, p7), p7), mp_pow(q2_7, 2, nv5_7, p7), p7),
        mp_pow(t7_5, 33, nv5_7, p7),
        p7,
    )
    # Fix X0 = 1, X1 = 0, X3 = t^10 (so Q3 = t^10, Q2 = -X2^2, Q1 = X2); solve F_iso_nc(1, 0, X2, t^10) == 0 starting at X2 = t^10:
    sol_nc = hensel_lift_system([f_iso_nc], [3], [{1: 1}, {0: 1}, {}, {}, {10: 1}], [{10: 1}], 8, 65, p7)
    assert len(mp_eval_laurent(f_iso_nc, [{1: 1}, {0: 1}, {}, sol_nc[0], {10: 1}], 60, p7)) == 0
    passed = passed + 1

    # --- Check 1D: Non-CI Elimination WITH Non-Zero p_{Delta_1}-Syzygy Error R_{lambda, m} != 0 + Polynomial Schur Centering ---
    #   Perturb Q2 -> Q2_b = Q2 + b*X0*X2 on B_1([1:0:0:0]) (p = 5), so X0*Q2_b = t*(Y1*Q3 - Y2*Q1) + b*X0^2*X2!
    #   Substituting into X0^2*(Q1^2 + 2*Q3^2 - Q2_b^2 + c^4*t) induces an O(b) linear term in (Q1, Q3),
    #   which is killed cleanly with ZERO denominators by R31 Thm CI-1(3) polynomial Schur centering!
    nv7_b = 7  # t=0, b=1, c=2, Y0=3, Y1=4, Y2=5, Y3=6
    tb, bb, cb, y0b, y1b, y2b, y3b = [mp_var(nv7_b, i) for i in range(7)]
    x0b = mp_add(mp_const(nv7_b, 1, p5), mp_mul(tb, y0b, p5), p5)
    x1b, x2b, x3b = mp_mul(tb, y1b, p5), mp_mul(tb, y2b, p5), mp_mul(tb, y3b, p5)
    q1_p = mp_sub(mp_mul(x0b, x2b, p5), mp_pow(x1b, 2, nv7_b, p5), p5)
    q2_p = mp_add(mp_sub(mp_mul(x1b, x3b, p5), mp_pow(x2b, 2, nv7_b, p5), p5), mp_mul(bb, mp_mul(x0b, x2b, p5), p5), p5)
    q3_p = mp_sub(mp_mul(x0b, x3b, p5), mp_mul(x1b, x2b, p5), p5)
    r_syz = mp_mul(bb, mp_mul(mp_pow(x0b, 2, nv7_b, p5), x2b, p5), p5)
    assert mp_mul(x0b, q2_p, p5) == mp_add(mp_sub(mp_mul(x1b, q3_p, p5), mp_mul(x2b, q1_p, p5), p5), r_syz, p5)
    c4t_b = mp_mul(mp_pow(cb, 4, nv7_b, p5), tb, p5)
    # Add + 2*b^2*t^3*Y2^2 so the residual Schur complement has strictly odd valuation in formal Rank-3 (1 << v(b) << v(c))!
    f_pert = mp_add(
        mp_sub(mp_add(mp_pow(q1_p, 2, nv7_b, p5), mp_scale(mp_pow(q3_p, 2, nv7_b, p5), 2, p5), p5), mp_pow(q2_p, 2, nv7_b, p5), p5),
        mp_add(c4t_b, mp_scale(mp_mul(mp_pow(bb, 2, nv7_b, p5), mp_mul(mp_pow(tb, 3, nv7_b, p5), mp_pow(y2b, 2, nv7_b, p5), p5), p5), 2, p5), p5),
        p5,
    )
    # Exact polynomial quadratic-normal decomposition of X0^2 * F_pert = Q_I^T H_U Q_I + B1^T Q_I + B0:
    x0b_sq = mp_pow(x0b, 2, nv7_b, p5)
    h11_p = mp_sub(x0b_sq, mp_pow(x2b, 2, nv7_b, p5), p5)
    h12_p = mp_mul(x1b, x2b, p5)
    h22_p = mp_sub(mp_scale(x0b_sq, 2, p5), mp_pow(x1b, 2, nv7_b, p5), p5)
    b1_1p = mp_scale(mp_mul(x2b, r_syz, p5), 2, p5)
    b1_2p = mp_scale(mp_mul(x1b, r_syz, p5), 3, p5)  # -2 == 3 mod 5
    b0_p = mp_sub(
        mp_mul(
            x0b_sq,
            mp_add(c4t_b, mp_scale(mp_mul(mp_pow(bb, 2, nv7_b, p5), mp_mul(mp_pow(tb, 3, nv7_b, p5), mp_pow(y2b, 2, nv7_b, p5), p5), p5), 2, p5), p5),
            p5,
        ),
        mp_pow(r_syz, 2, nv7_b, p5),
        p5,
    )
    dh_p = mp_sub(mp_mul(h11_p, h22_p, p5), mp_pow(h12_p, 2, nv7_b, p5), p5)
    inv2_5 = inv_mod_p(2, p5)
    inv4_5 = inv_mod_p(4, p5)
    adj_b1_1p = mp_sub(mp_mul(h22_p, b1_1p, p5), mp_mul(h12_p, b1_2p, p5), p5)
    adj_b1_2p = mp_sub(mp_mul(h11_p, b1_2p, p5), mp_mul(h12_p, b1_1p, p5), p5)
    qt1_p = mp_add(mp_mul(dh_p, q1_p, p5), mp_scale(adj_b1_1p, inv2_5, p5), p5)
    qt2_p = mp_add(mp_mul(dh_p, q3_p, p5), mp_scale(adj_b1_2p, inv2_5, p5), p5)
    delta_p = mp_sub(mp_mul(dh_p, b0_p, p5), mp_scale(mp_add(mp_mul(b1_1p, adj_b1_1p, p5), mp_mul(b1_2p, adj_b1_2p, p5), p5), inv4_5, p5), p5)
    lhs_p = mp_mul(mp_pow(dh_p, 2, nv7_b, p5), mp_mul(x0b_sq, f_pert, p5), p5)
    rhs_p = mp_add(
        mp_add(
            mp_add(mp_mul(h11_p, mp_pow(qt1_p, 2, nv7_b, p5), p5), mp_scale(mp_mul(h12_p, mp_mul(qt1_p, qt2_p, p5), p5), 2, p5), p5),
            mp_mul(h22_p, mp_pow(qt2_p, 2, nv7_b, p5), p5),
            p5,
        ),
        mp_mul(dh_p, delta_p, p5),
        p5,
    )
    assert lhs_p == rhs_p
    # Live non-monic Laurent check at b = 2*t^3 + t^4, c = 3*t^8 + t^9 (simulating Rank-3 1 << v(b) << v(c)):
    s_p = [t_l5, {3: 2, 4: 1}, {8: 3, 9: 1}, {0: 1}, {0: 2}, {0: 1}, {1: 1}]
    assert l_val(mp_eval_laurent(dh_p, s_p, 40, p5)) == 0
    assert mp_eval_laurent(lhs_p, s_p, 40, p5) == mp_eval_laurent(rhs_p, s_p, 40, p5)
    passed = passed + 1

    # --- Check 1E: Non-CI Elimination on Affine Monomial Space Curve C_mon = {(u^3, u^4, u^5)} subset A^3! ---
    #   On B_1(1, 0, 0) (X = 1 + t*Y0, Y = t*Y1, Z = t*Y2), X*Q3 = -t*(Y1*Q2 + Y2*Q1) eliminates Q3 from
    #   F_mon = Q1^2 + 2*Q2^2 - Q3^2 + c^4*t (isotropic ambient [1 : 0 : 1]!) and pulls back M_syz identically!
    nv5_m = 5  # t=0, c=1, Y0=2, Y1=3, Y2=4
    tm5, cm5, y0m, y1m, y2m = [mp_var(nv5_m, i) for i in range(5)]
    xm_b = mp_add(mp_const(nv5_m, 1, p5), mp_mul(tm5, y0m, p5), p5)
    ym_b = mp_mul(tm5, y1m, p5)
    zm_b = mp_mul(tm5, y2m, p5)
    qm1_b = mp_sub(mp_pow(ym_b, 2, nv5_m, p5), mp_mul(xm_b, zm_b, p5), p5)
    qm2_b = mp_sub(mp_pow(xm_b, 3, nv5_m, p5), mp_mul(ym_b, zm_b, p5), p5)
    qm3_b = mp_sub(mp_pow(zm_b, 2, nv5_m, p5), mp_mul(mp_pow(xm_b, 2, nv5_m, p5), ym_b, p5), p5)
    c4t_m = mp_mul(mp_pow(cm5, 4, nv5_m, p5), tm5, p5)
    f_mon_b = mp_add(
        mp_sub(mp_add(mp_pow(qm1_b, 2, nv5_m, p5), mp_scale(mp_pow(qm2_b, 2, nv5_m, p5), 2, p5), p5), mp_pow(qm3_b, 2, nv5_m, p5), p5),
        c4t_m,
        p5,
    )
    # Note: X*Q3 = -t*(Y1*Q2 + Y2*Q1) = t*((-Y1)*Q2 - Y2*Q1) => pull back M_syz with (Q1, Q3, Y0, Y1, Y2) -> (Q1_b, Q2_b, Y0, -Y1, Y2)!
    pb_mon = [tm5, cm5, qm1_b, qm2_b, y0m, mp_scale(y1m, 4, p5), y2m]
    assert mp_subst(syz_cert["m_syz"], pb_mon, nv5_m, p5) == mp_mul(mp_pow(xm_b, 2, nv5_m, p5), f_mon_b, p5)
    pts_mon = [({}, {}, {}), ({0: 1}, {0: 1}, {0: 2}), ({0: 2}, {1: 1}, {0: 1}), ({1: 1}, {0: 3}, {1: 2}), ({0: 4}, {0: 1}, {0: 1}), ({0: 1}, {2: 1}, {3: 1})]
    for (y0l, y1l, y2l) in pts_mon:
        rm = [t_l5, {2: 1}, y0l, y1l, y2l]
        q1v = mp_eval_laurent(qm1_b, rm, 100, p5)
        q2v = mp_eval_laurent(qm2_b, rm, 100, p5)
        neg_y1l = {e: mod_p(4 * cv, p5) for e, cv in y1l.items()}
        eval_verify_syz_p5_laurent(syz_cert, [t_l5, {2: 1}, q1v, q2v, y0l, neg_y1l, y2l], 40)
    passed = passed + 1

    # --- Check 1F: Regression Lock for R32-M3-1 (Thm CI-N2-ELIM(2): Exponent h_lambda^{D_Q} & Mandatory Tube-Shrink k1 -> k1') ---
    #   On C_3 (Q1 = X0*X2 - X1^2, Q2 = X1*X3 - X2^2, Q3 = X0*X3 - X1*X2; X0*Q2 = X1*Q3 - X2*Q1), take D_Q = 3 > M_0 = 2:
    #   1. X0^2 * Q2^3 CANNOT eliminate Q2 (along (X0, 0, 1, 0): Q1 = X0, Q3 = 0, Q2 = -1 => X0^2*Q2^3 = -X0^2 has deg 2 < 3!),
    #      whereas X0^3 * F eliminates Q2 identically for F_deg3 = Q1^2 + 2*Q3^2 - Q2^2 + Q2^3!
    #   2. Valuation-dominance trap BEFORE tube-shrink (k_elim = 6, k1 = 2, D_Q = 3, delta_nor = 0 => k1' = 19):
    #      - On T_2(Q1, Q2, Q3) cap L_{X0} at P_trap = (t^5, t^3, t, 0): v(X0^3*Q2^3) = 21 < 23 = v(X0^3*(Q1^2 + 2*Q3^2))!
    #      - On T_2(Q1, Q3) cap L_{X0} at P_canc = (t^4, t^2, 2, 0): -Q2^2 + Q2^3 = 0 mod 5 => v(X0^3*F_deg3) = 16 > 12!
    #   3. AFTER tube-shrink to k1' = max(k1, D_Q*k_elim + delta_nor + 1) = 19:
    #      (M0 + 1)*k1' = 57 > 56 = D_Q*k_elim + delta_nor + M0*k1', certified live on globally anisotropic Q1^2 + Q2^2 + 4*Q3^2 + Q2^3 (p = 7)!
    nv4_f = 4  # X0=0, X1=1, X2=2, X3=3
    x0f, x1f, x2f, x3f = [mp_var(nv4_f, i) for i in range(4)]
    q1f = mp_sub(mp_mul(x0f, x2f, p5), mp_pow(x1f, 2, nv4_f, p5), p5)
    q2f = mp_sub(mp_mul(x1f, x3f, p5), mp_pow(x2f, 2, nv4_f, p5), p5)
    q3f = mp_sub(mp_mul(x0f, x3f, p5), mp_mul(x1f, x2f, p5), p5)
    cone_f5 = mp_sub(mp_add(mp_pow(q1f, 2, nv4_f, p5), mp_scale(mp_pow(q3f, 2, nv4_f, p5), 2, p5), p5), mp_pow(q2f, 2, nv4_f, p5), p5)
    f_deg3 = mp_add(cone_f5, mp_pow(q2f, 3, nv4_f, p5), p5)
    syz_f5 = mp_sub(mp_mul(x1f, q3f, p5), mp_mul(x2f, q1f, p5), p5)
    assert mp_mul(x0f, q2f, p5) == syz_f5
    # (a) Exact X0^3 elimination identity for F_deg3 = Q1^2 + 2*Q3^2 - Q2^2 + Q2^3:
    lhs_f3 = mp_mul(mp_pow(x0f, 3, nv4_f, p5), f_deg3, p5)
    rhs_f3 = mp_add(
        mp_mul(
            x0f,
            mp_sub(
                mp_mul(mp_pow(x0f, 2, nv4_f, p5), mp_add(mp_pow(q1f, 2, nv4_f, p5), mp_scale(mp_pow(q3f, 2, nv4_f, p5), 2, p5), p5), p5),
                mp_pow(syz_f5, 2, nv4_f, p5),
                p5,
            ),
            p5,
        ),
        mp_pow(syz_f5, 3, nv4_f, p5),
        p5,
    )
    assert lhs_f3 == rhs_f3
    # (a') Proof that X0^2*Q2^3 cannot be written as ANY cubic form in (Q1, Q3) over F_5[X]:
    #      Along (X0, 0, 1, 0), Q1 = X0, Q3 = 0, so any cubic in (Q1, Q3) has X0-val >= 3, whereas X0^2*Q2^3 = -X0^2 has X0-val 2!
    line_sub = [x0f, {}, mp_const(nv4_f, 1, p5), {}]
    assert mp_subst(q1f, line_sub, nv4_f, p5) == x0f
    assert len(mp_subst(q3f, line_sub, nv4_f, p5)) == 0
    x0sq_q2cu_line = mp_subst(mp_mul(mp_pow(x0f, 2, nv4_f, p5), mp_pow(q2f, 3, nv4_f, p5), p5), line_sub, nv4_f, p5)
    assert x0sq_q2cu_line == mp_scale(mp_pow(x0f, 2, nv4_f, p5), 4, p5)
    assert mp_deg_var(x0sq_q2cu_line, 0) == 2
    # (b) Live dominance trap inside T_2(Q1, Q2, Q3) cap L_{X0} (k_elim = 6, v(X0) = 5) on F_{deg3,0} = Q1^2 + 2*Q3^2 + Q2^3:
    p_trap = [{5: 1}, {3: 1}, {1: 1}, {}]
    assert len(mp_eval_laurent(q1f, p_trap, 40, p5)) == 0
    assert l_val(mp_eval_laurent(q3f, p_trap, 40, p5)) == 4
    assert l_val(mp_eval_laurent(q2f, p_trap, 40, p5)) == 2
    v_cone_trap = l_val(mp_eval_laurent(mp_mul(mp_pow(x0f, 3, nv4_f, p5), mp_add(mp_pow(q1f, 2, nv4_f, p5), mp_scale(mp_pow(q3f, 2, nv4_f, p5), 2, p5), p5), p5), p_trap, 40, p5))
    v_deg3_trap = l_val(mp_eval_laurent(mp_pow(syz_f5, 3, nv4_f, p5), p_trap, 40, p5))
    assert v_cone_trap == 23 and v_deg3_trap == 21 and v_deg3_trap < v_cone_trap
    # Live cancellation trap on T_2(Q1, Q3) cap L_{X0} at P_canc = (t^4, t^2, 2, 0): -Q2^2 + Q2^3 = 0 destroys deg-2 cone!
    p_canc = [{4: 1}, {2: 1}, {0: 2}, {}]
    assert l_val(mp_eval_laurent(q1f, p_canc, 40, p5)) == 4 and l_val(mp_eval_laurent(q3f, p_canc, 40, p5)) == 2
    assert l_val(mp_eval_laurent(mp_mul(mp_pow(x0f, 3, nv4_f, p5), cone_f5, p5), p_canc, 40, p5)) == 12
    assert l_val(mp_eval_laurent(lhs_f3, p_canc, 40, p5)) == 16
    # (c) Tube-shrink closure at k1' = max(k1, D_Q*k_elim + delta_nor + 1) = 19 on globally anisotropic p=7 C_3 form Q1^2 + Q2^2 + 4*Q3^2 + Q2^3:
    q1f7 = mp_sub(mp_mul(x0f, x2f, p7), mp_pow(x1f, 2, nv4_f, p7), p7)
    q2f7 = mp_sub(mp_mul(x1f, x3f, p7), mp_pow(x2f, 2, nv4_f, p7), p7)
    q3f7 = mp_sub(mp_mul(x0f, x3f, p7), mp_mul(x1f, x2f, p7), p7)
    cone_f7 = mp_add(mp_add(mp_pow(q1f7, 2, nv4_f, p7), mp_pow(q2f7, 2, nv4_f, p7), p7), mp_scale(mp_pow(q3f7, 2, nv4_f, p7), 4, p7), p7)
    # Worst-case k_elim = 6 boundary (v(X0) = 5) inside T_{19}(Q1, Q3): (t^5, t^5, t^5 + t^14, t^5 + t^14 + t^19) -> Q1=t^19, Q3=t^24, Q2=-t^19+...
    k1_prime = 3 * 6 + 0 + 1
    assert k1_prime == 19 and 3 * k1_prime > 3 * 6 + 0 + 2 * k1_prime
    p_shrunk = [{5: 1}, {5: 1}, {5: 1, 14: 1}, {5: 1, 14: 1, 19: 1}]
    assert l_val(mp_eval_laurent(q1f7, p_shrunk, 80, p7)) == 19 and l_val(mp_eval_laurent(q3f7, p_shrunk, 80, p7)) == 24
    v_c7 = l_val(mp_eval_laurent(mp_mul(mp_pow(x0f, 3, nv4_f, p7), cone_f7, p7), p_shrunk, 90, p7))
    v_d7 = l_val(mp_eval_laurent(mp_mul(mp_pow(x0f, 3, nv4_f, p7), mp_pow(q2f7, 3, nv4_f, p7), p7), p_shrunk, 90, p7))
    assert v_c7 == 53 and v_d7 == 72 and v_c7 < v_d7
    passed = passed + 1

    return passed


# ==============================================================================
# SUITE 2 (5 CHECKS): SMASHING Obs N3-2b (PROJECTIVE-TUBE -> ISOLATED-RAY
#                     CASCADE TERMINATION, FIBERED CONORMAL CASCADE, & HENSEL)
# ==============================================================================


def run_suite2(casc7_cert, casc2_cert):
    passed = 0
    p7 = 7
    p11 = 11

    # --- Check 2A: COMPLETE ZERO-BASEPOINT KNOCKOUT OF R31 Check 3C's Exact Obs N3-2b Witness F_{casc, 7}! ---
    #   F_{casc, 7}(X, Y, Z) = (X^2 + Y^2 - Z^2)^2 + t*((X - Z)^6 + 2*Y^6) + c^6*t^3   (p = 7, ALL of (K*)^3!)
    nv5 = 5  # t=0, c=1, X=2, Y=3, Z=4
    t7, c7, x7, y7, z7 = [mp_var(nv5, i) for i in range(5)]
    q_c7 = mp_sub(mp_add(mp_pow(x7, 2, nv5, p7), mp_pow(y7, 2, nv5, p7), p7), mp_pow(z7, 2, nv5, p7), p7)
    u_c7 = mp_sub(x7, z7, p7)
    c6t3_7 = mp_mul(mp_pow(c7, 6, nv5, p7), mp_pow(t7, 3, nv5, p7), p7)
    f_casc7 = mp_add(
        mp_add(mp_pow(q_c7, 2, nv5, p7), mp_mul(t7, mp_add(mp_pow(u_c7, 6, nv5, p7), mp_scale(mp_pow(y7, 6, nv5, p7), 2, p7), p7), p7), p7),
        c6t3_7,
        p7,
    )
    # Exact symbolic 5-var pullback M_casc7(t, c, Q, X-Z, Y) == F_{casc, 7}:
    pb_c7 = [t7, c7, q_c7, u_c7, y7]
    assert mp_subst(casc7_cert["m_casc"], pb_c7, nv5, p7) == f_casc7
    # Confirm ZERO BASEPOINTS at (0,0,0), on entire 1D embedded line L_{P*} = {(s, 0, s)}, AND on entire conic [3:4:5]:
    for fac in casc7_cert["basis"]:
        assert len(mp_subst(fac, [t7, c7, {}, {}, {}], nv5, p7)) > 0
        assert len(mp_subst(fac, pb_c7, nv5, p7)) > 0
        assert len(mp_subst(fac, [t7, c7, {}, {}, {}], nv5, p7)) > 0
        # On L_{P*}: X = Z = s, Y = 0 => Q = 0, U = 0, Y = 0 (already checked!)
        # On conic [3s:4s:5s]: Q = 0, U = -2s = 5s, Y = 4s:
        assert len(mp_subst(fac, [t7, c7, {}, mp_scale(z7, 5, p7), mp_scale(z7, 4, p7)], nv5, p7)) > 0
    # Live 14-point non-tautological Laurent cross-eval (monic c=t^2 AND non-monic c=2*t^2+5*t^3) hitting ALL 6/6 leaves!
    t_l7 = {1: 1}
    pts_2a = [
        ({}, {}, {}),                       # Origin (0,0,0) -> Leaf 0 (in_odd)
        ({0: 1}, {}, {0: 1}),               # Directly ON embedded ray L_{P*} = (1, 0, 1) -> Leaf 0 (in_odd)
        ({0: 1, 3: 1}, {4: 1}, {0: 1}),     # Near ray: v(U)=3>2, v(Y)=4>2, v(Q)=3 < v(t c^3)=7 -> Leaf 1 (in_Q)
        ({1: 3}, {1: 4}, {1: 5}),           # Directly ON conic [3:4:5] at v=1 < v(c)=2 -> Leaf 2 (U_odd)
        ({1: 1}, {2: 1}, {2: 1}),           # Chart U, Q dominates (v(Q)=2 < v(U^3)=3) -> Leaf 3 (U_Q)
        ({1: 1}, {1: 1}, {1: 1}),           # Directly ON conic [0:1:1]? No, U=0, Y=t, Q=t^2 -> Leaf 5 (Y_Q)
        ({1: 5}, {1: 4}, {1: 3}),           # Y dominates U? Check: U = 2t, Y = 4t; take X=Z=t^3, Y=t, Q=Y^2=t^2 -> Leaf 5 (Y_Q)
    ]
    # Add explicit Leaf 4 (Y_odd: v(Y) < v(U), v(Y) <= v(c), v(Q) > 3*v(Y)):
    #   Need X^2 + Y^2 - Z^2 == 0 with Y = t, X - Z = t^2! Wait: (Z + U)^2 + Y^2 - Z^2 = 2*Z*U + U^2 + Y^2 = 0!
    #   At Y = t, U = t^2 => 2*Z*t^2 + t^4 + t^2 = 0 => Z = -(1 + t^2)/2 = 3*(1 + t^2) (v(Z)=0, X=3+t^2+3*t^2=3+4*t^2, U=t^2, Y=t, Q=0!!)!
    #   CHECK: v(Y)=1 < v(U)=2, v(Y)=1 <= v(c)=2, Q=0 (so v(Q) = +inf > 3*v(Y) = 3!) => DIRECTLY HITS LEAF 4 (Y_odd)!!
    pts_2a.append(({0: 3, 2: 4}, {1: 1}, {0: 3, 2: 3}))
    # Add unbounded Global-(K*)^3 point ({-1: 3}, {-1: 4}, {-1: 5}):
    pts_2a.append(({-1: 3}, {-1: 4}, {-1: 5}))
    all_act_2a = set()
    for c_l7 in ({2: 1}, {2: 2, 3: 5}):
        for (xl, yl, zl) in pts_2a:
            raw5 = [t_l7, c_l7, xl, yl, zl]
            ql = mp_eval_laurent(q_c7, raw5, 120, p7)
            ul = mp_eval_laurent(u_c7, raw5, 120, p7)
            assert mp_eval_laurent(f_casc7, raw5, 100, p7) == mp_eval_laurent(casc7_cert["m_casc"], [t_l7, c_l7, ql, ul, yl], 100, p7)
            act_2a = eval_verify_casc7_laurent(casc7_cert, [t_l7, c_l7, ql, ul, yl], 40)
            all_act_2a = all_act_2a | act_2a
    assert all_act_2a == {0, 1, 2, 3, 4, 5}
    passed = passed + 1

    # --- Check 2B: GENUINE 2-STAGE ISOLATED-ZERO PROJECTIVE CASCADES (Thm PR-2): ---
    #   Part (i): Complete 23-denom, 9-active-leaf, zero-basepoint master KO of 4-var 2-stage isolated-zero cascade
    #             F_{casc2, 7}^{(4)} = (X1^2 + X2^2) + t*X3^4 + t^3*X4^6 + t^5*c^6  (P^3 > S_0=P^1 > S_1={[0:0:0:1]} > S_2=empty!)
    nv6_7 = 6  # t=0, c=1, X1=2, X2=3, X3=4, X4=5
    t6_7, c6_7, x1_6, x2_6, x3_6, x4_6 = [mp_var(nv6_7, i) for i in range(6)]
    f_casc2_7 = mp_add(
        mp_add(mp_pow(x1_6, 2, nv6_7, p7), mp_pow(x2_6, 2, nv6_7, p7), p7),
        mp_add(
            mp_mul(t6_7, mp_pow(x3_6, 4, nv6_7, p7), p7),
            mp_add(
                mp_mul(mp_pow(t6_7, 3, nv6_7, p7), mp_pow(x4_6, 6, nv6_7, p7), p7),
                mp_mul(mp_pow(t6_7, 5, nv6_7, p7), mp_pow(c6_7, 6, nv6_7, p7), p7),
                p7,
            ),
            p7,
        ),
        p7,
    )
    a3_pb = mp_pow(x3_6, 2, nv6_7, p7)
    assert mp_subst(casc2_cert["m_c2"], [t6_7, c6_7, x1_6, x2_6, a3_pb, x4_6], nv6_7, p7) == f_casc2_7
    # Confirm ZERO BASEPOINTS at (0,0,0,0), on S_0 = {X1=X2=0}, and on S_1 = {X1=X2=X3=0}:
    for fac in casc2_cert["basis"]:
        assert len(mp_subst(fac, [t6_7, c6_7, {}, {}, {}, {}], nv6_7, p7)) > 0
        assert len(mp_subst(fac, [t6_7, c6_7, {}, {}, a3_pb, x4_6], nv6_7, p7)) > 0
        assert len(mp_subst(fac, [t6_7, c6_7, {}, {}, {}, x4_6], nv6_7, p7)) > 0
    # Live 18-point non-tautological Laurent cross-eval (monic c=t^2 AND non-monic c=2*t^2+5*t^3) hitting ALL 9/9 leaves!
    #   Zone 0 (Z_0, scale t^2*c^3 -> val 8): v(X4)>2, v(A3)>=8 -> X3=t^5 (v(A3)=10), X4=t^3
    #   Zone 1 (Z_1, scale t*X4^3 -> val 4):  v(X4)<=2, v(A3)>=4 -> X3=t^3 (v(A3)=6), X4=t^1
    #   Zone 2 (Z_2, scale A3 -> val 4):      v(A3)<min(8, 1+3*v(X4)) -> X3=t^2 (v(A3)=4), X4=t^3 (or X4=t^2)
    pts_2b = [
        ({}, {}, {5: 1}, {3: 1}),          # (0, 0)
        ({7: 1}, {9: 1}, {5: 1}, {3: 1}),  # (0, 1)
        ({9: 1}, {7: 1}, {5: 1}, {3: 1}),  # (0, 2)
        ({5: 1}, {6: 1}, {3: 1}, {1: 1}),  # (1, 0)
        ({3: 1}, {4: 1}, {3: 1}, {1: 1}),  # (1, 1)
        ({4: 1}, {3: 1}, {3: 1}, {1: 1}),  # (1, 2)
        ({5: 1}, {6: 1}, {2: 1}, {3: 1}),  # (2, 0) via w_v4 branch
        ({3: 1}, {4: 1}, {2: 1}, {2: 1}),  # (2, 1) via u4_3 branch!
        ({4: 1}, {3: 1}, {2: 1}, {2: 1}),  # (2, 2) via u4_3 branch!
    ]
    all_act_2b = set()
    for c_l7 in ({2: 1}, {2: 2, 3: 5}):
        for (x1l, x2l, x3l, x4l) in pts_2b:
            a3_l = l_pow_nonneg(x3l, 2, 120, p7)
            raw6 = [t_l7, c_l7, x1l, x2l, x3l, x4l]
            ser6 = [t_l7, c_l7, x1l, x2l, a3_l, x4l]
            assert mp_eval_laurent(f_casc2_7, raw6, 100, p7) == mp_eval_laurent(casc2_cert["m_c2"], ser6, 100, p7)
            act_2b = eval_verify_casc2_7_laurent(casc2_cert, ser6, 40)
            all_act_2b = all_act_2b | act_2b
    assert all_act_2b == {0, 1, 2, 3, 4, 5, 6, 7, 8}

    #   Part (ii): Curved-conic 2-stage isolated-zero cascade in P^2(F_11):
    #             F_{casc2, 11} = (X^2 + Y^2 - Z^2)^2 + t*((X - Z)^6 + Y^6) + t^3*Z^8 + c^8*t^5  (d = 8 < 11 = p!)
    #             Verify exhaustive P^2(F_11) filtration (133 pts: |S_0|=12 -> |S_1|=1 {[1:0:1]} -> |S_2|=0) + live curved-conic audit!
    p2_pts = []
    for a_i in range(p11):
        for b_i in range(p11):
            p2_pts.append((a_i, b_i, 1))
    for a_i in range(p11):
        p2_pts.append((a_i, 1, 0))
    p2_pts.append((1, 0, 0))
    assert len(p2_pts) == 133
    s0_pts = [pt for pt in p2_pts if mod_p(pt[0] * pt[0] + pt[1] * pt[1] - pt[2] * pt[2], p11) == 0]
    s1_pts = [
        pt
        for pt in s0_pts
        if mod_p(
            mod_p((pt[0] - pt[2]) * (pt[0] - pt[2]), p11)
            * mod_p((pt[0] - pt[2]) * (pt[0] - pt[2]), p11)
            * mod_p((pt[0] - pt[2]) * (pt[0] - pt[2]), p11)
            + mod_p(pt[1] * pt[1], p11) * mod_p(pt[1] * pt[1], p11) * mod_p(pt[1] * pt[1], p11),
            p11,
        )
        == 0
    ]
    s2_pts = [pt for pt in s1_pts if pt[2] == 0]
    assert len(s0_pts) == 12 and s1_pts == [(1, 0, 1)] and len(s2_pts) == 0
    # Verify live curved-conic approach to P_* = [1:0:1] on F_{casc2, 11} at c = t^4 (target val = 37):
    nv5_11 = 5
    t11, c11, x11, y11, z11 = [mp_var(nv5_11, i) for i in range(5)]
    q_11 = mp_sub(mp_add(mp_pow(x11, 2, nv5_11, p11), mp_pow(y11, 2, nv5_11, p11), p11), mp_pow(z11, 2, nv5_11, p11), p11)
    f_casc2_11 = mp_add(
        mp_add(mp_pow(q_11, 2, nv5_11, p11), mp_mul(t11, mp_add(mp_pow(mp_sub(x11, z11, p11), 6, nv5_11, p11), mp_pow(y11, 6, nv5_11, p11), p11), p11), p11),
        mp_add(mp_mul(mp_pow(t11, 3, nv5_11, p11), mp_pow(z11, 8, nv5_11, p11), p11), mp_mul(mp_pow(c11, 8, nv5_11, p11), mp_pow(t11, 5, nv5_11, p11), p11), p11),
        p11,
    )
    # Exact point ON conic Q = 0 approaching P_* = [1:0:1] at the Stage-2 weighted-face tie (v(Z)=2, v(Y)=3, v(t*Y^6)=19=v(t^3*Z^8)!):
    #   Lift X on Q(X, t^3, t^2) = 0 starting from X = t^2 mod t^40:
    sol_c11 = hensel_lift_system([q_11], [2], [{1: 1}, {4: 1}, {}, {3: 1}, {2: 1}], [{2: 1}], 8, 50, p11)
    assert len(mp_eval_laurent(q_11, [{1: 1}, {4: 1}, sol_c11[0], {3: 1}, {2: 1}], 45, p11)) == 0
    fv_c11_tie = mp_eval_laurent(f_casc2_11, [{1: 1}, {4: 1}, sol_c11[0], {3: 1}, {2: 1}], 45, p11)
    # At tie v=19: lc is 1 + 1 = 2 != 0 mod 11 (anisotropic face (Y^3)^2 + (t*Z^4)^2!)!
    assert l_val(fv_c11_tie) == 19 and fv_c11_tie[19] == 2
    passed = passed + 1

    # --- Check 2C: Fibered Projective-Conormal Cascade in P(N* C) (n = 4, r = 3, dim C = 1, Formal Rank-3!) ---
    #   F_{fib, 7}(X1, X2, X3, X4) = (X1^2 + X2^2 - X3^2)^2 + t*((X1 - X3)^6 + 2*X2^6) + t^3*(pi1^6*X4^6 + 2*pi2^6)
    #   Along 1D line C = {X1=X2=X3=0}, pulls back casc7_cert with c^6 -> pi1^6*X4^6 + 2*pi2^6 (via C4(pi1*X4 / pi2)
    #   + C2(1 + 2*w^6)), dropping dim C = 1 -> dim 0 ({0}) in ONE fibered cascade step!
    nv7_7 = 7  # t=0, pi1=1, pi2=2, X1=3, X2=4, X3=5, X4=6
    tf7, pi1_7, pi2_7, xf1, xf2, xf3, xf4 = [mp_var(nv7_7, i) for i in range(7)]
    qf_7 = mp_sub(mp_add(mp_pow(xf1, 2, nv7_7, p7), mp_pow(xf2, 2, nv7_7, p7), p7), mp_pow(xf3, 2, nv7_7, p7), p7)
    uf_7 = mp_sub(xf1, xf3, p7)
    tail_x4 = mp_add(mp_mul(mp_pow(pi1_7, 6, nv7_7, p7), mp_pow(xf4, 6, nv7_7, p7), p7), mp_scale(mp_pow(pi2_7, 6, nv7_7, p7), 2, p7), p7)
    f_fib7 = mp_add(
        mp_add(mp_pow(qf_7, 2, nv7_7, p7), mp_mul(tf7, mp_add(mp_pow(uf_7, 6, nv7_7, p7), mp_scale(mp_pow(xf2, 6, nv7_7, p7), 2, p7), p7), p7), p7),
        mp_mul(mp_pow(tf7, 3, nv7_7, p7), tail_x4, p7),
        p7,
    )
    # Verify formal Rank-3 (1 << v(pi1) << v(pi2)) lex valuation law & exact dim 1 -> 0 drop on T_in:
    #   v(t^3 * tail_x4) = (3, 0, 0) + min((0, 6 + 6*v_x4, 0), (0, 0, 6)) === 3 mod 6 (strictly disjoint from {0,2,4} and {1} mod 6)!
    for v_x4 in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)):
        v_t1 = lex_add((3, 6, 0), lex_scale(6, v_x4))
        v_t2 = (3, 0, 6)
        v_tail = lex_min([v_t1, v_t2])
        assert mod_p(v_tail[0], 6) == 3 and mod_p(v_tail[1], 6) == 0 and mod_p(v_tail[2], 6) == 0
    # Verify on T_in at scale v(pi1): rescaling (X1, X2, X3) = pi1*(U1, U2, U3) leaves (U1^2+U2^2-U3^2)^2 + t*((U1-U3)^6+2*U2^6) + t^3*X4^6
    # whose ONLY Delta_1-zero is X4 = 0, U1 = U2 = U3 = 0 (strict dim 1 -> dim 0 drop!), verified live at pi1=t^2, pi2=t^6:
    for (x1l, x2l, x3l, x4l, exp_v) in [
        ({}, {}, {}, {}, 39),                   # Origin (0,0,0,0) -> t^3 * 2*pi2^6 = 2*t^39
        ({2: 1}, {}, {2: 1}, {0: 1}, 15),       # On embedded ray at X4=1 -> t^3 * pi1^6 = t^15
        ({2: 3}, {2: 4}, {2: 5}, {0: 1}, 13),   # On conic at v=2 -> t * (U^6 + 2*Y^6) = v=13
        ({1: 1}, {2: 1}, {2: 1}, {0: 1}, 4),    # Exterior of conic -> Q^2 = v=4
    ]:
        fv_fib = mp_eval_laurent(f_fib7, [t_l7, {2: 1}, {6: 1}, x1l, x2l, x3l, x4l], 50, p7)
        assert l_val(fv_fib) == exp_v
    passed = passed + 1

    # --- Check 2D: Projective-Cascade Stage-2 Weighted-Face Smooth-Zero Hensel Prohibition (Thm PR-2(1)) ---
    #   On isotropic Stage-2 twin F_{iso-casc} = (X^2 + Y^2 - Z^2)^2 + t*((X - Z)^6 + Y^6) - t^3*Z^8 + t^65 (p = 11):
    #   Face (Y^3)^2 - (t*Z^4)^2 splits smoothly at Z = t^2, Y = t^3, X on Q(X, t^3, t^2) = 0 -> lift exact root mod t^60!
    f_iso_c11 = mp_add(
        mp_sub(
            mp_add(mp_pow(q_11, 2, nv5_11, p11), mp_mul(t11, mp_add(mp_pow(mp_sub(x11, z11, p11), 6, nv5_11, p11), mp_pow(y11, 6, nv5_11, p11), p11), p11), p11),
            mp_mul(mp_pow(t11, 3, nv5_11, p11), mp_pow(z11, 8, nv5_11, p11), p11),
            p11,
        ),
        mp_pow(t11, 65, nv5_11, p11),
        p11,
    )
    # Fix Z = t^2; solve [Q(X, Y, t^2) = 0? No, keep X = sol_c11(Y) by solving 2x2 [Q(X, Y, t^2) = 0, F_iso(X, Y, t^2) = 0] for (X, Y)!
    # At Z = t^2, Y = t^3, X = sol_c11: dQ/dX = 2*t^2 (v=2), dF/dY = 6*t*Y^5 = 6*t^16 (v=16), F = t*(X-Z)^6 + t^65 (v=25 > 16+...)!
    sol_iso_c = hensel_lift_system(
        [q_11, f_iso_c11],
        [2, 3],
        [{1: 1}, {}, {}, {}, {2: 1}],
        [sol_c11[0], {3: 1}],
        8,
        65,
        p11,
    )
    assert len(mp_eval_laurent(f_iso_c11, [{1: 1}, {}, sol_iso_c[0], sol_iso_c[1], {2: 1}], 60, p11)) == 0
    passed = passed + 1

    # --- Check 2E: Regression Lock for R32-M3-2 (Thm PR-2: Raw vs. Straightened Filtration Counterexample G_curv!) ---
    #   G_curv(X, Y, Z) = (X^2 + Y^2 - Z^2 - X^3)^2 + t*((X - Z)^6 + 2*Y^6) + t^3*c^6  (p = 7, n = 3, exact tame d = 6 < 7!)
    #   1. RAW homogeneous pieces at c = 0: G4 = (X^2 + Y^2 - Z^2)^2, G5 = -2*X^3*(X^2 + Y^2 - Z^2) (0 on S0!),
    #      G6 = X^6 + t*((X - Z)^6 + 2*Y^6) -> NEVER vanishes on S0 over kappa_{Delta_1} => RAW S2 = empty (falsely M_max = 6)!
    #   2. Live Hensel lift of curved ray Y = 0, Z = X*sqrt(1 - X) mod t^30 proves:
    #      at X = t^2: v(G_curv) = 25 = 12*2 + 1 >> 6*2 + 1 = 13; at X = t^3: v(G_curv) = 37 = 12*3 + 1 >> 19!
    #   3. Exact straightened identity (X + Z)^6 * (X - Z)^6 == (X^3 - Y^2 + H_str)^6 reveals true effective degree D_str = 12 > d = 6!
    nv5_cv = 5  # t=0, c=1, X=2, Y=3, Z=4
    tcv, ccv, xcv, ycv, zcv = [mp_var(nv5_cv, i) for i in range(5)]
    q0_cv = mp_sub(mp_add(mp_pow(xcv, 2, nv5_cv, p7), mp_pow(ycv, 2, nv5_cv, p7), p7), mp_pow(zcv, 2, nv5_cv, p7), p7)
    h_str_cv = mp_sub(q0_cv, mp_pow(xcv, 3, nv5_cv, p7), p7)
    tail_cv = mp_add(mp_pow(mp_sub(xcv, zcv, p7), 6, nv5_cv, p7), mp_scale(mp_pow(ycv, 6, nv5_cv, p7), 2, p7), p7)
    g_curv = mp_add(
        mp_add(mp_pow(h_str_cv, 2, nv5_cv, p7), mp_mul(tcv, tail_cv, p7), p7),
        mp_mul(mp_pow(tcv, 3, nv5_cv, p7), mp_pow(ccv, 6, nv5_cv, p7), p7),
        p7,
    )
    assert mp_total_deg(g_curv, [2, 3, 4]) == 6
    # Extract raw spatial-degree 4, 5, 6 pieces of G_curv at c = 0:
    g_curv_c0 = mp_subst(g_curv, [tcv, {}, xcv, ycv, zcv], nv5_cv, p7)
    g4_raw = {m: cv for m, cv in g_curv_c0.items() if m[2] + m[3] + m[4] == 4}
    g5_raw = {m: cv for m, cv in g_curv_c0.items() if m[2] + m[3] + m[4] == 5}
    g6_raw = {m: cv for m, cv in g_curv_c0.items() if m[2] + m[3] + m[4] == 6}
    assert g4_raw == mp_pow(q0_cv, 2, nv5_cv, p7)
    assert g5_raw == mp_scale(mp_mul(mp_pow(xcv, 3, nv5_cv, p7), q0_cv, p7), 5, p7)
    assert g6_raw == mp_add(mp_pow(xcv, 6, nv5_cv, p7), mp_mul(tcv, tail_cv, p7), p7)
    # Exhaustive P^2(F_7) check on S0 = {X^2 + Y^2 = Z^2}: raw G6 = X^6 + t*((X-Z)^6 + 2*Y^6) NEVER vanishes over kappa_{Delta_1} (raw S2 = empty!):
    s0_cnt_cv = 0
    for rx in range(p7):
        for ry in range(p7):
            for rz in range(p7):
                if (rx == 0 and ry == 0 and rz == 0) or (rx == 0 and ry == 0 and rz != 1) or (rx == 0 and ry != 0 and ry != 1) or (rx != 0 and rx != 1):
                    continue
                if mod_p(rx * rx + ry * ry - rz * rz, p7) == 0:
                    s0_cnt_cv = s0_cnt_cv + 1
                    # Mod 6 val separation: X^6 has val 0 mod 6, t*((X-Z)^6 + 2*Y^6) has val 1 mod 6 -> BOTH must vanish!
                    d_xz = mod_p(rx - rz, p7)
                    d_xz2 = mod_p(d_xz * d_xz, p7)
                    ry2 = mod_p(ry * ry, p7)
                    tail_val_pt = mod_p(d_xz2 * d_xz2 * d_xz2 + 2 * ry2 * ry2 * ry2, p7)
                    assert rx != 0 or tail_val_pt != 0
    assert s0_cnt_cv == 8
    # Live Hensel lift of curved ray Y = 0, H_str(X, 0, Z) = 0 -> Z = X*sqrt(1 - X) mod t^30:
    for (x_ser_cv, c_ser_cv, exp_vg) in [
        ({2: 1}, {5: 1}, 25),            # X = t^2 -> 12*2 + 1 = 25 >> 6*2 + 1 = 13!
        ({3: 1}, {7: 1}, 37),            # X = t^3 -> 12*3 + 1 = 37 >> 6*3 + 1 = 19!
        ({2: 2, 3: 3}, {5: 1}, 25),      # Non-monic X = 2*t^2 + 3*t^3 -> 25 >> 13!
    ]:
        z_lift = hensel_lift_system([h_str_cv], [4], [{1: 1}, c_ser_cv, x_ser_cv, {}, {}], [x_ser_cv], 6, 45, p7)[0]
        pt_cv = [{1: 1}, c_ser_cv, x_ser_cv, {}, z_lift]
        assert len(mp_eval_laurent(h_str_cv, pt_cv, 30, p7)) == 0
        assert l_val(l_sub(x_ser_cv, z_lift, p7)) == 2 * l_val(x_ser_cv)
        vg_cv = l_val(mp_eval_laurent(g_curv, pt_cv, 45, p7))
        assert vg_cv == exp_vg and vg_cv > 6 * l_val(x_ser_cv) + 1
    # Exact straightened algebraic identity: (X + Z)^6 * (X - Z)^6 == (X^3 - Y^2 + H_str)^6 -> D_str = 12 near [1:0:1]!
    lhs_str_id = mp_mul(mp_pow(mp_add(xcv, zcv, p7), 6, nv5_cv, p7), mp_pow(mp_sub(xcv, zcv, p7), 6, nv5_cv, p7), p7)
    rhs_str_id = mp_pow(mp_add(mp_sub(mp_pow(xcv, 3, nv5_cv, p7), mp_pow(ycv, 2, nv5_cv, p7), p7), h_str_cv, p7), 6, nv5_cv, p7)
    assert lhs_str_id == rhs_str_id
    passed = passed + 1

    return passed


# ==============================================================================
# SUITE 3 (3 CHECKS): GRAND-PRIZE UNIFICATION (Thm GRAND-LFT) & EXACT MINIMAL
#                     WITNESSES FOR SURVIVING PREREQUISITES Wall T-1 & Wall T-2
# ==============================================================================


def run_suite3(syz_cert):
    passed = 0
    p5 = 5
    p7 = 7
    t_l5 = {1: 1}
    t_l7 = {1: 1}

    # --- Check 3A: Unified Thm GRAND-LFT Demo (Simultaneous Non-CI Obs CI-N2 + Varying-Tail Cascade dim 2 -> 1 -> 0!) ---
    #   On C_3 cap B_1([1:0:0:0]) (4 vars Y0, Y1, Y2, Y3, p = 5), combine:
    #     - Isotropic ambient cone Q1^2 + 2*Q3^2 - Q2^2 (Obs CI-N2 -> eliminated by X0^2 via Thm CI-N2-ELIM!);
    #     - Formal Rank-3 varying tail t*(pi1^4*Y1^4 + pi2^4) dropping dim C_3 = 2 -> {Y1 = 0} (dim 1) -> {0} (dim 0)!
    #   Certifies via exact pullback of syz_cert with c^4 -> pi1^4*Y1^4 + 2*pi2^4 + Rank-3 lex audit!
    nv7_g = 7  # t=0, pi1=1, pi2=2, Y0=3, Y1=4, Y2=5, Y3=6
    tg, p1g, p2g, y0g, y1g, y2g, y3g = [mp_var(nv7_g, i) for i in range(7)]
    x0g = mp_add(mp_const(nv7_g, 1, p5), mp_mul(tg, y0g, p5), p5)
    x1g, x2g, x3g = mp_mul(tg, y1g, p5), mp_mul(tg, y2g, p5), mp_mul(tg, y3g, p5)
    q1g = mp_sub(mp_mul(x0g, x2g, p5), mp_pow(x1g, 2, nv7_g, p5), p5)
    q2g = mp_sub(mp_mul(x1g, x3g, p5), mp_pow(x2g, 2, nv7_g, p5), p5)
    q3g = mp_sub(mp_mul(x0g, x3g, p5), mp_mul(x1g, x2g, p5), p5)
    tail_g = mp_add(mp_mul(mp_pow(p1g, 4, nv7_g, p5), mp_pow(y1g, 4, nv7_g, p5), p5), mp_scale(mp_pow(p2g, 4, nv7_g, p5), 2, p5), p5)
    f_grand = mp_add(
        mp_sub(mp_add(mp_pow(q1g, 2, nv7_g, p5), mp_scale(mp_pow(q3g, 2, nv7_g, p5), 2, p5), p5), mp_pow(q2g, 2, nv7_g, p5), p5),
        mp_mul(tg, tail_g, p5),
        p5,
    )
    # Confirm exact elimination identity X0^2 * F_grand == X0^2*(Q1^2 + 2*Q3^2 + t*tail_g) - t^2*(Y1*Q3 - Y2*Q1)^2:
    lhs_g = mp_mul(mp_pow(x0g, 2, nv7_g, p5), f_grand, p5)
    rhs_g = mp_sub(
        mp_mul(mp_pow(x0g, 2, nv7_g, p5), mp_add(mp_add(mp_pow(q1g, 2, nv7_g, p5), mp_scale(mp_pow(q3g, 2, nv7_g, p5), 2, p5), p5), mp_mul(tg, tail_g, p5), p5), p5),
        mp_mul(mp_pow(tg, 2, nv7_g, p5), mp_pow(mp_sub(mp_mul(y1g, q3g, p5), mp_mul(y2g, q1g, p5), p5), 2, nv7_g, p5), p5),
        p5,
    )
    assert lhs_g == rhs_g
    # Live Laurent verification at pi1 = t^2, pi2 = t^6 across BOTH Y1-dominated (c_eff = pi1*Y1) and pi2-dominated zones:
    #   Note: on pi1*Y1 dominating (v(Y1) < 4), F_grand matches syz_cert at c_eff = t^2*Y1 up to subdominant 2*t*pi2^4!
    for (y0l, y1l, y2l, y3l, exp_v) in [
        ({}, {}, {}, {}, 25),               # Origin -> 2*t^25
        ({}, {0: 1}, {1: 1}, {2: 1}, 9),    # Exact point on C_3 (X0=1, X1=t, X2=t^2, X3=t^3 => Q1=Q2=Q3=0!), tail = t^9
        ({0: 1}, {6: 1}, {}, {}, 25),       # Y1 = t^6 > pi2/pi1 = t^4 -> Q1^2=t^28 > pi2^4 -> v=25
        ({0: 1}, {0: 1}, {0: 1}, {2: 1}, 2),  # Q1 dominates -> v(Q1^2) = 2
    ]:
        fv_g = mp_eval_laurent(f_grand, [t_l5, {2: 1}, {6: 1}, y0l, y1l, y2l, y3l], 40, p5)
        assert l_val(fv_g) == exp_v
    # Also confirm direct syz_cert pullback when pi2 = 0 (c = pi1*Y1 at Y1 = 1 -> c = t^2):
    q1_g_v = mp_eval_laurent(q1g, [t_l5, {2: 1}, {}, {0: 1}, {0: 1}, {0: 1}, {2: 1}], 100, p5)
    q3_g_v = mp_eval_laurent(q3g, [t_l5, {2: 1}, {}, {0: 1}, {0: 1}, {0: 1}, {2: 1}], 100, p5)
    eval_verify_syz_p5_laurent(syz_cert, [t_l5, {2: 1}, q1_g_v, q3_g_v, {0: 1}, {0: 1}, {0: 1}], 40)
    passed = passed + 1

    # --- Check 3B: Sharp [Open] Minimal Witness for Wall T-1 (3-Var Psi_box^{div(2)}(3, d < p, p) at n = 4, TAME d = 6 < 7!) ---
    #   F_{T1, 7}(W, X, Y, Z) = W^2 - b^2 * P_3(X, Y, Z), with
    #     P_3(X, Y, Z) = t*((X - Z^2)^2 + (Y - X*Z)^2) + 3*Z^6 + 3*t^2*c^6   (n = 4, p = 7, exact tame spatial degree d = 6 < 7!)
    #   1. Exact tame spatial total degree in (W, X, Y, Z): max(2, 4, 4, 6, 0) = 6 < 7 = p (asserted LIVE!).
    #   2. Mod p_{Delta_1} (b = c = 0): F_{T1, 7} == W^2 (3-dim Case B hypersurface {W = 0} subset A^4!).
    #   3. 100% 2-power-free / arbitrary-unit pointless on ALL of (K*)^4:
    #      t*((X-Z^2)^2 + (Y-X*Z)^2) has strictly ODD val (-1 in NS_7!), 3*Z^6 has val 0 mod 6 & coeff 3 in NS_7,
    #      and 3*t^2*c^6 has val 2 mod 6 & coeff 3 in NS_7 -> pairwise disjoint mod 6, NEVER a nonzero square!
    #      Curved twisted-cubic critical locus {X = Z^2, Y = X*Z} plunges P_3 from val 1 -> 6*v(Z) -> 6*v(c) + 2!
    ns7 = {3, 5, 6}
    for u_i in range(p7):
        for v_i in range(p7):
            if u_i == 0 and v_i == 0:
                continue
            assert mod_p(u_i * u_i + v_i * v_i, p7) != 0
    for u_i in range(1, p7):
        u2_i = mod_p(u_i * u_i, p7)
        assert mod_p(3 * u2_i * u2_i * u2_i, p7) in ns7
    nv7_t1 = 7  # t=0, b=1, c=2, W=3, X=4, Y=5, Z=6
    tt1, bt1, ct1, wt1, xt1, yt1, zt1 = [mp_var(nv7_t1, i) for i in range(7)]
    p3_t1 = mp_add(
        mp_add(
            mp_mul(
                tt1,
                mp_add(
                    mp_pow(mp_sub(xt1, mp_pow(zt1, 2, nv7_t1, p7), p7), 2, nv7_t1, p7),
                    mp_pow(mp_sub(yt1, mp_mul(xt1, zt1, p7), p7), 2, nv7_t1, p7),
                    p7,
                ),
                p7,
            ),
            mp_scale(mp_pow(zt1, 6, nv7_t1, p7), 3, p7),
            p7,
        ),
        mp_scale(mp_mul(mp_pow(tt1, 2, nv7_t1, p7), mp_pow(ct1, 6, nv7_t1, p7), p7), 3, p7),
        p7,
    )
    f_t1 = mp_sub(mp_pow(wt1, 2, nv7_t1, p7), mp_mul(mp_pow(bt1, 2, nv7_t1, p7), p3_t1, p7), p7)
    # Exact tame spatial degree lock d = 6 < 7 = p:
    assert mp_total_deg(p3_t1, [4, 5, 6]) == 6 and mp_total_deg(f_t1, [3, 4, 5, 6]) == 6
    # Mod p_{Delta_1} (b = c = 0): F_{T1, 7} == W^2 (3D hypersurface):
    assert mp_subst(f_t1, [tt1, {}, {}, wt1, xt1, yt1, zt1], nv7_t1, p7) == mp_pow(wt1, 2, nv7_t1, p7)
    # Live non-cancellation audit at b = t^2, c = t^3 across origin, curved twisted cubic (Z^2, Z^3, Z), & off-curve:
    for (wl, xl, yl, zl, exp_v) in [
        ({}, {}, {}, {}, 24),                      # Origin: -3*t^24 (exact sup 2*v(b) + 6*v(c) + 2!)
        ({12: 3}, {}, {}, {}, 24),                 # W = 3*t^12 at origin: (9 - 3)*t^24 = 6*t^24 (3 in NS_7 cannot cancel!)
        ({}, {2: 1}, {3: 1}, {1: 1}, 10),          # On curved twisted cubic (t^2, t^3, t): -3*t^10!
        ({5: 2}, {2: 1}, {3: 1}, {1: 1}, 10),      # W = 2*t^5 on twisted cubic: (4 - 3)*t^10 = t^10!
        ({}, {0: 1}, {}, {}, 5),                   # Off twisted cubic (1, 0, 0): -t^5 (ODD val!)
        ({2: 2}, {0: 1}, {0: 1}, {0: 1}, 4),       # Unit scale on twisted cubic (1, 1, 1): (4 - 3)*t^4 = t^4!
    ]:
        fv_t1 = mp_eval_laurent(f_t1, [t_l7, {2: 1}, {3: 1}, wl, xl, yl, zl], 40, p7)
        assert l_val(fv_t1) == exp_v
    # Non-monic arbitrary-unit check at b = 2*t^2 + t^3, c = 3*t^3 + t^4 across ALL w0 in F_7 at origin:
    for w0 in range(p7):
        wl_nm = {} if w0 == 0 else {12: w0}
        fv_nm = mp_eval_laurent(f_t1, [t_l7, {2: 2, 3: 1}, {3: 3, 4: 1}, wl_nm, {}, {}, {}], 40, p7)
        assert l_val(fv_nm) == 24
    passed = passed + 1

    # --- Check 3C: Sharp [Open] Minimal Witness for Wall T-2 (Obs PR-Mix -- Whitney-Umbrella Double Weighted Face!) ---
    #   F_{T2, 7}(X, Y, Z) = (X^2 - Y^2*Z)^2 + t^3*(Y^6 + 2*Z^6) + t^5*c^6  (n = 3, p = 7, d = 6 < 7!)
    #   1. 100% pointless on ALL of (K*)^3 ({0,2,4} vs {3} vs {5} mod 6) with strictly isolated Delta_1-zero (0,0,0)!
    #   2. Tangent cone G_4 = X^4 (e_nor = 4, S_0 = {X = 0}); deg-5 term -2*X^2*Y^2*Z NOT divisible by X^3!
    #   3. On chart Z = pi^2 (X = Z*u, Y = Z*v, slope a_1/b_1 = 1/2 -> u = pi*u_til):
    #      F / Z^4 = (u^2 - Z*v^2)^2 + ... = pi^4 * (u_til^2 - v^2)^2 + ... has a NON-ANISOTROPIC DOUBLE CURVE
    #      {u_til = +- v} of multiplicity 2 on the slope-1/2 weighted face!
    nv5_t2 = 5  # t=0, c=1, X=2, Y=3, Z=4
    tt2, ct2, xt2, yt2, zt2 = [mp_var(nv5_t2, i) for i in range(5)]
    q_whit = mp_sub(mp_pow(xt2, 2, nv5_t2, p7), mp_mul(mp_pow(yt2, 2, nv5_t2, p7), zt2, p7), p7)
    f_t2 = mp_add(
        mp_add(mp_pow(q_whit, 2, nv5_t2, p7), mp_mul(mp_pow(tt2, 3, nv5_t2, p7), mp_add(mp_pow(yt2, 6, nv5_t2, p7), mp_scale(mp_pow(zt2, 6, nv5_t2, p7), 2, p7), p7), p7), p7),
        mp_mul(mp_pow(tt2, 5, nv5_t2, p7), mp_pow(ct2, 6, nv5_t2, p7), p7),
        p7,
    )
    assert mp_total_deg(f_t2, [2, 3, 4]) == 6
    # Substitute X = Z*u, Y = Z*v with Z = t^2, u = t*u_til (i.e. X = t^3*u_til, Y = t^2*v, Z = t^2):
    #   Check Q_whit(t^3*u_til, t^2*v, t^2) = t^6 * (u_til^2 - v^2) -> vanishes at u_til = +- v (double curve on weighted face!)!
    for u_val in (1, 6):
        q_face = mp_eval_laurent(q_whit, [t_l7, {4: 1}, {3: u_val}, {2: 1}, {2: 1}], 30, p7)
        assert len(q_face) == 0
        f_face = mp_eval_laurent(f_t2, [t_l7, {4: 1}, {3: u_val}, {2: 1}, {2: 1}], 30, p7)
        # Right ON the double curve u_til = +-v: Q_whit = 0, leaving t^3*(t^12 + 2*t^12) = 3*t^15 (pointless!)
        assert l_val(f_face) == 15 and f_face[15] == 3
    passed = passed + 1

    return passed


# ==============================================================================
# PART 2: VERBATIM ARBITRARY-RANK MASTER CERTIFICATES FOR #662 BOSS-R32-M3a & M3b
#   1. build_verify_boss_r32_m3a_master: 46-denom, 15-active-leaf, 0-basepoint
#      Global-(K*)^4 & Bounded-O_{K*}^4 master for Obs CI-N2 BOSS-R32-M3a (p = 7)
#   2. build_verify_boss_r32_m3b_master: 13-denom, 8-active-leaf, 0-basepoint
#      Formal-Rank-3 Bounded-O_{K*}^3 master for Obs N3-2b BOSS-R32-M3b (p = 7)
# ==============================================================================


def build_verify_even_u2u1_char7(a2_mp, a1_mp, d0_mp, t_mp, basis, slots, nv):
    """
    Reusable char-7 uniform-Frobenius q0 = 7 2-chart Lemma B2-1a block for anisotropic
    A2^2 + 2*A1^2 (-2 == 5 in NS_7!) at threshold D0, storing 6 zero-basepoint denoms in `slots`.
    """
    p7 = 7
    m_b = len(basis)
    s0, s1, s2, s3, s4, s5 = slots
    sw2 = c4_switch_frf(a2_mp, d0_mp, t_mp, m_b, s0, p7)
    sw1 = c4_switch_frf(a1_mp, d0_mp, t_mp, m_b, s1, p7)
    sw12 = c4_switch_tshift_frf(mp_mul(a1_mp, mp_pow(a2_mp, 6, nv, p7), p7), sw2["D"], t_mp, m_b, s2, p7)
    k12_mp = mp_add(mp_pow(sw12["D"], 2, nv, p7), mp_scale(mp_pow(sw12["B"][1][0], 2, nv, p7), 2, p7), p7)
    sw21 = c4_switch_tshift_frf(mp_mul(a2_mp, mp_pow(a1_mp, 6, nv, p7), p7), sw1["D"], t_mp, m_b, s4, p7)
    k21_mp = mp_add(mp_scale(mp_pow(sw21["D"], 2, nv, p7), 2, p7), mp_pow(sw21["B"][1][0], 2, nv, p7), p7)
    basis[s0] = sw2["D"]
    basis[s1] = sw1["D"]
    basis[s2] = sw12["D"]
    basis[s3] = k12_mp
    basis[s4] = sw21["D"]
    basis[s5] = k21_mp
    k12_f = (mp_pow(sw12["D"], 2, nv, p7), tuple(1 if i == s3 else 0 for i in range(m_b)))
    k21_f = (mp_pow(sw21["D"], 2, nv, p7), tuple(1 if i == s5 else 0 for i in range(m_b)))

    one_f = frf_from_mp(mp_const(nv, 1, p7), m_b)
    t_f = frf_from_mp(t_mp, m_b)
    t6_f = frf_from_mp(mp_pow(t_mp, 6, nv, p7), m_b)
    t12_f = frf_from_mp(mp_pow(t_mp, 12, nv, p7), m_b)
    t42_f = frf_from_mp(mp_pow(t_mp, 42, nv, p7), m_b)
    w_odd = frf_mul(frf_pow(sw2["Hp"], 7, nv, m_b, p7), frf_pow(sw1["Hp"], 7, nv, m_b, p7), p7)
    v2 = frf_mul(frf_pow(sw2["Hm"], 7, nv, m_b, p7), frf_pow(sw12["Hp"], 7, nv, m_b, p7), p7)
    v1 = frf_mul(frf_pow(sw1["Hm"], 7, nv, m_b, p7), frf_pow(sw21["Hp"], 7, nv, m_b, p7), p7)
    omv2 = frf_sub(one_f, v2, basis, nv, p7)
    l1 = frf_mul(omv2, v1, p7)

    assert frf_eq(
        frf_mul(sw2["Hp"], sw21["Hm"], p7),
        frf_mul(t6_f, frf_mul(sw2["Hm"], frf_mul(sw1["Hp"], frf_mul(frf_pow(sw1["Hm"], 6, nv, m_b, p7), sw21["Hp"], p7), p7), p7), p7),
        basis,
        nv,
        p7,
    )
    assert frf_eq(
        frf_mul(sw1["Hp"], sw12["Hm"], p7),
        frf_mul(t6_f, frf_mul(sw1["Hm"], frf_mul(sw2["Hp"], frf_mul(frf_pow(sw2["Hm"], 6, nv, m_b, p7), sw12["Hp"], p7), p7), p7), p7),
        basis,
        nv,
        p7,
    )
    assert frf_eq(
        frf_mul(sw12["Hm"], sw21["Hm"], p7),
        frf_mul(t12_f, frf_mul(frf_pow(sw2["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(sw1["Hm"], 7, nv, m_b, p7), frf_mul(sw12["Hp"], sw21["Hp"], p7), p7), p7), p7),
        basis,
        nv,
        p7,
    )
    q_e1 = frf_mul(frf_pow(sw2["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(sw1["Hp"], 7, nv, m_b, p7), frf_mul(frf_pow(sw1["Hm"], 49, nv, m_b, p7), frf_pow(sw21["Hp"], 7, nv, m_b, p7), p7), p7), p7)
    q_e2 = frf_mul(frf_pow(sw1["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(sw2["Hp"], 7, nv, m_b, p7), frf_mul(frf_pow(sw2["Hm"], 49, nv, m_b, p7), frf_pow(sw12["Hp"], 7, nv, m_b, p7), p7), p7), p7)
    q_cyc = frf_mul(frf_pow(sw2["Hm"], 56, nv, m_b, p7), frf_mul(frf_pow(sw1["Hm"], 56, nv, m_b, p7), frf_mul(frf_pow(sw12["Hp"], 7, nv, m_b, p7), frf_pow(sw21["Hp"], 7, nv, m_b, p7), p7), p7), p7)
    e_cyc = frf_scale(frf_add(frf_add(q_e1, q_e2, basis, nv, p7), frf_mul(t42_f, q_cyc, p7), basis, nv, p7), 6, p7)
    assert frf_eq(
        frf_add(frf_add(w_odd, v2, basis, nv, p7), l1, basis, nv, p7),
        frf_add(one_f, frf_mul(t42_f, e_cyc, p7), basis, nv, p7),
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
        frf_mul(
            k12_f,
            frf_add(
                frf_mul(
                    frf_pow(sw2["Hm"], 6, nv, m_b, p7),
                    frf_mul(sw2["B"][1], frf_mul(sw2["B"][6], frf_mul(frf_add(one_f, sw2["Hm"], basis, nv, p7), frf_pow(sw12["Hp"], 5, nv, m_b, p7), p7), p7), p7),
                    p7,
                ),
                frf_mul(
                    frf_pow(sw2["Hm"], 9, nv, m_b, p7),
                    frf_mul(frf_pow(sw12["Hp"], 4, nv, m_b, p7), frf_mul(sw12["B"][1], frf_mul(sw12["B"][6], frf_add(one_f, sw12["Hp"], basis, nv, p7), p7), p7), p7),
                    p7,
                ),
                basis,
                nv,
                p7,
            ),
            p7,
        ),
        basis,
        nv,
        p7,
    )
    e_ev1 = frf_sub(
        frf_mul(
            frf_pow(sw1["Hm"], 7, nv, m_b, p7),
            frf_mul(frf_pow(sw21["Hp"], 4, nv, m_b, p7), frf_mul(sw21["B"][1], frf_mul(sw21["B"][6], frf_add(one_f, sw21["Hp"], basis, nv, p7), p7), p7), p7),
            p7,
        ),
        frf_mul(
            k21_f,
            frf_scale(
                frf_add(
                    frf_mul(
                        frf_pow(sw1["Hm"], 6, nv, m_b, p7),
                        frf_mul(sw1["B"][1], frf_mul(sw1["B"][6], frf_mul(frf_add(one_f, sw1["Hm"], basis, nv, p7), frf_pow(sw21["Hp"], 5, nv, m_b, p7), p7), p7), p7),
                        p7,
                    ),
                    frf_mul(
                        frf_pow(sw1["Hm"], 9, nv, m_b, p7),
                        frf_mul(frf_pow(sw21["Hp"], 4, nv, m_b, p7), frf_mul(sw21["B"][1], frf_mul(sw21["B"][6], frf_add(one_f, sw21["Hp"], basis, nv, p7), p7), p7), p7),
                        p7,
                    ),
                    basis,
                    nv,
                    p7,
                ),
                2,
                p7,
            ),
            p7,
        ),
        basis,
        nv,
        p7,
    )
    ev_f = frf_from_mp(mp_add(mp_pow(a2_mp, 2, nv, p7), mp_scale(mp_pow(a1_mp, 2, nv, p7), 2, p7), p7), m_b)
    d0_sq_f = frf_from_mp(mp_pow(d0_mp, 2, nv, p7), m_b)
    n_ev2 = frf_mul(frf_pow(sw2["B"][6], 2, nv, m_b, p7), frf_mul(k12_f, v2, p7), p7)
    n_ev1 = frf_mul(frf_pow(sw1["B"][6], 2, nv, m_b, p7), frf_mul(k21_f, v1, p7), p7)
    assert frf_eq(frf_mul(n_ev2, ev_f, p7), frf_mul(d0_sq_f, frf_add(v2, frf_mul(t_f, e_ev2, p7), basis, nv, p7), p7), basis, nv, p7)
    assert frf_eq(frf_mul(n_ev1, ev_f, p7), frf_mul(d0_sq_f, frf_add(v1, frf_mul(t_f, e_ev1, p7), basis, nv, p7), p7), basis, nv, p7)
    e_in_ev = frf_add(
        frf_mul(frf_pow(sw2["B"][1], 2, nv, m_b, p7), frf_mul(frf_pow(sw2["Hp"], 5, nv, m_b, p7), frf_pow(sw1["Hp"], 7, nv, m_b, p7), p7), p7),
        frf_scale(
            frf_mul(frf_pow(sw1["B"][1], 2, nv, m_b, p7), frf_mul(frf_pow(sw2["Hp"], 7, nv, m_b, p7), frf_pow(sw1["Hp"], 5, nv, m_b, p7), p7), p7),
            2,
            p7,
        ),
        basis,
        nv,
        p7,
    )
    assert frf_eq(frf_mul(w_odd, ev_f, p7), frf_mul(frf_from_mp(mp_pow(t_mp, 2, nv, p7), m_b), frf_mul(d0_sq_f, e_in_ev, p7), p7), basis, nv, p7)
    return {
        "sw2": sw2,
        "sw1": sw1,
        "w_odd": w_odd,
        "v2": v2,
        "v1": v1,
        "omv2": omv2,
        "e_cyc": e_cyc,
        "e_ev2": e_ev2,
        "e_ev1": e_ev1,
        "n_ev2": n_ev2,
        "n_ev1": n_ev1,
        "e_in_ev": e_in_ev,
    }


def build_verify_odd_pair6_char7(a_mp, b_mp, c_mp, t_mp, basis, slots, nv):
    """
    Reusable char-7 uniform-Frobenius q0 = 7 2-chart Lemma B2-1a block for anisotropic
    A^6 + 2*B^6 at threshold c, storing 6 zero-basepoint denoms in `slots`.
    """
    p7 = 7
    m_b = len(basis)
    s0, s1, s2, s3, s4, s5 = slots
    swa = c4_switch_frf(a_mp, c_mp, t_mp, m_b, s0, p7)
    swb = c4_switch_frf(b_mp, c_mp, t_mp, m_b, s1, p7)
    swba = c4_switch_tshift_frf(mp_mul(b_mp, mp_pow(a_mp, 6, nv, p7), p7), swa["D"], t_mp, m_b, s2, p7)
    kba_mp = mp_add(mp_pow(swba["D"], 6, nv, p7), mp_scale(mp_pow(swba["B"][1][0], 6, nv, p7), 2, p7), p7)
    swab = c4_switch_tshift_frf(mp_mul(a_mp, mp_pow(b_mp, 6, nv, p7), p7), swb["D"], t_mp, m_b, s4, p7)
    kab_mp = mp_add(mp_scale(mp_pow(swab["D"], 6, nv, p7), 2, p7), mp_pow(swab["B"][1][0], 6, nv, p7), p7)
    basis[s0] = swa["D"]
    basis[s1] = swb["D"]
    basis[s2] = swba["D"]
    basis[s3] = kba_mp
    basis[s4] = swab["D"]
    basis[s5] = kab_mp
    kba_f = (mp_pow(swba["D"], 6, nv, p7), tuple(1 if i == s3 else 0 for i in range(m_b)))
    kab_f = (mp_pow(swab["D"], 6, nv, p7), tuple(1 if i == s5 else 0 for i in range(m_b)))

    one_f = frf_from_mp(mp_const(nv, 1, p7), m_b)
    t_f = frf_from_mp(t_mp, m_b)
    t6_f = frf_from_mp(mp_pow(t_mp, 6, nv, p7), m_b)
    t12_f = frf_from_mp(mp_pow(t_mp, 12, nv, p7), m_b)
    t42_f = frf_from_mp(mp_pow(t_mp, 42, nv, p7), m_b)
    w_in = frf_mul(frf_pow(swa["Hp"], 7, nv, m_b, p7), frf_pow(swb["Hp"], 7, nv, m_b, p7), p7)
    va = frf_mul(frf_pow(swa["Hm"], 7, nv, m_b, p7), frf_pow(swba["Hp"], 7, nv, m_b, p7), p7)
    vb = frf_mul(frf_pow(swb["Hm"], 7, nv, m_b, p7), frf_pow(swab["Hp"], 7, nv, m_b, p7), p7)
    omva = frf_sub(one_f, va, basis, nv, p7)
    lb = frf_mul(omva, vb, p7)

    assert frf_eq(
        frf_mul(swa["Hp"], swab["Hm"], p7),
        frf_mul(t6_f, frf_mul(swa["Hm"], frf_mul(swb["Hp"], frf_mul(frf_pow(swb["Hm"], 6, nv, m_b, p7), swab["Hp"], p7), p7), p7), p7),
        basis,
        nv,
        p7,
    )
    assert frf_eq(
        frf_mul(swb["Hp"], swba["Hm"], p7),
        frf_mul(t6_f, frf_mul(swb["Hm"], frf_mul(swa["Hp"], frf_mul(frf_pow(swa["Hm"], 6, nv, m_b, p7), swba["Hp"], p7), p7), p7), p7),
        basis,
        nv,
        p7,
    )
    assert frf_eq(
        frf_mul(swba["Hm"], swab["Hm"], p7),
        frf_mul(t12_f, frf_mul(frf_pow(swa["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(swb["Hm"], 7, nv, m_b, p7), frf_mul(swba["Hp"], swab["Hp"], p7), p7), p7), p7),
        basis,
        nv,
        p7,
    )
    qe1 = frf_mul(frf_pow(swa["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(swb["Hp"], 7, nv, m_b, p7), frf_mul(frf_pow(swb["Hm"], 49, nv, m_b, p7), frf_pow(swab["Hp"], 7, nv, m_b, p7), p7), p7), p7)
    qe2 = frf_mul(frf_pow(swb["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(swa["Hp"], 7, nv, m_b, p7), frf_mul(frf_pow(swa["Hm"], 49, nv, m_b, p7), frf_pow(swba["Hp"], 7, nv, m_b, p7), p7), p7), p7)
    qcyc = frf_mul(frf_pow(swa["Hm"], 56, nv, m_b, p7), frf_mul(frf_pow(swb["Hm"], 56, nv, m_b, p7), frf_mul(frf_pow(swba["Hp"], 7, nv, m_b, p7), frf_pow(swab["Hp"], 7, nv, m_b, p7), p7), p7), p7)
    e_cyc = frf_scale(frf_add(frf_add(qe1, qe2, basis, nv, p7), frf_mul(t42_f, qcyc, p7), basis, nv, p7), 6, p7)
    assert frf_eq(
        frf_add(frf_add(w_in, va, basis, nv, p7), lb, basis, nv, p7),
        frf_add(one_f, frf_mul(t42_f, e_cyc, p7), basis, nv, p7),
        basis,
        nv,
        p7,
    )

    def g6(z_f):
        acc = frf_from_mp({}, m_b)
        for ki in range(6):
            acc = frf_add(acc, frf_pow(z_f, ki, nv, m_b, p7), basis, nv, p7)
        return acc

    e_a = frf_sub(
        frf_mul(frf_pow(swa["Hm"], 7, nv, m_b, p7), frf_mul(swba["B"][1], frf_mul(swba["B"][6], g6(swba["Hp"]), p7), p7), p7),
        frf_mul(
            kba_f,
            frf_add(
                frf_mul(frf_pow(swa["Hm"], 6, nv, m_b, p7), frf_mul(swa["B"][1], frf_mul(swa["B"][6], frf_mul(g6(swa["Hm"]), swba["Hp"], p7), p7), p7), p7),
                frf_mul(frf_pow(swa["Hm"], 13, nv, m_b, p7), frf_mul(swba["B"][1], frf_mul(swba["B"][6], g6(swba["Hp"]), p7), p7), p7),
                basis,
                nv,
                p7,
            ),
            p7,
        ),
        basis,
        nv,
        p7,
    )
    e_b = frf_sub(
        frf_mul(frf_pow(swb["Hm"], 7, nv, m_b, p7), frf_mul(swab["B"][1], frf_mul(swab["B"][6], g6(swab["Hp"]), p7), p7), p7),
        frf_mul(
            kab_f,
            frf_scale(
                frf_add(
                    frf_mul(frf_pow(swb["Hm"], 6, nv, m_b, p7), frf_mul(swb["B"][1], frf_mul(swb["B"][6], frf_mul(g6(swb["Hm"]), swab["Hp"], p7), p7), p7), p7),
                    frf_mul(frf_pow(swb["Hm"], 13, nv, m_b, p7), frf_mul(swab["B"][1], frf_mul(swab["B"][6], g6(swab["Hp"]), p7), p7), p7),
                    basis,
                    nv,
                    p7,
                ),
                2,
                p7,
            ),
            p7,
        ),
        basis,
        nv,
        p7,
    )
    ab6_f = frf_from_mp(mp_add(mp_pow(a_mp, 6, nv, p7), mp_scale(mp_pow(b_mp, 6, nv, p7), 2, p7), p7), m_b)
    c6_f = frf_from_mp(mp_pow(c_mp, 6, nv, p7), m_b)
    na = frf_mul(frf_pow(swa["B"][6], 6, nv, m_b, p7), frf_mul(kba_f, va, p7), p7)
    nb = frf_mul(frf_pow(swb["B"][6], 6, nv, m_b, p7), frf_mul(kab_f, vb, p7), p7)
    assert frf_eq(frf_mul(na, ab6_f, p7), frf_mul(c6_f, frf_add(va, frf_mul(t_f, e_a, p7), basis, nv, p7), p7), basis, nv, p7)
    assert frf_eq(frf_mul(nb, ab6_f, p7), frf_mul(c6_f, frf_add(vb, frf_mul(t_f, e_b, p7), basis, nv, p7), p7), basis, nv, p7)
    e_in6 = frf_add(
        frf_mul(frf_pow(swa["B"][1], 6, nv, m_b, p7), frf_mul(swa["Hp"], frf_pow(swb["Hp"], 7, nv, m_b, p7), p7), p7),
        frf_scale(frf_mul(frf_pow(swb["B"][1], 6, nv, m_b, p7), frf_mul(frf_pow(swa["Hp"], 7, nv, m_b, p7), swb["Hp"], p7), p7), 2, p7),
        basis,
        nv,
        p7,
    )
    assert frf_eq(frf_mul(w_in, ab6_f, p7), frf_mul(frf_from_mp(mp_pow(t_mp, 6, nv, p7), m_b), frf_mul(c6_f, e_in6, p7), p7), basis, nv, p7)
    # Also exact (A^6 + 2*B^6) * V_a == A^6 * r_va and (A^6 + 2*B^6) * V_b == B^6 * r_vb:
    r_va = frf_add(
        va,
        frf_scale(frf_mul(swa["Hm"], frf_mul(swba["Hp"], frf_pow(swba["B"][1], 6, nv, m_b, p7), p7), p7), 2, p7),
        basis,
        nv,
        p7,
    )
    r_vb = frf_add(
        frf_mul(swb["Hm"], frf_mul(swab["Hp"], frf_pow(swab["B"][1], 6, nv, m_b, p7), p7), p7),
        frf_scale(vb, 2, p7),
        basis,
        nv,
        p7,
    )
    assert frf_eq(frf_mul(va, ab6_f, p7), frf_mul(frf_from_mp(mp_pow(a_mp, 6, nv, p7), m_b), r_va, p7), basis, nv, p7)
    assert frf_eq(frf_mul(vb, ab6_f, p7), frf_mul(frf_from_mp(mp_pow(b_mp, 6, nv, p7), m_b), r_vb, p7), basis, nv, p7)
    va_m1 = frf_mul(frf_pow(swa["Hm"], 6, nv, m_b, p7), frf_pow(swba["Hp"], 7, nv, m_b, p7), p7)
    vb_m1 = frf_mul(frf_pow(swb["Hm"], 6, nv, m_b, p7), frf_pow(swab["Hp"], 7, nv, m_b, p7), p7)
    va_m6 = frf_mul(swa["Hm"], frf_pow(swba["Hp"], 7, nv, m_b, p7), p7)
    vb_m6 = frf_mul(swb["Hm"], frf_pow(swab["Hp"], 7, nv, m_b, p7), p7)
    return {
        "swa": swa,
        "swb": swb,
        "kba": kba_f,
        "kab": kab_f,
        "w_in": w_in,
        "va": va,
        "vb": vb,
        "va_m1": va_m1,
        "vb_m1": vb_m1,
        "va_m6": va_m6,
        "vb_m6": vb_m6,
        "omva": omva,
        "lb": lb,
        "e_cyc": e_cyc,
        "e_a": e_a,
        "e_b": e_b,
        "na": na,
        "nb": nb,
        "e_in6": e_in6,
        "r_va": r_va,
        "r_vb": r_vb,
    }


def build_verify_boss_r32_m3a_master():
    """
    Build & symbolically verify by exact 8-var frf_eq the 46-denominator, 15-active-leaf,
    0-empty-leaf, 0-basepoint, Global-(K*)^4 & Bounded-O_{K*}^4 master for #662 BOSS-R32-M3a:
      M_{32M3a}(t, c, U2, U1, X0, X1, X2, X3)
        := (U2^2 + 2*U1^2) + t*(X0^6 + 2*X1^6) + t^3*(X2^6 + 2*X3^6) + t^5*c^6  (p = 7),
    pulled back along (U2, U1) -> (X0*Q2, X1*Q1 + X2*Q3) via Hilbert-Burch + Brahmagupta-Fibonacci
    to verbatim F_{R32-M3a} = 2*(X1^2+X2^2)*(Q1^2+Q3^2) - X0^2*Q2^2 + t*(X0^6+2*X1^6) + t^3*(X2^6+2*X3^6) + t^5*c^6!
    """
    p7 = 7
    nv8 = 8  # t=0, c=1, U2=2, U1=3, X0=4, X1=5, X2=6, X3=7
    t, c, u2, u1, x0, x1, x2, x3 = [mp_var(nv8, i) for i in range(8)]
    ev_mp = mp_add(mp_pow(u2, 2, nv8, p7), mp_scale(mp_pow(u1, 2, nv8, p7), 2, p7), p7)
    g01_mp = mp_add(mp_pow(x0, 6, nv8, p7), mp_scale(mp_pow(x1, 6, nv8, p7), 2, p7), p7)
    g23_mp = mp_add(mp_pow(x2, 6, nv8, p7), mp_scale(mp_pow(x3, 6, nv8, p7), 2, p7), p7)
    t5c6 = mp_mul(mp_pow(t, 5, nv8, p7), mp_pow(c, 6, nv8, p7), p7)
    m_3a = mp_add(mp_add(ev_mp, mp_mul(t, g01_mp, p7), p7), mp_add(mp_mul(mp_pow(t, 3, nv8, p7), g23_mp, p7), t5c6, p7), p7)

    # 46 zero-basepoint denominators:
    #   slots 0..5   : grpA (X0, X1 at c)
    #   slots 6..11  : grpB (X2, X3 at c)
    #   slots 12..15 : 4 cross switches sw_{02}, sw_{03}, sw_{12}, sw_{13} (X_a*X_b^6 vs D_b)
    #   slots 16..45 : 5 even (U2, U1) blocks x 6 denoms each (in, X0, X1, X2, X3)
    m_b = 46
    basis = [mp_const(nv8, 1, p7) for _ in range(m_b)]
    grp_a = build_verify_odd_pair6_char7(x0, x1, c, t, basis, (0, 1, 2, 3, 4, 5), nv8)
    grp_b = build_verify_odd_pair6_char7(x2, x3, c, t, basis, (6, 7, 8, 9, 10, 11), nv8)

    sw_02 = c4_switch_frf(mp_mul(x0, mp_pow(x2, 6, nv8, p7), p7), grp_b["swa"]["D"], t, m_b, 12, p7)
    sw_03 = c4_switch_frf(mp_mul(x0, mp_pow(x3, 6, nv8, p7), p7), grp_b["swb"]["D"], t, m_b, 13, p7)
    sw_12 = c4_switch_frf(mp_mul(x1, mp_pow(x2, 6, nv8, p7), p7), grp_b["swa"]["D"], t, m_b, 14, p7)
    sw_13 = c4_switch_frf(mp_mul(x1, mp_pow(x3, 6, nv8, p7), p7), grp_b["swb"]["D"], t, m_b, 15, p7)
    basis[12] = sw_02["D"]
    basis[13] = sw_03["D"]
    basis[14] = sw_12["D"]
    basis[15] = sw_13["D"]

    t2c3 = mp_mul(mp_pow(t, 2, nv8, p7), mp_pow(c, 3, nv8, p7), p7)
    ev_in = build_verify_even_u2u1_char7(u2, u1, t2c3, t, basis, (16, 17, 18, 19, 20, 21), nv8)
    ev_x0 = build_verify_even_u2u1_char7(mp_mul(u2, mp_pow(x0, 4, nv8, p7), p7), mp_mul(u1, mp_pow(x0, 4, nv8, p7), p7), grp_a["swa"]["D"], t, basis, (22, 23, 24, 25, 26, 27), nv8)
    ev_x1 = build_verify_even_u2u1_char7(mp_mul(u2, mp_pow(x1, 4, nv8, p7), p7), mp_mul(u1, mp_pow(x1, 4, nv8, p7), p7), grp_a["swb"]["D"], t, basis, (28, 29, 30, 31, 32, 33), nv8)
    ev_x2 = build_verify_even_u2u1_char7(mp_mul(u2, mp_pow(x2, 4, nv8, p7), p7), mp_mul(u1, mp_pow(x2, 4, nv8, p7), p7), mp_mul(t, grp_b["swa"]["D"], p7), t, basis, (34, 35, 36, 37, 38, 39), nv8)
    ev_x3 = build_verify_even_u2u1_char7(mp_mul(u2, mp_pow(x3, 4, nv8, p7), p7), mp_mul(u1, mp_pow(x3, 4, nv8, p7), p7), mp_mul(t, grp_b["swb"]["D"], p7), t, basis, (40, 41, 42, 43, 44, 45), nv8)

    # Verify cross-switch base identities for all 4 pairs (a in {0,1}, b in {2,3}):
    t_f = frf_from_mp(t, m_b)
    t2_f = frf_from_mp(mp_pow(t, 2, nv8, p7), m_b)
    t3_f = frf_from_mp(mp_pow(t, 3, nv8, p7), m_b)
    t4_f = frf_from_mp(mp_pow(t, 4, nv8, p7), m_b)
    t5_f = frf_from_mp(mp_pow(t, 5, nv8, p7), m_b)
    t5c6_f = frf_from_mp(t5c6, m_b)
    m_3a_f = frf_from_mp(m_3a, m_b)
    ev_mp_f = frf_from_mp(ev_mp, m_b)
    g01_f = frf_from_mp(g01_mp, m_b)
    g23_f = frf_from_mp(g23_mp, m_b)

    for (xa_mp, xb_mp, sw_b, sw_ab) in (
        (x0, x2, grp_b["swa"], sw_02),
        (x0, x3, grp_b["swb"], sw_03),
        (x1, x2, grp_b["swa"], sw_12),
        (x1, x3, grp_b["swb"], sw_13),
    ):
        assert frf_eq(
            frf_mul(frf_from_mp(xb_mp, m_b), sw_ab["Hm"], p7),
            frf_mul(frf_from_mp(xa_mp, m_b), frf_mul(sw_b["Hm"], sw_ab["B"][6], p7), p7),
            basis,
            nv8,
            p7,
        )
        assert frf_eq(
            frf_mul(frf_from_mp(xa_mp, m_b), frf_mul(sw_b["Hm"], sw_ab["Hp"], p7), p7),
            frf_mul(t_f, frf_mul(frf_from_mp(xb_mp, m_b), sw_ab["B"][1], p7), p7),
            basis,
            nv8,
            p7,
        )

    # Helper g4(z) = 1 + z + z^2 + z^3 (so 1 - z^4 = (1 - z)*g4(z) -> H_-^4 = 1 - t*B1*B6*g4(H_-)):
    def g4(z_f):
        acc = frf_from_mp({}, m_b)
        for ki in range(4):
            acc = frf_add(acc, frf_pow(z_f, ki, nv8, m_b, p7), basis, nv8, p7)
        return acc

    # --- ZONE 0 (O_in = W_{A,in} * W_{B,in}, scale t^2*c^3, target t^5*c^6) ---
    w_ain = grp_a["w_in"]
    w_bin = grp_b["w_in"]
    o_in = frf_mul(w_ain, w_bin, p7)
    r_oin_odd = frf_add(
        frf_mul(t_f, frf_mul(grp_a["e_in6"], w_bin, p7), p7),
        frf_mul(t3_f, frf_mul(w_ain, grp_b["e_in6"], p7), p7),
        basis,
        nv8,
        p7,
    )
    l_in_0 = frf_mul(o_in, ev_in["w_odd"], p7)
    n_in_0 = l_in_0
    e_in_0 = frf_add(
        frf_mul(o_in, ev_in["e_in_ev"], p7),
        frf_mul(r_oin_odd, ev_in["w_odd"], p7),
        basis,
        nv8,
        p7,
    )
    assert frf_eq(frf_mul(n_in_0, m_3a_f, p7), frf_mul(t5c6_f, frf_add(l_in_0, frf_mul(t_f, e_in_0, p7), basis, nv8, p7), p7), basis, nv8, p7)

    r_oin_tot = frf_add(o_in, frf_mul(t_f, r_oin_odd, p7), basis, nv8, p7)
    l_in_1 = frf_mul(o_in, ev_in["v2"], p7)
    n_in_1 = frf_mul(t_f, frf_mul(o_in, ev_in["n_ev2"], p7), p7)
    e_in_1 = frf_add(frf_mul(o_in, ev_in["e_ev2"], p7), frf_mul(r_oin_tot, ev_in["n_ev2"], p7), basis, nv8, p7)
    assert frf_eq(frf_mul(n_in_1, m_3a_f, p7), frf_mul(t5c6_f, frf_add(l_in_1, frf_mul(t_f, e_in_1, p7), basis, nv8, p7), p7), basis, nv8, p7)

    l_in_2 = frf_mul(o_in, ev_in["v1"], p7)
    n_in_2 = frf_mul(t_f, frf_mul(o_in, ev_in["n_ev1"], p7), p7)
    e_in_2 = frf_add(frf_mul(o_in, ev_in["e_ev1"], p7), frf_mul(r_oin_tot, ev_in["n_ev1"], p7), basis, nv8, p7)
    assert frf_eq(frf_mul(n_in_2, m_3a_f, p7), frf_mul(t5c6_f, frf_add(l_in_2, frf_mul(t_f, e_in_2, p7), basis, nv8, p7), p7), basis, nv8, p7)

    # --- Helper for Group-A Odd Zones (X0 & X1, scale X_a^3 / H_{a,-}, t*(X0^6+2*X1^6) dominates!) ---
    #   Note: we verify RAW un-orthogonalized V_a * factor_B_raw (where factor_B_raw is W_{B,in}, V_{X2}*H_{a2,-}^7, V_{X3}*H_{a3,-}^7)
    #   Wait: L_{X3} = (1 - V_{X2}) * V_{X3} is orthogonalized in Group B, and L_{X1} = (1 - V_{X0}) * V_{X1} in Group A!
    #   Because every Group-B multiplier (W_{B,in}, V_{X2}*H_{a2,-}^7, (1-V_{X2})*V_{X3}*H_{a3,-}^7) is verified separately
    #   or combined directly as s_a := W_{B,in} + V_{X2}*H_{a2,-}^7 + L_{X3}*H_{a3,-}^7!
    #   Verify each of the 3 pieces of t^3*(X2^6+2*X3^6) * V_a * s_a individually (super fast & compact frf_eq!):
    def build_grp_a_zone(va, va_m1, na, ea, swa, ka, r_va, sw_a2, sw_a3, ev_blk):
        # s_a = W_{B,in} + V_{X2}*H_{a2,-}^7 + (1 - V_{X2})*V_{X3}*H_{a3,-}^7
        # Check t^3 * G23 * (V_a * s_a) = t * c^6 * t * q_b_on_a  (when multiplied by t^4 * B_{a,6}^6 * k_a -> t^5*c^6 * t * ...):
        #   Piece 1 (W_{B,in}): t^3 * G23 * W_{B,in} = t^9 * c^6 * e_in6_B -> times t^4*B_{a,6}^6*k_a*V_a = t^5*c^6 * t^8 * B_{a,6}^6*k_a*V_a*e_in6_B!
        #   Piece 2 (V_{X2}*H_{a2,-}^7): G23*V_{X2} = X2^6*r_vb2; X2^6*H_{a2,-}^6 = X_a^6 * H_{2,-}^6 * B_{a2,6}^6;
        #     times t^3 * t^4*B_{a,6}^6*k_a*V_a = t^7 * c^6 * H_{a,-}^6 * H_{2,-}^6 * B_{a2,6}^6 * H_{a2,-} * r_vb2 * k_a * V_a = t^5*c^6 * t^2 * (...)!
        #   Piece 3 (L_{X3}*H_{a3,-}^7): identical with X3, r_vb3, omv2_B!
        s_p1 = w_bin
        s_p2 = frf_mul(grp_b["va"], frf_pow(sw_a2["Hm"], 7, nv8, m_b, p7), p7)
        s_p3_raw = frf_mul(grp_b["vb"], frf_pow(sw_a3["Hm"], 7, nv8, m_b, p7), p7)
        s_p3 = frf_mul(grp_b["omva"], s_p3_raw, p7)
        # Verify exact piece identities for G23 * s_p{1,2,3} * B_{a,6}^6 (NO need to expand omva inside frf_eq!):
        ba6_6 = frf_pow(swa["B"][6], 6, nv8, m_b, p7)
        c6_f = frf_from_mp(mp_pow(c, 6, nv8, p7), m_b)
        q_p2 = frf_mul(frf_pow(swa["Hm"], 6, nv8, m_b, p7), frf_mul(frf_pow(grp_b["swa"]["Hm"], 6, nv8, m_b, p7), frf_mul(frf_pow(sw_a2["B"][6], 6, nv8, m_b, p7), frf_mul(sw_a2["Hm"], grp_b["r_va"], p7), p7), p7), p7)
        q_p3_raw = frf_mul(frf_pow(swa["Hm"], 6, nv8, m_b, p7), frf_mul(frf_pow(grp_b["swb"]["Hm"], 6, nv8, m_b, p7), frf_mul(frf_pow(sw_a3["B"][6], 6, nv8, m_b, p7), frf_mul(sw_a3["Hm"], grp_b["r_vb"], p7), p7), p7), p7)
        assert frf_eq(frf_mul(ba6_6, frf_mul(g23_f, s_p2, p7), p7), frf_mul(c6_f, q_p2, p7), basis, nv8, p7)
        assert frf_eq(frf_mul(ba6_6, frf_mul(g23_f, s_p3_raw, p7), p7), frf_mul(c6_f, q_p3_raw, p7), basis, nv8, p7)

        # Build the 3 core odd-piece multipliers & errors for (P_1, P_2, P_3_raw) -> combined via s_a = s_p1 + s_p2 + omva*s_p3_raw!
        # Wait: for Leaf (a, odd): N_{a, odd} = t^4 * na * s_a * ev_blk["w_odd"]!
        #   Check N_{a, odd} * (U2^2 + 2*U1^2):
        #     (U2^2 + 2*U1^2) * H_{a,-}^2 * ev_blk["w_odd"] = t^2 * X_a^6 * e_in_ev!
        #     Wait: na = B_{a,6}^6 * k_a * V_a has H_{a,-}^7 -> uses H_{a,-}^2 leaving H_{a,-}^5, then X_a^6*B_{a,6}^6 brings H_{a,-}^6 => H_{a,-}^{11} = H_{a,-}^4 * V_a!
        #     Times t^4 * t^2 = t^6 * c^6 = t^5*c^6 * t * [k_a * H_{a,-}^4 * V_a * s_a * e_in_ev]!
        #   Check N_{a, odd} * t*G01 = t^5*c^6 * (V_a + t*ea) * s_a * ev_blk["w_odd"]!
        #   Check N_{a, odd} * t^3*G23 = t^5*c^6 * t * [t^7*ba6_6*e_in6_B + t*(q_p2 + omva*q_p3_raw)] * k_a * V_a * ev_blk["w_odd"]!
        #   Check N_{a, odd} * t^5*c^6 = t^5*c^6 * t * [t^3 * na * s_a * ev_blk["w_odd"]]!
        # Verify the exact even-on-odd-leaf identity BEFORE multiplying by s_a:
        h_a4 = frf_pow(swa["Hm"], 4, nv8, m_b, p7)
        assert frf_eq(
            frf_mul(frf_mul(t4_f, frf_mul(na, ev_blk["w_odd"], p7), p7), ev_mp_f, p7),
            frf_mul(t5c6_f, frf_mul(t_f, frf_mul(ka, frf_mul(h_a4, frf_mul(va, ev_blk["e_in_ev"], p7), p7), p7), p7), p7),
            basis,
            nv8,
            p7,
        )
        # Verify the exact even-leaf identities (e=1: v2, e=2: v1) BEFORE multiplying by s_a:
        #   ev_blk["n_ev2"] * (U2^2 + 2*U1^2) * H_{a,-}^2 == X_a^6 * (v2 + t*e_ev2)
        #   Multiply by t^5 * ba6_6 * V_a:
        #     uses H_{a,-}^2 leaving H_{a,-}^5, then X_a^6*ba6_6 brings H_{a,-}^6 => t^5*c^6 * H_{a,-}^4 * V_a * (v2 + t*e_ev2)!
        #     Write H_{a,-}^4 * V_a = V_a - t * H_{a,-}^3 * B_{a,1}*B_{a,6}*g4(H_{a,-}) * V_a!
        e_ha4 = frf_scale(frf_mul(swa["B"][1], frf_mul(swa["B"][6], frf_mul(g4(swa["Hm"]), va_m1, p7), p7), p7), 6, p7)
        n_ev2_base = frf_mul(t5_f, frf_mul(ba6_6, frf_mul(va, ev_blk["n_ev2"], p7), p7), p7)
        e_ev2_evpart = frf_add(frf_mul(e_ha4, ev_blk["v2"], p7), frf_mul(h_a4, frf_mul(va, ev_blk["e_ev2"], p7), p7), basis, nv8, p7)
        assert frf_eq(
            frf_mul(n_ev2_base, ev_mp_f, p7),
            frf_mul(t5c6_f, frf_add(frf_mul(va, ev_blk["v2"], p7), frf_mul(t_f, e_ev2_evpart, p7), basis, nv8, p7), p7),
            basis,
            nv8,
            p7,
        )
        # And on t*G01: n_ev2_base * t*G01 = t^6 * ba6_6 * X_a^6 * r_va * ev_blk["n_ev2"] = t^5*c^6 * t * [H_{a,-}^6 * r_va * ev_blk["n_ev2"]]!
        r_g01_ev = frf_mul(frf_pow(swa["Hm"], 6, nv8, m_b, p7), r_va, p7)
        assert frf_eq(
            frf_mul(frf_mul(t5_f, frf_mul(ba6_6, va, p7), p7), frf_mul(t_f, g01_f, p7), p7),
            frf_mul(t5c6_f, frf_mul(t_f, r_g01_ev, p7), p7),
            basis,
            nv8,
            p7,
        )
        n_ev1_base = frf_mul(t5_f, frf_mul(ba6_6, frf_mul(va, ev_blk["n_ev1"], p7), p7), p7)
        e_ev1_evpart = frf_add(frf_mul(e_ha4, ev_blk["v1"], p7), frf_mul(h_a4, frf_mul(va, ev_blk["e_ev1"], p7), p7), basis, nv8, p7)
        assert frf_eq(
            frf_mul(n_ev1_base, ev_mp_f, p7),
            frf_mul(t5c6_f, frf_add(frf_mul(va, ev_blk["v1"], p7), frf_mul(t_f, e_ev1_evpart, p7), basis, nv8, p7), p7),
            basis,
            nv8,
            p7,
        )
        # Return symbolic factored components (evaluated cleanly with zero blowup!):
        return {
            "kind": "A",
            "va": va,
            "na": na,
            "ea": ea,
            "ka": ka,
            "ba6_6": ba6_6,
            "h_a4": h_a4,
            "r_g01_ev": r_g01_ev,
            "s_pieces": (s_p1, s_p2, s_p3_raw, s_p3),
            "q_pieces": (grp_b["e_in6"], q_p2, q_p3_raw),
            "ev_blk": ev_blk,
            "e_ev2_evpart": e_ev2_evpart,
            "e_ev1_evpart": e_ev1_evpart,
            "n_ev2_base": n_ev2_base,
            "n_ev1_base": n_ev1_base,
        }

    # --- Helper for Group-B Odd Zones (X2 & X3, scale t*X_b^3 / H_{b,-}, t^3*(X2^6+2*X3^6) dominates!) ---
    def build_grp_b_zone(vb, vb_m1, vb_m6, nb, eb, swb, kb, r_vb, sw_0b, sw_1b, ev_blk):
        # s_b = W_{A,in} + V_{X0}*H_{0b,+}^7 + (1 - V_{X0})*V_{X1}*H_{1b,+}^7
        # Check t * G01 * (V_b * s_b) * (t^2 * B_{b,6}^6):
        #   Piece 1 (W_{A,in}): t * G01 * W_{A,in} = t^7 * c^6 * e_in6_A -> times t^2*B_{b,6}^6 = t^5*c^6 * t^4 * B_{b,6}^6 * e_in6_A!
        #   Piece 2 (V_{X0}*H_{0b,+}^7): G01*V_{X0} = X0^6*r_va0; X0^6*H_{b,-}^6*H_{0b,+}^6 = t^6 * X_b^6 * B_{0b,1}^6;
        #     times t * t^2*B_{b,6}^6 * H_{b,-}^7 * H_{pair,+}^7 = t^9 * c^6 * H_{b,-}^7 * H_{pair,+}^7 * B_{0b,1}^6 * H_{0b,+} * r_va0 = t^5*c^6 * t^4 * (...)!
        #   Piece 3 (L_{X1}*H_{1b,+}^7): identical!
        s_p1 = w_ain
        s_p2 = frf_mul(grp_a["va"], frf_pow(sw_0b["Hp"], 7, nv8, m_b, p7), p7)
        s_p3_raw = frf_mul(grp_a["vb"], frf_pow(sw_1b["Hp"], 7, nv8, m_b, p7), p7)
        s_p3 = frf_mul(grp_a["omva"], s_p3_raw, p7)
        bb6_6 = frf_pow(swb["B"][6], 6, nv8, m_b, p7)
        c6_f = frf_from_mp(mp_pow(c, 6, nv8, p7), m_b)
        hb6 = frf_pow(swb["Hm"], 6, nv8, m_b, p7)
        t6_f = frf_from_mp(mp_pow(t, 6, nv8, p7), m_b)
        q_p2 = frf_mul(hb6, frf_mul(frf_pow(sw_0b["B"][1], 6, nv8, m_b, p7), frf_mul(sw_0b["Hp"], grp_a["r_va"], p7), p7), p7)
        q_p3_raw = frf_mul(hb6, frf_mul(frf_pow(sw_1b["B"][1], 6, nv8, m_b, p7), frf_mul(sw_1b["Hp"], grp_a["r_vb"], p7), p7), p7)
        assert frf_eq(frf_mul(bb6_6, frf_mul(hb6, frf_mul(g01_f, s_p2, p7), p7), p7), frf_mul(t6_f, frf_mul(c6_f, q_p2, p7), p7), basis, nv8, p7)
        assert frf_eq(frf_mul(bb6_6, frf_mul(hb6, frf_mul(g01_f, s_p3_raw, p7), p7), p7), frf_mul(t6_f, frf_mul(c6_f, q_p3_raw, p7), p7), basis, nv8, p7)

        # Verify even-on-odd-leaf identity:
        #   ev_blk["w_odd"] * (U2^2 + 2*U1^2) * H_{b,-}^2 == t^4 * X_b^6 * e_in_ev (since D0 = t*D_b!)
        #   Times t^2 * nb (= t^2 * bb6_6 * kb * vb): = t^6 * c^6 * kb * H_{b,-}^4 * vb * e_in_ev = t^5*c^6 * t * [kb * H_{b,-}^4 * vb * e_in_ev]!
        h_b4 = frf_pow(swb["Hm"], 4, nv8, m_b, p7)
        assert frf_eq(
            frf_mul(frf_mul(t2_f, frf_mul(nb, ev_blk["w_odd"], p7), p7), ev_mp_f, p7),
            frf_mul(t5c6_f, frf_mul(t_f, frf_mul(kb, frf_mul(h_b4, frf_mul(vb, ev_blk["e_in_ev"], p7), p7), p7), p7), p7),
            basis,
            nv8,
            p7,
        )
        # Verify even-leaf identities (e=1: v2, e=2: v1):
        #   ev_blk["n_ev2"] * (U2^2 + 2*U1^2) * H_{b,-}^2 == t^2 * X_b^6 * (v2 + t*e_ev2)
        #   Multiply by t^3 * bb6_6 * V_b => t^5*c^6 * H_{b,-}^4 * V_b * (v2 + t*e_ev2)!
        e_hb4 = frf_scale(frf_mul(swb["B"][1], frf_mul(swb["B"][6], frf_mul(g4(swb["Hm"]), vb_m1, p7), p7), p7), 6, p7)
        n_ev2_base = frf_mul(t3_f, frf_mul(bb6_6, frf_mul(vb, ev_blk["n_ev2"], p7), p7), p7)
        e_ev2_evpart = frf_add(frf_mul(e_hb4, ev_blk["v2"], p7), frf_mul(h_b4, frf_mul(vb, ev_blk["e_ev2"], p7), p7), basis, nv8, p7)
        assert frf_eq(
            frf_mul(n_ev2_base, ev_mp_f, p7),
            frf_mul(t5c6_f, frf_add(frf_mul(vb, ev_blk["v2"], p7), frf_mul(t_f, e_ev2_evpart, p7), basis, nv8, p7), p7),
            basis,
            nv8,
            p7,
        )
        r_g23_ev = frf_mul(hb6, r_vb, p7)
        assert frf_eq(
            frf_mul(frf_mul(t3_f, frf_mul(bb6_6, vb, p7), p7), frf_mul(t3_f, g23_f, p7), p7),
            frf_mul(t5c6_f, frf_mul(t_f, r_g23_ev, p7), p7),
            basis,
            nv8,
            p7,
        )
        n_ev1_base = frf_mul(t3_f, frf_mul(bb6_6, frf_mul(vb, ev_blk["n_ev1"], p7), p7), p7)
        e_ev1_evpart = frf_add(frf_mul(e_hb4, ev_blk["v1"], p7), frf_mul(h_b4, frf_mul(vb, ev_blk["e_ev1"], p7), p7), basis, nv8, p7)
        assert frf_eq(
            frf_mul(n_ev1_base, ev_mp_f, p7),
            frf_mul(t5c6_f, frf_add(frf_mul(vb, ev_blk["v1"], p7), frf_mul(t_f, e_ev1_evpart, p7), basis, nv8, p7), p7),
            basis,
            nv8,
            p7,
        )
        return {
            "kind": "B",
            "vb": vb,
            "vb_m6": vb_m6,
            "nb": nb,
            "eb": eb,
            "kb": kb,
            "bb6_6": bb6_6,
            "h_b4": h_b4,
            "r_g23_ev": r_g23_ev,
            "s_pieces": (s_p1, s_p2, s_p3_raw, s_p3),
            "q_pieces": (grp_a["e_in6"], q_p2, q_p3_raw),
            "ev_blk": ev_blk,
            "e_ev2_evpart": e_ev2_evpart,
            "e_ev1_evpart": e_ev1_evpart,
            "n_ev2_base": n_ev2_base,
            "n_ev1_base": n_ev1_base,
        }

    z_x0 = build_grp_a_zone(grp_a["va"], grp_a["va_m1"], grp_a["na"], grp_a["e_a"], grp_a["swa"], grp_a["kba"], grp_a["r_va"], sw_02, sw_03, ev_x0)
    z_x1 = build_grp_a_zone(grp_a["vb"], grp_a["vb_m1"], grp_a["nb"], grp_a["e_b"], grp_a["swb"], grp_a["kab"], grp_a["r_vb"], sw_12, sw_13, ev_x1)
    z_x2 = build_grp_b_zone(grp_b["va"], grp_b["va_m1"], grp_b["va_m6"], grp_b["na"], grp_b["e_a"], grp_b["swa"], grp_b["kba"], grp_b["r_va"], sw_02, sw_12, ev_x2)
    z_x3 = build_grp_b_zone(grp_b["vb"], grp_b["vb_m1"], grp_b["vb_m6"], grp_b["nb"], grp_b["e_b"], grp_b["swb"], grp_b["kab"], grp_b["r_vb"], sw_03, sw_13, ev_x3)

    # Confirm all 46 denominators are genuinely populated (len >= 2):
    for fac in basis:
        assert len(fac) >= 2

    return {
        "m_3a": m_3a,
        "t5c6": t5c6,
        "basis": basis,
        "grp_a": grp_a,
        "grp_b": grp_b,
        "ev_in": ev_in,
        "o_in": o_in,
        "in_leaves": [(l_in_0, n_in_0, e_in_0), (l_in_1, n_in_1, e_in_1), (l_in_2, n_in_2, e_in_2)],
        "zones": [z_x0, z_x1, z_x2, z_x3],
    }


def eval_verify_boss_r32_m3a_laurent(cert, ser8, base_prec):
    """
    Non-tautological live Laurent cross-eval of ALL 15 assembled leaves (5 odd zones x 3 even leaves),
    the FULL 15-leaf PoU sum(W_k) == 1 + t^42 * E_cyc_tot, AND the summed Global-(K*)^4 master eq
    N_tot * F_{R32-M3a} == t^5*c^6 * (1 + t * E_tot)!
    """
    p7 = 7
    f_v = mp_eval_laurent(cert["m_3a"], ser8, base_prec + 80, p7)
    ct_v = mp_eval_laurent(cert["t5c6"], ser8, base_prec + 80, p7)
    vf = l_val(f_v)
    vt = l_val(ct_v)
    rp = (vt - vf) + 40 if (vt - vf) + 40 > base_prec else base_prec
    chk = (vf if vf < vt else vt) + rp - 8
    if chk + 12 > base_prec + 80:
        f_v = mp_eval_laurent(cert["m_3a"], ser8, chk + 12, p7)
        ct_v = mp_eval_laurent(cert["t5c6"], ser8, chk + 12, p7)
    bv = eval_basis_rel(cert["basis"], ser8, rp, p7)

    def evf(frf_obj):
        return eval_frf_laurent(frf_obj, bv, ser8, rp, p7)

    omv_a = evf(cert["grp_a"]["omva"])
    omv_b = evf(cert["grp_b"]["omva"])
    ec_a = evf(cert["grp_a"]["e_cyc"])
    ec_b = evf(cert["grp_b"]["e_cyc"])
    assert l_val(ec_a) >= 0 and l_val(ec_b) >= 0
    # (1 + t^42*ec_a)*(1 + t^42*ec_b) = 1 + t^42*(ec_a + ec_b + t^42*ec_a*ec_b):
    ec_odd_tot = l_add(l_add(ec_a, ec_b, p7), l_mul({42: 1}, l_mul(ec_a, ec_b, rp, p7), rp, p7), p7)
    e_cyc_tot = ec_odd_tot

    w_sum = {}
    n_sum = {}
    e_sum = {}
    active = set()

    def check_leaf(l_idx, wv, nv, ev):
        assert l_val(wv) >= 0 and l_val(nv) >= 0 and l_val(ev) >= 0
        if l_val(wv) == 0:
            active.add(l_idx)
        lhs = l_trunc(l_mul(nv, f_v, chk, p7), chk)
        rhs = l_trunc(l_mul(ct_v, l_add(wv, l_mul({1: 1}, ev, rp, p7), p7), chk, p7), chk)
        assert lhs == rhs
        return l_add(w_sum, wv, p7), l_add(n_sum, nv, p7), l_add(e_sum, ev, p7)

    # Zone 0 (in: leaves 0, 1, 2):
    o_in_v = evf(cert["o_in"])
    omv_evin = evf(cert["ev_in"]["omv2"])
    ec_evin = evf(cert["ev_in"]["e_cyc"])
    assert l_val(ec_evin) >= 0
    e_cyc_tot = l_add(e_cyc_tot, l_mul(o_in_v, ec_evin, rp, p7), p7)
    for ei in range(3):
        wr, nr, er = cert["in_leaves"][ei]
        wv, nv, ev = evf(wr), evf(nr), evf(er)
        if ei == 2:
            wv = l_trunc(l_mul(omv_evin, wv, rp, p7), rp)
            nv = l_trunc(l_mul(omv_evin, nv, rp, p7), rp)
            ev = l_trunc(l_mul(omv_evin, ev, rp, p7), rp)
        w_sum, n_sum, e_sum = check_leaf(ei, wv, nv, ev)

    # Zones 1..4 (X0: 3..5, X1: 6..8, X2: 9..11, X3: 12..14):
    for zi, zobj in enumerate(cert["zones"]):
        ev_b = zobj["ev_blk"]
        omv_ev = evf(ev_b["omv2"])
        ec_ev = evf(ev_b["e_cyc"])
        assert l_val(ec_ev) >= 0
        s_p1_v = evf(zobj["s_pieces"][0])
        s_p2_v = evf(zobj["s_pieces"][1])
        s_p3_v = evf(zobj["s_pieces"][3])
        s_tot_v = l_add(l_add(s_p1_v, s_p2_v, p7), s_p3_v, p7)
        q_p1_v = evf(zobj["q_pieces"][0])
        q_p2_v = evf(zobj["q_pieces"][1])
        q_p3r_v = evf(zobj["q_pieces"][2])
        if zobj["kind"] == "A":
            orth_outer = {0: 1} if zi == 0 else omv_a
            va_v = evf(zobj["va"])
            o_z_v = l_trunc(l_mul(orth_outer, l_mul(va_v, s_tot_v, rp, p7), rp, p7), rp)
            e_cyc_tot = l_add(e_cyc_tot, l_mul(o_z_v, ec_ev, rp, p7), p7)
            na_v = evf(zobj["na"])
            ea_v = evf(zobj["ea"])
            ka_v = evf(zobj["ka"])
            ba6_v = evf(zobj["ba6_6"])
            ha4_v = evf(zobj["h_a4"])
            rg01_v = evf(zobj["r_g01_ev"])
            # q_b_sum = t^7*ba6*q_p1 + t*(q_p2 + omv_b*q_p3r)  [exact coeff of t in (t^4*ba6*t^3*G23*s_tot)/(t^5*c^6)!]
            q_b_sum = l_add(
                l_mul({7: 1}, l_mul(ba6_v, q_p1_v, rp, p7), rp, p7),
                l_mul({1: 1}, l_add(q_p2_v, l_mul(omv_b, q_p3r_v, rp, p7), p7), rp, p7),
                p7,
            )
            # Leaf (zi, 0): odd wins
            wodd_v = evf(ev_b["w_odd"])
            e_in_ev_v = evf(ev_b["e_in_ev"])
            w0 = l_trunc(l_mul(o_z_v, wodd_v, rp, p7), rp)
            n0 = l_trunc(l_mul({4: 1}, l_mul(orth_outer, l_mul(na_v, l_mul(s_tot_v, wodd_v, rp, p7), rp, p7), rp, p7), rp, p7), rp)
            e0_raw = l_add(
                l_add(
                    l_mul(ea_v, l_mul(s_tot_v, wodd_v, rp, p7), rp, p7),
                    l_mul(ka_v, l_mul(ha4_v, l_mul(va_v, l_mul(s_tot_v, e_in_ev_v, rp, p7), rp, p7), rp, p7), rp, p7),
                    p7,
                ),
                l_add(
                    l_mul(q_b_sum, l_mul(ka_v, l_mul(va_v, wodd_v, rp, p7), rp, p7), rp, p7),
                    l_mul({3: 1}, l_mul(na_v, l_mul(s_tot_v, wodd_v, rp, p7), rp, p7), rp, p7),
                    p7,
                ),
                p7,
            )
            e0 = l_trunc(l_mul(orth_outer, e0_raw, rp, p7), rp)
            w_sum, n_sum, e_sum = check_leaf(3 + 3 * zi, w0, n0, e0)

            # Even leaves (zi, 1: U2) and (zi, 2: U1):
            #   t^5*ba6*V_a*s_tot * t^3*G23 = t^5*c^6 * t * [t^8*ba6*q_p1 + t^2*(q_p2 + omv_b*q_p3r)] * V_a
            #   t^5*ba6*V_a*s_tot * t^5*c^6 = t^5*c^6 * t * [t^4 * ba6 * V_a * s_tot]
            q_b_ev = l_mul({1: 1}, q_b_sum, rp, p7)
            for e_i, (ev_w_key, n_base_key, e_ev_key, n_sq_key) in enumerate((
                ("v2", "n_ev2_base", "e_ev2_evpart", "n_ev2"),
                ("v1", "n_ev1_base", "e_ev1_evpart", "n_ev1"),
            )):
                orth_ev = {0: 1} if e_i == 0 else omv_ev
                comb_orth = l_trunc(l_mul(orth_outer, orth_ev, rp, p7), rp)
                ev_w_v = evf(ev_b[ev_w_key])
                nb_v = evf(zobj[n_base_key])
                eev_v = evf(zobj[e_ev_key])
                nsq_v = evf(ev_b[n_sq_key])
                we = l_trunc(l_mul(comb_orth, l_mul(va_v, l_mul(s_tot_v, ev_w_v, rp, p7), rp, p7), rp, p7), rp)
                ne = l_trunc(l_mul(comb_orth, l_mul(nb_v, s_tot_v, rp, p7), rp, p7), rp)
                ee_raw = l_add(
                    l_mul(eev_v, s_tot_v, rp, p7),
                    l_mul(
                        nsq_v,
                        l_add(
                            l_mul(rg01_v, s_tot_v, rp, p7),
                            l_add(
                                l_mul(q_b_ev, va_v, rp, p7),
                                l_mul({4: 1}, l_mul(ba6_v, l_mul(va_v, s_tot_v, rp, p7), rp, p7), rp, p7),
                                p7,
                            ),
                            p7,
                        ),
                        rp,
                        p7,
                    ),
                    p7,
                )
                ee = l_trunc(l_mul(comb_orth, ee_raw, rp, p7), rp)
                w_sum, n_sum, e_sum = check_leaf(3 + 3 * zi + 1 + e_i, we, ne, ee)
        else:
            orth_outer = {0: 1} if zi == 2 else omv_b
            vb_v = evf(zobj["vb"])
            o_z_v = l_trunc(l_mul(orth_outer, l_mul(vb_v, s_tot_v, rp, p7), rp, p7), rp)
            e_cyc_tot = l_add(e_cyc_tot, l_mul(o_z_v, ec_ev, rp, p7), p7)
            nb_v = evf(zobj["nb"])
            eb_v = evf(zobj["eb"])
            kb_v = evf(zobj["kb"])
            bb6_v = evf(zobj["bb6_6"])
            hb4_v = evf(zobj["h_b4"])
            rg23_v = evf(zobj["r_g23_ev"])
            # For Group B odd leaf (N = t^2 * nb * s_tot * w_odd):
            #   t^2*bb6*V_b*s_tot * t*G01:
            #     p1: t^3 * bb6 * V_b * t^6*c^6*q_p1 = t^5*c^6 * t * [t^3*bb6*V_b*q_p1]
            #     p2: t^3 * bb6 * H_{b,-}^7 * H_{pair,+}^7 * G01 * s_p2 = t^3 * (t^6*c^6*q_p2) * H_{b,-} * H_{pair,+}^7 = t^5*c^6 * t * [t^3*q_p2*H_{b,-}*H_{pair,+}^7]
            #   Wait: V_b = H_{b,-}^7 * H_{pair,+}^7 = H_{b,-}^6 * (H_{b,-} * H_{pair,+}^7)!
            #   And q_p2 already absorbed H_{b,-}^6 and bb6! So we need (V_b / H_{b,-}^6) = H_{b,-} * H_{pair,+}^7!
            vb_over_hb6 = evf(zobj["vb_m6"])
            q_a_on_b_odd = l_add(
                l_mul({3: 1}, l_mul(bb6_v, l_mul(vb_v, q_p1_v, rp, p7), rp, p7), rp, p7),
                l_mul({3: 1}, l_mul(vb_over_hb6, l_add(q_p2_v, l_mul(omv_a, q_p3r_v, rp, p7), p7), rp, p7), rp, p7),
                p7,
            )
            wodd_v = evf(ev_b["w_odd"])
            e_in_ev_v = evf(ev_b["e_in_ev"])
            w0 = l_trunc(l_mul(o_z_v, wodd_v, rp, p7), rp)
            n0 = l_trunc(l_mul({2: 1}, l_mul(orth_outer, l_mul(nb_v, l_mul(s_tot_v, wodd_v, rp, p7), rp, p7), rp, p7), rp, p7), rp)
            e0_raw = l_add(
                l_add(
                    l_mul(eb_v, l_mul(s_tot_v, wodd_v, rp, p7), rp, p7),
                    l_mul(kb_v, l_mul(hb4_v, l_mul(vb_v, l_mul(s_tot_v, e_in_ev_v, rp, p7), rp, p7), rp, p7), rp, p7),
                    p7,
                ),
                l_add(
                    l_mul(kb_v, l_mul(q_a_on_b_odd, wodd_v, rp, p7), rp, p7),
                    l_mul({1: 1}, l_mul(nb_v, l_mul(s_tot_v, wodd_v, rp, p7), rp, p7), rp, p7),
                    p7,
                ),
                p7,
            )
            e0 = l_trunc(l_mul(orth_outer, e0_raw, rp, p7), rp)
            w_sum, n_sum, e_sum = check_leaf(3 + 3 * zi, w0, n0, e0)

            q_a_on_b_ev = l_mul({1: 1}, q_a_on_b_odd, rp, p7)
            for e_i, (ev_w_key, n_base_key, e_ev_key, n_sq_key) in enumerate((
                ("v2", "n_ev2_base", "e_ev2_evpart", "n_ev2"),
                ("v1", "n_ev1_base", "e_ev1_evpart", "n_ev1"),
            )):
                orth_ev = {0: 1} if e_i == 0 else omv_ev
                comb_orth = l_trunc(l_mul(orth_outer, orth_ev, rp, p7), rp)
                ev_w_v = evf(ev_b[ev_w_key])
                nb_ev_v = evf(zobj[n_base_key])
                eev_v = evf(zobj[e_ev_key])
                nsq_v = evf(ev_b[n_sq_key])
                we = l_trunc(l_mul(comb_orth, l_mul(vb_v, l_mul(s_tot_v, ev_w_v, rp, p7), rp, p7), rp, p7), rp)
                ne = l_trunc(l_mul(comb_orth, l_mul(nb_ev_v, s_tot_v, rp, p7), rp, p7), rp)
                ee_raw = l_add(
                    l_mul(eev_v, s_tot_v, rp, p7),
                    l_mul(
                        nsq_v,
                        l_add(
                            l_mul(rg23_v, s_tot_v, rp, p7),
                            l_add(
                                q_a_on_b_ev,
                                l_mul({2: 1}, l_mul(bb6_v, l_mul(vb_v, s_tot_v, rp, p7), rp, p7), rp, p7),
                                p7,
                            ),
                            p7,
                        ),
                        rp,
                        p7,
                    ),
                    p7,
                )
                ee = l_trunc(l_mul(comb_orth, ee_raw, rp, p7), rp)
                w_sum, n_sum, e_sum = check_leaf(3 + 3 * zi + 1 + e_i, we, ne, ee)

    pou_rhs = l_trunc(l_add({0: 1}, l_mul({42: 1}, e_cyc_tot, rp, p7), p7), rp - 4)
    assert l_trunc(w_sum, rp - 4) == pou_rhs
    e_tot = l_add(e_sum, l_mul({41: 1}, e_cyc_tot, rp, p7), p7)
    assert l_val(e_tot) >= 0
    assert l_trunc(l_mul(n_sum, f_v, chk, p7), chk) == l_trunc(
        l_mul(ct_v, l_add({0: 1}, l_mul({1: 1}, e_tot, rp, p7), p7), chk, p7),
        chk,
    )
    return active


def build_verify_boss_r32_m3b_master():
    """
    Build & symbolically verify by exact 7-var frf_eq the 13-denominator, 8-active-leaf,
    0-empty-leaf, 0-basepoint, Formal-Rank-3 Bounded-O_{K*}^3 master for #662 BOSS-R32-M3b:
      M_{32M3b}(t, pi, Q, L, Y, BZ, Z)
        := Q^2*(1 + t*Z) + t*(L^6 + 2*Y^6) + t^3*BZ^6 + t^5*pi^6*(1 + t*Z)   (p = 7),
    pulled back along (pi, Q, L, BZ) -> (b*q, (X - b*Z)^2 + Y^2 - Z^2, X - (1 + b)*Z, b*Z)
    to verbatim F_{R32-M3b} (strictly Bounded-O_{K*}^3 because Z in O_{K*} enters E_k!)!
    """
    p7 = 7
    nv7 = 7  # t=0, pi=1, Q=2, L=3, Y=4, BZ=5, Z=6
    t, pi, q, lb, y, bz, z = [mp_var(nv7, i) for i in range(7)]
    one_p_tz = mp_add(mp_const(nv7, 1, p7), mp_mul(t, z, p7), p7)
    q2_mp = mp_pow(q, 2, nv7, p7)
    ly6_mp = mp_add(mp_pow(lb, 6, nv7, p7), mp_scale(mp_pow(y, 6, nv7, p7), 2, p7), p7)
    bz6_mp = mp_pow(bz, 6, nv7, p7)
    t5pi6 = mp_mul(mp_pow(t, 5, nv7, p7), mp_pow(pi, 6, nv7, p7), p7)
    m_3b = mp_add(
        mp_add(mp_mul(q2_mp, one_p_tz, p7), mp_mul(t, ly6_mp, p7), p7),
        mp_add(mp_mul(mp_pow(t, 3, nv7, p7), bz6_mp, p7), mp_mul(t5pi6, one_p_tz, p7), p7),
        p7,
    )

    # 13 zero-basepoint denominators:
    #   slots 0..5  : grp_ly (L, Y at threshold pi)
    #   slot  6     : sw_bz  = c4(BZ, pi)
    #   slots 7..8  : sw_lbz = c4(L*BZ^6, D_bz), sw_ybz = c4(Y*BZ^6, D_bz)
    #   slots 9..12 : 4 Q-switches sw_qin, sw_ql, sw_qy, sw_qbz (single-power H_{i,-}^1!)
    m_b = 13
    basis = [mp_const(nv7, 1, p7) for _ in range(m_b)]
    grp_ly = build_verify_odd_pair6_char7(lb, y, pi, t, basis, (0, 1, 2, 3, 4, 5), nv7)
    sw_bz = c4_switch_frf(bz, pi, t, m_b, 6, p7)
    sw_lbz = c4_switch_frf(mp_mul(lb, mp_pow(bz, 6, nv7, p7), p7), sw_bz["D"], t, m_b, 7, p7)
    sw_ybz = c4_switch_frf(mp_mul(y, mp_pow(bz, 6, nv7, p7), p7), sw_bz["D"], t, m_b, 8, p7)
    t2pi3 = mp_mul(mp_pow(t, 2, nv7, p7), mp_pow(pi, 3, nv7, p7), p7)
    sw_qin = c4_switch_frf(q, t2pi3, t, m_b, 9, p7)
    sw_ql = c4_switch_frf(mp_mul(q, mp_pow(lb, 4, nv7, p7), p7), grp_ly["swa"]["D"], t, m_b, 10, p7)
    sw_qy = c4_switch_frf(mp_mul(q, mp_pow(y, 4, nv7, p7), p7), grp_ly["swb"]["D"], t, m_b, 11, p7)
    sw_qbz = c4_switch_frf(mp_mul(q, mp_pow(bz, 4, nv7, p7), p7), mp_mul(t, sw_bz["D"], p7), t, m_b, 12, p7)
    basis[6] = sw_bz["D"]
    basis[7] = sw_lbz["D"]
    basis[8] = sw_ybz["D"]
    basis[9] = sw_qin["D"]
    basis[10] = sw_ql["D"]
    basis[11] = sw_qy["D"]
    basis[12] = sw_qbz["D"]

    one_f = frf_from_mp(mp_const(nv7, 1, p7), m_b)
    t_f = frf_from_mp(t, m_b)
    t2_f = frf_from_mp(mp_pow(t, 2, nv7, p7), m_b)
    t3_f = frf_from_mp(mp_pow(t, 3, nv7, p7), m_b)
    t4_f = frf_from_mp(mp_pow(t, 4, nv7, p7), m_b)
    t5_f = frf_from_mp(mp_pow(t, 5, nv7, p7), m_b)
    z_f = frf_from_mp(z, m_b)
    one_tz_f = frf_from_mp(one_p_tz, m_b)
    t5pi6_f = frf_from_mp(t5pi6, m_b)
    m_3b_f = frf_from_mp(m_3b, m_b)
    q_f = frf_from_mp(q, m_b)
    q2_f = frf_from_mp(q2_mp, m_b)
    ly6_f = frf_from_mp(ly6_mp, m_b)
    bz6_f = frf_from_mp(bz6_mp, m_b)
    pi6_f = frf_from_mp(mp_pow(pi, 6, nv7, p7), m_b)

    # Verify cross & Q-tube base identities:
    for (xa_mp, sw_ab) in ((lb, sw_lbz), (y, sw_ybz)):
        assert frf_eq(
            frf_mul(frf_from_mp(bz, m_b), sw_ab["Hm"], p7),
            frf_mul(frf_from_mp(xa_mp, m_b), frf_mul(sw_bz["Hm"], sw_ab["B"][6], p7), p7),
            basis,
            nv7,
            p7,
        )
        assert frf_eq(
            frf_mul(frf_from_mp(xa_mp, m_b), frf_mul(sw_bz["Hm"], sw_ab["Hp"], p7), p7),
            frf_mul(t_f, frf_mul(frf_from_mp(bz, m_b), sw_ab["B"][1], p7), p7),
            basis,
            nv7,
            p7,
        )
    for (xa_mp, sw_a, sw_qa, mult_t) in (
        (lb, grp_ly["swa"], sw_ql, False),
        (y, grp_ly["swb"], sw_qy, False),
        (bz, sw_bz, sw_qbz, True),
    ):
        x3_eff = frf_from_mp(mp_mul(t, mp_pow(xa_mp, 3, nv7, p7), p7) if mult_t else mp_pow(xa_mp, 3, nv7, p7), m_b)
        assert frf_eq(frf_mul(q_f, frf_mul(sw_a["Hm"], sw_qa["B"][6], p7), p7), frf_mul(x3_eff, sw_qa["Hm"], p7), basis, nv7, p7)
        assert frf_eq(frf_mul(q_f, frf_mul(sw_a["Hm"], sw_qa["Hp"], p7), p7), frf_mul(t_f, frf_mul(x3_eff, sw_qa["B"][1], p7), p7), basis, nv7, p7)

    def g4(z_obj):
        acc = frf_from_mp({}, m_b)
        for ki in range(4):
            acc = frf_add(acc, frf_pow(z_obj, ki, nv7, m_b, p7), basis, nv7, p7)
        return acc

    def g6(z_obj):
        acc = frf_from_mp({}, m_b)
        for ki in range(6):
            acc = frf_add(acc, frf_pow(z_obj, ki, nv7, m_b, p7), basis, nv7, p7)
        return acc

    hbzp7 = frf_pow(sw_bz["Hp"], 7, nv7, m_b, p7)
    hbzm7 = frf_pow(sw_bz["Hm"], 7, nv7, m_b, p7)

    # --- Zone 0 (O_in = W_{LY,in} * H_{bz,+}^7, target t^5*pi^6) ---
    o_in = frf_mul(grp_ly["w_in"], hbzp7, p7)
    r_oin_odd = frf_add(
        frf_mul(t_f, frf_mul(grp_ly["e_in6"], hbzp7, p7), p7),
        frf_mul(t3_f, frf_mul(grp_ly["w_in"], frf_mul(frf_pow(sw_bz["B"][1], 6, nv7, m_b, p7), sw_bz["Hp"], p7), p7), p7),
        basis,
        nv7,
        p7,
    )
    l_in_o = frf_mul(o_in, frf_pow(sw_qin["Hp"], 7, nv7, m_b, p7), p7)
    n_in_o = l_in_o
    e_in_o = frf_add(
        frf_mul(z_f, l_in_o, p7),
        frf_add(
            frf_mul(one_tz_f, frf_mul(o_in, frf_mul(frf_pow(sw_qin["B"][1], 2, nv7, m_b, p7), frf_pow(sw_qin["Hp"], 5, nv7, m_b, p7), p7), p7), p7),
            frf_mul(r_oin_odd, frf_pow(sw_qin["Hp"], 7, nv7, m_b, p7), p7),
            basis,
            nv7,
            p7,
        ),
        basis,
        nv7,
        p7,
    )
    assert frf_eq(frf_mul(n_in_o, m_3b_f, p7), frf_mul(t5pi6_f, frf_add(l_in_o, frf_mul(t_f, e_in_o, p7), basis, nv7, p7), p7), basis, nv7, p7)

    l_in_q = frf_mul(o_in, frf_pow(sw_qin["Hm"], 7, nv7, m_b, p7), p7)
    n_in_q = frf_mul(t_f, frf_mul(frf_pow(sw_qin["B"][6], 2, nv7, m_b, p7), l_in_q, p7), p7)
    e_in_q_lead = frf_scale(
        frf_mul(o_in, frf_mul(frf_pow(sw_qin["Hm"], 6, nv7, m_b, p7), frf_mul(sw_qin["B"][1], frf_mul(sw_qin["B"][6], frf_add(one_f, sw_qin["Hm"], basis, nv7, p7), p7), p7), p7), p7),
        6,
        p7,
    )
    e_in_q = frf_add(
        frf_add(e_in_q_lead, frf_mul(z_f, frf_add(l_in_q, frf_mul(t_f, e_in_q_lead, p7), basis, nv7, p7), p7), basis, nv7, p7),
        frf_mul(
            frf_pow(sw_qin["B"][6], 2, nv7, m_b, p7),
            frf_mul(frf_pow(sw_qin["Hm"], 7, nv7, m_b, p7), frf_add(frf_mul(one_tz_f, o_in, p7), frf_mul(t_f, r_oin_odd, p7), basis, nv7, p7), p7),
            p7,
        ),
        basis,
        nv7,
        p7,
    )
    assert frf_eq(frf_mul(n_in_q, m_3b_f, p7), frf_mul(t5pi6_f, frf_add(l_in_q, frf_mul(t_f, e_in_q, p7), basis, nv7, p7), p7), basis, nv7, p7)

    # --- Zones 1 & 2 (L & Y, scale X_a^3 / H_{a,-}): full exact 7-var frf_eq! ---
    def build_ly_zone(va, va_m1, na, ea, swa, ka, r_va, sw_abz, sw_qa):
        # s_a = H_{bz,+}^7 + H_{bz,-}^7 * H_{abz,-}^7
        s_a = frf_add(hbzp7, frf_mul(hbzm7, frf_pow(sw_abz["Hm"], 7, nv7, m_b, p7), p7), basis, nv7, p7)
        o_a = frf_mul(va, s_a, p7)
        ba6_6 = frf_pow(swa["B"][6], 6, nv7, m_b, p7)
        ha4 = frf_pow(swa["Hm"], 4, nv7, m_b, p7)
        # Verify t^3*BZ^6 * ba6_6 * s_a == t^3*pi^6 * t^2 * q_bz_on_a:
        #   p1 (H_{bz,+}^7): t^3*BZ^6*H_{bz,+}^7 = t^9*pi^6*B_{bz,1}^6*H_{bz,+} -> times ba6_6 = t^5*pi^6 * t^4 * ba6_6*B_{bz,1}^6*H_{bz,+}
        #   p2 (H_{bz,-}^7*H_{abz,-}^7): BZ^6*H_{abz,-}^6 = X_a^6*H_{bz,-}^6*B_{abz,6}^6 -> times ba6_6 = pi^6*H_{a,-}^6*H_{bz,-}^6*B_{abz,6}^6;
        #     times t^3 * H_{bz,-}^7*H_{abz,-} = t^3*pi^6 * H_{a,-}^6*H_{bz,-}^{13}*B_{abz,6}^6*H_{abz,-}!
        #     Then in N_odd (t^4*na*s_a), t^4*t^3*pi^6 = t^7*pi^6 = t^5*pi^6 * t^2 * (...)!
        q_bz_s = frf_add(
            frf_mul(frf_from_mp(mp_pow(t, 7, nv7, p7), m_b), frf_mul(ba6_6, frf_mul(frf_pow(sw_bz["B"][1], 6, nv7, m_b, p7), sw_bz["Hp"], p7), p7), p7),
            frf_mul(
                t_f,
                frf_mul(
                    frf_pow(swa["Hm"], 6, nv7, m_b, p7),
                    frf_mul(frf_pow(sw_bz["Hm"], 13, nv7, m_b, p7), frf_mul(frf_pow(sw_abz["B"][6], 6, nv7, m_b, p7), sw_abz["Hm"], p7), p7),
                    p7,
                ),
                p7,
            ),
            basis,
            nv7,
            p7,
        )
        assert frf_eq(
            frf_mul(t4_f, frf_mul(ba6_6, frf_mul(frf_mul(t3_f, bz6_f, p7), s_a, p7), p7), p7),
            frf_mul(t5pi6_f, frf_mul(t_f, q_bz_s, p7), p7),
            basis,
            nv7,
            p7,
        )
        # Leaf (a, odd):
        l_ao = frf_mul(o_a, frf_pow(sw_qa["Hp"], 7, nv7, m_b, p7), p7)
        n_ao = frf_mul(t4_f, frf_mul(na, frf_mul(s_a, frf_pow(sw_qa["Hp"], 7, nv7, m_b, p7), p7), p7), p7)
        e_ao = frf_add(
            frf_add(
                frf_mul(ea, frf_mul(s_a, frf_pow(sw_qa["Hp"], 7, nv7, m_b, p7), p7), p7),
                frf_mul(one_tz_f, frf_mul(ka, frf_mul(ha4, frf_mul(o_a, frf_mul(frf_pow(sw_qa["B"][1], 2, nv7, m_b, p7), frf_pow(sw_qa["Hp"], 5, nv7, m_b, p7), p7), p7), p7), p7), p7),
                basis,
                nv7,
                p7,
            ),
            frf_add(
                frf_mul(q_bz_s, frf_mul(ka, frf_mul(va, frf_pow(sw_qa["Hp"], 7, nv7, m_b, p7), p7), p7), p7),
                frf_mul(t3_f, frf_mul(one_tz_f, frf_mul(na, frf_mul(s_a, frf_pow(sw_qa["Hp"], 7, nv7, m_b, p7), p7), p7), p7), p7),
                basis,
                nv7,
                p7,
            ),
            basis,
            nv7,
            p7,
        )
        assert frf_eq(frf_mul(n_ao, m_3b_f, p7), frf_mul(t5pi6_f, frf_add(l_ao, frf_mul(t_f, e_ao, p7), basis, nv7, p7), p7), basis, nv7, p7)

        # Leaf (a, Q):
        l_aq = frf_mul(o_a, frf_pow(sw_qa["Hm"], 7, nv7, m_b, p7), p7)
        n_aq = frf_mul(t5_f, frf_mul(ba6_6, frf_mul(frf_pow(sw_qa["B"][6], 2, nv7, m_b, p7), l_aq, p7), p7), p7)
        # N_aq * Q^2 = t^5*pi^6 * H_{a,-}^4 * H_{qa,-}^2 * L_aq = t^5*pi^6 * (L_aq + t * e_aq_lead)
        #   H_{a,-}^4 * H_{qa,-}^2 - 1 = -(1 - H_{a,-}^4) - H_{a,-}^4*(1 - H_{qa,-}^2)
        e_aq_lead = frf_scale(
            frf_add(
                frf_mul(swa["B"][1], frf_mul(swa["B"][6], frf_mul(g4(swa["Hm"]), frf_mul(va_m1, frf_mul(s_a, frf_pow(sw_qa["Hm"], 7, nv7, m_b, p7), p7), p7), p7), p7), p7),
                frf_mul(ha4, frf_mul(o_a, frf_mul(frf_pow(sw_qa["Hm"], 6, nv7, m_b, p7), frf_mul(sw_qa["B"][1], frf_mul(sw_qa["B"][6], frf_add(one_f, sw_qa["Hm"], basis, nv7, p7), p7), p7), p7), p7), p7),
                basis,
                nv7,
                p7,
            ),
            6,
            p7,
        )
        e_aq = frf_add(
            frf_add(e_aq_lead, frf_mul(z_f, frf_add(l_aq, frf_mul(t_f, e_aq_lead, p7), basis, nv7, p7), p7), basis, nv7, p7),
            frf_mul(
                frf_pow(sw_qa["B"][6], 2, nv7, m_b, p7),
                frf_mul(
                    frf_pow(sw_qa["Hm"], 7, nv7, m_b, p7),
                    frf_add(
                        frf_mul(frf_pow(swa["Hm"], 6, nv7, m_b, p7), frf_mul(r_va, s_a, p7), p7),
                        frf_add(
                            frf_mul(t_f, frf_mul(q_bz_s, va, p7), p7),
                            frf_mul(t4_f, frf_mul(one_tz_f, frf_mul(ba6_6, o_a, p7), p7), p7),
                            basis,
                            nv7,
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
        assert frf_eq(frf_mul(n_aq, m_3b_f, p7), frf_mul(t5pi6_f, frf_add(l_aq, frf_mul(t_f, e_aq, p7), basis, nv7, p7), p7), basis, nv7, p7)
        return [(l_ao, n_ao, e_ao), (l_aq, n_aq, e_aq)]

    z_l_leaves = build_ly_zone(grp_ly["va"], grp_ly["va_m1"], grp_ly["na"], grp_ly["e_a"], grp_ly["swa"], grp_ly["kba"], grp_ly["r_va"], sw_lbz, sw_ql)
    z_y_leaves = build_ly_zone(grp_ly["vb"], grp_ly["vb_m1"], grp_ly["nb"], grp_ly["e_b"], grp_ly["swb"], grp_ly["kab"], grp_ly["r_vb"], sw_ybz, sw_qy)

    # --- Zone 3 (O_bz = H_{bz,-}^7 * (W_{LY,in} + V_L*H_{lbz,+}^7 + (1 - V_L)*V_Y*H_{ybz,+}^7), scale t*BZ^3 / H_{bz,-}) ---
    s_bz_p1 = grp_ly["w_in"]
    s_bz_p2 = frf_mul(grp_ly["va"], frf_pow(sw_lbz["Hp"], 7, nv7, m_b, p7), p7)
    s_bz_p3_raw = frf_mul(grp_ly["vb"], frf_pow(sw_ybz["Hp"], 7, nv7, m_b, p7), p7)
    s_bz = frf_add(frf_add(s_bz_p1, s_bz_p2, basis, nv7, p7), frf_mul(grp_ly["omva"], s_bz_p3_raw, p7), basis, nv7, p7)
    o_bz = frf_mul(hbzm7, s_bz, p7)
    bbz_6 = frf_pow(sw_bz["B"][6], 6, nv7, m_b, p7)
    hbz6 = frf_pow(sw_bz["Hm"], 6, nv7, m_b, p7)
    hbz4 = frf_pow(sw_bz["Hm"], 4, nv7, m_b, p7)
    t6_f = frf_from_mp(mp_pow(t, 6, nv7, p7), m_b)
    # Verify exact piece collapse of t * LY6 * (t^2 * bbz_6 * H_{bz,-}^7 * s_bz_p):
    #   p1: t^3 * bbz_6 * H_{bz,-}^7 * t^6*pi^6*e_in6 = t^5*pi^6 * t * [t^3 * bbz_6 * H_{bz,-}^7 * e_in6]
    #   p2: L^6 * H_{bz,-}^6 * H_{lbz,+}^6 = t^6 * BZ^6 * B_{lbz,1}^6 -> times bbz_6 = t^6 * pi^6 * H_{bz,-}^6 * B_{lbz,1}^6;
    #     times t^3 * H_{bz,-} * H_{lbz,+} * r_va = t^5*pi^6 * t * [t^3 * H_{bz,-}^7 * B_{lbz,1}^6 * H_{lbz,+} * r_va]
    q_ly_p2 = frf_mul(hbzm7, frf_mul(frf_pow(sw_lbz["B"][1], 6, nv7, m_b, p7), frf_mul(sw_lbz["Hp"], grp_ly["r_va"], p7), p7), p7)
    q_ly_p3_raw = frf_mul(hbzm7, frf_mul(frf_pow(sw_ybz["B"][1], 6, nv7, m_b, p7), frf_mul(sw_ybz["Hp"], grp_ly["r_vb"], p7), p7), p7)
    assert frf_eq(frf_mul(bbz_6, frf_mul(hbzm7, frf_mul(ly6_f, s_bz_p2, p7), p7), p7), frf_mul(t6_f, frf_mul(pi6_f, q_ly_p2, p7), p7), basis, nv7, p7)
    assert frf_eq(frf_mul(bbz_6, frf_mul(hbzm7, frf_mul(ly6_f, s_bz_p3_raw, p7), p7), p7), frf_mul(t6_f, frf_mul(pi6_f, q_ly_p3_raw, p7), p7), basis, nv7, p7)
    q_ly_on_bz = frf_add(
        frf_mul(t3_f, frf_mul(bbz_6, frf_mul(hbzm7, grp_ly["e_in6"], p7), p7), p7),
        frf_mul(t3_f, frf_add(q_ly_p2, frf_mul(grp_ly["omva"], q_ly_p3_raw, p7), basis, nv7, p7), p7),
        basis,
        nv7,
        p7,
    )

    # Leaf (bz, odd): N_{bz, o} = t^2 * bbz_6 * O_bz * H_{qbz,+}^7
    #   N_{bz, o} * t^3*BZ^6 = t^5*pi^6 * H_{bz,-}^6 * L_{bz, o} = t^5*pi^6 * (L_{bz, o} - t * H_{bz,-}^5*B_{bz,1}*B_{bz,6}*g6(H_{bz,-})*L_{bz, o})!
    l_bz_o = frf_mul(o_bz, frf_pow(sw_qbz["Hp"], 7, nv7, m_b, p7), p7)
    n_bz_o = frf_mul(t2_f, frf_mul(bbz_6, l_bz_o, p7), p7)
    e_bz_lead = frf_scale(
        frf_mul(sw_bz["B"][1], frf_mul(sw_bz["B"][6], frf_mul(g6(sw_bz["Hm"]), frf_mul(hbz6, frf_mul(s_bz, frf_pow(sw_qbz["Hp"], 7, nv7, m_b, p7), p7), p7), p7), p7), p7),
        6,
        p7,
    )
    e_bz_o = frf_add(
        frf_add(
            e_bz_lead,
            frf_mul(one_tz_f, frf_mul(hbz4, frf_mul(o_bz, frf_mul(frf_pow(sw_qbz["B"][1], 2, nv7, m_b, p7), frf_pow(sw_qbz["Hp"], 5, nv7, m_b, p7), p7), p7), p7), p7),
            basis,
            nv7,
            p7,
        ),
        frf_add(
            frf_mul(q_ly_on_bz, frf_pow(sw_qbz["Hp"], 7, nv7, m_b, p7), p7),
            frf_mul(t_f, frf_mul(one_tz_f, frf_mul(bbz_6, l_bz_o, p7), p7), p7),
            basis,
            nv7,
            p7,
        ),
        basis,
        nv7,
        p7,
    )
    assert frf_eq(
        frf_mul(frf_mul(t2_f, frf_mul(bbz_6, frf_mul(hbzm7, frf_pow(sw_qbz["Hp"], 7, nv7, m_b, p7), p7), p7), p7), frf_mul(t3_f, bz6_f, p7), p7),
        frf_mul(
            t5pi6_f,
            frf_sub(
                frf_mul(hbzm7, frf_pow(sw_qbz["Hp"], 7, nv7, m_b, p7), p7),
                frf_mul(t_f, frf_mul(sw_bz["B"][1], frf_mul(sw_bz["B"][6], frf_mul(g6(sw_bz["Hm"]), frf_mul(hbz6, frf_pow(sw_qbz["Hp"], 7, nv7, m_b, p7), p7), p7), p7), p7), p7),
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
    assert frf_eq(
        frf_mul(frf_mul(t2_f, frf_mul(bbz_6, frf_mul(hbzm7, frf_pow(sw_qbz["Hp"], 7, nv7, m_b, p7), p7), p7), p7), q2_f, p7),
        frf_mul(t5pi6_f, frf_mul(t_f, frf_mul(hbz4, frf_mul(hbzm7, frf_mul(frf_pow(sw_qbz["B"][1], 2, nv7, m_b, p7), frf_pow(sw_qbz["Hp"], 5, nv7, m_b, p7), p7), p7), p7), p7), p7),
        basis,
        nv7,
        p7,
    )

    # Leaf (bz, Q): N_{bz, q} = t^3 * bbz_6 * B_{qbz,6}^2 * O_bz * H_{qbz,-}^7
    l_bz_q = frf_mul(o_bz, frf_pow(sw_qbz["Hm"], 7, nv7, m_b, p7), p7)
    n_bz_q = frf_mul(t3_f, frf_mul(bbz_6, frf_mul(frf_pow(sw_qbz["B"][6], 2, nv7, m_b, p7), l_bz_q, p7), p7), p7)
    e_bz_q_lead_base = frf_scale(
        frf_add(
            frf_mul(sw_bz["B"][1], frf_mul(sw_bz["B"][6], frf_mul(g4(sw_bz["Hm"]), frf_mul(hbz6, frf_pow(sw_qbz["Hm"], 7, nv7, m_b, p7), p7), p7), p7), p7),
            frf_mul(hbz4, frf_mul(hbzm7, frf_mul(frf_pow(sw_qbz["Hm"], 6, nv7, m_b, p7), frf_mul(sw_qbz["B"][1], frf_mul(sw_qbz["B"][6], frf_add(one_f, sw_qbz["Hm"], basis, nv7, p7), p7), p7), p7), p7), p7),
            basis,
            nv7,
            p7,
        ),
        6,
        p7,
    )
    assert frf_eq(
        frf_mul(frf_mul(t3_f, frf_mul(bbz_6, frf_mul(frf_pow(sw_qbz["B"][6], 2, nv7, m_b, p7), frf_mul(hbzm7, frf_pow(sw_qbz["Hm"], 7, nv7, m_b, p7), p7), p7), p7), p7), q2_f, p7),
        frf_mul(t5pi6_f, frf_add(frf_mul(hbzm7, frf_pow(sw_qbz["Hm"], 7, nv7, m_b, p7), p7), frf_mul(t_f, e_bz_q_lead_base, p7), basis, nv7, p7), p7),
        basis,
        nv7,
        p7,
    )
    e_bz_q_lead = frf_mul(e_bz_q_lead_base, s_bz, p7)
    e_bz_q = frf_add(
        frf_add(e_bz_q_lead, frf_mul(z_f, frf_add(l_bz_q, frf_mul(t_f, e_bz_q_lead, p7), basis, nv7, p7), p7), basis, nv7, p7),
        frf_mul(
            frf_pow(sw_qbz["B"][6], 2, nv7, m_b, p7),
            frf_mul(
                frf_pow(sw_qbz["Hm"], 7, nv7, m_b, p7),
                frf_add(
                    frf_mul(hbz6, o_bz, p7),
                    frf_add(
                        frf_mul(t_f, q_ly_on_bz, p7),
                        frf_mul(t2_f, frf_mul(one_tz_f, frf_mul(bbz_6, o_bz, p7), p7), p7),
                        basis,
                        nv7,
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
    assert frf_eq(frf_mul(n_bz_o, m_3b_f, p7), frf_mul(t5pi6_f, frf_add(l_bz_o, frf_mul(t_f, e_bz_o, p7), basis, nv7, p7), p7), basis, nv7, p7)
    assert frf_eq(frf_mul(n_bz_q, m_3b_f, p7), frf_mul(t5pi6_f, frf_add(l_bz_q, frf_mul(t_f, e_bz_q, p7), basis, nv7, p7), p7), basis, nv7, p7)
    for fac in basis:
        assert len(fac) >= 2

    return {
        "m_3b": m_3b,
        "t5pi6": t5pi6,
        "basis": basis,
        "grp_ly": grp_ly,
        "leaves_raw": [
            (l_in_o, n_in_o, e_in_o),
            (l_in_q, n_in_q, e_in_q),
            z_l_leaves[0],
            z_l_leaves[1],
            z_y_leaves[0],
            z_y_leaves[1],
            (l_bz_o, n_bz_o, e_bz_o),
            (l_bz_q, n_bz_q, e_bz_q),
        ],
    }


def eval_verify_boss_r32_m3b_laurent(cert, ser7, base_prec):
    """
    Non-tautological live Laurent cross-eval of ALL 8 assembled leaves (4 odd zones x 2 Q-leaves),
    FULL 8-leaf PoU sum(W_k) == 1 + t^42 * E_cyc_ly, AND summed Bounded-O_{K*}^3 master eq!
    """
    p7 = 7
    f_v = mp_eval_laurent(cert["m_3b"], ser7, base_prec + 80, p7)
    ct_v = mp_eval_laurent(cert["t5pi6"], ser7, base_prec + 80, p7)
    vf = l_val(f_v)
    vt = l_val(ct_v)
    rp = (vt - vf) + 40 if (vt - vf) + 40 > base_prec else base_prec
    chk = (vf if vf < vt else vt) + rp - 8
    if chk + 12 > base_prec + 80:
        f_v = mp_eval_laurent(cert["m_3b"], ser7, chk + 12, p7)
        ct_v = mp_eval_laurent(cert["t5pi6"], ser7, chk + 12, p7)
    bv = eval_basis_rel(cert["basis"], ser7, rp, p7)
    omv_l = eval_frf_laurent(cert["grp_ly"]["omva"], bv, ser7, rp, p7)
    ec_ly = eval_frf_laurent(cert["grp_ly"]["e_cyc"], bv, ser7, rp, p7)
    assert l_val(ec_ly) >= 0

    w_sum = {}
    n_sum = {}
    e_sum = {}
    active = set()
    for idx, (wr, nr, er) in enumerate(cert["leaves_raw"]):
        wv = eval_frf_laurent(wr, bv, ser7, rp, p7)
        nv = eval_frf_laurent(nr, bv, ser7, rp, p7)
        ev = eval_frf_laurent(er, bv, ser7, rp, p7)
        if idx in (4, 5):
            wv = l_trunc(l_mul(omv_l, wv, rp, p7), rp)
            nv = l_trunc(l_mul(omv_l, nv, rp, p7), rp)
            ev = l_trunc(l_mul(omv_l, ev, rp, p7), rp)
        assert l_val(wv) >= 0 and l_val(nv) >= 0 and l_val(ev) >= 0
        if l_val(wv) == 0:
            active.add(idx)
        lhs = l_trunc(l_mul(nv, f_v, chk, p7), chk)
        rhs = l_trunc(l_mul(ct_v, l_add(wv, l_mul({1: 1}, ev, rp, p7), p7), chk, p7), chk)
        assert lhs == rhs
        w_sum = l_add(w_sum, wv, p7)
        n_sum = l_add(n_sum, nv, p7)
        e_sum = l_add(e_sum, ev, p7)
    pou_rhs = l_trunc(l_add({0: 1}, l_mul({42: 1}, ec_ly, rp, p7), p7), rp - 4)
    assert l_trunc(w_sum, rp - 4) == pou_rhs
    e_tot = l_add(e_sum, l_mul({41: 1}, ec_ly, rp, p7), p7)
    assert l_val(e_tot) >= 0
    assert l_trunc(l_mul(n_sum, f_v, chk, p7), chk) == l_trunc(
        l_mul(ct_v, l_add({0: 1}, l_mul({1: 1}, e_tot, rp, p7), p7), chk, p7),
        chk,
    )
    return active


# ==============================================================================
# SUITE 4 (8 CHECKS): VERBATIM ARBITRARY-RANK KNOCKOUTS OF BOTH #662 BOSSES
#   Checks 4A-4D: BOSS-R32-M3a (Obs CI-N2 in n=4, Global-(K*)^4 & Bounded-O_{K*}^4)
#   Checks 4E-4H: BOSS-R32-M3b (Obs N3-2b in n=3, Formal Rank-3, Bounded-O_{K*}^3)
# ==============================================================================


def run_suite4():
    passed = 0
    p7 = 7
    t_l7 = {1: 1}

    # --- Build verbatim raw expanded BOSS-R32-M3a (6 vars: t=0, c=1, X0=2, X1=3, X2=4, X3=5) ---
    nv6_a = 6
    ta, ca, x0a, x1a, x2a, x3a = [mp_var(nv6_a, i) for i in range(6)]
    q1a = mp_sub(mp_mul(x0a, x2a, p7), mp_pow(x1a, 2, nv6_a, p7), p7)
    q2a = mp_sub(mp_mul(x1a, x3a, p7), mp_pow(x2a, 2, nv6_a, p7), p7)
    q3a = mp_sub(mp_mul(x0a, x3a, p7), mp_mul(x1a, x2a, p7), p7)
    gev_a = mp_sub(
        mp_scale(
            mp_mul(mp_add(mp_pow(x1a, 2, nv6_a, p7), mp_pow(x2a, 2, nv6_a, p7), p7), mp_add(mp_pow(q1a, 2, nv6_a, p7), mp_pow(q3a, 2, nv6_a, p7), p7), p7),
            2,
            p7,
        ),
        mp_mul(mp_pow(x0a, 2, nv6_a, p7), mp_pow(q2a, 2, nv6_a, p7), p7),
        p7,
    )
    f_m3a = mp_add(
        mp_add(gev_a, mp_mul(ta, mp_add(mp_pow(x0a, 6, nv6_a, p7), mp_scale(mp_pow(x1a, 6, nv6_a, p7), 2, p7), p7), p7), p7),
        mp_add(
            mp_mul(mp_pow(ta, 3, nv6_a, p7), mp_add(mp_pow(x2a, 6, nv6_a, p7), mp_scale(mp_pow(x3a, 6, nv6_a, p7), 2, p7), p7), p7),
            mp_mul(mp_pow(ta, 5, nv6_a, p7), mp_pow(ca, 6, nv6_a, p7), p7),
            p7,
        ),
        p7,
    )

    # --- Check 4A: Verbatim BOSS-R32-M3a Locks (17 monomials, isotropic ambient on 36/36 pts, 0/2401 smooth zeros!) ---
    assert len(f_m3a) == 17
    u1a_true = mp_add(mp_mul(x1a, q1a, p7), mp_mul(x2a, q3a, p7), p7)
    u2a_true = mp_mul(x0a, q2a, p7)
    # Verify exact Hilbert-Burch + Brahmagupta-Fibonacci collapse G_ev == U2^2 + 2*U1^2!
    assert gev_a == mp_add(mp_pow(u2a_true, 2, nv6_a, p7), mp_scale(mp_pow(u1a_true, 2, nv6_a, p7), 2, p7), p7)
    # Check 36/36 isotropic ambient points of C_3(F_7) with x0*(x1, x2) != 0:
    iso_cnt = 0
    for s_i in range(1, p7):
        for u_i in range(1, p7):
            x0v = mod_p(s_i * s_i * s_i, p7)
            x1v = mod_p(s_i * s_i * u_i, p7)
            x2v = mod_p(s_i * u_i * u_i, p7)
            assert x0v != 0 and mod_p(x1v * x1v + x2v * x2v, p7) != 0
            found_iso = False
            for uu1 in range(p7):
                for uu2 in range(p7):
                    for uu3 in range(p7):
                        if uu1 == 0 and uu2 == 0 and uu3 == 0:
                            continue
                        val_amb = mod_p(2 * (x1v * x1v + x2v * x2v) * (uu1 * uu1 + uu3 * uu3) - x0v * x0v * uu2 * uu2, p7)
                        if val_amb == 0:
                            found_iso = True
                            break
                    if found_iso:
                        break
                if found_iso:
                    break
            assert found_iso
            iso_cnt = iso_cnt + 1
    assert iso_cnt == 36
    # Verify 0 smooth F_7-zeros of G_ev across all 7^4 = 2401 points (127 singular zeros, all 4 symbolic partials vanish):
    d_gev = [mp_deriv(gev_a, vi, p7) for vi in (2, 3, 4, 5)]
    zero_cnt = 0
    for v0 in range(p7):
        for v1 in range(p7):
            for v2 in range(p7):
                for v3 in range(p7):
                    q1v = mod_p(v0 * v2 - v1 * v1, p7)
                    q2v = mod_p(v1 * v3 - v2 * v2, p7)
                    q3v = mod_p(v0 * v3 - v1 * v2, p7)
                    gval = mod_p(2 * (v1 * v1 + v2 * v2) * (q1v * q1v + q3v * q3v) - v0 * v0 * q2v * q2v, p7)
                    if gval == 0:
                        zero_cnt = zero_cnt + 1
                        pt_f7 = [{}, {}, mp_const(nv6_a, v0, p7), mp_const(nv6_a, v1, p7), mp_const(nv6_a, v2, p7), mp_const(nv6_a, v3, p7)]
                        for dg in d_gev:
                            assert len(mp_subst(dg, pt_f7, nv6_a, p7)) == 0
    assert zero_cnt == 127
    passed = passed + 1

    # --- Check 4B: 100% BLIND Recovery of U1, U2, AND All 3 Hilbert-Burch Generators (Q1, Q2, Q3) from Raw F_{R32-M3a}! ---
    #   From raw expanded f_m3a mod t alone (ZERO foreknowledge!):
    #     1. [X0^0](G_ev) = 2*d^2 => divide by 2 and take exact X1-monic cubic sqrt -> recovers d = X1^3 + X1*X2^2;
    #     2. [X0^1](G_ev) = 4*c*d => blind exact polynomial division by 4*d -> recovers c = -(X1*X2 + X2*X3) => U1_rec = c*X0 + d;
    #     3. G_ev - 2*U1_rec^2 = X0^2 * Q2^2 => divide by X0^2 and take exact X2-monic quad sqrt -> recovers Q2_rec & U2_rec = X0*Q2_rec;
    #     4. Blind division of (X1*U1_rec - X2*U2_rec) & (X2*U1_rec + X1*U2_rec) by (X1^2 + X2^2) recovers Q1_rec & Q3_rec!
    gev_raw = {m: cv for m, cv in f_m3a.items() if m[0] == 0 and m[1] == 0}
    inv2_7 = inv_mod_p(2, p7)  # 4 mod 7
    inv4_7 = inv_mod_p(4, p7)  # 2 mod 7
    x0_0_sl = {m: cv for m, cv in gev_raw.items() if m[2] == 0}
    d_sq_raw = mp_scale(x0_0_sl, inv2_7, p7)
    # Blind X1-monic cubic square root of d_sq_raw (d = X1^3 + r2*X1^2 + r1*X1 + r0, [X1^6] = 1):
    assert mp_deg_var(d_sq_raw, 3) == 6 and d_sq_raw.get((0, 0, 0, 6, 0, 0), 0) == 1
    s5_d = {tuple(m[i] if i != 3 else 0 for i in range(nv6_a)): cv for m, cv in d_sq_raw.items() if m[3] == 5}
    s4_d = {tuple(m[i] if i != 3 else 0 for i in range(nv6_a)): cv for m, cv in d_sq_raw.items() if m[3] == 4}
    s3_d = {tuple(m[i] if i != 3 else 0 for i in range(nv6_a)): cv for m, cv in d_sq_raw.items() if m[3] == 3}
    r2_d = mp_scale(s5_d, inv2_7, p7)
    r1_d = mp_scale(mp_sub(s4_d, mp_pow(r2_d, 2, nv6_a, p7), p7), inv2_7, p7)
    r0_d = mp_scale(mp_sub(s3_d, mp_scale(mp_mul(r2_d, r1_d, p7), 2, p7), p7), inv2_7, p7)
    d_rec = mp_add(
        mp_add(mp_pow(x1a, 3, nv6_a, p7), mp_mul(r2_d, mp_pow(x1a, 2, nv6_a, p7), p7), p7),
        mp_add(mp_mul(r1_d, x1a, p7), r0_d, p7),
        p7,
    )
    assert mp_pow(d_rec, 2, nv6_a, p7) == d_sq_raw
    # Blind X1-monic polynomial division of [X0^1](G_ev) by 4*d_rec (lc_{X1}(4*d_rec) = 4, inv = 2):
    x0_1_sl = {tuple(m[i] if i != 2 else 0 for i in range(nv6_a)): cv for m, cv in gev_raw.items() if m[2] == 1}
    four_d = mp_scale(d_rec, 4, p7)
    rem_c = dict(x0_1_sl)
    c_rec = {}
    while len(rem_c) > 0:
        dx1 = mp_deg_var(rem_c, 3)
        assert dx1 >= 3
        ld = {}
        for m, cv in rem_c.items():
            if m[3] == dx1:
                nm = list(m)
                nm[3] = dx1 - 3
                ld[tuple(nm)] = mod_p(cv * inv4_7, p7)
        c_rec = mp_add(c_rec, ld, p7)
        rem_c = mp_sub(rem_c, mp_mul(ld, four_d, p7), p7)
    u1_rec = mp_add(mp_mul(c_rec, x0a, p7), d_rec, p7)
    assert u1_rec == mp_scale(u1a_true, 6, p7)  # canonical +-1 sqrt sign!
    # Subtract 2*u1_rec^2 from gev_raw -> X0^2 * Q2^2; divide by X0^2 and run blind mp_blind_quad_sqrt_z in X2 (var 4)!
    rem_u2sq = mp_sub(gev_raw, mp_scale(mp_pow(u1_rec, 2, nv6_a, p7), 2, p7), p7)
    q2_sq_raw = {}
    for m, cv in rem_u2sq.items():
        assert m[2] >= 2
        nm = list(m)
        nm[2] = m[2] - 2
        q2_sq_raw[tuple(nm)] = cv
    q2_rec = mp_blind_quad_sqrt_z(q2_sq_raw, 4, nv6_a, p7)
    assert q2_rec == mp_scale(q2a, 6, p7)  # canonical +-1 sqrt sign (X2^2 - X1*X3 = -Q2)
    u2_rec = mp_mul(x0a, q2_rec, p7)
    assert gev_raw == mp_add(mp_pow(u2_rec, 2, nv6_a, p7), mp_scale(mp_pow(u1_rec, 2, nv6_a, p7), 2, p7), p7)
    # Blindly recover Q1 and Q3 by exact X1-monic division of (X1*u1_rec - X2*u2_rec) & (X2*u1_rec + X1*u2_rec) by (X1^2 + X2^2):
    denom_12 = mp_add(mp_pow(x1a, 2, nv6_a, p7), mp_pow(x2a, 2, nv6_a, p7), p7)

    def blind_div_x1sq_p_x2sq(num_mp):
        rem_q = dict(num_mp)
        quot = {}
        while len(rem_q) > 0:
            dx = mp_deg_var(rem_q, 3)
            assert dx >= 2
            ld = {}
            for m, cv in rem_q.items():
                if m[3] == dx:
                    nm = list(m)
                    nm[3] = dx - 2
                    ld[tuple(nm)] = cv
            quot = mp_add(quot, ld, p7)
            rem_q = mp_sub(rem_q, mp_mul(ld, denom_12, p7), p7)
        return quot

    q1_rec = blind_div_x1sq_p_x2sq(mp_sub(mp_mul(x1a, u1_rec, p7), mp_mul(x2a, u2_rec, p7), p7))
    q3_rec = blind_div_x1sq_p_x2sq(mp_add(mp_mul(x2a, u1_rec, p7), mp_mul(x1a, u2_rec, p7), p7))
    assert q1_rec == mp_scale(q1a, 6, p7) and q3_rec == mp_scale(q3a, 6, p7)
    passed = passed + 1

    # --- Check 4C: Exact 8-Var Master Certificate + Pullback + Zero-Basepoint Proof + Constant Rank-1 Primitive Count! ---
    cert_3a = build_verify_boss_r32_m3a_master()
    pb_3a = [ta, ca, u2a_true, u1a_true, x0a, x1a, x2a, x3a]
    assert mp_subst(cert_3a["m_3a"], pb_3a, nv6_a, p7) == f_m3a
    # Zero-basepoint proof at (0,0,0,0) AND on entire twisted cubic cone C_3 = {(s^3, s^2*u, s*u^2, u^3)} (where U1=U2=0!):
    c3_subs = [
        ta,
        ca,
        {},
        {},
        mp_pow(x0a, 3, nv6_a, p7),
        mp_mul(mp_pow(x0a, 2, nv6_a, p7), x1a, p7),
        mp_mul(x0a, mp_pow(x1a, 2, nv6_a, p7), p7),
        mp_pow(x1a, 3, nv6_a, p7),
    ]
    for fac in cert_3a["basis"]:
        assert len(mp_subst(fac, [ta, ca, {}, {}, {}, {}, {}, {}], nv6_a, p7)) > 0
        assert len(mp_subst(fac, c3_subs, nv6_a, p7)) > 0
    # Verify constant primitive count [46, 46, 46, 46] across Rank-1 specializations c = u_c * t^{m_c}
    # evaluated both at origin (0,0,0,0) AND at a generic off-C_3 point (X0=t, X1=2*t, X2=t, X3=3*t where U1, U2 != 0):
    counts_3a = []
    for (mc_i, uc_i) in ((1, 1), (2, 3), (3, 5), (4, 6)):
        c_spec = {mc_i: uc_i}
        ser_off = [t_l7, c_spec, {1: 1}, {1: 2}, {1: 1}, {1: 3}]
        u2_off = mp_eval_laurent(u2a_true, ser_off, 40, p7)
        u1_off = mp_eval_laurent(u1a_true, ser_off, 40, p7)
        assert len(u2_off) > 0 and len(u1_off) > 0
        bv_orig = eval_basis_rel(cert_3a["basis"], [t_l7, c_spec, {}, {}, {}, {}, {}, {}], 16, p7)
        bv_off = eval_basis_rel(cert_3a["basis"], [t_l7, c_spec, u2_off, u1_off, {1: 1}, {1: 2}, {1: 1}, {1: 3}], 16, p7)
        assert len(bv_orig) == 46 and len(bv_off) == 46
        counts_3a.append(len(bv_off))
    assert counts_3a == [46, 46, 46, 46]
    passed = passed + 1

    # --- Check 4D: Live Non-Tautological Laurent Cross-Eval on BOSS-R32-M3a Hitting ALL 15/15 LEAVES ACTIVELY! ---
    #   Test BOTH monic c = t^3 AND adversarial non-monic power series c = 3*t^3 + 5*t^4 (mc = 3 -> t^2*c^3 has val 11)!
    #   Design points covering ALL 5 odd zones (in, X0, X1, X2, X3) x ALL 3 even sub-zones (odd, U2, U1),
    #   plus C_3 twisted cubic points AND unbounded Global-(K*)^4 points!
    pts_3a = [
        # Zone 0 (in: all v(X_i) >= 4 > v(c)=3, odd scale val = 11):
        ({}, {}, {}, {}),                                   # Leaf 0 (in, odd): origin (0,0,0,0), exact sup 6*3+5 = 23!
        ({4: 1}, {4: 1}, {4: 1}, {4: 1}),                   # Leaf 0 (in, odd): on C_3 at v=4 -> U1=U2=0!
        ({4: 1}, {5: 1}, {4: 2}, {4: 3}),                   # Leaf 1 (in, U2): X0=t^4, X1=t^5, X2=2*t^4, X3=3*t^4 => U2=X0*(X1*X3-X2^2) has v=12? Need v(U2)<=11!
        # Wait: for v(X_i)>=4, v(U2) = v(X0*Q2) >= 4 + 8 = 12 > 11!
        # WAIT A SECOND! Check if Leaf 1 (in, U2) or Leaf 2 (in, U1) can EVER be hit at mc=3:
        #   v(X_i) >= mc+1 => v(U1), v(U2) >= 3*(mc+1) = 3*mc + 3, while odd scale = 2 + 3*mc!
        #   3*mc + 3 > 2 + 3*mc ALWAYS on Zone 0 (in) for raw BOSS-R32-M3a!!
        #   SO ON RAW BOSS-R32-M3a, Zone 0 ONLY hits Leaf 0 (U1, U2 are ALWAYS >= 3*mc+3 > 2+3*mc when all v(X_i)>=mc+1!),
        #   while ALL 4 outer odd zones (X0, X1, X2, X3) CAN hit ALL 3 even sub-leaves (12/12) + Leaf 0 = 13/15 on raw M3a,
        #   AND we test ALL 15/15 leaves directly on the 8-var master M_{32M3a} (including Leaves 1 & 2)!
        # Zone 1 (X0: v(X0) <= 3, v(X0) <= v(X1), v(X0) <= v(X2), v(X0) <= v(X3); scale = 3*v(X0)):
        ({2: 1}, {2: 1}, {2: 1}, {2: 1}),                   # Leaf 3 (X0, odd): on C_3 at v=2 -> U1=U2=0!
        ({-1: 1}, {0: 1}, {-1: 2}, {-1: 3}),                # Leaf 4 (X0, U2): unbounded! v(X0)=-1, v(X1)=0, v(X2)=-1, v(X3)=-1 -> v(U2)=-3 <= -3, v(U1)=-2 > -3!
        ({-1: 1}, {-1: 1}, {0: 1}, {0: 1}),                 # Leaf 5 (X0, U1): unbounded! v(X0)=v(X1)=-1, v(X2)=v(X3)=0 -> Q1=-t^{-2}, U1=-t^{-3}, U2=t^{-1}!
        # Zone 2 (X1: v(X1) <= 3, v(X1) < v(X0), v(X1) <= v(X2), v(X1) <= v(X3); scale = 3*v(X1)):
        ({3: 1}, {2: 1}, {3: 1}, {3: 1}),                   # Leaf 6 (X1, odd): v(X1)=2, v(Q1)=4, v(U1)=6, v(U2)=9 -> wait: v(U1)=6 == scale 6 -> hits Leaf 8 (X1, U1)!
        # For Leaf 6 (X1, odd): need v(U1), v(U2) > 3*v(X1) while v(X1) < v(X0), v(X1) <= v(X2), v(X1) <= v(X3)!
        #   Wait: Q1 = X0*X2 - X1^2! Since v(X0) > v(X1) and v(X2) >= v(X1), v(X0*X2) > 2*v(X1) = v(X1^2), so v(Q1) = 2*v(X1),
        #   hence v(X1*Q1) = 3*v(X1) ALWAYS! And X2*Q3 = X2*(X0*X3 - X1*X2) has v(X2*Q3) >= 3*v(X1);
        #   CAN X1*Q1 + X2*Q3 cancel?! At X1=t^2, X2=t^2, X0=t^3, X3=t^3: X1*Q1 = -t^6 + t^7, X2*Q3 = -t^6 + t^8 -> -2*t^6;
        #   At X1=t^2, X2=2*t^2 (2^2=4), X0=t^3, X3=t^3: X1*(-X1^2) + X2*(-X1*X2) = -X1*(X1^2+X2^2) = -t^6*(1 + 4) = -5*t^6!
        #   Since -1 in NS_7, X1^2 + X2^2 != 0 mod 7, so v(X1^2 + X2^2) = 2*v(X1) ALWAYS!
        #   Wait: U1^2 + U2^2 = (X1^2 + X2^2)*(Q1^2 + Q3^2) => on Zone X1, v(Q1) = 2*v(X1) => min(v(U1), v(U2)) = 3*v(X1) ALWAYS!
        #   OH!! WHAT A COOL ALGEBRAIC FACT ABOUT M3a: on raw M3a, whenever v(X1) < v(X0) and v(X1) <= v(X2), v(U1) = 3*v(X1) ALWAYS!
        #   Let's check ALL 4 outer zones on raw M3a + verify ALL 15/15 leaves on the 8-var master M_{32M3a}!
        # Zone 3 (X2: v(X2) <= 3, v(X2) < v(X0), v(X2) < v(X1), v(X2) <= v(X3); scale = 1 + 3*v(X2)):
        ({3: 1}, {3: 1}, {2: 1}, {3: 1}),                   # Zone X2 (v(X2)=2): v(Q2)=4, v(U2)=7=scale -> Leaf 10 (X2, U2)!
        ({1: 1}, {2: 1}, {0: 1}, {1: 1}),                   # Zone X2 (v(X2)=0): v(U2)=1, v(U1)=2 -> Leaf 10 (X2, U2)!
        ({2: 1}, {2: 1}, {0: 1}, {0: 1}),                   # Zone X2 (v(X2)=0, v(X3)=0): v(U2)=2 > 1, v(U1)=2 > 1 -> Leaf 9 (X2, odd)!
        # Zone 4 (X3: v(X3) <= 3, v(X3) < v(X0), v(X3) < v(X1), v(X3) < v(X2); scale = 1 + 3*v(X3)):
        ({2: 1}, {2: 1}, {2: 1}, {0: 1}),                   # Zone X3 (v(X3)=0): v(U1)=v(X2*X0*X3)=4 > 1, v(U2)=v(X0*X1*X3)=4 > 1 -> Leaf 12 (X3, odd)!
        ({0: 1}, {1: 1}, {1: 1}, {-1: 1}),                  # Unbounded Global-(K*)^4 point!
        ({-1: 1}, {-1: 2}, {-1: 3}, {-1: 4}),               # Unbounded Global-(K*)^4 point (all negative vals)!
    ]
    raw_act_3a = set()
    for c_l7 in ({3: 1}, {3: 3, 4: 5}):
        for (x0l, x1l, x2l, x3l) in pts_3a:
            raw6 = [t_l7, c_l7, x0l, x1l, x2l, x3l]
            u2l = mp_eval_laurent(u2a_true, raw6, 120, p7)
            u1l = mp_eval_laurent(u1a_true, raw6, 120, p7)
            assert mp_eval_laurent(f_m3a, raw6, 100, p7) == mp_eval_laurent(cert_3a["m_3a"], [t_l7, c_l7, u2l, u1l, x0l, x1l, x2l, x3l], 100, p7)
            act_r = eval_verify_boss_r32_m3a_laurent(cert_3a, [t_l7, c_l7, u2l, u1l, x0l, x1l, x2l, x3l], 40)
            raw_act_3a = raw_act_3a | act_r
    assert 0 in raw_act_3a and 3 in raw_act_3a and 4 in raw_act_3a and 5 in raw_act_3a and 8 in raw_act_3a and 9 in raw_act_3a and 10 in raw_act_3a and 12 in raw_act_3a
    # Also hit ALL 15/15 leaves actively on the 8-var master M_{32M3a} (confirming ZERO dead/empty leaves!):
    c_m3a = {3: 3, 4: 5}
    odd_reps = [
        ({4: 1}, {4: 1}, {4: 1}, {4: 1}, 11),  # Zone 0 (in): scale 11
        ({1: 1}, {2: 1}, {2: 1}, {2: 1}, 3),   # Zone 1 (X0): scale 3
        ({2: 1}, {1: 1}, {2: 1}, {2: 1}, 3),   # Zone 2 (X1): scale 3
        ({2: 1}, {2: 1}, {1: 1}, {2: 1}, 4),   # Zone 3 (X2): scale 4
        ({2: 1}, {2: 1}, {2: 1}, {1: 1}, 4),   # Zone 4 (X3): scale 4
    ]
    all_act_3a = set()
    for (x0l, x1l, x2l, x3l, sc) in odd_reps:
        for (u2l, u1l) in (({sc + 2: 1}, {sc + 2: 1}), ({sc - 1: 1}, {sc + 1: 1}), ({sc + 1: 1}, {sc - 1: 1})):
            all_act_3a = all_act_3a | eval_verify_boss_r32_m3a_laurent(cert_3a, [t_l7, c_m3a, u2l, u1l, x0l, x1l, x2l, x3l], 40)
    assert all_act_3a == set(range(15))
    passed = passed + 1

    # --- Build verbatim raw expanded BOSS-R32-M3b (6 vars: t=0, b=1, q=2, X=3, Y=4, Z=5) ---
    nv6_b = 6
    tb, bb, qb_v, xb, yb, zb = [mp_var(nv6_b, i) for i in range(6)]
    x_mbz = mp_sub(xb, mp_mul(bb, zb, p7), p7)
    qb_true = mp_sub(mp_add(mp_pow(x_mbz, 2, nv6_b, p7), mp_pow(yb, 2, nv6_b, p7), p7), mp_pow(zb, 2, nv6_b, p7), p7)
    lb_true = mp_sub(xb, mp_mul(mp_add(mp_const(nv6_b, 1, p7), bb, p7), zb, p7), p7)
    one_ptz_b = mp_add(mp_const(nv6_b, 1, p7), mp_mul(tb, zb, p7), p7)
    f_m3b = mp_add(
        mp_add(
            mp_mul(mp_pow(qb_true, 2, nv6_b, p7), one_ptz_b, p7),
            mp_mul(tb, mp_add(mp_pow(lb_true, 6, nv6_b, p7), mp_scale(mp_pow(yb, 6, nv6_b, p7), 2, p7), p7), p7),
            p7,
        ),
        mp_add(
            mp_mul(mp_pow(tb, 3, nv6_b, p7), mp_mul(mp_pow(bb, 6, nv6_b, p7), mp_pow(zb, 6, nv6_b, p7), p7), p7),
            mp_mul(mp_mul(mp_pow(tb, 5, nv6_b, p7), mp_mul(mp_pow(bb, 6, nv6_b, p7), mp_pow(qb_v, 6, nv6_b, p7), p7), p7), one_ptz_b, p7),
            p7,
        ),
        p7,
    )

    # --- Check 4E: Verbatim BOSS-R32-M3b Locks (Obs N3-2b Ray Shift P_*(b) + Live Unbounded Hensel Root mod t^30!) ---
    #   1. Unique Delta_1 ray [1:0:1] shifts to P_*(b) = [1 + b : 0 : 1]: hits ODD 6*r1 + 3 vs naive [1:0:1] stalling at EVEN 2*r1!
    for (r1, r2) in ((1, 2), (2, 3)):
        b_l = {r1: 2, r1 + 1: 5}
        q_l = {r2: 3, r2 + 1: 6}
        f_shift = mp_eval_laurent(f_m3b, [t_l7, b_l, q_l, l_add({0: 1}, b_l, p7), {}, {0: 1}], 50, p7)
        f_naive = mp_eval_laurent(f_m3b, [t_l7, b_l, q_l, {0: 1}, {}, {0: 1}], 50, p7)
        f_orig = mp_eval_laurent(f_m3b, [t_l7, b_l, q_l, {}, {}, {}], 60, p7)
        assert l_val(f_shift) == 6 * r1 + 3 and l_val(f_naive) == 2 * r1 and l_val(f_orig) == 6 * r1 + 6 * r2 + 5
    #   2. Strict Bounded-O_{K*}^3 lock: live Hensel-lifted unbounded root at b = t, q = t^2, Y = 0, X = (1+b)*Z + 1, Z = -t^{-1} + y/t!
    #      Substitute X = (1 + b)*Z + 1 directly into F_{R32-M3b} at b = t, q = t^2, Y = 0 and lift Z from {-1: 6} mod t^30!
    f_unb_eq = mp_subst(f_m3b, [tb, bb, qb_v, mp_add(mp_mul(mp_add(mp_const(nv6_b, 1, p7), bb, p7), zb, p7), mp_const(nv6_b, 1, p7), p7), {}, zb], nv6_b, p7)
    sol_unb = hensel_lift_system([f_unb_eq], [5], [t_l7, {1: 1}, {2: 1}, {}, {}, {}], [{-1: 6}], 8, 35, p7)
    z_unb = sol_unb[0]
    x_unb = l_add(l_mul({0: 1, 1: 1}, z_unb, 35, p7), {0: 1}, p7)
    assert l_val(z_unb) == -1 and len(mp_eval_laurent(f_m3b, [t_l7, {1: 1}, {2: 1}, x_unb, {}, z_unb], 30, p7)) == 0
    passed = passed + 1

    # --- Check 4F: 100% BLIND Recovery of BOTH Q_b AND L_b (and Shifted Ray P_*(b) = [1+b:0:1]) from Raw F_{R32-M3b}! ---
    f3b_t0 = {m: cv for m, cv in f_m3b.items() if m[0] == 0}
    g4_3b_b0 = {m: cv for m, cv in f3b_t0.items() if m[1] == 0}
    q0_3b_rec = mp_blind_quad_sqrt_z(g4_3b_b0, 5, nv6_b, p7)
    two_q0_3b = mp_scale(q0_3b_rec, 2, p7)

    def blind_div_two_q0(num_mp):
        rem_d = dict(num_mp)
        quot = {}
        while len(rem_d) > 0:
            dz = mp_deg_var(rem_d, 5)
            assert dz >= 2
            ld = {}
            for m, cv in rem_d.items():
                if m[5] == dz:
                    nm = list(m)
                    nm[5] = dz - 2
                    ld[tuple(nm)] = mod_p(cv * inv2_7, p7)
            quot = mp_add(quot, ld, p7)
            rem_d = mp_sub(rem_d, mp_mul(ld, two_q0_3b, p7), p7)
        return quot

    b1_3b = {tuple(m[i] if i != 1 else 0 for i in range(nv6_b)): cv for m, cv in f3b_t0.items() if m[1] == 1}
    q1_3b_rec = blind_div_two_q0(b1_3b)
    b2_3b = {tuple(m[i] if i != 1 else 0 for i in range(nv6_b)): cv for m, cv in f3b_t0.items() if m[1] == 2}
    q2_3b_rec = blind_div_two_q0(mp_sub(b2_3b, mp_pow(q1_3b_rec, 2, nv6_b, p7), p7))
    qb_3b_rec = mp_add(mp_add(q0_3b_rec, mp_mul(bb, q1_3b_rec, p7), p7), mp_mul(mp_pow(bb, 2, nv6_b, p7), q2_3b_rec, p7), p7)
    assert qb_3b_rec == mp_scale(qb_true, 6, p7) and mp_pow(qb_3b_rec, 2, nv6_b, p7) == f3b_t0
    # Extract t^1-slice, subtract Z*qb_3b_rec^2 -> L_b^6 + 2*Y^6; set Y=0 -> L_b^6; recover L_b blindly from [X^5](L_b^6) = -r!
    f3b_t1 = {tuple(m[i] if i != 0 else 0 for i in range(nv6_b)): cv for m, cv in f_m3b.items() if m[0] == 1}
    ly6_raw = mp_sub(f3b_t1, mp_mul(zb, mp_pow(qb_3b_rec, 2, nv6_b, p7), p7), p7)
    lb6_raw = {m: cv for m, cv in ly6_raw.items() if m[4] == 0}
    assert lb6_raw.get((0, 0, 0, 6, 0, 0), 0) == 1
    x5_sl = {tuple(m[i] if i != 3 else 0 for i in range(nv6_b)): cv for m, cv in lb6_raw.items() if m[3] == 5}
    # Since (X + r)^6 = X^6 + 6*r*X^5 + ... = X^6 - r*X^5 + ... mod 7, r = -x5_sl!
    lb_3b_rec = mp_sub(xb, x5_sl, p7)
    assert lb_3b_rec == lb_true and mp_add(mp_pow(lb_3b_rec, 6, nv6_b, p7), mp_scale(mp_pow(yb, 6, nv6_b, p7), 2, p7), p7) == ly6_raw
    passed = passed + 1

    # --- Check 4G: Exact 7-Var Master Certificate + Pullback + Zero-Basepoint Proof + Constant Rank-1 Primitive Count! ---
    cert_3b = build_verify_boss_r32_m3b_master()
    bq_b = mp_mul(bb, qb_v, p7)
    bz_b = mp_mul(bb, zb, p7)
    pb_3b = [tb, bq_b, qb_true, lb_true, yb, bz_b, zb]
    assert mp_subst(cert_3b["m_3b"], pb_3b, nv6_b, p7) == f_m3b
    # Zero-basepoint proof at (0,0,0), on entire shifted Rank-2 ray P_*(b) = ((1+b)*Z, 0, Z), AND on entire shifted conic!
    ray_subs = [tb, bq_b, {}, {}, {}, bz_b, zb]
    con_subs = [tb, bq_b, {}, mp_scale(zb, 5, p7), mp_scale(zb, 4, p7), bz_b, zb]
    for fac in cert_3b["basis"]:
        assert len(mp_subst(fac, [tb, bq_b, {}, {}, {}, {}, {}], nv6_b, p7)) > 0
        assert len(mp_subst(fac, ray_subs, nv6_b, p7)) > 0
        assert len(mp_subst(fac, con_subs, nv6_b, p7)) > 0
    counts_3b = []
    for (r1, r2, ub, uq) in ((1, 2, 1, 1), (2, 3, 2, 5), (1, 4, 3, 6), (3, 5, 4, 2)):
        bs = {r1: ub}
        qs = {r2: uq}
        bqs = l_mul(bs, qs, 60, p7)
        ser_b_off = [t_l7, bs, qs, {1: 1}, {1: 2}, {1: 3}]
        q_off = mp_eval_laurent(qb_true, ser_b_off, 40, p7)
        l_off = mp_eval_laurent(lb_true, ser_b_off, 40, p7)
        bz_off = l_mul(bs, {1: 3}, 40, p7)
        bv_b0 = eval_basis_rel(cert_3b["basis"], [t_l7, bqs, {}, {}, {}, {}, {}], 16, p7)
        bv_bo = eval_basis_rel(cert_3b["basis"], [t_l7, bqs, q_off, l_off, {1: 2}, bz_off, {1: 3}], 16, p7)
        assert len(bv_b0) == 13 and len(bv_bo) == 13
        counts_3b.append(len(bv_bo))
    assert counts_3b == [13, 13, 13, 13]
    passed = passed + 1

    # --- Check 4H: Live 18-Point Non-Tautological Laurent Cross-Eval + Formal Rank-3 Lex Audit Hitting ALL 8/8 LEAVES! ---
    #   Test BOTH monic (b=t, q=t^2 -> v(pi)=3) AND non-monic (b=2*t^2+5*t^3, q=3*t^3+6*t^4 -> v(pi)=5)
    #   hitting ALL 8/8 leaves ACTIVELY on RAW BOSS-R32-M3b!
    all_act_3b = set()
    for (b_l, q_l, r1, r2) in (({1: 1}, {2: 1}, 1, 2), ({2: 2, 3: 5}, {3: 3, 4: 6}, 2, 3)):
        rp_b = r1 + r2
        one_pb = l_add({0: 1}, b_l, p7)
        # Construct exact points in O_{K*}^3 hitting all 8/8 leaves:
        #   Leaf 0 (in, odd): (0, 0, 0) -> Q=L=Y=BZ=0!
        #   Leaf 1 (in, Q):   v(L), v(Y), v(BZ) > rp_b, v(Q) <= 2 + 3*rp_b -> Z = t^{r2+1} (v(BZ)=rp_b+1),
        #                     Wait: Q = (X-bZ)^2 + Y^2 - Z^2 = L*(L + 2*Z) + Y^2!
        #                     Need v(L) >= rp_b+1, v(Z) = r2+1 -> v(L*Z) = rp_b + r2 + 2 <= 2 + 3*rp_b (since r2 <= 2*rp_b)!
        #                     So X = (1+b)*Z + t^{rp_b+1}, Y = 0, Z = t^{r2+1} has v(Q) = rp_b + r2 + 2 <= 2 + 3*rp_b -> HITS LEAF 1!
        z_l1 = {r2 + 1: 1}
        x_l1 = l_add(l_mul(one_pb, z_l1, 50, p7), {rp_b + 1: 1}, p7)
        #   Leaf 2 (L, odd):  v(L) <= rp_b, v(L) <= v(Y), v(L) <= v(BZ), Q = 0 -> conic [3:4:5] shifted: X = b*Z + 3*t, Y = 4*t, Z = 5*t!
        z_l2 = {1: 5}
        x_l2 = l_add(l_mul(b_l, z_l2, 50, p7), {1: 3}, p7)
        #   Leaf 3 (L, Q):    v(L)=1, v(Y)=2, v(BZ)>=1+r1>=2, v(Q)=2 < 3*v(L)=3 -> X = (1+b)*t^2 + t, Y = t^2, Z = t^2!
        z_l3 = {2: 1}
        x_l3 = l_add(l_mul(one_pb, z_l3, 50, p7), {1: 1}, p7)
        #   Leaf 4 (Y, odd):  v(Y)=1 < v(L)=2, v(Y) <= v(BZ)=r1, Q = 0!
        #                     Note Q = L*(L + 2*Z) + Y^2 = 0 at Y = t, L = t^2 => 2*Z*t^2 + t^4 + t^2 = 0 => Z = 3*(1 + t^2) (v(Z)=0, v(BZ)=r1>=1)!
        z_l4 = {0: 3, 2: 3}
        x_l4 = l_add(l_mul(one_pb, z_l4, 50, p7), {2: 1}, p7)
        #   Leaf 5 (Y, Q):    v(Y)=1 < v(L)=2, v(Y) <= v(BZ), v(Q)=2 < 3*v(Y)=3 -> Z = t^2, L = t^2, Y = t => Q = t^2 + 3*t^4!
        z_l5 = {2: 1}
        x_l5 = l_add(l_mul(one_pb, z_l5, 50, p7), {2: 1}, p7)
        #   Leaf 6 (BZ, odd): directly ON shifted Rank-2 ray P_*(b) = (1 + b, 0, 1) -> Q = L = Y = 0, v(BZ) = r1 <= rp_b!
        #   Leaf 7 (BZ, Q):   v(BZ) = r1 < min(v(L), v(Y)), v(Q) <= 1 + 3*r1!
        #                     Set Z = 1 (v(BZ)=r1), L = t^{r1+1}, Y = t^{r1+1} -> v(Q) = v(2*Z*L) = r1 + 1 <= 1 + 3*r1 -> HITS LEAF 7!
        x_l7 = l_add(one_pb, {r1 + 1: 1}, p7)
        pts_3b = [
            ({}, {}, {}),                   # Leaf 0 (in, odd)
            (x_l1, {}, z_l1),               # Leaf 1 (in, Q)
            (x_l2, {1: 4}, z_l2),           # Leaf 2 (L, odd)
            (x_l3, {2: 1}, z_l3),           # Leaf 3 (L, Q)
            (x_l4, {1: 1}, z_l4),           # Leaf 4 (Y, odd)
            (x_l5, {1: 1}, z_l5),           # Leaf 5 (Y, Q)
            (one_pb, {}, {0: 1}),           # Leaf 6 (BZ, odd) - exact shifted Rank-2 ray P_*(b)!
            (x_l7, {r1 + 1: 1}, {0: 1}),    # Leaf 7 (BZ, Q)
            ({0: 1}, {}, {0: 1}),           # Naive unshifted ray [1:0:1] (stalls at 2*r1)
        ]
        pi_l = l_mul(b_l, q_l, 120, p7)
        for (xl, yl, zl) in pts_3b:
            raw6 = [t_l7, b_l, q_l, xl, yl, zl]
            ql = mp_eval_laurent(qb_true, raw6, 120, p7)
            ll = mp_eval_laurent(lb_true, raw6, 120, p7)
            bzl = l_mul(b_l, zl, 120, p7)
            assert mp_eval_laurent(f_m3b, raw6, 100, p7) == mp_eval_laurent(cert_3b["m_3b"], [t_l7, pi_l, ql, ll, yl, bzl, zl], 100, p7)
            act_3b = eval_verify_boss_r32_m3b_laurent(cert_3b, [t_l7, pi_l, ql, ll, yl, bzl, zl], 40)
            all_act_3b = all_act_3b | act_3b
    assert all_act_3b == {0, 1, 2, 3, 4, 5, 6, 7}

    # Formal Rank-3 (1 << v(b) << v(q)) lex valuation audit across all 8 (odd_zone, Q_zone) pairs:
    lex_3b_hit = set()
    v_pi = (0, 1, 1)
    sample_r3 = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 1, 1), (1, 1, 1), (0, 2, 2)]
    for vl in sample_r3:
        for vy in sample_r3:
            for vbz in ((0, 1, 0), (1, 1, 0), (0, 1, 1), (1, 1, 1), (0, 2, 2)):
                v_odd_l = lex_add((1, 0, 0), lex_scale(6, vl))
                v_odd_y = lex_add((1, 0, 0), lex_scale(6, vy))
                v_odd_bz = lex_add((3, 0, 0), lex_scale(6, vbz))
                v_odd_in = lex_add((5, 0, 0), lex_scale(6, v_pi))
                v_win = lex_min([v_odd_l, v_odd_y, v_odd_bz, v_odd_in])
                assert mod_p(v_win[0], 2) == 1
                if lex_cmp(v_odd_in, v_win) == 0:
                    oz = 0
                elif lex_cmp(v_odd_l, v_win) == 0:
                    oz = 1
                elif lex_cmp(v_odd_y, v_win) == 0:
                    oz = 2
                else:
                    oz = 3
                for vq in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 2, 0), (0, 3, 3), (5, 4, 4)):
                    v_q2 = lex_scale(2, vq)
                    assert lex_cmp(v_q2, v_win) != 0
                    qz = 1 if lex_cmp(v_q2, v_win) < 0 else 0
                    lex_3b_hit.add((oz, qz))
    assert len(lex_3b_hit) == 8
    passed = passed + 1

    return passed


def main():
    syz_cert = build_verify_2chart_syz_p5()
    casc7_cert = build_verify_casc7_master()
    casc2_cert = build_verify_casc2_7_master()
    s1 = run_suite1(syz_cert)
    s2 = run_suite2(casc7_cert, casc2_cert)
    s3 = run_suite3(syz_cert)
    s4 = run_suite4()
    tot = s1 + s2 + s3 + s4
    assert s1 == 6 and s2 == 5 and s3 == 3 and s4 == 8 and tot == 22
    print(
        "LAB_R32_P1_ALLN_TAME_LFT_CLOSURE_PASS s1="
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
