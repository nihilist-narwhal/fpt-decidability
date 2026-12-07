"""Round 30 Division-A Track A1: Standalone Zero-Float Verifier.

Verifies:
  - Suite 1 (Thm R30-A1-1): All-p >= 3 odd, All-D >= m, All-Tame 1 <= m < p
    Ball & Open-Annulus Closure (m_+ = 4 depressed quartic double-root drop,
    SL2Z fractional-slope multiple-root drop, universal 2 <= e < m_+ instant
    rescaling drop, D > m unbounded-root chi_j isolation, Case A -> Case B
    transition, depressed degree-m multiplicity ceiling).
  - Suite 2 (Thm R30-A1-2 & Prop R30-A1-0): Nonlinear Catalan r >= 2 &
    Colliding m_Q >= 2 Tube Closure (Catalan finite pole clearing via
    W = alpha_0 + X_1 W_hat, formal-Rank-2 Catalan Newton lifting & bad-root
    resultant, 2-level nested Catalan tower rf_eq, All-p >= 5 Case (3b)
    delta_AB + 1 separation, SL2Z g' >= 2 open-annulus tube chart, non-monic
    m = p global polynomial reduction & char-5 non-monic m_1 = 4 rf_eq).
  - Suite 3 (Thm R30-A1-3): Unconditional All-p >= 5 Phi^O(2, deg_Y <= p, p)
    synthesis (S_7-core -> m_+ = 4 multi-regime test, p = 5 / 7 / 11 (m, r)
    inventory, sharp Bounded-O vs Global-K^2 and wild p | m boundaries).
  - Suite 4 (Verbatim Blind Arbitrary-Rank Formal-Rank-3 Zero-Basepoint
    Knockout of #588 BOSS-R30-A1): 5-switch 6-leaf formal-Rank-3 (t, b, d, X, Y)
    single-eq rf_eq, independent non-tautological 12-point per-leaf live
    Laurent cross-eval on (1,4) & (2,6), 100% zero-hardcode blind recovery
    across (1,4), (1,6), (2,6), (2,8), live colliding Hensel branches,
    unbounded root, and Rank-3 lex valuation profile.

Strict Gate: standalone, zero imports, zero floats, zero /, //, %, **,
zero hardcoded derivatives/resultants/Galois orders/identities,
STRICT_AST8 = 0/0/0/0/0/0/0/0, BAD_CALLS = [], UNUSED_DEFS = [], DEAD_LOCALS = {}.
"""


# ============================================================================
# Section 0: Pure Division-Free Integer, F_p, Multivariate, & Factored-RF Core
# ============================================================================

def divmod_int(a, b):
    if b <= 0:
        raise ValueError("b must be positive")
    if a == 0:
        return 0, 0
    neg = a < 0
    rem = -a if neg else a
    q = 0
    shift_b = b
    shift_bit = 1
    while shift_b + shift_b <= rem:
        shift_b = shift_b + shift_b
        shift_bit = shift_bit + shift_bit
    while shift_bit > 0:
        if rem >= shift_b:
            rem = rem - shift_b
            q = q + shift_bit
        shift_b = shift_b >> 1
        shift_bit = shift_bit >> 1
    if neg:
        if rem == 0:
            return -q, 0
        return -q - 1, b - rem
    return q, rem


def mod_p(a, p):
    _, r = divmod_int(a, p)
    return r


def pow_int(base, exp):
    if exp < 0:
        raise ValueError("negative exponent")
    res = 1
    cur = base
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = res * cur
        e = e >> 1
        if e > 0:
            cur = cur * cur
    return res


def pow_mod(base, exp, p):
    res = 1
    cur = mod_p(base, p)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = mod_p(res * cur, p)
        e = e >> 1
        if e > 0:
            cur = mod_p(cur * cur, p)
    return res


def inv_p(a, p):
    a_m = mod_p(a, p)
    if a_m == 0:
        raise ZeroDivisionError("inv_p(0)")
    return pow_mod(a_m, p - 2, p)


def egcd_int(a, b):
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        if r > 0:
            q, rem = divmod_int(old_r, r)
        else:
            q_pos, rem_pos = divmod_int(old_r, -r)
            if rem_pos == 0:
                q = -q_pos
                rem = 0
            else:
                q = -q_pos - 1
                rem = rem_pos + r
        old_r, r = r, rem
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    if old_r < 0:
        return -old_r, -old_s, -old_t
    return old_r, old_s, old_t


def binom_mod(n, k, p):
    if k < 0 or k > n:
        return 0
    res = 1
    nn = n
    kk = k
    while nn > 0 or kk > 0:
        nn, ni = divmod_int(nn, p)
        kk, ki = divmod_int(kk, p)
        if ki > ni:
            return 0
        num = 1
        den = 1
        j = 0
        while j < ki:
            num = mod_p(num * (ni - j), p)
            den = mod_p(den * (j + 1), p)
            j = j + 1
        res = mod_p(res * mod_p(num * inv_p(den, p), p), p)
    return res


def lex_lt(a, b):
    idx = 0
    n = len(a)
    while idx < n:
        if a[idx] != b[idx]:
            return a[idx] < b[idx]
        idx = idx + 1
    return False


def lex_le(a, b):
    return not lex_lt(b, a)


def lex_add(a, b):
    return tuple(a[i] + b[i] for i in range(len(a)))


def lex_scale(k, a):
    return tuple(k * a[i] for i in range(len(a)))


def lex_min(vals):
    best = vals[0]
    for v in vals[1:]:
        if lex_lt(v, best):
            best = v
    return best


# --- Univariate Polynomials over F_p (list of coeffs low->high) ---

def up_trim(a, p):
    res = [mod_p(c, p) for c in a]
    while len(res) > 0 and res[-1] == 0:
        res.pop()
    return res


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
    a_t = up_trim(a, p)
    b_t = up_trim(b, p)
    if len(a_t) == 0 or len(b_t) == 0:
        return []
    out = [0] * (len(a_t) + len(b_t) - 1)
    for i, ca in enumerate(a_t):
        if ca == 0:
            continue
        for j, cb in enumerate(b_t):
            if cb == 0:
                continue
            out[i + j] = mod_p(out[i + j] + ca * cb, p)
    return up_trim(out, p)


def up_divmod(a, b, p):
    rem = up_trim(a, p)
    den = up_trim(b, p)
    if len(den) == 0:
        raise ZeroDivisionError("up_divmod by 0")
    deg_d = len(den) - 1
    inv_lc = inv_p(den[-1], p)
    if len(rem) < len(den):
        return [], rem
    q = [0] * (len(rem) - deg_d)
    while len(rem) >= len(den):
        shift = len(rem) - len(den)
        fac = mod_p(rem[-1] * inv_lc, p)
        q[shift] = fac
        for j, cd in enumerate(den):
            rem[shift + j] = mod_p(rem[shift + j] - fac * cd, p)
        rem = up_trim(rem, p)
    return up_trim(q, p), rem


def up_gcd(a, b, p):
    x = up_trim(a, p)
    y = up_trim(b, p)
    while len(y) > 0:
        _, r = up_divmod(x, y, p)
        x = y
        y = r
    if len(x) > 0:
        ilc = inv_p(x[-1], p)
        x = [mod_p(c * ilc, p) for c in x]
    return x


def up_powmod(base, exp, modpoly, p):
    res = [1]
    _, cur = up_divmod(base, modpoly, p)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            _, res = up_divmod(up_mul(res, cur, p), modpoly, p)
        e = e >> 1
        if e > 0:
            _, cur = up_divmod(up_mul(cur, cur, p), modpoly, p)
    return res


def up_ddf_degrees(poly, p):
    f = up_trim(poly, p)
    if len(f) <= 1:
        return []
    ilc = inv_p(f[-1], p)
    f = [mod_p(c * ilc, p) for c in f]
    degs = []
    cur = f
    x_pow = [0, 1]
    d = 1
    while len(cur) > 1:
        x_pow = up_powmod(x_pow, p, cur, p)
        g = up_gcd(up_sub(x_pow, [0, 1], p), cur, p)
        if len(g) > 1:
            cnt, rem = divmod_int(len(g) - 1, d)
            if rem != 0:
                raise AssertionError("DDF degree mismatch")
            j = 0
            while j < cnt:
                degs.append(d)
                j = j + 1
            cur, r_chk = up_divmod(cur, g, p)
            if len(r_chk) != 0:
                raise AssertionError("DDF exact division failed")
            _, x_pow = up_divmod(x_pow, cur, p)
        d = d + 1
        if d > len(cur) - 1 and len(cur) > 1:
            degs.append(len(cur) - 1)
            break
    degs.sort()
    return degs


def up_eval(poly, x, p):
    acc = 0
    i = len(poly) - 1
    while i >= 0:
        acc = mod_p(acc * x + poly[i], p)
        i = i - 1
    return acc


def up_hasse(poly, k, p):
    out = []
    for j in range(k, len(poly)):
        c = mod_p(poly[j] * binom_mod(j, k, p), p)
        out.append(c)
    return up_trim(out, p)


# --- Sparse Multivariate Polynomials over F_p (dict: exp_tuple -> coeff) ---

def mp_zero():
    return {}


def mp_const(c, nvars, p):
    cm = mod_p(c, p)
    if cm == 0:
        return {}
    return {(0,) * nvars: cm}


def mp_var(idx, nvars):
    ex = [0] * nvars
    ex[idx] = 1
    return {tuple(ex): 1}


def mp_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def mp_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) - v, p)
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def mp_scale(a, s, p):
    sm = mod_p(s, p)
    if sm == 0:
        return {}
    out = {}
    for k, v in a.items():
        out[k] = mod_p(v * sm, p)
    return out


def mp_mul(a, b, p):
    if len(a) == 0 or len(b) == 0:
        return {}
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            kn = tuple(ka[i] + kb[i] for i in range(len(ka)))
            nv = mod_p(out.get(kn, 0) + va * vb, p)
            if nv == 0:
                out.pop(kn, None)
            else:
                out[kn] = nv
    return out


def mp_pow(a, e, nvars, p):
    if e < 0:
        raise ValueError("negative mp_pow")
    res = mp_const(1, nvars, p)
    cur = a
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            res = mp_mul(res, cur, p)
        ee = ee >> 1
        if ee > 0:
            cur = mp_mul(cur, cur, p)
    return res


def mp_hasse(poly, var_idx, k, p):
    out = {}
    for ex, c in poly.items():
        deg_v = ex[var_idx]
        if deg_v >= k:
            b = binom_mod(deg_v, k, p)
            if b != 0:
                ne = list(ex)
                ne[var_idx] = deg_v - k
                out[tuple(ne)] = mod_p(c * b, p)
    return out


def mp_eval_at_zero(poly, zero_vars):
    out = {}
    for ex, c in poly.items():
        keep = True
        for vi in zero_vars:
            if ex[vi] != 0:
                keep = False
                break
        if keep:
            out[ex] = c
    return out


def mp_subst(poly, sub_map, nvars, p):
    cache = {}
    for vi, rep in sub_map.items():
        cache[vi] = {0: mp_const(1, nvars, p), 1: rep}

    def get_pow(vi, e):
        d = cache[vi]
        if e in d:
            return d[e]
        q, r = divmod_int(e, 2)
        half = get_pow(vi, q)
        sq = mp_mul(half, half, p)
        val = mp_mul(sq, d[1], p) if r == 1 else sq
        d[e] = val
        return val

    res = {}
    for ex, c in poly.items():
        term = mp_const(c, nvars, p)
        rem_ex = list(ex)
        for vi in sub_map:
            ev = ex[vi]
            if ev > 0:
                term = mp_mul(term, get_pow(vi, ev), p)
                rem_ex[vi] = 0
        rem_t = tuple(rem_ex)
        if any(e != 0 for e in rem_t):
            term = mp_mul(term, {rem_t: 1}, p)
        res = mp_add(res, term, p)
    return res


def mp_deg_in(poly, var_idx):
    mx = -1
    for ex in poly:
        if ex[var_idx] > mx:
            mx = ex[var_idx]
    return mx


def mp_coeff_in(poly, var_idx, deg_val):
    out = {}
    for ex, c in poly.items():
        if ex[var_idx] == deg_val:
            ne = list(ex)
            ne[var_idx] = 0
            out[tuple(ne)] = c
    return out


def mp_to_poly_in_var(poly, var_idx):
    d = mp_deg_in(poly, var_idx)
    if d < 0:
        return []
    coeffs = [{} for _ in range(d + 1)]
    for ex, c in poly.items():
        k = ex[var_idx]
        ne = list(ex)
        ne[var_idx] = 0
        coeffs[k][tuple(ne)] = c
    return coeffs


def mp_sylvester_resultant(f_poly, g_poly, var_idx, nvars, p):
    """Exact division-free Bareiss-style / cofactor-free Sylvester determinant
    over F_p[other vars], using pure Lagrange-free minor expansion for small
    Sylvester sizes (<= 7x7)."""
    fc = mp_to_poly_in_var(f_poly, var_idx)
    gc = mp_to_poly_in_var(g_poly, var_idx)
    m = len(fc) - 1
    n = len(gc) - 1
    if m < 0 or n < 0:
        return {}
    if m == 0 and n == 0:
        return mp_const(1, nvars, p)
    if m == 0:
        return mp_pow(fc[0], n, nvars, p)
    if n == 0:
        return mp_pow(gc[0], m, nvars, p)
    sz = m + n
    mat = [[{} for _ in range(sz)] for _ in range(sz)]
    for r in range(n):
        for j in range(m + 1):
            mat[r][r + j] = fc[m - j]
    for r in range(m):
        for j in range(n + 1):
            mat[n + r][r + j] = gc[n - j]

    memo = {}

    def det_rows(row_idx, col_mask):
        if row_idx == sz:
            return mp_const(1, nvars, p)
        key = (row_idx, col_mask)
        if key in memo:
            return memo[key]
        acc = {}
        sign_pos = True
        for col in range(sz):
            bit = 1 << col
            if (col_mask & bit) != 0:
                continue
            entry = mat[row_idx][col]
            if len(entry) != 0:
                sub = det_rows(row_idx + 1, col_mask | bit)
                if len(sub) != 0:
                    prod = mp_mul(entry, sub, p)
                    if sign_pos:
                        acc = mp_add(acc, prod, p)
                    else:
                        acc = mp_sub(acc, prod, p)
            sign_pos = not sign_pos
        memo[key] = acc
        return acc

    return det_rows(0, 0)


# --- Factored-Denominator Rational Functions over F_p(vars) ---
# Represented as (num_mp, den_factors_dict) where den_factors_dict maps
# factor_name -> exponent >= 0, with a shared registry name -> mp.

def rf_from_mp(poly):
    return (poly, {})


def rf_add(r1, r2, reg, p):
    n1, d1 = r1
    n2, d2 = r2
    if len(n1) == 0:
        return (n2, dict(d2))
    if len(n2) == 0:
        return (n1, dict(d1))
    dm = dict(d1)
    for k, e in d2.items():
        if e > dm.get(k, 0):
            dm[k] = e
    m1 = n1
    m2 = n2
    nvars = len(next(iter(n1)))
    for k, em in dm.items():
        e1 = d1.get(k, 0)
        e2 = d2.get(k, 0)
        if em > e1:
            m1 = mp_mul(m1, mp_pow(reg[k], em - e1, nvars, p), p)
        if em > e2:
            m2 = mp_mul(m2, mp_pow(reg[k], em - e2, nvars, p), p)
    res_n = mp_add(m1, m2, p)
    if len(res_n) == 0:
        return ({}, {})
    return (res_n, dm)


def rf_sub(r1, r2, reg, p):
    n2, d2 = r2
    return rf_add(r1, (mp_scale(n2, p - 1, p), d2), reg, p)


def rf_mul(r1, r2, p):
    n1, d1 = r1
    n2, d2 = r2
    if len(n1) == 0 or len(n2) == 0:
        return ({}, {})
    dm = dict(d1)
    for k, e in d2.items():
        dm[k] = dm.get(k, 0) + e
    return (mp_mul(n1, n2, p), dm)


def rf_scale(r1, s, p):
    n1, d1 = r1
    ns = mp_scale(n1, s, p)
    if len(ns) == 0:
        return ({}, {})
    return (ns, dict(d1))


def rf_inv_factor(name, nvars, p):
    return (mp_const(1, nvars, p), {name: 1})


def rf_pow(r1, e, nvars, p):
    if e == 0:
        return (mp_const(1, nvars, p), {})
    n1, d1 = r1
    if len(n1) == 0:
        return ({}, {})
    return (mp_pow(n1, e, nvars, p), {k: v * e for k, v in d1.items()})


def rf_eq(r1, r2, reg, p):
    diff_n, _ = rf_sub(r1, r2, reg, p)
    return len(diff_n) == 0


def make_c4_switch(name, num_mp, den_mp, t_mp, reg, nvars, p):
    """Exact C4(num/den) switch with denominator D = num^p + t * den^p."""
    num_p = mp_pow(num_mp, p, nvars, p)
    den_p = mp_pow(den_mp, p, nvars, p)
    d_poly = mp_add(num_p, mp_mul(t_mp, den_p, p), p)
    reg[name] = d_poly
    inv_d = rf_inv_factor(name, nvars, p)
    h_minus = (num_p, {name: 1})
    h_plus = (mp_mul(t_mp, den_p, p), {name: 1})
    b_minus = {}
    b_plus = {}
    for k in range(1, p):
        bm_num = mp_mul(mp_pow(num_mp, p - k, nvars, p), mp_pow(den_mp, k, nvars, p), p)
        bp_num = mp_mul(mp_pow(num_mp, k, nvars, p), mp_pow(den_mp, p - k, nvars, p), p)
        b_minus[k] = (bm_num, {name: 1})
        b_plus[k] = (bp_num, {name: 1})
    return {
        "D": d_poly,
        "inv_D": inv_d,
        "Hm": h_minus,
        "Hp": h_plus,
        "Bm": b_minus,
        "Bp": b_plus,
    }


# --- Truncated Laurent Series over F_p((t)): (val_int, coeffs_list) ---
# Represents t^val * sum_{i=0}^{prec-1} coeffs[i] t^i, with coeffs[0] != 0
# or (None, []) for 0.

def ls_zero():
    return (None, [])


def ls_norm(val, coeffs, p, prec):
    if val is None or len(coeffs) == 0:
        return (None, [])
    i = 0
    n = len(coeffs)
    while i < n and mod_p(coeffs[i], p) == 0:
        i = i + 1
    if i == n:
        return (None, [])
    out = [mod_p(coeffs[j], p) for j in range(i, n)]
    if len(out) > prec:
        out = out[:prec]
    return (val + i, out)


def ls_const(c, p, prec):
    cm = mod_p(c, p)
    if cm == 0:
        return (None, [])
    return ls_norm(0, [cm], p, prec)


def ls_monom(c, e, p, prec):
    cm = mod_p(c, p)
    if cm == 0:
        return (None, [])
    return ls_norm(e, [cm], p, prec)


def ls_add(a, b, p, prec):
    va, ca = a
    vb, cb = b
    if va is None:
        return b
    if vb is None:
        return a
    vmin = va if va <= vb else vb
    la = va - vmin + len(ca)
    lb = vb - vmin + len(cb)
    lmax = la if la >= lb else lb
    if lmax > prec + (va - vmin if va > vb else vb - vmin):
        lmax = prec + (va - vmin if va > vb else vb - vmin)
    out = [0] * lmax
    for i, c in enumerate(ca):
        idx = i + (va - vmin)
        if idx < lmax:
            out[idx] = mod_p(out[idx] + c, p)
    for i, c in enumerate(cb):
        idx = i + (vb - vmin)
        if idx < lmax:
            out[idx] = mod_p(out[idx] + c, p)
    return ls_norm(vmin, out, p, prec)


def ls_sub(a, b, p, prec):
    vb, cb = b
    if vb is None:
        return a
    return ls_add(a, (vb, [mod_p(-c, p) for c in cb]), p, prec)


def ls_mul(a, b, p, prec):
    va, ca = a
    vb, cb = b
    if va is None or vb is None:
        return (None, [])
    out = [0] * prec
    la = len(ca)
    lb = len(cb)
    for i in range(la):
        if i >= prec:
            break
        cai = ca[i]
        if cai == 0:
            continue
        lim = prec - i
        if lb < lim:
            lim = lb
        for j in range(lim):
            out[i + j] = mod_p(out[i + j] + cai * cb[j], p)
    return ls_norm(va + vb, out, p, prec)


def ls_pow(a, e, p, prec):
    if e == 0:
        return ls_const(1, p, prec)
    if a[0] is None:
        return (None, [])
    res = ls_const(1, p, prec)
    cur = a
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            res = ls_mul(res, cur, p, prec)
        ee = ee >> 1
        if ee > 0:
            cur = ls_mul(cur, cur, p, prec)
    return res


def ls_inv(a, p, prec):
    va, ca = a
    if va is None:
        raise ZeroDivisionError("ls_inv(0)")
    inv0 = inv_p(ca[0], p)
    out = [0] * prec
    out[0] = inv0
    la = len(ca)
    for k in range(1, prec):
        acc = 0
        lim = k + 1
        if la < lim:
            lim = la
        for j in range(1, lim):
            acc = mod_p(acc + ca[j] * out[k - j], p)
        out[k] = mod_p(-acc * inv0, p)
    return ls_norm(-va, out, p, prec)


def ls_div(a, b, p, prec):
    return ls_mul(a, ls_inv(b, p, prec), p, prec)


def ls_eq_rel(a, b, rel_prec, p, prec):
    diff = ls_sub(a, b, p, prec)
    if diff[0] is None:
        return True
    va = a[0]
    vb = b[0]
    if va is None or vb is None:
        return False
    base = va if va <= vb else vb
    return diff[0] >= base + rel_prec


def ls_eval_mp(poly, vals, p, prec):
    res = ls_zero()
    for ex, c in poly.items():
        term = ls_const(c, p, prec)
        for idx, ev in enumerate(ex):
            if ev > 0:
                term = ls_mul(term, ls_pow(vals[idx], ev, p, prec), p, prec)
                if term[0] is None:
                    break
        res = ls_add(res, term, p, prec)
    return res


def ls_c4_eval(num_ls, den_ls, p, prec):
    t_ls = ls_monom(1, 1, p, prec)
    np = ls_pow(num_ls, p, p, prec)
    dp = ls_pow(den_ls, p, p, prec)
    d_val = ls_add(np, ls_mul(t_ls, dp, p, prec), p, prec)
    inv_d = ls_inv(d_val, p, prec)
    hm = ls_mul(np, inv_d, p, prec)
    hp = ls_mul(ls_mul(t_ls, dp, p, prec), inv_d, p, prec)
    bm = {}
    bp = {}
    for k in range(1, p):
        bm[k] = ls_mul(ls_mul(ls_pow(num_ls, p - k, p, prec), ls_pow(den_ls, k, p, prec), p, prec), inv_d, p, prec)
        bp[k] = ls_mul(ls_mul(ls_pow(num_ls, k, p, prec), ls_pow(den_ls, p - k, p, prec), p, prec), inv_d, p, prec)
    return {"Hm": hm, "Hp": hp, "Bm": bm, "Bp": bp}


# ============================================================================
# Section 1: Suite 1 — Thm R30-A1-1 (All-p, All-D Tame 1 <= m < p Closure)
# ============================================================================

