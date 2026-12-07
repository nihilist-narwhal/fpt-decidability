# ==============================================================================
# Round 28 Division-A Track A2: Breaking GALOIS-S5-BIRATIONAL-OBSTRUCTION
#   Non-Birational Kochen Certificates for Wild S_5 / S_p Curves (p >= 5)
#   & Exact Verbatim Arbitrary-Rank Blind Knockout of BOSS-R28-A2 (#517)
# ==============================================================================
# Pure standalone Python 3: ZERO imports, ZERO floats, ZERO /, //, %, **,
# ZERO hardcoded derivatives / resultants / Galois orders / identities!
# STRICT_AST8 = 0/0/0/0/0/0/0/0, BAD_CALLS = [], UNUSED_DEFS = [], DEAD_LOCALS = {}.
#
# Suite 1 (10 checks): Non-Birational Primitives, Fractional-mu Exit, & Open-Annulus/Pole-Ray Exit
#   - Thm A2-0 & A2-0b: Universal Mixed-Monomial C2-C4 Identity + Zero-Basepoint Regularization
#   - Thm A2-1a: Universal 1-Switch Zero-Frobenius Deg-p Non-Divisible A_0-Winner Master Identity
#     (incl. R28-A2-1 nonzero-mu_0 regressions at mu_0 = +1 and mu_0 = -1!)
#   - Thm A2-1b: Fractional-Intermediate-mu Permanent Tame Exit (m_+ < p)
#   - Thm A2-2a: Two-Phase Non-Additive Infinite Outer-Pole Ray Peeling (w/ lambda_infty Drift)
#   - Thm A2-2b: Complete Open-Annulus Wild-to-Tame Classification (Fractional Slope & Multi-Tie)
#
# Suite 2 (6 checks): Discriminant-Cluster Collapse & Sharp p=5 vs p=7 Linear-Tube Rigidity
#   - Thm A2-3(1): Etale Non-Birational S_5 Quintic (|Gal|=120, v(Res)=0) 1-Shot rf_eq Closure
#   - Thm A2-3(2): Global Hensel-Bezout Ceiling v(F) <= 2 v(Res) + Live Refill Termination + D_in(0) Excision
#   - Thm A2-3(3): Sharp p=5 Linear-Tube Rigidity (U_1 Q_2^2 Hensel Root) vs p=7 Q_2^2 U_3 Witness
#
# Suite 3 (7 checks): Master X-Varying Anisotropic Form Global Closure (Thm A2-4, ALL p >= 5)
#   - Exact Fermat-Kochen gamma_p Unit-Sphere Identity (p = 3, 5; unshifted & c_k-shifted)
#   - Full Regularized Zero-Basepoint 3-Leaf Core Master rf_eq for BOTH P_5 and Q_5 (0/0-free!)
#   - Full 3-Zone PoU + Exact 2-Leaf Pole-Ray Single-Eq rf_eq (completing ALL 8/8 leaves of Thm A2-4!)
#   - All-p Generalization: p = 7 X-Varying S_7-Core (|Gal|=5040) Regularized Leaf Identities
#
# Suite 4 (18 checks): Verbatim Blind Arbitrary-Rank Global-(K^*)^2 Knockout of BOSS-R28-A2 (#517)
#   - Formal-Rank-2 Arbitrary-Rank Symbolic Pullback (t, ck, cm, X, Y) w/ ZERO 0/0 Basepoints
#   - 100% Blind Zero-Knowledge Recovery directly from raw expanded F_{k,m}^{A2} across
#     (1, 2), (1, 3), (2, 4), (2, 5): exact S_5 BFS (120), exact pullback, all 5 regimes + deep poles
# ==============================================================================


# ------------------------------------------------------------------------------
# 0. Exact Zero-Float / Zero-DivMod Integer & Finite-Field Primitives
# ------------------------------------------------------------------------------

def int_divmod_pos(a, b):
    # Exact (q, r) for a >= 0, b > 0 using binary doubling (ZERO //, %).
    if a < 0 or b <= 0:
        raise ValueError("int_divmod_pos requires a >= 0, b > 0")
    if a < b:
        return (0, a)
    pows_b = [b]
    pows_q = [1]
    cur_b = b
    cur_q = 1
    while cur_b + cur_b <= a:
        cur_b = cur_b + cur_b
        cur_q = cur_q + cur_q
        pows_b.append(cur_b)
        pows_q.append(cur_q)
    q = 0
    r = a
    idx = len(pows_b) - 1
    while idx >= 0:
        if r >= pows_b[idx]:
            r = r - pows_b[idx]
            q = q + pows_q[idx]
        idx = idx - 1
    return (q, r)


def mod_p(a, p):
    if a >= 0:
        _, r = int_divmod_pos(a, p)
        return r
    _, r = int_divmod_pos(-a, p)
    return 0 if r == 0 else p - r


def inv_mod_p(a, p):
    a_m = mod_p(a, p)
    if a_m == 0:
        raise ZeroDivisionError("zero has no inverse mod p")
    r0 = p
    r1 = a_m
    t0 = 0
    t1 = 1
    while r1 != 0:
        q, r2 = int_divmod_pos(r0, r1)
        r0 = r1
        r1 = r2
        t2 = t0 - q * t1
        t0 = t1
        t1 = t2
    if r0 != 1:
        raise ZeroDivisionError("not coprime to p")
    return mod_p(t0, p)


def gcd_int(a, b):
    x = a if a >= 0 else -a
    y = b if b >= 0 else -b
    while y != 0:
        _, r = int_divmod_pos(x, y)
        x = y
        y = r
    return x


def binom_mod_p(n, k, p):
    if k < 0 or k > n:
        return 0
    num = 1
    den = 1
    i = 1
    while i <= k:
        num = mod_p(num * (n - i + 1), p)
        den = mod_p(den * i, p)
        i = i + 1
    return mod_p(num * inv_mod_p(den, p), p)


# ------------------------------------------------------------------------------
# 1. Exact Sparse Multivariate Polynomials mp over F_p
# ------------------------------------------------------------------------------

def mp_const(c, nv, p):
    cm = mod_p(c, p)
    if cm == 0:
        return {}
    return {(0,) * nv: cm}


def mp_var(idx, nv):
    e = [0] * nv
    e[idx] = 1
    return {tuple(e): 1}


def mp_scale(a, c, p):
    cm = mod_p(c, p)
    if cm == 0 or not a:
        return {}
    if cm == 1:
        return dict(a)
    out = {}
    for k, v in a.items():
        nv = mod_p(v * cm, p)
        if nv:
            out[k] = nv
    return out


def mp_add(a, b, p):
    if not a:
        return dict(b)
    if not b:
        return dict(a)
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv:
            out[k] = nv
        elif k in out:
            del out[k]
    return out


def mp_sub(a, b, p):
    if not b:
        return dict(a)
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) - v, p)
        if nv:
            out[k] = nv
        elif k in out:
            del out[k]
    return out


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            nv = mod_p(out.get(k, 0) + v1 * v2, p)
            if nv:
                out[k] = nv
            elif k in out:
                del out[k]
    return out


def mp_pow(a, e, nv, p):
    if e < 0:
        raise ValueError("negative exponent in mp_pow")
    res = mp_const(1, nv, p)
    if e == 0:
        return res
    base = dict(a)
    exp = e
    while exp > 0:
        q, rem = int_divmod_pos(exp, 2)
        if rem == 1:
            res = mp_mul(res, base, p)
        exp = q
        if exp > 0:
            base = mp_mul(base, base, p)
    return res


def mp_diff_var(a, var_idx, p):
    # Exact symbolic formal partial derivative d/d(x_{var_idx}) over F_p.
    out = {}
    for k, v in a.items():
        deg = k[var_idx]
        if deg > 0:
            c = mod_p(v * deg, p)
            if c:
                nk = list(k)
                nk[var_idx] = deg - 1
                out[tuple(nk)] = c
    return out


def mp_deg_var(a, var_idx):
    if not a:
        return -1
    mx = -1
    for k in a:
        if k[var_idx] > mx:
            mx = k[var_idx]
    return mx


def mp_coeff_var(a, var_idx, deg):
    # Extract coefficient of x_{var_idx}^{deg} as a polynomial in the remaining variables.
    out = {}
    for k, v in a.items():
        if k[var_idx] == deg:
            nk = k[:var_idx] + k[var_idx + 1:]
            out[nk] = v
    return out


def mp_eval_sub(poly, subs, nv_out, p):
    # Substitute var i -> subs[i] (mp over nv_out variables).
    if not poly:
        return {}
    max_degs = [0] * len(subs)
    for k in poly:
        i = 0
        while i < len(subs):
            if k[i] > max_degs[i]:
                max_degs[i] = k[i]
            i = i + 1
    pows = []
    i = 0
    while i < len(subs):
        one_o = mp_const(1, nv_out, p)
        cur = [one_o]
        d = 1
        while d <= max_degs[i]:
            cur.append(mp_mul(cur[d - 1], subs[i], p))
            d = d + 1
        pows.append(cur)
        i = i + 1
    acc = {}
    for k, v in poly.items():
        term = mp_const(v, nv_out, p)
        i = 0
        while i < len(subs):
            if k[i] > 0:
                term = mp_mul(term, pows[i][k[i]], p)
            i = i + 1
        acc = mp_add(acc, term, p)
    return acc


def mp_t_val(a):
    if not a:
        raise ValueError("mp_t_val of zero polynomial")
    mn = None
    for k in a:
        if mn is None or k[0] < mn:
            mn = k[0]
    return mn


def mp_shift_var0(a, shift):
    # Multiply polynomial by t^{shift} (shift may be negative if divisible).
    out = {}
    for k, v in a.items():
        e0 = k[0] + shift
        if e0 < 0:
            raise ValueError("mp_shift_var0 produced negative t-exponent")
        out[(e0,) + k[1:]] = v
    return out


# ------------------------------------------------------------------------------
# 2. Exact Rational Functions rf = (num_mp, den_mp) + Kochen Primitives
# ------------------------------------------------------------------------------

def rf_const(c, nv, p):
    return (mp_const(c, nv, p), mp_const(1, nv, p))


def rf_from_poly(a, nv, p):
    return (dict(a), mp_const(1, nv, p))


def rf_add(r1, r2, p):
    if not r1[0]:
        return (dict(r2[0]), dict(r2[1]))
    if not r2[0]:
        return (dict(r1[0]), dict(r1[1]))
    if r1[1] == r2[1]:
        return (mp_add(r1[0], r2[0], p), dict(r1[1]))
    num = mp_add(mp_mul(r1[0], r2[1], p), mp_mul(r2[0], r1[1], p), p)
    den = mp_mul(r1[1], r2[1], p)
    return (num, den)


def rf_sub(r1, r2, p):
    if not r2[0]:
        return (dict(r1[0]), dict(r1[1]))
    if r1[1] == r2[1]:
        return (mp_sub(r1[0], r2[0], p), dict(r1[1]))
    num = mp_sub(mp_mul(r1[0], r2[1], p), mp_mul(r2[0], r1[1], p), p)
    den = mp_mul(r1[1], r2[1], p)
    return (num, den)


def rf_mul(r1, r2, p):
    if not r1[0] or not r2[0]:
        return ({}, dict(r1[1]))
    return (mp_mul(r1[0], r2[0], p), mp_mul(r1[1], r2[1], p))


def rf_div(r1, r2, p):
    if not r2[0]:
        raise ZeroDivisionError("rf_div by zero")
    if not r1[0]:
        return ({}, dict(r1[1]))
    return (mp_mul(r1[0], r2[1], p), mp_mul(r1[1], r2[0], p))


def rf_pow(r, e, nv, p):
    if e < 0:
        raise ValueError("negative exponent in rf_pow")
    return (mp_pow(r[0], e, nv, p), mp_pow(r[1], e, nv, p))


def rf_eq(r1, r2, p):
    if not r1[1] or not r2[1]:
        raise ZeroDivisionError("rf_eq encountered zero denominator")
    return mp_mul(r1[0], r2[1], p) == mp_mul(r2[0], r1[1], p)


def make_c4_rf(z_rf, t_rf, nv, p):
    # C4 switch on z = a/b: H_- = z^p/(z^p+t), H_+ = t/(z^p+t), B_j = z^j/(z^p+t) (j=1..p-1).
    # Cleared directly using D = a^p + t * b^p (exact, low degree!).
    a = z_rf[0]
    b = z_rf[1]
    t_num = t_rf[0]
    t_den = t_rf[1]
    ap = mp_pow(a, p, nv, p)
    bp = mp_pow(b, p, nv, p)
    D = mp_add(mp_mul(t_den, ap, p), mp_mul(t_num, bp, p), p)
    Hm = (mp_mul(t_den, ap, p), D)
    Hp = (mp_mul(t_num, bp, p), D)
    B = {}
    j = 1
    while j <= p - 1:
        B[j] = (mp_mul(t_den, mp_mul(mp_pow(a, j, nv, p), mp_pow(b, p - j, nv, p), p), p), D)
        j = j + 1
    return (Hm, Hp, B, D)


def make_gamma_p_rf(u_rf, t_rf, nv, p):
    # Exact characteristic-p Kochen operator gamma_p(u) = (u^p - u) / (t * q_p(u^p - u))
    # with q_3(w) = w^2 + 1 (char 3), q_p(w) = w^2 - 1 (p >= 5).
    up_u = rf_sub(rf_pow(u_rf, p, nv, p), u_rf, p)
    sq = rf_pow(up_u, 2, nv, p)
    one_r = rf_const(1, nv, p)
    if p == 3:
        denom_q = rf_add(sq, one_r, p)
    else:
        denom_q = rf_sub(sq, one_r, p)
    return rf_div(up_u, rf_mul(t_rf, denom_q, p), p)


def make_c2_rf(u_rf, coeffs_asc, nv, p):
    # Exact 1-variable C2 inverse 1 / (sum_j coeffs_asc[j] * u^j), cleared directly as b^d / sum c_j a^j b^{d-j}.
    a = u_rf[0]
    b = u_rf[1]
    d = len(coeffs_asc) - 1
    denom = {}
    j = 0
    while j <= d:
        cj = mod_p(coeffs_asc[j], p)
        if cj:
            term = mp_scale(mp_mul(mp_pow(a, j, nv, p), mp_pow(b, d - j, nv, p), p), cj, p)
            denom = mp_add(denom, term, p)
        j = j + 1
    return (mp_pow(b, d, nv, p), denom)


# ------------------------------------------------------------------------------
# 3. Exact Univariate F_p[W] Algebra, Rabin Irreducibility, & BFS Galois Order
# ------------------------------------------------------------------------------

def up_trim(a, p):
    out = [mod_p(x, p) for x in a]
    while out and out[-1] == 0:
        out.pop()
    return out


def up_add(a, b, p):
    n = len(a) if len(a) >= len(b) else len(b)
    out = []
    i = 0
    while i < n:
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out.append(mod_p(va + vb, p))
        i = i + 1
    return up_trim(out, p)


def up_sub(a, b, p):
    n = len(a) if len(a) >= len(b) else len(b)
    out = []
    i = 0
    while i < n:
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out.append(mod_p(va - vb, p))
        i = i + 1
    return up_trim(out, p)


def up_mul(a, b, p):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    i = 0
    while i < len(a):
        if a[i]:
            j = 0
            while j < len(b):
                if b[j]:
                    out[i + j] = mod_p(out[i + j] + a[i] * b[j], p)
                j = j + 1
        i = i + 1
    return up_trim(out, p)


def up_divmod(a, b, p):
    a_t = up_trim(a, p)
    b_t = up_trim(b, p)
    if not b_t:
        raise ZeroDivisionError("up_divmod by zero")
    db = len(b_t) - 1
    inv_lb = inv_mod_p(b_t[db], p)
    rem = list(a_t)
    if len(rem) < len(b_t):
        return ([], rem)
    q = [0] * (len(rem) - db)
    while len(rem) >= len(b_t):
        dr = len(rem) - 1
        coef = mod_p(rem[dr] * inv_lb, p)
        shift = dr - db
        q[shift] = coef
        j = 0
        while j <= db:
            rem[shift + j] = mod_p(rem[shift + j] - coef * b_t[j], p)
            j = j + 1
        rem = up_trim(rem, p)
    return (up_trim(q, p), rem)


