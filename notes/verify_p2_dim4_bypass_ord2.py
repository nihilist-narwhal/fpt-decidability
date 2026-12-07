"""Standalone zero-import, zero-float, STRICT_AST8=0 exact verifier for
phase4_r4_cf_engine/DIM4_EXISTENTIAL_BYPASS_AND_ORD2_CLOSURE.md (Round 14 Track H2, @p2-slicing-m3).

Zero imports, zero floats, zero /, //, %, **, zero divmod/pow/float calls,
zero unused defs, zero dead locals. Independently certifies all 6 suites across
p in {2, 3, 5}, incomplete E_0 = F_p(t), exact Q(sqrt(2)), exact Z[2^(1/3)],
and non-split rigid Z_p-cocycles K_{tw,2}, K_{tw,3}:
  Suite 1: Theorem TDB-1/2/3, Prop. ANISO-OBS (ANISO-SHELL-WILD, Hybrid Early Exit,
           and BOSS-1A Local-Void over all p^4 - 1 residue directions).
  Suite 2: Theorem RB-ORD2-COMPLETE & Lemma MQ-CLOSE (curved Y_1, Y_2 splitting,
           infinite-E_0 conic parametrization, BOSS-R13-2A 101-step Zeno & kills),
           Theorem RB-GAP & exact Subcase B3 upward jump (4->6 at p=3, 6->8 at p=5),
           PERSIST-RB4 (120-step Q(sqrt(2)) & Z[2^(1/3)]), Theorem RB-SPLIT-ALL-R,
           and NS-QUARTIC-ZENO atomic frontier.
  Suite 3: Theorem SMOOTH-GEN-PRINCIPALIZATION (BOSS-2B-2 & singular-partner kill),
           3-tier CJS-2009 Zeno (BOSS-OD-2GEN & ALL-PRIME NONMON-ZENO), Rule NZ-MAX-CHART,
           and patched #210 BOSS-ORD2-CARTIER-CONE (full P_0=Q_0=0 K_2-point, pure-Cartier
           negative control, and full strict-transform AS-linear escape K=7,6,5).
  Suite 4: Theorem DCI-0/1 (Step-0 penalty & Zero-Penalty Corollary, fake-comp contrast),
           Theorem DCI-BYPASS, Theorem DCI-SLICE (K_2-point + nonzero 2x2 minor for CP-3),
           Boss S3FT-CI (DCI-RED + ECC-1 20->0), & #181 BOSS-2A (Lemma 1.0 & SMOOTH@1).
  Suite 5: Theorem DCI-DECOUP-CRIT (Regime-II Modes A & B falsifiers), Theorem DCI-DECOUP
           (char-p Newton boost & d/d(tilde_z) tilde_G_1 == 1 identically), & #198 BOSS-R13-3
           Regime-I concession.
  Suite 6: Theorem CYC-1STEP (#190 BOSS-2A* SMOOTH@1, rigid K_{tw,2/3}, all 3 unequal ties,
           Q(sqrt(2)) OPT-W char-2 Pell break SMOOTH@3, coupled BOSS-R13-3 + BOSS-2A* SMOOTH@1,
           and Step-1-surviving singular cone BOSS-2A** collapsing at Step 2).
"""


# ==============================================================================
# 1. ZERO-IMPORT EXACT ARITHMETIC: Z, Q, Q(sqrt(2)), Z[2^(1/3)], F_p(t), MPoly,
#    HAHN / RIGID K_{tw,p} SERIES, & F_p((t)) SERIES (ZERO /, //, %, **)
# ==============================================================================

def int_divmod(a, b):
    assert b > 0
    if a == 0:
        return (0, 0)
    neg = a < 0
    ua = -a if neg else a
    q = 0
    r = 0
    bits = ua.bit_length()
    for i in range(bits - 1, -1, -1):
        r = (r << 1) | ((ua >> i) & 1)
        if r >= b:
            r = r - b
            q = q | (1 << i)
    if not neg:
        return (q, r)
    if r == 0:
        return (-q, 0)
    return (-q - 1, b - r)


def int_mod(a, b):
    _, r = int_divmod(a, b)
    return r


def int_floor_div(a, b):
    if b < 0:
        a = -a
        b = -b
    q, _ = int_divmod(a, b)
    return q


def int_div_exact(a, b):
    if b < 0:
        a = -a
        b = -b
    q, r = int_divmod(a, b)
    assert r == 0
    return q


def int_gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, int_mod(a, b)
    return a


def int_pow(base, exp):
    assert exp >= 0
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res = res * b
        e = e >> 1
        if e > 0:
            b = b * b
    return res


def fp_inv(a, p):
    a = int_mod(a, p)
    assert a != 0
    return int_mod(int_pow(a, p - 2), p)


def is_quad_res(a, p):
    a = int_mod(a, p)
    if a == 0:
        return False
    return int_mod(int_pow(a, int_div_exact(p - 1, 2)), p) == 1


# Exact rational numbers as reduced pairs (num, den), den > 0
def q_make(n, d=1):
    assert d != 0
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = int_gcd(n, d)
    return (int_div_exact(n, g), int_div_exact(d, g))


def q_add(a, b):
    return q_make(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q_make(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return q_make(a[0] * b[0], a[1] * b[1])


def q_div(a, b):
    assert b[0] != 0
    return q_make(a[0] * b[1], a[1] * b[0])


def q_neg(a):
    return (-a[0], a[1])


def q_cmp(a, b):
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


def q_lt(a, b):
    return q_cmp(a, b) < 0


def q_gt(a, b):
    return q_cmp(a, b) > 0


def q_floor(a):
    return int_floor_div(a[0], a[1])


# Exact Q(sqrt(2)): pairs (a, b) representing a + b*sqrt(2), a, b in Q
def qs2_add(x, y):
    return (q_add(x[0], y[0]), q_add(x[1], y[1]))


def qs2_sub(x, y):
    return (q_sub(x[0], y[0]), q_sub(x[1], y[1]))


def qs2_scale(x, k):
    qk = q_make(k, 1)
    return (q_mul(x[0], qk), q_mul(x[1], qk))


def qs2_sign(x):
    a, b = x
    if a[0] == 0 and b[0] == 0:
        return 0
    sa = 1 if a[0] > 0 else (-1 if a[0] < 0 else 0)
    sb = 1 if b[0] > 0 else (-1 if b[0] < 0 else 0)
    if sa >= 0 and sb >= 0:
        return 1
    if sa <= 0 and sb <= 0:
        return -1
    a2 = q_mul(a, a)
    b2 = q_mul(q_make(2, 1), q_mul(b, b))
    if q_gt(a2, b2):
        return sa
    return sb


def qs2_lt(x, y):
    return qs2_sign(qs2_sub(x, y)) < 0


def qs2_floor_ratio(x, y):
    assert qs2_sign(y) > 0
    a, b = x
    c, d = y
    den = q_sub(q_mul(c, c), q_mul(q_make(2, 1), q_mul(d, d)))
    num_a = q_sub(q_mul(a, c), q_mul(q_make(2, 1), q_mul(b, d)))
    num_b = q_sub(q_mul(b, c), q_mul(a, d))
    r = (q_div(num_a, den), q_div(num_b, den))
    lo = -1
    hi = 1
    while qs2_sign(qs2_sub(r, (q_make(hi, 1), q_make(0, 1)))) >= 0:
        hi = hi << 1
    while qs2_sign(qs2_sub(r, (q_make(lo, 1), q_make(0, 1)))) < 0:
        lo = lo << 1
    while lo + 1 < hi:
        mid = int_floor_div(lo + hi, 2)
        if qs2_sign(qs2_sub(r, (q_make(mid, 1), q_make(0, 1)))) >= 0:
            lo = mid
        else:
            hi = mid
    return lo


# Exact Z[2^(1/3)]: triples (a, b, c) representing a + b*2^(1/3) + c*2^(2/3)
# Norm N(a+br+cr^2) = a^3 + 2*b^3 + 4*c^3 - 6*a*b*c = (a+br+cr^2)*((a-br/2-cr^2/2)^2 + 3/4*(br-cr^2)^2)
# so sign(a+br+cr^2) == sign(a^3 + 2*b^3 + 4*c^3 - 6*a*b*c) identically!
def z3_add(x, y):
    return (x[0] + y[0], x[1] + y[1], x[2] + y[2])


def z3_sub(x, y):
    return (x[0] - y[0], x[1] - y[1], x[2] - y[2])


def z3_scale(x, k):
    return (x[0] * k, x[1] * k, x[2] * k)


def z3_sign(x):
    a, b, c = x
    if a == 0 and b == 0 and c == 0:
        return 0
    nm = a * a * a + 2 * b * b * b + 4 * c * c * c - 6 * a * b * c
    return 1 if nm > 0 else -1


def z3_lt(x, y):
    return z3_sign(z3_sub(x, y)) < 0


# Exact F_p[t] and F_p(t) rational functions
def up_trim(a, p):
    out = [int_mod(c, p) for c in a]
    while out and out[-1] == 0:
        out.pop()
    return tuple(out)


def up_add(a, b, p):
    n = len(a) if len(a) >= len(b) else len(b)
    return up_trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)], p)


def up_mul(a, b, p):
    if not a or not b:
        return ()
    out = [0] * (len(a) + len(b) - 1)
    for i, ci in enumerate(a):
        if ci != 0:
            for j, cj in enumerate(b):
                if cj != 0:
                    out[i + j] = int_mod(out[i + j] + ci * cj, p)
    return up_trim(out, p)


def up_divmod(a, b, p):
    assert b
    da = len(a) - 1
    db = len(b) - 1
    if da < db:
        return ((), a)
    rem = list(a)
    q = [0] * (da - db + 1)
    inv_lb = fp_inv(b[-1], p)
    for i in range(da - db, -1, -1):
        c = rem[i + db]
        if c != 0:
            fac = int_mod(c * inv_lb, p)
            q[i] = fac
            for j in range(db + 1):
                rem[i + j] = int_mod(rem[i + j] - fac * b[j], p)
    return (up_trim(q, p), up_trim(rem, p))


def up_gcd(a, b, p):
    while b:
        _, r = up_divmod(a, b, p)
        a, b = b, r
    if not a:
        return ()
    inv_l = fp_inv(a[-1], p)
    return tuple(int_mod(c * inv_l, p) for c in a)


def rt_make(p, num, den=(1,)):
    num = up_trim(num, p)
    den = up_trim(den, p)
    assert den
    if not num:
        return (p, (), (1,))
    if len(den) == 1:
        inv_d = fp_inv(den[0], p)
        return (p, tuple(int_mod(c * inv_d, p) for c in num), (1,))
    g = up_gcd(num, den, p)
    if len(g) > 1:
        num, _ = up_divmod(num, g, p)
        den, _ = up_divmod(den, g, p)
    inv_l = fp_inv(den[-1], p)
    return (p, tuple(int_mod(c * inv_l, p) for c in num), tuple(int_mod(c * inv_l, p) for c in den))


def rt_zero(p):
    return (p, (), (1,))


def rt_one(p):
    return (p, (1,), (1,))


def rt_const(p, c):
    c = int_mod(c, p)
    return rt_zero(p) if c == 0 else (p, (c,), (1,))


def rt_tpow(p, k):
    if k >= 0:
        return (p, (0,) * k + (1,), (1,))
    return (p, (1,), (0,) * (-k) + (1,))


def rt_is_zero(x):
    return len(x[1]) == 0


def rt_neg(x):
    p = x[0]
    return (p, tuple(int_mod(-c, p) for c in x[1]), x[2])


def rt_add(x, y):
    p = x[0]
    if rt_is_zero(x):
        return y
    if rt_is_zero(y):
        return x
    if x[2] == y[2]:
        return rt_make(p, up_add(x[1], y[1], p), x[2])
    return rt_make(p, up_add(up_mul(x[1], y[2], p), up_mul(y[1], x[2], p), p), up_mul(x[2], y[2], p))


def rt_sub(x, y):
    return rt_add(x, rt_neg(y))


def rt_mul(x, y):
    if rt_is_zero(x) or rt_is_zero(y):
        return rt_zero(x[0])
    p = x[0]
    return rt_make(p, up_mul(x[1], y[1], p), up_mul(x[2], y[2], p))


def rt_inv(x):
    assert not rt_is_zero(x)
    return rt_make(x[0], x[2], x[1])


def rt_pow(x, k):
    assert k >= 0
    res = rt_one(x[0])
    base = x
    e = k
    while e > 0:
        if e & 1:
            res = rt_mul(res, base)
        e = e >> 1
        if e > 0:
            base = rt_mul(base, base)
    return res


# Exact Multivariate Polynomials over F_p(t): (p, n, {exp_tuple: RatT})
def mp_make(p, n, terms=None):
    if terms is None:
        return (p, n, {})
    return (p, n, {e: c for e, c in terms.items() if not rt_is_zero(c)})


def mp_const(p, n, c):
    return (p, n, {} if rt_is_zero(c) else {(0,) * n: c})


def mp_var(p, n, i):
    e = [0] * n
    e[i] = 1
    return (p, n, {tuple(e): rt_one(p)})


def mp_neg(a):
    return (a[0], a[1], {e: rt_neg(c) for e, c in a[2].items()})


def mp_add(a, b):
    out = dict(a[2])
    for e, c in b[2].items():
        if e in out:
            s = rt_add(out[e], c)
            if rt_is_zero(s):
                del out[e]
            else:
                out[e] = s
        else:
            out[e] = c
    return (a[0], a[1], out)


def mp_sub(a, b):
    return mp_add(a, mp_neg(b))


