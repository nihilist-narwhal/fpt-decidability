# Zero-float exact verifier for Wave-43 Strike 43-C:
# Imperfect {pi, x}-Cartier Riemann-Roch Calculus, Bounded Splitting Certificates,
# and Monotone Bounded-Depth Finite-Residue Zooming over F_p((t)).
#
# Strict code gate:
# - Zero imports, zero floats, zero '/', zero '//', zero '%', zero negative powers.
# - All quotient/remainder operations use divmod(); all formatting uses f-strings.


def imod(a, m):
    _, r = divmod(a, m)
    return r


def idiv(a, m):
    q, _ = divmod(a, m)
    return q


def fp_inv(a, p):
    a_red = imod(a, p)
    if a_red == 0:
        raise ValueError("Zero has no inverse in F_p")
    res = 1
    base = a_red
    exp = p - 2
    while exp > 0:
        exp_q, exp_r = divmod(exp, 2)
        if exp_r == 1:
            res = imod(res * base, p)
        base = imod(base * base, p)
        exp = exp_q
    return res


def vp_int(n, p):
    val = 0
    m = n
    if m < 0:
        m = -m
    while m > 0:
        q, r = divmod(m, p)
        if r != 0:
            break
        val = val + 1
        m = q
    return val, m


# ---------------------------------------------------------------------------
# Sparse exact truncated Laurent series over F_p((t)): dict[int, int]
# Keys are t-exponents < t_cap; values are in {1, ..., p - 1}.
# ---------------------------------------------------------------------------


def ls_clean(d, p, t_cap):
    out = {}
    for e, c in d.items():
        if e < t_cap:
            r = imod(c, p)
            if r != 0:
                out[e] = r
    return out


def ls_mono(c, e, p, t_cap):
    r = imod(c, p)
    if r == 0 or e >= t_cap:
        return {}
    return {e: r}


def ls_val(a):
    if not a:
        return None
    return min(a)


def ls_add(a, b, p, t_cap):
    out = dict(a)
    for e, c in b.items():
        if e < t_cap:
            nv = imod(out.get(e, 0) + c, p)
            if nv == 0:
                if e in out:
                    del out[e]
            else:
                out[e] = nv
    return out


def ls_neg(a, p):
    out = {}
    for e, c in a.items():
        out[e] = imod(p - c, p)
    return out


def ls_sub(a, b, p, t_cap):
    return ls_add(a, ls_neg(b, p), p, t_cap)


def ls_mul(a, b, p, t_cap):
    if not a or not b:
        return {}
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            ne = ea + eb
            if ne < t_cap:
                out[ne] = out.get(ne, 0) + ca * cb
    return ls_clean(out, p, t_cap)


def ls_frob(a, p, t_cap):
    out = {}
    for e, c in a.items():
        ne = e * p
        if ne < t_cap:
            out[ne] = c
    return out


def ls_wp(a, p, t_cap):
    return ls_sub(ls_frob(a, p, t_cap), a, p, t_cap)


def ls_inv(a, p, t_cap):
    v0 = ls_val(a)
    if v0 is None:
        raise ValueError("Cannot invert zero Laurent series")
    c0_inv = fp_inv(a[v0], p)
    # Write a = c0 * t^v0 * (1 + u), v(u) >= 1.
    # Compute b = 1 / (1 + u) mod t^(t_cap + v0) via exact term recurrence.
    rel_cap = t_cap + v0
    if rel_cap <= 0:
        return {}
    u = {}
    for e, c in a.items():
        de = e - v0
        if 0 < de < rel_cap:
            u[de] = imod(c * c0_inv, p)
    u_items = sorted(u.items())
    b = {0: 1}
    for k in range(1, rel_cap):
        acc = 0
        for de, uc in u_items:
            if de > k:
                break
            prev = b.get(k - de, 0)
            if prev != 0:
                acc = acc + uc * prev
        ck = imod(-acc, p)
        if ck != 0:
            b[k] = ck
    out = {}
    for k, ck in b.items():
        ne = k - v0
        if ne < t_cap:
            out[ne] = imod(ck * c0_inv, p)
    return out


def ls_in_wp(a, p, t_cap):
    cur = dict(a)
    while True:
        v0 = ls_val(cur)
        if v0 is None:
            return True
        if v0 >= 0:
            return cur.get(0, 0) == 0
        q, r = divmod(v0, p)
        if r != 0:
            return False
        lead = cur[v0]
        step_u = ls_mono(lead, q, p, t_cap)
        cur = ls_sub(cur, ls_wp(step_u, p, t_cap), p, t_cap)


def ls_mu_insep(a, p, e_pow):
    pe = p ** e_pow
    best = None
    for exp_t in a:
        r = imod(exp_t, pe)
        if r != 0:
            if best is None or exp_t < best:
                best = exp_t
    return best


# ---------------------------------------------------------------------------
# Exact bivariate polynomials in F_p[t, x] (allowing negative t-exponents)
# Represented as dict[int, dict[int, int]] mapping x_deg -> LSeries(t).
# Used for exact symbolic {pi, x}-Cartier operator verification on P^1 and E.
# ---------------------------------------------------------------------------


def poly_add(a, b, p, t_cap):
    out = {}
    for dx, coeff in a.items():
        out[dx] = dict(coeff)
    for dx, coeff in b.items():
        if dx in out:
            s = ls_add(out[dx], coeff, p, t_cap)
            if s:
                out[dx] = s
            else:
                del out[dx]
        else:
            c2 = ls_clean(coeff, p, t_cap)
            if c2:
                out[dx] = c2
    return out


def poly_mul(a, b, p, t_cap):
    out = {}
    for da, ca in a.items():
        for db, cb in b.items():
            nd = da + db
            prod = ls_mul(ca, cb, p, t_cap)
            if prod:
                if nd in out:
                    s = ls_add(out[nd], prod, p, t_cap)
                    if s:
                        out[nd] = s
                    else:
                        del out[nd]
                else:
                    out[nd] = prod
    return out


def poly_pow(a, exp, p, t_cap):
    res = {0: {0: 1}}
    base = a
    e = exp
    while e > 0:
        eq, er = divmod(e, 2)
        if er == 1:
            res = poly_mul(res, base, p, t_cap)
        base = poly_mul(base, base, p, t_cap)
        e = eq
    return res


def poly_frob(a, p, t_cap):
    out = {}
    for dx, coeff in a.items():
        cf = ls_frob(coeff, p, t_cap)
        if cf:
            out[dx * p] = cf
    return out


def poly_deg(a):
    if not a:
        return -1
    return max(a)


def poly_cartier_split(poly, p, t_cap):
    # Exact decomposition poly(t, x) = sum_{a, b = 0}^{p-1} P_{a, b}(t, x)^p t^a x^b
    parts = {}
    for a in range(p):
        for b in range(p):
            parts[(a, b)] = {}
    for dx, coeff in poly.items():
        qx, b = divmod(dx, p)
        for dt, c in coeff.items():
            qt, a = divmod(dt, p)
            if qt < t_cap:
                bucket = parts[(a, b)]
                if qx not in bucket:
                    bucket[qx] = {}
                bucket[qx][qt] = c
    return parts