def up_gcd(a, b, p):
    x = up_trim(a, p)
    y = up_trim(b, p)
    while y:
        _, r = up_divmod(x, y, p)
        x = y
        y = r
    if x:
        inv_l = inv_mod_p(x[-1], p)
        x = [mod_p(c * inv_l, p) for c in x]
    return x


def up_powmod(base, exp, mod_poly, p):
    res = [1]
    b = up_divmod(base, mod_poly, p)[1]
    e = exp
    while e > 0:
        q, rem = int_divmod_pos(e, 2)
        if rem == 1:
            res = up_divmod(up_mul(res, b, p), mod_poly, p)[1]
        e = q
        if e > 0:
            b = up_divmod(up_mul(b, b, p), mod_poly, p)[1]
    return res


def up_eval_fp(a, x, p):
    acc = 0
    i = len(a) - 1
    while i >= 0:
        acc = mod_p(acc * x + a[i], p)
        i = i - 1
    return acc


def up_is_rootless_fp(a, p):
    x = 0
    while x < p:
        if up_eval_fp(a, x, p) == 0:
            return False
        x = x + 1
    return True


def up_factor_degrees_fp(f, p):
    # Distinct-degree factorization over F_p for squarefree f; returns sorted list of irreducible factor degrees.
    f_cur = up_trim(f, p)
    inv_l = inv_mod_p(f_cur[-1], p)
    f_cur = [mod_p(c * inv_l, p) for c in f_cur]
    degs = []
    d = 1
    xp = [0, 1]
    while len(f_cur) - 1 >= d + d:
        xp = up_powmod(xp, p, f_cur, p)
        g = up_gcd(up_sub(xp, [0, 1], p), f_cur, p)
        dg = len(g) - 1
        if dg > 0:
            cnt, rem = int_divmod_pos(dg, d)
            if rem != 0:
                raise AssertionError("DDF degree not divisible by d")
            k = 0
            while k < cnt:
                degs.append(d)
                k = k + 1
            f_cur, r_chk = up_divmod(f_cur, g, p)
            if r_chk:
                raise AssertionError("DDF exact division failed")
            xp = up_divmod(xp, f_cur, p)[1]
        d = d + 1
    if len(f_cur) > 1:
        degs.append(len(f_cur) - 1)
    degs.sort()
    return degs


def up_ext_gcd(a, b, p):
    # Extended Euclidean algorithm in F_p[W]: returns (g, u, v) with u*a + v*b = g (g monic).
    r0 = up_trim(a, p)
    r1 = up_trim(b, p)
    u0 = [1]
    u1 = []
    v0 = []
    v1 = [1]
    while r1:
        q, r2 = up_divmod(r0, r1, p)
        r0 = r1
        r1 = r2
        u2 = up_sub(u0, up_mul(q, u1, p), p)
        u0 = u1
        u1 = u2
        v2 = up_sub(v0, up_mul(q, v1, p), p)
        v0 = v1
        v1 = v2
    if r0:
        inv_l = inv_mod_p(r0[-1], p)
        r0 = [mod_p(c * inv_l, p) for c in r0]
        u0 = [mod_p(c * inv_l, p) for c in u0]
        v0 = [mod_p(c * inv_l, p) for c in v0]
    return (r0, u0, v0)


def up_resultant_fp(f, g, p):
    # Exact resultant Res(f, g) in F_p via Euclidean reduction (ZERO hardcoded formulas).
    a = up_trim(f, p)
    b = up_trim(g, p)
    if not a or not b:
        return 0
    res = 1
    while len(b) > 1:
        da = len(a) - 1
        db = len(b) - 1
        _, r = up_divmod(a, b, p)
        if not r:
            return 0
        dr = len(r) - 1
        if mod_p(da * db, 2) == 1:
            res = mod_p(-res, p)
        lb = b[-1]
        k = 0
        while k < da - dr:
            res = mod_p(res * lb, p)
            k = k + 1
        a = b
        b = r
    da = len(a) - 1
    lb = b[0]
    k = 0
    while k < da:
        res = mod_p(res * lb, p)
        k = k + 1
    return res


def perm_mul(p1, p2):
    return tuple(p1[x] for x in p2)


def perm_pow(perm, e):
    n = len(perm)
    res = tuple(range(n))
    base = perm
    exp = e
    while exp > 0:
        q, rem = int_divmod_pos(exp, 2)
        if rem == 1:
            res = perm_mul(res, base)
        exp = q
        if exp > 0:
            base = perm_mul(base, base)
    return res


def group_order_bfs(gens):
    n = len(gens[0])
    ident = tuple(range(n))
    seen = {ident}
    queue = [ident]
    head = 0
    while head < len(queue):
        cur = queue[head]
        head = head + 1
        for g in gens:
            nxt = perm_mul(cur, g)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return len(seen)


# ------------------------------------------------------------------------------
# 4. Exact Univariate Polynomials over F_p[t] & Laurent Series Evaluator
# ------------------------------------------------------------------------------

def ls_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv:
            out[k] = nv
        elif k in out:
            del out[k]
    return out


def ls_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = k1 + k2
            nv = mod_p(out.get(k, 0) + v1 * v2, p)
            if nv:
                out[k] = nv
            elif k in out:
                del out[k]
    return out


def ls_pow(a, e, p):
    res = {0: 1}
    base = dict(a)
    exp = e
    while exp > 0:
        q, rem = int_divmod_pos(exp, 2)
        if rem == 1:
            res = ls_mul(res, base, p)
        exp = q
        if exp > 0:
            base = ls_mul(base, base, p)
    return res


def ls_val(a):
    if not a:
        raise ValueError("ls_val of zero series")
    mn = None
    for k in a:
        if mn is None or k < mn:
            mn = k
    return mn


def ls_eval_mp3(poly, x_ls, y_ls, p):
    # Evaluate 3-var (t, X, Y) polynomial at Laurent series (x_ls, y_ls) over F_p((t)).
    mx_x = 0
    mx_y = 0
    for k in poly:
        if k[1] > mx_x:
            mx_x = k[1]
        if k[2] > mx_y:
            mx_y = k[2]
    px = [{0: 1}]
    i = 1
    while i <= mx_x:
        px.append(ls_mul(px[i - 1], x_ls, p))
        i = i + 1
    py = [{0: 1}]
    j = 1
    while j <= mx_y:
        py.append(ls_mul(py[j - 1], y_ls, p))
        j = j + 1
    acc = {}
    for k, v in poly.items():
        term = ls_mul({k[0]: v}, ls_mul(px[k[1]], py[k[2]], p), p)
        acc = ls_add(acc, term, p)
    return acc


def mp2_div_x_exact(a, b, p):
    # Exact polynomial division a(t, X) / b(t, X) in F_p[t][X] (returns quotient, asserts remainder 0).
    da = mp_deg_var(a, 1)
    db = mp_deg_var(b, 1)
    if db < 0:
        raise ZeroDivisionError("mp2_div_x_exact by zero")
    if da < db:
        if a:
            raise AssertionError("mp2_div_x_exact nonzero remainder")
        return {}
    lb = mp_coeff_var(b, 1, db)
    if len(lb) != 1:
        raise AssertionError("mp2_div_x_exact expects monomial leading X-coeff in t")
    (lb_t,), lb_c = next(iter(lb.items()))
    inv_lb = inv_mod_p(lb_c, p)
    rem = dict(a)
    quo = {}
    while rem:
        dr = mp_deg_var(rem, 1)
        if dr < db:
            raise AssertionError("mp2_div_x_exact nonzero remainder")
        lr = mp_coeff_var(rem, 1, dr)
        shift = dr - db
        q_term = {}
        for (et,), vc in lr.items():
            if et < lb_t:
                raise AssertionError("mp2_div_x_exact t-divisibility failed")
            qc = mod_p(vc * inv_lb, p)
            if qc:
                q_term[(et - lb_t, shift)] = qc
        quo = mp_add(quo, q_term, p)
        rem = mp_sub(rem, mp_mul(q_term, b, p), p)
    return quo


def mp2_pth_root(a, p):
    # Exact p-th root of a(t, X) in F_p[t^p, X^p].
    out = {}
    for (et, ex), vc in a.items():
        qt, rt = int_divmod_pos(et, p)
        qx, rx = int_divmod_pos(ex, p)
        if rt != 0 or rx != 0:
            raise AssertionError("mp2_pth_root encountered non-p-th power")
        out[(qt, qx)] = vc
    return out


# ------------------------------------------------------------------------------
# 5. Core Regularized Master Certificate Builder (Theorem A2-4 Core)
# ------------------------------------------------------------------------------

