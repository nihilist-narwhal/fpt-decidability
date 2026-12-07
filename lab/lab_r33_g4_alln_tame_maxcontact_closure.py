"""
Round 33 Grand Track G4 (g4-alln-tame):
Zero-Basepoint R_gamma^{alg} Closures for Wall T-2 (F_{T2,7}) & Wall T-1 (F_{T1,7}),
Tame Hironaka Maximal Contact (d < p) & Exact Obs MC-DegRaise (d = p and curved
nonlinear deg(psi) >= 2 [Open]), Diagonal/Linear-Contact All-n Compiler (n=1..5)
with Constructive Psi_box^{div(m)} Bounds, and Verbatim Raw-Coordinate
Formal-Rank-3 Knockouts of BOSS-R33-G4a & BOSS-R33-G4b.

Standalone, zero-import, zero-float, zero-/,//,%,** exact symbolic verifier.
Run:
    python3 -u -W error lab/lab_r33_g4_alln_tame_maxcontact_closure.py
"""


# ==============================================================================
# PART 0: STANDALONE EXACT INTEGER, FINITE-FIELD, LAURENT, POLYNOMIAL,
#         HASSE-SCHMIDT, HENSEL, SYLVESTER-BEZOUT, AND FACTORED frf ENGINE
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


def mp_det_cofactor(mat, nvars, p):
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mp_sub(mp_mul(mat[0][0], mat[1][1], p), mp_mul(mat[0][1], mat[1][0], p), p)
    res = {}
    for c in range(n):
        if len(mat[0][c]) == 0:
            continue
        sub = [[mat[r][cc] for cc in range(n) if cc != c] for r in range(1, n)]
        cof = mp_det_cofactor(sub, nvars, p)
        term = mp_mul(mat[0][c], cof, p)
        if (c & 1) == 0:
            res = mp_add(res, term, p)
        else:
            res = mp_sub(res, term, p)
    return res


def mp_sylvester_bezout(f_poly, g_poly, var_z, nvars, p):
    df = mp_deg_var(f_poly, var_z)
    dg = mp_deg_var(g_poly, var_z)
    assert df >= 1 and dg >= 1
    f_coeffs = [{} for _ in range(df + 1)]
    for mon, cf in f_poly.items():
        ez = mon[var_z]
        nm = list(mon)
        nm[var_z] = 0
        f_coeffs[ez] = mp_add(f_coeffs[ez], {tuple(nm): cf}, p)
    g_coeffs = [{} for _ in range(dg + 1)]
    for mon, cf in g_poly.items():
        ez = mon[var_z]
        nm = list(mon)
        nm[var_z] = 0
        g_coeffs[ez] = mp_add(g_coeffs[ez], {tuple(nm): cf}, p)
    m_sz = df + dg
    mat = [[{} for _ in range(m_sz)] for _ in range(m_sz)]
    for i in range(dg):
        for j in range(df + 1):
            col = i + (df - j)
            mat[col][i] = f_coeffs[j]
    for i in range(df):
        for j in range(dg + 1):
            col = i + (dg - j)
            mat[col][dg + i] = g_coeffs[j]
    res = mp_det_cofactor(mat, nvars, p)
    z_v = mp_var(nvars, var_z)
    z_pows = [mp_const(nvars, 1, p)]
    for _ in range(m_sz):
        z_pows.append(mp_mul(z_pows[-1], z_v, p))
    m_poly = {}
    c_poly = {}
    for col in range(m_sz):
        sub = [[mat[r][cc] for cc in range(m_sz) if cc != col] for r in range(m_sz - 1)]
        cof = mp_det_cofactor(sub, nvars, p)
        if ((m_sz - 1 + col) & 1) == 1:
            cof = mp_scale(cof, p - 1, p)
        if col < dg:
            m_poly = mp_add(m_poly, mp_mul(cof, z_pows[dg - 1 - col], p), p)
        else:
            c_poly = mp_add(c_poly, mp_mul(cof, z_pows[m_sz - 1 - col], p), p)
    assert mp_add(mp_mul(f_poly, m_poly, p), mp_mul(g_poly, c_poly, p), p) == res
    return res, m_poly, c_poly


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
    if all(len(s) <= 1 for s in ser_list):
        u_const = [next(iter(s.values())) if len(s) == 1 else 0 for s in ser_list]
        used_e = [set() for _ in range(nvars)]
        for (_, mon, _) in mon_vals:
            for i in range(nvars):
                if mon[i] > 0:
                    used_e[i].add(mon[i])
        cpow = []
        for i in range(nvars):
            d_i = {}
            c0 = u_const[i]
            for ei in used_e[i]:
                res_p = 1
                b_p = c0
                k_e = ei
                while k_e > 0:
                    if (k_e & 1) == 1:
                        res_p = mod_p(res_p * b_p, p)
                    k_e = k_e >> 1
                    if k_e > 0:
                        b_p = mod_p(b_p * b_p, p)
                d_i[ei] = res_p
            cpow.append(d_i)
        by_vm = {}
        for (vm, mon, c) in mon_vals:
            val_c = c
            for i in range(nvars):
                if mon[i] > 0:
                    val_c = mod_p(val_c * cpow[i][mon[i]], p)
            by_vm[vm] = mod_p(by_vm.get(vm, 0) + val_c, p)
        nz = sorted([k for k, v in by_vm.items() if v != 0])
        if len(nz) == 0:
            return (1000000000, {})
        v0 = nz[0]
        return (v0, {k - v0: by_vm[k] for k in nz if k - v0 < rel_prec})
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
        is_unit_mon = [len(u_s[i]) == 1 and 0 in u_s[i] for i in range(nvars)]
        pows = []
        unit_pows = []
        for i in range(nvars):
            d_i = {}
            up_i = {}
            for ei in used_e[i]:
                pw = l_pow_nonneg(u_s[i], ei, work_p, p)
                d_i[ei] = pw
                if is_unit_mon[i] and len(pw) > 0:
                    up_i[ei] = pw[0]
            pows.append(d_i)
            unit_pows.append(up_i)
        acc = {}
        for (dv, mon, c) in active_m:
            rem_p = work_p - dv
            coeff = c
            term = None
            for i in range(nvars):
                ei = mon[i]
                if ei > 0:
                    if is_unit_mon[i]:
                        coeff = mod_p(coeff * unit_pows[i][ei], p)
                    else:
                        pw_i = pows[i][ei]
                        if term is None:
                            term = pw_i
                        else:
                            term = l_mul(term, pw_i, rem_p, p)
                            if len(term) == 0:
                                break
            if term is None:
                acc[dv] = mod_p(acc.get(dv, 0) + coeff, p)
            elif len(term) > 0:
                for e_t, cv in term.items():
                    ed = e_t + dv
                    if ed < work_p:
                        acc[ed] = mod_p(acc.get(ed, 0) + cv * coeff, p)
        acc = l_trim(acc, p)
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


def eval_frf_laurent_rel(val_frf, basis_rel, ser_list, rel_terms, p):
    m_b = len(basis_rel)
    v_den = 0
    for ii in range(m_b):
        ei = val_frf[1][ii]
        if ei > 0:
            v_den = v_den + ei * basis_rel[ii][0]
    w_p = rel_terms + 6
    v_num, u_num = mp_eval_laurent_rel(val_frf[0], ser_list, w_p, p)
    if len(u_num) == 0:
        return (1000000000, {})
    shift = v_num - v_den
    den_norm = {0: 1}
    for ii in range(m_b):
        ei = val_frf[1][ii]
        if ei > 0:
            u_bi = {e: c for e, c in basis_rel[ii][1].items() if e < w_p}
            den_norm = l_mul(den_norm, l_pow_nonneg(u_bi, ei, w_p, p), w_p, p)
    inv_dn = l_inv(den_norm, w_p, p)
    q_u = l_mul(u_num, inv_dn, rel_terms, p)
    return (shift, q_u)


def l_rel_to_abs(rel_pair, abs_prec):
    v0, u0 = rel_pair
    if len(u0) == 0 or v0 >= abs_prec:
        return {}
    return {e + v0: c for e, c in u0.items() if e + v0 < abs_prec}


def l_rel_mul(a, b, rel_terms, p):
    if len(a[1]) == 0 or len(b[1]) == 0:
        return (1000000000, {})
    prod = l_mul(a[1], b[1], rel_terms, p)
    if len(prod) == 0:
        return (1000000000, {})
    d0 = l_val(prod)
    return (a[0] + b[0] + d0, {e - d0: c for e, c in prod.items() if e - d0 < rel_terms})


def l_rel_add(a, b, rel_terms, p):
    if len(a[1]) == 0:
        return b
    if len(b[1]) == 0:
        return a
    vmin = a[0] if a[0] <= b[0] else b[0]
    sa = {e + (a[0] - vmin): c for e, c in a[1].items() if e + (a[0] - vmin) < rel_terms}
    sb = {e + (b[0] - vmin): c for e, c in b[1].items() if e + (b[0] - vmin) < rel_terms}
    s = l_add(sa, sb, p)
    if len(s) == 0:
        return (1000000000, {})
    d0 = l_val(s)
    return (vmin + d0, {e - d0: c for e, c in s.items() if e - d0 < rel_terms})


def l_rel_sub(a, b, rel_terms, p):
    return l_rel_add(a, (b[0], {e: mod_p(-c, p) for e, c in b[1].items()}), rel_terms, p)


def l_rel_pow_nonneg(a, n, rel_terms, p):
    if n == 0:
        return (0, {0: 1})
    if len(a[1]) == 0:
        return (1000000000, {})
    pw = l_pow_nonneg(a[1], n, rel_terms, p)
    if len(pw) == 0:
        return (1000000000, {})
    d0 = l_val(pw)
    return (n * a[0] + d0, {e - d0: c for e, c in pw.items() if e - d0 < rel_terms})


def c4_switch_frf(num_mp, den_mp, vt_mp, m_basis, d_idx, p):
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


def hm_diff_t(sw, pow_keep, a_diff, basis, nv, m_b, p):
    """Returns Q such that sw['Hm']^pow_keep * (1 - sw['Hm']^a_diff) == t * Q (requires pow_keep >= 1, a_diff >= 1)."""
    assert pow_keep >= 1 and a_diff >= 1
    acc = frf_from_mp({}, m_b)
    for j in range(a_diff):
        acc = frf_add(acc, frf_pow(sw["Hm"], j, nv, m_b, p), basis, nv, p)
    pref = frf_mul(frf_mul(sw["B"][1], sw["B"][p - 1], p), frf_pow(sw["Hm"], pow_keep - 1, nv, m_b, p), p)
    return frf_mul(pref, acc, p)


def hp_diff_t(sw, pow_keep, a_diff, basis, nv, m_b, p):
    """Returns Q such that sw['Hp']^pow_keep * (1 - sw['Hp']^a_diff) == t * Q (requires pow_keep >= 1, a_diff >= 1)."""
    assert pow_keep >= 1 and a_diff >= 1
    acc = frf_from_mp({}, m_b)
    for j in range(a_diff):
        acc = frf_add(acc, frf_pow(sw["Hp"], j, nv, m_b, p), basis, nv, p)
    pref = frf_mul(frf_mul(sw["B"][1], sw["B"][p - 1], p), frf_pow(sw["Hp"], pow_keep - 1, nv, m_b, p), p)
    return frf_mul(pref, acc, p)


# ==============================================================================
# PART 1: REUSABLE ZERO-BASEPOINT MASTER CERTIFICATES
# ==============================================================================