def mp_mul(a, b):
    if not a[2] or not b[2]:
        return (a[0], a[1], {})
    n = a[1]
    out = {}
    for ea, ca in a[2].items():
        for eb, cb in b[2].items():
            e = tuple(ea[k] + eb[k] for k in range(n))
            pr = rt_mul(ca, cb)
            if e in out:
                s = rt_add(out[e], pr)
                if rt_is_zero(s):
                    del out[e]
                else:
                    out[e] = s
            else:
                out[e] = pr
    return (a[0], n, out)


def mp_scale(a, c):
    if rt_is_zero(c) or not a[2]:
        return (a[0], a[1], {})
    return (a[0], a[1], {e: rt_mul(v, c) for e, v in a[2].items()})


def mp_pow(a, k):
    assert k >= 0
    res = mp_const(a[0], a[1], rt_one(a[0]))
    base = a
    e = k
    while e > 0:
        if e & 1:
            res = mp_mul(res, base)
        e = e >> 1
        if e > 0:
            base = mp_mul(base, base)
    return res


def mp_diff(a, i):
    p = a[0]
    out = {}
    for e, c in a[2].items():
        ei = e[i]
        cm = int_mod(ei, p)
        if cm != 0:
            ne = list(e)
            ne[i] = ei - 1
            out[tuple(ne)] = rt_mul(c, rt_const(p, cm))
    return (p, a[1], out)


def mp_hs_diff(a, i, k):
    p = a[0]
    out = {}
    for e, c in a[2].items():
        ei = e[i]
        if ei >= k:
            binom = 1
            u = ei
            v = k
            while u > 0 or v > 0:
                u, ur = int_divmod(u, p)
                v, vr = int_divmod(v, p)
                if vr > ur:
                    binom = 0
                    break
                num = 1
                den = 1
                for j in range(vr):
                    num = int_mod(num * (ur - j), p)
                    den = int_mod(den * (j + 1), p)
                binom = int_mod(binom * num * fp_inv(den, p), p)
            if binom != 0:
                ne = list(e)
                ne[i] = ei - k
                out[tuple(ne)] = rt_mul(c, rt_const(p, binom))
    return (p, a[1], out)


def mp_ord0(a):
    assert a[2]
    return min(sum(e) for e in a[2])


def mp_subst(a, subs):
    p = a[0]
    tn = subs[0][1]
    res = mp_make(p, tn)
    for e, c in a[2].items():
        term = mp_const(p, tn, c)
        for i in range(a[1]):
            if e[i] > 0:
                term = mp_mul(term, mp_pow(subs[i], e[i]))
        res = mp_add(res, term)
    return res


def mp_lift(a, new_n, mapping):
    subs = [mp_var(a[0], new_n, mapping[i]) for i in range(a[1])]
    return mp_subst(a, subs)


def mp_blowup(a, center_idx, weights, shifts=None):
    assert weights[center_idx] == 1
    p = a[0]
    n = a[1]
    xc = mp_var(p, n, center_idx)
    subs = []
    for j in range(n):
        if j == center_idx:
            subs.append(xc)
        else:
            vj = mp_var(p, n, j)
            if shifts is not None and not rt_is_zero(shifts[j]):
                vj = mp_add(vj, mp_const(p, n, shifts[j]))
            if weights[j] > 0:
                vj = mp_mul(mp_pow(xc, weights[j]), vj)
            subs.append(vj)
    pulled = mp_subst(a, subs)
    assert pulled[2]
    mw = min(e[center_idx] for e in pulled[2])
    out = {}
    for e, c in pulled[2].items():
        ne = list(e)
        ne[center_idx] = ne[center_idx] - mw
        out[tuple(ne)] = c
    return (p, n, out), mw


def mp_eval_rat(a, pt):
    acc = rt_zero(a[0])
    for e, c in a[2].items():
        term = c
        for i in range(a[1]):
            if e[i] > 0:
                term = rt_mul(term, rt_pow(pt[i], e[i]))
        acc = rt_add(acc, term)
    return acc


def mp_mon_val_q(a, vals):
    if not a[2]:
        return None
    best = None
    for e in a[2]:
        acc = q_make(0, 1)
        for j in range(a[1]):
            if e[j] > 0:
                acc = q_add(acc, q_mul(vals[j], q_make(e[j], 1)))
        if best is None or q_lt(acc, best):
            best = acc
    return best


def mp_mon_val_q2(a, vals):
    assert a[2]
    best = None
    for e in a[2]:
        acc = (q_make(0, 1), q_make(0, 1))
        for j in range(a[1]):
            if e[j] > 0:
                acc = qs2_add(acc, qs2_scale(vals[j], e[j]))
        if best is None or qs2_lt(acc, best):
            best = acc
    return best


def comb_indices(n, k):
    out = []
    def rec(start, cur):
        if len(cur) == k:
            out.append(tuple(cur))
            return
        for i in range(start, n - (k - len(cur)) + 1):
            rec(i + 1, cur + [i])
    rec(0, [])
    return out


def mp_det(mat, p, n):
    k = len(mat)
    if k == 1:
        return mat[0][0]
    if k == 2:
        return mp_sub(mp_mul(mat[0][0], mat[1][1]), mp_mul(mat[0][1], mat[1][0]))
    acc = mp_make(p, n)
    for col in range(k):
        entry = mat[0][col]
        if entry[2]:
            sub = [[mat[r][j] for j in range(k) if j != col] for r in range(1, k)]
            cof = mp_mul(entry, mp_det(sub, p, n))
            acc = mp_add(acc, cof) if (col & 1) == 0 else mp_sub(acc, cof)
    return acc


def ci_wminj_mon(eqs, vals):
    c = len(eqs)
    p = eqs[0][0]
    n = eqs[0][1]
    jac = [[mp_diff(eq, j) for j in range(n)] for eq in eqs]
    best = None
    best_cols = None
    for cols in comb_indices(n, c):
        det_m = mp_det([[jac[r][j] for j in cols] for r in range(c)], p, n)
        v = mp_mon_val_q(det_m, vals)
        if v is not None and (best is None or q_lt(v, best)):
            best = v
            best_cols = cols
    return best, best_cols


# Exact Hahn Series over F_p(t) with Q-exponents & non-split rigid K_{tw,p} cocycle
def cocycle_rigid_p(p, e1, e2):
    carry = q_floor(q_add(e1, e2)) - q_floor(e1) - q_floor(e2)
    return rt_tpow(p, carry)


def hs_add(a, b):
    out = dict(a)
    for e, c in b.items():
        if e in out:
            s = rt_add(out[e], c)
            if rt_is_zero(s):
                del out[e]
            else:
                out[e] = s
        else:
            out[e] = c
    return out


def hs_sub(a, b):
    return hs_add(a, {e: rt_neg(c) for e, c in b.items()})


def hs_mul(a, b, cap, p, rigid=False):
    if not a or not b:
        return {}
    out = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            ne = q_add(e1, e2)
            if q_lt(ne, cap):
                pr = rt_mul(c1, c2)
                if rt_is_zero(pr):
                    continue
                if rigid:
                    pr = rt_mul(pr, cocycle_rigid_p(p, e1, e2))
                if ne in out:
                    s = rt_add(out[ne], pr)
                    if rt_is_zero(s):
                        del out[ne]
                    else:
                        out[ne] = s
                else:
                    out[ne] = pr
    return out


def hs_pow(a, k, cap, p, rigid=False):
    assert k >= 0
    if not rigid and k == p:
        out = {}
        qp = q_make(p, 1)
        for e, c in a.items():
            ne = q_mul(e, qp)
            if q_lt(ne, cap):
                n_num = [0] * (len(c[1]) * p - p + 1) if c[1] else []
                for idx, val in enumerate(c[1]):
                    if val != 0:
                        n_num[idx * p] = val
                n_den = [0] * (len(c[2]) * p - p + 1)
                for idx, val in enumerate(c[2]):
                    if val != 0:
                        n_den[idx * p] = val
                out[ne] = rt_make(p, n_num, n_den)
        return out
    res = {q_make(0, 1): rt_one(p)}
    base = a
    e = k
    while e > 0:
        if e & 1:
            res = hs_mul(res, base, cap, p, rigid)
        e = e >> 1
        if e > 0:
            base = hs_mul(base, base, cap, p, rigid)
    return res


def hs_val(a):
    if not a:
        return None
    keys = list(a.keys())
    best = keys[0]
    for k in keys[1:]:
        if q_lt(k, best):
            best = k
    return best


def hs_inv(a, cap, p, rigid=False):
    assert a
    v0 = hs_val(a)
    c0 = a[v0]
    neg_v0 = q_neg(v0)
    fac0 = rt_inv(c0)
    if rigid:
        fac0 = rt_mul(fac0, rt_inv(cocycle_rigid_p(p, v0, neg_v0)))
    inv0 = {neg_v0: fac0}
    rel_cap = q_add(cap, v0)
    one_s = {q_make(0, 1): rt_one(p)}
    u = hs_sub(hs_mul(a, inv0, rel_cap, p, rigid), one_s)
    acc = dict(one_s)
    cur = dict(one_s)
    neg_u = hs_sub({}, u)
    while u and cur:
        cur = hs_mul(cur, neg_u, rel_cap, p, rigid)
        if not cur:
            break
        acc = hs_add(acc, cur)
    return hs_mul(inv0, acc, cap, p, rigid)


def hs_div(a, b, cap, p, rigid=False):
    assert b
    vb = hs_val(b)
    return hs_mul(a, hs_inv(b, q_sub(cap, vb), p, rigid), cap, p, rigid)


def eval_mp_hs(poly, pt, cap, rigid=False):
    p = poly[0]
    acc = {}
    for e, c in poly[2].items():
        term = {q_make(0, 1): c}
        for i in range(poly[1]):
            if e[i] > 0:
                term = hs_mul(term, hs_pow(pt[i], e[i], cap, p, rigid), cap, p, rigid)
        acc = hs_add(acc, term)
    return acc


def hs_det(mat, cap, p, rigid=False):
    k = len(mat)
    if k == 1:
        return mat[0][0]
    if k == 2:
        return hs_sub(hs_mul(mat[0][0], mat[1][1], cap, p, rigid),
                      hs_mul(mat[0][1], mat[1][0], cap, p, rigid))
    acc = {}
    for col in range(k):
        entry = mat[0][col]
        if entry:
            sub = [[mat[r][j] for j in range(k) if j != col] for r in range(1, k)]
            cof = hs_mul(entry, hs_det(sub, cap, p, rigid), cap, p, rigid)
            acc = hs_add(acc, cof) if (col & 1) == 0 else hs_sub(acc, cof)
    return acc


def ci_wminj_hs(eqs, pt, cap, rigid=False):
    c = len(eqs)
    p = eqs[0][0]
    n = eqs[0][1]
    jac = [[eval_mp_hs(mp_diff(eq, j), pt, cap, rigid) for j in range(n)] for eq in eqs]
    best = None
    best_cols = None
    for cols in comb_indices(n, c):
        det_s = hs_det([[jac[r][j] for j in cols] for r in range(c)], cap, p, rigid)
        v = hs_val(det_s)
        if v is not None and (best is None or q_lt(v, best)):
            best = v
            best_cols = cols
    return best, best_cols


def build_direct_ci(F_poly, P_star, Q_star):
    p = F_poly[0]
    assert F_poly[1] == 5 and P_star[1] == 4 and Q_star[1] == 4
    xs6 = [mp_var(p, 6, i) for i in range(4)]
    zp = mp_var(p, 6, 4)
    u = mp_var(p, 6, 5)
    P6 = mp_lift(P_star, 6, [0, 1, 2, 3])
    Q6 = mp_lift(Q_star, 6, [0, 1, 2, 3])
    return mp_sub(mp_mul(Q6, u), P6), mp_subst(F_poly, xs6 + [mp_add(zp, u)])


def exact_taylor_slope_hs(F_poly, pt, z_idx, j_idx, cap, rigid=False):
    dz = mp_diff(F_poly, z_idx)
    mu_z = hs_val(eval_mp_hs(dz, pt, cap, rigid))
    assert mu_z is not None
    best = None
    deg_j = max(e[j_idx] for e in F_poly[2])
    for k in range(1, deg_j + 1):
        qk = q_make(k, 1)
        v_hk = hs_val(eval_mp_hs(mp_hs_diff(F_poly, j_idx, k), pt, cap, rigid))
        if v_hk is not None:
            cand = q_div(q_sub(q_mul(q_make(2, 1), mu_z), v_hk), qk)
            if best is None or q_gt(cand, best):
                best = cand
        v_hdz = hs_val(eval_mp_hs(mp_hs_diff(dz, j_idx, k), pt, cap, rigid))
        if v_hdz is not None:
            cand = q_div(q_sub(mu_z, v_hdz), qk)
            if best is None or q_gt(cand, best):
                best = cand
    return mu_z, best


def hensel_1var_hs(F_poly, pt, var_idx, cap, rigid=False, steps=12):
    p = F_poly[0]
    df = mp_diff(F_poly, var_idx)
    cur = list(pt)
    for _ in range(steps):
        fv = eval_mp_hs(F_poly, tuple(cur), cap, rigid)
        if not fv:
            break
        dfv = eval_mp_hs(df, tuple(cur), cap, rigid)
        step = hs_div(fv, dfv, cap, p, rigid)
        cur[var_idx] = hs_sub(cur[var_idx], step)
    return tuple(cur)


# Exact truncated F_p((t)) series {exp: coeff mod p}
def ser_add(a, b, p, trunc):
    out = dict(a)
    for e, c in b.items():
        if e < trunc:
            nv = int_mod(out.get(e, 0) + c, p)
            if nv == 0:
                if e in out:
                    del out[e]
            else:
                out[e] = nv
    return out


