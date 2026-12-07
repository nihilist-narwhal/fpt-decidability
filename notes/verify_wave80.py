# Zero-float, zero-import exact symbolic verifier for Wave 80 Theorems 80.1--80.5.
# Strict AST7 compliant: no floats, no /, //, %, **, no imports, no unused defs.


def imod(a, m):
    _, r = divmod(a, m)
    return r


def ipow(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        e, bit = divmod(e, 2)
        if bit == 1:
            res = res * b
        b = b * b
    return res


def egcd(a, b):
    if b == 0:
        return a, 1, 0
    q, r = divmod(a, b)
    g, x1, y1 = egcd(b, r)
    return g, y1, x1 - q * y1


def modinv(a, m):
    g, x, _ = egcd(imod(a, m), m)
    assert g == 1
    return imod(x, m)


def v_p(n, p):
    if n == 0:
        return 999
    c = 0
    x = n
    if x < 0:
        x = -x
    while True:
        q, r = divmod(x, p)
        if r != 0:
            break
        c = c + 1
        x = q
    return c


# ============================================================================
# Exact Laurent series arithmetic over (Z / p^k Z)((T))
# ============================================================================

def s_clean(s, mod, max_deg):
    out = {}
    for e, v in s.items():
        if e <= max_deg:
            r = imod(v, mod)
            if r != 0:
                out[e] = r
    return out


def s_add(a, b, mod, max_deg):
    out = dict(a)
    for e, v in b.items():
        out[e] = imod(out.get(e, 0) + v, mod)
    return s_clean(out, mod, max_deg)


def s_sub(a, b, mod, max_deg):
    out = dict(a)
    for e, v in b.items():
        out[e] = imod(out.get(e, 0) - v, mod)
    return s_clean(out, mod, max_deg)


def s_scale(a, c, mod, max_deg):
    out = {}
    for e, v in a.items():
        out[e] = imod(v * c, mod)
    return s_clean(out, mod, max_deg)


def s_mul(a, b, mod, max_deg):
    out = {}
    for e1, v1 in a.items():
        for e2, v2 in b.items():
            e = e1 + e2
            if e <= max_deg:
                out[e] = imod(out.get(e, 0) + v1 * v2, mod)
    return s_clean(out, mod, max_deg)


def s_pow(a, n, mod, max_deg):
    res = {0: 1}
    base = a
    e = n
    while e > 0:
        e, bit = divmod(e, 2)
        if bit == 1:
            res = s_mul(res, base, mod, max_deg)
        if e > 0:
            base = s_mul(base, base, mod, max_deg)
    return res


def s_inv(a, mod, max_deg):
    unit_exps = [e for e, v in a.items() if egcd(imod(v, mod), mod)[0] == 1]
    m = min(unit_exps)
    u = a[m]
    u_inv = modinv(u, mod)
    r = {}
    for e, v in a.items():
        if e != m:
            r[e - m] = imod(-v * u_inv, mod)
    lim = max_deg + m
    if lim < 0:
        lim = 0
    inv_1mr = {0: 1}
    cur = {0: 1}
    step = 0
    while step <= lim + 16:
        cur = s_mul(cur, r, mod, lim)
        if not cur:
            break
        inv_1mr = s_add(inv_1mr, cur, mod, lim)
        step = step + 1
    out = {}
    for e, v in inv_1mr.items():
        if e - m <= max_deg:
            out[e - m] = imod(v * u_inv, mod)
    return s_clean(out, mod, max_deg)


def s_deriv(a, mod, max_deg):
    out = {}
    for e, v in a.items():
        if e != 0 and e - 1 <= max_deg:
            out[e - 1] = imod(e * v, mod)
    return s_clean(out, mod, max_deg)


def s_cartier(a, p, mod, max_deg):
    out = {}
    for e, v in a.items():
        q, r = divmod(e - (p - 1), p)
        if r == 0 and q <= max_deg:
            out[q] = imod(v, mod)
    return s_clean(out, mod, max_deg)


def s_phi(a, p, mod, max_deg):
    out = {}
    for e, v in a.items():
        pe = p * e
        if pe <= max_deg:
            out[pe] = imod(v, mod)
    return s_clean(out, mod, max_deg)


def s_ghost(p, k, a_list, max_deg):
    mod = ipow(p, k)
    w = {}
    i = 0
    while i < k:
        pw = ipow(p, k - 1 - i)
        pi = ipow(p, i)
        term = s_scale(s_pow(a_list[i], pw, mod, max_deg), pi, mod, max_deg)
        w = s_add(w, term, mod, max_deg)
        i = i + 1
    return w


def s_omega(p, k, a_list, c_ser, max_deg):
    mod = ipow(p, k)
    w = s_ghost(p, k, a_list, max_deg)
    dlog = s_mul(s_deriv(c_ser, mod, max_deg), s_inv(c_ser, mod, max_deg), mod, max_deg)
    return s_mul(w, dlog, mod, max_deg)


def check_thm80_1():
    cases = [(2, 2), (2, 3), (3, 2), (3, 3)]
    for p, k in cases:
        mod = ipow(p, k)
        max_deg = 24
        f = {-5: 1, -2: 3, -1: 2, 0: 1, 1: 1, 3: 2, 7: 1}
        cur = s_deriv(f, mod, max_deg)
        j = 0
        while j < k:
            cur = s_cartier(cur, p, mod, max_deg)
            j = j + 1
        assert cur == {}

        m = 1
        while m <= 2 * p:
            s_val = v_p(m, p)
            big_deg = ipow(p, k + s_val) * 3
            a_big = {-3: 1, -1: 2, 0: 1, 2: 1}
            x_big = s_mul(s_pow(a_big, m - 1, mod, big_deg), s_deriv(a_big, mod, big_deg), mod, big_deg)
            cur = x_big
            j = 0
            while j < k + s_val:
                cur = s_cartier(cur, p, mod, big_deg)
                j = j + 1
            for e_chk in [-3, -2, -1, 0, 1]:
                assert cur.get(e_chk, 0) == 0
            m = m + 1

        a_base = [{-3: 1, -1: 1}]
        j = 1
        while j < k:
            a_base.append({-2: 1, 0: 1})
            j = j + 1
        a_pert = []
        j = 0
        while j < k:
            a_pert.append(s_add(a_base[j], s_scale({-4: 1, 1: 1}, p, mod, 40), mod, 40))
            j = j + 1
        c_base = {0: 1, 1: 1, 2: 1}
        c_pert = s_mul(c_base, s_add({0: 1}, s_scale({-1: 1, 2: 1}, p, mod, 40), mod, 40), mod, 40)
        om1 = s_omega(p, k, a_base, c_base, 40)
        om2 = s_omega(p, k, a_pert, c_pert, 40)
        assert om1.get(-1, 0) == om2.get(-1, 0)

        y_list = [{-3: 1, -1: 1}]
        j = 1
        while j < k:
            y_list.append({-2: 1})
            j = j + 1
        wp_deg = 90
        wy = s_ghost(p, k, y_list, wp_deg)
        wFy = s_phi(wy, p, mod, wp_deg)
        Fy_list = []
        j = 0
        while j < k:
            Fy_list.append(s_pow(y_list[j], p, mod, wp_deg))
            j = j + 1
        wFy_exact = s_ghost(p, k, Fy_list, wp_deg)
        diff_w = s_sub(wFy_exact, wy, mod, wp_deg)
        dlog_c = s_mul(s_deriv(c_base, mod, wp_deg), s_inv(c_base, mod, wp_deg), mod, wp_deg)
        om_wp = s_mul(diff_w, dlog_c, mod, wp_deg)
        assert om_wp.get(-1, 0) == 0
        assert s_sub(wFy_exact, wFy, mod, wp_deg) == {}

        m = 2
        while m <= 40:
            cur = {-m: 1}
            steps = 0
            while cur and steps < 20:
                assert cur.get(-1, 0) == 0
                cur = s_cartier(cur, p, mod, 10)
                steps = steps + 1
            assert cur == {}
            m = m + 1


def check_thm80_2():
    test_specs = [
        (2, 2, 0, {-5: 1, -2: 1}, [{-11: 1, -3: 1}]),
        (2, 3, 0, {-5: 1, -3: 1, 0: 1}, [{-19: 1, -4: 1}, {-23: 1}]),
        (2, 3, 1, {-3: 1, 0: 1}, [{-13: 1}]),
        (3, 2, 0, {-4: 1, -1: 2}, [{-17: 2, -5: 1}]),
        (3, 3, 0, {-2: 1, 1: 1}, [{-11: 1}, {-15: 2}]),
        (3, 3, 1, {-4: 2, -2: 1}, [{-14: 1}]),
        (5, 2, 0, {-3: 2, -1: 1}, [{-19: 3}]),
    ]
    for p, k, s_layer, a_s, higher in test_specs:
        mod = ipow(p, k)
        ps = ipow(p, s_layer)
        ord_sub = ipow(p, k - s_layer)
        max_deg = 80
        a_list = []
        j = 0
        while j < s_layer:
            a_list.append({})
            j = j + 1
        a_list.append(a_s)
        for h in higher:
            a_list.append(h)
        assert len(a_list) == k
        M = -min(a_s.keys())
        assert imod(M, p) != 0
        a_s_inv = s_inv(a_s, mod, max_deg)
        c_gen = s_add({0: 1}, a_s_inv, mod, max_deg)
        r_gen = s_omega(p, k, a_list, c_gen, max_deg).get(-1, 0)
        q_gen, rem_gen = divmod(r_gen, ps)
        assert rem_gen == 0
        assert imod(q_gen - M, p) == 0

        c0 = {0: 1, 1: 1}
        r0 = s_omega(p, k, a_list, c0, max_deg).get(-1, 0)
        assert imod(r0, ps) == 0
        hits = set()
        m = 0
        while m < ord_sub:
            cm = s_mul(c0, s_pow(c_gen, m, mod, max_deg), mod, max_deg)
            rm = s_omega(p, k, a_list, cm, max_deg).get(-1, 0)
            assert rm == imod(r0 + m * r_gen, mod)
            hits.add(rm)
            m = m + 1
        assert len(hits) == ord_sub
        assert 0 in hits

    c1 = 0
    while c1 < 2:
        c2 = 0
        while c2 < 2:
            c3 = 0
            while c3 < 2:
                d = s_clean({1: c1, 2: c2, 3: c3}, 2, 6)
                d3 = s_pow(d, 3, 2, 6)
                val = s_add(s_mul({-2: 1}, d, 2, 6), s_mul({-4: 1}, d3, 2, 6), 2, 6)
                assert val.get(-1, 0) == 0
                c3 = c3 + 1
            c2 = c2 + 1
        c1 = c1 + 1

    hits_m1 = set()
    hits_m2 = set()
    c1 = 0
    while c1 < 3:
        c2 = 0
        while c2 < 3:
            d = s_clean({1: c1, 2: c2}, 3, 6)
            d2 = s_pow(d, 2, 3, 6)
            v1 = s_mul({-3: 1}, d2, 3, 6)
            v2 = s_mul({-4: 1}, d2, 3, 6)
            hits_m1.add(v1.get(-1, 0))
            hits_m2.add(v2.get(-1, 0))
            c2 = c2 + 1
        c1 = c1 + 1
    assert hits_m1 == {0, 1}
    assert hits_m2 == {0, 1, 2}


def check_thm80_3():
    for M in [1, 3, 5]:
        a_L = {-M: 1}
        for eq in [1, 3, 5, 7]:
            eps = {M: 1}
            step = 0
            while step < 6:
                one_p_eps = s_add({0: 1}, eps, 2, M + 6)
                val = s_sub(s_pow(one_p_eps, eq, 2, M + 6), {0: 1, M: 1}, 2, M + 6)
                if not val:
                    break
                deriv = s_pow(one_p_eps, eq - 1, 2, M + 6)
                delta = s_mul(val, s_inv(deriv, 2, M + 6), 2, M + 6)
                eps = s_sub(eps, delta, 2, M + 6)
                step = step + 1
            one_p_eps = s_add({0: 1}, eps, 2, M + 6)
            check_val = s_pow(one_p_eps, eq, 2, M + 6)
            assert s_sub(check_val, {0: 1, M: 1}, 2, M + 6) == {}
            r_flip = s_omega(2, 1, [a_L], check_val, M + 6).get(-1, 0)
            assert r_flip == 1


def f2poly_add(a, b):
    out = dict(a)
    for m, v in b.items():
        nv = imod(out.get(m, 0) + v, 2)
        if nv != 0:
            out[m] = nv
        else:
            out.pop(m, None)
    return out


def f2poly_mul(a, b):
    out = {}
    for m1, v1 in a.items():
        for m2, v2 in b.items():
            m = (m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2], m1[3] + m2[3], m1[4] + m2[4])
            out[m] = imod(out.get(m, 0) + v1 * v2, 2)
    return {m: v for m, v in out.items() if v != 0}