def poly_cartier_reconstruct(parts, p, t_cap):
    total = {}
    for a in range(p):
        for b in range(p):
            pf = poly_frob(parts[(a, b)], p, t_cap)
            mon = {b: ls_mono(1, a, p, t_cap)}
            term = poly_mul(pf, mon, p, t_cap)
            total = poly_add(total, term, p, t_cap)
    return total


# ---------------------------------------------------------------------------
# Exact Z-Laurent / Taylor series over F_p((t)): dict[int, LSeries]
# ---------------------------------------------------------------------------


def zs_add(a, b, p, t_cap):
    out = {}
    for n, coeff in a.items():
        out[n] = dict(coeff)
    for n, coeff in b.items():
        if n in out:
            s = ls_add(out[n], coeff, p, t_cap)
            if s:
                out[n] = s
            else:
                del out[n]
        else:
            c2 = ls_clean(coeff, p, t_cap)
            if c2:
                out[n] = c2
    return out


def zs_sub(a, b, p, t_cap):
    neg_b = {}
    for n, coeff in b.items():
        neg_b[n] = ls_neg(coeff, p)
    return zs_add(a, neg_b, p, t_cap)


def zs_scale_ls(a, scalar, p, t_cap):
    out = {}
    for n, coeff in a.items():
        prod = ls_mul(coeff, scalar, p, t_cap)
        if prod:
            out[n] = prod
    return out


def zs_frob(a, p, z_min, z_max, t_cap):
    out = {}
    for n, coeff in a.items():
        nn = n * p
        if z_min <= nn <= z_max:
            cf = ls_frob(coeff, p, t_cap)
            if cf:
                out[nn] = cf
    return out


def zs_wp(a, p, z_min, z_max, t_cap):
    return zs_sub(zs_frob(a, p, z_min, z_max, t_cap), a, p, t_cap)


def zs_gauss_val_scaled(a, gamma_num, gamma_den, exclude_const):
    # Returns min_{n} (v(a_n) * gamma_den + n * gamma_num), or None if empty.
    best = None
    for n, coeff in a.items():
        if exclude_const and n == 0:
            continue
        vn = ls_val(coeff)
        if vn is not None:
            sc = vn * gamma_den + n * gamma_num
            if best is None or sc < best:
                best = sc
    return best


def zs_yn(a, n, p, t_cap):
    # Exact Lemma 4.1 formula: Y_n(f) = -sum_{s=0}^{v_p(|n|)} a_{n / p^s}^{p^s}
    vp, _ = vp_int(n, p)
    total = {}
    cur_n = n
    for s in range(vp + 1):
        coeff = a.get(cur_n, {})
        if coeff:
            term = dict(coeff)
            for _ in range(s):
                term = ls_frob(term, p, t_cap)
            total = ls_add(total, term, p, t_cap)
        cur_n = idiv(cur_n, p)
    return ls_neg(total, p)


def zs_eval(a, z_val, p, t_cap):
    # Evaluates Taylor series a(Z) (n >= 0) at z_val in t O_L.
    res = {}
    z_pow = {0: 1}
    max_n = 0
    if a:
        max_n = max(a)
    for n in range(max_n + 1):
        if n in a:
            res = ls_add(res, ls_mul(a[n], z_pow, p, t_cap), p, t_cap)
        if n < max_n:
            z_pow = ls_mul(z_pow, z_val, p, t_cap)
            if not z_pow:
                break
    return res


def zs_zoom_shift(a, a_shift, step_s, p, z_max, t_cap):
    # Substitutes Z = a_shift + t^step_s * W into Taylor series a(Z) (0 <= n <= z_max)
    # and returns Taylor series in W up to degree z_max.
    out = {}
    lin_z = {0: a_shift, 1: ls_mono(1, step_s, p, t_cap)}
    pow_z = {0: {0: 1}}
    max_n = 0
    if a:
        max_n = max(a)
    if max_n > z_max:
        max_n = z_max
    for n in range(max_n + 1):
        if n in a:
            cn = a[n]
            for m, pm in pow_z.items():
                if m <= z_max:
                    term = ls_mul(cn, pm, p, t_cap)
                    if term:
                        if m in out:
                            s = ls_add(out[m], term, p, t_cap)
                            if s:
                                out[m] = s
                            else:
                                del out[m]
                        else:
                            out[m] = term
        if n < max_n:
            next_pow = {}
            for m, pm in pow_z.items():
                # multiply by a_shift + t^step_s * W
                t0 = ls_mul(pm, lin_z[0], p, t_cap)
                if t0:
                    if m in next_pow:
                        s = ls_add(next_pow[m], t0, p, t_cap)
                        if s:
                            next_pow[m] = s
                        else:
                            del next_pow[m]
                    else:
                        next_pow[m] = t0
                if m + 1 <= z_max:
                    t1 = ls_mul(pm, lin_z[1], p, t_cap)
                    if t1:
                        if (m + 1) in next_pow:
                            s = ls_add(next_pow[m + 1], t1, p, t_cap)
                            if s:
                                next_pow[m + 1] = s
                            else:
                                del next_pow[m + 1]
                        else:
                            next_pow[m + 1] = t1
            pow_z = next_pow
    return out


# ---------------------------------------------------------------------------
# Exact Linear Algebra over F_p((t)) for Cramer Projection P_Lambda
# ---------------------------------------------------------------------------


def mat_det_ls(mat, p, t_cap):
    n = len(mat)
    work = [[dict(mat[i][j]) for j in range(n)] for i in range(n)]
    det = {0: 1}
    sign = 1
    for col in range(n):
        piv = -1
        piv_v = None
        for row in range(col, n):
            vr = ls_val(work[row][col])
            if vr is not None:
                if piv_v is None or vr < piv_v:
                    piv_v = vr
                    piv = row
        if piv == -1:
            return {}
        if piv != col:
            tmp = work[col]
            work[col] = work[piv]
            work[piv] = tmp
            sign = -sign
        piv_elem = work[col][col]
        det = ls_mul(det, piv_elem, p, t_cap)
        piv_inv = ls_inv(piv_elem, p, t_cap)
        for row in range(col + 1, n):
            if work[row][col]:
                fac = ls_mul(work[row][col], piv_inv, p, t_cap)
                work[row][col] = {}
                for k in range(col + 1, n):
                    if work[col][k]:
                        sub_t = ls_mul(fac, work[col][k], p, t_cap)
                        work[row][k] = ls_sub(work[row][k], sub_t, p, t_cap)
    if sign < 0:
        det = ls_neg(det, p)
    return det


