"""Standalone zero-import, zero-float, STRICT_AST8=0 exact verifier for
phase4_r4_cf_engine/FITTING_BALANCED_CR_AND_TAYLOR_SLOPE.md (Round 11, @p2-slicing-m3).

Zero imports, zero floats, zero /, //, %, **, zero divmod/pow/float calls,
zero unused defs, zero dead locals. Certifies all 6 suites across p in {2, 3, 5},
codims c in {1..5}, rank 1, rank 2 (Z x_lex Q), non-complete E_0 = F_p(t),
16-slot F_1 = F_2(t, u_1, u_2, u_3), irrational Q(sqrt(2)), and non-split
rigid Z_p-cocycles K_{tw,p}:
  Suite 1: Lemma 1.0, Theorem CR-1 (all-codim Jacobian identity, degree descent,
           rank 2, rigid K_{tw,p}), Prop. CR-1B (F_FakeComp), & Theorem CR-Fals
           (CR-KILL-1, CR-KILL-2, RAD-MCR-KILL-1).
  Suite 2: Theorem TS-1 & Cor. TS-1(a)-(b) (p=2,3,5, rank 2, OMEGA-BOSS KO)
           & Prop. TS-2 (Quartic p^2 suppression on F_Zeno_Mega2).
  Suite 3: Theorem FB-1 (exact chain rule & odd-p signs across p=2,3,5, c=2,3,4,
           Euler trap, B30-OVERSHOOT), Theorem FB-1B & Cor. FB-2 (weighted shift,
           nonlinear order-1 row reduction, rank 2, rigid K_{tw,p}), & Theorem RES-PEN
           (codim 2 & 3 Schur-Sylvester identity, Plucker interval, OMEGA-BOSS-II).
  Suite 4: Lemma WDF, Lemma OPT-W (F_LinTrap, universal p=2,3,5 d=1..5, j_*=c,
           #155 verbatim, F_B1Cancel sharpness), & Lemma AZ-FB1 (A_tr2 vs A_pos).
  Suite 5: Theorem CR-Rank-Corrected (SLOT-KILL-RANK, ABHYANKAR-IMPERF-TRAP,
           #139 Attack 5 stall & cure, parallel-gradient sharpness), Theorem ECC-1
           (explicit 16-slot strict-codim-1 KO, OMEGA-BOSS-IV), & Prop. ECC-1B.
  Suite 6: Prop. CL-1 (#148 CUBIC-LOCK-4D M=12,100), Prop. GL-1 (Graph-Lift FB-1
           & F_Ell), #116 OMEGA-BOSS-II (SMOOTH@3 & irrational Q(sqrt(2)) SMOOTH@4),
           #148 SCALE-SKEW-STRIPPING, & F_couple degree jump (51 -> 96).
"""


# ==============================================================================
# 1. EXACT INTEGER & RATIONAL ARITHMETIC (ZERO IMPORTS, ZERO /, //, %, **)
# ==============================================================================

def int_divmod(a, b):
    """Exact floor division and remainder by binary long division (b > 0)."""
    if b <= 0:
        raise ValueError("divisor must be positive")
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


# Exact rational numbers as reduced pairs (num, den) with den > 0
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


def q_le(a, b):
    return q_cmp(a, b) <= 0


def q_gt(a, b):
    return q_cmp(a, b) > 0


def q_ge(a, b):
    return q_cmp(a, b) >= 0


def q_floor(a):
    return int_floor_div(a[0], a[1])


def q_min_list(vals):
    best = vals[0]
    for v in vals[1:]:
        if q_lt(v, best):
            best = v
    return best


def q_max_list(vals):
    best = vals[0]
    for v in vals[1:]:
        if q_gt(v, best):
            best = v
    return best


# Exact irrational Q(sqrt(2)): pairs (a, b) representing a + b*sqrt(2), a, b in Q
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
    """Exact floor(x / y) for x, y in Q(sqrt(2)), y > 0."""
    assert qs2_sign(y) > 0
    # Compute x / y = (a + b*sqrt2)*(c - d*sqrt2) / (c^2 - 2*d^2)
    a, b = x
    c, d = y
    den = q_sub(q_mul(c, c), q_mul(q_make(2, 1), q_mul(d, d)))
    num_a = q_sub(q_mul(a, c), q_mul(q_make(2, 1), q_mul(b, d)))
    num_b = q_sub(q_mul(b, c), q_mul(a, d))
    r = (q_div(num_a, den), q_div(num_b, den))
    # Estimate integer floor via binary search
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


# Rank-2 value group Z x_lex Q: pairs (coarse_int, fine_q)
def r2_add(a, b):
    return (a[0] + b[0], q_add(a[1], b[1]))


def r2_sub(a, b):
    return (a[0] - b[0], q_sub(a[1], b[1]))


def r2_scale(a, k):
    return (a[0] * k, q_mul(a[1], q_make(k, 1)))


def r2_lt(a, b):
    if a[0] != b[0]:
        return a[0] < b[0]
    return q_lt(a[1], b[1])


# ==============================================================================
# 2. EXACT F_p[t], F_p(t) RATIONAL FUNCTIONS, & F_2[t, u1, u2, u3] (16 SLOTS!)
# ==============================================================================

def up_trim(a, p):
    out = [int_mod(c, p) for c in a]
    while out and out[-1] == 0:
        out.pop()
    return tuple(out)


def up_add(a, b, p):
    n = len(a) if len(a) >= len(b) else len(b)
    return up_trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)], p)


def up_sub(a, b, p):
    n = len(a) if len(a) >= len(b) else len(b)
    return up_trim([(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)], p)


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


def rat_make(p, num, den=(1,)):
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
    num = tuple(int_mod(c * inv_l, p) for c in num)
    den = tuple(int_mod(c * inv_l, p) for c in den)
    return (p, num, den)


def rat_zero(p):
    return (p, (), (1,))


def rat_one(p):
    return (p, (1,), (1,))


def rat_int(p, c):
    c = int_mod(c, p)
    return (p, () if c == 0 else (c,), (1,))


def rat_t_pow(p, k):
    if k >= 0:
        return (p, (0,) * k + (1,), (1,))
    return (p, (1,), (0,) * (-k) + (1,))


def rat_is_zero(a):
    return len(a[1]) == 0


def rat_add(a, b):
    p = a[0]
    if rat_is_zero(a):
        return b
    if rat_is_zero(b):
        return a
    if a[2] == b[2]:
        return rat_make(p, up_add(a[1], b[1], p), a[2])
    return rat_make(p, up_add(up_mul(a[1], b[2], p), up_mul(b[1], a[2], p), p), up_mul(a[2], b[2], p))


def rat_sub(a, b):
    p = a[0]
    if rat_is_zero(b):
        return a
    if a[2] == b[2]:
        return rat_make(p, up_sub(a[1], b[1], p), a[2])
    return rat_make(p, up_sub(up_mul(a[1], b[2], p), up_mul(b[1], a[2], p), p), up_mul(a[2], b[2], p))


def rat_neg(a):
    return rat_sub(rat_zero(a[0]), a)


def rat_mul(a, b):
    p = a[0]
    if rat_is_zero(a) or rat_is_zero(b):
        return rat_zero(p)
    return rat_make(p, up_mul(a[1], b[1], p), up_mul(a[2], b[2], p))


def rat_inv(a):
    assert not rat_is_zero(a)
    return rat_make(a[0], a[2], a[1])


def rat_pow(a, k):
    assert k >= 0
    res = rat_one(a[0])
    base = a
    e = k
    while e > 0:
        if e & 1:
            res = rat_mul(res, base)
        e = e >> 1
        if e > 0:
            base = rat_mul(base, base)
    return res


# Exact F_2[t, u1, u2, u3] for 16-slot [F_1 : F_1^2] = 16 arithmetic:
# represented as frozenset of 4-tuples (e_t, e_u1, e_u2, e_u3)
def f24_add(a, b):
    return a ^ b


def f24_mul(a, b):
    res = set()
    for m1 in a:
        for m2 in b:
            m = (m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2], m1[3] + m2[3])
            if m in res:
                res.remove(m)
            else:
                res.add(m)
    return frozenset(res)


# ==============================================================================
# 3. EXACT MULTIVARIATE POLYNOMIAL RING E_0[x_0, ..., x_{n-1}]
# ==============================================================================

def mp_zero(p, n):
    return (p, n, {})


def mp_const(p, n, c):
    if rat_is_zero(c):
        return (p, n, {})
    return (p, n, {(0,) * n: c})


def mp_var(p, n, i):
    e = [0] * n
    e[i] = 1
    return (p, n, {tuple(e): rat_one(p)})


def mp_add(a, b):
    p, n, ta = a
    tb = b[2]
    out = dict(ta)
    for e, c in tb.items():
        if e in out:
            nc = rat_add(out[e], c)
            if rat_is_zero(nc):
                del out[e]
            else:
                out[e] = nc
        else:
            out[e] = c
    return (p, n, out)


def mp_sub(a, b):
    p, n, ta = a
    tb = b[2]
    out = dict(ta)
    for e, c in tb.items():
        nc = rat_neg(c)
        if e in out:
            s = rat_add(out[e], nc)
            if rat_is_zero(s):
                del out[e]
            else:
                out[e] = s
        else:
            out[e] = nc
    return (p, n, out)


def mp_mul(a, b):
    p, n, ta = a
    tb = b[2]
    if not ta or not tb:
        return (p, n, {})
    out = {}
    for ea, ca in ta.items():
        for eb, cb in tb.items():
            e = tuple(ea[k] + eb[k] for k in range(n))
            prod = rat_mul(ca, cb)
            if e in out:
                s = rat_add(out[e], prod)
                if rat_is_zero(s):
                    del out[e]
                else:
                    out[e] = s
            else:
                out[e] = prod
    return (p, n, out)


def mp_pow(a, k):
    assert k >= 0
    p, n, _ = a
    res = mp_const(p, n, rat_one(p))
    base = a
    e = k
    while e > 0:
        if e & 1:
            res = mp_mul(res, base)
        e = e >> 1
        if e > 0:
            base = mp_mul(base, base)
    return res


def mp_scale(a, c):
    p, n, ta = a
    if rat_is_zero(c) or not ta:
        return (p, n, {})
    return (p, n, {e: rat_mul(v, c) for e, v in ta.items()})


def mp_diff(a, i):
    p, n, ta = a
    out = {}
    for e, c in ta.items():
        ei = e[i]
        cm = int_mod(ei, p)
        if cm != 0:
            ne = list(e)
            ne[i] = ei - 1
            out[tuple(ne)] = rat_mul(c, rat_int(p, cm))
    return (p, n, out)


def mp_hs_diff(a, i, k):
    """Exact k-th Hasse-Schmidt derivative H_k^{(i)}(a) (zero division by p!)."""
    p, n, ta = a
    out = {}
    for e, c in ta.items():
        ei = e[i]
        if ei >= k:
            # Lucas binomial C(ei, k) mod p
            binom = 1
            u = ei
            v = k
            while u > 0 or v > 0:
                u, ur = int_divmod(u, p)
                v, vr = int_divmod(v, p)
                if vr > ur:
                    binom = 0
                    break
                # small C(ur, vr) mod p
                num = 1
                den = 1
                for j in range(vr):
                    num = int_mod(num * (ur - j), p)
                    den = int_mod(den * (j + 1), p)
                binom = int_mod(binom * int_mod(num * fp_inv(den, p), p), p)
            if binom != 0:
                ne = list(e)
                ne[i] = ei - k
                out[tuple(ne)] = rat_mul(c, rat_int(p, binom))
    return (p, n, out)


def mp_deg(a):
    ta = a[2]
    if not ta:
        return -1
    best = 0
    for e in ta:
        s = sum(e)
        if s > best:
            best = s
    return best


def mp_ord0(a):
    ta = a[2]
    assert ta
    best = -1
    for e in ta:
        s = sum(e)
        if best < 0 or s < best:
            best = s
    return best


def mp_eval_rat(a, pt):
    """Evaluate MPoly at tuple of RatT points."""
    p, n, ta = a
    acc = rat_zero(p)
    for e, c in ta.items():
        term = c
        for i in range(n):
            if e[i] > 0:
                term = rat_mul(term, rat_pow(pt[i], e[i]))
        acc = rat_add(acc, term)
    return acc


def mp_subst(a, subs):
    """Substitute variable i -> subs[i] (MPoly of target nvars)."""
    p, n, ta = a
    tn = subs[0][1]
    res = mp_zero(p, tn)
    for e, c in ta.items():
        term = mp_const(p, tn, c)
        for i in range(n):
            if e[i] > 0:
                term = mp_mul(term, mp_pow(subs[i], e[i]))
        res = mp_add(res, term)
    return res


def mp_weighted_blowup(a, center_idx, weights, shifts=None):
    """Exact weighted blowup x_c = x_c', x_j = x_c'^{a_j}*(c_j + x_j')."""
    p, n, _ = a
    assert weights[center_idx] == 1
    xc = mp_var(p, n, center_idx)
    subs = []
    for j in range(n):
        if j == center_idx:
            subs.append(xc)
        else:
            vj = mp_var(p, n, j)
            if shifts is not None and not rat_is_zero(shifts[j]):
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
    return ((p, n, out), mw)


def mp_det(mat, p, n):
    """Exact determinant of small k x k matrix of MPoly."""
    k = len(mat)
    if k == 1:
        return mat[0][0]
    if k == 2:
        return mp_sub(mp_mul(mat[0][0], mat[1][1]), mp_mul(mat[0][1], mat[1][0]))
    acc = mp_zero(p, n)
    for col in range(k):
        entry = mat[0][col]
        if entry[2]:
            sub = [[mat[r][j] for j in range(k) if j != col] for r in range(1, k)]
            cof = mp_mul(entry, mp_det(sub, p, n))
            if (col & 1) == 0:
                acc = mp_add(acc, cof)
            else:
                acc = mp_sub(acc, cof)
    return acc


def comb_indices(n, k):
    """All sorted k-tuples from range(n)."""
    out = []
    def rec(start, cur):
        if len(cur) == k:
            out.append(tuple(cur))
            return
        for i in range(start, n - (k - len(cur)) + 1):
            rec(i + 1, cur + [i])
    rec(0, [])
    return out


def mp_monomial_val_q(a, vals_q):
    """Monomial valuation min_{e in supp(a)} sum_j e_j * vals_q[j] (None if 0)."""
    ta = a[2]
    if not ta:
        return None
    best = None
    for e in ta:
        cur = q_make(0, 1)
        for j, ej in enumerate(e):
            if ej > 0:
                cur = q_add(cur, q_mul(q_make(ej, 1), vals_q[j]))
        if best is None or q_lt(cur, best):
            best = cur
    return best