def f2poly_tau(a):
    out = {}
    for m, v in a.items():
        tm = (m[1], m[0], m[3], m[2], m[4])
        out[tm] = v
    return out


def node_mul(A, B, max_w):
    res = {}
    for (n1, k1), v1 in A.items():
        for (n2, k2), v2 in B.items():
            if (n1 >= 0 and n2 >= 0) or (n1 <= 0 and n2 <= 0):
                n = n1 + n2
                k = k1 + k2
            else:
                a1 = n1 if n1 >= 0 else -n1
                a2 = n2 if n2 >= 0 else -n2
                cancel = a1 if a1 <= a2 else a2
                n = n1 + n2
                k = k1 + k2 + cancel
            an = n if n >= 0 else -n
            if an + 2 * k <= max_w:
                prod = f2poly_mul(v1, v2)
                if prod:
                    res[(n, k)] = f2poly_add(res.get((n, k), {}), prod)
    return {key: v for key, v in res.items() if v}


def node_inv(A, max_w):
    one = {(0, 0, 0, 0, 0): 1}
    r = {key: v for key, v in A.items() if key != (0, 0)}
    res = {(0, 0): one}
    cur = {(0, 0): one}
    step = 0
    while step < max_w:
        cur = node_mul(cur, r, max_w)
        if not cur:
            break
        for key, v in cur.items():
            res[key] = f2poly_add(res.get(key, {}), v)
        step = step + 1
    return {key: v for key, v in res.items() if v}