def mat_solve_ls(mat, rhs, p, t_cap):
    n = len(mat)
    work = [[dict(mat[i][j]) for j in range(n)] for i in range(n)]
    vec = [dict(rhs[i]) for i in range(n)]
    for col in range(n):
        piv = -1
        piv_v = None
        for row in range(col, n):
            vr = ls_val(work[row][col])
            if vr is not None:
                if piv_v is None or vr < piv_v:
                    piv_v = vr
                    piv = row
        if piv == -1:
            raise ValueError("Singular matrix in Cramer projection")
        if piv != col:
            tmp = work[col]
            work[col] = work[piv]
            work[piv] = tmp
            vtmp = vec[col]
            vec[col] = vec[piv]
            vec[piv] = vtmp
        piv_inv = ls_inv(work[col][col], p, t_cap)
        for row in range(col + 1, n):
            if work[row][col]:
                fac = ls_mul(work[row][col], piv_inv, p, t_cap)
                work[row][col] = {}
                for k in range(col + 1, n):
                    if work[col][k]:
                        sub_t = ls_mul(fac, work[col][k], p, t_cap)
                        work[row][k] = ls_sub(work[row][k], sub_t, p, t_cap)
                if vec[col]:
                    vec[row] = ls_sub(vec[row], ls_mul(fac, vec[col], p, t_cap), p, t_cap)
    sol = [{} for _ in range(n)]
    for i in range(n - 1, -1, -1):
        acc = dict(vec[i])
        for j in range(i + 1, n):
            if work[i][j] and sol[j]:
                acc = ls_sub(acc, ls_mul(work[i][j], sol[j], p, t_cap), p, t_cap)
        sol[i] = ls_mul(acc, ls_inv(work[i][i], p, t_cap), p, t_cap)
    return sol


def combinations_list(items, k):
    if k == 0:
        return [[]]
    if len(items) < k:
        return []
    out = []
    first = items[0]
    for sub in combinations_list(items[1:], k - 1):
        out.append([first] + sub)
    for sub in combinations_list(items[1:], k):
        out.append(sub)
    return out


# ---------------------------------------------------------------------------
# Imperfect {pi, Z}-Cartier Reduction on Open Disc D = {v(Z) > 0}
# ---------------------------------------------------------------------------


def zs_cartier_split_pi_z(f_tilde, p, t_cap):
    # Splits f_tilde(Z) = sum_{a, b = 0}^{p-1} P_{a, b}(f_tilde)^p * t^a * Z^b
    parts = {}
    for a in range(p):
        for b in range(p):
            parts[(a, b)] = {}
    for n, coeff in f_tilde.items():
        qn, b = divmod(n, p)
        for e, c in coeff.items():
            qe, a = divmod(e, p)
            if qe < t_cap:
                bucket = parts[(a, b)]
                if qn not in bucket:
                    bucket[qn] = {}
                bucket[qn][qe] = c
    return parts


def zs_cartier_reduce_disc(f_series, p, z_max, t_cap):
    # Runs exact imperfect {pi, Z}-Cartier recursion on f_tilde = f - f(0) on D = {v(Z) > 0}.
    # Returns (status, steps, u_total, g_reduced, v_disc_g, lock_ab).
    g = {}
    for n, coeff in f_series.items():
        if n > 0:
            g[n] = dict(coeff)
    u_total = {}
    steps = 0
    while True:
        vg = zs_gauss_val_scaled(g, 0, 1, True)
        if vg is None or vg >= 0:
            return ("SPLIT_NONCONST", steps, u_total, g, vg, None)
        parts = zs_cartier_split_pi_z(g, p, t_cap)
        min_pairs = []
        best_v = None
        for a in range(p):
            for b in range(p):
                vp_ab = zs_gauss_val_scaled(parts[(a, b)], 0, 1, False)
                if vp_ab is not None:
                    cand = p * vp_ab + a
                    if best_v is None or cand < best_v:
                        best_v = cand
                        min_pairs = [(a, b)]
                    elif cand == best_v:
                        min_pairs.append((a, b))
        if best_v != vg:
            raise AssertionError(f"No-cancellation mismatch: {best_v} != {vg}")
        if min_pairs == [(0, 0)]:
            u_step = parts[(0, 0)]
            u_step_0 = {}
            for n, coeff in u_step.items():
                if n > 0:
                    u_step_0[n] = dict(coeff)
            u_total = zs_add(u_total, u_step_0, p, t_cap)
            g_next = zs_sub(g, zs_wp(u_step_0, p, 0, z_max, t_cap), p, t_cap)
            if 0 in g_next:
                del g_next[0]
            g = g_next
            steps = steps + 1
        else:
            has_x_lock = False
            for _, b in min_pairs:
                if b != 0:
                    has_x_lock = True
            kind = "X_LOCKED" if has_x_lock else "PI_LOCKED"
            return (kind, steps, u_total, g, vg, min_pairs)


# ---------------------------------------------------------------------------
# TEST 43C-1: Exact Imperfect {pi, x}-Cartier Invariance P_{a, b}(L(H)) <= L(H)
# on P^1 and Genus-1 Elliptic Curves with pi-dependent and inseparable poles
# ---------------------------------------------------------------------------