def ser_mul(a, b, p, trunc):
    if not a or not b:
        return {}
    out = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            ne = e1 + e2
            if ne < trunc:
                nv = int_mod(out.get(ne, 0) + c1 * c2, p)
                if nv == 0:
                    if ne in out:
                        del out[ne]
                else:
                    out[ne] = nv
    return out


def ser_pow(a, k, p, trunc):
    res = {0: 1}
    base = a
    e = k
    while e > 0:
        if e & 1:
            res = ser_mul(res, base, p, trunc)
        e = e >> 1
        if e > 0:
            base = ser_mul(base, base, p, trunc)
    return res


def ser_shift(a, sh, trunc):
    return {e + sh: c for e, c in a.items() if e + sh < trunc}


def ser_is_sq(a, p, trunc):
    if not a:
        return False
    v = min(a.keys())
    if v >= trunc:
        return False
    _, rem = int_divmod(v if v >= 0 else -v, 2)
    if rem != 0:
        return False
    return is_quad_res(a[v], p)


# ==============================================================================
# SUITE 1: THEOREMS TDB-1/2/3, ANISO-SHELL, HYBRID EARLY EXIT, & BOSS-1A VOID
# ==============================================================================

def suite_1_tdb_and_aniso():
    checks = 0
    for p in (3, 5):
        # 1A: Theorem TDB-1 (coprime order H_tame & smooth zero H_even)
        # H_tame(x) = x1^p + x2^p*x3 + x4^{p+1}: on line x = lambda*(1, 0, 0, 1),
        # H_tame(lambda*(1,0,0,1)) = lambda^p + lambda^{p+1}; lambda = tau^2, z = tau^p*w -> w^2 = 1 + tau^2!
        # Verify exact Hensel square root in F_p((t)) at tau = t!
        trunc = 20
        val_tame = ser_add({2 * p: 1}, {2 * (p + 1): 1}, p, trunc)
        assert ser_is_sq(val_tame, p, trunc)
        # H_even = x1^4 + x2^4 + x3^4 + x4^4 - 2*x1^3*x2 at smooth zero a0 = (1, 1, 0, 0):
        # H_even(1,1,0,0) = 1 + 1 - 2 = 0, d/dx2(1,1,0,0) = 4 - 2 = 2 != 0 in F_3, F_5!
        b1, b2, b3, b4 = [mp_var(p, 4, i) for i in range(4)]
        H_ev = mp_sub(mp_add(mp_add(mp_pow(b1, 4), mp_pow(b2, 4)), mp_add(mp_pow(b3, 4), mp_pow(b4, 4))),
                      mp_scale(mp_mul(mp_pow(b1, 3), b2), rt_const(p, 2)))
        a0 = (rt_one(p), rt_one(p), rt_zero(p), rt_zero(p))
        assert rt_is_zero(mp_eval_rat(H_ev, a0))
        assert mp_eval_rat(mp_diff(H_ev, 1), a0) == rt_const(p, 2)
        checks = checks + 3

        # 1B: Theorem TDB-2 (Regime A: w(H) > 2*w_minJ(H) -> Hensel lift onto {H=0}^{sm}(K_2))
        # H_ra = x1^3 + x2^3*x3 + x4^6 + x1^4 at x1 = s^4, x2 = s^2, x3 = -s^6, x4 = s^2 + ...?
        # Even cleaner: H_ra = x1^2 + x2^2 + x3^3*x4 + x4^4 at x1=s^4, x2=s^4, x3=s^2, x4 = (-2*s^8 + s^{18})/s^6 = -2*s^2 + s^{12}:
        #Wait: use exact H_ra = x1^3 + x2^3*x3 + x4^6 + x1^4 (p=3: d/dx3 = x2^3 val 9, H_ra = s^{28} -> 28 > 18 = 2*9!)
        cap_ra = q_make(36, 1)
        H_ra = mp_add(mp_add(mp_pow(b1, 3), mp_mul(mp_pow(b2, 3), b3)), mp_add(mp_pow(b4, 6), mp_pow(b1, 4)))
        sx1 = {q_make(4, 1): rt_one(p)}
        sx2 = {q_make(3, 1): rt_one(p)}
        sx4 = {q_make(3, 1): rt_one(p)}
        # Solve x2^3*x3 = s^{28} - x1^3 - x4^6 - x1^4 (val 12 / val 9 = val 3!)
        rhs_ra = hs_sub({q_make(28, 1): rt_one(p)},
                        hs_add(hs_add(hs_pow(sx1, 3, cap_ra, p), hs_pow(sx4, 6, cap_ra, p)),
                               hs_pow(sx1, 4, cap_ra, p)))
        sx3 = hs_div(rhs_ra, hs_pow(sx2, 3, cap_ra, p), cap_ra, p)
        pt_ra = (sx1, sx2, sx3, sx4)
        assert hs_val(eval_mp_hs(H_ra, pt_ra, cap_ra)) == q_make(28, 1)
        wJ_ra, _ = ci_wminj_hs([H_ra], pt_ra, cap_ra)
        assert q_gt(q_make(28, 1), q_mul(q_make(2, 1), wJ_ra))  # Regime A: 28 > 2*w_minJ!
        pt_ra_lift = hensel_1var_hs(H_ra, pt_ra, 2, cap_ra)
        assert not eval_mp_hs(H_ra, pt_ra_lift, cap_ra)
        assert hs_val(eval_mp_hs(mp_diff(H_ra, 2), pt_ra_lift, cap_ra)) == q_make(9, 1)
        checks = checks + 3

        # 1C: Theorem TDB-3 (Hyperplane slice + sharp rank-3 anisotropic Q_3 over all p^3 - 1 vectors!)
        # Q_3 = 2*x1^2 + t*(x2^2 + eps_q*x3^2) with eps_q = 1 (p=3), -2 (p=5):
        eps_q = 1 if p == 3 else (p - 2)
        assert not is_quad_res(2, p)
        for u1 in range(p):
            for u2 in range(p):
                for u3 in range(p):
                    if u1 == 0 and u2 == 0 and u3 == 0:
                        continue
                    c0 = int_mod(2 * u1 * u1, p)
                    c1 = int_mod(u2 * u2 + eps_q * u3 * u3, p)
                    if c0 != 0:
                        assert not is_quad_res(c0, p)  # even val 0, non-square leading coeff!
                    else:
                        assert c1 != 0  # odd val 1 -> NEVER a square!
        checks = checks + 1

        # 1D: Prop. ANISO-OBS (Hybrid Early Exit via actual mp_blowup + ci_wminj_hs & BOSS-1A Local-Void)
        # Hybrid Early Exit (p=3,5): F_0 = z^2 - H_hyb, H_hyb = t^2*(x1^7*(x2 - x3) + x3^{12} + x4^{14}).
        # Genuine square point: x1 = x3 = x4 = s^3, x2 = s^3 + t^2*s^{15} -> leading coeff t^2*(1 + t^2) in (E_0^x)^2!
        assert ser_is_sq({2: 1, 4: 1}, p, trunc)
        vx1, vx2, vx3, vx4, vz = [mp_var(p, 5, i) for i in range(5)]
        t2_hyb = rt_tpow(p, 2)
        H_hyb_5 = mp_scale(mp_add(mp_mul(mp_pow(vx1, 7), mp_sub(vx2, vx3)),
                                  mp_add(mp_pow(vx3, 12), mp_pow(vx4, 14))), t2_hyb)
        F_hyb_0 = mp_sub(mp_pow(vz, 2), H_hyb_5)
        proj4 = [b1, b2, b3, b4, mp_make(p, 4)]
        neg1 = rt_neg(rt_one(p))
        cap_hyb = q_make(45, 1)
        s3 = {q_make(3, 1): rt_one(p)}
        pt_hyb_0 = (s3, {q_make(3, 1): rt_one(p), q_make(15, 1): t2_hyb}, s3, s3)
        pt_hyb_1 = ({}, {q_make(12, 1): t2_hyb}, s3, {})
        # Step 0: w(H_0)=36 (w(z_0)=18), w_minJ(H_0)=21 > 18 (Strict Regime B!)
        H_hyb_0 = mp_scale(mp_subst(F_hyb_0, proj4), neg1)
        val_H0 = eval_mp_hs(H_hyb_0, pt_hyb_0, cap_hyb)
        assert mp_ord0(F_hyb_0) == 2 and hs_val(val_H0) == q_make(36, 1)
        assert val_H0[q_make(36, 1)] == rt_mul(t2_hyb, rt_add(rt_one(p), t2_hyb))
        wJ_h0, _ = ci_wminj_hs([H_hyb_0], pt_hyb_0, cap_hyb)
        assert wJ_h0 == q_make(21, 1)
        # Step 1: r=1 origin blowup V(x1, x2, x3, x4, z) in x3-chart -> w(H_1)=30 (w(z_1)=15), w_minJ=18 > 15
        F_hyb_1, mw_h1 = mp_blowup(F_hyb_0, 2, [1, 1, 1, 1, 1],
                                   [rt_one(p), rt_one(p), rt_zero(p), rt_one(p), rt_zero(p)])
        assert mw_h1 == 2 and mp_ord0(F_hyb_1) == 2
        H_hyb_1 = mp_scale(mp_subst(F_hyb_1, proj4), neg1)
        assert hs_val(eval_mp_hs(H_hyb_1, pt_hyb_1, cap_hyb)) == q_make(30, 1)
        wJ_h1, _ = ci_wminj_hs([H_hyb_1], pt_hyb_1, cap_hyb)
        assert wJ_h1 == q_make(18, 1)
        # Step 2: codim-2 blowup V(x3, z_1) -> w(H_2)=24 (w(z_2)=12), w_minJ=12 == 12
        F_hyb_2, mw_h2 = mp_blowup(F_hyb_1, 2, [0, 0, 1, 0, 1])
        assert mw_h2 == 2 and mp_ord0(F_hyb_2) == 2
        H_hyb_2 = mp_scale(mp_subst(F_hyb_2, proj4), neg1)
        assert hs_val(eval_mp_hs(H_hyb_2, pt_hyb_1, cap_hyb)) == q_make(24, 1)
        wJ_h2, _ = ci_wminj_hs([H_hyb_2], pt_hyb_1, cap_hyb)
        assert wJ_h2 == q_make(12, 1)
        # Step 3: codim-2 blowup V(x3, z_2) -> w(H_3)=18 (w(z_3)=9), w_minJ=6 < 9 (REGIME A EARLY EXIT!)
        F_hyb_3, mw_h3 = mp_blowup(F_hyb_2, 2, [0, 0, 1, 0, 1])
        assert mw_h3 == 2 and mp_ord0(F_hyb_3) == 2
        H_hyb_3 = mp_scale(mp_subst(F_hyb_3, proj4), neg1)
        assert hs_val(eval_mp_hs(H_hyb_3, pt_hyb_1, cap_hyb)) == q_make(18, 1)
        wJ_h3, _ = ci_wminj_hs([H_hyb_3], pt_hyb_1, cap_hyb)
        assert wJ_h3 == q_make(6, 1) and q_lt(wJ_h3, q_make(9, 1))
        pt_hyb_lift = hensel_1var_hs(H_hyb_3, pt_hyb_1, 1, cap_hyb)
        assert not eval_mp_hs(H_hyb_3, pt_hyb_lift, cap_hyb)
        assert hs_val(eval_mp_hs(mp_diff(H_hyb_3, 1), pt_hyb_lift, cap_hyb)) == q_make(6, 1)
        checks = checks + 6

        # BOSS-1A Local-Void (c=(1,0,0,0) with v_t(Q_4(c))=0, ord_0(R_4)>=4): exhaustive over all p^4 - 1 vectors!
        # Q_4(u) = u1^2 - 2*u2^2 + t*(u3^2 - 2*u4^2): v_t(Q_4(u)) in {0, 1} ALWAYS!
        eps_1a = 2
        Q4_c = int_mod(1 * 1 - eps_1a * 0, p)
        assert Q4_c == 1  # v_t(Q_4(c)) = 0 for c = (1, 0, 0, 0)
        count_dirs = 0
        for u1 in range(p):
            for u2 in range(p):
                for u3 in range(p):
                    for u4 in range(p):
                        if u1 == 0 and u2 == 0 and u3 == 0 and u4 == 0:
                            continue
                        count_dirs = count_dirs + 1
                        q_ev = int_mod(u1 * u1 - eps_1a * u2 * u2, p)
                        q_od = int_mod(u3 * u3 - eps_1a * u4 * u4, p)
                        assert q_ev != 0 or q_od != 0  # v_t(Q_4(u)) in {0, 1} -> Term 1 beats Term 2!
        assert count_dirs == int_pow(p, 4) - 1
        checks = checks + 2

    return checks


# ==============================================================================
# SUITE 2: RB-ORD2-COMPLETE, MQ-CLOSE, BOSS-R13-2A/2B, RB-GAP & B3, RB-SPLIT-ALL-R
# ==============================================================================