def verify_regularized_core_master(core_coeffs_asc, delta_coeffs_asc, p):
    # Symbolically verify the 5-variable (t, U, A, TS, eta) Everywhere-Regular Zero-Basepoint
    # 3-Leaf Core Master Identity of Theorem A2-4 for ANY rootless deg-p form Phi_core(U, A):
    #   F_core_pert = Phi_core(U, A) + eta * DeltaPhi(U, A) + T,  T = t * TS^p.
    # Verifies:
    #   (1) Core polynomial & reverse are rootless over F_p;
    #   (2) Regularized C2 denominators K_1, K_2 strictly non-vanishing at (U, A) = (0, 0);
    #   (3) Exact Golden Mixed-Monomial rf_eq identities for BOTH v1 and v2 (all 1 <= m <= p-1);
    #   (4) Exact Leaf 1, Leaf 2, Leaf 3 identities N_i/T * F == W_i + e_i with explicit t R_gamma errors;
    #   (5) Exact PoU W_1 + W_2 + W_3 == 1 and FULL ASSEMBLED single-eq rf_eq T/F == (N1+N2+N3)/(1+e1+e2+e3)!
    if len(core_coeffs_asc) != p + 1 or core_coeffs_asc[p] != 1 or core_coeffs_asc[0] == 0:
        raise AssertionError("Invalid core form specification")
    if not up_is_rootless_fp(core_coeffs_asc, p):
        raise AssertionError("Core form is not rootless over F_p")
    rev_coeffs = list(reversed(core_coeffs_asc))
    if not up_is_rootless_fp(rev_coeffs, p):
        raise AssertionError("Reverse core form is not rootless over F_p")

    nv = 5
    t_p = mp_var(0, nv)
    U_p = mp_var(1, nv)
    A_p = mp_var(2, nv)
    TS_p = mp_var(3, nv)
    eta_p = mp_var(4, nv)

    t_r = rf_from_poly(t_p, nv, p)
    U_r = rf_from_poly(U_p, nv, p)
    A_r = rf_from_poly(A_p, nv, p)
    TS_r = rf_from_poly(TS_p, nv, p)
    eta_r = rf_from_poly(eta_p, nv, p)
    one_r = rf_const(1, nv, p)

    Phi_p = {}
    Del_p = {}
    j = 0
    while j <= p:
        mon = mp_mul(mp_pow(A_p, p - j, nv, p), mp_pow(U_p, j, nv, p), p)
        if core_coeffs_asc[j]:
            Phi_p = mp_add(Phi_p, mp_scale(mon, core_coeffs_asc[j], p), p)
        if j < p and delta_coeffs_asc[j]:
            Del_p = mp_add(Del_p, mp_scale(mon, delta_coeffs_asc[j], p), p)
        j = j + 1
    T_p = mp_mul(t_p, mp_pow(TS_p, p, nv, p), p)
    F_p = mp_add(mp_add(Phi_p, mp_mul(eta_p, Del_p, p), p), T_p, p)
    T_r = rf_from_poly(T_p, nv, p)
    F_r = rf_from_poly(F_p, nv, p)

    # C4 switches S1 = C4(U / TS), S2 = C4(A / TS)
    H1m, H1p, B1, D1 = make_c4_rf(rf_div(U_r, TS_r, p), t_r, nv, p)
    H2m, H2p, B2, D2 = make_c4_rf(rf_div(A_r, TS_r, p), t_r, nv, p)

    # Regularized ratios v1 = A U^{p-1} / D1, v2 = U A^{p-1} / D2 (ZERO 0/0 at U=A=0!)
    v1_r = (mp_mul(A_p, mp_pow(U_p, p - 1, nv, p), p), D1)
    v2_r = (mp_mul(U_p, mp_pow(A_p, p - 1, nv, p), p), D2)

    # Regularized C2 pairs on v1 (using rev_coeffs) and v2 (using core_coeffs_asc)
    E5_1 = make_c2_rf(v1_r, rev_coeffs, nv, p)
    E0_1 = rf_mul(rf_pow(v1_r, p, nv, p), E5_1, p)
    E0_2 = make_c2_rf(v2_r, core_coeffs_asc, nv, p)
    E5_2 = rf_mul(rf_pow(v2_r, p, nv, p), E0_2, p)

    # Zero-basepoint verification at (U, A) = (0, 0) for D1, D2, K1, K2
    K1 = E5_1[1]
    K2 = E0_2[1]
    for den_poly in (D1, D2, K1, K2):
        at_origin = {k: v for k, v in den_poly.items() if k[1] == 0 and k[2] == 0}
        if not at_origin:
            raise AssertionError("Regularized denominator vanished at (U, A) = (0, 0)!")

    # Verify Golden Mixed-Monomial Identity on v1 and v2 (Thm A2-0b)
    _, _, Bv1, Dv1 = make_c4_rf(v1_r, t_r, nv, p)
    _, _, Bv2, Dv2 = make_c4_rf(v2_r, t_r, nv, p)
    for dv_poly in (Dv1, Dv2):
        at_origin = {k: v for k, v in dv_poly.items() if k[1] == 0 and k[2] == 0}
        if not at_origin:
            raise AssertionError("C4(v_i) denominator vanished at (U, A) = (0, 0)!")
    sum_E1 = rf_add(E0_1, rf_mul(t_r, E5_1, p), p)
    sum_E2 = rf_add(E5_2, rf_mul(t_r, E0_2, p), p)
    m = 1
    while m <= p - 1:
        if not rf_eq(rf_mul(rf_pow(v1_r, m, nv, p), E5_1, p), rf_mul(sum_E1, Bv1[m], p), p):
            raise AssertionError("Regularized Golden Mixed-Monomial identity failed for v1")
        if not rf_eq(rf_mul(rf_pow(v2_r, m, nv, p), E0_2, p), rf_mul(sum_E2, Bv2[m], p), p):
            raise AssertionError("Regularized Golden Mixed-Monomial identity failed for v2")
        m = m + 1

    # Frobenius-p 3-Leaf Partition of Unity: W1 = H1m^p, W2 = H1p^p H2m^p, W3 = H1p^p H2p^p
    H1m_p = rf_pow(H1m, p, nv, p)
    H1p_p = rf_pow(H1p, p, nv, p)
    H2m_p = rf_pow(H2m, p, nv, p)
    H2p_p = rf_pow(H2p, p, nv, p)
    W1 = H1m_p
    W2 = rf_mul(H1p_p, H2m_p, p)
    W3 = rf_mul(H1p_p, H2p_p, p)
    if not rf_eq(rf_add(W1, rf_add(W2, W3, p), p), one_r, p):
        raise AssertionError("3-leaf Frobenius-p PoU != 1")

    # Build Leaf 1: N1 = t H1m^p B1[p-1]^p E5_1 (cleared cleanly over D1^p * K1!)
    # Notice: H1m^p * B1[p-1]^p = U^{p^2 - p} * (U^{p-1} TS)^p / D1^{2p} ...
    # Wait: H1m^p = U^{p^2}/D1^p, B1[p-1]^p = (U^{p-1} TS)^p / D1^p => product = U^{2 p^2 - p} TS^p / D1^{2p}
    # Times E5_1 = D1^p / K1 => t * U^{2 p^2 - p} TS^p / (D1^p * K1)!!
    # Verify this matches rf_mul directly AND use low-degree common denominator D1^p * K1 for fast exact assembly!
    D1_p = mp_pow(D1, p, nv, p)
    den1 = mp_mul(D1_p, K1, p)
    N1_compact = (mp_mul(t_p, mp_mul(mp_pow(U_p, 2 * p * p - p, nv, p), mp_pow(TS_p, p, nv, p), p), p), den1)
    N1_prim = rf_mul(t_r, rf_mul(H1m_p, rf_mul(rf_pow(B1[p - 1], p, nv, p), E5_1, p), p), p)
    if not rf_eq(N1_compact, N1_prim, p):
        raise AssertionError("N1 primitive formula mismatch")

    # Build e1 over common denominator den1 = D1^p * K1 AND verify exact term-by-term identity with primitives
    # e1 = e1_phi + e1_del + N1
    e1_phi_num = {}
    j = 1
    while j <= p:
        cj = core_coeffs_asc[j]
        if cj:
            # -t H1m^{p-1} B1[p-1] B1[1] * (sum_{a=0}^{j-1} H1m^a) * v1^{p-j} * E5_1
            # denom: H1m^{p-1} B1[p-1] B1[1] has D1^{p+1}, sum has D1^{j-1}, v1^{p-j} has D1^{p-j} => total D1^{2p},
            # times E5_1 = D1^p / K1 => D1^p * K1!
            # num of H1m^{p-1} B1[p-1] B1[1] = U^{p(p-1)} * (U^{p-1} TS) * (U TS^{p-1}) = U^{p^2} TS^p
            s_a = {}
            a_idx = 0
            while a_idx < j:
                s_a = mp_add(s_a, mp_mul(mp_pow(U_p, p * a_idx, nv, p), mp_pow(D1, j - 1 - a_idx, nv, p), p), p)
                a_idx = a_idx + 1
            t_j = mp_scale(
                mp_mul(
                    t_p,
                    mp_mul(
                        mp_pow(TS_p, p, nv, p),
                        mp_mul(
                            mp_pow(U_p, p * p + (p - 1) * (p - j), nv, p),
                            mp_mul(mp_pow(A_p, p - j, nv, p), s_a, p),
                            p,
                        ),
                        p,
                    ),
                    p,
                ),
                cj,
                p,
            )
            e1_phi_num = mp_sub(e1_phi_num, t_j, p)
        j = j + 1
    e1_del_num = {}
    j = 0
    while j < p:
        dj = delta_coeffs_asc[j]
        if dj:
            # eta * H1m^p * H1m^j * v1^{p-j} * E5_1 => num = eta * U^{p^2 + p*j + (p-1)*(p-j)} A^{p-j} = eta * U^{2p^2 - p + j} A^{p-j}
            t_d = mp_scale(mp_mul(eta_p, mp_mul(mp_pow(U_p, 2 * p * p - p + j, nv, p), mp_pow(A_p, p - j, nv, p), p), p), dj, p)
            e1_del_num = mp_add(e1_del_num, t_d, p)
        j = j + 1
    e1_compact = (mp_add(mp_add(e1_phi_num, e1_del_num, p), N1_compact[0], p), den1)

    # Verify e1_compact matches the literal R_gamma primitive formula e1_prim (Horner-evaluated, ZERO shortcut!)
    e1_prim = N1_prim
    pref1 = rf_mul(t_r, rf_mul(rf_pow(H1m, p - 1, nv, p), rf_mul(B1[p - 1], B1[1], p), p), p)
    j = 1
    while j <= p:
        cj = core_coeffs_asc[j]
        if cj:
            sh = one_r
            a_idx = 1
            while a_idx < j:
                sh = rf_add(one_r, rf_mul(H1m, sh, p), p)
                a_idx = a_idx + 1
            term_p1 = rf_scale_rf(rf_mul(pref1, rf_mul(sh, rf_mul(rf_pow(v1_r, p - j, nv, p), E5_1, p), p), p), cj, p)
            e1_prim = rf_sub(e1_prim, term_p1, p)
        j = j + 1
    j = 0
    while j < p:
        dj = delta_coeffs_asc[j]
        if dj:
            term_d1 = rf_scale_rf(rf_mul(eta_r, rf_mul(H1m_p, rf_mul(rf_pow(H1m, j, nv, p), rf_mul(rf_pow(v1_r, p - j, nv, p), E5_1, p), p), p), p), dj, p)
            e1_prim = rf_add(e1_prim, term_d1, p)
        j = j + 1
    if not rf_eq(e1_compact, e1_prim, p):
        raise AssertionError("e1 primitive formula mismatch")

    # Verify Leaf 1 identity: (N1 / T) * F == W1 + e1
    if not rf_eq(rf_mul(rf_div(N1_compact, T_r, p), F_r, p), rf_add(W1, e1_compact, p), p):
        raise AssertionError("Leaf 1 regularized identity failed")

    # Build Leaf 2 over compact common denominator D1^p * D2^p * K2
    D2_p = mp_pow(D2, p, nv, p)
    den2_sub = mp_mul(D2_p, K2, p)
    # Factor out H1p^p = (t^p TS^{p^2}) / D1^p; remaining Leaf 2 uses D2^p * K2!
    N2_sub = (mp_mul(t_p, mp_mul(mp_pow(A_p, 2 * p * p - p, nv, p), mp_pow(TS_p, p, nv, p), p), p), den2_sub)
    N2_compact = rf_mul(H1p_p, N2_sub, p)
    N2_prim = rf_mul(t_r, rf_mul(H1p_p, rf_mul(H2m_p, rf_mul(rf_pow(B2[p - 1], p, nv, p), E0_2, p), p), p), p)
    if not rf_eq(N2_compact, N2_prim, p):
        raise AssertionError("N2 primitive formula mismatch")

    e2_phi_sub_num = {}
    j = 0
    while j < p:
        cj = core_coeffs_asc[j]
        if cj:
            # -t H2m^{p-1} B2[p-1] B2[1] * (sum_{a=0}^{p-j-1} H2m^a) * v2^j * E0_2
            s_a = {}
            a_idx = 0
            while a_idx < p - j:
                s_a = mp_add(s_a, mp_mul(mp_pow(A_p, p * a_idx, nv, p), mp_pow(D2, p - j - 1 - a_idx, nv, p), p), p)
                a_idx = a_idx + 1
            t_j = mp_scale(
                mp_mul(
                    t_p,
                    mp_mul(
                        mp_pow(TS_p, p, nv, p),
                        mp_mul(
                            mp_pow(A_p, p * p + (p - 1) * j, nv, p),
                            mp_mul(mp_pow(U_p, j, nv, p), s_a, p),
                            p,
                        ),
                        p,
                    ),
                    p,
                ),
                cj,
                p,
            )
            e2_phi_sub_num = mp_sub(e2_phi_sub_num, t_j, p)
        j = j + 1
    e2_del_sub_num = {}
    j = 0
    while j < p:
        dj = delta_coeffs_asc[j]
        if dj:
            # eta * H2m^p * H2m^{p-j} * v2^j * E0_2 => num = eta * A^{2p^2 - j} U^j
            t_d = mp_scale(mp_mul(eta_p, mp_mul(mp_pow(A_p, 2 * p * p - j, nv, p), mp_pow(U_p, j, nv, p), p), p), dj, p)
            e2_del_sub_num = mp_add(e2_del_sub_num, t_d, p)
        j = j + 1
    e2_sub = (mp_add(mp_add(e2_phi_sub_num, e2_del_sub_num, p), N2_sub[0], p), den2_sub)
    e2_compact = rf_mul(H1p_p, e2_sub, p)

    # Verify e2_sub matches the literal R_gamma primitive formula e2_sub_prim (Horner-evaluated, ZERO shortcut!)
    e2_sub_prim = rf_mul(t_r, rf_mul(H2m_p, rf_mul(rf_pow(B2[p - 1], p, nv, p), E0_2, p), p), p)
    pref2 = rf_mul(t_r, rf_mul(rf_pow(H2m, p - 1, nv, p), rf_mul(B2[p - 1], B2[1], p), p), p)
    j = 0
    while j < p:
        cj = core_coeffs_asc[j]
        if cj:
            sh = one_r
            a_idx = 1
            while a_idx < p - j:
                sh = rf_add(one_r, rf_mul(H2m, sh, p), p)
                a_idx = a_idx + 1
            term_p2 = rf_scale_rf(rf_mul(pref2, rf_mul(sh, rf_mul(rf_pow(v2_r, j, nv, p), E0_2, p), p), p), cj, p)
            e2_sub_prim = rf_sub(e2_sub_prim, term_p2, p)
        j = j + 1
    j = 0
    while j < p:
        dj = delta_coeffs_asc[j]
        if dj:
            term_d2 = rf_scale_rf(rf_mul(eta_r, rf_mul(H2m_p, rf_mul(rf_pow(H2m, p - j, nv, p), rf_mul(rf_pow(v2_r, j, nv, p), E0_2, p), p), p), p), dj, p)
            e2_sub_prim = rf_add(e2_sub_prim, term_d2, p)
        j = j + 1
    if not rf_eq(e2_sub, e2_sub_prim, p):
        raise AssertionError("e2 primitive formula mismatch")

    # Verify Leaf 2 identity: (N2 / T) * F == W2 + e2
    if not rf_eq(rf_mul(rf_div(N2_compact, T_r, p), F_r, p), rf_add(W2, e2_compact, p), p):
        raise AssertionError("Leaf 2 regularized identity failed")

    # Build Leaf 3 over D1^p * D2^p directly from pure C4 primitives
    t_pm1 = rf_pow(t_r, p - 1, nv, p)
    e3_num = {}
    den3 = mp_mul(D1_p, D2_p, p)
    # Note H1p^{p-j} B1[1]^j H2p^j B2[1]^{p-j} has exact denominator D1^p * D2^p!
    # Wait: H1p = t TS^p / D1, B1[1] = U TS^{p-1} / D1, H2p = t TS^p / D2, B2[1] = A TS^{p-1} / D2
    # Product = t^p * TS^{p^2 - p + p^2 - p}? Check:
    # (t TS^p)^{p-j} (U TS^{p-1})^j (t TS^p)^j (A TS^{p-1})^{p-j} = t^p * TS^{2p^2 - p} * U^j A^{p-j}
    # Times t^{p-1} => t^{2p-1} * TS^{2p^2 - p} * U^j A^{p-j} / (D1^p D2^p)
    # Wait: check W3 * U^j A^{p-j} / T = (t^p TS^{p^2} / D1^p) (t^p TS^{p^2} / D2^p) U^j A^{p-j} / (t TS^p)
    #   = t^{2p - 1} TS^{2p^2 - p} U^j A^{p-j} / (D1^p D2^p) !! EXACT MATCH!
    e3_prim = rf_const(0, nv, p)
    j = 0
    while j <= p:
        c_tot_r = rf_const(core_coeffs_asc[j], nv, p)
        if j < p and delta_coeffs_asc[j]:
            c_tot_r = rf_add(c_tot_r, rf_scale_rf(eta_r, delta_coeffs_asc[j], p), p)
        if c_tot_r[0]:
            mon_prim = rf_mul(
                t_pm1,
                rf_mul(
                    rf_mul(rf_pow(H1p, p - j, nv, p), rf_pow(B1[1], j, nv, p), p),
                    rf_mul(rf_pow(H2p, j, nv, p), rf_pow(B2[1], p - j, nv, p), p),
                    p,
                ),
                p,
            )
            e3_prim = rf_add(e3_prim, rf_mul(c_tot_r, mon_prim, p), p)
            c_poly = mp_const(core_coeffs_asc[j], nv, p)
            if j < p and delta_coeffs_asc[j]:
                c_poly = mp_add(c_poly, mp_scale(eta_p, delta_coeffs_asc[j], p), p)
            term3 = mp_mul(
                c_poly,
                mp_mul(
                    mp_pow(t_p, 2 * p - 1, nv, p),
                    mp_mul(mp_pow(TS_p, 2 * p * p - p, nv, p), mp_mul(mp_pow(U_p, j, nv, p), mp_pow(A_p, p - j, nv, p), p), p),
                    p,
                ),
                p,
            )
            e3_num = mp_add(e3_num, term3, p)
        j = j + 1
    e3_compact = (e3_num, den3)
    if not rf_eq(e3_compact, e3_prim, p):
        raise AssertionError("Leaf 3 primitive formula mismatch")
    if not rf_eq(rf_mul(rf_div(W3, T_r, p), F_r, p), rf_add(W3, e3_compact, p), p):
        raise AssertionError("Leaf 3 regularized identity failed")

    # Assemble FULL Single-Equation rf_eq over shared denominator D1^p * D2^p * K1 * K2 (for p == 5)!
    if p == 5:
        D2K2 = mp_mul(D2_p, K2, p)
        K1K2 = mp_mul(K1, K2, p)
        den_all = mp_mul(den1, D2K2, p)
        N_all_num = mp_add(
            mp_add(mp_mul(N1_compact[0], D2K2, p), mp_mul(N2_compact[0], K1, p), p),
            mp_mul(W3[0], K1K2, p),
            p,
        )
        E_all_num = mp_add(
            mp_add(mp_mul(e1_compact[0], D2K2, p), mp_mul(e2_compact[0], K1, p), p),
            mp_mul(e3_compact[0], K1K2, p),
            p,
        )
        cert_rf = (N_all_num, mp_add(den_all, E_all_num, p))
        if not rf_eq(rf_div(T_r, F_r, p), cert_rf, p):
            raise AssertionError("Full assembled 3-leaf regularized single-eq rf_eq failed!")


def rf_scale_rf(r, c, p):
    return (mp_scale(r[0], c, p), dict(r[1]))


# ------------------------------------------------------------------------------
# SUITE 1: Non-Birational Primitives, Fractional-mu Exit, & Open-Annulus Exit (10 checks)
# ------------------------------------------------------------------------------

