def mul_int(a, b):
    return a * b


def pow_int(base, exp):
    res = 1
    i = 0
    while i < exp:
        res = mul_int(res, base)
        i = i + 1
    return res


def mod_p(n, p):
    if n >= 0:
        r = n
        while r >= p:
            r = r - p
        return r
    r = n
    while r < 0:
        r = r + p
    return r


def floor_div_pos(n, d):
    q = 0
    acc = 0
    while (acc + d) <= n:
        acc = acc + d
        q = q + 1
    return q


def ceil_div_pos(n, d):
    return floor_div_pos(n + d - 1, d)


def binom_int(n, k):
    if k < 0 or k > n:
        return 0
    row = [0] * (k + 1)
    row[0] = 1
    i = 1
    while i <= n:
        j = k if i >= k else i
        while j >= 1:
            row[j] = row[j] + row[j - 1]
            j = j - 1
        i = i + 1
    return row[k]


def p_trim(a, p):
    out = []
    i = 0
    while i < len(a):
        out.append(mod_p(a[i], p))
        i = i + 1
    while len(out) > 1 and out[len(out) - 1] == 0:
        out.pop()
    return out if len(out) > 0 else [0]


def p_add(a, b, p):
    n = len(a) if len(a) >= len(b) else len(b)
    out = [0] * n
    i = 0
    while i < n:
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out[i] = va + vb
        i = i + 1
    return p_trim(out, p)


def p_sub(a, b, p):
    n = len(a) if len(a) >= len(b) else len(b)
    out = [0] * n
    i = 0
    while i < n:
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out[i] = va - vb
        i = i + 1
    return p_trim(out, p)


def p_mul(a, b, p):
    res = [0] * (len(a) + len(b) - 1)
    i = 0
    while i < len(a):
        if a[i] != 0:
            j = 0
            while j < len(b):
                if b[j] != 0:
                    idx = i + j
                    res[idx] = mod_p(res[idx] + mul_int(a[i], b[j]), p)
                j = j + 1
        i = i + 1
    return p_trim(res, p)


def p_val(a):
    i = 0
    while i < len(a):
        if a[i] != 0:
            return i
        i = i + 1
    return 999999


def w_eval(f_poly, w, p):
    acc = [0]
    idx = len(f_poly) - 1
    while idx >= 0:
        acc = p_add(p_mul(acc, w, p), f_poly[idx], p)
        idx = idx - 1
    return acc


def w_divmod_monic(a_poly, b_poly, p):
    rem = []
    i = 0
    while i < len(a_poly):
        rem.append(list(a_poly[i]))
        i = i + 1
    deg_b = len(b_poly) - 1
    assert b_poly[deg_b] == [1]
    if (len(rem) - 1) < deg_b:
        return ([[0]], rem)
    quot = []
    i = 0
    while i < (len(rem) - deg_b):
        quot.append([0])
        i = i + 1
    k = len(rem) - 1
    while k >= deg_b:
        lc = rem[k]
        q_idx = k - deg_b
        quot[q_idx] = lc
        if lc != [0]:
            j = 0
            while j <= deg_b:
                rem[q_idx + j] = p_sub(
                    rem[q_idx + j], p_mul(lc, b_poly[j], p), p
                )
                j = j + 1
        k = k - 1
    while len(rem) > 1 and rem[len(rem) - 1] == [0]:
        rem.pop()
    return (quot, rem)


def w_hasse(f_poly, k, p):
    out = []
    deg = k
    while deg < len(f_poly):
        b = mod_p(binom_int(deg, k), p)
        out.append(p_mul([b], f_poly[deg], p) if b != 0 else [0])
        deg = deg + 1
    while len(out) > 1 and out[len(out) - 1] == [0]:
        out.pop()
    return out if len(out) > 0 else [[0]]