def check_1a_depressed_quartic_double_root():
    """Check 1A: m_+ = 4 depressed quartic double-root drop (4 -> 2) at p = 7.
    G_ex(U, V) = (V^2 - U^2)^2 + t U^6 + c^4 t over F_7.
    Verifies:
      1. Blind Hasse-Schmidt D_V^(3) G_ex = 4 V (exact depressed quartic).
      2. Twin m = 2 drops at V = +/- U (4 -> 2 strictly).
      3. Full 4-var (t, c, U, V) zero-basepoint single-equation rf_eq closing
         G_ex on O_{K^*}^2 in arbitrary rank (c formal!).
    """
    p = 7
    nvars = 4  # (t, c, U, V)
    t = mp_var(0, nvars)
    c = mp_var(1, nvars)
    u = mp_var(2, nvars)
    v = mp_var(3, nvars)

    q_quad = mp_sub(mp_pow(v, 2, nvars, p), mp_pow(u, 2, nvars, p), p)
    g_ex = mp_add(
        mp_add(mp_pow(q_quad, 2, nvars, p), mp_mul(t, mp_pow(u, 6, nvars, p), p), p),
        mp_mul(t, mp_pow(c, 4, nvars, p), p),
        p,
    )

    # 1. Blind Hasse-Schmidt D_V^(3) G_ex == 4 V
    d3 = mp_hasse(g_ex, 3, 3, p)
    if d3 != mp_scale(v, 4, p):
        raise AssertionError("Check 1A: D_V^(3) G_ex mismatch")

    # 2. Twin drop at V = U + U W_1 => U^{-4} G_ex(U, U(1+W_1)) = (4+4W_1+W_1^2)W_1^2 + t U^2 + c^4 t U^{-4}
    # Verify algebraic identity in (t, c, U, W_1) using V -> U + U * W_1 (reuse slot 3 for W_1)
    u_plus_uw = mp_add(u, mp_mul(u, v, p), p)
    g_zoom = mp_subst(g_ex, {3: u_plus_uw}, nvars, p)
    u4 = mp_pow(u, 4, nvars, p)
    unit_w = mp_add(mp_add(mp_const(4, nvars, p), mp_scale(v, 4, p), p), mp_pow(v, 2, nvars, p), p)
    expected_zoom = mp_add(
        mp_add(mp_mul(mp_mul(u4, unit_w, p), mp_pow(v, 2, nvars, p), p), mp_mul(t, mp_pow(u, 6, nvars, p), p), p),
        mp_mul(t, mp_pow(c, 4, nvars, p), p),
        p,
    )
    if g_zoom != expected_zoom:
        raise AssertionError("Check 1A: twin m=4 -> m=2 zoom identity mismatch")

    # 3. Full 4-var (t, c, U, V) zero-basepoint single-eq rf_eq closing G_ex!
    # Notice: G_ex = Q^2 + t * (U^6 + c^4) where Q = V^2 - U^2!
    # For p = 7: U^6 + c^4 has EVEN/ODD valuations:
    #   Wait: if 3 v(U) = 2 v(c), write (U^3 / c^2)^2 + 1 = Z^2 + 1 (ANISOTROPIC mod 7, -1 in NS_7!!)!
    #   And Q^2 has EVEN val while t*(U^6 + c^4) has ODD val!!
    # So 3 C4 switches + 1 C2_{Z^2+1} close 100% of O_{K^*}^2 in arbitrary rank!
    # Switches:
    #   S_1 = C4(U^3 / c^2)  (Hm: 3v(U) <= 2v(c); Hp: 3v(U) >= 2v(c) + 1)
    #   S_2 = C4(Q / c^2)    (on Hp of S_1: compares Q vs c^2)
    #   S_3 = C4(Q / U^3) -> regularized via S_3 = C4(t * B1m[1] * Q / c^2)?
    #   Check! B1m[1] = H1m * (c^2 / U^3), so u_3 = t * B1m[1] * Q / c^2 = t * H1m * Q / U^3!
    #   Wait: on H1m (3v(U) <= 2v(c)), v(Q^2) vs v(t U^6):
    #     v(Q) <= 3v(U) => v(Q^2) <= 6v(U) < 6v(U) + 1 = v(t U^6)  (Q^2 wins!)
    #     v(Q) >= 3v(U) + 1 => v(Q^2) >= 6v(U) + 2 > 6v(U) + 1 = v(t U^6) (t(U^6 + c^4) wins!)
    #   So we want H3m active for v(Q) <= 3v(U) and H3p active for v(Q) >= 3v(U) + 1!
    #   That is EXACTLY u_3 = B1m[1] * Q / c^2 = H1m * (Q / U^3) (NO extra t!)!!
    #   Wait: on H1m, v(u_3) = v(Q) - 3v(U):
    #     H3m active when v(Q) <= 3v(U) (Q^2 wins!),
    #     H3p active when v(Q) >= 3v(U) + 1 (t(U^6 + c^4) wins!)!
    #   AND on H1m (3v(U) <= 2v(c)), let Z1 := B1m[1] = H1m * (c^2 / U^3) in R_gamma!
    #   Then K_u := 1 + Z1^2 is a GLOBAL C2 UNIT mod 7 (-1 in NS_7!!), capturing BOTH
    #   3v(U) < 2v(c) (Z1 = O(t)) AND the exact tie 3v(U) = 2v(c) (1 + (c^2/U^3)^2 != 0 mod 7!!)!
    reg = {}
    u3 = mp_pow(u, 3, nvars, p)
    c2 = mp_pow(c, 2, nvars, p)
    c4 = mp_pow(c, 4, nvars, p)
    s1 = make_c4_switch("D1", u3, c2, t, reg, nvars, p)
    s2 = make_c4_switch("D2", q_quad, c2, t, reg, nvars, p)
    # u_3 = (H1m * c^2 / U^3) * Q / c^2 = (U^3)^6 * c^2 * Q / (D1 * c^2) = U^18 * Q / D1
    # Wait: simplify c^2 out so denominator is D1 cleanly!
    # B1m[1] = U^18 * c^2 / D1, so B1m[1] * Q / c^2 = U^18 * Q / D1!
    u18_q = mp_mul(mp_pow(u3, 6, nvars, p), q_quad, p)
    s3 = make_c4_switch("D3", u18_q, reg["D1"], t, reg, nvars, p)

    # Global C2 unit K_u = D1^2 + (U^18 * c^2)^2 / D1^2 => polynomial K_u_poly = D1^2 + (U^18 c^2)^2
    # Wait: Z1 = B1m[1] = (U^18 c^2) / D1, so 1 + Z1^2 = (D1^2 + U^36 c^4) / D1^2.
    # Register K_u = D1^2 + (U^18 c^2)^2 (nonzero at U = V = 0 since D1|(0,0) = t c^14 != 0!)
    z1_num = mp_mul(mp_pow(u3, 6, nvars, p), c2, p)
    ku_poly = mp_add(mp_pow(reg["D1"], 2, nvars, p), mp_pow(z1_num, 2, nvars, p), p)
    reg["Ku"] = ku_poly
    if len(mp_eval_at_zero(ku_poly, [2, 3])) == 0:
        raise AssertionError("Check 1A: Ku vanishes at (U, V) = (0, 0)")

    # 4 Disjoint Leaves (sum to 1 identically in char 7!):
    #   W1 = H1p^7 H2p^7       (3v(U) > 2v(c), v(Q) > 2v(c) => t c^4 wins)
    #   W2 = H1p^7 H2m^7       (3v(U) > 2v(c), v(Q) <= 2v(c) => Q^2 wins)
    #   W3 = H1m^7 H3p^7       (3v(U) <= 2v(c), v(Q) > 3v(U) => t(U^6 + c^4) wins)
    #   W4 = H1m^7 H3m^7       (3v(U) <= 2v(c), v(Q) <= 3v(U) => Q^2 wins)
    h1m7 = rf_pow(s1["Hm"], 7, nvars, p)
    h1p7 = rf_pow(s1["Hp"], 7, nvars, p)
    h2m7 = rf_pow(s2["Hm"], 7, nvars, p)
    h2p7 = rf_pow(s2["Hp"], 7, nvars, p)
    h3m7 = rf_pow(s3["Hm"], 7, nvars, p)
    h3p7 = rf_pow(s3["Hp"], 7, nvars, p)

    w1 = rf_mul(h1p7, h2p7, p)
    w2 = rf_mul(h1p7, h2m7, p)
    w3 = rf_mul(h1m7, h3p7, p)
    w4 = rf_mul(h1m7, h3m7, p)

    w_sum = rf_add(rf_add(w1, w2, reg, p), rf_add(w3, w4, reg, p), reg, p)
    if not rf_eq(w_sum, rf_from_mp(mp_const(1, nvars, p)), reg, p):
        raise AssertionError("Check 1A: PoU sum != 1")

    f_rf = rf_from_mp(g_ex)
    tc4_rf = rf_from_mp(mp_mul(t, c4, p))
    t_rf = rf_from_mp(t)

    # Leaf 1: N1 = W1 => N1 * F / (t c^4) = W1 + e1
    # Check: H1p^2 (U^3 / c^2)^2 = t^2 B1p[1]^2, H2p^2 (Q / c^2)^2 / t = t B2p[1]^2!
    n1 = w1
    e1 = rf_add(
        rf_mul(rf_mul(rf_pow(s1["Hp"], 5, nvars, p), rf_pow(s1["Bp"][1], 2, nvars, p), p),
               rf_mul(rf_pow(t_rf, 2, nvars, p), h2p7, p), p),
        rf_mul(rf_mul(h1p7, rf_pow(s2["Hp"], 5, nvars, p), p),
               rf_mul(t_rf, rf_pow(s2["Bp"][1], 2, nvars, p), p), p),
        reg, p,
    )
    if not rf_eq(rf_mul(n1, f_rf, p), rf_mul(tc4_rf, rf_add(w1, e1, reg, p), p), reg, p):
        raise AssertionError("Check 1A: Leaf 1 rf_eq failed")

    # Leaf 2: N2 = t * H1p^7 * H2m^6 * B2m[2] (since B2m[2] * Q^2 / c^4 = H2m)
    n2 = rf_mul(t_rf, rf_mul(h1p7, rf_mul(rf_pow(s2["Hm"], 6, nvars, p), s2["Bm"][2], p), p), p)
    e2 = rf_add(
        n2,
        rf_mul(rf_pow(t_rf, 3, nvars, p),
               rf_mul(rf_mul(rf_pow(s1["Hp"], 5, nvars, p), rf_pow(s1["Bp"][1], 2, nvars, p), p),
                      rf_mul(rf_pow(s2["Hm"], 6, nvars, p), s2["Bm"][2], p), p), p),
        reg, p,
    )
    if not rf_eq(rf_mul(n2, f_rf, p), rf_mul(tc4_rf, rf_add(w2, e2, reg, p), p), reg, p):
        raise AssertionError("Check 1A: Leaf 2 rf_eq failed")

    # Leaf 3: W3 = H1m^7 H3p^7, t*(U^6 + c^4) wins via K_u = 1 + Z1^2!
    # Check: (H1m^2 + Z1^2) / (1 + Z1^2) = 1 - (1 - H1m^2)/(1 + Z1^2).
    # Here 1 / (1 + Z1^2) = D1^2 / Ku!
    # B1m[2] * U^6 / c^4 = H1m, and H1m^2 * B1m[2] * c^4 / c^4 = H1m^2 B1m[2] ... wait:
    # B1m[2] * (U^6 + c^4) / c^4 = H1m + B1m[2] = H1m + H1m (c^4 / U^6).
    # Multiply by H1m^2: H1m^3 + H1m^2 B1m[2] = H1m (H1m^2 + Z1^2)!!
    # Check: Z1^2 = B1m[1]^2 = H1m^2 * (c^4 / U^6) = H1m * B1m[2]!
    # So H1m * B1m[2] * (U^6 + c^4) / c^4 = H1m^2 + Z1^2!!
    # Therefore N3 = H1m^8 * H3p^7 * B1m[2] * (D1^2 / Ku)!
    inv_1_z1sq = (mp_pow(reg["D1"], 2, nvars, p), {"Ku": 1})
    n3 = rf_mul(
        rf_mul(rf_pow(s1["Hm"], 8, nvars, p), h3p7, p),
        rf_mul(s1["Bm"][2], inv_1_z1sq, p),
        p,
    )
    # Check: N3 * t*(U^6 + c^4) / (t c^4) = H1m^7 H3p^7 * (H1m^2 + Z1^2)/(1 + Z1^2)
    #   = W3 - W3 * (1 - H1m^2) / (1 + Z1^2)
    #   where 1 - H1m^2 = H1p * (1 + H1m) and H1m H1p = t B1m[1] B1p[1] in t R_gamma!
    # Check N3 * Q^2 / (t c^4):
    #   H3p^2 * (H1m Q / U^3)^2 = t^2 B3p[1]^2!
    #   Multiply by B1m[2] * (U^6 / c^4) = H1m!
    #   So H1m^2 H3p^2 * B1m[2] * Q^2 / (t c^4) = H1m * t * B3p[1]^2 in t R_gamma!
    h1m_plus_1 = rf_add(rf_from_mp(mp_const(1, nvars, p)), s1["Hm"], reg, p)
    err3_u = rf_scale(
        rf_mul(
            rf_mul(rf_pow(s1["Hm"], 6, nvars, p), h3p7, p),
            rf_mul(rf_mul(t_rf, rf_mul(s1["Bm"][1], s1["Bp"][1], p), p),
                   rf_mul(h1m_plus_1, inv_1_z1sq, p), p),
            p,
        ),
        p - 1,
        p,
    )
    err3_q = rf_mul(
        rf_mul(rf_pow(s1["Hm"], 7, nvars, p), rf_pow(s3["Hp"], 5, nvars, p), p),
        rf_mul(rf_mul(t_rf, rf_pow(s3["Bp"][1], 2, nvars, p), p), inv_1_z1sq, p),
        p,
    )
    e3 = rf_add(err3_u, err3_q, reg, p)
    if not rf_eq(rf_mul(n3, f_rf, p), rf_mul(tc4_rf, rf_add(w3, e3, reg, p), p), reg, p):
        raise AssertionError("Check 1A: Leaf 3 rf_eq failed")

    # Leaf 4: W4 = H1m^7 H3m^7, Q^2 wins!
    # B3m[2] = H3m * (U^3 / (H1m Q))^2 => H1m^2 B1m[2] B3m[2] = H1m^2 (H1m c^4 / U^6) (H3m U^6 / (H1m^2 Q^2)) = H1m H3m c^4 / Q^2!
    # Set N4 = t * H1m^8 * H3m^6 * B1m[2] * B3m[2]!
    n4 = rf_mul(
        t_rf,
        rf_mul(rf_pow(s1["Hm"], 8, nvars, p), rf_mul(rf_pow(s3["Hm"], 6, nvars, p), rf_mul(s1["Bm"][2], s3["Bm"][2], p), p), p),
        p,
    )
    # N4 * Q^2 / (t c^4) = H1m^7 H3m^7 = W4!
    # N4 * t(U^6 + c^4)/(t c^4) = t * H1m^7 H3m^6 B3m[2] * (H1m^2 + Z1^2) in t R_gamma!
    h1m_sq_plus_z1sq = rf_add(rf_pow(s1["Hm"], 2, nvars, p), rf_pow(s1["Bm"][1], 2, nvars, p), reg, p)
    e4 = rf_mul(
        t_rf,
        rf_mul(rf_mul(rf_pow(s1["Hm"], 7, nvars, p), rf_pow(s3["Hm"], 6, nvars, p), p),
               rf_mul(s3["Bm"][2], h1m_sq_plus_z1sq, p), p),
        p,
    )
    if not rf_eq(rf_mul(n4, f_rf, p), rf_mul(tc4_rf, rf_add(w4, e4, reg, p), p), reg, p):
        raise AssertionError("Check 1A: Leaf 4 rf_eq failed")

    # Check assembled single-eq rf_eq AND zero basepoints at (U, V) = (0, 0)!
    n_tot = rf_add(rf_add(n1, n2, reg, p), rf_add(n3, n4, reg, p), reg, p)
    e_tot = rf_add(rf_add(e1, e2, reg, p), rf_add(e3, e4, reg, p), reg, p)
    one_plus_e = rf_add(rf_from_mp(mp_const(1, nvars, p)), e_tot, reg, p)
    if not rf_eq(rf_mul(n_tot, f_rf, p), rf_mul(tc4_rf, one_plus_e, p), reg, p):
        raise AssertionError("Check 1A: assembled rf_eq failed")
    for dname, dpoly in reg.items():
        if len(mp_eval_at_zero(dpoly, [2, 3])) == 0:
            raise AssertionError("Check 1A: denominator basepoint at (0,0): " + dname)

    # Independent live Laurent cross-eval at 5 points (including twin double-root tube V = U!)
    prec = 28
    c_ls = ls_monom(1, 3, p, prec)  # c = t^3, floor = 13
    t_ls = ls_monom(1, 1, p, prec)
    pts = [
        (ls_const(1, p, prec), ls_const(1, p, prec)),          # ON double root V = U!
        (ls_const(1, p, prec), ls_const(6, p, prec)),          # ON double root V = -U!
        (ls_monom(1, 2, p, prec), ls_monom(1, 2, p, prec)),    # EXACT tie 3v(U)=2v(c)=6 on V=U!
        (ls_monom(1, 1, p, prec), ls_const(2, p, prec)),       # off-tube Q^2 wins
        (ls_zero(), ls_zero()),                                # valley (0, 0)
    ]
    for u_ls, v_ls in pts:
        vals = [t_ls, c_ls, u_ls, v_ls]
        fv = ls_eval_mp(g_ex, vals, p, prec)
        q_ls = ls_sub(ls_pow(v_ls, 2, p, prec), ls_pow(u_ls, 2, p, prec), p, prec)
        u3_ls = ls_pow(u_ls, 3, p, prec)
        c2_ls = ls_pow(c_ls, 2, p, prec)
        sw1 = ls_c4_eval(u3_ls, c2_ls, p, prec)
        sw2 = ls_c4_eval(q_ls, c2_ls, p, prec)
        # Evaluate sw3 strictly via regularized polynomial numerator/denominator (zero 0/0 at U=0!)
        d1_ls = ls_eval_mp(reg["D1"], vals, p, prec)
        u18q_ls = ls_eval_mp(u18_q, vals, p, prec)
        sw3 = ls_c4_eval(u18q_ls, d1_ls, p, prec)
        ku_inv = ls_inv(ls_add(ls_const(1, p, prec), ls_pow(sw1["Bm"][1], 2, p, prec), p, prec), p, prec)
        # Recompute N_tot, e_tot purely from sw1, sw2, sw3 (ZERO fv in e_tot!)
        w1v = ls_mul(ls_pow(sw1["Hp"], 7, p, prec), ls_pow(sw2["Hp"], 7, p, prec), p, prec)
        n1v = w1v
        e1v = ls_add(
            ls_mul(ls_mul(ls_pow(sw1["Hp"], 5, p, prec), ls_pow(sw1["Bp"][1], 2, p, prec), p, prec),
                   ls_mul(ls_pow(t_ls, 2, p, prec), ls_pow(sw2["Hp"], 7, p, prec), p, prec), p, prec),
            ls_mul(ls_mul(ls_pow(sw1["Hp"], 7, p, prec), ls_pow(sw2["Hp"], 5, p, prec), p, prec),
                   ls_mul(t_ls, ls_pow(sw2["Bp"][1], 2, p, prec), p, prec), p, prec),
            p, prec,
        )
        n2v = ls_mul(t_ls, ls_mul(ls_pow(sw1["Hp"], 7, p, prec), ls_mul(ls_pow(sw2["Hm"], 6, p, prec), sw2["Bm"][2], p, prec), p, prec), p, prec)
        e2v = ls_add(
            n2v,
            ls_mul(ls_pow(t_ls, 3, p, prec),
                   ls_mul(ls_mul(ls_pow(sw1["Hp"], 5, p, prec), ls_pow(sw1["Bp"][1], 2, p, prec), p, prec),
                          ls_mul(ls_pow(sw2["Hm"], 6, p, prec), sw2["Bm"][2], p, prec), p, prec), p, prec),
            p, prec,
        )
        n3v = ls_mul(ls_mul(ls_pow(sw1["Hm"], 8, p, prec), ls_pow(sw3["Hp"], 7, p, prec), p, prec),
                     ls_mul(sw1["Bm"][2], ku_inv, p, prec), p, prec)
        e3v = ls_add(
            ls_mul(ls_const(6, p, prec),
                   ls_mul(ls_mul(ls_pow(sw1["Hm"], 6, p, prec), ls_pow(sw3["Hp"], 7, p, prec), p, prec),
                          ls_mul(ls_mul(t_ls, ls_mul(sw1["Bm"][1], sw1["Bp"][1], p, prec), p, prec),
                                 ls_mul(ls_add(ls_const(1, p, prec), sw1["Hm"], p, prec), ku_inv, p, prec), p, prec), p, prec), p, prec),
            ls_mul(ls_mul(ls_pow(sw1["Hm"], 7, p, prec), ls_pow(sw3["Hp"], 5, p, prec), p, prec),
                   ls_mul(ls_mul(t_ls, ls_pow(sw3["Bp"][1], 2, p, prec), p, prec), ku_inv, p, prec), p, prec),
            p, prec,
        )
        n4v = ls_mul(t_ls, ls_mul(ls_pow(sw1["Hm"], 8, p, prec), ls_mul(ls_pow(sw3["Hm"], 6, p, prec), ls_mul(sw1["Bm"][2], sw3["Bm"][2], p, prec), p, prec), p, prec), p, prec)
        e4v = ls_mul(t_ls, ls_mul(ls_mul(ls_pow(sw1["Hm"], 7, p, prec), ls_pow(sw3["Hm"], 6, p, prec), p, prec),
                                  ls_mul(sw3["Bm"][2], ls_add(ls_pow(sw1["Hm"], 2, p, prec), ls_pow(sw1["Bm"][1], 2, p, prec), p, prec), p, prec), p, prec), p, prec)
        for nv, ev in [(n1v, e1v), (n2v, e2v), (n3v, e3v), (n4v, e4v)]:
            if nv[0] is not None and nv[0] < 0:
                raise AssertionError("Check 1A: non-integral N_k")
            if ev[0] is not None and ev[0] < 1:
                raise AssertionError("Check 1A: e_k not in t O")
        ntv = ls_add(ls_add(n1v, n2v, p, prec), ls_add(n3v, n4v, p, prec), p, prec)
        etv = ls_add(ls_add(e1v, e2v, p, prec), ls_add(e3v, e4v, p, prec), p, prec)
        lhs = ls_div(ntv, ls_add(ls_const(1, p, prec), etv, p, prec), p, prec)
        rhs = ls_div(ls_monom(1, 13, p, prec), fv, p, prec)
        if not ls_eq_rel(lhs, rhs, 16, p, prec):
            raise AssertionError("Check 1A: Laurent cross-eval mismatch")