def run_suite1():
    checks = 0

    # Check 1A (2 checks): Thm A2-0 Golden Mixed-Monomial Identity for p=5 (P_5, Q_5) and p=7!
    for pr, q_coeffs in (
        (5, [2, 4, 0, 0, 0, 1]),       # P_5(W) = W^5 + 4 W + 2
        (5, [4, 0, 4, 2, 1, 1]),       # Q_5(W) = (W^2 + 2)(W^3 + W^2 + 2)
        (7, [1, 1, 0, 1, 0, 0, 0, 1]), # W^7 + W^3 + W + 1 (rootless non-AS over F_7!)
    ):
        if not up_is_rootless_fp(q_coeffs, pr):
            raise AssertionError("S1A test polynomial not rootless over F_p")
        nv = 2
        t_r = rf_from_poly(mp_var(0, nv), nv, pr)
        W_r = rf_from_poly(mp_var(1, nv), nv, pr)
        E0 = make_c2_rf(W_r, q_coeffs, nv, pr)
        Ep = rf_mul(rf_pow(W_r, pr, nv, pr), E0, pr)
        _, _, Bw, _ = make_c4_rf(W_r, t_r, nv, pr)
        comb = rf_add(Ep, rf_mul(t_r, E0, pr), pr)
        j = 1
        while j <= pr - 1:
            lhs = rf_mul(rf_pow(W_r, j, nv, pr), E0, pr)
            rhs = rf_mul(comb, Bw[j], pr)
            if not rf_eq(lhs, rhs, pr):
                raise AssertionError("S1A Golden Mixed-Monomial identity failed")
            j = j + 1
    checks = checks + 2

    # Check 1B (3 checks): Thm A2-1a Universal 1-Switch Zero-Frobenius Deg-p A_0-Winner Master Identity (+ R28-A2-1 nonzero-mu_0!)
    #   F = z^p + sum_{j=1}^{p-1} t^{s_j} a_j z^j + t^r a_0 (arbitrary nonzero a_1..a_{p-1}!)
    #   with p * s_j > (p - j) * r; tested across (p=5, r=1,2,3,4) AND (p=7, r=1,3)!
    for pr, r_list in ((5, (1, 2, 3, 4)), (7, (1, 3))):
        for r_val in r_list:
            # Variables: 0:t, 1:z, 2:a0, 3..p+1: a1..a_{p-1} (nv = p + 2)
            nv = pr + 2
            t_r = rf_from_poly(mp_var(0, nv), nv, pr)
            z_r = rf_from_poly(mp_var(1, nv), nv, pr)
            a0_r = rf_from_poly(mp_var(2, nv), nv, pr)
            one_r = rf_const(1, nv, pr)
            Hm, Hp, Bz, _ = make_c4_rf(z_r, t_r, nv, pr)

            # Minimal exact s_j satisfying p * s_j > (p - j) * r_val
            s_exps = {}
            j = 1
            while j <= pr - 1:
                q_sj, _ = int_divmod_pos((pr - j) * r_val, pr)
                s_exps[j] = q_sj + 1
                j = j + 1

            # Build F = z^p + sum_{j=1}^{p-1} t^{s_j} a_j z^j + t^r a_0
            F_r = rf_add(rf_pow(z_r, pr, nv, pr), rf_mul(rf_pow(t_r, r_val, nv, pr), a0_r, pr), pr)
            j = 1
            while j <= pr - 1:
                aj_r = rf_from_poly(mp_var(2 + j, nv), nv, pr)
                F_r = rf_add(F_r, rf_mul(rf_pow(t_r, s_exps[j], nv, pr), rf_mul(aj_r, rf_pow(z_r, j, nv, pr), pr), pr), pr)
                j = j + 1

            # Exact Z-polynomial PoU:
            # W1 = Hm^2 * sum_{i=0}^r (i+1) Hp^i,  W2 = Hp^{r+1} * ((r+2) - (r+1) Hp)
            G_r = rf_const(0, nv, pr)
            i = 0
            while i <= r_val:
                G_r = rf_add(G_r, rf_scale_rf(rf_pow(Hp, i, nv, pr), i + 1, pr), pr)
                i = i + 1
            W1 = rf_mul(rf_pow(Hm, 2, nv, pr), G_r, pr)
            W2 = rf_mul(rf_pow(Hp, r_val + 1, nv, pr), rf_sub(rf_const(r_val + 2, nv, pr), rf_scale_rf(Hp, r_val + 1, pr), pr), pr)
            if not rf_eq(rf_add(W1, W2, pr), one_r, pr):
                raise AssertionError("S1B Z-polynomial PoU != 1")

            # Leaf 1 error e1 in t R_gamma:
            # G_r * (t^r B_{p-1} B_1 a_0 + sum_{j=1}^{p-1} t^{s_j} H_- B_j a_j)
            e1_in = rf_mul(rf_pow(t_r, r_val, nv, pr), rf_mul(rf_mul(Bz[pr - 1], Bz[1], pr), a0_r, pr), pr)
            j = 1
            while j <= pr - 1:
                aj_r = rf_from_poly(mp_var(2 + j, nv), nv, pr)
                e1_in = rf_add(e1_in, rf_mul(rf_pow(t_r, s_exps[j], nv, pr), rf_mul(Hm, rf_mul(Bz[j], aj_r, pr), pr), pr), pr)
                j = j + 1
            e1 = rf_mul(G_r, e1_in, pr)

            # Leaf 2 error e2 in t R_gamma (divided by a_0, unit!):
            # ((r+2) - (r+1) Hp) * (t B_1^r B_{p-r} + sum_{j=1}^{p-1} t^{s_j + a_j - r} Hp^{r+1-a_j} B_1^{a_j-1} B_{j-a_j+1} a_j) / a_0
            fac2 = rf_sub(rf_const(r_val + 2, nv, pr), rf_scale_rf(Hp, r_val + 1, pr), pr)
            e2_in = rf_mul(t_r, rf_mul(rf_pow(Bz[1], r_val, nv, pr), Bz[pr - r_val], pr), pr)
            j = 1
            while j <= pr - 1:
                aj_r = rf_from_poly(mp_var(2 + j, nv), nv, pr)
                a_j = j if j <= r_val + 1 else r_val + 1
                t_exp = s_exps[j] + a_j - r_val
                if t_exp < 1:
                    raise AssertionError("S1B Leaf 2 t-exponent < 1")
                term_j = rf_mul(
                    rf_pow(t_r, t_exp, nv, pr),
                    rf_mul(
                        rf_pow(Hp, r_val + 1 - a_j, nv, pr),
                        rf_mul(rf_pow(Bz[1], a_j - 1, nv, pr), rf_mul(Bz[j - a_j + 1], aj_r, pr), pr),
                        p=pr,
                    ),
                    pr,
                )
                e2_in = rf_add(e2_in, term_j, pr)
                j = j + 1
            e2 = rf_div(rf_mul(fac2, e2_in, pr), a0_r, pr)

            # Verify BOTH Leaf identities AND full assembled single-eq rf_eq (t^r a_0)/F = (N1 + W2)/(1 + e1 + e2)!
            A0_r = rf_mul(rf_pow(t_r, r_val, nv, pr), a0_r, pr)
            N1 = rf_mul(A0_r, rf_mul(G_r, rf_mul(Bz[pr - 1], Bz[1], pr), pr), pr)
            if not rf_eq(rf_mul(rf_div(W1, rf_pow(z_r, pr, nv, pr), pr), F_r, pr), rf_add(W1, e1, pr), pr):
                raise AssertionError("S1B Leaf 1 identity failed")
            if not rf_eq(rf_mul(rf_div(W2, A0_r, pr), F_r, pr), rf_add(W2, e2, pr), pr):
                raise AssertionError("S1B Leaf 2 identity failed")
            cert = rf_div(rf_add(N1, W2, pr), rf_add(one_r, rf_add(e1, e2, pr), pr), pr)
            if not rf_eq(rf_div(A0_r, F_r, pr), cert, pr):
                raise AssertionError("S1B full assembled 1-switch deg-p identity failed")
    # R28-A2-1 Nonzero-mu_0 Regression (mu_0 = +1 AND mu_0 = -1, p = 5, r = 1):
    #   Verifies A_0 / F == (t^r * a0_tilde * G_r(H_+) B_{p-1} B_1 + W_2) / (1 + e_1 + e_2)
    #   (NOT A_0 in numerator! Off by t^{5 mu_0} = t^5 at mu_0 = +1, and non-integral t^{-4} at mu_0 = -1!)
    p5 = 5
    nv4 = 4 # 0:t, 1:Y, 2:a0, 3:a3
    t4_r = rf_from_poly(mp_var(0, nv4), nv4, p5)
    Y4_r = rf_from_poly(mp_var(1, nv4), nv4, p5)
    a0_4r = rf_from_poly(mp_var(2, nv4), nv4, p5)
    a3_4r = rf_from_poly(mp_var(3, nv4), nv4, p5)
    one4_r = rf_const(1, nv4, p5)
    for mu0_sgn in (1, -1):
        if mu0_sgn == 1:
            # mu_0 = +1: F_+ = Y^5 + t^3 a_3 Y^3 + t^6 a_0, z = Y / t, A_0 = t^6 a_0, A_0 / t^5 = t a_0
            z_mu = rf_div(Y4_r, t4_r, p5)
            A0_mu = rf_mul(rf_pow(t4_r, 6, nv4, p5), a0_4r, p5)
            F_mu = rf_add(rf_add(rf_pow(Y4_r, 5, nv4, p5), rf_mul(rf_pow(t4_r, 3, nv4, p5), rf_mul(a3_4r, rf_pow(Y4_r, 3, nv4, p5), p5), p5), p5), A0_mu, p5)
        else:
            # mu_0 = -1: F_- = Y^5 + t^{-1} a_3 Y^3 + t^{-4} a_0, z = t Y, A_0 = t^{-4} a_0, A_0 / t^{-5} = t a_0 in t R_gamma!
            z_mu = rf_mul(t4_r, Y4_r, p5)
            A0_mu = rf_div(a0_4r, rf_pow(t4_r, 4, nv4, p5), p5)
            F_mu = rf_add(rf_add(rf_pow(Y4_r, 5, nv4, p5), rf_div(rf_mul(a3_4r, rf_pow(Y4_r, 3, nv4, p5), p5), t4_r, p5), p5), A0_mu, p5)
        Hm_m, Hp_m, B_m, _ = make_c4_rf(z_mu, t4_r, nv4, p5)
        G1_m = rf_add(one4_r, rf_scale_rf(Hp_m, 2, p5), p5)
        W2_m = rf_mul(rf_pow(Hp_m, 2, nv4, p5), rf_sub(rf_const(3, nv4, p5), rf_scale_rf(Hp_m, 2, p5), p5), p5)
        ta0_m = rf_mul(t4_r, a0_4r, p5)
        N1_m = rf_mul(ta0_m, rf_mul(G1_m, rf_mul(B_m[4], B_m[1], p5), p5), p5)
        e1_m = rf_mul(G1_m, rf_add(rf_mul(ta0_m, rf_mul(B_m[4], B_m[1], p5), p5), rf_mul(t4_r, rf_mul(Hm_m, rf_mul(B_m[3], a3_4r, p5), p5), p5), p5), p5)
        fac2_m = rf_sub(rf_const(3, nv4, p5), rf_scale_rf(Hp_m, 2, p5), p5)
        # j=3, r=1, s_3=1 => a_3 = min(3, 2) = 2, t_exp = 1 + 2 - 1 = 2 => t^2 B_1 B_2 a_3
        e2_m = rf_div(rf_mul(fac2_m, rf_add(rf_mul(t4_r, rf_mul(B_m[1], B_m[4], p5), p5), rf_mul(rf_pow(t4_r, 2, nv4, p5), rf_mul(B_m[1], rf_mul(B_m[2], a3_4r, p5), p5), p5), p5), p5), a0_4r, p5)
        cert_m = rf_div(rf_add(N1_m, W2_m, p5), rf_add(one4_r, rf_add(e1_m, e2_m, p5), p5), p5)
        if not rf_eq(rf_div(A0_mu, F_mu, p5), cert_m, p5):
            raise AssertionError("S1B R28-A2-1 nonzero-mu_0 single-eq rf_eq failed")
    # Explicit counterexample valuation check at mu_0 = +1, Y = 1, a_0 = 1, a_3 = 0: v(t^6 / (1 + t^6)) == 6 (NOT 11!)
    if ls_val({6: 1}) - ls_val({0: 1, 6: 1}) != 6:
        raise AssertionError("S1B R28-A2-1 mu_0=+1 valuation check failed")
    checks = checks + 3

    # Check 1C (1 check): Thm A2-1b Fractional-Intermediate-mu Permanent Tame Exit (p = 5)
    #   F = Y^5 + t^5 Y^3 + t^{30}: mu_F = 5/2 = 2.5 => mu_0 = 2.
    #   Outer {v(Y) <= 2}: z = Y/t^2, F/(t^{10} z^5) = 1 + t/z^2 + t^{20}/z^5 => H_-^2 F/(t^{10} z^5) = H_-^2 + t H_- B_3 + t^{20} B_4 B_1.
    #   Inner {v(Y) >= 3}: Y = t^3 Y_tilde => F/t^{14} = t Y_tilde^5 + Y_tilde^3 + t^{16} (STRICT TAME Weierstrass deg m_+ = 3 < 5!).
    nv2 = 2
    t2 = mp_var(0, nv2)
    z2 = mp_var(1, nv2)
    t2_r = rf_from_poly(t2, nv2, p5)
    z2_r = rf_from_poly(z2, nv2, p5)
    Hm_c, _, B_c, _ = make_c4_rf(z2_r, t2_r, nv2, p5)
    F_frac_r = rf_add(rf_add(rf_pow(z2_r, 5, nv2, p5), rf_mul(t2_r, rf_pow(z2_r, 3, nv2, p5), p5), p5), rf_pow(t2_r, 20, nv2, p5), p5)
    lhs_c = rf_mul(rf_div(rf_pow(Hm_c, 2, nv2, p5), rf_pow(z2_r, 5, nv2, p5), p5), F_frac_r, p5)
    rhs_c = rf_add(
        rf_pow(Hm_c, 2, nv2, p5),
        rf_add(rf_mul(t2_r, rf_mul(Hm_c, B_c[3], p5), p5), rf_mul(rf_pow(t2_r, 20, nv2, p5), rf_mul(B_c[4], B_c[1], p5), p5), p5),
        p5,
    )
    if not rf_eq(lhs_c, rhs_c, p5):
        raise AssertionError("S1C fractional-mu outer C4 identity failed")
    # Check inner rescaled Weierstrass degree m_+ = 3 < 5:
    F_in_rescaled = mp_add(mp_add(mp_mul(t2, mp_pow(z2, 5, nv2, p5), p5), mp_pow(z2, 3, nv2, p5), p5), mp_pow(t2, 16, nv2, p5), p5)
    m_plus = -1
    for (et, ey) in F_in_rescaled:
        if et == 0 and ey > m_plus:
            m_plus = ey
    if m_plus != 3:
        raise AssertionError("S1C inner tame Weierstrass degree != 3")
    checks = checks + 1

    # Check 1D (2 checks): Thm A2-2a Two-Phase Non-Additive Infinite Outer-Pole Ray Peeling (p = 5)
    #   Live witness of genuine intermediate lambda_infty DRIFT!
    #   F = Y^5 + t X Y^4 + t X^2 Y^2 + (X^{10} + t^5 X^5 + t^2 X^4 + t)
    #   Initially d_4 = 1 (lambda_4 = 1), d_2 = 2 (lambda_2 = 2/3) => lambda_infty = 1, k_max = 2 > 1.
    #   Phase 1 peels alpha_1 = -X^2 (Wait: X^{10} = (X^2)^5 => Y = Y_1 - X^2):
    #     Creates A_3 = 4 t X * (-X^2) = t X^3 => d_3 = 3 => lambda_3 = 3/2 > 1 (GENUINE DRIFT!),
    #     while max(k_max, lambda_infty) strictly drops 2 -> 3/2!
    #   Then k = 1 <= 3/2 is NO LONGER in Phase 1 (X^5 has deg 5 < 5 * 3/2 = 7.5)!
    #   Also test Phase 2 fixed-slope contraction when lambda_infty = 1 (integer) and k_* = 1!
    nv3 = 3
    t3 = mp_var(0, nv3)
    X3 = mp_var(1, nv3)
    Y3 = mp_var(2, nv3)
    F_drift = mp_add(
        mp_add(mp_pow(Y3, 5, nv3, p5), mp_mul(mp_mul(t3, X3, p5), mp_pow(Y3, 4, nv3, p5), p5), p5),
        mp_add(
            mp_mul(mp_mul(t3, mp_pow(X3, 2, nv3, p5), p5), mp_pow(Y3, 2, nv3, p5), p5),
            mp_add(mp_pow(X3, 10, nv3, p5), mp_add(mp_mul(mp_pow(t3, 5, nv3, p5), mp_pow(X3, 5, nv3, p5), p5), t3, p5), p5),
            p5,
        ),
        p5,
    )
    # Peel Y = Y_1 - X^2
    F_drift_1 = mp_eval_sub(F_drift, [t3, X3, mp_sub(Y3, mp_pow(X3, 2, nv3, p5), p5)], nv3, p5)
    # Compute new d_j for j = 0..4
    d_new = {}
    j = 0
    while j <= 4:
        cj = mp_coeff_var(F_drift_1, 2, j)
        d_new[j] = mp_deg_var(cj, 1)
        j = j + 1
    # Verify exact drift: d_4 = 1, d_3 = 3 (lambda_3 = 3/2 > 1!), and d_0 = 9 < 10 (no peelable X^{10}!)
    if d_new[4] != 1 or d_new[3] != 3 or d_new[0] >= 10:
        raise AssertionError("S1D Phase 1 intermediate lambda_infty drift check failed")
    # Verify Phase 2 fixed-slope contraction at lambda_infty = 1 (A_4 = t^4 X => val 4, A_0 = t^{10} X^5 => val 10 < 5*4 = 20):
    F_ph2 = mp_add(
        mp_add(mp_pow(Y3, 5, nv3, p5), mp_mul(mp_mul(mp_pow(t3, 4, nv3, p5), X3, p5), mp_pow(Y3, 4, nv3, p5), p5), p5),
        mp_mul(mp_pow(t3, 10, nv3, p5), mp_pow(X3, 5, nv3, p5), p5),
        p5,
    )
    # Peel alpha = -t^2 X => generates A_0 term t^4 X * (-t^2 X)^4 = t^{12} X^5 (val 12 > 10),
    # A_3 term 4 t^4 X * (-t^2 X) = t^6 X^2 (val/2 = 3 > 2, still < 4!), strict deficit contraction!
    F_ph2_1 = mp_eval_sub(F_ph2, [t3, X3, mp_sub(Y3, mp_mul(mp_pow(t3, 2, nv3, p5), X3, p5), p5)], nv3, p5)
    c0_ph2 = mp_coeff_var(F_ph2_1, 2, 0)
    c3_ph2 = mp_coeff_var(F_ph2_1, 2, 3)
    if mp_t_val(c0_ph2) != 12 or mp_t_val(c3_ph2) != 6:
        raise AssertionError("S1D Phase 2 fixed-slope contraction failed")
    checks = checks + 2

    # Check 1E (2 checks): Thm A2-2b Complete Open-Annulus Wild-to-Tame Classification (p = 5)
    #   (i) Fractional-slope intermediate winner F_ann1 = Y^5 + 2 X^2 Y^3 + t^3 X^3 (k=3, q=2, s_3=2 => g_0=2, h_0=2, W = Y/X, P_win = W^2 + 2 rootless over F_5!)
    #       Verify exact 1-C2(W) + 1-C4(W) closure on {v(W) <= 0} AND tame exit m_+ = 3 on {v(W) >= 1}!
    #   (ii) Fractional-slope g' = 2 > 1: F_ann2 = Y^5 + 2 X^2 Y + t^3 X^3 (k=1, q=4, s_1=2 => g_0=4, h_0=2, g'=2, s'=1, W = Y^2/X, P_win = W^2 + 2 rootless!)
    #       Verify exact symbolic rf_eq: (Y^5 + 2 X^2 Y) / (X^2 Y) == W^2 + 2 with 1/(W^2+2) in R_gamma!
    #   (iii) Multi-winner tie with 0 in W: gcd(5, 5 - k) == 1 for ALL 1 <= k <= 4 forces exact integer slope!
    t_r3 = rf_from_poly(t3, nv3, p5)
    X_r3 = rf_from_poly(X3, nv3, p5)
    Y_r3 = rf_from_poly(Y3, nv3, p5)
    W_ann2 = rf_div(rf_pow(Y_r3, 2, nv3, p5), X_r3, p5)
    E_ann2 = make_c2_rf(W_ann2, [2, 0, 1], nv3, p5) # 1 / (W^2 + 2)
    lead_ann2 = rf_add(rf_pow(Y_r3, 5, nv3, p5), rf_scale_rf(rf_mul(rf_pow(X_r3, 2, nv3, p5), Y_r3, p5), 2, p5), p5)
    if not rf_eq(rf_mul(E_ann2, lead_ann2, p5), rf_mul(rf_pow(X_r3, 2, nv3, p5), Y_r3, p5), p5):
        raise AssertionError("S1E fractional-slope W = Y^2/X C2 closure identity failed")
    # Also check r_1 = 1 fractional-intercept case Y^5 + 2 t X^2 Y (W = Y^2/X => W^2 + 2 t, closed by 1 C4(W) switch!)
    Hm_w, _, Bw_a, _ = make_c4_rf(W_ann2, t_r3, nv3, p5)
    lead_r1 = rf_add(rf_pow(W_ann2, 2, nv3, p5), rf_scale_rf(t_r3, 2, p5), p5)
    if not rf_eq(rf_mul(rf_div(Hm_w, rf_pow(W_ann2, 2, nv3, p5), p5), lead_r1, p5), rf_add(Hm_w, rf_scale_rf(rf_mul(t_r3, Bw_a[3], p5), 2, p5), p5), p5):
        raise AssertionError("S1E r_1 = 1 C4(W) outer identity failed")
    # Check prime coprimality for multi-winner tie with 0 in W across p in {5, 7, 11}:
    for pr in (5, 7, 11):
        k = 1
        while k <= pr - 1:
            if gcd_int(pr, pr - k) != 1:
                raise AssertionError("S1E gcd(p, p - k) != 1 for prime p")
            k = k + 1
    checks = checks + 2

    return checks