def check_thm80_4():
    max_w = 6
    one = {(0, 0, 0, 0, 0): 1}
    W = {
        (0, 0): one,
        (1, 0): {(1, 0, 0, 0, 0): 1},
        (-1, 0): {(0, 1, 0, 0, 0): 1},
        (2, 0): {(0, 0, 1, 0, 0): 1},
        (-2, 0): {(0, 0, 0, 1, 0): 1},
        (0, 1): {(0, 0, 0, 0, 1): 1},
    }
    cur = dict(W)
    U = {(0, 0): one}
    lam = {(0, 0): one}
    w = 1
    while w <= max_w:
        terms_w = []
        for (n, k), v in cur.items():
            an = n if n >= 0 else -n
            if an + 2 * k == w:
                terms_w.append(((n, k), v))
        for (n, k), v in terms_w:
            assert f2poly_tau(v) == cur.get((-n, k), {})
        for (n, k), v in terms_w:
            if n == 0:
                fac = {(0, 0): one, (0, k): v}
                lam = node_mul(lam, fac, max_w)
                cur = node_mul(cur, node_inv(fac, max_w), max_w)
            elif n > 0:
                fac_u = {(0, 0): one, (n, k): v}
                fac_tu = {(0, 0): one, (-n, k): f2poly_tau(v)}
                U = node_mul(U, fac_u, max_w)
                cur = node_mul(cur, node_inv(node_mul(fac_u, fac_tu, max_w), max_w), max_w)
        w = w + 1
    assert cur == {(0, 0): one}
    tau_U = {}
    for (n, k), v in U.items():
        tau_U[(-n, k)] = f2poly_tau(v)
    recon = node_mul(lam, node_mul(U, tau_U, max_w), max_w)
    assert recon == W


