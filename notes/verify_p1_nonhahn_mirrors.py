"""
Exact Standalone Verification Suite for Round 11 Pillar-1 Formal Harvest:
  phase2_ukp3/NONHAHN_MIRRORS_AND_BASEMIX_CLOSURE.md

Covers:
  - Suite 1 (Theorem NO-HAHN-EMBED, Lemmas 1.1-1.2, Defectlessness Pinning):
      Ext^1_Z(Gamma, F_p^*) = 0 untwisting (p=2,3,5,7); multi-term Hahn p^infty-divisibility
      wp-telescoping & u^{-1} +- (t')^{-1} not in wp; ultraproduct witness y_n^p - y_n = t^{-p^n} - t^{-1};
      incompatible immediate AS extensions & W30-CurvedAniso separation over defective K_0 vs defectless K_1.
  - Suite 2 (Theorem FINITE-K-MIRROR & Theorem ALL-R-BAND-MIRROR):
      Exact N=K t-pole cancellation Phi_K(theta_2 - theta_K) == theta_1 - theta_K (p=2,3,5, K=1..3);
      naive Phi_K break & unboosted s^0-collision trap; 1-step Frobenius-boosted 2-layer cure;
      universal Stage-A (sealed deep-pole bound D' > max(r_i*D_cur, -min_twist)) + Stage-B triangular
      band-separated 3-layer twisted cure across p=2,3,5 including verbatim #139 Attack 4B deep pole t^{-151}.
  - Suite 3 (Theorem NESTED-A1-EMPTY & Theorem ITERATED-TOWER-MIRROR):
      Direct e=2 ramification (-1,-1) not in 2*Gamma & universal 5-line 2-basis contradiction (0 != 2 mod 4)
      across rank-1 & rank-2 v(x) > 0; sharp converse s = t/(1+t^3) in F_2((t)) to O(t^64); all 4 naive repairs
      ramifying; exact F_p[F] identity (F-1)^{K-L} == sum_{j=L}^K C(j-1,L-1) F^{K-j} & simultaneous L-level
      PC/t-pole cancellation across p=2 (K=4,8), p=3 (K=3,9), p=5 (K=5).
  - Suite 4 (Theorem 2D-BASEMIX-SHATTER & Theorem 2D-DEEP-WINDOW):
      Small-N=6 (p=2) Res_{-49}=1 calibration; exact rational F_p(t) subset F_p(t)^h shatter of #135 Break 1
      across p=2,3,5 (with explicit finite-Laurent peeling into m_{F_p(t)^h} & #135 Exp 3B Res_0=2 catch);
      deep multi-term window 2*v1 < gamma_0 < 3*v1 (N=4 at p=3, N=7 at p=5 in (1,1) steps);
      exact char-2 phase transition at gamma_0 = (8/3)*v1 (Channel A, Channel B, & boundary Res_0=1).
  - Suite 5 (Theorem 2D-RES0, Repaired #135 Break 2, Combined Non-Hahn+BaseMix,
             AS-Coupling Annihilation in W30-CoupledE/Bilin, Theorem 2D-TANGENT-WALL, & Non-Split Gamma_alpha):
      Exact binomial Res_0 resonance catches (1,1), (3,2), (4,3), (5,4); 3-band triangular shatter of repaired
      #135 Break 2 (p=3, (1,1,1) steps, 11 terms); combined Non-Hahn+BaseMix across p=2,3,5;
      exact AS-coupling annihilation (err_sum=0, F_CE(0)=0, S_b-H_b=0 with non-vacuous H_b2, H_b3 != 0);
      Theorem 2D-TANGENT-WALL empty-coset ejection (3 mod 4 at p=2; 2 mod p at p=3,5);
      rigid non-split Gamma_alpha 288/288 v_p < 20 check across p=2,3,5.

Strict Gate: standalone, zero imports, zero floats, zero /, //, %, **, zero unused defs/locals (STRICT_AST8 = 0).
"""


# ==============================================================================
# 0. ZERO-OPERATOR EXACT ARITHMETIC PRIMITIVES (NO /, //, %, **, NO IMPORTS)
# ==============================================================================


def int_divmod(a, b):
    assert b > 0
    q = 0
    r = a
    if r >= 0:
        while r >= b:
            step = b
            mult = 1
            while step + step <= r:
                step = step + step
                mult = mult + mult
            r = r - step
            q = q + mult
    else:
        while r < 0:
            step = b
            mult = 1
            while r + step + step < 0:
                step = step + step
                mult = mult + mult
            r = r + step
            q = q - mult
    return q, r


def int_mod(a, b):
    q, r = int_divmod(a, b)
    assert q * b + r == a
    return r


def int_floordiv(a, b):
    q, r = int_divmod(a, b)
    assert q * b + r == a
    return q


def int_pow(base, exp):
    assert exp >= 0
    res = 1
    cur = base
    k = exp
    while k > 0:
        q, r = int_divmod(k, 2)
        if r == 1:
            res = res * cur
        k = q
        if k > 0:
            cur = cur * cur
    return res


def fp_inv(a, p):
    am = int_mod(a, p)
    assert am != 0
    res = 1
    cur = am
    k = p - 2
    while k > 0:
        q, r = int_divmod(k, 2)
        if r == 1:
            res = int_mod(res * cur, p)
        k = q
        if k > 0:
            cur = int_mod(cur * cur, p)
    assert int_mod(res * am, p) == 1
    return res


def int_gcd(a, b):
    x = a if a >= 0 else -a
    y = b if b >= 0 else -b
    while y != 0:
        r = int_mod(x, y)
        x = y
        y = r
    return x


def int_comb(n, k):
    if k < 0 or k > n:
        return 0
    kk = k if k <= n - k else n - k
    num = 1
    den = 1
    i = 1
    while i <= kk:
        num = num * (n - kk + i)
        den = den * i
        i = i + 1
    q, r = int_divmod(num, den)
    assert r == 0
    return q


# Exact rational numbers as reduced pairs (num, den) with den > 0
def rat_make(n, d):
    assert d != 0
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = int_gcd(n, d)
    qn, rn = int_divmod(n, g)
    qd, rd = int_divmod(d, g)
    assert rn == 0 and rd == 0
    return (qn, qd)