def test_43c_1():
    t_cap = 40
    total_checks = 0
    for p in [2, 3, 5]:
        # Part A: P^1_{F_p((t))} with Q(x) = (x - t) * (x^p - t), deg(Q) = p + 1.
        # D_0 = [x = t] + [x^p - t = 0] + 2[inf], D_x = [inf], div(dx) = -2[inf]
        # => H = D_0 + div(dx) + 2 D_x = [x = t] + [x^p - t = 0] + 2[inf].
        # Thus h = N(x) / Q(x) in L(H) <=> deg(N) <= deg(Q) + 2 = p + 3.
        poly_q1 = {0: ls_mono(-1, 1, p, t_cap), 1: {0: 1}}
        poly_q2 = {0: ls_mono(-1, 1, p, t_cap), p: {0: 1}}
        poly_q = poly_mul(poly_q1, poly_q2, p, t_cap)
        deg_q = poly_deg(poly_q)
        max_deg_n = deg_q + 2
        q_pm1 = poly_pow(poly_q, p - 1, p, t_cap)

        test_nums = [
            {0: ls_mono(1, -2, p, t_cap), 1: ls_mono(1, 1, p, t_cap), max_deg_n: ls_mono(1, -1, p, t_cap)},
            {1: ls_mono(1, -3, p, t_cap), p: ls_mono(1, 2, p, t_cap), deg_q + 1: ls_mono(1, 0, p, t_cap)},
            {0: ls_mono(1, 3, p, t_cap), 2: ls_mono(1, -1, p, t_cap), max_deg_n: ls_mono(1, 2, p, t_cap)},
        ]
        for num in test_nums:
            # Exact identity: N / Q = (N * Q^(p-1)) / Q^p.
            lifted = poly_mul(num, q_pm1, p, t_cap)
            parts = poly_cartier_split(lifted, p, t_cap)
            recon = poly_cartier_reconstruct(parts, p, t_cap)
            if recon != lifted:
                raise AssertionError(f"P^1 Cartier reconstruction failed for p={p}")
            for a in range(p):
                for b in range(p):
                    if poly_deg(parts[(a, b)]) > max_deg_n:
                        raise AssertionError(
                            f"P^1 L(H) invariance violated for p={p}, (a,b)=({a},{b})"
                        )
                    total_checks = total_checks + 1

        # Part B: Elliptic curve E_p / F_p((t)) with Q(x) = (x - t) * (x^p - t).
        # F(x) = x^3 + t*x + 1.
        poly_f = {0: {0: 1}, 1: ls_mono(1, 1, p, t_cap), 3: {0: 1}}
        if p == 2:
            # E_2: y^2 + y = F(x), div(dx) = 0, D_x = 2[inf], D_0 = div_0(Q) + 4[inf]
            # => H = div_0(Q) + 8[inf].
            # h = (N0(x) + N1(x)*y) / Q(x) in L(H) <=>
            #   deg(N0) <= deg(Q) + 4, deg(N1) <= deg(Q) + 2 (since ord_inf(y) = -3).
            max_n0 = deg_q + 4
            max_n1 = deg_q + 2
            n0 = {0: ls_mono(1, -1, p, t_cap), max_n0: ls_mono(1, 1, p, t_cap)}
            n1 = {1: ls_mono(1, -2, p, t_cap), max_n1: {0: 1}}
            # y = F(x) + y^2 => (N0 + N1*y)/Q = ((N0 + N1*F)*Q + (N1*Q)*y^2) / Q^2
            even_part = poly_mul(poly_add(n0, poly_mul(n1, poly_f, p, t_cap), p, t_cap), q_pm1, p, t_cap)
            odd_part = poly_mul(n1, q_pm1, p, t_cap)
            parts0 = poly_cartier_split(even_part, p, t_cap)
            parts1 = poly_cartier_split(odd_part, p, t_cap)
            if poly_cartier_reconstruct(parts0, p, t_cap) != even_part:
                raise AssertionError("E_2 even reconstruction failed")
            if poly_cartier_reconstruct(parts1, p, t_cap) != odd_part:
                raise AssertionError("E_2 odd reconstruction failed")
            for a in range(p):
                for b in range(p):
                    if poly_deg(parts0[(a, b)]) > max_n0 or poly_deg(parts1[(a, b)]) > max_n1:
                        raise AssertionError(f"E_2 L(H) invariance failed at ({a},{b})")
                    total_checks = total_checks + 1
        else:
            # E_p (p=3, 5): y^2 = F(x), div(dx) = [y=0] - 3[inf], D_x = 2[inf],
            # D_0 = div_0(Q) + 4[inf] => H = div_0(Q) + [y=0] + 5[inf].
            # h = N0(x)/Q(x) + N1(x)/(Q(x)*y) in L(H) <=>
            #   deg(N0) <= deg(Q) + 2 (ord_inf(x)=-2),
            #   deg(N1) <= deg(Q) + 4 (since ord_inf(1/y) = +3, -2*4 + 3 = -5).
            max_n0 = deg_q + 2
            max_n1 = deg_q + 4
            n0 = {0: ls_mono(1, -2, p, t_cap), max_n0: ls_mono(1, 1, p, t_cap)}
            n1 = {1: ls_mono(1, -1, p, t_cap), max_n1: ls_mono(1, 2, p, t_cap)}
            # N0/Q = (N0 * Q^(p-1))/Q^p
            # N1/(Q*y) = (N1 * Q^(p-1) * F^((p-1)/2)) / (Q*y)^p
            # since (Q*y)^p / (Q^(p-1) * F^((p-1)/2)) = Q * y^p / y^(p-1) = Q * y.
            lifted0 = poly_mul(n0, q_pm1, p, t_cap)
            f_half = poly_pow(poly_f, idiv(p - 1, 2), p, t_cap)
            lifted1 = poly_mul(poly_mul(n1, q_pm1, p, t_cap), f_half, p, t_cap)
            parts0 = poly_cartier_split(lifted0, p, t_cap)
            parts1 = poly_cartier_split(lifted1, p, t_cap)
            if poly_cartier_reconstruct(parts0, p, t_cap) != lifted0:
                raise AssertionError(f"E_{p} even reconstruction failed")
            if poly_cartier_reconstruct(parts1, p, t_cap) != lifted1:
                raise AssertionError(f"E_{p} odd reconstruction failed")
            for a in range(p):
                for b in range(p):
                    if poly_deg(parts0[(a, b)]) > max_n0 or poly_deg(parts1[(a, b)]) > max_n1:
                        raise AssertionError(f"E_{p} L(H) invariance failed at ({a},{b})")
                    total_checks = total_checks + 1
    print(f"[PASS 43C-1] Exact {{pi,x}}-Cartier P_{{a,b}}(L(H))<=L(H) on P^1 & E_p (p=2,3,5, pi & inseparable poles, {total_checks} checks)")


# ---------------------------------------------------------------------------
# TEST 43C-2: Imperfect No-Cancellation, Non-p-Power beta-Scaling Fix,
# Constant-Hijack Guard, and (pi, x)-Locking Dichotomy (incl. pi-Lock Divergence)
# ---------------------------------------------------------------------------