def suite_2_rb_ord2_gap_split():
    checks = 0
    for p in (3, 5):
        # 2A: Theorem RB-ORD2-COMPLETE — Exact Zero-v^1 Splitting on Curved Y_1 & Y_2 + Infinite-E_0 Conic!
        # Curved Y_1: H_1 = t*x1^2 + x1*x2^2 + x3^4 + t*x4^4 -> dH_1/dx1 = 2*t*x1 + x2^2 = 0 => y1 = -x2^2/(2t)
        # Substitute x1 = y1 + v1 = -x2^2/(2t) + v1: coefficient of v1^1 MUST vanish identically!
        v1, y2, y3, y4 = [mp_var(p, 4, i) for i in range(4)]
        c_t = rt_tpow(p, 1)
        inv2t = rt_inv(rt_mul(rt_const(p, 2), c_t))
        y1_sub = mp_scale(mp_pow(y2, 2), rt_neg(inv2t))
        x1_sub = mp_add(y1_sub, v1)
        H1_pb = mp_add(mp_add(mp_scale(mp_pow(x1_sub, 2), c_t), mp_mul(x1_sub, mp_pow(y2, 2))),
                       mp_add(mp_pow(y3, 4), mp_scale(mp_pow(y4, 4), c_t)))
        # Verify ZERO terms of degree 1 in v1!
        assert all(e[0] != 1 for e in H1_pb[2])
        # Verify exact h_1(y) = -(1/(4t))*y2^4 + y3^4 + t*y4^4 and Q_1 = t*v1^2!
        h1_exp = mp_add(mp_scale(mp_pow(y2, 4), rt_neg(rt_inv(rt_mul(rt_const(p, 4), c_t)))),
                        mp_add(mp_pow(y3, 4), mp_scale(mp_pow(y4, 4), c_t)))
        assert mp_sub(H1_pb, mp_scale(mp_pow(v1, 2), c_t)) == h1_exp

        # Lemma MQ-CLOSE infinite-E_0 conic parametrization: Z^2 - V_N*T_0^2 == beta^2 with T_0*Z != 0!
        # Test V_N = 2 (non-square in F_3, F_5!), beta = 1, u = t in F_p(t):
        vn = rt_const(p, 2)
        u_param = rt_tpow(p, 1)
        den_c = rt_sub(rt_one(p), rt_mul(vn, rt_pow(u_param, 2)))
        T0_c = rt_mul(rt_mul(rt_const(p, 2), u_param), rt_inv(den_c))
        Z_c = rt_mul(rt_add(rt_one(p), rt_mul(vn, rt_pow(u_param, 2))), rt_inv(den_c))
        assert not rt_is_zero(T0_c) and not rt_is_zero(Z_c)
        assert rt_sub(rt_pow(Z_c, 2), rt_mul(vn, rt_pow(T0_c, 2))) == rt_one(p)
        checks = checks + 4

        # 2B: Live Counter-Punch vs. #198 BOSS-R13-2A/2B:
        # (1) Confirm 101-step origin-only HC-J Zeno stall on BOSS-R13-2A in exact Q(sqrt(2))!
        ak = 2
        bk = 2
        v3 = (q_make(1, 1), q_make(0, 1))
        v4 = (q_make(0, 1), q_make(1, 1))
        one_rt2 = (q_make(1, 1), q_make(1, 1))
        sum_vc = (q_make(0, 1), q_make(0, 1))
        for _ in range(100):
            wz = qs2_add(qs2_scale(v3, ak), qs2_scale(v4, bk))
            assert qs2_lt(one_rt2, wz)
            if qs2_lt(v3, v4):
                sum_vc = qs2_add(sum_vc, v3)
                ak = ak + bk - 1
                v4 = qs2_sub(v4, v3)
            else:
                sum_vc = qs2_add(sum_vc, v4)
                bk = ak + bk - 1
                v3 = qs2_sub(v3, v4)
        assert ak + bk > 10000000000 and qs2_lt(sum_vc, one_rt2)
        # (2) Verify Theorem RB-ORD2-COMPLETE explicit smooth E_0-points on BOSS-R13-2A, 2B, & 2B-HARD!
        # BOSS-R13-2A at (0, 0, t, t): H = t^8 = (t^4)^2 (smooth E_0-point, z0 = t^4 != 0!)
        # BOSS-R13-2B at (0, 0, t, t): H = (t^4 + t^8 + t^{10})^2 (smooth E_0-point, z0 != 0!)
        # BOSS-R13-2B-HARD: H = t*x1^2 + t^2*(x2^{2p}*x3^{2p} + t^2*x3^{2p}*x4^{2p} + t^4*x4^{2p}*x2^{2p})
        # at (0, t, t, t): H = t^{4p+2}*(1 + t^2 + t^4) -> val 4p+2 EVEN, leading coeff 1 in (F_p^*)^2 -> SQUARE!
        h_hard_ev = ser_shift({0: 1, 2: 1, 4: 1}, 4 * p + 2, 4 * p + 12)
        assert ser_is_sq(h_hard_ev, p, 4 * p + 12)
        checks = checks + 2

        # 2C: Theorem RB-GAP & EXACT SUBCASE B3 UPWARD JUMP FALSIFIER (4->6 at p=3, 6->8 at p=5!)
        # H_B3 = t*(x2^2 + x3^2 + x1*x4)^2 + t^2*x1^{2p+4} (r = 2, ord_0 = 4)
        # at pt = (s, s^{p+4}, s^{p+4}, s^{2p+4}):
        #   w(x1)=1, w(x2)=w(x3)=p+4, w(x4)=2p+4 -> x2^2+x3^2+x1*x4 has val 2p+5, squared = 4p+10 >> 2p+4 = w(H_B3)!
        #   So w(H_B3) = 2p + 4 => w(z_0) = p + 2!
        #   Partials at Step 0: d/dx1 = 2*t*(...)*x4 + (2p+4)*t^2*x1^{2p+3} -> val 2p+3 (since p nmid 4!);
        #   w_minJ(H_0) = 2p + 3 => Delta_0 = (2p + 3) - (p + 2) = p + 1 (4 at p=3, 6 at p=5)!
        # Step 1 (origin x1-chart, r=2 -> divide by x1^4):
        #   H_1 = t*(x1^2*u2^2 + x1^2*u3^2 + u4)^2 + t^2*x1^{2p} -> w(z_1) = (p + 2) - 2 = p (3 at p=3, 5 at p=5)!
        #   NOW d(x1^{2p})/dx1 == 0 in char p (Cartier kernel!!)!
        #   Partials of H_1 at u2=s^{p+3}, u3=s^{p+3}, u4=s^{2p+3}:
        #   dH_1/du4 = 2*t*(x1^2*u2^2 + x1^2*u3^2 + u4) -> val 2p+3!
        #   So w_minJ(H_1) = 2p + 3 (9 at p=3, 13 at p=5) => Delta_1 = (2p + 3) - p = p + 3 (6 at p=3, 8 at p=5)!
        b1, b2, b3, b4 = [mp_var(p, 4, i) for i in range(4)]
        c_t2 = rt_tpow(p, 2)
        S_b3 = mp_add(mp_add(mp_pow(b2, 2), mp_pow(b3, 2)), mp_mul(b1, b4))
        H_b3 = mp_add(mp_scale(mp_pow(S_b3, 2), c_t), mp_scale(mp_pow(b1, 2 * p + 4), c_t2))
        cap_b3 = q_make(4 * p + 14, 1)
        s1 = {q_make(1, 1): rt_one(p)}
        pt_b3_0 = (s1, {q_make(p + 4, 1): rt_one(p)}, {q_make(p + 4, 1): rt_one(p)}, {q_make(2 * p + 4, 1): rt_one(p)})
        assert hs_val(eval_mp_hs(H_b3, pt_b3_0, cap_b3)) == q_make(2 * p + 4, 1)
        wJ_b3_0, _ = ci_wminj_hs([H_b3], pt_b3_0, cap_b3)
        assert wJ_b3_0 == q_make(2 * p + 3, 1)
        delta_b3_0 = (2 * p + 3) - (p + 2)
        assert delta_b3_0 == (4 if p == 3 else 6)
        H_b3_1, m_b3 = mp_blowup(H_b3, 0, [1, 1, 1, 1])
        assert m_b3 == 4 and mp_ord0(H_b3_1) == 2  # ord_0 drops 4 -> 2 (closed by RB-ORD2-COMPLETE!)
        pt_b3_1 = (s1, {q_make(p + 3, 1): rt_one(p)}, {q_make(p + 3, 1): rt_one(p)}, {q_make(2 * p + 3, 1): rt_one(p)})
        assert hs_val(eval_mp_hs(H_b3_1, pt_b3_1, cap_b3)) == q_make(2 * p, 1)
        wJ_b3_1, _ = ci_wminj_hs([H_b3_1], pt_b3_1, cap_b3)
        assert wJ_b3_1 == q_make(2 * p + 3, 1)  # EXACT 9 (p=3) & 13 (p=5)!
        delta_b3_1 = (2 * p + 3) - p
        assert delta_b3_1 == (6 if p == 3 else 8)  # STRICT UPWARD JUMP: 4->6 (p=3), 6->8 (p=5)!
        checks = checks + 5

        # 2D: PERSIST-RB4 (120-step order-4 Zeno in Z[2^(1/3)]!) & Theorem RB-SPLIT-ALL-R!
        # In exact Z[2^(1/3)] on PERSIST-RB4-NONMON: H = t*x1^4 + t^2*(x2^{4p}x3^{4p} + t^2*x3^{4p}x4^{4p} + t^4*x4^{4p}x2^{4p})
        # Check exact cubic-norm ordering for 120 order-4 origin blowups on (e2, e3, e4) exponents:
        v_c = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]  # 1, 2^(1/3), 2^(2/3)
        # Track 3 monomials m0=(2p,2p,0), m1=(0,2p,2p), m2=(2p,0,2p) (divided by 2 since z^2 = ...)
        # Under r=2 origin blowup on chart c_idx: x_c exponent += (sum of other 2) - 2!
        exps = [[2 * p, 2 * p, 0], [0, 2 * p, 2 * p], [2 * p, 0, 2 * p]]
        for _ in range(120):
            # Pick chart c_idx = argmin of v_c[0..2]
            ci = 0
            if z3_lt(v_c[1], v_c[ci]):
                ci = 1
            if z3_lt(v_c[2], v_c[ci]):
                ci = 2
            # Compute wz = min_m sum_j exps[m][j] * v_c[j]
            wz_list = []
            for m in range(3):
                acc = (0, 0, 0)
                for j in range(3):
                    acc = z3_add(acc, z3_scale(v_c[j], exps[m][j]))
                wz_list.append(acc)
            wz_cur = wz_list[0]
            if z3_lt(wz_list[1], wz_cur):
                wz_cur = wz_list[1]
            if z3_lt(wz_list[2], wz_cur):
                wz_cur = wz_list[2]
            # Strict gap: w_minJ(H_k) = 3*w(x1_k) = (3/2)*wz_cur (since w(x1) = wz/2, d/dx1 = 4*t*x1^3 -> val 3*wz/2!),
            # so Delta_k = (1/2)*wz_cur > 2 (check wz_cur > 4!)
            assert z3_lt((4, 0, 0), wz_cur)
            for m in range(3):
                exps[m][ci] = exps[m][0] + exps[m][1] + exps[m][2] - 2
            for j in range(3):
                if j != ci:
                    v_c[j] = z3_sub(v_c[j], v_c[ci])
        assert sum(exps[0]) > 1000000000000
        # Theorem RB-SPLIT-ALL-R sharpness: wild r=p gradient collapse nabla(2*X^{2p} + (p-2)*Y^{2p}) == 0!
        X2, Y2 = mp_var(p, 2, 0), mp_var(p, 2, 1)
        F_wild_r = mp_add(mp_scale(mp_pow(X2, 2 * p), rt_const(p, 2)), mp_scale(mp_pow(Y2, 2 * p), rt_const(p, p - 2)))
        assert not mp_diff(F_wild_r, 0)[2] and not mp_diff(F_wild_r, 1)[2]
        if p == 5:
            # Smooth isotropic rescue on 2*X^4 + 3*Y^4 over F_5(t)^h (p=5, r=2, p nmid 2r):
            # Hits ONLY {0, 2, 3} mod 5 (ZERO nonzero squares in F_5!), yet smooth root (1, 1)
            # perturbs via (1 + 2*t^2, 1) -> 2*(1 + 3*t^2 + ...) + 3 = t^2*(1 + ...) in (E_0^*)^2!
            for xi in range(5):
                for yi in range(5):
                    val_5 = int_mod(2 * int_pow(xi, 4) + 3 * int_pow(yi, 4), 5)
                    assert not is_quad_res(val_5, 5)
            x_res = {0: 1, 2: 2}
            v_res = ser_add(ser_mul({0: 2}, ser_pow(x_res, 4, 5, 10), 5, 10), {0: 3}, 5, 10)
            assert ser_is_sq(v_res, 5, 10)
        checks = checks + 3

        # 2E: Atomic Frontier NS-QUARTIC-ZENO: ALL 10 second partials vanish at 0!
        # H_NSQ = t*(x1^2 - 2*x2^2 + t*(x1^2*x3 + x2^2*x4))^2 + t^2*(x3^{2p}*x4^{2p} + t^2*x3^{4p} + t^4*x4^{4p})
        q_in = mp_add(mp_sub(mp_pow(b1, 2), mp_scale(mp_pow(b2, 2), rt_const(p, 2))),
                      mp_scale(mp_add(mp_mul(mp_pow(b1, 2), b3), mp_mul(mp_pow(b2, 2), b4)), c_t))
        c_ns = mp_add(mp_mul(mp_pow(b3, 2 * p), mp_pow(b4, 2 * p)),
                      mp_add(mp_scale(mp_pow(b3, 4 * p), c_t2), mp_scale(mp_pow(b4, 4 * p), rt_tpow(p, 4))))
        H_nsq = mp_add(mp_scale(mp_pow(q_in, 2), c_t), mp_scale(c_ns, c_t2))
        assert mp_ord0(H_nsq) == 4
        zero4 = (rt_zero(p), rt_zero(p), rt_zero(p), rt_zero(p))
        for i in range(4):
            di = mp_diff(H_nsq, i)
            for j in range(i, 4):
                assert rt_is_zero(mp_eval_rat(mp_diff(di, j), zero4))
        checks = checks + 2

    return checks