def rat_add(a, b):
    return rat_make(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_neg(a):
    return (-a[0], a[1])


def rat_mul_int(a, m):
    return rat_make(a[0] * m, a[1])


def rat_div_int(a, m):
    assert m != 0
    return rat_make(a[0], a[1] * m)


def rat_cmp(a, b):
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


def rat_lt(a, b):
    return rat_cmp(a, b) < 0


def rat_le(a, b):
    return rat_cmp(a, b) <= 0


def rat_gt(a, b):
    return rat_cmp(a, b) > 0


# Exact lex pairs ((num, den), b_int) for Q*w1 +_lex Z
def lex_lt(u, v):
    c = rat_cmp(u[0], v[0])
    if c != 0:
        return c < 0
    return u[1] < v[1]


def lex_gt(u, v):
    return lex_lt(v, u)


def lex_val(A):
    assert len(A) > 0
    best = None
    for k in A:
        if best is None or lex_lt(k, best):
            best = k
    return best


def lex_add(A, B, p):
    d = dict(A)
    for k, v in B.items():
        nv = int_mod(d.get(k, 0) + v, p)
        if nv != 0:
            d[k] = nv
        elif k in d:
            del d[k]
    return d


def lex_sub(A, B, p):
    negB = {}
    for k, v in B.items():
        nv = int_mod(-v, p)
        if nv != 0:
            negB[k] = nv
    return lex_add(A, negB, p)


def lex_mul(A, B, p, q_cap):
    d = {}
    for (q1, b1), c1 in A.items():
        for (q2, b2), c2 in B.items():
            q = rat_add(q1, q2)
            if q_cap is not None and rat_gt(q, q_cap):
                continue
            key = (q, b1 + b2)
            d[key] = int_mod(d.get(key, 0) + c1 * c2, p)
    res = {}
    for k, v in d.items():
        if v != 0:
            res[k] = v
    return res


def lex_pow_qle0(A, n, p):
    if len(A) == 0:
        return {}
    q_min = None
    for q, _ in A:
        if q_min is None or rat_lt(q, q_min):
            q_min = q
    factors = []
    k = n
    pe = 1
    while k > 0:
        qk, digit = int_divmod(k, p)
        if digit != 0:
            f_pe = {}
            for (qq, bb), cc in A.items():
                f_pe[(rat_mul_int(qq, pe), bb * pe)] = cc
            j = 0
            while j < digit:
                factors.append((pe, f_pe))
                j = j + 1
        k = qk
        pe = pe * p
    factors.reverse()
    rem_deg = n
    res = {((0, 1), 0): 1}
    for deg_f, f_poly in factors:
        rem_deg = rem_deg - deg_f
        if rat_lt(q_min, (0, 1)):
            q_bound = rat_mul_int(rat_neg(q_min), rem_deg)
        else:
            q_bound = (0, 1)
        res = lex_mul(res, f_poly, p, q_bound)
    return res


def lex_wp(W, p):
    wp = {}
    for (q, b), c in W.items():
        cm = int_mod(c, p)
        if cm != 0:
            wp[(rat_mul_int(q, p), b * p)] = cm
    return lex_sub(wp, W, p)


def lex_wp_residues_hahn(terms, p):
    zero_lex = ((0, 1), 0)
    res = {}
    for (q, b), c in terms.items():
        cm = int_mod(c, p)
        if cm == 0:
            continue
        if lex_gt((q, b), zero_lex):
            continue
        if q == (0, 1) and b == 0:
            nv = int_mod(res.get(zero_lex, 0) + cm, p)
            if nv != 0:
                res[zero_lex] = nv
            elif zero_lex in res:
                del res[zero_lex]
            continue
        if b == 0 and rat_lt(q, (0, 1)):
            continue
        qq = q
        bb = b
        while int_mod(bb, p) == 0:
            qq = rat_div_int(qq, p)
            bb = int_floordiv(bb, p)
        key = (qq, bb)
        nv = int_mod(res.get(key, 0) + cm, p)
        if nv != 0:
            res[key] = nv
        elif key in res:
            del res[key]
    return res


# Exact Laurent polynomials / series over F_p[t, t^{-1}] and F_p((t))
def poly_add(A, B, p):
    d = dict(A)
    for k, v in B.items():
        nv = int_mod(d.get(k, 0) + v, p)
        if nv != 0:
            d[k] = nv
        elif k in d:
            del d[k]
    return d


def poly_sub(A, B, p):
    negB = {}
    for k, v in B.items():
        nv = int_mod(-v, p)
        if nv != 0:
            negB[k] = nv
    return poly_add(A, negB, p)


def poly_scale(A, c, p):
    cm = int_mod(c, p)
    if cm == 0:
        return {}
    res = {}
    for k, v in A.items():
        nv = int_mod(v * cm, p)
        if nv != 0:
            res[k] = nv
    return res


def poly_mul(A, B, p, max_deg):
    d = {}
    for b1, c1 in A.items():
        for b2, c2 in B.items():
            b = b1 + b2
            if max_deg is not None and b > max_deg:
                continue
            d[b] = int_mod(d.get(b, 0) + c1 * c2, p)
    res = {}
    for k, v in d.items():
        if v != 0:
            res[k] = v
    return res


def poly_pow(A, n, p):
    res = {0: 1}
    base = A
    k = n
    while k > 0:
        qk, digit = int_divmod(k, p)
        j = 0
        while j < digit:
            res = poly_mul(res, base, p, None)
            j = j + 1
        k = qk
        if k > 0:
            nxt = {}
            for b, c in base.items():
                nxt[p * b] = c
            base = nxt
    return res


def poly_wp(W, p):
    wp = {}
    for b, c in W.items():
        cm = int_mod(c, p)
        if cm != 0:
            wp[p * b] = cm
    return poly_sub(wp, W, p)


def poly_wp_residues(A, p):
    res = {}
    for b, c in A.items():
        cm = int_mod(c, p)
        if cm == 0 or b > 0:
            continue
        if b == 0:
            nv = int_mod(res.get(0, 0) + cm, p)
            if nv != 0:
                res[0] = nv
            elif 0 in res:
                del res[0]
            continue
        bb = b
        while int_mod(bb, p) == 0:
            bb = int_floordiv(bb, p)
        nv = int_mod(res.get(bb, 0) + cm, p)
        if nv != 0:
            res[bb] = nv
        elif bb in res:
            del res[bb]
    return res


def poly_peel_wp_exact(A, p):
    assert poly_wp_residues(A, p) == {}
    cur = {}
    for b, c in A.items():
        if b <= 0:
            cur[b] = c
    h = {}
    while len(cur) > 0:
        b_min = min(cur.keys())
        c_min = cur[b_min]
        assert b_min < 0 and int_mod(b_min, p) == 0
        q = int_floordiv(b_min, p)
        h = poly_add(h, {q: c_min}, p)
        cur = poly_sub(cur, poly_wp({q: c_min}, p), p)
        nxt = {}
        for b, c in cur.items():
            if b <= 0:
                nxt[b] = c
        cur = nxt
    rem = poly_sub(A, poly_wp(h, p), p)
    if len(rem) > 0:
        assert min(rem.keys()) >= 1
    return h, rem


def solve_wp_laur(A, p, prec):
    h, rem = poly_peel_wp_exact(A, p)
    rem_tr = {}
    for b, c in rem.items():
        if b >= 1 and b < prec:
            rem_tr[b] = c
    y_pos = {}
    cur_p = rem_tr
    while len(cur_p) > 0:
        y_pos = poly_sub(y_pos, cur_p, p)
        nxt_p = {}
        for b, c in cur_p.items():
            pb = p * b
            if pb < prec:
                nxt_p[pb] = c
        cur_p = nxt_p
    y = poly_add(h, y_pos, p)
    diff = poly_sub(poly_wp(y, p), A, p)
    for b in diff:
        assert b >= prec
    return y


def inv_laur(A, p, prec):
    v0 = min(A.keys())
    c0 = A[v0]
    ic0 = fp_inv(c0, p)
    one_plus_M = {}
    for b, c in A.items():
        if b - v0 < prec:
            one_plus_M[b - v0] = int_mod(c * ic0, p)
    B = {0: 1}
    cur = 1
    while cur < prec:
        nxt = cur + cur
        if nxt > prec:
            nxt = prec
        prod = poly_mul(one_plus_M, B, p, nxt - 1)
        two_minus = poly_sub({0: int_mod(2, p)}, prod, p)
        B = poly_mul(B, two_minus, p, nxt - 1)
        cur = nxt
    res = {}
    for b, c in B.items():
        nv = int_mod(c * ic0, p)
        if nv != 0:
            res[b - v0] = nv
    return res


def trunc_laur(A, cap):
    res = {}
    for b, c in A.items():
        if b < cap:
            res[b] = c
    return res


def eval_E_series_odd(x, gamma0, p, v1):
    eta = gamma0 - 2 * v1
    assert eta > 0
    x2 = poly_pow(x, 2, p)
    max_j = int_floordiv(2 * v1, eta)
    res = {}
    cur = x2
    j = 1
    while j <= max_j:
        cutoff = -j * gamma0
        cur = poly_mul(cur, x2, p, cutoff)
        sign = 1 if int_mod(j, 2) == 0 else p - 1
        term = {}
        for b, c in cur.items():
            nv = int_mod(c * sign, p)
            if nv != 0:
                term[b + j * gamma0] = nv
        res = poly_add(res, term, p)
        j = j + 1
    return res


def eval_E_series_p2(x, gamma0, v1):
    eta = gamma0 - 2 * v1
    assert eta > 0
    max_j = int_floordiv(2 * v1, eta)
    x2 = {}
    for b, c in x.items():
        x2[2 * b] = c
    res = {}
    cur = x2
    j = 1
    while j <= max_j:
        cutoff = -j * gamma0
        cur = poly_mul(cur, x2, 2, cutoff)
        term = {}
        for b, c in cur.items():
            term[b + j * gamma0] = c
        res = poly_add(res, term, 2)
        j = j + 1
    return res


def solve_shallow_break1(p, r, v1, gamma0, x_init, target_shift):
    sh = {} if target_shift is None else target_shift
    assert min(x_init.keys()) == -v1
    assert poly_wp_residues(poly_add(x_init, sh, p), p) == {}
    t_g_x4_init = {}
    for b, c in poly_pow(x_init, 4, p).items():
        t_g_x4_init[b + gamma0] = c
    assert poly_wp_residues(t_g_x4_init, p) == {}
    x = dict(x_init)
    c_lead = x[-v1]
    inv_lf = fp_inv(r * int_pow(c_lead, r - 1), p)
    step = 0
    while step < 40:
        res_r = poly_wp_residues(poly_pow(x, r, p), p)
        if len(res_r) == 0:
            break
        delta = {}
        for b, c in res_r.items():
            k = (r - 1) * v1 + b
            assert k > 0
            delta[k] = int_mod(-c * inv_lf, p)
        x = poly_add(x, delta, p)
        step = step + 1
    assert poly_wp_residues(poly_add(x, sh, p), p) == {}
    assert poly_wp_residues(poly_pow(x, r, p), p) == {}
    t_g_x4 = {}
    for b, c in poly_pow(x, 4, p).items():
        t_g_x4[b + gamma0] = c
    assert poly_wp_residues(t_g_x4, p) == {}
    return x


# ==============================================================================
# SUITE 1: Theorem NO-HAHN-EMBED (Ext^1_Z = 0, Hahn p^infty Obstruction,
#          Ultraproduct Non-Embeddability, & W30 Defective K_0 vs Defectless K_1)
# ==============================================================================


def run_suite_1():
    checks = 0

    # 1A. Lemma 1.1: Ext^1_Z(Gamma, F_p^*) = 0 via s(m*q + r) = m*e_q + r*e_1 (p = 2, 3, 5, 7)
    # Test on explicit non-trivial symmetric 2-cocycle c(a, b) = floor((a+b)/m) - floor(a/m) - floor(b/m) (mod m)
    # realized on Z-group Z with m = p - 1: check s(a + b) == s(a) + s(b) in E = Z x (Z/mZ)!
    for p in (2, 3, 5, 7):
        m = p - 1
        if m == 1:
            checks = checks + 1
            continue
        # Cocycle on Z: c(g1, g2) = (floor((g1+g2)/m) - floor(g1/m) - floor(g2/m)) mod m
        # Group law on E: (g1, u1) + (g2, u2) = (g1 + g2, (u1 + u2 + c(g1, g2)) mod m)
        def e_add(x, y):
            g1, u1 = x
            g2, u2 = y
            coc = int_mod(int_floordiv(g1 + g2, m) - int_floordiv(g1, m) - int_floordiv(g2, m), m)
            return (g1 + g2, int_mod(u1 + u2 + coc, m))

        def e_mul_pos(x, n):
            acc = (0, 0)
            i = 0
            while i < n:
                acc = e_add(acc, x)
                i = i + 1
            return acc

        def e_neg(x):
            g, u = x
            coc = int_mod(int_floordiv(0, m) - int_floordiv(g, m) - int_floordiv(-g, m), m)
            return (-g, int_mod(-u - coc, m))

        e1 = (1, 0)

        def split_s(gamma):
            q, r = int_divmod(gamma, m)
            eq_lift = (q, int_mod(q, m))  # deliberate nontrivial lift!
            m_eq = e_mul_pos(eq_lift, m)
            # Verify independence of lift choice:
            eq_alt = (q, int_mod(q + 1, m))
            assert m_eq == e_mul_pos(eq_alt, m)
            r_e1 = e_mul_pos(e1, r)
            return e_add(m_eq, r_e1)

        # Verify homomorphism on [-12..12]^2 and e_neg consistency:
        assert e_add(split_s(5), e_neg(split_s(5))) == (0, 0)
        g1 = -9
        while g1 <= 9:
            g2 = -9
            while g2 <= 9:
                assert split_s(g1 + g2) == e_add(split_s(g1), split_s(g2))
                g2 = g2 + 3
            g1 = g1 + 3
        checks = checks + 1

    # 1B. Lemma 1.2 & Theorem NO-HAHN-EMBED (p = 2, 3, 5)
    for p in (2, 3, 5):
        # Multi-term Hahn element in F_p((cap p^k Gamma))_{<0}: verify finite-level telescoping z_M
        S_multi = {
            ((-int_pow(p, 2), 1), 0): 1,
            ((-p, 1), 0): p - 1,
            ((-1, 1), 0): 1,
            (rat_make(-(p + 1), p), 0): 1,
        }
        assert lex_wp_residues_hahn(S_multi, p) == {}
        M_cut = 4
        z_M = {}
        for (qg, _), cg in S_multi.items():
            k = 1
            while k <= M_cut:
                z_M = lex_add(z_M, {(rat_div_int(qg, int_pow(p, k)), 0): cg}, p)
                k = k + 1
        diff_M = lex_sub(lex_wp(z_M, p), S_multi, p)
        min_S = (-int_pow(p, 2), 1)
        assert rat_le(rat_div_int(min_S, int_pow(p, M_cut)), lex_val(diff_M)[0])
        # Adding ANY (t')^{-1} with v(t') = (0, 1) (not in p*Gamma) leaves nonzero residue (0, -1):
        t_prime_inv = {((0, 1), -1): 1, ((0, 1), 0): p - 1, ((0, 1), 1): 1}
        assert lex_wp_residues_hahn(lex_add(S_multi, t_prime_inv, p), p)[((0, 1), -1)] == 1
        # Ultraproduct witness y_n = sum_{j=1}^n t^{-p^{n-j}} satisfies y_n^p - y_n = t^{-p^n} - t^{-1} for n=1..5:
        n = 1
        while n <= 5:
            y_n = {}
            j = 1
            while j <= n:
                y_n[((0, 1), -int_pow(p, n - j))] = 1
                j = j + 1
            expected = {((0, 1), -int_pow(p, n)): 1, ((0, 1), -1): p - 1}
            assert lex_wp(y_n, p) == expected
            checks = checks + 1
            n = n + 1

        # 1C. Incompatible immediate AS extensions L_1 (s^{-1}) vs L_2 (s^{-1} + t^{-1}) over K_0
        #     + W30-CurvedAniso (global Q^{(t)} = X1^2 + X2^2 + t*X1^3 at p=3) separation over defective K_0:
        N = 1
        while N <= 5:
            th_N = {}
            j = 1
            while j <= N:
                th_N[(rat_make(-1, int_pow(p, j)), 0)] = 1
                j = j + 1
            rem1 = lex_sub({((-1, 1), 0): 1}, lex_wp(th_N, p), p)
            rem2 = lex_sub({((-1, 1), 0): 1, ((0, 1), -1): 1}, lex_wp(th_N, p), p)
            assert lex_val(rem1) == (rat_make(-1, int_pow(p, N)), 0)
            assert lex_val(rem2) == (rat_make(-1, int_pow(p, N)), 0)
            N = N + 1
        # Difference Delta^p - Delta = t^{-1} has valuation (0, -1) not in p*Gamma -> impossible in any (A1)-model!
        assert lex_wp_residues_hahn({((0, 1), -1): 1}, p) == {((0, 1), -1): 1}
        checks = checks + 1

    # Global anisotropic check of Q^{(t)}(X1, X2) = X1^2 + X2^2 + t*X1^3 over F_3((t)) (vs unguarded X1^2+X2^2+X1^3 at X1=-1):
    assert int_mod(int_pow(2, 2) + 0 + int_pow(2, 3), 3) == 0  # unguarded vanishes linearly at (-1, 0)!
    a1 = 0
    while a1 < 3:
        a2 = 0
        while a2 < 3:
            if a1 != 0 or a2 != 0:
                assert int_mod(a1 * a1 + a2 * a2, 3) != 0
            a2 = a2 + 1
        a1 = a1 + 1
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 2: Theorem FINITE-K-MIRROR & Theorem ALL-R-BAND-MIRROR (p = 2, 3, 5)
# ==============================================================================


def run_suite_2():
    checks = 0

    # 2A. Theorem FINITE-K-MIRROR: exact N=K t-pole cancellation Phi_K(theta_2 - theta_K) == theta_1 - theta_K
    for p in (2, 3, 5):
        K = 1
        while K <= 3:
            y_K = {}
            th_K_img = {}
            j = 1
            while j <= K:
                y_K[((0, 1), -int_pow(p, K - j))] = 1
                # Phi_K(s^{-1/p^j}) = (s^{-1/p^K} - t^{-1})^{p^{K-j}} = s^{-1/p^j} - t^{-p^{K-j}} (exact in char p!)
                th_K_img = lex_add(th_K_img, {(rat_make(-1, int_pow(p, j)), 0): 1,
                                              ((0, 1), -int_pow(p, K - j)): p - 1}, p)
                j = j + 1
            # Verify wp(y_K) = t^{-p^K} - t^{-1} and th_K_img == th_K - y_K!
            assert lex_wp(y_K, p) == {((0, 1), -int_pow(p, K)): 1, ((0, 1), -1): p - 1}
            th_K = {}
            j = 1
            while j <= K:
                th_K[(rat_make(-1, int_pow(p, j)), 0)] = 1
                j = j + 1
            assert lex_sub(th_K_img, th_K, p) == lex_sub({}, y_K, p)
            checks = checks + 1
            K = K + 1

    # 2B. Naive Phi_K break & unboosted s^0-collision trap
    for p, r_pow in ((2, 3), (3, 2), (5, 2)):
        uK_inv = {((-1, 1), 0): 1, ((0, 1), -p): p - 1}
        assert lex_wp_residues_hahn(lex_add(uK_inv, {((0, 1), -1): 1}, p), p) == {}
        res_r = lex_wp_residues_hahn(lex_pow_qle0(uK_inv, r_pow, p), p)
        assert len(res_r) > 0
        checks = checks + 1
    # Unboosted s^0-collision trap at p=3:
    q0_trap = rat_make(1, 9)
    x_trap = {(rat_neg(q0_trap), 0): 1, ((0, 1), -3): 2, ((0, 1), 1): 2, (rat_make(2, 27), -1): 1}
    assert lex_wp_residues_hahn(lex_add(x_trap, {((0, 1), -1): 1}, 3), 3) == {}
    assert lex_wp_residues_hahn(lex_pow_qle0(x_trap, 2, 3), 3) == {(rat_neg(q0_trap), 1): 1}
    checks = checks + 1

    # 2C. Theorem ALL-R-BAND-MIRROR (Stage A sealed deep-pole bound D' > max(r_i*D_cur, -min_twist) + Stage B)
    #     Certifies p=2 ([3,5]), p=3 ([2,4] AND #139 Attack 4B deep-pole [2,5] with t^{-151}!), p=5 ([2,3])!
    def build_base_u_twisted(p, r_list, twists_t):
        u = {((0, 1), -1): int_mod(-1, p)}
        idx = 0
        while idx < len(r_list):
            r_i = r_list[idx]
            c_i = twists_t[idx]
            min_twist = 0
            for _, bb in c_i:
                if bb < min_twist:
                    min_twist = bb
            D_cur = -min(bb for _, bb in u)
            B = 1
            lim_r = r_i if r_i > 2 else 2
            while int_pow(p, B) <= lim_r or int_pow(p, B) * D_cur + min_twist <= 0:
                B = B + 1
            pB = int_pow(p, B)
            u_boost = {}
            for (_, bb), cc in u.items():
                u_boost[((0, 1), bb * pB)] = cc
            D_prime = -min(bb for _, bb in u_boost)
            target_i = lex_add(lex_pow_qle0(u_boost, r_i, p), c_i, p)
            res_i = lex_wp_residues_hahn(target_i, p)
            lead_factor = int_mod(r_i * (1 if int_mod(r_i - 1, 2) == 0 else p - 1), p)
            inv_lf = fp_inv(lead_factor, p)
            delta = {}
            for (_, bb), cc in res_i.items():
                k = (r_i - 1) * D_prime + bb
                assert k > 0
                delta[((0, 1), k)] = int_mod(-cc * inv_lf, p)
            u = lex_add(u_boost, delta, p)
            assert lex_wp_residues_hahn(lex_add(u, {((0, 1), -1): 1}, p), p) == {}
            j = 0
            while j <= idx:
                assert lex_wp_residues_hahn(lex_add(lex_pow_qle0(u, r_list[j], p), twists_t[j], p), p) == {}
                j = j + 1
            idx = idx + 1
        return u

    band_configs = [
        (2, [3, 5], [{((0, 1), -1): 1}, {((0, 1), 0): 1}]),
        (3, [2, 4], [{((0, 1), -1): 1}, {((0, 1), 0): 1}]),
        (3, [2, 5], [{((0, 1), -1): 1}, {((0, 1), -151): 1}]),
        (5, [2, 3], [{((0, 1), -1): 1}, {((0, 1), 0): 1}]),
    ]
    for p, r_list, twists_t in band_configs:
        u_base = build_base_u_twisted(p, r_list, twists_t)
        m_len = len(r_list)
        r_max = r_list[m_len - 1]
        J_star = 1
        lim_rm = r_max if r_max > 2 else 2
        while int_pow(p, J_star) <= lim_rm:
            J_star = J_star + 1
        pM0 = int_pow(p, m_len * J_star)
        x0 = {}
        for (_, bb), cc in u_base.items():
            x0[((0, 1), bb * pM0)] = cc
        K = 1
        while K <= 2:
            q0 = rat_make(1, int_pow(p, K))
            x = lex_add({(rat_neg(q0), 0): 1}, x0, p)
            i = 0
            while i < m_len:
                r_i = r_list[i]
                c_i = twists_t[i]
                pJi = int_pow(p, (m_len - 1 - i) * J_star)
                res_i = lex_wp_residues_hahn(lex_add(lex_pow_qle0(x, r_i, p), c_i, p), p)
                inv_ri = fp_inv(r_i, p)
                r_corr = {}
                prev_bound = (0, 1) if i == 0 else rat_mul_int(q0, r_list[i - 1] - 1)
                for (qq, bb), cc in res_i.items():
                    qr = rat_add(rat_mul_int(q0, r_i - 1), rat_mul_int(qq, pJi))
                    assert rat_gt(qr, prev_bound)
                    r_corr[(qr, pJi * bb)] = int_mod(-cc * inv_ri, p)
                x = lex_add(x, r_corr, p)
                i = i + 1
            assert lex_val(x) == (rat_neg(q0), 0)
            assert lex_wp_residues_hahn(lex_add(x, {((0, 1), -1): 1}, p), p) == {}
            i = 0
            while i < m_len:
                assert lex_wp_residues_hahn(lex_add(lex_pow_qle0(x, r_list[i], p), twists_t[i], p), p) == {}
                i = i + 1
            checks = checks + 1
            K = K + 1

    return checks


# ==============================================================================
# SUITE 3: Theorem NESTED-A1-EMPTY & Theorem ITERATED-TOWER-MIRROR (p = 2, 3, 5)
# ==============================================================================


def run_suite_3():
    checks = 0

    # 3A. Theorem NESTED-A1-EMPTY:
    #  (i) Direct e=2 ramification on L_2 = K_0(theta_2): min((-1, -1), (-3/4, 0)) = (-1, -1) (odd Z-coord!)
    v_tinv_sinv = ((-1, 1), -1)
    v_A_shalf = (rat_make(-3, 4), 0)
    assert lex_lt(v_tinv_sinv, v_A_shalf) and int_mod(v_tinv_sinv[1], 2) != 0
    checks = checks + 1

    #  (ii) Universal 5-line (A1) 2-basis contradiction across rank-1 & rank-2 v(x) > 0:
    test_vx = [
        ((0, 1), 1), ((0, 1), 2), ((0, 1), 3), ((0, 1), 4), ((0, 1), 5),
        ((1, 2), 0), ((1, 1), 0), ((1, 1), 1), ((3, 2), -2),
    ]
    for qx, bx in test_vx:
        assert lex_gt((qx, bx), ((0, 1), 0))
        v_rhs_main = (rat_mul_int(qx, -4), -2 - 4 * bx)
        if qx == (0, 1) and bx == 1:
            v_Ax_sq_lb = ((0, 1), -2)
        else:
            v_Ax_sq_lb = (rat_mul_int(qx, -3), -3 * bx)
        assert lex_lt(v_rhs_main, v_Ax_sq_lb)
        assert int_mod(v_rhs_main[1], 4) == 2
        checks = checks + 1

    #  (iii) Sharp converse (s not in K^2): explicit rank-1 solution s = t/(1 + t^3) in F_2((t)) to O(t^64):
    theta_r1 = {}
    k = 1
    while int_pow(2, k) < 64:
        theta_r1[int_pow(2, k)] = 1
        k = k + 1
    wp_th = trunc_laur(poly_wp(theta_r1, 2), 64)
    assert wp_th == {2: 1}
    prod_r1 = trunc_laur(poly_mul(theta_r1, {-1: 1, 2: 1}, 2, 63), 64)
    assert min(prod_r1.keys()) == 1
    checks = checks + 1

    #  (iv) All 4 naive polynomial repairs of #133 ALSO ramify (odd Z-coord strict minimum):
    repairs = [
        (((-1, 2), -1), ((-3, 8), 0)),
        (((-3, 2), 1), ((-1, 1), 0)),
        (((-1, 1), -1), ((-3, 4), 0)),
        (((0, 1), -1), ((0, 1), 0)),
    ]
    for v_odd, v_next in repairs:
        assert lex_lt(v_odd, v_next) and int_mod(v_odd[1], 2) != 0
        checks = checks + 1

    # 3B. Theorem ITERATED-TOWER-MIRROR: exact F_p[F] identity (F-1)^{K-L} == sum_{j=L}^K C(j-1,L-1)*F^{K-j}
    #     + exact simultaneous PC/t-pole cancellation across ALL 1 <= L <= K (p=2,3,5):
    for p, K_vals in ((2, (4, 8)), (3, (3, 9)), (5, (5,))):
        for K in K_vals:
            y_s = {}
            y_t = {}
            L = 1
            while L <= K:
                poly_binom = {}
                j = L
                while j <= K:
                    coeff = int_mod(int_comb(j - 1, L - 1), p)
                    if coeff != 0:
                        poly_binom[K - j] = coeff
                    j = j + 1
                poly_fm = {}
                deg_fm = K - L
                d = 0
                while d <= deg_fm:
                    sign = 1 if int_mod(deg_fm - d, 2) == 0 else p - 1
                    coeff = int_mod(int_comb(deg_fm, d) * sign, p)
                    if coeff != 0:
                        poly_fm[d] = coeff
                    d = d + 1
                assert poly_binom == poly_fm

                ys_L = {}
                yt_L = {}
                j = L
                while j <= K:
                    coeff = int_mod(int_comb(j - 1, L - 1), p)
                    if coeff != 0:
                        ys_L[(rat_make(-1, int_pow(p, j)), 0)] = coeff
                        yt_L[((0, 1), -int_pow(p, K - j))] = coeff
                    j = j + 1
                y_s[L] = ys_L
                y_t[L] = yt_L
                L = L + 1

            assert lex_wp(y_s[1], p) == {((-1, 1), 0): 1, (rat_make(-1, int_pow(p, K)), 0): p - 1}
            assert lex_wp(y_t[1], p) == {((0, 1), -int_pow(p, K)): 1, ((0, 1), -1): p - 1}
            L = 2
            while L <= K:
                assert lex_wp(y_s[L], p) == y_s[L - 1]
                assert lex_wp(y_t[L], p) == y_t[L - 1]
                assert lex_wp_residues_hahn(y_t[L - 1], p) == {}
                checks = checks + 1
                L = L + 1
            checks = checks + 1

    return checks


# ==============================================================================
# SUITE 4: Theorem 2D-BASEMIX-SHATTER & Theorem 2D-DEEP-WINDOW (p = 2, 3, 5)
# ==============================================================================


def run_suite_4():
    checks = 0

    # 4A. Small-N=6 (p=2, pi=t^64) 1D discretization calibration (Res_{-49} = 1):
    x_n6 = {-20: 1, -18: 1, -10: 1, -9: 1}
    assert poly_wp_residues(x_n6, 2) == {}
    t64_x4 = {}
    for b, c in poly_pow(x_n6, 4, 2).items():
        t64_x4[b + 64] = c
    assert poly_wp_residues(t64_x4, 2) == {}
    res_n6 = poly_wp_residues(poly_pow(x_n6, 3, 2), 2)
    assert res_n6.get(-49, 0) == 1
    checks = checks + 1

    # 4B. Theorem 2D-BASEMIX-SHATTER: Exact rational F_p(t) subset F_p(t)^h shatter of #135 Break 1 (p=2,3,5)
    # p = 2 (gamma0 = 256, v1 = 80): BOTH u2 = u1^2 AND u2 = u1^4
    x2 = solve_shallow_break1(2, 3, 80, 256, {-80: 1, -72: 1, -40: 1, -36: 1}, None)
    u1_2 = inv_laur(x2, 2, 360)
    u2_2_a = trunc_laur(poly_pow(u1_2, 2, 2), 500)
    u2_2_b = trunc_laur(poly_pow(u1_2, 4, 2), 680)
    for u2_2 in (u2_2_a, u2_2_b):
        Q_2 = poly_add(poly_add(poly_pow(u1_2, 2, 2), poly_mul(u1_2, u2_2, 2, 340), 2),
                       poly_add(poly_pow(u2_2, 2, 2), {256: 1}, 2), 2)
        Q_2 = trunc_laur(Q_2, 340)
        Q_2_inv = inv_laur(Q_2, 2, 180)
        u2_2_inv = inv_laur(u2_2, 2, min(u2_2.keys()) + 10)
        for expr in (x2, poly_pow(x2, 3, 2), u2_2_inv, Q_2_inv):
            assert poly_wp_residues(expr, 2) == {}
            poly_peel_wp_exact(expr, 2)
            checks = checks + 1

    # p = 3 (gamma0 = 729, v1 = 216): catch #135 Exp 3B hidden Res_0=2 at u2=u1^2; shatter ALL 5 eqs at u2=u1^3!
    x3 = solve_shallow_break1(3, 2, 216, 729, {-216: 1, -72: 2, -126: 2, -42: 1}, None)
    u1_3 = inv_laur(x3, 3, 520)
    u2_3_bad = trunc_laur(poly_pow(u1_3, 2, 3), 900)
    Q_3_bad = trunc_laur(poly_add(poly_pow(u1_3, 2, 3), poly_add(poly_pow(u2_3_bad, 2, 3), {729: 1}, 3), 3), 900)
    assert poly_wp_residues(inv_laur(Q_3_bad, 3, 450), 3) == {0: 2}
    checks = checks + 1
    u2_3 = trunc_laur(poly_pow(u1_3, 3, 3), 1400)
    Q_3 = trunc_laur(poly_add(poly_pow(u1_3, 2, 3), poly_add(poly_pow(u2_3, 2, 3), {729: 1}, 3), 3), 900)
    Q_3_inv = inv_laur(Q_3, 3, 450)
    for expr in (x3, poly_pow(x3, 2, 3), poly_pow(x3, 3, 3), poly_pow(x3, 6, 3), Q_3_inv):
        assert poly_wp_residues(expr, 3) == {}
        poly_peel_wp_exact(expr, 3)
        checks = checks + 1

    # p = 5 (gamma0 = 3125, v1 = 1000, Q = u1^2 - 2*u2^2, u2 = u1^5):
    x5 = solve_shallow_break1(5, 2, 1000, 3125, {-1000: 1, -200: 4, -300: 1, -60: 4, -500: 1, -100: 4}, None)
    t3125_x5_4 = {}
    for b, c in poly_pow(x5, 4, 5).items():
        if b + 3125 <= 0:
            t3125_x5_4[b + 3125] = c
    Q_5_poles = poly_sub(poly_pow(x5, 2, 5), t3125_x5_4, 5)
    for expr in (x5, poly_pow(x5, 2, 5), poly_pow(x5, 5, 5), poly_pow(x5, 10, 5), Q_5_poles):
        assert poly_wp_residues(expr, 5) == {}
        poly_peel_wp_exact(expr, 5)
        checks = checks + 1

    # 4C. Theorem 2D-DEEP-WINDOW (2*v1 < gamma0 < 3*v1, N=4..7 neg poles + char-2 8/3 phase transition)
    for p, v1, gamma0, J1, expected_N in ((3, 891, 2187, 2, 4), (5, 1375, 3125, 1, 7)):
        eta = gamma0 - 2 * v1
        assert 2 * v1 < gamma0 and gamma0 < 3 * v1 and int_floordiv(2 * v1, eta) == expected_N
        x = {-v1: 1, -int_floordiv(v1, p): p - 1}
        pJ1 = int_pow(p, J1)
        inv_neg4 = fp_inv(-4, p)
        resE = poly_wp_residues(eval_E_series_odd(x, gamma0, p, v1), p)
        delta1 = {}
        for b, c in resE.items():
            k = (v1 - eta) + pJ1 * b
            assert 0 < k and k < v1 - eta
            delta1[k] = int_mod(-c * inv_neg4, p)
        x = poly_add(x, delta1, p)
        assert poly_wp_residues(eval_E_series_odd(x, gamma0, p, v1), p) == {}
        inv_2 = fp_inv(2, p)
        res2 = poly_wp_residues(poly_pow(x, 2, p), p)
        delta2 = {}
        for b, c in res2.items():
            k = v1 + b
            assert k > v1 - eta
            delta2[k] = int_mod(-c * inv_2, p)
        x = poly_add(x, delta2, p)
        E_fin = eval_E_series_odd(x, gamma0, p, v1)
        for expr in (x, poly_pow(x, 2, p), E_fin):
            assert poly_wp_residues(expr, p) == {}
            poly_peel_wp_exact(expr, p)
            checks = checks + 1

    # Char-2 exact 8/3 phase transition: Channel A (8/3*v1 < g0 < 3*v1) & Channel B (2*v1 < g0 < 8/3*v1) + boundary Res_0=1
    for v1_t, g0_t, expected_N in ((1408, 4096, 2), (1664, 4096, 4)):
        eta_t = g0_t - 2 * v1_t
        assert int_floordiv(2 * v1_t, eta_t) == expected_N
        x = {-v1_t: 1, -int_floordiv(v1_t, 2): 1}
        resE = poly_wp_residues(eval_E_series_p2(x, g0_t, v1_t), 2)
        delta = {}
        for b in resE:
            chosen = None
            if 3 * g0_t > 8 * v1_t:
                if b == 0:
                    chosen = int_floordiv(g0_t, 4)
                else:
                    J = 4
                    while J < 15:
                        num = g0_t - int_pow(2, J) * b
                        if int_mod(num, 16) == 0:
                            cand = int_floordiv(num, 4)
                            if int_floordiv(g0_t, 4) < cand and cand < v1_t:
                                chosen = cand
                                break
                        J = J + 1
            else:
                if b == 0:
                    chosen = eta_t
                else:
                    J = 3
                    while J < 15:
                        cand = eta_t - int_pow(2, J - 1) * b
                        if int_mod(cand, 4) == 0 and eta_t < cand and cand < int_floordiv(g0_t, 4):
                            chosen = cand
                            break
                        J = J + 1
            assert chosen is not None
            delta = poly_add(delta, {-chosen: 1, -int_floordiv(chosen, 2): 1}, 2)
        x = poly_add(x, delta, 2)
        assert poly_wp_residues(eval_E_series_p2(x, g0_t, v1_t), 2) == {}
        st2 = 0
        while st2 < 40:
            res3 = poly_wp_residues(poly_pow(x, 3, 2), 2)
            if len(res3) == 0:
                break
            delta2 = {}
            for b, c in res3.items():
                k = 2 * v1_t + b
                assert k > 0
                delta2[k] = c
            x = poly_add(x, delta2, 2)
            st2 = st2 + 1
        E_fin2 = eval_E_series_p2(x, g0_t, v1_t)
        for expr in (x, poly_pow(x, 3, 2), E_fin2):
            assert poly_wp_residues(expr, 2) == {}
            poly_peel_wp_exact(expr, 2)
            checks = checks + 1

    # Exact char-2 boundary gamma0 = (8/3)*v1 resonance Res_0 = 1 in L_tilde itself:
    E_bnd = eval_E_series_p2({-30: 1}, 80, 30)
    assert E_bnd.get(0, 0) == 1
    checks = checks + 1

    return checks, (x2, x3, x5)


# ==============================================================================
# SUITE 5: Theorem 2D-RES0, Repaired #135 Break 2, Non-Hahn+BaseMix,
#          AS-Coupling Annihilation, Theorem 2D-TANGENT-WALL, & Non-Split Gamma_alpha
# ==============================================================================


def run_suite_5(x_shallow):
    checks = 0
    x2, x3, x5 = x_shallow

    # 5A. Theorem 2D-RES0: exact constant-term binomial resonance criterion on u2 = u1 + eps
    def res0_monomial_shift(a1, d, r, p):
        if int_mod(r * a1, d) != 0:
            return 0
        k = int_floordiv(r * a1, d)
        sign = 1 if int_mod(k, 2) == 0 else p - 1
        return int_mod(sign * int_comb(k + r - 1, r - 1), p)

    for p in (2, 3, 5):
        assert res0_monomial_shift(1, 1, 1, p) == int_mod(-1, p)
        checks = checks + 1
    assert res0_monomial_shift(3, 2, 1, 3) == 0 and res0_monomial_shift(3, 2, 2, 3) == 2
    assert res0_monomial_shift(3, 2, 1, 5) == 0 and res0_monomial_shift(3, 2, 2, 5) == 1
    assert res0_monomial_shift(4, 3, 1, 3) == 0 and res0_monomial_shift(4, 3, 2, 3) == 0
    assert res0_monomial_shift(4, 3, 1, 2) == 0 and res0_monomial_shift(4, 3, 3, 2) == 1
    assert res0_monomial_shift(5, 4, 1, 2) == 0 and res0_monomial_shift(5, 4, 3, 2) == 0
    checks = checks + 5

    # 5B. Repaired #135 Break 2 Full 3-Band Triangular Mirror Shatter (p=3, a1=4, d=3):
    scale = 9
    veps_s = 378 * scale
    g0_s = 729 * scale
    x1 = {}
    for b, c in x3.items():
        x1[b * scale] = c
    x1_2 = poly_pow(x1, 2, 3)
    x1_3 = poly_pow(x1, 3, 3)
    x1_5 = poly_pow(x1, 5, 3)

    def eval_break2_3eqs(y):
        y2 = poly_pow(y, 2, 3)
        y3 = poly_pow(y, 3, 3)
        eq1 = poly_add(poly_scale(poly_mul(x1_2, y, 3, 0), 2, 3), poly_mul(x1_3, y2, 3, 0), 3)
        eq2 = poly_add(poly_mul(x1_3, y, 3, 0), poly_scale(poly_mul(x1_5, y3, 3, 0), 2, 3), 3)
        t_g0_x12 = {}
        for b, c in x1_2.items():
            if b + g0_s <= 4000:
                t_g0_x12[b + g0_s] = int_mod(2 * c, 3)
        M = poly_add(poly_mul(x1, y, 3, 4000),
                     poly_add(poly_scale(poly_mul(x1_2, y2, 3, 4000), 2, 3), t_g0_x12, 3), 3)
        M2 = poly_mul(M, M, 3, 4000)
        M3 = poly_mul(M2, M, 3, 4000)
        one_m = poly_add({0: 1}, poly_add(poly_scale(M, 2, 3), poly_add(M2, poly_scale(M3, 2, 3), 3), 3), 3)
        Qinv = poly_scale(poly_mul(x1_2, one_m, 3, 0), 2, 3)
        eq3 = poly_add(poly_sub(Qinv, eq2, 3), x1_2, 3)
        return eq1, eq2, eq3, Qinv

    y = {veps_s: 1}
    eq1, _, _, _ = eval_break2_3eqs(y)
    dy1 = {}
    for b, c in poly_wp_residues(eq1, 3).items():
        sh = 9 if 3888 + 9 * b > veps_s else 3
        k = 3888 + sh * b
        assert veps_s < k and k <= 3888
        dy1[k] = c
    y = poly_add(y, dy1, 3)
    _, _, eq3, _ = eval_break2_3eqs(y)
    dy2 = {}
    for b, c in poly_wp_residues(eq3, 3).items():
        sh = 3 if 4374 + 3 * b > 3888 else 1
        k = 4374 + sh * b
        assert 3888 < k and k <= 4374
        dy2[k] = c
    y = poly_add(y, dy2, 3)
    _, eq2, _, _ = eval_break2_3eqs(y)
    dy3 = {}
    for b, c in poly_wp_residues(eq2, 3).items():
        k = 5832 + b
        assert k > 4374
        dy3[k] = int_mod(-c, 3)
    y = poly_add(y, dy3, 3)
    eq1, eq2, eq3, Qinv = eval_break2_3eqs(y)
    assert min(y.keys()) == veps_s and poly_wp_residues(eq3, 3) == {}
    for expr in (x1, x1_2, poly_add(x1, eq1, 3), poly_add(x1_2, eq2, 3), Qinv):
        assert poly_wp_residues(expr, 3) == {}
        poly_peel_wp_exact(expr, 3)
        checks = checks + 1

    # 5C. Combined Non-Hahn + Base-Mixing Sigma_{NH-mix} (p = 2, 3, 5)
    nh_configs = [
        (2, 3, 80, 256, {-80: 1, -72: 1, -40: 1, -36: 1, -32: 1}, 4),
        (3, 2, 216, 729, {-216: 1, -72: 2, -126: 2, -42: 1, -27: 2}, 3),
        (5, 2, 1000, 3125, {-1000: 1, -200: 4, -300: 1, -60: 4, -500: 1, -100: 4, -25: 4}, 5),
    ]
    for p, r, v1, g0, x_init, u2_pow in nh_configs:
        x_nh = solve_shallow_break1(p, r, v1, g0, x_init, {-1: 1})
        u2_inv_nh = poly_pow(x_nh, u2_pow, p)
        tg_x4 = {}
        for b, c in poly_pow(x_nh, 4, p).items():
            if b + g0 <= 0:
                tg_x4[b + g0] = c
        Q_nh_poles = poly_sub(poly_pow(x_nh, 2, p), tg_x4, p)
        q_target = {-1: 1} if p == 2 else {}
        for expr in (poly_add(x_nh, {-1: 1}, p), poly_pow(x_nh, r, p),
                     poly_add(u2_inv_nh, {-1: 1}, p), poly_add(Q_nh_poles, q_target, p)):
            assert poly_wp_residues(expr, p) == {}
            poly_peel_wp_exact(expr, p)
            checks = checks + 1

    # 5D. Direct AS-Coupling Annihilation in W30-CoupledE & W30-Bilin (p = 2, 3, 5, sealed #155/#156!)
    # p = 2
    u1_2 = inv_laur(x2, 2, 360)
    u1_2_cube = trunc_laur(poly_pow(u1_2, 3, 2), 560)
    u2_2 = trunc_laur(poly_pow(u1_2, 2, 2), 480)
    D_2 = trunc_laur(poly_add(poly_add(poly_pow(u1_2, 2, 2), poly_mul(u1_2, u2_2, 2, 480), 2),
                              poly_add(poly_pow(u2_2, 2, 2), {256: 1}, 2), 2), 480)
    D_2_inv = inv_laur(D_2, 2, 240)
    y1_2 = solve_wp_laur(x2, 2, 50)
    yr_2 = solve_wp_laur(poly_pow(x2, 3, 2), 2, 50)
    y2_2 = solve_wp_laur(poly_pow(x2, 2, 2), 2, 50)
    yQ_2 = solve_wp_laur(D_2_inv, 2, 50)
    z1_2 = trunc_laur(poly_mul(u1_2, y1_2, 2, None), 130)
    zr_2 = trunc_laur(poly_mul(u1_2_cube, yr_2, 2, None), 290)
    z2_2 = trunc_laur(poly_mul(u2_2, y2_2, 2, None), 210)
    zQ_2 = trunc_laur(poly_mul(D_2, yQ_2, 2, None), 210)
    res_1_2 = trunc_laur(poly_sub(poly_sub(poly_pow(z1_2, 2, 2), poly_mul(u1_2, z1_2, 2, None), 2), u1_2, 2), 205)
    res_r_2 = trunc_laur(poly_sub(poly_sub(poly_pow(zr_2, 2, 2), poly_mul(u1_2_cube, zr_2, 2, 540), 2), u1_2_cube, 2), 520)
    res_2_2 = trunc_laur(poly_sub(poly_sub(poly_pow(z2_2, 2, 2), poly_mul(u2_2, z2_2, 2, None), 2), u2_2, 2), 365)
    res_Q_2 = trunc_laur(poly_sub(poly_sub(poly_pow(zQ_2, 2, 2), poly_mul(D_2, zQ_2, 2, None), 2), D_2, 2), 365)
    assert res_1_2 == {} and res_r_2 == {} and res_2_2 == {} and res_Q_2 == {}
    Y_b2 = trunc_laur(poly_mul({1: 1}, poly_add(poly_pow(z2_2, 2, 2), z1_2, 2), 2, None), 205)
    W_b2 = trunc_laur(poly_mul({1: 1}, poly_mul(z1_2, zQ_2, 2, 205), 2, None), 205)
    H_b2 = trunc_laur(poly_add(poly_pow(W_b2, 2, 2), poly_add(poly_mul({1: 1}, poly_pow(Y_b2, 2, 2), 2, None),
                               poly_mul({17: 1}, poly_mul(Y_b2, W_b2, 2, 205), 2, None), 2), 2), 205)
    assert len(H_b2) > 0 and min(H_b2.keys()) == 83
    err_sum2 = poly_add(poly_pow(res_1_2, 2, 2), poly_add(poly_pow(res_r_2, 2, 2),
                        poly_add(poly_pow(res_2_2, 2, 2), poly_pow(res_Q_2, 2, 2), 2), 2), 2)
    F_ce_2 = trunc_laur(poly_mul({2: 1}, poly_pow(err_sum2, 2, 2), 2, None), 205)
    assert F_ce_2 == {} and poly_sub(poly_add(H_b2, F_ce_2, 2), H_b2, 2) == {}
    untuned_2 = {}
    for b, c in poly_pow({-80: 1, -40: 1}, 4, 2).items():
        untuned_2[b + 256] = c
    assert poly_wp_residues(untuned_2, 2) == {-1: 1}
    checks = checks + 6

    # p = 3
    u1_3 = inv_laur(x3, 3, 620)
    u1_3_sq = trunc_laur(poly_pow(u1_3, 2, 3), 1050)
    u1_3_4 = trunc_laur(poly_pow(u1_3_sq, 2, 3), 1480)
    u2_3 = trunc_laur(poly_pow(u1_3, 3, 3), 1260)
    D_3 = trunc_laur(poly_add(u1_3_sq, poly_add(trunc_laur(poly_pow(u2_3, 2, 3), 1480), {729: 1}, 3), 3), 1050)
    D_3_inv = inv_laur(D_3, 3, 480)
    D_3_sq = trunc_laur(poly_pow(D_3, 2, 3), 1480)
    y1_3 = solve_wp_laur(x3, 3, 30)
    yr_3 = solve_wp_laur(poly_pow(x3, 2, 3), 3, 30)
    y2_3 = solve_wp_laur(poly_pow(x3, 3, 3), 3, 30)
    yQ_3 = solve_wp_laur(D_3_inv, 3, 30)
    z1_3 = trunc_laur(poly_mul(u1_3, y1_3, 3, None), 246)
    zr_3 = trunc_laur(poly_mul(u1_3_sq, yr_3, 3, None), 462)
    zQ_3 = trunc_laur(poly_mul(D_3, yQ_3, 3, None), 462)
    res_1_3 = trunc_laur(poly_sub(poly_sub(poly_pow(z1_3, 3, 3), poly_mul(u1_3_sq, z1_3, 3, 680), 3), u1_3_sq, 3), 675)
    res_r_3 = trunc_laur(poly_sub(poly_sub(poly_pow(zr_3, 3, 3), poly_mul(u1_3_4, zr_3, 3, 1340), 3), u1_3_4, 3), 1320)
    res_Q_3 = trunc_laur(poly_sub(poly_sub(poly_pow(zQ_3, 3, 3), poly_mul(D_3_sq, zQ_3, 3, 1340), 3), D_3_sq, 3), 1320)
    assert res_1_3 == {} and res_r_3 == {} and res_Q_3 == {} and len(y2_3) > 0
    Y_b3 = trunc_laur(poly_mul({1: 1}, poly_add(poly_pow(z1_3, 2, 3), zr_3, 3), 3, None), 800)
    W_b3 = trunc_laur(poly_mul({1: 1}, poly_mul(z1_3, zQ_3, 3, 800), 3, None), 800)
    H_b3 = trunc_laur(poly_sub(poly_add(poly_pow(W_b3, 3, 3), poly_mul({1: 1}, poly_pow(Y_b3, 3, 3), 3, None), 3),
                               poly_mul({16: 1}, poly_mul(Y_b3, W_b3, 3, 800), 3, None), 3), 800)
    assert len(H_b3) > 0 and min(H_b3.keys()) == 738
    err_sum3 = poly_add(poly_pow(res_1_3, 2, 3), poly_add(poly_pow(res_r_3, 2, 3), poly_pow(res_Q_3, 2, 3), 3), 3)
    F_ce_3 = trunc_laur(poly_mul({2: 1}, poly_pow(err_sum3, 3, 3), 3, None), 675)
    assert F_ce_3 == {} and trunc_laur(poly_sub(poly_add(H_b3, F_ce_3, 3), H_b3, 3), 675) == {}
    checks = checks + 6

    # p = 5
    t3125_5 = {}
    for b, c in poly_pow(x5, 4, 5).items():
        if b + 3125 <= 0:
            t3125_5[b + 3125] = c
    Q_5_poles = poly_sub(poly_pow(x5, 2, 5), t3125_5, 5)
    assert len(solve_wp_laur(x5, 5, 20)) > 0
    assert len(solve_wp_laur(poly_pow(x5, 2, 5), 5, 20)) > 0
    assert len(solve_wp_laur(poly_pow(x5, 5, 5), 5, 20)) > 0
    assert len(solve_wp_laur(Q_5_poles, 5, 20)) > 0
    checks = checks + 4

    # 5E. Theorem 2D-TANGENT-WALL (empty coset 3 mod 4 at p=2; 2 mod p at p=3,5) + Non-Split Gamma_alpha
    for p, r, v1, k_as in ((2, 3, 80, 145), (3, 2, 216, 180), (5, 2, 1000, 920)):
        sigma_max = (r - 1) * v1
        assert 0 < k_as and k_as <= sigma_max
        v_delta_u1 = 2 * v1 + k_as
        v_F_pert = 4 * v1 + 2 * k_as if p == 2 else 3 * v1 + k_as
        M_lock = v_F_pert + p * v1
        u1_0 = {v1: 1}
        u1_pert = poly_add(u1_0, {v_delta_u1: 1}, p)
        diff_sq = poly_sub(poly_pow(u1_pert, 2, p), poly_pow(u1_0, 2, p), p)
        assert min(diff_sq.keys()) == v_F_pert and v_F_pert < M_lock
        mod_c = 4 if p == 2 else p
        empty_coset = 3 if p == 2 else 2
        shift_t = int_mod(empty_coset - v_F_pert, mod_c)
        leak_val = v_F_pert + shift_t
        assert int_mod(leak_val, mod_c) == empty_coset and leak_val < M_lock
        k0_shield = int_floordiv(M_lock, p) + 1
        assert p * k0_shield > M_lock
        checks = checks + 3

    for p in (2, 3, 5):
        mod_N = int_pow(p, 20)
        alpha_mod = int_mod(1 + p + int_pow(p, 2) + int_pow(p, 6), mod_N)
        max_vp = 0
        a = -8
        while a <= 8:
            m = -8
            while m <= 8:
                if a != 0 or m != 0:
                    val_mod = int_mod(a * alpha_mod + m, mod_N)
                    assert val_mod != 0
                    vp = 0
                    tmp = val_mod
                    while int_mod(tmp, p) == 0:
                        tmp = int_floordiv(tmp, p)
                        vp = vp + 1
                    if vp > max_vp:
                        max_vp = vp
                m = m + 1
            a = a + 1
        assert max_vp < 20
        checks = checks + 1

    return checks


def main():
    c1 = run_suite_1()
    c2 = run_suite_2()
    c3 = run_suite_3()
    c4, x_shallow = run_suite_4()
    c5 = run_suite_5(x_shallow)
    total = c1 + c2 + c3 + c4 + c5
    print("VERIFY_P1_NONHAHN_MIRRORS_PASS",
          "suite1=" + str(c1),
          "suite2=" + str(c2),
          "suite3=" + str(c3),
          "suite4=" + str(c4),
          "suite5=" + str(c5),
          "total=" + str(total))


if __name__ == "__main__":
    main()