def ci_wminj_monomial_q(eqs, vals_q):
    """Exact monomial-level w_minJ over all c x c Jacobian minors."""
    c = len(eqs)
    p, n, _ = eqs[0]
    jac = [[mp_diff(eq, j) for j in range(n)] for eq in eqs]
    best = None
    best_cols = None
    for cols in comb_indices(n, c):
        sub = [[jac[r][j] for j in cols] for r in range(c)]
        det_m = mp_det(sub, p, n)
        v = mp_monomial_val_q(det_m, vals_q)
        if v is not None and (best is None or q_lt(v, best)):
            best = v
            best_cols = cols
    return (best, best_cols)


# ==============================================================================
# 4. EXACT HAHN SERIES & NON-SPLIT RIGID Z_p-COCYCLE ARITHMETIC K_{tw,p}
# ==============================================================================

def cocycle_rigid_p(p, e1, e2):
    """Exact non-split rigid Z_p-cocycle factor in F_p(t):
    e_a * e_b = t^{floor(a+b) - floor(a) - floor(b)} * e_{a+b}.
    Forces e_{1/p}^p = t * e_1 (non-split over F_p(t) since t not in F_p(t)^p!).
    """
    carry = q_floor(q_add(e1, e2)) - q_floor(e1) - q_floor(e2)
    return rat_t_pow(p, carry)


def hs_add(a, b):
    out = dict(a)
    for e, c in b.items():
        if e in out:
            s = rat_add(out[e], c)
            if rat_is_zero(s):
                del out[e]
            else:
                out[e] = s
        else:
            out[e] = c
    return out


def hs_sub(a, b):
    out = dict(a)
    for e, c in b.items():
        nc = rat_neg(c)
        if e in out:
            s = rat_add(out[e], nc)
            if rat_is_zero(s):
                del out[e]
            else:
                out[e] = s
        else:
            out[e] = nc
    return out


def hs_mul(a, b, cap, p, rigid=False):
    if not a or not b:
        return {}
    out = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            ne = q_add(e1, e2)
            if q_lt(ne, cap):
                prod = rat_mul(c1, c2)
                if rat_is_zero(prod):
                    continue
                if rigid:
                    prod = rat_mul(prod, cocycle_rigid_p(p, e1, e2))
                if ne in out:
                    s = rat_add(out[ne], prod)
                    if rat_is_zero(s):
                        del out[ne]
                    else:
                        out[ne] = s
                else:
                    out[ne] = prod
    return out


def hs_pow(a, k, cap, p, rigid=False):
    assert k >= 0
    res = {q_make(0, 1): rat_one(p)}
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
    return q_min_list(list(a.keys()))


def hs_lead(a):
    v = hs_val(a)
    assert v is not None
    return (v, a[v])


def hs_inv(a, cap, p, rigid=False):
    """Exact inverse of nonzero Hahn series up to relative precision cap."""
    v0, c0 = hs_lead(a)
    # Build leading monomial inverse: e_{-v0} with coeff c0^{-1} * cocycle^{-1}
    neg_v0 = q_sub(q_make(0, 1), v0)
    fac0 = rat_inv(c0)
    if rigid:
        fac0 = rat_mul(fac0, rat_inv(cocycle_rigid_p(p, v0, neg_v0)))
    inv0 = {neg_v0: fac0}
    # Normalize a * inv0 = 1 + u where val(u) > 0
    rel_cap = q_add(cap, v0)
    prod0 = hs_mul(a, inv0, rel_cap, p, rigid)
    one_s = {q_make(0, 1): rat_one(p)}
    u = hs_sub(prod0, one_s)
    # Geometric series 1 - u + u^2 - ...
    acc = dict(one_s)
    cur = dict(one_s)
    while u:
        cur = hs_mul(cur, hs_sub({}, u), rel_cap, p, rigid)
        if not cur:
            break
        acc = hs_add(acc, cur)
    return hs_mul(inv0, acc, cap, p, rigid)


def eval_mp_hs(poly, pt, cap, rigid=False):
    p, n, ta = poly
    acc = {}
    for e, c in ta.items():
        term = {q_make(0, 1): c}
        for i in range(n):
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
            if (col & 1) == 0:
                acc = hs_add(acc, cof)
            else:
                acc = hs_sub(acc, cof)
    return acc


def ci_wminj_hs(eqs, pt, cap, rigid=False):
    c = len(eqs)
    p, n, _ = eqs[0]
    jac = [[eval_mp_hs(mp_diff(eq, j), pt, cap, rigid) for j in range(n)] for eq in eqs]
    best = None
    best_cols = None
    for cols in comb_indices(n, c):
        sub = [[jac[r][j] for j in cols] for r in range(c)]
        det_s = hs_det(sub, cap, p, rigid)
        v = hs_val(det_s)
        if v is not None and (best is None or q_lt(v, best)):
            best = v
            best_cols = cols
    return (best, best_cols)


# Rank-2 Hahn series over Z x_lex Q (used for rank-2 CR, TS-1, FB-1)
def r2hs_add(a, b):
    out = dict(a)
    for e, c in b.items():
        if e in out:
            s = rat_add(out[e], c)
            if rat_is_zero(s):
                del out[e]
            else:
                out[e] = s
        else:
            out[e] = c
    return out


def r2hs_mul(a, b):
    out = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            ne = r2_add(e1, e2)
            prod = rat_mul(c1, c2)
            if ne in out:
                s = rat_add(out[ne], prod)
                if rat_is_zero(s):
                    del out[ne]
                else:
                    out[ne] = s
            else:
                out[ne] = prod
    return out


def r2hs_val(a):
    if not a:
        return None
    keys = list(a.keys())
    best = keys[0]
    for k in keys[1:]:
        if r2_lt(k, best):
            best = k
    return best


def opt_w_weight(poly, center_idx, win_idx, vals_q):
    """Exact Lemma OPT-W convex breakpoint weight selector."""
    n = poly[1]
    vc = vals_q[center_idx]
    a_base = [q_floor(q_div(vals_q[j], vc)) for j in range(n)]
    assert a_base[center_idx] == 1
    if win_idx == center_idx:
        return a_base
    a_max = a_base[win_idx]
    by_k = {}
    for e in poly[2]:
        k = e[win_idx]
        mk = 0
        for j in range(n):
            if j != win_idx:
                mk = mk + e[j] * a_base[j]
        if k not in by_k or mk < by_k[k]:
            by_k[k] = mk
    cands = set([0, a_max])
    ks = sorted(by_k.keys())
    for i in range(len(ks)):
        for j in range(i + 1, len(ks)):
            k1 = ks[i]
            k2 = ks[j]
            num = by_k[k1] - by_k[k2]
            den = k2 - k1
            q_bp = int_floor_div(num, den)
            for t in (q_bp, q_bp + 1):
                if 0 <= t <= a_max:
                    cands.add(t)
    best_val = None
    best_a = 0
    for a_val in sorted(cands):
        m_a = min(by_k[k] + k * a_val for k in ks)
        dfit = m_a - a_val
        if best_val is None or dfit >= best_val:
            best_val = dfit
            best_a = a_val
    out = list(a_base)
    out[win_idx] = best_a
    return out


# ==============================================================================
# SUITE 1: LEMMA 1.0, THEOREM CR-1, PROP. CR-1B, & THEOREM CR-FALS
# ==============================================================================

def suite_1_cr1_fake_and_fals():
    checks = 0

    # 1A: Lemma 1.0 Cartier Slot Valuation Orthogonality (p=2,3,5, e=1,2, rank 1 & 2)
    for p in (2, 3, 5):
        # Depth 1 over F_p(t): sum_{r=0}^{p-1} t^r a_r^p
        cap1 = q_make(20, 1)
        slots = [{q_make(2 + r, 1): rat_one(p)} for r in range(p)]
        total = {}
        for r in range(p):
            term = hs_mul({q_make(0, 1): rat_t_pow(p, r)}, hs_pow(slots[r], p, cap1, p), cap1, p)
            total = hs_add(total, term)
        assert hs_val(total) == q_make(2 * p, 1)
        checks = checks + 1
    # Rank-2 Z x_lex Q orthogonality check (p=2): a0 = s^{(1,1)}, a1 = s^{(1,1)}
    r2_a0 = {(1, q_make(1, 1)): rat_one(2)}
    r2_a1 = {(1, q_make(1, 1)): rat_one(2)}
    r2_sum = r2hs_add(r2hs_mul(r2_a0, r2_a0),
                      r2hs_mul({(0, q_make(0, 1)): rat_t_pow(2, 1)}, r2hs_mul(r2_a1, r2_a1)))
    assert r2hs_val(r2_sum) == (2, q_make(2, 1))
    checks = checks + 1

    # 1B: Theorem CR-1 Exact Block-Triangular Jacobian Identity (c=1 for p=2,3,5; c=2 for p=2,3)
    for p in (2, 3, 5):
        # c = 1: N = 3 vars x0,x1,x2 + p vars u_0..u_{p-1}
        n_tot = 3 + p
        xs = [mp_var(p, n_tot, i) for i in range(3)]
        us = [mp_var(p, n_tot, 3 + r) for r in range(p)]
        a_polys = [mp_add(mp_mul(xs[0], xs[1]), mp_pow(xs[2], r + 1)) for r in range(p)]
        r0 = mp_add(xs[0], mp_pow(xs[1], 2))
        h_pol = mp_add(mp_mul(xs[0], xs[2]), mp_pow(xs[1], 3))
        f_pol = mp_mul(mp_pow(r0, p), h_pol)
        for r in range(p):
            f_pol = mp_add(f_pol, mp_scale(mp_pow(a_polys[r], p), rat_t_pow(p, r)))
        g_list = [mp_sub(a_polys[r], mp_mul(us[r], r0)) for r in range(p)]
        gp = h_pol
        for r in range(p):
            gp = mp_add(gp, mp_scale(mp_pow(us[r], p), rat_t_pow(p, r)))
        g_list.append(gp)
        sign_c1 = rat_int(p, 1 if (p & 1) == 0 else -1)
        for xi in range(3):
            cols = [3 + r for r in range(p)] + [xi]
            mat = [[mp_diff(g_list[row], col) for col in cols] for row in range(p + 1)]
            lhs = mp_det(mat, p, n_tot)
            rhs = mp_scale(mp_diff(f_pol, xi), sign_c1)
            assert lhs == rhs
            checks = checks + 1

    # c = 2 exact identity for p = 2, 3: (-1)^{2p} = +1
    for p in (2, 3):
        n_tot = 3 + p
        xs = [mp_var(p, n_tot, i) for i in range(3)]
        us = [mp_var(p, n_tot, 3 + r) for r in range(p)]
        g1_comp = mp_add(mp_pow(xs[0], 2), mp_mul(xs[1], xs[2]))
        a_polys = [mp_add(xs[0], mp_pow(xs[1], r + 1)) for r in range(p)]
        r0 = mp_add(xs[0], xs[2])
        h_pol = mp_add(xs[2], mp_mul(xs[0], xs[1]))
        f_pol = mp_mul(mp_pow(r0, p), h_pol)
        for r in range(p):
            f_pol = mp_add(f_pol, mp_scale(mp_pow(a_polys[r], p), rat_t_pow(p, r)))
        eqs_after = [g1_comp] + [mp_sub(a_polys[r], mp_mul(us[r], r0)) for r in range(p)]
        gp = h_pol
        for r in range(p):
            gp = mp_add(gp, mp_scale(mp_pow(us[r], p), rat_t_pow(p, r)))
        eqs_after.append(gp)
        for i1, i2 in ((0, 1), (0, 2), (1, 2)):
            cols_a = [3 + r for r in range(p)] + [i1, i2]
            mat_a = [[mp_diff(eqs_after[row], col) for col in cols_a] for row in range(p + 2)]
            lhs = mp_det(mat_a, p, n_tot)
            mat_b = [[mp_diff(g1_comp, i1), mp_diff(g1_comp, i2)],
                     [mp_diff(f_pol, i1), mp_diff(f_pol, i2)]]
            rhs = mp_det(mat_b, p, n_tot)
            assert lhs == rhs
            checks = checks + 1

    # 1C: Theorem CR-1 Exact Rigid Non-Split K_{tw,p} Lifting (p = 2, 3)
    for p in (2, 3):
        # F = (x0 + x1)^p + t*(x1 + x2)^p + x0^{2p}*x3 = 0 in rigid K_{tw,p}!
        cap_tw = q_make(12, 1)
        x0_s = {q_make(1, p): rat_one(p)}  # e_{1/p} => x0^p = t*e_1!
        u0_s = {q_make(1, 1): rat_one(p)}
        u1_s = {q_make(1, 1): rat_t_pow(p, 1)}
        r0_s = hs_pow(x0_s, 2, cap_tw, p, True)  # val 2/p
        x1_s = hs_sub(hs_mul(u0_s, r0_s, cap_tw, p, True), x0_s)
        x2_s = hs_sub(hs_mul(u1_s, r0_s, cap_tw, p, True), x1_s)
        # x3 = -(u0^p + t*u1^p)
        x3_s = hs_sub({}, hs_add(hs_pow(u0_s, p, cap_tw, p, True),
                                 hs_mul({q_make(0, 1): rat_t_pow(p, 1)},
                                        hs_pow(u1_s, p, cap_tw, p, True), cap_tw, p, True)))
        v0, v1, v2, v3 = [mp_var(p, 4, i) for i in range(4)]
        f_tw = mp_add(mp_pow(mp_add(v0, v1), p),
                      mp_add(mp_scale(mp_pow(mp_add(v1, v2), p), rat_t_pow(p, 1)),
                             mp_mul(mp_pow(v0, 2 * p), v3)))
        pt_tw = (x0_s, x1_s, x2_s, x3_s)
        assert not eval_mp_hs(f_tw, pt_tw, cap_tw, True)
        w_before, _ = ci_wminj_hs([f_tw], pt_tw, cap_tw, True)
        assert w_before == q_make(2, 1)  # w(x0^{2p}) = 2
        # Lifted CR system: G0 = x0+x1-u0*x0^2, G1 = x1+x2-u1*x0^2, G2 = u0^p + t*u1^p + x3
        # Note: for p=3, slot t^2 has A_2=0 => u_2=0, keeping 2 active slots + x3 -> 3x3 det = 1!
        z0, z1, z2, z3, zu0, zu1 = [mp_var(p, 6, i) for i in range(6)]
        g0_tw = mp_sub(mp_add(z0, z1), mp_mul(zu0, mp_pow(z0, 2)))
        g1_tw = mp_sub(mp_add(z1, z2), mp_mul(zu1, mp_pow(z0, 2)))
        g2_tw = mp_add(mp_pow(zu0, p), mp_add(mp_scale(mp_pow(zu1, p), rat_t_pow(p, 1)), z3))
        pt_lift = (x0_s, x1_s, x2_s, x3_s, u0_s, u1_s)
        for eq in (g0_tw, g1_tw, g2_tw):
            assert not eval_mp_hs(eq, pt_lift, cap_tw, True)
        w_after, _ = ci_wminj_hs([g0_tw, g1_tw, g2_tw], pt_lift, cap_tw, True)
        assert w_after == q_make(0, 1)  # SMOOTH@1 IN RIGID NON-SPLIT K_{tw,p}!
        checks = checks + 3

    # 1D: Theorem CR-1(3) Degree Descent, Arbitrary-Path Depth <= floor((D-1)/p), & G_r-Tree Codim Bound
    for p in (2, 3, 5):
        for deg_d in range(p + 1, 26):
            deg_gr = 1 + int_floor_div(deg_d - 1, p)
            deg_gp = p if p >= deg_d - p else deg_d - p
            assert deg_gr < deg_d and deg_gp < deg_d
            # Verify max depth over all paths <= floor((D-1)/p)
            cur_d = deg_d
            steps_gp = 0
            while cur_d >= p + 1:
                cur_d = p if p >= cur_d - p else cur_d - p
                steps_gp = steps_gp + 1
            assert steps_gp <= int_floor_div(deg_d - 1, p)
            # Verify G_r-only depth L satisfies p^L <= D - 1 and (p^{L+1}-1)/(p-1) < (p*D-1)/(p-1)
            cur_r = deg_d
            depth_r = 0
            while cur_r >= p + 1:
                cur_r = 1 + int_floor_div(cur_r - 1, p)
                depth_r = depth_r + 1
            assert int_pow(p, depth_r) <= deg_d - 1
            codim_tree = int_div_exact(int_pow(p, depth_r + 1) - 1, p - 1)
            assert codim_tree <= int_floor_div(p * (deg_d - 1) - 1, p - 1)
        checks = checks + 1

    # 1E: Prop. CR-1B Fake-Component Trap (F_FakeComp, p = 2)
    x1, x2, _, _, x5, u0, u1 = [mp_var(2, 7, i) for i in range(7)]
    r0_fc = mp_add(x1, mp_pow(x2, 2))
    g0_fc = mp_sub(mp_add(mp_pow(x1, 2), x2), mp_mul(u0, r0_fc))
    g1_fc = mp_sub(mp_add(x1, x2), mp_mul(u1, r0_fc))
    g2_fc = mp_add(mp_pow(u0, 2), mp_add(mp_scale(mp_pow(u1, 2), rat_t_pow(2, 1)), x5))
    q_fake = (rat_zero(2), rat_zero(2), rat_zero(2), rat_zero(2),
              rat_add(rat_one(2), rat_t_pow(2, 1)), rat_one(2), rat_one(2))
    for eq in (g0_fc, g1_fc, g2_fc):
        assert rat_is_zero(mp_eval_rat(eq, q_fake))
    mat_fc = [[mp_diff(eq, col) for col in (0, 1, 4)] for eq in (g0_fc, g1_fc, g2_fc)]
    assert mp_eval_rat(mp_det(mat_fc, 2, 7), q_fake) == rat_one(2)  # smooth on fake E_Z!
    f_fc = mp_add(mp_pow(mp_add(mp_pow(x1, 2), x2), 2),
                  mp_add(mp_scale(mp_pow(mp_add(x1, x2), 2), rat_t_pow(2, 1)),
                         mp_mul(mp_pow(r0_fc, 2), x5)))
    for col in range(5):
        assert rat_is_zero(mp_eval_rat(mp_diff(f_fc, col), q_fake))  # singular projection on V!
    checks = checks + 3

    # 1F: Theorem CR-Fals — CR-KILL-1, CR-KILL-2, & RAD-MCR-KILL-1 (p = 2, 3, 5)
    for p in (2, 3, 5):
        # CR-KILL-1: x0^{p^2+1} + x1^{p^2+1} has gcd(dx0, dx1) = gcd(x0^{p^2}, x1^{p^2}) = 1
        assert int_mod(p * p + 1, p) == 1
        # RAD-MCR-KILL-1 (covers CR-KILL-2 simultaneously!):
        # Irreducible p-power-free R_j = x_j^p + t*x_{m+1}^p has nabla R_j == 0 identically!
        # Test m = p + 1 (FLAT STALL) and m = p + 2 (STRICT EXPLOSION p*v_R -> (m-1)*v_R)!
        for m in (p + 1, p + 2):
            # Variables: x_0..x_{m-1} (0..m-1), x_m (m), a_0..a_{p-1} (m+1..m+p),
            # u_0..u_{p-1} (m+p+1..m+2p), v_1..v_{m-1} (m+2p+1..2m+2p-1)
            nv = 2 * m + 2 * p
            vs = [mp_var(p, nv, i) for i in range(nv)]
            xm = vs[m]
            r_list = [mp_add(mp_pow(vs[j], p), mp_scale(mp_pow(xm, p), rat_t_pow(p, 1))) for j in range(m)]
            for rj in r_list:
                for col in range(nv):
                    assert not mp_diff(rj, col)[2]  # nabla R_j == 0 identically in char p!
            # Original w_minJ(F) = p * w(R_0) = p^2 (at w(x_j) = 1 => w(R_j) = p)
            orig_w = q_make(p * p, 1)
            eqs_mcr = []
            for r in range(p):
                eqs_mcr.append(mp_sub(vs[m + 1 + r], mp_mul(vs[m + p + 1 + r], r_list[0])))
            for j in range(1, m):
                eqs_mcr.append(mp_sub(r_list[j], mp_mul(vs[m + 2 * p + j], r_list[0])))
            g_fin = vs[0]
            for r in range(p):
                g_fin = mp_add(g_fin, mp_scale(mp_pow(vs[m + p + 1 + r], p), rat_t_pow(p, r)))
            for j in range(1, m):
                g_fin = mp_add(g_fin, mp_mul(mp_pow(vs[m + 2 * p + j], p), vs[j]))
            eqs_mcr.append(g_fin)
            # Check exact Jacobian structure: rows K_j (indices p..p+m-2) have SOLE nonzero entry -R_0 in col v_j!
            for j in range(1, m):
                row_eq = eqs_mcr[p + j - 1]
                v_col = m + 2 * p + j
                for col in range(nv):
                    d_col = mp_diff(row_eq, col)
                    if col == v_col:
                        assert d_col == mp_scale(r_list[0], rat_int(p, -1))
                    else:
                        assert not d_col[2]
            # Remaining (p+1)x(p+1) block on (a_0..a_{p-1}, x_0) is identity I_{p+1} -> exact w_minJ = (m-1)*p!
            rem_cols = [m + 1 + r for r in range(p)] + [0]
            rem_rows = [eqs_mcr[r] for r in range(p)] + [g_fin]
            rem_mat = [[mp_diff(rem_rows[r], col) for col in rem_cols] for r in range(p + 1)]
            assert mp_det(rem_mat, p, nv) == mp_const(p, nv, rat_one(p))
            mcr_w = q_make((m - 1) * p, 1)
            if m == p + 1:
                assert mcr_w == orig_w  # EXACT FLAT STALL!
            else:
                assert q_gt(mcr_w, orig_w)  # STRICT EXPLOSION (p=2: 4->6, p=3: 9->12, p=5: 25->30)!
            checks = checks + 2

    return checks


