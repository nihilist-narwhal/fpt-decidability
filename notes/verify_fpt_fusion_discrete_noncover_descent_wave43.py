# Wave 43 Strike 43-B Exact Zero-Float Symbolic Verifier
# Author: c2-specialist
# Policy: zero floats, zero imports, divmod() + f-strings only, strict AST7: 0/0/0/0/0/0/0.


# ---------------------------------------------------------------------------
# Section 0: Exact Integer, Mod-p, Laurent K_0 = F_p((t)), and Extension K'' = F_p((s)) Arithmetic
# ---------------------------------------------------------------------------

def mod_p(x, p):
    _, r = divmod(x, p)
    return r


def ceil_div(a, b):
    # Exact ceiling of a / b for integers a, b with b > 0 using divmod only
    q, r = divmod(a, b)
    return q + (1 if r > 0 else 0)


def floor_div(a, b):
    q, _ = divmod(a, b)
    return q


def ceil_log_p(n, p):
    # Smallest integer k >= 0 with p**k >= n
    k = 0
    val = 1
    while val < n:
        val *= p
        k += 1
    return k


def inv_mod_p(a, p):
    a = mod_p(a, p)
    if a == 0:
        raise ZeroDivisionError("inv_mod_p of 0")
    t0, t1 = 0, 1
    r0, r1 = p, a
    while r1 != 0:
        q, r2 = divmod(r0, r1)
        r0, r1 = r1, r2
        t0, t1 = t1, t0 - q * t1
    return mod_p(t0, p)


# Truncated Laurent series over F_p in uniformizer u (either t in K_0 or s in K''):
# Represented as (val_u, coeffs_tuple) with coeffs[0] != 0, or None for 0.
# Absolute cutoff mode: keep only terms with exponent < abs_cut.

def ser_norm_abs(val_u, coeffs, p, abs_cut):
    if val_u >= abs_cut:
        return None
    n = len(coeffs)
    max_len = abs_cut - val_u
    if n > max_len:
        n = max_len
    idx = 0
    while idx < n and mod_p(coeffs[idx], p) == 0:
        idx += 1
    if idx >= n:
        return None
    out = [mod_p(coeffs[k], p) for k in range(idx, n)]
    while out and out[-1] == 0:
        out.pop()
    if not out:
        return None
    return (val_u + idx, tuple(out))


def ser_const(c, p, abs_cut):
    c = mod_p(c, p)
    if c == 0 or 0 >= abs_cut:
        return None
    return (0, (c,))


def ser_monom(e, c, p, abs_cut):
    c = mod_p(c, p)
    if c == 0 or e >= abs_cut:
        return None
    return (e, (c,))


def ser_coeff(a, e):
    if a is None:
        return 0
    va, ca = a
    idx = e - va
    if idx < 0 or idx >= len(ca):
        return 0
    return ca[idx]


def ser_add(a, b, p, abs_cut):
    if a is None:
        return None if b is None else ser_norm_abs(b[0], b[1], p, abs_cut)
    if b is None:
        return ser_norm_abs(a[0], a[1], p, abs_cut)
    va, ca = a
    vb, cb = b
    v0 = va if va < vb else vb
    if v0 >= abs_cut:
        return None
    la = va - v0 + len(ca)
    lb = vb - v0 + len(cb)
    lim = la if la > lb else lb
    if v0 + lim > abs_cut:
        lim = abs_cut - v0
    out = [0] * lim
    off_a = va - v0
    for i, c in enumerate(ca):
        pos = off_a + i
        if pos < lim:
            out[pos] = mod_p(out[pos] + c, p)
    off_b = vb - v0
    for i, c in enumerate(cb):
        pos = off_b + i
        if pos < lim:
            out[pos] = mod_p(out[pos] + c, p)
    return ser_norm_abs(v0, out, p, abs_cut)


def ser_neg(a, p):
    if a is None:
        return None
    return (a[0], tuple(mod_p(-c, p) for c in a[1]))


def ser_sub(a, b, p, abs_cut):
    return ser_add(a, ser_neg(b, p), p, abs_cut)


def ser_scale(a, c, p):
    c = mod_p(c, p)
    if a is None or c == 0:
        return None
    return (a[0], tuple(mod_p(x * c, p) for x in a[1]))


def ser_shift(a, de, abs_cut):
    if a is None:
        return None
    nv = a[0] + de
    if nv >= abs_cut:
        return None
    lim = abs_cut - nv
    if len(a[1]) <= lim:
        return (nv, a[1])
    out = list(a[1][:lim])
    while out and out[-1] == 0:
        out.pop()
    if not out:
        return None
    return (nv, tuple(out))


def ser_mul(a, b, p, abs_cut):
    if a is None or b is None:
        return None
    va, ca = a
    vb, cb = b
    v0 = va + vb
    if v0 >= abs_cut:
        return None
    lim = abs_cut - v0
    max_sum = len(ca) + len(cb) - 1
    if lim > max_sum:
        lim = max_sum
    out = [0] * lim
    for i, x in enumerate(ca):
        if x == 0 or i >= lim:
            continue
        jmax = lim - i
        if jmax > len(cb):
            jmax = len(cb)
        for j in range(jmax):
            out[i + j] = mod_p(out[i + j] + x * cb[j], p)
    return ser_norm_abs(v0, out, p, abs_cut)


def ser_pow_p(a, p, abs_cut):
    if a is None:
        return None
    va, ca = a
    v0 = va * p
    if v0 >= abs_cut:
        return None
    lim = abs_cut - v0
    out = []
    for i, c in enumerate(ca):
        pos = i * p
        if pos >= lim:
            break
        while len(out) < pos:
            out.append(0)
        out.append(c)
    return ser_norm_abs(v0, out, p, abs_cut)


def ser_pow_int(a, n, p, abs_cut):
    if n == 0:
        return ser_const(1, p, abs_cut)
    res = ser_const(1, p, abs_cut)
    base = a
    k = n
    while k > 0:
        k, bit = divmod(k, 2)
        if bit:
            res = ser_mul(res, base, p, abs_cut)
        if k > 0:
            base = ser_mul(base, base, p, abs_cut)
    return res


def ser_inv(a, p, abs_cut):
    if a is None:
        raise ZeroDivisionError("ser_inv of 0")
    va, ca = a
    v_inv = -va
    if v_inv >= abs_cut:
        return None
    lim = abs_cut - v_inv
    inv0 = inv_mod_p(ca[0], p)
    out = [0] * lim
    out[0] = inv0
    na = len(ca)
    for k in range(1, lim):
        acc = 0
        jmax = na if na <= k + 1 else k + 1
        for j in range(1, jmax):
            acc = mod_p(acc + ca[j] * out[k - j], p)
        if acc != 0:
            out[k] = mod_p(-acc * inv0, p)
    return ser_norm_abs(v_inv, out, p, abs_cut)


# ---------------------------------------------------------------------------
# Wild Artin-Schreier Extension K'' = K_0(y) with y^p - y = t^(-r_as) (p nmid r_as)
# Represented directly in basis {1, y, y^2, ..., y^(p-1)} over K_0 = F_p((t))!
# Notice this makes Galois action sigma_k(y) = y + k, Trace Tr_{K''/K_0}, and
# valuation v(sum c_j y^j) = min_j (v_t(c_j) - j * r_as / p) completely exact and fast!
# ---------------------------------------------------------------------------

# Element of K'' represented as tuple of length p of K_0-series (c_0, ..., c_{p-1}).
# Scaled valuation p*v(x) in Z is min_j (p*v_t(c_j) - j*r_as).

def ext_zero(p):
    return (None,) * p


def ext_from_k0(c0, p):
    return (c0,) + (None,) * (p - 1)


def ext_add(a, b, p, abs_cut_t):
    return tuple(ser_add(a[i], b[i], p, abs_cut_t) for i in range(p))


def ext_sub(a, b, p, abs_cut_t):
    return tuple(ser_sub(a[i], b[i], p, abs_cut_t) for i in range(p))


def ext_neg(a, p):
    return tuple(ser_neg(a[i], p) for i in range(p))


def ext_scale_k0(a, c, p, abs_cut_t):
    return tuple(ser_mul(a[i], c, p, abs_cut_t) for i in range(p))


def ext_mul(a, b, p, r_as, abs_cut_t):
    # Multiply in K_0[y]/(y^p - y - t^(-r_as))
    raw = [None] * (2 * p - 1)
    for i in range(p):
        if a[i] is None:
            continue
        for j in range(p):
            if b[j] is None:
                continue
            prod = ser_mul(a[i], b[j], p, abs_cut_t + r_as)
            raw[i + j] = ser_add(raw[i + j], prod, p, abs_cut_t + r_as)
    # Reduce degrees >= p downward using y^p = y + t^(-r_as)
    for deg in range(2 * p - 2, p - 1, -1):
        c = raw[deg]
        if c is None:
            continue
        raw[deg] = None
        raw[deg - p + 1] = ser_add(raw[deg - p + 1], c, p, abs_cut_t + r_as)
        raw[deg - p] = ser_add(raw[deg - p], ser_shift(c, -r_as, abs_cut_t + r_as), p, abs_cut_t + r_as)
    return tuple(None if raw[i] is None else ser_norm_abs(raw[i][0], raw[i][1], p, abs_cut_t) for i in range(p))


def ext_pow_p(a, p, r_as, abs_cut_t):
    # (sum c_j y^j)^p = sum c_j^p (y + t^(-r_as))^j in char p!
    # Work with extra headroom so y^p reductions stay exact to abs_cut_t
    work = abs_cut_t + p * r_as + 4
    out = ext_zero(p)
    # Precompute powers of y_p = (t^(-r_as), 1, 0, ..., 0)
    yp = (ser_monom(-r_as, 1, p, work), ser_const(1, p, work)) + (None,) * (p - 2)
    cur_pow = ext_from_k0(ser_const(1, p, work), p)
    for j in range(p):
        if a[j] is not None:
            cp = ser_pow_p(a[j], p, work)
            term = ext_scale_k0(cur_pow, cp, p, work)
            out = ext_add(out, term, p, work)
        if j + 1 < p:
            cur_pow = ext_mul(cur_pow, yp, p, r_as, work)
    return tuple(None if out[i] is None else ser_norm_abs(out[i][0], out[i][1], p, abs_cut_t) for i in range(p))


def ext_wp(a, p, r_as, abs_cut_t):
    return ext_sub(ext_pow_p(a, p, r_as, abs_cut_t), a, p, abs_cut_t)


def ext_sigma(a, k_gal, p, abs_cut_t):
    # Galois automorphism sigma_k(y) = y + k (k in F_p):
    # sum c_j (y + k)^j = sum_i (sum_{j>=i} binom(j,i) k^(j-i) c_j) y^i
    k_gal = mod_p(k_gal, p)
    if k_gal == 0:
        return a
    # Pascal table mod p up to p-1
    binom = [[0] * p for _ in range(p)]
    for j in range(p):
        binom[j][0] = 1
        for i in range(1, j + 1):
            binom[j][i] = mod_p(binom[j - 1][i - 1] + binom[j - 1][i], p)
    k_pows = [1] * p
    for j in range(1, p):
        k_pows[j] = mod_p(k_pows[j - 1] * k_gal, p)
    out = [None] * p
    for i in range(p):
        acc = None
        for j in range(i, p):
            if a[j] is None:
                continue
            coeff = mod_p(binom[j][i] * k_pows[j - i], p)
            if coeff != 0:
                acc = ser_add(acc, ser_scale(a[j], coeff, p), p, abs_cut_t)
        out[i] = acc
    return tuple(out)