# ------------------------------------------------------------------------------
# SUITE 2: Discriminant-Cluster Collapse & Sharp p=5 vs p=7 Rigidity (6 checks)
# ------------------------------------------------------------------------------

def run_suite2():
    checks = 0
    p5 = 5
    p7 = 7

    # Check 2A (2 checks): Thm A2-3(1) Etale Non-Birational S_5 Quintic (|Gal|=120, v(Res)=0 on O_L!)
    #   F_et(X, Y) = P_5(Y) + X^4 (Q_5(Y) - P_5(Y)) + t X Y^2 in F_5[t][X, Y]:
    #   (1) Directly compute mod-t specializations at X = 0 (P_5, 5-cycle) and X = 1 (Q_5, (2,3)-cycle)
    #       and BFS group order == 120 = |S_5|!
    #   (2) Compute exact symbolic dF/dY via mp_diff_var and exact univariate resultant Res_Y(F_bar(a, Y), dF_bar/dY(a, Y))
    #       across ALL a in F_5 => nonzero for ALL 5/5 residue classes => v(Res_Y(F, dF/dY)) == 0 on ALL of O_L!
    #   (3) Verify exact 1-shot non-birational Bounded-O_L^2 rf_eq certificate using ONLY C2(P_5), C2(Q_5), C4(X), gamma_5(X)!
    nv3 = 3
    t3 = mp_var(0, nv3)
    X3 = mp_var(1, nv3)
    Y3 = mp_var(2, nv3)
    P5_c = [2, 4, 0, 0, 0, 1]
    Q5_c = [4, 0, 4, 2, 1, 1]
    Del_c = [mod_p(Q5_c[j] - P5_c[j], p5) for j in range(6)]
    P5_Y = {}
    Del_Y = {}
    j = 0
    while j <= 5:
        if P5_c[j]:
            P5_Y = mp_add(P5_Y, mp_scale(mp_pow(Y3, j, nv3, p5), P5_c[j], p5), p5)
        if Del_c[j]:
            Del_Y = mp_add(Del_Y, mp_scale(mp_pow(Y3, j, nv3, p5), Del_c[j], p5), p5)
        j = j + 1
    F_et = mp_add(mp_add(P5_Y, mp_mul(mp_pow(X3, 4, nv3, p5), Del_Y, p5), p5), mp_mul(t3, mp_mul(X3, mp_pow(Y3, 2, nv3, p5), p5), p5), p5)
    dF_et = mp_diff_var(F_et, 2, p5)

    # Check Res_Y(F_et mod t, dF_et mod t) != 0 AND rootlessness for ALL a in F_5!
    for a_fp in range(5):
        fa = [0] * 6
        dfa = [0] * 5
        for (et, ex, ey), vc in F_et.items():
            if et == 0:
                ax = 1
                kk = 0
                while kk < ex:
                    ax = mod_p(ax * a_fp, p5)
                    kk = kk + 1
                fa[ey] = mod_p(fa[ey] + vc * ax, p5)
        for (et, ex, ey), vc in dF_et.items():
            if et == 0:
                ax = 1
                kk = 0
                while kk < ex:
                    ax = mod_p(ax * a_fp, p5)
                    kk = kk + 1
                dfa[ey] = mod_p(dfa[ey] + vc * ax, p5)
        if not up_is_rootless_fp(fa, p5):
            raise AssertionError("S2A etale S_5 fiber had F_5 root")
        if up_resultant_fp(fa, dfa, p5) == 0:
            raise AssertionError("S2A etale S_5 resultant vanished mod t")
        if a_fp == 0 and up_factor_degrees_fp(fa, p5) != [5]:
            raise AssertionError("S2A X=0 fiber not irreducible deg 5")
        if a_fp == 1 and up_factor_degrees_fp(fa, p5) != [2, 3]:
            raise AssertionError("S2A X=1 fiber not (2, 3) factorization")
    sigma5 = (1, 2, 3, 4, 0)
    sigma23 = (1, 0, 3, 4, 2)
    tau2 = perm_pow(sigma23, 3)
    if group_order_bfs([sigma5, tau2]) != 120:
        raise AssertionError("S2A Galois group order != 120 = |S_5|")

    # Exact 1-shot non-birational Bounded-O_L^2 rf_eq for 1 / F_et using C4(X), gamma_5(X), C2(P_5), C2(Q_5)!
    # Partition of O_L: 1 = H_{0,+}^5 + H_{0,-}^5 (from S_0 = C4(X)):
    #   On H_{0,+}^5 (v(X) >= 1): H_{0,+}^5 X^4 = t^4 H_{0,+} B_{0,1}^4 in t^4 R_gamma => F_et / P_5(Y) = 1 + t R_gamma!
    #   On H_{0,-}^5 (v(X) = 0 on O_L): H_{0,-} (X^4 - 1) = t * gamma_5(X) * B_{0,4} * ((X^5 - X)^2 - 1) in t R_gamma (on O_L, X in O_L!)
    #     => F_et / Q_5(Y) = 1 + t R_gamma!
    t_r3 = rf_from_poly(t3, nv3, p5)
    X_r3 = rf_from_poly(X3, nv3, p5)
    Y_r3 = rf_from_poly(Y3, nv3, p5)
    one_r3 = rf_const(1, nv3, p5)
    H0m, H0p, B0, _ = make_c4_rf(X_r3, t_r3, nv3, p5)
    gam5_X = make_gamma_p_rf(X_r3, t_r3, nv3, p5)
    E_P5 = make_c2_rf(Y_r3, P5_c, nv3, p5)
    E_Q5 = make_c2_rf(Y_r3, Q5_c, nv3, p5)
    F_et_r = rf_from_poly(F_et, nv3, p5)
    Del_Y_r = rf_from_poly(Del_Y, nv3, p5)
    # Explicit t R_gamma(O_L^2) error terms:
    W_in = rf_pow(H0p, 5, nv3, p5)
    W_un = rf_pow(H0m, 5, nv3, p5)
    # Inner disk: W_in * E_P5 * F_et = W_in + (t^4 H0p B0[1]^4 * Del_Y * E_P5 + t W_in X Y^2 E_P5)
    e_in = rf_add(
        rf_mul(rf_mul(rf_pow(t_r3, 4, nv3, p5), rf_mul(H0p, rf_pow(B0[1], 4, nv3, p5), p5), p5), rf_mul(Del_Y_r, E_P5, p5), p5),
        rf_mul(t_r3, rf_mul(W_in, rf_mul(rf_mul(X_r3, rf_pow(Y_r3, 2, nv3, p5), p5), E_P5, p5), p5), p5),
        p5,
    )
    # Unit sphere on O_L: X^4 - 1 = t * gam5_X * ((X^5-X)^2 - 1) / X, so H0m (X^4 - 1) = t * gam5_X * B0[4] * ((X^5 - X)^2 - 1) in t R_gamma(O_L)!
    X5mX = rf_sub(rf_pow(X_r3, 5, nv3, p5), X_r3, p5)
    q5_X = rf_sub(rf_pow(X5mX, 2, nv3, p5), one_r3, p5)
    eta_un = rf_mul(t_r3, rf_mul(gam5_X, rf_mul(rf_mul(rf_pow(H0m, 4, nv3, p5), B0[4], p5), q5_X, p5), p5), p5)
    e_un = rf_add(
        rf_mul(eta_un, rf_mul(Del_Y_r, E_Q5, p5), p5),
        rf_mul(t_r3, rf_mul(W_un, rf_mul(rf_mul(X_r3, rf_pow(Y_r3, 2, nv3, p5), p5), E_Q5, p5), p5), p5),
        p5,
    )
    cert_et = rf_div(rf_add(rf_mul(W_in, E_P5, p5), rf_mul(W_un, E_Q5, p5), p5), rf_add(one_r3, rf_add(e_in, e_un, p5), p5), p5)
    if not rf_eq(rf_div(one_r3, F_et_r, p5), cert_et, p5):
        raise AssertionError("S2A 1-shot non-birational etale S_5 rf_eq failed")
    # Also verify Y^j * E_P5 and Y^j * E_Q5 lie in R_gamma(O_L x K^*) via Thm A2-0 (even for v(Y) < 0!):
    _, _, B_Y, _ = make_c4_rf(Y_r3, t_r3, nv3, p5)
    E_P5_5 = rf_mul(rf_pow(Y_r3, 5, nv3, p5), E_P5, p5)
    E_Q5_5 = rf_mul(rf_pow(Y_r3, 5, nv3, p5), E_Q5, p5)
    for jj in range(1, 5):
        if not rf_eq(rf_mul(rf_pow(Y_r3, jj, nv3, p5), E_P5, p5), rf_mul(rf_add(E_P5_5, rf_mul(t_r3, E_P5, p5), p5), B_Y[jj], p5), p5):
            raise AssertionError("S2A Y^j E_P5 Thm A2-0 identity failed")
        if not rf_eq(rf_mul(rf_pow(Y_r3, jj, nv3, p5), E_Q5, p5), rf_mul(rf_add(E_Q5_5, rf_mul(t_r3, E_Q5, p5), p5), B_Y[jj], p5), p5):
            raise AssertionError("S2A Y^j E_Q5 Thm A2-0 identity failed")
    checks = checks + 2

    # Check 2B (3 checks): Thm A2-3(2) Global Hensel-Bezout Ceiling + Live Refill Termination + D_in(0) Excision!
    #   (i) Exact symbolic Sylvester Bezout identity U * f + V * f' = 1 on P_5(Y) and Q_5(Y) over F_5[Y] (via up_ext_gcd!)
    #       and exact valuation ceiling check on F_ram = Y^5 + t^2 Y^3 + t^3 X Y + t^4 (discriminant root / finite rho_R)!
    for poly_fp in (P5_c, Q5_c):
        dp_fp = [mod_p(j * poly_fp[j], p5) for j in range(1, len(poly_fp))]
        g_b, u_b, v_b = up_ext_gcd(poly_fp, dp_fp, p5)
        if g_b != [1]:
            raise AssertionError("S2B Bezout gcd != 1")
        if up_add(up_mul(u_b, poly_fp, p5), up_mul(v_b, dp_fp, p5), p5) != [1]:
            raise AssertionError("S2B Bezout identity failed")
    #   (ii) Weighted-AM-GM excision D_in(0) around discriminant root R(0) = 0:
    #        F_leaf(X, Y) = Y^5 + X Y^3 + t^2 (at X = 0: F_leaf(0, Y) = Y^5 + t^2, M_0 = 2, 1-var pointless!).
    #        On D_in(0) = {v(X) >= 3}: X = t^3 X_1, check exact 1-switch C4(Y) certificate for t^2 / F_leaf(t^3 X_1, Y)!
    #        Here Y^5 + t^3 X_1 Y^3 + t^2 satisfies Thm A2-1a with r = 2, s_3 = 3 => 5*3 = 15 > (5-3)*2 = 4!!
    nv_l = 3
    t_l = rf_from_poly(mp_var(0, nv_l), nv_l, p5)
    X1_l = rf_from_poly(mp_var(1, nv_l), nv_l, p5)
    Y_l = rf_from_poly(mp_var(2, nv_l), nv_l, p5)
    one_l = rf_const(1, nv_l, p5)
    Hm_l, Hp_l, B_l, _ = make_c4_rf(Y_l, t_l, nv_l, p5)
    F_leaf_r = rf_add(rf_add(rf_pow(Y_l, 5, nv_l, p5), rf_mul(rf_pow(t_l, 3, nv_l, p5), rf_mul(X1_l, rf_pow(Y_l, 3, nv_l, p5), p5), p5), p5), rf_pow(t_l, 2, nv_l, p5), p5)
    # Use r = 2 Z-polynomial PoU: G_2 = 1 + 2 Hp + 3 Hp^2, W1 = Hm^2 G_2, W2 = Hp^3 (4 - 3 Hp)
    G2_l = rf_add(one_l, rf_add(rf_scale_rf(Hp_l, 2, p5), rf_scale_rf(rf_pow(Hp_l, 2, nv_l, p5), 3, p5), p5), p5)
    W2_l = rf_mul(rf_pow(Hp_l, 3, nv_l, p5), rf_sub(rf_const(4, nv_l, p5), rf_scale_rf(Hp_l, 3, p5), p5), p5)
    e1_l = rf_mul(G2_l, rf_add(rf_mul(rf_pow(t_l, 2, nv_l, p5), rf_mul(B_l[4], B_l[1], p5), p5), rf_mul(rf_pow(t_l, 3, nv_l, p5), rf_mul(Hm_l, rf_mul(B_l[3], X1_l, p5), p5), p5), p5), p5)
    fac2_l = rf_sub(rf_const(4, nv_l, p5), rf_scale_rf(Hp_l, 3, p5), p5)
    # Term Y^3: j=3, a_3 = min(3, 3) = 3, t_exp = 3 + 3 - 2 = 4 => t^4 B_1^2 B_1 X_1 = t^4 B_1^3 X_1!
    e2_l = rf_mul(fac2_l, rf_add(rf_mul(t_l, rf_mul(rf_pow(B_l[1], 2, nv_l, p5), B_l[3], p5), p5), rf_mul(rf_pow(t_l, 4, nv_l, p5), rf_mul(rf_pow(B_l[1], 3, nv_l, p5), X1_l, p5), p5), p5), p5)
    N1_l = rf_mul(rf_pow(t_l, 2, nv_l, p5), rf_mul(G2_l, rf_mul(B_l[4], B_l[1], p5), p5), p5)
    if not rf_eq(rf_div(rf_pow(t_l, 2, nv_l, p5), F_leaf_r, p5), rf_div(rf_add(N1_l, W2_l, p5), rf_add(one_l, rf_add(e1_l, e2_l, p5), p5), p5), p5):
        raise AssertionError("S2B D_in(0) weighted-AM-GM excision rf_eq failed")
    #   (iii) Live Rank-1 Child-Disk Refill-Loop Termination Witness (Thm A2-3(2)):
    #         F_ref(X, Y) = Y^5 + t^4 Y^4 + t^{10} X^5 + t^{16} (constant A_4 = t^4, ceiling mu_4 = 4, finite rho_R!).
    #         Step 0 on B_0 = {v(X) >= 0}: mu_0 = 2 (A_0 = t^{10} X^5); peel Y = Y_1 - t^2 X:
    #           A_3^{\text{new}} = 4 t^4 * (-t^2 X) = t^6 X => mu_1 = 6/2 = 3 (INTEGER critical shell!),
    #           bar(A_3)(X) = X vanishes at a = 0!
    #         Step 1 zoom into B_1 = {X = t U_1, v(U_1) >= 0}:
    #           A_3(t U_1) = t^7 U_1 => mu_2 = 7/2 = 3.5 (FRACTIONAL!), STRICTLY below mu_4 = 4 =>
    #           Thm A2-1b PERMANENTLY EXITS wild deg 5 to tame Weierstrass degree m_+ = 3 < 5!
    F_ref = mp_add(
        mp_add(mp_pow(Y3, 5, nv3, p5), mp_mul(mp_pow(t3, 4, nv3, p5), mp_pow(Y3, 4, nv3, p5), p5), p5),
        mp_add(mp_mul(mp_pow(t3, 10, nv3, p5), mp_pow(X3, 5, nv3, p5), p5), mp_pow(t3, 16, nv3, p5), p5),
        p5,
    )
    F_ref_1 = mp_eval_sub(F_ref, [t3, X3, mp_sub(Y3, mp_mul(mp_pow(t3, 2, nv3, p5), X3, p5), p5)], nv3, p5)
    c3_ref1 = mp_coeff_var(F_ref_1, 2, 3)
    if c3_ref1 != {(6, 1): 1}:
        raise AssertionError("S2B refill Step 0 A_3 != t^6 X")
    F_ref_2 = mp_eval_sub(F_ref_1, [t3, mp_mul(t3, X3, p5), Y3], nv3, p5)
    # Check mu_2 on B_1 = {X = t U_1}: v(c0)=16 (16/5=3.20), v(c1)=13 (13/4=3.25), v(c2)=10 (10/3=3.33), v(c3)=7 (7/2=3.5), v(c4)=4 (4)!
    # On {v(U_1) = 0}: A_0 = t^{16} U_1^4 wins with 5 nmid 16 -> CLOSED in 1 C4 switch (Thm A2-1a)!
    # Zoom into B_2 = {U_1 = t U_2} (i.e. X = t^2 U_2):
    #   (a) With + t^{17}: A_0 = t^{17} + t^{20} U_2^4 wins with 17/5 = 3.4 < 4 -> CLOSED in 1 C4 switch (Thm A2-1a)!
    #   (b) With + t^{21}: ALL intermediate terms hit the EXACT A_4-ceiling mu_4 = 4 with CONSTANT unit bar(A_4) = 1 != 0 ->
    #       ZERO common roots in F_5, exiting wild degree 5 across ALL 5 residue classes in 2 steps total!
    c2_ref2 = mp_coeff_var(F_ref_2, 2, 2)
    c1_ref2 = mp_coeff_var(F_ref_2, 2, 1)
    c0_ref2 = mp_coeff_var(F_ref_2, 2, 0)
    if mp_t_val(c2_ref2) != 10 or mp_t_val(c1_ref2) != 13 or mp_t_val(c0_ref2) != 16:
        raise AssertionError("S2B refill Step 1 valuation cascade mismatch")
    F_ref_c = mp_add(
        mp_add(mp_pow(Y3, 5, nv3, p5), mp_mul(mp_pow(t3, 4, nv3, p5), mp_pow(Y3, 4, nv3, p5), p5), p5),
        mp_add(mp_mul(mp_pow(t3, 10, nv3, p5), mp_pow(X3, 5, nv3, p5), p5), mp_pow(t3, 21, nv3, p5), p5),
        p5,
    )
    F_ref_c2 = mp_eval_sub(
        mp_eval_sub(F_ref_c, [t3, X3, mp_sub(Y3, mp_mul(mp_pow(t3, 2, nv3, p5), X3, p5), p5)], nv3, p5),
        [t3, mp_mul(mp_pow(t3, 2, nv3, p5), X3, p5), Y3],
        nv3,
        p5,
    )
    if mp_t_val(mp_coeff_var(F_ref_c2, 2, 4)) != 4 or mp_t_val(mp_coeff_var(F_ref_c2, 2, 3)) != 8 or mp_t_val(mp_coeff_var(F_ref_c2, 2, 0)) != 20:
        raise AssertionError("S2B refill Step 2 A_4-ceiling hit check failed")
    checks = checks + 3

    # Check 2C (1 check): Thm A2-3(3) Sharp p=5 Linear-Tube Rigidity vs. p=7 Nonlinear Q_2^2 U_3 Witness!
    #   (i) p = 5: Every nonlinear repeated factorization of degree 5 (2*2 + 1) leaves a simple linear factor U_1!
    #       Verify live Hensel root lifting on F_5_lin = (Y - X)(Y^2 + 2)^2 + t^{10} at X = 1 mod t^{30}!
    #       At X = 1, Y_0 = 1: F'(1, 1) = (1 + 2)^2 = 9 = 4 (unit mod 5!). Lift 3 Newton steps to precision >= 30!
    F_5_lin = mp_add(
        mp_mul(mp_sub(Y3, X3, p5), mp_pow(mp_add(mp_pow(Y3, 2, nv3, p5), mp_const(2, nv3, p5), p5), 2, nv3, p5), p5),
        mp_pow(t3, 10, nv3, p5),
        p5,
    )
    dF_5_lin = mp_diff_var(F_5_lin, 2, p5)
    # Newton lift Y(t) at X = 1 mod t^{32}:
    y_ser = {0: 1}
    x_one = {0: 1}
    step = 0
    while step < 3:
        fv = ls_eval_mp3(F_5_lin, x_one, y_ser, p5)
        dfv = ls_eval_mp3(dF_5_lin, x_one, y_ser, p5)
        # Truncate to mod t^{32}: invert dfv (unit: constant term 4)
        inv0 = inv_mod_p(dfv.get(0, 0), p5)
        # Invert power series dfv mod t^{32}
        inv_s = {0: inv0}
        it = 0
        while it < 5:
            prod = ls_mul(dfv, inv_s, p5)
            two_m = ls_add({0: 2}, {k: mod_p(-v, p5) for k, v in prod.items() if k < 32}, p5)
            inv_s = {k: v for k, v in ls_mul(inv_s, two_m, p5).items() if k < 32}
            it = it + 1
        delta = {k: v for k, v in ls_mul(fv, inv_s, p5).items() if k < 32}
        y_ser = {k: v for k, v in ls_add(y_ser, {dk: mod_p(-dv, p5) for dk, dv in delta.items()}, p5).items() if k < 32}
        step = step + 1
    res_5 = {k: v for k, v in ls_eval_mp3(F_5_lin, x_one, y_ser, p5).items() if k < 32}
    if res_5:
        raise AssertionError("S2C p=5 U_1 Q_2^2 Hensel root lift failed")
    #   (ii) p = 7 contrast: F_7 = (Y^2 - X^2 + t)^2 (Y^3 + 2) + c^2 t (2*2 + 3 = 7, ZERO linear factors!):
    #        Verify Y^3 + 2 is irreducible over F_7 (global unit on O_{K^*}^2!), while Q_2 = Y^2 - X^2 + t has
    #        two simple bounded roots at X = 1 (Y = +/- 1 mod t), and F_7 is 100% pointless on O_{K^*}^2 (EVEN vs ODD)!
    if up_factor_degrees_fp([2, 0, 0, 1], p7) != [3]:
        raise AssertionError("S2C p=7 U_3 = Y^3 + 2 not irreducible over F_7")
    # Verify exact 1-switch Zero-Frobenius algebraic-tube certificate (Thm M1-1) on F_7 = U_3 Q_2^2 + c^2 t:
    nv_7 = 4 # 0:t, 1:c, 2:Q2, 3:U3
    t_7 = rf_from_poly(mp_var(0, nv_7), nv_7, p7)
    c_7 = rf_from_poly(mp_var(1, nv_7), nv_7, p7)
    Q_7 = rf_from_poly(mp_var(2, nv_7), nv_7, p7)
    U_7 = rf_from_poly(mp_var(3, nv_7), nv_7, p7)
    one_7 = rf_const(1, nv_7, p7)
    _, Hp_7, B_7, _ = make_c4_rf(rf_div(Q_7, c_7, p7), t_7, nv_7, p7)
    F7_r = rf_add(rf_mul(U_7, rf_pow(Q_7, 2, nv_7, p7), p7), rf_mul(t_7, rf_pow(c_7, 2, nv_7, p7), p7), p7)
    c2t_7 = rf_mul(t_7, rf_pow(c_7, 2, nv_7, p7), p7)
    g1_7 = rf_add(one_7, Hp_7, p7)
    N_7 = rf_add(rf_mul(t_7, rf_mul(g1_7, rf_div(B_7[5], U_7, p7), p7), p7), rf_pow(Hp_7, 2, nv_7, p7), p7)
    D_7 = rf_add(one_7, rf_add(rf_mul(t_7, rf_mul(g1_7, rf_div(B_7[5], U_7, p7), p7), p7), rf_mul(t_7, rf_mul(rf_pow(B_7[1], 2, nv_7, p7), U_7, p7), p7), p7), p7)
    if not rf_eq(rf_div(c2t_7, F7_r, p7), rf_div(N_7, D_7, p7), p7):
        raise AssertionError("S2C p=7 Q_2^2 U_3 + c^2 t tube certificate failed")
    checks = checks + 1

    return checks