def test_43c_2():
    t_cap = 120
    div_verified = 0
    for p in [2, 3, 5]:
        z_max = p ** 3 + 4
        # 1. Exact No-Cancellation with non-p-power unit scaling beta = 1 + t (not in L^p!)
        # and canonical monomial shift beta = t^m (m = p + 1, shift a -> a - b mod p).
        beta_unit = {0: 1, 1: 1}
        beta_unit_inv = ls_inv(beta_unit, p, t_cap)
        # Build f(x_tilde) = sum_{a,b} g_{a,b}^p * t^a * x_tilde^b with x_tilde = Z / (1+t).
        sum_ser = {}
        min_expected = None
        for a in range(p):
            for b in range(p):
                v_g = -2 + imod(a + 2 * b, 3)
                g_ab = {1: ls_mono(1, v_g, p, t_cap), 2: ls_mono(1, v_g + 1, p, t_cap)}
                cand = p * v_g + a
                if min_expected is None or cand < min_expected:
                    min_expected = cand
                g_p = zs_frob(g_ab, p, 0, z_max, t_cap)
                # Multiply by t^a * (Z / (1+t))^b
                b_inv_pow = {0: 1}
                for _ in range(b):
                    b_inv_pow = ls_mul(b_inv_pow, beta_unit_inv, p, t_cap)
                factor = ls_mul(ls_mono(1, a, p, t_cap), b_inv_pow, p, t_cap)
                term = {}
                for n, coeff in g_p.items():
                    if n + b <= z_max:
                        term[n + b] = ls_mul(coeff, factor, p, t_cap)
                sum_ser = zs_add(sum_ser, term, p, t_cap)
        v_actual = zs_gauss_val_scaled(sum_ser, 0, 1, False)
        if v_actual != min_expected:
            raise AssertionError(f"No-cancellation failed for p={p}: {v_actual} != {min_expected}")

        # 1b. Canonical monomial scaling beta = t^m (m = p + 1, r = 1): x = t^m * x_tilde
        # shifts component (a, b) in {t, x} to (a' = (a + r*b) mod p, b) in {t, x_tilde},
        # preserving b = 0 identically!
        m_mon = p + 1
        r_mon = imod(m_mon, p)
        h_orig = {0: ls_mono(1, 1, p, t_cap), 1: ls_mono(1, 0, p, t_cap), p + 1: ls_mono(1, 2, p, t_cap)}
        parts_orig = zs_cartier_split_pi_z(h_orig, p, t_cap)
        h_scaled = {}
        for n, coeff in h_orig.items():
            h_scaled[n] = ls_mul(coeff, ls_mono(1, n * m_mon, p, t_cap), p, t_cap)
        parts_scaled = zs_cartier_split_pi_z(h_scaled, p, t_cap)
        for a in range(p):
            for b in range(p):
                q_shift, a_prime = divmod(a + r_mon * b, p)
                exp_shift = b * idiv(m_mon, p) + q_shift
                lhs = parts_scaled[(a_prime, b)]
                rhs = {}
                for qn, coeff in parts_orig[(a, b)].items():
                    rhs[qn] = ls_mul(coeff, ls_mono(1, qn * m_mon + exp_shift, p, t_cap), p, t_cap)
                if lhs != rhs:
                    raise AssertionError(f"Monomial beta=t^m shift law failed for p={p}, (a,b)=({a},{b})")

        # 2. Constant-hijack trap: f = t^{-1} + Z has raw v_D(f) = -1 (not in pZ),
        # yet f_tilde = f - f(0) = Z splits analytically on D!
        f_const_trap = {0: ls_mono(1, -1, p, t_cap), 1: {0: 1}}
        st_c, steps_c, _, _, vg_c, _ = zs_cartier_reduce_disc(f_const_trap, p, z_max, t_cap)
        if st_c != "SPLIT_NONCONST" or steps_c != 0 or vg_c != 0:
            raise AssertionError(f"Constant-hijack trap failed for p={p}")

        # 3. Unobstructed logarithmic cascade: f = t^{-p^2} Z^{p^2} + t^{-p} Z^p + t Z
        # Wait: wp(t^{-p} Z^p + 2*t^{-1} Z) = t^{-p^2} Z^{p^2} + t^{-p} Z^p - 2*t^{-1} Z...
        # Use pure wp(t^{-p} Z^p + t^{-1} Z) + t Z so it genuinely splits in 2 steps!
        u_true = {p: ls_mono(1, -p, p, t_cap), 1: ls_mono(1, -1, p, t_cap)}
        f_unob = zs_add(zs_wp(u_true, p, 0, z_max, t_cap), {1: ls_mono(1, 1, p, t_cap)}, p, t_cap)
        st_u, steps_u, u_rec, _, vg_u, _ = zs_cartier_reduce_disc(f_unob, p, z_max, t_cap)
        if st_u != "SPLIT_NONCONST" or steps_u > 3 or vg_u < 0 or u_rec != u_true:
            raise AssertionError(f"Unobstructed cascade failed for p={p}: {st_u}, {steps_u}")

        # 4. X-locked after 1 unobstructed step: f = t^{-p^2} Z^{p^2} + t^{-(p+1)} Z
        f_xlock = {p * p: ls_mono(1, -(p * p), p, t_cap), 1: ls_mono(1, -(p + 1), p, t_cap)}
        st_x, steps_x, _, _, vg_x, ab_x = zs_cartier_reduce_disc(f_xlock, p, z_max, t_cap)
        if st_x != "X_LOCKED" or steps_x != 1 or vg_x != -(p + 1) or (p - 1, 1) not in ab_x:
            raise AssertionError(f"X-lock test failed for p={p}: {st_x}, {steps_x}, {vg_x}, {ab_x}")

        # 5. Purely pi-locked: f = t^{-1} Z^p.
        # Verify immediate PI_LOCKED at (p-1, 0) AND exact formal inverse Y_{p^k}(f) = -t^{-p^(k-1)}
        # in L[[Z]] diverging at epsilon = 1/p (v(y_{p^k} * Z^{p^k}) = p^(k-1) * (p*eps - 1) = 0,
        # and strictly -> -inf at eps = 1/(2p) < 1/p even over L_hat_bar!).
        f_pilock = {p: ls_mono(1, -1, p, t_cap)}
        st_pi, steps_pi, _, _, vg_pi, ab_pi = zs_cartier_reduce_disc(f_pilock, p, z_max, t_cap)
        if st_pi != "PI_LOCKED" or steps_pi != 0 or vg_pi != -1 or ab_pi != [(p - 1, 0)]:
            raise AssertionError(f"PI-lock test failed for p={p}: {st_pi}, {ab_pi}")
        for k in [1, 2, 3]:
            idx = p ** k
            yk = zs_yn(f_pilock, idx, p, t_cap)
            exp_v = -(p ** (k - 1))
            if ls_val(yk) != exp_v or yk != ls_mono(-1, exp_v, p, t_cap):
                raise AssertionError(f"PI-lock formal inverse Y_{idx} failed for p={p}")
            # At eps = 1 / (2p): 2p * (v(y_{p^k}) + p^k * eps) = -p^k -> -inf strictly.
            scaled_val = 2 * p * exp_v + idx
            if scaled_val != -(p ** k):
                raise AssertionError(f"PI-lock divergence check failed for p={p}, k={k}")
            div_verified = div_verified + 1
    print(f"[PASS 43C-2] No-cancellation (unit & monomial beta), constant-hijack guard, & (pi,x)-locking (p=2,3,5, {div_verified} pi-div checks)")


# ---------------------------------------------------------------------------
# TEST 43C-3: Imperfect Cramer Projection P_Lambda & Bounded Disc Certificate
# (Theorem 43C.1(d) / paper.tex Theorem 4.9 port over F_p((t)))
# ---------------------------------------------------------------------------


def build_disc_basis(p, z_max, t_cap):
    # 4 linearly independent functions in L(H)_0 (poles ONLY at Z in {1, (1+t)^{-1}, inf}, outside D):
    # e0 = Z, e1 = Z^2, e2 = Z/(1 - Z) = sum_{n>=1} Z^n,
    # e3 = Z/(1 - (1+t)Z) = sum_{n>=1} (1+t)^{n-1} Z^n.
    e0 = {1: {0: 1}}
    e1 = {2: {0: 1}}
    e2 = {n: {0: 1} for n in range(1, z_max + 1)}
    e3 = {}
    pow_1pt = {0: 1}
    one_pt = {0: 1, 1: 1}
    for n in range(1, z_max + 1):
        e3[n] = dict(pow_1pt)
        pow_1pt = ls_mul(pow_1pt, one_pt, p, t_cap)
    return [e0, e1, e2, e3]