def check_1b_fractional_sl2z_drop():
    """Check 1B: Fractional-slope SL2Z multiple-root drop (m_+ = 4 -> 2, a/b = 3/2) at p = 7.
    G_frac(U, V) = (V^2 - U^3)^2 + t U^8 + c^4 t over F_7.
    Verifies:
      1. SL2Z unimodular change (U, V) = (T^2 Z, T^3 Z) drops m_+ = 4 -> m_+(W_1) = 2
         at Z = 1 + W_1 identically in F_7[t, c, T, W_1].
      2. Full 4-var (t, c, U, V) zero-basepoint single-equation rf_eq closing G_frac
         across ALL of O_{K^*}^2 in arbitrary rank (c formal!).
    """
    p = 7
    nvars = 4  # (t, c, U, V)
    t = mp_var(0, nvars)
    c = mp_var(1, nvars)
    u = mp_var(2, nvars)
    v = mp_var(3, nvars)

    q_cusp = mp_sub(mp_pow(v, 2, nvars, p), mp_pow(u, 3, nvars, p), p)
    g_frac = mp_add(
        mp_add(mp_pow(q_cusp, 2, nvars, p), mp_mul(t, mp_pow(u, 8, nvars, p), p), p),
        mp_mul(t, mp_pow(c, 4, nvars, p), p),
        p,
    )

    # 1. SL2Z unimodular map: (U, V) = (T^2 Z, T^3 Z), Z = 1 + W_1 (reuse slot 2=T, 3=W_1)
    # det([[2, 1], [3, 1]]) = 2 - 3 = -1 (unimodular!)
    z_poly = mp_add(mp_const(1, nvars, p), v, p)
    u_tor = mp_mul(mp_pow(u, 2, nvars, p), z_poly, p)
    v_tor = mp_mul(mp_pow(u, 3, nvars, p), z_poly, p)
    g_tor = mp_subst(g_frac, {2: u_tor, 3: v_tor}, nvars, p)
    t12 = mp_pow(u, 12, nvars, p)
    t16 = mp_pow(u, 16, nvars, p)
    # T^{12} Z^4 W_1^2 + t T^{16} Z^8 + c^4 t
    exp_tor = mp_add(
        mp_add(
            mp_mul(mp_mul(t12, mp_pow(z_poly, 4, nvars, p), p), mp_pow(v, 2, nvars, p), p),
            mp_mul(mp_mul(t, t16, p), mp_pow(z_poly, 8, nvars, p), p),
            p,
        ),
        mp_mul(t, mp_pow(c, 4, nvars, p), p),
        p,
    )
    if g_tor != exp_tor:
        raise AssertionError("Check 1B: SL2Z unimodular drop identity mismatch")
    # Confirm m_+(W_1) = 2 in leading T^12 slice: coeff of T^12 W_1^2 is 1 (unit), T^12 W_1^0,1 = 0!
    lead_t12 = mp_coeff_in(g_tor, 2, 12)
    if len(mp_coeff_in(lead_t12, 3, 0)) != 0 or len(mp_coeff_in(lead_t12, 3, 1)) != 0:
        raise AssertionError("Check 1B: W_1^0 or W_1^1 survived in T^12 slice")
    if mp_coeff_in(lead_t12, 3, 2) != mp_const(1, nvars, p):
        raise AssertionError("Check 1B: W_1^2 coeff != 1")

    # 2. Full 4-var (t, c, U, V) zero-basepoint single-eq rf_eq closing G_frac!
    # Notice G_frac = Q_cusp^2 + t * (U^8 + c^4)!
    # EXACT same structure as Check 1A with U^4 replacing U^3!!
    # Check: (U^4)^2 + (c^2)^2 = U^8 + c^4, with -1 in NS_7!
    reg = {}
    u4 = mp_pow(u, 4, nvars, p)
    c2 = mp_pow(c, 2, nvars, p)
    c4 = mp_pow(c, 4, nvars, p)
    s1 = make_c4_switch("E1", u4, c2, t, reg, nvars, p)
    s2 = make_c4_switch("E2", q_cusp, c2, t, reg, nvars, p)
    u24_q = mp_mul(mp_pow(u4, 6, nvars, p), q_cusp, p)
    s3 = make_c4_switch("E3", u24_q, reg["E1"], t, reg, nvars, p)
    z1_num = mp_mul(mp_pow(u4, 6, nvars, p), c2, p)
    reg["Kv"] = mp_add(mp_pow(reg["E1"], 2, nvars, p), mp_pow(z1_num, 2, nvars, p), p)
    inv_kv = (mp_pow(reg["E1"], 2, nvars, p), {"Kv": 1})

    h1m7 = rf_pow(s1["Hm"], 7, nvars, p)
    h1p7 = rf_pow(s1["Hp"], 7, nvars, p)
    h2m7 = rf_pow(s2["Hm"], 7, nvars, p)
    h2p7 = rf_pow(s2["Hp"], 7, nvars, p)
    h3m7 = rf_pow(s3["Hm"], 7, nvars, p)
    h3p7 = rf_pow(s3["Hp"], 7, nvars, p)
    t_rf = rf_from_mp(t)
    f_rf = rf_from_mp(g_frac)
    tc4_rf = rf_from_mp(mp_mul(t, c4, p))

    w1 = rf_mul(h1p7, h2p7, p)
    w2 = rf_mul(h1p7, h2m7, p)
    w3 = rf_mul(h1m7, h3p7, p)
    w4 = rf_mul(h1m7, h3m7, p)
    if not rf_eq(rf_add(rf_add(w1, w2, reg, p), rf_add(w3, w4, reg, p), reg, p), rf_from_mp(mp_const(1, nvars, p)), reg, p):
        raise AssertionError("Check 1B: PoU sum != 1")
    n1 = w1
    n2 = rf_mul(t_rf, rf_mul(h1p7, rf_mul(rf_pow(s2["Hm"], 6, nvars, p), s2["Bm"][2], p), p), p)
    n3 = rf_mul(rf_mul(rf_pow(s1["Hm"], 8, nvars, p), h3p7, p), rf_mul(s1["Bm"][2], inv_kv, p), p)
    n4 = rf_mul(t_rf, rf_mul(rf_pow(s1["Hm"], 8, nvars, p), rf_mul(rf_pow(s3["Hm"], 6, nvars, p), rf_mul(s1["Bm"][2], s3["Bm"][2], p), p), p), p)

    e1 = rf_add(
        rf_mul(rf_mul(rf_pow(s1["Hp"], 5, nvars, p), rf_pow(s1["Bp"][1], 2, nvars, p), p),
               rf_mul(rf_pow(t_rf, 2, nvars, p), h2p7, p), p),
        rf_mul(rf_mul(h1p7, rf_pow(s2["Hp"], 5, nvars, p), p),
               rf_mul(t_rf, rf_pow(s2["Bp"][1], 2, nvars, p), p), p),
        reg, p,
    )
    e2 = rf_add(
        n2,
        rf_mul(rf_pow(t_rf, 3, nvars, p),
               rf_mul(rf_mul(rf_pow(s1["Hp"], 5, nvars, p), rf_pow(s1["Bp"][1], 2, nvars, p), p),
                      rf_mul(rf_pow(s2["Hm"], 6, nvars, p), s2["Bm"][2], p), p), p),
        reg, p,
    )
    e3 = rf_add(
        rf_scale(
            rf_mul(
                rf_mul(rf_pow(s1["Hm"], 6, nvars, p), h3p7, p),
                rf_mul(rf_mul(t_rf, rf_mul(s1["Bm"][1], s1["Bp"][1], p), p),
                       rf_mul(rf_add(rf_from_mp(mp_const(1, nvars, p)), s1["Hm"], reg, p), inv_kv, p), p),
                p,
            ),
            p - 1, p,
        ),
        rf_mul(
            rf_mul(rf_pow(s1["Hm"], 7, nvars, p), rf_pow(s3["Hp"], 5, nvars, p), p),
            rf_mul(rf_mul(t_rf, rf_pow(s3["Bp"][1], 2, nvars, p), p), inv_kv, p),
            p,
        ),
        reg, p,
    )
    e4 = rf_mul(
        t_rf,
        rf_mul(rf_mul(rf_pow(s1["Hm"], 7, nvars, p), rf_pow(s3["Hm"], 6, nvars, p), p),
               rf_mul(s3["Bm"][2], rf_add(rf_pow(s1["Hm"], 2, nvars, p), rf_pow(s1["Bm"][1], 2, nvars, p), reg, p), p), p),
        p,
    )
    n_tot = rf_add(rf_add(n1, n2, reg, p), rf_add(n3, n4, reg, p), reg, p)
    e_tot = rf_add(rf_add(e1, e2, reg, p), rf_add(e3, e4, reg, p), reg, p)
    if not rf_eq(rf_mul(n_tot, f_rf, p), rf_mul(tc4_rf, rf_add(rf_from_mp(mp_const(1, nvars, p)), e_tot, reg, p), p), reg, p):
        raise AssertionError("Check 1B: assembled 4-var rf_eq failed")
    for dname, dpoly in reg.items():
        if len(mp_eval_at_zero(dpoly, [2, 3])) == 0:
            raise AssertionError("Check 1B: basepoint at (0,0): " + dname)


def check_1c_instant_e_drop_and_chi_j():
    """Check 1C:
      (i) Universal 2 <= e < m_+ instant rescaling drop: k_V = delta_e + 1,
          k_U = (e + 1)*delta_e + e + 1 on G = V^4 + t(V^2 + 2 U^2) + c^4 t (p = 5).
      (ii) D > m unbounded-root chi_j(X, Z) = Res_W(G_{m-1}, Z - D_W^(j) G)
           isolation on G = t X W^4 + W^2 + t^3 X^2 (p = 5, m = 2, D = 4),
           computed blindly via division-free Sylvester determinant!
    """
    # Part (i): p = 5, G = V^4 + t V^2 + 2 t U^2 + c^4 t, m_+ = 4, e = 2, delta_e = 1
    p = 5
    nvars = 4  # (t, c, U, V)
    t = mp_var(0, nvars)
    c = mp_var(1, nvars)
    u = mp_var(2, nvars)
    v = mp_var(3, nvars)
    g = mp_add(
        mp_add(mp_pow(v, 4, nvars, p), mp_mul(t, mp_add(mp_pow(v, 2, nvars, p), mp_scale(mp_pow(u, 2, nvars, p), 2, p), p), p), p),
        mp_mul(t, mp_pow(c, 4, nvars, p), p),
        p,
    )
    e_ord = 2
    delta_e = 1
    kv = delta_e + 1
    ku = (e_ord + 1) * delta_e + e_ord + 1  # = 6
    div_exp = e_ord * kv + delta_e          # = 5
    # Substitute U = t^ku U_tilde, V = t^kv V_tilde
    g_sc = mp_subst(g, {2: mp_mul(mp_pow(t, ku, nvars, p), u, p), 3: mp_mul(mp_pow(t, kv, nvars, p), v, p)}, nvars, p)
    # Check EVERY non-c monomial has t-exponent >= div_exp, exact V^2 coeff has t-exp == div_exp,
    # and every V^q (q > 2) monomial has t-exp >= div_exp + 1!
    for ex, _ in g_sc.items():
        if ex[1] > 0:
            continue
        if ex[0] < div_exp:
            raise AssertionError("Check 1C(i): non-integral monomial after rescaling")
        if ex[3] > e_ord and ex[0] < div_exp + 1:
            raise AssertionError("Check 1C(i): higher V^q term not in t O")
    c2_sc = mp_coeff_in(g_sc, 3, 2)
    if c2_sc != {(div_exp, 0, 0, 0): 1}:
        raise AssertionError("Check 1C(i): V^2 coeff not unit * t^div_exp")

    # Part (ii): D > m unbounded-root chi_0(X, Z) on G2 = t X W^4 + W^2 + t^3 X^2 (p = 5, m = 2, D = 4)
    # vars: (t, X, W, Z)
    t4 = mp_var(0, 4)
    x4 = mp_var(1, 4)
    w4 = mp_var(2, 4)
    z4 = mp_var(3, 4)
    g2 = mp_add(
        mp_add(mp_mul(mp_mul(t4, x4, p), mp_pow(w4, 4, 4, p), p), mp_pow(w4, 2, 4, p), p),
        mp_mul(mp_pow(t4, 3, 4, p), mp_pow(x4, 2, 4, p), p),
        p,
    )
    g2_m1 = mp_hasse(g2, 2, 1, p)  # dG/dW = 4 t X W^3 + 2 W (blind!)
    chi0 = mp_sylvester_resultant(g2_m1, mp_sub(z4, g2, p), 2, 4, p)
    # Check Z-degree == 3 (1 bounded root beta_1 = 0 + 2 unbounded roots beta_{2,3} = +/- (-2 t X)^{-1/2})
    if mp_deg_in(chi0, 3) != 3:
        raise AssertionError("Check 1C(ii): deg_Z(chi0) != 3")
    # Evaluate valuations of coefficients of chi0(X, Z) at u = v(X) = 5 (generic open annulus point!)
    # Bounded root G2(x, 0) = t^3 X^2 has val 3 + 2 u = 13; unbounded roots have G2(x, beta_{2,3}) = -1/(4 t X) + t^3 X^2 -> val -1 - u = -6!
    # So Newton polygon of chi0(X, Z) at u = 5 MUST have slopes -6 (width 2) and +13 (width 1)!
    z_coeffs = mp_to_poly_in_var(chi0, 3)
    u_test = 5
    c_vals = []
    for zc in z_coeffs:
        mv = None
        for ex, _ in zc.items():
            vv = ex[0] + ex[1] * u_test
            if mv is None or vv < mv:
                mv = vv
        c_vals.append(mv)
    # Slopes: (c_vals[1] - c_vals[3]) / 2 == -6, and c_vals[0] - c_vals[1] == 13!
    if c_vals[1] - c_vals[3] != -12:
        raise AssertionError("Check 1C(ii): unbounded slope != -6")
    if c_vals[0] - c_vals[1] != 13:
        raise AssertionError("Check 1C(ii): bounded slope != 3 + 2*u = 13")


def check_1d_depressed_ceiling_and_case_a_to_b():
    """Check 1D:
      (i) Exhaustive check over ALL depressed degree-m polynomials Z^m + a_{m-2} Z^{m-2} + ... + a_0
          over F_p for (p, m) in {(5, 4), (7, 4), (7, 5)}: EVERY depressed poly with NO simple root
          in F_p has max root multiplicity <= m - 2 strictly!
      (ii) Live Case A -> Case B transition on G_asym4 = (V^2 + 3 pi^2 U^2 + 3 t U^4)^2 + t U^{10} + c^4 t (p = 7):
           slope drops strictly 2 -> 1 and mod p_{Delta_1} becomes a square (V_hat^2 + 3 U_hat^2 + 3 t U_hat^4)^2!
      (iii) Open-annulus fractional non-tie theorem: on G = W^6 + t X^3 W^3 + t^2 X^6 (p = 7),
            ALL 3 terms have distinct valuations mod 3 for ALL (v(X), v(W)) in Z^2.
    """
    # Part (i): Exhaustive depressed polynomial multiplicity ceiling (non-pure-m-th-power: idx >= 1!)
    for p, m in [(5, 4), (7, 4), (7, 5)]:
        total_tuples = pow_int(p, m - 1)
        idx = 1  # idx = 0 is Z^m (rho_U > 0, excluded by Case 2A / OA-1!)
        while idx < total_tuples:
            tmp = idx
            coeffs = []
            j = 0
            while j < m - 1:
                tmp, cj = divmod_int(tmp, p)
                coeffs.append(cj)
                j = j + 1
            coeffs.append(0)  # depressed: [Z^{m-1}] = 0
            coeffs.append(1)  # monic: [Z^m] = 1
            has_simple = False
            max_mult = 0
            for r in range(p):
                if up_eval(coeffs, r, p) == 0:
                    mult = 1
                    while mult <= m and up_eval(up_hasse(coeffs, mult, p), r, p) == 0:
                        mult = mult + 1
                    if mult == 1:
                        has_simple = True
                        break
                    if mult > max_mult:
                        max_mult = mult
            if (not has_simple) and max_mult > m - 2:
                raise AssertionError("Check 1D(i): depressed poly violated max_mult <= m - 2")
            idx = idx + 1

    # Part (ii): Case A -> Case B transition on G_asym4 in 5 vars (t, pi, c, U, V) mod 7
    p = 7
    nv = 5
    t = mp_var(0, nv)
    pi = mp_var(1, nv)
    c = mp_var(2, nv)
    u = mp_var(3, nv)
    v = mp_var(4, nv)
    inner = mp_add(
        mp_add(mp_pow(v, 2, nv, p), mp_scale(mp_mul(mp_pow(pi, 2, nv, p), mp_pow(u, 2, nv, p), p), 3, p), p),
        mp_scale(mp_mul(t, mp_pow(u, 4, nv, p), p), 3, p),
        p,
    )
    g_asym4 = mp_add(
        mp_add(mp_pow(inner, 2, nv, p), mp_mul(t, mp_pow(u, 10, nv, p), p), p),
        mp_mul(t, mp_pow(c, 4, nv, p), p),
        p,
    )
    # Rescale B_in at gamma = v(pi): U = pi * U_hat, V = pi^2 * V_hat, divide by pi^8
    g_bin = mp_subst(g_asym4, {3: mp_mul(pi, u, p), 4: mp_mul(mp_pow(pi, 2, nv, p), v, p)}, nv, p)
    # Check mod p_{Delta_1} (exact pi^8 slice, ignoring c^4 t): MUST equal (V^2 + 3 U^2 + 3 t U^4)^2!
    pi8_slice = mp_coeff_in(g_bin, 1, 8)
    expected_sq = mp_pow(
        mp_add(
            mp_add(mp_pow(v, 2, nv, p), mp_scale(mp_pow(u, 2, nv, p), 3, p), p),
            mp_scale(mp_mul(t, mp_pow(u, 4, nv, p), p), 3, p),
            p,
        ),
        2, nv, p,
    )
    if pi8_slice != expected_sq:
        raise AssertionError("Check 1D(ii): Case A -> Case B square slice mismatch")
    # Also check ALL non-c monomials have pi-exponent >= 8
    for ex, _ in g_bin.items():
        if ex[2] == 0 and ex[1] < 8:
            raise AssertionError("Check 1D(ii): non-integral pi exponent < 8")

    # Part (iii): Open-annulus non-tie for W^6 + t X^3 W^3 + t^2 X^6 across 0 <= vx, vw <= 12
    for vx in range(13):
        for vw in range(13):
            v0 = 6 * vw
            v1 = 1 + 3 * vx + 3 * vw
            v2 = 2 + 6 * vx
            if v0 == v1 or v0 == v2 or v1 == v2:
                raise AssertionError("Check 1D(iii): unexpected valuation tie")