def charpoly_mod_monic(g_monic, h_poly, p):
    m = len(g_monic) - 1
    mat = []
    i = 0
    while i < m:
        row = []
        j = 0
        while j < m:
            row.append([0])
            j = j + 1
        mat.append(row)
        i = i + 1

    j = 0
    while j < m:
        hwj = []
        idx = 0
        while idx < (len(h_poly) + j):
            hwj.append([0])
            idx = idx + 1
        a_i = 0
        while a_i < len(h_poly):
            hwj[a_i + j] = h_poly[a_i]
            a_i = a_i + 1
        dm = w_divmod_monic(hwj, g_monic, p)
        rem = dm[1]
        r_i = 0
        while r_i < len(rem):
            mat[r_i][j] = rem[r_i]
            r_i = r_i + 1
        j = j + 1

    vec = [[1], p_sub([0], mat[0][0], p)]
    k = 1
    while k < m:
        s_list = []
        cur_c = []
        i = 0
        while i < k:
            cur_c.append(mat[i][k])
            i = i + 1
        step = 0
        while step < k:
            dot = [0]
            j_i = 0
            while j_i < k:
                dot = p_add(dot, p_mul(mat[k][j_i], cur_c[j_i], p), p)
                j_i = j_i + 1
            s_list.append(p_sub([0], dot, p))
            nxt_c = []
            i_i = 0
            while i_i < k:
                acc = [0]
                j_j = 0
                while j_j < k:
                    acc = p_add(acc, p_mul(mat[i_i][j_j], cur_c[j_j], p), p)
                    j_j = j_j + 1
                nxt_c.append(acc)
                i_i = i_i + 1
            cur_c = nxt_c
            step = step + 1

        col_head = [[1], p_sub([0], mat[k][k], p)] + s_list
        new_vec = []
        idx = 0
        while idx < (k + 2):
            new_vec.append([0])
            idx = idx + 1
        j_i = 0
        while j_i <= k:
            vj = vec[j_i]
            if vj != [0]:
                sh = 0
                while sh < (k + 2 - j_i):
                    new_vec[j_i + sh] = p_add(
                        new_vec[j_i + sh], p_mul(col_head[sh], vj, p), p
                    )
                    sh = sh + 1
            j_i = j_i + 1
        vec = new_vec
        k = k + 1
    return vec