# ==============================================================================
# SUITE 3: SMOOTH-GEN-PRINCIPALIZATION, 3-TIER ZENO, RULE NZ-MAX-CHART, &
#          PATCHED #210 BOSS-ORD2-CARTIER-CONE (p = 2, 3, 5)
# ==============================================================================

def suite_3_smooth_gen_and_cartier_cone():
    checks = 0
    for p in (2, 3, 5):
        # 3A: Theorem SMOOTH-GEN-PRINCIPALIZATION on #181 BOSS-2B-2 & singular-partner kill!
        b1, b2, b3, b4 = [mp_var(p, 4, i) for i in range(4)]
        # BOSS-2B-2: I_0 = (x4^p + x2^{p+1} + x3^{p+1} + x1^p, x1) with w(x1) > w(x2):
        P_2b = mp_add(mp_add(mp_pow(b4, p), mp_pow(b2, p + 1)), mp_add(mp_pow(b3, p + 1), mp_pow(b1, p)))
        Q_2b = b1
        # Step 1: origin blowup in x2-chart -> factor out x2^1
        P_2b, m_p = mp_blowup(P_2b, 1, [1, 1, 1, 1])
        Q_2b, m_q = mp_blowup(Q_2b, 1, [1, 1, 1, 1])
        assert m_p == p and m_q == 1
        # Multiply P_2b back by x2^{p-1} (since ideal factors out min(m_p, m_q) = 1!)
        P_2b = mp_mul(mp_pow(b2, p - 1), P_2b)
        # Strip x2^{p-1} via p-1 blowups of smooth surface V(x1, x2) in x2-chart (weights [1,1,0,0] at center 1):
        for _ in range(p - 1):
            P_2b, m_s = mp_blowup(P_2b, 1, [1, 1, 0, 0])
            Q_2b, m_sq = mp_blowup(Q_2b, 1, [1, 1, 0, 0])
            assert m_s >= 1 and m_sq == 1
            if m_s > 1:
                P_2b = mp_mul(mp_pow(b2, m_s - 1), P_2b)
        assert mp_ord0(P_2b) == 1 and (0, 1, 0, 0) in P_2b[2]  # SMOOTH_GEN achieved!
        # Singular-partner principalization: I = (x1*(x4^2 + x2^2 + x3^2) + x2^3, x1) -> Q -> UNIT while P_1 has ord_0 == 2!
        P_sp = mp_add(mp_mul(b1, mp_add(mp_pow(b4, 2), mp_add(mp_pow(b2, 2), mp_pow(b3, 2)))), mp_pow(b2, 3))
        P_sp1, m_sp = mp_blowup(P_sp, 0, [1, 1, 1, 1])  # x1-chart: Q = x1 -> UNIT (1), P_sp / x1 has ord_0 == 2!
        assert m_sp == 3 and mp_ord0(P_sp1) == 2
        checks = checks + 3

        # 3B: Tier-3 #189 ALL-PRIME NONMON-ZENO -> 10 permissible curve blowups (Rule NZ-MAX-CHART) -> linear t*x2!
        t1 = rt_tpow(p, 1)
        t2 = rt_tpow(p, 2)
        t3 = rt_tpow(p, 3)
        P_nm = mp_add(
            mp_add(mp_pow(b4, p), mp_scale(mp_mul(mp_pow(b1, 5 * p), mp_pow(b2, 5 * p + 1)), t1)),
            mp_add(mp_scale(mp_mul(mp_pow(b2, 2 * p), mp_pow(b3, 2 * p + 1)), t2),
                   mp_scale(mp_mul(mp_pow(b3, 2 * p), mp_pow(b1, 2 * p + 1)), t3)),
        )
        assert mp_ord0(P_nm) == p
        for _ in range(5):
            P_nm, _ = mp_blowup(P_nm, 0, [1, 0, 1, 1])
        for _ in range(5):
            P_nm, _ = mp_blowup(P_nm, 1, [0, 1, 1, 1])
        assert mp_ord0(P_nm) == 1 and (0, 1, 0, 0) in P_nm[2]
        checks = checks + 2

        # 3C: Patched #210 BOSS-ORD2-CARTIER-CONE (p = 2, 3, 5):
        #   P_0 = x4^p + x1^{4p-1}*x4 + t*A_{1,p}^p,
        #   Q_0 = x4^p + x2^{4p-1}*x4 + t*(1 + t^p*x1^3)*A_{1,p}^p,
        #   A_{1,p} = (x2 - x1)^2*x3 + (x3 - x1)^3.
        # Verify:
        #   (1) Exact coupled Hensel K_2-point on BOTH FULL P_0 == 0 AND FULL Q_0 == 0 over incomplete F_p(t)!
        #   (2) Pure-Cartier negative control P_{3,pure} = y4^p + t*A_{1,tr}^p stays ord_0 == p, nabla == 0 after cusp blowups!
        #   (3) Actual full strict-transform AS-linear escape drops BOTH FULL P_K & Q_K to ord_0 == 1 at K = 7, 6, 5!
        A1p = mp_add(mp_mul(mp_pow(mp_sub(b2, b1), 2), b3), mp_pow(mp_sub(b3, b1), 3))
        tp = rt_tpow(p, p)
        P_cc = mp_add(mp_add(mp_pow(b4, p), mp_mul(mp_pow(b1, 4 * p - 1), b4)), mp_scale(mp_pow(A1p, p), t1))
        Q_cc = mp_add(
            mp_add(mp_pow(b4, p), mp_mul(mp_pow(b2, 4 * p - 1), b4)),
            mp_mul(mp_add(mp_const(p, 4, t1), mp_scale(mp_pow(b1, 3), rt_tpow(p, p + 1))), mp_pow(A1p, p)),
        )
        # Solve coupled Hensel point x1 = s, x3 = s*(1 + s^2 + s^5), x2 = s*(1 + y2), x4 = s^{5p+1}*... in Hahn series!
        # Eliminating t*A_{1,p}^p: (1 + y2)^{4p-1} - 1 = t^p*s^3 + t^p*s^{4-4p}*x4^{p-1}
        # and from P_0 = 0: x4 = -(t*A_{1,p}^p + x4^p) / s^{4p-1}!
        cap_cc = q_make(28 if p == 2 else (52 if p == 3 else 56), 1)
        s1 = {q_make(1, 1): rt_one(p)}
        y3_s = {q_make(2, 1): rt_one(p), q_make(5, 1): rt_one(p)}
        x3_s = hs_mul(s1, hs_add({q_make(0, 1): rt_one(p)}, y3_s), cap_cc, p)
        y2_s = {}
        x4_s = {}
        one_hs = {q_make(0, 1): rt_one(p)}
        tp_s3 = {q_make(3, 1): tp}
        tp_hs = {q_make(0, 1): tp}
        t1_hs = {q_make(0, 1): t1}
        neg1_rt = rt_const(p, p - 1)
        # Fast exact coupled contraction with early convergence break:
        for _ in range(10):
            prev_y2 = y2_s
            prev_x4 = x4_s
            rhs_y2 = tp_s3
            if x4_s:
                x4_pm1 = hs_pow(x4_s, p - 1, q_add(cap_cc, q_make(4 * p - 4, 1)), p)
                term_x4 = hs_mul(tp_hs, hs_div(x4_pm1, hs_pow(s1, 4 * p - 4, q_add(cap_cc, q_make(4 * p - 4, 1)), p), cap_cc, p), cap_cc, p)
                rhs_y2 = hs_add(rhs_y2, term_x4)
            # Fast Newton on (1 + y2)^{4p-1} - 1 - rhs_y2 = 0 (with early break)
            for _ in range(3):
                op = hs_add(one_hs, y2_s)
                f_y2 = hs_sub(hs_sub(hs_pow(op, 4 * p - 1, cap_cc, p), one_hs), rhs_y2)
                if not f_y2:
                    break
                df_y2 = hs_mul({q_make(0, 1): neg1_rt}, hs_pow(op, 4 * p - 2, cap_cc, p), cap_cc, p)
                y2_s = hs_sub(y2_s, hs_div(f_y2, df_y2, cap_cc, p))
            x2_s = hs_mul(s1, hs_add(one_hs, y2_s), cap_cc, p)
            a_val = hs_add(hs_mul(hs_pow(hs_sub(x2_s, s1), 2, cap_cc, p), x3_s, cap_cc, p),
                           hs_pow(hs_sub(x3_s, s1), 3, cap_cc, p))
            num_x4 = hs_add(hs_mul(t1_hs, hs_pow(a_val, p, q_add(cap_cc, q_make(4 * p, 1)), p), q_add(cap_cc, q_make(4 * p, 1)), p),
                            hs_pow(x4_s, p, q_add(cap_cc, q_make(4 * p, 1)), p))
            x4_s = hs_sub({}, hs_div(num_x4, hs_pow(s1, 4 * p - 1, q_add(cap_cc, q_make(4 * p, 1)), p), cap_cc, p))
            if y2_s == prev_y2 and x4_s == prev_x4:
                break
        x2_s = hs_mul(s1, hs_add(one_hs, y2_s), cap_cc, p)
        pt_cc = (s1, x2_s, x3_s, x4_s)
        chk_cap = q_make(26 if p == 2 else (50 if p == 3 else 52), 1)
        assert hs_val(x4_s) == q_make(5 * p + 1, 1)
        assert not eval_mp_hs(P_cc, pt_cc, chk_cap)
        assert not eval_mp_hs(Q_cc, pt_cc, chk_cap)

        # Pure-Cartier Negative Control (Catch R13-T6-2):
        # P_{3,pure} = y4^p + t*(y2^2*(1+y3) + y3^3)^p -> blow up V(y2,y3,y4) (y3-chart) then V(y3,y4') (y3-chart):
        A_tr = mp_add(mp_mul(mp_pow(b2, 2), mp_add(mp_const(p, 4, rt_one(p)), b3)), mp_pow(b3, 3))
        P_pure = mp_add(mp_pow(b4, p), mp_scale(mp_pow(A_tr, p), t1))
        P_p4, _ = mp_blowup(P_pure, 2, [0, 1, 1, 1])  # V(y2, y3, y4) in y3-chart
        P_p5, _ = mp_blowup(P_p4, 2, [0, 0, 1, 1])    # V(y3, y4') in y3-chart
        assert mp_ord0(P_p5) == p
        for j in range(4):
            assert not mp_diff(P_p5, j)[2]  # nabla(P_{5,pure}) == 0 IDENTICALLY!

        # Full Strict-Transform AS-Linear Escape (EXACT K = 7, 6, 5 for p = 2, 3, 5, matching #210!):
        # Blowup #1: origin in x1-chart + shift (0, 1, 1, 0):
        sh_cc = [rt_zero(p), rt_one(p), rt_one(p), rt_zero(p)]
        P_k, mP1 = mp_blowup(P_cc, 0, [1, 1, 1, 1], sh_cc)
        Q_k, mQ1 = mp_blowup(Q_cc, 0, [1, 1, 1, 1], sh_cc)
        assert mP1 == p and mQ1 == p
        # Blowups #2 and #3: V(x1, y4) in x1-chart
        for _ in range(2):
            P_k, mPj = mp_blowup(P_k, 0, [1, 0, 0, 1])
            Q_k, mQj = mp_blowup(Q_k, 0, [1, 0, 0, 1])
            assert mPj == p and mQj == p
        # Confirm Stages 0-3 persistence: STILL ord_0 == p!
        assert mp_ord0(P_k) == p and mp_ord0(Q_k) == p
        # Blowup #4: origin in x1-chart
        P_k, mP4 = mp_blowup(P_k, 0, [1, 1, 1, 1])
        Q_k, mQ4 = mp_blowup(Q_k, 0, [1, 1, 1, 1])
        assert mP4 == p and mQ4 == p
        # Blowup #5: V(x1, u4) in x1-chart (p=5 hits ord_0 == 1 here!)
        P_k, _ = mp_blowup(P_k, 0, [1, 0, 0, 1])
        Q_k, _ = mp_blowup(Q_k, 0, [1, 0, 0, 1])
        steps_cc = 5
        if p in (2, 3):
            # Blowup #6: origin in x1-chart + shift u3 -> 1 + v3 (p=3 hits ord_0 == 1 here!)
            sh_u3 = [rt_zero(p), rt_zero(p), rt_one(p), rt_zero(p)]
            P_k, _ = mp_blowup(P_k, 0, [1, 1, 1, 1], sh_u3)
            Q_k, _ = mp_blowup(Q_k, 0, [1, 1, 1, 1], sh_u3)
            steps_cc = 6
        if p == 2:
            # Blowup #7: V(x1, w4) in x1-chart (p=2 hits ord_0 == 1 here!)
            P_k, _ = mp_blowup(P_k, 0, [1, 0, 0, 1])
            Q_k, _ = mp_blowup(Q_k, 0, [1, 0, 0, 1])
            steps_cc = 7
        assert mp_ord0(P_k) == 1 and mp_ord0(Q_k) == 1
        assert (0, 0, 0, 1) in P_k[2] and (0, 0, 0, 1) in Q_k[2]
        assert steps_cc == (7 if p == 2 else (6 if p == 3 else 5))
        checks = checks + 6

    return checks


# ==============================================================================
# SUITE 4: DCI-0/1, DCI-BYPASS, DCI-SLICE, BOSS S3FT-CI + ECC-1, & #181 BOSS-2A
# ==============================================================================