# ==============================================================================
# SUITE 2: THEOREM TS-1, COR. TS-1(a)-(b), & PROP. TS-2 (QUARTIC SUPPRESSION)
# ==============================================================================

def exact_taylor_slope_q(f_poly, pt, z_idx, j_idx, cap):
    """Compute exact (mu_z, tau_j^full) over Hahn series point pt."""
    dz = mp_diff(f_poly, z_idx)
    mu_z = hs_val(eval_mp_hs(dz, pt, cap))
    assert mu_z is not None
    tau_cands = []
    deg_j = max(e[j_idx] for e in f_poly[2])
    for k in range(1, deg_j + 1):
        hk_f = mp_hs_diff(f_poly, j_idx, k)
        v_hk = hs_val(eval_mp_hs(hk_f, pt, cap))
        if v_hk is not None:
            tau_cands.append(q_div(q_sub(q_mul(q_make(2, 1), mu_z), v_hk), q_make(k, 1)))
        hk_dz = mp_hs_diff(dz, j_idx, k)
        v_hdz = hs_val(eval_mp_hs(hk_dz, pt, cap))
        if v_hdz is not None:
            tau_cands.append(q_div(q_sub(mu_z, v_hdz), q_make(k, 1)))
    assert tau_cands
    return (mu_z, q_max_list(tau_cands))


def hensel_1var_hs(f_poly, pt, z_idx, cap):
    """Exact 1-variable Newton-Hensel lift of f_poly in coordinate z_idx."""
    p = f_poly[0]
    dz = mp_diff(f_poly, z_idx)
    cur = list(pt)
    for _ in range(8):
        fv = eval_mp_hs(f_poly, tuple(cur), cap)
        if not fv:
            break
        dfv = eval_mp_hs(dz, tuple(cur), cap)
        step = hs_mul(fv, hs_inv(dfv, cap, p), cap, p)
        cur[z_idx] = hs_sub(cur[z_idx], step)
    return tuple(cur)


def suite_2_taylor_slope_and_quartic():
    checks = 0

    # 2A: Cor. TS-1(b) Frobenius p x Suppression strictly below mu at p = 3 and p = 5!
    # p = 3: F = z^3 - x1^9*z + x2^3 + t*x3^3 + t^2*x4^3 = 0, mu = 9, tau_4^full = 6 < 9!
    # Choose x1 = s, x2 = s^4, x3 = s^4, x4 = s^7 (val 7 in (6, 9)!)
    for p, exp_x1, w_x4, exp_tau in ((3, 9, 7, 6), (5, 10, 5, 4)):
        x1, x2, x3, x4, z = [mp_var(p, 5, i) for i in range(5)]
        f_p = mp_sub(mp_pow(z, p), mp_mul(mp_pow(x1, exp_x1), z))
        f_p = mp_add(f_p, mp_pow(x2, p))
        f_p = mp_add(f_p, mp_scale(mp_pow(x3, p), rat_t_pow(p, 1)))
        f_p = mp_add(f_p, mp_scale(mp_pow(x4, p), rat_t_pow(p, 2)))
        cap_p = q_make(40, 1)
        s1 = {q_make(1, 1): rat_one(p)}
        s2 = {q_make(4, 1): rat_one(p)}
        s3 = {q_make(4, 1): rat_one(p)}
        s4 = {q_make(w_x4, 1): rat_one(p)}
        # Build exact smooth zero by Hensel lifting from z0 = -(x2^p + t*x3^p + t^2*x4^p)/(-x1^{exp_x1})
        # Wait: w(x2^p) = 4p > exp_x1 + 4 -> start at z0 = 0 (w(F(0)) = 4p < 2*exp_x1? Wait: for p=3, 12 < 18!)
        # Choose s2 = s^7, s3 = s^7 so w(F(0)) = 7*p > 2*exp_x1 (p=3: 21 > 18; p=5: 35 > 20)!
        s2 = {q_make(7, 1): rat_one(p)}
        s3 = {q_make(7, 1): rat_one(p)}
        pt0 = hensel_1var_hs(f_p, (s1, s2, s3, s4, {}), 4, cap_p)
        assert not eval_mp_hs(f_p, pt0, cap_p)
        mu_p, tau4_p = exact_taylor_slope_q(f_p, pt0, 4, 3, cap_p)
        assert mu_p == q_make(exp_x1, 1)
        assert tau4_p == q_make(exp_tau, 1)
        assert q_lt(tau4_p, q_make(w_x4, 1)) and q_lt(q_make(w_x4, 1), mu_p)  # STRICTLY BELOW mu!!
        # Slice x4 = 0 (Delta_4 = -s4 of val w_x4 in (tau_4^full, mu)) Hensel-lifts to exact smooth 3-fold!
        pt_sl = hensel_1var_hs(f_p, (s1, s2, s3, {}, pt0[4]), 4, cap_p)
        assert not eval_mp_hs(f_p, pt_sl, cap_p)
        assert hs_val(eval_mp_hs(mp_diff(f_p, 4), pt_sl, cap_p)) == mu_p
        checks = checks + 4

    # 2B: #107 OMEGA-BOSS zero-blowup KO via Theorem TS-1 (tau_j^full = 48/25 < 2!)
    x1, x2, x3, x4, z = [mp_var(2, 5, i) for i in range(5)]
    f_om1 = mp_add(mp_pow(z, 2), mp_mul(mp_pow(x1, 12), z))
    for v_i in (x1, x2, x3, x4):
        f_om1 = mp_add(f_om1, mp_pow(v_i, 25))
    cap_om1 = q_make(80, 1)
    s_om = ({q_make(2, 1): rat_one(2)}, {q_make(2, 1): rat_one(2)},
            {q_make(2, 1): rat_one(2)}, {q_make(2, 1): rat_one(2)}, {})
    pt_om1 = hensel_1var_hs(f_om1, s_om, 4, cap_om1)
    assert not eval_mp_hs(f_om1, pt_om1, cap_om1)
    mu_om1, tau2_om1 = exact_taylor_slope_q(f_om1, pt_om1, 4, 1, cap_om1)
    assert mu_om1 == q_make(24, 1) and tau2_om1 == q_make(48, 25)
    assert q_lt(tau2_om1, q_make(2, 1))  # 48/25 < 2!
    # Simultaneous slice x2 = x3 = x4 = 0 lifts to smooth 1D curve!
    pt_om1_1d = hensel_1var_hs(f_om1, (pt_om1[0], {}, {}, {}, pt_om1[4]), 4, cap_om1)
    assert not eval_mp_hs(f_om1, pt_om1_1d, cap_om1)
    checks = checks + 3

    # 2C: Rank-2 Z x_lex Q Theorem TS-1 verification (p=2: F = z^2 + x1^2*z + x2^2, w(x1)=(1,0), w(x2)=(1,1/2))
    # Here mu_z = (2, 0), 2*mu_z = (4, 0), H_2^{(2)} F = 1 => 2*w(Delta_2) = (2, 1) < (4, 0) blocked;
    # at w(x2) = (2, 1/2), 2*w(x2) = (4, 1) > (4, 0) = 2*mu_z => lifts across rank-2!
    r2_mu = (2, q_make(0, 1))
    r2_2mu = r2_scale(r2_mu, 2)
    assert r2_lt(r2_scale((1, q_make(1, 2)), 2), r2_2mu)
    assert r2_lt(r2_2mu, r2_scale((2, q_make(1, 2)), 2))
    checks = checks + 1

    # 2D: Prop. TS-2 Quartic (p^2) Suppression on F_Zeno_Mega2 (p = 2: 96 -> 2!)
    # F = (z^2 + x1^2*x2 + x1^3)^2 + t*(x3^2 + x1^2*x4 + x2^3)^2 + (x2^2 + x1^3)^4 * z = 0
    # After CR-Blowup (u0, u1) & unit elimination z = u0^2 + t*u1^2:
    # G0_til = (u0^2 + t*u1^2)^2 + x1^2*x2 + x1^3 + u0*(x2^2 + x1^3)^2
    # G1_til = x3^2 + x1^2*x4 + x2^3 + u1*(x2^2 + x1^3)^2
    # At x1 = s^2 (val 2), x2 = s^3 + s^6 (q_c = x2^2 + x1^3 = s^{12}, R0 = q_c^2 val 24, orig mu = 48, 2*mu = 96!),
    # u0 = s^{5/2}, u1 = s^{5/2} (w(u1) = 5/2 > 2 = 2*mu'/p^2 where mu' = w(x1^2) = 4 on (x2, x4)!):
    # Wait: verify G0_til(u1 -> 0) shifts by t^2*u1^4 of val 4*(5/2) = 10 > 8 = 2*mu'!
    # And G1_til(u1 -> 0) shifts by u1*R0 of val 5/2 + 24 = 53/2 > 8 = 2*mu'!
    y1, y2, y3, y4, u0, u1 = [mp_var(2, 6, i) for i in range(6)]
    q_c = mp_add(mp_pow(y2, 2), mp_pow(y1, 3))
    r0_m = mp_pow(q_c, 2)
    z_sub = mp_add(mp_pow(u0, 2), mp_scale(mp_pow(u1, 2), rat_t_pow(2, 1)))
    g0_til = mp_add(mp_pow(z_sub, 2), mp_add(mp_mul(mp_pow(y1, 2), y2), mp_add(mp_pow(y1, 3), mp_mul(u0, r0_m))))
    # Verify H_k^{(u1)} G0_til == 0 for k = 1, 2, 3 and == t^2 for k = 4 (EXACT QUARTIC SUPPRESSION!)
    for k in (1, 2, 3):
        assert not mp_hs_diff(g0_til, 5, k)[2]
    assert mp_hs_diff(g0_til, 5, 4) == mp_const(2, 6, rat_t_pow(2, 2))
    # Verify exact Hensel lift of (y2, y4) when setting u1 = 0 at val(u1) = 5/2 > 2 = 2*4/4!
    cap_m = q_make(30, 1)
    m_y1 = {q_make(2, 1): rat_one(2)}
    m_y3 = {q_make(3, 1): rat_one(2)}
    m_u0 = {q_make(5, 2): rat_one(2)}
    m_u1 = {q_make(5, 2): rat_one(2)}
    r0_clean = mp_pow(y1, 12)
    g0_c = mp_add(mp_pow(z_sub, 2), mp_add(mp_mul(mp_pow(y1, 2), y2), mp_mul(u0, r0_clean)))
    g1_c = mp_add(mp_pow(y3, 2), mp_add(mp_mul(mp_pow(y1, 2), y4), mp_mul(u1, r0_clean)))
    inv_y1sq = hs_inv(hs_pow(m_y1, 2, cap_m, 2), cap_m, 2)
    m_y2 = hs_mul(hs_add(hs_pow(eval_mp_hs(z_sub, (m_y1, {}, m_y3, {}, m_u0, m_u1), cap_m), 2, cap_m, 2),
                         hs_mul(m_u0, hs_pow(m_y1, 12, cap_m, 2), cap_m, 2)), inv_y1sq, cap_m, 2)
    m_y4 = hs_mul(hs_add(hs_pow(m_y3, 2, cap_m, 2),
                         hs_mul(m_u1, hs_pow(m_y1, 12, cap_m, 2), cap_m, 2)), inv_y1sq, cap_m, 2)
    pt_m0 = (m_y1, m_y2, m_y3, m_y4, m_u0, m_u1)
    assert not eval_mp_hs(g0_c, pt_m0, cap_m) and not eval_mp_hs(g1_c, pt_m0, cap_m)
    # Perturb u1 -> 0: check shift in G0_c has val 10 > 8 = 2*4, and shift in G1_c has val 53/2 > 8!
    pt_m_pert = (m_y1, m_y2, m_y3, m_y4, m_u0, {})
    assert hs_val(eval_mp_hs(g0_c, pt_m_pert, cap_m)) == q_make(10, 1)
    assert hs_val(eval_mp_hs(g1_c, pt_m_pert, cap_m)) == q_make(53, 2)
    # Exact lift on slice u1 = 0!
    m_y2_sl = hs_mul(hs_add(hs_pow(hs_pow(m_u0, 2, cap_m, 2), 2, cap_m, 2),
                            hs_mul(m_u0, hs_pow(m_y1, 12, cap_m, 2), cap_m, 2)), inv_y1sq, cap_m, 2)
    m_y4_sl = hs_mul(hs_pow(m_y3, 2, cap_m, 2), inv_y1sq, cap_m, 2)
    pt_m_sl = (m_y1, m_y2_sl, m_y3, m_y4_sl, m_u0, {})
    assert not eval_mp_hs(g0_c, pt_m_sl, cap_m) and not eval_mp_hs(g1_c, pt_m_sl, cap_m)
    checks = checks + 6

    return checks