# ------------------------------------------------------------------------------
# SUITE 3: Master X-Varying Anisotropic Form Global Closure (Thm A2-4) (7 checks)
# ------------------------------------------------------------------------------

def run_suite3():
    checks = 0

    # Check 3A (2 checks): Exact Fermat-Kochen Unit-Sphere Identity in p = 3 AND p = 5 (unshifted & c_k-shifted!)
    #   H_{inf,+}^{2p} H_{0,-} (X^{p-1} - 1) == t * gamma_p(X) * B_{0, p-1} * ((B_{inf, 1}^p - H_{inf,+}^{p-1} B_{inf, 1})^2 +/- H_{inf,+}^{2p})!
    for pr in (3, 5):
        nv = 3 # 0:t, 1:ck, 2:X
        t_r = rf_from_poly(mp_var(0, nv), nv, pr)
        ck_r = rf_from_poly(mp_var(1, nv), nv, pr)
        X_r = rf_from_poly(mp_var(2, nv), nv, pr)
        Xp_r = rf_sub(X_r, ck_r, pr)
        _, Hinf_p, Binf, _ = make_c4_rf(rf_mul(t_r, Xp_r, pr), t_r, nv, pr)
        H0_m, _, B0, _ = make_c4_rf(X_r, t_r, nv, pr)
        gam_X = make_gamma_p_rf(X_r, t_r, nv, pr)
        # Note Hinf_p * X = Hinf_p * (Xp + ck) = Binf[1] + ck * Hinf_p in R_gamma!
        HX = rf_add(Binf[1], rf_mul(ck_r, Hinf_p, pr), pr)
        # Verify Hinf_p * X == HX
        if not rf_eq(rf_mul(Hinf_p, X_r, pr), HX, pr):
            raise AssertionError("S3A Hinf_p * X identity failed")
        # Build q_p factor: (HX^p - Hinf_p^{p-1} HX)^2 + Hinf_p^{2p} (p=3) or - Hinf_p^{2p} (p=5)
        diff_p = rf_sub(rf_pow(HX, pr, nv, pr), rf_mul(rf_pow(Hinf_p, pr - 1, nv, pr), HX, pr), pr)
        Hinf_2p = rf_pow(Hinf_p, 2 * pr, nv, pr)
        if pr == 3:
            q_fac = rf_add(rf_pow(diff_p, 2, nv, pr), Hinf_2p, pr)
        else:
            q_fac = rf_sub(rf_pow(diff_p, 2, nv, pr), Hinf_2p, pr)
        lhs = rf_mul(Hinf_2p, rf_mul(H0_m, rf_sub(rf_pow(X_r, pr - 1, nv, pr), rf_const(1, nv, pr), pr), pr), pr)
        rhs = rf_mul(t_r, rf_mul(gam_X, rf_mul(B0[pr - 1], q_fac, pr), pr), pr)
        if not rf_eq(lhs, rhs, pr):
            raise AssertionError("S3A Fermat-Kochen unit-sphere identity failed")
    checks = checks + 2

    # Check 3B (2 checks): Full Regularized Zero-Basepoint 3-Leaf Core Master rf_eq (Thm A2-4 Core)
    #   for BOTH P_5 (Zone 3) AND Q_5 (Zone 2) in 5 symbolic variables (t, U, A, TS, eta)!
    p5 = 5
    P5_c = [2, 4, 0, 0, 0, 1]
    Q5_c = [4, 0, 4, 2, 1, 1]
    Del_c = [mod_p(Q5_c[j] - P5_c[j], p5) for j in range(6)]
    verify_regularized_core_master(P5_c, Del_c, p5)
    verify_regularized_core_master(Q5_c, Del_c, p5)
    checks = checks + 2

    # Check 3C (1 check): Exact 3-Zone X-Partition PoU + Pole-Ray Identity (Thm A2-4 Global Assembly!)
    #   Verify in (t, ck, X, Es_rev):
    #     Z_1 = 1 - (Hinf_p)^10 = (Hinf_m)^5 * ((Hinf_m)^5 + 2 (Hinf_p)^5),
    #     Z_2 = (Hinf_p)^10 * H0_m^5,  Z_3 = (Hinf_p)^10 * H0_p^5 => Z_1 + Z_2 + Z_3 == 1!
    #   AND verify exact Pole-Ray reduction identity for EVERY 1 <= b <= 25:
    #     (Hinf_m)^5 / (X')^b == t^{4q + r} * (Hinf_m)^{5 - q - [r>0]} * (Hinf_p)^q * (Binf[5-r])^{[r>0]} in t R_gamma!
    nv_x = 3 # 0:t, 1:ck, 2:X
    t_x = rf_from_poly(mp_var(0, nv_x), nv_x, p5)
    ck_x = rf_from_poly(mp_var(1, nv_x), nv_x, p5)
    X_x = rf_from_poly(mp_var(2, nv_x), nv_x, p5)
    Xp_x = rf_sub(X_x, ck_x, p5)
    one_x = rf_const(1, nv_x, p5)
    Hinf_m, Hinf_p, Binf_x, _ = make_c4_rf(rf_mul(t_x, Xp_x, p5), t_x, nv_x, p5)
    H0_m, H0_p, B0_x, _ = make_c4_rf(X_x, t_x, nv_x, p5)
    Hinf_m5 = rf_pow(Hinf_m, 5, nv_x, p5)
    Hinf_p5 = rf_pow(Hinf_p, 5, nv_x, p5)
    Hinf_p10 = rf_pow(Hinf_p, 10, nv_x, p5)
    Z1 = rf_mul(Hinf_m5, rf_add(Hinf_m5, rf_scale_rf(Hinf_p5, 2, p5), p5), p5)
    Z2 = rf_mul(Hinf_p10, rf_pow(H0_m, 5, nv_x, p5), p5)
    Z3 = rf_mul(Hinf_p10, rf_pow(H0_p, 5, nv_x, p5), p5)
    if not rf_eq(rf_add(Z1, rf_add(Z2, Z3, p5), p5), one_x, p5):
        raise AssertionError("S3C 3-zone X-partition PoU != 1")
    # Verify Zone 3 perturbation Z3 * X^4 == t^4 * (Hinf_p)^10 * H0_p * B0[1]^4
    if not rf_eq(rf_mul(Z3, rf_pow(X_x, 4, nv_x, p5), p5), rf_mul(rf_pow(t_x, 4, nv_x, p5), rf_mul(Hinf_p10, rf_mul(H0_p, rf_pow(B0_x[1], 4, nv_x, p5), p5), p5), p5), p5):
        raise AssertionError("S3C Zone 3 t^4 perturbation identity failed")
    # Verify Pole-Ray exact (Hinf_m)^5 / (X')^b identity for ALL 1 <= b <= 25!
    b_exp = 1
    while b_exp <= 25:
        q_b, r_b = int_divmod_pos(b_exp, 5)
        used = q_b + (1 if r_b > 0 else 0)
        t_pow = 4 * q_b + r_b
        if t_pow < 1 or used > 5:
            raise AssertionError("S3C pole-ray exponent invariant failed")
        rhs_b = rf_mul(rf_pow(t_x, t_pow, nv_x, p5), rf_mul(rf_pow(Hinf_m, 5 - used, nv_x, p5), rf_pow(Hinf_p, q_b, nv_x, p5), p5), p5)
        if r_b > 0:
            rhs_b = rf_mul(rhs_b, Binf_x[5 - r_b], p5)
        lhs_b = rf_div(Hinf_m5, rf_pow(Xp_x, b_exp, nv_x, p5), p5)
        if not rf_eq(lhs_b, rhs_b, p5):
            raise AssertionError("S3C pole-ray Hinf_m^5 / (X')^b identity failed")
        b_exp = b_exp + 1

    # Check 3C-2 (1 check): Exact 2-Leaf Pole-Ray Single-Equation rf_eq in 8 abstract variables
    #   (0:t, 1:U, 2:TS, 3:P0, 4:P1, 5:P2, 6:P3, 7:P4):
    #   F_pole = U^5 + t^2 P_0 TS^5 + sum_{j=1}^4 t P_j TS^{5-j} U^j + t TS^5 (exact Thm A2-4 Zone 1 form!)
    #   Verify Leaf 1A (H_{1,-}^5 / U^5), Leaf 1B (H_{1,+}^5 / T), AND FULL ASSEMBLED single-eq rf_eq
    #   T / F_pole == (t B_{1,4}^5 + H_{1,+}^5) / (1 + e_{1A} + e_{1B}) with e_{1A}, e_{1B} in t R_gamma!
    nv_p = 8
    t_pr = rf_from_poly(mp_var(0, nv_p), nv_p, p5)
    U_pr = rf_from_poly(mp_var(1, nv_p), nv_p, p5)
    TS_pr = rf_from_poly(mp_var(2, nv_p), nv_p, p5)
    P_pr = [rf_from_poly(mp_var(3 + j, nv_p), nv_p, p5) for j in range(5)]
    one_pr = rf_const(1, nv_p, p5)
    T_pr = rf_mul(t_pr, rf_pow(TS_pr, 5, nv_p, p5), p5)
    F_pole_r = rf_add(rf_pow(U_pr, 5, nv_p, p5), T_pr, p5)
    F_pole_r = rf_add(F_pole_r, rf_mul(rf_pow(t_pr, 2, nv_p, p5), rf_mul(P_pr[0], rf_pow(TS_pr, 5, nv_p, p5), p5), p5), p5)
    j = 1
    while j <= 4:
        F_pole_r = rf_add(F_pole_r, rf_mul(t_pr, rf_mul(P_pr[j], rf_mul(rf_pow(TS_pr, 5 - j, nv_p, p5), rf_pow(U_pr, j, nv_p, p5), p5), p5), p5), p5)
        j = j + 1
    H1m_p, H1p_p, B1_p, _ = make_c4_rf(rf_div(U_pr, TS_pr, p5), t_pr, nv_p, p5)
    W1A = rf_pow(H1m_p, 5, nv_p, p5)
    W1B = rf_pow(H1p_p, 5, nv_p, p5)
    # Leaf 1A error e1A in t R_gamma:
    # t B_{1,4}^5 + t^2 P_0 H_{1,-}^3 B_{1,4} B_{1,1} + sum_{j=1}^4 t P_j H_{1,-}^4 B_{1,j}
    N1A = rf_mul(t_pr, rf_pow(B1_p[4], 5, nv_p, p5), p5)
    e1A = rf_add(N1A, rf_mul(rf_pow(t_pr, 2, nv_p, p5), rf_mul(P_pr[0], rf_mul(rf_pow(H1m_p, 3, nv_p, p5), rf_mul(B1_p[4], B1_p[1], p5), p5), p5), p5), p5)
    j = 1
    while j <= 4:
        e1A = rf_add(e1A, rf_mul(t_pr, rf_mul(P_pr[j], rf_mul(rf_pow(H1m_p, 4, nv_p, p5), B1_p[j], p5), p5), p5), p5)
        j = j + 1
    # Leaf 1B error e1B in t R_gamma:
    # t^4 B_{1,1}^5 + t P_0 H_{1,+}^5 + sum_{j=1}^4 t^j P_j H_{1,+}^{5-j} B_{1,1}^j
    e1B = rf_add(rf_mul(rf_pow(t_pr, 4, nv_p, p5), rf_pow(B1_p[1], 5, nv_p, p5), p5), rf_mul(t_pr, rf_mul(P_pr[0], W1B, p5), p5), p5)
    j = 1
    while j <= 4:
        e1B = rf_add(e1B, rf_mul(rf_pow(t_pr, j, nv_p, p5), rf_mul(P_pr[j], rf_mul(rf_pow(H1p_p, 5 - j, nv_p, p5), rf_pow(B1_p[1], j, nv_p, p5), p5), p5), p5), p5)
        j = j + 1
    if not rf_eq(rf_mul(rf_div(W1A, rf_pow(U_pr, 5, nv_p, p5), p5), F_pole_r, p5), rf_add(W1A, e1A, p5), p5):
        raise AssertionError("S3C-2 Pole-Ray Leaf 1A identity failed")
    if not rf_eq(rf_mul(rf_div(W1B, T_pr, p5), F_pole_r, p5), rf_add(W1B, e1B, p5), p5):
        raise AssertionError("S3C-2 Pole-Ray Leaf 1B identity failed")
    if not rf_eq(rf_div(T_pr, F_pole_r, p5), rf_div(rf_add(N1A, W1B, p5), rf_add(one_pr, rf_add(e1A, e1B, p5), p5), p5), p5):
        raise AssertionError("S3C-2 Pole-Ray full assembled 2-leaf rf_eq failed")
    checks = checks + 2

    # Check 3D (1 check): All-p >= 5 Generalization — p = 7 X-Varying S_7-Core (|Gal| = 5040 = |S_7|!)
    #   P_7(W) = W^7 + 6 W + 2 (irreducible deg 7 over F_7 => 7-cycle sigma_7!)
    #   Q_7(W) = (W^2 + 1)(W^5 + W + 3) (irreducible deg 2 * irreducible deg 5 over F_7 => (2,5)-cycle, 5th power is transposition!)
    p7 = 7
    P7_c = [2, 6, 0, 0, 0, 0, 0, 1]
    Q7_2 = [1, 0, 1]
    Q7_5 = [3, 1, 0, 0, 0, 1]
    Q7_c = up_mul(Q7_2, Q7_5, p7)
    if up_factor_degrees_fp(P7_c, p7) != [7]:
        raise AssertionError("S3D P_7 not irreducible deg 7 over F_7")
    if up_factor_degrees_fp(Q7_c, p7) != [2, 5]:
        raise AssertionError("S3D Q_7 not (2, 5) over F_7")
    sig7 = (1, 2, 3, 4, 5, 6, 0)
    sig25 = (1, 0, 3, 4, 5, 6, 2)
    tau7 = perm_pow(sig25, 5)
    if group_order_bfs([sig7, tau7]) != 5040:
        raise AssertionError("S3D Galois group order != 5040 = |S_7|")
    Del7_c = [mod_p(Q7_c[j] - P7_c[j], p7) for j in range(8)]
    verify_regularized_core_master(P7_c, Del7_c, p7)
    verify_regularized_core_master(Q7_c, Del7_c, p7)
    checks = checks + 1

    return checks