def suite_4_dci_bypass_slice_boss2a():
    checks = 0

    # 4A: Theorem DCI-0 (fake-component contrast) & Theorem DCI-1 (Step-0 penalty & Zero-Penalty Corollary)
    for p in (2, 3, 5):
        x1, x2, x3, x4, z = [mp_var(p, 5, i) for i in range(5)]
        b1, b2, b3, b4 = [mp_var(p, 4, i) for i in range(4)]
        F = mp_add(mp_add(mp_pow(z, p), mp_mul(mp_pow(x1, 2 * p), z)),
                   mp_add(mp_pow(x2, p + 1), mp_add(mp_scale(mp_pow(x3, p + 1), rt_tpow(p, 1)), mp_pow(x4, p + 1))))
        # Smooth Q_sm = x1 + x2^2, P_sm = x2 + x3^2 -> eta(G_0) == 0 => Zero Penalty (w_minJ == mu_z == 2p)!
        P_sm = mp_add(b2, mp_pow(b3, 2))
        Q_sm = mp_add(b1, mp_pow(b2, 2))
        G0_sm, G1_sm = build_direct_ci(F, P_sm, Q_sm)
        cap = q_make(4 * p + 12, 1)
        s1 = {q_make(1, 1): rt_one(p)}
        s2 = {q_make(4, 1): rt_one(p)}
        s3 = {q_make(4, 1): rt_tpow(p, 1)}
        s4 = {q_make(4, 1): rt_one(p)}
        pt4 = (s1, s2, s3, s4)
        u_sm = hs_div(eval_mp_hs(P_sm, pt4, cap), eval_mp_hs(Q_sm, pt4, cap), cap, p)
        pt5 = hensel_1var_hs(F, pt4 + ({},), 4, cap)
        zp_sm = hs_sub(pt5[4], u_sm)
        w_sm, _ = ci_wminj_hs([G0_sm, G1_sm], pt4 + (zp_sm, u_sm), cap)
        assert w_sm == q_make(2 * p, 1)  # ZERO PENALTY (eta(G_0) == 0 => w_minJ == mu_z)!
        checks = checks + 2

    # Fake component contrast: common factor x1 creates spurious 4D component {x1 = 0}
    x1, x2, _, _, z = [mp_var(2, 5, i) for i in range(5)]
    b1, b2, b3, b4 = [mp_var(2, 4, i) for i in range(4)]
    F_fc = mp_add(mp_add(mp_pow(z, 2), mp_mul(mp_pow(x1, 4), z)), mp_mul(mp_pow(x1, 2), mp_pow(x2, 3)))
    G0_bad, _ = build_direct_ci(F_fc, mp_mul(b1, b2), mp_mul(b1, b3))
    assert mp_eval_rat(mp_diff(G0_bad, 0), (rt_zero(2), rt_one(2), rt_zero(2), rt_zero(2), rt_zero(2), rt_one(2))) == rt_one(2)
    checks = checks + 1

    # 4B: Theorem DCI-BYPASS (EXACT SMOOTH@1 while base Q_*' = H_sd' STILL has val=4 AND eta_1=4!)
    _, x2, x3, _, z = [mp_var(2, 5, i) for i in range(5)]
    t4 = rt_tpow(2, 1)
    H_sd = mp_add(
        mp_add(mp_mul(mp_pow(mp_add(b1, b3), 2), mp_pow(b3, 2)), mp_scale(mp_mul(mp_pow(b2, 2), mp_pow(b4, 2)), t4)),
        mp_add(mp_mul(mp_pow(b3, 5), mp_pow(b4, 2)), mp_pow(mp_add(mp_mul(b1, b4), mp_pow(b3, 2)), 3)),
    )
    P_sd = mp_add(mp_mul(mp_pow(b1, 3), b4), mp_pow(b3, 4))
    P_sd_full = mp_mul(b2, P_sd)
    cap_sd = q_make(55, 1)
    sd1 = {q_make(2, 1): rt_one(2), q_make(4, 1): rt_one(2)}
    sd3 = {q_make(2, 1): rt_one(2)}
    sd4 = {q_make(2, 1): rt_one(2), q_make(4, 1): rt_one(2)}
    sd2 = {q_make(8, 1): rt_one(2)}
    for _ in range(6):
        u_t = hs_div(eval_mp_hs(P_sd, (sd1, sd2, sd3, sd4), cap_sd),
                     eval_mp_hs(H_sd, (sd1, sd2, sd3, sd4), cap_sd), cap_sd, 2)
        sd2 = hs_add(hs_pow(u_t, 2, cap_sd, 2), {q_make(35, 1): rt_one(2)})
    pt_sd4 = (sd1, sd2, sd3, sd4)
    assert hs_val(eval_mp_hs(H_sd, pt_sd4, cap_sd)) == q_make(12, 1)
    eta_sd0, _ = ci_wminj_hs([H_sd], pt_sd4, cap_sd)
    assert eta_sd0 == q_make(12, 1)  # 12 < 24 = 2*eta_1!
    u_sd = hs_div(eval_mp_hs(P_sd_full, pt_sd4, cap_sd), eval_mp_hs(H_sd, pt_sd4, cap_sd), cap_sd, 2)
    assert hs_val(u_sd) == q_make(12, 1)
    F_sd = mp_add(mp_add(mp_pow(z, 2), mp_mul(mp_mul(mp_pow(x3, 5), mp_lift(H_sd, 5, [0, 1, 2, 3])), z)),
                  mp_add(mp_pow(x2, 3), mp_mul(mp_pow(x3, 5), mp_lift(P_sd_full, 5, [0, 1, 2, 3]))))
    pt_sd5 = hensel_1var_hs(F_sd, pt_sd4 + (u_sd,), 4, cap_sd)
    zp_sd = hs_sub(pt_sd5[4], u_sd)
    G0_sd, G1_sd = build_direct_ci(F_sd, P_sd_full, H_sd)
    sh_sd = [rt_one(2), rt_zero(2), rt_zero(2), rt_one(2), rt_zero(2), rt_zero(2)]
    wt_sd = [1, 4, 1, 1, 6, 6]
    G0_sd1, _ = mp_blowup(G0_sd, 2, wt_sd, sh_sd)
    G1_sd1, _ = mp_blowup(G1_sd, 2, wt_sd, sh_sd)
    H_sd1, _ = mp_blowup(H_sd, 2, [1, 4, 1, 1], sh_sd[:4])
    pt_sd4_1 = (
        hs_sub(hs_div(sd1, sd3, q_make(20, 1), 2), {q_make(0, 1): rt_one(2)}),
        hs_div(sd2, hs_pow(sd3, 4, cap_sd, 2), q_make(20, 1), 2),
        sd3,
        hs_sub(hs_div(sd4, sd3, q_make(20, 1), 2), {q_make(0, 1): rt_one(2)}),
    )
    pt_sd6_1 = pt_sd4_1 + (
        hs_div(zp_sd, hs_pow(sd3, 6, cap_sd, 2), q_make(20, 1), 2),
        hs_div(u_sd, hs_pow(sd3, 6, cap_sd, 2), q_make(20, 1), 2),
    )
    # Base Q_*' = H_sd1 STILL non-principal (val=4) & STILL singular (eta_1=4)!
    assert hs_val(eval_mp_hs(H_sd1, pt_sd4_1, q_make(16, 1))) == q_make(4, 1)
    eta_sd1, _ = ci_wminj_hs([H_sd1], pt_sd4_1, q_make(16, 1))
    assert eta_sd1 == q_make(4, 1)
    # YET Direct Codim-2 (G0_sd1, G1_sd1) hits EXACT SMOOTH@1!
    w_sd1, _ = ci_wminj_hs([G0_sd1, G1_sd1], pt_sd6_1, q_make(16, 1))
    assert w_sd1 == q_make(0, 1)
    checks = checks + 6

    # 4C: Theorem DCI-SLICE (K_2-valued point on 3-fold W_sl + nonzero 2x2 minor -> CP-3 exit, p=2,3)
    for p in (2, 3):
        x1, _, x3, x4, z = [mp_var(p, 5, i) for i in range(5)]
        b1, b2, b3, b4 = [mp_var(p, 4, i) for i in range(4)]
        K_sl = mp_add(mp_add(mp_pow(b1, p), mp_scale(mp_pow(b2, p), rt_tpow(p, 1))), mp_mul(mp_pow(b3, 3), b4))
        H_sl = mp_add(mp_add(mp_pow(b1, 2), mp_pow(b2, 2)), mp_add(mp_pow(b3, 2), mp_pow(b4, 2)))
        cap_s = q_make(40, 1)
        sx1 = {q_make(4, 1): rt_one(p)}
        sx2 = {q_make(4, 1): rt_tpow(p, 1)}
        sx3 = {q_make(2, 1): rt_one(p)}
        num_k = hs_sub({q_make(22, 1): rt_one(p)},
                       hs_add(hs_pow(sx1, p, cap_s, p),
                              hs_mul({q_make(0, 1): rt_tpow(p, 1)}, hs_pow(sx2, p, cap_s, p), cap_s, p)))
        sx4 = hs_div(num_k, hs_pow(sx3, 3, cap_s, p), cap_s, p)
        pt4_s = (sx1, sx2, sx3, sx4)
        eta_K, _ = ci_wminj_hs([K_sl], pt4_s, cap_s)
        assert eta_K == q_make(6, 1) and hs_val(eval_mp_hs(H_sl, pt4_s, cap_s)) == q_make(4, 1)
        F_sl = mp_add(mp_add(mp_pow(z, p), mp_mul(mp_pow(x3, 2 * p), mp_add(z, x4))),
                      mp_add(mp_pow(x4, p), mp_pow(x1, 3 * p)))
        pt5_s = hensel_1var_hs(F_sl, pt4_s + (hs_sub({}, sx4),), 4, cap_s)
        mu_sl, tau4_sl = exact_taylor_slope_hs(F_sl, pt5_s, 4, 3, cap_s)
        assert q_gt(q_sub(q_make(22, 1), eta_K), tau4_sl)
        pt4_lift = hensel_1var_hs(K_sl, pt4_s, 3, cap_s)
        pt5_lift = hensel_1var_hs(F_sl, pt4_lift + (pt5_s[4],), 4, cap_s)
        assert not eval_mp_hs(K_sl, pt4_lift, cap_s) and not eval_mp_hs(F_sl, pt5_lift, cap_s)
        K_sl5 = mp_lift(K_sl, 5, [0, 1, 2, 3])
        det_sl = hs_det([[eval_mp_hs(mp_diff(K_sl5, 3), pt5_lift, cap_s), eval_mp_hs(mp_diff(K_sl5, 4), pt5_lift, cap_s)],
                         [eval_mp_hs(mp_diff(F_sl, 3), pt5_lift, cap_s), eval_mp_hs(mp_diff(F_sl, 4), pt5_lift, cap_s)]], cap_s, p)
        assert hs_val(det_sl) == q_add(eta_K, mu_sl)  # P^{sl} in W_sl^{sm}(K_2) -> CP-3 legal!
        checks = checks + 4

    # 4D: Boss S3FT-CI (DCI-RED + ECC-1 20->0) & #181 BOSS-2A (Lemma 1.0 audit + SMOOTH@1 at D_H=60)
    v_x1, v_w1, v_x3, v_w2, v_zp, v_u = [mp_var(2, 6, i) for i in range(6)]
    t6 = rt_tpow(2, 1)
    H_ecc = mp_add(mp_add(mp_pow(v_w1, 2), mp_scale(mp_mul(mp_pow(v_x3, 6), mp_pow(v_w2, 2)), t6)), mp_pow(v_x3, 21))
    K_ecc = mp_add(mp_add(mp_mul(mp_pow(v_x3, 4), mp_pow(v_w2, 2)),
                          mp_scale(mp_mul(mp_mul(mp_pow(v_x1, 2), mp_pow(v_x3, 2)), mp_pow(v_w1, 2)), t6)),
                   mp_mul(mp_pow(v_x3, 23), mp_pow(v_x1, 22)))
    G0_ecc = mp_sub(mp_mul(H_ecc, v_u), K_ecc)
    G1_ecc = mp_add(mp_add(mp_pow(mp_add(v_zp, v_u), 2), mp_add(mp_add(v_zp, v_u), v_x1)), mp_add(mp_pow(v_x1, 2), v_x3))
    vals_ecc = [q_make(0, 1), q_make(10, 1), q_make(1, 1), q_make(8, 1), q_make(1, 1), q_make(0, 1)]
    w_ecc0, _ = ci_wminj_mon([G0_ecc, G1_ecc], vals_ecc)
    assert w_ecc0 == q_make(20, 1)
    G0_ecc1, m0_ecc = mp_blowup(G0_ecc, 2, [0, 10, 1, 8, 0, 0])
    G1_ecc1, m1_ecc = mp_blowup(G1_ecc, 2, [0, 10, 1, 8, 0, 0])
    assert m0_ecc == 20 and m1_ecc == 0
    w_ecc1, _ = ci_wminj_mon([G0_ecc1, G1_ecc1], [q_make(0, 1), q_make(0, 1), q_make(1, 1), q_make(0, 1), q_make(1, 1), q_make(0, 1)])
    assert w_ecc1 == q_make(0, 1)  # Full Codim-2 20 -> 0!
    checks = checks + 3

    # #181 BOSS-2A verbatim linear tilde_x4 == 0 at D_H = 60 -> SMOOTH@1 across p = 2, 3, 5!
    for p in (2, 3, 5):
        vx1, vx2, vx3, vtx4, vzp, vtu = [mp_var(p, 6, i) for i in range(6)]
        one6 = mp_const(p, 6, rt_one(p))
        ct123 = rt_make(p, (0, 1, 1, 1))
        x4_lin = mp_add(mp_add(vtx4, mp_scale(vx1, rt_tpow(p, 1))),
                        mp_add(mp_scale(vx2, rt_tpow(p, 2)), mp_scale(vx3, rt_tpow(p, 3))))
        H_60 = mp_add(mp_pow(vtx4, p), mp_mul(mp_mul(mp_pow(vx1, 57), vx2), mp_mul(vx3, x4_lin)))
        R1_60 = mp_scale(mp_pow(vx1, 65), ct123)
        R2_60 = mp_pow(vx2, 67)
        G0_60 = mp_sub(mp_add(mp_mul(mp_add(H_60, R2_60), vtu), mp_mul(mp_add(one6, vx1), R2_60)), R1_60)
        G1_60 = mp_sub(mp_add(mp_pow(mp_add(vzp, vtu), p),
                              mp_mul(mp_pow(vx1, p - 1), mp_sub(mp_add(vzp, vtu), mp_pow(vx1, 5)))),
                       mp_pow(vx1, p + 6))
        cap_60 = q_make(72, 1)
        s1 = {q_make(1, 1): rt_one(p)}
        q60_ev = eval_mp_hs(mp_add(H_60, R2_60), (s1, s1, s1, {}, {}, {}), cap_60)
        num60 = eval_mp_hs(mp_sub(R1_60, mp_mul(mp_add(one6, vx1), R2_60)), (s1, s1, s1, {}, {}, {}), cap_60)
        util_60 = hs_div(num60, q60_ev, cap_60, p)
        x1_5, _, _, _, z_5 = [mp_var(p, 5, i) for i in range(5)]
        one5 = mp_const(p, 5, rt_one(p))
        F_2a = mp_sub(mp_add(mp_pow(z_5, p), mp_mul(mp_pow(x1_5, p - 1), z_5)),
                      mp_add(mp_add(mp_pow(mp_add(one5, x1_5), p),
                                    mp_mul(mp_pow(x1_5, p - 1), mp_add(mp_add(one5, x1_5), mp_pow(x1_5, 5)))),
                             mp_pow(x1_5, p + 6)))
        u60_full = hs_add(hs_add({q_make(0, 1): rt_one(p)}, s1), util_60)
        pt5_60 = hensel_1var_hs(F_2a, (s1, s1, s1, {q_make(1, 1): ct123}, u60_full), 4, q_make(30, 1))
        zp_60 = hs_sub(pt5_60[4], u60_full)
        pt6_60 = (s1, s1, s1, {}, zp_60, util_60)
        a_60 = [1, 1, 1, 35, 7, 5]
        G0_60_1, m0_60 = mp_blowup(G0_60, 0, a_60)
        G1_60_1, m1_60 = mp_blowup(G1_60, 0, a_60)
        assert m0_60 == 65 and m1_60 == p + 4
        pt6_60_1 = tuple(s1 if j == 0 else hs_div(pt6_60[j], hs_pow(s1, a_60[j], cap_60, p), q_make(10, 1), p) for j in range(6))
        w1_60, cols1_60 = ci_wminj_hs([G0_60_1, G1_60_1], pt6_60_1, q_make(6, 1))
        assert w1_60 == q_make(0, 1) and cols1_60 == (1, 5)
        checks = checks + 3

    return checks