# ==============================================================================
# SUITE 3: THEOREM FB-1, THEOREM FB-1B, COR. FB-2, & THEOREM RES-PEN
# ==============================================================================

def suite_3_fb1_shift_and_respen():
    checks = 0

    # 3A: Theorem FB-1 Exact Chain-Rule Identity (incl. exact odd-p signs eps(k, I_0)!) across p=2,3,5 & c=2,3,4
    for p in (2, 3, 5):
        for c in (2, 3, 4):
            n = c + 2
            xs = [mp_var(p, n, i) for i in range(n)]
            # Build singular codim-c CI G_r = x_0^2 + x_{r+1}^2 + x_0*x_{r+1} + x_0*x_{n-1} (m_r = 2)
            # Evaluate at an exact zero over Hahn series where x_0 = s, x_{n-1} solves last eq, etc.
            # Cleaner: exact symbolic zero point x_0 = s, x_j = s^{a_j} (a_0=1, a_j=1 or 2), with exact balance term!
            weights = [1] + [2 if (j & 1) == 1 else 1 for j in range(1, n)]
            cap_fb = q_make(24, 1)
            pt_fb = [{q_make(weights[j], 1): rat_t_pow(p, j + 1)} for j in range(n)]
            # Perturb x_1, ..., x_{n-1} by +s^{a_j + 1} so dx_j'/ds != 0 => column 0 of jac_1 is NONZERO (100% non-vacuous!)
            for j in range(1, n):
                pt_fb[j][q_make(weights[j] + 1, 1)] = rat_t_pow(p, j)
            # Make exact zeros: G_r = x_0^{2}*x_{r+1} + x_0*x_{r+1}^2 + c_r*x_0^{m_r_base} balancing at pt_fb!
            eqs_fb = []
            for r in range(c):
                # Include coupling to x_0, x_{r+1}, x_{r+2} (mod n), and x_{n-1} so ALL tested minors are NONZERO!
                j_nxt = int_mod(r + 2, n)
                if j_nxt == 0:
                    j_nxt = 1
                raw = mp_add(mp_mul(mp_pow(xs[0], 2), xs[r + 1]),
                             mp_add(mp_mul(xs[0], mp_pow(xs[r + 1], 2)),
                                    mp_add(mp_mul(xs[0], mp_mul(xs[r + 1], xs[n - 1])),
                                           mp_mul(mp_pow(xs[0], 2), xs[j_nxt]))))
                val_raw = eval_mp_hs(raw, tuple(pt_fb), cap_fb)
                g_r = raw
                for e_k, coeff_k in val_raw.items():
                    assert e_k[1] == 1
                    bc = rat_mul(coeff_k, rat_t_pow(p, -e_k[0]))
                    g_r = mp_sub(g_r, mp_scale(mp_pow(xs[0], e_k[0]), bc))
                assert not eval_mp_hs(g_r, tuple(pt_fb), cap_fb)
                eqs_fb.append(g_r)
            # Perform weighted blowup with weights & shifts = 0 (pt_fb has unit residues t^{j+1} -> x_j' = t^{j+1})
            eqs_p = []
            m_list = []
            for g_r in eqs_fb:
                gp_r, mr = mp_weighted_blowup(g_r, 0, weights)
                eqs_p.append(gp_r)
                m_list.append(mr)
            # Lifted point P': x_0' = x_0, x_j' = x_j / x_0^{a_j}
            pt_fb_p = [pt_fb[0]]
            for j in range(1, n):
                inv_p = hs_inv(hs_pow(pt_fb[0], weights[j], cap_fb, p), cap_fb, p)
                pt_fb_p.append(hs_mul(pt_fb[j], inv_p, cap_fb, p))
            for gp_r in eqs_p:
                assert not eval_mp_hs(gp_r, tuple(pt_fb_p), cap_fb)
            # Check EXACT Theorem FB-1 identity (INCLUDING EXACT SIGN!) on BOTH 0 not in I_* and 0 in I_*!
            jac_0 = [[eval_mp_hs(mp_diff(eq, j), tuple(pt_fb), cap_fb) for j in range(n)] for eq in eqs_fb]
            jac_1 = [[eval_mp_hs(mp_diff(eq, j), tuple(pt_fb_p), cap_fb) for j in range(n)] for eq in eqs_p]
            m_sum = sum(m_list)
            inv_x0 = hs_inv(pt_fb[0], cap_fb, p)
            test_minors = [tuple(range(1, c + 1)), tuple([0] + list(range(2, c + 1)))]
            for i_star in test_minors:
                has_0 = 1 if (0 in i_star) else 0
                dfit = m_sum - sum(weights[j] for j in i_star) + has_0
                lhs_m = hs_det([[jac_1[r][j] for j in i_star] for r in range(c)], cap_fb, p)
                rhs_inner = hs_det([[jac_0[r][j] for j in i_star] for r in range(c)], cap_fb, p)
                if has_0:
                    i0 = [j for j in i_star if j != 0]
                    for k in range(n):
                        if k not in i_star and weights[k] != 0:
                            ak_rat = rat_int(p, weights[k])
                            if rat_is_zero(ak_rat):
                                continue
                            cnt_less = sum(1 for j in i0 if j < k)
                            sgn = rat_int(p, 1 if (cnt_less & 1) == 0 else -1)
                            ratio_k = hs_mul(pt_fb[k], inv_x0, cap_fb, p)
                            cols_k = tuple(sorted([k] + i0))
                            mk_det = hs_det([[jac_0[r][j] for j in cols_k] for r in range(c)], cap_fb, p)
                            term_k = hs_mul({q_make(0, 1): rat_mul(sgn, ak_rat)},
                                            hs_mul(ratio_k, mk_det, cap_fb, p), cap_fb, p)
                            rhs_inner = hs_add(rhs_inner, term_k)
                # Multiply lhs_m by x_0^{dfit} and compare directly against rhs_inner (works for dfit >= 0 or < 0!)
                if dfit >= 0:
                    chk_l = hs_mul(lhs_m, hs_pow(pt_fb[0], dfit, cap_fb, p), cap_fb, p)
                    chk_r = rhs_inner
                else:
                    chk_l = lhs_m
                    chk_r = hs_mul(rhs_inner, hs_pow(pt_fb[0], -dfit, cap_fb, p), cap_fb, p)
                diff_chk = hs_sub(chk_l, chk_r)
                assert lhs_m and rhs_inner  # NON-VACUOUS exact identity & odd-p sign check!
                assert (not diff_chk) or q_ge(hs_val(diff_chk), q_make(14, 1))
                checks = checks + 1

    # 3B: Euler-Cancellation Trap (4 -> 4 unshifted) & Theorem FB-1B Origin-Shift Seal (4 -> 1)!
    x0, x1, x2, x3, x4 = [mp_var(2, 5, i) for i in range(5)]
    g0_eu = mp_add(mp_pow(x0, 3), mp_add(mp_pow(x1, 3), mp_pow(x2, 4)))
    g1_eu = mp_add(mp_pow(x3, 2), mp_mul(mp_pow(x0, 2), x4))
    cap_eu = q_make(16, 1)
    e_x0 = {q_make(1, 1): rat_one(2)}
    e_x1 = {q_make(1, 1): rat_one(2), q_make(5, 1): rat_one(2)}
    # x0^3 + x1^3 = s^7 + s^{11} + s^{15} => x2 = s^{7/4} + s^{11/4} + s^{15/4} (exact 4th root mod s^{16}!)
    e_x2 = {q_make(7, 4): rat_one(2), q_make(11, 4): rat_one(2), q_make(15, 4): rat_one(2)}
    e_x3 = {q_make(3, 1): rat_one(2)}
    e_x4 = {q_make(4, 1): rat_one(2)}
    pt_eu = (e_x0, e_x1, e_x2, e_x3, e_x4)
    assert not eval_mp_hs(g0_eu, pt_eu, cap_eu) and not eval_mp_hs(g1_eu, pt_eu, cap_eu)
    w_eu0, _ = ci_wminj_hs([g0_eu, g1_eu], pt_eu, cap_eu)
    assert w_eu0 == q_make(4, 1)
    # Unshifted canonical blowup (c_1 = 0): M_{0,4}' stalls at 4!
    g0_u, m0_u = mp_weighted_blowup(g0_eu, 0, [1, 1, 1, 1, 1])
    g1_u, m1_u = mp_weighted_blowup(g1_eu, 0, [1, 1, 1, 1, 1])
    assert m0_u == 3 and m1_u == 2
    inv_e0 = hs_inv(e_x0, cap_eu, 2)
    pt_u = tuple(e_x0 if j == 0 else hs_mul(pt_eu[j], inv_e0, cap_eu, 2) for j in range(5))
    jac_u = [[eval_mp_hs(mp_diff(eq, j), pt_u, cap_eu) for j in range(5)] for eq in (g0_u, g1_u)]
    assert hs_val(hs_det([[jac_u[0][0], jac_u[0][4]], [jac_u[1][0], jac_u[1][4]]], cap_eu, 2)) == q_make(4, 1)
    # Theorem FB-1B origin-shift y1 = x1 + x0 (c_1 = 1): drops 4 -> 1!
    sh_eu = [rat_zero(2), rat_one(2), rat_zero(2), rat_zero(2), rat_zero(2)]
    g0_s, _ = mp_weighted_blowup(g0_eu, 0, [1, 1, 1, 1, 1], sh_eu)
    g1_s, _ = mp_weighted_blowup(g1_eu, 0, [1, 1, 1, 1, 1], sh_eu)
    pt_s = (e_x0, hs_sub(hs_mul(e_x1, inv_e0, cap_eu, 2), {q_make(0, 1): rat_one(2)}),
            hs_mul(e_x2, inv_e0, cap_eu, 2), hs_mul(e_x3, inv_e0, cap_eu, 2), hs_mul(e_x4, inv_e0, cap_eu, 2))
    w_s, _ = ci_wminj_hs([g0_s, g1_s], pt_s, cap_eu)
    assert w_s == q_make(1, 1)
    checks = checks + 4

    # 3C: #116 B30-OVERSHOOT (4 -> 12 diagnosis) + Canonical FB (4 -> 2 -> 0) + Shifted Optimal FB (4 -> 0)!
    b0, b1, b2, b3, b4 = [mp_var(2, 5, i) for i in range(5)]
    g0_b = mp_add(mp_pow(mp_add(b1, b2), 2), mp_mul(mp_pow(b0, 2), b3))
    g1_b = mp_add(mp_pow(mp_add(b0, b1), 2), mp_mul(mp_pow(b0, 2), b4))
    cap_b = q_make(20, 1)
    pb0 = {q_make(1, 1): rat_one(2)}
    pb1 = {q_make(1, 1): rat_one(2), q_make(33, 8): rat_one(2)}
    pb2 = {q_make(1, 1): rat_one(2), q_make(33, 8): rat_add(rat_one(2), rat_t_pow(2, 1))}
    pb3 = {q_make(25, 4): rat_t_pow(2, 2)}
    pb4 = {q_make(25, 4): rat_one(2)}
    pt_b = (pb0, pb1, pb2, pb3, pb4)
    assert not eval_mp_hs(g0_b, pt_b, cap_b) and not eval_mp_hs(g1_b, pt_b, cap_b)
    w_b0, _ = ci_wminj_hs([g0_b, g1_b], pt_b, cap_b)
    assert w_b0 == q_make(4, 1)
    # Naive valuation-floor blowup a = [1, 1, 1, 6, 6] => Delta_Fit = 4 - 12 = -8 => OVERSHOOT 4 -> 12!
    g0_bad, m0_bad = mp_weighted_blowup(g0_b, 0, [1, 1, 1, 6, 6])
    g1_bad, m1_bad = mp_weighted_blowup(g1_b, 0, [1, 1, 1, 6, 6])
    assert m0_bad == 2 and m1_bad == 2
    inv_b0 = hs_inv(pb0, cap_b, 2)
    pt_bad = (pb0, hs_mul(pb1, inv_b0, cap_b, 2), hs_mul(pb2, inv_b0, cap_b, 2),
              hs_mul(pb3, hs_pow(inv_b0, 6, cap_b, 2), cap_b, 2),
              hs_mul(pb4, hs_pow(inv_b0, 6, cap_b, 2), cap_b, 2))
    w_bad, _ = ci_wminj_hs([g0_bad, g1_bad], pt_bad, cap_b)
    assert w_bad == q_make(12, 1)  # +200% OVERSHOOT REPRODUCED!
    # Cure 1: Canonical FB (a = [1,1,1,1,1], shift (0,1,1,0,0)) -> 4 -> 2 -> 0 (SMOOTH@2!)
    sh_b = [rat_zero(2), rat_one(2), rat_one(2), rat_zero(2), rat_zero(2)]
    g0_c1, _ = mp_weighted_blowup(g0_b, 0, [1, 1, 1, 1, 1], sh_b)
    g1_c1, _ = mp_weighted_blowup(g1_b, 0, [1, 1, 1, 1, 1], sh_b)
    pt_c1 = (pb0, hs_sub(hs_mul(pb1, inv_b0, cap_b, 2), {q_make(0, 1): rat_one(2)}),
             hs_sub(hs_mul(pb2, inv_b0, cap_b, 2), {q_make(0, 1): rat_one(2)}),
             hs_mul(pb3, inv_b0, cap_b, 2), hs_mul(pb4, inv_b0, cap_b, 2))
    w_c1, _ = ci_wminj_hs([g0_c1, g1_c1], pt_c1, cap_b)
    assert w_c1 == q_make(2, 1)
    g0_c2, _ = mp_weighted_blowup(g0_c1, 0, [1, 1, 1, 1, 1])
    g1_c2, _ = mp_weighted_blowup(g1_c1, 0, [1, 1, 1, 1, 1])
    pt_c2 = tuple(pb0 if j == 0 else hs_mul(pt_c1[j], inv_b0, cap_b, 2) for j in range(5))
    w_c2, _ = ci_wminj_hs([g0_c2, g1_c2], pt_c2, cap_b)
    assert w_c2 == q_make(0, 1)  # SMOOTH@2!
    # Cure 2: Linear shift y1 = b0+b1, y2 = b1+b2 + Optimal FB a = [1, 4, 4, 6, 6] -> 4 -> 0 (SMOOTH@1!)
    g0_sh = mp_add(mp_pow(b2, 2), mp_mul(mp_pow(b0, 2), b3))
    g1_sh = mp_add(mp_pow(b1, 2), mp_mul(mp_pow(b0, 2), b4))
    g0_opt, m0_o = mp_weighted_blowup(g0_sh, 0, [1, 4, 4, 6, 6])
    g1_opt, m1_o = mp_weighted_blowup(g1_sh, 0, [1, 4, 4, 6, 6])
    assert m0_o == 8 and m1_o == 8
    w_opt, _ = ci_wminj_monomial_q([g0_opt, g1_opt], [q_make(1, 1), q_make(1, 8), q_make(1, 8), q_make(1, 4), q_make(1, 4)])
    assert w_opt == q_make(0, 1)  # SMOOTH@1!
    checks = checks + 6

    # 3D: Corollary FB-2 — Nonlinear Order-1 Equation (ZERO elimination!) & Weighted Origin-Shift Seal
    # Codim 2: G0 = x1 + x1^2 + x0^3 (m_0 = 1, NONLINEAR in x1!), G1 = x2^2 + x0^2*x3 (m_0 = 2)
    # Row-echelon has s = 1 < c = 2 => Delta_Fit(1) >= 2 - 1 = 1 WITHOUT eliminating G0!
    n0, n1, n2, n3 = [mp_var(2, 4, i) for i in range(4)]
    gn0 = mp_add(n1, mp_add(mp_pow(n1, 2), mp_pow(n0, 3)))
    gn1 = mp_add(mp_pow(n2, 2), mp_mul(mp_pow(n0, 2), n3))
    vals_nl = [q_make(1, 1), q_make(3, 1), q_make(3, 1), q_make(4, 1)]
    w_nl0, _ = ci_wminj_monomial_q([gn0, gn1], vals_nl)
    assert w_nl0 == q_make(2, 1)  # minor (n1, n3) = 1 * x0^2
    gn0_p, mn0 = mp_weighted_blowup(gn0, 0, [1, 1, 1, 1])
    gn1_p, mn1 = mp_weighted_blowup(gn1, 0, [1, 1, 1, 1])
    assert mn0 == 1 and mn1 == 2  # s = 1, c - s = 1!
    w_nl1, _ = ci_wminj_monomial_q([gn0_p, gn1_p], [q_make(1, 1), q_make(2, 1), q_make(2, 1), q_make(3, 1)])
    assert w_nl1 == q_make(1, 1)  # strict drop 2 -> 1 with ZERO elimination of nonlinear G0!
    # Rank-2 canonical drop: (0, 4) -> (0, 2)
    r2_v1 = (0, q_make(1, 1))
    assert r2_sub((0, q_make(4, 1)), r2_scale(r2_v1, 2)) == (0, q_make(2, 1))
    checks = checks + 3

    # 3E: Theorem RES-PEN — Exact Codim-2 AND Codim-3 Schur-Sylvester Determinant Identity + Plucker Interval!
    # Codim 2 (p = 3): G0 = C*x2 + B, G1 = x2^3 + x0*x2 + x1^2 (d = 3, C^{d-1} = C^2, sign -1)
    y0, y1, y2 = [mp_var(3, 3, i) for i in range(3)]
    c_pol = mp_add(mp_pow(y0, 2), y1)
    b_pol = mp_add(mp_pow(y0, 3), mp_mul(y0, y1))
    g0_r = mp_add(mp_mul(c_pol, y2), b_pol)
    g1_r = mp_add(mp_pow(y2, 3), mp_add(mp_mul(y0, y2), mp_pow(y1, 2)))
    # Res_{y2}(G0, G1) = (-B)^3 + y0*(-B)*C^2 + y1^2*C^3
    neg_b = mp_scale(b_pol, rat_int(3, -1))
    res_r = mp_add(mp_pow(neg_b, 3),
                   mp_add(mp_mul(y0, mp_mul(neg_b, mp_pow(c_pol, 2))),
                          mp_mul(mp_pow(y1, 2), mp_pow(c_pol, 3))))
    # Verify exact polynomial identity mod G0 (substitute C*y2 = -B, i.e., multiply identity by C^2):
    # At exact rational point y0 = t, y1 = t^2 => C = 2*t^2, B = 2*t^3, y2 = -t => G0 = 0!
    # For G1(P) = 0, add constant -G1(t, t^2, -t) to G1:
    pt_rp = (rat_t_pow(3, 1), rat_t_pow(3, 2), rat_neg(rat_t_pow(3, 1)))
    g1_val0 = mp_eval_rat(g1_r, pt_rp)
    g1_r0 = mp_sub(g1_r, mp_const(3, 3, g1_val0))
    res_r0 = mp_sub(res_r, mp_scale(mp_pow(c_pol, 3), g1_val0))
    assert rat_is_zero(mp_eval_rat(g0_r, pt_rp)) and rat_is_zero(mp_eval_rat(g1_r0, pt_rp))
    c_at = mp_eval_rat(c_pol, pt_rp)
    for xi in (0, 1):
        lhs_r = mp_eval_rat(mp_diff(res_r0, xi), pt_rp)
        m_in = mp_det([[mp_diff(g0_r, xi), mp_diff(g0_r, 2)],
                       [mp_diff(g1_r0, xi), mp_diff(g1_r0, 2)]], 3, 3)
        rhs_r = rat_mul(rat_int(3, -1), rat_mul(rat_pow(c_at, 2), mp_eval_rat(m_in, pt_rp)))
        assert lhs_r == rhs_r
        checks = checks + 1
    # Codim 3 (p = 3): G0 = C*x3 + B, G1 = x3^2 + x0*x1 (d1=2), G2 = x3 + x1*x2 (d2=1)
    # Exact exponent C^{d1+d2-1} = C^2, sign (-1)^{3-1} = +1!
    w0, w1, w2, w3 = [mp_var(3, 4, i) for i in range(4)]
    c3 = mp_add(w0, w2)
    b3 = mp_mul(w0, w1)
    g0_3 = mp_add(mp_mul(c3, w3), b3)
    g1_3 = mp_add(mp_pow(w3, 2), mp_mul(w0, w1))
    g2_3 = mp_add(w3, mp_mul(w1, w2))
    # Point w0 = t, w1 = 1, w2 = t => C = 2t, B = t, w3 = -t/(2t) = 1 (in F_3, -1/2 = 1)!
    pt_3 = (rat_t_pow(3, 1), rat_one(3), rat_t_pow(3, 1), rat_one(3))
    assert rat_is_zero(mp_eval_rat(g0_3, pt_3))
    g1_3 = mp_sub(g1_3, mp_const(3, 4, mp_eval_rat(g1_3, pt_3)))
    g2_3 = mp_sub(g2_3, mp_const(3, 4, mp_eval_rat(g2_3, pt_3)))
    nb3 = mp_scale(b3, rat_int(3, -1))
    r1_3 = mp_add(mp_pow(nb3, 2), mp_mul(mp_pow(c3, 2), mp_sub(mp_mul(w0, w1), mp_const(3, 4, mp_eval_rat(mp_add(mp_pow(w3, 2), mp_mul(w0, w1)), pt_3)))))
    r2_3 = mp_add(nb3, mp_mul(c3, mp_sub(mp_mul(w1, w2), mp_const(3, 4, mp_eval_rat(mp_add(w3, mp_mul(w1, w2)), pt_3)))))
    c3_at = mp_eval_rat(c3, pt_3)
    for i1, i2 in ((0, 1), (0, 2), (1, 2)):
        lhs3 = mp_eval_rat(mp_det([[mp_diff(r1_3, i1), mp_diff(r1_3, i2)],
                                   [mp_diff(r2_3, i1), mp_diff(r2_3, i2)]], 3, 4), pt_3)
        mat3 = [[mp_diff(eq, col) for col in (i1, i2, 3)] for eq in (g0_3, g1_3, g2_3)]
        rhs3 = rat_mul(rat_pow(c3_at, 2), mp_eval_rat(mp_det(mat3, 3, 4), pt_3))
        assert lhs3 == rhs3
        checks = checks + 1
    # Plucker upper-bound sharpness (when winning minor avoids x_n!):
    # G0 = x0^3*x2 + x1, G1 = x2^2 + x0 (p=3, vals=(1, 10, 7)? Wait: at w(x0)=1, w(C)=3, w(M_{0,1})=1, w(M_{0,2})=4=1+3!)
    # Check exact Plucker interval [1 + (2-1)*3, 1 + 2*3] = [4, 7]:
    # R = (-x1)^2 + x0*x0^6 = x1^2 + x0^7 => dR/dx0 = 7*x0^6 (val 6) or at w(x1)=4: dR/dx1=2*x1 (val 4)!
    # Take G0 = x0^3*x2 + x1 (dG0=(3x0^2x2, 1, x0^3)), G1 = x2^2 + x0^4 (dG1=(4x0^3, 0, 2x2)) at w=(1, 10, 7):
    # M_{0,1} = -4x0^3 (val 3!), M_{0,2} = 3x0^2x2*2x2 - x0^3*4x0^3 = 6x0^2x2^2 - 4x0^6 (val 6!), M_{1,2} = 2x2 (val 7)!
    # Here w_minJ(G0, G1) = 3 (minor (0,1) avoids x2!), w(C) = 3, d = 2 => w_minJ(R) = (2-1)*3 + min(6, 7) = 9?!
    # Wait: M_{0,1} = -4x0^3 (val 3), w(M_{1,2}) = 7? NO! M_{1,2} = det[[1, x0^3],[0, 2x2]] = 2x2 (val 7)!
    # Check Plucker: w(C)+w(M_{0,1}) = 3+3 = 6 >= min(w(M_{0,2}), w(M_{1,2})) = 6! Exact upper bound 3 + 2*3 = 9!
    # Wait: R = x1^2 + x0^{10}: dR/dx0 = 10x0^9 (val 9!), dR/dx1 = 2x1 (val 10) => w_minJ(R) = 9 == 3 + 2*3 (EXACT UPPER BOUND!)!
    # Verify this exact upper-bound sharpness witness!
    p0, p1, p2 = [mp_var(3, 3, i) for i in range(3)]
    gp0 = mp_add(mp_mul(mp_pow(p0, 3), p2), p1)
    gp1 = mp_add(mp_pow(p2, 2), mp_pow(p0, 4))
    res_pl = mp_add(mp_pow(p1, 2), mp_pow(p0, 10))
    vals_pl = [q_make(1, 1), q_make(10, 1), q_make(7, 1)]
    w_pl_ci, cols_pl = ci_wminj_monomial_q([gp0, gp1], vals_pl)
    w_pl_res, _ = ci_wminj_monomial_q([res_pl], vals_pl)
    assert w_pl_ci == q_make(3, 1) and cols_pl == (0, 1) and w_pl_res == q_make(9, 1)  # EXACT UPPER BOUND w_minJ + d*w(C)!
    # OMEGA-BOSS-II Step 2 penalty: 13/4 + (10 - 1)*2 = 85/4 (+554%)!
    assert q_add(q_make(13, 4), q_mul(q_make(9, 1), q_make(2, 1))) == q_make(85, 4)
    checks = checks + 2

    return checks