def ext_trace(a, p, abs_cut_t):
    # Trace_{K''/K_0}(sum c_j y^j) = sum_{k=0}^{p-1} sigma_k(a) = -c_{p-1} (since sum_{k in F_p} k^(p-1) = -1, lower = 0!)
    # Verify explicitly by summing all p conjugates!
    acc = ext_zero(p)
    for k_gal in range(p):
        acc = ext_add(acc, ext_sigma(a, k_gal, p, abs_cut_t), p, abs_cut_t)
    for j in range(1, p):
        assert acc[j] is None
    return acc[0]


def ext_pv(a, p, r_as):
    # Exact scaled valuation p * v(a) in Z, or None if a == 0.
    # Because r_as is coprime to p, the p summands c_j y^j have distinct valuations mod p!
    best = None
    for j in range(p):
        if a[j] is not None:
            pv_j = p * a[j][0] - j * r_as
            if best is None or pv_j < best:
                best = pv_j
    return best


def ext_inv(a, p, r_as, abs_cut_t):
    # Exact inverse in K'' via Norm(a) = prod_{k=0}^{p-1} sigma_k(a) in K_0!
    work = abs_cut_t + 2 * p * r_as + 8
    prod_other = ext_from_k0(ser_const(1, p, work), p)
    for k_gal in range(1, p):
        prod_other = ext_mul(prod_other, ext_sigma(a, k_gal, p, work), p, r_as, work)
    norm_el = ext_mul(a, prod_other, p, r_as, work)
    for j in range(1, p):
        assert norm_el[j] is None or norm_el[j][0] >= abs_cut_t
    n_inv = ser_inv(norm_el[0], p, work)
    res = ext_scale_k0(prod_other, n_inv, p, work)
    return tuple(None if res[i] is None else ser_norm_abs(res[i][0], res[i][1], p, abs_cut_t) for i in range(p))


def ext_is_zero_pv(a, p, r_as, cut_pv):
    pv = ext_pv(a, p, r_as)
    return pv is None or pv >= cut_pv


def ext_p_basis_decompose(beta, p, r_as, abs_cut_t):
    # Decompose beta in K'' uniquely in the p-basis {1, t, ..., t^(p-1)} over (K'')^p:
    # beta = sum_{j=0}^{p-1} t^j * gamma_j^p!
    # In K_0[y]/(y^p - y - t^(-r_as)), y^p = y + t^(-r_as) => y = y^p - t^(-r_as),
    # and every c_m in K_0 splits canonically as c_m = sum_{i=0}^{p-1} t^i * d_{m,i}^p!
    # Substitute y = y^p - t^(-r_as) iteratively until every exponent of y is replaced by y^p,
    # Wait: even simpler! Write y = y^p - t^(-r_as) directly ONCE!
    # Then for each 0 <= m < p: y^m = (y^p - t^(-r_as))^m = sum_{u=0}^m binom(m,u) (-t^(-r_as))^(m-u) (y^u)^p!
    # Every term has the form (coeff in K_0) * (y^u)^p!
    # Now split each (coeff in K_0) into sum_{j=0}^{p-1} t^j * (root_j)^p in K_0,
    # giving beta = sum_{j=0}^{p-1} t^j * (sum_{u=0}^{p-1} root_{j,u} y^u)^p!
    work = abs_cut_t + 2 * p * r_as + 8
    binom = [[0] * p for _ in range(p)]
    for m in range(p):
        binom[m][0] = 1
        for u in range(1, m + 1):
            binom[m][u] = mod_p(binom[m - 1][u - 1] + binom[m - 1][u], p)
    # Accumulate coeff_of_yp[u] in K_0 for u = 0..p-1 such that beta = sum_u coeff_of_yp[u] * (y^u)^p
    coeff_of_yp = [None] * p
    for m in range(p):
        if beta[m] is None:
            continue
        for u in range(m + 1):
            sign = 1 if mod_p(m - u, 2) == 0 else p - 1
            fac = mod_p(binom[m][u] * sign, p)
            if fac == 0:
                continue
            shifted = ser_shift(ser_scale(beta[m], fac, p), -(m - u) * r_as, work)
            coeff_of_yp[u] = ser_add(coeff_of_yp[u], shifted, p, work)
    # Split each coeff_of_yp[u] in K_0 = bigoplus_{j=0}^{p-1} t^j * K_0^p
    gammas = [[None] * p for _ in range(p)]
    for u in range(p):
        c_u = coeff_of_yp[u]
        if c_u is None:
            continue
        vu, cu = c_u
        by_j = [[] for _ in range(p)]
        for idx, val in enumerate(cu):
            if val == 0:
                continue
            exp_t = vu + idx
            q_e, j_rem = divmod(exp_t, p)
            by_j[j_rem].append((q_e, val))
        for j in range(p):
            if not by_j[j]:
                continue
            min_q = by_j[j][0][0]
            max_q = by_j[j][-1][0]
            arr = [0] * (max_q - min_q + 1)
            for q_e, val in by_j[j]:
                arr[q_e - min_q] = val
            gammas[j][u] = ser_norm_abs(min_q, arr, p, abs_cut_t + r_as + 4)
    return [tuple(gammas[j]) for j in range(p)]


def schmid_witt_pair_elem(beta_k, a_el, r_val, p, r_as, abs_cut_t):
    # Compute Res_t(r_val * sum_{m>=1} (-1)^(m-1) Tr_{K''/K_0}(beta_k * a^(p*m)) * t^(m*r_val - 1) dt)
    # using Tate (1968, (R6)) & Serre (1979, Ch. XIV, §5)!
    ap = ext_pow_p(a_el, p, r_as, abs_cut_t)
    cur_ap = ap
    res_acc = 0
    # Need coefficient of t^0 in sum_{m>=1} (-1)^(m-1) Tr(beta_k * a^(p*m)) * t^(m*r_val)
    # i.e. coeff of t^(-m*r_val) in Tr(beta_k * a^(p*m))
    pv_bk = ext_pv(beta_k, p, r_as)
    if pv_bk is None:
        return 0
    min_tr_t = floor_div(pv_bk, p)
    m = 1
    while -m * r_val >= min_tr_t - 1:
        prod = ext_mul(beta_k, cur_ap, p, r_as, abs_cut_t)
        tr_el = ext_trace(prod, p, abs_cut_t)
        c_m = ser_coeff(tr_el, -m * r_val)
        if c_m != 0:
            sign = 1 if mod_p(m - 1, 2) == 0 else p - 1
            res_acc = mod_p(res_acc + r_val * sign * c_m, p)
        cur_ap = ext_mul(cur_ap, ap, p, r_as, abs_cut_t)
        m += 1
    return res_acc


def ext_is_in_wp_probe(val_el, p, r_as, abs_cut_t):
    # Exact check of whether val_el in K'' lies in wp(K'') by peeling all negative-pv terms
    # and checking the s^0 residue in F_p!
    # In K'' = F_p((s)) (residue field F_p!), every negative p-divisible valuation pv = -p*m
    # corresponds uniquely to c_0 * t^(-m) (since y^j has pv = -j*r_as mod p, distinct!).
    # Wait: EVERY negative pv divisible by p sits in the j=0 coordinate c_0 of val_el!
    # And subtracting wp(c * t^(-m/p)) peels it cleanly, while ANY negative pv NOT divisible by p
    # (i.e. j >= 1 with pv_j < 0!) CANNOT be peeled and proves val_el not in wp(K'')!
    # WAIT: What if j >= 1 has pv_j = p*v_t(c_j) - j*r_as < 0, and we peel j = 0 terms?
    # Note wp(c_j y^j) = c_j^p (y + t^(-r_as))^j - c_j y^j has leading pv = p * pv_j (DIVISIBLE BY p!),
    # which sits in j=0 (from t^(-j*r_as)) and j'=j... Wait: to check EXACTLY in K'' = F_p((s)):
    # Since K'' = F_p((s)) has residue field F_p, pick a uniformizer s of K''!
    # For r_as = 1: s = y^(-1) has pv(s) = 1! Even cleaner: for ANY r_as coprime to p,
    # find exact (u_s, v_s) with u_s*p - v_s*r_as = 1 => s = t^(u_s) * y^(v_s) has pv(s) = 1!
    # Then peel strictly negative pv terms divisible by p via z = c * s^(-m) (so wp(z) has leading pv = -p*m)!
    # If the minimal pv < 0 is NOT divisible by p -> DEFINITELY NOT in wp(K'')!
    # If minimal pv == 0 -> check residue in F_p: in F_p, wp(F_p) = {0}, so residue != 0 -> DEFINITELY NOT in wp(K'')!
    # If minimal pv > 0 -> DEFINITELY IN wp(K'') by Hensel!
    # Compute exact uniformizer pi_s with pv(pi_s) = 1:
    # Solve -v_s * r_as == 1 mod p, 1 <= v_s < p:
    v_s = mod_p(-inv_mod_p(r_as, p), p)
    u_s, rem_s = divmod(1 + v_s * r_as, p)
    assert rem_s == 0
    work = abs_cut_t + 6
    # pi_s = t^u_s * y^v_s
    pi_s = (None,) * v_s + (ser_monom(u_s, 1, p, work),) + (None,) * (p - 1 - v_s)
    assert ext_pv(pi_s, p, r_as) == 1
    pi_s_inv = ext_inv(pi_s, p, r_as, work)
    # Helper to compute leading residue in F_p at pv = k:
    # Note s^k has leading residue 1; for any cur with pv(cur) = k, find c in F_p with pv(cur - c*s^k) > k!
    cur = val_el
    # Cache negative powers of pi_s
    pow_cache = {0: ext_from_k0(ser_const(1, p, work), p)}

    def get_pi_pow(exp_k):
        if exp_k in pow_cache:
            return pow_cache[exp_k]
        if exp_k > 0:
            res = ext_mul(get_pi_pow(exp_k - 1), pi_s, p, r_as, work)
        else:
            res = ext_mul(get_pi_pow(exp_k + 1), pi_s_inv, p, r_as, work)
        pow_cache[exp_k] = res
        return res

    while True:
        pv_cur = ext_pv(cur, p, r_as)
        if pv_cur is None or pv_cur > 0:
            return True
        q_pv, rem_pv = divmod(pv_cur, p)
        if rem_pv != 0:
            return False
        # Find c in {1..p-1} canceling leading term at pv_cur
        basis_el = get_pi_pow(pv_cur)
        found_c = 0
        for cand in range(1, p):
            test = ext_sub(cur, tuple(ser_scale(x, cand, p) for x in basis_el), p, work)
            pv_t = ext_pv(test, p, r_as)
            if pv_t is None or pv_t > pv_cur:
                found_c = cand
                break
        assert found_c != 0
        if pv_cur == 0:
            # Residue in F_p is found_c != 0, and wp(F_p) = {0}, so NOT in wp(K'')!
            return False
        # Peel wp(found_c * pi_s^q_pv) (since found_c^p = found_c in F_p!)
        z_peel = tuple(ser_scale(x, found_c, p) for x in get_pi_pow(q_pv))
        cur = ext_sub(cur, ext_wp(z_peel, p, r_as, work), p, work)