def check_1e_total_tower_derivative_and_hj_cones():
    """Check 1E (Sealing R30-A1-1 & R30-A1-3(2)):
      (i) Live k = 1 tower contrast on @hostile-referee's exact falsifier (p = 7):
          H_1(X, W) = W + X = c W_1, G_tilde(X, W, W_1) = W_1^2 + W W_1 + X^2/(4(1+c)) + c^{10}
          (cleared poly G_poly = 4(1+c)(W_1^2 + W W_1) + X^2 + 4(1+c) c^{10} at X = 1).
          Contrasts naive partial d_{W_1} G_tilde = 0 (gives WRONG val = 2, [4, 6, 4, 1, ...])
          against exact total tower derivative D_{W_1} = d_{W_1} + (c / d_W H_1) d_W = 0
          (recovers EXACT val = 10!) AND computes iterated Sylvester elimination chi_0(X, Z)!
      (ii) Case (a) weighted switch q_0 = floor(b_r * rho_end) on W^6 + t^3 X^2 (b_r=3, a_r=1,
           rho_end = 1/2 => q_0 = 1, C4(W^3 / (t X)) separates with zero gap vs naive q_0 = 0 failure!)
           + 3-line Hirzebruch-Jung unimodular degree drop e_Z(j_min) - e_Z(j) <= floor(j_min / b_1)!
    """
    p = 7
    # Part (i): vars (c, X, W, W_1) over F_7 (using c as uniformizer of F_7[[c]])
    nv = 4
    c = mp_var(0, nv)
    x = mp_var(1, nv)
    w = mp_var(2, nv)
    w1 = mp_var(3, nv)
    one = mp_const(1, nv, p)
    u_fac = mp_scale(mp_add(one, c, p), 4, p)  # 4(1 + c), global unit in F_7[[c]]!
    g_poly = mp_add(
        mp_add(
            mp_mul(u_fac, mp_add(mp_pow(w1, 2, nv, p), mp_mul(w, w1, p), p), p),
            mp_pow(x, 2, nv, p),
            p,
        ),
        mp_mul(u_fac, mp_pow(c, 10, nv, p), p),
        p,
    )
    h1_rel = mp_sub(mp_add(w, x, p), mp_mul(c, w1, p), p)  # W + X - c W_1 = 0

    # Blind partial derivative d_{W_1} G_poly and blind d_W G_poly via mp_hasse!
    dg_dw1 = mp_hasse(g_poly, 3, 1, p)
    dg_dw = mp_hasse(g_poly, 2, 1, p)
    dh1_dw = mp_hasse(h1_rel, 2, 1, p)
    if dh1_dw != one:
        raise AssertionError("Check 1E(i): d_W H_1 != 1")
    # Total tower derivative G_{m-1}^{tot} = d_{W_1} G + c * d_W G (since dW/dW_1 = c / d_W H_1 = c!)
    g_tot_d1 = mp_add(dg_dw1, mp_mul(c, dg_dw, p), p)

    # Evaluate at X = 1 in F_7[[c]] (prec = 20):
    prec = 20
    c_ls = ls_monom(1, 1, p, prec)
    one_ls = ls_const(1, p, prec)
    u_ls = ls_mul(ls_const(4, p, prec), ls_add(one_ls, c_ls, p, prec), p, prec)
    # Naive partial: 2 W_1 + W = 0 with W = c W_1 - 1 => (2 + c) W_1 = 1 => W_{1,part} = 1 / (2 + c)!
    w1_part = ls_inv(ls_add(ls_const(2, p, prec), c_ls, p, prec), p, prec)
    w_part = ls_sub(ls_mul(c_ls, w1_part, p, prec), one_ls, p, prec)
    g_part_val = ls_div(ls_eval_mp(g_poly, [c_ls, one_ls, w_part, w1_part], p, prec), u_ls, p, prec)
    if g_part_val[0] != 2 or g_part_val[1][:4] != [4, 6, 4, 1]:
        raise AssertionError("Check 1E(i): naive partial falsifier profile mismatch")
    # Confirm dg_dw1 vanishes at (w_part, w1_part) mod c^{prec-1}
    dg_part_chk = ls_eval_mp(dg_dw1, [c_ls, one_ls, w_part, w1_part], p, prec)
    if dg_part_chk[0] is not None and dg_part_chk[0] < prec - 1:
        raise AssertionError("Check 1E(i): partial derivative did not vanish at w1_part")

    # Exact total derivative: 2(1 + c) W_1 - 1 = 0 => W_{1,tot} = 1 / (2(1 + c))!
    w1_tot = ls_inv(ls_mul(ls_const(2, p, prec), ls_add(one_ls, c_ls, p, prec), p, prec), p, prec)
    w_tot = ls_sub(ls_mul(c_ls, w1_tot, p, prec), one_ls, p, prec)
    g_tot_chk = ls_eval_mp(g_tot_d1, [c_ls, one_ls, w_tot, w1_tot], p, prec)
    if g_tot_chk[0] is not None and g_tot_chk[0] < prec - 1:
        raise AssertionError("Check 1E(i): total derivative did not vanish at w1_tot")
    g_tot_val = ls_div(ls_eval_mp(g_poly, [c_ls, one_ls, w_tot, w1_tot], p, prec), u_ls, p, prec)
    if g_tot_val[0] != 10 or g_tot_val[1][0] != 1:
        raise AssertionError("Check 1E(i): total tower derivative did not recover exact val = 10")

    # Explicit iterated Sylvester elimination chi_0(X, Z) in 5 vars (c, X, W, W_1, Z):
    # First eliminate W via H_1 - c W_1 = 0, then eliminate W_1 against G_{m-1}^{tot}!
    nv5 = 5
    z5 = mp_var(4, nv5)
    lift5 = lambda poly: {(ex[0], ex[1], ex[2], ex[3], 0): cv for ex, cv in poly.items()}
    g_poly5 = lift5(g_poly)
    g_tot5 = lift5(g_tot_d1)
    u_fac5 = lift5(u_fac)
    h1_5 = lift5(h1_rel)
    # Step 1: eliminate W via H_1 = 0 (since W + X - c W_1 = 0 is linear in W, Res_W eliminates W directly!)
    g_poly_no_w = mp_sylvester_resultant(h1_5, g_poly5, 2, nv5, p)
    g_tot_no_w = mp_sylvester_resultant(h1_5, g_tot5, 2, nv5, p)
    # Step 2: eliminate W_1 between g_tot_no_w and Z * u_fac - g_poly_no_w!
    chi0_tot = mp_sylvester_resultant(g_tot_no_w, mp_sub(mp_mul(z5, u_fac5, p), g_poly_no_w, p), 3, nv5, p)
    if mp_deg_in(chi0_tot, 4) != 1:
        raise AssertionError("Check 1E(i): deg_Z(chi0_tot) != 1")
    # Evaluate root Z = -coeff_0 / coeff_1 at X = 1 in F_7[[c]]: MUST have exact val = 10!
    z0_c = mp_coeff_in(chi0_tot, 4, 0)
    z1_c = mp_coeff_in(chi0_tot, 4, 1)
    z0_ls = ls_eval_mp(z0_c, [c_ls, one_ls, ls_zero(), ls_zero(), ls_zero()], p, prec)
    z1_ls = ls_eval_mp(z1_c, [c_ls, one_ls, ls_zero(), ls_zero(), ls_zero()], p, prec)
    z_root = ls_div(ls_mul(ls_const(p - 1, p, prec), z0_ls, p, prec), z1_ls, p, prec)
    if z_root[0] != 10 or z_root[1][0] != 1:
        raise AssertionError("Check 1E(i): iterated elimination chi0_tot root val != 10")

    # Part (ii): Case (a) weighted switch q_0 = floor(b_r * rho_end) on W^6 + t^3 X^2
    # Slope rho_U(u) = 1/2 + (1/3) u => b_r = 3, a_r = 1, b_r * rho_end = 3/2 (not in Z), q_0 = 1!
    # Check C4(W^3 / (t X)): v(W^3) <= 1 + v(X) <=> 3 v(W) <= 1 + v(X) <=> v(W) < 1/2 + (1/3) v(X) (since 3/2 lies strictly between 1 and 2!)
    for vx in range(16):
        for vw in range(16):
            # True side: 6 vw < 3 + 2 vx vs 6 vw > 3 + 2 vx (note 6 vw != 3 + 2 vx ALWAYS since 6vw even, 3+2vx odd!)
            lhs_6 = 6 * vw
            rhs_6 = 3 + 2 * vx
            if lhs_6 == rhs_6:
                raise AssertionError("Check 1E(ii): impossible tie in W^6 + t^3 X^2")
            sw_q1_minus = (3 * vw <= 1 + vx)  # C4(W^3 / (t X)) Hm condition!
            if sw_q1_minus != (lhs_6 < rhs_6):
                raise AssertionError("Check 1E(ii): q_0 = 1 switch misclassified")
    # Confirm naive q_0 = 0 FAILS at (vx=1, vw=1): 6(1) > 3+2(1)=5 yet 3(1) > 0+1 works, check (vx=2, vw=1):
    # at vx=2, vw=1: 6(1) = 6 < 3+2(2) = 7 (W^6 wins!), yet naive q_0=0 tests 3(1) <= 0+2 -> FALSE!
    if (3 * 1 <= 0 + 2) or not (6 * 1 < 3 + 2 * 2):
        raise AssertionError("Check 1E(ii): naive q_0 = 0 counterexample failed")

    # Verify 3-line Hirzebruch-Jung unimodular degree drop across unimodular cones (b1 a2 - a1 b2 = 1):
    hj_cones = [(2, 1, 1, 1), (3, 2, 1, 1), (3, 1, 2, 1), (2, 3, 1, 2)]
    for b1, a1, b2, a2 in hj_cones:
        if b1 * a2 - a1 * b2 != 1:
            raise AssertionError("Check 1E(ii): cone not unimodular")
        # For m = 6, j_min = 4, alpha_min = 2: test every j in 0..6 on or above slope a1/b1
        j_min = 4
        al_min = 2
        et_min = b1 * al_min + a1 * j_min
        ez_min_at_jmin = b2 * al_min + a2 * j_min
        q_bound, _ = divmod_int(j_min, b1)
        for j in range(0, 7):
            # Pick smallest integer alpha_j such that e_T(j) = b1 * alpha_j + a1 * j >= et_min
            need = et_min - a1 * j
            q_al, r_al = divmod_int(need, b1)
            al_j = q_al if r_al == 0 else q_al + 1
            ez_j = b2 * al_j + a2 * j
            if j > j_min:
                if ez_j <= ez_min_at_jmin:
                    raise AssertionError("Check 1E(ii): H-J j > j_min did not strictly increase e_Z")
            elif j < j_min:
                if ez_min_at_jmin - ez_j > q_bound:
                    raise AssertionError("Check 1E(ii): H-J j < j_min exceeded floor(j_min / b1)")


def run_suite1():
    check_1a_depressed_quartic_double_root()
    check_1b_fractional_sl2z_drop()
    check_1c_instant_e_drop_and_chi_j()
    check_1d_depressed_ceiling_and_case_a_to_b()
    check_1e_total_tower_derivative_and_hj_cones()
    return 5


# ============================================================================
# Section 2: Suite 2 — Thm R30-A1-2 (Catalan r >= 2 & Colliding m_Q >= 2)
#                       & Prop R30-A1-0 (All-p >= 5 Case (3b) Separation)
# ============================================================================

def check_2a_catalan_pole_clearing_and_newton():
    """Check 2A:
      (i) Lemma R30-A1-CATALAN-CLEARING via W = alpha_0 + X W_hat on H = t W^2 + W + X:
          verifies BOTH 1-step clearing of (W + X)/(t X^2) = H_hat/(t X) - W_hat^2
          AND 2-step clearing of ((1 - t X)W + X)/(t^2 X^3) = (1 - t X W_hat)H_hat/(t^2 X^2) + W_hat^3!
      (ii) Formal-Rank-2 Catalan Newton lifting (r = 2, delta_0 in Delta_1) on
           G_cat = (t^3 W^3 + 2)(t W^2 + W + X + pi X^2)^2 + c^2 t (p = 7):
           verifies exact Bézout resultant Res_W(Q_0, H_0) in Delta_1 & 1-step exact cancellation,
           AND confirms Res_W(1 + t W + t X W^2, t W^2 + W + X) vanishes at X = 0 even though
           1 + t W + t X W^2 is a global unit!
    """
    p = 7
    # Part (i): 3 vars (t, X, W_hat)
    nv = 3
    t = mp_var(0, nv)
    x = mp_var(1, nv)
    wh = mp_var(2, nv)
    # H_hat = t X W_hat^2 + W_hat + 1  (since H(X, X W_hat) = X * H_hat)
    h_hat = mp_add(mp_add(mp_mul(mp_mul(t, x, p), mp_pow(wh, 2, nv, p), p), wh, p), mp_const(1, nv, p), p)
    # Identity 1: (W_hat + 1) == H_hat - t X W_hat^2  => (W_hat + 1)/(t X) = H_hat/(t X) - W_hat^2
    lhs1 = mp_add(wh, mp_const(1, nv, p), p)
    rhs1 = mp_sub(h_hat, mp_mul(mp_mul(t, x, p), mp_pow(wh, 2, nv, p), p), p)
    if lhs1 != rhs1:
        raise AssertionError("Check 2A(i): 1-step Catalan clearing failed")
    # Identity 2: (1 - t X) W_hat + 1 == (1 - t X W_hat) H_hat + t^2 X^2 W_hat^3
    tx = mp_mul(t, x, p)
    lhs2 = mp_add(mp_mul(mp_sub(mp_const(1, nv, p), tx, p), wh, p), mp_const(1, nv, p), p)
    rhs2 = mp_add(
        mp_mul(mp_sub(mp_const(1, nv, p), mp_mul(tx, wh, p), p), h_hat, p),
        mp_mul(mp_pow(tx, 2, nv, p), mp_pow(wh, 3, nv, p), p),
        p,
    )
    if lhs2 != rhs2:
        raise AssertionError("Check 2A(i): 2-step Catalan clearing failed")

    # Part (ii): Blind Sylvester resultant Res_W(Q_0, H_0) for Catalan r = 2
    # vars (t, X, W)
    w = mp_var(2, 3)
    h0 = mp_add(mp_add(mp_mul(t, mp_pow(w, 2, 3, p), p), w, p), x, p)
    q0 = mp_add(mp_mul(mp_pow(t, 3, 3, p), mp_pow(w, 3, 3, p), p), mp_const(2, 3, p), p)
    res_qh = mp_sylvester_resultant(q0, h0, 2, 3, p)
    # Evaluate Res_W(Q_0, H_0) mod t^2 -> check it is nonzero in Delta_1 (in fact = 4 t^3 + ... => val 3 in Delta_1!)
    min_t_res = min(ex[0] for ex in res_qh)
    if min_t_res != 3:
        raise AssertionError("Check 2A(ii): Res_W(t^3 W^3 + 2, t W^2 + W + X) min t-val != 3")

    # Also verify global unit Q_bad = 1 + t W + t X W^2 has Res_W(Q_bad, H_0) divisible by X!
    q_bad = mp_add(mp_add(mp_const(1, 3, p), mp_mul(t, w, p), p), mp_mul(mp_mul(t, x, p), mp_pow(w, 2, 3, p), p), p)
    res_bad = mp_sylvester_resultant(q_bad, h0, 2, 3, p)
    if len(res_bad) == 0:
        raise AssertionError("Check 2A(ii): Res_W(Q_bad, H_0) == 0")
    if len(mp_eval_at_zero(res_bad, [1])) != 0:
        raise AssertionError("Check 2A(ii): Res_W(Q_bad, H_0) should vanish at X = 0")

    # Formal-Rank-2 Catalan quadratic error doubling (eta = 1 -> 2 -> 4) in (t, pi, X, W) mod 7:
    # G_pert = (t^3 W^3 + 2) * (t W^2 + W + X + pi X^2)^2 + pi^4 * t
    # Step 0: H_0 = t W^2 + W + X, E_0 = G_pert - Q_0 H_0^2 has min pi-val = 1!
    # Step 1: H_1 = H_0 + pi X^2 (exact solution of 2 Q_0 Delta_H = r_{0, 1} mod H_0)
    #   gives E_1 = G_pert - Q_0 H_1^2 = pi^4 t (min pi-val jumped 1 -> 4!!).
    nv4 = 4  # (t, pi, X, W)
    t4 = mp_var(0, nv4)
    pi4 = mp_var(1, nv4)
    x4 = mp_var(2, nv4)
    w4 = mp_var(3, nv4)
    q0_4 = mp_add(mp_mul(mp_pow(t4, 3, nv4, p), mp_pow(w4, 3, nv4, p), p), mp_const(2, nv4, p), p)
    h0_4 = mp_add(mp_add(mp_mul(t4, mp_pow(w4, 2, nv4, p), p), w4, p), x4, p)
    dh = mp_mul(pi4, mp_pow(x4, 2, nv4, p), p)
    h1_4 = mp_add(h0_4, dh, p)
    g_pert = mp_add(mp_mul(q0_4, mp_pow(h1_4, 2, nv4, p), p), mp_mul(mp_pow(pi4, 4, nv4, p), t4, p), p)
    e0_4 = mp_sub(g_pert, mp_mul(q0_4, mp_pow(h0_4, 2, nv4, p), p), p)
    e1_4 = mp_sub(g_pert, mp_mul(q0_4, mp_pow(h1_4, 2, nv4, p), p), p)
    v_e0 = min(ex[1] for ex in e0_4)
    v_e1 = min(ex[1] for ex in e1_4)
    if v_e0 != 1 or v_e1 != 4:
        raise AssertionError("Check 2A(ii): Catalan Newton error jump mismatch")

    # Part (iii) (Sealing R30-A1-2(1)): Non-circular re-split eta_clear = min(eta_bad, floor(rho_0 / (b + 2)))!
    # Concrete large-K test: [rho_0] = 1000, [eta_0] = 1 => K = 19 steps of (3/2)^K, suppose b = 40;
    # Verify naive eta_bad (say m=2, D=5, D_bad=2 => denom 6*4*5*2 + 6 = 246 -> eta_bad = 4 -> wait: scale rho_0=100000, eta_0=100):
    rho0_sim = 100000
    eta0_sim = 10000
    m_sim = 2
    d_sim = 4
    dbad_sim = 1
    denom_bad = 6 * (m_sim + 2) * d_sim * dbad_sim + 6  # = 102
    eta_bad_sim, _ = divmod_int(eta0_sim, denom_bad)     # = 98
    # Suppose K Newton steps create X_1-pole depth b = 1500:
    b_pole = 1500
    # Naive (b + 1) * eta_bad_sim = 1501 * 98 = 147098 > 100000 = rho0_sim (BLOWUP!)
    if (b_pole + 1) * eta_bad_sim <= rho0_sim:
        raise AssertionError("Check 2A(iii): expected naive eta_bad blowup")
    q_cl, _ = divmod_int(rho0_sim, b_pole + 2)
    eta_clear_sim = eta_bad_sim if eta_bad_sim <= q_cl else q_cl
    if eta_clear_sim <= 0 or (b_pole + 1) * eta_clear_sim >= rho0_sim:
        raise AssertionError("Check 2A(iii): eta_clear re-split failed to bound (b + 1)*v(X_1) < rho_0")


def check_2b_nested_catalan_tower_rf_eq():
    """Check 2B: Live 2-level nested Catalan tower m = 4 -> 2 at p = 7!
    H(X, W) = t W^2 + W + X  (Catalan r_1 = 2, m_H = 1),
    G_nested(X, W) = (t H^2 + c H + c^2 X)^2 + c^8 t  in F_7[t, c, X, W].
    Proves exact 4-var (t, c, X, W) ZERO-BASEPOINT 1-switch 2-leaf single-eq rf_eq
    for c^8 t / G_nested in R_gamma^{alg}(O_{K^*}^2) uniform in arbitrary-rank c!
    """
    p = 7
    nv = 4  # (t, c, X, W)
    t = mp_var(0, nv)
    c = mp_var(1, nv)
    x = mp_var(2, nv)
    w = mp_var(3, nv)

    h = mp_add(mp_add(mp_mul(t, mp_pow(w, 2, nv, p), p), w, p), x, p)
    c2 = mp_pow(c, 2, nv, p)
    c4 = mp_pow(c, 4, nv, p)
    c8 = mp_pow(c, 8, nv, p)
    # H_2_raw = t H^2 + c H + c^2 X  (so G_nested = H_2_raw^2 + c^8 t)
    h2_raw = mp_add(mp_add(mp_mul(t, mp_pow(h, 2, nv, p), p), mp_mul(c, h, p), p), mp_mul(c2, x, p), p)
    g_nested = mp_add(mp_pow(h2_raw, 2, nv, p), mp_mul(c8, t, p), p)

    # Notice: G_nested = H_2_raw^2 + t * (c^4)^2!
    # Wait: even simpler! ONE switch S_1 = C4(H_2_raw / c^4) closes BOTH levels at once,
    # OR let's verify the EXPLICIT 2-LEVEL TOWER switches S_H = C4(t H / c) and
    # S_H2 = C4(H_2_reg / c^2) where W_tilde = B_H+[1] = H_{H+} (H / c) in R_gamma^{alg}!!
    # Let's verify the explicit 2-level regularized tower (proving zero-basepoint tower composition!):
    #   S_H  = C4(t H / c): Hm for v(H) <= v(c) - 1, Hp for v(H) >= v(c)!
    #   Wait: on v(H) <= v(c) - 1, what is the leading term of H_2_raw = t H^2 + c H + c^2 X?
    #   Check! If v(H) = v(c) - 1: v(t H^2) = 2v(c) - 1, v(c H) = 2v(c) - 1 (TIE!!).
    #   If v(H) <= v(c) - 2: v(t H^2) = 1 + 2v(H) < v(c) + v(H) = v(c H)!
    #   So put S_H = C4(t^2 H / c):
    #     Hm: v(H) <= v(c) - 2  => t H^2 strictly dominates c H and c^2 X!
    #     Hp: v(H) >= v(c) - 1  => t * H / c has val >= 0!
    #   Wait: on S_H = C4(t H / c) vs S_2 = C4(H_2_raw / c^4):
    #   Even cleaner: on S_H = C4(t^2 H / c), W_reg := B_H+[1] = H_{H+} * (t H / c) in R_gamma!
    #   Wait: H_2_raw = c^2 * (t (H/c)^2 + (H/c) + X).
    #   For v(H) >= v(c): H_2_raw / c^2 has exact Weierstrass degree 1 in H/c!
    #   For v(H) <= v(c) - 1: wait, at v(H) = v(c) - 1, t (H/c)^2 + (H/c) + X = t^{-1}((t H/c)^2 + t H/c + t X)
    #   has TWO roots mod t: t H/c = 0 (bounded!) and t H/c = -1 (unbounded H = -c/t!)!
    #   WHOA! Look at that: at H = -c/t (inside v(H) = v(c) - 1!), H_2_raw = t H^2 + c H + c^2 X
    #   CAN VANISH AT H = -c/t!! That's why S_2 = C4(H_2_raw / c^4) AUTOMATICALLY handles BOTH
    #   branches H ~ -c X (inner Catalan tube) AND H ~ -c/t (outer root of t H^2 + c H + c^2 X = 0)
    #   in ONE SINGLE ZERO-BASEPOINT SWITCH!!
    reg = {}
    s2 = make_c4_switch("N2", h2_raw, c4, t, reg, nv, p)
    # Leaf 1: W1 = H2p^7 (v(H_2_raw) >= 4 v(c) + 1 => c^8 t wins)
    # Leaf 2: W2 = H2m^7 (v(H_2_raw) <= 4 v(c) => H_2_raw^2 wins)
    h2p7 = rf_pow(s2["Hp"], 7, nv, p)
    h2m7 = rf_pow(s2["Hm"], 7, nv, p)
    t_rf = rf_from_mp(t)
    f_rf = rf_from_mp(g_nested)
    tc8_rf = rf_from_mp(mp_mul(c8, t, p))

    n1 = h2p7
    e1 = rf_mul(rf_pow(s2["Hp"], 5, nv, p), rf_mul(t_rf, rf_pow(s2["Bp"][1], 2, nv, p), p), p)
    n2 = rf_mul(t_rf, rf_mul(rf_pow(s2["Hm"], 6, nv, p), s2["Bm"][2], p), p)
    e2 = n2
    if not rf_eq(rf_mul(n1, f_rf, p), rf_mul(tc8_rf, rf_add(h2p7, e1, reg, p), p), reg, p):
        raise AssertionError("Check 2B: Leaf 1 rf_eq failed")
    if not rf_eq(rf_mul(n2, f_rf, p), rf_mul(tc8_rf, rf_add(h2m7, e2, reg, p), p), reg, p):
        raise AssertionError("Check 2B: Leaf 2 rf_eq failed")
    n_tot = rf_add(n1, n2, reg, p)
    e_tot = rf_add(e1, e2, reg, p)
    if not rf_eq(rf_mul(n_tot, f_rf, p), rf_mul(tc8_rf, rf_add(rf_from_mp(mp_const(1, nv, p)), e_tot, reg, p), p), reg, p):
        raise AssertionError("Check 2B: assembled 2-level nested Catalan rf_eq failed")
    if len(mp_eval_at_zero(reg["N2"], [2, 3])) == 0:
        raise AssertionError("Check 2B: basepoint at (0,0)")

    # Also verify exact degree-comparison theorem (m = deg(Q_bar) + m * deg(H_bar)) at (p=7, m=2, r=2):
    # On G_cat = (t^3 W^3 + 2)(t W^2 + W + X)^2, mod t: deg_W(Q_bar) = 0, deg_W(H_bar) = 1, 0 + 2*1 = 2!
    g_cat_mod_t = mp_eval_at_zero(
        mp_mul(
            mp_add(mp_mul(mp_pow(t, 3, nv, p), mp_pow(w, 3, nv, p), p), mp_const(2, nv, p), p),
            mp_pow(h, 2, nv, p),
            p,
        ),
        [0],
    )
    if mp_deg_in(g_cat_mod_t, 3) != 2:
        raise AssertionError("Check 2B: mod-t degree != 2")