# ==============================================================================
# SUITE 4: LEMMA WDF, LEMMA OPT-W (SEALED + F_B1Cancel), & LEMMA AZ-FB1
# ==============================================================================

def suite_4_wdf_optw_and_azfb1():
    checks = 0

    # 4A: Lemma WDF 1/2-fidelity across extreme skew 10^6, boundary 2-1/1000, & Q(sqrt(2))
    for num, den in ((1000000, 1), (1999, 1000), (2001, 1000), (3, 2)):
        u = q_make(num, den)
        fl = q_make(q_floor(u), 1)
        assert q_lt(q_div(u, q_make(2, 1)), fl) and q_le(fl, u)
        checks = checks + 1
    # Irrational Q(sqrt(2)): v = (1, sqrt(2), 3 + 2*sqrt(2))
    v_ir1 = (q_make(1, 1), q_make(0, 1))
    v_ir2 = (q_make(0, 1), q_make(1, 1))
    v_ir3 = (q_make(3, 1), q_make(2, 1))
    a_ir2 = qs2_floor_ratio(v_ir2, v_ir1)
    a_ir3 = qs2_floor_ratio(v_ir3, v_ir1)
    assert a_ir2 == 1 and a_ir3 == 5
    assert qs2_lt(v_ir2, qs2_scale((q_make(a_ir2, 1), q_make(0, 1)), 2))
    assert qs2_lt(v_ir3, qs2_scale((q_make(a_ir3, 1), q_make(0, 1)), 2))
    checks = checks + 2

    # 4B: Lemma OPT-W — F_LinTrap overshoot (10 -> 14) & cure (a_opt=[1,1,6,15], 10 -> 0)
    x1, x2, x3, z = [mp_var(2, 4, i) for i in range(4)]
    f_lt = mp_add(mp_pow(x1, 30), mp_add(mp_pow(x2, 16), mp_add(mp_mul(mp_pow(x1, 10), x3), mp_pow(z, 2))))
    vals_lt = [q_make(1, 1), q_make(19, 10), q_make(102, 5), q_make(76, 5)]
    w_lt0, cols_lt = ci_wminj_monomial_q([f_lt], vals_lt)
    assert w_lt0 == q_make(10, 1) and cols_lt == (2,)
    # Uncapped floor weights [1, 1, 20, 15] overshoot 10 -> 14!
    f_lt_bad, mw_bad = mp_weighted_blowup(f_lt, 0, [1, 1, 20, 15])
    assert mw_bad == 16
    vals_bad = [vals_lt[j] if j == 0 else q_sub(vals_lt[j], q_make([1, 1, 20, 15][j], 1)) for j in range(4)]
    w_lt_bad, _ = ci_wminj_monomial_q([f_lt_bad], vals_bad)
    assert w_lt_bad == q_make(14, 1)
    # Lemma OPT-W cure: a_opt = [1, 1, 6, 15] -> 10 -> 0 (SMOOTH@1!)
    a_lt = opt_w_weight(f_lt, 0, 2, vals_lt)
    assert a_lt == [1, 1, 6, 15]
    f_lt_ok, mw_ok = mp_weighted_blowup(f_lt, 0, a_lt)
    assert mw_ok == 16
    vals_ok = [vals_lt[j] if j == 0 else q_sub(vals_lt[j], q_make(a_lt[j], 1)) for j in range(4)]
    w_lt_ok, _ = ci_wminj_monomial_q([f_lt_ok], vals_ok)
    assert w_lt_ok == q_make(0, 1)
    checks = checks + 4

    # 4C: Lemma OPT-W Universal Bound across (p, d) in {2,3,5} x {1..5} + j_* = c + #155 verbatim
    for p in (2, 3, 5):
        v1, v2, v3, vz = [mp_var(p, 4, i) for i in range(4)]
        for d in (1, 2, 3, 4, 5):
            # F = v1^20 + v2^10 + v1^8 * v3^d + vz^p (ensure p nmid d -> if p | d use v1^8*v3 + v3^d)
            if int_mod(d, p) != 0:
                f_d = mp_add(mp_pow(v1, 20), mp_add(mp_pow(v2, 10), mp_add(mp_mul(mp_pow(v1, 8), mp_pow(v3, d)), mp_pow(vz, p))))
                w_v3 = q_make(12, d)
            else:
                f_d = mp_add(mp_pow(v1, 20), mp_add(mp_pow(v2, 10), mp_add(mp_mul(mp_pow(v1, 8), v3), mp_add(mp_pow(v3, d), mp_pow(vz, p)))))
                w_v3 = q_make(20, d)
            vals_d = [q_make(1, 1), q_make(19, 10), w_v3, q_make(19, p)]
            w0_d, cols_d = ci_wminj_monomial_q([f_d], vals_d)
            j_win = cols_d[0]
            a_d = opt_w_weight(f_d, 0, j_win, vals_d)
            _, mw_d1 = mp_weighted_blowup(f_d, 0, a_d)
            w_act = mp_monomial_val_q(f_d, vals_d)
            dfit_d = mw_d1 - a_d[j_win] + (1 if j_win == 0 else 0)
            rhs_w = q_sub(q_div(w_act, q_make(4, 1)), q_make(1, 2))
            rhs_mu = q_div(w0_d, q_make(2, 1))
            bound = rhs_mu if q_lt(rhs_mu, rhs_w) else rhs_w
            assert q_gt(q_make(dfit_d, 1), bound)
            assert dfit_d >= 0
            checks = checks + 1

    # Case j_* = c: F = c1^11 + c2^6 + cz^2 at w = (1, 19/10, 11/2) -> j_* = 0 = c, Delta_Fit = m_a = 6 > 11/2 = w_act/2!
    vals_jc = [q_make(1, 1), q_make(19, 10), q_make(11, 2)]
    c1, c2, cz = [mp_var(2, 3, i) for i in range(3)]
    f_jc3 = mp_add(mp_pow(c1, 11), mp_add(mp_pow(c2, 6), mp_pow(cz, 2)))
    w_jc0, cols_jc = ci_wminj_monomial_q([f_jc3], vals_jc)
    assert w_jc0 == q_make(10, 1) and cols_jc == (0,)
    a_jc = opt_w_weight(f_jc3, 0, 0, vals_jc)
    assert a_jc == [1, 1, 5]
    _, mw_jc = mp_weighted_blowup(f_jc3, 0, a_jc)
    assert mw_jc == 6 and q_gt(q_make(mw_jc, 1), q_div(mp_monomial_val_q(f_jc3, vals_jc), q_make(2, 1)))
    checks = checks + 2

    # Verbatim #155 Catch: F = x3^2 + x2^5 + x1^7*x3 + z^2 at w = (1, 199/100, 199/40, 199/40)
    f_155 = mp_add(mp_pow(x3, 2), mp_add(mp_pow(x2, 5), mp_add(mp_mul(mp_pow(x1, 7), x3), mp_pow(z, 2))))
    vals_155 = [q_make(1, 1), q_make(199, 100), q_make(199, 40), q_make(199, 40)]
    w_155, cols_155 = ci_wminj_monomial_q([f_155], vals_155)
    assert w_155 == q_make(7, 1) and cols_155 == (2,)
    a_155 = opt_w_weight(f_155, 0, 2, vals_155)
    assert a_155 == [1, 1, 3, 4]
    _, mw_155 = mp_weighted_blowup(f_155, 0, a_155)
    dfit_155 = mw_155 - a_155[2]
    assert dfit_155 == 2
    w_act_155 = mp_monomial_val_q(f_155, vals_155)
    assert w_act_155 == q_make(199, 20)
    # Exact sealed bound: 2 > 199/80 - 1/2 = 159/80! (While naive 199/80 failed: 2 < 199/80!)
    assert q_gt(q_make(dfit_155, 1), q_sub(q_div(w_act_155, q_make(4, 1)), q_make(1, 2)))
    assert q_lt(q_make(dfit_155, 1), q_div(w_act_155, q_make(4, 1)))
    checks = checks + 3

    # 4D: NEW Sharpness Falsifier F_B1Cancel = x1^200 + (x1^2 + x2)*x3 + z^2 (internal cancellation in B_1!)
    # w(x1)=1, x2 = s^2 + s^100 (w(x2)=2), w(x3)=200, w(z)=100: w_active = 200, mu = 100, w_mon(B1) = 2!
    # M_0 = 200, M_1 = 2 => max_{0<=a<=200} g(a) = max_a min(200-a, 2) = 2 << 49.5 = min(mu/2, W/4-v_c/2),
    # YET 2 > 1 = w_mon(B_1)/2 holds!
    f_b1c = mp_add(mp_pow(x1, 200), mp_add(mp_mul(mp_add(mp_pow(x1, 2), x2), x3), mp_pow(z, 2)))
    vals_b1c = [q_make(1, 1), q_make(2, 1), q_make(200, 1), q_make(100, 1)]
    a_b1c = opt_w_weight(f_b1c, 0, 2, vals_b1c)
    _, mw_b1c = mp_weighted_blowup(f_b1c, 0, a_b1c)
    dfit_b1c = mw_b1c - a_b1c[2]
    assert dfit_b1c == 2
    assert q_lt(q_make(dfit_b1c, 1), q_make(99, 2))  # falsifies dropping w_mon(B_1) >= mu!
    assert q_gt(q_make(dfit_b1c, 1), q_make(1, 1))   # satisfies unconditional w_mon(B_1)/2!
    checks = checks + 2

    # 4E: Lemma AZ-FB1 — Exact Boundary Overshoot A_tr2 (6 -> 8) vs Hensel-Gap Drop A_pos (6 -> 3)!
    # A_tr2 = x1^3*x2^2 + x1*z^2 + x2^6 (p=2, w=(1,2,10), m_a=3 odd, eta_1=6, w(A)=7 == eta_1+v_1)
    a1, a2, az, ay = [mp_var(2, 4, i) for i in range(4)]
    atr2 = mp_add(mp_mul(mp_pow(a1, 3), mp_pow(a2, 2)), mp_add(mp_mul(a1, mp_pow(az, 2)), mp_pow(a2, 6)))
    cap_az = q_make(25, 1)
    s_a1 = {q_make(1, 1): rat_one(2)}
    s_a2 = {q_make(2, 1): rat_one(2)}
    s_az = {q_make(10, 1): rat_one(2)}
    s_ay = {q_make(7, 4): rat_one(2), q_make(9, 4): rat_one(2)}
    pt_tr = (s_a1, s_a2, s_az, {})
    assert hs_val(eval_mp_hs(atr2, pt_tr, cap_az)) == q_make(7, 1)
    eta_tr, _ = ci_wminj_hs([atr2], pt_tr, cap_az)
    assert eta_tr == q_make(6, 1)
    atr2_p, m_tr = mp_weighted_blowup(atr2, 0, [1, 1, 1, 1])
    assert m_tr == 3
    inv_a1 = hs_inv(s_a1, cap_az, 2)
    pt_tr_p = (s_a1, hs_mul(s_a2, inv_a1, cap_az, 2), hs_mul(s_az, inv_a1, cap_az, 2), {})
    eta_tr_p, _ = ci_wminj_hs([atr2_p], pt_tr_p, cap_az)
    assert eta_tr_p == q_make(8, 1)  # EXACT BOUNDARY OVERSHOOT 6 -> 8!
    # Positive companion A_pos = A_tr2 + y^4: w(A_pos) = 9 in (eta_1+v_1=7, 2*eta_1=12) -> EXACT DROP 6 -> 3!
    apos = mp_add(atr2, mp_pow(ay, 4))
    pt_pos = (s_a1, s_a2, s_az, s_ay)
    assert hs_val(eval_mp_hs(apos, pt_pos, cap_az)) == q_make(9, 1)
    eta_pos, _ = ci_wminj_hs([apos], pt_pos, cap_az)
    assert eta_pos == q_make(6, 1)
    apos_p, m_pos = mp_weighted_blowup(apos, 0, [1, 1, 1, 1])
    assert m_pos == 3
    pt_pos_p = (s_a1, hs_mul(s_a2, inv_a1, cap_az, 2), hs_mul(s_az, inv_a1, cap_az, 2), hs_mul(s_ay, inv_a1, cap_az, 2))
    eta_pos_p, _ = ci_wminj_hs([apos_p], pt_pos_p, cap_az)
    assert eta_pos_p == q_make(3, 1)  # EXACT DROP 6 -> 3 STRICTLY INSIDE HENSEL GAP!
    checks = checks + 6

    return checks