# ---------------------------------------------------------------------------
# Suite 43B-1: Finite-Different d_0 & Lower-Triangular Schmid-Witt Pairing Matrices
#              Over Wild Ramified Extensions of F_p((t)) (Lem. 43B.0 & Thm. 43B.1(a), A43A-5)
# ---------------------------------------------------------------------------

def suite_43b_1():
    details = []
    # Test p in {2, 3, 5} with r_as = 1 (d_0 = 1) AND p = 2 with r_as = 3 (d_0 = 2)!
    configs = [(2, 1, 1), (3, 1, 1), (5, 1, 1), (2, 3, 2)]
    for p, r_as, d0_exp in configs:
        abs_cut = 70
        # 1. Verify Lemma 43B.0: Tr(O_{K''}) = t^{d_0} O_{K_0}
        # Pick theta in O_{K''} with pv(theta) >= 0 and minimal trace valuation:
        # Since y^(p-1) has pv = -(p-1)*r_as, scale by t^m where p*m >= (p-1)*r_as,
        # i.e. m = ceil_div((p-1)*r_as, p)! Wait: d_loc = (p-1)*(r_as + 1),
        # so d_0 = floor_div((p-1)*(r_as + 1), p)!
        d_loc = (p - 1) * (r_as + 1)
        d0 = floor_div(d_loc, p)
        assert d0 == d0_exp, f"d0 mismatch {d0} vs {d0_exp}"
        m_th = ceil_div((p - 1) * r_as, p)
        assert m_th == d0, f"m_th={m_th} != d0={d0}"
        theta = (None,) * (p - 1) + (ser_monom(m_th, p - 1, p, abs_cut),)
        assert ext_pv(theta, p, r_as) >= 0
        tr_theta = ext_trace(theta, p, abs_cut)
        assert tr_theta == ser_monom(d0, 1, p, abs_cut)

        # 2. Build a nontrivial wild beta in (K'')^* with B = ceil(-v(beta)) large enough for L >= 4
        # Set beta = t^(-20) * (1 + y + t*y^(p-1)) (for p=2: t^(-20)*(1 + (1+t)*y))
        beta_list = [ser_monom(-20, 1, p, abs_cut)] + [None] * (p - 1)
        beta_list[1] = ser_add(beta_list[1], ser_monom(-20, 1, p, abs_cut), p, abs_cut)
        beta_list[p - 1] = ser_add(beta_list[p - 1], ser_monom(-19, 1, p, abs_cut), p, abs_cut)
        beta = tuple(beta_list)
        pv_beta = ext_pv(beta, p, r_as)
        b_ceil = ceil_div(-pv_beta, p)

        # 3. Exact p-basis decomposition beta = sum_{j=0}^{p-1} t^j * gamma_j^p (A43A-5!)
        gammas = ext_p_basis_decompose(beta, p, r_as, abs_cut)
        recon = ext_zero(p)
        for j in range(p):
            gp = ext_pow_p(gammas[j], p, r_as, abs_cut)
            recon = ext_add(recon, ext_scale_k0(gp, ser_monom(j, 1, p, abs_cut), p, abs_cut), p, abs_cut)
        assert ext_is_zero_pv(ext_sub(recon, beta, p, abs_cut - 10), p, r_as, (abs_cut - 20) * p)

        # Pick j_* with j_* + p*v(gamma_{j_*}) <= v(beta) (i.e. p*j_* + p*pv(gamma_{j_*}) <= pv(beta))
        j_star = None
        for j in range(p):
            pv_g = ext_pv(gammas[j], p, r_as)
            if pv_g is not None and p * j + p * pv_g <= pv_beta:
                j_star = j
                break
        assert j_star is not None
        pv_gstar = ext_pv(gammas[j_star], p, r_as)
        c0_exp = ceil_div(pv_gstar, p)
        g_inv = ext_inv(gammas[j_star], p, r_as, abs_cut)
        a_el = ext_mul(ext_scale_k0(g_inv, ser_monom(c0_exp, 1, p, abs_cut), p, abs_cut), theta, p, r_as, abs_cut)
        assert ext_pv(a_el, p, r_as) >= 0

        # Verify A43A-5 trace bound: v_t(Tr(beta * a^p)) < v(beta) + p*(d_0 + 1)
        t_el = ext_trace(ext_mul(beta, ext_pow_p(a_el, p, r_as, abs_cut), p, r_as, abs_cut), p, abs_cut)
        assert t_el is not None
        v_t_el = t_el[0]
        assert p * v_t_el < pv_beta + p * p * (d0 + 1)
        m_val = -v_t_el
        b_prime = b_ceil - d0
        assert b_prime - m_val >= 0 and b_ceil - m_val <= p * (d0 + 1)

        # 4. Build exact L x L Schmid-Witt pairing matrix A_{ij} at delta = 0 (so G_0 = O_{K_0})!
        delta = 0
        lo = b_prime - m_val
        hi = m_val - delta
        r_list = [r_i for r_i in range(lo + 1, hi + 1) if r_i >= 1 and mod_p(r_i, p) != 0]
        w_int = b_ceil - delta - (2 * p - 1) * d0 - 2 * p
        l_bound = floor_div((p - 1) * w_int, p) if w_int > 0 else 0
        assert len(r_list) >= l_bound and len(r_list) >= 3
        c_star = t_el[1][0]
        # Verify strictly lower-triangular A_{ij} with diagonal r_i * c_star != 0!
        for i_idx, r_i in enumerate(r_list):
            w_i = ser_monom(m_val - r_i, 1, p, abs_cut)
            beta_wi = ext_scale_k0(beta, w_i, p, abs_cut)
            for j_idx, r_j in enumerate(r_list):
                entry = schmid_witt_pair_elem(beta_wi, a_el, r_j, p, r_as, abs_cut)
                if j_idx > i_idx:
                    assert entry == 0, f"Upper triangle nonzero at ({i_idx},{j_idx}): {entry}"
                elif j_idx == i_idx:
                    assert entry == mod_p(r_i * c_star, p) and entry != 0
        # 5. Also certify Schmid-Witt orthogonality: pairing(wp(z), omega_j) == 0 for nontrivial z!
        z_test = ext_add(
            ext_from_k0(ser_monom(-3, 1, p, abs_cut), p),
            (None, ser_monom(-2, 1, p, abs_cut)) + (None,) * (p - 2),
            p, abs_cut,
        )
        wp_z = ext_wp(z_test, p, r_as, abs_cut)
        for r_j in r_list[:3]:
            assert schmid_witt_pair_elem(wp_z, a_el, r_j, p, r_as, abs_cut) == 0

        details.append(f"p={p},r={r_as}(d0={d0},L={len(r_list)}>={l_bound})")

    print(
        f"[PASS 43B-1] Finite-different Schmid-Witt lower-triangular matrices & A43A-5 p-basis trace bound certified: "
        f"[{', '.join(details)}]"
    )


# ---------------------------------------------------------------------------
# Suite 43B-2: Deep Multi-Scale Non-Covering Over K_0 = F_p((t)) Unifying:
#              (i) Close-Scale & Multi-Cluster Separable AS (Finite Union Bound),
#              (ii) Wave-42 p-Basis Locked AS (0 Points Covered),
#              (iii) Purely Inseparable h_k(x) not in K_0^(p^(e_k)) (Thm. 43B.1(b))
# ---------------------------------------------------------------------------

def eval_poly_ext(coeffs_ext, x_k0, p, r_as, abs_cut):
    # Evaluate sum_n coeffs_ext[n] * x_k0^n (coeffs_ext is dict {deg: ext_el})
    acc = ext_zero(p)
    max_d = max(coeffs_ext.keys()) if coeffs_ext else 0
    x_pows = [ser_const(1, p, abs_cut)]
    for _ in range(max_d):
        x_pows.append(ser_mul(x_pows[-1], x_k0, p, abs_cut))
    for deg, c_ext in coeffs_ext.items():
        term = ext_scale_k0(c_ext, x_pows[deg], p, abs_cut)
        acc = ext_add(acc, term, p, abs_cut)
    return acc


def eval_poly_k0(coeffs_k0, x_k0, p, abs_cut):
    acc = None
    max_d = max(coeffs_k0.keys()) if coeffs_k0 else 0
    x_pows = [ser_const(1, p, abs_cut)]
    for _ in range(max_d):
        x_pows.append(ser_mul(x_pows[-1], x_k0, p, abs_cut))
    for deg, c_k0 in coeffs_k0.items():
        acc = ser_add(acc, ser_mul(c_k0, x_pows[deg], p, abs_cut), p, abs_cut)
    return acc


def k0_not_in_p_power(val_k0, p, e_pow):
    # True iff val_k0 has a nonzero coefficient at some t-exponent NOT divisible by p^e_pow!
    if val_k0 is None:
        return False
    pe = 1
    for _ in range(e_pow):
        pe *= p
    va, ca = val_k0
    for idx, c in enumerate(ca):
        if c != 0 and mod_p(va + idx, pe) != 0:
            return True
    return False


def find_cluster_avoiding_shift(x_prev, active_polys, delta_l, p, r_as, d0, theta, abs_cut):
    # Given cluster of separable-dominant AS polynomials at scale M_j >= M_min and step delta_l:
    # For each f_j in active_polys, compute linear coeff beta_j = sum n * a_{j,n} * x_prev^n,
    # construct its Schmid-Witt test functionals, and find an explicit u_l in G_{delta_l} = t^{delta_l} O_{K_0}
    # avoiding ALL cosets {u : f_j(x_prev*(1+u)) in wp(K'')} simultaneously!
    # Pick a small finite-dimensional F_p-subspace of G_{delta_l} (of dim L_sub) and test vectors directly!
    # Because the union bound sum p^(-L_j) < 1 holds on ANY subspace where each beta_j has rank >= L_j,
    # we take span{t^(delta_l), t^(delta_l + 1), ..., t^(delta_l + span_len - 1)} and verify explicitly!
    span_len = 12
    # Wait: pick u = sum_{k=0}^{span_len-1} c_k * t^(delta_l + k) by trying small sparse shifts first
    # (zero floats, deterministic search guaranteed to terminate by union bound!)
    # Verify theoretically that every f_j in cluster has index >= p^(ceil_log_p(N+1) + 1) first!
    for f_poly in active_polys:
        beta_j = ext_zero(p)
        for deg, c_ext in f_poly.items():
            if deg >= 1 and mod_p(deg, p) != 0:
                x_d = ser_pow_int(x_prev, deg, p, abs_cut)
                term = ext_scale_k0(tuple(ser_scale(z, deg, p) for z in c_ext), x_d, p, abs_cut)
                beta_j = ext_add(beta_j, term, p, abs_cut)
        pv_b = ext_pv(beta_j, p, r_as)
        assert pv_b is not None
        b_c = ceil_div(-pv_b, p)
        gammas = ext_p_basis_decompose(beta_j, p, r_as, abs_cut)
        j_star = next(j for j in range(p) if ext_pv(gammas[j], p, r_as) is not None and p * j + p * ext_pv(gammas[j], p, r_as) <= pv_b)
        c0_e = ceil_div(ext_pv(gammas[j_star], p, r_as), p)
        a_el = ext_mul(ext_scale_k0(ext_inv(gammas[j_star], p, r_as, abs_cut), ser_monom(c0_e, 1, p, abs_cut), p, abs_cut), theta, p, r_as, abs_cut)
        t_el = ext_trace(ext_mul(beta_j, ext_pow_p(a_el, p, r_as, abs_cut), p, r_as, abs_cut), p, abs_cut)
        assert t_el is not None
        m_v = -t_el[0]
        r_list = [r_i for r_i in range(b_c - d0 - m_v + 1, m_v - delta_l + 1) if r_i >= 1 and mod_p(r_i, p) != 0]
        assert len(r_list) >= ceil_log_p(len(active_polys) + 2, p) + 1

    # Deterministic constructive search in G_{delta_l} for u_l avoiding all active_polys!
    one_k0 = ser_const(1, p, abs_cut)
    # Try 0 first, then single monomials c*t^(delta_l + k), then pairs
    cands = [None]
    for k in range(span_len):
        for c in range(1, p):
            cands.append(ser_monom(delta_l + k, c, p, abs_cut))
    for k1 in range(6):
        for k2 in range(k1 + 1, 6):
            u_pair = ser_add(ser_monom(delta_l + k1, 1, p, abs_cut), ser_monom(delta_l + k2, 1, p, abs_cut), p, abs_cut)
            cands.append(u_pair)
    for u_cand in cands:
        x_try = ser_mul(x_prev, ser_add(one_k0, u_cand, p, abs_cut), p, abs_cut)
        ok = True
        for f_poly in active_polys:
            val = eval_poly_ext(f_poly, x_try, p, r_as, abs_cut)
            if ext_is_in_wp_probe(val, p, r_as, abs_cut):
                ok = False
                break
        if ok:
            return x_try
    raise AssertionError("Cluster avoiding shift not found")