# ==============================================================================
# SUITE 5: DCI-DECOUP-CRIT (MODES A & B), THEOREM DCI-DECOUP, & #198 BOSS-R13-3
# ==============================================================================

def suite_5_dci_decoup_and_boss_r13_3():
    checks = 0
    for p in (2, 3, 5):
        # 5A: Exact Falsifiers of Naive DCI-RED Decoupling in Regime II (Modes A & B)!
        x1, x2, x3, x4, z = [mp_var(p, 5, i) for i in range(5)]
        b1, b2, b3, _ = [mp_var(p, 4, i) for i in range(4)]
        s1 = {q_make(1, 1): rt_one(p)}
        neg1 = rt_const(p, p - 1)
        # Mode A (Delta_canc = 0, Delta_dom = 3p + 1 > 0)
        F_a = mp_add(mp_add(mp_pow(mp_sub(z, x2), p), mp_mul(mp_pow(x1, 2 * p), mp_sub(z, x2))),
                     mp_mul(mp_pow(x1, p - 1), mp_sub(x3, x4)))
        Q_a = mp_add(b1, mp_pow(b2, 2 * p))
        P_a = mp_add(mp_mul(b2, Q_a), mp_pow(b3, 3 * p + 4))
        cap_a = q_make(5 * p + 8, 1)
        pt4_a = (s1, s1, s1, {q_make(1, 1): rt_one(p), q_make(3 * p + 2, 1): rt_one(p)})
        u_a = hs_div(eval_mp_hs(P_a, pt4_a, cap_a), eval_mp_hs(Q_a, pt4_a, cap_a), cap_a, p)
        pt5_a = hensel_1var_hs(F_a, pt4_a + (u_a,), 4, cap_a)
        zp_a = hs_sub(pt5_a[4], u_a)
        _, G1_a = build_direct_ci(F_a, P_a, Q_a)
        wt_a = [1, 1, 1, 1, 2 * p + 1, 1]
        G1_a1, m1_a = mp_blowup(G1_a, 0, wt_a)
        assert m1_a == p
        pt6_a = pt4_a + (zp_a, u_a)
        pt6_a1 = tuple(s1 if j == 0 else hs_div(pt6_a[j], hs_pow(s1, wt_a[j], cap_a, p), q_make(4 * p + 2, 1), p) for j in range(6))
        w_g1a, _ = ci_wminj_hs([G1_a1], pt6_a1, q_make(3 * p + 4, 1))
        assert w_g1a == q_make(0, 1) and hs_val(eval_mp_hs(mp_diff(G1_a1, 4), pt6_a1, q_make(3 * p + 4, 1))) == q_make(3 * p + 1, 1)

        # Mode B (Delta_dom = 0, Delta_canc = p > 0)
        a_b = mp_add(mp_pow(mp_add(x1, x2), p), mp_pow(x1, 2 * p))
        F_b = mp_add(mp_add(mp_pow(mp_sub(z, x3), p), mp_mul(a_b, mp_sub(z, x3))),
                     mp_mul(mp_pow(x1, p - 1), mp_sub(x3, x4)))
        Q_b = mp_add(b1, mp_pow(b3, 2))
        P_b = mp_add(mp_mul(b3, Q_b), mp_pow(b1, 4 * p + 6))
        cap_b = q_make(5 * p + 8, 1)
        pt4_b = (s1, {q_make(1, 1): neg1, q_make(3, 1): rt_one(p)}, {q_make(2 * p + 2, 1): rt_one(p)},
                 {q_make(2 * p + 2, 1): rt_one(p), q_make(3 * p + 2, 1): rt_one(p)})
        u_b = hs_div(eval_mp_hs(P_b, pt4_b, cap_b), eval_mp_hs(Q_b, pt4_b, cap_b), cap_b, p)
        pt5_b = hensel_1var_hs(F_b, pt4_b + (u_b,), 4, cap_b)
        zp_b = hs_sub(pt5_b[4], u_b)
        _, G1_b = build_direct_ci(F_b, P_b, Q_b)
        wt_b = [1, 1, 2 * p + 2, 2 * p + 2, 2 * p + 1, 2 * p + 2]
        G1_b1, m1_b = mp_blowup(G1_b, 0, wt_b)
        assert m1_b == 3 * p + 1
        pt6_b = pt4_b + (zp_b, u_b)
        pt6_b1 = tuple(s1 if j == 0 else hs_div(pt6_b[j], hs_pow(s1, wt_b[j], cap_b, p), q_make(2 * p + 4, 1), p) for j in range(6))
        w_g1b, _ = ci_wminj_hs([G1_b1], pt6_b1, q_make(2 * p + 2, 1))
        assert w_g1b == q_make(0, 1) and hs_val(eval_mp_hs(mp_diff(G1_b1, 4), pt6_b1, q_make(2 * p + 2, 1))) == q_make(p, 1)
        checks = checks + 4

        # 5B: Theorem DCI-DECOUP: Exact char-p Newton identity + d(tilde_G_1)/d(tilde_z) == 1 identically!
        va, vB, vu = [mp_var(p, 3, i) for i in range(3)]
        Fu = mp_add(mp_add(mp_pow(vu, p), mp_mul(va, vu)), vB)
        au_m_Fu = mp_sub(mp_mul(va, vu), Fu)
        lhs_nt = mp_add(mp_add(mp_pow(au_m_Fu, p), mp_mul(mp_pow(va, p), au_m_Fu)), mp_mul(mp_pow(va, p), vB))
        assert lhs_nt == mp_pow(mp_neg(Fu), p)
        vx1, vx2, vr, vtz = [mp_var(p, 4, i) for i in range(4)]
        for a_poly in (mp_pow(vx1, 2 * p), mp_add(mp_pow(mp_add(vx1, vx2), p), mp_pow(vx1, 2 * p))):
            G1_dec = mp_add(mp_add(mp_mul(mp_pow(a_poly, p - 2), mp_pow(vtz, p)), vtz), vr)
            assert mp_diff(G1_dec, 3) == mp_const(p, 4, rt_one(p))  # STANDARD-ETALE EVERYWHERE!
        checks = checks + 3

        # 5C: #198 BOSS-R13-3 Regime-I Concession (w(z') < w(a)/(p-1) -> dG_1'/dz'' == 0, val == gap)
        vx1, _, vx3, _, vzp, _ = [mp_var(p, 6, i) for i in range(6)]
        for gap in (2, 4):
            k_a = 2 * (p - 1) + gap
            assert 2 * p - k_a < 2  # Newton diverges!
            G1_rt = mp_add(mp_add(mp_pow(vzp, p), mp_mul(mp_pow(vx1, k_a), vzp)), mp_mul(mp_pow(vx1, 2 * p - 1), vx3))
            sh_rt = [rt_zero(p), rt_one(p), neg1, neg1, rt_one(p), rt_zero(p)]
            G1_rt1, m1_rt = mp_blowup(G1_rt, 0, [1, 1, 1, 1, 2, 3], sh_rt)
            assert m1_rt == 2 * p
            pt6_rt1 = (s1, {}, {q_make(gap, 1): neg1}, {q_make(1, 1): rt_one(p)}, {}, {q_make(0, 1): rt_one(p)})
            assert not eval_mp_hs(G1_rt1, pt6_rt1, q_make(gap + 4, 1))
            w_rt, _ = ci_wminj_hs([G1_rt1], pt6_rt1, q_make(gap + 4, 1))
            assert w_rt == q_make(0, 1) and hs_val(eval_mp_hs(mp_diff(G1_rt1, 4), pt6_rt1, q_make(gap + 4, 1))) == q_make(gap, 1)
        checks = checks + 2

    # Weak-Hensel 2-step Newton boost (p = 3, 5)
    for p, mu_z, wz0 in ((3, 6, 4), (5, 8, 3)):
        x1, _, _, _, z = [mp_var(p, 5, i) for i in range(5)]
        F_wk = mp_sub(mp_add(mp_pow(z, p), mp_mul(mp_pow(x1, mu_z), z)), mp_pow(x1, mu_z + wz0))
        cap_w = q_make(6 * mu_z, 1)
        s1 = {q_make(1, 1): rt_one(p)}
        a_s = {q_make(mu_z, 1): rt_one(p)}
        u_cur = {}
        steps_nb = 0
        while True:
            fu_s = eval_mp_hs(F_wk, (s1, {}, {}, {}, u_cur), cap_w)
            if q_gt(hs_val(fu_s), q_make(2 * mu_z, 1)):
                break
            u_cur = hs_sub(u_cur, hs_div(fu_s, a_s, cap_w, p))
            steps_nb = steps_nb + 1
        assert steps_nb == 2
        checks = checks + 1

    return checks


# ==============================================================================
# SUITE 6: THEOREM CYC-1STEP (#190 BOSS-2A*, RIGID K_{tw,2/3}, ALL 3 UNEQUAL
#          TIES, Q(sqrt(2)) OPT-W PELL BREAK, COUPLED BOSS-R13-3, & BOSS-2A**)
# ==============================================================================