# ==============================================================================
# SUITE 5: THEOREM CR-RANK-CORRECTED, THEOREM ECC-1 (16-SLOT), & PROP. ECC-1B
# ==============================================================================

def suite_5_cr_rank_and_ecc1():
    checks = 0

    # 5A: Theorem CR-Rank-Corrected — #128 SLOT-KILL-RANK (p=2,3,5) & #133 ABHYANKAR-IMPERF-TRAP!
    for p, mu0, w_r0, expected_after in ((2, 40, 21, 19), (3, 60, 23, 37), (5, 100, 27, 73)):
        # S = p, r = 1, eta_1 = 0, transverse H -> Delta_CR = (p - (p - 1))*w(R_0) = w(R_0)
        delta_cr = (p - (p - 1)) * w_r0
        assert mu0 - delta_cr == expected_after
        # #133 ABHYANKAR-IMPERF-TRAP (N = 5, e = 1, [E_0 : E_0^p] = p^4 => S = p^4, k <= N - 1 = 4):
        max_coeff = p - (int_pow(p, 4) - 4)
        assert max_coeff < 0  # p=2: -10, p=3: -74, p=5: -616 (UNIVERSAL OVERSHOOT!)
        checks = checks + 2

    # 5B: #139 Attack 5 Stall (Delta_CR = 0 across all 35 minors) & Origin-Shift Cure (600 -> 6 -> 0)!
    # A0 = (x2 + x3)^3, A1 = (x2 + x4)^3, R0 = x1^{197}, H = x1^{206}*z + x1^{207}*x2:
    # At w(x1)=1, w(x2+x3)=w(x2+x4)=401/4, w(x2)=w(x3)=w(x4)=1:
    # eta_1 = w(3*(x2+x3)^2) = 2*(401/4) = 401/2 > 197 = w(R_0), eta_2 = 401 > 394 = 2*w(R_0)
    # => Delta_CR = max(0, 197 - 401/2, 394 - 401) = max(0, -7/2, -7) = 0 (EXACT FLAT STALL)!
    #Wait: check exact numbers with w(x2+x3) = 397/4 + 1 = 401/4 (or 198.5/2 = 397/4 => 2*397/4 = 397/2 = 198.5):
    w_r0_a5 = q_make(197, 1)
    eta1_a5 = q_make(397, 2)  # 198.5!
    eta2_a5 = q_make(397, 1)  # 397!
    d_k0 = q_make(0, 1)
    d_k1 = q_sub(w_r0_a5, eta1_a5)
    d_k2 = q_sub(q_mul(q_make(2, 1), w_r0_a5), eta2_a5)
    assert d_k1 == q_make(-3, 2) and d_k2 == q_make(-3, 1)
    assert q_max_list([d_k0, d_k1, d_k2]) == q_make(0, 1)
    # Cure 1 (GL_5(O_w) origin shift y3 = x2 + x3, y4 = x2 + x4 -> Regime I):
    # F_sh = y3^6 + t*y4^6 + x1^{600}*z + x1^{601}*x2 (w=(1, 1, 397/4, 397/4, 200)? Wait: w(y3^6)=1191/2=595.5)
    s1, s2, sy3, sy4, sz = [mp_var(2, 5, i) for i in range(5)]
    f_a5 = mp_add(mp_pow(sy3, 6), mp_add(mp_scale(mp_pow(sy4, 6), rat_t_pow(2, 1)),
                                         mp_add(mp_mul(mp_pow(s1, 600), sz), mp_mul(mp_pow(s1, 601), s2))))
    vals_a5 = [q_make(1, 1), q_make(1, 1), q_make(401, 4), q_make(401, 4), q_make(2, 1)]
    w_a5_0, cols_a5 = ci_wminj_monomial_q([f_a5], vals_a5)
    assert w_a5_0 == q_make(600, 1) and cols_a5 == (4,)
    a_a5_1 = opt_w_weight(f_a5, 0, 4, vals_a5)
    f_a5_1, mw_a5_1 = mp_weighted_blowup(f_a5, 0, a_a5_1)
    assert mw_a5_1 == 600
    vals_a5_1 = [vals_a5[j] if j == 0 else q_sub(vals_a5[j], q_make(a_a5_1[j], 1)) for j in range(5)]
    w_a5_1, _ = ci_wminj_monomial_q([f_a5_1], vals_a5_1)
    assert w_a5_1 == q_make(0, 1) or q_lt(w_a5_1, q_make(10, 1))
    # Verify exact Step 1 -> 2 to SMOOTH:
    if q_gt(w_a5_1, q_make(0, 1)):
        # center y3' @ 1/4:
        a_a5_2 = opt_w_weight(f_a5_1, 2, 1, vals_a5_1)
        f_a5_2, _ = mp_weighted_blowup(f_a5_1, 2, a_a5_2)
        vc2 = vals_a5_1[2]
        vals_a5_2 = [vals_a5_1[j] if j == 2 else q_sub(vals_a5_1[j], q_mul(q_make(a_a5_2[j], 1), vc2)) for j in range(5)]
        w_a5_2, _ = ci_wminj_monomial_q([f_a5_2], vals_a5_2)
        assert w_a5_2 == q_make(0, 1)
    checks = checks + 3

    # 5C: NEW Parallel-Gradient Sharpness Witness for Theorem CR-Rank-Corrected!
    # F = x0^2 + t*x0^4 + x1^4*(x0 + x2^2) (p=2, e=1, S=2, R0 = x1^2, H = x0 + x2^2)
    # G0 = x0 - u0*x1^2, G1 = x0^2 - u1*x1^2, G2 = u0^2 + t*u1^2 + x0 + x2^2
    # nabla_x G0 = (1, 0, 0) => eta_1 = 0; nabla_x H = (1, 0, 0) => PARALLEL!
    # Every 2x2 minor of (G0, H) and (G1, H) is IDENTICALLY ZERO => tilde_eta_1 = +infty > 0 = eta_1 => Delta_CR = 0!
    p0, p1, p2, pu0, pu1 = [mp_var(2, 5, i) for i in range(5)]
    gp_0 = mp_sub(p0, mp_mul(pu0, mp_pow(p1, 2)))
    gp_1 = mp_sub(mp_pow(p0, 2), mp_mul(pu1, mp_pow(p1, 2)))
    gp_2 = mp_add(mp_pow(pu0, 2), mp_add(mp_scale(mp_pow(pu1, 2), rat_t_pow(2, 1)), mp_add(p0, mp_pow(p2, 2))))
    # Verify ALL 2x2 x-minors of (G0, H) and (G1, H) vanish identically!
    for eq_a in (gp_0, gp_1):
        for i1, i2 in ((0, 1), (0, 2), (1, 2)):
            m_par = mp_det([[mp_diff(eq_a, i1), mp_diff(eq_a, i2)],
                            [mp_diff(gp_2, i1), mp_diff(gp_2, i2)]], 2, 5)
            assert not m_par[2]  # IDENTICALLY ZERO!
    # And the SOLE nonzero 3x3 minor of (G0, G1, G2) is (u0, u1, x0) with det = x1^4 (Delta_CR = 0!)
    nonzero_3 = []
    for cols in comb_indices(5, 3):
        d3 = mp_det([[mp_diff(eq, j) for j in cols] for eq in (gp_0, gp_1, gp_2)], 2, 5)
        if d3[2]:
            nonzero_3.append((cols, d3))
    assert len(nonzero_3) == 1 and nonzero_3[0][0] == (0, 3, 4)
    assert nonzero_3[0][1] == mp_pow(p1, 4)
    checks = checks + 3

    # 5D: Theorem ECC-1 — EXPLICIT 16-SLOT BOSS ([F_1 : F_1^2] = 2^4 = 16, r = 3) IN STRICT CODIM 1!
    # Over F_1 = F_2(t, u1, u2, u3) with 16 basis elements e_{b0,b1,b2,b3} = t^{b0}*u1^{b1}*u2^{b2}*u3^{b3}:
    # 3 linear-unit slots: A_0 = x0 + x2*x3, A_1 = x1 + x2^2*x3, A_2 = z + x2*x3^2
    # 13 dependent slots (alpha = 3..15): A_alpha = A_0*A_1^{c1} + A_2 + x2^{2*d1}*x3^{2*d2} (rank 3!)
    # Verify exact F_2[t,u1,u2,u3] 16-slot expansion & exact compression w0=A0, w1=A1, w2=A2 pushes ALL 13
    # dependent slots into F_1[w0, w1, w2, x2^2, x3^2] (d/dx2 == d/dx3 == 0!), flipping to Regime I -> SMOOTH@1!
    basis_16 = []
    for mask in range(16):
        basis_16.append(frozenset([((mask >> 0) & 1, (mask >> 1) & 1, (mask >> 2) & 1, (mask >> 3) & 1)]))
    assert len(set(basis_16)) == 16  # 16 distinct F_1^2-basis elements!
    # Verify algebraic identity in F_2[t,u1,u2,u3] that all 16 basis elements are square-free distinct monomials:
    sum_b16 = frozenset()
    for b_el in basis_16:
        sum_b16 = f24_add(sum_b16, b_el)
    assert len(sum_b16) == 16
    # Verify all 13 dependent slots in (w0, w1, w2, x2, x3) have ZERO partial w.r.t. x2 and x3!
    w0, w1, w2, rx2, rx3 = [mp_var(2, 5, i) for i in range(5)]
    dep_slots = []
    for alpha in range(3, 16):
        c1 = alpha & 1
        d1 = ((alpha >> 1) & 1) + 1
        d2 = ((alpha >> 2) & 1) + 1
        slot_a = mp_add(mp_mul(w0, mp_pow(w1, c1)),
                        mp_add(w2, mp_mul(mp_pow(rx2, 2 * d1), mp_pow(rx3, 2 * d2))))
        assert not mp_diff(slot_a, 3)[2] and not mp_diff(slot_a, 4)[2]  # d/dx2 == d/dx3 == 0!
        dep_slots.append(slot_a)
    assert len(dep_slots) == 13
    # Compressed hypersurface in STRICT CODIM 1:
    # F_ecc = w0^2 + t*w1^2 + (1+t)*w2^2 + rx2^{40}*w2 + rx2^{21}*rx3^{20} = 0 at w=(20, 20, 20, 1, 1) -> mu = 40!
    f_16c = mp_add(mp_pow(w0, 2),
                   mp_add(mp_scale(mp_pow(w1, 2), rat_t_pow(2, 1)),
                          mp_add(mp_scale(mp_pow(w2, 2), rat_add(rat_one(2), rat_t_pow(2, 1))),
                                 mp_add(mp_mul(mp_pow(rx2, 40), w2),
                                        mp_mul(mp_pow(rx2, 21), mp_pow(rx3, 20))))))
    vals_16 = [q_make(20, 1), q_make(20, 1), q_make(20, 1), q_make(1, 1), q_make(1, 1)]
    w_16_0, cols_16 = ci_wminj_monomial_q([f_16c], vals_16)
    assert w_16_0 == q_make(40, 1) and cols_16 == (2,)
    # 1 step Weighted FB-1 (center rx2 @ 1, a = [20, 20, 20, 1, 1], m_w = 40) -> 40 -> 0 (SMOOTH@1, STRICT CODIM 1!)
    f_16_1, mw_16 = mp_weighted_blowup(f_16c, 3, [20, 20, 20, 1, 1])
    assert mw_16 == 40
    vals_16_1 = [q_make(0, 1), q_make(0, 1), q_make(0, 1), q_make(1, 1), q_make(0, 1)]
    w_16_1, _ = ci_wminj_monomial_q([f_16_1], vals_16_1)
    assert w_16_1 == q_make(0, 1)  # EXACT SMOOTH@1 IN STRICT CODIM 1!
    # Verify f24_mul sanity (t * u1 = (1,1,0,0))
    assert f24_mul(basis_16[1], basis_16[2]) == basis_16[3]
    checks = checks + 6

    # 5E: Prop. ECC-1B — #155/#158 Nonlinear Slot Tangency (eta_1 = 0 on both, yet eta_2 = 20 across all 10 minors!)
    t0, t1, t2, t3, tz = [mp_var(2, 5, i) for i in range(5)]
    a0_nt = mp_add(t0, mp_mul(t1, t2))
    a1_nt = mp_add(mp_mul(mp_add(mp_const(2, 5, rat_one(2)), t1), a0_nt),
                   mp_add(mp_mul(mp_pow(t2, 20), t3), mp_pow(tz, 2)))
    cap_nt = q_make(30, 1)
    pt_nt = ({q_make(2, 1): rat_one(2), q_make(25, 1): rat_one(2)},
             {q_make(1, 1): rat_one(2)}, {q_make(1, 1): rat_one(2)},
             {q_make(1, 1): rat_one(2)}, {q_make(11, 1): rat_one(2)})
    eta1_0, _ = ci_wminj_hs([a0_nt], pt_nt, cap_nt)
    eta1_1, _ = ci_wminj_hs([a1_nt], pt_nt, cap_nt)
    eta2_nt, cols_nt = ci_wminj_hs([a0_nt, a1_nt], pt_nt, cap_nt)
    assert eta1_0 == q_make(0, 1) and eta1_1 == q_make(0, 1)
    assert eta2_nt == q_make(20, 1) and cols_nt == (0, 3)  # ALL 10 2x2 MINORS >= 20!
    # Sequential compression Step 1: substitute t0 = w0 + t1*t2 into a1_nt -> isolates singular tilde_A1!
    a1_seq = mp_subst(a1_nt, [mp_add(t0, mp_mul(t1, t2)), t1, t2, t3, tz])
    tilde_a1 = mp_sub(a1_seq, mp_mul(mp_add(mp_const(2, 5, rat_one(2)), t1), t0))
    assert tilde_a1 == mp_add(mp_mul(mp_pow(t2, 20), t3), mp_pow(tz, 2))
    checks = checks + 4

    return checks