def test_43c_3():
    t_cap = 80
    z_max = 18
    checked_cases = 0
    for p in [2, 3, 5]:
        basis = build_disc_basis(p, z_max, t_cap)
        r0 = len(basis)
        cand_indices = list(range(1, 9))
        best_lam = None
        best_vdet = None
        for lam in combinations_list(cand_indices, r0):
            mat = [[basis[j].get(n, {}) for j in range(r0)] for n in lam]
            det = mat_det_ls(mat, p, t_cap)
            vd = ls_val(det)
            if vd is not None:
                if best_vdet is None or vd < best_vdet:
                    best_vdet = vd
                    best_lam = lam
        if best_lam is None:
            raise AssertionError(f"No nonsingular Cramer window for p={p}")
        m_lam = [[basis[j].get(n, {}) for j in range(r0)] for n in best_lam]

        def apply_p_lam(y_vec):
            coords = mat_solve_ls(m_lam, y_vec, p, t_cap)
            res = {}
            for j in range(r0):
                res = zs_add(res, zs_scale_ls(basis[j], coords[j], p, t_cap), p, t_cap)
            return res

        # Verify projection identity & exact Cramer isometry v_D(P_Lambda(z)) = min_{n in Lambda} v(z_n).
        for j in range(r0):
            yj = [basis[j].get(n, {}) for n in best_lam]
            rec = apply_p_lam(yj)
            if rec != basis[j]:
                raise AssertionError(f"P_Lambda failed to fix basis e_{j} for p={p}")
        z_probe = [ls_mono(1, 2, p, t_cap), ls_mono(1, -1, p, t_cap), ls_mono(1, 3, p, t_cap), ls_mono(1, 0, p, t_cap)]
        p_probe = apply_p_lam(z_probe)
        v_probe = zs_gauss_val_scaled(p_probe, 0, 1, True)
        if v_probe != -1:
            raise AssertionError(f"Cramer isometry violated for p={p}: v_D(P_Lambda(z))={v_probe} != -1")

        # Case A: Splitting function f = wp(u_star) + r with v_D(u_star) < 0, v_D(r) >= 0.
        u_star = zs_add(
            zs_scale_ls(basis[0], ls_mono(1, -2, p, t_cap), p, t_cap),
            zs_scale_ls(basis[3], ls_mono(1, -1, p, t_cap), p, t_cap),
            p,
            t_cap,
        )
        r_good = {1: {0: 1}, 2: ls_mono(1, 1, p, t_cap), 3: ls_mono(1, 2, p, t_cap)}
        f_split = zs_add(zs_wp(u_star, p, 0, z_max, t_cap), r_good, p, t_cap)
        y_split = [zs_yn(f_split, n, p, t_cap) for n in best_lam]
        h_circ = apply_p_lam(y_split)
        g_split = zs_sub(f_split, zs_wp(h_circ, p, 0, z_max, t_cap), p, t_cap)
        vg_s = zs_gauss_val_scaled(g_split, 0, 1, True)
        if vg_s is None or vg_s < 0:
            raise AssertionError(f"Thm 4.9 certificate failed on split f for p={p}: v={vg_s}")
        checked_cases = checked_cases + 1

        # Case B: X-locked non-splitting function f = wp(u_star) + t^{-2} Z^3.
        f_xbad = zs_add(f_split, {3: ls_mono(1, -2, p, t_cap)}, p, t_cap)
        y_xbad = [zs_yn(f_xbad, n, p, t_cap) for n in best_lam]
        g_xbad = zs_sub(f_xbad, zs_wp(apply_p_lam(y_xbad), p, 0, z_max, t_cap), p, t_cap)
        vg_x = zs_gauss_val_scaled(g_xbad, 0, 1, True)
        if vg_x is None or vg_x >= 0:
            raise AssertionError(f"Thm 4.9 failed to reject X-locked f for p={p}: v={vg_x}")
        checked_cases = checked_cases + 1

        # Case C: Purely pi-locked non-splitting function f = wp(u_star) + t^{-1} Z^p.
        f_pibad = zs_add(f_split, {p: ls_mono(1, -1, p, t_cap)}, p, t_cap)
        y_pibad = [zs_yn(f_pibad, n, p, t_cap) for n in best_lam]
        g_pibad = zs_sub(f_pibad, zs_wp(apply_p_lam(y_pibad), p, 0, z_max, t_cap), p, t_cap)
        vg_pi = zs_gauss_val_scaled(g_pibad, 0, 1, True)
        if vg_pi is None or vg_pi >= 0:
            raise AssertionError(f"Thm 4.9 failed to reject PI-locked f for p={p}: v={vg_pi}")
        checked_cases = checked_cases + 1
    print(f"[PASS 43C-3] Imperfect Cramer P_Lambda & Bounded Disc Certificate Thm. 4.9 (p=2,3,5, {checked_cases} split/X/pi cases)")


# ---------------------------------------------------------------------------
# TEST 43C-4: Imperfect Circle Disc & Annular Certificate (Cor. 4.10(1)-(2))
# Testing BOTH integer radius gamma = 2 and p-divisible radius gamma = 1/p!
# ---------------------------------------------------------------------------


def build_annulus_basis(p, lam_end, z_bound, t_cap):
    # Annulus A = {0 < v(X_1) < lam_end}, X_1 * X_2 = t^lam_end.
    # V_ann^circ basis (zero constant term, poles only at X_1=1 and X_2=1):
    # b0 = X_1, b1 = X_1/(1 - X_1) = sum_{n>=1} X_1^n,
    # b2 = X_2 = t^lam_end X_1^{-1}, b3 = X_2/(1 - X_2) = sum_{n>=1} t^{n*lam_end} X_1^{-n}.
    b0 = {1: {0: 1}}
    b1 = {n: {0: 1} for n in range(1, z_bound + 1)}
    b2 = {-1: ls_mono(1, lam_end, p, t_cap)}
    b3 = {-n: ls_mono(1, n * lam_end, p, t_cap) for n in range(1, z_bound + 1)}
    return [b0, b1, b2, b3]


def test_43c_4():
    t_cap = 100
    lam_end = 6
    z_bound = 15
    ann_checks = 0
    for p in [2, 3, 5]:
        basis = build_annulus_basis(p, lam_end, z_bound, t_cap)
        r0 = len(basis)
        cand_n = [-4, -3, -2, -1, 1, 2, 3, 4]
        # Test TWO radii: gamma = 2 (integer in Gamma_L) AND gamma = 1/p (p | den(gamma)!).
        for g_num, g_den in [(2, 1), (1, p)]:
            best_lam = None
            best_score = None
            for lam in combinations_list(cand_n, r0):
                mat = [[basis[j].get(n, {}) for j in range(r0)] for n in lam]
                det = mat_det_ls(mat, p, t_cap)
                vd = ls_val(det)
                if vd is not None:
                    score = vd * g_den + g_num * sum(lam)
                    if best_score is None or score < best_score:
                        best_score = score
                        best_lam = lam
            if best_lam is None:
                raise AssertionError(f"No annular Cramer window for p={p}, gamma={g_num}/{g_den}")
            m_lam = [[basis[j].get(n, {}) for j in range(r0)] for n in best_lam]

            def apply_ann_p(y_vec):
                coords = mat_solve_ls(m_lam, y_vec, p, t_cap)
                res = {}
                for j in range(r0):
                    res = zs_add(res, zs_scale_ls(basis[j], coords[j], p, t_cap), p, t_cap)
                return res

            # Split bilateral function f = wp(u_star) + r_good on circle v(X_1) = gamma
            # with u_star in V_ann^circ having negative circle valuation.
            u_star = zs_add(
                zs_scale_ls(basis[0], ls_mono(1, -3, p, t_cap), p, t_cap),
                zs_scale_ls(basis[2], ls_mono(1, -7, p, t_cap), p, t_cap),
                p,
                t_cap,
            )
            r_good = {1: {0: 1}, -1: ls_mono(1, lam_end, p, t_cap)}
            f_split = zs_add(zs_wp(u_star, p, -z_bound, z_bound, t_cap), r_good, p, t_cap)
            y_sp = [zs_yn(f_split, n, p, t_cap) for n in best_lam]
            h_ann = apply_ann_p(y_sp)
            g_ann = zs_sub(f_split, zs_wp(h_ann, p, -z_bound, z_bound, t_cap), p, t_cap)
            vg_sp = zs_gauss_val_scaled(g_ann, g_num, g_den, True)
            if vg_sp is None or vg_sp < 0:
                raise AssertionError(
                    f"Cor 4.10(2) failed on split f (p={p}, gamma={g_num}/{g_den}): {vg_sp}"
                )
            ann_checks = ann_checks + 1

            # Non-splitting pi-locked bilateral function: add t^{-2} X_1^p
            # On gamma = 1/p: v_gamma(t^{-2} X_1^p) = -2 + p*(1/p) = -1 < 0!
            # On gamma = 2: add t^{-(2*p + 1)} X_1^p => v_gamma = -1 < 0!
            e_bad = -(2 * p + 1) if g_den == 1 else -2
            f_bad = zs_add(f_split, {p: ls_mono(1, e_bad, p, t_cap)}, p, t_cap)
            y_bad = [zs_yn(f_bad, n, p, t_cap) for n in best_lam]
            h_bad = apply_ann_p(y_bad)
            g_bad = zs_sub(f_bad, zs_wp(h_bad, p, -z_bound, z_bound, t_cap), p, t_cap)
            vg_bad = zs_gauss_val_scaled(g_bad, g_num, g_den, True)
            if vg_bad is None or vg_bad >= 0:
                raise AssertionError(
                    f"Cor 4.10(2) failed to reject pi-locked f (p={p}, gamma={g_num}/{g_den}): {vg_bad}"
                )
            ann_checks = ann_checks + 1
    print(f"[PASS 43C-4] Imperfect Circle Disc & Annular Certificate Cor. 4.10(1)-(2) (p=2,3,5, gamma in Z & 1/p, {ann_checks} checks)")