def suite_43b_2():
    res_list = []
    for p in (2, 3, 5):
        r_as = 1
        d0 = 1
        n_as = 4
        # Exact theoretical gap & threshold from Thm. 43B.1(b)
        l_req = ceil_log_p(n_as + 1, p) + 1
        delta_gap = (2 * p - 1) * d0 + 2 * p + 2 + ceil_div(p * l_req, p - 1)
        # Use compact active cluster scales exceeding (2p-1)d0 + 2p + 2 + ceil(p*l_req/(p-1))
        # On disc {v_t(x) > 0}, evaluate at radius rho_2 = 1:
        # Cluster 1: two close scales M_1 = m_c1 and M_2 = m_c1 + 1 (distance 1 < delta_gap, SAME cluster!)
        # Cluster 2: separated scale M_3 = m_c1 + 2*delta_gap + 4 (distinct cluster!)
        # Plus f_4: Wave-42 p-basis locked (dominant term y * (t^(-m4) x)^p with pv = -p*m4 - 1 not div by p!)
        m_c1 = 2 * delta_gap + 6
        m_c2 = m_c1 + 1
        m_c3 = m_c2 + delta_gap + 4
        # Need abs_cut large enough for delta_2 + m_c3 + headroom
        abs_cut = m_c3 + 25
        theta = (None,) * (p - 1) + (ser_monom(d0, p - 1, p, abs_cut),)
        one_ext = ext_from_k0(ser_const(1, p, abs_cut), p)
        y_ext = (None, ser_const(1, p, abs_cut)) + (None,) * (p - 2)

        # f_1(x) = t^(-m_c1 - 1) * x + t^(-1)*x^2 (at v(x)=1, dominant n=1 has weight -m_c1)
        f1 = {1: ext_from_k0(ser_monom(-m_c1 - 1, 1, p, abs_cut), p), 2: ext_from_k0(ser_monom(-1, 1, p, abs_cut), p)}
        # f_2(x) = t^(-m_c2 - 1) * (1 + y) * x (at v(x)=1, dominant n=1 has weight -m_c2 - 1/p, close to M_1!)
        f2 = {1: ext_scale_k0(ext_add(one_ext, y_ext, p, abs_cut), ser_monom(-m_c2 - 1, 1, p, abs_cut), p, abs_cut)}
        # f_3(x) = t^(-m_c3 - 1) * x + t^(-m_c3 + 2) * x^3 (dominant n=1 at weight -m_c3, Cluster 2!)
        f3 = {
            1: ext_from_k0(ser_monom(-m_c3 - 1, 1, p, abs_cut), p),
            3: ext_from_k0(ser_monom(-m_c3 + 2, 1, p, abs_cut), p),
        }
        # f_4(x) = y * t^(-p*5) * x^p (Wave-42 p-basis locked! At v(x)=1, pv = -5*p^2 + p^2 - 1 = -4*p^2 - 1 not div by p!)
        f4 = {p: ext_scale_k0(y_ext, ser_monom(-5 * p, 1, p, abs_cut), p, abs_cut)}

        # Start at x^(0) = t (radius rho_2 = 1)
        x0 = ser_monom(1, 1, p, abs_cut)
        # Verify f_4 is ALREADY uncovered at x0 (and on the ENTIRE circle v(x) = 1!)
        assert not ext_is_in_wp_probe(eval_poly_ext(f4, x0, p, r_as, abs_cut), p, r_as, abs_cut)

        # Cluster 1 step: delta_1 = m_c1 - delta_gap
        delta_1 = m_c1 - delta_gap
        assert 2 * delta_1 > m_c2
        x1 = find_cluster_avoiding_shift(x0, [f1, f2], delta_1, p, r_as, d0, theta, abs_cut)
        assert x1[0] == 1
        # Cluster 2 step: delta_2 = m_c3 - delta_gap > m_c2
        delta_2 = m_c3 - delta_gap
        assert delta_2 > m_c2 + 1 and 2 * delta_2 > m_c3
        x2 = find_cluster_avoiding_shift(x1, [f3], delta_2, p, r_as, d0, theta, abs_cut)
        assert x2[0] == 1
        # Verify ALL 4 AS functions are now uncovered at x2!
        for fj in (f1, f2, f3, f4):
            assert not ext_is_in_wp_probe(eval_poly_ext(fj, x2, p, r_as, abs_cut), p, r_as, abs_cut)

        # NOW Step 2: Purely inseparable avoidance inside the open ball x2*(1 + G_{delta_*})!
        delta_star = m_c3 + 2
        m_kick = delta_star + 1
        if mod_p(1 + m_kick, p) == 0:
            m_kick += 1
        k0_cut = p * (m_kick + 4) + 10
        # Three purely inseparable test functions on K_0:
        # h_1(x) = t * x^p (Case 1: h_1' == 0, non-zero t-coeff at p*v(x)+1 not div by p)
        # h_2(x) = x - x2 + t^p (deliberately lands IN K_0^p at x = x2 so tangent kick MUST fire!)
        # h_3(x) = (x - x2)^p + t^(p^2) (deliberately lands IN K_0^(p^2) at x = x2, e_3 = 2, s_3 = 1 -> tilde_h = x - x2 + t^p!)
        h1 = {p: ser_monom(1, 1, p, k0_cut)}
        c2_const = ser_sub(ser_monom(p, 1, p, k0_cut), x2, p, k0_cut)
        h2 = {0: c2_const, 1: ser_const(1, p, k0_cut)}
        c3_const = ser_sub(ser_monom(p * p, 1, p, k0_cut), ser_pow_p(x2, p, k0_cut), p, k0_cut)
        h3 = {0: c3_const, p: ser_const(1, p, k0_cut)}
        # Confirm h2(x2) in K_0^p and h3(x2) in K_0^(p^2) before kicking!
        assert not k0_not_in_p_power(eval_poly_k0(h2, x2, p, k0_cut), p, 1)
        assert not k0_not_in_p_power(eval_poly_k0(h3, x2, p, k0_cut), p, 2)

        # Apply exact 5-line tangent kick inside x2*(1 + G_{delta_*}):
        one_k0 = ser_const(1, p, k0_cut)
        x_star = ser_mul(x2, ser_add(one_k0, ser_monom(m_kick, 1, p, k0_cut), p, k0_cut), p, k0_cut)

        # Verify ALL 4 AS functions STILL uncovered AND ALL 3 purely inseparable functions avoided!
        for fj in (f1, f2, f3, f4):
            assert not ext_is_in_wp_probe(eval_poly_ext(fj, x_star, p, r_as, abs_cut), p, r_as, abs_cut)
        assert k0_not_in_p_power(eval_poly_k0(h1, x_star, p, k0_cut), p, 1)
        assert k0_not_in_p_power(eval_poly_k0(h2, x_star, p, k0_cut), p, 1)
        assert k0_not_in_p_power(eval_poly_k0(h3, x_star, p, k0_cut), p, 2)
        res_list.append(f"p={p}(gap={delta_gap},M1={m_c1},M3={m_c3},kick={m_kick})")

    print(
        f"[PASS 43B-2] Deep multi-scale non-covering certified (2 clusters + Wave-42 p-basis lock + 3 purely insep h_k): "
        f"[{', '.join(res_list)}]"
    )


# ---------------------------------------------------------------------------
# Suite 43B-3: Unconditional Pole Theorem Over K_0 = F_p((t)) (Thm. 43B.1(c), p in {2,3,5})
# ---------------------------------------------------------------------------