def mp_add(A, B, p):
    out = dict(A)
    for m, v in B.items():
        nv = imod(out.get(m, 0) + v, p)
        if nv != 0:
            out[m] = nv
        else:
            out.pop(m, None)
    return out


def mp_deg_D(m):
    r = len(m)
    d = 0
    for _, a in m:
        d = d + a
    return r, d


def mp_mul(A, B, p, lim):
    out = {}
    for m1, v1 in A.items():
        r1, d1 = mp_deg_D(m1)
        for m2, v2 in B.items():
            r2, d2 = mp_deg_D(m2)
            if r1 + r2 + d1 + d2 <= lim:
                m = tuple(sorted(m1 + m2))
                out[m] = imod(out.get(m, 0) + v1 * v2, p)
    return {m: v for m, v in out.items() if v != 0}


def mp_sigma(A, p, lim):
    out = {}
    for m, v in A.items():
        r, _ = mp_deg_D(m)
        cur = {(): v}
        for pair in m:
            k, a = pair
            nxt = {}
            for cm, cv in cur.items():
                d_cm = 0
                for _, ca in cm:
                    d_cm = d_cm + ca
                m_same = cm + ((k, a),)
                if r + d_cm + a <= lim:
                    nxt[m_same] = imod(nxt.get(m_same, 0) + cv, p)
                m_inc = cm + ((k, a + 1),)
                if r + d_cm + a + 1 <= lim:
                    nxt[m_inc] = imod(nxt.get(m_inc, 0) + cv, p)
            cur = {cm: cv for cm, cv in nxt.items() if cv != 0}
        for cm, cv in cur.items():
            sm = tuple(sorted(cm))
            r_sm, d_sm = mp_deg_D(sm)
            if r_sm + d_sm <= lim:
                out[sm] = imod(out.get(sm, 0) + cv, p)
    return {m: v for m, v in out.items() if v != 0}