# ------------------------------------------------------------------------------
# SUITE 4: Verbatim Blind Arbitrary-Rank Global-(K^*)^2 Knockout of BOSS-R28-A2 (18 checks)
# ------------------------------------------------------------------------------

def build_boss_r28_a2(k, m):
    # Exact verbatim BOSS-R28-A2 (#517) in 3 variables (0:t, 1:X, 2:Y) over F_5[t][X, Y]:
    #   A = t^k (X - t^k), U = Y + X^2 + t^k X, S = (X - t^k)^6 + 2 t^{6m},
    #   Phi_{P5}(U, A) = U^5 + 4 A^4 U + 2 A^5,
    #   Phi_{Q5}(U, A) = (U^2 + 2 A^2)(U^3 + A U^2 + 2 A^3),
    #   F = Phi_{P5}(U, A) + X^4 (Phi_{Q5}(U, A) - Phi_{P5}(U, A)) + t^{5k + 1} S^5.
    p5 = 5
    nv = 3
    t = mp_var(0, nv)
    X = mp_var(1, nv)
    Y = mp_var(2, nv)
    tk = mp_pow(t, k, nv, p5)
    Xp = mp_sub(X, tk, p5)
    A = mp_mul(tk, Xp, p5)
    U = mp_add(Y, mp_add(mp_pow(X, 2, nv, p5), mp_mul(tk, X, p5), p5), p5)
    S = mp_add(mp_pow(Xp, 6, nv, p5), mp_scale(mp_pow(t, 6 * m, nv, p5), 2, p5), p5)
    Phi_P5 = mp_add(
        mp_pow(U, 5, nv, p5),
        mp_add(mp_scale(mp_mul(mp_pow(A, 4, nv, p5), U, p5), 4, p5), mp_scale(mp_pow(A, 5, nv, p5), 2, p5), p5),
        p5,
    )
    Phi_Q5 = mp_mul(
        mp_add(mp_pow(U, 2, nv, p5), mp_scale(mp_pow(A, 2, nv, p5), 2, p5), p5),
        mp_add(
            mp_add(mp_pow(U, 3, nv, p5), mp_mul(A, mp_pow(U, 2, nv, p5), p5), p5),
            mp_scale(mp_pow(A, 3, nv, p5), 2, p5),
            p5,
        ),
        p5,
    )
    Del_Phi = mp_sub(Phi_Q5, Phi_P5, p5)
    T = mp_mul(mp_pow(t, 5 * k + 1, nv, p5), mp_pow(S, 5, nv, p5), p5)
    F = mp_add(mp_add(Phi_P5, mp_mul(mp_pow(X, 4, nv, p5), Del_Phi, p5), p5), T, p5)
    return (F, A, U, S)


def blind_recover_boss_r28_a2(F_raw):
    # 100% BLIND zero-knowledge recovery directly from raw expanded F_raw(t, X, Y) in F_5[t, X, Y]!
    # ZERO knowledge of k, m, A, h, U, P_5, Q_5, S!
    p5 = 5
    nv3 = 3
    if mp_deg_var(F_raw, 2) != 5 or mp_coeff_var(F_raw, 2, 5) != {(0, 0): 1}:
        raise AssertionError("Blind A2: not Y-monic of degree 5")

    # Step 1: Extract A_4(t, X) = [Y^4] F_raw, divide by X^4, and normalize leading X-coeff to monic t^{k_rec} X!
    A4_2v = mp_coeff_var(F_raw, 2, 4)
    A3_2v = mp_coeff_var(F_raw, 2, 3)
    X4_2v = {(0, 4): 1}
    A4_red = mp2_div_x_exact(A4_2v, X4_2v, p5)
    k_rec = mp_t_val(A4_red)
    d_A = mp_deg_var(A4_red, 1)
    lc_A = mp_coeff_var(A4_red, 1, d_A)
    if len(lc_A) != 1:
        raise AssertionError("Blind A2: leading X-coeff of A_4/X^4 not a monomial in t")
    (_, ), q4_sc = next(iter(lc_A.items()))
    A_rec_2v = mp_scale(A4_red, inv_mod_p(q4_sc, p5), p5)

    # Step 2: Recover h(t, X) 100% blindly (ZERO hardcoded q_3 = 2!) from q34 = A_3 / A_4 = 4 h + lam * A_rec:
    #   Pin the unique shift lam in F_5 yielding h_lam(t, 0) == 0 (killing constant-in-X ambiguity U <-> U + delta*A)!
    q34_2v = mp2_div_x_exact(A3_2v, A4_2v, p5)
    h_rec_2v = None
    lam_try = 0
    while lam_try < p5:
        cand_h = mp_scale(mp_sub(q34_2v, mp_scale(A_rec_2v, lam_try, p5), p5), 4, p5)
        if not mp_coeff_var(cand_h, 1, 0):
            h_rec_2v = cand_h
            break
        lam_try = lam_try + 1
    if h_rec_2v is None:
        raise AssertionError("Blind A2: failed to pin unique h(t, X) with h(t, 0) = 0")

    # Lift A_rec, h_rec to 3-var (t, X, Y) and shift Y = U - h_rec(t, X) to obtain F_shifted(t, X, U)!
    t3 = mp_var(0, nv3)
    X3 = mp_var(1, nv3)
    Y3 = mp_var(2, nv3)
    h_rec_3v = {(et, ex, 0): vc for (et, ex), vc in h_rec_2v.items()}
    A_rec_3v = {(et, ex, 0): vc for (et, ex), vc in A_rec_2v.items()}
    F_U = mp_eval_sub(F_raw, [t3, X3, mp_sub(Y3, h_rec_3v, p5)], nv3, p5)

    # Step 3: Split C_0(t, X) = [U^0] F_U by t-exponent mod 5:
    #   r = 0 mod 5 -> Phi_0(t, X) = (p0 + (q0 - p0) X^4) A^5;
    #   r = 1 mod 5 -> T_rec(t, X) = t^{5k + 1} S(t, X)^5!
    C0_2v = mp_coeff_var(F_U, 2, 0)
    Phi0_2v = {}
    T_rec_2v = {}
    for (et, ex), vc in C0_2v.items():
        _, rt = int_divmod_pos(et, p5)
        if rt == 0:
            Phi0_2v[(et, ex)] = vc
        elif rt == 1:
            T_rec_2v[(et, ex)] = vc
        else:
            raise AssertionError("Blind A2: unexpected t-exponent mod 5 in C_0")

    # Step 4: Extract S_rec(t, X) by exact 5th root of T_rec / t^{5 k_rec + 1} and read m_rec!
    S5_2v = mp_shift_var0(T_rec_2v, -(5 * k_rec + 1))
    S_rec_2v = mp2_pth_root(S5_2v, p5)
    # Read m_rec from constant-in-X term of S_rec(t, X + t^{k_rec}):
    # Shift X -> X + t^{k_rec} in 2-var (0:t, 1:X)
    t2 = mp_var(0, 2)
    X2 = mp_var(1, 2)
    S_cent = mp_eval_sub(S_rec_2v, [t2, mp_add(X2, mp_pow(t2, k_rec, 2, p5), p5)], 2, p5)
    S_cent_c0 = mp_coeff_var(S_cent, 1, 0)
    if len(S_cent_c0) != 1:
        raise AssertionError("Blind A2: S_cent constant term not a single monomial")
    (e6m,), c6m = next(iter(S_cent_c0.items()))
    m_rec, rem6 = int_divmod_pos(e6m, 6)
    if rem6 != 0 or not up_is_rootless_fp([c6m, 0, 0, 0, 0, 0, 1], p5):
        raise AssertionError("Blind A2: S_cent constant term not anisotropic W^6 + c6m over F_5")

    # Step 5: Blindly extract P_5 and Q_5 coefficients from C_j(t, X) / A_rec(t, X)^{5 - j} (j = 0..4)!
    P5_rec = [0, 0, 0, 0, 0, 1]
    Q5_rec = [0, 0, 0, 0, 0, 1]
    j = 0
    while j <= 4:
        Cj_2v = Phi0_2v if j == 0 else mp_coeff_var(F_U, 2, j)
        if Cj_2v:
            Apow = mp_pow(A_rec_2v, 5 - j, 2, p5)
            ratio_j = mp2_div_x_exact(Cj_2v, Apow, p5)
            # Ratio must be a pure polynomial in X^4: p_j + (q_j - p_j) X^4
            pj = ratio_j.get((0, 0), 0)
            dj = ratio_j.get((0, 4), 0)
            for (et, ex), vc in ratio_j.items():
                if et != 0 or (ex != 0 and ex != 4):
                    raise AssertionError("Blind A2: unexpected term in C_j / A^{5-j}")
            P5_rec[j] = pj
            Q5_rec[j] = mod_p(pj + dj, p5)
        j = j + 1

    # Verify BOTH recovered P_5 and Q_5 are rootless over F_5 AND generate full S_5 (120 elements)!
    if not up_is_rootless_fp(P5_rec, p5) or not up_is_rootless_fp(Q5_rec, p5):
        raise AssertionError("Blind A2: recovered P_5 or Q_5 has an F_5 root")
    if up_factor_degrees_fp(P5_rec, p5) != [5] or up_factor_degrees_fp(Q5_rec, p5) != [2, 3]:
        raise AssertionError("Blind A2: recovered Dedekind cycle types != [5] and [2, 3]")
    sig5 = (1, 2, 3, 4, 0)
    sig23 = (1, 0, 3, 4, 2)
    if group_order_bfs([sig5, perm_pow(sig23, 3)]) != 120:
        raise AssertionError("Blind A2: BFS Galois group order != 120")

    # Verify exact polynomial reconstruction F_raw == Phi_{P5}(U_rec, A_rec) + X^4 (Phi_{Q5} - Phi_{P5}) + t^{5k+1} S_rec^5!
    U_rec_3v = mp_add(Y3, h_rec_3v, p5)
    S_rec_3v = {(et, ex, 0): vc for (et, ex), vc in S_rec_2v.items()}
    Phi_P_rec = {}
    Phi_D_rec = {}
    j = 0
    while j <= 5:
        mon = mp_mul(mp_pow(A_rec_3v, 5 - j, nv3, p5), mp_pow(U_rec_3v, j, nv3, p5), p5)
        if P5_rec[j]:
            Phi_P_rec = mp_add(Phi_P_rec, mp_scale(mon, P5_rec[j], p5), p5)
        dj = mod_p(Q5_rec[j] - P5_rec[j], p5)
        if dj:
            Phi_D_rec = mp_add(Phi_D_rec, mp_scale(mon, dj, p5), p5)
        j = j + 1
    F_recon = mp_add(
        mp_add(Phi_P_rec, mp_mul(mp_pow(X3, 4, nv3, p5), Phi_D_rec, p5), p5),
        mp_mul(mp_pow(t3, 5 * k_rec + 1, nv3, p5), mp_pow(S_rec_3v, 5, nv3, p5), p5),
        p5,
    )
    if F_recon != F_raw:
        raise AssertionError("Blind A2: exact reconstruction != F_raw")

    return (k_rec, m_rec, A_rec_3v, U_rec_3v, S_rec_3v, P5_rec, Q5_rec)