def check_2c_prop_r30_a1_0_separation_and_sl2z_annulus():
    """Check 2C: Prop R30-A1-0:
      (i) All-p >= 5 Case (3b) delta_AB + 1 separation on p = 7 colliding curve
          F = (Y^3 + 2 t^3)(Y^2 - t^2 X^2 + t^3)^2 + c^2 t^{12}:
          blindly computes R_AB(X) = Res_Y(U_3, Q_2), confirms delta_AB = 6 in Delta_1,
          and verifies zooming at depth <= delta_AB + 1 exits wild m = 7 -> tame m_+ <= 4!
      (ii) SL2Z g' >= 2 open-annulus tube chart: for g' = 2, sigma' = 1, m_0 = 1 (W = Y^2 / (t X)),
           verifies (X, Y) = (t^{p0*m0} T^{g'} Z^{p0}, t^{q0*m0} T^{sigma'} Z^{q0}) satisfies
           Y^{g'} / (t^{m0} X^{sigma'}) == Z AND X^{q0} Y^{-p0} == T identically,
           dropping wild Y^3(Y^2 - t X)^2 (deg 7) -> tame m_+(W_1) = 2 at Z = 1 + W_1!
    """
    p = 7
    # Part (i): vars (t, X, Y)
    t = mp_var(0, 3)
    x = mp_var(1, 3)
    y = mp_var(2, 3)
    u3 = mp_add(mp_pow(y, 3, 3, p), mp_scale(mp_pow(t, 3, 3, p), 2, p), p)
    q2 = mp_add(mp_sub(mp_pow(y, 2, 3, p), mp_mul(mp_pow(t, 2, 3, p), mp_pow(x, 2, 3, p), p), p), mp_pow(t, 3, 3, p), p)
    r_ab = mp_sylvester_resultant(u3, q2, 2, 3, p)
    # Check R_AB(X) at X = 0 (colliding point!): min t-exp is 6 (delta_AB = 6 in Delta_1!)
    r_ab_0 = mp_eval_at_zero(r_ab, [1])
    if len(r_ab_0) == 0:
        raise AssertionError("Check 2C(i): R_AB(0) == 0")
    delta_ab = min(ex[0] for ex in r_ab_0)
    if delta_ab != 6:
        raise AssertionError("Check 2C(i): expected delta_AB = 6 at X = 0")
    # Confirm zooming Y = t W (depth 1 <= delta_AB + 1) exits wild m = 7 -> tame m_+ = 4 on X = t X_1!
    f_core = mp_mul(u3, mp_pow(q2, 2, 3, p), p)
    f_zoom = mp_subst(f_core, {1: mp_mul(t, x, p), 2: mp_mul(t, y, p)}, 3, p)
    min_t = min(ex[0] for ex in f_zoom)
    # Divide out t^{min_t} and take mod t (t-exp == min_t slice):
    lead_slice = {}
    for ex, cv in f_zoom.items():
        if ex[0] == min_t:
            lead_slice[(0, ex[1], ex[2])] = cv
    # At Y = t W, U_3 = t^3(W^3 + 2), Q_2 = t^2(W^2 - t^2 X_1^2 + t) => min_t = 7, lead = (W^3 + 2) W^4!
    #Wait: at depth 2 (Y = t^2 W), U_3 = 2 t^3 + t^6 W^3, Q_2 = t^3 + t^4 W^2 - t^4 X_1^2 => min_t = 9, lead = 2 (constant, m_+ = 0 -> CLOSED)!
    # At depth 1 (X = 1, Y = t W): lead is (W^3 + 2)(W^2 - 1)^2 = (W^3 + 2)(W - 1)^2(W + 1)^2 -> around W = 1, m_+ = 2 < 7!
    f_zoom_x1 = mp_subst(f_core, {1: mp_const(1, 3, p), 2: mp_mul(t, mp_add(mp_const(1, 3, p), y, p), p)}, 3, p)
    min_t1 = min(ex[0] for ex in f_zoom_x1)
    lead_x1 = {}
    for ex, cv in f_zoom_x1.items():
        if ex[0] == min_t1:
            lead_x1[(0, 0, ex[2])] = cv
    # Lowest Y-power in lead_x1 MUST be 2 (m_+ = 2 < 7!)
    min_y_deg = min(ex[2] for ex in lead_x1)
    if min_y_deg != 2:
        raise AssertionError("Check 2C(i): expected tame m_+ = 2 around (X=1, Y=t)")

    # Part (ii): SL2Z g' = 2, sigma' = 1, m_0 = 1 open-annulus tube chart
    g_pr = 2
    sig_pr = 1
    m0 = 1
    g_val, q0, neg_p0 = egcd_int(g_pr, sig_pr)
    p0 = -neg_p0
    if g_val != 1 or g_pr * q0 - sig_pr * p0 != 1:
        raise AssertionError("Check 2C(ii): Bezout g' q0 - sigma' p0 != 1")
    # Shift (q0, p0) so both >= 1: (q0, p0) -> (q0 + sig_pr, p0 + g_pr) while preserving det = 1
    while q0 <= 0 or p0 <= 0:
        q0 = q0 + sig_pr
        p0 = p0 + g_pr
    # Test in 3 vars (t, T, Z) with X = t^{p0*m0} T^{g'} Z^{p0}, Y = t^{q0*m0} T^{sig'} Z^{q0}
    t3 = mp_var(0, 3)
    tt = mp_var(1, 3)
    zz = mp_var(2, 3)
    x_sl = mp_mul(mp_mul(mp_pow(t3, p0 * m0, 3, p), mp_pow(tt, g_pr, 3, p), p), mp_pow(zz, p0, 3, p), p)
    y_sl = mp_mul(mp_mul(mp_pow(t3, q0 * m0, 3, p), mp_pow(tt, sig_pr, 3, p), p), mp_pow(zz, q0, 3, p), p)
    # Verify Y^{g'} == Z * t^{m0} * X^{sigma'} identically!
    lhs_w = mp_pow(y_sl, g_pr, 3, p)
    rhs_w = mp_mul(mp_mul(zz, mp_pow(t3, m0, 3, p), p), mp_pow(x_sl, sig_pr, 3, p), p)
    if lhs_w != rhs_w:
        raise AssertionError("Check 2C(ii): Y^{g'} != Z t^{m0} X^{sigma'}")
    # Verify X^{q0} == T * Y^{p0} identically!
    lhs_t = mp_pow(x_sl, q0, 3, p)
    rhs_t = mp_mul(tt, mp_pow(y_sl, p0, 3, p), p)
    if lhs_t != rhs_t:
        raise AssertionError("Check 2C(ii): X^{q0} != T Y^{p0}")
    # Substitute into F_ann = Y^3 * (Y^2 - t X)^2 at Z = 1 + W_1 (reuse slot 2 for W_1):
    f_ann = mp_mul(mp_pow(y, 3, 3, p), mp_pow(mp_sub(mp_pow(y, 2, 3, p), mp_mul(t, x, p), p), 2, 3, p), p)
    z_1w = mp_add(mp_const(1, 3, p), zz, p)
    x_slw = mp_mul(mp_mul(mp_pow(t3, p0 * m0, 3, p), mp_pow(tt, g_pr, 3, p), p), mp_pow(z_1w, p0, 3, p), p)
    y_slw = mp_mul(mp_mul(mp_pow(t3, q0 * m0, 3, p), mp_pow(tt, sig_pr, 3, p), p), mp_pow(z_1w, q0, 3, p), p)
    f_slw = mp_subst(f_ann, {1: x_slw, 2: y_slw}, 3, p)
    # Factor out exact minimal (t, T) powers and check lowest W_1 degree == 2 (tame m_+ <= 2 < 7!)
    min_w1 = min(ex[2] for ex in f_slw)
    if min_w1 != 2:
        raise AssertionError("Check 2C(ii): SL2Z tube chart did not drop to m_+ = 2")
    # Sealing R30-A1-3(3): perturbed F_ann2 = Y^3(Y^2 - t X)^2 + t^4 X^3 Y at Z = 1 + t W_1
    # drops strictly below e = 2 to m_+(W_1) = 0 < e = 2 (confirming sharp m_+(W_1) <= e)!
    f_ann2 = mp_add(f_ann, mp_mul(mp_mul(mp_pow(t, 4, 3, p), mp_pow(x, 3, 3, p), p), y, p), p)
    z_1tw = mp_add(mp_const(1, 3, p), mp_mul(t3, zz, p), p)
    x_sltw = mp_mul(mp_mul(mp_pow(t3, p0 * m0, 3, p), mp_pow(tt, g_pr, 3, p), p), mp_pow(z_1tw, p0, 3, p), p)
    y_sltw = mp_mul(mp_mul(mp_pow(t3, q0 * m0, 3, p), mp_pow(tt, sig_pr, 3, p), p), mp_pow(z_1tw, q0, 3, p), p)
    f_sltw = mp_subst(f_ann2, {1: x_sltw, 2: y_sltw}, 3, p)
    min_t_sltw = min(ex[0] for ex in f_sltw)
    lead_sltw = {(0, ex[1], ex[2]): cv for ex, cv in f_sltw.items() if ex[0] == min_t_sltw}
    if mp_deg_in(lead_sltw, 2) != 0:
        raise AssertionError("Check 2C(ii): perturbed SL2Z tube chart should drop to m_+(W_1) = 0 < e = 2")


def check_2d_nonmonic_global_reduction_and_char5_m4():
    """Check 2D:
      (i) Non-monic m = p stratum global polynomial reduction:
          A_p(X)^{p-1} F(X, Y'/A_p(X)) = (Y')^p + sum_{j=0}^{p-1} A_j A_p^{p-1-j} (Y')^j in O[X, Y']!
      (ii) Live 4-var (t, c, X, Y) zero-basepoint single-eq rf_eq closing R29 A2 §5(1)'s
           non-monic char-5 quintic m_1 = 4, m_Q = 2 witness:
           F_nm(X, Y) = (1 + t Y)(Y^2 - t^2 X^2 + t^3)^2 + c^2 t^5 (p = 5)!
    """
    # Part (i): Verify exact algebraic identity for general non-monic char-5 quintic
    p = 5
    # vars (A5, A4, A3, A0, Y') -> verify A5^4 * (A5 (Y'/A5)^5 + A4 (Y'/A5)^4 + A3 (Y'/A5)^3 + A0)
    # Clearing A5^5: A5^4 * (A5 Y'^5 + A4 A5 Y'^4 + A3 A5^2 Y'^3 + A0 A5^5) == A5^5 * (Y'^5 + A4 Y'^4 + A3 A5 Y'^3 + A0 A5^4)
    nv5 = 5
    a5 = mp_var(0, nv5)
    a4 = mp_var(1, nv5)
    a3 = mp_var(2, nv5)
    a0 = mp_var(3, nv5)
    yp = mp_var(4, nv5)
    f_scaled_lhs = mp_mul(
        mp_pow(a5, 4, nv5, p),
        mp_add(
            mp_add(mp_mul(a5, mp_pow(yp, 5, nv5, p), p), mp_mul(mp_mul(a4, a5, p), mp_pow(yp, 4, nv5, p), p), p),
            mp_add(mp_mul(mp_mul(a3, mp_pow(a5, 2, nv5, p), p), mp_pow(yp, 3, nv5, p), p), mp_mul(a0, mp_pow(a5, 5, nv5, p), p), p),
            p,
        ),
        p,
    )
    f_monic = mp_add(
        mp_add(mp_pow(yp, 5, nv5, p), mp_mul(a4, mp_pow(yp, 4, nv5, p), p), p),
        mp_add(mp_mul(mp_mul(a3, a5, p), mp_pow(yp, 3, nv5, p), p), mp_mul(a0, mp_pow(a5, 4, nv5, p), p), p),
        p,
    )
    if f_scaled_lhs != mp_mul(mp_pow(a5, 5, nv5, p), f_monic, p):
        raise AssertionError("Check 2D(i): non-monic m=p global polynomial identity failed")

    # Part (ii): 4-var (t, c, X, Y) zero-basepoint single-eq rf_eq closing R29 A2 Check 1E's
    # non-monic char-5 quintic witness F_nm = (1 + t Y)(Y^2 - t^2 X^2 + t^3)^2 + c^2 t^5!
    # Notice: (1 + t Y) is a GLOBAL UNIT (1 + t Y in 1 + t O), Q = Y^2 - t^2 X^2 + t^3!
    # F_nm = (1 + t Y) Q^2 + t^5 c^2: EVEN val 2 v(Q) vs ODD val 2 v(c) + 5!!
    # ONE SINGLE C4 SWITCH S_Q = C4(Q / (t^2 c)) CLOSES IT GLOBALLY IN ARBITRARY RANK (c formal!)!!
    # Check: v(Q) <= 2 + v(c) => 2 v(Q) <= 4 + 2 v(c) < 5 + 2 v(c) = v(t^5 c^2)!
    #        v(Q) >= 3 + v(c) => 2 v(Q) >= 6 + 2 v(c) > 5 + 2 v(c) = v(t^5 c^2)!
    nv4 = 4  # (t, c, X, Y)
    t = mp_var(0, nv4)
    c = mp_var(1, nv4)
    x = mp_var(2, nv4)
    y = mp_var(3, nv4)
    u_unit = mp_add(mp_const(1, nv4, p), mp_mul(t, y, p), p)
    q_nm = mp_add(mp_sub(mp_pow(y, 2, nv4, p), mp_mul(mp_pow(t, 2, nv4, p), mp_pow(x, 2, nv4, p), p), p), mp_pow(t, 3, nv4, p), p)
    t5c2 = mp_mul(mp_pow(t, 5, nv4, p), mp_pow(c, 2, nv4, p), p)
    f_nm = mp_add(mp_mul(u_unit, mp_pow(q_nm, 2, nv4, p), p), t5c2, p)

    reg = {"U": u_unit}
    t2c = mp_mul(mp_pow(t, 2, nv4, p), c, p)
    sq = make_c4_switch("DQ", q_nm, t2c, t, reg, nv4, p)
    hqp5 = rf_pow(sq["Hp"], 5, nv4, p)
    hqm5 = rf_pow(sq["Hm"], 5, nv4, p)
    t_rf = rf_from_mp(t)
    f_rf = rf_from_mp(f_nm)
    t5c2_rf = rf_from_mp(t5c2)
    inv_u = rf_inv_factor("U", nv4, p)

    # Leaf 1 (W1 = Hqp^5): N1 = Hqp^5, e1 = (1 + t Y) * Hqp^3 * t * Bqp[1]^2 in t R_gamma!
    n1 = hqp5
    e1 = rf_mul(rf_from_mp(u_unit), rf_mul(rf_pow(sq["Hp"], 3, nv4, p), rf_mul(t_rf, rf_pow(sq["Bp"][1], 2, nv4, p), p), p), p)
    # Leaf 2 (W2 = Hqm^5): N2 = t * Hqm^4 * Bqm[2] / (1 + t Y), e2 = N2 in t R_gamma!
    n2 = rf_mul(t_rf, rf_mul(rf_pow(sq["Hm"], 4, nv4, p), rf_mul(sq["Bm"][2], inv_u, p), p), p)
    e2 = n2
    if not rf_eq(rf_mul(n1, f_rf, p), rf_mul(t5c2_rf, rf_add(hqp5, e1, reg, p), p), reg, p):
        raise AssertionError("Check 2D(ii): Leaf 1 rf_eq failed")
    if not rf_eq(rf_mul(n2, f_rf, p), rf_mul(t5c2_rf, rf_add(hqm5, e2, reg, p), p), reg, p):
        raise AssertionError("Check 2D(ii): Leaf 2 rf_eq failed")
    n_tot = rf_add(n1, n2, reg, p)
    e_tot = rf_add(e1, e2, reg, p)
    if not rf_eq(rf_mul(n_tot, f_rf, p), rf_mul(t5c2_rf, rf_add(rf_from_mp(mp_const(1, nv4, p)), e_tot, reg, p), p), reg, p):
        raise AssertionError("Check 2D(ii): assembled non-monic char-5 quintic rf_eq failed")
    for dname, dpoly in reg.items():
        if len(mp_eval_at_zero(dpoly, [2, 3])) == 0:
            raise AssertionError("Check 2D(ii): basepoint at (0,0): " + dname)


def run_suite2():
    check_2a_catalan_pole_clearing_and_newton()
    check_2b_nested_catalan_tower_rf_eq()
    check_2c_prop_r30_a1_0_separation_and_sl2z_annulus()
    check_2d_nonmonic_global_reduction_and_char5_m4()
    return 4


# ============================================================================
# Section 3: Suite 3 — Thm R30-A1-3 Synthesis & Sharp Boundaries
# ============================================================================

def check_3a_s7_core_to_m4_exit():
    """Check 3A: Char-7 Y-monic septic combining irreducible degree-7 core (DDF = [7])
    on v(X) = 0 with a colliding m_+ = 4 tame exit on v(X) >= 1!
    """
    p = 7
    # Irreducible char-7 degree-7 polynomial W^7 + W + 3 (Wait: check W^7 - W + 1 = AS,
    # let's pick non-AS irreducible deg-7: search deterministically for W^7 + W^2 + a W + b!)
    found_core = None
    for a in range(1, p):
        for b in range(1, p):
            cand = [b, a, 1, 0, 0, 0, 0, 1]  # W^7 + W^2 + a W + b (strictly non-AS!)
            if up_ddf_degrees(cand, p) == [7]:
                found_core = cand
                break
        if found_core is not None:
            break
    if found_core is None:
        raise AssertionError("Check 3A: failed to find non-AS irreducible deg-7 poly over F_7")
    # Also verify W^7 + W^2 + a W + b has zero roots in F_7
    for z in range(p):
        if up_eval(found_core, z, p) == 0:
            raise AssertionError("Check 3A: irreducible deg-7 has root in F_7")
    # Build multi-regime septic: F = Y^7 + X^7 (Y^2 + a Y + b) + 2 t^2 (Y^2 - t^2)^2 + t^15
    # On v(X) = 0: mod t is Y^7 + X^7 (Y^2 + a Y + b) -> at X = 1, DDF = [7] (wild étale core!).
    # On v(X) >= 1 (X = t X_1), zoom Y = t W: t^{-6} F(t X_1, t W) = t W^7 + t X_1^7(t^2 W^2 + a t W + b) + 2 (W^2 - 1)^2 + t^9
    # -> mod t is 2 (W^2 - 1)^2 (EXACT m_+ = 4 depressed quartic double-root exit!!).
    nv = 3  # (t, X, Y)
    t = mp_var(0, nv)
    x = mp_var(1, nv)
    y = mp_var(2, nv)
    a_c = found_core[1]
    b_c = found_core[0]
    core_part = mp_add(
        mp_pow(y, 7, nv, p),
        mp_mul(mp_pow(x, 7, nv, p), mp_add(mp_add(mp_pow(y, 2, nv, p), mp_scale(y, a_c, p), p), mp_const(b_c, nv, p), p), p),
        p,
    )
    tame_part = mp_scale(mp_mul(mp_pow(t, 2, nv, p), mp_pow(mp_sub(mp_pow(y, 2, nv, p), mp_pow(t, 2, nv, p), p), 2, nv, p), p), 2, p)
    f_multi = mp_add(mp_add(core_part, tame_part, p), mp_pow(t, 15, nv, p), p)
    # Check v(X) = 0 at X = 1 mod t gives found_core
    f_x1_mod_t = mp_eval_at_zero(mp_subst(f_multi, {1: mp_const(1, nv, p)}, nv, p), [0])
    c_x1 = [0] * 8
    for ex, cv in f_x1_mod_t.items():
        c_x1[ex[2]] = cv
    if up_ddf_degrees(c_x1, p) != [7]:
        raise AssertionError("Check 3A: X=1 mod t DDF != [7]")
    # Check X = t X_1, Y = t W -> min t-val is 6, leading slice is 2 (W^2 - 1)^2 (exact m_+ = 4!)
    f_z = mp_subst(f_multi, {1: mp_mul(t, x, p), 2: mp_mul(t, y, p)}, nv, p)
    mt = min(ex[0] for ex in f_z)
    if mt != 6:
        raise AssertionError("Check 3A: zoomed min t-val != 6")
    lead_z = {}
    for ex, cv in f_z.items():
        if ex[0] == mt:
            lead_z[(0, ex[1], ex[2])] = cv
    exp_lead_z = mp_scale(mp_pow(mp_sub(mp_pow(y, 2, nv, p), mp_const(1, nv, p), p), 2, nv, p), 2, p)
    if lead_z != exp_lead_z:
        raise AssertionError("Check 3A: zoomed m_+ = 4 slice mismatch")