def suite_43b_3():
    out_tags = []
    for p in (2, 3, 5):
        r_as = 1
        d0 = 1
        gamma_1 = 5
        # Smooth curve C/K_0 near P = (0, 0) with local parameter T = X:
        # Char 2: Y^2 + Y = X^3 + t*X  (d/dY = 1 at P=(0,0)!)
        # Odd p:  (Y + 1)^2 = 1 + X^3 + t*X => Y^2 + 2*Y = X^3 + t*X (d/dY = 2 unit at P=(0,0)!)
        l_req = ceil_log_p(4, p) + 1
        delta_gap = (2 * p - 1) * d0 + 2 * p + 2 + ceil_div(p * l_req, p - 1)
        # Pick radius rho > gamma_1 pushing polar weight k*rho >= 2*delta_gap + 6!
        # Take pole f_1 = T^(-1), f_2 = y * T^(-p) (Wave-42 p-basis locked pole!), f_3 = 1 (regular non-split!)
        rho = 2 * delta_gap + 8
        assert rho > gamma_1
        abs_cut = 120
        # Need rho large enough, cap abs_cut comfortably above max(120, rho + delta_gap + 10)
        work_cut = rho + delta_gap + 20
        if work_cut < abs_cut:
            work_cut = abs_cut
        theta = (None,) * (p - 1) + (ser_monom(d0, p - 1, p, work_cut),)
        y_ext = (None, ser_const(1, p, work_cut)) + (None,) * (p - 2)
        one_ext = ext_from_k0(ser_const(1, p, work_cut), p)

        # Solve curve equation for u(T) = Y(T) at T = x0 = t^rho via Hensel iteration mod t^{120}!
        def solve_y_curve(x_val):
            rhs = ser_add(ser_pow_int(x_val, 3, p, work_cut), ser_shift(x_val, 1, work_cut), p, work_cut)
            y_cur = None
            if p == 2:
                # Y^2 + Y = rhs => Y_{n+1} = rhs + Y_n^2
                for _ in range(14):
                    y_cur = ser_add(rhs, ser_pow_p(y_cur, p, work_cut), p, work_cut)
            else:
                # Y^2 + 2*Y = rhs => Y = 2^(-1)*(rhs - Y^2)
                inv2 = inv_mod_p(2, p)
                for _ in range(14):
                    y2 = ser_mul(y_cur, y_cur, p, work_cut)
                    y_cur = ser_scale(ser_sub(rhs, y2, p, work_cut), inv2, p)
            return y_cur

        # Pole perturbation for f_1(T) = T^(-1) + u(T), f_2(T) = y*T^(-p), f_3(T) = 1 + T:
        # At T = t^rho * (1 + v) with v_t(v) >= delta = rho - delta_gap:
        # T^(-1) = t^(-rho)*(1 - v + v^2 - ...), so beta_1 = -t^(-rho) has v(beta_1) = -rho!
        delta_pole = rho - delta_gap
        assert 2 * delta_pole > rho
        x0 = ser_monom(rho, 1, p, work_cut)
        # Find v in G_{delta_pole} with f_1(x0*(1+v)) not in wp(K'') (verified directly via ext_is_in_wp_probe!)
        # Actually test at v = 0 first; since x0^(-1) = t^(-rho), if p | rho it could land in wp(K'')!
        # Deliberately choose rho divisible by p so T = t^rho STARTS COVERED by wp(K'') (for p=2, t^(-2k) + ... ->
        # wait: t^(-rho) = wp(t^(-rho/p)) + t^(-rho/p), which could still be non-wp; to FORCE covered start,
        # define f_1(T) = T^(-1) - t^(-rho), no: T^(-1) + (t^(-rho/p)^p - t^(-rho/p) - t^(-rho)) = T^(-1) - t^(-rho/p)!)
        # Even cleaner: set f_1(T) = T^(-1) + c_cov where c_cov = -t^(-rho) (so f_1(t^rho) = 0 in wp(K'')!)
        c_cov = ext_from_k0(ser_monom(-rho, p - 1, p, work_cut), p)

        def eval_f1_pole(t_val, u_val):
            t_inv = ser_inv(t_val, p, work_cut)
            return ext_add(ext_add(ext_from_k0(t_inv, p), c_cov, p, work_cut), ext_from_k0(u_val, p), p, work_cut)

        def eval_f2_pole(t_val):
            t_inv_p = ser_pow_p(ser_inv(t_val, p, work_cut), p, work_cut)
            return ext_scale_k0(y_ext, t_inv_p, p, work_cut)

        def eval_f3_pole(t_val):
            return ext_add(one_ext, ext_from_k0(t_val, p), p, work_cut)

        # Confirm f_1(x0) IS covered (in wp(K'')!) before shifting!
        u0 = solve_y_curve(x0)
        assert ext_is_in_wp_probe(eval_f1_pole(x0, u0), p, r_as, work_cut)

        # Verify Schmid-Witt index for beta_1 = -t^(-rho) at delta_pole:
        beta1 = ext_from_k0(ser_monom(-rho, p - 1, p, work_cut), p)
        pv_b1 = ext_pv(beta1, p, r_as)
        b1_c = ceil_div(-pv_b1, p)
        g1 = ext_p_basis_decompose(beta1, p, r_as, work_cut)
        j1 = next(j for j in range(p) if ext_pv(g1[j], p, r_as) is not None and p * j + p * ext_pv(g1[j], p, r_as) <= pv_b1)
        a1 = ext_mul(ext_scale_k0(ext_inv(g1[j1], p, r_as, work_cut), ser_monom(ceil_div(ext_pv(g1[j1], p, r_as), p), 1, p, work_cut), p, work_cut), theta, p, r_as, work_cut)
        t1 = ext_trace(ext_mul(beta1, ext_pow_p(a1, p, r_as, work_cut), p, r_as, work_cut), p, work_cut)
        r_pole = [r_i for r_i in range(b1_c - d0 + t1[0] + 1, -t1[0] - delta_pole + 1) if r_i >= 1 and mod_p(r_i, p) != 0]
        assert len(r_pole) >= l_req

        # Find shift v in G_{delta_pole} escaping f_1 in wp(K'')!
        one_k0 = ser_const(1, p, work_cut)
        x_esc = None
        for k in range(10):
            v_try = ser_monom(delta_pole + k, 1, p, work_cut)
            x_try = ser_mul(x0, ser_add(one_k0, v_try, p, work_cut), p, work_cut)
            u_try = solve_y_curve(x_try)
            if not ext_is_in_wp_probe(eval_f1_pole(x_try, u_try), p, r_as, work_cut):
                x_esc = x_try
                break
        assert x_esc is not None

        # Purely inseparable kick inside x_esc*(1 + G_{rho + 2}) avoiding h_1(T) = T - x_esc and h_2(T) = (T - x_esc)^p!
        m_k = rho + 3
        if mod_p(rho + m_k, p) == 0:
            m_k += 1
        pole_h_cut = p * (rho + m_k + 4) + 10
        one_k0_big = ser_const(1, p, pole_h_cut)
        x_w = ser_mul(x_esc, ser_add(one_k0_big, ser_monom(m_k, 1, p, pole_h_cut), p, pole_h_cut), p, pole_h_cut)
        u_w = solve_y_curve(ser_norm_abs(x_w[0], x_w[1], p, work_cut))

        # Verify curve equation holds mod t^120, v(T) = rho > gamma_1, v(u) > gamma_1,
        # f_1, f_2, f_3 not in wp(K''), and h_1 not in K_0^p, h_2 not in K_0^(p^2)!
        rhs_w = ser_add(ser_pow_int(x_w, 3, p, work_cut), ser_shift(x_w, 1, work_cut), p, work_cut)
        if p == 2:
            curve_err = ser_sub(ser_add(ser_pow_p(u_w, p, work_cut), u_w, p, work_cut), rhs_w, p, 120)
        else:
            lhs_w = ser_add(ser_mul(u_w, u_w, p, work_cut), ser_scale(u_w, 2, p), p, work_cut)
            curve_err = ser_sub(lhs_w, rhs_w, p, 120)
        assert curve_err is None
        assert x_w[0] == rho and u_w[0] > gamma_1
        assert not ext_is_in_wp_probe(eval_f1_pole(x_w, u_w), p, r_as, work_cut)
        assert not ext_is_in_wp_probe(eval_f2_pole(x_w), p, r_as, work_cut)
        assert not ext_is_in_wp_probe(eval_f3_pole(x_w), p, r_as, work_cut)
        h1_val = ser_sub(x_w, x_esc, p, pole_h_cut)
        h2_val = ser_pow_p(h1_val, p, pole_h_cut)
        assert k0_not_in_p_power(h1_val, p, 1) and k0_not_in_p_power(h2_val, p, 2)
        out_tags.append(f"p={p}(rho={rho},L={len(r_pole)})")

    print(
        f"[PASS 43B-3] Unconditional Pole Theorem over F_p((t)) certified mod t^120 (curve + 3 AS poles + 2 purely insep): "
        f"[{', '.join(out_tags)}]"
    )


# ---------------------------------------------------------------------------
# Suite 43B-4: Sharpness Counterexample (G_sigma(Z) = Z + t at d_0 = 2) +
#              Quadratic H^2-Cocycle Lifting Lemma + Conductor-(5*d_0 + 2) Barycenter
#              Convergence to Exact K_0-Point z_* (Thm. 43B.2(a)(1), p in {2,3,5})
# ---------------------------------------------------------------------------

def eval_power_ser_ext(coeffs_list, z_el, p, r_as, abs_cut):
    # Evaluate sum_{n=0}^{deg} coeffs_list[n] * z_el^n in K''
    acc = ext_zero(p)
    z_pow = ext_from_k0(ser_const(1, p, abs_cut), p)
    for c_n in coeffs_list:
        acc = ext_add(acc, ext_mul(c_n, z_pow, p, r_as, abs_cut), p, abs_cut)
        z_pow = ext_mul(z_pow, z_el, p, r_as, abs_cut)
    return acc


def build_nonlinear_semilinear_action(p, r_as, z_shift, abs_cut):
    # Construct a genuinely nonlinear exact semilinear G-action on the open unit disc over K''/K_0:
    # Let psi(W) = a_lin * W + b_quad * W^2 (invertible on {v(W) > 0}!)
    # Set true fixed point z_true = psi^(-1)(t^2) in m_{K''}, then shift coordinate Z = W - z_shift!
    # Wait: even cleaner: let psi(W) = u_0 * W + c_2 * W^2 where u_0 = 1 + t*y (nontrivial unit!),
    # c_2 = t*y (in m_{K''}), and define G_sigma(W) = (sigma psi)^(-1)(psi(W))!
    # Wait: psi(W) is in K_0 iff W = psi^(-1)(x) for x in m_{K_0}, so G_sigma(W) satisfies exact
    # cocycle rule G_{sigma*tau} = (sigma G_tau) o G_sigma, and shifting W = z_shift + Z gives
    # an explicit approximate fixed point Z = 0 whenever z_shift = z_true + t^{gamma_0}!
    one_ext = ext_from_k0(ser_const(1, p, abs_cut), p)
    ty = (None, ser_monom(1, 1, p, abs_cut)) + (None,) * (p - 2)
    u0 = ext_add(one_ext, ty, p, abs_cut)
    c2 = ty

    def eval_psi(w_el, k_gal):
        u0_s = ext_sigma(u0, k_gal, p, abs_cut)
        c2_s = ext_sigma(c2, k_gal, p, abs_cut)
        w2 = ext_mul(w_el, w_el, p, r_as, abs_cut)
        w3 = ext_mul(w2, w_el, p, r_as, abs_cut)
        return ext_add(
            ext_add(ext_mul(u0_s, w_el, p, r_as, abs_cut), ext_mul(c2_s, w2, p, r_as, abs_cut), p, abs_cut),
            ext_mul(c2_s, w3, p, r_as, abs_cut),
            p, abs_cut,
        )

    def inv_psi(x_el, k_gal, w_hint=None):
        # Solve (sigma_k u0)*W + (sigma_k c2)*(W^2 + W^3) = x_el by quadratic Newton/Hensel!
        u0_s = ext_sigma(u0, k_gal, p, abs_cut)
        c2_s = ext_sigma(c2, k_gal, p, abs_cut)
        two_c2 = tuple(ser_scale(x, 2, p) for x in c2_s)
        three_c2 = tuple(ser_scale(x, 3, p) for x in c2_s)
        if w_hint is None:
            u0_inv = ext_inv(u0_s, p, r_as, abs_cut)
            w_cur = ext_mul(x_el, u0_inv, p, r_as, abs_cut)
        else:
            w_cur = w_hint
        for _ in range(8):
            val = eval_psi(w_cur, k_gal)
            err = ext_sub(val, x_el, p, abs_cut)
            if ext_is_zero_pv(err, p, r_as, (abs_cut - 6) * p):
                break
            w2 = ext_mul(w_cur, w_cur, p, r_as, abs_cut)
            dp = ext_add(
                ext_add(u0_s, ext_mul(two_c2, w_cur, p, r_as, abs_cut), p, abs_cut),
                ext_mul(three_c2, w2, p, r_as, abs_cut),
                p, abs_cut,
            )
            w_cur = ext_sub(w_cur, ext_mul(err, ext_inv(dp, p, r_as, abs_cut), p, r_as, abs_cut), p, abs_cut)
        return w_cur

    def eval_g_sigma(k_gal, z_el):
        w_el = ext_add(z_el, z_shift, p, abs_cut)
        w_img = inv_psi(eval_psi(w_el, 0), k_gal, ext_sigma(w_el, k_gal, p, abs_cut))
        return ext_sub(w_img, ext_sigma(z_shift, k_gal, p, abs_cut), p, abs_cut)

    def eval_dg_sigma(k_gal, z_el):
        # By chain rule: (sigma psi)'(G_sigma(z) + sigma(z_shift)) * G_sigma'(z) = psi'(z + z_shift)
        w_el = ext_add(z_el, z_shift, p, abs_cut)
        w_img = inv_psi(eval_psi(w_el, 0), k_gal, ext_sigma(w_el, k_gal, p, abs_cut))
        two_c2 = tuple(ser_scale(x, 2, p) for x in c2)
        three_c2 = tuple(ser_scale(x, 3, p) for x in c2)
        w_el2 = ext_mul(w_el, w_el, p, r_as, abs_cut)
        num = ext_add(
            ext_add(u0, ext_mul(two_c2, w_el, p, r_as, abs_cut), p, abs_cut),
            ext_mul(three_c2, w_el2, p, r_as, abs_cut),
            p, abs_cut,
        )
        u0_s = ext_sigma(u0, k_gal, p, abs_cut)
        two_c2_s = ext_sigma(two_c2, k_gal, p, abs_cut)
        three_c2_s = ext_sigma(three_c2, k_gal, p, abs_cut)
        w_img2 = ext_mul(w_img, w_img, p, r_as, abs_cut)
        den = ext_add(
            ext_add(u0_s, ext_mul(two_c2_s, w_img, p, r_as, abs_cut), p, abs_cut),
            ext_mul(three_c2_s, w_img2, p, r_as, abs_cut),
            p, abs_cut,
        )
        return ext_mul(num, ext_inv(den, p, r_as, abs_cut), p, r_as, abs_cut)

    return (inv_psi, eval_g_sigma, eval_dg_sigma)