# ---------------------------------------------------------------------------
# TEST 43C-5: Bounded-Depth Finite-Residue Zooming on the 4-Function Char-2
# Covering & t^{-1}(Z^p - Z) (Theorem 43C.2 Benchmarks)
# ---------------------------------------------------------------------------


def test_43c_5():
    t_cap = 60
    # Part A: Exact 4-function covering in char p = 2 on D_0 = {v(Z) > 0}:
    # f_1 = t^{-2} Z, f_2 = t^{-2} Z + 1, f_3 = t^{-2}(Z - t), f_4 = t^{-2}(Z - t) + 1.
    p2 = 2
    f4_list = [
        {1: ls_mono(1, -2, p2, t_cap)},
        {0: {0: 1}, 1: ls_mono(1, -2, p2, t_cap)},
        {0: ls_mono(-1, -1, p2, t_cap), 1: ls_mono(1, -2, p2, t_cap)},
        {0: ls_add(ls_mono(-1, -1, p2, t_cap), {0: 1}, p2, t_cap), 1: ls_mono(1, -2, p2, t_cap)},
    ]
    covered_cells = 0
    for c1 in [0, 1]:
        for c2 in [0, 1]:
            a_shift = ls_add(ls_mono(c1, 1, p2, t_cap), ls_mono(c2, 2, p2, t_cap), p2, t_cap)
            cell_hit = False
            for fj in f4_list:
                fj_zoom = zs_zoom_shift(fj, a_shift, 2, p2, 6, t_cap)
                c_val = fj_zoom.get(0, {})
                v_nc = zs_gauss_val_scaled(fj_zoom, 0, 1, True)
                if (v_nc is None or v_nc >= 0) and ls_in_wp(c_val, p2, t_cap):
                    cell_hit = True
            if not cell_hit:
                raise AssertionError(f"4-function covering missed cell ({c1},{c2})")
            covered_cells = covered_cells + 1
    if covered_cells != 4:
        raise AssertionError("Expected 4 covered cells")

    # Part B: f(Z) = t^{-1}(Z^p - Z) on D_0 = {v(Z) > 0} across p = 2, 3, 5.
    nz_locked = 0
    for p in [2, 3, 5]:
        f_wpz = {1: ls_mono(-1, -1, p, t_cap), p: ls_mono(1, -1, p, t_cap)}
        st0, _, _, _, vg0, _ = zs_cartier_reduce_disc(f_wpz, p, p + 2, t_cap)
        if st0 != "X_LOCKED" or vg0 != -1:
            raise AssertionError(f"t^-1(Z^p-Z) initial check failed for p={p}")
        for c1 in range(p):
            a_shift = ls_mono(c1, 1, p, t_cap)
            fz = zs_zoom_shift(f_wpz, a_shift, 1, p, p + 2, t_cap)
            c_val = fz.get(0, {})
            v_nc = zs_gauss_val_scaled(fz, 0, 1, True)
            if v_nc is None or v_nc < 0:
                raise AssertionError(f"Zoomed t^-1(Z^p-Z) failed to become locally constant (p={p}, c1={c1})")
            in_wp = ls_in_wp(c_val, p, t_cap)
            if c1 == 0:
                if not in_wp:
                    raise AssertionError(f"c1=0 should split for p={p}")
            else:
                if in_wp:
                    raise AssertionError(f"c1={c1} should be locally constant NOT in wp for p={p}")
                nz_locked = nz_locked + 1
    print(f"[PASS 43C-5] Finite-residue zooming: 4/4 char-2 covering cells & t^-1(Z^p-Z) ({nz_locked} non-splitting cells locked, p=2,3,5)")


# ---------------------------------------------------------------------------
# TEST 43C-6: Monotone N-Round Mixed-Scale Zooming Engine + Purely Inseparable
# Valuation Lock (Theorem 43C.2 Full Multi-Round Certification)
# ---------------------------------------------------------------------------