def build_c7_tail_yb_z(yb_mp, z_mp, bq_mp, t_mp, basis, slots, nv):
    """
    Reusable char-7 Lemma B2-1a 2-chart + threshold block for t^3*(Yb^6 + 2*Z^6) + t^5*bq^6.
    Stores 6 zero-basepoint denoms in `slots`: [s_Y, s_Z, s_ZY, s_kZY, s_YZ, s_kYZ].
    """
    p7 = 7
    m_b = len(basis)
    s_y, s_z, s_zy, s_kzy, s_yz, s_kyz = slots
    sw_y = c4_switch_frf(yb_mp, bq_mp, t_mp, m_b, s_y, p7)
    sw_z = c4_switch_frf(z_mp, bq_mp, t_mp, m_b, s_z, p7)
    sw_zy = c4_switch_tshift_frf(mp_mul(z_mp, mp_pow(yb_mp, 6, nv, p7), p7), sw_y["D"], t_mp, m_b, s_zy, p7)
    k_zy_mp = mp_add(mp_pow(sw_zy["D"], 6, nv, p7), mp_scale(mp_pow(sw_zy["B"][1][0], 6, nv, p7), 2, p7), p7)
    sw_yz = c4_switch_tshift_frf(mp_mul(yb_mp, mp_pow(z_mp, 6, nv, p7), p7), sw_z["D"], t_mp, m_b, s_yz, p7)
    k_yz_mp = mp_add(mp_pow(sw_yz["B"][1][0], 6, nv, p7), mp_scale(mp_pow(sw_yz["D"], 6, nv, p7), 2, p7), p7)
    basis[s_y] = sw_y["D"]
    basis[s_z] = sw_z["D"]
    basis[s_zy] = sw_zy["D"]
    basis[s_kzy] = k_zy_mp
    basis[s_yz] = sw_yz["D"]
    basis[s_kyz] = k_yz_mp

    k_zy_inv = (mp_pow(sw_zy["D"], 6, nv, p7), tuple(1 if i == s_kzy else 0 for i in range(m_b)))
    k_yz_inv = (mp_pow(sw_yz["D"], 6, nv, p7), tuple(1 if i == s_kyz else 0 for i in range(m_b)))
    one_f = frf_from_mp(mp_const(nv, 1, p7), m_b)
    t6_f = frf_from_mp(mp_pow(t_mp, 6, nv, p7), m_b)
    t12_f = frf_from_mp(mp_pow(t_mp, 12, nv, p7), m_b)

    w_tin = frf_mul(frf_pow(sw_y["Hp"], 7, nv, m_b, p7), frf_pow(sw_z["Hp"], 7, nv, m_b, p7), p7)
    v_y = frf_mul(frf_pow(sw_y["Hm"], 7, nv, m_b, p7), frf_pow(sw_zy["Hp"], 7, nv, m_b, p7), p7)
    v_z = frf_mul(frf_pow(sw_z["Hm"], 7, nv, m_b, p7), frf_pow(sw_yz["Hp"], 7, nv, m_b, p7), p7)
    w_tz = frf_mul(frf_sub(one_f, v_y, basis, nv, p7), v_z, p7)

    m_yz = frf_mul(sw_y["Hm"], frf_mul(sw_z["Hp"], frf_mul(frf_pow(sw_z["Hm"], 6, nv, m_b, p7), sw_yz["Hp"], p7), p7), p7)
    m_zy = frf_mul(sw_z["Hm"], frf_mul(sw_y["Hp"], frf_mul(frf_pow(sw_y["Hm"], 6, nv, m_b, p7), sw_zy["Hp"], p7), p7), p7)
    m_2c = frf_mul(frf_pow(sw_y["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(sw_z["Hm"], 7, nv, m_b, p7), frf_mul(sw_zy["Hp"], sw_yz["Hp"], p7), p7), p7)
    assert frf_eq(frf_mul(sw_y["Hp"], sw_yz["Hm"], p7), frf_mul(t6_f, m_yz, p7), basis, nv, p7)
    assert frf_eq(frf_mul(sw_z["Hp"], sw_zy["Hm"], p7), frf_mul(t6_f, m_zy, p7), basis, nv, p7)
    assert frf_eq(frf_mul(sw_zy["Hm"], sw_yz["Hm"], p7), frf_mul(t12_f, m_2c, p7), basis, nv, p7)

    e_t1 = frf_mul(frf_pow(sw_y["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(sw_z["Hp"], 7, nv, m_b, p7), frf_pow(sw_zy["Hm"], 7, nv, m_b, p7), p7), p7)
    e_t2 = frf_mul(frf_pow(sw_z["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(sw_y["Hp"], 7, nv, m_b, p7), frf_pow(sw_yz["Hm"], 7, nv, m_b, p7), p7), p7)
    e_t3 = frf_mul(frf_pow(sw_y["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(sw_z["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(sw_zy["Hm"], 7, nv, m_b, p7), frf_pow(sw_yz["Hm"], 7, nv, m_b, p7), p7), p7), p7)
    e_cyc_raw = frf_add(frf_add(e_t1, e_t2, basis, nv, p7), e_t3, basis, nv, p7)
    assert frf_eq(frf_add(frf_add(v_y, w_tz, basis, nv, p7), w_tin, basis, nv, p7), frf_sub(one_f, e_cyc_raw, basis, nv, p7), basis, nv, p7)
    # Note: e_t1 == t^42 * (sw_y["Hm"]*m_zy)^7, e_t2 == t^42 * (sw_z["Hm"]*m_yz)^7, e_t3 == t^84 * (sw_y["Hm"]*sw_z["Hm"]*m_2c)^7 by F_7 Frobenius!
    q_e1_base = frf_mul(sw_y["Hm"], m_zy, p7)
    q_e2_base = frf_mul(sw_z["Hm"], m_yz, p7)
    q_e3_base = frf_mul(frf_mul(sw_y["Hm"], sw_z["Hm"], p7), m_2c, p7)

    yb_f = frf_from_mp(yb_mp, m_b)
    z_f = frf_from_mp(z_mp, m_b)
    bq_f = frf_from_mp(bq_mp, m_b)
    assert len(frf_sub(frf_mul(z_f, frf_mul(sw_y["Hm"], sw_zy["Hp"], p7), p7), frf_mul(yb_f, sw_zy["B"][1], p7), basis, nv, p7)[0]) == 0
    assert len(frf_sub(frf_mul(yb_f, frf_mul(sw_z["Hm"], sw_yz["Hp"], p7), p7), frf_mul(z_f, sw_yz["B"][1], p7), basis, nv, p7)[0]) == 0
    assert frf_eq(frf_mul(k_zy_inv, frf_add(one_f, frf_scale(frf_pow(sw_zy["B"][1], 6, nv, m_b, p7), 2, p7), basis, nv, p7), p7), one_f, basis, nv, p7)
    assert frf_eq(frf_mul(k_yz_inv, frf_add(frf_pow(sw_yz["B"][1], 6, nv, m_b, p7), frf_from_mp(mp_const(nv, 2, p7), m_b), basis, nv, p7), p7), one_f, basis, nv, p7)
    return {
        "sw_y": sw_y,
        "sw_z": sw_z,
        "sw_zy": sw_zy,
        "sw_yz": sw_yz,
        "k_zy_inv": k_zy_inv,
        "k_yz_inv": k_yz_inv,
        "w_ty": v_y,
        "w_tz": w_tz,
        "w_tin": w_tin,
        "e_cyc_raw": e_cyc_raw,
        "cyc_bases": [(42, q_e1_base), (42, q_e2_base), (84, q_e3_base)],
        "yb_f": yb_f,
        "z_f": z_f,
        "bq_f": bq_f,
        "k_zy_unit": frf_add(one_f, frf_scale(frf_pow(sw_zy["B"][1], 6, nv, m_b, p7), 2, p7), basis, nv, p7),
        "k_yz_unit": frf_add(frf_pow(sw_yz["B"][1], 6, nv, m_b, p7), frf_from_mp(mp_const(nv, 2, p7), m_b), basis, nv, p7),
    }


def verify_leaf_with_k(wk, nk_tilde, k_unit, ek_tilde, f_f, sup_f, t_f, basis, nv, p7):
    lhs = frf_mul(nk_tilde, f_f, p7)
    wk_u = wk if k_unit is None else frf_mul(wk, k_unit, p7)
    rhs = frf_mul(sup_f, frf_add(wk_u, frf_mul(t_f, ek_tilde, p7), basis, nv, p7), p7)
    assert frf_eq(lhs, rhs, basis, nv, p7)


def build_verify_ft2_7_master():
    """
    Exact 5-var (0:t, 1:c, 2:X, 3:Y, 4:Z) Global-(K*)^3 & Bounded-O_{K*}^3
    zero-basepoint frf_eq master for R32 Wall T-2 Whitney Umbrella:
      F_{T2, 7}(X, Y, Z) = (X^2 - Y^2*Z)^2 + t^3*(Y^6 + 2*Z^6) + t^5*c^6  (p = 7, d = 6 < 7).
    9 zero-basepoint denoms, 6 active leaves, 0 empty leaves.
    """
    p7 = 7
    nv = 5
    tv, cv, xv, yv, zv = [mp_var(nv, i) for i in range(nv)]
    q_wb = mp_sub(mp_pow(xv, 2, nv, p7), mp_mul(mp_pow(yv, 2, nv, p7), zv, p7), p7)
    sup_mp = mp_mul(mp_pow(tv, 5, nv, p7), mp_pow(cv, 6, nv, p7), p7)
    f_t2 = mp_add(
        mp_add(
            mp_pow(q_wb, 2, nv, p7),
            mp_mul(mp_pow(tv, 3, nv, p7), mp_add(mp_pow(yv, 6, nv, p7), mp_scale(mp_pow(zv, 6, nv, p7), 2, p7), p7), p7),
            p7,
        ),
        sup_mp,
        p7,
    )
    m_b = 9
    basis = [mp_const(nv, 1, p7)] * m_b
    tb = build_c7_tail_yb_z(yv, zv, cv, tv, basis, [0, 1, 2, 3, 4, 5], nv)
    t2c3 = mp_mul(mp_pow(tv, 2, nv, p7), mp_pow(cv, 3, nv, p7), p7)
    ty3_p_t2c3 = mp_add(mp_mul(tv, mp_pow(yv, 3, nv, p7), p7), t2c3, p7)
    tz3_p_t2c3 = mp_add(mp_mul(tv, mp_pow(zv, 3, nv, p7), p7), t2c3, p7)
    sw_qy = c4_switch_frf(q_wb, ty3_p_t2c3, tv, m_b, 6, p7)
    sw_qz = c4_switch_frf(q_wb, tz3_p_t2c3, tv, m_b, 7, p7)
    sw_qin = c4_switch_frf(q_wb, t2c3, tv, m_b, 8, p7)
    basis[6] = sw_qy["D"]
    basis[7] = sw_qz["D"]
    basis[8] = sw_qin["D"]

    one_f = frf_from_mp(mp_const(nv, 1, p7), m_b)
    t_f = frf_from_mp(tv, m_b)
    t2_f = frf_from_mp(mp_pow(tv, 2, nv, p7), m_b)
    t3_f = frf_from_mp(mp_pow(tv, 3, nv, p7), m_b)
    t4_f = frf_from_mp(mp_pow(tv, 4, nv, p7), m_b)
    t5c6_f = frf_from_mp(sup_mp, m_b)
    f_f = frf_from_mp(f_t2, m_b)

    for sw_ch in (sw_qy, sw_qz, sw_qin):
        assert frf_eq(frf_add(frf_pow(sw_ch["Hm"], 7, nv, m_b, p7), frf_pow(sw_ch["Hp"], 7, nv, m_b, p7), basis, nv, p7), one_f, basis, nv, p7)

    c_over_y = tb["sw_y"]["B"][6]
    c_over_z = tb["sw_z"]["B"][6]
    u_cy = frf_add(frf_pow(tb["sw_y"]["Hm"], 3, nv, m_b, p7), frf_mul(t_f, frf_pow(c_over_y, 3, nv, m_b, p7), p7), basis, nv, p7)
    u_cz = frf_add(frf_pow(tb["sw_z"]["Hm"], 3, nv, m_b, p7), frf_mul(t_f, frf_pow(c_over_z, 3, nv, m_b, p7), p7), basis, nv, p7)
    u_cy2 = frf_pow(u_cy, 2, nv, m_b, p7)
    u_cz2 = frf_pow(u_cz, 2, nv, m_b, p7)
    hy_m3 = frf_pow(tb["sw_y"]["Hm"], 3, nv, m_b, p7)
    hz_m3 = frf_pow(tb["sw_z"]["Hm"], 3, nv, m_b, p7)
    u_cy2_m1_t = frf_add(frf_scale(frf_mul(hy_m3, frf_pow(c_over_y, 3, nv, m_b, p7), p7), 2, p7), frf_mul(t_f, frf_pow(c_over_y, 6, nv, m_b, p7), p7), basis, nv, p7)
    u_cz2_m1_t = frf_add(frf_scale(frf_mul(hz_m3, frf_pow(c_over_z, 3, nv, m_b, p7), p7), 2, p7), frf_mul(t_f, frf_pow(c_over_z, 6, nv, m_b, p7), p7), basis, nv, p7)

    leaves = []
    # 0: (tY, Q-)
    w0 = frf_mul(tb["w_ty"], frf_pow(sw_qy["Hm"], 7, nv, m_b, p7), p7)
    n0 = frf_mul(w0, frf_mul(t3_f, frf_mul(frf_pow(c_over_y, 6, nv, m_b, p7), frf_pow(sw_qy["B"][6], 2, nv, m_b, p7), p7), p7), p7)
    d_y_6_q = hm_diff_t(tb["sw_y"], 7, 6, basis, nv, m_b, p7)
    d_qy_2_q = hm_diff_t(sw_qy, 7, 2, basis, nv, m_b, p7)
    hy_m6 = frf_pow(tb["sw_y"]["Hm"], 6, nv, m_b, p7)
    hqy_m7 = frf_pow(sw_qy["Hm"], 7, nv, m_b, p7)
    hzy_p7 = frf_pow(tb["sw_zy"]["Hp"], 7, nv, m_b, p7)
    diff_y_qy = frf_add(
        frf_mul(d_y_6_q, frf_mul(hzy_p7, hqy_m7, p7), p7),
        frf_mul(frf_mul(frf_pow(tb["sw_y"]["Hm"], 13, nv, m_b, p7), hzy_p7, p7), d_qy_2_q, p7),
        basis,
        nv,
        p7,
    )
    e0_q = frf_sub(frf_mul(w0, frf_mul(u_cy2_m1_t, frf_pow(sw_qy["Hm"], 2, nv, m_b, p7), p7), p7), diff_y_qy, basis, nv, p7)
    e0_tail = frf_mul(
        frf_mul(frf_pow(tb["sw_y"]["Hm"], 7, nv, m_b, p7), frf_mul(hqy_m7, frf_pow(sw_qy["B"][6], 2, nv, m_b, p7), p7), p7),
        frf_add(
            frf_add(frf_mul(hy_m6, hzy_p7, p7), frf_scale(frf_mul(tb["sw_zy"]["Hp"], frf_pow(tb["sw_zy"]["B"][1], 6, nv, m_b, p7), p7), 2, p7), basis, nv, p7),
            frf_mul(hzy_p7, frf_mul(t2_f, frf_pow(c_over_y, 6, nv, m_b, p7), p7), p7),
            basis,
            nv,
            p7,
        ),
        p7,
    )
    e0 = frf_add(e0_q, e0_tail, basis, nv, p7)
    verify_leaf_with_k(w0, n0, None, e0, f_f, t5c6_f, t_f, basis, nv, p7)
    leaves.append((w0, None, n0, e0))

    # 1: (tY, Q+) with factored k_zy_inv!
    w1 = frf_mul(tb["w_ty"], frf_pow(sw_qy["Hp"], 7, nv, m_b, p7), p7)
    n1_t = frf_mul(w1, frf_mul(t2_f, frf_pow(c_over_y, 6, nv, m_b, p7), p7), p7)
    hqy_p7 = frf_pow(sw_qy["Hp"], 7, nv, m_b, p7)
    hqy_p5 = frf_pow(sw_qy["Hp"], 5, nv, m_b, p7)
    e1_adj_t = frf_mul(
        hqy_p7,
        frf_sub(
            frf_scale(frf_mul(frf_pow(tb["sw_y"]["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(tb["sw_zy"]["B"][1], 6, nv, m_b, p7), hp_diff_t(tb["sw_zy"], 1, 6, basis, nv, m_b, p7), p7), p7), 2, p7),
            frf_mul(d_y_6_q, hzy_p7, p7),
            basis,
            nv,
            p7,
        ),
        p7,
    )
    e1_rem_t = frf_add(
        frf_mul(frf_mul(tb["w_ty"], hqy_p5, p7), frf_mul(u_cy2, frf_pow(sw_qy["B"][1], 2, nv, m_b, p7), p7), p7),
        frf_mul(w1, frf_mul(t_f, frf_pow(c_over_y, 6, nv, m_b, p7), p7), p7),
        basis,
        nv,
        p7,
    )
    e1_t = frf_add(e1_rem_t, e1_adj_t, basis, nv, p7)
    verify_leaf_with_k(w1, n1_t, tb["k_zy_unit"], e1_t, f_f, t5c6_f, t_f, basis, nv, p7)
    leaves.append((w1, tb["k_zy_inv"], n1_t, e1_t))

    # 2: (tZ, Q-)
    w2 = frf_mul(tb["w_tz"], frf_pow(sw_qz["Hm"], 7, nv, m_b, p7), p7)
    n2 = frf_mul(w2, frf_mul(t3_f, frf_mul(frf_pow(c_over_z, 6, nv, m_b, p7), frf_pow(sw_qz["B"][6], 2, nv, m_b, p7), p7), p7), p7)
    d_z_6_q = hm_diff_t(tb["sw_z"], 7, 6, basis, nv, m_b, p7)
    d_qz_2_q = hm_diff_t(sw_qz, 7, 2, basis, nv, m_b, p7)
    omvy = frf_sub(one_f, tb["w_ty"], basis, nv, p7)
    hz_m6 = frf_pow(tb["sw_z"]["Hm"], 6, nv, m_b, p7)
    hqz_m7 = frf_pow(sw_qz["Hm"], 7, nv, m_b, p7)
    hyz_p7 = frf_pow(tb["sw_yz"]["Hp"], 7, nv, m_b, p7)
    diff_z_qz = frf_mul(
        omvy,
        frf_add(
            frf_mul(d_z_6_q, frf_mul(hyz_p7, hqz_m7, p7), p7),
            frf_mul(frf_mul(frf_pow(tb["sw_z"]["Hm"], 13, nv, m_b, p7), hyz_p7, p7), d_qz_2_q, p7),
            basis,
            nv,
            p7,
        ),
        p7,
    )
    e2_q = frf_sub(frf_mul(w2, frf_mul(u_cz2_m1_t, frf_pow(sw_qz["Hm"], 2, nv, m_b, p7), p7), p7), diff_z_qz, basis, nv, p7)
    e2_tail = frf_mul(
        omvy,
        frf_mul(
            frf_mul(frf_pow(tb["sw_z"]["Hm"], 7, nv, m_b, p7), frf_mul(hqz_m7, frf_pow(sw_qz["B"][6], 2, nv, m_b, p7), p7), p7),
            frf_add(
                frf_add(frf_mul(tb["sw_yz"]["Hp"], frf_pow(tb["sw_yz"]["B"][1], 6, nv, m_b, p7), p7), frf_scale(frf_mul(hz_m6, hyz_p7, p7), 2, p7), basis, nv, p7),
                frf_mul(hyz_p7, frf_mul(t2_f, frf_pow(c_over_z, 6, nv, m_b, p7), p7), p7),
                basis,
                nv,
                p7,
            ),
            p7,
        ),
        p7,
    )
    e2 = frf_add(e2_q, e2_tail, basis, nv, p7)
    verify_leaf_with_k(w2, n2, None, e2, f_f, t5c6_f, t_f, basis, nv, p7)
    leaves.append((w2, None, n2, e2))

    # 3: (tZ, Q+) with factored k_yz_inv!
    w3 = frf_mul(tb["w_tz"], frf_pow(sw_qz["Hp"], 7, nv, m_b, p7), p7)
    n3_t = frf_mul(w3, frf_mul(t2_f, frf_pow(c_over_z, 6, nv, m_b, p7), p7), p7)
    hqz_p7 = frf_pow(sw_qz["Hp"], 7, nv, m_b, p7)
    hqz_p5 = frf_pow(sw_qz["Hp"], 5, nv, m_b, p7)
    e3_adj_t = frf_mul(
        omvy,
        frf_mul(
            hqz_p7,
            frf_sub(
                frf_mul(frf_pow(tb["sw_z"]["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(tb["sw_yz"]["B"][1], 6, nv, m_b, p7), hp_diff_t(tb["sw_yz"], 1, 6, basis, nv, m_b, p7), p7), p7),
                frf_scale(frf_mul(d_z_6_q, hyz_p7, p7), 2, p7),
                basis,
                nv,
                p7,
            ),
            p7,
        ),
        p7,
    )
    e3_rem_t = frf_add(
        frf_mul(frf_mul(tb["w_tz"], hqz_p5, p7), frf_mul(u_cz2, frf_pow(sw_qz["B"][1], 2, nv, m_b, p7), p7), p7),
        frf_mul(w3, frf_mul(t_f, frf_pow(c_over_z, 6, nv, m_b, p7), p7), p7),
        basis,
        nv,
        p7,
    )
    e3_t = frf_add(e3_rem_t, e3_adj_t, basis, nv, p7)
    verify_leaf_with_k(w3, n3_t, tb["k_yz_unit"], e3_t, f_f, t5c6_f, t_f, basis, nv, p7)
    leaves.append((w3, tb["k_yz_inv"], n3_t, e3_t))

    # 4: (tin, Q-)
    w4 = frf_mul(tb["w_tin"], frf_pow(sw_qin["Hm"], 7, nv, m_b, p7), p7)
    n4 = frf_mul(w4, frf_mul(t_f, frf_pow(sw_qin["B"][6], 2, nv, m_b, p7), p7), p7)
    d_qin_2_q = hm_diff_t(sw_qin, 7, 2, basis, nv, m_b, p7)
    e4_q_adj = frf_mul(tb["w_tin"], d_qin_2_q, p7)
    hy_p7 = frf_pow(tb["sw_y"]["Hp"], 7, nv, m_b, p7)
    hz_p7 = frf_pow(tb["sw_z"]["Hp"], 7, nv, m_b, p7)
    tail_in_yz = frf_add(
        frf_mul(tb["sw_y"]["Hp"], frf_mul(hz_p7, frf_pow(tb["sw_y"]["B"][1], 6, nv, m_b, p7), p7), p7),
        frf_scale(frf_mul(hy_p7, frf_mul(tb["sw_z"]["Hp"], frf_pow(tb["sw_z"]["B"][1], 6, nv, m_b, p7), p7), p7), 2, p7),
        basis,
        nv,
        p7,
    )
    e4_tail = frf_mul(
        frf_pow(sw_qin["B"][6], 2, nv, m_b, p7),
        frf_add(
            frf_mul(frf_mul(frf_pow(sw_qin["Hm"], 7, nv, m_b, p7), t4_f, p7), tail_in_yz, p7),
            w4,
            basis,
            nv,
            p7,
        ),
        p7,
    )
    e4 = frf_sub(e4_tail, e4_q_adj, basis, nv, p7)
    verify_leaf_with_k(w4, n4, None, e4, f_f, t5c6_f, t_f, basis, nv, p7)
    leaves.append((w4, None, n4, e4))

    # 5: (tin, Q+)
    w5 = frf_mul(tb["w_tin"], frf_pow(sw_qin["Hp"], 7, nv, m_b, p7), p7)
    n5 = w5
    e5 = frf_add(
        frf_mul(frf_mul(tb["w_tin"], frf_pow(sw_qin["Hp"], 5, nv, m_b, p7), p7), frf_pow(sw_qin["B"][1], 2, nv, m_b, p7), p7),
        frf_mul(frf_mul(frf_pow(sw_qin["Hp"], 7, nv, m_b, p7), t3_f, p7), tail_in_yz, p7),
        basis,
        nv,
        p7,
    )
    verify_leaf_with_k(w5, n5, None, e5, f_f, t5c6_f, t_f, basis, nv, p7)
    leaves.append((w5, None, n5, e5))

    w_sum = frf_from_mp({}, m_b)
    for (wk, _, _, _) in leaves:
        w_sum = frf_add(w_sum, wk, basis, nv, p7)
    assert frf_eq(w_sum, frf_sub(one_f, tb["e_cyc_raw"], basis, nv, p7), basis, nv, p7)

    return {"f": f_t2, "q_wb": q_wb, "basis": basis, "leaves": leaves, "cyc_bases": tb["cyc_bases"], "sup_mp": sup_mp, "t_mp": tv}


def build_c7_odd_u1u2_vs_rz(u1_mp, u2_mp, rz_mp, t_mp, basis, slots, nv):
    """Reusable char-7 Lemma B2-1a t-shifted 2-chart block for t*(U1^2 + U2^2) vs R_Z^2."""
    p7 = 7
    m_b = len(basis)
    s1, s2, s21, sk21, s12, sk12 = slots
    sw1 = c4_switch_tshift_frf(u1_mp, rz_mp, t_mp, m_b, s1, p7)
    sw2 = c4_switch_tshift_frf(u2_mp, rz_mp, t_mp, m_b, s2, p7)
    tu1_6 = mp_pow(mp_mul(t_mp, u1_mp, p7), 6, nv, p7)
    tu2_6 = mp_pow(mp_mul(t_mp, u2_mp, p7), 6, nv, p7)
    sw21 = c4_switch_tshift_frf(mp_mul(u2_mp, tu1_6, p7), sw1["D"], t_mp, m_b, s21, p7)
    k21_mp = mp_add(mp_pow(sw21["D"], 2, nv, p7), mp_pow(sw21["B"][1][0], 2, nv, p7), p7)
    sw12 = c4_switch_tshift_frf(mp_mul(u1_mp, tu2_6, p7), sw2["D"], t_mp, m_b, s12, p7)
    k12_mp = mp_add(mp_pow(sw12["B"][1][0], 2, nv, p7), mp_pow(sw12["D"], 2, nv, p7), p7)
    basis[s1] = sw1["D"]
    basis[s2] = sw2["D"]
    basis[s21] = sw21["D"]
    basis[sk21] = k21_mp
    basis[s12] = sw12["D"]
    basis[sk12] = k12_mp

    k21_inv = (mp_pow(sw21["D"], 2, nv, p7), tuple(1 if i == sk21 else 0 for i in range(m_b)))
    k12_inv = (mp_pow(sw12["D"], 2, nv, p7), tuple(1 if i == sk12 else 0 for i in range(m_b)))
    one_f = frf_from_mp(mp_const(nv, 1, p7), m_b)
    t6_f = frf_from_mp(mp_pow(t_mp, 6, nv, p7), m_b)
    t12_f = frf_from_mp(mp_pow(t_mp, 12, nv, p7), m_b)

    w_in = frf_mul(frf_pow(sw1["Hp"], 7, nv, m_b, p7), frf_pow(sw2["Hp"], 7, nv, m_b, p7), p7)
    v1 = frf_mul(frf_pow(sw1["Hm"], 7, nv, m_b, p7), frf_pow(sw21["Hp"], 7, nv, m_b, p7), p7)
    v2 = frf_mul(frf_pow(sw2["Hm"], 7, nv, m_b, p7), frf_pow(sw12["Hp"], 7, nv, m_b, p7), p7)
    w_u2 = frf_mul(frf_sub(one_f, v1, basis, nv, p7), v2, p7)

    m_12 = frf_mul(sw1["Hm"], frf_mul(sw2["Hp"], frf_mul(frf_pow(sw2["Hm"], 6, nv, m_b, p7), sw12["Hp"], p7), p7), p7)
    m_21 = frf_mul(sw2["Hm"], frf_mul(sw1["Hp"], frf_mul(frf_pow(sw1["Hm"], 6, nv, m_b, p7), sw21["Hp"], p7), p7), p7)
    m_2c = frf_mul(frf_pow(sw1["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(sw2["Hm"], 7, nv, m_b, p7), frf_mul(sw21["Hp"], sw12["Hp"], p7), p7), p7)
    assert frf_eq(frf_mul(sw1["Hp"], sw12["Hm"], p7), frf_mul(t6_f, m_12, p7), basis, nv, p7)
    assert frf_eq(frf_mul(sw2["Hp"], sw21["Hm"], p7), frf_mul(t6_f, m_21, p7), basis, nv, p7)
    assert frf_eq(frf_mul(sw21["Hm"], sw12["Hm"], p7), frf_mul(t12_f, m_2c, p7), basis, nv, p7)

    e_u1 = frf_mul(frf_pow(sw1["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(sw2["Hp"], 7, nv, m_b, p7), frf_pow(sw21["Hm"], 7, nv, m_b, p7), p7), p7)
    e_u2 = frf_mul(frf_pow(sw2["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(sw1["Hp"], 7, nv, m_b, p7), frf_pow(sw12["Hm"], 7, nv, m_b, p7), p7), p7)
    e_u3 = frf_mul(frf_pow(sw1["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(sw2["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(sw21["Hm"], 7, nv, m_b, p7), frf_pow(sw12["Hm"], 7, nv, m_b, p7), p7), p7), p7)
    e_cyc_raw = frf_add(frf_add(e_u1, e_u2, basis, nv, p7), e_u3, basis, nv, p7)
    assert frf_eq(frf_add(frf_add(v1, w_u2, basis, nv, p7), w_in, basis, nv, p7), frf_sub(one_f, e_cyc_raw, basis, nv, p7), basis, nv, p7)
    q_e1_base = frf_mul(sw1["Hm"], m_21, p7)
    q_e2_base = frf_mul(sw2["Hm"], m_12, p7)
    q_e3_base = frf_mul(frf_mul(sw1["Hm"], sw2["Hm"], p7), m_2c, p7)

    u1_f = frf_from_mp(u1_mp, m_b)
    u2_f = frf_from_mp(u2_mp, m_b)
    assert len(frf_sub(frf_mul(u2_f, frf_mul(sw1["Hm"], sw21["Hp"], p7), p7), frf_mul(u1_f, sw21["B"][1], p7), basis, nv, p7)[0]) == 0
    assert len(frf_sub(frf_mul(u1_f, frf_mul(sw2["Hm"], sw12["Hp"], p7), p7), frf_mul(u2_f, sw12["B"][1], p7), basis, nv, p7)[0]) == 0
    k21_unit = frf_add(one_f, frf_pow(sw21["B"][1], 2, nv, m_b, p7), basis, nv, p7)
    k12_unit = frf_add(frf_pow(sw12["B"][1], 2, nv, m_b, p7), one_f, basis, nv, p7)
    assert frf_eq(frf_mul(k21_inv, k21_unit, p7), one_f, basis, nv, p7)
    assert frf_eq(frf_mul(k12_inv, k12_unit, p7), one_f, basis, nv, p7)
    return {
        "sw1": sw1,
        "sw2": sw2,
        "sw21": sw21,
        "sw12": sw12,
        "k21_inv": k21_inv,
        "k12_inv": k12_inv,
        "k21_unit": k21_unit,
        "k12_unit": k12_unit,
        "w_u1": v1,
        "w_u2": w_u2,
        "w_in": w_in,
        "e_cyc_raw": e_cyc_raw,
        "cyc_bases": [(42, q_e1_base), (42, q_e2_base), (84, q_e3_base)],
    }


def build_c7_quadratic_odd_base_fiber_master(
    nv, tv, bv, q_scale, wv, u1v, u2v, zv, z_pow_m, z_lead_unit, u_extra_z, f_m, b0_m, b4_factor, sup_mp, e_b4_flag
):
    """
    Shared engine for both F_{T1,7} (Z^3 vs t*c^3) and BOSS-R33-G4a (Z^2 vs t*b^2*q^2)!
      b0_m = t*(u1^2 + u2^2) + 3 * z_pow_m^2 * u_extra_z + 3 * t^2 * q_scale^2
      f_m = W^2 - b^2 * b0_m
    12 zero-basepoint denoms, 8 active leaves, 0 empty leaves!
    """
    p7 = 7
    m_b = 12
    basis = [mp_const(nv, 1, p7)] * m_b

    def e_slot(idx):
        return tuple(1 if i == idx else 0 for i in range(m_b))

    tq_scale = mp_mul(tv, q_scale, p7)
    rz = mp_add(z_pow_m, tq_scale, p7)

    sw_z = c4_switch_frf(z_pow_m, tq_scale, tv, m_b, 0, p7)
    basis[0] = sw_z["D"]
    u_blk = build_c7_odd_u1u2_vs_rz(u1v, u2v, rz, tv, basis, [1, 2, 3, 4, 5, 6], nv)

    brz = mp_mul(bv, rz, p7)
    sw_win = c4_switch_frf(wv, brz, tv, m_b, 7, p7)
    basis[7] = sw_win["D"]
    k_win_mp = mp_add(mp_pow(sw_win["D"], 2, nv, p7), mp_scale(mp_pow(sw_win["B"][6][0], 2, nv, p7), 4, p7), p7)
    basis[8] = k_win_mp
    k_win_inv = (mp_pow(sw_win["D"], 2, nv, p7), e_slot(8))

    t_b7 = mp_mul(tv, mp_pow(bv, 7, nv, p7), p7)
    t2_b7_rz7 = mp_mul(mp_pow(tv, 2, nv, p7), mp_mul(mp_pow(bv, 7, nv, p7), mp_pow(rz, 7, nv, p7), p7), p7)
    w7_mp = mp_pow(wv, 7, nv, p7)
    d_w1 = mp_add(mp_add(w7_mp, mp_mul(t_b7, mp_pow(u1v, 7, nv, p7), p7), p7), t2_b7_rz7, p7)
    d_w2 = mp_add(mp_add(w7_mp, mp_mul(t_b7, mp_pow(u2v, 7, nv, p7), p7), p7), t2_b7_rz7, p7)
    basis[9] = d_w1
    basis[10] = d_w2
    basis[11] = rz

    hw1_m = (w7_mp, e_slot(9))
    hw1_p = (mp_add(mp_mul(t_b7, mp_pow(u1v, 7, nv, p7), p7), t2_b7_rz7, p7), e_slot(9))
    hw2_m = (w7_mp, e_slot(10))
    hw2_p = (mp_add(mp_mul(t_b7, mp_pow(u2v, 7, nv, p7), p7), t2_b7_rz7, p7), e_slot(10))

    b_u1_over_w = (mp_mul(mp_pow(wv, 6, nv, p7), mp_mul(bv, u1v, p7), p7), e_slot(9))
    w_over_bu1_num = (mp_mul(wv, mp_mul(mp_pow(bv, 6, nv, p7), mp_pow(u1v, 6, nv, p7), p7), p7), e_slot(9))
    b_u2_over_w = (mp_mul(mp_pow(wv, 6, nv, p7), mp_mul(bv, u2v, p7), p7), e_slot(10))
    w_over_bu2_num = (mp_mul(wv, mp_mul(mp_pow(bv, 6, nv, p7), mp_pow(u2v, 6, nv, p7), p7), p7), e_slot(10))

    z_over_rz = (z_pow_m, e_slot(11))
    tq_over_rz = (tq_scale, e_slot(11))

    one_f = frf_from_mp(mp_const(nv, 1, p7), m_b)
    t_f = frf_from_mp(tv, m_b)
    t2_f = frf_from_mp(mp_pow(tv, 2, nv, p7), m_b)
    t49_f = frf_from_mp(mp_pow(tv, 49, nv, p7), m_b)
    b4_f = frf_from_mp(b4_factor, m_b)
    sup_f = frf_from_mp(sup_mp, m_b)
    f_f = frf_from_mp(f_m, m_b)
    u_extra_f = frf_from_mp(u_extra_z, m_b)
    u_extra_m1_t_f = frf_from_mp(z_lead_unit, m_b)  # (u_extra_z - 1) / t

    # b6_z0 = B6(sw_z)/t, b1_z0 = B1(sw_z)/t
    b6_z0 = (mp_mul(mp_pow(z_pow_m, 6, nv, p7), q_scale, p7), e_slot(0))
    b1_z0 = (mp_mul(z_pow_m, mp_mul(mp_pow(tv, 5, nv, p7), mp_pow(q_scale, 6, nv, p7), p7), p7), e_slot(0))
    assert frf_eq(frf_mul(t_f, b6_z0, p7), sw_z["B"][6], basis, nv, p7)
    assert frf_eq(frf_mul(t_f, b1_z0, p7), sw_z["B"][1], basis, nv, p7)

    # Telescoping equivalence check for R_Z = z_pow_m + t*q_scale:
    sum_hp = frf_from_mp({}, m_b)
    sum_hm = frf_from_mp({}, m_b)
    for a_i in range(p7):
        sum_hp = frf_add(sum_hp, frf_pow(sw_z["Hp"], a_i, nv, m_b, p7), basis, nv, p7)
        sum_hm = frf_add(sum_hm, frf_pow(sw_z["Hm"], a_i, nv, m_b, p7), basis, nv, p7)
    assert frf_eq(
        frf_mul(frf_from_mp(z_pow_m, m_b), frf_add(one_f, frf_mul(t_f, frf_mul(b6_z0, sum_hp, p7), p7), basis, nv, p7), p7),
        frf_sub(frf_from_mp(rz, m_b), frf_mul(frf_from_mp(tq_scale, m_b), frf_pow(sw_z["Hp"], 7, nv, m_b, p7), p7), basis, nv, p7),
        basis,
        nv,
        p7,
    )
    assert frf_eq(
        frf_mul(frf_from_mp(tq_scale, m_b), frf_add(one_f, frf_mul(t_f, frf_mul(sw_z["B"][1], sum_hm, p7), p7), basis, nv, p7), p7),
        frf_sub(frf_from_mp(rz, m_b), frf_mul(frf_from_mp(z_pow_m, m_b), frf_pow(sw_z["Hm"], 7, nv, m_b, p7), p7), basis, nv, p7),
        basis,
        nv,
        p7,
    )

    u_zm2 = frf_pow(frf_add(sw_z["Hm"], frf_mul(t_f, b6_z0, p7), basis, nv, p7), 2, nv, m_b, p7)
    u_zp2 = frf_pow(frf_add(sw_z["Hp"], frf_mul(t_f, sw_z["B"][1], p7), basis, nv, p7), 2, nv, m_b, p7)
    u_zm2_m1_t = frf_add(frf_scale(frf_mul(sw_z["Hm"], b6_z0, p7), 2, p7), frf_mul(t_f, frf_pow(b6_z0, 2, nv, m_b, p7), p7), basis, nv, p7)
    u_zp2_m1_t = frf_add(frf_scale(frf_mul(sw_z["Hp"], sw_z["B"][1], p7), 2, p7), frf_mul(t_f, frf_pow(sw_z["B"][1], 2, nv, m_b, p7), p7), basis, nv, p7)

    hz_m7 = frf_pow(sw_z["Hm"], 7, nv, m_b, p7)
    hz_p7 = frf_pow(sw_z["Hp"], 7, nv, m_b, p7)
    w_in_zm = frf_mul(u_blk["w_in"], hz_m7, p7)
    w_in_zp = frf_mul(u_blk["w_in"], hz_p7, p7)
    hw_in_m7 = frf_pow(sw_win["Hm"], 7, nv, m_b, p7)
    hw_in_p7 = frf_pow(sw_win["Hp"], 7, nv, m_b, p7)
    hw1_m7 = frf_pow(hw1_m, 7, nv, m_b, p7)
    hw1_p7 = frf_pow(hw1_p, 7, nv, m_b, p7)
    hw2_m7 = frf_pow(hw2_m, 7, nv, m_b, p7)
    hw2_p7 = frf_pow(hw2_p, 7, nv, m_b, p7)
    assert frf_eq(frf_add(hz_m7, hz_p7, basis, nv, p7), one_f, basis, nv, p7)
    assert frf_eq(frf_add(hw_in_m7, hw_in_p7, basis, nv, p7), one_f, basis, nv, p7)
    assert frf_eq(frf_add(hw1_m7, hw1_p7, basis, nv, p7), one_f, basis, nv, p7)
    assert frf_eq(frf_add(hw2_m7, hw2_p7, basis, nv, p7), one_f, basis, nv, p7)

    b_rz_over_w = sw_win["B"][6]
    w_over_brz = sw_win["B"][1]
    u1_over_rz = u_blk["sw1"]["B"][1]
    u2_over_rz = u_blk["sw2"]["B"][1]
    rz_over_tu1 = u_blk["sw1"]["B"][6]
    rz_over_tu2 = u_blk["sw2"]["B"][6]

    k_win_unit = frf_sub(one_f, frf_scale(frf_pow(b_rz_over_w, 2, nv, m_b, p7), 3, p7), basis, nv, p7)
    assert frf_eq(frf_mul(k_win_inv, k_win_unit, p7), one_f, basis, nv, p7)

    d_z_2_q = hm_diff_t(sw_z, 7, 2, basis, nv, m_b, p7)
    d_win_2_q = hm_diff_t(sw_win, 7, 2, basis, nv, m_b, p7)
    h1_p7 = frf_pow(u_blk["sw1"]["Hp"], 7, nv, m_b, p7)
    h2_p7 = frf_pow(u_blk["sw2"]["Hp"], 7, nv, m_b, p7)
    h1_p5 = frf_pow(u_blk["sw1"]["Hp"], 5, nv, m_b, p7)
    h2_p5 = frf_pow(u_blk["sw2"]["Hp"], 5, nv, m_b, p7)
    w_in_odd_over_rz2 = frf_add(
        frf_mul(frf_mul(h1_p5, h2_p7, p7), frf_pow(u1_over_rz, 2, nv, m_b, p7), p7),
        frf_mul(frf_mul(h1_p7, h2_p5, p7), frf_pow(u2_over_rz, 2, nv, m_b, p7), p7),
        basis,
        nv,
        p7,
    )

    leaves = []
    # Leaf 0: (W_in, Z-, W-) with factored k_win_inv
    w0 = frf_mul(w_in_zm, hw_in_m7, p7)
    n0_t = frf_mul(w0, frf_mul(t2_f, frf_mul(b4_f, frf_mul(frf_pow(b6_z0, 2, nv, m_b, p7), frf_pow(b_rz_over_w, 2, nv, m_b, p7), p7), p7), p7), p7)
    hz_m2 = frf_pow(sw_z["Hm"], 2, nv, m_b, p7)
    hw_in_m2 = frf_pow(sw_win["Hm"], 2, nv, m_b, p7)
    w_in_win_m7 = frf_mul(u_blk["w_in"], hw_in_m7, p7)
    adj0_z = frf_mul(w_in_win_m7, d_z_2_q, p7)
    adj0_w = frf_mul(u_blk["w_in"], frf_mul(frf_pow(sw_z["Hm"], 9, nv, m_b, p7), d_win_2_q, p7), p7)
    e0_core = frf_sub(
        frf_add(
            frf_mul(w0, frf_mul(u_zm2_m1_t, hw_in_m2, p7), p7),
            frf_scale(frf_mul(frf_pow(b_rz_over_w, 2, nv, m_b, p7), adj0_z, p7), 3, p7),
            basis,
            nv,
            p7,
        ),
        frf_add(adj0_z, adj0_w, basis, nv, p7),
        basis,
        nv,
        p7,
    )
    e0_sub = frf_mul(
        frf_mul(frf_mul(hz_m7, hw_in_m7, p7), frf_pow(b_rz_over_w, 2, nv, m_b, p7), p7),
        frf_add(
            frf_mul(u_blk["w_in"], frf_scale(frf_mul(hz_m2, u_extra_m1_t_f, p7), 3, p7), p7),
            frf_add(
                frf_mul(u_blk["w_in"], frf_scale(frf_mul(t_f, frf_mul(b4_f, frf_pow(b6_z0, 2, nv, m_b, p7), p7), p7), 3, p7), p7),
                frf_mul(u_zm2, w_in_odd_over_rz2, p7),
                basis,
                nv,
                p7,
            ),
            basis,
            nv,
            p7,
        ),
        p7,
    )
    e0_t = frf_sub(e0_core, e0_sub, basis, nv, p7)
    verify_leaf_with_k(w0, n0_t, k_win_unit, e0_t, f_f, sup_f, t_f, basis, nv, p7)
    leaves.append((w0, k_win_inv, n0_t, e0_t))

    # Leaf 1: (W_in, Z-, W+)
    w1 = frf_mul(w_in_zm, hw_in_p7, p7)
    n1 = frf_mul(w1, frf_scale(frf_mul(t2_f, frf_mul(b4_f, frf_pow(b6_z0, 2, nv, m_b, p7), p7), p7), 2, p7), p7)
    adj1_z = frf_mul(frf_mul(u_blk["w_in"], hw_in_p7, p7), d_z_2_q, p7)
    w1_hp5 = frf_mul(w_in_zm, frf_pow(sw_win["Hp"], 5, nv, m_b, p7), p7)
    e1 = frf_sub(
        frf_add(
            frf_add(
                frf_mul(w1, frf_mul(hz_m2, u_extra_m1_t_f, p7), p7),
                frf_scale(frf_mul(w1_hp5, frf_mul(t_f, frf_mul(u_zm2, frf_pow(w_over_brz, 2, nv, m_b, p7), p7), p7), p7), 2, p7),
                basis,
                nv,
                p7,
            ),
            frf_sub(
                frf_mul(w1, frf_mul(t_f, frf_mul(b4_f, frf_pow(b6_z0, 2, nv, m_b, p7), p7), p7), p7),
                frf_scale(frf_mul(frf_mul(hz_m7, hw_in_p7, p7), frf_mul(u_zm2, w_in_odd_over_rz2, p7), p7), 2, p7),
                basis,
                nv,
                p7,
            ),
            basis,
            nv,
            p7,
        ),
        adj1_z,
        basis,
        nv,
        p7,
    )
    verify_leaf_with_k(w1, n1, None, e1, f_f, sup_f, t_f, basis, nv, p7)
    leaves.append((w1, None, n1, e1))

    # Leaf 2: (W_in, Z+, W-) with factored k_win_inv
    w2 = frf_mul(w_in_zp, hw_in_m7, p7)
    n2_t = frf_mul(w2, frf_pow(b_rz_over_w, 2, nv, m_b, p7), p7)
    assert e_b4_flag in (True, False)
    hz_p5 = frf_pow(sw_z["Hp"], 5, nv, m_b, p7)
    w_in_zp5_wm7 = frf_mul(frf_mul(u_blk["w_in"], hz_p5, p7), hw_in_m7, p7)
    adj2_w = frf_mul(w_in_zp, d_win_2_q, p7)
    e2_core = frf_sub(
        frf_mul(w_in_zp5_wm7, frf_mul(u_zp2_m1_t, hw_in_m2, p7), p7),
        adj2_w,
        basis,
        nv,
        p7,
    )
    e2_sub = frf_mul(
        frf_pow(b_rz_over_w, 2, nv, m_b, p7),
        frf_add(
            frf_scale(frf_mul(w_in_zp5_wm7, frf_mul(t_f, frf_mul(frf_pow(sw_z["B"][1], 2, nv, m_b, p7), u_extra_f, p7), p7), p7), 3, p7),
            frf_mul(frf_mul(hz_p5, hw_in_m7, p7), frf_mul(u_zp2, w_in_odd_over_rz2, p7), p7),
            basis,
            nv,
            p7,
        ),
        p7,
    )
    e2_t = frf_sub(e2_core, e2_sub, basis, nv, p7)
    verify_leaf_with_k(w2, n2_t, k_win_unit, e2_t, f_f, sup_f, t_f, basis, nv, p7)
    leaves.append((w2, k_win_inv, n2_t, e2_t))

    # Leaf 3: (W_in, Z+, W+)
    w3 = frf_mul(w_in_zp, hw_in_p7, p7)
    n3 = frf_scale(w3, 2, p7)
    w_in_zp5_wp5 = frf_mul(frf_mul(u_blk["w_in"], hz_p5, p7), frf_pow(sw_win["Hp"], 5, nv, m_b, p7), p7)
    w_in_zp5_wp7 = frf_mul(frf_mul(u_blk["w_in"], hz_p5, p7), hw_in_p7, p7)
    e3 = frf_sub(
        frf_add(
            frf_scale(frf_mul(w_in_zp5_wp5, frf_mul(t_f, frf_mul(u_zp2, frf_pow(w_over_brz, 2, nv, m_b, p7), p7), p7), p7), 2, p7),
            frf_mul(w_in_zp5_wp7, frf_mul(t_f, frf_mul(frf_pow(sw_z["B"][1], 2, nv, m_b, p7), u_extra_f, p7), p7), p7),
            basis,
            nv,
            p7,
        ),
        frf_scale(frf_mul(frf_mul(hz_p5, hw_in_p7, p7), frf_mul(u_zp2, w_in_odd_over_rz2, p7), p7), 2, p7),
        basis,
        nv,
        p7,
    )
    verify_leaf_with_k(w3, n3, None, e3, f_f, sup_f, t_f, basis, nv, p7)
    leaves.append((w3, None, n3, e3))

    z_q_mix = frf_add(frf_mul(frf_pow(z_over_rz, 2, nv, m_b, p7), u_extra_f, p7), frf_pow(tq_over_rz, 2, nv, m_b, p7), basis, nv, p7)

    # Helper for (r, Wr-) and (r, Wr+) where r in {1, 2}:
    h21_p7 = frf_pow(u_blk["sw21"]["Hp"], 7, nv, m_b, p7)
    h21_p5 = frf_pow(u_blk["sw21"]["Hp"], 5, nv, m_b, p7)
    h12_p7 = frf_pow(u_blk["sw12"]["Hp"], 7, nv, m_b, p7)
    h12_p5 = frf_pow(u_blk["sw12"]["Hp"], 5, nv, m_b, p7)
    h1_m7 = frf_pow(u_blk["sw1"]["Hm"], 7, nv, m_b, p7)
    h2_m7 = frf_pow(u_blk["sw2"]["Hm"], 7, nv, m_b, p7)
    h1_m2 = frf_pow(u_blk["sw1"]["Hm"], 2, nv, m_b, p7)
    h2_m2 = frf_pow(u_blk["sw2"]["Hm"], 2, nv, m_b, p7)
    h1_m4 = frf_pow(u_blk["sw1"]["Hm"], 4, nv, m_b, p7)
    h2_m4 = frf_pow(u_blk["sw2"]["Hm"], 4, nv, m_b, p7)
    h1_m9 = frf_pow(u_blk["sw1"]["Hm"], 9, nv, m_b, p7)
    h2_m9 = frf_pow(u_blk["sw2"]["Hm"], 9, nv, m_b, p7)

    t_b6b1_sw1 = frf_mul(t_f, frf_mul(u_blk["sw1"]["B"][6], u_blk["sw1"]["B"][1], p7), p7)
    t_b6b1_sw2 = frf_mul(t_f, frf_mul(u_blk["sw2"]["B"][6], u_blk["sw2"]["B"][1], p7), p7)
    t_b6b1_sw21 = frf_mul(t_f, frf_mul(u_blk["sw21"]["B"][6], u_blk["sw21"]["B"][1], p7), p7)
    t_b6b1_sw12 = frf_mul(t_f, frf_mul(u_blk["sw12"]["B"][6], u_blk["sw12"]["B"][1], p7), p7)
    assert frf_eq(frf_mul(u_blk["sw1"]["Hm"], u_blk["sw1"]["Hp"], p7), t_b6b1_sw1, basis, nv, p7)
    assert frf_eq(frf_mul(u_blk["sw2"]["Hm"], u_blk["sw2"]["Hp"], p7), t_b6b1_sw2, basis, nv, p7)
    assert frf_eq(frf_mul(u_blk["sw21"]["Hm"], u_blk["sw21"]["Hp"], p7), t_b6b1_sw21, basis, nv, p7)
    assert frf_eq(frf_mul(u_blk["sw12"]["Hm"], u_blk["sw12"]["Hp"], p7), t_b6b1_sw12, basis, nv, p7)

    d_1_7_2_q = frf_mul(frf_pow(u_blk["sw1"]["Hm"], 6, nv, m_b, p7), frf_mul(frf_mul(u_blk["sw1"]["B"][6], u_blk["sw1"]["B"][1], p7), frf_add(one_f, u_blk["sw1"]["Hm"], basis, nv, p7), p7), p7)
    d_2_7_2_q = frf_mul(frf_pow(u_blk["sw2"]["Hm"], 6, nv, m_b, p7), frf_mul(frf_mul(u_blk["sw2"]["B"][6], u_blk["sw2"]["B"][1], p7), frf_add(one_f, u_blk["sw2"]["Hm"], basis, nv, p7), p7), p7)
    b7_mp = mp_pow(bv, 7, nv, p7)
    hw1_p_t = (mp_mul(b7_mp, mp_add(mp_pow(u1v, 7, nv, p7), mp_mul(tv, mp_pow(rz, 7, nv, p7), p7), p7), p7), e_slot(9))
    hw2_p_t = (mp_mul(b7_mp, mp_add(mp_pow(u2v, 7, nv, p7), mp_mul(tv, mp_pow(rz, 7, nv, p7), p7), p7), p7), e_slot(10))
    d_hw1_2_q = frf_mul(frf_mul(hw1_m7, hw1_p_t, p7), frf_add(one_f, hw1_m, basis, nv, p7), p7)
    d_hw2_2_q = frf_mul(frf_mul(hw2_m7, hw2_p_t, p7), frf_add(one_f, hw2_m, basis, nv, p7), p7)

    # Leaf 4: (U1, W1-)
    w4 = frf_mul(u_blk["w_u1"], hw1_m7, p7)
    n4 = frf_mul(w4, frf_mul(t2_f, frf_mul(frf_pow(tq_over_rz, 2, nv, m_b, p7), frf_mul(frf_pow(rz_over_tu1, 2, nv, m_b, p7), frf_pow(b_u1_over_w, 2, nv, m_b, p7), p7), p7), p7), p7)
    adj4_w = frf_add(
        frf_mul(frf_mul(h21_p7, hw1_m7, p7), d_1_7_2_q, p7),
        frf_mul(frf_mul(h1_m9, h21_p7, p7), d_hw1_2_q, p7),
        basis,
        nv,
        p7,
    )
    e4_sub = frf_mul(
        frf_pow(b_u1_over_w, 2, nv, m_b, p7),
        frf_add(
            frf_add(
                frf_mul(w4, h1_m2, p7),
                frf_mul(frf_mul(h1_m7, frf_mul(h21_p5, hw1_m7, p7), p7), frf_pow(u_blk["sw21"]["B"][1], 2, nv, m_b, p7), p7),
                basis,
                nv,
                p7,
            ),
            frf_scale(frf_mul(w4, frf_mul(t_f, frf_mul(frf_pow(rz_over_tu1, 2, nv, m_b, p7), z_q_mix, p7), p7), p7), 3, p7),
            basis,
            nv,
            p7,
        ),
        p7,
    )
    e4 = frf_scale(frf_add(adj4_w, e4_sub, basis, nv, p7), p7 - 1, p7)
    verify_leaf_with_k(w4, n4, None, e4, f_f, sup_f, t_f, basis, nv, p7)
    leaves.append((w4, None, n4, e4))

    # Leaf 5: (U1, W1+) with factored k21_inv
    w5 = frf_mul(u_blk["w_u1"], hw1_p7, p7)
    h1m7_rz2_tu1_2 = (mp_mul(mp_pow(tv, 40, nv, p7), mp_mul(mp_pow(u1v, 47, nv, p7), mp_pow(rz, 2, nv, p7), p7), p7), tuple(7 if i == 1 else 0 for i in range(m_b)))
    n5_t = frf_mul(
        h21_p7,
        frf_mul(hw1_p7, frf_scale(frf_mul(t_f, frf_mul(frf_pow(tq_over_rz, 2, nv, m_b, p7), h1m7_rz2_tu1_2, p7), p7), p7 - 1, p7), p7),
        p7,
    )
    q_w1u = (mp_mul(t_b7, mp_pow(u1v, 7, nv, p7), p7), e_slot(9))
    w_bu1_term = frf_mul(frf_pow(w_over_bu1_num, 2, nv, m_b, p7), frf_pow(q_w1u, 5, nv, m_b, p7), p7)
    w_over_tu1_sq = frf_mul(
        w_bu1_term,
        frf_add(frf_mul(frf_sub(one_f, t49_f, basis, nv, p7), h1_m7, p7), t49_f, basis, nv, p7),
        p7,
    )
    # Bridge for H_{1-}^5 H_{21+}^5 (1 - H_{1-}^2 H_{21+}^2) / t:
    bridge_5 = frf_mul(
        frf_mul(hw1_p7, frf_pow(u_blk["sw21"]["B"][1], 2, nv, m_b, p7), p7),
        frf_add(
            frf_mul(frf_mul(h1_m4, h21_p5, p7), frf_mul(frf_mul(u_blk["sw1"]["B"][6], u_blk["sw1"]["B"][1], p7), frf_add(one_f, u_blk["sw1"]["Hm"], basis, nv, p7), p7), p7),
            frf_mul(frf_mul(h1_m7, frf_pow(u_blk["sw21"]["Hp"], 4, nv, m_b, p7), p7), frf_mul(frf_mul(u_blk["sw21"]["B"][6], u_blk["sw21"]["B"][1], p7), frf_add(one_f, u_blk["sw21"]["Hp"], basis, nv, p7), p7), p7),
            basis,
            nv,
            p7,
        ),
        p7,
    )
    e5_t = frf_add(
        frf_mul(
            h21_p7,
            frf_sub(frf_scale(frf_mul(hw1_p7, frf_mul(h1m7_rz2_tu1_2, z_q_mix, p7), p7), 3, p7), w_over_tu1_sq, basis, nv, p7),
            p7,
        ),
        bridge_5,
        basis,
        nv,
        p7,
    )
    verify_leaf_with_k(w5, n5_t, u_blk["k21_unit"], e5_t, f_f, sup_f, t_f, basis, nv, p7)
    leaves.append((w5, u_blk["k21_inv"], n5_t, e5_t))

    # Leaf 6: (U2, W2-)
    omv1 = frf_sub(one_f, u_blk["w_u1"], basis, nv, p7)
    w6 = frf_mul(u_blk["w_u2"], hw2_m7, p7)
    n6 = frf_mul(w6, frf_mul(t2_f, frf_mul(frf_pow(tq_over_rz, 2, nv, m_b, p7), frf_mul(frf_pow(rz_over_tu2, 2, nv, m_b, p7), frf_pow(b_u2_over_w, 2, nv, m_b, p7), p7), p7), p7), p7)
    adj6_w = frf_mul(
        omv1,
        frf_add(
            frf_mul(frf_mul(h12_p7, hw2_m7, p7), d_2_7_2_q, p7),
            frf_mul(frf_mul(h2_m9, h12_p7, p7), d_hw2_2_q, p7),
            basis,
            nv,
            p7,
        ),
        p7,
    )
    e6_sub = frf_mul(
        frf_pow(b_u2_over_w, 2, nv, m_b, p7),
        frf_add(
            frf_add(
                frf_mul(w6, h2_m2, p7),
                frf_mul(omv1, frf_mul(frf_mul(h2_m7, frf_mul(h12_p5, hw2_m7, p7), p7), frf_pow(u_blk["sw12"]["B"][1], 2, nv, m_b, p7), p7), p7),
                basis,
                nv,
                p7,
            ),
            frf_scale(frf_mul(w6, frf_mul(t_f, frf_mul(frf_pow(rz_over_tu2, 2, nv, m_b, p7), z_q_mix, p7), p7), p7), 3, p7),
            basis,
            nv,
            p7,
        ),
        p7,
    )
    e6 = frf_scale(frf_add(adj6_w, e6_sub, basis, nv, p7), p7 - 1, p7)
    verify_leaf_with_k(w6, n6, None, e6, f_f, sup_f, t_f, basis, nv, p7)
    leaves.append((w6, None, n6, e6))

    # Leaf 7: (U2, W2+) with factored k12_inv
    w7 = frf_mul(u_blk["w_u2"], hw2_p7, p7)
    h2m7_rz2_tu2_2 = (mp_mul(mp_pow(tv, 40, nv, p7), mp_mul(mp_pow(u2v, 47, nv, p7), mp_pow(rz, 2, nv, p7), p7), p7), tuple(7 if i == 2 else 0 for i in range(m_b)))
    n7_t = frf_mul(
        omv1,
        frf_mul(
            h12_p7,
            frf_mul(hw2_p7, frf_scale(frf_mul(t_f, frf_mul(frf_pow(tq_over_rz, 2, nv, m_b, p7), h2m7_rz2_tu2_2, p7), p7), p7 - 1, p7), p7),
            p7,
        ),
        p7,
    )
    q_w2u = (mp_mul(t_b7, mp_pow(u2v, 7, nv, p7), p7), e_slot(10))
    w_bu2_term = frf_mul(frf_pow(w_over_bu2_num, 2, nv, m_b, p7), frf_pow(q_w2u, 5, nv, m_b, p7), p7)
    w_over_tu2_sq = frf_mul(
        w_bu2_term,
        frf_add(frf_mul(frf_sub(one_f, t49_f, basis, nv, p7), h2_m7, p7), t49_f, basis, nv, p7),
        p7,
    )
    bridge_7 = frf_mul(
        omv1,
        frf_mul(
            frf_mul(hw2_p7, frf_pow(u_blk["sw12"]["B"][1], 2, nv, m_b, p7), p7),
            frf_add(
                frf_mul(frf_mul(h2_m4, h12_p5, p7), frf_mul(frf_mul(u_blk["sw2"]["B"][6], u_blk["sw2"]["B"][1], p7), frf_add(one_f, u_blk["sw2"]["Hm"], basis, nv, p7), p7), p7),
                frf_mul(frf_mul(h2_m7, frf_pow(u_blk["sw12"]["Hp"], 4, nv, m_b, p7), p7), frf_mul(frf_mul(u_blk["sw12"]["B"][6], u_blk["sw12"]["B"][1], p7), frf_add(one_f, u_blk["sw12"]["Hp"], basis, nv, p7), p7), p7),
                basis,
                nv,
                p7,
            ),
            p7,
        ),
        p7,
    )
    e7_t = frf_add(
        frf_mul(
            omv1,
            frf_mul(
                h12_p7,
                frf_sub(frf_scale(frf_mul(hw2_p7, frf_mul(h2m7_rz2_tu2_2, z_q_mix, p7), p7), 3, p7), w_over_tu2_sq, basis, nv, p7),
                p7,
            ),
            p7,
        ),
        bridge_7,
        basis,
        nv,
        p7,
    )
    verify_leaf_with_k(w7, n7_t, u_blk["k12_unit"], e7_t, f_f, sup_f, t_f, basis, nv, p7)
    leaves.append((w7, u_blk["k12_inv"], n7_t, e7_t))

    w_in_tot = frf_add(frf_add(leaves[0][0], leaves[1][0], basis, nv, p7), frf_add(leaves[2][0], leaves[3][0], basis, nv, p7), basis, nv, p7)
    w_u1_tot = frf_add(leaves[4][0], leaves[5][0], basis, nv, p7)
    w_u2_tot = frf_add(leaves[6][0], leaves[7][0], basis, nv, p7)
    w_sum = frf_add(w_in_tot, frf_add(w_u1_tot, w_u2_tot, basis, nv, p7), basis, nv, p7)
    assert frf_eq(w_sum, frf_sub(one_f, u_blk["e_cyc_raw"], basis, nv, p7), basis, nv, p7)

    return {"f_m": f_m, "b0_m": b0_m, "basis": basis, "leaves": leaves, "cyc_bases": u_blk["cyc_bases"], "sup_mp": sup_mp, "rz": rz, "zv": zv, "t_mp": tv}


def build_verify_ft1_7_master():
    p7 = 7
    nv = 7
    tv, bv, cv, wv, u1v, u2v, zv = [mp_var(nv, i) for i in range(nv)]
    one_m = mp_const(nv, 1, p7)
    b0_m = mp_add(
        mp_add(mp_mul(tv, mp_add(mp_pow(u1v, 2, nv, p7), mp_pow(u2v, 2, nv, p7), p7), p7), mp_scale(mp_pow(zv, 6, nv, p7), 3, p7), p7),
        mp_scale(mp_mul(mp_pow(tv, 2, nv, p7), mp_pow(cv, 6, nv, p7), p7), 3, p7),
        p7,
    )
    f_m = mp_sub(mp_pow(wv, 2, nv, p7), mp_mul(mp_pow(bv, 2, nv, p7), b0_m, p7), p7)
    sup_mp = mp_mul(mp_pow(tv, 2, nv, p7), mp_mul(mp_pow(bv, 2, nv, p7), mp_pow(cv, 6, nv, p7), p7), p7)
    return build_c7_quadratic_odd_base_fiber_master(
        nv, tv, bv, mp_pow(cv, 3, nv, p7), wv, u1v, u2v, zv, mp_pow(zv, 3, nv, p7), {}, one_m, f_m, b0_m, one_m, sup_mp, False
    )


def build_verify_boss_r33_g4a_master():
    p7 = 7
    nv = 7
    tv, bv, qv, wv, u1v, u2v, zv = [mp_var(nv, i) for i in range(nv)]
    one_m = mp_const(nv, 1, p7)
    z_lead = mp_scale(zv, 5, p7)
    u_extra = mp_add(one_m, mp_mul(tv, z_lead, p7), p7)
    b0_m = mp_add(
        mp_add(
            mp_mul(tv, mp_add(mp_pow(u1v, 2, nv, p7), mp_pow(u2v, 2, nv, p7), p7), p7),
            mp_scale(mp_mul(mp_pow(zv, 4, nv, p7), u_extra, p7), 3, p7),
            p7,
        ),
        mp_scale(mp_mul(mp_pow(tv, 2, nv, p7), mp_mul(mp_pow(bv, 4, nv, p7), mp_pow(qv, 4, nv, p7), p7), p7), 3, p7),
        p7,
    )
    f_m = mp_sub(mp_pow(wv, 2, nv, p7), mp_mul(mp_pow(bv, 2, nv, p7), b0_m, p7), p7)
    sup_mp = mp_mul(mp_pow(tv, 2, nv, p7), mp_mul(mp_pow(bv, 6, nv, p7), mp_pow(qv, 4, nv, p7), p7), p7)
    return build_c7_quadratic_odd_base_fiber_master(
        nv,
        tv,
        bv,
        mp_mul(mp_pow(bv, 2, nv, p7), mp_pow(qv, 2, nv, p7), p7),
        wv,
        u1v,
        u2v,
        zv,
        mp_pow(zv, 2, nv, p7),
        z_lead,
        u_extra,
        f_m,
        b0_m,
        one_m,
        sup_mp,
        True,
    )


def build_verify_boss_r33_g4b_master():
    """
    Exact 6-var (0:t, 1:b, 2:q, 3:Xb, 4:Yb, 5:Z) zero-basepoint frf_eq master
    for Verbatim BOSS-R33-G4b (13 zero-basepoint denoms, 16 active leaves, 0 empty leaves).
    """
    p7 = 7
    nv = 6
    tv, bv, qv, xbv, ybv, zv = [mp_var(nv, i) for i in range(nv)]
    q_wb = mp_sub(mp_pow(xbv, 2, nv, p7), mp_mul(mp_pow(ybv, 2, nv, p7), zv, p7), p7)
    sup_mp = mp_mul(mp_pow(tv, 5, nv, p7), mp_mul(mp_pow(bv, 6, nv, p7), mp_pow(qv, 6, nv, p7), p7), p7)
    f_m = mp_add(
        mp_add(
            mp_pow(q_wb, 2, nv, p7),
            mp_mul(mp_pow(tv, 3, nv, p7), mp_add(mp_pow(ybv, 6, nv, p7), mp_scale(mp_pow(zv, 6, nv, p7), 2, p7), p7), p7),
            p7,
        ),
        mp_add(mp_scale(mp_mul(mp_pow(tv, 5, nv, p7), mp_pow(xbv, 5, nv, p7), p7), 6, p7), sup_mp, p7),
        p7,
    )

    m_b = 13
    basis = [mp_const(nv, 1, p7)] * m_b
    bq = mp_mul(bv, qv, p7)
    tb2q2 = mp_mul(tv, mp_pow(bq, 2, nv, p7), p7)
    tb = build_c7_tail_yb_z(ybv, zv, bq, tv, basis, [0, 1, 2, 3, 4, 5], nv)

    sw_xb = c4_switch_frf(xbv, tb2q2, tv, m_b, 6, p7)
    basis[6] = sw_xb["D"]
    xb2 = mp_pow(xbv, 2, nv, p7)
    yb2z = mp_mul(mp_pow(ybv, 2, nv, p7), zv, p7)
    sw_xq = c4_switch_frf(mp_mul(yb2z, mp_pow(xbv, 5, nv, p7), p7), sw_xb["D"], tv, m_b, 7, p7)
    basis[7] = sw_xq["D"]
    t2b3q3 = mp_mul(mp_pow(tv, 2, nv, p7), mp_pow(bq, 3, nv, p7), p7)
    ty3_p_t2b3q3 = mp_add(mp_mul(tv, mp_pow(ybv, 3, nv, p7), p7), t2b3q3, p7)
    tz3_p_t2b3q3 = mp_add(mp_mul(tv, mp_pow(zv, 3, nv, p7), p7), t2b3q3, p7)
    sw_qy = c4_switch_frf(q_wb, ty3_p_t2b3q3, tv, m_b, 8, p7)
    sw_x_in = c4_switch_frf(xb2, t2b3q3, tv, m_b, 9, p7)
    sw_x_y = c4_switch_frf(xb2, ty3_p_t2b3q3, tv, m_b, 10, p7)
    sw_x_z = c4_switch_frf(xb2, tz3_p_t2b3q3, tv, m_b, 11, p7)
    sw_qz = c4_switch_frf(q_wb, tz3_p_t2b3q3, tv, m_b, 12, p7)
    basis[8] = sw_qy["D"]
    basis[9] = sw_x_in["D"]
    basis[10] = sw_x_y["D"]
    basis[11] = sw_x_z["D"]
    basis[12] = sw_qz["D"]

    one_f = frf_from_mp(mp_const(nv, 1, p7), m_b)
    t_f = frf_from_mp(tv, m_b)
    t2_f = frf_from_mp(mp_pow(tv, 2, nv, p7), m_b)
    t3_f = frf_from_mp(mp_pow(tv, 3, nv, p7), m_b)
    t4_f = frf_from_mp(mp_pow(tv, 4, nv, p7), m_b)
    t5_f = frf_from_mp(mp_pow(tv, 5, nv, p7), m_b)
    t7_f = frf_from_mp(mp_pow(tv, 7, nv, p7), m_b)
    t9_f = frf_from_mp(mp_pow(tv, 9, nv, p7), m_b)
    xb_f = frf_from_mp(xbv, m_b)
    b4q4_f = frf_from_mp(mp_pow(bq, 4, nv, p7), m_b)
    sup_f = frf_from_mp(sup_mp, m_b)
    f_f = frf_from_mp(f_m, m_b)

    w_xb_m = frf_pow(sw_xb["Hm"], 14, nv, m_b, p7)
    w_xb_p = frf_pow(sw_xb["Hp"], 14, nv, m_b, p7)
    e_xb_cyc = frf_scale(frf_mul(frf_pow(sw_xb["B"][1], 7, nv, m_b, p7), frf_pow(sw_xb["B"][6], 7, nv, m_b, p7), p7), 5, p7)
    assert frf_eq(frf_add(w_xb_m, w_xb_p, basis, nv, p7), frf_add(one_f, frf_mul(t7_f, e_xb_cyc, p7), basis, nv, p7), basis, nv, p7)

    hxq_m7 = frf_pow(sw_xq["Hm"], 7, nv, m_b, p7)
    hxq_p7 = frf_pow(sw_xq["Hp"], 7, nv, m_b, p7)
    assert frf_eq(frf_add(hxq_m7, hxq_p7, basis, nv, p7), one_f, basis, nv, p7)
    for sw_ch in (sw_qy, sw_x_in, sw_x_y, sw_x_z, sw_qz):
        assert frf_eq(frf_add(frf_pow(sw_ch["Hm"], 7, nv, m_b, p7), frf_pow(sw_ch["Hp"], 7, nv, m_b, p7), basis, nv, p7), one_f, basis, nv, p7)

    bq_over_yb = tb["sw_y"]["B"][6]
    bq_over_z = tb["sw_z"]["B"][6]
    yb_over_bq_t = tb["sw_y"]["B"][1]
    z_over_bq_t = tb["sw_z"]["B"][1]
    hy_m3 = frf_pow(tb["sw_y"]["Hm"], 3, nv, m_b, p7)
    hz_m3 = frf_pow(tb["sw_z"]["Hm"], 3, nv, m_b, p7)
    u_bq_y = frf_add(hy_m3, frf_mul(t_f, frf_pow(bq_over_yb, 3, nv, m_b, p7), p7), basis, nv, p7)
    u_bq_z = frf_add(hz_m3, frf_mul(t_f, frf_pow(bq_over_z, 3, nv, m_b, p7), p7), basis, nv, p7)
    u_bq_y2 = frf_pow(u_bq_y, 2, nv, m_b, p7)
    u_bq_z2 = frf_pow(u_bq_z, 2, nv, m_b, p7)
    u_bq_y2_m1_t = frf_add(frf_scale(frf_mul(hy_m3, frf_pow(bq_over_yb, 3, nv, m_b, p7), p7), 2, p7), frf_mul(t_f, frf_pow(bq_over_yb, 6, nv, m_b, p7), p7), basis, nv, p7)
    u_bq_z2_m1_t = frf_add(frf_scale(frf_mul(hz_m3, frf_pow(bq_over_z, 3, nv, m_b, p7), p7), 2, p7), frf_mul(t_f, frf_pow(bq_over_z, 6, nv, m_b, p7), p7), basis, nv, p7)

    h_xb_eff = frf_add(frf_pow(sw_xb["Hm"], 7, nv, m_b, p7), frf_mul(t_f, frf_pow(sw_xb["B"][6], 7, nv, m_b, p7), p7), basis, nv, p7)
    h_xb_eff2 = frf_pow(h_xb_eff, 2, nv, m_b, p7)
    rem_q_sub = frf_sub(
        frf_scale(frf_mul(sw_xq["B"][1], frf_mul(frf_pow(sw_xb["Hm"], 7, nv, m_b, p7), frf_mul(h_xb_eff, frf_pow(sw_xq["Hp"], 6, nv, m_b, p7), p7), p7), p7), 2, p7),
        frf_mul(t_f, frf_mul(frf_pow(sw_xq["B"][1], 2, nv, m_b, p7), frf_mul(h_xb_eff2, frf_pow(sw_xq["Hp"], 5, nv, m_b, p7), p7), p7), p7),
        basis,
        nv,
        p7,
    )
    qwb_over_xb2_sq_with_wxbm = frf_sub(frf_mul(w_xb_m, hxq_p7, p7), frf_mul(t_f, rem_q_sub, p7), basis, nv, p7)
    assert frf_eq(
        frf_mul(frf_mul(w_xb_m, hxq_p7, p7), frf_pow(frf_from_mp(q_wb, m_b), 2, nv, m_b, p7), p7),
        frf_mul(frf_pow(frf_from_mp(xb2, m_b), 2, nv, m_b, p7), qwb_over_xb2_sq_with_wxbm, p7),
        basis,
        nv,
        p7,
    )

    xb2_over_yb2z_hm = frf_mul(sw_xq["B"][6], sw_xb["Hm"], p7)
    w_zy = tb["sw_zy"]["B"][1]
    w_yz = tb["sw_yz"]["B"][1]
    xb_over_tb2q2_t = sw_xb["B"][1]
    xb4_over_t6b6q6 = frf_mul(frf_pow(xb2_over_yb2z_hm, 2, nv, m_b, p7), frf_mul(frf_pow(yb_over_bq_t, 4, nv, m_b, p7), frf_pow(z_over_bq_t, 2, nv, m_b, p7), p7), p7)
    xb4_over_yb6 = frf_mul(frf_pow(xb2_over_yb2z_hm, 2, nv, m_b, p7), frf_pow(w_zy, 2, nv, m_b, p7), p7)
    xb4_over_z6 = frf_mul(frf_pow(xb2_over_yb2z_hm, 2, nv, m_b, p7), frf_pow(w_yz, 4, nv, m_b, p7), p7)
    xb5_over_b6q6_on_p = frf_mul(frf_from_mp(mp_pow(tv, 10, nv, p7), m_b), frf_mul(b4q4_f, frf_pow(xb_over_tb2q2_t, 5, nv, m_b, p7), p7), p7)

    qwb_over_t3b3q3_in_p = frf_sub(
        frf_mul(frf_mul(t_f, tb["bq_f"], p7), frf_mul(frf_pow(xb_over_tb2q2_t, 2, nv, m_b, p7), frf_mul(frf_pow(tb["sw_y"]["Hp"], 2, nv, m_b, p7), tb["sw_z"]["Hp"], p7), p7), p7),
        frf_mul(frf_pow(sw_xb["Hp"], 2, nv, m_b, p7), frf_mul(frf_pow(yb_over_bq_t, 2, nv, m_b, p7), z_over_bq_t, p7), p7),
        basis,
        nv,
        p7,
    )
    hy_p7 = frf_pow(tb["sw_y"]["Hp"], 7, nv, m_b, p7)
    hz_p7 = frf_pow(tb["sw_z"]["Hp"], 7, nv, m_b, p7)

    leaves = []
    # 1. (in, Xb+)
    w1 = frf_mul(tb["w_tin"], w_xb_p, p7)
    n1 = w1
    q1_term = frf_mul(
        frf_mul(frf_pow(tb["sw_y"]["Hp"], 3, nv, m_b, p7), frf_pow(tb["sw_z"]["Hp"], 5, nv, m_b, p7), p7),
        frf_mul(frf_pow(sw_xb["Hp"], 10, nv, m_b, p7), frf_pow(qwb_over_t3b3q3_in_p, 2, nv, m_b, p7), p7),
        p7,
    )
    tail1_term = frf_mul(
        w_xb_p,
        frf_add(
            frf_mul(tb["sw_y"]["Hp"], frf_mul(hz_p7, frf_pow(yb_over_bq_t, 6, nv, m_b, p7), p7), p7),
            frf_scale(frf_mul(hy_p7, frf_mul(tb["sw_z"]["Hp"], frf_pow(z_over_bq_t, 6, nv, m_b, p7), p7), p7), 2, p7),
            basis,
            nv,
            p7,
        ),
        p7,
    )
    xb1_term = frf_mul(
        tb["w_tin"],
        frf_mul(frf_pow(sw_xb["Hp"], 9, nv, m_b, p7), frf_scale(frf_mul(t9_f, frf_mul(b4q4_f, frf_pow(xb_over_tb2q2_t, 5, nv, m_b, p7), p7), p7), 6, p7), p7),
        p7,
    )
    e1 = frf_add(frf_add(q1_term, frf_mul(t3_f, tail1_term, p7), basis, nv, p7), xb1_term, basis, nv, p7)
    verify_leaf_with_k(w1, n1, None, e1, f_f, sup_f, t_f, basis, nv, p7)
    leaves.append((w1, None, n1, e1))

    # 2. (in, Xb-, XQ-)
    w2 = frf_mul(frf_mul(tb["w_tin"], w_xb_m, p7), hxq_m7, p7)
    n2 = w2
    q2_term = frf_mul(
        frf_mul(frf_pow(tb["sw_y"]["Hp"], 3, nv, m_b, p7), frf_pow(tb["sw_z"]["Hp"], 5, nv, m_b, p7), p7),
        frf_mul(
            frf_mul(frf_pow(yb_over_bq_t, 4, nv, m_b, p7), frf_pow(z_over_bq_t, 2, nv, m_b, p7), p7),
            frf_add(
                frf_sub(
                    frf_mul(frf_mul(w_xb_m, frf_pow(sw_xq["Hm"], 5, nv, m_b, p7), p7), frf_pow(xb2_over_yb2z_hm, 2, nv, m_b, p7), p7),
                    frf_scale(frf_mul(frf_mul(w_xb_m, frf_pow(sw_xq["Hm"], 6, nv, m_b, p7), p7), xb2_over_yb2z_hm, p7), 2, p7),
                    basis,
                    nv,
                    p7,
                ),
                frf_mul(w_xb_m, hxq_m7, p7),
                basis,
                nv,
                p7,
            ),
            p7,
        ),
        p7,
    )
    tail2_term = frf_mul(
        frf_mul(w_xb_m, hxq_m7, p7),
        frf_add(
            frf_mul(tb["sw_y"]["Hp"], frf_mul(hz_p7, frf_pow(yb_over_bq_t, 6, nv, m_b, p7), p7), p7),
            frf_scale(frf_mul(hy_p7, frf_mul(tb["sw_z"]["Hp"], frf_pow(z_over_bq_t, 6, nv, m_b, p7), p7), p7), 2, p7),
            basis,
            nv,
            p7,
        ),
        p7,
    )
    xb2_term = frf_mul(
        frf_mul(frf_pow(tb["sw_y"]["Hp"], 3, nv, m_b, p7), frf_pow(tb["sw_z"]["Hp"], 5, nv, m_b, p7), p7),
        frf_mul(frf_mul(w_xb_m, frf_pow(sw_xq["Hm"], 5, nv, m_b, p7), p7), frf_scale(frf_mul(t5_f, frf_mul(xb_f, xb4_over_t6b6q6, p7), p7), 6, p7), p7),
        p7,
    )
    e2 = frf_add(frf_add(q2_term, frf_mul(t3_f, tail2_term, p7), basis, nv, p7), xb2_term, basis, nv, p7)
    verify_leaf_with_k(w2, n2, None, e2, f_f, sup_f, t_f, basis, nv, p7)
    leaves.append((w2, None, n2, e2))

    # 3. (in, Xb-, XQ+, X_in-)
    w3_pre = frf_mul(tb["w_tin"], frf_mul(w_xb_m, hxq_p7, p7), p7)
    hx_in_m5 = frf_pow(sw_x_in["Hm"], 5, nv, m_b, p7)
    hx_in_m7 = frf_pow(sw_x_in["Hm"], 7, nv, m_b, p7)
    hx_in_p7 = frf_pow(sw_x_in["Hp"], 7, nv, m_b, p7)
    w3 = frf_mul(w3_pre, hx_in_m7, p7)
    n3 = frf_mul(w3_pre, frf_mul(hx_in_m5, frf_mul(t_f, frf_pow(sw_x_in["B"][6], 2, nv, m_b, p7), p7), p7), p7)
    e3_q_err = frf_mul(frf_mul(tb["w_tin"], hx_in_m7, p7), rem_q_sub, p7)
    e3_tail = frf_mul(
        frf_mul(w_xb_m, hxq_p7, p7),
        frf_mul(
            frf_mul(hx_in_m5, frf_pow(sw_x_in["B"][6], 2, nv, m_b, p7), p7),
            frf_add(
                tb["w_tin"],
                frf_mul(
                    t4_f,
                    frf_add(
                        frf_mul(tb["sw_y"]["Hp"], frf_mul(hz_p7, frf_pow(yb_over_bq_t, 6, nv, m_b, p7), p7), p7),
                        frf_scale(frf_mul(hy_p7, frf_mul(tb["sw_z"]["Hp"], frf_pow(z_over_bq_t, 6, nv, m_b, p7), p7), p7), 2, p7),
                        basis,
                        nv,
                        p7,
                    ),
                    p7,
                ),
                basis,
                nv,
                p7,
            ),
            p7,
        ),
        p7,
    )
    e3 = frf_sub(frf_add(e3_tail, frf_mul(w3, frf_scale(frf_mul(t4_f, xb_f, p7), 6, p7), p7), basis, nv, p7), e3_q_err, basis, nv, p7)
    verify_leaf_with_k(w3, n3, None, e3, f_f, sup_f, t_f, basis, nv, p7)
    leaves.append((w3, None, n3, e3))

    # 4. (in, Xb-, XQ+, X_in+)
    w4 = frf_mul(w3_pre, hx_in_p7, p7)
    n4 = w4
    hx_in_p5 = frf_pow(sw_x_in["Hp"], 5, nv, m_b, p7)
    q_over_sup_4 = frf_mul(frf_mul(tb["w_tin"], hx_in_p5, p7), frf_mul(frf_pow(sw_x_in["B"][1], 2, nv, m_b, p7), qwb_over_xb2_sq_with_wxbm, p7), p7)
    tail4_term = frf_mul(
        frf_mul(w_xb_m, hxq_p7, p7),
        frf_mul(
            hx_in_p7,
            frf_add(
                frf_mul(tb["sw_y"]["Hp"], frf_mul(hz_p7, frf_pow(yb_over_bq_t, 6, nv, m_b, p7), p7), p7),
                frf_scale(frf_mul(hy_p7, frf_mul(tb["sw_z"]["Hp"], frf_pow(z_over_bq_t, 6, nv, m_b, p7), p7), p7), 2, p7),
                basis,
                nv,
                p7,
            ),
            p7,
        ),
        p7,
    )
    e4 = frf_add(
        frf_add(q_over_sup_4, frf_mul(t3_f, tail4_term, p7), basis, nv, p7),
        frf_mul(frf_mul(w3_pre, hx_in_p5, p7), frf_scale(frf_mul(t5_f, frf_mul(xb_f, frf_pow(sw_x_in["B"][1], 2, nv, m_b, p7), p7), p7), 6, p7), p7),
        basis,
        nv,
        p7,
    )
    verify_leaf_with_k(w4, n4, None, e4, f_f, sup_f, t_f, basis, nv, p7)
    leaves.append((w4, None, n4, e4))

    def append_branch_leaves(is_y):
        if is_y:
            w_tail = tb["w_ty"]
            sw_r = tb["sw_y"]
            sw_cross = tb["sw_zy"]
            w_cross = w_zy
            bq_over_r = bq_over_yb
            u_bq_r2 = u_bq_y2
            u_bq_r2_m1_t = u_bq_y2_m1_t
            k_inv = tb["k_zy_inv"]
            k_unit = tb["k_zy_unit"]
            sw_qr = sw_qy
            sw_xr = sw_x_y
            xb4_over_r6 = xb4_over_yb6
            c_main = 1
            c_cross = 2
            pref_omvy = one_f
            rem_cross_pow = 5
        else:
            w_tail = tb["w_tz"]
            sw_r = tb["sw_z"]
            sw_cross = tb["sw_yz"]
            w_cross = w_yz
            bq_over_r = bq_over_z
            u_bq_r2 = u_bq_z2
            u_bq_r2_m1_t = u_bq_z2_m1_t
            k_inv = tb["k_yz_inv"]
            k_unit = tb["k_yz_unit"]
            sw_qr = sw_qz
            sw_xr = sw_x_z
            xb4_over_r6 = xb4_over_z6
            c_main = 2
            c_cross = 1
            pref_omvy = frf_sub(one_f, tb["w_ty"], basis, nv, p7)
            rem_cross_pow = 3

        hqr_m7 = frf_pow(sw_qr["Hm"], 7, nv, m_b, p7)
        hqr_p7 = frf_pow(sw_qr["Hp"], 7, nv, m_b, p7)
        hqr_p5 = frf_pow(sw_qr["Hp"], 5, nv, m_b, p7)
        hxr_m7 = frf_pow(sw_xr["Hm"], 7, nv, m_b, p7)
        hxr_m5 = frf_pow(sw_xr["Hm"], 5, nv, m_b, p7)
        hxr_p7 = frf_pow(sw_xr["Hp"], 7, nv, m_b, p7)
        hr_m7 = frf_pow(sw_r["Hm"], 7, nv, m_b, p7)
        hcr_p7 = frf_pow(sw_cross["Hp"], 7, nv, m_b, p7)
        hr_m_xb = frf_pow(sw_r["Hm"], rem_cross_pow + 6, nv, m_b, p7)
        hcr_p_rem = frf_pow(sw_cross["Hp"], rem_cross_pow, nv, m_b, p7)
        d_r_6_q = hm_diff_t(sw_r, 7, 6, basis, nv, m_b, p7)
        d_qr_2_q = hm_diff_t(sw_qr, 7, 2, basis, nv, m_b, p7)

        m_r_fac_t = frf_mul(t2_f, frf_pow(bq_over_r, 6, nv, m_b, p7), p7)
        m_r_q = frf_mul(t3_f, frf_mul(frf_pow(bq_over_r, 6, nv, m_b, p7), frf_pow(sw_qr["B"][6], 2, nv, m_b, p7), p7), p7)
        m_r_x = frf_mul(t3_f, frf_mul(frf_pow(bq_over_r, 6, nv, m_b, p7), frf_pow(sw_xr["B"][6], 2, nv, m_b, p7), p7), p7)

        tail_cross_sum = frf_add(
            frf_add(frf_scale(frf_mul(frf_pow(sw_r["Hm"], 6, nv, m_b, p7), hcr_p7, p7), c_main, p7), frf_scale(frf_mul(sw_cross["Hp"], frf_pow(w_cross, 6, nv, m_b, p7), p7), c_cross, p7), basis, nv, p7),
            frf_mul(hcr_p7, frf_mul(t2_f, frf_pow(bq_over_r, 6, nv, m_b, p7), p7), p7),
            basis,
            nv,
            p7,
        )
        tail_adj_inner = frf_sub(
            frf_scale(frf_mul(d_r_6_q, hcr_p7, p7), c_main, p7),
            frf_scale(frf_mul(hr_m7, frf_mul(frf_pow(w_cross, 6, nv, m_b, p7), hp_diff_t(sw_cross, 1, 6, basis, nv, m_b, p7), p7), p7), c_cross, p7),
            basis,
            nv,
            p7,
        )

        # (r, Xb+, Q_r-)
        wk_a = frf_mul(frf_mul(w_tail, w_xb_p, p7), hqr_m7, p7)
        nk_a = frf_mul(wk_a, m_r_q, p7)
        diff_a = frf_mul(pref_omvy, frf_mul(w_xb_p, frf_add(frf_mul(d_r_6_q, frf_mul(hcr_p7, hqr_m7, p7), p7), frf_mul(frf_mul(frf_pow(sw_r["Hm"], 13, nv, m_b, p7), hcr_p7, p7), d_qr_2_q, p7), basis, nv, p7), p7), p7)
        ek_a_q = frf_sub(frf_mul(wk_a, frf_mul(u_bq_r2_m1_t, frf_pow(sw_qr["Hm"], 2, nv, m_b, p7), p7), p7), diff_a, basis, nv, p7)
        ek_a_tail = frf_mul(pref_omvy, frf_mul(frf_mul(w_xb_p, frf_mul(hr_m7, frf_mul(hqr_m7, frf_pow(sw_qr["B"][6], 2, nv, m_b, p7), p7), p7), p7), tail_cross_sum, p7), p7)
        ek_a_xb = frf_mul(frf_mul(w_tail, frf_mul(frf_pow(sw_xb["Hp"], 9, nv, m_b, p7), frf_mul(hqr_m7, frf_pow(sw_qr["B"][6], 2, nv, m_b, p7), p7), p7), p7), frf_scale(frf_mul(t2_f, frf_mul(frf_pow(bq_over_r, 6, nv, m_b, p7), xb5_over_b6q6_on_p, p7), p7), 6, p7), p7)
        ek_a = frf_add(frf_add(ek_a_q, ek_a_tail, basis, nv, p7), ek_a_xb, basis, nv, p7)
        verify_leaf_with_k(wk_a, nk_a, None, ek_a, f_f, sup_f, t_f, basis, nv, p7)
        leaves.append((wk_a, None, nk_a, ek_a))

        # (r, Xb+, Q_r+) with factored k_inv
        wk_b = frf_mul(frf_mul(w_tail, w_xb_p, p7), hqr_p7, p7)
        nk_b_t = frf_mul(wk_b, m_r_fac_t, p7)
        ek_b_adj_t = frf_mul(pref_omvy, frf_mul(frf_mul(w_xb_p, hqr_p7, p7), tail_adj_inner, p7), p7)
        ek_b_rem_t = frf_add(
            frf_add(
                frf_mul(frf_mul(frf_mul(w_tail, w_xb_p, p7), hqr_p5, p7), frf_mul(u_bq_r2, frf_pow(sw_qr["B"][1], 2, nv, m_b, p7), p7), p7),
                frf_mul(wk_b, frf_mul(t_f, frf_pow(bq_over_r, 6, nv, m_b, p7), p7), p7),
                basis,
                nv,
                p7,
            ),
            frf_mul(frf_mul(w_tail, frf_mul(frf_pow(sw_xb["Hp"], 9, nv, m_b, p7), hqr_p7, p7), p7), frf_scale(frf_mul(t_f, frf_mul(frf_pow(bq_over_r, 6, nv, m_b, p7), xb5_over_b6q6_on_p, p7), p7), 6, p7), p7),
            basis,
            nv,
            p7,
        )
        ek_b_t = frf_sub(ek_b_rem_t, ek_b_adj_t, basis, nv, p7)
        verify_leaf_with_k(wk_b, nk_b_t, k_unit, ek_b_t, f_f, sup_f, t_f, basis, nv, p7)
        leaves.append((wk_b, k_inv, nk_b_t, ek_b_t))

        # (r, Xb-, XQ-, Q_r-)
        wk_c = frf_mul(frf_mul(w_tail, w_xb_m, p7), frf_mul(hxq_m7, hqr_m7, p7), p7)
        nk_c = frf_mul(wk_c, m_r_q, p7)
        diff_c = frf_mul(pref_omvy, frf_mul(frf_mul(w_xb_m, hxq_m7, p7), frf_add(frf_mul(d_r_6_q, frf_mul(hcr_p7, hqr_m7, p7), p7), frf_mul(frf_mul(frf_pow(sw_r["Hm"], 13, nv, m_b, p7), hcr_p7, p7), d_qr_2_q, p7), basis, nv, p7), p7), p7)
        ek_c_q = frf_sub(frf_mul(wk_c, frf_mul(u_bq_r2_m1_t, frf_pow(sw_qr["Hm"], 2, nv, m_b, p7), p7), p7), diff_c, basis, nv, p7)
        ek_c_tail = frf_mul(pref_omvy, frf_mul(frf_mul(frf_mul(w_xb_m, hxq_m7, p7), frf_mul(hr_m7, frf_mul(hqr_m7, frf_pow(sw_qr["B"][6], 2, nv, m_b, p7), p7), p7), p7), tail_cross_sum, p7), p7)
        ek_c_xb = frf_mul(pref_omvy, frf_mul(frf_mul(frf_mul(hr_m_xb, hcr_p_rem, p7), frf_mul(frf_mul(w_xb_m, frf_pow(sw_xq["Hm"], 5, nv, m_b, p7), p7), frf_mul(hqr_m7, frf_pow(sw_qr["B"][6], 2, nv, m_b, p7), p7), p7), p7), frf_scale(frf_mul(t2_f, frf_mul(xb_f, xb4_over_r6, p7), p7), 6, p7), p7), p7)
        ek_c = frf_add(frf_add(ek_c_q, ek_c_tail, basis, nv, p7), ek_c_xb, basis, nv, p7)
        verify_leaf_with_k(wk_c, nk_c, None, ek_c, f_f, sup_f, t_f, basis, nv, p7)
        leaves.append((wk_c, None, nk_c, ek_c))

        # (r, Xb-, XQ-, Q_r+) with factored k_inv
        wk_d = frf_mul(frf_mul(w_tail, w_xb_m, p7), frf_mul(hxq_m7, hqr_p7, p7), p7)
        nk_d_t = frf_mul(wk_d, m_r_fac_t, p7)
        ek_d_adj_t = frf_mul(pref_omvy, frf_mul(frf_mul(w_xb_m, frf_mul(hxq_m7, hqr_p7, p7), p7), tail_adj_inner, p7), p7)
        ek_d_rem_t = frf_add(
            frf_add(
                frf_mul(frf_mul(frf_mul(w_tail, w_xb_m, p7), frf_mul(hxq_m7, hqr_p5, p7), p7), frf_mul(u_bq_r2, frf_pow(sw_qr["B"][1], 2, nv, m_b, p7), p7), p7),
                frf_mul(wk_d, frf_mul(t_f, frf_pow(bq_over_r, 6, nv, m_b, p7), p7), p7),
                basis,
                nv,
                p7,
            ),
            frf_mul(pref_omvy, frf_mul(frf_mul(frf_mul(hr_m_xb, hcr_p_rem, p7), frf_mul(frf_mul(w_xb_m, frf_pow(sw_xq["Hm"], 5, nv, m_b, p7), p7), hqr_p7, p7), p7), frf_scale(frf_mul(t_f, frf_mul(xb_f, xb4_over_r6, p7), p7), 6, p7), p7), p7),
            basis,
            nv,
            p7,
        )
        ek_d_t = frf_sub(ek_d_rem_t, ek_d_adj_t, basis, nv, p7)
        verify_leaf_with_k(wk_d, nk_d_t, k_unit, ek_d_t, f_f, sup_f, t_f, basis, nv, p7)
        leaves.append((wk_d, k_inv, nk_d_t, ek_d_t))

        # (r, Xb-, XQ+, X_r-)
        wk_e_pre = frf_mul(w_tail, frf_mul(w_xb_m, hxq_p7, p7), p7)
        wk_e = frf_mul(wk_e_pre, hxr_m7, p7)
        nk_e = frf_mul(wk_e_pre, frf_mul(hxr_m5, m_r_x, p7), p7)
        ek_e_q = frf_sub(
            frf_mul(wk_e, u_bq_r2_m1_t, p7),
            frf_add(
                frf_mul(pref_omvy, frf_mul(frf_mul(w_xb_m, hxq_p7, p7), frf_mul(frf_mul(hcr_p7, hxr_m7, p7), d_r_6_q, p7), p7), p7),
                frf_mul(frf_mul(w_tail, hxr_m7, p7), frf_mul(u_bq_r2, rem_q_sub, p7), p7),
                basis,
                nv,
                p7,
            ),
            basis,
            nv,
            p7,
        )
        ek_e_tail = frf_mul(pref_omvy, frf_mul(frf_mul(frf_mul(w_xb_m, hxq_p7, p7), frf_mul(hr_m7, frf_mul(hxr_m5, frf_pow(sw_xr["B"][6], 2, nv, m_b, p7), p7), p7), p7), tail_cross_sum, p7), p7)
        ek_e_xb = frf_mul(wk_e, frf_scale(frf_mul(t4_f, frf_mul(xb_f, u_bq_r2, p7), p7), 6, p7), p7)
        ek_e = frf_add(frf_add(ek_e_q, ek_e_tail, basis, nv, p7), ek_e_xb, basis, nv, p7)
        verify_leaf_with_k(wk_e, nk_e, None, ek_e, f_f, sup_f, t_f, basis, nv, p7)
        leaves.append((wk_e, None, nk_e, ek_e))

        # (r, Xb-, XQ+, X_r+) with factored k_inv
        wk_f = frf_mul(wk_e_pre, hxr_p7, p7)
        nk_f_t = frf_mul(wk_f, m_r_fac_t, p7)
        ek_f_adj_t = frf_mul(pref_omvy, frf_mul(frf_mul(w_xb_m, frf_mul(hxq_p7, hxr_p7, p7), p7), tail_adj_inner, p7), p7)
        ek_f_q_t = frf_mul(
            w_tail,
            frf_mul(frf_mul(frf_pow(sw_xr["Hp"], 5, nv, m_b, p7), frf_mul(u_bq_r2, frf_pow(sw_xr["B"][1], 2, nv, m_b, p7), p7), p7), qwb_over_xb2_sq_with_wxbm, p7),
            p7,
        )
        ek_f_xb_t = frf_mul(
            frf_mul(wk_e_pre, frf_pow(sw_xr["Hp"], 5, nv, m_b, p7), p7),
            frf_scale(frf_mul(t5_f, frf_mul(xb_f, frf_mul(u_bq_r2, frf_pow(sw_xr["B"][1], 2, nv, m_b, p7), p7), p7), p7), 6, p7),
            p7,
        )
        ek_f_t_t = frf_mul(wk_f, frf_mul(t_f, frf_pow(bq_over_r, 6, nv, m_b, p7), p7), p7)
        ek_f_t = frf_sub(frf_add(frf_add(ek_f_q_t, ek_f_t_t, basis, nv, p7), ek_f_xb_t, basis, nv, p7), ek_f_adj_t, basis, nv, p7)
        verify_leaf_with_k(wk_f, nk_f_t, k_unit, ek_f_t, f_f, sup_f, t_f, basis, nv, p7)
        leaves.append((wk_f, k_inv, nk_f_t, ek_f_t))

    append_branch_leaves(True)
    append_branch_leaves(False)

    w_tin_grp = frf_add(frf_add(leaves[0][0], leaves[1][0], basis, nv, p7), frf_add(leaves[2][0], leaves[3][0], basis, nv, p7), basis, nv, p7)
    w_ty_grp = frf_add(frf_add(frf_add(leaves[4][0], leaves[5][0], basis, nv, p7), frf_add(leaves[6][0], leaves[7][0], basis, nv, p7), basis, nv, p7), frf_add(leaves[8][0], leaves[9][0], basis, nv, p7), basis, nv, p7)
    w_tz_grp = frf_add(frf_add(frf_add(leaves[10][0], leaves[11][0], basis, nv, p7), frf_add(leaves[12][0], leaves[13][0], basis, nv, p7), basis, nv, p7), frf_add(leaves[14][0], leaves[15][0], basis, nv, p7), basis, nv, p7)
    w_sum = frf_add(w_tin_grp, frf_add(w_ty_grp, w_tz_grp, basis, nv, p7), basis, nv, p7)
    w_xb_tot = frf_add(one_f, frf_mul(frf_from_mp(mp_pow(tv, 7, nv, p7), m_b), e_xb_cyc, p7), basis, nv, p7)
    assert frf_eq(w_sum, frf_mul(frf_sub(one_f, tb["e_cyc_raw"], basis, nv, p7), w_xb_tot, p7), basis, nv, p7)

    return {"f_m": f_m, "q_wb": q_wb, "basis": basis, "leaves": leaves, "e_xb_cyc": e_xb_cyc, "tb_cyc": tb["cyc_bases"], "sup_mp": sup_mp, "t_mp": tv}


# ==============================================================================
# PART 2: C2 NON-VANISHING CERTIFICATE & EXACT LAURENT SUITE (SUITES 1 & 2)
# ==============================================================================


def verify_c2_units_mod_p(p=7):
    """Exhaustively prove over F_p that all C2 unit denominators never vanish on O_{K*}."""
    for w in range(p):
        w2 = mod_p(w * w, p)
        w6 = mod_p(w2 * w2 * w2, p)
        assert mod_p(1 + 2 * w6, p) != 0
        assert mod_p(w6 + 2, p) != 0
        assert mod_p(1 + w2, p) != 0
        assert mod_p(1 - 3 * w2, p) != 0
    # Also check diagonal C2 units 1 + k mod 7 for 1 <= k <= p - 2:
    for k in range(1, p - 1):
        assert mod_p(1 + k, p) != 0
    # Also check cubic irreducible x^3 + 4x + 1 != 0 mod 7 (for n=1 benchmark):
    for x in range(p):
        x3 = mod_p(x * x * x, p)
        assert mod_p(x3 + 4 * x + 1, p) != 0


def make_laurent_point(exps, coeffs, p=7):
    """Build deterministic (t^{e_i} * (c0 + c1*t + c2*t^2 + ...)) series in F_p((t))."""
    out = [{0: 1, 1: 1, 2: 3}]  # var 0 = t (or t * unit? Always keep var 0 = exact uniformizer t!)
    out[0] = {1: 1}
    for idx in range(1, len(exps)):
        ei = exps[idx]
        c_tup = coeffs[idx]
        ser = {}
        for off in range(len(c_tup)):
            cv = mod_p(c_tup[off], p)
            if cv != 0:
                ser[ei + off] = cv
        assert len(ser) > 0 and l_val(ser) == ei
        out.append(ser)
    return out


def eval_master_laurent_point(master, f_key, ser_list, rel_prec=16, p=7):
    """
    Evaluate all basis elements, leaves (W_k, N_k, E_k), F, and sup on ser_list
    using O(rel_prec) relative-valuation arithmetic (fast across arbitrary +/- valuations).
    Checks:
      1) No poles: v(W_k) >= 0, v(N_k) >= 0, v(E_k) >= 0 for EVERY leaf k;
      2) Every leaf satisfies N_k * F == sup * (W_k + t * E_k) to rel_prec relative terms;
      3) sum(W_k) == 1 + O(t^7), v(N_tot) >= 0, v(F) <= v(sup), and v(N_tot) + v(F) == v(sup).
    """
    basis = master["basis"]
    f_poly = master[f_key]
    sup_poly = master["sup_mp"]
    f_r = mp_eval_laurent_rel(f_poly, ser_list, rel_prec + 20, p)
    sup_r = mp_eval_laurent_rel(sup_poly, ser_list, rel_prec + 20, p)
    v_f, v_sup = f_r[0], sup_r[0]
    assert len(f_r[1]) > 0 and len(sup_r[1]) > 0

    base_rel_prec = rel_prec + 24
    basis_rel = eval_basis_rel(basis, ser_list, base_rel_prec, p)

    w_tot_7 = {}
    n_tot_r = (1000000000, {})
    e_leaf_r = (1000000000, {})
    for wk_frf, k_inv, nk_t_frf, ek_t_frf in master["leaves"]:
        wk_r = eval_frf_laurent_rel(wk_frf, basis_rel, ser_list, rel_prec + 12, p)
        if k_inv is None:
            nk_r = eval_frf_laurent_rel(nk_t_frf, basis_rel, ser_list, rel_prec + 12, p)
            ek_r = eval_frf_laurent_rel(ek_t_frf, basis_rel, ser_list, rel_prec + 12, p)
        else:
            k_inv_r = eval_frf_laurent_rel(k_inv, basis_rel, ser_list, rel_prec + 14, p)
            assert k_inv_r[0] == 0
            nk_raw = eval_frf_laurent_rel(nk_t_frf, basis_rel, ser_list, rel_prec + 14, p)
            ek_raw = eval_frf_laurent_rel(ek_t_frf, basis_rel, ser_list, rel_prec + 14, p)
            nk_r = l_rel_mul(k_inv_r, nk_raw, rel_prec + 12, p)
            ek_r = l_rel_mul(k_inv_r, ek_raw, rel_prec + 12, p)
        assert wk_r[0] >= 0 and nk_r[0] >= 0 and ek_r[0] >= 0

        # Check leaf equation N_k * F == sup * (W_k + t * E_k):
        gap = 0
        if len(nk_r[1]) > 0:
            v_rhs_in = min(wk_r[0], 1 + ek_r[0])
            gap = (nk_r[0] + v_f - v_sup) - v_rhs_in
            if gap < 0:
                gap = 0
        if gap > 6:
            hi_p = rel_prec + gap + 20
            basis_hi = eval_basis_rel(basis, ser_list, hi_p + 12, p)
            wk_hi = eval_frf_laurent_rel(wk_frf, basis_hi, ser_list, hi_p, p)
            if k_inv is None:
                ek_hi = eval_frf_laurent_rel(ek_t_frf, basis_hi, ser_list, hi_p, p)
            else:
                k_inv_hi = eval_frf_laurent_rel(k_inv, basis_hi, ser_list, hi_p + 4, p)
                ek_hi = l_rel_mul(k_inv_hi, eval_frf_laurent_rel(ek_t_frf, basis_hi, ser_list, hi_p + 4, p), hi_p, p)
            rhs_in = l_rel_add(wk_hi, (ek_hi[0] + 1, ek_hi[1]), hi_p, p)
        else:
            rhs_in = l_rel_add(wk_r, (ek_r[0] + 1, ek_r[1]), rel_prec + 12, p)

        lhs = l_rel_mul(nk_r, f_r, rel_prec + 6, p)
        rhs = l_rel_mul(sup_r, rhs_in, rel_prec + 6, p)
        diff = l_rel_sub(lhs, rhs, rel_prec + 2, p)
        assert len(diff[1]) == 0 or diff[0] >= min(lhs[0], rhs[0]) + rel_prec - 2

        w_tot_7 = l_add(w_tot_7, l_rel_to_abs(wk_r, 7), p)
        n_tot_r = l_rel_add(n_tot_r, nk_r, rel_prec + 10, p)
        e_leaf_r = l_rel_add(e_leaf_r, ek_r, rel_prec + 10, p)

    assert l_val(w_tot_7) == 0 and w_tot_7[0] == 1 and len(w_tot_7) == 1
    assert n_tot_r[0] >= 0
    assert v_f <= v_sup

    # Verify global N_tot * F == sup * (1 + t * E_tot) when cyclic terms are present:
    if "cyc_bases" in master or "tb_cyc" in master:
        e_tot_r = e_leaf_r
        if "cyc_bases" in master:
            for t_pow, q_b in master["cyc_bases"]:
                qb_r = eval_frf_laurent_rel(q_b, basis_rel, ser_list, rel_prec + 10, p)
                assert qb_r[0] >= 0
                qb_7 = l_rel_pow_nonneg(qb_r, p, rel_prec + 10, p)
                e_tot_r = l_rel_sub(e_tot_r, (qb_7[0] + t_pow - 1, qb_7[1]), rel_prec + 10, p)
        if "tb_cyc" in master:
            exb_r = eval_frf_laurent_rel(master["e_xb_cyc"], basis_rel, ser_list, rel_prec + 10, p)
            assert exb_r[0] >= 0
            w_xb_r = l_rel_add((0, {0: 1}), (exb_r[0] + 7, exb_r[1]), rel_prec + 10, p)
            e_tot_r = l_rel_add(e_tot_r, (exb_r[0] + 6, exb_r[1]), rel_prec + 10, p)
            for t_pow, q_b in master["tb_cyc"]:
                qb_r = eval_frf_laurent_rel(q_b, basis_rel, ser_list, rel_prec + 10, p)
                assert qb_r[0] >= 0
                qb_7 = l_rel_pow_nonneg(qb_r, p, rel_prec + 10, p)
                prod_q = l_rel_mul(qb_7, w_xb_r, rel_prec + 10, p)
                e_tot_r = l_rel_sub(e_tot_r, (prod_q[0] + t_pow - 1, prod_q[1]), rel_prec + 10, p)
        assert e_tot_r[0] >= 0
        lhs_g = l_rel_mul(n_tot_r, f_r, rel_prec, p)
        rhs_g = l_rel_mul(sup_r, l_rel_add((0, {0: 1}), (e_tot_r[0] + 1, e_tot_r[1]), rel_prec + 4, p), rel_prec, p)
        diff_g = l_rel_sub(lhs_g, rhs_g, rel_prec - 2, p)
        assert len(diff_g[1]) == 0 or diff_g[0] >= min(lhs_g[0], rhs_g[0]) + rel_prec - 4

    v_nt = n_tot_r[0]
    assert v_nt + v_f == v_sup
    return v_f, v_sup, v_nt


def run_laurent_suite_for_master(name, master, f_key, cases, p=7, rel_prec=10):
    tight_count = 0
    for exps, coeffs in cases:
        ser_list = make_laurent_point(exps, coeffs, p)
        v_f, v_sup, v_nt = eval_master_laurent_point(master, f_key, ser_list, rel_prec, p)
        if v_f == v_sup:
            assert v_nt == 0
            tight_count = tight_count + 1
    assert tight_count >= 1
    print("  [Laurent]", name, "verified on", len(cases), "curves (tightness witnesses:", tight_count, ")", flush=True)


def run_raw_laurent_suite(name, master, f_raw, raw_basis_direct, to_straight_fn, raw_cases, p=7, rel_prec=10):
    """Evaluate directly on RAW polynomials f_raw(W,X,Y,Z) and RAW denominators raw_basis."""
    tight_count = 0
    for raw_ser in raw_cases:
        straight_ser = to_straight_fn(raw_ser)
        f_raw_r = mp_eval_laurent_rel(f_raw, raw_ser, rel_prec + 20, p)
        f_st_r = mp_eval_laurent_rel(master["f_m"], straight_ser, rel_prec + 20, p)
        assert f_raw_r[0] == f_st_r[0]
        diff_f = l_rel_sub(f_raw_r, f_st_r, rel_prec + 12, p)
        assert len(diff_f[1]) == 0 or diff_f[0] >= f_raw_r[0] + rel_prec + 8
        for r_fac in raw_basis_direct:
            rv, ru = mp_eval_laurent_rel(r_fac, raw_ser, rel_prec + 16, p)
            assert len(ru) > 0 and rv < 1000000000
        v_f, v_sup, v_nt = eval_master_laurent_point(master, "f_m", straight_ser, rel_prec, p)
        assert v_f == f_raw_r[0]
        if v_f == v_sup:
            assert v_nt == 0
            tight_count = tight_count + 1
    assert tight_count >= 1
    print("  [Raw-Laurent]", name, "verified on", len(raw_cases), "raw curves (tightness witnesses:", tight_count, ")", flush=True)


def gen_lcg_cases(nv, base_cases, count, seed, p=7):
    cases = list(base_cases)
    st = seed
    for _ in range(count):
        exps = [1]
        coeffs = [(0, 1)]
        for _vi in range(1, nv):
            st = (st * 1664525 + 1013904223) & 0xFFFFFFFF
            ev = ((st >> 16) & 7) - 3
            exps.append(ev)
            st = (st * 1664525 + 1013904223) & 0xFFFFFFFF
            c0 = mod_p((st >> 12) & 7, p)
            if c0 == 0:
                c0 = 1
            c1 = mod_p((st >> 16) & 7, p)
            c2 = mod_p((st >> 20) & 7, p)
            coeffs.append((c0, c1, c2))
        cases.append((exps, coeffs))
    return cases


def verify_raw_pullbacks_and_traps(m_t1, m_4a, m_4b, p7=7):
    """
    R33-G4-1: Blind shift recovery + exact bidirectional ring-automorphism pullback
    from raw F_{T1,7}, F_{G4a}, F_{G4b} + origin stall vs non-origin supremum + unbounded traps.
    Returns dict of raw polynomials, recovered shift maps, and pulled-back raw bases.
    """
    # 1. Raw F_{T1,7} (0:t, 1:b, 2:c, 3:W, 4:X, 5:Y, 6:Z) with U1 = X - Z^2, U2 = Y - X*Z:
    nv = 7
    tv, bv, cv, wv, xv, yv, zv = [mp_var(nv, i) for i in range(nv)]
    u1_t1_true = mp_sub(xv, mp_pow(zv, 2, nv, p7), p7)
    u2_t1_true = mp_sub(yv, mp_mul(xv, zv, p7), p7)
    b0_t1_raw = mp_add(
        mp_add(mp_mul(tv, mp_add(mp_pow(u1_t1_true, 2, nv, p7), mp_pow(u2_t1_true, 2, nv, p7), p7), p7), mp_scale(mp_pow(zv, 6, nv, p7), 3, p7), p7),
        mp_scale(mp_mul(mp_pow(tv, 2, nv, p7), mp_pow(cv, 6, nv, p7), p7), 3, p7),
        p7,
    )
    f_t1_raw = mp_sub(mp_pow(wv, 2, nv, p7), mp_mul(mp_pow(bv, 2, nv, p7), b0_t1_raw, p7), p7)
    # Blind recovery of U1 from [X^1] F_{T1,7} mod (Y=X*Z) and U2 from [Y^1] F_{T1,7}:
    d_y_t1 = mp_deriv(f_t1_raw, 5, p7)
    assert d_y_t1 == mp_scale(mp_mul(mp_mul(tv, mp_pow(bv, 2, nv, p7), p7), u2_t1_true, p7), 5, p7)
    f_t1_y0 = mp_subst(f_t1_raw, [tv, bv, cv, wv, xv, mp_mul(xv, zv, p7), zv], nv, p7)
    d_x_t1 = mp_deriv(f_t1_y0, 4, p7)
    assert d_x_t1 == mp_scale(mp_mul(mp_mul(tv, mp_pow(bv, 2, nv, p7), p7), u1_t1_true, p7), 5, p7)
    sub_t1_raw = [tv, bv, cv, wv, u1_t1_true, u2_t1_true, zv]
    sub_t1_inv = [tv, bv, cv, wv, mp_add(xv, mp_pow(zv, 2, nv, p7), p7), mp_add(yv, mp_mul(mp_add(xv, mp_pow(zv, 2, nv, p7), p7), zv, p7), p7), zv]
    assert mp_subst(sub_t1_raw[4], sub_t1_inv, nv, p7) == xv and mp_subst(sub_t1_raw[5], sub_t1_inv, nv, p7) == yv
    assert mp_subst(m_t1["f_m"], sub_t1_raw, nv, p7) == f_t1_raw
    assert mp_subst(f_t1_raw, sub_t1_inv, nv, p7) == m_t1["f_m"]
    raw_b_t1_part = [mp_subst(m_t1["basis"][idx], sub_t1_raw, nv, p7) for idx in (0, 1, 2, 7, 8, 9, 10, 11)]
    for idx_i, idx in enumerate((0, 1, 2, 7, 8, 9, 10, 11)):
        assert mp_subst(raw_b_t1_part[idx_i], sub_t1_inv, nv, p7) == m_t1["basis"][idx]

    # 2. Raw BOSS-R33-G4a (0:t, 1:b, 2:q, 3:W, 4:X, 5:Y, 6:Z):
    qv = cv
    one_m = mp_const(nv, 1, p7)
    u1_true = mp_sub(xv, mp_add(mp_pow(zv, 2, nv, p7), mp_add(mp_mul(bv, zv, p7), bv, p7), p7), p7)
    u2_true = mp_sub(yv, mp_add(mp_pow(zv, 3, nv, p7), mp_mul(bv, mp_pow(zv, 2, nv, p7), p7), p7), p7)
    u_extra = mp_add(one_m, mp_scale(mp_mul(tv, zv, p7), 5, p7), p7)
    f_g4a_raw = mp_sub(
        mp_pow(wv, 2, nv, p7),
        mp_mul(
            mp_pow(bv, 2, nv, p7),
            mp_add(
                mp_add(mp_mul(tv, mp_add(mp_pow(u1_true, 2, nv, p7), mp_pow(u2_true, 2, nv, p7), p7), p7), mp_scale(mp_mul(mp_pow(zv, 4, nv, p7), u_extra, p7), 3, p7), p7),
                mp_scale(mp_mul(mp_pow(tv, 2, nv, p7), mp_mul(mp_pow(bv, 4, nv, p7), mp_pow(qv, 4, nv, p7), p7), p7), 3, p7),
                p7,
            ),
            p7,
        ),
        p7,
    )
    cx2 = mp_hasse_deriv(mp_subst(f_g4a_raw, [tv, bv, qv, wv, xv, mp_const(nv, 0, p7), zv], nv, p7), 4, 2, p7)
    assert cx2 == mp_scale(mp_mul(tv, mp_pow(bv, 2, nv, p7), p7), p7 - 1, p7)
    d_x = mp_deriv(f_g4a_raw, 4, p7)
    d_y = mp_deriv(f_g4a_raw, 5, p7)
    assert d_x == mp_scale(mp_mul(mp_mul(tv, mp_pow(bv, 2, nv, p7), p7), u1_true, p7), 5, p7)
    assert d_y == mp_scale(mp_mul(mp_mul(tv, mp_pow(bv, 2, nv, p7), p7), u2_true, p7), 5, p7)
    sub_4a_raw = [tv, bv, qv, wv, u1_true, u2_true, zv]
    sub_4a_inv = [tv, bv, qv, wv, mp_add(xv, mp_add(mp_pow(zv, 2, nv, p7), mp_add(mp_mul(bv, zv, p7), bv, p7), p7), p7), mp_add(yv, mp_add(mp_pow(zv, 3, nv, p7), mp_mul(bv, mp_pow(zv, 2, nv, p7), p7), p7), p7), zv]
    assert mp_subst(sub_4a_raw[4], sub_4a_inv, nv, p7) == xv and mp_subst(sub_4a_raw[5], sub_4a_inv, nv, p7) == yv
    assert mp_subst(m_4a["f_m"], sub_4a_raw, nv, p7) == f_g4a_raw
    assert mp_subst(f_g4a_raw, sub_4a_inv, nv, p7) == m_4a["f_m"]
    raw_b_4a_part = [mp_subst(m_4a["basis"][idx], sub_4a_raw, nv, p7) for idx in (0, 1, 2, 7, 8, 9, 10, 11)]
    for idx_i, idx in enumerate((0, 1, 2, 7, 8, 9, 10, 11)):
        assert mp_subst(raw_b_4a_part[idx_i], sub_4a_inv, nv, p7) == m_4a["basis"][idx]
    # Unbounded Hensel trap G4a-4:
    ser_4a_trap = [{1: 1}, {1: 1}, {2: 1}, {}, {-2: 1, 0: 1, 1: 1}, {-3: 1, -1: 1}, {-1: 1}]
    w_lifted = hensel_lift_system([f_g4a_raw], [3], ser_4a_trap, [{-1: 2}], 6, 16, p7)[0]
    assert mp_eval_laurent(f_g4a_raw, [ser_4a_trap[0], ser_4a_trap[1], ser_4a_trap[2], w_lifted, ser_4a_trap[4], ser_4a_trap[5], ser_4a_trap[6]], 16, p7) == {}
    assert l_val(w_lifted) == -1

    # 3. Raw BOSS-R33-G4b (0:t, 1:b, 2:q, 3:X, 4:Y, 5:Z):
    nv6 = 6
    tv6, bv6, qv6, x6, y6, z6 = [mp_var(nv6, i) for i in range(nv6)]
    xb_true = mp_sub(x6, mp_add(bv6, mp_add(mp_mul(bv6, y6, p7), mp_mul(bv6, z6, p7), p7), p7), p7)
    yb_true = mp_sub(y6, mp_mul(mp_pow(bv6, 2, nv6, p7), z6, p7), p7)
    q_wb_raw = mp_sub(mp_pow(xb_true, 2, nv6, p7), mp_mul(mp_pow(yb_true, 2, nv6, p7), z6, p7), p7)
    f_g4b_raw = mp_add(
        mp_add(mp_pow(q_wb_raw, 2, nv6, p7), mp_mul(mp_pow(tv6, 3, nv6, p7), mp_add(mp_pow(yb_true, 6, nv6, p7), mp_scale(mp_pow(z6, 6, nv6, p7), 2, p7), p7), p7), p7),
        mp_add(mp_scale(mp_mul(mp_pow(tv6, 5, nv6, p7), mp_pow(xb_true, 5, nv6, p7), p7), 6, p7), mp_mul(mp_pow(tv6, 5, nv6, p7), mp_mul(mp_pow(bv6, 6, nv6, p7), mp_pow(qv6, 6, nv6, p7), p7), p7), p7),
        p7,
    )
    f_mod_t3 = {m: c for m, c in f_g4b_raw.items() if m[0] < 3}
    cx3 = mp_subst(mp_hasse_deriv(f_mod_t3, 3, 3, p7), [tv6, bv6, qv6, mp_const(nv6, 0, p7), y6, z6], nv6, p7)
    xb_shift = mp_scale(cx3, inv_mod_p(p7 - 4, p7), p7)
    assert mp_sub(x6, xb_shift, p7) == xb_true
    f_in_xb = mp_subst(f_mod_t3, [tv6, bv6, qv6, mp_add(x6, xb_shift, p7), y6, z6], nv6, p7)
    cx2_coeff = mp_subst(mp_hasse_deriv(f_in_xb, 3, 2, p7), [tv6, bv6, qv6, mp_const(nv6, 0, p7), y6, z6], nv6, p7)
    assert cx2_coeff == mp_scale(mp_mul(mp_pow(yb_true, 2, nv6, p7), z6, p7), p7 - 2, p7)
    sub_4b_raw = [tv6, bv6, qv6, xb_true, yb_true, z6]
    yb_inv = mp_add(y6, mp_mul(mp_pow(bv6, 2, nv6, p7), z6, p7), p7)
    xb_inv = mp_add(x6, mp_add(bv6, mp_add(mp_mul(bv6, yb_inv, p7), mp_mul(bv6, z6, p7), p7), p7), p7)
    sub_4b_inv = [tv6, bv6, qv6, xb_inv, yb_inv, z6]
    assert mp_subst(sub_4b_raw[3], sub_4b_inv, nv6, p7) == x6 and mp_subst(sub_4b_raw[4], sub_4b_inv, nv6, p7) == y6
    assert mp_subst(m_4b["f_m"], sub_4b_raw, nv6, p7) == f_g4b_raw
    assert mp_subst(f_g4b_raw, sub_4b_inv, nv6, p7) == m_4b["f_m"]
    raw_b_4b = [mp_subst(bi, sub_4b_raw, nv6, p7) for bi in m_4b["basis"]]
    for idx, rb_i in enumerate(raw_b_4b):
        assert mp_subst(rb_i, sub_4b_inv, nv6, p7) == m_4b["basis"][idx]
    # Unbounded Hensel trap G4b-4:
    ser_4b_trap = [{1: 1}, {1: 1}, {2: 1}, {}, {25: 1}, {23: 1}]
    x_lifted = hensel_lift_system([f_g4b_raw], [3], ser_4b_trap, [{-5: 1, 1: 1}], 8, 36, p7)[0]
    assert mp_eval_laurent(f_g4b_raw, [ser_4b_trap[0], ser_4b_trap[1], ser_4b_trap[2], x_lifted, ser_4b_trap[4], ser_4b_trap[5]], 12, p7) == {}
    assert l_val(x_lifted) == -5
    # Origin stall vs non-origin supremum:
    v_4a_orig, _ = mp_eval_laurent_rel(f_g4a_raw, [{1: 1}, {1: 1}, {2: 1}, {}, {}, {}, {}], 12, p7)
    v_4a_sup, _ = mp_eval_laurent_rel(f_g4a_raw, [{1: 1}, {1: 1}, {2: 1}, {}, {1: 1}, {}, {}], 20, p7)
    assert v_4a_orig == 5 and v_4a_sup == 16
    v_4b_orig, _ = mp_eval_laurent_rel(f_g4b_raw, [{1: 1}, {1: 1}, {2: 1}, {}, {}, {}], 12, p7)
    v_4b_sup, _ = mp_eval_laurent_rel(f_g4b_raw, [{1: 1}, {1: 1}, {2: 1}, {1: 1}, {}, {}], 28, p7)
    assert v_4b_orig == 4 and v_4b_sup == 23
    print("  [Raw-Pullback+Trap] F_{T1,7}, G4a-1..4 & G4b-1..4 bidirectional ring pullbacks, raw bases, and traps verified!", flush=True)
    return {
        "f_t1_raw": f_t1_raw,
        "raw_b_t1_part": raw_b_t1_part,
        "f_g4a_raw": f_g4a_raw,
        "raw_b_4a_part": raw_b_4a_part,
        "f_g4b_raw": f_g4b_raw,
        "raw_b_4b": raw_b_4b,
    }


def gen_lcg_bounded(nv, base_cases, count, seed, p=7):
    """Generate Bounded-O_{K*}^n (v(b)>=1, v(q)>=1, v_spatial>=0) curves."""
    cases = list(base_cases)
    st = seed
    for _ in range(count):
        exps = [1]
        coeffs = [(0, 1)]
        for vi in range(1, nv):
            st = (st * 1664525 + 1013904223) & 0xFFFFFFFF
            ev = ((st >> 16) & 3) + (1 if vi <= 2 else 0)
            exps.append(ev)
            st = (st * 1664525 + 1013904223) & 0xFFFFFFFF
            c0 = mod_p((st >> 12) & 7, p)
            if c0 == 0:
                c0 = 1
            c1 = mod_p((st >> 16) & 7, p)
            c2 = mod_p((st >> 20) & 7, p)
            coeffs.append((c0, c1, c2))
        cases.append((exps, coeffs))
    return cases


def run_suites_1_and_2(m_t2, m_t1, m_4a, m_4b):
    print("Running Suite 0 (C2 unit non-vanishing) & Suites 1-2 (Raw pullback + raw/straight Laurent suites)...", flush=True)
    p7 = 7
    verify_c2_units_mod_p(p7)
    raw_info = verify_raw_pullbacks_and_traps(m_t1, m_4a, m_4b, p7)

    # Suite 1a: F_{T2,7} (t, c, X, Y, Z) - global on (K*)^3
    t2_base = [
        ([1, 0, 0, 0, 0], [(0, 1), (1,), (1,), (1,), (1,)]),
        ([1, 0, 1, 1, 1], [(0, 1), (2,), (1, 1), (1,), (1,)]),
        ([1, 0, 2, 1, 1], [(0, 1), (3,), (1, 2), (2, 1), (4, 3)]),
        ([1, -2, -3, -2, -2], [(0, 1), (1, 3), (2, 1), (1, 1), (1, 2)]),
        ([1, 0, 1, 0, 2], [(0, 1), (5,), (1, 4, 2), (1, 1), (1, 3)]),
        ([1, 2, 4, 3, 2], [(0, 1), (2, 1), (3,), (1, 5), (2, 4)]),
        ([1, -4, -5, -4, -3], [(0, 1), (4,), (3, 2), (2, 1), (5,)]),
    ]
    run_laurent_suite_for_master("F_{T2,7}", m_t2, "f", gen_lcg_cases(5, t2_base, 3, 101), p7)

    # Suite 1b: F_{T1,7} raw (t, b, c, W, X, Y, Z) -> U1 = X - Z^2, U2 = Y - X*Z:
    def t1_to_straight(rs):
        t_s, b_s, c_s, w_s, x_s, y_s, z_s = rs
        u1_s = l_trim(l_sub(x_s, l_pow_nonneg(z_s, 2, 64, p7), p7), p7)
        u2_s = l_trim(l_sub(y_s, l_mul(x_s, z_s, 64, p7), p7), p7)
        return [t_s, b_s, c_s, w_s, u1_s, u2_s, z_s]

    t1_raw_cases = [
        [{1: 1}, {1: 1}, {1: 1}, {}, {}, {}, {}],                                                          # exact raw (0,0,0,0)
        make_laurent_point([1, 1, 2, 1, 1, 0, 0], [(0, 1), (2,), (3,), (1,), (1,), (1,), (1,)], p7),       # (t, 1, 1, 1)
        make_laurent_point([1, 0, 0, 2, 2, 3, 1], [(0, 1), (2,), (3,), (1,), (1,), (2,), (1,)], p7),       # tight at v(sup)=2
        make_laurent_point([1, -1, -1, -2, -2, -3, -1], [(0, 1), (3,), (2,), (1,), (2,), (3,), (1,)], p7), # negative vals
        make_laurent_point([1, 0, 0, 0, 0, 0, 0], [(0, 1), (1,), (2,), (1,), (1,), (1,), (1,)], p7),       # (1,1,1,1)
    ]
    for exps, coeffs in gen_lcg_cases(7, [], 3, 202, p7):
        t1_raw_cases.append(make_laurent_point(exps, coeffs, p7))
    run_raw_laurent_suite("F_{T1,7}", m_t1, raw_info["f_t1_raw"], raw_info["raw_b_t1_part"], t1_to_straight, t1_raw_cases, p7)

    # Suite 2a: BOSS-R33-G4a raw (t, b, q, W, X, Y, Z) -> U1 = X - Z^2 - b*Z - b, U2 = Y - Z^3 - b*Z^2:
    def g4a_to_straight(rs):
        t_s, b_s, q_s, w_s, x_s, y_s, z_s = rs
        z2 = l_pow_nonneg(z_s, 2, 64, p7)
        z3 = l_pow_nonneg(z_s, 3, 64, p7)
        bz = l_mul(b_s, z_s, 64, p7)
        bz2 = l_mul(b_s, z2, 64, p7)
        u1_s = l_trim(l_sub(x_s, l_add(z2, l_add(bz, b_s, p7), p7), p7), p7)
        u2_s = l_trim(l_sub(y_s, l_add(z3, bz2, p7), p7), p7)
        return [t_s, b_s, q_s, w_s, u1_s, u2_s, z_s]

    g4a_raw_cases = [
        [{1: 1}, {1: 1}, {2: 1}, {}, {}, {}, {}],                                   # exact raw (0,0,0,0) -> origin stall 4*r1+1 = 5
        [{1: 1}, {1: 1}, {2: 1}, {}, {1: 1}, {}, {}],                               # exact raw (0,b,0,0) -> tight sup 6*r1+4*r2+2 = 16
        [{1: 1}, {1: 1}, {2: 1}, {}, {1: 1}, {0: 1}, {0: 1}],                       # exact raw (0,t,1,1)
        [{1: 1}, {1: 1}, {2: 1}, {1: 1}, {0: 1}, {0: 1}, {0: 1}],                   # exact raw (t,1,1,1)
        [{1: 1}, {1: 1}, {2: 1}, {0: 1}, {0: 1}, {0: 1}, {0: 1}],                   # exact raw (1,1,1,1)
        [{1: 1}, {1: 1}, {2: 1}, {3: 1}, {1: 1, 2: 2}, {2: 1, 3: 1}, {1: 1}],       # raw shifted twisted cubic
        [{1: 1}, {2: 2, 3: 3}, {9: 4, 11: 5}, {}, {2: 2, 3: 3}, {}, {}],            # Rank-3 (2,9) non-monic exact raw (0,b,0,0) tight=50!
    ]
    for exps, coeffs in gen_lcg_bounded(7, [], 3, 303, p7):
        g4a_raw_cases.append(make_laurent_point(exps, coeffs, p7))
    run_raw_laurent_suite("BOSS-R33-G4a", m_4a, raw_info["f_g4a_raw"], raw_info["raw_b_4a_part"], g4a_to_straight, g4a_raw_cases, p7)

    # Suite 2b: BOSS-R33-G4b raw (t, b, q, X, Y, Z) -> Xb = X - b - b*Y - b*Z, Yb = Y - b^2*Z:
    def g4b_to_straight(rs):
        t_s, b_s, q_s, x_s, y_s, z_s = rs
        b2z = l_mul(l_pow_nonneg(b_s, 2, 64, p7), z_s, 64, p7)
        yb_s = l_trim(l_sub(y_s, b2z, p7), p7)
        by_p_bz = l_add(l_mul(b_s, y_s, p7), l_mul(b_s, z_s, p7), p7)
        xb_s = l_trim(l_sub(x_s, l_add(b_s, by_p_bz, p7), p7), p7)
        return [t_s, b_s, q_s, xb_s, yb_s, z_s]

    g4b_raw_cases = [
        [{1: 1}, {1: 1}, {2: 1}, {}, {}, {}],                                       # exact raw (0,0,0) -> origin stall 4*r1 = 4
        [{1: 1}, {1: 1}, {2: 1}, {1: 1}, {}, {}],                                   # exact raw (b,0,0) -> tight sup 6*r1+6*r2+5 = 23
        [{1: 1}, {1: 1}, {2: 1}, {1: 1, 3: 3, 5: 1}, {2: 1, 4: 1}, {2: 1}],         # raw slope 1/2 double curve (Xb=t^3, Yb=t^2, Z=t^2)
        [{1: 1}, {1: 1}, {2: 1}, {1: 1}, {0: 1}, {0: 1}],                           # exact raw (t,1,1)
        [{1: 1}, {1: 1}, {2: 1}, {0: 1}, {0: 1}, {0: 1}],                           # exact raw (1,1,1)
        [{1: 1}, {2: 2, 3: 3}, {9: 4, 11: 5}, {2: 2, 3: 3}, {}, {}],                # Rank-3 (2,9) non-monic exact raw (b,0,0) tight=71!
    ]
    for exps, coeffs in gen_lcg_bounded(6, [], 3, 404, p7):
        g4b_raw_cases.append(make_laurent_point(exps, coeffs, p7))
    run_raw_laurent_suite("BOSS-R33-G4b", m_4b, raw_info["f_g4b_raw"], raw_info["raw_b_4b"], g4b_to_straight, g4b_raw_cases, p7)


# ==============================================================================
# PART 3: TAME MAX-CONTACT (d < p), OBS MC-DEGRAISE (d = p), ALL-n COMPILER,
#         AND PSI_BOX^{div(m)} BOUNDS (SUITES 3 & 4)
# ==============================================================================


def verify_suite_3_tame_mc_and_obs_degraise():
    print("Running Suite 3 (Tame Tschirnhaus d < p, Obs MC-DegRaise d = p, Sylvester-Bezout & Hensel)...", flush=True)

    # 3A. Exact symbolic Tame Tschirnhaus annihilation for all p in {3,5,7,11} and 2 <= d < p:
    for p in (3, 5, 7, 11):
        for d in range(2, p):
            # Variables: 0:X, 1..d: a_1..a_d
            nv = d + 1
            xv = mp_var(nv, 0)
            f_poly = mp_pow(xv, d, nv, p)
            for j in range(1, d + 1):
                f_poly = mp_add(f_poly, mp_mul(mp_var(nv, j), mp_pow(xv, d - j, nv, p), p), p)
            # Tame shift X_old = X_new - d^{-1} * a_1:
            inv_d = inv_mod_p(d, p)
            shift_sub = [mp_sub(xv, mp_scale(mp_var(nv, 1), inv_d, p), p)] + [mp_var(nv, j) for j in range(1, d + 1)]
            f_shifted = mp_subst(f_poly, shift_sub, nv, p)
            # Hasse-Schmidt derivative of order d-1 is d*X_new (zero X_new^{d-1} coefficient!):
            hs_dm1 = mp_hasse_deriv(f_shifted, 0, d - 1, p)
            assert hs_dm1 == mp_scale(xv, d, p)
            # While leading HS derivative of order d is identically 1:
            assert mp_hasse_deriv(f_shifted, 0, d, p) == mp_const(nv, 1, p)

    # 3B. Exact Obs MC-DegRaise obstruction witnesses at d = p for p in {2, 3, 5, 7}:
    for p in (2, 3, 5, 7):
        # Variables: 0:t, 1:X, 2:Y, 3:Z, 4:c0, 5:c1, 6:c2 (arbitrary shift phi = c0*Y + c1*t*Y + c2*Z)
        nv = 7
        tv, xv, yv, zv, c0v, c1v, c2v = [mp_var(nv, i) for i in range(nv)]
        f_wild = mp_add(
            mp_add(mp_pow(xv, p, nv, p), mp_mul(mp_mul(tv, yv, p), mp_pow(xv, p - 1, nv, p), p), p),
            mp_pow(zv, p + 1, nv, p),
            p,
        )
        phi = mp_add(mp_add(mp_mul(c0v, yv, p), mp_mul(mp_mul(c1v, tv, p), yv, p), p), mp_mul(c2v, zv, p), p)
        subs = [tv, mp_add(xv, phi, p), yv, zv, c0v, c1v, c2v]
        f_wild_shifted = mp_subst(f_wild, subs, nv, p)
        # Delta^{(p-1)}_X F_wild(X + phi) == t * Y != 0 identically for ANY c0, c1, c2!
        hs_pm1 = mp_hasse_deriv(f_wild_shifted, 1, p - 1, p)
        assert hs_pm1 == mp_mul(tv, yv, p) and len(hs_pm1) > 0
        # Also pure Frobenius X^p - t*Y^p*Z has dF/dX == 0 identically (Sylvester resultant fails):
        f_frob = mp_sub(mp_pow(xv, p, nv, p), mp_mul(tv, mp_mul(mp_pow(yv, p, nv, p), zv, p), p), p)
        assert len(mp_deriv(f_frob, 1, p)) == 0

    # 3B-ii. Exact Obs MC-DegRaise-Curved (nonlinear Tschirnhaus pushes deg < p coefficient ideal to deg' > p):
    # At p=5: F = X^3 + 3*(Y^2 + Z^2)*X^2 + t^2*W^4 has spatial deg 4 < 5,
    # yet Tschirnhaus U = X + (Y^2 + Z^2) yields B0 = 2*(Y^2 + Z^2)^3 + t^2*W^4 of spatial deg 6 > 5!
    p5 = 5
    nv_c = 5  # 0:t, 1:X, 2:Y, 3:Z, 4:W
    tc5, xc5, yc5, zc5, wc5 = [mp_var(nv_c, i) for i in range(nv_c)]
    psi5 = mp_add(mp_pow(yc5, 2, nv_c, p5), mp_pow(zc5, 2, nv_c, p5), p5)
    f_curv5 = mp_add(
        mp_add(mp_pow(xc5, 3, nv_c, p5), mp_scale(mp_mul(psi5, mp_pow(xc5, 2, nv_c, p5), p5), 3, p5), p5),
        mp_mul(mp_pow(tc5, 2, nv_c, p5), mp_pow(wc5, 4, nv_c, p5), p5),
        p5,
    )
    deg_raw5 = max(m[1] + m[2] + m[3] + m[4] for m in f_curv5)
    assert deg_raw5 == 4 and deg_raw5 < p5
    f_curv5_shift = mp_subst(f_curv5, [tc5, mp_sub(xc5, psi5, p5), yc5, zc5, wc5], nv_c, p5)
    assert mp_hasse_deriv(f_curv5_shift, 1, 2, p5) == mp_scale(xc5, 3, p5)
    deg_after5 = max(m[1] + m[2] + m[3] + m[4] for m in f_curv5_shift)
    assert deg_after5 == 6 and deg_after5 > p5
    # At p=7: F = X^3 + 3*(Y^2*Z + W^3)*X^2 + t^3*Z^4 has spatial deg 5 < 7 -> B0 hits spatial deg 9 > 7!
    p7 = 7
    tc7, xc7, yc7, zc7, wc7 = [mp_var(nv_c, i) for i in range(nv_c)]
    psi7 = mp_add(mp_mul(mp_pow(yc7, 2, nv_c, p7), zc7, p7), mp_pow(wc7, 3, nv_c, p7), p7)
    f_curv7 = mp_add(
        mp_add(mp_pow(xc7, 3, nv_c, p7), mp_scale(mp_mul(psi7, mp_pow(xc7, 2, nv_c, p7), p7), 3, p7), p7),
        mp_mul(mp_pow(tc7, 3, nv_c, p7), mp_pow(zc7, 4, nv_c, p7), p7),
        p7,
    )
    deg_raw7 = max(m[1] + m[2] + m[3] + m[4] for m in f_curv7)
    assert deg_raw7 == 5 and deg_raw7 < p7
    f_curv7_shift = mp_subst(f_curv7, [tc7, mp_sub(xc7, psi7, p7), yc7, zc7, wc7], nv_c, p7)
    assert mp_hasse_deriv(f_curv7_shift, 1, 2, p7) == mp_scale(xc7, 3, p7)
    deg_after7 = max(m[1] + m[2] + m[3] + m[4] for m in f_curv7_shift)
    assert deg_after7 == 9 and deg_after7 > p7

    # 3C. Exact Sylvester-Bezout & Hensel verification for tame d=3 and d=4 over p=7:
    p7 = 7
    nv = 4  # 0:t, 1:c, 2:X, 3:Y
    tv, cv, xv, yv = [mp_var(nv, i) for i in range(nv)]
    f3 = mp_add(
        mp_add(mp_pow(xv, 3, nv, p7), mp_scale(mp_mul(xv, mp_pow(yv, 2, nv, p7), p7), 2, p7), p7),
        mp_add(mp_mul(tv, mp_pow(yv, 4, nv, p7), p7), mp_mul(mp_pow(tv, 2, nv, p7), mp_pow(cv, 5, nv, p7), p7), p7),
        p7,
    )
    df3 = mp_deriv(f3, 2, p7)
    res3, u3, v3 = mp_sylvester_bezout(f3, df3, 2, nv, p7)
    assert len(res3) > 0
    assert mp_add(mp_mul(u3, f3, p7), mp_mul(v3, df3, p7), p7) == res3

    # Hensel lift simple root X(t) of tame quartic F_4(X) = X^4 + 3*t*X^2 + 2*X + 4*t mod 7 (at t=0: X^4 + 2X = X(X^3+2), simple root X=0!):
    f4_1d = mp_add(
        mp_add(mp_pow(xv, 4, nv, p7), mp_scale(mp_mul(tv, mp_pow(xv, 2, nv, p7), p7), 3, p7), p7),
        mp_add(mp_scale(xv, 2, p7), mp_scale(tv, 4, p7), p7),
        p7,
    )
    lifted = hensel_lift_system([f4_1d], [2], [{1: 1}, {0: 1}, {}, {0: 1}], [{}], 6, 16, p7)[0]
    val_lifted = mp_eval_laurent(f4_1d, [{1: 1}, {0: 1}, lifted, {0: 1}], 16, p7)
    assert val_lifted == {} and l_val(lifted) == 1
    print("  Suite 3 OK: Tame Tschirnhaus (p=3,5,7,11), Obs MC-DegRaise (p=2,3,5,7), Sylvester-Bezout & Hensel verified!", flush=True)


def compile_verify_c7_diagonal_sum(m, nv, t_mp, x_mps, basis, slot_start, p7=7):
    """
    Constructive All-n Tame Diagonal Compiler for S = sum_{r=0}^{m-1} X_r^6 over F_7 (1 <= m <= 6):
      Produces m active leaves (W_r, K_r_inv, N_{r,tilde}, E_{r,tilde}, sup_r = X_r^6),
      using C(m, 2) C4 switches and (m-1) C2 units, with exact frf_eq on EVERY leaf
      and exact partition of unity sum_{r=0}^{m-1} W_r == 1!
    """
    assert 1 <= m <= p7 - 1
    m_b = len(basis)
    one_f = frf_from_mp(mp_const(nv, 1, p7), m_b)
    t_f = frf_from_mp(t_mp, m_b)
    t5_f = frf_from_mp(mp_pow(t_mp, 5, nv, p7), m_b)

    if m == 1:
        x0_6 = mp_pow(x_mps[0], 6, nv, p7)
        return {
            "s_poly": x0_6,
            "leaves": [(one_f, None, one_f, frf_from_mp({}, m_b), one_f, x0_6)],
            "used_slots": 0,
        }

    # Allocate C4 switches for all pairs (a < b):
    sw = {}
    cur_slot = slot_start
    for a in range(m):
        for b in range(a + 1, m):
            s_ab = c4_switch_frf(x_mps[a], x_mps[b], t_mp, m_b, cur_slot, p7)
            basis[cur_slot] = s_ab["D"]
            sw[(a, b)] = s_ab
            cur_slot = cur_slot + 1

    # Allocate C2 units K_r = 1 + sum_{b=r+1}^{m-1} H_{rb-} * B_{rb,6}^6 for r = 0..m-2:
    k_units = []
    k_invs = []
    for r in range(m - 1):
        # In terms of common denominator prod_{b>r} D_{rb}^7:
        # K_r = 1 + sum_{b>r} (X_r^7 / D_{rb}) * (X_r^6 X_b / D_{rb})^6 = 1 + sum_{b>r} X_r^{43} X_b^6 / D_{rb}^7
        k_r_frf = one_f
        for b in range(r + 1, m):
            term_rb = frf_mul(sw[(r, b)]["Hm"], frf_pow(sw[(r, b)]["B"][6], 6, nv, m_b, p7), p7)
            k_r_frf = frf_add(k_r_frf, term_rb, basis, nv, p7)
        # Put K_r numerator directly into basis[cur_slot]:
        basis[cur_slot] = k_r_frf[0]
        k_r_inv = (basis_pow_prod(basis, k_r_frf[1], nv, p7), tuple(1 if i == cur_slot else 0 for i in range(m_b)))
        assert frf_eq(frf_mul(k_r_inv, k_r_frf, p7), one_f, basis, nv, p7)
        k_units.append(k_r_frf)
        k_invs.append(k_r_inv)
        cur_slot = cur_slot + 1

    s_poly = mp_const(nv, 0, p7)
    for x_mp in x_mps:
        s_poly = mp_add(s_poly, mp_pow(x_mp, 6, nv, p7), p7)
    s_f = frf_from_mp(s_poly, m_b)

    # Inductive tournament weights:
    # At step r = 0..m-2: w_win_r = prod_{b=r+1}^{m-1} H_{rb-}^7.
    # Remaining prefix weight after step r: rem_pref_{r+1} = rem_pref_r * (1 - w_win_r)
    # where (1 - w_win_r) = sum_{j=r+1}^{m-1} (prod_{u=r+1}^{j-1} H_{ru-}^7) * H_{rj+}^7.
    leaves = []
    rem_pref = one_f
    # Keep track of algebraic decompositions of rem_pref * X_a^6 for a < r!
    # Wait: for a < r, on leaf r (where X_r dominates all j > r),
    # 1 - w_win_a = sum_{j=a+1}^{m-1} pref_{a,j} * H_{aj+}^7.
    # For j == r: H_{ar+}^7 * X_a^6 = t^6 * X_r^6 * H_{ar+} * B_{ar,1}^6!
    # For j > r:  H_{aj+}^7 * X_a^6 = t^6 * X_j^6 * H_{aj+} * B_{aj,1}^6, and X_j^6 * H_{rj-}^6 = X_r^6 * B_{rj,6}^6!
    # For j < r (a < j < r): remember H_{ja+}^7 or in step j, X_j ALREADY lost to some s > j!
    # EVEN CLEANER: represent rem_pref_r * (sum_{a < r} X_a^6) inductively in O(1)!
    # Notice: rem_pref_r = prod_{a=0}^{r-1} (1 - w_win_a), and at step a,
    # (1 - w_win_a) * X_a^6 = t^6 * sum_{j=a+1}^{m-1} (prod_{u=a+1}^{j-1} H_{au-}^7) * H_{aj+} * B_{aj,1}^6 * X_j^6!
    # So AT EVERY STEP r, maintaining `rem_sum_coeffs[j]` = coefficient of X_j^6 in rem_pref_r * (sum_{a<r} X_a^6) / t^6
    # gives EXACT linear combinations in {X_r^6, ..., X_{m-1}^6} with ZERO denominators beyond step r!!
    rem_coeff = [frf_from_mp({}, m_b) for _ in range(m)]  # invariant: rem_pref * (sum_{a<r} X_a^6) == t^6 * sum_{j>=r} rem_coeff[j] * X_j^6

    for r in range(m):
        if r < m - 1:
            w_win_r = one_f
            for b in range(r + 1, m):
                w_win_r = frf_mul(w_win_r, frf_pow(sw[(r, b)]["Hm"], 7, nv, m_b, p7), p7)
            w_r = frf_mul(rem_pref, w_win_r, p7)
            k_unit_r = k_units[r]
            k_inv_r = k_invs[r]
            # Verify (w_win_r * (sum_{b>=r} X_b^6)) / X_r^6 = w_win_r * k_unit_r + t * err_win_r!
            # Wait: for each b > r, H_{rb-}^7 * X_b^6 = X_r^6 * H_{rb-} * B_{rb,6}^6.
            # Difference from w_win_r * H_{rb-} * B_{rb,6}^6:
            # H_{rb-} * B_{rb,6}^6 * (prod_{u != b, u>r} H_{ru-}^7) * (1 - H_{rb-}^7)
            # AND 1 - H_{rb-}^7 = H_{rb+} * sum_{i=0}^6 H_{rb-}^i = t * B_{rb,6} * B_{rb,1} * ...?
            # Careful: in H_{rb-} * B_{rb,6}^6 * (1 - H_{rb-}^7) = B_{rb,6}^6 * (H_{rb-} * H_{rb+}) * sum_{i=0}^6 H_{rb-}^i
            # = t * B_{rb,6}^7 * B_{rb,1} * sum_{i=0}^6 H_{rb-}^i!
            err_tail_r = frf_from_mp({}, m_b)
            for b in range(r + 1, m):
                other_hm7 = one_f
                for u in range(r + 1, m):
                    if u != b:
                        other_hm7 = frf_mul(other_hm7, frf_pow(sw[(r, u)]["Hm"], 7, nv, m_b, p7), p7)
                sum_hi = frf_from_mp({}, m_b)
                for ii in range(p7):
                    sum_hi = frf_add(sum_hi, frf_pow(sw[(r, b)]["Hm"], ii, nv, m_b, p7), basis, nv, p7)
                term_b = frf_mul(
                    other_hm7,
                    frf_mul(frf_pow(sw[(r, b)]["B"][6], 7, nv, m_b, p7), frf_mul(sw[(r, b)]["B"][1], sum_hi, p7), p7),
                    p7,
                )
                err_tail_r = frf_add(err_tail_r, term_b, basis, nv, p7)
            err_win_r = frf_mul(rem_pref, err_tail_r, p7)
            # Also fold rem_coeff[j] for j >= r into e_r_tilde:
            # t^6 * w_win_r * sum_{j>=r} rem_coeff[j] * X_j^6 / X_r^6 = t^6 * [ w_win_r * rem_coeff[r] + sum_{j>r} (prod_{u!=j} H_{ru-}^7) * H_{rj-} * B_{rj,6}^6 * rem_coeff[j] ]
            rem_part = frf_mul(w_win_r, rem_coeff[r], p7)
            for j in range(r + 1, m):
                other_hm7 = one_f
                for u in range(r + 1, m):
                    if u != j:
                        other_hm7 = frf_mul(other_hm7, frf_pow(sw[(r, u)]["Hm"], 7, nv, m_b, p7), p7)
                rj_fac = frf_mul(other_hm7, frf_mul(sw[(r, j)]["Hm"], frf_pow(sw[(r, j)]["B"][6], 6, nv, m_b, p7), p7), p7)
                rem_part = frf_add(rem_part, frf_mul(rj_fac, rem_coeff[j], p7), basis, nv, p7)
            e_r_tilde = frf_add(err_win_r, frf_mul(t5_f, rem_part, p7), basis, nv, p7)
            n_r_tilde = w_r
            sup_r = mp_pow(x_mps[r], 6, nv, p7)
            verify_leaf_with_k(w_r, n_r_tilde, k_unit_r, e_r_tilde, s_f, frf_from_mp(sup_r, m_b), t_f, basis, nv, p7)
            leaves.append((w_r, k_inv_r, n_r_tilde, e_r_tilde, k_unit_r, sup_r))

            # Advance rem_pref -> rem_pref * (1 - w_win_r) and update rem_coeff for j > r:
            om_w_win = frf_sub(one_f, w_win_r, basis, nv, p7)
            new_rem_coeff = [frf_from_mp({}, m_b) for _ in range(m)]
            for j in range(r + 1, m):
                new_rem_coeff[j] = frf_mul(om_w_win, rem_coeff[j], p7)
            # Contribution from (1 - w_win_r) * (rem_coeff[r] * t^6 + 1?) * X_r^6:
            # Remember: rem_pref * X_r^6 + rem_pref * t^6 * rem_coeff[r] * X_r^6 = rem_pref * (1 + t^6 * rem_coeff[r]) * X_r^6!
            # Wait: (1 - w_win_r) * X_r^6 = t^6 * sum_{j=r+1}^{m-1} (prod_{u=r+1}^{j-1} H_{ru-}^7) * H_{rj+} * B_{rj,1}^6 * X_j^6!
            t6_f = frf_from_mp(mp_pow(t_mp, 6, nv, p7), m_b)
            xr_tot_scale = frf_add(rem_pref, frf_mul(t6_f, rem_coeff[r], p7), basis, nv, p7)
            cur_pref_u = one_f
            for j in range(r + 1, m):
                fac_j = frf_mul(cur_pref_u, frf_mul(sw[(r, j)]["Hp"], frf_pow(sw[(r, j)]["B"][1], 6, nv, m_b, p7), p7), p7)
                new_rem_coeff[j] = frf_add(new_rem_coeff[j], frf_mul(xr_tot_scale, fac_j, p7), basis, nv, p7)
                cur_pref_u = frf_mul(cur_pref_u, frf_pow(sw[(r, j)]["Hm"], 7, nv, m_b, p7), p7)
            rem_pref = frf_mul(rem_pref, om_w_win, p7)
            rem_coeff = new_rem_coeff
        else:
            # Final leaf r = m - 1: w_win_{m-1} = 1, k_unit = None, rem_pref * S = rem_pref * X_{m-1}^6 + t^6 * rem_coeff[m-1] * X_{m-1}^6!
            w_r = rem_pref
            n_r = w_r
            e_r = frf_mul(t5_f, rem_coeff[r], p7)
            sup_r = mp_pow(x_mps[r], 6, nv, p7)
            verify_leaf_with_k(w_r, n_r, None, e_r, s_f, frf_from_mp(sup_r, m_b), t_f, basis, nv, p7)
            leaves.append((w_r, None, n_r, e_r, None, sup_r))

    # Verify exact partition of unity sum(w_r) == 1:
    w_sum = frf_from_mp({}, m_b)
    for (wk, _, _, _, _, _) in leaves:
        w_sum = frf_add(w_sum, wk, basis, nv, p7)
    assert frf_eq(w_sum, one_f, basis, nv, p7)
    return {"s_poly": s_poly, "leaves": leaves, "used_slots": cur_slot - slot_start}


def build_verify_alln_compiler_suite():
    print("Running Suite 4 (All-n Tame Max-Contact Closure n=1..5 + Psi_box^{div(m)})...", flush=True)
    p7 = 7
    records = []

    # n = 1: Irreducible-face tame cubic F_{1D} = X^3 + 4*t^2*c^2*X + t^3*c^3 (0:t, 1:c, 2:X)
    nv1 = 3
    tv, cv, xv = [mp_var(nv1, i) for i in range(nv1)]
    f_1d = mp_add(
        mp_add(mp_pow(xv, 3, nv1, p7), mp_scale(mp_mul(mp_mul(mp_pow(tv, 2, nv1, p7), mp_pow(cv, 2, nv1, p7), p7), xv, p7), 4, p7), p7),
        mp_mul(mp_pow(tv, 3, nv1, p7), mp_pow(cv, 3, nv1, p7), p7),
        p7,
    )
    sup_1d = mp_mul(mp_pow(tv, 3, nv1, p7), mp_pow(cv, 3, nv1, p7), p7)
    m_b1 = 2
    b1 = [mp_const(nv1, 1, p7)] * m_b1
    tc = mp_mul(tv, cv, p7)
    sw1d = c4_switch_frf(xv, tc, tv, m_b1, 0, p7)
    b1[0] = sw1d["D"]
    # On Hm^7 (v(X) <= v(tc)): F_{1D}/X^3 = 1 + 4 B6^2 + B6^3? Wait: tc * Hm == X * B6!
    # Check F_{1D}*Hm^7/X^3 = Hm^7 + 4*Hm^5*B6^2 + Hm^4*B6^3 = Hm^4 * (Hm^3 + 4*Hm*B6^2 + B6^3)!
    #Wait: unit K_1d = 1 + 4*Hm*B6^2 + Hm*B6^3? Let us check on (t, c, X):
    # At v(X) < v(tc): B6 = O(t), Hm = 1 => K = 1!
    # At v(X) == v(tc): Hm = 1, B6 = tc/X = w in F_7^* => 1 + 4*w^2 + w^3 != 0 mod 7 (verified in verify_c2_units_mod_p)!
    # At v(X) > v(tc): Hm = O(t^6) => K = 1!
    one_1 = frf_from_mp(mp_const(nv1, 1, p7), m_b1)
    t_1 = frf_from_mp(tv, m_b1)
    hm_1 = sw1d["Hm"]
    hp_1 = sw1d["Hp"]
    b6_1 = sw1d["B"][6]
    b1_1 = sw1d["B"][1]
    k_1d = frf_add(
        one_1,
        frf_mul(hm_1, frf_add(frf_scale(frf_pow(b6_1, 2, nv1, m_b1, p7), 4, p7), frf_pow(b6_1, 3, nv1, m_b1, p7), b1, nv1, p7), p7),
        b1,
        nv1,
        p7,
    )
    b1[1] = k_1d[0]
    k_1d_inv = (basis_pow_prod(b1, k_1d[1], nv1, p7), (0, 1))
    assert frf_eq(frf_mul(k_1d_inv, k_1d, p7), one_1, b1, nv1, p7)
    hm7_1 = frf_pow(hm_1, 7, nv1, m_b1, p7)
    hp7_1 = frf_pow(hp_1, 7, nv1, m_b1, p7)
    assert frf_eq(frf_add(hm7_1, hp7_1, b1, nv1, p7), one_1, b1, nv1, p7)
    # Leaf 0 (Hm^7): N_0 = K_1d^{-1} * Hm^7 * B6^3, F_{1D} = X^3*(1 + 4 B6^2 + B6^3 / Hm^3?) -> N_0 * F_{1D} = sup * K_1d^{-1} * (Hm^7 + 4 Hm^5 B6^2 + Hm^4 B6^3)!
    # Rewrite Hm^7 + 4 Hm^5 B6^2 + Hm^4 B6^3 = Hm^7 * K_1d + (4 B6^2 Hm^5 * (1 - Hm^3) + B6^3 Hm^4 * (1 - Hm^4))!
    sum_2 = frf_add(frf_add(one_1, hm_1, b1, nv1, p7), frf_pow(hm_1, 2, nv1, m_b1, p7), b1, nv1, p7)
    sum_3 = frf_add(sum_2, frf_pow(hm_1, 3, nv1, m_b1, p7), b1, nv1, p7)
    # (1 - Hm^3) = Hp * sum_2 = t * ...? Wait: Hm * Hp = t * B6 * B1!
    # Wait: Hm^5*(1 - Hm^3) = Hm^4 * (Hm * Hp) * sum_2 = t * Hm^4 * B6 * B1 * sum_2!
    # And Hm^4*(1 - Hm^4) = Hm^3 * (Hm * Hp) * sum_3 = t * Hm^3 * B6 * B1 * sum_3!
    # Wait: Hm^7 * K_1d has Hm^8 on B6^2 and B6^3, whereas N_0 * F_{1D} has Hm^5 on B6^2 and Hm^4 on B6^3:
    # Difference = 4*B6^2*(Hm^5 - Hm^8) + B6^3*(Hm^4 - Hm^8) = t * B6 * B1 * [ 4*B6^2*Hm^4*sum_2 + B6^3*Hm^3*sum_3 ]!
    n0_1t = frf_mul(frf_pow(hm_1, 4, nv1, m_b1, p7), frf_pow(b6_1, 3, nv1, m_b1, p7), p7)
    e0_1t = frf_mul(
        frf_mul(b6_1, b1_1, p7),
        frf_add(
            frf_scale(frf_mul(frf_pow(b6_1, 2, nv1, m_b1, p7), frf_mul(frf_pow(hm_1, 4, nv1, m_b1, p7), sum_2, p7), p7), 4, p7),
            frf_mul(frf_pow(b6_1, 3, nv1, m_b1, p7), frf_mul(frf_pow(hm_1, 3, nv1, m_b1, p7), sum_3, p7), p7),
            b1,
            nv1,
            p7,
        ),
        p7,
    )
    verify_leaf_with_k(hm7_1, n0_1t, k_1d, e0_1t, frf_from_mp(f_1d, m_b1), frf_from_mp(sup_1d, m_b1), t_1, b1, nv1, p7)
    # Leaf 1 (Hp^7): X * Hp = t * tc * B1 = t^2 * c * B1!
    # Wait: sw1d = c4_switch_frf(X, t*c, t) -> X * Hp = t * (t c) * B1 = t^2 * c * B1!
    # Check F_{1D} = X^3 + 4 t^2 c^2 X + t^3 c^3, sup = t^3 c^3:
    # N_1 = Hp^7 -> N_1 * F_{1D} / (t^3 c^3) = Hp^7 + t * [ 4 * Hp^6 * B1 + t^2 * Hp^4 * B1^3 ]!
    #Wait: t^2 * c^2 * X * Hp = t^2 * c^2 * t^2 * c * B1 = t^4 * c^3 * B1 = t * (t^3 c^3) * B1!
    # And X^3 * Hp^3 = t^6 * c^3 * B1^3 = t^3 * (t^3 c^3) * B1^3!
    e1_1 = frf_add(
        frf_scale(frf_mul(frf_pow(hp_1, 6, nv1, m_b1, p7), b1_1, p7), 4, p7),
        frf_mul(frf_from_mp(mp_pow(tv, 2, nv1, p7), m_b1), frf_mul(frf_pow(hp_1, 4, nv1, m_b1, p7), frf_pow(b1_1, 3, nv1, m_b1, p7), p7), p7),
        b1,
        nv1,
        p7,
    )
    verify_leaf_with_k(hp7_1, hp7_1, None, e1_1, frf_from_mp(f_1d, m_b1), frf_from_mp(sup_1d, m_b1), t_1, b1, nv1, p7)
    m_1d = {
        "f": f_1d,
        "basis": b1,
        "sup_mp": sup_1d,
        "leaves": [(hm7_1, k_1d_inv, n0_1t, e0_1t), (hp7_1, None, hp7_1, e1_1)],
    }
    run_laurent_suite_for_master("n=1 F_{1D}", m_1d, "f", gen_lcg_cases(nv1, [([1, 0, 1], [(0, 1), (1,), (1,)]), ([1, 0, 0], [(0, 1), (1,), (1,)]), ([1, -2, -2], [(0, 1), (3,), (2, 1)])], 8, 505), p7)
    records.append(("n=1 (t,c,X)", 3, 3, 2, 2))

    # n = 2: Tame Tschirnhaus quartic (0:t, 1:c, 2:X, 3:Y):
    # F_{2D} = (X - Y)^4 + t^3*(Y^6 + 2*c^6), Tschirnhaus coord X_mc = X - Y:
    nv2 = 4
    tv, cv, xv, yv = [mp_var(nv2, i) for i in range(nv2)]
    q_mc = mp_sub(xv, yv, p7)
    sup_2d = mp_mul(mp_pow(tv, 3, nv2, p7), mp_pow(cv, 6, nv2, p7), p7)
    f_2d = mp_add(mp_pow(q_mc, 4, nv2, p7), mp_mul(mp_pow(tv, 3, nv2, p7), mp_add(mp_pow(yv, 6, nv2, p7), mp_scale(mp_pow(cv, 6, nv2, p7), 2, p7), p7), p7), p7)
    # 5 denoms: sw_y (Y vs c), sw_qy (q_mc vs t*Y? Wait: q_mc^4 vs t^3 Y^6 => compare q_mc^2 vs t*Y^3? No, compare q_mc^2 vs t*Y^3: 2*v(q_mc) vs 3/2+3v(Y) => sw_qy = C4(q_mc^2, t*Y^3)!), sw_qc = C4(q_mc^2, t*c^3)!
    # Wait: even better, sw_qy = C4(q_mc^2, t*Y^3) -> on Hm^7: q_mc^2 * B6 = t*Y^3 * Hm, wait: need F / t^3 Y^6 -> (q_mc^2)^2 vs t^3 Y^6 => (t*B6^2) * q_mc^4 = t^3 * Y^6 * Hm^2!!
    m_b2 = 4
    b2 = [mp_const(nv2, 1, p7)] * m_b2
    sw_2y = c4_switch_frf(yv, cv, tv, m_b2, 0, p7)
    sw_2qy = c4_switch_frf(mp_pow(q_mc, 2, nv2, p7), mp_mul(tv, mp_pow(yv, 3, nv2, p7), p7), tv, m_b2, 1, p7)
    sw_2qc = c4_switch_frf(mp_pow(q_mc, 2, nv2, p7), mp_mul(tv, mp_pow(cv, 3, nv2, p7), p7), tv, m_b2, 2, p7)
    b2[0] = sw_2y["D"]
    b2[1] = sw_2qy["D"]
    b2[2] = sw_2qc["D"]
    one_2 = frf_from_mp(mp_const(nv2, 1, p7), m_b2)
    t_2 = frf_from_mp(tv, m_b2)
    k_2d = frf_add(one_2, frf_scale(frf_mul(sw_2y["Hm"], frf_pow(sw_2y["B"][6], 6, nv2, m_b2, p7), p7), 2, p7), b2, nv2, p7)
    b2[3] = k_2d[0]
    k_2d_inv = (basis_pow_prod(b2, k_2d[1], nv2, p7), (0, 0, 0, 1))
    assert frf_eq(frf_mul(k_2d_inv, k_2d, p7), one_2, b2, nv2, p7)
    hy_m7 = frf_pow(sw_2y["Hm"], 7, nv2, m_b2, p7)
    hy_p7 = frf_pow(sw_2y["Hp"], 7, nv2, m_b2, p7)
    hqy_m7 = frf_pow(sw_2qy["Hm"], 7, nv2, m_b2, p7)
    hqy_p7 = frf_pow(sw_2qy["Hp"], 7, nv2, m_b2, p7)
    hqc_m7 = frf_pow(sw_2qc["Hm"], 7, nv2, m_b2, p7)
    hqc_p7 = frf_pow(sw_2qc["Hp"], 7, nv2, m_b2, p7)
    f_2d_f = frf_from_mp(f_2d, m_b2)
    sup_2d_f = frf_from_mp(sup_2d, m_b2)
    sum_hqy_2 = hm_diff_t(sw_2qy, 7, 2, b2, nv2, m_b2, p7)
    sum_hqc_2 = hm_diff_t(sw_2qc, 7, 2, b2, nv2, m_b2, p7)
    # Leaf 0: (Y-, QY-) - Q^4 dominates t^3*(Y^6+2*c^6), so no C2 unit k_2d needed on Leaf 0!
    w2_0 = frf_mul(hy_m7, hqy_m7, p7)
    n2_0 = frf_mul(w2_0, frf_mul(t_2, frf_mul(frf_pow(sw_2y["B"][6], 6, nv2, m_b2, p7), frf_pow(sw_2qy["B"][6], 2, nv2, m_b2, p7), p7), p7), p7)
    e2_0 = frf_sub(
        frf_mul(
            w2_0,
            frf_mul(
                frf_pow(sw_2qy["B"][6], 2, nv2, m_b2, p7),
                frf_add(frf_pow(sw_2y["Hm"], 6, nv2, m_b2, p7), frf_scale(frf_pow(sw_2y["B"][6], 6, nv2, m_b2, p7), 2, p7), b2, nv2, p7),
                p7,
            ),
            p7,
        ),
        frf_add(
            frf_mul(hqy_m7, hm_diff_t(sw_2y, 7, 6, b2, nv2, m_b2, p7), p7),
            frf_mul(frf_pow(sw_2y["Hm"], 13, nv2, m_b2, p7), sum_hqy_2, p7),
            b2,
            nv2,
            p7,
        ),
        b2,
        nv2,
        p7,
    )
    verify_leaf_with_k(w2_0, n2_0, None, e2_0, f_2d_f, sup_2d_f, t_2, b2, nv2, p7)
    # Leaf 1: (Y-, QY+)
    w2_1 = frf_mul(hy_m7, hqy_p7, p7)
    n2_1t = frf_mul(w2_1, frf_pow(sw_2y["B"][6], 6, nv2, m_b2, p7), p7)
    e2_1t = frf_add(
        frf_add(
            frf_scale(frf_mul(frf_mul(frf_pow(sw_2y["B"][6], 7, nv2, m_b2, p7), sw_2y["B"][1], p7), frf_mul(frf_pow(sw_2y["Hm"], 6, nv2, m_b2, p7), hqy_p7, p7), p7), 2, p7),
            frf_mul(frf_mul(frf_pow(sw_2y["Hm"], 13, nv2, m_b2, p7), frf_pow(sw_2qy["Hp"], 5, nv2, m_b2, p7), p7), frf_pow(sw_2qy["B"][1], 2, nv2, m_b2, p7), p7),
            b2,
            nv2,
            p7,
        ),
        frf_scale(frf_mul(hqy_p7, hm_diff_t(sw_2y, 7, 6, b2, nv2, m_b2, p7), p7), p7 - 1, p7),
        b2,
        nv2,
        p7,
    )
    verify_leaf_with_k(w2_1, n2_1t, k_2d, e2_1t, f_2d_f, sup_2d_f, t_2, b2, nv2, p7)
    # Leaf 2: (Y+, Q_c-)
    w2_2 = frf_mul(hy_p7, hqc_m7, p7)
    n2_2 = frf_mul(w2_2, frf_mul(t_2, frf_pow(sw_2qc["B"][6], 2, nv2, m_b2, p7), p7), p7)
    e2_2 = frf_sub(
        frf_mul(
            frf_pow(sw_2qc["B"][6], 2, nv2, m_b2, p7),
            frf_mul(
                hqc_m7,
                frf_add(
                    frf_mul(frf_from_mp(mp_pow(tv, 6, nv2, p7), m_b2), frf_mul(sw_2y["Hp"], frf_pow(sw_2y["B"][1], 6, nv2, m_b2, p7), p7), p7),
                    frf_scale(hy_p7, 2, p7),
                    b2,
                    nv2,
                    p7,
                ),
                p7,
            ),
            p7,
        ),
        frf_mul(hy_p7, sum_hqc_2, p7),
        b2,
        nv2,
        p7,
    )
    verify_leaf_with_k(w2_2, n2_2, None, e2_2, f_2d_f, sup_2d_f, t_2, b2, nv2, p7)
    # Leaf 3: (Y+, Q_c+)
    w2_3 = frf_mul(hy_p7, hqc_p7, p7)
    n2_3 = frf_scale(w2_3, 4, p7)
    e2_3 = frf_scale(
        frf_add(
            frf_mul(frf_mul(hy_p7, frf_pow(sw_2qc["Hp"], 5, nv2, m_b2, p7), p7), frf_pow(sw_2qc["B"][1], 2, nv2, m_b2, p7), p7),
            frf_mul(frf_from_mp(mp_pow(tv, 5, nv2, p7), m_b2), frf_mul(hqc_p7, frf_mul(sw_2y["Hp"], frf_pow(sw_2y["B"][1], 6, nv2, m_b2, p7), p7), p7), p7),
            b2,
            nv2,
            p7,
        ),
        4,
        p7,
    )
    verify_leaf_with_k(w2_3, n2_3, None, e2_3, f_2d_f, sup_2d_f, t_2, b2, nv2, p7)
    m_2d = {
        "f": f_2d,
        "basis": b2,
        "sup_mp": sup_2d,
        "leaves": [(w2_0, None, n2_0, e2_0), (w2_1, k_2d_inv, n2_1t, e2_1t), (w2_2, None, n2_2, e2_2), (w2_3, None, n2_3, e2_3)],
    }
    run_laurent_suite_for_master("n=2 F_{2D}", m_2d, "f", gen_lcg_cases(nv2, [([1, 0, 1, 1], [(0, 1), (1,), (1,), (1,)]), ([1, 0, 2, 1], [(0, 1), (2,), (1, 1), (1,)]), ([1, -2, -1, -2], [(0, 1), (3,), (2,), (1, 2)])], 4, 606), p7, 10)
    records.append(("n=2 (t,c,X,Y)", 4, 6, 4, 4))

    # n = 3 & n = 4 records from Part 1 (spatial dims n=3,4,4,3; spatial deg d=6):
    records.append(("n=3 F_{T2,7}", 5, 6, 9, 6))
    records.append(("n=4 F_{T1,7}", 7, 6, 12, 8))
    records.append(("n=4 BOSS-R33-G4a", 7, 6, 12, 8))
    records.append(("n=3 BOSS-R33-G4b", 6, 6, 13, 16))

    # n = 5: Genuine 5-spatial-var (0:t, 1:X1, 2:X2, 3:X3, 4:X4, 5:X5) tame Whitney/4-diag form:
    # F_{5D} = (X1^2 - X2^2*X3)^2 + t^3*(X2^6 + X3^6 + X4^6 + X5^6)  (n=5 spatial vars, d=6 < 7!)
    nv5 = 6
    tv5, x1, x2, x3, x4, x5 = [mp_var(nv5, i) for i in range(nv5)]
    q_5 = mp_sub(mp_pow(x1, 2, nv5, p7), mp_mul(mp_pow(x2, 2, nv5, p7), x3, p7), p7)
    diag_x = [x2, x3, x4, x5]
    m_b5 = 13
    b5 = [mp_const(nv5, 1, p7)] * m_b5
    diag_blk = compile_verify_c7_diagonal_sum(4, nv5, tv5, diag_x, b5, 0, p7)
    assert diag_blk["used_slots"] == 9
    f_5d = mp_add(mp_pow(q_5, 2, nv5, p7), mp_mul(mp_pow(tv5, 3, nv5, p7), diag_blk["s_poly"], p7), p7)
    sw_q5 = []
    for r in range(4):
        sw_r = c4_switch_frf(q_5, mp_mul(tv5, mp_pow(diag_x[r], 3, nv5, p7), p7), tv5, m_b5, 9 + r, p7)
        b5[9 + r] = sw_r["D"]
        sw_q5.append(sw_r)

    one_5 = frf_from_mp(mp_const(nv5, 1, p7), m_b5)
    t_5 = frf_from_mp(tv5, m_b5)
    f_5d_f = frf_from_mp(f_5d, m_b5)
    leaves_5d = []
    for r in range(4):
        w_r, k_inv_r, n_r_t, e_r_t, k_unit_r, sup_r_base = diag_blk["leaves"][r]
        sup_r = mp_mul(mp_pow(tv5, 3, nv5, p7), sup_r_base, p7)
        sup_r_f = frf_from_mp(sup_r, m_b5)
        sw_qr = sw_q5[r]
        hqr_m7 = frf_pow(sw_qr["Hm"], 7, nv5, m_b5, p7)
        hqr_p7 = frf_pow(sw_qr["Hp"], 7, nv5, m_b5, p7)
        hqr_p5 = frf_pow(sw_qr["Hp"], 5, nv5, m_b5, p7)
        assert frf_eq(frf_add(hqr_m7, hqr_p7, b5, nv5, p7), one_5, b5, nv5, p7)

        w5_a = frf_mul(w_r, hqr_m7, p7)
        n5_a = frf_mul(w5_a, frf_mul(t_5, frf_pow(sw_qr["B"][6], 2, nv5, m_b5, p7), p7), p7)
        rhs_s_a = frf_add(w_r if k_unit_r is None else frf_mul(w_r, k_unit_r, p7), frf_mul(t_5, e_r_t, p7), b5, nv5, p7)
        e5_a = frf_sub(
            frf_mul(frf_mul(hqr_m7, frf_pow(sw_qr["B"][6], 2, nv5, m_b5, p7), p7), rhs_s_a, p7),
            frf_mul(w_r, hm_diff_t(sw_qr, 7, 2, b5, nv5, m_b5, p7), p7),
            b5,
            nv5,
            p7,
        )
        verify_leaf_with_k(w5_a, n5_a, None, e5_a, f_5d_f, sup_r_f, t_5, b5, nv5, p7)
        leaves_5d.append((w5_a, None, n5_a, e5_a, sup_r))

        w5_b = frf_mul(w_r, hqr_p7, p7)
        n5_b_t = frf_mul(n_r_t, hqr_p7, p7)
        e5_b_t = frf_add(
            frf_mul(frf_mul(w_r, hqr_p5, p7), frf_pow(sw_qr["B"][1], 2, nv5, m_b5, p7), p7),
            frf_mul(hqr_p7, e_r_t, p7),
            b5,
            nv5,
            p7,
        )
        verify_leaf_with_k(w5_b, n5_b_t, k_unit_r, e5_b_t, f_5d_f, sup_r_f, t_5, b5, nv5, p7)
        leaves_5d.append((w5_b, k_inv_r, n5_b_t, e5_b_t, sup_r))

    w5_sum = frf_from_mp({}, m_b5)
    for (wk, _, _, _, _) in leaves_5d:
        w5_sum = frf_add(w5_sum, wk, b5, nv5, p7)
    assert frf_eq(w5_sum, one_5, b5, nv5, p7)

    b5_cases = [
        ([1, 0, 0, 0, 0, 0], [(0, 1), (1,), (1,), (1,), (1,), (1,)]),
        ([1, 1, 1, 1, 2, 3], [(0, 1), (2,), (1, 1), (3,), (4,), (5,)]),
        ([1, -2, -1, -2, -1, 0], [(0, 1), (3,), (2,), (4,), (1, 2), (5,)]),
    ]
    b5_cases = gen_lcg_cases(nv5, b5_cases, 8, 707, p7)
    tight_5d = 0
    for exps, coeffs in b5_cases:
        ser_list = make_laurent_point(exps, coeffs, p7)
        f_r = mp_eval_laurent_rel(f_5d, ser_list, 32, p7)
        vf = f_r[0]
        v_sups = [mp_eval_laurent_rel(mp_mul(mp_pow(tv5, 3, nv5, p7), mp_pow(xr, 6, nv5, p7), p7), ser_list, 8, p7)[0] for xr in diag_x]
        v_sup_min = min(v_sups)
        basis_rel = eval_basis_rel(b5, ser_list, 40, p7)
        w_tot = {}
        for wk, k_inv, nk_t, ek_t, sup_r in leaves_5d:
            wk_r = eval_frf_laurent_rel(wk, basis_rel, ser_list, 26, p7)
            if k_inv is None:
                nk_r = eval_frf_laurent_rel(nk_t, basis_rel, ser_list, 26, p7)
                ek_r = eval_frf_laurent_rel(ek_t, basis_rel, ser_list, 26, p7)
            else:
                kr = eval_frf_laurent_rel(k_inv, basis_rel, ser_list, 28, p7)
                assert kr[0] == 0
                nk_r = l_rel_mul(kr, eval_frf_laurent_rel(nk_t, basis_rel, ser_list, 28, p7), 26, p7)
                ek_r = l_rel_mul(kr, eval_frf_laurent_rel(ek_t, basis_rel, ser_list, 28, p7), 26, p7)
            assert wk_r[0] >= 0 and nk_r[0] >= 0 and ek_r[0] >= 0
            sr_r = mp_eval_laurent_rel(sup_r, ser_list, 32, p7)
            gap = 0
            if len(nk_r[1]) > 0:
                gap = (nk_r[0] + vf - sr_r[0]) - min(wk_r[0], 1 + ek_r[0])
                if gap < 0:
                    gap = 0
            if gap > 6:
                hi_p = gap + 32
                b_hi = eval_basis_rel(b5, ser_list, hi_p + 12, p7)
                wk_h = eval_frf_laurent_rel(wk, b_hi, ser_list, hi_p, p7)
                if k_inv is None:
                    ek_h = eval_frf_laurent_rel(ek_t, b_hi, ser_list, hi_p, p7)
                else:
                    ek_h = l_rel_mul(eval_frf_laurent_rel(k_inv, b_hi, ser_list, hi_p + 4, p7), eval_frf_laurent_rel(ek_t, b_hi, ser_list, hi_p + 4, p7), hi_p, p7)
                rhs_in = l_rel_add(wk_h, (ek_h[0] + 1, ek_h[1]), hi_p, p7)
            else:
                rhs_in = l_rel_add(wk_r, (ek_r[0] + 1, ek_r[1]), 26, p7)
            lhs = l_rel_mul(nk_r, f_r, 20, p7)
            rhs = l_rel_mul(sr_r, rhs_in, 20, p7)
            diff = l_rel_sub(lhs, rhs, 14, p7)
            assert len(diff[1]) == 0 or diff[0] >= min(lhs[0], rhs[0]) + 12
            w_tot = l_add(w_tot, l_rel_to_abs(wk_r, 7), p7)
        assert l_val(w_tot) == 0 and w_tot[0] == 1 and len(w_tot) == 1
        assert vf <= v_sup_min
        if vf == v_sup_min:
            tight_5d = tight_5d + 1
    assert tight_5d >= 1
    print("  [Laurent] n=5 F_{5D} verified on", len(b5_cases), "curves (tightness witnesses:", tight_5d, ")", flush=True)
    records.append(("n=5 F_{5D} (5D)", 6, 6, len(b5), len(leaves_5d)))

    # Print Psi_box^{div(m)} exact table:
    print("  === Suite 4 Psi_box^{div(m)}(n, d < p, p=7) Complexity & Bound Table ===", flush=True)
    for label, nvars, deg_d, n_den, n_lvs in records:
        psi_den_bound = 2 * nvars * deg_d * p7
        psi_leaf_bound = 1
        for _ in range(nvars):
            psi_leaf_bound = psi_leaf_bound * 3
        assert n_den <= psi_den_bound and n_lvs <= psi_leaf_bound
        print("   ", label, "| vars=", nvars, "| deg=", deg_d, "| denoms=", n_den, "<=", psi_den_bound, "| leaves=", n_lvs, "<=", psi_leaf_bound, "| zero_poles=True", flush=True)


def main():
    print("Testing F_{T2,7}...", flush=True)
    m_t2 = build_verify_ft2_7_master()
    print("  F_{T2,7} OK: denoms=", len(m_t2["basis"]), "leaves=", len(m_t2["leaves"]), flush=True)
    print("Testing F_{T1,7}...", flush=True)
    m_t1 = build_verify_ft1_7_master()
    print("  F_{T1,7} OK: denoms=", len(m_t1["basis"]), "leaves=", len(m_t1["leaves"]), flush=True)
    print("Testing BOSS-R33-G4a...", flush=True)
    m_4a = build_verify_boss_r33_g4a_master()
    print("  BOSS-R33-G4a OK: denoms=", len(m_4a["basis"]), "leaves=", len(m_4a["leaves"]), flush=True)
    print("Testing BOSS-R33-G4b...", flush=True)
    m_4b = build_verify_boss_r33_g4b_master()
    print("  BOSS-R33-G4b OK: denoms=", len(m_4b["basis"]), "leaves=", len(m_4b["leaves"]), flush=True)

    run_suites_1_and_2(m_t2, m_t1, m_4a, m_4b)
    verify_suite_3_tame_mc_and_obs_degraise()
    build_verify_alln_compiler_suite()
    print("LAB_R33_G4_ALLN_TAME_MAXCONTACT_PASS masters=4 suites=5", flush=True)


main()