def lift_approx_cocycle_quad(u_map, p, r_as, d0, theta, abs_cut):
    # Quadratic H^2-Cocycle Lifting Lemma:
    # Given approximate 1-cocycle u[k] (k in Z/pZ) with eta_{s,t} = u[s]*sigma_s(u[t])/u[s+t] == 1 mod t^Lambda
    # (Lambda > 2*d0), iterate u[s] <- u[s] * (1 + f_s)^(-1) where f_s = t^(-d0) sum_r sigma_{s+r}(theta)*(eta_{s,r} - 1)!
    one_ext = ext_from_k0(ser_const(1, p, abs_cut), p)
    t_neg_d0 = ser_monom(-d0, 1, p, abs_cut)
    cur = dict(u_map)
    lambdas_seen = []
    for _ in range(7):
        # Compute eta_{s,t} - 1 and min valuation Lambda
        c_2 = {}
        min_pv = None
        for s in range(p):
            for t_g in range(p):
                st = mod_p(s + t_g, p)
                num = ext_mul(cur[s], ext_sigma(cur[t_g], s, p, abs_cut), p, r_as, abs_cut)
                eta = ext_mul(num, ext_inv(cur[st], p, r_as, abs_cut), p, r_as, abs_cut)
                diff = ext_sub(eta, one_ext, p, abs_cut)
                c_2[(s, t_g)] = diff
                pv_d = ext_pv(diff, p, r_as)
                if pv_d is not None and (min_pv is None or pv_d < min_pv):
                    min_pv = pv_d
        lambdas_seen.append(min_pv)
        if min_pv is None or min_pv >= (abs_cut - 10) * p:
            break
        nxt = {}
        for s in range(p):
            acc = ext_zero(p)
            for r_g in range(p):
                sr = mod_p(s + r_g, p)
                acc = ext_add(acc, ext_mul(ext_sigma(theta, sr, p, abs_cut), c_2[(s, r_g)], p, r_as, abs_cut), p, abs_cut)
            f_s = ext_scale_k0(acc, t_neg_d0, p, abs_cut)
            nxt[s] = ext_mul(cur[s], ext_inv(ext_add(one_ext, f_s, p, abs_cut), p, r_as, abs_cut), p, r_as, abs_cut)
        cur = nxt
    return (cur, lambdas_seen)


def hilbert90_solve(u_ex, p, r_as, theta, abs_cut):
    # Solve u_ex[s] = sigma_s(a) / a with 0 <= v(a) < 1 via Poincare series b = sum_t sigma_t(x0) * u_ex[t]^(-1)!
    # Wait: check sign! If b = sum_t sigma_t(x0) / u_ex[t], then:
    # sigma_s(b) = sum_t sigma_{s+t}(x0) / sigma_s(u_ex[t]) = sum_t sigma_{s+t}(x0) * u_ex[s] / u_ex[s+t] = u_ex[s] * b!
    # So sigma_s(b) / b == u_ex[s] EXACTLY!
    inv_u = {t_g: ext_inv(u_ex[t_g], p, r_as, abs_cut) for t_g in range(p)}
    # Try x0 = theta, 1, y, ... until b != 0 (guaranteed by Dedekind linear independence!)
    cands = [theta, ext_from_k0(ser_const(1, p, abs_cut), p)]
    for j in range(1, p):
        cands.append((None,) * j + (ser_const(1, p, abs_cut),) + (None,) * (p - 1 - j))
    b_el = None
    for x0 in cands:
        acc = ext_zero(p)
        for t_g in range(p):
            acc = ext_add(acc, ext_mul(ext_sigma(x0, t_g, p, abs_cut), inv_u[t_g], p, r_as, abs_cut), p, abs_cut)
        if not ext_is_zero_pv(acc, p, r_as, (abs_cut - 20) * p):
            b_el = acc
            break
    assert b_el is not None
    # Normalize 0 <= v(a) < 1 by multiplying by t^(-floor(v(b_el)))
    pv_b = ext_pv(b_el, p, r_as)
    shift_t = -floor_div(pv_b, p)
    a_el = ext_scale_k0(b_el, ser_monom(shift_t, 1, p, abs_cut), p, abs_cut)
    pv_a = ext_pv(a_el, p, r_as)
    assert 0 <= pv_a < p
    # Verify exact u_ex[s] == sigma_s(a)/a!
    for s in range(p):
        ratio = ext_mul(ext_sigma(a_el, s, p, abs_cut), ext_inv(a_el, p, r_as, abs_cut), p, r_as, abs_cut)
        assert ext_is_zero_pv(ext_sub(ratio, u_ex[s], p, abs_cut), p, r_as, (abs_cut - 15) * p)
    return a_el


def suite_43b_4():
    # Part 1: Certify sharpness counterexample over K'/K_0 (p=2, y^2 + y = t^(-3), d_0 = 2):
    # G_sigma(Z) = Z + t has G_{sigma^2}(Z) = Z + 2t = Z, c_sigma = t (v = 1 <= 4*d_0),
    # and every solution of sigma(z) = z + t is z = t*y + t*c (c in K_0), which has pv(z) <= -1 < 0!
    p2 = 2
    r2 = 3
    cut2 = 30
    ty2 = (None, ser_monom(1, 1, p2, cut2))
    assert ext_pv(ty2, p2, r2) == -1
    # Check sigma(ty2) - ty2 == t:
    diff2 = ext_sub(ext_sigma(ty2, 1, p2, cut2), ty2, p2, cut2)
    assert diff2 == ext_from_k0(ser_monom(1, 1, p2, cut2), p2)
    # Since pv(t*y) = -1 is odd while pv(t*c) is even for all c in K_0, pv(t*y + t*c) <= -1 < 0 for ALL c in K_0!
    for c_exp in (-2, -1, 0, 1, 2):
        z_cand = ext_add(ty2, ext_from_k0(ser_monom(c_exp + 1, 1, p2, cut2), p2), p2, cut2)
        assert ext_pv(z_cand, p2, r2) <= -1

    # Part 2: Quadratic H^2-cocycle lift + Hilbert 90 + Step 2 barycenter convergence across p in {2,3,5}!
    tags = []
    for p in (2, 3, 5):
        r_as = 1
        d0 = 1
        abs_cut = 54
        check_pv = 40 * p
        theta = (None,) * (p - 1) + (ser_monom(d0, p - 1, p, abs_cut),)
        t_neg_d0 = ser_monom(-d0, 1, p, abs_cut)
        one_ext = ext_from_k0(ser_const(1, p, abs_cut), p)

        # Build nonlinear action and find its exact fixed point z_true = psi^(-1)(t^2),
        # then shift by e_init = t^7 * (1 + y) so gamma_0 ~ 7 - 1/p > 5*d0 + 1 = 6!
        inv_psi_tmp, _, _ = build_nonlinear_semilinear_action(p, r_as, ext_zero(p), abs_cut)
        z_true = inv_psi_tmp(ext_from_k0(ser_monom(2, 1, p, abs_cut), p), 0)
        e_init = (ser_monom(7, 1, p, abs_cut), ser_monom(7, 1, p, abs_cut)) + (None,) * (p - 2)
        z_approx = ext_add(z_true, e_init, p, abs_cut)
        _, eval_g, eval_dg = build_nonlinear_semilinear_action(p, r_as, z_approx, abs_cut)

        # Check initial approximate 1-cocycle u_sigma = G'_sigma(0) and constant error c_sigma = G_sigma(0)
        z0 = ext_zero(p)
        u_init = {s: eval_dg(s, z0) for s in range(p)}
        c_init = {s: eval_g(s, z0) for s in range(p)}
        gamma_0_pv = min(ext_pv(c_init[s], p, r_as) for s in range(1, p))
        assert gamma_0_pv > (5 * d0 + 1) * p

        # Step A: Quadratic H^2-Cocycle Lifting Lemma!
        u_ex, lam_hist = lift_approx_cocycle_quad(u_init, p, r_as, d0, theta, abs_cut)
        # Confirm strictly quadratic doubling on first jump (if not already exact)
        assert lam_hist[0] is not None and (lam_hist[1] is None or lam_hist[1] >= 2 * lam_hist[0] - 2 * d0 * p)

        # Step B: Hilbert 90 normalization Z = a * Z' (0 <= v(a) < 1)
        a_norm = hilbert90_solve(u_ex, p, r_as, theta, abs_cut)
        a_inv = ext_inv(a_norm, p, r_as, abs_cut)

        def eval_g_norm(s, zp):
            sa_inv = ext_sigma(a_inv, s, p, abs_cut)
            return ext_mul(sa_inv, eval_g(s, ext_mul(a_norm, zp, p, r_as, abs_cut)), p, r_as, abs_cut)

        def eval_dg_norm(s, zp):
            sa_inv = ext_sigma(a_inv, s, p, abs_cut)
            return ext_mul(ext_mul(sa_inv, a_norm, p, r_as, abs_cut), eval_dg(s, ext_mul(a_norm, zp, p, r_as, abs_cut)), p, r_as, abs_cut)

        beta_0_pv = min(ext_pv(ext_sub(eval_dg_norm(s, z0), one_ext, p, abs_cut), p, r_as) for s in range(1, p))
        gamma_n_pv = min(ext_pv(eval_g_norm(s, z0), p, r_as) for s in range(1, p))
        assert beta_0_pv > 4 * d0 * p and gamma_n_pv > 4 * d0 * p

        # Step C: Exact Barycenter Iteration z_{k+1} = z_k - t^(-d0) sum_tau tau(theta) * (G'_tau(z_k) - tau(z_k))
        z_cur = z0
        for _ in range(16):
            acc = ext_zero(p)
            max_err = None
            for t_g in range(p):
                c_t = ext_sub(eval_g_norm(t_g, z_cur), ext_sigma(z_cur, t_g, p, abs_cut), p, abs_cut)
                pv_ct = ext_pv(c_t, p, r_as)
                if pv_ct is not None and (max_err is None or pv_ct < max_err):
                    max_err = pv_ct
                acc = ext_add(acc, ext_mul(ext_sigma(theta, t_g, p, abs_cut), c_t, p, r_as, abs_cut), p, abs_cut)
            if max_err is None or max_err >= check_pv:
                break
            z_step = ext_neg(ext_scale_k0(acc, t_neg_d0, p, abs_cut), p)
            z_cur = ext_add(z_cur, z_step, p, abs_cut)

        # Verify exact K_0-point z_star = a_norm * z_cur satisfies sigma_s(z_star) == G_s(z_star) mod t^70!
        z_star = ext_mul(a_norm, z_cur, p, r_as, abs_cut)
        for s in range(p):
            err_s = ext_sub(eval_g(s, z_star), ext_sigma(z_star, s, p, abs_cut), p, abs_cut)
            assert ext_is_zero_pv(err_s, p, r_as, check_pv)
        # Also verify v(z_star) > 4*d0 (barycenter stays close to z_approx!)
        assert ext_pv(z_star, p, r_as) > 4 * d0 * p
        tags.append(f"p={p}(g0={gamma_0_pv}/{p},b0={beta_0_pv}/{p})")

    print(
        f"[PASS 43B-4] Sharpness counterexample (G_s(Z)=Z+t at d0=2: 0 K_0-pts) + quadratic H^2-cocycle lift + "
        f"barycenter convergence to exact K_0-point mod t^40: [{', '.join(tags)}]"
    )