def check_lucas_sub_theorem():
    checks = 0
    configs = [
        (2, 1, 3, 11, [1, 0, 1]),
        (2, 1, 3, 12, [1, 1, 1]),
        (2, 2, 3, 17, [0, 1, 1]),
        (3, 1, 2, 13, [2, 1, 2]),
        (3, 1, 4, 19, [1, 2, 1]),
        (5, 1, 2, 14, [3, 4, 2]),
    ]
    c_i = 0
    while c_i < len(configs):
        cfg = configs[c_i]
        p = cfg[0]
        e = cfg[1]
        d0 = cfg[2]
        m_prec = cfg[3]
        w2 = cfg[4]
        pe = pow_int(p, e)
        d = mul_int(pe, d0)
        b_lead = mod_p(binom_int(d, pe), p)
        assert b_lead == mod_p(d0, p) and b_lead != 0
        inv_b = mod_p(pow_int(b_lead, p - 2), p)
        checks = checks + 1

        f_u = []
        idx = 0
        while idx <= d:
            f_u.append([0])
            idx = idx + 1
        f_u[d] = [1]
        m_idx = 1
        while m_idx <= d:
            min_v = ceil_div_pos(mul_int(m_idx, m_prec), d)
            lead_c = 1 if m_idx == d else mod_p(m_idx + c_i + 1, p)
            c_poly = [0] * min_v + [lead_c, 1]
            f_u[d - m_idx] = p_trim(c_poly, p)
            m_idx = m_idx + 1

        neg_w2 = p_sub([0], w2, p)
        f_w = [[0]]
        cur_pow = [[1]]
        deg = 0
        while deg <= d:
            term = []
            t_i = 0
            while t_i < len(cur_pow):
                term.append(p_mul(f_u[deg], cur_pow[t_i], p))
                t_i = t_i + 1
            while len(f_w) < len(term):
                f_w.append([0])
            t_i = 0
            while t_i < len(term):
                f_w[t_i] = p_add(f_w[t_i], term[t_i], p)
                t_i = t_i + 1
            if deg < d:
                nxt = []
                n_i = 0
                while n_i <= len(cur_pow):
                    nxt.append([0])
                    n_i = n_i + 1
                n_i = 0
                while n_i < len(cur_pow):
                    nxt[n_i] = p_add(
                        nxt[n_i], p_mul(cur_pow[n_i], neg_w2, p), p
                    )
                    nxt[n_i + 1] = p_add(nxt[n_i + 1], cur_pow[n_i], p)
                    n_i = n_i + 1
                cur_pow = nxt
            deg = deg + 1

        assert p_val(w_eval(f_w, w2, p)) == m_prec
        g_raw = w_hasse(f_w, d - pe, p)
        g_sub = []
        g_i = 0
        while g_i < len(g_raw):
            g_sub.append(p_mul([inv_b], g_raw[g_i], p))
            g_i = g_i + 1
        assert len(g_sub) == (pe + 1) and g_sub[pe] == [1]

        q_m = ceil_div_pos(m_prec, d0)
        assert p_val(w_eval(g_sub, w2, p)) >= q_m
        checks = checks + 2

        cur_q = f_w
        r_rev = []
        step = 0
        while step < d0:
            dm = w_divmod_monic(cur_q, g_sub, p)
            cur_q = dm[0]
            r_rev.append(dm[1])
            step = step + 1
        assert cur_q == [[1]]
        r_list = []
        step = d0 - 1
        while step >= 0:
            r_list.append(r_rev[step])
            step = step - 1

        k_idx = 1
        while k_idx <= d0:
            r_k = r_list[k_idx - 1]
            r_ord = 0
            while r_ord < pe:
                h_kr = w_hasse(r_k, r_ord, p)
                cp = charpoly_mod_monic(g_sub, h_kr, p)
                s = 1
                while s <= pe:
                    v_ps = p_val(cp[s])
                    lhs = mul_int(d, v_ps)
                    rhs = mul_int(
                        mul_int(s, mul_int(k_idx, pe) - r_ord), m_prec
                    )
                    assert lhs >= rhs
                    checks = checks + 1
                    s = s + 1
                r_ord = r_ord + 1
            k_idx = k_idx + 1

        sh = 0
        while sh <= (q_m + 2):
            c0 = 1
            while c0 < p:
                delta = [0] * sh + [c0]
                w1 = p_add(w2, delta, p)
                if p_val(w_eval(g_sub, w1, p)) >= q_m:
                    assert p_val(w_eval(f_w, w1, p)) >= m_prec
                checks = checks + 1
                c0 = c0 + 1
            sh = sh + 1

        c_i = c_i + 1
    return checks


def check_all_prime_reg3_floor():
    checks = 0
    for p in [2, 3, 5, 7]:
        m = 1
        while m < 18:
            r = 1
            while r < p:
                ell = 0
                while ell < 4:
                    lam = r + mul_int(p, ell)
                    if lam <= m:
                        v_a1 = 0
                        while v_a1 < 18:
                            if mul_int(p, v_a1) < (mul_int(p - 2, m) + lam):
                                num = (
                                    mul_int(p - 1, m)
                                    + (p - 2)
                                    - mul_int(p, v_a1)
                                )
                                theta = floor_div_pos(num, p)
                                cand1 = m + 1
                                cand2 = lam + mul_int(p, theta)
                                h_min = cand1 if cand1 <= cand2 else cand2
                                lhs = mul_int(p - 1, h_min)
                                rhs = mul_int(p, v_a1 + theta)
                                assert lhs > rhs
                                checks = checks + 1
                            v_a1 = v_a1 + 1
                    ell = ell + 1
                r = r + 1
            m = m + 1
    return checks


def main():
    c1 = check_lucas_sub_theorem()
    c2 = check_all_prime_reg3_floor()
    total = c1 + c2
    print("VERIFY_T17_LUCAS_SUB_AND_REG3_PASS total_checks=" + str(total))


main()