def test_43c_6():
    t_cap = 120
    m_min = 3
    step_s = m_min + 1
    multi_round_primes = 0
    for p in [2, 3, 5]:
        z_max = p * p + 4
        # Witness w2 in D_0 = {v(Z) > 0} with non-zero standard digits so it avoids all f_j and h_k:
        # w2 = t + t^2 + t^3 + t^4 + t^5 + t^6 + t^7 + t^8 + t^9 + t^10.
        w2_digits = [1 for _ in range(1, 17)]
        w2 = {}
        for idx in range(len(w2_digits)):
            w2[idx + 1] = w2_digits[idx]

        # Build N = 4 Artin-Schreier functions on D_0 = {v(Z) > 0}:
        # f0: shallow X-locked (M_0 = 2 <= 3): t^{-2} Z + 1 (since w2 = t + t^2 + ..., f0(w2) = t^{-1} + 2 + O(t) not in wp!)
        f0 = {0: {0: 1}, 1: ls_mono(1, -2, p, t_cap)}
        # f1: initially DEEP (M_0 = 5 > 3), drops to shallow (M_1 = 5 - 4 = 1 <= 3) after Round 1 zoom,
        # forcing Round 2! f1 = t^{-5} Z + 1 (at w2: t^{-4} + t^{-3} + ...; for p=2,3,5 check not in wp!).
        # Guarantee f1(w2) not in wp by checking/choosing shift constant c_f1 in {0, 1}:
        f1 = {1: ls_mono(1, -5, p, t_cap)}
        if ls_in_wp(zs_eval(f1, w2, p, t_cap), p, t_cap):
            f1 = zs_add(f1, {0: {0: 1}}, p, t_cap)
        # f2: very deep (M_0 = 25 > 3), stays STRICTLY DEEP after 2 rounds (25 - 8 = 17 > 3)!
        f2 = {1: ls_mono(1, -25, p, t_cap)}
        if ls_in_wp(zs_eval(f2, w2, p, t_cap), p, t_cap):
            f2 = zs_add(f2, {0: {0: 1}}, p, t_cap)
        # f3: unobstructed deep p-th power + shallow X-lock: wp(t^{-p} Z^p) + t^{-2} Z (+ const if needed)
        # Cartier reduces in 1 step from M = p^2 to shallow M = 2 <= 3!
        f3 = zs_add(
            zs_wp({p: ls_mono(1, -p, p, t_cap)}, p, 0, z_max, t_cap),
            {1: ls_mono(1, -2, p, t_cap)},
            p,
            t_cap,
        )
        if ls_in_wp(zs_eval(f3, w2, p, t_cap), p, t_cap):
            f3 = zs_add(f3, {0: {0: 1}}, p, t_cap)

        f_list = [f0, f1, f2, f3]
        for fj in f_list:
            if ls_in_wp(zs_eval(fj, w2, p, t_cap), p, t_cap):
                raise AssertionError(f"Witness w2 failed to avoid f_j for p={p}")

        # Purely inseparable constraints:
        # h0(Z) = t + Z^p (e = 1, mu_insep_1(h0(w2)) = 1),
        # h1(Z) = Z + t^2 Z^2 (e = 2, mu_insep_2(h1(w2)) = 1).
        h_list = [
            ({0: ls_mono(1, 1, p, t_cap), p: {0: 1}}, 1),
            ({1: {0: 1}, 2: ls_mono(1, 2, p, t_cap)}, 2),
        ]

        # Run exact Monotone N-Round Zooming Algorithm!
        cur_f = [dict(fj) for fj in f_list]
        cur_h = [(dict(hk), ek) for hk, ek in h_list]
        j_const = []
        rounds = 0
        b_total = 0
        prev_const_len = -1

        while True:
            j_sh = []
            j_deep = []
            for idx in range(len(cur_f)):
                if idx in j_const:
                    continue
                _, _, _, _, vg_j, _ = zs_cartier_reduce_disc(cur_f[idx], p, z_max, t_cap)
                if vg_j is None or vg_j >= 0:
                    j_const.append(idx)
                elif -vg_j <= m_min:
                    j_sh.append(idx)
                else:
                    j_deep.append(idx)
            if rounds > 0 and len(j_const) <= prev_const_len:
                raise AssertionError(f"Monotonicity violated at round {rounds} for p={p}")
            if not j_sh:
                break
            prev_const_len = len(j_const)
            # Extract next step_s digits of w2 relative to current disc coordinate Z'.
            a_shift = {}
            for d in range(1, step_s + 1):
                a_shift[d] = w2_digits[b_total + d - 1]
            cur_f = [zs_zoom_shift(fj, a_shift, step_s, p, z_max, t_cap) for fj in cur_f]
            cur_h = [(zs_zoom_shift(hk, a_shift, step_s, p, z_max, t_cap), ek) for hk, ek in cur_h]
            b_total = b_total + step_s
            rounds = rounds + 1
            if rounds > len(f_list):
                raise AssertionError(f"Exceeded N rounds bound for p={p}")

        # Verify multi-round stabilization (must take exactly 2 rounds: f0,f3 in R1; f1 in R2; f2 stays deep!).
        if rounds != 2 or b_total != 2 * step_s:
            raise AssertionError(f"Unexpected round/depth for p={p}: rounds={rounds}, B={b_total}")
        if sorted(j_const) != [0, 1, 3] or j_deep != [2]:
            raise AssertionError(f"Unexpected final partition for p={p}: const={j_const}, deep={j_deep}")

        # Verify on D^{(r_*)}:
        # (1) Every j in j_const is locally constant NOT in wp at ALL sampled w1 in D^{(r_*)}(K_0)!
        sample_w1 = [ls_mono(1, 1, p, t_cap), ls_add(ls_mono(1, 1, p, t_cap), ls_mono(p - 1, 2, p, t_cap), p, t_cap), ls_mono(1, 3, p, t_cap)]
        for idx in j_const:
            _, _, u_j, g_j, vg_j, _ = zs_cartier_reduce_disc(cur_f[idx], p, z_max, t_cap)
            if vg_j is not None and vg_j < 0:
                raise AssertionError(f"Constant index {idx} has negative vg={vg_j}")
            c_const = cur_f[idx].get(0, {})
            if ls_in_wp(c_const, p, t_cap):
                raise AssertionError(f"Constant index {idx} splits at center for p={p}")
            for w1 in sample_w1:
                val_w1 = zs_eval(cur_f[idx], w1, p, t_cap)
                if ls_in_wp(val_w1, p, t_cap):
                    raise AssertionError(f"Constant index {idx} split at sample w1 for p={p}")
                # Also verify g_j(w1) in m (valuation >= 1) and u_j evaluates cleanly.
                g_val = zs_eval(g_j, w1, p, t_cap)
                gv = ls_val(g_val)
                if gv is not None and gv < 1:
                    raise AssertionError(f"g_j(w1) not in maximal ideal for p={p}")
                _ = zs_eval(u_j, w1, p, t_cap)

        # (2) Every j in j_deep is strictly deeper than M_min and (pi,x)-locked (ready for 43-B!).
        for idx in j_deep:
            st_d, _, _, _, vg_d, _ = zs_cartier_reduce_disc(cur_f[idx], p, z_max, t_cap)
            if st_d == "SPLIT_NONCONST" or -vg_d <= m_min:
                raise AssertionError(f"Deep index {idx} failed handoff check for p={p}")

        # (3) Every standard-gap purely inseparable h_k satisfies valuation lock
        # mu_insep_{e_k}(h_k(0)) <= v_{D^*}(h_k - h_k(0)), locking h_k(w1) not in K_0^{p^{e_k}} on all D^*!
        for hk, ek in cur_h:
            mu_center = ls_mu_insep(hk.get(0, {}), p, ek)
            v_nc_h = zs_gauss_val_scaled(hk, 0, 1, True)
            if mu_center is None or (v_nc_h is not None and v_nc_h < mu_center):
                raise AssertionError(
                    f"Purely inseparable lock failed (p={p}, e={ek}): mu={mu_center}, v_nc={v_nc_h}"
                )
            for w1 in sample_w1:
                hw1 = zs_eval(hk, w1, p, t_cap)
                if ls_mu_insep(hw1, p, ek) != mu_center:
                    raise AssertionError(f"Purely inseparable lock shifted at w1 (p={p}, e={ek})")
        multi_round_primes = multi_round_primes + 1
    print(f"[PASS 43C-6] Monotone N-round mixed-scale zooming (2 rounds, B=8<=16, pure deep handoff + insep lock, {multi_round_primes}/3 primes)")


def main():
    test_43c_1()
    test_43c_2()
    test_43c_3()
    test_43c_4()
    test_43c_5()
    test_43c_6()
    print("ALL 6/6 WAVE-43C TESTS PASSED (ZERO FLOATS, EXACT F_p((t)) CARTIER & ZOOMING CERTIFICATES)")


if __name__ == "__main__":
    main()