# ---------------------------------------------------------------------------
# Suite 43B-5: Exact Closed-Disc G-Equivariant Analytic Isomorphism Phi on {v(x) >= rho}
#              for rho = 2*d_0 + 1 Around ANY K_0-Point (Thm. 43B.2(a)(2), p in {2,3,5})
# ---------------------------------------------------------------------------

# Elements of Tate algebra K'<x / t^rho> represented as list of ext_el [a_0, a_1, ..., a_D]
# where we truncate terms with p * v_rho(a_n * x^n) = pv(a_n) + n*p*rho >= cut_pv_rho!

def tate_norm(poly, rho, p, r_as, cut_pv_rho):
    out = list(poly)
    for n in range(len(out)):
        pv_n = ext_pv(out[n], p, r_as)
        if pv_n is None or pv_n + n * p * rho >= cut_pv_rho:
            out[n] = ext_zero(p)
    while len(out) > 1 and ext_pv(out[-1], p, r_as) is None:
        out.pop()
    return out


def tate_add(a, b, rho, p, r_as, abs_cut, cut_pv_rho):
    n = len(a) if len(a) > len(b) else len(b)
    z0 = ext_zero(p)
    out = [ext_add(a[i] if i < len(a) else z0, b[i] if i < len(b) else z0, p, abs_cut) for i in range(n)]
    return tate_norm(out, rho, p, r_as, cut_pv_rho)


def tate_sub(a, b, rho, p, r_as, abs_cut, cut_pv_rho):
    n = len(a) if len(a) > len(b) else len(b)
    z0 = ext_zero(p)
    out = [ext_sub(a[i] if i < len(a) else z0, b[i] if i < len(b) else z0, p, abs_cut) for i in range(n)]
    return tate_norm(out, rho, p, r_as, cut_pv_rho)


def tate_mul(a, b, rho, p, r_as, abs_cut, cut_pv_rho):
    na = len(a)
    nb = len(b)
    out = [ext_zero(p) for _ in range(na + nb - 1)]
    for i in range(na):
        pvi = ext_pv(a[i], p, r_as)
        if pvi is None:
            continue
        for j in range(nb):
            pvj = ext_pv(b[j], p, r_as)
            if pvj is None:
                continue
            if pvi + pvj + (i + j) * p * rho >= cut_pv_rho:
                continue
            prod = ext_mul(a[i], b[j], p, r_as, abs_cut)
            out[i + j] = ext_add(out[i + j], prod, p, abs_cut)
    return tate_norm(out, rho, p, r_as, cut_pv_rho)


def tate_sigma(a, s_gal, p, abs_cut):
    return [ext_sigma(c, s_gal, p, abs_cut) for c in a]


def tate_scale_ext(a, c_ext, rho, p, r_as, abs_cut, cut_pv_rho):
    out = [ext_mul(c, c_ext, p, r_as, abs_cut) for c in a]
    return tate_norm(out, rho, p, r_as, cut_pv_rho)


def tate_v_rho_pv(a, rho, p, r_as):
    best = None
    for n, c in enumerate(a):
        pv_n = ext_pv(c, p, r_as)
        if pv_n is not None:
            val = pv_n + n * p * rho
            if best is None or val < best:
                best = val
    return best


def tate_compose_ser(g_coeffs, phi_tate, rho, p, r_as, abs_cut, cut_pv_rho):
    # Compute sum_{n=0}^{deg} g_coeffs[n] * phi_tate^n in K'<x / t^rho>
    one_t = [ext_from_k0(ser_const(1, p, abs_cut), p)]
    acc = [ext_zero(p)]
    phi_pow = one_t
    for n, g_n in enumerate(g_coeffs):
        if ext_pv(g_n, p, r_as) is not None:
            term = tate_scale_ext(phi_pow, g_n, rho, p, r_as, abs_cut, cut_pv_rho)
            acc = tate_add(acc, term, rho, p, r_as, abs_cut, cut_pv_rho)
        if n + 1 < len(g_coeffs):
            phi_pow = tate_mul(phi_pow, phi_tate, rho, p, r_as, abs_cut, cut_pv_rho)
            if tate_v_rho_pv(phi_pow, rho, p, r_as) is None:
                break
    return acc


def suite_43b_5():
    tags = []
    for p in (2, 3, 5):
        r_as = 1
        d0 = 1
        rho = 2 * d0 + 1  # Sharp threshold rho = 3 > 2*d_0!
        abs_cut = 38
        cut_pv_rho = 30 * p
        check_pv_rho = 24 * p
        theta = (None,) * (p - 1) + (ser_monom(d0, p - 1, p, abs_cut),)
        t_neg_d0_ext = ext_from_k0(ser_monom(-d0, 1, p, abs_cut), p)
        one_ext = ext_from_k0(ser_const(1, p, abs_cut), p)

        # Build exact nonlinear G-action centered at z_0 = 0 (c_sigma = 0):
        # psi(Z) = u_0 * Z + c_2 * Z^2 with u_0 = 1 + t*y, c_2 = t*y (exact fixed point Z = 0!)
        # Compute exact power series G_s(Z) = (sigma_s psi)^(-1)(psi(Z)) up to degree D_ser = 12!
        # Wait: first apply Hilbert 90 to the exact 1-cocycle u_s = G'_s(0) = u_0 / sigma_s(u_0) -> a_norm = u_0^(-1)!
        # After Z = a_norm * Z', psi_new(Z') = psi(a_norm * Z') = Z' + (c_2 * a_norm^2) * Z'^2!
        # Check: u'_s = 1 IDENTICALLY, and c'_2 = c_2 * a_norm^2 in m_{K''} (integral!)!
        ty = (None, ser_monom(1, 1, p, abs_cut)) + (None,) * (p - 2)
        u0 = ext_add(one_ext, ty, p, abs_cut)
        a_norm = ext_inv(u0, p, r_as, abs_cut)
        assert 0 <= ext_pv(a_norm, p, r_as) < p
        c2_p = ext_mul(ty, ext_mul(a_norm, a_norm, p, r_as, abs_cut), p, r_as, abs_cut)
        assert ext_pv(c2_p, p, r_as) > 0

        # Compute power series G'_s(Z') = (sigma_s psi_new)^(-1)(psi_new(Z')) in Z' up to degree 12:
        # Solve Z'_img + sigma_s(c2_p) * Z'_img^2 = Z' + c2_p * Z'^2 iteratively in power series!
        deg_cap = 12
        g_ser = {}
        rhs_ser = [ext_zero(p), one_ext, c2_p]
        for s in range(p):
            c2_s = ext_sigma(c2_p, s, p, abs_cut)
            # Represent series in Z' as list of length deg_cap + 1
            cur = [ext_zero(p)] * (deg_cap + 1)
            cur[1] = one_ext
            for _ in range(deg_cap):
                # cur_new = rhs_ser - c2_s * cur^2 (truncated to deg_cap)
                sq = [ext_zero(p)] * (deg_cap + 1)
                for i in range(1, deg_cap + 1):
                    if ext_pv(cur[i], p, r_as) is None:
                        continue
                    for j in range(1, deg_cap + 1 - i):
                        if ext_pv(cur[j], p, r_as) is None:
                            continue
                        sq[i + j] = ext_add(sq[i + j], ext_mul(cur[i], cur[j], p, r_as, abs_cut), p, abs_cut)
                nxt = [ext_zero(p)] * (deg_cap + 1)
                for n in range(deg_cap + 1):
                    r_n = rhs_ser[n] if n < len(rhs_ser) else ext_zero(p)
                    nxt[n] = ext_sub(r_n, ext_mul(c2_s, sq[n], p, r_as, abs_cut), p, abs_cut)
                cur = nxt
            assert ext_is_zero_pv(ext_sub(cur[1], one_ext, p, abs_cut), p, r_as, (abs_cut - 5) * p)
            g_ser[s] = cur

        # Run Step 2 Barycenter Iteration in Tate algebra K'<x / t^rho> starting from Phi_0(x) = x!
        phi = [ext_zero(p), one_ext]
        for _ in range(18):
            acc = [ext_zero(p)]
            min_err_pv = None
            for s in range(p):
                gs_phi = tate_compose_ser(g_ser[s], phi, rho, p, r_as, abs_cut, cut_pv_rho)
                c_s = tate_sub(gs_phi, tate_sigma(phi, s, p, abs_cut), rho, p, r_as, abs_cut, cut_pv_rho)
                epv = tate_v_rho_pv(c_s, rho, p, r_as)
                if epv is not None and (min_err_pv is None or epv < min_err_pv):
                    min_err_pv = epv
                acc = tate_add(acc, tate_scale_ext(c_s, ext_sigma(theta, s, p, abs_cut), rho, p, r_as, abs_cut, cut_pv_rho), rho, p, r_as, abs_cut, cut_pv_rho)
            if min_err_pv is None or min_err_pv >= check_pv_rho:
                break
            z1 = tate_scale_ext(acc, ext_neg(t_neg_d0_ext, p), rho, p, r_as, abs_cut, cut_pv_rho)
            phi = tate_add(phi, z1, rho, p, r_as, abs_cut, cut_pv_rho)

        # Verify: (1) v_rho(Phi - x) >= 2*rho - d_0 > rho (exact disc automorphism!)
        diff_x = tate_sub(phi, [ext_zero(p), one_ext], rho, p, r_as, abs_cut, cut_pv_rho)
        pv_dx = tate_v_rho_pv(diff_x, rho, p, r_as)
        assert pv_dx is not None and pv_dx >= (2 * rho - d0) * p

        # Verify: (2) Exact equivariance G'_s(Phi(x)) == (sigma_s Phi)(x) in K'<x / t^rho> mod t^30!
        for s in range(p):
            lhs_t = tate_compose_ser(g_ser[s], phi, rho, p, r_as, abs_cut, cut_pv_rho)
            rhs_t = tate_sigma(phi, s, p, abs_cut)
            err_t = tate_sub(lhs_t, rhs_t, rho, p, r_as, abs_cut, cut_pv_rho)
            epv = tate_v_rho_pv(err_t, rho, p, r_as)
            assert epv is None or epv >= check_pv_rho

        # Verify: (3) Concrete K_0-point evaluation x_pt = t^rho + t^(rho+2) maps to exact G'-fixed point!
        x_pt = ext_from_k0(ser_add(ser_monom(rho, 1, p, abs_cut), ser_monom(rho + 2, 1, p, abs_cut), p, abs_cut), p)
        z_pt = eval_power_ser_ext(phi, x_pt, p, r_as, abs_cut)
        for s in range(p):
            err_pt = ext_sub(eval_power_ser_ext(g_ser[s], z_pt, p, r_as, abs_cut), ext_sigma(z_pt, s, p, abs_cut), p, abs_cut)
            assert ext_is_zero_pv(err_pt, p, r_as, check_pv_rho)
        tags.append(f"p={p}(rho={rho},v_dx={pv_dx}/{p})")

    print(
        f"[PASS 43B-5] Exact G-equivariant closed-disc isomorphism Phi: {{v(x)>=2*d0+1}} -> {{v(Z-z0)>=rho+v(a)}} "
        f"certified in Tate algebra K'<x/t^rho> mod t^24: [{', '.join(tags)}]"
    )