def check_thm80_5():
    for p in [2, 3, 5, 7]:
        lim = p - 1
        c0 = {((0, 0),): 1}
        c1 = {((1, 0),): 1}
        c2 = {((2, 0),): 1}
        c3 = {((3, 0),): 1}
        g = {}
        step = 0
        while step < p:
            sg = mp_sigma(g, p, lim)
            sg2 = mp_mul(sg, sg, p, lim)
            sg3 = mp_mul(sg2, sg, p, lim)
            g = mp_add(sg, c0, p)
            g = mp_add(g, mp_mul(c1, sg, p, lim), p)
            g = mp_add(g, mp_mul(c2, sg2, p, lim), p)
            g = mp_add(g, mp_mul(c3, sg3, p, lim), p)
            step = step + 1
        assert g == {}

    for p in [2, 3, 5, 7, 11]:
        fact = 1
        k = 1
        while k < p:
            fact = imod(fact * k, p)
            k = k + 1
        sign = 1 if imod(p - 1, 2) == 0 else p - 1
        det_val = imod(sign * fact, p)
        if p == 2:
            assert det_val == 1
        else:
            assert det_val == p - 1

    max_s = 12
    def k_add(A, B):
        return [s_add(A[0], B[0], 3, max_s), s_add(A[1], B[1], 3, max_s), s_add(A[2], B[2], 3, max_s)]

    def k_sub(A, B):
        return [s_sub(A[0], B[0], 3, max_s), s_sub(A[1], B[1], 3, max_s), s_sub(A[2], B[2], 3, max_s)]

    def k_mul(A, B):
        p0 = s_mul(A[0], B[0], 3, max_s)
        p1 = s_add(s_mul(A[0], B[1], 3, max_s), s_mul(A[1], B[0], 3, max_s), 3, max_s)
        p2 = s_add(s_add(s_mul(A[0], B[2], 3, max_s), s_mul(A[1], B[1], 3, max_s), 3, max_s),
                   s_mul(A[2], B[0], 3, max_s), 3, max_s)
        p3 = s_add(s_mul(A[1], B[2], 3, max_s), s_mul(A[2], B[1], 3, max_s), 3, max_s)
        p4 = s_mul(A[2], B[2], 3, max_s)
        s4 = {4: 1}
        r0 = s_add(p0, p3, 3, max_s)
        r1 = s_add(s_add(p1, s_mul(s4, p3, 3, max_s), 3, max_s), p4, 3, max_s)
        r2 = s_add(p2, s_mul(s4, p4, 3, max_s), 3, max_s)
        return [r0, r1, r2]

    def k_sigma(A):
        s2 = {2: 1}
        s4 = {4: 1}
        r0 = s_add(s_add(A[0], s_mul(s2, A[1], 3, max_s), 3, max_s), s_mul(s4, A[2], 3, max_s), 3, max_s)
        r1 = s_add(A[1], s_scale(s_mul(s2, A[2], 3, max_s), 2, 3, max_s), 3, max_s)
        r2 = dict(A[2])
        return [r0, r1, r2]

    z_true = [{}, {1: 1}, {}]
    coef_q = [{}, {3: 1}, {}]

    def psi_of(Z):
        d = k_sub(Z, z_true)
        return k_add(d, k_mul(coef_q, k_mul(d, d)))

    def sigma_psi_inv(W):
        sc = k_sigma(coef_q)
        D = [dict(W[0]), dict(W[1]), dict(W[2])]
        it = 0
        while it < 6:
            D = k_sub(W, k_mul(sc, k_mul(D, D)))
            it = it + 1
        return k_add(D, k_sigma(z_true))

    def G_of(Z):
        return sigma_psi_inv(psi_of(Z))

    c0_test = G_of([{}, {}, {}])
    min_v = min(min(c0_test[0].keys()) if c0_test[0] else 99,
                min(c0_test[1].keys()) if c0_test[1] else 99,
                min(c0_test[2].keys()) if c0_test[2] else 99)
    assert min_v == 3

    Z_cur = [{}, {}, {}]
    it = 0
    while it < 12:
        R = k_sub(G_of(Z_cur), k_sigma(Z_cur))
        dx2 = s_scale(s_mul({-2: 1}, R[1], 3, max_s), 2, 3, max_s)
        dx1 = s_mul({-2: 1}, s_sub(R[0], s_mul({4: 1}, dx2, 3, max_s), 3, max_s), 3, max_s)
        Z_cur = k_add(Z_cur, [{}, dx1, dx2])
        it = it + 1

    R_final = k_sub(G_of(Z_cur), k_sigma(Z_cur))
    for comp in [0, 1, 2]:
        for e_k, _ in R_final[comp].items():
            assert e_k >= 10
    diff_z = k_sub(Z_cur, z_true)
    for comp in [0, 1, 2]:
        for e_k, _ in diff_z[comp].items():
            assert e_k >= 10


def main():
    check_thm80_1()
    check_thm80_2()
    check_thm80_3()
    check_thm80_4()
    check_thm80_5()
    print("WAVE 80 ALL 5 THEOREMS CERTIFIED: Thm 80.1, 80.2, 80.3, 80.4, 80.5 PASS!")


main()