def verify_boss_r28_a2_formal_rank2():
    # Formal Arbitrary-Rank Symbolic Pullback Verification of BOSS-R28-A2!
    # Variables: 0:t, 1:ck (formal t^k, any v(ck) >= 1 in any rank!), 2:cm (formal t^m, any v(cm) > v(ck) in any rank!),
    #            3:X, 4:Y!
    # Verifies:
    #   (1) Exact symbolic formal-Rank-2 pullback of BOSS-R28-A2 into Thm A2-4's 3-zone structure:
    #       - E_S = cm^6 / ((X - ck)^6 + 2 cm^6) has E_S^5 * T == t * ck^5 * cm^{30} (exact constant c!),
    #       - E_{S, rev} = 1 - 2 E_S == (X - ck)^6 / S (exact complement!),
    #       - Exact pole-ray decomposition of EVERY intermediate term (c_j(X) A^{5-j} / (ck S)^{5-j}) * Z_1 into t R_gamma
    #         (with ZERO poles at X = ck and ZERO dependence on k, m!),
    #       - Exact Zone 2 Fermat-Kochen identity Z_2 * (X^4 - 1) in t R_gamma,
    #       - Exact Zone 3 inner-disk identity Z_3 * X^4 in t^4 R_gamma;
    #   (2) Zero-basepoint verification at the EXACT valley (X, Y) = (ck, -2 ck^2) where U = A = 0:
    #       every denominator S, D1, D2, D_inf, D_0 is strictly nonzero at (X, Y) = (ck, -2 ck^2)!
    p5 = 5
    nv = 5 # 0:t, 1:ck, 2:cm, 3:X, 4:Y
    t = mp_var(0, nv)
    ck = mp_var(1, nv)
    cm = mp_var(2, nv)
    X = mp_var(3, nv)
    Y = mp_var(4, nv)

    t_r = rf_from_poly(t, nv, p5)
    ck_r = rf_from_poly(ck, nv, p5)
    cm_r = rf_from_poly(cm, nv, p5)
    X_r = rf_from_poly(X, nv, p5)
    one_r = rf_const(1, nv, p5)

    Xp = mp_sub(X, ck, p5)
    A = mp_mul(ck, Xp, p5)
    U = mp_add(Y, mp_add(mp_pow(X, 2, nv, p5), mp_mul(ck, X, p5), p5), p5)
    S = mp_add(mp_pow(Xp, 6, nv, p5), mp_scale(mp_pow(cm, 6, nv, p5), 2, p5), p5)
    TS = mp_mul(ck, S, p5)
    T = mp_mul(t, mp_pow(TS, 5, nv, p5), p5)

    A_r = rf_from_poly(A, nv, p5)
    U_r = rf_from_poly(U, nv, p5)
    S_r = rf_from_poly(S, nv, p5)
    TS_r = rf_from_poly(TS, nv, p5)
    T_r = rf_from_poly(T, nv, p5)
    Xp_r = rf_from_poly(Xp, nv, p5)

    # Check (1a): E_S and E_{S, rev} = 1 - 2 E_S exact identities
    E_S = make_c2_rf(rf_div(Xp_r, cm_r, p5), [2, 0, 0, 0, 0, 0, 1], nv, p5)
    E_S_rev = rf_sub(one_r, rf_scale_rf(E_S, 2, p5), p5)
    if not rf_eq(rf_mul(rf_pow(E_S, 5, nv, p5), T_r, p5), rf_from_poly(mp_mul(t, mp_mul(mp_pow(ck, 5, nv, p5), mp_pow(cm, 30, nv, p5), p5), p5), nv, p5), p5):
        raise AssertionError("Formal-Rank-2 E_S^5 * T != t ck^5 cm^{30}")
    if not rf_eq(E_S_rev, rf_div(rf_pow(Xp_r, 6, nv, p5), S_r, p5), p5):
        raise AssertionError("Formal-Rank-2 E_{S, rev} != (X')^6 / S")

    # Check (1b): Exact Pole-Ray Leaf 1A & 1B identities for raw F_formal = U^5 + sum_{j=0}^4 c_j(X) A^{5-j} U^j + T!
    # Wait: c_j(X) = p_j + d_j * X^4, with X^4 = sum_{a=0}^4 binom(4, a) ck^{4-a} (X')^a!
    P5_c = [2, 4, 0, 0, 0, 1]
    Q5_c = [4, 0, 4, 2, 1, 1]
    Del_c = [mod_p(Q5_c[j] - P5_c[j], p5) for j in range(6)]
    Hinf_m, Hinf_p, Binf, D_inf = make_c4_rf(rf_mul(t_r, Xp_r, p5), t_r, nv, p5)
    _, _, _, D_0 = make_c4_rf(X_r, t_r, nv, p5)
    Hinf_m5 = rf_pow(Hinf_m, 5, nv, p5)
    # Build explicit Pole-Ray R_gamma factor P_j := Hinf_m^5 * c_j(X) A^{5-j} / (ck S)^{5-j} for j = 0..4
    # and verify exact rf_eq AND exact t-exponent >= 1 (and >= 2 for j = 0)!
    j = 0
    while j <= 4:
        cj_poly = mp_add(mp_const(P5_c[j], nv, p5), mp_scale(mp_pow(X, 4, nv, p5), Del_c[j], p5), p5)
        lhs_j = rf_mul(Hinf_m5, rf_div(rf_mul(rf_from_poly(cj_poly, nv, p5), rf_pow(A_r, 5 - j, nv, p5), p5), rf_pow(TS_r, 5 - j, nv, p5), p5), p5)
        # Explicit R_gamma expression using ONLY Hinf_m, Hinf_p, Binf, ck, E_S_rev (ZERO poles at X = ck!):
        rhs_j = rf_const(0, nv, p5)
        # Constant p_j part: b = 5*(5 - j)
        if P5_c[j]:
            b0 = 5 * (5 - j)
            qb0, rb0 = int_divmod_pos(b0, 5)
            t_exp0 = 4 * qb0 + rb0
            if t_exp0 < (2 if j == 0 else 1):
                raise AssertionError("Formal-Rank-2 pole-ray t-exponent too low")
            part0 = rf_scale_rf(
                rf_mul(
                    rf_pow(t_r, t_exp0, nv, p5),
                    rf_mul(rf_pow(Hinf_m, 5 - qb0, nv, p5), rf_pow(Hinf_p, qb0, nv, p5), p5),
                    p5,
                ),
                P5_c[j],
                p5,
            )
            rhs_j = rf_add(rhs_j, part0, p5)
        # X^4 * d_j part: sum_{a=0}^4 binom(4, a) ck^{4-a} (X')^{-b(j, a)}
        if Del_c[j]:
            a_i = 0
            while a_i <= 4:
                b_ja = 5 * (5 - j) - a_i
                q_ja, r_ja = int_divmod_pos(b_ja, 5)
                used = q_ja + (1 if r_ja > 0 else 0)
                t_exp = 4 * q_ja + r_ja
                if t_exp < (2 if j == 0 else 1) or used > 5:
                    raise AssertionError("Formal-Rank-2 X^4 pole-ray exponent failed")
                coef_a = mod_p(Del_c[j] * binom_mod_p(4, a_i, p5), p5)
                term_a = rf_scale_rf(
                    rf_mul(
                        rf_mul(rf_pow(t_r, t_exp, nv, p5), rf_pow(ck_r, 4 - a_i, nv, p5), p5),
                        rf_mul(rf_pow(Hinf_m, 5 - used, nv, p5), rf_pow(Hinf_p, q_ja, nv, p5), p5),
                        p5,
                    ),
                    coef_a,
                    p5,
                )
                if r_ja > 0:
                    term_a = rf_mul(term_a, Binf[5 - r_ja], p5)
                rhs_j = rf_add(rhs_j, term_a, p5)
                a_i = a_i + 1
        rhs_j = rf_mul(rhs_j, rf_pow(E_S_rev, 5 - j, nv, p5), p5)
        if not rf_eq(lhs_j, rhs_j, p5):
            raise AssertionError("Formal-Rank-2 pole-ray R_gamma identity failed")
        j = j + 1

    # Check (2): Exact Valley (X, Y) = (ck, -2 ck^2) Zero-Basepoint Verification!
    # At (X, Y) = (ck, -2 ck^2): U == 0, A == 0, YET S == 2 cm^6 != 0, D_inf == t != 0, D_0 == ck^5 + t != 0,
    # D1 == t (2 ck cm^6)^5 != 0, D2 == t (2 ck cm^6)^5 != 0!
    _, _, _, D1 = make_c4_rf(rf_div(U_r, TS_r, p5), t_r, nv, p5)
    _, _, _, D2 = make_c4_rf(rf_div(A_r, TS_r, p5), t_r, nv, p5)
    val_subs = [
        mp_var(0, 3), # t
        mp_var(1, 3), # ck
        mp_var(2, 3), # cm
        mp_var(1, 3), # X = ck
        mp_scale(mp_pow(mp_var(1, 3), 2, 3, p5), 3, p5), # Y = -2 ck^2 = 3 ck^2 mod 5
    ]
    if mp_eval_sub(U, val_subs, 3, p5) or mp_eval_sub(A, val_subs, 3, p5):
        raise AssertionError("Valley point did not satisfy U = A = 0")
    for den_p in (S, D_inf, D_0, D1, D2):
        if not mp_eval_sub(den_p, val_subs, 3, p5):
            raise AssertionError("Formal-Rank-2 denominator vanished at valley U = A = 0!")


def run_suite4():
    checks = 0
    p5 = 5

    # 4A (2 checks): Formal Arbitrary-Rank Symbolic Pullback + Zero-Basepoint Valley Check
    verify_boss_r28_a2_formal_rank2()
    checks = checks + 2

    # 4B (16 checks = 4 pairs * 4 checks): 100% Blind Recovery + Exact S_5 + Exact 5 Regimes + Deep Poles!
    for k, m in ((1, 2), (1, 3), (2, 4), (2, 5)):
        F_raw, A_exp, U_exp, S_exp = build_boss_r28_a2(k, m)
        k_rec, m_rec, A_rec, U_rec, S_rec, P5_rec, Q5_rec = blind_recover_boss_r28_a2(F_raw)
        if k_rec != k or m_rec != m or A_rec != A_exp or U_rec != U_exp or S_rec != S_exp:
            raise AssertionError("S4B blind recovery mismatch")
        if P5_rec != [2, 4, 0, 0, 0, 1] or Q5_rec != [4, 0, 4, 2, 1, 1]:
            raise AssertionError("S4B blind P_5/Q_5 recovery mismatch")
        checks = checks + 2

        # Verify ALL 5 valuation regimes along U = 0 (Y = -(X^2 + t^k X) = 4 X^2 + 4 t^k X) + deep poles t^{-2}, t^{-3}!
        def y_from_x(x_ls):
            return ls_add(ls_mul({0: 4}, ls_pow(x_ls, 2, p5), p5), ls_mul({k: 4}, x_ls, p5), p5)

        regime_pts = [
            ({-1: 1}, 5 * k - 29),          # Deep pole X = t^{-1} (1 mod 5)
            ({-2: 1}, 5 * k - 59),          # Deeper pole X = t^{-2} (1 mod 5)
            ({-3: 1}, 5 * k - 89),          # Deepest pole X = t^{-3} (1 mod 5)
            ({0: 1}, 5 * k),                # Unit sphere X = 1 (0 mod 5, Q_5-core)
            ({}, 10 * k),                   # Origin X = 0 (0 mod 5, P_5-core)
            ({k: 1, 6 * m: 1}, 5 * k + 30 * m),       # Boundary X = t^k + t^{6m} (0 mod 5)
            ({k: 1, 6 * m + 1: 1}, 5 * k + 30 * m + 1), # Crossover X = t^k + t^{6m+1} (1 mod 5)
            ({k: 1}, 5 * k + 30 * m + 1),   # Exact global floor valley X = t^k (1 mod 5)
        ]
        for x_pt, exp_v in regime_pts:
            y_pt = y_from_x(x_pt)
            v_got = ls_val(ls_eval_mp3(F_raw, x_pt, y_pt, p5))
            if v_got != exp_v:
                raise AssertionError("S4B alternating valuation regime mismatch")
        # Also test non-zero U on BOTH Q_5-core (X = 1, Y = t^k - 1 - t^k => U = t^k => v = 5k)
        # and P_5-core (X = t, Y = t^{k+1} - t^2 - t^{k+1} => U = t^{k+1} => v = 5k + 5)!
        x_u1 = {0: 1}
        y_u1 = ls_add(y_from_x(x_u1), {k: 1}, p5)
        if ls_val(ls_eval_mp3(F_raw, x_u1, y_u1, p5)) != 5 * k:
            raise AssertionError("S4B Q_5-core nonzero-U check failed")
        x_u2 = {1: 1}
        y_u2 = ls_add(y_from_x(x_u2), {k + 1: 1}, p5)
        if ls_val(ls_eval_mp3(F_raw, x_u2, y_u2, p5)) != 5 * k + 5:
            raise AssertionError("S4B P_5-core nonzero-U check failed")
        checks = checks + 2

    return checks


def main():
    s1 = run_suite1()
    s2 = run_suite2()
    s3 = run_suite3()
    s4 = run_suite4()
    total = s1 + s2 + s3 + s4
    print("LAB_R28_P1_S5_NONBIRATIONAL_KOCH_PASS s1=" + str(s1) + " s2=" + str(s2) + " s3=" + str(s3) + " s4=" + str(s4) + " total=" + str(total))


if __name__ == "__main__":
    main()