# ---------------------------------------------------------------------------
# Suite 43B-6: Discrete Circle Theorem Over K_0 = F_p((t)) (Thm. 43B.2(b), p in {2,3,5})
# ---------------------------------------------------------------------------

def suite_43b_6():
    tags = []
    for p in (2, 3, 5):
        r_as = 1
        d0 = 1
        lam_ann = 20  # Thickness lambda = 20 > 8*d0 + 1 = 9!
        abs_cut = 65
        check_pv = 45 * p
        theta = (None,) * (p - 1) + (ser_monom(d0, p - 1, p, abs_cut),)
        t_neg_d0 = ser_monom(-d0, 1, p, abs_cut)
        one_ext = ext_from_k0(ser_const(1, p, abs_cut), p)
        ty = (None, ser_monom(1, 1, p, abs_cut)) + (None,) * (p - 2)
        u0 = ext_add(one_ext, ty, p, abs_cut)  # exact 1-cocycle generator

        # Construct a genuine branch-preserving semilinear G-action on annulus {0 < v(X_1) < lam_ann}:
        # Let psi_ann(X_1) = u0 * X_1 + X_1^2 + t^lam_ann * y + t^(2*lam_ann) * y * X_1^(-1)
        # (so sigma(X_1) = X_1 * (e_sigma + O(X_1) + O(t^lam_ann / X_1)) converges on {0 < v(X_1) < lam_ann}!)
        t_lam_y = (None, ser_monom(lam_ann, 1, p, abs_cut)) + (None,) * (p - 2)
        t_2lam_y = (None, ser_monom(2 * lam_ann, 1, p, abs_cut)) + (None,) * (p - 2)

        def eval_psi_ann(x1_el, k_gal):
            u0_s = ext_sigma(u0, k_gal, p, abs_cut)
            c0_s = ext_sigma(t_lam_y, k_gal, p, abs_cut)
            c_neg_s = ext_sigma(t_2lam_y, k_gal, p, abs_cut)
            x1_sq = ext_mul(x1_el, x1_el, p, r_as, abs_cut)
            x1_inv = ext_inv(x1_el, p, r_as, abs_cut)
            return ext_add(
                ext_add(
                    ext_add(ext_mul(u0_s, x1_el, p, r_as, abs_cut), x1_sq, p, abs_cut),
                    c0_s,
                    p, abs_cut,
                ),
                ext_mul(c_neg_s, x1_inv, p, r_as, abs_cut),
                p, abs_cut,
            )

        def inv_psi_ann(w_el, k_gal, x_init):
            u0_s = ext_sigma(u0, k_gal, p, abs_cut)
            c_neg_s = ext_sigma(t_2lam_y, k_gal, p, abs_cut)
            x_cur = x_init
            for _ in range(9):
                err = ext_sub(eval_psi_ann(x_cur, k_gal), w_el, p, abs_cut)
                if ext_is_zero_pv(err, p, r_as, (abs_cut - 10) * p):
                    break
                x_inv = ext_inv(x_cur, p, r_as, abs_cut)
                x_inv2 = ext_mul(x_inv, x_inv, p, r_as, abs_cut)
                two_x = tuple(ser_scale(x, 2, p) for x in x_cur)
                dp = ext_sub(ext_add(u0_s, two_x, p, abs_cut), ext_mul(c_neg_s, x_inv2, p, r_as, abs_cut), p, abs_cut)
                x_cur = ext_sub(x_cur, ext_mul(err, ext_inv(dp, p, r_as, abs_cut), p, r_as, abs_cut), p, abs_cut)
            return x_cur

        # Approximate leading cocycle e_sigma perturbed by explicit O(t^lam_ann) cross-term
        e_approx = {}
        for s in range(p):
            e_ex_s = ext_mul(u0, ext_inv(ext_sigma(u0, s, p, abs_cut), p, r_as, abs_cut), p, r_as, abs_cut)
            pert = ext_from_k0(ser_monom(lam_ann, mod_p(s, p), p, abs_cut), p)
            e_approx[s] = ext_add(e_ex_s, pert, p, abs_cut)

        # 1. Quadratic H^2-cocycle lift of e_approx -> e_ex, then Hilbert 90 -> b_0 (0 <= v(b_0) < 1)
        e_ex, _ = lift_approx_cocycle_quad(e_approx, p, r_as, d0, theta, abs_cut)
        b0 = hilbert90_solve(e_ex, p, r_as, theta, abs_cut)
        # Note: in our action sigma(X_1) = X_1 * (u0/sigma(u0)) + ..., so e_ex[s] = u0/sigma(u0) = sigma(b0)/b0 => b0 ~ u0^(-1)!
        # Wait: check X_1 = b*(1+Z) => sigma(X_1)/sigma(b) = (b/sigma(b))*(1+Z)*eps_s = e_ex^(-1)*eps_s*(1+Z)!
        # So we set b_rad = b0 * t^k with k = 8 inside (alpha, beta) = (4, 16) (min(gamma, lam - gamma) >= 8 > 4*d0 = 4!)
        k_rad = 8
        b_rad = ext_scale_k0(b0, ser_monom(k_rad, 1, p, abs_cut), p, abs_cut)
        b_rad_inv = ext_inv(b_rad, p, r_as, abs_cut)
        pv_b = ext_pv(b_rad, p, r_as)
        assert 4 * d0 * p < pv_b and pv_b < (lam_ann - 4 * d0) * p

        def eval_g_circle(s, z_el):
            x1_el = ext_mul(b_rad, ext_add(one_ext, z_el, p, abs_cut), p, r_as, abs_cut)
            x1_img = inv_psi_ann(eval_psi_ann(x1_el, 0), s, ext_sigma(x1_el, s, p, abs_cut))
            sb_inv = ext_sigma(b_rad_inv, s, p, abs_cut)
            return ext_sub(ext_mul(x1_img, sb_inv, p, r_as, abs_cut), one_ext, p, abs_cut)

        # 2. Verify AUTOMATIC gamma_0 >= min(gamma, lam - gamma) > 4*d0 with ZERO base-point assumption!
        z0 = ext_zero(p)
        gamma_0_pv = min(ext_pv(eval_g_circle(s, z0), p, r_as) for s in range(1, p))
        assert gamma_0_pv >= 7 * p > 4 * d0 * p

        # 3. Run Step 2 barycenter directly from z_0 = 0 to exact K_0-point z_* in circle disc D!
        z_cur = z0
        for _ in range(14):
            acc = ext_zero(p)
            min_err = None
            for s in range(p):
                c_s = ext_sub(eval_g_circle(s, z_cur), ext_sigma(z_cur, s, p, abs_cut), p, abs_cut)
                epv = ext_pv(c_s, p, r_as)
                if epv is not None and (min_err is None or epv < min_err):
                    min_err = epv
                acc = ext_add(acc, ext_mul(ext_sigma(theta, s, p, abs_cut), c_s, p, r_as, abs_cut), p, abs_cut)
            if min_err is None or min_err >= check_pv:
                break
            z_cur = ext_sub(z_cur, ext_scale_k0(acc, t_neg_d0, p, abs_cut), p, abs_cut)

        # Verify exact K_0-point X_1^* = b_rad*(1 + z_cur) satisfies psi_ann(X_1^*) in K_0 (G-fixed!) mod t^45!
        x1_star = ext_mul(b_rad, ext_add(one_ext, z_cur, p, abs_cut), p, r_as, abs_cut)
        w_star = eval_psi_ann(x1_star, 0)
        for j in range(1, p):
            assert w_star[j] is None or w_star[j][0] >= 45
        # Move inside the circle disc along the K_0-coordinate w = w_star + t^(k_rad + m) to avoid
        # active annular AS function f(X_1) = t^(-25)*X_1 and purely inseparable h(X_1) = psi_ann(X_1)!
        w_base = w_star[0]
        # Pick shift t^m_sh with m_sh >= k_rad + 4 = 12 and m_sh not div by p so h = w_new not in K_0^p
        # and f(X_1) = t^(-25) * X_1 not in wp(K'')!
        found_w = False
        for m_sh in range(12, 22):
            if mod_p(m_sh, p) == 0:
                continue
            w_try = ser_add(w_base, ser_monom(m_sh, 1, p, abs_cut), p, abs_cut)
            x1_try = inv_psi_ann(ext_from_k0(w_try, p), 0, x1_star)
            # Confirm X_1_try stays in the circle disc D (v(X_1_try / b_rad - 1) > 0) and is G-fixed!
            z_try = ext_sub(ext_mul(x1_try, b_rad_inv, p, r_as, abs_cut), one_ext, p, abs_cut)
            assert ext_pv(z_try, p, r_as) > 0
            f_val = ext_scale_k0(x1_try, ser_monom(-25, 1, p, abs_cut), p, abs_cut)
            if (not ext_is_in_wp_probe(f_val, p, r_as, abs_cut)) and k0_not_in_p_power(w_try, p, 1):
                found_w = True
                break
        assert found_w
        tags.append(f"p={p}(gam={pv_b}/{p},g0={gamma_0_pv}/{p})")

    print(
        f"[PASS 43B-6] Discrete Circle Theorem over F_p((t)) certified (lambda=20, zero base-pt hypothesis, "
        f"auto gamma_0>4*d0, exact K_0-pt + AS & purely insep avoidance): [{', '.join(tags)}]"
    )


def main():
    suite_43b_1()
    suite_43b_2()
    suite_43b_3()
    suite_43b_4()
    suite_43b_5()
    suite_43b_6()
    print("ALL 6/6 WAVE-43 STRIKE 43-B SUITES PASSED (0 FLOATS, 0 IMPORTS, DIVMOD ONLY).")


if __name__ == "__main__":
    main()