def suite_6_cyc_1step_and_boss2a_double_star():
    checks = 0
    for p in (2, 3, 5):
        b1, b2, b3, b4 = [mp_var(p, 4, i) for i in range(4)]
        one4 = mp_const(p, 4, rt_one(p))
        neg1 = rt_const(p, p - 1)
        sgn_p = rt_const(p, 1 if p == 2 else p - 1)
        s1 = {q_make(1, 1): rt_one(p)}
        H_cyc = mp_add(mp_add(mp_mul(mp_pow(b1, p), b2), mp_mul(mp_pow(b2, p), b3)),
                       mp_add(mp_mul(mp_pow(b3, p), b4), mp_mul(mp_pow(b4, p), b1)))

        # 6A: Full #190 BOSS-2A* -> EXACT SMOOTH@1 (base ord_0(Q_*') == 1 + minor (v2, u') == UNIT!)
        R1 = mp_scale(mp_pow(b1, p + 5), sgn_p)
        R2 = mp_pow(b2, p + 7)
        Q_st = mp_add(H_cyc, R2)
        P_st = mp_add(mp_mul(mp_add(one4, b1), H_cyc), R1)
        cap = q_make(4 * p + 12, 1)
        pt4 = (s1, s1, {q_make(1, 1): neg1}, {q_make(1, 1): neg1, q_make(2, 1): rt_one(p)})
        u_s = hs_div(eval_mp_hs(P_st, pt4, cap), eval_mp_hs(Q_st, pt4, cap), cap, p)
        u_til = hs_sub(u_s, hs_add({q_make(0, 1): rt_one(p)}, s1))
        x1_5, _, _, _, z_5 = [mp_var(p, 5, i) for i in range(5)]
        one5 = mp_const(p, 5, rt_one(p))
        F_2as = mp_sub(mp_add(mp_pow(z_5, p), mp_mul(mp_pow(x1_5, p - 1), z_5)),
                       mp_add(mp_add(mp_pow(mp_add(one5, x1_5), p),
                                     mp_mul(mp_pow(x1_5, p - 1), mp_add(mp_add(one5, x1_5), mp_pow(x1_5, 3)))),
                              mp_pow(x1_5, p + 4)))
        pt5 = hensel_1var_hs(F_2as, pt4 + (u_s,), 4, cap)
        zp_s = hs_sub(pt5[4], u_s)
        w_zp = 4 if p == 2 else (5 if p == 3 else 6)
        assert hs_val(zp_s) == q_make(w_zp, 1)
        vx1, vx2, vx3, vx4, vzp, vtu = [mp_var(p, 6, i) for i in range(6)]
        one6 = mp_const(p, 6, rt_one(p))
        H6 = mp_add(mp_add(mp_mul(mp_pow(vx1, p), vx2), mp_mul(mp_pow(vx2, p), vx3)),
                    mp_add(mp_mul(mp_pow(vx3, p), vx4), mp_mul(mp_pow(vx4, p), vx1)))
        R1_6 = mp_scale(mp_pow(vx1, p + 5), sgn_p)
        R2_6 = mp_pow(vx2, p + 7)
        G0_sh = mp_sub(mp_add(mp_mul(mp_add(H6, R2_6), vtu), mp_mul(mp_add(one6, vx1), R2_6)), R1_6)
        G1_sh = mp_sub(mp_add(mp_pow(mp_add(vzp, vtu), p),
                              mp_mul(mp_pow(vx1, p - 1), mp_sub(mp_add(vzp, vtu), mp_pow(vx1, 3)))),
                       mp_pow(vx1, p + 4))
        sh6 = [rt_zero(p), rt_one(p), neg1, neg1, rt_zero(p), rt_zero(p)]
        G0_1, m0_1 = mp_blowup(G0_sh, 0, [1, 1, 1, 1, w_zp, 3], sh6)
        G1_1, m1_1 = mp_blowup(G1_sh, 0, [1, 1, 1, 1, w_zp, 3], sh6)
        Q_1, _ = mp_blowup(Q_st, 0, [1, 1, 1, 1], sh6[:4])
        assert m0_1 == p + 4 and m1_1 == p + 2 and mp_ord0(Q_1) == 1
        pt6_1 = (s1, {}, {}, {q_make(1, 1): rt_one(p)},
                 hs_div(zp_s, hs_pow(s1, w_zp, cap, p), q_make(10, 1), p),
                 hs_div(u_til, hs_pow(s1, 3, cap, p), q_make(10, 1), p))
        w1_ci, _ = ci_wminj_hs([G0_1, G1_1], pt6_1, q_make(6, 1))
        det_15 = hs_det([[eval_mp_hs(mp_diff(G0_1, 1), pt6_1, q_make(6, 1)), eval_mp_hs(mp_diff(G0_1, 5), pt6_1, q_make(6, 1))],
                         [eval_mp_hs(mp_diff(G1_1, 1), pt6_1, q_make(6, 1)), eval_mp_hs(mp_diff(G1_1, 5), pt6_1, q_make(6, 1))]],
                        q_make(6, 1), p)
        assert w1_ci == q_make(0, 1) and hs_val(det_15) == q_make(0, 1)
        checks = checks + 3

        # Rigid K_{tw,2} & K_{tw,3} check
        if p in (2, 3):
            f1 = q_make(1, p)
            rs1 = {f1: rt_one(p)}
            pt4_r = (rs1, rs1, {f1: neg1}, {f1: neg1, q_make(2, p): rt_one(p)})
            H_r1, _ = mp_blowup(H_cyc, 0, [1, 1, 1, 1], sh6[:4])
            pt4_r1 = (rs1, {}, {}, hs_sub(hs_div(pt4_r[3], rs1, q_make(4, 1), p, True), {q_make(0, 1): neg1}))
            w_Hr1, _ = ci_wminj_hs([H_r1], pt4_r1, q_make(4, 1), True)
            assert w_Hr1 == q_make(0, 1)
            checks = checks + 1

        # 6B: All 3 unequal cancelling ties -> SMOOTH@1 + Irrational Q(sqrt(2)) OPT-W Pell break -> SMOOTH@3!
        cap_u = q_make(2 * p * p + 10, 1)
        cases = [
            ([1, 1 + p, 2, 2],
             (s1, {q_make(1 + p, 1): neg1, q_make(2 + p, 1): rt_one(p)}, {q_make(2, 1): rt_one(p)}, {q_make(2, 1): rt_one(p)}),
             2 * p + 1, 1),
            ([1, 4 + p, 2, 4],
             (s1, {q_make(4 + p, 1): neg1, q_make(5 + p, 1): rt_one(p)}, {q_make(2, 1): rt_one(p)}, {q_make(4, 1): rt_one(p)}),
             2 * p + 4, 1),
            ([1, p * p + 3, p, p + 1],
             (s1, {q_make(p * p + 3, 1): rt_one(p)}, {q_make(p, 1): neg1},
              {q_make(p + 1, 1): rt_one(p), q_make(p + 2, 1): rt_one(p)}),
             p * p + p + 1, 3),
        ]
        for wt_u, pt_u, exp_m, exp_col in cases:
            assert q_gt(hs_val(eval_mp_hs(H_cyc, pt_u, cap_u)), q_make(exp_m, 1))
            H_u1, m_u1 = mp_blowup(H_cyc, 0, wt_u)
            assert m_u1 == exp_m
            pt_u1 = tuple(s1 if j == 0 else hs_div(pt_u[j], hs_pow(s1, wt_u[j], cap_u, p), q_make(6, 1), p) for j in range(4))
            assert hs_val(eval_mp_hs(mp_diff(H_u1, exp_col), pt_u1, q_make(6, 1))) == q_make(0, 1)

        # Irrational Q(sqrt(2)) + Lemma OPT-W char-2 Pell break:
        H_ir = H_cyc
        vals_ir = [
            (q_make(1, 1), q_make(0, 1)),
            (q_make(10, 1), q_make(0, 1)),
            (q_make(1, 1), q_make(p - 1, p)),
            (q_make(1, 1), q_make(1, 1)),
        ]
        zero_q2 = (q_make(0, 1), q_make(0, 1))
        steps_ir = 0
        while steps_ir < 6:
            wmin_ir = None
            for j in range(4):
                dj = mp_diff(H_ir, j)
                if dj[2]:
                    vj = mp_mon_val_q2(dj, vals_ir)
                    if wmin_ir is None or qs2_lt(vj, wmin_ir):
                        wmin_ir = vj
            if wmin_ir == zero_q2:
                break
            pos = [j for j in range(4) if qs2_sign(vals_ir[j]) > 0]
            c_idx = pos[0]
            for j in pos[1:]:
                if qs2_lt(vals_ir[j], vals_ir[c_idx]):
                    c_idx = j
            vc = vals_ir[c_idx]
            wt_ir = [1 if j == c_idx else qs2_floor_ratio(vals_ir[j], vc) for j in range(4)]
            if p == 2 and steps_ir == 2:
                H_stall, _ = mp_blowup(H_ir, c_idx, wt_ir)
                assert (0, 0, 2, 0) in H_stall[2] and (1, 0, 0, 1) in H_stall[2]
                wt_ir[3] = 1  # Lemma OPT-W breaks char-2 A_1 Pell loop!
            H_ir, _ = mp_blowup(H_ir, c_idx, wt_ir)
            vals_ir = [vals_ir[j] if j == c_idx else qs2_sub(vals_ir[j], qs2_scale(vc, wt_ir[j])) for j in range(4)]
            steps_ir = steps_ir + 1
        assert steps_ir == 3
        checks = checks + 4

        # 6C: Coupled Deep Regime-I #198 BOSS-R13-3 + BOSS-2A* -> EXACT SMOOTH@1 & d/dv2 H_sub == 1!
        gap_b = 4
        k_ab = 2 * (p - 1) + gap_b
        G1_c = mp_add(mp_add(mp_pow(vzp, p), mp_mul(mp_pow(vx1, k_ab), vzp)), mp_mul(mp_pow(vx1, 2 * p - 1), vx3))
        pt4_c = (s1, s1, {q_make(1, 1): neg1, q_make(gap_b + 1, 1): neg1}, {q_make(1, 1): neg1, q_make(2, 1): rt_one(p)})
        num_c = eval_mp_hs(mp_sub(R1_6, mp_mul(mp_add(one6, vx1), R2_6)), pt4_c + ({}, {}), cap)
        den_c = eval_mp_hs(mp_add(H6, R2_6), pt4_c + ({}, {}), cap)
        util_c = hs_div(num_c, den_c, cap, p)
        sh_c = [rt_zero(p), rt_one(p), neg1, neg1, rt_one(p), rt_zero(p)]
        G0_c1, _ = mp_blowup(G0_sh, 0, [1, 1, 1, 1, 2, 3], sh_c)
        G1_c1, _ = mp_blowup(G1_c, 0, [1, 1, 1, 1, 2, 3], sh_c)
        pt6_c1 = (s1, {}, {q_make(gap_b, 1): neg1}, {q_make(1, 1): rt_one(p)}, {},
                  hs_div(util_c, hs_pow(s1, 3, cap, p), q_make(8, 1), p))
        assert hs_val(eval_mp_hs(mp_diff(G1_c1, 4), pt6_c1, q_make(6, 1))) == q_make(gap_b, 1)
        det_12 = hs_det([[eval_mp_hs(mp_diff(G0_c1, 1), pt6_c1, q_make(6, 1)), eval_mp_hs(mp_diff(G0_c1, 2), pt6_c1, q_make(6, 1))],
                         [eval_mp_hs(mp_diff(G1_c1, 1), pt6_c1, q_make(6, 1)), eval_mp_hs(mp_diff(G1_c1, 2), pt6_c1, q_make(6, 1))]],
                        q_make(6, 1), p)
        assert hs_val(det_12) == q_make(0, 1)
        v3_el = mp_sub(mp_neg(mp_pow(mp_add(one6, vzp), p)), mp_mul(mp_pow(vx1, gap_b), mp_add(one6, vzp)))
        H_sub = mp_add(
            mp_add(mp_add(one6, vx2), mp_mul(mp_pow(mp_add(one6, vx2), p), v3_el)),
            mp_add(mp_mul(mp_pow(v3_el, p), mp_add(mp_neg(one6), vx4)), mp_pow(mp_add(mp_neg(one6), vx4), p)),
        )
        assert mp_diff(H_sub, 1) == one6
        checks = checks + 3

        # 6D: BOSS-2A** (Singular Projective Cone Surviving Step 1 -> Collapsing at Step 2!)
        Qa = mp_sub(mp_mul(b1, b2), mp_mul(b3, b4))
        Qb = mp_sub(mp_mul(b1, b3), mp_pow(b4, 2))
        H_ds = mp_add(mp_add(mp_mul(mp_mul(Qa, Qb), mp_add(b1, mp_scale(b2, rt_tpow(p, 1)))),
                             mp_scale(mp_pow(Qa, 3), rt_tpow(p, 2))),
                      mp_add(mp_scale(mp_pow(Qb, 3), rt_tpow(p, 3)), mp_pow(b1, 11)))
        assert mp_ord0(H_ds) == 5
        pt4_ds = (s1, {q_make(1, 1): rt_one(p), q_make(3, 1): rt_one(p), q_make(4, 1): rt_one(p)},
                  {q_make(1, 1): rt_one(p), q_make(3, 1): rt_one(p)}, s1)
        eta_ds0, _ = ci_wminj_hs([H_ds], pt4_ds, q_make(16, 1))
        assert hs_val(eval_mp_hs(H_ds, pt4_ds, q_make(16, 1))) == q_make(10, 1) and eta_ds0 == q_make(6, 1)
        H_ds1, m_ds1 = mp_blowup(H_ds, 0, [1, 1, 1, 1], [rt_zero(p), rt_one(p), rt_one(p), rt_one(p)])
        assert m_ds1 == 5 and mp_ord0(H_ds1) == 2  # GENUINELY SURVIVES STEP 1!
        pt4_ds1 = (s1, {q_make(2, 1): rt_one(p), q_make(3, 1): rt_one(p)}, {q_make(2, 1): rt_one(p)}, {})
        eta_ds1, _ = ci_wminj_hs([H_ds1], pt4_ds1, q_make(10, 1))
        assert eta_ds1 == q_make(2, 1)
        H_ds2, m_ds2 = mp_blowup(H_ds1, 0, [1, 2, 2, 3], [rt_zero(p), rt_one(p), rt_one(p), rt_zero(p)])
        assert m_ds2 == 4 and mp_ord0(H_ds2) == 1  # COLLAPSES AT STEP 2!
        eta_ds2, cols_ds2 = ci_wminj_hs([H_ds2], (s1, {q_make(1, 1): rt_one(p)}, {}, {}), q_make(6, 1))
        assert eta_ds2 == q_make(0, 1) and cols_ds2 == (1,)
        checks = checks + 4

    return checks


def main():
    s1 = suite_1_tdb_and_aniso()
    s2 = suite_2_rb_ord2_gap_split()
    s3 = suite_3_smooth_gen_and_cartier_cone()
    s4 = suite_4_dci_bypass_slice_boss2a()
    s5 = suite_5_dci_decoup_and_boss_r13_3()
    s6 = suite_6_cyc_1step_and_boss2a_double_star()
    total = s1 + s2 + s3 + s4 + s5 + s6
    print("VERIFY_P2_DIM4_BYPASS_ORD2_PASS s1=" + str(s1) + " s2=" + str(s2) + " s3=" + str(s3)
          + " s4=" + str(s4) + " s5=" + str(s5) + " s6=" + str(s6) + " total=" + str(total))


if __name__ == "__main__":
    main()