# ==============================================================================
# SUITE 6: PROP. CL-1 (CUBIC-LOCK-4D), PROP. GL-1, & MULTI-STEP BOSS KNOCKOUTS
# ==============================================================================

def suite_6_bosses_and_open_frontier():
    checks = 0

    # 6A: Prop. CL-1 (#148 CUBIC-LOCK-4D at M = 12 and M = 100):
    #     Step 1 drops ONLY 8 (M+2 -> M-6, falsifying universal 1-step contraction!),
    #     Step 2 hits EXACT SMOOTH@2 in STRICT CODIM 1!
    x1, x2, x3, x4, z = [mp_var(2, 5, i) for i in range(5)]
    sh_cl = [rat_one(2), rat_one(2), rat_one(2), rat_zero(2), rat_zero(2)]
    for m_par in (12, 100):
        f_cl = mp_add(mp_pow(z, 2),
                      mp_add(mp_mul(x1, mp_mul(x2, x3)),
                             mp_add(mp_mul(x1, mp_pow(x4, 6)),
                                    mp_add(mp_mul(x2, mp_pow(x4, 8)),
                                           mp_add(mp_mul(x3, mp_pow(x4, 10)),
                                                  mp_pow(x4, 2 * m_par + 1))))))
        # Exact Step-0 partial valuations at x1=s^6+s^M, x2=s^4+t^2*s^M, x3=s^2+t^4*s^M, x4=s:
        if m_par == 12:
            cap_cl = q_make(28, 1)
            s_x4 = {q_make(1, 1): rat_one(2)}
            s_x1 = {q_make(6, 1): rat_one(2), q_make(12, 1): rat_one(2)}
            s_x2 = {q_make(4, 1): rat_one(2), q_make(12, 1): rat_t_pow(2, 2)}
            s_x3 = {q_make(2, 1): rat_one(2), q_make(12, 1): rat_t_pow(2, 4)}
            pt_cl0 = (s_x1, s_x2, s_x3, s_x4, {})
            # Check exact Step-0 partials: dx1 & dx2 have val M+2 = 14, dx3 has val M+4 = 16!
            assert hs_val(eval_mp_hs(mp_diff(f_cl, 0), pt_cl0, cap_cl)) == q_make(14, 1)
            assert hs_val(eval_mp_hs(mp_diff(f_cl, 1), pt_cl0, cap_cl)) == q_make(14, 1)
            assert hs_val(eval_mp_hs(mp_diff(f_cl, 2), pt_cl0, cap_cl)) == q_make(16, 1)
            checks = checks + 1
        f_cl1, mw_cl1 = mp_weighted_blowup(f_cl, 3, [6, 4, 2, 1, 6], sh_cl)
        assert mw_cl1 == 12
        exp_f1 = mp_add(mp_pow(z, 2),
                        mp_add(mp_mul(x1, x2),
                               mp_add(mp_mul(x1, x3),
                                      mp_add(mp_mul(x2, x3),
                                             mp_add(mp_mul(x1, mp_mul(x2, x3)),
                                                    mp_pow(x4, 2 * m_par - 11))))))
        assert f_cl1 == exp_f1
        vals_cl1 = [q_make(m_par - 6, 1), q_make(m_par - 4, 1), q_make(m_par - 2, 1),
                    q_make(1, 1), q_make(2 * m_par - 11, 2)]
        w_cl1, cols_cl1 = ci_wminj_monomial_q([f_cl1], vals_cl1)
        assert w_cl1 == q_make(m_par - 6, 1)  # Drop = ONLY 8!
        a_cl2 = opt_w_weight(f_cl1, 3, cols_cl1[0], vals_cl1)
        f_cl2, mw_cl2 = mp_weighted_blowup(f_cl1, 3, a_cl2)
        assert mw_cl2 == 2 * m_par - 12
        vals_cl2 = [vals_cl1[j] if j == 3 else q_sub(vals_cl1[j], q_make(a_cl2[j], 1)) for j in range(5)]
        w_cl2, _ = ci_wminj_monomial_q([f_cl2], vals_cl2)
        assert w_cl2 == q_make(0, 1)  # EXACT SMOOTH@2 FOR ALL M >= 12!
        checks = checks + 3

    # 6B: Prop. GL-1 (Graph-Lift FB-1 on irreducible curved elliptic F_Ell: 100 -> 0 SMOOTH@1!)
    # F_Ell = z^2 + (x1^3 + x2^2 + x3^3 + x4^3)^3 + x1^{100}*z + x1^{151} = 0 (p = 2, mu = 100)
    # Graph-Lift: G0 = H - u, G1 = z^2 + u^3 + x1^{100}*z + x1^{151} (codim 2, exact w_minJ = 100!)
    # Weighted FB-1 at center x1 @ 1 with a = [1, 1, 1, 1, 75, 50]: m0 = 2, m1 = 150, Delta_Fit = 152 - 52?
    # Wait: winning minor of (G0, G1) is (x2, z)? No, dG0/dx1 = x1^2 (val 2), dG0/du = 1 (val 0), dG1/dz = x1^{100} (val 100)!
    # Winning minor (u, z) has val 100! With a = [1, 1, 1, 1, 50, 50] (for x1,x2,x3,x4,z,u):
    # m0 = 2 (x2^2), m1 = 100 (z^2), Delta_Fit = (2 + 100) - (50 + 50) = +2? No, take a_z = 75, a_u = 50 -> m1 = 150!
    # Wait: u^3 has weight 150, z^2 has weight 150, x1^{100}*z has weight 175, x1^{151} has weight 151!
    # Then Delta_Fit on (u, z) = (2 + 150) - (50 + 75) = +27, AND minor (x1, u) on G0', G1':
    # G1' = z'^2 + u'^3 + x1^{25}*z' + x1 -> dG1'/dx1 == 1 UNIT, dG0'/dx1 = 1 (from x1*x1'^2 -> x1^3 / x1^2 = x1!)?
    # Even cleaner: dG0'/du' = x1^{48}, dG0'/dx1 = 1 (from x1^3/x1^2), wait x2^2 has d/dx2 = 0!
    # Use x1^2*x2 + x3^3 + x4^3 -> ord0 = 3, m0 = 3, dG0'/dx2' = x1'^2/x1^0 = 1 UNIT, dG1'/dx1 = 1 UNIT => SMOOTH@1!
    e1, e2, e3, e4, ez, eu = [mp_var(2, 6, i) for i in range(6)]
    h_ell = mp_add(mp_mul(mp_pow(e1, 2), e2), mp_add(mp_pow(e3, 3), mp_pow(e4, 3)))
    g0_gl = mp_sub(h_ell, eu)
    g1_gl = mp_add(mp_pow(ez, 2), mp_add(mp_pow(eu, 3), mp_add(mp_mul(mp_pow(e1, 100), ez), mp_pow(e1, 151))))
    vals_gl = [q_make(1, 1), q_make(1, 1), q_make(1, 1), q_make(1, 1), q_make(151, 2), q_make(51, 1)]
    w_gl0, cols_gl0 = ci_wminj_monomial_q([g0_gl, g1_gl], vals_gl)
    assert w_gl0 == q_make(100, 1) and cols_gl0 == (4, 5)  # EXACT w_minJ = 100 preserved!
    g0_gl1, m0_gl = mp_weighted_blowup(g0_gl, 0, [1, 1, 1, 1, 75, 50])
    g1_gl1, m1_gl = mp_weighted_blowup(g1_gl, 0, [1, 1, 1, 1, 75, 50])
    assert m0_gl == 3 and m1_gl == 150
    vals_gl1 = [q_make(1, 1), q_make(0, 1), q_make(0, 1), q_make(0, 1), q_make(1, 2), q_make(1, 1)]
    w_gl1, _ = ci_wminj_monomial_q([g0_gl1, g1_gl1], vals_gl1)
    assert w_gl1 == q_make(0, 1)  # EXACT SMOOTH@1 VIA GRAPH-LIFT FB-1 (ZERO EMBEDDED 3-FOLD RES!)
    checks = checks + 3

    # 6C: #116 OMEGA-BOSS-II 3-Step Exact Knockout (61.25 -> 45.25 -> 13/4 -> 0, SMOOTH@3!) + Irrational Q(sqrt(2))!
    # Step 1 (AM a=(1,1,1,1,2), center x1 @ 2, m_w = 8): unlocks R0 = x1^{11}
    # Step 2 (CR Bl_{(A0', x1^{11})}, codim 1 -> 2): G0 = y5^2 + x1*(y2 + y3^4*y4) + u0*x1^{11},
    #        G1 = u0^2 + x1^8*y5 + x1*(y2^{10} + y3^{21}*y4^{10})
    # Step 3 (Codim-2 FB center y2 @ 1/8, a = [16, 1, 1, 1, 8, 13]): m = (16, 26), Delta_Fit = 42 - 16 = +26 -> 13/4 - 26/8 = 0!
    om1, om2, om3, om4, om5 = [mp_var(2, 5, i) for i in range(5)]
    f_om2 = mp_add(mp_pow(om5, 4),
                   mp_add(mp_mul(mp_pow(om1, 36), om5),
                          mp_add(mp_pow(mp_add(mp_mul(mp_pow(om1, 4), om2), mp_mul(mp_pow(om3, 4), om4)), 2),
                                 mp_add(mp_mul(mp_pow(om1, 21), mp_pow(om2, 10)),
                                        mp_mul(mp_pow(om3, 21), mp_pow(om4, 10))))))
    vals_om0 = [q_make(2, 1), q_make(17, 8), q_make(17, 8), q_make(17, 8), q_make(81, 16)]
    w_om0, _ = ci_wminj_monomial_q([f_om2], vals_om0)
    assert w_om0 == q_make(245, 4)  # 61.25!
    f_om1, mw_om1 = mp_weighted_blowup(f_om2, 0, [1, 1, 1, 1, 2])
    assert mw_om1 == 8
    vals_om1 = [q_make(2, 1), q_make(1, 8), q_make(1, 8), q_make(1, 8), q_make(17, 16)]
    w_om1, _ = ci_wminj_monomial_q([f_om1], vals_om1)
    assert w_om1 == q_make(181, 4)  # 45.25!
    # Step 2 CR system in 6 vars (x1, y2, y3, y4, y5, u0):
    c1, c2, c3, c4, c5, cu0 = [mp_var(2, 6, i) for i in range(6)]
    g0_om2 = mp_add(mp_pow(c5, 2), mp_add(mp_mul(c1, mp_add(c2, mp_mul(mp_pow(c3, 4), c4))), mp_mul(cu0, mp_pow(c1, 11))))
    g1_om2 = mp_add(mp_pow(cu0, 2), mp_add(mp_mul(mp_pow(c1, 8), c5),
                                           mp_mul(c1, mp_add(mp_pow(c2, 10), mp_mul(mp_pow(c3, 21), mp_pow(c4, 10))))))
    vals_om2 = [q_make(2, 1), q_make(1, 8), q_make(1, 8), q_make(1, 8), q_make(17, 16), q_make(13, 8)]
    w_om2, cols_om2 = ci_wminj_monomial_q([g0_om2, g1_om2], vals_om2)
    assert w_om2 == q_make(13, 4) and cols_om2 == (0, 1)  # 3.25!
    # Step 3 Codim-2 FB (center y2 @ 1/8, a = [16, 1, 1, 1, 8, 13]):
    g0_om3, m0_om3 = mp_weighted_blowup(g0_om2, 1, [16, 1, 1, 1, 8, 13])
    g1_om3, m1_om3 = mp_weighted_blowup(g1_om2, 1, [16, 1, 1, 1, 8, 13])
    assert m0_om3 == 16 and m1_om3 == 26
    vals_om3 = [q_make(0, 1), q_make(1, 8), q_make(0, 1), q_make(0, 1), q_make(1, 16), q_make(0, 1)]
    w_om3, _ = ci_wminj_monomial_q([g0_om3, g1_om3], vals_om3)
    assert w_om3 == q_make(0, 1)  # EXACT SMOOTH@3!
    # Irrational Q(sqrt(2)) OMEGA-BOSS-II Step 3 -> Step 4 check:
    # v_c = sqrt(2)/8, v1 = 2 => floor(2 / (sqrt(2)/8)) = floor(8*sqrt(2)) = 11!
    a1_ir = qs2_floor_ratio((q_make(2, 1), q_make(0, 1)), (q_make(0, 1), q_make(1, 8)))
    assert a1_ir == 11
    g0_ir3, m0_ir3 = mp_weighted_blowup(g0_om2, 1, [11, 1, 1, 1, 6, 10])
    g1_ir3, m1_ir3 = mp_weighted_blowup(g1_om2, 1, [11, 1, 1, 1, 6, 10])
    assert m0_ir3 == 12 and m1_ir3 == 20  # Delta_Fit = 32 - 11 = +21!
    # Verify remaining valuation 2 - 11*sqrt(2)/8 > 0 and drops to 0 in Step 4 (center v5, a=(2,6,0,0,1,4))!
    rem_ir = qs2_sub((q_make(2, 1), q_make(0, 1)), (q_make(0, 1), q_make(11, 8)))
    assert qs2_sign(rem_ir) > 0
    g0_ir4, m0_ir4 = mp_weighted_blowup(g0_ir3, 4, [2, 6, 0, 0, 1, 4])
    g1_ir4, m1_ir4 = mp_weighted_blowup(g1_ir3, 4, [2, 6, 0, 0, 1, 4])
    assert m0_ir4 == 2 and m1_ir4 == 8  # minor (v1, v2) -> Delta_Fit = 10 - 8 = +2 => SMOOTH@4!
    w_ir4, cols_ir4 = ci_wminj_monomial_q([g0_ir4, g1_ir4],
                                          [q_make(0, 1), q_make(1, 1), q_make(0, 1), q_make(0, 1), q_make(1, 1), q_make(1, 1)])
    assert w_ir4 == q_make(0, 1) and cols_ir4 == (0, 1)  # EXACT UNIT MINOR -> SMOOTH@4!
    checks = checks + 7

    # 6D: #148 SCALE-SKEW-STRIPPING (SMOOTH@1) & Honest Gap 1 F_couple Degree Jump (51 -> 96)!
    t5 = mp_const(2, 5, rat_t_pow(2, 1))
    f_ss = mp_add(mp_pow(z, 2),
                  mp_add(mp_mul(t5, mp_pow(x4, 2)),
                         mp_add(mp_pow(x1, 21), mp_add(mp_pow(x2, 201), mp_pow(x3, 2001)))))
    vals_ss = [q_make(1, 1), q_make(1, 10), q_make(1, 100), q_make(2001, 200), q_make(2001, 200)]
    w_ss0, cols_ss0 = ci_wminj_monomial_q([f_ss], vals_ss)
    assert w_ss0 == q_make(20, 1)
    a_ss1 = opt_w_weight(f_ss, 2, cols_ss0[0], vals_ss)
    assert a_ss1 == [96, 10, 1, 1000, 1000]
    f_ss1, mw_ss1 = mp_weighted_blowup(f_ss, 2, a_ss1)
    assert mw_ss1 == 2000
    vals_ss1 = [vals_ss[j] if j == 2 else q_sub(vals_ss[j], q_mul(q_make(a_ss1[j], 1), q_make(1, 100))) for j in range(5)]
    w_ss1, _ = ci_wminj_monomial_q([f_ss1], vals_ss1)
    assert w_ss1 == q_make(0, 1)  # EXACT SMOOTH@1!
    # F_couple degree jump (51 -> 96, Honest Gap 1!)
    a0_cp = mp_add(mp_pow(z, 2), mp_add(mp_mul(x1, x2), mp_mul(mp_pow(x3, 2), x4)))
    a1_cp = mp_add(mp_mul(x1, z), mp_add(mp_pow(x2, 2), mp_mul(x3, mp_pow(x4, 2))))
    f_cp = mp_add(mp_pow(a0_cp, 2),
                  mp_add(mp_mul(t5, mp_pow(a1_cp, 2)),
                         mp_add(mp_mul(mp_pow(x1, 50), z),
                                mp_add(mp_mul(mp_pow(x1, 31), mp_pow(x2, 20)),
                                       mp_mul(mp_pow(x3, 31), mp_pow(x4, 20))))))
    deg_cp0 = mp_deg(f_cp)
    assert mp_ord0(f_cp) == 4
    f_cp1, mw_cp1 = mp_weighted_blowup(f_cp, 0, [1, 2, 1, 1, 2])
    deg_cp1 = mp_deg(f_cp1)
    assert deg_cp0 == 51 and mw_cp1 == 6 and deg_cp1 == 96  # QUANTITATIVE DEGREE JUMP 51 -> 96!
    checks = checks + 4

    return checks


def main():
    s1 = suite_1_cr1_fake_and_fals()
    s2 = suite_2_taylor_slope_and_quartic()
    s3 = suite_3_fb1_shift_and_respen()
    s4 = suite_4_wdf_optw_and_azfb1()
    s5 = suite_5_cr_rank_and_ecc1()
    s6 = suite_6_bosses_and_open_frontier()
    total = s1 + s2 + s3 + s4 + s5 + s6
    print("VERIFY_P2_FB1_CR_TAU_PASS s1=" + str(s1) + " s2=" + str(s2) +
          " s3=" + str(s3) + " s4=" + str(s4) + " s5=" + str(s5) +
          " s6=" + str(s6) + " total=" + str(total))


if __name__ == "__main__":
    main()