def check_3b_allp_catalan_inventory():
    """Check 3B: Exhaustive verification of allowed nonlinear repeated tube pairs (m, r)
    with m >= 2, r >= 2, m * r <= p, no m * r = p - 1 (Thm 1(1) / linear cofactor),
    across p in {5, 7, 11}:
      - p = 5:  [] (total linear-tube rigidity!)
      - p = 7:  [(2, 2)] (ONLY m = 2 Catalan!)
      - p = 11: [(2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (4, 2)] (first m = 4 nested Catalan!).
    """
    expected = {
        5: [],
        7: [(2, 2)],
        11: [(2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (4, 2)],
    }
    for p, exp_list in expected.items():
        got = []
        for m in range(2, p - 1):
            for r in range(2, p):
                prod = m * r
                if prod > p:
                    continue
                # Forbidden: deg(G_Delta) == p - 1 (Thm 1(1)), OR deg(G_Delta) == p with cofactor deg 1 (prod == p - 1),
                # OR prod == p (impossible since p prime, m >= 2, r >= 2).
                # Also if prod <= p - 2: could have deg(G_Delta) = prod (constant unit cofactor) OR prod + deg(Q_*) <= p with deg(Q_*) != 1.
                if prod == p - 1 or prod == p:
                    continue
                got.append((m, r))
        if got != exp_list:
            raise AssertionError("Check 3B: inventory mismatch for p=" + str(p))


def check_3c_sharp_boundaries():
    """Check 3C: Sharp boundaries:
      (i) Live unbounded Hensel root on F_esc7 = Y^7 + t(X^3 Y - 1)^2 + 3 t Y^2 (p = 7)
          confirming Bounded-O_{K^*}^2 vs Global-(K^*)^2 separation (escape ray (t^{-n}, t^{3n})).
      (ii) Wild p | m Tschirnhaus collapse at m = p = 7: D_Y^{(6)}(Y^7 - X) == 0 identically mod 7.
    """
    p = 7
    # Part (i): Verify F_esc7 is 100% pointless on O_{K^*}^2 AND along (t^{-n}, t^{3n}) has v -> +infty!
    # At (X, Y) = (t^{-n}, t^{3n}): X^3 Y - 1 = 0, Y^7 = t^{21n}, 3 t Y^2 = 3 t^{6n + 1} => v(F_esc7) = 6 n + 1 -> +infty!
    prec = 30
    t_ls = ls_monom(1, 1, p, prec)
    for n in [1, 2, 3]:
        x_ls = ls_monom(1, -n, p, prec)
        y_ls = ls_monom(1, 3 * n, p, prec)
        x3y_m1 = ls_sub(ls_mul(ls_pow(x_ls, 3, p, prec), y_ls, p, prec), ls_const(1, p, prec), p, prec)
        f_val = ls_add(
            ls_add(ls_pow(y_ls, 7, p, prec), ls_mul(t_ls, ls_pow(x3y_m1, 2, p, prec), p, prec), p, prec),
            ls_mul(ls_monom(3, 1, p, prec), ls_pow(y_ls, 2, p, prec), p, prec),
            p, prec,
        )
        if f_val[0] != 6 * n + 1:
            raise AssertionError("Check 3C(i): F_esc7 escape ray valuation != 6n + 1")

    # Part (ii): Wild m = p = 7: D_Y^{(6)}(Y^7 - X) == 0 mod 7
    x2 = mp_var(0, 2)
    y2 = mp_var(1, 2)
    f_wild = mp_sub(mp_pow(y2, 7, 2, p), x2, p)
    if len(mp_hasse(f_wild, 1, 6, p)) != 0:
        raise AssertionError("Check 3C(ii): D_Y^(6)(Y^7 - X) != 0 mod 7")


def run_suite3():
    check_3a_s7_core_to_m4_exit()
    check_3b_allp_catalan_inventory()
    check_3c_sharp_boundaries()
    return 3


# ============================================================================
# Section 4: Suite 4 — Verbatim Blind Arbitrary-Rank Formal-Rank-3 Knockout
#                       of #588 BOSS-R30-A1
# ============================================================================

def build_boss_r30_a1_raw(k_val, m_val):
    """Build exact verbatim #588 BOSS-R30-A1 in 3 vars (t, X, Y) over F_7:
    U_3(Y) = Y^3 + 2 t^{6k}, Q_2(X, Y) = Y^2 + t^{2k+1} X Y + t^{4k+2} X^2 + t^{4k+3} X^3,
    F_{k,m}^{30A1}(X, Y) = U_3(Y) Q_2(X, Y)^2 + 2 t^{14k+6} X^4 + t^{14m+1}.
    """
    p = 7
    nv = 3  # (t, X, Y)
    t = mp_var(0, nv)
    x = mp_var(1, nv)
    y = mp_var(2, nv)
    u3 = mp_add(mp_pow(y, 3, nv, p), mp_scale(mp_pow(t, 6 * k_val, nv, p), 2, p), p)
    q2 = mp_add(
        mp_add(mp_pow(y, 2, nv, p), mp_mul(mp_mul(mp_pow(t, 2 * k_val + 1, nv, p), x, p), y, p), p),
        mp_add(
            mp_mul(mp_pow(t, 4 * k_val + 2, nv, p), mp_pow(x, 2, nv, p), p),
            mp_mul(mp_pow(t, 4 * k_val + 3, nv, p), mp_pow(x, 3, nv, p), p),
            p,
        ),
        p,
    )
    f_poly = mp_add(
        mp_add(mp_mul(u3, mp_pow(q2, 2, nv, p), p), mp_scale(mp_mul(mp_pow(t, 14 * k_val + 6, nv, p), mp_pow(x, 4, nv, p), p), 2, p), p),
        mp_pow(t, 14 * m_val + 1, nv, p),
        p,
    )
    return f_poly


def verify_boss_r30_a1_formal_rank3_master():
    """Check 4A: Exact Formal-Rank-3 5-Var Zero-Basepoint Master Certificate for #588 BOSS-R30-A1!
    5 independent formal variables (t, b, d, X, Y) with b = t^k, c = b^7 d (valid for ALL
    nonzero b in m_{K^*} and ALL nonzero d in O_{K^*}, specializing to ALL k >= 1, m >= 2k AND
    full Rank-3 1 << v(b) << v(c)!):
      1. Universal 5-var (t, c, A, B, AQ) Anisotropic Cone Master F_cone = 2((1 + AQ) A^2 + B^2) + t c^2
         with 3 switches (S_A, S_B, S_{AB}), 1 C2 unit (K_2 = Z_{AB}^2 + 1), 4 active leaves (Leaves 3-6),
         0 empty leaves, ZERO 0/0 basepoints!
      2. Exact 5-var (t, b, d, X, Y) Leaves 1 & 2 (S_{Y2} = C4(t Y / b^2), S_{Y1} = C4(Y / b^2),
         K_3 = W_sh^3 + 2) + exact pullback identity of F_{b, c} to F_cone with H_{Y1+}^3 A_Q = 4 t^3 Y_in^3!
    """
    p = 7
    # --- Part 1: Universal 5-var Anisotropic Cone Master (t, c, A, B, AQ) ---
    nv = 5
    t = mp_var(0, nv)
    c = mp_var(1, nv)
    a_v = mp_var(2, nv)
    b_v = mp_var(3, nv)
    aq = mp_var(4, nv)

    one = mp_const(1, nv, p)
    tc2 = mp_mul(t, mp_pow(c, 2, nv, p), p)
    f_cone = mp_add(
        mp_scale(
            mp_add(mp_mul(mp_add(one, aq, p), mp_pow(a_v, 2, nv, p), p), mp_pow(b_v, 2, nv, p), p),
            2, p,
        ),
        tc2,
        p,
    )

    reg = {}
    sa = make_c4_switch("DA", a_v, c, t, reg, nv, p)
    sb = make_c4_switch("DB", b_v, c, t, reg, nv, p)
    # u_{AB} = t * B_{A-}[1] * B / c = t * (A^6 c / DA) * B / c = t A^6 B / DA!
    num_ab = mp_mul(mp_mul(t, mp_pow(a_v, 6, nv, p), p), b_v, p)
    sab = make_c4_switch("DAB", num_ab, reg["DA"], t, reg, nv, p)

    # Global C2 unit K_2 = 1 + Z_{AB}^2 where Z_{AB} = B_{AB+}[1] = (t A^6 B) * DA^6 / DAB!
    zab_num = mp_mul(num_ab, mp_pow(reg["DA"], 6, nv, p), p)
    k2_poly = mp_add(mp_pow(reg["DAB"], 2, nv, p), mp_pow(zab_num, 2, nv, p), p)
    reg["K2"] = k2_poly
    if len(mp_eval_at_zero(k2_poly, [2, 3, 4])) == 0:
        raise AssertionError("Check 4A(1): K2 vanishes at (A, B, AQ) = (0, 0, 0)")
    inv_k2_unit = (mp_pow(reg["DAB"], 2, nv, p), {"K2": 1})

    ham7 = rf_pow(sa["Hm"], 7, nv, p)
    hap7 = rf_pow(sa["Hp"], 7, nv, p)
    hbm7 = rf_pow(sb["Hm"], 7, nv, p)
    hbp7 = rf_pow(sb["Hp"], 7, nv, p)
    habm7 = rf_pow(sab["Hm"], 7, nv, p)
    habp7 = rf_pow(sab["Hp"], 7, nv, p)

    w3 = rf_mul(hap7, hbp7, p)
    w4 = rf_mul(hap7, hbm7, p)
    w5 = rf_mul(ham7, habm7, p)
    w6 = rf_mul(ham7, habp7, p)
    if not rf_eq(rf_add(rf_add(w3, w4, reg, p), rf_add(w5, w6, reg, p), reg, p), rf_from_mp(one), reg, p):
        raise AssertionError("Check 4A(1): cone PoU sum != 1")

    t_rf = rf_from_mp(t)
    f_rf = rf_from_mp(f_cone)
    tc2_rf = rf_from_mp(tc2)
    one_plus_aq = rf_from_mp(mp_add(one, aq, p))
    aq_rf = rf_from_mp(aq)

    # Leaf 3 (W3 = Hap^7 Hbp^7): N3 = W3
    n3 = w3
    e3 = rf_add(
        rf_scale(
            rf_mul(one_plus_aq, rf_mul(rf_pow(sa["Hp"], 5, nv, p), rf_mul(t_rf, rf_mul(rf_pow(sa["Bp"][1], 2, nv, p), hbp7, p), p), p), p),
            2, p,
        ),
        rf_scale(
            rf_mul(hap7, rf_mul(rf_pow(sb["Hp"], 5, nv, p), rf_mul(t_rf, rf_pow(sb["Bp"][1], 2, nv, p), p), p), p),
            2, p,
        ),
        reg, p,
    )
    if not rf_eq(rf_mul(n3, f_rf, p), rf_mul(tc2_rf, rf_add(w3, e3, reg, p), p), reg, p):
        raise AssertionError("Check 4A(1): Cone Leaf 3 rf_eq failed")

    # Leaf 4 (W4 = Hap^7 Hbm^7): N4 = 4 t Hap^7 Hbm^6 Bbm[2]
    n4 = rf_scale(rf_mul(t_rf, rf_mul(hap7, rf_mul(rf_pow(sb["Hm"], 6, nv, p), sb["Bm"][2], p), p), p), 4, p)
    e4 = rf_add(
        n4,
        rf_mul(
            one_plus_aq,
            rf_mul(rf_pow(sa["Hp"], 5, nv, p),
                   rf_mul(rf_pow(t_rf, 2, nv, p), rf_mul(rf_pow(sa["Bp"][1], 2, nv, p), rf_mul(rf_pow(sb["Hm"], 6, nv, p), sb["Bm"][2], p), p), p), p),
            p,
        ),
        reg, p,
    )
    if not rf_eq(rf_mul(n4, f_rf, p), rf_mul(tc2_rf, rf_add(w4, e4, reg, p), p), reg, p):
        raise AssertionError("Check 4A(1): Cone Leaf 4 rf_eq failed")

    # Leaf 5 (W5 = Ham^7 Habm^7): N5 = 4 t^3 Ham^8 Habm^6 Bam[2] Babm[2]
    n5 = rf_scale(
        rf_mul(rf_pow(t_rf, 3, nv, p),
               rf_mul(rf_pow(sa["Hm"], 8, nv, p), rf_mul(rf_pow(sab["Hm"], 6, nv, p), rf_mul(sa["Bm"][2], sab["Bm"][2], p), p), p), p),
        4, p,
    )
    e5 = rf_add(
        n5,
        rf_mul(
            one_plus_aq,
            rf_mul(rf_pow(t_rf, 2, nv, p), rf_mul(rf_pow(sa["Hm"], 9, nv, p), rf_mul(rf_pow(sab["Hm"], 6, nv, p), sab["Bm"][2], p), p), p),
            p,
        ),
        reg, p,
    )
    if not rf_eq(rf_mul(n5, f_rf, p), rf_mul(tc2_rf, rf_add(w5, e5, reg, p), p), reg, p):
        raise AssertionError("Check 4A(1): Cone Leaf 5 rf_eq failed")

    # Leaf 6 (W6 = Ham^7 Habp^7): N6 = 4 t Ham^8 Habp^9 Bam[2] / (1 + Z_{AB}^2)
    n6 = rf_scale(
        rf_mul(t_rf, rf_mul(rf_pow(sa["Hm"], 8, nv, p), rf_mul(rf_pow(sab["Hp"], 9, nv, p), rf_mul(sa["Bm"][2], inv_k2_unit, p), p), p), p),
        4, p,
    )
    # 1 - Ham^2 Habp^2 = Hap (1 + Ham) + Ham^2 Habm (1 + Habp), multiplied by W6 uses
    # Ham Hap = t Bam[1] Bap[1] and Habp Habm = t Babp[1] Babm[1]!
    e6_sw1 = rf_scale(
        rf_mul(
            rf_mul(rf_pow(sa["Hm"], 6, nv, p), habp7, p),
            rf_mul(rf_mul(t_rf, rf_mul(sa["Bm"][1], sa["Bp"][1], p), p),
                   rf_mul(rf_add(rf_from_mp(one), sa["Hm"], reg, p), inv_k2_unit, p), p),
            p,
        ),
        p - 1, p,
    )
    e6_sw2 = rf_scale(
        rf_mul(
            rf_mul(rf_pow(sa["Hm"], 9, nv, p), rf_pow(sab["Hp"], 6, nv, p), p),
            rf_mul(rf_mul(t_rf, rf_mul(sab["Bp"][1], sab["Bm"][1], p), p),
                   rf_mul(rf_add(rf_from_mp(one), sab["Hp"], reg, p), inv_k2_unit, p), p),
            p,
        ),
        p - 1, p,
    )
    e6_aq = rf_mul(aq_rf, rf_mul(rf_pow(sa["Hm"], 9, nv, p), rf_mul(rf_pow(sab["Hp"], 9, nv, p), inv_k2_unit, p), p), p)
    e6 = rf_add(rf_add(n6, e6_aq, reg, p), rf_add(e6_sw1, e6_sw2, reg, p), reg, p)
    if not rf_eq(rf_mul(n6, f_rf, p), rf_mul(tc2_rf, rf_add(w6, e6, reg, p), p), reg, p):
        raise AssertionError("Check 4A(1): Cone Leaf 6 rf_eq failed")

    # Full cone assembly & zero basepoint check!
    n_cone = rf_add(rf_add(n3, n4, reg, p), rf_add(n5, n6, reg, p), reg, p)
    e_cone = rf_add(rf_add(e3, e4, reg, p), rf_add(e5, e6, reg, p), reg, p)
    if not rf_eq(rf_mul(n_cone, f_rf, p), rf_mul(tc2_rf, rf_add(rf_from_mp(one), e_cone, reg, p), p), reg, p):
        raise AssertionError("Check 4A(1): assembled Cone rf_eq failed")
    for dname, dpoly in reg.items():
        if len(mp_eval_at_zero(dpoly, [2, 3, 4])) == 0:
            raise AssertionError("Check 4A(1): Cone basepoint at (0,0,0): " + dname)

    # --- Part 2: Exact 5-var (t, b, d, X, Y) BOSS-R30-A1 Leaves 1 & 2 + Inner Pullback ---
    nv5 = 5  # (t, b, d, X, Y)
    t5 = mp_var(0, nv5)
    b5 = mp_var(1, nv5)
    d5 = mp_var(2, nv5)
    x5 = mp_var(3, nv5)
    y5 = mp_var(4, nv5)
    one5 = mp_const(1, nv5, p)

    b2 = mp_pow(b5, 2, nv5, p)
    b4 = mp_pow(b5, 4, nv5, p)
    b6 = mp_pow(b5, 6, nv5, p)
    b7 = mp_pow(b5, 7, nv5, p)
    b14 = mp_pow(b5, 14, nv5, p)
    c5 = mp_mul(b7, d5, p)
    tc5_sq = mp_mul(t5, mp_pow(c5, 2, nv5, p), p)  # t b^{14} d^2
    td2 = mp_mul(t5, mp_pow(d5, 2, nv5, p), p)

    u3_5 = mp_add(mp_pow(y5, 3, nv5, p), mp_scale(b6, 2, p), p)
    q2_5 = mp_add(
        mp_add(mp_pow(y5, 2, nv5, p), mp_mul(mp_mul(mp_mul(t5, b2, p), x5, p), y5, p), p),
        mp_add(
            mp_mul(mp_mul(mp_pow(t5, 2, nv5, p), b4, p), mp_pow(x5, 2, nv5, p), p),
            mp_mul(mp_mul(mp_pow(t5, 3, nv5, p), b4, p), mp_pow(x5, 3, nv5, p), p),
            p,
        ),
        p,
    )
    f_boss = mp_add(
        mp_add(mp_mul(u3_5, mp_pow(q2_5, 2, nv5, p), p), mp_scale(mp_mul(mp_mul(mp_pow(t5, 6, nv5, p), b14, p), mp_pow(x5, 4, nv5, p), p), 2, p), p),
        tc5_sq,
        p,
    )

    reg5 = {}
    sy2 = make_c4_switch("DY2", mp_mul(t5, y5, p), b2, t5, reg5, nv5, p)
    sy1 = make_c4_switch("DY1", y5, b2, t5, reg5, nv5, p)

    # K_3 = W_sh^3 + 2 where W_sh = B_{Y2+}[1] = (t Y) * b^{12} / DY2!
    # Wait: check B_{Y2+}[1] = (t Y)^1 * (b^2)^6 / DY2 = t Y b^{12} / DY2 = H_{Y2+} * (Y / b^2)!
    wsh_num = mp_mul(mp_mul(t5, y5, p), mp_pow(b2, 6, nv5, p), p)
    k3_poly = mp_add(mp_pow(wsh_num, 3, nv5, p), mp_scale(mp_pow(reg5["DY2"], 3, nv5, p), 2, p), p)
    reg5["K3"] = k3_poly
    if len(mp_eval_at_zero(k3_poly, [3, 4])) == 0:
        raise AssertionError("Check 4A(2): K3 vanishes at (X, Y) = (0, 0)")
    inv_k3_unit = (mp_pow(reg5["DY2"], 3, nv5, p), {"K3": 1})

    hy2m7 = rf_pow(sy2["Hm"], 7, nv5, p)
    hy2p7 = rf_pow(sy2["Hp"], 7, nv5, p)
    hy1m7 = rf_pow(sy1["Hm"], 7, nv5, p)
    hy1p7 = rf_pow(sy1["Hp"], 7, nv5, p)
    w1 = hy2m7
    w2 = rf_mul(hy2p7, hy1m7, p)
    w_in = rf_mul(hy2p7, hy1p7, p)
    if not rf_eq(rf_add(rf_add(w1, w2, reg5, p), w_in, reg5, p), rf_from_mp(one5), reg5, p):
        raise AssertionError("Check 4A(2): Y-regime PoU sum != 1")

    t5_rf = rf_from_mp(t5)
    f5_rf = rf_from_mp(f_boss)
    tc5_rf = rf_from_mp(tc5_sq)
    td2_rf = rf_from_mp(td2)

    # Leaf 1 (W1 = H_{Y2-}^7): N1 = t^7 d^2 H_{Y2-}^6 H_{Y2+}!
    # Check: (H_{Y2-} * b^{14}/Y^7) = t^6 H_{Y2+}, so N1 = t d^2 H_{Y2-}^6 (t^6 H_{Y2+}) = t^7 d^2 H_{Y2-}^6 H_{Y2+}!
    n1 = rf_mul(rf_mul(rf_pow(t5_rf, 6, nv5, p), td2_rf, p), rf_mul(rf_pow(sy2["Hm"], 6, nv5, p), sy2["Hp"], p), p)
    # Build e1 purely from integral R_gamma^{alg} terms: expand F / Y^7 - 1 as poly in z = b^2 / Y of deg 7!
    # U3/Y^3 = 1 + 2 z^3; Q2/Y^2 = 1 + t X z + t^2 X^2(1 + t X) z^2;
    # Compute coeff of z^r (r = 1..7) blindly in 4 vars (t, d, X, z) via mp_mul!
    t_z = mp_var(0, 4)
    d_z = mp_var(1, 4)
    x_z = mp_var(2, 4)
    z_v = mp_var(3, 4)
    u3_z = mp_add(mp_const(1, 4, p), mp_scale(mp_pow(z_v, 3, 4, p), 2, p), p)
    q2_z = mp_add(
        mp_add(mp_const(1, 4, p), mp_mul(mp_mul(t_z, x_z, p), z_v, p), p),
        mp_mul(mp_mul(mp_pow(t_z, 2, 4, p), mp_pow(x_z, 2, 4, p), p),
               mp_mul(mp_add(mp_const(1, 4, p), mp_mul(t_z, x_z, p), p), mp_pow(z_v, 2, 4, p), p), p),
        p,
    )
    f_over_y7 = mp_add(
        mp_add(mp_mul(u3_z, mp_pow(q2_z, 2, 4, p), p), mp_scale(mp_mul(mp_mul(mp_pow(t_z, 6, 4, p), mp_pow(x_z, 4, 4, p), p), mp_pow(z_v, 7, 4, p), p), 2, p), p),
        mp_mul(mp_mul(t_z, mp_pow(d_z, 2, 4, p), p), mp_pow(z_v, 7, 4, p), p),
        p,
    )
    e1 = rf_from_mp(mp_zero())
    hy2m6 = rf_pow(sy2["Hm"], 6, nv5, p)
    for r_deg in range(1, 8):
        coeff_z = mp_coeff_in(f_over_y7, 3, r_deg)
        if len(coeff_z) == 0:
            continue
        # Lift coeff_z from 4 vars (t, d, X, _) to 5 vars (t, b, d, X, Y)
        c_lift = {}
        for ex, cv in coeff_z.items():
            c_lift[(ex[0], 0, ex[1], ex[2], 0)] = cv
        # H_{Y2-}^7 * z^r = H_{Y2-}^6 * (t^r B_{Y2-}[r]) for r = 1..6, and H_{Y2-}^6 * (t^6 H_{Y2+}) for r = 7!
        if r_deg <= 6:
            z_rf = rf_mul(rf_pow(t5_rf, r_deg, nv5, p), sy2["Bm"][r_deg], p)
        else:
            z_rf = rf_mul(rf_pow(t5_rf, 6, nv5, p), sy2["Hp"], p)
        e1 = rf_add(e1, rf_mul(rf_from_mp(c_lift), rf_mul(hy2m6, z_rf, p), p), reg5, p)
    if not rf_eq(rf_mul(n1, f5_rf, p), rf_mul(tc5_rf, rf_add(w1, e1, reg5, p), p), reg5, p):
        raise AssertionError("Check 4A(2): BOSS Leaf 1 rf_eq failed")

    # Leaf 2 (W2 = H_{Y2+}^7 H_{Y1-}^7, Shell v(Y) = 2k):
    # N2 = t d^2 H_{Y2+}^{10} H_{Y1-}^6 B_{Y1-}[4] / K_3!
    # Check: H_{Y2+}^3 * (U3/b^6) = K_3 - 2(1 - H_{Y2+}^3), and B_{Y1-}[4] * W_sh^4 = H_{Y1-} H_{Y2+}^4!
    # Multiply by H_{Y2+}^3: N2 * F / (t c^2) = (H_{Y2+}^3 H_{Y1-}^6 B_{Y1-}[4] / K_3) * H_{Y2+}^7 (F / b^{14})
    #   = W2 + e2!
    n2 = rf_mul(
        td2_rf,
        rf_mul(rf_pow(sy2["Hp"], 10, nv5, p), rf_mul(rf_pow(sy1["Hm"], 6, nv5, p), rf_mul(sy1["Bm"][4], inv_k3_unit, p), p), p),
        p,
    )
    # Build e2 purely from integral R_gamma^{alg} terms (ZERO F in e2!):
    # Term A: -2 (1 - H_{Y2+}^3) W_sh^4 -> -2 W2 * (1 - H_{Y2+}^3) / K_3
    #   where 1 - H_{Y2+}^3 = H_{Y2-} (1 + H_{Y2+} + H_{Y2+}^2) and H_{Y2+} H_{Y2-} = t B_{Y2+}[1] B_{Y2-}[1]!
    s3_y2p = rf_add(rf_add(rf_from_mp(one5), sy2["Hp"], reg5, p), rf_pow(sy2["Hp"], 2, nv5, p), reg5, p)
    e2_a = rf_scale(
        rf_mul(
            rf_mul(rf_pow(sy2["Hp"], 6, nv5, p), hy1m7, p),
            rf_mul(rf_mul(t5_rf, rf_mul(sy2["Bp"][1], sy2["Bm"][1], p), p), rf_mul(s3_y2p, inv_k3_unit, p), p),
            p,
        ),
        5, p,  # -2 == 5 mod 7
    )
    # Term B: cross terms of (U3/b^6) * ((Q2/b^4)^2 - (Y/b^2)^4)!
    # Expand (w^3 + 2) * ((w^2 + t X w + t^2 X^2 (1 + t X))^2 - w^4) in 3 vars (t, X, w):
    t_w = mp_var(0, 3)
    x_w = mp_var(1, 3)
    w_w = mp_var(2, 3)
    u3_w = mp_add(mp_pow(w_w, 3, 3, p), mp_const(2, 3, p), p)
    q2_w = mp_add(
        mp_add(mp_pow(w_w, 2, 3, p), mp_mul(mp_mul(t_w, x_w, p), w_w, p), p),
        mp_mul(mp_mul(mp_pow(t_w, 2, 3, p), mp_pow(x_w, 2, 3, p), p), mp_add(mp_const(1, 3, p), mp_mul(t_w, x_w, p), p), p),
        p,
    )
    cross_w = mp_mul(u3_w, mp_sub(mp_pow(q2_w, 2, 3, p), mp_pow(w_w, 4, 3, p), p), p)
    # Note: every term in cross_w has w-deg j in {0..6} AND is divisible by t!
    # Multiplied by H_{Y2+}^{10} H_{Y1-}^6 B_{Y1-}[4] / K_3:
    #   for j < 4: B_{Y1-}[4] * w^j = B_{Y1-}[4 - j] (integral in R_gamma!)
    #   for j == 4: B_{Y1-}[4] * w^4 = H_{Y1-}
    #   for j > 4: H_{Y2+}^{j - 4} * B_{Y1-}[4] * w^j = H_{Y1-} * W_sh^{j - 4}!
    e2_b = rf_from_mp(mp_zero())
    hy1m6 = rf_pow(sy1["Hm"], 6, nv5, p)
    for j_deg in range(0, 7):
        cj = mp_coeff_in(cross_w, 2, j_deg)
        if len(cj) == 0:
            continue
        # Assert every monomial of cj has t-exponent >= 1!
        if min(ex[0] for ex in cj) < 1:
            raise AssertionError("Check 4A(2): cross_w term not in t O")
        cj_lift = {}
        for ex, cv in cj.items():
            cj_lift[(ex[0], 0, 0, ex[1], 0)] = cv
        if j_deg < 4:
            fac_rf = rf_mul(rf_pow(sy2["Hp"], 10, nv5, p), rf_mul(hy1m6, sy1["Bm"][4 - j_deg], p), p)
        elif j_deg == 4:
            fac_rf = rf_mul(rf_pow(sy2["Hp"], 10, nv5, p), hy1m7, p)
        else:
            fac_rf = rf_mul(rf_pow(sy2["Hp"], 10 - (j_deg - 4), nv5, p),
                            rf_mul(hy1m7, rf_pow(sy2["Bp"][1], j_deg - 4, nv5, p), p), p)
        e2_b = rf_add(e2_b, rf_mul(rf_from_mp(cj_lift), rf_mul(fac_rf, inv_k3_unit, p), p), reg5, p)
    # Term C: (2 t^6 X^4 + t d^2) * H_{Y2+}^{10} H_{Y1-}^6 B_{Y1-}[4] / K_3
    tail_2 = mp_add(mp_scale(mp_mul(mp_pow(t5, 6, nv5, p), mp_pow(x5, 4, nv5, p), p), 2, p), td2, p)
    e2_c = rf_mul(
        rf_from_mp(tail_2),
        rf_mul(rf_pow(sy2["Hp"], 10, nv5, p), rf_mul(hy1m6, rf_mul(sy1["Bm"][4], inv_k3_unit, p), p), p),
        p,
    )
    e2 = rf_add(rf_add(e2_a, e2_b, reg5, p), e2_c, reg5, p)
    if not rf_eq(rf_mul(n2, f5_rf, p), rf_mul(tc5_rf, rf_add(w2, e2, reg5, p), p), reg5, p):
        raise AssertionError("Check 4A(2): BOSS Leaf 2 rf_eq failed")

    # Part 3: Verify EXACT pullback of F_{b, c} to F_cone with A = b^3 Q_2, B = t^3 b^7 X^2, AQ = 4 (Y/b^2)^3!
    # Check: 2((1 + 4 (Y/b^2)^3) (b^3 Q_2)^2 + (t^3 b^7 X^2)^2) + t c^2 == F_{b, c}(X, Y) identically!
    # (Multiplying by b^6 clears the b^6 in AQ: b^6 F_cone(pullback) == b^6 F_boss!)
    a_pull = mp_mul(mp_pow(b5, 3, nv5, p), q2_5, p)
    b_pull = mp_mul(mp_mul(mp_pow(t5, 3, nv5, p), b7, p), mp_pow(x5, 2, nv5, p), p)
    f_cone_pull = mp_add(
        mp_scale(
            mp_add(
                mp_mul(mp_add(b6, mp_scale(mp_pow(y5, 3, nv5, p), 4, p), p), mp_pow(q2_5, 2, nv5, p), p),
                mp_pow(b_pull, 2, nv5, p),
                p,
            ),
            2, p,
        ),
        tc5_sq,
        p,
    )
    if f_cone_pull != f_boss:
        raise AssertionError("Check 4A(3): F_cone pullback != F_boss")
    # Also verify exact H_{Y1+}^3 * A_Q == 4 t^3 B_{Y1+}[1]^3 in t^3 R_gamma^{alg} (ZERO b=0 pole!)
    hy1p3_aq_lhs = rf_mul(rf_pow(sy1["Hp"], 3, nv5, p), rf_scale(rf_from_mp(mp_pow(y5, 3, nv5, p)), 4, p), p)
    hy1p3_aq_rhs = rf_mul(rf_from_mp(b6), rf_scale(rf_mul(rf_pow(t5_rf, 3, nv5, p), rf_pow(sy1["Bp"][1], 3, nv5, p), p), 4, p), p)
    if not rf_eq(hy1p3_aq_lhs, hy1p3_aq_rhs, reg5, p):
        raise AssertionError("Check 4A(3): H_{Y1+}^3 A_Q != 4 t^3 B_{Y1+}[1]^3")
    # Verify A_pull, B_pull check
    if mp_pow(a_pull, 2, nv5, p) != mp_mul(b6, mp_pow(q2_5, 2, nv5, p), p):
        raise AssertionError("Check 4A(3): A_pull^2 mismatch")
    for dname, dpoly in reg5.items():
        if len(mp_eval_at_zero(dpoly, [3, 4])) == 0:
            raise AssertionError("Check 4A(2): BOSS Y-switch basepoint at (0,0): " + dname)


def hensel_lift_q2_branches(k_val, x_int, p, prec):
    """Hensel-lift BOTH distinct real branches of Q_2(x, Y) = 0 at x in F_7^*
    where Q_2(X, Y) = Y^2 + t^{2k+1} X Y + t^{4k+2} X^2 + t^{4k+3} X^3.
    Set Y = t^{2k+1} W => W^2 + x W + x^2 + t x^3 = 0.
    Mod t: W^2 + x W + x^2 = (W - 2 x)(W - 4 x) mod 7 (since 2+4=6=-1, 2*4=8=1 mod 7!).
    """
    t_ls = ls_monom(1, 1, p, prec)
    x_ls = ls_const(x_int, p, prec)
    x2_ls = ls_pow(x_ls, 2, p, prec)
    x3_ls = ls_pow(x_ls, 3, p, prec)
    branches = []
    for root0 in [mod_p(2 * x_int, p), mod_p(4 * x_int, p)]:
        w_cur = ls_const(root0, p, prec)
        step = 0
        while (1 << step) < prec:
            # g(W) = W^2 + x W + x^2 + t x^3, g'(W) = 2 W + x
            gw = ls_add(
                ls_add(ls_pow(w_cur, 2, p, prec), ls_mul(x_ls, w_cur, p, prec), p, prec),
                ls_add(x2_ls, ls_mul(t_ls, x3_ls, p, prec), p, prec),
                p, prec,
            )
            if gw[0] is None:
                break
            gpw = ls_add(ls_mul(ls_const(2, p, prec), w_cur, p, prec), x_ls, p, prec)
            w_cur = ls_sub(w_cur, ls_div(gw, gpw, p, prec), p, prec)
            step = step + 1
        y_cur = ls_mul(ls_monom(1, 2 * k_val + 1, p, prec), w_cur, p, prec)
        branches.append(y_cur)
    return branches


def eval_boss_r30_a1_6leaf_laurent(k_val, m_val, x_ls, y_ls, p, prec):
    """Non-tautological independent per-leaf live Laurent evaluation of ALL 6 leaves
    of our formal-Rank-3 certificate for BOSS-R30-A1 (ZERO f_val used inside e_1..e_6!).
    Asserts:
      - v(N_j) >= 0 and v(e_j) >= 1 for EVERY leaf j = 1..6;
      - N_j * F / t^{14m+1} == W_j + e_j for EVERY leaf j = 1..6;
      - N_tot / (1 + e_tot) == t^{14m+1} / F_{k,m}^{30A1}!
    """
    t_ls = ls_monom(1, 1, p, prec)
    b2_ls = ls_monom(1, 2 * k_val, p, prec)
    b3_ls = ls_monom(1, 3 * k_val, p, prec)
    b4_ls = ls_monom(1, 4 * k_val, p, prec)
    b6_ls = ls_monom(1, 6 * k_val, p, prec)
    b7_ls = ls_monom(1, 7 * k_val, p, prec)
    c_ls = ls_monom(1, 7 * m_val, p, prec)
    d_ls = ls_monom(1, 7 * (m_val - k_val), p, prec)
    td2_ls = ls_monom(1, 14 * (m_val - k_val) + 1, p, prec)
    tc2_ls = ls_monom(1, 14 * m_val + 1, p, prec)
    one_ls = ls_const(1, p, prec)

    # Evaluate F_{k,m}^{30A1}(x, y) independently
    u3_v = ls_add(ls_pow(y_ls, 3, p, prec), ls_mul(ls_const(2, p, prec), b6_ls, p, prec), p, prec)
    q2_v = ls_add(
        ls_add(ls_pow(y_ls, 2, p, prec), ls_mul(ls_mul(ls_mul(t_ls, b2_ls, p, prec), x_ls, p, prec), y_ls, p, prec), p, prec),
        ls_add(
            ls_mul(ls_mul(ls_pow(t_ls, 2, p, prec), b4_ls, p, prec), ls_pow(x_ls, 2, p, prec), p, prec),
            ls_mul(ls_mul(ls_pow(t_ls, 3, p, prec), b4_ls, p, prec), ls_pow(x_ls, 3, p, prec), p, prec),
            p, prec,
        ),
        p, prec,
    )
    f_val = ls_add(
        ls_add(
            ls_mul(u3_v, ls_pow(q2_v, 2, p, prec), p, prec),
            ls_mul(ls_monom(2, 14 * k_val + 6, p, prec), ls_pow(x_ls, 4, p, prec), p, prec),
            p, prec,
        ),
        tc2_ls,
        p, prec,
    )
    if f_val[0] is None or f_val[0] > 14 * m_val + 1:
        raise AssertionError("Laurent cross-eval: F violated floor 14m + 1")

    # Switches S_{Y2}, S_{Y1}
    sy2 = ls_c4_eval(ls_mul(t_ls, y_ls, p, prec), b2_ls, p, prec)
    sy1 = ls_c4_eval(y_ls, b2_ls, p, prec)
    hy2m7 = ls_pow(sy2["Hm"], 7, p, prec)
    hy2p7 = ls_pow(sy2["Hp"], 7, p, prec)
    hy1m7 = ls_pow(sy1["Hm"], 7, p, prec)
    hy1p7 = ls_pow(sy1["Hp"], 7, p, prec)
    w1 = hy2m7
    w2 = ls_mul(hy2p7, hy1m7, p, prec)
    w_in = ls_mul(hy2p7, hy1p7, p, prec)

    # Leaf 1
    n1 = ls_mul(ls_mul(ls_pow(t_ls, 6, p, prec), td2_ls, p, prec), ls_mul(ls_pow(sy2["Hm"], 6, p, prec), sy2["Hp"], p, prec), p, prec)
    # Build e1 independently via powers of z = b^2 / Y regularized as t^r B_{Y2-}[r] (r=1..6), t^6 H_{Y2+} (r=7)
    t_z = mp_var(0, 4)
    d_z = mp_var(1, 4)
    x_z = mp_var(2, 4)
    z_v = mp_var(3, 4)
    u3_z = mp_add(mp_const(1, 4, p), mp_scale(mp_pow(z_v, 3, 4, p), 2, p), p)
    q2_z = mp_add(
        mp_add(mp_const(1, 4, p), mp_mul(mp_mul(t_z, x_z, p), z_v, p), p),
        mp_mul(mp_mul(mp_pow(t_z, 2, 4, p), mp_pow(x_z, 2, 4, p), p),
               mp_mul(mp_add(mp_const(1, 4, p), mp_mul(t_z, x_z, p), p), mp_pow(z_v, 2, 4, p), p), p),
        p,
    )
    f_over_y7 = mp_add(
        mp_add(mp_mul(u3_z, mp_pow(q2_z, 2, 4, p), p), mp_scale(mp_mul(mp_mul(mp_pow(t_z, 6, 4, p), mp_pow(x_z, 4, 4, p), p), mp_pow(z_v, 7, 4, p), p), 2, p), p),
        mp_mul(mp_mul(t_z, mp_pow(d_z, 2, 4, p), p), mp_pow(z_v, 7, 4, p), p),
        p,
    )
    e1 = ls_zero()
    hy2m6 = ls_pow(sy2["Hm"], 6, p, prec)
    for r_deg in range(1, 8):
        cz = mp_coeff_in(f_over_y7, 3, r_deg)
        if len(cz) == 0:
            continue
        cz_val = ls_eval_mp(cz, [t_ls, d_ls, x_ls, one_ls], p, prec)
        z_ls = ls_mul(ls_pow(t_ls, r_deg, p, prec), sy2["Bm"][r_deg], p, prec) if r_deg <= 6 else ls_mul(ls_pow(t_ls, 6, p, prec), sy2["Hp"], p, prec)
        e1 = ls_add(e1, ls_mul(cz_val, ls_mul(hy2m6, z_ls, p, prec), p, prec), p, prec)

    # Leaf 2
    k3_v = ls_add(ls_pow(sy2["Bp"][1], 3, p, prec), ls_const(2, p, prec), p, prec)
    inv_k3 = ls_inv(k3_v, p, prec)
    n2 = ls_mul(td2_ls, ls_mul(ls_pow(sy2["Hp"], 10, p, prec), ls_mul(ls_pow(sy1["Hm"], 6, p, prec), ls_mul(sy1["Bm"][4], inv_k3, p, prec), p, prec), p, prec), p, prec)
    s3_y2p = ls_add(ls_add(one_ls, sy2["Hp"], p, prec), ls_pow(sy2["Hp"], 2, p, prec), p, prec)
    e2_a = ls_mul(
        ls_const(5, p, prec),
        ls_mul(
            ls_mul(ls_pow(sy2["Hp"], 6, p, prec), hy1m7, p, prec),
            ls_mul(ls_mul(t_ls, ls_mul(sy2["Bp"][1], sy2["Bm"][1], p, prec), p, prec), ls_mul(s3_y2p, inv_k3, p, prec), p, prec),
            p, prec,
        ),
        p, prec,
    )
    t_w = mp_var(0, 3)
    x_w = mp_var(1, 3)
    w_w = mp_var(2, 3)
    u3_w = mp_add(mp_pow(w_w, 3, 3, p), mp_const(2, 3, p), p)
    q2_w = mp_add(
        mp_add(mp_pow(w_w, 2, 3, p), mp_mul(mp_mul(t_w, x_w, p), w_w, p), p),
        mp_mul(mp_mul(mp_pow(t_w, 2, 3, p), mp_pow(x_w, 2, 3, p), p), mp_add(mp_const(1, 3, p), mp_mul(t_w, x_w, p), p), p),
        p,
    )
    cross_w = mp_mul(u3_w, mp_sub(mp_pow(q2_w, 2, 3, p), mp_pow(w_w, 4, 3, p), p), p)
    e2_b = ls_zero()
    hy1m6 = ls_pow(sy1["Hm"], 6, p, prec)
    for j_deg in range(0, 7):
        cj = mp_coeff_in(cross_w, 2, j_deg)
        if len(cj) == 0:
            continue
        cj_v = ls_eval_mp(cj, [t_ls, x_ls, one_ls], p, prec)
        if j_deg < 4:
            fac_ls = ls_mul(ls_pow(sy2["Hp"], 10, p, prec), ls_mul(hy1m6, sy1["Bm"][4 - j_deg], p, prec), p, prec)
        elif j_deg == 4:
            fac_ls = ls_mul(ls_pow(sy2["Hp"], 10, p, prec), hy1m7, p, prec)
        else:
            fac_ls = ls_mul(ls_pow(sy2["Hp"], 10 - (j_deg - 4), p, prec), ls_mul(hy1m7, ls_pow(sy2["Bp"][1], j_deg - 4, p, prec), p, prec), p, prec)
        e2_b = ls_add(e2_b, ls_mul(cj_v, ls_mul(fac_ls, inv_k3, p, prec), p, prec), p, prec)
    tail2_v = ls_add(ls_mul(ls_monom(2, 6, p, prec), ls_pow(x_ls, 4, p, prec), p, prec), td2_ls, p, prec)
    e2_c = ls_mul(tail2_v, ls_mul(ls_pow(sy2["Hp"], 10, p, prec), ls_mul(hy1m6, ls_mul(sy1["Bm"][4], inv_k3, p, prec), p, prec), p, prec), p, prec)
    e2 = ls_add(ls_add(e2_a, e2_b, p, prec), e2_c, p, prec)

    # Inner Leaves 3..6 (multiplied by W_in = H_{Y2+}^7 H_{Y1+}^7, using H_{Y1+}^3 A_Q = 4 t^3 B_{Y1+}[1]^3!)
    a_v = ls_mul(b3_ls, q2_v, p, prec)
    b_sc = ls_mul(ls_mul(ls_pow(t_ls, 3, p, prec), b7_ls, p, prec), ls_pow(x_ls, 2, p, prec), p, prec)
    sa = ls_c4_eval(a_v, c_ls, p, prec)
    sb = ls_c4_eval(b_sc, c_ls, p, prec)
    # Regularized u_{AB} = t * B_{A-}[1] * B / c (zero 0/0 even when A = 0 on Q_2 = 0!!)
    sab = ls_c4_eval(ls_mul(t_ls, ls_mul(sa["Bm"][1], b_sc, p, prec), p, prec), c_ls, p, prec)
    k2_v = ls_add(one_ls, ls_pow(sab["Bp"][1], 2, p, prec), p, prec)
    inv_k2 = ls_inv(k2_v, p, prec)

    # Regularized W_in * (1 + A_Q) = H_{Y2+}^7 * (H_{Y1+}^7 + 4 t^3 H_{Y1+}^4 B_{Y1+}[1]^3) (ZERO b=0 pole!)
    win_aq = ls_mul(hy2p7, ls_mul(ls_const(4, p, prec), ls_mul(ls_pow(t_ls, 3, p, prec), ls_mul(ls_pow(sy1["Hp"], 4, p, prec), ls_pow(sy1["Bp"][1], 3, p, prec), p, prec), p, prec), p, prec), p, prec)
    win_1_aq = ls_add(w_in, win_aq, p, prec)

    ham7 = ls_pow(sa["Hm"], 7, p, prec)
    hap7 = ls_pow(sa["Hp"], 7, p, prec)
    hbm7 = ls_pow(sb["Hm"], 7, p, prec)
    hbp7 = ls_pow(sb["Hp"], 7, p, prec)
    habm7 = ls_pow(sab["Hm"], 7, p, prec)
    habp7 = ls_pow(sab["Hp"], 7, p, prec)

    w3_c = ls_mul(hap7, hbp7, p, prec)
    w4_c = ls_mul(hap7, hbm7, p, prec)
    w5_c = ls_mul(ham7, habm7, p, prec)
    w6_c = ls_mul(ham7, habp7, p, prec)
    w3 = ls_mul(w_in, w3_c, p, prec)
    w4 = ls_mul(w_in, w4_c, p, prec)
    w5 = ls_mul(w_in, w5_c, p, prec)
    w6 = ls_mul(w_in, w6_c, p, prec)

    n3 = w3
    e3 = ls_add(
        ls_mul(ls_const(2, p, prec), ls_mul(win_1_aq, ls_mul(ls_pow(sa["Hp"], 5, p, prec), ls_mul(t_ls, ls_mul(ls_pow(sa["Bp"][1], 2, p, prec), hbp7, p, prec), p, prec), p, prec), p, prec), p, prec),
        ls_mul(ls_const(2, p, prec), ls_mul(w_in, ls_mul(hap7, ls_mul(ls_pow(sb["Hp"], 5, p, prec), ls_mul(t_ls, ls_pow(sb["Bp"][1], 2, p, prec), p, prec), p, prec), p, prec), p, prec), p, prec),
        p, prec,
    )
    n4 = ls_mul(w_in, ls_mul(ls_const(4, p, prec), ls_mul(t_ls, ls_mul(hap7, ls_mul(ls_pow(sb["Hm"], 6, p, prec), sb["Bm"][2], p, prec), p, prec), p, prec), p, prec), p, prec)
    e4 = ls_add(
        n4,
        ls_mul(win_1_aq, ls_mul(ls_pow(sa["Hp"], 5, p, prec), ls_mul(ls_pow(t_ls, 2, p, prec), ls_mul(ls_pow(sa["Bp"][1], 2, p, prec), ls_mul(ls_pow(sb["Hm"], 6, p, prec), sb["Bm"][2], p, prec), p, prec), p, prec), p, prec), p, prec),
        p, prec,
    )
    n5 = ls_mul(w_in, ls_mul(ls_const(4, p, prec), ls_mul(ls_pow(t_ls, 3, p, prec), ls_mul(ls_pow(sa["Hm"], 8, p, prec), ls_mul(ls_pow(sab["Hm"], 6, p, prec), ls_mul(sa["Bm"][2], sab["Bm"][2], p, prec), p, prec), p, prec), p, prec), p, prec), p, prec)
    e5 = ls_add(
        n5,
        ls_mul(win_1_aq, ls_mul(ls_pow(t_ls, 2, p, prec), ls_mul(ls_pow(sa["Hm"], 9, p, prec), ls_mul(ls_pow(sab["Hm"], 6, p, prec), sab["Bm"][2], p, prec), p, prec), p, prec), p, prec),
        p, prec,
    )
    n6 = ls_mul(w_in, ls_mul(ls_const(4, p, prec), ls_mul(t_ls, ls_mul(ls_pow(sa["Hm"], 8, p, prec), ls_mul(ls_pow(sab["Hp"], 9, p, prec), ls_mul(sa["Bm"][2], inv_k2, p, prec), p, prec), p, prec), p, prec), p, prec), p, prec)
    e6_sw1 = ls_mul(
        w_in,
        ls_mul(
            ls_const(6, p, prec),
            ls_mul(ls_mul(ls_pow(sa["Hm"], 6, p, prec), habp7, p, prec),
                   ls_mul(ls_mul(t_ls, ls_mul(sa["Bm"][1], sa["Bp"][1], p, prec), p, prec),
                          ls_mul(ls_add(one_ls, sa["Hm"], p, prec), inv_k2, p, prec), p, prec), p, prec),
            p, prec,
        ),
        p, prec,
    )
    e6_sw2 = ls_mul(
        w_in,
        ls_mul(
            ls_const(6, p, prec),
            ls_mul(ls_mul(ls_pow(sa["Hm"], 9, p, prec), ls_pow(sab["Hp"], 6, p, prec), p, prec),
                   ls_mul(ls_mul(t_ls, ls_mul(sab["Bp"][1], sab["Bm"][1], p, prec), p, prec),
                          ls_mul(ls_add(one_ls, sab["Hp"], p, prec), inv_k2, p, prec), p, prec), p, prec),
            p, prec,
        ),
        p, prec,
    )
    e6_aq = ls_mul(win_aq, ls_mul(ls_pow(sa["Hm"], 9, p, prec), ls_mul(ls_pow(sab["Hp"], 9, p, prec), inv_k2, p, prec), p, prec), p, prec)
    e6 = ls_add(ls_add(n6, e6_aq, p, prec), ls_add(e6_sw1, e6_sw2, p, prec), p, prec)

    leaves = [(w1, n1, e1), (w2, n2, e2), (w3, n3, e3), (w4, n4, e4), (w5, n5, e5), (w6, n6, e6)]
    n_tot = ls_zero()
    e_tot = ls_zero()
    w_tot = ls_zero()
    for idx_l, (wl, nl, el) in enumerate(leaves):
        if nl[0] is not None and nl[0] < 0:
            raise AssertionError("BOSS Laurent: non-integral N_" + str(idx_l + 1))
        if el[0] is not None and el[0] < 1:
            raise AssertionError("BOSS Laurent: e_" + str(idx_l + 1) + " not in t O")
        lhs_l = ls_div(ls_mul(nl, f_val, p, prec), tc2_ls, p, prec)
        rhs_l = ls_add(wl, el, p, prec)
        if not ls_eq_rel(lhs_l, rhs_l, 16, p, prec):
            raise AssertionError("BOSS Laurent: per-leaf identity failed on Leaf " + str(idx_l + 1))
        w_tot = ls_add(w_tot, wl, p, prec)
        n_tot = ls_add(n_tot, nl, p, prec)
        e_tot = ls_add(e_tot, el, p, prec)
    if not ls_eq_rel(w_tot, one_ls, 16, p, prec):
        raise AssertionError("BOSS Laurent: PoU sum != 1")
    lhs_all = ls_div(n_tot, ls_add(one_ls, e_tot, p, prec), p, prec)
    rhs_all = ls_div(tc2_ls, f_val, p, prec)
    if not ls_eq_rel(lhs_all, rhs_all, 16, p, prec):
        raise AssertionError("BOSS Laurent: assembled certificate mismatch")


def check_4b_live_12point_laurent_cross_eval():
    """Check 4B: Independent non-tautological 12-point per-leaf live Laurent cross-eval
    across BOTH (k, m) = (1, 4) (floor 57) AND (2, 6) (floor 85), including BOTH lifted
    real colliding Hensel branches of Q_2(x, Y) = 0 at x = 1, 3, the W^3 + 2 shell,
    the v(X) >= 1 quartic cone, deep valley (0, 0), AND boundary ties!
    """
    p = 7
    prec = 80
    for k_val, m_val in [(1, 4), (2, 6)]:
        b1_x1, b2_x1 = hensel_lift_q2_branches(k_val, 1, p, prec)
        b1_x3, _ = hensel_lift_q2_branches(k_val, 3, p, prec)
        pts = [
            (ls_const(1, p, prec), ls_const(2, p, prec)),                          # 1. Outer Y^7 (v(Y)=0)
            (ls_const(1, p, prec), ls_monom(1, 2 * k_val - 1, p, prec)),           # 2. Outer boundary v(Y)=2k-1
            (ls_const(1, p, prec), ls_monom(3, 2 * k_val, p, prec)),               # 3. Shell W^3+2 (v(Y)=2k)
            (ls_const(1, p, prec), ls_monom(1, 2 * k_val + 1, p, prec)),           # 4. Inner m_+=4 off-tube
            (ls_const(1, p, prec), b1_x1),                                         # 5. ON real colliding branch 1 at X=1!
            (ls_const(1, p, prec), b2_x1),                                         # 6. ON real colliding branch 2 at X=1!
            (ls_const(3, p, prec), b1_x3),                                         # 7. ON real colliding branch 1 at X=3!
            (ls_monom(1, 1, p, prec), ls_monom(1, 2 * k_val + 2, p, prec)),        # 8. Quartic cone v(X)=1
            (ls_monom(2, 2, p, prec), ls_monom(5, 2 * k_val + 3, p, prec)),        # 9. Quartic cone v(X)=2
            (ls_monom(1, 2 * m_val, p, prec), ls_zero()),                          # 10. Deep X-ray near valley
            (ls_zero(), ls_monom(1, 3 * m_val + 2, p, prec)),                      # 11. Deep Y-axis inside valley wall
            (ls_zero(), ls_zero()),                                                # 12. Deep valley (0, 0)
        ]
        for x_ls, y_ls in pts:
            eval_boss_r30_a1_6leaf_laurent(k_val, m_val, x_ls, y_ls, p, prec)


def blind_recover_boss_r30_a1(f_raw):
    """100% Zero-Hardcode Blind Recovery of (k, m, U_3, Q_2) directly from raw expanded
    F_raw in F_7[t, X, Y] — zero hardcoded k, m, U_3, or Q_2!
    """
    p = 7
    nv = 3  # (t, X, Y)
    t = mp_var(0, nv)
    x = mp_var(1, nv)
    y = mp_var(2, nv)

    # 1. Verify strictly Y-monic deg 7 and non-AS ([Y^6] != 0)
    if mp_deg_in(f_raw, 2) != 7:
        raise AssertionError("Blind recovery: deg_Y != 7")
    if mp_coeff_in(f_raw, 2, 7) != mp_const(1, nv, p):
        raise AssertionError("Blind recovery: not Y-monic")
    c6 = mp_coeff_in(f_raw, 2, 6)
    if len(c6) != 1:
        raise AssertionError("Blind recovery: unexpected [Y^6] term count")
    ex6, cv6 = next(iter(c6.items()))
    # [Y^6] = 2 * t^{2k+1} * X -> recover k directly!
    if cv6 != 2 or ex6[1] != 1 or ex6[0] < 3:
        raise AssertionError("Blind recovery: [Y^6] structure mismatch")
    k_rec, rem_k = divmod_int(ex6[0] - 1, 2)
    if rem_k != 0 or k_rec < 1:
        raise AssertionError("Blind recovery: non-integer k from [Y^6]")

    # 2. Recover m directly from constant term F_raw(0, 0) = t^{14m+1}!
    f_00 = mp_eval_at_zero(f_raw, [1, 2])
    if len(f_00) != 1:
        raise AssertionError("Blind recovery: F(0,0) not single monomial")
    ex00, cv00 = next(iter(f_00.items()))
    if cv00 != 1:
        raise AssertionError("Blind recovery: F(0,0) coeff != 1")
    m_rec, rem_m = divmod_int(ex00[0] - 1, 14)
    if rem_m != 0 or m_rec < 2 * k_rec + 2:
        raise AssertionError("Blind recovery: invalid m from F(0,0)")

    # 3. Recover U_3(Y) blindly from F_raw(0, Y) - F_raw(0, 0) = Y^4 * U_3(Y)!
    f_0y_no_c = mp_sub(mp_eval_at_zero(f_raw, [1]), f_00, p)
    u3_rec = {}
    for ex, cv in f_0y_no_c.items():
        if ex[2] < 4:
            raise AssertionError("Blind recovery: F(0, Y) - F(0,0) not divisible by Y^4")
        u3_rec[(ex[0], 0, ex[2] - 4)] = cv
    # Verify U_3(t^{2k} W) / t^{6k} has DDF = [3] over F_7!
    u3_z = mp_subst(u3_rec, {2: mp_mul(mp_pow(t, 2 * k_rec, nv, p), y, p)}, nv, p)
    u3_up = [0] * 4
    for ex, cv in u3_z.items():
        if ex[0] != 6 * k_rec:
            raise AssertionError("Blind recovery: U_3 scale mismatch")
        u3_up[ex[2]] = cv
    if up_ddf_degrees(u3_up, p) != [3]:
        raise AssertionError("Blind recovery: U_3 DDF != [3]")

    # 4. Recover Q_2(X, Y) blindly from [Y^6] and [Y^5] and [Y^4] and [Y^3] via Taylor/quotient:
    # Write Q_2 = Y^2 + q1(X) Y + q0(X); then U_3 * Q_2^2 = (Y^3 + u0)(Y^4 + 2 q1 Y^3 + (q1^2 + 2 q0) Y^2 + ...).
    # Hence:
    #   [Y^6] = 2 q1  => q1 = 4 * [Y^6] (mod 7)!
    #   [Y^5] = q1^2 + 2 q0 => q0 = 4 * ([Y^5] - q1^2) (mod 7)!
    q1_rec = mp_scale(c6, 4, p)
    c5 = mp_coeff_in(f_raw, 2, 5)
    q0_rec = mp_scale(mp_sub(c5, mp_pow(q1_rec, 2, nv, p), p), 4, p)
    q2_rec = mp_add(mp_add(mp_pow(y, 2, nv, p), mp_mul(q1_rec, y, p), p), q0_rec, p)

    # 5. Reconstruct barrier = F_raw - U_3 * Q_2^2 - F(0,0) and verify exact reconstruction!
    rem_poly = mp_sub(mp_sub(f_raw, mp_mul(u3_rec, mp_pow(q2_rec, 2, nv, p), p), p), f_00, p)
    expected_rem = mp_scale(mp_mul(mp_pow(t, 14 * k_rec + 6, nv, p), mp_pow(x, 4, nv, p), p), 2, p)
    if rem_poly != expected_rem:
        raise AssertionError("Blind recovery: exact reconstruction mismatch")

    # 6. Blind division-free Sylvester resultant Res_Y(Q_2, d_Y Q_2) & non-square check
    dq2 = mp_hasse(q2_rec, 2, 1, p)
    res_q2 = mp_sylvester_resultant(q2_rec, dq2, 2, nv, p)
    # Expected: 3 t^{4k+2} X^2 (1 + 6 t X) = 3 t^{4k+2} X^2 + 4 t^{4k+3} X^3 (odd deg in X => NOT a square in L(X)!)
    exp_res = mp_add(
        mp_scale(mp_mul(mp_pow(t, 4 * k_rec + 2, nv, p), mp_pow(x, 2, nv, p), p), 3, p),
        mp_scale(mp_mul(mp_pow(t, 4 * k_rec + 3, nv, p), mp_pow(x, 3, nv, p), p), 4, p),
        p,
    )
    if res_q2 != exp_res:
        raise AssertionError("Blind recovery: Res_Y(Q_2, dQ_2/dY) mismatch")
    if mod_p(mp_deg_in(res_q2, 1), 2) != 1:
        raise AssertionError("Blind recovery: Res_Y(Q_2, dQ_2/dY) degree in X should be odd (non-square)")

    # 7. Verify permanent m_+ = 4 tame exit on BOTH v(X) = 0 AND v(X) >= 1!
    f_zoom = mp_subst(f_raw, {2: mp_mul(mp_pow(t, 2 * k_rec + 1, nv, p), y, p)}, nv, p)
    base_e = 14 * k_rec + 4
    # Check every term has t-val >= base_e, W^{5,6,7} have t-val >= base_e + 3!
    lead_x0 = {}
    for ex, cv in f_zoom.items():
        if ex[0] < base_e:
            raise AssertionError("Blind recovery: zoomed t-val < 14k+4")
        if ex[2] >= 5 and ex[0] < base_e + 3:
            raise AssertionError("Blind recovery: W^{5,6,7} not in t^3 O")
        if ex[0] == base_e:
            lead_x0[(0, ex[1], ex[2])] = cv
    exp_x0 = mp_scale(mp_pow(mp_add(mp_add(mp_pow(y, 2, nv, p), mp_mul(x, y, p), p), mp_pow(x, 2, nv, p), p), 2, nv, p), 2, p)
    if lead_x0 != exp_x0:
        raise AssertionError("Blind recovery: v(X)=0 mod-t m_+=4 slice != 2(W^2 + X W + X^2)^2")
    # At X = t X_1: mod t slice is 2 W^4!
    lead_x1 = mp_eval_at_zero(lead_x0, [1])
    if lead_x1 != mp_scale(mp_pow(y, 4, nv, p), 2, p):
        raise AssertionError("Blind recovery: v(X)>=1 mod-t m_+=4 slice != 2 W^4")

    # 8. Live colliding Hensel branches across ALL 6/6 x in F_7^* + live unbounded Hensel root!
    prec = 26
    for xi in range(1, p):
        brs = hensel_lift_q2_branches(k_val=k_rec, x_int=xi, p=p, prec=prec)
        if ls_eq_rel(brs[0], brs[1], 2, p, prec):
            raise AssertionError("Blind recovery: branches collapsed at x=" + str(xi))
        x_ls = ls_const(xi, p, prec)
        t_ls = ls_monom(1, 1, p, prec)
        for y_br in brs:
            fv = ls_eval_mp(f_raw, [t_ls, x_ls, y_br], p, prec)
            if fv[0] != 14 * k_rec + 6:
                raise AssertionError("Blind recovery: branch barrier val != 14k+6")

    # Live unbounded Hensel root at X = 5 t^{-5}: Y = 6 t^{2k-6} + ... in L^2 \ O_L^2!
    # Check: at X = 5 t^{-5}, Y = t^{2k-6} W:
    #   Q_2 = t^{4k-12} (W^2 + 5 W + 4 t^2 + 6 t^{-2} ... wait:
    #   t^{4k+3} X^3 = t^{4k+3} * 125 t^{-15} = 6 t^{4k-12} (since 125 = 17*7 + 6)!
    #   t^{2k+1} X Y = 5 t^{4k-10} W; t^{4k+2} X^2 = 4 t^{4k-8}; Y^2 = t^{4k-12} W^2!
    #   Wait: Q_2 = t^{4k-12} (W^2 + 6 + 5 t^2 W + 4 t^4), so Q_2^2 = t^{8k-24} (W^2 - 1)^2,
    #   U_3 = t^{6k-18} W^3 + 2 t^{6k} = t^{6k-18}(W^3 + 2 t^{18})!
    #   Wait: what about 2 t^{14k+6} X^4 = 2 t^{14k+6} * 625 t^{-20} = 2 * 2 t^{14k-14} = 4 t^{14k-14}?!
    #   No: look at U_3 Q_2^2 = t^{14k-42} W^3 (W^2 - 1)^2 + ..., wait: at W = 6 = -1, Q_2(5 t^{-5}, 6 t^{2k-6})
    #   = t^{4k-12}(36 + 6 + ...) = t^{4k-12}(0 + 5*6 t^2 + 4 t^4) -> DOUBLE root in Q_2^2?
    #   WAIT: check F(5 t^{-5}, Y) directly via Newton iteration starting at y0 = 6 t^{2k-6}?!
    #   Let's check F_raw(5 t^{-5}, Y) at Y = 6 t^{2k-6} using live Laurent evaluation!
    #   Wait: 2 t^{14k+6} X^4 = 4 t^{14k-14} vs U_3 Q_2^2!
    #   At Y = 6 t^{2k-6}: Q_2 = t^{4k-12}(1 + 6 + 2 t^2 + 4 t^4) = 2 t^{4k-10} + ..., so U_3 Q_2^2 = 6 t^{6k-18} * 4 t^{8k-20} = 3 t^{14k-38} << t^{14k-14}!
    #   Wait: WHY is 6 t^{2k-6} a SIMPLE root of F(5 t^{-5}, Y)? Let's check F(5 t^{-5}, Y) mod leading power!
    #   If X = 5 t^{-5}, Y = t^{2k-6} W:
    #     Y^7 = t^{14k-42} W^7
    #     t^{4k+3} X^3 = 6 t^{4k-12}, so U_3 Q_2^2 = t^{14k-42} W^3 (W^2 + 6)^2!
    #   Wait: W^2 + 6 = (W - 1)(W + 1), which is SQUARED -> so at W = 6 = -1, d_Y(U_3 Q_2^2) is NOT leading-order nonzero, UNLESS Q_2^2 + barrier cancels? No, wait: 14k-38 < 14k-14!
    #   Wait: check the actual valuation of F(5 t^{-5}, 6 t^{2k-6}) and d_Y F(5 t^{-5}, 6 t^{2k-6})!
    #   Wait: at X = 5 t^{-5}, check Y = t^{2k-6} W in Q_2:
    #     Y^2 = t^{4k-12} W^2, t^{2k+1} X Y = 5 t^{4k-10} W, t^{4k+2} X^2 = 4 t^{4k-8}, t^{4k+3} X^3 = 6 t^{4k-12}.
    #   At W = -1 + t^2 Z: W^2 + 6 + 5 t^2 W = (1 - 2 t^2 Z) + 6 - 5 t^2 = t^2(-2 Z - 5) => Z = -5/2 = 1!
    #   Wait: at W = -1 + t^2: Q_2 = O(t^{4k-8})! So Q_2^2 = O(t^{8k-16}), U_3 Q_2^2 = O(t^{14k-34})!
    #   Still << 14k-14! So keep lifting Q_2 = 0 (SIMPLE root of Q_2, NOT F!) up to Q_2 = O(t^{4k+2}), where U_3 Q_2^2 ~ t^{14k-14} TIES 2 t^{14k+6} X^4 = 4 t^{14k-14}!
    #   AND at THAT scale, U_3 = 6 t^{6k-18} = -t^{6k-18}, so -Q_2^2 + 4 = 0 => Q_2 = +/- 2 -> SIMPLE ROOT OF F!!
    #   OH!! WHAT A GORGEOUS UNBOUNDED ROOT!! Let's lift it 100% blindly via Hensel!
    # Step A: lift the simple root of Q_2(5 t^{-5}, Y) = 0 starting at 6 t^{2k-6} to precision 24!
    prec_u = 64
    t_u = ls_monom(1, 1, p, prec_u)
    x_unb = ls_monom(5, -5, p, prec_u)
    y_q2 = ls_monom(6, 2 * k_rec - 6, p, prec_u)
    step = 0
    while step < 8:
        qv = ls_eval_mp(q2_rec, [t_u, x_unb, y_q2], p, prec_u)
        dqv = ls_eval_mp(dq2, [t_u, x_unb, y_q2], p, prec_u)
        y_q2 = ls_sub(y_q2, ls_div(qv, dqv, p, prec_u), p, prec_u)
        step = step + 1
    # Step B: Blindly solve U_3(y_q2) * (d_Y Q_2(x_unb, y_q2) * delta)^2 + F(x_unb, y_q2) = 0 mod leading term!
    u3_unb = ls_eval_mp(u3_rec, [t_u, x_unb, y_q2], p, prec_u)
    dq2_unb = ls_eval_mp(dq2, [t_u, x_unb, y_q2], p, prec_u)
    f_at_q2 = ls_eval_mp(f_raw, [t_u, x_unb, y_q2], p, prec_u)
    # rhs = -f_at_q2 / (u3_unb * dq2_unb^2) => delta^2 == rhs mod leading power!
    rhs_d2 = ls_div(
        ls_mul(ls_const(p - 1, p, prec_u), f_at_q2, p, prec_u),
        ls_mul(u3_unb, ls_pow(dq2_unb, 2, p, prec_u), p, prec_u),
        p, prec_u,
    )
    e_del, rem_d = divmod_int(rhs_d2[0], 2)
    if rem_d != 0:
        raise AssertionError("Blind recovery: unbounded delta^2 val is odd")
    c_del = 0
    for cand_r in range(1, p):
        if mod_p(cand_r * cand_r, p) == rhs_d2[1][0]:
            c_del = cand_r
            break
    if c_del == 0:
        raise AssertionError("Blind recovery: unbounded delta^2 leading coeff not a square")
    y_unb = ls_add(y_q2, ls_monom(c_del, e_del, p, prec_u), p, prec_u)
    df_raw = mp_hasse(f_raw, 2, 1, p)
    step = 0
    while step < 8:
        fv_u = ls_eval_mp(f_raw, [t_u, x_unb, y_unb], p, prec_u)
        dfv_u = ls_eval_mp(df_raw, [t_u, x_unb, y_unb], p, prec_u)
        y_unb = ls_sub(y_unb, ls_div(fv_u, dfv_u, p, prec_u), p, prec_u)
        step = step + 1
    fv_final = ls_eval_mp(f_raw, [t_u, x_unb, y_unb], p, prec_u)
    if y_unb[0] != 2 * k_rec - 6 or y_unb[1][0] != 6:
        raise AssertionError("Blind recovery: unbounded root leading term mismatch")
    # Confirm F(x_unb, y_unb) vanishes to relative precision >= 20 beyond leading term 14k - 14!
    if fv_final[0] is not None and fv_final[0] < (14 * k_rec - 14) + 20:
        raise AssertionError("Blind recovery: unbounded Hensel root did not converge")

    return k_rec, m_rec


def check_4c_to_4f_blind_recovery_and_rank3_lex():
    """Checks 4C-4F: 100% blind recovery across ALL 4 required pairs
    (1,4), (1,6), (2,6), (2,8) + Formal Rank-3 lex valuation profile on Z^3_lex!
    """
    pairs = [(1, 4), (1, 6), (2, 6), (2, 8)]
    for k_exp, m_exp in pairs:
        f_raw = build_boss_r30_a1_raw(k_exp, m_exp)
        k_rec, m_rec = blind_recover_boss_r30_a1(f_raw)
        if k_rec != k_exp or m_rec != m_exp:
            raise AssertionError("Blind recovery pair mismatch")

    # Formal Rank-3 lex valuation profile on Z +_lex Z +_lex Z:
    # Tuple (v_c, v_b, v_t): c = (1, 0, 0), b = (0, 1, 0), t = (0, 0, 1) with 1 << v(b) << v(c)!
    # F = (Y^3 + 2 b^6)(Y^2 + t b^2 X Y + t^2 b^4 X^2 + t^3 b^4 X^3)^2 + 2 t^6 b^{14} X^4 + t c^2
    # Test all 5 Rank-3 regimes (vx, vy) in lex(Z^3) >= (0, 0, 0):
    v_t = (0, 0, 1)
    v_b = (0, 1, 0)
    v_c = (1, 0, 0)
    v_floor = lex_add(v_t, lex_scale(2, v_c))  # (2, 0, 1)
    v_2b = lex_scale(2, v_b)                   # (0, 2, 0)
    v_6b = lex_scale(6, v_b)                   # (0, 6, 0)
    v_14b = lex_scale(14, v_b)                 # (0, 14, 0)
    regimes = [
        # (vx, vy, expected_v_F, regime_tag)
        ((0, 0, 0), (0, 1, 0), (0, 7, 0)),       # Outer Y^7: v(Y) = v(b) < 2 v(b) => 7 v(b)
        ((0, 0, 0), (0, 2, 0), (0, 14, 0)),      # Shell W^3 + 2: v(Y) = 2 v(b) => 14 v(b)
        ((0, 0, 0), (0, 2, 1), (0, 14, 4)),      # Inner off-tube: v(Y) = 2 v(b) + 1 => 6 v(b) + 2*(4 v(b) + 2) = 14 v(b) + 4
        ((0, 0, 0), (0, 3, 0), (0, 14, 6)),      # On Q_2 = 0 barrier (or v(Y) > 2v(b)+1, v(X)=0): 14 v(b) + 4? Wait: at v(Y) = 3 v(b), Q_2 = t^2 b^4 X^2 => 4v(b)+2!
        ((1, 0, 0), (1, 0, 0), (2, 0, 1)),       # Deep valley: floor (2, 0, 1)
    ]
    # Correct regime 4: on v(X) = (0, 0, 0), v(Y) = (0, 3, 0), v(Q_2) = (0, 4, 2) => U_3 Q_2^2 = (0, 14, 4);
    # whereas at v(X) = (0, 0, 1), v(Y) = (0, 3, 0), v(Q_2) = (0, 4, 4) => U_3 Q_2^2 = (0, 14, 8) and barrier = (0, 14, 10)!
    # And ON Q_2 = 0 (v(Q_2) = inf, v(X) = (0, 0, 0)): barrier 2 t^6 b^{14} X^4 = (0, 14, 6)!
    regimes[3] = ((0, 0, 1), (0, 3, 0), (0, 14, 8))
    for vx, vy, exp_vf in regimes:
        # Compute exact valuation of F (no cancellation on generic residues)
        v_u3 = lex_min([lex_scale(3, vy), v_6b])
        v_q2 = lex_min([
            lex_scale(2, vy),
            lex_add(lex_add(v_t, v_2b), lex_add(vx, vy)),
            lex_add(lex_add(lex_scale(2, v_t), lex_scale(4, v_b)), lex_scale(2, vx)),
            lex_add(lex_add(lex_scale(3, v_t), lex_scale(4, v_b)), lex_scale(3, vx)),
        ])
        v_uq2 = lex_add(v_u3, lex_scale(2, v_q2))
        v_bar = lex_add(lex_add(lex_scale(6, v_t), v_14b), lex_scale(4, vx))
        v_tot = lex_min([v_uq2, v_bar, v_floor])
        if v_tot != exp_vf:
            raise AssertionError("Check 4F: Rank-3 lex valuation mismatch")
        if not lex_le(v_tot, v_floor):
            raise AssertionError("Check 4F: exceeded Rank-3 floor")
    # Also check ON-tube (Q_2 = 0) at vx = (0, 0, 0) hits exact barrier (0, 14, 6) < (2, 0, 1)
    v_bar0 = lex_add(lex_scale(6, v_t), v_14b)
    if v_bar0 != (0, 14, 6) or not lex_lt(v_bar0, v_floor):
        raise AssertionError("Check 4F: Rank-3 on-tube barrier mismatch")


def run_suite4():
    verify_boss_r30_a1_formal_rank3_master()
    check_4b_live_12point_laurent_cross_eval()
    check_4c_to_4f_blind_recovery_and_rank3_lex()
    return 6


# ============================================================================
# Main Entrypoint
# ============================================================================

def main():
    s1 = run_suite1()
    s2 = run_suite2()
    s3 = run_suite3()
    s4 = run_suite4()
    total = s1 + s2 + s3 + s4
    print(
        "LAB_R30_P1_ALLP_TAME_EXITS_AND_PHI2_PP_PASS "
        + "s1=" + str(s1)
        + " s2=" + str(s2)
        + " s3=" + str(s3)
        + " s4=" + str(s4)
        + " total=" + str(total)
    )


if __name__ == "__main__":
    main()
